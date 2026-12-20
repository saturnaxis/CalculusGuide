# Version and release protocol

Version format: **X.Y.ZZ**, stored as text in root VERSION. X is major edition (author decision), Y is the actual chapter currently under development (0 = unnumbered Preamble), ZZ is a two-digit minor counter. Initial 0.0.01.

- Minor update: increment ZZ. Foundations remains within 0.0.ZZ. Update CHANGELOG, current roadmap/continuity and verification as applicable.
- Transition: finish and audit Preamble or Chapter Y, then increment Y and reset ZZ to 00. Thus 0.1.00 certifies Foundations complete and enters Chapter 1; 0.2.00 certifies Chapter 1 complete and enters Chapter 2. Do not claim a newly entered chapter is already complete. The final-edition transition after Chapter 15 requires author decision.
- Major edition: increment X only by author decision. The automated release gate recognizes Y > 0 and ZZ = 00, not infrastructure work or minor releases.
- Do not reuse versions or let ZZ overflow 99 automatically.

## Before issuing a milestone

1. Verify every planned section of the **preceding** chapter/Preamble has authored and checked content, with correct navigation.
2. Verify definitions, conditions, derivations, practice answers, representative physical examples, links and provenance.
3. Check figures, videos and interactives: accurate values, edge cases, accessible controls, responsive sizing, captions, static equivalents, light/dark mode.
4. Tidy repository: remove obsolete/duplicate/temp files and unused dependencies, preserve original assets and intentional unpublished drafts, confirm root README is reader-facing, reconcile crosswalk, roadmap and documentation.
5. Run repo checker, Python and Node tests, strict Jupyter Book build, post-build link/asset checker and browser inspection. Record actual checks and limitations; do not claim a completed milestone when verification is blocked.
6. Update DEVELOPMENT_MAP, CONTINUITY, VERIFICATION, CHANGELOG and DEVELOPMENT_NARRATIVE, then VERSION. Prepare the next chapter's handoff prompt and verified source bundle.

### Required transition narrative format (illustrative, not an actual release)

```md
## 0.1.00 — Preamble: Mathematical Foundations complete → Chapter 1: Limits and Continuity

Completed chapter: 0
Entering chapter: 1
Date: YYYY-MM-DD

### Summary
What was completed.

### Development decisions
Why the mathematical sequencing and design were chosen.

### Worked problems and media
Original examples, reference material and relevant interactives.

### Verification
Actual checks, repository audit and limitations.

### Continuation
Next chapter work and dependencies.
```

For 0.2.00 use heading `Chapter 1: Limits and Continuity complete → Chapter 2: Differentiation`, Completed chapter: 1, Entering chapter: 2. The validator requires a unique matching heading, both markers, a valid ISO date, and unique nonempty narrative sections. The title identifies both completed and entering content. The initial historical 0.0.01 entry is exempt.

## Automated GitHub releases

On push to main or manual rerun, GitHub Actions validates and strictly builds the book. A successful Pages deployment then allows the milestone-release job to create the GitHub release and tag `vX.Y.00` only for a transition version. The matching narrative supplies release notes, using GITHUB_TOKEN scoped to contents writes. An existing release is not duplicated; a conflicting tag pointing at a different commit is rejected. Minor pushes deploy without a milestone release; pull requests validate only. Remote repository and Pages Actions settings must permit this workflow. A failed build or deployment creates no new milestone release.

Milestone notes and verification stay under Design/. Root README remains exclusively reader-facing.

## Source archive layout (all releases and handoffs)

Full-source ZIPs are issued only at chapter-transition milestones. Minor releases deliver changed-files ZIPs only; interim task passes do not issue new versions. A milestone also provides a changed-files ZIP against the immediately preceding release.

A source ZIP must contain repository-relative paths directly at the archive root: README.md, VERSION, LICENSE.md, requirements.txt, .gitignore, .github/, Design/, _config.yml, _toc.yml, home.md, Preamble/, _static/, _extras/, media/, and scripts/. Never wrap entries in CalculusGuide/ or any directory named after the checkout, version, or project. Include hidden workflow and ignore files, but exclude generated builds, caches, local environments, Git metadata, old archives and reference textbook PDFs. A changed-files ZIP follows the same root-relative layout (with a separate deletion manifest as needed). A handoff bundle may contain a prompt and the source ZIP; the inner source ZIP always follows this flat rule.

From the repository root run `python scripts/package_source.py --output ../CalculusGuide-X.Y.ZZ-source.zip` (substitute the actual VERSION; without --output the script derives its filename). The packager uses its own repository-relative location and validates root entries and ZIP integrity. Test by extracting into an arbitrarily named directory and running validation from that checkout; scripts must locate README.md, VERSION, Design/, _config.yml, _toc.yml and other repository files relative to the actual repository root, not a hard-coded CalculusGuide/ subfolder. Preserve the relative paths used inside the built Jupyter Book. GitHub milestone releases attach this custom source ZIP; GitHub's own automatic source-code archives are service-generated and may have a wrapper directory, so use the custom asset for root-level extraction.

As of 0.0.05 use `jupyter-book build . --all -W --keep-going` from repository root. Pages uploads `_build/html`. Exclude the retired book/ directory and non-public administrative/authoring material from the site. See MIGRATION-0.0.05.md for updating older checkouts.

## Analytical notation and implementation workflow

Evaluate each requested pass for suitability for Instant. Proceed without additional permission when reliable; stop and request permission before any agentic handoff. Group related changes, verify persistence against the baseline and completed passes, and record blockers. Full builds and release packaging belong to the final pass.

## Instant-first subrelease workflow

Default to Instant for this project. Divide each public release into approximately four or more focused internal subreleases, with a final verification and packaging pass. Internal identifiers (for example 0.1.01.01) do not change VERSION. Preserve and verify the working tree between passes. Ask the author for explicit permission before initiating any agentic handoff; describe the blocker and feasible alternatives first.

Final minor patches must be tested by applying the archive to a clean preceding final release, without separately distributed intermediate patches. Include any outstanding corrective files.
