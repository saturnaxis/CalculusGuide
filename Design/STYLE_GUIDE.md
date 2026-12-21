# Style guide

## Inherited presentation

Baseline: [PHYS 2425 IntroPhysics](https://github.com/saturnaxis/IntroPhysics), classic Jupyter Book 1 / Sphinx Book Theme. The inherited stylesheet is `_static/custom.css`; preserve it as upstream. Source: `_static/custom.css` at repository commit 30fb18b3bbdafc4510046008706cc67171fefcd4 (snapshot accessed 2026-12-18). Upstream color tokens ETAMU blue #0033A0, gold #F2A900. It defines the exercise, ETAMU dropdown, numeric table, figure/caption, and responsive video patterns.

Put extensions/overrides in `_static/calculus.css`. No institution analytics ID, PHYS 2425 icon, personal TTS assets, or course-only functionality is inherited. This book adopts the same visual language, not its course exercise workflow. Jupyter Book 2 is not a drop-in upgrade.

## Markup

- Prefer MyST Markdown with one H1 per published chapter or standalone Preamble page; H2 for chapter sections and H3 for their subsections. Preamble/Foundations and references are unnumbered. Do not put manual chapter or section numbers in H1 headings; main calculus parts use native continuous Jupyter Book numbering.
- Use inline dollar math and display double-dollar math; align lengthy derivations with aligned environments. Add explicit labels and MyST references for equations repeatedly cited.
- Definition, theorem, formula, example and exercise boxes use the standard admonition with the respective class (see template). Blue distinguishes definitions/theorems/examples, gold exercises/reference formulas. Reserve highlighting for reference value, not every paragraph. For a titled tip use `` ```{admonition} Title ``, followed by `:class: tip` and a blank line before the body. Do not append a title to `{tip}`; that directive treats the title as body content.
- Use `{dropdown}` with `:class-container: etamu-dropdown` for solutions. Never hide the initial problem or principal mathematical derivation in a required dropdown.
- Tables fit the page. Use `etamu-table` for numeric lookup tables only. Avoid wide tables of long equations; break them into groups. Use figures with alt text and nearby captions.
- Use the existing theme's light/dark mode; test both including manual mode switch, and tablet/mobile. Do not use color as the only identifier.
- When a chapter grows beyond one page split it into named files within `ChapterNN/`, and leave a chapter landing page if useful.

## Reference-friendly presentation

For a substantial formula collection, use a dedicated page with native Contents navigation, explicit MyST reference labels for each family, grouped display math, and domain restrictions alongside each group. Keep the mathematical explanation and selected derivations separate from the primary lookup blocks. Avoid turning a quick-reference page into a wide table of dense equations. Cross-link applications and the landing page directly to the canonical formulas. The trigonometric identities page is the example to follow for later derivative, integral, series, coordinate, and vector-calculus references.

## Mathematics and physics

Use standard notation (see public notation page). State independent variables and domains. Avoid unexplained symbols. Use bold vectors and hats for unit vectors; distinguish vector-valued functions and magnitudes. Use upright unit symbols and a space between value and unit. Use radians for trig differentiation, and state sign and coordinate conventions. Avoid gratuitous decimal approximations.

Use plain worked-example titles ("Find a derivative from the definition", "Motion with a variable force"), not prescriptive workflow labels. A derivation or worked example should identify the question, show the mathematical reasoning in prose/equations, and interpret results. Physics applications may use a diagram or optional Python check. Label optional advanced material and do not require it as a prerequisite to a preceding chapter.

## Media

Use the standard responsive frame class, accessible names, fallback text, and logical heading order. Keep JS and CSS local and namespaced. Static fallback or printed derivation must convey the mathematical result.

## Authorship pattern

Start from SECTION_TEMPLATE.md. Verify references using the crosswalk, write original content, run mathematical checks, add appropriate practice problems and individual worked solutions, then render and inspect. Test special cases and endpoints, especially in interactives.

## Unified style (0.0.02)

Keep original PHYS 2425 custom.css unchanged. figures.css adds ModernPhysics-inspired wide/tall figures and SPOCK-inspired equation overflow and layout refinements. media.css separates teal interactive and purple video/animation callouts from blue/gold mathematics. Shared interactive.css is loaded only inside standalone frames. See STYLE_DEMO.md for a private presentation fixture; the original derivative prototype (now included in Chapter 2) demonstrates the original media pattern. The Foundations functions page demonstrates live responsive media.

In 0.0.03 standalone interactive assets move to _extras/_static/interactives and are copied via html_extra_path. This retains their public URLs while preventing Jupyter Book from injecting iframe-specific CSS/JS into the main page.

## Functions and trigonometry pattern (0.0.06)

Introduce each group of equations with a question, geometric argument or reason to use it. Interpret the result and state restrictions. Group reciprocal pairs or comparable formulas in a standalone AMS align environment. Keep long expressions on separate lines. Inspect on a narrow screen. Use the native Contents menu and stable subsection labels, without a duplicate formula index.

Keep prompts visible in grouped worked and independent practice admonitions. Worked problems have individually collapsed numbered solutions; independent practice has a shared compact answer key. Retain domains, signs and units. Check each toggle independently.

Use gold bells on blue headers and blue bells on gold headers. Keep guide overrides in calculus.css. Use short figure captions and meaningful alt text. Run python scripts/figures_foundations_06.py with Matplotlib and NumPy to regenerate this release's eight illustrations.

## Conceptual exposition and limit notation

Use concise connected prose that explains motivation, meaning, interpretation, conditions, limitations and relevant applications. Distinguish evidence from proof. In inline math write `$\displaystyle\lim_{x\to a} f(x)$`; display equations need no redundant style command. Check taller inline expressions for clipping and spacing in compact layouts.

## Progressive exercise independence

Use visible embedded examples, one grouped worked-problem admonition with independent solution dropdowns, and one independent-practice admonition with a shared concise answer key. Existing Foundations solutions must be preserved until individually reviewed for migration.

Foundations uses native nested TOC sections under its unnumbered index; numbered chapters have no left-sidebar children.

Group collections of mathematical laws and identities by operation or mathematical family, following the Foundations trigonometric identities pattern: descriptive headings, brief interpretive prose, compact aligned equations, and adjacent applicability conditions. Use native heading hierarchy.

Use backtick fences for MyST admonitions and nested directives. Use native directives for default titles, custom admonitions with semantic classes for descriptive titles, and no redundant Tip prefix. Outer fences must be longer than every enclosed backtick fence. Keep the colon_fence extension available for compatibility.

### Digital-first reference organization

CalculusGuide is a digital reference companion, not a conventional textbook. Organize material for direct consultation using searchable headings, navigation, contextual explanations and cross-references. Do not add end-of-chapter reviews, summaries, glossaries or cumulative chapter exercise sets. Place worked examples and practice alongside the relevant instructional sections. Preserve the existing unnumbered Foundations reference and its practice material.
