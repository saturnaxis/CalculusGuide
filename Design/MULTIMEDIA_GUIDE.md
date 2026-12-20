# Multimedia guide

## Selection rule

Prefer static text/equations when sufficient. Use JS for adjustable parameters, direct manipulation, comparison, or numerical experiments; Manim for a clear time sequence, limiting process, geometric construction, or symbolic transformation; external videos only when closely matched to the section. Do not insert generic decorative motion. A section can be complete without all three.

## JavaScript interactives

Store each interactive as `_extras/_static/interactives/<topic>.html` plus a local JS/CSS file as needed. Use vanilla JS or an explicitly justified, locally vendored and attributed library (no unnecessary CDN). Standalone iframes isolate interactive code from Sphinx and are safe for project Pages subpaths. Use a raw MyST block; adjust the relative path for nested pages (e.g., ../../_static/ from Preamble/Foundations):

````md
```{raw} html
<iframe data-auto-size class="interactive-frame" src="../_static/interactives/secant-tangent.html" title="Meaningful interactive description" loading="lazy"></iframe>
<p><a href="../_static/interactives/secant-tangent.html">Open the interactive separately</a>.</p>
```
````

Always state the governing equation, range/units, assumptions, and useful static example nearby. Sliders work by keyboard, labels and current values are visible, reset is available, and color is not the sole encoding. No tracking, audio autoplay, remote dependencies, or kernel requirements. Handle singularities explicitly: at h=0 the quotient is undefined but a tangent limit may exist. Verify reference values, extreme parameters, resizing, light/dark mode, and separate-tab link.

## Manim

Source goes under `media/animations/` using descriptive filenames and isolated scenes. Render offline and inspect; ship final MP4 and poster in `_static/animations/` only. Default 720p/1080p depending on text legibility; choose meaningful pauses. Limit colors, use consistent axes and units, maintain equation legibility and labels. No exact copying of video artwork or animation choreography; produce independently. Provide a written equivalent or captions/transcript for narration. Use native video controls not autoplay:

````md
```{raw} html
<video controls preload="metadata" style="width:100%;max-width:720px" poster="../_static/animations/topic.png">
  <source src="../_static/animations/topic.mp4" type="video/mp4">
  <track kind="captions" srclang="en" label="English" src="../_static/animations/topic.vtt">
</video>
```
````

Render the starter scene from the repository root using `manim -qm --media_dir manim_media media/animations/secant_tangent.py SecantTangent` after installing requirements-media.txt and Manim's system prerequisites (including FFmpeg and LaTeX). The initial scene is source only until rendered and inspected.

Include the track only if it exists; give a direct link or text equivalent. Keep media render environment optional and cache directory untracked. For very large media prefer an author-controlled host; keep stable links in book.

## YouTube and external videos

Embed only official or appropriate authorized public video pages. Verify title, creator, URL, relevance, and whether embedding works; use a privacy-enhanced embed, descriptive frame title, lazy loading, and direct link. Mention optional nature; no required viewing or autoplay. For 3Blue1Brown prefer creator's official channel/lesson; do not download or redistribute their videos. A blocked/unavailable video must not harm usability.

## Example production slate (not commitments)

| Topic | Interactive | Original animation | External supplement |
|---|---|---|---|
| Limits | approach point from left/right, removable holes | shrinking neighborhood | 3Blue1Brown limits lessons |
| Derivative | secant/tangent (starter), chain rule parameter change | secant to tangent (source in starter), product rule geometry | 3Blue1Brown derivative lesson |
| Integral | Riemann sums and net area | sum to integral, FTC | 3Blue1Brown integration |
| Vectors | component/dot/cross controls | projections and oriented area | relevant vector geometry video |
| Series | partial sums and Taylor order, error | approximation on shrinking domain | Taylor series lesson |
| Multivariable | adjustable surface/gradient/vector field | directional derivative, flux surface | selected multivariable visualization |
| Differential equations | phase direction field; driven oscillator | damping and resonance | relevant ODE explanation |

Record per-chapter chosen assets in that milestone's narrative or chapter production plan. No placeholder video IDs or empty interactive panels in public TOC.

## Approved media and responsive frames

No PhET. Prefer local JavaScript; use oPhysics (https://ophysics.com/) when relevant and embedding is permitted, with attribution and direct fallback link. Use watch-video, animation, or interactive admonitions. Local same-origin frames may opt into data-auto-size; measure-frame.js reports body height and frame-size.js validates origin, source and range. External frames use a fixed responsive aspect ratio; never trust cross-origin sizing messages. Offline MathJax and reusable Python directives remain pending.

The Foundations function-transform interactive is the first live Preamble asset. It uses the shared CSS plus scoped additions, fixed axes, accessible native controls, formula and mapped-point text, and same-origin theme synchronization.

Jupyter Book 1.x scans CSS/JS recursively under _static. To prevent styles and event handlers from leaking into the textbook page, store standalone frames under _extras/_static/interactives; html_extra_path copies them to the same public _static/interactives URL. Only book-global frame-size.js belongs under _static. Thebe is disabled because no kernel launch is required.

In 0.0.04, the three trigonometric interactives share one standalone JS/CSS pair, with static text examples and formula references. Use the unit-circle singularity and equal-frequency beat cases as regression checks. Static mathematical figures have their reproducible Matplotlib source in media/figures/. No third-party animation/video is required in this release.

Use a scoped responsive grid for new interactives when the visualization can share a row with controls. The limit-approach example uses a 560px frame-width breakpoint, graph-first stacking on narrow screens, compact readouts and native controls. Do not force this breakpoint or layout on wide or complex plots.

For equivalent static and interactive representations, use a native `tab-set` with the figure first and the interactive second. Keep the original figure directive intact and retain the standalone interactive link. The parent frame observer requests a fresh same-origin height measurement when a hidden frame becomes visible; the child validates the sender and responds even if its height is unchanged. Verify this behavior in the built book before release acceptance.
