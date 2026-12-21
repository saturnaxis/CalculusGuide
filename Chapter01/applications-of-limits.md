(limits-applications)=
## Applications of Limits

Limits connect finite measurements with instantaneous rates, local approximations and the limiting behavior of physical models. The applications below use the analytical methods developed earlier in this chapter, without requiring differentiation or integration rules.

(limits-applications-rates)=
### Instantaneous rates of change

The difference quotient introduced in [Introduction to Limits](#limits-introduction) applies to quantities other than position. If $Q(t)$ denotes the cumulative signed charge transferred through a surface, the average electric current over a nonzero time increment $h$ is

$$
\bar I=\frac{Q(t+h)-Q(t)}{h}.
$$

The instantaneous current is defined by the finite limit, when it exists,

$$
I(t)=\lim_{h\to0}\frac{Q(t+h)-Q(t)}{h}.
$$

Its SI unit is the ampere (A), equivalent to a coulomb per second. The sign depends on the chosen positive direction of charge transfer. At an interior time, the limit requires agreement of approaches from both sides.

```{admonition} Example — Instantaneous electric current
:class: example

Suppose the transferred charge is modeled by $Q(t)=Q_0+At^2$, where $A=0.30\,\mathrm{C/s^2}$. Determine the instantaneous current at $t=2.0\,\mathrm{s}$.

First simplify the quotient for $h\ne0$:

$$
\begin{aligned}
\frac{Q(t+h)-Q(t)}{h}
&=\frac{A[(t+h)^2-t^2]}{h}\\
&=A(2t+h).
\end{aligned}
$$

The limit of the simplified expression is

$$
I(t)=\lim_{h\to0}A(2t+h)=2At.
$$

Substituting the specified values gives

$$
I(2.0\,\mathrm{s})=2(0.30\,\mathrm{C/s^2})(2.0\,\mathrm{s})=1.2\,\mathrm{A}.
$$

The positive sign indicates charge transfer in the chosen positive direction. The constant $Q_0$ does not affect the rate.
```

#### Energy transfer and power

If $E(t)$ represents cumulative signed energy transfer, instantaneous power is defined similarly:

$$
P(t)=\lim_{h\to0}\frac{E(t+h)-E(t)}{h}.
$$

Power has units of watts (W), or joules per second. For the model $E(t)=Bt^3$, with $B=1\,\mathrm{J/s^3}$, expansion and cancellation for nonzero $h$ give

$$
\frac{E(t+h)-E(t)}{h}=B(3t^2+3th+h^2).
$$

At $t=1\,\mathrm{s}$ the limiting power is $3\,\mathrm{W}$. The secant slopes for time increments of either sign approach this same value. A finite interval measures an average rate, not necessarily the instantaneous rate at either endpoint.

```{figure} ../_static/figures/limits-energy-rate.png
:alt: Energy versus time with secants through the point at one second and a limiting tangent; average power approaches three watts from both sides as the time increment approaches zero.
:width: 760px

For $E(t)=Bt^3$, secant slopes approach the tangent slope at $t=1\,\mathrm{s}$. The right panel shows the average power for nonzero increments and its limiting value (open marker at zero).
```

(limits-applications-local)=
### Local linear approximations

A local response coefficient describes the limiting change in an output per unit change in an input near a reference state. For an output $F(u)$, suppose the finite limit

$$
K=\lim_{h\to0}\frac{F(u_0+h)-F(u_0)}{h}
$$

exists. Then the change in output can be approximated near $u_0$ by

$$
F(u_0+h)-F(u_0)\approx Kh.
$$

The residual, or difference between the exact change and the linear approximation, divided by $h$ tends to zero. This follows directly by subtracting $K$ from the difference quotient. A local linear approximation need not describe the response accurately over a large interval; its usefulness depends on the magnitude of the neglected terms.

```{admonition} Example — Thermal expansion of a square plate
:class: example

A freely expanding square plate has initial side length $L_0=0.50\,\mathrm{m}$. Assume isotropic expansion (the same in every direction) with constant linear expansion coefficient $\alpha=12\times10^{-6}\,\mathrm{K^{-1}}$ in the supplied model

$$
L=L_0(1+\alpha\Delta T).
$$

Find the limiting fractional area change per unit temperature change and compare the linear approximation with the exact change predicted by this model for $\Delta T=50\,\mathrm{K}$.

Let $S_0=L_0^2$ denote the initial area. Expanding the square gives

$$
\begin{aligned}
S&=S_0(1+\alpha\Delta T)^2,\\
\frac{S-S_0}{S_0}&=2\alpha\Delta T+\alpha^2(\Delta T)^2.
\end{aligned}
$$

For nonzero temperature changes, divide by $\Delta T$ and take the limit:

$$
\lim_{\Delta T\to0}\frac{S-S_0}{S_0\Delta T}
=\lim_{\Delta T\to0}(2\alpha+\alpha^2\Delta T)=2\alpha.
$$

The limiting fractional area response is $2.4\times10^{-5}\,\mathrm{K^{-1}}$. The linear approximation retains only the first term in the exact fractional change. With $\alpha\Delta T=0.0006$, the model gives

$$
\begin{aligned}
\frac{\Delta S_{\mathrm{exact}}}{S_0}&=0.00120036,\\
\frac{\Delta S_{\mathrm{linear}}}{S_0}&=0.0012.
\end{aligned}
$$

The extra digits are retained to compare the approximations. The relative error, measured against the exact area change rather than the total area, is

$$
\frac{|\Delta S_{\mathrm{exact}}-\Delta S_{\mathrm{linear}}|}{|\Delta S_{\mathrm{exact}}|}\times100\%
\approx0.030\%.
$$

The initial area cancels in this comparison. The quadratic contribution is small for the stated temperature change, so the linear approximation is accurate within the supplied model. This comparison does not account for changes in the material's expansion coefficient or other departures from the model.
```

(limits-applications-regimes)=
### Limiting regimes of physical models

A limiting regime is a range of physical conditions in which a model approaches a simpler description. Dimensionless ratios help identify such regimes independently of the choice of units. For a particle of positive rest mass $m$, special relativity supplies the momentum model

$$
\beta=\frac{v}{c},\qquad \gamma=\frac{1}{\sqrt{1-\beta^2}},\qquad p=\gamma mv,
$$

where $v$ is signed velocity along one axis, $c$ is the speed of light, and $|\beta|<1$. The classical prediction is $p_{\mathrm{cl}}=mv$. For nonzero velocity, their ratio is $\gamma$. By continuity,

$$
\lim_{\beta\to0}\frac{p}{p_{\mathrm{cl}}}=1.
$$

Both momenta approach zero as the velocity approaches zero. The ratio itself is undefined at rest, but its continuous extension has value one. At positive speeds approaching $c$, the normalized relativistic momentum $p/(mc)$ diverges to positive infinity; the endpoint is excluded from the model.

```{admonition} Example — Classical limit of relativistic momentum
:class: example

Compare the two momentum predictions at $v=0.10c$. Define the fractional excess relative to classical momentum and the relative error of the classical approximation against exact relativistic momentum, respectively:

$$
\begin{aligned}
 e_{\mathrm{cl}}&=\frac{|p-p_{\mathrm{cl}}|}{|p_{\mathrm{cl}}|}=\gamma-1,\\
 e_{\mathrm{exact}}&=\frac{|p-p_{\mathrm{cl}}|}{|p|}=1-\sqrt{1-\beta^2}.
\end{aligned}
$$

These expressions apply for nonzero velocity. Their continuous extensions at rest are both zero. Substituting $\beta=0.10$ gives

$$
\begin{aligned}
\gamma&=\frac{1}{\sqrt{0.99}}\approx1.0050378,\\
100e_{\mathrm{cl}}\%&\approx0.504\%,\\
100e_{\mathrm{exact}}\%&\approx0.501\%.
\end{aligned}
$$

The errors are dimensionless, and the mass cancels. The classical approximation is accurate to within one percent at this speed under the supplied model. The two percentages differ because their reference momenta differ; always specify the denominator when reporting a relative error.
```

`````{tab-set}
````{tab-item} Figure
```{figure} ../_static/figures/limits-relativistic-regime.png
:alt: Classical and relativistic normalized momentum and two relative error conventions versus dimensionless speed.
:width: 720px

Classical and relativistic momentum agree in the low-speed limit. The two error curves use different reference momenta; their values at zero represent continuous extensions.
```
````
````{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-relativistic-regime.html" title="Classical and relativistic momentum comparison" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-relativistic-regime.html">Open separately: Classical and relativistic momentum comparison</a>.</p>
```
````
`````

(limits-applications-sums)=
### Discrete sums and continuous systems

A continuous distribution can be approximated by dividing it into finitely many segments. For a rod of length $L$, linear mass density $\lambda(x)$ describes mass per unit length at position $x$. If the density is constant, the mass is the product of density and length. For variable density, we can bound the mass of each segment using its minimum and maximum densities.

Divide the rod into $n$ equal segments of width $\Delta x=L/n$, with endpoints $x_j=j\Delta x$. For a nondecreasing density, the left endpoint gives the minimum density and the right endpoint gives the maximum. Assuming mass is additive and bounded by the masses of uniform segments at these extreme densities, the total mass $M$ satisfies

$$
\begin{aligned}
M_n^-&=\Delta x\sum_{j=1}^{n}\lambda(x_{j-1}),\\
M_n^+&=\Delta x\sum_{j=1}^{n}\lambda(x_j),\\
M_n^-&\le M\le M_n^+.
\end{aligned}
$$

These endpoint sums have units of mass: density in kilograms per meter multiplied by length in meters. For a continuous density, the bounds converge together as the segment widths tend to zero. For the linear model below, their width decreases monotonically. If both bounds approach the same value, the Squeeze Theorem identifies the mass without requiring a formula for integration.

```{admonition} Example — Mass of a nonuniform rod
:class: example

A rod has density $\lambda(x)=\lambda_0+kx$ on $0\le x\le L$, where $\lambda_0=2\,\mathrm{kg/m}$, $k=1\,\mathrm{kg/m^2}$ and $L=3\,\mathrm{m}$. Determine its mass and the endpoint bounds for six equal segments.

Since $k\ge0$, the density is nondecreasing. Using the finite sum of consecutive integers, the right endpoint estimate is

$$
\begin{aligned}
M_n^+&=\frac{L}{n}\sum_{j=1}^n\left(\lambda_0+\frac{kjL}{n}\right)\\
&=\lambda_0 L+\frac{kL^2}{n^2}\frac{n(n+1)}{2}\\
&=\lambda_0 L+\frac{kL^2}{2}\left(1+\frac1n\right).
\end{aligned}
$$

The left endpoint sum uses the indices $0$ through $n-1$, giving

$$
M_n^-=\lambda_0 L+\frac{kL^2}{2}\left(1-\frac1n\right).
$$

Both expressions approach the same value as $n$ increases without bound. The Squeeze Theorem therefore gives

$$
M=\lambda_0 L+\frac{kL^2}{2}.
$$

Substituting the supplied parameters gives $M=10.5\,\mathrm{kg}$. For six segments, the bounds are

$$
9.75\,\mathrm{kg}\le M\le11.25\,\mathrm{kg}.
$$

The width of the bounding interval is $kL^2/n$, and each endpoint estimate differs from the limiting mass by $kL^2/(2n)$. These are exact statements for the supplied linear density model, not general error formulas for arbitrary density profiles.
```

`````{tab-set}
````{tab-item} Figure
```{figure} ../_static/figures/limits-mass-sums.png
:name: fig-limits-mass-sums
:alt: Left and right endpoint rectangles for a linearly increasing rod density, with mass bounds converging as subdivision count increases.

Endpoint rectangles bound the mass of the rod. Their summed areas have units of kilograms; the lower and upper estimates approach the same mass.
```
````
````{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-mass-sums.html" title="Nonuniform rod mass bounds" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-mass-sums.html">Open separately: Nonuniform rod mass bounds</a>.</p>
```
````
`````

(limits-applications-validation)=
### Physical consistency and model validation

A physical model should recover known behavior when its parameters approach a limiting regime. Dimensional consistency and agreement with limiting cases are necessary checks, but neither establishes that a model is correct throughout its domain. Comparison with measurements and the assumptions underlying the model remain essential.

```{admonition} Example — Parallel resistance
:class: example

For two ideal ohmic resistors in parallel, the equivalent resistance is modeled by

$$
R_{\mathrm{eq}}=\frac{R_1R_2}{R_1+R_2},\qquad R_1,R_2>0.
$$

Hold $R_1$ fixed. As the second resistance approaches zero, the second branch approaches an ideal short circuit (a path of zero resistance). Direct substitution in the continuous extension gives

$$
\lim_{R_2\to0^+}R_{\mathrm{eq}}=0.
$$

As the second resistance increases without bound, the branch approaches an ideal open circuit, through which no current flows. Dividing numerator and denominator by $R_2$ gives

$$
\lim_{R_2\to\infty}\frac{R_1}{1+R_1/R_2}=R_1.
$$

The candidate expression $R_1+R_2$ has units of resistance but fails both tests: its limits are $R_1$ and $+\infty$, respectively. It describes series resistance rather than parallel resistance.

For $R_1=100\,\Omega$ and $R_2=900\,\Omega$, the supplied parallel model gives

$$
\begin{aligned}
R_{\mathrm{eq}}&=\frac{(100\,\Omega)(900\,\Omega)}{1000\,\Omega}=90\,\Omega,\\
\frac{|R_{\mathrm{eq}}-R_1|}{R_1}&=0.10.
\end{aligned}
$$

The equivalent resistance is ten percent below the open-branch limiting value. The ideal limiting cases are not assertions that either endpoint is a finite positive resistance in the original model.
```

(limits-applications-practice)=
### Practice problems

````{admonition} Worked practice problems
:class: exercise practice

**1. Instantaneous power:** Energy transfer follows $E(t)=E_0+Bt^3$, with $B=2\,\mathrm{J/s^3}$. Find the instantaneous power at $t=2\,\mathrm{s}$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

For nonzero $h$, expand the difference quotient:

$$
\begin{aligned}
\frac{E(t+h)-E(t)}{h}&=B\frac{(t+h)^3-t^3}{h}\\
&=B(3t^2+3th+h^2).
\end{aligned}
$$

Taking the limit gives $P(t)=3Bt^2$. Substituting the specified values,

$$
P(2\,\mathrm{s})=3(2\,\mathrm{J/s^3})(2\,\mathrm{s})^2=24\,\mathrm{W}.
$$

The instantaneous energy transfer rate is 24 joules per second.
```

**2. Thermal expansion:** A cube expands isotropically according to $V=V_0(1+\alpha\Delta T)^3$, with constant $\alpha=10^{-5}\,\mathrm{K^{-1}}$. Find the limiting fractional volume change per kelvin. For $\Delta T=100\,\mathrm{K}$, compare the linear approximation with the exact fractional change under this model.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Expanding the cube gives

$$
\frac{\Delta V}{V_0}=3\alpha\Delta T+3\alpha^2(\Delta T)^2+\alpha^3(\Delta T)^3.
$$

For nonzero temperature change, divide by $\Delta T$ and take the limit:

$$
\lim_{\Delta T\to0}\frac{\Delta V}{V_0\Delta T}=3\alpha=3\times10^{-5}\,\mathrm{K^{-1}}.
$$

With $u=\alpha\Delta T=0.001$, the exact fractional change is $3u+3u^2+u^3=0.003003001$; the linear approximation is $3u=0.003$. The relative error against the exact change is

$$
\frac{3u^2+u^3}{3u+3u^2+u^3}\times100\%\approx0.09993\%.
$$

The fractional changes are dimensionless. The approximation underestimates the expansion for this positive temperature change.
```

**3. Classical momentum:** Determine the range of speeds for which the classical momentum has relative error no greater than one percent against the exact relativistic momentum.

```{dropdown} Solution 3
:class-container: etamu-dropdown

For nonzero velocity, the relative error is $1-\sqrt{1-\beta^2}$, where $\beta=v/c$ and $|\beta|<1$. Require

$$
\begin{aligned}
1-\sqrt{1-\beta^2}&\le0.01,\\
\sqrt{1-\beta^2}&\ge0.99,\\
\beta^2&\le1-0.99^2=0.0199.
\end{aligned}
$$

Squaring preserves the inequality because both sides are nonnegative. Thus

$$
|v|\le c\sqrt{0.0199}\approx0.1411c.
$$

At rest both momenta vanish, and the relative error is zero by continuous extension, not by direct division. Using classical momentum as the denominator instead would give a different threshold.
```

**4. Mass bounds:** A rod of length $L=2\,\mathrm{m}$ has density $\lambda(x)=\lambda_0+kx$, with $\lambda_0=1\,\mathrm{kg/m}$ and $k=2\,\mathrm{kg/m^2}$. Find the limiting mass and endpoint estimates for eight equal subdivisions. How many subdivisions guarantee that the right endpoint estimate differs from the mass by no more than $0.10\,\mathrm{kg}$?

```{dropdown} Solution 4
:class-container: etamu-dropdown

The density increases with position, so the left and right endpoint sums bound the mass. Using the analytical expressions from the preceding subsection,

$$
\begin{aligned}
M_n^-&=\lambda_0L+\frac{kL^2}{2}(1-1/n),\\
M_n^+&=\lambda_0L+\frac{kL^2}{2}(1+1/n).
\end{aligned}
$$

Both converge to $M=\lambda_0L+kL^2/2$. Substitution gives

$$
\begin{aligned}
M&=6\,\mathrm{kg},\\
M_n^-&=(6-4/n)\,\mathrm{kg},\\
M_n^+&=(6+4/n)\,\mathrm{kg}.
\end{aligned}
$$

At $n=8$, the bounds are $5.5\,\mathrm{kg}$ and $6.5\,\mathrm{kg}$. The exact upper-estimate error is $kL^2/(2n)$. Requiring it to be at most $0.10\,\mathrm{kg}$ gives

$$
n\ge\frac{4\,\mathrm{kg}}{0.10\,\mathrm{kg}}=40.
$$

Forty subdivisions suffice, with equality at the specified tolerance.
```
````

````{admonition} Independent practice problems
:class: exercise practice

**1. Electric current:** Let $Q(t)=Q_0+at+bt^2$, where $a=1\,\mathrm{C/s}$ and $b=0.5\,\mathrm{C/s^2}$. Find the instantaneous current at $t=3\,\mathrm{s}$ using a difference quotient.

**2. Power:** Let $E(t)=E_0+Bt^2$, where $B=3\,\mathrm{J/s^2}$. Find the instantaneous power at $t=2\,\mathrm{s}$.

**3. Length response:** For $L=L_0(1+\alpha\Delta T)$ with constant $\alpha$ and $L_0>0$, find the limiting fractional length change per unit temperature change. State its units.

**4. Area approximation:** A freely expanding square has constant isotropic linear expansion coefficient $\alpha=2\times10^{-5}\,\mathrm{K^{-1}}$. For $\Delta T=100\,\mathrm{K}$, use the square-plate model to find the exact and linear fractional area changes and the relative error against the exact change.

**5. Momentum comparison:** For a particle of positive rest mass moving at $v=0.60c$, find $\gamma$, the percentage excess of relativistic momentum relative to classical momentum, and the percentage error of classical momentum relative to exact relativistic momentum.

**6. Relativistic limit:** Evaluate the limit of $p/(mc)=\beta/\sqrt{1-\beta^2}$ as $\beta\to1^-$. Explain whether the endpoint belongs to the model domain.

**7. Uniform rod:** A rod of length $2\,\mathrm{m}$ has constant density $3\,\mathrm{kg/m}$. Find both endpoint mass sums for any positive integer subdivision count $n$.

**8. Nonuniform rod:** A rod of length $4\,\mathrm{m}$ has density $\lambda(x)=\lambda_0+kx$, where $\lambda_0=2\,\mathrm{kg/m}$ and $k=1\,\mathrm{kg/m^2}$. Find the left and right endpoint mass estimates for four equal segments and their common limiting mass as $n\to\infty$.

**9. Parallel resistance:** For two ideal parallel resistors with $R_1=60\,\Omega$ fixed, find the limits of the equivalent resistance as $R_2\to\infty$ and $R_2\to0^+$.

**10. Model validation:** A candidate model for parallel resistance is $R=R_1R_2/(R_1+2R_2)$, with positive resistances. Holding $R_1$ fixed, evaluate the large-$R_2$ limit. Does the model pass the open-branch test? Are correct units sufficient to validate it?

```{dropdown} Answers
:class-container: etamu-dropdown

1. $I=a+2bt=4\,\mathrm{A}$.
2. $P=2Bt=12\,\mathrm{W}$.
3. $\alpha$, in $\mathrm{K^{-1}}$.
4. Exact $0.004004$; linear $0.004$; relative error $0.09990\%$ (approximately).
5. $\gamma=1.25$; excess $25\%$; error against exact momentum $20\%$.
6. $+\infty$; $\beta=1$ is excluded.
7. Both sums equal $6\,\mathrm{kg}$ for every positive integer $n$.
8. Left $14\,\mathrm{kg}$; right $18\,\mathrm{kg}$; limit $16\,\mathrm{kg}$.
9. $60\,\Omega$ and $0\,\Omega$, respectively.
10. $R_1/2$; fails the open-branch test, which requires $R_1$. Correct units are necessary but not sufficient.
```
````
