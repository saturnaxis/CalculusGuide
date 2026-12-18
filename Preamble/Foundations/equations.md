(foundations-equations)=
# Equations and inequalities

To solve an equation is to find all values for which the two sides agree, within the original domain. Equivalent operations preserve the solution set. Squaring both sides or multiplying by an expression that can vanish may produce extra candidate solutions; division by such an expression may lose solutions.

## Linear and quadratic equations

For $ax+b=c$ with $a\ne0$, $x=(c-b)/a$. If $a=0$, the equation has every real number as a solution if $b=c$, and none otherwise.

The zero-product property states that $uv=0$ precisely when $u=0$ or $v=0$. It allows us to solve factored polynomial equations. Completing the square in $ax^2+bx+c=0$ with $a\ne0$ gives

$$
\left(x+\frac b{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
$$

:::{admonition} Reference formula — Quadratic equation
:class: formula

$$
x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.
$$

The discriminant $D=b^2-4ac$ determines the number of distinct real roots: two when $D>0$, one when $D=0$, and none when $D<0$. Complex roots will be considered separately.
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

## Rational and radical equations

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

## Inequalities and signs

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

## Simultaneous equations

Two linear equations in two unknowns represent two lines. When the lines cross at a unique point, elimination or substitution gives the solution. Parallel distinct lines give no solution; identical lines give infinitely many. More generally,

$$
a x+b y=p,\qquad c x+d y=q
$$

has a unique solution when $ad-bc\ne0$:

$$
x=\frac{dp-bq}{ad-bc},\qquad y=\frac{aq-cp}{ad-bc}.
$$

These expressions result from multiplying the first equation by $d$ and the second by $b$ and subtracting to eliminate $y$; the analogous elimination yields $y$. When the determinant vanishes, test the equations for consistency instead.

:::{admonition} Example — Two interacting objects
:class: example

Two objects of masses $m_1,m_2$ have a common acceleration $a$ and an internal tension $T$. Suppose their force equations, along the positive direction of their motion, are $F-T=m_1a$ and $T=m_2a$. Adding eliminates the internal force:

$$
a=\frac{F}{m_1+m_2},\qquad
T=\frac{m_2F}{m_1+m_2}.
$$

For $F=12\,\mathrm N$, $m_1=2\,\mathrm{kg}$ and $m_2=4\,\mathrm{kg}$, the results are $a=2\,\mathrm{m\,s^{-2}}$ and $T=8\,\mathrm N$. Substitute into both original equations to check.
:::

## Practice problems

:::{admonition} Exercises
:class: exercise

1. Solve $5x-7=2x+8$.
2. Solve $x^2-4x-5=0$.
3. Solve $2x^2+4x+3=0$ over the real numbers.
4. Solve $1/(x-2)=2/(x+1)$.
5. Solve $\sqrt{x+2}=x$ over the real numbers.
6. Solve $-3x+6>12$.
7. Solve $(x-3)(x+2)\le0$.
8. Solve $(x+4)/(x-1)<0$.
9. Solve $3x+2y=16$ and $x-y=2$.
10. A particle's position in metres is $x=4+3t-t^2$ with $t$ in seconds. At what nonnegative time is $x=0$?
:::

```{dropdown} Answers and selected solutions
:class-container: etamu-dropdown

1. $x=5$.
2. $(x-5)(x+1)=0$; $x=5,-1$.
3. No real roots ($D=-8$).
4. $x+1=2(x-2)$ gives $x=5$, allowed.
5. $x^2-x-2=(x-2)(x+1)=0$. Since $x\ge0$, only $x=2$ is valid.
6. $x<-2$.
7. $[-2,3]$.
8. $(-4,1)$.
9. Substitute $x=y+2$ to get $5y+6=16$, so $y=2$, $x=4$.
10. $t^2-3t-4=(t-4)(t+1)=0$; $t=4\,\mathrm s$.
```
