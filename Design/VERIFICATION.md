# Verification — 0.0.01

Date: 2026-12-18.

| Check | Result |
|---|---|
| Original CSS provenance | Retrieved directly from PHYS 2425 source commit 30fb18b3bbdafc4510046008706cc67171fefcd4; byte-for-byte copy. SHA-256 d383cb3b0a91633167d6c3c01d9fcf55fc018d491543092b335d485cd9a2f98e. |
| Jupyter Book | Installed 1.0.4.post1, built all five public content pages under Sphinx 7.4.7 with warnings as errors; successful. |
| Repository | VERSION, latest changelog entry, TOC and asset existence validated. |
| Milestone metadata | Python unit tests for milestone/minor classification, malformed versions, extraction of correct narrative, and mismatch rejection pass. |
| HTML resources | Post-build checker validates relative links/files on nine HTML pages including the standalone interactive. Design is not in site output. |
| JS interactive | Node syntax check and dependency-free DOM smoke test for positive/negative increments, h=0, finite plot coordinates, and reset passed. |
| Manim | Python compilation passed; optional animation is not rendered or embedded. |
| Workflow | YAML parses; release logic reviewed. Actual GitHub-hosted CI, Pages deployment and authenticated release creation require repository setup. |
| Media | Official 3Blue1Brown video title and link confirmed; actual embedded playback not exercised here. |
| Visual inspection | Browser runtime in this execution environment lacked a working local Chromium executable; headless browser download failed. Full responsive and dark/light visual inspection remains for the next update or local browser. |

Mathematical checks: for f(x)=x² at x=1, secant slope = 2+h (h ≠ 0) and tangent slope = 2; at h=0 the quotient is reported undefined rather than silently replaced. The constant-acceleration example gives 1 m/s velocity at 2 s; practice answers were independently checked algebraically.

Proposed repository name, version and icon are initial author-review choices. This starter represents partial Chapter 2 plus preamble/reference pages, not any completed chapter. No remote publication was performed. The syllabus/source map is a planning reference that should be refined at section granularity during chapter production.

# Verification — 0.0.02

Repository metadata, Python release tests, existing Node interactive tests, new frame-message tests and JavaScript syntax checks passed. Original CSS unchanged. Full Jupyter Book build could not be rerun: the pinned package is absent and package installation failed due to network/DNS access. Browser visual checks, actual media playback, offline MathJax, reusable media directives and remote deployment remain pending. Style changes are independent implementations based on the previously reviewed conventions, not byte-for-byte imports from ModernPhysics or SPOCK. No milestone claimed.

# Verification — 0.0.03

Date: 2026-12-18.

| Check | Result |
|---|---|
| Source and version | Authoritative 0.0.02 source extracted and compared to the handoff copy; repository file contents matched. VERSION and changelog are 0.0.03. |
| Content | Five substantive Foundations sections plus landing page; 47 exercises with answers, checked manually and with independent symbolic/numerical checks where applicable. Original polynomial/rational-function figure generated and visually inspected. |
| Build | Clean Jupyter Book 1.0.4.post1 / Sphinx 7.4.7 build with warnings treated as errors passed. HTML resource checker passed on 15 pages. Ten public content pages; derivative prototype excluded from public navigation. |
| Numbering | A temporary three-part test book verified automatic sequential chapter and subsection numbering across calculus parts, with Preamble and Reference unnumbered. No placeholder numbered chapters published in 0.0.03. |
| CSS and isolation | Inherited PHYS 2425 custom.css unchanged (SHA-256 as recorded above). Isolated iframe assets via html_extra_path preserve deployed URL paths without injecting child scripts or styles into book pages. Unused Thebe removed from enabled extensions to prevent duplicate script declarations. |
| Interactive | New function transformation tests cover 972 combinations of family, scale and shift, plus invalid parameter rejection; prior secant and frame-sizing tests pass. JS syntax checks pass. |
| Browser | Headless Chromium at 1440×900, 820×1180, and 390×844: functions and algebra pages checked; transformations, keyboard controls, reset, frame fitting, dark mode, answer toggles, and layout tested. No page horizontal overflow or uncaught page errors in these checks. Screenshots visually inspected at representative sizes. All 91 math nodes on the algebra page typeset at each viewport. |
| MathJax limitation | Browser test served the same MathJax 3.2.2 package locally in place of its CDN URL because external CDN access is restricted in this environment. Production CDN delivery and offline MathJax packaging still need verification; no local MathJax distribution was added to the repository. |
| Release automation | Release metadata tests cover chapter transition markers, version/header mismatches, duplicate entries and missing/invalid narrative fields. Workflows parse; actual authenticated GitHub deployment and release creation not exercised. |
| Multimedia | New figure and interactive verified; prior optional Manim and video prototype playback not exercised, and prototype is not published. |

Remaining Foundations sections are scheduled for 0.0.04–0.0.06, followed by a comprehensive audit. This is a minor release, not a completed Preamble or chapter transition. No milestone narrative entry, tag, remote push, or GitHub release created.

# Verification — 0.0.04

Date: 2026-12-18.

| Check | Result |
|---|---|
| Baseline | Every file of the authoritative 0.0.03 source archive matched the starting worktree; SHA-256 of that archive was 48c062462ecb25d3af495483c66da0d00182cc81c1ee81a8fbe9bc06c883503c. |
| Version and continuity | VERSION and newest changelog entry are 0.0.04. Ten authored Foundations reference sections plus the landing page are included in the unnumbered Preamble; 15 total public content pages. The derivative prototype is still excluded. Root README, original PHYS 2425 custom.css, milestone narrative, and global book configuration are unchanged. |
| Mathematics and exercises | Five new sections with 75 individually numbered exercises and corresponding answers (122 cumulatively). Manual review checked definitions, exact values, domains, sign choices, units, examples and answers. Independent standard-library numerical tests cover angle sums/differences, product/sum identities, powers, half-angle formulas, exponential equations, RMS calculations, rotations, conic focal properties and representative examples. Six Python unittest methods passed (including release metadata tests). |
| Formula navigation | Twelve stable identity-family anchors plus derivation and practice anchors verified in built HTML; links from home and the Foundations index lead to the canonical reference. Grouped aligned displays improve narrow-screen lookup. |
| Original media | Four independently generated, visually inspected Matplotlib illustrations (exponential/logarithm, six trig functions, rotations, conics) with reproducible authoring source. Three new local JS interactives share isolated CSS/JS. No PhET, external simulation dependency, or new third-party media. |
| Interactive models | Node tests passed on 145 angle settings, 19,800 sinusoid parameter combinations, and 17,069 beat samples, including quadrantal tangent poles, equal frequencies, periodicity, envelope bounds, range/phase checks, and invalid parameters. Prior secant, iframe resize, and transformation tests passed. |
| Build | Clean Jupyter Book 1.0.4.post1 / Sphinx 7.4.7 build with warnings treated as errors passed. Repository metadata and HTML checker passed on 23 built pages/standalone interactive HTML files. Required anchors/assets exist; no premature Chapter 2, leaked Design docs, or globally injected iframe scripts. CI workflow YAML parsed with new Node regression test. |
| Rendered browser | Headless Chromium 158 at 1440×900, 820×1180, and 390×844. All five new book pages loaded; all 961 math nodes per viewport typeset (149 exponential, 222 trig functions, 150 identities, 229 applications, 211 geometry), no MathJax error nodes or uncaught page errors. No page-level or child horizontal overflow in tested layouts. All three new interactive frames auto-fit; keyboard changes, reset, tangent at 90 degrees, equal-frequency and quarter-hertz beat cases, phase/range values, solution dropdowns, direct anchor navigation, and the host theme synchronization on the sinusoid frame were tested. Representative screenshots inspected; compact formula grouping and larger mobile graph labels were applied, then clean build and browser checks rerun. |
| MathJax limitation | Browser tests routed the production MathJax CDN URL to the locally installed MathJax 3.2.2 package; the book's production CDN delivery and offline packaging were not tested. Browser test dependencies and screenshots are not bundled. |
| Release and multimedia | GitHub Actions/Pages deployment and remote release creation were not executed; this is a local minor source release. No new Manim scene or video embed was required for these reference sections; the earlier unpublished prototype still awaits its chapter. |

Next: 0.0.05 (coordinates and vector algebra, complex numbers and Euler form connected to trigonometric identities and phase, finite sums and products). Foundations remains in 0.0.ZZ. The complete-Preamble audit and milestone narrative are reserved for the verified transition to 0.1.00.

## 0.0.04 archive layout correction (2026-12-18)

User-requested packaging correction only; VERSION remains 0.0.04. The custom packager places repository files directly at the ZIP root, including hidden .github/ workflows and .gitignore, excluding generated products and prior archives. Python packager regression test passed (seven total unittest methods); all prior Node tests passed. Extracted a source ZIP into an arbitrarily named checkout, verified repository metadata and version from its parent directory, ran all Python tests there, performed a strict clean Jupyter Book build, and verified all 23 HTML pages/interactive resources using the root-anchored build checker from outside the checkout. Workflow YAML parses. Future milestone release jobs attach a custom flat source ZIP; actual remote GitHub deployment/release was not executed. Book content, style and original media are unchanged.

# Verification — 0.0.05

Date: 2026-12-18.

| Check | Result |
|---|---|
| Repository and archive layout | Migrated all book content to the repo root. Candidate archive extracted into an arbitrarily named temporary checkout; ran repository checker and tests from outside that directory, then performed a clean root-level strict build. Required files, hidden CI files and all assets are present without a parent wrapper; stale book/, build products, cache files, PDFs and archives excluded. See MIGRATION-0.0.05.md for existing checkouts. |
| Version and content | VERSION and newest changelog match 0.0.05. Four new Foundations sections, 54 new practice problems and corresponding answers (176 cumulative; 14 authored sections plus landing page). Nineteen public TOC pages; Preamble and Reference remain unnumbered; prototype remains unpublished. |
| Mathematics | Manual review and independent Python numerical checks of coordinate transformations and conventions, vectors, complex numbers, Euler form, geometric sums and binomial expansion. Eleven Python unittest methods pass, including release and packager checks. |
| Interactive tests | Original vector addition and complex multiplication models pass 83,521 vector combinations and 50,625 complex products, plus zero and invalid input checks. All previous Node regression tests pass; new JS syntax checks pass. |
| Build | Jupyter Book 1.0.4.post1 / Sphinx 7.4.7 strict clean build from repository root passed, including from the extracted candidate archive. Post-build checker confirmed relative resources on 29 built HTML pages/standalone interactive files. Workflow and book YAML parse. Original PHYS 2425 custom.css remains byte-identical. |
| Browser | Headless Chromium at 1440×900, 820×1180, 390×844: all four new sections loaded, 438 math nodes per viewport typeset, no uncaught page errors or horizontal overflow in tested layouts; vector and complex control changes, reset, zero cases, auto-fit and theme checks passed. Representative screenshots reviewed. |
| Limitations | MathJax was served locally at the same version (3.2.2) in place of the production CDN URL; production CDN delivery and offline packaging not verified. GitHub-hosted workflow, Pages deployment, and release creation not executed. No new video or Manim scene added in this reference-content release. |

Next: 0.0.06 modeling, approximation, and remaining reference material; comprehensive Foundations audit before advancing to 0.1.00. No milestone narrative entry or GitHub release created.

# Verification — 0.0.06

2026-12-18. Minor editorial release based on the flat 0.0.05 source. All 57 original prompts were matched against the baseline across Functions (10), Trigonometric functions (13), Identities (18) and Applications (16). Solutions were reviewed for the mathematical method and result. Other Foundations problem sets await the next two revisions.

- Strict root build and HTML checks passed for 19 TOC entries and 29 built HTML files, including standalone interactives. Canonical labels and the corresponding native Contents links are checked for all twelve identity families, derivations and practice. All eleven Python tests and five Node test scripts passed.
- Eight Matplotlib illustrations generated and reviewed. Four AMS align grids in Trigonometric functions. Inherited custom.css and the student README are unchanged.
- Headless Chromium using locally served build resources at 390×844, 820×1180 and 1440×900 in light and dark themes. Tested independent opening and closing of every new solution, checked for MathJax errors and page overflow, inspected representative phone views and checked the computed colors of the title bell glyphs. The browser test substituted local MathJax 3.2.2 for its CDN URL.
- No live CDN, GitHub deployment or milestone release was exercised. No new external media.

# Verification — 0.0.07

Python unittest discovery: 11 tests passed. All five Node test scripts passed. Baseline headings and unchanged practice sections compared directly; 37 converted prompts checked against baseline. All 94 solution dropdowns counted. Math delimiters and environments balanced; figure paths and all 21 PNG files checked; imported CSS byte-identical. These checks do not certify every mathematical expression or rendered layout. Strict Jupyter Book build failed to start (executable missing); pip could not obtain pinned version. Post-build link check and desktop/tablet/mobile light/dark inspection remain pending. No remote deployment or milestone claimed.

### 0.0.07 corrective patch

GitHub Actions passed the strict book build but failed the obsolete two-amsmath-block assertion. The corrected validator checks all six definitions in one math grid, 94 practice boxes and their collapsed solutions, and eight new figures. Five synthetic HTML regression tests passed locally; actual built HTML and deployment remain unverified until CI reruns. VERSION is unchanged.

# Verification — 0.0.08

- Final source audit: 176 individual practice problems, fourteen prose additions across seven pages, 21 expected figures, both 540px widths and responsive CSS retained.
- All 19 Python tests and five Node suites passed; repository metadata and 19 TOC pages validated.
- Task 08.17 reviewed practice solutions and clarified four items; this was not a formal proof of every explanatory equation.
- Strict build attempted in 08.18; Jupyter Book executable unavailable. Rendered HTML, browser accessibility and responsive/dark-mode checks remain pending. No remote deployment performed.
- Full source and changed-files archives use repository-root paths; changed files compared against v0.0.07 plus corrective patch.

# Verification — 0.0.09

Local checks: 19 Python tests, five JavaScript suites, repository metadata and 23 TOC pages passed before packaging. Source inventory: 202 individual practice problems and solution dropdowns, 28 figure assets verified; seven new figures visually inspected in a contact sheet. Three uploaded 09.02 pages match byte-for-byte. Reader-facing README and imported CSS unchanged. Cumulative solutions reviewed for arithmetic, units and quadrant conventions. Strict Jupyter Book build attempted but executable absent; rendered HTML, responsive browser layout and remote deployment not verified. No chapter milestone declared.

# Verification — 0.0.10 and 0.0.11 (historical records)

See RELEASE-0.0.10.md and RELEASE-0.0.11.md for the original release-specific records. The latter reports a strict build, 19 Python tests, five Node suites, and Chromium checks covering all Foundations topics, exercises, diagrams and phone/tablet navigation. These historical records are preserved; the 0.1.00 results below are fresh checks against the recovered baseline.

# Verification — 0.1.00

Date: 2026-12-19. Supplied baseline: CalculusGuide-main.zip, VERSION 0.0.11; SHA-256 4e6d7f6bdbaff72106eb5dc5e9011266a849d0fffb7961b4a86881212137ad84. The previous scratch tree was not available after transition; the saved Chapter 1 index was recovered byte-for-byte and the prior task changes reconstructed from the accepted plan. No new Foundations edits were needed.

| Check | Result |
|---|---|
| Scope and source preservation | 18 topic pages, 202 individual practice boxes and 202 solution dropdowns, 32 PNG figures and six embedded local JS interactives. All Preamble content, reader-facing README, inherited CSS, original assets, exercises and Chapter 2 draft unchanged from baseline. Original figure authoring sources and hidden CI files retained. No reference PDFs, temporary files or build outputs included. |
| Mathematical and editorial review | Earlier independently checked calculations and narrated solutions preserved. Source inventory and canonical inverse-tangent quadrant/axis guidance checked. New introduction distinguishes nonzero finite difference quotient from its limiting value, and links to four relevant Foundations pages. No unsupported claim of an additional exhaustive proof review. |
| Native numbering/navigation | 24 public TOC entries. Build checker confirms Preamble and References unnumbered; chapter article heading and sidebar show 1. Limits and Continuity; canonical chapter-limits anchor and rendered home link present. Cumulative practice → Chapter 1 → References previous/next navigation verified. Chapter 2 remains unpublished. |
| Automated tests | 19 Python unit tests and five Node suites passed (algebra planes, frame sizing, function transformations, secant, trigonometry). Repository metadata and milestone narrative validator passed. |
| Strict build and local resources | Jupyter Book 1.0.4.post1 / Sphinx 7.4.7, Python 3.12; `jupyter-book build . --all -W --keep-going` succeeded without warnings. `scripts/check_build.py` verified 34 built HTML/interactive files. An additional article-link inspection resolved all 198 local HTML fragment links. |
| Rendered check | Local Chromium 158.0.8127.0 with MathJax 3.2.2 substituted locally for the CDN. All 24 TOC pages at 360, 390, 768, 1024 and 1440 CSS px in light mode, plus 390 and 1440 in dark mode: 168 combinations passed. Each viewport/theme pass checked all 202 independent solution toggles, 32 loaded figure images, six iframe keyboard changes/reset and auto-fit/theme synchronization. 18,018 rendered math containers across the runs; no observed page-wide horizontal overflow, overflowing inline math outside designated scroll areas, MathJax error nodes or uncaught page errors. Representative screenshots reviewed. |
| Navigation and contrast | Phone/tablet primary and secondary drawers opened by click and keyboard; Escape dismissal, focus return, and section-link dismissal verified at 390 and 768 px; desktop primary sidebar collapse/restore at 1440 px. Mode switch and solution keyboard open/close verified at the three widths. Gold bell on blue/teal, blue bell on gold; expanded dark solution text measured RGB(206,214,221) over RGB(41,49,61) after animation. Six-function align grid visually inspected. |
| Acceptance and limitations | Preamble accepted, Chapter 1 begins. Local rendered checks do not certify physical devices, every mathematical statement by formal proof, or production CDN access. No YouTube/Manim playback tested (no new published video here). No remote push, Pages deployment, tag, or authenticated GitHub release creation. |


# 0.1.01 — Introduction to Limits

Section 1.1 contains seven worked examples, twelve independent practice solutions, five original figures and one local limit demonstration. The six existing Foundations interactives were audited for compact layouts; transformations, unit circle, vectors and complex multiplication use side panels at wide frame widths. Sinusoid and beats retain full-width waveforms. Mobile controls have 44px minimum heights. The limit demonstration follows the parent theme when embedded same-origin.

Verification: repository checker (25 TOC pages), 19 Python tests, six Node suites, and 70 standalone Chromium checks (seven interactives, five widths, two system color modes) passed. Chromium checks loaded actual HTML with local styles and scripts inline; verified no horizontal overflow, mobile control heights, first slider keyboard adjustment and reset. Local URL navigation is blocked. The pinned Jupyter Book dependency is unavailable from the configured package source; strict book build, rendered numbering, book-theme integration, iframe sizing in the built book and rendered solution toggles remain unverified. This is a minor source release, not a milestone acceptance. No deployment performed. Next: 0.1.02, Limit Laws and Analytical Methods.

# Verification — 0.1.02.07 (candidate)

19 Python tests, six Node suites, repository metadata and 25 TOC pages passed. All 23 prior patch entries matched. Source counts: 202 Foundations exercises (167 worked, 35 independent). No strict build or integrated visual acceptance; qualitative review and balance remain open. No public version increment.

# Verification — 0.1.03

Layered archive reconciliation passed; 49 symbolic assertions for Section 1.2 passed, including directional limits and physical difference quotients. Inline limit notation audit passed for Preamble and Chapter01. Source navigation and exercise inventory verified. Strict Jupyter Book build and rendered desktop/mobile checks pending because the pinned package is absent. No deployment.

# Verification — 0.1.08.01 (internal language-policy pass)

Reconstructed 0.1.07 from the saved 0.1.00 milestone source and cumulative 0.1.01–0.1.07 archives, including the Foundations consolidation patch. All input ZIPs passed integrity checks; repository VERSION and six public TOC entries verified. Added the Mathematical Language and Context principle, internal terminology guide and authoring-template example; updated the active plan and corrected one stale description of Foundations navigation to match the existing consolidated TOC. Revised only the homepage and two Preamble reference pages; no Chapter 1 or Foundations instructional fragments, CSS, media, answers, TOC, VERSION or public README changed.

Repository metadata check, 19 Python unit tests and ten Node regression suites passed. Strict Jupyter Book 1.0.4.post1 build (warnings as errors) and built-resource validator passed; the rendered tip and its cross-reference to the formal definition were verified in HTML. No fresh browser visual/interaction audit or live deployment performed. The three designated phrase replacements in earlier instructional content remain queued for .04–.05. Package root-relative changed files only; no public release increment.

# Verification — 0.1.08.02 (internal Foundations language review)

Preserved the verified .01 working tree as the comparison baseline. Reviewed numbers, algebra, equations, functions, polynomials/rational functions, exponentials/logarithms and all three trigonometry topics. Added inline context for admissible values, interior/exterior, radicand, monic quadratic, extraneous roots, non-strict inequalities, root multiplicity, singularities, attenuation, multiplicative change, signed projections, principal angles, parity, integrands, sinusoids, dynamical models and quadrant determination. Added two selective native tip admonitions for codomain/range and monotonicity; consolidated redundant introductory prose in equations, exponential/logarithmic functions and identities. Existing proof/limit wording replacements remain queued for .04–.05.

Compared the nine topic sources with .01: existing inline and displayed mathematics identical in order (excluding new tip illustration), all practice sections byte-identical, all headings, canonical labels, figure/iframe directives, reference links and existing admonition directives preserved. All other public content, TOC, VERSION, README, CSS and multimedia byte-identical. Repository check (six public TOC pages), 19 Python tests, ten Node regression suites, strict local Jupyter Book build and built-resource checker passed. Both new tips verified in consolidated HTML. No fresh visual browser or deployment check performed. Root-relative .02 incremental changed-files patch tested over .01; final release remains 0.1.07 until integrated packaging.

# Verification — 0.1.08.03 (remaining Foundations language review)

Reconstructed 0.1.07 and applied .01 and .02 in order. Reviewed nine remaining topics; added one right-handed-coordinate tip and inline context for locus, implicit/parametric forms, normal direction, orthonormal basis, vector addition laws, argument/modulus, principal interval, reindexing, triangular index ranges, isotropy, irradiance, kinematic results, approximation regimes and axial/transverse directions. Existing residual and telescoping explanations retained. Compared all nine topic files: inline/display mathematics, practice sections, headings, labels and figure/iframe directives unchanged. All other files except the three development records unchanged. Repository check (six TOC pages), 19 Python tests and ten Node suites passed. Jupyter Book unavailable in this runtime; rendered and browser checks not performed. No deployment or handoff.

# Verification — 0.1.08.04

Compared against reconstructed .03 tree. Reviewed Sections 1.1–1.4, replaced five punctured-neighborhood phrases and one related domain phrase, added one hypotheses tip and targeted inline context. Existing math expressions, headings, labels, reference targets, figure and iframe directives preserved. Repository checker (six TOC pages), 19 Python tests and ten Node suites passed. Jupyter Book unavailable; rendered and browser checks outstanding. No handoff or deployment.

# Verification — 0.1.08.05

Reviewed continuity and formal-definition fragments. Replaced designated proof and neighborhood phrases, including worked solution and figure alt text; added one quantifier tip and inline context. Existing math expressions identical in order, canonical labels and independent answer keys unchanged. Repository checker (six TOC pages), 19 Python tests and ten Node suites passed. Jupyter Book executable unavailable; rendered and browser checks outstanding. No handoff or deployment.

# Verification — 0.1.08.06

Integrated source screening of 29 Markdown files (including assembly pages) and 15 interactive HTML files; six terminology tips counted, 35 MyST reference occurrences resolve to source labels. Refined hypotheses explanation, divergence versus monotonicity, quantifier negation and epsilon-delta interactive wording. No new tips or mathematical changes. Repository check, 19 Python tests and ten Node suites passed, including 600 epsilon-delta states. Jupyter Book unavailable; rendered anchors, visual density and exhaustive qualitative reread of every exercise/caption remain pending. No deployment or handoff.

# Verification — 0.1.08.07

Applied .06 patch to recovered .05 tree; reviewed chapter assembly, section headings and existing physical application passages. Added detailed Section 1.7 plan and updated active schedule. Repository check (six TOC pages), 19 Python tests and ten Node suites passed. Planning only; no instructional content or media implemented, no strict build/browser audit, no handoff or deployment.

# Verification — 0.1.08.08

Implemented first two applications subsections per plan. Repository check (six TOC pages), 19 Python tests and ten Node suites passed. Exact rational checks confirmed current, thermal expansion and secant quotient; generated energy-rate figure visually inspected. Added rendered numbering checks, not executed because Jupyter Book is unavailable. Existing content preserved; no handoff or deployment.

## 0.1.08.09
Repository validation (six TOC pages), 19 Python tests and 11 JS suites passed, including 96 relativistic slider states, signed velocities and singular endpoint rejection. Figure generated and visually inspected. Strict build and browser/mobile verification unavailable; rendered numbering check extended. VERSION unchanged.

## 0.1.08.10
Repository validation (six TOC pages), 19 Python tests and 12 JS suites passed. Direct endpoint sums checked against closed forms for all 100 integer states; monotonic bounds, gap and invalid inputs tested. Figure generated and visually inspected. Rendered numbering check extended; strict build and browser verification pending. VERSION unchanged.

## 0.1.08.11
Added parallel resistance model validation and four worked problems with individual dropdowns. Repository validation (six TOC pages), 19 Python tests and 12 JS suites passed. Independently checked resistance, power, cube expansion, relativistic threshold and 100 rod endpoint sums; all passed. Extended rendered numbering checks to 1.7.5–1.7.6; Jupyter Book unavailable, rendered and browser checks pending. VERSION unchanged. No handoff or deployment.

## 0.1.08.12
Repository validation (six TOC pages), 23 Python tests and 12 JS suites passed. Added four mathematical tests and independent practice count checks. All 19 items reviewed in SECTION-1.7-AUDIT.md. Existing media unchanged; strict build and browser verification pending. VERSION unchanged; no deployment or handoff.

## 0.1.08.14 — Deployment candidate (2026-12-20)

Author will verify on deployment; local rendered acceptance deferred. Repository validation at VERSION 0.1.08 (six TOC pages), 23 Python tests and all 12 JavaScript suites passed. Existing instructional labels retained and designated phrase screening passed. Compared the two outstanding mathematical-expression differences against the reconstructed 0.1.07 baseline: notation additions correctly identify limits and tolerances; functions adds the correct range of x squared on the real domain. Confirmed source presence of the small-angle table delimiter correction and scoped target-heading CSS. Prior staged qualitative and mathematical audits retained; exhaustive integrated reread not independently completed. Jupyter Book executable unavailable; strict build, rendered numbering, responsive layouts and interactive behavior require deployment verification. No deployment or handoff performed.

### 0.1.08.15 graph-first refinement
Repository check passed (6 TOC pages), 23 Python tests and 13 JavaScript suites passed, including simulated DOM updates for all 196 slider states and reset. Actual browser rendering and strict Jupyter Book build remain unverified. Public VERSION unchanged.

## 0.1.09.01 — Chapter review source pass

Added unnumbered labeled review and 14 cumulative questions with one answer dropdown; chapter index links to review. Repository checker passed (VERSION 0.1.08, six TOC pages), 23 Python tests and all 13 Node suites passed. Existing section fragments and interactive assets unchanged. Jupyter Book executable unavailable; rendered review anchor, table, dropdown and numbering not verified. Independent mathematical audit scheduled for .02.

## 0.1.09.02 — Review mathematical audit

All 14 review answers confirmed analytically; selected justifications expanded. Repository validation (VERSION 0.1.08, six TOC pages), 30 Python tests and 13 Node suites passed. Seven new test methods cover all review items, including 100 rod subdivision states. No rendered build or browser verification; Jupyter Book executable unavailable. No handoff or deployment.


## 0.1.09.03

Source audit of 17 interactives; eight targeted layout refinements. Repository validation, 30 Python tests and 13 JS suites passed. Browser audit incomplete (file navigation blocked; inline fallback timed out). See INTERACTIVE-LAYOUT-AUDIT.md.

## 0.1.09.04 — Cumulative release

Repository validation at VERSION 0.1.09 (six TOC pages), 30 Python tests and 13 JavaScript suites passed. Public baseline checked against every entry in the 0.1.08 cumulative archive; sequential patch overlays verified before final documentation changes. Unit-circle refinement is CSS-only. Prior mathematical and source audits retained. Strict Jupyter Book build unavailable; browser and rendered acceptance deferred by author request. No deployment or handoff.

## 0.1.10.04 — Final source packaging (2026-12-21)

Reconstructed local baseline from prior passes; latest entries from all three 0.1.10 patches and untouched entries from the packaged 0.1.09 archive checked byte-for-byte. Repository validation, 35 Python tests and 13 JavaScript suites passed before and after final documentation updates. No new instructional or interactive changes in this pass. Jupyter Book executable unavailable; hosted strict build and rendered acceptance deferred. No fresh canonical GitHub checkout, deployment or agentic handoff. Cumulative archive contains the union of prior patch paths and final documentation changes; no deletion manifest needed.

## 0.1.10.08 — Digital-first reference organization

Removed the chapter review and its seven dedicated test methods; added a reference-organization regression test. Repository validation (six TOC pages), 31 Python tests and 13 JavaScript suites passed. All seven section fragments and Foundations files unchanged. Required deletions are listed in DELETE-0.1.10.08.md. Reconstructed baseline from retained archives; Jupyter Book unavailable, rendered acceptance pending. No deployment or handoff.

# Verification — 0.2.00 (prepared)

Repository metadata, 31 Python tests and 13 JavaScript suites passed on reconstructed source. Chapter 1 and Foundations unchanged. Strict Jupyter Book build and rendered acceptance pending; see RELEASE-0.2.00.md.

## 0.2.01.01 — Infrastructure

Author confirmed Chapter 1 rendered acceptance on 2026-12-21. Supplied 0.2.00 archive baseline passed repository validation and 31 Python tests. Updated source passes repository validation (7 TOC pages), 32 Python tests and all 13 Node suites. Derivative instructional body and existing media unchanged; only headings and labels changed. Strict Jupyter Book build and post-build checks unavailable locally; native numbering remains to be verified on deployment. No handoff or deployment.
