# Section authoring template

Copy and adjust this MyST template. Include only elements needed for the material. Use the conventional section title, no learning objectives.

````md
(topic-label)=
# Topic title

Opening paragraph: introduce the mathematical question and the notation.

## Mathematical development

:::{admonition} Definition — Name
:class: definition

State definition and domain, with displayed mathematics when appropriate.
:::

:::{admonition} Theorem — Name
:class: theorem

State hypotheses and conclusion.
:::

Explain or derive result, showing important steps. Give proof when appropriate.

## Worked examples

:::{admonition} Example — Descriptive title
:class: example

State the problem, show reasoning/calculation, and state result. Use units in physical applications.
:::

## Reference formulas

:::{admonition} Reference formulas
:class: formula

Key formulas with conditions and symbol meanings.
:::

## Practice problems

::::{admonition} Practice problem 1 — Descriptive title
:class: exercise practice

State one self-contained problem here.

```{dropdown} Solution
:class-container: etamu-dropdown

Explain the method, work through the decisive step and interpret the result.
```
::::
````

For optional media insert near the mathematical passage it illustrates, following MULTIMEDIA_GUIDE.md. Use link targets and explanatory text. Before release check the crosswalk, mathematics, example solutions, relevant course timing and dependency coverage, source attribution, and rendered page.

## Dedicated reference pages

A formula-heavy section may instead start with concise formula groups under stable topic labels. Put conditions beside formulas, then give selected derivations, examples, and exercises below or adjacent. Keep the canonical formula reference directly linked from relevant applications. Use the compact presentation patterns below; do not copy single-column formula lists merely because they already exist.

## Media conventions

Optional media uses interactive, watch-video or animation callouts, with a static equivalent and direct link. No PhET; use local JS or permitted oPhysics embeds. Wide and tall figures use custom-wide-figure and custom-tall-figure.

Foundations lives in Preamble/Foundations and uses unnumbered headings. Main chapters use automatic heading numbering; do not manually duplicate it. Use descriptive worked-example titles and locally numbered problem boxes.


## Compact mathematical presentation patterns

Introduce each group with a sentence explaining its purpose. Choose the layout according to the mathematical relationship, not simply the number of equations. Use inline mathematics for short incidental expressions, compact tables for classifications, and equality chains for equivalent forms. Do not duplicate the native Contents sidebar.

### Independent formulas: paired grid

Use the existing MyST/MathJax convention of a standalone `align` environment with `\notag` on each unnumbered row. Pair related expressions; keep restrictions immediately adjacent. For example:

```md
For a point $(x,y)$ on a circle of radius $r>0$, the trigonometric functions occur in reciprocal pairs.

\begin{align}
\sin\theta &= y/r, & \csc\theta &= r/y, \notag\\
\cos\theta &= x/r, & \sec\theta &= r/x, \notag\\
\tan\theta &= y/x, & \cot\theta &= x/y. \notag
\end{align}

Each denominator must be nonzero.
```

### Forward and inverse transformations

Label the two directions in the introductory sentence. Pair corresponding equations where the widths permit; otherwise use two clearly labeled compact groups.

```md
The left column converts polar coordinates to Cartesian coordinates; the right column gives the inverse.

\begin{align}
x &= r\cos\theta, & r &= \sqrt{x^2+y^2}, \notag\\
y &= r\sin\theta, & \theta &= \operatorname{atan2}(y,x). \notag
\end{align}

Use $r\geq 0$ and $-\pi<\theta\leq\pi$, choosing $\pi$ on the negative horizontal axis. The angle is undefined at the origin.
```

### Sequential derivations

Keep dependent steps vertically aligned, rather than placing them side by side. Explain the decisive operation and state the result.

```md
Complete the square by adding and subtracting the square of half the linear coefficient.

\begin{align}
x^2+6x+5 &= x^2+6x+9-9+5 \notag\\
&=(x+3)^2-4. \notag
\end{align}

The equivalent form identifies the vertex as $(-3,-4)$.
```

### Individual practice problem with narrated solution

Use four colons for the outer admonition and a nested dropdown without an `open` option. Preserve the original question and local problem number during revisions. Do not use a heading for each problem or a shared answers dropdown.

````md
::::{admonition} Practice problem 1 — Domain of a quotient
:class: exercise practice

Find the domain of $f(x)=1/(x^2-9)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the denominator to identify where division by zero occurs:

$$
x^2-9=(x-3)(x+3).
$$

Exclude both zeros, so the domain is $\mathbb R\setminus\{-3,3\}$.
```
::::
````

### Layout checks

Keep essential reasoning, restrictions, labels and anchors intact. Place small, purposeful diagrams near their explanation. Check paired grids at desktop, tablet and phone widths in light and dark modes; split wide groups rather than shrinking the math font. Rendered verification belongs in the integrated release check.
