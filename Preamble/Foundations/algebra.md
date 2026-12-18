(foundations-algebra)=
# Algebraic methods

Algebraic transformations make mathematical expressions easier to evaluate, compare, and eventually differentiate or integrate. An identity must hold for every value in its stated domain; an equation may hold only for particular values.

## Powers, radicals, and fractions

For real $a,b$ and integer exponents $m,n$, the following identities apply when both sides exist.

| Operation | Identity |
|---|---|
| Product | $a^ma^n=a^{m+n}$ |
| Quotient | $a^m/a^n=a^{m-n}$, $a\ne0$ |
| Power of a power | $(a^m)^n=a^{mn}$ |
| Power of a product | $(ab)^n=a^nb^n$ |
| Negative exponent | $a^{-n}=1/a^n$, $a\ne0$ |
| Zero exponent | $a^0=1$, $a\ne0$ |

For positive real $a$ and rational $m/n$ with $n>0$, define $a^{m/n}=(\sqrt[n]{a})^m$. The principal square root $\sqrt a$ is nonnegative and exists over the reals when $a\ge0$; odd roots also allow negative arguments. Thus $\sqrt{x^2}=|x|$, not necessarily $x$. For example, $\sqrt{(-3)^2}=3$.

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
a^2-b^2&=(a-b)(a+b),\\
a^2\pm2ab+b^2&=(a\pm b)^2,\\
a^3-b^3&=(a-b)(a^2+ab+b^2),\\
a^3+b^3&=(a+b)(a^2-ab+b^2).
\end{aligned}
$$

For a monic quadratic $x^2+bx+c$, seek two numbers with sum $b$ and product $c$. For instance, $x^2-5x+6=(x-2)(x-3)$.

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

:::{admonition} Exercises
:class: exercise

1. Simplify $x^3x^{-5}$ for $x\ne0$.
2. Simplify $\sqrt{16x^2}$ for real $x$.
3. Add $2/x+3/(x+1)$ and state the restrictions.
4. Factor $x^2-7x+12$ and $8a^3-b^3$.
5. Simplify $(x^2-4)/(x^2+5x+6)$, preserving its domain.
6. Complete the square in $2x^2-12x+7$ and find its minimum.
7. Rationalize $1/(\sqrt7-2)$.
8. Expand $(x+h)^3-x^3$ and divide by $h\ne0$.
9. For kinetic energy $K=mv^2/2$, write the exact change $K(v+u)-K(v)$, assuming constant $m$.
10. Expand $(1+z)^4$.
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $x^{-2}=1/x^2$.
2. $4|x|$.
3. $(5x+2)/(x(x+1))$, $x\ne0,-1$.
4. $(x-3)(x-4)$; $(2a-b)(4a^2+2ab+b^2)$.
5. $(x-2)/(x+3)$ with $x\ne-2,-3$.
6. $2(x-3)^2-11$; minimum $-11$ at $x=3$.
7. Multiply top and bottom by $\sqrt7+2$ to obtain $(\sqrt7+2)/3$.
8. $3x^2+3xh+h^2$.
9. $\Delta K=mvu+mu^2/2$; the first contribution is linear in the velocity increment and the second is quadratic.
10. $1+4z+6z^2+4z^3+z^4$.
```
