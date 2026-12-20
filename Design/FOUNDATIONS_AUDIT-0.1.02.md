# Foundations consistency audit — 0.1.02.06

Source inventory; all existing questions and solutions retained. Existing individual boxes are a documented migration backlog, not silently converted into answer-only exercises. No inline limit operators found in Foundations.

| Page | H2 headings | Practice problems | Solution dropdowns | Figures | Interactive frames |
|---|---:|---:|---:|---:|---:|
| algebra | 6 | 10 | 10 | 2 | 0 |
| analytic-geometry | 6 | 15 | 15 | 1 | 0 |
| approximations | 5 | 6 | 6 | 1 | 0 |
| complex-numbers | 6 | 14 | 14 | 2 | 1 |
| coordinate-systems | 6 | 12 | 12 | 2 | 0 |
| cumulative-practice | 1 | 8 | 8 | 0 | 0 |
| dimensional-analysis | 6 | 6 | 6 | 0 | 0 |
| equations | 5 | 10 | 10 | 2 | 0 |
| exponentials-logarithms | 5 | 13 | 13 | 1 | 0 |
| functions | 6 | 10 | 10 | 2 | 1 |
| index | 1 | 0 | 0 | 0 | 0 |
| mathematical-modeling | 5 | 6 | 6 | 1 | 0 |
| numbers | 4 | 8 | 8 | 2 | 0 |
| polynomials-rationals | 4 | 9 | 9 | 3 | 0 |
| sums-products | 8 | 14 | 14 | 1 | 0 |
| trigonometric-applications | 9 | 16 | 16 | 3 | 1 |
| trigonometric-functions | 7 | 13 | 13 | 4 | 2 |
| trigonometric-identities | 14 | 18 | 18 | 2 | 0 |
| vectors | 6 | 14 | 14 | 3 | 1 |

Selective tab-set candidate: unit-projections figure and unit-circle interactive. They are separated by the six-function reference and quadrant explanation; keep them separate for now to preserve instructional sequence. Other interactive pages require concept-by-concept review before moving figures.
Exposition: heading and media inventory is complete; qualitative review of every explanation is not complete. Prioritize formula-heavy trigonometric identities and sums/products in a later content pass.
Navigation and exposition reconciliation: responsive sidebar code, CSS, six expanded Section 1.1 paragraphs and existing figure tab-set are present in the working tree. Rendered behavior is not verified. Section 1.1 exercise grouping was missing and has been reconstructed.

## 0.1.02.06a migration

All 18 exercise pages now have two grouped admonitions: 167 worked problems with individual solutions and 35 independent problems with shared answer keys. All 202 original questions are retained. The final two questions on each page were selected for independent practice, except trigonometric identities, where the penultimate proof remains worked. This conservative distribution retains most existing derivations; it is not a balanced final exercise mix. Answers were checked against the original solutions. Source inventory and synthetic rendered checks were updated. Nineteen Python tests, six JavaScript suites and repository checks passed. Actual Jupyter Book rendering and comprehensive qualitative exposition review remain outstanding. No new tab-sets were introduced in Foundations.


## 0.1.02.08 — Pedagogical polish

62 worked and 140 independent problems across 18 pages; all 202 question titles retained. Original converted solutions archived in Design/FOUNDATIONS_RETAINED_SOLUTIONS.md. Added conceptual framing to each exercise page and paired unit projections with unit-circle interactive in a static-first tab-set. Other media remain separate because they address distinct operations or concepts. Final answers manually condensed from existing solutions; no exhaustive independent mathematical proof or rendered build performed. Python 19 tests and six JavaScript suites passed; repository check passed. Full subsection-level exposition review and actual rendered verification remain pending.
