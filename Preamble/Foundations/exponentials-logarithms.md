(foundations-exponentials)=
# Exponential and logarithmic functions

An exponential function describes change by a constant factor over equal increments of its independent variable. A logarithm answers the inverse question: what exponent produces a specified value? They occur in radioactive decay, electric circuits, attenuation, atmospheric models, sound intensity, and statistical mechanics. This section collects their algebra; their derivatives and integrals are developed in the calculus chapters.

## Exponential functions

Unlike a polynomial, an exponential places the variable in the exponent. Equal increments of the input therefore produce equal multiplicative changes in the output.

:::{admonition} Definition — Exponential function
:class: definition

For a real base $b>0$, $b\ne1$, the function $f(x)=b^x$ has domain $\mathbb R$ and range $(0,\infty)$. All such functions pass through $(0,1)$. They increase when $b>1$ and decrease when $0<b<1$. Their horizontal asymptote is $y=0$.
:::

Real powers of positive bases extend the rational powers discussed in [algebraic methods](algebra.md). In particular,

$$
\begin{aligned}
b^{x+y}&=b^x b^y, & b^{x-y}&=\frac{b^x}{b^y},\\
(b^x)^y&=b^{xy}, & b^{-x}&=\frac1{b^x}.
\end{aligned}
$$

For positive $a,b$, $(ab)^x=a^xb^x$. Positive bases are important: a negative base cannot be raised to every real exponent as a real-valued function.

The number $e\approx2.718281828$ is the base of the **natural exponential** $e^x=\exp(x)$. Its special role in rates of change is developed later; for now it obeys the same laws as other positive bases. An example of its origin is repeated compounding: as $n$ increases, $(1+1/n)^n$ approaches $e$. Formal treatment of such limiting processes belongs to calculus.

:::{figure} ../../_static/figures/exp-log.png
:alt: Left plot compares increasing e to x and decreasing e to negative x through (0,1); right plot compares e to x with natural logarithm reflected across y equals x and shows the asymptotes.
:class: custom-wide-figure
:name: exp-log-graphs

Growth and decay (left); the natural exponential and its inverse (right). The exponential has horizontal asymptote $y=0$, and the logarithm has vertical asymptote $x=0$.
:::

(exponential-log-rules)=
## Logarithms and their laws

To recover the exponent from a known exponential value, use the inverse operation: the logarithm.

:::{admonition} Definition — Logarithm
:class: definition

For $b>0$, $b\ne1$, and $x>0$,

$$
y=\log_b x\quad\Longleftrightarrow\quad b^y=x.
$$

The domain is $(0,\infty)$, the range is $\mathbb R$, and $\log_b1=0$. The logarithm is the inverse of $b^x$.
:::

The natural logarithm is $\ln x=\log_e x$. The common logarithm is $\log_{10}x$. In physics and applied mathematics $\log x$ can have either convention, so an explicit base or $\ln$ removes ambiguity.

:::{admonition} Reference — Logarithm laws
:class: formula

For $u,v>0$, $b>0$, $b\ne1$, and real $r$,

$$
\begin{aligned}
\log_b(uv)&=\log_b u+\log_b v,\\
\log_b(u/v)&=\log_b u-\log_b v,\\
\log_b(u^r)&=r\log_b u.
\end{aligned}
$$

The change-of-base formulas (first row) express both functions using base $e$. The inverse identities (second row) undo one operation with the other, for real $x$ and positive $u$.

$$
\begin{aligned}
\log_b u&=\frac{\ln u}{\ln b}, & b^x&=e^{x\ln b},\\
\ln(e^x)&=x, & e^{\ln u}&=u.
\end{aligned}
$$
:::

The product law follows by writing $u=b^p$, $v=b^q$; then $uv=b^{p+q}$. Taking the logarithm gives $p+q=\log_bu+\log_bv$. The quotient and power laws follow in the same way. Changing base follows from taking $\ln$ of $b^y=u$.

There is no general rule that splits a logarithm of a sum: $\ln(u+v)\ne\ln u+\ln v$ in general. Likewise, $\ln(x^2)=2\ln |x|$ for nonzero real $x$, not necessarily $2\ln x$.

:::{admonition} Example — Simplification and the original domain
:class: example

Expand $\ln\left[\dfrac{(x-1)^2}{x+3}\right]$. The numerator is positive except at $x=1$, and the denominator must be positive for the quotient to be positive. Hence

$$
\ln\left[\frac{(x-1)^2}{x+3}\right]
=2\ln|x-1|-\ln(x+3),
$$

on $x>-3$, $x\ne1$. The absolute value retains valid inputs below $1$.
:::

## Solving equations and inequalities

An exponential equation with the same base on both sides can be solved by equating exponents, since $b^x$ is one-to-one. Otherwise, isolate the positive exponential and take logarithms. For a logarithmic equation, check the domain before and after solving.

:::{admonition} Example — Solving for an exponent
:class: example

Solve $3^{2x-1}=7$. Taking $\ln$ gives $(2x-1)\ln3=\ln7$, so

$$
x=\frac12\left(1+\frac{\ln7}{\ln3}\right)
\approx1.386.
$$
:::

:::{admonition} Example — A logarithmic equation
:class: example

Solve $\ln(x-1)+\ln(x+2)=\ln10$. The original domain is $x>1$. Combining logs and equating arguments gives

$$
(x-1)(x+2)=10
\quad\Longrightarrow\quad
x^2+x-12=0.
$$

Factoring gives $x=3$ or $x=-4$; only $x=3$ is in the original domain.
:::

For inequalities, the order is preserved when a function is increasing and reversed when it is decreasing. Thus $e^x>5$ means $x>\ln5$, but $(1/2)^x>1/8=(1/2)^3$ means $x<3$. Multiplying or dividing by a negative logarithm likewise reverses an inequality.

## Exponential models in physics

A quantity $Q(t)=Q_0e^{kt}$ with $Q_0>0$ has constant ratio

$$
\frac{Q(t+\Delta t)}{Q(t)}=e^{k\Delta t}.
$$

If $k>0$ it grows, if $k<0$ it decays. For time $t$ in seconds, $k$ has units $\mathrm{s^{-1}}$ so that $kt$ is dimensionless. An exponential or logarithmic argument must be a dimensionless number; in particular, use $\ln(Q/Q_0)$, not a logarithm of a dimensional quantity in isolation.

For decay, define $\lambda=-k>0$ and the time constant $\tau=1/\lambda$. For growth, the doubling time is the time needed for the quantity to increase by a factor of two. The two models and their characteristic times are summarized together.

| Model | Quantity | Characteristic time |
|---|---|---|
| Growth ($k>0$) | $Q_0e^{kt}$ | $t_d=\ln2/k$ |
| Decay ($\lambda>0$) | $Q_0e^{-\lambda t}=Q_0e^{-t/\tau}$ | $t_{1/2}=\tau\ln2=\ln2/\lambda$ |

At $t=\tau$, the decaying quantity has fallen to $Q_0/e$. The half-life follows by setting $e^{-t_{1/2}/\tau}=1/2$ and taking natural logarithms. Similarly, setting $e^{kt_d}=2$ gives the doubling time. Neither a doubling time nor a half-life is in general the same as a time constant.

:::{admonition} Example — Discharging capacitor
:class: example

An ideal resistor-capacitor circuit discharges according to $V(t)=V_0e^{-t/(RC)}$, where $RC$ has units of time. If $V_0=12\,\mathrm V$ and $RC=0.80\,\mathrm s$, when does the voltage reach $3\,\mathrm V$?

$$
\frac{V}{V_0}=e^{-t/(RC)}
\quad\Longrightarrow\quad
t=RC\ln\left(\frac{V_0}{V}\right).
$$

Substitution gives $t=(0.80\,\mathrm s)\ln4\approx1.1\,\mathrm s$. The voltage fell to one quarter in two half-lives. The circuit model itself follows from a differential equation studied later.
:::

A logarithm can convert an exponential relationship into a linear one. For $Q(t)>0$,

$$
\ln\frac{Q(t)}{Q_0}=kt.
$$

A graph of the logarithm of the ratio against $t$ is a line with slope $k$. If $Q_0$ is unknown, use any fixed positive reference $Q_{\rm ref}$ with the same units: the intercept becomes $\ln(Q_0/Q_{\rm ref})$. For decay, a negative semilog slope estimates $-\lambda$.

:::{admonition} Example — Decibel differences
:class: example

The difference in sound intensity levels associated with two positive intensities $I_1$ and $I_2$ is

$$
\Delta\beta=10\log_{10}(I_2/I_1)\,\mathrm{dB}.
$$

An increase in intensity by a factor of $100$ is $20\,\mathrm{dB}$. Doubling intensity gives approximately $3.01\,\mathrm{dB}$. An amplitude ratio enters with a factor of $20$ rather than $10$ only when the relevant intensity is proportional to the square of that amplitude with the same proportionality constant.
:::

## Practice problems

::::{admonition} Practice problem 1 — Negative fractional exponents
:class: exercise practice

Express $8^{-2/3}$ exactly.

```{dropdown} Solution
:class-container: etamu-dropdown

The denominator of the exponent indicates a cube root, and the negative sign indicates a reciprocal. Since $\sqrt[3]{8}=2$, we obtain $8^{-2/3}=1/2^2=1/4$.
```
::::

::::{admonition} Practice problem 2 — Exponential simplification
:class: exercise practice

Simplify $e^{3x}e^{-x}/e^{x+2}$.

```{dropdown} Solution
:class-container: etamu-dropdown

When multiplying powers with the same base, add their exponents; when dividing, subtract the denominator exponent. Thus

$$
e^{3x}e^{-x}/e^{x+2}=e^{3x-x-(x+2)}=e^{x-2}.
$$
```
::::

::::{admonition} Practice problem 3 — Logarithmic domain
:class: exercise practice

Find the real domain of $\ln(9-x^2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

A real logarithm requires a strictly positive argument. Therefore $9-x^2>0$, or $x^2<9$. This is equivalent to $-3<x<3$, giving the domain $(-3,3)$. The endpoints are excluded because the logarithm of zero is undefined.
```
::::

::::{admonition} Practice problem 4 — Logarithmic expansion
:class: exercise practice

Expand $\log_2(x^3/y^2)$ for $x,y>0$.

```{dropdown} Solution
:class-container: etamu-dropdown

Apply the quotient rule first, then the power rule to each logarithm. Since $x,y>0$, both rules apply without additional restrictions:

$$
\begin{aligned}
\log_2(x^3/y^2) &= \log_2(x^3)-\log_2(y^2)\\
               &= 3\log_2x-2\log_2y.
\end{aligned}
$$
```
::::

::::{admonition} Practice problem 5 — Change of base
:class: exercise practice

Express $\log_5 11$ using natural logarithms.

```{dropdown} Solution
:class-container: etamu-dropdown

Use the change-of-base formula with the natural logarithm. Dividing the natural logarithm of the argument by that of the original base gives $\log_5 11=\ln11/\ln5$.
```
::::

::::{admonition} Practice problem 6 — Exponential equation with base 2
:class: exercise practice

Solve $2^{x+2}=32$.

```{dropdown} Solution
:class-container: etamu-dropdown

Write $32=2^5$. Because the exponential function with base 2 is one-to-one, equate the exponents: $x+2=5$. Subtracting 2 gives $x=3$.
```
::::

::::{admonition} Practice problem 7 — Natural exponential equation
:class: exercise practice

Solve $e^{2x}=9$.

```{dropdown} Solution
:class-container: etamu-dropdown

Take the natural logarithm of both positive sides to obtain $2x=\ln9$. Divide by 2 and use $9=3^2$ to find $x=(\ln9)/2=\ln3$.
```
::::

::::{admonition} Practice problem 8 — Logarithmic equation
:class: exercise practice

Solve $\ln(x+4)-\ln x=\ln3$.

```{dropdown} Solution
:class-container: etamu-dropdown

The logarithms require $x>0$. Combine them using the quotient rule to obtain $\ln((x+4)/x)=\ln3$. Equating arguments gives $x+4=3x$, hence $x=2$, which satisfies the domain.
```
::::

::::{admonition} Practice problem 9 — Exponential inequality
:class: exercise practice

Solve $(1/3)^{x-1}\le 1/27$.

```{dropdown} Solution
:class-container: etamu-dropdown

Rewrite $1/27=(1/3)^3$. Since the base is between zero and one, the exponential is decreasing, so $x-1\ge3$. Thus $x\ge4$.
```
::::

::::{admonition} Practice problem 10 — Radioactive half-life
:class: exercise practice

An isotope has half-life $6\,\mathrm h$. What fraction remains after $15\,\mathrm h$?

```{dropdown} Solution
:class-container: etamu-dropdown

Divide the elapsed time by the half-life to obtain $15/6=2.5$ half-lives. The remaining fraction is $2^{-5/2}\approx0.177$.
```
::::

::::{admonition} Practice problem 11 — Signal time constant
:class: exercise practice

A detector signal decreases as $S(t)=S_0e^{-t/\tau}$. It reaches $S_0/5$ after $8\,\mathrm s$. Find $\tau$.

```{dropdown} Solution
:class-container: etamu-dropdown

Divide by $S_0$ and take natural logarithms: $-(8\,\mathrm s)/\tau=-\ln5$. Solving gives $\tau=(8\,\mathrm s)/\ln5\approx4.97\,\mathrm s$.
```
::::

::::{admonition} Practice problem 12 — Intensity levels
:class: exercise practice

Compare the intensity levels of two signals with $I_2/I_1=0.01$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use the intensity-level difference $\beta_2-\beta_1=10\log_{10}(I_2/I_1)\,\mathrm{dB}$. Since $0.01=10^{-2}$, the second signal is $20\,\mathrm{dB}$ lower.
```
::::

::::{admonition} Practice problem 13 — Decay constant and half-life
:class: exercise practice

Two positive activity measurements at $t=0$ and $t=4\,\mathrm s$ are $A_0$ and $A_0e^{-2}$; find the decay constant and half-life.

```{dropdown} Solution
:class-container: etamu-dropdown

Assuming a single exponential decay law, compare $A(4\,\mathrm s)/A_0=e^{-2}$ with $e^{-\lambda(4\,\mathrm s)}$. Equating exponents gives $\lambda=0.50\,\mathrm{s^{-1}}$. Setting the remaining fraction to one half gives $t_{1/2}=\ln2/\lambda\approx1.39\,\mathrm s$.
```
::::
