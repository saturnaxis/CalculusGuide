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

A formula-heavy section may instead start with concise formula groups under stable topic labels. Put conditions beside formulas, then give selected derivations, examples, and exercises below or adjacent. Keep the canonical formula reference directly linked from relevant applications. Follow the trigonometric identities page as the current model.

## Media conventions

Optional media uses interactive, watch-video or animation callouts, with a static equivalent and direct link. No PhET; use local JS or permitted oPhysics embeds. Wide and tall figures use custom-wide-figure and custom-tall-figure.

Foundations lives in Preamble/Foundations and uses unnumbered headings. Main chapters use automatic heading numbering; do not manually duplicate it. Use descriptive worked-example titles and locally numbered problem boxes.
