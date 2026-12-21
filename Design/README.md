# Design directory

This directory is the internal editorial and development reference for the Calculus Guide. It is not part of the published book.

| Document | Purpose |
|---|---|
| [DESIGN_PRINCIPLES.md](DESIGN_PRINCIPLES.md) | Standing editorial decisions |
| [STYLE_GUIDE.md](STYLE_GUIDE.md) | Typography, math, layout, PHYS 2425 reuse |
| [TABLE_OF_CONTENTS.md](TABLE_OF_CONTENTS.md) | Proposed full chapter and section organization |
| [TEXTBOOK_CROSSWALK.md](TEXTBOOK_CROSSWALK.md) | Source alignment by chapter and topic |
| [CURRICULUM_MAP.md](CURRICULUM_MAP.md) | Local calculus calendar and course-boundary context |
| [PHYSICS_DEPENDENCIES.md](PHYSICS_DEPENDENCIES.md) | Physics-topic-to-math map |
| [MULTIMEDIA_GUIDE.md](MULTIMEDIA_GUIDE.md) | JS, animations, video, and assets |
| [SECTION_TEMPLATE.md](SECTION_TEMPLATE.md) | Copyable authoring pattern |
| [REFERENCES.md](REFERENCES.md) | Reference sources, licensing, provenance |
| [DEVELOPMENT_MAP.md](DEVELOPMENT_MAP.md) | Build order, minor-release backlog, chapter milestones |
| [DEVELOPMENT_NARRATIVE.md](DEVELOPMENT_NARRATIVE.md) | Durable history of milestone decisions and results |
| [CHANGELOG.md](CHANGELOG.md) | Version-specific changes; newest first |
| [RELEASE_PROTOCOL.md](RELEASE_PROTOCOL.md) | Version rules, chapter acceptance, automatic releases |
| [CONTINUITY.md](CONTINUITY.md) | Handoff instructions and current state |
| [CHAPTER01_HANDOFF.md](CHAPTER01_HANDOFF.md) | Chapter 1 continuation from the 0.1.00 milestone |
| [CHAPTER02_HANDOFF.md](CHAPTER02_HANDOFF.md) | Chapter 2 continuation |
| [RELEASE-0.2.00.md](RELEASE-0.2.00.md) | Prepared milestone verification and acceptance gate |
| [VERIFICATION.md](VERIFICATION.md) | Historical technical checks and limitations |
| [ACTIVE_RELEASE.md](ACTIVE_RELEASE.md) | Current subrelease status |
| [CHAPTER01-ACCEPTANCE-AUDIT.md](CHAPTER01-ACCEPTANCE-AUDIT.md) | Chapter 1 acceptance findings |
| [REPOSITORY-AUDIT-0.1.10.md](REPOSITORY-AUDIT-0.1.10.md) | Repository inventory, preservation and cleanup decisions |

Update the specific source-of-truth document when a decision changes. Never silently reinterpret syllabus dates or claim partial work as a completed chapter.

## Repository publication

Publish the CalculusGuide folder to saturnaxis/CalculusGuide on main; enable Settings → Pages → GitHub Actions. Run scripts/check_repo.py, unit tests and strict Jupyter Book build before pushing. Root README remains reader-facing.

Current Section 2.1 implementation plan: [SECTION-2.1-PLAN.md](SECTION-2.1-PLAN.md).
