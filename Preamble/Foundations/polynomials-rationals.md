(foundations-polynomials)=
# Polynomial and rational functions

Polynomials are built from additions and integer powers of the independent variable. Rational functions are quotients of polynomials. These families are central to mathematical modeling because they can represent simple relationships directly or approximate more complicated ones.

## Polynomials, roots, and multiplicity

:::{admonition} Definition — Polynomial
:class: definition

A real polynomial of degree $n$ has the form

$$
P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0,
$$

with $n$ a nonnegative integer, real coefficients, and $a_n\ne0$. Its real domain is all of $\mathbb R$. The zero polynomial has no degree under the convention used here.
:::

Polynomial division by $x-r$ yields $P(x)=(x-r)Q(x)+P(r)$. Consequently $P(r)=0$ if and only if $x-r$ divides $P$. A root has multiplicity $m$ if $(x-r)^m$ divides $P$ but $(x-r)^{m+1}$ does not. At an isolated real root, odd multiplicity changes sign, while even multiplicity keeps the sign on both sides.

:::{admonition} Example — Factor and interpret roots
:class: example

For $P(x)=(x-1)^2(x+3)$, the roots are $1$ (multiplicity two) and $-3$ (multiplicity one). The graph touches the horizontal axis at $x=1$ without changing sign, and crosses at $x=-3$. The vertical intercept is $P(0)=3$.

Since this is a cubic with positive leading coefficient, the left end falls and the right end rises.
:::

For large $|x|$, the highest-degree term dominates the lower powers: factor $a_n x^n$ and observe that all other terms inside the parentheses become small. Thus odd degree and positive leading coefficient give a rising right end and falling left end; even degree and positive leading coefficient give two rising ends. Negative leading coefficients reverse these directions.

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

Polynomial division gives a useful general description of end behavior. Let $P=QS+T$ with $\deg T<\deg Q$ (or $T=0$). Then $R=S+T/Q$; for large $|x|$ the remainder term becomes small. If $\deg P<\deg Q$, the horizontal asymptote is $y=0$; for equal degrees it is the ratio of leading coefficients; if the numerator degree is one more than the denominator degree, $S$ is linear and gives an oblique asymptote. Higher-degree $S$ describes polynomial end behavior. The precise notion of approaching a value or growing without bound will be developed with limits.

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

:::{admonition} Exercises
:class: exercise

1. Identify the degree and leading coefficient of $-3x^4+2x^2-x+7$.
2. Find the roots and multiplicities of $P(x)=x(x-2)^3(x+1)^2$.
3. Determine both end directions for $2x^5-4x^2$.
4. Divide $x^3-1$ by $x-1$ and identify the excluded value of the quotient function.
5. Find the domain and intercepts of $(x-4)/(x+3)$.
6. Find any holes and vertical/horizontal asymptotes of $(x^2-9)/[(x-3)(x+1)]$.
7. Find the oblique asymptote of $(x^2+1)/(x-1)$ using division.
8. For the inverse-square model above, by what factor does the force change when the separation triples?
9. A lens has $f=10\,\mathrm{cm}$. Compute $d_i$ for $d_o=30\,\mathrm{cm}$ and $d_o=5\,\mathrm{cm}$.
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. Degree 4, leading coefficient $-3$.
2. $0$ (one), $2$ (three), and $-1$ (two).
3. Left falls, right rises.
4. $(x^3-1)/(x-1)=x^2+x+1$ for $x\ne1$; the graph has a hole at $(1,3)$.
5. Domain $\mathbb R\setminus\{-3\}$; horizontal intercept $(4,0)$; vertical intercept $(0,-4/3)$.
6. Reduced function $(x+3)/(x+1)=1+2/(x+1)$, with restrictions $x\ne3,-1$. Hole $(3,3/2)$; vertical asymptote $x=-1$; horizontal asymptote $y=1$.
7. Divide to obtain $x+1+2/(x-1)$; asymptote $y=x+1$.
8. One ninth of the original force.
9. From $d_i=fd_o/(d_o-f)$: $15\,\mathrm{cm}$ and $-10\,\mathrm{cm}$, respectively.
```
