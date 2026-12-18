(foundations-trig-identities)=
# Trigonometric identities

These formulas are collected here for quick reference. They are used throughout calculus and physics, especially when rewriting integrands, resolving components, comparing phases, and simplifying products of oscillating quantities. An identity holds for every input in its common domain, unlike an equation whose solutions must be found.

Use radians unless stated otherwise. Angles $A$, $B$, and $\theta$ denote real numbers; $n$ is an integer. A formula with a denominator requires that denominator to be nonzero, and a simplification does not extend the original domain. The notation $\sin^2\theta$ means $(\sin\theta)^2$.

## Formula index

- {ref}`trig-id-reciprocal`
- {ref}`trig-id-pythagorean`
- {ref}`trig-id-symmetry`
- {ref}`trig-id-cofunction`
- {ref}`trig-id-addition`
- {ref}`trig-id-double`
- {ref}`trig-id-power`
- {ref}`trig-id-half`
- {ref}`trig-id-products`
- {ref}`trig-id-sums`
- {ref}`trig-id-harmonics`
- {ref}`trig-id-tangent-half`
- {ref}`trig-id-derivations` and {ref}`trig-id-practice`

(trig-id-reciprocal)=
## Reciprocal and quotient identities

$$
\begin{aligned}
\sec\theta&=\frac1{\cos\theta},
\\ \cos\theta&=\frac1{\sec\theta},\\
\csc\theta&=\frac1{\sin\theta},
\\ \sin\theta&=\frac1{\csc\theta},\\
\cot\theta&=\frac1{\tan\theta},
\\ \tan\theta&=\frac1{\cot\theta}.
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

$$
\begin{aligned}
\sin(-\theta)&=-\sin\theta,
\\ \cos(-\theta)&=\cos\theta,\\
\tan(-\theta)&=-\tan\theta,
\\ \cot(-\theta)&=-\cot\theta,\\
\csc(-\theta)&=-\csc\theta,
\\ \sec(-\theta)&=\sec\theta.
\end{aligned}
$$

Cosine and secant are even. The other four are odd.

### Periodicity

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

:::{admonition} Exercises
:class: exercise

1. Simplify $\sin\theta\csc\theta$ and state its domain.
2. Simplify $(\sec^2\theta-1)/\tan\theta$, retaining the original exclusions.
3. Simplify $\cos(-\theta)\sin(-\theta)$.
4. Evaluate $\sin(\pi-\pi/6)$ and $\cos(\pi+\pi/3)$.
5. Write $\sec(\pi/2-\theta)$ as a single function of $\theta$.
6. Find $\cos(15^\circ)$ exactly.
7. Use the sum identity to find $\tan(75^\circ)$ exactly.
8. If $\sin\theta=3/5$ and $\theta$ is in quadrant II, find $\sin2\theta$ and $\cos2\theta$.
9. Reduce $\sin^2(3x)$ to a constant and a single cosine.
10. Reduce $\sin^2\theta\cos^2\theta$ to a constant and a cosine.
11. Find $\sin(5\pi/8)$ using a half-angle identity.
12. Express $6\cos(4t)\cos(7t)$ as a sum.
13. Express $\sin(8x)-\sin(2x)$ as a product.
14. Express $\cos(9x)-\cos(3x)$ as a product.
15. Rewrite $\cos^3x$ as a sum of cosines of multiple angles.
16. If $u=\tan(\theta/2)=2$, find $\sin\theta$ and $\cos\theta$.
17. Prove that $(\sin A+\sin B)^2+(\cos A+\cos B)^2=2+2\cos(A-B)$.
18. Rewrite $K_0\sin^2\theta+U_0\cos^2\theta$ so its constant and oscillating parts are apparent. Under what condition is it independent of $\theta$?
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $1$ for $\theta\ne n\pi$.
2. $\tan\theta$, with $\theta\ne n\pi/2$ (both zeros and undefined values of tangent excluded).
3. $-\cos\theta\sin\theta=-\tfrac12\sin2\theta$.
4. $1/2$; $-1/2$.
5. $\csc\theta$, where $\sin\theta\ne0$.
6. $(\sqrt6+\sqrt2)/4$.
7. $(1+1/\sqrt3)/(1-1/\sqrt3)=2+\sqrt3$.
8. $\cos\theta=-4/5$; $\sin2\theta=-24/25$, $\cos2\theta=7/25$.
9. $(1-\cos6x)/2$.
10. $\tfrac14\sin^22\theta=(1-\cos4\theta)/8$.
11. With $\theta=5\pi/4$, choose positive sine for its half-angle in quadrant II: $\sqrt{2+\sqrt2}/2$.
12. $3\cos(3t)+3\cos(11t)$.
13. $2\cos(5x)\sin(3x)$.
14. $-2\sin(6x)\sin(3x)$.
15. $(3\cos x+\cos3x)/4$.
16. $4/5$ and $-3/5$.
17. Expand both squares; the four squared terms sum to $2$ and the cross terms to $2(\sin A\sin B+\cos A\cos B)=2\cos(A-B)$.
18. $(K_0+U_0)/2+(U_0-K_0)\cos2\theta/2$; independent of $\theta$ exactly when $K_0=U_0$.
```
