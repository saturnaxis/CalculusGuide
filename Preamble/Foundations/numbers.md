(foundations-numbers)=
# Numbers and mathematical notation

Real numbers describe positions on a number line, magnitudes, and the values of real-valued functions. Physics calculations also attach units to many of these numbers; the numerical value depends on the chosen unit.

## Number systems and intervals

The natural numbers are $\mathbb N=\{1,2,3,\ldots\}$ (here zero is excluded), the integers are $\mathbb Z=\{\ldots,-2,-1,0,1,2,\ldots\}$, and the rational numbers $\mathbb Q$ are quotients $p/q$ of integers with $q\ne 0$. Real numbers $\mathbb R$ include rational and irrational numbers such as $\sqrt{2}$ and $\pi$. A terminating or repeating decimal represents a rational number; we need not approximate an irrational number until a numerical result is required.

For real $a<b$, the interval notation below distinguishes inclusion of endpoints.

| Interval | Condition |
|---|---|
| $(a,b)$ | $a<x<b$ |
| $[a,b]$ | $a\leq x\leq b$ |
| $[a,b)$ | $a\leq x<b$ |
| $(a,b]$ | $a<x\leq b$ |
| $(-\infty,b]$ | $x\leq b$ |
| $(a,\infty)$ | $x>a$ |

Infinity is not a real endpoint; it always takes a parenthesis. A union $A\cup B$ includes elements in either set, while the intersection $A\cap B$ includes those in both. Set-builder notation, for example $\{x\in\mathbb R:x\ne2\}$, describes a set through a condition.

:::{admonition} Example — Combining intervals
:class: example

Let $A=[-2,3)$ and $B=(1,5]$. Then

$$
A\cap B=(1,3),\qquad A\cup B=[-2,5].
$$

The overlap excludes 1 (not in $B$) and 3 (not in $A$); the union has both outer endpoints.
:::

## Absolute value and distance

:::{admonition} Definition — Absolute value
:class: definition

$$
|x|=\begin{cases}x,&x\geq 0,\\-x,&x<0.\end{cases}
$$

The absolute value is the distance from zero. The distance between two real numbers $a$ and $b$ is $|b-a|$.
:::

For $r>0$, $|x-a|<r$ describes an open interval of radius $r$ about $a$, whereas $|x-a|\ge r$ describes the exterior including its endpoints:

$$
|x-a|<r\iff a-r<x<a+r,
$$

$$
|x-a|\ge r\iff x\le a-r\ \text{or}\ x\ge a+r.
$$

The triangle inequality $|x+y|\le |x|+|y|$ follows because $-|x|-|y|\le x+y\le |x|+|y|$. In particular,

$$
\big||x|-|y|\big|\le |x-y|.
$$

This measures how much a magnitude can change when its input changes. These inequalities will be important when describing limits.

:::{admonition} Example — Measurement interval
:class: example

A length $\ell$ lies within $0.03\,\mathrm{m}$ of $1.20\,\mathrm{m}$, including the endpoints. Express it as

$$
|\ell-1.20\,\mathrm{m}|\le0.03\,\mathrm{m}
$$

or equivalently $1.17\,\mathrm{m}\le\ell\le1.23\,\mathrm{m}$.
:::

## Scientific notation and units

A nonzero real number can be expressed as $s\times10^n$ with integer $n$ and $1\le|s|<10$. The sign belongs to $s$. Operations follow exponent laws: multiply coefficients and add exponents, or divide coefficients and subtract exponents. To add quantities, first use a common power of ten.

:::{admonition} Example — Light travel time
:class: example

The time to travel a distance $d$ at constant speed $c$ is $t=d/c$. Taking $d=4.50\times10^{11}\,\mathrm{m}$ and $c=3.00\times10^8\,\mathrm{m\,s^{-1}}$ gives

$$
t=\frac{4.50}{3.00}\times10^{11-8}\,\mathrm{s}
=1.50\times10^3\,\mathrm{s}.
$$

The common length units cancel. The result is expressed with three significant figures, consistent with the supplied values.
:::

Keep exact fractions, radicals, and constants during symbolic calculations. Carry sufficient digits in intermediate numerical work; round at the end. A defined conversion such as $1\,\mathrm{km}=1000\,\mathrm{m}$ is exact, not a measurement with one significant figure. Never add quantities with incompatible dimensions.

## Practice problems

:::{admonition} Exercises
:class: exercise

1. Classify each of $-7$, $3/8$, $\sqrt{49}$, and $\sqrt{5}$ as rational or irrational. Identify which are integers.
2. Express $\{x\in\mathbb R:-4<x\le2\}$ in interval notation.
3. Find the intersection and union of $(-3,1]$ and $[0,4)$.
4. Solve $|x-4|\le3$ and $|x+2|>5$.
5. Simplify $|{-6}|-|2-7|$.
6. Express $(3.2\times10^{-4})(6.0\times10^7)$ in scientific notation.
7. A distance of $0.0450\,\mathrm{km}$ is covered in $3.00\,\mathrm{s}$. Find the average speed in $\mathrm{m\,s^{-1}}$.
8. Write a frequency interval centered on $440\,\mathrm{Hz}$ with a maximum deviation of $2\,\mathrm{Hz}$ as an absolute-value inequality.
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. The first three are rational; $-7$ and $\sqrt{49}=7$ are integers. $\sqrt5$ is irrational.
2. $(-4,2]$.
3. Intersection $[0,1]$; union $(-3,4)$.
4. $[1,7]$; $(-\infty,-7)\cup(3,\infty)$.
5. $6-5=1$.
6. $1.9\times10^4$ (two significant figures).
7. Convert to $45.0\,\mathrm{m}$ first; $v=d/t=15.0\,\mathrm{m\,s^{-1}}$.
8. $|f-440\,\mathrm{Hz}|\le2\,\mathrm{Hz}$.
```
