(foundations-numbers)=
## Numbers and mathematical notation

Real numbers describe positions on a number line, magnitudes, and the values of real-valued functions. Physics calculations also attach units to many of these numbers; the numerical value depends on the chosen unit.

The distinction between exact and approximate numbers matters when an algebraic result is used in a physical calculation. An interval describes a set of admissible values (those satisfying a stated restriction), whereas an absolute-value inequality often expresses a tolerance around a reference value.

### Number systems and intervals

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

```{figure} ../../_static/figures/number-line-intervals.png
:alt: Two number lines show an open left and closed right endpoint, and the reverse.
:width: 520px

An open circle excludes an endpoint; a filled circle includes it. The highlighted segment represents every number between the endpoints.
```

Infinity is not a real endpoint; it always takes a parenthesis. A union $A\cup B$ includes elements in either set, while the intersection $A\cap B$ includes those in both. Set-builder notation, for example $\{x\in\mathbb R:x\ne2\}$, describes a set through a condition.

```{admonition} Example — Combining intervals
:class: example

Let $A=[-2,3)$ and $B=(1,5]$. Then

$$
A\cap B=(1,3),\qquad A\cup B=[-2,5].
$$

The overlap excludes 1 (not in $B$) and 3 (not in $A$); the union has both outer endpoints.
```

### Absolute value and distance

Intervals describe sets of allowed values; absolute value instead measures how far a value lies from a reference point.

```{admonition} Definition — Absolute value
:class: definition

$$
|x|=\begin{cases}x,&x\geq 0,\\-x,&x<0.\end{cases}
$$

The absolute value is the distance from zero. The distance between two real numbers $a$ and $b$ is $|b-a|$.
```

For $r>0$, an absolute-value inequality compares the distance from $a$ with the radius $r$. The less-than inequalities describe the interior of the interval, between its boundary points; the greater-than inequalities describe the exterior, on either side. Equality determines whether the boundary points are included.

$$
\begin{aligned}
|x-a|<r &\iff a-r<x<a+r,\\
|x-a|\le r &\iff a-r\le x\le a+r,\\
|x-a|>r &\iff x<a-r\ \text{or}\ x>a+r,\\
|x-a|\ge r &\iff x\le a-r\ \text{or}\ x\ge a+r.
\end{aligned}
$$

```{figure} ../../_static/figures/absolute-value-distance.png
:alt: A number line highlights the closed interval from a minus r to a plus r, centered at a, with equal distances r on both sides.
:width: 520px

The distance condition $|x-a|\le r$ selects the closed interval centered at $a$. Reversing the inequality selects the exterior, including or excluding the endpoints according to the equality sign.
```

The triangle inequality follows because $-|x|-|y|\le x+y\le |x|+|y|$. It and the reverse triangle inequality are useful together:

$$
\begin{aligned}
|x+y|&\le |x|+|y|, & \big||x|-|y|\big|&\le |x-y|.
\end{aligned}
$$

The reverse triangle inequality measures how much a magnitude can change when its input changes. These inequalities will be important when describing limits.

```{admonition} Example — Measurement interval
:class: example

A length $\ell$ lies within $0.03\,\mathrm{m}$ of $1.20\,\mathrm{m}$, including the endpoints. The equivalent descriptions are

$$
\begin{gathered}
|\ell-1.20\,\mathrm{m}|\le0.03\,\mathrm{m},\\
1.17\,\mathrm{m}\le\ell\le1.23\,\mathrm{m}.
\end{gathered}
$$
```

### Scientific notation and units

A nonzero real number can be expressed as $s\times10^n$ with integer $n$ and $1\le|s|<10$. The sign belongs to $s$. Operations follow exponent laws: multiply coefficients and add exponents, or divide coefficients and subtract exponents. To add quantities, first use a common power of ten.

```{admonition} Example — Light travel time
:class: example

The time to travel a distance $d$ at constant speed $c$ is $t=d/c$. Taking $d=4.50\times10^{11}\,\mathrm{m}$ and $c=3.00\times10^8\,\mathrm{m\,s^{-1}}$ gives

$$
t=\frac{4.50}{3.00}\times10^{11-8}\,\mathrm{s}
=1.50\times10^3\,\mathrm{s}.
$$

The common length units cancel. The result is expressed with three significant figures, consistent with the supplied values.
```

Keep exact fractions, radicals, and constants during symbolic calculations. Carry sufficient digits in intermediate numerical work; round at the end. A defined conversion such as $1\,\mathrm{km}=1000\,\mathrm{m}$ is exact, not a measurement with one significant figure. Never add quantities with incompatible dimensions.

### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Distance inequalities**

Solve $|x-4|\le3$ and $|x+2|>5$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

The first inequality selects points at most 3 units from 4:

$$
|x-4|\le3\implies 1\le x\le7.
$$

Its solution is $[1,7]$. The second selects points more than 5 units from $-2$:

$$
|x+2|>5\implies x<-7\quad\text{or}\quad x>3.
$$

Its solution is $(-\infty,-7)\cup(3,\infty)$. If both inequalities must hold simultaneously, their intersection is $(3,7]$.
```

**2. Scientific notation**

Express $(3.2\times10^{-4})(6.0\times10^7)$ in scientific notation.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Multiply the coefficients and add the exponents: $3.2(6.0)\times10^{-4+7}=19.2\times10^3$. Normalize the coefficient and round to two significant figures, giving $1.9\times10^4$.
```

````

````{admonition} Independent practice problems
:class: exercise practice

**1. Number systems**

Classify each of $-7$, $3/8$, $\sqrt{49}$, and $\sqrt{5}$ as rational or irrational. Identify which are integers.

**2. Interval notation**

Express $\{x\in\mathbb R:-4<x\le2\}$ in interval notation.

**3. Combining intervals**

Find the intersection and union of $(-3,1]$ and $[0,4)$.

**4. Absolute values**

Simplify $|{-6}|-|2-7|$.

**5. Average speed**

A distance of $0.0450\,\mathrm{km}$ is covered in $3.00\,\mathrm{s}$. Find the average speed in $\mathrm{m\,s^{-1}}$.

**6. Frequency tolerance**

Write a frequency interval centered on $440\,\mathrm{Hz}$ with a maximum deviation of $2\,\mathrm{Hz}$ as an absolute-value inequality.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $-7,3/8,7$ rational; $\sqrt5$ irrational; integers $-7,7$.

2. $(-4,2]$.

3. Intersection $[0,1]$; union $(-3,4)$.

4. $1$.

5. $15.0\,\mathrm{m/s}$.

6. $|f-440\,\mathrm{Hz}|\le2\,\mathrm{Hz}$.
```
````
