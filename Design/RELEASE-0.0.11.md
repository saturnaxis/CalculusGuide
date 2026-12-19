# Foundations mobile reading fixes — 0.0.11

Baseline: 0.0.10, commit `0d078bf`. This is a minor changed-files patch, not a chapter milestone.

- Restore the book and page-contents buttons to the existing theme controls. Keep the theme's desktop sidebar behavior, modal dismissal, and focus return. The page-contents drawer closes when a section link is selected.
- Move 37 long expressions in 16 Foundations sections out of inline math into display blocks. Split long derivations at natural steps when helpful, using the existing equation scrolling as a fallback. The exercises and their mathematical results are preserved.
- Do not change the table of contents, figure files, interactive demonstrations, or release workflow.

## Apply

Extract the ZIP directly into the root of a 0.0.10 working tree, allowing replacement of matching files. There are no deletions. Confirm `VERSION` is `0.0.11` before committing. This patch was not pushed or deployed.

## Verification

- Repository validation (23 TOC pages), 19 Python tests, five JavaScript suites, strict Jupyter Book build, and built-resource checks passed.
- Chromium verification at 360, 390, 768, 1024, and 1440 CSS pixels: all 18 Foundations topics, 202 solution dropdowns, and 32 figure images verified per width. No page-wide horizontal overflow, clipped inline math, or MathJax render errors detected in those runs.
- Tap and keyboard activation, Escape dismissal, and focus return passed for the book and page-contents menus where shown at phone and tablet widths. The desktop book-sidebar collapse and restore also passed.
- No physical-device or live 0.0.11 deployment check was performed.
