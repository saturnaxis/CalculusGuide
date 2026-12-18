"""Read the authoritative version and matching development narrative."""
from pathlib import Path
import argparse
import re
import os
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
VERSION_RE = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(\d{2})")

def read_version(root=ROOT):
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not VERSION_RE.fullmatch(version):
        raise ValueError("VERSION must be X.Y.ZZ, with two-digit ZZ and no leading zero in X/Y")
    return version

def is_milestone(version):
    if not VERSION_RE.fullmatch(version):
        raise ValueError("Invalid version")
    _, y, zz = version.split(".")
    return int(y) > 0 and zz == "00"

def milestone_notes(version, root=ROOT):
    if not is_milestone(version):
        raise ValueError("Not a chapter-transition milestone version")
    entering = int(version.split(".")[1])
    completed = entering - 1
    narrative = (root / "Design/DEVELOPMENT_NARRATIVE.md").read_text(encoding="utf-8")
    entries = list(re.finditer(rf"^## {re.escape(version)}(?: — [^\n]+)?$", narrative, re.M))
    if len(entries) != 1:
        raise ValueError(f"Expected one narrative entry for {version}")
    match = entries[0]
    prior = "Preamble" if completed == 0 else f"Chapter {completed}"
    expected = rf"## {re.escape(version)} — {prior}: .+ complete → Chapter {entering}: .+"
    if not re.fullmatch(expected, match.group(0)):
        raise ValueError(f"Milestone must name completed {prior} and entering Chapter {entering}")
    title = match.group(0).split(" — ", 1)[1]
    content = re.split(r"^## ", narrative[match.end():], maxsplit=1, flags=re.M)[0].strip()
    for key, number in (("Completed chapter", completed), ("Entering chapter", entering)):
        markers = re.findall(rf"^{key}: ([^\n]+)$", content, re.M)
        if markers != [str(number)]:
            raise ValueError(f"Milestone requires exactly one {key}: {number} marker")
    dates = re.findall(r"^Date: (\d{4}-\d{2}-\d{2})$", content, re.M)
    if len(dates) != 1:
        raise ValueError("Milestone narrative requires a unique ISO date")
    date.fromisoformat(dates[0])
    sections = ["Summary", "Development decisions", "Worked problems and media", "Verification", "Continuation"]
    chunks = re.split(r"^### ([^\n]+)\n", content, flags=re.M)
    headings = chunks[1::2]
    bodies = chunks[2::2]
    for section in sections:
        if headings.count(section) != 1 or not bodies[headings.index(section)].strip():
            raise ValueError(f"Milestone narrative is missing unique nonempty section: {section}")
    return f"v{version} — {title}", content + "\n"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--github-output", action="store_true", help="Write GitHub Actions outputs")
    p.add_argument("--notes", type=Path, help="Write matched milestone narrative for release notes")
    args = p.parse_args()
    version = read_version()
    milestone = is_milestone(version)
    title = ""
    if milestone:
        title, notes = milestone_notes(version)
        if args.notes:
            args.notes.write_text(notes, encoding="utf-8")
    if args.github_output:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"version={version}\ntag=v{version}\nmilestone={str(milestone).lower()}\n")
            f.write(f"title={title}\n")
    else:
        print(f"Version {version}; milestone={milestone}")
        if title: print(title)

if __name__ == "__main__":
    main()
