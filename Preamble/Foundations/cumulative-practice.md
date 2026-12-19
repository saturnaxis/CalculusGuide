(foundations-cumulative)=
# Cumulative practice

These problems combine algebra, geometry, physical modeling and approximation. Identify the relevant assumptions and mathematical domain before calculating; check units and signs afterward.

## Practice problems

::::{admonition} Practice problem 1 — Displacement and direction
:class: exercise practice

A displacement is $(-3,4)\,\mathrm m$. Find its length and azimuth in $[0,2\pi)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The length is $\sqrt{9+16}=5\,\mathrm m$. The point is in quadrant II, so

$$
\phi=\pi-\tan^{-1}(4/3)\approx2.214\,\mathrm{rad}.
$$
```
::::

::::{admonition} Practice problem 2 — Projection and work
:class: exercise practice

A constant force $(3,4)\,\mathrm N$ acts through displacement $(2,-1)\,\mathrm m$. Find work and the signed force component along displacement.

```{dropdown} Solution
:class-container: etamu-dropdown

Take the dot product: $W=6-4=2\,\mathrm J$. Divide by displacement magnitude $\sqrt5\,\mathrm m$ to obtain $2/\sqrt5\,\mathrm N$.
```
::::

::::{admonition} Practice problem 3 — Decay model
:class: exercise practice

A quantity follows $N=N_0e^{-kt}$ and halves in $4\,\mathrm s$. Find $k$ and the fraction remaining at $12\,\mathrm s$.

```{dropdown} Solution
:class-container: etamu-dropdown

Taking logarithms gives $k=\ln2/(4\,\mathrm s)$. Three half-lives elapse, leaving $(1/2)^3=1/8$.
```
::::

::::{admonition} Practice problem 4 — Optical approximation
:class: exercise practice

A ray travels an axial distance $8\,\mathrm m$ at $2^\circ$ to the axis. Estimate its transverse displacement and compare with the exact expression.

```{dropdown} Solution
:class-container: etamu-dropdown

Convert to radians: $\theta=\pi/90$. Then $8\theta\approx0.27925\,\mathrm m$, compared with $8\tan(\pi/90)\approx0.27937\,\mathrm m$.
```
::::

::::{admonition} Practice problem 5 — Complex rotation
:class: exercise practice

Multiply $3+4i$ by $i$ and find the resulting modulus and principal argument.

```{dropdown} Solution
:class-container: etamu-dropdown

Distribute using $i^2=-1$: $-4+3i$. Its modulus is $5$ and its quadrant-II argument is $\pi-\tan^{-1}(3/4)$.
```
::::

::::{admonition} Practice problem 6 — Discrete accumulation
:class: exercise practice

A force model $F_k=2k\,\mathrm N$ acts over five successive steps of length $0.2\,\mathrm m$. Find total work.

```{dropdown} Solution
:class-container: etamu-dropdown

Sum the products:

$$
W=0.4\sum_{k=1}^5 k\,\mathrm J=0.4(15)\,\mathrm J=6\,\mathrm J.
$$
```
::::

::::{admonition} Practice problem 7 — Scaling and dimensions
:class: exercise practice

Assume an orbital period scales as $P=C r^a(GM)^b$, where $[GM]=L^3T^{-2}$. Determine the exponents and the period ratio when radius doubles.

```{dropdown} Solution
:class-container: etamu-dropdown

Match $T=L^{a+3b}T^{-2b}$, so $b=-1/2$ and $a=3/2$. Doubling radius multiplies period by $2^{3/2}$; dimensions alone cannot determine $C$.
```
::::

::::{admonition} Practice problem 8 — Average rate and physical domain
:class: exercise practice

A height model is $h(t)=12\,\mathrm m-(3\,\mathrm{m/s^2})t^2$. Find impact time and average velocity from release to impact.

```{dropdown} Solution
:class-container: etamu-dropdown

Set $h=0$ and choose the positive root $t=2\,\mathrm s$. The average velocity is $(0-12)\,\mathrm m/(2\,\mathrm s)=-6\,\mathrm{m/s}$. The free-flight domain ends at impact.
```
::::

