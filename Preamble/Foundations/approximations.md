(foundations-approximations)=
# Approximations and limiting behavior

An approximation replaces an expression by a simpler one within a specified regime. The symbol $\approx$ indicates approximate equality rather than an exact identity. A useful approximation states its assumptions and provides a way to assess its error.

## Absolute and relative error

For an exact nonzero value $q$ and an approximation $q_a$,

\begin{align}
E_{\rm abs}&=|q_a-q|, & E_{\rm rel}&=\frac{|q_a-q|}{|q|}.
\end{align}

Relative error is dimensionless; multiplying by 100 gives percent error. At $q=0$ use absolute error instead.

## Small dimensionless parameters

If $|\epsilon|\ll1$, terms proportional to $\epsilon^2$ are much smaller than terms proportional to $\epsilon$. The following approximations follow from exact algebraic identities:

\begin{align}
(1+\epsilon)^2&=1+2\epsilon+\epsilon^2\approx1+2\epsilon,\\
\frac{1}{1+\epsilon}&=1-\epsilon+\frac{\epsilon^2}{1+\epsilon}\approx1-\epsilon,\\
\sqrt{1+\epsilon}-1&=\frac{\epsilon}{\sqrt{1+\epsilon}+1}\approx\frac{\epsilon}{2}.
\end{align}

The reciprocal requires $\epsilon\ne-1$, and the real square root requires $\epsilon\ge-1$. These approximations are intended for values near zero, not near the boundaries of those domains.

:::{admonition} Example — Small fractional change
:class: example

A square's side increases by $2\%$. Its area factor is exactly $(1.02)^2=1.0404$. Neglecting the quadratic term gives $1.04$, or an approximate area increase of $4\%$ rather than the exact $4.04\%$.
:::

## Small-angle approximations

For angles in radians with $|\theta|\ll1$, the unit-circle geometry gives $\sin\theta\approx\theta$ and $\tan\theta\approx\theta$. For positive angles less than $\pi/2$, the geometric inequality $\sin\theta\le\theta\le\tan\theta$ bounds the arc length between the corresponding projections and tangent length. Odd symmetry extends the approximation to negative angles.

The half-angle identity gives $1-\cos\theta=2\sin^2(\theta/2)\approx\theta^2/2$. Collecting the results,

\begin{align}
\sin\theta&\approx\theta, & \tan\theta&\approx\theta,\\
\cos\theta&\approx1-\frac{\theta^2}{2}.
\end{align}

:::{admonition} Note — Radians and accuracy
:class: note

Convert degrees to radians before applying these formulas. There is no universal maximum angle for the approximation: the acceptable range depends on the required accuracy and on which function is approximated.
:::

:::{admonition} Example — Transverse displacement
:class: example

A ray makes an angle of $0.05\,\mathrm{rad}$ with an axis. At an axial distance of $10\,\mathrm m$, its transverse displacement is $10\tan(0.05)\,\mathrm m\approx0.5004\,\mathrm m$. The small-angle model gives $0.5000\,\mathrm m$, with relative error about $0.083\%$.
:::

:::{figure} ../../_static/figures/small-angle-error.png
:alt: Sine and its linear approximation with shaded difference increasing away from zero.
:width: 440px

The difference between $\sin\theta$ and $\theta$ grows away from zero.
:::

## Dominant terms and limiting regimes

When $|x|\gg a>0$, the ratio $a/|x|$ is small. For example,

$$
\sqrt{x^2+a^2}=|x|\sqrt{1+(a/x)^2}\approx |x|.
$$

Factoring the dominant scale exposes the small dimensionless parameter. Retain the absolute value because the square root is nonnegative. Near $x=0$ this approximation fails. Limits and systematic series approximations will be developed in later chapters.

## Practice problems

::::{admonition} Practice problem 1 — Relative error
:class: exercise practice

An exact value is $50\,\mathrm m$ and its approximation is $49\,\mathrm m$. Find absolute and percent error.

```{dropdown} Solution
:class-container: etamu-dropdown

The absolute difference is $1\,\mathrm m$. Dividing by $50\,\mathrm m$ gives $0.02$, or $2\%$.
```
::::

::::{admonition} Practice problem 2 — Reciprocal approximation
:class: exercise practice

Approximate $1/1.04$ to first order in $0.04$ and compare with the exact value.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $1/(1+\epsilon)\approx1-\epsilon$ to obtain $0.96$. The exact value is $25/26\approx0.961538$; the relative error is $0.0016$, or $0.16\%$.
```
::::

::::{admonition} Practice problem 3 — Square root
:class: exercise practice

Approximate $\sqrt{1.06}$ using the small-parameter formula.

```{dropdown} Solution
:class-container: etamu-dropdown

With $\epsilon=0.06$, use $1+\epsilon/2=1.03$. The exact value is approximately $1.02956$.
```
::::

::::{admonition} Practice problem 4 — Angle conversion
:class: exercise practice

Approximate $\sin 3^\circ$ using the small-angle formula.

```{dropdown} Solution
:class-container: etamu-dropdown

Convert the angle to radians: $3\pi/180=\pi/60$. Hence $\sin 3^\circ\approx0.05236$.
```
::::

::::{admonition} Practice problem 5 — Cosine correction
:class: exercise practice

Approximate $\cos(0.1)$, with the angle in radians, retaining the quadratic correction.

```{dropdown} Solution
:class-container: etamu-dropdown

Substitute into $1-\theta^2/2$ to obtain $1-0.01/2=0.995$. The exact cosine is approximately $0.995004$.
```
::::

::::{admonition} Practice problem 6 — Dominant scale
:class: exercise practice

Approximate $\sqrt{x^2+4\,\mathrm{m^2}}$ at $x=-100\,\mathrm m$ using the dominant term.

```{dropdown} Solution
:class-container: etamu-dropdown

The small parameter is $(2/100)^2=0.0004$. The dominant term is $|x|=100\,\mathrm m$, not $-100\,\mathrm m$. The exact result is about $100.020\,\mathrm m$.
```
::::
