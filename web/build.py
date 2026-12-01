#!/usr/bin/env python3
"""Generate the two HTML editions using only Python's standard library."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from html import escape
from zoneinfo import ZoneInfo
if __package__:
    from .content.site import ES, EN, LINKS, EVENT
    from .content import escuela as SCHOOL
else:
    from content.site import ES, EN, LINKS, EVENT
    from content import escuela as SCHOOL

ROOT = Path(__file__).resolve().parent
BASE = 'https://artfisica.github.io/presentacion-Instituto-de-Ingenieria-Venezuela/'

WEEKDAYS = {'es': ('lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo'),
            'en': ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')}
MONTHS = {'es': ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'),
          'en': ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')}

def format_date(local, lang):
    """Weekday, day, month and year in the page's language, independent of system locale."""
    if lang == 'es':
        return f'{WEEKDAYS[lang][local.weekday()]} {local.day} de {MONTHS[lang][local.month-1]} de {local.year}'
    return f'{WEEKDAYS[lang][local.weekday()]} {local.day} {MONTHS[lang][local.month-1]} {local.year}'

def event_content(c):
    """Format every displayed event date from EVENT, independent of system locale."""
    local = datetime.fromisoformat(EVENT['start']).astimezone(ZoneInfo('America/Caracas'))
    utc = local.astimezone(timezone.utc)
    hour = local.hour % 12 or 12
    date = format_date(local, c['lang'])
    if c['lang'] == 'es':
        period = 'a. m.' if local.hour < 12 else 'p. m.'
        time = f'{hour}:{local.minute:02d} {period} hora de Venezuela'
    else:
        period = 'a.m.' if local.hour < 12 else 'p.m.'
        time = f'{hour}:{local.minute:02d} {period} Venezuela time'
    offset_minutes = int(local.utcoffset().total_seconds() / 60)
    hours, minutes = divmod(abs(offset_minutes), 60)
    offset = f'UTC{"−" if offset_minutes < 0 else "+"}{hours}' + (f':{minutes:02d}' if minutes else '')
    values = {'date': date, 'time': time, 'offset': offset}
    return {**c, 'when': f'{date[0].upper() + date[1:]} · {time} ({offset}) · {utc:%H:%M} UTC',
            'description': c['description'].format(**values),
            'ics_description': c['ics_description'].format(**values)}

def paragraphs(items):
    return ''.join(f'<p>{p}</p>' for p in items)

def connection(c, html=False):
    """Where to join: the FORMATEC page, then the room once EVENT['room'] (and 'room_link') is set."""
    if not EVENT.get('link'):
        return c['link_note']
    if html:
        text = f'<a href="{escape(EVENT["link"], quote=True)}">{c["join"]} ↗</a>'
        if EVENT.get('room'):
            room = escape(EVENT['room'])
            text += ' · ' + (f'<a href="{escape(EVENT["room_link"], quote=True)}">{room} ↗</a>' if EVENT.get('room_link') else room)
        else:
            text += f' · {c["room_note"]}'
        return text
    text = f'{c["join"]} ({EVENT["link"]})'
    if EVENT.get('room'):
        text += f' · {EVENT["room"]}' + (f' ({EVENT["room_link"]})' if EVENT.get('room_link') else '')
    else:
        text += f' · {c["room_note"]}'
    return text

def recording_link(c, html=True):
    """Link to the talk's recording once EVENT['recording'] is set; empty otherwise."""
    if not EVENT.get('recording'):
        return ''
    if html:
        return f' · <a href="{escape(EVENT["recording"], quote=True)}">{c["recording"]} ↗</a>'
    return f' · {c["recording"]}: {EVENT["recording"]}'

def event_line(c, html=True):
    """What follows the date: before the talk, calendar and connection; afterwards, where the materials are."""
    if EVENT.get('held'):
        if html:
            return f'{c["held_label"]} · <a href="#resultados">{c["materials"]} ↓</a>{recording_link(c)}'
        return f'{c["held_label"]}{recording_link(c, html=False)}'
    if html:
        return f'<a href="assets/{c["ics"]}" download>{c["calendar"]} ↓</a> · {connection(c, html=True)}'
    return connection(c)

def event_chip(c):
    """Date, time and, depending on EVENT['held'], the connection details or the materials."""
    c = event_content(c)
    return f'<p class="event-chip"><time datetime="{EVENT["start"]}">{c["when"]}</time> · {event_line(c)}</p>'

def ics_fold(line):
    """RFC 5545: content lines are at most 75 octets; continuation lines start with one space."""
    parts, current = [], ''
    for ch in line:
        if len((current + ch).encode('utf-8')) > 75:
            parts.append(current)
            current = ' ' + ch
        else:
            current += ch
    parts.append(current)
    return '\r\n'.join(parts)

def ics_text(value):
    return value.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')

def calendar(c):
    """One VEVENT in UTC, so every calendar shows the talk in the viewer's own time zone."""
    c = event_content(c)
    start = datetime.fromisoformat(EVENT['start']).astimezone(timezone.utc)
    end = start + timedelta(minutes=EVENT['minutes'])
    stamp = lambda d: d.strftime('%Y%m%dT%H%M%SZ')
    page = BASE + ('' if c['lang'] == 'es' else 'en.html')
    description = c['ics_description'] + '\n' + connection(c) + '\n' + page + '\n' + LINKS['repo']
    lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
             f'PRODID:-//Arturo Sanchez Pineda//presentacion-Instituto-de-Ingenieria-Venezuela//{c["lang"].upper()}',
             'BEGIN:VEVENT', f'UID:{EVENT["uid"]}', f'DTSTAMP:{EVENT["stamp"]}',
             f'DTSTART:{stamp(start)}', f'DTEND:{stamp(end)}', 'STATUS:CONFIRMED',
             f'SUMMARY:{ics_text(c["ics_summary"])}', f'DESCRIPTION:{ics_text(description)}',
             f'LOCATION:{ics_text(EVENT.get("room_link") or EVENT.get("link") or c["ics_location"])}',
             f'URL:{page}', 'END:VEVENT', 'END:VCALENDAR']
    return '\r\n'.join(ics_fold(line) for line in lines) + '\r\n'

def project(p, c):
    links = ''.join(f'<a href="{escape(LINKS[key], quote=True)}">{escape(label)} <span aria-hidden="true">↗</span></a>' for label, key in p['links'])
    if p.get('image'):
        visual = f'<img src="assets/{p["image"]}" alt="{escape(p["alt"], quote=True)}" class="{p.get("class", "")}" loading="lazy" width="1200" height="600">'
    else:
        title, bottom, kicker = p['tile']
        visual = f'<div class="type-tile {p.get("tone", "")}" aria-hidden="true"><div class="tile-kicker">{kicker}</div><div class="tile-title">{title}</div><div class="tile-bottom">{bottom}</div></div>'
    badge = f'<span class="project-type">{p["badge"]}</span>' if p.get('badge') else ''
    credit = f'<p class="credit">{p["credit"]}</p>' if p.get('credit') else ''
    primary = LINKS[p['links'][0][1]]
    return f'''<article class="project" id="project-{p['id']}">
      <a class="figure-link" href="{primary}" aria-label="{escape(p['links'][0][0], quote=True)}"><div class="project-visual">{visual}{badge}</div></a>
      <div class="project-body"><div class="eyebrow">{p['category']}</div><h3>{p['title']}</h3><p>{p['text']}</p>
      <details><summary>{c['details']}</summary><p>{p['detail']}</p></details>
      <div class="project-links">{links}</div>{credit}</div>
    </article>'''

def render(c):
    c = event_content(c)
    lang=c['lang']
    nav=''.join(f'<a href="#{anchor}">{label}</a>' for anchor,label in zip(['charla','proyectos','recursos','arturo'],c['nav']))
    nav+=f'<a href="escuela/{c["filename"]}">{c["school_nav"]}</a>'
    language_parts=[]
    for filename, code, label in [('index.html','es','ES'), ('en.html','en','EN')]:
        selected = 'selected' if lang == code else ''
        current = 'aria-current="page"' if lang == code else ''
        language_parts.append(f'<a href="{filename}" lang="{code}" hreflang="{code}" class="{selected}" {current}>{label}</a>')
    language=''.join(language_parts)
    cards=''.join(project(p,c) for p in c['projects'])
    steps=''.join(f'<div class="method-step"><span>0{i}</span><h3>{title}</h3><p>{body}</p></div>' for i,(title,body) in enumerate(c['steps'],1))
    resources=''.join(f'<article class="resource"><h3>{title}</h3><p>{body}</p><a href="{LINKS[key]}">{label} ↗</a></article>' for title,body,label,key in c['resources'])
    canonical=BASE+('' if lang=='es' else 'en.html')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{c['title']} — Arturo Sánchez Pineda</title><meta name="description" content="{escape(c['description'],quote=True)}">
<meta name="author" content="Arturo Sánchez Pineda"><meta name="theme-color" content="#102434">
<meta property="og:image" content="{BASE}assets/atlas-venezuela.webp"><meta property="og:image:alt" content="{escape(c['photo_alt'],quote=True)}"><meta property="og:type" content="website"><meta property="og:title" content="{c['title']}"><meta property="og:description" content="{escape(c['description'],quote=True)}"><meta property="og:locale" content="{'es_VE' if lang=='es' else 'en_US'}"><meta property="og:url" content="{canonical}">
<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="es" href="{BASE}"><link rel="alternate" hreflang="en" href="{BASE}en.html"><link rel="alternate" hreflang="x-default" href="{BASE}">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="stylesheet" href="assets/style.css">
<link rel="preload" href="assets/fonts/ibm-plex-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
</head><body>
<a class="skip" href="#main">{c['skip']}</a>
<header class="topbar"><nav class="wrap nav" aria-label="{'Principal' if lang=='es' else 'Main'}"><a class="brand" href="index.html"><span aria-hidden="true">[ a / s ]</span> Arturo Sánchez Pineda</a><div class="navlinks"><div class="navsections">{nav}</div><div class="language" aria-label="{'Idioma' if lang=='es' else 'Language'}">{language}</div></div></nav></header>
<main id="main">
<section class="hero wrap" aria-labelledby="hero-title"><div class="eyebrow">{c['event']}</div><h1 id="hero-title">{c['hero']}</h1>{event_chip(c)}
<div class="hero-bottom"><div><p class="subtitle">{c['subtitle']}</p><div class="actions"><a class="button" href="#proyectos">{c['cta']} <span aria-hidden="true">↘</span></a><a class="button secondary" href="#charla">{c['read']}</a></div></div><p class="speaker"><strong>Arturo Sánchez Pineda</strong>{c['role']}<br>CERN / ATLAS · INAIT · Creative Commons</p></div>
<aside class="takeaway"><div><h2>{c['takeaway_title']}</h2><p>{c['takeaway_text']}</p></div><a class="button" href="{LINKS['repo']}#ejercicios">{c['takeaway_cta']} ↓</a></aside>
<aside class="next-step"><div><h2>{c['school_title']}</h2><p>{c['school_text']}</p></div><a class="button secondary" href="escuela/{c['filename']}">{c['school_cta']} →</a></aside>
<figure><div class="hero-image"><img src="assets/atlas-venezuela.webp" width="1600" height="799" alt="{escape(c['photo_alt'],quote=True)}" fetchpriority="high"><span class="image-label">{c['photo_label']}</span></div><figcaption class="caption">{c['photo_caption']} <a href="{LINKS['theses']}">{'Fuente' if lang=='es' else 'Source'} ↗</a></figcaption></figure></section>
<section class="section wrap" id="charla"><div class="section-head"><div class="eyebrow">{c['intro_label']}</div><h2>{c['intro_title']}</h2></div><div class="intro-grid"><aside class="side-note">{c['intro_note']}</aside><div class="prose">{paragraphs(c['intro'])}<blockquote class="callout">{c['quote']}</blockquote></div></div></section>
<section class="section wrap" id="resultados"><div class="section-head"><div class="eyebrow">{'Tu primer resultado' if lang=='es' else 'Your first result'}</div><div><h2>{'Qué vas a producir<br>en diez minutos' if lang=='es' else 'What you can make<br>in ten minutes'}</h2><p>{'Datos de ejemplo: seis valores, promedio 25, mínimo 23 y máximo 27. Cambia un 24 por un 30 y comprueba que el promedio pasa a 26.' if lang=='es' else 'Example data: six values, mean 25, minimum 23 and maximum 27. Change a 24 to a 30 and check that the mean becomes 26.'}</p></div></div>
<div class="output-grid"><figure><a href="{LINKS['repo']}/blob/main/ejemplos/salida-esperada/grafico.png"><img src="assets/ejemplo-grafico.webp" width="1000" height="556" loading="lazy" alt="{'Gráfico de barras con los seis valores del CSV de ejemplo.' if lang=='es' else 'Bar chart showing the six sample CSV values.'}"></a><figcaption>{'Un gráfico reproducible desde tu CSV.' if lang=='es' else 'A reproducible chart from your CSV.'}</figcaption></figure>
<figure><a href="{LINKS['repo']}/blob/main/ejemplos/salida-esperada/informe.pdf"><img src="assets/ejemplo-pdf.webp" width="600" height="849" loading="lazy" alt="{'Vista previa del PDF generado desde Markdown y una fotografía con crédito ATLAS/CERN.' if lang=='es' else 'Preview of the PDF generated from Markdown and an ATLAS/CERN-credited photograph.'}"></a><figcaption>{'Tu texto e imagen, convertidos en PDF.' if lang=='es' else 'Your text and image, turned into a PDF.'}</figcaption></figure></div><p class="output-links"><a href="{LINKS['repo']}/tree/main/ejemplos/salida-esperada">{'Abrir los resultados completos' if lang=='es' else 'Open the complete example outputs'} ↗</a> · <a href="{LINKS['repo']}/blob/main/ejercicios/README.md">{'Hacer los ejercicios' if lang=='es' else 'Try the exercises'} ↗</a></p></section>
<section class="section wrap" id="proyectos"><div class="section-head"><div class="eyebrow">{c['projects_label']}</div><div><h2>{c['projects_title']}</h2><p>{c['projects_intro']}</p></div></div><div class="project-grid">{cards}</div></section>
<section class="section method" id="metodo"><div class="wrap"><div class="section-head"><div class="eyebrow">{c['method_label']}</div><div><h2>{c['method_title']}</h2><p>{c['method_intro']}</p></div></div><div class="method-steps">{steps}</div><div class="prose">{paragraphs(c['method_body'])}</div></div></section>
<section class="section wrap" id="recursos"><div class="section-head"><div class="eyebrow">{c['resources_label']}</div><div><h2>{c['resources_title']}</h2><p>{c['resources_intro']}</p></div></div><div class="intro-grid"><aside class="side-note">Git · GitHub · Jupyter<br>Codespaces · Actions<br>{'Modelos de lenguaje' if lang=='es' else 'Language models'}</aside><div class="prose">{paragraphs(c['resources_body'])}</div></div><div class="resource-list">{resources}</div><p class="end-note">{c['closing']}</p></section>
<section class="section bio" id="arturo"><div class="wrap"><div class="section-head"><div class="eyebrow">{c['bio_label']}</div><h2>{c['bio_title']}</h2></div><div class="bio-grid"><aside class="bio-aside"><p class="name">Arturo<br>Sánchez Pineda</p><p class="bio-summary">{c['bio_summary']}</p><div class="profile-links"><a href="{LINKS['linkedin']}">LinkedIn ↗</a><a href="{LINKS['orcid']}">ORCID ↗</a><a href="{LINKS['profile']}">ATLAS ↗</a></div></aside><div class="prose">{paragraphs(c['bio'])}</div></div></div></section>
</main>
<footer class="wrap"><div class="footer"><div><strong>{c['footer']}</strong><br>Arturo Sánchez Pineda · Instituto de Ingeniería, Venezuela<small>{c['footer_note']} {c['when']}. {event_line(c)}.</small></div><a href="{LINKS['repo']}">{c['repo_label']} ↗</a></div><details class="credits"><summary>{c['credits_title']}</summary><p>{c['credits']}</p></details></footer>
</body></html>'''

def export_text(c):
    """Provide the complete long version as editable Markdown too."""
    c = event_content(c)
    import re
    def plain(s):
        s=re.sub(r'<a href="([^"]+)">(.*?)</a>',r'[\2](\1)',s)
        s=s.replace('<strong>','**').replace('</strong>','**').replace('<br>',' ')
        return re.sub('<[^>]+>','',s)
    when = f'{c["when"]} · {event_line(c, html=False)}'
    sections=[f'# {c["title"]}',c['event'],when,f'**{c["takeaway_title"]}**',c['takeaway_text'], '\n\n'.join(map(plain,c['intro']))]
    for p in c['projects']:
        sections += [f'## {p["title"]}',p['text'],p['detail'],' · '.join(f'[{label}]({LINKS[key]})' for label,key in p['links'])]
    sections += [f'## {plain(c["method_title"])}','\n\n'.join(map(plain,c['method_body'])),f'## {plain(c["resources_title"])}','\n\n'.join(map(plain,c['resources_body'])),c['closing'], '## Arturo Sánchez Pineda','\n\n'.join(map(plain,c['bio']))]
    return '\n\n'.join(sections)+'\n'


# ---------------------------------------------------------------------------
# Escuela: web/escuela/index.html and web/escuela/en.html from content/escuela.py

COURSE, MATERIALS = SCHOOL.COURSE, SCHOOL.MATERIALS

def course_dates(lang):
    """Formatted session dates, or None while COURSE['dates'] is pending."""
    if not COURSE.get('dates'):
        return None
    return [format_date(datetime.fromisoformat(d), lang) for d in COURSE['dates']]

def school_chip(c):
    chip = c['chip']
    dates = course_dates(c['lang'])
    when = f'{chip["dates_label"]}: ' + ', '.join(dates) if dates else chip['dates_pending']
    if COURSE.get('registration'):
        sign_up = f'<a href="{escape(COURSE["registration"], quote=True)}">{chip["registration"]} ↗</a>'
    else:
        sign_up = chip['registration_pending']
    return f'<p class="event-chip">{chip["cohort"]} · {when} · {chip["mode"]} · {sign_up}</p>'

def material_link(label, key):
    return f'<a href="{LINKS["repo"]}/blob/main/{MATERIALS[key]}">{escape(label)} ↗</a>'

def session_card(sess, c):
    L = c['labels']
    dates = course_dates(c['lang'])
    date = f' · {dates[sess["n"]-1]}' if dates and len(dates) >= sess['n'] else ''
    items = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    tile = (f'<div class="type-tile {sess["tone"]}" aria-hidden="true"><div class="tile-kicker">{L["session"]} {sess["n"]} · {COURSE["hours"]} {L["hours"]}{date}</div>'
            f'<div class="tile-title">{sess["tile"]}</div><div class="tile-bottom">{sess["tools"]}</div></div>')
    links = ''.join(material_link(label, key) for label, key in sess['materiales'])
    return (f'<article class="project session" id="sesion-{sess["n"]}"><div class="project-visual">{tile}</div>'
            f'<div class="project-body"><h3>{sess["title"]}</h3><p>{sess["lead"]}</p>'
            f'<dl class="session-brief"><dt>{L["vivo"]}</dt><dd>{sess["vivo"]}</dd><dt>{L["tarea"]}</dt><dd>{sess["tarea"]}</dd><dt>{L["llevas"]}</dt><dd>{sess["llevas"]}</dd></dl>'
            f'<details><summary>{L["detail"]}</summary><h4>{L["objetivos"]}</h4><ul>{items(sess["objetivos"])}</ul>'
            f'<h4>{L["contenidos"]}</h4><ul>{items(sess["contenidos"])}</ul><h4>{L["seguridad"]}</h4><p class="dose">{sess["seguridad"]}</p></details>'
            f'<div class="project-links">{links}</div></div></article>')

def render_school(c):
    lang = c['lang']
    talk = ES if lang == 'es' else EN
    nav = ''.join(f'<a href="{anchor}">{label}</a>' for anchor, label in c['nav'])
    nav += f'<a href="../{talk["filename"]}">{c["talk_link"]}</a>'
    language = ''
    for filename, code, label in [('index.html', 'es', 'ES'), ('en.html', 'en', 'EN')]:
        selected = 'selected' if lang == code else ''
        current = 'aria-current="page"' if lang == code else ''
        language += f'<a href="{filename}" lang="{code}" hreflang="{code}" class="{selected}" {current}>{label}</a>'
    stations = ''.join(f'<li class="station{" now" if i == 1 else ""}"><h3>{title}</h3><p>{text}</p><span class="gain">{c["gain_label"]}: {gain}</span></li>' for i, (title, text, gain) in enumerate(c['stations'], 1))
    flow = ''.join(f'<li class="{kind}"><strong>{name}</strong><span>{text}</span></li>' for name, text, kind in c['flow'])
    formato = ''.join(f'<div class="fact"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['formato'])
    zero = c['session_zero']
    sessions = ''.join(session_card(sess, c) for sess in c['sessions'])
    security = ''.join(f'<tr><th scope="row">{n}</th><td><strong>{topic}</strong></td><td>{what}</td></tr>' for n, topic, what in c['seguridad_items'])
    steps = ''.join(f'<li class="step"><h3>{title}</h3><p>{text}</p></li>' for title, text in c['antes_steps'])
    reqs = ''.join(f'<li>{x}</li>' for x in c['requisitos'])
    criteria = ''.join(f'<li>{x}</li>' for x in c['evaluacion'])
    head = ''.join(f'<th scope="col">{h}</th>' for h in c['proyectos_head'])
    rows = ''
    for name, question, repo_key, page_key in c['proyectos']:
        repo = LINKS[repo_key]
        page = BASE if page_key == 'page' else LINKS[page_key]
        rows += f'<tr><td>{name}</td><td>{question}</td><td><a href="{repo}">{repo.split("github.com/")[-1]}</a></td><td><a href="{page}">{"ver" if lang == "es" else "open"} ↗</a></td></tr>'
    faqs = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['preguntas'])
    facil = ''.join(f'<li>{x}</li>' for x in c['facilitar'])
    recording = f'<a class="button secondary" href="{escape(EVENT["recording"], quote=True)}">{c["recording_button"]} ↗</a>' if EVENT.get('recording') else ''
    pending = '' if course_dates(lang) else ' ' + c['footer_pending']
    canonical = BASE + 'escuela/' + ('' if lang == 'es' else 'en.html')
    aria_main = 'Principal' if lang == 'es' else 'Main'
    aria_lang = 'Idioma' if lang == 'es' else 'Language'
    locale = 'es_VE' if lang == 'es' else 'en_US'
    head_html = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
                 f'<title>{c["title"]} — Arturo Sánchez Pineda</title><meta name="description" content="{escape(c["description"],quote=True)}">\n'
                 f'<meta name="author" content="Arturo Sánchez Pineda"><meta name="theme-color" content="#102434">\n'
                 f'<meta property="og:image" content="{BASE}assets/atlas-venezuela.webp"><meta property="og:image:alt" content="{escape(talk["photo_alt"],quote=True)}"><meta property="og:type" content="website"><meta property="og:title" content="{c["title"]}"><meta property="og:description" content="{escape(c["description"],quote=True)}"><meta property="og:locale" content="{locale}"><meta property="og:url" content="{canonical}">\n'
                 f'<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="es" href="{BASE}escuela/"><link rel="alternate" hreflang="en" href="{BASE}escuela/en.html"><link rel="alternate" hreflang="x-default" href="{BASE}escuela/">\n'
                 f'<link rel="icon" type="image/svg+xml" href="../assets/favicon.svg"><link rel="stylesheet" href="../assets/style.css">\n'
                 f'<link rel="preload" href="../assets/fonts/ibm-plex-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n</head>')
    body = (f'<body>\n<a class="skip" href="#main">{c["skip"]}</a>\n'
            f'<header class="topbar"><nav class="wrap nav" aria-label="{aria_main}"><a class="brand" href="../{talk["filename"]}"><span aria-hidden="true">[ a / s ]</span> Arturo Sánchez Pineda</a><div class="navlinks"><div class="navsections">{nav}</div><div class="language" aria-label="{aria_lang}">{language}</div></div></nav></header>\n'
            f'<main id="main">\n'
            f'<section class="hero wrap" aria-labelledby="hero-title"><div class="eyebrow">{c["event"]}</div><h1 id="hero-title">{c["hero"]}</h1>{school_chip(c)}\n'
            f'<div class="hero-bottom"><div><p class="subtitle">{c["subtitle"]}</p><div class="actions"><a class="button" href="#sesiones">{c["cta"]} <span aria-hidden="true">↘</span></a><a class="button secondary" href="#antes">{c["cta2"]}</a></div></div><p class="speaker"><strong>Arturo Sánchez Pineda</strong>{c["role"]}<br>{c["speaker_note"]}</p></div></section>\n'
            f'<section class="section wrap" id="mapa"><div class="section-head"><div class="eyebrow">{c["mapa_label"]}</div><div><h2>{c["mapa_title"]}</h2><p>{c["mapa_intro"]}</p></div></div>\n'
            f'<ol class="map">{stations}</ol>\n'
            f'<div class="flow-block"><h3>{c["flow_title"]}</h3><ol class="flow" aria-label="{c["flow_title"]}">{flow}</ol><p class="legend"><span><i class="away"></i>{c["legend"]["away"]}</span><span><i class="keep"></i>{c["legend"]["keep"]}</span></p><p class="prose flow-note">{c["flow_note"]}</p></div></section>\n'
            f'<section class="section wrap" id="formato"><div class="section-head"><div class="eyebrow">{c["formato_label"]}</div><h2>{c["formato_title"]}</h2></div><dl class="facts">{formato}</dl></section>\n'
            f'<section class="section wrap" id="sesiones"><div class="section-head"><div class="eyebrow">{c["sesiones_label"]}</div><div><h2>{c["sesiones_title"]}</h2><p>{c["sesiones_intro"]}</p></div></div>\n'
            f'<aside class="session-zero"><strong>{zero["title"]} · {zero["hours"]}</strong><p>{zero["text"]}</p></aside>\n'
            f'<div class="project-grid">{sessions}</div></section>\n'
            f'<section class="section method" id="seguridad"><div class="wrap"><div class="section-head"><div class="eyebrow">{c["seguridad_label"]}</div><div><h2>{c["seguridad_title"]}</h2><p>{c["seguridad_intro"]}</p></div></div>\n'
            f'<div class="table-wrap"><table class="doses"><tbody>{security}</tbody></table></div><div class="prose"><p>{c["seguridad_example"]}</p></div></div></section>\n'
            f'<section class="section wrap" id="antes"><div class="section-head"><div class="eyebrow">{c["antes_label"]}</div><div><h2>{c["antes_title"]}</h2><p>{c["antes_intro"]}</p></div></div>\n'
            f'<ol class="steps">{steps}</ol><div class="requisitos"><strong>{c["requisitos_title"]}</strong><ul>{reqs}</ul></div></section>\n'
            f'<section class="section wrap" id="evaluacion"><div class="section-head"><div class="eyebrow">{c["evaluacion_label"]}</div><div><h2>{c["evaluacion_title"]}</h2><p>{c["evaluacion_intro"]}</p></div></div>\n'
            f'<ol class="criteria">{criteria}</ol><p class="end-note">{c["evaluacion_note"]}</p></section>\n'
            f'<section class="section wrap" id="proyectos"><div class="section-head"><div class="eyebrow">{c["proyectos_label"]}</div><div><h2>{c["proyectos_title"]}</h2><p>{c["proyectos_intro"]}</p></div></div>\n'
            f'<div class="table-wrap"><table class="register"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div><p class="empty">{c["proyectos_empty"]}</p></section>\n'
            f'<section class="section wrap faq" id="preguntas"><div class="section-head"><div class="eyebrow">{c["preguntas_label"]}</div><h2>{c["preguntas_title"]}</h2></div>{faqs}</section>\n'
            f'<section class="section bio" id="facilitar"><div class="wrap"><div class="section-head"><div class="eyebrow">{c["facilitar_label"]}</div><h2>{c["facilitar_title"]}</h2></div><div class="prose"><p>{c["facilitar_intro"]}</p><ul>{facil}</ul><blockquote class="callout">{c["facilitar_callout"]}</blockquote></div></div></section>\n'
            f'<section class="section wrap" id="charla"><div class="section-head"><div class="eyebrow">{c["charla_label"]}</div><div><h2>{c["charla_title"]}</h2><p>{c["charla_text"]}</p><div class="actions"><a class="button secondary" href="../{talk["filename"]}">{c["charla_button"]}</a>{recording}</div></div></div></section>\n'
            f'</main>\n'
            f'<footer class="wrap"><div class="footer"><div><strong>{c["footer"]}</strong><br>Arturo Sánchez Pineda · Instituto de Ingeniería, Venezuela<small>{c["footer_note"]}{pending}</small></div><a href="{LINKS["repo"]}">{c["repo_label"]} ↗</a></div></footer>\n'
            f'</body></html>')
    return head_html + body

if __name__ == '__main__':
    for c in (ES,EN):
        (ROOT/c['filename']).write_text(render(c),encoding='utf-8')
        (ROOT/'content'/f'long-version-{c["lang"]}.md').write_text(export_text(c),encoding='utf-8')
        (ROOT/'assets'/c['ics']).write_bytes(calendar(c).encode('utf-8'))
    (ROOT/'escuela').mkdir(exist_ok=True)
    for c in (SCHOOL.ES, SCHOOL.EN):
        (ROOT/'escuela'/c['filename']).write_text(render_school(c),encoding='utf-8')
    print('Generated index.html, en.html, both long-form Markdown editions, the two .ics calendar files and escuela/index.html + escuela/en.html.')
