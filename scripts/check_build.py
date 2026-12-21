"""Check public HTML and relative resources after Jupyter Book build."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
import sys
import yaml
from bs4 import BeautifulSoup
from release_metadata import ROOT, read_version

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
    def handle_starttag(self, tag, attrs):
        for name, val in attrs:
            if name in ("href", "src", "poster") and val:
                self.urls.append(val)

# Expected practice and illustration inventory for all Foundations pages.
PRACTICE_PAGES = {
    'mathematical-modeling': (6, ('model-residual.png',)),
    'dimensional-analysis': (6, ()),
    'approximations': (6, ('small-angle-error.png',)),
    'cumulative-practice': (8, ()),

    'algebra': (10, ('algebra-factoring-area.png', 'algebra-completing-square.png')),
    'analytic-geometry': (15, ('conic-sections.png',)),
    'complex-numbers': (14, ('complex-polar.png', 'complex-rotation.png')),
    'coordinate-systems': (12, ('polar-coordinates.png', 'spatial-coordinates.png')),
    'equations': (10, ('equations-sign-chart.png', 'equations-line-intersection.png')),
    'exponentials-logarithms': (13, ('exp-log.png',)),
    'functions': (10, ('composition-paths.png', 'inverse-reflection.png')),
    'numbers': (8, ('number-line-intervals.png', 'absolute-value-distance.png')),
    'polynomials-rationals': (9, ('polynomial-root-multiplicity.png', 'polynomial-rational.png', 'rational-oblique-asymptote.png')),
    'sums-products': (14, ('telescoping-cancellation.png',)),
    'trigonometric-applications': (16, ('outside-altitude.png', 'trig-rotations.png', 'phase-sum.png')),
    'trigonometric-functions': (13, ('one-radian.png', 'unit-projections.png', 'trig-six-functions.png', 'quadrant-directions.png')),
    'trigonometric-identities': (18, ('angle-reflection.png', 'complements.png')),
    'vectors': (14, ('vector-components.png', 'vector-projection.png', 'vector-cross-product.png')),
}


WORKED_COUNTS = {'analytic-geometry': 5, 'functions': 3, 'coordinate-systems': 4, 'exponentials-logarithms': 4, 'complex-numbers': 4, 'equations': 3, 'sums-products': 4, 'vectors': 3, 'algebra': 3, 'approximations': 2, 'trigonometric-identities': 5, 'trigonometric-functions': 4, 'numbers': 2, 'mathematical-modeling': 2, 'polynomials-rationals': 3, 'dimensional-analysis': 2, 'cumulative-practice': 3, 'trigonometric-applications': 6}


def verify_practice(content, name, count, figures, path, base, article=None):
    if article is None:
        article = content.select_one("article.bd-article")
    assert article is not None, f"{name}: missing article"
    boxes = article.select(".exercise.practice")
    assert len(boxes) == 2, f"{name}: expected two exercise groups"
    worked = WORKED_COUNTS[name] if count == PRACTICE_PAGES[name][0] else count - 2
    independent = count - worked
    for box, title in zip(boxes, ("Worked problems", "Independent practice problems")):
        assert box.select_one(".admonition-title").get_text(strip=True) == title
    solutions = boxes[0].select("details.etamu-dropdown")
    assert len(solutions) == worked, f"{name}: incorrect worked solution count"
    keys = boxes[1].select("details.etamu-dropdown")
    assert len(keys) == 1, f"{name}: expected one answer key"
    for solution, label in zip(solutions + keys, [f"Solution {i}" for i in range(1, worked+1)] + ["Answers"]):
        assert not solution.has_attr("open"), f"{name}: dropdown must start collapsed"
        assert solution.summary and solution.summary.get_text(strip=True) == label
        assert solution.select_one(".sd-summary-content").get_text(strip=True), f"{name}: missing narrative"
    assert len(keys[0].select("ol > li")) == independent, f"{name}: incorrect answer count"
    images = article.select("figure img")
    assert len(images) >= len(figures), f"{name}: missing expected illustrations"
    for filename in figures:
        assert (base / "_static/figures" / filename).is_file(), f"{name}: missing static figure {filename}"
        matches = [img for img in images if Path(unquote(urlsplit(img.get("src", "")).path)).name == filename]
        assert matches, f"{name}: figure {filename} not embedded in article"
        for img in matches:
            caption = img.find_parent("figure").find("figcaption")
            assert caption and caption.get_text(strip=True), f"{name}: missing figure caption for {filename}"
            assert img.get("alt", "").strip(), f"{name}: missing alternative text for {filename}"
            target = path.parent / unquote(urlsplit(img["src"]).path)
            assert target.is_file(), f"{name}: broken figure reference {img['src']}"
    if name == "trigonometric-functions":
        # One compact align grid now contains all six definitions.
        commands = (r"\sin", r"\cos", r"\tan", r"\csc", r"\sec", r"\cot")
        assert any(all(command in block.get_text() for command in commands)
                   for block in article.select(".amsmath, .math")), (
            f"{name}: missing mathematical grid containing all six trigonometric definitions"
        )


def verify_derivative_section(soup):
    target = soup.select_one("article.bd-article #derivative")
    assert target is not None, "Missing derivative section label"
    section = target if target.name == "section" else target.find_parent("section")
    assert section is not None and section.get("id"), "Detached derivative section label"
    title = section.find("h2", recursive=False)
    assert title is not None, "Derivative section must have a direct H2 heading"
    number = title.select_one(".section-number")
    actual = number.get_text(strip=True).rstrip(".") if number else None
    assert actual == "2.1", f"Wrong derivative section numbering: {actual!r}; expected 2.1"
    assert soup.select_one(f'.toc-entry a[href="#{section["id"]}"]'), "Missing derivative Contents link"
    assert section.select_one('iframe[src="../_static/interactives/secant-tangent.html"]'), "Missing secant-tangent interactive"


def main():
    base = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT / "_build/html"
    for name in ("index.html", "home.html", "Preamble/Foundations/index.html", "_static/custom.css", "_static/calculus.css", "_static/figures.css", "_static/media.css", "_static/frame-size.js", "_static/interactives/interactive.css", "_static/interactives/measure-frame.js", "_static/interactives/secant-tangent.html", "_static/interactives/secant-tangent.js", "_static/interactives/function-transform.html", "_static/interactives/function-transform.css", "_static/interactives/function-transform.js", "_static/figures/polynomial-rational.png", '_static/interactives/unit-circle.html', '_static/interactives/sinusoid.html', '_static/interactives/beats.html', '_static/interactives/trigonometry.js', '_static/interactives/trigonometry.css', '_static/figures/exp-log.png', '_static/figures/trig-six-functions.png', '_static/figures/trig-rotations.png', '_static/figures/conic-sections.png', '_static/interactives/vector-addition.html', '_static/interactives/complex-product.html', '_static/interactives/algebra-planes.js', '_static/interactives/algebra-planes.css'):
        assert (base / name).is_file(), f"Missing build output: {name}"
    assert not (base / "Chapter02/derivatives.html").exists(), "Prototype published separately"
    if int(read_version().split(".")[1]) >= 2:
        chapter2 = BeautifulSoup((base / "Chapter02/index.html").read_text(encoding="utf-8"), "html.parser")
        assert chapter2.select_one("article.bd-article #chapter-differentiation")
        verify_derivative_section(chapter2)
        home2 = BeautifulSoup((base / "home.html").read_text(encoding="utf-8"), "html.parser")
        assert home2.select_one('article.bd-article a[href="Chapter02/index.html"]')
    for excluded in ("Design", "scripts", "media", "book", "README.html", "LICENSE.html"):
        assert not (base / excluded).exists(), f"Non-public repo content leaked: {excluded}"
    # Verify actual rendered chapter/section numbering, including future parts.
    toc = yaml.safe_load((ROOT / "_toc.yml").read_text(encoding="utf-8"))
    chapter = 0
    def verify_number(entry, expected=None):
        page = base / (entry["file"] + ".html")
        soup = BeautifulSoup(page.read_text(encoding="utf-8"), "html.parser")
        h1 = soup.select_one("article.bd-article h1")
        assert h1 is not None, f"Missing article H1: {page}"
        num = h1.select_one(".section-number")
        actual = num.get_text(strip=True).rstrip(".") if num else None
        assert actual == expected, f"Unexpected numbering in {page}: {actual} != {expected}"
        for i, section in enumerate(entry.get("sections", []), 1):
            verify_number(section, f"{expected}.{i}" if expected else None)
    for part in toc["parts"]:
        for entry in part["chapters"]:
            if part.get("numbered"):
                chapter += 1
                verify_number(entry, str(chapter))
            else:
                verify_number(entry)
    if any(entry["file"] == "Chapter01/index"
           for part in toc["parts"] for entry in part["chapters"]):
        home = BeautifulSoup((base / "home.html").read_text(encoding="utf-8"), "html.parser")
        chapter_page = BeautifulSoup((base / "Chapter01/index.html").read_text(encoding="utf-8"), "html.parser")
        assert chapter_page.select_one("article.bd-article #chapter-limits"), "Missing canonical Chapter 1 anchor"
        assert home.select_one('article.bd-article a[href="Chapter01/index.html"]'), "Missing rendered home link to Chapter 1"
        sidebar = home.select_one('li.toctree-l1 a[href="Chapter01/index.html"]')
        assert sidebar and sidebar.get_text(strip=True) == "1. Limits and Continuity", "Chapter 1 sidebar numbering incorrect"
        foundations = home.select_one('li.toctree-l1 a[href="Preamble/Foundations/index.html"]')
        assert foundations and not foundations.find_parent("li").select("li.toctree-l2"), "Foundations must not have sidebar children"
        assert not sidebar.find_parent("li").select("li.toctree-l2"), "Numbered chapter has sidebar children"
        assert not (base / "Chapter01/limit-laws.html").exists(), "Section fragment published separately"
        assert not (base / "Chapter01/introduction-to-limits.html").exists(), "Section fragment published separately"
        assert not (base / "Chapter01/trigonometric-limits.html").exists(), "Section fragment published separately"
        assert not (base / "Chapter01/infinite-limits.html").exists(), "Section fragment published separately"
        assert not (base / "Chapter01/continuity.html").exists(), "Section fragment published separately"
        assert not (base / "Chapter01/formal-definition.html").exists(), "Section fragment published separately"
        for label, heading, expected in [("limits-formal-definition", "h2", "1.6"), ("limits-formal-finite", "h3", "1.6.1"), ("limits-formal-delta", "h3", "1.6.2"), ("limits-formal-proofs", "h3", "1.6.3"), ("limits-formal-variants", "h3", "1.6.4"), ("limits-formal-physics", "h3", "1.6.5"), ("limits-formal-practice", "h3", "1.6.6"), ("limits-continuity", "h2", "1.5"), ("limits-continuity-point", "h3", "1.5.1"), ("limits-discontinuities", "h3", "1.5.2"), ("limits-continuity-laws", "h3", "1.5.3"), ("limits-continuity-theorems", "h3", "1.5.4"), ("limits-continuity-physics", "h3", "1.5.5"), ("limits-continuity-practice", "h3", "1.5.6"), ("limits-infinite", "h2", "1.4"), ("limits-infinite-behavior", "h3", "1.4.1"), ("limits-vertical-asymptotes", "h3", "1.4.2"), ("limits-end-behavior", "h3", "1.4.3"), ("limits-infinity-methods", "h3", "1.4.4"), ("limits-infinity-physics", "h3", "1.4.5"), ("limits-infinity-practice", "h3", "1.4.6"), ("limits-trigonometric", "h2", "1.3"), ("limits-trig-radians", "h3", "1.3.1"), ("limits-squeeze", "h3", "1.3.2"), ("limits-trig-sine", "h3", "1.3.3"), ("limits-trig-derived", "h3", "1.3.4"), ("limits-trig-physics", "h3", "1.3.5"), ("limits-trig-practice", "h3", "1.3.6"), ("limits-introduction", "h2", "1.1"), ("limits-laws", "h2", "1.2"), ("limits-law-rules", "h3", "1.2.1"), ("limits-direct-substitution", "h3", "1.2.2"), ("limits-indeterminate-factoring", "h3", "1.2.3"), ("limits-rationalization", "h3", "1.2.4"), ("limits-method-selection", "h3", "1.2.5"), ("limits-laws-practice", "h3", "1.2.6")] + [
            ("limits-" + suffix, "h3", f"1.1.{i}") for i, suffix in enumerate(
                ("finite-change", "notation", "graphical", "numerical", "one-sided", "nonexistence", "practice"), 1)]:
            target = chapter_page.select_one(f"article.bd-article #{label}")
            assert target, f"Missing chapter section label: {label}"
            section = target if target.name == "section" else target.find_parent("section")
            assert section and section.get("id"), f"Detached chapter section label: {label}"
            title = section.find(heading, recursive=False)
            assert title, f"Wrong heading level: {label}"
            number = title.select_one(".section-number")
            assert number and number.get_text(strip=True).rstrip(".") == expected, f"Wrong section numbering: {label}"
            assert chapter_page.select_one(f'.toc-entry a[href="#{section["id"]}"]'), f"Missing Contents link: {label}"
        if (ROOT / "Chapter01/applications-of-limits.md").is_file():
            assert not (base / "Chapter01/applications-of-limits.html").exists()
            for label, level, expected in [("limits-applications", "h2", "1.7"), ("limits-applications-rates", "h3", "1.7.1"), ("limits-applications-local", "h3", "1.7.2"), ("limits-applications-regimes", "h3", "1.7.3"), ("limits-applications-sums", "h3", "1.7.4"), ("limits-applications-validation", "h3", "1.7.5"), ("limits-applications-practice", "h3", "1.7.6")]:
                target = chapter_page.select_one(f"article.bd-article #{label}")
                assert target, f"Missing section label: {label}"
                section = target if target.name == "section" else target.find_parent("section")
                assert section and section.get("id")
                title = section.find(level, recursive=False)
                assert title and title.select_one(".section-number").get_text(strip=True).rstrip(".") == expected
                assert chapter_page.select_one(f'.toc-entry a[href="#{section["id"]}"]')
        tables = chapter_page.select("article.bd-article table")
        matches = [t for t in tables if "0.000419" in t.get_text() and "0.00679" in t.get_text()]
        assert len(matches) == 1, "Small-angle error table missing or not rendered as a table"
        rows = matches[0].select("tr")
        assert len(rows) == 4 and all(len(r.find_all(["th", "td"], recursive=False)) == 5 for r in rows), "Small-angle table dimensions incorrect"
        for heading in chapter_page.select("article.bd-article h2, article.bd-article h3"):
            assert not heading.find_parent(class_="admonition"), "Chapter heading nested in admonition"
            assert "background" not in heading.get("style", "").lower(), "Unexpected inline heading background"
    identities = BeautifulSoup((base / "Preamble/Foundations/index.html").read_text(encoding="utf-8"), "html.parser")
    article = identities.select_one("article.bd-article")
    for label in ("reciprocal","pythagorean","symmetry","cofunction","addition","double","power","half","products","sums","harmonics","tangent-half","derivations","practice"):
        anchor = "trig-id-" + label
        assert article.find(id=anchor), f"Missing canonical identity reference: {anchor}"
        target = article.find(id=anchor)
        section = target if target.name == "section" else target.find_parent("section")
        assert section and section.get("id"), f"Heading anchor detached: {anchor}"
        assert identities.select_one(f'.toc-entry a[href="#{section["id"]}"]'), anchor
    assert not article.select_one("#formula-index")
    labels = {'numbers': 'foundations-numbers', 'algebra': 'foundations-algebra', 'equations': 'foundations-equations', 'functions': 'foundations-functions', 'polynomials-rationals': 'foundations-polynomials', 'exponentials-logarithms': 'foundations-exponentials', 'trigonometric-functions': 'foundations-trig', 'trigonometric-identities': 'foundations-trig-identities', 'trigonometric-applications': 'foundations-trig-applications', 'analytic-geometry': 'foundations-geometry', 'coordinate-systems': 'foundations-coordinates', 'vectors': 'foundations-vectors', 'complex-numbers': 'foundations-complex', 'sums-products': 'foundations-sums', 'mathematical-modeling': 'foundations-modeling', 'dimensional-analysis': 'foundations-dimensions', 'approximations': 'foundations-approximations', 'cumulative-practice': 'foundations-cumulative'}
    path = base / "Preamble/Foundations/index.html"
    for name, (count, figures) in PRACTICE_PAGES.items():
        assert not (path.parent / (name + ".html")).exists(), f"Separate topic published: {name}"
        target = article.find(id=labels[name])
        assert target, f"Missing Foundations topic: {name}"
        section = target if target.name == "section" else target.find_parent("section")
        assert section and section.find("h2", recursive=False), f"Wrong topic heading: {name}"
        assert identities.select_one(f'.toc-entry a[href="#{section["id"]}"]'), f"Missing topic Contents link: {name}"
        verify_practice(identities, name, count, figures, path, base, article=section)
    assert len(article.select(".exercise.practice")) == 36
    assert not article.select(".section-number")
    # Standalone iframe scripts and styles must not leak into ordinary pages.
    for page in base.rglob("*.html"):
        if "_static" in page.relative_to(base).parts or "_downloads" in page.relative_to(base).parts:
            continue
        soup = BeautifulSoup(page.read_text(encoding="utf-8"), "html.parser")
        for node in soup.select("script[src], link[rel=stylesheet]"):
            url = node.get("src") or node.get("href") or ""
            assert "/interactives/" not in url, f"Interactive asset loaded globally: {page} -> {url}"
        assert page.read_text(encoding="utf-8").count("const THEBE_JS_URL") <= 1, f"Duplicate Thebe script in {page}"
    errors=[]
    # Check actual book pages and standalone interactives; skip Sphinx source copies.
    pages=[p for p in base.rglob("*.html") if "_static" not in p.relative_to(base).parts and "_downloads" not in p.relative_to(base).parts]
    pages += list((base / "_static/interactives").rglob("*.html"))
    for page in pages:
        parser=Links()
        parser.feed(page.read_text(encoding="utf-8"))
        for url in parser.urls:
            parsed=urlsplit(url)
            if parsed.scheme or parsed.netloc or not parsed.path: continue
            # Sphinx/project-relative resources should not be root-relative.
            if parsed.path.startswith("/"): continue  # may be an intentional host route
            path=(page.parent / unquote(parsed.path)).resolve()
            if not path.exists(): errors.append(f"{page.relative_to(base)} -> {url}")
    assert not errors, "Missing local resource(s):\n" + "\n".join(errors)
    print(f"Checked {len(pages)} built HTML pages/interactive files; relative resources resolve.")

if __name__ == "__main__":
    main()
