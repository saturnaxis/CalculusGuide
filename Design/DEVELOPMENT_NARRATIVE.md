# Development narrative

The development narrative is a cumulative account of **chapter milestones**. It records what was built, why, key editorial choices, mathematics/physics connections, media, checks and remaining issues. Minor implementation details go in CHANGELOG.md. Add a new dated entry at each X.Y.00 milestone after completing the preceding chapter (Preamble = 0); never overwrite the historical decision record. The automation extracts the matching milestone entry for the GitHub release notes.

## 0.0.01 — Foundation (2026-12-18)

The project begins as a reference rather than a course activity sequence. Its contents will follow conventional calculus organization, with later nominally advanced topics previewed where they are needed for physics. The local calculus course calendars and the four physics course mappings are maintained separately from the student-facing book.

The initial repository adopts the classic Jupyter Book stack and the actual PHYS 2425 CSS, with separate extensions for calculus definitions, theorems, examples, formulas, exercises, and interactives. An original prototype derivative section demonstrates mathematical exposition, worked problems, practice and solutions, a JS secant illustration, and a curated 3Blue1Brown video. A starter Manim scene provides the authoring pattern but is not a rendered or approved video.

The title, chapter numbering, provisional icon, repository name and chapter development order are initial choices subject to author review. No chapter is yet complete. The next effort establishes the foundations in Chapter 1 and expands the derivative material, alongside high-priority physics bridge topics.

Milestone release numbering is X.Y.ZZ: a completed chapter advances Y and resets ZZ to 00; minor updates increment ZZ. The initial version 0.0.01 is not a milestone. The formal release narrative template appears in RELEASE_PROTOCOL.md.

**Current convention (adopted 0.0.03):** The historical 0.0.01 entry above retains the original proposal. Y now denotes the chapter under development; 0.1.00 certifies completed unnumbered Preamble and begins Chapter 1, 0.2.00 certifies completed Chapter 1 and begins Chapter 2. Future milestones use the transition format in RELEASE_PROTOCOL.md. No milestone narrative entry is added for 0.0.03.

## 0.1.00 — Preamble: Mathematical Foundations complete → Chapter 1: Limits and Continuity

Completed chapter: 0
Entering chapter: 1
Date: 2026-12-19

### Summary

The Preamble is now a complete, unnumbered Mathematical Foundations reference. Its eighteen topic pages provide precalculus review and mathematical tools that physics students may need before they appear in their concurrently scheduled calculus courses. The first numbered chapter, Limits and Continuity, begins with a concise conceptual introduction and a finite-interval average-velocity model. This milestone accepts the Preamble; it does not claim that Chapter 1's instructional sections are complete.

### Development decisions

The reference-first approach follows conventional calculus organization while preserving the guide's original explanations and physics connections. The Preamble remains unnumbered to let Jupyter Book assign Chapter 1 and subsequent chapter numbers automatically. Key identities are grouped into readable grids with native subsection navigation, not repeated formula indices. Analytical inverse tangent is written as inverse tangent with explicit quadrant and axis cases; computational angle functions remain in code. The PHYS 2425 visual language is retained, including blue and gold contrast, optional interactive examples, and independently expandable narrated solutions. Minor releases now use changed-files archives alone; milestones supply both flat source and changed-files archives.

### Worked problems and media

The Preamble contains 202 practice problems with individual narrated solutions, 32 original diagrams and six original embedded JavaScript demonstrations (function transformations, unit circle, sinusoidal motion, beats, vector addition, complex multiplication). The figures' generation sources remain in the repository. These resources illustrate units, algebra, function behavior, oscillations, geometry, models, and approximations without making embedded media a prerequisite. The earlier secant/tangent and Manim prototype remain available as authoring source for later chapters, not as prematurely published derivative material.

### Verification

The supplied 0.0.11 baseline and saved Chapter 1 introduction were recovered after environment transfer. The Preamble, original stylesheet, all original figures and interactives, and reader-facing README are byte-identical to that baseline. The integrated suite passed: 24 TOC pages, 19 Python tests, five Node test suites, strict Jupyter Book 1.0.4.post1 / Sphinx 7.4.7 build, 34 built HTML/interactive resource checks, and 198 in-article fragment links. Local Chromium 158 inspection covered all 24 public pages at five light-mode widths and at two dark-mode widths (168 page/view/theme combinations). Each viewport/theme pass confirmed 202 solution toggles, 32 loaded images and six working embedded interactives across the Foundations pages; representative screens, keyboard navigation, mode switching, drawer focus return and solution contrast were reviewed. The mathematical source and earlier solution audits were retained; this is not a new line-by-line formal proof of the entire Preamble. MathJax 3.2.2 was served locally for deterministic rendering; live CDN delivery, physical-device testing and GitHub-hosted deployment/release creation were not exercised. See VERIFICATION.md and RELEASE-0.1.00.md.

### Continuation

Use the seven-section Chapter 1 roadmap in DEVELOPMENT_MAP.md. Begin 0.1.01 with Introduction to Limits (finite rates, table/graph approach, one-sided limits). Add only authored pages to the numbered TOC; link back to appropriate Foundations reference material. Continue through the remaining six sections, review practice and integrated chapter audit before advancing to 0.2.00. CHAPTER01_HANDOFF.md provides the next-chat starting instructions.

## 0.2.00 — Chapter 1: Limits and Continuity complete → Chapter 2: Differentiation

Completed chapter: 1
Entering chapter: 2
Date: 2026-12-21

### Summary

Chapter 1 has seven completed instructional sections in source. This prepared transition introduces differentiation without publishing unfinished sections. Completion in this entry refers to source content; hosted acceptance remains pending.

### Development decisions

Digital-first reference organization supersedes chapter reviews. Backtick admonitions, contextual mathematical terminology and visualization-first layouts are retained.

### Worked problems and media

Section-level worked and independent practice, 19 Chapter 1 figures and ten Chapter 1 interactive frames remain intact. The derivative prototype and secant-tangent demonstration are retained for the next section.

### Verification

See RELEASE-0.2.00.md for actual source checks and remaining hosted acceptance requirements. No deployment or official release has been performed.

### Continuation

Begin 0.2.01 using CHAPTER02_HANDOFF.md and reconcile the proposed roadmap with the existing crosswalk.

**Acceptance update (2026-12-21):** Chapter 1 rendered acceptance confirmed by the author. Chapter 2 sequence approved in 0.2.01.01; see SECTION-2.1-PLAN.md.
