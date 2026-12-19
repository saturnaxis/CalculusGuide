(foundations-functions)=
# Functions and their graphs

A function describes how one quantity depends on another. Position may depend on time, force on separation, or temperature on distance. An algebraic formula is one way to describe such a relationship; a table, a graph, and a piecewise rule are other ways.

## Domain, range, and graph

Imagine reading a velocity graph from left to right. The times along the horizontal axis tell you when the model applies. The heights the curve actually reaches tell you which velocities occur. A horizontal stretch of the graph is perfectly acceptable because several times can have the same velocity.

:::{admonition} Definition — Function
:class: definition

A function $f:D\to C$ assigns exactly one output $f(x)\in C$ to every input $x\in D$. The set $D$ is the domain, $C$ the codomain, and $f(D)$ the range. The graph of a real-valued function of a real variable is the set of points $(x,f(x))$ with $x\in D$.
:::

If only a formula is given, its natural real domain consists of all inputs for which the formula is real and defined. Physical constraints can restrict this further. A graph represents a single-valued function of $x$ if every vertical line intersects it at most once; this is the vertical-line test.

:::{admonition} Example — Domain and range
:class: example

For $f(x)=\sqrt{4-x}$, the radicand requires $x\le4$. The domain is $(-\infty,4]$ and the range is $[0,\infty)$. The equation $f(x)=y$ can be inverted algebraically to $x=4-y^2$ for $y\ge0$; every nonnegative $y$ is attained.
:::

### A rule that changes with time

A function may have different formulas on different parts of its domain. For example, a cart starts at rest, accelerates with constant acceleration $a>0$ until time $T$, and then travels at constant speed:

$$
v(t)=\begin{cases}
at,&0\le t\le T,\\
aT,&t>T.
\end{cases}
$$

The domain is $[0,\infty)$ and range $[0,aT]$. Both formulas agree at the joining time. Not every piecewise function has this property.

## Operations and composition

On the intersection of their domains, two functions can be added, subtracted, and multiplied. The quotient $f/g$ additionally excludes points where $g(x)=0$. Composition is a different operation. The two orders are

$$
\begin{aligned}
(f\circ g)(x)&=f(g(x)), & (g\circ f)(x)&=g(f(x)).
\end{aligned}
$$

For $f\circ g$, the input must belong to the domain of $g$ and its output must belong to the domain of $f$. The reverse order has the corresponding reversed restrictions.

:::{admonition} Example — Composition
:class: example

Let $f(u)=\sqrt u$ and $g(x)=x^2-9$. Read $f\circ g$ from right to left. Apply $g$ first, then take the square root of its output.

For the first order, the square root requires $x^2-9\ge0$, or $|x|\ge3$. Reversing the order puts the square root first, requiring $x\ge0$. Compare the resulting rules:

$$
\begin{aligned}
(f\circ g)(x)&=\sqrt{x^2-9}, & |x|&\ge3,\\
(g\circ f)(x)&=(\sqrt x)^2-9=x-9, & x&\ge0.
\end{aligned}
$$

The respective domains are $(-\infty,-3]\cup[3,\infty)$ and $[0,\infty)$.

Composition generally does not commute. Domain restrictions from the original inner function remain after simplifying.
:::

:::{figure} ../../_static/figures/composition-paths.png
:alt: Starting at five, g then f gives four, while f then g gives negative four.
:width: 530px

Follow each row from left to right. At $x=5$ both orders are allowed, but they give different outputs.
:::

## Inverse functions

Suppose you know the output of a sensor and want the original input. Draw a horizontal line through the measured value. If it cuts the calibration curve twice, the measurement alone cannot tell you which input produced it. This is the horizontal-line test for invertibility on the range.

A function is one-to-one (injective) if $f(x_1)=f(x_2)$ implies $x_1=x_2$. An inverse $f^{-1}:f(D)\to D$ exists exactly when $f$ is one-to-one. It obeys

$$
f^{-1}(f(x))=x\quad (x\in D),\qquad
f(f^{-1}(y))=y\quad (y\in f(D)).
$$

The graph of the inverse reflects the graph of $f$ across $y=x$. The notation $f^{-1}$ does not denote $1/f$. A non-injective function can sometimes be made invertible by restricting its domain: $x^2$ on $[0,\infty)$ has inverse $\sqrt{x}$; on $(-\infty,0]$ its inverse is $-\sqrt{x}$.

:::{figure} ../../_static/figures/inverse-reflection.png
:alt: The points (2,4) and (4,2) are reflections across the diagonal.
:width: 390px

Interchanging input and output swaps the coordinates. Restricting the parabola to $x\ge0$ gives a unique reflected height at each input.
:::

:::{admonition} Example — Inverting a calibration
:class: example

A sensor calibrated by $V=V_0+ST$, with nonzero sensitivity $S$, relates voltage to temperature. The calibration and its inverse are

$$
\begin{aligned}
V(T)&=V_0+ST, & T(V)&=\frac{V-V_0}{S}.
\end{aligned}
$$

For $V_0=0.50\,\mathrm V$, $S=0.020\,\mathrm{V\,K^{-1}}$ and $V=1.10\,\mathrm V$, $T=30\,\mathrm K$. The inverse is used only within the physical calibration range.
:::

## Graph transformations and symmetry

To track a feature such as a peak, ask which new input gives the old argument $u$. Solving $B(x-h)=u$ gives $x=h+u/B$. This division explains why doubling the factor inside a function cuts horizontal distances in half.

For $A,B\ne0$, the transformed graph and its point mapping are

$$
\begin{aligned}
y&=Af(B(x-h))+k,\\
(u,f(u))&\mapsto(h+u/B,Af(u)+k).
\end{aligned}
$$

| Parameter | Effect on the graph |
|---|---|
| $B$ | Horizontal scale $1/\lvert B\rvert$; reflection about the vertical axis before translation if $B<0$. |
| $h$ | Horizontal translation by $h$. |
| $A$ | Vertical scale $\lvert A\rvert$; reflection about the horizontal axis before translation if $A<0$. |
| $k$ | Vertical translation by $k$. |

::::{admonition} Interactive — Transforming graphs
:class: interactive

Compare the reference curve $f(u)$ with its transformed version. Adjust $A,B,h,k$ independently. Both curves use the same fixed axes so a translation or scale change remains visible.

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/function-transform.html" title="Explore translations, reflections and scaling of function graphs" loading="lazy"></iframe>
<p><a href="../../_static/interactives/function-transform.html">Open the interactive separately</a>.</p>
```

For example, with $f(u)=u^2$, $A=-1$, $B=2$, $h=1$, and $k=3$, the transformed curve $y=-4(x-1)^2+3$ has vertex $(1,3)$ and opens downward.
::::

A function on a domain symmetric about zero is **even** if $f(-x)=f(x)$ (reflection about the vertical axis), and **odd** if $f(-x)=-f(x)$ (half-turn about the origin). For instance, $x^2$ is even and $x^3$ is odd. Neither condition holds for $x+1$.

## Average rate of change

A graph can rise unevenly between two measurements. The straight line through the endpoints gives the constant rate that would produce the same net change. For the cart above, a line from $0$ to $2T$ includes both the initial acceleration and the subsequent coast.

The slope of the secant line joining $(a,f(a))$ and $(b,f(b))$ for $a\ne b$ is

$$
m=\frac{f(b)-f(a)}{b-a}.
$$

For physical quantities this has units of output per input, for example metres per second for average velocity. For a nonlinear function the slope generally depends on the interval. If $x(t)=ct^2$, the average velocity between $t$ and $t+h$ ($h\ne0$) is $c(2t+h)$. The passage from a finite interval to instantaneous change is the central idea of differential calculus.

For a nonzero increment $h$, the average rate between $x$ and $x+h$ is the difference quotient $(f(x+h)-f(x))/h$, provided both inputs lie in the domain. For $f(x)=x^2$, expanding and canceling gives $2x+h$. The limiting behavior as $h$ approaches zero will be developed in the calculus chapters.

## Practice problems

::::{admonition} Practice problem 1 — Zeros of a denominator
:class: exercise practice

Find the domain of $f(x)=1/(x^2-16)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the denominator as $(x-4)(x+4)$. Either factor can make the quotient undefined, so remove both roots. The domain is $\mathbb R\setminus\{-4,4\}$.
```
::::

::::{admonition} Practice problem 2 — A shifted square root
:class: exercise practice

Find the domain and range of $g(x)=\sqrt{x+1}-2$.

```{dropdown} Solution
:class-container: etamu-dropdown

The square root requires $x+1\ge0$, giving the domain $[-1,\infty)$. Its smallest value is zero at $x=-1$. Subtracting two moves that minimum to $-2$ and leaves the function unbounded above, so the range is $[-2,\infty)$.
```
::::

::::{admonition} Practice problem 3 — Order of operations
:class: exercise practice

If $f(x)=2x+1$ and $g(x)=x^2$, compute both compositions.

```{dropdown} Solution
:class-container: etamu-dropdown

For $f\circ g$, square first and then double and add one, giving $2x^2+1$. For $g\circ f$, the entire output of $f$ gets squared. This gives $(2x+1)^2=4x^2+4x+1$.
```
::::

::::{admonition} Practice problem 4 — Domain of a composition
:class: exercise practice

For $f(x)=1/x$ and $g(x)=x-3$, determine the domain of $f\circ g$.

```{dropdown} Solution
:class-container: etamu-dropdown

The inner function accepts every real input. Its output becomes the denominator in $f(g(x))=1/(x-3)$. Exclude the input that makes $x-3=0$, leaving $(-\infty,3)\cup(3,\infty)$.
```
::::

::::{admonition} Practice problem 5 — Undoing a linear rule
:class: exercise practice

Find the inverse of $f(x)=3x-4$ over the reals.

```{dropdown} Solution
:class-container: etamu-dropdown

Write $y=3x-4$. Undo the subtraction first by adding four, then divide by three. Since $x=(y+4)/3$, the inverse is $f^{-1}(x)=(x+4)/3$.
```
::::

::::{admonition} Practice problem 6 — Choosing an inverse branch
:class: exercise practice

Explain why $f(x)=|x|$ has no inverse over the entire real line. Give one restriction that makes it invertible.

```{dropdown} Solution
:class-container: etamu-dropdown

Both $1$ and $-1$ produce the output $1$, so that output cannot identify a unique input. Restricting the domain to $[0,\infty)$ gives $f(x)=x$ there, with inverse $f^{-1}(x)=x$ for $x\ge0$.
```
::::

::::{admonition} Practice problem 7 — Locating a vertex
:class: exercise practice

Describe the transformations and vertex of $y=2(x+3)^2-1$.

```{dropdown} Solution
:class-container: etamu-dropdown

The square is smallest when $x+3=0$. The graph of $x^2$ shifts left three units, stretches vertically by a factor of two and moves down one unit. Its vertex is $(-3,-1)$.
```
::::

::::{admonition} Practice problem 8 — Testing symmetry
:class: exercise practice

Determine whether $x^4-3x^2$, $x^5+x$, and $x^2+x$ are even, odd, or neither.

```{dropdown} Solution
:class-container: etamu-dropdown

Replace $x$ by $-x$. The even powers in the first polynomial leave it unchanged, so it is even. Both terms in the second reverse sign, so it is odd. The third becomes $x^2-x$, which is neither the original nor its negative.
```
::::

::::{admonition} Practice problem 9 — Average velocity
:class: exercise practice

A particle has $x(t)=ct^2$ with $c=2\,\mathrm{m\,s^{-2}}$. Find the average velocity from $t=1\,\mathrm s$ to $t=3\,\mathrm s$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use displacement divided by elapsed time. The positions are $2\,\mathrm m$ and $18\,\mathrm m$, so the average velocity is $(18-2)\,\mathrm m/(2\,\mathrm s)=8\,\mathrm{m\,s^{-1}}$.
```
::::

::::{admonition} Practice problem 10 — A cart that coasts
:class: exercise practice

For the cart's piecewise velocity above, express the average rate of change of $v$ between $0$ and $2T$, assuming $T>0$.

```{dropdown} Solution
:class-container: etamu-dropdown

The cart gains speed only up to $T$, so $v(2T)=aT$ while $v(0)=0$. Divide the change by the full elapsed time, including the coast. The average acceleration is $aT/(2T)=a/2$.
```
::::
