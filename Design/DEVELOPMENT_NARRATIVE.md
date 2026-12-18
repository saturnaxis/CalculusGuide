# Development narrative

The development narrative is a cumulative account of **chapter milestones**. It records what was built, why, key editorial choices, mathematics/physics connections, media, checks and remaining issues. Minor implementation details go in CHANGELOG.md. Add a new dated entry at each X.Y.00 milestone after completing the preceding chapter (Preamble = 0); never overwrite the historical decision record. The automation extracts the matching milestone entry for the GitHub release notes.

## 0.0.01 — Foundation (2026-12-18)

The project begins as a reference rather than a course activity sequence. Its contents will follow conventional calculus organization, with later nominally advanced topics previewed where they are needed for physics. The local calculus course calendars and the four physics course mappings are maintained separately from the student-facing book.

The initial repository adopts the classic Jupyter Book stack and the actual PHYS 2425 CSS, with separate extensions for calculus definitions, theorems, examples, formulas, exercises, and interactives. An original prototype derivative section demonstrates mathematical exposition, worked problems, practice and solutions, a JS secant illustration, and a curated 3Blue1Brown video. A starter Manim scene provides the authoring pattern but is not a rendered or approved video.

The title, chapter numbering, provisional icon, repository name and chapter development order are initial choices subject to author review. No chapter is yet complete. The next effort establishes the foundations in Chapter 1 and expands the derivative material, alongside high-priority physics bridge topics.

Milestone release numbering is X.Y.ZZ: a completed chapter advances Y and resets ZZ to 00; minor updates increment ZZ. The initial version 0.0.01 is not a milestone. The formal release narrative template appears in RELEASE_PROTOCOL.md.

**Current convention (adopted 0.0.03):** The historical 0.0.01 entry above retains the original proposal. Y now denotes the chapter under development; 0.1.00 certifies completed unnumbered Preamble and begins Chapter 1, 0.2.00 certifies completed Chapter 1 and begins Chapter 2. Future milestones use the transition format in RELEASE_PROTOCOL.md. No milestone narrative entry is added for 0.0.03.
