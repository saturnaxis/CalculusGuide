# Section 1.7 — Applications of Limits

Planning pass 0.1.08.07; baseline 0.1.08.06 over public VERSION 0.1.07. No instructional files added in this pass.

## Coverage and prerequisites

Source review of Chapter01/index.md and the six included fragments establishes the following boundaries:

| Existing section | Existing coverage to reference, not repeat |
|---|---|
| 1.1 | Quadratic position, secant slopes, instantaneous velocity, one-sided limits |
| 1.2 | Limit laws, factoring, conjugates, switching force and acceleration |
| 1.3 | Squeeze theorem, sine/cosine ratios, pendulum height and paraxial optics |
| 1.4 | Dominant powers, inverse-square forces, exponential relaxation, far-field relative error |
| 1.5 | Piecewise trajectories, slack springs, IVT/EVT and bisection |
| 1.6 | Quantifiers, tolerance selection, deterministic and statistical uncertainty |

Use existing Foundations material on finite sums, modeling, dimensional analysis and approximations. No derivative rules, integration rules, Taylor series, l'Hôpital's rule or relativistic dynamics derivation assumed. Supplied physical laws are models, not derived here. Distinguish exact limits from finite approximations and model validity from algebraic existence. Retain undergraduate vocabulary with first-use context, symbolic-first calculations, units and interpretation.

## Organization and embedded examples

Add Chapter01/applications-of-limits.md as a single include after formal-definition.md; no TOC entry. Use H2 `Applications of Limits` with label `limits-applications`, six H3 headings with labels below. Five embedded examples, one per conceptual subsection.

1. **Instantaneous rates of change** (`limits-applications-rates`). Define average charge transfer rate and energy transfer rate over nonzero h. Example 1: Q(t)=Q0+At^2, A=0.30 C/s², t=2 s; quotient A(2t+h), limit I=1.20 A. Acknowledge analogy to 1.1 rather than rederive velocity. Introduce instantaneous power by definition, not derivative rules. Figure: energy versus time and secants with positive and negative h; use E(t)=Bt³, B=1 J/s³, t=1 s, slopes 3+3h+h² in W. Interactive optional but planned below.
2. **Local linear approximations** (`limits-applications-local`). Define local response coefficient as limit of change divided by input change; distinguish it from a global proportionality. Example 2: area of isotropically expanding square, side L=L0(1+alpha ΔT), alpha=12e-6 K^-1, L0=0.50 m. Relative area change =2alpha ΔT+alpha² ΔT²; ratio to ΔT tends to 2alpha. At ΔT=50 K exact relative change 0.00120036, linear 0.0012, relative error of change ≈0.02999%. Assume constant linear expansion coefficient in the supplied model; not an exact universal law. Discuss zero-input ratio exclusion. No Taylor expansion.
3. **Limiting regimes of physical models** (`limits-applications-regimes`). Define dimensionless beta=v/c and gamma=(1-beta²)^(-1/2), |beta|<1. Example 3: supplied relativistic momentum p=gamma mv; ratio p/(mv) for nonzero v tends to 1 as beta→0. At beta=0.10, gamma≈1.0050378, excess relative to classical momentum ≈0.504%; relative error against exact momentum ≈0.501%. State denominator convention; no claim that p itself tends to a nonzero classical value. Figure and interactive compare exact and classical normalized momentum and relative error, beta in [0,0.95], ratio at zero shown as continuous extension. No singular evaluation at beta=1.
4. **Discrete sums and continuous systems** (`limits-applications-sums`). Define linear mass density λ(x)=λ0+kx on [0,L], λ0,k≥0. Example 4: equal-width right endpoint mass approximation M_n=(L/n) sum_{j=1}^n (λ0+k j L/n)=λ0 L+k L²(n+1)/(2n). Left endpoint analog with (n-1)/(2n); squeeze gives M=λ0 L+k L²/2. λ0=2 kg/m, k=1 kg/m², L=3 m gives 10.5 kg; n=6 gives bounds 9.75 and 11.25 kg. Justify bounds for nondecreasing density, not merely assume limit is physical mass. Figure and interactive show rectangles and bounds; no integral notation required.
5. **Physical consistency and model validation** (`limits-applications-validation`). Use limiting cases as necessary checks, not sufficient proof of correctness. Example 5: supplied parallel resistance R_eq=R1 R2/(R1+R2), R1>0, R2>0. As R2→0+ limit 0; as R2→∞ limit R1. Candidate incorrect model R1+R2 fails both checks. R1=100 Ω, R2=900 Ω gives 90 Ω; relative departure from open-branch limit 10%. Explain ideal short/open circuit and assumptions of positive ohmic resistors. Do not repeat IVT/bisection or formal tolerance proofs.
6. **Practice problems** (`limits-applications-practice`). Group four worked problems with individual solution dropdowns and ten independent problems with shared answer dropdown, per SECTION_TEMPLATE.md.

## Practice specification and answer checks

Worked (show symbolic reasoning before numbers):

- W1: E(t)=E0+Bt³, B=2 J/s³, t=2 s. Quotient B(3t²+3th+h²), limit 24 W.
- W2: expanding cube V=V0(1+alpha ΔT)^3. Relative volume change per kelvin tends to 3alpha; alpha=10^-5 K^-1 gives 3e-5 K^-1. At ΔT=100 K exact fractional change 0.003003001; linear 0.003, relative error of change ≈0.09993%.
- W3: require classical momentum relative error against exact ≤1%. For nonzero speed, 1-sqrt(1-beta²)≤0.01 implies |beta|≤sqrt(0.0199)≈0.1411. At zero use continuous extension. Explain difference from excess relative to classical momentum.
- W4: rod λ=1+2x in SI, L=2 m. Left/right mass estimates 6∓4/n kg, exact 6 kg; n=8 gives 5.5 and 6.5 kg. For right estimate absolute error ≤0.10 kg, n≥40.

Independent (concise shared answer key):

1. Q=Q0+at+bt², a=1 C/s, b=0.5 C/s², t=3 s: 4 A.
2. E=E0+Bt², B=3 J/s², t=2 s: 12 W.
3. L=L0(1+alpha ΔT), relative length change per kelvin: alpha, units K^-1.
4. Square area model, alpha=2e-5 K^-1, ΔT=100 K: exact fractional change 0.004004, linear 0.004; error relative to exact change ≈0.09990%.
5. Relativistic momentum at beta=0.60: gamma=1.25, excess relative to classical 25%, classical relative error against exact 20%.
6. Limit of normalized momentum p/(mc)=beta/sqrt(1-beta²) as beta→1−: +∞; model domain excludes endpoint.
7. Uniform rod λ=3 kg/m, L=2 m: every equal-width sum gives 6 kg.
8. Rod λ=2+x in SI, L=4 m, n=4: left 14 kg, right 18 kg, limit 16 kg.
9. Parallel R1=60 Ω, R2→∞: 60 Ω; R2→0+: 0 Ω.
10. Candidate R=R1 R2/(R1+2R2), fixed R1>0: large-R2 limit R1/2, fails open-branch test; units alone do not validate model.

## Media and regression design

Original Matplotlib script scripts/figures_limits_108.py; three figures under _static/figures: limits-energy-rate.png, limits-relativistic-regime.png, limits-mass-sums.png. Use readable axis labels with units, distinguish curves by line style as well as color, mark limiting values and exclude undefined quotient points. Static-first tab sets for equivalent interactive views only. Two original JS interactives: relativistic regime (beta slider, exact/classical normalized momentum and error; zero extension labeled) and mass sums (integer n=1–100, left/right bounds, exact limiting mass, rectangle graph). Energy-rate figure static only unless later justified; avoid redundant secant interactive from 1.1. Place responsive HTML/JS under existing _extras/_static/interactives convention; no external dependencies or PhET. Keyboard controls, accessible labels, no horizontal overflow, resize on tab activation. Test endpoints, error denominator, monotonicity of mass bounds, n=1 and n=100, unit labels and zero handling. Check actual rendered desktop/mobile behavior when available.

## Implementation passes

| Pass | Scope |
|---|---|
| .07 | Planning and coverage review (this document) |
| .08 | Create include and first two subsections; examples 1–2; energy-rate figure |
| .09 | Limiting regimes and example 3; relativistic figure and interactive/tests |
| .10 | Discrete sums and example 4; mass figure and interactive/tests |
| .11 | Model validation and example 5; four worked problems |
| .12 | Ten independent problems and answer key; complete source and mathematical audit |
| .13 | Integrated acceptance audit, regression checks, rendered verification when available, cumulative changed-files ZIP over clean 0.1.07 |

Each pass: Instant only, no handoff without permission, incremental changed files only. Keep VERSION 0.1.07 until final acceptance. Final audit includes outstanding .06 qualitative exercise/caption review, rendered anchors, admonition density, all previous fixes, native headings and six public TOC entries. Update repository/build checks as content becomes complete; do not require unfinished sections in early passes. Review all 19 new problems independently, check numeric answers and units, verify media generation and JS tests. If strict build/browser unavailable, report explicitly and do not claim rendered acceptance. Chapter review remains 0.1.09; chapter acceptance 0.1.10.
