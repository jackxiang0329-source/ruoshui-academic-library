# MATH 185 - SPRING 2015 - UC BERKELEY

## JASON MURPHY

Abstract. These are notes for Math 185 taught in the Spring of 2015 at UC Berkeley. c 2015 Jason Murphy - All Rights Reserved 

## Contents

1. Course outline 2
2. Review of analysis and topology 2
2.1. Notation 2
2.2. Definitions 2
2.3. Metric space topology 3
2.4. Sequences and series 4
2.5. Limits and continuity 4
2.6. Real analysis 5
3. The complex plane 5
3.1. Definitions 5
3.2. Topology 6
3.3. Geometry 6
3.4. The extended complex plane 7
4. Holomorphic functions 7
4.1. Definitions 7
4.2. Cauchy–Riemann equations 8
4.3. Power series 9
4.4. Curves in the plane 12
4.5. Goursat's theorem, Cauchy's theorem 15
4.6. Cauchy integral formula and applications 19
4.7. Corollaries of the Cauchy integral formula 21
5. Meromorphic functions 25
5.1. Isolated singularities 25
5.2. Residue theorem and evaluation of some integrals 30
5.3. The argument principle and applications 33
5.4. The complex logarithm 36
6. Entire functions 38
6.1. Infinite products 38
6.2. Weierstrass infinite products 39
6.3. Functions of finite order 41
6.4. Hadamard's factorization theorem 44
7. Conformal mappings 46
7.1. Preliminaries 46
7.2. Some examples 49
7.3. Introduction to groups 50
7.4. Möbius transformations 52 

7.5. Automorphisms of $\mathbb{D}$ and $\mathbb{H}$ 53  
7.6. Normal families 56  
7.7. Riemann mapping theorem 58  
8. The prime number theorem 61  
8.1. Preliminaries 61  
8.2. Riemann zeta function 62  
8.3. Laplace transforms 66  
8.4. Proof of the prime number theorem 67  
Appendix A. Proof of Lemma 6.16 69 

## 1. Course outline

The primary text for this course is Complex Analysis by Stein and Shakarchi. A secondary text is Complex Analysis by Gamelin. 

The plan for the semester is as follows: 

• Review of analysis and topology 

• The complex plane 

• Holomorphic functions 

• Meromorphic functions 

• Entire functions 

• Conformal mappings 

• The prime number theorem 

In particular we will cover material from Chapters 1–3, 5, and 8 from Stein–Shakarchi and Chapter XIV from Gamelin. 

Please consult the course webpage 

$$
\mathrm {http: / / www.math.berkeley.edu / \sim murphy / 185.html}
$$

for course information. 

## 2. Review of analysis and topology

2.1. Notation. On the course webpage you will find a link to some notes about mathematical notation. For example: 

$$
X \backslash Y = \{x \in X: x \notin Y \}.
$$

We begin by reviewing some of the preliminary material from analysis and topology that will be needed throughout the course. 

## 2.2. Definitions.

Definition 2.1 (Norm). Let X be a vector space over R. A norm on X is a function $\rho : X  [ 0 , \infty )$ such that 

• for all $x \in X , c \in \mathbb { R } , \quad \rho ( c x ) = | c | \rho ( x )$ 

• for all $x \in X , \quad \rho ( x ) = 0 \implies x = 0$ 

• for all $x , y \in X , \quad \rho ( x + y ) \leq \rho ( x ) + \rho ( y )$ (triangle inequality) 

Definition 2.2 (Metric). Let X be a non-empty set. A metric on X is a function d : $X \times X \to$ [0, ∞) such that 

• for all $x , y \in X \quad d ( x , y ) = d ( y , x )$ 

• for all $x , y \in X \quad d ( x , y ) = 0 \implies x = y$ 

• for all $x , y , z \in X \quad d ( x , z ) \leq d ( x , y ) + d ( y , z ) \quad { \mathrm { ( t r i a n g l e ~ i n e q u a l i t y ) } }$ 

If X is a vector space over R with a norm $\rho ,$ then we may define a metric d on X by 

$$
d (x, y) = \rho (x - y).
$$

2.3. Metric space topology. Suppose $X$ is a non-empty set with metric d. For $x \in X$ and $r > 0$ we define the ball of radius r around x by 

$$
B _ {r} (x) := \{y \in X: d (x, y) <   r \}.
$$

We call a set $S \subset X$ open if 

$$
\text {   for   all   } x \in S \text {   there   exists   } r > 0 \text {   such   that   } B _ {r} (x) \subset S.
$$

Given $S \subset X$ and $T \subset S$ , we call T open in $\operatorname { S i f } T = S \cap R$ for some open $R \subset X$ 

One can check the following: 

• $\varnothing$ is open, X is open 

• any union of open sets is open 

• finite intersections of open sets are open 

These conditions say that the collection of open sets is indeed a topology. 

In particular, we call this definition of “open sets” the metric space topology. 

We call the pair $( X , d )$ a metric space. 

Suppose $S \subset X$ and $x \in S$ . We call x an interior point if there exists $r > 0$ such that $B _ { r } ( x ) \subset S$ 

The set of interior points of S is denoted $S ^ { \circ }$ . A set S is open if and only if $S = S ^ { \circ }$ . (Check.) 

We call a set $S \subset X$ closed if $X \backslash S$ is open. Note that “closed” does not mean “not open”. 

Given a set $S \subset X$ we define the closure of S by 

$$
\overline {{{S}}} = \bigcap \{T \subset X: S \subset T \text {   and   } T \text {   is   closed } \}.
$$

A set $S$ is closed if and only if $S = { \overline { { S } } } . \ ( C h e c k . )$ 

A point $x \in X$ is called a limit point of $S \subset X$ if 

$$
\text {   for   all   } \quad r > 0 \quad [ B _ {r} (x) \backslash \{x \} ] \cap S \neq \emptyset .
$$

A set is closed if and only if it contains all of its limit points. $( C h e c k . )$ 

The boundary of $S$ is defined by $\overline { { S } } \backslash S ^ { \circ }$ . It is denoted ∂S. 

Let $S \subset X$ . An open cover of S is a collection of open sets $\{ U _ { \alpha } \}$ (indexed by some set A) such that 

$$
S \subset \bigcup_ {\alpha \in A} U _ {\alpha}.
$$

We call S compact if every open cover has a finite subcover. That is, for any open cover $\{ U _ { \alpha } \} _ { \alpha \in A }$ of $S$ then there exists a finite set $B \subset A$ such that 

$$
S \subset \bigcup_ {\alpha \in B} U _ {\alpha}.
$$

We record here an important result concerning compact sets. 

Theorem 2.3 (Cantor’s intersection theorem). Let $( X , d )$ be a metric space. Suppose $\{ S _ { k } \} _ { k = 1 } ^ { \infty }$ is a collection of non-empty compact subsets of X such that $S _ { k + 1 } \subset S _ { k }$ for each k. Then 

$$
\bigcap_ {k = 1} ^ {\infty} S _ {k} \neq \emptyset .
$$

Proof. Check! 

 

A set $S \subset X$ is connected if it cannot be written in the form 

$$
S = A \cup B,
$$

where A, B are disjoint, non-empty, and open in S. 

2.4. Sequences and series. A sequence in a metric space $( X , d )$ is a function $x : \mathbb { N } \to X$ . We typically write $x _ { n } = x ( n )$ and denote the sequence by $\{ x _ { n } \} _ { n \in \mathbb { N } } , \{ x _ { n } \} _ { n = 1 } ^ { \infty }$ , or even by $\{ x _ { n } \}$ 

Suppose $x : \mathbb { N } \to X$ is a sequence and N is an infinite (ordered) subset of N. The restriction $x : N \to X$ , denoted $\{ x _ { n } \} _ { n \in N }$ is called a subsequence of $\{ x _ { n } \} _ { n \in \mathbb { N } }$ 

We often denote subsequences by $\{ x _ { n _ { k } } \} _ { k = 1 } ^ { \infty }$ (with the understanding that $N = \{ n _ { k } : k \in \mathbb { N } \} . )$ 

Definition 2.4 (Cauchy sequence). A sequence $\{ x _ { n } \} _ { n = 1 } ^ { \infty }$ in a metric space $( X , d )$ is Cauchy if 

for all $\varepsilon > 0$ there exists $N \in  { \mathbb { N } }$ such that $n , m \geq N \implies d ( x _ { n } , x _ { m } ) < \varepsilon .$ 

Definition 2.5 (Convergent sequence). A sequence $\{ x _ { n } \} _ { n = 1 } ^ { \infty }$ in a metric space $( X , d )$ converges to $\ell \in X$ if 

for all $\varepsilon > 0$ there exists $N \in  { \mathbb { N } }$ such that $n \geq N \implies d ( x _ { n } , \ell ) < \varepsilon .$ 

We write $\begin{array} { r } { \operatorname* { l i m } _ { n \to \infty } x _ { n } = \ell , \mathrm { o r } x _ { n } \to \ell \mathrm { ~ a s ~ } n \to \infty } \end{array}$ . We call ` the limit of the sequence. 

The space $( X , d )$ is complete if every Cauchy sequence converges. 

We have the following important characterization of compact sets in metric spaces. 

Theorem 2.6. Let $( X , d )$ be a metric space. A set $S \subset X$ is compact if and only if every sequence in S has a subsequence that converges to a point in S. 

2.5. Limits and continuity. Suppose $( X , d )$ and $( Y , { \tilde { d } } )$ are metric spaces and $f : X \to Y$ 

Definition 2.7 (Limit). Suppose $x _ { 0 } \in X$ and $\ell \in Y$ . We write 

$$
\lim _ {x \to x _ {0}} f (x) = \ell , \quad \text { or } \quad f (x) \to \ell \quad \text { as } \quad x \to x _ {0}
$$

if 

$$
\text { for   all } \quad \{x _ {n} \} _ {n = 1} ^ {\infty} \subset X \quad \lim _ {n \to \infty} x _ {n} = x _ {0} \implies \lim _ {n \to \infty} f (x _ {n}) = \ell .
$$

Equivalently, $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } f ( x ) = \ell \ . } \end{array}$ if 

for all $\varepsilon > 0$ there exists $\delta > 0$ such that 

$$
\text {   for   all   } x \in X \quad d (x, x _ {0}) <   \delta \implies \tilde {d} (f (x), \ell) <   \varepsilon .
$$

Definition 2.8 (Continuity). The function f is continuous at $x _ { 0 } \in X$ if 

$$
\lim _ {x \to x _ {0}} f (x) = f (x _ {0}),
$$

If f continuous at each $x \in X$ we say f is continuous on X. 

Definition 2.9 (Uniform continuity). The function is uniformly continuous on X if 

for all $\varepsilon > 0$ there exists $\delta > 0$ such that 

$$
\text { for   all } x, \tilde {x} \in X \quad d (x, \tilde {x}) <   \delta \implies \tilde {d} (f (x), f (\tilde {x})) <   \varepsilon .
$$

Definition 2.10 (Little-oh notation). Suppose $( X , d )$ is a metric space and Y is a vector space over R with norm ρ. Let $f , g : X \to Y$ and $x _ { 0 } \in X$ . We write 

$$
f (x) = o (g (x)) \quad \mathrm{as} \quad x \to x _ {0}
$$

if 

for all $\varepsilon > 0$ there exists $\delta > 0$ such that $d ( x , x _ { 0 } ) < \delta \implies \rho ( f ( x ) ) < \varepsilon \rho ( g ( x ) )$ 

2.6. Real analysis. Finally we recall a few definitions from real analysis. 

Let $S \subset \mathbb { R }$ 

$M \in \mathbb { R }$ is an upper bound for S if 

$$
\text {   for   all   } \quad x \in S, \quad x \leq M.
$$

$m \in \mathbb { R }$ is a lower bound for S if 

$$
\text {   for   all   } \quad x \in S, \quad x \geq m.
$$

$M ^ { \ast } \in \mathbb { R }$ is the supremum of S if 

$- \ M ^ { * }$ is an upper bound for S, and 

– for all $M \in \mathbb { R }$ , if M is an upper bound for S then $M ^ { * } \leq M$ 

$m _ { * } \in \mathbb { R }$ is the infimum of S if 

$m _ { * }$ is a lower bound for S, and 

– for all $m \in \mathbb { R }$ , if m is a lower bound for S then $m _ { * } \geq m$ 

• If S has no upper bound, we define sup $S = + \infty$ 

• If S has no lower bound, we define inf $S = - \infty$ 

If $\{ x _ { n } \}$ is a real sequence, then 

$$
\operatorname * {l i m s u p} _ {n \to \infty} x _ {n} := \lim _ {n \to \infty} \left(\sup _ {m \geq n} x _ {m}\right), \quad \operatorname * {l i m i n f} _ {n \to \infty} x _ {n} := \lim _ {n \to \infty} \left(\inf _ {m \geq n} x _ {m}\right).
$$

## 3. The complex plane

3.1. Definitions. The complex plane, denoted $\mathbb { C } ,$ is the set of expressions of the form 

$$
z = x + i y,
$$

where x and y are real numbers and i is an (imaginary) number that satisfies 

$$
i ^ {2} = - 1.
$$

We call x the real part of z and write $x = \mathrm { R e } z$ 

We call y the imaginary part of z and write $y = \operatorname { I m } z ,$ 

If $x = 0 { \mathrm { ~ o r ~ } } y = 0$ , we omit it. That is, we write $x + i 0 = x $ and $0 + i y = i y .$ 

Notice that C is in one-to-one correspondence with $\mathbb { R } ^ { 2 }$ under the map $x + i y \mapsto ( x , y )$ 

Under this correspondence we call the x-axis the real axis and the y-axis the imaginary axis. 

Addition in C corresponds to addition in $\mathbb { R } ^ { 2 }$ : 

$$
(x + i y) + (\tilde {x} + i \tilde {y}) = (x + \tilde {x}) + i (y + \tilde {y}).
$$

We define multiplication in C as follows: 

$$
(x + i y) (\tilde {x} + i \tilde {y}) = (x \tilde {x} - y \tilde {y}) + i (x \tilde {y} + \tilde {x} y).
$$

Addition and multiplication satisfy the associative, distributive, and commutative properties. (Check.) 

Furthermore we have an additive identity, namely 0, and a multiplicative identity, namely 1. We also have additive and multiplicative inverses. (Check.) 

Thus C has the algebraic structure of a field. 

3.2. Topology. The complex plane C inherits a norm and hence a metric space structure from $\mathbb { R } ^ { 2 }$ : if $z = x + i y$ then we define the norm (or length) of z by 

$$
| z | = \sqrt {x ^ {2} + y ^ {2}},
$$

and for $z , w \in \mathbb { C }$ we define the distance between z and w by $| z - w |$ 

We equip C with the metric space topology. 

Thus we have notions of open/closed sets, compact sets, connected sets, convergent sequences, continuous functions, etc. 

Definition 3.1 (Bounded set, diameter). A set $\Omega \subset \mathbb { C }$ is bounded if 

$$
\text { there   exists } \quad R > 0 \quad \text { such   that } \quad \Omega \subset B _ {R} (0).
$$

If Ω is a bounded set, its diameter is defined by 

$$
\operatorname{diam} (\Omega) = \sup _ {w, z \in \Omega} | z - w |.
$$

The Heine–Borel theorem in $\mathbb { R } ^ { 2 }$ gives the following characterization of compact sets in $\mathbb { C } .$ 

Theorem 3.2. A set $\Omega \subset \mathbb { C }$ is compact if and only if it is closed and bounded. 

We note that the completeness of $\mathbb { R } ^ { 2 }$ implies completeness of C (that is, Cauchy sequences converge). 

3.3. Geometry. Polar coordinates in $\mathbb { R } ^ { 2 }$ lead to the notion of the polar form of complex numbers. 

In particular, any nonzero $( x , y ) \in \mathbb { R } ^ { 2 }$ may be written 

$$
(x, y) = (r \cos \theta , r \sin \theta)
$$

where $r = \sqrt { x ^ { 2 } + y ^ { 2 } } > 0$ and $\theta \in \mathbb { R }$ is only uniquely defined up to a multiple of $2 \pi$ 

Thus we can write any nonzero $z \in \mathbb { C }$ as 

$$
z = r [ \cos \theta + i \sin \theta ]
$$

for some $\theta \in \mathbb { R }$ . We call θ the argument of z and write $\theta = \arg ( z )$ 

By considering Taylor series and using $i ^ { 2 } = - 1$ , we can write cos $\theta + i \sin \theta = e ^ { i \theta } . ~ ( C h e c k . )$ 

Thus for any $z \in \mathbb { C } \backslash \{ 0 \}$ we can write z in polar form: 

$$
z = r e ^ {i \theta}, \quad r = | z |, \quad \theta = \arg (z).
$$

The polar form clarifies the geometric meaning of multiplication in C. 

In particular if $w = \rho e ^ { i \phi }$ and $z = r e ^ { i \theta }$ , then 

$$
w z = r \rho e ^ {i (\phi + \theta)}.
$$

Thus multiplication by z consists of dilation by |z| and rotation by $\arg ( z )$ 

For $z = x + i y \in \mathbb { C }$ we define the complex conjugate of z by 

$$
\bar {z} = x - i y.
$$

That is, ¯z is the reflection of z across the real axis. Note that ${ \mathrm { i f ~ } } z = r e ^ { i \theta }$ then $\bar { z } = r e ^ { - i \theta }$ 

We also note that 

$$
\operatorname{Re} z = \frac {1}{2} (z + \bar {z}) \quad \text { and } \quad \operatorname{Im} z = - \frac {i}{2} (z - \bar {z}).
$$

Furthermore $| z | ^ { 2 } = z \bar { z } . \ ( C h e c k . )$ 

3.4. The extended complex plane. Let $\mathbb { S } \subset \mathbb { R } ^ { 3 }$ be the sphere of radius $\frac { 1 } { 2 }$ centered at $( 0 , 0 , \frac { 1 } { 2 } )$ The function 

$$
\Phi : \mathbb {S} \backslash \{(0, 0, 1) \} \to \mathbb {C}
$$

defined by 

$$
\Phi ((x, y, z)) = \frac {x}{1 - z} + i \frac {y}{1 - z}
$$

is called the stereographic projection map. 

This function is a bijection, with the inverse 

$$
\Phi^ {- 1}: \mathbb {C} \to \mathbb {S} \backslash \{(0, 0, 1) \}
$$

given by 

$$
\Phi^ {- 1} (x + i y) = \left(\frac {x}{1 + x ^ {2} + y ^ {2}}, \frac {y}{1 + x ^ {2} + y ^ {2}}, \frac {x ^ {2} + y ^ {2}}{1 + x ^ {2} + y ^ {2}}\right).
$$

Note that $| x + i y | \to \infty$ if and only if $\Phi ^ { - 1 } ( x + i y )  ( 0 , 0 , 1 )$ 

Thus we can identify (0, 0, 1) with “the point at infinity”, denoted $\infty .$ 

We call S the Riemann sphere. 

We call C together with ∞ the extended complex plane, denoted $\mathbb { C } \cup \{ \infty \}$ 

We identify $\mathbb { C } \cup \{ \infty \}$ with S via stereographic projection. 

## 4. Holomorphic functions

4.1. Definitions. The definition of the complex derivative mirrors the definition for the real-valued case. 

Definition 4.1 (Holomorphic). Let $\Omega \subset \mathbb { C }$ be an open set and $f : \Omega  \mathbb { C }$ . The function $f$ is holomorphic at $z _ { 0 } \in \Omega$ if there exists $\ell \in \mathbb { C }$ such that 

$$
\lim _ {h \to 0} \frac {f (z _ {0} + h) - f (z _ {0})}{h} = \ell .\tag{1}
$$

We write $\ell = f ^ { \prime } ( z _ { 0 } )$ and call $f ^ { \prime } ( z _ { 0 } )$ the derivative of $f$ at $z _ { \mathrm { 0 } }$ . 

A synonym for holomorphic is (complex) diferentiable. 

If f is holomorphic at each point of Ω, we say f is holomorphic on $\Omega .$ 

If f is holomorphic on all of C, we say that f is entire. 

Remark. In (1) we consider complex-valued h. 

Theorem 4.2. The usual algebraic rules for derivatives hold: 

$( f + g ) ^ { \prime } ( z ) = f ^ { \prime } ( z ) + g ^ { \prime } ( z )$ 

$$
(\alpha f) ^ {\prime} (z) + \alpha f ^ {\prime} (z) \quad f o r \alpha \in \mathbb {C}
$$

$( f g ) ^ { \prime } ( z ) = f ( z ) g ^ { \prime } ( z ) + f ^ { \prime } ( z ) g ( z )$ 

$\begin{array} { r } { \left( \frac { f } { g } \right) ^ { \prime } ( z ) = \frac { g ( z ) f ^ { \prime } ( z ) - f ( z ) g ^ { \prime } ( z ) } { [ g ( z ) ] ^ { 2 } } } \end{array}$ provided $g ( z ) \neq 0$ 

Moreover the usual “chain rule” holds: $( f \circ g ) ^ { \prime } ( z ) = f ^ { \prime } ( g ( z ) ) g ^ { \prime } ( z )$ 

Proof. As in the real-valued case, these all follow from the definition of the derivative and limit laws.  

Thus complex derivatives share the algebraic properties of real-valued diferentiation. However, due to the structure of complex multiplication, complex diferentiation turns out to be very diferent. 

4.2. Cauchy–Riemann equations. Suppose $f : \mathbb { C } \to \mathbb { C } .$ 

For $( x , y ) \in \mathbb { R } ^ { 2 }$ , define $u , v : \mathbb { R } ^ { 2 }  \mathbb { R }$ by 

$$
u (x, y) := \operatorname{Re} [ f (x + i y) ] \quad \text { and } \quad v (x, y) := \operatorname{Im} [ f (x + i y) ].
$$

Note that as mappings we may identify $f : \mathbb { C } \to \mathbb { C }$ with $F : \mathbb { R } ^ { 2 }  \mathbb { R } ^ { 2 }$ defined by 

$$
F (x, y) = (u (x, y), v (x, y)).
$$

The question of diferentiability is more subtle. 

Proposition 4.3 (Cauchy–Riemann equations). The function f is holomorphic at $z _ { 0 } = x _ { 0 } + i y _ { 0 }$ with derivative $f ^ { \prime } ( z _ { 0 } )$ if and only if u, v are diferentiable at $( x _ { 0 } , y _ { 0 } )$ and satisfy 

$$
\begin{array}{l} \frac {\partial u}{\partial x} (x _ {0}, y _ {0}) = \frac {\partial v}{\partial y} (x _ {0}, y _ {0}) = R e [ f ^ {\prime} (z _ {0}) ], \\ \frac {\partial v}{\partial x} (x _ {0}, y _ {0}) = - \frac {\partial u}{\partial y} (x _ {0}, y _ {0}) = I m [ f ^ {\prime} (z _ {0}) ]. \end{array}
$$

Proof. We first note f is diferentiable at $z _ { \mathrm { 0 } }$ with derivative $f ^ { \prime } ( z _ { 0 } )$ if and only if 

$$
f (z) = f (z _ {0}) + f ^ {\prime} (z _ {0}) (z - z _ {0}) + o (| z - z _ {0} |) \quad \mathrm{as} \quad z \to z _ {0}.
$$

Recalling the definition of multiplication in $\mathbb { C }$ and breaking into real and imaginary parts, this is equivalent to 

$$
\binom{u (x, y)}{v (x, y)} = \binom{u (x _ {0}, y _ {0})}{v (x _ {0}, y _ {0})} + \left( \begin{array}{c c} \operatorname{Re} [ f ^ {\prime} (z _ {0}) ] & - \operatorname{Im} [ f ^ {\prime} (z _ {0}) ] \\ \operatorname{Im} [ f ^ {\prime} (z _ {0}) ] & \operatorname{Re} [ f ^ {\prime} (z _ {0}) ] \end{array} \right) \binom{x - x _ {0}}{y - y _ {0}}
$$

$$
+ o (\sqrt {| x - x _ {0} | ^ {2} + | y - y _ {0} | ^ {2}}) \quad \text { as } \quad (x, y) \to (x _ {0}, y _ {0}).
$$

On the other hand, u and v are diferentiable at $( x _ { 0 } , y _ { 0 } )$ if and only if 

$$
\binom{u (x, y)}{v (x, y)} = \binom{u (x _ {0}, y _ {0})}{v (x _ {0}, y _ {0})} + \left( \begin{array}{c c} \frac {\partial u}{\partial x} (x _ {0}, y _ {0}) & \frac {\partial u}{\partial y} (x _ {0}, y _ {0}) \\ \frac {\partial v}{\partial x} (x _ {0}, y _ {0}) & \frac {\partial v}{\partial y} (x _ {0}, y _ {0}) \end{array} \right) \binom{x - x _ {0}}{y - y _ {0}}
$$

$$
+ o (\sqrt {| x - x _ {0} | ^ {2} + | y - y _ {0} | ^ {2}}) \quad \text { as } \quad (x, y) \to (x _ {0}, y _ {0}).
$$

The result follows. (See also homework for another derivation of the Cauchy–Riemann equations.)  

Example 4.1 (Polynomials). If $f : \mathbb { C } \to \mathbb { C }$ is a polynomial, i.e. 

$$
f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {n} z ^ {n}
$$

for some $a _ { i } \in \mathbb { C }$ , then $f$ is holomorphic (indeed, entire) with derivative 

$$
f ^ {\prime} (z) = a _ {1} + 2 a _ {2} z + \dots + n a _ {n} z ^ {n - 1}.
$$

Example 4.2. Let $f : \mathbb { C } \backslash \{ 0 \}  \mathbb { C }$ be defined by $\textstyle f ( z ) = { \frac { 1 } { z } }$ . Then f is holomorphic, with 

$$
f ^ {\prime}: \mathbb {C} \backslash \{0 \} \rightarrow \mathbb {C} \quad \text { given   by } \quad f ^ {\prime} (z) = - \frac {1}{z ^ {2}}.
$$

Example 4.3 (Conjugation). Consider the function $f : \mathbb { C } \to \mathbb { C }$ defined by $f ( z ) = { \bar { z } }$ , which corresponds to $F : { \dot { \mathbb { R } } } ^ { 2 } \to { \bar { \mathbb { R } } } ^ { 2 }$ defined by 

$$
F (x, y) = (x, - y).
$$

That is, $u ( x , y ) = x$ and $v ( x , y ) = - y$ 

Note that F is infinitely diferentiable. Indeed, 

$$
\nabla F \equiv \left( \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right).
$$

However, f does not satisfy the Cauchy–Riemann equations, since 

$$
\frac {\partial u}{\partial x} = 1, \quad \text { but } \quad \frac {\partial v}{\partial y} = - 1.
$$

Thus f is not holomorphic. 

In your homework you will show $f ( z ) = { \bar { z } }$ is not holomorphic by another method. 

4.3. Power series. Given $\{ a _ { n } \} _ { n = 0 } ^ { \infty } \subset \mathbb { C }$ , we can define a new sequence $\{ S _ { n } \} _ { n = 0 } ^ { \infty }$ of partial sums by $\textstyle S _ { N } : = \sum _ { n = 0 } ^ { N } a _ { n }$ 

If the sequence $S _ { N }$ converges, we denote the limit by $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n }$ and say the series $\textstyle \sum _ { n } a _ { n }$ converges. Otherwise we say the series $\textstyle \sum _ { n } a _ { n }$ diverges. 

If the (real) series $\textstyle \sum _ { n } | a _ { n } |$ converges, we say $\textstyle \sum _ { n } a _ { n }$ converges absolutely. 

Lemma 4.4. The series $\textstyle \sum _ { n } a _ { n }$ converges if and only if 

for all $\varepsilon > 0$ there exists $N \in  { \mathbb { N } }$ such that $n > m \geq N \implies \Big | \sum _ { k = m + 1 } ^ { n } a _ { k } \Big | < \varepsilon .$ 

Proof. Check! (Hint: C is complete.) 

Corollary 4.5. 

(i) $I f \sum _ { n } a _ { n }$ converges absolutely, then $\textstyle \sum _ { n } a _ { n }$ converges. 

(ii) $I f \sum _ { n } a _ { n }$ converges then lim $_ { \mathscr { n } \to \infty }  { \boldsymbol { a } } _ { n } = 0$ 

Proof. Check! 

Given a sequence $\{ a _ { n } \} _ { n = 0 } ^ { \infty } \subset \mathbb { C }$ and $z _ { 0 } \in \mathbb { C }$ , a power series is a function of the form 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}.
$$

Theorem 4.6. Let $\begin{array} { r } { f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n } } \end{array}$ and define the radius of convergence $R \in [ 0 , \infty ]$ via 

$$
R = [ \limsup | a _ {n} | ^ {1 / n} ] ^ {- 1},
$$

with the convention that $0 ^ { - 1 } = \infty$ and $\infty ^ { - 1 } = 0$ . Then 

$f ( z )$ converges absolutely $f o r ~ z \in { \cal B } _ { R } ( z _ { 0 } )$ 

• f(z) diverges $f o r ~ z \in \mathbb { C } \backslash B _ { R } ( z _ { 0 } )$ 

Proof. Suppose $R \not \in \{ 0 , \infty \}$ (you should check these cases separately). 

Further suppose that $z _ { 0 } = 0$ . (You should check the case $z _ { 0 } \neq 0 . )$ 

$\mathrm { I f } \ | z | < R$ then we may choose $\varepsilon > 0$ small enough (depending on z) that 

$$
(R ^ {- 1} + \varepsilon) | z | <   1.
$$

By definition of lim sup, 

there exists $N \in  { \mathbb { N } }$ such that $n \geq N \implies \lvert a _ { n } \rvert ^ { 1 / n } \leq R ^ { - 1 } + \varepsilon .$ 

Thus for $n \geq N$ we have 

$$
\left| a _ {n} \right| | z | ^ {n} \leq \left[ (R ^ {- 1} + \varepsilon) | z | \right] ^ {n}.
$$

Using the “comparison test” with the (real) geometric series 

$$
\sum [ (R ^ {- 1} + \varepsilon) | z | ] ^ {n}
$$

we deduce that $\sum a _ { n } z ^ { n }$ converges absolutely. 

$\operatorname { I f } | z | > R$ then we may choose $\varepsilon > 0$ small enough (depending on z) that 

$$
(R ^ {- 1} - \varepsilon) | z | > 1.
$$

By definition of lim sup, there exists a subsequence $\left\{ { { a } _ { { { n } _ { k } } } } \right\}$ such that 

$$
\left| a _ {n _ {k}} \right| ^ {1 / n _ {k}} \geq R ^ {- 1} - \varepsilon .
$$

Thus along this subsequence 

$$
\left| a _ {n _ {k}} \right| | z | ^ {n _ {k}} \geq \big [ (R ^ {- 1} - \varepsilon) | z | \big ] ^ {n _ {k}} > 1.
$$

Thus $\scriptstyle \operatorname* { l i m } _ { n \to \infty } a _ { n } z ^ { n } \neq 0$ , which implies that $\sum a _ { n } z ^ { n }$ diverges. 

Remark 4.7. We call $B _ { R } ( 0 )$ the disc of convergence. The behavior of $f \ { \mathrm { ( i . e . } }$ convergence vs. divergence) on $\partial B _ { R } ( 0 )$ is a more subtle question. 

Definition 4.8. Let $\Omega \subset \mathbb { C }$ be an open set and $f : \Omega  \mathbb { C }$ . We call f analytic if there exists $z _ { 0 } \in \mathbb { C }$ and $\{ a _ { n } \} _ { n = 0 } ^ { \infty } \subset \mathbb { C }$ such that the power series 

$$
\sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

has a positive radius of convergence and there exists $\delta > 0$ such that 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} \quad \text { for   all } \quad z \in B _ {\delta} (z _ {0}).
$$

Example 4.4 (Some familiar functions). 

• We define the exponential function by 

$$
e ^ {z} = \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !}.
$$

• We define the cosine function by 

$$
\cos z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !}.
$$

• We define the sine function by 

$$
\sin z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !}.
$$

Analytic functions are holomorphic: 

Theorem 4.9. Suppose $\begin{array} { r } { f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n } } \end{array}$ has disc of convergence $B _ { R } ( z _ { 0 } )$ for some $R > 0$ Then f is holomorphic on $B _ { R } ( z _ { 0 } )$ , and its derivative f<sup>0</sup> is given by the power series 

$$
f ^ {\prime} (z) = \sum_ {n = 0} ^ {\infty} n a _ {n} (z - z _ {0}) ^ {n - 1},
$$

which has the same disc of convergence. 

(By induction f is infinitely diferentiable, and all derivatives are obtained by termwise $\it d i f f e r e n -$ tiation.) 

Proof. Let us suppose 

$$
z _ {0} = 0.
$$

(You should check the case $z _ { 0 } \neq 0 . )$ 

We define 

$$
g (z) = \sum_ {n = 0} ^ {\infty} n a _ {n} z ^ {n - 1}.
$$

First notice that since lim $\mathfrak { i } _ { n \to \infty } n ^ { 1 / n } = 1$ , we have 

$$
\limsup _ {n \to \infty} | n a _ {n} | ^ {1 / n} = \limsup _ {n \to \infty} | a _ {n} | ^ {1 / n},
$$

and hence g also has radius of convergence equal to R. 

We now let $w \in B _ { R } ( 0 )$ and wish to show that $g ( w ) = f ^ { \prime } ( w )$ , that is, 

$$
\lim _ {h \to 0} \frac {f (w + h) - f (w)}{h} = g (w).
$$

To this end, we first note that for any $N \in  { \mathbb { N } }$ we may write 

$$
f (z) = \underbrace {\sum_ {n = 0} ^ {N} a _ {n} z ^ {n}} _ {:= S _ {N} (z)} + \underbrace {\sum_ {n = N + 1} ^ {\infty} a _ {n} z ^ {n}} _ {:= E _ {N} (z)}.
$$

We now choose $r > 0$ such that $| w | < r < R$ and choose $h \in \mathbb { C } \backslash \{ 0 \}$ such that $| w + h | < r$ 

We write 

$$
\frac {f (w + h) - f (w)}{h} - g (w) = \frac {S _ {N} (w + h) - S _ {N} (w)}{h} - S _ {N} ^ {\prime} (w)\tag{1}
$$

$$
+ S _ {N} ^ {\prime} (w) - g (w)\tag{2}
$$

$$
+ \frac {E _ {N} (w + h) - E _ {N} (w)}{h}.\tag{3}
$$

Now let $\varepsilon > 0$ 

For (3) we use the fact that 

$$
a ^ {n} - b ^ {n} = (a - b) \left(a ^ {n - 1} + a ^ {n - 2} b + \dots + a b ^ {n - 2} + b ^ {n - 1}\right)
$$

and $| w + h | , | w | < r$ to estimate 

$$
\left| \frac {E _ {N} (w + h) - E _ {N} (w)}{h} \right| \leq \sum_ {n = N + 1} ^ {\infty} | a _ {n} | \left| \frac {(w + h) ^ {n} - w ^ {n}}{h} \right| \leq \sum_ {n = N + 1} ^ {\infty} | a _ {n} | n r ^ {n - 1}.
$$

As g converges absolutely on $B _ { R } ( 0 )$ we may choose $N _ { 1 } \in \mathbb { N }$ such that 

$$
N \geq N _ {1} \implies \sum_ {n = N + 1} ^ {\infty} | a _ {n} | n r ^ {n - 1} <   \frac {\varepsilon}{3}.
$$

For (2) we use that lim $_ { \cdot N  \infty } S _ { N } ^ { \prime } ( w ) = g ( w )$ to find $N _ { 2 } \in \mathbb { N }$ such that 

$$
N \geq N _ {2} \implies | S _ {N} ^ {\prime} (w) - g (w) | <   \frac {\varepsilon}{3}.
$$

Now we fix $N > \operatorname* { m a x } \{ N _ { 1 } , N _ { 2 } \}$ . For (1) we now take $\delta > 0$ so that 

$$
| h | <   \delta \implies \left| \frac {S _ {N} (w + h) - S _ {N} (w)}{h} - S _ {N} ^ {\prime} (w) \right| <   \frac {\varepsilon}{3} \quad \text { and } \quad | w + h | <   r.
$$

Collecting our estimates we find 

$$
| h | <   \delta \implies \left| \frac {f (w + h) - f (w)}{h} - g (w) \right| <   \varepsilon ,
$$

as needed. 

Remark 4.10. We just showed that analytic functions are holomorphic. Later we will prove that that the converse is true as well! (In particular, holomorphic functions are automatically infinitely diferentiable!) 

## 4.4. Curves in the plane.

Definition 4.11 (Curves). 

• $\mathrm { A }$ parametrized curve is a continuous function $z : [ a , b ] \to \mathbb { C } .$ where $a , b \in \mathbb { R }$ 

• Two parametrizations 

$$
z: [ a, b ] \to \mathbb {C} \quad \text { and } \quad \tilde {z}: [ c, d ] \to \mathbb {C}
$$

are equivalent if there exists a continuously diferentiable bijection $t : [ c , d ] \to [ a , b ]$ such that $t ^ { \prime } ( s ) > 0$ and $\tilde { z } ( s ) = z ( t ( s ) )$ 

$\mathrm { A }$ parametrized curve $z : [ a , b ] \to \mathbb { C }$ is smooth if 

$$
z ^ {\prime} (t) := \lim _ {h \to 0} \frac {z (t + h) - z (t)}{h}
$$

exists and is continuous for $t \in [ a , b ]$ . (For $t \in \{ a , b \}$ we take one-sided limits.) 

• The family of parametrizations equivalent to a smooth parametrized curve $z : [ a , b ] \to \mathbb { C }$ determines a (smooth) curve $\gamma \subset \mathbb { C }$ , namely 

$$
\gamma = \{z (t): t \in [ a, b ] \},
$$

with an orientation determined by $z ( \cdot )$ 

• Given a curve $\gamma$ we define $\gamma$ <sup>−</sup> to be the same curve with the opposite orientation. If $z : [ a , b ] \to \mathbb { C }$ is a parametrization of $\gamma ,$ we may parametrize $\gamma ^ { - }$ by 

$$
z ^ {-} (t) = z (b + a - t), \quad t \in [ a, b ].
$$

• A parametrized curve $z : [ a , b ] \to \mathbb { C }$ is piecewise-smooth if there exist points 

$$
a = a _ {0} <   a _ {1} <   \dots <   a _ {n} = b
$$

such that $z ( \cdot )$ is smooth on each $[ a _ { k } , a _ { k + 1 } ]$ . (We call the restrictions of $z$ to $[ a _ { k } , a _ { k + 1 } ]$ the smooth components of the curve.) 

• The family of parametrizations equivalent to a piecewise-smooth parametrized curve determines a (piecewise-smooth) curve, just like above. 

• Suppose $\gamma \subset \mathbb { C }$ is a curve and $z : [ a , b ] \to \mathbb { C }$ is a parametrization of $\gamma$ . We call $\{ z ( a ) , z ( b ) \}$ the endpoints of $\gamma$ . We call $\gamma$ closed $\mathrm { i f } \ z ( a ) = z ( b )$ . We call $\gamma$ simple $\mathrm { i f } ~ z : ( a , b )  \mathbb { C }$ is injective. 

Example 4.5. Let $z _ { 0 } \in \mathbb { C }$ and $r > 0$ . Consider the curve 

$$
\gamma = \partial B _ {r} (z _ {0}) = \{z \in \mathbb {C}: | z - z _ {0} | = r \}.
$$

The positive orientation is given by 

$$
z (t) = z _ {0} + r e ^ {i t}, \quad t \in [ 0, 2 \pi ],
$$

while the negative orientation is given by 

$$
z (t) = z _ {0} + r e ^ {- i t}, \quad [ 0, 2 \pi ].
$$

By default we will consider positively oriented circles. 

Definition 4.12 (Path-connected). A set $\Omega \subset \mathbb { C }$ is path-connected if for all $z , w \in \Omega$ there exists a piecewise-smooth curve in Ω with endpoints $\{ z , w \}$ 

Definition 4.13 (Component). Let $\Omega \subset \mathbb { C }$ be open and $z \in \Omega$ . The connected component of z is the set of $w \in \Omega$ such that there exists a curve in Ω joining z to w. 

Proposition 4.14. Let $\Omega \subset \mathbb { C }$ be open. Then $\Omega$ is connected $i f$ and only $i f \Omega$ is path connected. 

Proof. Exercise. 

Definition 4.15 (Homotopy). Let $\Omega \subset \mathbb { C }$ be an open set. Suppose $\gamma _ { 0 }$ and $\gamma _ { 1 }$ are curves in Ω with common endpoints α and $\beta .$ . 

$$
\gamma_ {0}
$$

$$
\gamma_ {1}
$$

$$
\gamma : [ 0, 1 ] \times [ a, b ] \to \Omega
$$

$\gamma ( 0 , t )$ is a parametrization of $\gamma _ { 0 }$ such that $\gamma ( 0 , a ) = \alpha$ and $\gamma ( 0 , b ) = \beta$ 

$\gamma ( 1 , t )$ is a parametrization of $\gamma _ { 1 }$ such that $\gamma ( 1 , a ) = \alpha$ and $\gamma ( 1 , b ) = \beta$ 

$\gamma ( s , t )$ is a parametrization of a curve $\gamma _ { s } \subset \Omega$ for each $s \in ( 0 , 1 )$ such that $\gamma ( s , a ) = \alpha$ and $\gamma ( s , b ) = \beta$ 

Definition 4.16 (Simply connected). An open connected set $\Omega \subset \mathbb { C }$ is called simply connected if any two curves in Ω with common endpoints are homotopic. 

Definition 4.17 (Integral along a curve). Let $\gamma \subset \mathbb { C }$ be a smooth curve parametrized by $z :$ $[ a , b ] \to \mathbb { C }$ and let $f : \mathbb { C } \to \mathbb { C }$ be a continuous function. 

We define the integral of $f$ along $\gamma$ by 

$$
\int_ {\gamma} f (z) d z := \underbrace {\int_ {a} ^ {b} f (z (t)) z ^ {\prime} (t) d t} _ {\text {Riemann integral}}.
$$

(To be precise we can define this in terms of real and imaginary parts.) 

Remark 4.18. For this to qualify as a definition, we need to check that the definition is independent of parametrization: 

Suppose $\tilde { z } : [ c , d ] \to \mathbb { C }$ is another parametrization of $\gamma ,$ i.e. $\tilde { z } ( s ) = z ( t ( s ) ) \ \mathrm { f o r } \ t : [ c , d ]  [ a , b ]$ 

Changing variables yields 

$$
\int_ {c} ^ {d} f (\tilde {z} (s)) \tilde {z} ^ {\prime} (s) d s = \int_ {c} ^ {d} f (z (t (s))) z ^ {\prime} (t (s)) t ^ {\prime} (s) d s = \int_ {a} ^ {b} f (z (t)) z ^ {\prime} (t) d t.
$$

$\operatorname { I f } \gamma$ is piecewise smooth we define the integral by summing over the smooth components of $\gamma \colon$ 

$$
\int_ {\gamma} f (z) d z := \sum_ {k = 0} ^ {n - 1} \int_ {a _ {k}} ^ {a _ {k + 1}} f (z (t)) z ^ {\prime} (t) d t.
$$

Example 4.6. Let $\gamma$ be the unit circle, parametrized by $z ( t ) = e ^ { i t }$ for $t \in [ 0 , 2 \pi ]$ . Then 

$$
\int_ {\gamma} \frac {d z}{z} = \int_ {0} ^ {2 \pi} \frac {1}{e ^ {i t}} i e ^ {i t} d t = 2 \pi i.
$$

We define the length of a smooth curve $\gamma$ by 

$$
\operatorname{length} (\gamma) = \int_ {a} ^ {b} | z ^ {\prime} (t) | d t.
$$

This definition is also independent of parametrization (check). 

The length of a piecewise-smooth curve is the sum of the lengths of its smooth components. 

Theorem 4.19 (Properties of integration). 

$$
\begin{array}{c} \int_ {\gamma} [ \alpha f (z) + \beta g (z) ]   d z = \alpha \int_ {\gamma} f (z)   d z + \beta \int_ {\gamma} g (z)   d z. \\ \int_ {\gamma} f (z)   d z = - \int_ {\gamma^ {-}} f (z)   d z. \\ \left| \int_ {\gamma} f (z)   d z \right| \leq \sup _ {z \in \gamma} | f (z) | \cdot l e n g t h (\gamma). \end{array}
$$

Proof. The first equality follows from the definition and the linearity of the usual Riemann integral. 

For the second equality, we use the change of variables formula and the fact that $\operatorname { i f } z ( t )$ parametrizes $\gamma$ then $z ^ { - } ( t ) : = z ( b + a - t )$ parametrizes $\gamma ^ { - }$ 

For the inequality we have that 

$$
\left| \int_ {\gamma} f (z) d s \right| \leq \sup _ {t \in [ a, b ]} | f (z (t)) | \int_ {a} ^ {b} | z ^ {\prime} (t) | d t \leq \sup _ {z \in \gamma} | f (z) | \operatorname{length} (\gamma)
$$

for a smooth curve $\gamma .$ 

Definition 4.20 (Winding number). Let $\gamma \subset \mathbb { C }$ be a closed, piecewise smooth curve. For $z _ { 0 } \in \mathbb { C } \backslash \gamma$ we define the winding number of $\gamma$ around $z _ { \mathrm { 0 } }$ by 

$$
W _ {\gamma} (z _ {0}) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {d z}{z - z _ {0}}.
$$

Theorem 4.21 (Properties of winding number). 

(i) $W _ { \gamma } ( z _ { 0 } ) \in \mathbb { Z } \ ( f o r \ z _ { 0 } \in \mathbb { C } \backslash \gamma )$ 

(ii) $i f z _ { 0 }$ and $z _ { 1 }$ are in the same connected component $o f \mathbb { C } \backslash \gamma$ , then $W _ { \gamma } ( z _ { 0 } ) = W _ { \gamma } ( z _ { 1 } )$ 

(iii) $I f z _ { 0 }$ is in the unbounded connected component of $C \backslash \gamma$ then $W _ { \gamma } ( z _ { 0 } ) = 0$ 

Proof. Suppose $z : [ 0 , 1 ] \to \mathbb { C }$ is a parametrization of $\gamma ,$ , and define $G : [ 0 , 1 ] \to \mathbb { C }$ by 

$$
G (t) = \int_ {0} ^ {t} \frac {z ^ {\prime} (s)}{z (s) - z _ {0}} d s.
$$

Then $G$ is continuous and (except at possibly finitely many points) diferentiable, with 

$$
G ^ {\prime} (t) = \frac {z ^ {\prime} (t)}{z (t) - z _ {0}}.
$$

We now define $H : [ 0 , 1 ] \to \mathbb { C }$ by 

$$
H (t) = [ z (t) - z _ {0} ] e ^ {- G (t)}.
$$

Note that H is continuous and (except at possibly finitely many points) diferentiable, with 

$$
H ^ {\prime} (t) = z ^ {\prime} (t) e ^ {- G (t)} - [ z (t) - z _ {0} ] \frac {z ^ {\prime} (t)}{z (t) - z _ {0}} e ^ {- G (t)} = 0
$$

Thus H is constant. In particular since z<sub>0</sub> $\notin \gamma$ and $\gamma$ is closed, 

$$
[ z (1) - z _ {0} ] e ^ {- G (1)} = [ z (0) - z _ {0} ] e ^ {- G (0)} \implies e ^ {- G (1)} = e ^ {- G (0)} = 1
$$

This implies $2 \pi i W _ { \gamma } ( z _ { 0 } ) = G ( 1 ) = 2 \pi i k$ for some $k \in \mathbb { Z }$ , which gives (i). 

Now (ii) follows since $W _ { \gamma }$ is continuous and Z-valued. 

Finally (iii) follows since $\begin{array} { r } { \operatorname* { l i m } _ { z _ { 0 } \to \infty } W _ { \gamma } ( z _ { 0 } ) = 0 . } \end{array}$ 

Example 4.7. Example 4.6 shows that if $\gamma$ is the unit circle then $W _ { \gamma } ( 0 ) = 1$ 

Theorem 4.22 (Jordan curve theorem). Let $\gamma \subset \mathbb { C }$ be a simple, closed, piecewise-smooth curve. Then $\mathbb { C } \backslash \gamma$ is open, with boundary equal to $\gamma$ . 

Moreover $\mathbb { C } \backslash \gamma$ consists of two disjoint connected sets, say A and B. 

Precisely one of these sets (say $A )$ is bounded and simply connected. This is the interior $o f \gamma$ 

The other set $( B )$ is unbounded. This is the exterior $o f \gamma$ 

$F i n a l l y .$ , there exists a “positive orientation” $\because f o r \gamma$ such that 

$$
W _ {\gamma} (z) = \left\{ \begin{array}{l l} 1 & z \in A \\ 0 & z \in B. \end{array} \right.
$$

To prove this theorem would take us too far afield, but for the proof see Appendix B in Stein– Shakarchi. 

Definition 4.23. We will call a curve $\gamma$ satisfying the hypotheses of Theorem 4.22 a Jordan curve. 

## 4.5. Goursat’s theorem, Cauchy’s theorem.

Definition 4.24 (Primitive). Let $\Omega \subset \mathbb { C }$ be open and $f : \Omega \to \mathbb { C }$ . A primitive for f on $\Omega$ is a function $F : \Omega \to \mathbb { C }$ such that 

• F is holomorphic on Ω, 

• for all $z \in \Omega , F ^ { \prime } ( z ) = f ( z )$ 

Theorem 4.25. Let $\Omega \subset \mathbb { C }$ be open and $f : \Omega \to \mathbb { C }$ be continuous. 

Suppose $F$ is a primitive for f. $I f \gamma$ is a curve in Ω joining α to $\beta _ { i }$ , then 

$$
\int_ {\gamma} f (z) d z = F (\beta) - F (\alpha).
$$

In particular, $i f \gamma$ is closed and f has a primitive then 

$$
\int_ {\gamma} f (z) d z = 0.
$$

Proof. Let $z : [ a , b ] \to \mathbb { C }$ be a parametrization of $\gamma , \operatorname { I f } \gamma$ is smooth, then 

$$
\begin{array}{r l} & {\int_ {\gamma} f (z) d z = \int_ {a} ^ {b} f (z (t)) z ^ {\prime} (t) d t = \int_ {a} ^ {b} F ^ {\prime} (z (t)) z ^ {\prime} (t) d t} \\ & {\qquad = \int_ {a} ^ {b} \frac {d}{d t} [ F \circ z ] (t) d t = F (z (b)) - F (z (a)) = F (\beta) - F (\alpha).} \end{array}
$$

$\operatorname { I f } \gamma$ is piecewise-smooth, then 

$$
\begin{array}{r l} & {\int_ {\gamma} f (z) d z = \sum_ {k = 0} ^ {n - 1} F (z (a _ {k + 1})) - F (z (a _ {k}))} \\ & {\qquad = F (z (a _ {n})) - F (z (a _ {0})) = F (\beta) - F (\alpha).} \end{array}
$$

Example 4.8. The function $\textstyle f ( z ) = { \frac { 1 } { z } }$ does not have a primitive in $\mathbb { C } \backslash \{ 0 \}$ , since 

$$
\int_ {\gamma} \frac {d z}{z} = 2 \pi i \quad \mathrm{for} \quad \gamma = \{z: | z | = 1 \}.
$$

Corollary 4.26. Let $\Omega \subset \mathbb { C }$ be open and connected. $I f f : \Omega \to \mathbb { C }$ is holomorphic and $f ^ { \prime } \equiv 0$ , then f is constant. 

Proof. Exercise. 

Theorem 4.27 (Goursat’s theorem). $L e t \Omega \subset \mathbb { C }$ be open and $T \subset \Omega$ be a (closed) triangle contained in Ω. $I f f : \Omega \to \mathbb { C }$ is holomorphic, then 

$$
\int_ {\partial T} f (z) d z = 0.
$$

Lemma 4.28 (Warmup). Let $\Omega , T , f$ as above. If in addition $f ^ { \prime }$ is continuous, then 

$$
\int_ {\partial T} f (z) d z = 0.
$$

Proof. Exercise! Use Green’s theorem and the Cauchy–Riemann equations. 

Proof of Goursat’s theorem. First write $T = T ^ { 0 }$ 

We subdivide $T ^ { 0 }$ into four similar subtriangles $T _ { 1 } ^ { 1 } , \ldots , T _ { 4 } ^ { 1 }$ and note 

$$
\int_ {\partial T ^ {0}} f (z) d z = \sum_ {j = 1} ^ {4} \int_ {\partial T _ {j} ^ {1}} f (z) d z.
$$

This implies that 

$$
\left| \int_ {\partial T _ {j} ^ {1}} f (z) d z \right| \geq \frac {1}{4} \left| \int_ {\partial T ^ {0}} f (z) d z \right| \quad \text { for   at   least   one } j.
$$

Choose such a $T _ { j } ^ { 1 }$ and rename it $T ^ { 1 }$ . 

Repeating this process $_ \mathrm { y }$ ields a nested sequence of triangles 

$$
T ^ {0} \supset T ^ {1} \supset \dots \supset T ^ {n} \supset \dots
$$

such that 

$$
\left| \int_ {\partial T ^ {0}} f (z) d z \right| \leq 4 ^ {n} \left| \int_ {\partial T ^ {n}} f (z) d z \right|,
$$

and 

$$
\operatorname{diam} (T ^ {n}) = (\frac {1}{2}) ^ {n} \operatorname{diam} (T ^ {0}), \quad \operatorname{length} (\partial T ^ {n}) = (\frac {1}{2}) ^ {n} \operatorname{length} (\partial T ^ {0}).
$$

Using Cantor’s intersection theorem we may find $z _ { 0 } \in \cap _ { n = 0 } ^ { \infty } T ^ { n }$ . (In fact $z _ { \mathrm { 0 } }$ is unique.) 

As $f$ is holomorphic at $z _ { 0 }$ , we may write 

$$
f (z) = \underbrace {f (z _ {0}) + f ^ {\prime} (z _ {0}) (z - z _ {0})} _ {:= g (z)} + h (z) (z - z _ {0}),
$$

where $\begin{array} { r } { \operatorname* { l i m } _ { z  z _ { 0 } } h ( z ) = 0 } \end{array}$ 

Since $g$ is continuously complex diferentiable, the lemma implies 

$$
\int_ {\partial T ^ {n}} f (z)   d z = \underbrace {\int_ {\partial T ^ {n}} g (z)   d z} _ {= 0} + \int_ {\partial T ^ {n}} h (z) (z - z _ {0})   d z.
$$

Thus we can estimate 

$$
\begin{array}{l} \left| \int_ {\partial T ^ {n}} f (z)   d z \right| \leq \sup _ {z \in \partial T ^ {n}} | h (z) | \cdot \operatorname{diam} (T ^ {n}) \cdot \operatorname{length} (\partial T ^ {n}) \\ = 4 ^ {- n} \sup _ {z \in \partial T ^ {n}} | h (z) | \cdot \operatorname{diam} (T ^ {0}) \cdot \operatorname{length} (\partial T ^ {0}). \end{array}
$$

Thus 

$$
\left| \int_ {\partial T ^ {0}} f (z) d z \right| \leq \sup _ {z \in \partial T ^ {n}} | h (z) | \cdot \operatorname{diam} (T ^ {0}) \cdot \operatorname{length} (\partial T ^ {0}).
$$

We now send $n \to \infty$ and use lim $_ { z  z _ { 0 } } h ( z ) = 0$ to conclude that 

$$
\int_ {\partial T ^ {0}} f (z) d z = 0.
$$

Corollary 4.29. Goursat’s theorem holds for polygons. 

Proof. Check! 

Theorem 4.30. If $z _ { 0 } \in \mathbb { C } , R > 0$ , and $f : B _ { R } ( z _ { 0 } ) \to \mathbb { C }$ is holomorphic, then f has a primitive in $B _ { R } ( z _ { 0 } )$ 

Proof. Without loss of generality, we may take $z _ { 0 } = 0$ 

For $z \in B _ { R } ( 0 )$ , let $\gamma _ { z }$ be the piecewise-smooth curve that joins 0 to z comprised of the horizontal line segment joining 0 to $\operatorname { R e } \left( z \right)$ and the vertical line segment joining Re $\left( z \right)$ to $z .$ 

We define 

$$
F (z) = \int_ {\gamma_ {z}} f (w) d w.
$$

We will show 

(i) F is holomorphic on $B _ { R } ( 0 )$ and 

(ii) $F ^ { \prime } ( z ) = f ( z )$ for $z \in B _ { R } ( 0 )$ 

To this end, we consider $z \in B _ { R } ( 0 )$ and $h \in \mathbb { C }$ such that $z + h \in B _ { R } ( 0 )$ 

Using Goursat’s theorem we deduce 

$$
F (z + h) - F (z) = \int_ {\ell} f (w) d w,
$$

where ` is the line segment joining z to $z + h$ 

We now write 

$$
\begin{array}{c} \int_ {\ell} f (w) d w = f (z) \int_ {\ell} d w + \int_ {\ell} [ f (w) - f (z) ] d w \\ = f (z) h + \int_ {\ell} [ f (w) - f (z) ] d w. \end{array}
$$

Thus 

$$
\begin{array}{r l} \left| \frac {F (z + h) - F (z)}{h} - f (z) \right| & = \left| \frac {1}{h} \int_ {\ell} [ f (w) - f (z) ] d w \right| \\ & \leq \frac {| h |}{| h |} \cdot \sup _ {w \in \ell} | f (w) - f (z) | \\ & \to 0 \quad \text {as} \quad h \to 0. \end{array}
$$

Theorem 4.31. Let $\Omega \subset \mathbb { C }$ be an open set and $f : \Omega \to \mathbb { C }$ be holomorphic. Suppose $\gamma _ { 0 }$ and $\gamma _ { 1 }$ are homotopic in Ω. Then 

$$
\int_ {\gamma_ {0}} f (z) d z = \int_ {\gamma_ {1}} f (z) d z.
$$

Proof. By definition of homotopy we get a (uniformly) continuous function $\gamma : [ 0 , 1 ] \times [ a , b ]  \Omega$ 2 where each $\gamma ( s , \cdot )$ parametrizes the curve $\gamma _ { s }$ 

As $\gamma$ is continuous, the image of $[ 0 , 1 ] \times [ a , b ]$ under $\gamma$ (denoted by K) is compact. 

Step 1. There exists $\varepsilon > 0$ such that for all $z \in K , B _ { 3 \varepsilon } ( z ) \subset \Omega$ 

If not, then for all n we may find $z _ { n } \in K$ and $w _ { n } \in B _ { 1 / n } ( z ) \cap [ \mathbb { C } \backslash \Omega ]$ 

As K is compact, there exists a convergent subsequence $z _ { n _ { k } }  z \in K \subset \Omega$ 

However, by construction $w _ { n _ { k } } \to z . \mathrm { A s } \ \mathbb { C } \backslash \Omega$ is closed, we find $z \in \mathbb { C } \backslash \Omega$ , a contradiction. 

Choose such an $\varepsilon > 0$ . By uniform continuity, 

there exists $\delta > 0$ such that $| s _ { 1 } - s _ { 2 } | < \delta \implies \operatorname* { s u p } _ { t \in [ a , b ] } | \gamma ( s _ { 1 } , t ) - \gamma ( s _ { 2 } , t ) | < \varepsilon .$ 

Step 2. We will show that for any $s _ { 1 } , s _ { 2 }$ with $| s _ { 1 } - s _ { 2 } | < \delta$ we have 

$$
\int_ {\gamma_ {s _ {1}}} f (z) d z = \int_ {\gamma_ {s _ {2}}} f (z) d z.\tag{2}
$$

For this step we construct points $\{ z _ { j } \} _ { j = 0 } ^ { n } \subset \gamma _ { s _ { 1 } } , \{ w _ { j } \} _ { j = 0 } ^ { n } \subset \gamma _ { 2 }$ , and balls $\{ D _ { j } \} _ { j = 0 } ^ { n }$ in $\Omega$ of radius 2ε such that: 

$w _ { 0 } = z _ { 0 }$ and $w _ { n } = z _ { n }$ are the common endponts of $\gamma _ { s _ { 1 } }$ and $\gamma _ { s _ { 2 } }$ 

• for $j = 0 , \ldots , n - 1$ we have $z _ { j } , z _ { j + 1 } , w _ { j } , w _ { j + 1 } \in D _ { j }$ 

$\gamma _ { s _ { 1 } } \cup \gamma _ { s _ { 2 } } \subset \cup _ { j = 0 } ^ { n } D _ { j }$ 

On each ball $D _ { j }$ Theorem 4.30 implies that $f$ has a primitive. say $F _ { j }$ . 

On $D _ { j } \cap D _ { j + 1 }$ the functions $F _ { j }$ and $F _ { j + 1 }$ are both primitives for $f ,$ and hence they difer by a constant. (See homework!) 

In particular 

$$
F _ {j + 1} (z _ {j + 1}) - F _ {j} (z _ {j + 1}) = F _ {j + 1} (w _ {j + 1}) - F _ {j} (w _ {j + 1}),
$$

or, rearranging: 

$$
F _ {j + 1} (z _ {j + 1}) - F _ {j + 1} (w _ {j + 1}) = F _ {j} (z _ {j + 1}) - F _ {j} (w _ {j + 1}).
$$

Hence 

$$
\begin{array}{r l} & {\int_ {\gamma_ {s _ {1}}} f (z) d z - \int_ {\gamma_ {s _ {2}}} f (z) d z = \sum_ {j = 0} ^ {n - 1} [ F _ {j} (z _ {j + 1}) - F _ {j} (z _ {j}) ] - \sum_ {j = 0} ^ {n - 1} [ F _ {j} (w _ {j + 1}) - F _ {j} (w _ {j}) ]} \\ & {\qquad = \sum_ {j = 0} ^ {n - 1} [ F _ {j} (z _ {j + 1}) - F _ {j} (w _ {j + 1}) - (F _ {j} (z _ {j}) - F _ {j} (w _ {j})) ]} \\ & {\qquad = \sum_ {j = 0} ^ {n - 1} [ F _ {j + 1} (z _ {j + 1}) - F _ {j + 1} (w _ {j + 1}) - (F _ {j} (z _ {j}) - F _ {j} (w _ {j})) ]} \\ & {\qquad = F _ {n} (z _ {n}) - F _ {n} (w _ {n}) - (F _ {0} (z _ {0}) - F _ {0} (w _ {0}))} \\ & {\qquad = 0.} \end{array}
$$

Step 3. We now divide [0, 1] into finitely many intervals $[ s _ { j } , s _ { j + 1 } ]$ of length less than $\delta$ and apply Step 2 on each interval to deduce that 

$$
\int_ {\gamma_ {0}} f (z) d z = \int_ {\gamma_ {1}} f (z) d z.
$$

Theorem 4.32 (Cauchy’s theorem). Let $\Omega \subset \mathbb { C }$ be simply connected and $f : \Omega \to \mathbb { C }$ be holomorphic. Then $f$ has a primitive in Ω. 

In particular, 

$$
\int_ {\gamma} f (z) d z = 0
$$

for any closed curve $\gamma \subset \Omega$ 

Proof. Fix $z _ { 0 } \in \Omega$ 

For any $z \in \Omega$ let $\gamma _ { z }$ be a curve in Ω joining $z _ { \mathrm { 0 } }$ to $z$ and define 

$$
F (z) = \int_ {\gamma_ {z}} f (w) d w.
$$

(Note that this is well-defined by Theorem 4.31) 

For $h \in \mathbb { C }$ suficiently small, we can write 

$$
F (z + h) - F (z) = \int_ {\ell} f (w) d w,
$$

where ` is the line segment joining z and $z + h$ 

Thus arguing as in the proof of Theorem 4.30 we find that $F ^ { \prime } ( z ) = f ( z )$ 

4.6. Cauchy integral formula and applications. We next prove an important ‘representation formula’ for holomorphic functions and explore some its consequences. 

Lemma 4.33. Suppose $w \in \mathbb { C } , R > 0$ , and $g : B _ { R } ( w ) \backslash \{ w \}  \mathbb { C }$ is holomorphic. Then 

$$
\int_ {\partial B _ {r} (w)} g (z) d z = \int_ {\partial B _ {s} (w)} g (z) d z \quad f o r \quad 0 <   r <   s <   R.
$$

Proof. Let $\delta > 0$ be a small parameter. Join $\partial B _ { r } ( w )$ to $\partial B _ { s } ( \boldsymbol { w } )$ with two vertical lines a distance $\delta$ apart. 

Let $\gamma _ { 1 }$ be the major arc of $\partial B _ { s } ( \boldsymbol { w } )$ , oriented counter-clockwise. 

Let $\gamma _ { 2 }$ be vertical line on the right, oriented downward. 

Let $\gamma _ { 3 }$ be the major arc of $\partial B _ { r } ( w )$ , oriented clockwise. 

Let $\gamma _ { 4 }$ be the vertical line on the left, oriented upward. 

Let $\gamma _ { 5 }$ be the minor arc of $\partial B _ { s } ( w )$ , oriented clockwise. 

Let $\gamma _ { 6 }$ be the minor arc of $\partial B _ { r } ( w )$ , oriented counter-clockwise. 

By Cauchy’s theorem (applied twice), we have 

$$
\int_ {\gamma_ {1}} g (z) d z + \int_ {\gamma_ {3}} g (z) d z = - \left(\int_ {\gamma_ {2}} g (z) d z + \int_ {\gamma_ {4}} g (z) d z\right) = \int_ {\gamma_ {5}} g (z) d z + \int_ {\gamma_ {6}} g (z) d z.
$$

Rearranging gives 

$$
\int_ {\gamma_ {1}} g (z) d z - \int_ {\gamma_ {5}} g (z) d z = \int_ {\gamma_ {6}} g (z) d z - \int_ {\gamma_ {3}} g (z) d z,
$$

which gives the result. 

Theorem 4.34 (Cauchy integral formula). Let Ω be an open set and $f : \Omega  \mathbb { C }$ holomorphic. Suppose $w \in \Omega$ and B is a ball containing w such that ${ \overline { { B } } } \subset \Omega$ . Then 

$$
f (w) = \frac {1}{2 \pi i} \int_ {\partial B} \frac {f (z)}{z - w} d z.
$$

Proof. Arguing as in the proof of Lemma 4.33, one can show that it sufices to take ${ \boldsymbol { B } } = B _ { r } ( \boldsymbol { w } )$ for some $r > 0$ . (Check!) 

Step 1. We show 

$$
\lim _ {\varepsilon \rightarrow 0} \frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (w)} \frac {f (z)}{z - w} d z = f (w).\tag{3}
$$

To see this we write 

$$
{\frac {f (z)}{z - w}} = {\frac {f (z) - f (w)}{z - w}} + f (w) {\frac {1}{z - w}}.
$$

Since 

$$
\lim _ {z \to w} \frac {f (z) - f (w)}{z - w} = f ^ {\prime} (w)
$$

we find that 

there exist $\varepsilon _ { 0 } > 0 , { \cal C } > 0$ such that $| z - w | < \varepsilon _ { 0 } \implies \left| { \frac { f ( z ) - f ( w ) } { z - w } } \right| < C .$ 

Thus for $\varepsilon < \varepsilon _ { 0 }$ we have 

$$
\left| \frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (w)} \frac {f (z) - f (w)}{z - w} d z \right| \leq \frac {2 C \pi \varepsilon}{2 \pi} = C \varepsilon .
$$

In particular 

$$
\lim _ {\varepsilon \rightarrow 0} \frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (w)} \frac {f (z) - f (w)}{z - w} d z = 0.\tag{\( (*) \}
$$

On the other hand for any $\varepsilon > 0$ 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (w)} \frac {d z}{z - w} = W _ {\partial B _ {\varepsilon} (w)} (w) = 1.\tag{**}
$$

Putting together (∗) and (∗∗) we complete Step 1. 

Step 2. Using the lemma and the fact that 

$$
f (z)
$$

$$
z - w
$$

is holomorphic in $\Omega \backslash \{ w \}$ , we find that 

$$
\int_ {\partial B _ {r} (w)} \frac {f (z)}{z - w} d z = \int_ {\partial B _ {\varepsilon} (w)} \frac {f (z)}{z - w} d z \quad \mathrm{forall} \quad 0 <   \varepsilon <   r.
$$

Thus by Step 1, 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {r} (w)} \frac {f (z)}{z - w} d z = \lim _ {\varepsilon \to 0} \frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (w)} \frac {f (z)}{z - w} d z = f (w).
$$

4.7. Corollaries of the Cauchy integral formula. We now record some important consequences of the Cauchy integral formula. 

Corollary 4.35. Holomorphic functions are analytic (and hence infinitely diferentiable). 

More precisely: let $\Omega \subset \mathbb { C }$ be open and $f : \Omega  \mathbb { C }$ holomorphic. Then for all $z _ { 0 } \in \Omega$ we can expand f in a power series centered at $z _ { \mathrm { 0 } }$ with radius of convergence at least $\operatorname* { i n f } _ { z \in \mathbb { C } \backslash \Omega } \left| z - z _ { 0 } \right|$ 

Proof. Let $z _ { 0 } \in \Omega$ and choose 

$$
0 <   r <   \inf _ {z \in \mathbb {C} \backslash \Omega} | z - z _ {0} |.
$$

By the Cauchy integral formula we have 

$$
f (w) = \frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{z - w} d z \quad \text { for   all } \quad w \in B _ {r} (z _ {0}).
$$

Now for $z \in \partial B _ { r } ( z _ { 0 } )$ and $w \in B _ { r } ( z _ { 0 } )$ we have $| w - z _ { 0 } | < | z - z _ { 0 } |$ , so that 

$$
{\frac {1}{z - w}} = {\frac {1}{(z - z _ {0}) - (w - z _ {0})}} = {\frac {1}{z - z _ {0}}} {\frac {1}{1 - \frac {w - z _ {0}}{z - z _ {0}}}} = {\frac {1}{z - z _ {0}}} \sum_ {n = 0} ^ {\infty} \left(\frac {w - z _ {0}}{z - z _ {0}}\right) ^ {n}.
$$

Here we have used the geometric series expansion, and we note that the series converges uniformly for $z \in \partial B _ { r } ( z _ { 0 } )$ 

In particular, for $w \in B _ { r } ( z _ { 0 } )$ we have 

$$
\begin{array}{c} f (w) = \frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{z - z _ {0}} \sum_ {n = 0} ^ {\infty} \left(\frac {w - z _ {0}}{z - z _ {0}}\right) ^ {n} d z \\ = \sum_ {n = 0} ^ {\infty} \left(\frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z\right) (w - z _ {0}) ^ {n} \end{array}
$$

This shows that f has a power series expansion at $w$ . 

Moreover since 

$$
\frac {f (z)}{(z - z _ {0}) ^ {n + 1}}
$$

is holomorphic in $\Omega \backslash \{ z _ { 0 } \}$ we can use Lemma 4.33 above to see that the integrals 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

are independent of $^ r .$ 

Thus f has a power series expansion for all $w \in B _ { r } ( z _ { 0 } )$ , with the same coeficients for each w.  

Remark 4.36. From the proof of Corollary 4.35 and termwise diferentiation we deduce the Cauchy integral formulas: 

$$
f ^ {(n)} (z _ {0}) = \frac {n !}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z \qquad \mathrm{for} \quad 0 <   r <   \inf _ {z \in \mathbb {C} \backslash \Omega} | z - z _ {0} |.
$$

From these identities we can read of the Cauchy inequalities: 

$$
| f ^ {(n)} (z _ {0}) | \leq \frac {n !}{r ^ {n}} \sup _ {z \in \partial B _ {r} (z _ {0})} | f (z) | \quad \text { for } \quad 0 <   r <   \inf _ {z \in \mathbb {C} \setminus \Omega} | z - z _ {0} |.
$$

Next we have Liouville’s theorem. 

Corollary 4.37 (Liouville’s theorem). Suppose $f : \mathbb { C } \to \mathbb { C }$ is entire and bounded. Then f is constant. 

Proof. The Cauchy inequalities imply 

$$
| f ^ {\prime} (z) | \leq \frac {1}{r} \sup _ {w \in \mathbb {C}} | f (w) |
$$

for any $r > 0$ . As f is bounded, this implies $f ^ { \prime } ( z ) \equiv 0$ , which implies that f is constant.  

Corollary 4.38 (Fundamental theorem of algebra). Let $f ( z ) = a _ { n } z ^ { n } + \cdot \cdot \cdot + a _ { 1 } z + a _ { 0 } $ with $a _ { n } \neq 0$ Then there exist $\{ w _ { j } \} _ { j = 1 } ^ { n }$ such that 

$$
f (z) = a _ {n} (z - w _ {1}) (z - w _ {2}) \dots (z - w _ {n}).
$$

Proof. Without loss of generality assume $a _ { n } = 1$ 

Suppose first that 

$$
f (z) \neq 0 \quad \text { for   all } \quad z \in \mathbb {C}.
$$

Then the function $\textstyle { \frac { 1 } { f } }$ is entire. Moreover, we claim it is bounded. 

To see this write 

$$
f (z) = z ^ {n} + z ^ {n} \left(\frac {a _ {n - 1}}{z} + \dots + \frac {a _ {0}}{z ^ {n}}\right) \quad \text { for } \quad z \neq 0.
$$

As lim $\begin{array} { r } { { 1 } _ { | z | \to \infty } \frac { 1 } { z ^ { k } } = 0 } \end{array}$ for all $k \geq 1$ 

there exists $R > 0$ such that $\begin{array} { r } { | z | > R \implies \left| \frac { a _ { n - 1 } } { z } + \cdot \cdot \cdot + \frac { a _ { 0 } } { z ^ { n } } \right| < \frac { 1 } { 2 } , } \end{array}$ 

Thus 

$$
| z | > R \implies | f (z) | \geq \frac {1}{2} | z | ^ {n} \geq \frac {1}{2} R ^ {n} \implies \left| \frac {1}{f (z)} \right| \leq 2 R ^ {- n}.
$$

On the other hand, since $f$ is continuous and non-zero on the compact set $\overline { { \partial B _ { R } ( 0 ) } }$ , there exists $\varepsilon > 0$ such that 

$$
| z | \leq R \implies | f (z) | \geq \varepsilon \implies \left| \frac {1}{f (z)} \right| \leq \varepsilon^ {- 1}.
$$

Thus 

$$
\mathrm{forall} \quad z \in \mathbb {C} \quad \left| \frac {1}{f (z)} \right| \leq 2 R ^ {- n} + \varepsilon^ {- 1},
$$

that is, $\textstyle { \frac { 1 } { f } }$ is bounded. 

Thus Liouville’s theorem implies that $\textstyle { \frac { 1 } { f } }$ (and hence $f )$ is constant, which is a contradiction. 

We conclude that 

$$
\text { there   exists } \quad w _ {1} \in \mathbb {C} \quad \text { such   that } \quad f (w _ {1}) = 0.
$$

We now write ${ z = ( z - w _ { 1 } ) + w _ { 1 } }$ and use the binomial formula to write 

$$
f (z) = (z - w _ {1}) ^ {n} + b _ {n - 1} (z - w _ {1}) ^ {n - 1} + \dots + b _ {1} (z - w _ {1}) + b _ {0}
$$

for some $b _ { k } \in \mathbb { C }$ 

Noting that $b _ { 0 } = f ( w _ { 1 } ) = 0$ , we find 

$$
f (z) = (z - w _ {1}) [ (z - w _ {1}) ^ {n - 1} + \dots + b _ {2} (z - w _ {1}) + b _ {1} ] =: (z - w _ {1}) g (z).
$$

We now apply the arguments above to the degree $n - 1$ polynomial $g ( z )$ to find $w _ { 2 } \in \mathbb { C }$ such that $g ( w _ { 2 } ) = 0$ 

Proceeding inductively we find that $P ( z )$ has n roots $\{ w _ { j } \} _ { j = 1 } ^ { n }$ and factors as 

$$
f (z) = (z - w _ {1}) (z - w _ {2}) \dots (z - w _ {n}),
$$

as was needed to show. 

We next have a converse of Goursat’s theorem. 

Corollary 4.39 (Morera’s theorem). Let $\Omega \subset \mathbb { C }$ be open and $f : \Omega \to \mathbb { C }$ be continuous. If 

$$
\int_ {\partial T} f (z) d z = 0
$$

for all closed triangles $T \subset \Omega$ , then $f$ is holomorphic in $\Omega$ . 

Proof. Recall that to prove Theorem 4.30 (the existence of primitives for holomorphic functions in a disk) we needed (i) continuity and (ii) the conclusion of Goursat’s theorem. 

For this theorem we are given both (i) and (ii) and hence we may conclude that $f$ has a primitive in any disk contained in Ω. 

Thus for any $w \in \Omega$ there exists $r > 0$ and a holomorphic function $F : B _ { r } ( w ) \to \mathbb { C }$ such that $F ^ { \prime } ( z ) = f ( z )$ for all $z \in B _ { r } ( w ) \subset \Omega$ 

Using Corollary 4.35 we conclude that $F ^ { \prime } = f$ is holomorphic at w, as needed. 

We also have the following useful corollary. 

Corollary 4.40. Let $\Omega \subset \mathbb { C }$ be open. Let $\{ f _ { n } \} _ { n = 1 } ^ { \infty }$ be a sequence of holomorphic functions $f _ { n }$ : $\Omega \to \mathbb { C }$ . Suppose $f _ { n }$ converges to $f : \Omega \to \mathbb { C } ^ { \mathrm { ~ . ~ } }$ “locally uniformly”, that is, for any compact $K \subset \Omega$ we have $f _ { n }  f$ uniformly on K. Then f is holomorphic on Ω. 

Proof. Let $T \subset \Omega$ be a closed triangle. 

Note that as $f _ { n }  f$ uniformly we have f is continuous on $T$ 

By Goursat’s theorem we have 

$$
\int_ {\partial T} f _ {n} (z) d z = 0 \quad \mathrm{forall} \quad n.
$$

Thus since $f _ { n }  f$ uniformly on $T$ we have 

$$
\int_ {\partial T} f (z) d z = \lim _ {n \to \infty} \int_ {\partial T} f _ {n} (z) d z = 0.
$$

As $T$ was arbitrary, Morera’s theorem implies that f is holomorphic on $\Omega .$ 

Remark 4.41. Contrast this to the real-valued case: every continuous function on $[ 0 , 1 ]$ can be uniformly approximated by polynomials (Weierstrass’s theorem), but not every continuous function is diferentiable. 

Remark 4.42. Under the hypotheses of Corollary 4.40 we also get that $f _ { n } ^ { \prime }$ converge to $f ^ { \prime }$ locally uniformly. In fact, this is true for higher derivatives as well. (See homework.) 

Remark 4.43. In practice one uses Corollary 4.40 to construct holomorphic functions (perhaps with a prescribed property) as a series of the form 

$$
F (z) = \sum_ {n = 1} ^ {\infty} f _ {n} (z).
$$

A related idea is to construct holomorphic functions of the form 

$$
f (z) = \int_ {a} ^ {b} F (s, z) d s.
$$

See the homework for the development of these ideas. 

We next turn to a remarkable “uniqueness theorem” for holomorphic functions. 

Theorem 4.44 (Uniqueness theorem). Let $\Omega \subset \mathbb { C }$ be open and connected and let $z _ { 0 } \in \Omega$ . Suppose $\{ z _ { k } \} _ { k = 1 } ^ { \infty } \subset \Omega \backslash \{ z _ { 0 } \}$ satisfies lim<sub>k</sub> $ \infty \ z _ { k } = z _ { 0 }$ 

Suppose $f , g : \Omega \to \mathbb { C }$ are holomorphic and $f ( z _ { k } ) = g ( z _ { k } )$ for each k. Then $f \equiv g$ in Ω. 

Proof. First we note that it sufices to consider the case $g = 0 . \ ( C h e c k ! )$ 

As f is holomorphic at $z _ { 0 } .$ , we may find $r > 0$ such that 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} \quad \text { for } \quad z \in B _ {r} (z _ {0}).
$$

Step 1. We show $f ( z ) = 0$ for $z \in B _ { r } ( z _ { 0 } )$ 

By continuity we have $f ( z _ { 0 } ) = 0$ 

Let $z \in B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \} . \ \mathrm { I f } \ f ( z ) \neq 0$ , then we choose m to be the smallest integer such that $a _ { m } \neq 0$ 

We can then write 

$$
f (z) = a _ {m} (z - z _ {0}) ^ {m} (1 + g (z))
$$

where 

$$
g (z) := \sum_ {n = m + 1} ^ {\infty} \frac {a _ {n}}{a _ {m}} (z - z _ {0}) ^ {n - m} \to 0 \quad \text {as} \quad z \to z _ {0}.
$$

Thus there exists $\delta > 0$ such that 

$$
| z - z _ {0} | <   \delta \implies | g (z) | <   \frac {1}{2} \implies 1 + g (z) \neq 0.
$$

Choosing k large enough that $| z _ { k } - z _ { 0 } | < \delta$ and recalling $z _ { k } \neq z _ { 0 }$ we find 

$$
0 = f (z _ {k}) = a _ {m} (z _ {k} - z _ {0}) ^ {m} (1 + g (z _ {k})) \neq 0,
$$

a contradiction. 

Step 2. We use a “clopen” argument. 

Define the set 

$$
S = \operatorname{interior} (\{z \in \Omega : f (z) = 0 \}).
$$

This set is open by definition. Moreover by Step 1, $z _ { 0 } \in S$ . Thus $S \neq \emptyset$ 

Finally we claim that S is closed in Ω. 

To see this we suppose $\{ w _ { n } \} _ { n = 1 } ^ { \infty } \subset S$ converges to some $w _ { 0 } \in \Omega$ . We need to show $w _ { 0 } \in S$ 

To see this we first note that by continuity $f ( w _ { 0 } ) = 0$ 

Next, arguing as in Step 1, we find $\delta > 0$ such that $f ( z ) = 0$ for all $z \in B _ { \delta } ( w _ { 0 } )$ . This shows $w _ { 0 } \in S$ $\mathrm { A s } \ \Omega$ is connected and $S$ is nonempty, open in $\Omega ,$ and closed in $\Omega ,$ , we conclude that $S = \Omega$ , as was needed to show.  

Definition 4.45. Suppose Ω and $\Omega ^ { \prime }$ are open connected subsets of C with $\Omega \subsetneq \Omega ^ { \prime }$ . If $f : \Omega \to \mathbb { C }$ and $F : \Omega ^ { \prime } \to \mathbb { C }$ are holomorphic and $f ( z ) = F ( z ) { \mathrm { ~ f o r ~ } } z \in \Omega$ , we call F the analytic continuation of $f$ into Ω<sup>0</sup>. 

Remark 4.46. By the uniqueness theorem, a holomorphic function can have at most one analytic continuation. 

## 5. Meromorphic functions

## 5.1. Isolated singularities.

Definition 5.1 (Isolated singularity). If $z _ { 0 } \in \mathbb { C }$ and $f : \Omega \backslash \{ z _ { 0 } \}  \mathbb { C }$ for some open set $\Omega ,$ we call $z _ { \mathrm { 0 } }$ an isolated singularity (or point singularity) of $f .$ . 

Example 5.1. The folowing functions have isolated singularities at $z = 0$ 

(i) $f : \mathbb { C } \backslash \{ 0 \}  \mathbb { C }$ defined by $f ( z ) = z$ 

(ii) $g : \mathbb { C } \backslash \{ 0 \}  \mathbb { C }$ defined by $\begin{array} { r } { g ( z ) = \frac { 1 } { z } } \end{array}$ 

(iii) $h : \mathbb { C } \backslash \{ 0 \}  \mathbb { C }$ defined by $h ( z ) = e ^ { \frac { 1 } { z } }$ 

Theorem 5.2 (Riemann’s removable singularity theorem). Let $\Omega \subset \mathbb { C }$ be open, and let $z _ { 0 } \in \Omega$ Suppose $f : \Omega \backslash \{ z _ { 0 } \}  \mathbb { C }$ satisfies 

(i) f is holomorphic on $\Omega \backslash \{ z _ { 0 } \}$ 

(ii) f is bounded on $\Omega \backslash \{ z _ { 0 } \}$ 

Then $f$ may be extended uniquely to a holomorphic function $F : \Omega  \mathbb { C }$ 

Remark 5.3. We call the point $z _ { \mathrm { 0 } }$ in Theorem 5.2 a removable singularity of $f .$ 

Proof of Theorem 5.2. As Ω is open we may find $r > 0$ such that $\overline { { B _ { r } ( z _ { 0 } ) } } \subset \Omega$ 

For $z \in B _ { r } ( z _ { 0 } )$ let us define 

$$
F (z) = \frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (w)}{w - z} d w.
$$

We first note that $F : B _ { r } ( z _ { 0 } ) \to \mathbb { C }$ is holomorphic (cf. your homework). 

We will show that 

$$
f (z) = F (z) \quad \text { for } \quad z \in B _ {r} (z _ {0}) \backslash \{z _ {0} \},
$$

which implies (by the “uniqueness theorem”) that F extends to a holomorphic function on the connected component A of Ω containing $z _ { 0 } .$ and $f ( z ) = F ( z ) \ { \mathrm { f o r } } \ z \in A \backslash \{ z _ { 0 } \}$ 

Let $z \in B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \}$ and let $\varepsilon > 0$ be small enough that 

$$
\overline {{B _ {\varepsilon} (z _ {0})}} \cup \overline {{B _ {\varepsilon} (z)}} \subset B _ {r} (z _ {0}).
$$

(Without loss of generality assume $\mathrm { R e } \left( z \right) > \mathrm { R e } \left( z _ { 0 } \right)$ . This only helps the picture.) 

Let $\delta > 0$ be a small parameter. Join $\partial B _ { \varepsilon } ( z )$ and $\partial B _ { \varepsilon } ( z _ { 0 } )$ up to $\partial B _ { r } ( z _ { 0 } )$ with two pairs of lines, each a distance $\delta$ apart. 

Let $\gamma _ { 1 }$ be the major arc of $\partial B _ { r } ( z _ { 0 } )$ oriented counter-clockwise. 

Let $\gamma _ { 2 }$ be the right vertical line above $z ,$ oriented downward. 

Let $\gamma _ { 3 }$ be the major arc of $\partial B _ { \varepsilon } ( z )$ , oriented clockwise. 

Let $\gamma _ { 4 }$ be the left vertical line above z, oriented upward. 

Let $\gamma _ { 5 }$ be the bit of $\partial B _ { r } ( z _ { 0 } )$ above $z ,$ oriented clockwise. 

Let $\gamma _ { 6 }$ be the minor arc of $\partial B _ { \varepsilon } ( z )$ oriented counter-clockwise. 

Let $\gamma _ { 7 }$ be the minor arc of $\partial B _ { r } ( z _ { 0 } )$ , oriented counter-clockwise. 

Let $\gamma _ { 8 }$ be the right vertical line above $z _ { 0 } .$ , oriented downward. 

Let $\gamma _ { 9 }$ be the major arc of $B _ { \varepsilon } ( z _ { 0 } )$ oriented clockwise. 

Let $\gamma _ { 1 0 }$ be the left vertical line above $z _ { 0 } ,$ , oriented upward. 

Let $\gamma _ { 1 1 }$ be the bit of $\partial B _ { r } ( z _ { 0 } )$ above $z _ { \mathrm { 0 } }$ , oriented clockwise. 

Let $\gamma _ { 1 2 }$ be the minor arc of $\partial B _ { \varepsilon } ( z _ { 0 } )$ oriented counter-clockwise. 

Let us define 

$$
A _ {j} = \frac {1}{2 \pi i} \int_ {\gamma_ {j}} \frac {f (w)}{w - z} d w \quad \text { for } \quad j = 1, \dots , 1 2.
$$

Using Cauchy’s theorem we deduce 

$$
\bullet A _ {1} + A _ {2} + A _ {3} + A _ {4} + A _ {7} + A _ {8} + A _ {9} + A _ {1 0} = 0,
$$

$A _ { 1 1 } + A _ { 8 } + A _ { 1 2 } + A _ { 1 0 } = 0 ,$ 

${ \cal A } _ { 5 } + { \cal A } _ { 2 } + { \cal A } _ { 6 } + { \cal A } _ { 4 } = 0 .$ 

Combining these equalities yields 

$$
A _ {1} - A _ {5} + A _ {7} - A _ {1 1} = A _ {6} - A _ {3} + A _ {1 2} - A _ {9},
$$

or: 

$$
\underbrace {\frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (w)}{w - z} d w} _ {F (z)} = \underbrace {\frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (z)} \frac {f (w)}{w - z} d w} _ {I} + \underbrace {\frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (z _ {0})} \frac {f (w)}{w - z} d w} _ {I I}.\tag{\((*)\}
$$

Note that $I = f ( z )$ for all small $\varepsilon > 0$ by the Cauchy integral formula. 

For II we note that for any $\begin{array} { r } { 0 < \varepsilon < \frac { 1 } { 2 } | z - z _ { 0 } | } \end{array}$ 2 

$$
\begin{array}{l} | I I | = \left| \frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (z _ {0})} \frac {f (w)}{w - z} d w \right| \\ \leq \frac {2 \pi \varepsilon \sup _ {w \in \Omega \setminus \{z _ {0} \}} | f (w) |}{2 \pi \inf _ {w \in \partial B _ {\varepsilon} (z _ {0})} | w - z |} \\ \leq \varepsilon   \frac {\sup _ {w \in \Omega \setminus \{z _ {0} \}} | f (w) |}{\frac {1}{2} | z - z _ {0} |}. \end{array}
$$

Since $f$ is bounded on $\Omega \backslash \{ z _ { 0 } \}$ , we find 

$$
\lim _ {\varepsilon \to 0} | I I | = 0.
$$

Thus sending $\varepsilon \to 0$ in (∗) implies $F ( z ) = f ( z )$ , as was needed to show. 

Example 5.2. The function $f ( z ) = z \ \mathrm { o n } \ \mathbb { C } \backslash \{ 0 \}$ has a removable singularity at $z = 0$ 

Definition 5.4 (Pole). Let $\Omega \subset \mathbb { C }$ be an open set, $z _ { 0 } \in \Omega ,$ and $f : \Omega \backslash \{ z _ { 0 } \}  \mathbb { C }$ 

If there exists $r > 0$ such that the function $g : B _ { r } ( z _ { 0 } ) \to \mathbb { C }$ defined by 

$$
g (z) := \left\{ \begin{array}{l l} \frac {1}{f (z)} & z \in B _ {r} (z _ {0}) \backslash \{z _ {0} \} \\ 0 & z = z _ {0} \end{array} \right.
$$

is holomorphic on $B _ { r } ( z _ { 0 } )$ , we say $f$ has a pole at $z _ { \mathrm { 0 } }$ . 

Example 5.3. The function $\textstyle f ( z ) = { \frac { 1 } { z } }$ defined on $\mathbb { C } \backslash \{ 0 \}$ has a pole at $z = 0$ 

Proposition 5.5. Suppose $f : \Omega \backslash \{ z _ { 0 } \}  \mathbb { C }$ is holomorphic with an isolated singularity at $z _ { \mathrm { 0 } }$ . Then z<sub>0</sub> is a pole of f if and only $i f \left| f ( z ) \right| \to \infty \ a s \ z \to z _ { 0 }$ 

Proof. $\operatorname { I f } z _ { 0 }$ is a pole then by definition $\begin{array} { r } { \frac { 1 } { f ( z ) } \to 0 } \end{array}$ as $z  z _ { 0 }$ . In particular $| f ( z ) | \to \infty { \mathrm { ~ a s ~ } } z \to z _ { 0 }$ 

On the other hand, suppose $| f ( z ) | \to \infty { \mathrm { ~ a s ~ } } z \to z _ { 0 }$ . Then $\begin{array} { r } { \frac { 1 } { f ( z ) } \to 0 \mathrm { ~ a s ~ } z \to z _ { 0 } } \end{array}$ . In particular $\textstyle { \frac { 1 } { f } }$ is bounded as $z  z _ { 0 }$ 

Thus $\textstyle { \frac { 1 } { f } }$ has a holomorphic extension in some ball around $z _ { \mathrm { 0 } }$ , which (by continuity) must be given by the function $^ { 6 } g ^ { , 9 }$ defined in Definition 5.4. In particular $f$ has a pole at $z _ { \mathrm { 0 } }$  

Definition 5.6 (Essential singularity). Let $\Omega \subset \mathbb { C }$ be an open set, $z _ { 0 } \in \Omega$ , and $f : \Omega \backslash \{ z _ { 0 } \}  \mathbb { C }$ be holomorphic. If z<sub>0</sub> is neither a removable singularity nor a pole, we call z<sub>0</sub> an essential singularity. 

Example 5.4. The function $f ( z ) = e ^ { \frac { 1 } { z } }$ defined on $\mathbb { C } \backslash \{ 0 \}$ has an essential singularity at $z = 0$ 

The behavior of a function near an essential singularity is crazy: 

Theorem 5.7 (Casorati–Weierstrass theorem). Let $z _ { 0 } \in \mathbb { C }$ and $r > 0$ . Suppose $f : B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \}$ is holomorphic with an essential singularity at $z _ { \mathrm { 0 } }$ . Then the image of $B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \}$ under $f$ is dense in C, that is, 

for all $w \in \mathbb { C }$ for all $\varepsilon > 0$ there exists $z \in B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \}$ such that $| f ( z ) - w | < \varepsilon .$ 

Proof. Suppose not. Then there exists $w \in \mathbb { C }$ and $\varepsilon > 0$ such that 

$$
| f (z) - w | \geq \varepsilon \quad \text { for   all } \quad z \in B _ {r} (z _ {0}) \backslash \{z _ {0} \}.
$$

We define 

$$
g: B _ {r} (z _ {0}) \backslash \{z _ {0} \} \quad \text { by } \quad g (z) = \frac {1}{f (z) - w}.
$$

Note that $g$ is holomorphic on $B _ { r } ( z _ { 0 } ) \backslash \{ z _ { 0 } \}$ and bounded by $\frac { 1 } { \varepsilon }$ . 

Thus g has a removable singularity at $z _ { \mathrm { 0 } }$ and hence may be extended to be holomorphic on $B _ { r } ( z _ { 0 } )$ If $g ( z _ { 0 } ) \neq 0$ then the function 

$$
z \mapsto f (z) - w
$$

is holomorphic on $B _ { r } ( z _ { 0 } )$ . Thus $f$ is holomorphic at $z _ { \mathrm { 0 } }$ , a contradiction. 

If $g ( z _ { 0 } ) = 0$ then the function 

$$
z \mapsto f (z) - w
$$

has a pole at $z _ { \mathrm { 0 } }$ . Thus $f$ has a pole at $z _ { 0 } ,$ , a contradiction. 

Definition 5.8 (Meromorphic). Let $\Omega \subset \mathbb { C }$ be open and $\left\{ z _ { n } \right\}$ be a (finite or infinite) sequence of points in Ω with no limit points in Ω. A function $f : \Omega \backslash \{ z _ { 1 } , z _ { 2 } , \dots \}$ is called meromorphic on Ω if 

(i) f is holomorphic on $\Omega \backslash \{ z _ { 1 } , z _ { 2 } , \dots \}$ 

(ii) f has a pole at each $z _ { n } .$ 

Definition 5.9 (Singularities at infinity). Suppose that $f : \mathbb { C } \backslash B _ { R } ( 0 )  \mathbb { C }$ is holomorphic for some $R > 0$ . Define $F : B _ { 1 / R } ( 0 ) \backslash \{ 0 \}  \mathbb { C }$ by $F ( z ) = f ( 1 / z )$ 

We say $f$ has a pole at infinity if F has a pole at $z = 0$ . Similarly, $f$ can have a removable singularity at infinity, an essential singularity at infinity. 

If f is meromorphic on C and either has a pole or removable singularity at infinity, we say f is meromorphic on the extended plane. 

Our next task is to understand the behavior of meromorphic functions near poles. 

Theorem 5.10. Let $\Omega \subset \mathbb { C }$ be open and $z _ { 0 } \in \Omega$ . Suppose $f$ has a pole at $z _ { \mathrm { 0 } }$ . Then there exists a unique integer m $> 0$ and an open set $U \ni z _ { 0 }$ such that 

$$
f (z) = \sum_ {n = - m} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} \quad f o r \quad z \in U.
$$

Remark 5.11. We call m the multiplicity (or order) of the pole at $z _ { \mathrm { 0 } }$ . If $m = 1$ we call the pole simple. 

We call the function 

$$
g (z) = \sum_ {n = - m} ^ {- 1} a _ {n} (z - z _ {0}) ^ {n}
$$

the principal part of $f$ at $z _ { \mathrm { 0 } }$ . 

The coeficient $a _ { - 1 }$ is called the residue of $f$ at $z _ { \mathrm { 0 } }$ , denoted $\operatorname { r e s } _ { z _ { 0 } } f ,$ for which we can deduce the following formula: 

$$
\mathrm{res} _ {z _ {0}} f = \lim _ {z \to z _ {0}} \frac {1}{(m - 1) !} (\frac {d}{d z}) ^ {m - 1} [ (z - z _ {0}) ^ {m} f (z) ].
$$

We also introduce the following convention: if $f$ is holomorphic at $z _ { \mathrm { 0 } }$ , we define $\mathrm { r e s } _ { z _ { 0 } } f = 0$ 

Lemma 5.12. Suppose $\Omega \subset \mathbb { C }$ is open and connected and $z _ { 0 } \in \Omega$ . Let $f : \Omega \to \mathbb { C }$ be holomorphic and not identically zero. 

If $f ( z _ { 0 } ) = 0$ then there exists an open set $U \ni z _ { 0 }$ , a unique integer $m > 0$ , and a holomorphic function $g : U \to \mathbb { C }$ such that 

• f(z) = (z − z<sub>0</sub>)<sup>m</sup>g(z) for z ∈ U, 

$g ( z ) \neq 0 \ f o r \ z \in U .$ 

Remark 5.13. We call m the multiplicity (or order) of the zero at $z _ { \mathrm { 0 } }$ 

Proof. We can write $f$ in a power series in some ball around $z _ { \mathrm { 0 } } { \mathrm { : } }$ 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}.
$$

As $f$ is not identically zero, there is some smallest integer $m > 0$ such that $a _ { m } \neq 0$ 

Thus 

$$
f (z) = (z - z _ {0}) ^ {m} [ a _ {m} + a _ {m + 1} (z - z _ {0}) + \dots ] =: (z - z _ {0}) ^ {m} g (z).
$$

Note that $g$ is analytic, and hence holomorphic. Moreover $g ( z _ { 0 } ) = a _ { m } \neq 0$ , so that $g$ is non-zero in some open set around $z _ { \mathrm { 0 } }$ 

For the uniqueness of $m$ , suppose we may write 

$$
f (z) = (z - z _ {0}) ^ {m} g (z) = (z - z _ {0}) ^ {n} h (z)
$$

with $h ( z _ { 0 } ) \neq 0$ and $n \neq m$ . Without loss of generality, suppose $n > m$ . Then we find 

$$
g (z) = (z - z _ {0}) ^ {n - m} h (z) \rightarrow 0 \quad \mathrm{as} \quad z \rightarrow z _ {0},
$$

a contradiction. 

Lemma 5.14. Suppose f has a pole at $z _ { 0 } \in \mathbb { C }$ . Then there exists an open set $U \ni z _ { 0 }$ , a unique integer $m > 0$ , and a holomorphic function $h : U \to \mathbb { C }$ such that 

$$
\bullet f (z) = \left(z - z _ {0}\right) ^ {- m} h (z) f o r z \in U,
$$

• h(z) 6= 0 for z ∈ U. 

Proof. We apply the lemma above to the function $\textstyle { \frac { 1 } { f } }$ . 

Proof of Theorem 5.10. We apply Lemma 5.14 and write 

$$
f (z) = (z - z _ {0}) ^ {- m} h (z)
$$

for z in an open set $U \ni z _ { 0 }$ . The series expansion for f now follows from the power series expansion for the holomorphic function $h .$  

We can now classify the possible meromorphic functions on the extended complex plane. 

Theorem 5.15. If f is meromorphic on the extended complex plane, then f is a rational function. (That is, f is the quotient of polynomials.) 

Proof. We define $F : \mathbb { C } \backslash \{ 0 \}  \mathbb { C } { \mathrm { ~ b y ~ } } F ( z ) = f ( 1 / z ) .$ 

By assumption, $F$ has a pole or removable singularity at $0 ;$ thus it is holomorphic in $B _ { r } ( 0 ) \backslash \{ 0 \}$ for some $r > 0$ 

This implies that f has at most one pole in $\mathbb { C } \backslash \overline { { B _ { 1 / r } ( 0 ) } }$ (namely, the possible pole at infinity). 

We next note f can have at most finitely many poles in $\overline { { B _ { 1 / r } ( 0 ) } }$ , say $\{ z _ { k } \} _ { k = 1 } ^ { n }$ 

For each $k \in \{ 1 , \ldots , n \}$ we may write 

$$
f (z) = g _ {k} (z) + h _ {k} (z),
$$

where $g _ { k }$ is the principal part of $f$ at $z _ { k }$ and $h _ { k }$ is holomorphic in an open set $U _ { k } \ni z _ { k }$ . Note that $g _ { k }$ is a polynomial in $1 / ( z - z _ { k } )$ 

Furthermore (if there is a pole at infinity) we can write 

$$
F (z) = \tilde {g} _ {\infty} (z) + \tilde {h} _ {\infty} (z)
$$

where $\tilde { g } _ { \infty }$ is the principal part of $F$ at 0 and $\tilde { h } _ { \infty }$ is holomorphic in an open set containing 0. Note that $\tilde { g } _ { \infty }$ is a polynomial in $1 / z$ 

We define $g _ { \infty } ( z ) = \tilde { g } _ { \infty } ( 1 / z )$ and $h _ { \infty } ( z ) = \tilde { h } _ { \infty } ( 1 / z )$ 

Now consider the function 

$$
H (z) = f (z) - g _ {\infty} (z) - \sum_ {k = 1} ^ {n} g _ {k} (z).
$$

Notice that H has removable singularities at each $z _ { k } ,$ so that we may extend H to be holomorphic on all of $\mathbb { C } .$ . 

Moreover, $z \mapsto H ( 1 / z )$ is bounded near $z = 0$ , which implies H is bounded near infinity. 

In particular, we have H is bounded on C so that (by Liouville’s theorem) H must be constant, say $H ( z ) \equiv C$ 

Rearranging we have 

$$
f (z) = C + g _ {\infty} (z) + \sum_ {k = 1} ^ {n} g _ {k} (z),
$$

which implies that $f$ is a rational function, as needed. 

## 5.2. Residue theorem and evaluation of some integrals.

Theorem 5.16 (Residue theorem). Let $\Omega \subset \mathbb { C }$ be an open set and $f : \Omega \to \mathbb { C }$ be meromorphic on Ω. Let $\gamma \subset \Omega$ be a simple closed curve such that f has no poles on $\gamma$ . Then 

$$
\frac {1}{2 \pi i} \int_ {\gamma} f (z) d z = \sum_ {w \in i n t e r i o r \gamma} r e s _ {w} f.
$$

Remark 5.17. Note that if f is holomorphic on $\Omega ,$ , this formula reproduces Cauchy’s theorem. 

Proof. We define $S = \operatorname { i n t e r i o r } ( \gamma )$ 

To begin, we notice that there can only be finitely many poles in $S ,$ say $\{ z _ { j } \} _ { j = 0 } ^ { n } . \ ( W h y _ { \cdot } ^ { \ell } )$ 

We treat the case of one pole $z _ { \mathrm { 0 } } ;$ it should be clear how to generalize the proof to more poles. 

As $f$ is holomorphic in $S \backslash \{ z _ { 0 } \}$ , a familiar argument using Cauchy’s theorem shows 

$$
\int_ {\gamma} f (z) d z = \int_ {\partial B _ {\varepsilon} (z _ {0})} f (z) d z \quad \text { for   all   small } \varepsilon > 0.
$$

(cf. the proof of Lemma 4.33). 

From Theorem 5.10 we can write 

$$
f (z) = \underbrace {\sum_ {n = - m} ^ {- 1} a _ {n} (z - z _ {0}) ^ {n}} _ {:= g (z)} + h (z),
$$

where h is holomorphic. 

As the Cauchy integral formulas imply 

$$
\frac {(k - 1) !}{2 \pi i} \int_ {\partial B _ {\varepsilon} (z _ {0})} \frac {d z}{(z - z _ {0}) ^ {k}} = (k - 1) ^ {s t} \text {derivative of 1 at} z _ {0} = \left\{ \begin{array}{l l} 1 & k = 1 \\ 0 & k > 1, \end{array} \right.
$$

we deduce 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {\varepsilon} (z _ {0})} g (z) d z = a _ {- 1} = \mathrm{res} _ {z _ {0}} f.
$$

On the other hand, Cauchy’s theorem says 

$$
\int_ {\partial B _ {\varepsilon} (z _ {0})} h (z) d z = 0.
$$

We conclude 

$$
\frac {1}{2 \pi i} \int_ {\gamma} f (z) d z = \mathrm{res} _ {z _ {0}} f,
$$

as was needed to show. 

The main use of the residue theorem is the computation of integrals. 

Example 5.5 (Shifting the contour). Consider the integral 

$$
F (\xi) = \int_ {- \infty} ^ {\infty} e ^ {- 2 \pi i x \xi} e ^ {- \pi x ^ {2}} d x \quad \mathrm{for} \quad \xi \geq 0.
$$

(This integral evaluates the Fourier transform of the function $x \mapsto e ^ { - \pi x ^ { 2 } }$ at the point ξ.) 

We first note that $F ( 0 ) = 1 . \ ( C h e c k . ^ { \prime } )$ 

For $\xi > 0$ we complete the square in the integrand to write 

$$
F (\xi) = e ^ {- \pi \xi^ {2}} \int_ {- \infty} ^ {\infty} e ^ {- \pi (x + i \xi) ^ {2}} d x.
$$

“Formally” we would like to make a substitution $y = x + i \xi , d y = d x$ , to see that 

$$
F (\xi) = e ^ {- \pi \xi^ {2}} \int_ {- \infty} ^ {\infty} e ^ {- \pi y ^ {2}} d y = e ^ {- \pi \xi^ {2}} F (0) = e ^ {- \pi \xi^ {2}}.
$$

To make this argument precise we introduce the function $f ( z ) = e ^ { - \pi z ^ { 2 } }$ , which we note is entire. 

For $R > 0$ we let $\gamma _ { R }$ be the boundary of the rectangle with vertices $\pm R , \pm R + i \xi .$ , oriented counter clockwise. 

By the residue theorem (in this case Cauchy’s theorem) we have 

$$
\int_ {\gamma_ {R}} f (z) d z = 0 \quad \text { for   all } \quad R > 0.
$$

We write $\gamma _ { R }$ as the union of four curves $\gamma _ { 1 } , \dots , \gamma _ { 4 }$ , which we parametrize as follows 

$$
\bullet z _ {1} (x) = x, \quad x \in [ - R, R ]
$$

$$
\bullet z _ {2} (x) = R + i x, \qquad x \in [ 0, \xi ]
$$

$$
\bullet z _ {3} (x) = i \xi - x, \quad x \in [ - R, R ]
$$

$$
\bullet z _ {4} (x) = - R + i \xi - i x, \quad x \in [ 0, \xi ].
$$

Thus 

$$
- \int_ {\gamma_ {3}} f (z) d z = \int_ {\gamma_ {1}} f (z) d z + \int_ {\gamma_ {2}} f (z) d z + \int_ {\gamma_ {4}} f (z) d z. (*)
$$

Now, 

$$
\begin{array}{r l}&{- \int_ {\gamma_ {3}} f (z) d z = \int_ {- R} ^ {R} e ^ {- \pi (i \xi - x) ^ {2}} d x = e ^ {\pi \xi^ {2}} \int_ {- R} ^ {R} e ^ {- \pi x ^ {2}} e ^ {2 \pi i x \xi} d x}\\&{\qquad = e ^ {\pi \xi^ {2}} \int_ {- R} ^ {R} e ^ {- \pi x ^ {2}} e ^ {- 2 \pi i x \xi} d x \quad (“ u \mathrm{sub} ”)}\\&{\qquad \rightarrow e ^ {\pi \xi^ {2}} F (\xi) \quad \mathrm{as} \quad R \rightarrow \infty .}\end{array}
$$

Similarly 

$$
\int_ {\gamma_ {1}} f (z) d z = \int_ {- R} ^ {R} e ^ {- \pi x ^ {2}} d x \rightarrow 1 \quad \mathrm{as} \quad R \rightarrow \infty .
$$

We now claim that 

$$
\lim _ {R \to \infty} \left(\int_ {\gamma_ {2}} f (z) d z + \int_ {\gamma_ {4}} f (z) d z\right) = 0,
$$

so that sending $R \to \infty$ in (∗) gives 

$$
e ^ {\pi \xi^ {2}} F (\xi) = 1, \quad \text { i.e. } \quad F (\xi) = e ^ {- \pi \xi^ {2}},
$$

as we hoped to show. 

We deal with $\gamma _ { 2 }$ and leave $\gamma _ { 4 }$ (which is similar) as an exercise. We compute 

$$
\int_ {\gamma_ {2}} f (z) d z = i \int_ {0} ^ {\xi} e ^ {- \pi (R + i x) ^ {2}} d x = i e ^ {- \pi R ^ {2}} \int_ {0} ^ {\xi} e ^ {\pi x ^ {2}} e ^ {- 2 \pi i R x} d x,
$$

so that 

$$
\left| \int_ {\gamma_ {2}} f (z) d z \right| \leq \xi e ^ {\pi \xi^ {2}} e ^ {- \pi R ^ {2}} \rightarrow 0 \quad \text { as } \quad R \rightarrow \infty .
$$

Example 5.6 (Calculus of residues). We can use the residue theorem to evaluate the integral 

$$
I = \int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {4}}.
$$

We define the function 

$$
f (z) = \frac {1}{1 + z ^ {4}}.
$$

We note that f is meromorphic on $\mathbb { C } ,$ with poles at the points $z$ such that $z ^ { 4 } = - 1$ 

Question. For which $z \in \mathbb { C }$ do we have $z ^ { 4 } = - 1 ?$ 

As $z ^ { 4 } + 1$ is a polynomial of degree four, the fundamental theorem of algebra tells us we must have four roots (counting multiplicity). 

For any such root we must have $| z | ^ { 4 } = 1$ , so that $| z | = 1$ and we may write $z = e ^ { i \theta }$ 

Writing $1 = e ^ { i \pi }$ , we have reduced the question to finding $\theta \in [ 0 , 2 \pi )$ such that $e ^ { 4 i \theta } = e ^ { i \pi }$ . That is, 

$$
e ^ {i (4 \theta - \pi)} = 1, \quad \mathrm{i.e.} \quad 4 \theta - \pi = 2 k \pi \quad \mathrm{forsomeinteger} k.
$$

We find 

$$
\theta = \frac {\pi}{4}, \quad \frac {3 \pi}{4}, \quad \frac {5 \pi}{4}, \quad \frac {7 \pi}{4}.
$$

Thus f has simple poles at 

$$
z _ {1} = e ^ {i \pi / 4}, \ldots , z _ {4} = e ^ {7 i \pi / 4}
$$

and we can write 

$$
f (z) = \prod_ {j = 1} ^ {4} \frac {1}{z - z _ {j}}.
$$

Now consider the curve $\gamma _ { R }$ that consists of the three following pieces 

$h _ { R } = \{ x : x \in [ 0 , R ] \}$ , oriented ‘to the right’ 

$c _ { R } = \lbrace R e ^ { i \theta } : 0 \leq \theta \leq \pi / 2 \rbrace$ , oriented counter-clockwise, 

$v _ { R } = \{ i x : x \in [ 0 , R ] \}$ , oriented ’downward’. 

By the residue theorem we have that 

$$
\lim _ {R \to \infty} \int_ {\gamma_ {R}} f (z) d z = \lim _ {R \to \infty} 2 \pi i \sum_ {w \in \mathrm{interior} (\gamma_ {R})} \mathrm{res} _ {w} f = 2 \pi i \mathrm{res} _ {z _ {1}} f.\tag{\((*)\}
$$

Now, we notice that for large R we have 

$$
\left| \int_ {c _ {R}} f (z) d z \right| \leq \frac {2 \cdot \frac {1}{2} \pi R}{R ^ {4}} \rightarrow 0 \quad \mathrm{as} \quad R \rightarrow \infty .
$$

On the other hand, we note 

$$
\lim _ {R \to \infty} \int_ {h _ {R}} f (z) d z = \int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {4}} = I.
$$

We can also compute 

$$
\int_ {v _ {R}} f (z) d z = - \int_ {0} ^ {R} \frac {i d x}{1 + (i x) ^ {4}} = - i \int_ {0} ^ {R} \frac {d x}{1 + x ^ {4}} \rightarrow - i I \quad \mathrm{as} \quad R \rightarrow \infty .
$$

Thus sending $R \to \infty , ( * )$ becomes 

$$
(1 - i) I = 2 \pi i \operatorname{res} _ {z _ {1}} f, \quad \mathrm{i.e.} \quad I = \frac {2 \pi i}{1 - i} \operatorname{res} _ {z _ {1}} f.
$$

It remains to compute the residue: 

$$
\begin{array}{l} \mathrm{res} _ {z _ {1}} f = \lim _ {z \to z _ {1}} [ (z - z _ {1}) f (z) ] = \prod_ {j = 2} ^ {4} \frac {1}{z _ {1} - z _ {j}} = \frac {1}{z _ {1} ^ {3}} \prod_ {j = 2} ^ {4} \frac {1}{1 - \frac {z _ {j}}{z _ {1}}} \\ \qquad = \frac {1}{e ^ {i \frac {3 \pi}{4}} (1 - e ^ {i \frac {\pi}{2}}) (1 - e ^ {i \pi}) (1 - e ^ {i \frac {3 \pi}{2}})} \\ \qquad = \frac {1}{\frac {\sqrt {2}}{2} (- 1 + i) (1 - i) (2) (1 + i)} \\ \qquad = \frac {1}{2 \sqrt {2} (- 1 + i)}. \end{array}
$$

Thus 

$$
I = \frac {2 \pi i}{1 - i} \cdot \frac {1}{2 \sqrt {2} (- 1 + i)} = \frac {2 \pi i}{2 \sqrt {2} (2 i)} = \frac {\pi}{2 \sqrt {2}}.
$$

In the homework you will compute 

$$
\int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {n}}
$$

for all integers $n \geq 2 .$ 

## 5.3. The argument principle and applications.

Theorem 5.18 (Argument principle for holomorphic functions). Let $\Omega \subset \mathbb { C }$ be open and $f : \Omega \to \mathbb { C }$ be holomorphic, with $f \not \equiv 0$ . Let $\gamma \subset \Omega$ be a simple closed curve such that f has no zeros on γ. Then 

$$
\frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (z)}{f (z)} d z = \# \{\text {zeros of f in interior} (\gamma), \text {counting multiplicity} \}.
$$

Proof. Let $S = \operatorname { i n t e r i o r } ( \gamma )$ 

Let $\{ z _ { k } \} _ { k = 1 } ^ { n }$ denote the (finitely many) zeros of f in S. 

As the function $z \mapsto { \frac { f ^ { \prime } ( z ) } { f ( z ) } }$ is holomorphic on $S \backslash \{ z _ { k } \} _ { k = 1 } ^ { n }$ , a familiar argument using Cauchy’s theorem shows that 

$$
\frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (z)}{f (z)} d z = \sum_ {k = 1} ^ {n} \frac {1}{2 \pi i} \int_ {\partial B _ {k}} \frac {f ^ {\prime} (z)}{f (z)} d z,
$$

where $B _ { k } \subset S$ is any suficiently small ball containing $z _ { k }$ . 

Thus it sufices to show that if $z _ { k }$ is a zero of order $m _ { k }$ we have 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {k}} \frac {f ^ {\prime} (z)}{f (z)} d z = m _ {k}.
$$

To this end we use Lemma 5.12 to write 

$$
f (z) = \left(z - z _ {k}\right) ^ {m _ {k}} g _ {k} (z) \quad \text { for } \quad z \in B _ {k},
$$

where $g _ { k }$ is holomorphic and $g _ { k } ( z ) \neq 0 \ \mathrm { f o r } \ z \in B _ { k }$ 

Thus 

$$
f ^ {\prime} (z) = m _ {k} (z - z _ {k}) ^ {m _ {k} - 1} g _ {k} (z) + (z - z _ {k}) ^ {m} g _ {k} ^ {\prime} (z) \qquad (z \in B _ {k})
$$

so that 

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {m _ {k}}{z - z _ {k}} + \underbrace {\frac {g _ {k} ^ {\prime} (z)}{g _ {k} (z)}} _ {\text {holomorphic}} \qquad (z \in B _ {k}).
$$

Thus by Cauchy’s theorem: 

$$
\frac {1}{2 \pi i} \int_ {\partial B _ {k}} \frac {f ^ {\prime} (z)}{f (z)} d z = \frac {m _ {k}}{2 \pi i} \int_ {\partial B _ {k}} \frac {d z}{z - z _ {k}} + 0 = m _ {k} W _ {\partial B _ {k}} (z _ {k}) = m _ {k},
$$

as was needed to show. 

Remark 5.19. Let Ω, f, and $\gamma$ be as above. Let γ be parametrized by $z ( t )$ for $t \in [ a , b ]$ . Consider the curve $f \circ \gamma$ , parametrized by $f ( z ( t ) )$ for $t \in [ a , b ]$ . Then 

$$
W _ {f \circ \gamma} (0) = \frac {1}{2 \pi i} \int_ {f \circ \gamma} \frac {d z}{z} = \frac {1}{2 \pi i} \int_ {a} ^ {b} \frac {[ f \circ z ] ^ {\prime} (t)}{f (z (t))} d t = \frac {1}{2 \pi i} \int_ {a} ^ {b} \frac {f ^ {\prime} (z (t)) z ^ {\prime} (t)}{f (z (t))} d t = \frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (z)}{f (z)} d z.
$$

Thus 

$$
W _ {f \circ \gamma} (0) = \# \{\text { zeros   of } f \text { in   interior } (\gamma) \}.
$$

In particular if f has n zeros inside $\gamma$ then the argument of $f ( z )$ increases by 2πn as z travels around $\gamma$ . 

(This explains the terminology “argument principle”.) 

There is also an argument principle for meromorphic functions. It works similarly, but poles count as zeros of negative order. 

Theorem 5.20 (Argument principle for meromorphic functions). Let $\Omega \subset \mathbb { C }$ be open and $f : \Omega \to \mathbb { C }$ be meromorphic. Let $\gamma \subset \Omega$ be a simple closed curve such that f has no zeros or poles on γ. Then 

$$
\begin{array}{r l} \frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (z)}{f (z)} d z = & \# \{\text {zeros of f in interior} (\gamma), \text {counting multiplicity} \} \\ & - \# \{\text {poles of f in interior} (\gamma), \text {counting multiplicity} \} \end{array}
$$

Proof. Arguing as in the proof of Theorem 5.18, we find that it sufices to show the following: 

If $z _ { \mathrm { 0 } }$ is a pole of $f$ of order $m ,$ , then 

$$
\frac {1}{2 \pi i} \int_ {\partial B} \frac {f ^ {\prime} (z)}{f (z)} d z = - m
$$

where B is any suficiently small ball containing $z _ { \mathrm { 0 } }$ . 

To this end we use Lemma 5.14 to write 

$$
f (z) = (z - z _ {0}) ^ {- m} h (z) \qquad (z \in B),
$$

where h is holomorphic and $h ( z ) \neq 0$ for $z \in B$ 

Thus 

$$
f ^ {\prime} (z) = - m (z - z _ {0}) ^ {- m - 1} h (z) + (z - z _ {0}) ^ {- m} h ^ {\prime} (z)
$$

so that 

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {- m}{z - z _ {0}} + \underbrace {\frac {h ^ {\prime} (z)}{h (z)}} _ {\text { holomorphic }} \qquad (z \in B).
$$

Thus by Cauchy’s theorem: 

$$
\frac {1}{2 \pi i} \int_ {\partial B} \frac {f ^ {\prime} (z)}{f (z)} d z = - m \frac {1}{2 \pi i} \int_ {\partial B} \frac {d z}{z - z _ {0}} + 0 = - m W _ {\partial B} (z _ {0}) = - m,
$$

as needed. 

Corollary 5.21 (Rouch´e’s theorem). Let $\Omega \subset \mathbb { C }$ be open and $\gamma \subset \Omega$ be a simple closed curve. Let $f , g : \Omega \to \mathbb { C }$ be holomorphic. If 

$$
| f (z) | > | g (z) | \quad \text {   for   all   } \quad z \in \gamma ,
$$

then f and $f + g$ have the same number of zeros in the interior $o f \gamma$ 

Remark 5.22. One can interpret Rouch´e’s theorem as follows: if you walk your dog around a flagpole such that the leash length is always less than your distance to the flagpole, then your dog circles the flagpole as many times as you do. $( f  \mathrm { y o u } , g  $ leash, $f + g  \mathrm { d o g } , 0  \mathrm { d a g p o l e . } )$ 

This theorem remains true if we replace (∗) with the weaker hypothesis 

$$
| g (z) | <   | f (z) | + | f (z) + g (z) | \quad \text { for   all } \quad z \in \gamma , \quad (*)
$$

which means that the flagpole never obscures your view of the dog. (See homework.) 

Proof of Rouch´e’s theorem. For $t \in [ 0 , 1 ]$ consider the holomorphic function $z \mapsto f ( z ) + t g ( z )$ 

We first note that 

$$
| f (z) | > | g (z) | \implies | f (t) + t g (z) | > 0 \quad \text { for } \quad z \in \gamma , \quad t \in [ 0, 1 ].
$$

It follows that the function 

$$
n (t) := \frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (z) + t g ^ {\prime} (z)}{f (z) + t g (z)} d z
$$

is continuous for $t \in [ 0 , 1 ]$ 

We now notice that by the argument principle, 

$$
n (t) = \# \{\text { zeros   of } f + t g \text { inside } \gamma \}.
$$

In particular n is integer-valued. 

As continuous integer-valued functions are constant, we conclude $n ( 0 ) = n ( 1 )$ , which gives the result.  

Remark 5.23. Rouch´e’s theorem allows for a very simple proof of the fundamental theorem of algebra. (See homework.) 

With Rouch´e’s theorem in place, we can prove an important topological property of holomorphic functions. 

Theorem 5.24 (Open mapping theorem). Let $\Omega \subset \mathbb { C }$ be open and connected, and let $f : \Omega \to \mathbb { C }$ be holomorphic and non-constant. Then 

$$
f (\Omega) := \{f (z): z \in \Omega \} = \{w \in \mathbb {C} \mid \exists z \in \Omega : f (z) = w \}
$$

is open. 

Proof. Let $w _ { 0 } \in f ( \Omega )$ . We need to show that 

$$
\text { there   exists } \varepsilon > 0 \quad \text { such   that } \quad B _ {\varepsilon} (w _ {0}) \subset f (\Omega).\tag{\((*)\}
$$

To this end, we first choose $z _ { 0 } \in \Omega$ such that $f ( z _ { 0 } ) = w _ { 0 }$ 

As Ω is open and f is non-constant, we may find $\delta > 0$ such that 

$B _ { \delta } ( z _ { 0 } ) \subset \Omega ,$ 

$f ( z ) \neq w _ { 0 } \mathrm { ~ f o r ~ } z \in \partial B _ { \delta } ( z _ { 0 } ) .$ 

In particular, as $\partial B _ { \delta } ( z _ { 0 } )$ is compact and $f$ is continuous, we find 

there exists $\varepsilon > 0$ such that $| f ( z ) - w _ { 0 } | > \varepsilon \quad \mathrm { f o r } \ z \in \partial B _ { \delta } ( z _ { 0 } )$ 

We will now show that $B _ { \varepsilon } ( w _ { 0 } ) \subset f ( \Omega )$ , so that (∗) holds. 

Fix $w \in B _ { \varepsilon } ( w _ { 0 } )$ and write 

$$
f (z) - w = \underbrace {f (z) - w _ {0}} _ {:= F (z)} + \underbrace {w _ {0} - w} _ {:= G (z)}.
$$

Note that for $z \in \partial B _ { \delta } ( z _ { 0 } )$ we have 

$$
| F (z) | > \varepsilon = | G (z) |,
$$

so that Rouch´e’s theorem implies that F and $F + G$ have the same number of zeros in $B _ { \delta } ( z _ { 0 } )$ 

As $F ( z _ { 0 } ) = 0$ , we conclude that $F + G$ has at least one zero in $B _ { \delta } ( z _ { 0 } )$ . That is, 

there exists $z \in B _ { \delta } ( z _ { 0 } )$ such that $f ( z ) = w .$ 

That is, $w \in f ( \Omega )$ . We conclude $B _ { \varepsilon } ( w _ { 0 } ) \subset f ( \Omega )$ , as was needed to show. 

We turn to one final property of holomorphic functions. 

Theorem 5.25 (Maximum principle). Let $\Omega \subset \mathbb { C }$ be open, bounded, and connected and $f : \Omega \to \mathbb { C }$ holomorphic. If there exists $z _ { 0 } \in \Omega$ such that 

$$
| f (z _ {0}) | = \max _ {z \in \overline {{\Omega}}} | f (z) |,\tag{\( (*) \}
$$

then f is constant. 

In particular, if f is non-constant then $| f |$ attains its maximum on ∂Ω. 

Proof. Suppose (∗) holds for some $z _ { 0 } \in \Omega$ 

Suppose toward a contradiction that f is not constant. 

Then $f ( \Omega )$ is open, and hence there exists $\varepsilon > 0$ such that $B _ { \varepsilon } ( f ( z _ { 0 } ) ) \subset f ( \Omega )$ 

However, this implies that 

$$
\exists z \in \Omega : | f (z) | > | f (z _ {0}) |,
$$

contradicting (∗). 

Remark 5.26. The hypothesis that Ω is bounded is essential. Indeed, consider $f ( z ) = e ^ { - i z ^ { 2 } }$ on 

$$
\Omega = \{z: \operatorname{Re} (z) > 0, \operatorname{Im} (z) > 0 \}.
$$

Then $| f ( z ) | = 1$ for $z \in \partial \Omega$ but $f ( z )$ is unbounded in Ω. 

5.4. The complex logarithm. The function $\begin{array} { r } { f ( z ) = \frac { 1 } { z } } \end{array}$ is holomorphic in $\mathbb { C } \backslash \{ 0 \}$ 

By analogy to the real-valued case, we may expect that f has a primitive in $\mathbb { C } \backslash \{ 0 \}$ , namely $^ { \mathrm { 6 6 } } \log ( z ) . ^ { \mathrm { 9 } }$ 

However, f does not have a primitive in $\mathbb { C } \backslash \{ 0 \}$ , since 

$$
\int_ {\gamma} \frac {d z}{z} = 2 \pi i W _ {\gamma} (0),
$$

which is nonzero for any closed curve γ enclosing 0. 

We next show that we can indeed define a primitive for $f ,$ but only in certain subsets of $\mathbb { C } .$ . 

Theorem 5.27 (Existence of logarithm). Let $\Omega \subset \mathbb { C }$ be simply connected with $1 \in \Omega$ but $0 \not \in \Omega$ Then there exists $F : \Omega  \mathbb { C }$ such that 

(i) F is holomorphic in Ω, 

(ii) $e ^ { F ( z ) } = z \ f o r \ z \in \Omega .$ 

(iii) F(r) = log r when $r \in \mathbb { R }$ is suficiently close to 1. 

We write $F ( z ) = \log _ { \Omega } z .$ 

Remark 5.28. By (ii) and the chain rule, we can deduce $\begin{array} { r } { F ^ { \prime } ( z ) = \frac { 1 } { z } } \end{array}$ . This will also be clear from the proof of Theorem 5.27. 

Proof of Theorem 5.27. For $z \in \Omega$ we let $\gamma$ be a curve in Ω joining 1 to z and define 

$$
F (z) = \int_ {\gamma} \frac {d w}{w}.
$$

As $0 \not \in \Omega$ , the function $w \mapsto { \frac { 1 } { w } }$ is holomorphic on $\Omega .$ 

As Ω is simply connected, we note that F is independent of $\gamma .$ . 

Arguing as we did long ago (to prove existence of primitives; see Theorems 4.30 and 4.32), we find that F is holomorphic with $\begin{array} { r } { \dot { F } ^ { \prime } ( z ) = \frac { 1 } { z } } \end{array}$ . This proves (i). 

For (ii) we compute 

$$
\frac {d}{d z} (z e ^ {- F (z)}) = e ^ {- F (z)} - z F ^ {\prime} (z) e ^ {- F (z)} = e ^ {- F (z)} - z \frac {1}{z} e ^ {- F (z)} = 0.
$$

As Ω is connected we deduce that $z e ^ { - F ( z ) }$ is constant. 

$\mathrm { A s } ~ e ^ { - F ( 1 ) } = e ^ { 0 } = 1$ , we conclude $z e ^ { - F ( z ) } \equiv 1$ , which gives (ii). 

Finally we note that if $r \in \mathbb { R }$ is suficiently close to 1 then 

$$
F (r) = \int_ {1} ^ {r} {\frac {d x}{x}} = \log r,
$$

as needed. 

Definition 5.29. If $\Omega = \mathbb { C } \backslash ( - \infty , 0 ]$ , we call $\log _ { \Omega }$ the principal branch of the logarithm and write $\log _ { \Omega } z = \log z .$ 

Remark 5.30. 

(i) $\operatorname { I f } z = r e ^ { i \theta }$ with $r > 0$ and $| \theta | < \pi ,$ , so that $z \in \mathbb { C } \backslash ( - \infty , 0 ]$ , then we have 

$$
\log z = \log r + i \theta .
$$

Indeed, we can let $\gamma = \gamma _ { 1 } \cup \gamma _ { 2 }$ , where $\gamma _ { 1 } = [ 1 , r ] \subset \mathbb { R }$ and $\gamma _ { 2 } = \{ r e ^ { i t } : t \in [ 0 , \theta ] \}$ , and compute 

$$
\log z = \int_ {1} ^ {r} {\frac {d x}{x}} + \int_ {0} ^ {\theta} {\frac {i r e ^ {i t}}{r e ^ {i t}}} d t = \log r + i \theta .
$$

(ii) Beware: in general, log $z _ { 1 } z _ { 2 } \neq \log z _ { 1 } + \log z _ { 2 }$ 

Indeed, if $z _ { 1 } = z _ { 2 } = e ^ { \frac { 2 \pi i } { 3 } }$ then log $\begin{array} { r } { z _ { 1 } = \log z _ { 2 } = \frac { 2 \pi i } { 3 } } \end{array}$ , while log $z _ { 1 } z _ { 2 } = - \frac { 2 \pi i } { 3 }$ . (Check!) 

(iii) One can compute the following series expansion: 

$$
\log (1 + z) = - \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{n} z ^ {n} \quad \text { for } \quad | z | <   1. \quad (C h e c k!)
$$

(iv) Let $\Omega \subset \mathbb { C }$ be simply connected with $1 \in \Omega$ but $0 \not \in \Omega$ , and let $\alpha \in \mathbb { C }$ . For $z \in \Omega$ we can now define 

$$
z ^ {\alpha} := e ^ {\alpha \log_ {\Omega} z}.
$$

One can check that $1 ^ { \alpha } = 1 , z ^ { n }$ agrees with the “usual” definition, and $( z ^ { \frac { 1 } { n } } ) ^ { n } = z$ 

We close this section with the following generalization of Theorem 5.27. 

Theorem 5.31. Let $\Omega \subset \mathbb { C }$ be simply connected. Let $f : \Omega  \mathbb { C }$ be holomorphic and satisfy $f ( z ) \neq 0$ for $a n y \ z \in \Omega$ . Then there exists a holomorphic $g : \Omega \to \mathbb { C }$ such that 

$$
f (z) = e ^ {g (z)}.
$$

We write $g ( z ) = \log _ { \Omega } f ( z )$ 

Proof. Let $z _ { 0 } \in \Omega$ and choose $c _ { 0 } \in \mathbb { C }$ such that $e ^ { c _ { 0 } } = f ( z _ { 0 } )$ 

For $z \in \Omega$ , we let γ be any curve in Ω joining $z _ { \mathrm { 0 } }$ to z and define 

$$
g (z) = c _ {0} + \int_ {\gamma} \frac {f ^ {\prime} (w)}{f (w)} d w.
$$

As f is holomorphic and non-zero, the function $w \mapsto { \frac { f ^ { \prime } ( w ) } { f ( w ) } }$ is holomorphic on Ω. 

As Ω is simply connected, we note that g is independent of γ. 

We also find that g is holomorphic on Ω, with $\begin{array} { r } { g ^ { \prime } ( z ) = \frac { f ^ { \prime } ( z ) } { f ( z ) } } \end{array}$ 

On the other hand, we can compute 

$$
\frac {d}{d z} \big [ f (z) e ^ {- g (z)} \big ] = e ^ {- g (z)} \big [ f ^ {\prime} (z) - f (z) g ^ {\prime} (z) \big ] = e ^ {- g (z)} \big [ f ^ {\prime} (z) - f (z) \frac {f ^ {\prime} (z)}{f (z)} \big ] = 0.
$$

As Ω is connected we deduce $f ( z ) e ^ { - g ( z ) }$ is constant. 

$\mathrm { A s } \ e ^ { g ( z _ { 0 } ) } = e ^ { c _ { 0 } } = f ( z _ { 0 } )$ , we conclude that $f ( z ) \equiv e ^ { g ( z ) }$ , as was needed to show. 

## 6. Entire functions

We turn to the study of entire functions, in particular the following question: given a sequence $\{ a _ { k } \} _ { k = 1 } ^ { \infty } \subset \mathbb { C }$ , is there a entire function whose zeros are precisely $a _ { k } \mathrm { ? }$ 

By the uniqueness theorem, a necessary condition is that lim $\begin{array} { r } { \mathsf { 1 } _ { k \to \infty } \left| a _ { k } \right| \to \infty } \end{array}$ 

But is this condition also suficient? 

Convention. Throughout this section we always exclude the case $f \equiv 0$ 

6.1. Infinite products. We first turn to the question of infinite products of complex numbers and functions. 

Definition 6.1. Let $\{ a _ { n } \} _ { n = 1 } ^ { \infty } \subset \mathbb { C }$ . We say the infinite product $\textstyle \prod _ { n = 1 } ^ { \infty } ( 1 + a _ { n } )$ converges if the limit lim $\begin{array} { r } { N \to \infty \prod _ { n = 1 } ^ { N } ( 1 + a _ { n } ) } \end{array}$ exists. 

The following result gives a useful criterion for convergence. 

Theorem 6.2. Let $\{ a _ { n } \} _ { n = 1 } ^ { \infty } \subset \mathbb { C }$ . If the series $\textstyle \sum _ { n } a _ { n }$ converges absolutely, then the product $\textstyle \prod _ { n = 1 } ^ { \infty } ( 1 + a _ { n } )$ converges. Moreover the product converges to zero if and only if one of its factors is zero. 

Proof. Recall that 

$$
\log (1 + z) = - \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{n} z ^ {n} \quad \text { for } \quad | z | <   1,
$$

with $1 + z = e ^ { \log ( 1 + z ) }$ . In particular $| \log ( 1 + z ) | \leq C | z | { \mathrm { ~ f o r ~ } } | z | \leq { \frac { 1 } { 2 } }$ 

Note that loss of generality, we may assume $\left| a _ { n } \right| < { \frac { 1 } { 2 } }$ for all $n . \mathrm { ~  ~ { ~ \phi ~ } ~ } ( W h y ? )$ 

Thus we can write 

$$
\prod_ {n = 1} ^ {N} (1 + a _ {n}) = \prod_ {n = 1} ^ {N} e ^ {\log (1 + a _ {n})} = e ^ {\sum_ {n = 1} ^ {N} \log (1 + a _ {n})}.
$$

We now estimate 

$$
\sum_ {n = 1} ^ {N} | \log (1 + a _ {n}) | \leq C \sum_ {n = 1} ^ {N} | a _ {n} |
$$

to see that the series $\textstyle \sum _ { n } \log ( 1 + a _ { n } )$ converges absolutely. 

In particular 

$$
\text { there   exists } \quad \ell \in \mathbb {C} \quad \text { such   that } \quad \lim _ {N \to \infty} \sum_ {n = 1} ^ {N} \log (1 + a _ {n}) = \ell .
$$

By continuity, we have that $e ^ { \sum _ { n = 1 } ^ { N } \log ( 1 + a _ { n } ) } \to e ^ { \ell } ;$ , which shows that $\textstyle \prod _ { n } ( 1 + a _ { n } )$ converges $( \mathrm { t o } ~ e ^ { \ell } )$ 

To conclude the proof we note that if $1 + a _ { n } = 0$ for some n then the product is zero, while if $1 + a _ { n } \neq 0$ for any n then the product is non-zero since it is of the form $e ^ { \bar { \ell } } .$  

For products of functions, we have the following. 

Theorem 6.3. Let $\Omega \subset \mathbb { C }$ be open and suppose $F _ { n } : \Omega \to \mathbb { C }$ is a sequence of holomorphic functions. If there exist $c _ { n } > 0$ such that 

$| F _ { n } ( z ) - 1 | \leq c _ { n }$ for all n and $a l l z \in \Omega$ 

$\textstyle \sum _ { n } c _ { n } < \infty ,$ 

then 

(i) the products $\textstyle \prod _ { n = 1 } ^ { \infty } F _ { n } ( z )$ converge uniformly on Ω to a holomorphic function $F ( z )$ 

(ii) if each $F _ { n }$ is nonzero on Ω, then so is $F _ { \mathbf { \alpha } }$ . 

Proof. For $z \in \Omega$ we may write 

$$
F _ {n} (z) = 1 + a _ {n} (z), \quad \mathrm{with} \quad | a _ {n} (z) | \leq c _ {n},
$$

and argue as in Theorem 6.2 to see that $\prod _ { n } F _ { n } ( z )$ converges. Moreover the convergence is uniform in z, since the bounds on $a _ { n } ( z )$ are. 

Denoting the limit function by $F ( z )$ , we note that since F is the uniform limit of holomorphic functions, it is holomorphic. 

Note that (ii) follows from the second statement in Theorem 6.2. 

6.2. Weierstrass infinite products. We return to our original question. 

Theorem 6.4 (Weierstrass’s theorem). Suppose $\{ a _ { n } \} _ { n = 1 } ^ { \infty } \subset \mathbb { C }$ satisfies $\begin{array} { r } { \operatorname* { l i m } _ { n  \infty } | a _ { n } | = \infty } \end{array}$ . Then there exists an entire function $f : \mathbb { C } \to \mathbb { C }$ such that $\left\{ a _ { n } \right\}$ are precisely the zeros of $f$ . 

Furthermore any other entire function with precisely these zeros is of the form $f e ^ { g }$ for some entire function $g .$ 

As a first attempt, one could try 

$$
f (z) = \prod_ {n = 1} ^ {\infty} (1 - \frac {z}{a _ {n}}).
$$

However, depending on the sequence $\left\{ a _ { n } \right\}$ this product may not converge. 

The solution to this problem (due to Weierstrass in 1894) is to insert factors that guarantee convergence of the product without afecting the zeros. 

Definition 6.5. For an integer $k \geq 0$ we define the canonical factors $E _ { k } : \mathbb { C } \to \mathbb { C }$ by 

$$
\begin{array}{l} E _ {0} (z) = (1 - z), \\ E _ {k} (z) = (1 - z) e ^ {z + z ^ {2} / 2 + \dots + z ^ {k} / k} \quad (k \geq 1). \end{array}
$$

We call k the degree of $E _ { k }$ . 

Note that $E _ { k } ( 1 ) = 0$ for all $k \geq 0$ . In fact we will prove a rate of convergence to zero as $z  1$ 

Lemma 6.6 (Bounds for $E _ { k } )$ . For all k we have: 

$$
(i) \quad | z | \leq \frac {1}{2} \implies | 1 - E _ {k} (z) | \leq 2 e | z | ^ {k + 1}
$$

Proof. For $| z | \leq { \frac { 1 } { 2 } }$ we can write $\log ( 1 - z )$ in a power series 

$$
\log (1 - z) = - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n},
$$

with $1 - z = e ^ { \log ( 1 - z ) }$ . Thus 

$$
E _ {k} (z) = e ^ {\log (1 - z) + z + z ^ {2} / 2 + \dots + z ^ {k} / k} = e ^ {- \sum_ {j = k + 1} ^ {\infty} z ^ {j} / j}.
$$

We now notice that since $| z | \leq { \frac { 1 } { 2 } }$ , we have 

$$
\left| \sum_ {j = k + 1} ^ {\infty} \frac {z ^ {j}}{j} \right| \leq | z | ^ {k + 1} \sum_ {j = k + 1} ^ {\infty} | z | ^ {j - k - 1} \leq | z | ^ {k + 1} \sum_ {j = 0} ^ {\infty} (\frac {1}{2}) ^ {j} \leq 2 | z | ^ {k + 1} \leq 1.
$$

Thus using the estimate 

$$
\left| 1 - e ^ {w} \right| \leq e | w | \quad \text { for } \quad | w | \leq 1, \quad (C h e c k!)
$$

we find 

$$
| 1 - E _ {k} (z) | = | 1 - e ^ {- \sum_ {j = k + 1} ^ {\infty} z ^ {j} / j} | \leq e \bigg | \sum_ {j = k + 1} ^ {\infty} \frac {z ^ {j}}{j} \bigg | \leq 2 e | z | ^ {k + 1},
$$

which gives (i). 

 

Proof of Theorem $6 . 4 \cdot$ . We first let 

$$
m = \# \{n: a _ {n} = 0 \} <   \infty
$$

and then redefine the sequence so that $0 \not \in \{ a _ { n } \} _ { n = 1 } ^ { \infty }$ 

We define the holomorphic functions $f _ { N } : \mathbb { C } \to \mathbb { C }$ by 

$$
f _ {N} (z) = z ^ {m} \prod_ {n = 1} ^ {N} E _ {n} (\frac {z}{a _ {n}}).
$$

$$
R > 0
$$

$$
f _ {N}
$$

$$
B _ {R} (0)
$$

We define the sets 

$$
S _ {1} = \{n: | a _ {n} | \leq 2 R \}, \quad S _ {2} = \{n: | a _ {n} | > 2 R \}.
$$

As $\left| a _ { n } \right| \to \infty ,$ we have $\# S _ { 1 } < \infty$ . Thus we may write 

$$
f _ {N} (z) = z ^ {m} g _ {N} (z) h _ {N} (z),
$$

where $g _ { N } , h _ { N }$ are the holomorphic functions given by 

$$
g _ {N} (z) = \prod_ {n \in S _ {1}, n \leq N} E _ {n} (\frac {z}{a _ {n}}) \quad \text { and } \quad h _ {N} (z) = \prod_ {n \in S _ {2}, n \leq N} E _ {n} (\frac {z}{a _ {n}}).
$$

Note that $\# S _ { 1 } < \infty$ implies that 

$$
\text {   for   all   } \quad N \geq N _ {0} := \# S _ {1}, \quad g _ {N} = g _ {N _ {0}}.
$$

Now for $n \in S _ { 2 }$ and $z \in B _ { R } ( 0 )$ we have 

$$
\left| a _ {n} \right| > 2 R > 2 | z | \implies \left| \frac {z}{a _ {n}} \right| \leq \frac {1}{2}.
$$

Thus by the lemma for $n \in S _ { 2 }$ we have 

$$
| E _ {n} (\frac {z}{a _ {n}}) - 1 | \leq 2 e | \frac {z}{a _ {n}} | ^ {n + 1} \leq \frac {e}{2 ^ {n}}.
$$

Applying Theorem 6.3 with $\begin{array} { r } { F _ { n } ( z ) = E _ { n } ( \frac { z } { a _ { n } } ) } \end{array}$ and $\textstyle c _ { n } = { \frac { e } { 2 ^ { n } } }$ , we conclude that $h _ { N }$ (and hence $f _ { N } )$ converges uniformly on $B _ { R } ( 0 )$ 

Furthermore, for $n \in S _ { 2 }$ , we have that $\textstyle E _ { n } { \bigl ( } { \frac { z } { a _ { n } } } { \bigr ) }$ is nonzero on $B _ { R } ( 0 )$ , and hence by Theorem 6.3 the same is true for the limit of the $h _ { N }$ 

On the other hand for $N \geq N _ { 0 }$ , we have $g _ { N } = 0$ precisely when $z = a _ { n }$ for $| a _ { n } | \leq 2 R$ 

Conclusion. The infinite product 

$$
f (z) = z ^ {m} \prod_ {n = 1} ^ {\infty} E _ {n} (\frac {z}{a _ {n}})
$$

converges to a holomorphic function on $B _ { R } ( 0 )$ , with a zero of order m at zero, with all other zeros precisely at $\{ a _ { n } : | a _ { n } | < R \}$ 

Thus this function has all of the desired properties on $B _ { R } ( 0 )$ 

However, as R was arbitrary, this (together with the uniqueness theorem) implies that f converges and has all of the desired properties on all of C. 

Finally, if h is another entire function that vanishes precisely at the sequence $\left\{ a _ { n } \right\}$ , then the function $\textstyle { \frac { h } { f } }$ is (more precisely, can be extended to) an entire function with no zeros. 

Thus by Theorem 5.31, there exists an entire function g such that $\begin{array} { r } { \frac { h } { f } = e ^ { g } } \end{array}$ , that is, $\boldsymbol { h } = f { \boldsymbol { e } } ^ { g }$ , as needed.  

To summarize: for any sequence $\left\{ a _ { n } \right\}$ such that $| a _ { n } | $ ∞ there exist entire functions with zeros given by $\left\{ a _ { n } \right\}$ , and they are all of the form 

$$
f (z) = e ^ {g (z)} z ^ {m} \prod_ {n: a _ {n} \neq 0} E _ {n} (\frac {z}{a _ {n}})
$$

for some entire function $g .$ 

Our next goal is a refinement of this fact (due to Hadamard) in the case that we can control the growth of f as $| z | \to \infty$ 

## 6.3. Functions of finite order.

Definition 6.7. Let $f : \mathbb { C } \to \mathbb { C }$ be entire. If there exist $\rho , A , B > 0$ such that 

$$
\text {   for   all   } \quad z \in \mathbb {C} \quad | f (z) | \leq A e ^ {B | z | ^ {\rho}},
$$

then we say f has order of growth $\leq \rho .$ 

We define the order of growth of $f$ by 

$$
\rho_ {f} = \inf \{\rho > 0: f \text {   has   order   } \leq \rho \}.
$$

Definition 6.8. Let $R > 0$ and let $f : B _ { R } ( 0 ) \to \mathbb { C }$ be holomorphic. For $0 < r < R$ we let $n _ { f } ( r )$ denote the number of zeros of $f$ inside $B _ { r } ( 0 )$ 

Remark 6.9. Note that $n _ { f }$ is an increasing function, that is, $r _ { 2 } > r _ { 1 } \implies n _ { f } ( r _ { 2 } ) \geq n _ { f } ( r _ { 1 } )$ 

We can relate the order of an entire function to its zeros. 

Theorem 6.10. If $f : \mathbb { C } \to \mathbb { C }$ is entire and has order of growth $\leq \rho ;$ then 

(i) there exists $C > 0$ such that $| n _ { f } ( r ) | \le C r ^ { \rho }$ for all large $r > 0$ 

(ii) if $\{ z _ { k } \} \subset \mathbb { C } \backslash \{ 0 \}$ denote the zeros of $f ,$ then for any $s > \rho$ we have 

$$
\sum_ {k} \frac {1}{| z _ {k} | ^ {s}} <   \infty .
$$

Remark 6.11. The condition $s > \rho$ in (ii) is sharp. To see this, consider $f ( z ) = \sin \pi z$ , which has simple zeros at each $k \in \mathbb { Z }$ 

As $\begin{array} { r } { f ( z ) = \frac { 1 } { 2 i } [ e ^ { i \pi z } - e ^ { - i \pi z } ] } \end{array}$ , we find that $| f ( z ) | \leq e ^ { \pi | z | }$ so that $f$ has order of growth $\leq 1$ 

We now note that $\scriptstyle \sum _ { n \neq 0 } { \frac { 1 } { | n | ^ { s } } } < \infty$ if and only if $s > 1 . \ \square$ 

We have some work to do before we can prove Theorem 6.10. 

We begin with a lemma. 

Lemma 6.12 (Mean value property). Let $z _ { 0 } \in \mathbb { C }$ and $R > 0$ , and let $f : B _ { R } ( z _ { 0 } ) \to \mathbb { C }$ be holomorphic. Then 

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta \quad \text {   for   all   } \quad 0 <   r <   R.
$$

Proof. We use the Cauchy integral formula to write 

$$
f (z _ {0}) = \frac {1}{2 \pi i} \int_ {\partial B _ {r} (z _ {0})} \frac {f (z)}{z - z _ {0}} d z.
$$

Parametrizing $\partial B _ { r } ( z _ { 0 } )$ by $z ( \theta ) = z _ { 0 } + r e ^ { i \theta }$ for $\theta \in [ 0 , 2 \pi ]$ , we find 

$$
f (z _ {0}) = \frac {1}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {f (z _ {0} + r e ^ {i \theta})}{r e ^ {i \theta}} i r e ^ {i \theta} d \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta .
$$

Next we derive “Jensen’s formula”. 

Proposition 6.13 (Jensen’s formula). Let $R > 0$ and suppose $\Omega \subset \mathbb { C }$ is open, with $\overline { { B _ { R } ( 0 ) } } \subset \Omega$ 

Suppose $f : \Omega \to \mathbb { C }$ is holomorphic, satisfies $f ( 0 ) \neq 0$ , and is nonzero on $\partial B _ { R } ( 0 )$ 

$I f \left\{ z _ { k } \right\} _ { k = 1 } ^ { n }$ denote the zeros of f in $B _ { R } ( 0 )$ , counting multiplicity, then 

$$
\log | f (0) | = \sum_ {k = 1} ^ {n} \log \left(\frac {| z _ {k} |}{R}\right) + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (R e ^ {i \theta}) | d \theta .
$$

Proof. By considering the rescaled function $\textstyle f _ { R } ( z ) : = f ( { \frac { z } { R } } )$ , we see that it sufices to treat the case $R = 1$ 

Define the “Blaschke product” $g : { \overline { { B _ { 1 } ( 0 ) } } } \to \mathbb { C }$ by 

$$
g (z) = \prod_ {k = 1} ^ {n} \frac {z - z _ {k}}{1 - \bar {z _ {k}} z}.
$$

We note that $g : B _ { 1 } ( 0 ) \to B _ { 1 } ( 0 )$ is holomorphic, with $g : \partial B _ { 1 } ( 0 )  \partial B _ { 1 } ( 0 )$ . (See Homework 1.) 

Furthermore, g has the same zeros as f (counting multiplicity). 

It follows that the function $z \mapsto { \frac { f ( z ) } { g ( z ) } }$ is (more precisely, can be extended to) a holomorphic function on $B _ { 1 } ( 0 )$ with no zeros inside $B _ { 1 } ( 0 )$ 

Thus, as $B _ { 1 } ( 0 )$ is simply connected we may use Theorem 5.31 to construct a holomorphic function $h : B _ { 1 } ( 0 ) \to \mathbb { C }$ such that $\begin{array} { r } { \frac { f } { g } = e ^ { h } } \end{array}$ 

Note that 

$$
\left| \frac {f (z)}{g (z)} \right| = | e ^ {h (z)} | = | e ^ {\operatorname{Re} h (z) + i \operatorname{Im} h (z)} | = e ^ {\operatorname{Re} h (z)} \implies \log \left| \frac {f (z)}{g (z)} \right| = \operatorname{Re} (h (z)).
$$

Thus applying the mean value formula to the h and taking the real part yields 

$$
\log \left| \frac {f (0)}{g (0)} \right| = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \left| \frac {f (e ^ {i \theta})}{g (e ^ {i \theta})} \right| d \theta .
$$

As $| g ( e ^ { i \theta } ) | \equiv 1$ , we find 

$$
\log | f (0) | = \log | g (0) | + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (e ^ {i \theta}) | d \theta .
$$

Noting that 

$$
g (0) = \prod_ {k = 1} ^ {n} z _ {k} \implies \log | g (0) | = \log \left(\prod_ {k = 1} ^ {n} | z _ {k} |\right) = \sum_ {k = 1} ^ {n} \log | z _ {k} |,
$$

we complete the proof. 

We next use Jensen’s formula to derive a formula concerning $n _ { f } ( r )$ 

Proposition 6.14. Let $R > 0$ and suppose $\Omega \subset \mathbb { C }$ is open, with $\overline { { B _ { R } ( 0 ) } } \subset \Omega$ 

Suppose $f : \Omega \to \mathbb { C }$ is holomorphic, satisfies $f ( 0 ) \neq 0$ , and is nonzero on $\partial B _ { R } ( 0 )$ Then 

$$
\int_ {0} ^ {R} \frac {n _ {f} (r)}{r} d r = - \log | f (0) | + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (R e ^ {i \theta}) | d \theta .
$$

Proof. Let $\{ z _ { k } \} _ { k = 1 } ^ { n }$ denote the zeros of $f$ in $B _ { R } ( 0 )$ , counting multiplicity. 

For each k we define 

$$
a _ {k} (r) = \left\{ \begin{array}{l l} 1 & r > | z _ {k} | \\ 0 & r \leq | z _ {k} | \end{array} \right.
$$

and notice that $\begin{array} { r } { n _ { f } ( r ) = \sum _ { k = 1 } ^ { n } a _ { k } ( r ) } \end{array}$ 

We compute 

$$
\int_ {0} ^ {R} \frac {n _ {f} (r)}{r} d r = \int_ {0} ^ {R} \sum_ {k = 1} ^ {n} a _ {k} (r) \frac {d r}{r} = \sum_ {k = 1} ^ {n} \int_ {0} ^ {R} a _ {k} (r) \frac {d r}{r} = \sum_ {k = 1} ^ {n} \int_ {| z _ {k} |} ^ {R} \frac {d r}{r} = - \sum_ {k = 1} ^ {n} \log \left(| \frac {z _ {k}}{R} |\right).
$$

Applying Jensen’s formula, we complete the proof. 

Finally we are ready to prove Theorem 6.10. 

Proof of Theorem 6.10. For (i) we claim it sufices to consider the case $f ( 0 ) \neq 0$ 

Indeed, if f has a zero of order ` at $z = 0$ , we define $F ( z ) = z ^ { - \ell } f ( z )$ . Then $F$ is an entire function with $F ( 0 ) \neq 0 , n _ { f }$ and $n _ { F }$ difer only by a constant, and F also has order of growth $\le \rho$ 

Fix $r > 1$ . As $f ( 0 ) \neq 0$ we may use Proposition 6.14 and the growth condition to write 

$$
\begin{array}{r} \int_ {r} ^ {2 r} \frac {n _ {f} (x)}{x} d x \leq \int_ {0} ^ {2 r} \frac {n _ {f} (x)}{x} d x \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (2 r e ^ {i \theta}) | d \theta \\ \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | A e ^ {B (2 r) ^ {\rho}} | d \theta \leq C r ^ {\rho} \end{array}
$$

for some $C > 0$ 

On the other hand, as $n _ { f }$ is increasing we can estimate 

$$
\int_ {r} ^ {2 r} \frac {n _ {f} (x)}{x} d x \geq n _ {f} (r) \int_ {r} ^ {2 r} \frac {d x}{x} \geq n _ {f} (r) [ \log 2 r - \log r ] \geq n _ {f} (r) \log 2.
$$

Rearranging yields $n _ { f } ( r ) \le \tilde { C } r ^ { \rho }$ , as needed. 

For part (ii) we estimate as follows: 

$$
\begin{array}{c} \sum_ {| z _ {k} | \geq 1} | z _ {k} | ^ {- s} \leq \sum_ {j = 0} ^ {\infty} \sum_ {2 ^ {j} \leq | z _ {k} | \leq 2 ^ {j + 1}} | z _ {k} | ^ {- s} \leq \sum_ {j = 0} ^ {\infty} 2 ^ {- j s} n _ {f} (2 ^ {j + 1}) \\ \leq C \sum_ {j = 0} ^ {\infty} 2 ^ {- j s} 2 ^ {\rho (j + 1)} \leq 2 ^ {\rho} C \sum_ {j = 0} ^ {\infty} (2 ^ {\rho - s}) ^ {j} <   \infty \end{array}
$$

since $s > \rho .$ As only finitely many $z _ { k }$ can have $| z _ { k } | < 1$ , this estimate sufices to show part (ii).  

6.4. Hadamard’s factorization theorem. We turn to Hadamard’s factorization theorem, which is a refinement of Weierstrass’s theorem for functions of finite order of growth. 

Theorem 6.15 (Hadamard’s factorization theorem). Let $f : \mathbb { C } \to \mathbb { C }$ be entire and have order of growth $\rho _ { f }$ . Suppose f has a zero of order m at $z = 0$ and let $\{ a _ { n } \} _ { n = 1 } ^ { \infty } \subset \mathbb { C } \backslash \{ 0 \}$ denote the remaining zeros of f. Letting k denote the unique integer such that $k \le \rho _ { f } < k + 1$ , we have 

$$
f (z) = z ^ {m} e ^ {P (z)} \prod_ {n = 1} ^ {\infty} E _ {k} (\frac {z}{a _ {n}})
$$

for some polynomial P of degree $\leq k$ 

Proof. Let $g _ { N } : \mathbb { C } \to \mathbb { C }$ be defined by 

$$
g _ {N} (z) := z ^ {m} \prod_ {n = 1} ^ {N} E _ {k} (\frac {z}{a _ {n}}).
$$

Fix $R > 0$ . We use Theorem 6.3 to show that $g _ { N }$ converges (uniformly) in $B _ { R } ( 0 )$ 

As $\scriptstyle \operatorname* { l i m } _ { n \to \infty } | a _ { n } | = \infty$ 

$$
\text { there   exists } \quad N _ {0} \quad \text { such   that } \quad n \geq N _ {0} \implies | \frac {R}{a _ {n}} | <   \frac {1}{2}.
$$

Thus for $n \geq N _ { 0 }$ and $z \in B _ { R } ( 0 )$ we can use Lemma 6.6 to estimate 

$$
| 1 - E _ {k} (\frac {z}{a _ {n}}) | \leq 2 e | \frac {z}{a _ {n}} | ^ {k + 1} \leq 2 e R ^ {k + 1} | a _ {n} | ^ {- (k + 1)}.
$$

As $k + 1 > \rho _ { 0 }$ , we can use Theorem 6.10 to see that 

$$
\sum_ {n} | a _ {n} | ^ {- (k + 1)} <   \infty ,
$$

and hence Theorem 6.3 implies that $g N$ converges uniformly on $B _ { R } ( 0 )$ to the infinite product 

$$
g (z) = z ^ {m} \prod_ {n = 1} ^ {\infty} E _ {k} (\frac {z}{a _ {n}}),
$$

which is holomorphic on $B _ { R } ( 0 )$ , has a zero of order m at zero, and has all other zeros in $B _ { R } ( 0 )$ precisely at $\{ a _ { n } : | a _ { n } | < R \}$ 

As $R > 0$ was arbitrary, we can deduce that $g : \mathbb { C } \to \mathbb { C }$ is an entire function with a zero of order m at zero and all other zeros precisely at $\left\{ a _ { n } \right\}$ 

Furthermore, since $g$ and $f$ have the same zeros, we find that $\textstyle { \frac { f } { g } }$ is an entire function with no zeros, and hence we can use Theorem 5.31 to write ${ \frac { f } { g } } = e ^ { h }$ for some entire function h. 

To complete the proof, it remains to show that h must be a polynomial of degree at most $k .$ . 

We first notice that 

$$
e ^ {\operatorname{Re} h (z)} = | e ^ {h (z)} | = \left| \frac {f (z)}{g (z)} \right|.
$$

We now need the following lemma. 

Lemma 6.16. For any $s \in ( \rho _ { f } , k + 1 )$ 

$$
\text { there   exists } \quad C > 0, \quad r _ {j} \to \infty \quad \text { such   that } \quad R e (h (z)) \leq C | z | ^ {s} \quad f o r | z | = r _ {j}.
$$

The proof of this lemma is a bit too technical for this course, and so we omit it (see the appendix). The idea is as follows: by proving lower bounds for the $E _ { k }$ and using Theorem 6.10, one can prove exponential lower bounds for $| g |$ on the order of $e ^ { - c | z | ^ { s } }$ (along some sequence of increasing radii). As $f$ has order of growth $\leq s ,$ one can deduce the lemma. 

To finish the proof, it sufices to show that the lemma implies that h is a polynomial of degree $\leq s$ (This is like the version of Liouville’s theorem from Homework 3.) 

We argue as follows. We expand $h$ in a power series centered at $z = 0 \mathrm { : }$ 

$$
h (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}.
$$

By the Cauchy integral formulas and parametrization of $\partial B _ { r } ( 0 )$ we can deduce that for any $r > 0 \AA$ 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} h (r e ^ {i \theta}) e ^ {- i n \theta} d \theta = \left\{ \begin{array}{l l} a _ {n} r ^ {n} & n \geq 0 \\ 0 & n <   0. \end{array} \right. (C h e c k!)
$$

Taking complex conjugates yields 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \overline {{h (r e ^ {i \theta})}} e ^ {- i n \theta} d \theta = 0 \quad \mathrm{for} \quad n > 0.
$$

As $\begin{array} { r } { \operatorname { R e } { ( h ) } = \frac { 1 } { 2 } ( h + \bar { h } ) } \end{array}$ we add the two identities above to find 

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} \mathrm{Re} [ h (r e ^ {i \theta}) ] e ^ {- i n \theta} d \theta = a _ {n} r ^ {n} \quad \mathrm{for} \quad n > 0.
$$

We can also take the real part directly in the case $n = 0$ to get 

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} \mathrm{Re} \left[ h (r e ^ {i \theta}) \right] d \theta = 2 \mathrm{Re} \left(a _ {0}\right).\tag{\((*)\}
$$

As $\textstyle \int _ { 0 } ^ { 2 \pi } e ^ { - i n \theta } d \theta = 0$ for any $n > 0$ , we find: 

$$
\begin{array}{r} a _ {n} = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \mathrm{Re} [ h (r e ^ {i \theta}) ] e ^ {- i n \theta} d \theta \\ = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \left\{\mathrm{Re} [ h (r e ^ {i \theta}) ] - C r ^ {s} \right\} e ^ {- i n \theta} d \theta \end{array}
$$

for $n > 0$ , where $C ,$ s are as in the lemma. 

We now choose $r = r _ { j }$ as in Lemma 6.16 and use (∗) to find 

$$
\left| a _ {n} \right| \leq \frac {1}{\pi r _ {j} ^ {n}} \int_ {0} ^ {2 \pi} \left\{C r _ {j} ^ {s} - \operatorname{Re} \left[ h (r _ {j} e ^ {i \theta}) \right] \right\} d \theta \leq 2 C r _ {j} ^ {s - n} - 2 \operatorname{Re} \left(a _ {0}\right) r _ {j} ^ {- n}.
$$

Sending $j \to \infty$ now implies $\left| a _ { n } \right| = 0$ for $n > s$ , which implies that h is a polynomial of degree $\leq s .$ 7 as was needed to show.  

## 7. Conformal mappings

We start this section with a few definitions. 

Definition 7.1 (Biholomorphism). Let $U , V \subset \mathbb { C }$ be open. If $f : U \to V$ is holomorphic and bijective (that is, one-to-one and onto), we call f a biholomorphism. We call the sets U and V biholomorphic and write $U \sim V$ 

Definition 7.2 (Automorphism). If $U \subset \mathbb { C }$ is open and $f : U \to U$ is a biholomorphism, we call $f$ an automorphism of U. 

In this section we will address two general questions: 

1. Given an open set U, can we classify the automorphisms of $U ?$ 

2. Which open sets $U , V \subset \mathbb { C }$ are biholomorphic? 

Two sets will show up frequently, namely the unit disk 

$$
\mathbb {D} = \{z \in \mathbb {C}: | z | <   1 \}
$$

and the upper half plane 

$$
\mathbb {H} = \{z \in \mathbb {C}: \operatorname{Im} z > 0 \}.
$$

## 7.1. Preliminaries.

Proposition 7.3. Let $U , V \subset \mathbb { C }$ be open and let $f : U \to V$ be a biholomorphism. Then $f ^ { \prime } ( z ) \neq 0$ for $a l l z \in U$ , and $f ^ { - 1 } : V \to U$ is a biholomorphism. 

Proof. Suppose toward a contradiction that $f ^ { \prime } ( z _ { 0 } ) = 0$ for some $z _ { 0 } \in U$ 

We expand f in a power series in some open ball $\Omega \ni z _ { 0 } \colon$ 

$$
f (z) = \sum_ {j = 0} ^ {\infty} a _ {j} (z - z _ {0}) ^ {j} \quad \text { for } \quad z \in \Omega .
$$

As f is injective, it is non-constant, and hence we may choose Ω possibly smaller to guarantee that $f ^ { \prime } ( z ) \neq 0$ for $z \in \Omega \backslash \{ z _ { 0 } \}$ 

Rearranging the formula above, using $a _ { 1 } = f ^ { \prime } ( z _ { 0 } ) = 0$ , and re-indexing, we can write 

$$
f (z) - f (z _ {0}) = a _ {k} (z - z _ {0}) ^ {k} + (z - z _ {0}) ^ {k + 1} \sum_ {\ell = 0} ^ {\infty} b _ {\ell} (z - z _ {0}) ^ {\ell}
$$

where $a _ { k } \neq 0 , k \geq 2$ , and $b _ { \ell } : = a _ { \ell + k + 1 }$ 

We next notice that 

$$
\lim _ {\delta \to 0} \delta \sum_ {\ell = 0} ^ {\infty} | b _ {\ell} | \delta^ {\ell} = 0.
$$

Thus we may choose $\delta > 0$ suficiently small that 

(i) $B _ { \delta } ( z _ { 0 } ) \subset \Omega .$ 

(ii) the following holds: 

$$
\delta^ {k + 1} \sum_ {\ell = 0} ^ {\infty} | b _ {\ell} | \delta^ {\ell} \leq \frac {1}{2} | a _ {k} | \delta^ {k}.
$$

In particular, (ii) implies that there exists $\varepsilon > 0$ small enough such that 

$$
w \in B _ {\varepsilon} (0) \implies \left| (z - z _ {0}) ^ {k + 1} \sum_ {\ell = 0} ^ {\infty} b _ {\ell} (z - z _ {0}) ^ {\ell} - w \right| <   | a _ {k} (z - z _ {0}) ^ {k} | \quad \text { for } \quad z \in \partial B _ {\delta} (z _ {0}).\tag{\((*)\}
$$

For $w \in B _ { \varepsilon } ( 0 ) \backslash \{ 0 \}$ we write 

$$
f (z) - f (z _ {0}) - w = \underbrace {a _ {k} (z - z _ {0}) ^ {k}} _ {:= F (z)} + \underbrace {(z - z _ {0}) ^ {k + 1} \sum_ {\ell = 0} ^ {\infty} b _ {\ell} (z - z _ {0}) ^ {\ell} - w} _ {:= G (z)}.
$$

As F has k zeros in $\partial B _ { \delta } ( z _ { 0 } )$ (counting multiplicity), and (∗) implies $| G ( z ) | < | F ( z ) |$ for $z \in \partial B _ { \delta } ( z _ { 0 } )$ ， we can use Rouch`e’s theorem to conclude that 

$$
z \mapsto f (z) - f (z _ {0}) - w
$$

has at least two zeros in $B _ { \delta } ( z _ { 0 } )$ . That is, there exists $z _ { 1 } , z _ { 2 } \in B _ { \delta } ( z _ { 0 } )$ such that 

$$
f (z _ {1}) = f (z _ {2}) = f (z _ {0}) + w.
$$

We now claim that we must have $z _ { 1 } \neq z _ { 2 }$ , so that we have contradicted the injectivity of $f .$ . 

We first note that $w \ne 0$ implies $z _ { 1 } , z _ { 2 } \neq z _ { 0 }$ 

Now on the one hand we have $f ^ { \prime } ( z ) \neq 0 \mathrm { f o r } z \in B _ { \delta } ( z _ { 0 } )$ . On the other hand, if $z \mapsto f ( z ) - f ( z _ { 0 } ) - w$ had a zero of order $\geq 2$ at z then we would have $f ^ { \prime } ( z ) = 0$ 

Thus the zeros of $f ( z ) - f ( z _ { 0 } ) - w$ must be simple, so that any two zeros must be distinct, as was needed to show. 

It remains to check that $f ^ { - 1 }$ is a biholomorphism. As $f ^ { - 1 }$ is bijective, it sufices to verify that $f ^ { - 1 }$ is holomorphic. 

To this end, let $w , w _ { 0 } \in V$ , with $w \neq w _ { 0 }$ . Then 

$$
\frac {f ^ {- 1} (w) - f ^ {- 1} (w _ {0})}{w - w _ {0}} = \frac {1}{\frac {w - w _ {0}}{f ^ {- 1} (w) - f ^ {- 1} (w _ {0})}} = \frac {1}{\frac {f (f ^ {- 1} (w)) - f (f ^ {- 1} (w _ {0}))}{f ^ {- 1} (w) - f ^ {- 1} (w _ {0})}}.
$$

Now we would like take the limit as $w  w _ { 0 }$ 

We first note that the open mapping theorem implies $f ^ { - 1 }$ is continuous. $( W h y ? )$ 

Thus as $w  w _ { 0 }$ , we have $f ^ { - 1 } ( w ) \to f ^ { - 1 } ( w _ { 0 } )$ 

Moreover, since we know $f ^ { \prime } \neq 0$ on $U _ { : }$ , we can safely take the limit above to see that 

$$
\frac {d}{d z} (f ^ {- 1}) (w _ {0}) = \frac {1}{f ^ {\prime} (f ^ {- 1} (w _ {0}))}.
$$

Remark 7.4. We can now verify that being biholomorphic is an equivalence relation. That is, 

(i) $U \sim U$ for all open sets U. 

(ii) $U \sim V \implies V \sim U$ for all open sets, $U , V .$ 

(iii) $[ U \sim V$ and $V \sim W \ l \implies U \sim W$ for all open sets $U , V , W .$ 

For (i), we observe that $f ( z ) = z$ is a biholomorphism. 

For (ii), we note that if $f : U \to V$ is a biholomorphism, then the proposition above implies $f ^ { - 1 } : \dot { V } \to U$ is a biholomorphism. 

For (iii), we note that if $f : U \to V$ and $g : V \to W$ are biholomorphisms, then $f \circ g : U  W$ is a biholomorphism. $( C h e c k ! ) \quad \square$ 

We next discuss the main geometric property of biholomorphisms. In particular they are “conformal”, which is a synonym for “angle-preserving”. 

Recall that for vectors $v = ( v _ { 1 } , \ldots , v _ { n } ) \in \mathbb { R } ^ { n }$ and $w = ( w _ { 1 } , \ldots , w _ { n } ) \in \mathbb { R } ^ { n }$ we define the inner product of v and w by 

$$
\langle v, w \rangle_ {\mathbb {R} ^ {n}} = v _ {1} w _ {1} + \dots + v _ {n} w _ {n}.
$$

The length of a vector $v \in \mathbb { R } ^ { n }$ is given by $| v | = \sqrt { \langle v , v \rangle _ { \mathbb { R } ^ { n } } }$ . The angle $\theta \in [ 0 , \pi ]$ between vectors $v , w \in \mathbb { R } ^ { n }$ is given by the formula 

$$
\cos \theta = \frac {\langle v , w \rangle_ {\mathbb {R} ^ {n}}}{| v | | w |}.
$$

If $M = \left( m _ { j k } \right)$ is an $n \times n$ matrix (with real or complex entries) and $v , w \in \mathbb { R } ^ { n }$ , then we have 

$$
\langle M v, w \rangle_ {\mathbb {R} ^ {n}} = \langle v, M ^ {t} w \rangle_ {\mathbb {R} ^ {n}}, \quad (*)
$$

where $M ^ { t }$ is the transpose of M, whose $( j , k ) ^ { t h }$ entry is $m _ { k j }$ 

Definition 7.5 (Angle). Let $\gamma _ { j } : ( - 1 , 1 ) \to \mathbb { R } ^ { n }$ parametrize smooth curves for $j = 1 , 2$ . Suppose that $\gamma _ { 1 } ( 0 ) = \gamma _ { 2 } ( 0 )$ and $\gamma _ { j } ^ { \prime } ( 0 ) \not = \bar { 0 }$ for $j = 1 , 2$ . We define the angle $\theta \in [ 0 , \pi ]$ between $\gamma _ { 1 }$ and $\gamma _ { 2 }$ by the formula 

$$
\cos \theta = \frac {\langle \gamma_ {1} ^ {\prime} (0) , \gamma_ {2} ^ {\prime} (0) \rangle_ {\mathbb {R} ^ {n}}}{| \gamma_ {1} ^ {\prime} (0) | | \gamma_ {2} ^ {\prime} (0) |}.
$$

We extend this notion to curves in C via the usual identification of C with $\mathbb { R } ^ { 2 }$ 

The next proposition shows that biholomorphisms preserve angles. 

Proposition 7.6. $L e t \ \gamma _ { j } : ( - 1 , 1 ) \ \to \ \mathbb { C }$ parametrize smooth curves for $j = 1 , 2$ , with $\gamma _ { 1 } ( 0 ) =$ $\gamma _ { 2 } ( 0 ) = z _ { 0 } \in \mathbb { C }$ and $\gamma _ { j } ^ { \prime } ( 0 ) \neq 0 \ f o r \ j = 1 , 2 .$ . Suppose $f : \mathbb { C } \to \mathbb { C }$ is holomorphic at z and $f ^ { \prime } ( z _ { 0 } ) \neq 0$ Then the angle between $\gamma _ { 1 }$ and $\gamma _ { 2 }$ equals the angle between $f \circ \gamma _ { 1 }$ and $f \circ \gamma _ { 2 }$ 

Proof. By the chain rule we have 

$$
(f \circ \gamma_ {j}) ^ {\prime} (0) = f ^ {\prime} (z _ {0}) \gamma_ {j} ^ {\prime} (0).
$$

We use polar coordinates to write 

$$
f ^ {\prime} (z _ {0}) = | f ^ {\prime} (z _ {0}) | (\cos \theta + i \sin \theta)
$$

for some $\theta \in [ 0 , 2 \pi ]$ 

Under the identification of C with $\mathbb { R } ^ { 2 }$ , we may identify $\gamma _ { j } ^ { \prime } ( 0 )$ with an element of $\mathbb { R } ^ { 2 }$ and $f ^ { \prime } ( z _ { 0 } )$ with the $2 \times 2$ real matrix given by 

$$
\left( \begin{array}{c c} \operatorname{Re} \left[ f ^ {\prime} (z _ {0}) \right] & - \operatorname{Im} \left[ f ^ {\prime} (z _ {0}) \right] \\ \operatorname{Im} \left[ f ^ {\prime} (z _ {0}) \right] & \operatorname{Re} \left[ f ^ {\prime} (z _ {0}) \right] \end{array} \right) = | f ^ {\prime} (z _ {0}) | \underbrace {\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right)} _ {:= M}.
$$

As $\cos ^ { 2 } \theta + \sin ^ { 2 } \theta = 1$ , we can compute that 

$$
M ^ {t} M = M M ^ {t} = I d, \quad I d = \left( \begin{array}{c c} 1 & 0 \\ 0 & 1 \end{array} \right).
$$

Thus using (∗) we deduce 

$$
\langle M v, M w \rangle_ {\mathbb {R} ^ {2}} = \langle v, w \rangle_ {\mathbb {R} ^ {2}}, \quad | M v | = | v |
$$

for all $v , w \in \mathbb { R } ^ { 2 }$ 

We can now compute 

$$
\begin{array}{l} \frac {\langle (f \circ \gamma_ {1}) ^ {\prime} (0) , (f \circ \gamma_ {2}) ^ {\prime} (0) \rangle_ {\mathbb {R} ^ {2}}}{| (f \circ \gamma_ {1}) ^ {\prime} (0) |   | (f \circ \gamma_ {2}) ^ {\prime} (0) |} = \frac {\langle | f ^ {\prime} (z _ {0}) | M \gamma_ {1} ^ {\prime} (0) , | f ^ {\prime} (z _ {0}) | M \gamma_ {2} ^ {\prime} (0) \rangle_ {\mathbb {R} ^ {2}}}{| f ^ {\prime} (z _ {0}) \gamma_ {1} ^ {\prime} (0) |   | f ^ {\prime} (z _ {0}) \gamma_ {2} ^ {\prime} (0) |} \\ = \frac {| f ^ {\prime} (z _ {0}) | ^ {2}}{| f ^ {\prime} (z _ {0}) | ^ {2}} \frac {\langle M \gamma_ {1} ^ {\prime} (0) , M \gamma_ {2} ^ {\prime} (0) \rangle_ {\mathbb {R} ^ {2}}}{| M \gamma_ {1} ^ {\prime} (0) |   | M \gamma_ {2} ^ {\prime} (0) |} \\ = \frac {\langle \gamma_ {1} ^ {\prime} (0) , \gamma_ {2} ^ {\prime} (0) \rangle_ {\mathbb {R} ^ {2}}}{| \gamma_ {1} ^ {\prime} (0) |   | \gamma_ {2} ^ {\prime} (0) |}, \end{array}
$$

which completes the proof. 

## 7.2. Some examples.

Example 7.1 (Translation, dilation, rotation). For any $z _ { 0 } , \lambda \in \mathbb { C }$ the map $z \mapsto z _ { 0 } + \lambda z$ is a conformal map from C to C. 

The special case $z \mapsto e ^ { i \theta } z$ for some $\theta \in \mathbb { R }$ is called a rotation. 

Example 7.2. For $n \in \mathbb { N }$ define the sector 

$$
S _ {n} = \{z \in \mathbb {C}: 0 <   \arg (z) <   \frac {\pi}{n} \}.
$$

The function $z \mapsto z ^ { n }$ is a conformal map from $S _ { n }$ to H. Its inverse is given by $z \mapsto z ^ { 1 / n }$ (defined in terms of the principal branch of the logarithm). 

Example 7.3. The map z 7→ log z is a conformal map from H to the strip $\{ z \in \mathbb { C } : 0 < \operatorname { I m } z < \pi \}$ 

This follows from the fact that if $z = r e ^ { i \theta }$ with $\theta \in ( 0 , \pi )$ then $\log z = \log r + i \theta$ 

The inverse is given by $z \mapsto e ^ { z }$ 

Example 7.4. The map z 7→ log z is also a conformal map from the half-disk $\{ z \in \mathbb { D } : \operatorname { I m } z > 0 \}$ to the half-strip $\{ z \in \mathbb { C } : \operatorname { R e } z < 0 , \ 0 < \operatorname { I m } z < \pi \}$ 

Example 7.5. The map $z \mapsto$ sin z is a conformal map from the half-strip 

$$
\Omega := \{z \in \mathbb {C}: - \frac {\pi}{2} <   \mathrm{Re} z <   \frac {\pi}{2}, \mathrm{Im} z > 0 \}
$$

to H. 

To see this, we first use the identity 

$$
\sin z = - \frac {1}{2} \left[ i e ^ {i z} + \frac {1}{i e ^ {i z}} \right]
$$

to write sin $z = h ( i g ( z ) )$ , where $g ( z ) = e ^ { i z }$ and $\begin{array} { r } { h ( z ) = - \frac { 1 } { 2 } ( z + \frac { 1 } { z } ) } \end{array}$ 

It then sufices to note the following: 

• g is a conformal map from Ω to $\left\{ z \in \mathbb { D } : \operatorname { R e } z > 0 \right\}$ 了,

• z 7→ iz rotates $\{ z \in \mathbb { D } : \operatorname { R e } z > 0 \}$ to $\{ z \in \mathbb { D } : \operatorname { I m } z > 0 \}$ 

• h is a conformal map from $\{ z \in \mathbb { D } : \operatorname { I m } z > 0 \}$ to H. (Check!) 

7.3. Introduction to groups. We next discuss the notion of groups, which arise in the study of automorphisms. 

Definition 7.7 (Group). A group is a set G, together with a function $b : G \times G \to G$ such that 

(i) $b ( b ( x , y ) , z ) = b ( x , b ( y , z )$ for all $x , y , z \in G .$ 

(ii) there exists (unique) $e \in G$ such that $b ( e , x ) = b ( x , e ) = x$ for all $x \in G$ 

(iii) for all $x \in G$ there exists (unique) $y \in G$ such that $b ( x , y ) = b ( y , x ) = e$ 

We call b the group operation. 

We call the element e in (ii) the identity element. 

We call the element y in (iii) the inverse of x and write $y = x ^ { - 1 }$ 

To simplify notation one usually writes $b ( x , y )$ as xy $( \operatorname { o r } x \cdot y , \operatorname { o r } x + y , \operatorname { o r } x \circ y , \operatorname { o r } \ldots )$ 

A subgroup of a group $( G , b )$ is a subset $A \subset G$ such that $( A , b )$ forms a group. We write $A \leq G$ 

A normal subgroup of a group G is a subgroup A such that 

$$
\text {   for   all   } \quad a \in A, g \in G, g a g ^ {- 1} \in A.
$$

Suppose $( G _ { 1 } , b _ { 1 } )$ and $\left( { \cal G } _ { 2 } , b _ { 2 } \right)$ are groups. We say $G _ { 1 }$ is isomorphic to $G _ { 2 }$ if there exists a bijection $\varphi : G _ { 1 } \to G _ { 2 }$ such that 

$$
\varphi (b _ {1} (x, y)) = b _ {2} (\varphi (x), \varphi (y)) \quad \text { for   all } \quad x, y \in G _ {1}.
$$

We write $G _ { 1 } \cong G _ { 2 }$ . Being isomorphic is an equivalence relation, as one can check.  

Example 7.6 (Matrix groups). Throughout this example we let F denote either $\mathbb { C } \mathrm { o r }$ R. 

Let $\mathcal { M } _ { 2 } ( F )$ denote the set of all $2 \times 2$ matrices with entries in $F \colon$ 

$$
\mathcal {M} _ {2} (F) = \left\{\left( \begin{array}{c c} a & b \\ c & d \end{array} \right): a, b, c, d \in F \right\}
$$

Recall that for $M = \left( \begin{array} { c c } { { a } } & { { b } } \\ { { c } } & { { d } } \end{array} \right)$ we define 

$$
\det M := a d - b c,
$$

and M is invertible if and only if det M $\neq 0$ 

The set $\mathcal { M } _ { 2 } ( F )$ under matrix multiplication does not form a group, since not all matrices are invertible. 

Recalling that de $\operatorname { t } ( M _ { 1 } M _ { 2 } ) = \operatorname* { d e t } M _ { 1 }$ · det $M _ { 2 }$ , it follows that the set 

$$
G L _ {2} (F) = \{M \in \mathcal {M} _ {2} (F): \det M \neq 0 \},
$$

forms a group under matrix multiplication. The identity element is given by 

$$
I d = \left( \begin{array}{c c} 1 & 0 \\ 0 & 1 \end{array} \right).
$$

We call $G L _ { 2 } ( F )$ the general linear group of $2 \times 2$ matrices with entries in F. 

We define the special linear group $S L _ { 2 } ( F ) \le G L _ { 2 } ( F )$ by 

$$
S L _ {2} (F) = \{M \in \mathcal {M} _ {2} (F): \det M = 1 \}.
$$

Example 7.7 (Quotient groups). Suppose G is a group, with the operation denoted by $b ( x , y ) = x y$ Suppose that $A \leq G$ is a normal subgroup. 

We define a relation $\sim \mathrm { o n } \ G$ as follows: 

$$
x \sim y \quad \text { if } \quad x y ^ {- 1}, x ^ {- 1} y \in A.
$$

Because A is a subgroup, ∼ defines an equivalence relation on G. Indeed: 

$x \sim x$ for any $x \in G$ , since xx $^ { - 1 } = x ^ { - 1 } x = e \in A .$ 

• if $x \sim y$ , then $y \sim x$ , since yx $^ { - 1 } = ( x y ^ { - 1 } ) ^ { - 1 } \in A$ and y $^ { - 1 } x = ( x ^ { - 1 } y ) ^ { - 1 } \in A .$ 

• if $x \sim y$ and $y \sim z$ , then $x z ^ { - 1 } = ( x y ^ { - 1 } ) ( y z ^ { - 1 } ) \in A$ and $x ^ { - 1 } z = ( x ^ { - 1 } y ) ( y ^ { - 1 } z ) \in A .$ 

For any $x \in G$ we define the equivalence class of x by 

$$
[ x ] = \{y \in G: y \sim x \}.
$$

Because A is a normal subgroup, we can show the following: 

$$
[ x _ {1} \sim x _ {2} \text {   and   } y _ {1} \sim y _ {2} ] \implies x _ {1} y _ {1} \sim x _ {2} y _ {2}.
$$

Indeed, we have 

and 

$$
(x _ {1} y _ {1}) (x _ {2} y _ {2}) ^ {- 1} = x _ {1} y _ {1} y _ {2} ^ {- 1} x _ {2} ^ {- 1} = x _ {1} (y _ {1} y _ {2} ^ {- 1} x _ {2} ^ {- 1} x _ {1}) x _ {1} ^ {- 1} \in A
$$

$$
(x _ {1} y _ {1}) ^ {- 1} (x _ {2} y _ {2}) = y _ {1} ^ {- 1} x _ {1} ^ {- 1} x _ {2} y _ {2} = y _ {1} ^ {- 1} (x _ {1} ^ {- 1} x _ {2} y _ {2} y _ {1} ^ {- 1}) y _ {1} \in A.
$$

In particular we see that 

$$
\left[ x _ {1} y _ {1} \right] = \left[ x _ {2} y _ {2} \right] \quad \text { provided } \quad x _ {1} \sim x _ {2} \quad \text { and } \quad y _ {1} \sim y _ {2}. \quad (*)
$$

Thus we may define the quotient group $G / A : = \{ [ x ] : x \in G \}$ , where we define the group operation by $[ x ] [ y ] = [ x y ]$ . (Note (∗) implies that this operation is well-defined.) 

One can check that $G / A$ forms a group, with the identity given by [e] and inverses given by $[ x ] ^ { - 1 } = [ x ^ { - 1 } ]$ 

Example 7.8 (Projective groups). As before we let F denote either C or R. Let 

$$
A = \{\lambda I d: \lambda \in F \backslash \{0 \} \} \subset G L _ {2} (F),
$$

where Id is the identity matrix. 

As one can check, A forms a normal subgroup of $G L _ { 2 } ( F )$ 

Thus we can define the projective linear group by 

$$
P G L _ {2} (F) := G L _ {2} (F) / A.
$$

Similarly the set $\{ \pm I d \}$ forms a normal subgroup of $S L _ { 2 } ( F )$ 

Thus we can define the projective special linear group by 

$$
P S L _ {2} (F) = S L _ {2} (F) / \{\pm I d \}.
$$

Example 7.9 (Automorphism groups). Let $U \subset \mathbb { C }$ be an open set. The set of automorphisms of U forms a group under composition, which we denote by $\operatorname { A u t } ( U )$ . Indeed, we have the following: 

• if $f , g \in \operatorname { A u t } ( U )$ then $f \circ g \in \operatorname { A u t } ( U )$ 

$[ f \circ g ] \circ h = f \circ [ g \circ h ]$ for $f , g , h \in \operatorname { A u t } ( U )$ 

• the identity element is given by the function $e ( z ) = z ,$ 

• if $f \in \operatorname { A u t } ( U )$ then $f ^ { - 1 } \in \operatorname { A u t } ( U )$ (cf. Proposition 7.3). 

7.4. M¨obius transformations. In this section we introduce an important class of conformal mappings called M¨obius transformations (also known as fractional linear transformations). 

Recall that we identified the extended complex plane $\mathbb { C } \cup \{ \infty \}$ with the Riemann sphere 

$$
\mathbb {S} = \{(x, y, z) \in \mathbb {R} ^ {3}: x ^ {2} + y ^ {2} + (z - \frac {1}{2}) ^ {2} = \frac {1}{4} \}
$$

via the stereographic projection map $\Phi : \mathbb { S }  \mathbb { C } \cup \{ \infty \}$ given by 

$$
\Phi ((x, y, z)) = \frac {x}{1 - z} + i \frac {y}{1 - z}, \quad \Phi^ {- 1} (x + i y) = \big (\frac {x}{1 + x ^ {2} + y ^ {2}}, \frac {y}{1 + x ^ {2} + y ^ {2}}, \frac {x ^ {2} + y ^ {2}}{1 + x ^ {2} + y ^ {2}} \big).
$$

The north pole (0, 0, 1) corresponds to ∞, since $| x + i y | \to \infty \iff \Phi ^ { - 1 } ( x + i y ) \to ( 0 , 0 , 1 )$ 

The set $\{ ( x , y , z ) \in \mathbb { S } : z < \textstyle { \frac { 1 } { 2 } } \}$ corresponds to D. 

The set $\{ ( x , y , z ) \in \mathbb { S } : y > 0 \}$ corresponds to H. 

A computation (in the spirit of the proof of Proposition 7.6) shows that Φ (and similarly $\Phi ^ { - 1 } )$ is conformal, that is, it preserves angles between curves. (See homework.) 

Definition 7.8 (Lift). Suppose $f : \mathbb { C } \cup \{ \infty \}  \mathbb { C } \cup \{ \infty \}$ . We define the lift of f to S to by 

$$
\Phi^ {- 1} \circ f \circ \Phi : \mathbb {S} \to \mathbb {S}.
$$

Definition 7.9 (M¨obius transformations). For any 

$$
M = \left( \begin{array}{c c} a & b \\ c & d \end{array} \right) \in G L _ {2} (\mathbb {C}),
$$

we define the M¨obius transformation 

$$
f _ {M}: \mathbb {C} \cup \{\infty \} \to \mathbb {C} \cup \{\infty \} \quad \mathrm{by} \quad f _ {M} (z) = \frac {a z + b}{c z + d}.
$$

Proposition 7.10. The set of M¨obius transformations forms a group under composition. Moreover for $F = \mathbb { R } \ o r \mathbb { C }$ we have the following: 

$$
\begin{array}{l} \{f _ {M}: M \in G L _ {2} (F) \} \cong P G L _ {2} (F), \\ \{f _ {M}: M \in S L _ {2} (F) \} \cong P S L _ {2} (F). \end{array}
$$

Proof. We consider the case of $G L _ { 2 } ( F )$ , as the case of $S L _ { 2 } ( F )$ is similar. 

A direct computation shows 

$$
f _ {M} \circ f _ {N} = f _ {M N} \quad \text { for } \quad M, N \in G L _ {2} (F). \quad (C h e c k!)
$$

In particular, for any $M \in G L _ { 2 } ( F )$ we have 

$$
f _ {M} \circ f _ {I d} = f _ {I d} \circ f _ {M} = f _ {M} \quad \text { and } \quad f _ {M} \circ f _ {M ^ {- 1}} = f _ {I d}.
$$

Furthermore 

$$
\left(f _ {L} \circ f _ {M}\right) \circ f _ {N} = f _ {L M} \circ f _ {N} = f _ {L M N} = f _ {L} \circ f _ {M N} = f _ {L} \circ \left(f _ {M} \circ f _ {N}\right)
$$

for $L , M , N \in G L _ { 2 } ( F )$ 

It follows that $G : = \{ f _ { M } : M \in G L _ { 2 } ( F ) \}$ forms a group under composition. 

We now define 

$$
\varphi : G \to P G L _ {2} (F) \quad \text { by } \quad \varphi (f _ {M}) = [ M ].
$$

We first observe that f is onto. 

Next suppose $\varphi ( f _ { M } ) = \varphi ( f _ { N } )$ for some N, $M \in G L _ { 2 } ( F )$ . Then $N = \lambda M$ for some $\lambda \in F \backslash \{ 0 \}$ . As 

$$
\frac {\lambda a z + \lambda b}{\lambda c z + \lambda d} = \frac {a z + b}{c z + d},
$$

we find that $f _ { N } = f _ { M }$ , so that $\varphi$ is one-to-one. 

Thus $\varphi$ is a bijection. Moreover, 

$$
\varphi (f _ {N} \circ f _ {M}) = \varphi (f _ {N M}) = [ N M ] = [ N ] [ M ] = \varphi (f _ {N}) \varphi (f _ {M}),
$$

so that $\varphi$ is an isomorphism. 

Lemma 7.11. For all distinct $\{ \alpha , \beta , \gamma \} \subset \mathbb { C } \cup \{ \infty \}$ , there exists $M \in G L _ { 2 } ( \mathbb { C } )$ such that 

$$
f _ {M} (\alpha) = 1, \quad f _ {M} (\beta) = 0, \quad f _ {M} (\gamma) = \infty .
$$

Proof. If $\{ \alpha , \beta , \gamma \} \subset \mathbb { C }$ then we can take 

$$
f _ {M} (z) = \frac {z - \beta}{z - \gamma} \cdot \frac {\alpha - \gamma}{\alpha - \beta}.
$$

If $\alpha , \beta , \gamma = \infty$ we instead take 

$$
f _ {M} (z) = \frac {z - \beta}{z - \gamma}, \frac {\alpha - \gamma}{z - \gamma}, \mathrm{or} \frac {z - \beta}{\alpha - \beta},
$$

respectively. 

Proposition 7.12. The sets D and H are biholomorphic. Consequently $A u t ( \mathbb { D } ) \cong A u t ( \mathbb { H } )$ 

Proof. We need to construct a biholomorphism $F : \mathbb { D }  \mathbb { H }$ . We will use a M¨obius transformation. 

We can think in terms of the lift of F. As a map on $\mathbb { S } ,$ , we want a $9 0 ^ { \circ }$ rotation about the x-axis. 

Thus as a map on $\mathbb { C } \cup \{ \infty \}$ , we want 

$$
1 \mapsto 1, - i \mapsto 0, i \mapsto \infty .
$$

Thus, as in Lemma 7.11 we define 

$$
F (z) = \frac {z + i}{z - i} \cdot \frac {1 - i}{1 + i} = - i \frac {z + i}{z - i}.
$$

This function defines a biholomorphism from $\mathbb { D }$ to $\mathbb { H } ,$ as one should check. 

We now define $\varphi : \operatorname { A u t } ( \mathbb { D } ) \to \operatorname { A u t } ( \mathbb { H } )$ by 

$$
\varphi (f) = F \circ f \circ F ^ {- 1} \quad \text { for } \quad f \in \operatorname{Aut} (\mathbb {D}).
$$

One can check that $\varphi$ is one-to-one and onto, and moreover 

$$
\varphi (f) \circ \varphi (g) = F \circ f \circ F ^ {- 1} \circ F \circ g \circ F ^ {- 1} = F \circ (f \circ g) \circ F ^ {- 1} = \varphi (f \circ g),
$$

so that $\varphi$ is an isomorphism. 

7.5. Automorphisms of D and H. We will now investigate $\operatorname { A u t } ( { \mathbb { D } } )$ and $\operatorname { A u t } ( \mathbb { H } )$ 

We have actually already encountered some elements of $\operatorname { A u t } ( { \mathbb { D } } )$ , namely the Blaschke factors 

$$
\psi_ {\alpha} (z) := \frac {z - \alpha}{\bar {\alpha} z - 1} \quad \mathrm{for} \quad \alpha \in \mathbb {D}.
$$

Indeed, in Homework 1 you showed that each $\psi _ { \alpha }$ is an automorphism of D. In fact, 

$$
\psi_ {\alpha} ^ {- 1} = \psi_ {\alpha}. (C h e c k!)
$$

Note that Blaschke factors are instances of M¨obius transformations, with 

$$
\psi_ {\alpha} = f _ {M _ {\alpha}}, \quad M _ {\alpha} = \left( \begin{array}{c c} 1 & - \alpha \\ \bar {\alpha} & - 1 \end{array} \right) \in G L _ {2} (\mathbb {C}).
$$

As we will see, the Blaschke factors turn out to give (essentially) all automorphisms of D! To see this we will use the following lemma. 

Lemma 7.13 (Schwarz lemma). Suppose $f : \mathbb { D } \to \overline { { \mathbb { D } } }$ is holomorphic and $f ( 0 ) = 0$ . Then 

(i) $| f ( z ) | \leq | z | \ f o r \ z \in \mathbb { D } ,$ 

(ii) if there exists $z _ { 0 } \in \mathbb { D } \backslash \{ 0 \}$ such that $| f ( z _ { 0 } ) | = | z _ { 0 } |$ , then f is a rotation, 

(iii) $| f ^ { \prime } ( 0 ) | \leq 1$ , with equality if and only if f is a rotation. 

Proof. We expand f in a power series centered at 0: 

$$
f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots , \quad \mathrm{for} \quad z \in \mathbb {D}.
$$

As $f ( 0 ) = a _ { 0 } = 0$ , we find that $z \mapsto { \frac { f ( z ) } { z } }$ is (more precisely, can be extended to) a holomorphic function on D. 

Now fix $0 < r < 1$ . By the maximum principle and the fact that $| f ( z ) | \leq 1$ , we find 

$$
\max _ {z \in B _ {r} (0)} \left| \frac {f (z)}{z} \right| = \max _ {z \in \partial B _ {r} (0)} \left| \frac {f (z)}{z} \right| \leq \frac {1}{r}.
$$

Sending $r  1$ we deduce that 

$$
| f (z) | \leq | z | \quad \text { for } \quad z \in \mathbb {D},
$$

which gives (i). 

For (ii) we note that if $| f ( z _ { 0 } ) | = | z _ { 0 } |$ for some $z _ { 0 } \in \mathbb { D } \backslash \{ 0 \}$ then $z \mapsto { \frac { f ( z ) } { z } }$ attains its maximum in D and hence is constant. 

Thus $f ( z ) = c z$ , and since $| f ( z _ { 0 } ) | = | z _ { 0 } |$ we must have $| c | = 1$ , so that f is a rotation. 

For (iii), we write $\begin{array} { r } { g ( z ) = \frac { f ( z ) } { z } } \end{array}$ and note 

$$
g (0) = \lim _ {z \to 0} \frac {f (z)}{z} = \lim _ {z \to 0} \frac {f (z) - f (0)}{z - 0} = f ^ {\prime} (0).
$$

Thus $| f ^ { \prime } ( 0 ) | \le 1$ , and if equality holds then then g attains its maximum in D and hence f is a rotation, as before.  

Theorem 7.14 (Automorphisms of D). 

$$
A u t (\mathbb {D}) = \{e ^ {i \theta} \psi_ {\alpha}: \theta \in \mathbb {R}, \alpha \in \mathbb {D} \}.
$$

In particular if $f \in A u t ( \mathbb { D } )$ and $f ( 0 ) = 0$ then f is a rotation. 

Remark 7.15. One can actually show that $\operatorname { A u t } ( { \mathbb { D } } )$ is isomorphic to a matrix group called $P S U ( 1 , 1 )$ ， but the proof is a bit technical and we do not pursue it here. 

Proof of Theorem 7.14. Suppose $f \in \operatorname { A u t } ( \mathbb { D } )$ 

Choose $\alpha \in \mathbb { D }$ such that $f ( \alpha ) = 0$ and consider $g = f \circ \psi _ { \alpha } \in \operatorname { A u t } ( \mathbb { D } )$ 

We have $g ( 0 ) = f ( \psi _ { \alpha } ( 0 ) ) = f ( \alpha ) = 0$ , and so the Schwarz lemma implies 

$$
| g (z) | \leq | z | \quad \text { for } \quad z \in \mathbb {D}.
$$

On the other hand, $g ^ { - 1 } ( 0 ) = \psi _ { \alpha } ^ { - 1 } ( f ^ { - 1 } ( 0 ) ) = \psi _ { \alpha } ( \alpha ) = 0$ , and so the Schwarz lemma implies 

$$
| g ^ {- 1} (z) | \leq | z | \quad \text { for } \quad z \in \mathbb {D}.
$$

In particular 

$$
| z | \leq | g ^ {- 1} (g (z)) | \leq | g (z) | \quad \mathrm{for} \quad z \in \mathbb {D}.
$$

Thus $| g ( z ) | = | z |$ for $z \in \mathbb { D }$ , and hence the Schwarz lemma implies that g is a rotation: 

$$
g (z) = f \circ \psi_ {\alpha} (z) = e ^ {i \theta} z.
$$

In particular 

$$
f (z) = f \circ \psi_ {\alpha} (\psi_ {\alpha} ^ {- 1} (z)) = e ^ {i \theta} \psi_ {\alpha} ^ {- 1} (z) = e ^ {i \theta} \psi_ {\alpha} (z).
$$

The result follows. 

We next consider $\operatorname { A u t } ( \mathbb { H } )$ 

Theorem 7.16 (Automorphisms of H). 

$$
A u t (\mathbb {H}) = \{f _ {M}: M \in S L _ {2} (\mathbb {R}) \}.
$$

In fact $A u t ( \mathbb { H } ) \cong P S L _ { 2 } ( \mathbb { R } )$ 

Proof. First let $M = \left( \begin{array} { c c } { { a } } & { { b } } \\ { { c } } & { { d } } \end{array} \right) \in S L _ { 2 } ( { \mathbb R } )$ . Then $f _ { M }$ holomorphic on H, and we can write 

$$
f _ {M} (z) = \frac {a z + b}{c z + d} \cdot \frac {c \bar {z} + d}{c \bar {z} + d} = \frac {a c | z | ^ {2} + b d + a d z + b c \bar {z}}{| c z + d | ^ {2}}.
$$

Thus for $z \in \mathbb { H }$ we have 

$$
\mathrm{Im} \left[ f _ {M} (z) \right] = \frac {a d - b c}{| c z + d | ^ {2}} \mathrm{Im} z = \frac {\mathrm{Im} z}{| c z + d | ^ {2}} > 0.
$$

In particular we can deduce that $f _ { M } \in \mathrm { A u t } ( \mathbb { H } )$ 

Next let $f \in \operatorname { A u t } ( \mathbb { H } )$ and choose $\beta \in$ H such that $f ( \beta ) = i$ 

We claim that there exists $M _ { \beta } \in S L _ { 2 } ( \mathbb { R } )$ such that $f _ { M _ { B } } ( i ) = \beta$ . Indeed we can take 

$$
M _ {\beta} = \frac {1}{\sqrt {\operatorname{Im} \beta}} \left( \begin{array}{c c} \operatorname{Re} \beta & - \operatorname{Im} \beta \\ 1 & 0 \end{array} \right).
$$

Thus $f \circ f _ { M _ { \beta } } \in \mathrm { A u t } ( \mathbb { H } )$ with $f \circ f _ { M _ { \beta } } ( i ) = i .$ 

Now recall from Proposition 7.12 that there exists a biholomorphism $F : \mathbb { D } $ H with $F ( 0 ) = i .$ . In particular, 

$$
F = f _ {A}, \quad \text { with } \quad A = \left( \begin{array}{c c} - i & 1 \\ 1 & - i \end{array} \right).
$$

Now consider the function 

$$
g = f _ {A ^ {- 1}} \circ f \circ f _ {M _ {\beta}} \circ f _ {A}.
$$

Then $g \in \operatorname { A u t } ( \mathbb { D } )$ with $g ( 0 ) = 0$ , and hence 

$$
g = f _ {A ^ {- 1}} \circ f \circ f _ {M _ {\beta}} \circ f _ {A} = e ^ {2 i \theta}\tag{\((*)\}
$$

for some $\theta \in \mathbb { R }$ 

An explicit computation shows that $( * )$ implies 

$$
f \circ f _ {M _ {\beta}} = f _ {M _ {\theta}}, \quad \text { where } \quad M _ {\theta} = \left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right) \in S L _ {2} (\mathbb {R}). \quad (C h e c k!)
$$

Thus 

$$
f = f _ {M _ {\theta}} \circ f _ {M _ {\beta}} ^ {- 1} = f _ {M _ {\theta} M _ {\beta} ^ {- 1}} \in \{f _ {M}: M \in S L _ {2} (\mathbb {R}) \},
$$

as needed. 

We now define $\varphi : \mathrm { A u t } ( \mathbb { H } )  P S L _ { 2 } ( \mathbb { R } )$ by 

$$
\varphi (f _ {M}) = [ M ] \quad \text { for } \quad M \in S L _ {2} (\mathbb {R}).
$$

It is clear that $\varphi$ is onto. Next if $\varphi ( f _ { M } ) = \varphi ( f _ { N } )$ for some $N , M \in S L _ { 2 } ( \mathbb { R } )$ , then $N = \pm M$ and hence $f _ { M } = f _ { N }$ . Thus $\varphi$ is one-to-one. 

Thus $\varphi$ is a bijection. Moreover, 

$$
\varphi (f _ {N} \circ f _ {M}) = \varphi (f _ {N M}) = [ N M ] = [ N ] [ M ] = \varphi (f _ {N}) \varphi (f _ {M}),
$$

so that $\varphi$ is an isomorphism. 

7.6. Normal families. We now turn to the second main question of this section, namely which subsets of C are biholomorphic. 

We will eventually construct biholomorphisms as limits of sequences of functions. 

In this section we develop some tools related to taking such limits. 

Definition 7.17. Let $\Omega \subset \mathbb { C }$ be open and let $\mathcal { F }$ be a collection of functions $f : \Omega \to \mathbb { C }$ 

• We call $\mathcal { F }$ a normal family if every sequence in $\mathcal { F }$ has a subsequence that converges locally uniformly. 

• We call $\mathcal { F }$ locally uniformly bounded if 

for all compact $K \subset \Omega$ there exists $B > 0$ such that 

for all $f \in { \mathcal { F } } , z \in K ,$ we have $| f ( z ) | \leq B .$ 

• We call $\mathcal { F }$ locally uniformly equicontinuous if 

for all compact $K \subset \Omega$ and for all $\varepsilon > 0$ , there exists $\delta > 0$ 

such that for all $f \in { \mathcal { F } } , z , w \in K ,$ we have $| z - w | < \delta \implies | f ( z ) - f ( w ) | < \varepsilon .$ 

Remark 7.18. Recall that R is separable, that is, it has a countable dense subset. This means that there exists a countable set $S \subset \mathbb { R }$ such that 

for all $x \in \mathbb { R } , \varepsilon > 0$ there exists $y \in S$ such that $| x - y | < \varepsilon$ 

Indeed one can take $S = \mathbb { Q }$ (the rationals). 

One can similarly show that $\mathbb { R } ^ { n }$ is separable for $n \geq 2$ . As $\mathbb { C }$ inherits its metric space structure from $\mathbb { R } ^ { 2 }$ , it follows that $\mathbb { C }$ is separable. 

Lemma 7.19 (Arzel´a–Ascoli theorem). Let $\Omega \subset \mathbb { C }$ be open and $\mathcal { F }$ a family of functions $f : \Omega \to \mathbb { C }$ $I f { \mathcal { F } }$ is locally uniformly bounded and locally uniformly equicontinuous, then $\mathcal { F }$ is a normal family. 

Proof. We use a “diagonalization” argument. 

Let $\{ f _ { n } \} _ { n = 1 } ^ { \infty } \subset { \mathcal { F } }$ and let $K \subset \Omega$ be compact. Let $\{ w _ { j } \} _ { j = 1 } ^ { \infty }$ be a dense subset of $K$ . 

As the sequence $\{ f _ { n } ( w _ { 1 } ) \}$ is uniformly bounded, there exists a subsequence $\{ f _ { n } ^ { 1 } \}$ such that $f _ { n } ^ { 1 } ( w _ { 1 } )$ converges. 

Similarly, from the sequence $\left\{ f _ { n } ^ { 1 } \right\}$ we can extract a sequence $\{ f _ { n } ^ { 2 } \}$ such that $f _ { n } ^ { 2 } ( w _ { 2 } )$ converges. Note that $f _ { n } ^ { 2 } ( w _ { 1 } )$ also converges. 

Proceeding inductively, we can construct subsequences $\{ f _ { n } ^ { k } \}$ such that $f _ { n } ^ { k } ( w _ { j } )$ converges for $j =$ $1 , \ldots , k$ 

Now consider the diagonal sequence $g _ { n } = f _ { n } ^ { n }$ . By construction $g _ { n } ( w _ { j } )$ converges for all $j .$ 

We will now show that in fact $g _ { n }$ converges uniformly on $K$ . 

Let $\varepsilon > 0$ and (by equicontinuity) choose $\delta > 0$ so that 

for all $f \in \mathcal { F } , \ z , w \in K$ , we have $| z - w | < \delta \implies | f ( z ) - f ( w ) | < \varepsilon .$ 

By the denseness of $\{ w _ { j } \}$ and compactness of $K .$ , 

there exists J ∈ N such that $K \subset \bigcup _ { j = 1 } ^ { J } B _ { \delta } ( w _ { j } ) .$ 

We may now find $N \in  { \mathbb { N } }$ large enough that 

$$
n, m > N \implies | g _ {n} (w _ {j}) - g _ {m} (w _ {j}) | <   \varepsilon \quad \text { for   all } \quad j = 1, \ldots , J.
$$

Now let $z \in K$ . Then there exists $j \in \{ 1 , \dotsc , J \}$ such that $z \in B _ { \delta } ( w _ { j } )$ . Thus for $n , m > N$ we have 

$$
\begin{array}{c} | g _ {n} (z) - g _ {m} (z) | \leq | g _ {n} (z) - g _ {n} (w _ {j}) | + | g _ {n} (w _ {j}) - g _ {m} (w _ {j}) | \\ + | g _ {m} (w _ {j}) - g _ {m} (z) | \\ <   3 \varepsilon . \end{array}
$$

It follows that $\left\{ g _ { n } \right\}$ is uniformly Cauchy on K, and thus converges uniformly on $K . \ ( C h e c k ! )$ 

We have shown: for any compact set $K , \{ f _ { n } \}$ has a subsequence that converges uniformly on $K$ 

However, we need to find one subsequence that converges uniformly on every compact set. 

To this end, for each ` we define 

$$
K _ {\ell} = \{z \in \Omega : | z | \leq \ell \quad \text { and } \quad \inf _ {w \in \mathbb {C} \setminus \{\Omega \}} | z - w | \geq \frac {1}{\ell} \}.
$$

Then each $K _ { \ell }$ is compact, $K _ { \ell } \subset K _ { \ell + 1 }$ , and $\Omega = \cup _ { \ell } K _ { \ell }$ 

Now let $\left\{ f _ { n } ^ { 1 } \right\}$ be a subsequence of $\{ f _ { n } \}$ that converges uniformly on $K _ { 1 }$ ; let $\{ f _ { n } ^ { 2 } \}$ be a subsequence of $\left\{ f _ { n } ^ { 1 } \right\}$ that converges uniformly on $K _ { 2 }$ , and so on. 

Now consider the diagonal sequence $g _ { n } = f _ { n } ^ { n }$ . Then $\left\{ g _ { n } \right\}$ converges uniformly on each $K _ { \ell }$ 

Since any compact $K \subset \Omega$ is contained in some $K _ { \ell } ,$ it follows that $\left\{ g _ { n } \right\}$ converges uniformly on every compact subset of Ω.  

The next result tells us that for a family of holomorphic functions, boundedness implies equicontinuity “for free”. 

Theorem 7.20 (Montel’s theorem). Suppose $\mathcal { F }$ is a family of holomorphic functions that is locally uniformly bounded. Then $\mathcal { F }$ is locally uniformly equicontinuous, and hence (by Arzel´a–Ascoli) $\mathcal { F }$ is a normal family. 

Proof. Let $K \subset \Omega$ be compact. By compactness, we may find $r > 0$ such that $B _ { 3 r } ( z ) \subset \Omega$ for all $z \in K . \ ( C h e c k ! )$ 

We next define the set 

$$
S _ {r} = \{\alpha \in \Omega : \inf _ {\beta \in K} | \alpha - \beta | \leq 2 r \}
$$

and note that S is compact (why?). Thus by assumption there exists $A _ { r } > 0$ such that 

$$
| f (\alpha) | \leq A _ {r} \quad \text { for } \quad \alpha \in S _ {r}, f \in \mathcal {F}
$$

Now let $z , w \in K$ with $| z - w | < r$ 

Using the Cauchy integral formula and the fact that $\partial B _ { 2 r } ( w ) \subset S _ { r }$ , we find that for $f \in { \mathcal { F } }$ we have 

$$
\begin{array}{l} | f (z) - f (w) | = \bigg | \frac {1}{2 \pi i} \int_ {\partial B _ {2 r} (w)} f (\alpha) \bigg [ \frac {1}{\alpha - z} - \frac {1}{\alpha - w} \bigg ] d \alpha \bigg | \\ \qquad \leq \frac {1}{2 \pi} \int_ {\partial B _ {2 r} (w)} | f (\alpha) |   \frac {| z - w |}{| \alpha - z |   | \alpha - w |} d \alpha \\ \qquad \leq \frac {4 \pi r}{2 \pi} \frac {| z - w |}{2 r \cdot r}   \sup _ {\alpha \in \partial B _ {2 r} (w)} | f (\alpha) | \\ \qquad \leq \frac {A _ {r}}{r} | z - w |. \end{array}
$$

Hence given $\varepsilon > 0$ , we may choose $\delta < \operatorname* { m i n } \{ r , { \frac { \varepsilon r } { A _ { r } } } \}$ and it follows that for $z , w \in K$ we have 

$$
| z - w | <   \delta \implies | f (z) - f (w) | <   \varepsilon \quad \text { for   all } \quad f \in \mathcal {F}.
$$

As K was arbitrary, we conclude that $\mathcal { F }$ is locally uniformly equicontinuous, as needed.  

7.7. Riemann mapping theorem. We turn to the main result in our study of conformal mappings. 

Theorem 7.21 (Riemann mapping theorem). Let $\varnothing \neq \Omega \subsetneq \mathbb { C }$ be simply connected and $z _ { 0 } \in \Omega$ $T h e n$ there exists a unique biholomorphism $F : \Omega  \mathbb { D }$ such that $F ( z _ { 0 } ) = 0$ and $F ^ { \prime } ( z _ { 0 } ) > 0$ 

As a consequence, $i f \varnothing \neq U , V \subsetneq \mathbb { C }$ are simply connected, then $U \sim V$ 

Remark 7.22. The uniqueness statement follows immediately, since if F and $\tilde { F }$ are two such biholomorphisms, then $g = F \circ \tilde { F } ^ { - 1 } \in \mathrm { A u t } ( \mathbb { D } )$ with $g ( 0 ) = 0$ , so that $g ( z ) = e ^ { i \theta } z$ for some $\theta \in \mathbb { R }$ As $g ^ { \prime } ( 0 ) > 0$ we must have $g ( z ) = z , \mathrm { i . e . } \ F = \tilde { F }$ 

Also, to see that any simply connected $U , V \subsetneq \mathbb { C }$ are biholomorphic, we simply recall that $U \sim \mathbb { D }$ and $\mathbb { D } \sim V$ implies $U \sim V . \qquad \bigtriangledown$ 

As mentioned above, we will construct the biholomorphism as a limit of functions. 

As such, the following lemma will be useful. 

Lemma 7.23. Let $\Omega \subset \mathbb { C }$ be open and connected. Suppose $\left\{ f _ { n } \right\}$ is a sequence of injective functions $f _ { n } : \Omega \to \mathbb { C }$ that converge locally uniformly to the function $f : \Omega \to \mathbb { C }$ . Then f is either injective or constant. 

Proof. First note that as f is the locally uniform limit of holomorphic functions, it is holomorphic. 

Suppose that f is not injective, so that there exist distinct $z _ { 1 } , z _ { 2 } \in \Omega$ such that $f ( z _ { 1 } ) = f ( z _ { 2 } )$ 

We will show that f is constant. 

Define $g _ { n } ( z ) = f _ { n } ( z ) - f _ { n } ( z _ { 1 } )$ 

As each $f _ { n }$ is injective, we see that each $g _ { n }$ has exactly one zero in $\Omega$ at $z = z _ { 1 }$ 

We also note that $\left\{ g _ { n } \right\}$ converges locally uniformly on Ω to $g ( z ) : = f ( z ) - f ( z _ { 1 } )$ 

Suppose $g$ is not identically zero. Then $g$ has an isolated zero at $z _ { 2 }$ (since $\Omega$ is connected). 

For a suficiently small circle $\gamma$ around $z _ { 2 } ,$ , we can guarantee that $g$ does not vanish on $\gamma$ and $z _ { 1 } \notin \gamma \cup$ interior(γ). 

Using the argument principle and the fact that $\textstyle { \frac { 1 } { g _ { n } } } \to { \frac { 1 } { g } }$ and $g _ { n } ^ { \prime }  g ^ { \prime }$ uniformly on $\gamma ,$ we deduce 

$$
0 \equiv \frac {1}{2 \pi i} \int_ {\gamma} \frac {g _ {n} ^ {\prime} (z)}{g _ {n} (z)} d z \rightarrow \frac {1}{2 \pi i} \int_ {\gamma} \frac {g ^ {\prime} (z)}{g (z)} d z = 1,
$$

a contradiction. Thus g must be identically zero, that is, $f ( z ) \equiv f ( z _ { 1 } )$ 

Proof of Theorem 7.21. We proceed in three main steps. 

Step 1. We show that there exists an open set $U \subset \mathbb { D }$ such that $\Omega \sim U$ and $0 \in U$ 

To this end, pick $\alpha \in \mathbb { C } \backslash \Omega$ . As the holomorphic function $z \mapsto z - \alpha$ is nonzero on $\Omega$ we may define a holomorphic function $f : \Omega \to \mathbb { C }$ such that 

$$
e ^ {f (z)} = z - \alpha . \quad (*)
$$

In particular f is injective. 

We now fix $w \in \Omega$ . We claim that there exists $\varepsilon > 0$ such that 

$$
| f (z) - (f (w) + 2 \pi i) | > \varepsilon \quad \text { for   all } \quad z \in \Omega .
$$

Indeed, otherwise we may find $\{ z _ { n } \} \subset \Omega$ such that $f ( z _ { n } ) \to f ( w ) + 2 \pi i .$ 

But then 

$$
e ^ {f (z _ {n})} = z _ {n} - \alpha \rightarrow e ^ {f (w)} = w - \alpha , \quad \text { so   that } \quad z _ {n} \rightarrow w.
$$

However $f ( z _ { n } ) \to f ( w ) + 2 \pi i \neq f ( w )$ , so this contradicts the continuity of $f .$ . 

It follows that the function $F : \Omega \to \mathbb { C }$ 

$$
F (z) = \frac {1}{f (z) - (f (w) + 2 \pi i)}
$$

is a holomorphic, injective, and bounded function. 

In particular F is a biholomorphism onto its (open) image. 

As $F$ is bounded, we may translate and rescale F so that $F ( \Omega ) \subset \mathbb { D }$ and $0 \in F ( \Omega )$ 

Step 2. By Step 1, we may assume without loss of generality that $\Omega \subset \mathbb { D }$ is an open set with $0 \in \Omega$ . Define 

$\mathcal { F } = \{ f : \Omega \to \mathbb { D } | f$ is holomorphic, injective, and $f ( 0 ) = 0 \}$ 

In this step we find $f \in { \mathcal { F } }$ that maximizes $\left| f ^ { \prime } ( 0 ) \right|$ 

Note that $\mathcal { F } \neq \emptyset$ , since it contains the function $f ( z ) = z ,$ 

It is easy to see that $\mathcal { F }$ is uniformly bounded, since $| f ( z ) | \leq 1$ for all $f \in { \mathcal { F } }$ and $z \in \Omega$ 

In fact, by the Cauchy integral formulas we can deduce that 

$$
s := \sup _ {f \in \mathcal {F}} | f ^ {\prime} (0) | <   \infty .
$$

We now choose a sequence $\{ f _ { n } \} \subset \mathcal { F }$ such that $| f _ { n } ^ { \prime } ( 0 ) | \to s$ as $n \to \infty$ 

By Montel’s theorem, this sequence converges locally uniformly along a subsequence to a holomorphic function $f : \Omega \to \mathbb { C }$ with $\left| f ^ { \prime } ( 0 ) \right| = s$ 

Note that since z 7→ z belongs to ${ \mathcal { F } } ,$ we must have $s \geq 1$ 

Thus by the lemma we find that f is non-constant and hence injective. 

By continuity we find sup $| f | \le 1$ , and since f is non-constant the maximum principle implies sup $| f | < 1$ 

Finally, since $f ( 0 ) = 0 ;$ , we conclude that $f \in { \mathcal { F } }$ with $\left| f ^ { \prime } ( 0 ) \right| = s .$ 

Step 3. We show that $f : \Omega \to { \mathbb { D } }$ is a biholomorphism. 

It sufices to show that f is onto. 

Suppose toward a contradiction that 

$$
\text { there   exists } \quad \alpha \in \mathbb {D} \quad \text { such   that } \quad f (z) \neq \alpha \quad \text { for   all } \quad z \in \Omega .
$$

Consider $\psi _ { \alpha } \in \operatorname { A u t } ( \mathbb { D } )$ and define the set 

$$
A = \psi_ {\alpha} \circ f (\Omega).
$$

As Ω is simply connected, so is A. (This follows from the continuity of $\psi _ { \alpha } \circ f$ and the open mapping theorem.) 

Furthermore α $\# \ : f ( \Omega ) \ : \Longrightarrow \ : 0 \notin \ : A$ , so that we may define a branch of the logarithm $\log _ { A }$ on A. 

Now consider the square root function $g : A  \mathbb { C }$ given by 

$$
g (z) = e ^ {\frac {1}{2} \log_ {A} (z)}.
$$

Now define $F : \Omega  \mathbb { C }$ by 

$$
F = \psi_ {g (\alpha)} \circ g \circ \psi_ {\alpha} \circ f.
$$

We now notice that $F \in { \mathcal { F } }$ . Indeed, F is holomorphic and satisfies 

$$
F (0) = \psi_ {g (\alpha)} \circ g \circ \psi_ {\alpha} (0) = \psi_ {g (\alpha)} \circ g (\alpha) = 0.
$$

Moreover, $F ( \Omega ) \subset \mathbb { D }$ since this is true for each function in the composition. (Note for instance that $| g ( z ) | ^ { 2 } = | z | < \dot { 1 }$ for $z \in \mathbb { D } . )$ 1 

Finally, we note that F is injective as well since each function in the composition is. 

We now define $h ( z ) = z ^ { 2 }$ and recall $\psi _ { \alpha } ^ { - 1 } = \psi _ { \alpha }$ . Then 

$$
f = \Phi \circ F, \quad \text { with } \quad \Phi = \psi_ {\alpha} \circ h \circ \psi_ {g (\alpha)}.
$$

Now $\Phi : \mathbb { D }  \mathbb { D }$ is holomorphic with $\Phi ( 0 ) = 0 ,$ , but it is not injective because h is not. 

Thus by the Schwarz lemma we conclude $\Phi ^ { \prime } ( 0 ) < 1$ 

However, 

$$
f ^ {\prime} (0) = \Phi^ {\prime} (F (0)) F ^ {\prime} (0) = \Phi^ {\prime} (0) F ^ {\prime} (0) \implies | f ^ {\prime} (0) | <   | F ^ {\prime} (0) |,
$$

contradicting the fact that f maximizes $\left| \varphi ^ { \prime } ( 0 ) \right|$ for $\varphi \in { \mathcal { F } }$ 

We conclude f is onto, as needed. 

To complete the proof, we simply note that we may multiply f by some $e ^ { i \theta }$ to guarantee that $f ^ { \prime } ( 0 ) > 0$  

## 8. The prime number theorem

We next discuss an application of complex analysis to number theory. Our main reference for this section is Chapter XIV in Gamelin’s Complex Analysis. 

## 8.1. Preliminaries.

Definition 8.1 (Prime). Let $p \in \mathbb N$ . We call p prime if $p > 1$ and $p$ has no positive divisors other than 1 and $p .$ 

Convention. We use n to refer to arbitrary natural numbers, while p always refers to primes. 

We recall (without proof) the following essential fact about prime numbers. 

Theorem 8.2 (Fundamental theorem of arithmetic). Every $n > 1$ can be written uniquely as a product of powers of primes. 

The prime number theorem addresses the question of the asymptotic distribution of primes. For this question even to make sense, we first need the following: 

Theorem 8.3 (Euclid, 300 BC). There are infinitely many primes. 

Proof. Suppose there were only finitely many, say $p _ { 1 } , \ldots , p _ { n }$ . Now some prime $p _ { j }$ must divide $p _ { 1 } \cdots p _ { n } + 1$ . But since $p _ { j }$ also divides $p _ { 1 } \cdots p _ { n }$ we now deduce that $p _ { j }$ divides 1, a contradiction.  

Definition 8.4. We define $\pi ( n ) = \# \{ p : p \leq n \}$ 

Definition 8.5 (Asymptotic notation). We write $f ( n ) \sim g ( n )$ as $n \to \infty$ to denote 

$$
\lim _ {n \to \infty} \frac {f (n)}{g (n)} = 1.
$$

The goal of this section is to prove the following: 

Theorem 8.6 (Prime number theorem, Hadamard/de la Vall´ee Poussin, 1896). 

$$
\pi (n) \sim \frac {n}{\log n} \quad a s \quad n \to \infty .
$$

The proof will rely on the analysis of some special functions, the first of which is the following: 

Definition 8.7. We define $\begin{array} { r } { \vartheta ( x ) = \sum _ { p \leq x } \log p \quad \mathrm { f o r } \ x > 0 . } \end{array}$ 

The next proposition makes the role of $\vartheta$ clear: 

Proposition 8.8. The prime number theorem holds if and only if 

$$
\vartheta (n) \sim n \quad a s \quad n \to \infty .
$$

Proof. We first note that 

$$
0 \leq \vartheta (n) \leq \pi (n) \log n \quad \text { for } \quad n \geq 1.
$$

Next we fix $0 < \varepsilon < 1$ . Then 

$$
\begin{array}{l} \vartheta (n) \geq \sum_ {n ^ {1 - \varepsilon} <   p \leq n} \log p \\ \quad \geq (1 - \varepsilon) \log n \big [ \pi (n) - \pi (n ^ {1 - \varepsilon}) \big ] \\ \quad \geq (1 - \varepsilon) \log n \big [ \pi (n) - n ^ {1 - \varepsilon} \big ]. \end{array}
$$

Combining the two estimates above we deduce 

$$
\frac {\vartheta (n)}{n} \leq \pi (n) \frac {\log n}{n} \leq \frac {1}{1 - \varepsilon} \frac {\vartheta (n)}{n} + \frac {\log n}{n ^ {\varepsilon}} \quad \text { for } \quad n \geq 1.
$$

As 

$$
\lim _ {n \to \infty} \frac {\log n}{n ^ {\varepsilon}} = 0
$$

and $\varepsilon > 0$ was arbitrary, we deduce that 

$$
\vartheta (n) \sim n \quad \text { if   and   only   if } \quad \pi (n) \sim \frac {n}{\log n}.
$$

As a warmup, let’s prove the following bound (due to Chebyshev): 

Lemma 8.9. For all $x \geq 1$ we have $\vartheta ( x ) \leq ( 4 \log 2 ) x$ . 

Proof. We consider the binomial coeficient $b _ { n } : = { \left( \begin{array} { l } { 2 n } \\ { n } \end{array} \right) }$ and claim the following: 

(i) $b _ { n } < 2 ^ { 2 n }$ 

(ii) the product $\Pi _ { n < p < 2 n } p$ divides $b _ { n }$ (and hence is less than $2 ^ { 2 n } )$ 

For (i) we recall that $b _ { n }$ counts the number of subsets of $( 1 , \ldots , 2 n )$ with n elements, while $2 ^ { 2 n }$ counts the total number of subsets of $( 1 , \ldots , 2 n )$ 

For (ii) we argue as follows. Since 

$$
b _ {n} = \frac {(2 n) !}{n ! n !} = \frac {(n + 1) \cdots (2 n)}{1 \cdots n}
$$

is an integer, we know that $1 \cdots n$ divides $( n + 1 ) \cdots ( 2 n )$ . However, $1 \cdots n$ cannot divide any prime between n and 2n, and hence we deduce that 

$$
\frac {(n + 1) \cdots (2 n)}{1 \cdots n \cdot \prod_ {n <   p <   2 n} p}
$$

is an integer, as needed. 

Thus we have 

$$
\sum_ {n <   p <   2 n} \log p = \log \left(\prod_ {n <   p <   2 n} p\right) \leq \log (2 ^ {2 n}) \leq 2 n \log 2,
$$

and so 

$$
\vartheta (2 ^ {m}) = \sum_ {k = 1} ^ {m} \sum_ {2 ^ {k - 1} <   p <   2 ^ {k}} \log p \leq 2 \log 2 \sum_ {k = 1} ^ {m} 2 ^ {k - 1} \leq 2 ^ {m + 1} \log 2.
$$

Now for $x > 0$ we choose m so that $2 ^ { m - 1 } < x \leq 2 ^ { m }$ . Then 

$$
\vartheta (x) \leq \vartheta (2 ^ {m}) \leq 2 ^ {m + 1} \log 2 \leq (4 \log 2) x,
$$

which completes the proof. 

That is all we will say about ϑ for the moment. We turn now to our next special function. 

## 8.2. Riemann zeta function.

Definition 8.10. For $s > 1$ we define $\textstyle \zeta ( s ) = \sum _ { n = 1 } ^ { \infty } n ^ { - s }$ 

Proposition 8.11. The series defining $\zeta$ converges on $\{ s \in \mathbb { C } : R e s > 1 \}$ and defines a holomorphic function there. 

Proof. We first note that if $\varepsilon > 0$ and $S _ { \varepsilon } = \{ s \in \mathbb { C } : \operatorname { R e } s \geq 1 + \varepsilon \}$ , then the series $\sum n ^ { - s }$ converges absolutely uniformly for $s \in S _ { \varepsilon }$ . Indeed, if $s = \sigma + i t \in S _ { \varepsilon }$ , we have 

$$
| n ^ {- s} | = n ^ {- \sigma} | n ^ {- i t} | = n ^ {- \sigma} | e ^ {- i t \log n} | = n ^ {- \sigma},
$$

and hence we can use the comparison test with the series $\sum n ^ { - ( 1 + \varepsilon ) }$ 

Thus ζ is the locally uniform limit of the holomorphic functions $\begin{array} { r } { f _ { N } ( s ) : = \sum _ { n = 1 } ^ { N } n ^ { - s } } \end{array}$ on the set $\{ s \in \mathbb { C } : \operatorname { R e } s > 1 \}$ , which implies the result.  

The next lemma demonstrates a clear connection between ζ and the primes. 

Lemma 8.12. For $s \in \mathbb { C }$ with $R e s > 1$ , we have 

$$
\frac {1}{\zeta (s)} = \prod_ {p} (1 - \frac {1}{p ^ {s}}).
$$

In particular $\zeta ( s ) \neq 0$ if $R e s > 1$ 

Proof. We first note that $\sum p \ : \frac { 1 } { p ^ { s } }$ converges absolutely (locally uniformly) on $\{ s \in \mathbb { C } : \operatorname { R e } s > 1 \}$ 

Thus the product above converges. 

We now claim that for $s \in \mathbb { C }$ with Re $s > 1$ we have 

$$
\prod_ {p} \frac {1}{1 - p ^ {- s}} = \sum_ {n = 1} ^ {\infty} n ^ {- s} = \zeta (s),\tag{\((*)\}
$$

which implies the result. 

To prove (∗) we first note that for p prime and $\operatorname { R e } s > 1$ we have 

$$
{\frac {1}{1 - p ^ {- s}}} = 1 + p ^ {- s} + p ^ {- 2 s} + \dots .
$$

If we apply this to the first m primes, say $p _ { 1 } , \ldots , p _ { m }$ , then multiply, we find 

$$
\prod_ {\ell = 1} ^ {m} \frac {1}{1 - p _ {\ell} ^ {- s}} = \sum_ {k _ {1} = 0} ^ {\infty} \dots \sum_ {k _ {m} = 0} ^ {\infty} (p _ {1} ^ {k _ {1}} \dots p _ {m} ^ {k _ {m}}) ^ {- s}.
$$

By the fundamental theorem of artithmetic, every $n > 1$ can be written uniquely as a product of powers of primes. 

Thus each summand $n ^ { - s }$ appears at most once in the sum above, and as we send $m  \infty$ we will eventually cover each $n ^ { - s }$ . This proves (∗).  

The next result lets us extend ζ beyond the line $\{ s \in \mathbb { C } : \operatorname { R e } s = 1 \}$ 

Lemma 8.13. The function 

$$
s \mapsto \zeta (s) - \frac {1}{s - 1}
$$

has an analytic continuation to the set $\lbrace s \in \mathbb { C } : R e s > 0 \rbrace$ . In particular, ζ has a meromorphic continuation to $\{ s \in \mathbb { C } : R e s > 0 \}$ with a single simple pole at $s = 1$ with res<sub>1</sub> $\zeta = 1$ 

Proof. First for $s \in \mathbb { C }$ with $\operatorname { R e } s > 1$ we can write 

$$
\zeta (s) - \frac {1}{s - 1} = \sum_ {n = 1} ^ {\infty} n ^ {- s} - \int_ {1} ^ {\infty} x ^ {- s} d x = \sum_ {n = 1} ^ {\infty} \left(\int_ {n} ^ {n + 1} [ n ^ {- s} - x ^ {- s} ] d x\right).
$$

We now claim that the series on the right actually converges absolutely (locally uniformly) whenever Re $s > 0$ , which implies the result. 

Indeed, we can write 

$$
\int_ {n} ^ {n + 1} \left[ n ^ {- s} - x ^ {- s} \right] d x = \int_ {n} ^ {n + 1} \int_ {n} ^ {x} s u ^ {- (s + 1)} d u d x,
$$

so that 

$$
\left| \int_ {n} ^ {n + 1} [ n ^ {- s} - x ^ {- s} ] d x \right| \leq | s | \max _ {u \in [ n, n + 1 ]} | u ^ {- (s + 1)} |.
$$

As 

$$
| u ^ {- (s + 1)} | = u ^ {- (\mathrm{Re} s + 1)} \leq n ^ {- (\mathrm{Re} s + 1)}
$$

for $u \in [ n , n + 1 ]$ , the claim follows by comparison with the series $\scriptstyle \sum _ { n } n ^ { - ( \mathrm { R e } s + 1 ) }$ 

Remark 8.14. One can actually show that ζ has a meromorphic continuation into all of $\mathbb { C } ,$ with no other singularities than the pole at $s = 1$ . We will not pursue this direction. 

We next study the zeros of the $\zeta$ function, which will also lead to our final special function. 

We begin by using Lemma 8.12 to write 

$$
\log \left(\frac {1}{\zeta (s)}\right) = \log \left(\prod_ {p} 1 - \frac {1}{p ^ {s}}\right) = \sum_ {p} \log (1 - p ^ {- s}).
$$

As 

$$
p ^ {- s} = e ^ {- s \log p} \implies \frac {d}{d s} \big (p ^ {- s} \big) = - \log p \cdot e ^ {- s \log p} = - \log p \cdot p ^ {- s},
$$

we find 

$$
- \frac {\zeta^ {\prime} (s)}{\zeta (s)} = \sum_ {p} \frac {\log p \cdot p ^ {- s}}{1 - p ^ {- s}} = \sum_ {p} \frac {\log p}{p ^ {s} - 1}.\tag{\( (*) \}
$$

We split the sum into two pieces: 

$$
\sum_ {p} \frac {\log p}{p ^ {s} - 1} = \sum_ {p} \frac {\log p}{p ^ {s}} + \sum_ {p} \frac {\log p}{p ^ {s} (p ^ {s} - 1)}
$$

and define 

$$
\Phi (s) := \sum_ {p} \frac {\log p}{p ^ {s}}.
$$

Note that Φ converges absolutely and defines a holomorphic function on $\{ s \in \mathbb { C } : \operatorname { R e } s > 1 \}$ 

In fact, using Lemma 8.13 and (∗) we can say more: 

Lemma 8.15. The function Φ has a meromorphic continuation to $\{ s \in \mathbb { C } : R e s > { \frac { 1 } { 2 } } \}$ , with simple poles precisely at the poles and zeros of ζ. 

Proof. We first rewrite (∗) as 

$$
\Phi (s) = - \frac {\zeta^ {\prime} (s)}{\zeta (s)} - \sum_ {p} \frac {\log p}{p ^ {s} (p ^ {s} - 1)}.
$$

As $\zeta$ is meromorphic on $\{ s \in \mathbb { C } : \operatorname { R e } s > 0 \}$ and the function 

$$
s \mapsto \sum_ {p} \frac {\log p}{p ^ {s} (p ^ {s} - 1)}
$$

defines a holomorphic function on $\{ s \in \mathbb { C } : \operatorname { R e } s > \frac { 1 } { 2 } \}$ , we deduce that Φ has a meromorphic continuation to $\lbrace s \in \mathbb { C } : \operatorname { R e } s > { \frac { 1 } { 2 } } \rbrace$ 

Furthermore, the formula above also shows that Φ has simple poles at the poles and zeros of $\zeta .$ $( W h y ? )$  

Remark 8.16. We can now see that $\Phi$ has a simple pole at $s = 1$ , since $\zeta$ does. Moreover, the formula above implies that $\mathrm { r e s } _ { 1 } \Phi = \mathrm { r e s } _ { 1 } \zeta = 1$ 

Finally we record a result that will be crucial for the proof of the prime number theorem. 

Proposition 8.17. The function $\zeta$ has no zeros on the line $\ell : = \{ s \in \mathbb { C } : R e s = 1 \}$ . Thus Φ has no poles on ` other than the pole at $s = 1$ 

Proof. A fair warning: the proof is rather mysterious. 

Suppose toward a contradiction that $\zeta ( 1 + i t ) = 0$ for some $t \neq 0$ 

In this case we find 

$$
| \zeta (\sigma + i t) | ^ {4} \leq C (\sigma - 1) ^ {4} \quad \mathrm{as} \quad \sigma \to 1 ^ {+}.
$$

As ζ has a simple pole at $s = 1$ , we also have 

$$
| \zeta (\sigma) | ^ {3} \leq C ^ {\prime} (\sigma - 1) ^ {- 3} \quad \text { as } \quad \sigma \to 1 ^ {+}.
$$

As ζ is holomorphic at $s = \sigma + 2 i t _ { 0 }$ , we have that $\zeta ( \sigma + 2 i t _ { 0 } )$ stays bounded as $\sigma  1 ^ { + }$ 

Thus we deduce 

$$
| \zeta^ {3} (\sigma) \zeta^ {4} (\sigma + i t) \zeta (\sigma + 2 i t) | \rightarrow 0 \quad \text {as} \quad \sigma \rightarrow 1 ^ {+}. (*)
$$

On the other hand, using the formula above and using the power series for log we have the following for $s \in \mathbb { C }$ with $\operatorname { R e } s > 1$ : 

$$
\log \left(\frac {1}{\zeta (s)}\right) = \sum_ {p} \log (1 - p ^ {- s}) = - \sum_ {p} \sum_ {m = 1} ^ {\infty} \frac {p ^ {- m s}}{m} = - \sum_ {n = 1} ^ {\infty} c _ {n} n ^ {- s},
$$

where $\begin{array} { r } { c _ { n } = \frac { 1 } { m } } \end{array}$ if $n = p ^ { m }$ and $c _ { n } = 0$ otherwise. 

Thus for $s \in \mathbb { C }$ with Re $s > 1$ we have 

$$
\log \zeta (s) = \sum_ {n = 1} ^ {\infty} c _ {n} n ^ {- s} \quad \text { for   some } \quad c _ {n} \geq 0.
$$

We now let $s = \sigma + i t$ for $\sigma > 1$ and note that 

$$
\mathrm{Re} n ^ {- s} = \mathrm{Re} (n ^ {- \sigma} e ^ {i t \log n}) = n ^ {- \sigma} \cos (t \log n).
$$

Thus 

$$
\begin{array}{r l} & {\log | \zeta^ {3} (\sigma) \zeta^ {4} (\sigma + i t) \zeta (\sigma + 2 i t) |} \\ & {\quad = 3 \log | \zeta (\sigma) | + 4 \log | \zeta (\sigma + i t) | + \log | \zeta (\sigma + 2 i t) |} \\ & {\quad = 3 \mathrm{Re} \log \zeta (\sigma) + 4 \mathrm{Re} \log \zeta (\sigma + i t) + \mathrm{Re} \log \zeta (\sigma + 2 i t)} \\ & {\quad = \sum_ {n = 1} ^ {\infty} c _ {n} n ^ {- \sigma} [ 3 + 4 \cos (t \log n) + \cos (2 t \log n) ]} \\ & {\quad = \sum_ {n = 1} ^ {\infty} 2 c _ {n} n ^ {- \sigma} \big [ 1 + \cos (t \log n) \big ] ^ {2}. \qquad (C h e c k!)} \end{array}
$$

In particular 

$$
\log | \zeta^ {3} (\sigma) \zeta^ {4} (\sigma + i t) \zeta (\sigma + 2 i t) | \geq 0,
$$

which contradicts (∗) since log x is negative for $x \in ( 0 , 1 )$ 

Remark 8.18. We now know that $\zeta$ has no zeros on $\{ s \in \mathbb { C } : \operatorname { R e } s \geq 1 \}$ 

One can show (via the so-called “functional equation” for $\zeta )$ that the only zeros of $\zeta$ in $\{ s \in \mathbb { C }$ Re $s \leq 0 \}$ are the “trivial zeros” at the negative even integers. 

Thus all “non-trivial” zeros of $\zeta$ lie in the “critical strip” $S : = \{ s \in \mathbb { C } : 0 < \mathrm { R e } s < 1 \}$ 

It is known that $\zeta$ has infinitely many zeros in $S ,$ and in fact their asymptotic distribution is known. 

The Riemann hypothesis states that all of the zeros of $\zeta$ in S lie on $\lbrace s \in \mathbb { C } : \operatorname { R e } s = \frac { 1 } { 2 } \rbrace$ 

The Riemann hypothesis is one of the most famous open problems in mathematics; solving it will earn you a million dollar prize. 

8.3. Laplace transforms. We next introduce an analytic tool that will play an important role in the proof of the prime number theorem. 

Definition 8.19 (Laplace transform). Let $h : [ 0 , \infty ) \to \mathbb { R }$ be piecewise continuous and have order of growth $\leq \rho .$ The Laplace transform of h is the function 

$$
(\mathcal {L} h) (s) = \int_ {0} ^ {\infty} e ^ {- s t} h (t) d t,
$$

which defines a holomorphic function on $\{ s \in \mathbb { C } : \operatorname { R e } s > \rho \}$ 

Laplace transforms show up in a variety of settings. They are frequently applied in the context of ODEs and electrical engineering, for example. 

We have a specific goal in mind, so we will not pursue the general theory. Instead we will only prove the following: 

Proposition 8.20. Suppose $h : [ 0 , \infty ) \to \mathbb { R }$ is a bounded piecewise continuous function. Suppose $\mathcal { L } h$ has an analytic continuation across the imaginary axis. Then 

$$
\lim _ {T \to \infty} \int_ {0} ^ {T} h (t) d t = \lim _ {x \to 0 +} (\mathcal {L} h) (x).
$$

Proof. Let $g$ denote the analytic continuation of $\mathcal { L } h$ and let $\varepsilon > 0$ 

For $T > 0$ we define 

$$
g _ {T} (z) = \int_ {0} ^ {T} e ^ {- z s} h (s) d s
$$

and note that $g _ { T }$ is an entire function. 

To prove the theorem it sufices to show 

$$
| g (0) - g _ {T} (0) | <   4 \varepsilon \quad \text { for   all } \quad T \quad \text { sufficiently   large. } (*)
$$

Let M denote an upper bound for $h ,$ and choose $R > 0$ large enough that 

$$
\frac {M}{R} <   \varepsilon .
$$

We next choose $\delta > 0$ small enough that $g$ is holomorphic in an open set containing 

$$
\Omega_ {\delta} = \{z \in B _ {R} (0): \operatorname{Re} z > - \delta \}.
$$

By the Cauchy integral formula, we have 

$$
g (0) - g _ {T} (0) = \frac {1}{2 \pi i} \int_ {\partial \Omega_ {\delta}} [ g (z) - g _ {T} (z) ] \underbrace {e ^ {z T} \left(1 + \frac {z ^ {2}}{R ^ {2}}\right)} _ {:= F (z)} \frac {d z}{z}.
$$

We write 

$$
\partial \Omega_ {\delta} = \gamma_ {1} \cup \gamma_ {2} \cup \gamma_ {3},
$$

where 

$\gamma _ { 1 } = \{ z \in \partial \Omega _ { \delta } : \operatorname { R e } z > 0 \} \mathrm { ~ }$ 

$\gamma _ { 2 } = \{ z \in \partial \Omega _ { \delta } : \operatorname { R e } z = - \delta \} ,$ 

$\gamma _ { 3 } = \partial \Omega _ { \delta } \backslash ( \gamma _ { 1 } \cup \gamma _ { 2 } ) \quad { \mathrm { ( t h e ~ s m a l l ~ a r c s ) } } .$ 

For $z = x + i y \in \gamma _ { 1 }$ we have 

$$
| g (z) - g _ {T} (z) | \leq \left| \int_ {T} ^ {\infty} e ^ {- s z} h (s) d s \right| \leq M \int_ {T} ^ {\infty} e ^ {- s x} d s \leq \frac {M e ^ {- x T}}{x}.
$$

As $\begin{array} { r } { | 1 + \frac { z ^ { 2 } } { R ^ { 2 } } | = 2 \frac { | x | } { R } } \end{array}$ whenever $| z | = R ,$ , we deduce 

$$
\left| \frac {1}{2 \pi i} \int_ {\gamma_ {1}} [ g (z) - g _ {T} (z) ] F (z) \frac {d z}{z} \right| \leq \frac {\pi R}{2 \pi} \frac {M e ^ {- x T}}{x} \frac {e ^ {x T}}{R} \frac {2 x}{R} \leq \frac {M}{R} <   \varepsilon .
$$

To proceed, we treat $g$ and $g _ { T }$ separately. 

As $g _ { T }$ is entire, we may write 

$$
\frac {1}{2 \pi i} \int_ {\gamma_ {2} \cup \gamma_ {3}} g _ {T} (z) F (z) \frac {d z}{z} = \frac {1}{2 \pi i} \int_ {\gamma_ {4}} g _ {T} (z) F (z) \frac {d z}{z},
$$

where 

$$
\gamma_ {4} = \{z \in B _ {R} (0): \operatorname{Re} z <   0 \}.
$$

For $z = x + i y \in \gamma _ { 4 }$ we estimate 

$$
| g _ {T} (z) | = \left| \int_ {0} ^ {T} e ^ {- s z} h (s) d s \right| \leq M \int_ {0} ^ {T} e ^ {- s x} d s \leq \frac {M e ^ {- x T}}{| x |}.
$$

Thus as above we have 

$$
\left| \frac {1}{2 \pi i} \int_ {\gamma_ {4}} g _ {T} (z) F (z) \frac {d z}{z} \right| \leq \frac {\pi R}{2 \pi} \frac {M e ^ {- x T}}{| x |} \frac {e ^ {x T}}{R} \frac {2 | x |}{R} \leq \frac {M}{R} <   \varepsilon .
$$

We next note that for $z \in \gamma _ { 3 }$ we have 

$$
| e ^ {z T} | = e ^ {R T \cos \arg z} \leq 1
$$

and that the length of $\gamma _ { 3 }$ tends to zero as $\delta \to 0$ . Thus for $\delta$ small enough we find 

$$
\left| \frac {1}{2 \pi i} \int_ {\gamma_ {3}} g (z) F (z) \frac {d z}{z} \right| <   \varepsilon \quad \text { for   any } \quad T > 0.
$$

Finally for $z \in \gamma _ { 2 }$ we have $| e ^ { z T } | = e ^ { - \delta T }$ , thus for all $T$ suficiently large we get 

$$
\left| \frac {1}{2 \pi i} \int_ {\gamma_ {2}} g (z) F (z) \frac {d z}{z} \right| <   \varepsilon .
$$

Collecting the estimates above gives $( * )$ , as needed. 

8.4. Proof of the prime number theorem. We turn to the proof of the prime number theorem. Recall from Proposition 8.8 that it sufices to show 

$$
\vartheta (n) \sim n \quad \text { as } \quad n \to \infty , \quad \text { where } \quad \vartheta (x) = \sum_ {p \leq x} \log p.
$$

We begin with a lemma that brings together some ideas from the previous sections: 

Lemma 8.21. For $s \in \mathbb { C }$ with Re $s > 1$ we have 

$$
\big (\mathcal {L} \vartheta (e ^ {t}) \big) (s) = \frac {1}{s} \Phi (s).
$$

Proof. By Lemma 8.9, the function $t \mapsto \vartheta ( e ^ { t } )$ has order of growth $\leq 1$ . Thus its Laplace transform defines a holomorphic function on $\{ s \in \mathbb { C } : \operatorname { R e } s > 1 \}$ 

Let $p _ { n }$ denote the $n ^ { t h }$ prime. Then $\vartheta ( e ^ { t } )$ is constant for log $p _ { n } < t < \log p _ { n + 1 }$ , so that 

$$
\int_ {\log p _ {n}} ^ {\log p _ {n + 1}} e ^ {- s t} \vartheta (e ^ {t}) d t = \vartheta (p _ {n}) \frac {e ^ {- s t}}{- s} \bigg | _ {t = \log p _ {n}} ^ {\log p _ {n + 1}} = \frac {1}{s} \vartheta (p _ {n}) \big (p _ {n} ^ {- s} - p _ {n + 1} ^ {- s} \big).
$$

Summing over n and using that 

$$
\vartheta (p _ {n}) - \vartheta (p _ {n - 1}) = \log p _ {n},
$$

we deduce 

$$
\begin{array}{r l} \int_ {0} ^ {\infty} e ^ {- s t} \vartheta (e ^ {t}) d t & = \frac {1}{s} \sum_ {n} \vartheta (p _ {n}) (p _ {n} ^ {- s} - p _ {n + 1} ^ {- s}) \\ & = \frac {1}{s} \sum_ {n} \big [ \vartheta (p _ {n}) - \vartheta (p _ {n - 1}) \big ] p _ {n} ^ {- s} \\ & = \frac {1}{s} \sum_ {p} \frac {\log p}{p ^ {s}}, \end{array}
$$

which completes the proof. 

We next consider the function 

$$
h (t) = \vartheta (e ^ {t}) e ^ {- t} - 1.
$$

Lemma 8.22. The Laplace transform of h is given by the formula 

$$
(\mathcal {L} h) (s) = \frac {\Phi (s + 1)}{s + 1} - \frac {1}{s}
$$

and has an analytic continuation across the imaginary axis. 

Proof. By the previous lemma, we can compute that for Re $s > 0$ we have 

$$
\begin{array}{r l} & {(\mathcal {L} h) (s) = \int_ {0} ^ {\infty} e ^ {- s t} [ \vartheta (e ^ {t}) e ^ {- t} - 1 ] d t} \\ & {\qquad = \int_ {0} ^ {\infty} e ^ {- (s + 1) t} \vartheta (e ^ {t}) d t - \int_ {0} ^ {\infty} e ^ {- s t} d t} \\ & {\qquad = \frac {\Phi (s + 1)}{s + 1} - \frac {1}{s}.} \end{array}
$$

We know that Φ is holomorphic for $\operatorname { R e } s > 1$ , and by Lemma 8.15 we know that $\Phi$ has a mermomorphic continuation to $\lbrace s \in \mathbb { C } : \operatorname { R e } s > \frac { 1 } { 2 } \rbrace$ 

Moreover, from Proposition $8 . 1 7$ we know that the only pole of $\Phi$ on the line $\{ s \in \mathbb { C } : \operatorname { R e } s = 1 \}$ is the simple pole at $s = 1$ , with res ${ \bf 1 } \Phi = 1$ 

We conclude that the function 

$$
s \mapsto \frac {\Phi (s + 1)}{s + 1} - \frac {1}{s}
$$

can be continued analytically across the imaginary axis, which completes the proof. 

We now have all of the ingredients we need to prove the prime number theorem. 

Proof of the Theorem 8.6. We first use Lemma 8.22 and Proposition 8.20 to conclude that 

$$
\lim _ {T \to \infty} \int_ {0} ^ {T} [ \vartheta (e ^ {t}) e ^ {- t} - 1 ] d t
$$

exists. Changing variables via $x = e ^ { t }$ , this implies 

$$
\lim _ {R \to \infty} \int_ {1} ^ {R} \left[ \frac {\vartheta (x)}{x} - 1 \right] \frac {d x}{x} \quad \text { exists. }\tag{\((*)\}
$$

We will now use $( * )$ to show that $\vartheta ( x ) \sim x \ \mathrm { a s } \ x  \infty$ , which by Proposition 8.8 is equivalent to the prime number theorem. 

First we suppose toward a contradiction that $\vartheta ( x ) > ( 1 + \varepsilon ) x$ for some $\varepsilon > 0$ and for arbitrarily large x. 

As ϑ is increasing, for any such x we have 

$$
\begin{array}{r l} & {\int_ {x} ^ {(1 + \varepsilon) x} \left[ \frac {\vartheta (t)}{t} - 1 \right] \frac {d t}{t} \geq \int_ {x} ^ {(1 + \varepsilon)} \left[ \frac {\vartheta (x)}{t} - 1 \right] \frac {d t}{t}} \\ & {\qquad \geq \int_ {x} ^ {(1 + \varepsilon) x} \left[ (1 + \varepsilon) \frac {x}{t} - 1 \right] \frac {d t}{t}} \\ & {\qquad \geq \int_ {1} ^ {1 + \varepsilon} \left[ \frac {1 + \varepsilon}{r} - 1 \right] \frac {d r}{r}} \\ & {\qquad \geq \varepsilon - \log (1 + \varepsilon) > 0.} \end{array}
$$

Thus as $R \to \infty$ we have that 

$$
\int_ {1} ^ {R} \left[ \frac {\vartheta (t)}{t} - 1 \right] \frac {d t}{t}
$$

increases by $\varepsilon - \log ( 1 + \varepsilon )$ over infinitely many disjoint intervals of the form $( x , ( 1 + \varepsilon ) x )$ , which contradicts (∗). 

Arguing similarly, we find that we cannot have $\vartheta ( x ) < ( 1 - \varepsilon ) x$ for some $\varepsilon > 0$ for arbitrarily large values of x. 

We conclude that $\vartheta ( x ) \sim x \ \mathrm { a s } \ x  \infty$ , which completes the proof. 

$$
\text {   APPENDIX   A.   PROOF   OF   LEMMA   6.16   }
$$

We include here a proof of Lemma 6.16, which was a bit too technical to include in the lectures. 

We use the notation introduced in Section 6, specifically in the proof of Hadamard’s factorization theorem. 

Lemma A.1 (More bounds for $E _ { k } )$ . For all k we have: 

$$
(i i) \quad | z | \leq \frac {1}{2} \implies | E _ {k} (z) | \geq e ^ {- 2 | z | ^ {k + 1}}
$$

(iii) $\begin{array} { r } { | z | \geq \frac { 1 } { 2 } \implies | E _ { k } ( z ) | \geq | 1 - z | e ^ { - c | z | ^ { k } } } \end{array}$ , where the constant may depend on k. 

Proof. For $| z | \leq { \frac { 1 } { 2 } }$ we can write $\log ( 1 - z )$ in a power series 

$$
\log (1 - z) = - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n},
$$

with $1 - z = e ^ { \log ( 1 - z ) }$ . Thus 

$$
E _ {k} (z) = e ^ {\log (1 - z) + z + z ^ {2} / 2 + \dots + z ^ {k} / k} = e ^ {- \sum_ {j = k + 1} ^ {\infty} z ^ {j} / j}.
$$

We now notice that since $| z | \leq { \frac { 1 } { 2 } }$ , we have 

$$
\left| \sum_ {j = k + 1} ^ {\infty} \frac {z ^ {j}}{j} \right| \leq | z | ^ {k + 1} \sum_ {j = k + 1} ^ {\infty} | z | ^ {j - k - 1} \leq | z | ^ {k + 1} \sum_ {j = 0} ^ {\infty} (\frac {1}{2}) ^ {j} \leq 2 | z | ^ {k + 1}.
$$

Thus since $| e ^ { w } | \geq e ^ { - | w | }$ we can estimate 

$$
| E _ {k} (z) | = | e ^ {- \sum_ {j = k + 1} ^ {\infty} z ^ {j} / j} | \geq e ^ {- 2 | z | ^ {k + 1}},
$$

which gives (ii). 

For (iii), suppose $| z | \geq { \frac { 1 } { 2 } }$ . As $| e ^ { w } | \geq e ^ { - | w | }$ it sufices to show 

$$
e ^ {- | z + z ^ {2} / 2 + \dots + z ^ {k} / k |} \geq e ^ {- c | z | ^ {k}}.
$$

This follows from the fact that for $| z | \geq { \frac { 1 } { 2 } }$ we have 

$$
\left| z + z ^ {2} / 2 + \dots + z ^ {k} / k \right| \leq C _ {k} | z | ^ {k}.
$$

Lemma A.2. With $\rho _ { f } , k , \left\{ a _ { n } \right\}$ as in Theorem 6.15, we have the following estimate: 

$$
\forall s \in (\rho_ {f}, k + 1) \exists c > 0: z \in \mathbb {C} \backslash \bigcup_ {n} B _ {\frac {1}{| a _ {n} | ^ {k + 1}}} (a _ {n}) \implies \left| \prod_ {n = 1} ^ {\infty} E _ {k} (\frac {z}{a _ {n}}) \right| \geq e ^ {- c | z | ^ {s}},
$$

where c may depend on k. 

Proof. We write 

$$
\prod_ {n} E _ {k} (\frac {z}{a _ {n}}) = \prod_ {n \in S _ {1}} E _ {k} (\frac {z}{a _ {n}}) \prod_ {n \in S _ {2}} E _ {k} (\frac {z}{a _ {n}}),
$$

where 

$$
S _ {1} = \{n: | \frac {z}{a _ {n}} | \leq \frac {1}{2} \}, S _ {2} = \{n: | \frac {z}{a _ {n}} | > \frac {1}{2} \}.
$$

Consider $n \in S _ { 1 }$ . From Lemma A.1 we have $| w | \leq { \frac { 1 } { 2 } } \implies | E _ { k } ( w ) | \geq e ^ { - c | w | ^ { k + 1 } }$ . Thus for all $z ,$ 

$$
\bigg | \prod_ {n \in S _ {1}} E _ {k} (\frac {z}{a _ {n}}) \bigg | \geq \prod_ {n \in S _ {1}} e ^ {- c | \frac {z}{a _ {n}} | ^ {k + 1}} \geq e ^ {- c | z | ^ {k + 1} \sum_ {n \in S _ {1}} | a _ {n} | ^ {- (k + 1)}}.
$$

Now, 

$$
\begin{array}{l} \sum_ {n \in S _ {1}} | a _ {n} | ^ {- (k + 1)} = \sum_ {n \in S _ {1}} | a _ {n} | ^ {- s} | a _ {n} | ^ {s - (k + 1)} \\ \qquad \leq C | z | ^ {s - (k + 1)} \sum_ {n \in S _ {1}} | a _ {n} | ^ {- s} \quad (\text { definition   of   } S _ {1}) \\ \qquad \leq C ^ {\prime} | z | ^ {s - (k + 1)} \quad (\text { Theorem   6.10 }), \end{array}
$$

so that 

$$
\left| \prod_ {n \in S _ {1}} E _ {k} (\frac {z}{a _ {n}}) \right| \geq e ^ {- c | z | ^ {s}}.
$$

Now take $n \in S _ { 2 }$ . Recall from Lemma A.1 that $\begin{array} { r } { | w | > \frac { 1 } { 2 } \implies | E _ { k } ( w ) | \geq | 1 - w | e ^ { - c | w | ^ { k } } } \end{array}$ . Thus 

$$
\bigg | \prod_ {n \in S _ {2}} E _ {k} (\frac {z}{a _ {n}}) \bigg | \geq \prod_ {n \in S _ {2}} | 1 - \frac {z}{a _ {n}} | \prod_ {n \in S _ {2}} e ^ {- c | \frac {z}{a _ {n}} | ^ {k}}.
$$

Now for any z we have 

$$
\prod_ {n \in S _ {2}} e ^ {- c | \frac {z}{a _ {n}} | ^ {k}} \geq e ^ {- c | z | ^ {k} \sum_ {n \in S _ {2}} | a _ {n} | ^ {- k}},
$$

and 

$$
\begin{array}{l} \sum_ {n \in S _ {2}} | a _ {n} | ^ {- k} = \sum_ {n \in S _ {2}} | a _ {n} | ^ {- s} | a _ {n} | ^ {s - k} \\ \qquad \leq C | z | ^ {s - k} \sum_ {n \in S _ {2}} | a _ {n} | ^ {- s} \quad (\text { definition   of } S _ {2}) \\ \qquad \leq C ^ {\prime} | z | ^ {s - k} \quad (\text { Theorem   6.10 }), \end{array}
$$

so that 

$$
\prod_ {n \in S _ {2}} e ^ {- | \frac {z}{a _ {n}} | ^ {k}} \geq e ^ {- c | z | ^ {s}}.
$$

Finally we note that 

$$
z \in \mathbb {C} \backslash \bigcup_ {n} B _ {\frac {1}{| a _ {n} | ^ {k + 1}}} (a _ {n}) \implies | z - a _ {n} | \geq | a _ {n} | ^ {- (k + 1)} \quad \text { for   all } n,
$$

so 

$$
\begin{array}{l} \prod_ {n \in S _ {2}} | 1 - \frac {z}{a _ {n}} | \geq \prod_ {n \in S _ {2}} | \frac {a _ {n} - z}{a _ {n}} | \geq \prod_ {n \in S _ {2}} | a _ {n} | ^ {- (k + 2)} \\ \qquad \qquad \qquad \geq \prod_ {n \in S _ {2}} e ^ {- (k + 2) \log | a _ {n} |} \\ \qquad \qquad \qquad \geq e ^ {- (k + 2) \sum_ {n \in S _ {2}} \log | a _ {n} |} \\ \qquad \qquad \qquad \geq e ^ {- (k + 2) n _ {f} (2 | z |) \log (2 | z |)} \quad (\text { definition   of   } S _ {2}) \\ \qquad \qquad \qquad \geq e ^ {- (k + 2) c | z | ^ {s ^ {\prime}} \log (2 | z |)} \quad (\text { Theorem   6.10,   with   } s ^ {\prime} > \rho_ {f}) \\ \qquad \qquad \qquad \geq e ^ {- c ^ {\prime} | z | ^ {s}}, \end{array}
$$

where we choose $\rho _ { f } < s ^ { \prime } < s$ such that $| z | ^ { s ^ { \prime } } \log ( 2 | z ) | \leq C | z | ^ { s }$ 

This completes the proof of the lemma. 

 

Lemma A.3. With $\rho _ { f } , k , \{ a _ { n } \} , s$ as above, there exists a sequence $\{ r _ { j } \} \in ( 0 , \infty )$ and $c > 0$ such that $r _ { j } \to \infty$ and 

$$
\left| \prod_ {n = 1} ^ {\infty} E _ {k} (\frac {z}{a _ {n}}) \right| \geq e ^ {- c | z | ^ {s}} \quad \text {   for   all   } z \text {   such   that   } | z | = r _ {j}.
$$

Proof. As Theorem 6.10 implies $\begin{array} { r } { \sum _ { n } | a _ { n } | ^ { - ( k + 1 ) } < \infty . } \end{array}$ , we may find N such that 

$$
\sum_ {n \geq N} | a _ {n} | ^ {- (k + 1)} <   \frac {1}{1 0}. \quad (* *)
$$

We now claim that for all large integers $L ,$ 

$$
\exists r \in [ L, L + 1 ]: \partial B _ {r} (0) \cap \bigcup_ {n \geq N} B _ {\frac {1}{| a _ {n} | ^ {k + 1}}} (a _ {n}) = \emptyset .
$$

With this claim, the corollary follows from the previous lemma. 

Suppose the claim is false. Then we may find a large integer L such that 

$$
\forall   r \in [ L, L + 1 ]   \exists   z \in B _ {\frac {1}{| a _ {n} | ^ {k + 1}}} (a _ {n}) \quad \text { such   that } \quad n \geq N \quad \text { and } \quad | z | = r.
$$

But this implies that 

$$
[ L, L + 1 ] \subset \cup_ {n \geq N} [ | a _ {n} | - | a _ {n} | ^ {- (k + 1)}, | a _ {n} | + | a _ {n} | ^ {- (k + 1)},
$$

which implies 

$$
2 \sum_ {n \geq N} | a _ {n} | ^ {- (k + 1)} \geq 1,
$$

contradicting (∗∗). 

From Lemma A.3 we take the logarithm to deduce Lemma 6.16. 

