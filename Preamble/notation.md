# Notation and conventions

The following table provides a reference for notation used throughout the guide. Limits, derivatives, integrals and vector calculus are developed in their respective chapters. The descriptions here identify the symbols rather than replace their mathematical definitions.

| Symbol | Meaning |
|---|---|
| $f(x)$ | Function of an independent variable $x$ |
| $\Delta x$ | Finite change in $x$ |
| $\displaystyle\lim_{x\to a}f(x)$ | Limit of $f(x)$ as $x$ approaches $a$ |
| $\epsilon$, $\delta$ | Positive output and input tolerances, respectively, in the formal definition of a finite limit |
| $dx$ | Differential of $x$; notation used in differentiation and integration |
| $f'(x)$, $df/dx$ | Derivative of $f$ with respect to $x$; instantaneous rate of change |
| $\partial f/\partial x$ | Partial derivative with respect to $x$, holding the other independent variables fixed |
| $\dot{x}$, $\ddot{x}$ | First and second time derivatives |
| $\mathbf{r}$ | Position vector |
| $\hat{\mathbf{x}}$ | Unit vector in the positive $x$ direction |
| $\int_a^b f(x)\,dx$ | Definite integral from $a$ to $b$; signed accumulation of $f$ over the interval |
| $\nabla f$ | Gradient of scalar function $f$; vector formed from its partial derivatives with respect to the Cartesian coordinates |

:::{admonition} Tip — Delta and epsilon
:class: tip

Uppercase $\Delta$ denotes a finite change, such as $\Delta x$. Lowercase $\delta$ and $\epsilon$ have a different role in the {ref}`formal definition of a limit <limits-formal-definition>`: they specify tolerances for the input and output. Their meaning depends on the mathematical context.
:::

Use radians when differentiating trigonometric functions. In physics examples, variables carry units; dimensionless arguments are required for exponentials, logarithms, and trigonometric functions. A derivative has the units of its dependent variable divided by the units of the independent variable.

A vector is bold; its magnitude is not. For example, $\mathbf{v}$ is velocity and $v=\lvert\mathbf{v}\rvert$ is speed. Coordinate systems and signs are stated when relevant. An arbitrary integration constant is $C$, unless a physical initial condition fixes it.

For spherical coordinates this guide uses the physics convention: radius $r$, polar angle $\theta$ measured down from positive $z$, azimuth $\phi$ measured from positive $x$, and cylindrical radius $\rho$. See {ref}`coordinate systems <foundations-coordinates>`. Complex numbers use $i^2=-1$, with $\bar z$ for conjugation.
