(foundations-dimensions)=
# Dimensional analysis

Physical quantities carry dimensions as well as numerical values. Dimensional analysis constrains possible equations and helps detect algebraic mistakes before numerical substitution.

## Dimensions and units

Dimensions describe the type of quantity, whereas units specify a measurement scale. Write $[q]$ for the dimensions of $q$. Length, mass and time have dimensions $L$, $M$ and $T$ respectively. Meters and centimeters are different units of the same dimension.

| Quantity | Dimensions | SI unit |
|---|---|---|
| Velocity | $LT^{-1}$ | $\mathrm{m/s}$ |
| Acceleration | $LT^{-2}$ | $\mathrm{m/s^2}$ |
| Force | $MLT^{-2}$ | $\mathrm N$ |
| Energy | $ML^2T^{-2}$ | $\mathrm J$ |
| Power | $ML^2T^{-3}$ | $\mathrm W$ |

## Dimensional homogeneity

Terms that are added or equated must have the same dimensions. Products and quotients combine dimensions algebraically. For example, in $x=x_0+v_0t+at^2/2$, every term has dimensions of length.

:::{admonition} Example — Checking a proposed equation
:class: example

The expression $v^2=v_0^2+2at$ is dimensionally inconsistent: the first two terms have dimensions $L^2T^{-2}$ but $at$ has dimensions $LT^{-1}$. Replacing time by displacement gives the dimensionally consistent expression $v^2=v_0^2+2a\Delta x$. Dimensional consistency alone does not prove the equation; this kinematic result requires constant acceleration.
:::

## Dimensionless quantities

Arguments of exponential, logarithmic and trigonometric functions must be dimensionless. For exponential decay $N=N_0e^{-\lambda t}$, the decay constant has dimensions $T^{-1}$. A logarithm of a physical length can be expressed as $\ln(x/x_0)$, where $x_0$ is a reference length and $x/x_0>0$.

Angles in radians are dimensionless ratios of arc length to radius; the unit label radian remains useful for clarity.

## Finding possible scaling laws

Suppose a pendulum period depends only on length $\ell$ and gravitational acceleration $g$, through $P=C\ell^a g^b$, with dimensionless $C$. Matching dimensions gives

\begin{align}
T&=L^{a+b}T^{-2b},\\
a+b&=0, & -2b&=1.
\end{align}

Thus $a=1/2$ and $b=-1/2$, so $P=C\sqrt{\ell/g}$. Dimensional analysis cannot determine $C$ or rule out dependence on a dimensionless amplitude. The small-amplitude ideal pendulum has $C=2\pi$; that value requires further physical analysis.

## Unit conversions

Multiply by conversion factors equal to one, retaining units until they cancel. For instance,

$$
72\,\mathrm{km/h}\,(1000\,\mathrm m/1\,\mathrm{km})(1\,\mathrm h/3600\,\mathrm s)=20\,\mathrm{m/s}.
$$

## Practice problems

::::{admonition} Practice problem 1 — Momentum
:class: exercise practice

Find the dimensions and SI units of momentum $p=mv$.

```{dropdown} Solution
:class-container: etamu-dropdown

Multiply mass by velocity: $[p]=MLT^{-1}$. The SI unit is $\mathrm{kg\,m/s}$.
```
::::

::::{admonition} Practice problem 2 — Spring constant
:class: exercise practice

Find the dimensions of $k$ in $F=-kx$.

```{dropdown} Solution
:class-container: etamu-dropdown

Divide force dimensions by length: $[k]=MT^{-2}$. Its SI unit is $\mathrm{N/m}$.
```
::::

::::{admonition} Practice problem 3 — Exponential argument
:class: exercise practice

For $A=A_0e^{-bt^2}$, find the dimensions of $b$.

```{dropdown} Solution
:class-container: etamu-dropdown

The exponent must be dimensionless, so $[b]T^2=1$. Therefore $[b]=T^{-2}$.
```
::::

::::{admonition} Practice problem 4 — Gravitational constant
:class: exercise practice

Find the dimensions of $G$ in $F=Gm_1m_2/r^2$.

```{dropdown} Solution
:class-container: etamu-dropdown

Rearrange to $G=Fr^2/(m_1m_2)$. Combining dimensions gives $M^{-1}L^3T^{-2}$.
```
::::

::::{admonition} Practice problem 5 — Speed conversion
:class: exercise practice

Convert $90\,\mathrm{km/h}$ to meters per second.

```{dropdown} Solution
:class-container: etamu-dropdown

Multiply by $1000/3600$ with the corresponding unit conversion factors. The speed is $25\,\mathrm{m/s}$.
```
::::

::::{admonition} Practice problem 6 — Energy scaling
:class: exercise practice

Assume kinetic energy scales as $E=Cm^av^b$ with dimensionless $C$. Determine $a,b$.

```{dropdown} Solution
:class-container: etamu-dropdown

Match $ML^2T^{-2}=M^aL^bT^{-b}$. The exponents are $a=1$, $b=2$. The coefficient $C$ cannot be determined by dimensions alone.
```
::::
