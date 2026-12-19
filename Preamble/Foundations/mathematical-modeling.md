(foundations-modeling)=
# Mathematical modeling

A mathematical model represents selected features of a physical system through variables, parameters and relationships. The same system can admit several models, depending on the question and the assumptions made.

## Variables, parameters and assumptions

A variable changes within the model; a parameter specifies a particular member of a family of models. For example, in $x(t)=x_0+vt$, time is the independent variable, position is the dependent variable, and $x_0$ and $v$ are parameters. This model assumes constant velocity over the time interval considered.

A model's mathematical domain need not coincide with its physical domain. A falling object's position formula may be defined for every real time, but the free-flight model ends at impact.

## From physical relationships to equations

Direct proportionality means $y=kx$; inverse proportionality means $y=k/x$ for nonzero $x$. More generally, a power law $y=kx^n$ describes scaling: multiplying positive $x$ by a factor $a>0$ multiplies $y$ by $a^n$.

:::{admonition} Example — Inverse-square illumination
:class: example

For an isotropic point source of power $P$, the power is spread over a sphere of area $4\pi r^2$. Neglecting absorption, the irradiance is

$$
I(r)=\frac{P}{4\pi r^2},\qquad r>0.
$$

Doubling the distance reduces irradiance by a factor of four. The point-source approximation is not suitable inside an extended source.
:::

## Parameters from measurements

Two distinct input values determine the parameters of an assumed linear model $y=mx+b$:

$$
m=\frac{y_2-y_1}{x_2-x_1},\qquad b=y_1-mx_1.
$$

This does not establish that the underlying relationship is linear. Additional measurements can test the assumption. A residual is the measured value minus the predicted value at the same input.

:::{admonition} Example — Spring calibration
:class: example

A spring stretches by $0.02\,\mathrm m$ under a force of $4\,\mathrm N$ and by $0.05\,\mathrm m$ under $10\,\mathrm N$. Assuming $F=kx+b$, the slope is

$$
k=(10-4)/(0.05-0.02)=200\,\mathrm{N/m},
$$

and the intercept is zero. A measurement at $0.03\,\mathrm m$ can test the predicted force of $6\,\mathrm N$.
:::

:::{figure} ../../_static/figures/model-residual.png
:alt: Linear spring model with two calibration points and an illustrative third point above the line.
:width: 440px

An illustrative third measurement of $6.5\,\mathrm N$ at $0.03\,\mathrm m$ has residual $+0.5\,\mathrm N$.
:::

## Testing a model

Check units, signs, special cases and the range of validity. Interpolation estimates values between measured inputs; extrapolation extends beyond them and may fail when the underlying assumptions change. A discrepancy may indicate measurement uncertainty, an incorrect parameter or an inadequate model.

## Practice problems

::::{admonition} Practice problem 1 — Constant velocity
:class: exercise practice

A cart starts at $x_0=2\,\mathrm m$ and travels at $3\,\mathrm{m/s}$. Write its position model and find its position at $t=4\,\mathrm s$.

```{dropdown} Solution
:class-container: etamu-dropdown

With constant velocity, add the displacement $vt$ to the initial position: $x(t)=2\,\mathrm m+(3\,\mathrm{m/s})t$. At four seconds the position is $14\,\mathrm m$.
```
::::

::::{admonition} Practice problem 2 — Inverse-square scaling
:class: exercise practice

An irradiance is $80\,\mathrm{W/m^2}$ at distance $r$. Find it at $3r$ under the point-source model.

```{dropdown} Solution
:class-container: etamu-dropdown

The distance factor is three, so the irradiance factor is $3^{-2}=1/9$. The result is $80/9\,\mathrm{W/m^2}$.
```
::::

::::{admonition} Practice problem 3 — Linear calibration
:class: exercise practice

A sensor reads $2\,\mathrm V$ at $0\,\mathrm N$ and $5\,\mathrm V$ at $6\,\mathrm N$. Assuming a linear response, find its output at $4\,\mathrm N$.

```{dropdown} Solution
:class-container: etamu-dropdown

The slope is $(5-2)/6=0.5\,\mathrm{V/N}$ and the intercept is $2\,\mathrm V$. Substitution gives $4\,\mathrm V$.
```
::::

::::{admonition} Practice problem 4 — Physical domain
:class: exercise practice

A height model is $h(t)=20\,\mathrm m-(5\,\mathrm{m/s^2})t^2$. Determine its physical time domain from release until impact.

```{dropdown} Solution
:class-container: etamu-dropdown

Set the height to zero to find impact: $t^2=4\,\mathrm{s^2}$. The positive root is $2\,\mathrm s$, so the physical interval is $0\le t\le2\,\mathrm s$.
```
::::

::::{admonition} Practice problem 5 — Residual
:class: exercise practice

A model predicts $12\,\mathrm{cm}$ and the measurement is $11.7\,\mathrm{cm}$. Find the residual.

```{dropdown} Solution
:class-container: etamu-dropdown

Subtract the prediction from the measurement: $11.7-12=-0.3\,\mathrm{cm}$. The measured value is smaller than predicted.
```
::::

::::{admonition} Practice problem 6 — Power-law scaling
:class: exercise practice

For a sphere of fixed density, mass is proportional to radius cubed. How does mass change when radius increases by $50\%$?

```{dropdown} Solution
:class-container: etamu-dropdown

The radius factor is $1.5$. Cubing it gives $1.5^3=3.375$, so the mass is 3.375 times its original value.
```
::::
