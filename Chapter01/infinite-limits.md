(limits-infinite)=
## Infinite Limits and Limits at Infinity

A function can grow without bound as its input approaches a finite value. Alternatively, its input can grow without bound while its output approaches a finite value. These are different limiting processes. The first helps identify singularities in mathematical models; the second describes their long-range or long-time behavior.

(limits-infinite-behavior)=
### Infinite limits

#### Positive and negative divergence

An infinite limit describes eventual behavior beyond every finite threshold, not convergence to a real number. The notation

$$
\begin{aligned}
\lim_{x\to a}f(x)&=+\infty,\\
\lim_{x\to a}f(x)&=-\infty
\end{aligned}
$$

means, respectively, that for every $M>0$ there is a $\delta>0$ such that the corresponding implication holds for all domain inputs:

$$
\begin{aligned}
0<|x-a|<\delta&\implies f(x)>M,\\
0<|x-a|<\delta&\implies f(x)<-M.
\end{aligned}
$$

Assume that the domain contains points arbitrarily close to $a$ on both sides when discussing a two-sided limit. For one-sided limits, restrict the input to $a<x<a+\delta$ or $a-\delta<x<a$.

Infinity is not a real number to substitute into a function or manipulate as an ordinary arithmetic operand. An infinite limit does not exist as a finite real limit. Merely being unbounded near a point is not sufficient: the function must eventually stay beyond every threshold in the specified direction. Positive divergence does not require monotonic increase, nor does negative divergence require monotonic decrease.

#### Approach direction and reciprocal powers

For $x\ne a$, the sign of $x-a$ changes across $a$. Even powers remove that sign, whereas odd powers preserve it. For a positive integer $n$,

$$
\begin{aligned}
\lim_{x\to a^+}\frac{1}{(x-a)^n}&=+\infty,\\
\lim_{x\to a^-}\frac{1}{(x-a)^n}&=
\begin{cases}+\infty,&n\text{ even},\\-\infty,&n\text{ odd}.\end{cases}
\end{aligned}
$$

Indeed, choosing $\delta=M^{-1/n}$ ensures $1/|x-a|^n>M$ whenever $0<|x-a|<\delta$. Multiplying by a negative constant reverses the divergence signs. A two-sided signed infinite limit requires both one-sided limits to have the same sign. Opposite signs imply that neither a finite nor a signed infinite two-sided limit exists.

:::{admonition} Example — Comparing approach directions
:class: example

Evaluate the one-sided and two-sided limits of $f(x)=-2/(x-3)^2$ and $g(x)=-2/(x-3)$ at $x=3$.

The squared denominator of $f$ is positive on both sides and approaches zero. Its negative numerator fixes the sign, so

$$
\lim_{x\to3^-}f(x)=\lim_{x\to3^+}f(x)=\lim_{x\to3}f(x)=-\infty.
$$

For $g$, the denominator is negative on the left and positive on the right. Thus

$$
\begin{aligned}
\lim_{x\to3^-}g(x)&=+\infty, &\lim_{x\to3^+}g(x)&=-\infty.
\end{aligned}
$$

The two-sided limit of $g$ does not exist, even as a signed infinite limit.

:::


:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-poles.png
:alt: The reciprocal 1/x diverges with opposite signs on the two sides of zero; 1/x² diverges positively on both sides.
:width: 560px

Odd and even reciprocal powers have different signed divergence. Finite samples illustrate, but do not prove, the limits.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-poles.html" title="Explore signed reciprocal divergence" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-poles.html">Open separately: Explore signed reciprocal divergence</a>.</p>
```
::::
:::::

(limits-vertical-asymptotes)=
### Vertical asymptotes

#### Identifying a vertical asymptote

The line $x=a$ is a vertical asymptote if at least one of the one-sided limits at $a$ is $+\infty$ or $-\infty$. The other side need not diverge or even belong to the domain. A vertical asymptote describes nearby behavior, not the value assigned to the function at $a$.

A zero denominator identifies a possible vertical asymptote, but does not establish that one exists. For rational functions, factor the numerator and denominator and cancel common factors for nearby inputs in the original domain, excluding the denominator zero. Then inspect the remaining expression. This is the same algebraic principle used in {ref}`limits-indeterminate-factoring`.

#### Sign analysis after factoring

Suppose a reduced rational expression near $a$ has the form

$$
f(x)=\frac{h(x)}{(x-a)^n},\qquad n\ge1,
$$

where $h$ is continuous at $a$ and $h(a)\ne0$. Near $a$, $h$ retains the sign of $h(a)$ and satisfies

$$
|h(x)|>\frac{|h(a)|}{2}.
$$

Consequently, for nearby domain inputs other than $a$,

$$
|f(x)|>\frac{|h(a)|}{2|x-a|^n}.
$$

The lower bound grows without limit. The parity of $n$ (whether it is even or odd) and the sign of $h(a)$ determine the direction of divergence.

| Remaining power | Sign of $h(a)$ | Left limit | Right limit |
|---|---|---|---|
| Even | Positive | $+\infty$ | $+\infty$ |
| Even | Negative | $-\infty$ | $-\infty$ |
| Odd | Positive | $-\infty$ | $+\infty$ |
| Odd | Negative | $+\infty$ | $-\infty$ |

These rules apply locally after cancellation, not to arbitrary expressions with zero denominators.

#### Holes and finite jumps

If cancellation removes the denominator zero entirely and the reduced expression has a finite limit, the original rational function has a removable discontinuity (a hole). Assigning the limiting value at that input produces a continuous extension. If two finite one-sided limits disagree, the discontinuity is a jump rather than a vertical asymptote. For example, the function $|x|/x$ has left limit $-1$ and right limit $1$ at zero; neither side diverges.

:::{admonition} Example — Distinguishing a hole from a pole
:class: example

Identify the behavior of

$$
R(x)=\frac{(x-1)(x+2)}{(x-1)(x-2)^2}
$$

at its excluded inputs $x=1$ and $x=2$.

For $x\ne1,2$, cancellation gives $R(x)=(x+2)/(x-2)^2$. At $x=1$ the reduced denominator is nonzero, so

$$
\lim_{x\to1}R(x)=\frac{3}{1}=3.
$$

The original function is undefined there; its graph has a hole at $(1,3)$. At $x=2$, the numerator approaches $4>0$ and the squared denominator approaches zero through positive values on both sides. Therefore,

$$
\lim_{x\to2^-}R(x)=\lim_{x\to2^+}R(x)=\lim_{x\to2}R(x)=+\infty.
$$

The line $x=2$ is a vertical asymptote. Cancellation has not changed the original domain.

:::

(limits-end-behavior)=
### Limits at infinity

#### Input direction and output behavior

A limit at infinity describes what happens as the independent variable moves arbitrarily far along the number line. Unlike an infinite limit at a finite input, the approach itself has no finite endpoint. The two directions must be considered separately:

$$
\begin{aligned}
\lim_{x\to+\infty}f(x)&=L,\\
\lim_{x\to-\infty}f(x)&=L.
\end{aligned}
$$

For every tolerance $\epsilon>0$, a threshold $R>0$ must exist such that all domain inputs in the relevant direction satisfy

$$
\begin{aligned}
x>R&\implies |f(x)-L_+|<\epsilon,\\
x<-R&\implies |f(x)-L_-|<\epsilon.
\end{aligned}
$$

The two limiting values need not agree, and the threshold may differ between directions. Assume the domain extends arbitrarily far in the direction under consideration.

The output can instead diverge: for example, $\displaystyle\lim_{x\to-\infty}x^3=-\infty$. Here the first infinity specifies the input direction, and the second describes the output. For positive output divergence, require $f(x)>M$ eventually for every $M>0$; for negative divergence require $f(x)<-M$. Neither input nor output infinity is a number to substitute into a formula.

#### Reciprocal powers

For a positive integer $n$, increasing the magnitude of the input makes the reciprocal power arbitrarily small:

$$
\begin{aligned}
\lim_{x\to+\infty}\frac{1}{x^n}&=0, &
\lim_{x\to-\infty}\frac{1}{x^n}&=0.
\end{aligned}
$$

Indeed, $|1/x^n|<\epsilon$ whenever $|x|>\epsilon^{-1/n}$. For positive inputs the reciprocal is positive; for negative inputs it is positive when $n$ is even and negative when $n$ is odd. Both signs approach the same value, zero. Multiplying by a fixed coefficient or adding a constant changes the scale or limiting value according to the limit laws, which also hold for finite limits at infinity.

#### Horizontal asymptotes

The line $y=L$ is a horizontal asymptote if the function approaches the finite value $L$ as $x\to+\infty$ or $x\to-\infty$. A function may have different horizontal asymptotes in the two directions, or an asymptote in only one direction. The graph can cross its asymptote: for instance, $f(x)=\sin x/x$ for $x\ne0$ crosses zero at every nonzero integer multiple of $\pi$. Since $|f(x)|\le1/|x|$, the Squeeze Theorem gives zero at both ends. The asymptote describes eventual closeness, not a barrier.

#### Exponential growth and decay

Using the exponential and logarithmic properties in {ref}`foundations-exponentials`, for a fixed $k>0$,

$$
\begin{aligned}
\lim_{x\to+\infty}e^{-kx}&=0, &\lim_{x\to-\infty}e^{-kx}&=+\infty,\\
\lim_{x\to+\infty}e^{kx}&=+\infty, &\lim_{x\to-\infty}e^{kx}&=0.
\end{aligned}
$$

For example, monotonicity of the logarithm gives the following sufficient input thresholds (for $k>0$, $\epsilon>0$ and $M>0$):

$$
\begin{aligned}
x>\frac{\ln(1/\epsilon)}{k}&\implies e^{-kx}<\epsilon,\\
x>\frac{\ln M}{k}&\implies e^{kx}>M.
\end{aligned}
$$

Replacing $x$ by $-x$ proves the other two statements. No differentiation is required. In a decay model with time $t\ge0$, only the positive-time direction is physically relevant, and $kt$ must be dimensionless.

#### Contrasting end behavior

| Function | As $x\to-\infty$ | As $x\to+\infty$ |
|---|---|---|
| $1/x$ | $0$ | $0$ |
| $x^2$ | $+\infty$ | $+\infty$ |
| $x^3$ | $-\infty$ | $+\infty$ |
| $e^{-x}$ | $+\infty$ | $0$ |
| $\sin x$ | Does not exist | Does not exist |

Boundedness alone does not guarantee convergence. For example, sine takes the values $1$ and $-1$ at arbitrarily large positive and negative inputs, so neither end approaches a single value. A finite plotting window can suggest end behavior but cannot establish it.

:::{admonition} Example — Different horizontal asymptotes
:class: example

Determine the end behavior of

$$
f(x)=\frac{x}{\sqrt{x^2+1}}.
$$

For $x\ne0$, factor $x^2$ from the radical. The square root of $x^2$ is $|x|$, not necessarily $x$:

$$
f(x)=\frac{x}{|x|}\frac{1}{\sqrt{1+1/x^2}}.
$$

The reciprocal square tends to zero at both ends, and the square root is continuous at one. The first factor is $1$ for positive inputs and $-1$ for negative inputs. Therefore,

$$
\begin{aligned}
\lim_{x\to+\infty}f(x)&=1,\\
\lim_{x\to-\infty}f(x)&=-1.
\end{aligned}
$$

The horizontal asymptotes are $y=1$ on the right and $y=-1$ on the left. This example illustrates why retaining the absolute value is essential when analyzing radicals at negative infinity.

:::

:::{figure} ../_static/figures/limits-end-behavior.png
:alt: Four plots of reciprocal decay, cubic divergence, exponential decay and sine oscillation.
:width: 560px

Contrasting end behavior. The finite plotting window illustrates the analytical results.
:::

(limits-infinity-methods)=
### Analytical methods

#### Rational functions and dominant powers

At large input magnitudes, the highest nonzero power of a polynomial determines its leading behavior. For a nonzero polynomial $P$ of degree $m$ with leading coefficient $a_m$, dividing by $x^m$ gives $P(x)/x^m\to a_m$ at both ends: every remaining term contains a reciprocal positive power. The highest power is called dominant because the lower powers become negligible relative to it as the input magnitude grows. This is a limiting statement, not permission to discard terms at finite inputs.

Let $P$ and $Q$ be nonzero polynomials of degrees $m$ and $n$, with leading coefficients $a_m$ and $b_n$. For sufficiently large $|x|$, $Q(x)$ is nonzero. Factoring the leading powers gives

$$
\frac{P(x)}{Q(x)}=x^{m-n}\frac{P(x)/x^m}{Q(x)/x^n}.
$$

The second factor approaches $c=a_m/b_n\ne0$ by the quotient law. Its sign eventually agrees with the sign of $c$, and its magnitude eventually exceeds $|c|/2$. Consequently, the degree difference determines the end behavior:

| Degree comparison | As $x\to-\infty$ | As $x\to+\infty$ |
|---|---|---|
| $m<n$ | $0$ | $0$ |
| $m=n$ | $c$ | $c$ |
| $m>n$, $m-n$ even | Infinity with sign of $c$ | Infinity with sign of $c$ |
| $m>n$, $m-n$ odd | Infinity with sign opposite to $c$ | Infinity with sign of $c$ |

For instance, $-3x^3/(2x^2+1)$ diverges positively on the left and negatively on the right. The negative leading coefficient and odd degree difference both matter. An identically zero numerator instead gives zero wherever the quotient is defined.

#### Radical expressions and conjugates

For real square roots, extract an even power using $\sqrt{x^{2k}}=|x|^k$ for positive integer $k$. Check that the radicand is nonnegative in the direction being considered. For example,

$$
\frac{\sqrt{4x^2+1}}{x}=\frac{|x|}{x}\sqrt{4+1/x^2},\qquad x\ne0.
$$

The limits are $2$ on the right and $-2$ on the left. Replacing $|x|$ by $x$ without checking the input direction would give an incorrect left limit.

When two growing terms nearly cancel, extracting dominant powers alone may leave an indeterminate difference. Multiplying by the conjugate can expose the smaller residual (the difference remaining after cancellation). Wherever the radicals exist and their sum is nonzero,

$$
\sqrt{A}-\sqrt{B}=\frac{A-B}{\sqrt{A}+\sqrt{B}}.
$$

For $x\ne0$, this gives $\sqrt{x^2+1}-|x|=1/(\sqrt{x^2+1}+|x|)$. The denominator is at least $2|x|$, so the positive difference approaches zero at both ends by squeezing. In contrast, $\sqrt{x^2+1}-x$ diverges to positive infinity on the left, since it is at least $-2x$ there. The choice of sign changes the result.

#### Polynomial division and asymptotes

A polynomial $S(x)$ is an asymptote in a specified input direction if the vertical difference $f(x)-S(x)$ approaches zero in that direction. A constant gives a horizontal asymptote; a linear polynomial with nonzero slope gives a slant (oblique) asymptote. Higher-degree polynomials describe curved asymptotic behavior.

For a rational function with nonzero denominator polynomial $Q$, polynomial division gives the exact identity

$$
\frac{P(x)}{Q(x)}=S(x)+\frac{R(x)}{Q(x)},
$$

where $R$ is zero or has degree less than that of $Q$. The remainder quotient tends to zero at both ends by the rational degree rule. Thus $S$ describes the asymptotic behavior even if the function itself diverges. For example, $(x^4+1)/(x^2+1)=x^2-1+2/(x^2+1)$ has the quadratic asymptote $y=x^2-1$. If the remainder is zero, the function coincides with the polynomial throughout its original domain; no excluded inputs are restored by division.

:::{admonition} Example — Finding a slant asymptote
:class: example

Determine the end behavior and asymptote of

$$
f(x)=\frac{2x^2+3x-1}{x-1},\qquad x\ne1.
$$

The numerator degree exceeds the denominator degree by one. Polynomial division separates the growing part from the residual:

$$
\begin{aligned}
f(x)&=2x+5+\frac{4}{x-1},\\
f(x)-(2x+5)&=\frac{4}{x-1}.
\end{aligned}
$$

The residual approaches zero at both ends, so $y=2x+5$ is the slant asymptote. The residual is negative for $x<1$ and positive for $x>1$, so the graph approaches the line from below on the left and from above on the right. The degree rule also gives

$$
\begin{aligned}
\lim_{x\to-\infty}f(x)&=-\infty,\\
\lim_{x\to+\infty}f(x)&=+\infty.
\end{aligned}
$$

There is no horizontal asymptote. The original exclusion $x=1$ remains in effect.

:::

#### Selecting an analytical method

First identify the input direction and check the domain. Then choose a transformation that exposes a known limit rather than treating infinity as a number.

| Expression family | Method | Check before concluding |
|---|---|---|
| Polynomial or rational quotient | Factor highest nonzero powers | Leading signs, parity, nonzero limiting denominator |
| Radical quotient | Extract powers from the radical | Absolute values and real domain |
| Difference involving radicals | Multiply by conjugate | Nonzero conjugate and cancellation |
| Improper rational quotient | Polynomial division | Remainder degree and original exclusions |
| Bounded factor times a vanishing factor | Squeeze Theorem | Bound valid eventually in the chosen direction |
| Exponential decay or growth | Exponential and logarithmic inequalities | Sign of exponent and input direction |

These methods use exact algebraic transformations and previously established limit laws. In particular, an indeterminate form such as infinity minus infinity or infinity divided by infinity is a signal to transform the expression, not a numerical result.

(limits-infinity-physics)=
### Physical applications

#### Inverse-square forces and point-source models

A mathematical limit describes the behavior predicted by a model. It does not guarantee that the model remains physically valid throughout the limiting process. For two positive point masses $M$ and $m$ separated by a distance $r>0$, the Newtonian gravitational force magnitude is

$$
F(r)=\frac{GMm}{r^2}.
$$

Here $G$ has units of $\mathrm{N\,m^2\,kg^{-2}}$, so $F$ has units of newtons. The reciprocal-power results give

$$
\begin{aligned}
\lim_{r\to0^+}F(r)&=+\infty,\\
\lim_{r\to+\infty}F(r)&=0.
\end{aligned}
$$

Only positive separations are physically meaningful. The first limit is a singularity of the point-mass model, not a prediction that two ordinary extended bodies exert an infinite force when they touch. For a uniform spherical source of radius $R$, the exterior field has the point-mass form, but the interior gravitational force on a test mass is $GMmr/R^3$ for $0\le r\le R$. This supplied interior model matches the exterior magnitude at the surface and tends to zero at the center. The physical assumptions determine which mathematical expression is appropriate.

#### Terminal velocity and exponential relaxation

Consider an object released from rest in a uniform gravitational field with linear drag. Take downward as positive and use the supplied velocity model

$$
v(t)=v_T(1-e^{-t/\tau}),\qquad t\ge0,\quad v_T>0,\quad \tau>0.
$$

The terminal speed $v_T$ has units of velocity and the time constant $\tau$ has units of time, making the exponent dimensionless. The exponential limit establishes $\displaystyle\lim_{t\to+\infty}v(t)=v_T$. The horizontal asymptote represents the terminal velocity, not a finite time at which the object reaches it exactly.

The absolute shortfall is $v_T-v(t)=v_T e^{-t/\tau}$. Relative to the terminal speed, the fractional shortfall is $e^{-t/\tau}$. To be within a prescribed fractional tolerance $0<\varepsilon<1$, require

$$
\begin{aligned}
e^{-t/\tau}&\le\varepsilon,\\
t&\ge\tau\ln(1/\varepsilon).
\end{aligned}
$$

For a tolerance of $1\%$, the required time is approximately $4.61\tau$. This is a criterion relative to the terminal speed, not relative to the instantaneous velocity. The model assumes constant gravity and a linear drag law; it need not describe motion in a changing atmosphere or at speeds where quadratic drag dominates.

#### Far-field approximations and their accuracy

Consider two identical point masses $M$ located at opposite ends of a segment of length $2a$. A test mass $m$ lies a distance $r>0$ from the midpoint along the perpendicular bisector. The transverse force components cancel, while the components toward the midpoint add. The exact net force magnitude and the approximation that replaces the pair by a single mass $2M$ at the midpoint are

$$
\begin{aligned}
F(r)&=\frac{2GMmr}{(r^2+a^2)^{3/2}},\\
F_{\mathrm{app}}(r)&=\frac{2GMm}{r^2}.
\end{aligned}
$$

The ratio $a/r$ is dimensionless. Factoring $r^2$ inside the radical, using $r>0$, gives

$$
\frac{F(r)}{F_{\mathrm{app}}(r)}=\left(1+\frac{a^2}{r^2}\right)^{-3/2}.
$$

As $r\to+\infty$, this ratio approaches one by continuity. Both forces approach zero, but their ratio supplies the stronger conclusion that the approximation becomes relatively accurate. The approximate force is larger than the exact force for $a>0$. Using the exact force as the reference, the fractional relative error is

$$
E_{\mathrm{rel}}=\frac{|F_{\mathrm{app}}-F|}{F}=\left(1+\frac{a^2}{r^2}\right)^{3/2}-1.
$$

For a positive tolerance $\varepsilon$, solving the inequality $E_{\mathrm{rel}}\le\varepsilon$ gives the exact criterion

$$
\frac{r}{a}\ge\frac{1}{\sqrt{(1+\varepsilon)^{2/3}-1}},\qquad a>0.
$$

This criterion uses algebra alone and avoids assuming that a particular distance is universally far enough.

:::{admonition} Example — Testing a far-field approximation
:class: example

Two point masses are separated by $4.00\,\mathrm{m}$. A test mass lies on their perpendicular bisector, $20.0\,\mathrm{m}$ from the midpoint. Is replacing the pair by a single mass at the midpoint accurate within $1\%$ for the net gravitational force magnitude?

Use the exact fractional error derived above. With half-separation $a$ and midpoint distance $r$,

$$
E_{\mathrm{rel}}=\left(1+\frac{a^2}{r^2}\right)^{3/2}-1.
$$

Substitute only after obtaining the symbolic expression:

$$
E_{\mathrm{rel}}=\left[1+\left(\frac{2.00\,\mathrm{m}}{20.0\,\mathrm{m}}\right)^2\right]^{3/2}-1\approx0.01504.
$$

The relative error is approximately $1.50\%$, so the approximation does not meet the $1\%$ tolerance. The minimum distance for that tolerance is

$$
r_{\min}=\frac{a}{\sqrt{(1+\varepsilon)^{2/3}-1}}\approx24.5\,\mathrm{m}.
$$

The masses and gravitational constant cancel from the error ratio; the required distance depends on the geometry and tolerance. This conclusion applies to the specified symmetric configuration, not to every extended mass distribution.

:::

:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-far-field.png
:alt: Relative force error versus normalized distance from a symmetric pair.
:width: 560px

The exact relative error decreases as the distance increases; the dashed line marks a 1% tolerance.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-far-field.html" title="Relative force error versus normalized distance from a symmetric pair." loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-far-field.html">Open separately: Relative force error versus normalized distance from a symmetric pair</a>.</p>
```
::::
:::::


(limits-infinity-practice)=
### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Signed divergence:** Find both one-sided limits of $-3/(x+2)^3$ at $x=-2$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

The denominator is negative on the left and positive on the right, and its magnitude tends to zero. The numerator is negative, so the left limit is $+\infty$ and the right limit is $-\infty$. There is no two-sided limit.
```

**2. Rational end behavior:** Find both limits at infinity of $(3x^3-1)/(2x^2+1)$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Write the expression as $x(3-1/x^3)/(2+1/x^2)$. The quotient tends to the positive constant $3/2$ in both directions. Thus the left end tends to $-\infty$ and the right end to $+\infty$.
```

**3. Radical difference:** Evaluate $\displaystyle\lim_{x\to-\infty}(\sqrt{x^2+4}+x)$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

For negative $x$, rationalization gives $4/(\sqrt{x^2+4}-x)$. The denominator is at least $2|x|$, so the positive quotient tends to zero by squeezing.
```

**4. Terminal speed:** A supplied linear-drag model has $v_T=12.0\,\mathrm{m/s}$ and $\tau=2.00\,\mathrm{s}$. Find the minimum time to be within 2% of terminal speed.

```{dropdown} Solution 4
:class-container: etamu-dropdown

The fractional shortfall is $e^{-t/\tau}$. Requiring it to be at most $\varepsilon$ gives $t_{\min}=\tau\ln(1/\varepsilon)$. Substitution gives $t_{\min}=2.00\ln(50)\,\mathrm{s}\approx7.82\,\mathrm{s}$. The speed at the threshold is $0.98v_T\approx11.8\,\mathrm{m/s}$.
```
::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Even pole:** Find both one-sided limits of $-5/(x-1)^4$ at $x=1$.

**2. Odd pole:** Find both one-sided limits of $2/(x+3)^3$ at $x=-3$.

**3. Hole:** Find the limit of $(x^2-9)/(x-3)$ at $x=3$ and classify the discontinuity.

**4. Reciprocal powers:** Find both limits at infinity of $-4/x^3$.

**5. Equal degrees:** Find both limits at infinity of $(5x^2+1)/(2-3x^2)$.

**6. Radical quotient:** Find both limits at infinity of $\sqrt{9x^2+1}/x$.

**7. Radical difference:** Evaluate $\displaystyle\lim_{x\to+\infty}(\sqrt{x^2+6}-x)$.

**8. Polynomial asymptote:** Find the polynomial asymptote of $(x^3+2)/(x-1)$.

**9. Exponential relaxation:** For $\tau=3.00\,\mathrm{s}$, find the minimum time for the supplied terminal-speed model to be within 5% of terminal speed.

**10. Far-field force:** For the symmetric pair model with half-separation $a=1.00\,\mathrm{m}$ and midpoint distance $r=15.0\,\mathrm{m}$, calculate the relative force error and determine whether it meets a 1% tolerance.

```{dropdown} Answers
:class-container: etamu-dropdown

1. Both $-\infty$.
2. Left $-\infty$; right $+\infty$.
3. $6$; removable discontinuity.
4. Both $0$ (positive on the left, negative on the right).
5. Both $-5/3$.
6. Left $-3$; right $3$.
7. $0$.
8. $y=x^2+x+1$; residual $3/(x-1)$.
9. $8.99\,\mathrm{s}$.
10. Approximately $0.667\%$; meets the tolerance.
```
::::
