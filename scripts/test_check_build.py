"""Synthetic HTML regression tests for post-build practice checks."""
import tempfile
import unittest
from pathlib import Path
from bs4 import BeautifulSoup
from check_build import verify_derivative_section, verify_practice, PRACTICE_PAGES, WORKED_COUNTS
from release_metadata import ROOT
import re


class PracticeChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.page = self.base / 'page.html'
        self.figures = PRACTICE_PAGES['numbers'][1]
        folder = self.base / '_static/figures'
        folder.mkdir(parents=True)
        for name in self.figures:
            (folder / name).touch()
        self.images = ''.join(f'<figure><img src="_static/figures/{name}" alt="Diagram"><figcaption>Diagram caption</figcaption></figure>' for name in self.figures)
        self.box = '<div class="exercise practice"><p class="admonition-title">Worked problems</p><details class="etamu-dropdown"><summary>Solution 1</summary><div class="sd-summary-content"><p>Explain the result.</p></div></details></div><div class="exercise practice"><p class="admonition-title">Independent practice problems</p><details class="etamu-dropdown"><summary>Answers</summary><div class="sd-summary-content"><ol><li>1</li><li>2</li></ol></div></details></div>'
        self.math = r'<div class="amsmath">\begin{align}\sin \cos \tan \csc \sec \cot\end{align}</div>'

    def check(self, name='numbers', box=None, images=None, math=None):
        html = '<article class="bd-article">' + (self.box if box is None else box) + (self.images if images is None else images) + (self.math if math is None else math) + '</article>'
        verify_practice(BeautifulSoup(html, 'html.parser'), name, 3, self.figures if name == 'numbers' else (), self.page, self.base)

    def test_single_align_grid(self):
        self.check('trigonometric-functions')

    def test_missing_definition(self):
        with self.assertRaisesRegex(AssertionError, 'six trigonometric'):
            self.check('trigonometric-functions', math=self.math.replace(r'\cot', ''))

    def test_figures(self):
        self.check()
        with self.assertRaisesRegex(AssertionError, 'not embedded'):
            self.check(images=self.images.replace(self.figures[0], 'other.png'))
        with self.assertRaisesRegex(AssertionError, 'alternative text'):
            self.check(images=self.images.replace('alt="Diagram"', 'alt=""'))
        (self.base / '_static/figures' / self.figures[0]).unlink()
        with self.assertRaisesRegex(AssertionError, 'missing static figure'):
            self.check()

    def test_dropdown(self):
        with self.assertRaisesRegex(AssertionError, 'collapsed'):
            self.check(box=self.box.replace('<details ', '<details open '))
        with self.assertRaisesRegex(AssertionError, 'narrative'):
            self.check(box=self.box.replace('Explain the result.', ''))
        with self.assertRaisesRegex(AssertionError, 'incorrect worked solution count'):
            self.check(box=self.box.replace('etamu-dropdown', 'other'))

    def test_no_figures_required(self):
        self.check("vectors", images="")

    def test_caption(self):
        with self.assertRaisesRegex(AssertionError, "missing figure caption"):
            self.check(images=self.images.replace("Diagram caption", ""))

    def test_source_inventory(self):
        for name, (count, figures) in PRACTICE_PAGES.items():
            with self.subTest(page=name):
                path = ROOT / "Preamble/Foundations" / (name + ".md")
                source = path.read_text(encoding="utf-8")
                independent = count - WORKED_COUNTS[name]
                self.assertEqual(source.count("```{dropdown} Solution"), count-independent)
                self.assertEqual(source.count("```{dropdown} Answers"), 1)
                self.assertEqual(len(re.findall(r"^\*\*\d+\. ", source.split("````{admonition} Worked problems",1)[1], re.M)), count)
                self.assertEqual(tuple(re.findall(r"\{figure\} .*?/([^/\n]+\.png)", source)), figures)
                for filename in figures:
                    self.assertTrue((ROOT / "_static/figures" / filename).is_file())

    def test_counts(self):
        self.assertEqual(sum(count for count, _ in PRACTICE_PAGES.values()), 202)
        with self.assertRaisesRegex(AssertionError, 'expected two exercise groups'):
            self.check(box='')


class DerivativeHeadingChecks(unittest.TestCase):
    def check(self, alias=True, number="2.1.", heading="h2", contents=True, frame=True):
        anchor = '<span id="derivative"></span>' if alias else ''
        section_id = 'the-derivative' if alias else 'derivative'
        num = f'<span class="section-number">{number}</span>' if number else ''
        iframe = '<iframe src="../_static/interactives/secant-tangent.html"></iframe>' if frame else ''
        toc = f'<li class="toc-entry"><a href="#{section_id}">The Derivative</a></li>' if contents else ''
        html = f'<article class="bd-article"><section id="{section_id}">{anchor}<{heading}>{num} The Derivative</{heading}>{iframe}</section></article>{toc}'
        verify_derivative_section(BeautifulSoup(html, 'html.parser'))

    def test_both_anchor_forms(self):
        self.check()
        self.check(alias=False)

    def test_wrong_or_missing_number(self):
        for number in ('2.2.', ''):
            with self.assertRaisesRegex(AssertionError, 'Wrong derivative section numbering'):
                self.check(number=number)

    def test_wrong_heading(self):
        with self.assertRaisesRegex(AssertionError, 'direct H2'):
            self.check(heading='h3')

    def test_missing_contents_or_frame(self):
        with self.assertRaisesRegex(AssertionError, 'Contents link'):
            self.check(contents=False)
        with self.assertRaisesRegex(AssertionError, 'interactive'):
            self.check(frame=False)


if __name__ == '__main__':
    unittest.main()
