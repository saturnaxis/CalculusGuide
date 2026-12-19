(foundations-vectors)=
# Vector algebra

A scalar is a number with appropriate units. A vector has magnitude and direction. Displacement, velocity, force, electric field and momentum are examples. Here we work in a right-handed orthonormal Cartesian system; vector calculus comes later.

## Components and magnitude

:::{figure} ../../_static/figures/vector-components.png
:alt: Vector and its two Cartesian components.
:width: 440px

The perpendicular components reconstruct the original vector.
:::

Resolve a vector along the three perpendicular axes before calculating its length or direction.

$$
\mathbf A=A_x\hat{\mathbf x}+A_y\hat{\mathbf y}+A_z\hat{\mathbf z}
$$

where each basis vector has unit length. Its magnitude and associated unit direction are

$$
A=|\mathbf A|=\sqrt{A_x^2+A_y^2+A_z^2},\qquad
\hat{\mathbf A}=\frac{\mathbf A}{A}\quad (A>0).
$$

The zero vector has zero magnitude and no unique direction. Unlike a point, a free vector can be translated without changing its components. A displacement from $\mathbf r_1$ to $\mathbf r_2$ is $\Delta\mathbf r=\mathbf r_2-\mathbf r_1$.

In the plane, for $\alpha$ measured from positive $x$,

$$
\begin{aligned}
A_x&=A\cos\alpha,& A_y&=A\sin\alpha,\\
A&=\sqrt{A_x^2+A_y^2},& \alpha_0&=\tan^{-1}\left(A_y/A_x\right)\quad\text{(before correction)}.
\end{aligned}
$$

For a nonzero planar vector, apply the [quadrant corrections](trig-quadrants), including the axis cases; see [coordinate systems](coordinate-systems.md) and [applications of trigonometry](trigonometric-applications.md).

## Addition and scaling

Once vectors share a basis, addition and scalar multiplication can be performed independently along each axis.

$$
\begin{aligned}
\mathbf A+\mathbf B&=(A_x+B_x,A_y+B_y,A_z+B_z),\\
\mathbf A-\mathbf B&=\mathbf A+(-\mathbf B),&
c\mathbf A&=(cA_x,cA_y,cA_z).
\end{aligned}
$$

Addition is commutative and associative. Geometrically, place the tail of the second vector at the head of the first; the resultant extends from the first tail to the second head. A negative scalar reverses direction as well as scaling the magnitude by its absolute value. Only compatible physical quantities may be added.

:::{admonition} Example — Forces in a plane
:class: example

Two forces are $\mathbf F_1=(6,0)\,\mathrm N$ and $\mathbf F_2=(-2,3)\,\mathrm N$. Their resultant is $(4,3)\,\mathrm N$, with magnitude $5\,\mathrm N$ and direction $\tan^{-1}(3/4)\approx36.87^\circ$. The magnitude of the sum is not the sum of magnitudes.
:::

::::{admonition} Interactive — Two-vector resultant
:class: interactive

Adjust the components of both vectors. The second vector is translated to the head of the first. Read the resultant components, magnitude, direction and scalar product below the graph.

~~~{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/vector-addition.html" title="Explore two-vector addition and the dot product" loading="lazy"></iframe>
<p><a href="../../_static/interactives/vector-addition.html">Open the interactive separately</a>.</p>
~~~

For example, $\mathbf A=(3,1)$ and $\mathbf B=(-1,2)$ give $\mathbf A+\mathbf B=(2,3)$, with magnitude $\sqrt{13}$. If the resultant is zero its direction is undefined.
::::

(vector-dot)=
## Dot product and projections

:::{figure} ../../_static/figures/vector-projection.png
:alt: Projection of A onto B with a perpendicular dropped to B.
:width: 440px

The projection retains only the component parallel to the second vector.
:::

Addition produces a vector; the dot product instead measures alignment and produces a scalar.

:::{admonition} Reference — Scalar product
:class: formula

$$
\mathbf A\cdot\mathbf B=A_xB_x+A_yB_y+A_zB_z=AB\cos\gamma,
$$

where $\gamma$ is the angle between two nonzero vectors, $0\le\gamma\le\pi$. If either vector is zero the product is zero, but the angle is undefined.
:::

The angle formula follows by expanding the squared separation $|\mathbf A-\mathbf B|^2$ in components and comparing with the cosine law for the triangle. The dot product is symmetric and distributive. For nonzero vectors a zero product means perpendicular directions, a positive product means $0\le\gamma<\pi/2$, and a negative product means $\pi/2<\gamma\le\pi$.

For nonzero $\mathbf B$, the signed scalar component of $\mathbf A$ along $\mathbf B$ and its vector projection are

$$
\begin{aligned}
A_\parallel&=\frac{\mathbf A\cdot\mathbf B}{B},&
\operatorname{proj}_{\mathbf B}\mathbf A
&=\frac{\mathbf A\cdot\mathbf B}{B^2}\mathbf B.
\end{aligned}
$$

The perpendicular remainder $\mathbf A-\operatorname{proj}_{\mathbf B}\mathbf A$ has zero dot product with $\mathbf B$.

:::{admonition} Example — Work by a constant force
:class: example

A force $\mathbf F=(8,-2,0)\,\mathrm N$ acts while a displacement $\Delta\mathbf r=(3,4,0)\,\mathrm m$ occurs. The work is

$$
W=\mathbf F\cdot\Delta\mathbf r=(8)(3)+(-2)(4)=16\,\mathrm J.
$$

The negative component contribution reduces the work; work is a scalar. A variable force requires integration along the path.
:::

(vector-cross)=
## Cross product

:::{figure} ../../_static/figures/vector-cross-product.png
:alt: Two perpendicular vectors in the horizontal plane and their cross product pointing upward.
:width: 440px

For the illustrated right-handed orientation, the cross product points along positive $z$.
:::

When the desired result is a direction perpendicular to two vectors, use the cross product rather than the dot product.

:::{admonition} Reference — Vector product
:class: formula

$$
\mathbf A\times\mathbf B=
\begin{pmatrix}
A_yB_z-A_zB_y\\
A_zB_x-A_xB_z\\
A_xB_y-A_yB_x
\end{pmatrix}.
$$

Its magnitude is $AB\sin\gamma$ for nonzero vectors; its direction, when nonzero, is perpendicular to both vectors by the right-hand rule (curl from $\mathbf A$ toward $\mathbf B$). It vanishes for parallel or antiparallel vectors and when either vector is zero.
:::

A determinant mnemonic places the basis vectors in the first row and component triples in the remaining rows:

$$
\mathbf A\times\mathbf B=
\begin{vmatrix}
\hat{\mathbf x}&\hat{\mathbf y}&\hat{\mathbf z}\\
A_x&A_y&A_z\\
B_x&B_y&B_z
\end{vmatrix}.
$$

Expand the first row with signs $+,-,+$. In particular,

$$
\begin{aligned}
\hat{\mathbf x}\times\hat{\mathbf y}&=\hat{\mathbf z},&
\hat{\mathbf y}\times\hat{\mathbf z}&=\hat{\mathbf x},&
\hat{\mathbf z}\times\hat{\mathbf x}&=\hat{\mathbf y}.
\end{aligned}
$$

Reversing the order reverses the sign. The cross product is distributive, but is not generally associative or commutative. The magnitude gives the area of the parallelogram formed by the two vectors; half that magnitude gives the triangle area.

:::{admonition} Example — Torque
:class: example

A force $\mathbf F=(0,10,0)\,\mathrm N$ is applied at position $\mathbf r=(0.30,0.10,0)\,\mathrm m$ relative to a pivot. Its torque is

$$
\boldsymbol\tau=\mathbf r\times\mathbf F=(0,0,3.0)\,\mathrm{N\,m}.
$$

The torque points along positive $z$. The component of $\mathbf r$ parallel to the force contributes no torque. Although torque has the same dimensions as energy, torque is an axial vector, not energy.
:::

## Three-vector products

The scalar triple product $\mathbf A\cdot(\mathbf B\times\mathbf C)$ is the signed volume of the parallelepiped spanned by the vectors. Its absolute value is ordinary volume. Cyclic permutations preserve sign; interchanging two vectors reverses it. A zero value means the vectors are linearly dependent.

The vector triple product obeys

$$
\mathbf A\times(\mathbf B\times\mathbf C)
=\mathbf B(\mathbf A\cdot\mathbf C)
-\mathbf C(\mathbf A\cdot\mathbf B).
$$

This follows by substituting the component formula twice and collecting terms. The order of the vectors matters.

## Practice problems

::::{admonition} Practice problem 1 — Magnitude and unit vector
:class: exercise practice

Find the magnitude and unit vector of $(2,-3,6)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Square and sum the components to find $|\mathbf A|=\sqrt{4+9+36}=7$. Divide each component by this magnitude to obtain the unit vector $(2,-3,6)/7$.
```
::::

::::{admonition} Practice problem 2 — Displacement
:class: exercise practice

Find displacement from $(1,2,3)$ to $(-2,4,7)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Subtract the initial position from the final position component by component:

$$
(-2-1,4-2,7-3)=(-3,2,4).
$$
```
::::

::::{admonition} Practice problem 3 — Vector arithmetic
:class: exercise practice

With $\mathbf A=(2,1,-3)$ and $\mathbf B=(-1,4,2)$ find $\mathbf A+\mathbf B$ and $2\mathbf A-\mathbf B$.

```{dropdown} Solution
:class-container: etamu-dropdown

Add corresponding components to obtain $\mathbf A+\mathbf B=(1,5,-1)$. First double each component of $\mathbf A$, then subtract $\mathbf B$ to get $2\mathbf A-\mathbf B=(5,-2,-8)$.
```
::::

::::{admonition} Practice problem 4 — Force components
:class: exercise practice

Resolve a force of $12\,\mathrm N$ at $150^\circ$ from positive $x$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $F_x=12\cos150^\circ$ and $F_y=12\sin150^\circ$, in newtons. The angle is in quadrant II, so the horizontal component is negative and the vertical component positive: $(-6\sqrt3,6)\,\mathrm N$.
```
::::

::::{admonition} Practice problem 5 — Dot product
:class: exercise practice

Find the dot product of $(2,1,-3)$ and $(-1,4,2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Multiply corresponding components and add the products: $2(-1)+1(4)+(-3)(2)=-4$. The result is a scalar.
```
::::

::::{admonition} Practice problem 6 — Angle between vectors
:class: exercise practice

Find the angle between $(1,1,0)$ and $(1,0,1)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The dot product is $1$ and both magnitudes are $\sqrt2$. Thus $\cos\gamma=1/(\sqrt2\sqrt2)=1/2$, giving $\gamma=60^\circ$.
```
::::

::::{admonition} Practice problem 7 — Projection and perpendicular remainder
:class: exercise practice

Project $(3,4,0)$ onto $(1,2,0)$, and find the perpendicular remainder.

```{dropdown} Solution
:class-container: etamu-dropdown

Let $\mathbf A=(3,4,0)$ and $\mathbf B=(1,2,0)$. The projection coefficient is $(\mathbf A\cdot\mathbf B)/(\mathbf B\cdot\mathbf B)=11/5$. Hence the projection is $(11/5,22/5,0)$. Subtract it from $\mathbf A$ to obtain $(4/5,-2/5,0)$, whose dot product with $\mathbf B$ is zero.
```
::::

::::{admonition} Practice problem 8 — Work
:class: exercise practice

A force $(5,-2,0)\,\mathrm N$ acts through $(2,3,0)\,\mathrm m$. Find the work.

```{dropdown} Solution
:class-container: etamu-dropdown

Work is the dot product of force and displacement: $W=5(2)+(-2)(3)+0=4\,\mathrm J$. The negative contribution from the second component reduces the total.
```
::::

::::{admonition} Practice problem 9 — Cross product and orthogonality
:class: exercise practice

Find $(1,2,3)\times(4,-1,2)$ and verify orthogonality to the first vector.

```{dropdown} Solution
:class-container: etamu-dropdown

Apply the component formula for the cross product to obtain

$$
\begin{aligned}
&(2\cdot2-3(-1),\,3\cdot4-1\cdot2,\,1(-1)-2\cdot4)\\
&\qquad=(7,10,-9).
\end{aligned}
$$

Its dot product with the first vector is $7+20-27=0$, confirming orthogonality.
```
::::

::::{admonition} Practice problem 10 — Triangle area
:class: exercise practice

Find the triangle area spanned by $(3,0,0)$ and $(0,4,0)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The cross product is $(0,0,12)$, whose magnitude is the parallelogram area. The triangle occupies half that area, so its area is $6$ square units.
```
::::

::::{admonition} Practice problem 11 — Torque
:class: exercise practice

A force $(0,0,-6)\,\mathrm N$ acts at $(0,0.5,0)\,\mathrm m$. Find torque.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $\boldsymbol\tau=\mathbf r\times\mathbf F$. Only the $x$ component survives: $\tau_x=0.5(-6)=-3\,\mathrm{N\,m}$. Thus $\boldsymbol\tau=(-3,0,0)\,\mathrm{N\,m}$.
```
::::

::::{admonition} Practice problem 12 — Basis-vector cross product
:class: exercise practice

Find $\hat{\mathbf z}\times\hat{\mathbf y}$.

```{dropdown} Solution
:class-container: etamu-dropdown

The cyclic identity is $\hat{\mathbf y}\times\hat{\mathbf z}=\hat{\mathbf x}$. Reversing the factors reverses the sign, giving $-\hat{\mathbf x}$.
```
::::

::::{admonition} Practice problem 13 — Signed and unsigned volumes
:class: exercise practice

Find the signed and unsigned volumes spanned in order by $(2,0,0),(0,0,3),(0,4,0)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The cross product of the second and third vectors is $(-12,0,0)$. Dotting with the first gives signed volume $-24$. The ordinary volume is its absolute value, $24$ cubic units.
```
::::

::::{admonition} Practice problem 14 — Vector triple product
:class: exercise practice

Evaluate $\hat{\mathbf x}\times(\hat{\mathbf x}\times\hat{\mathbf y})$ using the triple-product identity.

```{dropdown} Solution
:class-container: etamu-dropdown

Use

$$
\mathbf A\times(\mathbf B\times\mathbf C)=\mathbf B(\mathbf A\cdot\mathbf C)-\mathbf C(\mathbf A\cdot\mathbf B).
$$

Here the dot products are zero and one, respectively, so the result is $-\hat{\mathbf y}$.
```
::::

