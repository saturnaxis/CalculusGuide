(foundations-algebra)=
# Algebraic methods

Algebraic transformations make mathematical expressions easier to evaluate, compare, and eventually differentiate or integrate. An identity must hold for every value in its stated domain; an equation may hold only for particular values.

## Powers, radicals, and fractions

For real $a,b$ and integer exponents $m,n$, the following identities apply when both sides exist.

$$
\begin{aligned}
a^ma^n&=a^{m+n}, & a^m/a^n&=a^{m-n},\\
(a^m)^n&=a^{mn}, & (ab)^n&=a^nb^n,\\
a^{-n}&=1/a^n, & a^0&=1.
\end{aligned}
$$

The quotient, negative-exponent, and zero-exponent rules require $a\ne0$. The first row combines powers with the same base; the second distributes an outer exponent.

For positive real $a$ and rational $m/n$ with $n>0$, define $a^{m/n}=(\sqrt[n]{a})^m$. The principal square root $\sqrt a$ is nonnegative and exists over the reals when $a\ge0$; odd roots also allow negative arguments. For nonnegative $a,b$, the square-root rules are

$$
\begin{aligned}
\sqrt{ab}&=\sqrt a\sqrt b, & \sqrt{a/b}&=\frac{\sqrt a}{\sqrt b}\quad(b>0).
\end{aligned}
$$

For any real $x$, $\sqrt{x^2}=|x|$, not necessarily $x$. For example, $\sqrt{(-3)^2}=3$.

Fractions can only be cancelled by common **factors**, not by common terms. With $b,d\ne0$,

$$
\frac{a}{b}+\frac{c}{d}=\frac{ad+bc}{bd},
\qquad
\frac{a}{b}\frac{c}{d}=\frac{ac}{bd}.
$$

Division by a fraction also requires its numerator to be nonzero. If a cancellation removes a denominator, remember the original excluded values.

## Factoring polynomials

The distributive law in reverse is factoring. Common identities are

$$
\begin{aligned}
a^2-b^2&=(a-b)(a+b), & a^2\pm2ab+b^2&=(a\pm b)^2,\\
a^3\pm b^3&=(a\pm b)(a^2\mp ab+b^2).
\end{aligned}
$$

In the cube identity, choose the upper signs together for a sum and the lower signs together for a difference.

For a monic quadratic $x^2+bx+c$, seek two numbers with sum $b$ and product $c$. For instance, $x^2-5x+6=(x-2)(x-3)$.

:::{figure} ../../_static/figures/algebra-factoring-area.png
:alt: A rectangle with sides x plus 2 and x plus 3 is divided into four areas x squared, 2x, 3x and 6.
:width: 360px

For positive $x$, the area model illustrates how distributing a product creates four terms. Factoring reverses this process; the algebraic identity also holds for other real values of $x$.
:::

:::{admonition} Example — Cancel a common factor
:class: example

Simplify $(x^2-9)/(x^2-x-6)$.

$$
\frac{(x-3)(x+3)}{(x-3)(x+2)}
=\frac{x+3}{x+2},\qquad x\ne3,-2.
$$

The original expression has no value at either excluded point, even though the simplified formula has a value at $x=3$.
:::

## Completing the square

Isolating a square reveals the location of the vertex of a quadratic and helps solve equations. For $a\ne0$,

$$
\begin{aligned}
ax^2+bx+c
&=a\left(x^2+\frac ba x+\frac{b^2}{4a^2}\right)+c-\frac{b^2}{4a}\\
&=a\left(x+\frac b{2a}\right)^2+c-\frac{b^2}{4a}.
\end{aligned}
$$

:::{figure} ../../_static/figures/algebra-completing-square.png
:alt: An x by x square and two strips of width 2 form an L shape; a dashed 2 by 2 corner completes the square.
:width: 360px

For positive $x$, adding the missing corner of area 4 completes the square in $x^2+4x$. Subtracting that same area preserves the original expression: $x^2+4x=(x+2)^2-4$.
:::

:::{admonition} Example — A potential energy minimum
:class: example

An idealized one-dimensional potential is $U(x)=kx^2/2-Fx+U_0$, with $k>0$ constant and $F$ a constant force parameter. Complete the square:

$$
U(x)=\frac{k}{2}\left(x-\frac Fk\right)^2+U_0-\frac{F^2}{2k}.
$$

The squared term is nonnegative, so the minimum occurs at $x=F/k$ and has value $U_0-F^2/(2k)$. For $k=20\,\mathrm{N\,m^{-1}}$ and $F=4\,\mathrm N$, the location is $0.20\,\mathrm m$. This conclusion requires no calculus.
:::

## Conjugates and rationalization

Because $(u-v)(u+v)=u^2-v^2$, multiplying by a conjugate can remove a radical from a numerator or denominator. This is particularly useful for expressions involving the difference between nearly equal square roots.

:::{admonition} Example — A finite difference
:class: example

For $x\ge0$, $x+h\ge0$, and $h\ne0$,

$$
\begin{aligned}
\frac{\sqrt{x+h}-\sqrt{x}}{h}
&=\frac{(x+h)-x}{h(\sqrt{x+h}+\sqrt{x})}\\
&=\frac1{\sqrt{x+h}+\sqrt{x}}.
\end{aligned}
$$

The denominator on the right is positive because both radicals cannot vanish unless $h=0$. The rearrangement is an exact algebraic identity on the stated domain, not yet a calculation of a limit.
:::

## Finite binomial expansions

Repeated distribution gives $(a+b)^2=a^2+2ab+b^2$ and $(a+b)^3=a^3+3a^2b+3ab^2+b^3$. The coefficients in $(a+b)^n$ count choices of $k$ factors contributing $b$ among $n$ factors:

$$
(a+b)^n=\sum_{k=0}^n\binom nk a^{n-k}b^k,
\qquad \binom nk=\frac{n!}{k!(n-k)!},
$$

for positive integers $n$, with $0!=1$. Here $n!=1\cdot2\cdots n$ and the end terms are interpreted as $a^n$ and $b^n$. The finite expansion will reappear in difference quotients and later in approximations.

## Practice problems

::::{admonition} Practice problem 1 — Exponent laws
:class: exercise practice

Simplify $x^3x^{-5}$ for $x\ne0$.

```{dropdown} Solution
:class-container: etamu-dropdown

Combine powers with the same base by adding their exponents: $x^3x^{-5}=x^{3-5}=x^{-2}=1/x^2$. The original negative power requires $x\ne0$.
```
::::

::::{admonition} Practice problem 2 — Principal square root
:class: exercise practice

Simplify $\sqrt{16x^2}$ for real $x$.

```{dropdown} Solution
:class-container: etamu-dropdown

Separate the nonnegative factors: $\sqrt{16x^2}=4\sqrt{x^2}=4|x|$. The absolute value is necessary because the principal square root cannot be negative.
```
::::

::::{admonition} Practice problem 3 — Common denominators
:class: exercise practice

Add $2/x+3/(x+1)$ and state the restrictions.

```{dropdown} Solution
:class-container: etamu-dropdown

Use the common denominator $x(x+1)$, excluding $x=0,-1$ from the original fractions. The numerator becomes $2(x+1)+3x=5x+2$, giving $(5x+2)/(x(x+1))$.
```
::::

::::{admonition} Practice problem 4 — Factoring
:class: exercise practice

Factor $x^2-7x+12$ and $8a^3-b^3$.

```{dropdown} Solution
:class-container: etamu-dropdown

For the quadratic, find two numbers whose sum is $-7$ and product is $12$: $-3$ and $-4$. Thus $x^2-7x+12=(x-3)(x-4)$. For the second expression, recognize $(2a)^3-b^3$ and apply the difference-of-cubes identity to obtain $(2a-b)(4a^2+2ab+b^2)$.
```
::::

::::{admonition} Practice problem 5 — Cancellation and domain
:class: exercise practice

Simplify $(x^2-4)/(x^2+5x+6)$, preserving its domain.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the numerator as $(x-2)(x+2)$ and denominator as $(x+2)(x+3)$. Cancel the common factor to obtain $(x-2)/(x+3)$, but retain both original exclusions $x\ne-2,-3$.
```
::::

::::{admonition} Practice problem 6 — Completing the square
:class: exercise practice

Complete the square in $2x^2-12x+7$ and find its minimum.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor out 2 from the quadratic and linear terms. Half the resulting linear coefficient $-6$ is $-3$; its square is 9. Therefore,

$$
\begin{aligned}
2(x^2-6x)+7 &= 2[(x-3)^2-9]+7\\
            &= 2(x-3)^2-11.
\end{aligned}
$$

The squared term is nonnegative and vanishes at $x=3$, so the minimum is $-11$.
```
::::

::::{admonition} Practice problem 7 — Rationalization
:class: exercise practice

Rationalize $1/(\sqrt7-2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Multiply numerator and denominator by the conjugate $\sqrt7+2$. The denominator becomes $7-4=3$, leaving $(\sqrt7+2)/3$.
```
::::

::::{admonition} Practice problem 8 — Finite difference
:class: exercise practice

Expand $(x+h)^3-x^3$ and divide by $h\ne0$.

```{dropdown} Solution
:class-container: etamu-dropdown

Expand the cube to obtain $x^3+3x^2h+3xh^2+h^3$. Subtract $x^3$, then factor out and cancel $h$ (which is nonzero). The result is $3x^2+3xh+h^2$.
```
::::

::::{admonition} Practice problem 9 — Kinetic energy change
:class: exercise practice

For kinetic energy $K=mv^2/2$, write the exact change $K(v+u)-K(v)$, assuming constant $m$.

```{dropdown} Solution
:class-container: etamu-dropdown

Substitute $v+u$ for the final velocity and subtract the initial energy: $\Delta K=m[(v+u)^2-v^2]/2$. Expanding and cancelling $v^2$ gives $\Delta K=mvu+mu^2/2$. The first term is linear in the velocity increment and the second is quadratic.
```
::::

::::{admonition} Practice problem 10 — Binomial expansion
:class: exercise practice

Expand $(1+z)^4$.

```{dropdown} Solution
:class-container: etamu-dropdown

Apply the finite binomial theorem with $a=1$, $b=z$, and $n=4$. The coefficients are $1,4,6,4,1$, giving $1+4z+6z^2+4z^3+z^4$.
```
::::
