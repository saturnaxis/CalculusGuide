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

:::{admonition} Exercises
:class: exercise

1. Direct technique.
2. More involved calculation.
3. Conceptual or geometric reasoning.
4. Physics application.
5. Synthesis or optional challenge.
:::

```{dropdown} Selected answers and solutions
:class-container: etamu-dropdown

Number answers to match exercises. Include enough derivation for selected problems.
```
````

For optional media insert near the mathematical passage it illustrates, following MULTIMEDIA_GUIDE.md. Use link targets and explanatory text. Before release check the crosswalk, mathematics, example solutions, relevant course timing and dependency coverage, source attribution, and rendered page.

## Dedicated reference pages

A formula-heavy section may instead start with a linked index and concise formula groups under stable topic labels. Put conditions beside formulas, then give selected derivations, examples, and exercises below or adjacent. Keep the canonical formula reference directly linked from relevant applications. Follow the trigonometric identities page as the current model.

## Media conventions

Optional media uses interactive, watch-video or animation callouts, with a static equivalent and direct link. No PhET; use local JS or permitted oPhysics embeds. Wide and tall figures use custom-wide-figure and custom-tall-figure.

Foundations lives in Preamble/Foundations and uses unnumbered headings. Main chapters use automatic heading numbering; do not manually duplicate it. Use descriptive worked-example titles and locally numbered practice lists.
