# Migration to a root-level Jupyter Book

Version 0.0.05 moves all book source content up one level, including hidden-independent assets, the unnumbered Preamble, the unpublished Chapter02 prototype, and original media sources. Public URLs remain the same; only repository paths and build output location change.

For a fresh installation, extract the custom source ZIP directly into the checkout. It contains _config.yml, _toc.yml, home.md, README.md, VERSION, Design/, Preamble/, Chapter02/, _static/, _extras/, media/, scripts/ and .github/ at repository root.

For an existing v0.0.04 checkout:
1. Make sure local edits have been committed or backed up.
2. Extract the new ZIP at repository root. Confirm the new root-level files and folders.
3. Compare the old book/ directory against the new root-level files for any local-only changes. Preserve those before retiring the old directory.
4. Remove the obsolete tracked book/ folder from the checkout and commit its deletion along with the new root paths. A ZIP cannot delete old files automatically. If retaining a backup, keep it outside the repository.
5. Run the updated root-level build and validation.

The legacy book/ directory is excluded from the new build and packaging even if it temporarily remains after extraction. Generated output now goes to _build/html, not book/_build/html. The GitHub Actions workflow builds and deploys from that path. GitHub Pages must be configured to publish through GitHub Actions.

The reader-facing README gives the local build command. No development material should appear in public navigation or generated pages.
