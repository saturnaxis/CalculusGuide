# 0.1.00 — Mathematical Foundations complete, Chapter 1 begins

Date: 2026-12-19. Baseline: the supplied CalculusGuide-main.zip, VERSION 0.0.11.

## Scope

- Accept the complete unnumbered Preamble; preserve all 18 topics, 202 narrated exercises, 32 original figure assets and six embedded local JS interactives.
- Introduce Chapter 1: Limits and Continuity with native numbering, home navigation, and prerequisites. Publish only the landing page; seven instructional sections follow in 0.1.01–0.1.07.
- Reconcile roadmap, source provenance, continuity, release protocol, verification, milestone narrative, and change log. Preserve the public README and style assets.
- Reinforce the source and built navigation regressions. Keep Chapter 2 draft unpublished and the existing GitHub workflow intact.

## Apply

For an existing **0.0.11** repository, extract the changed-files archive directly into the repository root, replacing matching paths. There are no deletions. Alternatively, extract the full source archive into a new checkout. Both archives use flat repository-relative paths (no enclosing project directory). Verify VERSION is 0.1.00. From the root, install the pinned dependencies and run the checks in .github/workflows/ci.yml.

## Acceptance

The strict Jupyter Book build and post-build resource checks passed; all 19 Python unit tests and five JavaScript suites passed. Local Chromium verified 168 page/view/theme combinations including every Foundations solution, figure, and embedded interactive. Native chapter number, canonical anchor, home link, navigation and keyboard drawer controls passed. See VERIFICATION.md for actual counts, methodology and limitations.

The milestone narrative provides the automatic GitHub release title and notes. No deployment, tag, or GitHub release was created here. GitHub Actions will create the release only after a successful build and deployment once the author chooses to push.

## Next

Start 0.1.01 with Introduction to Limits. See CHAPTER01_HANDOFF.md and DEVELOPMENT_MAP.md.
