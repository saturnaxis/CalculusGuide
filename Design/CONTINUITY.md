# Continuity / handoff

Start each work cycle by reading VERSION, Design/CHANGELOG.md, DEVELOPMENT_MAP.md, DEVELOPMENT_NARRATIVE.md, DESIGN_PRINCIPLES.md, STYLE_GUIDE.md, and the portions of the crosswalk/dependency map related to the next task. Use the most recent source from GitHub or the user's supplied archive, not a stale local copy. Do not edit upstream PHYS 2425 files or the existing Modern Physics book.

As of 0.0.05 the repository root is also the Jupyter Book root, containing VERSION, _config.yml, _toc.yml, home.md and public content folders. The old book/ wrapper is retired; see MIGRATION-0.0.05.md. All development documents live in Design/ and must not be in public navigation. Original upstream CSS stays separate. Reuse shared assets rather than copy/existing chapter repetition. Do not package source textbook PDFs.

Current release: 0.1.10 (source packaged), with corrective patches through 0.1.10.08. Sections 1.1–1.7 complete in source; chapter review removed under the digital-first reference principle. Next: verify hosted build and rendered acceptance against CHAPTER01-ACCEPTANCE-AUDIT.md; correct any findings in a further minor release before author-approved 0.2.00. No deployment performed.

All source ZIPs and changed-files ZIPs extract directly into the repository root (no CalculusGuide/ wrapper); see RELEASE_PROTOCOL.md and scripts/package_source.py. Resolve repository paths relative to the checkout root regardless of its directory name.

The roadmap is advisory; record any author decisions that change it. The user prefers traditional reference material and optional media, not course administration language. The currently supplied textbook references and syllabi are in the project Library; use actual editions rather than substituting silently.

## Instant-first subrelease workflow

Default to Instant for this project. Divide each public release into approximately four or more focused internal subreleases, with a final verification and packaging pass. Internal identifiers (for example 0.1.01.01) do not change VERSION. Preserve and verify the working tree between passes. Ask the author for explicit permission before initiating any agentic handoff; describe the blocker and feasible alternatives first.

- 0.1.10.06: Standardized instructional admonitions and associated nested directives on backtick fences; removed redundant Tip prefixes. Rendered acceptance pending; public VERSION unchanged.
