"""Fail fast on invalid version metadata, missing TOC pages or absent assets."""
from pathlib import Path
import re
import yaml
from release_metadata import ROOT, read_version, is_milestone, milestone_notes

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
        assert "```{include} introduction-to-limits.md\n```" in chapter
        fragment = (book / "Chapter01/introduction-to-limits.md").read_text(encoding="utf-8")
        assert fragment.startswith("(limits-introduction)=\n## Introduction to Limits\n")
        assert not re.search(r"^# ", fragment, re.M), "Included section must not contain H1"
        foundations = next(entry for entry in parts[0]["chapters"] if entry["file"] == "Preamble/Foundations/index")
        assert len(foundations.get("sections", [])) == 18, "Foundations must have 18 nested topics"
        assert all(entry["file"].startswith("Preamble/Foundations/") for entry in foundations["sections"])
        assert all(not entry.get("sections") for part in parts[1:-1] for entry in part["chapters"]), "Numbered chapters must not have sidebar children"
        assert "Chapter01/limit-laws" not in seen
        assert "```{include} limit-laws.md\n```" in chapter
        laws = (book / "Chapter01/limit-laws.md").read_text(encoding="utf-8")
        assert laws.startswith("(limits-laws)=\n## Limit Laws and Analytical Methods\n")
        assert not re.search(r"^# ", laws, re.M)
        home = (book / "home.md").read_text(encoding="utf-8")
        assert "[Limits and Continuity](Chapter01/index.md)" in home, "Missing Chapter 1 home link"
    if int(version.split(".")[1]) < 2:
        assert "Chapter02/derivatives" not in seen, "Chapter 2 draft must remain unpublished"
    for page in ("index", "numbers", "algebra", "equations", "functions", "polynomials-rationals", 'exponentials-logarithms', 'trigonometric-functions', 'trigonometric-identities', 'trigonometric-applications', 'analytic-geometry', 'coordinate-systems', 'vectors', 'complex-numbers', 'sums-products', 'mathematical-modeling', 'dimensional-analysis', 'approximations', 'cumulative-practice'):
        assert f"Preamble/Foundations/{page}" in seen, f"Missing Foundations page: {page}"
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
            assert re.search(r"^\(" + re.escape(anchor) + r"\)=\n## ", source, re.M), f"Heading label detached: {anchor}"
    content_dirs = [book / name for name in ("Preamble", "_static", "_extras", "media")]
    content_dirs.extend(p for p in book.glob("Chapter*") if p.is_dir())
    assert not any(p.is_file() and p.suffix.lower() == ".pdf"
                   for directory in content_dirs for p in directory.rglob("*")), "Do not bundle reference PDFs in the book"
    print(f"Repository metadata valid: {version}; {len(seen)} TOC pages.")

if __name__ == "__main__":
    main()
