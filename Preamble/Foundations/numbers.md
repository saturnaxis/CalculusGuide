(foundations-numbers)=
# Numbers and mathematical notation

Real numbers describe positions on a number line, magnitudes, and the values of real-valued functions. Physics calculations also attach units to many of these numbers; the numerical value depends on the chosen unit.

## Number systems and intervals

The natural numbers are $\mathbb N=\{1,2,3,\ldots\}$ (here zero is excluded), the integers are $\mathbb Z=\{\ldots,-2,-1,0,1,2,\ldots\}$, and the rational numbers $\mathbb Q$ are quotients $p/q$ of integers with $q\ne 0$. Real numbers $\mathbb R$ include rational and irrational numbers such as $\sqrt{2}$ and $\pi$. A terminating or repeating decimal represents a rational number; we need not approximate an irrational number until a numerical result is required.

For real $a<b$, parentheses exclude finite endpoints and brackets include them. The following reference table groups bounded intervals and the two directions of unbounded intervals.

| Interval | Condition |
|---|---|
| $(a,b)$ | $a<x<b$ |
| $[a,b]$ | $a\leq x\leq b$ |
| $[a,b)$ | $a\leq x<b$ |
| $(a,b]$ | $a<x\leq b$ |
| $(-\infty,b)$ | $x<b$ |
| $(-\infty,b]$ | $x\leq b$ |
| $(a,\infty)$ | $x>a$ |
| $[a,\infty)$ | $x\geq a$ |

:::{figure} ../../_static/figures/number-line-intervals.png
:alt: Two number lines show an open left and closed right endpoint, and the reverse.
:width: 520px

An open circle excludes an endpoint; a filled circle includes it. The highlighted segment represents every number between the endpoints.
:::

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

Intervals describe sets of allowed values; absolute value instead measures how far a value lies from a reference point.

:::{admonition} Definition — Absolute value
:class: definition

$$
|x|=\begin{cases}x,&x\geq 0,\\-x,&x<0.\end{cases}
$$

The absolute value is the distance from zero. The distance between two real numbers $a$ and $b$ is $|b-a|$.
:::

For $r>0$, an absolute-value inequality compares the distance from $a$ with the radius $r$. The less-than inequalities describe the interior; the greater-than inequalities describe the exterior. Equality determines whether the boundary points are included.

$$
\begin{aligned}
|x-a|<r &\iff a-r<x<a+r,\\
|x-a|\le r &\iff a-r\le x\le a+r,\\
|x-a|>r &\iff x<a-r\ \text{or}\ x>a+r,\\
|x-a|\ge r &\iff x\le a-r\ \text{or}\ x\ge a+r.
\end{aligned}
$$

:::{figure} ../../_static/figures/absolute-value-distance.png
:alt: A number line highlights the closed interval from a minus r to a plus r, centered at a, with equal distances r on both sides.
:width: 520px

The distance condition $|x-a|\le r$ selects the closed interval centered at $a$. Reversing the inequality selects the exterior, including or excluding the endpoints according to the equality sign.
:::

The triangle inequality follows because $-|x|-|y|\le x+y\le |x|+|y|$. It and the reverse triangle inequality are useful together:

$$
\begin{aligned}
|x+y|&\le |x|+|y|, & \big||x|-|y|\big|&\le |x-y|.
\end{aligned}
$$

The reverse triangle inequality measures how much a magnitude can change when its input changes. These inequalities will be important when describing limits.

:::{admonition} Example — Measurement interval
:class: example

A length $\ell$ lies within $0.03\,\mathrm{m}$ of $1.20\,\mathrm{m}$, including the endpoints. Express it as $|\ell-1.20\,\mathrm{m}|\le0.03\,\mathrm{m}$, or equivalently $1.17\,\mathrm{m}\le\ell\le1.23\,\mathrm{m}$.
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

::::{admonition} Practice problem 1 — Number systems
:class: exercise practice

Classify each of $-7$, $3/8$, $\sqrt{49}$, and $\sqrt{5}$ as rational or irrational. Identify which are integers.

```{dropdown} Solution
:class-container: etamu-dropdown

A rational number can be written as a quotient of integers. The numbers $-7$, $3/8$, and $\sqrt{49}=7$ are rational; $-7$ and $7$ are also integers. Since 5 is not a perfect square, $\sqrt5$ is irrational.
```
::::

::::{admonition} Practice problem 2 — Interval notation
:class: exercise practice

Express $\{x\in\mathbb R:-4<x\le2\}$ in interval notation.

```{dropdown} Solution
:class-container: etamu-dropdown

The strict lower bound excludes $-4$, while the inclusive upper bound includes $2$. Use a parenthesis on the left and a bracket on the right: $(-4,2]$.
```
::::

::::{admonition} Practice problem 3 — Combining intervals
:class: exercise practice

Find the intersection and union of $(-3,1]$ and $[0,4)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The intersection contains only the shared points, from 0 through 1 inclusive: $[0,1]$. The intervals overlap, so their union spans both outer endpoints without a gap. Neither outer endpoint is included, giving $(-3,4)$.
```
::::

::::{admonition} Practice problem 4 — Distance inequalities
:class: exercise practice

Solve $|x-4|\le3$ and $|x+2|>5$.

```{dropdown} Solution
:class-container: etamu-dropdown

The first inequality selects points at most 3 units from 4, so $4-3\le x\le4+3$, or $[1,7]$. The second selects points more than 5 units from $-2$, so $x<-7$ or $x>3$. Its solution is $(-\infty,-7)\cup(3,\infty)$. If both inequalities must hold simultaneously, their intersection is $(3,7]$.
```
::::

::::{admonition} Practice problem 5 — Absolute values
:class: exercise practice

Simplify $|{-6}|-|2-7|$.

```{dropdown} Solution
:class-container: etamu-dropdown

Evaluate the expression inside each absolute value first. Since $2-7=-5$, the difference of magnitudes is $6-5=1$.
```
::::

::::{admonition} Practice problem 6 — Scientific notation
:class: exercise practice

Express $(3.2\times10^{-4})(6.0\times10^7)$ in scientific notation.

```{dropdown} Solution
:class-container: etamu-dropdown

Multiply the coefficients and add the exponents: $3.2(6.0)\times10^{-4+7}=19.2\times10^3$. Normalize the coefficient and round to two significant figures, giving $1.9\times10^4$.
```
::::

::::{admonition} Practice problem 7 — Average speed
:class: exercise practice

A distance of $0.0450\,\mathrm{km}$ is covered in $3.00\,\mathrm{s}$. Find the average speed in $\mathrm{m\,s^{-1}}$.

```{dropdown} Solution
:class-container: etamu-dropdown

Convert the distance using the exact factor $1000\,\mathrm{m/km}$ to obtain $45.0\,\mathrm{m}$. Divide the distance by the elapsed time:

$$
v=45.0\,\mathrm{m}/(3.00\,\mathrm{s})=15.0\,\mathrm{m\,s^{-1}}.
$$
```
::::

::::{admonition} Practice problem 8 — Frequency tolerance
:class: exercise practice

Write a frequency interval centered on $440\,\mathrm{Hz}$ with a maximum deviation of $2\,\mathrm{Hz}$ as an absolute-value inequality.

```{dropdown} Solution
:class-container: etamu-dropdown

The absolute difference from the central frequency measures the deviation. A maximum deviation of 2 Hz includes equality, so $|f-440\,\mathrm{Hz}|\le2\,\mathrm{Hz}$.
```
::::
