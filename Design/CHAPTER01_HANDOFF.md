# Chapter 1 handoff — Limits and Continuity

Continue development of *A Physicist's Guide to Calculus* from the verified 0.1.00 full-source archive (or the author's latest matching repository). Extract the repository at its root. Read VERSION and the development documents in Design/ before editing. Foundations is complete and remains unnumbered; do not reopen it unless a specific defect requires correction. The Chapter 1 landing page exists. Chapter 2 stays unpublished.

## Next release: 0.1.01

Author 1.1 Introduction to Limits, using the approved seven-section roadmap in DEVELOPMENT_MAP.md and TABLE_OF_CONTENTS.md. Cover finite rates, approach from both directions, graphical and numerical interpretations, and one-sided limits. Include original examples and a separate practice admonition with a narrated, independently expandable solution for each problem. Use physics examples (such as average velocity) as mathematical motivation without replacing the conventional calculus treatment.

Refine the section-level textbook crosswalk from the supplied editions; use OpenStax for scope and checks, and Larson and Schaum's for organization and problem-solving style. Write original prose, figures and exercises. Keep educational outcomes and development language out of the public book. Use original JS or optional Manim/curated videos where helpful, not PhET.

Only add authored pages to the public TOC. Keep the traditional reference-first design and native numbering. Apply DESIGN_PRINCIPLES.md, STYLE_GUIDE.md, SECTION_TEMPLATE.md, PHYSICS_DEPENDENCIES.md and RELEASE_PROTOCOL.md. Preserve the upstream stylesheet and reader-facing README. Use one changed-files ZIP per minor release; full-source ZIPs only at milestones. Update CHANGELOG and verification honestly. Evaluate whether the current task requires an agentic handoff; ask the author before any handoff if needed. Do not deploy unless directed.

After the seven sections, produce chapter review and cumulative practice, audit mathematics, render and test the chapter, tidy the repository, and prepare the 0.2.00 milestone only when Chapter 1 is complete.

## Instant-first subrelease workflow

Default to Instant for this project. Divide each public release into approximately four or more focused internal subreleases, with a final verification and packaging pass. Internal identifiers (for example 0.1.01.01) do not change VERSION. Preserve and verify the working tree between passes. Ask the author for explicit permission before initiating any agentic handoff; describe the blocker and feasible alternatives first.
