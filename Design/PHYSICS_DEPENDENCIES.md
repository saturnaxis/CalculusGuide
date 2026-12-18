# Physics–calculus dependency map

This internal map distinguishes **needed when teaching physics** from **scheduled in calculus**. The book remains arranged as a traditional reference; chapters are developed in numbered order, with early algebraic foundations and brief previews supporting immediate physics needs. OS-UP denotes OpenStax University Physics and HRW denotes Halliday, Resnick & Walker, Fundamentals of Physics 10e. Chapter references are topic locators, not a commitment to use their problems or prose.

## PHYS 2425 — University Physics I (mechanics)

Course authority: [Introductory Physics](https://saturnaxis.github.io/IntroPhysics/home.html). Mechanics timing is course order, not a supplied week-by-week calendar.

| Physics topic / course chapter | Math needed | Guide | Why timing matters |
|---|---|---|---|
| 1 units/measurement | scientific notation, dimensional consistency, percentage and scale | Preamble, 3 | before differentiation |
| 2 vectors | components, trig, dot/cross products | Preamble, 10 | usually before Calc III; vector essentials first |
| 3 one-dimensional motion | difference quotients, derivatives, second derivatives, integral of velocity/acceleration | 2, 4 | high priority concurrent Calc I gap |
| 4 2D/3D motion | component derivatives, parametric trajectories, vector integration | 2, 9–11 | formal vector functions later |
| 5–6 Newton's laws | functions and vector components, differential equations for variable forces | 2, 10, 15 | distinguish constant acceleration from ODE |
| 7 work/kinetic energy | definite integral, dot product, variable force | 4, 6, 10, 14 | net work before/full integral timing |
| 8 potential energy | derivative of potential, conservative work and gradient preview | 2, 4, 12, 14 | formal gradient later |
| 9 linear momentum/collisions | impulse as force integral, derivative of momentum | 2, 4, 6 | integration applied immediately |
| 10 fixed-axis rotation | angular derivatives, mass integrals for inertia | 2, 6, 13 | multiple integration can be deferred through symmetry |
| 11 angular momentum | cross products, time derivative, torque | 2, 10–11 | vectors before Calc III |
| 12 statics/elasticity | torque and center of mass, linear approximations | 3, 6, 10, 13 | physical units and components |
| 13 gravitation | inverse powers, integration over bodies, orbit coordinates | 2, 4, 9–11, 13 | upper-level extensions in mechanics |
| 14 fluids | pressure variation, integration, rates/continuity | 2, 4, 6, 12 | scalar and field interpretations |

Parallel OpenStax University Physics V1 ch 1–14; HRW 10e ch 1–14 are comparison sources with different grouping.

## PHYS 2426 — University Physics II (E&M)

Source: provided Spring 2025 Phys2_syllabus.pdf. Calc II may be concurrent; even a student who finished Calc I may need several Calc III tools. Use simple symmetry before general formulation.

| Scheduled weeks | Physics | Needed technique and guide chapters | OS-UP V2 / HRW 10e |
|---|---|---|---|
| 1–2 | Vectors, electric force | component vectors, inverse square, superposition; Preamble, 10 | ch 5 / ch 21 |
| 3–4 | Electric fields, Gauss law | continuous charge integrals, dot product, area/flux, divergence intuition; 4, 6, 10, 13–14 | 5–6 / 22–23 |
| 5–6 | Potential | line integral, negative derivative/gradient, conservative field; 2, 4, 12, 14 | 7 / 24 |
| 7–8 | Capacitance | variable charge work, energy integral, geometry; 4, 6, 13 | 8 / 25 |
| 9 | Current, resistance | derivative dq/dt, density and cross-section, integration; 2, 4, 6 | 9 / 26 |
| 10 | DC circuits | systems of algebraic equations; exponentials and separable ODE for RC if needed; Preamble, 5, 15 | 10 / 27 |
| 11–12 | Magnetic force and fields | cross products, vector forces, parametric circular motion; 9–11 | 11 / 28 |
| 13–14 | Sources of magnetic fields | Biot–Savart integrals, Ampère circulation; 4, 7, 14 | 12 / 29 |
| 15 | Induction, inductance | time derivative of flux, total vs partial, integral/ODE dynamics; 2, 12, 14–15 | 13–14 / 30 |

Priority previews: dot/cross, integration over charge and line/surface elements, flux/circulation, exponentials and first-order circuits, then gradients/curl/divergence. These are usable before formal multivariable calculus, but the eventual definitions must remain rigorous.

## PHYS 333 — Wave Motion, Acoustics and Optics

Source: supplied Fall 2026 Waves_syllabus.pdf; chapter assignments follow its OpenStax sequence.

| Weeks | Physics / OS-UP | Needed calculus | Guide |
|---|---|---|---|
| 1–2 | Oscillations (V1 ch 15) | sinusoidal derivatives, second-order ODE, exponential decay, phase and energy | 2, 5, 15 |
| 3–4 | Waves (V1 ch 16) | partial derivatives, wave equation, superposition, phase and group velocity | 2, 11–12, 15; Fourier preview |
| 5–6 | Sound (V1 ch 17) | sinusoidal functions, intensity and logarithms, differentiation and integrals | 5, 12, 15 |
| 7–8 | Nature of light (V3 ch 1) | trigonometry, rates, wave functions | Preamble, 2, 12 |
| 9–10 | Geometrical optics (V3 ch 2) | geometry, small-angle approximations, stationary optical path | Preamble, 3, 8–9 |
| 11 | Interference (V3 ch 3) | phase, trig sums, exponential representation | Preamble, 5, 8 |
| 12–13 | Diffraction (V3 ch 4) | integration of contributions, approximations, sinc-like patterns | 4, 7–8; Fourier preview |
| 14–15 | EM waves (V2 ch 16) | spatial/time partials, divergence/curl, wave equation | 12, 14–15 |

HRW ch 15–17 (oscillation/waves), 33–36 (EM waves and optics) supplement this coverage. Fourier analysis and PDE solution methods are extensions beyond the usual calculus sequence, not implied by a chapter on partials.

## PHYS 321 — Modern Physics (upper-level extension)

Authority: current [ETAMU Jupyter Book](https://saturnaxis.github.io/ModernPhysics/home.html), checked 2026-12-18. Not part of the three-course introductory sequence.

| Course chapter | Calculus use | Guide |
|---|---|---|
| 1 Birth of modern physics | scales, rates, approximations | 1–3, 8 |
| 2 Special relativity | functions of velocity, expansions for small v/c | Preamble, 5, 8 |
| 3 Experimental quantum physics | exponential models, spectral functions, optimization | 3, 5, 8 |
| 4 Structure of atom | inverse-power forces/potentials, circular motion | 2, 10–11, 14 |
| 5 Quantum mechanics I | normalization integral, complex exponentials, derivatives, Schrödinger ODE | 4–5, 7, 12, 15; complex preview |
| 6 Quantum mechanics II | boundary conditions, eigenfunctions, expectation integrals, approximation | 4, 7–8, 15 |
| 7 Hydrogen atom and atomic physics | spherical coordinates, radial/angle integrals, partial derivatives | 10, 12–15 |
| 8 Statistical physics | continuous distributions, exponential functions, improper integrals | 5–8, 13 |
| 9 Molecules/lasers | extrema, harmonic approximation, rate equations | 3, 5, 8, 15 |
| 10 Semiconductors | distributions and density of states, Fermi functions | 5, 7, 13 |
| 11 Nuclear physics | exponential decay, coupled rate models (extension) | 5, 15 |
| 12 Particle physics | relativistic functions, distributions and scaling | 5, 8, 13 |

OS-UP V3 ch 5–11 (relativity through particle physics) and HRW ch 37–44 provide secondary comparison. Not all advanced quantum formalisms are prerequisites; include bridge references, not an undergraduate quantum mechanics replacement.

## Build implications

- **Immediate**: foundational functions, derivatives, basic integration, vectors, units and trig. Complete the unnumbered Foundations first, then Chapter 1 (Limits and Continuity) and Chapter 2 (Differentiation). The draft derivative page remains unpublished until Chapter 2.
- **Early**: chain rule, integrals, exponentials, elementary ODEs, continuous charge/work, polar/coordinate elements.
- **Next**: Taylor expansion/small-angle approximations, series and improper integrals, vector and multivariable previews for fields and waves.
- **Full treatment**: all chapters, especially vector calculus even if not explicit in local Calc III. Later bridges for complex/Fourier and PDEs are labeled as beyond core calculus.

Foundations 0.0.03 now provides stable reference pages for numbers/notation (units and measurement), algebra (energy and simplification), equations (kinematics and force systems), functions (calibration and rates), and polynomials/rationals (inverse-square forces and optics). Remaining Preamble sections will add transcendental functions, geometry, vector algebra, complex numbers, sums and modeling before Chapter 1.

## Added Foundations links in 0.0.04

| Reference | Immediate physics connections |
|---|---|
| Exponential/logarithmic algebra | PHYS 2426 RC circuits; PHYS 333 decay envelopes and sound intensity levels; PHYS 321 nuclear decay and distributions |
| Trig functions and special angles | PHYS 2425 components and rotations; PHYS 333 amplitude, frequency and phase |
| Trig identities | PHYS 2425 double-angle projectile range and energy; PHYS 2426 RMS power; PHYS 333 interference, beats, harmonics, squared fields |
| Trig applications | PHYS 2425 force components and coordinate rotation; PHYS 2426 AC power; PHYS 333 phase, interference and small-angle optics |
| Analytic geometry | PHYS 2425 trajectory shapes and gravitation; PHYS 333 reflector geometry; orbital geometry for later physics/astronomy |

These are algebraic previews: formal averaging/integration, calculus-based approximations, vector operations and dynamics remain in their corresponding chapters.

## Added Foundations links in 0.0.05

Coordinate conversions support mechanics, radial electric fields, orbit geometry and atomic coordinates. Vector components, dot and cross products support PHYS 2425 displacement/work/torque and PHYS 2426 force/field geometry. Complex Euler form and phasors support PHYS 333 waves and PHYS 321 quantum amplitudes; real phasor conventions are distinct from complex quantum amplitudes. Finite sum/product notation supports discrete systems, center of mass, numerical work estimates and the eventual integration and series chapters.
