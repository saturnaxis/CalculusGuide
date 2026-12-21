(limits-trigonometric)=
## Trigonometric Limits and the Squeeze Theorem

Trigonometric functions describe rotations, oscillations and waves. Their limits determine how these models behave near a particular angle and, eventually, how rapidly they change. Direct substitution works at many angles, but ratios involving a vanishing angle require additional reasoning. The {ref}`unit-circle definition <trig-unit-circle>` provides a geometric starting point.

(limits-trig-radians)=
### Trigonometric limits and radians

#### Angular measure

In radian measure, an angle $\theta$ is the signed arc length $s$ divided by the radius $R$:

$$
\theta=\frac{s}{R}.
$$

On a unit circle, the magnitude of the angle equals the arc length. Radians are dimensionless, although the symbol rad is useful for identifying angular quantities. The conversion from degrees is $\theta=(\pi/180)\alpha$, where $\alpha$ is the numerical angle in degrees. This scale factor matters when an angle appears outside a trigonometric function, as in a quotient. Throughout this section, trigonometric arguments are in radians unless explicitly stated otherwise.

#### Continuity from geometry

Consider two points on the unit circle at angles $a$ and $a+h$. Their coordinates are $(\cos a,\sin a)$ and $(\cos(a+h),\sin(a+h))$. The magnitude of either coordinate difference cannot exceed the straight-line distance between the points. That chord cannot exceed the length $|h|$ of the connecting arc for sufficiently small $|h|$ (for example, $|h|<\pi$). Consequently,

$$
\begin{aligned}
|\sin(a+h)-\sin a|&\le |h|,\\
|\cos(a+h)-\cos a|&\le |h|.
\end{aligned}
$$

For any prescribed positive tolerance $\epsilon$, choose the input difference to satisfy

$$
|h|<\min(\epsilon,\pi).
$$

Both coordinate differences are then smaller than $\epsilon$. Thus both functions approach their values at $a$. This argument uses only the geometric fact that a straight segment is no longer than the connecting arc; it does not assume any trigonometric quotient limit or derivative.

#### Direct substitution

Sine and cosine are continuous at every real angle. The quotient law then establishes continuity of tangent wherever its denominator is nonzero:

$$
\begin{aligned}
\lim_{\theta\to a}\sin\theta&=\sin a, &
\lim_{\theta\to a}\cos\theta&=\cos a,\\
\lim_{\theta\to a}\tan\theta&=\tan a, & &\cos a\ne0.
\end{aligned}
$$

The reciprocal functions similarly permit substitution only where their respective denominators are nonzero. A vanishing denominator requires a separate analysis. In particular, substitution alone cannot evaluate $\displaystyle\lim_{\theta\to0}\sin\theta/\theta$, because it produces the indeterminate form $0/0$.

:::{admonition} Example — Combining trigonometric limits
:class: example

Evaluate $\displaystyle\lim_{\theta\to\pi/6}\frac{2\sin\theta}{1+\cos\theta}$.

The denominator approaches $1+\sqrt{3}/2\ne0$, so the quotient law applies:

$$
\begin{aligned}
\lim_{\theta\to\pi/6}\frac{2\sin\theta}{1+\cos\theta}
&=\frac{2\sin(\pi/6)}{1+\cos(\pi/6)}\\
&=\frac{2}{2+\sqrt{3}}=4-2\sqrt{3}.
\end{aligned}
$$

:::

(limits-squeeze)=
### The Squeeze Theorem

#### Bounding a function

Sometimes a function is difficult to evaluate directly, but simpler functions provide upper and lower bounds. Suppose $g(x)\le f(x)\le k(x)$ for all $x$ in a common interval around $a$, excluding the center point itself, and both bounding functions approach the same finite value $L$:

$$
\begin{aligned}
\lim_{x\to a}g(x)&=L, &\lim_{x\to a}k(x)&=L.
\end{aligned}
$$

Then the Squeeze Theorem gives

$$
\lim_{x\to a}f(x)=L.
$$

The inequalities need only hold sufficiently close to $a$, excluding $a$ itself. For any tolerance $\epsilon>0$, both bounds eventually lie within the same interval, giving

$$
L-\epsilon<g(x)\le f(x)\le k(x)<L+\epsilon.
$$

The middle function must then lie in that interval. This reasoning also applies to one-sided limits when the inequalities and both bounding limits use the same side. If the outer limits differ, the theorem does not determine the middle limit.

#### Oscillations with shrinking amplitude

A bounded oscillatory factor need not have a limit of its own. If $|b(x)|\le M$ near $a$ for a finite constant $M\ge0$, and $\displaystyle\lim_{x\to a}u(x)=0$, then

$$
-M|u(x)|\le u(x)b(x)\le M|u(x)|.
$$

Both bounds approach zero, so the product approaches zero. The absolute value avoids reversing inequalities when the amplitude factor changes sign. In physics, a signal with a shrinking envelope (the bounds on the oscillation amplitude) can approach zero even if its phase continues to oscillate.

:::{admonition} Example — A bounded oscillation
:class: example

Evaluate $\displaystyle\lim_{x\to0}x\sin(1/x)$.

For every nonzero $x$, the sine factor lies between $-1$ and $1$. Therefore,

$$
-|x|\le x\sin(1/x)\le |x|.
$$

Since both bounds approach zero, the Squeeze Theorem establishes

$$
\lim_{x\to0}x\sin(1/x)=0.
$$

The sine factor itself has no limit at zero, so the product law cannot be used directly. The shrinking bounds, rather than convergence of the oscillatory factor, establish the result.

:::

:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-squeeze.png
:alt: Oscillating function between positive and negative absolute value bounds.
:width: 560px

The oscillation remains between shrinking bounds. Sampling illustrates, but does not prove, the limit.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-squeeze.html" title="Oscillating function between positive and negative absolute value bounds." loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-squeeze.html">Open separately: Oscillating function between positive and negative absolute value bounds</a>.</p>
```
::::
:::::

(limits-trig-sine)=
### The fundamental sine limit

#### Geometric bounds for positive angles

Consider a unit circle centered at $O$, with $A=(1,0)$ and $B=(\cos\theta,\sin\theta)$, where $0<\theta<\pi/2$. Extend the ray $OB$ until it meets the tangent line at $A$ at $C=(1,\tan\theta)$. The triangle $OAB$ lies inside the circular sector $OAB$, which in turn lies inside triangle $OAC$. The containments are strict for the stated range of angles.

:::{figure} ../_static/figures/limits-sine-geometry.png
:alt: Unit circle with inner triangle OAB, circular sector OAB and outer tangent triangle OAC; A is at (1,0), B is on the circle and C is on the tangent at A.
:width: 560px

The inner triangle, sector and outer triangle have increasing areas. The tangent at $A$ is perpendicular to the radius $OA$.
:::

Using $OA=1$ as the base of both triangles, their heights are $\sin\theta$ and $\tan\theta$. The sector area is the fraction $\theta/(2\pi)$ of the unit disk area $\pi$. This is precisely where radian measure is required. Comparing the areas gives

$$
\begin{aligned}
\frac12\sin\theta&<\frac12\theta<\frac12\tan\theta,\\
\sin\theta&<\theta<\tan\theta.
\end{aligned}
$$

Both $\sin\theta$ and $\cos\theta$ are positive in this interval. Dividing by $\sin\theta$ and using $\tan\theta=\sin\theta/\cos\theta$ yields

$$
1<\frac{\theta}{\sin\theta}<\frac{1}{\cos\theta}.
$$

Taking reciprocals reverses the inequalities because all three quantities are positive:

$$
\cos\theta<\frac{\sin\theta}{\theta}<1.
$$

By the independent continuity argument in {ref}`limits-trig-radians`, cosine approaches 1 as the angle approaches zero. The Squeeze Theorem therefore gives

$$
\lim_{\theta\to0^+}\frac{\sin\theta}{\theta}=1.
$$

#### Negative angles and the two-sided limit

For $-\pi/2<\theta<0$, let $u=-\theta>0$. The odd symmetry of sine gives

$$
\frac{\sin\theta}{\theta}=\frac{-\sin u}{-u}=\frac{\sin u}{u}.
$$

As $\theta\to0^-$, $u\to0^+$, so the left-hand limit is also 1. The two one-sided limits agree, establishing the fundamental sine limit:

$$
\boxed{\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1}
\qquad (\theta\text{ in radians}).
$$

The quotient is undefined at zero; the limit describes nearby values, not the value at zero. If $d$ is instead the numerical angle in degrees, its radian value is $\pi d/180$. Consequently $\displaystyle\lim_{d\to0}\sin(\pi d/180)/d=\pi/180$, not 1.

:::{admonition} Example — Scaling the sine argument
:class: example

Evaluate $\displaystyle\lim_{x\to0}\frac{\sin(3x)}{2x}$, with the sine argument in radians.

For $x\ne0$, multiply and divide by 3 to expose the fundamental ratio:

$$
\begin{aligned}
\lim_{x\to0}\frac{\sin(3x)}{2x}
&=\frac32\lim_{x\to0}\frac{\sin(3x)}{3x}\\
&=\frac32.
\end{aligned}
$$

The substitution $u=3x$ approaches zero from both sides, so the fundamental sine limit applies. The factor $3/2$ must remain outside the ratio.

:::

(limits-trig-derived)=
### Derived trigonometric limits

The fundamental sine limit is a starting point rather than an isolated formula. Identities from {ref}`foundations-trig-identities` allow other indeterminate ratios to be rewritten in terms of it. All arguments below are in radians.

#### Cosine difference ratios

The half-angle identity $1-\cos\theta=2\sin^2(\theta/2)$ exposes the quadratic dependence of the cosine difference on a small angle. For $\theta\ne0$,

$$
\frac{1-\cos\theta}{\theta^2}
=\frac12\left(\frac{\sin(\theta/2)}{\theta/2}\right)^2.
$$

Since $\theta/2\to0$ from both sides, the fundamental sine limit and power law give the second-order ratio, named for the squared angle in its denominator. Multiplying this ratio by $\theta$ gives the first-order ratio, whose denominator contains the first power of the angle:

$$
\begin{aligned}
\lim_{\theta\to0}\frac{1-\cos\theta}{\theta^2}&=\frac12,\\
\lim_{\theta\to0}\frac{1-\cos\theta}{\theta}&=0.
\end{aligned}
$$

The first-order ratio tends to zero because the cosine difference vanishes faster than the angle. The second-order ratio retains a nonzero limit. Reversing the numerator to $\cos\theta-1$ reverses the sign of each ratio. Neither original quotient is defined at zero.

#### Tangent ratios and scaled arguments

Near zero, cosine is nonzero (for example, when $|\theta|<\pi/2$). Writing tangent as a quotient gives

$$
\begin{aligned}
\lim_{\theta\to0}\frac{\tan\theta}{\theta}
&=\lim_{\theta\to0}\left(\frac{\sin\theta}{\theta}\frac{1}{\cos\theta}\right)\\
&=1.
\end{aligned}
$$

For a fixed nonzero real constant $a$, the substitution $u=ax$ approaches zero as $x\to0$. A negative $a$ reverses the direction of approach, but the two-sided fundamental limits remain valid. The resulting scaled relationships are

$$
\begin{aligned}
\lim_{x\to0}\frac{\sin(ax)}{x}&=a, &
\lim_{x\to0}\frac{\tan(ax)}{x}&=a,\\
\lim_{x\to0}\frac{1-\cos(ax)}{x}&=0, &
\lim_{x\to0}\frac{1-\cos(ax)}{x^2}&=\frac{a^2}{2}.
\end{aligned}
$$

These results follow by extracting $a$ or $a^2$ from the corresponding fundamental ratio. When $a=0$, the original numerators are identically zero, so the same results hold directly without dividing by $a$.

:::{admonition} Example — Combining scaled trigonometric ratios
:class: example

Evaluate $\displaystyle\lim_{x\to0}\frac{1-\cos(4x)}{x\tan(2x)}$.

Direct substitution produces $0/0$. Divide numerator and denominator by $x^2$ for nonzero $x$ sufficiently close to zero:

$$
\begin{aligned}
\lim_{x\to0}\frac{1-\cos(4x)}{x\tan(2x)}
&=\lim_{x\to0}\frac{(1-\cos(4x))/x^2}{\tan(2x)/x}\\
&=\frac{4^2/2}{2}\\
&=4.
\end{aligned}
$$

The denominator of the rewritten quotient approaches 2, so the quotient law applies. For $0<|x|<\pi/4$, the original tangent is defined and nonzero. This example combines two different families of limits without assuming that a quotient of two vanishing functions has a particular value.

:::

#### Selecting an analytical method

Begin with direct substitution wherever the function is continuous. If the result is indeterminate, inspect the structure before manipulating the expression.

| Expression near the limiting angle | Useful analytical method |
|---|---|
| Sine or tangent divided by a vanishing argument | Match the argument and denominator; retain the scale factor. |
| Difference involving $1-\cos\theta$ | Use the half-angle identity or multiply by $1+\cos\theta$ where it is nonzero. |
| Quotient of trigonometric functions | Rewrite using sine and cosine; check the limiting denominator after simplification. |
| Bounded oscillatory factor times a vanishing amplitude | Apply the Squeeze Theorem using absolute-value bounds. |

For limits at a nonzero angle, a shift such as $u=x-a$ and an angle-addition identity may expose a fundamental ratio. For instance, $\sin(a+u)-\sin a=\sin a(\cos u-1)+\cos a\sin u$. Dividing by $u\ne0$ and applying the established limits gives $\cos a$ as the limiting ratio. This is an algebraic consequence of the identities, not an appeal to differentiation.

Always preserve the original domain restrictions. A simplified expression may have a limit at a point excluded from the original domain. The relationships in this subsection are exact statements about limits, not equalities between the functions at finite nonzero angles.

(limits-trig-physics)=
### Physical applications and small-angle approximations

The small-angle models introduced in {ref}`trig-small-angle` now follow from the limits established above. They replace nonlinear geometric relationships with simpler expressions when the angular displacement is sufficiently small. The angle must be expressed in radians; an angle reported in degrees must first be converted.

#### Linear and quadratic approximations

The sine and tangent ratios approach one, so their linear approximations have vanishing fractional error (relative error approaching zero) as the nonzero angle approaches zero. The cosine difference ratio approaches one-half, so the leading change in cosine is quadratic:

$$
\begin{aligned}
\sin\theta&\approx\theta, & \tan\theta&\approx\theta,\\
\cos\theta&\approx1, & \cos\theta&\approx1-\frac{\theta^2}{2}.
\end{aligned}
$$

The constant cosine approximation is useful when only its value near one matters. The quadratic approximation is preferable when the small difference from one is itself the quantity of interest. In particular,

$$
\lim_{\theta\to0}\frac{\cos\theta-(1-\theta^2/2)}{\theta^2}=0.
$$

This limit follows by subtracting the established cosine difference ratio from $1/2$; it does not require a series expansion.

#### Quantifying approximation error

For an exact value $f$ and an approximate value $f_{\mathrm{app}}$, define the absolute error $E=|f-f_{\mathrm{app}}|$ and, when $f\ne0$, the relative error $E_{\mathrm{rel}}=E/|f|$. Multiply the relative error by 100 to express it as a percentage. Near a zero of the exact quantity, absolute error may be the more meaningful criterion.

The geometric inequalities established earlier imply, for $0<|\theta|<\pi/2$,

$$
\begin{aligned}
0\le |\theta|-|\sin\theta|&\le |\theta|(1-\cos\theta),\\
0\le |\tan\theta|-|\theta|&\le |\tan\theta|(1-\cos\theta),\\
0\le1-\cos\theta&=2\sin^2(\theta/2)\le\frac{\theta^2}{2}.
\end{aligned}
$$

The first two inequalities follow from the bounds

$$
\begin{aligned}
\cos\theta&\le\frac{\sin\theta}{\theta}\le1,\\
\cos\theta&\le\frac{\theta}{\tan\theta}\le1.
\end{aligned}
$$

The last uses $|\sin u|\le|u|$. The relative errors of the tangent and sine approximations therefore satisfy, respectively,

$$
\begin{aligned}
E_{\mathrm{rel,tan}}&\le1-\cos\theta\le\theta^2/2,\\
E_{\mathrm{rel,sin}}&\le\frac{1-\cos\theta}{\cos\theta}.
\end{aligned}
$$

These are conservative bounds, not exact errors. For the quadratic cosine model, the absolute error is exactly $\theta^2/2-(1-\cos\theta)$ in this interval, and its ratio to $\theta^2$ tends to zero.

For comparison, the following values are relative errors in percent, computed from the exact trigonometric functions (rounded):

| $\lvert\theta\rvert$ (rad) | $\sin\theta\approx\theta$ | $\tan\theta\approx\theta$ | $\cos\theta\approx1$ | $\cos\theta\approx1-\theta^2/2$ |
|---:|---:|---:|---:|---:|
| 0.10 | 0.167 | 0.334 | 0.502 | 0.000419 |
| 0.20 | 0.670 | 1.34 | 2.03 | 0.00679 |
| 0.50 | 4.29 | 8.48 | 13.9 | 0.294 |

A suitable angular range depends on the required accuracy and the quantity being modeled, not on a universal cutoff.

:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-small-angle-error.png
:alt: Logarithmic error plot for sine, tangent and two cosine approximations.
:width: 560px

Relative errors for four approximations; the horizontal line marks an illustrative 1% tolerance.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-small-angle-error.html" title="Logarithmic error plot for sine, tangent and two cosine approximations." loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-small-angle-error.html">Open separately: Logarithmic error plot for sine, tangent and two cosine approximations</a>.</p>
```
::::
:::::

#### Physical models

For a simple pendulum of length $\ell$, the tangential component of gravitational acceleration is $a_t=-g\sin\theta$. At small angles, $a_t\approx-g\theta=-gs/\ell$, where $s=\ell\theta$ is the signed arc displacement. The restoring acceleration is then approximately proportional to displacement. The vertical rise above the lowest point is $\Delta y=\ell(1-\cos\theta)\approx\ell\theta^2/2$. The linear acceleration and quadratic height models describe different geometric quantities; the latter would be lost by replacing cosine with one.

For a ray at angle $\theta$ to the horizontal, the vertical displacement at a screen a horizontal distance $L$ away is $y=L\tan\theta\approx L\theta$. This model is useful in paraxial optics, provided the required accuracy is satisfied.

:::{admonition} Example — Accuracy of a pendulum model
:class: example

A pendulum of length $\ell=1.50\,\mathrm{m}$ is displaced by $\theta=10.0^\circ$. Estimate its vertical rise using the quadratic cosine approximation, and compare with the exact geometric value. Is the relative error below $1\%$?

The exact and approximate models are

$$
\begin{aligned}
\Delta y&=\ell(1-\cos\theta),\\
\Delta y_{\mathrm{app}}&=\frac{\ell\theta^2}{2},\\
E_{\mathrm{rel}}&=\frac{|\theta^2/2-(1-\cos\theta)|}{1-\cos\theta}.
\end{aligned}
$$

Convert the angle to radians, $\theta=\pi/18$, before substituting numerical values:

$$
\begin{aligned}
\Delta y&=1.50(1-\cos(\pi/18))\,\mathrm{m}\approx0.0227884\,\mathrm{m},\\
\Delta y_{\mathrm{app}}&=\frac{1.50}{2}(\pi/18)^2\,\mathrm{m}\approx0.0228463\,\mathrm{m}.
\end{aligned}
$$

The absolute error is approximately $5.79\times10^{-5}\,\mathrm{m}$ and the relative error is $0.254\%$. The approximation overestimates the rise but meets the stated tolerance. The extra digits in the comparison are retained to resolve the approximation error; the estimated physical rise is $2.28\,\mathrm{cm}$ to three significant figures. This comparison measures model error, not measurement uncertainty.

:::

(limits-trig-practice)=
### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Bounded oscillation:** Evaluate $\displaystyle\lim_{x\to0}x^2\cos(3/x)$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

For $x\ne0$, $-x^2\le x^2\cos(3/x)\le x^2$. Both bounds approach zero, so the Squeeze Theorem gives 0.
```

**2. Scaled arguments:** Evaluate $\displaystyle\lim_{x\to0}\frac{\sin(5x)}{\tan(2x)}$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

In a sufficiently small interval around zero, excluding zero itself, the tangent is defined and nonzero. Divide numerator and denominator by $x$:

$$
\lim_{x\to0}\frac{\sin(5x)/x}{\tan(2x)/x}=\frac52.
$$
```

**3. Shifted angle:** Evaluate $\displaystyle\lim_{x\to\pi}\frac{1+\cos x}{(x-\pi)^2}$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Let $h=x-\pi$. The addition identity gives $\cos(\pi+h)=-\cos h$, so

$$
\lim_{h\to0}\frac{1-\cos h}{h^2}=\frac12.
$$
```

**4. Optical displacement:** A ray travels a horizontal distance $L=2.00\,\mathrm{m}$ at $\theta=0.100\,\mathrm{rad}$. Estimate its vertical displacement and determine whether the linear approximation meets a 1% relative error tolerance.

```{dropdown} Solution 4
:class-container: etamu-dropdown

The exact displacement is $y=L\tan\theta$ and the approximation is $y_{\mathrm{app}}=L\theta$. The relative error is $|\tan\theta-\theta|/|\tan\theta|$. Substitution gives $y_{\mathrm{app}}=0.200\,\mathrm{m}$, $y\approx0.200669\,\mathrm{m}$ and relative error $0.334\%$. The approximation meets the tolerance.
```
::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Direct substitution:** Evaluate $\displaystyle\lim_{x\to\pi/3}\sin x/\cos x$.

**2. Squeeze:** Evaluate $\displaystyle\lim_{x\to0}x^3\sin(1/x)$.

**3. Scaling:** Evaluate $\displaystyle\lim_{x\to0}\sin(7x)/(3x)$.

**4. Negative scale:** Evaluate $\displaystyle\lim_{x\to0}\tan(-4x)/x$.

**5. Cosine difference:** Evaluate $\displaystyle\lim_{x\to0}(1-\cos(3x))/x$.

**6. Quadratic ratio:** Evaluate $\displaystyle\lim_{x\to0}(1-\cos(6x))/x^2$.

**7. Combined ratios:** Evaluate $\displaystyle\lim_{x\to0}\sin(2x)/\tan(5x)$.

**8. Shifted argument:** Evaluate $\displaystyle\lim_{x\to\pi}\sin x/(x-\pi)$.

**9. Degrees:** Evaluate $\displaystyle\lim_{u\to0}\sin(\pi u/180)/u$, where $u$ is the numerical angle in degrees.

**10. Pendulum:** Estimate the vertical rise of a pendulum of length $2.00\,\mathrm{m}$ at $0.100\,\mathrm{rad}$ using the quadratic approximation. Find its relative error compared with the exact rise.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $\sqrt{3}$.
2. $0$.
3. $7/3$.
4. $-4$.
5. $0$.
6. $18$.
7. $2/5$.
8. $-1$.
9. $\pi/180$.
10. $0.0100\,\mathrm{m}$; relative error approximately $0.0834\%$.
```
::::
