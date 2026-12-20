# Active release — 0.1.03

Baseline: v0.1.02 cumulative update plus sidebar patch. VERSION remains 0.1.02 until release packaging. Instant only; ask author before agentic handoff.

| Pass | Scope | Status |
|---|---|---|
| 0.1.03.01 | Baseline verification and mathematical organization | Complete (source) |
| 0.1.03.02 | Limit laws, direct substitution and Foundations navigation | Complete (source) |
| 0.1.03.03 | Indeterminate forms, factoring and cancellation | Pending |
| 0.1.03.04 | Rationalization and algebraic simplification | Pending |
| 0.1.03.05 | Piecewise functions and method selection | Pending |
| 0.1.03.06 | Exercises and selective multimedia | Pending |
| 0.1.03.07 | Audit, regression tests and packaging | Pending |

## Section 1.2 organization

Author `Chapter01/limit-laws.md` as an H2 section with canonical label `limits-laws`, H3 subsections and no H1. Include it after Section 1.1 in `Chapter01/index.md` when ready; do not add a TOC entry. Keep Preamble unnumbered, with Foundations topics nested under its index.

1. Limit laws: finite limits of sums, differences, scalar multiples, products, quotients (nonzero denominator limit), integer powers and real roots (domain restrictions). Explain hypotheses and distinguish sufficient conditions from necessary ones.
2. Direct substitution: polynomials and rational functions where denominator is nonzero; distinguish evaluating a formula from establishing a limit. Defer general continuity theorems to 1.5.
3. Indeterminate forms and factoring: 0/0 is not a value; cancellation valid on punctured neighborhoods; preserve original domain.
4. Rationalization and algebraic simplification: conjugates, common denominators and domain restrictions; distinguish nonzero/zero from 0/0.
5. Piecewise functions and method selection: compute one-sided limits with correct branch, compare, and summarize decision process without treating numerical evidence as proof.
6. Grouped worked and independent practice: target five embedded examples, four worked problems and ten independent problems, flexible for coverage. Include a symbolic physical difference quotient with units and numerical substitution last. Avoid introducing differentiation rules or special trigonometric limits prematurely.

Use displaystyle for inline limits, concise complete exposition, static-first tabs only for genuinely equivalent media, and compact answer keys. Review prior material for applicable design changes. Keep README reader-facing.

## Baseline verification

All nine sidebar patch entries match byte-for-byte. All other 59 cumulative update entries match. Repository checker passed (24 TOC pages), 19 Python tests and six Node suites passed. Jupyter Book executable is absent; strict build and rendered sidebar acceptance remain unverified locally. Previous release record archived in ACTIVE_RELEASE-0.1.02.md. No public content changed, no deployment.

## 0.1.03.02
Restored 18 nested Foundations topics; added Section 1.2 opening, limit laws and substitution with two examples. Updated source and rendered navigation checks. Strict rendered build pending.
