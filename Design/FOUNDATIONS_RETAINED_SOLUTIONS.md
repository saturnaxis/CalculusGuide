# Retained solutions for independent exercises

Author reference; not included in the book TOC.

## numbers: Number systems

Classify each of $-7$, $3/8$, $\sqrt{49}$, and $\sqrt{5}$ as rational or irrational. Identify which are integers.

A rational number can be written as a quotient of integers. The numbers $-7$, $3/8$, and $\sqrt{49}=7$ are rational; $-7$ and $7$ are also integers. Since 5 is not a perfect square, $\sqrt5$ is irrational.

## numbers: Interval notation

Express $\{x\in\mathbb R:-4<x\le2\}$ in interval notation.

The strict lower bound excludes $-4$, while the inclusive upper bound includes $2$. Use a parenthesis on the left and a bracket on the right: $(-4,2]$.

## numbers: Combining intervals

Find the intersection and union of $(-3,1]$ and $[0,4)$.

The intersection contains only the shared points, from 0 through 1 inclusive: $[0,1]$. The intervals overlap, so their union spans both outer endpoints without a gap. Neither outer endpoint is included, giving $(-3,4)$.

## numbers: Absolute values

Simplify $|{-6}|-|2-7|$.

Evaluate the expression inside each absolute value first. Since $2-7=-5$, the difference of magnitudes is $6-5=1$.

## algebra: Exponent laws

Simplify $x^3x^{-5}$ for $x\ne0$.

Combine powers with the same base by adding their exponents: $x^3x^{-5}=x^{3-5}=x^{-2}=1/x^2$. The original negative power requires $x\ne0$.

## algebra: Principal square root

Simplify $\sqrt{16x^2}$ for real $x$.

Separate the nonnegative factors: $\sqrt{16x^2}=4\sqrt{x^2}=4|x|$. The absolute value is necessary because the principal square root cannot be negative.

## algebra: Common denominators

Add $2/x+3/(x+1)$ and state the restrictions.

Use the common denominator $x(x+1)$, excluding $x=0,-1$ from the original fractions. The numerator becomes $2(x+1)+3x=5x+2$, giving $(5x+2)/(x(x+1))$.

## algebra: Cancellation and domain

Simplify $(x^2-4)/(x^2+5x+6)$, preserving its domain.

Factor the numerator as $(x-2)(x+2)$ and denominator as $(x+2)(x+3)$. Cancel the common factor to obtain $(x-2)/(x+3)$, but retain both original exclusions $x\ne-2,-3$.

## algebra: Rationalization

Rationalize $1/(\sqrt7-2)$.

Multiply numerator and denominator by the conjugate $\sqrt7+2$. The denominator becomes $7-4=3$, leaving $(\sqrt7+2)/3$.

## analytic-geometry: Distance and midpoint

Find the distance and midpoint between $(-3,2)$ and $(5,8)$.

The coordinate differences are $8$ and $6$. By the Pythagorean theorem, the distance is $\sqrt{8^2+6^2}=10$. Average the corresponding coordinates to obtain the midpoint

$$
((-3+5)/2,(2+8)/2)=(1,5).
$$

## analytic-geometry: Line through two points

Find the equation of the line through $(2,-1)$ and $(6,7)$.

The slope is $(7-(-1))/(6-2)=2$. Substitute the first point into point-slope form: $y+1=2(x-2)$, or $y=2x-5$.

## analytic-geometry: Perpendicular line

Find a line perpendicular to $y=-3x+2$ through $(4,0)$.

The original slope is $-3$, so its negative reciprocal is $1/3$. Using the point $(4,0)$ gives $y=(x-4)/3$.

## analytic-geometry: Parallel line

Determine the slope of $2x-5y+7=0$. Give the equation of the parallel line through the origin.

Solve for $y$ to obtain $y=(2/5)x+7/5$, so the slope is $2/5$. A parallel line has the same slope; passing through the origin sets its intercept to zero. Thus $y=2x/5$, or $2x-5y=0$.

## analytic-geometry: Circle through a point

Write the equation of the circle centered at $(2,-3)$ passing through $(5,1)$.

The radius is the distance from the center to the given point. Its square is $(5-2)^2+(1+3)^2=25$. Substitute the center and squared radius into standard form: $(x-2)^2+(y+3)^2=25$.

## analytic-geometry: Ellipse parameters

An ellipse has $a=10$, $b=8$ and horizontal major axis centered at the origin. Find its foci, eccentricity, and area.

Use $c^2=a^2-b^2=100-64=36$, so $c=6$. The horizontal major axis places the foci at $(\pm6,0)$. The eccentricity is $c/a=0.6$ and the area is $\pi ab=80\pi$.

## analytic-geometry: Vertical ellipse

Find the semiaxes and foci of $x^2/9+y^2/25=1$.

The larger denominator is under $y^2$, so the major semiaxis is $5$ vertically and the minor semiaxis is $3$ horizontally. The focal distance is $c=\sqrt{25-9}=4$, giving foci $(0,\pm4)$.

## analytic-geometry: Degenerate conic

Classify $x^2-y^2=0$ and explain why it is not a nondegenerate hyperbola.

Factor the difference of squares: $(x-y)(x+y)=0$. Thus $y=x$ or $y=-x$. These intersecting lines form a degenerate conic, rather than two separated hyperbola branches.

## approximations: Relative error

An exact value is $50\,\mathrm m$ and its approximation is $49\,\mathrm m$. Find absolute and percent error.

The absolute difference is $1\,\mathrm m$. Dividing by $50\,\mathrm m$ gives $0.02$, or $2\%$.

## approximations: Square root

Approximate $\sqrt{1.06}$ using the small-parameter formula.

With $\epsilon=0.06$, use $1+\epsilon/2=1.03$. The exact value is approximately $1.02956$.

## complex-numbers: Addition

Simplify $(2+3i)+(4-5i)$.

Add the real parts and imaginary parts separately: $(2+4)+(3-5)i=6-2i$.

## complex-numbers: Multiplication

Find $(2+3i)(4-5i)$.

Distribute the factors and use $i^2=-1$: $8-10i+12i-15i^2=23+2i$.

## complex-numbers: Conjugate and magnitude

Find $\bar z$ and $|z|$ for $z=-5+12i$.

Conjugation reverses the sign of the imaginary part, so $\bar z=-5-12i$. The magnitude is the distance from the origin: $|z|=\sqrt{25+144}=13$.

## complex-numbers: Cartesian form

Write $2e^{-i\pi/3}$ in Cartesian form.

Apply Euler’s formula:

$$
\begin{aligned}
2e^{-i\pi/3} &= 2[\cos(-\pi/3)+i\sin(-\pi/3)]\\
             &= 1-i\sqrt3.
\end{aligned}
$$

## complex-numbers: Euler identity

Evaluate $e^{i\pi}+1$.

Euler’s formula gives $e^{i\pi}=\cos\pi+i\sin\pi=-1$. Adding one gives zero.

## complex-numbers: De Moivre’s formula

Find $(1+i)^4$ using De Moivre's formula.

Write $1+i=\sqrt2 e^{i\pi/4}$. Raising to the fourth power raises the magnitude to the fourth power and multiplies the argument by four: $(\sqrt2)^4 e^{i\pi}=-4$.

## complex-numbers: Multiplication in Euler form

Find $e^{i\pi/6}e^{i2\pi/3}$ in Cartesian form.

Multiply by adding the arguments: $e^{i(\pi/6+2\pi/3)}=e^{i5\pi/6}$. Euler’s formula gives $-\sqrt3/2+i/2$.

## complex-numbers: Phasor cancellation

Two equal-magnitude phasors have phases $0$ and $\pi$. Find their sum.

Let the common magnitude be $A$. The sum is $A(1+e^{i\pi})=A(1-1)=0$. The phasors point in opposite directions and cancel.

## coordinate-systems: Spatial distance

Find the distance between $(1,2,-1)$ and $(4,6,11)$.

Subtract corresponding coordinates to obtain the displacement $(3,4,12)$. Its length is $\sqrt{3^2+4^2+12^2}=13$.

## coordinate-systems: Polar to Cartesian

Convert $(\rho,\phi)=(4,\pi/6)$ to Cartesian coordinates.

Project the radius onto the Cartesian axes: $x=4\cos(\pi/6)=2\sqrt3$ and $y=4\sin(\pi/6)=2$. Thus the point is $(2\sqrt3,2)$.

## coordinate-systems: Azimuths of a line

Find both polar azimuths describing nonzero points of $y=-x$.

The line has slope $-1$ and passes through quadrants II and IV. Its reference angle is $\pi/4$, so the two opposite directions in the chosen range are $3\pi/4$ and $7\pi/4$.

## coordinate-systems: Cylindrical to Cartesian

Convert $(\rho,\phi,z)=(5,\pi,12)$ to Cartesian coordinates and find $r$.

Use $x=5\cos\pi=-5$ and $y=5\sin\pi=0$, leaving $z=12$ unchanged. The Cartesian point is $(-5,0,12)$ and its distance from the origin is $r=\sqrt{5^2+12^2}=13$.

## coordinate-systems: Distance to an axis

A wire coincides with the $z$-axis. Find the perpendicular distance from $(6,8,-24)\,\mathrm{cm}$.

The nearest point on the wire has the same $z$ coordinate as the given point. Only the horizontal displacement contributes, so the perpendicular distance is $\rho=\sqrt{6^2+8^2}\,\mathrm{cm}=10\,\mathrm{cm}$.

## coordinate-systems: Polar axis

Find the spherical coordinates of $(0,0,-7)$, identifying undefined angles.

The distance from the origin is $r=7$. The point lies on the negative $z$-axis, so $\theta=\pi$. Its planar radius is zero, so the azimuth is undefined.

## cumulative-practice: Displacement and direction

A displacement is $(-3,4)\,\mathrm m$. Find its length and azimuth in $[0,2\pi)$.

The length is $\sqrt{9+16}=5\,\mathrm m$. The point is in quadrant II, so

$$
\phi=\pi-\tan^{-1}(4/3)\approx2.214\,\mathrm{rad}.
$$

## cumulative-practice: Decay model

A quantity follows $N=N_0e^{-kt}$ and halves in $4\,\mathrm s$. Find $k$ and the fraction remaining at $12\,\mathrm s$.

Taking logarithms gives $k=\ln2/(4\,\mathrm s)$. Three half-lives elapse, leaving $(1/2)^3=1/8$.

## cumulative-practice: Complex rotation

Multiply $3+4i$ by $i$ and find the resulting modulus and principal argument.

Distribute using $i^2=-1$: $-4+3i$. Its modulus is $5$ and its quadrant-II argument is $\pi-\tan^{-1}(3/4)$.

## dimensional-analysis: Momentum

Find the dimensions and SI units of momentum $p=mv$.

Multiply mass by velocity: $[p]=MLT^{-1}$. The SI unit is $\mathrm{kg\,m/s}$.

## dimensional-analysis: Exponential argument

For $A=A_0e^{-bt^2}$, find the dimensions of $b$.

The exponent must be dimensionless, so $[b]T^2=1$. Therefore $[b]=T^{-2}$.

## equations: Linear equation

Solve $5x-7=2x+8$.

Subtract $2x$ from both sides and add 7 to obtain $3x=15$. Dividing by 3 gives $x=5$.

## equations: Factoring

Solve $x^2-4x-5=0$.

Find two numbers with product $-5$ and sum $-4$: $-5$ and $1$. Factor as $(x-5)(x+1)=0$. The zero-product property gives $x=5$ or $x=-1$.

## equations: Discriminant

Solve $2x^2+4x+3=0$ over the real numbers.

Compute the discriminant: $D=4^2-4(2)(3)=-8$. Since it is negative, the quadratic has no real roots.

## equations: Reversing inequalities

Solve $-3x+6>12$.

Subtract 6 to obtain $-3x>6$. Dividing by $-3$ reverses the inequality, giving $x<-2$.

## equations: Polynomial inequality

Solve $(x-3)(x+2)\le0$.

The factors vanish at $-2$ and $3$. Their product is negative between these roots and positive outside. Include both roots because equality is allowed: $[-2,3]$.

## exponentials-logarithms: Negative fractional exponents

Express $8^{-2/3}$ exactly.

The denominator of the exponent indicates a cube root, and the negative sign indicates a reciprocal. Since $\sqrt[3]{8}=2$, we obtain $8^{-2/3}=1/2^2=1/4$.

## exponentials-logarithms: Exponential simplification

Simplify $e^{3x}e^{-x}/e^{x+2}$.

When multiplying powers with the same base, add their exponents; when dividing, subtract the denominator exponent. Thus

$$
e^{3x}e^{-x}/e^{x+2}=e^{3x-x-(x+2)}=e^{x-2}.
$$

## exponentials-logarithms: Logarithmic domain

Find the real domain of $\ln(9-x^2)$.

A real logarithm requires a strictly positive argument. Therefore $9-x^2>0$, or $x^2<9$. This is equivalent to $-3<x<3$, giving the domain $(-3,3)$. The endpoints are excluded because the logarithm of zero is undefined.

## exponentials-logarithms: Change of base

Express $\log_5 11$ using natural logarithms.

Use the change-of-base formula with the natural logarithm. Dividing the natural logarithm of the argument by that of the original base gives $\log_5 11=\ln11/\ln5$.

## exponentials-logarithms: Exponential equation with base 2

Solve $2^{x+2}=32$.

Write $32=2^5$. Because the exponential function with base 2 is one-to-one, equate the exponents: $x+2=5$. Subtracting 2 gives $x=3$.

## exponentials-logarithms: Natural exponential equation

Solve $e^{2x}=9$.

Take the natural logarithm of both positive sides to obtain $2x=\ln9$. Divide by 2 and use $9=3^2$ to find $x=(\ln9)/2=\ln3$.

## exponentials-logarithms: Radioactive half-life

An isotope has half-life $6\,\mathrm h$. What fraction remains after $15\,\mathrm h$?

Divide the elapsed time by the half-life to obtain $15/6=2.5$ half-lives. The remaining fraction is $2^{-5/2}\approx0.177$.

## functions: Zeros of a denominator

Find the domain of $f(x)=1/(x^2-16)$.

Factor the denominator as $(x-4)(x+4)$. Either factor can make the quotient undefined, so remove both roots. The domain is $\mathbb R\setminus\{-4,4\}$.

## functions: Order of operations

If $f(x)=2x+1$ and $g(x)=x^2$, compute both compositions.

For $f\circ g$, square first and then double and add one, giving $2x^2+1$. For $g\circ f$, the entire output of $f$ gets squared. This gives $(2x+1)^2=4x^2+4x+1$.

## functions: Domain of a composition

For $f(x)=1/x$ and $g(x)=x-3$, determine the domain of $f\circ g$.

The inner function accepts every real input. Its output becomes the denominator in $f(g(x))=1/(x-3)$. Exclude the input that makes $x-3=0$, leaving $(-\infty,3)\cup(3,\infty)$.

## functions: Locating a vertex

Describe the transformations and vertex of $y=2(x+3)^2-1$.

The square is smallest when $x+3=0$. The graph of $x^2$ shifts left three units, stretches vertically by a factor of two and moves down one unit. Its vertex is $(-3,-1)$.

## functions: Testing symmetry

Determine whether $x^4-3x^2$, $x^5+x$, and $x^2+x$ are even, odd, or neither.

Replace $x$ by $-x$. The even powers in the first polynomial leave it unchanged, so it is even. Both terms in the second reverse sign, so it is odd. The third becomes $x^2-x$, which is neither the original nor its negative.

## mathematical-modeling: Constant velocity

A cart starts at $x_0=2\,\mathrm m$ and travels at $3\,\mathrm{m/s}$. Write its position model and find its position at $t=4\,\mathrm s$.

With constant velocity, add the displacement $vt$ to the initial position: $x(t)=2\,\mathrm m+(3\,\mathrm{m/s})t$. At four seconds the position is $14\,\mathrm m$.

## mathematical-modeling: Inverse-square scaling

An irradiance is $80\,\mathrm{W/m^2}$ at distance $r$. Find it at $3r$ under the point-source model.

The distance factor is three, so the irradiance factor is $3^{-2}=1/9$. The result is $80/9\,\mathrm{W/m^2}$.

## polynomials-rationals: Degree and leading coefficient

Identify the degree and leading coefficient of $-3x^4+2x^2-x+7$.

The largest exponent with a nonzero coefficient is 4. Its coefficient is $-3$, so the degree is 4 and the leading coefficient is $-3$.

## polynomials-rationals: Roots and multiplicities

Find the roots and multiplicities of $P(x)=x(x-2)^3(x+1)^2$.

Set each factor equal to zero and read its exponent to determine multiplicity. The roots are $0$ (one), $2$ (three), and $-1$ (two). The graph crosses at the first two roots and touches at the third.

## polynomials-rationals: End behavior

Determine both end directions for $2x^5-4x^2$.

The leading term $2x^5$ dominates for large $|x|$. Its odd degree and positive coefficient imply that the left end falls and the right end rises.

## polynomials-rationals: Domain and intercepts

Find the domain and intercepts of $(x-4)/(x+3)$.

The denominator vanishes at $-3$, so the domain is $\mathbb R\setminus\{-3\}$. Set the numerator to zero for the horizontal intercept $(4,0)$. Substitute $x=0$ for the vertical intercept $(0,-4/3)$.

## sums-products: Expanding a finite sum

Expand and evaluate $\sum_{k=3}^6(k-1)$.

Substitute each integer index from $3$ through $6$ into $k-1$. The four terms are $2+3+4+5=14$.

## sums-products: Linearity of summation

Evaluate $\sum_{k=1}^{10}(3k+2)$.

Use linearity to separate the variable and constant terms: $3\sum_{k=1}^{10}k+2(10)$. The sum of the first ten integers is $10(11)/2=55$, so the result is $3(55)+20=185$.

## sums-products: Sums of squares and cubes

Evaluate $\sum_{k=1}^5 k^2$ and $\sum_{k=1}^4 k^3$.

Apply the finite power-sum formulas. The sum of squares is $5(6)(11)/6=55$, and the sum of cubes is $[4(5)/2]^2=100$.

## sums-products: Reindexing a sum

Reindex $\sum_{k=2}^7 k^2$ so the new index begins at zero.

Set $j=k-2$, so $k=j+2$. The original endpoints $2$ and $7$ become $0$ and $5$. The equivalent sum is $\sum_{j=0}^5(j+2)^2$.

## sums-products: Exact geometric sum

Evaluate $\sum_{k=0}^7(1/3)^k$ exactly.

There are eight terms with first term $1$ and ratio $1/3$. The geometric-sum formula gives

$$
(1-3^{-8})/(1-1/3)=3280/2187.
$$

## sums-products: Unit common ratio

Evaluate a geometric sum with first term $5$, ratio $1$, and $12$ terms.

When the common ratio is one, every term equals the first term. Add twelve copies of $5$ to obtain $12(5)=60$. The usual geometric-sum quotient is undefined at ratio one.

## sums-products: Products and factorials

Evaluate $\prod_{k=2}^5 k$ and $6!$.

Expand the product over the integers from $2$ through $5$: $2\cdot3\cdot4\cdot5=120$. By definition, $6!=1\cdot2\cdot3\cdot4\cdot5\cdot6=720$.

## sums-products: Binomial coefficients

Find $\binom{7}{2}$ and the coefficient of $x^3$ in $(1+x)^5$.

Use the factorial definition to obtain $\binom{7}{2}=7\cdot6/2=21$. In the binomial expansion of $(1+x)^5$, the coefficient of $x^3$ is $\binom{5}{3}=5!/(3!2!)=10$.

## trigonometric-applications: Force components

A $16\,\mathrm N$ force points $210^\circ$ counterclockwise from positive $x$. Find its components.

The force points into quadrant III with reference angle $30^\circ$, so both components are negative. Multiply the magnitude by $(-\sqrt3/2,-1/2)$ to get $(F_x,F_y)=(-8\sqrt3,-8)\,\mathrm N$.

## trigonometric-applications: A bearing from north

A ship travels $10\,\mathrm{km}$ at bearing $30^\circ$ east of north. Find the east and north components.

The angle starts at the north axis, so north is the adjacent leg. East is $(10\,\mathrm{km})\sin30^\circ=5\,\mathrm{km}$ and north is $(10\,\mathrm{km})\cos30^\circ=5\sqrt3\,\mathrm{km}$.

## trigonometric-applications: Height and area

A triangle has sides $b=6$, $c=10$ and included angle $A=30^\circ$. Find its area.

Choose $c=10$ as the base. The perpendicular height is $b\sin A=6/2=3$. Half the base times the height gives $15$ square units.

## trigonometric-applications: Turning the point

Rotate $(2,-1)$ actively through $\pi/2$. Find the new coordinates in the original axes.

A counterclockwise quarter turn sends the positive horizontal direction up and the positive vertical direction left. Thus $(x,y)$ becomes $(-y,x)$, taking $(2,-1)$ to $(1,2)$.

## trigonometric-applications: Turning the axes

Instead rotate the axes through $\pi/2$, holding $(2,-1)$ fixed. Find the new coordinates.

The new horizontal axis points up, and the new vertical axis points left. Project the fixed point onto these axes to obtain $(y,-x)=(-1,-2)$. This reverses the sign of the angle used for the active rotation.

## trigonometric-applications: Equal ranges

An ideal projectile with speed $v_0$ launches at $20^\circ$. What other angle in $(0,90^\circ)$ gives the same range?

Assuming negligible drag and equal launch and landing heights, the range is proportional to $\sin(2\theta)$. The supplementary angle to $40^\circ$ is $140^\circ$ and has the same sine. Divide by two to obtain $70^\circ$.

## trigonometric-applications: Partial cancellation

Two equal-amplitude sinusoids have phase difference $2\pi/3$. What is the resultant amplitude in terms of the individual amplitude $A>0$?

Two equal contributions combine with amplitude $2A|\cos(\Delta\phi/2)|$. The half-difference is $\pi/3$, so the resultant amplitude is $2A(1/2)=A$.

## trigonometric-applications: Effective current

A sinusoidal current has peak magnitude $6\,\mathrm A$. What is its RMS value?

Over a cycle the mean of the squared sine is $1/2$. The mean square current is therefore $36\,\mathrm{A^2}/2=18\,\mathrm{A^2}$. Taking its positive square root gives $3\sqrt2\,\mathrm A$.

## trigonometric-functions: Changing angular units

Convert $225^\circ$ to radians and $-2\pi/3$ to degrees.

A half turn measures both $\pi$ radians and $180^\circ$. Multiply $225$ by $\pi/180$ to get $5\pi/4$ radians. For the reverse conversion, $(-2\pi/3)(180^\circ/\pi)=-120^\circ$. The negative sign preserves the sense of rotation.

## trigonometric-functions: A circular sector

Find the arc length and sector area for $r=2\,\mathrm m$, $\theta=\pi/3$.

The sector occupies $(\pi/3)/(2\pi)=1/6$ of the disk. Take one sixth of $2\pi r$ for the arc, $2\pi/3\,\mathrm m$, and one sixth of $\pi r^2$ for the area, $2\pi/3\,\mathrm{m^2}$. The units distinguish the two results.

## trigonometric-functions: Reference angles

Evaluate $\sin(7\pi/6)$, $\cos(7\pi/6)$, and $\tan(7\pi/6)$ exactly.

The angle is $\pi+\pi/6$, in quadrant III. Both projections reverse sign relative to $\pi/6$, giving sine $-1/2$ and cosine $-\sqrt3/2$. Their ratio gives tangent $1/\sqrt3$.

## trigonometric-functions: Reciprocal functions

Find $\sec(3\pi/4)$ and $\csc(3\pi/4)$.

At $3\pi/4$ the unit circle point is $(-\sqrt2/2,\sqrt2/2)$. Invert the horizontal coordinate for $\sec(3\pi/4)=-\sqrt2$ and the vertical one for $\csc(3\pi/4)=\sqrt2$.

## trigonometric-functions: Poles of cotangent

At which angles in $[0,2\pi)$ is $\cot\theta$ undefined?

Write $\cot\theta=\cos\theta/\sin\theta$. Its denominator vanishes on the horizontal axis, at $0$ and $\pi$ in this interval. The right endpoint $2\pi$ is excluded.

## trigonometric-functions: Returning to the principal interval

Evaluate $\tan^{-1}(\tan(3\pi/4))$.

Tangent repeats every $\pi$. Subtract $\pi$ from $3\pi/4$ to obtain $-\pi/4$, which lies in the range of arctangent and has the same tangent. The result is $-\pi/4$.

## trigonometric-functions: Counting zeros

Solve $\cos(2\theta)=0$ for $0\le\theta<2\pi$.

As $\theta$ covers one turn, $2\theta$ covers two. Solve $2\theta=\pi/2+n\pi$ and keep $n=0,1,2,3$. This gives $\pi/4$, $3\pi/4$, $5\pi/4$ and $7\pi/4$.

## trigonometric-identities: Keeping the original domain

Simplify $\sin\theta\csc\theta$ and state its domain.

Replace cosecant by $1/\sin\theta$. The factors cancel to give $1$ wherever the original expression exists. At $\theta=n\pi$ the reciprocal is undefined, so these angles remain excluded for every integer $n$.

## trigonometric-identities: Reversing an angle

Simplify $\cos(-\theta)\sin(-\theta)$.

Cosine is even and sine is odd, so only the sine changes sign. The product becomes $-\cos\theta\sin\theta=-\tfrac12\sin(2\theta)$ by the double-angle identity.

## trigonometric-identities: Reflection and rotation

Evaluate $\sin(\pi-\pi/6)$ and $\cos(\pi+\pi/3)$.

Reflection across the vertical axis preserves height, so $\sin(\pi-\pi/6)=\sin(\pi/6)=1/2$. A half turn reverses the horizontal coordinate, giving

$$
\cos(\pi+\pi/3)=-\cos(\pi/3)=-1/2.
$$

## trigonometric-identities: A complementary angle

Write $\sec(\pi/2-\theta)$ as a single function of $\theta$.

Express secant as a reciprocal. The cofunction identity gives $\cos(\pi/2-\theta)=\sin\theta$, so the result is $1/\sin\theta=\csc\theta$ wherever $\sin\theta\ne0$.

## trigonometric-identities: A difference of familiar angles

Find $\cos(15^\circ)$ exactly.

Write $15^\circ=45^\circ-30^\circ$. The cosine difference rule adds the two products, giving

$$
(\sqrt2/2)(\sqrt3/2)+(\sqrt2/2)(1/2)=(\sqrt6+\sqrt2)/4.
$$

## trigonometric-identities: A tangent sum

Use the sum identity to find $\tan(75^\circ)$ exactly.

Use $75^\circ=45^\circ+30^\circ$. Substituting the two tangents gives $(1+1/\sqrt3)/(1-1/\sqrt3)$. Multiply top and bottom by $\sqrt3$, then rationalize $(\sqrt3+1)/(\sqrt3-1)$ to obtain $2+\sqrt3$.

## trigonometric-identities: Doubling the entire phase

Reduce $\sin^2(3x)$ to a constant and a single cosine.

Use $\sin^2 u=(1-\cos 2u)/2$ with $u=3x$. Doubling the argument gives $6x$, so the result is $(1-\cos 6x)/2$.

## trigonometric-identities: Two frequencies from a product

Express $6\cos(4t)\cos(7t)$ as a sum.

The product of cosines gives half the sum of cosines at the difference and sum of the arguments. Because cosine is even, $\cos(-3t)=\cos(3t)$. The result is $3\cos(3t)+3\cos(11t)$.

## trigonometric-identities: Factoring a sine difference

Express $\sin(8x)-\sin(2x)$ as a product.

The half-sum is $5x$ and the half-difference is $3x$. For a sine difference, put the half-sum in cosine and the half-difference in sine. This gives $2\cos(5x)\sin(3x)$.

## trigonometric-identities: Factoring a cosine difference

Express $\cos(9x)-\cos(3x)$ as a product.

The half-sum and half-difference are $6x$ and $3x$. Subtracting the cosine addition formulas leaves the negative sine product $-2\sin(6x)\sin(3x)$.

## trigonometric-identities: Isolating a cubic power

Rewrite $\cos^3x$ as a sum of cosines of multiple angles.

Start with $\cos3x=4\cos^3x-3\cos x$. Add $3\cos x$ to both sides and divide by four to obtain $\cos^3x=(3\cos x+\cos3x)/4$.

## trigonometric-identities: Rational forms

If $u=\tan(\theta/2)=2$, find $\sin\theta$ and $\cos\theta$.

Both fractions have denominator $1+u^2=5$. The sine numerator is $2u=4$ and the cosine numerator is $1-u^2=-3$. Thus $\sin\theta=4/5$ and $\cos\theta=-3/5$.

## vectors: Magnitude and unit vector

Find the magnitude and unit vector of $(2,-3,6)$.

Square and sum the components to find $|\mathbf A|=\sqrt{4+9+36}=7$. Divide each component by this magnitude to obtain the unit vector $(2,-3,6)/7$.

## vectors: Displacement

Find displacement from $(1,2,3)$ to $(-2,4,7)$.

Subtract the initial position from the final position component by component:

$$
(-2-1,4-2,7-3)=(-3,2,4).
$$

## vectors: Vector arithmetic

With $\mathbf A=(2,1,-3)$ and $\mathbf B=(-1,4,2)$ find $\mathbf A+\mathbf B$ and $2\mathbf A-\mathbf B$.

Add corresponding components to obtain $\mathbf A+\mathbf B=(1,5,-1)$. First double each component of $\mathbf A$, then subtract $\mathbf B$ to get $2\mathbf A-\mathbf B=(5,-2,-8)$.

## vectors: Force components

Resolve a force of $12\,\mathrm N$ at $150^\circ$ from positive $x$.

Use $F_x=12\cos150^\circ$ and $F_y=12\sin150^\circ$, in newtons. The angle is in quadrant II, so the horizontal component is negative and the vertical component positive: $(-6\sqrt3,6)\,\mathrm N$.

## vectors: Dot product

Find the dot product of $(2,1,-3)$ and $(-1,4,2)$.

Multiply corresponding components and add the products: $2(-1)+1(4)+(-3)(2)=-4$. The result is a scalar.

## vectors: Angle between vectors

Find the angle between $(1,1,0)$ and $(1,0,1)$.

The dot product is $1$ and both magnitudes are $\sqrt2$. Thus $\cos\gamma=1/(\sqrt2\sqrt2)=1/2$, giving $\gamma=60^\circ$.

## vectors: Work

A force $(5,-2,0)\,\mathrm N$ acts through $(2,3,0)\,\mathrm m$. Find the work.

Work is the dot product of force and displacement: $W=5(2)+(-2)(3)+0=4\,\mathrm J$. The negative contribution from the second component reduces the total.

## vectors: Triangle area

Find the triangle area spanned by $(3,0,0)$ and $(0,4,0)$.

The cross product is $(0,0,12)$, whose magnitude is the parallelogram area. The triangle occupies half that area, so its area is $6$ square units.

## vectors: Basis-vector cross product

Find $\hat{\mathbf z}\times\hat{\mathbf y}$.

The cyclic identity is $\hat{\mathbf y}\times\hat{\mathbf z}=\hat{\mathbf x}$. Reversing the factors reverses the sign, giving $-\hat{\mathbf x}$.
