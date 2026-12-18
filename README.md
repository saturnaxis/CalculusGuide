# A Physicist's Guide to Calculus

*Mathematical Foundations, Methods, and Applications*

Billy Quarles · East Texas A&M University

A traditional calculus textbook and reference for students of physics, with mathematical derivations, worked examples, practice problems, interactive figures and supplementary videos. The book is being published chapter by chapter.

[Read the book online](https://saturnaxis.github.io/CalculusGuide/)

Companion texts: [Introductory Physics](https://saturnaxis.github.io/IntroPhysics/home.html) and [Modern Physics](https://saturnaxis.github.io/ModernPhysics/home.html).

## Read locally

With Python 3.11 or 3.12, install the requirements and build the book:

```bash
python -m pip install -r requirements.txt
jupyter-book build book
python -m http.server 8000 --directory book/_build/html
```

Open http://localhost:8000/home.html. Interactive figures run in the browser without a Python kernel. External videos require internet access.

## Citation and license

Quarles, B. *A Physicist's Guide to Calculus: Mathematical Foundations, Methods, and Applications*. East Texas A&M University. [Online edition](https://saturnaxis.github.io/CalculusGuide/).

Original material is licensed under [CC BY 4.0](LICENSE.md) unless otherwise noted.
