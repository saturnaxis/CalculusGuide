(foundations-polynomials)=
## Polynomial and rational functions

Polynomials are built from additions and integer powers of the independent variable. Rational functions are quotients of polynomials. These families are central to mathematical modeling because they can represent simple relationships directly or approximate more complicated ones.

Roots describe where a polynomial vanishes (equals zero), while multiplicity describes its local behavior near a root. For rational functions, distinguish excluded inputs from zeros: a canceled factor can produce a missing point rather than a vertical asymptote.

### Polynomials, roots, and multiplicity

The powers and coefficients specify the polynomial, while its roots reveal where the graph meets the horizontal axis.

:::{admonition} Definition — Polynomial
:class: definition

A real polynomial of degree $n$ has the form

$$
P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0,
$$

with $n$ a nonnegative integer, real coefficients, and $a_n\ne0$. Its real domain is all of $\mathbb R$. The zero polynomial has no degree under the convention used here.
:::

Polynomial division by $x-r$ yields $P(x)=(x-r)Q(x)+P(r)$. Consequently $P(r)=0$ if and only if $x-r$ divides $P$. A root has multiplicity $m$ if $(x-r)^m$ divides $P$ but $(x-r)^{m+1}$ does not. In a factored polynomial, the multiplicity is the number of occurrences of that linear factor, counted with repetition. It determines the local behavior at an isolated real root.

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

### Rational functions and excluded points

A rational function $R(x)=P(x)/Q(x)$ is defined wherever $Q(x)\ne0$, with $Q$ not identically zero. Roots of the numerator are horizontal intercepts only if the denominator is nonzero there. To understand singularities (here, excluded inputs with a hole or unbounded behavior), first factor numerator and denominator and record excluded values.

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

### Physical examples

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

### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Polynomial division**

Divide $x^3-1$ by $x-1$ and identify the excluded value of the quotient function.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Factor the difference of cubes: $x^3-1=(x-1)(x^2+x+1)$. Cancel the common factor to obtain $x^2+x+1$, but retain $x\ne1$ from the original denominator. The graph has a hole at $(1,3)$.
```

**2. Holes and asymptotes**

Find any holes and vertical/horizontal asymptotes of $(x^2-9)/[(x-3)(x+1)]$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Factor the numerator as $(x-3)(x+3)$ and cancel the common factor, retaining $x\ne3,-1$. The reduced expression is

$$
(x+3)/(x+1)=1+2/(x+1).
$$

At $x=3$ its value is $3/2$, giving a hole at $(3,3/2)$. The remaining denominator zero gives the vertical asymptote $x=-1$. The remainder term $2/(x+1)$ tends to zero at large $|x|$, so the horizontal asymptote is $y=1$.
```

**3. Oblique asymptote**

Find the oblique asymptote of $(x^2+1)/(x-1)$ using division.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Polynomial division gives $x^2+1=(x-1)(x+1)+2$. Thus the quotient function is $x+1+2/(x-1)$ for $x\ne1$. The remainder term tends to zero as $|x|$ increases, so the oblique asymptote is $y=x+1$.
```

::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Degree and leading coefficient**

Identify the degree and leading coefficient of $-3x^4+2x^2-x+7$.

**2. Roots and multiplicities**

Find the roots and multiplicities of $P(x)=x(x-2)^3(x+1)^2$.

**3. End behavior**

Determine both end directions for $2x^5-4x^2$.

**4. Domain and intercepts**

Find the domain and intercepts of $(x-4)/(x+3)$.

**5. Inverse-square scaling**

For the inverse-square model above, by what factor does the force change when the separation triples?

**6. Thin lens**

A lens has $f=10\,\mathrm{cm}$. Compute $d_i$ for $d_o=30\,\mathrm{cm}$ and $d_o=5\,\mathrm{cm}$.

```{dropdown} Answers
:class-container: etamu-dropdown

1. Degree $4$; leading coefficient $-3$.

2. $0$ (1), $2$ (3), $-1$ (2); crosses at $0,2$, touches at $-1$.

3. Left end falls; right end rises.

4. Domain $\mathbb R\setminus\{-3\}$; intercepts $(4,0),(0,-4/3)$.

5. $1/9$.

6. $15\,\mathrm{cm}$; $-10\,\mathrm{cm}$.
```
::::

