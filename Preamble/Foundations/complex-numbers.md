(foundations-complex)=
## Complex numbers and Euler form

Complex numbers organize rotations, oscillations, AC circuit quantities and quantum amplitudes. They extend real arithmetic without abandoning its algebraic rules. The imaginary unit satisfies $i^2=-1$; electrical engineering often uses $j$ instead to avoid confusion with electric current.

Cartesian form is convenient for addition, whereas polar form exposes magnitude and rotation. The argument, or angle measured from the positive real axis, is defined only up to whole revolutions for a nonzero complex number; zero has no defined argument. Choose a principal interval, a specified range of angles that selects one representative of each direction, when a unique representative is needed.

### Cartesian form and arithmetic

A complex number is $z=a+ib$ with real $a,b$. Its real and imaginary parts are $\operatorname{Re}z=a$ and $\operatorname{Im}z=b$. In the complex plane it is represented by the point $(a,b)$.

For $z=a+ib$ and $w=c+id$,

$$
\begin{aligned}
z+w&=(a+c)+i(b+d),& z-w&=(a-c)+i(b-d),\\
zw&=(ac-bd)+i(ad+bc).
\end{aligned}
$$

The last rule follows by distributing terms and using $i^2=-1$. Complex multiplication is not a dot or cross product of the corresponding plane vectors.

Conjugation reflects a complex number across the real axis, while the modulus (magnitude) measures its distance from the origin:

$$
\begin{aligned}
\bar z&=a-ib,& |z|&=\sqrt{a^2+b^2},\\
z\bar z&=|z|^2,& |zw|&=|z||w|.
\end{aligned}
$$

For $w\ne0$, division can be expressed using the conjugate:

$$
\frac zw=\frac{z\bar w}{|w|^2}
=\frac{ac+bd+i(bc-ad)}{c^2+d^2}.
$$

Conjugation also distributes over multiplication: $\overline{zw}=\bar z\bar w$.

:::{admonition} Example — Divide using a conjugate
:class: example

$$
\frac{3+4i}{1-2i}
=\frac{(3+4i)(1+2i)}{5}
=-1+2i.
$$

Multiplying this result by $1-2i$ recovers $3+4i$.
:::

### Polar form and argument

:::{figure} ../../_static/figures/complex-polar.png
:alt: Complex number with real and imaginary projections, modulus and argument.
:width: 440px

The modulus and argument describe the same complex number as its real and imaginary parts.
:::

For $z\ne0$ write $z=r(\cos\phi+i\sin\phi)$, where $r=|z|$ and $\phi$ is an argument. The Cartesian and polar conversions are

$$
\begin{aligned}
a&=r\cos\phi,& r&=\sqrt{a^2+b^2},\\
b&=r\sin\phi,& \phi_0&=\tan^{-1}\left(b/a\right)\quad\text{(before correction)}.
\end{aligned}
$$

Apply the {ref}`quadrant corrections <trig-quadrants>` to the inverse tangent, including the axis cases. All arguments differ by integer multiples of $2\pi$. For the principal convention $-\pi<\operatorname{Arg}z\le\pi$, subtract $2\pi$ from a corrected direction greater than $\pi$. At $z=0$ the argument is undefined.

(euler-form)=
### Euler's formula

Polar form separates magnitude from direction. Euler notation expresses the same two projections using a single complex exponential.

:::{admonition} Reference — Euler form
:class: formula

$$
\begin{aligned}
\boxed{e^{i\phi}=\cos\phi+i\sin\phi}\\
z=re^{i\phi},\qquad \bar z=re^{-i\phi}.
\end{aligned}
$$

For real $\phi$, $|e^{i\phi}|=1$. The angle is dimensionless and in radians.
:::

Here Euler form is introduced through its trigonometric representation. A later chapter on power series will justify the identity by separating even and odd powers in the exponential series. The {ref}`trigonometric identities <foundations-trig-identities>` already establish why this notation is useful:

$$
\begin{aligned}
(\cos A+i\sin A)(\cos B+i\sin B)
&=(\cos A\cos B-\sin A\sin B)\\
&\quad+i(\sin A\cos B+\cos A\sin B)\\
&=\cos(A+B)+i\sin(A+B).
\end{aligned}
$$

Thus exponential multiplication agrees with composition of rotations. Multiplication by $i=e^{i\pi/2}$ rotates counterclockwise through $90^\circ$; multiplication by $-i$ rotates clockwise.

Adding and subtracting Euler forms for $\phi$ and $-\phi$ gives a useful reference pair:

$$
\cos\phi=\frac{e^{i\phi}+e^{-i\phi}}{2},
\qquad
\sin\phi=\frac{e^{i\phi}-e^{-i\phi}}{2i}.
$$

Expanding the product of two cosine expressions and grouping conjugates yields

$$
2\cos A\cos B=\cos(A+B)+\cos(A-B).
$$

The exponential notation is another route to the product-to-sum identities.

### Products, powers and roots

:::{figure} ../../_static/figures/complex-rotation.png
:alt: Multiplication by i rotates a complex number counterclockwise by a right angle.
:width: 440px

Multiplication by $i$ preserves the modulus and adds $\pi/2$ to the argument.
:::

For $z=re^{i\alpha}$ and $w=se^{i\beta}$ with $r,s>0$,

$$
zw=rse^{i(\alpha+\beta)},\qquad
z/w=(r/s)e^{i(\alpha-\beta)}.
$$

Multiplication scales magnitudes and adds angles; division divides magnitudes and subtracts angles.

De Moivre's formula for integer $n$ is

$$
(\cos\phi+i\sin\phi)^n=\cos(n\phi)+i\sin(n\phi)=e^{in\phi}.
$$

It follows by repeated multiplication for nonnegative integers and inversion for negative integers. Consequently, for $z=re^{i\phi}\ne0$ and positive integer $n$, the distinct $n$th roots are

$$
w_k=r^{1/n}e^{i(\phi+2\pi k)/n},
\qquad k=0,1,\ldots,n-1.
$$

They lie equally spaced on a circle of radius $r^{1/n}$. The only root of zero is zero. Fractional complex powers require branch choices; this formula lists all roots instead of assuming a unique one.

:::{admonition} Example — Roots of negative one
:class: example

Write $-1=e^{i\pi}$. Its square roots are $e^{i\pi/2}=i$ and $e^{i3\pi/2}=-i$. For fourth roots, divide $\pi+2\pi k$ by four, giving directions $\pi/4$, $3\pi/4$, $5\pi/4$, $7\pi/4$ on the unit circle.
:::

(complex-phasors)=
### Phasors and harmonic motion

A real sinusoid with angular frequency $\omega$ can be represented by the real part of a rotating complex quantity,

$$
q(t)=\operatorname{Re}\{Ce^{i\omega t}\},\qquad C=Ae^{i\phi},\quad A\ge0.
$$

The constant complex amplitude $C$ is called a phasor. With this positive-exponential convention, $q(t)=A\cos(\omega t+\phi)$. A negative-exponential convention is also common; keep signs consistent. The physical real quantity is the real part, not the complex exponential itself.

At fixed frequency, addition becomes ordinary complex addition. The sum of complex representations is $(C_1+C_2)e^{i\omega t}$. Different frequencies cannot be combined into a single constant phasor; see {ref}`applications of trigonometry <foundations-trig-applications>` for beats.

:::{admonition} Example — Combine oscillations at one frequency
:class: example

For $q(t)=3\cos\omega t+4\sin\omega t$, the complex amplitude is $C=3-4i$ since $\operatorname{Re}\{-ie^{i\omega t}\}=\sin\omega t$. Thus $|C|=5$ and $\operatorname{Arg}C=-\tan^{-1}(4/3)$. Equivalently,

$$
q(t)=5\cos[\omega t-\tan^{-1}(4/3)].
$$
:::

::::{admonition} Interactive — Complex multiplication and phase
:class: interactive

Adjust the magnitude and phase of two complex numbers. The graph displays both factors and their product. The product magnitude is the product of magnitudes and its argument is the sum of arguments, modulo $2\pi$.

~~~{raw} html
<iframe data-auto-size class="interactive-frame" src="../../_static/interactives/complex-product.html" title="Explore complex multiplication, magnitude and phase" loading="lazy"></iframe>
<p><a href="../../_static/interactives/complex-product.html">Open the interactive separately</a>.</p>
~~~

For unit magnitudes and phases $30^\circ$ and $60^\circ$, the product is $i$. If either magnitude is zero the product is zero and its argument is undefined.
::::

Complex notation is convenient for sinusoidal circuit and electromagnetic quantities. In quantum mechanics complex amplitudes are not generally replaced by their real parts: for amplitude $\psi$, the probability density is $|\psi|^2=\psi^*\psi$ when the wave function is appropriately normalized. Complex amplitudes and real phasor representations serve different purposes.

### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Division**

Find $(4+3i)/(2-i)$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Multiply numerator and denominator by the conjugate $2+i$ to make the denominator real. The numerator becomes $8+4i+6i+3i^2=5+10i$, and the denominator is $4+1=5$. Dividing gives $1+2i$.
```

**2. Polar Euler form**

Write $-1+i$ in polar Euler form using its principal argument.

```{dropdown} Solution 2
:class-container: etamu-dropdown

The magnitude is $\sqrt{(-1)^2+1^2}=\sqrt2$. The point lies in quadrant II with reference angle $\pi/4$, so its principal argument is $3\pi/4$. Hence $z=\sqrt2 e^{i3\pi/4}$.
```

**3. Cube roots**

Find all cube roots of $8$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Write $8=8e^{i2\pi k}$. The cube roots have magnitude $2$ and arguments $2\pi k/3$. Taking $k=0,1,2$ gives $2$, $-1+i\sqrt3$, and $-1-i\sqrt3$.
```

**4. Harmonic amplitude and phase**

Convert $\cos\omega t-\sqrt3\sin\omega t$ to a single positive-amplitude cosine.

```{dropdown} Solution 4
:class-container: etamu-dropdown

Expand $A\cos(\omega t+\phi)$ using the cosine addition formula. Matching coefficients gives $A\cos\phi=1$ and $A\sin\phi=\sqrt3$. Thus $A=2$ and $\phi=\pi/3$, giving $2\cos(\omega t+\pi/3)$.
```

::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Addition**

Simplify $(2+3i)+(4-5i)$.

**2. Multiplication**

Find $(2+3i)(4-5i)$.

**3. Conjugate and magnitude**

Find $\bar z$ and $|z|$ for $z=-5+12i$.

**4. Cartesian form**

Write $2e^{-i\pi/3}$ in Cartesian form.

**5. Euler identity**

Evaluate $e^{i\pi}+1$.

**6. De Moivre’s formula**

Find $(1+i)^4$ using De Moivre's formula.

**7. Multiplication in Euler form**

Find $e^{i\pi/6}e^{i2\pi/3}$ in Cartesian form.

**8. Phasor cancellation**

Two equal-magnitude phasors have phases $0$ and $\pi$. Find their sum.

**9. Real part of a complex oscillation**

For $C=2-i$, find $\operatorname{Re}(Ce^{i\omega t})$.

**10. Interference of complex amplitudes**

If two complex amplitudes are $1$ and $i$, compare $|1+i|^2$ with $|1|^2+|i|^2$; repeat for two amplitudes of $1$.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $6-2i$.

2. $23+2i$.

3. $\bar z=-5-12i$; $|z|=13$.

4. $1-i\sqrt3$.

5. $0$.

6. $-4$.

7. $-\sqrt3/2+i/2$.

8. $0$.

9. $2\cos\omega t+\sin\omega t$.

10. $2=2$; $4>2$.
```
::::
