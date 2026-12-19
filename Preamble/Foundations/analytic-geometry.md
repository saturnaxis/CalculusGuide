(foundations-geometry)=
# Analytic geometry

Analytic geometry describes geometric figures by equations in a coordinate system. It provides the language for trajectories, fields, optical surfaces, equipotential contours, and orbital paths. Here we consider the plane; the next Foundations topics and later spatial geometry extend these ideas to three dimensions.

## Points, distances, and midpoints

In rectangular (Cartesian) coordinates, the displacement from $P_1=(x_1,y_1)$ to $P_2=(x_2,y_2)$ has signed components $\Delta x=x_2-x_1$, $\Delta y=y_2-y_1$. The distance and midpoint are

$$
\begin{aligned}
d(P_1,P_2)&=\sqrt{(\Delta x)^2+(\Delta y)^2},&
M&=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right).
\end{aligned}
$$

The distance follows from the Pythagorean theorem; the midpoint averages each coordinate. Coordinate units must be consistent.

:::{admonition} Example — Position and displacement
:class: example

A particle moves from $(-2,3)\,\mathrm m$ to $(4,-5)\,\mathrm m$. Its displacement components are $(6,-8)\,\mathrm m$, its displacement magnitude is $10\,\mathrm m$, and the midpoint is $(1,-1)\,\mathrm m$. The distance traveled is at least $10\,\mathrm m$; it equals that value only for motion along the straight segment without backtracking.
:::

## Equations of a straight line

For two distinct points with $x_1\ne x_2$, the slope is

$$
m=\frac{y_2-y_1}{x_2-x_1}.
$$

It is the signed rise per unit run, and equals $\tan\theta$ if the coordinates are measured on the same scale, with $\theta$ the inclination of the line from the positive $x$-axis. If different physical units are used on the axes, slope has units and should not be interpreted directly as a dimensionless tangent.

:::{admonition} Reference — Line equations
:class: formula

| Form | Equation |
|---|---|
| Point-slope | $y-y_1=m(x-x_1)$ |
| Slope-intercept | $y=mx+b$ |
| Two-point ($x_2\ne x_1$) | $y-y_1=\frac{y_2-y_1}{x_2-x_1}(x-x_1)$ |
| General (implicit) | $Ax+By+C=0$, with $(A,B)\ne(0,0)$ |

For $B\ne0$, slope $m=-A/B$ and intercept $b=-C/B$. When $B=0$, the line $x=-C/A$ is vertical and its slope is undefined. When $A=0$, $y=-C/B$ is horizontal.
:::

For nonvertical lines, equal slopes mean the lines are parallel or coincident. Lines with finite slopes are perpendicular exactly when $m_1m_2=-1$. A vertical line is perpendicular to a horizontal line. The general form also makes the normal direction apparent: $(A,B)$ is perpendicular to the line in orthonormal Cartesian axes because a displacement along the line obeys $A\Delta x+B\Delta y=0$.

:::{admonition} Example — Constructing a perpendicular line
:class: example

The line through $(1,3)$ and $(5,5)$ has slope $m=(5-3)/(5-1)=1/2$. Its equation is $y-3=\tfrac12(x-1)$, or $x-2y+5=0$. A perpendicular line through $(1,3)$ is $y-3=-2(x-1)$, or $2x+y-5=0$.
:::

The distance from a point $(x_0,y_0)$ to the line $Ax+By+C=0$, assuming equal-scale Cartesian coordinates, is

$$
d=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}.
$$

To see why, choose a point $(x_1,y_1)$ on the line. The numerator equals the magnitude of $A(x_0-x_1)+B(y_0-y_1)$. Dividing by the length of the normal $(A,B)$ gives the magnitude of the displacement's projection onto the unit normal. The signed quotient also indicates which side of the line the point occupies relative to the chosen normal.

:::{admonition} Example — Distance to a boundary
:class: example

Let a straight boundary have equation $3x+4y-10=0$, with $x,y$ numerical coordinates in metres. For a detector at $(2,3)$, the perpendicular distance is

$$
d=\frac{|6+12-10|}{\sqrt{9+16}}\,\mathrm m
=1.6\,\mathrm m.
$$
:::

## Circles

A circle of center $(h,k)$ and radius $r>0$ is the locus of points at distance $r$ from its center. Its implicit equation and parametric representation are

$$
\begin{aligned}
(x-h)^2+(y-k)^2&=r^2, & x&=h+r\cos\theta,\\
&& y&=k+r\sin\theta.
\end{aligned}
$$

The circle is not a single-valued function of $x$. Solving for $y$ yields two branches $y=k\pm\sqrt{r^2-(x-h)^2}$ for $|x-h|\le r$. These restrict to the upper and lower semicircles.

A complete circle is traced once when $\theta$ runs over $[0,2\pi)$. This will generalize to parametric curves in calculus.

:::{admonition} Example — Completing the square
:class: example

Identify the circle $x^2+y^2-6x+4y-12=0$. Move the constant term and complete both squares:

$$
(x-3)^2+(y+2)^2=12+9+4=25.
$$

Its center is $(3,-2)$ and radius $5$. If the right-hand side were negative there would be no real points; a zero radius gives a single point rather than a nondegenerate circle.
:::

(geometry-conics)=
## Conic sections

Plane sections of a double cone give circles, ellipses, parabolas, and hyperbolas; special cuts can also be degenerate. The equations below are **axis-aligned** standard forms, with translations indicated by $h,k$. General rotated conics can contain an $xy$ term.

:::{figure} ../../_static/figures/conic-sections.png
:alt: Four equal-scale plots show a circle and its center, an ellipse with two foci and semiaxes, a parabola with focus and directrix, and a horizontal hyperbola with foci and dashed asymptotes.
:class: custom-wide-figure
:name: conic-geometries

The four nondegenerate conic forms. The solid curves are loci of points; the marked foci, vertices, directrix, center, and dashed asymptotes indicate their geometric structure.
:::

(geometry-parabola)=
### Parabola

A parabola is the locus of points equidistant from a fixed point (the focus) and a fixed line (the directrix). For vertex $(h,k)$ and signed focal parameter $p\ne0$,

$$
(x-h)^2=4p(y-k)
$$

has focus $(h,k+p)$ and directrix $y=k-p$. It opens upward for $p>0$ and downward for $p<0$. Equating the squared distances to the focus and directrix,

$$
(x-h)^2+(y-k-p)^2=(y-k+p)^2,
$$

and simplifying gives the standard equation.

The two orientations can be compared directly:

| Axis | Standard form | Focus | Directrix |
|---|---|---|---|
| Vertical | $(x-h)^2=4p(y-k)$ | $(h,k+p)$ | $y=k-p$ |
| Horizontal | $(y-k)^2=4p(x-h)$ | $(h+p,k)$ | $x=h-p$ |

The horizontal form opens right for $p>0$ and left for $p<0$.

:::{admonition} Example — Parabolic reflector
:class: example

A parabolic cross-section has equation $y=x^2/(4p)$ with vertex at the origin. If its focal distance is $p=0.25\,\mathrm m$, the point $(0,0.25\,\mathrm m)$ is the focus. At a transverse distance $x=0.40\,\mathrm m$, the surface rises by $y=x^2/(4p)=0.16\,\mathrm m$. The focus determines the location for an ideal on-axis receiver in a parabolic reflector.
:::

(geometry-ellipse)=
### Ellipse

An ellipse is the locus of points for which the sum of distances to two fixed foci is constant. With semimajor axis $a$, semiminor axis $b$, $a>b>0$, and horizontal major axis,

$$
\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1.
$$

The vertices on the major axis are $(h\pm a,k)$, the endpoints on the minor axis are $(h,k\pm b)$, and the foci are $(h\pm c,k)$ where

$$
c=\sqrt{a^2-b^2},\qquad e=\frac ca,\quad 0<e<1.
$$

The sum of focal distances is $2a$. The case $a=b$ gives a circle with $c=0$ and eccentricity $e=0$. For a vertical major axis, place $a^2$ below $(y-k)^2$ and $b^2$ below $(x-h)^2$; the foci and major vertices lie on the vertical axis instead. A parametrization for the horizontal form is

$$
x=h+a\cos\theta,\qquad y=k+b\sin\theta.
$$

The area is $\pi ab$, since the ellipse is a unit disk stretched by factors $a$ and $b$ in orthogonal directions. The parameter $\theta$ here is not in general the polar angle from the center or a focus.

:::{admonition} Example — Elliptic orbit geometry
:class: example

A bound Keplerian orbit has semimajor axis $a=4\,\mathrm{AU}$ and eccentricity $e=0.60$, with the attracting body at one focus. Then $c=ae=2.4\,\mathrm{AU}$ and

$$
b=a\sqrt{1-e^2}=3.2\,\mathrm{AU}.
$$

The closest and farthest distances from that focus occur at the major-axis vertices:

$$
r_{\rm min}=a(1-e)=1.6\,\mathrm{AU},\qquad
r_{\rm max}=a(1+e)=6.4\,\mathrm{AU}.
$$

The center and the attracting body are not the same point when $e>0$.
:::

(geometry-hyperbola)=
### Hyperbola

A hyperbola is the locus of points with constant absolute difference between distances to two fixed foci. With $a,b>0$ and horizontal transverse axis,

$$
\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1.
$$

The vertices are $(h\pm a,k)$ and foci are $(h\pm c,k)$, where $c=\sqrt{a^2+b^2}$. The absolute difference of focal distances equals $2a$. The eccentricity $e=c/a>1$. The standard forms and asymptotes for both orientations are

| Transverse axis | Standard form | Asymptotes |
|---|---|---|
| Horizontal | $\frac{(x-h)^2}{a^2}-\frac{(y-k)^2}{b^2}=1$ | $y-k=\pm\frac ba(x-h)$ |
| Vertical | $\frac{(y-k)^2}{a^2}-\frac{(x-h)^2}{b^2}=1$ | $y-k=\pm\frac ab(x-h)$ |

The horizontal branches lie outside the region $|x-h|<a$. For the vertical form, the vertices and foci lie on the vertical axis. In contrast with an ellipse, $a$ and $b$ for a hyperbola do not have to be ordered by size.

The asymptotes follow by solving the horizontal equation for $y-k$ and noting that for large $|x-h|$,

$$
|y-k|=\frac ba\sqrt{(x-h)^2-a^2}
=\frac ba|x-h|\sqrt{1-\frac{a^2}{(x-h)^2}}
$$

approaches the corresponding straight-line magnitude.

:::{admonition} Example — Hyperbolic geometry
:class: example

For $(x-2)^2/9-(y+1)^2/16=1$, the center is $(2,-1)$, $a=3$, $b=4$, and $c=5$. Its vertices are $(-1,-1)$ and $(5,-1)$, foci $(-3,-1)$ and $(7,-1)$, and asymptotes $y+1=\pm(4/3)(x-2)$. The eccentricity is $5/3$.
:::

## Identifying translated conics

Completing the square puts an axis-aligned second-degree equation into standard form. Equal nonzero squared coefficients with the same sign indicate a circle if a real positive radius results; unequal same-sign coefficients can produce an ellipse. Opposite signs generally give a hyperbola, unless the equation is degenerate. With only one squared variable and a nonzero linear term in the other variable, the equation is a parabola. Always inspect the resulting equation: an isolated point, empty set, or pair of lines can occur instead of a nondegenerate conic.

:::{admonition} Example — Identify an ellipse
:class: example

Given $4x^2+9y^2-8x+36y+4=0$, first regroup:

$$
4(x^2-2x)+9(y^2+4y)=-4.
$$

Completing squares gives $4(x-1)^2+9(y+2)^2=36$. Dividing by $36$ gives

$$
\frac{(x-1)^2}{9}+\frac{(y+2)^2}{4}=1.
$$

It is an ellipse centered at $(1,-2)$ with $a=3$, $b=2$, and $c=\sqrt5$.
:::

For a rotation of coordinate axes, use {ref}`trig-rotation`. More general parametric and polar representations of conics will be developed in the numbered chapters.

## Practice problems

::::{admonition} Practice problem 1 — Distance and midpoint
:class: exercise practice

Find the distance and midpoint between $(-3,2)$ and $(5,8)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The coordinate differences are $8$ and $6$. By the Pythagorean theorem, the distance is $\sqrt{8^2+6^2}=10$. Average the corresponding coordinates to obtain the midpoint

$$
((-3+5)/2,(2+8)/2)=(1,5).
$$
```
::::

::::{admonition} Practice problem 2 — Line through two points
:class: exercise practice

Find the equation of the line through $(2,-1)$ and $(6,7)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The slope is $(7-(-1))/(6-2)=2$. Substitute the first point into point-slope form: $y+1=2(x-2)$, or $y=2x-5$.
```
::::

::::{admonition} Practice problem 3 — Perpendicular line
:class: exercise practice

Find a line perpendicular to $y=-3x+2$ through $(4,0)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The original slope is $-3$, so its negative reciprocal is $1/3$. Using the point $(4,0)$ gives $y=(x-4)/3$.
```
::::

::::{admonition} Practice problem 4 — Parallel line
:class: exercise practice

Determine the slope of $2x-5y+7=0$. Give the equation of the parallel line through the origin.

```{dropdown} Solution
:class-container: etamu-dropdown

Solve for $y$ to obtain $y=(2/5)x+7/5$, so the slope is $2/5$. A parallel line has the same slope; passing through the origin sets its intercept to zero. Thus $y=2x/5$, or $2x-5y=0$.
```
::::

::::{admonition} Practice problem 5 — Point-to-line distance
:class: exercise practice

Find the perpendicular distance from $(1,-2)$ to the line $4x-3y+2=0$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use the point-to-line distance formula with $A=4$, $B=-3$, and $C=2$. Substitution gives

$$
d=|4(1)-3(-2)+2|/\sqrt{4^2+(-3)^2}=12/5.
$$

The absolute value ensures a nonnegative distance.
```
::::

::::{admonition} Practice problem 6 — Circle in standard form
:class: exercise practice

Find the center and radius of $x^2+y^2+8x-2y+8=0$.

```{dropdown} Solution
:class-container: etamu-dropdown

Group the squared and linear terms, then complete both squares. Add $16$ and $1$ to both sides of $x^2+8x+y^2-2y=-8$ to obtain $(x+4)^2+(y-1)^2=9$. Comparing with standard form gives center $(-4,1)$ and radius $3$.
```
::::

::::{admonition} Practice problem 7 — Circle through a point
:class: exercise practice

Write the equation of the circle centered at $(2,-3)$ passing through $(5,1)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The radius is the distance from the center to the given point. Its square is $(5-2)^2+(1+3)^2=25$. Substitute the center and squared radius into standard form: $(x-2)^2+(y+3)^2=25$.
```
::::

::::{admonition} Practice problem 8 — Parabola geometry
:class: exercise practice

Identify the vertex, focus, directrix and opening direction of $(x-2)^2=-8(y+1)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Compare with $(x-h)^2=4p(y-k)$. Here $h=2$, $k=-1$, and $4p=-8$, so $p=-2$. The vertex is $(2,-1)$, the focus is $(h,k+p)=(2,-3)$, and the directrix is $y=k-p=1$. Since $p<0$, the parabola opens downward.
```
::::

::::{admonition} Practice problem 9 — Ellipse parameters
:class: exercise practice

An ellipse has $a=10$, $b=8$ and horizontal major axis centered at the origin. Find its foci, eccentricity, and area.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $c^2=a^2-b^2=100-64=36$, so $c=6$. The horizontal major axis places the foci at $(\pm6,0)$. The eccentricity is $c/a=0.6$ and the area is $\pi ab=80\pi$.
```
::::

::::{admonition} Practice problem 10 — Vertical ellipse
:class: exercise practice

Find the semiaxes and foci of $x^2/9+y^2/25=1$.

```{dropdown} Solution
:class-container: etamu-dropdown

The larger denominator is under $y^2$, so the major semiaxis is $5$ vertically and the minor semiaxis is $3$ horizontally. The focal distance is $c=\sqrt{25-9}=4$, giving foci $(0,\pm4)$.
```
::::

::::{admonition} Practice problem 11 — Hyperbola geometry
:class: exercise practice

For $y^2/4-x^2/12=1$, find the vertices, foci, and asymptotes.

```{dropdown} Solution
:class-container: etamu-dropdown

The positive squared term is $y^2/4$, so the transverse axis is vertical. Here $a=2$, $b=2\sqrt3$, and $c=\sqrt{a^2+b^2}=4$. The vertices are $(0,\pm2)$, the foci are $(0,\pm4)$, and the asymptotes are $y=\pm(a/b)x=\pm x/\sqrt3$.
```
::::

::::{admonition} Practice problem 12 — Standard form
:class: exercise practice

Put the equation

$$
9x^2+4y^2+18x-16y-11=0
$$

in standard form; identify the conic and center.

```{dropdown} Solution
:class-container: etamu-dropdown

Group the terms and complete both squares: $9(x+1)^2+4(y-2)^2=36$. Divide by $36$ to obtain $(x+1)^2/4+(y-2)^2/9=1$. Both squared terms are positive, so this is an ellipse centered at $(-1,2)$.
```
::::

::::{admonition} Practice problem 13 — Degenerate conic
:class: exercise practice

Classify $x^2-y^2=0$ and explain why it is not a nondegenerate hyperbola.

```{dropdown} Solution
:class-container: etamu-dropdown

Factor the difference of squares: $(x-y)(x+y)=0$. Thus $y=x$ or $y=-x$. These intersecting lines form a degenerate conic, rather than two separated hyperbola branches.
```
::::

::::{admonition} Practice problem 14 — Orbital distances
:class: exercise practice

An ellipse represents an orbit of semimajor axis $2.5\,\mathrm{AU}$ and eccentricity $0.20$. Find the nearest and farthest distances from a focus.

```{dropdown} Solution
:class-container: etamu-dropdown

The focus is displaced from the center by $c=ae$. The nearest and farthest distances are $a-c=a(1-e)=2.0\,\mathrm{AU}$ and $a+c=a(1+e)=3.0\,\mathrm{AU}$.
```
::::

::::{admonition} Practice problem 15 — Parabolic reflector
:class: exercise practice

A dish has parabolic cross-section $y=x^2/(4p)$ for coordinates measured in metres. Its edge is $0.60\,\mathrm m$ from the axis and $0.15\,\mathrm m$ above the vertex. Find the focal distance.

```{dropdown} Solution
:class-container: etamu-dropdown

The parameter $p$ is the vertex-to-focus distance. Rearrange the cross-section to get $p=x^2/(4y)$. At the edge,

$$
p=(0.60\,\mathrm m)^2/[4(0.15\,\mathrm m)]=0.60\,\mathrm m.
$$
```
::::
