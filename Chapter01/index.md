(chapter-limits)=
# Limits and Continuity

A limit describes the behavior of a function as its input approaches a specified value, even when the function is not defined at that value. Limits provide the mathematical basis for differentiation and integration, allowing finite changes and finite sums to describe instantaneous rates and accumulated quantities.

In physics, the average velocity of a particle over a nonzero time interval $\Delta t$ is

$$
\bar v=\frac{x(t+\Delta t)-x(t)}{\Delta t}.
$$

The instantaneous velocity is the limit of this average as the time interval approaches zero, provided the limit exists. This is not a substitution of zero into the denominator. Instead, it is a statement about the behavior of the quotient for nonzero intervals. The same distinction between a limiting value and a value at a particular input appears throughout calculus.

Continuity describes when the limiting value agrees with the function value. It is an important property of mathematical models, although physical models can also involve discontinuities or changes in the governing equations.

The chapter develops graphical and numerical interpretations of limits, analytical evaluation methods, trigonometric limits, and behavior near infinity. It then considers continuity and its consequences, the precise mathematical definition of a limit, and applications to physical systems. Differentiation and integration receive their full treatment in subsequent chapters.

Useful preparatory material includes {ref}`functions and their graphs <foundations-functions>`, {ref}`algebraic methods <foundations-algebra>`, {ref}`trigonometric functions <foundations-trig>`, and {ref}`approximations and limiting behavior <foundations-approximations>`.

Begin with [Introduction to Limits](#limits-introduction) for graphical and numerical interpretations and one-sided limits. After completing the seven sections, use the [chapter review and cumulative practice](#limits-chapter-review).

```{include} introduction-to-limits.md
```

```{include} limit-laws.md
```

```{include} trigonometric-limits.md
```

```{include} infinite-limits.md
```

```{include} continuity.md
```

```{include} formal-definition.md
```

```{include} applications-of-limits.md
```

```{include} review.md
```
