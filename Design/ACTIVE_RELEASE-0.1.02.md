# Active release — 0.1.02

Baseline: 0.1.01 source release. VERSION is 0.1.02 in the cumulative source update. Instant only unless the author explicitly approves a handoff.

| Pass | Scope | Status |
|---|---|---|
| 0.1.02.01 | Navigation source audit and refinement plan | Source audit complete; external comparison pending |
| 0.1.02.02 | Search and heading navigation corrections | Source present; rendered verification pending |
| 0.1.02.03 | Related figure/interactive tab-sets | Source implementation complete; rendered verification pending |
| 0.1.02.04 | Expand conceptual explanations; display-style limit notation | Source complete; rendered verification pending |
| 0.1.02.05 | Group worked problems and independent exercises | Reconstructed in 0.1.02.06 |
| 0.1.02.06 | Foundations consistency audit | Inventory and template complete; qualitative migration backlog |
| 0.1.02.07 | Integrated verification, documentation and changed-files packaging | Source checks passed; candidate only |

## Navigation audit

All 31 entries in the accepted 0.1.01 patch match the working tree byte-for-byte. The supplied desktop screenshot shows two search fields, including a full-width upper strip. `_config.yml` uses Sphinx Book Theme without explicit search placement overrides. `_static/figures.css` styles the primary-sidebar search field. `_static/sidebar-controls.js` forwards duplicate theme drawer triggers and dismisses the secondary drawer on fragment navigation; retain these accessibility behaviors. No custom heading selector was found in the local CSS/JS. The right-hand dropdown's exact rendered DOM must be identified before removal. The source uses native H2 subsection headings and numbered chapter TOC; preserve these and natural H3 flow. Compare the rendered IntroPhysics reference at https://saturnaxis.github.io/IntroPhysics/Chapter01/units-and-measurement.html before choosing selectors. Do not hide the search dialog or remove mobile search access. Prefer theme configuration where supported, otherwise narrowly scoped CSS. Verify keyboard search, sidebar collapse, fragment links, mobile navigation, both themes and absence of redundant desktop header space.

## Content acceptance

Combine the removable-discontinuity figure and its interactive in a two-tab set; static figure default, preserve figure numbering and iframe resizing on tab activation. Expand each subsection's conceptual explanation modestly (approximately 15–25% where useful), covering motivation, meaning, conditions, limitations and physical connections without repetitive headings. Use `\displaystyle\lim` for inline limits, including exercises and answers. Group worked problems in one admonition with independent solution dropdowns; group independent exercises in another with compact final answers only. Target 5 embedded examples, 4 worked problems and 10 independent exercises for Section 1.1, retaining breadth. Audit Foundations for consistent presentation without silently deleting mathematical content. Keep README reader-facing.

## Verification limitations

Jupyter Book is not installed locally; rendered DOM and IntroPhysics configuration have not been independently inspected in this pass. No public source or styling changes yet. No deployment or handoff.

## 0.1.02.03

Grouped the existing removable-discontinuity figure and limit interactive in a native Sphinx Design tab-set. Preserved the figure directive, caption, order and standalone link. Added a same-origin measurement request on frame visibility/resize and documented selective tab usage. Rendered numbering and tab activation remain final-pass checks.

## 0.1.02.04

Expanded all six conceptual subsections while preserving examples, figures, tab-set and exercises. Applied display style to the inline limit expression in Section 1.1. Documented exposition and typesetting standards in DESIGN_PRINCIPLES.md and STYLE_GUIDE.md. Book-wide notation audit remains in 0.1.02.06; rendered spacing remains pending.

## 0.1.02.06

See FOUNDATIONS_AUDIT-0.1.02.md. Reconstructed Section 1.1 grouping (5 examples, 4 worked, 10 independent); retained Foundations solutions. Navigation and expanded prose are present. Rendered verification remains pending.

### 0.1.02.06a

Migrated all 18 Foundations exercise pages to grouped worked and independent practice admonitions (167 worked, 35 independent; 202 questions retained). Updated source and synthetic rendered regression checks and documented retroactive design consistency. All 19 Python tests and six JavaScript suites passed; repository check passed (25 pages). Qualitative exposition review, exercise balance refinement and actual rendered checks remain open. VERSION unchanged.

## 0.1.02.07

Verified all 23 entries of the 06a patch byte-for-byte, 19 Python tests, six Node suites, 25 TOC pages, 167 worked and 35 independent Foundations exercises, and five embedded examples and four worked problems in Section 1.1. No missing displaystyle found in inline limits in Section 1.1. Strict build unavailable (Jupyter Book not installed). Exercise balance, qualitative exposition and rendered acceptance remain open. VERSION stays 0.1.01. Candidate patch uses the available 0.0.11 archive overlaid with the 0.1.01 patch as comparison; may include already-applied milestone files. No deployment.


## 0.1.02.08 — Pedagogical polish

62 worked and 140 independent problems across 18 pages; all 202 question titles retained. Original converted solutions archived in Design/FOUNDATIONS_RETAINED_SOLUTIONS.md. Added conceptual framing to each exercise page and paired unit projections with unit-circle interactive in a static-first tab-set. Other media remain separate because they address distinct operations or concepts. Final answers manually condensed from existing solutions; no exhaustive independent mathematical proof or rendered build performed. Python 19 tests and six JavaScript suites passed; repository check passed. Full subsection-level exposition review and actual rendered verification remain pending.

## Cumulative 0.1.02 CI correction

Moved inserted prose before the reciprocal identities and components heading labels. Retained rendered TOC assertions and added source adjacency validation. Strict build and rendered acceptance pending CI.

## Sidebar organization correction

Sidebar correction to v0.1.02: flatten the Preamble TOC, publish Chapter 1 as a single document with its section included, preserve labels and content, and add source/rendered navigation checks. Version remains 0.1.02; strict rendered build pending.
