(limits-continuity)=
## Continuity

Limits describe nearby behavior; continuity connects that behavior to the value of the function itself. This connection is particularly useful when joining mathematical models at a boundary or deciding whether a physical quantity passes through an intermediate value.

(limits-continuity-point)=
### Continuity at a point and on intervals

#### The three conditions

For a function defined on an interval around $a$, continuity at $a$ requires all three conditions:

:::{admonition} Continuity at a point
:class: definition

1. $f(a)$ is defined.
2. $\displaystyle\lim_{x\to a}f(x)$ exists as a finite real number.
3. $\displaystyle\lim_{x\to a}f(x)=f(a)$.

:::

The second condition requires agreement of the two one-sided limits. The third compares that common value with the actual function value. A graph with a hole can satisfy the second condition even when the function value is missing or differs from the limit. The value at a single point does not determine the limit there.

#### One-sided and interval continuity

The one-sided continuity conditions are

$$
\begin{aligned}\text{Right:}\quad &\lim_{x\to a^+}f(x)=f(a),\\\text{Left:}\quad &\lim_{x\to a^-}f(x)=f(a).\end{aligned}
$$

In each case the value and the finite limit must exist. At an interior point of an interval both tests are required.

Continuity on an open interval means continuity at every point of that interval. On $[a,b]$, with $a<b$, require continuity at every interior point, right continuity at $a$, and left continuity at $b$. For half-open intervals apply the corresponding test only at the included endpoint. For example, $\sqrt{x}$ is continuous on $[0,\infty)$: its right limit at zero is zero, and no negative inputs belong to its real domain. More generally continuity on a domain uses approaches restricted to that domain; isolated domain points are continuous in this relative-domain sense.

#### Continuity does not require smoothness

A corner does not by itself violate continuity. For $f(x)=|x|$, both one-sided limits at zero equal $f(0)=0$. However, the difference quotient at zero has distinct one-sided limits:

$$
\begin{aligned}\lim_{h\to0^-}\frac{|h|}{h}&=-1,\\\lim_{h\to0^+}\frac{|h|}{h}&=1.\end{aligned}
$$

Thus the derivative at zero does not exist. Differentiability requires more than continuity; derivative rules will be developed in the next chapter.

:::{admonition} Example — Matching a piecewise function
:class: example

Find the constant $c$ for which

$$
f(x)=\begin{cases}x^2+c,&x<2,\\3x-1,&x\ge2\end{cases}
$$

is continuous at $x=2$.

Evaluate the one-sided limits and the assigned value:

$$
\begin{aligned}\lim_{x\to2^-}f(x)&=4+c,\\\lim_{x\to2^+}f(x)&=f(2)=5.\end{aligned}
$$

Matching these values gives

$$
4+c=5\qquad\Longrightarrow\qquad c=1.
$$

With this choice the three continuity conditions hold at the joining point. Each polynomial branch is continuous in its interior, so the function is continuous on the entire real line.
:::


:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-piecewise-continuity.png
:alt: Two piecewise linear graphs compare equal and unequal one-sided limits at zero.
:width: 560px

For the separate model $f(x)=x+2$ for $x<0$ and $f(x)=x+2+c$ for $x\ge0$, compare matching and mismatched one-sided values at zero.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-piecewise-continuity.html" title="Adjust the right branch offset to test continuity" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-piecewise-continuity.html">Open separately: Adjust the right branch offset to test continuity</a>.</p>
```
::::
:::::

(limits-discontinuities)=
### Classification of discontinuities

#### Finite limiting behavior

A removable discontinuity occurs when the two-sided limit exists and is finite, but the function value is missing or different. Defining or replacing the value at that point with the limit gives a continuous extension there. A jump occurs when both one-sided limits exist and are finite but differ. Changing the value at the joining point cannot eliminate the jump because it does not change either limit.

#### Unbounded and oscillatory behavior

An infinite discontinuity occurs when at least one one-sided limit is positive or negative infinity. Such a point is a vertical asymptote, as discussed in {ref}`limits-vertical-asymptotes`. For oscillatory behavior, the function can repeatedly visit separated values arbitrarily close to the point, preventing a finite or signed infinite limit. For instance, consider the positive sequences

$$
\begin{aligned}x_n&=\frac{1}{\pi/2+2\pi n},\\y_n&=\frac{1}{3\pi/2+2\pi n}.\end{aligned}
$$

Both approach zero as $n\to\infty$, but

$$
\begin{aligned}\sin(1/x_n)&=1,\\\sin(1/y_n)&=-1.\end{aligned}
$$

Hence even the right limit of $\sin(1/x)$ fails to exist. Oscillation alone is not sufficient for discontinuity: $x\sin(1/x)$ has limit zero by the Squeeze Theorem.

| Type | Nearby behavior | Can a single value repair it? |
|---|---|---|
| Removable | Common finite limit, missing or mismatched value | Yes |
| Jump | Distinct finite one-sided limits | No |
| Infinite | At least one signed infinite one-sided limit | No |
| Oscillatory | Persistent oscillation prevents a limit | No |

These categories describe common behaviors, not an exhaustive mutually exclusive classification of all possible functions. At excluded points, the terminology describes the singularity or failure of continuous extension; strictly, continuity of a function is tested at points in its domain. At a domain endpoint use the available one-sided limit.

:::{admonition} Example — Classifying holes, poles and jumps
:class: example

Consider

$$
R(x)=\frac{(x-1)(x+2)}{(x-1)(x-3)},\qquad
J(x)=\begin{cases}x,&x<0,\\x+2,&x\ge0.\end{cases}
$$

The original domain of $R$ excludes $1$ and $3$. For other inputs, cancellation gives $(x+2)/(x-3)$. At $1$ the limit is $-3/2$, so the excluded point is removable by assigning that value. At $3$ the numerator approaches $5$ while the denominator approaches zero with opposite signs. The one-sided limits are

$$
\begin{aligned}\lim_{x\to3^-}R(x)&=-\infty,\\\lim_{x\to3^+}R(x)&=+\infty.\end{aligned}
$$

This is an infinite discontinuity, not a hole.

For $J$, compare the one-sided limits:

$$
\begin{aligned}\lim_{x\to0^-}J(x)&=0,\\\lim_{x\to0^+}J(x)&=J(0)=2.\end{aligned}
$$

The unequal finite limits establish a jump. No reassignment of $J(0)$ can make the function continuous there.
:::


:::{figure} ../_static/figures/limits-discontinuities.png
:alt: Four types of discontinuity: removable, jump, infinite and oscillatory.
:width: 560px

Four types of discontinuity: removable, jump, infinite and oscillatory.
:::

(limits-continuity-laws)=
### Continuity laws

Continuity is preserved by many familiar operations. Instead of testing all three conditions separately for every expression, identify its component functions and check that the operations are defined at the input of interest. These results follow from {ref}`limits-law-rules` by replacing each finite limiting value with the corresponding function value.

#### Algebraic combinations

Suppose $f$ and $g$ are continuous at $a$ on a common approach domain, and $c$ is a real constant. Sums, differences and scalar multiples are continuous there because

$$
\begin{aligned}
\lim_{x\to a}[f(x)\pm g(x)]&=f(a)\pm g(a),\\
\lim_{x\to a}cf(x)&=cf(a).
\end{aligned}
$$

Products and quotients obey the corresponding laws:

$$
\begin{aligned}
\lim_{x\to a}f(x)g(x)&=f(a)g(a),\\
\lim_{x\to a}\frac{f(x)}{g(x)}&=\frac{f(a)}{g(a)},\qquad g(a)\ne0.
\end{aligned}
$$

The nonzero denominator condition is essential. If it fails, the original quotient is undefined at that point, even if cancellation produces a continuous extension. Positive integer powers preserve continuity by repeated multiplication; negative integer powers require a nonzero base. Integer roots preserve continuity on their real domains: odd roots accept all real inputs, whereas even roots require nonnegative radicands, including at the target. All these statements apply to one-sided approaches on the appropriate common domain.

#### Composition of functions

If $g$ is continuous at $a$ and $f$ is continuous at $g(a)$, then the composition $f\circ g$ is continuous at $a$, provided the nearby inputs of $g$ map into the domain of $f$. In particular,

$$
\lim_{x\to a} f(g(x))=f(g(a)).
$$

The inner function approaches $g(a)$, and continuity of the outer function ensures that its output approaches $f(g(a))$. This remains true if the inner function equals $g(a)$ at some nearby inputs: the outer function is defined and continuous at that value. At a boundary of the outer domain, only approaches within that domain are needed. For instance, $\sqrt{x^2}=|x|$ is continuous at zero even though the square-root function is defined only for nonnegative real arguments.

#### Elementary functions and their domains

The algebraic laws establish polynomial and rational continuity. The geometric argument in {ref}`limits-trig-radians` establishes continuity of sine and cosine, and the quotient law extends this to the other trigonometric functions wherever their denominators are nonzero. Exponential and logarithmic functions are continuous on their natural real domains.  

**Exponential continuity.** Take $b>1$ and any tolerance $\epsilon>0$. Choose $\eta$ with

$$
0<\eta<\min(1,\epsilon).
$$

Monotonicity gives the implication

$$
\begin{gathered}
\log_b(1-\eta)<h<\log_b(1+\eta)\\
\Longrightarrow\quad 1-\eta<b^h<1+\eta.
\end{gathered}
$$

For fixed $\eta$, the input bounds strictly surround zero. Thus all sufficiently small increments satisfy $|b^h-1|<\epsilon$, proving the limit at zero without assuming logarithmic continuity. The addition law gives continuity at any real $a$:

$$
\begin{aligned}
\lim_{h\to0}b^{a+h}&=b^a\lim_{h\to0}b^h\\
&=b^a.
\end{aligned}
$$

For $0<b<1$, use $b^x=(1/b)^{-x}$; the base-one exponential is constant.

**Logarithmic continuity.** For $b>1$, $a>0$ and any $\epsilon>0$, take inputs satisfying

$$
ab^{-\epsilon}<x<ab^\epsilon.
$$

Taking logarithms gives

$$
\begin{aligned}
\log_b a-\epsilon&<\log_b x<\log_b a+\epsilon,\\
|\log_b x-\log_b a|&<\epsilon.
\end{aligned}
$$

For fixed positive tolerance, the input bounds strictly surround $a$. Hence every sufficiently nearby input satisfies the output tolerance, proving continuity there. Bases between zero and one follow by change of base. These arguments use the inverse and monotonicity properties reviewed in {ref}`foundations-exponentials`.

| Family | Function | Real domain of continuity |
|---|---|---|
| Algebraic | Polynomial $P(x)$ | All real numbers |
| Algebraic | Rational $P(x)/Q(x)$ | $Q(x)\ne0$ |
| Algebraic | $\sqrt[n]{x}$, odd $n\ge3$ | All real numbers |
| Algebraic | $\sqrt[n]{x}$, even $n\ge2$ | $[0,\infty)$ |
| Trigonometric | $\sin x$, $\cos x$ | All real numbers |
| Trigonometric | $\tan x$, $\sec x$ | $\cos x\ne0$ |
| Trigonometric | $\cot x$, $\csc x$ | $\sin x\ne0$ |
| Exponential | $b^x$, $b>0$ | All real numbers |
| Logarithmic | $\log_b x$, $b>0$, $b\ne1$ | $(0,\infty)$ |

Inverse sine and inverse cosine are continuous on $[-1,1]$, and inverse tangent on the real line, using their usual restricted branches (see {ref}`trig-inverse`). These follow from the continuity and strict monotonicity of the corresponding restricted trigonometric functions: values on either side of an interior input bracket the target output, and inversion preserves the bracket (reversing its order for a decreasing function). At included endpoints use the available one-sided bracket.

For composite expressions, intersect all domain restrictions before applying the continuity laws. A missing input is not restored by algebraic simplification, and a piecewise definition still requires a separate matching test at its joins.

:::{admonition} Example — Domain and continuity of a composite function
:class: example

Determine the intervals of continuity of

$$
F(x)=\frac{\sqrt{x+2}}{\ln(x+3)}.
$$

The three domain restrictions are

$$
\begin{aligned}x+2\ge0&\implies x\ge-2,\\x+3>0&\implies x>-3,\\\ln(x+3)\ne0&\implies x\ne-2.\end{aligned}
$$

Their intersection is $x>-2$. Both components are continuous there by composition, and the denominator is nonzero. The quotient law therefore establishes continuity on $(-2,\infty)$.

Although the numerator is defined at $-2$, the quotient is not. The zero denominator prevents applying the quotient law there; no endpoint continuity claim follows from that law. The domain must be determined from the entire expression, not just its numerator.
:::

(limits-continuity-theorems)=
### Intermediate Value Theorem and Extreme Value Theorem

Continuity on an entire closed interval provides guarantees that continuity at a single point cannot. The following theorems are existence results: they establish that certain values are attained, without necessarily locating the inputs or establishing uniqueness. We state them here without proof; their general proofs rely on completeness of the real numbers (in particular, every nonempty set of real numbers bounded above has a least upper bound), not on a graph or a finite set of samples.

#### Intermediate Value Theorem

Suppose $f$ is continuous on $[a,b]$, with $a<b$. For every number $K$ between $f(a)$ and $f(b)$, there is at least one $c\in[a,b]$ such that

$$
f(c)=K.
$$

If $K$ lies strictly between the endpoint values, then $c\in(a,b)$. Continuity at the endpoints means right continuity at $a$ and left continuity at $b$. Intuitively, the function cannot pass from one side of the target value to the other without attaining it. It may attain the same value several times.

For root finding, set $K=0$. If the endpoint signs differ,

$$
f(a)f(b)<0,
$$

continuity guarantees at least one root in $(a,b)$. An endpoint value of zero already supplies a root. Equal endpoint signs do not rule out roots: $f(x)=x^2$ on $[-1,1]$ has a root at zero. Opposite signs do not guarantee uniqueness: $f(x)=x^3-x$ on $[-2,2]$ has three roots, $-1,0,1$. Strict monotonicity throughout a bracket is one sufficient additional condition for uniqueness.

#### Root bracketing and bisection

Bisection converts the existence guarantee into a systematic numerical method. Begin with a continuous function and a sign-changing bracket $[a,b]$, an interval whose endpoint function values have opposite signs. Bisection means repeatedly dividing this interval in half. Compute its midpoint:

$$
m=\frac{a+b}{2}.
$$

If $f(m)=0$, stop. Otherwise retain the half whose endpoints have opposite signs. The IVT applies again to that smaller closed interval.

After $n$ successful halvings the retained bracket has width $(b-a)/2^n$. Its midpoint $m_n$ is within half that width of at least one root $c$ in the bracket:

$$
\lvert m_n-c\rvert\le\frac{b-a}{2^{n+1}}.
$$

For an input tolerance $\epsilon>0$, choose a nonnegative integer $n$ satisfying

$$
\frac{b-a}{2^{n+1}}\le\epsilon.
$$

This bounds input error, not the residual $\lvert f(m_n)\rvert$. A small residual alone need not imply a small input error. The guarantee assumes exact signs and continuity; in floating-point computation, rounding can make a sign uncertain or a midpoint indistinguishable from an endpoint. Numerical samples alone cannot certify continuity or uniqueness.

:::{admonition} Example — Bracketing a root by bisection
:class: example

Locate a positive solution of $x^3=2$ to within $0.125$ using bisection. Define $f(x)=x^3-2$. This polynomial is continuous on $[1,2]$, and $f(1)=-1$, $f(2)=6$. The IVT guarantees a root in $(1,2)$.

| Trial midpoint | Exact function value | Retained bracket |
|---:|---:|---|
| $3/2$ | $11/8$ | $[1,3/2]$ |
| $5/4$ | $-3/64$ | $[5/4,3/2]$ |

After two halvings,

$$
\begin{aligned}m_2&=11/8=1.375,\\E_{\max}&=1/8=0.125.\end{aligned}
$$

Thus this midpoint satisfies the requested tolerance. The IVT guarantees existence; uniqueness follows separately because the cube function is strictly increasing on positive inputs. Indeed, for $0<u<v$,

$$
\begin{aligned}v^3-u^3&=(v-u)(v^2+uv+u^2)\\&>0.\end{aligned}
$$
:::


:::::{tab-set}
::::{tab-item} Figure
:::{figure} ../_static/figures/limits-bisection.png
:alt: A sign-changing bracket for the cubic after two halvings.
:width: 560px

A sign-changing bracket for the cubic after two halvings.
:::
::::
::::{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-bisection.html" title="Explore root bracketing by bisection" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-bisection.html">Open separately: Explore root bracketing by bisection</a>.</p>
```
::::
:::::

#### Extreme Value Theorem

If $f$ is continuous on a nonempty closed, bounded interval $[a,b]$, then there exist $p,q\in[a,b]$ such that

$$
f(p)\le f(x)\le f(q),\qquad x\in[a,b].
$$

The values $f(p)$ and $f(q)$ are the absolute minimum and maximum, respectively. They must be attained, not merely approached. The theorem does not identify their locations, require them to be interior points, or imply that they are unique. For example, $x^2$ on $[-1,1]$ attains its minimum zero at zero and its maximum one at both endpoints. No differentiation is needed to verify these bounds.

#### Why the hypotheses matter

| Missing hypothesis | Counterexample | Failed guarantee |
|---|---|---|
| Continuity for IVT | $f(x)=-1$ for $x<0$ and $f(x)=1$ for $x\ge0$, on $[-1,1]$ | Opposite endpoint signs but no root |
| Continuity for EVT | $f(x)=x$ for $0\le x<1$ and $f(1)=0$, on $[0,1]$ | No attained maximum |
| Closed interval for EVT | $f(x)=x$ on $(0,1)$ | Neither endpoint bound is attained |
| Bounded interval for EVT | $f(x)=x$ on $[0,\infty)$ | No maximum |

These examples show why the hypotheses cannot simply be dropped from the general guarantees. A function that fails a hypothesis may still attain intermediate values or extrema; the theorem simply cannot establish that conclusion under those conditions. In physical modeling, first check that the chosen interval belongs to the model's domain and that any transitions preserve continuity before invoking either theorem.

(limits-continuity-physics)=
### Physical applications

#### Matching piecewise trajectories

Physical models often use different equations before and after an event. For a position coordinate $x(t)$ with a transition at time $t_c$, continuity requires

$$
\lim_{t\to t_c^-}x(t)=x(t_c)=\lim_{t\to t_c^+}x(t).
$$

This matching condition prevents an instantaneous change of position. It does not require the slopes of the two trajectory segments to agree. For constant-velocity segments, the slope is the supplied velocity, as follows directly from the displacement divided by elapsed time. An idealized collision can therefore have continuous position and unequal one-sided velocities. A real collision takes a finite time; the abrupt velocity change approximates that short interval. At the idealized corner there is no single instantaneous velocity obtained from a two-sided displacement-to-time limit.

:::{admonition} Example — Matching a trajectory at a collision
:class: example

A cart moves along a straight track with constant velocity $u$ until it strikes a bumper at time $t_c$. After the collision its constant velocity is $w$. Model its position by

$$
x(t)=\begin{cases}
x_0+ut,&0\le t<t_c,\\
C+w(t-t_c),&t_c\le t\le T,
\end{cases}
$$

where $0<t_c<T$. Determine $C$ so that position is continuous, and find the position at the end of the observation. Does velocity also match?

The left limit is $x_0+ut_c$; the right limit and the assigned position are both $C$. Matching gives

$$
\begin{align}
C&=x_0+ut_c,\\
x(T)&=x_0+ut_c+w(T-t_c).
\end{align}
$$

Each velocity multiplied by a time has units of length, so all terms in the position equation have consistent dimensions. For any sufficiently small nonzero time increment $h$, the displacement ratio at the join is

$$
\frac{x(t_c+h)-x(t_c)}{h}=\begin{cases}u,&h<0,\\w,&h>0.\end{cases}
$$

Thus the two one-sided velocity limits agree only if $u=w$. This conclusion uses the exact linear segments, not derivative rules.

Now substitute the supplied parameters:

$$
\begin{aligned}x_0&=1.00\,\mathrm{m},\\u&=2.00\,\mathrm{m/s},\\w&=-1.00\,\mathrm{m/s},\\t_c&=3.00\,\mathrm{s},\\T&=5.00\,\mathrm{s}.\end{aligned}
$$

The resulting positions are:

$$
\begin{align}
C&=7.00\,\mathrm{m},\\
x(T)&=5.00\,\mathrm{m}.
\end{align}
$$

The cart reverses direction at the bumper without a jump in position. Its velocity changes from $+2.00\,\mathrm{m/s}$ to $-1.00\,\mathrm{m/s}$ in the idealized model. The position is continuous but has a corner at the collision.
:::

#### Physical model transitions

Matching conditions depend on the quantity being modeled. For example, a spring with slack length $L$ and stiffness $k>0$ can be modeled by the tension magnitude

$$
F(\ell)=\begin{cases}0,&0\le\ell\le L,\\k(\ell-L),&\ell>L.\end{cases}
$$

Here $\ell$ is the length of the spring, and $k$ has units of force per length. Both branches approach zero at $L$, matching the assigned tension. This idealized tension is continuous, even though its slope changes at the onset of stretching. The model assumes a linear tensile response and does not describe compression, failure or nonlinear stretching. Other quantities, such as a switched applied force, may have a jump in an idealized model. Continuity must be checked for each quantity and transition rather than assumed from the physical setting.

#### Existence guarantees in physical models

The Intermediate Value Theorem applies to the cart trajectory above on $[0,t_c]$. For any target position $X$ strictly between $x_0$ and $C$, there is a time in $(0,t_c)$ at which $x(t)=X$. The theorem guarantees a crossing, not a unique crossing over the entire observation: a returning cart may pass the same location again. For numerical root bracketing use the continuous residual $x(t)-X$, which has units of length, and specify a time tolerance for the bracket, not a length tolerance.

The Extreme Value Theorem applies on the entire closed observation interval $[0,T]$ because the position branches are continuous and match at $t_c$. It guarantees attained maximum and minimum positions. For $u>0$ and $w<0$, the first segment increases and the second decreases, so the extrema are

$$
\begin{aligned}x_{\max}&=C,\\x_{\min}&=\min\{x_0,x(T)\}.\end{aligned}
$$

For the example these are $7.00\,\mathrm{m}$ and $1.00\,\mathrm{m}$, respectively. These locations follow from the supplied linear models, not from the theorem alone.

Neither theorem certifies that a model accurately describes an experiment. Their guarantees apply only on intervals where the mathematical hypotheses hold and the model is being used within its intended physical domain.

(limits-continuity-practice)=
### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Matching a value:** Let $f(x)=(x^2-4)/(x-2)$ for $x\ne2$ and $f(2)=k$. Find $k$ for continuity.

```{dropdown} Solution 1
:class-container: etamu-dropdown

For $x\ne2$, cancellation gives

$$
\begin{aligned}f(x)&=\frac{(x-2)(x+2)}{x-2}=x+2,\\\lim_{x\to2}f(x)&=4.\end{aligned}
$$

Assigning $k=4$ restores continuity.
```

**2. Composite domain:** Determine the intervals of continuity of $g(x)=\sqrt{4-x^2}/(x-1)$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

The radicand and denominator impose

$$
\begin{aligned}4-x^2\ge0&\implies -2\le x\le2,\\x-1\ne0&\implies x\ne1.\end{aligned}
$$

The continuity laws therefore give $[-2,1)$ and $(1,2]$, with one-sided continuity at the outer endpoints.
```

**3. Existence and accuracy:** Show that $x^2-3$ has a root in $[1,2]$. How many bisection halvings guarantee a midpoint error no greater than $0.01$?

```{dropdown} Solution 3
:class-container: etamu-dropdown

The polynomial is continuous and its endpoint values are $-2$ and $1$, so IVT guarantees a root. After $n$ halvings the midpoint error is at most $2^{-n-1}$. Compare the bounds:

$$
\begin{aligned}n=5:\quad E_{\max}&=1/64>0.01,\\n=6:\quad E_{\max}&=1/128<0.01.\end{aligned}
$$

Thus six suffice. Strict increase on positive inputs establishes uniqueness separately.
```

**4. Physical matching:** A cart has position $x_0+ut$ before time $t_c$ and $A+wt$ afterward. Find $A$ for continuity. Use $x_0=2.00\,\mathrm{m}$, $u=3.00\,\mathrm{m/s}$, $w=1.00\,\mathrm{m/s}$ and $t_c=4.00\,\mathrm{s}$.

```{dropdown} Solution 4
:class-container: etamu-dropdown

Matching gives

$$
\begin{aligned}x_0+ut_c&=A+wt_c,\\A&=x_0+(u-w)t_c.\end{aligned}
$$

Each term has units of length. Substitution gives $A=10.0\,\mathrm{m}$ and the join position is $14.0\,\mathrm{m}$. The slopes differ, so the position is continuous but not smooth at the join.
```
::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Endpoint:** Is $\sqrt{x}$ continuous on $[0,4]$? Explain the test at zero.

**2. Removable:** Find the value at $x=3$ that continuously extends $(x^2-9)/(x-3)$.

**3. Jump:** Classify the discontinuity at zero of $f(x)=-2$ for $x<0$ and $f(x)=3$ otherwise.

**4. Infinite:** Classify the behavior of $1/(x-2)^2$ at $x=2$.

**5. Oscillation:** Can assigning a value at zero make $\cos(1/x)$ continuous there?

**6. Domain:** Find the intervals of continuity of $\ln(x-1)/(x-4)$.

**7. IVT:** Does continuity of $x^2-2$ on $[1,2]$ guarantee a root? Does IVT alone guarantee uniqueness?

**8. Bisection:** Starting with a sign-changing bracket of width 4, how many halvings guarantee a midpoint error at most $1/32$?

**9. EVT:** Find the absolute extrema of $x^2$ on $[-2,1]$ and explain why EVT applies.

**10. Physical transition:** A slack spring has $L=0.50\,\mathrm{m}$ and $k=80\,\mathrm{N/m}$. Find its tension at the transition and at $\ell=0.65\,\mathrm{m}$. Is tension continuous at $L$?

```{dropdown} Answers
:class-container: etamu-dropdown

1. Yes; the right limit at zero equals zero.
2. $6$.
3. Jump; left limit $-2$, right limit $3$.
4. Infinite discontinuity; both sides approach $+\infty$.
5. No; persistent oscillation prevents a limit.
6. $(1,4)$ and $(4,\infty)$.
7. Yes; opposite endpoint signs. IVT alone does not establish uniqueness.
8. Six halvings.
9. Minimum 0 at zero; maximum 4 at $-2$. The polynomial is continuous on a closed bounded interval.
10. $0\,\mathrm{N}$ and $12\,\mathrm{N}$; yes, both one-sided limits equal zero.
```
::::
