"""Source-level checks; not a substitute for rendered accessibility testing."""
from pathlib import Path
import re
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

class Markup(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.tags = []; self.feed(source)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

class ChapterAccessibility(unittest.TestCase):
    def test_figures_and_frames(self):
        chapter = ROOT / 'Chapter01'
        titles = set()
        for path in chapter.glob('*.md'):
            text = path.read_text()
            for match in re.finditer(r'\{figure\} (\S+)\n((?::[^\n]+\n)+)', text):
                self.assertTrue((chapter / match[1]).is_file())
                self.assertRegex(match[2], r':alt: \S+')
            for frame in re.findall(r'<iframe[^>]+>', text):
                attrs = Markup(frame).tags[0][1]
                self.assertTrue(attrs['title'].strip()); self.assertNotIn(attrs['title'], titles)
                titles.add(attrs['title'])
                target = ROOT / '_extras' / attrs['src'].removeprefix('../')
                self.assertTrue(target.is_file())
                tags = Markup(target.read_text()).tags
                labels = {a.get('for') for t,a in tags if t == 'label'}
                for tag, a in tags:
                    if tag in ('input','select'):
                        self.assertIn(a['id'], labels)
                    if tag == 'svg':
                        self.assertTrue(a.get('aria-label'))
                self.assertTrue(any(a.get('aria-live') == 'polite' for _,a in tags))
        self.assertEqual(len(titles), 10)

    def test_reference_targets(self):
        labels = []
        for folder in ('Chapter01','Preamble'):
            for p in (ROOT / folder).rglob('*.md'):
                labels.extend(re.findall(r'^\(([^)]+)\)=$', p.read_text(), re.M))
        for p in (ROOT / 'Chapter01').glob('*.md'):
            for ref in re.findall(r'\{ref\}`([^`]+)`', p.read_text()):
                self.assertEqual(labels.count(ref.split('<')[-1].rstrip('>')), 1, ref)
