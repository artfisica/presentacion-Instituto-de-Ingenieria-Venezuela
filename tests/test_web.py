import unittest
from unittest.mock import patch
from web import build


class EventTest(unittest.TestCase):
    def test_event_change_updates_both_languages_and_calendars(self):
        with patch.dict(build.EVENT, {'start': '2026-10-22T14:15:00+00:00'}):
            for content, date, time in (
                (build.ES, 'Jueves 22 de octubre de 2026', '10:15 a. m.'),
                (build.EN, 'Thursday 22 October 2026', '10:15 a.m.'),
            ):
                with self.subTest(lang=content['lang']):
                    page = build.render(content)
                    long = build.export_text(content)
                    calendar = build.calendar(content).replace('\r\n ', '')
                    self.assertIn(date, page)
                    self.assertIn(date, long)
                    self.assertIn(time, page)
                    metadata = build.event_content(content)['description']
                    self.assertIn(date.lower(), metadata.lower())
                    self.assertIn(time, metadata)
                    self.assertIn('14:15 UTC', page)
                    self.assertIn(time, calendar)
                    self.assertIn('DTSTART:20261022T141500Z', calendar)
                    self.assertIn('DTEND:20261022T151500Z', calendar)
                    self.assertNotIn('9:00', page)
                    self.assertNotIn('9:00', calendar)
                    self.assertNotIn('13:00 UTC', long)

    def test_midnight_and_noon_use_correct_period(self):
        for hour, es, en in ((0, '12:05 a. m.', '12:05 a.m.'),
                             (12, '12:05 p. m.', '12:05 p.m.')):
            with patch.dict(build.EVENT, {'start': f'2026-10-21T{hour:02d}:05:00-04:00'}):
                self.assertIn(es, build.event_chip(build.ES))
                self.assertIn(en, build.event_chip(build.EN))


class SchoolTest(unittest.TestCase):
    def test_school_pages_render_in_both_languages_with_pending_fields(self):
        for content, pending, title in ((build.SCHOOL.ES, 'fechas por anunciar', 'Sesión 1'),
                                        (build.SCHOOL.EN, 'dates to be announced', 'Session 1')):
            with self.subTest(lang=content['lang']):
                page = build.render_school(content)
                self.assertIn(pending, page)
                self.assertIn(title, page)
                self.assertEqual(page.count('class="project session"'), 4)
                self.assertIn('id="seguridad"', page)
                self.assertIn('../assets/style.css', page)

    def test_school_dates_and_registration_replace_the_pending_texts(self):
        dates = ['2027-02-03', '2027-02-10', '2027-02-17', '2027-02-24']
        with patch.dict(build.COURSE, {'dates': dates, 'registration': 'https://example.org/inscripcion'}):
            es = build.render_school(build.SCHOOL.ES)
            en = build.render_school(build.SCHOOL.EN)
            self.assertIn('miércoles 3 de febrero de 2027', es)
            self.assertIn('Wednesday 3 February 2027', en)
            self.assertIn('https://example.org/inscripcion', es)
            self.assertNotIn('fechas por anunciar', es)
            self.assertNotIn('dates to be announced', en)

    def test_talk_page_in_past_mode_shows_materials_instead_of_connection(self):
        with patch.dict(build.EVENT, {'held': True, 'recording': 'https://example.org/grabacion'}):
            page = build.render(build.ES)
            self.assertIn('Charla realizada', page)
            self.assertIn('https://example.org/grabacion', page)
            self.assertNotIn('charla.ics', page.split('<main')[1])
        with patch.dict(build.EVENT, {'held': False}):
            page = build.render(build.ES)
            self.assertIn('charla.ics', page)
