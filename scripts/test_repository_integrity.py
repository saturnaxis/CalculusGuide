"""Source-level checks across both consolidated instructional documents."""
import re
import unittest
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser
from release_metadata import ROOT

class LocalResources(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('src', 'href') and value and not re.match(r'^(?:[a-z]+:|//|#)', value):
                self.paths.append(value.split('#')[0])

class RepositoryIntegrity(unittest.TestCase):
    def test_public_references(self):
        pages = list((ROOT/'Preamble').rglob('*.md')) + list((ROOT/'Chapter01').glob('*.md')) + [ROOT/'home.md', ROOT/'references.md']
        texts = {p: p.read_text(encoding='utf-8') for p in pages}
        labels = Counter(label for text in texts.values() for label in re.findall(r'^\(([^)]+)\)=$', text, re.M))
        self.assertTrue(all(n == 1 for n in labels.values()))
        for path, text in texts.items():
            for role in re.findall(r'\{ref\}`([^`]+)`', text):
                target = role.split('<')[-1].rstrip('>').strip()
                self.assertEqual(labels[target], 1, (path, target))
            for target in re.findall(r'\]\(([^)]+)\)', text):
                self.assertNotIn(target, labels, (path, target, 'Use an explicit ref role'))
            for target in re.findall(r'^```\{include\}\s+([^\n]+)', text, re.M):
                self.assertTrue((path.parent/target.strip()).is_file(), (path, target))
    def test_standalone_resources(self):
        for page in (ROOT/'_extras').rglob('*.html'):
            parser = LocalResources()
            parser.feed(page.read_text(encoding='utf-8'))
            for target in parser.paths:
                self.assertTrue((page.parent/target).is_file(), (page, target))
    def test_ci_discovers_javascript_suites(self):
        workflow = (ROOT/'.github/workflows/ci.yml').read_text(encoding='utf-8')
        self.assertIn('for suite in scripts/test_*.js; do', workflow)
        self.assertIn('node "$suite"', workflow)
        self.assertIn('set -euo pipefail', workflow)
