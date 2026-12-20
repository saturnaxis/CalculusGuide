# Active release — 0.1.06

Baseline: v0.1.05. Keep VERSION unchanged until final packaging. Instant only; obtain explicit author permission before any agentic handoff.

| Pass | Scope | Status |
|---|---|---|
| 0.1.06.01 | Baseline verification and section organization | Complete (source) |
| 0.1.06.02 | Continuity at points and intervals; discontinuity classification | Complete (source) |
| 0.1.06.03 | Continuity laws and elementary functions | Complete (source) |
| 0.1.06.04 | Intermediate and Extreme Value Theorems | Complete (source) |
| 0.1.06.05 | Physical applications and model transitions | Complete (source) |
| 0.1.06.06 | Figures, interactive demonstrations and practice | Complete (source) |
| 0.1.06.07 | Integrated audit, tests and packaging | Complete (source) |

## Section 1.5 organization

Author `Chapter01/continuity.md` with H2 title Continuity and canonical label `limits-continuity`. Include in `Chapter01/index.md` once instructional content is ready. No new TOC entry; use native H3/H4 hierarchy and preserve consolidated Foundations.

1. Continuity at a Point and on Intervals (`limits-continuity-point`): three conditions (defined value, existing finite limit, equality); relative-domain and one-sided endpoint continuity, interior versus endpoint tests. Distinguish continuity from differentiability. Embedded example 1: choose a parameter for a continuous piecewise function.
2. Classification of Discontinuities (`limits-discontinuities`): removable, jump, infinite and oscillatory behavior, using one-sided limits and domain qualifications. Distinguish excluded points from discontinuities at points in the domain; classify singularities at excluded points via limiting behavior. Embedded example 2: classify piecewise and rational behavior without conflating holes and poles.
3. Continuity Laws (`limits-continuity-laws`): sums, differences, products, quotients with nonzero denominator, composition with appropriate domains, powers, radicals, trig, exponential and logarithmic functions on their natural domains. Group by family and use previously established limit laws. Embedded example 3: determine intervals of continuity of a composite function.
4. Intermediate Value Theorem and Extreme Value Theorem (`limits-continuity-theorems`): continuity on a closed interval; IVT guarantees attainment of intermediate values, not uniqueness; sign-changing root brackets, bisection concept and counterexamples when hypotheses fail. EVT guarantees attainment of maximum and minimum, not their locations or uniqueness. Retain EVT as specified in TABLE_OF_CONTENTS.md and DEVELOPMENT_MAP.md. State the theorems with intuitive explanations; do not pretend graphical evidence proves them. Embedded example 4: bracket a root and explain what is guaranteed.
5. Physical Applications (`limits-continuity-physics`): piecewise position models, matching conditions, idealized abrupt velocity changes (supplied velocities or prior limit definition, no derivative rules), continuous quantities versus model-dependent jumps, physical domains and units. Embedded example 5: match a piecewise trajectory at a transition, symbolic first and numeric last. Distinguish continuity from smoothness and avoid claiming every physical quantity is continuous.
6. Practice Problems (`limits-continuity-practice`): retain five embedded examples, four grouped worked problems with individual solution dropdowns and ten independent problems with concise shared answer key. Cover endpoint tests, discontinuity types, laws, theorem hypotheses, physical units and model interpretation.

## Multimedia and acceptance

Plan reproducible Matplotlib figures for discontinuity classification and theorem hypotheses. Consider one responsive original JS demonstration of adjustable piecewise matching and one root-bracketing exploration, with explicit distinction between numerical evidence and theorem guarantees. Use static-first tabs only for equivalent representations. Reuse existing responsive iframe and theme conventions; no PhET. Add numerical model tests and source/rendered heading checks. Preserve canonical labels and previous content. Inspect static figures and, when available, browser keyboard access, mobile and light/dark layouts. Run strict build and post-build checker when available; report blockers explicitly. Avoid derivative rules, L'Hôpital and Taylor series. Final minor release: cumulative changed-files ZIP, update VERSION, reader-facing README and development metadata only after audit. Verify final archive on a clean preceding final release without intermediate patches, include any outstanding corrective files and rerun regression checks after extraction. No deployment without authorization.

## Baseline verification — 0.1.06.01

Reopened v0.1.05 working source. All 45 entries in final v0.1.05 patch match working source byte-for-byte; ZIP integrity passed. Repository checker confirms VERSION 0.1.05 and six published TOC pages. 19 Python tests and eight Node suites passed. Jupyter Book executable absent; strict build and browser checks remain pending. Archived prior active release. Planning only: no public content or navigation changed.

## 0.1.06.02
Added continuity and discontinuity sections, two examples, table pipe correction and scoped target-heading CSS safeguard. Added source table-pipe and rendered table/heading structure checks. Computed CSS and strict build still require rendered verification.

## 0.1.06.03
Added algebraic and composition laws, elementary function domain table, exponential/logarithmic continuity arguments and composite domain example. Updated source and rendered heading checks; preserved prior rendering corrections.

## 0.1.06.04
Added IVT and EVT statements, exact bisection example, error bound, uniqueness distinction and counterexamples. Updated canonical heading and example-count checks.

## 0.1.06.05
Added piecewise collision trajectory, exact one-sided displacement ratios, slack spring matching and physical IVT/EVT applications. Fifth embedded example and canonical heading checks added. Prior rendering corrections retained.

## 0.1.06.06
Added three reproducible figures, two responsive interactive models, four worked and ten independent problems. Retained five examples and previous rendering fixes. Browser and strict build verification pending.

## 0.1.06.07
Reviewed all 19 examples and exercises, regenerated and visually inspected three figures, clarified the separate piecewise model caption, adjusted cubic plot headroom, and retained table and heading fixes. Updated version and reader-facing README. Strict Jupyter Book build and browser computed-style checks unavailable.
