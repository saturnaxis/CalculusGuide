(foundations-trig-applications)=
# Applications of trigonometry

A large fraction of the trigonometry used in physics can be reduced to geometry, sums of angles, and combinations of sinusoids. This section applies the [trigonometric functions](trigonometric-functions.md) and [identity reference](trigonometric-identities.md) to several recurring calculations. These are algebraic and geometric previews; the dynamical models that produce them are developed in physics and the later calculus chapters.

(trig-components)=
## Components and directions

Before choosing a sine or a cosine, sketch the reference axis from which the angle is measured. The component along that axis is the adjacent projection. A bearing measured from north therefore puts cosine on the north component.

Take the positive $x$-axis as the reference direction and measure angles counterclockwise. A directed quantity of magnitude $R\ge0$ and angle $\theta$ has components described by the following relationships.

The forward and inverse relationships are

$$
\begin{aligned}
R_x&=R\cos\theta,& R&=\sqrt{R_x^2+R_y^2},\\
R_y&=R\sin\theta,& \theta_0&=\tan^{-1}\left(R_y/R_x\right)\quad\text{(before correction)}.
\end{aligned}
$$

The inverse direction is defined only for $R>0$. Apply the [quadrant corrections](trig-quadrants), including the axis cases.

The signs of the two components determine the quadrant. A compass bearing, measured clockwise from north, is a different angle convention: with $x$ east and $y$ north, a bearing $\beta$ gives $R_x=R\sin\beta$, $R_y=R\cos\beta$. Identify the reference axis before applying a formula.

:::{admonition} Example — Resolving a force
:class: example

A force of magnitude $20\,\mathrm N$ points at $120^\circ$ from positive $x$.

$$
\begin{aligned}
F_x&=(20\,\mathrm N)\cos120^\circ=-10\,\mathrm N,\\
F_y&=(20\,\mathrm N)\sin120^\circ=10\sqrt3\,\mathrm N.
\end{aligned}
$$

The negative horizontal component is consistent with quadrant II. Conversely, a vector with these components has magnitude $\sqrt{100+300}\,\mathrm N=20\,\mathrm N$. Using only $\tan^{-1}(F_y/F_x)$ would give $-60^\circ$, the opposite direction. Quadrant-aware reconstruction gives $120^\circ$.
:::

Full vector addition and products will be developed in the Foundations section on vectors and later in spatial geometry.

## Non-right triangles

Drop a perpendicular from a vertex to the line containing the opposite side. This construction recovers right triangles even when the foot of the perpendicular falls outside the original triangle.

:::{figure} ../../_static/figures/outside-altitude.png
:alt: Altitude h from the upper vertex lands beyond the right end of base c.
:width: 450px

The height $h=b\sin A$ gives area $ch/2$. Extending the baseline leaves the length $c$ unchanged.
:::

For a triangle with sides $a,b,c$ opposite angles $A,B,C$, respectively, $A+B+C=\pi$.

:::{admonition} Reference — Laws of cosines and sines
:class: formula

$$
\begin{aligned}
a^2&=b^2+c^2-2bc\cos A,\\
b^2&=a^2+c^2-2ac\cos B,\\
c^2&=a^2+b^2-2ab\cos C.
\end{aligned}
$$

$$
\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}.
$$

The triangle area is

$$
\tfrac12bc\sin A=\tfrac12ca\sin B=\tfrac12ab\sin C.
$$
:::

The cosine law follows by placing adjacent sides along directions separated by $C$: subtract the endpoints $(a,0)$ and $(b\cos C,b\sin C)$ and compute the squared distance. The sine law follows by equating the three area formulas and dividing by $abc/2$. The cosine law handles two sides and their included angle, or three known sides. The sine law handles a known opposite side-angle pair, but two sides and a nonincluded angle can give zero, one, or two triangles: $\sin B$ alone may not distinguish $B$ from $\pi-B$.

:::{admonition} Example — Baseline and range measurement
:class: example

Two straight paths from a survey station to two landmarks have lengths $40\,\mathrm m$ and $65\,\mathrm m$, separated by an included angle of $60^\circ$. Their separation is

$$
c=\sqrt{a^2+b^2-2ab\cos C}
=\sqrt{3225}\,\mathrm m
\approx57\,\mathrm m.
$$

If the two paths were perpendicular, the cross term would vanish and the formula would reduce to the Pythagorean theorem.
:::

(trig-rotation)=
## Rotating a direction or the coordinate axes

Turn a sheet of graph paper under a stationary pencil. The pencil seems to turn clockwise relative to the grid as the paper turns counterclockwise. This reversal distinguishes a change of coordinates from a rotation of the point.

Suppose a point $(x,y)$ rotates counterclockwise through $\alpha$ about the origin, while the original coordinate axes remain fixed. Writing $x=r\cos\theta$, $y=r\sin\theta$ and applying the angle-addition formulas gives an **active rotation** of a point or directed quantity. A **passive rotation** of axes through $\alpha$ leaves the point fixed and changes its coordinates. Compare the active coordinates $(X,Y)$ on the left with the passive coordinates $(x',y')$ on the right:

$$
\begin{aligned}
X&=x\cos\alpha-y\sin\alpha,& x'&=x\cos\alpha+y\sin\alpha,\\
Y&=x\sin\alpha+y\cos\alpha,& y'&=-x\sin\alpha+y\cos\alpha.
\end{aligned}
$$

The second transformation is the first with $\alpha$ replaced by $-\alpha$. The squared length is preserved by either, because the cross terms cancel and $\sin^2\alpha+\cos^2\alpha=1$.

:::{figure} ../../_static/figures/trig-rotations.png
:alt: Left diagram rotates a vector counterclockwise from a horizontal direction to a tilted one on fixed x y axes. Right diagram leaves the vector fixed while the coordinate axes rotate counterclockwise.
:class: custom-wide-figure
:name: active-passive-rotation

An active rotation changes the vector in fixed axes; a passive rotation changes the axes around a fixed vector. The sign of the relative angular change is different.
:::

:::{admonition} Example — Parallel and perpendicular components on an incline
:class: example

Let positive $x'$ lie uphill along a plane inclined by $\alpha$ above horizontal, and positive $y'$ point normally away from the plane. Gravity has original components $(0,-mg)$. Under the passive rotation above,

$$
F_{x'}=-mg\sin\alpha,\qquad F_{y'}=-mg\cos\alpha.
$$

This is the origin of the familiar $mg\sin\alpha$ and $mg\cos\alpha$ magnitudes. The signs describe the chosen coordinate system.
:::

## Projectile range and double angles

A steeper launch buys time in the air at the cost of horizontal speed. The range depends on their product. To see how the two effects balance, use the vertical motion to determine the flight time first.

For launch speed $v_0$, elevation angle $0<\theta<\pi/2$, constant downward gravitational acceleration of magnitude $g$, no air resistance, and equal launch and landing heights, the constant-acceleration model is

$$
\begin{aligned}
x(t)&=v_0\cos\theta\,t,&
y(t)&=v_0\sin\theta\,t-\frac12gt^2.
\end{aligned}
$$

Putting $y=0$ gives the launch time $t=0$ and return time $T=2v_0\sin\theta/g$. The range is consequently

$$
R=v_0\cos\theta\,T
=\frac{2v_0^2\sin\theta\cos\theta}{g}
=\frac{v_0^2}{g}\sin2\theta.
$$

Since $\sin2\theta\le1$, the maximum range in this ideal model occurs at $\theta=\pi/4$. Supplementary values of $2\theta$ explain why complementary launch angles $\theta$ and $\pi/2-\theta$ give the same range, but generally different flight times and peak heights.

:::{admonition} Example — Equal ranges
:class: example

A projectile is launched at $v_0=18\,\mathrm{m\,s^{-1}}$. The angles $30^\circ$ and $60^\circ$ yield the same value $\sin2\theta=\sqrt3/2$ and hence

$$
R=\frac{v_0^2\sqrt3}{2g}.
$$

Using $g=9.81\,\mathrm{m\,s^{-2}}$, the range is about $29\,\mathrm m$. The corresponding flight times are about $1.83\,\mathrm s$ and $3.18\,\mathrm s$. Different launch and landing heights or drag invalidate this simple complementary-angle result.
:::

(trig-phase)=
## Phase and combining sinusoids

Two oscillations at the same frequency keep a fixed phase difference. Represent each by an arrow of length equal to its amplitude. As the arrows turn together, the projection of their sum gives the combined signal.

:::{figure} ../../_static/figures/phase-sum.png
:alt: Two blue arrows separated by 120 degrees and their translated copies form a parallelogram with horizontal diagonal.
:width: 390px

For a $120^\circ$ separation the vertical parts cancel. The horizontal parts add to $2A\cos60^\circ=A$. The dashed line joins the tips of the original arrows.
:::

For real constants $C,D$, consider

$$
q(\theta)=C\cos\theta+D\sin\theta.
$$

The amplitude and phase follow from the coefficient pair:

$$
\begin{aligned}
R&=\sqrt{C^2+D^2},& C&=R\cos\delta,\\
\delta_0&=\tan^{-1}\left(D/C\right)\quad\text{(before correction)},& D&=R\sin\delta.
\end{aligned}
$$

The phase formula requires $R>0$. Apply the [quadrant corrections](trig-quadrants) to the coefficient pair $(C,D)$. The cosine difference identity then gives

$$
q(\theta)=R\cos(\theta-\delta).
$$

The two terms combine into a single sinusoid because they have the same frequency. When $C=D=0$, the result is identically zero and phase is arbitrary. If using $R\cos(\theta+\phi)$ instead, the phase is $\phi=-\delta$ modulo $2\pi$.

:::{admonition} Example — Combining same-frequency motions
:class: example

Let

$$
q(t)=(3\,\mathrm{cm})\cos\omega t+(4\,\mathrm{cm})\sin\omega t.
$$

Its amplitude is $5\,\mathrm{cm}$ and its phase in the cosine-minus convention satisfies $\cos\delta=3/5$, $\sin\delta=4/5$:

$$
q(t)=(5\,\mathrm{cm})\cos(\omega t-\delta),
\qquad \delta\approx0.927\,\mathrm{rad}.
$$

The amplitude is not $7\,\mathrm{cm}$, since the original components reach their peaks at different phases. Complex-number representations give another convenient way to perform this calculation later.
:::

Two equal-amplitude waves at the same angular frequency and different phases give

$$
\begin{aligned}
q&=A\cos\theta+A\cos(\theta+\Delta\phi)\\
&=2A\cos(\Delta\phi/2)\cos(\theta+\Delta\phi/2).
\end{aligned}
$$

For $A>0$, the resultant amplitude is $2A|\cos(\Delta\phi/2)|$. When $\Delta\phi=2n\pi$, the waves add constructively; when $\Delta\phi=(2n+1)\pi$, they cancel entirely in this ideal equal-amplitude case. A negative prefactor is equivalent to a positive amplitude with an additional phase of $\pi$.

(trig-beats)=
## Beats and sum-to-product

When the frequencies differ slightly, the relative phase drifts. Starting together, the two tones reinforce each other, then cancel as one gains half a cycle, then reinforce again when it gains a full cycle.

For two equal-amplitude components of frequencies $f_1,f_2>0$ and zero initial phase,

$$
q(t)=A\cos(2\pi f_1t)+A\cos(2\pi f_2t).
$$

Using the sum-to-product identity gives

$$
q(t)=2A\cos(\pi\Delta f\,t)
           \cos(2\pi\bar f\,t),
$$

For close but unequal frequencies and $A>0$, the rapid carrier has a slowly varying magnitude envelope $M(t)=2A|\cos(\pi\Delta f\,t)|$. The frequency and time relationships are

$$
\begin{aligned}
\bar f&=\frac{f_1+f_2}{2},& \Delta f&=f_2-f_1,\\
f_{\mathrm{beat}}&=|\Delta f|,& T_{\mathrm{beat}}&=\frac{1}{|\Delta f|}.
\end{aligned}
$$

Successive envelope maxima are separated by $T_{\mathrm{beat}}$, so the beat frequency is $|\Delta f|$, not $|\Delta f|/2$. The signed cosine multiplier repeats only after twice this interval. If the frequencies become equal there is no beat, just a sinusoid of amplitude $2A$. This envelope interpretation is particularly useful when the carrier is much faster than the modulation.

::::{admonition} Interactive — Beat patterns
:class: interactive

Adjust the two component frequencies. The resultant remains between the upper and lower magnitude envelopes. When the frequencies coincide, the envelopes are constant and the beating vanishes.

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/beats.html" title="Compare two oscillations, their sum, and beat-frequency envelope" loading="lazy"></iframe>
<p><a href="../../_static/interactives/beats.html">Open the interactive separately</a>.</p>
```

For $f_1=4\,\mathrm{Hz}$ and $f_2=5\,\mathrm{Hz}$ the mean carrier frequency is $4.5\,\mathrm{Hz}$ and the envelope peaks repeat each second.
::::

## Mean-square sinusoidal quantities

A resistor heats whether the current flows one way or the other. Since the instantaneous power is $I^2R$, averaging the current before squaring would miss this heating. Square first and average over the cycle.

The power-reduction identity

$$
\cos^2\theta=\frac12(1+\cos2\theta)
$$

is often more useful than the original squared function. Over a whole number of complete periods, the positive and negative portions of $\cos2\theta$ cancel in the average. Hence the mean square of $q(t)=A\cos\omega t$ with nonzero $\omega$ over whole periods is $A^2/2$.

The same result follows from symmetry without performing an integral: shifting the phase by $\pi/2$ does not change a full-period average, but interchanges $\sin^2\theta$ and $\cos^2\theta$. Their sum is always $1$, so their equal averages must each be $1/2$. This argument uses the invariance of the full-period average under shifts; definite integration will formalize that average.

The root-mean-square value (RMS) is

$$
q_{\mathrm{rms}}=\sqrt{\langle q^2\rangle}
=\frac{|A|}{\sqrt2}.
$$

For a sinusoid with constant offset $q_c$, the full-period mean square is $q_c^2+A^2/2$. These results do not necessarily apply to an arbitrary finite time window.

:::{admonition} Example — Average electrical power
:class: example

For a purely resistive load of resistance $R$, instantaneous power is $P(t)=V(t)^2/R$. If $V(t)=V_0\cos\omega t$ has peak voltage $V_0=10\,\mathrm V$ and $R=5\,\Omega$, then the whole-period average is

$$
\langle P\rangle=\frac{V_0^2}{2R}
=10\,\mathrm W.
$$

The voltage's signed average is zero, but its RMS value is $10/\sqrt2\,\mathrm V$, and its mean-square value is nonzero.
:::

(trig-small-angle)=
## Small-angle approximations

On a unit circle, the arc length is the angle in radians. Near the horizontal axis, a short arc is nearly vertical, so its length is close to the magnitude of its vertical projection. The agreement deteriorates as the arc bends farther away from the vertical.

For an angle $\theta$ measured in **radians**, near zero,

$$
\sin\theta\approx\theta,\qquad \tan\theta\approx\theta,
\qquad \cos\theta\approx1.
$$

When the deviation of cosine from one matters, use the next nonzero term

$$
\cos\theta\approx1-\frac{\theta^2}{2}.
$$

These are approximations, not identities. The geometric argument for small positive $\theta$ in a unit circle compares a triangle, a sector, and an exterior triangle, giving $\sin\theta<\theta<\tan\theta$. In particular $\theta\cos\theta<\sin\theta<\theta$, with all three close for very small angles. Limits and Taylor series will later establish the accuracy and additional terms.

| Angle (rad) | $\sin\theta$ | $\theta$ | $\cos\theta$ | $1-\theta^2/2$ |
|---|---|---|---|---|
| $0.01$ | $0.00999983$ | $0.01000000$ | $0.99995000$ | $0.99995000$ |
| $0.10$ | $0.09983342$ | $0.10000000$ | $0.99500417$ | $0.99500000$ |
| $0.50$ | $0.47942554$ | $0.50000000$ | $0.87758256$ | $0.87500000$ |

Use the precision needed by the physical problem, rather than a universal cutoff angle. Near a zero of a quantity, consider absolute error instead of relative error.

:::{admonition} Example — Small displacement in optics
:class: example

A ray tilted through $5^\circ=\pi/36\,\mathrm{rad}$ travels to a screen at horizontal distance $L=2.0\,\mathrm m$. Its vertical displacement is $y=L\tan\theta$. Using the small-angle model, $y\approx L\theta\approx0.1745\,\mathrm m$. The exact formula gives $0.1750\,\mathrm m$, a difference of approximately $0.44\,\mathrm{mm}$ (relative error about $0.25\%$).

Using $5$ instead of $\pi/36$ in $L\theta$ would be a unit-conversion error, not a small-angle approximation.
:::

## Practice problems

::::{admonition} Practice problem 1 — Force components
:class: exercise practice

A $16\,\mathrm N$ force points $210^\circ$ counterclockwise from positive $x$. Find its components.

```{dropdown} Solution
:class-container: etamu-dropdown

The force points into quadrant III with reference angle $30^\circ$, so both components are negative. Multiply the magnitude by $(-\sqrt3/2,-1/2)$ to get $(F_x,F_y)=(-8\sqrt3,-8)\,\mathrm N$.
```
::::

::::{admonition} Practice problem 2 — Recovering a direction
:class: exercise practice

A displacement has components $(-3,4)\,\mathrm m$. Find magnitude and direction measured counterclockwise from positive $x$, to the nearest degree.

```{dropdown} Solution
:class-container: etamu-dropdown

The magnitude is $\sqrt{(-3)^2+4^2}\,\mathrm m=5\,\mathrm m$. The vector points left and up. Subtract the reference angle from a half turn to get $180^\circ-\tan^{-1}(4/3)\approx127^\circ$.
```
::::

::::{admonition} Practice problem 3 — A bearing from north
:class: exercise practice

A ship travels $10\,\mathrm{km}$ at bearing $30^\circ$ east of north. Find the east and north components.

```{dropdown} Solution
:class-container: etamu-dropdown

The angle starts at the north axis, so north is the adjacent leg. East is $(10\,\mathrm{km})\sin30^\circ=5\,\mathrm{km}$ and north is $(10\,\mathrm{km})\cos30^\circ=5\sqrt3\,\mathrm{km}$.
```
::::

::::{admonition} Practice problem 4 — An obtuse triangle
:class: exercise practice

Two sides of a triangle are $8$ and $12$ with included angle $120^\circ$. Find the opposite side.

```{dropdown} Solution
:class-container: etamu-dropdown

Two sides and their included angle call for the cosine law. Since $\cos120^\circ=-1/2$, the opposite side satisfies $a^2=8^2+12^2+96=304$. Take the positive length $a=4\sqrt{19}$.
```
::::

::::{admonition} Practice problem 5 — Height and area
:class: exercise practice

A triangle has sides $b=6$, $c=10$ and included angle $A=30^\circ$. Find its area.

```{dropdown} Solution
:class-container: etamu-dropdown

Choose $c=10$ as the base. The perpendicular height is $b\sin A=6/2=3$. Half the base times the height gives $15$ square units.
```
::::

::::{admonition} Practice problem 6 — Turning the point
:class: exercise practice

Rotate $(2,-1)$ actively through $\pi/2$. Find the new coordinates in the original axes.

```{dropdown} Solution
:class-container: etamu-dropdown

A counterclockwise quarter turn sends the positive horizontal direction up and the positive vertical direction left. Thus $(x,y)$ becomes $(-y,x)$, taking $(2,-1)$ to $(1,2)$.
```
::::

::::{admonition} Practice problem 7 — Turning the axes
:class: exercise practice

Instead rotate the axes through $\pi/2$, holding $(2,-1)$ fixed. Find the new coordinates.

```{dropdown} Solution
:class-container: etamu-dropdown

The new horizontal axis points up, and the new vertical axis points left. Project the fixed point onto these axes to obtain $(y,-x)=(-1,-2)$. This reverses the sign of the angle used for the active rotation.
```
::::

::::{admonition} Practice problem 8 — Weight on a slope
:class: exercise practice

For an incline of $30^\circ$, express the gravitational components along uphill and outward normal in terms of $mg$.

```{dropdown} Solution
:class-container: etamu-dropdown

Weight points downhill and into the surface relative to the chosen axes. Its downhill magnitude is $mg\sin30^\circ$ and its inward magnitude is $mg\cos30^\circ$. Both chosen components are negative, giving $F_{x'}=-mg/2$ and $F_{y'}=-\sqrt3mg/2$.
```
::::

::::{admonition} Practice problem 9 — Equal ranges
:class: exercise practice

An ideal projectile with speed $v_0$ launches at $20^\circ$. What other angle in $(0,90^\circ)$ gives the same range?

```{dropdown} Solution
:class-container: etamu-dropdown

Assuming negligible drag and equal launch and landing heights, the range is proportional to $\sin(2\theta)$. The supplementary angle to $40^\circ$ is $140^\circ$ and has the same sine. Divide by two to obtain $70^\circ$.
```
::::

::::{admonition} Practice problem 10 — Quadrant of a phase
:class: exercise practice

Combine $-5\cos\theta+5\sin\theta$ into a cosine with positive amplitude in the form $R\cos(\theta-\delta)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Expanding the shifted cosine gives $R\cos\delta=-5$ and $R\sin\delta=5$. The length of this coefficient pair is $5\sqrt2$ and its direction is in quadrant II. The result is $5\sqrt2\cos(\theta-3\pi/4)$.
```
::::

::::{admonition} Practice problem 11 — Partial cancellation
:class: exercise practice

Two equal-amplitude sinusoids have phase difference $2\pi/3$. What is the resultant amplitude in terms of the individual amplitude $A>0$?

```{dropdown} Solution
:class-container: etamu-dropdown

Two equal contributions combine with amplitude $2A|\cos(\Delta\phi/2)|$. The half-difference is $\pi/3$, so the resultant amplitude is $2A(1/2)=A$.
```
::::

::::{admonition} Practice problem 12 — Beats between nearby tones
:class: exercise practice

Two equal-amplitude tones have frequencies $398\,\mathrm{Hz}$ and $402\,\mathrm{Hz}$. Find the carrier and beat frequencies, and the beat period.

```{dropdown} Solution
:class-container: etamu-dropdown

Average the frequencies to obtain the carrier, $400\,\mathrm{Hz}$. The beat frequency is the absolute difference, $4\,\mathrm{Hz}$, since both signs of the envelope produce loud peaks. Their spacing is $1/(4\,\mathrm{Hz})=0.25\,\mathrm s$.
```
::::

::::{admonition} Practice problem 13 — Effective current
:class: exercise practice

A sinusoidal current has peak magnitude $6\,\mathrm A$. What is its RMS value?

```{dropdown} Solution
:class-container: etamu-dropdown

Over a cycle the mean of the squared sine is $1/2$. The mean square current is therefore $36\,\mathrm{A^2}/2=18\,\mathrm{A^2}$. Taking its positive square root gives $3\sqrt2\,\mathrm A$.
```
::::

::::{admonition} Practice problem 14 — An oscillation with an offset
:class: exercise practice

Find the whole-period mean square of $q(t)=3+4\cos\omega t$, with nonzero $\omega$.

```{dropdown} Solution
:class-container: etamu-dropdown

Expand the square to get $9+24\cos\omega t+16\cos^2\omega t$. Over a period the middle term averages to zero and the last averages to eight. The mean square is $17$ in squared units of $q$.
```
::::

::::{admonition} Practice problem 15 — Checking an approximation
:class: exercise practice

For $\theta=0.20\,\mathrm{rad}$, find the absolute error of approximating $\sin\theta$ by $\theta$.

```{dropdown} Solution
:class-container: etamu-dropdown

Evaluate the sine in radians before rounding. Since $\sin(0.20)\approx0.19866933$, the absolute difference $|0.20-\sin(0.20)|$ is about $0.001331$. Here the linear approximation is slightly high.
```
::::

::::{admonition} Practice problem 16 — A spot on a screen
:class: exercise practice

A ray reaching a screen at distance $3\,\mathrm m$ has a small angle of $2^\circ$. Find the approximate displacement from the optical axis.

```{dropdown} Solution
:class-container: etamu-dropdown

The right triangle gives $y=L\tan\theta$. Convert the angle to $\pi/90$ radians before using $\tan\theta\approx\theta$. The displacement is approximately $(3\,\mathrm m)(\pi/90)\approx0.105\,\mathrm m$.
```
::::
