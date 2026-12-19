# Development roadmap

## Current release: 0.0.08 — Complete Foundations worked practice and consistency review

The Preamble remains unnumbered. Fourteen reference sections now cover real numbers through algebra, transcendental functions, geometry, coordinates, vectors, complex numbers and finite sums/products. Euler form links back to trigonometric identities. Six local JS interactives are available. The repository and Jupyter Book now share the same root; the derivative prototype remains unpublished.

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
| 0.0.10 if needed | Mathematical verification, browser/media and accessibility polish, repository audit |
| 0.1.00 | Only after Preamble is verified complete; begin Chapter 1 and create new chat handoff |

Minor release scope is flexible; do not skip verification. X.Y.ZZ uses Y = chapter currently under development (0 for Preamble). Every chapter transition certifies the preceding chapter as complete and advances Y with ZZ reset to 00.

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
