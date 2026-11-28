# Advanced Complex Analysis

Course Notes — Harvard University — Math 213a 

C. McMullen 

December 4, 2017 

## Contents

1 Basic complex analysis . . . . . . . . . . . . . . . . . . 2
2 The simply-connected Riemann surfaces . . . . . . . . . . . . . 39
3 Entire and meromorphic functions . . . . . . . . . . . . 59
4 Conformal mapping . . . . . . . . . . . . . . 81
5 Elliptic functions and elliptic curves . . . . . . . . . . . 108 

## Forward

Complex analysis is a nexus for many mathematical fields, including: 

1. Algebra (theory of fields and equations); 

2. Algebraic geometry and complex manifolds; 

3. Geometry (Platonic solids; flat tori; hyperbolic manifolds of dimensions two and three); 

4. Lie groups, discrete subgroups and homogeneous spaces $( \mathrm { e . g . \mathbb { H } / S L _ { 2 } ( \mathbb { Z } ) }$ ; 

5. Dynamics (iterated rational maps); 

6. Number theory and automorphic forms (elliptic functions, zeta functions); 

7. Theory of Riemann surfaces (Teichm¨uller theory, curves and their Jacobians); 

8. Several complex variables and complex manifolds; 

9. Real analysis and PDE (harmonic functions, elliptic equations and distributions). 

This course covers some basic material on both the geometric and analytic aspects of complex analysis in one variable. 

Prerequisites: Background in real analysis and basic diferential topology (such as covering spaces and diferential forms), and a first course in complex analysis. 

## Exercises

(These exercises are review.) 

1. Let $T \subset \mathbb { R } ^ { 3 }$ be the spherical triangle defined by $x ^ { 2 } + y ^ { 2 } + z ^ { 2 } = 1$ and $x , y , z \geq 0$ . Let $\alpha = z$ dx dz. 

(a) Find a smooth 1-form $\beta$ on $\mathbb { R } ^ { 3 }$ such that $\alpha = d \beta$ 

(b) Define consistent orientations for T and $\partial T$ 

(c) Using your choices in (ii), compute $\textstyle \int _ { T } \alpha$ and $\int _ { \partial T } \beta$ directly, and check that they agree. (Why should they agree?) 

2. Let $f ( z ) = ( a z + b ) / ( c z + d )$ be a M¨obius transformation. Show the number of rational maps $g : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ such that 

$$
g (g (g (g (g (z)))))) = f (z)
$$

is 1, 5 or ∞. Explain how to determine which alternative holds for a given $f .$ . 

3. Let $\sum a _ { n } z ^ { n }$ be the Taylor series for tanh(z) at $z = 0$ 

(a) What is the radius of convergence of this power series? 

(b) Show that $a _ { 5 } = 2 / 1 5$ 

(c) Give an explicit value of N such that tanh(1) and $\textstyle \sum _ { 0 } ^ { N } a _ { n }$ agree to 1000 decimal places. Justify your answer. 

4. Let $f : U \to V$ be a proper local homeomorphism between a pair of open sets $U , V \subset \mathbb { C }$ . Prove that $f$ is a covering map. (Here proper means that $f ^ { - 1 } ( K )$ is compact whenever $K \subset V$ is compact.) 

5. Let $f : \mathbb { C } \to \mathbb { C }$ be given by a polynomial of degree 2 or more. Let 

$$
V _ {1} = \{f (z): f ^ {\prime} (z) = 0 \} \subset \mathbb {C}
$$

be the set of critical values of $f ,$ , let $V _ { 0 } = f ^ { - 1 } ( V _ { 1 } )$ , and let $U _ { i } = \mathbb { C } - V _ { i }$ for $i = 0 , 1$ . Prove that $f : U _ { 0 } \to U _ { 1 }$ is a covering map. 

6. Give an example where $U _ { 0 } / U _ { 1 }$ is a normal (or Galois) covering, i.e. where $f _ { * } \bigl ( \pi _ { 1 } ( U _ { 0 } ) \bigr )$ is a normal subgroup of $\pi _ { 1 } ( U _ { 1 } )$ 

## 1 Basic complex analysis

We begin with an overview of basic facts about the complex plane and analytic functions. 

Some notation. The complex numbers will be denoted C. We let ∆, H and $\widehat { \mathbb { C } }$ denote the unit disk $| z | < 1$ , the upper half plane $\operatorname { I m } ( z ) > 0$ , and the Riemann sphere $\mathbb { C } \cup \{ \infty \}$ . We write $S ^ { 1 } ( r )$ for the circle $| z | = r ,$ , and $S ^ { 1 }$ for the unit circle, each oriented counter-clockwise. We also set $\Delta ^ { * } = \Delta - \{ 0 \}$ and $\mathbb { C } ^ { * } = \mathbb { C } - \{ 0 \}$ 

## 1.1 Algebraic and analytic functions

The complex numbers are formally defined as the field $\mathbb { C } = \mathbb { R } [ i ]$ , where $i ^ { 2 } = - 1$ . They are represented in the Euclidean plane by $z = ( x , y ) = x + i y$ There are two square-roots of −1 in $\mathbb { C } ;$ the number i is the one with positive imaginary part. 

An important role is played by the Galois involution $z \mapsto { \overline { { z } } }$ . We define $| z | ^ { 2 } = { \bar { N ( z ) } } = z { \overline { { z } } } = x ^ { 2 } + y ^ { 2 }$ . (Compare the case of a real quadratic field, where $N ( a + b { \sqrt { d } } ) = a ^ { 2 } - d b ^ { 2 }$ gives an indefinite form.) Compatibility of $| z |$ with the Euclidean metric justifies the identification of C and $\mathbb { R } ^ { 2 }$ . We also see that z is a field: $1 / z = \overline { { z } } / | z |^2\quad(z\ne0)$ 

It is also convenient to describe complex numbers by polar coordinates 

$$
z = [ r, \theta ] = r (\cos \theta + i \sin \theta).
$$

Here $r = | \boldsymbol { z } |$ and $\theta = \arg z \in \mathbb { R } / 2 \pi \mathbb { Z }$ . (The multivaluedness of arg z requires care but is also the ultimate source of powerful results such as Cauchy’s integral formula.) We then have 

$$
[ r _ {1}, \theta_ {1} ] [ r _ {2}, \theta_ {2} ] = [ r _ {1} r _ {2}, \theta_ {1} + \theta_ {2} ].
$$

In particular, the linear maps $f ( z ) = a z + b , a \neq 0$ , of C to itself, preserve angles and orientations. 

This formula should be proved geometrically: in fact, it is a consequence of the formula $| a b | = | a | | b |$ and properties of similar triangles. It can then be used to derive the addition formulas for sine and cosine (in Ahflors the reverse logic is applied). 

Algebraic closure. A critical feature of the complex numbers is that they are algebraically closed; every nonconstant polynomial has a root. (A proof will be reviewed below). 

Classically, the complex numbers were introducing in the course of solving real cubic equations. Staring with $x ^ { 3 } + a x + b = 0$ one can make a Tschirnhaus transformation so $a = 0$ . This is done by introducing a new variable $y = c x ^ { 2 } +$ d such that $\begin{array} { r } { \sum y _ { i } = \sum y _ { i } ^ { 2 } = 0 ; } \end{array}$ even when a and b are real, it may be necessary to choose c complex (the discriminant of the equation for $c$ is $2 7 b ^ { 2 } + 4 a ^ { 3 } . )$ It is negative when the cubic has only one real root; this can be checked by looking at the product of the values of the cubic at its max and min. 

Analytic functions. Let U be an open set in $\mathbb { C }$ and $f : U \to \mathbb { C } \mathrm { ~ a ~ }$ function. We say f is analytic if 

$$
f ^ {\prime} (z) = \lim _ {t \to 0} \frac {f (z + t) - f (z)}{t}
$$

exists for all $z \in U$ . It is crucial here that t approaches zero through arbitrary values in $\mathbb { C } .$ Remarkably, this condition implies that $f$ is a smooth $( C ^ { \infty } )$ function. For example, polynomials are analytic, as are rational functions away from their poles. 

Note that any real linear function $\phi : \mathbb { C } \to \mathbb { C }$ has the form $\phi ( v ) = a v + b { \overline { { v } } } .$ The condition of analytic says that $D f _ { z } ( v ) = f ^ { \prime } ( z ) v ;$ in other words, the $\overline { { v } }$ part is absent. 

To make this point systematically, for a general $C ^ { 1 }$ function $F : U \to \mathbb { C }$ we define 

$$
\frac {d F}{d z} = \frac {1}{2} \left(\frac {d F}{d x} + \frac {1}{i} \frac {d F}{d y}\right) \quad \text { and } \quad \frac {d F}{d \overline {{z}}} = \frac {1}{2} \left(\frac {d F}{d x} - \frac {1}{i} \frac {d F}{d y}\right).
$$

We then have 

$$
D F _ {z} (v) = \frac {d F}{d z} v + \frac {D F}{d \overline {{z}}} \overline {{v}}.
$$

We can also write complex-valued 1-form $d F$ as 

$$
d F = \partial F + \overline {{\partial}} F = \frac {d F}{d z} d z + \frac {d F}{d \overline {{z}}} d \overline {{z}}
$$

Thus $F$ is analytic if ${ \overline { { \partial } } } F = 0 ;$ these are the Cauchy-Riemann equations. 

We note that $( d / d \overline { { z } } ) \overline { { z } } ^ { n } = n \overline { { z } } ^ { n - 1 }$ ; a polynomial $p ( z , { \overline { { z } } } )$ behaves as if these variables are independent. 

Sources of analytic functions. 

1. Polynomials and rational functions. Using addition and multiplication we obtain naturally the polynomial functions $\begin{array} { r } { f ( z ) = \sum _ { 0 } ^ { n } a _ { n } z ^ { n } } \end{array}$ : $\mathbb { C } \to \mathbb { C }$ . The ring of polynomials $\mathbb { C } [ z ]$ is an integral domain and a unique factorization domain, since C is a field. Indeed, since C is algebraically closed, fact every polynomial factors into linear terms. 

It is useful to add the allowed value $\infty$ to obtain the Riemann sphere ${ \widehat { \mathbb { C } } } = \mathbb { C } \cup \{ \infty \}$ . Then rational functions (ratios $f ( z ) = p ( z ) / q ( z )$ of relatively prime polynomials, with the denominator not identically zero) determine rational maps $f : \mathbb { C } \to \mathbb { C }$ . The rational functions $\mathbb { C } ( z )$ are the same as the field of fractions for the domain $\mathbb { C } [ z ]$ . We set $f ( z ) = \infty$ if $q ( z ) = 0 ;$ these points are called the poles of $f$ . 

2. Algebraic functions. Beyond the rational and polynomial functions, the analytic functions include algebraic functions such that $f ( z ) =$ $\sqrt { z ^ { 2 } + 1 }$ . A general algebraic function $f ( z )$ satisfies $\begin{array} { r } { P ( f ) = \sum _ { 0 } ^ { N } a _ { n } ( z ) f ( z ) ^ { n } = } \end{array}$ 0 for some rational functions $a _ { n } ( z )$ ; these arise, at least formally, when 

one forms algebraic extension of $\mathbb { C } ( z )$ . Such functions are generally multivalued, so we must choose a particular branch to obtain an analytic function. 

3. Diferential equations. Analytic functions also arise when one solves diferential equations. Even equations with constant coeficients, like $y ^ { \prime \prime } + y = 0$ , can give rise to transcendental functions such as sin $( z )$ 2 $\cos ( z )$ and $e ^ { z }$ . Here are some useful facts about these familiar functions when extended to C: 

$$
\begin{array}{r c l} | \exp (z) | & = & \exp \operatorname{Re} z \\ \cos (i z) & = & \cosh (z) \\ \sin (i z) & = & i \sinh (z) \\ \cos (x + i y) & = & \cos (x) \cosh (y) - i \sin (x) \sinh (y) \\ \sin (x + i y) & = & \sin (x) \cosh (y) + i \cos (x) \sinh (y). \end{array}
$$

In particular, the apparent boundedness of sin(z) and cos $( z )$ fails badly as we move away from the real axis, while $| e ^ { z } |$ is actually very small in the halfplane Re $z \ll 0$ 

4. Integration. A special case of course is integration. While $\scriptstyle \int ( x ^ { 2 } + a x +$ $b ) ^ { - 1 / 2 }$ dx can be given explicitly in terms of trigonometric functions, already $\textstyle \int ( x ^ { 3 } + a x + b ) ^ { - 1 / 2 } d x$ leads one into elliptic functions; and higher degree polynomials lead one to hyperelliptic surfaces of higher genus. Note that the ‘periodicity’ of the function in increases from $\mathbb { Z }$ (trigonometric) to $ { \mathbb { Z } } ^ { 2 }$ (elliptic) to $H ^ { 1 } ( \Sigma _ { g } , \mathbb { Z } )$ (hyperelliptic). 

5. Power series. Analytic functions can be given concretely, locally, by power series such as $\sum a _ { n } z ^ { n }$ . Conversely, suitable coeficients determine analytic functions; for example, $\textstyle e ^ { z } = \sum z ^ { n } / n !$ 

For a more interesting example one can consider the partition function $p ( n )$ (satisfying $p ( 5 ) = 6$ because $5 = 1 + 1 + 1 + 1 + 1 = 1 + 1 + 1 + 2 =$ $1 + 1 + 2 + 2 = 1 + 4 = 5 )$ , whose generating function satsifies 

$$
\sum_ {0} ^ {\infty} p (n) z ^ {n} = \prod_ {1} ^ {\infty} (1 - z ^ {n}) ^ {- 1},
$$

for $z \in \Delta$ . We remark that $\prod ( 1 + a _ { n } )$ converges $\mathrm { i f } \sum \left| a _ { n } \right|$ converges. 

6. Riemann surfaces and automorphy. Another natural source of complex analytic functions is functions that satisfy invariant properties such as $f ( z + \lambda ) = f ( z )$ for all $\lambda \in \Lambda$ , a lattice in $\mathbb { C } ;$ or $f ( g ( z ) ) = f ( z )$ for all $g \in \Gamma \subset \mathrm { A u t } ( \mathbb { H } )$ 

The elliptic modular functions $f : \mathbb { H } \to \mathbb { C }$ with have the property that $f ( z ) = f ( z + 1 ) = f ( - 1 / z )$ , and hence $f ( ( a z + b ) / ( c z + d ) ) = f ( z )$ for all ${ \left( \begin{array} { l } { a } \end{array} \right) } \in \operatorname { S L } _ { 2 } ( \mathbb { Z } )$ 

7. Geometric function theory. A complex analytic function can be specified by a domain $U \subset \mathbb { C } ;$ we will see that for simply-connected domains (other than C itself), there is an essentially unique analytic homeomorphism $f : \Delta  U$ . When $U$ tiles H $\mathrm { o r } \ \mathbb { C } .$ this is related to automorphic functions; and when $\partial U$ consists of lines or circular arcs, one can also give a diferential equation for $f .$ 

8. Limits. We can also define analytic functions by taking limits of polynomials or other known functions. For example, consider the formula: 

$$
e ^ {z} = \lim (1 + z / n) ^ {n}.
$$

The triangle with vertices 0, 1 and $1 + i \theta / n$ has a hypotenuse of length $1 + O ( 1 / \bar { n ^ { 2 } } )$ and an angle at 0 of $\theta + \dot { O } ( 1 / n ^ { 2 } )$ . Thus one finds geometrically that $z _ { n } = ( 1 + i \theta / n ) ^ { n }$ satisfies $| z _ { n } | \to 1$ and arg $z _ { n }  \theta ;$ in other words, 

$$
e ^ {i \theta} = \cos \theta + i \sin \theta .
$$

In particular, $e ^ { \pi i } = - 1 \ \mathrm { ( E u l e r ) }$ 

## 1.2 Complex integration and power series

We now return to the general theory of analytic functions. Let $\overline { U }$ be a compact, connected, smoothly bounded region in $\mathbb { C } .$ , and let $f : \overline { { U } } \to \mathbb { C }$ be a continuous function such that $f : U \to \mathbb { C }$ is analytic. We then have: 

Theorem 1.1 (Cauchy) For any analytic function $f : U \to \mathbb { C }$ , we have $\begin{array} { r } { \int _ { \partial U } f ( z ) d z = 0 } \end{array}$ 

Remark. It is critical to know the definition of such a path integral. (For example, $f ( z ) = 1$ is analytic, its average over the circle is $^ { 1 , }$ and yet $\begin{array} { r } { \int _ { S ^ { 1 } } 1 d z = 0 ; } \end{array}$ why is this?) 

If $\gamma : [ a , b ] \to \mathbb { C }$ parameterizes an arc, then we define 

$$
\int_ {\gamma} f (z) d z = \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t) d t.
$$

Alternatively, we choose a sequence of points $z _ { 1 } , \ldots , z _ { n }$ close together along $\gamma ,$ and then define 

$$
\int_ {\gamma} f (z) = \lim \sum_ {1} ^ {n - 1} f (z _ {i}) (z _ {i + 1} - z _ {i}).
$$

(If the loop is closed, we choose $z _ { n } = z _ { 1 } )$ 

This should not be confused with the integral with respect to arclength: 

$$
\int_ {\gamma} f (z) | d z | = \lim \sum f (z _ {i}) | z _ {i + 1} - z _ {i} |.
$$

Note that the former depends on a choice of orientation of $\gamma ,$ while the latter does not. 

Proof of Cauchy’s formula: (i) observe that $d ( f d z ) = ( \overline { { \partial } } f ) d \overline { { z } } d z = 0$ and apply Stokes’ theorem. (ii — Goursat). Cut the region $U$ into small squares, observe that on these squares $f ( z ) \approx a z + b$ , and use the fact that $\textstyle \int _ { \partial U } ( a z + b ) d z = 0$ ■ 

Aside: distributions. The first proof implicitly assumes $f$ is $C ^ { 1 }$ , while the second does not. (To see where $C ^ { 1 }$ is used, suppose $\alpha = u d x + v$ dy and $d \alpha = 0$ on a square S. In the proof that $\begin{array} { r } { \int _ { \partial S } \alpha = 0 } \end{array}$ , we integrate vdy over the vertical sides of $S$ and observe that this is the same as integrating dv/dx dx dy over the square. But if α is not $C ^ { 1 }$ , we don’t know that dv/dx is integrable.) 

More generally, we say a distribution (e.g. an $L ^ { 1 }$ function $f )$ is (weakly) analytic if $\textstyle \int f { \overline { { \partial } } } \phi = 0$ for every $\phi \in C _ { c } ^ { \infty } ( U )$ . By convolution with a smooth function (a mollifier), any weakly analytic function is a limit of $C ^ { \infty }$ analytic functions. We will see below that uniform limits of $C ^ { \infty }$ analytic functions are $C ^ { \infty }$ , so even weakly analytic functions are actually smooth. 

An important and standard computation in diferential forms shows that, for $f \in C _ { 0 } ^ { \infty } ( \mathbb { C } )$ , we have 

$$
\int_ {\mathbb {C}} (\overline {{\partial}} f) \wedge \frac {d z}{z} \approx \int_ {\mathbb {C} - \Delta (e p s i l o n)} d (f (z) d z / z) = - \int_ {S ^ {1} (\epsilon)} \frac {f (z)}{z} d z \approx - 2 \pi i f (0),
$$

and hence $\overline { { \partial } } ( d z / z ) = 2 \pi i \delta _ { 0 }$ , as a current. 

More on the Cauchy–Riemann equations and with minimal smoothness assumptions can be found in [GM]. 

Cauchy’s integral formula: Diferentiability and power series. Because of Cauchy’s theorem, only one integral has to be explicitly evaluated in 

complex analysis (hence the forgetability of the definition of the integral). Namely, setting $\gamma ( t ) = e ^ { i t }$ we find, for any $r > 0$ 2 

$$
\int_ {S ^ {1} (r)} \frac {1}{z} d z = 2 \pi i.
$$

By integrating between $\partial U$ and a small loop around $p \in U$ , we then obtain Cauchy’s integral formula: 

Theorem 1.2 For any $p \in U$ we have 

$$
f (p) = \frac {1}{2 \pi i} \int_ {\partial U} \frac {f (z) d z}{z - p}.
$$

Now the integrand depends on $p$ only through the rational function $1 / ( z - p )$ , which is infinitely diferentiable. (It is the convolution of $f | \partial U$ and $1 / z . )$ So we conclude that $f ( \boldsymbol p )$ itself is infinitely diferentiable, indeed, it is approximated by a sum of rational functions with poles on $\partial U$ . In particular, diferentiating under the integral, we obtain: 

$$
\frac {f ^ {(k)} (p)}{k !} = \frac {1}{2 \pi i} \int_ {\partial U} \frac {f (z) d z}{(z - p) ^ {k + 1}}.\tag{1.1}
$$

If $d ( p , \partial U ) = R$ , the length of $\partial U$ is L and $\operatorname* { s u p } _ { \partial U } | f | = M$ , then this gives the bound: 

$$
\left| a _ {k} \right| = \left| \frac {f ^ {(k)} (p)}{k !} \right| \leq \frac {M L}{2 \pi R ^ {k + 1}}.
$$

In particular, $\sum a _ { k } ( z - p ) ^ { k }$ has radius of convergence at least $R ,$ since lim sup $| a _ { k } | ^ { 1 / k } < 1 / R$ . This suggests that $f$ is represented by its power series, and indeed this is the case: 

Theorem 1.3 If f is analytic on $B ( p , R )$ , then $\textstyle f ( z ) = \sum a _ { k } ( z - p ) ^ { k }$ on this ball. 

Proof. We can reduce to the case $z \in B ( 0 , 1 )$ . Then for $w \in S ^ { 1 }$ and fixed z with $| z | < 1$ , we have 

$$
{\frac {1}{w - z}} = {\frac {1}{w}} \left(1 + (z / w) + (z / w) ^ {2} + \dots\right),
$$

converging uniformly on the circle $| w | = 1$ . We then have: 

$$
f (z) = \frac {1}{2 \pi i} \int_ {S ^ {1}} \frac {f (w) d w}{w - z} = \sum z ^ {k} \frac {1}{2 \pi i} \int_ {S ^ {1}} \frac {f (w) d w}{w ^ {k + 1}} = \sum a _ {k} z ^ {k}
$$

as desired. 

Corollary 1.4 An analytic function has at least one singularity on its circle $o f$ convergence. 

That is, if f can be extended analytically from $B ( p , R )$ to $B ( p , R ^ { \prime } )$ , then the radius of convergence is at least $R ^ { \prime }$ . So there must be some obstruction to making such an extension, if $1 / R =$ lim sup $| a _ { k } | ^ { 1 / k }$ 

Example: Fibonacci numbers. Let $f ( z ) = \sum a _ { n } z ^ { n }$ , where $a _ { n }$ is the nth Fibonacci number. We have $( a _ { 0 } , a _ { 1 } , a _ { 2 } , a _ { 3 } , . . . ) = ( 1 , 1 , 2 , 3 , 5 , 8 , . . . )$ . Since $a _ { n } = a _ { n - 1 } + a _ { n - 2 }$ , except for $n = 0$ , we get 

$$
f (z) = (z + z ^ {2}) f (z) + 1
$$

and so $f ( z ) = 1 / ( 1 - z - z ^ { 2 } )$ . This has a singularity at $z = 1 / \gamma$ and thus lim sup $| a _ { n } | ^ { 1 / n } = \gamma$ , where $\gamma = ( 1 + { \sqrt { 5 } } ) / 2 = 1 . 6 1 8 \dots$ is the golden ratio (slightly more than the number of kilometers in a mile). 

Note that $\scriptstyle \sum ( a _ { n } - \alpha \gamma ^ { n } ) z ^ { n } = f ( z ) - \alpha / ( 1 - \gamma z )$ has radius of convergence $| \gamma | > 1$ , if we choose the constant α to cancel the pole of $f ( z )$ at $z = 1 / \gamma$ Thus $| a _ { n } - \alpha \gamma ^ { n } | \to 0$ . (In fact $\alpha = \gamma / { \sqrt { 5 } } . )$ 

Theorem 1.5 A power series represents a rational function $i f f$ its $c o e f f { \it k } .$ cients satisfy a recurrence relation. 

Aside: Pisot numbers. The golden ratio is an example of a Pisot number; as we have just seen, it has the property that $d ( \gamma ^ { n } , \mathbb { Z } ) \to 0$ as $n \to \infty$ . It is an unsolved problem to show that if $\alpha > 1$ satisfies $d ( \alpha ^ { n } , \mathbb { Z } ) \to 0$ , then α is an algebraic number. 

Kronecker’s theorem asserts that $\sum a _ { i } z ^ { i }$ is a rational function if determinants of the matrices $a _ { i , i + j } , 0 \leq i , j \leq n$ are zero for all n suficiently large [Sa, §I.3] 

Question: why are 10:09 and 8:18 such pleasant times? [Mon]. 

How to compute π. The power series for the arctangent is easy to evaluate by relating it to $\textstyle \int d x / ( 1 + x ^ { 2 } )$ . Thus we get: 

$$
f (z) = \tan^ {- 1} (z) = z - z ^ {3} / 3 + z ^ {5} / 5 + z ^ {7} / 7 + \dots
$$

which suggest correctly that 

$$
\frac {\pi}{4} = 1 - \frac {1}{3} + \frac {1}{5} - \frac {1}{7} + \dots
$$

However the convergence is very slow, since the error after n terms is on the order of $1 / n$ 

In general, to accelerate the convergence of the sums $\begin{array} { r } { s _ { n } = s _ { n } ( 0 ) = \sum _ { 0 } ^ { n } a _ { i } } \end{array}$ we can set $s _ { n } ( 1 ) \ = \ ( s _ { n } + s _ { n + 1 } ) / 2$ and take its limit instead. This will be especially eficacious for an alternating series. But why not repeat the process again and again? To this end we define inductively: 

$$
s _ {n} (k + 1) = \frac {s _ {n} (k) + s _ {n + 1} (k)}{2}.
$$

If we have the terms $( a _ { 0 } , \ldots , a _ { n } )$ at our disposal, we can then compute 

$$
e _ {n} = s _ {0} (n) = 2 ^ {- n} \sum_ {0} ^ {n} {\binom {n} {k}} s _ {n}.
$$

For $\textstyle f ( z ) = \sum a _ { k } z ^ { k }$ as above, we find that 

$$
4 \sum_ {0} ^ {1 0 0} a _ {k} = 3. 1 2 1 \dots \quad \text { but } \quad 4 \sum_ {0} ^ {1 0 0} 2 ^ {- 1 0 0} \binom {1 0 0} {k} a _ {k} = 3. 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 7 3 \dots ,
$$

which agrees with $\pi$ to 16 decimal places (!) 

The reason this works is that if we write $\begin{array} { r } { F ( y ) = f ( y / ( 1 - y ) ) = \sum b _ { k } y ^ { k } } \end{array}$ then $\begin{array} { r } { e _ { n } = \sum _ { 0 } ^ { n } b _ { k } ( 1 / 2 ) ^ { k } } \end{array}$ . Assuming f is analytic in the unit disk, $F$ is analytic in the halfplane $\operatorname { R e } ( y ) \leq 1 / 2$ . But if $f ( z )$ is analytic in a neighborhood of $z = 1$ , then $F ( y )$ is analytic in $B ( 0 , r )$ for some $r > 1 / 2$ , and hence its power series converges geometrically fast at $y = 1 / 2$ 

In the case at hand, $f ( z )$ has singularities at $z = \pm i$ (and nowhere else). Then $F ( z )$ has singularities at $\pm i / ( 1 + i )$ , so its radius of convergence is $1 / \sqrt { 2 }$ which is bigger than $1 / 2$ . In fact we expect the error to be roughly of size $2 ^ { - n / 2 }$ after taking n terms, and $2 ^ { - 5 0 } = 9 \times 1 0 ^ { - 1 6 }$ , consistent with the results above. 

To justify this explanation, we must show that 

$$
e _ {n} = \sum_ {0} ^ {n} b _ {k} 2 ^ {- k}.\tag{1.2}
$$

To this end, first note that: 

$$
\frac {1}{(1 - y) ^ {n + 1}} = \sum_ {0} ^ {\infty} \binom {n + k} {k} y ^ {k}.
$$

This can be seen by either diferentiating both sides, starting with $n = 0$ or by observing that the coeficient of $y ^ { k }$ is the number of ways of writing $k = m _ { 1 } + \cdot \cdot \cdot m _ { n }$ with $m _ { i } \geq 0$ . Plugging into $f ( y / ( 1 - y ) )$ , we find that $b _ { 0 } = a _ { 0 }$ and 

$$
b _ {n + 1} = \sum_ {0} ^ {n} \binom {n} {k} a _ {k + 1}.
$$

We can now show (1.2) by induction. We have $e _ { 0 } = b _ { 0 } = a _ { 0 }$ , and 

$$
\begin{array}{r c l} e _ {n + 1} - e _ {n} & = & \frac {s _ {1} (n) - s _ {0} (n)}{2} = 2 ^ {- (n + 1)} \sum_ {0} ^ {n} \binom {n} {k} (s _ {k + 1} - s _ {k}) \\ & = & 2 ^ {- (n + 1)} \sum_ {0} ^ {n} \binom {n} {k} a _ {k + 1} = b _ {n + 1} 2 ^ {- (n + 1)}, \end{array}
$$

which implies (1.2). 

We remark that $e _ { n }$ is the expected value of $\boldsymbol { a } _ { I ( n ) }$ , where $I ( n )$ is the sum of n independent random variables, each taking on the values 0 or 1 with probability $1 / 2$ . For more on this and other summation methods, see [Har, §VIII]. 

Isolation of zeros. If $\begin{array} { r } { f ( z ) \ = \ \sum a _ { n } ( z \mathrm { ~ - ~ } p ) ^ { n } } \end{array}$ vanishes at $p$ but is not identically zero, then we can factor out the leading term and write: 

$$
f (z) = (z - p) ^ {n} \left(a _ {n} + a _ {n + 1} (z - p) + \dots\right) = (z - p) ^ {n} g (z)
$$

where $g$ is analytic and $g ( p ) \neq 0$ . This is the simplest case of the Weierstrass preparation theorem: it shows germs of analytic functions behave like polynomials times units (invertible functions). 

In particular, we find: 

Theorem 1.6 The zeros of a nonconstant analytic function are isolated. 

Warning: we are assuming the domain is connected! 

Proof. Let $U _ { 0 } \subset U$ be the largest open set with $f | U _ { 0 } = 0$ . Let $U _ { 1 } = U - U _ { 0 }$ Then by the factorization theorem above, the zeros of $f$ in $U _ { 1 }$ are isolated. Thus $U _ { 1 }$ is open as well. So either $U = U _ { 0 }$ — in which case $f$ is constant — or $U = U _ { 1 } -$ in which case $f$ has isolated zeros. ■ 

Corollary 1.7 An analytic function which is constant along an arc, or even on a countable set with an accumulation point, is itself constant. 

Corollary 1.8 The extension of a function $f ( x )$ on $[ a , b ] \subset \mathbb { R }$ to an analytic function $f ( z )$ on a connected domain $U \supset [ a , b ]$ is unique $- \ i f$ it exists. 

## 1.3 Sequences of analytic functions

In this section we develop the maximum princple and related to ideas that lead to compactness of spaces of analytic functions. 

Mean value and maximum principle. On the circle $| z | = r ,$ with $z = r e ^ { i \theta }$ , we have $d z / z = i d \theta$ . Thus Cauchy’s formula gives 

$$
f (0) = \frac {1}{2 \pi i} \int_ {S ^ {1} (r)} f (z) \frac {d z}{z} = \frac {1}{2 \pi} \int_ {S ^ {1} (r)} f (z) d \theta .
$$

In other words, analytic functions satisfy: 

Theorem 1.9 (The mean-value formula) The value of $f ( \boldsymbol p )$ is the average of $f ( z )$ over $S ^ { 1 } ( p , r )$ 

Corollary 1.10 (The Maximum Principle) A nonconstant analytic function does not achieve its maximum in U. 

Proof. Suppose $f ( z )$ achieves its maximum at $p \in U$ . Then $f ( \boldsymbol p )$ is the average of $f ( z )$ over a small circle $S ^ { 1 } ( p , r )$ . Moreover, $| f ( z ) | \leq | f ( p ) |$ on this circle. The only way the average can agree is if $f ( z ) = f ( p )$ on $S ^ { 1 } ( p , r )$ . But then f is constant on an arc, so it is constant in U. ■ 

Corollary 1.11 $I f \overline { { U } }$ is compact, then sup $\left| f \right| = \operatorname* { s u p } _ { \partial U } \left| f \right|$ 

Cauchy’s bound and algebraic completeness of C. Suppose $f$ is analytic on $B ( p , R )$ and let $M ( R ) = \operatorname* { s u p } _ { | z - p | = R } | f ( z )$ |; then Cauchy’s bound (1.1) becomes: 

$$
\frac {| f ^ {(n)} (p) |}{n !} \leq \frac {M (R)}{R ^ {n}}.
$$

On the other hand, if $U = \mathbb { C } - \operatorname { s o } \ f$ is an entire function — then the bound above forces $M ( R )$ to grow unless some derivative vanishes identically. Thus we find: 

Theorem 1.12 A bounded entire function is a constant. More generally, if $M ( R ) = O ( R ^ { n } )$ , then f is a polynomial of degree at most n. 

Corollary 1.13 Any polynomial $f \in \mathbb { C } [ z ]$ of degree 1 or more has a zero in C. 

Otherwise $1 / f ( z )$ would be a nonconstant, bounded entire function. $\mathrm { A l } .$ ternatively, $1 / f ( z ) \to \infty$ as $| z | \to \infty$ , so we obtain a violation of the maximum principle. 

Corollary 1.14 There is no conformal homeomorphism between $\mathbb { C }$ and $\Delta$ . 

(An analytic map with no critical points is said to be conformal, because it preserves angles.) 

The Picard theorem says an entire function can omit at most one value in $\mathbb { C }$ . Here is an easy form (cf. Weierstrass–Casorati, to be proved later): 

Theorem 1.15 Let $f : \mathbb { C } \to \mathbb { C }$ be an entire function. Then the closure of its image is either a single point, $o r \mathbb { C }$ 

Proof. If $p \not \in { \overline { { f ( \mathbb { C } ) } } }$ , then $1 / ( f ( z ) - p )$ is a bounded entire function, hence constant. ■ 

Aside: quasiconformal maps. A difeomorphism $f : U \to V$ between domains in C is quasiconformal if $\operatorname* { s u p } _ { U } | \overline { { \partial } } f / \partial f | < \infty$ . Many qualitative theorems for conformal maps also hold for quasiconformal maps. For example, there is no quasiconformal homeomorphism between C and $\Delta .$ 

Parseval’s theorem. The power series of an analytic function on the ball $B ( 0 , R )$ also contains information about its $L ^ { 2 } .$ -norm on the circle $| z | = R { \mathrm { : } }$ namely if $f ( z ) = \sum a _ { n } z ^ { n }$ , then we have: 

$$
\sum | a _ {n} | ^ {2} R ^ {2 n} = \frac {1}{2 \pi} \int_ {| z | = R} | f (z) | ^ {2} d \theta .
$$

This comes from the fact that the functions $z ^ { n }$ are orthogonal in $L ^ { 2 } ( S ^ { 1 } )$ . It also gives another important perspective on holomorphic functions: they are the elements in $L ^ { 2 } ( S ^ { 1 } )$ with positive Fourier coeficients, and hence give a half–dimensional subspace of this infinite–dimensional space. 

Cauchy’s bound on a disk also implies that if f is small, then $f ^ { \prime }$ is also small, at least if we are not too near the edge of $U .$ 

Theorem 1.16 Let $f ( z )$ be analytic on U and bounded by M. Then $| f ^ { \prime } ( z ) | \leq$ $M / d ( z , \partial U )$ 

Corollary 1.17 $I f \ f _ { n }$ are analytic functions and $f _ { n }  f$ uniformly, then $f ^ { \prime }$ exists and $f _ { n } ^ { \prime }  f ^ { \prime }$ locally uniformly. 

Corollary 1.18 A uniform limit of analytic functions is analytic. 

Note: Many fallacies in real analysis become theorems in complex analysis. Note that $f _ { n } ( z ) = z ^ { n } / n$ tends to zero uniformly on $\Delta ,$ , but $f _ { n } ^ { \prime } ( z ) = z ^ { n - 1 }$ only tends to zero locally uniformly. 

Corollary 1.19 Let $f _ { n }$ be a sequence of functions on U with $| f _ { n } | \leq M$ Then after passing to a subsequence, there is an analytic function $g$ such that $f _ { n }  g$ locally uniformly on $U$ . 

Proof. For any compact set $K \subset U$ , the restrictions $f _ { n } | K$ are equicontinuous. Apply the Arzela–Ascoli theorem. ■ 

## 1.4 Laurent series and singularities

In this section we aim to describe the behavior of analytic functions near an isolated point where they may not be defined. 

Laurent series. Using again the basic series $1 / ( 1 - z ) = \sum z ^ { n }$ and Cauchy’s formula over the two boundary components of the annulus $A ( r , R ) = \{ z \ :$ $r < | z | < R \}$ , we find: 

Theorem 1.20 $I f ~ f ( z )$ is analytic on $A ( r , R )$ , then in this region we have 

$$
f (z) = \sum_ {n = - \infty} ^ {\infty} a _ {n} z ^ {n}.
$$

The positive terms converge for $| z | < R$ , and the negative terms converge for $| z | > r$ 

Corollary 1.21 An analytic function on the annulus $r < | z | < R$ can be expressed as the sum of a function analytic on $| z | < R$ and a function analytic on $| z | > r$ 

This fact can be used to show that the sheaf cohomology group $H ^ { 1 } ( \widehat { \mathbb { C } } , { \mathcal { O } } ) =$ 0. 

Isolated singularities. As a special case, if $f$ is analytic on $U - p$ , with $p \in$ $U$ , then near p we have a Laurent series expansion $\begin{array} { r } { f ( z ) = \sum _ { - \infty } ^ { \infty } a _ { n } ( z - p ) ^ { n } } \end{array}$ We say f has an isolated singularity at $p .$ 

We write ${ \mathrm { o r d } } ( f , p ) = n { \mathrm { ~ i f ~ } } a _ { n } \neq 0$ but $a _ { i } = 0$ for all $i < 0$ . The values $n = - \infty$ and $+ \infty$ are also allowed. We now have 3 possibilities: 

1. Removable singularities. If $n \geq 0$ , the apparent singularity at $p$ is removable and $f$ has a zero of order n at $p .$ . $\operatorname { I f } - \infty < n < 0$ , we say $f$ has a pole of order $- n$ at $p .$ . In either of these cases, we can write 

$$
f (z) = (z - p) ^ {n} g (z),
$$

where $g ( p ) \neq 0$ and $g ( z )$ is analytic near p (so ${ \mathcal { O } } ( g , p ) = 0 )$ . 

2. Poles. If ord $( f , p ) > - \infty$ , then f has a finite Laurent series 

$$
f (z) = \frac {a _ {- n}}{(z - p) ^ {n}} + \dots + \frac {a _ {- 1}}{z - p} + \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}
$$

near $p .$ The germs of functions at $p$ with finite Laurent tails form a local field, with ord $\left[ \left( f , p \right) \right.$ as its discrete valuation. (Compare $\mathbb { Q } _ { p } ,$ where $v _ { p } ( p ^ { n } a / b ) = n . )$ 1 

3. Essential singularities. If ord $( f , p ) = - \infty$ we say $f$ has an essential singularity at $p .$ (Example: $f ( z ) = \sin ( - 1 / z ) { \mathrm { ~ a t ~ } } z = 0 . )$ 

Bounded functions and essential singularities. 

Theorem 1.22 Every isolated singularity of a bounded analytic function is removable. 

Proof. Suppose the singularity is at $z = 0$ , and write $f ( z )$ as a Laurent series $\sum a _ { n } z ^ { n }$ . Then for any $r > 0$ we have 

$$
\operatorname{Res} (f, 0) = a _ {- 1} = \frac {1}{2 \pi i} \int_ {S ^ {1} (r)} f (z) d z.
$$

But $\operatorname { i f } | f | \leq M$ then this integral tends to zero as $r \to 0$ , and hence $a _ { - 1 } = 0$ Similarly $a _ { - ( n + 1 ) } = \operatorname { R e s } ( z ^ { n } f ( z ) , 0 ) = 0$ for all $n \geq 0$ . Thus the Laurent power series gives an extension of $f$ to an analytic function at $z = 0$ ■ 

Corollary 1.23 (Weierstrass-Casorati) $I f ~ f ( z )$ has an essential singularity at $p ,$ then there exist $z _ { n }  p$ such that $f ( z _ { n } )$ is dense in $\mathbb { C }$ . 

Proof. Otherwise there is a neighborhood U of p such that $f ( U - \{ p \} )$ omits some ball $B ( q , r )$ in C. But then $g ( z ) = 1 / ( f ( z ) - q )$ is bounded on $U _ { : }$ and hence analytic at $p ,$ with a zero of finite order. Then $f ( z ) = q + 1 / g ( z )$ has at worst a pole at $p ,$ not an essential singularity. ■ 

Aside: several complex variables. A function $f ( z _ { 1 } , \ldots , z _ { n } )$ is analytic if it is $C ^ { \infty }$ and $d f / d \overline { { z } } _ { i } = 0$ for $i = 1 , \ldots , n$ . (There are several other equivalent definitions). 

Using the same type of argument and some basic facts from several complex variables, it is easy to show that if $V \subset U \subset \mathbb { C } ^ { n }$ is an analytic hypersurfaces, and $f : U - V \to \mathbb { C }$ is a bounded analytic function, then $f$ extends to all of $U$ . 

More remarkably, every analytic function extends across V if codim $( V ) \geq$ 2. For example, an isolated point is always a removable singularity in $\mathbb { C } ^ { 2 }$ Let us prove a stronger version of this fact, to illustrate the new phenomena that arise in several complex variables. 

Theorem 1.24 (Hartogs) Let $f ( \boldsymbol { z } , t )$ be analytic on $\Delta ^ { 2 } - \Delta ( r ) ^ { 2 }$ , with $r <$ 1. Then $f$ extends to an analytic function on $\Delta ^ { 2 }$ 

Proof. Define $\begin{array} { r } { F ( z , t ) = ( 2 \pi i ) ^ { - 1 } \int _ { S ^ { 1 } } f ( \zeta , t ) / ( z - \zeta ) d \zeta } \end{array}$ . Since the integrand is holomorphic on as a function of $( z , t )$ , so is $F$ . But $F ( z , t ) = f ( z , t )$ for $| t | > r$ , so it provides the desired extension. ■ 

## 1.5 The residue theorem, the argument principle, and definite integrals

In this section we will discuss complex integrals for analytic functions $f ( z )$ with isolated singularities: these are controlled by the residues of $f .$ . We will use the residue theorem to show that (nonconstant) analytic functions are open maps, and to evaluate definite integrals. 

The residue. A critical role is played by the residue of $f ( z )$ at $p ,$ defined by $\operatorname { R e s } ( f , p ) = a _ { - 1 }$ . It satisfies 

$$
\int_ {\gamma} f (z) d z = 2 \pi i \operatorname{Res} (f, p)
$$

for any small loop encircling the point $p$ in $U$ . Thus the residue is intrinsically an invariant of the 1-form $f ( z ) d z$ , not the function $f ( z )$ . (If we regard $f ( z )$ dz as a 1-form, then its residue is invariant under change of coordinates.) 

Theorem 1.25 (The residue theorem) Let $f : U \to \mathbb { C }$ be a function which is analytic apart from a finite set of isolated singularities. $W e$ then have: 

$$
\int_ {\partial U} f (z) d z = 2 \pi i \sum_ {p \in U} \mathrm{Res} (f, p).
$$

Calculating the residue. The simplest case of the reside arises when $f ( z ) = 1 / g ( z )$ and $g ( z )$ has a simple zero at $z _ { \mathrm { 0 } }$ . Then we have 

$$
\operatorname{Res} (f, z _ {0}) = \lim _ {z \rightarrow z _ {0}} \frac {z - z _ {0}}{g (z) - g (z _ {0})} = \frac {1}{g ^ {\prime} (z _ {0})}.
$$

For example, for $f ( z ) = 1 / ( x ^ { n } + 1 )$ we have 

$$
\mathrm{Res} (f, \zeta_ {2 n}) = \zeta_ {2 n} ^ {1 - n} / n = - \zeta_ {2 n} / n.
$$

Applications of the residue theorem. We will develop two applications of the residue theorem: the argument principle, and the evaluation of definite integrals. 

The argument principle. The previous argument for algebraic completeness of C is clever and nonconstructive. One way to make the proof more transparent and constructive is to employ the argument principle. 

We first observe that if f has at worst a pole at $p ,$ then its logarithmic derivative 

$$
d \log f = f ^ {\prime} (z) / f (z) d z
$$

satisfies 

$$
\operatorname{Res} (f ^ {\prime} / f, p) = \operatorname{ord} (f, p).
$$

We thus obtain: 

Theorem 1.26 (Argument principle) If f is analytic in U and $f | \partial U$ is nowhere zero, then the number of zeros of f in U is given by 

$$
N (f, U) = \sum_ {p \in U} \operatorname{ord} (f, p) = \frac {1}{2 \pi i} \int_ {\partial U} \frac {f ^ {\prime} (z) d z}{f (z)}.
$$

Corollary 1.27 (Rouch´e’s Theorem) $I f \mid f \mid > \left| g \right|$ along $\partial U$ , then f and $f + g$ have the same number of zeros in $U$ . 

Proof. The continuous, integer-valued function $N ( f + t g , U )$ is constant for $t \in [ 0 , 1 ]$ ■ 

Example. Consider $p ( z ) = z ^ { 5 } + 1 4 z + 1$ . Then all its zeros are inside $| z | < 2$ since $| z | ^ { 5 } = 3 2 > 2 9 \geq | 1 4 z + 1 |$ when $| z | = 2 ;$ but only one inside $| z | < 3 / 2$ 9 since $| z ^ { 5 } + 1 | \le 1 + ( 3 / 2 ) ^ { 5 } < 9 < | 1 4 z |$ on $| z | = 3 / 2$ . (Intuitively, the zeros of $p ( z )$ are close to the zeros of $z ^ { 5 } + 1 4 z$ which are $z = 0$ and otherwise 4 points on $| z | = 1 4 ^ { 1 / 4 } \approx 1 . 9 3$ 

Corollary 1.28 Let $p ( z ) = z ^ { d } + a _ { 1 } z ^ { d - 1 } + . . . + a _ { d }$ , and suppose $| a _ { i } | < R ^ { i } / d$ Then $p ( z )$ has $d$ zeros inside the disk $| z | < R$ 

Proof. Write $p ( z ) = f ( z ) + g ( z )$ with $f ( z ) = z ^ { d }$ , and let $U = B ( 0 , R )$ ; then on $\partial U$ , we have $| f | = R ^ { d }$ and $| g | < R ^ { d } ;$ ; now apply Rouch´e’s Theorem. 

Geometric picture. Suppose for simplicity that $U$ is a disk, and $p \notin$ $f ( \partial U )$ . The the number of solutions to $f ( z ) = p$ in $U$ , counted with multiplicity, is: 

$$
N (f (z) - p, U) = \frac {1}{2 \pi i} \int_ {\partial U} d \log (f (z) - p) = \frac {1}{2 \pi} \int_ {\partial U} d \arg (f (z) - p) \cdot
$$

This is nothing more than the winding number of $f ( \partial U )$ around $p .$ 

Observe that $N ( f ( z ) - p , U )$ is a locally constant function of $p$ on $\mathbb { C } -$ $f ( \partial U )$ , zero on the noncompact component. This shows: 

Theorem 1.29 Suppose $p \in U$ and $f ( p ) \not \in f ( \partial U )$ . Then $f ( U )$ contains the component $o f \mathbb { C } - f ( \partial U )$ in which $p$ lies. 

Corollary 1.30 A nonconstant analytic function is an open mapping. 

Proof. Suppose $f ( p ) = q$ . Then $p$ is an isolated zero of $f ( z ) - q$ Choose a small ball $U$ such that $f ( z ) \neq q$ on $\partial U$ . Then $f ( U )$ contains the component of $\mathbb { C } - f ( \partial U )$ in which $q$ lies. ■ 

The open mapping theorem gives an alternate proof of the maximum principle and its strict version: 

Corollary 1.31 $I f \mid f \mid$ achieves its maximum in $U$ , then $f$ is a constant. 

Moreover, the geometric picture of the argument principle yields: 

Theorem 1.32 For any $p \in \mathbb { C } - f ( \partial U )$ , the number of solutions to $f ( z ) = p$ in $U$ is the same as the winding number of $f ( \partial U )$ around $p .$ . 

Using isolation of zeros, we have: 

Corollary 1.33 $I f ~ f ^ { \prime } ( p ) \neq 0$ , then $f$ is a local homeomorphism at $p .$ 

In fact for r suficiently small and $q$ close to $p ,$ we have 

$$
f ^ {- 1} (q) = \frac {1}{2 \pi} \int_ {B (p, r)} \frac {z f ^ {\prime} (z) d z}{f (z) - q}.
$$

This shows: 

Corollary 1.34 The local inverse of f is analytic wherever it exists. 

The Weierstrass preparation theorem. The same idea can be used to analyze functions of two (or more) complex variables. First a definition: we say $f ( \boldsymbol { z } , t )$ is analytic on $\mathbb { C } ^ { 2 }$ if it is analytic in each variable separately. This implies that $f$ is locally given by a convergent power series $\sum a _ { i j } ( z -$ $z _ { 0 } ) ^ { i } ( w - w _ { 0 } ) ^ { j }$ 

A function of one complex variable looks like a polynomial: $f ( z ) =$ $z ^ { n } g ( z )$ . In particular, its zero set agrees with the zero set of a polynomial. Similar statements hold in $\mathbb { C } ^ { 2 }$ , but we must allow polynomials with analytic coeficients. 

To be precise, suppose $f _ { t } ( z ) ~ = ~ f ( z , t )$ is analytic near $( 0 , 0 )$ on $\mathbb { C } ^ { 2 }$ 2 $f _ { 0 } ( 0 ) = 0$ , but $f _ { 0 } ( z )$ is not identically zero. 

Theorem 1.35 There exists analytic functions $a _ { i } ( t )$ on the unit disk, and a nowhere vanishing analytic function $h _ { t } ( z )$ , such that 

$$
f _ {t} (z) = (z ^ {n} + a _ {1} (t) z ^ {n - 1} + \dots + a _ {n} (t)) h _ {t} (z)
$$

for $( z , t )$ near (0, 0), and $a _ { i } ( 0 ) = 0$ 

For the proof, use the fact that $\textstyle \int _ { S ^ { 1 } ( \epsilon ) } ( z ^ { k } f _ { t } ^ { \prime } ( z ) / f _ { t } ( z ) )$ ) dz is analytic in t and gives the sums of the powers of the zeros of $f _ { t }$ near the origin. 

Algebraicity. It can also be shown that if $f ( z , t ) = 0$ has an isolated singularity at $( 0 , 0 )$ , then one can make an analytic change of coordinates so the $f ( Z , T )$ becomes a polynomial in $( Z , T )$ . See [Ad] and references therein. Aside: the smooth case. These results also hold for smooth mappings f once one finds a way to count the number of solutions to $f ( z ) = p$ correctly. (Some may count negatively, and the zeros are only isolated for generic values of $p . )$ 1 

Aside: Linking numbers and intersection multiplicities of curves in $\mathbb { C } ^ { 2 }$ . Counting the number of zeros of $y = f ( x )$ at $x = 0$ is the same as counting the multiplicity of intersection between the curves $y = 0$ and $y = f ( x )$ in $\mathbb { C } ^ { 2 }$ , at $( 0 , 0 )$ 

In general, to an analytic curve C defined by $F ( x , y ) = 0 $ passing through $( 0 , 0 ) \in \mathbb { C } ^ { 2 }$ , we can associate a knot by taking the intersection of C with the boundary $S ^ { 3 } ( r )$ of a small ball centered at the origin. 

A pair of distinct, irreducible, curves $C _ { 1 }$ and $C _ { 2 }$ passing through $( 0 , 0 )$ (say defined by $f _ { i } ( x , y ) = 0 , \ i = 1 , 2 )$ , have a multiplicity of intersection $m ( C _ { 1 } , C _ { 2 } )$ . This can be defined geometrically by intersection with a small sphere $S ^ { 3 } ( r )$ in $\mathbb { C } ^ { 2 }$ centered at (0, 0). Then we get a pair of knots, and their linking number is the same as this multiplicity. 

Examples of links. It is often simpler the use $S ^ { 3 } = \partial \Delta ^ { 2 }$ instead of $| x | ^ { 2 } + | y | ^ { 2 } = 1$ . Then $S ^ { 3 }$ is the union of two solid tori, $\overline { { \Delta } } \times S ^ { 1 }$ and $S ^ { 1 } \times \overline { { \Delta } }$ The axes $x = 0$ and $y = 0$ are the core curves of these tori; they have linking number one. In fact the variety $x y = 0$ gives the Hopf link in $S ^ { 3 }$ 

The line $y = x$ is a $( 1 , 1 )$ curve on $S ^ { 1 } \times S ^ { 1 }$ ; more generally, for gcd $( a , b ) =$ $1 , y ^ { a } = x ^ { b }$ is an $( a , b )$ curve, parameterized by $( x , y ) = e ^ { i t a } , e ^ { i t b } )$ . In particular, the cusp $y ^ { 2 } = x ^ { 3 }$ meets $S ^ { 3 }$ in a trefoil knot. It links $x = 0$ twice and $y = 0$ three times. 

The simplest case is $y = 0 -$ the core core of the solid torus — and $y = x ^ { n } - \mathrm { ~ a ~ } ( 1 , n )$ –torus knot. These have linking number 1. For more details see [Mil1]. 

Problem. Show that the figure-eight knot cannot arise from an analytic curve. 

Functional factorization. Here is an alternate proof of the open mapping theorem. It is clear that $p _ { n } ( z ) = z ^ { n }$ is an open map, even at the origin; and (by the inverse function theorem) that an analytic function is open at any point p where $f ^ { \prime } ( p ) \neq 0$ . The general case follows from these via: 

Theorem 1.36 Let f be an analytic map at p with ord $( f ^ { \prime } , p ) = n \geq 0$ . Then up to a local chance of coordinates in domain and range, $f ( z ) = z ^ { n + 1 }$ . That is, there exist analytic difeomorphisms with $h _ { 1 } ( 0 ) = p$ , and $h _ { 2 } ( 0 ) = f ( p )$ such that 

$$
h _ {2} \circ f \circ h _ {1} ^ {- 1} = z ^ {n + 1}.
$$

Proof. We may assume $p = f ( p ) = 0$ and $f ( z ) = z ^ { n } g ( z )$ where $g ( 0 ) \neq$ 0. Then $h ( z ) ~ = ~ g ( z ) ^ { 1 / n }$ is a well-defined analytic function near $z \ = \ 0 ,$ once we have chosen a particular value for $g ( 0 ) ^ { 1 / n }$ . It follows that $f ( z ) =$ $( z h ( z ) ) ^ { n } = p _ { n } ( h _ { 1 } ( z ) )$ where $h _ { 1 } ^ { \prime } ( z ) \neq 0$ . Thus $h _ { 1 }$ is a local difeomorphism, and $f \circ h _ { 1 } ^ { - 1 } ( z ) = z ^ { n }$ ■ 

The argument as the basic multivalued function. It is useful to have a general discussion of the sometimes confusing notion of ‘branch cuts’ and ‘multivalued functions’. Here are 2 typical results. 

Theorem 1.37 Let $U \subset \mathbb { C } ^ { * }$ be a simply-connected region. Suppose $p \in U$ $\theta \in \mathbb { R }$ and $\arg ( p ) = \theta$ mod 2π. Then there is a unique continuous function $Q$ 

$$
\operatorname{Arg}: U \to \mathbb {R}
$$

such that $\mathrm { A r g } ( p ) = \theta$ and $\mathrm { A r g } ( z ) = \arg ( z )$ mod 2π for all $z \in U$ 

Proof. In fact we can explicitly write 

$$
\operatorname{Arg} (z) = \theta + \operatorname{Im} \int_ {p} ^ {z} \frac {d \zeta}{\zeta};
$$

the fact that U is simply-connected implies that the integral does not depend on the choice of a path from $p$ to $z .$ . ■ 

Since $\log ( z ) = \log | z | + i \arg ( z )$ , we find: 

Corollary 1.38 There is a single-valued branch of the logarithm on $U .$ 

Since $z ^ { \alpha } = \exp ( \alpha \log z )$ , we have: 

Corollary 1.39 There is a single-valued branch $o f z ^ { \alpha }$ on $U$ . 

Residue calculus and definite integrals. The residue theorem can be used to systematically evaluate various definite integrals. 

Definite integrals 1: rational functions on R. Whenever a rational function $R ( x ) = P ( x ) / Q ( x )$ has the property that $\textstyle \int _ { \mathbb { R } } | R ( x ) |$ dx is finite, we can compute this integral via residues: we have 

$$
\int_ {- \infty} ^ {\infty} R (x) d x = 2 \pi i \sum_ {\operatorname{Im} p > 0} \operatorname{Res} (R, p).
$$

(Of course we can also compute this integral by factoring $Q ( x )$ and using partial fractions and trig substitutions.) 

Example. Where does π come from? It emerges naturally from rational functions by integration — i.e. it is a period. Namely, we have 

$$
\int_ {- \infty} ^ {\infty} \frac {d x}{1 + x ^ {2}} = 2 \pi i \operatorname{Res} (1 / (1 + z ^ {2}), i) = 2 \pi i (- i / 2) = \pi .
$$

Of course this can also be done using the fact that $\textstyle \int d x / ( 1 + x ^ { 2 } ) = \tan ^ { - 1 } ( x )$ More magically, for $f ( z ) = 1 / ( 1 + z ^ { 4 } )$ we find: 

$$
\int_ {- \infty} ^ {\infty} \frac {d x}{1 + x ^ {4}} = 2 \pi i (\mathrm{Res} (f, (1 + i) / \sqrt {2}) + \mathrm{Res} (f, (1 + i) / \sqrt {2}) = \frac {\pi}{\sqrt {2}}.
$$

Both are obtain by closing a large interval $[ - R , R ]$ with a circular arc in the upper halfplane, and then taking the limit as $R \to \infty$ 

We can even compute the general case, $f ( z ) = 1 / ( 1 + z ^ { n } )$ , with n even. For this let $\zeta _ { k } = \exp ( 2 \pi i / k )$ , so $f ( \zeta _ { 2 n } ) = 0$ . Let P be the union of the paths $[ 0 , \infty ) \zeta _ { n }$ and $[ 0 , \infty )$ , oriented so $P$ moves positively on the real axis. We can then integrate over the boundary of this pie-slice to obtain: 

$$
(1 - \zeta_ {n}) \int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {n}} = \int_ {P} f (z) d z = 2 \pi i \operatorname{Res} (f, \zeta_ {2 n}) = 2 \pi i / (n \zeta_ {2 n} ^ {n - 1}),
$$

which gives 

$$
\int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {n}} = \frac {2 \pi i}{n (- \zeta_ {2 n} ^ {- 1} + \zeta_ {2 n} ^ {+ 1})} = \frac {\pi / n}{\sin \pi / n}.
$$

Here we have used the fact that $\zeta _ { 2 n } ^ { n } = - 1$ . Note that the integral tends to 1 as $n \to \infty$ , since $1 / ( 1 + x ^ { n } )$ converges to the indicator function of [0, 1]. 

Definite integrals 2: rational functions of sin(θ) and $\cos ( \theta )$ . Here is an even more straightforward application of the residue theorem: for any rational function $R ( x , y )$ , we can evaluate 

$$
\int_ {0} ^ {2 \pi} R (\sin \theta , \cos \theta) d \theta .
$$

The method is simple: set $z = e ^ { i \theta }$ and convert this to an integral of an analytic function over the unit circle. To do this we simple observe that cos $\theta = ( z + 1 / z ) / 2$ , sin $\theta = ( z - 1 / z ) / ( 2 i )$ , and $d z = i z d \theta$ . Thus we have: 

$$
\int_ {0} ^ {2 \pi} R (\sin \theta , \cos \theta) d \theta = \int_ {S ^ {1}} R \left(\frac {1}{2 i} \left(z - \frac {1}{z}\right), \frac {1}{2} \left(z + \frac {1}{z}\right)\right) \frac {d z}{i z}.
$$

For example, for $0 < a < 1$ we have: 

$$
\int_ {0} ^ {2 \pi} \frac {d \theta}{1 + a ^ {2} - 2 a \cos \theta} = \int_ {S ^ {1}} \frac {i d z}{(z - a) (a z - 1)} = 2 \pi i (i / (a ^ {2} - 1)) = \frac {2 \pi}{1 - a ^ {2}}.
$$

Definite integrals 3: fractional powers of x. $\begin{array} { r } { \int _ { 0 } ^ { \infty } x ^ { a } R ( x ) d x , 0 < a < 1 } \end{array}$ R a rational function. 

For example, consider 

$$
I (a) = \int_ {0} ^ {\infty} \frac {x ^ {a}}{1 + x ^ {2}} d x.
$$

Let $f ( z ) = z ^ { a } / ( 1 + z ^ { 2 } )$ . We integrate out along $[ 0 , \infty )$ then around a large circle and then back along $[ 0 , \infty )$ . The last part gets shifted by analytic continuation of $x ^ { a }$ and we find 

$$
(1 - 1 ^ {a}) I (a) = 2 \pi i (\mathrm{Res} (f, i) + \mathrm{Res} (f, - i))
$$

and $\operatorname { R e s } ( f , i ) = i ^ { a } / ( 2 i )$ , Res $f , - i ) \ = \ ( - i ) ^ { a } / ( - 2 i )$ (since $x ^ { a } / ( 1 + x ^ { 2 } ) =$ $x ^ { a } / ( x - i ) ( x + i ) )$ . Thus, if we let $i ^ { a } = \omega = \exp ( \pi i a / 2 )$ , we have 

$$
I (a) = \frac {\pi (i ^ {a} - (- i) ^ {a})}{(1 - 1 ^ {a})} = \pi \frac {\omega - \omega^ {3}}{1 - \omega^ {4}} = \frac {\pi}{\omega + \omega^ {- 1}} = \frac {\pi}{2 \cos (\pi a / 2)}.
$$

For example, when $a = 1 / 3$ we get 

$$
I (a) = \pi / (2 \cos (\pi / 6)) = \pi / \sqrt {3}.
$$

Residues and infinite sums. The periodic function $f ( z ) = \pi \cot ( \pi z )$ has the following convenient properties: (i) it satisfies $f ( z ) = f ( z + 1 )$ ; (ii) It has simple poles with residue 1 for all $z \in \mathbb { Z } ,$ and no other poles; and (iii) it remains bounded as Im $z  \infty$ . From these facts we can deduce some remarkable properties: by integrating over a large rectangle $S ( R )$ , we find for $k \geq 2$ even, 

$$
0 = \lim _ {R \to \infty} \frac {1}{2 \pi i} \int_ {S (R)} \frac {f (z) d z}{z ^ {k}} = \mathrm{Res} (f (z) / z ^ {k}, 0) + 2 \sum_ {1} ^ {\infty} 1 / n ^ {k}.
$$

Thus we can evaluate the sum $\textstyle \sum 1 / { n ^ { 2 } }$ using the Laurent series 

$$
\begin{array}{r c l} \cot (z) & = & \frac {\cos (z)}{\sin (z)} = \frac {1 - z ^ {2} / 2 ! + z ^ {4} / 4 ! - \cdots}{z (1 - z ^ {2} / 3 ! + z ^ {4} / 5 ! - \cdots)} \\ & = & z ^ {- 1} (1 - z ^ {2} / 2! + z ^ {4} / 4! - \dots) (1 + z ^ {2} / 6 + 7 z ^ {4} / 3 6 0 + \dots) \\ & = & z ^ {- 1} (1 - z ^ {2} / 3 - z ^ {4} / 4 5 - \dots), \end{array}
$$

(using the fact that $( 1 / ( 3 ! ) ^ { 2 } - 1 / 5 ! = 7 / 3 6 0 )$ , which gives 

$$
f (z) = \pi \cot (\pi z) = z ^ {- 1} (1 - \pi^ {2} z / 2 - \pi^ {4} z ^ {3} / 4 5 - \dots).
$$

This shows Res $( f ( z ) / z ^ { 2 } , 0 ) = - \pi ^ { 2 } / 3$ and hence $\textstyle \sum { 1 / n ^ { 2 } } = \pi ^ { 2 } / 6$ . Similarly, $2 \zeta ( 2 k ) = - \operatorname { R e s } ( f ( z ) / z ^ { 2 k } , 0 )$ . For example, this justifies $\zeta ( 0 ) = 1 + 1 + 1 +$ $\cdots = - 1 / 2$ 

Little is known about $\zeta ( 2 k + 1 )$ . Ap´ery showed that $\zeta ( 3 )$ is irrational, but it is believed to be transcendental. 

We note that $\zeta ( s ) = \sum 1 / n ^ { s }$ is analytic for Re $s > 1$ and extends analytically to $\mathbb { C } - \{ 1 \}$ (with a simple pole at $s = 1 )$ . In particular $\zeta ( 0 )$ is well-defined. Because of the factorization $\zeta ( z ) = \prod ( 1 - 1 / p ^ { s } ) ^ { - 1 }$ , the behavior of the zeta function is closely related to the distribution of prime numbers. The famous Riemann hypothesis states that any zero of $\zeta ( s )$ with $0 < \mathrm { R e } s < 1$ satisfies Re $s = 1 / 2$ . It implies a sharp form of the prime number theorem, $\pi ( x ) = x / \log x + O ( x ^ { 1 / 2 + \epsilon } )$ 

The zeta function also has trivial zeros at $s = - 2 , - 4 , - 6 , . . . ,$ and $\zeta ( 0 ) =$ $- 1 / 2$ 

Power series for tan(x). The fact that the power series for $\tan ( x )$ is much hard to describe than the power series for $\sin ( x )$ and $\cos ( x )$ is almost always quietly skirted in calculus classes. In fact, the power series for $\tan ( x )$ and $\cot ( x )$ , and the value of the ζ-function at positive even integers, are all expressible in terms of the Bernoulli numbers, defined by 

$$
\sum_ {0} ^ {\infty} B _ {k} \frac {t ^ {k}}{k !} = \frac {t}{e ^ {t} - 1}.
$$

For example, we have 

$$
\cot (x) = \sum_ {0} ^ {k} B _ {2 k} \frac {(- 1) ^ {k} 4 ^ {k} x ^ {2 k - 1}}{(2 k) !}.
$$

The Bernoulli numbers themselves arise in the calculation of $\textstyle \sum _ { 1 } ^ { N } n ^ { k }$ Hardy’s paper on $\scriptstyle \int \sin ( x ) / x$ dx. We claim 

$$
I = \int_ {0} ^ {\infty} \frac {\sin x d x}{x} = \frac {\pi}{2}.
$$

Note that this integral is improper, i.e. it does not converge absolutely. Also, the function $f ( z ) = \sin ( z ) / z$ has no poles — so how can we apply the residue calculus? 

The trick is to observe that 

$$
- 2 i I = \lim _ {r \to 0} \int_ {r <   | x | <   1 / r} \frac {e ^ {i x} d x}{x}.
$$

We now use the fact that $| e ^ { i x + i y } | \leq e ^ { - y }$ to close the path in the upper halfplane, and conclude that 

$$
2 i I = \lim _ {r \to 0} \int_ {S ^ {1} (r) _ {+}} \frac {e ^ {i z} d z}{z}.
$$

(Here the semicircle is oriented counter-clockwise, as usual.) Since Res $( e ^ { i z } / z , 0 ) =$ 1, we find $2 i I = ( 2 \pi i ) ( 1 / 2 )$ and hence $I = \pi / 2$ 

Diferential operators. The operators $\partial$ and $\overline { { \partial } }$ extend naturally to maps from 1-forms to 2-forms; they satisfy, for any function $f , \ \partial ( f ( z ) d { \overline { { z } } } ) \ =$ $( \partial f ) d \overline { { { z } } } , \partial ( f ( z ) d z ) = 0$ . Then $d = \partial + { \overline { { \partial } } }$ on 1-forms as well. 

If we identify complex numbers with vectors, then for a real function u and a vector field $E = E _ { 1 } + i E _ { 2 }$ , we have 

$$
2 \overline {{\partial}} u = \nabla u \quad \text { and } \quad 2 \partial E = (\nabla \cdot E) + i (\nabla \times E).
$$

## 1.6 Harmonic functions

In this section we relate complex analytic functions — defined by the vanishing of a first order operator — to real harmonic functions, defined by the vanishing of of a second order operator. Harmonic functions can be defined on $\mathbb { R } ^ { n }$ and indeed on any Riemannian manifold, and they play a central role in diferential geometry and mathematical physics. 

Harmonic functions. $\mathrm { ~ A ~ } C ^ { 2 }$ real-valued function u on $\mathbb { R } ^ { n }$ is harmonic if 

$$
\Delta u = \sum {\frac {d ^ {2} u}{d x _ {i} ^ {2}}} = 0.
$$

Equivalently, we have 

$$
d * d u = 0,
$$

where ∗ is the Hodge star operator (satisfying dx<sub>i</sub> $\wedge * d x _ { i } = d x _ { 1 } \cdot \cdot \cdot d x _ { n } )$ (This formulation shows $\Delta u$ is naturally a volume form). 

In physical terms, $\nabla \cdot \nabla u = 0$ , and $d ^ { 2 } u = 0$ is equivalent to $\nabla \times \nabla u = 0$ ; i.e., u generates a volume preserving flow with zero curl (since it is a gradient flow). Laplaces’s equation says that u locally minimizes the Dirichlet energy $\int | \nabla u | ^ { 2 } d V$ 

In the case of $\mathbb { R } ^ { 2 } = \mathbb { C }$ , we have 

$$
4 \frac {d ^ {2} u}{d z d \overline {{z}}} = \Delta u.
$$

Thus $\Delta u$ is a constant multiple of the (1, 1)–form $\partial { \overline { { \partial } } } u = - { \overline { { \partial } } } \partial u$ 

Basic facts: 

1. If $f = u + i v$ is analytic, then $f , { \overline { { f } } } ,$ , u and v are harmonic. 

2. A function u is harmonic if $d u / d z$ is holomorphic. 

3. Any real-valued harmonic function u is locally the real part of a holomorphic function $f = u + i v$ Indeed, one can integrate ∂u to obtain an analytic function with $\partial f =$ ∂u. Then $\overline { { { \partial f } } } = \overline { { { \partial } } } u ;$ thus $d ( f + { \overline { { f } } } ) =$ du and so $u = f + { \overline { { f } } }$ up to an additive constant. The function v is called a harmonic conjugate of $u ;$ it is well–defined up to an additive constant. 

4. Thus any $C ^ { 2 }$ harmonic function is actually infinitely diferentiable. 

5. A harmonic function satisfies the mean-value theorem: $u ( p )$ is the average of $u ( z )$ over $S ^ { 1 } ( z , p )$ 

6. A harmonic function satisfies the maximum principle. (The real part of an analytic functions defines an open map to R.) 

7. If u is harmonic and f is analytic, then u ◦ f is also harmonic. 

8. A uniform limit of harmonic functions is harmonic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/ca6fc1800ce5f9522b519e58d2e73f43090581cb0039da8b6d6a1c1b717b8f64.jpg)



Figure 1. Orthogonal level sets.


Examples. The function $\operatorname { R e } ( z ^ { 3 } ) = x ^ { 3 } - 3 x y ^ { 2 }$ is a harmonic polynomial. The function $\operatorname { a r g } z$ is the harmonic conjugate of $\log | z |$ . This shows the harmonic conjugate may be multivalued. 

Orthogonality and harmonic conjugates. It is an important fact that the level sets of a pair of harmonic conjugates u and v are orthgonal. This follows, e.g. from the fact that $( u , v )$ are just the pullbacks of $( x , y )$ under the conformal map $f ( z ) = u + i v$ . More formally, their gradients satisfy 

$$
2 \overline {{{\partial}}} (u + i v) = 0 = \nabla u + i \nabla v,
$$

so in fact $\nabla v = i \nabla u$ 

The condition that u is harmonic is the same as saying that $i \nabla u = \nabla v$ for some v. Equivalently, it says that $d ( \overline { { { \partial } } } u ) = \partial \overline { { { \partial } } } u = 0$ 

Flows. Since the level sets of u and v are orthogonal, the area-preserving flow generated by $\nabla u$ follows the level sets of $v ,$ and vice-versa. A simple example is provided by polar coordinates, which give the level sets of u and v where log $| z | = u + i v$ . The area-preserving flows are rotation around the origin, and the radial flow at rate $1 / r$ through circles of radius r. 

See Figure 1 for another example, this time on $U = \mathbb { C } - \{ - 2 , 2 \}$ }, where the level sets are conics. These conics are the images of radial lines and circles under $f ( z ) = z + 1 / z \quad$ , so they are also locally level sets of harmonic functions. 

Electricity. It is often useful to think of the physics behind harmonic functions, namely the electric potential u associated to a charge distribution $\rho$ satisfies $\Delta u = \rho _ { ; }$ , and the corresponding electric field is given by $E = \nabla u$ Thus u is harmonic in the charge-free regions of space, and for a compact region $U ,$ the flux of E through $\partial U$ gives the amount of charge in $U$ 

The potential $u ( z ) = \log | z |$ represents a point charge at the origin, while $u ( z ) = \operatorname { R e } ( 1 / z )$ represents a dipole. The level sets of this section function are tangent circles at $z = 0$ , arising as the pullbacks of the level sets of $\operatorname { R e } ( z )$ under $z \mapsto 1 / z$ 

Harmonic extension. Here is one of the central existence theorems for harmonic functions. 

Theorem 1.40 There is a unique linear map $P : C ( S ^ { 1 } )  C ( \overline { { \Delta } } )$ such that $u = P ( u ) | _ { S ^ { 1 } }$ and $P ( u )$ is harmonic on $\Delta$ 

Proof. Uniqueness is immediate from the maximum principle. To see existence, observe that we must have $P ( \overline { { z } } ^ { n } ) = \overline { { z } } ^ { n }$ and $P ( z ^ { n } ) = z ^ { n }$ . Thus $P$ is well-defined on the span $S$ of polynomials in $z$ and ${ \overline { { z } } } ,$ and satisfies there $\| P ( u ) \| _ { \infty } = \| u \| _ { \infty }$ . Thus $P$ extends continuously to all of $C ( S ^ { 1 } )$ . Since the uniform limit of harmonic functions is harmonic, $P ( u )$ is harmonic for all $u \in C ( S ^ { 1 } )$ . ■ 

Poisson kernel. The map $P$ can be given explicit by the Poisson kernel. For example, $u ( 0 )$ is just the average of u over $S ^ { 1 }$ . We can also say $u ( p )$ is the expected value of $u ( z )$ under a random walk starting at $p$ that exits the disk at z. 

To find the Poisson kernel explicitly, suppose we have a δ-mass at $z = 1$ Then it should extend to a positive harmonic function u on $\Delta$ which vanishes along $S ^ { 1 }$ except at 1, and has $u ( 0 ) = 0$ . In turn, u should be the real part of an analytic function $f : \Delta  \mathbb { C }$ such that $f ( 0 ) = 1$ and Re $f | S ^ { 1 } = 0$ and f has a pole at $z = 1$ . Such a function is given simply by the M¨obius transformation $f : \Delta  U = \{ z : \mathrm { R e } z > 0 \}$ 

$$
f (z) = \frac {1 + z}{1 - z} = 1 + \sum_ {1} ^ {\infty} 2 z ^ {n}.
$$

Convolving, we find the analytic function with Re $f = u$ for a given $u \in$ $C ( S ^ { 1 } )$ is given by 

$$
F (z) = \frac {1}{2 \pi} \int_ {S ^ {1}} f (z / t) u (t) | d t |,
$$

and thus 

$$
u (r, \alpha) = \frac {1}{2 \pi} \int_ {S ^ {1}} P _ {r} (\alpha - \theta) u (\theta) d \theta ,
$$

where, for $z = r e ^ { i \theta }$ , we have 

$$
P _ {r} (\theta) = \mathrm{Re} f (z) = \frac {1 - | z | ^ {2}}{| 1 - z | ^ {2}} = \frac {1 - r ^ {2}}{1 - 2 r \cos \theta + r ^ {2}}.
$$

Relation to Fourier series. The above argument suggests that, to define the harmonic extension of $u ,$ we should just write $\begin{array} { r } { u ( z ) = \sum _ { - \infty } ^ { \infty } a _ { n } z ^ { n } } \end{array}$ on $S ^ { 1 }$ and then replace $z ^ { - n }$ by ${ \overline { { z } } } ^ { n }$ to get its extension to the disk. This actually works, and gives another approach to the Poisson kernel. 

In fact, the δ-function at $z = 1$ on $S ^ { 1 }$ is formally given by 

$$
\delta = \sum_ {- \infty} ^ {\infty} z ^ {n} = 1 + 2 \operatorname{Re} \sum_ {1} ^ {\infty} z ^ {n} = \operatorname{Re} f (z),
$$

and so its extension to $\Delta$ is given by 

$$
P _ {r} (\theta) = \frac {1}{1 - z} + \frac {1}{1 - \overline {{z}}} - 1,
$$

where $z = \exp ( i \theta )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/ff7f6218dc41ce68d0a78f3dfbb37fb805bbd5f4f2a5e1ac0d8c635bc865e4ee.jpg)



Figure 2. The Poisson kernel $P _ { r } ( \theta )$ for $r = 0 . 5 , 0 . 7 , 0 . 8$


Given $u \in C ( S ^ { 1 } )$ , it is not true, in general, that its Fourier series $\sum a _ { n } z ^ { n }$ converges for all $z \in S ^ { 1 }$ . However, it is true that this series converges in the unit disk and defines a harmonic function there. As we have seen, this harmonic function provides a continuous extension of u. This shows: 

Theorem 1.41 $I f u \in C ( S ^ { 1 } )$ has Fourier coeficients $a _ { n }$ , then for al $l z \in S ^ { 1 }$ we have 

$$
u (z) = \lim _ {r \to 1 -} \sum_ {- \infty} ^ {\infty} a _ {n} r ^ {| n |} z ^ {n}.
$$

(Here $\begin{array} { r } { a _ { n } = ( 1 / 2 \pi ) \int _ { S ^ { 1 } } u ( \theta ) \exp ( - n \theta ) | d \theta | . ) } \end{array}$ 

Abel summation. In general, we say S is the Abel sum of the series $\sum b _ { n }$ if $S = \mathrm { l i m } _ { r  1 - } \sum b _ { n } r ^ { n }$ . For example, 

$$
1 - 2 + 3 - 4 + \dots = \lim (1 - 2 r + 3 r ^ {2} - \dots) = \lim - 1 / (1 + r) ^ {2} = - 1 / 4.
$$

The result above shows the Fourier series of $f$ is Abel summable to the original function $f .$ 

Liouville’s theorem. Using the Poisson kernel, it is easy to see that a harmonic function u on C is the real part of an analytic function defined on all of $\mathbb { C }$ (this is true for any simply connected domain). From this one can deduce that a bounded harmonic function on C is constant. In fact we have: 

Theorem 1.42 Any positive harmonic function on $\mathbb { C }$ is constant. 

Proof. Write $u = { \mathrm { R e } } ( f )$ with $f$ analytic; then $f ( \mathbb { C } )$ is not dense in $\mathbb { C } ,$ so $f$ is constant. 

These results generalize to $\mathbb { R } ^ { n }$ , where other proofs are available. 

Laplacian as a quadratic form, and physics. Suppose $u , v \in C _ { c } ^ { \infty } ( \mathbb { C } )$ $- \ \mathrm { s o }$ u and v are smooth, real-valued functions vanishing outside a compact set. Then, by integration by parts, we have 

$$
\int_ {\Delta} \langle \nabla u, \nabla v \rangle = - \int_ {\Delta} \langle u, \Delta v \rangle = - \int_ {\Delta} \langle v, \Delta u \rangle .
$$

To see this using diferential forms, note that: 

$$
0 = \int_ {\Delta} d (u * d v) = \int_ {\Delta} (d u) (* d v) + \int_ {\Delta} u (d * d v).
$$

In particular, we have 

$$
\int_ {\Delta} | \nabla u | ^ {2} = - \int_ {\Delta} u \Delta u.
$$

Compare this to the fact that $\langle T x , T x \rangle = \langle x , T ^ { * } T x \rangle$ on any inner product space. Thus $- \Delta$ defines a positive-definite quadratic form on the space of smooth functions. 

The extension of u from $S ^ { 1 }$ to $\Delta$ is a ‘minimal surface’ in the sense that it minimizes $\int _ { \Delta } | \nabla u | ^ { 2 }$ over all possible extensions. Similarly, minimizing the energy in an electric field then leads to the condition $\Delta u = 0$ for the electrical potential. 

Probabilistic interpretation. Brownian motion is a way of constructing random paths in the plane $\left( \mathrm { o r } \ \mathbb { R } ^ { n } \right)$ . It leads to the following simply interpretation of the extension operator $P$ . Namely, given $p \in \Delta$ , one considers a random path $p _ { t }$ with $p _ { 0 } = p$ . With probability one, there is a first $T > 0$ such that $| p _ { T } | = 1$ ; and then one sets $u ( p ) = E ( u ( p _ { T } ) )$ . In other words, $u ( p )$ is the expected value of $u ( p _ { T } )$ at the moment the Brownian path exits the disk. 

Using the Markov property of Brownian motion, it is easy to see that $u ( p )$ satisfies the mean-value principle, which is equivalent to it being harmonic. It is also easy to argue that $| p _ { 0 } - p _ { T } |$ tends to be small when $p _ { 0 }$ is close to $S ^ { 1 }$ , and hence $u ( p )$ is a continuous extension of $u | S ^ { 1 }$ 

The Poisson kernel $( 1 / 2 \pi ) P _ { r } ( \theta ) d \theta$ gives the hitting density on $S ^ { 1 }$ for a Brownian path starting at $( r , 0 )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/77be71e5710b647d55b06df6932a76c4213c7f20e5623e971f8ab1779c0a6ea7.jpg)



Figure 3. Streamlines around a cylinder.


Hyperbolic geometry interpretation. Alternatively, $u ( z )$ is the expected value of $u ( p )$ and the endpoint of a random hyperbolic geodesic ray $\gamma$ in $\Delta$ with one vertex at z. (The angle of the ray in $T _ { z } \Delta$ is chosen at random in $S ^ { 1 } .$ ) 

Fluid flow around a cylinder. We begin by noticing that $f ( z ) = z + 1 / z \quad$ gives a conformal map from the region $ U \subset \mathbb { H }$ where $| z | > 1$ to H itself, sending the circular arc to [−2, 2]. Thus the level sets of Im $f = y ( 1 -$ $1 / ( x ^ { 2 } + y ^ { 2 } ) )$ describe fluid flow around a cylinder. Note that we are modeling incompressible fluid flow with no rotation, i.e. we are assuming the curl of the flow is zero. This insures the flow is given by the gradient of a function. 

Note that $f ( z )$ tends to the identity at infinity, but $| f ^ { \prime } ( z ) | = | 1 - 1 / z ^ { 2 } | \leq$ $1 + 1 / | z | ^ { 2 } \leq 2$ gets close to two near the top of the cylinder. Thus a flow line starting at the left at a small height $h$ and moving at unit speed is compressed to height $h / 2$ as it runs along the top of the cylinder, and moves at speed close to 2. 

Harmonic functions and the Schwarz reflection principle. Here is an application of harmonic functions that will be repeatedly used in geometric function theory. 

Let $U \subset \mathbb { C }$ be a region invariant under $z \mapsto { \overline { { z } } }$ . Suppose $f : U \to \mathbb { C }$ is continuous, 

$$
f (\overline {{z}}) = \overline {{f (z)}},\tag{1.3}
$$

and $f$ is analytic on $U _ { + } = U \cap \mathbb { I }$ H. We can then conclude that $f$ is analytic on $U$ . In particular, $f$ is analytic at each point of $U \cap \mathbb { R }$ 

Here is a stronger statement: 

Theorem 1.43 Suppose $f : U _ { + } \to \mathbb { C }$ is analytic and Im $f ( z ) \to 0$ as Im $z $ 0. Then $f$ extends to an analytic function on U satisfying (1.3). 

Proof. The statement is local, so we can assume $U = B ( p , r )$ where $p \in \mathbb R$ Let $f ( z ) = u ( z ) + i v ( z ) ;$ ; then v is harmonic on $U _ { + }$ and v extends continuously to the real axis, with $v ( x ) = 0$ . Extend v to U by $v ( \overline { { z } } ) = - v ( z )$ 

Now by the Poisson integral, $\left. v \right| S ^ { 1 } ( p , r )$ extends to a unique harmonic function $h$ on $B ( p , r )$ . By uniqueness, $h ( \overline { { z } } ) = - h ( z )$ , and hence h also vanishes on the real axis. Thus $h = v$ on $\partial U _ { + }$ . By the maximum principle, $h = v$ on $U _ { + }$ , and hence on $U$ . 

We are now done: by the existence of harmonic conjugates, there is some analytic function on $U$ with Im $F = v$ . But then Im $F = \operatorname { I m } f$ on $U _ { + }$ , so $F$ and $f$ difer by a real constant on $U _ { + }$ , which can be normalized to be zero. 

Example. Suppose $f ( z )$ is analytic on H and $f ( z ) \to 0$ along an interval in R. Then $f$ is identically zero. This extends the ‘isolated zero’ principle to the boundary of a region. 

Remark. One can replace $z \mapsto { \overline { { z } } }$ with reflection through any circle, or more generally with local reflection through a real-analytic arc. For example, we have: 

Theorem 1.44 Let $U \subset \Delta$ be a region and let $f : U \to \Delta ^ { * }$ be analytic. Suppose $| f ( z ) | \to 1$ as $| z | \to 1$ in U. Then $f$ extends to $U \cup \rho ( U )$ by Schwarz reflection, where $\rho ( z ) = 1 / \overline { { z } }$ 

Proof. We can assume that $U \subset \Delta ^ { * }$ since the extension issue is local along $S ^ { 1 }$ . Lift $f$ to an analytic map $\widetilde { f } : \widetilde { U } \to \mathbb { H }$ , using the universal covering map $\pi : \mathbb { H } \to \Delta ^ { * }$ given by $\pi ( z ) = e ^ { z }$ on the domain and range. Then Im ${ \widetilde f } ( z ) = \log | f ( \pi ( z ) ) | \to 0$ as $| \operatorname { I m } ( z ) | \to 0$ in $\widetilde { U } _ { \ell }$ , so we can apply the reflection principle in H to $\widetilde { f } .$ It then descends by periodicity to give the require extension of $f$ ■ 

## 1.7 Additional topics

Here we briefly mention some other classical topics in complex analysis. 

The Phragmen–Lindel¨of Theorems. These theorems address the following question. Suppose $f ( z )$ is an analytic function on the horizontal strip $U = \{ x + i y \ : \ a < y < b \}$ , and continuous on $\overline { U }$ . Can we assert that sup<sub>U</sub> $| f | = \operatorname* { s u p } _ { \partial U } | f | ?$ 

The answer is $^ { \mathrm { n o , } }$ in general. However, the answer is yes if $f ( x + i y )$ does not grow too rapidly as $| x |  \infty$ . In fact, this is a property of harmonic functions $u ( z )$ . The point is that if we truncate the strip to a rectangle by cutting along the lines where $| x | = R ,$ then the harmonic measure of the ends (as seen from a fixed point $z \in U )$ tends to zero exponentially fast. Thus if $| u ( x + i y ) | = O ( | x | ^ { n } )$ for some $n _ { \mathrm { : } }$ , we get the desired control. 

Runge’s theorem. Here is an interesting and perhaps surprising application of Cauchy’s formula. 

Let $K \subset \mathbb { C }$ be a compact set, let $C ( K )$ denote the Banach space of continuous functions with the sup-norm, and let $A ( K ) , R ( K )$ and $P ( K ) \subset$ $C ( K )$ denote the closures of the analytic, rational and polynomial functions. Note that all three of these subspaces are algebras. 

Example. For $K = S ^ { 1 }$ we have $R ( K ) = A ( K ) = C ( K )$ by Fourier series, but $P ( K ) \neq C ( K )$ , since $\begin{array} { r } { \int _ { S ^ { 1 } } p ( z ) d z = 0 } \end{array}$ for any polynomial. In particular, $1 / z \not \in P ( S ^ { 1 } )$ 

Remarkably, if we remove a small interval from the circle to obtain an arc $K = \exp [ 0 , 2 \pi - \epsilon ]$ , then $1 / z$ can be approximated by polynomials on $K$ 

Theorem 1.45 (Runge) For any compact set $K \subset \mathbb { C }$ we have $R ( K ) =$ $A ( K )$ , and $P ( K ) = A ( K )$ provided $\mathbb { C } - K$ is connected. 

Proof. For the first result, suppose $f ( z )$ is analytic on a smoothly bounded neighborhood $U$ of $K$ . Then we can write 

$$
f (z) = \frac {1}{2 \pi i} \int_ {\partial U} \frac {f (t) d t}{t - z} = \int_ {\partial U} F _ {z} (t) d t.
$$

Since $d ( z , \partial U ) \geq d ( K , \partial ) > 0$ , the functions $\{ F _ { z } \}$ range in a compact subset of $C ( \partial U )$ . Thus we can replace this integral with a finite sum at the cost of an error that is small independent of z. But the terms $f ( t _ { i } ) / ( t _ { i } - z )$ appearing in the sum are rational functions of $z ,$ so $R ( K ) = A ( K )$ 

The second result is proved by pole–shifting. By what we have just done, it sufices to show that $f _ { p } ( z ) = 1 / ( z - p ) \in P ( K )$ for every $p \notin K$ Let $E \subset \mathbb { C } - K$ denote the set of $p$ for which this is true. 

Clearly E contains all $p$ which are suficiently large, because then the power series for $f _ { p } ( z )$ converges uniformly on $K$ . Also E is closed by definition. To complete the proof, it sufices to show $E$ is open. 

The proof that E is open is by ‘pole shifting’. Suppose $p \in E , q \in B ( p , r )$ and $B ( p , r ) \cap K = \emptyset$ . Note that $f _ { q } ( z )$ is analytic on $\mathbb { C } - B ( p , r )$ , and tends to zero as $| z | \to \infty$ . Thus $f _ { q } ( z )$ can be expressed as a power series in $1 / ( z - p )$ 

$$
(z - q) ^ {- 1} = \sum_ {0} ^ {\infty} a _ {n} (z - p) ^ {- n} = \sum a _ {n} f _ {p} (z) ^ {n},
$$

convergent for $\left| z - p \right| > \left| z - q \right|$ , and converging uniformly on $K .$ . (Compare the expression 

$$
{\frac {1}{z - 1}} = \sum_ {n = 1} ^ {\infty} {\frac {1}{z ^ {n}}},
$$

valid for $| z | > 1 . )$ Since $( z - q ) ^ { - 1 } \to 0 { \mathrm { ~ a s ~ } } | z | \to \infty$ , only terms with $n \geq 0$ occur on the right. But $f _ { p } \in A ( K )$ by assumption, and $A ( K )$ is an algebra, so it also contains $f _ { p } ^ { n }$ . Thus $f _ { q } \in A ( K )$ as well. ■ 

Aside: Lavrentiev’s Theorem. It can be shown that if $\mathbb { C } - K$ is connected and K has no interior, then $A ( K ) = C ( K )$ . This is definitely false for a fat Swiss cheese: if ∂K is rectifiable and of finite length, then $\textstyle \int _ { \partial K } f ( z ) d z = 0$ for all $f$ in $A ( K )$ , and so $A ( K ) \neq C ( K )$ . For more details see [Gam]. 

Applications: pointwise convergence. Runge’s theorem can be used to show easily that there is a sequence of polynomials $f _ { n } ( z )$ that converge pointwise, but whose limit is not even continuous. Indeed, let $A _ { n } = [ 0 , n ]$ and let $B _ { 1 } \subset B _ { 2 } \subset \cdots$ · be an increasing sequence of compact sets such that $\bigcup B _ { n } = \mathbb { C } - [ 0 , \infty )$ . Then every $z \in \mathbb { C }$ eventually belongs to $A _ { n }$ or $B _ { n }$ . Let $f _ { n } ( z )$ be a polynomial, whose existence is guaranteed by Runge’s theorem, such that $| f _ { n } ( z ) | < 1 / n$ on $A _ { n }$ and $| f _ { n } ( z ) - 1 | < 1 / n$ on $B _ { n }$ . Then clearly lim $f _ { n } ( z ) = 0$ on $[ 0 , \infty )$ and lim $f _ { n } ( z ) = 1$ elsewhere. 

Applications: embedding the disk into afine space. Runge’s theorem can also be used to show there is a proper embedding of the unit disk into $\mathbb { C } ^ { 3 }$ . See [Re, §12.3]. 

## 1.8 Exercises

1. For $a , b \in \mathbb { C }$ , express $a { \bar { b } }$ in terms of the dot-product and cross-product of the vectors represented by a and b. 

2. Let $f ( z )$ be one-to-one and analytic on a neighborhood of the unit circle $S ^ { 1 } \subset \mathbb { C }$ . Relate $\int _ { S ^ { 1 } } \overline { { f ( z ) } } f ^ { \prime } ( z )$ dz to the area of the region enclosed by $f ( S ^ { 1 } )$ 

3. Compute $d f / d z$ and $d f / d { \overline { { z } } }$ for the map $f : \mathbb { C } \to \mathbb { C }$ given in polar coordinates by $f ( r , \theta ) = ( r ^ { \alpha } , n \theta ) , \alpha > 0 , n \in \mathbb { Z }$ 

4. Suppose $f ( z )$ is analytic. Compute $( d / d z ) ( d / d \overline { { z } } ) | f ( z ) | ^ { 2 }$ 

5. When is a polynomial $p ( x , y )$ expressible in the form 

$$
p (x, y) = f (x + i y) + g (x - i y),
$$

where $f$ and g are holomorphic? 

6. Let $f _ { 1 } , \ldots , f _ { n }$ be analytic functions on $\Delta .$ Suppose $\sum | f _ { i } ( z ) | ^ { 2 } = 1$ for all $z \in \Delta$ 

(i) Show all $f _ { i }$ are constant functions, by taking the Laplacian of both sides of this equation. 

(ii) Show all $f _ { i }$ are constant functions, by applying the maximum principle (or open mapping theorem) to suitable linear combinations of these functions. 

(iii) Let $H : \mathbb { C } ^ { n } \to \mathbb { R }$ be a strictly convex smooth function. Using method (i) or (ii), prove that if $H ( f _ { 1 } ( z ) , \dots , f _ { n } ( z ) )$ is constant on $\Delta$ then each function $f _ { i } ( z )$ is constant. 

7. Let $f _ { n }  f$ uniformly on compact subsets of an open connected set $\Omega \subset \mathbb { C }$ , where $f _ { n }$ is analytic, and $f$ is not identically equal to zero. Show if $f ( w ) = 0$ then we can write $w = \operatorname* { l i m } z _ { n }$ , where $f _ { n } ( z _ { n } ) = 0$ for all n suficiently large. 

8. Prove that the distributional derivative of $f ( z ) = 1 / z$ satisfies $d f / d { \overline { { z } } } =$ $C \delta _ { 0 }$ , and evaluate the constant $C .$ (Equivalently, show that 

$$
- \int_ {\mathbb {C}} f (z) (d \phi / d \overline {{z}}) | d z | ^ {2} = C \phi (0)
$$

for every $\phi \in C _ { 0 } ^ { \infty } ( \mathbb { C } ) . )$ 

9. Evaluate: 

$$
\int_ {- \infty} ^ {\infty} \frac {x ^ {6}}{(1 + x ^ {4}) ^ {2}} d x.
$$

10. Let $f : \mathbb { C } \to \mathbb { C }$ be analytic and let $U \subset \mathbb { C }$ be a bounded region. Suppose $| f ( z ) |$ is constant on $\partial U$ . Show that either $f$ is constant, or $f$ has a zero in $U$ . 

11. Compute the Laurent series centered at $z = 0$ such that 

$$
\sum_ {- \infty} ^ {\infty} a _ {n} z ^ {n} = \frac {1}{z (z - 1) (z - 2)}
$$

in the region $1 < | z | < 2$ 

12. Show for any polynomial $p ( z )$ there is $\mathrm { ~ a ~ } z$ with $| z | = 1$ such that $| p ( z ) - 1 / z | \geq 1$ 

13. Let $f : \mathbb { R } ^ { n + 1 }  \mathbb { R } ^ { n + 1 }$ be a continuous function, and suppose that $f$ does not vanish on the unit sphere $S ^ { n }$ . Define a map $F : S ^ { n } \to S ^ { n }$ by $F ( x ) = f ( x ) / | f ( x ) |$ . Prove that if F has nonzero degree, then $f$ has a zero in the unit ball. 

14. Let $p ( n )$ be the number of partitions of n into unequal parts. $( \operatorname { E . g . }$ $p ( 7 ) = 5$ because $7$ can be written as $7 , 1 + 2 + 4 , 1 + 6 , 2 + 5$ and $3 + 4 . )$ 

(i) Show that $\begin{array} { r } { f ( z ) = \prod _ { 1 } ^ { \infty } ( 1 + z ^ { n } ) } \end{array}$ defines an analytic function on $\Delta$ (ii) Show that $\begin{array} { r } { f ( z ) = \sum _ { 1 } ^ { \infty } p ( n ) z ^ { n } } \end{array}$ 

(iii) Show that $f ( z )$ cannot be analytically continued beyond the unit disk. (This means if $g ( z )$ is analytic on a connected domain $U \supset \Delta$ 2 and $f ( z ) = g ( z )$ on $\Delta$ then $U = \Delta . )$ 1 

15. Let $p ( z )$ be a polynomial of degree $d \geq 2$ , with distinct roots $r _ { 1 } , \ldots , r _ { d }$ Show that $\sum { 1 / p ^ { \prime } ( r _ { i } ) } = 0$ 

16. Let $E \subset \left( - 1 , 1 \right)$ be a compact set of zero linear measure, and let $f : \Delta - E \to \mathbb { C }$ be a bounded analytic function. Show that f extends to an analytic function on the whole disk. 

17. Let $f _ { n } ( z )$ be a sequence of polynomials such that $f _ { n } ( z ) \to f ( z )$ pointwise in C. Show there exists a dense, open set $U \subset \mathbb { C }$ such that $f | U$ is analytic. (You may quote the Baire Category theorem.) 

18. (a) Estimate log(2) by evaluating $S = \textstyle \sum _ { 0 } ^ { 5 } a _ { n }$ and $\begin{array} { r } { E = \sum _ { 0 } ^ { 5 } b _ { n } ( 1 / 2 ) ^ { n } } \end{array}$ where $\textstyle f ( x ) = \log ( 1 + x ) = \sum a _ { n } x ^ { n }$ and $\begin{array} { r } { g ( y ) = f ( y / ( 1 - y ) ) = \sum b _ { n } y ^ { n } } \end{array}$ How do these approximations compare to $\log ( 2 ) ?$ (Note: you may use the fact that $E = s _ { 5 } ( 0 ) . )$ ) 

(b) What is the radius of convergence of the power series for $g ( y ) \smash { \ ? }$ 

19. For each $n > 0$ , give an example of an analytic function $f : \Delta ^ { * } \to \mathbb { C }$ such that $( \mathrm { i } ) \ f$ is nowhere zero, (ii) $f$ has an essential singularity at $z = 0$ , and (iii) Res $\left( f ^ { \prime } / f , 0 \right) = n$ 

20. Consider the equation 

$$
\int_ {0} ^ {\infty} \frac {x ^ {\alpha} d x}{(1 + x ^ {2}) ^ {2}} = \frac {\pi (1 - \alpha)}{4 \cos \frac {1}{2} \pi \alpha}.
$$

Find the set of real α such that the integral above is absolutely convergent, and prove the equation above holds for all such α. 

21. Let $C ( R )$ be the circular arc defined by $| z | = R$ and $\operatorname { I m } ( z ) > 0$ . Prove that $\begin{array} { r } { \int _ { C ( R ) } ( e ^ { i z } / z ) d z  0 } \end{array}$ as $R \to \infty$ . (This is used in our calculation of $\begin{array} { r } { \int _ { 0 } ^ { \infty } \dot { \sin ( x ) } / { x } d x . ) } \end{array}$ 

22. Prove the identity 

$$
\int_ {0} ^ {2 \pi} \cos^ {2 n} \theta d \theta = 2 \pi \frac {1 \cdot 3 \cdot 5 \cdots (2 n - 1)}{2 \cdot 4 \cdot 6 \cdots (2 n)}
$$

by applying the residue theorem to $\textstyle \int _ { S ^ { 1 } } { \bigl ( } z + 1 / z { \bigr ) } ^ { 2 n } \ d z / z$ 

23. Given $w \in \mathbb { C }$ , find an explicit sequence $z _ { n }  0$ such that $e ^ { 1 / z _ { n } } \to w$ 

24. Compute the first four nonzero terms in the power series for $\tan ( z )$ at $z = 0$ by formally inverting the power series for tan $\begin{array} { r } { \mathrm { \Omega } _ { 1 } { } ^ { - 1 } ( z { } ) = \int d z { } / ( 1 + } \end{array}$ $z ^ { 2 } )$ 

25. Suppose a pair of analytic functions on a region U satisfy $| f ( z ) | =$ $| g ( z ) |$ . Prove that $f ( z ) = a g ( z )$ for some constant a with $| a | = 1$ 

26. Let $H _ { d } \subset \mathbb { C } [ x , y ]$ be the space of harmonic polynomials p that are homogeneous of degree $d .$ (Harmonic means $d ^ { 2 } p / d x ^ { 2 } + d ^ { 2 } p / d y ^ { 2 } = 0 . )$ Compute dim $H _ { d } ,$ give an explicit example of a nonzero polynomial $\begin{array} { r } { p ( x , y ) = \sum a _ { i j } x ^ { i } y ^ { j } \in H _ { d } } \end{array}$ , and show the $\mathbb { \oplus } H _ { d } | S ^ { 1 }$ spans a dense subset of $C ( S ^ { 1 } )$ , the space of continuous functions on the circle $S ^ { 1 } \subset \mathbb { C }$ with $\| f \| = \operatorname* { s u p } _ { S ^ { 1 } } \left| f ( z ) \right|$ |. Explain these results in terms of analytic functions. 

27. Let $f ( z )$ be an analytic function on $\Delta$ with $f ( 0 ) = 0$ and $\begin{array} { r } { \int _ { \Delta } | f ( z ) | ^ { 2 } \left| d z \right| ^ { 2 } < } \end{array}$ ∞. Prove that: 

$$
\int_ {\Delta} | \operatorname{Re} (f) | ^ {2} | d z | ^ {2} = \int_ {\Delta} | \operatorname{Im} (f) | ^ {2} | d z | ^ {2}
$$

28. Let $f ( z )$ be analytic in a region $U .$ , and suppose $\textstyle \int _ { U } | f ( z ) | | d z | ^ { 2 } < \infty$ Prove that there is a constant M such that for all $z \in U$ we have 

$$
| f (z) | \leq \frac {M}{d (z , \partial U) ^ {2}}.
$$

29. Use the preceding two problems to prove that a uniform limit of harmonic functions on a domain $U \subset \mathbb { C }$ is harmonic. 

30. Find a bounded harmonic function u : $\Delta $ R such that lim $\iota _ { r  1 } u ( r e ^ { i \theta } ) =$ 1 for $\theta \in ( 0 , \pi )$ and $= - 1$ for $\theta \in ( \pi , 2 \pi )$ 

31. Give an example of a bounded harmonic function u on the unit disk whose harmonic conjugate v is unbounded. 

32. Let $u : \overline { { \Delta } } $ R be a smooth function such that $\Delta u ( z ) > 0$ for all $z \in \Delta$ . Show that u satisfies the maximum principle. 

33. Give an example of an unbounded analytic function on the unit disk with the property that lim<sub>z</sub> $_ {  w } | f ( z ) | = 1$ for all $w \in S ^ { 1 }$ except $w = 1$ 

34. Given $R > 1$ let $A _ { R } = \{ z \ : \ 1 < | z | < R \}$ . Let $f : A _ { R }  A _ { S }$ be a bijective holomorphic map. Prove that $R = S$ . (Hint: apply Schwarz reflection to extend f to C<sup>∗</sup>.) 

35. Let $p ( z )$ be a polynomial of degree $d > 1$ . Show that the zeros of $p ^ { \prime } ( z )$ belong to the convex hull of the zeros of $p ( z )$ . (The convex hull of a set $E$ is the intersection of all the convex sets containing E.) 

Hint: consider $p ^ { \prime } ( z ) / p ( z )$ 

36. Define $u ( z )$ on $S ^ { 1 }$ by $u ( z ) = 1$ if $z ^ { 2 } \in \mathbb { H }$ and $u ( z ) = 0$ otherwise. Find a formula for the extension of u to a harmonic function on the disk, and draw the locus where $u ( z ) = 1 / 2$ . (The extension should be continuous on $\overline { { \Delta } }$ apart from finitely many points on $S ^ { 1 } .$ .) 

37. Prove that for any $p \geq 1$ , the set of analytic functions 

$$
\mathcal {F} = \left\{f: \Delta \rightarrow \mathbb {C}: \int | f (z) | ^ {p} | d z | ^ {2} \leq 1 \right\}
$$

is compact. That is, every sequence $f _ { n } \in \mathcal { F }$ has a subsequence converging uniformly on compact subsets of $\Delta .$ and $f = \operatorname* { l i m } f _ { n }$ belongs to $\mathcal { F }$ as well. 

38. Let $f ( z ) = \sum a _ { n } z ^ { n }$ be a power series with coeficients $a _ { n } \in \mathbb { Z }$ . Suppose that $f ( z )$ defines a bounded analytic function on the unit disk. Prove that f(z) is a polynomial. 

39. Let $U = \{ z \ : \ 0 < | z | < 1$ and $0 < \arg ( z ) < \alpha \}$ , where $0 < \alpha < 2 \pi$ Find a formula for an analytic homeomorphism $f : U \to \mathbb { H } .$ 

40. Compute 

$$
\int_ {| z | = 1 / 2} \frac {d z}{z \sin^ {2} (z)}.
$$

41. Let $f _ { n } : U \to \mathbb { C }$ be a sequence of analytic functions converging uniformly on compact sets to a nonconstant function $f : U \to \mathbb { C }$ . Assume the mappings $f _ { n } ( z )$ are at most d-to-1. Show the same is true of $f ( z )$ 

## 2 The simply-connected Riemann surfaces

In this section we discuss $\mathbb { C } , \widehat { \mathbb { C } }$ and $\mathbb { H } \cong \Delta$ from a geometric perspective. Riemann surfaces. A Riemann surface X is a connected complex 1- manifold. This means X is a Hausdorf topological space equipped with a family of charts which are homeomorphisms 

$$
\phi_ {i}: V _ {i} \to \mathbb {C},
$$

with $V _ { i } ~ \subset ~ \mathbb { C }$ an open region, such that $\bigcup \phi _ { i } ( V _ { i } ) = X$ and the transition functions $\phi _ { i } ^ { - 1 } \circ \phi _ { j }$ are analytic where defined. 

It then makes sense to discuss analytic functions on X, or on any open subset of X: we say $f$ is analytic if $f \circ \phi _ { i }$ is analytic for all i. 

We then obtain a sheafofrings ${ \mathcal { O } } _ { X }$ with ${ \mathcal { O } } _ { X } ( U )$ consisting of the analytic maps $f : U \to \mathbb { C }$ . From a more modern perspective, a Riemann surface is a connected Hausdorf ringed space $( X , { \mathcal { O } } _ { X } )$ that is locally isomorphic to $( \Delta , \mathcal { O } _ { \Delta } )$ . 

Aside from C and connected open sets $U \subset \mathbb { C }$ , the first interesting Riemann surface (and the basic example of a compact Riemann surface) is the Riemann sphere ${ \widehat { \mathbb { C } } } .$ . The map $f : { \widehat { \mathbb { C } } } - \{ 0 \} \to \mathbb { C }$ given by $f ( z ) = 1 / z$ provides a chart near infinity. The second class of examples come from the complex tori $X = \mathbb { C } / \Lambda$ , where $\Lambda \cong \mathbb { Z } ^ { 2 }$ is a discrete subgroup of $( \mathbb { C } , + )$ . Charts are provided by the covering map $\mathbb { C } \to X$ 

Maps. The space of Riemann surfaces forms a category with the analytic maps $f : X \to Y$ as morphisms. A map is analytic if it gives a locally analytic map on $\mathbb { C }$ in all charts; equivalent, $f$ is analytic if $f$ is continuous and $f ^ { * } ( { \mathcal { O } } _ { Y } )$ is a subsheaf of ${ \mathcal { O } } _ { X }$ 

Meromorphic functions. A meromorphic function on X is an analytic map $f : X \to { \widehat { \mathbb { C } } }$ that is not identically ∞. Equivalently, $f ( z )$ is meromorphic if it can be locally written as a quotient of two holomorphic functions, not both zero. The sheaf of meromorphic functions is denoted M. Its construction from O is one of the most basic examples of sheafification. 

Since X is connected, the ring ${ \mathcal { M } } ( X )$ (also denoted $\mathbb { C } ( X ) )$ of all meromorphic functions on X forms a $~ \ f e l d ,$ and the ring $\mathcal O ( X )$ of all analytic functions forms an integral domain. 

We will see that $\mathcal { M } ( \widehat { \mathbb { C } } ) = \mathbb { C } ( z )$ , while ${ \mathcal { O } } ( { \widehat { \mathbb { C } } } ) = \mathbb { C }$ , so not every meromorphic function is a quotient of holomorphic functions. We will see that $\mathcal { O } ( \mathbb { C } )$ is much wilder (it contains exp(exp z), etc.), and yet $\mathcal { M } ( \mathbb { C } )$ is the field of fractions of $\mathcal O ( \mathbb C )$ 

Proper maps. An analytic map $f : X \to Y$ is proper if $f ^ { - 1 }$ sends compact sets to compact sets. This is equivalent to the condition that $f ( z _ { n } ) \to \infty$ whenever $z _ { n } \to \infty$ 

Proper analytic maps $f : X \to Y$ are the ‘tamest’ maps between Riemann surfaces. For example, they have the following properties: 

1. If $f$ is not constant, it is surjective. 

2. If $f ^ { \prime }$ never vanishes, then $f$ is a covering map. 

3. If $f ^ { \prime }$ never vanishes and Y is simply-connected, then $f$ is an isomorphism. 

Note that if X is compact, then every holomorphic map $f : X \to Y$ is proper, and hence every nonconstant $f : X \to Y$ is surjective. 

Degree. For a proper holomorphic map $f : X \to Y$ , the number of points in $f ^ { - 1 } ( z )$ , counted with multiplicity, is independent of $z .$ . This number is called the (topological) degree of $f .$ In the case $X = Y = \mathbb { C }$ , it is the same as the degree of the polynomial $f .$ 

Example. A polynomial $f : \mathbb { C } \to \mathbb { C }$ is a proper map, with its topological degree equal to its algebraic degree. The entire function exp : $: \mathbb { C } \to \mathbb { C }$ is not proper, since it omits the point 0. 

Classification. In principle, the classification of Riemann surfaces is completed by the following result: 

Theorem 2.1 (The Uniformization Theorem) Every simply-connected Riemann surface is isomorphic to $\mathbb { H } , \mathbb { C } o r \widehat { \mathbb { C } }$ 

Then by the theory of covering spaces, an arbitrary Riemann surface satisfies $X \cong { \widehat { \mathbb { C } } } , X = \mathbb { C } / \Gamma , { \mathrm { o r ~ } } X = { \widehat { \mathbb { C } } } / \Gamma$ , where Γ is a group of automorphisms. Such Riemann surfaces are respectively elliptic, parabolic and hyperbolic. Their natural metrics have curvatures 1, 0 and −1. 

In this section we will discuss each of the simply-connected Riemann surfaces in turn. We will discuss their geometry, their automorphisms, and their proper endomorphisms. 

## 2.1 The complex plane

Theorem 2.2 An analytic function $f : \mathbb { C } \to \mathbb { C }$ is proper $i f f ( z )$ is a nonconstant polynomial. 

Proof. Clearly a polynomial of positive degree is proper. Conversely, if f is proper, then $f$ has finitely many zeros, and so no zeros for $| z | >$ some $R .$ Then $g ( z ) = 1 / f ( 1 / z )$ is a nonzero, bounded analytic function for $0 <$ $| z | < R$ . Consequently $g ( z )$ has a zero of finite order at $z ~ = ~ 0$ . This gives $| g ( z ) | \geq \epsilon | z | ^ { n }$ , and hence $| f ( z ) | \leq M | z | ^ { n }$ . By Cauchy’s bound, f is a polynomial. ■ 

To say $f : \mathbb { C } \to \mathbb { C }$ is proper is the same as to say that $f$ extends to a continuous function $F : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ . The same argument shows, more generally, that if $f : X \to Y$ is a continuous map between Riemann surfaces, and f is analytic outside a discrete set $E \subset X$ , then f is analytic. 

Corollary 2.3 The automorphisms of C are given by the afine maps of the form $ f ( z ) = a z + b ;$ , where $a \in \mathbb { C } ^ { * }$ and $b \in \mathbb { C }$ 

Thus $\operatorname { A u t } ( \mathbb { C } )$ is a solvable group. If $f \in \operatorname { A u t } ( \mathbb { C } )$ is fixed-point free, then it must be a translation. This shows: 

Corollary 2.4 Any Riemann surface covered by C has the form $X = \mathbb { C } / \Lambda$ where Λ is a discrete subgroup of $( \mathbb { C } , + )$ 

Example. We have $\mathbb { C } / ( z \mapsto z + 1 ) \cong \mathbb { C } ^ { * }$ ; the isomorphism is given by $\pi ( z ) = \exp ( 2 \pi i z )$ 

Metrics. A conformal metric on a Riemann surface is given in local coordinates by $\rho = \rho ( z ) \left| d z \right|$ . We will generally assume that $\rho ( z ) \ge 0$ and $\rho$ is continuous, although metrics with less regularity are also useful. 

A conformal metric allows one to measure lengths of arcs, by 

$$
L (\gamma , \rho) = \int_ {\gamma} \rho = \int_ {a} ^ {b} \rho (\gamma (t)) | \gamma^ {\prime} (t) | d t;
$$

and areas of regions, by 

$$
A (U, \rho) = \int_ {U} \rho^ {2} = \int_ {U} \rho^ {2} (z) | d z | ^ {2} = \int_ {U} \rho^ {2} (z) d x d y.
$$

Metrics pull back under analytic maps by the formula: 

$$
f ^ {*} (\rho) = \rho (f (z)) | f ^ {\prime} (z) | | d z |,
$$

and satisfy natural formulas such as 

$$
L (\gamma , f ^ {*} \rho) = L (f (\gamma), \rho)
$$

(so long as $f ( \gamma )$ is understood as the parameterized path $\gamma \circ f )$ 

A metric allows us to intrinsically measure the size of the derivative a map $f : ( X _ { 1 } , \rho _ { 1 } ) \to ( X _ { 2 } , \rho _ { 2 } )$ : it is given by 

$$
\| D f \| = \frac {| f ^ {\prime} (z) | \rho_ {2} (f (z))}{\rho_ {1} (z)} = \frac {f ^ {*} \rho_ {2}}{\rho_ {1}}.
$$

We have $\| D f \| \equiv 1$ if f is a local isometry. 

Flat metrics. The Euclidean metric on the plane is given by $\rho = | d z |$ Since $| d z |$ is Λ-invariant, we find: 

Theorem 2.5 Every Riemann surface covered by C admits a complete flat metric, unique up to scale. 

For example, on $\mathbb { C } ^ { * } \cong \mathbb { C } / \mathbb { Z }$ we have the cylindrical metric $\rho = | d z | / | z |$ Every circle $| z | = r$ has length 2π in this metric. 

Cone metrics. Consider the metric $\rho = | z | ^ { \alpha } | d z | / | z |$ on C. We claim this is a flat metric, making the origin into a cone point of total angle $\theta = 2 \pi \alpha$ 

To see this is plausible, note that the unit ball $B ( 0 , 1 )$ has radius $R =$ $\textstyle \int _ { 0 } ^ { 1 } t ^ { \alpha } d t / t = 1 / \alpha$ , and circumference $C = 2 \pi$ , so $C / R = 2 \pi \alpha$ 

Alternatively, let $f ( z ) = z ^ { n }$ . Then we find 

$$
f ^ {*} (\rho) = | z | ^ {n \alpha} n | d z | / | z | = n | d z |
$$

if $\alpha = 1 / n$ . Thus the case $\alpha = 1 / n$ gives the quotient metric on $( \mathbb { C } , n | d z | ) / \langle \zeta _ { n } \rangle$ where $\zeta _ { n } = \exp ( 2 \pi i / n )$ 

Orbifold quotients. We can also take the quotient of $\mathbb { C }$ by the infinite dihedral group, $D _ { \infty } = \langle z + 2 \pi , - z \rangle \subset { \mathrm { A u t } } \mathbb { C }$ . The result is $\mathbb { C }$ itself, which the quotient map given by $f ( z ) = \cos ( z )$ 

Closely related is the important map $C : \mathbb { C } ^ { * } \to \mathbb { C }$ given by 

$$
C (z) = \frac {z + z ^ {- 1}}{2}
$$

This degree two map gives the orbifold quotient of $\mathbb { C } ^ { * }$ by $z \mapsto 1 / z$ . It gives an intermediate covering space to the one above, if we regard $\mathbb { C } ^ { * }$ as $\mathbb { C } / \mathbb { Z }$ 

The map π sends circles to ellipse and radial lines to hyperboli, with foci $[ - 1 , 1 ]$ . In fact all conics with these foci arise in this way. (See Figure 1.) 

There is a unique (singular) metric $\rho$ on $\mathbb { C }$ such that $f ^ { * } ( \rho ) ~ = ~ | d z |$ namely: 

$$
\rho = \frac {| d z |}{| 1 - z ^ {2} | ^ {1 / 2}}.
$$

To check this, note we have: 

$$
f ^ {*} (\rho) = | \sin (z) | / | 1 - \cos^ {2} (z) | ^ {1 / 2} = 1.
$$

Note also that the length of $[ - 1 , 1 ]$ in the $\rho \mathrm { - }$ metric is given by $\int _ { - 1 } ^ { 1 } ( 1 ~ -$ $x ^ { 2 } ) ^ { - 1 / 2 } d x = \pi$ 

The quotient space $\mathbb { C } / D _ { \infty }$ is an orbifold, i.e. a space which is locally modeled on a quotient of the plane by a rotation. It has cone points of type 2 and $z = \pm 1$ . A loop around a cone point of order n has order $n$ in the orbifold fundamental group, so $\pi _ { 1 } ( X ) = \mathbb { Z } / 2 * \mathbb { Z } / 2$ 

In general, by broadening the scope of covering spaces and deck groups to include orbifolds and maps with fixed points, we enrich the supply of Euclidean (and other) Riemann surfaces. For example, the $( 3 , 3 , 3 )$ orbifold is also Euclidean — it is the double of an equilateral triangle. 

Chebyshev polynomials. Let us study the degree two map $C : \mathbb { C } ^ { * } \to \mathbb { C }$ in more detail. 

Since $C ( z ^ { n } ) = C ( z ^ { - n } )$ , there is a polynomial $T _ { n }$ such that 

$$
T _ {n} (C (z)) = C (z ^ {n}) = C _ {n} (z).
$$

These are the Chebyshev polynomials; they are given by $T _ { 1 } ( z ) = z , T _ { 2 } ( z ) =$ $2 z ^ { 2 } - 1 , T _ { 3 } ( z ) = 4 z ^ { 3 } - 3 z , P _ { 4 } ( z ) = 8 z ^ { 4 } - 8 z ^ { 2 } + 1$ , etc. 

Cosine and trace. The Chebyshev polynomials give the multiple angle formulas for cosine: since for $z = e ^ { i \theta }$ we have $C ( z ) = \cos \theta$ , it follows that 

$$
T _ {n} (\cos \theta) = \cos (n \theta).
$$

By the same token, we have 

$$
T _ {n} (\operatorname{tr} A / 2) = \operatorname{tr} A ^ {n} / 2
$$

for all $A \in \mathrm { S L } _ { 2 } ( \mathbb { C } )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/d5306a9d52d900e1bb774847430840d6d3755f1988e61baa94ce04d95ee3f27a.jpg)



Figure 4. The cubic Chebyshev polynomial $T _ { 3 } ( x )$


Since $z ^ { n }$ preserves circles and radial lines, and its Julia set is $S ^ { 1 }$ , we find: 

Theorem 2.6 The polynomials $T _ { n } ( z )$ preserve the hyperbolas and ellipses with foci $a t \pm 1$ , and its Julia set is $[ - 1 , 1 ]$ 

The maps $z ^ { n }$ and $T _ { n } ( z )$ are the only polynomials with smooth Julia sets. Sine formulas. It is natural also to introduce the rational function on $\mathbb { C } ^ { * }$ defined by 

$$
S (z) = \frac {z - z ^ {- 1}}{2 i},
$$

so that $( C ( z ) , S ( z ) ) = ( \cos \theta , \sin \theta )$ when $z = \exp ( i \theta )$ . Note that $S ( 1 / z ) =$ $- S ( z )$ . It is straightforward to see that we can find a second sequence of polynomials $U _ { n } ( C )$ satisfying 

$$
U _ {n} (C (z)) S (z) = S \left(z ^ {n}\right).
$$

For example, $U _ { 2 } ( z ) = 2 z$ and $U _ { 3 } ( z ) = 4 z ^ { 2 } - 1$ . (It is more common to index $U _ { n } ( z )$ by its degree, which is $n - 1 . )$ Since $\cos ^ { 2 } ( n \theta ) + \sin ^ { 2 } ( n \theta ) = 1$ , we have: 

Theorem 2.7 For all $n \geq 1$ and all $C \in \mathbb { C }$ , we have 

$$
T _ {n} (C) ^ {2} - (C ^ {2} - 1) U _ {n} (C) = 1.
$$

Units and Pell’s equation. To explain the preceding equation more conceptually, let us consider the quadratic extension of rings $B / A$ , where 

$$
A = \mathbb {C} [ C ] \quad \text { and } \quad B = \mathbb {C} [ C, S ] / (C ^ {2} + S ^ {2} = 1).
$$

Note that $A \cong \mathcal { O } ^ { \mathrm { a l g } } ( \mathbb { C } )$ and 

$$
B \cong \mathcal {O} ^ {\mathrm{alg}} (\mathbb {C} ^ {*}) \cong \mathbb {C} [ z, 1 / z ],
$$

where $z = C + i S$ . The main diference in these rings is their units: we have $A ^ { * } = \mathbb { C } ^ { * }$ while 

$$
B ^ {*} = \mathbb {C} ^ {*} z ^ {\mathbb {Z}}.
$$

We can regard B as the extension $A [ \sqrt { D } ]$ , where $D = C ^ { 2 } - 1 ;$ then the preceding theorem shows that $( T _ { n } , U _ { n } )$ are solutions to Pell’s equation, 

$$
p ^ {2} - D q ^ {2} = 1,
$$

which gives the norm from B to A and describes the units in B of the form $\epsilon = p + q \sqrt { D }$ . In our case, $\sqrt { D } = i S$ , and 

$$
\epsilon^ {n} = z ^ {n} = T _ {n} (C) + i U _ {n} (C) S.
$$

(A similar discussion can be pursued for all hyperelliptic curves, using an algorithm due ot Abel.) 

The classical solutions to Pell’s equation arise when $D \in \mathbb { Z }$ and describe the units of norm 1 in $\mathbb { Z } [ { \sqrt { D } } ]$ , which form a cyclic group. For example, when $D = 3$ this group is generated by $\epsilon = 2 + \sqrt { 3 }$ . These solutions can be very large, even when D has only moderate size, and are responsible for the enormous numbers arising in Archimedes’ cattle problem. 

Solving the cubic. Complex algebra finds its origins in the work of Cardano et al on solving cubic polynomial equations. Remarkably, complex numbers intervene even when the root to be found is real. 

One can always make a simple transformation of the form $x \mapsto x +$ c to reduce to the form 

$$
x ^ {3} + a x + b = 0.
$$

One can further replace x with cx to reduce to the form 

$$
x ^ {3} - 3 x = b.
$$

Thus the solution to the cubic involves inverting a single cubic function $P _ { 3 } ( z ) = z ^ { 3 } - 3 z$ 

Now observe that $P _ { 3 } ( z + 1 / z ) = z ^ { 3 } + 1 / z ^ { 3 } ;$ i.e., $P _ { 3 } ( z )$ is a rescaling of the Chebyshev polynomial $T _ { 3 } ( z )$ . Thus, to solve $P _ { 3 } ( x ) = a$ , we just write $a = y + 1 / y$ (by solving a quadratic equation), and then we have $x = y ^ { 1 / 3 } + y ^ { - 1 / 3 }$ 

Classification of polynomials. Let us say $p ( z )$ is equivalent to $q ( z )$ is there are $A , B \in \operatorname { A u t } ( \mathbb { C } )$ such that $B p ( A z ) = q ( z )$ . Then every polynomial is equivalent to one which is monic and centered (the sum of its roots is zero). Every quadratic polynomial is equivalent to $p ( z ) = z ^ { 2 }$ 

The reasoning above shows, every cubic polynomial with distinct critical points is equivalent to $P _ { 3 } ( z ) = z ^ { 3 } - 3 z$ . Otherwise it is equivalent to $z ^ { 3 }$ But for degree 4 polynomials we are in new territory: the cross-ratio of the 3 critical points, together with infinity, is an invariant. 

It is a famous fact (proved using Galois theory) that a general quintic polynomial (with integral coeficients) cannot be solved by radicals. 

## 2.2 The Riemann sphere

We now turn to the Riemann sphere ${ \widehat { \mathbb { C } } } = \mathbb { C } \cup \{ \infty \}$ . We will examine the sphere from several perspectives: as a Riemann surface, as a round sphere, as the projectively line, and as the boundary of hyperbolic space. 

The projective line. We have a natural projection 

$$
\pi : \mathbb {C} ^ {2} - \{(0, 0) \} \to \widehat {\mathbb {C}} \cong \mathbb {P} ^ {1}
$$

given by $\pi ( z _ { 0 } , z _ { 1 } ) = z _ { 0 } / z _ { 1 } ;$ it records the slope of each line. This gives a natural identification of $\widehat { \mathbb { C } }$ with the projective line $\mathbb { P } ^ { 1 }$ , i.e. the space of lines in $\mathbb { C } ^ { 2 }$ 

Aside: Some topology of projective spaces. The real projective plane $\mathbb { R } \mathbb { P } ^ { 2 }$ is the union of a disk and a M¨obius band. The natural map $p : \mathbb { C } ^ { 2 } - \{ ( 0 , 0 ) \} $ $\widehat { \mathbb { C } }$ factors through the Hopf map $S ^ { 3 }  S ^ { 2 }$ , whose fibers have linking number one. This map generates $\pi _ { 3 } ( S ^ { 2 } )$ 

The topological degree of $f ( z ) = P ( z ) / Q ( z )$ , assuming $\operatorname* { g c d } ( P , Q ) = 1$ in $\mathbb { C } [ z ]$ , is max(deg $P , \deg Q )$ 

$$
f: \widehat {\mathbb {C}} \to \widehat {\mathbb {C}}
$$

by $f ( z ) = P ( z ) / Q ( z )$ , as can be verified by looking in charts near $\infty .$ 

M¨obius transformations. So long as $a d - b c \neq 0$ , the map $f ( z ) =$ $( a z + b ) / ( c z + d )$ defines an automorphism of ${ \widehat { \mathbb { C } } } .$ Its inverse can be found by inverting the matrix $\textstyle { \left( \begin{array} { l } { a \ b } \\ { c \ d } \end{array} \right) }$ . In fact, the map π above transports the linear action of $\mathrm { S L _ { 2 } ( \mathbb { C } ) }$ on $\mathbb { C } ^ { 2 }$ to the fractional linear action of $\mathrm { P S L _ { 2 } ( C ) }$ on $\widehat { \mathbb { C } }$ . 

Theorem 2.8 We have $\mathrm { A u t } ( \widehat { \mathbb { C } } ) = \mathrm { P S L _ { 2 } } ( \mathbb { C } )$ 

Proof. Given $f \in \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ , pick $g \in \mathrm { { P S L } _ { 2 } ( \widehat { \mathbb { C } } ) }$ so $g ( f ( \infty ) ) = \infty$ . Then $g \circ f \in \operatorname { A u t } ( \mathbb { C } ) \subset \operatorname { P S L 2 } ( \mathbb { C } )$ , so $f \in \mathrm { P S L } _ { 2 } ( \mathbb { C } )$ ■ 

Corollary 2.9 The action of $\operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ is uniquely triply-transitive: any distinct triple $o f$ points can be sent to $( 0 , 1 , \infty )$ by a unique M¨obius transformation. 

Corollary 2.10 The group $\mathrm { P S L _ { 2 } ( C ) }$ is isomorphic, as a complex manifold, to the space of distinct triples of points on $\widehat { \mathbb { C } }$ 

Rational maps. Note that every analytic map $f : { \widehat { \mathbb { C } } }  { \widehat { \mathbb { C } } }$ is proper, because $\widehat { \mathbb { C } }$ is compact. We can also describe these maps very simply. 

Theorem 2.11 Every analytic map $f : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ is given by a rational map $f ( z ) = P ( z ) / Q ( z )$ 

Proof. The result is clear if $f$ is constant. Otherwise, $f$ has finitely many poles $p _ { 1 } , \ldots , p _ { n }$ in C. Let $g _ { i } ( z ) = a _ { i } / ( z - p _ { i } ) ^ { b _ { i } } + \cdot \cdot \cdot$ · be the Laurent tail of $f$ at $p _ { i }$ . Then $f - \sum g _ { i } ( z )$ has no poles, hence it is equal to a polynomial (if $f ( \infty ) = \infty )$ or a constant $( \mathrm { i f } \ f ( \infty )$ is finite)). It follows that $f ( z )$ is a rational function. ■ 

Classification of automorphisms up to conjugacy. There is a natural map tr : $\mathrm { P S L _ { 2 } ( C ) } \to \mathbb { C } / \langle \pm 1 \rangle$ . This is clearly a class function (it is constant on conjugacy classes), and in fact the conjugation class is almost determined by this map. Namely we have the following classes: 

(1) The identity map, $\operatorname { t r } ( A ) = \pm 2$ 

(2) Parabolics, $A ( z ) = z + a ; \operatorname { t r } ( A ) = \pm 2$ 

(3) Elliptics: $A ( z ) = e ^ { i \theta } z ; \operatorname { t r } ( A ) = 2 \cos \theta / 2 \in [ - 2 , 2 ] .$ 

(4) Hyperbolics: $A ( z ) = e ^ { t } z , \mathrm { R e } t \neq 0 ; \mathrm { t r } ( A ) = 2 \cosh ( t / 2 )$ 

Note that a M¨obius transformation (other than the identity) either has two simple fixed points, or a single fixed point of multiplicity two. The fixed points of A correspond to its eigenvectors on $\mathbb { C } ^ { 2 }$ 

Note also that all these elements, except for irrational elliptics, generate discrete subgroups of $\operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ 

If A has eigenvalues $\lambda ^ { \pm 1 }$ , then $\operatorname { t r } ( A ) = \lambda + 1 / \lambda$ . Our previous analysis of this map shows, for example, that the traces of matrices a given value for $| \lambda |$ correspond to an ellipse with foci $\pm 2$ 

Cross-ratios. The cross-ratio is an invariant of ordered 4-tuples of points, characterized by the conditions that $[ a ~ : ~ b ~ : ~ c ~ : ~ d ] ~ = ~ [ g a ~ : ~ g b ~ : ~ g c ~ : ~ g d ]$ for all $g \in \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ , and $[ 0 : 1 : \infty : \lambda ] = \lambda \in \widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ . The crossratio gives an explicit isomorphism between the moduli space $\mathcal { M } _ { 0 , 4 }$ and the triply-punctured sphere. 

Stereographic projection. There is a geometric identification between the unit sphere $S ^ { 2 } \subset \mathbb { R } ^ { 3 }$ and the Riemann sphere $\widehat { \mathbb { C } }$ in which the north pole N becomes ∞ and the rest of the sphere is projected linearly to $\mathbb { C } = \mathbb { R } ^ { 2 } \times \{ 0 \}$ 

Theorem 2.12 Stereographic projection is a conformal map that sends circles to circles. 

Proof of conformality. Consider two vectors at a point $p \neq N$ on $S ^ { 2 }$ Construct a pair of circles tangent to these vectors at p and passing through N. Then these circles meet in the same angles at p and N. On the other hand, each circle is the intersection of the sphere with a plane. These planes meet C in the same angle they meet a plane tangent to the sphere at the north pole N. Thus stereographic projection preserves angles. ■ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/07ea87a0c0e0e735decb0f65ab725e68558cc07c7fa365a1259223ce05214053.jpg)



Figure 5. Stereographic projection on $S ^ { 1 }$


Theorem 2.13 The Euclidean metric on $S ^ { 2 }$ is transported, by stereographic projection, to the metric $2 | d z | / ( 1 + | z | ^ { 2 } )$ on ${ \widehat { \mathbb { C } } } .$ 

Proof. Reducing dimensions by one, we obtain the stereographic projection $p : S ^ { 1 } - N \to \mathbb { R }$ . If $\theta \in [ - \pi , \pi ]$ is the angle on the sphere normalized so $\theta ( N ) = \pi$ , then we find $x = p ( \theta ) = \tan ( \theta / 2 )$ . Thus $d x \ =$ $( 1 / 2 ) \sec ^ { 2 } ( \theta / 2 ) d \theta = ( 1 / 2 ) ( 1 + x ^ { 2 } ) d \theta$ , which gives $d \theta = 2 d x / ( 1 + x ^ { 2 } )$ . The case of $S ^ { 2 }$ follows by conformality and rotation invariance. 

The unitary point of view. Here is an alternative perspective on the spherical metric. Let $\langle v , w \rangle = v _ { 0 } \overline { { w } } _ { 0 } + v _ { 1 } \overline { { w } } _ { 1 }$ be the usual Hermitian metric on $\mathbb { C } ^ { 2 }$ . Define the angle θ between two lines $\mathbb { C } v , \mathbb { C } w \subset \mathbb { C } ^ { 2 }$ by 

$$
\cos (\theta / 2) = \frac {| \langle v , w \rangle |}{| v | | w |}.\tag{2.1}
$$

This $\theta$ agrees with the spherical distance on ${ \widehat { \mathbb { C } } } .$ . (To check this, consider the points 1 and $\exp ( i \alpha )$ in $S ^ { 1 }$ . Their spherical distance is $\alpha ,$ , and if we set $v = [ 1 , 1 ]$ and $w = [ e ^ { i \dot { \alpha } / 2 } , e ^ { - i \alpha / 2 } ]$ , then $| v | | w | = 2$ and $\langle v , w \rangle = 2 \cos ( \alpha / 2 ) . )$ Exercise. What is the distance, in the spherical metric, from 1 to $1 + i ?$ For [1 : 1] and $[ 1 + i : 1 ]$ we get 

$$
\cos \theta / 2 = \sqrt {5} / \sqrt {6},
$$

and hence $\theta = 2$ arccos $( \sqrt { 5 / 6 } ) \approx 0 . 8 4 1 0 6 9 .$ 

Given this agreement, it is now clear that the group 

$$
\operatorname{SU} (2) = \left\{\left( \begin{array}{c c} a & b \\ - \overline {{b}} & \overline {{a}} \end{array} \right): | a | ^ {2} + | b | ^ {2} = 1 \right\}
$$

(consisting of matrices satisfying $A A ^ { * } = I )$ acts isometrically on ${ \widehat { \mathbb { C } } } .$ . In fact this group is the full group of orientation-preserving isometries. 

Theorem 2.14 The isometry group $o f \widehat { \mathbb { C } }$ in the spherical metric is given by 

$$
\operatorname{Isom} ^ {+} (S ^ {2}) = \operatorname{SU} (2) / (\pm I) \subset \operatorname{PSL} _ {2} (\mathbb {C}).
$$

Circles and lines. A circle $C \subset { \widehat { \mathbb { C } } }$ is either a line through $\infty ,$ , or an ordinary Euclidean circle in $\mathbb { C }$ . 

Theorem 2.15 M¨obius transformations send circles to circles, and any two circles are equivalent. 

Proof 1. A circle $x ^ { 2 } + y ^ { 2 } + A x + B y + C = 0$ is also given by $r ^ { 2 } + r ( A$ cos $\theta +$ B sin $\theta ) + C = 0$ , and it is easy to transform the latter under $z \mapsto 1 / z$ , which replaces r by $1 / r$ and θ by $- \theta$ 

Proof 2. A circle is the same, projectively, as the set of null vectors for a Hermitian form on $\mathbb { C } ^ { 2 }$ of signature (1, 1). Any two such forms are, up to scale, related by an element of $\mathrm { S L _ { 2 } ( \mathbb { C } ) }$ ■ 

Subgroups of SU(2). The stabilizer of an oriented circle gives a copy of $S ^ { 1 } \subset \mathrm { S U } ( 2 )$ . For example, the stabilizer of the unit circle just corresponds to the diagonal matrices. On the other hand, the stabilizer of $\widehat { \mathbb R }$ corresponds to the real unitary matrices: 

$$
K = \left\{\left( \begin{array}{c c} \cos \theta & \sin \theta \\ - \sin \theta & \cos \theta \end{array} \right): \theta \in \mathbb {R} \right\}.
$$

These matrices fix ±i. For example, the transformation that cyclically permutes $( \infty , 1 , 0 , - 1 )$ is given by $g ( z ) = ( z - 1 ) / ( z + 1 )$ . 

Area of triangles. The geodesics on $S ^ { 2 }$ are arcs of great circles. The angle sum of a spherical triangle always exceeds $\pi ,$ and in fact we have: 

Theorem 2.16 The area of a spherical triangle is equal to its excess angle, $\alpha + \beta + \gamma - \pi$ 

Proof. Since the sphere has area 4π, a lune of angle θ has area 4θ. The three lunes coming from a given triangle T cover the whole sphere, with points inside T and its antipode triply covered and the rest simply covered. Thus $4 \pi + 4 \mathrm { a r e a } ( T ) = 4 ( \alpha + \beta + \gamma )$ ■ 

This result is a special case of the Gauss-Bonnet formula: 

$$
2 \pi \chi (X) = \int_ {X} K + \int_ {\partial X} k.
$$

In the case of a polygon P, the boundary integral becomes a sum of external angles, and in the spherical case we get area $( P ) = \delta ( P )$ , where $\delta ( P ) > 0$ is the angle defect (equal to zero in the Euclidean case). 

The general formula can be deduced from the constant curvature formulas (for $K = \pm 1 )$ by subdivision. 

Hyperbolic 3-space. Finally we note that one can identify ${ \widehat { \mathbb { C } } } = G / A N$ with the boundary of hyperbolic 3–space $\mathbb { H } ^ { 3 } = G / K$ , where $G = \mathrm { S L _ { 2 } ( C ) }$ and $K = { \mathrm { S U } } ( 2 )$ . From this perspective, $\mathbb { H } ^ { 3 }$ is the space of round conformal metrics on $S ^ { 2 } ;$ ; these can be identified with certain probability measures, which in turns are compactified by $\delta { \mathrm { - f u n c t i o n s } }$ 

Finite quotients of ${ \widehat { \mathbb { C } } } .$ . The discrete subroups of $\operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ are isomorphic to $\mathbb { Z } / n , ~ D _ { 2 n }$ and $A _ { 4 } , \ S _ { 4 }$ and $A _ { 5 }$ , which quotient orbifolds of type $( n , n )$ , $( 2 , 2 , n ) , ~ ( 2 , 3 , 3 ) , ~ ( 2 , 3 , 4 )$ and $( 2 , 3 , 5 )$ respectively. These $\left( { { a } _ { i } } \right)$ come from solutions to the equation $\textstyle \sum _ { 1 } ^ { k } 1 / a _ { i } > k - 2$ 

## 2.3 The hyperbolic plane

We now turn to a discussion of the hyperbolic plane $\mathbb { H } = \{ z \in \mathbb { C } : \operatorname { I m } ( z ) >$ $0 \}$ . This is the most versatile of the simply-connected Riemann surfaces. Note that H is isomorphic to $\Delta , { \mathrm { e . g } }$ . by the M¨obius transformation $z \mapsto$ $\frac { z - i } { z + i }$ which sends $( i , 0 , \infty )$ to $( 0 , - 1 , 1 )$ . One often uses these two models interchangeably. 

First, observe that the Schwarz reflection principle implies: 

Theorem 2.17 Every automorphism of H or $\Delta$ extends to an automorphism $o f \widehat { \mathbb { C } }$ 

Corollary 2.18 $\operatorname { A u t } ( \mathbb { H } )$ corresponds to the subgroup $\mathrm { S L _ { 2 } ( \mathbb { R } ) } \subset \mathrm { S L _ { 2 } ( \mathbb { C } ) }$ 

Proof. Suppose $g ( z ) = ( a z + b ) / ( c z + d )$ preserves H. Then g preserves ∂H $= \widehat { \mathbb { R } } = \mathbb { R } \cup \{ \infty \}$ , so we can assume the coeficients of $g$ are real. Then Im $g ( i ) = \mathrm { I m } ( a i + b ) ( - c i + d ) / | c i + d | ^ { 2 } = ( a d - b c ) / | c i + d | ^ { 2 } > 0$ , so det $( g ) >$ 0. Thus we can be further rescale by $1 / { \sqrt { \operatorname* { d e t } ( g ) } }$ so that ${ \left( \begin{array} { l } { a } \end{array} \right) } \in \mathrm { S L } _ { 2 } ( \mathbb { R } )$ Conversely, every M¨obius transformation represented by a matrix in $\operatorname { S L _ { 2 } } ( \mathbb { R } )$ preserves H. 

Corollary 2.19 $\operatorname { A u t } ( \Delta )$ corresponds to the subgroup $\mathrm { S U } ( 1 , 1 )$ of isometries of the form $| Z | ^ { 2 } = | Z _ { 0 } | ^ { 2 } - | Z _ { 1 } | ^ { 2 }$ 

Proof. This can be deduced from the preceding result by a change of coordinates. Note that the vectors in $\mathbb { C } ^ { 2 }$ with $| Z | ^ { 2 } = 0$ correspond to $\partial \Delta$ ， and $\Delta$ itself corresponds to the cone $| Z | ^ { 2 } < 0$ 

Corollary 2.20 The automorphism group of the disk is given $b y$ the subgroup 

$$
\operatorname{Aut} (\Delta) = \left\{\left( \begin{array}{c c} a & b \\ \overline {{b}} & \overline {{a}} \end{array} \right): | a | ^ {2} - | b | ^ {2} = 1 \right\} \subset \operatorname{PSL} _ {2} (\mathbb {C}).
$$

Note that these matrices satisfy $A Q A ^ { * } = Q$ , where $\begin{array} { r } { Q = \left( \begin{array} { c c } { 1 } & { 0 } \\ { 0 } & { - 1 } \end{array} \right) } \end{array}$ 

Hyperbolic geometry. The hyperbolic metric on H is given by $\rho ~ =$ $| d z | / \operatorname { I m } z \ = \ | d z | / y$ . On the unit disk $\Delta$ , the hyperbolic metric becomes $\rho = 2 | d z | / ( 1 - | z | ^ { 2 } )$ 

Theorem 2.21 Every automorphism of H is an isometry for the hyperbolic metric. 

Proof. This is clear for automorphisms of the form $g ( z ) = a z + b .$ , and can be easily checked by $g ( z ) = - 1 / z$ . These two types of automorphisms generate Aut(H). ■ 

Let $\langle v , w \rangle = v _ { 0 } \overline { { w } } _ { 0 } - v _ { 1 } \overline { { w } } _ { 1 }$ . The hyperbolic distance d between two lines $\mathbb { C } v , \mathbb { C } w \subset \mathbb { C } ^ { 2 }$ representing points in $\Delta$ is given, in analogy with the spherical formula (2.1), by 

$$
\cosh (d / 2) = \frac {| \langle v , w \rangle |}{| v | | w |}.\tag{2.2}
$$

Geodesics. The geodesics for the hyperbolic metric are given by circles orthogonal to the boundary (of H or $\Delta )$ . For example, in the case of the imaginary axis $\gamma = i \mathbb { R } _ { + } \subset \mathbb { H }$ , it is easy to see that the projection $\pi : \mathbb { H }  \gamma$ given by $\pi ( x , y ) = ( 0 , y )$ is distance-decreasing, and so $\gamma$ gives a shortest path between any two of its points. The general case follows from this one, since any circle orthogonal to the boundary of H is equivalent, under Aut(H), to $\gamma .$ . 

These geodesics satisfy all of Euclid’s postulates except the fifth. Thus if we declare them to be straight lines, we find: 

Theorem 2.22 Euclid’s $\hbar \hbar h$ postulate cannot be deduced from the other axioms of geometry. 

Triangles. Gauss-Bonnet for hyperbolic triangles reads: 

$$
\mathrm{area} (T) = \pi - \alpha - \beta - \gamma .
$$

For example, an ideal triangle in H has vertices at infinity and internal angles of 0. Its area is $\pi$ . 

Curvature. We remark that the Gauss curvature of a conformal metric $\rho ( z ) \left| d z \right|$ is readily computed in terms of the Laplacian of $\rho \colon$ we have 

$$
K (\rho) = - \rho^ {- 2} \Delta \log \rho .
$$

Note that this expression is invariant under change of coordinates, since an analytic function satisfies $\Delta$ log $| f ^ { \prime } | = 0$ . It is particularly easy to check that $\Delta ( - \log y ) = 1 / y ^ { 2 }$ , and hence $K ( 1 / y ) = - 1$ ; that is, $\left( \mathbb { H } , | d z | / y \right)$ has constant curvature −1. 

Classification of isometries. Let $f : \mathbb { H } \to$ H be an automorphism. Then f is an isometry, and we can define its translation distance by 

$$
\tau (f) = \inf _ {\mathbb {H}} d (x, f (x)).
$$

This invariant is useful for the classification of isometries. Here are the possibilities: 

1. (Elliptic) $\tau ( f ) = 0$ , achieved. Then $f$ is conjugate to a rotation fixing $i ,$ of the form 

$$
\left( \begin{array}{c c} a & b \\ c & d \end{array} \right) = \left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right).
$$

(Note that when $\theta = \pi$ above, the matrix is $- I$ and so $f ( z ) = z . )$ In the disk model, we can simply conjugate so $f ( z ) = e ^ { 2 i \theta } z .$ 

2. (Hyperbolic) $\tau ( f ) > 0$ . In this case $\tau ( f )$ is achieved along a unique geodesic $\gamma \subset$ H which is translated distance $\tau ( f )$ by $f$ . Up to conju-$\mathrm { g a c y } , f ( z ) = e ^ { t } z$ where $t = \tau ( f )$ 

3. (Parabolic) $\tau ( f ) = 0$ , not achieved. Then f is conjugate to $f ( z ) =$ $z + 1$ 

The Schwarz Lemma. The following fundamental fact is central to the theory of analytic maps between hyperbolic Riemann surfaces. 

Theorem 2.23 Let $f : \Delta  \Delta$ be an analytic function such that $f ( 0 ) = 0$ Then either $( i ) \ f ( z ) = e ^ { i \theta } z$ is a rotation, or $( i i ) \mid f ^ { \prime } ( 0 ) \mid < 1$ and $| f ( z ) | < | z |$ for all $z .$ . 

Proof. Observe that by the maximum principle, the analytic function defined by $g ( z ) = f ( z ) / z$ when $z \neq 0$ and $g ( 0 ) = f ^ { \prime } ( 0 )$ satisfies $| g ( z ) | \leq 1$ . If equality holds for some z, then $g$ is constant. ■ 

Corollary 2.24 A holomorphic map $f : \Delta  \Delta$ is either an isometry, or it is a contraction for the hyperbolic metric. (This means $| f ^ { \prime } | _ { \rho } < 1$ and $d ( f ( x ) , f ( y ) ) < d ( x , y ) \ i f \ x \neq y . )$ 

Remark. The Schwarz lemma, instead of Schwarz reflection, can also be used to show every automorphism of H or $\Delta$ extends to $\widehat { \mathbb { C } }$ 

The hyperbolic metric on other Riemann surfaces. Now suppose, more generally, that $X = \mathbb { H } / \Gamma$ is a hyperbolic Riemann surface. (Almost all Riemann surfaces are of this type — only $\widehat { \mathbb { C } } , \mathbb { C } , \mathbb { C } ^ { * }$ and $\mathbb { C } / \Lambda$ not hyperbolic. In particular, every region $U \subset \mathbb { C }$ whose complement contains 2 points is hyperbolic.) 

Since $\rho = | d z | / y$ is invariant under $\operatorname { A u t } ( \mathbb { H } )$ , it descends to give a hyperbolic metric on X itself. (Also called the Poincar´e metric.) 

Example. The hyperbolic metric on the strip $S = \{ z = x + i y : 0 < y < \pi \}$ is given by $\rho = | d z | / \sin ( y )$ . Indeed, the map $f ( z ) = e ^ { z }$ sends S conformally to H, and so 

$$
\rho = f ^ {*} (| d z | / y) = \frac {| e ^ {z} | | d z |}{\operatorname{Im} e ^ {z}} = \frac {e ^ {x} | d z |}{e ^ {x} \sin (y)} = \frac {| d z |}{\sin (y)}.
$$

The more general version of the Schwarz lemma then reads: 

Theorem 2.25 Let $f : X \to Y$ be an analytic map between hyperbolic Riemann surfaces. Then $f$ is either a covering map, or it is a contraction for the hyperbolic metric. 

Proof. Pass to the universal covers of the domain and range and apply the usual Schwarz lemma. ■ 

Proper maps. A Blaschke product $B : \Delta  \Delta$ is a rational map of the form 

$$
f (z) = e ^ {i \theta} \prod_ {1} ^ {d} \frac {z - a _ {i}}{1 - \overline {{a}} _ {i} z}
$$

with zeros satisfying $| a _ { i } | < 1$ . Using the fact that $1 = z { \overline { { z } } }$ on $S ^ { 1 }$ , it is easy to show that $| B ( z ) | = 1$ on $S ^ { 1 }$ , and thus $B : \Delta  \Delta$ is proper. Conversely, we have: 

Theorem 2.26 Every proper analytic map $f : \Delta  \Delta$ is a Blaschke product. 

Proof. A proper map is surjective, so $f$ has at least one zero, say $a .$ Let $M ( z ) = ( z - a ) / ( 1 - \overline { { a } } z )$ . Then $g = f ( z ) / M ( z ) : \Delta  \overline { { \Delta } }$ is analytic, with one fewer zero than $f .$ . The proof now follows by induction on the degree of $f .$ ■ 

Corollary 2.27 Every proper map on the unit disk extends to a rational map on $\widehat { \mathbb { C } } .$ 

Remark: Dynamics and the Schwarz Lemma. Here are two sample applications of the Schwarz lemma to iterated analytic maps. 

Theorem 2.28 Let $f : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ be a rational map of degree $d > 1$ . Then the immediate basin of any attracting cycle contains a critical point. 

Corollary 2.29 A rational map f of degree d has at most $2 d - 2$ attracting cycles. 

Theorem 2.30 (Denjoy-Wolf) Let $f : \Delta  \Delta$ be a holomorphic map which is not conjugate $t o \ z \mapsto e ^ { i \theta } z$ . Then there exists a point $p \in \overline { { \Delta } }$ such that $f ^ { n } ( z ) \to p$ for all $z \in \Delta$ 

## 2.4 K¨ahler potentials

We have seen that the spherical metric on $\widehat { \mathbb { C } }$ connects with ${ \mathrm { S U } } ( 2 )$ , and the hyperbolic metric on $\Delta$ connects with $\mathrm { S U } ( 1 , 1 )$ . To conclude we will briefly sketch how to make the relationship between a metric on $\widehat { \mathbb { C } }$ and an inner product on $\mathbb { C } ^ { 2 }$ more concrete. 

The idea is that a suitable real–valued subharmonic function $\phi$ on a region $U \subset { \widehat { \mathbb { C } } }$ naturally determines a metric $\rho$ by the equation 

$$
\rho^ {2} (z) = \Delta \phi (z).
$$

(More generally, on a complex manifold one uses the symplectic form $\omega =$ $i \partial \overline { { \partial } } \phi$ and takes the associated K¨ahler metric.) 

We will be interested in the case where $\phi ( z ) = $ log ψ for some locally– defined function $\psi$ . Note that if we replace $\psi ( z )$ by $\psi ( z ) | f ( z ) | ^ { 2 }$ , where $f ( z )$ is holomorphic, then the value of $\rho$ is unchanged, since log $| f ( z ) | ^ { 2 }$ is harmonic. 

Here is the construction of $\rho$ from an inner product on $\mathbb { C } ^ { 2 }$ . First, we locally choose a section of the map $\pi : \mathbb { C } ^ { 2 } - 0 \to { \widehat { \mathbb { C } } }$ , say $Z ( z ) = ( Z _ { 0 } ( z ) , Z _ { 1 } ( z ) )$ . Then, we set 

$$
\psi (z) = \| Z (z) \| ^ {2} = \langle Z (z), Z (z) \rangle .
$$

Finally, we set $\rho ^ { 2 } = \Delta \log \psi$ 

Note that if we choose a diferent section $W ( z )$ , then it difers from the first by a nowhere vanishing holomorphic function: $W ( z ) = f ( z ) Z ( z )$ This changes $\psi$ by a factor of $| f ( z ) | ^ { 2 }$ , so the value of $\rho ^ { 2 }$ remains the same. Consequently the construction is natural, and hence the orthogonal group of the inner product maps into the isometry group of the metric. 

Let us check the formula in the two main cases. In both cases we can take $Z ( z ) = ( z , 1 )$ . For the positive–definite inner product with $\| Z \| ^ { 2 } =$ $| Z _ { 0 } | ^ { 2 } + | Z _ { 1 } | ^ { 2 }$ , we obtain 

$$
\rho^ {2} (z) = 4 \frac {d ^ {2}}{d z d \overline {{z}}} \log (1 + | z | ^ {2}) = \frac {4}{(1 + | z | ^ {2}) ^ {2}},
$$

which agrees with our previous definition of the spherical metric. For the indefinite inner product $\| Z \| ^ { 2 } = | Z _ { 0 } | ^ { 2 } - | Z _ { 1 } | ^ { 2 }$ , and z in the unit disk, we obtain 

$$
\rho^ {2} (z) = 4 \frac {d ^ {2}}{d z d \bar {z}} \log (| z | ^ {2} - 1) = \frac {4}{(1 - | z | ^ {2}) ^ {2}},
$$

also consistent with our formula for the hyperbolic metric. Note that we have taken the logarithm of a negative quantity, consistent with our convention that the unit disk corresponds to vectors with $\| Z \| ^ { 2 } < 0$ 

## 2.5 Exercises

1. Prove there is no proper holomorphic map $f : \Delta \to \mathbb { C }$ 

2. (i) Find all the proper holomorphic maps $f : \mathbb { C } ^ { * } \to \mathbb { C } . \ ( \mathrm { i i } )$ Find all the proper holomorphic maps $g : \mathbb { C } \to \mathbb { C } ^ { * }$ 

3. Let $\Gamma \subset \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ be a finite group. A rational map $f : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ is a quotient map for Γ if $f ( x ) = f ( y ) { \mathrm { ~ i f ~ } } \gamma ( x ) = y$ for some $\gamma \in \Gamma$ 

(i) Find a quotient map for the dihedral group $D _ { 2 m }$ generated by $z \mapsto \zeta _ { m } z$ and $z \mapsto 1 / z$ , where $\zeta _ { m } = \exp ( 2 \pi i / m )$ 

(ii) Let $\Gamma \subset \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ be the subgroup leaving the set $\{ 0 , 1 , \infty \}$ invariant. Give generators for Γ and find a quotient map for Γ, normalized so that $f ( \infty ) = \infty , f ( \zeta _ { 6 } ) = 0$ and $f ( - 1 ) = 1$ 

4. (i) Verify that the spherical metric $\rho = 2 | d z | / ( 1 + | z | ^ { 2 } )$ is invariant under $h ( z ) = ( z - 1 ) / ( z + 1 )$ . (ii) Show that the rotations $g _ { \theta } ( z ) = e ^ { i \theta } z$ , together with h, generate the full group $\mathrm { S U ( 2 ) } / ( \pm I ) \subset \mathrm { P S L _ { 2 } ( \mathbb { C } ) }$ 

5. Let $p ( z ) = a _ { 0 } z ^ { 3 } + a _ { 1 } z ^ { 2 } + a _ { 2 } z + a _ { 3 }$ be a cubic polynomial. Assume $a _ { 0 } \neq 0$ and $p ^ { \prime } ( z )$ has distinct zeros. 

(a) Show that we can write $A ( p ( B ( z ) ) ) = C ( z ) = z ^ { 3 } - 3 z$ for suitable $A , B \in \operatorname { A u t } \mathbb { C }$ . (Hint: adjust p so its critical points are $\mathrm { a t } \pm 1 . )$ 

(b) Show how to solve the equation $z ^ { 3 } - 3 z = u$ by radicals, using the fact that if $z = a + a ^ { - 1 }$ , then $z ^ { 3 } - 3 z = a ^ { 3 } + a ^ { - 3 }$ 

(c) Combining the previous calculations, solve the equation $z ^ { 3 } + a z +$ $b = 0$ by radicals. 

6. Find the zeros, critical points and critical values of the Chebyshev polynomial $T _ { n } ( z ) , n \geq 1$ 

7. Prove that any proper holomorphic map $f : \Delta  \Delta$ of degree two can be written in the form $f ( z ) = A ( S ( B ( z ) ) )$ ), with $A , B \in \operatorname { A u t } \Delta$ and $S ( z ) = z ^ { 2 }$ 

8. Consider the half-infinite rectangle $S = \{ z = x + i y : | x | < 1$ and $y > 0 \}$ Give an explicit conformal map (analytic homeomorphism) from S to the upper halfplane H. 

9. (i) Give a formula for the stereographic projection $z \in \mathbb { C }$ of a point on $S ^ { 2 }$ with latitude and longitude $( \alpha , \beta ) . \mathrm { ( i i ) }$ Find the distance between Boston (42 N, 71 W) and Rio (23 S, 43 W), assuming the circumference of the earth is $^ \mathrm { 4 0 , 0 0 0 }$ km. 

10. Prove that any proper holomorphic map $f : \mathbb { H } \to \mathbb { H }$ can be written in the form 

$$
f (z) = a _ {0} z + b _ {0} + \sum_ {1} ^ {n} \frac {a _ {i}}{b _ {i} - z},
$$

with $a _ { i } \geq 0$ and $b _ { i } \in \mathbb { R }$ 

11. Let $f : \Delta  \Delta$ be a holomorphic map such that $f ( 0 ) = 0$ . Prove that either $f$ is a rotation, or $f ^ { n } ( z ) \to 0 \mathrm { a s } n \to \infty$ . (Here $f ^ { n } = f \circ f \circ \cdot \cdot \cdot \circ f )$ 

12. Let $a , b \in \Delta \subset \mathbb { P } ^ { 1 }$ be represented by vectors $A , B \in \mathbb { C } ^ { 2 }$ , and let δ be the distance between a and b in the hyperbolic metric $\rho _ { \Delta } = 2 | d z | / ( 1 { - } | z | ^ { 2 } )$ Prove that 

$$
\cosh (\delta / 2) = \frac {| A \cdot B |}{\sqrt {| A ^ {2} | | B ^ {2} |}},
$$

where $A \cdot B = A _ { 0 } \overline { { { B } } } _ { 0 } - A _ { 1 } \overline { { { B } } } _ { 1 } , A ^ { 2 } = A \cdot A$ , and $B ^ { 2 } = B \cdot B$ 

13. Let $T ( a , b , c ) \subset \mathbb { H }$ be a hyperbolic triangle with interior angles $a , b , c .$ Prove that area $T ( a , b , c ) = \pi - a - b - c$ as follows. 

(i) Note that $T ( 0 , 0 , 0 )$ is an ‘ideal triangle’ with all vertices at infinity. Show all ideal triangles have area π. (ii) Show geometrically that $A ( a ) = T ( \pi - a , 0 , 0 )$ satisfies $A ( a + a ^ { \prime } ) = A ( a ) + A ( a ^ { \prime } )$ , and conclude $A ( a ) = \pi a$ . (iii) Extend the sides of $T ( a , b , c )$ to rays as below: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/59a7f6104d4271a2b89e1c64caa40b7604350f4dffa1f753c0f532b2ab8a9481.jpg)


and use the corresponding vertices at infinity to relate the area of $T ( a , b , c )$ to the area of $T ( a , 0 , 0 ) , T ( b , 0 , 0 )$ and $T ( c , 0 , 0 )$ 

14. Compute the hyperbolic metric on $\Delta ^ { * } = \Delta - \{ 0 \}$ 

15. Let $A ( R ) = \{ z ~ : ~ 1 < | z | < R \}$ . (i) Give an explicit analytic covering map $\pi : \mathbb { H } \to A ( R )$ . (ii) Compute the hyperbolic metric on $A ( R )$ . (iii) Show that $| z | = { \sqrt { R } }$ is a closed geodesic in $A ( R )$ , and compute its hyperbolic length. 

16. Let $f : \Delta  \Delta$ be an analytic map. Let $f ^ { n } = f \circ f \circ \cdot \cdot \cdot \circ f$ . Show that either f has a fixed point in $\Delta ,$ or $\left| f ^ { n } ( z ) \right| \to 1$ for all $z \in \Delta$ 

17. Let $f : \Delta  \mathbb { C }$ be an analytic function such that Re $f ( z ) \geq 0$ . Show that $| f ( z ) | \leq | f ( 0 ) | ( 1 + | z | ) / ( 1 - | z | )$ 

18. Observe that any proper analytic map $f : \Delta  \Delta$ extends to a continuous function $F : \overline { { \Delta } }  \overline { { \Delta } }$ . Suppose $f ( 0 ) = 0$ . Show that for all continuous functions $\phi : S ^ { 1 } \to \mathbb { R }$ , φ and $\phi \circ F$ have the same average over $S ^ { 1 }$ . (Hint: use the harmonic extension of $\phi . )$ 

19. Let $\mathcal { U }$ be set of positive harmonic function $u ( z )$ on the unit disk $\Delta .$ normalized so that $u ( 0 ) = 1$ . Show that $\boldsymbol { \mathcal { U } }$ is compact; that is, any sequence has a subsequence converging uniformly on compact subsets of $\Delta$ . 

20. Prove that there is no conformal metric $\rho = \rho ( z ) | d z |$ on $\widehat { \mathbb { C } }$ that is invariant under the full automorphism group, $\operatorname { A u t } ( \hat { \mathbb { C } } )$ 

21. Pick a basis for the Lie algebra of $\mathrm { S L _ { 2 } ( \mathbb { C } ) }$ , and show how each basis element can be canonically interpreted as a holomorphic vector field on $\widehat { \mathbb { C } } = \mathbb { P } \mathbb { C } ^ { 2 }$ . Check that Lie bracket corresponds to bracket of vector fields. 

22. Let $f _ { n } : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ be an unbounded sequence in $\operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ . Prove that after passing to a subsequence, there are $p , q \in { \widehat { \mathbb { C } } }$ such that $f _ { n } ( z ) $ p uniformly on compact subsets of $\widehat { \mathbb { C } } - \{ q \}$ . Give an example of a sequence $f _ { n }$ where $p = q = 0$ 

23. Give an example of a sequence of degree 3 rational maps $f _ { n } : { \widehat { \mathbb { C } } } \to { \widehat { \mathbb { C } } }$ such that $f _ { n } ( S ^ { 1 } ) \subset S ^ { 1 }$ , and $f _ { n } ( z ) \to z$ uniformly on $S ^ { 1 }$ . Compute $\textstyle { \int _ { S ^ { 1 } } f _ { n } ^ { \prime } ( z ) / f _ { n } ( z ) }$ dz for your example. 

24. A circular triangle is a region $T \subset { \widehat { \mathbb { C } } }$ bounded by three circular arcs or lines. Let $T _ { 1 } , T _ { 2 } \subset \widehat { \mathbb { C } }$ be two circular triangles with the same interior angles in the same cyclic order. Prove there exists a M¨obius transformation sending $T _ { 1 }$ to $T _ { 2 }$ 

## 3 Entire and meromorphic functions

This section discusses general constructions of functions on $\mathbb { C }$ with given zeros and poles, and analyzes special cases such as the trigonometric functions and $\Gamma ( z )$ 

The study of zeros leads to expressions for entire functions as infinite products, and the study of poles leads to expressions for meromorphic functions as infinite sums. 

## 3.1 Zeros of entire functions

An entire function is simply an analytic map $f : \mathbb { C } \to \mathbb { C }$ . An entire function has finite order if $| f ( z ) | \leq A \exp ( | z | ^ { \rho } )$ for some $A , \rho \ge 0$ . The infimum of all such $\rho$ is the order $\rho ( f )$ 

In this section we will study the relationship between f and its set of zeros $Z ( f )$ . The latter, when infinite, form a sequence $a _ { n } \to \infty$ in C. The critical exponent of $a _ { n }$ is infimum of those $\alpha > 0$ such that $\sum 1 / \vert a _ { n } \vert ^ { \alpha } < \infty$ In this sum we ignore the finitely many terms where $a _ { n } = 0$ 

We will see that $Z ( f )$ is close to determining $f$ provided $f$ has finite order. Indeed, we will be able to express $f$ in terms of an infinite product of functions $E _ { p } ( z / a _ { n } )$ , where $E _ { p } ( z )$ is a carefully chosen entire function vanishing only at $z = 1$ , generalizing $E _ { 0 } ( z ) = ( 1 - z )$ 

In summary we will show: 

1. Every sequence $a _ { n } \to \infty$ arises as the zero set of some entire function. Consequently every meromorphic function on $\mathbb { C }$ can be written as a ratio of two entire functions. Thus $\mathcal { M } ( \mathbb { C } )$ is the field of fractions of $\mathcal { O } ( \mathbb { C } )$ 

2. If $f ( z )$ has order $\rho ,$ then the critical exponent of its zeros $a _ { n }$ satisfies $\alpha ( a _ { n } ) \leq \rho ( f )$ 

3. Conversely, if $\sum | a _ { n } | ^ { p + 1 } < \infty$ but $\sum | a _ { n } | ^ { p } = \infty$ , then 

$$
P (z) = \prod_ {1} ^ {\infty} E _ {p} (z / a _ {n})
$$

is a function of order $\rho ( P ) = \alpha ( a _ { n } )$ with the given zeros. 

4. Any function $f ( z )$ of finite order can be expressed canonically as an infinite product: 

$$
f (z) = z ^ {m} e ^ {Q (z)} \prod E _ {p} (z / a _ {n}),
$$

where $Q ( z )$ is a polynomial in z. (The product is finite when $f$ is a polynomial.) The order $\rho ( f )$ is the maximum of $\alpha ( a _ { n } )$ and the degree of $Q$ . 

Infinite products. We now turn to a detailed discussion. Our first task is to construct funtions with prescribed zeros as infinite products. For example, we should like to construct ‘by hand’ a function similar to sin(πz) with zeros at the intergers $\mathbb { Z } \subset \mathbb { C }$ 

Recall that $\prod ( 1 + a _ { n } )$ converges (to an element of $\mathbb { C } ^ { * } ) \operatorname { i f } \sum | a _ { n } |$ converges. (Note: we say $\prod ( 1 - 1 / n )$ diverges to zero.) Similarly, $\prod ( 1 + f _ { n } ( z ) )$ defines an entire function on C if $\textstyle \sum | f _ { n } ( z ) |$ converges uniformly on compact sets. For example, we have: 

Theorem 3.1 $I f \sum 1 / | a _ { n } |$ is finite, then $f ( z ) = \prod ( 1 - z / a _ { n } )$ defines an entire function with zero set $Z ( f ) = \left( a _ { n } \right)$ 

Multiplicities of zeros can also be specified – they just correspond to repetitions of the same number in the sequence $a _ { i }$ 

However this result is still too weak to address problem of constructing an entire function with $Z ( f ) = \mathbb { Z }$ 

Weierstrass factors. Here is an elegant expression for an entire function with a zero only at $z = 1$ , which is also close to 1 for $| z | < 1$ . It is called the Weierstrass factor of order $p \mathrm { : }$ 

$$
E _ {p} (z) = (1 - z) \exp \left(z + \frac {z ^ {2}}{2} + \dots + \frac {z ^ {p}}{p}\right).
$$

By convention, $E _ { 0 } ( z ) = ( 1 - z )$ 

The idea behind this expression is that log $( 1 / ( 1 - z ) ) = z + z ^ { 2 } / 2 + z ^ { 3 } / 3 +$ $\cdot \cdot \cdot _ { \cdot }$ , and hence the two terms ‘almost cancel’ to give $( 1 - z ) / ( 1 - z ) = 1$ (For more insight, compute the logarithmic derivative $E _ { p } ^ { \prime } / E _ { p }$ or see the proof below.) 

Since we have truncated at the term $z ^ { p } ,$ , it is easy to see that for $| z | < 1 / 2$ (say) we have 

$$
| E _ {p} (z) - 1 | = O (| z | ^ {p + 1}).
$$

For many purposes this bound is suficient, however it is sometimes useful to have a bound which works for all $z \in \Delta$ and where the implicit constant (which might depend on $p )$ is explicit. Such a bound is provided by: 

Theorem 3.2 For $| z | < 1$ , we have $| E _ { p } ( z ) - 1 | \leq | z | ^ { p + 1 }$ 

Proof. We wish to control $f ( z ) \ : = \ : 1 \ : - \ : E _ { p } ( z )$ with satisfies $f ( 0 ) = 0$ 2 $f ( 1 ) = 1$ , and 

$$
f ^ {\prime} (z) = (- E _ {p} ^ {\prime} (z) / E _ {p} (z)) E _ {p} (z).
$$

Taking the negative of the logarithmic derivative of $E _ { p }$ , we obtain: 

$$
- E _ {p} ^ {\prime} (z) / E _ {p} (z) = 1 / (1 - z) - 1 - z - \ldots - z ^ {p - 1} = z ^ {p} / (1 - z).
$$

Hence for all $z \textrm { w e }$ have 

$$
f ^ {\prime} (z) = z ^ {p} \exp (z + z ^ {2} / 2 + \dots z ^ {p} / p) = z ^ {p} \sum_ {0} ^ {\infty} a _ {k} z ^ {k},
$$

with $a _ { k } \geq 0$ for all k. Integrating term by term and using the fact that $f ( 0 ) = 0$ and $f ( 1 ) = 1$ , we find 

$$
f (z) = z ^ {p + 1} \sum_ {0} ^ {\infty} b _ {k} z ^ {k}
$$

with $b _ { k } \geq 0$ and $\sum b _ { k } = 1$ . Hence for $| z | < 1$ we have 

$$
| f (z) | \leq | z | ^ {p + 1} \sum b _ {k} = | z | ^ {p + 1}.
$$

Theorem 3.3 For any sequence of nonzero complex numbers $a _ { n }  \infty$ ， the formula $\begin{array} { r } { f ( z ) = \prod _ { 1 } ^ { \infty } E _ { n } ( z / a _ { n } ) } \end{array}$ converges for all z and defines an entire analytic function with zero set exactly $\left( a _ { n } \right)$ 

Proof. In this and later discussions we set $r _ { n } = \left| a _ { n } \right|$ . The previous estimate yields convergence of the tail of the series: for all z with $| z | < r$ we have: 

$$
\sum_ {| a _ {n} | > 2 r} | 1 - E _ {n} (z / a _ {n}) | \leq \sum_ {r _ {n} > 2 r} (r / r _ {n}) ^ {n + 1} \leq \sum_ {1} ^ {\infty} (1 / 2) ^ {n + 1} <   \infty .
$$

Corollary 3.4 Every meromorphic function on C is the ratio of two entire functions. 

Hadamard’s 3–circles theorem. The growth of an entire function is conveniently studied in terms of the functions 

$$
M (r) = \sup _ {| z | = r} | f (z) | \quad \text { and } \quad m (r) = \inf _ {| z | = r} | f (z) |.
$$

The following result applies not just to entire functions, but also to functions analytic in an annulus of the form $r _ { 1 } < | z | < r _ { 2 }$ 

Theorem 3.5 For any analytic function $f ( z )$ , the quantity log $M ( r )$ is a convex function of log r. 

Proof. A function $\phi ( s )$ of one real variable is convex if and only if $\phi ( s ) + $ ar satisfies the maximum principle for any constant a. This holds for log $M ( \exp ( s ) )$ by considering $f ( z ) z ^ { a }$ locally. ■ 

Corollary 3.6 We have $M ( \sqrt { r s } ) \leq \sqrt { M ( r ) M ( s ) }$ 

The convex functions satisfying $F ( \log r ) = \log M ( r )$ look roughly linear for polynomials, $\mathrm { e . g . }$ . like $F ( x ) = \deg ( f ) x + c$ , and look roughly exponential for functions of finite order, e.g. $F ( x ) = \exp ( \rho ( f ) x )$ 

Functions of finite order. For the remainder of this section we will focus on functions of finite order. We remark that the order of $f$ is given by 

$$
\rho (f) = \limsup _ {r \to \infty} \frac {\log \log M (r)}{\log r}.\tag{3.1}
$$

Examples: Polynomials have order $0 ; \sin ( z ) , \cos ( z )$ and $\exp ( z )$ have order $1 ; \cos ( { \sqrt { z } } )$ has order $1 / 2 ; E _ { p } ( z )$ has order $p ; \exp ( \exp ( z ) )$ has infinite order. Note that $\rho ( f g ) \le \operatorname* { m a x } \{ \rho ( f ) , \rho ( g ) \}$ . In fact equality holds, provided $\rho ( f ) \neq \rho ( g )$ (see bounds on the minimum modulus below). For example, if $g$ is a polynomial then $\rho ( f g ) = \rho ( f )$ . Roughly speaking, add or subtracting finitely many zeros to $f$ does not change its order. 

To see that the functions of finite order have controlled behavior, we first characterize those with no zeros. 

Theorem 3.7 An entire function $f ( z )$ with no zeros has finite order if and only $i f f ( z ) = \exp ( Q ( z ) )$ for some polynomial $Q ( z ) .$ ; and $\rho ( f ) = \deg ( Q )$ 

To prove it we strengthen our earlier characterization of polynomials by $M ( r ) = O ( r ^ { d } )$ 

Lemma 3.8 Let $Q ( z )$ be an entire function satisfying Re $Q ( z ) \leq A | z | ^ { d } + B$ for some $A , B > 0$ . Then $Q$ is a polynomial of degree at most d. 

Proof. We first observe by the Schwarz lemma that if $f : \Delta ( 2 R ) \to \mathbb { C }$ is an analytic function with negative real part, then $\begin{array} { r } { \operatorname* { s u p } _ { \Delta ( R ) } | f ( z ) | = O ( | f ( 0 ) | ) } \end{array}$ By assumption, $Q ( z ) - A ( 2 R ) ^ { d } - B$ has negative real part on $\Delta ( 2 R )$ , so 

$$
\sup _ {\Delta (R)} | Q (z) | = O (| R | ^ {d}),
$$

which implies that $Q$ is a polynomial of degree at most $d .$ 

Proof of Theorem 3.7. Since $f$ has no zeros, $f ( z ) = e ^ { Q ( z ) }$ for some entire function $Q ( z )$ . Since f has finite order, $| f ( z ) | = O ( e ^ { | z | ^ { \rho } } )$ for some $\rho ,$ and thus Re $Q ( z ) \leq | z | ^ { \rho } + O ( 1 )$ ; now apply the Lemma above. ■ 

The critical exponent. Our next task will be to examine the zeros of functions of finite order. 

Let α denote the critical exponent of a sequence of nonzero complex numbers $a _ { n }  \infty$ . To express α in a fashion similar to equation (3.1) for $\rho ( f )$ , we let $N ( r ) = | \{ n \ : \ | a _ { n } | < r \}$ be the counting function. Then the critical exponent satisfies 

$$
\alpha (a _ {n}) = \limsup _ {r \to \infty} \frac {\log N (r)}{\log r}.\tag{3.2}
$$

In other words, the critical exponent is the same as the infimum of those α such that $N ( r ) = O ( r ^ { \alpha } )$ . 

For the proof of equation (3.2), it is useful to observe that, at least formally, $\begin{array} { r } { N ^ { \prime } ( r ) = \sum \delta _ { r _ { n } } } \end{array}$ . Integrating by parts, we find that for any $\mu \geq 0$ we have: 

$$
\sum | a _ {n} | ^ {- \mu} = \int_ {0} ^ {\infty} N (r) \mu r ^ {- \mu} \frac {d r}{r}.\tag{3.3}
$$

In particular, if $N ( r ) ~ < ~ r ^ { \beta }$ for all $r \gg 0$ , then for any $\epsilon > 0$ we have $\sum | a _ { n } | ^ { - \beta - \epsilon } < \infty$ , and hence $\alpha ( a _ { n } ) \leq \beta$ . On the other hand, if $N ( \rho _ { i } ) > \rho _ { i } ^ { \beta }$ along a sequence $\rho _ { i } \to \infty$ , then we can pass to a subsequence such that the intervals $[ \rho _ { i } , 2 \rho _ { i } ]$ are disjoint and use the equation above to show that $\sum | a _ { n } | ^ { - \beta } = \infty .$ , and hence $\alpha ( a _ { n } ) \geq \beta$ . This demonstrates equation (3.2). 

Jensen’s formula. We can now show that the zeros of $f$ satisfy $\alpha ( a _ { n } ) \leq$ $\rho ( f )$ . To this end we will use: 

Theorem 3.9 (Jensen’s formula) Let $f ( z )$ be a holomorphic function on $B ( 0 , R )$ with zeros $a _ { 1 } , \ldots a _ { n }$ . Then: 

$$
\operatorname{avg} _ {S ^ {1} (R)} \log | f (z) | = \log | f (0) | + \sum \log \frac {R}{| a _ {i} |}.
$$

Proof. We first note that if f has no zeros, then log $| f ( z ) |$ is harmonic and the formula holds. Moreover, if the formula holds for f and $g ,$ , then it holds for $f g ;$ and the case of general R follows from the case $R = 1$ , since both sides are invariant under replacing z with $R z$ and $a _ { i }$ with $R a _ { i }$ 

Next we verify that the formula holds when $f ( z ) = ( z - a ) / ( 1 - \overline { { a } } z )$ on the unit disk, with $| a | < 1$ . Indeed, in this case log $| f ( z ) | = 0$ on the unit circle, and log $| f ( 0 ) | + \log ( 1 / | a | ) = \log | a / a | = 0$ as well. 

The general case now follows, since a general function $f ( z )$ on the unit disk can be written in the form $f ( z ) = g ( z ) \prod ( z - a _ { i } ) / ( 1 - \overline { { a } } _ { i } z )$ ■ 

Let $A ( r )$ denote the average of log $| f ( z ) |$ over $S ^ { 1 } ( r )$ . We always have 

$$
A (r) \leq \log M (r),
$$

Then Jensen’s theorem can be restated as follows: 

Corollary 3.10 We have 

$$
A (r) = \int_ {0} ^ {r} N (s) \frac {d s}{s} + \log | f (0) |.\tag{3.4}
$$

Integrating just over $[ r / 2 , r ]$ gives: 

Corollary 3.11 We have $N ( r / 2 ) = O ( \log M ( r ) )$ 

Corollary 3.12 For any entire function $f ( z )$ with zeros $\left( a _ { n } \right)$ , we have $\alpha ( a _ { n } ) \leq$ $\rho ( f )$ 

Proof. We have α = lim sup log $N ( r ) / \log r \leq$ lim sup log log $M ( 2 r ) / \log ( r ) =$ $\rho .$ ■ 

Behavior of the average of log $\left| f \right|$ . By equation 3.4, the quantity $N ( r / 2 )$ is a good approximation to $A ( r )$ , in the sense that the two difer by a factor of at most log r. 

On the other hand, $A ( r )$ is definitely only a lower bound for log $M ( r )$ For example, when $f ( z ) = \exp ( Q ( z ) )$ with $Q$ a polynomial of degree $d ,$ we have log $M ( r ) \asymp r ^ { d }$ , while 

$$
A (r) = \operatorname{avg} _ {S ^ {1} (R)} \operatorname{Re} Q (z) = \operatorname{Re} Q (0)
$$

is constant! Since $f$ is large over much of the circle, it must also be close to zero somewhere on the same circle. (For example, $e ^ { z }$ is very large over half the circle $| z | = R$ , and very small over the rest.) This observation is the beginning of value distribution theory. 

The Hadamard factorization theorem will show that, for entire functions of finite order, either $f$ has a factor of $\exp ( Q ( z ) )$ , or the size of $M ( r )$ is accounted for by the zeros of $f$ (or both). 

Canonical products. Let $\left( a _ { n } \right)$ be a sequence with critical exponent $\alpha <$ $\infty$ . There is then a unique p such that $\sum 1 / | a _ { n } | ^ { p } = \infty$ but $\sum 1 / | a _ { n } | ^ { p + 1 } < \infty$ Of course $p \leq \alpha \leq p + 1$ 

The canonical product associated to $a _ { n }$ is given by 

$$
P (z) = \prod E _ {p} (z / a _ {n}).
$$

To see that it converges, set $r _ { n } = \left| a _ { n } \right|$ as usual and suppose $| z | \leq r ;$ then we have 

$$
\sum_ {| a _ {n} | > r} | E _ {p} (z / a _ {n}) - 1 | \leq \sum_ {r _ {n} > r} | r / r _ {n} | ^ {p + 1} <   \infty .
$$

Thus $P ( z )$ is a function of finite order whose zero set is exactly $\left( a _ { n } \right)$ . Moreover we have: 

Theorem 3.13 The canonical product $P ( z )$ associated to $\left( a _ { n } \right)$ has order $\rho ( f ) = \alpha ( a _ { n } )$ 

Proof. Let $r _ { n } = | a _ { n } |$ and $r = | \boldsymbol { z } |$ as usual, and let $\log ^ { + } x = \operatorname* { m a x } ( 0 , \log x )$ Fix $\epsilon > 0$ We wish to show that $\log ^ { + } | P ( z ) | ~ = ~ O ( r ^ { \alpha + \epsilon } )$ . Recall that $p \leq \alpha \leq p + 1$ and $\sum 1 / r _ { n } ^ { p + 1 } < \infty$ 

We have seen that for $| z | \le 1$ we have $| 1 - E _ { p } ( z ) | \leq | z | ^ { p + 1 }$ and hence 

$$
\log^ {+} | E _ {p} (z) | = O (| z | ^ {p + 1}).
$$

This shows that 

$$
\sum_ {| a _ {n} | > | z |} \log^ {+} | E _ {p} (z / a _ {n}) | = O \left(\sum_ {r _ {n} > r} (r / r _ {n}) ^ {p + 1}\right).
$$

We claim the final sum is $O ( r ^ { \alpha + \epsilon } )$ . This is clear if $\alpha = p + 1$ ; otherwise $\alpha < p + 1$ , and for  less than the diference we have 

$$
\sum_ {r _ {n} > r} (r / r _ {n}) ^ {p + 1} \leq \sum_ {r _ {n} > r} (r / r _ {n}) ^ {\alpha + \epsilon} = O (r ^ {\alpha + \epsilon}),
$$

since $r / r _ { n } < 1$ 

Now for $| z | > 1$ we have 

$$
\log^ {+} | E _ {p} (z) | = O (| z | ^ {p} + \log^ {+} | z |) = O (| z | ^ {p + \epsilon})
$$

for any $\epsilon > 0$ . This gives 

$$
\sum_ {| a _ {n} | \leq | z |} \log^ {+} | E _ {p} (z / a _ {n}) | = O \left(\sum_ {r _ {n} \leq r} (r / r _ {n}) ^ {p + \epsilon}\right).
$$

Since $\alpha \geq p$ , we have 

$$
\sum_ {r _ {n} \leq r} (r / r _ {n}) ^ {p + \epsilon} \leq \sum_ {r _ {n} \leq r} (r / r _ {n}) ^ {\alpha + \epsilon} = O (r ^ {\alpha + \epsilon}),
$$

since $r / r _ { n } \ge 1$ . Putting these two bounds together, we get 

$$
\log^ {+} | P (z) | = O (r ^ {\alpha + \epsilon})
$$

for all $\epsilon > 0$ , and hence $\rho ( f ) \le \alpha$ 

Hadamard’s factorization theorem. We can now state a formula that describes every entire function of finite order in terms of its zeros and an additional polynomial. 

Theorem 3.14 (Hadamard) A entire function $f ( z ) \neq 0$ of finite order $\rho$ can be uniquely expressed in the form: 

$$
f (z) = z ^ {m} \prod E _ {p} (z / a _ {n}) e ^ {Q (z)},
$$

where $m = { \mathrm { o r d } } ( f , 0 ) , ( a _ { n } )$ are the other zeros of f, $p \geq 0$ is the least integer such that $\sum 1 / \vert a _ { n } \vert ^ { p + 1 } < \infty .$ and $Q ( z )$ is a polynomial of degree $q .$ . We have $\rho ( f ) = \operatorname* { m a x } ( q , \alpha ( a _ { n } ) ) \geq p .$ 

The number $p$ is called the genus of $f .$ . Note that ordinary polynomials arise as a special case, with $p = q = \rho = 0$ 

Remark. This theorem shows that the zeros of $f$ determine $f$ up to finitely many additional constants, namely the coeficients of $Q ( z )$ . It is tempting to conclude then that if $f ( z )$ has no zeros, it is determined by its values at any $\lfloor \rho + 1 \rfloor$ points. This is not quite true, however, since $f ( z )$ only determines $Q ( z )$ mod $2 \pi i \mathbb { Z } ;$ for example, exp(2πiz) and the constant function 1 agree on the integers. 

It $i s ,$ however, true that $f ^ { \prime } / f = Q ^ { \prime }$ in this case, so knowing the logarithmic derivative at enough points almost determines $Q$ . This shows: 

Corollary 3.15 Suppose $f ( z )$ and $g ( z )$ are entire functions of order ρ with the same zeros, and $f ^ { \prime } / f = g ^ { \prime } / g$ at $\lfloor \rho \rfloor$ distinct points (where neither function vanishes). Then f is a constant multiple of $g$ . 

The minimum modulus. To control the result of division by a canonical product, we now estimate its minimum modulus. As an example — for sin $_ 1 ( z )$ , we have $m ( r ) \asymp 1$ for infinitely many r. 

Theorem 3.16 The minimum modulus of the canonical product $P ( z )$ associated to the sequence $\left( a _ { n } \right)$ with critical exponent α satisfies, for each $\epsilon > 0$ 2 

$$
m (r) \geq \exp (- r ^ {\alpha + \epsilon})
$$

for arbitrarily large $r _ { \cdot }$ . 

Proof. Fix $\epsilon > 0$ , and set $\log ^ { - } ( x ) = \operatorname* { m a x } ( 0 , \log ( 1 / x ) )$ . We must show that $\log ^ { - } m ( r ) = O ( r ^ { \alpha + \epsilon } )$ for arbitrarily large $r .$ 

We must be careful about which values of $r$ to consider, since $m ( r ) = 0$ whenever $r = \left| a _ { n } \right|$ . To this end, we fix $N > \alpha$ and exclude from consideration the balls $B _ { n }$ defined by $| z - a _ { n } | < 1 / r _ { n } ^ { N }$ . Since the sum of the radii of the excluded balls in finite, there are plenty of large circles $| z | = r$ which avoid $\bigcup B _ { n }$ 

To complete the proof, we will show that for z on such a circle of radius $r ,$ we have log $^ { - } | f ( z ) | = O ( r ^ { \alpha + \epsilon } )$ . Our preceding arguments already control the Weierstrass factors, so it remains to show that: 

$$
\sum_ {| z - a _ {n} | <   r} \log^ {-} | 1 - z / a _ {n} | = O (r ^ {\alpha + \epsilon}).
$$

(For $\left| z - a _ { n } \right| \geq r$ we have log $^ { - } | 1 - z / a _ { n } | \geq \log ^ { - } 1 = 0 . )$ Note that we must have $r _ { n } \le 2 r$ for $a _ { n }$ to appear in the sum above. Thus the number of terms in the sum is at most $N ( 2 r )$ . Because we have kept z away from $a _ { n } .$ , we also have 

$$
\log^ {-} | 1 - z / a _ {n}) | = O (\log r).
$$

Consequently 

$$
\sum_ {| z - a _ {n} | <   r} \log^ {-} | 1 - z / a _ {n}) | = O (N (2 r) \log r) = O (r ^ {\alpha + \epsilon}),
$$

as desired. 

Proof of the Hadamard factorization theorem. Let $f ( z )$ be an entire function of order $\rho$ with zeros $( a _ { i } )$ , and let $P ( z )$ be the corresponding canonical product. Then $P$ also has order $\rho ,$ as we have just seen. Since $f$ and $P$ have the same zeros, the quotient $f / P$ is an entire function with no zeros. Therefore $f / P = \exp ( Q ( z ) )$ for some entire function $Q ( z )$ . The lower bound on $m ( r )$ just established implies that Re $Q ( z ) = \log | f / P | = O ( | z | ^ { r h o + \epsilon } )$ on arbitrarily large circles. Using the Schwarz lemma, one can then deduce that $| Q ( z ) | = O ( r ^ { \rho + \epsilon } )$ on arbitrarily large circles. By Cauchy’s bound, $Q ( z )$ is then a polynomial, and clearly these estimates imply that $\deg ( Q ) \leq \rho .$ ■ 

## 3.2 The gamma function and trigonometric functions

There are $3$ natural periodic or almost periodic zero sets whose canonical products lead to entire functions of central importance: $\mathbb { Z } , \mathbb { Z } \oplus \tau \mathbb { Z }$ , and $\mathbb { Z } _ { - } =$ $\{ - 1 , - 2 , - 3 , . . . \}$ . The first and last lead to the trigonometric functions and the gamma function, which we will discuss below. The second leads into the theory of elliptic functions, which form the subject of a later chapter. 

Trigonometric functions. As a first application of Hadamard’s theorem, we determine the canonical factorization of the sine function: 

Theorem 3.17 We have 

$$
{\frac {\sin (\pi z)}{\pi z}} = \prod_ {n > 0} \left(1 - {\frac {z ^ {2}}{n ^ {2}}}\right).
$$

Proof. Indeed, the right hand side is a canonical product with $p = 1 ;$ ; the exponential terms for $\pm n$ have cancelled. On the left hand side, sin(πz) has order one, so the formula is correct up to a factor exp $Q ( z )$ where $Q ( z )$ has degree one. But since sin(πz) is odd, we conclude $Q$ has degree zero, and by checking the value of both sides at $z = 0$ we get $Q = 0$ ■ 

Use of the logarithmic derivative. For later application, we record some useful properties of the logarithmic derivative $f ^ { \prime } / f$ of an entire function $f ( z )$ 

1. We have $( f g ) ^ { \prime } / f g = f ^ { \prime } / f + g ^ { \prime } / g$ 

2. If $f ^ { \prime } / f = g ^ { \prime } / g$ , then $f = C g$ for some constant $C \neq 0$ 

3. We have $f ^ { \prime } ( a z + b ) / f ( a z + b ) = a ( f ^ { \prime } / f ) ( a z + b )$ 

Sine, cotangent and zeta. The product formula above gives, under logarithmic diferentiation, 

$$
\frac {(\sin (\pi z)) ^ {\prime}}{\sin (\pi z)} = \pi \cot (\pi z) = \frac {1}{z} + \sum_ {1} ^ {\infty} \frac {1}{z - n} + \frac {1}{z + n}.
$$

This formula is useful in its own right: it shows π cot(πz) has simple poles at all points of Z with residue one. This property can be used, for example, to evaluate $\textstyle \zeta ( 2 k ) = \sum _ { 1 } ^ { \infty } 1 / n ^ { 2 k }$ and other similar sums by the residue calculus — see the examples in Chapter 1. 

We note that the product formula for sin $( z )$ can also be used to prove $\zeta ( 2 ) = \pi ^ { 2 } / 6$ , by looking at the coeficient of $z ^ { 2 }$ on both sides of the equation. Similarly, by equating the coeficients of $z ^ { 4 } , z ^ { 6 }$ , etc., the sine formula shows that $\begin{array} { r } { \sum _ { a < b } 1 / ( a b ) ^ { 2 } = \pi ^ { 4 } / 5 ! , \sum _ { a < b < c } 1 / ( a b c ) ^ { 2 } = \pi ^ { 6 } / 7 ! } \end{array}$ , etc., so with some more work it can be used to evaluate ζ(2k). For example, we have 

$$
\zeta (4) = \left(\sum \frac {1}{a ^ {2}}\right) \left(\sum \frac {1}{b ^ {2}}\right) - 2 \left(\sum_ {a <   b} \frac {1}{(a b) ^ {2}}\right) = \frac {\pi^ {4}}{3 6} - \frac {\pi^ {4}}{6 0} = \frac {\pi^ {4}}{9 0}.
$$

Translation and duplication formulas. Many of the basic properties of the sine and cosine functions can be derived from the point of view of the uniqueness of an odd entire function with zeros at $\mathbb { Z } \pi$ . For example, equations si $\mathrm { n } ( z + \pi ) = \mathrm { s i n } ( z )$ and $\sin ( 2 z ) = 2 \sin ( z ) \sin ( z + \pi / 2 )$ hold up to a factor of $\exp ( a z + b )$ as a consequence of the fact that both sides have the same zero sets. 

Boundaries. In preparation for the study of the Γ function, we remark more generally that we have a group homomorphism 

$$
\delta : \mathcal {M} (\mathbb {C}) ^ {*} \to \mathcal {M} (\mathbb {C}) ^ {*}
$$

given by 

$$
\delta (f) = f (z + 1) / f (z).
$$

Its kernel is the functions that satisfy $f ( z ) = f ( z + 1 )$ . These are all of the form $f ( z ) = g ( \exp ( 2 \pi i z ) )$ , where $g ( z )$ is meromorphic. 

We emphasize that $\delta ( f g ) = \delta ( f ) \delta ( g )$ . The simplest examples are the exponentials: 

$$
\delta (a ^ {z}) = a.
$$

The Γ function arises when we progress to linear polynomials and try to solve $\delta ( f ) = z$ . Because we already know how to solve $\delta ( f ) = a ,$ it sufices to solve this new equation up to a constant, and then correct by an exponential factor. 

The gamma function. We now turn to a discussion of the extension of the factorial function $n \mapsto n !$ to the complex numbers. We will describe three approaches to $\Gamma ( z )$ , involving (i) infinite products, (ii) binomial coeficients and (iii) the Mellin transform, respectively. 

Half of a trigonometric function. We begin by studying the canonical product associated to the negative integers: namely 

$$
G (z) = \prod_ {1} ^ {\infty} \left(1 + \frac {z}{n}\right) e ^ {- z / n}.
$$

It has half the terms that appear in the factorization of $\sin ( \pi z )$ ; indeed, we have 

$$
G (z) G (- z) = \frac {\sin (\pi z)}{\pi z}.\tag{3.5}
$$

Euler’s constant. We have $G ( 0 ) = 1$ , but what is $G ( 1 ) ?$ To answer this, we define $\mathit { E u l e r } ^ { \prime } s$ constant by: 

$$
\gamma = \lim _ {n \to \infty} (1 + 2 + \dots + 1 / n) - \log (n + 1).
$$

This expression gives the limiting error obtained when one approximates $\textstyle { \int _ { 1 } ^ { n + 1 } d x } / { x }$ by n unit rectangles lying above the graph of $y = 1 / x$ . (The sum is finite because these areas can all be slid horizontally to lie disjointly inside a fixed rectangle of base one.) 

Then, using the fact that $( 1 + 1 ) ( 1 + 1 / 2 ) \cdot \cdot \cdot ( 1 + 1 / n ) = ( n + 1 )$ , we find $G ( 1 ) = \exp ( - \gamma )$ 

Functional equation. The functions $G ( z - 1 )$ and $z G ( z )$ have the same zeros. How are they related? $\mathrm { B y }$ Hadamard’s theorem, we have $G ( z - 1 ) =$ $z \exp ( a z + b ) G ( z )$ for $a , b$ . In fact: 

Theorem 3.18 We have $G ( z - 1 ) = z e ^ { \gamma } G ( z )$ 

Proof. We only know the value of $G ( z )$ at 0 and 1, making a direct calculation of the exponential factor slightly tricky. Instead, we will compare the derivative of both sides of the equation, or rather the logarithmic derivative, which is easier to compute. 

The logarithmic derivative of $z G ( z )$ is given by: 

$$
{\frac {1}{z}} + \sum_ {1} ^ {\infty} {\frac {1}{z + n}} - {\frac {1}{n}},
$$

while the logarithmic derivative of $G ( z - 1 )$ is just 

$$
\sum_ {1} ^ {\infty} \frac {1}{z + n - 1} - \frac {1}{n} = \frac {1}{z} - 1 + \sum_ {1} ^ {\infty} \frac {1}{z + n} - \frac {1}{n + 1}.
$$

Since $\begin{array} { r } { \sum _ { 1 } ^ { \infty } ( 1 / n - 1 / ( n + 1 ) ) } \end{array}$ telescopes to 1, these series are equal, and hence $G ( z - 1 )$ and $z G ( z )$ agree up to a constant. The value of this constant is determined by setting $z = 1$ ■ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/9130f579d2cf046d9ed6051d8476b434bc3660c4b2941ba1a72c231c245ec12d.jpg)



Figure 6. The Γ function.


The Γ function. We now define 

$$
\Gamma (z) = \frac {1}{z e ^ {\gamma z} G (z)}.
$$

Note especially that we have added a factor of $\exp ( \gamma z )$ to compensate for the multiplicative factor of $e ^ { \gamma }$ . This equation is sometimes written more explicitly as 

$$
z \Gamma (z) = e ^ {- \gamma z} \prod_ {n = 1} ^ {\infty} \left(1 + \frac {z}{n}\right) ^ {- 1} e ^ {z / n}.
$$

From the discussion above we find: 

1. $\Gamma ( z + 1 ) = z \Gamma ( z ) ; \Gamma ( 1 ) = 1$ ; and hence 

2. $\Gamma ( n + 1 ) = n !$ for $n \geq 0 ;$ equivalently: 

3. $n ! = n \Gamma ( n )$ ; 

4. $\Gamma ( z )$ has no zeros; and 

5. $\Gamma ( z )$ has simple poles at $0 , - 1 , - 2 , - 3 .$ 

Using the fact that 

$$
\Gamma (z - n) = \frac {\Gamma (z + 1)}{(z - n) \cdots (z - 1) z},
$$

we find 

$$
\mathrm{Res} _ {- n} (\Gamma (z)) = \frac {(- 1) ^ {n}}{n !}.
$$

From (3.5) we obtain Euler’s supplement 

$$
\frac {\pi}{\sin (\pi z)} = \Gamma (z) \Gamma (1 - z),
$$

which implies, for example: 

$$
\Gamma (1 / 2) = \sqrt {\pi}.
$$

Variants of the sine formula are: 

$$
\Gamma \left(\frac {1}{2} + z\right) \Gamma \left(\frac {1}{2} - z\right) = \frac {\pi}{\cos \pi z} \text {and} \Gamma (z) \Gamma (- z) = - \frac {\pi}{z \sin (\pi z)}.
$$

Using the fact that $\Gamma ( \overline { { z } } ) = \overline { { \Gamma ( z ) } }$ , we find from this last that 

$$
| \Gamma (i y) | ^ {2} = \frac {\pi}{y \sinh (\pi y)}.
$$

We also note that by the functional equation, $\Gamma ( z )$ has constant sign on each interval of the form $( n , n + 1 )$ ; in fact the sign is positive for $n > 0$ and $( - 1 ) ^ { n }$ for $n < 0$ 

Gauss’s formula. The formula above for the Γ function would not be easy to discover from scratch. Here is a formula that could also be taken as a simpler definition of the Gamma function. 

Theorem 3.19 We have 

$$
\Gamma (z) = \lim _ {n \to \infty} \frac {n ! n ^ {z}}{z (z + 1) \cdots (z + n)}.
$$

As motivation, we note that for integers z we have z! = lim $n ^ { z } { \binom { z + n } { n } } ^ { - 1 }$ 2 which is consistent with the formula above if we multiply both sides by z. Indeed, formally we have 

$$
\binom {z + n} {n} = \frac {(z + 1) \cdots (z + n)}{n !} \approx \frac {(n + 1) \cdots (n + z)}{z !} \approx \frac {n ^ {z}}{z !},
$$

and solving for $z ! = z \Gamma ( z )$ and taking the limit gives the formula above. Proof. By definition, we have: 

$$
\frac {1}{\Gamma (z)} = \lim _ {n \to \infty} z e ^ {\gamma z} \prod_ {k = 1} ^ {n} \left(1 + \frac {z}{k}\right) e ^ {- z / k}.
$$

Now $\gamma - 1 - 1 / 2 - \cdots - 1 / n \approx - \log ( n )$ , and $( 1 + z / k ) = ( k + z ) / k$ , so this becomes 

$$
\frac {1}{\Gamma (z)} = \lim _ {n \rightarrow \infty} \frac {z (z + 1) \cdots (z + n) n ^ {- z}}{n !},
$$

which gives the formula above. 

Corollary 3.20 We have $| \Gamma ( z ) | \le | \Gamma ( \mathrm { R e } z ) |$ for $a l l z .$ 

Proof. This inequality holds for each term in the product above. 

This Corollary gives us good estimates on $\Gamma ( z ) { : }$ it is uniformly bounded in any region of the form $0 < a < \mathrm { R e } ( z ) < b ;$ and for $- n < \operatorname { R e } z < b$ the function $z ( z + 1 ) \cdots ( z + n ) \Gamma ( z )$ is uniformly bounded. 

Characterizing $\Gamma ( z )$ . In fact these properties are enough to characterize the Γ function. 

Note that exp $( 2 \pi i z ) \Gamma ( z )$ satisfies the same functional equation as $\Gamma ( z )$ and its reciprocal still has order 1; but it violates the growth condition. The boundedness is also needed. 

Theorem 3.21 (Wielandt) If $F ( z + 1 ) = z F ( z )$ for $\operatorname { R e } z > 0 , F ( 1 ) = 1$ and $F ( z )$ is bounded on the strip $\{ z : \mathrm { R e } z \in [ 1 , 2 ] \}$ , then $F ( z ) = \Gamma ( z )$ 

Proof. The functional equation allows one to extend $F ( z )$ to a meromorphic function on the whole plane, whose poles and their residues agree with those of $\Gamma ( z )$ . Thus $G ( z ) = F ( z ) - \Gamma ( z )$ is entire, $G ( 0 ) = G ( 1 ) = 0$ and $G ( z + 1 ) =$ $z G ( z )$ . Our boundedness assumptions now imply that $G ( z ) = G ( z + 1 ) / z$ is bounded in the strip $S = \{ \mathrm { R e } z \in [ 0 , 1 ] \}$ , since it has a removable singularity at $z = 0$ . Thus $H ( z ) = G ( z ) G ( 1 - z )$ is also bounded in S. The functional equation for G implies $H ( z + 1 ) = - H ( z )$ (as in the sine formula), and thus H is a constant, which must be zero. ■ 

A duplication formula. As an application one can prove ‘multiple angle’ formulas for $\Gamma ( n z )$ . The simplest is: 

Corollary 3.22 We have $2 \sqrt { \pi } \Gamma ( 2 z ) = 2 ^ { 2 z } \Gamma ( z ) \Gamma ( z + 1 / 2 )$ 

Proof. Let $F ( z ) ~ = ~ \Gamma ( z / 2 ) \Gamma ( z / 2 + 1 / 2 )$ Then $F ( z + 1 ) = \Gamma ( z / 2 +$ $1 / 2 ) \Gamma ( z / 2 + 1 ) = z F ( z ) / 2$ . So if write instead $F ( z ) = 2 ^ { z } \Gamma ( z / 2 ) \Gamma ( z / 2 + 1 / 2 )$ then $F ( z + 1 ) = z F ( z )$ . Since $F ( z )$ is also bounded for $\mathrm { R e } z \in [ 1 , 2 ]$ , we have $F ( z ) = C \Gamma ( z )$ for some $C ;$ and indeed, $C = F ( 1 ) = 2 \Gamma ( 1 / 2 ) = 2 { \sqrt { 2 \pi } }$ . The result above now follows, upon replacing z with $2 z$ 

The integral representation: the Mellin transform. We now turn to a second motivation for introducing the Γ function. 

Theorem 3.23 For $\mathrm { R e } ( z ) > 0$ , we have 

$$
\Gamma (z) = \int_ {0} ^ {\infty} e ^ {- t} t ^ {z} \frac {d t}{t}.
$$

In other words, $\Gamma ( z )$ is the Mellin transform of the function $e ^ { - t }$ on $\mathbb { R } ^ { * }$ 

The Mellin transform is an integral against characters $\chi : \mathbb { R } ^ { * } \to \mathbb { C } ^ { * }$ (given by $\chi ( t ) = t ^ { z } )$ , and as such it can be compared to the Fourier transform (for the group R under addition) and to Gauss sums. Indeed the Gauss sum 

$$
\sigma (\chi) = \sum_ {(n, p) = 1} \chi (n) e ^ {2 \pi i n / p}
$$

is the analogue of the Gamma function for the group $( \mathbb { Z } / p ) ^ { * }$ 

Proof. Apply the uniqueness theorem above. 

Stirling’s formula. Here is a very brief introduction to the method of steepest descent, with the aim of explaining Stirling’s formula: as $s \to \infty$ 2 we have: 

$$
\Gamma (s) \sim \sqrt {\frac {2 \pi}{s}} \left(\frac {s}{e}\right) ^ {s}.
$$

The idea is to model $\begin{array} { r } { \Gamma ( s ) = \int _ { 0 } ^ { \infty } e ^ { - t } t ^ { s - 1 } } \end{array}$ dt by the more easily understood Gaussian integral: 

$$
\int_ {- \infty} ^ {\infty} e ^ {a - b (t - t _ {0}) ^ {2} / 2} d t = e ^ {a} \sqrt {2 \pi / b},
$$

which is itself proved using the identity 

$$
\left(\int_ {- \infty} ^ {\infty} e ^ {- x ^ {2} / 2} d x\right) ^ {2} = \int e ^ {- r ^ {2} / 2} r d r d \theta = 2 \pi .
$$

To this end we rewrite $\textstyle \Gamma ( s ) = \int _ { 0 } ^ { \infty } e ^ { \phi ( t ) } d t$ , where $\phi ( t ) = - t + ( s - 1 ) \log t$ Then $\phi ^ { \prime } ( t ) = - 1 + ( s - 1 ) / t$ vanishes at $t _ { 0 } = s - 1$ , with $\phi ^ { \prime \prime } ( t _ { 0 } ) = - ( s - 1 ) / t _ { 0 } ^ { 2 } =$ $- 1 / ( s - 1 )$ . So we have 

$$
\phi (t) \approx \phi (t _ {0}) + \phi^ {\prime \prime} (t _ {0}) (t - t _ {0}) ^ {2} / 2 = a - b (t - t _ {0}) ^ {2} / 2
$$

with $a = 1 - s + ( s - 1 ) \log ( s - 1 )$ and $b = 1 / ( s - 1 )$ . This gives 

$$
\Gamma (s) \sim e ^ {1 - s} (s - 1) ^ {s - 1} \sqrt {2 \pi (s - 1)}.
$$

Using the fact that $( s - 1 ) ^ { s } \sim s ^ { s } / e$ and ${ \sqrt { s - 1 } } \sim { \sqrt { s } }$ , this gives Stirling’s formula. 

As a simple check, we note that Stirling’s formula implies: 

$$
\lim {(n! / n ^ {n}) ^ {1 / n}} = 1 / e.
$$

This can be seen by interpreting $( 1 / n ) ( 2 / n ) ( 3 / n ) \cdot \cdot \cdot ( n / n )$ as the exponential of an integral, and using the fact that $\textstyle \int _ { 0 } ^ { 1 }$ log $x d x = - 1$ 

The name steepest descent comes from the fact that the real axis passes through the saddle pass of the absolute value of the integrand at its critical point, and proceeds in the direction where the absolute value decreases fastest. Compare [MH, p. 438]. 

## 3.3 Meromorphic functions: The Mittag-Lefler theorem

We now turn to the problem of describing meromorphic functions with prescribed principal parts. This means we specify a sequence of distinct points $a _ { n } \to \infty$ , and a finite Laurent tail 

$$
p _ {n} (z) = \frac {b _ {k}}{(z - a _ {n}) ^ {k}} + \dots + \frac {b _ {1}}{z - a _ {n}}
$$

at each point. (The values of k and $b _ { 1 } , \ldots , b _ { k }$ depend on $n . )$ We say $p _ { n } ( z )$ is the principal part of a meromorphic function f(z) if $f ( z ) - p _ { n } ( z )$ is holomorphic at $z = a _ { n }$ 

Theorem 3.24 For any sequence of points $a _ { n }  \infty$ and principal parts $p _ { n } ( z )$ , there exists a meromorphic function $f ( z )$ with poles exactly at $a _ { n }$ and with the prescribed principal parts. 

Proof. Let $q _ { n } ( z )$ be the polynomial given by truncating the power series for $p _ { n } ( z )$ so that $| p _ { n } ( z ) - q _ { n } ( z ) | < 2 ^ { - n }$ when $| z | < | a _ { n } | / 2$ . Then $f ( z ) =$ $\sum ( p _ { n } ( z ) - q _ { n } ( z ) )$ is the desired function. ■ 

Singly-periodic functions. (This is a hint of the theory of elliptic or doubly-periodic functions to come.) 

Any meromorphic function satisfying $f ( z + 1 ) = f ( z )$ has the form $f ( z ) =$ $F ( e ^ { 2 \pi i z } )$ for some meromorphic function $F : \mathbb { C } ^ { * } \to { \widehat { \mathbb { C } } }$ . This leads to formulas such as: 

$$
\sum_ {- \infty} ^ {\infty} \frac {1}{(z - n) ^ {2}} = \frac {\pi^ {2}}{\sin^ {2} (\pi z)}.
$$

Note that the right hand side is a sum of principal parts. Also, compare this to the series for $\pi \cot ( \pi z )$ 

To verify this equation, first note that $| z - n | ^ { 2 } \geq | \operatorname { I m } z | ^ { 2 } + n ^ { 2 } - O ( 1 )$ for $0 \leq \mathrm { R e } z \leq 1$ , and hence the sum on the left converges uniformly in this strip so long as $| \operatorname { I m } z | \geq 1$ . Thus both sides tends to 0 as $| \operatorname { I m } z | \to \infty$ . But their diference is holomorphic and periodic, and so it must vanish identically. 

On the other hand, by evaluating the constant term in the Laurent series on both sides, we obtain the formula $\textstyle \sum _ { 1 } ^ { \infty } 1 / n ^ { 2 } = \pi ^ { 2 } / 6$ 

From Mittag–Lefler to Weierstrass. The Weierstrass Theorem — that there exists a function $g ( z )$ with prescribed zeros — is a Corollary of the Mittag–Lefler theorem (which historically came later). 

Indeed, to construct an entire function with zeros of multiplicities $m _ { n }$ at distinct points $a _ { n }  \infty ,$ , we can simply first construct a meromorphic function $f ( z )$ with principle part $p _ { n } ( z ) = m _ { n } / ( z - a _ { n } )$ at $a _ { n }$ , and then take $\begin{array} { r } { g ( z ) = \exp ( \int f ( z ) d z ) } \end{array}$ . Since the residues of $f ( z )$ are integers, the integral is only well-defined modulo $2 \pi i \mathbb { Z }$ , but this is suficient to make its exponential well-defined. 

...this topsy–turvy way of doing things (die Dinge auf dem Kopf zu stellen) should be not sanctioned by anyone who sees mathematics as something other than a disordered heap of mathematical results. 

—A. Pringsheim, 1915. 

(See [Re, p.131].) 

## 3.4 Exercises

1. Prove that for any nonzero polynomial $p ( z )$ and any $\lambda \neq 0$ , the function $f ( z ) = p ( z ) - e ^ { \lambda z }$ has infinitely many zeros. 

2. Let $\begin{array} { r } { M ( r ) = \operatorname* { s u p } _ { | z | = r } | f ( z ) | } \end{array}$ where $f : \mathbb { C } \to \mathbb { C }$ is an analytic function, not identically equal to zero. Suppose $M ( r ^ { 2 } ) ^ { 2 } = M ( r ) M ( r ^ { 3 } )$ for some $r > 0 , r \neq 1$ . Prove that $f ( z ) = a z ^ { n }$ for some $a \neq 0$ and integer $n \geq 0$ 

3. Prove there is no nonzero analytic function $f : \Delta  \Delta$ with zeros at the points $a _ { n } = 1 - 1 / ( n + 1 ) , n = 1 , 2 , 3 , 4 , . . . .$ (Thus in contrast to $f : \mathbb { C } \to \mathbb { C }$ , the zeros of a map $f : \Delta  \Delta$ cannot be an arbitrary discrete set. Hint: consider $f ( 0 ) / B _ { n } ( 0 )$ , where $B _ { n } : \Delta \to \Delta$ is a proper map of degree n with zeros at $a _ { 1 } , \ldots , a _ { n } . )$ 

4. Formulate and prove an infinite product formula for $\sin ^ { 2 } ( \sqrt { z } )$ 

5. Give an example of a canonical product $\begin{array} { r } { f ( z ) = \prod _ { 1 } ^ { \infty } ( 1 - z / a _ { n } ) } \end{array}$ that has order exactly 1. 

6. Show that if τ ∈ H is fixed then 

$$
\theta (z) = \sum_ {n = - \infty} ^ {\infty} \exp (2 \pi i n ^ {2} \tau) \exp (2 \pi i n z)
$$

is an entire function of order 2. 

7. Prove that for any sequences $a _ { n } , b _ { n } \in \mathbb { C }$ with $a _ { n }  \infty$ , there exists an entire function such that $f ( a _ { n } ) = b _ { n }$ . (Hint: write $\begin{array} { r } { f ( z ) = \sum g _ { n } ( z ) } \end{array}$ where $g _ { n }$ is a polynomial constructed by induction, such that $g _ { n } ( a _ { i } ) =$ 0 for $\begin{array} { r } { i < n , \ g _ { n } ( a _ { n } ) \ = \ b _ { n } - \sum _ { 1 } ^ { n - 1 } g _ { i } ( a _ { n } ) } \end{array}$ , and $| g _ { n } ( z ) | < 2 ^ { - n }$ when $| z | < | a _ { n } | / 2 . )$ 

8. Show that if $f , g \in { \mathcal { O } } ( \mathbb { C } )$ have no common zeros, then $( f , g ) = ( 1 ) \quad$ ; i.e. show there exist $r , s \in { \mathcal { O } } ( \mathbb { C } )$ such that $f r + g s = 1$ Hint: write $1 / ( f g ) = F + G$ , where F only has poles at the zeros of f and G has zeros only at the zeros of g. (Why is this possible?) 

9. Let $\mathcal { O } ( \mathbb { C } )$ and $\mathcal { M } ( \mathbb { C } )$ be the rings of analytic and meromorphic functions on C. Show that $\mathcal { O } ( \mathbb { C } )$ is integrally closed in $\mathcal { M } ( \mathbb { C } )$ . (The means any $f \in \mathcal { M } ( \mathbb { C } )$ satisfying a monic polynomial $p ( X ) \ \in \ O ( \mathbb { C } ) [ X ]$ is actually in $\mathcal { O } ( \mathbb { C } ) . )$ 

Is M(C) algebraically closed? 

10. Fix $\rho \geq 0$ and let $\mathcal { O } _ { \rho } ( \mathbb { C } )$ be the set of entire functions of order $\leq \rho .$ Show that $\mathcal { O } _ { \rho } ( \mathbb { C } )$ is a ring, and that $\mathcal { O } _ { \rho } ( \mathbb { C } )$ is integrally closed in $\mathcal { M } ( \mathbb { C } )$ 

11. Prove that any finitely-generated ideal $I \subset { \mathcal { O } } ( \mathbb { C } )$ is principal. 

12. Let $I = ( f _ { 1 } , f _ { 2 } , \ldots ) \subset \mathcal { O } ( \mathbb { C } )$ be the ideal generated by the sequence of functions $f _ { n } ( z ) = \sin ( z / n ) / z$ . Prove that $I \neq { \mathcal { O } } ( \mathbb { C } )$ and I is not contained in any proper principal ideal. Conclude that $\mathcal { O } ( \mathbb { C } )$ is not a PID and that $\mathcal O ( \mathbb C )$ contains maximal ideals that are not of the form $( z - a )$ 

13. Express $\begin{array} { r } { f ( z ) = \sum _ { n = - \infty } ^ { \infty } ( z - n ) ^ { - 4 } } \end{array}$ in terms of trigonometric functions, and use your result to evaluate $\textstyle \sum _ { 1 } ^ { \infty } 1 / n ^ { 4 }$ 

14. Let $f ( x )$ be a positive continuous function on R. Prove that there exists a nonzero entire function $g ( z )$ such that $0 \leq g ( x ) < f ( x )$ for all $x \in \mathbb { R }$ 

15. Prove there is no nonconstant analytic function $f : \Delta \to \Delta$ with zeros at the points $z _ { n } = 1 - 1 / ( n + 1 ) , n = 1 , 2 , 3 , . . . .$ (Hint: consider $f ( 0 ) / B _ { n } ( 0 )$ , where $B _ { n } ( z )$ is a Blaschke product with zeros at $z _ { 1 } , \ldots , z _ { n } . )$ 

16. Prove: 

$$
\frac {\coth (\pi)}{1 ^ {7}} + \frac {\coth (2 \pi)}{2 ^ {7}} + \frac {\coth (3 \pi)}{3 ^ {7}} + \ldots = \frac {1 9 \pi^ {7}}{5 6 7 0 0}.
$$

(Hint: you may use the fact that the residue of $\cot ( \pi z ) \coth ( \pi z ) / z ^ { 7 }$ at $z = 0 { \mathrm { ~ i s ~ } } - 1 9 \pi ^ { 6 } / 1 4 1 7 5 . )$ 

17. Find the orders of the entire functions $\sin ^ { 2 } ( \sqrt { z } )$ and $\exp ( \sin ( z ) )$ . 

18. Let $f ( z )$ be an entire function of finite order with simple zeros at the points $z = n + i m , ( n , m ) \in \mathbb { Z } ^ { 2 }$ . Show there are polynomials $P$ and $Q$ such that $f ( z + 1 ) = e ^ { P ( z ) } f ( z )$ and $f ( z + i ) = e ^ { Q ( z ) } f ( z )$ . Prove that at least one of P and $Q$ is nonzero. 

19. Show that for any $\alpha > 0$ we have: 

$$
\int_ {0} ^ {\infty} \exp (- x ^ {\alpha}) d x = \alpha^ {- 1} \Gamma (\alpha^ {- 1}).
$$

(This generalizes the formula $\begin{array} { r } { \int _ { 0 } ^ { \infty } \exp ( - x ^ { 2 } ) d x = \sqrt { \pi } / 2 . ) } \end{array}$ 

20. State and prove an asymptotic formula for $\Gamma ^ { \prime } ( x )$ as $x  + \infty$ along the real axis. (In other words, find a more elementary function $A ( x )$ such that $\Gamma ^ { \prime } ( x ) / A ( x )  1 . )$ 

21. Prove or disprove: $\Gamma ^ { \prime } ( 3 / 2 ) = 0$ 

22. Show that the entire function $1 / \Gamma ( z )$ has order one, but there is no constant $C > 0$ such that $1 / \Gamma ( z ) = O ( \exp ( C | z | ) )$ ). 

23. Evaluate $\Gamma ( 1 / 3 ) \Gamma ( 2 / 3 )$ . Then find a formula for $\Gamma ( 3 z )$ in terms of Γ at $z , z + 1 / 3$ and $z + 2 / 3$ 

24. Prove that $\begin{array} { r } { \int _ { 0 } ^ { 1 } \log \Gamma ( t ) d t = \log \sqrt { 2 \pi } } \end{array}$ , using the duplication formula for Γ(2z). 

25. Show that for any polynomial $p ( z )$ , there exists a meromorphic function $f ( z )$ such that $f ( z + 1 ) = p ( z ) f ( z )$ 

26. State and prove a necessary and suficient condition for a meromorphic 1-form $\omega = \omega ( z )$ dz on C to be the logarithmic derivative, $\omega = d \log f =$ $f ^ { \prime } ( z ) / f ( z ) d z$ , of a meromorphic function $f ( z )$ 

27. Give an example of an entire function of order $1 / 3$ 

28. Let $\langle F _ { p } ( z ) \rangle$ be a sequence of analytic functions with $F _ { p } ( 1 ) = 0$ , with no other zeros, and with $F _ { p } ( z ) \to 1$ uniformly on compact subsets of $\mathbb { C } - \{ 1 \}$ . Let $0 \neq a _ { n }  \infty$ in C. Show there exist $p _ { n }$ such that $\begin{array} { r } { G ( z ) = \prod F _ { p _ { n } } ( z / a _ { n } ) } \end{array}$ converges absolutely on $\mathbb { C } ,$ giving an analytic function with zeros at $\left. a _ { n } \right.$ and nowhere else. 

## 29. Prove Wallis’s formula

$$
\frac {\pi}{2} = \frac {2 \cdot 2 \cdot 4 \cdot 4 \cdot 6 \cdot 6 \cdots}{1 \cdot 3 \cdot 3 \cdot 5 \cdot 5 \cdot 7 \cdots}.
$$

(Hint: use the fact that sin $\iota ( \pi / 2 ) = 1 . )$ 

30. Let $f$ and g be nonconstant entire functions, and suppose that $f \circ g =$ $f .$ Prove that $g \in \operatorname { A u t } ( \mathbb { C } )$ 

31. Give an example of an entire function of finite order $\rho$ such that (log log $M ( r ) ) / \log ( r )$ does not converge to $\rho$ as $r  \infty$ 

32. Use the method of stationary phase to estimate the average value of $\sin ( x ) ^ { 1 0 0 }$ by hand. (Do not use a calculator. The exact answer is about $1 / 1 2 . )$ 

33. Let $M ( x ) > 0$ be a continuous function on $\mathbb { R } .$ 

(i) Prove there exists an entire function with $| f ( x ) | > M ( x )$ for all $x \in \mathbb { R }$ 

(ii) Prove there exists an entire function with $0 < | g ( x ) | < M ( x )$ for all $x \in \mathbb { R }$ 

(iii) Prove there does not exist an entire function with $| f ( z ) | > | z |$ for all $z \in \mathbb { C }$ 

34. Show there is a constant $\alpha \in [ 0 , 1 ]$ such that $\begin{array} { r } { \sum _ { 1 } ^ { n } 1 / ( k + \alpha ) = \log ( n ) + } \end{array}$ $o ( 1 )$ 

## 4 Conformal mapping

We now turn to the theory of analytic functions as mappings. Here the dominant operation is composition, rather than addition or multiplication. 

## 4.1 The Riemann mapping theorem

A conformal homeomorphisms between plane domains is an isomorphism in the category of Riemann surfaces. The first main result classifies these domains when they are simply-connected. 

Theorem 4.1 (Riemann mapping theorem) Let $U ~ \subset \ \mathbb { C }$ be a simply connected domain, other than C itself. Then there exists a conformal homeomorphism $f : U \to \Delta$ 

The same result holds for any simply-connected region $U \subset { \widehat { \mathbb { C } } }$ such that $| { \widehat { \mathbb { C } } } - U | \geq 1$ . Note that $\pi _ { 1 } ( U ) = ( 1 ) { \mathrm { i f f } } \ { \widehat { \mathbb { C } } } - U$ is connected, so the complement is either empty, one point or a nontrivial continuum. 

The conformal radius and the hyperbolic metric. Since $\operatorname { A u t } ( \Delta )$ is large, the Riemann map is not unique. It can be made unique by picking a point $p \in \Delta$ and requiring $f ( p ) = 0$ and $f ^ { \prime } ( p ) > 0$ . The value of $f ^ { \prime } ( p )$ is an interesting invariant of $( U , p )$ ; its reciprocal is called the conformal radius $r ( U , p )$ of $U$ with center p. 

It is easy to show that the hyperbolic metric $\rho _ { U } = \rho _ { U } ( z )$ dz satisfies $\rho _ { U } ( p ) = 2 / r ( U , p )$ . To check the constant, consider the case where $( U , p ) =$ $( \Delta , 0 )$ 

## Examples of Riemann maps.

1. We first note that $\Delta \cong \mathbb { H } , { \mathrm { e . g } }$ . by the M¨obius transformation $A ( z ) =$ $- i ( z - 1 ) / ( z + 1 )$ . We also remark that $A : S ^ { 1 } \to { \dot { \operatorname { \sigma } } } .$ Rb becomes in angular coordinates, 

$$
A (\theta) = \frac {2}{2 i} \frac {e ^ {i \theta / 2} - e ^ {- i \theta / 2}}{e ^ {i \theta / 2} + e ^ {- i \theta / 2}} = \tan (\theta / 2).
$$

This is the change of variables used in calculus to integrate rational functions of sine and cosine. 

2. We also remark that $( \Delta , 0 ) \cong ( \Delta , p )$ , and $( \mathbb { H } , i ) \cong ( \mathbb { H } , p )$ , as can be seen using the M¨obius transformations $B ( z ) = ( z + p ) / ( 1 + \overline { { p } } z )$ and $C ( z ) = a z + b$ where $p = a i + b$ 

3. Of course any region in $\widehat { \mathbb { C } }$ bounded by a circle (or line) is also isomorphic to $\Delta$ . 

4. Let $L \subset { \widehat { \mathbb { C } } }$ be a lune – the region between two circular arcs. Apply a M¨obius transformation so the vertices of L are at 0 and ∞; then after a rotation, we can assume $L = \left\{ z \ : \ 0 < \arg z < \alpha \right\}$ , and $f ( z ) = z ^ { \pi / \alpha }$ send L to H. (This illustrates the idea that the Riemann map $U \cong \Delta$ is often constructed as a composition of several simple transformations.) 

5. The map $f ( z ) = z + 1 / z \quad$ sends the region $\Omega = \mathbb { H } - \overline { { \Delta } }$ to H. This is a particular case of a lune. 

6. The map $f : \mathbb { H } \to \mathbb { C } - [ 0 , \infty )$ given by $f ( z ) = z ^ { 2 }$ is conformal. 

7. The strip $S = \{ z \ : \ 0 < \mathrm { I m } z < \pi \}$ is a lune with angle zero; it is sent to H by $f ( z ) = e ^ { z }$ . The region between any two tangent circles is isomorphic to S by a M¨obius transformation. 

This is related to the problem of extending the harmonic function $u ( z ) = 1$ for Im $z > 0$ and 0 for Im $z < 0$ from $S ^ { 1 }$ to $\Delta ;$ we can take $u = \operatorname { R e } f ( z ) / \pi$ where $f : \Delta  S$ sends ±1 to the two ends of $S$ . 

8. Let us write $S = S _ { + }$ and $S _ { - }$ according to the sign of $\operatorname { R e } ( z )$ . Note that $f ( z ) = e ^ { z }$ sends the imaginary axis to $S ^ { 1 }$ . Thus $f$ sends $S _ { - }$ to $\Delta \cap$ H, and sends $S _ { + } \mathrm { ~ t o ~ } \mathbb { H } - \overline { { \Delta } }$ . Both of these regions are lunes. The map $g ( z ) = ( e ^ { z } + e ^ { - z } ) / 2 = \cosh ( z )$ sends $f ( S _ { - } )$ to −H and $f ( S _ { + } )$ to $+ \mathbb { H }$ 

9. As a variation on the discussion above, we observe that $f ( z ) = \cos z $ maps the half-strip $T \subset \mathbb { H }$ defined by $0 < \operatorname { R e } z < \pi \ { \mathrm { t o } } \ - \mathbb { H } .$ . Indeed, $\cos ( z ) = ( e ^ { i z } + e ^ { - i z } ) / 2$ is simply the composition of the map $z \mapsto e ^ { i z }$ ， which sends $T$ to $\Delta \cap \mathbb { H }$ , with the map $g ( z ) = ( z + 1 / z ) / 2$ 

If we reflect T through its sides, we obtain a tiling of C. The map $\cos ( z )$ sends half the tiles to H and the other half to −H, as can be seen by Schwarz reflection. 

10. One last trigonometric example: the map $f ( z ) = \sin ( z )$ sends $T =$ $\{ z \in \mathbb { H } : 0 < \mathrm { R e } z < \pi / 2 \}$ to the first quadrant. As an alternative way to see this, use the fact that si $\mathrm { n } ( i y ) = \sinh ( i y )$ and $\sin ( \pi / 2 + i y ) =$ $\cosh ( y )$ 

Consequently sin $\boldsymbol { \mathrm { \Omega } } ^ { 2 } ( z )$ maps T to H. This is consistent with the previous example, because $\sin ^ { 2 } ( z ) = ( 1 - \cos ( 2 z ) ) / 2$ 

11. We note that $\Delta ^ { * }$ is isomorphic to $\mathbb { C } - \overline { { \Delta } } \mathrm { ~ b y ~ } z \mapsto 1 / z$ . The Riemann mapping theorem shows there is a conformal map 

$$
\mathbb {C} - \overline {{\Delta}} \to \mathbb {C} - K
$$

for any connected set K with $| K | > 1$ 

Univalence and compactness. To begin the proof of the Riemann mapping theorem, we recall a few fundamental facts. 

Let us say $f : U \to \mathbb { C }$ is univalent if f is injective and analytic. By injectivity, its inverse is analytic, and $f$ provides a homeomorphism between $U$ and $V = f ( U )$ . (It need not provide a homeomorphism between their closures.) We then have: 

Lemma 4.2 Let $f _ { n } : U \to \mathbb { C }$ be a sequence of univalent maps, converging locally uniformly to $f : U \to \mathbb { C }$ . If f is nonconstant, it too is univalent. 

Proof. Suppose $f ( a ) \ = \ f ( b )$ with $a \neq b$ , but f is nonconstant. Then $g ( z ) = f ( z ) - f ( b )$ has a zero at $z = a$ and $g ( z ) = \operatorname* { l i m } g _ { n } ( z ) = f _ { n } ( z ) - f _ { n } ( b )$ It follows by Rouch´e’s theorem that for $n \gg 0$ we have $g _ { n } ( a _ { n } ) = 0$ with $a _ { n } \to a$ . But then $f _ { n } ( a _ { n } ) = f _ { n } ( b )$ , contrary to univalence of $f _ { n }$ . ■ 

Lemma 4.3 The space of analytic maps $f : U \to { \overline { { \Delta } } }$ is compact in the topology of locally uniform convergence. 

Proof. This is a consequence of Arzela-Ascoli and the fact that $| f ^ { \prime } ( z ) | \leq$ $1 / d ( z , \partial U )$ by Cauchy’s integral formula. ■ 

Lemma 4.4 $I f U \subset \mathbb { C }$ is simply-connected and $0 \not \in U$ , then there exists a univalent map $f : U \to \mathbb { C }$ such that $f ( z ) ^ { 2 } = z$ 

Proof of the Riemann mapping theorem. Pick $p \in U$ and let $\mathcal { F }$ denote the space of univalent maps $f : ( U , p ) \to ( \Delta , 0 )$ . For convenience, we will also impose the condition that $f ^ { \prime } ( p ) > 0$ 

We first observe that $\mathcal { F }$ is nonempty. This is clear if U is bounded. It is also true if $U \neq \mathbb { C }$ , for in this case we can translate to $0 \not \in U ;$ then the image V of a particular branched of ${ \sqrt { z } } : U \to \mathbb { C }$ is disjoint from $- V .$ , so by composing with $1 / ( z - a ) , a \in - V$ , we obtain a univalent map from $U$ to a bounded region. 

Note that if $B ( p , r ) \subset U$ , then by the Schwarz lemma we have $| f ^ { \prime } ( p ) | \leq$ $1 / r$ for all $f \in { \mathcal { F } }$ . Thus $M = \operatorname* { s u p } _ { \mathcal { F } } f ^ { \prime } ( p )$ is finite. By the preceding lemmas, the bound M is actually realized: there exists an $f \in { \mathcal { F } }$ such that $f ^ { \prime } ( p ) = M$ 

To complete the proof, we need to show $f ( U ) = \Delta$ . If not, there is an $a \in \Delta - f ( U )$ . Let $A : \Delta  \Delta$ be an automorphism such that $A ( a ) = 0$ . Let $s ( z ) = z ^ { 2 }$ , and construct a branched of $s ^ { - 1 }$ on the simply-connected region $A ( f ( U ) ) \subset \Delta ^ { * }$ . Let $B : \Delta  \Delta$ be an automorphism such that 

$$
g = B \circ s ^ {- 1} \circ A \circ f: U \to \Delta
$$

satisfies $g ( p ) = 0$ and $g ^ { \prime } ( p ) > 0$ . Then $g \in { \mathcal { F } }$ as well. 

Now notice that $f = ( A \circ s \circ B ) \circ g = h \circ g$ . By construction, $h : \Delta \to \Delta$ is a proper map of degree two, with $h ( 0 ) = 0$ . Thus $| h ^ { \prime } ( 0 ) | < 1$ by the Schwarz lemma. But $g ^ { \prime } ( 0 ) = h ^ { \prime } ( 0 ) f ^ { \prime } ( 0 )$ , so $g ^ { \prime } ( 0 ) > f ^ { \prime } ( 0 ) = M$ , contrary to the definition of M since $g \in { \mathcal { F } }$ 

Thus f must have been surjective after all, so it provides the desired conformal map between U and ∆. ■ 

Boundary behavior and exotic domains. It is now convenient to reverse domain and range and consider a Riemann map $f : \Delta \to U \subset \mathbb { C }$ . We will investigate the question of extending f at least to a continuous map on $\partial U$ 

To fully appreciate the power of the Riemann mapping theorem, it is useful to contemplate how exotic target of a conformal $f : \Delta  U$ might be. For example, every if $U$ is a Jordan domain, its boundary might be fractal (like the Koch snowflake curve) or it might even have positive area. On the other hand, the boundary might contain features like a comb or the topologists sine curve, that render some boundary points inaccessible. 

The next few results show that nevertheless, the Riemann map does extend continuously to $S ^ { 1 } = \partial \Delta$ whenever ∂U is tame enough for this to happen. 

Jordan domains. Here is one of the main results. Recall that a compact set $J \subset \mathbb { C }$ is a Jordan curve if it is homeomorphic to a circle. 

Theorem 4.5 If ∂U is a Jordan curve, then any conformal map $f : \Delta  U$ extends to a homeomorphism between $\overline { { \Delta } }$ and $\overline { U }$ . 

Length–area. Here is the basic argument, exploiting the fact that f stretches all directions by the same factor, $\left| f ^ { \prime } ( z ) \right|$ 

Let $R ( a , b ) = [ 0 , a ] \times [ 0 , b ] \subset \mathbb { C }$ . For each $y \in [ 0 , b ]$ , let $L _ { y } = [ 0 , a ] \times \{ y \}$ Then we have 

Lemma 4.6 For any conformal map $f : R ( a , b ) \to U \subset \mathbb { C }$ , there exists a $y \in [ 0 , b ]$ such that 

$$
b ^ {2} \operatorname{length} (f (L _ {y})) ^ {2} \leq \operatorname{area} (U) \operatorname{area} (R).
$$

In other words, the length of the image of some horizontal line is bounded above by $\sqrt { \mathrm { a r e a } ( U ) a / b }$ 

Corollary 4.7 If area $, ( U ) = \operatorname { a r e a } ( R ( a , b ) )$ , then the image of some horizontal line is shorter in U (or at least no longer). 

Proof of Lemma 4.6 The average length of $f ( L _ { y } )$ , squared, satisfies 

$$
\begin{array}{c} \left(\frac {1}{b} \int_ {0} ^ {b} \mathrm{length} (f (L _ {y}))   d y\right) ^ {2} = \frac {1}{b ^ {2}} \left(\int_ {R (a, b)} | f ^ {\prime} (z) |   | d z | ^ {2}\right) ^ {2} \\ \leq \frac {1}{b ^ {2}} \int 1 ^ {2} \int | f ^ {\prime} | ^ {2} = \frac {\mathrm{area} (U)   \mathrm{area} (R (a , b))}{b ^ {2}}. \end{array}
$$

Since the average exceeds the minimum, the result follows. 

Jordan curves. Here is a basic fact about a Jordan curve $J \subset \mathbb { C }$ . Given $a , b \in J ,$ let $[ a , b ] \subset J$ be the subarc joining these two points with smallest diameter. Then diam $[ a , b ] \to 0 { \mathrm { ~ i f ~ } } | a - b | \to 0$ 

Proof of Theorem 4.5. Given a point $z \in \partial \Delta$ , map $\Delta$ to an infinite strip, sending z to one end. Then there is a sequence of disjoint squares in the strip tending towards that end. The images of these squares have areas tending to zero, so there are cross-cuts $\gamma _ { n } \subset \overline { { \Delta } }$ enclosing z such that length $( f ( \gamma _ { n } ) )  0$ Thus the endpoints of $f ( \gamma _ { n } )$ converge to points $a _ { n } , b _ { n } \in J _ { \cdot }$ , with $z \in [ a _ { n } , b _ { n } ]$ for $n \gg 0$ . Since diam $[ a _ { n } , b _ { n } ] \to 0$ , the disk bounded by $f ( \gamma _ { n } ) \cup [ a _ { n } , b _ { n } ]$ shrinks to a point $p ,$ and this implies $f ( z _ { n } ) \to p$ whenever $z _ { n }  z$ in $\Delta$ 

Consequently f extends to a continuous map $S ^ { 1 } \to J$ with $f ( z ) = p .$ We claim $f$ is injective. Indeed, if $f ( a ) = f ( b )$ for $a \neq b$ in $S ^ { 1 }$ , then we can join $a , b$ by an arc γ in $\Delta$ which maps to an embedded loop $f ( \gamma )$ meeting J in the single point $p = f ( a ) = f ( b )$ . Then one of the two components of $J - \{ a , b \}$ must also map to p, since $f | \Delta$ is a homeomorphism. But if $f$ is constant along a subarc of $J ,$ then $f$ is constant by Schwarz reflection, a contradiction. ■ 

Local connectivity. The key point in the proof above is the following property of a Jordan domain ${ \overline { { U } } } ;$ if $a , b \in \partial U$ are joined by a short arc $\alpha \subset U$ , then the disk cut of by α has small diameter. This principle is called ‘short dam, small lake’. 

A compact set K is locally connected if for every open set $U \subset K$ and $x \in U$ there is a connected open set with $x \in V \subset U$ 

Exercise. If there exists a continuous surjective map $f : S ^ { 1 } \to K$ , then K is locally connected. 

The argument in the proof of Theorem 4.5 furnishes short cross-cuts for any Riemann map, so it also shows: 

Theorem 4.8 The Riemann map extends continuously to $S ^ { 1 } ~ i f f \partial U$ is $l o -$ cally connected. 

Finally, using Schwarz reflection one has the useful statement: 

Theorem 4.9 The Riemann map extends analytically across an arc $\alpha \subset S ^ { 1 }$ $i f f ( \alpha )$ is a real-analytic arc in $\partial U$ 

The converse is almost, but not quite, true — the map $f : \mathbb { H } \to \mathbb { C }$ given by $f ( z ) = z ^ { 2 }$ extends analytically over the real axis, but the image has an endpoint. 

Remark. The length–area method also easily shows: 

Theorem 4.10 Any Riemann mapping $f : \Delta  \mathbb { C }$ has radial limits almost everywhere; that is, lim $\operatorname { 1 } _ { r \to 1 } f ( r e ^ { i \theta } )$ exists for almost every $\theta .$ . 

Proof. We may assume the image of $f$ is bounded; then $\int | f ^ { \prime } | ^ { 2 } < \infty$ , which implies by Cauchy-Schwarz that $\int | f ^ { \prime } | < \infty$ along almost every ray. ■ 

More generally, it is known that any bounded analytic function has radial limits a.e. By [Ko], not much more can be said — given a $G _ { \delta \sigma }$ set $A \subset S ^ { 1 }$ of measure zero, there exists a bounded analytic function that fails to have radial limits exactly on the set A. For Riemann mappings, radial limits exist except outside a very small set — the exceptional set A has capacity zero and in particular $\mathrm { H } . \mathrm { d i m } ( A ) = 0$ 

Harmonic functions and conformal maps. Recalling that if u is harmonic and $f$ is analytic then $u \circ f$ is also harmonic, it is now a simple matter to solve the Dirichlet problem (at least implicitly) on any Jordan domain. 

Theorem 4.11 For any Jordan domain $U \subset \mathbb { C }$ , there exists a unique map $P : C ( \partial U )  C ( { \overline { { U } } } )$ such that $P u | \partial U = u$ and Pu is harmonic in $U$ . 

Proof. Let $f : \overline { { \Delta } }  \overline { { U } }$ be the Riemann map, and let $P u = P _ { 0 } ( u \circ f ) \circ f ^ { - 1 }$ 2 where $P _ { 0 }$ is given by the Poisson kernel on the unit disk. ■ 

It is interesting to note that analogous theorems do hold in $\mathbb { R } ^ { n }$ , where almost no conformal mappings are available. The more general results concern elliptic boundary value problems and require new techniques. 

Annuli. A domain $U \subset { \widehat { \mathbb { C } } }$ is an annulus if ${ \widehat { \mathbb { C } } } - U = K _ { 1 } \sqcup K _ { 2 }$ has exactly two connected components. Equivalently, $\pi _ { 1 } ( U ) \cong \mathbb { Z }$ . Note: in general $H _ { 0 } ( S ^ { 2 } - U ) \cong H _ { 1 } ( U )$ ; this is an example of Alexander duality. 

The standard annulus is $A ( R ) = \{ z \ : \ 1 < | z | < R \}$ . Other examples of annuli are $\mathbb { C } ^ { * }$ and $\Delta ^ { * }$ . Exercise: none of these annuli are isomorphic. 

Theorem 4.12 The universal cover of any annulus $U \subset { \widehat { \mathbb { C } } }$ is isomorphic to $\mathbb { C } o r \mathbb { H } .$ 

Proof. We may suppose the two complementary components of U contain 0 and $\infty$ respectively. Then the map $U \hookrightarrow \mathbb { C } ^ { * }$ induces an isomorphism $\pi _ { 1 } ( U ) \cong \pi _ { 1 } ( \mathbb { C } ^ { * } ) \cong \mathbb { Z }$ . The universal cover of $\mathbb { C } ^ { * }$ is given by $\pi : \mathbb { C } \to \mathbb { C } ^ { * }$ 2 $\pi ( z ) = e ^ { z }$ , so 

$$
V = \log U = \pi^ {- 1} (U) \subset \mathbb {C}
$$

gives the universal cover of U. By the Riemann mapping theorem, V itself is isomorphic to H or C. ■ 

Remark. Clearly $U \cong \Delta ^ { * }$ or $\mathbb { C } ^ { * }$ if one or both of its complementary components are singletons. This can be proved e.g. by applying the removable singularities theorem to $f : \Delta ^ { * } \to U$ 

Theorem 4.13 Any annulus U is isomorphic to $\mathbb { C } ^ { * } , \ \Delta ^ { * }$ , or $A ( R )$ for a unique $R > 1$ 

Proof. Let $g : V \to V$ denote a generator for $\pi _ { 1 } ( U ) \cong \mathbb { Z }$ acting on its universal cover. If $V \cong \mathbb { C }$ then g is conjugate to $g ( z ) = z + 1$ and we have $U \cong \mathbb { C } / \langle g \rangle \cong \mathbb { C } ^ { * }$ by the map $\pi ( z ) = \exp ( 2 \pi i z )$ . The same reasoning shows $U \cong \Delta ^ { * }$ if $V \cong$ H and g is parabolic. 

Otherwise $V \cong \mathbb { H }$ and we can assume $g ( z ) = \lambda z , \lambda > 1$ . This means the core curve of U is a geodesic of length $L = \log \lambda$ . Then $\pi ( z ) = z ^ { \alpha }$ maps V to $A ( R )$ if we choose α correctly. We want π to map $[ 1 , \lambda ]$ onto the unit circle, so we want $\pi ( \lambda ) = \lambda ^ { \alpha } = \exp ( \alpha L ) = 1$ ; so we take $\alpha = - 2 \pi i / L$ . Note that this is a purely imaginary number, so π sends $\mathbb { R } _ { + }$ to the unit circle and $\mathbb { R } _ { - }$ to a circle of radius $R = ( - 1 ) ^ { \alpha } = \exp ( \alpha \pi i ) = \exp ( 2 \pi ^ { 2 } / L )$ . (We put a minus sign in α so that $R > 1 . )$ ) ■ 

Modulus of an annulus. Two natural invariants of an annulus are the number R such that $U \cong A ( R )$ , and the hyperbolic length $L$ of its core geodesic. These are related by log $R = 2 \pi ^ { 2 } / L$ as we have just seen. For a direct proof, consider the metric $| d z | / | z |$ on $A ( R )$ . This makes it into a right cylinder with height over circumference given by $h / c = \log R / 2 \pi$ . On the other hand, the same metric makes $\mathbb { H } / ( z \mapsto e ^ { L } z )$ into a right cylinder with $h / c = \pi / L$ . Equating these two expressions gives the desired relation. 

The quantity $h / c$ is often called the modulus of A, written mod(A). 

The space of all Riemann mappings. It is traditional to denote the set of univalent mappings $f : \Delta  \mathbb { C }$ such that $f ( 0 ) = 0$ and $f ^ { \prime } ( 0 ) = 1$ by $S _ { i }$ , for schlicht (plain, simple). So 

$$
f (z) = z + a _ {2} z ^ {2} + z _ {3} z ^ {3} \dots
$$

We give $S$ the topology of uniform convergence on compact sets. We will soon show: 

## Theorem 4.14 The space $S$ is compact.

As a consequence, the coeficients $a _ { n }$ are bounded. The deeper Bieberbach Conjecture, now a theorem, asserts that $\left. a _ { n } \right. \leq n$ . This is also more than suficient to show that $S$ is compact. 

Remark: no nesting. There are no nesting relations among the images of $f \in S ;$ that is, the Schwarz lemma implies that if $f ( \Delta ) = g ( \Delta )$ then $f = g$ . So if $f ( \Delta )$ contains some points outside the unit disk, it must also omit some points inside the unit disk. 

Remark: an extremal map. The map $\textstyle f ( z ) = \sum n z ^ { n } = z / ( 1 - z ) ^ { 2 }$ lies in $S$ and maps the unit disk to the complement of the arc $( - \infty , - 1 / 4 ]$ . This map simultaneously maximizes $\left| a _ { n } \right|$ over all maps in $S ,$ so it is in some sense the univalent map farthest from the identity. 

The map $f ( z )$ is also closely related to the map $g _ { \alpha } ( z ) = z ^ { \alpha }$ on the upper halfplane, at $\alpha = 2$ . The map sends half to the complement of $[ 0 , \infty )$ , sending i to −1. Up to a M¨obius transformation in domain and range, $f$ and g<sub>2</sub> are the same. Clearly $g _ { 2 + \epsilon }$ is not injective, so this is on the boundary of $S .$ 

Maps to the outside. It is somewhat easier to start with the space Σ of all univalent maps $F : { \widehat { \mathbb { C } } } - { \overline { { \Delta } } } \to { \widehat { \mathbb { C } } }$ with $F ( \infty ) = \infty$ , normalized so that their Laurent series has the form: 

$$
F (z) = z + \sum_ {n = 1} ^ {\infty} \frac {b _ {n}}{z ^ {n}}.
$$

Since $F$ is an open mapping near $\infty$ , the complement of its image is a compact set $K ( F ) \subset \mathbb { C }$ 

Example. If we set $b _ { 1 } = 1$ , and $b _ { n } = 0$ for $n \geq 2$ , we get $F ( z ) = z + 1 / z$ which satisfies $K ( F ) = [ - 2 , 2 ]$ 

Theorem 4.15 The area of $K ( F )$ is given by $A = \pi ( 1 - \textstyle \sum n | b _ { n } | ^ { 2 } )$ 

Proof. Integrate $\overline { { F } } d F$ over the unit circle and observe that, since $| d z | ^ { 2 } =$ $( - i / 2 ) d \overline { { z } } d z$ , the area A of $K ( F )$ is given by: 

$$
A = - \frac {i}{2} \int_ {S ^ {1}} \overline {{{F}}} d F = - \frac {i}{2} \left(1 - \sum n | b _ {n} | ^ {2}\right) \int_ {S ^ {1}} \frac {d z}{z} = \pi \left(1 - \sum n | b _ {n} | ^ {2}\right).
$$

Corollary 4.16 We have $\textstyle \sum n | b _ { n } | ^ { 2 } \ \leq \ 1$ . In particular, we have $| b _ { n } | \ s$ $1 / \sqrt { n }$ 

Corollary 4.17 The space Σ is compact. 

Proof. This follows from the fact that $| b _ { n } | \leq 1$ . So if we fix $R > 1$ , then for $| z | \geq R$ we have 

$$
| F (z) - z | \leq \sum | b _ {n} | / R ^ {n} \leq \frac {R}{R - 1} <   \infty .
$$

This uniform bound implies every sequence has a subsequence converging uniformly on compact sets. As usual, univalence is also preserved in the limit. ■ 

Remark. Little is known about optimal bounds for $\left| b _ { n } \right|$ over Σ. It is conjectured that $| b _ { n } | = O ( 1 / n ^ { 3 / 4 } )$ ; see [CJ]. 

We can now use the statement $| b _ { 1 } | \leq 1$ to prove the first case of the Bieberbach conjecture. Note that the case of equality, we must have all other $b _ { n } = 0$ , and hence up to a rotation, $F ( z ) = z + 1 / z$ and $K ( F ) = [ - 2 , 2 ]$ 

Theorem 4.18 For all $f \in S$ with have $| a _ { 2 } | \le 2$ 

Proof. We first note that $F ( z ) = 1 / f ( 1 / z ) + a _ { 2 }$ is in Σ. Indeed, we find: 

$$
\begin{array}{r c l} 1 / f (1 / z) & = & \frac {z}{1 + a _ {2} / z + a _ {3} / z ^ {2} + \cdots} \\ & = & z \left(1 - (a _ {2} / z + a _ {3} / z ^ {2} + \dots) + (a _ {2} / z + a _ {3} / z ^ {2} + \dots) ^ {2} - \dots\right) \\ & = & z - a _ {2} + \frac {a _ {2} ^ {2} - a _ {3}}{z} + \dots \end{array}
$$

and thus $F ( z )$ has $b _ { 1 } = a _ { 2 } ^ { 2 } - a _ { 3 }$ . So we find $| a _ { 2 } ^ { 2 } - a _ { 3 } | \leq 1$ , which is sort of interesting, but not what we are aiming for yet. 

Next we use a nice trick to make $f ( \Delta )$ more symmetrical: we consider, instead of $f ( z )$ , the new map $g ( z ) = { \sqrt { f ( z ^ { 2 } ) } }$ . This map is also in S and it is given by 

$$
g (z) = z \sqrt {1 + a _ {2} z ^ {2} + a _ {3} z ^ {2} + \cdots} = z + (a _ {2} / 2) z ^ {3} + \dots
$$

Thus $| a _ { 2 } / 2 | \le 1$ and hence $| a _ { 2 } | \le 2$ 

Corollary 4.19 $S$ is compact. 

Proof. Suppose $f _ { i } \in S$ and let $F _ { i } ( z ) = 1 / f ( 1 / z ) + a _ { 2 } ( i ) \in \Sigma$ . Pass to a subsequence so $F _ { i } ( z )$ converges in Σ, and so $a _ { 2 } ( i )$ converges. Then $G _ { i } ( z ) =$ $F _ { i } ( z ) - a _ { 2 } ( i )$ converges outside the disk, and hence $f _ { i } ( z ) = 1 / G _ { i } ( 1 / z )$ converges on the unit disk. ■ 

Universal properties. Here is a useful geometric consequence of the bound on $a _ { 2 }$ 

Theorem 4.20 (Koebe ${ \bf 1 / 4 }$ theorem) For any $f \in S$ we have $B ( 0 , 1 / 4 ) \subset$ $f ( \Delta )$ 

Proof. Suppose $p \notin f ( \Delta )$ . Note that $A ( z ) = z / ( 1 - z / p )$ has $A ( 0 ) = 0$ and $A ^ { \prime } ( 0 ) = 1$ . Thus $g ( z ) = A ( f ( z ) ) \in S$ as well. But we have 

$$
g (z) = (z + a _ {2} z ^ {2} + \dots) (1 + z / p + \dots) = z + (a _ {2} + 1 / p) z ^ {2} + \dots ,
$$

so $2 \geq | a _ { 2 } + 1 / p | \geq | 1 / p | - 2$ and hence $| p | \ge 1 / 4$ 

From the Koebe theorem we get an important comparison between the hyperbolic metric $\rho$ and the $\mathrm { \hat { \Omega } _ { 1 / d } } ^ { \mathrm { { \it ~ . } } }$ metric $\delta = \delta ( z ) | d z | = | d z | / d ( z , \partial U )$ 

Corollary 4.21 The hyperbolic metric $\rho ( z ) \left| d z \right|$ on a simply-connected region $U \subset \mathbb { C }$ is comparable to the $1 / d$ metric: we have $\rho ( z ) / \delta ( z ) \in [ 1 / 2 , 2 ]$ for $a l l z \in U$ . Equivalent, $\rho ( z ) d ( z , \partial U ) \in [ 1 / 2 , 2 ]$ 

Proof. We will check this at a given $p \in U$ . Let $f : ( \Delta , 0 ) \to ( U , p )$ be a Riemann mapping. We may suppose $p = 0$ and $f ^ { \prime } ( 0 ) = 1$ ; then $f \in S .$ , and $\rho _ { U } ( p ) = \rho _ { \Delta } ( p ) = 2$ . By the Schwarz lemma we have $d ( p , \partial U ) \leq 1$ and by Koebe we have $d ( p , \partial U ) \geq 1 / 4$ ; hence the result. ■ 

Corollary 4.22 The conformal radius r of $( U , p )$ satisfies $d ( p , \partial U ) \leq r \leq$ $4 d ( p , \partial U )$ 

Comparison of S and Σ. The most important mapping in $\Sigma$ is $F ( z ) =$ $z + 1 / z ;$ the most important one in $S$ is 

$$
f (z) = \sum n z ^ {n} = z \frac {d}{d z} \frac {1}{1 - z} = \frac {z}{(1 - z) ^ {2}}.
$$

These maps are equivalent: $F ( z ) = 1 / f ( 1 / z ) + 2$ . We have $K ( F ) = [ - 2 , 2 ]$ and $K ( f ) = ( - \infty , - 1 / 4 ]$ . The map $f ( z )$ shows the Bieberbach conjecture is sharp. We also note the problem with trying to find a ‘Bieberbach conjecture’ for $\Sigma \colon$ there is no map which simultaneously maximizes all the $b _ { n } \mathrm { ^ { * } s }$ Indeed, by the area theorem, if $b _ { 1 } = 1$ then the rest of the $b _ { n }$ ’s are zero. 

The distortion theorems. Given $f \in S$ , think of $f ( \Delta )$ as a splattered egg; then one finds that no matter what, the yolk $f ( B ( 0 , r ) ) , r < 1$ , is still good (not too distorted). For example, the curvature of $f ( S ^ { 1 } ( r ) )$ is bounded by a constant $K _ { r }$ independent of $f .$ Also, $f ( S ^ { 1 } ( r ) )$ is convex if r is small enough. 

Qualitative theorems of this type can be easily deduced from compactness of S. The Koebe distortion theorems make these results more precise. They state: 

Theorem 4.23 For all $f \in S$ and $z \in \Delta$ with $| z | = r$ , we have 

$$
\frac {(1 - r)}{(1 + r) ^ {3}} \leq | f ^ {\prime} (z) | \leq \frac {(1 + r)}{(1 - r) ^ {3}}
$$

and 

$$
\frac {r}{(1 + r) ^ {2}} \leq | f (z) | \leq \frac {r}{(1 - r) ^ {2}}.\tag{4.1}
$$

The proof can be made rather conceptual. Let $U \subset \mathbb { C }$ be a proper simply-connected region, and let $f : U \to \mathbb { C }$ be a univalent map. We will use the hyperbolic metric $\rho ( z ) \left| d z \right|$ on U and the Euclidean metric $| d z |$ on C. It is then natural to study how these metrics compare under $f .$ To this end we define 

$$
\delta (z) = \log (| f ^ {\prime} (z) | / \rho (z))
$$

Note that if we replace $f ( z )$ with $a f ( z ) + b$ , it only changes $\delta ( z )$ to $\delta ( z ) +$ log |a|. 

Lemma 4.24 The gradient of $\delta ( z )$ in the hyperbolic metric on U satisfies $| d \delta | / \rho \leq 2$ 

Proof. We can assume $U = \Delta , z = 0$ and $f \in S$ by the Riemann mapping theorem and by the observations above. Then $\rho ( z ) = 2 / ( 1 - | z | ^ { 2 } )$ is stationary at $z = 0$ . Thus $| d \delta | = | f ^ { \prime \prime } ( 0 ) | / | f ^ { \prime } ( 0 ) | = | 2 a _ { 2 } | \leq 4$ . Since $\rho ( 0 ) = 2$ we get the bound above. ■ 

Proof of Theorem 4.23. We continue to assume $U = \Delta$ and $f \in S$ . Let $D ( z ) = \exp \delta ( z ) = | f ^ { \prime } ( z ) | / \rho ( z )$ . Integrating along the hyperbolic geodesic from 0 to z, we find 

$$
| \delta (z) - \delta (0) | \leq \int_ {0} ^ {z} | d \delta | \leq \int_ {0} ^ {z} 2 \rho = 2 d (0, r),
$$

and thus $D ( z ) / D ( 0 ) \ \leq \ \exp ( 2 d ( 0 , r ) ) , \ r \ = \ | z |$ . But exp $( d ( 0 , r ) ) = ( 1 +$ $r ) / ( 1 - r )$ , as can be seen by using $i ( 1 - z ) / ( 1 + z )$ to map to H. Thus $D ( z ) / D ( 0 ) \leq ( 1 + r ) ^ { 2 } / ( 1 - r ) ^ { 2 }$ . It follows that for $f \in S$ , since $f ^ { \prime } ( 0 ) = 1$ ， we have: C 

$$
| f ^ {\prime} (z) | = \frac {| f ^ {\prime} (z) |}{| f ^ {\prime} (0) |} \leq \frac {(1 + r) ^ {2}}{(1 - r) ^ {2}} \cdot \frac {\rho (r)}{\rho (0)} = \frac {(1 + r)}{(1 - r) ^ {3}}.
$$

The reverse inequality is similar: we have 

$$
| f ^ {\prime} (z) | \geq \frac {(1 - r) ^ {2}}{(1 + r) ^ {2}} \cdot \frac {\rho (r)}{\rho (0)} = \frac {(1 - r)}{(1 + r) ^ {3}}.
$$

Integrating these bounds gives (4.1). 

These results also show that S is compact. 

Multiply-connected regions. We briefly mention one of the standard forms for a region that has ‘more than two holes’. 

Suppose $U = \mathbb { C } - ( K _ { 1 } \cup \cdots \cup K _ { n } )$ , where the $K _ { i }$ are disjoint compact connected sets, none of which is a single point. We then have: 

Theorem 4.25 There exists a unique conformal map $F : U \to \mathbb { C }$ of the form $F ( z ) = z + b _ { 1 } / z + \cdot \cdot .$ such that $K ( F )$ consists of n disjoint horizontal segments. 

Remark: smoothing the boundary. As a preliminary remark, we note that by applying the Riemann mapping to $\widehat { \mathbb { C } } - K _ { i }$ for each $i ,$ one can arrange (if desired) that each $K _ { i }$ is a Jordan domain with real-analytic boundary. 

An extremal problems for slits. For the proof of Theorem 4.25, it is useful to introduce the family $\mathcal { F }$ of all univalent conformal maps $f : U \to \mathbb { C }$ of the form above. We then have the following complement: 

The map F maximizes Re $b _ { 1 } ( f )$ over all $f \in { \mathcal { F } }$ 

The proof depends on the following observations. $\left( \mathrm { C f . \ [ G o l , \ V . 2 ] . } \right)$ 

1. The theorem is true in the case $n = 1$ . Indeed, in this case we can assume $U = \mathbb { C } - \overline { { \Delta } }$ , and then $\mathcal { F } = \Sigma$ , and $F ( z ) = z + 1 / z$ . This is the unique map maximizing Re $b _ { 1 }$ , by the area theorem. 

2. For any pair of maps defined near ∞ by $z + b _ { 1 } / z + \dots$ , we have $b _ { 1 } ( f \circ g ) =$ $b _ { 1 } ( f ) + b _ { 1 } ( g )$ 

3. Thus the complement is also true in the case $n = 1$ . For in this case we can assume (after translation) that U is the image of $g \in \Sigma$ . Then $F = f \circ g ^ { - 1 }$ , and Re $b _ { 1 } ( F ) = \mathrm { R e } b _ { 1 } ( f ) - b _ { 1 } ( g ) = 1 - \mathrm { R e } b _ { 1 } ( g )$ But even more is true! Unless U is already a slit domain, Re $; b _ { 1 } ( F ) > 0$ by the area theorem applied to g — since $| b _ { 1 } ( g ) | \leq 1$ 

4. Now return to the case of general U, and suppose $F \in { \mathcal { F } }$ maximizes Re $b _ { 1 }$ . We have $K ( F ) = L _ { 1 } \cup \cdot \cdot \cdot \cup L _ { n }$ . Suppose one of these components — say $L _ { 1 } \mathrm { ~ - ~ }$ is not a horizontal slit. Then we can find a map $G$ : $\mathbb { C } - L _ { 1 } \to \mathbb { C } - [ a , b ]$ such that $\mathrm { R e } b _ { 1 } ( G ) > 0$ by what we have just observed. But then $G \circ F \in { \mathcal { F } }$ and $b _ { 1 } ( G \circ F ) > b _ { 1 } ( F )$ , contrary to the extremal property of $F$ 

5. We should also check uniqueness. For this it is useful to think of U as the interior of a compact, smoothly bounded domain in C, and $f _ { 1 } , f _ { 2 } : U \to { \widehat { \mathbb { C } } }$ as normalized maps of the form $f _ { i } ( z ) = 1 / ( z - p ) + g _ { i } ( z )$ whose images are horizontal slit domains. Then the bounded analytic function $h ( z ) = f _ { 1 } ( z ) - f _ { 2 } ( z )$ on U also sends each component of ∂U into a horizontal line. Thus $h ( \partial U )$ has winding number zero about points not on these lines, so h must be constant. 

Number of moduli. The space of n-slit regions in C, i.e. those of the form $S = \mathbb { C } - \bigcup _ { 1 } ^ { n } [ z _ { i } , z _ { i } + a _ { i } ]$ with $a _ { i } \in \mathbb { R }$ , has real dimension 3n. We can normalize by an afine transformation so the first slit is, say, $[ - 2 , 2 ] ;$ so up to isomorphism, the space of such slit regions has dimension $3 n - 3$ 

Now to take an n-connected region U and produce a slit region, we need to choose a point $p \in U$ to send to infinity and we need to choose a ‘horizontal’ direction at $p .$ That gives 3 more real parameters. But of course these choices are only relevant up to the action of the automorphism group of $U$ , which has dimension $^ { 3 , }$ 1 and 0 for $n = 1 , 2$ and $n \geq 3$ . Altogether we find: 

$$
\begin{array}{r c l} d _ {n} & = & \dim \{\text { moduli   space   of } n \text {-connected regions} \} \\ & = & 3 n - 6 + \dim \operatorname{Aut} (U) \end{array}
$$

and hence $d _ { 1 } = 0 , d _ { 2 } = 1$ (the modulus of an annulus), $d _ { 3 } = 3 , d _ { 4 } = 6$ , etc. Rigidity. We remark that although an n-connected region $U$ can have automorphisms, it cannot have a positive–dimensional set thereof, when $n >$ 2. To see this, we can assume U is a plane region bounded by real-analytic Jordan curves. Then dim Aut $( U ) > 0$ would imply there is a holomorphic vector field $v = v ( z ) ( d / d z )$ on U tangent to $\partial U$ . If $v \neq 0$ , then the Euler characteristic of U can be expressed as sum of positive contributions, one for each zero of v on $\partial U$ or in U. But $\chi ( U ) < 0$ , so $v = 0$ 

A more geometric proof can be given once one knows that $U \cong \Delta / \Gamma$ (a proof will be sketched below). Then any automorphism must be an isometry, and hence send geodesics to geodesics. By looking at intersections of geodesics one can easily conclude that $f$ is the identity. 

## 4.2 Conformal mappings of polygons

What is the conformal radius of the unit square? 

To get explicit forms for Riemann mappings, it is useful to initially try to determine, not $f$ itself, but the deviation of $f$ from a simpler class of mappings. This deviation will be a form in general, so we first make some remarks on forms. 

Let $f : X \to { \widehat { \mathbb { C } } }$ be a meromorphic function on a Riemann surface. Then $\omega = d f = f ^ { \prime } ( z )$ dz is naturally a 1-form. That is, if we change coordinates by setting $z = \phi ( w )$ , then in these new coordinates we have 

$$
\phi^ {*} (d f) = d (f (\phi (w)) = f ^ {\prime} (\phi (w)) \phi^ {\prime} (w) d w.
$$

We can similarly define quadratic diferentials $q ( z ) d z ^ { 2 }$ which transform by $\phi ^ { * } q = q ( \phi ( z ) ) \phi ^ { \prime } ( z ) ^ { 2 } d z ^ { 2 }$ 

In more intrinsic terms, these forms are sections of the complex cotangent bundle ${ \cal T } ^ { * } X$ and its tensor product with itself. 

For a meromorphic 1-form, the residue ${ \mathrm { R e s } } _ { p } ( \omega )$ is also coordinate independent, since it can be expressed as $( 2 \pi i ) ^ { - 1 } { \dot { \int _ { \gamma } } } \omega$ for a small loop around $p .$ Stokes’ theorem implies: 

Theorem 4.26 (The Residue Theorem) $I f \omega$ is a nonzero meromorphic 1-form on a compact Riemann surface $X _ { \cdot }$ , then $\begin{array} { r } { \sum _ { p \in X } \operatorname { R e s } _ { p } ( \omega ) = 0 } \end{array}$ 

Let’s check this in an example: if we take $\omega ( z ) = d z / P ( z )$ where $P ( z )$ is a polynomial of degree $d \geq 2 .$ then it says: 

$$
\sum_ {P (z) = 0} \frac {1}{P ^ {\prime} (z)} = 0.
$$

This can be verified using partial fractions: we have $\begin{array} { r } { P ( z ) = \sum a _ { i } / ( z - b _ { i } ) } \end{array}$ and $\textstyle \sum a _ { i } = 0$ because $| P ( z ) | = O ( | z | ^ { - 2 } )$ for large z. It can also be proved by integrating $d z / P ( z )$ around a large circle and taking the limit. 

If $\omega = \omega ( z )$ dz is a meromorphic 1-form on the sphere, we can set $\pi ( z ) =$ $1 / z$ and form $\pi ^ { * } \omega$ to find: 

$$
\mathrm{Res} _ {\infty} (\omega) = \mathrm{Res} _ {0} (- \omega (1 / z) d z / z ^ {2}).
$$

In particular Res $\infty ( d z / z ) = - 1$ 

Theorem 4.27 Every meromorphic 1-form on the sphere has $\mathcal { Q }$ more poles than zeros. 

Proof. This is true for $\omega = d z / z ,$ which has a simple poles at 0 and $\infty$ and no zeros. It then follows for any other 1-form $\eta ,$ since $f = \eta / \omega$ is a meromorphic function, which must have the same number of poles as zeros. 

Corollary 4.28 A holomorphic 1-form on $\widehat { \mathbb { C } }$ must be zero. In particular, $i f \omega _ { 1 }$ and $\omega _ { 2 }$ are 1-forms with the same principal parts, then $\omega _ { 1 } = \omega _ { 2 }$ 

Remark: one forms and vector fields in higher genus. The first assertion can also be seen by integrating $\omega$ to obtain a global holomorphic function on $\widehat { \mathbb { C } }$ . On a Riemann surface of genus $^ { g , }$ a meromorphic 1-form has $2 g - 2$ more zeros than poles, and dim $\Omega ( X ) = g .$ . The space of holomorphic vector fields, on the other hand, satisfies dim $\Theta ( { \widehat { \mathbb { C } } } ) = 3 .$ , dim $\Theta ( E ) = 1$ on a torus, and dim $\Theta ( X ) = 0$ in higher genus. This is because a meromorphic vector field has $2 g - 2$ more poles than zeros. 

One can use the vanishing of $\Theta ( X )$ is see an n-connected plane region U has a zero-dimensional automorphism group for $n \neq 3 ;$ if not, there would be a boundary-parallel holomorphic vector field on $U _ { : }$ , but then the double $X$ of U would satisfy dim $\Theta ( X ) > 0 ;$ ; while its genus is given by $g = n - 1$ 

Measuring distortion: the 3 great cocycles. Now let $C ( f )$ be a differential operator that sends meromorphic functions to meromorphic forms. We say C is a cocycle if it satisfies: 

$$
C (f \circ g) = C (g) + g ^ {*} C (f).
$$

This formula implies the maps satisfying $C ( f ) = 0$ form a group. 

There are 3 important cocycles in complex analysis: 

1. The derivative $D f ( z ) = \log f ^ { \prime } ( z )$ 

2. The nonlinearity $N f ( z ) d z = d D f = ( f ^ { \prime \prime } / f ^ { \prime } ) ( z ) d z$ 

3. The Schwarzian derivative 

$$
S f (z) d z ^ {2} = (N f) ^ {\prime} - \frac {1}{2} (N f) ^ {2} = \left[ \left(\frac {f ^ {\prime \prime}}{f ^ {\prime}}\right) ^ {\prime} - \frac {1}{2} \left(\frac {f ^ {\prime \prime}}{f ^ {\prime}}\right) ^ {2} \right] d z ^ {2}.
$$

Their values are functions, 1-forms and 2-forms respectively. The groups they annihilate are transformations of the form $f ( z ) = z + a , f ( z ) = a z + b$ and $f ( z ) = ( a z + b ) / ( c z + d )$ 

Let us check this for $S f { \mathrm { : } }$ if $f ( z ) = ( a z + b ) / ( c z + d )$ and ad $- b c = 1$ ， then $f ^ { \prime } ( z ) = 1 / ( c z + d ) ^ { 2 }$ , hence $N f ( z ) = - 2 c / ( c z + d )$ , which satisfies 

$$
(N f) ^ {\prime} = \frac {2 c ^ {2}}{(c z + d) ^ {2}} = \frac {1}{2} (N f) ^ {2}.
$$

Higher cocycles? There are in fact operators $T _ { d } f$ generalizing $S f$ with the property that $T _ { d } f = 0$ if $f$ is a rational map of degree $d > 1$ . But these cannot be cocycles, because the rational maps of degree $d > 1$ do not form a group. 

To get some insight into $S f$ (and $T _ { d } )$ , note that if $\begin{array} { r } { f ( z ) = \sum a _ { i } z ^ { i } = } \end{array}$ $( a z + b ) / ( c z + d )$ , then $( c z + d ) \textstyle \sum { a _ { i } z _ { i } } = a z + b$ and hence there must be a linear relation between most of the coeficients of $z f ( z )$ and $f ( z )$ ; in particular, we must have 

$$
\det \left( \begin{array}{c c} a _ {1} & a _ {2} \\ a _ {2} & a _ {3} \end{array} \right) = a _ {2} ^ {2} - a _ {1} a _ {3} = 0,
$$

which just says that $f ^ { \prime } f ^ { \prime \prime \prime } - ( 3 / 2 ) ( f ^ { \prime \prime } ) ^ { 2 }$ vanishes. This expression is also the denominator of $S f = ( f ^ { \prime } f ^ { \prime \prime \prime } - ( 3 / 2 ) ( f ^ { \prime \prime } ) ^ { 2 } ) / ( f ^ { \prime } ) ^ { 2 }$ . Simiarly a rational map of degree two is characterized by the property that 

$$
\det \left( \begin{array}{c c c} a _ {2} & a _ {3} & a _ {4} \\ a _ {3} & a _ {4} & a _ {5} \\ a _ {4} & a _ {5} & a _ {6} \end{array} \right) = 0
$$

at every point. It is natural to divide this expression by $a _ { 1 } ^ { 3 }$ just as we have divided $S f$ by $a _ { 1 } ^ { 2 } = ( f ^ { \prime } ) ^ { 2 }$ , so we have $T _ { d } ( a f + b ) = T _ { d } ( f )$ 

The Schwarz-Christofel formula. We can now use the nonlinearity to derive a formula for the Riemann mapping to a polygonal region. It is based on the fact that 

$$
N (z ^ {\alpha}) = (\alpha - 1) \frac {d z}{z}.
$$

Theorem 4.29 Let $f : \mathbb { H } \to U$ be the Riemann mapping to a polygon with vertices $p _ { i } , i = 1 , \ldots , n$ and exterior angles $\pi \mu _ { i }$ . Then 

$$
f (z) = \alpha \int \frac {d \zeta}{\prod_ {1} ^ {n} (\zeta - q _ {i}) ^ {\mu_ {i}}} d \zeta + \beta ,
$$

where $f ( q _ { i } ) = p _ { i }$ 

Proof. We will show that: 

$$
N f = \sum \frac {- \mu_ {i} d z}{(z - q _ {i})}.
$$

We first observe that $N f$ extends to a holomorphic 1-form on $\mathbb { C } - \{ p _ { 1 } , . . . , p _ { n } \}$ This follows by Schwarz reflection across each complementary interval on the real axis. These reflected maps $g _ { i }$ do not agree, but they difer by linear maps: $g _ { j } = A _ { i j } \circ g _ { i }$ , and thus $N ( g _ { i } ) = N ( g _ { j } )$ . It remains to show $N f$ has simple poles with the given residues at the $p _ { i } .$ , and at infinity. 

Let $\alpha _ { i } = 1 - \mu _ { i }$ . The idea of the proof is that $f ( z )$ behaves like $( z - q _ { i } ) ^ { \alpha _ { i } }$ near $q _ { i }$ , and thus $N f$ has the same residue, which is $\alpha _ { i } - 1 = - \mu _ { i }$ . To check this, we note that $g ( z ) = ( f ( z ) - p _ { i } ) ^ { 1 / \alpha _ { i } }$ extends by Schwarz reflection across $q _ { i }$ , to give a conformal map $g ( z )$ near $q _ { i }$ . Then we can locally write 

$$
g (z) ^ {\alpha_ {i}} = f (z) - p _ {i}.
$$

Taking the nonlinearity of both sides, and using the fact that the residue is preserved under pullback, we find $\mathrm { R e s } _ { q _ { i } } ( N f ) = 1 - \alpha _ { i } = - \mu _ { i }$ 

Near infinity, $f ( z )$ behaves like $1 / z$ which has nonlinearity $- 2 d z / z$ and hence residue 2 at infinity. This is consistent with the residue theorem, because $\sum \pi \mu _ { i } = 2 \pi$ . Since a 1-form is determined by its singularities, we have justified the formula for $N f$ 

Integrating, we find 

$$
\log f ^ {\prime} = \sum - \mu_ {i} \log (z - q _ {i}) + C;
$$

by exponentiating and integrating again, we get the desired formula for $f .$ ■ 

Two Examples. This formula explains the geometric connection between Riemann maps to polygons and transcendental functions we have seen in two examples, namely: 

$$
\log (z) = \int {\frac {d z}{z}}
$$

maps H to a bigon with external angles of $\pi _ { \mathrm { : } }$ , namely the strips $0 <$ Im $z < \pi ;$ and 

$$
\sin^ {- 1} (z) = \int {\frac {d z}{\sqrt {1 - z ^ {2}}}}
$$

maps $\mathbb { H }$ to a triangle with external angles $\pi / 2 , \pi / 2$ and $\pi _ { \mathrm { : } }$ , namely the halfstrip defined by Im $z > 0 , | \mathrm { R e } ( z ) | < \pi / 2$ 

Unit disk version. The key point in the proof above was that the various results of extending $f$ by Schwarz reflection through ∂H agree up to composition with linear maps. The same is true if H is replaced by the unit disk. Thus if we choose the domain of $f$ to be $\Delta .$ , with $q _ { i } \in S ^ { 1 }$ , we find exactly the same formula for $f .$ 

Regular polygons. As a particular example, we find: 

Theorem 4.30 The map $f ( z ) = \textstyle { \int } ( 1 - z ^ { n } ) ^ { - 2 / n }$ dz maps the unit disk to a regular $n { - } g o n _ { ; }$ , sending 0 to its center and the nth roots of unity to its vertices. 

Note that $f ^ { \prime } ( 0 ) = 1$ , and the distance from the center of the polygon to one of its vertices is given by 

$$
R _ {n} = \int_ {0} ^ {1} (1 - z ^ {n}) ^ {- 2 / n} d z.
$$

The Beta function and conformal radius. The quantity $R _ { n }$ can be computed explicitly. To this end, we introduce the Euler beta-function 

$$
B (\alpha , \beta) = \int_ {0} ^ {1} u ^ {\alpha} (1 - u) ^ {\beta} \frac {d u}{u (1 - u)} = \frac {\Gamma (\alpha) \Gamma (\beta)}{\Gamma (\alpha + \beta)}.
$$

It is elementary to prove the integral above satisfies $B ( \alpha , 1 ) = 1 / \alpha$ , and integration by parts gives $B ( \alpha , \beta ) = ( ( \beta - 1 ) / \alpha ) B ( \alpha + 1 , \beta - 1 )$ ; this easily implies 

$$
B (\alpha + 1, \beta + 1) = \frac {\alpha ! \beta !}{(\alpha + \beta + 1) !} = \frac {1}{\alpha + \beta + 1} \binom {\alpha + \beta} {\alpha} ^ {- 1}
$$

for integral values of $\alpha , \beta .$ . We also note that $| d x | / x$ , which appears in the integral definition of the Γ function, is the hyperbolic metric on $\mathbb { R } _ { + }$ and $| d x | / ( x ( 1 - x ) )$ is the hyperbolic metric on (0, 1). Note that formally these one forms have residue 1 at the endpoints of the interval, just as $2 | d x | / ( 1 - | x | ^ { 2 } )$ does on $( - 1 , 1 )$ 

Making the substitution $u = 1 - z ^ { n } , d u = - n z ^ { n - 1 } d z , d z = - ( 1 / n ) u ^ { 1 / n - 1 } d u .$ we find 

$$
R _ {n} = \frac {1}{n} \int_ {0} ^ {1} u ^ {- 2 / n} (1 - u) ^ {1 / n - 1} d u = \frac {\Gamma (1 - 2 / n) \Gamma (1 / n)}{n \Gamma (1 - 1 / n)}.
$$

Note that $R _ { n } \to 1$ as $n \to \infty$ , since $\Gamma ( 1 / n ) \sim n$ , and $R _ { n } < 1$ by the Schwarz lemma. 

Now if we let $P _ { n }$ be the permimeter of the polygon, then $P _ { n } = 2 n \sin ( \pi / n ) R _ { n }$ But $\Gamma ( 1 / n ) \Gamma ( 1 - 1 / n ) = \pi / \sin ( \pi / n )$ , so we get 

$$
P _ {n} = \frac {2 \pi \Gamma (1 - 2 / n)}{\Gamma (1 - 1 / n) ^ {2}}.
$$

Note that $P _ { n } \to 2 \pi$ as $n  \infty$ , since $\Gamma ( 1 ) = 1$ . The factor $P _ { n } / ( 2 \pi )$ by which the perimeter exceeds the perimeter of the unit circle is given by $( P _ { 3 } , P _ { 4 } , P _ { 5 } , P _ { 6 } ) \approx ( 1 . 4 6 1 , 1 . 1 8 0 , 1 . 0 9 8 , 1 . 0 4 3 )$ 

Conformal radius of the unit square. In particular, using the fact that $\Gamma ( 1 / 2 ) = { \sqrt { \pi } } ,$ , the conformal radius of the unit square (sides of length 2) is $8 / P _ { 4 } = 4 \Gamma [ 3 / 4 ] ^ { 2 } / \pi ^ { 3 / 2 } = 1 . 0 7 8 7 0 5 \ldots$ (It is clear that the conformal radius of the unit square lies between 1 and ${ \sqrt { 2 } } . )$ 

Quadrilaterals. A quadrilateral Q is a Jordan domain with 4 distinguished points on its boundary. A conformal map between quadrilaterals is required to preserve these points as a set. 

Theorem 4.31 Any quadrilateral is conformally equivalent to a rectangle $o f$ the form $R ( a ) = [ 0 , a ] \times [ 0 , 1 ] , \ a > 0$ . This rectangle is unique up to $a \mapsto 1 / a$ 

Proof. By the Riemann mapping theorem, any quadrilateral is isomorphic to H with 4 distinguished points, $q _ { 1 } , \ldots , q _ { 4 } \in \mathbb { R }$ . By the Schwarz-Christofel formula, $\begin{array} { r } { f ( z ) = \int \prod ( z - q _ { i } ) ^ { - 1 / 2 } } \end{array}$ dz maps H to a Euclidean rectangle, sending $q _ { i }$ to its vertices. ■ 

Besikovitch lemma. As an exercise, one can now use the method of extremal length to show, for any quadrilateral $Q \subset \mathbb { C }$ , we have area $( Q ) \geq$ $A B$ where A and $B$ are the minimum distances between opposite sides of $Q$ 

The Schwarzian derivative and hypergeometric functions. Just as the nonlinearity can be used to find a formula for the Riemann mapping to a polygon with linear sides, the Schwarzian derivative can be used to find the Riemann mapping to a polygon with circular sides. 

To describe a result in this direction, we first recall that for $f ( z ) = z ^ { \alpha }$ we have $N f ( z ) = ( \alpha - 1 ) / z .$ and thus 

$$
S f (z) = (N f) ^ {\prime} - \frac {(N f) ^ {2}}{2} = \frac {1 - \alpha^ {2}}{2} \frac {d z ^ {2}}{z ^ {2}}.
$$

The quantity $1 - \alpha ^ { 2 }$ is a version of the residue for the quadratic diferential $S f ( z ) d z ^ { 2 }$ . Now given $\alpha , \beta , \gamma$ there is a unique quadratic diferential with double poles at 0, 1, ∞ with the corresponding residues, and no other singularities. It is given by 

$$
Q (\alpha , \beta , \gamma) = \frac {1}{2} \left[ \frac {1 - \alpha^ {2}}{z ^ {2}} + \frac {1 - \beta^ {2}}{(z - 1) ^ {2}} + \frac {1 - \gamma^ {2} - (2 - \alpha^ {2} - \beta^ {2})}{z (z - 1)} \right] d z ^ {2}.
$$

The third term is chosen to that $Q \sim ( 1 - \gamma ^ { 2 } ) / z ^ { 2 }$ as $z  \infty$ 

Theorem 4.32 Let P be a circular triangle with interior angles $\pi \alpha , \pi \beta$ and πγ. Then the Riemann mapping $f : \mathbb { H } \to P$ sending 0, 1 and ∞ to these vertices satisfies $S f = Q ( \alpha , \beta , \gamma )$ 

Proof. By Schwarz reflection, Sf extends to a meromorphic quadratic diferential on $\widehat { \mathbb { C } }$ whose residues at 0, 1 and ∞ are determined by the angles of $P$ . ■ 

Ideal triangles. As an example, if P is an ideal triangle, then we have 

$$
Q = Q (0, 0, 0) = \frac {z ^ {2} - z + 1}{2 z ^ {2} (z - 1) ^ {2}}.
$$

This diferential is symmetric under the action of $S _ { 3 }$ on H, and it has zeros at the primitive sixth roots of unity. 

Second order diferential equations. To find $f$ itself, we remark that any function $f$ satisfying $S f = Q$ can be expressed as the ratio $f = u _ { 1 } / u _ { 2 }$ of two independent solutions to the diferential equation 

$$
u ^ {\prime \prime} + (Q / 2) u = 0.
$$

In the case at hand, these solutions in turn can be expressed in terms of solutions to the hypergeometric equation 

$$
z (1 - z) u ^ {\prime \prime} + A u ^ {\prime} + B u = 0
$$

for suitable constants A and $B .$ . 

## 4.3 The Picard theorems

We conclude this section with two further results concerning entire functions that can be related to geometric function theory. 

Theorem 4.33 (Little Picard Theorem) An entire function $f : \mathbb { C } \to \mathbb { C }$ which omits two values must be constant. 

Corollary 4.34 A meromorphic function on $\mathbb { C }$ can omit at most two values on $\widehat { \mathbb { C } } .$ 

The Little Picard Theorem is equivalent to the assertion that there is no solution to the equation $e ^ { f } + e ^ { g } = 1$ where $f$ and $g$ are nonconstant entire functions. Similarly, it implies there is no solution to Fermat’s equation $f ^ { n } + g ^ { n } = 1 , n \geq 3$ , unless the entire functions f and g are constant. 

Theorem 4.35 (Great Picard Theorem) An analytic function $f : U \to$ C takes on every value in C, with at most one exception, in every neighborhood of an essential singularity p. 

The first theorem follows from the second by considering the essential singularity at $z = 0$ of $f ( 1 / z )$ . These results generalize Liouville’s theorem and the Weierstrass-Casorati theorem respectively. 

Rescaling arguments. Here is a third result that initially seems unrelated to the first two. 

Theorem 4.36 (Bloch’s Theorem) There exists a universal $R > 0$ such that for any $f : \Delta  \mathbb { C }$ with $\left| f ^ { \prime } ( 0 ) \right| = 1$ , not necessarily univalent, there is an open set $U \subset \Delta$ (perhaps a tiny set near $S ^ { 1 } )$ such that f maps $U$ univalently to a ball of radius $R .$ 

Corollary 4.37 For any analytic map on $\Delta$ , the image $f ( \Delta )$ contains a ball of radius $R | f ^ { \prime } ( 0 ) |$ 

Note that the ball usually cannot be centered at $f ( 0 )$ ; for example, $f ( z ) = \exp ( n z ) / n$ satisfies $f ^ { \prime } ( 0 ) = 1$ but the largest ball about $f ( 0 ) = 1 / n$ in $f ( \Delta ) \subset \mathbb { C } ^ { * }$ has radius $1 / n$ 

The optimal value of R is known as Bloch’s constant. It satisfies $0 . 4 3 3 <$ ${ \sqrt { 3 } } / 4 \leq R < 0 . 4 7 3$ . The best-known upper bound comes from the Riemann surface branched with order 2 over the vertices of the hexagonal lattice. 

These apparently unrelated theorems can both be proved using the same idea. (Cf. [BD] and references therein; for another way to relate these theorems, see [Re, Ch. 10].) 

Proof of Bloch’s theorem. Given $f : \Delta  \mathbb { C }$ , let 

$$
\| f ^ {\prime} (z) \| = \| f ^ {\prime} (z) \| _ {\Delta , \mathbb {C}} = (1 / 2) | f ^ {\prime} (z) | (1 - | z | ^ {2})
$$

denote the norm of the derivative from the hyperbolic metric to the Euclidean metric. By assumption, $\| f ^ { \prime } ( 0 ) \| = 1 / 2$ . We can assume (using $f ( r z ) )$ that $f$ is smooth on $S ^ { 1 }$ ; then $\| f ^ { \prime } ( z ) \|  0$ as $| z | \to 1$ 1, and thus sup $\left| \left\| f ^ { \prime } ( z ) \right\| \right|$ is achieved at some $p \in \Delta$ 

Now replace $f$ with $f \circ r$ where $r \in \mathrm { A u t } ( \Delta )$ moves p to zero. Replacing $f$ with $a f + b$ with $| a | < 1$ , we can also arrange that $f ( 0 ) = 0$ and $\| f ^ { \prime } ( 0 ) \| =$ $1 ;$ this will only decrease the size of its unramified disk. Then $\| f ^ { \prime } ( z ) \| \leq$ $\| f ^ { \prime } ( 0 ) \| = 1$ , and thus $f | \Delta ( 1 / 2 )$ ranges in a compact family of nonconstant analytic functions. Thus the new $f$ has an unramified disk of definite radius; but then the old $f$ does as well. ■ 

Rescaling proof of Picard’s theorem. The proof will use the following remarkably general rescaling theorem. This argument is related to Bloch’s proof, to Brody’s reparameterization theorem and to other results in complex analysis. 

Theorem 4.38 Let $f _ { n } : \mathbb { C } \to \mathbb { C }$ be a sequence of nonconstant entire functions. There after passing to a subsequence, there is a sequence of M¨obius transformations $A _ { n }$ and a nonconstant entire function $g : \mathbb { C } \to \mathbb { C }$ such that $g = \operatorname* { l i m } { f _ { n } \circ A _ { n } }$ uniformly on compact subsets $o f \mathbb { C }$ 

We note that the $A _ { n }$ need not fix infinity, so $f _ { n } \circ A _ { n }$ is undefined at some point $p _ { n } \in \widehat { \mathbb { C } }$ , but we will have $p _ { n } \to \infty$ 

Example. For $f _ { n } ( z ) = z ^ { n }$ we can take $f _ { n } \circ A _ { n } ( z ) = ( 1 + z / n ) ^ { n } \to e ^ { z }$ 

Metrics. As a preliminary to the proof, for $g : \mathbb { C } \to { \widehat { \mathbb { C } } }$ we define 

$$
\| g ^ {\prime} (z) \| _ {\infty} = \frac {| g ^ {\prime} (z) |}{(1 + | g (z) | ^ {2})},
$$

and $\| g ^ { \prime } \| _ { \infty } = \operatorname* { s u p } \| g ^ { \prime } ( z ) \|$ over all $z \in \mathbb { C }$ . This is the norm of the derivative from the scaled Euclidean metric $\rho _ { \infty } = 2 | d z |$ to the spherical metric. Note that $g ( z ) = \exp ( z )$ has $\| g ^ { \prime } \| _ { \infty } = 1 / 2 ;$ a function with bounded derivative can be rather wild. 

Similarly, for $g : \Delta ( R )  { \widehat { \mathbb { C } } } .$ , we define 

$$
\| g ^ {\prime} (z) \| _ {R} = | g ^ {\prime} (z) | \frac {1 - | z / R | ^ {2}}{1 + | g (z) | ^ {2}}.
$$

This is the derivative from a suitably rescaled hyperbolic metric $\rho _ { R }$ on $\Delta ( R )$ to $\widehat { \mathbb { C } } .$ . Clearly $\rho _ { R } \to \rho _ { \infty }$ uniformly on compact sets. Its key property is that $\| ( g \circ A ) ^ { \prime } \| _ { R } = \| g ^ { \prime } \| _ { R }$ for all $A \in \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ stabilizing $\Delta ( R )$ 

We also note that the set of maps with uniformly bounded derivatives in one of these norms is compact. 

Proof of Theorem 4.38. Let us first consider an arbitrary nonconstant analytic function $f ( z )$ and a radius $R > 0$ . We claim there exists an $S \geq R$ and an $A \in \operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ such that $g = f \circ A$ is analytic on $\Delta ( S )$ , and 

$$
\| g ^ {\prime} (0) \| _ {S} = \| g ^ {\prime} \| _ {S} = 1.
$$

Indeed, by replacing f with $f ( a z + b )$ , we can assume $\| f ^ { \prime } ( 0 ) \| _ { R } = 1$ . Then $\| f ^ { \prime } \| _ { R } \geq 1$ . On the other hand, the R-norm of the derivative of f tends to zero at the boundary of $\Delta ( R )$ . Thus we can choose $B \in \operatorname { A u t } ( \Delta ( R ) )$ such 

$$
M = \| (f \circ B) ^ {\prime} (0) \| _ {R} = \| (f \circ B) ^ {\prime} \| _ {R} \geq 1.
$$

Now just let $g ( z ) = ( f \circ B ) ( z / M )$ , and $S = R M$ 

Applying this claim to $f _ { n }$ and a sequence $R _ { n } \to \infty$ , we obtain $S _ { n } \to \infty$ and maps $g _ { n } = f _ { n } \circ A _ { n }$ with $\| g _ { n } ^ { \prime } ( 0 ) \| _ { \infty } = 1$ and $\| g _ { n } ^ { \prime } \| _ { S _ { n } } \leq 1$ . Now pass to a convergent subsequence. ■ 

To complete the proof of Picard’s theorem, we observe: 

Lemma 4.39 If $f _ { n }  f$ and $f$ is nonconstant, then any value omitted by all $f _ { n }$ is also omitted $b y \ f$ 

Proof of the Little Picard Theorem. Suppose if $f : \mathbb { C } \to \mathbb { C }$ is nonconstant and omits 0 and 1. Then $f _ { n } ( z ) = f _ { n } ^ { 1 / n } ( z )$ omits more and more points on the unit circle. We can of rescale in the domain so the spherical derivative satisfies $\| f _ { n } ^ { \prime } ( 0 ) \| _ { \infty } \to \infty$ . Passing to a subsequence and reparameterizing, we obtain in the limit a nonconstant entire function that omits the unit circle. This contradicts Liouville’s theorem. ■ 

Classical proof. The classical proof of the Little Picard Theorem is based on the fact that the universal cover of $\mathbb { C } - \{ 0 , 1 \}$ can be identified with the upper halfplane. 

To see this, it is useful to start by considering the subgroup $\Gamma _ { 0 } \subset \mathrm { I s o m } ( \Delta )$ generated by reflections in the sides of the ideal triangle $T$ with vertices $\{ 1 , i , - 1 \}$ . For example, $z \mapsto { \overline { { z } } }$ is one such reflection, sending $T \ \mathrm { t o } \ - T$ $\mathrm { B y }$ considering billiards in $T ,$ one can see that its translates tile the disk and thus $T$ is a fundamental domain for $\Gamma _ { 0 }$ . Thus the quadrilateral $F = T \cup ( - T )$ is a fundamental domain for the orientation-preserving subgroup $\Gamma \subset \Gamma _ { 0 }$ and the edges of $- T$ are glued to the edges of $T$ to give a topological triplypunctured sphere as quotient. 

Now let $\pi : T $ H be the Riemann mapping sending $T$ to H and its vertices to $\{ 0 , 1 , \infty \}$ . Developing in both the domain and range by Schwarz reflection, we obtain a covering map $\pi : \Delta \to \widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ 

Given this fact, we lift an entire function $f : \mathbb { C } \to \mathbb { C } - \{ 0 , 1 \}$ to a map ${ \widetilde { f } } : \mathbb { C } \to \mathbb { H }$ , which is constant by Liouville’s theorem. 

Uniformization of planar regions. Once we know that $\widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ is uniformized by the disk, it is straightforward to prove: 

Theorem 4.40 The universal cover of any region $U \subset { \widehat { \mathbb { C } } }$ with $| { \widehat { \mathbb { C } } } - U | \geq 3$ is isomorphic to the unit disk. 

Sketch of the proof. Consider a basepoint $p$ in the abstract universal cover $\pi : \widetilde { U } \to U$ , and let $\mathcal { F }$ be the family of all holomorphic maps 

$$
f: (\widetilde {U}, p) \to (\Delta , 0)
$$

that are covering maps to their image. Using the uniformization of the triply-punctured sphere, we have that $\mathcal { F }$ is nonempty. It is also a closed, normal family of functions in $\mathcal { O } ( \widetilde { U } )$ ; and by the classical square-root trick, it contains a surjective function (which maximizes $\left| f ^ { \prime } ( p ) \right| )$ . By the theory of covering spaces, this extremal map must be bijective. ■ 

Proof of the Great Picard Theorem. Let $f : \Delta ^ { * } \to \widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ be an analytic function. We will show $f$ does not have an essential singularity at $z = 0$ 

Consider a loop $\gamma$ around the puncture of the disk. If $f$ sends $\gamma$ to a contractible loop on the triply-punctured sphere, then $f$ lifts to a map into the universal cover H, which implies by Riemann’s removability theorem that f extends holomorphically over the origin. 

Otherwise, by the Schwarz lemma, $f ( \gamma )$ is a homotopy class that can be represented by an arbitrarily short loop. Thus it corresponds to a puncture, which we can normalize to be $z = 0$ (rather than $1 \mathrm { o r } \infty )$ . It follows that f is bounded near $z = 0$ so again the singularity is not essential. ■ 

## 4.4 Exercises.

Notation as in this chapter: S denotes the space of normalized univalent maps on $\Delta , \Sigma$ the space of normalized univalent maps on $\mathbb { C } - \overline { { \Delta } }$ , and $A ( R ) =$ $\{ z : 1 < | z | < R \}$ 

1. Show that if $f , g \in S$ and $f ( \Delta )$ contains $g ( \Delta )$ then $f = g$ 

2. Suppose $f \in S$ satisfies $\operatorname* { s u p } _ { \Delta } | f ( z ) | \leq M$ . Show that $| a _ { 2 } | \leq 2 \sqrt { 1 - 1 / M }$ (Hint: $g ( z ) = f ( z ^ { - 2 } ) ^ { - 1 / 2 } \in \Sigma$ omits the ball $B ( 0 , M ^ { - 1 / 2 } )$ which has area $\pi / M . )$ 

3. Show that if $f \in \Sigma$ and w is not in the image of $f ,$ then $| w | \le 2$ (Hint: apply the bound $| b _ { 1 } | \leq 1$ to the function ${ \sqrt { f ( z ^ { 2 } ) - w } } . )$ 

4. Prove the uniformization theorem for plane regions. That is, fill in the details of the sketch proof of the Theorem 4.40 given above. 

5. Let $ U ~ \subset ~ \mathbb { C }$ be a connected open set (which need not be simplyconnected), and let $p \in U$ . Let $\mathcal { F }$ be the family of all univalent maps $f : U \to \mathbb { C }$ with $f ( p ) = 0$ and $f ^ { \prime } ( p ) = 1$ . Show that $\mathcal { F }$ is compact in the topology of uniform convergence on compact sets. 

6. For $a > b > 0$ consider the ellipse $E \subset \mathbb { C }$ with major axis $[ - a , a ]$ and minor axis $[ - i b , i b ]$ . Let $I \subset [ - a , a ]$ be the segment joining the foci of E. Finally let B be the annular region between E and I. 

Find an explicit conformal map $f : A ( R )  B$ for some $R > 1$ . (Hint: think about $z + 1 / z . )$ 

7. Let $B \subset \mathbb { C }$ be an annulus bounded by a pair of Jordan curves $C _ { 1 }$ and $C _ { 2 }$ . Prove that there exists an arc $\alpha \subset B$ joining $C _ { 1 }$ to $C _ { 2 }$ , and a loop $\beta \subset B$ separating $C _ { 1 }$ from $C _ { 2 }$ , such that their lengths satisfy 

$$
L (\alpha) L (\beta) \leq \operatorname{area} (B).
$$

(Hint: let $f : A ( R )  B$ be a conformal map from a standard annulus to $B .$ , and consider $\begin{array} { r } { \int _ { A ( R ) } | f ^ { \prime } ( z ) | \cdot | z | ^ { - 1 } | d z | ^ { 2 } . ) } \end{array}$ 

8. Let $f : \Delta  \mathbb { C }$ be analytic and suppose $\begin{array} { r } { \int _ { \Delta } \left| f ^ { \prime } ( z ) \right| ^ { 2 } \left| d z \right| < \infty } \end{array}$ . Prove that $F ( z ) = \operatorname* { l i m } _ { r \to 1 } f ( r z )$ exists and is finite for almost every $z \in S ^ { 1 }$ 

9. Give an example of a homeomorphism $f : \Delta  \Delta$ that is distancedecreasing for the hyperbolic metric, but does not extend continuously to $S ^ { 1 }$ . (Hint: try a map of the form $f ( r , \theta ) = ( R ( r ) , T ( r ) + \theta )$ , where $T ( r ) \to \infty { \mathrm { ~ a s ~ } } r \to 1 . )$ 

10. What are the conformal radii of the following pointed regions? 

(a) (H, i); 

(b) $( \{ z : - 1 < \mathrm { R e } z < 1 \} , 0 )$ ); 

(c) $( \{ z \in \mathbb { H } : - \pi < \mathrm { R e } z < \pi \} , i )$ ; 

(d) $( \widehat { \mathbb { C } } - [ - 2 , 2 ] , \infty )$ ; and 

(e) $( S _ { \alpha } , r )$ , where $r > 0$ and $S _ { \alpha } = \{ z : \arg ( z ) \in ( - \alpha , \alpha ) \}$ 

11. Let $A = \{ z \in S ^ { 1 } : \operatorname { I m } ( z ) \geq 0 \}$ . Find a Riemann map $f : \mathbb { C } - \overline { { \Delta } } $ $\mathbb { C } - A .$ 

12. Show that the set of univalent maps whose images are Jordan domains is dense in S (in the topology of uniform convergent on compact subsets of $\Delta )$ 

13. Find a conformal homeomorphism from $\mathbb { C } - \overline { { \Delta } }$ to $\mathbb { C } - E ( a , b )$ , where $E ( a , b )$ is the ellipse $\{ x + i y \ : \ x ^ { 2 } / a ^ { 2 } + y ^ { 2 } / b ^ { 2 } \leq 1 \}$ 

14. Let $U \subset \mathbb { C }$ be a simply–connected region such that $p = 0 \in U$ but $1 \not \in U$ . Suppose that conformal radius R of $( U , p )$ is 2. Is $U$ unique? What about if $R = 4 2$ 

15. Is there a univalent map $f : \mathbb { C } - \overline { { \Delta } }  \mathbb { C }$ of the form $f ( z ) = z +$ $\textstyle \sum _ { 1 } ^ { \infty } b _ { n } / z ^ { n }$ with $b _ { 2 } = 1 / \sqrt { 2 } ?$ 

16. Show that the set of Riemann mappings whose images are polygons is dense in $S ,$ in the topology of uniform convergence on compact sets. 

17. Let $D _ { n }$ be the region given by the union of the disks of radius 1 centered at 0 and $2 - 1 / n$ . Let $f _ { n } : ( \Delta , 0 ) \to ( D _ { n } , 0 )$ be the Riemann mapping, normalized so that $f _ { n } ^ { \prime } ( 0 ) ~ > ~ 0 . \quad n$ . Prove that $f _ { n } ( z ) \to f ( z ) = z$ uniformly on compact subsets of $\Delta$ . In particular, the image of lim $f _ { n }$ is smaller than the limit of the image of $f _ { n }$ 

18. Suppose $f \in S$ satisfies $f ( i z ) ~ = ~ i f ( z )$ . Show that $f ( \Delta )$ contains $B ( 0 , 1 / \sqrt { 2 } )$ 

19. Give an explicit bound $| a _ { n } | \leq M _ { n }$ valid for all $f \in S$ . (Use only elementary methods, such as the area theorem or the distortion theorems.) 

20. Prove that the Beta function satisfies $B ( a , b ) = \Gamma ( a ) \Gamma ( b ) / \Gamma ( a + b )$ for $a , b$ with Re a, $\mathrm { R e } b > 0$ . (Hint: fix b and show that $F ( a ) = \Gamma ( a +$ $b ) B ( a , b )$ satisfies $F ( a + 1 ) = a F ( a )$ . Use the fact that $x ^ { a } ( 1 - x ) ^ { b + 1 } =$ $( x ^ { a } - x ^ { a + 1 } ) ( 1 - x ) ^ { b } . )$ 

21. What is the radius of the largest unramified disk for the map $f : \Delta $ C given by $f ( z ) = e ^ { z ^ { 2 } \cdot } ?$ (Recall a disk $B ( p , r ) \subset \mathbb { C }$ is unramified if there is a holomorphic map $h : ( p , r ) \to \Delta$ such that $f ( h ( z ) ) = z$ for all $z \in B ( p , r ) . )$ ) 

22. Prove the the nonlinearity $N f = d \log f ^ { \prime }$ satisfies $N ( f \circ g ) = N g +$ $g ^ { * } ( N f )$ . (Here $g ^ { * } ( N f ) = N f ( g ( z ) ) g ^ { \prime } ( z ) d z ^ { 2 } . )$ 0 

23. Prove the the Schwarzian derivative $S f = ( N f ) ^ { \prime } - ( 1 / 2 ) ( N f ) ^ { 2 }$ satisfies $S ( f \circ g ) = S g + g ^ { * } ( S f )$ . (Here $g ^ { * } ( S f ) = S f ( g ( z ) ) g ^ { \prime } ( z ) ^ { 2 } d z ^ { 2 } . )$ 

24. Let $\phi ( z )$ be an analytic function, and let $u _ { 1 } , u _ { 2 }$ be two linearly independent solutions to the diferential equation ${ d ^ { 2 } u } / { d z ^ { 2 } } + \phi u = 0$ 

(i) Show $\begin{array} { r } { W ( z ) = \operatorname* { d e t } \left( \begin{array} { l } { u _ { 1 } \ u _ { 2 } } \\ { u _ { 1 } ^ { \prime } \ u _ { 2 } ^ { \prime } } \end{array} \right) } \end{array}$ is a constant. 

(ii) Show that if $f ( z ) = u _ { 1 } ( z ) / u _ { 2 } ( z )$ , then $S f ( z ) = C \phi ( z )$ and find $C .$ Why does the value of $S f$ not depend on the choice of $u _ { 1 }$ and $u _ { 2 } ?$ 

25. Find a formula (which may involve an integral) for a covering map $f : \mathbb { H } \to \mathbb { C } - T$ whose image is the complement of a square $T$ 

26. Prove that the Little Picard Theorem implies directly that there is a constant $M > 0$ such that any holomorphic map $f : \Delta \to \mathbb { C } - \{ 0 , 1 \}$ satisfies $\| f ^ { \prime } \| \leq M$ , where the derivative is measured using the hyperbolic metric on the domain and the spherical metric on the range. (Hint: supposing the derivative tends to infinity, construct a nonconstant entire function $f : \mathbb { C } \to \mathbb { C } - \{ 0 , 1 \} . )$ 

27. Let $T \subset \mathbb { R } ^ { 2 }$ be a (closed) Euclidean triangle, and let $G \subset \operatorname { I s o m } ( \mathbb { R } ^ { 2 } )$ be the group generated by reflections in the sides of T. (i) Show that the tiles $T _ { g } = \{ g ( T ) : g \in G \}$ cover $\mathbb { R } ^ { 2 }$ . (ii) Give an example where every point in $\mathbb { R } ^ { 2 }$ belongs to the interior of at most one tile. (iii) Give an example where every point in $\mathbb { R } ^ { 2 }$ belongs to the interior of infinitely many tiles. (Hint: the closure of G is a Lie subgroup of $\operatorname { I s o m } ( \mathbb { R } ^ { 2 } ) . ,$ ) 

28. Let $f$ and g be entire functions solving Fermat’s equation, $f ^ { n } + g ^ { n } = 1$ with $n > 2$ . Prove that $f$ and g are constant. (Hint: consider $f / g )$ 

29. Let $f ( z )$ be an entire function such that $f ( z )$ is never zero and $f ^ { - 1 } ( 1 )$ is finite. Prove that $f$ is constant. 

30. Prove there is a unique quadratic diferential $q = q ( z ) d z ^ { 2 }$ with double poles at $0 , 1 , \infty$ with residues $A , B , C$ respectively, and no other singularities. (Recall if $q = \left( a / z ^ { 2 } + O ( 1 / z ) \right) d z ^ { 2 }$ then $\mathrm { R e s } _ { 0 } ( q ) = a . )$ 1 

## 5 Elliptic functions and elliptic curves

In this section we move beyond the Riemann sphere and discuss the theory of functions on compact Riemann surfaces of genus 1. This theory can be viewed from several diferent perspectives. 

1. Periodic functions. The periods of a meromorphic function $f : \mathbb { C } \to { \widehat { \mathbb { C } } }$ are the additive group 

$$
\operatorname{Per} (f) = \{\lambda \in \mathbb {C}: f (z + \lambda) = f (z) \}.
$$

Provided $f$ is nonconstant, $\operatorname { P e r } ( f )$ is a discrete group isomorphic to $\mathbb { Z } ^ { a }$ for some $0 \leq a \leq 2$ . We have previously discussed the case where $\operatorname { P e r } ( f ) = \mathbb { Z } -$ in this case we can write $f ( z ) = g ( \exp ( 2 \pi i z ) )$ for some meromorphic function $g$ on $\mathbb { C } ^ { * }$ 

A doubly–periodic function on $\mathbb { C }$ is a meromorphic functions such that $\Lambda = \operatorname* { P e r } ( f )$ has rank two. In this case we can write $\Lambda = \mathbb { Z } \alpha \oplus \mathbb { Z } \beta$ 2 and the compact parallelogram with vertices $( 0 , \alpha , \beta , \alpha + \beta )$ forms a fundamental domain for the action of Λ on $\mathbb { C }$ 

2. Compact tori. We also attach to Λ the compact Riemann surface $E = \mathbb { C } / \Lambda$ , and consider doubly–periodic functions as elements of the function field $\mathbb { C } ( E )$ . The study of these elliptic functions is then a natural entry point into the general theory of compact Riemann surfaces. 

3. Algebraic curves. For a third perspective, consider a smooth cubic curve $V \subset \mathbb { P } ^ { 2 }$ . It can be shown that V is topologically a torus, and hence we expect its universal cover to be the complex plane. We can then aim to explicitly uniformize V by finding meromorphic functions $f , g$ such that 

$$
P (f, g) = 0,
$$

where $P ( x , y )$ is a cubic equation defining $V$ in afine coordinates. Suitably chosens, these functions will give a covering map $F : \mathbb { C } \to V$ with deck group Λ, providing an explicit isomorphism between $V$ and $\mathbb { C } / \Lambda$ 

4. Elliptic integrals. Perhaps the most classical perspective on elliptic functions arises from the theory of indefinite integrals. Let $Q ( x )$ be a polynomial. We can compute $\textstyle \int d x / Q ( x )$ explicitly using partial fractions; it involves logarithms, in general. Similarly, if $Q ( x )$ is quadratic, we can compute $\textstyle \int d x / { \sqrt { Q ( x ) } }$ explicitly; the solution involves the inverse trigonometric functions. 

But what about the function $\begin{array} { r } { f ( x ) = \int d x / \sqrt { Q ( x ) } } \end{array}$ where deg $( Q ) = 3$ or $4 ?$ In the case where $Q$ is a quartic with real zeros, it is easy to see (by the Schwarz–Christofel formula) that the analytic continuation of $f$ maps H to a rectangle in the plane. In fact the same is true for cubics. Thus the inverse of $f$ can be developed, by Schwarz reflection, to give a doubly–period function. In summary, there is a close relationship between elliptic functions and elliptic integrals. 

In this section we will develop and connect all of these perspectives, starting for concreteness with the first. 

## 5.1 Doubly–periodic functions

Let $\Lambda \subset \mathbb { C }$ be a lattice – meaning a discrete subgroup such that $E = \mathbb { C } / \Lambda$ is compact. Then $\Lambda \cong \mathbb { Z } ^ { 2 }$ as an abstract group. We can choose a basis such that 

$$
\Lambda = \mathbb {Z} \alpha \oplus \mathbb {Z} \beta .
$$

Every point of E is represented by an essentially unique point in the period parallelogram with vertices $0 , \alpha , \beta$ and $\alpha + \beta$ 

Meromorphic functions $F : E \to { \widehat { \mathbb { C } } }$ are the same thing as doubly periodic functions $f : \mathbb { C } \to { \widehat { \mathbb { C } } }$ , i.e. meromorphic functions satisfying 

$$
f (z + \alpha) = f (z + \beta) = f (z)
$$

(and hence $f ( z + \lambda ) = f ( z )$ for all $\lambda \in \Lambda$ . For a fixed Λ, these functions form a $~ \ f e l d ,$ denoted $\mathcal { M } ( E )$ 

Note that E forms a group under addition, and hence $E \subset \operatorname { A u t } ( E )$ . We also have an involution $\eta : E \to E$ given by $\eta ( z ) = - z$ . This is the full automorphism group of E provided Λ is not a square or hexagonal lattice. In the latter cases, $\operatorname { A u t } ( E )$ also contains a cyclic group $\mathbb { Z } / 4$ or $\mathbb { Z } / 6$ 

Because of these automorphisms, if $F \in { \mathcal { M } } ( E )$ then so is $F ( - z )$ and $F ( z + p ) , p \in E$ 

We note that a holomorphic doubly-periodic function must be constant, by Liouville’s theorem, because the period parallelogram is compact. So to find other functions we must allow poles. The simplest are constructed for each $k \geq 3$ by setting 

$$
\zeta_ {k} (z) = \sum_ {\Lambda} \frac {1}{(z - \lambda) ^ {k}}.
$$

This sum does not quite converge for $k = 2 ;$ it can be made to converge by writing 

$$
\wp (z) = \frac {1}{z ^ {2}} + \sum_ {\Lambda} ^ {\prime} \frac {1}{(z - \lambda) ^ {2}} - \frac {1}{\lambda^ {2}}.
$$

The critical properties of $\wp ( z )$ are that is it even, and it has a unique pole of order 2 on $E .$ . 

## Theorem 5.1 The Weierstrass ℘-function is doubly-periodic.

Proof. Note that $\wp ^ { \prime } ( z ) = - 2 \zeta _ { 3 } ( z )$ is doubly-periodic. Thus $\wp ( z + 1 ) =$ $\wp ( z ) + A$ and $\wp ( z + \lambda ) = \wp ( z ) + B$ for some constants A and B. But we also have $\wp ( - z ) = \wp ( z )$ ; setting $z = - 1 / 2$ and $- \lambda / 2$ , we find $A = B = 0$ ■ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/a20a054f1a9525f751b22e9aaf1727c32d828b761bc4a95b24e582f4b4c48ab8.jpg)



Figure 7. The Weierstrass ℘-function for the hexagonal lattice.


Uniformization of cubic curves. We can now state the main theorems regarding elliptic functions. 

Theorem 5.2 The map $\pi : \mathbb { C } \to \mathbb { P } ^ { 2 }$ given by 

$$
\pi (z) = (\wp (z), \wp^ {\prime} (z))
$$

gives an isomorphism between the Riemann surface $E = \mathbb { C } / \Lambda$ and a smooth cubic curve of the form $y ^ { 2 } = ( 4 x ^ { 3 } + a x + b )$ 

Theorem 5.3 The field of all doubly-periodic functions for a given lattice Λ satisfies 

$$
\mathcal {M} (\mathbb {C} / \Lambda) \cong \mathbb {C} [ x, y ] / (y ^ {2} - (4 x ^ {3} + a x + b)),
$$

where $\left( x , y \right) = \left( \wp , \wp ^ { \prime } \right)$ . In particular, every doubly-periodic function is a rational function of $\wp$ and $\wp ^ { \prime }$ . 

We remark that any smooth cubic curve $C \subset \mathbb { P } ^ { 2 }$ can be put into the form above by applying a change of coordinates (an automorphism of $\mathbb { P } ^ { 2 } )$ . Later, will see that every cubic curve occurs for suitable choice of Λ. 

Basic properties of elliptic functions. Let $f ( z )$ be a nonconstant doubly-period function for a lattice $\Lambda \subset \mathbb { C }$ with period parallelogram $P .$ Then $f$ defines a meromorphic function on the compact Riemann surface $E = \mathbb { C } / \Lambda$ . We also note that the form dz is invariant under Λ, so we also get a meromorphic 1-form $\omega = f ( z )$ dz on $E .$ . Here are some basic facts. 

1. The sum of the residues of $f ( z )$ dz over $E ,$ or over points in $P ,$ is zero. 

2. The function $f$ has the same number of zeros as poles. The number of each is called the degree $d = \deg ( f )$ . 

3. If f has poles $p _ { 1 } , \ldots , p _ { d }$ and zeros $a _ { 1 } , \ldots , a _ { d }$ in $E$ , then $\sum p _ { i } = \sum a _ { i }$ in the group law on $E$ 

Proofs. (1) This follows applying Stokes’ theorem to the closed form $f ( z ) d z$ on $E - \{ p 1 , \ldots , p _ { d } \}$ , or by integrating $f ( z )$ dz around the boundary of $P$ (we may assume $f$ has no poles on $\partial P . )$ 

(2) This is a general property of proper maps between Riemann surfaces. For a direct proof, one can also apply the residue theorem to $d f / f$ 

(3) This property is special to elliptic curves. Let $P = [ 0 , \alpha ] \times [ 0 , \beta ]$ , and assume $f$ has no zeros or poles in $P$ . Then we have 

$$
\sum a _ {i} - \sum p _ {i} = (2 \pi i) ^ {- 1} \int_ {\partial P} \frac {z f ^ {\prime} (z) d z}{f (z)}.
$$

We wish to show that this quantity lies in $\Lambda .$ . The integrals over opposite edges cancel, up to a terms of the form $\begin{array} { r } { \lambda ( 2 \pi i ) ^ { - 1 } \int _ { e } f ^ { \prime } ( z ) / f ( z ) } \end{array}$ dz with $\lambda \in \Lambda$ Since the $f$ is periodic, it has an integral winding number $N ( e )$ on each edge, and these terms have the form $N ( e ) \lambda \in \Lambda$ 

We will later see that we may construct an elliptic function with given zeros and poles subject only to constraint (3). 

Pushforward. Here is another way to see property (3). Let $f : E \to { \widehat { \mathbb { C } } }$ be a nonconstant meromorphic function. Then $f _ { * } ( d z ) = 0$ , since $\Omega ( \widehat { \mathbb { C } } ) = 0$ Now choose a path $C \subset { \widehat { \mathbb { C } } }$ running from 0 to $\infty$ and avoiding the critical values of $f .$ Then ${ \widetilde { C } } = f ^ { - 1 } ( C ) \subset E$ gives a collection of arcs connecting $( a _ { i } )$ and $( p _ { i } )$ in pairs, which we can assume have the same indices. We then have 

$$
0 = \int_ {C} f _ {*} \omega = \int_ {\widetilde {C}} d z = \sum p _ {i} - a _ {i} \bmod \Lambda .
$$

The diferential equation. We can now give a cubic equation relating $x = \wp ( z )$ and $y = \wp ^ { \prime } ( z )$ 

Since $\wp ^ { \prime } ( z )$ is an odd function of degree three, its zeros coincide with the points $E [ 2 ]$ of order two on $E .$ . Using our chosen basis $\Lambda = \mathbb { Z } \alpha \oplus \mathbb { Z } \beta$ , we can explicitly label representatives of these points: 

$$
E [ 2 ] = \{0, c _ {1}, c _ {2}, c _ {3} \} = \left\{0, \frac {\alpha}{2}, \frac {\beta}{2}, \frac {\alpha + \beta}{2} \right\}.
$$

Let $e _ { i } = \wp ( c _ { i } )$ 

We note that the critical values $e _ { i }$ are distinct; indeed, since $\wp ^ { \prime } ( z _ { i } ) = 0$ 2 the function $\wp ( z ) - e _ { i }$ has a double zero at $z _ { i } .$ , so it cannot vanish anywhere else. This shows: 

The zeros of $\wp ^ { \prime } ( z )$ coincide with the points of order two $c _ { 1 } , c _ { 2 } , c _ { 3 }$ 

(Morally there is also a critical point at $z = 0 . )$ Consequently: 

The function $\wp ( z ) - e _ { i }$ has a double zero at $c _ { i }$ and no other zeros. 

(Note: it is not at all easy to say where the two zeros of $\wp ( z )$ lie, except in the case of symmetric lattices.) 

Theorem 5.4 For all $z \in \mathbb { C }$ , we have 

$$
\wp^ {\prime} (z) ^ {2} = 4 (\wp (z) - e _ {1}) (\wp (z) - e _ {2}) (\wp (z) - e _ {3}).
$$

Proof. From what we have seen above, the two sides are doubly-periodic functions with the same zeros and poles. Thus they are multiples of one another. They are equal since near zero they are both asymptotic to $4 / z ^ { 6 }$ 

Corollary 5.5 The map $\wp : E \to { \widehat { \mathbb { C } } }$ presents E as a 2-sheeted covering space $o f ^ { \tilde { \mathbb { C } } }$ , branched over $e _ { 1 } , e _ { 2 } , e _ { 3 }$ and $\infty$ . It gives the quotient of E by the involution $z \mapsto - z$ 

Proof. By construction $\wp$ is even and 2-to-1, and we have just identified its critical points and values. ■ 

Corollary 5.6 The map $\pi ( z ) = ( \wp ( z ) , \wp ^ { \prime } ( z ) )$ maps $E = \mathbb { C } / \Lambda$ bijectively to the smooth projective cubic curve E defined by 

$$
y ^ {2} = 4 (x - e _ {1}) (x - e _ {2}) (x - e _ {3}).
$$

Proof. Since E is compact, the function $x = \wp ( z )$ maps $E$ onto ${ \widehat { \mathbb { C } } } ;$ and for a given $x _ { i }$ , the two possible values of y solving the equation above are given by $y = \wp ^ { \prime } ( \pm z )$ ■ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/45c35feec34d5ee368ddd5e243bd59e625155d3901f85adc36f2d20f9fbd0810.jpg)



Figure 8. Visualizing the degree two map from $E$ to $E / \eta \cong \widehat { \mathbb { C } }$ , where η(z) = −z.


Power series expansion. Let $\mathcal { O } ( d ) \subset \mathcal { M } ( E )$ be the vector space of doubly–periodic functions $f ( z )$ with a pole of order d at $z ~ = ~ 0$ and no other poles. Note that such a function is uniquely determined by its Laurent series at $z = 0$ , up to the constant term: 

$$
f (z) = \frac {a _ {d}}{z ^ {d}} + \dots \frac {a _ {1}}{z} + a _ {0} + O (z).
$$

Theorem 5.7 We have dim $\mathcal { O } ( d ) = d f o r d \geq 1$ , and dim $\mathcal { O } ( 0 ) = 1$ 

Proof. We have $a _ { 1 } = 0$ by applying the residue theorem to $\omega = f ( z ) d z$ Thus dim ${ \mathcal { O } } ( d ) \leq d .$ Using $\wp ( z )$ and $\zeta _ { k } ( z )$ we obtain the reverse inequality. 

The condition $\sum \mathrm { R e s } _ { p } ( f \omega ) = 0$ for every $f \in { \mathcal { M } } ( X )$ and $\omega \in \Omega ( X )$ holds on any compact Riemann surface $X$ , and leads to the Riemann–Roch theorem. 

Which element of $\mathcal { O } ( 2 )$ is $\wp ?$ In fact, it is the unique element with $a _ { 2 } = 1$ and $a _ { 0 } = a _ { 1 } = 0$ . This is evident from its definition, since each term in the series for $\wp ( z )$ , apart from the initial term $1 / z ^ { 2 }$ , is normalized to vanish at the origin. The fact that $a _ { 0 } = 0$ gives rise to the fact that $\sum e _ { i } = 0$ , as we will see below. 

The cubic made explicit. More precisely, using the expansion 

$$
{\frac {1}{(z - \lambda) ^ {2}}} - {\frac {1}{\lambda^ {2}}} = {\frac {1}{\lambda^ {2}}} \left[ {\frac {2 z}{\lambda}} + {\frac {3 z ^ {2}}{\lambda^ {2}}} + \dots \right] = {\frac {2 z}{\lambda^ {3}}} + {\frac {3 z ^ {2}}{\lambda^ {4}}} + {\frac {4 z ^ {3}}{\lambda^ {5}}} + \dots ,
$$

we obtain: 

Theorem 5.8 The Weierstrass ℘-function is given near $z = 0$ by: 

$$
\wp (z) = \frac {1}{z ^ {2}} + 3 G _ {2} z ^ {2} + 5 G _ {3} z ^ {4} + \dots = \frac {1}{z ^ {2}} + \sum_ {1} ^ {\infty} (2 n + 1) z ^ {2 n} G _ {n + 1}
$$

where 

$$
G _ {n} = G _ {n} (\Lambda) = \sum_ {\Lambda} ^ {\prime} \frac {1}{\lambda^ {2 n}}.
$$

Corollary 5.9 We have $\wp ^ { \prime } ( z ) ^ { 2 } = 4 \wp ( z ) ^ { 3 } - g _ { 2 } \wp ( z ) - g _ { 3 }$ , where $g _ { 2 } = 6 0 G _ { 2 }$ and $g _ { 3 } = 1 4 0 G _ { 3 }$ 

Proof. Neglecting terms of order $O ( z ^ { 2 } )$ , we have: 

$$
\wp (z) ^ {3} = \frac {1}{z ^ {6}} + \frac {9 G _ {2}}{z ^ {2}} + 1 5 G _ {3} \mathrm{and}
$$

$$
\wp^ {\prime} (z) ^ {2} = \left(\frac {- 2}{z ^ {3}} + 6 G _ {2} z + 2 0 G _ {3} z ^ {3} + \dots\right) ^ {2} = \frac {4}{z ^ {6}} - \frac {2 4 G _ {2}}{z ^ {2}} - 8 0 G _ {3}.
$$

Thus $4 \wp ( z ) ^ { 3 } - \wp ^ { \prime } ( z ) ^ { 2 } = 6 0 G _ { 2 } / z ^ { 2 } + 1 4 0 G _ { 3 } + O ( z ^ { 2 } ) = g _ { 2 } \wp ( z ) + g _ { 3 } .$ 

Corollary 5.10 We have $\sum e _ { i } = 0$ 

Remark: other constructions of elliptic functions. To construct elliptic functions of degree two: if $\Lambda = \mathbb { Z } \oplus \mathbb { Z } \tau$ , one can first sum over $\mathbb { Z }$ to get: 

$$
f _ {1} (z) = \sum_ {- \infty} ^ {\infty} \frac {1}{(z - n) ^ {2}} = \frac {\pi^ {2}}{\sin (\pi z) ^ {2}};
$$

then 

$$
f (z) = \sum_ {- \infty} ^ {\infty} f _ {1} (z - n \tau)
$$

converges rapidly, and defines an elliptic function of degree two of the form $f ( z ) = \wp ( z ) + C$ for some constant $C .$ . Similarly, if $E = \mathbb { C } ^ { * } / \langle z \mapsto \alpha z \rangle$ , with $| \alpha | \neq 0 , 1$ , then we 

$$
F (w) = \sum_ {- \infty} ^ {\infty} \frac {\alpha^ {n} w}{(\alpha^ {n} w - 1) ^ {2}}
$$

defines a function on $\mathbb { C } ^ { * }$ with a double pole at $w = 1$ satisfying $F ( \alpha w ) =$ $F ( w )$ ; thus $f ( z ) = F ( e ^ { z } )$ is a degree two doubly-periodic function for the lattice $\Lambda = \mathbb { Z } 2 \pi i$ ⊕ Z log α. (Note that $z / ( z - 1 ) ^ { 2 }$ has simple zeros at $0 , \infty$ and a double pole at $z = 1 . )$ 

These functions are not quite canonical; there is a choice of direction in the lattice to sum over first. As a consequence they agree with $\wp ( z )$ only up to an additive constant. This constant is a multiple of the important quasimodular form 

$$
G _ {1} (\tau) = \sum_ {m} \left(\sum_ {n} \frac {1}{(m + n \tau) ^ {2}}\right).
$$

The real case. Now suppose $\Lambda = \mathbb { Z } \alpha \oplus \mathbb { Z } \beta$ with $\alpha \in \mathbb { R } _ { + }$ and $\beta \in i \mathbb { R } _ { + }$ Then the critical points $( 0 , c _ { 1 } , c _ { 2 } , c _ { 3 } )$ of $\wp ( z )$ bound a rectangle $S \subset \mathbb { C }$ (see Figure 9). 

Theorem 5.11 The value $\wp ( z )$ is real $i f$ and only $i f \ z \textit { } l i e s$ on one of the vertical or horizontal lines through $( 1 / 2 ) \Lambda$ 

Proof. Since Λ is invariant under both negation and complex conjugation, we have $\wp ( z ) = \wp ( { \overline { { z } } } )$ ; since $\wp ( z )$ is even and periodic, more generally we have 

$$
\overline {{\wp (z)}} = \wp (\lambda \pm \overline {{z}})
$$

for any $\lambda \in \Lambda$ . In particular, $\wp$ is real along the real and imaginary axes, since these are fixed under $z \mapsto { \overline { { z } } }$ and $z \mapsto - { \overline { { z } } }$ respectively. The fixed loci are invariant under translation by $( 1 / 2 ) \Lambda$ , so $\wp$ is also real on all the vertical and horizontal lines through the points of $( 1 / 2 ) \Lambda$ $\mathrm { ( E . g }$ . the locus fixed by $z \mapsto { \overline { { z } } }$ consists of two horizontal loops on $E _ { \mathrm { { i } } }$ , because $x + \beta / 2 \mapsto x - \beta / 2 \sim x + \beta / 2 . )$ 

Now as z traverses $\partial S _ { ; }$ , it moves monotonically along $\widehat { \mathbb { R } }$ passing through ∞ just once. Thus $\wp$ maps $S$ bijectively to $\widehat { \mathbb R }$ , and the same for $- S$ . Since $\wp$ has degree two, there are no other preimages of $\widehat { \mathbb { R } }$ . ■ 

Corollary 5.12 The map $\wp | S$ gives the unique conformal map from $S$ to −H such that $\wp ( c _ { i } ) = e _ { i } ~ f o r ~ i = 1 , 2 , 3$ and $\wp ( 0 ) = \infty$ 

Proof. The region $S$ is a component of the complement of $\wp ^ { - 1 } ( { \widehat { \mathbb { R } } } )$ , containing no critical points of $\wp .$ so it maps homeomorphically to H $\mathrm { o r } - \mathbb { H }$ . In fact the image is $- \mathbb { H }$ because Im $\wp ( z ) \sim \operatorname { I m } 1 / z ^ { 2 } < 0$ for small $z \mathrm { ~ i n ~ } S$ ■ 

Theorem 5.13 Any branch $f : ( \pm \mathbb { H } ) \to \mathbb { C } \ o f \ \wp ^ { - 1 }$ satisfies 

$$
f (z) = \int {\frac {d \zeta}{\sqrt {4 \zeta^ {3} - g _ {2} \zeta - g _ {3}}}}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/ec8e353d6fccf7e41481d3a2a2aed21b52ac7cd0a64b124ed0eb0eb4db813928.jpg)



Figure 9. The shaded rectangles map under ℘ to H; the unshaded ones, to −H.


Proof. $\mathrm { ~ I f ~ } \boldsymbol { \zeta } = \wp ( z )$ then $f ( \zeta ) = z$ , and hence $f ^ { \prime } ( \wp ( z ) ) \wp ^ { \prime } ( z ) = 1$ . Consequently 

$$
f ^ {\prime} (\zeta) = \frac {1}{\wp^ {\prime} (z)} = \frac {1}{\sqrt {4 \wp (z) ^ {3} - g _ {2} \wp (z) - g _ {3}}} = \frac {1}{\sqrt {4 \zeta^ {3} - g _ {2} \zeta - g _ {3}}}.
$$

Thus the theory of elliptic functions emerges as the special case of the Schwarz-Christofel formula giving the Riemann map for a rectangle. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/cb563062f8e9fe9afc041fe94d3538620c538cb71c1206d3a1ee4cd2b0ebbe09.jpg)



Figure 10. The elliptic curve $y ^ { 2 } = 4 x ^ { 3 } - 8 x + 2$


Location of roots. Note that the argument shows the roots of $4 x ^ { 3 } - g _ { 2 } x -$ $g _ { 3 } = 0$ are real, and satisfy $e _ { 2 } < e _ { 3 } < e _ { 1 }$ . We also note that $\wp ^ { \prime } ( z ) \in$ R along the horizontal lines forming $\wp ^ { - 1 } ( \mathbb { R } )$ , and $\wp ^ { \prime } ( z ) \in i \mathbb { R }$ along the vertical lines, since $\wp$ most rotate the latter by $9 0 ^ { \circ }$ to make them real. Thus only the horizontal lines map to the real points of the cubic $y ^ { 2 } = 4 x ^ { 3 } - g _ { 2 } x - g _ { 3 }$ Periods. This picture makes clear the close relationship between the generators $\alpha , \beta$ of Λ and the cubic polynomial 

$$
4 x ^ {3} - g _ {2} x - g _ {3} = 4 (x - e _ {1}) (x - e _ {2}) (x - e _ {3});
$$

namely, we have 

$$
\frac {\alpha}{2} = \int_ {e _ {1}} ^ {\infty} (4 x ^ {3} - g _ {2} x - g _ {3}) ^ {- 1 / 2} d x = \int_ {e _ {2}} ^ {e _ {3}} (4 x ^ {3} - g _ {2} x - g _ {3}) ^ {- 1 / 2} d x,
$$

and 

$$
\frac {\beta}{2 i} = \int_ {- \infty} ^ {e _ {2}} (g _ {3} + g _ {2} x - 4 x ^ {3}) ^ {- 1 / 2} d x = \int_ {e _ {3}} ^ {e _ {1}} (g _ {3} + g _ {2} x - 4 x ^ {3}) ^ {- 1 / 2} d x.
$$

In all 4 integrals we take the positive square-root; thus, these are simply integrals of $| ( \wp ^ { \prime } ) ^ { - 1 } ( x ) |$ 

In each case, the fact that the two integrals agree follows from Cauchy’s theorem (applied to two homotopic loops in $\mathbb { C } - \{ e _ { 1 } , e _ { 2 } , e _ { 3 } \} )$ , or via a change of variables coming from a M¨obius transformation that swaps one interval for the other. 

More generally, we have: 

Theorem 5.14 The lattice Λ with invariants $g _ { 2 }$ and $g _ { 3 }$ is generated $b y$ the values of 

$$
\pm \int_ {\gamma} \frac {d z}{\sqrt {4 z ^ {3} - g _ {2} z - g _ {3}}},
$$

where $\gamma$ ranges over all oriented loops in $\mathbb { C }$ which enclose exactly two roots of the cubic in the denominator. 

The condition on the roots insures that the integrand can be defined continuously on a neighborhood of $\gamma$ . 

Evaluation of $\mathbf { \delta } _ { g _ { 2 } }$ and $\mathbf { \mathbf { \delta g _ { 3 } } }$ . The preceding formula sometimes permits the evaluation of $g _ { 2 }$ and/or $g _ { 3 }$ . For example, we have 

$$
1 4 0 \sum_ {\mathbb {Z} [ \rho ]} ^ {\prime} \lambda^ {- 6} = 4 \left(\int_ {1} ^ {\infty} \frac {d x}{\sqrt {x ^ {3} - 1}}\right) ^ {6} = \frac {2 5 6 \pi^ {3} \Gamma [ 7 / 6 ] ^ {6}}{\Gamma [ 2 / 3 ] ^ {6}}.
$$

This follows from the fact that for $\Lambda = \mathbb { Z } [ \rho ]$ , we have $g _ { 2 } = 0$ and $g _ { 3 } > 0$ satisfies 

$$
{\frac {1}{2}} = \int_ {e _ {1}} ^ {\infty} {\frac {d x}{\sqrt {4 x ^ {3} - g _ {3}}}},
$$

where $e _ { 1 } = ( g _ { 3 } / 4 ) ^ { 1 / 3 }$ . Similarly, we have 

$$
6 0 \sum_ {\lambda \in \mathbb {Z} [ i ]} ^ {\prime} \lambda^ {- 4} = 4 \left(\int_ {1} ^ {\infty} \frac {d x}{\sqrt {x ^ {3} - x}}\right) ^ {4} = \frac {6 4 \pi^ {2} \Gamma [ 5 / 4 ] ^ {4}}{\Gamma [ 3 / 4 ] ^ {4}}.
$$

Function fields. We now return to the case of general elliptic curves. 

Theorem 5.15 The function field of $E = \mathbb { C } / \Lambda$ is generated by $x = \wp$ and $y = \wp ^ { \prime } ,$ ; more precisely, we have 

$$
\mathcal {M} (E) = \mathbb {C} (x, y) / (y ^ {2} - 4 x ^ {3} + g _ {2} x + g _ {3}).
$$

Proof. To see that $\wp$ and $\wp ^ { \prime }$ generate $\mathcal { M } ( E )$ is easy. Any even function $f : E \to { \widehat { \mathbb { C } } }$ factors through ℘: $f ( z ) = F { \bigl ( } \wp ( z ) { \bigr ) }$ , and so lies in $\mathbb { C } ( \boldsymbol { \wp } )$ $\operatorname { A n y }$ odd function becomes even when multiplied by $\wp ^ { \prime } ;$ and any function is a sum of one even and one odd. 

To see that the field is exactly that given is also easy. It amounts to showing that $\mathcal { M } ( E )$ is of degree exactly two over $\mathbb { C } ( \boldsymbol { \wp } )$ , and $\wp$ is transcendental over $\mathbb { C } .$ . The first assertion is obvious (else $\wp$ would be constant), and if the second fails we would have $\mathcal { M } ( E ) = \mathbb { C } ( \boldsymbol { \wp } )$ , which is impossible because $\wp$ is even and $\wp ^ { \prime }$ is odd. ■ 

The addition law on an elliptic curve. Consider the curve $E \subset \mathbb { P } ^ { 2 }$ defined by $y ^ { 2 } = 4 x ^ { 3 } - g _ { 2 } x - g _ { 3 }$ and parameterized by the Weierstrass $\wp -$ function via $( x , y ) = ( \wp ( z ) , \wp ^ { \prime } ( z ) )$ ). 

Theorem 5.16 For any line $L ,$ the intersection $L \cap E = \{ a , b , c \}$ where $a + b + c = 0$ on $E = \mathbb { C } / \Lambda$ 

Proof. The intersection $L \cap E$ is simply the zero set of $A \wp ^ { \prime } + B \wp + C$ for some $( A , B , C )$ . This function has all its poles at $z = 0$ . Since the sum of the zeros and poles is zero, its zeros $( a , b , c )$ also sum to zero. ■ 

Corollary 5.17 For any $z , w \in \mathbb { C }$ we have 

$$
\left| \begin{array}{c c c} 1 & 1 & 1 \\ \wp (- z) & \wp (- w) & \wp (z + w) \\ \wp^ {\prime} (- z) & \wp^ {\prime} (- w) & \wp (z + w) \end{array} \right| = 0.
$$

Corollary 5.18 The map $p \mapsto - p$ on E is given by $( x , y ) \mapsto ( x , - y )$ 

Proof. Then the line passes through ∞ which is the origin of E, consistent with the equation $p + ( - p ) + 0 = 0$ . (Alternatively, observe that $x = \wp ( z )$ is even and $y = \wp ( z )$ is odd.) ■ 

Corollary 5.19 The point $c = a + b$ is constructed geometrically by drawing the line L through $( a , b )$ , finding its third point of intersection $( - c ) = ( x , - y )$ on E and then negating to get $c = ( x , y )$ 

Corollary 5.20 The point 2a can be constructed by taking the line tangent to E at a, finding its other point of intersection with E, and then negating its y coordinate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/e6882ce1ae943cae4cf8674cfcccc010d0ea92bd4634a23de47ab151a2d854ed.jpg)



Figure 11. Image of $2 ^ { - 5 } \Lambda$ under ℘, for $\Lambda = \mathbb { Z } [ i ]$ and $\mathbb { Z } [ \rho ]$


Dynamics of rational maps. There is a rational function $f ( z )$ such that 

$$
\wp (2 z) = f (\wp (z)).
$$

The preimages of the critical points of f lie along the images of the horizontal and vertical lines in C under ℘, so they give a way of visualizing the $\wp$ function. For more details, see [Mil2]. 

An elliptic function with given poles and zeros. It is natural to try to construct an elliptic function by forming the Weierstrass product for the lattice Λ: 

$$
\sigma (z) = z \prod_ {\Lambda} ^ {\prime} \left(1 - \frac {z}{\lambda}\right) \exp \left(\frac {z}{\lambda} + \frac {z ^ {2}}{2 \lambda^ {2}}\right).
$$

Then $( \log \sigma ) ^ { \prime \prime } = - \wp ( z )$ , which is doubly–periodic, from which it follows that 

$$
\sigma (z + \lambda) = \sigma (z) \exp (a _ {\lambda} + b _ {\lambda} z)
$$

for some $a _ { \lambda } , b _ { \lambda } \in \mathbb { C }$ . (In fact this also follows directly from the Hadamard theory, because both sides are of order 2 and have the same zeros.) From this it is easy to see that 

$$
\frac {\sigma (z - a _ {1}) \ldots \sigma (z - a _ {n})}{\sigma (z - p _ {1}) \ldots \sigma (z - p _ {n})}
$$

defines an elliptic function whenever $\sum a _ { i } = \sum p _ { i }$ . This demonstrates: 

Theorem 5.21 A divisor $D = \sum a _ { i } - \sum p _ { i }$ on E is principal (it arises from a meromorphic function) if deg $D = 0$ and $\sum ( a _ { i } - p _ { i } ) = 0$ in the group law on E. 

## 5.2 Aside: Conics and singly-periodic functions

As a point of reference, we describe the parallel theory for conics and rank one lattices in C. 

Let $\Lambda \subset \mathbb { C }$ be a discrete subgroup isomorphic to Z. Then we can rescale so $\Lambda = \mathbb { Z }$ , and form, for $k \geq 2$ , the singly-periodic functions 

$$
Z _ {k} (z) = \sum_ {- \infty} ^ {\infty} \frac {1}{(z - n) ^ {k}}
$$

and the function 

$$
P (z) = \frac {1}{z} + \sum_ {- \infty} ^ {\prime} \frac {1}{(z - n)} - \frac {1}{n}.
$$

Note that we have the Laurent series (with $\zeta ( 0 ) = - 1 / 2 )$ , 

$$
P (z) = \frac {1}{z} - z \sum^ {\prime} \frac {1}{n ^ {2}} - z ^ {3} \sum^ {\prime} \frac {1}{n ^ {4}} - \dots = \frac {2}{z} \sum_ {0} ^ {\infty} \zeta (2 k) z ^ {2 k},
$$

i.e. the coeficients of $P ( z )$ carry interesting invariants of the lattice $\Lambda = \mathbb { Z }$ We then find: 

Theorem 5.22 The map $P : \mathbb { C } / \mathbb { Z } \to { \widehat { \mathbb { C } } } - ( \pm \pi i )$ is an isomorphism, sending $[ 0 , 1 ] \ t o \ [ \infty , - \infty ]$ 

Proof. As we have seen, 

$$
P (z) = \pi \cot \pi z = \pi i \frac {e ^ {2 \pi i z} + 1}{e ^ {2 \pi i z} - 1} = A (e ^ {2 \pi i z}),
$$

where $A ( z ) = \pi i ( z + 1 ) / ( z - 1 )$ sends the omitted values 0 and $\infty$ for $e ^ { 2 \pi i z }$ to ±i. ■ 

Just as we did for elliptic functions, we next note that the power series 

$$
P (z) = \frac {1}{z} - \frac {\pi^ {2} z}{3} + \dots
$$

gives 

$$
- P ^ {\prime} (z) = \frac {1}{z ^ {2}} + \frac {\pi^ {2}}{3} + \dots \quad \text {and} \quad P (z) ^ {2} = \frac {1}{z ^ {2}} - \frac {2 \pi^ {2}}{3} + \dots
$$

yielding the diferential equation 

$$
- P ^ {\prime} (z) = P (z) ^ {2} + \pi^ {2}.
$$

Here we have used the fact that both $P ( z )$ and $P ^ { \prime } ( z )$ are bounded as | Im $z |  \infty$ . Put diferently, we have: 

Theorem 5.23 The map $\pi : \mathbb { C } \to \mathbb { P } ^ { 2 }$ given by 

$$
\pi (z) = (x, y) = \left(P (z), - P ^ {\prime} (z)\right)
$$

gives an isomorphism between the $\mathbb { C } / \mathbb { Z } \cong \mathbb { C } ^ { * }$ and the smooth projective conic defined by $y = x ^ { 2 } + \pi ^ { 2 }$ with two points removed. 

The omitted values on the parabola $y = x ^ { 2 } + \pi ^ { 2 }$ are $y = 0$ , where $x = \pm i \pi$ 

We could also verify the final identity using the fact that 

$$
- P ^ {\prime} (z) = \frac {\pi^ {2}}{\sin^ {2} \pi z} \cdot
$$

The fundamental period of Λ can now be expressed as 

$$
\int_ {- \infty} ^ {\infty} \frac {d x}{y} = \int_ {- \infty} ^ {\infty} \frac {d x}{\pi^ {2} + x ^ {2}} = \int_ {0} ^ {1} d z = 1.
$$

I.e. the change of variables $x = P ( z )$ transforms the integrand into the standard form dz on $\mathbb { C } / \mathbb { Z }$ 

Remark. Any smooth conic in $\mathbb { P } ^ { 2 }$ is equivalent to the parabola above, so we have uniformized all conics. The familiar conics $x ^ { 2 } + y ^ { 2 } = 1 , x ^ { 2 } - y ^ { 2 } = 1$ and $x y = 1$ are isomorphic to $\mathbb { C } / 2 \pi \mathbb { Z }$ or $\mathbb { C } / 2 \pi i \mathbb { Z }$ , and are uniformized by $( \cos ( t ) , \sin ( t ) )$ , (cosh(t), sinh(t)) and $( e ^ { t } , e ^ { - t } )$ respectively. Note that all 3 curves have, over $\mathbb { C } .$ , two asymptotes, corresponding to the ends of $\mathbb { C } ^ { * }$ 

## 5.3 Moduli spaces and elliptic curves

We now turn to an important complement to the results above. 

Theorem 5.24 Suppose the cubic polynomial $4 x ^ { 3 } + a x + b$ has distinct roots. Then there exists a lattice Λ such that $( x , y ) = ( \wp ( z ) , \wp ^ { \prime } ( z ) )$ satisfies $y ^ { 2 } =$ $4 x ^ { 3 } + a x + b$ 

Corollary 5.25 Any smooth cubic curve in $\mathbb { P } ^ { 2 }$ is isomorphic to $\mathbb { C } / \Lambda$ for some $\Lambda \subset \mathbb { C }$ 

Moduli spaces. To approach this ‘metatheory’ of doubly-periodic functions — where the lattice is not fixed but allowed to vary — it is useful to discuss $\mathcal { M } _ { 1 }$ , the moduli space of lattices, and the Teichm¨uller space $\mathcal { T } _ { 1 } \cong \mathbb { H }$ of marked lattices. 

As a set, we let 

$$
\mathcal {M} _ {1} = \{\text { all   lattices } \Lambda \subset \mathbb {C} \} / (\Lambda \sim \alpha \Lambda)
$$

denote the space of lattices up to similarity. By associating to Λ the complex torus $E = \mathbb { C } / \Lambda$ , we find 

$$
\mathcal {M} _ {1} = \{\text { all   Riemann   surfaces   of   genus   one } \} / (\text { isomorphism }).
$$

This is because any isomorphism $E _ { 1 } \cong E _ { 2 }$ lifts to an automorphism $f ( z ) =$ $\alpha z + \beta$ of the universal cover C. 

There is a natural map $\pi : \mathbb { H }  \mathcal { M } _ { 1 }$ , given by 

$$
\pi (\tau) = [ \mathbb {Z} \oplus \mathbb {Z} \tau ] \in \mathcal {M} _ {1}.
$$

This map is surjective, since Zα⊕ $\mathbb { Z } \beta \sim \mathbb { Z } \oplus \mathbb { Z } ( \beta / \alpha )$ . We can think of a point $\tau \in \mathbb { H }$ as providing both a lattice $\Lambda = \mathbb { Z } \oplus \mathbb { Z } \tau$ and a marking isomorphism, 

$$
\phi : \mathbb {Z} ^ {2} \to \Lambda ,
$$

coming from the basis $( \tau , 1 )$ . All other bases for Λ with the same orientation as this one are given by $( a \tau + b , c \tau + d )$ , where $g = \left( \begin{array} { l } { a \ b } \\ { c \ d } \end{array} \right) \in \mathrm { S L _ { 2 } } ( \mathbb { Z } )$ . The marked lattice with this new basis is equivalent to $( g ( \tau ) , 1 )$ where 

$$
g (\tau) = \frac {a \tau + b}{c \tau + d}.
$$

Thus forgetting the marking altogether is the same as taking the quotient of H by the action of all $g \in \mathrm { S L } _ { 2 } ( \mathbb { Z } )$ , and hence: 

Theorem 5.26 The moduli space $\mathcal { M } _ { 1 }$ is naturally isomorphic to the complex orbifold $\mathbb { H } / \operatorname { S L } _ { 2 } ( \mathbb { Z } )$ 

Here $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ acts by M¨obius transformations. The quotient is an orbifold because the action is not quite free, e.g. $\tau \mapsto - 1 / \tau$ fixes $\tau = i$ 

Lie groups approach. More generally, we can specify a marked lattice $\Lambda \subset \mathbb { R } ^ { n }$ , normalized so $\mathbb { R } ^ { n } / \Lambda$ has volume one, by a linear map 

$$
T: \mathbb {Z} ^ {n} \to \Lambda \subset \mathbb {R} ^ {n}
$$

with $T \in \mathrm { S L } _ { n } ( \mathbb { R } )$ . Two such lattices are similar if they difer by a rotation, i.e. ${ T _ { 1 } = R \circ T _ { 2 } }$ where $R \in \mathrm { S O } _ { n } ( \mathbb { R } )$ . Thus the Teichm¨uller space of lattices in $\mathbb { R } ^ { n }$ is the homogeneous space 

$$
\mathcal {H} = \mathrm{SO} _ {n} (\mathbb {R}) \backslash \mathrm{SL} _ {n} (\mathbb {R}).
$$

For $n = 2$ we have $\mathcal { H } \cong \mathbb { H }$ because $\mathrm { S O _ { 2 } ( \mathbb { R } ) }$ is the stabilizer of $\tau = i$ for the usual action of $\operatorname { S L _ { 2 } } ( \mathbb { R } )$ on H. 

Finally $T _ { 1 } ( \mathbb { Z } ^ { n } ) = T _ { 2 } ( \mathbb { Z } ^ { n } )$ if $T _ { 1 } \circ T _ { 2 } ^ { - 1 }$ gives an isomorphism of $\mathbb { Z } ^ { n }$ to itself, which shows 

Theorem 5.27 The moduli space of lattices in $\mathbb { R } ^ { n }$ is isomorphic to 

$$
\mathcal {L} (\mathbb {R} ^ {n}) = \mathrm{SO} _ {n} (\mathbb {R}) \backslash \mathrm{SL} _ {n} (\mathbb {R}) / \mathrm{SL} _ {n} (\mathbb {Z}).
$$

Fundamental domains. We can always normalize a lattice Λ by $\mathbb { C } ^ { * }$ so that its shortest nonzero vector is $z = 1$ and the shortest vector in $\Lambda - \mathbb { Z }$ is $\tau \in \mathbb { H } .$ . Then $| \tau | \geq 1$ , and $\mathbb { Z } + \tau \subset \Lambda$ so $| \mathrm { R e } \tau | \le 1 / 2$ . Moreover $\mathbb { Z } \oplus \mathbb { Z } \tau = \Lambda ;$ otherwise there would be a vector $v \in \Lambda - \mathbb { R }$ of the form $v = a + b \tau$ with $a , b \in [ 0 , 1 / 2 ]$ ; but then 

$$
| v | <   1 / 2 + | \tau | / 2 \leq | \tau |,
$$

contrary to our assumption that the shortest vector in $\Lambda - \mathbb { Z }$ has length |τ |. The converse holds as well, and we have: 

Theorem 5.28 The region $| \mathrm { R e } \tau | \le 1 / 2 , | \tau | > 1$ in H is a fundamental domain for the action $o f \operatorname { S L _ { 2 } } ( \mathbb { Z } )$ on H. 

The subgroup Γ(2). To study $\mathcal { M } _ { 1 }$ further, we now introduce the space of cross-ratios 

$$
\widetilde {\mathcal {M}} _ {0, 4} = \widehat {\mathbb {C}} - \{0, 1, \infty \}
$$

and its quotient orbifold 

$$
\mathcal {M} _ {0, 4} = \widetilde {\mathcal {M}} _ {0, 4} / S _ {3}.
$$

Here $\widetilde { \mathcal { M } } _ { 0 , 4 }$ is the moduli space of ordered quadruples of distinct points on ${ \widehat { \mathbb { C } } } ,$ up to the action of $\operatorname { A u t } ( { \widehat { \mathbb { C } } } )$ . Any such quadruple has a unique representative of the form $( \infty , 0 , 1 , \lambda )$ , giving a natural coordinate for this moduli space. 

If we reorder the quadruple, the cross-ratio changes, ranging among the six values 

$$
\lambda , \frac {1}{\lambda}, 1 - \lambda , \frac {1}{1 - \lambda}, \frac {\lambda}{\lambda - 1}, \frac {\lambda - 1}{\lambda}.
$$

(There is a natural action of $S _ { 4 } .$ , but the Klein 4-group $\mathbb { Z } / 2 \times \mathbb { Z } / 2$ acts trivially.) There are 5 points in $\widetilde { \mathcal { M } } _ { 0 , 4 }$ with nontrivial stabilizers under the action of $S _ { 3 } { \mathrm { : } }$ the points 

$$
\left\{- 1, 1 / 2, 2 \right\} = \mathrm{zerosof} 2 z ^ {3} - 3 z ^ {2} - 3 z + 2,
$$

which each have stabilizer $\mathbb { Z } / 2$ and correspond to the vertices of a square; and the points 

$$
\{\rho , \overline {{\rho}} \} = \{1 / 2 \pm \sqrt {- 3} / 2 \} = \mathrm{zerosof} z ^ {2} - z + 1,
$$

which have stabilizer $\mathbb { Z } / 3$ and correspond to the vertices of a tetrahedron. 

The degree 6 rational map 

$$
F (z) = \frac {4}{2 7} \frac {(z ^ {2} - z + 1) ^ {3}}{z ^ {2} (1 - z) ^ {2}}
$$

is invariant under $S _ { 3 } .$ , and gives a natural bijection 

$$
F: (\widehat {\mathbb {C}} - \{0, 1, \infty \}) / S _ {3} \cong \mathbb {C}
$$

satisfying 

$$
F (0, 1, \infty) = \infty , F (\rho , \overline {{\rho}}) = 0, \quad \text { and } \quad F (- 1, 1 / 2, 2) = 1.
$$

(The last fact explains the $4 / 2 7 . )$ We should really think of the image as $\mathcal { M } _ { 0 , 4 }$ and in particular remember the orbifold structure: $\mathbb { Z } / 2$ at $F = 1$ and $\mathbb { Z } / 3$ at $F = 0$ 

The modular function. We now define a map $J : { \mathcal { M } } _ { 1 } \to { \mathcal { M } } _ { 0 , 4 }$ by associating to any complex torus, the four critical values of the Weierstrass ℘-function. (Note: any degree two map $f : X = \mathbb { C } / \Lambda \to { \widehat { \mathbb { C } } }$ is equivalent, up to automorphisms of domain and range, to the Weierstrass $\wp$ function, so the associated point in $\mathcal { M } _ { 0 , 4 }$ is canonically determined by $X . )$ 

More concretely, given $\tau \in \mathbb { H }$ we define the half-integral points $( c _ { 1 } , c _ { 2 } , c _ { 3 } ) =$ $( 1 / 2 , \tau / 2 , ( 1 + \tau ) / 2 )$ and the corresponding critical values by $e _ { i } = \wp ( c _ { i } )$ Then their cross-ratio (together with the critical value at infinity) is given by: 

$$
\lambda (\tau) = \frac {e _ {3} - e _ {2}}{e _ {1} - e _ {2}}.
$$

For example, we have seen that if $\tau = i y \in i \mathbb { R } _ { + }$ then $e _ { 2 } < e _ { 3 } < e _ { 1 }$ , so $\lambda ( i y ) \in ( 0 , 1 )$ ; moreover $e _ { 3 } = 0$ and $e _ { 2 } = - e _ { 1 }$ for $\tau = i$ , and thus $\lambda ( i ) = 1 / 2$ The value of $\lambda ( \tau )$ depends only on the ordering of $E ( 2 ) ^ { * }$ , the three nontrivial points of order two on $E$ . Now $\mathrm { S L _ { 2 } ( \mathbb { Z } ) } = \mathrm { A u t } ( \Lambda )$ acts on $E ( 2 ) \cong$ $( \mathbb { Z } / 2 ) ^ { 2 }$ through the natural quotient 

$$
0 \to \Gamma (2) \to \mathrm{SL} _ {2} (\mathbb {Z}) \to \mathrm{SL} _ {2} (\mathbb {Z} / 2) \to 0.
$$

In particular, λ is invariant under the subgroup Γ(2) of matrices equivalent to the identity modulo two. 

Now any elliptic element in $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ has trace −1, 0 or 1, while the trace of any element in Γ(2) must be even. Moreover, trace zero cannot arise: if $g = \left( \begin{array} { c c } { { a } } & { { b } } \\ { { c } } & { { - a } } \end{array} \right) \in \Gamma ( 2 )$ then $- a ^ { 2 } - b c = 1$ implies $- a ^ { 2 } = 1$ mod 4 which is impossible. 

By assembling 6 copies of the fundamental domain for $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ (some cut into two pieces), one can then show: 

Theorem 5.29 The group $\Gamma ( 2 )$ is torsion-free, with fundamental domain the ideal quadrilateral with vertices $\{ \infty , - 1 , 0 , 1 \}$ 

We may now state the main result relating lattices and cross-ratios. 

Theorem 5.30 The natural map 

$$
\lambda : \widetilde {\mathcal {M}} _ {1} = \mathbb {H} / \Gamma (2) \to \widetilde {\mathcal {M}} _ {0, 4} = \widehat {\mathbb {C}} - \{0, 1, \infty \}
$$

sending a torus to the cross-ratio of the critical values $o f \wp$ is a holomorphic bijection, respecting the action of $S _ { 3 }$ . 

Proof. We first check that λ is injective. $\mathrm { I f } ~ z ~ = ~ \lambda ( \tau _ { 1 } ) ~ = ~ \lambda ( \tau _ { 2 } )$ , then the corresponding complex tori $E _ { 1 } , \ E _ { 2 }$ both admit degree two maps to $\widehat { \mathbb { C } }$ branched over $( 0 , 1 , \infty , z )$ . Lifting one map composed with the inverse of the other gives an isomorphism $E _ { 1 } \to E _ { 2 }$ , and hence $\tau _ { 1 } \in \mathrm { S L } _ { 2 } ( \mathbb { Z } ) \cdot \tau _ { 2 }$ 

We have also seen that there exists a continuous map $\mu : \mathcal { M } _ { 0 , 4 } \to \mathcal { M } _ { 1 }$ which satisfies $\mu ( \lambda ( \tau ) ) = [ \tau ] ;$ it sends z to the lattice spanned by integrals of the form $d w / ( w ( w - 1 ) ( w - z ) )$ . The existence of this map shows the image of λ is closed. It follows that λ is a bijection. ■ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/195cb9548969a28a5b20ccb2dbab0b8b2c3185a8af3c00c1564a5892676d57bf.jpg)



Figure 12. Tiling for Γ(2).


As we have seen, $\mathrm { i f } \ \tau \in i \mathbb { R }$ then $e _ { 1 } , e _ { 2 } , e _ { 3 } \in \mathbb { R }$ . This shows: 

Theorem 5.31 The function λ is real on the orbit of the imaginary axis under $\mathrm { S L _ { 2 } ( Z ) }$ ). 

This orbit gives the edges of a tiling of H by ideal triangles; see Figure 12. 

Corollary 5.32 The map λ gives an explicit Riemann map from the ideal triangle spanned by 0, 1 and ∞ to H, fixing these three points. 

Thus $S \lambda ^ { - 1 }$ is given by the quadratic diferential $Q ( 0 , 0 , 0 )$ discussed earlier, and $\lambda ^ { - 1 }$ itself can be given as a ratio of solutions to a linear diferential equation of order two. 

Picard’s theorem revisited. This gives the one line proof of the Little Picard Theorem: ‘consider $\lambda ^ { - 1 } \circ f : \mathbb { C } \to \mathbb { H } .$ 

The question recently arose in conversation whether a dissertation of 2 lines could deserve and get a Fellowship... in mathematics the answer is yes.... 

(Theorem.) An integral function never 0 or 1 is a constant. $( P r o o f . ) \exp \{ i \Omega ( f ( z ) ) \}$ is a bounded integral function. 

...But I can imagine a referee’s report: ‘Exceedingly striking and a most original idea. But, brilliant as it undoubtedly is, it seems more odd than important; an isolated result, unrelated to anything else, and not likely to lead anywhere.’ 

—J. E. Littlewood. 

Cf. [Bol, p.39–40]: Here Ω is our $\lambda ^ { - 1 }$ 

The J-function. To remove the ambiguity of ordering, we now define 

$$
J (\tau) = F (\lambda (\tau)) = \frac {4}{2 7} \frac {(\lambda^ {2} - \lambda + 1) ^ {3}}{\lambda^ {2} (1 - \lambda) ^ {2}}.
$$

The S<sub>3</sub>-equivariance of λ then implies: 

Theorem 5.33 The map 

$$
J: \mathcal {M} _ {1} = \mathbb {H} / \mathrm{SL} _ {2} (\mathbb {Z}) \to \mathcal {M} _ {0, 4} = (\widehat {\mathbb {C}} - \{0, 1, \infty \}) / S _ {3}
$$

is a bijection, and a isomorphism of orbifolds. 

Forgetting the orbifold structure, we get an isomorphism $J : { \mathcal { M } } _ { 1 } \cong$ C. In other words, $J ( \tau )$ is a complex number which depends only on the isomorphism class of $E = \mathbb { C } / ( \mathbb { Z } \oplus \mathbb { Z } \tau )$ ; we have $J ( \tau _ { 1 } ) = J ( \tau _ { 2 } )$ if $E _ { 1 } \cong E _ { 2 } ;$ and every complex number arises as $J ( \tau )$ for some τ. 

Classical proof. Here is the classical argument that J is a bijection. The value of $J ( \tau )$ determines a quadruple $B \subset { \widehat { \mathbb { C } } }$ which in turn determines a unique Riemann surface $X  { \widehat { \mathbb { C } } }$ of degree two, branched over B, with $X \cong \mathbb { C } / \mathbb { Z } \oplus \tau \mathbb { Z }$ . Thus $J ( \tau _ { 1 } ) = J ( \tau _ { 2 } )$ if the corresponding complex tori are isomorphic if $\tau _ { 1 } = g ( \tau _ { 2 } )$ for some $g \in \mathrm { S L } _ { 2 } ( \mathbb { Z } )$ . Thus J is injective. 

To see it is surjective, we first observe that $J ( \tau + 1 ) = J ( \tau )$ . Now if Im $\tau = y  \infty$ , then on the region | Im $z | < y / 2$ we have 

$$
\wp (z) = \frac {1}{z ^ {2}} + \sum^ {\prime} \frac {1}{(z - n) ^ {2}} - \frac {1}{n ^ {2}} + \epsilon (z) = \frac {\pi^ {2}}{\sin^ {2} (\pi z)} + C + \epsilon (z),
$$

where $\epsilon ( z ) \to 0$ as $y  \infty .$ . (In fact we have 

$$
\epsilon (z) = \sum_ {n} ^ {\prime} \frac {\pi^ {2}}{\sin^ {2} (\pi (z + n \tau))} = O (e ^ {- \pi y}).
$$

We really only need that it tends to zero; and we will not need the exact value of the constant $C = - \pi ^ { 2 } / 3 )$ 

Since sin(z) grows rapidly as | Im z| grows, we have 

$$
(e _ {1}, e _ {2}, e _ {3}) = (\pi^ {2} + C, C, C) + O (\epsilon)
$$

and thus $\lambda ( \tau ) = ( e _ { 3 } - e _ { 2 } ) / ( e _ { 1 } - e _ { 2 } ) \to 0$ and hence $J ( \tau )  \infty$ 

Thus J is a proper open map, which implies it is surjective (its image is open and closed). 

## 5.4 Modular forms

In this section we will find an explicit formula for $J ( \tau )$ , and give a complete analysis of the holomorphic forms and functions on H (with controlled growth) that are invariant under $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ 

Modular forms: analytic perspective. A holomorphic function $f :$ H $ \mathbb { C }$ is said to be a modular form of weight 2k for $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ if it has the following properties: 

1. $\begin{array} { r l } { f ( \tau + 1 ) = f ( \tau ) ; } \end{array}$ 

2. $f ( - 1 / \tau ) = \tau ^ { 2 k } f ( \tau )$ ; and 

3. $\operatorname* { s u p } _ { \operatorname { I m } \tau > 1 } | f ( \tau ) | < \infty .$ 

The vector space of all such forms will be denoted by $M _ { k }$ . The product forms of weight 2k and 2` has weight $2 ( k + \ell )$ , so $\oplus M _ { k }$ forms a graded ring. 

The first two properties imply that 

$$
f (g (\tau)) = (c \tau + d) ^ {2 k} f (\tau)
$$

for all $g = { \left( \begin{array} { l } { a } \end{array} \right) } \in \operatorname { S L } _ { 2 } ( \mathbb { Z } )$ . The first and third properties imply that we can write 

$$
f (\tau) = \sum_ {0} ^ {\infty} a _ {n} q ^ {n},
$$

where $q = \exp ( 2 \pi i \tau )$ . In other words, $f ( \tau )$ descends to a holomorphic function on $\Delta ^ { * } = \mathbb { H } / \mathbb { Z }$ with a removable singularity at $q = 0$ . In particular, $f ( \tau ) \to a _ { 0 }$ as Im $\tau  \infty$ . One sometimes writes $f ( i \infty ) = a _ { 0 }$ 

If $f ( i \infty ) = 0$ , one says that $f ( \tau )$ is cusp form. The cusp forms (Spitzenformen) give a natural subspace $S _ { k } \subset M _ { k }$ 

Examples. 

1. Any holomorphic invariant $F ( \Lambda )$ of lattices that is homogeneous of degree −2k and satisfies the right growth conditions defines a modular form of weight 2k. That is, if $F ( t \Lambda ) = t ^ { - 2 k } \Lambda$ , then the function 

$$
f (\tau) = F (\mathbb {Z} \oplus \tau \mathbb {Z})
$$

satisfies $f ( \tau + 1 ) = f ( \tau )$ and 

$$
f (- 1 / \tau) = F (\mathbb {Z} \oplus \tau^ {- 1} \mathbb {Z}) = F (\tau^ {- 1} (\mathbb {Z} \oplus \tau \mathbb {Z}) = \tau^ {2 k} f (\tau).
$$

2. In particular, for $k \geq 2$ the Eisenstein series 

$$
G _ {k} (\tau) = \sum^ {\prime} (n + m \tau) ^ {- 2 k}
$$

are modular forms of weight 2k. Evidentally $G _ { k }$ converges to $2 \zeta ( 2 k )$ as Im $\tau  \infty$ , so these are holomorphic at infinity but not cusp forms. 

3. Similarly for the normalized functions $g _ { 2 } = 6 0 G _ { 2 } , g _ { 3 } = 1 4 0 G _ { 3 }$ 

Modular forms: algebraic perspective. If we associate to $f ( \tau )$ the form 

$$
\omega = f (\tau) d \tau^ {k},
$$

then the first two conditions above just say that $g ^ { * } \omega = \omega$ for all $g \in \mathrm { S L } _ { 2 } ( \mathbb { Z } )$ (Recall that $g ^ { \prime } ( z ) = ( c z + d ) ^ { - 2 } . )$ Since $d z = ( 2 \pi i ) ^ { - 1 } d q / q$ , the third condition says that $\omega$ descends to a form 

$$
\omega = (2 \pi i) ^ {- k} f (q) \left(\frac {d q}{q}\right) ^ {k}
$$

on $\Delta ^ { * } = \mathbb { H } / \Gamma$ with at worst a pole of order k at $q = 0$ 

Thus ω also descends to an S<sub>3</sub>-invariant holomorphic k-form on 

$$
\widetilde {\mathcal {M}} _ {0, 4} = \widehat {\mathbb {C}} - \{0, 1, \infty \} = \mathbb {H} / \Gamma (2)
$$

with poles of order $\leq k$ at 0, 1 and $\infty$ . The converse is also true. This shows: 

Theorem 5.34 The space $M _ { k }$ is naturally isomorphic to the space of $S _ { 3 ^ { - } }$ invariant rational forms $\omega ( z ) d z ^ { k }$ on $\widehat { \mathbb { C } }$ with poles of order $\leq k$ at 0, 1, ∞ and no other poles. 

This provides a purely algebraic perspective on the initially transcendental– looking theory of automorphic forms. 

We now wish to find all the rational holomorphic k-forms $\omega \in M _ { k }$ . Here are 2 key properties of any nonzero $\omega \in M _ { k }$ : 

(i) The zeros $Z ( \omega )$ are invariant under $S _ { 3 }$ and satisfy $| Z ( \omega ) | \le k$ 8 when counted with multiplicity, and determine ω up to constant multiple. 

(ii) The poles of ω at 0, 1, ∞ are all of the same order, which can be $k , k - 2 , k - 4$ , etc. We have $\omega \in S _ { k }$ if the order of pole is $k - 2$ or less. 

Part (i) comes from the fact that $\omega$ has at most 3k poles, hence at most $3 k - 2 k = k$ zeros. The parity constraint in (ii) comes from the fact that $g ( z ) = 1 - z$ leaves ω invariant, and $g ^ { \prime } ( \infty ) = - 1$ 

1. We have $M _ { 0 } = \mathbb { C } ;$ it consists of the constant functions. 

2. We have dim $M _ { 1 } = 0 ;$ ; the group $S _ { 3 }$ has no fixed point, so there is no candidate for $Z ( \omega )$ 

3. We have dim $M _ { 2 } = 1$ . The only possibility is $Z ( \omega ) = \{ \rho , \overline { { \rho } } \}$ ; thus the quadratic diferential 

$$
F _ {2} = \frac {(z ^ {2} - z + 1) d z ^ {2}}{z ^ {2} (z - 1) ^ {2}}
$$

spans $M _ { 2 }$ . (We have met this diferential before in the study of Schwarz triangle functions.) 

4. Similarly, dim $M _ { 3 } = 1$ ; it is spanned by the cubic diferential 

$$
F _ {3} = \frac {(z - 2) (z - 1 / 2) (z + 1) d z ^ {3}}{z ^ {3} (z - 1) ^ {3}},
$$

which has zeros at $- 1 , 1 / 2 , \cdot$ 2. 

5. The products $F _ { 2 } ^ { 2 }$ and $F _ { 3 } F _ { 2 }$ span $M _ { 4 }$ and $M _ { 5 }$ . This is because $S _ { 3 }$ has unique invariant sets with $| Z | = 4$ and 5. 

6. We have dim $M _ { 6 } = 2 \colon$ ; it is spanned by $F _ { 2 } ^ { 3 }$ and $F _ { 3 } ^ { 2 }$ . These two forms are linearly independent because they have diferent zero sets. 

7. The discriminant 

$$
D _ {6} = \frac {4}{2 7} (F _ {2} ^ {3} - F _ {3} ^ {2}) = \frac {d z ^ {6}}{z ^ {4} (z - 1) ^ {4}}
$$

is the first nontrivial cusp form; it has poles of order 4 at $( 0 , 1 , \infty )$ and no zeros. It spans $S _ { 6 }$ 

8. Ratios of forms of the same weight give all $S _ { 3 } .$ -invariant rational functions. Indeed, as we have seen, an isomorphism ${ \widehat { \mathbb { C } } } / S _ { 3 } \cong { \widehat { \mathbb { C } } }$ sending $( \infty , \rho , 2 )$ to $( \infty , 0 , 1 )$ ,is given by 

$$
F (z) = \frac {F _ {2} ^ {3} (z)}{F _ {2} (z) ^ {3} - F _ {3} (z) ^ {2}} = \frac {4}{2 7} \frac {(z ^ {2} - z + 1) ^ {3}}{z ^ {2} (z - 1) ^ {2}}.
$$

More generally, any $S _ { 3 } – i n v a r i a n t$ rational function of degree d can be expressed as a ratio of modular forms of degree d. 

9. If desired, we can regard $F _ { 2 }$ and $F _ { 3 }$ as forms on ${ \widehat { \mathbb { C } } } / S _ { 3 }$ by substituting $w = J ( z )$ . They then come: 

$$
F _ {2} = \frac {d w ^ {2}}{4 w (w - 1)} \quad \mathrm{and} \quad F _ {3} = \frac {d w ^ {3}}{8 w ^ {2} (w - 1)}.
$$

We also find $D _ { 6 } = ( 1 / 4 3 2 ) ( w ^ { - 4 } ( w - 1 ) ^ { - 3 } ) d w ^ { 6 }$ 

Cusp forms. We let $S _ { k } \subset M _ { k }$ denote the space of cusp forms with poles of order $\leq k - 2$ at $0 , 1 , \infty$ 

Theorem 5.35 The map ω $\mapsto D _ { 6 } \omega$ gives an isomorphism from $M _ { k }$ to $S _ { k + 6 }$ 

Proof. Any $F \in M _ { k }$ has poles of order $\leq k .$ so $F D _ { 6 }$ has poles of order $\leq k + 4$ and hence lies in $S _ { k + 6 }$ . Conversely, if $G \in S _ { k + 6 }$ then $F = G / D _ { 6 }$ has poles of order at most k at $0 , 1 , \infty$ , and it is otherwise holomorphic since $D _ { 6 }$ has no zeros. ■ 

Every space $M _ { k } , k \ge 2$ contains a form of the type $F _ { 2 } ^ { i } F _ { 3 } ^ { j }$ which is not a cusp form; thus $M _ { k } \cong \mathbb { C } \oplus S _ { k }$ . By inspection, dim $S _ { k } = 0$ for $k \leq 5$ . On the other hand, any cusp form is divisible by $D _ { 6 }$ . This shows: 

Corollary 5.36 We have dim $M _ { 6 n + 1 } = n$ , and dim $M _ { 6 n + i } = n + 1$ for $i = 0 , 2 , 3 , 4 , 5$ 

Corollary 5.37 The forms $F _ { 2 }$ and $F _ { 3 }$ generate the ring $M = \oplus M _ { k }$ 

Corollary 5.38 The forms $F _ { 2 } ^ { i } F _ { 3 } ^ { j }$ with $2 i + 3 j = k$ form a basis for $M _ { k }$ 

Proof. By the preceding Corollary these forms span $M _ { k }$ , and the number of them agrees with dim $M _ { k }$ as computed above. ■ 

Corollary 5.39 The ring of modular forms M is isomorphic to the polynomial ring $\mathbb { C } [ F _ { 2 } , F _ { 3 } ]$ 

Proof. The preceding results shows the natural map from the graded ring $\mathbb { C } [ F _ { 2 } , F _ { 3 } ]$ to M is bijective on each graded piece. ■ 

We have already seen that, under the isomorphism $\mathcal { M } _ { 1 } \cong \mathcal { M } _ { 0 , 4 }$ , an analytic modular form is the same as an algebraic modular form. Thus we also have: 

Corollary 5.40 The ring of modular forms is isomorphic to $\mathbb { C } [ g _ { 2 } , g _ { 3 } ]$ 

Corollary 5.41 For every $k \geq 2$ , the quantity $\sum ^ { \prime } \lambda ^ { - 2 k }$ can be expressed as a polynomial in $\sum ^ { \prime } \lambda ^ { - 4 }$ and $\sum ^ { \prime } \lambda ^ { - 6 }$ 

Values of $\mathbf { \nabla } _ { \mathbf { \boldsymbol { g } } _ { 2 } }$ and ${ \bf _ { 9 3 } }$ . We now note that for $\tau = i .$ the zeros of $4 \wp ^ { 3 } - g _ { 2 } \wp - g _ { 3 }$ must look like $( - 1 , 0 , 1 )$ and thus $g _ { 3 } ( i ) = 0$ . Similarly for $\tau = \rho$ the zeros are arrayed like the cube roots of unity and hence $g _ { 3 } ( \rho ) = 0$ 

To determine the values at infinity, we observe that as $\tau \to \infty$ we have 

$$
G _ {2} (\tau) \rightarrow 2 \zeta (4) = \pi^ {4} / 4 5
$$

and 

$$
G _ {3} (\tau) \rightarrow 2 \zeta (6) = 4 \pi^ {6} / 9 4 5.
$$

This gives the values $g _ { 2 } ( \infty ) = 6 0 G _ { 2 } ( \infty ) = ( 4 / 3 ) \pi ^ { 4 }$ and $g _ { 3 } ( \infty ) = 1 4 0 G _ { 3 } ( \infty ) =$ $( 8 / 2 7 ) \pi ^ { 6 }$ , and thus 

$$
(g _ {2} ^ {3} / g _ {3} ^ {2}) (i \infty) = 2 7.
$$

The cusp form $\pmb { \Delta }$ and the modular function J. By the preceding calculation, the discriminant 

$$
\Delta (\tau) = g _ {2} ^ {3} (\tau) - 2 7 g _ {3} (\tau) ^ {2}
$$

is a cusp form of weight 12. We have seen such a form is unique up to a scalar multiple, and is nonvanishing everywhere except for a simple zero at infinity. This form has a natural meaning: up to a multiple, it is the discriminant of the cubic polynomial $4 x ^ { 3 } - g _ { 2 } x - g _ { 3 }$ . As we have seen, this polynomial has distinct roots whenever $g _ { 2 }$ and $g _ { 3 }$ come from a lattice; this explains why $\Delta ( \tau )$ has no zeros in H. 

Theorem 5.42 We have $J ( \tau ) = g _ { 2 } ^ { 3 } ( \tau ) / \Delta ( \tau )$ 

Proof. First note that this is a ratio of forms of weight 12 and hence a modular function, i.e. it is invariant under $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ . Since $g _ { 2 } ( \infty ) \neq 0$ , it has a simple pole at infinity, and thus has degree one on $\mathcal { M } _ { 1 }$ . We also have $J ( \rho ) = 0$ since $g _ { 2 } ( \rho ) = 0$ , and $J ( i ) = 1$ since $g _ { 3 } ( i ) = 0$ ■ 

Remarks. One can use residues to determine the exact relationship between $F _ { 2 }$ and $g _ { 2 }$ . Namely, $F _ { 2 } \sim ( 1 / 4 ) d w ^ { 2 } / w ^ { 2 }$ , while for $q = \exp ( 2 \pi i \tau )$ we have $d q = 2 \pi i q d \tau$ , and hence 

$$
g _ {2} = 6 0 G _ {2} (\tau) d \tau^ {2} \sim \frac {4 \pi^ {4}}{3} \frac {d q ^ {2}}{(2 \pi i q) ^ {2}} = - \frac {\pi^ {2}}{3} \frac {d q ^ {2}}{q ^ {2}}.
$$

Thus $g _ { 2 } = - ( 4 \pi ^ { 2 } / 3 ) F _ { 2 }$ . One can similarly calculate $g _ { 3 } / F _ { 3 }$ 

If we let $j ( \tau ) = 1 7 2 8 J ( \tau )$ , then 

$$
j (\tau) = \frac {1}{q} + 7 4 4 + \sum_ {1} ^ {\infty} a _ {n} q ^ {n}
$$

with $a _ { n } \in \mathbb { Z }$ 

Direct approach to $\pmb { J } ( \lambda )$ . It is also easy to give a direct proof of the formula 

$$
J (\lambda) = \frac {4}{2 7} \frac {\lambda^ {2} - \lambda + 1}{(\lambda (1 - \lambda)) ^ {2}} = \frac {g _ {2} ^ {3}}{g _ {2} ^ {3} - 2 7 g _ {3} ^ {2}}.
$$

The first equality above is a definition. For the second, suppose the crossratio of the roots of the polynomial 

$$
Q (z) = 4 z ^ {3} - g _ {2} z - g _ {3},
$$

suitably ordered, is λ. Then up to scaling, the roots are $( 0 , 1 , \lambda ) - c ,$ where $c = ( 1 + \lambda ) / 3$ . But $J ( \lambda )$ is scale–invariant, so it sufices to compute the coeficients of 

$$
Q (z) = 4 (z + c) (z - 1 + c) (z - \lambda + c).
$$

This gives: 

$$
g _ {2} = (4 / 3) (\lambda^ {2} - \lambda + 1) \quad \text { and } \quad g _ {3} = (4 / 2 7) (\lambda - 2) (\lambda + 1) (2 \lambda - 1),
$$

and substitution gives the equation above. 

Connections with additive and multiplicative number theory. Incredibly, we have 

$$
\Delta (q) = (2 \pi i) ^ {1 2} q \prod_ {1} ^ {\infty} (1 - q ^ {n}) ^ {2 4}.
$$

This gives a close connection between the theory of modular forms and the partition function $p ( n )$ , since 

$$
\prod (1 - q ^ {n}) ^ {- 1} = \sum p (n) q ^ {n}.
$$

The coeficients power series for $G _ { k } ( \tau )$ involves the function $\sigma _ { k } ( n ) =$ $\textstyle \sum _ { d \mid n } d ^ { k }$ 

The Riemann function $\zeta ( s )$ arises as the Mellin transform of a theta function, and then modularity translates into the functional equation. 

## 5.5 Exercises.

1. Let $\Lambda \subset \mathbb { R } ^ { n }$ be a discrete group. Prove that $\Lambda \cong \mathbb { Z } ^ { a }$ for some $a \leq n$ and $a = n$ if and only if $\mathbb { R } ^ { n } / \Lambda$ is compact. 

2. Let $\Lambda \subset \mathbb { R } ^ { n }$ be a lattice, i.e. a discrete subgroup isomorphic to $\mathbb { Z } ^ { n }$ Choose a sequence of vectors $a _ { 1 } , a _ { 2 } , \dots , a _ { n } \ \in \ \Lambda$ such that $a _ { 1 }$ is a shortest nonzero vector, and $( \mathrm { f o r } \ i \ > \ 1 ) \ a _ { i }$ is a shortest vector linearly independent from $( a _ { 1 } , a _ { 2 } , \dotsc , a _ { i - 1 } )$ 

Is it always the case then that $\Lambda = \mathbb { Z } a _ { 1 } \oplus \cdot \cdot \cdot \oplus \mathbb { Z } a _ { n } ?$ 

3. Let $\Lambda \subset \mathbb { C }$ be a lattice, let $X = \mathbb { C } / \Lambda$ and let End $\operatorname { \mathrm { . } } ( \Lambda ) = \{ \alpha \in \mathbb { C } : \alpha \Lambda \subset$ $\Lambda \}$ . Show that for each $\alpha \in \operatorname { E n d } ( \Lambda )$ , the formula $[ f ( z ) ] = [ \alpha z ]$ defines an analytic covering map $f : X \to X$ of degree $| \alpha | ^ { 2 }$ For what values of $\alpha \in \mathbb { C }$ does there exist a lattice with $\alpha \in \operatorname { E n d } ( \Lambda ) ?$ Conclude that End $( \mathbb { Z } \oplus \mathbb { Z } \tau ) = \mathbb { Z }$ for almost all values of $\tau .$ . 

4. Where are the zeros of the ℘-function for the lattice $\mathbb { Z } \oplus \mathbb { Z } i ?$ For the lattice $\mathbb { Z } \oplus \mathbb { Z } \omega \mathbb { ? }$ (Here $\omega = ( 1 + { \sqrt { - 3 } } ) / 2 . )$ 

5. Let $\omega = \exp ( 2 \pi i / 3 )$ , and let $\Lambda = \mathbb { Z } \oplus \mathbb { Z } i$ and $L = \mathbb { Z } \oplus \mathbb { Z } \omega$ . Prove that ${ et { } { ' } \sum } _ { \Lambda } ^ { \prime } \lambda ^ { - 6 } = { et { } { ' } \sum } _ { L } ^ { \prime } \lambda ^ { - 4 } = 0$ 

6. Prove that there exists a pair of nonconstant meromorphic functions on $\mathbb { C }$ such that $f ( z ) ^ { 3 } + g ( z ) ^ { 3 } = 1$ . (Hint: show the equation $x ^ { 3 } + y ^ { 3 } = 1$ defines the same elliptic curve in $\mathbb { P } ^ { 2 }$ as $y ^ { 2 } = 4 x ^ { 3 } - 1 . )$ 

7. State and prove a ‘double angle’ formula for the Weierstrass ℘-function. That is, find a rational function $f ( z )$ (that may depend on $\left( g _ { 2 } , g _ { 3 } \right) )$ ) such that $\wp ( 2 z ) = f ( \wp ( z ) )$ . 

8. (Continuation.) Let $X = \mathbb { C } / \Lambda$ be a complex torus, and define a map $F : X  X$ by $[ F ( z ) ] = [ 2 z ]$ . Show that F has a dense orbit on $X$ i.e. that there exists a $p \in X$ such that $\overline { { \{ F ^ { n } ( p ) : n > 0 \} } } = X$ , where $F ^ { n } ( p ) = F ( F ( \cdot \cdot \cdot F ( p ) ) )$ . 

Then prove the rational function $f ( z )$ of the double-angle formula has a dense orbit on $\widehat { \mathbb { C } }$ 

9. Suppose $\sum ^ { \prime } \lambda ^ { - 4 }$ and $\sum ^ { \prime } \lambda ^ { - 6 }$ are the same for two lattices $\Lambda _ { 1 } , \Lambda _ { 2 } \subset$ C. Does it follow that $\Lambda _ { 1 } = \Lambda _ { 2 } ?$ 

10. Suppose $( x , y ) = ( \wp ( z ) , \wp ^ { \prime } ( z ) )$ satisfies $y ^ { 2 } = 4 x ^ { 3 } + a x + b$ with $a , b \in \mathbb { R }$ 2 and the polynomial $4 x ^ { 3 } + a x + b = 0$ has only one real root. What can you say about the shape of the lattice $\Lambda$ used to define $\wp ( z ) ?$ 

11. Let $T \subset \mathbb { C }$ be the region bounded by the triangle with vertices $( 0 , 1 , 1 +$ $i )$ . Give an explicit formula for a conformal mapping $f : T $ H in terms of the Weierstass ℘-function for a suitable lattice. 

12. Let $\Lambda = \mathbb { Z } \lambda _ { 1 } \oplus \mathbb { Z } \lambda _ { 2 }$ be a lattice in $\mathbb { C } .$ , with associated Weierstrass ℘-function $\wp ( z )$ . Let 

$$
\sigma (z) = z \prod_ {\Lambda} ^ {\prime} (1 - z / \lambda) \exp (z / \lambda + (1 / 2) (z / \lambda) ^ {2})\tag{5.1}
$$

be the canonical product with zeros at the points of $\Lambda$ . 

Prove there is a unique odd meromorphic function $\zeta ( z )$ on $\mathbb { C }$ such that $\zeta ^ { \prime } ( z ) = - \wp ( z )$ , and relate $\zeta ( z )$ to $\sigma ( z )$ 

13. (Continuation.) Show that $\zeta ( z + \lambda _ { i } ) = \zeta ( z ) + \eta _ { i }$ for suitable $\eta _ { i } \in \mathbb { C }$ Using the residue theorem, show these ‘dual periods’ satisfy 

$$
\det \left( \begin{array}{c c} \eta_ {1} & \eta_ {2} \\ \lambda_ {1} & \lambda_ {2} \end{array} \right) = 2 \pi i.
$$

14. (Continuation.) The canonical product satisfies $\sigma ( z + \lambda _ { i } ) = \exp ( a _ { i } +$ $b _ { i } z ) \sigma ( z )$ . Express $a _ { i }$ and $b _ { i }$ in terms of $\lambda _ { i }$ and $\eta _ { i }$ . 

15. Let $[ z _ { i } ]$ be a finite sequence of distinct points in $E = \mathbb { C } / \Lambda$ . Let 

$$
F _ {i} (z) = \sum_ {j = N _ {i}} ^ {1} a _ {i, j} (z - z _ {i}) ^ {- j}
$$

be a Laurent tail centered at $z _ { i } \in \mathbb { C }$ . Prove there exists a meromorphic function $f : E \to { \widehat { \mathbb { C } } }$ with poles at $z _ { i }$ and these Laurent tails if and only if $\textstyle \sum _ { i } a _ { i , 1 } = 0$ . (Hint: use the residue theorem in one direction, and translates of the function $\zeta ( z ) = { \textstyle { \frac { 1 } { z } } } + \sum _ { \Lambda } ^ { \prime } { \frac { 1 } { z - \lambda } } + { \frac { 1 } { \lambda } }$ in the other.) 

16. Prove that $\wp ^ { \prime } ( z ) = - \sigma ( 2 z ) / \sigma ( z ) ^ { 4 }$ , where $\sigma ( z )$ is defined by (5.1). 

17. Prove that $J ( z ) = g _ { 2 } ( z ) ^ { 3 } / ( g _ { 2 } ( z ) ^ { 3 } - 2 7 g _ { 3 } ( z ) ^ { 2 } )$ . (Recall 

$$
J (z) = \frac {4}{2 7} \frac {(\lambda^ {2} - \lambda + 1) ^ {3}}{\lambda^ {2} (1 - \lambda) ^ {2}},
$$

and $\lambda ( z )$ is the cross-ratio of the roots of the cubic equation $4 x ^ { 3 } -$ $g _ { 2 } ( z ) x - g _ { 3 } ( z ) = 0$ , together with ∞.) 

18. For any $\lambda \neq 0 , 1 .$ , ∞ let $S _ { \lambda } = \widehat { \mathbb { C } } - \{ 0 , 1 , \infty , \lambda \}$ . Let $\operatorname { A u t } ( S _ { \lambda } )$ be the group of holomorphic bijections $f : S _ { \lambda }  S _ { \lambda }$ 

(a) Prove that every $f \in \operatorname { A u t } ( S _ { \lambda } )$ is a M¨obius transformation. 

(b) Prove that for all $\lambda , \operatorname { A u t } ( S _ { \lambda } )$ contains a subgroup isomorphic to $\mathbb { Z } / 2 \times \mathbb { Z } / 2$ . How does this group permute the points $\{ 0 , 1 , \infty , \lambda \} \stackrel { \gamma } { \Sigma }$ 

(c) Find all values of λ such that $\vert \operatorname { A u t } ( S _ { \lambda } ) \vert > 4$ and identify the group in each case. 

19. Let $\rho ( z ) \left| d z \right|$ be the hyperbolic metric on $X = \widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ ; that ${ \mathrm { i s } } ,$ the unique metric such that $\lambda : \mathbb { H } \to X$ is a local isometry. Show there are constants $A , B > 0$ such that for small values of $z ,$ 

$$
\frac {A}{| z \log | z | |} \leq \rho (z) \leq \frac {B}{| z \log | z | |}.
$$

(Hint. Recall $| d z | / | z \log | z | |$ is the hyperbolic metric on $\Delta ^ { * } - \Delta - \{ 0 \}$ Using the fact that $\lambda ( z + 2 ) = \lambda ( z )$ , write $\lambda ( z ) = f ( \exp ( \pi i z ) )$ where $f : \Delta ^ { * } \to X$ is a covering map. Observe that $f ( 0 ) = 0$ and $f ^ { \prime } ( 0 ) \neq 0$ to complete the proof.) 

20. Let L be length in the hyperbolic metric of the closed geodesic $\gamma$ on $X = \widehat { \mathbb { C } } - \{ 0 , 1 , \infty \}$ that makes a figure 8 around 0 and 1. Show that $L = \log ( 1 7 + 1 2 { \sqrt { 2 } } )$ . (Hint: show that $\gamma$ corresponds to a matrix of trace 6 in $\pi _ { 1 } ( X ) \cong \Gamma ( 2 ) . ,$ 0 

21. Recall for any lattice we defined $G _ { n } ( \Lambda ) = \sum ^ { \prime } \lambda ^ { - 2 n }$ . It can be shown (using the fact that there is a unique modular form of weight 8) that there is a universal constant A such that $G _ { 2 } ( \Lambda ) ^ { 2 } = A G _ { 4 } ( \Lambda )$ for all Λ. What is the value of A? (Hint: $\sum ^ { \prime } 1 / n ^ { 8 } = \pi ^ { 8 } / 4 7 2 5 . )$ 

22. What are the orbits of $\operatorname { S L _ { 2 } } ( \mathbb { Z } )$ acting on $\mathbb { Q } \cup \{ \infty \} \subset \partial \mathbb { H } ?$ What are the orbits of Γ(2)? 

23. For $k \geq 0 ,$ , let $M _ { k }$ denote the space of rational forms $f ( z ) d z ^ { k }$ on $\widehat { \mathbb { C } }$ with poles of order at most k at 0, 1, ∞ and no other poles. (i) Determine dim $M _ { k }$ and give a basis for this space. (ii) Give a finite set of generators for ⊕ $M _ { k }$ as a graded ring. (This is the ring of modular functions for $\Gamma ( 2 ) . )$ 

24. Prove that $\lambda ( i / 2 ) = 1 2 \sqrt { 2 } - 1 6$ 

(Hint: Letting $X _ { \tau } = \mathbb { C } / \mathbb { Z } \oplus \tau \mathbb { Z } , \lambda ( \tau )$ is the cross-ratio of the critical values (suitably ordered) of any degree two map $f _ { \tau } : X _ { \tau } \to { \widehat { \mathbb { C } } }$ . For the square torus, $\tau = i .$ , choose $f _ { i }$ so its critical values are the roots of $z ^ { 4 } + 1 = 0$ . Then one can choose $f _ { i / 2 } ( z ) = ( f _ { i } ( z ) + f _ { i } ( z ) ^ { - 1 } ) / 2$ , and find that its critical values are $\{ - 1 , - { \sqrt { 1 / 2 } } , { \sqrt { 1 / 2 } } , 1 \} . )$ 

25. Prove that 

$$
6 0 \sum_ {\lambda \in \mathbb {Z} [ i ]} ^ {\prime} \lambda^ {- 4} = \frac {6 4 \pi^ {2} \Gamma [ 5 / 4 ] ^ {4}}{\Gamma [ 3 / 4 ] ^ {4}}.
$$

26. (Continuation.) Relate the equation above to the conformal radius of the unit square (with sides of length two), previously shown to be $4 \Gamma [ 3 / 4 ] ^ { 2 } / \pi ^ { 3 / 2 } = 1 . 0 7 8 7 0 5 .$ 

## References



[Ad] W. A. Adkins. Local algebraicity of some analytic hypersurfaces. Proc. Amer. Math. Soc. 49(1980), 546–548. 





[BD] F. Berteloot and J. Duval. Sur l’hyperbolicit´e de certain compl`ementaires. Enseign. Math. 47(2001), 253–267. 





[Bol] B. Bollabas, editor. Littlewood’s Miscellany. Cambridge University Press, 1986. 





[CJ] L. Carleson and P. Jones. On coeficient problems for univalent functions. Duke Math. J. 66(1992), 169–206. 





[Gam] T. W. Gamelin. Uniform Algebras. Prentice–Hall, 1969. 





[Gol] G. M. Goluzin. Geometric Theory of Functions of a Complex Variable. Amer. Math. Soc, 1969. 





[GM] J. D. Gray and S. A. Morris. When is a function that satisfies the Cauchy-Riemann equations analytic? The American Mathematical Monthly 85(1978), 246–256. 





[Har] G. H. Hardy. Divergent Series. Chelsea, 1991. 





[Ko] S. V. Kolesnikov. On the sets of nonexistence of radial limits of bounded analytic functions. Russian Acad. Sci. Sb. Math. 81(1995), 477–485. 





[MH] J. E. Marsden and M. J. Hofman. Basic Complex Analysis. W. H. Freeman, 1999. 





[Mil1] J. Milnor. Singular Points of Complex Hypersurfaces, volume 61 of Annals of Math. Studies. Princeton University Press, 1968. 





[Mil2] J. Milnor. On Latt`es maps. In P. G. Hjorth and C. L. Petersen, editors, Dynamics on the Riemann sphere, pages 9–44. European Math. Soc., 2006. 





[Mon] M. G. Monzingo. Why are 8:18 and 10:09 such pleasant times? Fibonacci. Quart. 2(1983), 107–110. 





[Re] R. Remmert. Classical Topics in Complex Function Theory. Springer, 1998. 





[Sa] R. Salem. Algebraic Numbers and Fourier Analysis. Wadsworth, 1983. 



