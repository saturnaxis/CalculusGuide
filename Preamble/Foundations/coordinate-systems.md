(foundations-coordinates)=
# Coordinate systems

The same point can be described by different numbers depending on the choice of coordinate system. Cartesian coordinates are convenient for rectangular geometry; polar, cylindrical, and spherical coordinates are often simpler when a system has rotational symmetry. A change of coordinates changes the description, not the physical point. The [analytic geometry](analytic-geometry.md) section develops distances and curves in the plane; here we extend these descriptions to space.

## Cartesian coordinates

In a right-handed Cartesian system, a point has coordinates $(x,y,z)$ along three mutually perpendicular axes. The distance from the origin is $r=\sqrt{x^2+y^2+z^2}$. For two points $P_1=(x_1,y_1,z_1)$ and $P_2=(x_2,y_2,z_2)$, the separation is

$$
d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2+(z_2-z_1)^2}.
$$

This follows by applying the Pythagorean theorem first in the horizontal plane and then in a vertical plane.

:::{admonition} Example — Distance between detectors
:class: example

Two detectors are at $(1,-2,3)\,\mathrm m$ and $(4,2,3)\,\mathrm m$. Their coordinate differences are $(3,4,0)\,\mathrm m$, so their separation is $5\,\mathrm m$. The result is independent of the choice of origin.
:::

(coordinates-polar)=
## Plane polar coordinates

:::{figure} ../../_static/figures/polar-coordinates.png
:alt: Planar radius and azimuth with Cartesian projections.
:width: 440px

The radial distance and azimuth describe the same point as its Cartesian components.
:::

Write a point as $(\rho,\phi)$, with $\rho\ge0$ its planar distance from the origin and $\phi$ its azimuth, measured counterclockwise from positive $x$ toward positive $y$. The symbol $\rho$ distinguishes a planar radial distance from a spatial radius $r$.

:::{admonition} Reference — Polar and Cartesian conversion
:class: formula

$$
\begin{aligned}
x&=\rho\cos\phi, & \rho&=\sqrt{x^2+y^2},\\
y&=\rho\sin\phi, & \phi_0&=\tan^{-1}\left(y/x\right)\quad\text{(before correction)}.
\end{aligned}
$$

At $\rho=0$, the azimuth is undefined. Otherwise choose a principal value, for instance $0\le\phi<2\pi$. Apply the [quadrant corrections](trig-quadrants), including the axis cases.
:::

Polar curves sometimes allow signed radial values: $(-\rho,\phi)$ represents the same point as $(\rho,\phi+\pi)$. Here use the nonnegative radial convention. A circle centered at the origin is simply $\rho=a$. The line $y=x$ contains two opposite directions, $\phi=\pi/4$ and $5\pi/4$, as well as the origin.

:::{admonition} Example — A point in quadrant III
:class: example

For $(x,y)=(-3,-4)\,\mathrm m$, $\rho=5\,\mathrm m$. The reference angle is $\tan^{-1}(4/3)$, but the point lies in quadrant III. In the chosen range,

$$
\phi=\pi+\tan^{-1}(4/3)\approx4.069\,\mathrm{rad}.
$$
:::

## Cylindrical coordinates

Cylindrical coordinates extend plane polar coordinates by adding the unchanged vertical coordinate. The ordered triple is $(\rho,\phi,z)$. The horizontal conversion is the same as for plane polar coordinates:

$$
x=\rho\cos\phi,\qquad y=\rho\sin\phi.
$$

Use the inverse formulas in the polar conversion reference above; $z$ is unchanged in both directions. On the $z$-axis, $\rho=0$ and azimuth is undefined. The spatial distance is $r=\sqrt{\rho^2+z^2}$. A cylinder about the $z$-axis is $\rho=a$; a horizontal plane is $z=\text{constant}$.

:::{admonition} Example — A point near a long wire
:class: example

A wire lies along the $z$-axis. At $(3,4,12)\,\mathrm{cm}$, the perpendicular distance to the wire is $\rho=5\,\mathrm{cm}$, while the direct distance to the origin is $r=13\,\mathrm{cm}$. These two distances are not interchangeable in a field law.
:::

(coordinates-spherical)=
## Spherical coordinates

:::{figure} ../../_static/figures/spatial-coordinates.png
:alt: Three spatial coordinate descriptions of the same point, with polar angle measured from positive z.
:width: 740px

Cartesian, cylindrical and spherical descriptions of a common point. The azimuth lies in the horizontal plane; the spherical polar angle is measured from positive $z$.
:::

We use the physics convention $(r,\theta,\phi)$: $r$ is the distance from the origin, $\theta$ is the polar angle measured down from positive $z$, and $\phi$ is the azimuth measured from positive $x$ in the $xy$-plane. Thus $r\ge0$, $0\le\theta\le\pi$ and $0\le\phi<2\pi$. Some mathematics texts reverse the names $\theta$ and $\phi$; check the definitions rather than the letters alone.

The horizontal projection has length $\rho=r\sin\theta$ and height is $z=r\cos\theta$. Together with $r=\sqrt{\rho^2+z^2}$, these relate spherical and cylindrical coordinates directly; the azimuth is unchanged wherever defined.

:::{admonition} Reference — Spherical and Cartesian conversion
:class: formula

$$
\begin{aligned}
x&=r\sin\theta\cos\phi, & r&=\sqrt{x^2+y^2+z^2},\\
y&=r\sin\theta\sin\phi, & \theta&=\cos^{-1}(z/r),\\
z&=r\cos\theta, & \phi_0&=\tan^{-1}\left(y/x\right)\quad\text{(before correction)}.
\end{aligned}
$$

Apply the [quadrant corrections](trig-quadrants) to the azimuth. The inverse polar-angle formula requires $r>0$. At the origin both angles are undefined; on the nonzero $z$-axis the azimuth is undefined. On the positive axis $\theta=0$; on the negative axis $\theta=\pi$.
:::

A sphere centered at the origin is $r=a$. A cone about the positive $z$-axis has constant $\theta$ with $0<\theta<\pi/2$. The equatorial plane away from the origin has $\theta=\pi/2$. Latitude $\lambda$ measured north from that plane corresponds to $\theta=\pi/2-\lambda$.

:::{admonition} Example — A direction in space
:class: example

Take $r=6\,\mathrm m$, $\theta=\pi/3$ and $\phi=\pi/2$. Then $x=0$, $y=3\sqrt3\,\mathrm m$, and $z=3\,\mathrm m$. The squared components give $0+27+9=36\,\mathrm{m^2}$, recovering the original radius.
:::

## Choosing coordinates

The same geometric surface may have very different equations in different coordinate systems. Choose the coordinates that make its symmetry explicit.

| Geometry | Natural coordinates | Example |
|---|---|---|
| Rectangular boundaries | Cartesian | Box, planar interface |
| Rotation in a plane | Polar | Orbit in a fixed plane |
| Symmetry about an axis | Cylindrical | Long straight wire |
| Symmetry about a point | Spherical | Point-charge field |

Coordinates are not interchangeable components of a vector. A change in azimuth is an angular change, not a distance. At fixed planar radius the arc length swept through $\Delta\phi$ radians is $\rho|\Delta\phi|$. At fixed spherical radius and polar angle the horizontal circle has radius $r\sin\theta$. Line, area and volume elements will be developed in the spatial and multiple-integration chapters.

## Practice problems

::::{admonition} Practice problem 1 — Spatial distance
:class: exercise practice

Find the distance between $(1,2,-1)$ and $(4,6,11)$.

```{dropdown} Solution
:class-container: etamu-dropdown

Subtract corresponding coordinates to obtain the displacement $(3,4,12)$. Its length is $\sqrt{3^2+4^2+12^2}=13$.
```
::::

::::{admonition} Practice problem 2 — Polar to Cartesian
:class: exercise practice

Convert $(\rho,\phi)=(4,\pi/6)$ to Cartesian coordinates.

```{dropdown} Solution
:class-container: etamu-dropdown

Project the radius onto the Cartesian axes: $x=4\cos(\pi/6)=2\sqrt3$ and $y=4\sin(\pi/6)=2$. Thus the point is $(2\sqrt3,2)$.
```
::::

::::{admonition} Practice problem 3 — Cartesian to polar
:class: exercise practice

Convert $(-2,2)$ to polar coordinates with principal azimuth in $[0,2\pi)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The planar radius is $\rho=\sqrt{(-2)^2+2^2}=2\sqrt2$. The point lies in quadrant II with reference angle $\pi/4$, so the principal azimuth is $3\pi/4$. The polar coordinates are $(2\sqrt2,3\pi/4)$.
```
::::

::::{admonition} Practice problem 4 — Azimuths of a line
:class: exercise practice

Find both polar azimuths describing nonzero points of $y=-x$.

```{dropdown} Solution
:class-container: etamu-dropdown

The line has slope $-1$ and passes through quadrants II and IV. Its reference angle is $\pi/4$, so the two opposite directions in the chosen range are $3\pi/4$ and $7\pi/4$.
```
::::

::::{admonition} Practice problem 5 — Cylindrical to Cartesian
:class: exercise practice

Convert $(\rho,\phi,z)=(5,\pi,12)$ to Cartesian coordinates and find $r$.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $x=5\cos\pi=-5$ and $y=5\sin\pi=0$, leaving $z=12$ unchanged. The Cartesian point is $(-5,0,12)$ and its distance from the origin is $r=\sqrt{5^2+12^2}=13$.
```
::::

::::{admonition} Practice problem 6 — Distance to an axis
:class: exercise practice

A wire coincides with the $z$-axis. Find the perpendicular distance from $(6,8,-24)\,\mathrm{cm}$.

```{dropdown} Solution
:class-container: etamu-dropdown

The nearest point on the wire has the same $z$ coordinate as the given point. Only the horizontal displacement contributes, so the perpendicular distance is $\rho=\sqrt{6^2+8^2}\,\mathrm{cm}=10\,\mathrm{cm}$.
```
::::

::::{admonition} Practice problem 7 — Spherical to Cartesian
:class: exercise practice

Convert $(r,\theta,\phi)=(4,\pi/2,3\pi/2)$ to Cartesian coordinates.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $x=r\sin\theta\cos\phi$, $y=r\sin\theta\sin\phi$ and $z=r\cos\theta$. Here the polar angle places the point in the equatorial plane and the azimuth points along negative $y$, giving $(0,-4,0)$.
```
::::

::::{admonition} Practice problem 8 — Polar axis
:class: exercise practice

Find the spherical coordinates of $(0,0,-7)$, identifying undefined angles.

```{dropdown} Solution
:class-container: etamu-dropdown

The distance from the origin is $r=7$. The point lies on the negative $z$-axis, so $\theta=\pi$. Its planar radius is zero, so the azimuth is undefined.
```
::::

::::{admonition} Practice problem 9 — Cartesian to spherical
:class: exercise practice

Find spherical coordinates of $(1,1,\sqrt2)$.

```{dropdown} Solution
:class-container: etamu-dropdown

The radius is $r=\sqrt{1+1+2}=2$. Since $z/r=1/\sqrt2$, the polar angle is $\theta=\pi/4$. Equal positive horizontal components give $\phi=\pi/4$.
```
::::

::::{admonition} Practice problem 10 — Latitude and polar angle
:class: exercise practice

A point at latitude $30^\circ$ north on a sphere of radius $R$ has what polar angle and planar radius?

```{dropdown} Solution
:class-container: etamu-dropdown

Latitude is measured from the equator rather than the positive $z$-axis. Thus $\theta=90^\circ-30^\circ=\pi/3$ and $\rho=R\sin\theta=R\sqrt3/2$.
```
::::

::::{admonition} Practice problem 11 — Arc length
:class: exercise practice

At $\rho=2\,\mathrm m$ a point sweeps through $\pi/3$ radians. Find its arc length.

```{dropdown} Solution
:class-container: etamu-dropdown

At fixed planar radius, multiply the radius by the angular displacement in radians: $s=\rho|\Delta\phi|=2\pi/3\,\mathrm m$.
```
::::

::::{admonition} Practice problem 12 — Coordinate surfaces
:class: exercise practice

Express $x^2+y^2=9$ and $x^2+y^2+z^2=25$ in natural cylindrical or spherical coordinates.

```{dropdown} Solution
:class-container: etamu-dropdown

Use $\rho^2=x^2+y^2$ for the cylinder and $r^2=x^2+y^2+z^2$ for the sphere. Taking the nonnegative roots gives $\rho=3$ and $r=5$, respectively.
```
::::
