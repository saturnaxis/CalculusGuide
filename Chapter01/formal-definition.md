(limits-formal-definition)=
## Formal Definition of a Limit

The preceding sections used graphs, numerical tables and analytical laws to describe limits. A formal definition makes the phrase "arbitrarily close" precise. It also explains why a finite collection of numerical observations cannot, by itself, establish a limit.

(limits-formal-finite)=
### Finite limits and quantifiers

#### Input and output tolerances

Let $f$ be defined on a domain containing points arbitrarily close to $a$ on both sides. The output tolerance $\epsilon$ specifies how close the function must be to a proposed limiting value $L$. The input tolerance $\delta$ specifies how close the input must be to $a$.

```{admonition} Epsilon-delta definition of a finite limit
:class: definition

The statement

$$
\lim_{x\to a}f(x)=L
$$

means that for every $\epsilon>0$ there exists a $\delta>0$ such that, for every $x$ in the domain of $f$,

$$
0<|x-a|<\delta\implies |f(x)-L|<\epsilon.
$$

```

The strict lower bound excludes the input $a$. Excluding the center of the input interval allows the limit to exist even when $f(a)$ is undefined or differs from $L$. The definition concerns all other domain inputs in the neighborhood, not merely a sequence of sampled values.

#### Graphical interpretation

On a graph, draw horizontal lines at $L-\epsilon$ and $L+\epsilon$. These bound the acceptable output band. The task is to find vertical lines at $a-\delta$ and $a+\delta$ such that every graph point between them, except at $x=a$, lies strictly inside the horizontal band.

The two interval conditions can be written as

$$
\begin{aligned}
a-\delta<x<a+\delta,&\qquad x\ne a,\\
L-\epsilon<f(x)<L+\epsilon.&
\end{aligned}
$$

The first condition must imply the second. A smaller positive $\delta$ also works whenever a particular $\delta$ works. A graph helps identify a possible neighborhood, but a proof must establish the implication for every relevant input, including inputs not shown in the plot.

`````{tab-set}
````{tab-item} Figure
```{figure} ../_static/figures/limits-epsilon-delta.png
:alt: Linear function with horizontal output band and vertical input neighborhood.
:width: 560px

For the linear model, the open input neighborhood fits inside the output band when $3\delta\le\epsilon$. The open marker denotes exclusion from the limit test only; the linear function itself is defined at the center.
```
````
````{tab-item} Interactive demonstration
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/limits-epsilon-delta.html" title="Adjust epsilon and delta for a linear limit" loading="lazy"></iframe>
<p><a href="../_static/interactives/limits-epsilon-delta.html">Open separately: Adjust epsilon and delta for a linear limit</a>.</p>
```
````
`````

#### Quantifier order

```{admonition} Mathematical quantifiers
:class: tip

A quantifier specifies how broadly a statement applies. The universal quantifier means "for every"; the existential quantifier means "there exists." In a limit proof, the order matters: one choice of input tolerance must work for all inputs satisfying the stated condition. To negate a quantified statement, interchange universal and existential quantifiers without changing their order, and negate the condition being asserted.
```

The order of the choices matters:

1. An arbitrary positive output tolerance $\epsilon$ is specified.
2. A positive input tolerance $\delta$ is chosen, possibly depending on $\epsilon$ and the fixed function and limit parameters.
3. Every domain input within the chosen input interval, excluding the approach point, must meet the output tolerance.

The choice of $\delta$ cannot depend on the particular input $x$ selected in the third step. Choosing one input that works, or checking a fixed tolerance only, does not establish the limit. The definition requires a suitable neighborhood for every positive output tolerance, however small.

```{admonition} Example 1 — A linear limit
:class: example

Prove that

$$
\lim_{x\to2}(3x+1)=7.
$$

The output error is proportional to the input error:

$$
|(3x+1)-7|=3|x-2|.
$$

For an arbitrary $\epsilon>0$, choose

$$
\delta=\frac{\epsilon}{3}>0.
$$

For every input satisfying $0<|x-2|<\delta$, it follows that

$$
\begin{aligned}
|(3x+1)-7|&=3|x-2|\\
&<3\delta=\epsilon.
\end{aligned}
$$

This proves the limit. For example, an output tolerance of $0.03$ permits an input tolerance of $0.01$. These numerical values illustrate the general proof; the proof does not depend on that particular tolerance.

```

(limits-formal-delta)=
### Selecting delta

#### Finding and verifying delta

The desired output inequality provides a starting point for discovering a suitable input tolerance. For a linear function, the output error is a constant multiple of the input error. For nonlinear functions, the multiplier may itself depend on the input. Restricting the input to a fixed neighborhood first allows us to replace that multiplier with a constant bound.

Finding a candidate tolerance is not the proof itself. To verify the choice, begin with an arbitrary positive $\epsilon$, select the corresponding input tolerance, and show that every input satisfying the input condition also satisfies the output condition. A sufficient tolerance need not be the largest possible tolerance.

#### Local bounds and minimum conditions

For the quadratic function $f(x)=x^2$, the error near $a$ factors as

$$
|x^2-a^2|=|x-a|\,|x+a|.
$$

Choose a preliminary neighborhood of radius $r>0$. The triangle inequality gives

$$
\begin{aligned}
|x-a|&<r,\\
|x+a|&=|(x-a)+2a|\\
&\le |x-a|+2|a|\\
&<r+2|a|.
\end{aligned}
$$

The factor depending on $x$ is now bounded by a fixed positive constant. To enforce both the preliminary neighborhood and the output tolerance, choose

$$
\delta=\min\left\{r,\frac{\epsilon}{r+2|a|}\right\}.
$$

Both entries are positive, so their minimum is positive. The minimum enforces both restrictions simultaneously; it is not necessary to optimize the preliminary radius.

```{admonition} Example 2 — A quadratic limit
:class: example

Prove that

$$
\lim_{x\to3}x^2=9.
$$

**Determine a suitable input tolerance.** Factor the output error and restrict the input to a neighborhood of radius one:

$$
\begin{aligned}
|x^2-9|&=|x-3|\,|x+3|,\\
|x-3|<1&\implies |x+3|<7.
\end{aligned}
$$

It is sufficient to require both $|x-3|<1$ and $|x-3|<\epsilon/7$.

**Verify the chosen tolerance.** Given any $\epsilon>0$, choose

$$
\delta=\min\left\{1,\frac{\epsilon}{7}\right\}>0.
$$

For every input satisfying $0<|x-3|<\delta$, the preliminary bound holds and

$$
\begin{aligned}
|x^2-9|&=|x-3|\,|x+3|\\
&<7|x-3|\\
&<7\delta\le\epsilon.
\end{aligned}
$$

This proves the limit. For an output tolerance of $0.14$, the choice gives $\delta=0.02$. The proof applies equally to smaller or larger positive tolerances.

```

(limits-formal-proofs)=
### Formal proofs and failure of limits

#### Constant and rational functions

For a constant function $f(x)=C$, the output error is identically zero. Any positive input tolerance, such as $\delta=1$, satisfies the definition for every positive output tolerance.

Rational functions require additional care: a denominator that approaches zero can amplify the input error. When the denominator is nonzero at the approach point, a sufficiently small preliminary neighborhood can keep its magnitude bounded away from zero. This permits an upper bound on the reciprocal factor.

```{admonition} Example 3 — A reciprocal limit
:class: example

Prove that

$$
\lim_{x\to2}\frac{1}{x}=\frac12.
$$

**Determine a suitable input tolerance.** Combining fractions gives

$$
\left|\frac1x-\frac12\right|=\frac{|x-2|}{2|x|}.
$$

Restrict the input to a neighborhood of radius one. Then

$$
|x-2|<1\implies 1<x<3\implies |x|>1.
$$

Consequently, the denominator cannot vanish and the output error is less than $|x-2|/2$. An input tolerance no larger than $2\epsilon$ is sufficient within this neighborhood.

**Verify the chosen tolerance.** Given any $\epsilon>0$, choose

$$
\delta=\min\{1,2\epsilon\}>0.
$$

For every domain input satisfying $0<|x-2|<\delta$, we have

$$
\begin{aligned}
\left|\frac1x-\frac12\right|
&=\frac{|x-2|}{2|x|}\\
&<\frac{|x-2|}{2}\\
&<\frac{\delta}{2}\le\epsilon.
\end{aligned}
$$

This proves the limit. The preliminary restriction is essential to this particular estimate: it supplies a uniform lower bound on the denominator (one positive bound valid for every input in the chosen interval).

```

#### Negating the definition

To disprove a proposed finite limit $L$, it is not enough to find one input tolerance that fails. The definition allows a different, smaller tolerance to be chosen. Its negation requires a fixed positive output tolerance $\epsilon_0$ for which every positive input tolerance fails.

More precisely, there must exist $\epsilon_0>0$ such that for every $\delta>0$ there exists a domain input $x$ satisfying

$$
\begin{aligned}
0<|x-a|&<\delta,\\
|f(x)-L|&\ge\epsilon_0.
\end{aligned}
$$

Notice that the output inequality is non-strict: an error exactly equal to the tolerance already violates the original definition. The counterexample input may depend on $\delta$, but the output tolerance must remain fixed.

#### A jump prevents a two-sided limit

Consider the function

$$
f(x)=\begin{cases}
-1,&x<0,\\
1,&x\ge0.
\end{cases}
$$

For any proposed real limit $L$, the triangle inequality implies

$$
2=|1-(-1)|\le |1-L|+|-1-L|.
$$

At least one of the two output errors is therefore at least one. Fix $\epsilon_0=1$. For any $\delta>0$, choose

$$
x=\begin{cases}
\delta/2,&|1-L|\ge1,\\
-\delta/2,&|1-L|<1.
\end{cases}
$$

In either case, the chosen input lies within the chosen interval, excluding the approach point, and its output error satisfies

$$
0<|x|=\frac{\delta}{2}<\delta,
\qquad |f(x)-L|\ge1.
$$

Thus every positive input tolerance fails for this fixed output tolerance. Since the argument applies to every real $L$, the function has no finite two-sided limit at zero. The assigned value at zero plays no role in the proof.

(limits-formal-variants)=
### One-sided and infinite variants

The same quantifier structure describes other types of limits. Near a finite input, an input tolerance $\delta$ controls distance from the approach point. At infinity, an input threshold $R$ instead specifies how far along a tail of the domain to look. A finite output uses an error tolerance $\epsilon$; an infinite output uses a positive magnitude threshold $M$.

#### One-sided finite limits

Assume that domain points occur arbitrarily close to $a$ on the side under consideration. For every $\epsilon>0$, there must exist $\delta>0$ such that every domain input satisfying the indicated input condition also satisfies the output condition:

$$
\begin{aligned}
\lim_{x\to a^+}f(x)=L
&:\quad 0<x-a<\delta\implies |f(x)-L|<\epsilon,\\
\lim_{x\to a^-}f(x)=L
&:\quad 0<a-x<\delta\implies |f(x)-L|<\epsilon.
\end{aligned}
$$

Only the input condition changes from the two-sided definition. For example, the jump function in the preceding subsection has right-hand limit $1$ and left-hand limit $-1$: on each corresponding side the output error is zero, so any positive $\delta$ works. When both sides are available, the two-sided finite limit exists precisely when both one-sided limits exist and agree.

#### Infinite limits at finite points

An infinite limit describes unbounded output behavior, not proximity to a real number. For every $M>0$, there must exist $\delta>0$ such that for every domain input,

$$
\begin{aligned}
\lim_{x\to a}f(x)=+\infty
&:\quad 0<|x-a|<\delta\implies f(x)>M,\\
\lim_{x\to a}f(x)=-\infty
&:\quad 0<|x-a|<\delta\implies f(x)<-M.
\end{aligned}
$$

The domain must contain points arbitrarily close to $a$ on both sides for these two-sided definitions. For a one-sided infinite limit, replace the two-sided input condition by the corresponding one-sided input condition above. For instance, $1/x$ approaches positive infinity from the right of zero and negative infinity from the left: choosing $\delta=1/M$ gives the required strict inequalities on each side. Neither signed two-sided infinite limit exists for this function.

```{admonition} Example 4 — Inverse-square divergence
:class: example

Prove that

$$
\lim_{x\to a}\frac{1}{(x-a)^2}=+\infty.
$$

**Discover the threshold restriction.** For a prescribed $M>0$, the desired output inequality is equivalent to

$$
\frac{1}{(x-a)^2}>M
\quad\Longleftrightarrow\quad
0<|x-a|<\frac{1}{\sqrt M}.
$$

**Verify the chosen tolerance.** Choose $\delta=1/\sqrt M>0$. For every input satisfying $0<|x-a|<\delta$,

$$
\begin{aligned}
0<(x-a)^2&<\delta^2=\frac1M,\\
\frac{1}{(x-a)^2}&>M.
\end{aligned}
$$

This proves positive divergence on both sides. For example, a threshold of $M=100$ gives $\delta=0.1$. Every nonzero distance smaller than this radius gives an output greater than 100. The general proof, not this numerical illustration, establishes the limit.

```

#### Finite limits at infinity

At infinity, there is no finite approach point and no interval centered on an approach point. Instead, assume the domain is unbounded in the indicated direction. For every $\epsilon>0$, there must exist $R>0$ such that every domain input obeys the corresponding implication:

$$
\begin{aligned}
\lim_{x\to+\infty}f(x)=L
&:\quad x>R\implies |f(x)-L|<\epsilon,\\
\lim_{x\to-\infty}f(x)=L
&:\quad x<-R\implies |f(x)-L|<\epsilon.
\end{aligned}
$$

For example, $1/x^2$ tends to zero in both directions. Given any positive output tolerance, choose

$$
R=\frac{1}{\sqrt\epsilon}.
$$

On either tail, $|x|>R$ implies

$$
0<\frac1{x^2}<\frac1{R^2}=\epsilon.
$$

Unlike an input tolerance near a finite point, the input threshold generally needs to increase as the desired output tolerance decreases.

#### Infinite limits at infinity

Here both the input and output conditions are thresholds. Assume the domain is unbounded in the indicated direction. For every $M>0$, there must exist $R>0$ such that every domain input satisfies the corresponding implication:

$$
\begin{aligned}
\lim_{x\to+\infty}f(x)=+\infty
&:\quad x>R\implies f(x)>M,\\
\lim_{x\to+\infty}f(x)=-\infty
&:\quad x>R\implies f(x)<-M,\\
\lim_{x\to-\infty}f(x)=+\infty
&:\quad x<-R\implies f(x)>M,\\
\lim_{x\to-\infty}f(x)=-\infty
&:\quad x<-R\implies f(x)<-M.
\end{aligned}
$$

For $f(x)=x^2$, choose $R=\sqrt M$. Either tail then satisfies $x^2>M$, establishing positive divergence in both directions. For $f(x)=-x^2$, the same threshold establishes negative divergence in both directions.

#### Comparing the definitions

| Approach | Input control | Finite output | Infinite output |
|---|---|---|---|
| Finite point | $\delta>0$ | $\epsilon>0$ | $M>0$ |
| Infinite tail | $R>0$ | $\epsilon>0$ | $M>0$ |

In each case the output requirement is prescribed first, the input restriction is chosen second, and the implication must hold for every domain input satisfying that restriction. Smaller input neighborhoods and more distant tails are allowed; a finite set of numerical samples cannot establish these universal conditions.

```{figure} ../_static/figures/limits-divergence-threshold.png
:alt: Inverse-square function exceeding four at nonzero distances less than one half from the singularity.
:width: 560px

For $M=4$, every nonzero distance smaller than $0.5$ gives an output greater than four.
```

(limits-formal-physics)=
### Physical measurement tolerances

#### Input and output tolerances

In physics, the input and output of a function often represent different measurable quantities. A formal limit describes how closely the output of a mathematical model approaches a specified value when the input approaches a reference value. This relationship can help determine the measurement precision required for a particular task.

For a model $y=f(q)$ that is continuous at the reference input $q_*$, the finite-limit condition becomes

$$
0<|q-q_*|<\delta_q
\implies |f(q)-f(q_*)|<\epsilon_y.
$$

The input tolerance $\delta_q$ has the units of $q$, whereas the output tolerance $\epsilon_y$ has the units of $y$. They need not have the same dimensions. The absolute differences in each inequality must have the same dimensions as their respective tolerance. At the reference input itself, the output difference is zero, so the error bound also holds there for this continuous model.

A tolerance is a prescribed allowable error, not necessarily the actual error. If an instrument guarantees an input error no greater than a specified bound, the model must be checked over that entire closed interval, including its endpoints. The strict inequalities in the formal limit definition instead describe an open neighborhood.

#### Position and timing tolerances

```{admonition} Example 5 — Position tolerance for constant velocity
:class: example

A cart moves at a constant velocity of $2.50\,\mathrm{m/s}$. Its position is calculated from a measured time. Assuming the initial position and velocity are known exactly, determine a timing tolerance that guarantees a position error strictly smaller than $0.020\,\mathrm{m}$.

**Model.** Let $t_*$ denote the reference time and $t$ the measured time. For constant velocity,

$$
\begin{aligned}
x(t)&=x_0+vt,\\
x(t_*)&=x_0+vt_*.
\end{aligned}
$$

**Determine a suitable timing tolerance.** Subtract the two positions and take the magnitude:

$$
\begin{aligned}
|x(t)-x(t_*)|&=|v(t-t_*)|\\
&=|v|\,|t-t_*|.
\end{aligned}
$$

For $v\ne0$, the desired output condition is equivalent to

$$
|x(t)-x(t_*)|<\epsilon_x
\quad\Longleftrightarrow\quad
|t-t_*|<\frac{\epsilon_x}{|v|}.
$$

Choose $\delta_t=\epsilon_x/|v|$. Its dimensions are

$$
[\delta_t]=\frac{L}{LT^{-1}}=T.
$$

**Verify the chosen tolerance.** For any admissible measured time with $|t-t_*|<\delta_t$,

$$
\begin{aligned}
|x(t)-x(t_*)|&=|v|\,|t-t_*|\\
&<|v|\delta_t=\epsilon_x.
\end{aligned}
$$

**Evaluate.** Substituting the supplied values gives

$$
\begin{aligned}
\delta_t&=\frac{0.020\,\mathrm{m}}{2.50\,\mathrm{m/s}}\\
&=0.0080\,\mathrm{s}=8.0\,\mathrm{ms}.
\end{aligned}
$$

The timing error must be strictly smaller than $8.0\,\mathrm{ms}$. If the instrument specification is an inclusive bound, a smaller bound, such as $7.0\,\mathrm{ms}$, guarantees the strict position requirement. At exactly $8.0\,\mathrm{ms}$ the position error equals the tolerance.

```

The magnitude of the velocity determines the sensitivity to timing errors, regardless of the direction of motion. If $v=0$, the model position is constant and any positive timing tolerance within the model's domain satisfies the position requirement. The division by velocity is not applicable in that case.

#### Model limitations and additional errors

The preceding guarantee assumes that the constant-velocity model is valid and that only time is uncertain. If the initial position and velocity are also uncertain, write their measured values as $x_0+\Delta x_0$ and $v+\Delta v$, and the measured time as $t_*+\Delta t$. The difference between the measured-input prediction and the reference prediction is

$$
\begin{aligned}
\Delta x_{\mathrm{pred}}&=(x_0+\Delta x_0)+(v+\Delta v)(t_*+\Delta t)\\
&\quad -(x_0+vt_*)\\
&=\Delta x_0+v\Delta t+t_*\Delta v+\Delta v\Delta t.
\end{aligned}
$$

If $|\Delta x_0|\le B_0$, $|\Delta v|\le B_v$, and $|\Delta t|\le B_t$, the triangle inequality gives a conservative deterministic bound:

$$
|\Delta x_{\mathrm{pred}}|
\le B_0+|v|B_t+|t_*|B_v+B_vB_t.
$$

Each term has dimensions of length. The product term accounts for simultaneous errors in velocity and time; it has not been discarded. To guarantee a strict output tolerance using inclusive input bounds, require the entire right-hand side to be smaller than $\epsilon_x$.

Even this bound concerns only the predictions of the model. Acceleration, calibration bias, or other omitted physical effects may introduce additional discrepancies. If a separate bound $B_{\mathrm{model}}$ on the reference prediction's discrepancy from the actual position is known, it can be added to the prediction-error bound by the triangle inequality. Without such information, a guarantee about the model is not automatically a guarantee about the physical system.

#### Deterministic bounds and statistical uncertainty

A deterministic error bound states that every admissible input error satisfies a specified inequality. Such a guarantee is conditional on the stated error bounds and model assumptions; it is not a probability statement. Statistical uncertainty instead describes a distribution or a measure of dispersion (the spread of values), such as a standard deviation. A standard deviation is not generally a maximum possible error.

For example, if the timing error is a random variable with standard deviation $\sigma_t$, and the constant velocity and initial position are exact, the linear model gives

$$
\sigma_x=|v|\sigma_t.
$$

This is a statement about the dispersion of the predicted position, not a guarantee that every position error is smaller than $\sigma_x$. A probability of meeting a tolerance requires additional information about the error distribution (or a justified probability bound). Bias may also shift the predicted position away from the reference value.

Formal limit reasoning therefore provides a way to translate prescribed deterministic tolerances within a model. Statistical uncertainty and model validity require additional physical and experimental information.

(limits-formal-practice)=
### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Linear proof:** Prove $\displaystyle\lim_{x\to1}(5-2x)=3$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

For arbitrary $\epsilon>0$, choose $\delta=\epsilon/2$. For every input within the chosen interval, excluding the approach point,

$$
\begin{aligned}
|(5-2x)-3|&=2|x-1|\\
&<2\delta=\epsilon.
\end{aligned}
$$

This establishes the limit regardless of the sign of the slope.
```

**2. Local bound:** Prove $\displaystyle\lim_{x\to-2}x^2=4$.

```{dropdown} Solution 2
:class-container: etamu-dropdown

Restrict the input first:

$$
|x+2|<1\implies |x-2|\le |x+2|+4<5.
$$

For arbitrary $\epsilon>0$, choose $\delta=\min\{1,\epsilon/5\}$. Then

$$
\begin{aligned}
|x^2-4|&=|x+2||x-2|\\
&<5\delta\le\epsilon.
\end{aligned}
$$

The local restriction makes the second factor bounded independently of the selected input.
```

**3. Threshold at infinity:** Prove $\displaystyle\lim_{x\to-\infty}1/x=0$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

Given arbitrary $\epsilon>0$, choose $R=1/\epsilon$. For every $x<-R$,

$$
\begin{aligned}
|x|&>R,\\
\left|\frac1x\right|&<\frac1R=\epsilon.
\end{aligned}
$$

The input condition is a threshold, not a neighborhood around a finite point.
```

**4. Physical tolerance:** A cart travels at constant velocity $-4.0\,\mathrm{m/s}$. Its initial position and velocity are exact. Find a strict timing tolerance for a position error below $0.012\,\mathrm{m}$.

```{dropdown} Solution 4
:class-container: etamu-dropdown

The position error is $|v||\Delta t|$. Choose

$$
\begin{aligned}
\delta_t&=\frac{\epsilon_x}{|v|}\\
&=\frac{0.012\,\mathrm{m}}{4.0\,\mathrm{m/s}}\\
&=3.0\,\mathrm{ms}.
\end{aligned}
$$

Every timing error strictly smaller than this threshold meets the position requirement. The sign of the velocity does not affect the magnitude bound.
```
````

````{admonition} Independent practice problems
:class: exercise practice

**1. Quantifiers:** Which tolerance is specified first in a finite limit proof?

**2. Linear:** Find a sufficient delta for $\displaystyle\lim_{x\to4}(2x-1)=7$ and prove the implication.

**3. Quadratic:** Prove $\displaystyle\lim_{x\to1}x^2=1$ using a local radius of one.

**4. Reciprocal:** Prove $\displaystyle\lim_{x\to4}1/x=1/4$ using a local radius of two.

**5. Failure:** For $f(x)=0$ when $x<0$ and $f(x)=2$ otherwise, disprove the proposed limit $L=0$ at zero using the negated definition.

**6. One-sided:** Prove $\displaystyle\lim_{x\to0^+}\sqrt{x}=0$.

**7. Divergence:** Find a sufficient delta for $\displaystyle\lim_{x\to0}-1/x^2=-\infty$.

**8. Decay:** Find a positive threshold for $\displaystyle\lim_{x\to+\infty}2/x^2=0$.

**9. Growth:** Find a positive threshold for $\displaystyle\lim_{x\to-\infty}x^2=+\infty$.

**10. Measurement:** A cart moves along a line with an exact constant velocity of $3.0\,\mathrm{m/s}$. Its initial position is exact. Does an inclusive timing error bound of $5.0\,\mathrm{ms}$ guarantee a position error strictly below $0.015\,\mathrm{m}$? If the timing standard deviation is $5.0\,\mathrm{ms}$, what is the position standard deviation?

```{dropdown} Answers
:class-container: etamu-dropdown

1. The output tolerance $\epsilon$.
2. $\delta=\epsilon/2$; output error is $2|x-4|$.
3. $\delta=\min\{1,\epsilon/3\}$; the factor $|x+1|<3$.
4. $\delta=\min\{2,8\epsilon\}$; $|x|>2$ gives output error less than $|x-4|/8$.
5. Fix $\epsilon_0=1$; for every $\delta>0$ choose $x=\delta/2$, with output error 2.
6. $\delta=\epsilon^2$.
7. $\delta=1/\sqrt M$.
8. $R=\sqrt{2/\epsilon}$.
9. $R=\sqrt M$.
10. No; the maximum error equals $0.015\,\mathrm{m}$. The position standard deviation is $0.015\,\mathrm{m}$, not a maximum bound.
```
````
