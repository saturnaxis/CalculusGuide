(limits-introduction)=
## Introduction to Limits

A function describes a relationship between quantities, but its value at a particular input does not always describe its behavior nearby. A limit captures that nearby behavior. This distinction is essential when a mathematical expression becomes undefined at a point or when a physical measurement is considered over progressively shorter intervals.

Review {ref}`functions and their graphs <foundations-functions>` for the language of domains, graphs, and piecewise rules.

(limits-finite-change)=
### From finite changes to limiting behavior

For a particle moving along a line, let $s(t)$ denote its position at time $t$. Over a nonzero interval $h$, its average velocity is

$$
\bar v=\frac{s(t+h)-s(t)}{h},\qquad h\ne0.
$$

The numerator is a displacement and the denominator is a time interval, so the quotient has dimensions of length divided by time. On a position-versus-time graph, it is the slope of a secant line (a straight line through two points on the graph). As the second time approaches the first, the secant slope may approach a definite value. That limiting value describes instantaneous velocity. The quotient itself is undefined when $h=0$; taking a limit is not the same operation as substituting zero.

A finite interval gives an average over part of the motion, not necessarily the velocity at its beginning. Shortening the interval reduces this distinction when the secant slopes converge. Positive and negative intervals sample later and earlier motion, respectively; agreement between these approaches is important for defining a unique instantaneous velocity.

```{admonition} Example — Instantaneous velocity
:class: example

A particle has position $s(t)=At^2$, where $A=2\,\mathrm{m/s^2}$. Find its instantaneous velocity at $t=3\,\mathrm{s}$.

First retain the symbols and simplify the average velocity for $h\ne0$:

$$
\begin{aligned}
\bar v&=\frac{A(t+h)^2-At^2}{h}\\
&=\frac{2Ath+Ah^2}{h}\\
&=2At+Ah.
\end{aligned}
$$

As $h\to0$, the term $Ah$ approaches zero from either side. Thus

$$
v(t)=\lim_{h\to0}\bar v=2At.
$$

At the specified time, $v(3\,\mathrm{s})=12\,\mathrm{m/s}$. Both terms in the simplified quotient have dimensions of velocity. The original quotient remains undefined at $h=0$; cancellation was performed only for nonzero $h$.
```

```{figure} ../_static/figures/limits-secant.png
:alt: Position curve with secant and tangent at three seconds.
:width: 560px

The secant slope approaches the tangent slope as the time interval shrinks.
```

(limits-notation)=
### Meaning and notation

```{admonition} Definition — Finite limit (informal)
:class: definition

Suppose $f$ is defined at inputs arbitrarily close to $a$ on both sides. We write

$$
\lim_{x\to a}f(x)=L
$$

when the values of $f(x)$ approach the finite number $L$ as $x$ approaches $a$ through its domain with $x\ne a$.
```

The arrow describes the approach of the independent variable; the number on the right describes the limiting output. The function need not be defined at $a$. Even if $f(a)$ exists, it need not equal $L$. Changing only the value at $a$ cannot change this limit. A precise definition will be developed later in the chapter.

Approaching $a$ does not require a particular sequence of inputs or a constant step size. For a finite limit, the outputs must remain arbitrarily close to $L$ whenever the nonzero distance from $a$ is sufficiently small. A few outputs near $L$ are not enough: all sufficiently nearby domain inputs must satisfy the same requirement.

```{admonition} Example — A limit at an undefined input
:class: example

Consider $f(x)=(x^2-4)/(x-2)$. Its domain excludes $x=2$. For every other input,

$$
f(x)=\frac{(x-2)(x+2)}{x-2}=x+2,\qquad x\ne2.
$$

The graph therefore follows the line $y=x+2$ with a hole at $(2,4)$. As $x$ approaches 2 from either side, $x+2$ approaches 4. Hence

$$
\lim_{x\to2}f(x)=4,
$$

although $f(2)$ is undefined. The simplified expression describes nearby values without extending the original domain. Section 1.2 will develop this algebraic technique systematically.
```

(limits-graphical)=
### Graphical interpretation

To estimate a limit from a graph, follow the curve toward the specified horizontal coordinate from both sides. Compare the heights approached by the curve rather than reading only the plotted point at that coordinate. An open circle indicates an excluded point of the graph, whereas a filled circle represents an included point. Neither symbol by itself establishes the existence of a limit.

A graph is a useful representation of local behavior, but finite plotting resolution (the limited detail visible in a graph) can conceal rapid oscillations, small discontinuities, or unbounded growth. Focus on a progressively narrower horizontal neighborhood of the target and compare the vertical heights on both sides. The behavior far from the target is irrelevant to this local question. A graph suggests a candidate limit; an analytical argument can establish whether that candidate is correct.

```{admonition} Example — The plotted point and the limit
:class: example

Let

$$
g(x)=\begin{cases}x+2,&x\ne2,\\1,&x=2.\end{cases}
$$

The graph has an open circle at $(2,4)$ and a filled circle at $(2,1)$. Following the line from either side gives the same height, 4. Reading the filled point gives 1. Consequently,

$$
\lim_{x\to2}g(x)=4,\qquad g(2)=1.
$$

The limit and the function value answer different questions. Assigning a different value at the target does not alter nearby outputs.
```

`````{tab-set}
````{tab-item} Figure
```{figure} ../_static/figures/limits-hole.png
:alt: Line with an open point at (2,4) and a filled point at (2,1).
:width: 560px

The nearby heights approach 4 regardless of the assigned value.
```
````
````{tab-item} Interactive demonstration
Change the side, distance and assigned value. The sample approaches 4 from either side even when the assigned value is 1 or undefined.

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limit-approach.html" title="Approaching a limit from either side" loading="lazy"></iframe>
<p><a href="../_static/interactives/limit-approach.html">Open separately: Approaching a limit from either side</a>.</p>
```
````
`````

(limits-numerical)=
### Numerical interpretation

A table can reveal a pattern by sampling inputs on both sides of the target. Choose successively smaller nonzero distances from the target and compare the corresponding outputs. Sampling only one side cannot establish a two-sided limit. Rounded values and finite samples provide evidence, not proof; analytical methods are needed to establish a result independently of the sampling choices.

A useful sampling pattern is $a-h$ and $a+h$ with $h=0.1,0.01,0.001$ for a dimensionless input, or suitably scaled intervals for a physical quantity. Keep enough digits to distinguish the outputs from the proposed limit. If rounding makes several outputs identical, that does not mean the function has actually reached its limiting value.

```{admonition} Example — Approaching a target numerically
:class: example

Estimate the limit of $q(x)=\sqrt{x+3}$ as $x\to1$. The following values are rounded to six decimal places.

| $x<1$ | $q(x)$ | $x>1$ | $q(x)$ |
|---:|---:|---:|---:|
| 0.9 | 1.974842 | 1.1 | 2.024846 |
| 0.99 | 1.997498 | 1.01 | 2.002498 |
| 0.999 | 1.999750 | 1.001 | 2.000250 |

The left and right columns suggest the common limit 2. To check the estimate independently, observe that for $x$ near 1,

$$
|q(x)-2|=\frac{|x-1|}{\sqrt{x+3}+2}\le\frac{|x-1|}{2}.
$$

The bound approaches zero as $x\to1$, so the output approaches 2. This illustrates why a numerical pattern can be supported by an analytical argument rather than by rounding alone.
```

(limits-one-sided)=
### One-sided limits

A left-hand limit uses domain inputs smaller than $a$, and a right-hand limit uses domain inputs larger than $a$. Their notation is

$$
\lim_{x\to a^-}f(x)=L_-,\qquad
\lim_{x\to a^+}f(x)=L_+.
$$

The superscripts refer to the side of approach, not to the sign of the function value. At a domain endpoint, only the approach from within the domain may be available. In this section, a two-sided limit refers to a point approachable from both sides.

One-sided limits are especially useful for piecewise functions: use the rule valid on the corresponding side, regardless of which rule defines the value exactly at the boundary. If both approaches converge to the same number, their agreement establishes the two-sided limit. If only one approach is available, report that one-sided result rather than inventing values outside the domain.

```{admonition} Theorem — Two-sided limit criterion
:class: theorem

At a point approachable from both sides, a finite two-sided limit exists if and only if both one-sided limits exist as finite numbers and are equal. Their common value is the two-sided limit.
```

```{admonition} Example — An idealized switching force
:class: example

A force along a fixed axis changes at $t=2\,\mathrm{s}$ according to

$$
F(t)=\begin{cases}
3\,\mathrm{N},&0\le t<2\,\mathrm{s},\\
-1\,\mathrm{N},&t\ge2\,\mathrm{s}.
\end{cases}
$$

Approaching the switching time from earlier times gives $3\,\mathrm{N}$; approaching from later times gives $-1\,\mathrm{N}$. Thus

$$
\begin{aligned}
\lim_{t\to(2\,\mathrm{s})^-}F(t)&=3\,\mathrm{N},\\
\lim_{t\to(2\,\mathrm{s})^+}F(t)&=-1\,\mathrm{N}.
\end{aligned}
$$

The one-sided limits are unequal, so no two-sided limit exists, even though $F(2\,\mathrm{s})=-1\,\mathrm{N}$. The negative force denotes the opposite direction, not the side of approach.
```

```{figure} ../_static/figures/limits-jump.png
:alt: Force jumps from 3 N to negative 1 N at two seconds.
:width: 560px

The two sides approach different force values.
```

(limits-nonexistence)=
### When a finite limit does not exist

A finite two-sided limit fails to exist when the two sides approach different values, when the function grows without bound on at least one side, or when its values fail to settle toward a single number. Oscillation alone does not imply failure: oscillations whose amplitude tends to zero can have a finite limit. Later sections distinguish infinite limits from finite limits and develop methods for evaluating oscillatory expressions.

These failures have different meanings. Unequal finite one-sided limits indicate incompatible nearby heights. Unbounded behavior means the magnitude can grow beyond every fixed bound as the input approaches the target; it does not represent a finite output at that point. Persistent oscillation, in which the variation in output does not shrink toward zero, can prevent convergence even when every output remains bounded. The decisive question is whether all sufficiently nearby outputs settle toward one finite value.

The distinction matters in physical modeling. At an idealized abrupt change in an applied force, the force immediately before the change may differ from the force immediately after it. Assigning a particular value at the switching instant does not remove the mismatch between the one-sided limits.




```{figure} ../_static/figures/limits-unbounded.png
:alt: Both branches of 1/x² rise without bound as x approaches zero from either side.
:width: 560px

The outputs grow without bound as the input approaches zero.
```

```{figure} ../_static/figures/limits-oscillation.png
:alt: Upper graph: persistent oscillations between −1 and 1. Lower graph: oscillations with amplitude tending to zero.
:width: 560px

Only the lower curve has amplitude tending to zero.
```

(limits-practice)=
### Practice problems

Work from interpretation to analytical reasoning and physical applications.

````{admonition} Worked problems
:class: exercise practice

**1. Unbounded behavior**

Show that $1/x^2$ grows without bound as $x$ approaches zero from either side.

```{dropdown} Solution 1
:class-container: etamu-dropdown

For $f(x)=1/x^2$, the following input-output pairs illustrate the growth:

$$
\begin{array}{c|ccc}
x&\pm0.1&\pm0.01&\pm0.001\\
\hline
f(x)&100&10^4&10^6
\end{array}
$$

More generally, for any positive threshold $M$,

$$
0<|x|<\frac1{\sqrt M}\implies f(x)>M.
$$

The function grows without bound on both sides of zero; no finite limit exists. Infinite-limit notation will be developed in Section 1.4.
```

**2. Persistent oscillation**

Compare the limiting behavior of $\sin(1/x)$ and $x\sin(1/x)$ at zero.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Let $f(x)=\sin(1/x)$ for $x\ne0$, with dimensionless $x$ and angles in radians. For positive integers $n$, choose

$$
x_n=\frac{1}{2\pi n+\pi/2},\qquad y_n=\frac{1}{2\pi n+3\pi/2}.
$$

Both input sequences approach zero from the right, but

$$
f(x_n)=1,\qquad f(y_n)=-1.
$$

There are therefore outputs equal to both 1 and $-1$ arbitrarily close to zero. No single right-hand limit exists, so neither does a two-sided limit. A finite table might miss this behavior entirely.

In contrast, $g(x)=x\sin(1/x)$ satisfies $|g(x)|\le |x|$ for every nonzero $x$. As $x\to0$, the maximum possible magnitude of the output approaches zero. Thus $g(x)$ approaches zero despite its oscillations. Section 1.3 will formalize this bounding argument with the Squeeze Theorem.
```

**3. Matching sides**

Let $f(x)=x+1$ for $x<2$ and $f(x)=kx-1$ for $x\ge2$. Find $k$ so the two-sided limit exists at 2.

```{dropdown} Solution 3
:class-container: etamu-dropdown

The left-hand limit is 3 and the right-hand limit is $2k-1$. Equating gives $2k-1=3$, hence $k=2$. The common limit is 3.
```

**4. Instantaneous velocity**

A particle has position $s(t)=Bt^2+Ct$, with $B=3\,\mathrm{m/s^2}$ and $C=-2\,\mathrm{m/s}$. Find its instantaneous velocity at $t=2\,\mathrm{s}$ using a difference quotient.

```{dropdown} Solution 4
:class-container: etamu-dropdown

For $h\ne0$, the quotient is $[B(2th+h^2)+Ch]/h=2Bt+Bh+C$. As $h\to0$, it approaches $2Bt+C$. Substituting the given values yields $10\,\mathrm{m/s}$ in the positive direction.
```

````

````{admonition} Independent practice problems
:class: exercise practice

**1. Reading notation**

Explain $\displaystyle\lim_{x\to3}f(x)=7$. Must $f(3)=7$?

**2. Numerical approach**

For $f(x)=2x-1$, evaluate at $x=1.9,1.99,2.01,2.1$. Predict the limit at 2.

**3. Missing point**

Find the limit of $(x^2-9)/(x-3)$ at 3 and state its value at 3.

**4. Assigned point**

Let $f(x)=x^2$ for $x\ne2$ and $f(2)=9$. Find the limit and function value at 2.

**5. Unequal sides**

Let $f(x)=2$ for $x<0$ and $f(x)=-3$ for $x\ge0$. Find both one-sided limits and the two-sided limit at zero.

**6. Domain endpoint**

For $f(x)=\sqrt{x}$, determine the right-hand limit at zero. Is a left-hand approach available in the real domain?

**7. Unbounded outputs**

Compare the behavior of $1/x$ and $1/x^2$ as $x$ approaches zero from either side.

**8. Oscillations**

Explain why $\cos(1/x)$ has no right-hand limit at zero, using two sequences.

**9. Shrinking amplitude**

Predict and justify the limit of $x^2\cos(1/x)$ at zero.

**10. Switching acceleration**

An acceleration is $a(t)=4\,\mathrm{m/s^2}$ before $t=5\,\mathrm{s}$ and zero afterward. Can assigning a value at the switching time make the two-sided limit exist?

```{dropdown} Answers
:class-container: etamu-dropdown

1. Outputs approach 7; $f(3)$ need not equal 7.
2. $2.8,2.98,3.02,3.2$; limit 3.
3. 6; undefined at 3.
4. Limit 4; $f(2)=9$.
5. Left 2; right $-3$; two-sided limit does not exist.
6. Right 0; no real left-hand approach.
7. $1/x$: left negative unbounded, right positive unbounded; $1/x^2$: positive unbounded on both sides.
8. No right-hand limit: $x_n=1/(2\pi n)$, $y_n=1/((2n+1)\pi)$ give 1 and $-1$.
9. 0, since $|x^2\cos(1/x)|\le x^2$.
10. No; left $4\,\mathrm{m/s^2}$, right zero.
```
````
