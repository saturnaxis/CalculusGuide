# Chapter 1 review audit — 0.1.09.02

Reviewed all fourteen questions and answers independently against the seven instructional topics. All original answers are correct. The following analytical checks establish the results; numerical regression samples supplement rather than replace proofs.

| Item | Analytical verification |
|---|---|
| 1 | Both affine branches tend to 3; right branch includes target and gives 3. |
| 2 | Constant branches have unequal limits 2 and 4; point value cannot repair discontinuity. |
| 3 | Factor difference of squares; cancellation valid only away from 3; limit 6. |
| 4 | Conjugate multiplication for nonzero h near zero; radicand positive, denominator tends to 6. |
| 5 | Rescale to standard sine limit in radians; factor 2. |
| 6 | Cosine bounded by ±1; multiply by nonnegative x squared; squeeze to zero. |
| 7 | Positive numerator near 2, denominator changes sign and vanishes; opposite infinite limits. |
| 8 | Divide by x squared; reciprocal terms vanish; denominator tends to nonzero 2. |
| 9 | Continuous polynomial branches; 2A+1=7 gives A=3. |
| 10 | Polynomial continuous on closed interval, opposite endpoint signs; IVT gives existence only. |
| 11 | Arbitrary positive epsilon, delta=epsilon/3; exact error identity establishes implication. |
| 12 | Triangle inequality gives |x+2|<5 for |x-2|<1; min(1,0.1/5) is sufficient, not claimed optimal. |
| 13 | Constant acceleration model; difference quotient u+at+ah/2 has velocity units; limit 14 m/s. |
| 14 | Positive increasing linear density; endpoint sums bound mass; arithmetic sums give 6±4/n kg; squeeze to 6 kg; gap 8/n kg; minimum n=40. |

Coverage: two items per section, in section order. The review samples methods rather than testing every theorem or physical application. Retained the existing unnumbered admonition, canonical label, shared answer dropdown and all numerical answers. Clarified selected explanations, the numerator/denominator terminology and constant-acceleration assumption. No additional terminology tips required. Seven new Python test methods cover the fourteen items; rod checks cover every integer n=1–100. Rendered acceptance remains deferred; Jupyter Book executable unavailable.

**Historical record:** superseded by 0.1.10.08. The reviewed material is no longer published and its dedicated regression suite has been retired.
