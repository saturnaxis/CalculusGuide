(foundations-trig)=
# Trigonometric functions

Trigonometric functions describe directions, projections, rotations, and periodic phenomena. Although their names originate in triangle geometry, their most useful definitions for calculus are based on the unit circle. The companion [trigonometric identities](trigonometric-identities.md) page collects formulas for direct lookup, and [applications of trigonometry](trigonometric-applications.md) develops their use in physics.

## Angles and radians

An angle in standard position has its vertex at the origin and its initial ray along the positive horizontal axis. Counterclockwise rotation is positive. One revolution is $360^\circ=2\pi\,\mathrm{rad}$. An angle expressed in radians is the ratio of signed arc length to radius,

$$
\theta=\frac{s}{r},\qquad s=r\theta.
$$

Radians are dimensionless; writing $\mathrm{rad}$ distinguishes an angle from an ordinary ratio. When angular quantities appear in calculus or an exponential, use radians. Convert degrees by multiplying by $\pi/180$, and radians to degrees by multiplying by $180/\pi$.

A sector of radius $r$ and angle $0\le\theta\le2\pi$ has area $\tfrac12r^2\theta$, obtained by taking the fraction $\theta/(2\pi)$ of the disk area. Negative angles describe a signed rotation, not a negative physical area.

:::{admonition} Example — Rotation of a wheel
:class: example

A wheel of radius $0.30\,\mathrm m$ turns counterclockwise through $150^\circ=5\pi/6\,\mathrm{rad}$. A point on its rim travels along an arc of length

$$
s=r\theta=(0.30\,\mathrm m)\frac{5\pi}{6}
\approx0.79\,\mathrm m.
$$

This is arc length, not the straight-line displacement between the initial and final points.
:::

(trig-unit-circle)=
## Unit circle and the six functions

On the unit circle $x^2+y^2=1$, the terminal ray of angle $\theta$ meets the circle at

$$
(x,y)=(\cos\theta,\sin\theta).
$$

For an acute angle in a right triangle, $\sin\theta$ is opposite over hypotenuse and $\cos\theta$ is adjacent over hypotenuse. On a circle of radius $r>0$, $x=r\cos\theta$, $y=r\sin\theta$. This generalizes the triangle ratios to all real angles.

:::{admonition} Reference — Six trigonometric functions
:class: formula

$$
\begin{aligned}
\sin\theta&=y/r,& \cos\theta&=x/r,\\
\tan\theta&=y/x,& \cot\theta&=x/y,\\
\sec\theta&=r/x,& \csc\theta&=r/y.
\end{aligned}
$$

Here $(x,y)$ lies on a circle of radius $r>0$. The denominators must be nonzero. Also $\sin^2\theta+\cos^2\theta=1$ since $x^2+y^2=r^2$.
:::

Sine is the vertical projection and cosine the horizontal projection. In the first quadrant both are positive; in the second only sine is positive; in the third both are negative; in the fourth only cosine is positive. The tangent is positive exactly when sine and cosine have the same nonzero sign. The reciprocal functions have the signs of their denominators.

::::{admonition} Interactive — Unit circle and periodic functions
:class: interactive

Move the angle through positive and negative revolutions. The two coordinate projections and the sine and cosine curves show the same signed values. At $\theta=\pi/2$ the horizontal projection vanishes, the vertical projection is $1$, and the tangent is undefined.

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/unit-circle.html" title="Explore unit circle coordinates, sine, cosine, and tangent" loading="lazy"></iframe>
<p><a href="../../_static/interactives/unit-circle.html">Open the interactive separately</a>.</p>
```

For a static reference, see the special-angle table below. The interactive samples angles in degree increments and displays their radian equivalents.
::::

(trig-special-angles)=
### Special angles

The exact values for $0$, $\pi/6$, $\pi/4$, $\pi/3$, and $\pi/2$ come from right triangles with side ratios $1:\sqrt3:2$ and $1:1:\sqrt2$, together with the axis intercepts.

| Angle | Radians | Sine | Cosine | Tangent |
|---|---|---|---|---|
| $0^\circ$ | $0$ | $0$ | $1$ | $0$ |
| $30^\circ$ | $\pi/6$ | $1/2$ | $\sqrt3/2$ | $1/\sqrt3$ |
| $45^\circ$ | $\pi/4$ | $\sqrt2/2$ | $\sqrt2/2$ | $1$ |
| $60^\circ$ | $\pi/3$ | $\sqrt3/2$ | $1/2$ | $\sqrt3$ |
| $90^\circ$ | $\pi/2$ | $1$ | $0$ | undefined |

Use a **reference angle**, the nonnegative acute angle between the terminal ray and the horizontal axis (including the axis cases $0,\pi/2$), and the appropriate quadrant signs to extend these values. Angles that differ by $2\pi n$ with integer $n$ have the same terminal ray.

:::{admonition} Example — Beyond the first quadrant
:class: example

For $\theta=5\pi/6$, the reference angle is $\pi-5\pi/6=\pi/6$. The point lies in quadrant II, so

$$
\sin\theta=\frac12,\qquad
\cos\theta=-\frac{\sqrt3}{2},\qquad
\tan\theta=-\frac1{\sqrt3}.
$$
:::

## Domains, ranges, and periods

A function is periodic if $f(\theta+T)=f(\theta)$ for every angle in its domain, with $T>0$. Its fundamental period is its smallest positive period. Sine, cosine, secant and cosecant repeat every $2\pi$; tangent and cotangent repeat every $\pi$ because reversing both coordinate signs leaves their ratios unchanged.

For integer $n$, the real domains, ranges and fundamental periods are:

| Function | Excluded angles | Range | Period |
|---|---|---|---|
| $\sin$ | none | $[-1,1]$ | $2\pi$ |
| $\cos$ | none | $[-1,1]$ | $2\pi$ |
| $\tan$ | $\pi/2+n\pi$ | $\mathbb R$ | $\pi$ |
| $\cot$ | $n\pi$ | $\mathbb R$ | $\pi$ |
| $\sec$ | $\pi/2+n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |
| $\csc$ | $n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |

Tangent, cotangent, secant and cosecant have vertical asymptotes at their excluded angles. Never connect their graph across one of these discontinuities.

:::{figure} ../../_static/figures/trig-six-functions.png
:alt: Six panels show sine and cosine bounded periodic waves, tangent and cotangent with alternating branches and vertical asymptotes, and secant and cosecant with branches above 1 and below negative 1.
:class: custom-wide-figure
:name: six-trig-graphs

The six functions over two revolutions centered at zero. Dashed vertical guides mark excluded angles on the four ratio or reciprocal graphs; the branches do not cross them.
:::

(trig-sinusoids)=
## Sinusoidal functions

Many physical quantities vary approximately as

$$
q(t)=q_c+A\cos(\omega t+\phi).
$$

For $A>0$, $\omega>0$, $q_c$ is the mean or equilibrium value, $A$ is the amplitude, $\omega$ is angular frequency, and $\phi$ is phase at $t=0$. The argument must be dimensionless (in radians). The extrema are $q_c\pm A$. Because the cosine repeats after an angle increment $2\pi$,

$$
\omega T=2\pi,\qquad
T=\frac{2\pi}{\omega},\qquad
f=\frac1T=\frac{\omega}{2\pi}.
$$

If $t$ is measured in seconds, $\omega$ is in $\mathrm{rad\,s^{-1}}$, $T$ in seconds, and $f$ in hertz. Amplitude has the same units as $q$. A negative $A$ can be absorbed by adding $\pi$ to the phase; a negative angular frequency reverses phase progression. A constant function ($A=0$ or $\omega=0$) has no unique fundamental period.

The phase can also be written

$$
\omega t+\phi=\omega(t-t_0),\qquad t_0=-\frac{\phi}{\omega}.
$$

Positive $\phi$ shifts the cosine left for positive $\omega$. Sine and cosine represent the same type of oscillation with a phase difference of $\pi/2$.

::::{admonition} Interactive — Amplitude, frequency, and phase
:class: interactive

Compare a reference cosine with $q(t)=q_c+A\cos(2\pi ft+\phi)$. Change one parameter at a time; the axes remain fixed. The marked value at $t=0$ is $q_c+A\cos\phi$.

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/sinusoid.html" title="Adjust amplitude, frequency, phase and equilibrium of a sinusoidal function" loading="lazy"></iframe>
<p><a href="../../_static/interactives/sinusoid.html">Open the interactive separately</a>.</p>
```

For example, $A=2$, $f=0.5\,\mathrm{Hz}$, $\phi=0$, and $q_c=1$ give a maximum of $3$, minimum of $-1$, and period of $2\,\mathrm s$.
::::

:::{admonition} Example — Oscillation parameters
:class: example

For $x(t)=(0.060\,\mathrm m)\cos[(4\pi\,\mathrm{rad\,s^{-1}})t+\pi/3]$, the amplitude is $0.060\,\mathrm m$, the period is $0.50\,\mathrm s$, and the frequency is $2\,\mathrm{Hz}$. At $t=0$, $x(0)=0.030\,\mathrm m$. Relative to the zero-phase cosine, the shift is $t_0=-(\pi/3)/(4\pi\,\mathrm{s^{-1}})=-1/12\,\mathrm s$.
:::

(trig-inverse)=
## Inverse trigonometric functions

Periodic functions are not one-to-one on their full domains, so a principal interval must be chosen before defining an inverse. The usual branches are:

| Inverse | Domain | Principal range |
|---|---|---|
| $\arcsin u$ | $[-1,1]$ | $[-\pi/2,\pi/2]$ |
| $\arccos u$ | $[-1,1]$ | $[0,\pi]$ |
| $\arctan u$ | $\mathbb R$ | $(-\pi/2,\pi/2)$ |

Thus $\sin(\arcsin u)=u$ for $u\in[-1,1]$, but $\arcsin(\sin\theta)=\theta$ only for $\theta$ in the specified principal interval. Other branches of inverse cotangent, secant and cosecant depend on convention; use the branch stipulated by the text or software. The notation $\sin^{-1}u$ means inverse sine when used in this sense, not $1/\sin u=\csc u$.

:::{admonition} Example — Principal values are not every solution
:class: example

$\arcsin(\sin(5\pi/6))=\arcsin(1/2)=\pi/6$, not $5\pi/6$. Both angles have sine $1/2$, but only $\pi/6$ belongs to the principal range.
:::

For direction from Cartesian coordinates, the one-argument $\arctan(y/x)$ cannot tell opposite rays apart and fails at $x=0$. Use the quadrant-aware $\operatorname{atan2}(y,x)$ (check the argument order and range in your software), or select the correct quadrant manually. The direction of $(0,0)$ is undefined. See [applications of trigonometry](trigonometric-applications.md) for examples.

## Solving trigonometric equations

First isolate a trigonometric function, then find all points having the required projection or ratio. For integer $n$, the following describe all real solutions when the specified inverse exists:

$$
\begin{aligned}
\sin\theta=u:\quad
&\theta=\alpha+2\pi n
\quad\text{or}\quad\theta=\pi-\alpha+2\pi n,\\
&\alpha=\arcsin u,\\[4pt]
\cos\theta=u:\quad
&\theta=\pm\beta+2\pi n,\quad\beta=\arccos u,\\[4pt]
\tan\theta=u:\quad
&\theta=\gamma+\pi n,\quad\gamma=\arctan u.
\end{aligned}
$$

Some families coincide at endpoints. Restrict to the requested interval and remove duplicates. If the equation contains a multiple of $\theta$ or a phase shift, solve for the entire argument first, then undo the transformation.

:::{admonition} Example — Times at equilibrium
:class: example

Find the times $0\le t<2\,\mathrm s$ at which $\cos[(2\pi\,\mathrm{s^{-1}})t+\pi/2]=0$. The argument is $\pi/2+n\pi$, hence $(2\pi\,\mathrm{s^{-1}})t=n\pi$ and $t=n(0.50\,\mathrm s)$. The requested times are $0$, $0.50$, $1.00$, and $1.50\,\mathrm s$.
:::

## Practice problems

:::{admonition} Exercises
:class: exercise

1. Convert $225^\circ$ to radians and $-2\pi/3$ to degrees.
2. Find the arc length and sector area for $r=2\,\mathrm m$, $\theta=\pi/3$.
3. Evaluate $\sin(7\pi/6)$, $\cos(7\pi/6)$, and $\tan(7\pi/6)$ exactly.
4. Find $\sec(3\pi/4)$ and $\csc(3\pi/4)$.
5. At which angles in $[0,2\pi)$ is $\cot\theta$ undefined?
6. Find the domain of $\tan(2x)$.
7. Evaluate $\arccos(-1/2)$ and $\arcsin(-\sqrt2/2)$.
8. Evaluate $\arctan(\tan(3\pi/4))$.
9. Solve $\sin\theta=-1/2$ for $0\le\theta<2\pi$.
10. Solve $\cos(2\theta)=0$ for $0\le\theta<2\pi$.
11. For $y(t)=2\cos(3\pi t-\pi/4)+1$ with time in seconds, give amplitude, equilibrium, period, frequency, time shift, and range.
12. Find a cosine model with positive amplitude $4\,\mathrm{cm}$, period $0.20\,\mathrm s$, equilibrium $0$, and a maximum at $t=0.05\,\mathrm s$.
13. For $x(t)=(0.10\,\mathrm m)\cos[(5\pi\,\mathrm{s^{-1}})t]$, when does it first reach $x=0$ after $t=0$?
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $5\pi/4$; $-120^\circ$.
2. $2\pi/3\,\mathrm m$; $2\pi/3\,\mathrm{m^2}$.
3. $-1/2$, $-\sqrt3/2$, $1/\sqrt3$.
4. $-\sqrt2$; $\sqrt2$.
5. $0,\pi$.
6. All real $x$ except $x=\pi/4+n\pi/2$, $n\in\mathbb Z$.
7. $2\pi/3$; $-\pi/4$.
8. $-\pi/4$ (the principal arctangent value).
9. $7\pi/6,11\pi/6$.
10. $\theta=\pi/4,3\pi/4,5\pi/4,7\pi/4$.
11. Amplitude $2$, equilibrium $1$, period $2/3\,\mathrm s$, frequency $1.5\,\mathrm{Hz}$, shift $1/12\,\mathrm s$ to the right, range $[-1,3]$.
12. $x(t)=(4\,\mathrm{cm})\cos[(10\pi\,\mathrm{s^{-1}})(t-0.05\,\mathrm s)]$.
13. The first positive zero occurs when the argument is $\pi/2$, so $t=0.10\,\mathrm s$.
```
