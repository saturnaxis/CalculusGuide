# Active release — 0.0.07

Baseline: verified flat `CalculusGuide-0.0.06-source.zip`. Working checkout: `/mnt/data/CalculusGuide-working` in the current runtime. VERSION remains 0.0.06 until task 07.24. If the checkout is unavailable, recover the baseline and completed changes before proceeding; never silently restart.

## Serial protocol

Implement only the next approved task. Default to Instant; obtain explicit permission before agentic execution or higher thinking effort. Inspect relevant files only, preserve anchors, mathematical meaning, original questions and imported PHYS 2425 CSS. Record modified files, targeted checks and blockers here after each task. Do not run a full build or package a complete source ZIP until 07.24. Stop after each task. Keep README reader-facing.

## Checklist

- [x] 07.01 — Establish checklist and verify baseline.
- [x] 07.02 — Design principles: horizontal organization, semantic grouping, vertical economy.
- [x] 07.03 — Section template: compact equations and practice conventions.
- [x] 07.04 — Calculus-specific CSS display spacing.
- [x] 07.05 — numbers.md: intervals, inequalities, absolute values.
- [x] 07.06 — algebra.md: exponents, radicals, factoring.
- [x] 07.07 — equations.md: quadratic formulas and systems.
- [x] 07.08 — functions.md: composition, inverses, transformations.
- [x] 07.09 — polynomials-rationals.md: roots, multiplicity, asymptotes.
- [x] 07.10 — exponentials-logarithms.md: laws and growth models.
- [x] 07.11 — trigonometric-functions.md: reciprocal pairs, periodicity, sinusoidal parameters.
- [x] 07.12 — trigonometric-identities.md: reciprocal through cofunction and quarter-turn identities.
- [x] 07.13 — trigonometric-identities.md: angle addition through remaining identities; preserve derivations.
- [x] 07.14 — trigonometric-applications.md: components, rotations, phase, beats.
- [x] 07.15 — analytic-geometry.md: lines, circles, conics.
- [x] 07.16 — coordinate-systems.md: paired forward/inverse transformations.
- [x] 07.17 — vectors.md: operations, projections, identities.
- [x] 07.18 — complex-numbers.md: arithmetic, polar form, Euler formula.
- [x] 07.19 — sums-products.md: summation properties and standard formulas.
- [x] 07.20 — Numbers editorial pass: 8 independent narrated solutions; number-line diagrams.
- [x] 07.21 — Algebra editorial pass: 10 independent narrated solutions; factoring/completing-square diagrams.
- [x] 07.22 — Equations editorial pass: 10 independent narrated solutions; sign charts and graphical solutions.
- [x] 07.23 — Polynomials editorial pass: 9 independent narrated solutions; roots and asymptotes diagrams.
- [x] 07.24 — Integrated verification, update VERSION, CHANGELOG and relevant design records, package flat release ZIP.

Tasks 07.05–07.19 concern equation organization only. Prefer paired independent identities, compact tables, inline math and equality chains as appropriate; retain sequential derivations and restrictions. Tasks 07.20–07.23 cover prose, diagrams and 37 existing practice questions. Target 6–8 useful new diagrams overall, avoiding duplication. Final checks include strict build, regression tests, mathematical review, links, responsive light/dark browser inspection and archive integrity; disclose any unavailable checks.

## Task log

### 07.01 — Complete
- Extracted the 99-entry baseline archive into a clean checkout after ZIP integrity and VERSION checks.
- Repository checker passed: 0.0.06, 19 TOC pages.
- Added `Design/ACTIVE_RELEASE.md`; no other source changes.
- Full build and browser checks intentionally deferred. Cross-turn runtime persistence is not yet verified.
- Next: 07.02.

### 07.02 — Complete
- Confirmed working checkout persisted and VERSION remains 0.0.06.
- Added permanent compact mathematical presentation principles to `Design/DESIGN_PRINCIPLES.md`: horizontal grids, semantic grouping, vertical economy, preservation of derivations and responsive mathematics.
- Targeted verification: new heading and all five principles present; previous design text preserved; only task 07.02 marked complete in this turn. No content, CSS or version changes. Full build deferred to 07.24.
- Next: 07.03.

### 07.03 — Complete (reconciled)
- Existing section template already contains all four requested patterns and responsive layout checks. Verified required headings, balanced align environments, nested solution example and unchanged VERSION.
- Reconciled stale checklist; no duplicate template content added. Only ACTIVE_RELEASE.md changed in this turn. Full build deferred to 07.24.
- Next: 07.04.

### 07.04 — Complete (reconciled)
- Existing calculus.css contains compact display margins, renderer padding and overflow rules. Reconciled stale checklist; browser checks deferred.

### 07.05 — Complete
- Modified `Preamble/Foundations/numbers.md`: retained interval table and added missing unbounded endpoint variants; grouped four distance inequalities and paired triangle inequalities; moved short measurement inequality inline.
- Verified unchanged headings, anchor and byte-identical practice section; balanced display delimiters and aligned environments. VERSION remains 0.0.06. No CSS changes or full build.
- Rendering and mobile checks deferred to 07.24. Next: 07.06.

### 07.06 — Complete
- Modified `Preamble/Foundations/algebra.md`: paired six exponent laws, added paired square-root product/quotient rules with domains, condensed factoring identities using coordinated signs. Retained sequential derivations and existing fraction/binomial layouts.
- Verified anchor, headings, byte-identical practice section, balanced display delimiters and aligned environments; VERSION remains 0.0.06. No build or packaging.
- Browser rendering deferred to 07.24; editorial pass deferred to 07.21. Next: 07.07.

### 07.07 — Reconciled
- Existing equations.md contains determinant notation; reconciled stale checklist.

### 07.08 — Complete
- Modified functions.md: paired composition orders and domain restrictions, calibration and inverse, compact transformation reference table and point mapping. Preserved headings, figures, iframe and byte-identical practice section (10 problems). Balanced display delimiters and aligned environments. Browser rendering deferred to 07.24. Next: 07.09.

### 07.09 — Reconciled
- Verified existing multiplicity, end behavior and asymptote tables in polynomials-rationals.md; reconciled stale checklist.

### 07.10 — Complete
- Modified exponentials-logarithms.md: paired exponential laws, combined change-of-base and inverse identities, summarized growth and decay models in a table while retaining half-life reasoning.
- Verified unchanged headings, byte-identical practice section (13 problems), balanced display delimiters and aligned environments, unchanged admonition count and VERSION. Browser rendering deferred to 07.24. Next: 07.11.

### 07.11 — Reconciled
- Confirmed sinusoidal parameter and principal-angle tables in trigonometric-functions.md.

### 07.12 — Complete
- Modified trigonometric-identities.md: paired quotient, Pythagorean rearrangements, periodicity, supplementary, half-turn and cofunction identities. Retained parity and reciprocal grids and quarter-turn displays.
- Verified unchanged headings, balanced math delimiters and byte-identical content from angle sums onward, including practice problems. VERSION remains 0.0.06. Browser checks deferred to 07.24. Next: 07.13.

### 07.13 — Complete
- Modified trigonometric-identities.md: coordinated signs for addition, cosine double-angle equality chain, paired power reduction, half-angle, cubic powers and tangent-half substitution; removed extra row padding. Retained longer product/sum identities in single columns for readability.
- Verified unchanged headings, balanced display and aligned delimiters, byte-identical prefix and derivations/practice suffix, unchanged VERSION. Browser checks deferred to 07.24. Next: 07.14.

### 07.14 — Reconciled
- Confirmed existing component, phase and beat-frequency grids in trigonometric-applications.md.

### 07.15 — Complete
- Modified analytic-geometry.md: paired distance/midpoint and circle representations; tabulated line forms and conic orientations. Preserved derivations, ellipse formulas and all 15 practice problems byte-for-byte.
- Verified headings, anchors, figure reference, balanced math delimiters and VERSION. Display blocks reduced from 22 to 17. Browser rendering deferred to 07.24. Next: 07.16.

### 07.16 — Reconciled
- Confirmed paired coordinate transformations in existing source.

### 07.17 — Complete
- Modified vectors.md: paired planar component and inverse formulas, subtraction and scaling, scalar and vector projections; condensed dot-product equality chain and cyclic basis products. Retained magnitude/unit-vector display, determinant mnemonic and triple-product reasoning.
- Verified unchanged headings, anchors, iframe and byte-identical practice section (14 problems), balanced display and aligned delimiters, unchanged VERSION. Browser rendering deferred to 07.24. Next: 07.18.

### 07.18 — Complete
- Modified complex-numbers.md: paired addition/subtraction and conjugate/modulus properties, added explicit forward/inverse polar conversion grid, combined Euler reference displays and extended De Moivre equality chain. Retained division and Euler derivations, root formula and phasor applications.
- Verified headings, anchors, iframe, byte-identical practice section (14 problems), balanced math delimiters and unchanged VERSION. Added two reference displays and merged two Euler displays into one (net one additional block). Browser rendering deferred to 07.24. Next: 07.19.

### 07.19 — Reconciled
- Confirmed existing standard finite-sum grid.

### 07.20 — Complete
- Updated numbers.md with eight independent practice admonitions and narrated solutions, preserving exact questions, headings and display equations. Added two number-line figures and captions; reproducible generator scripts/figures_numbers_07.py.
- Verified eight dropdowns, original question text, unchanged display equations and VERSION, and both PNG files. Browser rendering deferred to 07.24. Next: 07.21.

### 07.21 — Reconciled
- Confirmed ten algebra solution dropdowns and both figure files.

### 07.22 — Complete
- Updated equations.md with ten independent narrated solutions, sign chart and line intersection figures; generator scripts/figures_equations_07.py. Verified original questions, headings, display equations, ten dropdowns, PNG integrity and unchanged VERSION. Browser rendering deferred to 07.24. Next: 07.23.

### 07.23 — Reconciled
- Verified nine original prompts, nine dropdowns, both polynomial figures and generator.

### 07.24 — Source release complete
- Python and Node regression tests passed; baseline headings, practice prompts, unchanged practice sections, original CSS, math delimiters, figure paths and PNG integrity checked.
- Strict build blocked: Jupyter Book missing and pinned package installation unavailable. Post-build links and responsive browser checks remain pending; not a milestone.
- Updated VERSION, changelog, continuity, roadmap and verification; flat source archive packaged.
