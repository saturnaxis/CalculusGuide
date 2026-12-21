# Section 2.1 — The Derivative (approved 2026-12-21)

## Scope and architecture

One published Chapter02/index.md, with derivatives.md included at H2. Retain canonical `derivative` label. Existing H3 labels are transitional; preserve or deliberately migrate them when reorganizing in .02. Native numbering, no manual section numbers in headings. No chapter-end review, summary or glossary.

Final instructional sequence: average and instantaneous rates; definition (both equivalent limit forms); derivative notation; evaluation from definition; derivative as a function; tangent and normal lines (exceptional cases); differentiability and continuity (proof, corners, cusps, vertical tangents, discontinuities, endpoint conventions); physical interpretation. Group practice after exposition. Keep standard terminology with context, readable display math, backtick fences and symbolic-first/numeric-last physical examples. No derivative rules needed to solve final 2.1 exercises. Move existing rule table to 2.2 development notes and rewrite or relocate acceleration material during .02. Preserve all prototype content in .01.

Five embedded examples: linear rate, quadratic definition, reciprocal/radical definition, tangent/normal geometry, physical velocity. Five worked and ten independent problems with individual worked solutions and shared concise answers. Verify domains, units and signs. Three original reproducible Matplotlib figures: secant/tangent, aligned function/derivative plots, differentiability cases. Static-first tab-set for secant interactive; retain x², signed h, undefined zero state, variable base point, compact controls, rise/run, clipping, accessible values and mobile stacking. Existing video optional; verify link later. Manim rendering not required.

| Pass | Scope | Acceptance |
|---|---|---|
| 0.2.01.01 | Roadmap, acceptance record, H2 include and stable labels | Source navigation, preservation and regression checks |
| 0.2.01.02 | Eight conceptual subsections, definitions, proof and five examples | Math, prerequisite sequencing, domain restrictions |
| 0.2.01.03 | Three static figures | Reproducibility, geometry, captions, alt text |
| 0.2.01.04 | Secant interactive modernization and tab-set | Both directions, zero, variable base point, reset, clipping, accessibility |
| 0.2.01.05 | Five worked and ten independent problems | Independent mathematical and units audit |
| 0.2.01.06 | Integrated acceptance and cumulative patch | All tests, strict build where available, documentation and packaging |

Instant only; ask permission before any agentic handoff. Public VERSION remains 0.2.00 until final minor-release acceptance. Preserve Foundations and Chapter 1. Chapter 5 owns full transcendental/inverse treatment; Chapter 3 owns derivative-based applications. No deployment in internal passes.
