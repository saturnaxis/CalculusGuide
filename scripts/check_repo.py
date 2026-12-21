"""Fail fast on invalid version metadata, missing TOC pages or absent assets."""
from pathlib import Path
import re
import yaml
from release_metadata import ROOT, read_version, is_milestone, milestone_notes

def count_include(source, target):
    """Count complete MyST include directives, independent of fence length."""
    pattern = (r"(?m)^[ \t]*(?P<fence>`{3,}|:{3,})\{include\}[ \t]+"
               + re.escape(target) + r"[ \t]*\r?\n[ \t]*(?P=fence)[ \t]*$")
    return len(re.findall(pattern, source))


def main():
    version = read_version()
    changelog = (ROOT / "Design/CHANGELOG.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## (\d+\.\d+\.\d{2}) — ", changelog, re.M)
    assert headings and headings[0] == version, f"Newest changelog entry must match VERSION: {version}"
    assert len(headings) == len(set(headings)), "Duplicate changelog release"
    if is_milestone(version):
        title, _ = milestone_notes(version)
        print(f"Milestone metadata valid: {title}")
    book = ROOT
    toc = yaml.safe_load((book / "_toc.yml").read_text(encoding="utf-8"))
    parts = toc["parts"]
    assert parts[0]["caption"] == "Preamble" and parts[0]["numbered"] is False
    assert parts[-1]["caption"] == "Reference" and parts[-1]["numbered"] is False
    for part in parts[1:-1]:
        assert part.get("numbered") is True, "Main parts must use automatic numbering"
    seen = set()
    def visit(node):
        if isinstance(node, list):
            for item in node: visit(item)
        elif isinstance(node, dict):
            for key, val in node.items():
                if key in ("file", "root"):
                    assert isinstance(val, str) and not val.startswith("Design/"), "Invalid TOC entry"
                    path = book / val
                    assert any(path.with_suffix(s).is_file() for s in (".md", ".ipynb")), f"Missing TOC page: {val}"
                    assert val not in seen, f"Duplicate TOC page: {val}"
                    seen.add(val)
                else: visit(val)
    visit(toc)
    if int(version.split(".")[1]) >= 1 or "Chapter01/index" in seen:
        assert parts[1]["caption"] == "Single-variable calculus", "Missing first calculus part"
        assert parts[1]["chapters"][0]["file"] == "Chapter01/index", "Chapter 1 must be first numbered chapter"
        chapter = (book / "Chapter01/index.md").read_text(encoding="utf-8")
        assert chapter.startswith("(chapter-limits)=\n# Limits and Continuity\n"), "Canonical Chapter 1 label or H1 changed"
        assert not parts[1]["chapters"][0].get("sections"), "Chapter sections belong in the right Contents sidebar"
        assert "Chapter01/introduction-to-limits" not in seen, "Included section must not be a separate page"
        assert count_include(chapter, "introduction-to-limits.md") == 1
        fragment = (book / "Chapter01/introduction-to-limits.md").read_text(encoding="utf-8")
        assert fragment.startswith("(limits-introduction)=\n## Introduction to Limits\n")
        assert not re.search(r"^# ", fragment, re.M), "Included section must not contain H1"
        foundations = next(entry for entry in parts[0]["chapters"] if entry["file"] == "Preamble/Foundations/index")
        assert not foundations.get("sections"), "Foundations must be one published document"
        assert all(not entry.get("sections") for part in parts[1:-1] for entry in part["chapters"]), "Numbered chapters must not have sidebar children"
        assert "Chapter01/limit-laws" not in seen
        assert count_include(chapter, "limit-laws.md") == 1
        laws = (book / "Chapter01/limit-laws.md").read_text(encoding="utf-8")
        assert laws.startswith("(limits-laws)=\n## Limit Laws and Analytical Methods\n")
        assert not re.search(r"^# ", laws, re.M)
        assert laws.count("```{admonition} Example") == 5
        assert laws.count("```{dropdown} Solution ") == 4
        assert laws.count("```{dropdown} Answers") == 1
        assert re.search(r"^\(limits-laws-practice\)=\n### ", laws, re.M)
        for label in ("law-rules", "direct-substitution", "indeterminate-factoring", "rationalization", "method-selection", "laws-practice"):
            assert re.search(r"^\(limits-" + label + r"\)=\n### ", laws, re.M), f"Detached limit heading: {label}"
        assert "Chapter01/infinite-limits" not in seen
        assert count_include(chapter, "infinite-limits.md") == 1
        infinite = (book / "Chapter01/infinite-limits.md").read_text(encoding="utf-8")
        for label, heading in [("limits-infinite", "## Infinite Limits and Limits at Infinity"), ("limits-infinite-behavior", "### Infinite limits"), ("limits-vertical-asymptotes", "### Vertical asymptotes"), ("limits-end-behavior", "### Limits at infinity"), ("limits-infinity-methods", "### Analytical methods"), ("limits-infinity-physics", "### Physical applications"), ("limits-infinity-practice", "### Practice problems")]:
            assert f"({label})=\n{heading}\n" in infinite
        assert "Chapter01/trigonometric-limits" not in seen
        assert count_include(chapter, "trigonometric-limits.md") == 1
        trig = (book / "Chapter01/trigonometric-limits.md").read_text(encoding="utf-8")
        assert "(limits-trig-derived)=\n### Derived trigonometric limits" in trig
        assert trig.startswith("(limits-trigonometric)=\n## Trigonometric Limits and the Squeeze Theorem\n")
        assert not re.search(r"^# ", trig, re.M)
        for label in ("trig-radians", "squeeze", "trig-sine", "trig-physics", "trig-practice"):
            assert re.search(r"^\(limits-" + label + r"\)=\n### ", trig, re.M)
        assert trig.count("```{admonition} Example") == 5
        assert trig.count("```{dropdown} Solution ") == 4
        q, a = trig.split("````{admonition} Independent practice problems", 1)[1].split("```{dropdown} Answers", 1)
        assert re.findall(r"^\*\*(\d+)\.", q, re.M) == [str(i) for i in range(1, 11)]
        assert re.findall(r"^(\d+)\. ", a, re.M) == [str(i) for i in range(1, 11)]
        for stem in ("squeeze", "small-angle-error"):
            assert (book / "_static/figures" / f"limits-{stem}.png").is_file()
            assert (book / "_extras/_static/interactives" / f"limits-{stem}.html").is_file()
        assert infinite.count("```{admonition} Example") == 5
        assert infinite.count("```{dropdown} Solution ") == 4
        q, a = infinite.split("````{admonition} Independent practice problems", 1)[1].split("```{dropdown} Answers", 1)
        assert re.findall(r"^\*\*(\d+)\.", q, re.M) == [str(i) for i in range(1, 11)]
        assert re.findall(r"^(\d+)\. ", a, re.M) == [str(i) for i in range(1, 11)]
        for stem in ("poles", "far-field", "end-behavior"):
            assert (book / "_static/figures" / f"limits-{stem}.png").is_file()
        for stem in ("poles", "far-field"):
            assert (book / "_extras/_static/interactives" / f"limits-{stem}.html").is_file()
        continuity = (book / "Chapter01/continuity.md").read_text(encoding="utf-8")
        assert "Chapter01/continuity" not in seen
        assert count_include(chapter, "continuity.md") == 1
        for label, heading in [("limits-continuity", "## Continuity"), ("limits-continuity-point", "### Continuity at a point and on intervals"), ("limits-discontinuities", "### Classification of discontinuities"), ("limits-continuity-laws", "### Continuity laws"), ("limits-continuity-theorems", "### Intermediate Value Theorem and Extreme Value Theorem"), ("limits-continuity-physics", "### Physical applications"), ("limits-continuity-practice", "### Practice problems")]:
            assert f"({label})=\n{heading}\n" in continuity
        assert continuity.count("```{admonition} Example") == 5
        assert continuity.count("```{dropdown} Solution ") == 4
        q, a = continuity.split("````{admonition} Independent practice problems", 1)[1].split("```{dropdown} Answers", 1)
        assert re.findall(r"^\*\*(\d+)\.", q, re.M) == [str(i) for i in range(1, 11)]
        assert re.findall(r"^(\d+)\. ", a, re.M) == [str(i) for i in range(1, 11)]
        for stem in ("discontinuities", "piecewise-continuity", "bisection"):
            assert (book / "_static/figures" / f"limits-{stem}.png").is_file()
        for stem in ("piecewise-continuity", "bisection"):
            assert (book / "_extras/_static/interactives" / f"limits-{stem}.html").is_file()
        for path in list((book / "Chapter01").glob("*.md")) + list((book / "Preamble/Foundations").glob("*.md")):
            for line in path.read_text(encoding="utf-8").splitlines():
                assert not re.match(r"^\s*\$\$\s+\S", line), f"Prose on display delimiter: {path.name}: {line}"
                if line.lstrip().startswith("|"):
                    for math in re.findall(r"\$([^$]+)\$", line):
                        assert not re.search(r"(?<!\\)\|", math), f"Unescaped math pipe in table: {path.name}: {line}"
        formal = (book / "Chapter01/formal-definition.md").read_text(encoding="utf-8")
        assert "Chapter01/formal-definition" not in seen
        assert count_include(chapter, "formal-definition.md") == 1
        assert "(limits-formal-definition)=\n## Formal Definition of a Limit\n" in formal
        assert "(limits-formal-finite)=\n### Finite limits and quantifiers\n" in formal
        assert "(limits-formal-delta)=\n### Selecting delta\n" in formal
        assert "(limits-formal-proofs)=\n### Formal proofs and failure of limits\n" in formal
        assert "(limits-formal-variants)=\n### One-sided and infinite variants\n" in formal
        assert "(limits-formal-physics)=\n### Physical measurement tolerances\n" in formal
        assert formal.count("```{admonition} Example") == 5
        assert "(limits-formal-practice)=\n### Practice problems\n" in formal
        assert formal.count("```{dropdown} Solution ") == 4
        q, a = formal.split("````{admonition} Independent practice problems", 1)[1].split("```{dropdown} Answers", 1)
        assert re.findall(r"^\*\*(\d+)\.", q, re.M) == [str(i) for i in range(1, 11)]
        assert re.findall(r"^(\d+)\. ", a, re.M) == [str(i) for i in range(1, 11)]
        for stem in ("epsilon-delta", "divergence-threshold"):
            assert (book / "_static/figures" / f"limits-{stem}.png").is_file()
        assert (book / "_extras/_static/interactives/limits-epsilon-delta.html").is_file()

        applications = book / "Chapter01/applications-of-limits.md"
        extra_sources = ()
        if applications.is_file():
            app = applications.read_text(encoding="utf-8")
            assert "Chapter01/applications-of-limits" not in seen
            assert count_include(chapter, "applications-of-limits.md") == 1
            for label, heading in [("limits-applications", "## Applications of Limits"), ("limits-applications-rates", "### Instantaneous rates of change"), ("limits-applications-local", "### Local linear approximations"), ("limits-applications-regimes", "### Limiting regimes of physical models"), ("limits-applications-sums", "### Discrete sums and continuous systems")]:
                assert f"({label})=\n{heading}\n" in app
            assert app.count("```{admonition} Example") == 5
            assert "(limits-applications-validation)=\n### Physical consistency and model validation" in app
            assert "(limits-applications-practice)=\n### Practice problems" in app
            assert re.findall(r"^```\{dropdown\} Solution (\d+)$", app, re.M) == ["1", "2", "3", "4"]
            assert (book / "_static/figures/limits-energy-rate.png").is_file()
            assert (book / "_static/figures/limits-relativistic-regime.png").is_file()
            assert (book / "_extras/_static/interactives/limits-relativistic-regime.html").is_file()
            assert (book / "_static/figures/limits-mass-sums.png").is_file()
            assert (book / "_extras/_static/interactives/limits-mass-sums.html").is_file()
            q, a = app.split("````{admonition} Independent practice problems", 1)[1].split("```{dropdown} Answers", 1)
            assert re.findall(r"^\*\*(\d+)\.", q, re.M) == [str(i) for i in range(1, 11)]
            assert re.findall(r"^(\d+)\. ", a, re.M) == [str(i) for i in range(1, 11)]
            assert app.count("```{dropdown} Answers") == 1
            extra_sources = (app,)
        assert not (book / "Chapter01/review.md").exists(), "Remove obsolete chapter review fragment"
        assert "limits-chapter-review" not in chapter
        assert count_include(chapter, "review.md") == 0
        for source in (fragment, laws, trig, infinite, continuity, formal) + extra_sources:
            for inline in re.finditer(r"(?<!\$)\$(?!\$)([^\n$]+)\$(?!\$)", source):
                for operator in re.finditer(r"\\lim\b", inline[1]):
                    assert re.search(r"\\displaystyle\s*$", inline[1][:operator.start()]), "Inline limit requires displaystyle"
        independent = laws.split("````{admonition} Independent practice problems", 1)[1]
        questions, answers = independent.split("```{dropdown} Answers", 1)
        assert re.findall(r"^\*\*(\d+)\.", questions, re.M) == [str(i) for i in range(1, 11)]
        assert re.findall(r"^(\d+)\. ", answers, re.M) == [str(i) for i in range(1, 11)]
        home = (book / "home.md").read_text(encoding="utf-8")
        assert "[Limits and Continuity](Chapter01/index.md)" in home, "Missing Chapter 1 home link"
    if int(version.split(".")[1]) >= 2:
        assert parts[1]["chapters"][1]["file"] == "Chapter02/index"
        assert (book / "Chapter02/index.md").read_text(encoding="utf-8").startswith("(chapter-differentiation)=\n# Differentiation\n")
        assert "[Differentiation](Chapter02/index.md)" in (book / "home.md").read_text(encoding="utf-8")
    else:
        assert "Chapter02/index" not in seen
    assert "Chapter02/derivatives" not in seen, "Section fragment must not be a separate published page"
    if int(version.split(".")[1]) >= 2:
        index = (book / "Chapter02/index.md").read_text(encoding="utf-8")
        section = (book / "Chapter02/derivatives.md").read_text(encoding="utf-8")
        assert count_include(index, "derivatives.md") == 1
        assert section.startswith("(derivative)=\n## The Derivative\n")
        assert len(re.findall(r"^## ", section, re.M)) == 1
        assert not re.search(r"^# ", section, re.M)
        assert "[The Derivative](#derivative)" in index
    for page in ("index", "numbers", "algebra", "equations", "functions", "polynomials-rationals", 'exponentials-logarithms', 'trigonometric-functions', 'trigonometric-identities', 'trigonometric-applications', 'analytic-geometry', 'coordinate-systems', 'vectors', 'complex-numbers', 'sums-products', 'mathematical-modeling', 'dimensional-analysis', 'approximations', 'cumulative-practice'):
        if page == "index":
            assert f"Preamble/Foundations/{page}" in seen
        else:
            assert f"Preamble/Foundations/{page}" not in seen
            index = (book / "Preamble/Foundations/index.md").read_text(encoding="utf-8")
            assert count_include(index, f"{page}.md") == 1
            topic = (book / "Preamble/Foundations" / (page + ".md")).read_text(encoding="utf-8")
            assert len(re.findall(r"^## ", topic, re.M)) == 1
            assert not re.search(r"^# ", topic, re.M)
    for name in ("custom.css", "calculus.css", "figures.css", "media.css", "frame-size.js", "interactives/interactive.css", "interactives/measure-frame.js", "calculus-icon.svg", "interactives/secant-tangent.html", "interactives/secant-tangent.js", "interactives/function-transform.html", "interactives/function-transform.js", "interactives/function-transform.css", "figures/polynomial-rational.png", 'interactives/unit-circle.html', 'interactives/sinusoid.html', 'interactives/beats.html', 'interactives/trigonometry.js', 'interactives/trigonometry.css', 'figures/exp-log.png', 'figures/trig-six-functions.png', 'figures/trig-rotations.png', 'figures/conic-sections.png', 'interactives/vector-addition.html', 'interactives/complex-product.html', 'interactives/algebra-planes.js', 'interactives/algebra-planes.css'):
        assert ((book / "_extras" / "_static" if name.startswith("interactives/") else book / "_static") / name).is_file(), f"Missing static asset: {name}"
    # Canonical heading labels must attach to headings, not inserted prose.
    for name, prefix, labels in (
        ("trigonometric-identities", "trig-id-", "reciprocal pythagorean symmetry cofunction addition double power half products sums harmonics tangent-half derivations practice".split()),
        ("trigonometric-applications", "trig-", ["components"]),
    ):
        source = (book / "Preamble/Foundations" / (name + ".md")).read_text(encoding="utf-8")
        for label in labels:
            anchor = prefix + label
            assert re.search(r"^\(" + re.escape(anchor) + r"\)=\n### ", source, re.M), f"Heading label detached: {anchor}"
    content_dirs = [book / name for name in ("Preamble", "_static", "_extras", "media")]
    content_dirs.extend(p for p in book.glob("Chapter*") if p.is_dir())
    assert not any(p.is_file() and p.suffix.lower() == ".pdf"
                   for directory in content_dirs for p in directory.rglob("*")), "Do not bundle reference PDFs in the book"
    print(f"Repository metadata valid: {version}; {len(seen)} TOC pages.")

if __name__ == "__main__":
    main()
