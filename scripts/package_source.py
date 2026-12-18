"""Package a complete repository directly at the ZIP root, without build products."""
from pathlib import Path
import argparse
import zipfile

from release_metadata import ROOT, read_version

REQUIRED = {
    "README.md", "VERSION", "LICENSE.md", "requirements.txt",
    ".gitignore", ".github/workflows/ci.yml",
    "Design/CHANGELOG.md", "Design/RELEASE_PROTOCOL.md",
    "_config.yml", "_toc.yml", "home.md", "scripts/check_repo.py",
}
EXCLUDED_DIRS = {
    ".git", ".venv", ".codex", ".pytest_cache", "__pycache__",
    ".ipynb_checkpoints", "_build", "dist", "manim_media", "book",
}
EXCLUDED_NAMES = {".env", ".DS_Store", "Thumbs.db"}

def source_files(root):
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if (set(rel.parts) & EXCLUDED_DIRS or path.name in EXCLUDED_NAMES
                or path.suffix.lower() in {".pyc", ".pyo", ".pdf", ".zip"}):
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {rel}")
        if path.is_file():
            yield path, rel.as_posix()

def package_source(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.is_relative_to(root):
        raise ValueError("Place source archives outside the repository")
    files = dict((name, path) for path, name in source_files(root))
    missing = REQUIRED - files.keys()
    if missing:
        raise ValueError(f"Not a complete repository root; missing: {sorted(missing)}")
    read_version(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, path in files.items():
            # The archive member is relative to root, NEVER root.name/name.
            archive.write(path, name)
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(files):
            raise ValueError("Source ZIP failed integrity or root-layout validation")
        if not REQUIRED <= set(archive.namelist()):
            raise ValueError("Source ZIP has missing or wrapped root entries")
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT.parent / f"CalculusGuide-{read_version()}-source.zip")
    args = parser.parse_args()
    output = package_source(ROOT, args.output)
    print(f"Verified repository-root source ZIP: {output}")

if __name__ == "__main__":
    main()
