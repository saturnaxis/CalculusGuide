(derivative)=
## The Derivative

(derivative-rates)=
### Average and instantaneous rates of change

Let $f$ be a real-valued function defined on an interval containing $x$. For a nonzero increment $h$ within the domain, the average rate of change between $x$ and $x+h$ is

$$
\frac{f(x+h)-f(x)}{h}.
$$

Geometrically, this is the slope of the secant line through the two points. The two-sided limit, when it exists and is finite, is the derivative.

```{admonition} Definition — derivative
:class: definition

$$
f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}.
$$

The derivative of $f$ at $x$ is the instantaneous rate at which $f$ changes with $x$. Both one-sided limits must agree at an interior point.
```

The tangent line at $x=a$, where $f$ is differentiable, is

$$
y-f(a)=f'(a)(x-a).
$$

A function can be continuous without being differentiable. For example, $|x|$ has slopes $-1$ and $+1$ on the two sides of $x=0$. The slope there is not uniquely defined.

(derivative-secant)=
### Secant to tangent

For $f(x)=x^2$, the difference quotient simplifies to $2x+h$. At $x=1$, the secant slope is therefore $2+h$, and the tangent slope is $2$. The following graph lets you change $h$ without ever dividing by zero. Move toward zero from either side and compare the slopes.

````{admonition} Interactive — Secant and tangent
:class: interactive

```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/secant-tangent.html" title="Secant and tangent lines for y equals x squared" loading="lazy"></iframe>
<p><a href="../_static/interactives/secant-tangent.html">Open the interactive in its own window</a>.</p>
```

````

Without the interactive, compare $h=-1,-0.1,0.1,1$: the respective secant slopes are $1,1.9,2.1,3$; the limiting slope is $2$.

(derivative-examples)=
### Worked examples

```{admonition} Example 2.1 — A derivative from its definition
:class: example

Find the derivative of $f(x)=x^2$.

For $h\ne0$,
$$
\frac{(x+h)^2-x^2}{h}
=\frac{2xh+h^2}{h}
=2x+h.
$$

Taking the limit gives $f'(x)=2x$. In particular, the tangent at $x=3$ has slope $6$ and equation $y-9=6(x-3)$.
```

```{admonition} Example 2.2 — Velocity and acceleration
:class: example

A cart travels along a straight track with position $s(t)=s_0+v_0t+\tfrac12 at^2$, where $a$ is constant. Differentiate:

$$
v(t)=\frac{ds}{dt}=v_0+at,\qquad
\frac{dv}{dt}=a.
$$

If $s_0=2\,\mathrm{m}$, $v_0=3\,\mathrm{m\,s^{-1}}$, and $a=-1\,\mathrm{m\,s^{-2}}$, then at $t=2\,\mathrm{s}$, the velocity is $1\,\mathrm{m\,s^{-1}}$ and the acceleration is $-1\,\mathrm{m\,s^{-2}}$. The cart is still moving in the positive direction but slowing down.
```

(derivative-formulas)=
### Reference formulas

```{admonition} Basic differentiation
:class: formula

| Function | Derivative |
|---|---|
| $c$ | $0$ |
| $x^n$ for integer $n$ on its domain | $nx^{n-1}$ ($n\ne0$) |
| $cf(x)$ | $cf'(x)$ |
| $f(x)+g(x)$ | $f'(x)+g'(x)$ |

The rules apply where the constituent functions are differentiable. Further rules and proofs will be developed in this chapter.
```

(derivative-practice)=
### Practice problems

```{admonition} Exercises 2.1–2.5
:class: exercise

1. Use the definition to differentiate $f(x)=3x+7$.
2. Use the definition to differentiate $f(x)=x^2-4x$.
3. Find the tangent line to $f(x)=x^3$ at $x=2$.
4. A particle has $s(t)=(2\,\mathrm{m\,s^{-2}})t^2-(3\,\mathrm{m\,s^{-1}})t$. Find its velocity and acceleration at $t=2\,\mathrm{s}$.
5. Explain why $f(x)=|x-2|$ is not differentiable at $x=2$.
```

```{dropdown} Selected answers
:class-container: etamu-dropdown

1. $f'(x)=3$.
2. $f'(x)=2x-4$.
3. $y-8=12(x-2)$.
4. $v(2\,\mathrm{s})=5\,\mathrm{m\,s^{-1}}$; $a=4\,\mathrm{m\,s^{-2}}$.
5. The left derivative is $-1$ and the right derivative is $+1$.
```


(derivative-viewing)=
### Further viewing

````{admonition} Watch — The paradox of the derivative
:class: watch-video

3Blue1Brown, *The paradox of the derivative* (Essence of Calculus, Chapter 2). This optional video explains instantaneous rates of change geometrically.

```{raw} html
<div class="media-ratio">
  <iframe src="https://www.youtube-nocookie.com/embed/9vKqVkMQHKk" title="3Blue1Brown — The paradox of the derivative" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>
</div>
```

[Watch on YouTube](https://www.youtube.com/watch?v=9vKqVkMQHKk) or read the [companion lesson](https://www.3blue1brown.com/lessons/derivatives/).

````
