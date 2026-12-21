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
        pages = list((ROOT/'Preamble').rglob('*.md')) + list((ROOT/'Chapter01').glob('*.md')) + [ROOT/'home.md', ROOT/'references.md'] + list((ROOT/'Chapter02').glob('*.md'))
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
    def test_admonition_fences(self):
        pages = [p for folder in ('Preamble', 'Chapter01', 'Chapter02') for p in (ROOT/folder).rglob('*.md')]
        pages += [ROOT/'home.md', ROOT/'references.md', ROOT/'Design/STYLE_DEMO.md']
        for path in pages:
            stack = []
            for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                self.assertIsNone(re.match(r'^:{3,}\{(?:admonition|tip|note|warning|important|caution|attention|hint|seealso|danger|error)\}', line), (path, number))
                match = re.fullmatch(r'(`{3,})(.*)', line)
                if not match:
                    continue
                fence, tail = match.groups()
                if not tail.strip():
                    self.assertTrue(stack, (path, number, 'unmatched closing fence'))
                    self.assertEqual(len(fence), stack.pop(), (path, number))
                else:
                    self.assertTrue(not stack or len(fence) < stack[-1], (path, number, 'outer fence must be longer'))
                    stack.append(len(fence))
                    self.assertIsNone(re.match(r'\{(?:tip|note|warning|important|caution|attention|hint|seealso|danger|error)\}\s+\S', tail), (path, number))
                    self.assertFalse(tail.startswith('{admonition} Tip —'), (path, number))
            self.assertFalse(stack, path)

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

    def test_digital_reference_organization(self):
        chapter = ROOT / 'Chapter01'
        index = (chapter / 'index.md').read_text(encoding='utf-8')
        expected = ['introduction-to-limits.md', 'limit-laws.md', 'trigonometric-limits.md', 'infinite-limits.md', 'continuity.md', 'formal-definition.md', 'applications-of-limits.md']
        self.assertEqual(re.findall(r'^`{3,}\{include\}\s+([^\n]+)', index, re.M), expected)
        self.assertFalse((chapter / 'review.md').exists())
        self.assertNotIn('limits-chapter-review', index)
        for name in expected:
            text = (chapter / name).read_text(encoding='utf-8')
            self.assertEqual(text.count('```{dropdown} Answers'), 1, name)
            self.assertEqual(len(re.findall(r'^```\{dropdown\} Solution \d+', text, re.M)), 4, name)
        for folder in ROOT.glob('Chapter[0-9][0-9]'):
            for page in folder.glob('*.md'):
                text = page.read_text(encoding='utf-8')
                self.assertIsNone(re.search(r'^(?:#{1,6}\s+|`{3,}\{admonition\}\s+)(?:Chapter (?:review|summary|glossary)|Glossary|Cumulative chapter practice)\b', text, re.M | re.I), page)

    def test_derivative_section_infrastructure(self):
        from check_repo import count_include
        chapter = ROOT / 'Chapter02'
        index = (chapter / 'index.md').read_text(encoding='utf-8')
        section = (chapter / 'derivatives.md').read_text(encoding='utf-8')
        self.assertEqual(count_include(index, 'derivatives.md'), 1)
        self.assertTrue(section.startswith('(derivative)=\n## The Derivative\n'))
        self.assertEqual(len(re.findall(r'^## ', section, re.M)), 1)
        self.assertNotRegex(section, r'(?m)^# ')
        self.assertIn('[The Derivative](#derivative)', index)
        self.assertIn('../_static/interactives/secant-tangent.html', section)
        for match in re.finditer(r'^### ', section, re.M):
            self.assertRegex(section[:match.start()], r'\(derivative-[^)]*\)=\n$')
