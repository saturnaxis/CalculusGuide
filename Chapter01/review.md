(limits-chapter-review)=
````{admonition} Chapter review — Limits and Continuity
:class: note

The central question of this chapter is whether a function approaches a specified value as its input approaches a point or becomes unbounded. A limit need not equal the function value. Continuity adds that requirement; the formal definition makes the limiting assertion precise.

**Choosing an analytical method**

| Situation | Method and conditions |
|---|---|
| Continuous expression at the target | Substitute within the domain. |
| Quotient with numerator and denominator approaching zero | Factor or rationalize, preserving equality away from the excluded point. |
| Trigonometric ratio near zero | Use the standard sine limit with angles in radians. |
| Different behavior on opposite sides | Evaluate the one-sided limits separately. |
| Rational function at infinity | Divide by the dominant power and examine the direction of approach. |
| Bounded expression multiplied by a vanishing factor | Apply the Squeeze Theorem. |
| Existence of a root or extremum | Check the continuity and interval hypotheses of the relevant theorem. |
| Prescribed output tolerance | Establish a suitable input bound using the formal definition. |
| Physical approximation | State the model domain, units and reference quantity for any relative error. |

Revisit {ref}`limits-introduction`, {ref}`limits-laws`, {ref}`limits-trigonometric`, {ref}`limits-infinite`, {ref}`limits-continuity`, {ref}`limits-formal-definition` and {ref}`limits-applications` as needed. A numerical table or graph can suggest a limit, but an analytical argument establishes it.
````

````{admonition} Cumulative practice problems
:class: exercise practice

Select and justify the method before evaluating each limit. State when a two-sided limit does not exist. For physical quantities, retain units and distinguish exact results from approximations.

**1.** Let $f(x)=x+2$ for $x<1$ and $f(x)=4-x$ for $x\geq1$. Find both one-sided limits at $1$, the two-sided limit and $f(1)$.

**2.** Let $g(x)=2$ for $x<0$, $g(0)=3$ and $g(x)=4$ for $x>0$. Determine the one-sided limits and whether changing only $g(0)$ can make the function continuous there.

**3.** Evaluate $\displaystyle\lim_{x\to3}(x^2-9)/(x-3)$ and identify the excluded input in the original expression.

**4.** Evaluate $\displaystyle\lim_{h\to0}(\sqrt{9+h}-3)/h$ by rationalization.

**5.** Evaluate $\displaystyle\lim_{x\to0}\sin(4x)/(2x)$, with $x$ in radians.

**6.** Use the Squeeze Theorem to evaluate $\displaystyle\lim_{x\to0}x^2\cos(1/x)$.

**7.** Determine both one-sided limits of $(x+1)/(x-2)$ at $x=2$.

**8.** Evaluate $\displaystyle\lim_{x\to-\infty}(3x^2+x)/(2x^2-1)$.

**9.** Find $A$ so that $f(x)=Ax+1$ for $x<2$ and $f(x)=x^2+3$ for $x\geq2$ is continuous at $2$.

**10.** Explain why $x^3+x-1=0$ has at least one solution in $(0,1)$. Does the Intermediate Value Theorem alone establish uniqueness?

**11.** Prove $\displaystyle\lim_{x\to2}(3x-1)=5$ using the epsilon-delta definition.

**12.** For $f(x)=x^2$ near $x=2$, find a positive $\delta$ ensuring $|f(x)-4|<0.1$ whenever $0<|x-2|<\delta$. Use the additional bound $|x-2|<1$.

**13.** A particle undergoing constant acceleration has position $s(t)=s_0+ut+at^2/2$, where $u=2\,\mathrm{m/s}$ and $a=3\,\mathrm{m/s^2}$. Use a difference quotient to find its instantaneous velocity at $t=4\,\mathrm{s}$.

**14.** A rod of length $2\,\mathrm m$ has linear density $\lambda(x)=\lambda_0+kx$, with $\lambda_0=1\,\mathrm{kg/m}$ and $k=2\,\mathrm{kg/m^2}$. Find the endpoint mass bounds for $n$ equal subdivisions, their common limit and the smallest positive integer $n$ for which the bound width is at most $0.2\,\mathrm{kg}$.

```{dropdown} Answers
:class-container: etamu-dropdown

1. The left expression approaches $1+2=3$ and the right expression approaches $4-1=3$. Both agree with $f(1)=3$, so the two-sided limit is $3$.
2. Left $2$, right $4$; no two-sided limit, so no choice of $g(0)$ makes it continuous.
3. Factor the numerator: $(x-3)(x+3)/(x-3)=x+3$ for $x\ne3$. The limit is $6$; the original expression excludes $x=3$.
4. $1/6$; multiply by the conjugate to obtain $1/(\sqrt{9+h}+3)$ for nonzero $h$ near zero. The radicand is positive near zero and the new denominator approaches $6$.
5. $2$; write the ratio as $2\sin(4x)/(4x)$.
6. $0$; bound the expression between $-x^2$ and $x^2$.
7. The numerator approaches $3>0$ while the denominator approaches zero through negative values on the left and positive values on the right. Thus the left limit is $-\infty$ and the right limit is $+\infty$; no two-sided limit exists.
8. Divide numerator and denominator by $x^2$ to obtain $(3+1/x)/(2-1/x^2)$. The reciprocal terms vanish as $x\to-\infty$, giving $3/2$.
9. $A=3$, from $2A+1=7=f(2)$. Each branch is continuous on its own domain; matching the one-sided limits to the function value establishes continuity at $2$.
10. The polynomial is continuous on $[0,1]$ and takes values $-1$ and $1$ at the endpoints. The Intermediate Value Theorem guarantees existence, not uniqueness.
11. For any $\epsilon>0$, choose $\delta=\epsilon/3$. If $0<|x-2|<\delta$, then $|(3x-1)-5|=3|x-2|<\epsilon$.
12. Choose $\delta=\min(1,0.1/5)=0.02$. If $0<|x-2|<\delta$, then $|x+2|\leq |x-2|+4<5$, so $|x^2-4|=|x-2||x+2|<5\delta=0.1$.
13. For $h\ne0$, expanding $[s(t+h)-s(t)]/h$ cancels $s_0$ and gives $u+at+ah/2$. Taking $h\to0$ yields $u+at=14\,\mathrm{m/s}$ at the specified time.
14. The density increases along the rod, so left and right endpoint sums bound its mass. With segment width $L/n$, the arithmetic sums give $\lambda_0L+(kL^2/2)(1\mp1/n)$, respectively. Substitution gives $(6-4/n)\,\mathrm{kg}$ and $(6+4/n)\,\mathrm{kg}$. Both approach $6\,\mathrm{kg}$, so the Squeeze Theorem gives that mass. The width is $(8/n)\,\mathrm{kg}$; requiring it to be at most $0.2\,\mathrm{kg}$ gives $n\geq40$, with minimum $40$.
```
````
