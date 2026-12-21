# Mathematical Language and Context — authoring guide

Established in 0.1.08.01 after the live, read-only audit of home, Preamble, consolidated Foundations and Chapter 1 through Section 1.6. The deployed page contained Section 1.6, but its exact VERSION was not exposed. This guide records the author's revised decision: preserve standard undergraduate vocabulary; provide context rather than simplify the language indiscriminately. This is internal guidance, not a new public glossary.

## Decisions and treatments

| Expression | Treatment |
|---|---|
| Prove forward | Replace with “Verify the chosen value of $\delta$” in finite proofs; specify the actual threshold/tolerance in other cases. |
| Work backward; working backward | Replace with “Determine a suitable value of $\delta$,” or a context-specific tolerance/threshold. Distinguish finding a candidate from establishing its validity. |
| Punctured neighborhood (also hyphenated or plural) | Describe the interval around the approach point excluding the point itself. Preserve $0<\lvert x-a\rvert<\delta$, appropriate domain restrictions, and one-sided conditions. |
| Hypothesis, radicand, parity, multiplicity, extraneous root | Retain. Briefly explain conditions required by a theorem, expression under a radical, even/odd classification, number of repetitions of a factor, and candidate root that fails the original equation, respectively, if not already clear. |
| Monotonicity, strict monotonicity | Retain. Distinguish nondecreasing/nonincreasing from strictly increasing/strictly decreasing. |
| Positive divergence, asymptotic behavior | Retain. Positive divergence means approaching positive infinity, not necessarily increasing monotonically. Explain the relevant limit or asymptote. |
| Admissible values, vanishing fractional error, deterministic error bound | Retain. Context: permitted values under stated restrictions, fractional error approaching zero, and a guaranteed error bound under specified assumptions, respectively. |
| Quantifier, implication, negation | Retain. Explain logical meaning and order where needed; do not substitute a weaker condition or remove formal notation. |

Use an inline gloss when a few words suffice. Use a tip for a substantive distinction or example, once per meaningful introduction. Do not prescribe one tip per term, insert a tip solely to repeat adjacent text, or use simplistic substitutes for standard terminology.

### Example treatments

- Inline: “The radicand, the expression under the radical, must be nonnegative for a real square root.”
- Tip: use the example in SECTION_TEMPLATE.md for hypotheses and conclusions if the existing discussion needs context.
- Formal proof: determine a suitable positive delta; then verify the implication for every domain input satisfying the strict input restriction. In an infinite limit use the actual positive threshold and the appropriate signed inequality. A graph is illustrative, not proof.
- Quantifiers: explain that $\forall$ means “for every” and $\exists$ means “there exists”; their order changes the assertion. Pair with the formal definition rather than introducing an isolated logic lesson.

## Audit queue

These are review targets, not mandatory word substitutions. Confirm each against the current source and add context only if needed. Preserve technical vocabulary except the explicitly designated replacements.

| Scope | Context to review |
|---|---|
| Foundations: numbers, algebra, equations | Admissible values; interior/exterior of intervals; monic quadratic; extraneous roots; strict versus non-strict inequalities. |
| Foundations: functions, polynomials/rationals, exponentials/logs | Codomain and range; radicand; multiplicity; zeros, holes and singularities; attenuation; multiplicative changes. |
| Foundations: trigonometry | Signed projections; principal angles; integrand as a preview; components; sinusoids and quadrant determination. |
| Foundations: geometry, coordinates, vectors | Locus; implicit/parametric equations; normal direction; orthonormal basis; right-handed coordinates; radial/spatial radius; azimuth; commutative/associative laws. |
| Foundations: complex numbers, sums/products | Argument, modulus and principal interval; summand; reindexing and telescoping cancellation; rectangular/triangular sum ranges. |
| Foundations: modeling, dimensions, approximations, cumulative practice | Isotropy; irradiance; residual; kinematic; axial/transverse; specified approximation regime and retained/neglected terms. |
| 1.1 | Secant, local behavior, plotting resolution, persistent oscillation. |
| 1.2 | Replace designated neighborhood phrases; theorem hypotheses; denominator restrictions; radicand; physical transverse motion. |
| 1.3 | Replace designated neighborhood phrases; oscillatory factors and envelopes; first/second-order ratios; fractional error and conservative bounds. |
| 1.4 | Input/output infinity; parity; monotonicity; dominant powers and residual terms; asymptote accuracy. |
| 1.5 | Relative-domain continuity; discontinuity categories; real-number completeness, strict monotonicity, bracketing and bisection. |
| 1.6 | Replace designated proof and neighborhood phrases (including inflected/hyphenated variants); explain quantifiers, negation, uniform lower bounds, thresholds, domains accumulating near the approach point, tolerances and deterministic versus statistical uncertainty. Display dense inequalities where needed. |
| Cross-cutting | Review examples, worked solutions, concise independent answer keys, figure captions and interactive instructions; consolidate redundant lead-ins only where no reference information is lost. |

Do not remove advanced but useful physical measurement material merely because it is advanced. If necessary, place optional detail in a clearly labeled note, retaining the essential derivation and conclusions in the main text. No additional notation or topic page in the public TOC. The existing home/Preamble review is complete for .01; Foundations and Chapter 1 are deferred to the scheduled passes.

Pass .04: Sections 1.1–1.4 reviewed. One tip explains hypotheses, necessary and sufficient conditions; inline context covers secants, plotting resolution, oscillations, radicands, transverse motion, order of ratios, fractional error, parity, dominant powers and residuals. Designated neighborhood/domain wording removed in these sections. Proof terminology in 1.5–1.6 remains queued for .05.

Pass .05: designated phrases removed from Sections 1.5–1.6, including worked solutions and figure alt text. One quantifier tip added; retained formal vocabulary and clarified bisection and deterministic bounds.

Pass .06: clarified that negation interchanges quantifier types without reordering them; signed divergence does not imply monotonicity. Consolidated the hypotheses explanation and aligned epsilon-delta interactive wording with the text. Six terminology tips across the reviewed public source, including Preamble notation.
