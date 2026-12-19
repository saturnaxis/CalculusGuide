# Active release — 0.0.08

Baseline: CalculusGuide-0.0.07-source.zip (112 entries) overlaid with CalculusGuide-0.0.07-corrective-patch.zip (4 files). Working tree: /mnt/data/CalculusGuide-working. VERSION finalized at 0.0.08 in 08.19. Previous checklist archived in Design/RELEASE-0.0.07.md.

## Serial protocol

Execute only the next explicitly approved task using Instant. Ask permission before agentic handoff. Preserve original questions, anchors, mathematical meaning, compact equation layouts and imported CSS. Each exercise gets an individual admonition and independent narrated solution dropdown. Record changed files, checks and blockers after each task. No full build before 08.18 or release packaging before 08.19. Keep README reader-facing. If runtime is lost, recover patched baseline and completed changes before proceeding.

## Checklist

- [x] 08.01 — Establish patched baseline and checklist.
- [x] 08.02 — Exponentials/logarithms problems 1–7.
- [x] 08.03 — Exponentials/logarithms problems 8–13.
- [x] 08.04 — Analytic geometry problems 1–8.
- [x] 08.05 — Analytic geometry problems 9–15.
- [x] 08.06 — Coordinate systems problems 1–6.
- [x] 08.07 — Coordinate systems problems 7–12.
- [x] 08.08 — Vectors problems 1–7.
- [x] 08.09 — Vectors problems 8–14.
- [x] 08.10 — Complex numbers problems 1–7.
- [x] 08.11 — Complex numbers problems 8–14.
- [x] 08.12 — Sums/products problems 1–7.
- [x] 08.13 — Sums/products problems 8–14.
- [x] 08.14 — Audit explanatory prose and transitions.
- [x] 08.15 — Audit figures and visual consistency.
- [x] 08.16 — Update regression checks.
- [x] 08.17 — Verify mathematical accuracy.
- [x] 08.18 — Repository validation and strict build attempt.
- [x] 08.19 — Release documentation and full/changed-files ZIP packaging.

## Task log

### 08.01 — Complete
- Both archives passed ZIP integrity checks; extracted source and overlaid all four corrective files, verified byte-for-byte.
- Repository metadata checker passed (0.0.07, 19 TOC pages); all 16 Python unit tests passed.
- Remaining six practice sets contain 82 questions. Split by original problem numbers to preserve order, rather than forcing exponential/logarithmic topic boundaries.
- Changed only release checklist and archived prior checklist relative to patched baseline.
- Strict build and rendered HTML verification deferred; corrective patch not independently verified against deployed HTML.
- Next: 08.02.

### 08.02 — Complete (reconciled)
- Verified seven existing individual narrated solutions in exponentials-logarithms.md.

### 08.03 — Complete
- Converted questions 8–13 to individual narrated dropdowns; exact question text and preceding content preserved.
- Verified 13 exercise admonitions and 13 solution dropdowns; reviewed six solutions against original answers. VERSION unchanged.
- Changed Preamble/Foundations/exponentials-logarithms.md and Design/ACTIVE_RELEASE.md. Rendered HTML deferred.
- Next: 08.04.

### 08.04 — Complete (reconciled)
- Verified eight existing individual analytic geometry solutions.

### 08.05 — Complete
- Converted problems 9–15 to individual narrated dropdowns; all seven question texts and preceding content preserved exactly. Reviewed solutions against original answers.
- Verified 15 analytic geometry and 13 exponential/logarithmic solution dropdowns; VERSION unchanged.
- Changed analytic-geometry.md and ACTIVE_RELEASE.md. Rendered HTML deferred. Next: 08.06.

### 08.06 — Complete (reconciled)
- Verified six existing coordinate solutions.

### 08.07 — Complete
- Converted questions 7–12 to independent narrated dropdowns; exact question texts and preceding content preserved. Reviewed against original answers. Verified 12 coordinate, 15 analytic geometry and 13 exponential/logarithmic dropdowns. VERSION unchanged.
- Changed coordinate-systems.md and ACTIVE_RELEASE.md. Rendered HTML deferred. Next: 08.08.

### 08.08 — Complete (reconciled)
- Verified seven existing individual vector solutions.

### 08.09 — Complete
- Converted vector problems 8–14; exact question texts and preceding content preserved. Reviewed against original answers. Verified 14 vector, 12 coordinate, 15 analytic geometry and 13 exponential/logarithmic solution dropdowns. VERSION unchanged.
- Changed vectors.md and ACTIVE_RELEASE.md. Rendered HTML deferred. Next: 08.10.

### 08.10 — Complete (reconciled)
- Verified seven existing individual complex-number solutions.

### 08.11 — Complete
- Converted complex-number problems 8–14; exact question texts and preceding content preserved. Reviewed solutions against original answers. Verified 14 individual complex-number admonitions and dropdowns.
- Changed complex-numbers.md and ACTIVE_RELEASE.md. Rendered HTML deferred. Next: 08.12.

### 08.12 — Complete (reconciled)
- Verified seven existing individual sums/products solutions.

### 08.13 — Complete
- Converted problems 8–14 to individual narrated dropdowns; original questions and preceding content preserved. Reviewed against original answers. Verified 14 sums/products solution dropdowns and 176 individual practice admonitions across Foundations.
- Changed sums-products.md and ACTIVE_RELEASE.md. Rendered HTML deferred. Next: 08.14.

### 08.15 — Reconciled
- Responsive CSS persisted; restored missing 540px widths on two polynomial figures. Prior 21-figure audit recorded in conversation.

### 08.16 — Complete
- Expanded HTML practice inventory to all 14 sections, 176 exercises and 21 named figures. Removed inappropriate two-figure minimum for pages without illustrations; require captions and alternative text for expected figures.
- Added synthetic caption and zero-figure tests and source inventory regression test. Changed scripts/check_build.py and scripts/test_check_build.py; restored widths in polynomials-rationals.md.
- 08.14 checklist remains unresolved: several prose additions persisted but at least the product-notation transition is absent. Reconcile before release; no claim of full recovery. Full rendered build deferred to 08.18. Next: 08.17.

### 08.14 / 08.16 — Reconciled
- Compared pre-practice text with v0.0.07 source archive: all 14 prose additions present. Both 540px figure widths and responsive figure CSS present.
- Regression scripts already persisted; no restoration needed. All 19 Python unit tests passed, including inventory of 176 exercises and 21 figures.
- Updated checklist only. Rendered HTML verification deferred to 08.18. Next: 08.17.

### 08.17 — Reconciled
- Verified all four previously reported mathematical clarifications in numbers, polynomials-rationals, exponentials-logarithms and trigonometric-applications. Checklist reconciled.

### 08.18 — Complete (strict build attempted; blocked)
- Repository metadata valid: 0.0.07, 19 TOC pages. All 19 Python tests and five JavaScript suites passed. Confirmed 176 individual practice admonitions, both 540px figure widths and responsive CSS.
- Strict build command `jupyter-book build . --all -W -n --keep-going` failed before compilation: executable unavailable. Offline dependency installation unavailable; rendered HTML checks and browser verification remain pending GitHub Actions. No claim of successful build.
- Only checklist modified. VERSION unchanged; no packaging. Next: 08.19.

### 08.19 — Complete
- Final source audit confirmed all 14 prose additions and 176 individual exercises; figure widths and responsive CSS retained. All 19 Python tests and five JavaScript suites passed.
- Updated VERSION, changelog, roadmap, continuity and verification; retained reader-facing README. Archived this checklist.
- Strict build remains blocked locally; deployment verification pending. Next release: 0.0.09.
