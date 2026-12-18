# Development roadmap

## Current release: 0.0.04 — Exponentials, trigonometry and analytic geometry

The Preamble is unnumbered. Ten reference sections now cover real numbers through algebra, functions, exponential/logarithmic functions, trigonometric functions, identities, applications, and analytic geometry. The trigonometric identities page is a canonical quick reference, with 12 linked formula families. Three new local JS interactives illustrate unit-circle projections, sinusoidal parameters, and beats. The derivative prototype remains in source, not public navigation.

## Foundations minor releases

| Release | Scope |
|---|---|
| 0.0.01 | Initial repository |
| 0.0.02 | Unified style and multimedia foundation |
| 0.0.03 | Preamble structure; five initial reference sections; version migration |
| 0.0.04 | Exponential/logarithmic functions; trig functions, dedicated identities, applications; analytic geometry |
| 0.0.05 | Coordinates/vectors, complex numbers (Euler form and trig connections), finite sums and products |
| 0.0.06 | Mathematical modeling, cumulative exercises/answers, fill gaps |
| 0.0.07+ | Mathematical verification, browser/media and accessibility polish, repository audit |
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
