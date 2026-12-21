# Section authoring template

Copy and adjust this MyST template for a numbered chapter section included in its chapter index. For standalone unnumbered Preamble pages, promote headings by one level. Include only elements needed for the material. Use the conventional section title, no learning objectives.

`````md
(topic-label)=
## Topic title

Opening paragraph: introduce the mathematical question and the notation.

### Mathematical development

```{admonition} Definition — Name
:class: definition

State definition and domain, with displayed mathematics when appropriate.
```

```{admonition} Theorem — Name
:class: theorem

State hypotheses and conclusion.
```

Explain or derive result, showing important steps. Give proof when appropriate.

### Worked examples

```{admonition} Example — Descriptive title
:class: example

State the problem, show reasoning/calculation, and state result. Use units in physical applications.
```

### Reference formulas

```{admonition} Reference formulas
:class: formula

Key formulas with conditions and symbol meanings.
```

### Practice problems

````{admonition} Worked problems
:class: exercise practice

**1. Descriptive title**

State a self-contained problem.

```{dropdown} Solution 1
:class-container: etamu-dropdown

Show the decisive steps and interpret the result.
```
````

````{admonition} Independent practice problems
:class: exercise practice

**1. Descriptive title**

State a self-contained problem.

```{dropdown} Answers
:class-container: etamu-dropdown

1. Final result with units or domain as needed.
```
````
`````

For optional media insert near the mathematical passage it illustrates, following MULTIMEDIA_GUIDE.md. Use link targets and explanatory text. Before release check the crosswalk, mathematics, example solutions, relevant course timing and dependency coverage, source attribution, and rendered page.

### Dedicated reference pages

A formula-heavy section may instead start with concise formula groups under stable topic labels. Put conditions beside formulas, then give selected derivations, examples, and exercises below or adjacent. Keep the canonical formula reference directly linked from relevant applications. Use the compact presentation patterns below; do not copy single-column formula lists merely because they already exist.

### Media conventions

Optional media uses interactive, watch-video or animation callouts, with a static equivalent and direct link. No PhET; use local JS or permitted oPhysics embeds. Wide and tall figures use custom-wide-figure and custom-tall-figure.

Foundations lives in Preamble/Foundations and uses unnumbered headings. Main chapters use automatic heading numbering; do not manually duplicate it. Use descriptive worked-example titles and locally numbered problems.


### Compact mathematical presentation patterns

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

### Progressive exercise independence

Embed fully explained examples near concepts. Group worked problems in one admonition with independently collapsed numbered solutions. Group independent problems separately with a shared compact answer key. Preserve domains, units and mathematical breadth. Use `\displaystyle\lim` in inline mathematics. Explain motivation, meaning, conditions, limitations and applications in connected prose. Use tab-sets only for alternative representations, not sequential reasoning.

### Layout checks

Keep essential reasoning, restrictions, labels and anchors intact. Place small, purposeful diagrams near their explanation. Check paired grids at desktop, tablet and phone widths in light and dark modes; split wide groups rather than shrinking the math font. Rendered verification belongs in the integrated release check.

Foundations and numbered chapters each publish one document, with internal topics in the right Contents sidebar and no left-sidebar children.

### Mathematical language and context

Retain standard undergraduate mathematical terminology and introduce unfamiliar terms at their first meaningful use. A short inline explanation is sufficient for simple vocabulary. When context requires a more substantial explanation or illustration, use a selective native-style tip near the relevant passage:

````md
```{admonition} Hypotheses and conclusion
:class: tip

The hypotheses are the conditions of a theorem. When those conditions hold, the theorem guarantees its conclusion.
```
````

Avoid redundant tips or repeated definitions. Preserve mathematical rigor, formal notation and conditions; describe proof steps by the actual operation being performed. Follow DESIGN_PRINCIPLES.md and LANGUAGE_CONTEXT_GUIDE.md.

### Digital-first reference organization

CalculusGuide is a digital reference companion, not a conventional textbook. Organize material for direct consultation using searchable headings, navigation, contextual explanations and cross-references. Do not add end-of-chapter reviews, summaries, glossaries or cumulative chapter exercise sets. Place worked examples and practice alongside the relevant instructional sections. Preserve the existing unnumbered Foundations reference and its practice material.
