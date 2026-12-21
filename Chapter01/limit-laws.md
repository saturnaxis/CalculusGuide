(limits-laws)=
## Limit Laws and Analytical Methods

Graphs and numerical tables help identify a possible limit, but analytical methods establish its value using known properties of functions. Rather than sample increasingly close inputs, we can combine simpler limits or rewrite an expression into a form whose limiting behavior is known. The algebraic methods reviewed in {ref}`algebraic methods <foundations-algebra>` are especially useful here.

(limits-law-rules)=
### Limit laws

Suppose $\displaystyle\lim_{x\to a}f(x)=L$ and $\displaystyle\lim_{x\to a}g(x)=M$, where both limits are finite and the functions are defined on a common interval surrounding $a$, excluding the center point itself. The laws are grouped below by the type of operation.

#### Constant and identity laws

A constant remains unchanged as the input varies, while the identity function approaches the target input itself. For a constant $c$,

$$
\begin{aligned}
\lim_{x\to a}c&=c, &\lim_{x\to a}x&=a.
\end{aligned}
$$

#### Sum, difference and scalar multiple laws

Finite limits can be combined linearly. This allows each term of a sum or difference to be evaluated separately, including any constant coefficient.

$$
\begin{aligned}
\lim_{x\to a}[f(x)\pm g(x)]&=L\pm M,\\
\lim_{x\to a}[cf(x)]&=cL.
\end{aligned}
$$

#### Product and quotient laws

Multiplication combines finite limiting values directly. Division additionally requires a nonzero limiting denominator.

$$
\begin{aligned}
\lim_{x\to a}[f(x)g(x)]&=LM,\\
\lim_{x\to a}\frac{f(x)}{g(x)}&=\frac{L}{M},\qquad M\ne0.
\end{aligned}
$$

#### Power and root laws

Repeated multiplication gives the power law for positive integers $n$. Negative integer powers also obey this law provided $L\ne0$. For integer roots with $n\ge2$,

$$
\begin{aligned}
\lim_{x\to a}[f(x)]^n&=L^n,\\
\lim_{x\to a}\sqrt[n]{f(x)}&=\sqrt[n]{L}.
\end{aligned}
$$

For odd roots, negative inputs are permitted. For even roots, the radicand (the expression under the radical) must be nonnegative on the approach domain and $L\ge0$. At a domain endpoint, interpret these laws using the appropriate one-sided approach. The same algebraic laws apply to one-sided limits when both component limits are taken from the same side.

These rules express the fact that small deviations from finite limiting values remain small under the indicated operations. Division is different: a denominator approaching zero can amplify small deviations without bound. The nonzero denominator condition ensures that the denominator stays away from zero sufficiently close to the target. A sum or product may have a limit even when its individual terms do not.

```{admonition} Hypotheses and conclusions
:class: tip

A hypothesis is an assumption under which a theorem guarantees its conclusion. Sufficient conditions guarantee its conclusion; necessary conditions must hold whenever the conclusion holds. The hypotheses of a limit law are sufficient for that law to apply, but they need not be necessary for the resulting limit to exist. When a hypothesis fails, the corresponding law cannot establish the result or its nonexistence.
```

```{admonition} Example — Combining limit laws
:class: example

Evaluate $\displaystyle\lim_{x\to2}(3x^2-4x+5)$.

The identity and constant laws give the component limits. Applying the power, scalar multiple and sum laws yields

$$
\begin{aligned}
\lim_{x\to2}(3x^2-4x+5)&=3(2)^2-4(2)+5\\
&=9.
\end{aligned}
$$

Each operation combines finite limits, so no additional restriction is needed.
```

(limits-direct-substitution)=
### Direct substitution

A polynomial is a finite sum of constant multiples of nonnegative integer powers of its input, with the degree-zero term interpreted as a constant. The limit laws therefore imply that its limit at any real input equals its value there. A rational function is a quotient of polynomials, so the same conclusion holds whenever the denominator is nonzero at the target:

$$
\lim_{x\to a}P(x)=P(a),\qquad
\lim_{x\to a}\frac{P(x)}{Q(x)}=\frac{P(a)}{Q(a)},\quad Q(a)\ne0.
$$

This procedure is called **direct substitution**. It is justified by the structure of the expression, not merely by the existence of a function value. For instance, a piecewise function can have an assigned value that differs from its nearby behavior. If substitution produces a zero denominator, the quotient law does not apply and further analysis is needed. The general relationship between substitution and continuity is developed later in this chapter.

```{admonition} Example — A physical model
:class: example

A particle has momentum $p(t)=m(v_0+bt)$, with constant mass, initial velocity and constant acceleration given by

$$
\begin{aligned}
m&=2\,\mathrm{kg},&v_0&=3\,\mathrm{m/s},\\
b&=4\,\mathrm{m/s^2},&T&=2\,\mathrm{s}.
\end{aligned}
$$

Determine the limiting momentum as $t$ approaches $T$.

Since the expression is polynomial in time, direct substitution is justified:

$$
\lim_{t\to T}p(t)=m(v_0+bT).
$$

Substituting the numerical values last gives

$$
p(T)=(2\,\mathrm{kg})(3\,\mathrm{m/s}+8\,\mathrm{m/s})
=22\,\mathrm{kg\,m/s}.
$$

Both terms inside the parentheses have dimensions of velocity. The limiting momentum agrees with the momentum at the specified time because this model has no abrupt change there.
```

(limits-indeterminate-factoring)=
### Indeterminate forms and factoring

When both the numerator and denominator approach zero, direct substitution produces the symbolic form $0/0$. This is an **indeterminate form**, not a number or a conclusion about the limit. The quotient law cannot be used because its denominator hypothesis fails. The relative rates at which the numerator and denominator approach zero determine the behavior of the quotient.

For example, each of the following quotients has the form $0/0$ under substitution at zero, but their limiting behavior differs:

$$
\begin{aligned}
\lim_{x\to0}\frac{x^2}{x}&=0,\\
\lim_{x\to0}\frac{3x}{x}&=3,\\
\lim_{x\to0}\frac{x}{x^2}&\quad\text{does not exist as a two-sided limit}.
\end{aligned}
$$

For the last quotient, cancellation gives $1/x$ for $x\ne0$, whose left-hand and right-hand limits are unbounded with opposite signs. Thus even the existence of a finite limit cannot be inferred from the form alone.

#### Factoring and cancellation

If two functions agree at every input sufficiently close to $a$, except possibly at $a$ itself, their limits at $a$ agree whenever either limit exists. This is why algebraic simplification can resolve an indeterminate form: the limit depends on nearby values, not the value at the target.

For a rational expression whose numerator and denominator both vanish at $a$, the factor theorem guarantees that both polynomials contain the factor $(x-a)$. Cancel common factors only where they are nonzero, and then test the simplified expression again. More than one factor may need to be removed. If a denominator still approaches zero, further analysis is required.

```{admonition} Example — Removing a common factor
:class: example

Evaluate $\displaystyle\lim_{x\to3}\frac{x^2-9}{x-3}$.

Factor the numerator as a difference of squares:

$$
\frac{x^2-9}{x-3}=\frac{(x-3)(x+3)}{x-3}=x+3,\qquad x\ne3.
$$

Since the two expressions agree throughout an interval around 3, excluding 3 itself, direct substitution in the simplified expression gives

$$
\lim_{x\to3}\frac{x^2-9}{x-3}=\lim_{x\to3}(x+3)=6.
$$

The original function remains undefined at 3. Its graph has a hole at $(3,6)$; assigning the missing value 6 would produce a continuous extension, not change the domain of the original function. Such a hole is called a **removable discontinuity**. Continuity is examined more formally later in this chapter.
```

The same reasoning explains why a physical difference quotient can have a finite limit even when the time interval approaches zero. For a position model $s(t)=s_0+ut+\tfrac12 bt^2$, with constant acceleration $b$, the average velocity over a nonzero interval $h$ is

$$
\begin{aligned}
\frac{s(t+h)-s(t)}{h}
&=\frac{uh+bth+\tfrac12 bh^2}{h}\\
&=u+bt+\tfrac12 bh,\qquad h\ne0.
\end{aligned}
$$

Taking the limit gives

$$
\lim_{h\to0}\frac{s(t+h)-s(t)}{h}=u+bt.
$$

Every term in the simplified expression has dimensions of velocity. The cancellation does not define an average velocity over a zero-duration interval; it establishes the instantaneous velocity through the limiting behavior of nonzero intervals.

(limits-rationalization)=
### Rationalization and algebraic simplification

Factoring is not always immediately useful when an expression contains radicals or nested fractions. In these cases, an equivalent expression may reveal a common factor that is hidden in the original form. The goal is to simplify the expression throughout an interval around the target, excluding the target itself, not to assign a value at an excluded input.

#### Rationalization using conjugates

The conjugate of $A-B$ is $A+B$. Their product is the difference of squares,

$$
(A-B)(A+B)=A^2-B^2.
$$

When one term is a square root, this identity can remove the radical from a difference. Multiplying the numerator and denominator by the conjugate preserves the quotient wherever the original expression is defined and the conjugate is nonzero. For real square roots, the radicands must also remain nonnegative.

```{admonition} Example — Rationalizing a radical difference
:class: example

Evaluate $\displaystyle\lim_{x\to4}\frac{\sqrt{x}-2}{x-4}$.

Direct substitution produces $0/0$. Multiplying by the conjugate gives

$$
\begin{aligned}
\frac{\sqrt{x}-2}{x-4}
&=\frac{(\sqrt{x}-2)(\sqrt{x}+2)}{(x-4)(\sqrt{x}+2)}\\
&=\frac{x-4}{(x-4)(\sqrt{x}+2)}\\
&=\frac{1}{\sqrt{x}+2},\qquad x\ge0,\quad x\ne4.
\end{aligned}
$$

The simplified denominator approaches 4, so the quotient law applies:

$$
\lim_{x\to4}\frac{\sqrt{x}-2}{x-4}=\frac14.
$$

The original expression remains undefined at 4.
```

A physical example arises when a point moves transversely (perpendicular to the baseline) by a distance $h$ relative to a fixed baseline $R>0$. Its distance from the origin changes from $R$ to $\sqrt{R^2+h^2}$. The ratio of this distance change to the transverse displacement is

$$
\frac{\sqrt{R^2+h^2}-R}{h}
=\frac{h}{\sqrt{R^2+h^2}+R},\qquad h\ne0.
$$

The ratio is dimensionless and approaches zero as $h\to0$. Thus the distance change becomes negligible relative to the transverse displacement near the baseline. Rationalization also avoids subtracting nearly equal distances in numerical calculations.

#### Common denominators

A difference of fractions may conceal a factor that becomes apparent only after combining the terms. For example, with $a\ne0$,

$$
\begin{aligned}
\frac{1/x-1/a}{x-a}
&=\frac{a-x}{ax(x-a)}\\
&=-\frac{1}{ax},\qquad x\ne0,\quad x\ne a.
\end{aligned}
$$

Consequently,

$$
\lim_{x\to a}\frac{1/x-1/a}{x-a}=-\frac{1}{a^2}.
$$

Combining fractions does not remove the original domain restrictions. In particular, the assumption $a\ne0$ is essential because the original expression contains $1/a$.

#### When the numerator does not approach zero

A quotient with a nonzero finite numerator limit and a denominator approaching zero is not a $0/0$ indeterminate form. Its magnitude grows without bound wherever the quotient is defined sufficiently near the target. The sign of the denominator and numerator determines whether the quotient approaches positive infinity, negative infinity, or has no signed infinite limit. For instance,

$$
\begin{aligned}
\lim_{x\to2^-}\frac{3}{x-2}&=-\infty,\\
\lim_{x\to2^+}\frac{3}{x-2}&=+\infty.
\end{aligned}
$$

The two-sided limit does not exist. A denominator that approaches zero without changing sign can instead produce the same infinite behavior from both sides. Infinite limits are developed in Section 1.4. For now, distinguish a failed quotient-law hypothesis from a demonstrated limiting behavior, and check the domain and signs before drawing a conclusion.

(limits-method-selection)=
### Piecewise functions and method selection

#### Evaluating one-sided limits

A piecewise function assigns different expressions to different portions of its domain. At a boundary between branches, the expression used to evaluate the function at the boundary need not be the expression that determines either one-sided limit. Select the branch valid immediately to the left or right of the target, then apply the analytical methods to that branch. Away from a boundary, the same branch may determine both limits.

If both sides of the target are accessible in the domain, a finite two-sided limit exists precisely when both one-sided limits exist and agree:

$$
\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L
\quad\Longrightarrow\quad \lim_{x\to a}f(x)=L.
$$

At a domain endpoint, evaluate the accessible one-sided limit and identify the missing side explicitly. Do not infer a two-sided limit in the sense used in Section 1.1. The value assigned at the boundary does not enter either one-sided calculation.

```{admonition} Example — Matching two branches
:class: example

Determine the constant $k$ for which $f$ has a finite two-sided limit at $x=2$, where

$$
f(x)=\begin{cases}
x^2+k,&x<2,\\
3x-1,&x\ge2.
\end{cases}
$$

Each branch is a polynomial, so direct substitution into the corresponding branch gives

$$
\begin{aligned}
\lim_{x\to2^-}f(x)&=4+k,\\
\lim_{x\to2^+}f(x)&=5.
\end{aligned}
$$

Equating the results gives

$$
4+k=5\implies k=1.
$$

For this value, the two-sided limit is 5. For any other value of $k$, the one-sided limits disagree. Although $f(2)=5$ for every $k$, this assigned value alone does not establish the limit.
```

#### Physical switching models

Piecewise functions are useful when a physical model changes its governing rule at a specified time. For example, suppose a force applied along a fixed axis is modeled by

$$
F(t)=\begin{cases}
F_0,&t<t_s,\\
F_0+\Delta F,&t\ge t_s,
\end{cases}
$$

where $F_0$ and $\Delta F$ have units of force and $t_s$ is the switching time. Assuming the model is defined on both sides of $t_s$, the one-sided limits are

$$
\begin{aligned}
\lim_{t\to t_s^-}F(t)&=F_0,\\
\lim_{t\to t_s^+}F(t)&=F_0+\Delta F.
\end{aligned}
$$

If $\Delta F\ne0$, the two-sided force limit does not exist. For a particle of constant positive mass $m$ subject to this net force, Newton's second law gives one-sided acceleration limits $F_0/m$ and $(F_0+\Delta F)/m$. Their difference is $\Delta F/m$, with units of acceleration. An instantaneous switch is an idealization of a rapid transition; the limiting values describe the model, not necessarily the detailed behavior of a real switching mechanism.

#### Selecting an analytical method

Begin by identifying the target and the original domain. The following strategy organizes the methods introduced in this section. It is not a universal algorithm: some limits require additional results developed later in this chapter.

| Observation | Analytical strategy |
|---|---|
| Polynomial or rational expression with nonzero limiting denominator | Apply direct substitution. |
| Quotient yielding $0/0$ with polynomial factors | Factor and cancel common factors on the original domain. |
| Radical difference yielding $0/0$ | Multiply by an appropriate conjugate, where nonzero. |
| Nested fractions yielding $0/0$ | Combine fractions using a common denominator. |
| Nonzero finite numerator limit and denominator tending to zero | Examine the signs and one-sided unbounded behavior. |
| Piecewise boundary or domain endpoint | Evaluate each accessible one-sided limit using its valid expression. |

After rewriting an expression, check the hypotheses of the limit laws again. A simplification need only agree with the original function sufficiently close to the target on its approach domain; it does not have to assign the same value at the target itself. If an indeterminate form remains, further analysis is needed rather than a conclusion that the limit does not exist. Graphs and numerical tables can help check the plausibility of an analytical result but do not replace its justification.

(limits-laws-practice)=
### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Repeated factors**

Evaluate $\displaystyle\lim_{x\to2}\frac{x^2-4x+4}{x^2-4}$ and identify the excluded inputs.

```{dropdown} Solution 1
:class-container: etamu-dropdown

The original denominator excludes $x=\pm2$. Factoring gives

$$
\frac{(x-2)^2}{(x-2)(x+2)}=\frac{x-2}{x+2},\qquad x\ne\pm2.
$$

The simplified denominator approaches 4, so the limit is 0. Cancellation does not restore either excluded input.
```

**2. Radical difference**

Evaluate $\displaystyle\lim_{x\to0}\frac{\sqrt{9+x}-3}{x}$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Substitution gives $0/0$. Multiply by the conjugate to obtain

$$
\frac{\sqrt{9+x}-3}{x}=\frac{1}{\sqrt{9+x}+3},\qquad x\ge-9,\quad x\ne0.
$$

The denominator approaches 6; the limit is $1/6$.
```

**3. Common denominator in a physical model**

A charge obeys $q(t)=A/t$ for $t>0$, where $A=12\,\mathrm{C\,s}$. Find the limiting average rate of change of charge at $T=2\,\mathrm{s}$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

For $h\ne0$ and $T+h>0$, combine the fractions before taking the limit:

$$
\begin{aligned}
\frac{q(T+h)-q(T)}{h}&=\frac{A[T-(T+h)]}{hT(T+h)}\\
&=-\frac{A}{T(T+h)}.
\end{aligned}
$$

The limiting rate is $-A/T^2=-3\,\mathrm{C/s}$. The negative sign indicates decreasing charge.
```

**4. Branch matching after cancellation**

Find $k$ so that the two-sided limit at 1 exists for

$$
f(x)=\begin{cases}
(x^2-1)/(x-1),&x<1,\\
kx+3,&x\ge1.
\end{cases}
$$

```{dropdown} Solution 4
:class-container: etamu-dropdown

On the left, cancellation gives $x+1$ for $x<1$, so the left-hand limit is 2. On the right, direct substitution gives $k+3$. Equality requires $k=-1$, and the common limit is 2.
```
````

````{admonition} Independent practice problems
:class: exercise practice

**1. Polynomial:** Evaluate $\displaystyle\lim_{x\to-2}(2x^3+x^2-1)$.

**2. Quotient:** Evaluate $\displaystyle\lim_{x\to1}\frac{x^2+3}{2x+1}$.

**3. Real root:** Evaluate $\displaystyle\lim_{x\to-1}\sqrt[3]{2x-6}$.

**4. Factoring:** Evaluate $\displaystyle\lim_{x\to3}\frac{x^2-5x+6}{x-3}$.

**5. Repeated cancellation:** Evaluate $\displaystyle\lim_{x\to1}\frac{(x-1)^2(x+2)}{(x-1)^2}$ and state the original excluded input.

**6. Conjugate:** Evaluate $\displaystyle\lim_{x\to0}\frac{\sqrt{4+x}-2}{x}$.

**7. Nested fractions:** Evaluate $\displaystyle\lim_{x\to2}\frac{1/x-1/2}{x-2}$.

**8. Sign analysis:** Find both one-sided limits of $-2/(x-1)^2$ at 1.

**9. Piecewise boundary:** Let $f(x)=2x+1$ for $x<0$ and $f(x)=x^2+4$ for $x\ge0$. Find both one-sided limits and state whether the two-sided limit exists.

**10. Physical rate:** A particle has position $s(t)=Bt^2$, with $B=5\,\mathrm{m/s^2}$. Find $\displaystyle\lim_{h\to0}[s(T+h)-s(T)]/h$ at $T=3\,\mathrm{s}$.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $-13$.
2. $4/3$.
3. $-2$.
4. $1$.
5. $3$; $x=1$ excluded.
6. $1/4$.
7. $-1/4$.
8. Both $-\infty$.
9. Left 1; right 4; two-sided limit does not exist.
10. $30\,\mathrm{m/s}$.
```
````
