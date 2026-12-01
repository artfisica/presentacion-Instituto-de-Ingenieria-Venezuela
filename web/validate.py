#!/usr/bin/env python3
"""Check both editions and their local dependencies, without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from datetime import datetime, timezone
from content.site import EVENT
import re

ROOT = Path(__file__).resolve().parent

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.refs = path, [], []
        self.lang, self.headings, self.images = None, [], 0
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'h1':
            self.headings.append(tag)
        if tag == 'img':
            self.images += 1
            assert a.get('alt'), f'{self.path.name}: missing image description'
        for key in ('src', 'href'):
            if a.get(key):
                self.refs.append(a[key])

TALK_PAGES = ('index.html', 'en.html')
SCHOOL_PAGES = ('escuela/index.html', 'escuela/en.html')
SCHOOL_SECTIONS = ('mapa', 'formato', 'sesiones', 'seguridad', 'antes', 'evaluacion', 'proyectos', 'preguntas', 'facilitar', 'charla')

def main():
    pages = {name: Page(ROOT/name) for name in TALK_PAGES + SCHOOL_PAGES}
    by_path = {page.path.resolve(): page for page in pages.values()}
    count = 0
    project_count = 0
    for name, page in pages.items():
        assert page.lang == ('en' if name.endswith('en.html') else 'es'), f'{name}: wrong language'
        assert len(page.headings) == 1, f'{name}: expected one primary heading'
        assert len(page.ids) == len(set(page.ids)), f'{name}: duplicate IDs'
        if name in TALK_PAGES:
            assert page.ids.index('charla') < page.ids.index('arturo')
            page_project_count = sum(x.startswith('project-') for x in page.ids)
            assert page_project_count == 10
            project_count += page_project_count
        else:
            for section in SCHOOL_SECTIONS:
                assert section in page.ids, f'{name}: missing section {section}'
            assert sum(x.startswith('sesion-') for x in page.ids) == 4, f'{name}: expected four session cards'
        for ref in page.refs:
            u = urlsplit(ref)
            if u.scheme or u.netloc:
                assert u.scheme in ('https', 'mailto'), f'Unexpected URL: {ref}'
                continue
            dest = (page.path.parent/unquote(u.path)).resolve() if u.path else page.path.resolve()
            assert dest.is_relative_to(ROOT), f'Outside project: {ref}'
            assert dest.is_file(), f'{name}: missing {ref}'
            if u.fragment and dest.suffix == '.html':
                target = by_path.get(dest) or Page(dest)
                assert unquote(u.fragment) in target.ids, f'{name}: missing anchor {ref}'
            count += 1
    css = ROOT/'assets/style.css'
    for ref in re.findall(r'url\([\'"]?([^\)\'\"]+)', css.read_text()):
        assert (css.parent/ref).is_file(), f'Missing CSS dependency: {ref}'
    calendars = sorted((ROOT/'assets').glob('*.ics'))
    start = datetime.fromisoformat(EVENT['start']).astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ').encode()
    assert len(calendars) == 2, 'Expected charla.ics and talk.ics; run build.py first'
    for ics in calendars:
        raw = ics.read_bytes()
        assert raw.startswith(b'BEGIN:VCALENDAR\r\n') and raw.endswith(b'END:VCALENDAR\r\n'), f'{ics.name}: incomplete iCalendar file'
        assert b'\n' not in raw.replace(b'\r\n', b''), f'{ics.name}: content lines must end with CRLF'
        assert all(len(line) <= 75 for line in raw.split(b'\r\n')), f'{ics.name}: a content line exceeds 75 octets'
        assert b'DTSTART:' + start in raw and b'DTEND:' in raw, f'{ics.name}: start time differs from EVENT in content/site.py'
    asset_bytes = sum(p.stat().st_size for p in (ROOT/'assets').rglob('*') if p.is_file())
    assert asset_bytes <= 600_000, f'Web assets exceed 600 kB: {asset_bytes:,} bytes'
    print(f'Web asset budget: {asset_bytes:,} / 600,000 bytes (PDF TTF fonts are not served).')
    print(f'OK: two languages, {project_count} project cards, {count} local references, image descriptions, font files, {len(calendars)} calendar files and the school pages.')
    print('External URLs are editorial references; this check does not request them.')

if __name__ == '__main__':
    main()
