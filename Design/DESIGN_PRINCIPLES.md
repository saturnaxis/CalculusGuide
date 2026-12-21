# Design principles

## Purpose and scope

This is a traditional calculus reference for undergraduate physics students and instructors. It supports students learning calculus concurrently with physics, students revisiting an earlier method, and anyone preparing for advanced work. For the instructor it identifies when topics are nominally taught, and where they are needed in the physics sequence.

1. **Reference first.** Present coherent mathematics: definitions, theorems, conditions, derivations or proofs, worked examples, formulas, and exercises. Do not turn chapters into syllabus paperwork, competency checklists, educational outcomes, or required activity sequences.
2. **Complete mathematical coverage.** Cover the conventional Calculus I–III topics regardless of local omissions. Include differential equations at survey depth and connect them to physics. The local calendar is advisory, not the architecture of the book.
3. **One canonical treatment.** Introduce a concise preview when an application precedes formal instruction. Link back to the full topic instead of silently teaching it twice. Make extensions from scalar to vector and multivariable calculus explicit.
4. **Mathematical accuracy and physical modeling.** Distinguish assumptions from results, finite changes from differentials, scalar from vector quantities, partial from total derivatives, and indefinite from definite integrals. Show domains and convergence conditions. In physical examples work symbolically first, substitute numbers last, and report units and interpretation.
5. **Readable solutions.** Provide enough algebra for a reader to follow, including intermediate transformations and why a method is chosen. Add proofs appropriate to an undergraduate calculus text; technical extensions may be optional. Present separate formula references and a graduated set of exercises, with grouped worked problems and a separate independent answer key.
6. **Optional modern media.** JS interactives allow direct mathematical exploration, custom Manim animations communicate geometric and temporal processes, and curated external videos provide another explanation. All essential arguments and results remain in the text, and media never block access to the next page.
7. **Visual continuity.** Start with the actual PHYS 2425 course stylesheet and existing book theme. Keep ETAMU blue/gold, readable equations and layout, recognizable exercise boxes and expandable solutions. Introduce only necessary guide-specific styles, without course-specific branding or analytics reuse.
8. **Original and attributable.** Independently write prose, examples, problems, code, and illustrations. Use references for scope and verification. Do not distribute proprietary source books or import OpenStax adaptations into the BY-only material without checking the individual license.
9. **Stable navigation.** Use permanent topic labels and predictable chapter filenames; current public navigation includes only authored pages. Crosswalk source sections and physics applications via the Design directory.
10. **Incremental delivery.** Complete a section or focused asset in a minor release; a transition to the next chapter constitutes a milestone after the preceding chapter is complete. Keep a changelog for every change and a milestone development narrative. In X.Y.ZZ, Y is the numbered chapter currently under development (0 = unnumbered Preamble).

11. **Reference-friendly mathematics.** Organize frequently retrieved formula families (trigonometric identities, derivative and integral rules, series and coordinate transformations, and vector calculus identities) under clearly labeled stable headings and direct links. Give conditions adjacent to the formulas; keep longer derivations and worked examples accessible but separate from the formula groups. Use the native Contents sidebar instead of duplicating an index in the article. Prefer readable grouped displays over wide formula tables. Link from applications back to canonical references; do not duplicate formula collections.

## Compact mathematical presentation

- **Horizontal organization.** Arrange short, independent, related formulas in two-column `align`/`align*` grids when space permits; use additional columns only for very short expressions. A single-column aligned list is not automatically a compact layout. Suppress numbering for reference grids unless a cross-reference requires it.
- **Semantic grouping.** Pair reciprocal functions, complementary identities, and forward/inverse transformations so their relationships are visible. Use equality chains for equivalent expressions, paired signs with an explanation when appropriate, and compact tables for classifications or domains rather than wide formula tables. Keep assumptions, domain exclusions, sign conventions and singular cases adjacent to the relevant formulas.
- **Vertical economy.** Introduce formulas with concise explanatory prose. Move simple expressions inline, combine related displays, and remove redundant rearrangements or duplicate collections when no reference value is lost. Use stable links to canonical treatments. Do not compress unrelated concepts into one grid or reduce mathematical font sizes merely to shorten pages.
- **Preserve reasoning.** Keep sequential derivations vertically aligned in reading order, with essential intermediate steps and explanations of nonobvious transformations. Preserve mathematical meaning, notation, subsection anchors and useful reference formulas during condensation. Use small, purposeful diagrams near the concepts they explain.
- **Responsive mathematics.** Verify equation grids at desktop, tablet and phone widths in both color modes. Split wide expressions or use narrower groups where necessary; allow controlled horizontal scrolling for genuinely long mathematics rather than clipping or shrinking it. Use guide-specific CSS overrides and preserve the imported PHYS 2425 stylesheet. Review rendered spacing as well as source row counts before milestone completion.

## Reader-facing repository and milestone hygiene

Root README is exclusively reader-facing: purpose, access, coverage, local reading, citation and license. All development history and instructions belong in Design/. Every chapter transition, including Preamble → Chapter 1, requires a repository cleanup, mathematical and visual audit, accessibility and media checks, dependency review, documentation reconciliation and strict build. Record findings in the milestone narrative and VERIFICATION.md. No PhET simulations; prefer original JS and use oPhysics where embedding is permitted.

## Preamble and native numbering

Mathematical Foundations belongs in the unnumbered Preamble, with reference pages for precalculus. Chapter 1 is Limits and Continuity. Use native Jupyter Book automatic numbering continuously across the three main parts: `numbered: false` for Preamble/reference and `numbered: true` for each main part. Do not add manual chapter/section numbers to H1 headings. Keep the derivative prototype as unpublished source until Chapter 2. Only authored and appropriately sequenced pages enter the public TOC. Develop chapters in numbered order; use early contextual previews where physics needs a later concept.

## Analytical notation and implementation workflow

Analytical explanations use traditional inverse trigonometric notation and explicit quadrant corrections. Keep two-argument angle functions in computational implementations, not analytical equations.

## Compact responsive interactives

Prioritize the mathematical visualization. Where the graph remains legible, place compact controls and numerical readouts beside it on wider embedded frames; stack the visualization above controls on narrow frames. Choose breakpoints based on iframe width and content, not device names. Preserve native keyboard controls, readable labels, touch targets, reset access and automatic frame sizing. Avoid duplicated controls and unnecessary vertical space. Check both layouts and color modes; use wider graphs when the mathematics requires them.

## Selective tab-sets

Group alternative representations of the same mathematical concept (for example a static figure and its interactive) using native Sphinx Design tab-sets. Default to the static figure; preserve its caption, numbering and reference labels. Keep sequential explanations and essential derivations outside tabs. Use short labels, responsive controls and accessible native tab behavior; verify hidden iframe activation, resizing, theme and keyboard access. Do not use tabs merely to conceal unrelated material.

## Complete, concise conceptual exposition

Explain each concept in connected prose: motivation, mathematical meaning, interpretation, conditions, limitations and relevant applications where appropriate. Do not impose repetitive headings for these elements. Expand thin explanations modestly; prioritize understanding over length or additional examples. Distinguish numerical or graphical evidence from proof.

## Display-style limits

Use `\displaystyle\lim` in inline mathematics throughout the book so the approach condition appears beneath the operator. Ordinary display equations already use display style. Check compact tables, captions, tab-sets and exercises for clipping and line spacing.

## Progressive exercise independence

Use visible embedded examples, one grouped worked-problem admonition with independent solution dropdowns, and one independent-practice admonition with a shared concise answer key. Existing Foundations solutions must be preserved until individually reviewed for migration.

### Retroactive design consistency

When adopting a new design or pedagogical standard, audit previously completed material, including the unnumbered Foundations preamble, and apply relevant changes before closing the release. Preserve mathematical coverage and keep proof-oriented exercises with full solutions where an answer alone would not suffice.

## Sidebar organization correction

Publish one document per numbered chapter. Keep section source files beside the chapter index and assemble them with MyST include directives. Use H1 for the chapter, H2 for sections and H3 for subsections; the native right Contents sidebar provides local navigation. Publish Foundations as one unnumbered document assembled from topic fragments, with topics in the right Contents sidebar; other Preamble entries remain standalone. Do not register included section fragments as separate TOC pages.

Group collections of mathematical laws and identities by operation or mathematical family, following the Foundations trigonometric identities pattern: descriptive headings, brief interpretive prose, compact aligned equations, and adjacent applicability conditions. Use native heading hierarchy.

### Mathematical readability and equation organization

Use inline mathematics for short expressions supporting prose. Display definitions, chained inequalities, implications, comparisons and substantive derivation steps in compact unnumbered blocks; group related expressions with aligned environments. Explain the reasoning in surrounding prose and group numerical parameters before substitution. Number equations only when a reference requires it. Apply the same standard to worked solutions, retaining concise independent answer keys. Avoid excessive displays for simple variables and values. Apply retroactively in section and milestone audits.

## Mathematical Language and Context

Write for students entering undergraduate calculus, including high school seniors with a precalculus background. Maintain the precision, standard vocabulary and academic tone of a traditional undergraduate calculus reference. Do not lower the mathematical level or replace established terminology merely because it may be unfamiliar.

- Introduce technical terms at their first meaningful use with enough context to understand and use them. Retain terms such as *hypothesis*, *radicand*, *monotonicity*, *parity*, *quantifier* and *multiplicity* thereafter.
- Explain straightforward terms inline; use a selective tip admonition when a definition, distinction, worked illustration or connection to prior mathematics merits separation from the main argument. Reuse existing admonition styling and avoid excessive callouts, repeated definitions or interruptions to derivations.
- Replace ambiguous instructional phrases with precise descriptions of the mathematical operation. In finite limit proofs, replace “work backward” with “determine a suitable value of delta” and “prove forward” with “verify the chosen value of delta.” For infinite-limit proofs or other tolerances, name the actual threshold or tolerance being determined and verified.
- Replace “punctured neighborhood” (including hyphenated/plural variants) with context-specific descriptions of an interval around the approach point excluding that point; preserve any one-sided or domain restrictions and the exact strict inequalities.
- Explain logical quantifiers, conditions and proof strategies as needed without weakening mathematical statements. Preserve formulas, proofs, assumptions, domain restrictions, units, canonical labels, practice answers, and the distinction between graphical/numerical evidence and proof.
- Review existing material retroactively with this standard. Do not use a global vocabulary replacement or impose an artificial reading-age score. See LANGUAGE_CONTEXT_GUIDE.md for decisions, audit findings and example treatments.

## Visualization-first interactive layout

Prioritize graph area for related comparisons: use side-by-side plots at sufficient width, stack on narrow frames, and place compact controls and numerical results beneath. Keep comparable axes aligned, label intermediate ticks, place legends adjacent to plots, and preserve keyboard controls and readable light/dark contrast. Audit existing interactives for applicability in the next chapter-wide review.

### MyST admonition syntax

Use backtick-fenced directives consistently with the companion JupyterBooks. Use native admonitions for default titles and custom admonitions with semantic classes for descriptive titles. Do not repeat the admonition type in the title. Use longer outer fences for nested directives.

### Digital-first reference organization

CalculusGuide is a digital reference companion, not a conventional textbook. Organize material for direct consultation using searchable headings, navigation, contextual explanations and cross-references. Do not add end-of-chapter reviews, summaries, glossaries or cumulative chapter exercise sets. Place worked examples and practice alongside the relevant instructional sections. Preserve the existing unnumbered Foundations reference and its practice material.
