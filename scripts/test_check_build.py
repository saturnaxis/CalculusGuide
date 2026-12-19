"""Synthetic HTML regression tests for post-build practice checks."""
import tempfile
import unittest
from pathlib import Path
from bs4 import BeautifulSoup
from check_build import verify_practice, PRACTICE_PAGES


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
        self.images = ''.join(f'<figure><img src="_static/figures/{name}" alt="Diagram"></figure>' for name in self.figures)
        self.box = '<div class="exercise practice"><p class="admonition-title">Practice problem 1 — Example</p><details class="etamu-dropdown"><summary>Solution</summary><div class="sd-summary-content"><p>Explain the result.</p></div></details></div>'
        self.math = r'<div class="amsmath">\begin{align}\sin \cos \tan \csc \sec \cot\end{align}</div>'

    def check(self, name='numbers', box=None, images=None, math=None):
        html = '<article class="bd-article">' + (self.box if box is None else box) + (self.images if images is None else images) + (self.math if math is None else math) + '</article>'
        verify_practice(BeautifulSoup(html, 'html.parser'), name, 1, self.figures if name == 'numbers' else (), self.page, self.base)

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
        with self.assertRaisesRegex(AssertionError, 'expected one solution'):
            self.check(box=self.box.replace('etamu-dropdown', 'other'))

    def test_counts(self):
        self.assertEqual(sum(count for count, _ in PRACTICE_PAGES.values()), 94)
        with self.assertRaisesRegex(AssertionError, 'expected 1 practice problems'):
            self.check(box='')


if __name__ == '__main__':
    unittest.main()
