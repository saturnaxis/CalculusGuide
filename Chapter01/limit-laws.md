(limits-laws)=
## Limit Laws and Analytical Methods

Graphs and numerical tables help identify a possible limit, but analytical methods establish its value using known properties of functions. Rather than sample increasingly close inputs, we can combine simpler limits or rewrite an expression into a form whose limiting behavior is known. The algebraic methods reviewed in [Mathematical Foundations](../Preamble/Foundations/algebra.md) are especially useful here.

(limits-law-rules)=
### Limit laws

Suppose $\displaystyle\lim_{x\to a}f(x)=L$ and $\displaystyle\lim_{x\to a}g(x)=M$, where both limits are finite and the functions are defined on a common punctured neighborhood of $a$. For a constant $c$, the following laws apply:

$$
\begin{aligned}
\lim_{x\to a}c &= c,\\
\lim_{x\to a}x &= a,\\
\lim_{x\to a}[f(x)\pm g(x)] &= L\pm M,\\
\lim_{x\to a}[cf(x)] &= cL,\\
\lim_{x\to a}[f(x)g(x)] &= LM,\\
\lim_{x\to a}\frac{f(x)}{g(x)} &= \frac{L}{M},\qquad M\ne0.
\end{aligned}
$$

For positive integers $n$, repeated multiplication gives

$$
\lim_{x\to a}[f(x)]^n=L^n.
$$

Negative integer powers require $L\ne0$. For integer $n\ge2$, the root law is

$$
\lim_{x\to a}\sqrt[n]{f(x)}=\sqrt[n]{L}.
$$

For odd $n$, negative inputs are permitted. For even $n$, the radicand must be nonnegative on the approach domain and $L\ge0$. At a domain endpoint, interpret these laws using the appropriate one-sided approach. The same algebraic laws apply to one-sided limits when both component limits are taken from the same side.

These rules express the fact that small deviations from finite limiting values remain small under the indicated operations. Division is different: a denominator approaching zero can amplify small deviations without bound. The nonzero denominator condition ensures that the denominator stays away from zero sufficiently close to the target. The hypotheses are sufficient, not necessary: a sum or product may have a limit even when its individual terms do not. When a hypothesis fails, the corresponding law cannot establish the result; it does not establish nonexistence either.

:::{admonition} Example — Combining limit laws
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
:::

(limits-direct-substitution)=
### Direct substitution

A polynomial is a finite sum of constant multiples of nonnegative integer powers of its input. The limit laws therefore imply that its limit at any real input equals its value there. A rational function is a quotient of polynomials, so the same conclusion holds whenever the denominator is nonzero at the target:

$$
\lim_{x\to a}P(x)=P(a),\qquad
\lim_{x\to a}\frac{P(x)}{Q(x)}=\frac{P(a)}{Q(a)},\quad Q(a)\ne0.
$$

This procedure is called **direct substitution**. It is justified by the structure of the expression, not merely by the existence of a function value. For instance, a piecewise function can have an assigned value that differs from its nearby behavior. If substitution produces a zero denominator, the quotient law does not apply and further analysis is needed. The general relationship between substitution and continuity is developed later in this chapter.

:::{admonition} Example — A physical model
:class: example

A particle has momentum $p(t)=m(v_0+bt)$, where its constant mass is $m=2\,\mathrm{kg}$, initial velocity is $v_0=3\,\mathrm{m/s}$ and constant acceleration is $b=4\,\mathrm{m/s^2}$. Determine the limiting momentum as $t$ approaches $T=2\,\mathrm{s}$.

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
:::
