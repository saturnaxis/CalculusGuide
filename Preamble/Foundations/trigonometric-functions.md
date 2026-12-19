(foundations-trig)=
# Trigonometric functions

Trigonometric functions describe directions, projections, rotations, and periodic phenomena. Although their names originate in triangle geometry, their most useful definitions for calculus are based on the unit circle. The companion [trigonometric identities](trigonometric-identities.md) page collects formulas for direct lookup, and [applications of trigonometry](trigonometric-applications.md) develops their use in physics.

## Angles and radians

An angle in standard position has its vertex at the origin and its initial ray along the positive horizontal axis. Counterclockwise rotation is positive. One revolution is $360^\circ=2\pi\,\mathrm{rad}$. An angle expressed in radians is the ratio of signed arc length to radius,

$$
\theta=\frac{s}{r},\qquad s=r\theta.
$$

:::{figure} ../../_static/figures/one-radian.png
:alt: A sector with arc length equal to its radius and a dashed straight chord.
:width: 390px

One radian sweeps out one radius of arc. The chord joins the same endpoints by a shorter path.
:::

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

:::{figure} ../../_static/figures/unit-projections.png
:alt: A unit radius forms a right triangle with horizontal leg cosine and vertical leg sine.
:width: 390px

The radius has length one. Read the horizontal leg first to locate the point, then the vertical leg to recover its height.
:::

For a circle of any radius, divide each signed coordinate by $r$ to recover the unit circle. The ratio of the two coordinates gives the slope of the ray. Each row below pairs a ratio with its reciprocal.

:::{admonition} Reference — Six trigonometric functions
:class: formula

\begin{align}
\sin\theta &= \frac{y}{r}, & \csc\theta &= \frac{r}{y}, \notag\\
\cos\theta &= \frac{x}{r}, & \sec\theta &= \frac{r}{x}, \notag\\
\tan\theta &= \frac{y}{x}, & \cot\theta &= \frac{x}{y}. \notag
\end{align}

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

Use a **reference angle**, the nonnegative angle no greater than $\pi/2$ between the terminal ray and the horizontal axis (including the axis cases $0,\pi/2$), and the appropriate quadrant signs to extend these values. Angles that differ by $2\pi n$ with integer $n$ have the same terminal ray.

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

Watch what happens as the radius approaches the vertical axis. The height stays finite while the horizontal coordinate tends toward zero. Their quotient grows in magnitude. This is why the tangent graph has a vertical asymptote where the cosine curve crosses zero.

A function is periodic if $f(\theta+T)=f(\theta)$ for every angle in its domain, with $T>0$. Its fundamental period is its smallest positive period. Sine, cosine, secant and cosecant repeat every $2\pi$; tangent and cotangent repeat every $\pi$ because reversing both coordinate signs leaves their ratios unchanged.

For integer $n$, the real domains, ranges and fundamental periods are grouped below by reciprocal pair:

| Function | Excluded angles | Range | Period |
|---|---|---|---|
| $\sin$ | none | $[-1,1]$ | $2\pi$ |
| $\csc$ | $n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |
| $\cos$ | none | $[-1,1]$ | $2\pi$ |
| $\sec$ | $\pi/2+n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |
| $\tan$ | $\pi/2+n\pi$ | $\mathbb R$ | $\pi$ |
| $\cot$ | $n\pi$ | $\mathbb R$ | $\pi$ |

Tangent, cotangent, secant and cosecant have vertical asymptotes at their excluded angles. Never connect their graph across one of these discontinuities.

:::{figure} ../../_static/figures/trig-six-functions.png
:alt: Six panels show sine and cosine bounded periodic waves, tangent and cotangent with alternating branches and vertical asymptotes, and secant and cosecant with branches above 1 and below negative 1.
:class: custom-wide-figure
:name: six-trig-graphs

The six functions over two revolutions centered at zero. Dashed vertical guides mark excluded angles on the four ratio or reciprocal graphs; the branches do not cross them.
:::

(trig-sinusoids)=
## Sinusoidal functions

Think of the shadow of a point moving uniformly around a wheel. Its horizontal position repeats once per revolution. The axle determines the center of the motion, the radius sets the excursion, and the starting direction fixes the phase. This gives a model for many oscillations,

$$
q(t)=q_c+A\cos(\omega t+\phi).
$$

For $A>0$ and $\omega>0$, the parameters describe the shape and timing of the oscillation. The argument must be dimensionless (in radians).

| Parameter | Meaning | Related quantity |
|---|---|---|
| $q_c$ | Mean or equilibrium | Extrema $q_c\pm A$ |
| $A$ | Amplitude | Peak-to-peak excursion $2A$ |
| $\omega$ | Angular frequency | Period $T=2\pi/\omega$ |
| $\phi$ | Phase at $t=0$ | Time shift $t_0=-\phi/\omega$ |

One cycle advances the phase by $2\pi$, so $\omega T=2\pi$. Frequency counts cycles per unit time:

$$
f=\frac1T=\frac{\omega}{2\pi},\qquad \omega=2\pi f.
$$

If $t$ is measured in seconds, $\omega$ is in $\mathrm{rad\,s^{-1}}$, $T$ in seconds, and $f$ in hertz. Amplitude has the same units as $q$. A negative $A$ can be absorbed by adding $\pi$ to the phase; a negative angular frequency reverses phase progression. A constant function ($A=0$ or $\omega=0$) has no unique fundamental period.

The phase can also be written

$$
\omega t+\phi=\omega(t-t_0).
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

For the oscillation

$$
x(t)=(0.060\,\mathrm m)\cos[(4\pi\,\mathrm{rad\,s^{-1}})t+\pi/3],
$$

the amplitude is $0.060\,\mathrm m$, the period is $0.50\,\mathrm s$, and the frequency is $2\,\mathrm{Hz}$. At $t=0$, $x(0)=0.030\,\mathrm m$. Relative to the zero-phase cosine, the shift is

$$
t_0=-(\pi/3)/(4\pi\,\mathrm{s^{-1}})=-1/12\,\mathrm s.
$$
:::

(trig-inverse)=
## Inverse trigonometric functions

Periodic functions are not one-to-one on their full domains, so a principal interval must be chosen before defining an inverse. The usual branches are:

| Inverse | Domain | Principal range |
|---|---|---|
| $\sin^{-1} u$ | $[-1,1]$ | $[-\pi/2,\pi/2]$ |
| $\cos^{-1} u$ | $[-1,1]$ | $[0,\pi]$ |
| $\tan^{-1} u$ | $\mathbb R$ | $(-\pi/2,\pi/2)$ |

Thus $\sin(\sin^{-1} u)=u$ for $u\in[-1,1]$, but $\sin^{-1}(\sin\theta)=\theta$ only for $\theta$ in the specified principal interval. Other branches of inverse cotangent, secant and cosecant depend on convention; use the branch stipulated by the text or software. The notation $\sin^{-1}u$ means inverse sine when used in this sense, not $1/\sin u=\csc u$.

:::{admonition} Example — Principal values are not every solution
:class: example

The principal-value calculation gives

$$
\sin^{-1}(\sin(5\pi/6))=\sin^{-1}(1/2)=\pi/6.
$$

It gives $\pi/6$, not $5\pi/6$. Both angles have sine $1/2$, but only $\pi/6$ belongs to the principal range.
:::

(trig-quadrants)=
:::{admonition} Note — Quadrant considerations
:class: important

For $x\ne0$, the principal value $\tan^{-1}(y/x)$ lies between $-\pi/2$ and $\pi/2$. Opposite rays have the same slope, so the signs of both components are needed to reconstruct a direction. For an angle measured counterclockwise from positive $x$ in $[0,2\pi)$, use:

| Quadrant | Signs of $(x,y)$ | Direction |
|---|---|---|
| I | $+,+$ | $\tan^{-1}(y/x)$ |
| II | $-,+$ | $\tan^{-1}(y/x)+\pi$ |
| III | $-,-$ | $\tan^{-1}(y/x)+\pi$ |
| IV | $+,-$ | $\tan^{-1}(y/x)+2\pi$ |

On the positive and negative $x$-axes the directions are $0$ and $\pi$; on the positive and negative $y$-axes they are $\pi/2$ and $3\pi/2$. At the origin the direction is undefined. For the alternative principal range $(-\pi,\pi]$, subtract $2\pi$ from any direction greater than $\pi$.

For example, $(-1,1)$ has slope $-1$. The inverse tangent gives $-\pi/4$, but adding $\pi$ gives the correct quadrant-II direction $3\pi/4$.
:::

:::{figure} ../../_static/figures/quadrant-directions.png
:alt: Four rays in the four quadrants with angles pi/4, 3pi/4, 5pi/4 and 7pi/4.
:width: 440px

Opposite rays have the same slope but directions differing by $\pi$.
:::

## Solving trigonometric equations

First isolate a trigonometric function, then find all points having the required projection or ratio. For integer $n$, the following describe all real solutions when the specified inverse exists:

A horizontal line at height $u$ generally cuts the unit circle twice. A vertical line at $x=u$ does the same for cosine. The second angle follows by reflecting the first point across the appropriate axis.

| Equation | Principal angle | All solutions |
|---|---|---|
| $\sin\theta=u$ | $\alpha=\sin^{-1} u$ | $\alpha+2n\pi$, $\pi-\alpha+2n\pi$ |
| $\cos\theta=u$ | $\beta=\cos^{-1} u$ | $\pm\beta+2n\pi$ |
| $\tan\theta=u$ | $\gamma=\tan^{-1} u$ | $\gamma+n\pi$ |

The first two rows require $|u|\le1$. For tangent, opposite points have the same slope, so a single family includes both directions.

Some families coincide at endpoints. Restrict to the requested interval and remove duplicates. If the equation contains a multiple of $\theta$ or a phase shift, solve for the entire argument first, then undo the transformation.

:::{admonition} Example — Times at equilibrium
:class: example

Find the times $0\le t<2\,\mathrm s$ at which $\cos[(2\pi\,\mathrm{s^{-1}})t+\pi/2]=0$. The argument is $\pi/2+n\pi$, hence $(2\pi\,\mathrm{s^{-1}})t=n\pi$ and $t=n(0.50\,\mathrm s)$. The requested times are $0$, $0.50$, $1.00$, and $1.50\,\mathrm s$.
:::

## Practice problems

::::{admonition} Practice problem 1 — Changing angular units
:class: exercise practice

Convert $225^\circ$ to radians and $-2\pi/3$ to degrees.

```{dropdown} Solution
:class-container: etamu-dropdown

A half turn measures both $\pi$ radians and $180^\circ$. Multiply $225$ by $\pi/180$ to get $5\pi/4$ radians. For the reverse conversion, $(-2\pi/3)(180^\circ/\pi)=-120^\circ$. The negative sign preserves the sense of rotation.
```
::::

::::{admonition} Practice problem 2 — A circular sector
:class: exercise practice

Find the arc length and sector area for $r=2\,\mathrm m$, $\theta=\pi/3$.

```{dropdown} Solution
:class-container: etamu-dropdown

The sector occupies $(\pi/3)/(2\pi)=1/6$ of the disk. Take one sixth of $2\pi r$ for the arc, $2\pi/3\,\mathrm m$, and one sixth of $\pi r^2$ for the area, $2\pi/3\,\mathrm{m^2}$. The units distinguish the two results.
```
::::

::::{admonition} Practice problem 3 — Reference angles
:class: exercise practice

Evaluate $\sin(7\pi/6)$, $\cos(7\pi/6)$, and $\tan(7\pi/6)$ exactly.

```{dropdown} Solution
:class-container: etamu-dropdown

The angle is $\pi+\pi/6$, in quadrant III. Both projections reverse sign relative to $\pi/6$, giving sine $-1/2$ and cosine $-\sqrt3/2$. Their ratio gives tangent $1/\sqrt3$.
```
::::

::::{admonition} Practice problem 4 — Reciprocal functions
:class: exercise practice

Find $\sec(3\pi/4)$ and $\csc(3\pi/4)$.

```{dropdown} Solution
:class-container: etamu-dropdown

At $3\pi/4$ the unit circle point is $(-\sqrt2/2,\sqrt2/2)$. Invert the horizontal coordinate for $\sec(3\pi/4)=-\sqrt2$ and the vertical one for $\csc(3\pi/4)=\sqrt2$.
```
::::

::::{admonition} Practice problem 5 — Poles of cotangent
:class: exercise practice

At which angles in $[0,2\pi)$ is $\cot\theta$ undefined?

```{dropdown} Solution
:class-container: etamu-dropdown

Write $\cot\theta=\cos\theta/\sin\theta$. Its denominator vanishes on the horizontal axis, at $0$ and $\pi$ in this interval. The right endpoint $2\pi$ is excluded.
```
::::

::::{admonition} Practice problem 6 — A compressed tangent graph
:class: exercise practice

Find the domain of $\tan(2x)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Tangent fails when its cosine denominator vanishes. Set $2x=\pi/2+n\pi$ and divide the whole equation by two. The domain contains all real numbers except $x=\pi/4+n\pi/2$ for integers $n$.
```
::::

::::{admonition} Practice problem 7 — Selecting principal angles
:class: exercise practice

Evaluate $\cos^{-1}(-1/2)$ and $\sin^{-1}(-\sqrt2/2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

For arccosine, choose the angle in $[0,\pi]$ with horizontal projection $-1/2$, namely $2\pi/3$. For arcsine use $[-\pi/2,\pi/2]$. The required negative vertical projection occurs at $-\pi/4$.
```
::::

::::{admonition} Practice problem 8 — Returning to the principal interval
:class: exercise practice

Evaluate $\tan^{-1}(\tan(3\pi/4))$.

```{dropdown} Solution
:class-container: etamu-dropdown

Tangent repeats every $\pi$. Subtract $\pi$ from $3\pi/4$ to obtain $-\pi/4$, which lies in the range of arctangent and has the same tangent. The result is $-\pi/4$.
```
::::

::::{admonition} Practice problem 9 — Two points at one height
:class: exercise practice

Solve $\sin\theta=-1/2$ for $0\le\theta<2\pi$.

```{dropdown} Solution
:class-container: etamu-dropdown

The reference angle for a sine of magnitude $1/2$ is $\pi/6$. Negative height selects quadrants III and IV. The angles are $\pi+\pi/6=7\pi/6$ and $2\pi-\pi/6=11\pi/6$.
```
::::

::::{admonition} Practice problem 10 — Counting zeros
:class: exercise practice

Solve $\cos(2\theta)=0$ for $0\le\theta<2\pi$.

```{dropdown} Solution
:class-container: etamu-dropdown

As $\theta$ covers one turn, $2\theta$ covers two. Solve $2\theta=\pi/2+n\pi$ and keep $n=0,1,2,3$. This gives $\pi/4$, $3\pi/4$, $5\pi/4$ and $7\pi/4$.
```
::::

::::{admonition} Practice problem 11 — Reading a cosine model
:class: exercise practice

For $y(t)=2\cos(3\pi t-\pi/4)+1$ with time in seconds, give amplitude, equilibrium, period, frequency, time shift, and range.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the phase as $3\pi(t-1/12)$ with $t$ in seconds. The shift is $1/12\,\mathrm s$ to the right. One cycle takes $T=2\pi/(3\pi)\,\mathrm s=2/3\,\mathrm s$, giving $f=1/T=1.5\,\mathrm{Hz}$. The amplitude $2$ puts the extrema two units on either side of equilibrium $1$, giving range $[-1,3]$.
```
::::

::::{admonition} Practice problem 12 — Placing a maximum
:class: exercise practice

Find a cosine model with positive amplitude $4\,\mathrm{cm}$, period $0.20\,\mathrm s$, equilibrium $0$, and a maximum at $t=0.05\,\mathrm s$.

```{dropdown} Solution
:class-container: etamu-dropdown

A positive cosine peaks at zero phase. Measure time from the requested peak and use $\omega=2\pi/T=10\pi\,\mathrm{s^{-1}}$. One model is

$$
x(t)=(4\,\mathrm{cm})\cos[(10\pi\,\mathrm{s^{-1}})(t-0.05\,\mathrm s)].
$$
```
::::

::::{admonition} Practice problem 13 — First equilibrium crossing
:class: exercise practice

For $x(t)=(0.10\,\mathrm m)\cos[(5\pi\,\mathrm{s^{-1}})t]$, when does it first reach $x=0$ after $t=0$?

```{dropdown} Solution
:class-container: etamu-dropdown

The motion starts at its positive maximum. The first zero is a quarter cycle later, when the phase reaches $\pi/2$. Dividing by $5\pi\,\mathrm{s^{-1}}$ gives $t=0.10\,\mathrm s$.
```
::::
