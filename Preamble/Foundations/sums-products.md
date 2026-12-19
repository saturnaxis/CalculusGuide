(foundations-sums)=
# Finite sums and products

Calculus often begins with a finite approximation and then considers a limit. Summation notation expresses these approximations compactly, and describes discrete physical systems such as collections of masses, forces or detector samples.

## Sigma notation

Sigma notation identifies the repeated operation, the term to be added, and the range of indices over which the addition takes place.

For integers $m\le n$,

$$
\sum_{k=m}^n a_k=a_m+a_{m+1}+\cdots+a_n.
$$

The index $k$ is a dummy variable: renaming it consistently changes nothing. There are $n-m+1$ terms, not necessarily $n$. An empty sum is zero.

:::{admonition} Example — Expand a sum
:class: example

The index starts at two and the sum has four terms:

$$
\sum_{k=2}^5 (2k-1)=3+5+7+9=24.
$$
:::

## Linearity, shifting and splitting indices

For constants $c,d$ independent of the index,

$$
\sum_{k=m}^n(ca_k+db_k)
=c\sum_{k=m}^n a_k+d\sum_{k=m}^n b_k.
$$

In particular, $\sum_{k=m}^n c=c(n-m+1)$. Substitution $j=k-m$ gives

$$
\sum_{k=m}^n a_k=\sum_{j=0}^{n-m}a_{j+m}.
$$

The limits and summand must both be changed. If $m\le p<n$, split the sum at $p$:

$$
\sum_{k=m}^n a_k=\sum_{k=m}^p a_k+\sum_{k=p+1}^n a_k.
$$

A product of two sums is not generally the sum of paired products. Distribution gives

$$
\left(\sum_{j=1}^m a_j\right)
\left(\sum_{k=1}^n b_k\right)
=\sum_{j=1}^m\sum_{k=1}^n a_jb_k.
$$

For finite rectangular index ranges the order of summation can be interchanged. A triangular range is different:

$$
\sum_{j=1}^n\sum_{k=1}^{j}a_{jk}
=\sum_{k=1}^n\sum_{j=k}^{n}a_{jk}.
$$

## Common finite sums

Choose a closed-form sum when the summand matches a known power or arithmetic progression; this avoids evaluating each term separately.

:::{admonition} Reference — Powers and arithmetic progressions
:class: formula

For nonnegative integer $n$,

$$
\begin{aligned}
\sum_{k=1}^n 1&=n,&
\sum_{k=1}^n k&=\frac{n(n+1)}2,\\
\sum_{k=1}^n k^2&=\frac{n(n+1)(2n+1)}6,&
\sum_{k=1}^n k^3&=\left[\frac{n(n+1)}2\right]^2.
\end{aligned}
$$

For $n\ge1$, an arithmetic progression with first term $a$, common difference $d$ and $n$ terms has sum

$$
S_n=na+\frac{dn(n-1)}2
=\frac n2[\text{first term}+\text{last term}].
$$
:::

Pairing the order $1+2+\cdots+n$ with its reverse gives $2S=n(n+1)$. To obtain the square sum, telescope $(k+1)^3-k^3=3k^2+3k+1$ for $k=0,\ldots,n$: the left side equals $(n+1)^3$. Insert the linear sum and solve for $\sum k^2$. Similarly, telescoping $(k+1)^4-k^4$ yields the cube sum after substituting the preceding formulas.

(finite-geometric)=
## Geometric sums

A geometric progression changes by a fixed multiplicative factor rather than a fixed additive difference.

For $n\ge1$,

$$
S_n=\sum_{k=0}^{n-1}ar^k=a+ar+ar^2+\cdots+ar^{n-1}.
$$

Multiplying by $r$ and subtracting cancels all intermediate terms: $(1-r)S_n=a(1-r^n)$. Therefore

$$
S_n=
\begin{cases}
a(1-r^n)/(1-r),&r\ne1,\\
na,&r=1.
\end{cases}
$$

This is a finite identity, so $|r|<1$ is not required. That condition becomes relevant for an infinite geometric series. A ratio $r=0$ gives the first term alone, interpreting the zeroth power as $1$ in the progression.

:::{admonition} Example — Successive reductions
:class: example

A signal contribution is initially $10$ units, and each of the next four contributions is half the previous one. The total is

$$
10\sum_{k=0}^4(1/2)^k
=10\frac{1-(1/2)^5}{1-1/2}=19.375.
$$

There are five contributions, including the initial one.
:::

## Telescoping sums

Terms with opposite signs cancel:

$$
\sum_{k=m}^n(b_{k+1}-b_k)=b_{n+1}-b_m.
$$

For instance,

$$
\sum_{k=1}^n\frac1{k(k+1)}
=\sum_{k=1}^n\left(\frac1k-\frac1{k+1}\right)
=1-\frac1{n+1}.
$$

The two fractions combine to give the original summand. The same cancellation appears in discrete changes and integration.

:::{figure} ../../_static/figures/telescoping-cancellation.png
:alt: Three expanded reciprocal differences with the two interior pairs marked for cancellation.
:width: 440px

For three terms, only the first and last reciprocals survive.
:::

## Product notation and factorials

Product notation plays the same role for repeated multiplication that sigma notation plays for repeated addition.

$$
\prod_{k=m}^n a_k=a_ma_{m+1}\cdots a_n.
$$

The empty product is one. For nonnegative integer $n$,

$$
n!=\prod_{k=1}^n k,\qquad 0!=1.
$$

For matching nonempty index ranges and a constant $c$ independent of $k$, the sum and product rules can be compared directly:

$$
\begin{aligned}
\sum_{k=m}^n ca_k&=c\sum_{k=m}^n a_k,&
\prod_{k=m}^n(ca_k)&=c^{n-m+1}\prod_{k=m}^n a_k,\\
\sum_{k=m}^n(a_k+b_k)&=\sum_{k=m}^n a_k+\sum_{k=m}^n b_k,&
\prod_{k=m}^n(a_k b_k)&=\left(\prod_{k=m}^n a_k\right)\left(\prod_{k=m}^n b_k\right).
\end{aligned}
$$

A constant factor per term becomes a power in a product, not a linear coefficient.

For $0\le k\le n$, the binomial coefficient is $\binom{n}{k}=n!/[k!(n-k)!]$. The finite binomial theorem is

$$
(a+b)^n=\sum_{k=0}^n \binom{n}{k} a^{n-k}b^k.
$$

In distributing the $n$ factors, a term with $k$ copies of $b$ occurs once for each choice of $k$ positions. There are $\binom{n}{k}$ such choices. This finite expansion is distinct from the infinite binomial series for noninteger exponents.

:::{admonition} Example — Expand a fourth power
:class: example

$$
(1+x)^4=1+4x+6x^2+4x^3+x^4.
$$

For $x=0.01$, the first two terms give $1.04$, while the exact expression is $1.04060401$. Later, series and approximation methods will quantify when dropping higher powers is justified.
:::

## Discrete physical models

For discrete particles of masses $m_k$ and position vectors $\mathbf r_k$, their total mass and center of mass are

$$
M=\sum_{k=1}^n m_k,\qquad
\mathbf r_{\rm cm}=\frac{\sum_{k=1}^n m_k\mathbf r_k}{M},\quad M>0.
$$

In Cartesian coordinates evaluate the sum component by component. For masses $2\,\mathrm{kg}$ at $x=1\,\mathrm m$ and $3\,\mathrm{kg}$ at $x=6\,\mathrm m$, the center of mass is $(2+18)/5=4\,\mathrm m$.

For force readings $F_k$ sampled over $n$ equal displacement steps $\Delta x$, approximate work along one dimension is $\sum_{k=1}^n F_k\Delta x$. This is exact if the force is constant over each step; otherwise accuracy depends on how the values represent the force. The limiting procedure will be developed in integration.

A sequence is an ordered list of terms $a_1,a_2,\ldots$ indexed by positive integers. A finite partial sum $S_n=\sum_{k=1}^n a_k$ is itself a sequence indexed by $n$. For example, $a_k=2k$ gives $S_n=n(n+1)$. Whether an infinite sequence or its partial sums approach a finite value is a question for the later chapter on sequences and series.

## Practice problems

::::{admonition} Practice problem 1 — Expanding a finite sum
:class: exercise practice

Expand and evaluate $\sum_{k=3}^6(k-1)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Substitute each integer index from $3$ through $6$ into $k-1$. The four terms are $2+3+4+5=14$.
```
::::

::::{admonition} Practice problem 2 — Linearity of summation
:class: exercise practice

Evaluate $\sum_{k=1}^{10}(3k+2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use linearity to separate the variable and constant terms: $3\sum_{k=1}^{10}k+2(10)$. The sum of the first ten integers is $10(11)/2=55$, so the result is $3(55)+20=185$.
```
::::

::::{admonition} Practice problem 3 — Sums of squares and cubes
:class: exercise practice

Evaluate $\sum_{k=1}^5 k^2$ and $\sum_{k=1}^4 k^3$.

```{dropdown} Solution
:class-container: etamu-dropdown

Apply the finite power-sum formulas. The sum of squares is $5(6)(11)/6=55$, and the sum of cubes is $[4(5)/2]^2=100$.
```
::::

::::{admonition} Practice problem 4 — Reindexing a sum
:class: exercise practice

Reindex $\sum_{k=2}^7 k^2$ so the new index begins at zero.

```{dropdown} Solution
:class-container: etamu-dropdown

Set $j=k-2$, so $k=j+2$. The original endpoints $2$ and $7$ become $0$ and $5$. The equivalent sum is $\sum_{j=0}^5(j+2)^2$.
```
::::

::::{admonition} Practice problem 5 — Finite geometric sum
:class: exercise practice

Find $\sum_{k=0}^5 3(2)^k$.

```{dropdown} Solution
:class-container: etamu-dropdown

There are six terms, with first term $3$ and common ratio $2$. Apply the finite geometric-sum formula: $3(1-2^6)/(1-2)=189$.
```
::::

::::{admonition} Practice problem 6 — Exact geometric sum
:class: exercise practice

Evaluate $\sum_{k=0}^7(1/3)^k$ exactly.

```{dropdown} Solution
:class-container: etamu-dropdown

There are eight terms with first term $1$ and ratio $1/3$. The geometric-sum formula gives

$$
(1-3^{-8})/(1-1/3)=3280/2187.
$$
```
::::

::::{admonition} Practice problem 7 — Unit common ratio
:class: exercise practice

Evaluate a geometric sum with first term $5$, ratio $1$, and $12$ terms.

```{dropdown} Solution
:class-container: etamu-dropdown

When the common ratio is one, every term equals the first term. Add twelve copies of $5$ to obtain $12(5)=60$. The usual geometric-sum quotient is undefined at ratio one.
```
::::

::::{admonition} Practice problem 8 — Telescoping sum
:class: exercise practice

Find $\sum_{k=1}^{10}1/[k(k+1)]$.

```{dropdown} Solution
:class-container: etamu-dropdown

Decompose each term using $1/[k(k+1)]=1/k-1/(k+1)$. When the terms are added, the intermediate reciprocals cancel, leaving the first positive and last negative terms: $1-1/11=10/11$.
```
::::

::::{admonition} Practice problem 9 — Products and factorials
:class: exercise practice

Evaluate $\prod_{k=2}^5 k$ and $6!$.

```{dropdown} Solution
:class-container: etamu-dropdown

Expand the product over the integers from $2$ through $5$: $2\cdot3\cdot4\cdot5=120$. By definition, $6!=1\cdot2\cdot3\cdot4\cdot5\cdot6=720$.
```
::::

::::{admonition} Practice problem 10 — Binomial coefficients
:class: exercise practice

Find $\binom{7}{2}$ and the coefficient of $x^3$ in $(1+x)^5$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use the factorial definition to obtain $\binom{7}{2}=7\cdot6/2=21$. In the binomial expansion of $(1+x)^5$, the coefficient of $x^3$ is $\binom{5}{3}=5!/(3!2!)=10$.
```
::::

::::{admonition} Practice problem 11 — Binomial expansion
:class: exercise practice

Expand $(2-x)^3$.

```{dropdown} Solution
:class-container: etamu-dropdown

Apply the binomial theorem with terms $2$ and $-x$. The coefficients are $1,3,3,1$, so the expansion is

$$
\begin{aligned}
(2-x)^3 &= 2^3+3(2^2)(-x)\\
        &{}+3(2)(-x)^2+(-x)^3\\
        &= 8-12x+6x^2-x^3.
\end{aligned}
$$
```
::::

::::{admonition} Practice problem 12 — Double sum
:class: exercise practice

Evaluate $\sum_{j=1}^3\sum_{k=1}^2 jk$ and check by multiplying two sums.

```{dropdown} Solution
:class-container: etamu-dropdown

For each fixed $j$, the inner sum is $j(1+2)=3j$. Summing over $j$ gives $3(1+2+3)=18$. Because the summand separates into a product of independent factors, the check is $(1+2+3)(1+2)=18$.
```
::::

::::{admonition} Practice problem 13 — Center of mass
:class: exercise practice

Masses $1,2,3\,\mathrm{kg}$ are at $x=0,2,4\,\mathrm m$. Find the center of mass.

```{dropdown} Solution
:class-container: etamu-dropdown

The center of mass is the mass-weighted mean position, $x_{\mathrm{cm}}=\sum_i m_ix_i/\sum_i m_i$. The weighted sum is $16\,\mathrm{kg\,m}$ and the total mass is $6\,\mathrm{kg}$, giving $x_{\mathrm{cm}}=8/3\,\mathrm m$.
```
::::

::::{admonition} Practice problem 14 — Discrete work
:class: exercise practice

During four successive $0.5\,\mathrm m$ steps the constant forces are $2,4,-1,3\,\mathrm N$. Find total work.

```{dropdown} Solution
:class-container: etamu-dropdown

For each step, multiply the signed force along the displacement by the step length. Since every step has the same length, factor it out of the sum:

$$
W=(2+4-1+3)(0.5)\,\mathrm{N\,m}=4\,\mathrm J.
$$

The negative force contributes negative work.
```
::::
