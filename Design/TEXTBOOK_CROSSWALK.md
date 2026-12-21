# Textbook crosswalk

Use the crosswalk for scope and checks, not a prescribed page-by-page rewrite. LH&E = Larson, Hostetler and Edwards; OS = OpenStax Calculus; ST-L = Stewart/Clegg/Watson Calculus 9e (late transcendentals; local syllabus ISBN 9781337624183); ST-E = supplied Early Transcendentals 9e PDF, not interchangeable. Chapter correspondences are topical; section-level mappings should be refined during each chapter's production. 

| Guide | LH&E Spanish TOC (chapter) | OS Volume:chapter / key sections | ST-L chapters | ST-E chapters |
|---|---|---|---|---|
| Preamble: Foundations | P; algebraic portions of 5, 9–10 | V1 1.1–1.5 and Appendix C; V3 1.3, 2.1–2.4 (vector/coordinate basics) | 0–1; later algebraic previews | 1; later algebraic previews |
| 1 Limits and Continuity | 1 | V1 2.1–2.5 | 1 (local limits) | 2 |
| 2 Differentiation | 2 | V1 3 | 2 | 2–3 |
| 3 Applications of derivatives | 3 | V1 4 (linearization, MVT, optimization, etc.) | 3 | 4 |
| 4 Integration | 4 | V1 5; V2 1 overlaps | 4 | 5 |
| 5 Transcendental functions | 5; 7 for L'Hôpital | V1 1, 3.8–3.9, 4.8, 5.6–5.7 | 6; 3, 7 as relevant | 1, 3, 4 |
| 6 Applications of integration | 6 | V1 6; V2 2 overlaps | 5, 8 | 6, 8 |
| 7 Techniques | 7 | V2 3.1–3.7; V1 4.8 | 7 | 7 |
| 8 Series | 8 | V2 5.1–5.6, 6.1–6.4 | 11 | 11 |
| 9 Parametric/polar | 9 | V2 7.1–7.5; V3 1 overlaps | 10 | 10 |
| 10 Vectors/geometry | 10 | V3 2.1–2.7 | 12 | 12 |
| 11 Vector functions | 11 | V3 3.1–3.4 | 13 | 13 |
| 12 Partial derivatives | 12 | V3 4.1–4.8 | 14 | 14 |
| 13 Multiple integrals | 13 | V3 5.1–5.7 | 15 | 15 |
| 14 Vector calculus | 14 | V3 6.1–6.8 | 16 | 16 |
| 15 Differential equations | 15 | V2 4.1–4.5; V3 7.1–7.4 | 9, 17 | 9, 17 |

Larson sequence recalls Calculus I (Ch 1–4), Calculus II (6–8), and Calculus III (9–14). This is the author's historical recollection, not the current ETAMU syllabus. Transcendental functions and differential equations explicitly appear in this guide regardless of their local placement. The available translated TOC is similar to the author's English 2nd edition, but chapter/section naming is not assumed identical.

Schaum's Outline 3e: supplementary worked-problem density, short computational practice, reference checks; match topic titles rather than invent section numbers. No exercises copied verbatim.

## Section development procedure

Before drafting a chapter, fill its topic-to-source-section breakdown from the actual reference editions (including local Stewart late-transcendental numbering if relevant). Verify omissions, e.g. vector calculus beyond local Calc III, and use source-independent wording, solution methods and original exercises. Record precise section references when they help the instructor find material. The supplied OpenStax PDFs in the project library and links in REFERENCES.md are reference sources, not files to commit.

## Foundations section-level scope, 0.0.03

| Guide section | OpenStax scope locator | Physics uses |
|---|---|---|
| Numbers and mathematical notation | V1 Appendix C; V1 1.1 domain notation | measurement and intervals (2425), units across all courses |
| Algebraic methods | V1 Appendix C; factoring and radicals in V1 2.3 | energy and finite differences (2425), rearranging force laws (2426) |
| Equations and inequalities | V1 Appendix C; equation solving in V1 1 | trajectories (2425), circuit systems (2426) |
| Functions and their graphs | V1 1.1, 1.4 | calibration, motion (2425), fields (2426), waves (333) |
| Polynomial and rational functions | V1 1.2; later limits V1 4.6 | constant-acceleration models (2425), inverse-square fields (2426), lenses (333) |

These are topic locators, not reproduced text. OpenStax V1 chapter 1 and Appendices C across the volumes establish the precalculus scope; exact Larson Spanish/English section-number matches and local Stewart appendix mappings remain to be checked where needed. Formal limits, derivative rules, transcendental calculus and full spatial geometry stay in their numbered chapters.

## Foundations section-level scope, 0.0.04

| Guide section | Topic locator in OpenStax | Physics uses |
|---|---|---|
| Exponential and logarithmic functions | V1 Ch. 1 (exponentials/logarithms, inverse functions) | RC circuits (2426), damping (333), intensity levels (333), nuclear decay (321) |
| Trigonometric functions | V1 Ch. 1 (trigonometric and inverse functions) | components and rotation (2425), phase and frequency (333) |
| Trigonometric identities | V1 Ch. 1 trigonometric functions; V2 Ch. 3 trigonometric integrals and substitution | projections, energy, wave interference, harmonics, mean-square quantities |
| Applications of trigonometry | V1 Ch. 1 trigonometric functions and transformations; V2 trigonometric integration (later applications) | mechanics (2425), E&M (2426), oscillation, beats and optics (333) |
| Analytic geometry | V1 Ch. 1 functions and graph transformations; V2 Ch. 7 conic sections | trajectories, reflectors, and orbital geometry (2425, 333) |

Author decision: expand the Preamble trigonometry into three pages, including a canonical, directly linkable formula reference and separate physics applications. Treat the above as topic locators rather than verbatim reproduction or edition-specific page numbers. In 0.0.05, connect Euler form and complex arithmetic back to the identities/phase treatment; defer formal series and calculus of trig/exp/log to their numbered chapters.

## Foundations section-level scope, 0.0.05

| Guide section | Topic locator | Physics uses |
|---|---|---|
| Coordinate systems | OpenStax V2 parametric/polar coordinates; V3 spatial coordinates | radial fields, orbit geometry, symmetry |
| Vector algebra | OpenStax V3 vectors and geometry; Larson vectors/spatial geometry | displacement, force, work, torque, magnetic force |
| Complex numbers and Euler form | Algebraic bridge to V2 power series and V1 trig; physics supplement | phase, AC signals, quantum amplitudes |
| Finite sums and products | OpenStax V1 integration sums and V2 sequences/series (finite algebra preview) | discrete center of mass, work, samples |

Topical locators only; formal limits, integration, series and spatial vector calculus are deferred to the numbered chapters. Physics spherical convention is explicitly defined; do not assume other texts use the same angle notation.

## Chapter 2 approved section-level scope (0.2.01.01)

| Guide | OpenStax V1 topic locator | Boundary |
|---|---|---|
| 2.1 The Derivative | 3.1–3.2 | Limit definition, notation, differentiability; no rule-dependent exercises in final section |
| 2.2 Basic Differentiation Rules | 3.3 | Constant, power, sum, product, quotient |
| 2.3 Derivatives of Trigonometric Functions | 3.5 | Six trig derivatives; radians and Chapter 1 limits |
| 2.4 The Chain Rule | 3.6, preview 3.9 | Composite functions; concise exp/log derivative previews |
| 2.5 Implicit Differentiation | 3.8, preview 3.7 | Implicit slopes; inverse preview only |
| 2.6 Higher-Order Derivatives | 3.2–3.4 | Repeated derivatives and physical meaning |
| 2.7 Differentiation in Physics | 3.4 | Physical rates and units, not optimization or related-rate methods |

LH&E Chapter 2 and Stewart late-transcendental Chapter 2 remain chapter-level locators; exact edition-specific section numbers are not asserted. OpenStax locators follow the established V1 chapter mapping and should be checked against the supplied edition during drafting. Chapter 5 retains full exp/log, inverse, inverse trig, hyperbolic calculus and logarithmic differentiation. Chapter 3 retains derivative-based applications (including related rates, extrema and linearization); Chapter 7 retains full L’Hôpital treatment. No change to the 15-chapter sequence.
