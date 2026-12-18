(foundations-trig-identities)=
# Trigonometric identities

These formulas are collected here for quick reference. They are used throughout calculus and physics, especially when rewriting integrands, resolving components, comparing phases, and simplifying products of oscillating quantities. An identity holds for every input in its common domain, unlike an equation whose solutions must be found.

Use radians unless stated otherwise. Angles $A$, $B$, and $\theta$ denote real numbers; $n$ is an integer. A formula with a denominator requires that denominator to be nonzero, and a simplification does not extend the original domain. The notation $\sin^2\theta$ means $(\sin\theta)^2$.

(trig-id-reciprocal)=
## Reciprocal and quotient identities

When a fraction contains several trigonometric functions, writing everything in terms of sine and cosine often exposes a common factor. Check the denominators before cancelling.

$$
\begin{aligned}
\sec\theta&=\frac1{\cos\theta}, &\cos\theta&=\frac1{\sec\theta},\\
\csc\theta&=\frac1{\sin\theta}, &\sin\theta&=\frac1{\csc\theta},\\
\cot\theta&=\frac1{\tan\theta}, &\tan\theta&=\frac1{\cot\theta}.
\end{aligned}
$$

$$
\begin{aligned}
\tan\theta&=\frac{\sin\theta}{\cos\theta},\\
\cot\theta&=\frac{\cos\theta}{\sin\theta}.
\end{aligned}
$$

Reciprocal forms are valid where both functions are defined and the reciprocal denominator is nonzero. In particular, $\cot\theta=1/\tan\theta$ does not cover the angles where $\tan\theta$ is undefined but $\cot\theta=0$ (e.g., $\theta=\pi/2$).

(trig-id-pythagorean)=
## Pythagorean identities

The horizontal and vertical projections of a unit radius form the legs of a right triangle. Their squared lengths add to one. This geometric fact lets you eliminate one of two squared functions without choosing a sign.

$$
\begin{aligned}
\sin^2\theta+\cos^2\theta&=1,\\
1+\tan^2\theta&=\sec^2\theta,\\
1+\cot^2\theta&=\csc^2\theta.
\end{aligned}
$$

The first identity has no real-domain restrictions. Divide by $\cos^2\theta$ or $\sin^2\theta$ to get the second or third, respectively, only when the divisor is nonzero.

Frequently useful rearrangements are

$$
\begin{aligned}
\sin^2\theta&=1-\cos^2\theta,\\
\cos^2\theta&=1-\sin^2\theta,\\
\sec^2\theta-1&=\tan^2\theta,\\
\csc^2\theta-1&=\cot^2\theta.
\end{aligned}
$$

Taking a square root gives a magnitude: for example, $\sqrt{1-\cos^2\theta}=|\sin\theta|$. It is not necessarily $\sin\theta$.

(trig-id-symmetry)=
## Parity, periodicity, and reflection

### Negative angles (even/odd)

Reversing the angle reflects the point across the horizontal axis. The horizontal coordinate stays fixed and the vertical coordinate changes sign.

:::{figure} ../../_static/figures/angle-reflection.png
:alt: Two points on the same vertical line above and below the horizontal axis.
:width: 390px

The two radii have equal horizontal projections. Their vertical projections cancel.
:::

$$
\begin{aligned}
\sin(-\theta)&=-\sin\theta, &\cos(-\theta)&=\cos\theta,\\
\tan(-\theta)&=-\tan\theta, &\cot(-\theta)&=-\cot\theta,\\
\csc(-\theta)&=-\csc\theta, &\sec(-\theta)&=\sec\theta.
\end{aligned}
$$

Cosine and secant are even. The other four are odd.

### Periodicity

A full turn restores both coordinates. A half turn changes both signs and therefore preserves their ratio. This shorter repetition matters when counting all solutions of a tangent equation.

$$
\begin{aligned}
\sin(\theta+2n\pi)&=\sin\theta,\\
\cos(\theta+2n\pi)&=\cos\theta,\\
\csc(\theta+2n\pi)&=\csc\theta,\\
\sec(\theta+2n\pi)&=\sec\theta,\\
\tan(\theta+n\pi)&=\tan\theta,\\
\cot(\theta+n\pi)&=\cot\theta.
\end{aligned}
$$

### Supplementary angles and half-turns

The angles $\theta$ and $\pi-\theta$ share a height. By contrast, adding $\pi$ sends the point through the center to the opposite end of a diameter.

$$
\begin{aligned}
\sin(\pi-\theta)&=\sin\theta,\\
\cos(\pi-\theta)&=-\cos\theta,\\
\tan(\pi-\theta)&=-\tan\theta,\\
\csc(\pi-\theta)&=\csc\theta,\\
\sec(\pi-\theta)&=-\sec\theta,\\
\cot(\pi-\theta)&=-\cot\theta.
\end{aligned}
$$

$$
\begin{aligned}
\sin(\theta+\pi)&=-\sin\theta,\\
\cos(\theta+\pi)&=-\cos\theta,\\
\csc(\theta+\pi)&=-\csc\theta,\\
\sec(\theta+\pi)&=-\sec\theta.
\end{aligned}
$$

For tangent and cotangent, the half-turn is already a period.

(trig-id-cofunction)=
## Cofunction and quarter-turn identities

In a right triangle the side opposite one acute angle is adjacent to the other. Changing which acute angle you use interchanges the two legs in the ratios.

:::{figure} ../../_static/figures/complements.png
:alt: Triangle with acute angles theta and phi, legs a and b and hypotenuse c.
:width: 390px

With $\phi=\pi/2-\theta$, the ratio $b/c$ gives both $\sin\theta$ and $\cos\phi$.
:::

$$
\begin{aligned}
\sin(\pi/2-\theta)&=\cos\theta,\\
\cos(\pi/2-\theta)&=\sin\theta,\\
\tan(\pi/2-\theta)&=\cot\theta,\\
\cot(\pi/2-\theta)&=\tan\theta,\\
\sec(\pi/2-\theta)&=\csc\theta,\\
\csc(\pi/2-\theta)&=\sec\theta.
\end{aligned}
$$

In particular, sine and cosine are related by a shift:

$$
\sin(\theta+\pi/2)=\cos\theta,
\qquad
\cos(\theta-\pi/2)=\sin\theta.
$$

$$
\sin(\theta-\pi/2)=-\cos\theta,
\qquad
\cos(\theta+\pi/2)=-\sin\theta.
$$

(trig-id-addition)=
## Angle sums and differences

A rotation through $A+B$ can be performed in two steps. Each step mixes the two coordinate projections, which explains why the sine of a sum contains both sines and cosines.

$$
\begin{aligned}
\sin(A+B)&=\sin A\cos B+\cos A\sin B,\\[3pt]
\sin(A-B)&=\sin A\cos B-\cos A\sin B,\\[3pt]
\cos(A+B)&=\cos A\cos B-\sin A\sin B,\\[3pt]
\cos(A-B)&=\cos A\cos B+\sin A\sin B.
\end{aligned}
$$

$$
\begin{aligned}
\tan(A+B)&=\frac{\tan A+\tan B}{1-\tan A\tan B},\\[3pt]
\tan(A-B)&=\frac{\tan A-\tan B}{1+\tan A\tan B}.
\end{aligned}
$$

$$
\begin{aligned}
\cot(A+B)&=\frac{\cot A\cot B-1}{\cot A+\cot B},\\[3pt]
\cot(A-B)&=\frac{\cot A\cot B+1}{\cot B-\cot A}.
\end{aligned}
$$

The sine and cosine identities work for every real $A,B$. In the tangent/cotangent forms all functions used must be defined and the resulting denominator must be nonzero. If a tangent or cotangent on the right is undefined, use the sine and cosine identities first and form their ratio if possible. Reciprocal formulas for secant and cosecant follow by taking the reciprocal of the respective sum/difference cosine or sine where it is nonzero.

:::{admonition} Example — Exact value from a sum
:class: example

Since $75^\circ=45^\circ+30^\circ$,

$$
\sin75^\circ
=\frac{\sqrt2}{2}\frac{\sqrt3}{2}
 +\frac{\sqrt2}{2}\frac12
=\frac{\sqrt6+\sqrt2}{4}.
$$

Similarly, $\cos75^\circ=(\sqrt6-\sqrt2)/4$. No decimal approximations are required.
:::

(trig-id-double)=
## Double-angle identities

Set the two angles equal in the addition formulas. Choose the form of $\cos 2\theta$ that uses the quantity you know. For example, knowing only sine is enough to evaluate $1-2\sin^2\theta$.

$$
\begin{aligned}
\sin2\theta&=2\sin\theta\cos\theta,\\
\cos2\theta&=\cos^2\theta-\sin^2\theta,\\
&=2\cos^2\theta-1,\\
&=1-2\sin^2\theta.
\end{aligned}
$$

$$
\begin{aligned}
\tan2\theta&=\frac{2\tan\theta}{1-\tan^2\theta},\\
\cot2\theta&=\frac{\cot^2\theta-1}{2\cot\theta}.
\end{aligned}
$$

The tangent and cotangent formulas above inherit the restrictions of the corresponding sum identities.

(trig-id-power)=
## Power reduction

Squaring a sinusoidal current produces a nonzero average even when the current averages to zero. These identities separate the constant contribution from the oscillation at twice the frequency.

Express squared functions in terms of twice the angle:

$$
\begin{aligned}
\sin^2\theta&=\frac{1-\cos2\theta}{2},\\
\cos^2\theta&=\frac{1+\cos2\theta}{2}.
\end{aligned}
$$

$$
\begin{aligned}
\tan^2\theta&=\frac{1-\cos2\theta}{1+\cos2\theta},\\
\cot^2\theta&=\frac{1+\cos2\theta}{1-\cos2\theta}.
\end{aligned}
$$

$$
\sin\theta\cos\theta=\frac12\sin2\theta.
$$

Repeated use reduces higher even powers, for example

$$
\begin{aligned}
\sin^4\theta&=\frac{3-4\cos2\theta+\cos4\theta}{8},\\
\cos^4\theta&=\frac{3+4\cos2\theta+\cos4\theta}{8}.
\end{aligned}
$$

Power reduction separates a squared sinusoid into a constant and an oscillating part. This is the basis for simplifying mean-square quantities in AC circuits and waves, and for integrating even trigonometric powers later in the book.

(trig-id-half)=
## Half-angle identities

To recover an unsquared function, first locate the half-angle on the circle. The quadrant of $\theta/2$ determines the sign of the square root.

$$
\begin{aligned}
\sin\frac\theta2&=\pm\sqrt{\frac{1-\cos\theta}{2}},\\[3pt]
\cos\frac\theta2&=\pm\sqrt{\frac{1+\cos\theta}{2}},\\[3pt]
\tan\frac\theta2 &=\pm\sqrt{\frac{1-\cos\theta}{1+\cos\theta}}.
\end{aligned}
$$

Choose the sign from the quadrant of $\theta/2$, not the quadrant of $\theta$. At a zero, either sign gives zero. The tangent expression requires $1+\cos\theta\ne0$. The following forms avoid the ambiguous square-root sign if their denominators are nonzero:

$$
\tan\frac\theta2
=\frac{\sin\theta}{1+\cos\theta}
=\frac{1-\cos\theta}{\sin\theta}.
$$

The first quotient is valid wherever the half-angle tangent is defined; the second excludes some additional angles, such as $\theta=0$. Use each form only on its own domain.

:::{admonition} Example — Selecting the half-angle sign
:class: example

Let $\theta=4\pi/3$, so $\theta/2=2\pi/3$ lies in quadrant II. Since $\cos\theta=-1/2$,

$$
\cos(\theta/2)=-\sqrt{\frac{1-1/2}{2}}=-\frac12.
$$

The positive square root would give the wrong sign.
:::

(trig-id-products)=
## Product-to-sum identities

Multiplying two oscillations introduces a slow difference term and a faster sum term. In an average over many cycles, the slow term can survive long after the fast term has largely cancelled.

$$
\begin{aligned}
2\sin A\sin B&=\cos(A-B)-\cos(A+B),\\[3pt]
2\cos A\cos B&=\cos(A-B)+\cos(A+B),\\[3pt]
2\sin A\cos B&=\sin(A+B)+\sin(A-B),\\[3pt]
2\cos A\sin B&=\sin(A+B)-\sin(A-B).
\end{aligned}
$$

Divide by $2$ to express the corresponding product. These forms are especially useful in oscillatory integrals, interference, signal mixing, and orthogonality calculations.

(trig-id-sums)=
## Sum-to-product identities

For two waves of nearly equal frequency, the half-sum follows the rapid oscillation while the half-difference controls its envelope. Factoring the sum makes both rates visible.

$$
\begin{aligned}
\sin A+\sin B &=2\sin\frac{A+B}{2}\cos\frac{A-B}{2},\\[3pt]
\sin A-\sin B &=2\cos\frac{A+B}{2}\sin\frac{A-B}{2},\\[3pt]
\cos A+\cos B &=2\cos\frac{A+B}{2}\cos\frac{A-B}{2},\\[3pt]
\cos A-\cos B &=-2\sin\frac{A+B}{2}\sin\frac{A-B}{2}.
\end{aligned}
$$

For example, a sum of two equal-amplitude oscillations with nearby frequencies becomes a rapidly varying sinusoid multiplied by a slowly varying envelope. See {ref}`trig-beats` for the physical interpretation.

(trig-id-harmonics)=
## Triple angles and cubic powers

A cubic response to a single sinusoid contains a contribution at three times the original frequency. Solve the triple-angle identity for the cubic power to separate these contributions.

$$
\begin{aligned}
\sin3\theta&=3\sin\theta-4\sin^3\theta,\\
\cos3\theta&=4\cos^3\theta-3\cos\theta,\\
\sin^3\theta&=\frac{3\sin\theta-\sin3\theta}{4},\\
\cos^3\theta&=\frac{3\cos\theta+\cos3\theta}{4}.
\end{aligned}
$$

$$
\tan3\theta=\frac{3\tan\theta-\tan^3\theta}{1-3\tan^2\theta}.
$$

The tangent form requires $\tan\theta$ to exist and its denominator to be nonzero. These identities illustrate how a nonlinear dependence on a sinusoid can generate higher harmonics.

(trig-id-tangent-half)=
## Tangent half-angle substitution

A useful change of variable replaces sine and cosine by fractions of one variable. This allows ordinary algebraic operations such as factoring a polynomial denominator.

If $u=\tan(\theta/2)$ is finite, then

$$
\begin{aligned}
\sin\theta&=\frac{2u}{1+u^2},\\
\cos\theta&=\frac{1-u^2}{1+u^2}.
\end{aligned}
$$

When $u\ne\pm1$,

$$
\tan\theta=\frac{2u}{1-u^2}.
$$

The first two formulas follow by substituting $\sin(\theta/2)=u\cos(\theta/2)$ into the double-angle formulas and using $\cos^2(\theta/2)=1/(1+u^2)$. The substitution excludes $\theta=(2n+1)\pi$; it turns trigonometric expressions into rational expressions and will be useful in integration techniques.

Euler form provides another derivation of angle-addition and product-to-sum identities; see {ref}`euler-form`.

(trig-id-derivations)=
## Selected derivations

### The angle-difference identity

Two points on the unit circle corresponding to angles $A$ and $B$ have squared separation

$$
\begin{aligned}
d^2&=(\cos A-\cos B)^2+(\sin A-\sin B)^2\\
&=2-2(\cos A\cos B+\sin A\sin B).
\end{aligned}
$$

Rotating both points by $-B$ preserves their separation. The points now have angles $A-B$ and $0$, with squared separation

$$
d^2=(\cos(A-B)-1)^2+\sin^2(A-B)
=2-2\cos(A-B).
$$

Equating the two expressions yields the cosine difference identity. Replacing $B$ by $-B$ gives cosine addition. Applying the cofunction identity $\sin u=\cos(\pi/2-u)$ gives the two sine identities; for example,

$$
\begin{aligned}
\sin(A+B)&=\cos[(\pi/2-A)-B]\\
&=\sin A\cos B+\cos A\sin B.
\end{aligned}
$$

Taking the ratio of sine and cosine, then dividing numerator and denominator by $\cos A\cos B$, gives tangent addition when the divisions are allowed.

### Double-angle, power reduction, and half-angle

Set $A=B=\theta$ in the sum formulas. The cosine double-angle identity is $\cos2\theta=\cos^2\theta-\sin^2\theta$. Using $\sin^2\theta+\cos^2\theta=1$ gives $\cos2\theta=2\cos^2\theta-1=1-2\sin^2\theta$. Solving for the squared functions gives power reduction. Replacing $\theta$ by $\theta/2$ and taking signed square roots gives the half-angle formulas.

To reduce a fourth power, square the second-power formula and reduce again:

$$
\begin{aligned}
\cos^4\theta
&=\tfrac14(1+2\cos2\theta+\cos^22\theta)\\
&=\tfrac14\left(1+2\cos2\theta+
\tfrac12(1+\cos4\theta)\right)\\
&=\tfrac18(3+4\cos2\theta+\cos4\theta).
\end{aligned}
$$

### Product-to-sum and its inverse

Add and subtract cosine addition and subtraction:

$$
\begin{aligned}
\cos(A-B)+\cos(A+B)&=2\cos A\cos B,\\
\cos(A-B)-\cos(A+B)&=2\sin A\sin B.
\end{aligned}
$$

The sine identities similarly give the two mixed products. To reverse these relations, put $X=(A+B)/2$ and $Y=(A-B)/2$ so $X+Y=A$ and $X-Y=B$. For instance,

$$
\cos A+\cos B=2\cos X\cos Y
=2\cos\frac{A+B}{2}\cos\frac{A-B}{2}.
$$

### Choosing an identity

In an algebraic problem, the appropriate family depends on the desired form. If the expression contains both $\tan$ and $\sec$, the Pythagorean identity may eliminate one. Even powers often benefit from power reduction. A product of waves of different frequencies generally benefits from product-to-sum, while adding nearby frequencies calls for sum-to-product. Use the angle-addition forms to resolve a shifted angle.

:::{admonition} Example — Simplify without enlarging the domain
:class: example

Simplify $\dfrac{1-\cos^2\theta}{\sin\theta}$. Pythagorean reduction gives

$$
\frac{\sin^2\theta}{\sin\theta}=\sin\theta,
\qquad \theta\ne n\pi.
$$

Although sine exists at $n\pi$, the original quotient does not.
:::

:::{admonition} Example — Rearranging an expression for energy
:class: example

The expression $E=C\cos^2\theta+D\sin^2\theta$ can be written as

$$
E=\frac{C+D}{2}+\frac{C-D}{2}\cos2\theta.
$$

If $C=D$, the oscillating term disappears and $E=C$ for all angles. This reveals the same constant-sum structure as the kinetic and potential energies of an ideal harmonic oscillator.
:::

(trig-id-practice)=
## Practice problems

::::{admonition} Practice problem 1 — Keeping the original domain
:class: exercise practice

Simplify $\sin\theta\csc\theta$ and state its domain.

```{dropdown} Solution
:class-container: etamu-dropdown

Replace cosecant by $1/\sin\theta$. The factors cancel to give $1$ wherever the original expression exists. At $\theta=n\pi$ the reciprocal is undefined, so these angles remain excluded for every integer $n$.
```
::::

::::{admonition} Practice problem 2 — Simplifying a quotient
:class: exercise practice

Simplify $(\sec^2\theta-1)/\tan\theta$, retaining the original exclusions.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $\sec^2\theta-1=\tan^2\theta$. Cancelling one factor gives $\tan\theta$. The original quotient also requires tangent to be finite and nonzero. Exclude both axis directions, or $\theta=n\pi/2$ for any integer $n$.
```
::::

::::{admonition} Practice problem 3 — Reversing an angle
:class: exercise practice

Simplify $\cos(-\theta)\sin(-\theta)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Cosine is even and sine is odd, so only the sine changes sign. The product becomes $-\cos\theta\sin\theta=-\tfrac12\sin(2\theta)$ by the double-angle identity.
```
::::

::::{admonition} Practice problem 4 — Reflection and rotation
:class: exercise practice

Evaluate $\sin(\pi-\pi/6)$ and $\cos(\pi+\pi/3)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Reflection across the vertical axis preserves height, so $\sin(\pi-\pi/6)=\sin(\pi/6)=1/2$. A half turn reverses the horizontal coordinate, giving $\cos(\pi+\pi/3)=-\cos(\pi/3)=-1/2$.
```
::::

::::{admonition} Practice problem 5 — A complementary angle
:class: exercise practice

Write $\sec(\pi/2-\theta)$ as a single function of $\theta$.

```{dropdown} Solution
:class-container: etamu-dropdown

Express secant as a reciprocal. The cofunction identity gives $\cos(\pi/2-\theta)=\sin\theta$, so the result is $1/\sin\theta=\csc\theta$ wherever $\sin\theta\ne0$.
```
::::

::::{admonition} Practice problem 6 — A difference of familiar angles
:class: exercise practice

Find $\cos(15^\circ)$ exactly.

```{dropdown} Solution
:class-container: etamu-dropdown

Write $15^\circ=45^\circ-30^\circ$. The cosine difference rule adds the two products, giving $(\sqrt2/2)(\sqrt3/2)+(\sqrt2/2)(1/2)=(\sqrt6+\sqrt2)/4$.
```
::::

::::{admonition} Practice problem 7 — A tangent sum
:class: exercise practice

Use the sum identity to find $\tan(75^\circ)$ exactly.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $75^\circ=45^\circ+30^\circ$. Substituting the two tangents gives $(1+1/\sqrt3)/(1-1/\sqrt3)$. Multiply top and bottom by $\sqrt3$, then rationalize $(\sqrt3+1)/(\sqrt3-1)$ to obtain $2+\sqrt3$.
```
::::

::::{admonition} Practice problem 8 — Choosing the sign of cosine
:class: exercise practice

If $\sin\theta=3/5$ and $\theta$ is in quadrant II, find $\sin2\theta$ and $\cos2\theta$.

```{dropdown} Solution
:class-container: etamu-dropdown

The Pythagorean identity gives $|\cos\theta|=4/5$. Quadrant II selects $-4/5$. Thus $\sin(2\theta)=2(3/5)(-4/5)=-24/25$ and $\cos(2\theta)=(16-9)/25=7/25$.
```
::::

::::{admonition} Practice problem 9 — Doubling the entire phase
:class: exercise practice

Reduce $\sin^2(3x)$ to a constant and a single cosine.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $\sin^2 u=(1-\cos 2u)/2$ with $u=3x$. Doubling the argument gives $6x$, so the result is $(1-\cos 6x)/2$.
```
::::

::::{admonition} Practice problem 10 — Two stages of power reduction
:class: exercise practice

Reduce $\sin^2\theta\cos^2\theta$ to a constant and a cosine.

```{dropdown} Solution
:class-container: etamu-dropdown

Group the product as $(\sin\theta\cos\theta)^2$. The double-angle rule turns this into $\tfrac14\sin^2(2\theta)$. Reducing the remaining square gives $(1-\cos4\theta)/8$.
```
::::

::::{admonition} Practice problem 11 — A half-angle sign
:class: exercise practice

Find $\sin(5\pi/8)$ using a half-angle identity.

```{dropdown} Solution
:class-container: etamu-dropdown

Double the given angle to get $5\pi/4$, whose cosine is $-\sqrt2/2$. The half-angle formula gives $\sin^2(5\pi/8)=(2+\sqrt2)/4$. The angle $5\pi/8$ lies in quadrant II, so take the positive root $\sqrt{2+\sqrt2}/2$.
```
::::

::::{admonition} Practice problem 12 — Two frequencies from a product
:class: exercise practice

Express $6\cos(4t)\cos(7t)$ as a sum.

```{dropdown} Solution
:class-container: etamu-dropdown

The product of cosines gives half the sum of cosines at the difference and sum of the arguments. Because cosine is even, $\cos(-3t)=\cos(3t)$. The result is $3\cos(3t)+3\cos(11t)$.
```
::::

::::{admonition} Practice problem 13 — Factoring a sine difference
:class: exercise practice

Express $\sin(8x)-\sin(2x)$ as a product.

```{dropdown} Solution
:class-container: etamu-dropdown

The half-sum is $5x$ and the half-difference is $3x$. For a sine difference, put the half-sum in cosine and the half-difference in sine. This gives $2\cos(5x)\sin(3x)$.
```
::::

::::{admonition} Practice problem 14 — Factoring a cosine difference
:class: exercise practice

Express $\cos(9x)-\cos(3x)$ as a product.

```{dropdown} Solution
:class-container: etamu-dropdown

The half-sum and half-difference are $6x$ and $3x$. Subtracting the cosine addition formulas leaves the negative sine product $-2\sin(6x)\sin(3x)$.
```
::::

::::{admonition} Practice problem 15 — Isolating a cubic power
:class: exercise practice

Rewrite $\cos^3x$ as a sum of cosines of multiple angles.

```{dropdown} Solution
:class-container: etamu-dropdown

Start with $\cos3x=4\cos^3x-3\cos x$. Add $3\cos x$ to both sides and divide by four to obtain $\cos^3x=(3\cos x+\cos3x)/4$.
```
::::

::::{admonition} Practice problem 16 — Rational forms
:class: exercise practice

If $u=\tan(\theta/2)=2$, find $\sin\theta$ and $\cos\theta$.

```{dropdown} Solution
:class-container: etamu-dropdown

Both fractions have denominator $1+u^2=5$. The sine numerator is $2u=4$ and the cosine numerator is $1-u^2=-3$. Thus $\sin\theta=4/5$ and $\cos\theta=-3/5$.
```
::::

::::{admonition} Practice problem 17 — Length of a sum
:class: exercise practice

Prove that $(\sin A+\sin B)^2+(\cos A+\cos B)^2=2+2\cos(A-B)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Expand both squares. Pair the squared terms for each angle using $\sin^2 A+\cos^2 A=1$ and the same relation for $B$. Together they contribute $2$. The cross terms give $2(\cos A\cos B+\sin A\sin B)=2\cos(A-B)$, proving the result.
```
::::

::::{admonition} Practice problem 18 — Constant and oscillating terms
:class: exercise practice

Rewrite $K_0\sin^2\theta+U_0\cos^2\theta$ so its constant and oscillating parts are apparent. Under what condition is it independent of $\theta$?

```{dropdown} Solution
:class-container: etamu-dropdown

Replace each square by its power-reduction formula. The constant halves add, while the cosine terms have opposite signs. This yields $(K_0+U_0)/2+[(U_0-K_0)/2]\cos(2\theta)$. The coefficient of the varying term vanishes exactly when $K_0=U_0$.
```
::::
