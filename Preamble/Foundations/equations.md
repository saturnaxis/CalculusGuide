(foundations-equations)=
## Equations and inequalities

To solve an equation is to find all values for which the two sides agree, within the original domain. Equivalent operations preserve the solution set. Squaring both sides or multiplying by an expression that can vanish may produce extra candidate solutions; division by such an expression may lose solutions.

Solving an equation means finding every admissible input that makes both sides equal. Reversible operations preserve the solution set; squaring or multiplying by a potentially zero expression may not. Substitution into the original equation is therefore an important final check.

### Linear and quadratic equations

For $ax+b=c$ with $a\ne0$, $x=(c-b)/a$. If $a=0$, the equation has every real number as a solution if $b=c$, and none otherwise.

The zero-product property states that $uv=0$ precisely when $u=0$ or $v=0$. It allows us to solve factored polynomial equations. Completing the square in $ax^2+bx+c=0$ with $a\ne0$ gives

$$
\left(x+\frac b{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
$$

:::{admonition} Reference formula — Quadratic equation
:class: formula

$$
\begin{aligned}
D&=b^2-4ac, & x&=\frac{-b\pm\sqrt D}{2a}.
\end{aligned}
$$

For real coefficients and $a\ne0$, the discriminant $D$ classifies the roots.

| Discriminant | Distinct real roots |
|---|---|
| $D>0$ | Two |
| $D=0$ | One (repeated root) |
| $D<0$ | None |

Complex roots will be considered separately.
:::

:::{admonition} Example — Return to the ground
:class: example

A projectile is launched upward from height $y_0$ with speed $v_0$ under constant downward acceleration $g>0$. Its height is

$$
y(t)=y_0+v_0t-\frac12gt^2.
$$

For $y_0>0$, setting $y(t)=0$ gives

$$
t=\frac{v_0\pm\sqrt{v_0^2+2gy_0}}{g}.
$$

The minus sign gives a negative time, before the initial instant; the plus sign is the physical solution. Using $y_0=5.0\,\mathrm m$, $v_0=3.0\,\mathrm{m\,s^{-1}}$, $g=9.8\,\mathrm{m\,s^{-2}}$ gives $t\approx1.36\,\mathrm s$ before rounding.
:::

### Rational and radical equations

For a rational equation, find the excluded denominator zeros first. Multiply by a common denominator on that restricted domain, solve, and check against the original equation.

:::{admonition} Example — Rational equation
:class: example

Solve $2/(x-1)=3/(x+2)$ for $x\ne1,-2$. Multiplication by $(x-1)(x+2)$ gives $2(x+2)=3(x-1)$, so $x=7$. Both denominators are nonzero and both sides equal $1/3$.
:::

For radical equations, isolate the radical, identify sign restrictions, and square only after noting that potentially extraneous roots must be checked.

:::{admonition} Example — Extraneous roots
:class: example

Solve $\sqrt{x+6}=x$. The right-hand side must satisfy $x\ge0$. Squaring gives $x^2-x-6=0$, so $x=3$ or $x=-2$. Only $3$ satisfies the original equation: $\sqrt9=3$.
:::

### Inequalities and signs

Adding the same real number to both sides of an inequality preserves its direction. Multiplication or division by a positive number preserves direction; by a negative number it reverses direction. With an unknown sign, distinguish cases instead of multiplying blindly.

For polynomial or rational inequalities, factor and mark zeros of the numerator and denominator on a number line. Between consecutive such points a nonzero continuous polynomial or rational expression has constant sign. Determine the sign using a representative value on each interval; include numerator zeros only for non-strict inequalities, and never include denominator zeros.

:::{admonition} Example — Rational inequality
:class: example

Solve $(x-2)/(x+1)\ge0$. The critical values are $-1$ (undefined) and $2$ (zero).

| Interval | Sign of quotient |
|---|---|
| $(-\infty,-1)$ | Positive |
| $(-1,2)$ | Negative |
| $(2,\infty)$ | Positive |

The solution is $(-\infty,-1)\cup[2,\infty)$.
:::

:::{figure} ../../_static/figures/equations-sign-chart.png
:alt: Sign chart positive to the left of minus one and right of two, negative between them, with an open point at minus one and closed point at two.
:width: 540px

The highlighted intervals satisfy the inequality. The denominator zero is excluded even though equality is allowed at the numerator zero.
:::

### Simultaneous equations

Two linear equations in two unknowns represent two lines. When the lines cross at a unique point, elimination or substitution gives the solution. Parallel distinct lines give no solution; identical lines give infinitely many. For a general system, define the determinant $\Delta=ad-bc$. When $\Delta\ne0$, the equations and their unique solution can be read side by side:

$$
\begin{aligned}
ax+by&=p, & x&=\frac{dp-bq}{\Delta},\\
cx+dy&=q, & y&=\frac{aq-cp}{\Delta}.
\end{aligned}
$$

These expressions result from multiplying the first equation by $d$ and the second by $b$ and subtracting to eliminate $y$; the analogous elimination yields $y$. When the determinant vanishes, test the equations for consistency instead.

:::{figure} ../../_static/figures/equations-line-intersection.png
:alt: Lines 3x plus 2y equals 16 and x minus y equals 2 intersect at (4,2).
:width: 420px

The intersection represents a pair satisfying both equations, as in practice problem 9. Algebraic elimination determines the exact coordinates.
:::

:::{admonition} Example — Two interacting objects
:class: example

Two objects of masses $m_1,m_2$ have a common acceleration $a$ and an internal tension $T$. Suppose their force equations, along the positive direction of their motion, are $F-T=m_1a$ and $T=m_2a$. Adding eliminates the internal force to determine $a$; substitution into $T=m_2a$ then determines the tension:

$$
a=\frac{F}{m_1+m_2},\qquad
T=\frac{m_2F}{m_1+m_2}.
$$

For $F=12\,\mathrm N$, $m_1=2\,\mathrm{kg}$ and $m_2=4\,\mathrm{kg}$, the results are $a=2\,\mathrm{m\,s^{-2}}$ and $T=8\,\mathrm N$. Substitute into both original equations to check.
:::

### Practice problems

::::{admonition} Worked problems
:class: exercise practice

**1. Rational equation**

Solve $1/(x-2)=2/(x+1)$.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Exclude $x=2,-1$ before multiplying by the common denominator. This gives $x+1=2(x-2)$, hence $x=5$. It is allowed and both original sides equal $1/3$.
```

**2. Radical equation**

Solve $\sqrt{x+2}=x$ over the real numbers.

```{dropdown} Solution 2
:class-container: etamu-dropdown

The right side must be nonnegative, so $x\ge0$. Squaring gives

$$
x^2-x-2=(x-2)(x+1)=0.
$$

Reject $-1$ and check $\sqrt{2+2}=2$. Thus $x=2$.
```

**3. Rational inequality**

Solve $(x+4)/(x-1)<0$.

```{dropdown} Solution 3
:class-container: etamu-dropdown

The numerator vanishes at $-4$ and the denominator at $1$. The factors have opposite signs only between these points. Exclude both endpoints (strict inequality and undefined denominator), giving $(-4,1)$.
```

::::

::::{admonition} Independent practice problems
:class: exercise practice

**1. Linear equation**

Solve $5x-7=2x+8$.

**2. Factoring**

Solve $x^2-4x-5=0$.

**3. Discriminant**

Solve $2x^2+4x+3=0$ over the real numbers.

**4. Reversing inequalities**

Solve $-3x+6>12$.

**5. Polynomial inequality**

Solve $(x-3)(x+2)\le0$.

**6. Simultaneous equations**

Solve $3x+2y=16$ and $x-y=2$.

**7. Particle position**

A particle's position in metres is $x=4+3t-t^2$ with $t$ in seconds. At what nonnegative time is $x=0$?

```{dropdown} Answers
:class-container: etamu-dropdown

1. $x=5$.

2. $x=5,-1$.

3. $D=-8$; no real roots.

4. $x<-2$.

5. $[-2,3]$.

6. $x=4$, $y=2$.

7. $4\,\mathrm s$.
```
::::

