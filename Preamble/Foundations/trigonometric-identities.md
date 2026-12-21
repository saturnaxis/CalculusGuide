(foundations-trig-identities)=
## Trigonometric identities

These formulas are collected here for quick reference. They are used throughout calculus and physics, especially when rewriting integrands (expressions to be integrated), resolving quantities into components, comparing phases, and simplifying products of oscillating quantities.

Use radians unless stated otherwise. Angles $A$, $B$, and $\theta$ denote real numbers; $n$ is an integer. A formula with a denominator requires that denominator to be nonzero, and a simplification does not extend the original domain. The notation $\sin^2\theta$ means $(\sin\theta)^2$.

An identity is an equality valid throughout its common domain, unlike an equation that holds only for selected inputs. When rewriting an expression using an identity, retain any original denominator restrictions even if the simplified expression is defined more widely.

(trig-id-reciprocal)=
### Reciprocal and quotient identities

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
\tan\theta&=\frac{\sin\theta}{\cos\theta}, &\cot\theta&=\frac{\cos\theta}{\sin\theta}.
\end{aligned}
$$

Reciprocal forms are valid where both functions are defined and the reciprocal denominator is nonzero. In particular, $\cot\theta=1/\tan\theta$ does not cover the angles where $\tan\theta$ is undefined but $\cot\theta=0$ (e.g., $\theta=\pi/2$).

(trig-id-pythagorean)=
### Pythagorean identities

The horizontal and vertical projections of a unit radius form the legs of a right triangle. Their squared lengths add to one. This geometric fact lets you eliminate one of two squared functions without choosing a sign.

$$
\begin{aligned}
\sin^2\theta+\cos^2\theta&=1,\\
1+\tan^2\theta&=\sec^2\theta, &1+\cot^2\theta&=\csc^2\theta.
\end{aligned}
$$

The first identity has no real-domain restrictions. Divide by $\cos^2\theta$ or $\sin^2\theta$ to get the second or third, respectively, only when the divisor is nonzero.

Frequently useful rearrangements are

$$
\begin{aligned}
\sin^2\theta&=1-\cos^2\theta, &\cos^2\theta&=1-\sin^2\theta,\\
\sec^2\theta-1&=\tan^2\theta, &\csc^2\theta-1&=\cot^2\theta.
\end{aligned}
$$

Taking a square root gives a magnitude: for example, $\sqrt{1-\cos^2\theta}=|\sin\theta|$. It is not necessarily $\sin\theta$.

(trig-id-symmetry)=
### Parity, periodicity, and reflection

#### Negative angles (even/odd)

Parity describes whether a function is even or odd under reversal of its input. Reversing the angle reflects the point across the horizontal axis. The horizontal coordinate stays fixed and the vertical coordinate changes sign.

```{figure} ../../_static/figures/angle-reflection.png
:alt: Two points on the same vertical line above and below the horizontal axis.
:width: 390px

The two radii have equal horizontal projections. Their vertical projections cancel.
```

$$
\begin{aligned}
\sin(-\theta)&=-\sin\theta, &\cos(-\theta)&=\cos\theta,\\
\tan(-\theta)&=-\tan\theta, &\cot(-\theta)&=-\cot\theta,\\
\csc(-\theta)&=-\csc\theta, &\sec(-\theta)&=\sec\theta.
\end{aligned}
$$

Cosine and secant are even. The other four are odd.

#### Periodicity

A full turn restores both coordinates. A half turn changes both signs and therefore preserves their ratio. This shorter repetition matters when counting all solutions of a tangent equation.

$$
\begin{aligned}
\sin(\theta+2n\pi)&=\sin\theta, &\csc(\theta+2n\pi)&=\csc\theta,\\
\cos(\theta+2n\pi)&=\cos\theta, &\sec(\theta+2n\pi)&=\sec\theta,\\
\tan(\theta+n\pi)&=\tan\theta, &\cot(\theta+n\pi)&=\cot\theta.
\end{aligned}
$$

#### Supplementary angles and half-turns

The angles $\theta$ and $\pi-\theta$ share a height. By contrast, adding $\pi$ sends the point through the center to the opposite end of a diameter.

$$
\begin{aligned}
\sin(\pi-\theta)&=\sin\theta, &\csc(\pi-\theta)&=\csc\theta,\\
\cos(\pi-\theta)&=-\cos\theta, &\sec(\pi-\theta)&=-\sec\theta,\\
\tan(\pi-\theta)&=-\tan\theta, &\cot(\pi-\theta)&=-\cot\theta.
\end{aligned}
$$

$$
\begin{aligned}
\sin(\theta+\pi)&=-\sin\theta, &\csc(\theta+\pi)&=-\csc\theta,\\
\cos(\theta+\pi)&=-\cos\theta, &\sec(\theta+\pi)&=-\sec\theta.
\end{aligned}
$$

For tangent and cotangent, the half-turn is already a period.

(trig-id-cofunction)=
### Cofunction and quarter-turn identities

In a right triangle the side opposite one acute angle is adjacent to the other. Changing which acute angle you use interchanges the two legs in the ratios.

```{figure} ../../_static/figures/complements.png
:alt: Triangle with acute angles theta and phi, legs a and b and hypotenuse c.
:width: 390px

With $\phi=\pi/2-\theta$, the ratio $b/c$ gives both $\sin\theta$ and $\cos\phi$.
```

$$
\begin{aligned}
\sin(\pi/2-\theta)&=\cos\theta, &\cos(\pi/2-\theta)&=\sin\theta,\\
\tan(\pi/2-\theta)&=\cot\theta, &\cot(\pi/2-\theta)&=\tan\theta,\\
\sec(\pi/2-\theta)&=\csc\theta, &\csc(\pi/2-\theta)&=\sec\theta.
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
### Angle sums and differences

A rotation through $A+B$ can be performed in two steps. Each step mixes the two coordinate projections, which explains why the sine of a sum contains both sines and cosines.

$$
\begin{aligned}
\sin(A\pm B)&=\sin A\cos B\pm\cos A\sin B,\\
\cos(A\pm B)&=\cos A\cos B\mp\sin A\sin B,\\
\tan(A\pm B)&=\frac{\tan A\pm\tan B}{1\mp\tan A\tan B},\\
\cot(A\pm B)&=\frac{\cot A\cot B\mp1}{\cot B\pm\cot A}.
\end{aligned}
$$

Choose the upper signs throughout for addition and the lower signs throughout for subtraction.

The sine and cosine identities work for every real $A,B$. In the tangent/cotangent forms all functions used must be defined and the resulting denominator must be nonzero. If a tangent or cotangent on the right is undefined, use the sine and cosine identities first and form their ratio if possible. Reciprocal formulas for secant and cosecant follow by taking the reciprocal of the respective sum/difference cosine or sine where it is nonzero.

```{admonition} Example — Exact value from a sum
:class: example

Since $75^\circ=45^\circ+30^\circ$,

$$
\sin75^\circ
=\frac{\sqrt2}{2}\frac{\sqrt3}{2}
 +\frac{\sqrt2}{2}\frac12
=\frac{\sqrt6+\sqrt2}{4}.
$$

Similarly, $\cos75^\circ=(\sqrt6-\sqrt2)/4$. No decimal approximations are required.
```

(trig-id-double)=
### Double-angle identities

Set the two angles equal in the addition formulas. Choose the form of $\cos 2\theta$ that uses the quantity you know. For example, knowing only sine is enough to evaluate $1-2\sin^2\theta$.

$$
\begin{aligned}
\sin2\theta&=2\sin\theta\cos\theta,\\
\cos2\theta&=\cos^2\theta-\sin^2\theta=2\cos^2\theta-1=1-2\sin^2\theta.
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
### Power reduction

Squaring a sinusoidal current produces a nonzero average even when the current averages to zero. These identities separate the constant contribution from the oscillation at twice the frequency.

Express squared functions in terms of twice the angle:

$$
\begin{aligned}
\sin^2\theta&=\frac{1-\cos2\theta}{2}, & \cos^2\theta&=\frac{1+\cos2\theta}{2}.
\end{aligned}
$$

$$
\begin{aligned}
\tan^2\theta&=\frac{1-\cos2\theta}{1+\cos2\theta}, & \cot^2\theta&=\frac{1+\cos2\theta}{1-\cos2\theta}.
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
### Half-angle identities

To recover an unsquared function, first locate the half-angle on the circle. The quadrant of $\theta/2$ determines the sign of the square root.

$$
\begin{aligned}
\sin\frac\theta2&=\pm\sqrt{\frac{1-\cos\theta}{2}}, & \cos\frac\theta2&=\pm\sqrt{\frac{1+\cos\theta}{2}},\\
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

```{admonition} Example — Selecting the half-angle sign
:class: example

Let $\theta=4\pi/3$, so $\theta/2=2\pi/3$ lies in quadrant II. Since $\cos\theta=-1/2$,

$$
\cos(\theta/2)=-\sqrt{\frac{1-1/2}{2}}=-\frac12.
$$

The positive square root would give the wrong sign.
```

(trig-id-products)=
### Product-to-sum identities

Multiplying two oscillations introduces a slow difference term and a faster sum term. In an average over many cycles, the slow term can survive long after the fast term has largely cancelled.

$$
\begin{aligned}
2\sin A\sin B&=\cos(A-B)-\cos(A+B),\\
2\cos A\cos B&=\cos(A-B)+\cos(A+B),\\
2\sin A\cos B&=\sin(A+B)+\sin(A-B),\\
2\cos A\sin B&=\sin(A+B)-\sin(A-B).
\end{aligned}
$$

Divide by $2$ to express the corresponding product. These forms are especially useful in oscillatory integrals, interference, signal mixing, and orthogonality calculations.

(trig-id-sums)=
### Sum-to-product identities

For two waves of nearly equal frequency, the half-sum follows the rapid oscillation while the half-difference controls its envelope. Factoring the sum makes both rates visible.

$$
\begin{aligned}
\sin A+\sin B &=2\sin\frac{A+B}{2}\cos\frac{A-B}{2},\\
\sin A-\sin B &=2\cos\frac{A+B}{2}\sin\frac{A-B}{2},\\
\cos A+\cos B &=2\cos\frac{A+B}{2}\cos\frac{A-B}{2},\\
\cos A-\cos B &=-2\sin\frac{A+B}{2}\sin\frac{A-B}{2}.
\end{aligned}
$$

For example, a sum of two equal-amplitude oscillations with nearby frequencies becomes a rapidly varying sinusoid multiplied by a slowly varying envelope. See {ref}`trig-beats` for the physical interpretation.

(trig-id-harmonics)=
### Triple angles and cubic powers

A cubic response to a single sinusoid contains a contribution at three times the original frequency. Solve the triple-angle identity for the cubic power to separate these contributions.

$$
\begin{aligned}
\sin3\theta&=3\sin\theta-4\sin^3\theta, &
\sin^3\theta&=\frac{3\sin\theta-\sin3\theta}{4},\\
\cos3\theta&=4\cos^3\theta-3\cos\theta, &
\cos^3\theta&=\frac{3\cos\theta+\cos3\theta}{4}.
\end{aligned}
$$

$$
\tan3\theta=\frac{3\tan\theta-\tan^3\theta}{1-3\tan^2\theta}.
$$

The tangent form requires $\tan\theta$ to exist and its denominator to be nonzero. These identities illustrate how a nonlinear dependence on a sinusoid can generate higher harmonics.

(trig-id-tangent-half)=
### Tangent half-angle substitution

A useful change of variable replaces sine and cosine by fractions of one variable. This allows ordinary algebraic operations such as factoring a polynomial denominator.

If $u=\tan(\theta/2)$ is finite, then

$$
\begin{aligned}
\sin\theta&=\frac{2u}{1+u^2}, & \cos\theta&=\frac{1-u^2}{1+u^2}.
\end{aligned}
$$

When $u\ne\pm1$,

$$
\tan\theta=\frac{2u}{1-u^2}.
$$

The first two formulas follow by substituting $\sin(\theta/2)=u\cos(\theta/2)$ into the double-angle formulas and using $\cos^2(\theta/2)=1/(1+u^2)$. The substitution excludes $\theta=(2n+1)\pi$; it turns trigonometric expressions into rational expressions and will be useful in integration techniques.

Euler form provides another derivation of angle-addition and product-to-sum identities; see {ref}`euler-form`.

(trig-id-derivations)=
### Selected derivations

#### The angle-difference identity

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

#### Double-angle, power reduction, and half-angle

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

#### Product-to-sum and its inverse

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

#### Choosing an identity

In an algebraic problem, the appropriate family depends on the desired form. If the expression contains both $\tan$ and $\sec$, the Pythagorean identity may eliminate one. Even powers often benefit from power reduction. A product of waves of different frequencies generally benefits from product-to-sum, while adding nearby frequencies calls for sum-to-product. Use the angle-addition forms to resolve a shifted angle.

```{admonition} Example — Simplify without enlarging the domain
:class: example

Simplify $\dfrac{1-\cos^2\theta}{\sin\theta}$. Pythagorean reduction gives

$$
\frac{\sin^2\theta}{\sin\theta}=\sin\theta,
\qquad \theta\ne n\pi.
$$

Although sine exists at $n\pi$, the original quotient does not.
```

```{admonition} Example — Rearranging an expression for energy
:class: example

The expression $E=C\cos^2\theta+D\sin^2\theta$ can be written as

$$
E=\frac{C+D}{2}+\frac{C-D}{2}\cos2\theta.
$$

If $C=D$, the oscillating term disappears and $E=C$ for all angles. This reveals the same constant-sum structure as the kinetic and potential energies of an ideal harmonic oscillator.
```

(trig-id-practice)=
### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Simplifying a quotient**

Simplify $(\sec^2\theta-1)/\tan\theta$, retaining the original exclusions.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Use $\sec^2\theta-1=\tan^2\theta$. Cancelling one factor gives $\tan\theta$. The original quotient also requires tangent to be finite and nonzero. Exclude both axis directions, or $\theta=n\pi/2$ for any integer $n$.
```

**2. Choosing the sign of cosine**

If $\sin\theta=3/5$ and $\theta$ is in quadrant II, find $\sin2\theta$ and $\cos2\theta$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

The Pythagorean identity gives $|\cos\theta|=4/5$. Quadrant II selects $-4/5$. Thus

$$
\begin{aligned}
\sin(2\theta)&=2(3/5)(-4/5)=-24/25,\\
\cos(2\theta)&=(16-9)/25=7/25.
\end{aligned}
$$
```

**3. Two stages of power reduction**

Reduce $\sin^2\theta\cos^2\theta$ to a constant and a cosine.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Group the product as $(\sin\theta\cos\theta)^2$. The double-angle rule turns this into $\tfrac14\sin^2(2\theta)$. Reducing the remaining square gives $(1-\cos4\theta)/8$.
```

**4. A half-angle sign**

Find $\sin(5\pi/8)$ using a half-angle identity.

```{dropdown} Solution 4
:class-container: etamu-dropdown

Double the given angle to get $5\pi/4$, whose cosine is $-\sqrt2/2$. The half-angle formula gives $\sin^2(5\pi/8)=(2+\sqrt2)/4$. The angle $5\pi/8$ lies in quadrant II, so take the positive root $\sqrt{2+\sqrt2}/2$.
```

**5. Length of a sum**

Prove that

$$
\begin{aligned}
(\sin A+\sin B)^2 &+ (\cos A+\cos B)^2\\
                  &= 2+2\cos(A-B).
\end{aligned}
$$

```{dropdown} Solution 5
:class-container: etamu-dropdown

Expand both squares. Pair the squared terms for each angle using $\sin^2 A+\cos^2 A=1$ and the same relation for $B$. Together they contribute $2$. The cross terms give

$$
2(\cos A\cos B+\sin A\sin B)=2\cos(A-B),
$$

proving the result.
```

````

````{admonition} Independent practice problems
:class: exercise practice

**1. Keeping the original domain**

Simplify $\sin\theta\csc\theta$ and state its domain.

**2. Reversing an angle**

Simplify $\cos(-\theta)\sin(-\theta)$.

**3. Reflection and rotation**

Evaluate $\sin(\pi-\pi/6)$ and $\cos(\pi+\pi/3)$.

**4. A complementary angle**

Write $\sec(\pi/2-\theta)$ as a single function of $\theta$.

**5. A difference of familiar angles**

Find $\cos(15^\circ)$ exactly.

**6. A tangent sum**

Use the sum identity to find $\tan(75^\circ)$ exactly.

**7. Doubling the entire phase**

Reduce $\sin^2(3x)$ to a constant and a single cosine.

**8. Two frequencies from a product**

Express $6\cos(4t)\cos(7t)$ as a sum.

**9. Factoring a sine difference**

Express $\sin(8x)-\sin(2x)$ as a product.

**10. Factoring a cosine difference**

Express $\cos(9x)-\cos(3x)$ as a product.

**11. Isolating a cubic power**

Rewrite $\cos^3x$ as a sum of cosines of multiple angles.

**12. Rational forms**

If $u=\tan(\theta/2)=2$, find $\sin\theta$ and $\cos\theta$.

**13. Constant and oscillating terms**

Rewrite $K_0\sin^2\theta+U_0\cos^2\theta$ so its constant and oscillating parts are apparent. Under what condition is it independent of $\theta$?

```{dropdown} Answers
:class-container: etamu-dropdown

1. $1$, $\theta\ne n\pi$.

2. $-\tfrac12\sin(2\theta)$.

3. $1/2$; $-1/2$.

4. $\csc\theta$, $\sin\theta\ne0$.

5. $(\sqrt6+\sqrt2)/4$.

6. $2+\sqrt3$.

7. $(1-\cos6x)/2$.

8. $3\cos(3t)+3\cos(11t)$.

9. $2\cos(5x)\sin(3x)$.

10. $-2\sin(6x)\sin(3x)$.

11. $(3\cos x+\cos3x)/4$.

12. $\sin\theta=4/5$, $\cos\theta=-3/5$.

13. $(K_0+U_0)/2+[(U_0-K_0)/2]\cos(2\theta)$; $K_0=U_0$.
```
````
