(foundations-cumulative)=
## Cumulative practice

These problems combine algebra, geometry, physical modeling and approximation. Identify the relevant assumptions and mathematical domain (the allowed inputs) before calculating; check units and signs afterward.

Choose the mathematical representation before substituting numbers. For multi-step problems, carry exact expressions through intermediate steps and round only the final result. Compare the result with the expected direction, scale and physical units.

### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Projection and work**

A constant force $(3,4)\,\mathrm N$ acts through displacement $(2,-1)\,\mathrm m$. Find work and the signed force component along displacement.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Take the dot product: $W=6-4=2\,\mathrm J$. Divide by displacement magnitude $\sqrt5\,\mathrm m$ to obtain $2/\sqrt5\,\mathrm N$.
```

**2. Optical approximation**

A ray travels an axial distance $8\,\mathrm m$ at $2^\circ$ to the axis. Estimate its transverse displacement and compare with the exact expression.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Convert to radians: $\theta=\pi/90$. Then $8\theta\approx0.27925\,\mathrm m$, compared with $8\tan(\pi/90)\approx0.27937\,\mathrm m$.
```

**3. Discrete accumulation**

A force model $F_k=2k\,\mathrm N$ acts over five successive steps of length $0.2\,\mathrm m$. Find total work.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Sum the products:

$$
W=0.4\sum_{k=1}^5 k\,\mathrm J=0.4(15)\,\mathrm J=6\,\mathrm J.
$$
```

::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Displacement and direction**

A displacement is $(-3,4)\,\mathrm m$. Find its length and azimuth in $[0,2\pi)$.

**2. Decay model**

A quantity follows $N=N_0e^{-kt}$ and halves in $4\,\mathrm s$. Find $k$ and the fraction remaining at $12\,\mathrm s$.

**3. Complex rotation**

Multiply $3+4i$ by $i$ and find the resulting modulus and principal argument.

**4. Scaling and dimensions**

Assume an orbital period scales as $P=C r^a(GM)^b$, where $[GM]=L^3T^{-2}$. Determine the exponents and the period ratio when radius doubles.

**5. Average rate and physical domain**

A height model is $h(t)=12\,\mathrm m-(3\,\mathrm{m/s^2})t^2$. Find impact time and average velocity from release to impact.

```{dropdown} Answers
:class-container: etamu-dropdown

1. $5\,\mathrm m$; $\pi-\tan^{-1}(4/3)\approx2.214\,\mathrm{rad}$.

2. $k=\ln2/(4\,\mathrm s)$; $1/8$.

3. $-4+3i$; modulus $5$; argument $\pi-\tan^{-1}(3/4)$.

4. $a=3/2$, $b=-1/2$; ratio $2^{3/2}$.

5. $2\,\mathrm s$; $-6\,\mathrm{m/s}$.
```
::::

