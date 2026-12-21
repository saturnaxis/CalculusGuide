# Visualization-first audit — 0.1.09.03

Source inventory: 17 standalone demonstrations. Preserve all JS, mathematical models, labels, ranges, figures and book content.

| Interactive | Decision |
|---|---|
| unit-circle | Full-width visual row, 4:6 circle/wave columns above 620 px, stacked below |
| function-transform | Full-width plot, compact controls below |
| limits-squeeze | Full-width plot |
| limits-poles | Full-width plot |
| limits-far-field | Full-width plot |
| limits-bisection | Full-width plot; wrap slider/output |
| limits-piecewise-continuity | Full-width plot; wrap slider/output |
| limits-epsilon-delta | Full-width plot; wrap slider/output |
| beats | Retain stacked full-width time traces for comparison |
| sinusoid | Retain full-width plot |
| vector-addition | Retain square plane and side controls |
| complex-product | Retain square plane and side controls |
| limit-approach | Retain compact single plot and side controls |
| secant-tangent | Retain plot-first layout |
| limits-small-angle-error | Retain compact bar chart and numerical panel |
| limits-relativistic-regime | Retain .15 graph-first layout |
| limits-mass-sums | Retain .15 graph-first layout |

Wide analytical plots capped at 680 CSS pixels to avoid excessive height; controls collapse at 430 px. No changes to JS or static figures. Repository validation, 30 Python tests and 13 JS suites passed. Standalone Chromium file navigation blocked by administrator; inline-source fallback timed out after switching to fresh pages. No complete rendered acceptance claim. New browser audit script is provided for local execution. Verify embedded frame sizing, labels, keyboard interaction and light/dark layouts on deployment. VERSION remains 0.1.08.
