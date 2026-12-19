(foundations-polynomials)=
# Polynomial and rational functions

Polynomials are built from additions and integer powers of the independent variable. Rational functions are quotients of polynomials. These families are central to mathematical modeling because they can represent simple relationships directly or approximate more complicated ones.

## Polynomials, roots, and multiplicity

The powers and coefficients specify the polynomial, while its roots reveal where the graph meets the horizontal axis.

:::{admonition} Definition — Polynomial
:class: definition

A real polynomial of degree $n$ has the form

$$
P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0,
$$

with $n$ a nonnegative integer, real coefficients, and $a_n\ne0$. Its real domain is all of $\mathbb R$. The zero polynomial has no degree under the convention used here.
:::

Polynomial division by $x-r$ yields $P(x)=(x-r)Q(x)+P(r)$. Consequently $P(r)=0$ if and only if $x-r$ divides $P$. A root has multiplicity $m$ if $(x-r)^m$ divides $P$ but $(x-r)^{m+1}$ does not. The multiplicity determines the local behavior at an isolated real root.

| Multiplicity | Sign across the root | Graph behavior |
|---|---|---|
| Odd | Changes | Crosses the horizontal axis |
| Even | Unchanged | Touches the horizontal axis |

:::{admonition} Example — Factor and interpret roots
:class: example

For $P(x)=(x-1)^2(x+3)$, the roots are $1$ (multiplicity two) and $-3$ (multiplicity one). The graph touches the horizontal axis at $x=1$ without changing sign, and crosses at $x=-3$. The vertical intercept is $P(0)=3$.

Since this is a cubic with positive leading coefficient, the left end falls and the right end rises.
:::

```{figure} ../../_static/figures/polynomial-root-multiplicity.png
:width: 540px
:alt: Graphs of x, x squared and x cubed near zero; odd powers cross and the even power touches the axis.

Comparing simple powers isolates the effect of multiplicity: a triple root crosses with a horizontal tangent, unlike a simple root.
```

For large $|x|$, the highest-degree term dominates the lower powers: factor $a_n x^n$ and observe that all other terms inside the parentheses become small. For a nonconstant polynomial, the degree and leading coefficient determine both end directions.

| Degree | Leading coefficient | Left end | Right end |
|---|---|---|---|
| Odd | Positive | Falls | Rises |
| Odd | Negative | Rises | Falls |
| Even | Positive | Rises | Rises |
| Even | Negative | Falls | Falls |

## Rational functions and excluded points

A rational function $R(x)=P(x)/Q(x)$ is defined wherever $Q(x)\ne0$, with $Q$ not identically zero. Roots of the numerator are horizontal intercepts only if the denominator is nonzero there. To understand singularities, first factor numerator and denominator and record excluded values.

A common factor may cancel. If the remaining denominator is nonzero at the excluded point, the graph has a hole; if an uncancelled denominator factor vanishes while the reduced numerator does not, the graph has a vertical asymptote. The signs on either side depend on the factor multiplicities and coefficient signs.

:::{admonition} Example — Hole versus vertical asymptote
:class: example

$$
R(x)=\frac{x^2-4}{(x-2)(x-1)}
=\frac{x+2}{x-1}=1+\frac3{x-1},
\qquad x\ne1,2.
$$

The hole is at $(2,4)$, because the reduced expression equals 4 there but the original function is undefined. Near $x=1$, the term $3/(x-1)$ becomes arbitrarily large in magnitude: negative for $x<1$ and positive for $x>1$. Hence $x=1$ is a vertical asymptote. For very large positive or negative $x$, $3/(x-1)$ is small and the graph approaches the horizontal line $y=1$.
:::

```{figure} ../../_static/figures/polynomial-rational.png
:alt: Polynomial crosses at minus three and touches at one; rational function has a hole at (2,4), vertical asymptote x=1 and horizontal asymptote y=1.
:class: custom-wide-figure

The polynomial's root multiplicities determine its behavior at the horizontal axis (left). Factoring reveals a hole and an uncancelled vertical asymptote in the rational function (right).
```

Polynomial division gives a useful general description of end behavior. Let $P=QS+T$ with $\deg T<\deg Q$ (or $T=0$). Then $R=S+T/Q$; for large $|x|$ the remainder term becomes small. For nonzero $P$, let $n=\deg P$, $m=\deg Q$, and let $a_n$ and $b_m$ be their leading coefficients. The degree comparison determines the end behavior.

| Degree comparison | End behavior |
|---|---|
| $n<m$ | Horizontal asymptote $y=0$ |
| $n=m$ | Horizontal asymptote $y=a_n/b_m$ |
| $n=m+1$ | Oblique asymptote $y=S(x)$, with $S$ linear |
| $n>m+1$ | Polynomial end behavior $y=S(x)$ |

```{figure} ../../_static/figures/rational-oblique-asymptote.png
:width: 540px
:alt: Two branches of (x squared plus one) divided by (x minus one), approaching the sloping line y equals x plus one and the vertical line x equals one.

Polynomial division reveals the oblique asymptote of $R(x)=(x^2+1)/(x-1)$; the remainder term shrinks far from the vertical asymptote.
```

The precise notion of approaching a value or growing without bound will be developed with limits.

## Physical examples

A polynomial often models constant-acceleration motion, while rational functions occur in force and optical calculations.

:::{admonition} Example — Inverse-square behavior
:class: example

The gravitational force magnitude between point masses is

$$
F(r)=\frac{Gm_1m_2}{r^2},\qquad r>0.
$$

Doubling the separation decreases the force by a factor of four. The mathematical expression diverges as separation approaches zero, but the model describes point masses; it is not a prescription for the force inside overlapping extended bodies. As $r$ increases without bound, the predicted force approaches zero.
:::

:::{admonition} Example — Thin lens equation
:class: example

For a converging thin lens with focal length $f>0$, the thin-lens relation $1/f=1/d_o+1/d_i$ gives

$$
d_i=\frac{fd_o}{d_o-f},\qquad d_o>0,\ d_o\ne f.
$$

When a real object has $d_o>f$, the computed image distance is positive. For $0<d_o<f$, it is negative (virtual image in the usual sign convention). At $d_o=f$, no finite image distance solves the equation. The algebra predicts the asymptote; the physical interpretation is parallel outgoing rays in the ideal model.
:::

## Practice problems

::::{admonition} Practice problem 1 — Degree and leading coefficient
:class: exercise practice

Identify the degree and leading coefficient of $-3x^4+2x^2-x+7$.

```{dropdown} Solution
:class-container: etamu-dropdown

The largest exponent with a nonzero coefficient is 4. Its coefficient is $-3$, so the degree is 4 and the leading coefficient is $-3$.
```
::::

::::{admonition} Practice problem 2 — Roots and multiplicities
:class: exercise practice

Find the roots and multiplicities of $P(x)=x(x-2)^3(x+1)^2$.

```{dropdown} Solution
:class-container: etamu-dropdown

Set each factor equal to zero and read its exponent to determine multiplicity. The roots are $0$ (one), $2$ (three), and $-1$ (two). The graph crosses at the first two roots and touches at the third.
```
::::

::::{admonition} Practice problem 3 — End behavior
:class: exercise practice

Determine both end directions for $2x^5-4x^2$.

```{dropdown} Solution
:class-container: etamu-dropdown

The leading term $2x^5$ dominates for large $|x|$. Its odd degree and positive coefficient imply that the left end falls and the right end rises.
```
::::

::::{admonition} Practice problem 4 — Polynomial division
:class: exercise practice

Divide $x^3-1$ by $x-1$ and identify the excluded value of the quotient function.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the difference of cubes: $x^3-1=(x-1)(x^2+x+1)$. Cancel the common factor to obtain $x^2+x+1$, but retain $x\ne1$ from the original denominator. The graph has a hole at $(1,3)$.
```
::::

::::{admonition} Practice problem 5 — Domain and intercepts
:class: exercise practice

Find the domain and intercepts of $(x-4)/(x+3)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The denominator vanishes at $-3$, so the domain is $\mathbb R\setminus\{-3\}$. Set the numerator to zero for the horizontal intercept $(4,0)$. Substitute $x=0$ for the vertical intercept $(0,-4/3)$.
```
::::

::::{admonition} Practice problem 6 — Holes and asymptotes
:class: exercise practice

Find any holes and vertical/horizontal asymptotes of $(x^2-9)/[(x-3)(x+1)]$.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the numerator as $(x-3)(x+3)$ and cancel the common factor, retaining $x\ne3,-1$. The reduced expression is

$$
(x+3)/(x+1)=1+2/(x+1).
$$

At $x=3$ its value is $3/2$, giving a hole at $(3,3/2)$. The remaining denominator zero gives the vertical asymptote $x=-1$. The remainder term $2/(x+1)$ tends to zero at large $|x|$, so the horizontal asymptote is $y=1$.
```
::::

::::{admonition} Practice problem 7 — Oblique asymptote
:class: exercise practice

Find the oblique asymptote of $(x^2+1)/(x-1)$ using division.

```{dropdown} Solution
:class-container: etamu-dropdown

Polynomial division gives $x^2+1=(x-1)(x+1)+2$. Thus the quotient function is $x+1+2/(x-1)$ for $x\ne1$. The remainder term tends to zero as $|x|$ increases, so the oblique asymptote is $y=x+1$.
```
::::

::::{admonition} Practice problem 8 — Inverse-square scaling
:class: exercise practice

For the inverse-square model above, by what factor does the force change when the separation triples?

```{dropdown} Solution
:class-container: etamu-dropdown

The force is proportional to $r^{-2}$. Replacing $r$ with $3r$ multiplies the force by $1/3^2=1/9$.
```
::::

::::{admonition} Practice problem 9 — Thin lens
:class: exercise practice

A lens has $f=10\,\mathrm{cm}$. Compute $d_i$ for $d_o=30\,\mathrm{cm}$ and $d_o=5\,\mathrm{cm}$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $d_i=fd_o/(d_o-f)$. For $d_o=30\,\mathrm{cm}$, substitution gives $10(30)/(30-10)=15\,\mathrm{cm}$. For $d_o=5\,\mathrm{cm}$, it gives $10(5)/(5-10)=-10\,\mathrm{cm}$. The negative image distance indicates a virtual image.
```
::::

