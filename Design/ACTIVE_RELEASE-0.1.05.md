# Active release — 0.1.05

Baseline: v0.1.04. Keep VERSION unchanged until final packaging. Instant only; obtain explicit author permission before agentic handoff.

| Pass | Scope | Status |
|---|---|---|
| 0.1.05.01 | Baseline verification and section organization | Complete (source) |
| 0.1.05.02 | Infinite limits and vertical asymptotes | Complete (source) |
| 0.1.05.03 | Limits at infinity and horizontal asymptotes | Complete (source) |
| 0.1.05.04 | Analytical methods and polynomial asymptotes | Complete (source) |
| 0.1.05.05 | Physical applications and model validity | Complete (source) |
| 0.1.05.06 | Figures, interactive demonstrations and practice | Complete (source) |
| 0.1.05.07 | Integrated audit, tests and packaging | Complete (source) |

## Section 1.4 organization

Author `Chapter01/infinite-limits.md` with H2 title Infinite Limits and Limits at Infinity and canonical label `limits-infinite`. Include in Chapter01/index.md once instructional content is ready. No new TOC entry; native H3/H4 headings, consolidated Foundations unchanged.

1. Infinite Limits (`limits-infinite-behavior`): distinguish unbounded behavior from finite nonexistence; signed one-sided and two-sided infinite limits; infinity is not a real number. Compare 1/x and 1/x² near zero; avoid treating infinity as an arithmetic operand.
2. Vertical Asymptotes (`limits-vertical-asymptotes`): at least one one-sided infinite limit suffices; factor and inspect signs on punctured neighborhoods; distinguish removable holes from poles and finite jumps. A denominator zero alone is insufficient.
3. Limits at Infinity (`limits-end-behavior`): independent positive/negative input directions; reciprocal positive powers; finite horizontal asymptotes can differ by direction and may be crossed. Distinguish input infinity from output infinity. Include exponential decay using established Foundations results.
4. Analytical Methods (`limits-infinity-methods`): group rational degree cases, dominant terms, radical rationalization and polynomial division by family; preserve leading coefficient signs and parity, sqrt(x²)=|x|; quotient law only with nonzero limiting denominator. Define polynomial asymptote via vanishing difference, with linear/slant as special case. No L'Hôpital, derivatives or series. Include method-selection reference.
5. Physical Applications (`limits-infinity-physics`): inverse-square force magnitude near zero and far away, explicitly distinguish point-source idealization from finite-size physics; terminal velocity using supplied exponential model with positive time constant (no ODE derivation); far-field approximation with dimensionless ratio and quantified error. Symbolic first, numeric last, units and model domain.
6. Practice Problems (`limits-infinity-practice`): five embedded examples distributed across exposition, four grouped worked problems with individual dropdowns and ten independent problems with concise shared answer key. Verify signs, both approach directions and numerical units independently.

## Multimedia and acceptance

Plan reproducible Matplotlib figures comparing signed poles and contrasting end behavior; consider one responsive original JS exploration of approach direction and asymptotes with separate near-pole and far-field views. Use static-first tabs only for equivalent representations; avoid plotting across singularities or implying a finite plotting window proves a limit. Reuse existing responsive iframe and theme conventions; no PhET. Add numerical model tests and source/rendered heading checks. Preserve canonical labels and previous content. Inspect static figures and, when available, browser keyboard access, mobile and light/dark layouts. Run strict build and post-build checker when available; report blockers explicitly. Final minor release: cumulative changed-files ZIP, update VERSION, reader-facing README and development metadata only after audit. No deployment without authorization.

## Baseline verification — 0.1.05.01

Reopened reconstructed v0.1.04 source. All 20 entries in final v0.1.04 patch match working source byte-for-byte; ZIP integrity passed. Repository checker confirms VERSION 0.1.04 and six published TOC pages. 19 Python tests and seven Node suites passed. Jupyter Book executable absent; strict build and browser checks remain pending. Archived prior active release. Planning only: no public content or navigation changed.

## 0.1.05.02
Added two subsections and two embedded examples, signed divergence threshold argument, parity/sign table, hole and jump distinction. Added source and rendered heading checks. Figures deferred to .06.

## 0.1.05.03
Added independent input directions, threshold arguments, reciprocal powers, horizontal asymptote crossings, exponential decay and growth, contrasting end behavior and third embedded example. Updated source and rendered heading checks.

## 0.1.05.04
Added rational degree and sign cases, radical extraction and conjugates, polynomial asymptotes and division, fourth embedded example and method-selection table. Updated source and rendered heading checks.

## 0.1.05.05
Added inverse-square and finite uniform sphere models, supplied terminal velocity model with exact tolerance criterion, symmetric two-source far-field force and fifth embedded example. Updated heading checks. Include v0.1.04 Foundations deployment fix in cumulative packaging; final release must be tested against clean preceding final release without intermediate patches.

## 0.1.05.06
Added four worked and ten independent problems, three reproducible figures and two static-first interactive tabs. Browser and strict build verification pending.

## 0.1.05.07
Inspected all three static figures; clarified distinct end-limit values and improved interactive axis labels and off-scale marker handling. Updated release metadata and bundled Foundations correction. Strict build and browser verification pending.
