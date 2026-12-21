# Chapter 1 acceptance audit — 0.1.10.01

Source baseline: 0.1.09. This pass inspected section headings, practice prompts and answer keys across all seven sections, and the cumulative review. It is a targeted consistency pass, not a fresh proof audit of every exposition paragraph or rendered page.

| Section | Practice-key checks and findings |
|---|---|
| 1.1 | One-sided values, excluded points, oscillation sequences and switching acceleration agree with prompts. Worked problem 4 heading corrected from speed to velocity; its signed difference quotient and answer are unchanged. |
| 1.2 | Independent polynomial, quotient, root, cancellation, conjugate, nested fraction and physical rate answers agree with direct algebra. |
| 1.3 | Radian scaling, squeeze bounds, shifted argument and quadratic cosine ratio agree with standard limits. Pendulum error uses exact rise as reference. |
| 1.4 | Pole signs, radical signs at infinity, polynomial division, relaxation threshold and far-field error agree with supplied models. |
| 1.5 | Endpoint continuity, discontinuity classes, domain intervals, IVT/EVT and bisection bounds agree with prompts. |
| 1.6 | Independent tolerance choices and negated limit example are sufficient. Measurement problem 10 now explicitly assumes rectilinear constant velocity and exact initial position; constant speed alone does not imply the stated linear position model. |
| 1.7 | Independent rates, thermal expansion, momentum error conventions, endpoint sums and resistance limits agree with supplied models. |
| Review | Retain the prior fourteen-item independent audit and regression suite; no new exercises or changed answers. |

Outstanding: full exposition and cross-reference consistency, rendered navigation and accessibility, theme and responsive checks, repository cleanup, strict Jupyter Book build and final author acceptance. No deployment performed.

## 0.1.10.02 — Source exposition and accessibility

Reviewed heading hierarchy, terminology in the limit laws and physical models, figure directives and interactive markup across the seven sections. All 24 explicit ref roles resolve uniquely to source labels; 19 figure assets exist and have alternative text; all 10 embedded interactive documents have unique frame titles, labeled controls, named SVGs and polite live results. The six-entry TOC and unnumbered review are preserved. Clarified selected alternative text, two continuity frame titles and reciprocal divergence title; replaced repeated standalone link names with descriptive names and corrected the algebra reference wording. Six scaled/logarithmic slider controls across five scripts now expose the displayed mathematical value via aria-valuetext (the infinity script serves two documents, so seven actual controls across six demonstrations). No mathematical formulas, figures or CSS changed. Added source accessibility tests and extended the relativistic DOM simulation to verify the announced value for every slider state.

Verification: repository check, 32 Python tests and 13 JavaScript suites passed. Reconstructed the baseline from retained source and cumulative patches, restoring the canonical TOC from 0.1.05.06 because an older cumulative archive also contains an obsolete TOC. This restoration is not included in the patch. No strict Jupyter Book build (not installed), browser or assistive technology acceptance. No deployment. Exposition review is targeted, not a new proof of every theorem.

## 0.1.10.04 — Remaining acceptance gate

Before 0.2.00, verify the deployed VERSION and canonical main, successful hosted CI (all Python and JS suites), strict Jupyter Book build and post-build link/asset checks. Inspect Foundations and Chapter 1 navigation, native section numbering, quadrant references, figure captions and cross-references, absence of the former chapter review and preservation of section-level practice. Inspect all published interactives at desktop, tablet and phone widths in both themes, including iframe resizing, keyboard controls, focus, scaled slider announcements with assistive technology, contrast, graph readability and reset behavior. Verify external media and provenance. Record evidence and resolve blocking findings before author acceptance. Source tests do not establish rendered acceptance. No milestone tag, deployment or Chapter 2 publication authorized.

## 0.1.10.05 — Titled tip correction

Author screenshot shows the quantifier tip title merged into its body. Both titled native tip directives in Chapter 1 were replaced by the established custom admonition with tip class. The four existing Preamble tips already use this syntax. Added a source regression check; rendered acceptance remains pending.

- 0.1.10.06: Standardized instructional admonitions and associated nested directives on backtick fences; removed redundant Tip prefixes. Rendered acceptance pending; public VERSION unchanged.

## 0.1.10.08 superseding decision

The earlier review-specific findings are historical. The review and its dedicated tests are removed by author decision. Acceptance now requires seven instructional sections, section-level practice, and no end-of-chapter review, summary or glossary.
