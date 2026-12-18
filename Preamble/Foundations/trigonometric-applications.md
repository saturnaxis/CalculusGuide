(foundations-trig-applications)=
# Applications of trigonometry

A large fraction of the trigonometry used in physics can be reduced to geometry, sums of angles, and combinations of sinusoids. This section applies the [trigonometric functions](trigonometric-functions.md) and [identity reference](trigonometric-identities.md) to several recurring calculations. These are algebraic and geometric previews; the dynamical models that produce them are developed in physics and the later calculus chapters.

(trig-components)=
## Components and directions

Take the positive $x$-axis as the reference direction and measure angles counterclockwise. A directed quantity of magnitude $R\ge0$ and angle $\theta$ has components

$$
R_x=R\cos\theta,\qquad R_y=R\sin\theta.
$$

Conversely,

$$
R=\sqrt{R_x^2+R_y^2},\qquad
\theta=\operatorname{atan2}(R_y,R_x),\quad R>0.
$$

The signs of the two components determine the quadrant. A compass bearing, measured clockwise from north, is a different angle convention: with $x$ east and $y$ north, a bearing $\beta$ gives $R_x=R\sin\beta$, $R_y=R\cos\beta$. Identify the reference axis before applying a formula.

:::{admonition} Example — Resolving a force
:class: example

A force of magnitude $20\,\mathrm N$ points at $120^\circ$ from positive $x$.

$$
F_x=(20\,\mathrm N)\cos120^\circ=-10\,\mathrm N,
$$

$$
F_y=(20\,\mathrm N)\sin120^\circ=10\sqrt3\,\mathrm N.
$$

The negative horizontal component is consistent with quadrant II. Conversely, a vector with these components has magnitude $\sqrt{100+300}\,\mathrm N=20\,\mathrm N$. Using only $\arctan(F_y/F_x)$ would give $-60^\circ$, the opposite direction. Quadrant-aware reconstruction gives $120^\circ$.
:::

Full vector addition and products will be developed in the Foundations section on vectors and later in spatial geometry.

## Non-right triangles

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

The triangle area is $\tfrac12bc\sin A=\tfrac12ca\sin B=\tfrac12ab\sin C$.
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

Suppose a point $(x,y)$ rotates counterclockwise through $\alpha$ about the origin, while the original coordinate axes remain fixed. Writing $x=r\cos\theta$, $y=r\sin\theta$ and applying the angle-addition formulas gives

$$
\begin{aligned}
X&=x\cos\alpha-y\sin\alpha,\\
Y&=x\sin\alpha+y\cos\alpha.
\end{aligned}
$$

This is an **active rotation** of a point or directed quantity. A **passive rotation** of axes through $\alpha$ leaves the point fixed and changes its coordinates:

$$
\begin{aligned}
x'&=x\cos\alpha+y\sin\alpha,\\
y'&=-x\sin\alpha+y\cos\alpha.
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

For launch speed $v_0$, elevation angle $0<\theta<\pi/2$, constant downward gravitational acceleration of magnitude $g$, no air resistance, and equal launch and landing heights, the constant-acceleration model is

$$
x(t)=v_0\cos\theta\,t,
$$

$$
y(t)=v_0\sin\theta\,t-\frac12gt^2.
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

For real constants $C,D$, consider

$$
q(\theta)=C\cos\theta+D\sin\theta.
$$

Define $R=\sqrt{C^2+D^2}$. If $R>0$, choose phase $\delta=\operatorname{atan2}(D,C)$ so $C=R\cos\delta$ and $D=R\sin\delta$. The cosine difference identity then gives

$$
q(\theta)=R\cos(\theta-\delta).
$$

The two terms combine into a single sinusoid because they have the same frequency. When $C=D=0$, the result is identically zero and phase is arbitrary. If using $R\cos(\theta+\phi)$ instead, the phase is $\phi=-\delta$ modulo $2\pi$.

:::{admonition} Example — Combining same-frequency motions
:class: example

Let $q(t)=(3\,\mathrm{cm})\cos\omega t+(4\,\mathrm{cm})\sin\omega t$. Its amplitude is $5\,\mathrm{cm}$ and its phase in the cosine-minus convention satisfies $\cos\delta=3/5$, $\sin\delta=4/5$:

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

For two equal-amplitude components of frequencies $f_1,f_2>0$ and zero initial phase,

$$
q(t)=A\cos(2\pi f_1t)+A\cos(2\pi f_2t).
$$

Using the sum-to-product identity gives

$$
q(t)=2A\cos(\pi\Delta f\,t)
           \cos(2\pi\bar f\,t),
$$

with $\bar f=(f_1+f_2)/2$ and $\Delta f=f_2-f_1$. If the frequencies are close but unequal, the rapid carrier at $\bar f$ has a slowly varying magnitude envelope

$$
M(t)=2A|\cos(\pi\Delta f\,t)|,
$$

where $A>0$. Successive envelope maxima are separated by $1/|\Delta f|$, so the beat frequency is $|\Delta f|$, not $|\Delta f|/2$. The signed cosine multiplier repeats only after twice this interval. If the frequencies become equal there is no beat, just a sinusoid of amplitude $2A$. This envelope interpretation is particularly useful when the carrier is much faster than the modulation.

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

:::{admonition} Exercises
:class: exercise

1. A $16\,\mathrm N$ force points $210^\circ$ counterclockwise from positive $x$. Find its components.
2. A displacement has components $(-3,4)\,\mathrm m$. Find magnitude and direction measured counterclockwise from positive $x$, to the nearest degree.
3. A ship travels $10\,\mathrm{km}$ at bearing $30^\circ$ east of north. Find the east and north components.
4. Two sides of a triangle are $8$ and $12$ with included angle $120^\circ$. Find the opposite side.
5. A triangle has sides $b=6$, $c=10$ and included angle $A=30^\circ$. Find its area.
6. Rotate $(2,-1)$ actively through $\pi/2$. Find the new coordinates in the original axes.
7. Instead rotate the axes through $\pi/2$, holding $(2,-1)$ fixed. Find the new coordinates.
8. For an incline of $30^\circ$, express the gravitational components along uphill and outward normal in terms of $mg$.
9. An ideal projectile with speed $v_0$ launches at $20^\circ$. What other angle in $(0,90^\circ)$ gives the same range?
10. Combine $-5\cos\theta+5\sin\theta$ into a cosine with positive amplitude in the form $R\cos(\theta-\delta)$.
11. Two equal-amplitude sinusoids have phase difference $2\pi/3$. What is the resultant amplitude in terms of the individual amplitude $A>0$?
12. Two equal-amplitude tones have frequencies $398\,\mathrm{Hz}$ and $402\,\mathrm{Hz}$. Find the carrier and beat frequencies, and the beat period.
13. A sinusoidal current has peak magnitude $6\,\mathrm A$. What is its RMS value?
14. Find the whole-period mean square of $q(t)=3+4\cos\omega t$, with nonzero $\omega$.
15. For $\theta=0.20\,\mathrm{rad}$, find the absolute error of approximating $\sin\theta$ by $\theta$.
16. A ray reaching a screen at distance $3\,\mathrm m$ has a small angle of $2^\circ$. Find the approximate displacement from the optical axis.
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $(-8\sqrt3,-8)\,\mathrm N$.
2. $5\,\mathrm m$, $\theta\approx127^\circ$ (quadrant II).
3. East $5\,\mathrm{km}$; north $5\sqrt3\,\mathrm{km}$.
4. $\sqrt{8^2+12^2-2(8)(12)\cos120^\circ}=\sqrt{304}=4\sqrt{19}$.
5. $\tfrac12(6)(10)\sin30^\circ=15$ square units.
6. $(1,2)$.
7. $(-1,-2)$.
8. $F_{x'}=-mg/2$, $F_{y'}=-\sqrt3mg/2$.
9. $70^\circ$.
10. $R=5\sqrt2$, $\delta=3\pi/4$.
11. $2A|\cos(\pi/3)|=A$.
12. $\bar f=400\,\mathrm{Hz}$, $f_b=4\,\mathrm{Hz}$, $T_b=0.25\,\mathrm s$.
13. $6/\sqrt2=3\sqrt2\,\mathrm A$.
14. $3^2+4^2/2=17$ (in squared units of $q$).
15. $|0.20-\sin0.20|\approx0.001331$.
16. $y\approx(3\,\mathrm m)(2\pi/180)\approx0.105\,\mathrm m$.
```
