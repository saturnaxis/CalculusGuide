(foundations-functions)=
# Functions and their graphs

A function describes how one quantity depends on another. Position may depend on time, force on separation, or temperature on distance. An algebraic formula is one way to describe such a relationship; a table, a graph, and a piecewise rule are other ways.

## Domain, range, and graph

:::{admonition} Definition — Function
:class: definition

A function $f:D\to C$ assigns exactly one output $f(x)\in C$ to every input $x\in D$. The set $D$ is the domain, $C$ the codomain, and $f(D)$ the range. The graph of a real-valued function of a real variable is the set of points $(x,f(x))$ with $x\in D$.
:::

If only a formula is given, its natural real domain consists of all inputs for which the formula is real and defined. Physical constraints can restrict this further. A graph represents a single-valued function of $x$ if every vertical line intersects it at most once; this is the vertical-line test.

:::{admonition} Example — Domain and range
:class: example

For $f(x)=\sqrt{4-x}$, the radicand requires $x\le4$. The domain is $(-\infty,4]$ and the range is $[0,\infty)$. The equation $f(x)=y$ can be inverted algebraically to $x=4-y^2$ for $y\ge0$; every nonnegative $y$ is attained.
:::

A function may have different formulas on different parts of its domain. For example, a cart starts at rest, accelerates with constant acceleration $a>0$ until time $T$, and then travels at constant speed:

$$
v(t)=\begin{cases}
at,&0\le t\le T,\\
aT,&t>T.
\end{cases}
$$

The domain is $[0,\infty)$ and range $[0,aT]$. Both formulas agree at the joining time. Not every piecewise function has this property.

## Operations and composition

On the intersection of their domains, two functions can be added, subtracted, and multiplied. The quotient $f/g$ additionally excludes points where $g(x)=0$. Composition is a different operation:

$$
(f\circ g)(x)=f(g(x)).
$$

The input must belong to the domain of $g$ and its output must belong to the domain of $f$.

:::{admonition} Example — Composition
:class: example

Let $f(u)=\sqrt u$ and $g(x)=x^2-9$. Then

$$
(f\circ g)(x)=\sqrt{x^2-9},
$$

whose domain is $(-\infty,-3]\cup[3,\infty)$. In the opposite order,

$$
(g\circ f)(x)=(\sqrt x)^2-9=x-9,\qquad x\ge0.
$$

Composition generally does not commute. Domain restrictions from the original inner function remain after simplifying.
:::

## Inverse functions

A function is one-to-one (injective) if $f(x_1)=f(x_2)$ implies $x_1=x_2$. An inverse $f^{-1}:f(D)\to D$ exists exactly when $f$ is one-to-one. It obeys

$$
f^{-1}(f(x))=x\quad (x\in D),\qquad
f(f^{-1}(y))=y\quad (y\in f(D)).
$$

The graph of the inverse reflects the graph of $f$ across $y=x$. The notation $f^{-1}$ does not denote $1/f$. A non-injective function can sometimes be made invertible by restricting its domain: $x^2$ on $[0,\infty)$ has inverse $\sqrt{x}$; on $(-\infty,0]$ its inverse is $-\sqrt{x}$.

:::{admonition} Example — Inverting a calibration
:class: example

A sensor calibrated by $V=V_0+ST$, with nonzero sensitivity $S$, relates voltage to temperature. The inverse is

$$
T(V)=\frac{V-V_0}{S}.
$$

For $V_0=0.50\,\mathrm V$, $S=0.020\,\mathrm{V\,K^{-1}}$ and $V=1.10\,\mathrm V$, $T=30\,\mathrm K$. The inverse is used only within the physical calibration range.
:::

## Graph transformations and symmetry

The graph of

$$
y=A f(B(x-h))+k
$$

with $A,B\ne0$ can be obtained from $f$ by horizontal scaling by $1/|B|$ and reflection if $B<0$, translation by $h$, vertical scaling by $|A|$ and reflection if $A<0$, and vertical translation by $k$. A point $(u,f(u))$ maps to $(h+u/B,Af(u)+k)$.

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

The slope of the secant line joining $(a,f(a))$ and $(b,f(b))$ for $a\ne b$ is

$$
m=\frac{f(b)-f(a)}{b-a}.
$$

For physical quantities this has units of output per input, for example metres per second for average velocity. For a nonlinear function the slope generally depends on the interval. If $x(t)=ct^2$, the average velocity between $t$ and $t+h$ ($h\ne0$) is $c(2t+h)$. The passage from a finite interval to instantaneous change is the central idea of differential calculus.

## Practice problems

:::{admonition} Exercises
:class: exercise

1. Find the domain of $f(x)=1/(x^2-16)$.
2. Find the domain and range of $g(x)=\sqrt{x+1}-2$.
3. If $f(x)=2x+1$ and $g(x)=x^2$, compute both compositions.
4. For $f(x)=1/x$ and $g(x)=x-3$, determine the domain of $f\circ g$.
5. Find the inverse of $f(x)=3x-4$ over the reals.
6. Explain why $f(x)=|x|$ has no inverse over the entire real line. Give one restriction that makes it invertible.
7. Describe the transformations and vertex of $y=2(x+3)^2-1$.
8. Determine whether $x^4-3x^2$, $x^5+x$, and $x^2+x$ are even, odd, or neither.
9. A particle has $x(t)=ct^2$ with $c=2\,\mathrm{m\,s^{-2}}$. Find the average velocity from $t=1\,\mathrm s$ to $t=3\,\mathrm s$.
10. For the cart's piecewise velocity above, express the average rate of change of $v$ between $0$ and $2T$, assuming $T>0$.
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $\mathbb R\setminus\{-4,4\}$.
2. Domain $[-1,\infty)$, range $[-2,\infty)$.
3. $(f\circ g)(x)=2x^2+1$; $(g\circ f)(x)=(2x+1)^2$.
4. $x\ne3$.
5. $f^{-1}(x)=(x+4)/3$.
6. $f(1)=f(-1)=1$. Restrict to $[0,\infty)$, with inverse $f^{-1}(x)=x$ for $x\ge0$.
7. Shift left 3, stretch vertically by 2, shift down 1; vertex $(-3,-1)$.
8. Even; odd; neither.
9. $[c(3\,\mathrm s)^2-c(1\,\mathrm s)^2]/(2\,\mathrm s)=8\,\mathrm{m\,s^{-1}}$.
10. $(aT-0)/(2T)=a/2$.
```
