# A Physicist's Guide to Calculus

*Mathematical Foundations, Methods, and Applications*

Billy Quarles · East Texas A&M University

A digital calculus reference companion for students of physics, with mathematical derivations, worked examples, practice problems, interactive figures and supplementary videos. The book is being published chapter by chapter.

[Read the book online](https://saturnaxis.github.io/CalculusGuide/)

Companion texts: [Introductory Physics](https://saturnaxis.github.io/IntroPhysics/home.html) and [Modern Physics](https://saturnaxis.github.io/ModernPhysics/home.html).

## Available material

The unnumbered Mathematical Foundations provides precalculus review and reference exercises. Chapter 1, *Limits and Continuity*, covers introduction to limits, limit laws and analytical methods, trigonometric limits and the Squeeze Theorem (including small-angle approximations), infinite limits and limits at infinity (including asymptotes and physical model accuracy), continuity (including discontinuities, continuity laws, the Intermediate and Extreme Value Theorems, bisection and physical matching conditions), the formal definition of a limit (epsilon-delta proofs, one-sided and infinite variants, and physical measurement tolerances), and applications of limits (instantaneous rates, local approximations, relativistic momentum, mass distributions and model validation). Use the search bar, Contents panel and cross-references to consult individual topics. Worked examples and practice problems accompany the relevant sections; chapters do not repeat material in end-of-chapter reviews, summaries or glossaries. Interactive demonstrations use responsive layouts and labeled controls. Open Mathematical Foundations in the book sidebar and use its Contents panel to browse topics; use the chapter Contents panel to navigate numbered sections.

Chapter 2, *Differentiation*, opens with an introduction to instantaneous rates. Its instructional sections will be published progressively.

## Read locally

With Python 3.11 or 3.12, install the requirements and build the book:

```bash
python -m pip install -r requirements.txt
jupyter-book build .
python -m http.server 8000 --directory _build/html
```

Open http://localhost:8000/home.html. Interactive figures run in the browser without a Python kernel. External videos require internet access.

## Citation and license

Quarles, B. *A Physicist's Guide to Calculus: Mathematical Foundations, Methods, and Applications*. East Texas A&M University. [Online edition](https://saturnaxis.github.io/CalculusGuide/).

Original material is licensed under [CC BY 4.0](LICENSE.md) unless otherwise noted.
