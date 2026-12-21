# Development roadmap

## Current development: 0.2.01 — The Derivative

Chapter 1 is accepted as complete based on author-confirmed rendered verification (2026-12-21). Chapter 2 development begins with 0.2.01.01; see SECTION-2.1-PLAN.md. Public VERSION remains 0.2.00 during internal passes.

## Foundations minor releases

| Release | Scope |
|---|---|
| 0.0.01 | Initial repository |
| 0.0.02 | Unified style and multimedia foundation |
| 0.0.03 | Preamble structure; five initial reference sections; version migration |
| 0.0.04 | Exponential/logarithmic functions; trig functions, dedicated identities, applications; analytic geometry |
| 0.0.05 | Root-level book migration; coordinates/vectors, complex numbers (Euler form and trig connections), finite sums and products |
| 0.0.06 | Functions and all three trigonometry pages, 57 worked solutions and eight diagrams |
| 0.0.07 | Global equation organization; numbers, algebra, equations, polynomials and rational functions (37 problems) |
| 0.0.08 | Exponentials/logarithms, analytic geometry, coordinate systems, vectors, complex numbers and finite sums/products (82 problems), followed by a 14-section consistency review |
| 0.0.09 | Modeling, approximations, cumulative practice and gaps |
| 0.0.10 | Final Foundations refinement: four figures, inverse-tangent guidance and narrow-column fixes |
| 0.0.11 | Mobile sidebar controls and long-math reading fixes |
| 0.1.00 | Verified Preamble complete; Chapter 1 introduction and handoff |

Minor release scope is flexible; do not skip verification. X.Y.ZZ uses Y = chapter currently under development (0 for Preamble). Every chapter transition certifies the preceding chapter as complete and advances Y with ZZ reset to 00.

## Chapter 1 — Limits and Continuity

| Release | Planned work |
|---|---|
| 0.1.00 | Foundations acceptance, numbered chapter opening and infrastructure |
| 0.1.01 | 1.1 Introduction to Limits: finite rates, graphical and numerical approach, one-sided limits |
| 0.1.02 | Layout and pedagogical refinement of Section 1.1 and Foundations consistency |
| 0.1.03 | 1.2 Limit Laws and Analytical Methods: direct substitution, factoring, rationalization and piecewise expressions |
| 0.1.04 | 1.3 Trigonometric Limits and the Squeeze Theorem |
| 0.1.05 | 1.4 Infinite Limits and Limits at Infinity: asymptotes and end behavior |
| 0.1.06 | 1.5 Continuity: one-sided and interval continuity, IVT and EVT |
| 0.1.07 | 1.6 Formal Definition of a Limit: epsilon-delta, one-sided and infinite variants as appropriate |
| 0.1.08 | Mathematical Language and Context consistency passes (Foundations and Sections 1.1–1.6), followed by 1.7 Applications of Limits: physical models, instantaneous rates and limiting approximations; see ACTIVE_RELEASE.md |
| 0.1.09 | Historical review and cumulative practice (removed in 0.1.10.08); interactive refinements retained |
| 0.1.10 | Integrated mathematical, visual, accessibility and repository audit |
| 0.1.11+ | Corrections as needed |
| 0.2.00 | Verified Chapter 1 completion and transition to Chapter 2 |

Only authored instructional sections enter the numbered TOC. Do not append chapter reviews, summaries, glossaries or cumulative chapter exercises; use section-level practice and searchable reference navigation.

## Chapter 2 — Differentiation (approved sequence)

| Release | Scope |
|---|---|
| 0.2.00 | Chapter opening and infrastructure |
| 0.2.01 | The derivative |
| 0.2.02 | Basic differentiation rules |
| 0.2.03 | Derivatives of trigonometric functions |
| 0.2.04 | Chain rule; concise exponential/logarithmic previews |
| 0.2.05 | Implicit differentiation; inverse differentiation preview |
| 0.2.06 | Higher-order derivatives |
| 0.2.07 | Differentiation in physics |
| 0.2.08 | Chapter-wide acceptance |

Approved 2026-12-21. Chapter 5 owns full transcendental and inverse calculus, including logarithmic differentiation. Chapter 3 owns optimization, related rates, linearization and other derivative-based methods; Chapter 7 owns the full treatment of L’Hôpital’s rule. Chapter 2 previews are limited to immediate prerequisites and physical interpretation. See TEXTBOOK_CROSSWALK.md and SECTION-2.1-PLAN.md.

## Main chapters, in development/publication order

| Entry milestone | Chapter under development |
|---|---|
| 0.1.00 | Limits and Continuity |
| 0.2.00 | Differentiation |
| 0.3.00 | Applications of Differentiation |
| 0.4.00 | Integration |
| 0.5.00 | Transcendental and inverse functions |
| 0.6.00 | Applications of integration |
| 0.7.00 | Integration techniques |
| 0.8.00 | Sequences, series and approximations |
| 0.9.00 | Parametric and polar coordinates |
| 0.10.00 | Vectors and spatial geometry |
| 0.11.00 | Vector-valued functions |
| 0.12.00 | Functions of several variables |
| 0.13.00 | Multiple integrals |
| 0.14.00 | Vector calculus |
| 0.15.00 | Differential equations |

The end-of-edition version after Chapter 15 is an author decision, not an invented Chapter 16. The physics dependency map informs examples, early previews and priorities within chapters, not the chapter numbering. Use a new chat per chapter and bundle the source and handoff at each transition.

## Publication and completion

Use RELEASE_PROTOCOL.md. Only actual authored pages appear in the TOC; use native numbering for all main parts when added. Do not expose drafts as if chapters were complete. Prepare the transition release with completed/entering chapter numbers, checked content, media, full repository audit, and clean strict build. Record remaining limitations in VERIFICATION.md. A minor release is not a transition.

## Instant-first subrelease workflow

Default to Instant for this project. Divide each public release into approximately four or more focused internal subreleases, with a final verification and packaging pass. Internal identifiers (for example 0.1.01.01) do not change VERSION. Preserve and verify the working tree between passes. Ask the author for explicit permission before initiating any agentic handoff; describe the blocker and feasible alternatives first.
