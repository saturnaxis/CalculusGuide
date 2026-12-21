(foundations-dimensions)=
## Dimensional analysis

Physical quantities carry dimensions as well as numerical values. Dimensional analysis constrains possible equations and helps detect algebraic mistakes before numerical substitution.

Dimensional analysis is a necessary consistency check, not a substitute for a physical law. Distinct quantities can share dimensions, and dimensionless factors cannot generally be determined from units alone.

### Dimensions and units

Dimensions describe the type of quantity, whereas units specify a measurement scale. Write $[q]$ for the dimensions of $q$. Length, mass and time have dimensions $L$, $M$ and $T$ respectively. Meters and centimeters are different units of the same dimension.

| Quantity | Dimensions | SI unit |
|---|---|---|
| Velocity | $LT^{-1}$ | $\mathrm{m/s}$ |
| Acceleration | $LT^{-2}$ | $\mathrm{m/s^2}$ |
| Force | $MLT^{-2}$ | $\mathrm N$ |
| Energy | $ML^2T^{-2}$ | $\mathrm J$ |
| Power | $ML^2T^{-3}$ | $\mathrm W$ |

### Dimensional homogeneity

Terms that are added or equated must have the same dimensions. Products and quotients combine dimensions algebraically. For example, in $x=x_0+v_0t+at^2/2$, every term has dimensions of length.

```{admonition} Example — Checking a proposed equation
:class: example

The expression $v^2=v_0^2+2at$ is dimensionally inconsistent. Compare the dimensions:

$$
\begin{aligned}
[v^2]=[v_0^2]&=L^2T^{-2},\\
[at]&=LT^{-1},\\
[a\Delta x]&=L^2T^{-2}.
\end{aligned}
$$

Replacing time by displacement gives the dimensionally consistent expression

$$
v^2=v_0^2+2a\Delta x.
$$

Dimensional consistency alone does not prove the equation; this kinematic result, which describes motion without specifying its causes, requires constant acceleration.
```

### Dimensionless quantities

Arguments of exponential, logarithmic and trigonometric functions must be dimensionless. For exponential decay $N=N_0e^{-\lambda t}$, the decay constant has dimensions $T^{-1}$. A logarithm of a physical length can be expressed as $\ln(x/x_0)$, where $x_0$ is a reference length and $x/x_0>0$.

Angles in radians are dimensionless ratios of arc length to radius; the unit label radian remains useful for clarity.

### Finding possible scaling laws

Suppose a pendulum period depends only on length $\ell$ and gravitational acceleration $g$, through $P=C\ell^a g^b$, with dimensionless $C$. Matching dimensions gives

\begin{align}
T&=L^{a+b}T^{-2b},\\
a+b&=0, & -2b&=1.
\end{align}

Solving the exponent equations gives

$$
\begin{aligned}
a&=1/2,&b&=-1/2,\\
P&=C\sqrt{\ell/g}.
\end{aligned}
$$

Dimensional analysis cannot determine $C$ or rule out dependence on a dimensionless amplitude. The small-amplitude ideal pendulum has $C=2\pi$; that value requires further physical analysis.

### Unit conversions

Multiply by conversion factors equal to one, retaining units until they cancel. For instance,

$$
72\,\mathrm{km/h}\,(1000\,\mathrm m/1\,\mathrm{km})(1\,\mathrm h/3600\,\mathrm s)=20\,\mathrm{m/s}.
$$

### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Spring constant**

Find the dimensions of $k$ in $F=-kx$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Divide force dimensions by length: $[k]=MT^{-2}$. Its SI unit is $\mathrm{N/m}$.
```

**2. Gravitational constant**

Find the dimensions of $G$ in $F=Gm_1m_2/r^2$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Rearrange to $G=Fr^2/(m_1m_2)$. Combining dimensions gives $M^{-1}L^3T^{-2}$.
```

````

````{admonition} Independent practice problems
:class: exercise practice

**1. Momentum**

Find the dimensions and SI units of momentum $p=mv$.

**2. Exponential argument**

For $A=A_0e^{-bt^2}$, find the dimensions of $b$.

**3. Speed conversion**

Convert $90\,\mathrm{km/h}$ to meters per second.

**4. Energy scaling**

Assume kinetic energy scales as $E=Cm^av^b$ with dimensionless $C$. Determine $a,b$.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $MLT^{-1}$; $\mathrm{kg\,m/s}$.

2. $T^{-2}$.

3. $25\,\mathrm{m/s}$.

4. $a=1$, $b=2$.
```
````
