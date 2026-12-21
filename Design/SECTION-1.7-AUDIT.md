# Section 1.7 source audit — 0.1.08.12

Reviewed the actual .11 fragment and .07 plan, then added the ten planned independent problems. All 19 items checked by independent algebra and numerical substitution; the four new Python tests supplement rather than replace the manual reasoning below.

| Item | Independent check and assumptions |
|---|---|
| E1 | Cancel nonzero h in quadratic charge quotient; 2At=1.2 A, C/s; signed transfer. |
| E2 | Square expansion with u=0.0006; exact 0.00120036, linear 0.0012; error 0.029991% against change, not total area. Constant isotropic coefficient. |
| E3 | gamma=1/sqrt(.99); 0.5037815% classical denominator, 0.5012563% exact denominator. Positive mass, abs(beta)<1; ratios at rest extended only. |
| E4 | Direct endpoint sums 9.75 and 11.25 kg, midpoint 10.5 kg; gap 9/n kg. Additive mass and monotone density justify squeeze. |
| E5 | Divide by R2 for open branch; short limit zero; series candidate fails both. 90 ohm and 10% departure from R1. Positive ideal ohmic resistors. |
| W1 | Cubic quotient gives 3Bt²=24 J/s. |
| W2 | Binomial expansion, u=.001; exact .003003001, linear .003; 0.0999334% error; coefficient 3alpha in inverse kelvin. |
| W3 | sqrt(1-beta²)>=.99, both sides nonnegative; abs(beta)<=sqrt(.0199), rest extension. |
| W4 | Direct sums 6±4/n kg; n=8 gives 5.5 and 6.5; n=39 fails tolerance, n=40 meets it. |
| I1 | Linear plus quadratic charge quotient a+2bt=4 A. |
| I2 | Quadratic energy quotient 2Bt=12 W. |
| I3 | Fractional length change alpha times temperature increment, quotient alpha in inverse kelvin. |
| I4 | u=.002; exact .004004, linear .004; 0.0999001% against exact change. |
| I5 | sqrt(1-.36)=.8; gamma=1.25; excess 25%, exact-denominator error 20%. |
| I6 | Numerator tends to one, denominator to zero from above; positive divergence, endpoint excluded. |
| I7 | Constant density times total length =6 kg for all positive integer n. |
| I8 | Direct endpoint sums 14 and 18 kg, common limit 16 kg, gap 16/n kg. |
| I9 | Positive R2, short limit zero and open limit 60 ohm. |
| I10 | Divide by R2; limit R1/2, not R1; dimensional consistency insufficient. |

Read all conceptual prose and solutions; terminology remains standard with local context. Clarified convergence statement for continuous density and monotonic narrowing for the linear example. Existing equations, labels, examples and worked answers retained. Seven section labels and chapter include checked by repository validation; five example admonitions, four solution dropdowns and ten independent answers checked. Figure generation source reviewed: energy quotient excludes h=0, relativistic plot excludes beta=1 and uses two denominators, mass figure uses six segments and n=1–100 convergence. Existing images and interactive files unchanged; JS suites independently check 96 relativistic and 100 mass states. No rendered inspection in this pass; Jupyter Book unavailable. Source audit is not rendered acceptance.
