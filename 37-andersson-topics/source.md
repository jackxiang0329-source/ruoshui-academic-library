Mats Andersson 

## TOPICS IN COMPLEX ANALYSIS

# Universitext: Tracts in Mathematics

Editorial Board 

(North America): 

S. Axler 

F.W. Gehring 

P.R. Halmos 

Springer 

New York 

Berlin 

Heidelberg 

Barcelona 

Budapest 

Hong Kong 

London 

Milan 

Paris 

Santa Clara 

Singapore 

Tokyo 

## Universitext

Editors (North America): S. Axler, F.W. Gehring, and P.R. Halmo 

Aksoy/Khamsi: Nonstandard Methods in Fixed Point Theory Andersson: Topics in Complex Analysis Aupetit: A Primer on Spectral Theory BoossBleecker: Topology and Analysis Borkar: Probability Theory: An Advanced Course Carleson/Gamelin: Complex Dynamics Cecil: Lie Sphere Geometry: With Applications to Submanifolds Chae: Lebesgue Integration (2nd ed.) Charlap: Bieberbach Groups and Flat Manifolds Chern: Complex Manifolds Without Potential Theory Cohn: A Classical Invitation to Algebraic Numbers and Class Fields Curtis: Abstract Linear Algebra Curtis: Matrix Groups DiBenedetto: Degenerate Parabolic Equations Dimes: Singularities and Topology of Hypersurfaces Edwards: A Formal Background to Mathematics I alb Edwards- A Formal Background to Mathematics II alb Foulds: Graph Theory Application Fuhrmann: A Polynomial Approach to Linear Algebra Gardiner: A First Course in Group Theory G3rdinglrambour: Algebra for Computer Science Goldblatt: Orthogonality and Spacetime Geometry Gustafson/Rao: Numerical Range: The Field of Values of Linear Operators and Matrices Hahn: Quadratic Algebras, Clifford Algebras. and Arithmetic Witt Groups Holmgren: A First Course in Discrete Dynamical Systems Howe/ran: Non-Abelian Harmonic Analysis: Applications of .5L(2, R) Howes: Modern Analysis and Topology Humi/Miller: Second Course in Ordinary Differential Equations Hurwltz/Kritikos: Lectures on Number Theory Jennings: Modem Geometry with Applications Jones/Morris/Pearson: Abstract Algebra and Famous Impossibilitie Kannan/Krueger: Advanced Analysis Kelly/Matthews: The Non-Euclidean Hyperbolic Plane Kostrikin: Introduction to Algebra Luecking/Rubel: Complex Analysis: A Functional Analysis Approach MacLane/Moerdijk: Sheaves in Geometry and Logic Marcus: Number Fields McCarthy: Introduction to Arithmetical Functions Meyer: Essential Mathematics for Applied Fields Mines/Richman/Ruitenburg: A Course in Constructive Algebr Molse: Introductory Problems Course in Analysis and Topology Morris: Introduction to Game Theory Porter/Woods. Extensions and Absolutes of Hausdorff Space Ramsay/Richtmyer: Introduction to Hyperbolic Geometr Reisel: Elementary Theory of Metric Spaces Rickart: Natural Function Algebras 

Mats Andersson 

Topics in Complex Analysis 

Editorial Board (North America): 

<table><tr><td>S. Axler</td><td>F.W. Gehring</td><td>P.R. Halmos</td></tr><tr><td>Department of Mathematics</td><td>Department of Mathematics</td><td>Department of Mathematics</td></tr><tr><td>Michigan State University</td><td>University of Michigan Ann Arbor, MI 48109</td><td>Santa Clara University Santa Clara, CA 95053</td></tr><tr><td>East Lansing, MI 48824 USA</td><td>USA</td><td>USA</td></tr></table>

Mathematics Subject Classification (1991): 30-01, 30C20, 30C15, 32A35 

With 4 figures. 

Library of Congress Cataloging-in-Publication Data Andersson, Mats. Topics in complex analysis/Mats Andersson p. cm. - (Universitext) Includes bibliographical references and index. ISBN 0-387-94754-X (soft: alk. paper) 1. Functions of complex variables. 2. Mathematical analysis. 1. Title. QA331.7.A52 1996 515'.9-dc20 96-11793 

Printed on acid-free paper. 

© 1997 Springer-Verlag New York, Inc. 

All rights reserved. This work may not be translated or copied in whole or in part without the written permission of the publisher (Springer-Verlag New York, Inc., 175 Fifth Avenue, New York, NY 10010, USA), except for brief excerpts in connection with reviews or scholarly analysis. Use in connection with any form of information storage and retrieval, electronic adaptation, computer software, or by similar or dissimilar methodology now known or hereafter developed is forbidden. 

The use of general descriptive names, trade names, trademarks, etc., in this publication, even if the former are not especially identified, is not to be taken as a sign that such names, as understood by the Trade Marks and Merchandise Marks Act, may accord ingly be used freely by anyone. 

Production managed by Francine McNeill; manufacturing supervised by Jeffrey Taub. Photocomposed copy prepared from the authors AMS-TeX files. Printed and bound by Braun-Brumfield, Inc., Ann Arbor, MI. Printed in the United States of America. 

987654321 

ISBN 0-387.94754-X Springer-Verlag New York Berlin Heidelberg SPIN 10524446 

## Preface

This book is an outgrowth of lectures given on several occasions at Chalmers University of Technology and Goteborg University during the last ten years. As opposed to most introductory books on complex analysis, this one assumes that the reader has previous knowledge of basic real analysis. This makes it possible to follow a rather quick route through the most fundamental material on the subject in order to move ahead to reach some classical highlights (such as Fatou theorems and some Nevanlinna theory), as well as some more recent topics (for example, the corona theorem and the Hi-BMO duality) within the time frame of a one-semester course. Sections 3 and 4 in Chapter 2, Sections 5 and 6 in Chapter 3, Section 3 in Chapter 5, and Section 4 in Chapter 7 were not contained in my original lecture notes and therefore might be considered special topics. In addition, they are completely independent and can be omitted with no loss of continuity. 

The order of the topics in the exposition coincides to a large degree with historical developments. The first five chapters essentially deal with theory developed in the nineteenth century, whereas the remaining chapters contain material from the early twentieth century up to the 1980s. 

Choosing methods of presentation and proofs is a delicate task. My aim has been to point out connections with real analysis and harmonic analysis, while at the same time treating classical complex function theory. I also have tried to present some general tools that can be of use in other areas of analysis. Whereas these various aims sometimes can be incompatible, at times the scope of the book imposes some natural restrictions. For example, Runge's theorem is proved by the "Hahn-Banach method," partly because it is probably the simplest way to do so, but also because it is a technique that every student in analysis should become familiar with. However, a constructive proof is outlined as an exercise. Complex analysis is one of the origins of harmonic analysis, and several results in the latter subject have forerunners in complex analysis. Fatou's theorem in Chapter 6 is proved using standard harmonic analysis, in particular using the weak-type estimate for the Hardy-Littlewood maximal function. However, most standard tools from harmonic analysis are beyond the scope of this book, and therefore, the LP-boundedness of the Hilbert transform and the Hr-space theory, for instance, are treated with complex analytic methods. Carleson's inequality is proved by an elementary argument due to B. Berndtsson, rather than using the LP-estimate for the maximal function, and Carleson's interpolation theorem is proved using the beautiful and explicit construction of the interpolating function due to P. Jones from the 1980s. However, a proof based on the $\overline { { \partial } } _ { b } . \mathsf { e q u a t i o n }$ is indicated in an exercise. Necessary prerequisites for the reader are basic courses in integration theory and functional analysis. In the text, I sometimes refer to distribution theory, but this is merely for illustration and can be skipped over with no serious loss of understanding. The reader whose memory of an elementary (undergraduate) course in complex analysis is not so strong is advised to consult an appropriate text for supplementary reading. As usual, the exercises can be divided into two categories: those that merely test the reader's understanding of or shed light on definitions and theorems (these are sometimes interposed in the text) and those that ask the reader to apply the theory or to develop it further. I think that for optimal results a good deal of the time reserved for the study of this subject should be devoted to grappling with the exercises. The exercises follow the approximate order of topics in the corresponding chapters, and thus, the degree of difficulty can vary greatly. For some of the exercises, I have supplied hints and answers. At the end of each chapter, I have included references to the main results, usually to some more encyclopedic treatment of the subject in question, but sometimes to original papers. If references do not always appear, this is solely for the sake of expediency and does not imply any claim of originality on my part. My contribution consists mainly in the disposition and adaptation of some material and proofs, previously found only in papers or encyclopedic texts addressed to experts, into a form that hopefully will be accessible to students. Finally, I would like to take this opportunity to express my apprecia tion to all of the students and colleagues who have pointed out errors and obscurities in various earlier versions of the manuscript and made valuable suggestions for improvements. For their help with the final version, I would like to thank in particular Lars Alexandersson, Bo Berndtsson, Hasse Carlsson, Niklas Lindholm, and Jeffrey Steif. 

Goteborg, Sweden 

Mats Andersson 

## Contents

Preface
Preliminaries
§1. Notation .....
§2. Some Facts .....
1. Some Basic Properties of Analytic Functions
§1. Definition and Integral Representation .....
§2. Power Series Expansions and Residues .....
§3. Global Cauchy Theorems .....
2. Properties of Analytic Mappings
§1. Conformal Mappings .....
§2. The Riemann Sphere and Projective Space .....
§3. Univalent Functions .....
§4. Picard's Theorems .....
3. Analytic Approximation and Continuation
§1. Approximation with Rationals .....
§2. Mittag-Leffler's Theorem and the Inhomogeneous Cauchy-Riemann Equation .....
§3. Analytic Continuation .....
§4. Simply Connected Domains .....
§5. Analytic Functionals and the Fourier-Laplace Transform .....
§6. Mergelyan's Theorem .....
4. Harmonic and Subharmonic Functions
§1. Harmonic Functions .....
§2. Subharmonic Functions .....
5 2 5 12 18
28 28 33 35 38
46 46 48 51 53 55 58
67 67 71 

5. Zeros, Growth, and Value Distribution 82
§1. Weierstrass' Theorem 82
§2. Zeros and Growth 85
§3. Value Distribution of Entire Functions 88
6. Harmonic Functions and Fourier Series 97
§1. Boundary Values of Harmonic Functions 97
§2. Fourier Series 104
7. $H^p$ Spaces 112
§1. Factorization in $H^p$ Spaces 112
§2. Invariant Subspaces of $H^2$ 116
§3. Interpolation of $H^\infty$ 118
§4. Carleson Measures 121
8. Ideals and the Corona Theorem 130
§1. Ideals in $A(\Omega)$ 130
§2. The Corona Theorem 131
9. $H^1$ and BMO 141
§1. Bounded Mean Oscillation 141
§2. The Duality of $H^1$ and BMO 146
Bibliography 151
List of Symbols 153
Index 155 

# Preliminaries

## § 1. Notation

Throughout this book the letters 12 and K always will denote open and compact sets, respectively, in $\mathbb { R } ^ { 2 }$ 2, and $\omega$ will denote a bounded open set with (when necessary) piecewise $C ^ { 1 }$ boundary $\partial \omega ,$ which is always supposed to be positively oriented; i.e., one has w on the left-hand side when passing along $\scriptstyle \partial \omega$ . The notation $\omega \subset \joinrel \subset \Omega$ means that the closure of $\omega$ is a compact subset of $\Omega ,$ t, and $d ( K , E )$ denotes the distance between the sets $\kappa$ and $\pmb { { \cal E } } .$ Moreove $D ( \pmb { a } , \pmb { r } )$ ) is the open disk with center at a and radius $\boldsymbol { \mathsf { \pmb { r } } } _ { : }$ and U denotes the unit disk, i.e. $U = D ( \mathbf { 0 } , \mathbf { 1 } )$ ), and $\pmb { T }$ is its boundary $\partial U = \{ z ; \ | z | = 1 \}$ . The closure of a set $\pmb { { \cal E } } \in \mathbb { R } ^ { 2 }$ is denoted by $\scriptstyle { \overline { { \pmb { E } } } }$ and its interior is denoted by int $\pmb { \mathscr { E } }$ 

The space of k times (real) differentiable (complex valued) functions in $\pmb { \Omega }$ is denoted by $C ^ { k } ( \Omega )$ (however, we writ $C ( \Omega )$ rather than $C ^ { \boldsymbol { 0 } } ( \Omega ) )$ and $C ^ { \infty } ( \Omega ) = \cap C ^ { k } ( \Omega )$ ). Moreover, $C ^ { k } ( { \overline { { \Omega } } } )$ is the subspace of functions in $C ^ { k } ( \Omega )$ whose derivatives up to the kth order have continuous extensions to ${ \overline { { \Omega } } } _ { ; }$ , and $C _ { 0 } ^ { k } ( \Omega )$ ) is the subspace of functions i $C ^ { k } ( \Omega )$ ) that have compact support in Q. Lebesgue measure in $\mathbb { R } ^ { 2 }$ 2 is denoted by $\pmb { d } \lambda$ , whereas $\pmb { d \sigma }$ , denotes arc length along curves. We use the standard abbreviation a.e. for "almost every(where)." We also use u.c. for "uniformly on compact sets." If $f , \phi$ are functions, the ${ } ^ { \mathfrak { e } } f = { \mathcal { O } } ( \phi )$ when $x \to a ^ { \mathfrak { n } }$ means that $f / \phi$ is bounded in a neighborhood of a an ${ } ^ { \mathfrak { a } } f = \circ ( \phi )$ ) whe $x \to a ^ { \prime \prime }$ means tha $\pmb { f } / \phi  0$ when ${ \pmb x }  { \pmb a }$ . Sometimes we also use the notation $\begin{array} { r } { \pmb { f } \lesssim \pmb { g } . } \end{array}$ which means that $\pmb { f }$ is less than or equal to some constant time $\pmb { g }$ . Moreove $\pmb { f } \sim \pmb { g }$ stands for $\smash { f \lesssim g }$ and $\pmb { f } \gtrsim \pmb { g }$ 

We will use standard facts from basic courses in integration theory and functional analysis. Sometimes we also refer to distribution theory (mainly in remarks), but these comments are meant merely for illustration and always can be passed over with no loss of continuity. In the next section we have assembled some facts that will be used frequently in the text. In the first chapters we refer to them explicitly but later on often only implicitly. 

Almost all necessary background material can be found in [F] or [Rul], combined with a basic calculus book. For the facts in item B below see, e.g., [Ho], which also serves as a general reference on distribution theory. 

## §2. Some Facts

A. Some facts from calculus. If f is a map from S2 into $\mathbb { R } ^ { 2 }$ that is $C ^ { 1 }$ in a neighborhood of a, then 

$$
f (a + x) = f (a) + D f | _ {a} x + o (| x |) \quad \text { when } \quad x \to 0,
$$

for some linear map $x \mapsto D f \vert _ { a } x$ , i.e., f is differentiable at a. If f is considered as a complex valued function, then 

$$
D f | _ {a} x = x _ {1} \frac {\partial f}{\partial x _ {1}} \Big | _ {a} + x _ {2} \frac {\partial f}{\partial x _ {2}} \Big | _ {a}.
$$

Let $\gamma ( t ) = ( \gamma _ { 1 } ( t ) , \gamma _ { 2 } ( t ) ) , a \leq t \leq b$ be a piecewise $C ^ { 1 }$ parametrization of the curve r. If $P , Q$ are continuous functions on r, then 

$$
\int_ {\Gamma} P d x + Q d y = \int_ {a} ^ {b} \big (P (\gamma_ {1} (t), \gamma_ {2} (t)) \gamma_ {1} ^ {\prime} (t) + Q (\gamma_ {1} (t), \gamma_ {2} (t)) \gamma_ {2} ^ {\prime} (t) \big) d t,
$$

and this expression is independent of the choice of parametrization. Note that 

$$
\int_ {\Gamma} f d g = \int_ {a} ^ {b} f \circ \gamma \frac {d (g \circ \gamma)}{d t} d t
$$

if $f , g \in C ^ { 1 } ( \Omega )$ and $\Gamma \subset \Omega$ . In particular, for an exact form we have 

$$
\int_ {\Gamma} d g = g (\gamma (b)) - g (\gamma (a)).
$$

The arc length of the curve r is 

$$
| \Gamma | = \int_ {\Gamma} d \sigma = \int_ {a} ^ {b} | \gamma^ {\prime} (t) | ^ {2} d t = \int_ {a} ^ {b} \sqrt {(\gamma_ {1} ^ {\prime} (t)) ^ {2} + (\gamma_ {2} ^ {\prime} (t)) ^ {2}} d t
$$

and 

$$
\left| \int_ {\Gamma} P d x + Q d y \right| \leq \int_ {\Gamma} \sqrt {| P | ^ {2} + | Q | ^ {2}} d \sigma \leq | \Gamma | \sup _ {\Gamma} \sqrt {| P | ^ {2} + | Q | ^ {2}}.
$$

Green's formula (Stokes' theorem) states that if $P , Q \in C ^ { 1 } ( \varpi )$ , then 

$$
\int_ {\partial \omega} P d x + Q d y = \int_ {\omega} (Q _ {x} - P _ {y}) d \lambda ,
$$

Green's second identity holds, for instance, for $u,v\in C^2(\overline\omega)$ on a bounded region with piecewise smooth boundary:

$$
\int_ {\omega} (u \Delta v - v \Delta u) d \lambda = \int_ {\partial \omega} \left(u \frac {\partial v}{\partial \eta} - v \frac {\partial u}{\partial \eta}\right) d \sigma ,
$$

where $\partial / \partial \eta$ is the outward normal derivative, i.e., 1 $\begin{array} { r } { \partial u / \partial \eta = \sum \eta _ { j } ( \partial u / \partial x _ { j } ) } \end{array}$ if $\eta = ( \eta _ { 1 } , \eta _ { 2 } )$ h) is the outward normal to $\scriptstyle \partial \omega$ 

On some occasions we also refer to the inverse function theorem, see, e.g., [Ho]: If $f \colon \Omega \to  { \mathbb { R } } ^ { 2 }$ 2 i $C ^ { 1 }$ 1 and its derivauive $D f | _ { \alpha }$ at ${ \pmb a } \in \pmb { \Omega }$ is nonsingular, then locally f has a $C ^ { 1 }$ inverse g. 

B. Existence of test functions. There are "plenty" of functions in $C _ { \mathbf { 0 } } ^ { \infty } ( \Omega )$ , namely, 

(i) for any $\kappa \subset \Omega$ here is a $\phi \in C _ { 0 } ^ { \infty } ( \Omega )$ such that $\phi = 1$ in a neighborhood of Kan $0 \leq \phi \leq 1$ 

(ii) if $f \in L _ { \mathrm { l o c } } ^ { 1 } ( \Omega )$ nd f $\begin{array} { r } { \int _ { \Omega } \phi f d \lambda = 0 } \end{array}$ or all c $\phi \in C _ { \mathbf { 0 } } ^ { \infty } ( \Omega )$ ), then $\pmb { f } = \pmb { 0 } \ \mathbf { a . e } ,$ 

(iii) if f is continuous on $\kappa \subset \Omega$ and $\epsilon > 0$ there is a $\phi \in C _ { 0 } ^ { \infty } ( \Omega )$ such that S $\begin{array} { r } { \mathsf { 1 p } _ { K } \left| \phi - f \right| < \epsilon . } \end{array}$ 

(iv) if $\cup \Omega _ { \alpha } = \Omega ,$ then there is a smooth partition of unity subordinate to the open cove $\Omega _ { \alpha }$ , i.e., there are $\phi _ { k } \in C _ { 0 } ^ { \infty } ( \Omega _ { \alpha _ { k } } )$ such that $0 \leq \phi _ { k } \leq 1$ ， locally only a finite number of $\phi _ { k }$ are nonvanishing and $\begin{array} { r } { \sum _ { k } \phi _ { k } \equiv 1 \mathrm { i n } \Omega } \end{array}$ 

C. Integration theory. From integration theory we use the standard convergence theorems, such as Fatou's lemma, Lebesgue's theorem on dominated convergence, and the monotone convergence theorem. Moreover, we frequently use Jensen's and Holder's inequalities and Fubini's theorem, the duality of ${ \pmb L } ^ { \pmb { p } }$ and $L ^ { q }$ for $\pmb { p } < \infty$ and the one-to-one correspondence between the continuous linear functionals o $C ( K )$ and the space of finite complex Borel measures on $\kappa$ (usually just referred to as measures on $\kappa )$ . Furthermore, we need the Jordan decomposition of a real measure, the Lebesgue-Radon-Nikodym decomposition of a complex measure with respect to a positive measure (the Lebesgue measure in our case) and the weak type 1-1 estimate for the Hardy-Littlewood maximal function. 

In particular, we frequently will make use of "differentiation under the integral sign": Suppose that $x , \mu$ is a measure space and $\pmb { f } ( \pmb { x } , \pmb { t } )$ is a measurable function on $X \times I$ where I is an interval in R, which is continuously differentiable in t. Suppose further tha $\pmb { f } ( \pmb { x } , \pmb { t } )$ and $\pmb { f } ^ { \prime } ( \pmb { x } , \pmb { t } )$ are in $L ^ { 1 } ( \mu )$ for each fixed t so that 

$$
g (t) = \int f (x, t) d \mu (x) \quad \text { and } \quad h (t) = \int f ^ {\prime} (x, t) d \mu (x)
$$

are well-defined. One may ask wheth $g ^ { \prime } ( t ) = h ( t )$ ). Suppose that there is a $\psi \in L ^ { 1 } ( \mu )$ such that 

$$
\left| f ^ {\prime} (x, t) \right| \leq \psi (x).
$$

Then $h ( t )$ is continuous by the dominated convergence theorem. Moreover, 

$$
\iint_ {X \times I} | f ^ {\prime} (x, t) | d \mu (x) d t <   \infty ,
$$

so we can use Fubini'ss theorem: 

$$
\int_ {a} ^ {b} h (t) d t = \int_ {a} ^ {b} \left(\int f ^ {\prime} (x, t) d \mu (x)\right) d t = \int \left(\int_ {a} ^ {b} f ^ {\prime} (x, t) d t\right) d \mu (x)
$$

and hence 

$$
\int_ {a} ^ {b} h (t) d t = \int (f (x, b) - f (x, a)) d \mu (x) = g (b) - g (a)
$$

for all $a , b \in I$ . Since h is continuous, $\pmb { g } ^ { \prime } = \pmb { h }$ 

D. Functional analysis. We will use basic results such as orthogonal decomposition and Parseval's equality in Hilbert spaces, the Hahn-Banach theorem, the Banach-Steinhaus theorem, and the open mapping theorem in Banach spaces. Moreover, on some occasions we require Arzela--Ascoli's theorem on locally equicontinuous subsets of $C ( \Omega )$ and Tietze's extension theorem. 

We also refer to the Fourier transform, Plancherel's formula, and the inversion formula; see, e.g., Ch. 9 in [Rull. 

# Some Basic Properties of Analytic Functions

§1. Definition and Integral Representation 

We identify C with $\mathbb { R } ^ { 2 }$ by identifying the complex numbe $z = x + i y$ with the point $( \pmb { x } , \pmb { y } ) \in \mathbb { R } ^ { 2 }$ 2. Observe that a (complex-valued) differential form $P d x + Q d y$ always can be written in the form $f d z + g d { \bar { z } }$ , wher $d z = d x + i d y$ and $d { \bar { z } } = d x - i d y$ (tak $f = ( P { - } i Q ) / 2$ and $\pmb { g } = ( \pmb { P } { + } i \pmb { Q } ) / 2 )$ This motivates us to introduce the differential operators 

$$
\frac {\partial}{\partial z} = \frac {1}{2} \left(\frac {\partial}{\partial x} - i \frac {\partial}{\partial y}\right) \quad \text { and } \quad \frac {\partial}{\partial \bar {z}} = \frac {1}{2} \left(\frac {\partial}{\partial x} + i \frac {\partial}{\partial y}\right)
$$

so that 

$$
d f = \frac {\partial f}{\partial x} d x + \frac {\partial f}{\partial y} d y = \frac {\partial f}{\partial z} d z + \frac {\partial f}{\partial \bar {z}} d \bar {z}.\tag{1.1}
$$

Note tha $\Delta = { \partial ^ { 2 } } / { \partial x ^ { 2 } } + { \partial ^ { 2 } } / { \partial y ^ { 2 } } = 4 { \partial ^ { 2 } } / { \partial z \partial \bar { z } }$ 

1.1 Proposition. If f is differentiable at the point $\pmb { \alpha } ,$ then the limit 

$$
\lim _ {z \rightarrow 0} \frac {f (a + z) - f (a)}{z}\tag{1.2}
$$

exists if and onl $i f ~ ( \partial f / \partial { \bar { z } } ) | _ { \alpha } ~ = ~ 0 ;$ and in that case, the limit equals $( \partial f / \partial z ) | _ { a }$ 

The limit (if it exists) is denoted b $f ^ { \prime } ( a )$ 

Proof. The differentiability of $\pmb { f }$ is equivalent to 

$$
f (a + z) - f (a) = z \frac {\partial f}{\partial z} \Big | _ {a} + \bar {z} \frac {\partial f}{\partial \bar {z}} \Big | _ {a} + o (| z |).
$$

Thus, (1.2) exists if and only if 

$$
\lim _ {z \to 0} \left. \frac {\bar {z}}{z} \frac {\partial f}{\partial \bar {z}} \right| _ {a}
$$

exists, and this holds if and only $( \partial f / \partial { \bar { z } } ) | _ { \alpha } = 0 .$ . The last statement follows immediately. 0 

Notice that i $f = u + i v$ where u and v are real, then the Cauchy-Riemann equatio $\partial f / \partial { \bar { z } } = 0$ s equivalent to 

$$
\left\{ \begin{array}{l} u _ {x} = v _ {y} \\ u _ {y} = - v _ {x} \end{array} \right.\tag{1.3}
$$

(identify the real and imaginary parts in the equation $( \partial / \partial x + i \partial / \partial y ) ( u +$ $i v ) = 0 )$ . 

Definition. A function $f \in C ^ { 1 } ( \Omega )$ s analytic (or holomorphic) in S2 if $\partial f / \partial { \boldsymbol { \bar { z } } } = 0$ in I. The set of analytic functions is denoted by $\pmb { A } ( \Omega )$ 

In view of Proposition 1.1 $f \in C ^ { 1 } ( \Omega )$ s analytic in S if and only if (1.2) exists for all ${ \pmb a } \in \Omega$ , but we even have 

1.2 Goursat's Theorem. If f is any (complex valued) function in 11 such that (1.2) exists for all ${ \pmb a } \in \Omega$ 2, then $\pmb { f }$ is $C ^ { 1 }$ and hence analytic. 

The proof appears later on! In most cases, it is advantageous to write the Cauchy-Riemann equation in the complex form $\partial f / \partial { \bar { z } } = 0$ 0, rather than as (1.3). For instance, clearly the product rules 

$$
\frac {\partial}{\partial z} (f g) = \frac {\partial f}{\partial z} g + f \frac {\partial g}{\partial z} \quad \text { and } \quad \frac {\partial}{\partial \bar {z}} (f g) = \frac {\partial f}{\partial \bar {z}} g + f \frac {\partial g}{\partial \bar {z}}
$$

hold; thus, if $f , g \in A ( \Omega )$ , one immediately finds tha $f _ { \pmb { \mathscr { g } } } \in \ A ( \Omega )$ and $( f g ) ^ { \prime } = f ^ { \prime } g + f g ^ { \prime }$ '. Suppose that $h ( t )$ is $C ^ { 1 }$ on an interval $I \subset \mathbb { R }$ and that f is $C ^ { 1 }$ in a neighborhood of the image of h in C. Then by (1.1), 

$$
\frac {d (f \circ h)}{d t} d t = d (f \circ h) = \frac {\partial f}{\partial z} d h + \frac {\partial f}{\partial \bar {z}} d \bar {h} = \frac {\partial f}{\partial z} \frac {d h}{d t} d t + \frac {\partial f}{\partial \bar {z}} \frac {d \bar {h}}{d t} d t,
$$

and therefore we have the chain rule 

$$
\frac {d f \circ h}{d t} = \frac {\partial f}{\partial z} \frac {d h}{d t} + \frac {\partial f}{\partial \bar {z}} \frac {d \bar {h}}{d t}.
$$

In the same way, if $h ( \zeta )$ ) is $C ^ { 1 }$ in some domain in $\mathbb { C }$ , then 

$$
\frac {\partial f \circ h}{\partial \tau} = \frac {\partial f}{\partial z} \frac {\partial h}{\partial \tau} + \frac {\partial f}{\partial \bar {z}} \frac {\partial \bar {h}}{\partial \tau} \quad \text { and } \quad \frac {\partial f \circ h}{\partial \bar {\tau}} = \frac {\partial f}{\partial z} \frac {\partial h}{\partial \bar {\tau}} + \frac {\partial f}{\partial \bar {z}} \frac {\partial \bar {h}}{\partial \bar {\tau}}.
$$

Thus, if $\scriptstyle f , g$ are analytic, then $f \circ g$ is analytic an $( f \circ g ) ^ { \prime } = f ^ { \prime } ( g ) g ^ { \prime }$ 

1.3 Example. If $f \in A ( \Omega )$ and $\pmb { f } ^ { \prime } ( z ) = \mathbf { 0 }$ for all $z \in \Omega$ , then $\pmb { d } \pmb { f } = \mathbf { 0 }$ and hence f is locally constant. Suppose now tha $f \in A ( \{ \rho < | z | < R \} )$ and that $f ( z ) = f ( r e ^ { i \theta } )$ only depends on 0. Then by the chain rule 

$$
0 = \frac {\partial f}{\partial r} = \frac {\partial f}{\partial z} \frac {\partial z}{\partial r} + \frac {\partial f}{\partial \bar {z}} \frac {\partial \bar {z}}{\partial r} = e ^ {i \theta} \frac {\partial f}{\partial z} = e ^ {i \theta} f ^ {\prime},
$$

andand therefore f is constant. The same conclusion holds if f is independent of 0. 

Here are some other simple consequences of the product rule and the chain rule (and the definition). 

(a) If $f , g \in A ( \Omega )$ and $\alpha , \beta \in \mathbb { C }$ , then $f _ { \pmb { g } } \in \pmb { A } ( \Omega )$ and $\alpha f + \beta g \in A ( \Omega )$ 

(b) $z \mapsto z ^ { m }$ m being a natural number, is analytic in C. 

(c) $\textbf { I f } \textbf { \em f } \in \textbf { \em A } ( \Omega )$ , then $1 / f \ \in \ A ( \Omega \setminus \{ f \ = \ 0 \} )$ . (First show tha $_ { 1 / z } \in$ $A ( \mathbb { C } \setminus \left\{ 0 \right\} ) : )$ 

(d) $z \mapsto e ^ { z } = _ { \mathsf { d e f } } e ^ { x } ( \cos y + i \sin y )$ is analytic in C. 

(e) $( \partial / \partial z ) z ^ { m } = m z ^ { m - 1 } , \quad ( \partial / \partial z ) e ^ { z } = e ^ { z } , \quad ( \partial / \partial z ) ( 1 / f ) = - f ^ { \prime } / f ^ { 2 } .$ 

Exercise 1. Show that 

(a) $\overline { { { \partial f } / { \partial z } } } = { \partial \tilde { f } } / { \partial z } .$ 

(b) if $f \in A ( \Omega )$ , then $z \mapsto { \overline { { f ( { \bar { z } } ) } } }$ is analytic i $\{ z ; ~ \bar { z } \in \Omega \}$ 

(c) if $f \in A ( \Omega )$ and f is real, then f is (locally) constant. 

(d) if $f \in A ( \Omega )$ and If I is constant, then f is (locally) constant. 

If the curve I is given b $r ( t ) = r _ { 1 } ( t ) + i r _ { 2 } ( t ) , a \leq t \leq b$ , then, see A in the preliminaries, 

$$
\int_ {\Gamma} f d z + g d \bar {z} = \int_ {a} ^ {b} (f (r (t)) r ^ {\prime} (t) + g (r (t)) \overline {{{{r ^ {\prime} (t)}}}}) d t,
$$

where of cours $r ^ { \prime } ( t ) = r _ { 1 } ^ { \prime } ( t ) + i r _ { 2 } ^ { \prime } ( t )$ Moreover, 

$$
\left| \int_ {\Gamma} f d z \right| = \left| \int_ {a} ^ {b} f (r (t)) r ^ {\prime} (t) d t \right| \leq \int_ {a} ^ {b} | f (r (t)) | | r ^ {\prime} (t) | d t = \int_ {\Gamma} | f | d \sigma
$$

so that $( | d z | = d \sigma )$ 

$$
\left| \int_ {\Gamma} f d z \right| \leq \int_ {\Gamma} | f | | d z | \leq | \Gamma | \sup _ {\Gamma} | f |.\tag{1.4}
$$

## 1.4 Proposition $I f F \in A ( \Omega )$ ) an $f = F ^ { \prime }$ , then

$$
\int_ {\Gamma} f d z = F (r (b)) - F (r (a)).
$$

In particular $\textstyle \int _ { \Gamma } f d z = 0$ if I' is closed. 

Proof. $f d z = ( \partial F / \partial z ) d z = ( \partial F / \partial z ) d z + ( \partial F / \partial \bar { z } ) d \bar { z } = d F \bar { z }$ therefore, f dz is an exact form and thus the proposition follows, cf. item A in the preliminaries. □ 

In complex notation Green's formula` becomes (check!) 

$$
\int_ {\partial \omega} f d z + g d \bar {z} = 2 i \int_ {\omega} \left(\frac {\partial f}{\partial \bar {z}} - \frac {\partial g}{\partial z}\right) d \lambda (z), \quad f, g \in C ^ {1} (\overline {{\omega}}).\tag{1.5}
$$

From th is we immediately get 

1.5 Cauchy's Integral Theorem. If f $f \in A ( \omega ) \cap C ^ { 1 } ( \overline { { \omega } } )$ , then 

$$
\int_ {\partial \omega} f d z = 0.
$$

The next theorem in particular tells us that the values of an analytic function in the interior of a domain are determined by its values on the boundary. 

1.6 Cauchy's Formula. $I f ~ f \in C ^ { 1 } ( \overline { { \omega } } )$ and $z \in \omega$ , then 

$$
f (z) = \frac {1}{2 \pi i} \int_ {\partial \omega} \frac {f (\zeta) d \zeta}{\zeta - z} - \frac {1}{\pi} \int_ {\omega} \frac {\partial f}{\partial \bar {\zeta}} (\zeta) \frac {d \lambda (\zeta)}{\zeta - z}.
$$

In particular, $i f f \in A ( \omega ) \cap C ^ { 1 } ( \overline { { \omega } } )$ ), then 

$$
f (z) = \frac {1}{2 \pi i} \int_ {\partial \omega} \frac {f (\zeta) d \zeta}{\zeta - z}.
$$

Proof. Take $z \in \omega$ For a so small that $\{ \zeta ; | \zeta - z | < \epsilon \} \subset \omega .$ (1.5) (with f replaced b $f ( \zeta ) / ( \zeta - z ) )$ gives that 

$$
2 i \int_ {\omega \backslash \{| \zeta - z | <   \epsilon \}} \frac {\partial f}{\partial \bar {\zeta}} \frac {d \lambda (\zeta)}{\zeta - z} = \int_ {\partial \omega} \frac {f d \zeta}{\zeta - z} - \int_ {| \zeta - z | = \epsilon} \frac {f d \zeta}{\zeta - z},\tag{1.6}
$$

sinc $\zeta \to 1 / ( \zeta - z )$ analytic in $\omega \setminus \{ | \zeta - z | < \epsilon | \}$ By (1.5) again, we get 

$$
\begin{array}{l} \int_ {| \zeta - z | = \epsilon} \frac {f d \zeta}{\zeta - z} = \frac {1}{\epsilon^ {2}} \int_ {| \zeta - z | = \epsilon} (\bar {\zeta} - \bar {z}) f d \zeta \\ = \frac {2 i}{\epsilon^ {2}} \int_ {| \zeta - z | <   \epsilon} \left(f (\zeta) + (\bar {\zeta} - \bar {z}) \frac {\partial f}{\partial \bar {\zeta}}\right) d \lambda (\zeta) \\ = \frac {2 \pi i}{\pi \epsilon^ {2}} \int_ {| \zeta - z | <   \epsilon} (f (z) + \mathcal {O} (| \zeta - z |)) d \lambda (\zeta) = 2 \pi i f (z) + \mathcal {O} (\epsilon). \end{array}
$$

Since $\zeta \to ( \zeta - z ) ^ { - 1 }$ s locally integrable, the theorem follows from (1.6) when a tends to zero. O 

1.7 Some Simple but Important Consequences. 

(a) By Proposition 1.4 and Cauchy's formula (wit $f \equiv 1 )$ , we get 

$$
\int_ {| \zeta | = \epsilon} \zeta^ {- n} d \zeta = \left\{ \begin{array}{l l} 2 \pi i & \text { if } \quad n = 1 \\ 0 & \text { if } \quad n \neq 1. \end{array} \right.
$$

(b) If the curve r starts at a and ends up at b, then, by Proposition 1.4, 

$$
\int_ {\Gamma} d \zeta = [ \zeta ] _ {a} ^ {b} = b - a.
$$

(c) If $\phi \in C _ { 0 } ^ { 1 } ( \mathbb { C } )$ , then (by Cauchy's formula) 

$$
\phi (z) = - \frac {1}{\pi} \int \frac {(\partial \phi / \partial \bar {\zeta}) (\zeta) d \lambda (\zeta)}{\zeta - z} = \frac {\partial}{\partial \bar {z}} \left(- \frac {1}{\pi} \int \frac {\phi (\zeta) d \lambda (\zeta)}{\zeta - z}\right),\tag{1.7}
$$

where the second equality is obtained by making the linear change of variables $\zeta \mapsto \zeta + z$ z in the last integral and differentiating under the integral sign. Hence $( \partial / \partial \bar { \zeta } ) 1 / \pi \zeta = \delta _ { 0 }$ (the Dirac measure) in the distribution sense; this is equivalent to $\Delta \log | \zeta | ^ { 2 } = 4 \pi \delta _ { 0 }$ o since $( \partial / \partial \zeta )$ log $| \zeta | ^ { 2 } = 1 / \zeta$ (even in the distribution sense). 

(d) From Cauchy's formula it follows that analytic functions have the mean value property: 

$$
f (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z + r e ^ {i t}) d t.
$$

To see this, one simply makes the substitutio $\zeta = z + r e ^ { i t } , 0 \leq t < 2 \pi$ (so that $d \zeta = i r e ^ { i t } d t = i ( \zeta - z ) d t )$ in the formula 

$$
f (z) = \frac {1}{2 \pi i} \int_ {| \zeta - z | = r} \frac {f (\zeta) d \zeta}{\zeta - z}.
$$

<sub>(e)</sub> If f is analytic and we differentate under the integral sign in Cauchy's formula, we find that f is $C ^ { \infty } , f ^ { ( m ) }$ is analytic, and 

$$
f ^ {(m)} (z) = \frac {m !}{2 \pi i} \int_ {\partial \omega} \frac {f (\zeta) d \zeta}{(\zeta - z) ^ {m + 1}}, \quad m = 0, 1, 2, \dots .\tag{1.8}
$$

Thus in particular we have that $A ( \Omega ) \subset C ^ { \infty } ( \Omega )$ for any Q. 

1.8 Proposition. I $I f K \subset \omega \subset \joinrel \subset \Omega$ hen there are constants C $C _ { m } = C _ { m , \omega , K }$ such that for all $f \in A ( \Omega )$ 

$$
\sup _ {K} | f ^ {(m)} | \leq C _ {m} \| f \| _ {L ^ {1} (\omega)}.
$$

Proof. Take $\phi \in C _ { 0 } ^ { \infty } ( \omega ) , 0 \leq \phi \leq 1$ such that $\phi \equiv 1$ n a neighborhood of K. Let $\delta = d ( K , \{ z \in \omega ; \ \phi ( z ) \neq 1 \} )$ ). Since $f \phi \in C _ { 0 } ^ { \infty } ( \mathbf { C } )$ , we get by (1.7) 

$$
f (z) = (f \phi) (z) = - \frac {1}{\pi} \int \frac {\partial \phi}{\partial \bar {\zeta}} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}, \quad z \in K.\tag{1.9}
$$

Notice that the integration in this integral is performed only over the strip $\{ \zeta ; ~ 0 < \phi < 1 \} \subset \subset \omega \setminus K$ Hence for z in a neighborhood of K we can differentiate the integral and obtain 

$$
f ^ {(m)} (z) = - \frac {m !}{\pi} \int \frac {\partial \phi}{\partial \bar {\zeta}} \frac {f (\zeta) d \lambda (\zeta)}{(\zeta - z) ^ {m + 1}}, \quad z \in K.
$$

In this integral, $| \zeta - z | \geq \delta$ , and therefore we get the estimate 

$$
\sup _ {K} | f ^ {(m)} | \leq \frac {m !}{\pi \delta^ {m + 1}} \sup \left| \frac {\partial \phi}{\partial \bar {\zeta}} \right| \int_ {\omega} | f (\zeta) | d \lambda (\zeta).
$$

The formula (1.9) is a variant of Cauchy's formula where the curve is replaced by a strip. The usual Cauchy formula cannot be used in the preceding proof (since we wan $L ^ { 1 } { \mathrm { - e s t i m a t e s } } )$ ), nor in the next one (since it deals with functions only defined a.e.). However, even in some other situations it is more convenient to use (1.9) rather than the usual Cauchy formula, as will be apparent in what follows. 

1.9 Proposition (Weyl's Lemma). Suppose that f $f \in L _ { \mathrm { l o c } } ^ { 1 } ( \Omega )$ and $\partial f / \partial { \bar { z } } = 0$ weakly, i.e., 

$$
\int f \partial \phi / \partial \bar {z} = 0, \quad \phi \in C _ {0} ^ {\infty} (\Omega).\tag{1.10}
$$

Then there is a $g \in A ( \Omega )$ such tha $f = g \ a . e .$ 

Thus, in particular, if $f \in C ^ { 0 } ( \Omega )$ and (1.10) holds, the $\pmb { f }$ is analytic. An analogous result is also true (with essentially the same proof) for $f \in \mathcal { D } ^ { \prime } ( \Omega )$ (the space of distributions on 11). Clearly, any $f \in A ( \Omega )$ satisfies (1.10). 

Proof. Take $\omega \subset \joinrel \subset \Omega$ nd 0 $\phi \in C _ { 0 } ^ { \infty } ( \Omega )$ such that $\phi \equiv 1$ in a neighborhood of $\overline { { \omega } } .$ , and let 

$$
g (z) = - \frac {1}{\pi} \int \frac {(\partial \phi / \partial \bar {\zeta}) f (\zeta)}{\zeta - z} d \lambda (\zeta), \quad z \in \omega .
$$

If $\pmb { f }$ is analytic, then (1.9) says that $\textbf { \em g } = \textbf { \em f }$ n w $\omega ;$ e are going .to show that (1.10) actually implies that $\pmb { f } = \pmb { g } \ \mathbf { a . e } .$ in $\omega .$ Since $\pmb { g } ( \pmb { z } )$ is analytic in $\omega$ and $\omega \subset \joinrel \subset \Omega$ is arbitrary, our proof is then complete. To do this, take $\psi \in C _ { 0 } ^ { \infty } ( \omega )$ w). By Fubini's theorem 

$$
\begin{array}{l} \int g (z) \psi (z) = - \int_ {\zeta} \frac {\partial \phi}{\partial \bar {\zeta}} (\zeta) \left(- \frac {1}{\pi} \int_ {z} \frac {\psi (z)}{z - \zeta}\right) f (\zeta) \\ = - \int_ {\zeta} \frac {\partial}{\partial \bar {\zeta}} \left(\phi (\zeta) \left(- \frac {1}{\pi} \int_ {z} \frac {\psi (z)}{z - \zeta}\right)\right) f (\zeta) + \int_ {\zeta} \phi \frac {\partial}{\partial \bar {\zeta}} \left(- \frac {1}{\pi} \int_ {z} \frac {\psi (z)}{z - \zeta}\right) f (\zeta). \end{array}
$$

The first of these integrals vanishes by the assumption on $\pmb { f } ,$ z, since 

$$
\phi \left(- \frac {1}{\pi} \int_ {z} \frac {\psi (z)}{z - \zeta}\right)
$$

is in $C _ { 0 } ^ { \infty } ( \Omega ) \ ( \mathbf { w } \mathbf { h y } ? )$ ). According to (1.7), the second integral is 

$$
= \int \phi (\zeta) \psi (\zeta) f (\zeta) = \int \psi (\zeta) f (\zeta)
$$

since sup $\psi \subset \{ \phi = 1 \}$ , and thus we have showed tha $\textstyle \int g \psi = \int f \psi$ for all $\psi \in C _ { 0 } ^ { \infty } ( \omega )$ ). This implies tha $\pmb { f } = \pmb { g } \ \mathbf { a . e } .$ in $\omega .$ □ 

We say tha $f _ { j } \to f { \mathrm { ~ u . c } }$ (uniformly on compact sets) if for each $\kappa \subset \Omega$ $f _ { j }  f$ niformly on K. 

1.10 Proposition. Suppose that $f _ { j } \in A ( \Omega )$ 

a) If $f _ { j } \to f$ u.c., then $f \in A ( \Omega )$ and $f _ { i } ^ { ( m ) } \to f ^ { ( m ) } \ u . c ,$ for each in. 

b) If $f _ { j } \to f$ in $L _ { \mathrm { l o c } } ^ { 1 } ( \Omega )$ , then there is a $g \in A ( \Omega )$ such tha $\pmb { f } = \pmb { g } \ \mathbf { a . e } .$ . and $f _ { j } ^ { ( r n ) }  g ^ { ( m ) }$ . C. for each m. 

Proof. The hypothesis in (a) implies the one in (b). To prove (b), observe that f satisfies (1.10) and therefore $\mathbf { \omega } _ { f } = \mathbf { \omega } _ { g } { \mathrm { ~ a . e ~ } }$ for some $g \in A ( \Omega )$ . Then apply Proposition 1.8 t $f _ { j } - g$ □ 

One also can easily verify Proposition 1.10 directly from Proposition 1.8 by locally representing $f _ { k }$ by formula (1.9) and taking limits. 

1.11 Morera's Theorem. $I f \in C ( \Omega )$ nd f $\begin{array} { r } { \int _ { \partial \Delta } f d z = 0 } \end{array}$ or all triangles $\Delta \subset \Omega$ , then $f \in A ( \Omega )$ 

Proof. Since analyticity is a local property, we may assume that $\pmb { \Omega }$ is convex. Fix a poin $\pmb { a } \in \Omega$ 1 and le $\begin{array} { r } { F ( z ) = \int _ { [ a , z ] } f ( \zeta ) d \zeta } \end{array}$ where $[ a , z ]$ is the straight line from a to z. By assumption, $\begin{array} { r } { \int _ { [ a , z ] } + \int _ { [ z , z + w ] } = \int _ { [ a , z + w ] } \ d z } \end{array}$ , giving 

$$
F (z + w) - F (z) = w f (z) + \int_ {[ z, z + w ]} \left(f (\zeta) - f (z)\right) d \zeta = w f (z) + o (| w |)
$$

by 1.7 (b) and (1.4). Thus, $\pmb { F }$ is differentiable i $z , \partial F / \partial z = f ( z )$ , and$\partial { \cal F } / \partial \bar { z } = 0 ;$ therefore, $\pmb { F }$ s in $C ^ { 1 } ( \Omega )$ nd hence analytic. Therefore, cf.$1 . 7 \ ( \mathrm { e } ) , f = F ^ { \prime }$ is analytic. 口

Proof of Goursat's Theorem. Assume that 0 is convex, take an arbitrary closed triangle $\scriptstyle \Delta _ { 0 }$ o in S2, and l $\begin{array} { r } { I = \int _ { \partial \Delta _ { 0 } } f d z } \end{array}$ Divide the triangle into four new triangles $\Delta ^ { j }$ by inscribing a trianile in $\scriptstyle \Delta _ { 0 }$ with corners at the midpoints of the edges of $\scriptstyle \Delta _ { 0 }$ 0. Then $\begin{array} { r } { I = \sum _ { 1 } ^ { 4 } \int _ { \partial \Delta ^ { j } } f \dot { d z } } \end{array}$ which implies that $\begin{array} { r } { \vert \int _ { \vartheta \Delta ^ { j } } f d z \vert \ge \frac { 1 } { 4 } I } \end{array}$ for some $\Delta ^ { j }$ j. Denote it by $\pmb { \Delta } _ { 1 }$ By repeating this procedure we get a sequence $\Delta _ { k }$ k such that $\Delta _ { k } \supset \Delta _ { k + 1 }$ and 

$$
\left| \int_ {\partial \Delta_ {k}} f d z \right| \geq 4 ^ {- k} I.\tag{1.11}
$$

$$
\left| f (z) - f (a) - (z - a) f ^ {\prime} (a) \right| <   \epsilon | z - a |
$$

Choose a poin $\pmb { \alpha } \in \cap \Delta _ { k }$ . Given $\epsilon > 0$ there is a $\delta > 0$ such that 

$\mathrm { i f ~ } | z - a | < \delta$ a Taken so large that $\Delta _ { n } \subset \{ | z - a | < \delta \}$ . Then 

$$
\begin{array}{r l} \left| \int_ {\partial \Delta_ {n}} f d z \right| & = \left| \int_ {\partial \Delta_ {n}} (f (z) - f (a) - (z - a) f ^ {\prime} (a)) d z \right| \\ & \leq \epsilon \int_ {\partial \Delta_ {n}} | z - a | | d z | \leq \epsilon | \partial \Delta_ {n} | ^ {2} = \epsilon 4 ^ {- n} | \partial \Delta_ {0} | ^ {2}, \end{array}
$$

which together with (1.11) implies tha $I \leq \epsilon | \partial \Delta _ { 0 } | ^ { 2 }$ 2. Thus ${ \pmb I } = { \bf 0 }$ and the desired conclusion follows from Morera's theorem. □ 

1.12 The Maximum (Modulus) Principle. If Il is connected $\textbf { \textit { f } } \in$ $\pmb { A } ( \pmb { \Omega } )$ , and $| f ( a ) | = \operatorname { s u p } _ { \Omega } | f |$ I for som ${ \pmb a } \in \pmb { \Omega } ;$ I, the $\pmb { f }$ is constant. 

Proof. From the mean value property, cf. 1.7 (d), we get 

$$
| f (a) | \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (a + r e ^ {i t}) | d t \leq M = \sup _ {\Omega} | f |,
$$

with equality in the last inequality if and only i $| f | = M$ on the circle $| \zeta - \alpha | = r$ . Hence, ${ \mathrm { i f ~ } } | f ( a ) | = M { \mathrm { , ~ t h e n ~ } } | f | \equiv M$ in a neighborhood of ${ \pmb a } .$ Therefore, the set $A = \{ z \in \Omega ; | f ( z ) | = M \}$ is open and closed in 0. Since $A \neq \emptyset , A = \Omega$ and therefore $| f |$ I, and hence $\pmb { f } .$ is constant. □ 

One can replace this closed-open argument, and others in what follows, by a more conceptual "chain of circles" argument. 

By the uniqueness theorem (Theorem 2.6 below) it follows tha $\pmb { f }$ is constant as long as $\vert f \vert$ has a local maximum. 

1.13 Corollary. $I f f \in C ( { \overline { { \Omega } } } ) \cap A ( \Omega )$ d S $\overline { { \Omega } }$ s compact, then $\mathbf { s u p } _ { \Omega } | f | =$ $\operatorname { s u p } _ { \pmb { \partial \Omega } } | f |$ 

Proof. Take a point $a \in \overline { { \Omega } }$ uch that ( $| f ( a ) | = \operatorname { s u p } _ { \Omega } | f | .$ If $a \in \partial \Omega$ 1, theconclusion is obvious. Otherwise, by the maximum principle, $\pmb { f }$ must beconstant in the component of Ii that contains a, but then the supremumalso is attained on the boundary. 口

Thus, $| f |$ always attains its supremum on the boundary if $\pmb { \Omega }$ is bounded. For unbounded domains this is not true in general. Consider, e.g., $f ( z ) =$ $\exp ( - i z )$ in the upper half-plane. The reader might hope for a bounded counterexample, but that is not possible, cf. Exercise 41. 

## §2. Power Series Expansions and Residues

For the local study of analytic functions, power series expansions are an important tool, which we are now going to exploit. Suppose that $\mathbf { c } _ { n } \in \mathbb { C }$ and $| c _ { n } | ^ { \frac { 1 } { n } } = 1 / R$ , where $0 < R \leq \infty$ . Then the power series 

$$
f (z) = \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n}\tag{2.1}
$$

converges uniformly in each domai $D ( 0 , r )$ (the disk with center 0 and radius r), $r < R$ and diverges if $| z | > R$ (exercise!). 

2.1 Proposition. Suppose that f is given by (2.1). Then f is analytic in $\begin{array} { r } { D ( 0 , R ) , f ^ { \prime } ( z ) = \sum _ { n = 1 } ^ { \infty } n c _ { n } z ^ { n - 1 } } \end{array}$ in ${ \cal D } ( 0 , R )$ , and 

$$
n! c _ {n} = f ^ {(n)} (0) = \frac {n !}{2 \pi i} \int_ {| \zeta | = r} \frac {f (\zeta) d \zeta}{\zeta^ {n + 1}}, \quad r <   R.\tag{2.2}
$$

Conversely, i $f \in A ( D ( 0 , R ) )$ and $c _ { n }$ are given by (2.2), then $\sum _ { n = 0 } ^ { \infty } c _ { n } z ^ { n }$ converges to f u.c. in ${ \cal D } ( 0 , R )$ 

Proof. Let $\begin{array} { r } { F _ { N } ( z ) \ = \ \sum _ { 0 } ^ { N } c _ { n } z ^ { n } } \end{array}$ n. Then $\pmb { F } _ { N }$ is analytic in $D ( 0 , R )$ , and, since ${ \pmb F } _ { N }$ converges u.c., li ${ \cal F } _ { N } = f$ is analytic in $D ( 0 , R )$ . From Proposition 1.10 we get th $F _ { N } ^ { \prime } \to f ^ { \prime } { \mathrm { ~ \bf ~ u . c } }$ . and henc $\begin{array} { r } { f ^ { \prime } ( z ) = \sum _ { n = 1 } ^ { \infty } n c _ { n } z ^ { n - 1 } } \end{array}$ in $D ( 0 , R )$ ). By induction it follows that $f ^ { ( n ) } ( 0 ) = n ! \mathrm { c } _ { n }$ . The second equality in (2.2) is just (1.8). 

For the converse, suppose tha $| z | < r < R$ . Then 

$$
\frac {1}{\zeta - z} = \sum_ {0} ^ {\infty} \frac {z ^ {n}}{\zeta^ {n + 1}}
$$

converges uniformly fo $| \zeta | = r$ and hence 

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {1}{2 \pi i} \int_ {| \zeta | = r} \frac {f (\zeta) d \zeta}{\zeta^ {n + 1}} z ^ {n} = \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n}.
$$

Since 

$$
\left| c _ {n} \right| = \frac {1}{2 \pi} \left| \int_ {| \zeta | = r} \frac {f (\zeta) d \zeta}{\zeta^ {n + 1}} \right| \leq r ^ {- n} \sup _ {| \zeta | = r} | f (\zeta) |
$$

for each $r < R ,$ we get 

2.2 Cauchy's Estimate. If $f \in A ( D ( 0 , R ) )$ and $| f | \leq { M }$ , then 

$$
\left| f ^ {(m)} (0) \right| = m! \left| c _ {m} \right| \leq m! M R ^ {- m}.
$$

2.3 Liouville's Theorem. If f is an entire function (i.e., analytic in the entire plane) and 

$$
| f (z) | \leq C \left(1 + | z | ^ {N}\right),
$$

then f is a polynomial of degree at most N. In particular, if f is bounded, then it is constant. 

Proof. Suppose that $f ( z ) = \textstyle \sum _ { 0 } ^ { \infty } c _ { n } z ^ { n }$ By Cauchy's estimate, 

$$
\left| c _ {m} \right| \leq C (1 + R ^ {N}) R ^ {- m}
$$

for all $\pmb R > 0$ , and consequentl $c _ { m } = 0 { \mathrm { ~ i f ~ } } m > N$ 

2.4 The Fundamental Theorem of Algebra. If the polynomial ${ \pmb p } ( z ) =$ $\displaystyle { c _ { N } z ^ { N } + c _ { N - 1 } z ^ { N - 1 } + \cdot \cdot \cdot + c _ { 0 } }$ has no zeros in C, then it is constant, i.e., $\mathbf { c } _ { j } = \mathbf { 0 }$ fo $j > 0$ 

Proof. If p is nonvanishing in C, then $1 / p$ s an entire function. Moreover, $1 / p ( z ) \ = \ \mathbf { \dot { \mathcal { O } } } ( | z | ^ { - N } )$ when $z  \infty$ and hence is constant by Liouville's theorem. □ 

2.5 Proposition. $I f f \in A ( D ( a , r ) )$ nd f is not identically zero, then for some integer m $f ( z ) = ( z - a ) ^ { m } h ( z )$ , where $\pmb { h } \neq \mathbf { 0 }$ in a neighborhood of a. 

One then says that $\pmb { f } ( \pmb { z } )$ has a zero of order or multiplicity m at a. 

Proof. Since f can be expanded in a power series, 

$$
f (z) = \sum_ {j = m} ^ {\infty} c _ {j} (z - a) ^ {j} = (z - a) ^ {m} \sum_ {j = 0} ^ {\infty} c _ {j + m} (z - a) ^ {j} = (z - a) ^ {m} h (z),
$$

wher $c _ { m } \neq 0$ . Then $\pmb { h } ( \pmb { a } ) \neq \pmb { 0 }$ and hence $h \neq 0$ in a neighborhood of a by continuity. □ 

2.6 The Uniqueness Theorem. If Sl is connected, $f \in A ( \Omega )$ , and the set $\mathcal { Z } ( f ) = \left\{ z \in \Omega ; f ( z ) = 0 \right\}$ } has a limit point in S2, the $\pmb { f } \equiv \mathbf { 0 }$ in Q. 

Proof. Let A be the set of limit points of $Z ( f )$ . Then A is closed in 0 (why?). If $\alpha \in \ A$ then a is an interior point of A according to Proposition 2.5. Hence A is open. Since 0 is connected and $A \neq \emptyset , A = \Omega$ 0 

2.7 Remarks. The assumption about connectedness is necessary. I $\Omega =$ $\left\{ z ; \ \left| z \right| < 1 \quad { \bf o r } \quad \left| z \right| > 2 \right\}$ }, then the function f that is 0 for $| z | < 1$ and 1 for $| z | > 2$ is in $\pmb { A } ( \Omega )$ and its zero set has limit points in S1 even though f is not identically zero itself. Observe that if f1 is connected $f , g \in A ( \Omega )$ ), and $\pmb { f } = \pmb { g }$ on a set with a limit point in 1, then $\pmb { f } \equiv \pmb { g }$ in Q. For instance, if the usual trigonometric functions are extended to complex z in the obvious way, si $z = ( \exp { i z } - \exp ( - i z ) ) / 2 i$ nd so on, then the usual identities, such as sin $2 z = 2 \sin z \cos z ,$ , hold since they hold for real z. 

If ${ \pmb { a } } \in \Omega$ and f is analytic in $\Omega \backslash \mathfrak { a }$ we say that f has an isolated singularity at a. We now shall determine the possible nature of an isolated singularity. Without loss of generality we may assume of course tha ${ \pmb a } = { \bf 0 }$ 

2.8 Proposition. If f has an isolated singularity at 0 and is bounded in a punctured neighborhood, then the singularity is removable, i.e., f can be defined at 0 so that it is analytic in a neighborhood. 

Proof. Define $\hbar ( z )$ as $z f ( z )$ for $z \neq 0$ and $\pmb { h } ( \mathbf { 0 } ) = \mathbf { 0 }$ . Then h is continuousand by Morera's theorem (how?) it is indeed analytic in Q. Hence, near0, $h ( z ) = c _ { 1 } z + c _ { 2 } z ^ { 2 } + . . .$ , and therefor $f ( z ) = { \mathrm { c } } _ { 1 } + c _ { 2 } z + \ldots$ Thus, fbecomes analytic if we le ${ \pmb f } ( { \bf 0 } ) = { \bf c } _ { 1 }$ 口

Notice that the corresponding statement for smooth functions is false; consider, $\mathbf { e } . \mathbf { g } . , z \mapsto \sin ( 1 / | z | )$ . 

2.9 Proposition. If f is analytic in $\Omega = \{ 0 < | z | < R \}$ , then f has a Laurent series expansion 

$$
f (z) = \sum_ {- \infty} ^ {\infty} c _ {n} z ^ {n}
$$

that converges u.c. in Q. The coefficients $c _ { n }$ are given by 

$$
c _ {n} = \frac {1}{2 \pi i} \int_ {| \zeta | = r} \frac {f (\zeta) d \zeta}{\zeta^ {n + 1}}, \quad n \in \mathbb {Z}, \quad 0 <   r <   R.\tag{2.3}
$$

Sketch of Proof. If $0 < \epsilon < | z | < R - \epsilon$ , then 

$$
f (z) = \frac {1}{2 \pi i} \int_ {| \zeta | = R - \epsilon} \frac {f (\zeta) d \zeta}{\zeta - z} - \frac {1}{2 \pi i} \int_ {| \zeta | = \epsilon} \frac {f (\zeta) d \zeta}{\zeta - z}.
$$

One then proceeds as in the proof of Proposition 2.1 (exercise!). 

More generally: $f \in A ( \{ 0 < r < | z | < R \} )$ , then it can be representated by a Laurent ser $\begin{array} { r } { f ( z ) = \sum _ { - \infty } ^ { \infty } c _ { n } z ^ { n } } \end{array}$ at converges u.c., and the representation is unique since the coefficients must satisfy (2.3). 

Definition. Assume that $\pmb { f } ( z )$ has an isolated singularity at 0 and Laurent series expansion $\sum \limits _ { i = \infty } ^ { \infty } c _ { n } z ^ { n }$ . If $\mathbf { c } _ { n } = \mathbf { 0 }$ or $\textit { \textbf { n } } < 0$ the singularity is removable (cf. Proposition 2.8). $c _ { n } = 0$ 0 fo $\mathscr { n } < - N$ and $\mathbf { c } _ { - N } \neq 0$ , then f has a pole of order or multiplicity N. Otherwise, f is said to have an essential singularity at the origin. 

If $\pmb { f } ( \pmb { z } )$ has a pole at 0 of order N, the $f ( z ) - \sum _ { - N } ^ { - 1 } \mathbf { c } _ { k } z ^ { k }$ has a removable singularity at 0. The sum is called the principal part of $\pmb { f } ( \pmb { z } )$ at 0. Moreover, $z ^ { N } f ( z )$ has a removable singularity at 0, s $f ( z ) = z ^ { - N } h ( z )$ , where $\hbar ( z )$ is analytic and nonvanishing near 0. Hence i $| f ( z ) | \to \infty$ o whe $z  0 , { \bf e . g . }$ the image of $0 < | z | < r$ is contained in the complement of any given disk $D ( \mathbf { 0 } , R )$ if r is sufficiently small. However, if f has an essential singularity, then it can omit at most one single value in each punctured neighborhood of 0. This is the so-called big Picard theorem, which is proved in Ch. 2. Right now we restrict ourselves to the following much weaker and simpler result. 

2.10 Proposition. Suppose that f is analytic in $\Omega = \{ 0 < | z | < r \}$ and has an essential singularity at 0. Then its image is dense in C. 

Proof. If the image is not dense, then there is a ${ \pmb w } \in { \pmb \mathbb { C } }$ and a neighborhoodW of w such tha $f ( \left\{ 0 < | z | < r \right\} ) \cap W = \emptyset$ 0. The $1 / ( f ( z ) - w )$ is bounded,and hence it has a removable singularity. Therefor $1 / ( f ( z ) - w ) = z ^ { N } h ( z )$ where $h ( 0 ) \neq 0$ , and thus $f ( z ) = w + 1 / z ^ { N } h ( z )$ , i.e., f has a pole of orderN at the origin. 口

2.11 Examples. 

(a) exp $\begin{array} { r } { ( 1 / z ) = \sum _ { 0 } ^ { \infty } z ^ { - n } / n ! } \end{array}$ nd therefore $\exp ( 1 / z )$ as an essential singularity at the origin and omits the value zero. By Picard's theorem it therefore attains all other values in each domain $\{ 0 < | z | < \epsilon \}$ }. This also can be verified easily by a direct computation (exercise!). 

(b) Suppose tha $\pmb { f } ( \pmb { z } )$ has an isolated singularity at 0 and tha ${ f } ( z ) =$ $O ( | z | ^ { m } )$ for some integer m. By Propositions 2.5 and 2.8 there is an intege $N \geq m$ such that $\pmb { f } ( z ) = z ^ { N } h ( z )$ and $\hbar ( z )$ is analytic and nonvanishing near 0. I $N \geq 0$ , then f has a zero of order $N ;$ and if $N < 0$ it has a pole of orde $- N$ 

Exercise 2. Show that the big Picard theorem implies the little Picard theorem: Each entire nonconstant function attains all values with one possible exception. 

Definition. Suppose that f has an isolated singularity at the point a. For small enough $\pmb { r } > \mathbf { 0 }$ , the number 

$$
\operatorname{Res} (f, a) = \frac {1}{2 \pi i} \int_ {| \zeta | = r} f (a + \zeta) d \zeta\tag{2.4}
$$

is independent of r and is called the residue of f at a; actually, it is just $f$ ${ \pmb a } ;$ the coefficien $\pmb { c } _ { - 1 }$ 1 in the Laurent expansion of f at a. 

If f has a pole of order m at a, then the residue can be computed by the formula (check!) 

$$
\operatorname{Res} (f, a) = \frac {1}{(m - 1) !} \frac {d ^ {m - 1}}{d z ^ {m - 1}} \Big | _ {a} (z - a) ^ {m} f (z);
$$

but in concrete situations it is often simpler (and, in case of an essential singularity, necessary) to derive $\pmb { \mathrm { c } } _ { - 1 }$ in some more direct way. 

2.12 Examples. The residue of cot $z = \cos { z } / $ sin z at $z = m \pi$ is 1 since lim $_ { \cdot z \longrightarrow m \pi } { \bigl ( } z - m \pi { \bigr ) }$ cot $z = 1$ ; cf. Remark 2.7. 

The functio $f ( z ) = z ^ { 2 } / \sin ( 1 / z )$ is analytic in $\{ 0 < | z | < 1 / \pi \}$ , has an essential singularity at 0, and the residue is $7 / 3 6 0$ since 

$$
\frac {1}{\sin w} = \frac {1}{w} + \frac {1}{6} w + \frac {7}{3 6 0} w ^ {3} + \dots
$$

and hence 

$$
z ^ {2} \frac {1}{\sin \frac {1}{z}} = z ^ {2} (z + \frac {1}{6} \frac {1}{z} + \frac {7}{3 6 0} \frac {1}{z ^ {3}} + \dots) = z ^ {3} + \frac {1}{6} z + \frac {7}{3 6 0} \frac {1}{z} + \dots .
$$

Make this calculation rigorous! 

If $f \in C ^ { 1 } ( \overline { { \omega } } \setminus \left\{ a _ { 1 } , \dots , a _ { m } \right\} ) \cap A ( \overline { { \omega } } \setminus \left\{ a _ { 1 } , \dots , a _ { m } \right\} )$ wher $a _ { 1 } , \ldots , a _ { m }$ are m points in $\omega _ { \mathrm { { ; } } }$ , then 

$$
\int_ {\partial \omega} f d \zeta = 2 \pi i \sum_ {j = 1} ^ {m} \operatorname{Res} (f, a _ {j}).
$$

In fact, if $\epsilon _ { j }$ is chosen such tha $\widetilde { D ( a _ { j } , \epsilon _ { j } ) }$ is contained in 1 and does not contain any other $\pmb { a } _ { \pmb { k } }$ , then by Cauchy's theorem (how?) 

$$
\int_ {\partial \omega} f d \zeta = \sum_ {j = 1} ^ {m} \int_ {| \zeta - a _ {j} | = \epsilon_ {j}} f d \zeta .
$$

Definition. A function $\pmb { f }$ s meromorphic in S2 if there is a sequence of points ${ \pmb a } _ { { \pmb k } } \in \Omega$ that has no limit point in 0, and if f is analytic in SZ \ {ak} and has a pole at each $\pmb { \alpha } _ { \pmb { k } }$ 

Thus, f is meromorphic in Sl if and only if locally either f or $1 / f$ is analytic. Also note that if $\pmb { f }$ s meromorphic in a connected set Sl and its zero set has a limit point in Sl, the $\pmb { f } \equiv \mathbf { 0 }$ 

2.13 Proposition. Suppose that f is meromorphic in 0, $\omega \subset \Omega$ and f has no poles or zeros on $\partial \omega$ . Let $N _ { f }$ and $P _ { f }$ be the numbers of zeros and poles, respectively (counted with multiplicities). Then 

$$
\frac {1}{2 \pi i} \int_ {\partial \omega} \frac {f ^ {\prime} (\zeta)}{f (\zeta)} d \zeta = N _ {f} - P _ {f}.
$$

Observe that f has only a finite number of zeros and poles in $\omega .$ 

Proof. Since ${ f ^ { \prime } ( \zeta ) } / f ( \zeta )$ s analytic outside the poles and zeros of $f ,$ the integral is unchanged if $\partial \omega$ is replaced by a union of circles, one around each pole or zero a o $f .$ f. Suppose tha $f ( z ) = ( z - a ) ^ { m } h ( z )$ , where h is analytic and nonvanishing in $D ( \pmb { \alpha } , 2 \epsilon )$ ). Then 

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {h ^ {\prime} (z)}{h (z)} + m \frac {1}{z - a},
$$

and hence 

$$
\int_ {| \zeta - a | = \epsilon} \frac {f ^ {\prime} (\zeta)}{f (\zeta)} d \zeta = m 2 \pi i.
$$

From the above one gets the desired conclusion. 

2.14 R.ouche's Theorem. Assume that f $f _ { t } ( z ) \colon [ 0 , 1 ] \times \Omega \to \mathbb { C }$ s continuous, $f _ { t } \in A ( \Omega )$ for each fixed $t \in [ 0 , 1 ]$ , and also that f $f _ { t } ^ { \prime } ( z ) \colon [ 0 , 1 ] \times \Omega \to \mathbb { C }$ is continuous. ${ \cal I } f ,$ moreover, $f _ { t }$ is nonvanishing on $\partial \omega \ ( \omega \subset \mathsf { C } \mathsf { C } )$ , then $f _ { 0 }$ and $\pmb { f _ { 1 } }$ have the same number of zeros in $\omega$ 

Thus, if we change $\pmb { f _ { 0 } }$ continuously, the number of zeros in $\omega$ cannot change unless some zero arrives or disappears over the boundary 8w. If, for instance $f , g \in A ( \Omega )$ ) an $\vert g \vert < \vert f \vert$ I o $\partial \omega$ w, the $\pmb { f }$ f an $\pmb { f } - \pmb { g }$ have the same number of zeros i $\omega ;$ ; we then simply apply the theorem t $f _ { t } = f - t g$ 

Proof. In view of Proposition 2.13, 

$$
\frac {1}{2 \pi i} \int_ {\partial \omega} \frac {f _ {t} ^ {\prime} (\zeta)}{f _ {t} (\zeta)} d \zeta
$$

is integer valued for each t, but since it depends continuously on t, must be constant. □ 

## §3. Global Cauchy Theorems

We already have seen that i $\Gamma = \partial \omega$ , then 

$$
\frac {1}{2 \pi i} \int_ {\Gamma} \frac {d \zeta}{\zeta - z} = \left\{ \begin{array}{l l} 1 & \text { if } \quad z \in \omega \quad \text {(by Cauchy's formula)} \\ 0 & \text { if } \quad z \notin \overline {{\omega}} \quad \text {(by Cauchy's theorem)}. \end{array} \right.
$$

If $\Gamma _ { 1 } , \allowbreak \dots , \allowbreak \Gamma _ { N }$ are (piecewis $C ^ { 1 } )$ closed curves with given orientations, we can define the formal su $\begin{array} { r } { \Gamma = \sum _ { 1 } ^ { N } \Gamma _ { k } } \end{array}$ Such a sum is called a cycle. If $\phi$ is a differential form (1-form), then we le $\begin{array} { r } { \int _ { \Gamma } \phi = \sum _ { 1 } ^ { N } \int _ { \Gamma _ { k } } \phi } \end{array}$ . Note that taw can be interpreted as a sum of curves with given orientations, i.e., a cycle, but the notion of $\mathbf { \ " } \mathbf { c y c l e " }$ also includes other cases, e.g., passing through a given curve more than one lap. 

Now consider a cycle r and a poin $z \not \in \Gamma$ . The index of r with respect to $z , \operatorname { I n d } _ { \Gamma } ( z )$ is defined by 

$$
\operatorname{Ind} _ {\Gamma} (z) = \frac {1}{2 \pi i} \int_ {\Gamma} \frac {d \zeta}{\zeta - z}.
$$

For all "reasonable" F it is clear from above that $\operatorname { I n d } _ { \Gamma } ( z )$ s always an integer. This also follows from the next argument, which reveals the geometrical interpretation of $\operatorname { I n d } _ { \Gamma } ( z )$ as the winding number. However, we first need a simple lemma. 

3.1 Lemma (Local Existence of Logarithm). If V is a convex domain, $f \in A ( V )$ and $f \neq 0$ in $V$ then there is a (not unique) $h \in A ( V )$ such that exp $h = f$ f and $h ^ { \prime } = f ^ { \prime } / f$ 

It is natural to set $h = \log f$ 

Proof. As in the proof of Morera's theorem, we can find a $g \in A ( V )$ such that $g ^ { \prime } = f ^ { \prime } / f$ Thus, ( $( f \exp ( - g ) ) ^ { \prime } \equiv 0$ nd hence $f \exp ( - g ) \equiv C$ Take $h = g + \alpha$ , where the number a is chosen such that exp ${ \pmb { a } } = { \pmb { C } } .$ 0 

If m is an integer, there is a $g \in A ( V )$ such that $g ^ { m } = f$ . To see this, simply le $\begin{array} { r } { g = \exp ( h / m ) } \end{array}$ 

Exercise 3. Show that log $z = \log | z | + i \arg z$ , where the second log denotes the usual real-valued natural logarithm, and arg stands for some branch of the argument function. 

Suppose that F is a closed curve (the case when r is a cycle then follows) with a parametrizatio $t \to \Gamma ( t ) , 0 \leq t \leq 1$ . If $\mathbf { 0 \neq } \Gamma$ there is (exercise!) a sequence of disks $\smash { D _ { 0 } , D _ { 1 } , \ldots , D _ { m } }$ not containing 0 and such that the curve segmen $\Gamma _ { k } = \Gamma | _ { \{ t _ { k } , t _ { k + 1 } \} }$ j is contained i $D _ { k }$ k, whe $0 = t _ { 0 } < t _ { 1 } < \cdots <$ $t _ { m } = 1$ . We can successively choose branches $\log _ { k } z$ of the logarithm on $D _ { k }$ so that log $\scriptstyle \mathbf { \dot { \theta } } _ { k } \ z \ = \log _ { k + 1 } z$ z on $D _ { k } \cap D _ { k + 1 }$ l. Then 

$$
\begin{array}{r l} \int_ {\Gamma} \frac {d \zeta}{\zeta} & = \sum_ {k = 0} ^ {m - 1} \int_ {\Gamma_ {k}} \frac {d \zeta}{\zeta} = \sum_ {k = 0} ^ {m - 1} \left(\log_ {k + 1} \Gamma (t _ {k + 1}) - \log_ {k} \Gamma (t _ {k})\right) \\ & = i (\arg_ {m} \Gamma (0) - \arg_ {0} \Gamma (0)), \end{array}
$$

if l $\begin{array} { r } { \mathbf { y } _ { k } z = \log | z | + i \mathbf { a r g } _ { k } z } \end{array}$ z, and therefo $\mathbf { I n d } _ { \Gamma } ( 0 )$ ) is the number of laps that IF runs around the origin. The same holds fo $\operatorname { I n d } _ { \Gamma } ( z )$ 

## 3.2 Example. The intuitive meaning of index is illustrated by Figure 1.

Exercise 4. Show that $\mathbf { I n d } _ { \Gamma }$ s constant on each component of $\mathbb { C } \setminus \Gamma$ and vanishes on the unbounded one. Hint: Notice that it is continuous in $\mathbb { C } \setminus \Gamma$ and $\mathcal { O } ( 1 / | z | )$ when j $| z | \to \infty$ 

Suppose that f is meromorphic and has no poles or zeros on the closed curve $\gamma ( t )$ . Then $\Gamma ( t ) = f \circ \gamma ( t )$ is a closed curve and 

$$
\operatorname{Ind} _ {\Gamma} (0) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {f ^ {\prime} (\zeta)}{f (\zeta)} d \zeta .
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a44d19f0-a09d-485e-9409-32f47aa10f37/7b6fc0ae7301aef91dbfaa1af8c200fa4b252af479c9daaa9dc6add078e366ac.jpg)



FIGURE 1


Hence, Proposition 2.13 implies that the number of zeros minus the number of poles equals the number of times that $f \circ \gamma ( t )$ turns around the origin, if $\gamma ( t )$ is a parametrization of $\pmb { \partial \omega }$ This sometimes is called the principle of argument. We leave it as an exercise $\mathbf { t } \pmb { \dot { \mathbf { o } } }$ supply a similar geometrical interpretation of Rouche's theorem. 

Definition. We say that a cycle r in fl is null-homologous with respect to SZ $\mathbf { I n d } _ { \Gamma } ( { \pmb a } ) = { \pmb 0 }$ for all $a \not \in \Omega$ . Two cycles $\Gamma _ { 1 }$ and $\Gamma _ { 2 }$ are homologous i $\boldsymbol { \Gamma } _ { 1 } - \boldsymbol { \Gamma } _ { 2 }$ s null-homologous. 

Notice that if w $\subset \subset \Omega$ then 8 $\pmb { \delta \omega }$ s null-homologous in $\pmb { \Omega } .$ 

3.3 Cauchy's (Homology) Theorem and Formula. Suppose that $f \in$ A(C) and r is a null-homologous cycle in Cl. Then 

$$
\int_ {\Gamma} f (\zeta) d \zeta = 0\tag{a}
$$

and 

$$
f (z) \operatorname{Ind} _ {\Gamma} (z) = \frac {1}{2 \pi i} \int_ {\Gamma} \frac {f (\zeta) d \zeta}{\zeta - z}, \quad z \in \Omega \setminus \Gamma .\tag{b}
$$

It follows that $\begin{array} { r } { \int _ { \Gamma _ { 1 } } f ( \zeta ) d \zeta \ = \ \int _ { \Gamma _ { 2 } } f ( \zeta ) d \zeta } \end{array}$ ( if $\Gamma _ { 1 }$ and $\Gamma _ { 2 }$ are homologous. Note that (b) follows from (a), sinc $\zeta \mapsto ( f ( \zeta ) - f ( z ) ) / ( \zeta - z )$ is analytic in 12: 

Proof of (a). Let H be the union of r and the support of Indr. As Indr is locally constant in $\mathbb { C } \setminus \Gamma$ (cf. Exercise 4 above) it must vanish on each component that intersects $\mathbb { C } \backslash \Omega$ However, Indr vanishes on the unbounded component, and hence H must be a compact set in $\pmb { \Omega } .$ . Now take $\phi \in C _ { 0 } ^ { \infty } ( \Omega )$ such that $\phi \equiv 1$ in a neighborhood of H. Then 

$$
f (z) = \phi (z) f (z) = - \frac {1}{\pi} \int \frac {\partial \phi}{\partial \bar {\zeta}} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}, \quad z \in H,
$$

and by Fubini's theorem (check!) 

$$
\frac {1}{2 \pi i} \int_ {\Gamma} f (z) d z = \frac {1}{\pi} \int \frac {\partial \phi}{\partial \bar {\zeta}} f (\zeta) \operatorname{Ind} _ {\Gamma} (\zeta) d \lambda (\zeta) = 0
$$

since $\mathbf { I n d } _ { \Gamma }$ is supported on H an $\partial \phi / \partial { \bar { \zeta } } \equiv 0$ there. 

3.4 Remark. The preceding proof can be interpreted in the sense of distributions in the following way. Let the distribution (measure) u be defined by ${ \boldsymbol u } ( \phi ) = ( i / 2 ) \int _ { \Gamma } \phi d \zeta$ ' fo $\phi \in C _ { 0 } ^ { \infty }$ . Then u has compact support in Sl and $( \partial / \partial { \bar { \zeta } } )$ Indr $\bf { \Omega } = \Omega _ { u }$ cf. 1.7 (c). The assumption on $\mathbf { r }$ implies as before that Indr is compactly supported in Q. Thus, 

$$
\int_ {\Gamma} f d \zeta = u (f) = \frac {\partial \operatorname{Ind} _ {\Gamma}}{\partial \xi} (f) = - \operatorname{Ind} _ {\Gamma} \left(\frac {\partial f}{\partial \bar {\zeta}}\right) = 0.
$$

3.5 Remark. Note that f $\pmb { f } ( z ) d z$ s a closed 1-form, i.e., $d ( f d z ) = 0$ in $\pmb { \Omega } .$ By Stokes' theorem (about homology) $\textstyle \int _ { \Gamma } f d z = 0$ if I' is null-homologous in Q. However, to obtain Theorem 3.3 one then has to verify the equivalence of the usual (topological) notion of "null-homologous" and the definition used above, which is natural in this context. In one direction this immediately follows from Stokes' theorem. Conversely, if r is null-homologous (in our sense), then the union of components $V _ { \star }$ k o ${ \mathfrak { C } } \backslash { \Gamma }$ where Indr is nonvanishing is contained in $\Omega ,$ 2, and r is the boundary of the 2-chain $\sum _ { k } \alpha _ { k } V _ { k }$ where $\pmb { \alpha _ { k } }$ is the value of Indr on $V _ { k } ;$ cf. Example 3.2. 

Suppose that $\gamma _ { 0 }$ and $\gamma _ { 1 }$ are two continuous closed curves in $\Omega ,$ , i.e., continuous mappings $[ 0 , 1 ] \to \Omega$ such tha $\gamma _ { j } ( 0 ) = \gamma _ { j } ( 1 )$ . They are homotopic if there is a continuous mapping $H \colon [ 0 , 1 ] \ \times \ [ 0 , 1 ] \ \to \ \Omega$ such that $H ( s , 0 ) = \gamma _ { 0 } ( s ) , H ( s , 1 ) = \gamma _ { 1 } ( s )$ ), and $H ( 0 , t ) = H ( 1 , t )$ for $t \in [ 0 , 1 ]$ ]. Intuitively this means that the curve yo can be continuously deformed t $\gamma _ { 1 }$ within Sl, and vice versa. 

Definition. If 0 is connected and any closed curve - $\gamma$ in $\pmb { \Omega }$ is homotopic to a point $( \mathbf { i . e . }$ , to a constant mapping 1 $[ 0 , 1 ] \to \Omega )$ ), then S2 is said to be simply connected. 

For instance, any convex domain is simply connected; tak ${ \pmb { H } } ( { \pmb { s } } , t ) =$ $( 1 - t ) \gamma ( s ) + t a$ , where a is any point in Cl. 

3.6 Cauchy's (Homotopy) Theorem. If $H \gamma _ { 0 }$ nd y $\gamma _ { 1 }$ re homotopic closed (piecewis $C ^ { 1 } { } ^ { - } )$ -) curves in l an $f \in A ( \Omega )$ 2), the $\begin{array} { r } { \int _ { \gamma _ { 0 } } f d z \ = \ \int _ { \gamma _ { 1 } } f d z } \end{array}$ . In particular, $\textstyle \int _ { \gamma } f d z = 0 \ i f \gamma$ s null-homotopic (homotopic to a point). 

This immediately follows from Cauchy's homology theorem and 

3.7 Proposition. I $I f \gamma _ { 0 }$ nd -y $\gamma _ { 1 }$ re homotopic closed curves, then they are homologous. 

However, it is just as easy to prove the homotopy theorem directly. Also note that it immediately implies Proposition 3.6. 

Sketch of Proof of Cauchy's Homotopy Theorem. Since H: $\pmb { H } \colon [ 0 , 1 ] ^ { 2 } \to$ Sl is continuous, there is a positive distance $\pmb { 2 \epsilon }$ from $\Omega ^ { c }$ ` to the image of H. One problem is tha $s \mapsto \gamma _ { t } ( s ) = H ( s , t )$ not necessarily piecewise $C ^ { 1 }$ However, for some large integer $| H ( s , t ) - H ( s ^ { \prime } , t ^ { \prime } ) | < \epsilon \mathrm { ~ i f ~ } | s - s ^ { \prime } | + | t - t ^ { \prime } | <$ $1 / n$ . Then the rectangle with corners at $\begin{array} { r } { H ( \frac { i + 1 } { n } , \frac { k + 1 } { n } ) , H ( \frac { i } { n } , \frac { k } { n } ) , H ( \frac { i + 1 } { n } , \frac { k } { n } ) } \end{array}$ and $H ( \textstyle { \frac { i } { n } } , \frac { k \pm 1 } { n } )$ is contained in $\pmb { \Omega } .$ . Hence the integral of f over its boundary vanishes. Whe $\pmb { k } = \mathbf { 0 }$ instead of the straight line between $H ( \textstyle { \frac { i } { n } } , 0 )$ and $H ( \textstyle { \frac { i + 1 } { n } } , 0 )$ ), one takes the curv $\begin{array} { r } { s \mapsto H ( s , 0 ) , ~ \frac { \bar { i } } { n } \ \leq \ s \leq \frac { i + 1 } { n } } \end{array}$ and analogously when $k = n - 1$ Let r $\tilde { \gamma } _ { k }$ be the polygon with corners $\ddot { H } ( { \textstyle { \frac { i } { n } } } , { \textstyle { \frac { k } { n } } } ) , 0 \leq i \leq n$ Then we have tha $\begin{array} { r } { \int _ { \tilde { \gamma } _ { k } } f d z = \int _ { \tilde { \gamma } _ { k + 1 } } f d z \ ( \mathrm { w h y ? } ) } \end{array}$ ri. Since we also have that $\textstyle \int _ { \gamma _ { 0 } } f d z = \int _ { { \bar { \gamma } } _ { 1 } }$ and $\begin{array} { r } { \int _ { \gamma _ { 1 } } \dot { f } d z = \int _ { \tilde { \gamma } _ { n - 1 } } \dot { f } d z } \end{array}$ , it follows th $\textstyle \int _ { \gamma _ { 0 } } f d z = \int _ { \gamma _ { 1 } } f d z . \bigtriangledown$ 

3.8 Remark. If a closed curve - $\gamma$ s null-homotopic in $\Omega ,$ , then it is nullhomologous by Proposition 3.7. However, the converse is not true in general. Le $\Omega \stackrel { \cdot } { = } \mathbb { C } \setminus \{ a , b \}$ and choose a point ${ \textbf { 0 } } \in { \Omega }$ Let $\pmb { \alpha }$ be a closed curve in H that starts and ends at 0 and surrounds a so that $\mathbf { I n d } _ { \alpha } ( { \pmb a } ) = 1$ and ${ \mathrm { I n d } } _ { \alpha } ( b ) = 0$ and let / $\beta$ be a corresponding curve for the point b. Let $\gamma = \alpha \beta ^ { - 1 } \alpha ^ { - 1 } \beta$ denote the closed curve obtained by first running through $\beta .$ then through $_ \alpha$ backwards, then through $\beta$ backwards, and finally through $\pmb { \alpha }$ Clearly $\mathrm { I n d } _ { \gamma } ( a ) = \mathrm { I n d } _ { \gamma } ( b ) = 0$ and therefore - $\gamma$ s null-homologous by definition. However, at least intuitively, it is perhaps clear that it is not null-homotopic in $\pmb { \Omega }$ t (a rigorous proof is harder). This reflects the topological fact that the first fundamental group is not commutative. In Figure 2 a curve is drawn that is homotopic to $\gamma$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a44d19f0-a09d-485e-9409-32f47aa10f37/b8902be97103d55e7bd643091ce4fd3626034f815cae2604b8b374fa32ad21ca.jpg)



FIGURE 2


Supplementary Exercises 

Exercise 5. Suppose that f is $C ^ { m }$ a neighborhood of the origin. Show that 

$$
f (z) = f (0) + \sum_ {k = 1} ^ {m} \frac {1}{k !} \sum_ {j = 0} ^ {k} \binom {k} {j} z ^ {k - j} \bar {z} ^ {j} \frac {\partial^ {k} f}{\partial z ^ {k - j} \partial \bar {z} ^ {j}} \Big | _ {0} + o (| z | ^ {m}).
$$

Exercise 6. Show that an open set S2 in C is connected if and only if it is pathwise connected (i.e., each pair of points can be connected by a (piecewise $C ^ { 1 } )$ curve in SZ). 

Exercise 7. Try to show a variant of Morera's theorem where the triangles are replaced by circles. (Hint: First assume that f is $C ^ { 1 } . )$ 

Exercise 8. Assume that f and g are entire functions and that $| f ( z ) | \leq$ $| g ( z ) |$ for all z. What can be said about f and $g \smash { ? }$ 

Exercise 9. Find all of the zeros of sin z and cos z. 

Exercise 10. Assume that f is analytic in the annulus $\Omega = \{ r < | z | <$ R}. Show that f has a Laurent series expansio $\begin{array} { r } { f ( z ) = \sum _ { - \infty } ^ { \infty } c _ { n } z ^ { n } } \end{array}$ that converges u.c. in 11. 

Exercise 11. Assume that f has an isolated singularity at 0. Show that (a) if $\pmb { f } ( z ) = o ( 1 / | z | )$ then the singularity is removable. 

(b) if $f = o ( 1 / | z | ^ { - ( 1 + N ) } )$ then f has a pole of order at most N. 

(c) if $f ( z ) = o ( | z | ^ { N } ) , N \geq 0$ , then the singularity is removable and f has a zero of order at least $N + 1$ 

Exercise 12. Compute $\textstyle { \int _ { - \infty } ^ { \infty } ( 1 + x ^ { 2 } ) ^ { - 1 } }$ xp(ixt)dx for $t \in \mathbb { R }$ 

Exercise 13. Comput $\begin{array} { r } { \int _ { 0 } ^ { \infty } ( 1 + x ^ { n } ) ^ { - 1 } d x , n = 2 , 3 , . . . } \end{array}$ Integrate over an appropriate "piece of $\mathsf { c a k e } ^ { \mathrm { i } \mathrm { * } } !$ 

Exercise 14. Compute $\textstyle { \int _ { - \infty } ^ { \infty } { \frac { \sin x } { x } } e ^ { i x t } }$ tdx for $t \in \mathbb { R } .$ 

Exercise 15. Comput $\begin{array} { r } { \int _ { - \infty } ^ { \infty } \exp ( - i x t ) \exp ( - x ^ { 2 } / 2 ) d x } \end{array}$ . Note tha $t ^ { 2 } -$ 2ixt $- \ x ^ { 2 } = - ( x + i t ) ^ { 2 }$ 

Exercise 16. Compute 

$$
h (z) = - \frac {1}{\pi} \int_ {| \zeta | <   1} (\zeta - z) ^ {- 1} d \lambda (\zeta)
$$

for various $z \in \mathbb { C }$ 

(a) using polar coordinates and solving the $\ " \theta \mathrm { - i n t e g r a l " }$ by the calculus of residues. 

(b) by first computing $( \partial / \partial \tilde { z } ) h ( z )$ outside the unit circle and noting that at least $\hbar ( z )$ is continuous over the circle. 

(c) by expanding the integrand in approriate power series. 

Exercise 17. Comput $\textstyle \sum _ { 1 } ^ { \infty } ( 1 + k ^ { 2 } ) ^ { - 1 }$ -1 by integrating $g ( z ) ~ = ~ \pi ( 1 + $ $z ^ { 2 } ) ^ { - 1 }$ cot 7rz over the curv $\Gamma _ { n }$ , which are the rectangles with corners at $( n + 1 / 2 ) ( \pm 1 , \pm i )$ . Also comput $\sum _ { 1 } ^ { \infty } k ^ { - 2 }$ 

Exercise 18. Suppose tha $f _ { n } \in A ( \Omega ) , | f _ { n } | \leq C$ and that $f ( z ) = \operatorname* { l i m } { f _ { n } ( z ) }$ exists for a $z \in \Omega$ Q. Show t $f _ { n } \to f \ u . c .$ 

Exercise 19. Suppose tha $f _ { n } \in A ( \Omega )$ and tha $f _ { n } \to f$ n L $\bar { L } _ { \mathrm { l o c } } ^ { \pmb { p } } ( \Omega )$ for som ${ \pmb p } \geq 1$ 1. Show that there is $g \in A ( \Omega )$ l) such th $\pmb { f } = \pmb { g } \ \mathbf { a . e } ,$ e. an $f _ { n } \to g$ U.C. 

Exercise 20. Suppose that $\overline { { D ( \pmb { a } , r ) } } \subset \Omega$ and that $\phi , f \in A ( \Omega )$ Suppose that $\pmb { f }$ does not vanish on the circl $| z - \alpha | = r$ . Determine 

$$
(2 \pi i) ^ {- 1} \int_ {| z - a | = r} \frac {f ^ {\prime} (z)}{f (z)} \phi (z) d z.
$$

Exercise 21. Let f $f \in A ( \Omega )$ and let y $\gamma _ { 0 }$ nd y $\gamma _ { 1 }$ e two simply closed (piecewise $C ^ { 1 . . } )$ ) curves in ft Suppose that there is a homotopy $H ( s , t ) \colon [ 0 , 1 ] ^ { 2 } \to \Omega$ from $\gamma _ { 0 }$ o an $\gamma _ { 1 }$ 1 such that f has no zero on its image. Show tha $\pmb { f }$ has the same number of zeros inside $\gamma _ { 0 }$ and $\gamma _ { 1 }$ 

Exercise 22. Give a geometrical interpretation of Rouchr 's theorem. Also formulate and prove a variant where the function $f _ { t }$ are allowed to be meromorphic. 

Exercise 23. Suppose that $f \in A ( \Omega ) , f ( 0 ) = 0$ bu $f \not \equiv 0$ 

(a) Show that $f ( U )$ contains a neighborhood of 0. Hint: For some $\epsilon > 0$ $\pmb { f } \neq \pmb { 0 }$ on the circle $| z | = \epsilon$ . Consider then 

$$
\frac {1}{2 \pi i} \int_ {| \zeta | = \epsilon} \frac {f ^ {\prime} (\zeta) d \zeta}{f (\zeta) - w}
$$

for w near 0. 

(b) Suppose in addition that ${ f ^ { \prime } } ( 0 ) \neq 0$ Show that f has a local inverse $\pmb { g } ( \pmb { w } )$ near 0. 

(c) Show that $\pmb { g } ( \pmb { w } )$ is in fact analytic. Hint: For w near $\mathbf { 0 } _ { : }$ , 

$$
g (w) = \frac {1}{2 \pi i} \int_ {| \zeta | = e} \frac {f ^ {\prime} (\zeta) \zeta d \zeta}{f (\zeta) - w}.
$$

Exercise 24. Suppose that f and g are nonvanishing analytic functions in $\boldsymbol { \tau }$ such tha $( f ^ { \prime } / f ) ( 1 / n ) = ( g ^ { \prime } / g ) ( 1 / n ) , n = 1 , 2 , 3 , . . . .$ What is the relation between f and $\pmb { g } \smash { \smash [ t ] { \mathstrut } }$ 

Exercise 25. Suppose that 1 is connected $f _ { n } \in A ( \Omega )$ are nonvanishing in Sl, and tha $f _ { n } \to f { \mathrm { ~ u . c } }$ . Show that if $\pmb { f }$ is not identically zero, then $\pmb { f }$ is also nonvanishing in 0. 

Exercise 26. Suppose that ) is connected, f $f _ { n } \in A ( \Omega )$ , and $f _ { n } ( \Omega ) \subset \Omega ^ { \prime }$ for some ope $\pmb { \Omega } ^ { \prime }$ '. Show that i $f _ { n } \to f \ u . c .$ then either f is constant or ${ \pmb f } ( { \pmb \Omega } ) \subset { \pmb \Omega } ^ { \prime }$ 

Exercise 27. Suppose that $f \in A ( U ) \cap C ( { \overline { { U } } } )$ nd I $| f ( z ) \} < 1$ when $| z | = 1$ How many solutions does the equatio $\pmb { f } ( z ) = z$ have in $\pmb { U ? }$ 

Exercise 28. Suppose that $f \in A ( U ) \cap C ( \overline { { U } } ) , | f ( z ) | > 1$ when $| z | = 1$ and $f ( 0 ) = 1$ . Must $\pmb { f }$ have a zero in $\pmb { U ? }$ 

Exercise 29. How many zeros does $f ( z ) = z ^ { 5 } + 4 z ^ { 2 } + 2 z + 1$ have in the unit disk? 

Exercise 30. Suppose that f is analytic and $\begin{array} { r } { f ( z ) = \sum _ { 0 } ^ { m } a _ { k } z ^ { k } + \mathrm { o } ( \vert z \vert ^ { m } ) } \end{array}$ Determine $\pmb { a } _ { \pmb { k } }$ 

Exercise 31. Suppose tha $f \in A ( \Omega )$ and $\pmb { a } _ { 0 } , \dots , \pmb { a } _ { m } \in \omega \subset \joinrel \subset \Omega$ . Show that 

$$
p (z) = f (z) - \frac {1}{2 \pi i} \int_ {\partial \omega} \left(\prod_ {0} ^ {m} \frac {z - a _ {j}}{\zeta - a _ {j}}\right) \frac {f (\zeta) d \zeta}{\zeta - z}, \quad z \in \omega ,
$$

is the unique polynomial of degree at most m that interpolates f at the points $a _ { j } , \mathbf { i . e . } ,$ , such that $\pmb { f } ( \pmb { a } _ { j } ) = \pmb { p } ( \pmb { a } _ { j } ) , j = 0 , \ldots , m .$ 

Exercise 32. Suppose that $f \in C ^ { 1 } ( \omega ) \cap L ^ { 1 } ( \omega )$ . Show that 

$$
u (z) = - \frac {1}{\pi} \int_ {\omega} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}, \quad z \in \omega
$$

is a solution to the equatio $\partial u / \partial \bar { z } = f \mathrm { ~ i n ~ } \omega .$ 

Exercise 33. Supply the details in the following proof that $\mathbf { I n d } _ { \gamma } ( 0 )$ is an integer: $\mathfrak { I f } \gamma \colon [ 0 , 1 ] \to \mathbb { C }$ C i $C ^ { 1 }$ ' and closed, $0 \not \in \gamma ,$ , and $\begin{array} { r } { \dot { h } ( t ) = \int _ { 0 } ^ { t } \gamma ^ { \prime } ( \dot { t } ) \dot { / } \gamma ( t ) d t } \end{array}$ then $h ^ { \prime } ( t ) ~ { = } ~ \hat { \gamma ^ { \prime } ( t ) } / \gamma ( t )$ . Hence $\gamma ( t ) \exp ( - h ( t ) )$ is constant. Therefore, exp $h ( t ) = \gamma ( t ) / \gamma ( 0 )$ and hence exp $h ( 1 ) = 1$ 

Exercise 34. Suppose that $f \in A ( \Omega )$ nd w $\omega \subset \joinrel \subset \Omega$ Show that if log $| f | \leq$ Re g on Ow for som $g \in A ( \Omega )$ ), then log $| f | \leq \mathbf { R e } g$ in $\omega .$ . Hint: Consider $f \in { \bf x p } ( - g )$ 

Exercise 35. Let $\Omega = \{ x + i y ; ~ | x | < \pi / 2 \}$ . Show that $f ( z ) = \exp ( \exp i z )$ is unbounded in ft but $\mathbf { s u p } _ { \partial \Omega } \left. f \right. = 1$ 

Exercises 36-38 exemplify the Phragmen-Lindelof method, which permits certain extensions of the maximum principle to unbounded domains. As an application, examples of complex interpolation then are given in Exercises 39 and 40. 

Exercise 36. Suppose that $\Omega = \{ x + i y ; ~ | x | < \pi / 2 \} , ~ f \in A ( \Omega ) \cap C ( \overline { { \Omega } } )$ $| f ( z ) \rangle \leq \exp ( A \exp \alpha | y | )$ ) for som $\alpha < 1 , A < \infty$ , and that $| f | \leq 1$ on aft. Show that $| f | \leq 1$ in Q. Hint: 

(a) Let $h _ { \epsilon } ( z ) = \exp ( - 2 \epsilon \cos \beta z )$ , where $\alpha < \beta < 1$ Show that I $| h _ { \epsilon } | < 1$ on ${ \overline { { \Omega } } } .$ (b) Show that 

$$
\left| f (z) h _ {\epsilon} (z) \right| \leq \exp \left(A e ^ {\alpha | y |} - \epsilon \delta \left(e ^ {\beta y} + e ^ {- \beta y}\right)\right)
$$

on $\overline { { \Omega } }$ for $\delta = \cos \beta \pi / 2$ 

(c) Show by the maximum principle that $| f h _ { \epsilon } | \leq 1$ on some large rectangle with corners a $\pm \pi / 2 \pm i y _ { 0 }$ 

(d) Conclude that $| f | \le 1$ in ft. 

Exercise 37. Le $\Omega \ = \ \{ z ; \ | \arg z | \ < \ \alpha \} , \ f \ \in \ A ( \Omega ) \cap C ( \widetilde { \Omega } )$ . Find a boundedness assumption on f which implies that $| f | \le 1$ in $\Omega \ { \mathrm { i f } } \ s { \mathrm { u p } } _ { \partial \Omega } \left| f \right| \leq$ 1. 

Exercise 38. Suppose tha $\Omega = \{ x + i y ; a < x < b \} , f \in A ( \Omega ) \cap C ( \overline { { \Omega } } )$ and that $| f | \leq C$ in 1. Let $M ( x ) = { \tt s u p } _ { y \in { \mathbb { R } } } | f ( x + i y ) |$ . Show that 

$$
M ^ {b - a} (x) \leq M (a) ^ {b - x} M (b) ^ {x - a}, \quad a <   x <   b.
$$

Hint: 

(a) First suppose tha $M ( a ) = M ( b ) = 1$ nd verify the statement in this case. 

(b) Let $g ( z ) = M ( a ) ^ { \frac { b - z } { b - a } } M ( b ) ^ { \frac { z - a } { b - a } }$ and apply (a) to $\pmb { f } ( \pmb { z } ) / \pmb { g } ( \pmb { z } )$ 

Exercise 39. Suppose that $\pmb { \mu }$ nd A are (reasonable) positive measures on two measurable spaces, and suppose that T is a linear operator $L ^ { 1 } ( \mu ) \to$ $L ^ { \infty } ( \lambda )$ ),and $L ^ { 2 } ( \mu ) \overset { } { \underset { } { \longrightarrow } } L ^ { 2 } ( \lambda )$ ) such that $\| T f \| _ { \infty } \leq M \| f \| _ { 1 } \mathrm { \ a n d \ } \| T f \| _ { 2 } \leq \| f \| _ { 2 }$ Then $T \colon L ^ { p } ( \mu ) \to L ^ { q } ( \lambda )$ for $1 < p < 2$ and $\| T f \| _ { q } \le M ^ { \frac { 2 - p } { p } } \| f \| _ { p }$ (if q is the dual index). Hint: 

(a) It is enough to show: 

$$
\left| f (T f) g d \lambda \right| \leq M ^ {\frac {2 - p}{p}} \quad \forall \quad \text { simple } \quad f, g \quad \text { with } \quad \| f \| _ {p} = \| g \| _ {p} = 1.\tag{*}
$$

(A function is simple if it is a finite sum $\sum \alpha _ { j } \chi _ { E _ { j } }$ ;, where $\pmb { { \cal E } } _ { j }$ are measurable and have finite measures.) 

(b) To show (*), let $( f , g$ simple) 

$$
\phi (z) = \int | g | ^ {z p - 1} g T (| f | ^ {z p - 1} f) d \lambda .
$$

Show that $\phi ( z )$ ) is an entire function, apply Exercise 38 wit $a = 1 / 2$ and $b = 1$ , and draw the conclusion that (*) holds. 

Exercise 40. Let $\begin{array} { r } { \hat { f } ( n ) = ( 1 / 2 \pi ) \int _ { 0 } ^ { 2 \pi } f ( t ) \mathrm { e } ^ { - i n t } d t } \end{array}$ for $f \in L ^ { p } ( T )$ Show the Hausdorff--Young inequality 

$$
\left(\sum_ {- \infty} ^ {\infty} | \hat {f} (n) | ^ {q}\right) ^ {1 / q} \leq \left(\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (t) | ^ {p} d t\right) ^ {1 / p}, \quad 1 <   p <   2.
$$

Exercise 41. Show: If $\Omega \subsetneq \mathbb { C }$ is arbitrary, $f \in A ( \Omega ) \cap C ( \overline { { \Omega } } ) , | f | \leq 1$ on 852, an $| f | \leq M$ in 52 for some M, then $| f | \leq 1$ in H. Hint: 

a) Show that one may assume that $U \cap \Omega = \emptyset .$ 

b) Take ${ \pmb a } \in \pmb { \Omega }$ and apply the maximum principle o $f ^ { n } ( z ) / z$ 

## Notes

Most of the material in this chapter is classical. For historical remarks about the notion of analytic function, see [Hi]. 

Notice that the homology variant of Cauchy's theorem (Theorem 3.3) follows from Cauchy's formula and hence in turn from Green's formula in a trivial case. 

Exercises 12-17 exemplify the calculus of residues. For hints and further examples, see an elementary book on complex analysis. 

The formula in Exercise 31 is called Hermite's formula, and it is fundamental in complex approximation theory. 

The technique used in Exercise 39 is called complex interpolation. More about this can be found in [S-W]. 

# Properties of Analytic Mappings

## §1. Conformal Mappings

We now will concentrate on the aspect of analytic functions as mappings from domains in $\Re ^ { 2 }$ 2 int $\Re ^ { 2 }$ R2. For an arbitrar $C ^ { 1 }$ 1 mapping the relation 

$$
f (a + z) - f (a) = \frac {\partial f}{\partial z} \Big | _ {a} z + \frac {\partial f}{\partial \bar {z}} \Big | _ {a} \bar {z} + o (| z |)
$$

means that the derivative $D f | _ { \alpha }$ a o $f$ at a is the real linear mapping 

$$
z \mapsto \left. \frac {\partial f}{\partial z} \right| _ {a} z + \left. \frac {\partial f}{\partial \bar {z}} \right| _ {a} \bar {z}.\tag{1.1}
$$

In particular, if $( \partial f / \partial { \bar { z } } ) | _ { \alpha } = 0 ,$ then $D f | _ { \alpha }$ is just multiplication by the complex numbe $f ^ { \prime } ( a ) = ( \partial f / \partial z ) | _ { a }$ and hence nonsingular if (and only if) $\pmb { f } ^ { \prime } ( \pmb { a } ) \neq \mathbf { 0 }$ . The determinant o $z \mapsto f ^ { \prime } ( a ) z$ s equal to $\widetilde { | f ^ { \prime } ( a ) | ^ { 2 } }$ exercise!). 

1.1 Proposition. Suppose that $f \in A ( \Omega )$ and ${ f ^ { \prime } } ( \alpha ) \neq 0$ Then there are neighborhoods V and W of a and ${ f } ( \alpha )$ ), respectively, such that f maps V bijectively onto W. Moreover, the inverse g is i $A ( W )$ ) an $g ^ { \prime } ( f ( z ) ) =$ $1 / f ^ { \prime } ( z )$ 

Proof. By the inverse function theorem there are open sets V and $W$ such that f maps V bijectively onto W and the inverse $g \in C ^ { 1 } ( W )$ ). Thus, $g ( f ( z ) ) = z$ in V, and differentiation of this equality with respect t $\partial / \partial z$ and $\partial / \partial { \bar { z } }$ yields the remaining statements. □ 

A proof without any reference to the inverse function theorem is outlined in Exercise 23 in Ch. 1. 

Now we are going to show th ${ f ( \Omega ) }$ l) is open $f \in A ( \Omega )$ ) and f is nonconstant (on each component of 52). We first consider the function $\pi _ { m } ( z ) = z ^ { m } , m > 0 . \ \operatorname { I f } \ 0 \in \pi _ { m } ( \Omega )$ then 0 is an interior point in $\pi _ { m } ( \Omega )$ sinc $D ( 0 , r ^ { m } ) \ = \ \pi _ { m } ( D ( 0 , r ) ) \ \subset \ \pi _ { m } ( \Omega )$ ) for som $\pmb { r } > \mathbf { 0 }$ , and any other $w \in \pi _ { m } ( \Omega )$ is an interior point by Proposition 1.1. A general analytic f can be represented as a composition, as the following result illustrates. 

1.2 Theorem. Suppose that St is connected and $f \in A ( \Omega )$ is nonconstant. Let m be the order of the zero o $f - f ( \alpha )$ at $z = \pmb { \alpha } \in \Omega$ . Then there is a neighborhood V of a, $\phi \in A ( V )$ ) an $\mathbf { \nabla } \mathbf { r } > \mathbf { 0 }$ such that 

(a) $f ( z ) = f ( a ) + ( \phi ( z ) ) ^ { m }$ in V. 

(b) $\phi ^ { \prime } \neq 0$ n V and q $\phi \colon V \to D ( 0 , r )$ is a bijection. 

Thus, $f - f ( a ) = \tau _ { m }$ o 0 in V, and hence $\pmb { f }$ is an m-to-one mapping from $V \setminus \{ a \}$ to $\{ 0 < | w - f ( a ) | < r ^ { m } \}$ . In particular, $\pmb { f } ( \pmb { a } )$ is an interior point in ${ f ( \Omega ) }$ 

Proof of Theorem 1.2. We may assume that 1z is convex and that $f ( z ) \neq$ ${ f } ( a )$ in c \ {a}. Then $f ( z ) \ : - \ : f ( a ) = ( z - a ) ^ { m } g ( z )$ n 1z where $\pm \nobreakspace 0 \nobreakspace$ According to Lemma 3.1 in Ch. 1, there is a function h such that $\boldsymbol { h } ^ { m } = \pmb { g }$ If we tak $\phi = ( z - a ) h ( z )$ , then (a) holds. Since $\phi ( { \pmb a } ) = { \bf 0 }$ and $\phi ^ { \prime } ( { \pmb { a } } ) \neq 0$ Proposition 1.1 provides a neighborhood V of a such that (b) also holds. 0 

Suppose that f is a mapping from an open set c in the plane. If there is an $\mathbf { e } ^ { i \phi } \in T$ such that 

$$
\lim _ {r \searrow 0} \frac {f (a + r e ^ {i \theta}) - f (a)}{| f (a + r e ^ {i \theta}) - f (a) |} = e ^ {i \theta} e ^ {i \phi} = e ^ {i (\theta + \phi)}
$$

for al $\theta ,$ , we say that f preserves angles at a. This means that two half-lines from a meeting at an angle 0 are mapped onto two curves meeting at the same angle at ${ f } ( a )$ , and that the orientation is preserved. 

Definition. If f preserves angles at each point, it is called a conformal mapping. 

If f is differentiable at a and $d f | _ { a } \neq 0 ( { \mathrm { i . e . ~ } } D f | _ { a } \neq 0 )$ , then f preserves angles at a if and only if the mapping (1.1) does, and this in turn happens if and only if $( \partial f / \partial { \bar { z } } ) | _ { a } = 0$ (exercise!). Notice, however, that for example $z \mapsto z | z |$ preserves angles at 0 even though the derivative vanishes. Hence any $f \in A ( \Omega )$ with a nonvanishing derivative is a conformal mapping. Conversely, if f is a conforma $C ^ { 1 }$ 1 mapping, it follows th $\partial f / \partial { \bar { z } } = 0$ where $D f \neq 0$ 0, and therefor $\partial f / \partial { \bar { z } } \equiv 0$ in 0, i.e., f is analytic. However, if $\pmb { f }$ is analytic and has a zero of order m > 1 at a, then it follows from Theorem 1.2 tha $f$ blows up angles rn times sin $z \mapsto z ^ { m }$ does. Thus we have proved the following proposition. 

1.3 Proposition. $I f \in A ( \Omega )$ and ${ f } ^ { \prime } \neq 0$ , then f is a conformal mapping. Conversely, if f is a conforma $C ^ { 1 }$ 1 mapping in c, then f is analytic and ${ f ^ { \prime } \ne 0 }$ 

Two domains 0 and $\pmb { \Omega } ^ { \prime }$ in C are conformally equivalent if there is a $\phi \in$ $A ( \Omega )$ that maps Sl bijectively onto $\pmb { \Omega } ^ { \prime }$ '. We then find tha $\phi ^ { - 1 } \in A ( \Omega ^ { \prime } )$ and both 0 and 45-1 are conformal mappings. If 11 is conformally equivalent to $\phi$ $\phi ^ { - 1 }$ $\pmb { U } ,$ , then S2 is homeomorphic to U and hence simply connected. Conversely, we have 

1.4 The Riemann Mapping Theorem. If $I f \Omega \subset \mathbb { C }$ simply connected and $\mathbb { C } \setminus \Omega$ is nonempty, then c2 is con formally equivalent to $\boldsymbol { \upsilon }$ 

It follows from Liouville's theorem that C is not conformally equivalent to U. The Riemann mapping theorem makes it possible to reduce certain problems in simply connected domains into corresponding problems in U. We postpone the proof for a while and begin by studying conformal mappings of U onto itself. To this end we need 

1.5 Schwarz' Lemma. Suppose that $f \in A ( U ) , | f ( z ) | \leq 1$ , and $\pmb { f } ( \mathbf { 0 } ) = \mathbf { 0 }$ Then 

$$
| f (z) | \leq | z |, \quad z \in U\tag{1.2}
$$

and 

$$
\left| f ^ {\prime} (0) \right| \leq 1.\tag{1.3}
$$

If equality holds in (1.3) or for some z in (1.2), then $f ( z ) = \lambda z$ for some $\lambda \in \pmb { T }$ 

Proof. Set ${ f _ { r } ( z ) = f ( r z ) }$ or $\pmb { r } < 1$ Then $f _ { r } ( z ) / z$ s in $\pmb { A } ( U ) \cap \pmb { C } ( \overline { { U } } )$ , and by the maximum principle 

$$
\left| f _ {r} (z) / z \right| \leq \sup _ {| \zeta | = 1} \left| f _ {r} (\zeta) / \zeta \right| \leq 1, \quad z \in U,
$$

i.e., $| f _ { r } ( z ) | \leq | z |$ . Letting r tend to 1 we get (1.2) and thereby (1.3).Observe tha $g ( z ) = f ( z ) / z \ ( g ( 0 ) = f ^ { \prime } ( 0 ) )$ s in $\pmb { A } ( U )$ nd that $| \pmb { g } ( z ) | \leq 1$ If $| \pmb { g } ( z ) | = 1$ 1 for som $z \in U$ , then $\pmb { g } ( \pmb { z } ) = \lambda$ for some $\lambda \in \pmb { T }$ , again accordingto the maximum principle. 口

Exercise 1. Suppose that $f \in A ( U ) , \vert f ( z ) \vert \leq 1$ , and that $\pmb { f } ( \pmb { z } )$ has a zero of order m at 0. Show that $| f ( z ) | \leq | z | ^ { m }$ . What happens if there is equality? 

A bijective conformal mapping of 1 onto itself is called an automorphism. The set of automorphisms of ft is a group under composition. 

1.6 Automorphisms of U. For $\pmb { \alpha } \in \pmb { U }$ we let 

$$
\phi_ {\alpha} (z) = \frac {z - \alpha}{1 - \bar {\alpha} z}.
$$

Then $\phi _ { \alpha }$ is analytic in the entire plane except for a pole at. $1 / \bar { \alpha }$ which is outside $\overrightharpoon { \pmb { U } }$ . For $| z | = 1$ we have $| z - \alpha | = | \tilde { z } - \tilde { \alpha } | | z | = | 1 - \tilde { \alpha } z |$ , and therefore $_ { T }$ is mapped into itself, and hence by the maximum modulus principle U is mapped into itself (this also follows from the elementary inequalit $| z - \alpha | \leq | 1 - \bar { \alpha } z |$ fo $z \in U )$ . However, since $\phi _ { \alpha } \circ \phi _ { - \alpha } ( z ) = z$ (check!), $\phi _ { \alpha }$ a actually maps T onto itself and U onto itself bijectively. For $_ { T }$ any $\lambda \in T$ and $\pmb { \alpha } \in U$ we have that $\psi ( z ) = \lambda \phi _ { \alpha } ( z )$ is an automorphism o $\boldsymbol { \upsilon }$ . We claim that every automorphism is of this form. In fact, if $\pmb { f } ( \pmb { z } )$ is an automorphism, the $\pmb { f } ( \pmb { \alpha } ) = \mathbf { 0 }$ for som $\alpha \in U$ , and thu $g = f \circ \phi _ { - \alpha }$ is an automorphism such that $\pmb { g } ( \mathbf { 0 } ) = \mathbf { 0 }$ Hence, by Schwarz' lemma, $| g ( z ) | \leq | z |$ However $\pmb { g } ^ { - 1 }$ is also an automorphism, and therefore $| z | \leq | g ( z ) |$ I. Hence, $| g ( z ) | = | z |$ j and thu $g ( z ) = \lambda z$ z for som $\lambda \in { \cal T } , \mathrm { i . e . } , f = \lambda \phi _ { \alpha }$ 

Exercise 2. Suppose that $\psi : \Omega \to U$ a bijective analytic mapping. Show that any automorphism of Sl has the form $\psi ^ { - 1 } ( \lambda \phi _ { \alpha } \circ \psi )$ ). Also show that if $a , b \in \Omega$ l, then there is an automorphism such tha $\begin{array} { r } { { \pmb g } ( { \pmb a } ) = { \pmb b } } \end{array}$ , i.e., the automorphism group is transitive. 

Let us now consider the class E of analytic functions that map $\pmb { U }$ into $\boldsymbol { \tau }$ . For a given $\pmb { \alpha } \in \pmb { U }$ we want to optimize $| g ^ { \prime } ( \alpha ) |$ . If $\pmb { \mathscr { g } } \in \Sigma$ then Schwarz' lemma applies to $f = \phi _ { g ( \alpha ) } \circ g \circ \phi _ { - \alpha } , { \mathrm { g i v i n g ~ } } | f ^ { \prime } ( 0 ) | \leq 1$ , and equality holds if and only if $f ( w ) = \lambda \bar { w } , \mathrm { i . e . , } g ( z ) = \phi _ { - g ( \alpha ) } ( \lambda \phi _ { \alpha } ( z ) )$ . However, 

$$
f ^ {\prime} (0) = \phi_ {g (\alpha)} ^ {\prime} (g (\alpha)) g ^ {\prime} (\alpha) \phi_ {- \alpha} ^ {\prime} (0) = (1 - | g (\alpha) | ^ {2}) ^ {- 1} g ^ {\prime} (\alpha) (1 - | \alpha | ^ {2}),
$$

giving 

$$
\left| g ^ {\prime} (\alpha) \right| \leq \frac {1 - | g (\alpha) | ^ {2}}{1 - | \alpha | ^ {2}}.
$$

Summing up, we get: If ${ \pmb g } \in { \pmb \Sigma }$ , then 

$$
\left| g ^ {\prime} (\alpha) \right| \leq \frac {1}{1 - | \alpha | ^ {2}},
$$

and the maximum is attained if and only i $g ( z ) = \lambda \phi _ { \alpha } ( z )$ ). In particular, any optimizing g is automatically bijective and $\pmb { g } ( \pmb { \alpha } ) = \pmb { 0 }$ 

Exercise 3. Suppose that Sl is conformally equivalent to the unit disk. Let E be the set of all $f \in A ( \Omega )$ with $| f ( z ) | < 1$ and fi $\alpha \in \Omega$ . Show that there is an $f \in \Sigma$ such that $| f ^ { \prime } ( \alpha ) | = \operatorname* { s u p } _ { g \in \Sigma } | g ^ { \prime } ( \alpha ) |$ I, and that this $\pmb { f }$ is a bijective mapping of Cl onto U with $\pmb { f } ( \pmb { \alpha } ) \overset { = } { = } \mathbf { 0 }$ 

Hence, if there is any analytic bijective mapping of Cl onto $\pmb { U }$ , one can find such a mapping by optimizin $| f ^ { \prime } ( \alpha ) |$ . This is the idea behind the proof of the Riemann mapping theorem. However, to carry out the proof we need some further preparations. 

Definition. A set ${ \Phi } \subset A ( \Omega )$ is called a normal family if any sequenc $f _ { n }$ from $\Phi$ has a subsequence that converges u.c. in Cl (the limit function is not necessarily in '1). Sometimes it is convenient to make the definition less restrictive and accept subsequences that tend to oc u.c. For our purposes one can adopt either definition. 

1.7 Proposition. I ${ \cal { I } } f \Phi \subset { \cal { A } } ( \Omega )$ d 4) is uniformly bounded on compacts, then it is a normal family. 

Proof. It follows from Proposition 1.8 of Ch. 1 that the gradients of the functions in $\Phi$ are uniformly bounded on compacts and hence $\Phi$ is equicontinuous on compacts. The conclusion then follows from the Arzela-Ascoli theorem. 

1.8 Lemma. If S2 is connecte $f _ { n } \in A ( \Omega ) , f _ { n } \to f \ u . c .$ , all $f _ { n }$ are injective, and f is not constant, then f is also injective. 

Proof. Take ${ \pmb { a } } \in { \pmb { \Omega } }$ and observe that $g _ { n } ( z ) = f _ { n } ( z ) - f _ { n } ( a )$ are nonvan-ishing i $\Omega \setminus \{ \alpha \}$ } and th $g _ { n } \to f - f ( a ) \equiv g { \mathrm { ~ u . c } }$ Since g is nonconstantand $\Omega \setminus \{ \alpha \}$ is connected, g is also nonvanishing in $\Omega \setminus \{ a \}$ (this follows forinstance from the maximum theorem or Rouche's theorem; cf. Exercise 25of Ch. 1) and hence $g ( z ) \neq g ( a ) { \mathrm { ~ i f ~ } } z \neq a$ 口

1.9 Proposition. If 0 is simply connected, then eac $f \in A ( \Omega )$ has a primitive, and hence each non vanishing $f \in A ( \Omega )$ has a logarithm. 

Proof. Take $\alpha \in \Omega$ and define 

$$
F (z) = \int_ {\Gamma_ {z}} f d \zeta ,
$$

where $\Gamma _ { z }$ is a curve from a to z; since 0 is simply connected, $F ( z )$ is independent of the choice o $\Gamma _ { z } \ \mathrm { ( w h y ? ) }$ ). As in the proof of Morera's theorem, it follows tha $F ^ { \prime } = f$ The last claim then follows; cf. Lemma 3.1 in Ch. 1. 

Proof of the Riemann Mapping Theorem. Let E be the set of al $f \in$ $\pmb { A } ( \Omega )$ that are injective (or univalent) and map S2 into U. By assumption there is some w $\in \mathbb { C } \setminus \Omega ,$ , and since S2 is simply connected, there is, by Propositio $1 . 9 , \mathrm { ~ a ~ } \phi \in { \cal A } ( \Omega )$ such that $\phi ^ { 2 } ( z ) = z - w$ . If $\phi ( z _ { 1 } ) = \pm \phi ( z _ { 2 } )$ then $z _ { 1 } = z _ { 2 }$ and therefore 0 is injective and $\phi ( z _ { 1 } ) \neq - \phi ( z _ { 2 } )$ ). Since $\phi ( \Omega )$ is open, it contains a dis $D ( \pmb { \alpha } , \pmb { r } )$ r) wi $0 < r < | \alpha |$ ai. Thu $D ( - \alpha , r ) \cap \phi ( \Omega ) = \emptyset$ and therefore $\psi = r / ( \phi + \alpha ) \in \Sigma ;$ hence E is nonempty. 

Choose $\alpha \in \Omega$ . The next step consists in proving that if $\psi \in \Sigma$ and $\psi ( \Omega )$ is not the entire U, then there is a $\tilde { \psi } \in \Sigma$ such that 

$$
| \tilde {\psi} ^ {\prime} (\alpha) | > | \psi^ {\prime} (\alpha) |.\tag{1.4}
$$

To this end take $\beta \in U \setminus \psi ( \Omega )$ hen O $\phi _ { \beta } \circ \psi \in \Sigma ^ { }$ s nonvanishing in $\Omega ,$ and therefore there is a $g \in A ( \Omega )$ such that $g ^ { 2 } = \phi _ { \beta } \circ \psi \in \Sigma$ However, g is injective (why?) and therefore $\tilde { \psi } = \phi _ { g ( \alpha ) } \circ g \in \Sigma$ . If $\pi ( z ) = z ^ { 2 }$ , then $\psi = \phi _ { - \beta } \circ \pi \circ \phi _ { - g ( \alpha ) }$ ) $\tilde { \psi }$ i and therefore $\psi ^ { \prime } ( \stackrel { \cdot } { \alpha } ) \stackrel { \cdot } { = } ( \phi _ { - \beta } \circ \pi \circ \phi _ { - g ( \alpha ) } ) ^ { \prime } ( 0 ) \bar { \psi } ^ { \prime } ( \alpha )$ but since $\phi _ { - \beta } \circ \dot { \pi } \circ \phi _ { - g ( \alpha ) } ; U  U$ is not injective, the modulus of its derivative at 0 is less than one, and hence (1.4) follows. 

Now only the "soft" part remains. Let $\eta _ { \mathbf { \Omega } } = \mathbf { s u p } _ { \psi \in \Sigma } | \psi ^ { \prime } ( \alpha ) |$ . It followsfrom the above that $\psi \in \Sigma$ is onto U if $| \psi ^ { \prime } ( \alpha ) | = \eta$ (note that 7 $\pmb { \eta } > \mathbf { 0 }$ sinceE is nonempty and that $\eta < \infty$ ince E is uniformly bounded). Choosea sequenc $\psi _ { n }$ i from E such that $| \psi _ { n } ^ { \prime } ( \alpha ) |  \eta .$ By Proposition 1.7, E isa normal family, and hence we can extract a subsequence (which we alsodenote $\psi _ { n } )$ ) that converges u.c. to some i . Since $| { \pmb { \psi } } ^ { \prime } ( { \pmb { \alpha } } ) | = \eta > { \bf 0 } .$ , 0 is non-constant and hence injective by Lemma 1.8. Since $\psi _ { n } ( \Omega ) \subset U , \psi ( \Omega ) \subset \overline { { U } }$ but $\psi ( \Omega )$ is open and therefore $\psi ( \Omega ) \subset U$ . Thus, we have found a $\psi \in \Sigma$ with optimal derivative, and by the preceding step it must be surjective;hence, the theorem is proved. 口

## §2. The Riemann Sphere and Projective Space

We compactify the plane C by adjoining a point oo so that the disks $D ( \infty , r ) \ = \ \{ | z | \ > \ r \} \cup \{ \infty \}$ constitute a basis of neighborhoods at oo and denote it $\pmb { \mathbb { P } }$ the one-dimensional (complex) projective space. By the mapping 

$$
\Phi (r e ^ {i \theta}) = (1 + r ^ {2}) ^ {- 1} (2 r \cos \theta , 2 r \sin \theta , r ^ {2} - 1), \quad \Phi (\infty) = (0, 0, 1),
$$

we can identify $\pmb { \mathbb { P } }$ with the sphere $S ^ { 2 }$ in $\Re ^ { 3 }$ . We leave it as an exercise to verify that 4) is indeed a homeomorphism and to find out its geometrical meaning. 

In $D ( \infty , 0 ) , w = 1 / z$ is continuous. By taking w as a complex coordinate we can define such concepts as analyticity, zero, removable singularity, pole, and essential singularity in this set. This is consistent since in the set $0 < | z | < \infty$ , the function $\textstyle f ( z )$ is analytic if and only i $z \mapsto f ( 1 / z )$ is, and so on. Thus, from the point of view of the $\pmb { z }$ coordinate, a functio $\pmb { f }$ defined in $D ( \infty , \pmb { r } )$ is analytic i $z \mapsto f ( 1 / z )$ ) is analytic in $D ( 0 , 1 / r )$ , and it has a zero at oc if and only if $\mapsto f ( 1 / w )$ has a zero at ${ \pmb w } = { \bf 0 }$ and so on. Sinc $\pmb { f }$ is meromorphic i $\Omega \subset \mathbb { P }$ if and only if locally eithe $\pmb { f }$ f or $1 / f$ is analytic, a meromorphic function in SI is just an analytic mapping from SI to P. 

2.1 Remark. Topologically, P is just S $S ^ { 2 }$ ia the homeomorphism (D. Anyway, we prefer the notion P since it emphazises the complex structure, even though it is often practical to keep in mind the geometrical picture of the sphere, which in this context is referred to as the Riemann sphere. Moreover, even though $\mathbb { P }$ is invariant in a certain sense (see Exercise 32), we mostly think of it as an extension of the usual complex plane, so that for instance the points 0, 1, and oo have a specified meaning. 

2.2 Remark. If w ${ \pmb w } = \phi ( { \pmb z } )$ a bijective analytic function in S $\Omega ,$ then concepts like analyticity, pole of order m, essential singularity as well as others can be defined just as well with respect to the coordinate w. This immediately follows from the chain rule. However, the value of the residue at a point depends on the particular choice of coordinate. 

To clarify at this point, recall that any 1-form can be written uniquely as $f d z + g d { \bar { z } }$ . This decomposition is invariant under any analytic change of coordinate. The first term is a (1,0) -form and the other one a $( 0 , 1 ) \Join$ 

Since integration along a curve is intrinsically defined for 1-forms, it follows from the definition (cf. formula (2.4) of Ch. 1) that the value of the residue at some point a is invariantly defined for the meromorphic (1, 0)- form $\pmb { f } ( z ) d z$ . (In the same way, the value of the derivative of an analytic $\pmb { f }$ at a certain point depends on the choice of coordinate, whereas the form $d f = f ^ { \prime } ( z ) d z$ s invariantly defined.) For instance, $\pmb { d z }$ s a meromorphic form with residue 0 at infinity, whereas the form $\scriptstyle { d z / z }$ has residue 1 at the origin and -1 at $\infty$ . It is easily verified (exercise!) that if f is a globa meromorphic form on $\mathbb { P } ,$ , then the sum of all of its residues is 0. 

Since $\mathbb { P }$ is compact, any global analytic function o $\pmb { \mathrm { p } }$ must attain its maximum at some interior point and hence by the maximum principle $\pmb { f }$ is constant, since $\mathbb { P }$ is connected. However, there are nontrivial meromorphic functions on P. By the compactness of P a meromorphic function $\pmb { f }$ has just a finite number of poles. Let $l ( z )$ be the sum of the principal parts at these points. Recall that the principal part at a point a $\in \mathbb { C }$ is the "negative part" of the Laurent expansion with respect to z at this point. If oo is a pole, we take instead the principal part with respect to $\pmb { w } = 1 / z$ Then $f - l$ s analytic on $\mathbb { P }$ and hence constant. Therefore $f = l + { \mathbf { c } }$ is rational, and we obtain the partial fraction decomposition 

$$
f (z) = p (z) + \sum_ {k = 1} ^ {m} \sum_ {j = 1} ^ {n (k)} \frac {\mathrm{c} _ {j k}}{(z - a _ {k}) ^ {j}},
$$

where ${ \pmb n } ( k )$ is the order of the pole in $\pmb { a } _ { \pmb { k } }$ and $_ p$ is a polynomial $( { \pmb p } - { \pmb p } ( { \bf 0 } )$ is the principal part at oo). 

2.3 Example. We now can give a new approach to Louiville's theorem. If $\pmb { f } ( z )$ is an entire function that is $O ( | z | ^ { m } )$ when $| z | \to \infty$ then it has a pole of order at most m at $\infty$ . Therefore, there is a polynomial $p ( z )$ of degree at most m (the principal part at oo with respect to $\pmb { w } = 1 / z )$ such that $\pmb { f } ( \pmb { z } ) - \pmb { p } ( \pmb { z } )$ is analytic at oo and hence constant by the maximum principle, so ${ \pmb f } ( { \pmb z } ) = { \bf c } + { \pmb p } ( { \pmb z } )$ 

2.4 Example. Let us determine all automorphisms of the entire plane. Certainly any affine mappin $z \mapsto a z + b$ is an automorphism of $\mathbb { C }$ , and in fact all automorphisms are of this kind. In fact, if f is an automorphism, then it has an isolated singularity at $\infty ;$ but since f is injective and open, it follows that there is some punctured neighborhood of oo where $\pmb { f }$ avoids the open set $f ( U )$ ). Thus, it follows from Proposition 2.10 in Ch. 1 tha the singularity is a pole (or removable). By Louiville's theorem then f is a polynomial and hence linear because of its injectivity. 

Let M be the set of all linear fractions, 

$$
\phi (z) = \frac {a z + b}{c z + d},
$$

where ad $\neq b c .$ . Each $\phi \in M$ is an analytic bijective mapping from $\mathbb { P }$ to $\mathbb { P } _ { : }$ and one easily checks that M is closed under composition and that each $\phi \in M$ has an inverse in M, i.e., M is a group. 

Exercise 4. Show that if a $\alpha , \beta , \gamma$ are three different points on $\mathbb { P } _ { : }$ , there is a unique $\phi \in M$ such that $\phi ( \alpha ) = 0 , \phi ( \beta ) = 1$ and $\phi ( \gamma ) = \infty$ 

Exercise 5. Show that $\phi \in M$ aps "circles" onto "circles," if "circle" means circle or line in $\mathbb { C } .$ 

2.5 Automorphisms of P. We claim that M is precisely the automorphism group of P. To begin with, assume that $g \colon { \mathbb { P } }  { \mathbb { P } }$ is an automorphism such that $g ( 0 ) = 0 , g ( 1 ) = 1$ and $g ( \infty ) = \infty$ . We already know that g must be rational, and since it has no pole in C, it is a polynomial. Since it is injective, it then must be a linear polynomial, and thus $ \mathfrak { g } ( z ) ~ = ~ z$ since $g ( { \bf 0 } ) = { \bf 0 }$ and $g ( 1 ) = 1$ Now if $\pmb { f } \colon \mathbb { P }  \mathbb { P }$ is any automorphism, we can compose it with a linear fraction $\phi$ such that $\pmb { \mathscr { g } } = \phi \circ \pmb { f }$ has 0, 1, and oo as fixed points. However, the $\phi \circ f$ is the identity and therefore $f = \phi ^ { - 1 } \in M$ 

A further discussion about IP and its automorphism group M is outlined $\mathbb { P }$ in the exercises. 

## §3. Univalent Functions

Suppose that f is analytic i $U , \ f ( 0 ) \ = \ 0 ,$ , and $f ^ { \prime } ( 0 ) ~ = ~ 1$ Then we know from Proposition 1.1 that $f ( U )$ contains a neighborhood of the origin. Is there a constant r such tha $r U \subset f ( U )$ for all such $f ?$ Without further restrictions on f the answer is no. For instance, the function $\pmb { f }$ $f _ { \epsilon } ( z ) = \epsilon ( \exp ( z / \epsilon ) - 1 )$ satisfies these requirements, but the point -e is not $- \epsilon$ contained in $f _ { \epsilon } ( U )$ ). However, if we impose the extra condition that f be $\pmb { f }$ injective, or univalent, then the situation is different. The principal result is Koebe's theorem. 

Definition. Let S be the class of injective analytic functions in U with $\pmb { U }$ $\pmb { f } ( \mathbf { 0 } ) = \mathbf { 0 }$ and $f ^ { \prime } ( 0 ) = 1$ 

Notice that each $\pmb { f } \in \mathcal { S }$ s a conformal equivalence from $\pmb { U }$ to its image $f ( U )$ 

3.1 Theorem (Koebe's Theorem). If $\pmb { f } \in \mathcal { S }$ then 

$$
f (U) \supset D (0, 1 / 4).
$$

The main tool in the proof of Koebe's theorem is a result referred to as the area theorem. In the proof we use the following simple observation. 

Exercise 6. If $\omega$ is a bounded domain with $C ^ { 1 }$ boundary, then 

$$
\int_ {\partial \omega} \bar {z} d z = 2 i \int_ {\omega} d \lambda (z).
$$

3.2 Theorem (The Area Theorem). Suppose that 

$$
h (z) = \frac {1}{z} + c _ {0} + c _ {1} z + c _ {2} z ^ {2} + c _ {3} z ^ {3} + \dots
$$

is analytic and injective for $0 < | z | < 1$ . Then 

$$
\sum_ {1} ^ {\infty} n \left| c _ {n} \right| ^ {2} \leq 1.
$$

Notice that if h is as in the theorem and avoids the valu ${ \pmb { a } } ,$ a, the $1 / ( h ( z ) -$ ${ \pmb a } ) \in \mathcal { S }$ . Conversely, i $f \in { \mathcal { S } }$ , then $h = 1 / f$ atisfies the hypothesis of the theorem. 

Proof. Take $\textit { \textbf { r } } < 1$ . Since h is injective and analytic, it is actually an orientation preserving diffeomorphism from $\pmb { U }$ to a certain subset of $\pmb { \mathbb { P } }$ containing $\infty ;$ hence $V _ { r } = \mathbb { P } \backslash h ( \overline { { D ( 0 , r ) } } )$ ) is a an open subset of the plane whose boundary is parametrized by $\displaystyle \gamma \colon \theta \mapsto h ( r e ^ { i \theta } )$ ) an $\pmb \theta$ runs from $2 \pi$ to 0 (sic!). In virtue of the preceding exercise, the area of $V _ { r }$ is 

$$
A _ {r} = \frac {1}{2 i} \int_ {\gamma} \bar {w} d w = - \frac {1}{2 i} \int_ {0} ^ {2 \pi} \overline {{h (r e ^ {i \theta})}} h ^ {\prime} (r e ^ {i \theta}) i r e ^ {i \theta} d \theta .\tag{3.1}
$$

A simple calculation gives that 

$$
\overline {{h (r e ^ {i \theta})}} h ^ {\prime} (r e ^ {i \theta}) r e ^ {i \theta} = - \frac {1}{r ^ {2}} + (| c _ {1} | ^ {2} + 2 | c _ {2} | ^ {2} + 3 | c _ {3} | ^ {2} + \dots) r ^ {2} + \dots ,
$$

where the dots at the end denote terms with nonzero integer powers of $e ^ { i \theta }$ Since $\begin{array} { r } { \int _ { 0 } ^ { 2 \pi } e ^ { i m \theta } d \theta = 0 } \end{array}$ for m $\neq 0$ 0, (3.1) implies that 

$$
0 \leq A _ {r} = \pi \left(\frac {1}{r ^ {2}} - \sum_ {1} ^ {\infty} n | c _ {n} | ^ {2} r ^ {2}\right).
$$

The desired result is obtained by letting r tend to 1. 

Notice that equality in the area theorem means that the intersection of the sets V, is a zero set, i.e., h attains almost all values. The theorem $V _ { r }$ implies in particular that $| \mathbf { c } _ { 1 } | \le 1$ . If we have $| \mathbf { c } _ { 1 } | = 1$ 1, then $\mathbf { c } _ { k } = 0$ for $k > 1$ and hence 

$$
h (z) = \frac {1}{z} + c _ {0} + e ^ {i \theta} z.
$$

This function is actually injective (verify!) and maps $\{ 0 < | z | < 1 \}$ onto the complement of the line segment between the point $- 2 e ^ { i \theta / 2 } + c _ { 0 }$ and $2 e ^ { i \theta / 2 } + c _ { 0 }$ p. (Since h is continuous o $\widehat { \pmb { U } }$ an $h ( U )$ is open, it is enough to verify that h maps $_ { T }$ onto this segment.) In particular, if we choos ${ \mathfrak { c } } _ { 1 } = 1$ and $c _ { 0 } = 2$ , then $h ( z )$ avoids the interva $[ 0 , 4 ]$ ] and hen $f = 1 / h \in \mathcal { S }$ avoids the set $[ 1 / 4 , \infty )$ ), which shows that the constan $1 / 4$ in Koebe's theorem is the best possible. 

3.3 Proposition. Suppose that $f = z + a _ { 2 } z ^ { 2 } + \ldots \in S$ 

(a) There is a function ${ \pmb g } \in \mathcal { S }$ such that $g ^ { 2 } ( z ) = f ( z ^ { 2 } )$ 

$$
\left| a _ {2} \right| \leq 2.
$$

Proof. Since f $\pmb { f } ( z )$ is injective, $\pmb { f } ( z ) / z$ s nonvanishing and therefore equal to $\phi ^ { 2 }$ for a $\phi$ with $\phi ( 0 ) = 1$ . Thus $f ( z ^ { 2 } ) = ( g ( z ) ) ^ { 2 }$ , where 

$$
g (z) = z \phi (z ^ {2}) = z + \frac {1}{2} a _ {2} z ^ {3} + \dots ,
$$

so to prove $\mathbf { ( a ) }$ we just have to verify that $\pmb { g } ( \pmb { z } )$ is injective. However, if $\pmb { g } ( \pmb { z } ) = \pmb { g } ( \pmb { w } )$ ), the $\bar { f } ( z ^ { 2 } ) = f ( w ^ { 2 } )$ ) so tha ${ \pmb z } = \pm { \pmb w } ;$ ; bu $\pmb { g } ( - z ) = - \pmb { g } ( z )$ and so $z = - w$ implies that ${ \pmb z } = { \pmb w } = { \pmb 0 }$ Hence, in any case $z = w$ 

For the second statement, letting $\pmb { g } ( \pmb { z } )$ be as above we have that 

$$
\frac {1}{g (z)} = \frac {1}{z} \left(1 - \frac {1}{2} a _ {2} z ^ {2} + \dots\right) = \frac {1}{z} - \frac {1}{2} a _ {2} z + \dots ,
$$

and therefore by the area theorem, $| ( - 1 / 2 ) a _ { 2 } | \leq 1$ 

3.4 Remark. If we have equality in (b), then as noted abov $1 / \mathfrak { g } ( z ) =$ $1 / z + c _ { 0 } + e ^ { i \theta } z$ . The relatio $f ( z ^ { 2 } ) = g ^ { 2 } ( z )$ then implies that $c _ { 0 } = 0$ and thus $f ( z ) = z / ( 1 + e ^ { i \theta } z ) ^ { 2 }$ We leave it as an exercise to determine the range of this function. Note that 

$$
f (z) = e ^ {- i \theta} \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} n e ^ {i n \theta} z ^ {n},
$$

and hence $| a _ { n } | = n$ n. In fact, for an $f = z + a _ { 2 } z ^ { 2 } + \cdot \cdot \cdot \in S$ it is true that $| a _ { n } | \leq n$ . For a long time this was known as Bieberbach's conjecture, and it was proved by de Branges in 1984. 

We have seen an example of an injec $h ( z ) = 1 / z + c _ { 0 } + c _ { 1 } z + . ~ . ~ .$ . in U that avoided an interval of length 4. Actually this is optimal, as we have 

3.5 Proposition. $I f h ( z ) = 1 / z + c _ { 0 } + c _ { 1 } z + . ~ . ~ .$ injective in U and avoids the values ${ \pmb w } _ { \mathbf { 1 } }$ and ${ \pmb w } _ { 2 }$ i then $| w _ { 1 } - w _ { 2 } | \leq 4$ 

Proof. By assumption $1 / ( h ( z ) - w _ { j } ) = z + ( w _ { j } - c _ { 0 } ) z ^ { 2 } + \cdot \cdot \cdot \in S$ so $| w _ { j } - c _ { 0 } | \le 2$ by Proposition 3.3 (b). This implies that $| w _ { 1 } - w _ { 2 } | \leq 4$ .□ 

It is now easy to prove Koebe's theorem. 

Proof of Theorem 3.1. If f $f \in S$ nd avoids w, then $h = 1 / f$ avoids $1 / w$ and 0, and therefore $| 1 / w | \leq 4$ . Thus, $w \in f ( U ) \ \mathrm { i f } \ | w | < 1 / 4$ 口

## §4 Picard's Theorems

Picard's theorem states that if an entire function omits two distinct values, then it is constant; and, more generally, that if an analytic function omits two distinct values in some punctured neighborhood of an isolated singularity, then the singularity is either a pole or removable. The latter statement is usually called the big Picard theorem. The proof presented here proceeds via a classical result called Schottky's theorem. The main tool is Bloch's theorem, which states that there is an absolute constant f such that if $f \in A ( U )$ and $f ^ { \prime } ( 0 ) = 1$ then f $f ( U )$ ontains a disk with radius e. It should be pointed out that in general this disk will not be centered at ${ \pmb f } ( { \bf 0 } )$ ; cf. the example at the beginning of the preceding paragraph. However, if one also imposes a boundedness condition, then in fact $f ( U )$ contains $ { \boldsymbol { D } } ( f ( 0 ) ,  { \boldsymbol { r } } )$ for some fixed r. 

4.1 Proposition. Suppose that $f \in A ( U )$ atisfies that $\pmb { f } ( \mathbf { 0 } ) = \mathbf { 0 }$ and ${ f ^ { \prime } } ( 0 ) = 1$ . If furthermore $| f | \leq { M }$ , then 

$$
f (U) \supset D (0, 1 / 4 M).
$$

Notice that if $M = 1$ , then $f ( U ) = U$ y Schwarz' lemma. The proposition implies that 

$$
f (D (0, R)) \supset D (0, | f ^ {\prime} (0) | ^ {2} R ^ {2} / 4 M)
$$

if f is analytic in $D ( \mathbf { 0 } , R ) , f ( \mathbf { 0 } ) = \mathbf { 0 }$ , and $| f | \leq M$ 

Proof. If w $\not \in f ( U )$ , there is a $h \in A ( U )$ with $h ( 0 ) = 1$ such that 

$$
h (z) = \left(1 - f (z) / w\right) ^ {1 / 2} = 1 - \frac {1}{2 w} z + \dots
$$

and $| h ( z ) | ^ { 2 } \leq 1 + M / | w |$ . For any $\hbar ( z ) = a _ { 0 } + a _ { 1 } z + . . . \in A ( U )$ we have 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | h (r e ^ {i \theta}) | ^ {2} d \theta = \sum_ {0} ^ {\infty} r ^ {2 n} | a _ {n} | ^ {2}, \quad r <   1,
$$

and therefore $1 + r ^ { 2 } / 4 | w | ^ { 2 } \leq 1 + M / | w | , \mathrm { i . e . , } | w | \geq r ^ { 2 } / 4 M$ . Letting $\pmb { r }  \pmb { 1 }$ 4 we get the desired result. □ 

4.2 Theorem (Bloch's Theorem). If $f \in A ( U )$ and $f ^ { \prime } ( 0 ) = 1$ , then $f ( U )$ contains some disk with radius $\ell ,$ where a is an absolute constant. 

If f is analytic in $D ( \alpha , R )$ , it follows that the image of $\pmb { f }$ contains a disk with radius $| f ^ { \prime } ( a ) | R \ell .$ 

For an even stronger statement also due to Bloch, see Exercise 31. 

Proof. We may assume that f is analytic in some neighborhood of the closure o $\pmb { U }$ since otherwise we can consid $f ( r z ) / \ r$ for r near 1. Let 

$$
\omega (t) = t \sup _ {| z | \leq 1 - t} | f ^ {\prime} (z) |.
$$

Then $\omega ( t )$ is continuous f $0 \leq t \leq 1 , \omega ( 0 ) = 0$ , and $\omega ( 1 ) = 1$ , and therefore there is a leas $t _ { 0 } > 0$ such tha $\omega ( t _ { 0 } ) = 1$ . Choose a such that $| a | \leq 1 - t _ { 0 }$ and $| f ^ { \prime } ( a ) | = 1 / t _ { 0 }$ . In $D ( a , t _ { 0 } / 2 ) , | f ^ { \prime } | \leq 2 / t _ { 0 }$ since $D ( a , t _ { 0 } / 2 ) \subset$ $D ( 0 , 1 - t _ { 0 } / 2 )$ and in the latter domain sup $| f ^ { \prime } | < 1 / ( t _ { 0 } / 2 ) = 2 / t _ { 0 }$ Now 

$$
g (z) = f (z) - f (a) = \int_ {a} ^ {z} f ^ {\prime} (\tau) d \tau
$$

is analytic in $z \in D ( a , t _ { 0 } / 2 ) , | g ^ { \prime } ( a ) | = 1 / t _ { 0 } , \mathrm { a n d } | g ( z ) | \leq t _ { 0 } / 2 \cdot 2 / t _ { 0 } = 1$ , andtherefore $g ( D ( a , t _ { 0 } / 2 ) )$ ) contains the dis $D ( 0 , 1 / 1 6 ) , \ i . \mathrm { e } . , f ( U )$ contains thedisk $D ( f ( a ) , 1 / 1 6 )$ 口

We now can conclude the little Picard theorem. With no loss of generality we may assume that $\pmb { f }$ is an entire function that omits the values 0 and 1. Since $\mathbb { C }$ is simply connected, there is some function lo $\pmb { f }$ f in $\pmb { U }$ and furthermore some function 

$$
g (z) = \log \left[ \sqrt {\frac {\log f}{2 \pi i}} - \sqrt {\frac {\log f}{2 \pi i} - 1} \right].
$$

We claim that this g omits the set 

$$
E = \left\{\pm \ln (\sqrt {n} - \sqrt {n - 1}) + m 2 \pi i, \quad n \geq 1, m = 0, \pm 1, \pm 2, \dots \right\}.
$$

In fact, 

$$
f = \exp \left(2 \pi i \left(\frac {\exp g + \exp (- g)}{2}\right) ^ {2}\right)\tag{4.1}
$$

(le $a = \log f / 2 \pi i ;$ 7ri; then $g = { \sqrt { a } } - { \sqrt { a - 1 } }$ I an $\mathbf { e x p } ( - g ) = { \sqrt { a } } + { \sqrt { a - 1 } }$ and thus ex $g + \exp ( - g ) = 2 { \sqrt { a } } )$ ertainly there is a positive number d such that each disk with radius d intersects E, and hence it follows from $\scriptstyle { E , }$ Bloch's theorem th $\pmb { g } ^ { \prime } ( \pmb { a } ) = \pmb { 0 }$ for any a. Therefore, $\pmb { \mathscr { g } }$ is constant and hence so is $\pmb { f }$ 

To obtain the big Picard theorem, we need Schottky's inequality, the proof of which requires a somewhat refined version of the previous argument. 

4.3 Proposition (Schottky's Inequality). There are positive functions $m ( \alpha , \beta , r )$ ) and $M ( \alpha , \beta , r )$ ) such that i $f \in A ( U )$ avoids 0 and 1 an $\alpha \leq$ $| f ( 0 ) | \le \beta$ , then 

$$
m (\alpha , \beta , r) \leq | f (z) | \leq M (\alpha , \beta , r), \quad | z | \leq r <   1.
$$

Proof. Assume that $f \in A ( U )$ nd avoids the values 0 and 1. Since U is simply connected, there is a function $g \in A ( U )$ such that (4.1) holds. Moreover, we can choose g by first determining the value ${ \pmb g } ( { \bf 0 } )$ so that 

$$
| g (0) | \leq C (\alpha , \beta) \quad \text { if } \quad 0 <   \alpha \leq | f (0) | \leq \beta .\tag{4.2}
$$

If $| z | = r < 1$ , then the function 

$$
\phi (\zeta) = \frac {g (z + (1 - r) \zeta)}{(1 - r) g ^ {\prime} (z)}
$$

is analytic in the unit disk and $\phi ^ { \prime } ( 0 ) = 1$ . By Bloch's theorem, therefore, its image contains a disk with radius e, i.e., some disk with radi $( 1 - r ) | g ^ { \prime } ( z ) | \ell$ is contained in $g ( U )$ ). However, since g avoids the set $\pmb { \cal E }$ , we must have that 

$$
\left| g ^ {\prime} (z) \right| <   \frac {d}{\ell (1 - r)}.
$$

Since 

$$
g (z) = g (0) + \int_ {0} ^ {z} g ^ {\prime} (\tau) d \tau ,
$$

we thus obtain the estimate 

$$
| g (z) | <   | g (0) | + \frac {d | z |}{\ell (1 - | z |)} \leq C (\alpha , \beta) + \frac {d | z |}{\ell (1 - | z |)}.\tag{4.3}
$$

From (4.3) and (4.2) we now get that $| f ( z ) | < M ( \alpha , \beta , r ) { \mathrm { ~ i f ~ } } | z | \leq r < 1 .$ Applying it to $1 / f$ we get the lower estimate. 0 

Notice that one needs both the upper and the lower bound on $| f ( 0 ) |$ even to get the estimate $| f ( z ) | \leq M$ 

4.4 The Big Picard Theorem. If f is analytic near a point a and omits two distinct values in some punctured neighborhood of a, then a is a pole or a removable singularity. 

Proof. We have to prove that if f is analytic for $| z | > 1 / 2$ and avoids 0 and 1, then either f is bounded or has a pole at infinity. If not, the image o $\pmb { f }$ on each set $| z | > R$ is dense according to Proposition 2.10 in Ch. 1, and therefore there are $\lambda _ { n } \to \infty$ such that $1 / 2 \leq | f ( \lambda _ { n } ) | \leq 1$ 1. Set $f _ { n } ( z ) = f ( \lambda _ { n } z )$ . Then $f _ { n }$ is analytic in $| z | > 1 / 2$ and $1 / 2 \le | f _ { n } ( 1 ) | \le 1$ and therefore Schottky's inequality yields that 

$$
c \leq | f _ {n} (z) | \leq C, \quad z \in D (1, 1 / 4).
$$

For $\alpha \in T \cap D ( 1 , 1 / 4 )$ we can repeat the argument and hence get constants $\pmb { c }$ and $C ^ { \prime }$ such that 

$$
c ^ {\prime} \leq | f _ {n} (z) | \leq C ^ {\prime}, \quad z \in D (\alpha , 1 / 4).
$$

After a finite number of steps we have covered the entire unit circle, and hence there are constants k and K such that 

$$
k \leq | f _ {n} (z) | \leq K, \quad z \in T,
$$

i.e., $\vert f \vert \le K$ n $| z | = \lambda _ { n }$ . By the maximum principle 

$$
| f | \leq \max \left(K, \sup _ {T} | f |\right)
$$

for $1 \leq | z | \leq | \lambda _ { n } |$ . Hence, f is bounded fo $1 \leq | z | < \infty$ , which is a contradiction. 0 

## Supplementary Exercises

Exercise 7. Show that the maximum modulus principle follows from the open mapping theorem. 

Exercise 8. Show that the determinant of the linear mapping $z \mapsto \alpha z$ is $| \alpha | ^ { 2 }$ 

Exercise 9. Complete the proof of Proposition 1.3, i.e., show that if $d f | _ { \alpha } \neq 0$ and f preserves angles at a, then $( \partial f / \partial { \bar { z } } ) | _ { \mathbf { a } } = 0$ 

Exercise 10. Give $\Omega \subset \mathbb { C } .$ , find an exhausting sequence of compacts $\ldots K _ { n } \subset K _ { n + 1 } \ldots , \mathrm { i . e . }$ such that any compact $K \subset \Omega$ s contained in some $\textstyle K _ { n }$ . Find an increasing sequence of compacts $\pmb { K _ { n } }$ such that $\cup K _ { n } = \Omega$ which is not exhausting. 

Exercise 11. Let $\begin{array} { r } { \Phi = \Big \{ f \in A ( U ) ; \ \int _ { | \zeta | < r } | f | d \lambda \le \exp ( 1 - r ) ^ { - 1 } \Big \} } \end{array}$ Is D a normal family? 

Exercise 12. Show that the function t from P (the extended plane) to $S ^ { 2 }$ is indeed a homeomorphism. Include a drawing. 

Exercise 13. Suppose that $f \colon U \to U$ s analytic and $\begin{array} { r } { f ( \alpha ) = \beta } \end{array}$ Show that 

$$
\left| \frac {f (z) - \beta}{1 - \bar {\beta} f (z)} \right| \leq \left| \frac {z - \alpha}{1 - \bar {\alpha} z} \right|.
$$

Exercise 14. Find all automorphisms of the upper half-plane $\Pi ^ { + }$ 

Exercise 15. Suppose that $f \in A ( \Pi ^ { + } )$ nd I $| f | < 1$ How large can $\vert f ^ { \prime } ( i ) \vert$ be? Which f are optimal? 

Exercise 16. Suppose that $f \in A ( U ) \cap C ( { \overline { { U } } } )$ and $| f | = 1$ on T. Show that f has at least one zero in U unless f is constant. 

Exercise 17. Find all $f \in A ( U ) \cap C ( { \overline { { U } } } )$ such that $| f | = 1$ on T. Hint: Note that each finite product of functions $\phi _ { \alpha }$ is of this kind. 

Exercise 18. Suppose that $f , g \in A ( U ) , f ( 0 ) = g ( 0 ) , g ( U ) \subset f ( U )$ , and that f is injective. Show that $g ( D ( 0 , r ) ) \subset f ( D ( 0 , r ) ) , 0 < r < 1$ 

Exercise 19. Le $\dot { \Phi } \ = \ \{ f \in \ A ( U ) ; \ \operatorname { R e } f > 0$ and $f ( 0 ) = 1 \}$ . Show that ' is a normal family. What happens if one removes the assumption $f ( 0 ) = 1 ?$ 

Exercise 20. Find a homeomorphism from U to U that has no continuous extension to $\overrightarrow { U }$ 

Exercise 21. Suppose that Il is connected and symmetric with respect to the real axis $f \in A ( \Omega )$ ), and f is real on $\Omega \cap \mathbb { R }$ . Show that ${ \overline { { f ( z ) } } } = f ( { \bar { z } } )$ 

Exercise 22. Suppose that f is analytic in a connected neighborhood of T and that $| f | = 1 \ \mathsf { o n } \ T$ . Show that $f ( z ) = 1 / \overline { { f ( 1 / \bar { z } ) } }$ 

Exercise 23. Find all meromorphic functions f in C such that $| f | = 1$ on $_ { \pmb { T } }$ 

Exercise 24. Let $A ( 1 , R ) = \{ z ; \ 1 < | z | < R \}$ Show that if $A ( 1 , R )$ is conformally equivalent t $A ( 1 , R ^ { \prime } )$ '), the $\scriptstyle R \ = \ R ^ { \prime }$ by filling out the details in the following arguments. Let $f \colon A ( 1 , R ) \to A ( 1 , R ^ { \prime } )$ be analytic and bijective. First show that $| f ( z _ { j } ) |  1$ when $| z _ { j } |  1$ and $| f ( z _ { j } ) |  R ^ { \prime }$ when $| z _ { j } | \to R _ { \mathrm { : } }$ , or vice versa. In that case, replace f b $R ^ { \prime } / f$ Then show that 

$$
\log | f (z) | = \frac {\log R ^ {\prime}}{\log R} \log | z |
$$

and conclude tha $\pmb { R } = \pmb { R } ^ { \prime }$ . Hint: 

$$
u (z) = \log | f (z) | - (\log R ^ {\prime} / \log R) \log | z |
$$

is harmonic in $A ( 1 , R )$ and vanishes on the boundary, and hence it vanishes identically; see Ch. 4. 

Exercise 25. Find all automorphisms of $A ( 1 , R )$ 

Exercise 26. Show that if $\pmb { f } ( z ) d z$ is a meromorphic form on $\mathbb { P } _ { i }$ , then the sum of all of its residues is 0. 

Exercise 27. Show that if $f \in { \mathcal { S } }$ then there is a $g \in { \mathcal { S } }$ such that $g ^ { m } ( z ) =$ $f ( z ^ { m } )$ 

Exercise 28. Suppose that f $\pmb { f } ( \pmb { z } )$ s an injective meromorphic function in U such that $\pmb { f } ( 0 ) = \mathbf { 0 }$ and $f ^ { \prime } ( 0 ) = 1$ and suppose that f $\pmb { f }$ voids w ${ \pmb w } _ { \mathbf 1 }$ and ${ \pmb w } _ { 2 }$ Show that $| w _ { 1 } - w _ { 2 } | / | w _ { 1 } | | w _ { 2 } | \leq 4$ 

Exercise 29. Determine the image of the function $\pmb { f } ( \pmb { z } )$ in Remark 3.4. 

Exercise 30. Here is a sketch of an alternative proof of Proposition 4.1. If $f ( z ) = z + a _ { 2 } z ^ { 2 } + a _ { 3 } z ^ { 3 } + . . .$ , then $| a _ { k } | \leq M$ by Cauchy's estimate. For $| z | = r < 1$ ， 

$$
| f (z) | \geq r - M r ^ {2} - M r ^ {3} - \dots = r (1 + M) - \frac {r M}{1 - r} = \phi (r),
$$

and $\phi ( r )$ attains its maximum a $\rho = 1 - \sqrt { M / ( 1 + M ) }$ However, since (we may assume that) $M \geq 1$ 

$$
\phi (\rho) = (\sqrt {1 + M} - \sqrt {M}) ^ {2} = (\sqrt {1 + M} + \sqrt {M}) ^ {- 2} > \frac {1}{(1 + \sqrt {2}) ^ {2} M} > \frac {1}{6 M}.
$$

Thus, if $| z | = r \leq \rho$ , then 

$$
| f (z) | \geq \phi (r) \geq r \frac {\phi (\rho)}{\rho}
$$

as $r \mapsto \phi ( r ) / r$ s decreasing. Hence $\pmb { f } ( \pmb { z } )$ has just one zero in $D ( 0 , \rho )$ However, i $| z | = \rho$ p and $| w | < \phi ( \rho )$ ), the $| f ( z ) | \geq \phi ( \rho ) > | w |$ and thus by Rouchr 's theore $z \mapsto f ( z ) - w$ has exactly one zero in $D ( 0 , \rho )$ ). Thus, $f ( D ( 0 , \rho ) ) \supset D ( 0 , \phi ( \rho ) )$ 

Exercise 31. Show the following stronger version of Theorem 4.2: There exists an absolute consta $b > 0$ such that i $f \in A ( \Omega )$ ) an $f ^ { \prime } ( 0 ) = 1$ then some open subset of U is mapped bijectively by f onto some disk with radius b. 

The following exercises contain a further discussion about the onedimensional complex projective space P and the Riemann sphere. 

Exercise 32. Here is the usual formal definition of ${ \mathfrak { P } } \colon { \mathrm { O n } } \mathbb { C } ^ { 2 } \setminus \{ ( 0 , 0 ) \}$ the points $\pmb { Z } = ( z _ { 0 } , z _ { 1 } )$ and ${ \pmb W } = ( w _ { 0 } , w _ { 1 } )$ are equivalent if and only if w = az for som $\alpha \in \mathbb { C } \setminus \{ 0 \}$ . The set of equivalence classes is denoted by $\mathbb { P }$ and is made into a topological space by requiring that the natural projection $\pi \colon \mathbb { C } ^ { 2 } \setminus ( 0 , 0 )  \mathbb { P }$ be continuous and open. Since 7r $\pi | _ { \{ | z | = 1 \} }$ is surjective, $\mathbb { P }$ is compact. In $\pi ( \{ z _ { 0 } \neq 0 \} )$ ), one can take $z = z _ { 1 } / z _ { 0 }$ as a local complex coordinate. A nonsingular linear transformation on $\mathbb { C } ^ { 2 }$ with matrix 

$$
G = \left( \begin{array}{c c} d & c \\ b & a \end{array} \right)
$$

gives rise to an automorphism $\psi ( z )$ on $\mathbb { P }$ given by the formula 

$$
\phi (z) = \frac {a z + b}{c z + d}\tag{*}
$$

in the coordinate z. It follows that the set M of all automorhisms of $\pmb { \mathbb { P } }$ of the type (*) is a group. 

Exercise 33. From this point of view a natural distance or metric on $\mathbb { P }$ is 

$$
\chi (Z, W) = \frac {| w _ {0} z _ {1} - w _ {1} z _ {1} |}{\sqrt {| z _ {0} | ^ {2} + | z _ {1} | ^ {2}} \sqrt {| w _ {0} | ^ {2} + | w _ {1} | ^ {2}}},
$$

which in the coordinat $z = z _ { 1 } / z _ { 0 }$ is 

$$
\chi (z, w) = \frac {| z - w |}{\sqrt {1 + | z | ^ {2}} \sqrt {1 + | w | ^ {2}}}, \quad \chi (z, \infty) = \frac {1}{\sqrt {1 + | z | ^ {2}}}.
$$

Actually, $\chi ( z , w ) \geq 0$ 0 an $x ( z , w ) = 0$ 0 if and only i $z = w$ and the triangle inequality holds, $\mathrm { i . e . , ~ } \chi ( z , w ) \leq \chi ( z , u ) + \chi ( u , w )$ . Moreover, $x ( z , w ) \leq 1$ with equality if and only i $w = - 1 / \bar { z }$ The metric $x$ is invariant under the subgroup $u$ of M, that arises from the group of unitary matrices $G ,$ i.e., such that $G ^ { * } G = I$ The subgroup U is (also) transitive, i.e., for any pair of points $z , w \in \mathbb { P }$ there is some $\psi \in \mathcal { U }$ mapping z on w. 

Exercise 34. Each "circle" on I $\pmb { \mathbb { P } }$ is of the form $\{ z ; ~ \chi ( z , w ) = r \}$ 

Exercise 35. There is a unique normalized measure $d \mu$ on $\mathbb { P }$ that is invariant under $u ,$ , i.e., such that $\mu ( E ) = \mu ( \psi ( E ) )$ for all (measurable) $\pmb { \cal E }$ and $\phi \in \mathcal { U }$ . Since 

$$
\lim _ {h \rightarrow 0} \frac {\chi (z + h , z)}{| h |} = \frac {1}{1 + | z | ^ {2}},
$$

it follows that 

$$
d \mu (z) = \frac {d \lambda (z)}{\pi (1 + | z | ^ {2}) ^ {2}}.
$$

Exercise 36. Show that if P is identified with the sphere $S ^ { 2 }$ via the mapping $\Phi$ , then $x$ corresponds to half the cordial distance between points on S2. Moreover, show that the measure du corresponds to the normalized $S ^ { 2 }$ $d \mu$ surface measure on S2. Also show that a "circle" on P corresponds to a $S ^ { 2 }$ $\mathbb { P }$ circle on $S ^ { 2 }$ 

## Notes

The first complete proof of the Riemann mapping theorem is from the end of the nineteenth century. The proof presented here depends heavily on normal families. A more constructive proof was obtained by Koebe. 

For the history of the R.iemann mapping theorem and its connection to Dirichlet's problem, see [Hi]. 

Any doubly connected domain (such that the complement has two components) with reasonable boundary is conformally equivalent to an annulus $A ( 1 , R )$ (for a unique R in view of Exercise 24). See [Al] and [A2] for further results about multiply connected domains. 

Koebe proved in 1907 that there exists some constant k such tha $f ( U ) \supset$ $D ( \mathbf { 0 } , \pmb { k } )$ for eac $f \in { \mathcal { S } }$ The optimal value $k = 1 / 4$ as determined by Bieberbach in 1916. Bieberbach also made the conjecture that $| a _ { n } | \leq n$ for all n. de Brange's proof of the conjecture is published in Acta Math., vol. 154 (1985). 

Picard proved the theorem bearing his name in 1879. The proof presented here is due to Bloch (1924). The result in Exercise 31, as well as Theorem 4.2, is due to Bloch. The best constant in Theorem 4.2 is called Landau's constant L, whereas the best constant in Exercise 31 is called Bloch's constant B. Their exact values still are not determined, but it is known tha $0 . 4 3 3 0 \ldots < B < 1 / 2 < L < 0 . 5 4 3 3 \ldots ;$ ee Liu and Minda, Tans. Amer. Math. Soc., vol. 333 (1992), 325-338. 

# Analytic Approximation and Continuation

## §1. Approximation with Rationals

In this section we study the possibility of approximating analytic functions with polynomials and, more generally, by rational functions. The main result is Runge's theorem. 

1.1 Runge's Theorem. Suppose that K is compact in 1P and that the set $\left\{ a _ { j } \right\}$ } contains one point from each component $O f \mathbb { P } \setminus K$ K. If f is analytic in a neighborhood of K, then, for given $\epsilon > 0$ , there is a rational function $\pmb { r }$ having poles only in the se $\left\{ \alpha _ { j } \right\}$ } such tha $| f - r | < \epsilon$ on $\kappa$ 

Of course, one of the points may be $\infty .$ o. Note that 1P \ K has at most countably many components. 

1.2 Corollary. If $\kappa \subset \mathbb { c }$ nd C \ K is connected, i.e., K has no "holes," then any f that is analytic in a neighborhood of K can be uniformly approximated by polynomials on K. 

Notice that there is no requirement that K be connected. 

1.3 Example. There is a sequence of polynomials $\pmb { p _ { n } }$ such that ${ \pmb p } _ { \pmb n } ( { \pmb z } )  { \pmb 1 }$ for al $z \in \overline { { U } }$ and ${ p _ { n } ( z ) \to 0 }$ forall $z \not \in { \vec { U } }$ n order to see this, let $\smash { K _ { n } = }$ $\overline { { U } } \cup \{ z ; ~ 1 + 1 / n \leq | z | \leq n , 0 \leq \arg z \leq 2 \pi - 1 / n \}$ Since the complement of each $\kappa _ { n }$ is connected, Runge's theorem applies to the functio $\pmb { f }$ that is I in a neighborhood of U and 0 in a neighborhood of $K _ { n } \setminus \overline { { U } } ;$ therefore, there are polynomial ${ \pmb p } _ { \pmb n } ( z )$ such that $| p _ { n } - 1 | < 1 / n$ on $\overline { { \pmb { U } } }$ and $| p _ { n } | < 1 / n$ on $K _ { n } \setminus \overrightarrow { U }$ . The sequence ${ \pmb { p _ { n } } }$ then has the stated properties. 

The requirement of (at least) one point from each component o $\mathbb { P } \setminus { \cal K }$ is necessary. In fact, if a is a point in the component V o $\mathbb { P } \setminus { \cal K }$ , then $f ( z ) \ : = \ : ( z \ : - \ : a ) ^ { - 1 }$ is analytic in a neighborhood of K (tak $\pmb { f } ( z ) = \pmb { z }$ if $\infty \in V )$ . If $\pmb { f } ( z )$ could be approximated arbitrarily well on K by a rational functio $\pmb { r } ( z )$ with no poles in V, the $( z - a ) r ( z ) - 1$ would be near 0 on $\partial V \subset K$ and hence in V by the maximum principle. This leads to a contradiction when $z = a$ 

Proof of Runge's Theorem. We may assume that $\kappa \subset \mathbb { C }$ The dual space of $C ( K )$ is precisely the space of (complex) measures on K. If $f | _ { K }$ is not in the closure of the space (of restrictions to $\kappa )$ of rational functions having poles in $\left\{ \pmb { a } _ { j } \right\}$ }, there is (according to the Hahn-Banach theorem) a measure $\pmb { \mu }$ on K that vanishes on these rational functions but such that $\mu ( f ) \neq 0 .$ 

Thus, if $\pmb { \mu }$ t is a measure on K that vanishes on rational functions with poles in each $\left\{ \pmb { a } _ { j } \right\}$ }, we have to prove tha $\pmb { \mu } ( f ) = \pmb { 0 }$ . To this end, let 

$$
h (\zeta) = \int_ {K} \frac {d \mu (z)}{z - \zeta}, \quad \zeta \in \mathbb {P} \setminus K.
$$

Let $V$ be a component o $\mathbb { P } \setminus { \cal K }$ and $\pmb { a } _ { \pmb { k } }$ a point in $V \cap \{ a _ { j } \}$ . If $a _ { k } \neq \infty ,$ then 

$$
\frac {1}{z - \zeta} = \sum_ {0} ^ {\infty} \frac {(\zeta - a _ {k}) ^ {n}}{(z - a _ {k}) ^ {n + 1}}
$$

uniformly fo $z \in K { \mathrm { ~ i f ~ } } \zeta \in D ( a _ { k } , r ) \subset \subset V$ . Hence, $\pmb { h } = \pmb { 0 }$ in $D ( a _ { k } , r )$ by the assumption on $\pmb { \mu }$ , and since h is analytic in $V _ { \mathrm { : } }$ it must vanish identically there; analogously i $a _ { k } = \infty$ o. Henc $\hbar \equiv 0$ 0 i $\mathbb { P } \backslash \cal { K }$ . Now take $\phi \in C _ { 0 } ^ { \infty } ( \mathbb { C } )$ such that ${ \bf \phi } \phi \equiv { \bf 1 }$ in a neighborhod of K. Then for $z \in \kappa$ 

$$
f (z) = f (z) \phi (z) = - \frac {1}{\pi} \int \frac {f (\zeta) \partial \phi / \partial \bar {\zeta}}{\zeta - z} d \lambda (\zeta)
$$

and, by Fubini's theorem, 

$$
\mu (f) = \int_ {K} f d \mu = \frac {1}{\pi} \int f (\zeta) \frac {\partial \phi}{\partial \bar {\zeta}} h (\zeta) d \lambda (\zeta) = 0,
$$

since $\partial \phi / \partial { \bar { \zeta } } = 0$ on K and $\hbar = 0$ outside $\kappa$ 

We leave it to the reader to give an interpretation of this proof in the sense of distributions; cf. Remark 3.4 in Ch. 1 and Exercise 18. A constructive proof of Runge's theorem is outlined in Exercise 6. 

By means of the following simple lemma we obtain some important corollaries of Runge's theorem. 

1.4 Lemma. $I f \Omega \subset \mathbb { C }$ , then there are compact set $\cdot \cdot \cdot K _ { n } \subset \mathrm { i n t } ( K _ { n + 1 } ) \subset$ $K _ { n + 1 } \subset \cdots \subset \Omega$ such that each component o $\mathbb { P } \setminus { K _ { n } }$ intersects ${ \mathbb P } \setminus \Omega$ and any $\kappa \subset \Omega$ is contained in som $\kappa _ { n }$ 

The first condition on Kn means that it has no "unnecessary holes." $K _ { n }$ 

Sketch of Proof. Take a sequenc $\dots H _ { n } \subset \operatorname { i n t } ( H _ { n + 1 } ) \subset H _ { n + 1 } \subset \dots \subset \Omega$ such that $\cup H _ { n } = \Omega$ . Let $K _ { n }$ be the union of $H _ { n }$ and all components of $\mathbb { P } \setminus H _ { n }$ that do not intersect $\mathbb { P } \setminus \Omega$ 0 

One also can define $\kappa _ { n }$ n directly b $\mathbb { P } \setminus K _ { n } = D ( \infty , n ) \cup \cup _ { a \notin \Omega } D ( a , 1 / n )$ By the lemma we get the following corollaries: 

1.5 Corollary. $I f \Omega \subset \mathbb { P }$ nd f $f \in A ( \Omega )$ there are rational functions $\boldsymbol { r } _ { \pmb { n } }$ with poles outside Il such that $r _ { n } \to f \ u . c$ . in 0. 

1.6 Corollary. $I f \Omega \subset \mathbb { C } , \mathbb { P } \setminus \Omega$ is connected an $f \in A ( \Omega )$ , then there are polynomials ${ \pmb p _ { \pmb n } }$ such that ${ p } _ { n }  f$ u.c. in Q. 

## §2. Mittag-Leffler's Theorem and the Inhomogenous Cauchy-Riemann Equation

Recall that a principal part at ${ \pmb { a } } \in \mathbb { C }$ is a rational function 

$$
p (z) = \sum_ {j = 1} ^ {n} \frac {c _ {j}}{(z - a) ^ {j}}.
$$

2.1 Mittag-Leffler's Theorem. Let aJ ${ \pmb { a } } _ { j }$ a sequence with no limit point in $\Omega \subset \mathbb { C } ,$ , and let ${ \pmb p } _ { j } ( z )$ be principal parts at $\pmb { a } _ { j }$ . Then there is a meromorphic f in 11 that has principal par $\pmb { p } _ { j }$ at $\pmb { a } _ { j }$ for each ${ \pmb { a } } _ { j }$ and no other poles. 

Proof. Take $K _ { n }$ as in Lemma 1.4 and let 

$$
q _ {n} (z) = \sum_ {a _ {j} \in K _ {n}} p _ {j} (z).
$$

There is only a finite number of $\pmb { a } _ { j }$ in $K _ { n } ;$ ; therefore, each ${ \pmb q } _ { \pmb n }$ is a rational function and $q _ { n + 1 } \mathrm { ~ - ~ } q _ { n }$ is analytic in a neighborhood of $K _ { n }$ . Hence by Runge's theorem there are rational $\pmb { r _ { n } }$ with poles in $\mathbb { P } \backslash \Omega$ such that $\ln + 1 -$ $q _ { n } - r _ { n } | < 2 ^ { - n }$ on $K _ { n }$ Define 

$$
f = q _ {1} + \sum_ {1} ^ {\infty} (q _ {n + 1} - q _ {n} - r _ {n}).
$$

For fixed N, 

$$
f = q _ {N} - \sum_ {1} ^ {N - 1} r _ {n} + \sum_ {N} ^ {\infty} (q _ {n + 1} - q _ {n} - r _ {n}),
$$

and the last sum converges uniformly on $\pmb { K } _ { N }$ and hence is analytic in int $( K _ { N } )$ ). Since the $\boldsymbol { r } _ { \pmb { n } }$ have their poles outside S2, f is meromorphic in int $( K _ { N } )$ and has the prescribed principal parts there (and no others). Since N is arbitrary, the proof is complete. □ 

2.2 Remark. The notion of principal part $\pmb { p }$ of f at the point a depends on the coordinate z. However, in any case ${ \pmb f } - { \pmb p }$ is analytic near $\pmb { \alpha } ,$ and therefore the principal parts with respect to any two different coordinates differ by an analytic function. Mittag-Lefer's theorem can be stated in the following invariant way: Suppose that we have an open cover $\Omega _ { j }$ of $\Omega \subset \mathbb { P }$ and meromorphic $f _ { j }$ in $\Omega _ { j }$ such that $f _ { j } - f _ { k }$ s analytic in S $\Omega _ { j } \cap \Omega _ { k }$ Then there is a global meromorphic function f in S2 such th $\textbf { \textit { f } } = \textbf { \textit { f } } _ { j }$ in $\Omega _ { j }$ . It is readily verified that Theorem 2.1 follows from this statement, a proof of which is outlined in Exercise 7. 

Recall (cf. (1.7) in Ch. 1) that if $\phi \in C _ { \mathbf { 0 } } ^ { \infty }$ , then 

$$
u (z) = - \frac {1}{\pi} \int \frac {\phi (\zeta) d \lambda (\zeta)}{\zeta - z}\tag{2.1}
$$

is a $C ^ { \infty }$ solution t $\partial u / \partial \bar { z } = \phi$ By a proof analogous to the preceding proof of Mittag-Leffler's theorem we get an existence theorem for solutions to the inhomogenous Cauchy-Riemann equation. 

2.3 Theorem. $I f \Omega \subset \mathbb { C }$ and $f \in C ^ { \infty } ( \Omega )$ there is a $u \in C ^ { \infty } ( \Omega )$ ) such that 

$$
\frac {\partial u}{\partial \bar {z}} = f\tag{2.2}
$$

in Q. 

Proof. Take $K _ { n }$ as before and choose $\phi _ { n } \ \in \ C _ { 0 } ^ { \infty } ( \operatorname { i n t } ( K _ { n + 1 } ) )$ such that $\phi _ { n } \equiv 1$ in a neighborhood of $K _ { n }$ Now there are $u _ { n } \in C ^ { \infty } ( \Omega )$ such that $\partial u _ { n } / \partial \bar { z } = \phi _ { n } f$ Observe that $( \partial / \partial \bar { z } ) ( u _ { n + 1 } - u _ { n } ) = 0$ n a neighborhood of K. Thus there are rational rn, having their poles outside Sl, such that $K _ { n }$ $\boldsymbol { r } _ { n }$ $\Omega _ { - }$ $| u _ { n + 1 } - u _ { n } - r _ { n } | < 2 ^ { - n }$ o $K _ { n }$ . Then 

$$
u = u _ {1} + \sum_ {1} ^ {\infty} (u _ {n + 1} - u _ {n} - r _ {n})
$$

is a $C ^ { \infty }$ -function, since on each fixed compact there is only a finite number of terms that are not analytic and the "tail" converges uniformly. Therefore, we may differentiate termwise, and hence 

$$
\frac {\partial u}{\partial \bar {z}} = \phi_ {1} f + \sum_ {1} ^ {\infty} (\phi_ {n + 1} - \phi_ {n}) f = f.
$$

2.4 Remark. For a function u le $\bar { \partial } u \ = \ ( \partial u / \partial \bar { z } ) d \bar { z }$ Then $\bar { \partial } \boldsymbol { u }$ is the $( 0 , 1 )$ )-part of the form df and hence invariant under analytic changes of $d f$ coordinate; cf. Remark 2.2 in Ch. 2. If F is a smooth (0, 1) form, then the $\pmb { F }$ equation ${ \bar { \partial } } u = F$ has an invariant meaning, even at infinity. We then can formulate the preceding theorem as: If $\Omega \subset \mathbb { P }$ and f is a smooth $( 0 , 1 )$ form in 1, then there is a smooth function u such tha $\Omega$ $\bar { \partial } u = f$ in 0. This follows immediately from Theorem 2.3 except in the case $\Omega = \mathbb { P }$ However, if $\pmb { F }$ is a global (0, 1)-form on $\mathbb { P } ,$ , we can solv $\bar { \partial } u _ { j } = F$ in $\Omega _ { 0 } = D ( 0 , 2 R )$ and $\Omega _ { 1 } = D ( \infty , R )$ ), respectively. The ${ \pmb u } _ { 1 } - { \pmb u } _ { 0 }$ is analytic in the annulus $\{ R < | z | < 2 R \}$ , and therefore (using, e.g., the Laurent series expansion) the function can be writte $h _ { 1 } \mathrm { ~ - ~ } h _ { 0 }$ , where $\boldsymbol { h } _ { j }$ are analytic in $\Omega _ { j }$ . Thus $u _ { 0 } - h _ { 0 } = u _ { 1 } - h _ { 1 }$ the annulus and, since C $\Omega _ { 0 } \cup \Omega _ { 1 } = \mathbb { P }$ we get a global solution. 

Theorem 2.3 is a pure existence theorem. It is clear that if ${ \pmb u } _ { 0 }$ is a particular solution to (2.2), then any other solution has the for $\textbf { \em u } =$ $u _ { 0 } + h$ wher $h \in A ( \Omega )$ ). Often it is important to single out a solution with certain properties. This can be done by $L ^ { 2 }$ methods (see Ch. 8, where some examples of this technique are exploited in the text and in the exercises). 

Another way to get further information about a solution is to use some explicit formula. If $f \in L ^ { 1 } ( \Omega )$ , then 

$$
u (z) = - \frac {1}{\pi} \int_ {\Omega} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}
$$

provides a solution to (2.2). [To see this, let $x$ be a cut-off function in Cl that is identically 1 in some neighborhood of $\kappa \subset \Omega$ l and write $f = \chi f + ( 1 - \chi ) f$ This gives rise to two terms: the first one solves (2.2) on K (cf. (2.1)), and the second one is analytic near $\pmb { K } . ]$ It is also possible to construct such formulas that will work for a larger class of $\pmb { f } \colon$ 

## 2.5 Example. It follows that

$$
K f (z) = - \frac {1}{\pi} \int_ {U} \left(\frac {1 - | \zeta | ^ {2}}{1 - \bar {\zeta} z}\right) \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}
$$

solves (2.2) if f $\textstyle \int _ { U } ( 1 - | \zeta | ^ { 2 } ) | f | < \infty$ In fact, one can just apply the arguments above to the function 

$$
\zeta \mapsto \left(\frac {1 - | \zeta | ^ {2}}{1 - \bar {\zeta} w}\right) f (\zeta)
$$

and let $z = w$ . In this formula, $\pmb { f }$ is thus allowed to grow somewhat at the boundary. However, this solution also has a certain minimality property. 

Let $B ( U )$ be the subset of analytic functions in U that belong to $L ^ { 2 } ( U )$ From Proposition 1.10 of Ch. 1 it follows that $B ( U )$ is a closed subspace 

of $L ^ { 2 } ( U )$ . Let 

$$
P u (z) = \frac {1}{\pi} \int_ {U} \frac {u (\zeta) d \lambda (\zeta)}{(1 - \bar {\zeta} z) ^ {2}}.
$$

One can verify (see Exercise 9) tha $\pmb { P }$ is a bounded operator from $L ^ { 2 } ( U )$ to $B ( U )$ . Furthermore, one can check that 

$$
K (\partial u / \partial \bar {z}) = u - P u\tag{2.3}
$$

for $u \in C ^ { 1 } ( \overline { { U } } )$ ince, for instance, the analytic polynomials are dense in $B ( U )$ (Exercise.9), (2.3) shows tha $P { \boldsymbol { \mathbf { \mathit { u } } } } = { \boldsymbol { \mathbf { \mathit { u } } } }$ if $u \in B ( U )$ s analytic, i.e., P is a projection. Moreover, it is indeed the orthogonal projection $P \colon L ^ { 2 } ( U ) \to B ( U )$ since its kerne $( 1 - \bar { \zeta } z ) ^ { - 2 } / \pi$ is hermitian (which in turn implies that $P$ is self-adjoint). The operator $P$ is called the Bergman projection in $\pmb { U }$ and $B ( U )$ the Bergman space. Now, if (2.2) has a solution u in for example $L ^ { 2 } ( U ) \bigcap { C ^ { 1 } ( { \overline { { U } } } ) }$ ), it follows from (2.3) tha $\kappa f$ is the one with minimal norm in $L ^ { 2 } ( U )$ since it is orthogonal to $B ( U )$ 

Further examples of integral representation of solutions will be given in the exercises. 

## §3. Analytic Continuation

In Ch. 1 we found that the logarithm function could be defined along any curve in the plane that avoids the origin. This is an instance of analytic continuation, a notion that we now shall make precise. A function element is an ordered pai $( f , D )$ , where $_ D$ is an open disk and $f \in A ( D )$ . Suppose that $\gamma \colon [ 0 , 1 ] \to \Omega$ is a curve and we are given $f _ { 0 } \in A ( D ( \gamma ( 0 ) , r _ { 0 } ) )$ . We say that ${ f } _ { 0 }$ (or more precisely $( f _ { 0 } , D ( \gamma ( 0 ) , r _ { 0 } ) ) )$ can be continued along $\gamma$ if there are number $0 = s _ { 0 } < s _ { 1 } < \cdot \cdot \cdot < s _ { n } = 1$ nd function elements $( f _ { j } , D _ { j } )$ such that $\gamma ( 0 )$ ) is the center o $D _ { 0 } , \gamma ( 1 )$ ) is the center o $D _ { n } , \gamma ( [ s _ { j } , s _ { j + 1 } ] ) \subset$ $D _ { j }$ , and $f _ { j } = f _ { j + 1 }$ n $D _ { j } \cap D _ { j + 1 }$ hich by the assumption is nonempty). Note that if $\pmb { g }$ is a continuation of f along $\gamma ,$ , then $\pmb { f }$ is a continuation of $\pmb { \mathscr { s } }$ along -y. 

3.1 Proposition. Any two continuations of f $\pmb { f _ { 0 } }$ long - $\gamma$ coincide, i.e., if we hav $0 = s _ { 0 } < s _ { 1 } < \cdot \cdot \cdot < s _ { n } = 1 , 0 = \sigma _ { 0 } < \sigma _ { 1 } < \cdot \cdot \cdot < \sigma _ { m } = 1$ and corresponding function elemen $( f _ { j } , D _ { j } )$ ) an $( g _ { k } , \tilde { D } _ { k } )$ k), the $f _ { n } = g _ { m }$ in $D _ { n } \cap \tilde { D } _ { m }$ 

Hence, we can talk about the continuation of ${ f } _ { 0 }$ along - $\gamma .$ 

Proof. Assume the contrary. Then there are i and $j$ such that $\left\{ s _ { i } , s _ { i + 1 } \right\} \cap$ $[ \sigma _ { j } , \sigma _ { j + 1 } ] \neq \emptyset , f _ { i } \neq g _ { j }$ on $D _ { \bullet } \cap { \tilde { D } } _ { j }$ , and $_ { i + j }$ s minimal. We also may assume that $\begin{array} { r } { { \pmb { \mathscr { s } } } _ { \acute { \pmb { \imath } } } \geq { \pmb { \sigma } } _ { j } } \end{array}$ Then i ${ \mathfrak { i } } \geq 1$ nd s $s _ { i } \in \left[ \sigma _ { j } , \sigma _ { j + 1 } \right]$ Thus, ' $\gamma ( s _ { i } ) \in D _ { i - 1 } \cap D _ { i } \cap \tilde { D } _ { j }$ 

Since $i + j$ is minimal and $\left[ s _ { i - 1 } , s _ { i } \right] \cap \left[ \sigma _ { j } , \sigma _ { j + 1 } \right] \neq \emptyset$ 0, necessari $f _ { i - 1 } = g _ { j }$ on $D _ { i - 1 } \cap \tilde { D } _ { j }$ 3. Henc $g _ { j } = f _ { i - 1 } = f _ { i }$ t o $\mathsf { D } _ { i - 1 } \cap D _ { i } \cap \bar { D } _ { j }$ ;, but sinc $\bar { D } _ { j } \cap D _ { i }$ is connected, we must ha $g _ { j } \ = \ f _ { i }$ on the whole $\tilde { D } _ { j } \cap D _ { i }$ , which is a contradiction. □ 

Notice that an analytic function has a continuation from the center of a disk to the entire disk if and only if its power series at the center converges in the whole disk. Hence, the definition of analytic continuation along a curve also provides, at least in principle, a method to perform the continuation if it exists at all; cf. Exercise 19. In practice, however, one often can use some other representation of the continuation. 

## 3.2 Example (The Gamma Function). The formula

$$
\Gamma (z) = \int_ {0} ^ {\infty} t ^ {z - 1} e ^ {- t} d t
$$

defines an analytic function for $\mathbf { R e } z > 0$ that is called the Gamma function. An integration by parts reveals tha $z \Gamma ( z ) = \Gamma ( z + 1 )$ ). Since $\Gamma ( 1 ) = 1$ , it follows th ${ \Gamma ( \pmb { n } ) = ( \pmb { n } - 1 ) ! }$ for positive integers n and tha $\Gamma ( z )$ has a meromorphic continuation to the entire plane with poles at the points $0 , - 1 , - 2 , \ldots$ 

3.3 Example. Consider the function f $\pmb { f } ( \pmb { z } )$ efined in the unit disk by 

$$
f (z) = \frac {1}{\sqrt {\pi}} \sum_ {1} ^ {\infty} \frac {1}{\sqrt {n}} z ^ {n}.
$$

We claim that $( f , U )$ can be continued along any curve from U that avoids the points 1 and 0 sic!. To begin with, $\begin{array} { r } { \int _ { 0 } ^ { \infty } \exp ( - n t ^ { 2 } ) d t = \sqrt { \pi / n } / 2 } \end{array}$ , one finds that $\pmb { f } ( z )$ coincides with 

$$
F (z) = \frac {2}{\pi} \int_ {0} ^ {\infty} \frac {z}{e ^ {t ^ {2}} - z} d t\tag{3.1}
$$

in the unit disk, and therefore the formula (3.1) provides a continuation of $\pmb { f }$ along any curve that does not intersect the half-axis $\lbrack 1 , \infty )$ . Let ${ \cal F } _ { - } ( z )$ denote $F ( z )$ below $\lbrack 1 , \infty )$ ) and $F _ { + } ( z )$ above. We claim that ${ \cal F } _ { - } ( z )$ can be continued across any point in $( 1 , \infty )$ ). To see this, use Cauchy's theorem and move the path of integration in (3.1) from, say $1 / R$ to $\pmb { R }$ a little bit into the upper half-plane. If the modified path is sufficiently near the positive real axis, then its image under $\tau \mapsto \mathbf { e x p } ( \tau ^ { 2 } )$ will run in the upper half-plane, and hence the resulting integral will provide a continuation of F_ across $\pmb { F } _ { - }$ the real axis between $\exp ( 1 / R ^ { 2 } )$ and $\mathbf { e x p } ( R ^ { 2 } )$ . In the same way, $F _ { + }$ can he continued a little bit below $( 1 , \infty )$ . By Exercise 23 

$$
\lim _ {\epsilon \rightarrow 0} F (x + i \epsilon) - F (x - i \epsilon) = \frac {1}{\sqrt {\log x}}\tag{3.2}
$$

and hence, by uniqueness, 

$$
F _ {-} (z) = F _ {+} (z) - \frac {1}{\sqrt {\log z}}
$$

in a neighborhood of $( 1 , \infty )$ , where $\widehat { \mathbf { \Omega } } \sqrt { \log { z } }$ is the branch that is positive on $( 1 , \infty )$ ). If it is continued from a point in $( 1 , \infty )$ along a closed curve that surrounds 1 but not $^ { 0 , }$ then one ends up with its negative. We leave it to the reader to determine the continuation of $\pmb { f } ( \pmb { z } )$ along an arbitrary curve avoiding 0 and 1. 

Analytic continuation plays an important role in Section 5 below, 

3.4 The Monodromy Theorem. Suppose that S $\Omega \subset \mathbb { P }$ s simply connected and $( f , D )$ is a function element that can be continued along any curve in c that starts at the center of D. Then there is a $g \in A ( \Omega )$ such that $\pmb { f } = \pmb { g }$ n D. 

Proof. It is enough to show the following: If r and $\Gamma _ { 0 }$ are curves that begin at the center of $_ { D }$ and terminate at $\beta ,$ and g and go are the continuations of $\pmb { f }$ along r and r $\Gamma _ { 0 }$ respectively, then $\textbf { \em g } = \textbf { \em g } _ { 0 }$ Assume the contrary. Since continuation along a curve is reversible, we thus have a closed curve $\gamma _ { 0 } = - \Gamma + \Gamma _ { 0 }$ such that go $\neq g$ s the continuation of $\pmb { g }$ long $\gamma _ { 0 }$ . Since SZ is simply connected, there is a homotopy $\gamma _ { t }$ $\gamma _ { t } ( 0 ) = \gamma _ { t } ( 1 ) = \beta$ (why?) between $\gamma _ { 0 }$ o and $\gamma _ { 1 } \colon \{ 0 , 1 \} \to \beta .$ /3. L $\pmb { g } _ { t }$ gt be the continuation of g along $\gamma _ { t }$ t. It is clear that $g _ { 1 } = g$ . Now fix a t. Then there ar $0 = s _ { 0 } < s _ { 1 } < \cdot \cdot \cdot < s _ { n } = 1$ and $( f _ { j } , D _ { j } )$ such tha $\gamma _ { t } ( [ s _ { j } , s _ { j + 1 } ] ) \subset D _ { j }$ $\pmb { f _ { 0 } } = \pmb { g } .$ g, an $f _ { n } ~ = ~ g _ { t }$ Let e be the least distance between $\gamma _ { t } ( [ s _ { j } , s _ { j + 1 } ] ) { \mathrm { ~ a n d ~ } } \Omega \setminus D _ { j } , j = 0 , \ldots , n$ . By compactness there is a $\delta > 0$ such that $\vert \gamma _ { t } ( s ) - \gamma _ { u } ( s ) \vert < \epsilon \mathrm { ~ i f ~ } \vert u - t \vert < \delta$ . Take such a u. Then $( f _ { j } , D _ { j } )$ s also a continuation along $\gamma _ { \pmb { u } }$ and hence $\pmb { g _ { u } } = \pmb { g _ { t } }$ Thus $\{ t \in [ 0 , 1 ] ; \ g _ { t } = \overset { \cdot } { g } \}$ is open and (trivially) closed and therefore equal to the whole interval [0, 11. Henc ${ \pmb { g } } _ { \bf 0 } = { \pmb { g } }$ g, which contradicts our assumption. 

3.5 Remark. What we in fact proved was: $I f \left( f , D \right)$ an be continued along any curve in 9 that starts at the center of D, then the continuation along a closed null-homotopic curve must be f itself. Incidentally, by considering, $\mathbf { e . g . } , \sqrt { \log z }$ in $\Omega = \mathbb { C } \setminus \{ 0 , 1 \}$ }, this proves that the curve in Example 3.8 in Ch. 1 is not null-homotopic. 

## §4. Simply Connected Domains

We now will sum up the various conditions on an open set that we have met thus far, which are equivalent to simple connectedness. 

4.1 Theorem. Suppose that $\Omega \subset _ { \neq } \mathbb { C }$ s connected. Then the following statements are equivalent: 

(a) l is homeomorphic to the unit disk. 

(b) f is simply connected. 

(c) Any closed curve in Sl is null-homologous. 

(d) P \ fl is connected. 

(e) Sl is conformally equivalent to the unit disk. 

(f) The monodromy theorem holds. 

(g) Any $f \in A ( \Omega )$ can be approximated u.c. in Sl by polynomials. 

(h) $\textstyle \int _ { \gamma } f d z = 0 ~ f o r$ ny closed -y and $f \in A ( \Omega )$ 

(i) Any $f \in A ( \Omega )$ has a primitive function in 0. 

(j) Any nonvanishing $f \in A ( \Omega )$ has a logarithm in Q. 

In Ch. 4 we will add an additional equivalent condition, namely, 

(k) Each real harmonic function u in 12 is the real part of some $f \in A ( \Omega )$ 

4.2 Remark. Notice that (a) to (d) are purely topological properties of an open set in $\mathbb { R } ^ { 2 } .$ , and they are still equivalent even if we remove the assumption tha $\mathbb { c } \setminus \Omega \ne \emptyset$ It is clear that $( { \bf a } )  ( { \bf b } )  ( { \bf c } ) :$ cf. Proposition 3.7 in Ch. 1. However, it is not at all obvious that (c) implies (a). The corresponding statement for domains in higher dimensional $\mathbb { R } ^ { N }$ is not true. More precisely, there are connected domains with vanishing homology groups that are not contractible, as well as contractible domains that are not homeomorphic to the ball in $\mathbb { R } ^ { N }$ 

Proof. Clearly, $( { \bf a } )  ( { \bf b } )  ( { \bf c } )$ . From Cauchy's homology theorem it follows that (c) implies (h), and in Ch. 2 we saw tha $( \mathbf { h } )  ( \mathbf { i } )  ( \mathbf { j } )$ $\mathbf { \Sigma }  ( \mathbf { e } )  ( \mathbf { a } )$ ; therefore all of them are equivalent. Thus (d), (f), and (g) remain. 

The Monodromy theorem states that (f) follows from (b). Conversely, suppose that (f) holds and take $w \in \mathbb { C } \setminus \Omega$ Any function element $( f , D )$ in S1, wher $\pmb { f } ( z )$ is some branch o $\log ( z - w )$ in D, can be continued analytically along any curve in Q. Thus if the monodromy theorem holds, there is a global function $\pmb { g } ( \pmb { z } )$ that coincides wit $\pmb { f } ( z )$ on D. Hence, by uniqueness, ex $\pmb { g } ( z ) = \pmb { z } - \pmb { w }$ in Sl so tha $g ^ { \prime } ( z ) = ( z - w ) ^ { - 1 }$ and hence 

$$
\operatorname{Ind} _ {\Gamma} (w) = \frac {1}{2 \pi i} \int_ {\Gamma} \frac {d z}{z - w} = \frac {1}{2 \pi i} \int_ {\Gamma} g ^ {\prime} (z) d z = 0
$$

for all closed curves r. Thus all closed curves are null-homologous in SZ, and hence (f) is equivalent to the first group of conditions. 

By Runge's theorem (more precisely, Corollary 1.6), (d) implies (g), which in turn implies (h). Hence, it just remains to see that (d) follows from the others. If (d) is false, then $\mathbb { P } \setminus \Omega$ consists of two disjoint compacts H and K, where K is compact in C and H contains $\infty .$ Let $W = \Omega \cup K$ Sinc $W = \mathbb { P } \setminus H$ , it is open and K is compact in W. Take $\phi \in C _ { 0 } ^ { \infty } ( W )$ 

with $\phi \equiv 1$ in a neighborhood of $\pmb { K }$ , and choos $\alpha \in \mathcal K$ . Then 

$$
1 = - \frac {1}{\pi} \int \frac {\partial \phi}{\partial \bar {\zeta}} \frac {d \lambda (\zeta)}{\zeta - \alpha}.\tag{4.1}
$$

Note tha $\partial \phi / \partial { \bar { \zeta } }$ has its support in Q. (Intuitively, one should think of $\partial \phi / \partial { \bar { \zeta } }$ as a curve in S2 with index 1 a ${ \pmb \alpha } .$ . Then (4.1) immediately contradicts (h).) If (i) holds, there is an analytic f in 0 such tha ${ f ^ { \prime } = ( z - \alpha ) ^ { - 1 } }$ and hence 

$$
\int \frac {\partial \phi}{\partial \bar {\zeta}} f ^ {\prime} (\zeta) d \lambda (\zeta) = - \int \frac {\partial^ {2} \phi}{\partial \bar {\zeta} \partial \zeta} f (\zeta) d \lambda (\zeta) = \int \frac {\partial \phi}{\partial \zeta} \frac {\partial f}{\partial \bar {\zeta}} d \lambda (\zeta) = 0,
$$

which is a contradiction. 

□ 

4.3 Remark. In the proof we used the fact that a compact set $\pmb { K }$ in the plane is connected if and only if it has no nontrivial clopen (relativel closed and open) subset. It is not true that each component of $\pmb { \kappa }$ is clopen; for example, a Cantor set is totally disconnected, i.e., each componen consists of just one single point. However, for eac $a \in K$ the component of K containing a is the intersection of all clopen subsets of K that contain $\pmb { a } ,$ 

## §5. Analytic Functionals and the Fourier-Laplace Transform

A continuous linear functiona $\pmb { \mu }$ on the space of entire functions $\pmb { A } ( \pmb { \mathbb { C } } )$ $\mu \in A ^ { \prime } ( \mathbb { C } )$ , is called an analytic functional. It is carried by the compact set K if for each open $\omega \supset { \mathcal { K } }$ there is a constan $C _ { \omega }$ such that 

$$
| \mu (f) | \leq C _ {\omega} \sup _ {\omega} | f |, \quad f \in A (\mathbb {C}),
$$

and any $\mu \in A ^ { \prime } ( \mathbb { C } )$ is carried by some compact set K. In fact, since the family of sets 

$$
V _ {K, \epsilon} = \{f \in A (\mathbb {C}); \sup _ {K} | f | <   \epsilon \}, \quad \epsilon > 0, \quad K \subset \mathbb {C}
$$

is a basis for the topology on $A ( \mathbb { C } ) , \mu ^ { - 1 } ( U )$ must contain some $V _ { K , e } ,$ and hence $\pmb { \mu }$ is carried by K. By the maximum principle it follows that if $\mathbb { P } \backslash \kappa$ and $\mathbb { P } \setminus \kappa ^ { \prime }$ have the same unbounded component (the one containing oo), then $\pmb { \mu }$ is carried by K if and only if it is carried by $\kappa ^ { \prime }$ . Hence, it is natural to restrict to carriers with connected complements. Such compacts are called polynomially convex in C (cf. Exercise 5). For example, the functional 

$$
\mu (f) = \int_ {0} ^ {1} f (z) d z
$$

is carried by any reasonable curve joining 0 and 1. For another example, let $\phi$ be analytic in $\mathbb { P } \backslash \cal { K }$ Take a cut-off function $x$ that is identically 1 in a neigborhood o $\pmb { K }$ , or take a se $\omega \supset { \cal K }$ with reasonably smooth boundary, and let 

$$
\mu (f) = - \frac {1}{\pi} \int f \phi \frac {\partial \chi}{\partial \bar {z}} d \lambda (z) = \frac {1}{2 \pi i} \int_ {\partial \omega} f \phi d z.\tag{5.1}
$$

Since this expression is independent of the particular choice of $x$ or w $( \boldsymbol { \mathsf { w h y } } )$ $\pmb { \mu }$ so defined is an analytic functional that is carried by $\kappa$ . Actually, any functional carried by $\pmb { K }$ is of this kind. To see this, first notice that by the Hahn-Banach theorem $\pmb { \mu }$ can be extended to a functional on $C ( \varpi )$ and hence is represented by a measure $\tilde { \pmb { \mu } }$ on $\varpi .$ Thus we can define 

$$
\phi (z) = \mu \left(\frac {1}{z - \cdot}\right) = \int \frac {d \tilde {\mu} (\zeta)}{z - \zeta},
$$

and by varying $\omega$ this defines a $\phi$ that is analytic in $\mathbb { P } \setminus { \cal K }$ and $\mathfrak { \textbf { 0 } }$ at $\infty$ . It is easily verified that $\phi$ represents $\pmb { \mu }$ in the sense (5.1). 

For $\mu \in A ^ { \prime } ( \mathbb { C } )$ we define the Fourier-Laplace transform 

$$
\hat {\mu} (z) = \mu \left(e ^ {z}\right).
$$

This is an entire function and $\pmb { \mu } = \pmb { 0 } \mathrm { i } \mathbf { f } \hat { \pmb { \mu } } = 0$ In fact, after differentiating and evaluating at 0 (keeping in mind that $\pmb { \mu }$ can be represented by some measure) it follows that $\pmb { \mu }$ vanishes on all polynomials, and the polynomials are dense in $\pmb { A } ( \mathbb { C } )$ ). If $\pmb { \mu }$ is carried by $\kappa$ , then 

$$
| \hat {\mu} (z) | \leq C _ {\omega} e ^ {H _ {\omega} (z)}, \quad \omega \supset K,\tag{5.2}
$$

where $\smash { H _ { \omega } ( z ) }$ is the 1 homogeous function 

$$
H _ {\omega} (z) = \sup _ {\zeta \in \omega} (\operatorname{Re} z \zeta).
$$

Recall that a compact set $\kappa \subset \mathbb { C }$ s convex if its intersection with each line is connected. If $\pmb { K }$ is convex, then 

$$
K = \{z; \operatorname{Re} z \zeta \leq H _ {K} (\zeta), \zeta \in \mathbb {C} \}.\tag{5.3}
$$

This follows from the Hahn-Banach theorem since any real linear functional on $\Re ^ { 2 }$ 2 has the form z '--f Re $\zeta z ;$ see also Exercise 36. 

An entire function $h ( z )$ that satisfies $| h ( z ) | \leq C \exp ( C | z | )$ is said to be of exponential type. Hence, the Fourier-Laplace transform of eac $\mu \in A ^ { \prime } ( \mathbb { C } )$ is of exponential type. However, the converse is also true. More precisely, we have 

5.1 Theorem (Polya). If K $\kappa \subset \mathbb { C }$ compact and convex and $h ( z )$ is an entire function satisfying (5.2), then $\pmb { h } ( z )$ is the Fourier-Laplace transform of a unique $\mu \in A ^ { \prime } ( \mathbb { C } )$ that is carried by $\pmb { K }$ 

Proof. The proof consists in constructing the desired analytic functional by means of the so-called Borel transform. Given an entire function f of exponential type, the Borel transform is defined near oo (for z with $H _ { K } ( 1 / z ) < 1 )$ by 

$$
B f (z) = \frac {1}{z} \int_ {0} ^ {\infty} f (\lambda / z) e ^ {- \lambda} d \lambda .
$$

This clearly defines an analytic function in a neighborhood of $\infty$ that vanishes at $\infty$ . We claim that if $\pmb { \mu }$ t is defined via (5. $\left( \phi = B f \right)$ ), the ${ \hat { \mu } } = f$ To this end first notice th $B f \equiv 0$ implies tha $\pmb { f } \equiv \mathbf { 0 }$ differentiate w $\mapsto B f ( 1 / w ) / w$ and evaluate at $\pmb { w } = \pmb { 0 } )$ Hence it is enough to show that if $\phi$ is analytic near $\infty ,$ , say fo $| z | > R / 2$ , and vanishes at oo and $\pmb { \mu }$ is the corresponding functional, then $B \hat { \mu } = \phi .$ However, since 

$$
2 \pi i \hat {\mu} (\zeta) = \int_ {| w | = R} \phi (w) e ^ {\zeta w} d w,
$$

we have fo $| z | > R$ that 

$$
2 \pi i B \hat {\mu} (z) = \frac {1}{z} \int_ {0} ^ {\infty} \left(\int_ {| w | = R} \phi (w) e ^ {\lambda w / z} d w\right) e ^ {- \lambda} d \lambda .
$$

By the change of variables ${ w / z } \mapsto { w }$ and Fubini's theorem the expression on the right-hand side equals 

$$
\int_ {| w | = R / | z |} \phi (z w) \left(\int_ {0} ^ {\infty} e ^ {\lambda (w - 1)} d \lambda\right) d w = \int_ {| w | = R / | z |} \frac {\phi (z w) d w}{1 - w} = 2 \pi i \phi (z),
$$

where the last equality holds because 0 is analytic in $\phi$ $| z | > R$ and vanishes at $\infty .$ 

To see that p is carried by K if K is convex, we have to verify that $\pmb { \mu }$ $\kappa$ $B f$ has an analytic continuation to the se $\mathbb { P } \setminus K$ . For any real $\pmb \theta$ let $\Gamma _ { \pmb { \theta } }$ be the half-lin $0 \leq t \mapsto e ^ { i \pmb \theta } t$ and let 

$$
B _ {\theta} f (z) = \int_ {\Gamma_ {\theta}} f (\lambda) e ^ {- \lambda z} d \lambda = \int_ {0} ^ {\infty} f (e ^ {i \theta} t) e ^ {- e ^ {i \theta} t z} e ^ {i \theta} d t.
$$

Since $\mathbb { R e } ( e ^ { i \theta } z ) > H _ { K } ( e ^ { i \theta } )$ if and only if the same equality holds for some $\omega \supset \kappa$ instead of $\kappa .$ the condition (5.2) implies that $B _ { \pmb { \theta } } \pmb { f }$ is analytic in the half-plan $\Pi _ { \pmb \theta } = \{ \mathrm { R e } e ^ { i \pmb \theta } z > H _ { K } \dot { ( } e ^ { i \pmb \theta } \dot { ) } \}$ }. For all large z with $e ^ { i \theta } z$ real and positive, a simple change of variable reveals that $\boldsymbol { B _ { \theta } f ( z ) } ~ = ~ \boldsymbol { B f ( z ) }$ Hence they coincide on their common set of definition, and hence $B f ( z )$ has.a continuation to the union of all the sets $\Pi _ { \pmb { \theta } }$ which, in view of (5.3), is precisely $\mathbb { P } \setminus { \cal K }$ 

We conclude with a related result. 

5.2 Theorem (Paley-Wiener). Suppose that f (z) is an entire function $\textstyle f ( z )$ such that 

$$
| f (z) | \leq C e ^ {A | z |}
$$

and 

$$
\int_ {- \infty} ^ {\infty} | f (x) | ^ {2} d x <   \infty .\tag{5.4}
$$

Then there is a $g ( t ) \in L ^ { 2 } ( \cdots A , A )$ such that 

$$
f (z) = \int_ {- A} ^ {A} g (\xi) \mathrm{e} ^ {i z \xi} d \xi .\tag{5.5}
$$

Note that the converse is immediate in view of Plancherel's theorem since $\pmb { f } ( - \pmb { x } )$ s the Fourier transform of ${ \pmb g } .$ 

Proof. As in the preceding proof, we find that the Borel transform $B f ( z )$ is analytic in $\{ | z | > A \}$ However, in view of the assumption (5.4), it follows that in fac $B _ { 0 } f ( z )$ ) is defined fo $\mathbf { R e } z > 0$ 0 and $B _ { \pmb { \pi } } \pmb { f }$ for $\tt R e z < 0$ and therefore $B f ( z )$ is analytic in the complement of the interval $\{ - i A , i A \}$ Now le $f _ { \epsilon } ( x ) = \dot { f } ( x ) \mathrm { e } ^ { - \epsilon | x | }$ l. Then 

$$
\hat {f} _ {\epsilon} (\xi) = \int_ {- \infty} ^ {\infty} f _ {\epsilon} (t) \mathrm{e} ^ {- i t \xi} d t = B _ {0} f (\epsilon + i \xi) - B _ {\pi} f (- \epsilon + i \xi),
$$

which tends to 0 when $\epsilon  0 \mathrm { i f } | \xi | > A .$ . On the other hand, since $f _ { \epsilon }  f$ in $L ^ { 2 }$ , Plancherel's theorem implies tha $\hat { f } _ { \epsilon }  \hat { f }$ in $\scriptstyle { { \cal L } } ^ { 2 }$ , and henc $\hat { f } ( \boldsymbol { \xi } ) = 0$ for $\vert \xi \vert > A$ . If $\pmb { g } = \pmb { \hat { f } } ;$ then (5.5) holds for real z by the inversion formula,and as both sides are entire functions, it holds for all z. 口

## §6. Mergelyan's Theorem

Let K be a compact set in the plane and suppose that f is a complex function on K that can be uniformly approximated by analytic polynomials on K. It then follows that f is continuous on K and analytic in the interior. If any such f can be approximated uniformly by polynomials, then the complement of K must be connected; cf. the discussion after Runge's theorem. 

6.1 Mergelyan's Theorem. Let K be a compact-set in the plane such that the complement is connected, and suppose that f is continuous on K and analytic in the interior of K. To each $\epsilon > 0$ there is a polynomial such that $| f - p | < \epsilon$ on K. 

Notice that Runge's theorem applies only if f is analytic in a neighbor hood of $\kappa$ , and therefore Mergelyan's theorem is considerably stronger. In particular, if the interior of K is empty, any continuous function can be approximated uniformly by analytic polynomials. If K is an interval, this is the classical Weierstrass' theorem. This section is devoted to the proof of Mergelyan's theorem. 

Proof. To begin with, we can extend f to a continuous function with compact support in $\mathbb { C }$ , which we also denote f. This is an application of Tietze's extension theorem. Let $\omega ( \delta )$ be the modulus of continuity o $\pmb { f }$ 

$$
\omega (\delta) = \sup \{| f (z) - f (w) |; | z - w | <   \delta \}.
$$

Since $\pmb { f }$ is uniformly continuous, $\omega ( \delta ) \to 0$ when $\delta  0$ . Hence, it is enough to find, for each 6, a polynomial $\pmb { p }$ such that 

$$
| f (z) - p (z) | \leq C \omega (\delta), \quad z \in K,\tag{6.1}
$$

where $^ { c }$ is independent of 6. In what follows, $_ { c }$ denotes such a constant, but it can be different in different places. 

Let $\phi$ be a smooth positive function with support in $D ( \mathbf { 0 } , \mathbf { 1 } / \mathbf { 2 } )$ such that $\textstyle \int \phi d \lambda = 1$ 1, and le $\phi _ { \delta } ( z ) = \delta ^ { - 2 } \phi ( z / \delta )$ . The function 

$$
\Phi (z) = f * \phi_ {\delta} (z) = \int \phi_ {\delta} (z - w) f (w) d \lambda (w) = \int \phi_ {\delta} (w) f (z - w) d \lambda (w)
$$

is then smooth, and since 

$$
f (z) - \Phi (z) = \int (f (z) - f (z - w)) \phi_ {\delta} (w) d \lambda (w),
$$

it follows that 

$$
| f (z) - \Phi | \leq \omega (\delta).\tag{6.2}
$$

Moreover, 

$$
\frac {\partial \Phi}{\partial \bar {z}} = \int \frac {\partial \phi_ {\delta}}{\partial \bar {w}} (w) f (z - w) d \lambda (w) = \int \frac {\partial \phi_ {\delta}}{\partial \bar {w}} (w) (f (z - w) - f (z)) d \lambda (w)
$$

(sinc $\int ( \partial \phi _ { \delta } / \partial { \bar { w } } ) ( w ) d \lambda ( w ) = 0 )$ 0), and hence we get the est 

$$
\left| \frac {\partial \Phi}{\partial \bar {z}} \right| \leq \frac {C \omega (\delta)}{\delta},\tag{6.3}
$$

since $\begin{array} { r } { \int | \partial \phi _ { \delta } / \partial \bar { w } | d \lambda ( w ) \leq C / \delta } \end{array}$ 6. Thus, we have approximated f so far by the function 4, which at least is analytic at points in K that have distance more than 6 to $\partial \kappa$ . Let H denote the support o $\partial \Phi / \partial { \bar { \boldsymbol { w } } }$ . The crucial part of the proof is contained in the following proposition. 

6.2 Proposition. There is an open neighborhood f2 of K and a continuous function ${ \bf r } ( \zeta , z )$ defined for $\zeta \in H$ and $z \in \Omega$ such that ${ \bf r } ( \zeta , z )$ is holomorphic for $z \in \Omega$ 

$$
\left| r (\zeta , z) - \frac {1}{\zeta - z} \right| \leq \frac {C \delta^ {2}}{| \zeta - z | ^ {3}},
$$

and 

$$
| r (\zeta , z) | \leq \frac {C}{\delta},
$$

where the constant C is independent of $\delta .$ 

Taking this proposition for granted, it is now easy to conclude the proof of the theorem. By formula (1.7) in Ch. 1 we have that 

$$
\Phi (z) = - \frac {1}{\pi} \int_ {H} \frac {(\partial \Phi / \partial \bar {\zeta}) d \lambda (\zeta)}{\zeta - z}.
$$

Now the function 

$$
F (z) = - \frac {1}{\pi} \int_ {H} r (\zeta , z) \frac {\partial \Phi}{\partial \bar {\zeta}} d \lambda (\zeta)
$$

is analytic in $\Omega \supset { \cal K }$ , and by (6.3) 

$$
\left| F (z) - \Phi (z) \right| \leq \frac {C \omega (\delta)}{\delta} \int_ {H} \left| r (\zeta , z) - \frac {1}{\zeta - z} \right| d \lambda (\zeta).
$$

In this integral we estimate the integrand b $C / \delta + | \zeta - z | ^ { - 1 }$ when $| \zeta - z | \leq \delta$ and by $C \delta ^ { \bar { 2 } } / | \zeta - z | ^ { 3 }$ when $| \zeta - z | > \delta$ n any case, we get the estimate $C \omega ( \delta )$ where C is independent of 6. In combination with (6.2) we get that $^ { c }$ $| f ( z ) - F ( z ) | \leq C \omega ( \delta )$ on $\kappa$ and since $\pmb { F }$ s analytic in a neighborhood of K, we can apply Runge's theorem and obtain a polynomial p such that $\pmb { p }$ (6.1) holds. □ 

It remains to prove Proposition 6.2, and to this end we need yet another result. 

6.3 Proposition. Let D be a disk with radius 6 and E a connected compact subset with diameter at least 6 such that $\mathbb { P } \backslash E$ is also connected. Then there is a smooth functio $r ( \zeta , z )$ defined f $z \in \mathbb { P } \setminus$ \ E and $\zeta \in D$ that is analytic in z and satisfies 

$$
\left| r (\zeta , z) - \frac {1}{\zeta - z} \right| \leq \frac {C \delta^ {2}}{| \zeta - z | ^ {3}}\tag{6.4}
$$

and 

$$
| r (\zeta , z) | \leq \frac {C}{\delta},\tag{6.5}
$$

where the constant $^ { c }$ is independent of 6. 

Proof. By a change of scale and a translation we may assume that $\delta = 1$ and that D is the unit disk U. Note that in particular it is <sub>necessary</sub> <sub>to</sub> find an analytic functio $\pmb { g } ( z )$ ) in $\mathbb { P } \setminus \cal E$ that is bounded, and such that 

$$
z g (z) \rightarrow 1 \quad \text { when } \quad z \rightarrow \infty .\tag{6.6}
$$

The latter condition means that $g ( \infty ) = 0$ and that its derivative at oo is I with respect to the coordinat $\pmb { w } = 1 / z$ It follows from the Riemann mapping theorem and its proof that such functions exist, and that if $\pmb { g } ( z )$ is such a function with minimal sup norm, then $\pmb { g } ( \pmb { z } )$ is in fact a bijection onto some disk $D ( 0 , t )$ ). Now Proposition 3.5 in Ch. 2 applies to the inverse of the functio $z \mapsto g ( z / t ) / t$ t, and hence the diameter of the set $_ { t F }$ is less than $\mathbf { 4 } ;$ so $t < 4$ and thus $| g ( z ) | < 4$ 

For fixed $\zeta \in U$ and $| z \mathrel { \mathop { \sim } } \zeta | > 2$ we have 

$$
g (z) = \frac {1}{z - \zeta} + \frac {a _ {2} (\zeta)}{(z - \zeta) ^ {2}} + \mathcal {O} \left(\frac {1}{| z - \zeta | ^ {3}}\right).
$$

If we define 

$$
r (\zeta , z) = g (z) - a _ {2} (\zeta) g ^ {2} (z),\tag{6.7}
$$

then 

$$
r (\zeta , z) - \frac {1}{z - \zeta} = \mathcal {O} \left(\frac {1}{| z - \zeta | ^ {3}}\right)
$$

when $z  \infty$ . Now 

$$
a _ {2} (\zeta) = \frac {1}{2 \pi i} \int_ {| z | = R} (z - \zeta) g (z) d z = b - \zeta ,
$$

where $\begin{array} { r } { \pmb { b } = \left( 1 / 2 \pi i \right) \int _ { | z | = R } z g ( z ) d z } \end{array}$ . We can change the path of integration to the unit circle, and since $| g | \leq 4$ , we then get that $| b | \leq 4$ and hence also the estimate (6.5). Finally, the function 

$$
z \mapsto (z - \zeta) ^ {3} \left(r (\zeta , z) - \frac {1}{z - \zeta}\right)
$$

is analytic in $\mathbb { P } \setminus \cal E$ (it is bounded when $z  \infty$ and hence it has removable singularity at oo), and it is bounded by some constan $C$ in $U \setminus \pmb { E }$ that is independent of $\zeta \in U$ ; therefore, by the maximum principle it is bounded by the same constant in $\mathbb { P } \setminus \cal E$ Thus (6.4) holds. O 

Proof of Proposition 6.2. We can cover H by a finite number of disks $D _ { j }$ with radii 26 and centers outside K. Moreover, since the complement of K is connected, in each $D _ { j }$ j we can find a set $E _ { j }$ of diameter at least 26 that does not intersect K (there must be a curve from the center to the boundary that does not intersec $\kappa )$ ). For each $D _ { j }$ let $r _ { j } ( \zeta , z )$ be the functions given by Proposition 6.3, and le $\Omega = \cap \mathbb { P } \ \backslash \ E _ { j }$ Then clearly $\Omega \supset { \cal K }$ , and if $\phi _ { j }$ is a partition of unity subordinate to the open cover $D _ { j }$ of the compact set H, then 

$$
r (\zeta , z) = \sum_ {j} \phi_ {j} (\zeta) r _ {j} (\zeta , z)
$$

has the required properties. 

6.4 Remark. Essentially the same proof also gives the following more general result: <sup>Suppose</sup> <sup>tha</sup> $\kappa \subset \mathbb { P }$ is compact and P \ K has a finite number of components. Choose one point aj from each component. Then ${ \pmb { a } } _ { j }$ any $f \in C ( K ) \cap A ( \operatorname { i n t } ( K ) )$ <sub>an</sub> <sub>be</sub> <sub>uniformly</sub> approximated by rationals with poles only at the points $\pmb { a } _ { j }$ . 

## Supplementary Exercises

Exercise 1. Show that if $\Omega \subset \mathbb { C }$ is bounded, then $\mathbb { P } \setminus \Omega$ s connected if and only $\operatorname { i f } \mathbb { C } \setminus \Omega$ is. Give a counterexample when S2 is unbounded. 

Exercise 2. Let $\Omega = \{ z ; \ | z | < 1 , \ | 2 z - 1 | > 1 \}$ and $f \in A ( \Omega )$ . Show that there are polynomia ${ \pmb { p _ { n } } }$ p,n such t $p _ { n } \to f \ u . c$ . in P. What can be said about f if ${ p _ { n } } \to f$ iformly in S2? 

Exercise 3. Show that there are polynomial ${ \pmb p _ { \pmb n } }$ , such that li ${ \pmb p _ { \mathscr { n } } } = { \pmb 0 }$ in $\mathbb { C } \setminus \left\{ 0 \right\}$ and $\pmb { p _ { n } ( 0 ) } = 1$ 

Exercise 4. Do polynomials ${ \pmb { p _ { n } } }$ exist such that ${ p } _ { n } ( z )$ is equal to 1 when Im $z > 0$ , 0 when Im $z = 0$ , and -1 when Im $z < 0 ?$ 

Exercise 5. For a compact $K \subset \mathbb { C }$ define the polynomially convex hull $\widehat { K } = \{ z \in \mathbb { C } ; ~ | p ( z ) | \leq \operatorname* { s u p } _ { K } | p |$ I for all polynomia ${ \pmb p } \}$ p}. Note tha $\widehat { K } \supset \kappa$ A compact set K is said to be polynomially convex ${ \widehat { K } } = K$ . Show that K is polynomially convex if and only if $\mathbb { C } \setminus { \cal K }$ is connected. 

Exercise 6. Supply the details in the following constructive proof of Runge's theorem. First consider the se $A = \{ \alpha \in \mathbb { C } \setminus K \}$ the functions $z \mapsto ( z - \alpha ) ^ { - k } , \quad k = 1 , 2 \dots ,$ can be uniformly approximated on K by rationals with poles in $\{ a _ { j } \} \}$ . A is trivially relatively closed in $\mathbf { c } \backslash \kappa$ . Take $\alpha \in A$ For $\beta$ near a 

$$
\frac {1}{z - b} = \sum_ {0} ^ {\infty} \frac {(\alpha - \beta) ^ {k}}{(z - \alpha) ^ {k + 1}}
$$

with uniform convergence on K. Henc $( z - \beta ) ^ { - 1 }$ can be approximated on K by our rationals and hence also $( z - \beta ) ^ { - k }$ for $k \geq 1$ Thus A is open. Since $\pmb { A }$ intersects each component o ${ \mathfrak { C } } \backslash K$ K, it follows tha $A = \mathbb { C } \backslash K$ . If f is analytic in a neighborhood of $\kappa$ , as usual one can express f as a Cauchy integral where the integration is performed outside $\kappa$ , and this integral then can be approximated uniformly on K by a finite Riemann sum in which the terms are functions of the ty $z \mapsto ( z - \pmb { \alpha } ) ^ { - 1 }$ for $\alpha \in \mathbb { C } \setminus K$ 

Exercise 7. Use Theorem 2.3 to prove the statement in Remark 2.2. Hint: Let $\phi _ { j }$ be a locally finite partition of unity subordinate to the open cover $\Omega _ { k }$ $( \mathbf { i . e . }$ ., locally all but a finite number of th $\phi _ { j }$ j vanish $\textstyle \sum \phi _ { j } \equiv 1$ , and to each j there is an $\pmb { n } _ { j }$ such that $\phi _ { j } \in C _ { 0 } ^ { \infty } ( \Omega _ { n _ { \ L } } ) )$ ). Le $g _ { k } = \sum ( f _ { k } - \textbf { \it f } _ { n _ { j } } ) \phi _ { j }$ . Then $\pmb { g } _ { \pmb { k } }$ is smooth i $\Omega _ { k }$ and $g _ { k } - g _ { \ell } = f _ { k } - f _ { \ell }$ S $\Omega _ { k } \cap \Omega _ { \ell }$ t. Now $\psi = \partial g _ { k } / \partial \bar { z }$ defines a global smooth function in ft and i $\partial u / \partial \bar { z } = \psi$ in St, then $f = f _ { k } - g _ { k } + u$ is a global meromorphic function with the required properties. 

Exercise 8. Show that for each $\delta { \bf \phi } > { \bf \phi 0 }$ and - $\gamma > 0$ here is a positive constant $C _ { \gamma , \delta }$ such that 

$$
\int_ {U} \frac {(1 - | \zeta |) ^ {- 1 + \delta}}{| 1 - \bar {\zeta} z | ^ {1 + \delta + \gamma}} \leq C _ {\gamma , \delta} \frac {1}{(1 - | z |) ^ {\gamma}}.\tag{*}
$$

Exercise 9. Here is an outline of a proof of the statements in Example 2.5. (i) Prove that P is bounded on $L ^ { 2 } ( U )$ By Schwarz' inequality, 

$$
| P u (z) | ^ {2} \leq C \int_ {U} \frac {(1 - | \zeta | ^ {2}) ^ {- 1 / 2}}{| 1 - \bar {\zeta} z | ^ {2}} \int_ {U} \frac {(1 - | \zeta | ^ {2}) ^ {1 / 2} | u (\zeta) | ^ {2}}{| 1 - \bar {\zeta} z | ^ {2}}.
$$

Then apply $( ^ { \star } )$ to the first integral on the right-hand side and use Fubini's theorem. 

(ii) Show that the space of analytic polynomials is dense i $B ( U )$ ). Show firs that if $f \in B ( U )$ is orthogonal to all polynomials, then $\pmb { f } = \mathbf { 0 }$ 

(iii) Verify (2.3). 

Exercise 10. Are the polynomials dense in $B ^ { p } = A ( U ) \cap L ^ { p } ( U ) ?$ 

Exercise 11. Suppose that St is bounded, / $\psi ( \zeta , z ) \in C ^ { 1 } ( \Omega \times \Omega ) , z \mapsto \psi ( \zeta , z ) ,$ is analytic for each fixe $\zeta \in \Omega$ , and $\psi ( \zeta , \zeta ) = 1$ . Show that 

$$
u (z) = - \frac {1}{\pi} \int_ {\Omega} \psi (\zeta , z) \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}\tag{**}
$$

is a solution to $\partial u / \partial \bar { z } = f \ \mathrm { i f } \ f \in C ^ { 1 } ( \Omega )$ and for each $\kappa \subset \Omega$ there is a constant $C _ { K }$ such that 

$$
\sup _ {z \in K} \int_ {\Omega} | \psi (\zeta , z) f (\zeta) | d \lambda (\zeta) \leq C _ {K}.
$$

Exercise 12. Also show the converse: I $\psi \in C ^ { 1 } ( \Omega \times \Omega )$ and $( ^ { \ast \ast } )$ is a solution for all f in, for example, $C _ { 0 } ^ { \infty } ( \Omega )$ ), then $z \mapsto \psi ( \zeta , z )$ is analytic and $\psi ( \zeta , \zeta ) = 1$ 

Exercise 13. Show that 

$$
K _ {\alpha} f (z) = - \frac {1}{\pi} \int_ {| \zeta | <   1} \left(\frac {1 - | \zeta | ^ {2}}{1 - \bar {\zeta} z}\right) ^ {\alpha} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}
$$

solve $\partial u / \partial \bar { z } = f$ in the unit disk if $| f ( \zeta ) | \leq C ( 1 - | \zeta | ^ { 2 } ) ^ { \cdots \alpha + \epsilon - 1 }$ 

Exercise 14. Use the operators $K _ { \alpha }$ to show that there is a solution to (2.2) in U wit $| u ( z ) | \leq C ( 1 - | z | ) ^ { - r } { \mathrm { ~ i f ~ } } | f ( \zeta ) | \leq ( 1 - | \zeta | ) ^ { - r - 1 } , r > 0$ 

Exercise 15. For $\alpha > 0$ let L $L _ { \alpha } ^ { 2 }$ e L $L ^ { 2 }$ n U $\boldsymbol { U }$ ith respect to the weight $( 1 - | \zeta | ^ { 2 } ) ^ { \alpha - 1 } d \lambda ( \zeta )$ ((). Le $B _ { \alpha } = A ( \overbar { U } ) \cap L _ { \alpha } ^ { 2 }$ and 

$$
P _ {\alpha} u (z) = \frac {\alpha}{\pi} \int_ {U} \frac {(1 - | \zeta | ^ {2}) ^ {\alpha - 1} u (\zeta) d \lambda (\zeta)}{(1 - \bar {\zeta} z) ^ {\alpha + 1}}.
$$

Try to generalize Example 2.5. 

Exercise 16. Let $\Omega = \mathbb { C }$ nd take '0 $\psi$ n Exercise 11 as an integer power of $( 1 + \zeta z ) / ( 1 + | \zeta | ^ { 2 } )$ . Are the occurring solutions minimal in some sense? What are the corresponding projection operators? Consider the same questions for $\boldsymbol { \psi } = \mathbf { e x p } ( \bar { \zeta } z )$ 

Exercise 17. One can obtain Mittag-Leflier's theorem directly from Theorem 2.3: First construct a $\psi \in C ^ { \infty } ( \Omega \backslash \{ a _ { j } \} )$ uch that E $\psi - p _ { j }$ is analytic in a neighborhood o ${ \pmb { a } } _ { j }$ i for each j. Show that $g = ( \partial / \partial \bar { z } ) ( \psi - \mathrm { \bar { \it p } } _ { j } )$ is a global $C ^ { \infty }$ function in Q. Tak $u \in C ^ { \infty } ( \Omega )$ such that $\partial u / \partial \bar { z } = g$ nd consider $f = \psi - u .$ 

Exercise 18. Let $f \in C _ { 0 } ^ { \infty } ( \mathbb { C } )$ ave support K (or, more generally, take a measure µ on $\kappa )$ . Let ${ \pmb { a } } _ { j }$ be a set of points, one from each component of $\mathbb { P } \setminus \pmb { K }$ . Show tha $\partial u / \partial \bar { z } = f$ has a solution with support in K if and only if $\begin{array} { r } { \int _ { K } r ( z ) f ( z ) d \lambda ( z ) = 0 } \end{array}$ for all rationals with poles in the set $\left\{ \pmb { a } _ { j } \right\}$ }. Give an interpretation of the proof of Runge's theorem in the sense of distributions. 

Exercise 19. Suppose tha $\smash { a _ { n } \geq 0 }$ and lim $\mathbf { s u p } ( a _ { n } ) ^ { 1 / n } = 1$ . Show that 1 is a singular point fo $f ( z ) ~ = ~ \sum a _ { n } z ^ { n }$ i.e., show that $\pmb { f } ( \pmb { z } )$ cannot be continued along the positive real axis to the point 1. Hint: Consider the power series expansion of f around the point $1 / 2$ 

Exercise 20. Assume that $( \tilde { f } , \tilde { D } )$ s the analytic continuation of $( f , D )$ along some curve -y. Let g be an entire function, and suppose tha $g \circ f \equiv 0$ in D. Show that $g \circ \tilde { f } \equiv 0$ in $\tilde { D }$ 

Exercise 21. Compute $\Gamma ( m / 2 )$ or integers m. What are the residues at the point $\mathbf { 0 } , - 1 , - 2 , \ldots ?$ 

Exercise 22. Let $\phi \in C ^ { \infty } ( { \overline { { U } } } )$ and define 

$$
f (\alpha) = \frac {\alpha}{\pi} \int_ {| \zeta | <   1} (1 - | \zeta | ^ {2}) ^ {\alpha - 1} \phi (\zeta) d \lambda (\zeta).
$$

Show that $\pmb { f } ( \pmb { \alpha } )$ is analytic for R $\alpha > 0$ and show that f can be continued to a meromorphic function in the whole plane with (possible) poles only at ${ \pmb { \alpha } } = - 1 , - 2 , . . . ,$ n particular, it has a removable singularity at $\alpha = 0$ Show that if $\phi$ is holomorphic, then $\pmb { f } ( \pmb { \alpha } )$ is constantly equal to $\phi ( 0 )$ 

Exercise 23. Verify the limit (3.2). Hint: Let $\pmb { f } ( t )$ be a locally integrable function on R such tha $\textstyle \int _ { - \infty } ^ { \infty } | \dot { f } ( t ) | \dot { d t } / ( 1 + t ^ { 2 } ) < \infty$ nd define the Poisson integral 

$$
P f (y, x) = \frac {1}{\pi} \int_ {- \infty} ^ {\infty} \frac {y f (t) d t}{y ^ {2} + (x - t) ^ {2}}, \quad y > 0.
$$

Then $P f ( \pmb { y } , \pmb { x } )  f ( \pmb { x } )$ when ${ \pmb y }  { \pmb 0 }$ if $\pmb { f } ( t )$ is continuous a $\pmb { t } = \pmb { x }$ 

Exercise 24. Let K be a connected compact set in $\mathbb { C } .$ . Show tha $\mathbb { C } \setminus$ K is connected if and only if K has a neighborhood basis consisting o simply connected (open) sets. A family of open neighborhoods of K is a neighborhood basis if any neighborhood of K contains some set from the family. 

Exercise 25. Let D be a connected domain in C. Show that the equation $p ( \partial ) u \ = \ f$ as an analytic solution in D for eac $f \in A ( D )$ and each constant coefficient linear differential operator 

$$
p (\partial) = \sum_ {k = 1} ^ {m} a _ {k} \frac {\partial^ {k}}{\partial \zeta_ {k}},
$$

if and only if D is simply connected. 

Exercise 26. Suppose that $f \in A ( \Omega )$ , 0 is connected $f \not \equiv 0$ , and that for each positive integer n there is $g \in A ( \Omega )$ l) such th $g ^ { n } = f$ f. Show tha $\pmb { f }$ has a logarithm in Q. Hint: log f exists if and only i $\textstyle \int _ { \gamma } f ^ { \prime } d z / f = 0$ for all closed curves $\gamma$ in Q. 

Exercise 27. Find all j $\mu \in A ^ { \prime } ( \mathbb { C } )$ that are carried by the set {0}. 

Exercise 28. Show that if $\mathbb { P } \setminus { \cal K }$ s connected, then there is a 1-1 correspondence between the space of functionals carried by K and the set of analytic functions in $\mathbb { P } \setminus { \cal K }$ that vanish at oo. 

Exercise 29. Suppose tha $\Omega \supset { \cal K }$ and that $\phi \in \ A ( \Omega \setminus K )$ Let $\left\{ \alpha _ { j } \right\}$ contain one point from each component $\mathbb { P } \setminus { \cal K }$ K, and $K \subset \omega \subset \joinrel \subset \Omega$ such that $\omega$ is disjoint from $\left\{ \pmb { a } _ { j } \right\}$ Show that $\phi$ is the restriction of a function $\Phi \in A ( \Omega )$ if and only if $\begin{array} { r } { \int _ { \partial \omega } r \phi d z = 0 } \end{array}$ for all rationals $_ { \pmb { r } }$ with poles in $\left\{ a _ { j } \right\}$ Hint: Take a function ${ \tilde { F } } { \tilde { \in } } C ^ { \infty } ( \Omega )$ that coincides with $\phi$ in the complement of a neighborhood of K. Modify $\pmb { F }$ to an analytic function by solving $\partial u / \partial \bar { z } = \partial F / \partial \bar { z }$ in an appropriate way. 

Exercise 30. Let $\begin{array} { r } { f ( z ) = \sum _ { 0 } ^ { \infty } a _ { n } z ^ { n } } \end{array}$ e of exponential type. Show that the Borel transform is given by 

$$
B f (z) = \sum_ {0} ^ {\infty} a _ {n} n! z ^ {- (n + 1)}
$$

for large $| z |$ Use this to prove directly that ${ \hat { \mu } } = f { \mathrm { ~ i f ~ } } \phi = B f$ and (5.1) holds. 

Exercise 31. Suppose that $\mu \in A ^ { \prime } ( \mathbb { C } )$ is carried by K. Show that in each open $\omega \supset { \cal K }$ there is a sequence of points ${ \pmb a } _ { j } \in { \pmb \omega }$ and numbers $\mathbf { c } _ { j }$ j such that $\begin{array} { r } { \pmb { \mu } = \sum \mathbf { c } _ { j } \delta _ { \pmb { \alpha } , } } \end{array}$ 

Exercise 32. It is clear tnat $\{ z ; H _ { K } ( 1 / z ) < 1 \} \subset \mathbb { P } \backslash K$ For which convex K is the inclusion strict? 

Exercise 33. Use Cauchy's theorem to show that all of the $B _ { \pmb \theta } ( \pmb z )$ in Section 5 coincide on their overlaps. 

Exercise 34. Verify the statement in Remark 6.4. 

Exercise 35. Give an elementary proof of Mergelyan's theorem when K is the closed unit disk (one cannot use the Taylor polynomials directly). 

Exercise 36. Assume that $\kappa \subset \mathbb { c }$ convex. Show that through each point $p \in \mathbb { C } \setminus$ K there is some line that does not intersect K. Use this result to conclude (5.3). Hint: Assume that $0 ~ \notin ~ K$ and that each line through 0 intersects K. For each real 0, the line $t \mapsto e ^ { \mathsf { i } \theta } t$ intersects K either for some positive or some negative t but not both. Show that the set of 0 for which the intersection occurs for positive t is both open and closed. Deduce a contradiction. 

## Notes

Runge's theorem was published in 1885. The Poisson integral in Exercise 23 solves Dirichlet's problem in the upper half-plane; in Ch. 4, the corresponding integral in the unit disk is studied. 

Polya's theorem (Theorem 5.1) is from 1929; see [B] for references and further results about functions of exponential type. 

Mergelyan's theorem is from 1952; see AMS Translations 101 (1954). For a different proof see Carleson, Math. Scand., vol. 15 (1964). 

# Harmonic and Subharmonic Functions

## §1. Harmonic Functions

A function $u \in C ^ { 2 } ( \Omega )$ ) is harmonic in Sl i $\pmb { \Delta } \pmb { u } = \pmb { 0 }$ . If $\mathbf { \mu } _ { u , v }$ are harmonic and $\alpha , \beta \in \mathbb { C }$ , then $\alpha u + \beta v$ is harmonic. I $\pmb { f } \in \pmb { A } ( \Omega )$ Z), the $f , { \bar { f } } , \ R e f ,$ and Im f are harmonic in Q. If, in addition, f is nonvanishing, then log $\left| f \right|$ is harmonic. If $\Omega = \mathbb { C } \setminus \{ 0 \}$ then log IzI is harmonic in $\pmb { \Omega } ,$ 1, but there is no $\pmb { f } \in \pmb { A } ( \Omega )$ such that log $| z | = \mathbf { R e } f$ However, we have 

1.1 Proposition. If u is real and harmonic in a simply connected domain Sl, then ${ \pmb u } = { \pmb { \mathrm { R e } } } f$ or some $\pmb { f } \in \pmb { A } ( \Omega )$ 

Proof. Since $2 \partial u / \partial z \in A ( \Omega )$ and Sl is simply connected, there is a ${ \pmb g } \in \qquad $ $\pmb { A } ( \pmb { \Omega } )$ ) such th $g ^ { \prime } = \partial g / \partial z = 2 \partial u / \partial z$ . Thus $\partial ( g + \bar { g } ) / \partial z = 2 \partial u / \partial z$ and since u is rea $2 u = g + \tilde { g } + 2 \mathrm { c }$ or some real constant $\mathbf { c ; }$ therefore, $\pmb { u } = \pmb { \mathrm { R e } } ( \pmb { g } + \pmb { \mathrm { c } } )$ 0 

In particular, we find that harmonic functions a $C ^ { \infty }$ . Moreover, we have the following uniqueness property: If u is harmonic in a connected set Sl and vanishes in an open subset, then u vanishes identically in Q. In fact, one may assume that u is real. Then the statement follows from the identity theorem for analytic functions applied t $\partial \mathbf { \hat { u } } / \partial \mathbf { z }$ . If u is harmonic in a neighborhood o $\overline { { \boldsymbol { D } ( \boldsymbol { z } , \boldsymbol { r } ) } }$ , then 

$$
u (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (z + r e ^ {i \theta}) d \theta ,\tag{1.1}
$$

i.e., u has the mean value property. Again we may assume that u is real, and then (1.1) follows from Proposition 1.1 and the mean value property for analytic functions. From (1.1) and the uniqueness property it follows that a real harmonic u has no local maxima or minima unless it is locally constant. Analogously to Corollary 1.13 in Ch. 1, we also have the following. 

1.2 The Maximum Principle. If 52 is bounded and $u \in C ( { \overline { { \Omega } } } )$ is real and harmonic in $\Omega ,$ , then u attains its maximum and minimum on 852. In particular, $u \equiv 0 \ i f u = 0$ on Oh. 

We now shall derive a generalization of (1.1) that represents the value at an arbitrary interior point in terms of the boundary values on the disk. If u is real and harmonic in a neighborhood of $\overline { { U } }$ , then, by Proposition 1.1, 

$$
u (z) = \frac {1}{2} \left(\sum_ {0} ^ {\infty} a _ {n} z ^ {n} + \sum_ {0} ^ {\infty} \bar {a} _ {n} \bar {z} ^ {n}\right) = \sum_ {- \infty} ^ {\infty} A _ {n} r ^ {| n |} e ^ {i n \theta}\tag{1.2}
$$

(where $z = r e ^ { i \theta } )$ with absolute convergence on $\overrightharpoon { U }$ . Hence, 

$$
u (r e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (e ^ {i t}) \sum_ {- \infty} ^ {\infty} r ^ {| n |} e ^ {i n (\theta - t)} d t, \quad r <   1
$$

(replace $r e ^ { i \theta }$ with $e ^ { i t }$ in (1.2), plug it into the integral above, and use the fact that $\int e ^ { i m t } d t = 0$ for nonzero integers $\pmb { m } )$ , so that 

$$
u (r e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (e ^ {i t}) P _ {r} (\theta - t) d t = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (e ^ {i (\theta - t)}) P _ {r} (t) d t, 0 \leq r <   1,
$$

wher $\begin{array} { r } { P _ { r } ( t ) = \sum _ { - \infty } ^ { \infty } r ^ { | n | } e ^ { i n t } } \end{array}$ $\mathbf { I f } \ z = r e ^ { i \theta }$ and $\zeta = e ^ { i t }$ , then the Poisson kernel is 

$$
\begin{array}{r l} P _ {r} (\theta - t) & = \sum_ {- \infty} ^ {\infty} r ^ {| n |} e ^ {i n (\theta - t)} = \mathrm{Re} \left(\frac {e ^ {i t} + z}{e ^ {i t} - z}\right) \\ & = \frac {1 - r ^ {2}}{1 - 2 r \cos (\theta - t) + r ^ {2}} = \frac {1 - | z | ^ {2}}{| 1 - \bar {\zeta} z | ^ {2}} = \frac {1 - | z | ^ {2}}{| \zeta - z | ^ {2}}. \end{array}
$$

Verify the equalities! The second one reveals that the Poisson kernel is a harmonic function o $z = r e ^ { i \theta }$ for fixed $e ^ { i t }$ 

Exercise 1. Show tha $P _ { r } ( t ) = P _ { r } ( - t ) , t \mapsto P _ { r } ( t )$ strictly decreasing <sub>on</sub> $( 0 , \pi ) , P _ { r } ( \delta )  0$ whe $r \nearrow 1$ for fixed $\delta > 0$ , and that $\begin{array} { r } { ( 1 / 2 \pi ) \int P _ { r } ( t ) = 1 } \end{array}$ for all $\pmb { r } < 1$ ; cf. Figure 1 in Section 1 of Ch. 6. 

1.3 Remark. Since harmonicity is preserved under translation and dilation, we get that 

$$
u (a + r e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {R ^ {2} - r ^ {2}}{R ^ {2} - 2 R r \cos (\theta - t) + r ^ {2}} u (a + R e ^ {i t}) d t, \quad r <   R,
$$

if u is harmonic in a neighborhood of $\widehat { \cal D ( { \pmb a } , { \pmb R } ) }$ 

For $f \in C ( T )$ , one defines the Poisson integral Pf of f as 

$$
\begin{array}{r l} P f (r e ^ {i \theta}) & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i t}) P _ {r} (\theta - t) d t \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i (\theta - t)}) P _ {r} (t) d t, \quad r <   1, \end{array}
$$

which is a harmonic function in U since the Poisson kernel is harmonic. 

1.4 Proposition. If $f \in C ( T )$ then $P f$ s harmonic in U; and if Pf is defined as f on T, the $P f \in C ( { \overline { { U } } } )$ 

Dirichlet's problem is the following: Given a function on Oil, find a harmonic function $\pmb { F }$ in 11 such tha $F = f \mathrm { o n } \partial \Omega$ To discuss its solvability, one of course must specify which class of domains and functions f one allows, and the exact meaning o $\pmb { f } = \pmb { F }$ For bounded domains i2 with reasonable boundary (e.g., piecewis $C ^ { 1 } )$ ), any continuou $\pmb { f }$ on Bit has a continuous harmonic extensio $\pmb { F }$ to $\Omega ,$ which in view of the maximum principle is necessarily unique. In this book we essentially will restrict our attention to the unit disk. Proposition 1.4 says that the solution to Dirichlet's problem in $\pmb { U }$ for continuous $\pmb { f }$ is given by the Poisson integral $P f$ 

Proof of Proposition 1.4. We shall prove that $P f ( r e ^ { i \theta } )  f ( e ^ { i \theta } )$ uniformly in 0 whe $r \nearrow 1$ . Given $\epsilon > 0$ , take $\delta > 0$ such tha $| f ( e ^ { i ( \theta - t ) } ) -$ $f ( e ^ { i \theta } ) \vert < \epsilon \mathrm { ~ i f ~ } \vert t \vert < \delta$ . Now 

$$
P f (r e ^ {i \theta}) - f (e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left(f (e ^ {i (\theta - t)}) - f (e ^ {i \theta})\right) P _ {r} (t) d t.
$$

In the set $\delta \le | t | \le \pi , P _ { r } ( t ) \le P _ { r } ( \delta )$ (cf. Exercise 1), whereas in the set $0 \leq | t | < \delta , | f ( e ^ { i ( \theta - t ) } ) - f ( e ^ { i \theta } ) | < \epsilon$ E. Sinc $P _ { r } ( t ) / 2 \dot { \pi }$ is positive and has integral 1, we get the estimate 

$$
\left| P f \left(r e ^ {i \theta}\right) - f \left(e ^ {i \theta}\right) \right| \leq 2 \| f \| _ {\infty} P _ {r} (\delta) + \epsilon ,
$$

which is less than 2e if r is sufficiently close to 1. 

We now consider a converse of the mean value property. 

1.5 Theorem. Suppose that $u \in C ( \Omega )$ and that, for each $z \in \Omega$ (1.1) holds for smal $\pmb { r } > \mathbf { 0 }$ . Then u is harmonic in Q. 

Proof. We may assume that u is real. Moreover, it is enough to prove that u is harmonic in each disk $D \subset \joinrel \subset \ \Omega$ Given such a D, take the harmonic function h such tha $\pmb { h } = \pmb { u } \ \mathbf { o n } \ \partial D$ . Then $v = u - h$ lso satisfies the hypothesis in D. If v had a positive supremum in D, then it would $\pmb { D }$ be attained on a nonempty compact se $\kappa \subset D$ , and this in turn would violate (1.1) fo $z \in K$ with minimal distance to 8D_ Thus ${ \pmb v } \le { \bf 0 }$ in D. For the same reason ${ \pmb v } \geq { \bf 0 }$ , and therefor ${ \pmb u } = h$ in D. □ 

The proof above shows that it is enough to assume that for each $z \in \Omega$ there is a sequenc $r _ { n } \searrow 0$ or which (1.1) holds. From Theorem 1.5 it follows that u is harmonic $u _ { n } \to u \mathrm { ~ u . c ~ }$ and each ${ \pmb u } _ { n }$ is harmonic. 

1.6 Weyl's Lemma. $H t u \in L _ { \mathrm { l o c } } ^ { 1 } ( \Omega ) \ ( \mathrm { o r } u \in \mathcal { D } ^ { \prime } ( \Omega ) )$ and $\begin{array} { r } { f u \Delta \phi = 0 } \end{array}$ for all $\phi \in C _ { 0 } ^ { \infty }$ , then u is harmonic; more precisely, there is a harmonic function v in fI such that $\pmb { u } = \pmb { v } \ \pmb { \mathrm { a . e . } }$ (or as distributions). 

We will not rely on this result and leave the proof as an exercise; it is in fact a consequence of Theorem 2.12 below. 

1.7 Harnack's Theorem. $H _ { \pmb { \mathscr { u } } _ { \pmb { \mathscr { n } } } }$ e harmonic in a connected domain 0 and $u _ { 1 } \leq u _ { 2 } \leq u _ { 3 } \ldots .$ , then eithe $\pmb { u _ { n } } \nearrow$ oo for all $z \in \Omega$ 2 $u _ { n } > u < \infty$ U.C. in 0. 

Proof. Take $\overline { { D ( a , R ) } } \subset \Omega$ We may assume that ${ \pmb u } _ { 1 } \geq { \bf 0 }$ Since 

$$
(R - r) ^ {2} \leq R ^ {2} - 2 r R \cos (\theta - t) + r ^ {2} \leq (R + r) ^ {2},
$$

we have, by Remark 1.3, 

$$
\frac {R - r}{R + r} u _ {n} (a) \leq u _ {n} (a + r e ^ {i \theta}) \leq \frac {R + r}{R - r} u _ {n} (a), \quad r <   R.
$$

Thus, i $u _ { n } ( a ) > \infty$ , then $\pmb { u _ { n } } \nearrow$ in a neighborhood of a. On the otherhand, if $u _ { n } ( a ) / u ( a ) < \infty$ , then $u = \operatorname* { l i m } u _ { n } < \infty$ n a neighborhood of a.Thus, $A = \{ z ; \ u ( z ) = \infty \}$ is open and closed, i.e., ll or 0. I $u _ { n } > u < \infty$ then u satisfies the Poisson formula by monotone convergence, and henceit is harmonic. However, if continuous function ${ \pmb u } _ { n }$ tend to a continuouslimit u monotonically, then the convergence must be u.c. (this is sometimescalled Dini's lemma). In the present situation one also can see that theconvergence is u.c. from the representation by the Poisson integral. 口

1.8 Schwarz' Reflection Principle. Suppose that l is a connected domain, symmetric with respect to the real axis, and tha $L = \Omega \cap \mathbb { R }$ is an interval. Let $\Omega ^ { + } = \{ z \in \Omega ;$ 1; I $z > 0 \}$ }. Suppose tha $f \in A ( \Omega ^ { + } )$ and that Im f has a continuous extension to $\Omega ^ { + } \cup { \cal L }$ that vanishes on L. Then there is a $F \in A ( \Omega )$ such that $F = f { \mathrm { ~ i n ~ } } \Omega ^ { + }$ and $F ( z ) = { \overline { { f ( { \bar { z } } ) } } }$ n 1 $\Omega \setminus \Omega ^ { + }$ 

Proof. If $v = \operatorname { I m } f$ s extended to $\Omega \setminus \Omega ^ { + }$ by letting ${ \pmb v } ( \bar { \pmb z } ) = - { \pmb v } ( { \pmb z } )$ , then $v \in C ( \Omega )$ and has the mean value property at each point; therefore, it is harmonic by Proposition 1.5. In a simply connected symmetric neighborhood w of L in f2 there is $\mathfrak { s } \in \pmb { A } ( \omega )$ ) such tha $v = { \bf I m } g$ an $\pmb { f } = \pmb { g }$ in $\Omega ^ { + } \cap \omega \left( \mathbf { w h y } ? \right)$ . Since g is real on $\scriptstyle { L , }$ , its power series at points on L has real coefficients, and therefo $g ( { \bar { z } } ) = { \overline { { g ( z ) } } }$ ). Let $F ( z ) = { \overline { { f ( { \bar { z } } ) } } }$ n f $\Omega \setminus ( \Omega ^ { + } \cup L )$ and $F = f$ in $\Omega ^ { + }$ . Then $\pmb { F }$ is analytic in $\Omega \setminus L$ , but $\pmb { F } = \pmb { g }$ in $\omega \backslash L$ , and hence F extends to an analytic function in f2. □ 

Exercise 2. Let f2 be as above. Suppose tha $f \in A ( \Omega ^ { + } )$ and that $| f |  1$ on L. Formulate the corresponding reflection theorem. Then assume instead that fl is an appropriate neighborhood of some connected subset L of $_ { \pmb { T } }$ and $\Omega ^ { + } = U \cap \Omega$ Formulate the reflection theorem in this case. Hint: Use a conformal mapping from the upper half-plane onto $\pmb { U }$ 

## §2. Subharmonic Functions

Subharmonicity is a fundamental concept in complex analysis. Many important properties of analytic functions depend simply on the fact that the logarithms of their modulii are subharmonic. Subharmonic functions are related to harmonic functions in much the same way as convex functions (in one or several real variables) are related to linear functions. 

Definition. A function u in fl with values in $[ - \infty , \infty )$ s subharmonic, $u \in S H ( \Omega )$ , if 

(a) u is upper semicontinuous. 

(b) for each $\kappa \subset \Omega$ l an $h \in C ( K )$ that is harmonic i $\operatorname { i n t } ( K )$ and $\geq \pmb { u }$ on OK one has tha $\pmb { h } \geq \pmb { u }$ on K. 

Sometimes one exclud ${ \pmb u } \equiv - \infty$ from the definition. It is clear that real harmonic functions are subharmonic. Note that if u is upper semicontinuous on a compact set K, then SUPK u is finite and attained at some point on $\pmb { K }$ . Hence, if $u \in S H ( \Omega )$ and $\kappa \subset \Omega$ then $\mathbf { s u p } _ { \kappa }$ u is attained on $\partial \kappa$ $( \mathbf { w h y ? } )$ 

2.1 Theorem. Suppose that u is upper semicontinuous in 11 with values in $[ - \infty , \infty )$ . Then the following conditions are equivalent: 

(i) u is subharmonic. 

(ii) $I f D = D ( z , r ) \subset \joinrel \subset \Omega , h \in C ( \overline { { D } } )$ s harmonic in D and $\geq \pmb { u }$ on $\partial \mathcal { D }$ , then $h \geq u \ i n \ D$ 

(iii) $I f D = D ( z , r ) \subset \joinrel \subset \Omega _ { : }$ then 

$$
u (z) \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (z + r e ^ {i \theta}) d \theta .\tag{2.1}
$$

(iv) For each $z \in \Omega$ , (2.1) holds for smal $\pmb { r } > 0$ 

As u is bounded from above on compact sets, the integral in (2.1) makes sense and takes values i $[ - \infty , \infty )$ ). From condition (iv) it follows that subharmonicity is a local property. Since a harmonic function u has the mean value property, it follows that Jul satisfies (iii) and hence that Jul is sub- $| u |$ harmonic. If $\pmb { f }$ is analytic in $\Omega ,$ then log $\left| f \right|$ is upper semicontinuous, takes values in $\{ - \infty , \infty \}$ , and satisfies condition (iv) as it is harmonic outside the zeros of f . We therefore obtain 

2.2 Corollary. If f is analytic in fI, then u ${ \pmb u } = \log | f |$ s subharmonic in Q. 

Proof of Theorem 2.1. Trivially (i) implies (ii). Assume that (ii) holds and tak $D ( z , r ) \subset \joinrel \subset \Omega$ . Since u is upper semicontinuous, there are continuous function $\boldsymbol { h } _ { j }$ i such tha $h _ { j } \searrow u$ on OD (prove this!). Let $H _ { j }$ be the harmonic extensions o $\pmb { h } _ { j }$ j to D. Then 

$$
u (z) \leq H _ {j} (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} h _ {j} (z + r e ^ {i \theta}) d \theta ,
$$

according to (ii). Now (iii) follows by monotone convergence. 

Clearly, (iii) implies (iv). Assume that (iv) holds and l $\kappa \subset \Omega , h \in$ $C ( K ) , h \geq u$ on $\partial \pmb { K }$ , and h be harmonic in int(K). The $v = u - h \leq 0$ on 8K and satisfies (2.1) at interior points for small r. As v is upper semicontinuous, the same argument as in the proof of Theorem 1.5 gives that ${ \pmb v } \le { \bf 0 }$ on $\pmb { K }$ 0 

2.3 Proposition. If ¢ is increasing and convex on R and $u \in S H ( \Omega )$ then $\phi \circ u \in S H ( \Omega )$ ) (wher $\begin{array} { r } { ( \phi ( - \infty ) ; = \operatorname* { l i m } _ { x  - \infty } \phi ( x ) ) } \end{array}$ 

Proof. First notice that ¢ou is upper semicontinuous, since $\phi$ is increasing and continuous (any convex function on R is continuous). Moreover, for small $\pmb { r }$ 

$$
\phi \circ u (z) \leq \phi \left(\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (z + r e ^ {i \theta}) d \theta\right) \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \phi \circ u (z + r e ^ {i \theta}) d \theta ,
$$

where the first inequality holds because $\phi$ is increasing and the second one follows from Jensen's inequality. Now the proposition follows from Theorem 2.1. 0 

2.4 Example. If f $f \in A ( \Omega )$ hen not only is log I $| f |$ subharmonic but, e.g., $\log ^ { + } | f | ; = \operatorname* { m a x } ( \log | f | , 0 )$ and $| f | ^ { \alpha } , \ a > 0$ also are. This follows immediately from Proposition 2.3 by taking $\phi ( \pmb { x } ) = \mathrm { m a x } ( \pmb { x } , \mathbf { 0 } )$ and $\phi ( { \pmb x } ) = \exp ( { \pmb a } { \pmb x } )$ respectively. 

2.5 Proposition. 

(a) $\begin{array} { r } { I f u _ { \alpha } \in S H ( \Omega ) , u = \operatorname* { s u p } _ { \alpha } u _ { \alpha } < \infty } \end{array}$ and u is upper semicontinuous $( \mathbf { e . g . }$ $i f \left\{ \alpha \right\} \ i s \ f i n i t { \mathrm { e } } ) , \ t h e n \ u \in S H ( \Omega )$ 

(b) ${ I f u _ { j } } \in S H ( \Omega ) , t h e n { \ u _ { 1 } } + u _ { 2 } \in S H ( \Omega )$ and $c u _ { 1 } \in S H ( \Omega ) \ i f \boldsymbol { c } \geq 0$ 

(c) $I f u _ { j } \setminus u a n d u _ { j } \in S H ( \Omega )$ then $u \in S H ( \Omega )$ 

Proof. (a) and (b) immediately follow (e.g., from Theorem 2.1). For (c), first note that $\{ u < \alpha \} = \cup _ { j } \{ u _ { j } < \alpha \}$ open and therefore u is upper semicontinuous. Then (c) follows by monotone convergence (and Theorem 2.1). 

2.6 Theorem. If u $u \in S H ( \Omega )$ and $D ( z , R ) \subset \Omega$ , then 

$$
r \mapsto m (r) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (z + r e ^ {i \theta}) d \theta , \quad 0 <   r <   R
$$

is increasing an $m ( r ) \searrow u ( z )$ whe $\pmb { r } \searrow \mathbf { 0 }$ 

In fact, $m ( r )$ is continuous for $r < R ;$ ee Exercise 32. 

Proof. Take $r _ { 1 } < r _ { 2 }$ nd continuous $\hbar _ { j } \setminus $ u on $\partial D ( z , r _ { 2 } )$ , and let $H _ { j }$ be the harmonic extensions. The $u \leq H _ { j }$ on $D ( z , r _ { 1 } )$ and hence 

$$
m (r _ {1}) \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} H _ {j} (z + r _ {1} e ^ {i \theta}) d \theta = H _ {j} (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} h _ {j} (z + r _ {2} e ^ {i \theta}) d \theta ;
$$

but the right-hand side tends to $m ( r _ { 2 } )$ by monotone convergence, and thus $r \mapsto m ( r )$ is increasing. I $u ( z ) < \alpha$ , then $u ( z + r e ^ { i \theta } ) < \alpha$ for small $\pmb { r } > \mathbf { 0 }$ because of the semicontinuity, and thus lim $\mathsf { s u p } _ { r \setminus 0 } m ( r ) \ \leq \ u ( z )$ Since $u ( z ) \leq m ( r )$ the theorem follows. □ 

2.7 Theorem. If Sl is connected $u \in S H ( \Omega )$ , and $u \not \equiv - \infty$ , then $\textbf { \em u } \in$ $L _ { l o c } ^ { 1 } ( \Omega )$ l); in particula $u > - \infty \ \mathsf { a . e } .$ 

Proof. From (2.1) we get that 

$$
u (z) \leq \frac {1}{\pi r ^ {2}} \int_ {| \zeta | <   r} u (z + \zeta) d \lambda (\zeta)
$$

if $D ( z , r ) \subset \joinrel \subset \Omega$ . If $u ( z ) > - \infty$ it thus follows that u is integrable in D since u is bounded from above on $\overline { { D } }$ . Let 

$E = \left\{ z \in \Omega \right.$ ; u is integrable in a neighborhood of $z \}$ . 

Then trivially E is open. From the argument above it follows th $u \equiv - \infty$ in a neighborhood of each point in $\Omega \setminus E$ , and thus E is closed. □ 

2.8 Corollary. If 0 is connected and $u \not \equiv - \infty$ , then the integrals in (2.I) $\tt a r e > - \infty$ for all $\pmb { r } > \mathbf { 0 }$ 

Our next objective is to approximate an arbitrary subharmonic function with smooth ones. Le $u \in S H ( \Omega ) , u \not \equiv - \infty$ , and choose a positive $\psi \in$ $C _ { 0 } ^ { \infty } ( U )$ such that $\psi ( z ) = \psi ( | z | )$ ) and $\textstyle \int { \psi } d \lambda = 1$ . If $\psi _ { \epsilon } ( z ) = \epsilon ^ { - 2 } \psi ( z / \epsilon )$ , then 

$\textstyle \int { \psi _ { \epsilon } d \lambda } = 1$ nd 

$$
u _ {\epsilon} = u * \psi_ {\epsilon} = \int u (z - \epsilon \zeta) \psi (\zeta) d \lambda (\zeta)
$$

is in $C ^ { \infty } ( \Omega _ { \epsilon } )$ where $\Omega _ { \epsilon } = \lbrace z \in \Omega ; \ d ( z , \partial \Omega ) > \epsilon \rbrace$ 

2.9 Proposition. $u _ { \epsilon } \in S H ( \Omega _ { \epsilon } ) \cap C ^ { \infty } ( \Omega _ { \epsilon } )$ and $u _ { \epsilon } \searrow u$ when $\epsilon \searrow 0$ 

Proof. Take an arbitrary point in Q. With no loss of generality we may assume that it is 0. Then by Fubini's theorem and (2.1), 

$$
\begin{array}{r l} u _ {\epsilon} (0) & = \int u (- \epsilon \zeta) \psi (\zeta) d \lambda (\zeta) \leq \int \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (r e ^ {i \theta} - \epsilon \zeta) d \theta   \psi (\zeta) d \lambda (\zeta) \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u _ {\epsilon} (r e ^ {i \theta}) d \theta , \end{array}
$$

so (2.1) is satisfied for $\pmb { u } _ { \pmb { \epsilon } }$ f, and hence it is subharmonic. Now 

$$
u _ {\epsilon} (0) = \int_ {0} ^ {\infty} \int_ {0} ^ {2 \pi} u (- \epsilon r e ^ {i \theta}) d \theta r \psi (r) d r,
$$

which decreases when a decreases and has lim $\begin{array} { r } { \int _ { 0 } ^ { \infty } 2 \pi u ( 0 ) r \psi ( r ) d r = u ( 0 ) } \end{array}$ by monotone convergence and Theore $2 . 6 , \mathrm { i } . { \bf e } . , \bar { u } _ { e } \searrow $ \ u whe $\epsilon \searrow 0$ 口

In particular, i $u , v \in S H ( \Omega )$ and u = v a.e., the $\pmb { u } \equiv \pmb { v }$ 

2.10 Lemma. $I f u \in C ^ { 2 } ( \Omega )$ , then u is subharmonic if and only if $\Delta u \ge 0$ in Sa. 

Proof. Suppose tha $\Delta u \ \geq \ 0 .$ Take a disk D $\mathsf { \subset C } \ \mathsf { \Omega } ^ { \Omega } ,$ n h harmonic in a neighborhood o $\scriptstyle { \overline { { D } } }$ , and > u on 8D. For simplicity, suppose that $D = D ( 0 , r )$ . If $\epsilon > 0$ then $v = u - h + \epsilon | z | ^ { 2 } - \epsilon r ^ { 2 }$ is a $C ^ { 2 }$ function such that $\Delta v = \Delta u + 4 \epsilon > 0$ and ${ \pmb v } \le { \bf 0 }$ on 8D. If $\mathbf { s u p } _ { D } \pmb { v } > 0$ then v has a local maximum at som $\pmb { p } \in \pmb { D }$ , and thus the Hessian at p must be negatively semidefinite, which contradicts the fact that $\Delta v = { \mathrm { t h } } { \mathrm { e } }$ trace of the Hessian $> 0$ . Thus, ${ \pmb v } \le { \bf 0 }$ in D, i.e., $u - h \leq \epsilon r ^ { 2 }$ in D, and since a is arbitrary, then $u \leq h$ in D. This proves that u is subharmonic, according to Theorem 2.1. Conversely, assume that u is subharmonic and take a point, say 0, in 0. Conversely, assume that u is subharmonic and take a point, say 0, in Ω. 

By Taylor's formula, 

$$
u (r e ^ {i \theta}) = u (0) + 2 \operatorname{Re} u _ {z} (0) r e ^ {i \theta} + \operatorname{Re} u _ {z z} (0) r ^ {2} e ^ {2 i \theta} + u _ {z \bar {z}} (0) r ^ {2} + o (r ^ {2}).
$$

Integrating this equality and using (2.1) we get 

$$
0 \leq u _ {z \bar {z}} (0) r ^ {2} + o (r ^ {2})
$$

for small r, which implies tha $\Delta u ( 0 ) = 4 u _ { z \bar { z } } ( 0 ) \geq 0 .$ 

2.11 Theorem. If u is subharmonic in $\Omega \ ( \mathbf { a } n d \neq - \infty$ n each component), then 

$$
\int u \Delta \phi d \lambda \geq 0, \quad 0 \leq \phi \in C _ {0} ^ {2} (\Omega).\tag{2.2}
$$

Thus, $\begin{array} { r } { \phi \mapsto \int u \Delta \phi d \lambda } \end{array}$ is a positive linear functional on $C _ { 0 } ^ { 2 } ( \Omega )$ , and hence it is represented by a positive measure (see Exercise 28) that we denote by $\pmb { \triangle u }$ or $\pmb { \Delta } \pmb { u } d \lambda$ 

Proof. Take $u _ { e } \searrow u$ hich arer $C ^ { \infty }$ and subharmonic. Then 

$$
\int u \Delta \phi = \lim \int u _ {\epsilon} \Delta \phi = \lim \int \phi \Delta u _ {\epsilon} \geq 0.
$$

2.12 Theorem. $I f u \in L _ { \mathrm { l o c } } ^ { 1 } ( \Omega ) \ ( \mathrm { o r } \mathcal { D } ^ { \prime } ( \Omega ) )$ and (2.2) holds, then there is a uniqu $\pmb { \upsilon } \in S H ( \Omega )$ such tha $\pmb { u } = \pmb { v } \ \pmb { \mathrm { a . e } } .$ . (or in $\mathcal { D } ^ { \prime } ( \Omega ) )$ 

In particular, this implies Weyl's lemma for harmonic functions. 

Proof. Let $u _ { \epsilon } = u * \phi _ { \epsilon }$ before. Since $\Delta u _ { \epsilon } = u * \Delta \phi _ { \epsilon } \geq 0$ by $( 2 . 2 ) , ~ { \pmb u } _ { \epsilon }$ are subharmonic by Lemma 2.10. However, then $u * \phi _ { \epsilon } * \phi _ { \delta } \le u * \phi _ { \epsilon } * \phi _ { \delta ^ { \prime } }$ if $\delta < \delta ^ { \prime }$ , i.e., $u * \phi _ { \delta } * \phi _ { \epsilon } \le u * \phi _ { \delta ^ { \prime } } * \phi _ { \epsilon }$ (k,. Lettin $\epsilon \searrow 0$ , we find that ${ \pmb u } * \phi _ { \pmb \delta }$ is subharmonic and decreases if 6 decreases. By Proposition 2.5 (c), it follows that $v = \mathrm { l i m } _ { \delta \searrow 0 } u * \phi _ { \delta }$ is subharmonic, and sinc ${ \pmb u } * { \pmb \phi } _ { \pmb \delta }  { \pmb u }$ in $L _ { \mathrm { l o c } } ^ { 1 }$ (see Exercise 27), we can conclude tha $\pmb { u } = \pmb { v } \ \mathbf { a . e }$ □ 

Thus, roughly speaking, u is subharmonic if and only if $\pmb { \Delta } \pmb { u }$ is a positive measure. 

2.13 Example. Let us compute $\Delta \log | f | \ i f f$ is analytic. Suppose that $f \in$ A(Q) has zeros a $a _ { 1 } , a _ { 2 } , \ldots$ with multiplicities M1, m2, .... As A log $| z | =$ $\scriptstyle 2 \pi \delta$ (see 1.7 (c) in Ch. 1 or the proof of Jensen's formula below), it follows that 

$$
\Delta \log | f | = 2 \pi \sum m _ {j} \delta_ {a _ {j}},
$$

where $\delta _ { { \pmb { \alpha } } _ { j } }$ is the point mass at e $\alpha _ { j }$ . 

Let us consider the inhomogenous Laplace equation. I $f \in C ^ { \infty } ( \Omega )$ ), then there is a solution to 

$$
\Delta u = f\tag{2.3}
$$

in $C ^ { \infty } ( \Omega )$ ). This follows from Theorem 2.3 in Ch. 3 applied twice. If f behaves reasonably well near the boundary, then the Newton potential of 

f, 

$$
u (z) = \frac {1}{2 \pi} \int_ {\Omega} \log | z - \zeta | f (\zeta) d \lambda (\zeta),\tag{2.4}
$$

is a solution in Q. In general, one is interested in a solution with prescribed boundary values. If v is a solution to (2.3) in U, which is continuous up $\pmb { U } .$ to the boundary, then certainl $\pmb { u } = \pmb { \upsilon } - \pmb { P } \pmb { \upsilon }$ s the unique solution that vanishes on the boundary. 

2.14 The Green Potential. For $\zeta , z \in U$ let 

$$
G (\zeta , z) = \frac {1}{2 \pi} \log \left| \frac {\zeta - z}{1 - \bar {\zeta} z} \right|.
$$

For fixe $z \in U , G ( \zeta , z ) = \mathcal { O } ( 1 - | \zeta | )$ thus, if $\pmb { \mu }$ s a positive measure in $\boldsymbol { \tau }$ such that 

$$
\int_ {U} (1 - | \zeta |) d \mu (\zeta) <   \infty ,\tag{2.5}
$$

we can define the Green potential 

$$
\mathcal {G} \mu (z) = \int_ {U} G (\zeta , z) d \mu (\zeta).
$$

We leave it to the reader to verify that if $\pmb { \mu }$ is any positive measure that satisfies (2.5), then $\mathfrak { g } _ { \mu ( z ) }$ is a negative subharmonic function in U that solve $\Delta \pmb { u } = \pmb { \mu }$ in the distribution sense and vanishes on the boundary in the sense that 

$$
\lim _ {r \nearrow 1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathcal {G} \mu (r e ^ {i \theta}) d \theta = 0.
$$

If $\mu = f$ s a bounded function, then $\mathscr { G } f$ has a continuous extension to $\overrightarrow { \pmb { U } }$ and hence it vanishes on the boundary and is therefore the unique solution to (2.3) in U that vanishes on the boundary. Consequently, for any v in, for example, $C ^ { 2 } ( { \overline { { U } } } )$ , we have the Riesz decomposition 

$$
v (z) = \mathcal {G} (\Delta v) (z) + P v (z).\tag{2.6}
$$

Later on it will turn out that this decomposition holds for all subharmonic functions satisfying (2.8). 

We conclude this section with Jensen's formula, which expresses the connection between the growth of the mean value $m ( r )$ and the size of $\pmb { \triangle u }$ for a subharmonic function u. 

2.15 Jensen's Formula. $H f u \in S H ( D ( a , R ) )$ and $u \not \equiv - \infty$ then 

$$
\begin{array}{l} u (a) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (a + r e ^ {i \theta}) d \theta \\ - \frac {1}{2 \pi} \int_ {| z - a | <   r} \log \frac {r}{| z - a |} \Delta u (z) d \lambda (z), \quad r <   R. \end{array}\tag{2.7}
$$

Proof. Let ${ \pmb a } = { \pmb 0 }$ nd assume first that it is $C ^ { 2 }$ Green's identity applied to the domain $\{ \epsilon < | z | < r \}$ yields 

$$
\begin{array}{l} - \int_ {\epsilon <   | z | <   r} \log \frac {r}{| z |} \Delta u (z) d \lambda (z) \\ = - \int_ {0} ^ {2 \pi} u (r e ^ {i \theta}) d \theta + \int_ {0} ^ {2 \pi} u (\epsilon e ^ {i \theta}) d \theta + \mathcal {O} (\epsilon \log \epsilon), \end{array}
$$

which gives (2.7) when $\epsilon \searrow 0$ For a general subharmonic it, let $u _ { e } = u * \psi _ { e }$ as before. Since (2.7) holds for each $\pmb { u } _ { \epsilon }$ E, we just have to ensure that we can take limits. If $g ( z ) = \log ( r / | z | )$ is defined as zero outside $\{ | z | < r \}$ , then g is continuous except at the origin. Now observe that 

$$
\int g (z) \Delta u _ {\epsilon} (z) = \int g (z) \psi_ {\epsilon} * \Delta u (z) = \int g * \psi_ {\epsilon} (z) \Delta u (z).
$$

However, $g * \psi _ { \epsilon }  g$ uniformly outside a neighborhood of the origin (see Exercise 27) an $g * \psi _ { \epsilon } \nearrow g$ in a neighborhood of the origin (since -g is subharmonic there); therefor $\begin{array} { r } { \int g \Delta u _ { \epsilon } \to \int g \Delta u } \end{array}$ Since the convergence of the other terms in (2.7) is obvious, Jensen's formula is proved. □ 

2.18 Corollary. $I f u \in S H ( U )$ and 

$$
\sup _ {r <   1} \int_ {0} ^ {2 \pi} u ^ {+} (r e ^ {i \theta}) d \theta <   \infty ,\tag{2.8}
$$

then $\pmb { \mu } = \Delta \pmb { u }$ atisfies (2.5). 

We leave the verification of this as an exercise. Conversely, if p satisfies (2.5), then $\boldsymbol { \mathscr { G } \mu }$ is a solution to (2.3) such that (2.8) holds; cf. 2.14. 

## Supplementary Exercises

Exercise 3. Suppose that $u \in C ^ { 2 } ( \Omega )$ . Show directly that $\pmb { \Delta } \pmb { u } = 0$ if (1.1) holds for smal $\pmb { r } > 0$ 

Exercise 4. Suppose that Sl is connected. Show that if each real harmonic u is the real part of some analytic function in Il, then 0 must be simply connected. (Together with Proposition 1.1, this establishes the equivalence of condition (k) to the other conditions in Theorem 4.1 in Ch. 3.) 

Exercise 5. Assume that f and f $f ^ { 2 }$ re harmonic (and SZ is connected). Show that f or f is analytic. 

Exercise 6. Suppose that u and v are real and harmonic. If uv is also harmonic, what is the relation between u and v? 

Exercise 7. What can be said about $\{ \nabla u = 0 \}$ f u is harmonic? 

Exercise S. Show that u o f is harmonic if u is harmonic and f is analytic. 

Exercise 9. Suppose that u $u \in L _ { \mathrm { l o c } } ^ { 1 } ( \Omega )$ and 

$$
\frac {1}{| D |} \int_ {D} u = u (a)
$$

for all $D = D ( a , r ) \subset \joinrel \subset \Omega$ Show that u is harmonic. 

Exercise 10. Suppose that $f _ { j } \in A ( \Omega )$ Il is connected, f ${ f } _ { j } ( { \boldsymbol { \alpha } } )$ converges for some ${ \pmb { \alpha } } \in \pmb { \Omega }$ t, and R $f _ { j }$ converges u.c. Show that $f _ { j }$ converges u.c. 

Exercise 11. Suppose that $u _ { j } \to u$ in $L _ { \mathrm { l o c } } ^ { 1 } ( \Omega )$ and $\mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathbf { \lambda } _ { \lambda } \mathrm { ~ \textbf ~ { ~  ~ } ~ } \mathbf { \lambda } _ { \mathbf { \lambda } } \mathrm { ~ \textbf ~ { ~  ~ } ~ } \mathbf { \lambda } _ { \mathbf { \lambda } }$ are harmonic. Show that $u _ { j } \to u \mathrm { ~ u . c ~ }$ 

Exercise 12. Prove the maximum principle for harmonic functions by using only the fact that they satisfy $\Delta u = 0$ 

Exercise 13. Show that if u is real, harmonic in C, and bounded from above, then it is constant. 

Exercise 14. Suppose that u is real and harmonic in $\{ 0 < | z | < 2 \}$ , and $u ( z ) = o ( \log ( 1 / | z | )$ when $z  0$ Show that it has a removable singularity at 0. Hint: Let v be the harmonic function in U that equals u on the unit circle. Note that for any $\epsilon > 0 , u - \upsilon - \epsilon \log | z | \leq 0$ on $\partial \{ \delta < | z | < 1 \}$ if 6 is small enough. 

Exercise 15. Show that it is enough to verify (ii) in Theorem 2.1 for all h that are harmonic in some neighborhood of D. 

Exercise 16. Suppose that f is analytic and nonconstant. Use the preceding exercise to show that log Ill is subharmonic. Hint: Suppose that $| f |$ g is analytic in a neighborhood o $D \subset \joinrel \subset \Omega$ and that log $| f | \leq \mathbf { \mathcal { R } } \mathbf { e } g$ on 8D. Then the maximum principle applied t $f \in \mathbf { x p } ( - g )$ implies that the inequality holds in D as well. 

Exercise 17. A functio $u \ \in \ C ^ { 2 } ( \Omega ) , \ \Omega \ \subset \ \mathbb { R } ^ { n }$ is harmonic if $\begin{array} { r l } { \Delta { \boldsymbol u } } & { { } = } \end{array}$ $\sum { \partial ^ { 2 } u } / { \partial x _ { i } ^ { 2 } } = 0$ Prove the mean value property and the maximum principle for such functions. 

Exercise 18. A continuous real function u in $\Omega \subset \mathbb { R } ^ { n }$ is convex i $t \mapsto$ ${ \pmb u } ( { \pmb x } + t { \pmb u } )$ is convex for al $x \in \Omega , \ y \in \mathbb { R } ^ { n }$ ", and small real t. Show that a u $\in C ^ { 2 } ( \Omega )$ is convex if and only if the Hessia $( \partial ^ { 2 } u / \partial x _ { j } \partial x _ { k } ) _ { j k }$ is positively semidefinite for each $\pmb { x } \in \Omega$ 

Exercise 19. Show that u is subharmonic if it is convex. Give a counterexample for the converse. 

Exercise 20. Show that if $u , v \geq 0$ nd log u and log v are subharmonic, then log $( u + v )$ is subharmonic. 

Exercise 21. Supply proofs for the statements about the Green function in 2.14. 

(a) Suppose that $f \in C _ { 0 } ^ { 2 } ( \mathbb { C } )$ . Show that $\pmb { \triangle }$ log $| \zeta - z | f ( \zeta ) d \lambda ( \zeta ) = 2 \pi f$ 

(b) Show that $\mathcal { G } \mu ( z ) \leq 0$ nd is locally integrable in U. 

(c) Show that $\mathscr { G } \mu ( z )$ is subharmonic. 

(d) Show that $\Delta \mathcal { G } \mu = \mu$ 

(e) Show that $\begin{array} { r } { \left( 1 / 2 \pi \right) \int _ { 0 } ^ { 2 \pi } \mathcal { G } \mu ( r e ^ { i \theta } ) d \theta \nearrow 0 } \end{array}$ when $r \nearrow 1$ 

(f) Show that $\mathscr { G } f ( z )$ is continuous up to the boundary if f is bounded. 

Hints: For (c), one can conside $\mathcal { G } _ { R } \mu ( z )$ obtained from the kerne $G _ { R } ( \zeta , z ) =$ max $( G ( \zeta , z ) , - R )$ . For (f), one can observe that $\mathscr { G } f$ has bounded derivatives in the interior. 

Exercise 22. Suppose that $u \in S H ( U )$ s nott identically $- \infty$ . Show that 

$$
\sup _ {r <   1} \int u ^ {+} (r e ^ {i \theta}) d \theta <   \infty \text {   iff   } \sup _ {1 / 2 <   r <   1} \int | u (r e ^ {i \theta}) | d \theta <   \infty .
$$

Exercise 23. Prove Corollary 2.16! 

Exercise 24. Formulate Jensen's formula when $u \ : = \ : \log \left| f \right|$ I, where f is analytic. 

Exercise 25. Suppose that $u \in S H ( U )$ and that limsup $\pmb { u } ( z _ { n } ) \leq 0$ for any sequenc $z _ { n }$ n that converges to a boundary point. Show tha $u \leq 0$ in U. 

Exercise 26. Suppose that u is upper semicontinuous on T. Show that there are continuou ${ \pmb u } _ { n }$ un such th $u _ { n } \searrow u$ 

Exercise 27. Tak $\psi \in C _ { 0 } ^ { \infty } ( U )$ such that $\textstyle \int \psi d \lambda \ = \ 1$ . Let $\psi _ { \epsilon } ( z ) =$ $\epsilon ^ { - 2 } \psi ( z / \epsilon )$ ). Show tha $\psi _ { \epsilon } * f \to f$ f i $L _ { \mathrm { l o c } } ^ { 1 }$ , i $f \in L _ { \mathrm { l o c } } ^ { 1 }$ and that $\psi _ { e } * f \to f$ u.c. if f is continuous. 

Exercise 28. Show that if A is a positive linear functional on $C _ { 0 } ^ { 2 } ( \Omega )$ ), then there is a positive measure µ in 1 such that $\Lambda \phi = \textstyle \int \phi d \mu$ or all $\phi \in C _ { 0 } ^ { 2 } ( \Omega )$ 

Exercise 29. Prove Weyl's lemma 1.6; cf. (the proof of) Theorem 2.12. 

Exercise 30. Show that $u ( z ) = \log ( 1 / d ( z , \Omega ^ { c } ) )$ s subharmonic in fl. 

Exercise 31. Find all subharmonic u in U such that $\boldsymbol { u } ( z ) = \boldsymbol { u } ( | z | )$ 

Exercise 32. Show that $\begin{array} { r } { m ( r ) = \int u ( r e ^ { i \theta } ) d \theta } \end{array}$ s continuous if u is subharmonic. Hint: First suppose that $\begin{array} { r } { { \pmb u } ( { \pmb z } ) = { \pmb u } ( | { \pmb z } | ) } \end{array}$ 

Exercise 33. Let S be a doubly connected domain with smooth boundary, and let us assume that the Dirichiet's problem can be solved with continuous boundary data (which is true). Then there is a harmonic $\boldsymbol { u } ( z )$ such that ${ \pmb u } = { \bf 0 }$ on the boundary of the bounded component and $R > 1$ on the other one. Show that if R is appropriately chosen, then u has a harmonic conjugate v in Il that is well-defined modulo an integer multiple of 2 $\mathbf { 2 \pi } \pi$ . Then $h ( z ) = \exp ( u ( z ) + i \upsilon ( z ) )$ s a well-defined analytic function in f2 whose image is contained in the annulu $A ( 1 , \exp R )$ ). Show that $h ( z )$ is in fact a conformal equivalence. Hint: First show that h is proper, i.e. $h ^ { - 1 } ( K )$ is compact for each compact K. Then apply the argument principle to cycles in Q approximating an. 

Definition. A set $E \subset \mathbb { C }$ s polar if there is a subharmonic $u \not \equiv - \infty$ such that $E \subset \{ u = - \infty \}$ 

Exercise 34. Show that each countable set is polar. Also show that any polar set has measure zero, and supply a counterexample for the converse. 

Exercise 35. Suppose that $u _ { n } \in S H ( \Omega )$ sup $\smash { \cdot \mathbf { p } _ { n } u _ { n } \leq M }$ where M is locally bounded in 52, and lim s $_ { \cdot \cdot \cdot \infty } u _ { n } \leq 0$ at each point in 52. Show that for each compac $K \subset \Omega$ 2 an $\epsilon > 0$ there is an N such that $u _ { n } < \epsilon$ on K for $n > N$ 

Exercise 36. Show the three-circle theorem: If $f \in A ( A ( 1 , R ) )$ , then 

$$
\log | f (z) | \leq \frac {\log b / | z |}{\log b / a} \log m (a) + \frac {\log | z | / a}{\log b / a} \log m (b),
$$

if $1 < a < | z | < b < R$ nd $m ( r ) = \operatorname { s u p } _ { | z | = r } | f ( z ) |$ 

## Notes

In 1R2, harmonic functions can be considered either as real parts (locally) $\mathbb { R } ^ { 2 }$ of analytic functions, or as homogeneous solutions to a real elliptic equation (the Laplace equation). I have tried to shed light on both aspects, and consequently some facts are proved (at least implicitly) twice. <sub>For</sub> instance, the maximum principle is derived from the mean value property (1.1) (which in turn follows from the mean value property for analytic <sub>func-</sub> tions, as well as from Jensen's formula (2.7)), and also directly from <sub>the</sub> Laplace equation (see Lemma 2.10). 

There is a close connection between Dirichlet's problem <sub>(DP)</sub> <sub>and</sub> <sub>the</sub> Riemann mapping theorem. For instance, the latter implies solvability of DP in all simply connected domains (with reasonable <sub>boundary).</sub> <sub>In</sub> Exercise 33, it is suggested how one can obtain a conformal equivalence from a solution to DP. Solvability of DP under weak <sub>assumptions</sub> <sub>of</sub> <sub>the</sub> regularity of the boundary is studied in Potential theory, in which the 

Newton and Green potentials, polar sets, and capacity are basic concepts; see [Raj for a nice introduction. 

The family of functions $( \psi _ { \epsilon } ) _ { \epsilon > 0 }$ o in Proposition 2.9 and Exercise 27 is called an approximate identity (in $\mathbb { R } ^ { 2 } )$ ). The Poisson kerne $P _ { r } ( t )$ is an approximate identity on the circle T. Previously we have met approximate identities in Section 6 and Exercise 23 in Ch. 3. 

5 

# Zeros, Growth, and Value Distribution

## §1. Weierstrass' Theorem

Our first aim in this chapter is to prove that any subset of $\Omega \subset \mathbb { C }$ that has no limit point in 0 is the zero set of som $f \in A ( \Omega )$ (Weierstrass' theorem). To this end we have to consider infinite products. 

1.1 Lemma. $H f _ { z _ { n } }$ e complex numbers, then 

$$
\left| \prod_ {1} ^ {N} (1 + z _ {n}) - 1 \right| \leq \prod_ {1} ^ {N} (1 + | z _ {n} |) - 1.
$$

Proof. Since 

$$
\prod_ {1} ^ {k + 1} (1 + z _ {n}) - 1 = (1 + z _ {k + 1}) \left(\prod_ {1} ^ {k} (1 + z _ {n}) - 1\right) + z _ {k + 1},
$$

it follows by induction over k that 

$$
\begin{array}{l} \left| \prod_ {1} ^ {k + 1} (1 + z _ {n}) - 1 \right| \leq (1 + | z _ {k + 1} |) \left(\prod_ {1} ^ {k} (1 + | z _ {n} |) - 1\right) + | z _ {k + 1} | \\ = \prod_ {1} ^ {k + 1} (1 + | z _ {n} |) - 1. \end{array}
$$

□ 

1.2 Proposition. If $f _ { n } \in A ( \Omega ) , f _ { n } \notin - \infty$ each component of $\Omega _ { ; }$ and $\sum | 1 - f _ { n } |$ converges u.c., then 

$$
f (z) = \prod_ {1} ^ {\infty} f _ {n} (z) = \lim \prod_ {1} ^ {N} f _ {n} (z)
$$

converges u.c. in Q. Moreover, the zeros off are the union of the zeros of $f _ { n }$ , counted with multiplicities. 

Proof. Take fixed $K \subset \Omega$ . Note that 

$$
\left| \prod_ {1} ^ {N} f _ {n} \right| \leq \prod_ {1} ^ {N} (1 + | 1 - f _ {n} |) \leq \exp \sum_ {1} ^ {N} | 1 - f _ {n} | \leq C\tag{1.1}
$$

on $\kappa$ , independently of N (where we use that $1 + x \leq \exp x )$ . If $N \geq M$ then by the lemma $( z _ { n } = f _ { n } - 1 )$ and (1.1), 

$$
\begin{array}{l} \left| \prod_ {1} ^ {N} f _ {n} - \prod_ {1} ^ {M} f _ {n} \right| = \left| \prod_ {1} ^ {M} f _ {n} \right| \left| \prod_ {M + 1} ^ {N} f _ {n} - 1 \right| \\ \leq C \left(\prod_ {M + 1} ^ {N} (1 + | 1 - f _ {n} |) - 1\right) \leq C \left(\exp \sum_ {M + 1} ^ {N} | 1 - f _ {n} | - 1\right), \end{array}
$$

which tends to 0 uniformly on K whe $N \ge M \to \infty ;$ therefore, the product converges uniformly on K. Thus, the first statement is proved. 

For the second statement, note that each $z \in \Omega$ has a neighborhood where at most a finite number of $f _ { n }$ have zeros, since locall $\textstyle \sum _ { M + 1 } ^ { \infty } | 1 - f _ { n } | < 1 / 2$ if M is large enough. No $\begin{array} { r } { \prod _ { 1 } ^ { \infty } f _ { n } = \prod _ { 1 } ^ { M } f _ { n } \prod _ { M + 1 } ^ { \infty } f _ { n } } \end{array}$ and 

$$
\left| \prod_ {M + 1} ^ {N} f _ {n} - 1 \right| \leq \exp \sum_ {M + 1} ^ {N} | 1 - f _ {n} | - 1 \leq \exp 1 / 2 - 1 <   1,
$$

and therefore $\Pi _ { M + 1 } ^ { \infty } f _ { n }$ has no zeros near z. 

Let 

$$
W _ {0} = 1 - z, \quad W _ {p} (z) = (1 - z) \exp \sum_ {1} ^ {p} \frac {z ^ {j}}{j}, \quad p \geq 1.
$$

1.3 Lemma. $W _ { p } ( z ) = 0$ if and only $i f z = 1$ moreover, $| 1 - W _ { p } ( z ) | \leq | z | ^ { p + 1 }$ in $\boldsymbol { \tau }$ 

Proof. If $h = 1 - W _ { p }$ , the $\pmb { h } ( \mathbf { 0 } ) = \mathbf { 0 }$ 0 an $h ^ { \prime } ( z ) \ : - \ : z ^ { p } \exp { \sum _ { 1 } ^ { p } z ^ { j } / j }$ Hence, $\phi ( z ) = h ( z ) / z ^ { p + 1 }$ s analytic and, since $\phi$ has positive Taylor coefficients, $| \phi ( z ) | \leq \phi ( | z | ) \leq \phi ( 1 ) \leq 1$ for $| z | < 1$ 

We now are prepared to construct functions with prescribed zeros. 

1.4 Weierstrass' Theorem. Suppose that {a $\{ a _ { n } \}$ s a sequence in $\Omega \subset \mathbb { P }$ with no limit point in $\Omega , \Omega \neq \mathbb { P }$ and $\scriptstyle { m _ { n } }$ s a sequence of positive integers. Then there is an $f \in A ( \Omega )$ that has zeros of orders $\scriptstyle { m _ { n } }$ n at ${ \pmb a } _ { \pmb n }$ and no others. 

Proof. We may assume tha $\infty \in \Omega$ and that oo $\neq a _ { n }$ for each n. Let $\alpha _ { n }$ be an enumeration such that each ${ \pmb a } _ { \pmb n }$ occurs precisely $\scriptstyle { m _ { n } }$ times. Take $\beta _ { n } \in \mathbb { P } \setminus$ \ S2 such th $| \beta _ { n } - \alpha _ { n } | = d ( \alpha _ { n } , \partial \Omega )$ ). We claim tha 

$$
f (z) = \prod_ {1} ^ {\infty} W _ {n} \left(\frac {\alpha_ {n} - \beta_ {n}}{z - \beta_ {n}}\right)
$$

has the required properties. In fact, since oo is not a limit point of $\left\{ \alpha _ { n } \right\}$ $| \beta _ { n } - \alpha _ { n } | = d ( \alpha _ { n } , \partial \Omega ) \to 0$ when $n  \infty$ , and hence there is for a given $\kappa \subset \Omega$ an N such that $| z - \beta _ { n } | \geq d ( K , \partial \Omega ) > 2 | \alpha _ { n } - \beta _ { n } | { \mathrm { ~ i f ~ } } n \geq N$ and $z \in \kappa$ . Thus, $| \alpha _ { n } - \beta _ { n } | / | z - \beta _ { n } | \leq 1 / 2$ f n $n \geq N$ nd hence, by Lemma 1.3, 

$$
\left| 1 - W _ {n} \left(\frac {\alpha_ {n} - \beta_ {n}}{z - \beta_ {n}}\right) \right| \leq 2 ^ {- n}, \quad n \geq N, z \in K.
$$

It now follows from Proposition 1.2 that f has the desired properties. 

Certainly this theorem, as well as the next two corollaries, fail if $\Omega = \mathbb { P } .$ 

1.5 Corollary. If g is meromorphic in $\Omega \subset \mathbb { C } ,$ , then $\mathbf { \mu } _ { g \mathrm { ~ = ~ } f / h }$ or some $f , h \in A ( \Omega )$ 

Proof. Take an h that has zeros where g has poles, and with the same multiplicities. Then $\pmb { f } = \pmb { g } \pmb { h }$ is analytic. □ 

1.6 Corollary. ${ \pmb { I } } { \pmb { f } } \ { \pmb { \alpha } } _ { j }$ s a sequence with no limit point in $\Omega \subset \mathbb { C } , f _ { j }$ is analytic near $\alpha _ { j }$ and m $\mathbf { m } _ { j }$ re positive integers, then there is an $f \in A ( \Omega )$ such that $f ( z ) \stackrel { \cdot } { - } f _ { j } ( z ) \stackrel { \cdot } { = } \mathcal { O } ( | z - \alpha _ { j } | ^ { m _ { j } + 1 } )$ ) whe $z  \alpha _ { j }$ 

Thus, the Taylor expansion of f can be prescribed up to order $\mathbf { \nabla } m _ { j }$ at each $\pmb { \alpha } _ { j }$ . 

Proof. Take $g \in A ( \Omega )$ , which has zeros of order $m _ { j } + 1$ at $\pmb { \alpha } _ { j }$ . According to Mittag-Leffier's theorem, there is a meromorphic h in SZ having poles only at $\alpha _ { j }$ such tha $h - f _ { j } / g$ s analytic near $\alpha _ { j }$ . Then let $\pmb { f } = \pmb { g } \pmb { h }$ □ 

1.7 Corollary. There is an $f \in A ( \Omega )$ hat cannot be continued to any larger domain. More precisel $H a \in \Omega , g \in A ( D ( a , r ) )$ ), an $\pmb { f } = \pmb { g }$ near ${ \pmb { a } } ,$ then $D ( a , r ) \subset \Omega$ 

Notice that for a general domain the statement about f is stronger than: $I f a \in \Omega , g \in A ( D ( a , r ) )$ )) and $\pmb { f } = \pmb { g }$ in $D ( \pmb { a } , \pmb { r } ) \cap \Omega$ , then $D ( a , r ) \subset \Omega$ . For instance, if $\Omega = \mathbb { C } \setminus \{ z ;$ m $z = 0 , \Re \mathbf { e } z \ge 0 \}$ then log z in SZ satisfies the latter statement but not the one in the corollary. 

Proof of Corollary 1.7. Let a $\alpha _ { n }$ e an enumeration of all points in Il withrational coordinates such that each such point occurs an infinite numberof times. Let $\textstyle K _ { n }$ e an increasing exhausting sequence of compact sets in$\Omega ,$ 1, and choose for each n $w _ { n } \in \Omega \setminus K _ { n }$ such that $| \alpha _ { n } - w _ { n } | \leq d ( \alpha _ { n } , \partial \Omega )$ Since any fixed compact set is contained in som $\smash { K _ { n } }$ , the sequenc ${ \pmb w } _ { \pmb n }$ has no limit point in $\Omega ,$ , and hence there is an analytic function $\pmb { f }$ withzeros ${ \pmb w } _ { \pmb n }$ and no others. Now, if $\pmb { a } \in \pmb { \Omega }$ has rational coordinates, then thelargest open disk $\boldsymbol { D } ( \boldsymbol { \mathbf { a } } , \boldsymbol { r } )$ included in 11 will contain infinitely many points$\scriptstyle w _ { n }$ ,, and hence no function that equal $\pmb { f }$ near a can be analytic (or evenmeromorphic) in any larger disk with center a. Prom this the corollaryfollows. 口

## §2. Zeros and Growth

So far we only have considered the existence of analytic functions with prescribed zeros. We now shall study the connection between the "number of zeros" and the growth. As a simple example, note that if an entire function has m zeros (counted with multiplicities), then it must grow at least as fast as $| z | ^ { m }$ when $z  \infty$ . This is an instance of a general phenomenon which, roughly speaking, means that "the more zero $\pmb { f }$ has, the faster $\left| f \right|$ must grow." Conversely, if there are not too many prescribed zeros, one can find a function with these zeros that does not grow too fast. 

If f is analytic in the disk $D ( 0 , R )$ , we can measure its growth by its characteristic function 

$$
T (r, f) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \sqrt {1 + | f (r e ^ {i \theta}) | ^ {2}} d \theta - \log \sqrt {1 + | f (0) | ^ {2}}.
$$

Since $z \mapsto$ log $\sqrt { 1 + | f ( z ) | ^ { 2 } }$ is subharmonic (see Exercise 20 in Ch. 4), $T ( r , f )$ is a nonnegative increasing function f $r \ < \ R$ and $T ( 0 , f ) = 0$ Note that 

$$
T (r, f) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} | f (r e ^ {i \theta}) | d \theta + \mathcal {O} (1)
$$

whe $r \nearrow \ R$ since log $\scriptstyle { \sqrt { 1 + x ^ { 2 } } } - \log ^ { + } x |$ is less than some constant (lo $\sqrt { 2 } )$ for all $\pmb { x } > \mathbf { 0 }$ . In the same way, one verifies tha $T ( r , f - a ) = T ( r , f ) + \mathcal { O } ( 1 )$ for each fixed a and tha $T ( r , a f ) = T ( r , f ) + \mathcal { O } ( 1 )$ f a $\pmb { a } \neq \mathbf { 0 }$ . Clearly, control of $T ( r , f )$ puts some growth restriction on $f ,$ contrary to f $\textstyle { \int \log | f ( r e ^ { i \theta } ) | d \theta }$ which is constant in $\pmb { r }$ if f is nonvanishing. If $\pmb { f }$ is analytic in the disk $D ( 0 , R )$ and $r < R ,$ we let $n ( r , f )$ denote the number of zeros o $\pmb { f }$ on the closed disk $\{ | z | \leq r \}$ ; and if $f ( 0 ) \neq 0$ we let 

$$
N (r, f) = \int_ {0} ^ {r} n (s, f) \frac {d s}{s}.
$$

If $\pmb { f } ( \mathbf { 0 } ) = \mathbf { 0 }$ , the expression 

$$
N (r, f) - N (r _ {0}, f) = \int_ {r _ {0}} ^ {r} n (s, f) \frac {d s}{s}
$$

is at least well defined, and its growth whe $r \nearrow R$ does not depend on the choice o $\pmb { r _ { 0 } }$ o. I $\alpha _ { 1 } , \alpha _ { 2 } , \ldots$ . are the zeros of f (counted with multiplicities), we claim that 

$$
N (r, f) = \sum_ {| \alpha_ {j} | \leq r} \log \frac {r}{| \alpha_ {j} |}.\tag{2.1}
$$

In fact, i $| \alpha _ { 1 } | \leq | \alpha _ { 2 } | \leq \ldots$ we have 

$$
\begin{array}{r l} \int_ {0} ^ {r} n (s, f) \frac {d s}{s} & = \sum_ {1} ^ {M - 1} \int_ {| \alpha_ {k} |} ^ {| \alpha_ {k + 1} |} n (s, f) \frac {d s}{s} + \int_ {| \alpha_ {M} |} ^ {r} n (s, f) \frac {d s}{s} \\ & = \sum_ {1} ^ {M - 1} k \log \frac {| \alpha_ {k + 1} |}{| \alpha_ {k} |} + M \log \frac {r}{| \alpha_ {M} |} = \sum_ {1} ^ {M} \log \frac {r}{| \alpha_ {k} |}. \end{array}
$$

A more suggestive verification can be obtained by noting tha $d n / d s =$ $\sum _ { 1 } ^ { N } \delta _ { | \alpha _ { k } | }$ in the distribution sense, since (2.1) then immediately follows from a (formal) integration by parts. 

2.1 Jensen's Formula. Let f be analytic in $D ( 0 , R ) , r < R$ and let $\alpha _ { n }$ be the zeros off on $\overline { { \cal D ( 0 , r ) } }$ ordered such that $| \alpha _ { n } | \leq | \alpha _ { n + 1 } |$ . Assume that $f ( 0 ) \neq 0$ . Then 

$$
N (r, f) = \sum \log \frac {r}{| \alpha_ {n} |} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (r e ^ {i \theta}) | d \theta - \log | f (0) |.\tag{2.2}
$$

In fact, this is simply Jensen's formula in Ch. 4 applied to ${ \pmb u } = \log | f |$ An independent proof is outlined in Exercise 3. This formula implies a restriction on the amount of zeros o $\pmb { f }$ in terms of its growth. In fact, for any f that is analytic in $D ( \mathbf { 0 } , R )$ we get $( \mathrm { i } \mathbf { f } \ f ( 0 ) = 0$ apply Jensen's formula to $f ( z ) / z ^ { M } )$ 

$$
N (r, f) - N (r _ {0}, f) \leq T (r, f) + \mathcal {O} (1).\tag{2.3}
$$

We now shall consider the class of functions in the unit disk with a bounded characteristic function, the Nevanlinna class 

$$
\mathcal {N} = \left\{f \in A (U); \sup _ {r <   1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} | f (r e ^ {i \theta}) | d \theta <   \infty \right\}.
$$

The inequality (2.3) implies tha $N ( r , f )$ is bounded for eac $\pmb { f } \in \mathcal N$ . This can be rephrased in the following way. 

2.2 Theorem. $I f \alpha _ { 1 } , \alpha _ { 2 } , \ldots$ re the zeros, counted with multiplicities, to an $\pmb { f } \in \mathcal N$ then they satisfy the Blaschke condition 

$$
\sum 1 - | \alpha_ {j} | <   \infty .
$$

Proof. We may assume that $f ( 0 ) \neq 0$ The Nevanlinna condition and Jensen's formula (or (2.3)) imply that 

$$
C \geq \sum_ {| \alpha_ {k} | \leq r} \log \frac {r}{| \alpha_ {k} |} \geq \sum_ {| \alpha_ {k} | \leq r} (r - | \alpha_ {k} |),
$$

for some constant C and all $r < 1$ which proves the theorem. 

We now shall see that, conversely, any sequence satisfying the Blaschke condition occurs as the zero set of some Nevanlinna function. Actually, there is such a function that is even bounded. Let $H ^ { \infty }$ denote the space of bounded analytic functions in $\boldsymbol { \tau }$ with norm 

$$
\| f \| _ {H ^ {\infty}} = \sup _ {U} | f |.
$$

Clearly, $H ^ { \infty } \subset N .$ 

2.3 Theorem. $H f \left\{ \alpha _ { n } \right\}$ s a sequence in U such that $\sum 1 - | \alpha _ { n } | < \infty$ and each $\alpha _ { n } \neq 0$ , then 

$$
B (z) = z ^ {k} \prod_ {1} ^ {\infty} \frac {\alpha_ {n} - z}{1 - \bar {\alpha} _ {n} z} \frac {| \alpha_ {n} |}{\alpha_ {n}}\tag{2.4}
$$

is in $H ^ { \infty } , \mathrm { \ } \| B \| _ { \infty } = 1$ 1, and B has precisely the zero $\alpha _ { n }$ n and $\mathbf { 0 }$ (counted with multiplicities). Moreover, 

$$
B ^ {*} (e ^ {i \theta}) = \lim _ {r \nearrow 1} B (r e ^ {i \theta})
$$

exists for a.e $\theta , | B ^ { * } ( e ^ { i \theta } ) | = 1$ for a.e. $\theta ,$ and 

$$
\lim _ {r \nearrow 1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | B (r e ^ {i \theta}) | d \theta = 0.\tag{2.5}
$$

Proof. Since 

$$
\left| 1 - \frac {\alpha_ {n} - z}{1 - \bar {\alpha} _ {n} z} \frac {| \alpha_ {n} |}{\alpha_ {n}} \right| = \left| \frac {(\alpha_ {n} + | \alpha_ {n} | z) (1 - | \alpha_ {n} |)}{(1 - \bar {\alpha} _ {n} z) \alpha_ {n}} \right| \leq \frac {1 + r}{1 - r} (1 - | \alpha_ {n} |), \quad | z | \leq r,
$$

it is clear that the product converges u.c., that B has the desired zeros, andrj that $| B | \le 1$ 1. For the existence of the radial limits $B ^ { \ast }$ , see Theorem 2.2 in Ch. 6. The limit (2.5) exists since log $| B |$ is subharmonic and nonpositive. $\scriptstyle B _ { N }$ is the product of the N first factors in (2.4), then $\scriptstyle B _ { N }$ is continuous on $\overrightarrow { \tau }$ and has modulus 1 on $x ;$ therefore, 

$$
\begin{array}{l} \log | (B / B _ {N}) (0) | \leq \lim _ {r \nearrow 1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | (B / B _ {N}) (r e ^ {i \theta}) | d \theta \\ = \lim _ {r \nearrow 1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | B (r e ^ {i \theta}) | d \theta + 0 \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | B ^ {*} (e ^ {i \theta}) | d \theta \leq 0, \end{array}
$$

where the next to last inequality follows from Fatou's lemma (keeping inmind that log $| B | \leq 0 )$ ). Since lo $\smash { \big \{ ( B / B _ { N } ) ( 0 ) \big \} \big / \nearrow 0 }$ when $N  \infty$ , (2.5)and the equality $| B ^ { * } | = 1 ~ \mathsf { a . e }$ follow. 口

A product of the form (2.4) is called a Blaschke product. These products will play an important role in subsequent chapters. 

2.4 Remark. The problem of finding an analytic function with prescribed zeros and a certain growth can be rephrased as a problem for the inhomogeneous Laplace equation. For the sake of simplicity, let us assume that fl is simply connected. The case when n is finitely connected works in essentially the same way; see Exercise 11. If $\Delta u = \textstyle \sum \delta _ { a _ { j } }$ (in the distribution sense), we claim that there is an analytic f with zero set $\left\{ \alpha _ { j } \right\}$ such that $u = \log | f |$ 1. Thus the problem is to solve the Laplace equation with control of the growth of the solution. In fact, if $\pmb { h } ( z )$ is an arbitrary function with the prescribed zeros, then $\boldsymbol { u } ( z ) - \log | h ( z ) |$ is harmonic and hence it is $\scriptstyle { \mathtt { R e } } g ( z )$ for some analyti $\pmb { g } ( \pmb { z } )$ ). Then $f ( z ) = h ( z ) \exp { g ( z ) }$ works. Notice that the Blaschke product is precisely the solution obtained in this way from the solution to $\Delta u = \textstyle \sum \delta _ { a , j }$ given by the Green function; cf. 2.14 in Ch. 4. 

One also can construct entire functions with prescribed zeros and with control of the growth. Le $\alpha _ { n }$ be a sequence (with multiplicities) in C with no limit point. Using the recipe in the proof of Weierstrass' theorem we get the entire function 

$$
f (z) = \prod_ {1} ^ {\infty} W _ {p _ {n}} (z / \alpha_ {n})
$$

with zeros $\alpha _ { n }$ , wher $p _ { n } = n - 1$ However, if one has some control of the sequence $\alpha _ { n }$ ,, one can choose smaller ${ \pmb p _ { \pmb n } }$ . For instance $\mathrm { i f } \sum 1 / | \alpha _ { n } | ^ { p + 1 } <$ oo, one can tak ${ \pmb p } _ { \pmb n } = { \pmb p }$ and form the product $\Pi _ { 1 } ^ { \infty } W _ { p } ( z / \alpha _ { n } )$ which is $\mathcal { O } ( \exp { \lvert z \rvert ^ { p + 1 } } )$ ) whe $| z | $ oo; see Exercises 4 and 5. An entire function that satisifies such a growth condition for som $\pmb { p }$ is said to be of finite order. 

## §3. Value Distribution of Entire Functions

We now turn our attention to value distribution of entire functions. Since $T ( r , f ) = T ( r , f - a ) + \mathcal { O } ( 1 )$ ensen's formula also puts some restrictions on how often the value a can be attained by the functio $\pmb { f }$ . If ${ \pmb n } ( { \pmb r } , { \pmb f } , { \pmb a } ) =$ $\pmb { n } ( \pmb { r } , \pmb { f } - \pmb { a } )$ and $N ( r , f , a ) = N ( r , f - a )$ , then 

$$
N (r, f, a) - N (r _ {0}, f, a) \leq T (r, f) + \mathcal {O} (1).\tag{3.1}
$$

We will show that an entire function must attain all but a few exceptional values as often as is possible in view of (3.1). In particular, the little Picard theorem will follow. 

We first notice that one can get uniform estimates from estimates of the characteristic function. Without loss of generality we may assume that $\pmb { f } ( \mathbf { 0 } ) = \mathbf { 0 }$ ; otherwise, we can replace f wit $\pmb { f } - \pmb { f } ( \mathbf { 0 } )$ ). Sinc ${ \pmb u } ( z ) =$ log $\sqrt { 1 + | f ( z ) | ^ { 2 } }$ is subharmonic, 

$$
\int_ {D (0, r)} u d \lambda \leq T (r, f) \pi r ^ {2}\tag{3.2}
$$

for al $\mathbf { \boldsymbol { r } } ;$ and since ${ \pmb u } \ge { \bf 0 }$ , then 

$$
u (z) \leq \frac {1}{\pi | z | ^ {2}} \int_ {D (z, | z |)} u d \lambda \leq \frac {1}{\pi | z | ^ {2}} \int_ {D (0, 2 | z |)} u d \lambda \leq 4 T (2 | z |, f)\tag{3.3}
$$

for all $z \ { \mathrm { i f } } \ f ( 0 ) = 0 .$ 

## 3.1 Lemma. If f is entire and

$$
\liminf _ {r \to \infty} \frac {T (r , f)}{\log r} \leq m,
$$

then f is a polynomial of degree at most m. 

Proof. First suppose that $m = 0$ Then the condition implies tha $T ( r _ { j } , f ) \le$ E lo $\pmb { r _ { j } }$ j for some sequenc $r _ { j } \to \infty$ . Hence, by (3.3), 

$$
\sup _ {| z | \leq r _ {j} / 2} | f (z) | \leq r _ {j} ^ {4 \epsilon},
$$

and thus $\pmb { f }$ is constant; cf. the proof of Liouville's theorem. Now one can proceed by induction, noting tha $T ( r , ( f ( z ) - f ( 0 ) ) / z ) \leq T ( r , f ( z ) - f ( 0 ) ) -$ lo $r + \mathcal { O } ( 1 ) = T ( r , f ) - \log r + \mathcal { O } ( 1 )$ 0 

For a nonconstant entire function $f ,$ the defect with respect to the value a is defined as 

$$
\delta (f, a) = 1 - \limsup _ {r \to \infty} \frac {N (r , f , a)}{T (r , f)},
$$

so that the defect $\delta ( f , \pmb { \alpha } )$ is a number between 0 and 1 that measures to what extent $\pmb { f }$ fails to attain the value a as often as it possibly can in view of (3.1). 

3.2 Example. Consider $\pmb { f } ( z ) = \exp ( z ^ { k } )$ or some positive integer k. Since $\pmb { f } ( z )$ has no zeros $N ( r , f , 0 ) = 0$ and henc $\delta ( f , 0 ) = 1$ . On the other hand, 

$$
T (r, f) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} \exp (r ^ {k} \cos (k \theta)) d \theta + \mathcal {O} (1),
$$

and therefor $\begin{array} { r } { \operatorname* { l i m } _ { r \to \infty } T ( r , f ) / r ^ { k } = 1 / \pi } \end{array}$ ince n $n ( r , f , 1 ) \sim k r ^ { k } / \pi$ we have that $N ( r , f , 1 ) \sim r ^ { k } / \pi$ nd hence $\delta ( f , 1 ) = 0$ . In the same way one can verify tha $\pmb { \delta } ( f , \pmb { \alpha } ) = \mathbf { 0 }$ for all $\pmb { a } \neq \mathbf { 0 }$ 

This example illustrates a general phenomenon. 

3.3 Theorem (The Defect Relation). If f is entire and nonconstant, and $a _ { 1 } , a _ { 2 } , \ldots , a _ { k }$ are distinct complex numbers, then 

$$
\sum_ {1} ^ {k} \delta (f, a _ {j}) \leq 1.
$$

In particular, the defect must be zero for all but a countable set o values. If f totally avoids some value, then the defect is zero for all other values, i.e., the little Picard theorem follows. Moreover, if f attains some value a only a finite number of times, the $N ( r , f , a ) = m \log r + \mathcal { O } ( 1 )$ and therefore the defect with respect to a is 1 unless f is a polynomial of degree $_ { \pmb { m } }$ (cf. Lemma 3.1). Hence, any entire f that is not a polynomial attains all values, with one possible exception, infinitely many times. If f is a polynomial, then the defec $\pmb { \delta } ( f , \pmb { \alpha } ) = \pmb { 0 }$ for all values a, and thus we have strict inequality in the defect relation. 

3.4 Remark. One also can define characteristic function and defect fo meromorphic functions; the corresponding result then is that for a noncon stant meromorphic f no sum of defects can exceed 2. Since an analytic function is just a meromorphic one that avoids oo, this statement immediately implies Theorem 3.3. 

The rest of this chapter is devoted to the proof of Theorem 3.3. Even though we restrict ourselves to the case when f avoids the value $\infty ,$ , it is natural to adopt an invariant view of P. If it is parametrized by $z \in \mathbb { C }$ as usual, then the measure 

$$
d \mu (z) = \frac {1}{\pi} \frac {d \lambda (z)}{(1 + | z | ^ {2}) ^ {2}}
$$

is invariant with respect to the unitary linear fractional transformations of IP (cf. Exercises 33-36 in Ch. 2), i.e., the measure of a given (measurable) set is not changed if it is moved by such a mapping. Moreover, we have the invariant distance 

$$
\chi (z, w) = \frac {| z - w |}{\sqrt {1 + | z | ^ {2}} \sqrt {1 + | w | ^ {2}}};
$$

$\chi ( z , w ) = 0$ if and only if $z = w$ , and $x ( z , w ) \leq 1$ with equality if and only if z and w are antipodal on P. 
For a meromorphic f in $D ( 0 , R )$ and $f ( 0 ) \neq a \in \mathbb { P }$ we define the proximity function 

$$
m (r, f, a) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \frac {1}{\chi (f (r e ^ {i \theta}) , a)} d \theta - \log \frac {1}{\chi (f (0) , a)}.
$$

It measures how close to a the values off are on the circle $| z | = r$ . Jensen's formula can be rephrased as (check!) 

3.5 Proposition. If f is analytic in $D ( 0 , R )$ and $\alpha \neq f ( 0 )$ , then 

$$
T (r, f) = m (r, f, a) + N (r, f, a), \quad r <   R.\tag{3.4}
$$

Note that (3.4) is exact, i.e., not modulo $\mathcal { O } ( 1 )$ . By the invariance of $d \mu$ and $x$ it follows (Exercise 17) tha $\begin{array} { r } { \int _ { \mathbb { P } } m ( r , f , a ) \dot { d } \mu ( a ) = 0 } \end{array}$ and hence 

$$
\int_ {\mathbf {P}} N (r, f, a) d \mu (a) = T (r, f);
$$

therefore, at least $N ( r , f , \pmb { \alpha } )$ equals $T ( r , f )$ in the mean. Moreover, it follows that the proximity function $m ( r , f , \pmb { \alpha } )$ s negative for some values a. Nevertheless, we have 

3.6 Lemma. If f is an entire function, then 

$$
N (r, f, a) - N (r _ {0}, f, a) \leq T (r, f) + \mathcal {O} (1),
$$

where $\mathcal { O } ( 1 )$ is uniform in ${ \pmb { a } } \in \mathbb { P }$ 

Proof. Without loss of generality we may assume that $\pmb { f } ( 0 ) = \mathbf { 0 }$ . For a $\neq 0$ 

$$
\begin{array}{r l} N (r, f, a) - N (r _ {0}, f, a) & \leq N (r, f, a) \\ & = T (r, f) - m (r, f, a) \leq T (r, f) + \log \frac {1}{\chi (f (0) , a)}. \end{array}\tag{3.5}
$$

On the other hand, for a near 0 (recall that ${ \boldsymbol { T } } \geq { \bf 0 } )$ 

$$
\begin{array}{l} N (r, f, a) - N (r _ {0}, f, a) \leq T (r, f) - \big (m (r, f, a) - m (r _ {0}, f, a) \big) \\ \quad \leq T (r, f) + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \frac {1}{\chi (f (r _ {0} e ^ {i \theta}) , a)} d \theta \\ \quad \leq T (r, f) + C - \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f (r _ {0} e ^ {i \theta}) - a | d \theta \leq T (r, f) + C _ {1}. \end{array}\tag{3.6}
$$

To see the last inequality, note that the integral is $\geq - C _ { 2 }$ for a near 0 since $f \neq 0$ on $| z | = r _ { 0 }$ if ro is small and the integral is an increasing function of $\pmb { r _ { 0 } }$ $\pmb { r _ { 0 } }$ . From (3.5) and (3.6) the lemma follows. □ 

Proof of Theorem 3.3. Let p $\rho ( a )$ e a positive function on $\pmb { \mathbb { P } }$ with total mass I with respect to $d \mu ( \pmb { \alpha } )$ , and let 

$$
\lambda_ {\rho} (r) = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \rho (f (r e ^ {i \theta})) \frac {| f ^ {\prime} (r e ^ {i \theta}) | ^ {2}}{(1 + | f (r e ^ {i \theta}) | ^ {2}) ^ {2}} d \theta .
$$

A principal part of the proof is contained in the following estimate. 

3.7 Lemma. For r $\mathbf { \nabla } \mathbf { r } > \mathbf { 0 }$ utside a set $E \subset [ 0 , \infty )$ f finite measure, 

$$
\log \lambda_ {\rho} (r) \leq \log r + 4 \log T (r, f) + \mathcal {O} (1).
$$

Proof. First notice that 

$$
\int_ {\mathbf {P}} n (r, f, a) \rho (a) d \mu (a) = \frac {1}{\pi} \int \frac {\rho (a) d \lambda (a)}{(1 + | a | ^ {2}) ^ {2}} = \int_ {0} ^ {r} \lambda_ {\rho} (t) t d t,
$$

where the integral in the middle is over the multivalued image of $D ( \mathbf { 0 } , \pmb { r } )$ under the mapping $f .$ Hence, in view of Lemma 3.6 we get 

$$
\begin{array}{r l} & {\int_ {r _ {0}} ^ {r} \frac {d s}{s} \int_ {0} ^ {s} \lambda_ {\rho} (t) t d t} \\ & {\qquad = \int_ {\mathbf {P}} (N (r, f, a) - N (r _ {0}, f, a)) \rho (a) d \mu (a) \leq T (r, f) + C.} \end{array}\tag{3.7}
$$

To conclude the lemma from (3.7), let 

$$
L (s) = \int_ {0} ^ {s} \lambda_ {\rho} (t) t d t \quad \text { and } \quad K (r) = \int_ {r _ {0}} ^ {r} L (s) \frac {d s}{s}.
$$

Let $E'=\{s\ge r_1:\lambda_\rho(s)\ge L(s)^2/s\}$, where $r_1>0$ is chosen with $L(r_1)>0$. Then

$$
\int_ {E ^ {\prime} \cap [ r _ {1}, \infty)} d s \leq \int_ {r _ {1}} ^ {\infty} \frac {s \lambda_ {\rho} (s) d s}{L (s) ^ {2}} = \int_ {r _ {1}} ^ {\infty} \frac {d L (s)}{L (s) ^ {2}} \leq \frac {1}{L (r _ {1})} <   \infty .
$$

Similarly, let $E''=\{r\ge r_1:L(r)\ge rK(r)^2\}$, choosing $r_1$ large enough that $K(r_1)>0$. Then

$$
\int_ {E ^ {\prime \prime} \cap \left\{r _ {1}, \infty\right)} d r = \int_ {E ^ {\prime \prime} \cap \left\{r _ {1}, \infty\right)} r \frac {d K (r)}{L (r)} \leq \int_ {r _ {1}} ^ {\infty} \frac {d K (r)}{K (r) ^ {2}} \leq \frac {1}{K \left(r _ {1}\right)} <   \infty .
$$

For $\pmb { r }$ outside $E = E ^ { \prime } \cup E ^ { \prime \prime }$ we have 

$$
\lambda_ {\rho} (r) \leq \frac {L (r) ^ {2}}{r} \leq \frac {r ^ {2} K (r) ^ {4}}{r} \leq r (T (r, f) + C) ^ {4},
$$

and hence the lemma is proved. 

We now can conclude the proof of Theorem 3.3. By Jensen's inequality, 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \left(\rho (f (r e ^ {i \theta})) \frac {| f ^ {\prime} (r e ^ {i \theta}) | ^ {2}}{(1 + | f (r e ^ {i \theta}) | ^ {2}) ^ {2}}\right) d \theta \leq \log \lambda_ {\rho} (r, f) - \log 2,
$$

and hence 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \rho (f (r e ^ {i \theta})) d \theta \leq 4 T (r, f) + \log \lambda_ {\rho} (r, f) + \mathcal {O} (1)\tag{3.8}
$$

when $r  \infty$ since log $| f ^ { \prime } ( z ) | ^ { 2 }$ 2 is subharmonic. Le $a _ { 0 } , a _ { 1 } , \ldots , a _ { k }$ be distinct points on $\mathbb { P }$ and set 

$$
\log \rho (a) = 2 \sum \log \frac {1}{\chi (a , a _ {j})} - 2 \log \left(\sum \log \frac {2}{\chi (a , a _ {j})}\right) - C.
$$

Then $\pmb { \rho } ( \pmb { a } )$ is integrable with respect to $\scriptstyle d \mu ( a )$ , and we can choose $^ { c }$ so that the total mass of $\pmb { \rho }$ is 1. We may assume that f ${ f ( 0 ) }$ differs from each of $a _ { 0 } , \ldots , a _ { k }$ . If we apply (3.8) to this choice of ${ \pmb \rho } ,$ , we get 

$$
\begin{array}{l} 2 \sum m (r, f, a _ {j}) \leq 4 T (r, f) + \log \lambda_ {\rho} (r) \\ \qquad + \frac {1}{\pi} \int_ {0} ^ {2 \pi} \log \left(\sum \log \frac {1}{\chi (f (r e ^ {i \theta}) , a _ {j})}\right) d \theta + \mathcal {O} (1). \end{array}
$$

Jensen's inequality and (3.4) (recall tha $N \geq 0 )$ yield that 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log \left(\sum \log \frac {1}{\chi (f (r e ^ {i \theta}) , a _ {j})}\right) d \theta \leq C \log T (r, f) + \mathcal {O} (1),
$$

and hence by Lemma 3.7 we get 

$$
\sum_ {0} ^ {k} m (r, f, a _ {j}) \leq 2 T (r, f) + \frac {1}{2} \log r + C \log T (r, f) + \mathcal {O} (1)\tag{3.9}
$$

for $\pmb { r }$ outside E. Since we already know that the theorem holds for polynomials, in view of Lemma 3.1 we may assume that 

$$
\limsup _ {r \to \infty} \frac {\log r}{T (r , f)} = 0.
$$

Letting $a _ { 0 } = \infty$ we now obtain Theorem 3.3 from (3.9) since 

$$
\delta (f, a) = 1 - \operatorname * {l i m s u p} _ {r \to \infty} \frac {N (r , f , a)}{T (r , f)} = \operatorname * {l i m i n f} _ {r \to \infty} \frac {m (r , f , a)}{T (r , f)}
$$

(if ${ \pmb f } ( { \pmb 0 } ) \neq { \pmb a } )$ and $\delta ( f , \pmb { \alpha _ { 0 } } ) = 1$ 

□ 

## Supplementary Exercises

Exercise 1. Suppose tha $f \in A ( U )$ . One says that $\alpha \in T$ s a regular point for f if there ar $r > 0$ and $g \in A ( D ( \alpha , r ) )$ such tha $\pmb { f } = \pmb { g }$ on $U \cap D ( \alpha , r )$ ). Show that i $\begin{array} { r } { f = \sum a _ { n } z ^ { n } } \end{array}$ and lim sup $| a _ { n } | ^ { 1 / n } = 1$ , then some point on $_ { \pmb { T } }$ is singular (i.e., nonregular). 

Exercise 2. Let $\pmb { a } _ { j }$ be points in the upper half-plane. Find a condition on $\left\{ a _ { j } \right\}$ } so tha $\Pi ( z - a _ { j } ) / ( z - \bar { a } _ { j } )$ efines an analytic function there. 

Exercise 3. Prove Jensen's formula (2.2) without any reference to Jensen's formula in Ch. 4. First show that the mean value property for the function 

$$
\log \left| f (z) \prod \frac {r}{z - \alpha_ {n}} \right|
$$

implies the desired equality modulo the sum 

$$
\sum \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | 1 - e ^ {- i \theta} \alpha_ {n} / r | d \theta .
$$

Then show that each of these integrals actually vanishes. 

Exercise 4. Suppose that $\alpha _ { j }$ s a sequence in C such that 

$$
\sum 1 / | \alpha_ {j} | ^ {p + 1} <   \infty .
$$

Show that 

$$
f (z) = \prod_ {j} W _ {p} (z / \alpha_ {j})
$$

defines an entire function such that $| f ( z ) | \leq \exp { C | z | ^ { p + 1 } }$ 

Exercise 5. Show that if f is an entire function of finite order, i.e., log $| f ( z ) | = \mathcal { O } ( | z | ^ { m } )$ for some m when $| z | \to \infty$ , then 

$$
f (z) = z ^ {n} e ^ {g (z)} \prod_ {j} W _ {p} (z / \alpha_ {j})
$$

for som $\pmb { p }$ and n. What is the connection between m and $\pmb { p } ?$ 

Exercise 6. Suppose that $\alpha _ { j }$ are the zeros of som $f \in A ( U )$ and that $| \alpha _ { 1 } | \leq | \alpha _ { 2 } | \leq \cdot \cdot \cdot \leq 1$ . Show tha $\begin{array} { r } { \int _ { 0 } ^ { 1 } n ( r , f , 0 ) d r = \sum 1 - | \alpha _ { j } | . } \end{array}$ 

Exercise 7. Suppose tha $f \in H ^ { \infty }$ and $f ( 1 - 1 / n ) = 0$ or all $\pmb { n } \in \mathbb { Z } ^ { + }$ Show tha $\pmb { f } \equiv \mathbf { 0 }$ 

Exercise 8. Suppose that $0 < \lambda _ { 1 } \leq \lambda _ { 2 } \leq . . . < \infty$ Show that there is a bounded analytic function $\pmb { f } \not \equiv \pmb { 0 }$ in the right half-plane that vanishes at each $\lambda _ { j }$ j if and only i $\sum 1 / \lambda _ { j } < \infty$ 

Exercise 9. Suppose that $0 < \lambda _ { 1 } \leq \lambda _ { 2 } \leq . . . < \infty$ and that $\sum 1 / \lambda _ { k } =$ no. Show that the space of finite linear combinations of the functions $1 , x ^ { \lambda _ { 1 } } , x ^ { \lambda _ { 2 } } , \dots$ is dense in $C ( \{ 0 , 1 \} )$ ). Hint: Use the Hahn-Banach theorem and the preceding exercise. 

Exercise 10. Suppose that $\pmb { \alpha _ { j } }$ s a sequence in U. Show that the Blaschke product (2.4) converges (if and) only if $\alpha _ { j }$ satisfies the Blaschke condition. 

Exercise 11. Suppose that Sl is finitely connected, h is analytic, and u is a real solution to $\Delta u = \Delta \log | h |$ . Take one point $b _ { j }$ from each bounded component o $\pmb { \mathbb { P } } \setminus \pmb { \Omega }$ l. Show that there are real numbers $\alpha _ { j }$ with $| \alpha _ { j } | \le \pi$ and a function $\pmb { f } ( z )$ with the same zeros as $h ( z )$ such that 

$$
| f (z) | \leq e ^ {u (z)} \Pi_ {1} ^ {M} | z - b _ {j} | ^ {\alpha_ {j}}.
$$

Hint: Determine $\alpha _ { j }$ such that $u - \log | h | - \textstyle \sum { \alpha _ { j } } \log | z \cdots b _ { j } |$ as a well-defined harmonic conjugate modulo $2 \pi$ 

Exercise 12. Show that 

$$
T (r, f) \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | \log | f (r e ^ {i \theta}) | | d \theta + \mathcal {O} (1) \leq 2 T (r, f) + \mathcal {O} (1)
$$

when $r \nearrow R$ Hint: Use the fact that $\pmb { \mathscr { u } } = \log | f |$ is subharmonic, so that 

$$
- \infty <   \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (r _ {0} e ^ {i \theta}) \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u ^ {+} (r e ^ {i \theta}) d \theta - \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u ^ {-} (r e ^ {i \theta}) d \theta
$$

for $r _ { 0 } < r < R$ 

Exercise 13. Verify the claims in Example 3.2. 

Exercise 14. Show that if f is meromorphic in $D ( 0 , R )$ and $f ( 0 ) \not = a , b \in$ $\pmb { \mathbb { P } } _ { : }$ , then 

$$
m (r, f, a) + N (r, f, a) = m (r, f, b) + N (r, f, b), \quad r <   R.
$$

Exercise 15. Let $\pmb { f }$ e an entire function that attains each value at most m times. Show that $\pmb { f }$ must be a polynomial of degree at most m. 

Exercise 16. Define the potflogntial of $\pmb { \rho }$ as 

$$
p (w) = \int_ {\mathbf {P}} \log \frac {1}{\chi (w , a)} \rho (a) d \mu (a),
$$

and show that 

$$
m _ {\rho} (r, f) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} p (f (r e ^ {i \theta})) d \theta - p (f (0)).
$$

Exercise 17. Show that 

$$
T (r, f) = \int_ {\mathbf {P}} N (r, f, a) d \mu (a).
$$

Exercise 18. Suppose that $\pmb { f }$ s an entire function that attains two distinct values at most a finite number of times. Show that $\pmb { f }$ must be a polynomial. 

Exercise 19. Show that 

$$
r T ^ {\prime} (r, f) = \int_ {\mathbb {P}} n (r, f, a) d \mu (a) =: A (r, f).
$$

Derive the formula 

$$
T (r, f) = \int_ {0} ^ {r} A (t, f) \frac {d t}{t}.
$$

Note that $A ( r , f )$ is the area (counted with multiplicities) of the image of the set $\{ | z | \leq r \}$ under the mapping $z \mapsto f ( z )$ 

Exercise 20. Show that 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} | f (r e ^ {i \theta}) | d \theta - \log^ {+} | f (0) | = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} N (r, f, e ^ {i \theta}) d \theta
$$

if $\pmb { f }$ is analytic $D ( 0 , R )$ and $r < R$ 

## Notes

A thorough treatment of the relationships between zeros, growth, and Taylor coefficients of entire functions can be found in [B]. 

The value distribution theory was developed by Nevanlinna in the beginning of the 1920s. Proposition 3.5 is called the first fundamental (or main) theorem, and formula (3.9) is called the second fundamental (or main) theorem. The proof given here is due to Ahlfors. A thorough discussion of these matters, including the more general result for meromorphic functions and further references, can be found in [Hi]. 

Since we assume that f is analytic and not merely meromorphic, we easily get (3.8), which in turn simplifies the proof of (3.9). 

The converse of the result in Exercise 9 is also true; see, e.g., [Rul] for a proof. This characterization is called the Miintz-Szasz theorem. 

## Harmonic Functions and Fourier Series

## §1. Boundary Values of Harmonic Functions

If u is a function in $\pmb { U }$ , we le $u _ { r } ( e ^ { i \theta } ) = u ( r e ^ { i \theta } )$ fo $r < 1$ . Let 

$$
\| \phi \| _ {L ^ {p}} = \left(\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | \phi (e ^ {i t}) | ^ {p} d t\right) ^ {1 / p}
$$

be the LP-norm $_ { \pmb { T } }$ T ( $\pmb { p } < \infty )$ oo); and $1 \leq p \leq \infty$ < oo $h ^ { p }$ t hP deno space of harmonic functions in U such that 

$$
\| u \| _ {h ^ {p}} = \sup _ {r <   1} \| u _ {r} \| _ {L ^ {p}} <   \infty .
$$

Note that $r \mapsto \| u _ { r } \| _ { L ^ { p } }$ P is increasing sinc $| u | ^ { p }$ P is subharmonic, and therefore sup may be replaced by lim. One readily verifies that $h ^ { p }$ is a Banach space. 

Let $M ( T )$ be the space of complex measures $\pmb { \mu }$ on $_ { \pmb { T } }$ with norm 

$$
\| \mu \| = \frac {1}{2 \pi} \int_ {T} d | \mu |.
$$

It is convenient to identify measures (and functions) on $_ { \pmb { T } }$ with 2ir periodic measures (and functions) on $\mathbb { R } ,$ , so that, e.g., 

$$
\frac {1}{2 \pi} \int_ {T} f d \mu = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i t}) d \mu (t) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (t) d \mu (t),
$$

where the integration is to be performed over, $\mathbf { e . g . } , \ [ 0 , 2 \pi )$ ). For $\mu \in \mathcal { M } ( T )$ we define the Poisson integral of $\pmb { \mu }$ as 

$$
P \mu (r e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) d \mu (t), \quad r <   1;
$$

if $d \mu = f d t$ and $f \in C ( T )$ this definition is consistent with the previous one in Ch. 4. Note that $P \mu$ is harmonic in $\boldsymbol { \tau }$ To begin with, we shall generalize Proposition 1.4 in Ch. 4. 

1.1 Theorem. 

(a) If $f \in L ^ { p } ( T ) , 1 \leq p \leq \infty$ , then $P f \in h ^ { p }$ and $\| P f \| _ { h ^ { p } } = \| f \| _ { L ^ { p } }$ <sub>-</sub> If $1 \leq p < \infty .$ , then 

$$
\lim _ {r \nearrow 1} \| (P f) _ {r} - f \| _ {L ^ {p}} = 0.
$$

If $f \in L ^ { \infty } ( T )$ ), then $( P f ) _ { r } \to f$ tweak', i.e., 

$$
\int_ {T} (P f) _ {\tau} \phi \rightarrow \int_ {T} f \phi \quad \text { for   all } \phi \in L ^ {1} (T).
$$

(b) $I f \mu \in { \mathcal { M } } ( T )$ , then $P \mu \in h ^ { 1 } , \| P \mu \| _ { h ^ { 1 } } = \| \mu \|$ l, and $( P \mu ) _ { r } \to \mu$ weak', i.e., 

$$
\int (P \mu) _ {r} \phi \rightarrow \int \phi d \mu \quad \text { for   all } \phi \in C (T).
$$

(c) $I f \ f \in C ( T )$ , then $P f \in h ^ { \infty } \cap C ( { \overline { { U } } } )$ ), an $( P f ) _ { r } \to f$ uniformly. 

Proof. First notice that (c) follows from (the proof of) Proposition 1.4 in Ch. 4. To prove (b) notice that if $\mu \in \mathcal { M } ( T )$ , then 

$$
| P \mu (r e ^ {i \theta}) | \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) d | \mu | (t);
$$

and if we integrate this inequality and use Fubini's theorem, we get that $\| P \mu \| _ { h ^ { 1 } } \leq \| \mu \|$ i. Then take $\phi \in C ( T )$ . By Fubini's theorem, 

$$
\begin{array}{r l} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} (P \mu) _ {r} (e ^ {i \theta}) \phi (e ^ {i \theta}) d \theta & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) d \mu (t) \phi (e ^ {i \theta}) d \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} (P \phi) _ {r} (e ^ {i t}) d \mu (t); \end{array}
$$

but since $( P \phi ) _ { r }  \phi$ uniformly according to (c), the right-hand side tends to $\int _ { 0 } ^ { 2 \pi } \phi d \dot { \mu } / 2 \dot { \pi }$ . Finally (cf. Exercise 4),) 

$$
\begin{array}{r l} \| \mu \| = & \sup _ {| \phi | \leq 1} \left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \phi d \mu \right| = \sup _ {| \phi | \leq 1} \lim _ {r} \left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \phi (P \mu) _ {r} \right| \\ & \leq \lim _ {r} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | (P \mu) _ {r} | = \| P \mu \| _ {h ^ {1}}, \end{array}
$$

and thus (b) is proved. For (a), notice that (Jensen's inequality) 

$$
\left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) f (e ^ {i t}) d t \right| ^ {p} \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (t) \left| f (e ^ {i (\theta - t)}) \right| ^ {p} d t,
$$

for $1 \leq p < \infty$ Integrating this inequality we get I $\| P f \| _ { h ^ { p } } \leq \| f \| _ { L ^ { p } }$ Take $\epsilon > 0$ and $\phi \in C ( T )$ such that $\| f - \phi \| _ { L ^ { p } } < \epsilon$ . Then 

$$
\begin{array}{r l} & {\| (P f) _ {r} - f \| _ {L ^ {p}} \leq \| (P (f - \phi)) _ {r} \| _ {L ^ {p}} + \| (P \phi) _ {r} - \phi \| _ {L ^ {p}}} \\ & {\quad + \| \phi - f \| _ {L ^ {p}} \leq \| f - \phi \| _ {L ^ {p}} + \| (P \phi) _ {r} - \phi \| _ {L ^ {\infty}} + \| f - \phi \| _ {L ^ {p}} <   3 \epsilon} \end{array}
$$

if $\pmb { r }$ is near 1 because of (c), and henc $( P f ) _ { r } \to f$ in $L ^ { p } ( T )$ ; in particular, $\| P f \| _ { h ^ { p } } = \operatorname* { l i m } _ { r } \| ( P f ) _ { r } \| _ { L ^ { p } } = \| f \| _ { L ^ { p } }$ II LP The c $p = \infty$ o is proved analogously to (b). C3 

We now consider the converse of Theorem 1.1. 

1.2 Theorem. If u $u \in h ^ { p } , 1 < p \leq \infty$ there is a unique $f \in L ^ { p } ( T )$ such that ${ \boldsymbol { \mathscr { u } } } = P f$ If $u \in h ^ { 1 }$ there is a unique $\mu \in \mathcal { M } ( T )$ such tha $\pmb { \mathscr { u } } = \pmb { P } \pmb { \mu }$ 

Thus, we have a one-to-one correspondence (in fact, an isometric isomorphism) between $h ^ { p }$ p an $L ^ { p } ( T )$ ) fo $\pmb { p } > 1$ 1 and betwee $h ^ { 1 }$ h' an $M ( T )$ ). In one direction the correspondence is given by the Poisson integra $\mu \mapsto P \mu$ , and in the other direction by $u \mapsto \operatorname* { l i m } _ { r } u _ { r }$ in the sense described in Theorem 1.1. 

Note that Theorem 1.2 differs from Theorem 1.1 in the sense that it is an existence theorem; it states that an object with certain properties exists. The key is the Banach-Alaoglu theorem, a proof of which is outlined i Exercise 5. 

1.3 The Banach-Alaoglu Theorem. If B is a separable Banach space, $\{ \Lambda _ { \alpha } \} \subset B ^ { * }$ , and $\| \pmb { \Lambda _ { \alpha } } \| \leq M$ , then there is a subsequence $\Lambda _ { \alpha _ { j } }$ and $\Lambda \in B ^ { \ast }$ such that $\Lambda _ { \alpha , \ l } u  \Lambda \iota$ u for al $\pmb { \mathscr { u } } \in \pmb { \mathscr { B } }$ , i.e., $\Lambda _ { \alpha _ { 3 } }  \Lambda$ weak'. 

1.4 Example. In general, $\left\| \mathbf { A } \right\| \leq \mathrm { l i m i n f }$ $\| \pmb { \Lambda } _ { j } \|$ if $\Lambda _ { j } \to \Lambda$ weak' (Exercise 4) and strict inequality can occur. Take, e.g. $B = L ^ { 1 } ( T )$ and let $\Lambda _ { n } = { \mathrm e } ^ { i n \theta }$ Then, according to the Riemann-Lebesgue lemma (see next section), $\Lambda _ { n } f = 0$ for al $f \in L ^ { 1 } ( T )$ , although $\| \Lambda _ { n } \| _ { L ^ { \infty } } = 1$ 

Proof of Theorem 1.2. Suppose that $\pmb { p } > 1$ nd $u \in h ^ { p }$ Then $\{ u _ { r } \}$ is a bounded family of elements in $L ^ { p } ( T )$ and therefore there is a subsequence ${ \boldsymbol { \mathscr { u } } } _ { \mathcal { r } _ { j } }$ (such tha $r _ { j } \ \nearrow \ 1 )$ and $f \in L ^ { p } ( T )$ such that $\textstyle \int u _ { r _ { j } } \phi \to \int f \phi$ or all $\phi \dot { \in } L ^ { q } ( T )$ ). We have to verify that u is the Poisson integral of f. Note that $z \mapsto u ( r _ { j } z )$ harmonic in a neighborhood of $\overline { { \pmb { U } } }$ and therefore 

$$
u (r r _ {j} e ^ {i \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) u _ {r _ {j}} (e ^ {i t}) d t.
$$

For fixed $\tau < 1$ and $\theta , t \mapsto P _ { r } ( \theta - ^ { \cdot } t )$ is continuous, in particular, in $L ^ { \boldsymbol { \mathsf { q } } } ( T )$ and therefore we get that 

$$
u (r e ^ {i t}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) f (e ^ {i t}) d t,
$$

$\mathbf { i . e . , \ } u \ = \ P f$ . From Theorem 1.1 it now follows tha ${ \pmb u } _ { r } = ( P f ) _ { r }  { \pmb f }$ and so f is unique; therefore, the proof is complete fo $\pmb { p } > 1$ . Notice that $L ^ { 1 } ( T ) \subset { \mathcal { M } } ( T )$ , which is the dual of $C ( T ) ;$ therefore, i $u \in \mathcal { h } ^ { 1 }$ ', then the Banach-Alaoglu theorem provides $\mu \in \mathcal { M } ( T )$ ) such tha $\textstyle \int u _ { r _ { j } } \phi \to \int \phi d \mu$ for all $\phi \in C ( T )$ ). Then the proof is concluded analogously to the case ${ \pmb p } > { \pmb 1 }$ 0 

If we combine Theorem 1.1 with the observations about the Green potential $\mathcal { G } \mu$ in Remark 2.14 in Ch. 4, we get the following decomposition of a subharmonic function u. The special case when $\pmb { u } = \log | f |$ for some analytic function f will be fundamental in subsequent chapters. 

1.5 Theorem (The Riesz Decomposition). Let u be a subharmonic function such that 

$$
\sup _ {r <   1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u ^ {+} (r e ^ {i \theta}) d \theta <   \infty .
$$

Then 

$$
\int_ {U} (1 - | \zeta |) \Delta u <   \infty ,
$$

and there is a unique measure $\pmb { \mu }$ on $_ { \pmb { T } }$ such that 

$$
u (z) = \mathcal {G} (\Delta u) (z) + P \mu (z), \quad z \in U.
$$

Moreover, $u _ { r } \to \mu$ weak' and $u _ { r } \to \mu$ e i $L ^ { 1 } ( T )$ if $\pmb { \mu }$ is absolutely continuous. 

Proof. According to Corollary 2.16 and Remark 2.14 about the Green potential, $\pmb { \mathcal { G } } ( \Delta \pmb { u } )$ is subharmonic and its Laplacian is equal to $\pmb { \Delta } \pmb { u } .$ It follows (see Exercise 31) tha $\pmb { u } - \pmb { \mathcal { G } } ( \Delta \pmb { u } )$ is harmonic in $\boldsymbol { \tau } .$ . In view of Exercise 22 in Ch. 4, it is in fact in $\hbar ^ { 1 }$ , and by Theorem 1.2 it is therefore the Poisson integral of a measure $\pmb { \mu }$ on $_ { \pmb { T } }$ 0 

We now are going to study pointwise convergence of the Poisson integral. To this end we first recall the Lebesgue-Radon-Nikodym decomposition of a measure into an absolutely continuous and a singular part, 

$$
\mu = \mu_ {s} + \mu_ {a},
$$

i.e., where $\pmb { \mu _ { s } }$ , is concentrated on a null set (with respect to dB) and $\mu _ { \alpha } = f d \theta$ for som $f \in L ^ { 1 } ( T )$ ). If 

$$
L _ {t} (s) = \frac {1}{2 t} \chi_ {- t} ^ {t} (s) = \left\{ \begin{array}{c c} 1 / 2 t, & | s | <   t \\ 0, & | s | > t, \end{array} \right.
$$

then 

$$
\int L _ {t} (\theta - s) d \mu (s) = \frac {1}{2 t} \int_ {\theta - t} ^ {\theta + t} d \mu (s) \rightarrow f (e ^ {i \theta}) \text {   for   a.e.   } \theta \text {   when   } t \searrow 0,\tag{1.1}
$$

i.e., the mean values over small intervals around e'8 tend t $e ^ { \mathrm { i } \theta }$ $f ( e ^ { i \theta } )$ <sup>for</sup> a.e. $\pmb \theta$ when the lengths tend to zero. If $d \mu = f d \theta$ and $f \in C ( T )$ , this is trivial and can be rephrased a ${ \pmb { L } } _ { t } ( { \pmb { s } } )  { \pmb { \delta } }$ 6 weak' as measures wh $t \searrow 0$ . We now will consider instead the mean values $\begin{array} { r } { ( 1 / 2 \pi ) \int _ { 0 } ^ { 2 \pi } P _ { r } ( s - \theta ) d \mu ( s ) } \end{array}$ of $\pmb { \mu }$ whe $r \nearrow 1$ . Also $P _ { r } ( t ) / 2 \pi \to \delta$ weak' as measures wh $r \nearrow 1$ . One can think of $P _ { r } ( t )$ as regularized characteristic functions. Figure 1 below show $P _ { r } ( t )$ ) fo $r = 1 / 2 , r = 3 / 4$ , and $r = 7 / 8$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/996f518b-299e-42c2-916a-4def294adc64/2ba223d6c3874a0eb31898f707221d1d9e0f615548b879cdb6597dc7234c3892.jpg)


One may guess that the analogue of (1.1) holds for $\scriptstyle { P _ { r } / 2 \pi }$ 

1.6 Theorem. $I f \mu = \mu _ { s } + f d \theta$ then 

$$
(P \mu) _ {r} \rightarrow f \text {   for   a.e.   } \theta \text {   when   } r \nearrow 1.\tag{1.2}
$$

In particular, 

$$
(P f) _ {r} \rightarrow f \text {   for   a.e.   } \theta \text {   when   } r \nearrow 1 \text {   if   } f \in L ^ {p} (T), \quad 1 \leq p \leq \infty .
$$

Thus, any $u \in \mathcal { h } ^ { 1 }$ has radial boundary value $\pmb { u } ^ { * }$ a.e.; and if $\textstyle { \pmb { \mathscr { u } } } = P { \pmb { \mu } }$ then $\pmb { u } ^ { * }$ is equal to the absolutely continuous part of / $\pmb { \mu }$ 4 

Proof. We first recall that the standard proof of (1.1) depends on only two facts: that (1.1) holds for continuous f and that one has the weak type (1,1)-estimate, 

$$
| \{M \mu > \alpha \} | \leq \frac {C}{\alpha} \| \mu \|,\tag{1.3}
$$

of the Hardy-Littlewood maximal function 

$$
M \mu (\theta) = \sup _ {t > 0} \int L _ {t} (\theta - s) d | \mu | (s).
$$

Since we know (1.2) for continuous functions, we just have to show the analogue $( 1 . 3 ) '$ of (1.3), where $M \mu$ is replaced by the new maximal function 

$$
\tilde {M} \mu (\theta) = \sup _ {r <   1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - s) d | \mu | (s).
$$

We shall reduce (1.3)' to (1.3), and we begin with representing $P _ { r } ( s ) / 2 \pi$ as a superposition of the functions $\scriptstyle { L _ { t } ( s ) }$ 

$$
\frac {1}{2 \pi} P _ {r} (s) = P _ {r} (\pi) L _ {\pi} (s) + \frac {1}{2 \pi} \int_ {0} ^ {\pi} - P _ {r} ^ {\prime} (t) 2 t L _ {t} (s) d t.\tag{1.4}
$$

In fact, $\begin{array} { r } { \int _ { 0 } ^ { \pi } - P _ { r } ^ { \prime } ( t ) 2 t L _ { t } ( s ) d t / 2 \pi = \int _ { | s | } ^ { \pi } - P _ { r } ^ { \prime } ( t ) d t / 2 \pi ; } \end{array}$ an integration by parts then gives (1.4). By (1.4) we get 

$$
\begin{array}{l} \tilde {M} \mu (\theta) = \\ \sup _ {r <   1} \left[ P _ {r} (\pi) \int L _ {\pi} (s - \theta) d | \mu | (s) + \frac {1}{2 \pi} \int_ {0} ^ {\pi} - P _ {t} ^ {\prime} (t) 2 t \int L _ {t} (s - \theta) d | \mu | (s) d t \right] \\ \leq \sup _ {r <   1} M \mu (\theta) \left[ P _ {r} (\pi) + \frac {1}{2 \pi} \int_ {0} ^ {\pi} - P _ {r} ^ {\prime} (t) 2 t d t \right] = M \mu (\theta), \end{array}
$$

from which (1.3)' follows, and hence also Theorem 1.6. 

Recall that for each real harmonic u in U there is a unique analytic function Gu such that $\pmb { u } = \pmb { \mathrm { R e } } G \pmb { u }$ and Gu is real at the origin. 

1.7 Theorem. Suppose tha $1 < p < \infty$ . If $\textbf { \em u } \in \textbf { \em h } ^ { p }$ is real, then its harmonic conjugate $\pmb { \nu } = \mathbf { I m } G \pmb { u }$ (which vanishes at the origin) also belongs to $h ^ { p }$ and $\| v \| _ { h ^ { p } } \leq A _ { p } \| u \| _ { h ^ { p } }$ p, wher $A _ { p }$ P depends only on p. 

A conformal mapping of U onto the strip $\{ | \mathbf { R e } w | < 1 \}$ shows that the theorem is not true for $\pmb { p } = \infty$ and hence (Exercise 8) not true for $\pmb { p } = 1$ either. 

A finite sum $\sum a _ { n } e ^ { i n \theta }$ a trigonometric polynomial. Any real trigonometric polynomial is the restriction to T of the real part of an ana- $_ { \pmb { T } }$ lytic polynomia $g ( z ) = \alpha ( z ) + i \beta ( z )$ with $\beta ( 0 ) = 0$ . The theorem implies in particular that 1I $\| \beta \| _ { L ^ { p } } \leq A _ { p } \{ | \alpha | \} _ { L ^ { p } }$ 

If $1 < p < \infty$ , then 

$$
G u (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {e ^ {i t} + z}{e ^ {i t} - z} u ^ {*} (e ^ {i t}) d t, \quad | z | <   1,
$$

since the integral is analytic, real at the origin, and its real part equals $\textbf { \em u } = P \pmb { u } ^ { * }$ If we try to estimate the boundary values of Gu by letting $\pmb { G } \pmb { u }$ $z = e ^ { i \theta }$ formally, we ge $e ^ { i t } \mathrm { ~ - ~ } e ^ { i \theta } = \mathcal { O } ( | t - \theta | )$ in the denominator, and therefore that integral does not exist in the usual sense; it is a so-called singular integral. There is a theory for such integrals which can be used to deduce Theorem 1.7, but here we supply a more elementary proof. 

Proof. First suppose that $1 < p \leq 2 , f = u + i v$ s analytic, ${ \pmb v } ( 0 ) = { \bf 0 }$ and $\boldsymbol { \mathscr { u } } > 0$ . Since $2 \partial u / \partial z = f ^ { \prime }$ a simple computation gives that 

$$
\Delta u ^ {p} = p (p - 1) \left| f ^ {\prime} \right| ^ {2} u ^ {p - 2}
$$

and 

$$
\Delta | f | ^ {p} = p ^ {2} \left| f ^ {\prime} \right| ^ {2} | f | ^ {p - 2};
$$

therefore, 

$$
\Delta | f | ^ {p} \leq \frac {p}{p - 1} \Delta u ^ {p}\tag{1.5}
$$

(keep in mind that $1 < p \leq 2 )$ . Notice that Green's formula (see A in the preliminaries) gives that 

$$
r \int_ {0} ^ {2 \pi} \frac {\partial \phi}{\partial r} d \theta = \int_ {| \zeta | <   r} \Delta \phi d \lambda .
$$

From (1.5) we then get 

$$
\frac {d}{d r} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {p} d \theta \leq \frac {p}{p - 1} \frac {d}{d r} \int_ {0} ^ {2 \pi} | u (r e ^ {i \theta}) | ^ {p} d \theta ;
$$

but ${ \pmb v } ( { \bf 0 } ) = { \bf 0 }$ , and thus 

$$
\int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {p} d \theta \leq \frac {p}{p - 1} \int_ {0} ^ {2 \pi} | u (r e ^ {i \theta}) | ^ {p} d \theta
$$

for $\pmb { r } = \mathbf { 0 }$ and hence for any $r \textless 1$ Thus I $\| G u \| _ { h ^ { p } } \leq C _ { p } \| u \| _ { h ^ { p } }$ i $0 \leq u \in$ $h ^ { p }$ , since (by the maximum principle) a nonnegative harmonic function is strictly positive unless it is identically 0. I $u \in h ^ { p }$ P, the $\pmb { u } ^ { * }$ is in $L ^ { p } ( T )$ and hence so ar $u ^ { * + }$ + an $u ^ { \star - }$ -. No $u = P u ^ { * + } - P u ^ { * - }$ where both terms are nonnegative and i $h ^ { p }$ P. Moreove $G u = G P u ^ { * + } - G P u ^ { * - }$ and therefore we get that 

$$
\| G u \| _ {h ^ {p}} \leq C _ {p} \| P u ^ {* +} \| _ {h ^ {p}} + C _ {p} \| P u ^ {* -} \| _ {h ^ {p}} \leq 2 C _ {p} \| u ^ {*} | _ {L ^ {p}} = 2 C _ {p} \| u \| _ {h ^ {p}}.
$$

This proves the theorem fo $1 < p \leq 2$ with $A _ { p } = 2 C _ { p } = 2 p / ( p - 1 )$ 

Now suppose tha $2 \leq p < \infty$ and le $p ^ { - 1 } + q ^ { - 1 } = 1$ . Take an arbitrary real trigonometric polynomi $\begin{array} { r } { \alpha = \mathbb { R } \mathbf { e } g , } \end{array}$ , where Im ${ \pmb g } = \beta$ and $\beta ( 0 ) \simeq 0$ For such $g , \ \beta u _ { r } + \alpha v _ { r } \ = \ \operatorname { I m } g f _ { r }$ is harmonic and vanishes at the origin, and therefore $\begin{array} { r } { \int u ( r e ^ { i \theta } ) \beta ( { \mathrm e } ^ { i \theta } ) d \theta = - \int v ( r e ^ { i \theta } ) \alpha ( e ^ { i \theta } ) d \theta } \end{array}$ . Thus, Holder's inequality gives 

$$
\left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} v _ {r} \alpha d \theta \right| = \left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u _ {r} \beta d \theta \right| \leq \| u _ {r} \| _ {L ^ {p}} \| \beta \| _ {L ^ {q}} \leq A _ {q} \| u _ {r} \| _ {L ^ {p}} \| \alpha \| _ {L ^ {q}},
$$

where we have applied the theorem to a and $\beta .$ . The (real) trigonometric polynomials a are dense in (real) $L ^ { \pmb { \mathscr { q } } } ( \pmb { T } )$ (see below), and thus it follows that I $\| v _ { r } \| _ { L ^ { p } } \leq A _ { q } \| u _ { r } \| _ { L ^ { p } }$ and so $\| v \| _ { h ^ { p } } \leq A _ { q } \| u \| _ { h ^ { p } }$ 0 

By virtue of Theorems 1.1, 1.2, and 1.7 we can define a bounded operator, the Hilbert transform, 

$$
H \colon L ^ {p} (T) \to L ^ {p} (T), \quad 1 <   p <   \infty ,
$$

in the following way: For a real $\phi$ in $L ^ { p } ( T )$ we let $H \phi$ be the boundary values of the unique harmonic conjugate to $P \phi$ that vanishes at the origin. The operator so defined is certainly real linear, and it then is extended to complex-valued functions by linearity. 

## §2. Fourier Series

For $\mu \in \mathcal { M } ( T )$ we define the Fourier coefficients 

$$
\mathcal {F} \mu (n) = \hat {\mu} (n) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} e ^ {- i n t} d \mu (t), \quad n \in \mathbb {Z}.
$$

Note that $| { \hat { \mu } } ( n ) | \leq \| \mu \|$ I, and so we have a bounded operator 

$$
\mathcal {F} \colon \mathcal {M} \to l ^ {\infty} (\mathbb {Z}).
$$

Moreover, 

$$
\mathcal {F} (\bar {\mu}) (n) = \overline {{{\mathcal {F} \mu (- n)}}}.\tag{2.1}
$$

For an integrable function on $_ { \pmb { T } }$ 

$$
\mathcal {F} f (n) = \hat {f} (n) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} e ^ {- i n t} f (e ^ {i t}) d t;
$$

and if f is in $C ^ { 1 } ( T )$ , then 

$$
\mathcal {F} \left(\frac {d f}{d \theta}\right) (n) = i n \mathcal {F} f (n).\tag{2.2}
$$

An easy computation reveals that 

$$
P \mu (r e ^ {i \theta}) = \sum_ {- \infty} ^ {\infty} r ^ {| n |} \hat {\mu} (n) e ^ {i n \theta} = \sum_ {1} ^ {\infty} \hat {\mu} (n) z ^ {n} + \hat {\mu} (0) + \sum_ {1} ^ {\infty} \bar {z} ^ {n} \hat {\mu} (- n).\tag{2.3}
$$

Thus, $P \mu$ and hence /p are completely determined by the Fourier coefficients $\hat { \mu } ( n )$ , and $P \mu$ is analytic in U if and only if $\hat { \mu } ( n ) = 0$ for all $\textstyle n < 0$ 

To each measur $\mu \in \mathcal { M } ( T )$ we associate the trigonometric polynomials 

$$
\mathcal {F} _ {N} \mu (e ^ {i \theta}) = \sum_ {- N} ^ {N} \hat {\mu} (n) e ^ {i n \theta}.
$$

In view of (2.3), it is natural to ask whethe $\mathcal { F } _ { N } \mu$ tends to $\pmb { \mu }$ in any reasonable sense whe $N \to \infty$ o. It follows from (2.2) tha $\mathcal { F } f ( n ) = \mathcal { O } ( 1 / | n | ^ { 2 } )$ when $| n |  \infty$ if $f \in C ^ { 2 } ( T )$ and hence the series in (2.3) converges uniformly even fo $\tau = 1$ , i.e., $\mathcal { F } _ { N } f \to f$ uniformly. In fact, it is enough that $f \in C ^ { 1 } ( T )$ see Exercise 13. Since $C ^ { 2 } ( T )$ is dense in $L ^ { p } ( T )$ (use, e.g., Theorem 1.1), it follows that the space of trigonometric polynomials is dense in $L ^ { p } ( T )$ ). In particular, this implies that $\{ e ^ { i n \theta } \}$ is a complete ON-system in $L ^ { 2 } ( T )$ , and therefore we have Parseval's equality 

$$
(f, g) = \sum_ {- \infty} ^ {\infty} \hat {f} (n) \overline {{\hat {g} (n)}},\tag{2.4}
$$

where 

$$
(f, g) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i t}) \overline {{g (e ^ {i t})}} d t,\tag{2.5}
$$

and hence the isometric isomorphism 

$$
\mathcal {F} \colon L ^ {2} (T) \simeq l ^ {2} (\mathbb {Z}).
$$

Moreover $\| \mathcal { F } _ { N } f - f \| _ { L ^ { 2 } } \to 0$ 0 wh $N \to \infty$ o. It is also true that $\parallel \mathcal { F } _ { N } f -$ $f \| _ { L ^ { p } } \to 0$ 0 f $f \in L ^ { p } ( T ) \mathrm { ~ i f ~ } 1 < p < \infty ;$ see Exercise 21. In Exercise 40 in Ch. 1 we saw that 

$$
\mathcal {F} \colon L ^ {p} (T) \to \ell^ {q} (\mathbb {Z}), \quad 1 <   p <   2
$$

(the Hausdorff-Young inequality). Furthermore, we have the Riemann-Lebesgue lemma, which states that 

$$
\mathcal {F} \colon L ^ {1} (T) \to c _ {0} (\mathbb {Z}),
$$

where $c _ { 0 } ( \mathbb { Z } )$ ) is the space of sequence $\mathbf { c } _ { \pmb { n } }$ . such that $c _ { n } \ \to \ 0$ when $| n | $ oo. This follows quite immediately from the fact that the trigonometric polynomials are dense in $L ^ { 1 } ( T )$ ). It is easily verified that 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} (\mathcal {F} _ {N} \mu) \bar {\phi} d \theta = \sum_ {- N} ^ {N} \hat {\mu} (n) \overline {{\hat {\phi} (n)}} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \overline {{\mathcal {F} _ {N} \phi}} d \mu (\theta)\tag{2.6}
$$

for $\mu \in \mathcal { M } ( T )$ from which it follows that . $\mathcal { F } _ { N } \mu \to \mu$ t least in the weak sense that 

$$
\int_ {0} ^ {2 \pi} \phi \mathcal {F} _ {N} \mu \rightarrow \int_ {0} ^ {2 \pi} \phi d \mu , \quad \phi \in C ^ {2} (T).
$$

If $\phi \in C ^ { \infty } ( T )$ , then, by (2.2), $\mathcal { F } \phi ( n ) = \mathcal { O } ( | n | ^ { - M } )$ or all M when $| n |  \infty$ and therefore (2.3) converges uniformly even after an arbitrary number of differentiations. Therefore $P \phi \in C ^ { \infty } ( \overline { { U } } )$ ), and in particular $\mathcal { F } _ { N } \phi \to \phi$ in $C ^ { \infty } ( T )$ (i.e., uniformly with all its derivatives). 

2.1 Remark. Let ${ \mathcal { P } } ( \mathbb { Z } )$ e the space of sequence $\mathbf { c } _ { n }$ that are $\mathcal { O } ( | n | ^ { M } )$ for some M whe $| n | $ + oo. For any distributio $f \in { \mathcal { D } } ^ { \prime } ( T )$ ), let ${ \mathcal { F } } f ( n ) =$ $f ( e ^ { - i n \cdot } )$ . As $_ { \pmb { T } }$ s compact, f has finite order, so $\mathcal { F } f ( n ) = \mathcal { O } ( | n | ^ { M } )$ for some M. Therefore, 

$$
\mathcal {F} \colon \mathcal {D} ^ {\prime} (T) \to \mathcal {P} (\mathbb {Z}).\tag{2.7}
$$

Since (2.6) extends to distribution $f ,$ , it follows tha $\mathcal { F } _ { N } f \to f$ in ${ \mathcal { D } } ( T )$ Conversely, one easily sees that i $c _ { n }$ , is any sequence i ${ \mathcal { P } } ( \mathbb { Z } )$ , then the corresponding Fourier series converges in ${ \mathcal { D } } ( T )$ ), and therefore (2.7) is actually an isomorphism. 

Let us express the Hilbert transform in terms of the Fourier coefficients. Let u be a real function i $L ^ { 2 } ( T )$ ), and le $\textit { \textbf { v } } = \textit { \textbf { H u } }$ As the harmonic extension o $^ { \pmb { v } }$ vanishes at the origin, ${ \hat { v } } ( { \bf 0 } ) \ = \ { \bf 0 } .$ Furthermore, as (the harmonic extension o $u + i v$ v is analyti $\hat { u } ( n ) + i \hat { \upsilon } ( n ) = 0$ fo $\smash { \pmb { n } < 0 }$ . In view of (2.1), we then must have that 

$$
\widehat {H u} (n) = \left\{ \begin{array}{c l} - i \hat {u} (n), & n > 0 \\ 0, & n = 0 \\ i \hat {u} (n), & n <   0. \end{array} \right.\tag{2.8}
$$

Notice that (2.8) and Parseval's equality (2.4) imply a very simple proof of Theorem 1.7 fo $\pmb { p } = 2$ and that the best constant $\pmb { A } _ { 2 }$ is 1. From (2.8) and (2.4) it also follows that 

$$
H H f = - f + \hat {f} (0) \quad \text { and } \quad H ^ {*} = - H,\tag{2.9}
$$

i.e., $( H f , g ) = - ( f , H g )$ or all $f , g \in L ^ { 2 } ( T )$ 

We now introduce the space $H ^ { p } = h ^ { p } \cap A ( U ) , 1 \leq p \leq \infty$ which are close $( \mathbf { w h y ? } )$ subspaces o $h ^ { p }$ , and we first consider the case ${ \pmb p } > 1$ 

2.2 Theorem. Suppose that $1 < p \leq \infty$ . If $f \in H ^ { p }$ , then 

$$
f ^ {*} (\mathrm{e} ^ {i \theta}) = \lim _ {r \nearrow 1} f (r \mathrm{e} ^ {i \theta})
$$

exists for a.e. 9 $f ^ { * } \in L ^ { p } ( T )$ 

$$
f (z) = \left(P f ^ {*}\right) (z) = \frac {1}{2 \pi i} \int_ {T} \frac {f ^ {*} (\zeta) d \zeta}{\zeta - z},\tag{2.10}
$$

$\| f \| _ { H ^ { p } } = \| f ^ { * } \| _ { L ^ { p } }$ P and f $\pmb { p } < \infty$ o al $\| f _ { r } - f ^ { * } \| _ { L ^ { p } } \to 0$ 0 wh $r \nearrow 1$ . A function in $L ^ { p } ( T )$ is $f ^ { \ast }$ for som $f \in H ^ { p }$ if and only if its negative Fourier coefficients vanish. 

Proof. Everything but (2.10) is already proved. If $\pmb { r } < 1$ , then 

$$
f (r z) = \frac {1}{2 \pi i} \int_ {T} \frac {f (r \zeta) d \zeta}{\zeta - z};
$$

and since $f _ { r } \to f ^ { * }$ n $L ^ { 1 } ( T )$ (2.10) follows. 

Thus, for $p > 1 , H ^ { p }$ may be identified with the closed subspace $\{ \pmb { u } ~ \in$ ${ \cal L } ^ { p } ( T ) ; \hat { u } ( n ) = 0 , n < 0 \}$ of ${ \pmb { L } } ^ { p } ( { \pmb { T } } )$ . In particular, 

$$
H ^ {2} \simeq l ^ {2} (\mathbb {N}) = \left\{a \in l ^ {2} (\mathbb {Z}); a _ {n} = 0 \text {   for   } n <   0 \right\},
$$

and therefore we have the orthogonal projection 

$$
S \colon L ^ {2} (T) \to H ^ {2},
$$

referred to as the Szego projection. We claim that 

$$
\widehat {S f} (n) = \left\{ \begin{array}{c l} \widehat {f} (n), & n \geq 0 \\ 0, & n <   0. \end{array} \right.\tag{2.11}
$$

In fact, since $_ { s f }$ is analytic (in the sequel we identify $_ { s f }$ with its Poisson integral) for any f and $f - S f$ s orthogonal to the analytic functions with respect to the inner product (2.5), (2.11) follows from Parseval's equality. Now 

$$
\begin{array}{r l} S f (z) & = \sum_ {0} ^ {\infty} \hat {f} (n) z ^ {n} = \sum_ {0} ^ {\infty} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i t}) e ^ {- i n t} z ^ {n} d t \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f (e ^ {i t}) d t}{1 - e ^ {- i t} z} = \frac {1}{2 \pi i} \int_ {T} \frac {f (\zeta) d \zeta}{\zeta - z}, \end{array}
$$

and therefore the (harmonic extension of) the Szegb projection is given by the Cauchy integral. However, the Cauchy integral makes sense for any $f \in L ^ { p } ( T ) , p \geq 1$ 

2.3 Theorem. Suppose that $1 < p < \infty$ . Then 

(a) the Szego projection extends to a bounded mapping 

$$
S \colon L ^ {p} (T) \to H ^ {p}.
$$

(b) any bounded functional on $H ^ { p }$ is represented by a unique element h in $\pmb { H ^ { q } }$ via the pairing (2.5), and the functional norm is equivalent to the $H ^ { q }$ norm of h. 

Part (b) can be rephrased a $( H ^ { p } ) ^ { * } = H ^ { q }$ 

Proof. From (2.8) and (2.11) we get the relation 

$$
S u = \frac {1}{2} (u + i H u + P u (0)), \quad u \in L ^ {2} (T).\tag{2.12}
$$

Since $\pmb { H }$ is bounded o ${ \pmb { L } } ^ { { \pmb { p } } } ( { \pmb { T } } )$ ), so is $s ,$ , and hence the first statement is confirmed. 

Any bounded functional A on $H ^ { p }$ extends by the Hahn-Banach theorem to a functional on $D ^ { \pmb { p } } ( \pmb { T } )$ with the same norm, and it therefore is represented by a $\phi \in L ^ { q } ( T )$ with $\| \phi \| _ { L ^ { q } } = \| \Lambda \|$ AII. In particula $\Lambda f = ( f , \phi )$ for $f \in H ^ { p }$ but then als $\Lambda f = ( f , S \phi )$ ) for a $f \in H ^ { p }$ P, sin $s f = f$ f an $S ^ { \bullet } = s$ Thus, $g = { \cal S } \phi \in { \cal H } ^ { q }$ represents A. Then clearly $\| \mathbf { A } \| \leq \| \pmb { g } \| _ { H ^ { q } }$ Q, and by the boundedness of S, 1 $\| g \| _ { H ^ { q } } \leq C \| \phi \| _ { L ^ { q } } = C \| \Lambda \|$ for some constan $^ { c }$ that only depends on $\pmb q .$ 0 

Let us now take a look at the space H'. From Theorems 1.2 and 1.1 $H ^ { 1 }$ we know that i $f \in H ^ { 1 } \subset h ^ { 1 }$ , then $f ^ { * } ( e ^ { i \theta } )$ exists for a.e $\pmb \theta$ 0 an $f = P \mu$ wher $\mu = \mu _ { s } + f ^ { * } d \theta$ . Since $\pmb { f }$ is analytic, we also know that $\hat { \mu } ( n ) = 0$ for $\pmb { n } < 0$ . The crucial fact is that then u. is in fact absolutely continuous and $\pmb { \mu }$ thus equal to $f ^ { \star } d \theta$ 

2.4 The F. & M. Riesz Theorem. $I f \mu \in { \mathcal { M } } ( T )$ nd $\hat { \mu } ( n ) = 0$ for $\pmb { n } < \mathbf { 0 }$ then $\pmb { \mu }$ is absolutely continuous, i.e. $\mu = g d \theta$ for some $g \in L ^ { 1 } ( T )$ 

By an obvious argument we then have the following extension of Theorem 2.2. 

2.5 Theorem. If $f \in H ^ { 1 }$ then $\begin{array} { r } { f ^ { * } ( e ^ { i \theta } ) = \operatorname* { l i m } _ { r \nearrow 1 } f ( r e ^ { i \theta } ) } \end{array}$ xists for a.e. $\pmb \theta _ { \mathrm { ; } }$ $f ^ { * } \in L ^ { 1 } ( T )$ 

$$
f (z) = \left(P f ^ {*}\right) (z) = \frac {1}{2 \pi i} \int_ {T} \frac {f ^ {*} (\zeta) d \zeta}{\zeta - z},
$$

$\| f \| _ { H ^ { 1 } } = \| f ^ { * } \| _ { L ^ { 1 } }$ and $\| f _ { r } - f ^ { * } \| _ { L ^ { 1 } } \to 0$ when $r \nearrow 1$ A function in $L ^ { 1 } ( T )$ is $f ^ { \ast }$ or some $f \in H ^ { 1 }$ f and only if its negative Fourier coefficients vanish. 

On the other hand, the F. & M. Riesz theorem follows immediately from Theorem 2.5. To prove the latter, we must use that $\pmb { f }$ is analytic and not merely harmonic. In the next paragraph we shall see that an $f \in H ^ { 1 }$ can be factorized a $f = g h$ , where $f , g \in H ^ { 2 }$ ; if $\pmb { f }$ is nonvanishing, this i trivial, we just tak $g = h = \phi$ where $\phi ^ { 2 } = f .$ Now Theorem 2.5 easily follows: 

$$
\left\| f _ {r} - f ^ {*} \right\| _ {L ^ {1}} = \left\| g _ {r} h _ {r} - g ^ {*} h ^ {*} \right\| _ {L ^ {1}} \leq \left\| g _ {r} h _ {r} - g ^ {*} h _ {r} \right\| _ {L ^ {1}} + \left\| g ^ {*} h _ {r} - g ^ {*} h ^ {*} \right\| _ {L ^ {1}}
$$

$$
\leq \| g _ {r} - g ^ {*} \| _ {L ^ {2}} \| h _ {r} \| _ {L ^ {2}} + \| g ^ {*} \| _ {L ^ {2}} \| h _ {r} - h ^ {*} \| _ {L ^ {2}} \rightarrow 0 \text {   when   } r \nearrow 0,
$$

i.e., $f _ { r }  f ^ { * }$ n L $L ^ { 1 } ( T )$ However, then $f = P f ^ { \ast }$ nd everything follows. 

## Supplementary Exercises

Exercise 1. Show that $h ^ { p }$ is a Banach space, i.e., that $\| \| h ^ { p }$ is a complete norm on $h ^ { p }$ 

Exercise 2. Show that if u is harmonic and positive in $U _ { : }$ , then $u \in h ^ { 1 }$ and $\pmb { u } = \pmb { P } \pmb { \mu }$ where $\pmb { \mu } \geq \mathbf { 0 }$ 

Exercise 3. Give an example of a $u \in h ^ { p } \setminus h ^ { p ^ { \prime } }$ if $1 \leq p < p ^ { \prime } \leq \infty$ 

Exercise 4. Let $\Lambda _ { j }$ be a sequence of elements in the dual spac $B ^ { * }$ to a Banach space $B _ { \cdot }$ . Show that $\| \Lambda \| \leq$ liminf $\| \boldsymbol { \Lambda } _ { j } \|$ 1 i $\Lambda _ { j } \to \Lambda$ weak'. 

Exercise 5. Fill in the details in the following sketch of a proof of the Banach-Alaoglu theorem. Le $D = \{ \boldsymbol { u } _ { 1 } , \boldsymbol { u } _ { 2 } , \ldots \}$ be an enumeration of a dense subset of $B .$ Take a subsequence $\Lambda _ { 1 , j }$ from $\{ \pmb { \Lambda } _ { \pmb { \alpha } } \}$ such that $\scriptstyle \operatorname* { l i m } _ { j \to \infty } \Lambda _ { 1 , j } u _ { 1 }$ l exists. Extract from $\left. \Lambda _ { 1 , j } \right.$ a subsequence $\Lambda _ { 2 , j }$ such that $\scriptstyle \operatorname* { l i m } _ { j \to \infty } \Lambda _ { 2 , j } u _ { 2 }$ exists, and so on. The diagonal sequence $\Lambda _ { j , j }$ then converges at each $\pmb { u } _ { \pmb { k } }$ . One then defines $\mathbf { \Delta } \mathbf { \mathfrak { a } } _ { k }$ as this limit and extends by continuity to an element in $B ^ { \ast }$ which has the desired properties. 

Exercise 6. Suppose that $\pmb { u } = \pmb { P } \pmb { \mu }$ nd II $\| u \| _ { h ^ { 1 } } \leq \| u ^ { * } \| _ { L ^ { 1 } }$ . Show that $\pmb { \mu }$ is absolutely continuous. 

Exercise 7. Give an example of a real $u \in h ^ { \infty }$ such that its harmonic conjugate is not in $h ^ { \infty }$ 

Exercise 8. Show that in general the harmonic conjugate v of a rea ${ \pmb u } \in \mathbb { h } ^ { 1 }$ is not in $h ^ { 1 }$ 1. Is this true i $\pmb { u } = P \pmb { u } ^ { \ast } \ ?$ 

Exercise 9. Give an example of a rea $\textbf { \em u } \in \mathbb { \Lambda } h ^ { 1 }$ uch that its harmonic conjugate is not in $h ^ { 1 }$ 

Exercise 10. Let $\mu = \mu ^ { + } - \mu ^ { - }$ the Jordan decomposition of the rea measur $\mu \in \mathcal { M } ( T )$ , and let $\pmb { u } = \pmb { P } \pmb { \mu }$ Show that $\begin{array} { r } { \int u _ { r } ^ { + } d t  \int d \mu ^ { + } ( t ) } \end{array}$ when $\pmb { r } \nearrow \mathbf { 1 }$ 

Exercise 11. Suppose tha $\pmb { u } = P ( \pmb { u } ^ { \bullet } + \pmb { \mu _ { \vartheta } } )$ Show that $\textstyle \int u _ { r } ^ { + } \to \int u ^ { * + }$ if and only if $\mu _ { s } \leq 0$ 

Exercise 12. Show that the space of trigonometric polynomials is dense in $C ( T )$ 

Exercise 13. Show that the partial Fourier sums $\mathcal { F } _ { n } f$ tend uniformly to f if $f \in C ^ { 1 } ( T )$ (or if $\pmb { d f } / d \pmb { \theta }$ is only in $L ^ { 2 } ( T )$ in the distribution sense). 

Exercise 14. Verify that $H ^ { p }$ s a closed subspace of $h ^ { p }$ 

Exercise 15. Verify (2.12) by means of the integral representations of $G u = P ( u + i H u )$ and $\pmb { S u }$ 

Exercise 16. Prove the Riemann-Lebesgue lemma, i.e., tha $\mathcal { F }$ maps $L ^ { 1 } ( T )$ into $c _ { 0 } ( \mathbb { Z } )$ 

Exercise 17. Show that . $\mathcal { F } { : } \mathcal { M } \to l ^ { \infty } ( \mathbb { Z } )$ is not surjective. Can you find an explicit example of an $a \in l ^ { \infty } ( \mathbb { Z } )$ ) that is not in the image? 

Exercise 18. Let $\begin{array} { r } { D _ { N } ( t ) = \mathcal { F } _ { N } \delta ( t ) = \sum _ { - N } ^ { N } e ^ { \mathrm { i } n t } } \end{array}$ . Show that 

$$
D _ {N} (t) = \frac {\sin ((N + 1 / 2) t)}{\sin (t / 2)}
$$

and that $\| D _ { N } \| _ { L ^ { 1 } } \to \infty$ when $N \to \infty$ 

Exercise 19. Show that (cf. the preceding exercise) 

$$
\mathcal {F} _ {N} f (0) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (t) D _ {N} (- t) d t / 2 \pi
$$

and that $f \mapsto { \mathscr F } _ { N } f ( 0 )$ s a bounded linear functional on $c ( T )$ with norm equal to $\| D _ { N } \| _ { L ^ { 1 } }$ I. Then show that there are function $f \in C ( T )$ for which ${ \mathcal { F } } _ { N } f ( 0 )$ ) does not converge whe $N \to \infty$ oo. Hint: Use the Banach-Steinhaus theorem and the preceding exercise. 

Exercise 20. Show that $\mathcal { F } { : } L ^ { 1 } ( T ) \to c _ { 0 } ( \mathbf { Z } )$ is not surjective. Hint: Use Exercise 18 and the open mapping theorem for Banach spaces. 

Exercise 21. Show that the partial Fourier sums $\mathcal { F } _ { N } f$ tend to f in $L ^ { p } ( T )$ norm fo $f \in L ^ { p } ( T ) , 1 < p < \infty$ . Hint: First show that the set of partial sums is bounded in $L ^ { p } ( T )$ 

Exercise 22. Show that a harmonic function u in U is in $h ^ { 2 }$ if and only if 

$$
\int_ {U} (1 - | \zeta | ^ {2}) | \nabla u | ^ {2} d \lambda (\zeta) <   \infty .
$$

Exercise 23. Show that the Szego projection is unbounded on $L ^ { \infty } ( T )$ and $L ^ { 1 } ( T )$ 

Exercise 24. Let $\alpha \in U$ Show that $f \mapsto f ^ { ( m ) } ( \alpha )$ a bounded linear functional on $\scriptstyle { H ^ { 2 } }$ and find the $g \in H ^ { 2 }$ that represents this functional. How large can $| f ^ { ( m ) } ( \alpha ) |$ be if I $\| f \| _ { H ^ { 2 } } \leq 1 ?$ 

Exercise 25. Show that if $\mu \in \mathcal { M } ( T )$ and $\hat { \pmb { \mu } } ( \pmb { n } ) = \mathbf { 0 }$ for al $\pmb { n } \geq N$ , then $\pmb { \mu }$ is absolutely continuous. 

Exercise 26. Let $\pmb { \mu }$ be a real measure on $_ { \pmb { T } }$ and show that 

$$
\limsup _ {r \nearrow 1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - s) d \mu (s) \leq \limsup _ {t \searrow 0} \int L _ {t} (\theta - s) d \mu (s).
$$

Show that $\mathcal { P } \pmb { \mu }$ has radial limits at each point where the measure derivative of $\pmb { \mu }$ exists. 

Exercise 27. 

(a) Show that if ${ \pmb \mu } \geq { \bf 0 }$ on $_ { \pmb { T } }$ and 

$$
\liminf _ {t \to 0} \int L _ {t} (\theta - s) d \mu (s) = 0
$$

for all 0 in an open interva ${ \pmb I } ,$ , then $\pmb { \mu } ( I ) = \pmb { 0 }$ 

(b) Suppose that ${ \pmb u } \ge { \bf 0 }$ and is harmonic and that ${ \pmb u } ( r e ^ { i \pmb \theta } )  { \pmb 0 }$ 0 whe $r \nearrow 1$ for al $e ^ { i \theta } \neq 1$ . Show that ${ \pmb u } ( r e ^ { i { \pmb \theta } } ) = { \pmb c } P _ { r } ( { \pmb \theta } )$ for some constant ${ \mathfrak { c } } \geq { \mathfrak { 0 } }$ 

Exercise 28. Show that $u ( z ) = \mathrm { I m } [ ( 1 + z ) ^ { 2 } / ( 1 - z ) ^ { 2 } ]$ has radial limits 0 for all 0. Show that u is not $\pmb { P } \pmb { \mu }$ for any measure $\pmb { \mu } .$ 

Exercise 29. Show that the Hilbert transform is an isomorphism on ${ \mathcal { D } } ( T )$ 

Exercise 30. Is it true that each $f \in A ( U )$ s equal to g $\pmb { g } ^ { ( m ) }$ for some m and som $g \in H ^ { 2 } ?$ 

Exercise 31. Suppose that u and v are subharmonic in f? and tha $\pmb { \Delta } \pmb { u } =$ $\pmb { \Delta v } .$ . Show that $\pmb { u } - \pmb { v }$ is harmonic in Q. 

## Notes

In this chapter as well as in the later ones we restrict ourselves to the uni disk. Most results have analogues in the upper half-plane $\Pi ^ { + }$ . For instance, $h ^ { p } ( \Pi ^ { + } )$ ) is the space of harmonic functions i $\Pi ^ { + }$ such that $\begin{array} { r } { \mathbf { s u p } _ { \pmb { \imath \imath } > 0 } \int _ { \pmb { \imath \imath } } | \pmb { \imath \imath } ( \pmb { \imath \imath } + } \end{array}$ $i y ) | ^ { p } d x < \infty$ . There is a one-to-one correspondence between $L ^ { p } ( \mathbb { R } )$ and $h ^ { p } ( \Pi ^ { + } )$ for $\dot { \pmb { p } } > 1$ and between $M ( \mathbb { R } )$ and $h ^ { 1 } ( \Pi ^ { + } )$ , which is given by the Poisson integral 

$$
P f (x, y) = \frac {1}{\pi} \int_ {\mathbb {R}} \frac {y f (t) d t}{y ^ {2} + (x - t) ^ {2}};
$$

cf. Exercise 23 in Ch. 3. 

A further discussion about weak* compactness and the Banach-Alaoglu theorem can be found in [Ru2]. 

Theorem 1.6 was first proved by Fatou in 1906 fo $\pmb { p } = \infty$ . Therefore, results about pointwise convergence at the boundary often are referred to as Fatou theorems $\mathbf { A n y } \ u \in h ^ { 1 }$ actually has nontangential boundary values $\pmb { u } ^ { * }$ If $\Gamma ( \theta ) = \{ r e ^ { i t } \in U ; ~ | \theta - t | < 1 - r \}$ , then 

$$
u ^ {*} (e ^ {i \theta}) = \lim _ {\Gamma (e ^ {i \theta}) \ni z \rightarrow e ^ {i \theta}} u (z)
$$

exists for a.e. 0; see, e.g., [G). See also Exercise 28 in the next chapter. 

For $1 < p \leq \infty$ , there is $C _ { p } > 0$ ch that II $M f \| _ { L ^ { p } } \leq C _ { p } \| f \| _ { L ^ { p } } , \ f \ \in$ $L ^ { p } ( T ) , \ i . e . , \ M$ is bounded on $\scriptstyle { \dot { \boldsymbol { \cal { L } } } } { \boldsymbol { \mathcal { P } } } ( { \boldsymbol { \cal { T } } } )$ see, e.g., [G]. 

Theorem 1.7 was first proved by M. Riesz in 1927. The proof here is due to P. Stein. The Hilbert transform is the simplest example of a singular integral; see [S] for a thorough discussion. 

Carleson proved in 1966 th $\mathcal { F } _ { N } f \to f$ for a.e. 8 if $f \in L ^ { 2 } ( T )$ , Acta Math., vol 116 (1966), 135-157. It was generalized to ${ \pmb p } > 1$ by Hunt, Proc. Conf. Edwardsville, Ill. (1967), 235-255, Southern Illinios Univ. Press, Carbondale, Ill. (1968). 

For further results about Fourier analysis and periodic distributions, see [Ho]. 

The theorem of F. and M. Riesz is from 1916. For generalizations to lit", $\mathbb { R } ^ { n }$ see [S]. 

## §1. Factorization in $H ^ { p }$ Spaces

We extend the definition of the Hardy spaces $H ^ { p }$ to ${ \pmb p } > { \pmb 0 } .$ 

$$
H ^ {p} = \left\{f \in A (U); \| f \| _ {H ^ {p}} = \sup _ {r <   1} \left(\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {p} d \theta\right) ^ {1 / p} <   \infty \right\}.
$$

For $0 < p < 1$ the triangle inequality does not hold; but $\| f + g \| _ { H ^ { p } } ^ { p } \leq$ $\| f \| _ { H ^ { p } } ^ { p } + \| g \| _ { H ^ { p } } ^ { p }$ and therefore $H ^ { p }$ is at least a vector space. Moreover, 

$$
H ^ {\infty} \subset H ^ {p} \subset H ^ {s} \subset \mathcal {N}, \quad \infty > p > s > 0,
$$

and therefore the zero set of any $f \in H ^ { p }$ atisfies the Blaschke condition. In fact, it is possible to divide out all the zeros without affecting the norm. 

1.1 Theorem. If f $\pmb { f } \in \mathcal N$ not identically zero and B is the corresponding Blaschke product, th ${ f / B } \in { \mathcal { N } } .$ N: I $f \in H ^ { p }$ , then $f / B \in H ^ { p }$ and $\| f / B \| _ { H ^ { p } } = \| f \| _ { H ^ { p } }$ 

Proof. Note that lo $\log ^ { + } | f / B | \le \log ^ { + } | f | + \log ^ { + } | 1 / B | = \log ^ { + } | f | - \log | B |$ Since (Theorem 2.3 in Ch. 5) lo $| B _ { r } |  0$ 0 $L ^ { 1 } ( T )$ ) wh $r \nearrow 1 , f / B \in$ ${ \pmb { \mathscr { N } } } .$ Now suppose tha $f \in H ^ { p }$ , and let $B _ { n }$ e the first n factors in $\pmb { B } .$ Then clearly $\| f / B _ { n } \| _ { H ^ { p } } = \| f \| _ { H ^ { p } }$ since $\vert B _ { n } ( r e ^ { i \theta } ) \vert  1$ uniformly when $r \nearrow 1$ Moreover, $\vert f / B _ { n } \vert \nearrow \vert f / B \vert$ when $\pmb { n }  \infty$ and thus by monotone convergence we have that 

$$
\begin{array}{r l} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | (f / B) (r e ^ {i \theta}) | ^ {p} d \theta & = \lim _ {n} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | (f / B _ {n}) (r e ^ {i \theta}) | ^ {p} d \theta \\ & \leq \lim _ {n} \| f / B _ {n} \| _ {H ^ {p}} ^ {p} = \| f \| _ {H ^ {p}} ^ {p}, \end{array}
$$

and therefore $\| f / B \| _ { H ^ { p } } \leq \| f \| _ { H ^ { p } }$ HP Since the converse is trivial, the proof iscomplete. 口

Theorem 1.1 is the key to the Hp-theory. 

1.2 Theorem. If f $f \in H ^ { p } , 0 < p \leq \infty$ then $f ^ { * } = \operatorname* { l i m } _ { r \nearrow 1 } f _ { r }$ xists for a.e. 8, $\| f \| _ { H ^ { p } } = \| f ^ { * } \| _ { L ^ { p } }$ LP, and f $\pmb { p } < \infty$ o it is also the case th $\| f _ { r } - f ^ { * } \| _ { L ^ { p } } \to 0$ whe $r \nearrow 1$ 

Proof. Since the case ${ \pmb { p } } \geq 1$ already has been dealt with in Ch. 6, we may assume tha $0 < p < 1$ . Take $f \in H ^ { p }$ and let B be the corresponding Blaschke product. Then $f / B$ is nonvanishing, and hence it is equal t $\phi ^ { m }$ for som $\phi \in A ( U )$ . From Theorem 1.1 we get that $\| \phi \| _ { H ^ { p m } } = \| f \| _ { H ^ { p } } ^ { 1 / m } < \infty$ and so if $\pmb { p m } > 1$ , then $\phi ^ { * } = \operatorname* { l i m } _ { \tau } \phi _ { \tau }$ xists for a.e. 9 and II $\| \phi ^ { * } \| _ { L ^ { p m } } = \| \phi \| _ { H ^ { p m } }$ according to Section 1 in Ch. 6. Howeve $\scriptstyle f \ = \ B \phi ^ { m }$ ', and therefor $f ^ { * }$ exists a.e. and $\Vert f ^ { * } \Vert _ { L ^ { p } } = \Vert B ^ { * } ( \phi ^ { * } ) ^ { m } \Vert _ { L ^ { p } } = \Vert \phi ^ { * } \Vert _ { L ^ { m p } } ^ { m } = \Vert \phi \Vert _ { H ^ { m p } } ^ { m } = \Vert f \Vert _ { H ^ { p } }$ For $0 < p < 1 , | f _ { r } | ^ { p } + | f ^ { * } | ^ { p } - | f _ { r } - f ^ { * } | ^ { p } \geq 0$ 0, and an application o $\pmb { \mathrm { F a t o u } ^ { \prime } s }$ lemma yields the last claim. O 

The Nevanlinna condition on f means precisely that ${ \boldsymbol { u } } = \log | f |$ satisfies the hypothesis in Theorem 1.5 in Ch. 6, and hence it admits a Riesz decomposition. Let us repeat the argument anyway. Assume tha $\pmb { f } \in \mathcal N$ is not identically zero and $\pmb { B }$ is the corresponding Blaschke product. Then log $\vert f / B \vert$ I is harmonic a ${ \pmb f } / B \in { \pmb N } ;$ therefore, by the the mean value property, 

$$
\sup _ {r <   1} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | \log | (f / B) (r e ^ {i \theta}) | | d \theta <   \infty ,
$$

i.e., lo $\left| f / B \right|$ I is i $\hbar ^ { 1 }$ '. Thus, there is a real measure $\pmb { \mu }$ on $_ { \pmb { T } }$ such that log $\vert f / B \vert = P \mu$ . Now 

$$
f (z) = \mathrm{c} B (z) \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {e ^ {i t} + z}{e ^ {i t} - z} d \mu (t), \quad c \in T,\tag{1.1}
$$

since both sides are analytic and have the same modulus. Conversely, if $\pmb { \mu }$ is a real measure and $\pmb { f }$ is defined by (1.1), then it is in the Nevanlinna class and the representation (1.1) is unique. If we make the Jordan decomposition $\pmb { \mu } = \pmb { \mu } ^ { + } - \pmb { \mu } ^ { - }$ we find that $\pmb { f } = \pmb { g } / h$ here II $\left\| g \right\| _ { H ^ { \infty } } \leq 1 , \left\| h \right\| _ { H ^ { \infty } } \leq 1$ and $h \neq 0$ 

1.3 Theorem. If $f \in \mathcal N$ nd $f \not \equiv 0$ then the radial limits $f ^ { * } ( e ^ { i \theta } )$ exist for a.e. 8 and log $| f ^ { * } | \in L ^ { 1 } ( T )$ ). Moreover, 

$$
\mathrm{c} B (z) \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {e ^ {i t} + z}{e ^ {i t} - z} \log | f ^ {*} (e ^ {i t}) | d t \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {e ^ {i t} + z}{e ^ {i t} - z} d \mu (t),\tag{1.2}
$$

where $\pmb { \mu }$ is a unique real singular measure and $\mathbf { c } \in T$ 

Proof. Decompose $\pmb { \mu }$ in (1.1) as $\mu = \phi d \pmb { \theta } + \mu _ { s }$ where $\phi \in L ^ { 1 } ( T )$ and $\mu _ { \mathfrak { s } }$ is singular. Since $| B ^ { * } | = 1 ~ { \bf a . e } .$ ., limlo $| f _ { r } | = \phi$ for a.e. 8. $f \in H ^ { \infty }$ °, then $f ^ { \ast }$ exists (Theorem 1.2) and consequently log $| f ^ { * } | =$ lim lo $| f _ { r } | = \phi \in L ^ { 1 } ( T )$ and s $f ^ { * } \neq 0$ or a.e. 0. However, an arbitr $\textbf { \textit { f } } \in \mathcal { N }$ N i $\textbf { \textit { f } } = \textbf { \textit { g } } / h$ for som $g , h \in \ H ^ { \infty }$ °°, and sin $h ^ { \ast } \neq 0$ 0 a.e $f ^ { * } = g ^ { * } / h ^ { * }$ xists a.e. and log $| f ^ { \bullet } | = \operatorname* { l i m } \log | f _ { r } |$ 

1.4 Corollary. If $\pmb { f } , \pmb { g } \in \mathcal { N }$ nd ${ \pmb f } ^ { \ast } = { \pmb g } ^ { \ast }$ a set with positive measure, then $\pmb { f } \equiv \pmb { g }$ 

Proof. If f $\pmb { f } \in \mathcal N$ nd f' ${ \pmb f } ^ { \bullet } = { \bf 0 }$ a set with positive measure, then log I $| f ^ { * } | \notin$ $L ^ { 1 } ( T )$ and thus $\pmb { f } \equiv \mathbf { 0 }$ From Exercise 2 it follows that $\begin{array} { r } { f - g \in N \mathrm { ~ i f ~ } f , g \in N , } \end{array}$ and hence the corollary follows. 

1.5 Proposition. If f $f \in H ^ { p } , 0 < p \leq \infty$ then $\mu \leq 0$ if p $\pmb { \mu }$ s defined by (1.2). 

The class of a $\textbf { \textit { f } } \in \mathcal { N }$ such that $\mu \ \leq \ 0$ is denoted $\pmb { { \mathcal N } ^ { + } }$ . Thus the proposition says tha $H ^ { p } \subset N ^ { + }$ 

Proof. To begin with, we may assume that f is nonvanishing, i.e., $\pmb { B } \equiv \pmb { 1 }$ Then log $| f | = P \mu ,$ , and we have to prove that the singular part of $\pmb { \mu }$ is non positive. After taking an mth root if necessary, we also may assume that $f \in H ^ { 1 }$ Now, $\vert \log ^ { + } x - \log ^ { + } y \vert \leq \vert x - y \vert$ check!), and since $f _ { r }  f ^ { * }$ in $L ^ { 1 } ( T ) , u _ { r } ^ { + } \to u ^ { * + }$ in $L ^ { 1 } ( T )$ f u = log If 1. By the Banach-Alaoglu theorem some subsequence $\pmb { u } _ { r _ { j } } ^ { - }$ tends weak' to a positive measure A when $r _ { j } \nearrow 1$ Sinc $u _ { r _ { j } } \to \mu$ Theorem 1.1 in Ch. 6), we get 

$$
u ^ {* +} - \lambda = \mu = \mu^ {+} - \mu^ {-}.
$$

By the minimality of the Jordan decomposition it now follows tha $\mu ^ { + } \leq$ $\pmb { u } ^ { \ast + }$ . Thus, $\mu ^ { + }$ is absolutely continuous and the proof is complete. 口

Definition. A function $M \in H ^ { \infty }$ an inner function if I $| M ^ { * } | = 1$ for a.e. 0. 

1.6 Proposition. A function $M \in H ^ { p }$ (or in $N ^ { + } )$ s an inner function if and only if it has the form 

$$
M (z) = \mathrm{c} B (z) \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {e ^ {i t} + z}{e ^ {i t} - z} d \mu (t),\tag{1.3}
$$

where p is singular and $\leq 0$ 

Proof. If M has the form (1.3), then it is clear tha $| M ^ { * } | = 1$ and$\| M \| _ { H ^ { \infty } } = 1$ 1. Conversely, if M is inner and it is decomposed as in (1.2),then (1.3) follows from Proposition 1.5. 口

Definition. We say that an inner function $s$ s singular if its Blaschke product is a constant, i.e., if S is nonvanishing. 

Hence, any inner function M has a unique factorizatio $M = B S$ , where B is its Blaschke factor and S is a singular inner function. 

Definition. If $\phi \ge 0$ and lo $\phi \in L ^ { 1 } ( T )$ ), then 

$$
Q (z) = \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {i t} + z}{e ^ {i t} - z} \log \phi (\mathrm{e} ^ {i t}) d t\tag{1.4}
$$

is called an outer function. 

Notice that $| Q ^ { * } | = \phi$ for a.e. 9 according to (1.2). 

1.7 Proposition. $_ { I f Q }$ s an outer function, then $Q \in H ^ { p }$ if and only if $\phi \in L ^ { p } ( T ) , 0 < p \leq \infty$ In this case, I $\| Q \| _ { H ^ { p } } = \| Q ^ { * } \| _ { L ^ { p } } = \| \phi \| _ { L ^ { p } }$ 

Proof. First assume that $\phi \in L ^ { p } ( T )$ . By Jensen's inequality, 

$$
| Q (r e ^ {i \theta}) | ^ {p} = \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) \log \phi^ {p} d t \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} P _ {r} (\theta - t) \phi^ {p} d t.
$$

Integrating with respect to 9 and applying F'ubini's theorem, we get tha $Q \in H ^ { p }$ nd II $\| Q \| _ { H ^ { p } } \leq \| \phi \| _ { L ^ { p } }$ Conversely, if $Q \in H ^ { p }$ then I $\| Q ^ { * } \| _ { L ^ { p } } =$ IIQIIHP by Theorem 1.2; but lo $| Q ^ { * } | = \log \phi$ 0, and therefor $\phi \in L ^ { p } ( T )$ and $\| \phi \| _ { L ^ { p } } = \| Q ^ { * } \| _ { L ^ { p } }$ El 

We now are prepared for the main theorem. 

1.8 Main Theorem. Any $f \in N ^ { + }$ n particular, $f \in H ^ { p } )$ as a unique factorization 

$$
f = M _ {f} Q _ {f} = B _ {f} S _ {f} Q _ {f},
$$

where $M _ { f } = B _ { f } S _ { f }$ is an inner function, $B _ { f }$ and $s _ { f }$ are its Blaschke factor and singular factor, respectively, and $Q _ { f }$ is the outer function 

$$
Q _ {f} (z) = \exp \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {i t} + z}{\mathrm{e} ^ {i t} - z} \log | f ^ {*} | d t.\tag{1.5}
$$

Moreover $\lvert f ^ { * } \rvert = \lvert Q ^ { * } \rvert$ for a.e. 9 and $f \in H ^ { p }$ if and only if $Q _ { f } \in H ^ { p }$ , which holds if and onl $i f f ^ { * } \in L ^ { p } ( T )$ . In that case, 

$$
\| f \| _ {H ^ {p}} = \left\| Q _ {f} \right\| _ {H ^ {p}} = \left\| f ^ {*} \right\| _ {L ^ {p}}.
$$

If $\textbf { \textit { f } } \in \mathcal { N } ,$ we hav $f = M _ { f } Q _ { f } / \tilde { S } _ { f } ~ = ~ B _ { f } S _ { f } Q _ { f } / \tilde { S } _ { f }$ , wher ${ \tilde { S } } _ { f }$ f also is a singular inner function. 

Proof. The existence and uniqueness of the factorization and the equality $| f ^ { * } | = | Q ^ { * } |$ follow from Theorem 1.3. In view of Theorem $1 . 7 , Q _ { f } \in H ^ { p }$ if and only i $f ^ { * } \in L ^ { p } ( T )$ ). If $f \in H ^ { p }$ , then $f ^ { * } \in L ^ { p } ( T )$ y Theorem 1.2, and thu $Q _ { f } \in H ^ { p }$ Since $\vert f \vert \le \vert Q _ { f } \vert \mathrm { ~ i f ~ } f \in \mathcal { N } ^ { + }$ it follows tha $f \in H ^ { p }$ if $Q _ { f } \in H ^ { p }$ . The norm equalities now follow from Theorem 1.2. 0 

If $\pmb { f } \in \mathcal N$ and $f ^ { * } \in L ^ { p } ( T )$ it does not follow in general th $f \in H ^ { p }$ If $f = 1 / S$ where $s$ s a singular inner function, then $| f ^ { * } | = 1 \ { \mathsf { a . e . ; } }$ but nevertheless, f is not in any $H ^ { p } { \cdot } \ s p a c e .$ , not even in $\pmb { { \mathcal N } ^ { + } }$ , unless it is constant, because of the uniqueness of the factorization. 

1.9 Example. Taking u as minus the point mass at $e ^ { i t } = 1$ , we get the singular inner function 

$$
S (z) = \exp \left(- \frac {1 + z}{1 - z}\right).
$$

One easily sees tha $| S ^ { * } ( e ^ { i t } ) | = 1$ for $e ^ { i t } \neq 1$ 1 but 0 fo $e ^ { i t } = 1$ . Thus, 

$$
f (z) = 1 / S (z) = \exp \frac {1 + z}{1 - z}
$$

is a function i $\mathcal { N } \backslash N ^ { + }$ such that $| f ^ { * } ( e ^ { i t } ) | = 1$ for all $e ^ { i t } \neq 1$ 

## §2. Invariant Subspaces of $H ^ { 2 }$

We now are going to use the main theorem in Section 1 to study certain subspaces o $H ^ { 2 }$ 2. If $\phi$ is an inner function, then $\phi H ^ { 2 } = \{ \phi f ; \ f \in H ^ { 2 } \}$ is a closed subspace of $H ^ { 2 }$ In fact, since I $\| \phi f \| _ { H ^ { p } } = \| f \| _ { H ^ { \dot { p } } }$ A, it is clear tha $\phi H ^ { 2 } \subset H ^ { 2 }$ . If $\phi f _ { j } \to g$ in $H ^ { 2 }$ , then $\phi f _ { j }$ is a Cauchy sequence in $H ^ { 2 }$ ; but $\| f _ { j } - f _ { k } \| _ { H ^ { 2 } } = \| \phi f _ { j } - \phi f _ { k } \| _ { H ^ { 2 } }$ Hz . Hen $\pmb { f _ { j } }$ , f j is a Cauchy sequence i $H ^ { 2 }$ 2, and therefor $\mathbf { \Delta } f _ { j }  \mathbf { \Delta } f$ for some $f \in H ^ { 2 }$ therefore, $g = \phi f \in \phi H ^ { 2 }$ 

If $( S f ) ( z ) = z f ( z )$ , then clearly 

$$
\mathcal {S} \colon H ^ {2} \to H ^ {2}
$$

is a bounded operator with norm 1. If $\phi$ is an inner function, then $S \phi H ^ { 2 } \subset$ $\phi H ^ { 2 }$ , and therefore $\phi H ^ { 2 }$ is a closed S-invariant subspace of $H ^ { 2 }$ . The converse is also true. 

2.1 Theorem. If V is a closed S-invariant subspace of $H ^ { 2 }$ then $V = \phi H ^ { 2 }$ for some inner function $\phi .$ 

Proof. Take $f \in V$ ith minimal order of its zero at the origin, i.e., such that $g / f$ is analytic at the origin for al $g \in V$ . Then $f \not \in z V = \{ z g ; g \in V \}$ and therefore $_ { z V }$ is a proper closed subspace (for the same reasons as above) of V. Thus, there is an element $\phi \in V$ such that $\phi \perp z V$ nd II $\| \phi \| _ { H ^ { 2 } } = 1$ However, since V is S-invarian $z V$ is also and henc $\phi \perp z ^ { n } V$ for all 

$\pmb { n } > 0$ , implying that 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | \phi^ {*} (e ^ {i t}) | ^ {2} e ^ {- i n t} d t = 0, \quad n = 1, 2, 3 \dots .
$$

The function $| \phi ^ { * } | ^ { 2 }$ is real and in $L ^ { 1 } ( T )$ and therefore it follows that it is equal to a constant $\mathtt { a . e . }$ Moreover, since I $\| \phi ^ { * } \| _ { L ^ { 2 } } = 1 , | \phi ^ { * } | = 1$ a.e. and hence $\phi$ 5 is an inner function. As $z ^ { n } \phi \in V$ for all $n \geq 0 , p \phi \in V$ for all polynomials ${ \pmb p } .$ However, the polynomials are dense in $H ^ { 2 }$ (partial sums of power series converge in the $H ^ { 2 } \mathrm { - n o r m } ;$ see below), and therefore $\phi H ^ { 2 } \subset V$ . It remains to show that this inclusion is an equality. To this end, it is enough to show that if $h \in V$ and $\textbf { \em h } \perp \mathbf { \nabla } \phi \pmb { H } ^ { 2 }$ , then $h = 0$ If $\pmb { h }$ is such a function, then $h \perp \phi z ^ { n }$ for $\pmb { n = 0 , 1 , 2 , \ldots , i . e . }$ 

$$
0 = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} h ^ {*} \bar {\phi} ^ {*} e ^ {- i n t} d t, \quad n = 0, 1, 2, \dots .
$$

However, sinc $h \in V , z ^ { n } h \in z V$ V fo $\ n = 1 , 2 , \ldots$ .. and $\phi \perp z V$ we therefore have 

$$
0 = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} h ^ {*} \bar {\phi} ^ {*} e ^ {i n t} d t, \quad n = 1, 2, \dots .
$$

Hence, all Fourier coefficients o $h ^ { \ast } \bar { \phi }$ vanish and therefore $h ^ { \bullet } \bar { \phi } ^ { \bullet } = 0 \mathrm { ~ \bf a . e }$ However, sinc $| \phi ^ { * } | = 1 \ \mathbf { a . e } .$ ., it follows tha $h ^ { * } = 0 ~ \mathrm { a . e }$ . and hence $\pmb { h } = \mathbf { 0 }$ . 

We claim that $\phi H ^ { 2 } \subset \psi H ^ { 2 }$ if and only if $\phi / \psi$ is an inner function. In particular, $\phi H ^ { 2 } = \psi H ^ { 2 }$ if and only if $\phi = c \psi$ for som $\mathbf { c } \in { \mathcal { T } }$ . In fact, if $\phi H ^ { 2 } \subset \psi H ^ { 2 }$ 2, the $\phi = \psi M _ { h } Q _ { h }$ h for som $\smash { h \in H ^ { 2 } }$ 2, and thu $\phi = \psi M _ { h }$ because of the uniqueness of the factorization in inner and outer functions. Conversely, i $\phi / \psi$ P is an inner function, then certainl $\phi H ^ { 2 } \subset \psi H ^ { 2 }$ . If $\phi H ^ { 2 } = \psi H ^ { 2 }$ , then both $\phi / \psi$ ) and $\psi / \phi$ are inner functions, and hence $\phi / \psi$ is constant. 

Notice that $\phi / \psi$ is an inner function if and only if $B _ { \phi } / B _ { \psi }$ and $\pmb { S } _ { \phi } / S _ { \psi }$ are analytic, which in turn means that each zero of $\psi$ is also a zero of $\phi$ (counted with multiplicity) and that $d \mu _ { \phi } - d \mu _ { \psi }$ is a negative singular measure. Thus the family of closed S-invariant subspaces is a partially ordered set with a rather complicated structure. 

2.2 Remark. Recall that H $H ^ { 2 }$ s isometrically isomorphic to 

$$
l ^ {2} (\mathbb {N}) = \left\{\alpha = (\alpha_ {0}, \alpha_ {1}, \dots); \| \alpha \| _ {\ell^ {2}} ^ {2} = \sum | \alpha_ {j} | ^ {2} <   \infty \right\}
$$

(cf. Section 2 of Ch. 6) i $\textstyle f = \sum _ { 0 } ^ { \infty } \alpha _ { n } z ^ { n }$ is identified to $( \alpha _ { 0 } , \alpha _ { 1 } , \ldots ) \in \ell ^ { 2 } ( \mathbf { N } )$ The operator $s$ corresponds to the shift operator 

$$
S (\alpha_ {0}, \alpha_ {1}, \dots) = (0, \alpha_ {0}, \alpha_ {1}, \dots)
$$

on $l ^ { 2 } ( \mathbb { N } )$ 

We conclude this section with an approximation theorem. I $\scriptstyle { \pmb { g } } \in \pmb { H } ^ { 2 }$ let $\pmb { \mathcal { P } } ( \pmb { g } )$ be the closure of {pg; p polynomial}, which certainly is a closed S-invariant subspace. We already know that $\mathbf { \dot { \mathcal { P } } ( 1 ) } = H ^ { 2 }$ 

2.3 Theorem. Let f and g be in $H ^ { 2 }$ . Then 

(i) $\mathcal { P } ( g ) = M _ { g } H ^ { 2 } = \mathcal { P } ( M _ { g } )$ 

(ii) $f \in \mathcal { P } ( \pmb { g } )$ f and only if $M _ { f } / M _ { g }$ is an inner function. 

(iii) $\mathcal { P } ( f ) = \mathcal { P } ( g )$ f and only if $M _ { f } = { \bf c } M _ { g }$ 

(iv) $\mathcal { P } ( f ) = H ^ { 2 }$ f and only if f is an outer function. 

Proof. To begin with, $\mathcal { P } ( g ) \subset M _ { g } H ^ { 2 }$ since $g \in M _ { g } H ^ { 2 }$ and $\pmb { \mathcal { P } } ( \pmb { g } )$ is the least S-invariant closed subspace that contains g. By Theorem $2 . 1 , { \mathcal { P } } ( g ) =$ $\phi H ^ { 2 }$ for some inner function $\phi$ . However, then $M _ { g } Q _ { g } = g = \phi M _ { h } Q _ { h } ;$ so $M _ { g } = \phi M _ { h }$ and hence $M _ { g } H ^ { 2 } \subset \phi H ^ { 2 } = \mathcal { P } ( g )$ . We therefore obtain the first equality in (i). The second equality follows i $\pmb { \mathscr { s } }$ is replaced by $M _ { g }$ g. The other statements are immediate consequences. □ 

## §3. Interpolation in $H ^ { \infty }$

In Corollary 1.6 in Ch. 5 we saw that for a given sequence of points $\pmb { a } _ { j }$ in U with no limit points, and complex numbers $\beta _ { j }$ j, one can find a $f \in A ( U )$ such that $f ( \alpha _ { j } ) = \beta _ { j }$ . One says that $\pmb { a } _ { j }$ is an interpolation sequence (for $H ^ { \infty } )$ if for each $\beta = ( \beta _ { 0 } , \beta _ { 1 } , \dots ) \in l ^ { \infty }$ D there is a $f \in H ^ { \infty }$ that interpolates, i.e., such tha $f ( \alpha _ { j } ) = \beta _ { j }$ . It is easily verified that any interpolation sequence must satisfy the Blaschke condition (Exercise 20). However, the Blaschke condition is not sufficient. The points also must be sufficiently spread out in $\pmb { U }$ 

3.1 Theorem (Carleson). The sequence a ${ \pmb { a } } _ { j }$ s an interpolation sequence for $H ^ { \infty }$ if and only if there is a 6 such that for each fixed k 

$$
\prod_ {j \neq k} \left| \frac {a _ {j} - a _ {k}}{1 - \bar {a} _ {j} a _ {k}} \right| \geq \delta .\tag{3.1}
$$

Proof of the Necessity. Suppose that aj $\pmb { a } _ { j }$ an interpolation sequence and let $T \colon H ^ { \infty } \to l ^ { \infty }$ be the bounded linear operator defined by $( T f ) _ { j } =$ $\pmb { f } ( \pmb { a } _ { j } )$ Now, ${ \pmb { a } } _ { j }$ eing an interpolation sequence means precisely tha $_ { \pmb { T } }$ is surjective. The quotient space $H ^ { \infty } / \kappa e \mathrm { r } T$ is a Banach space with the usual quotient norm, and the induced operator $\tilde { T } : H ^ { \infty } / \ker \tilde { T } \to l ^ { \infty }$ is thus bounded, injective, and surjective; and so by the open mapping theorem there is $M > 0$ such that 

$$
\inf _ {k \in \operatorname{Ker} T} \| f + k \| _ {H ^ {\infty}} = \| f + \operatorname{Ker} T \| _ {H ^ {\infty}} \leq \frac {M}{2} \| \beta \| _ {\ell^ {\infty}}
$$

if $T f = \beta$ . Hence, for eac $\beta \in l ^ { \infty }$ ° there is a $f \in H ^ { \infty }$ such that $T f = \beta$ and $\| f \| _ { H ^ { \infty } } \leq M \| \beta \| _ { \ell ^ { \infty } }$ to- In particular, there are $f _ { k }$ with $\| f _ { k } \| _ { H ^ { \infty } } \leq M$ such tha $f _ { k } ( a _ { j } ) = \delta _ { j k }$ . Let 

$$
F _ {k} (z) = f _ {k} (z) \Bigg / \prod_ {j \neq k} ^ {\infty} \frac {a _ {j} - z}{1 - \bar {a} _ {j} z} \frac {| a _ {j} |}{a _ {j}}.
$$

Then $\| F _ { k } \| _ { H ^ { \infty } } \leq M$ (since we can divide out the zeros without affecting the norm), and if we let $z = a _ { k }$ , we get 

$$
\prod_ {j \neq k} \left| \frac {a _ {j} - a _ {k}}{1 - \bar {a} _ {j} a _ {k}} \right| \geq 1 / M.
$$

口

The hard part of Theorem 3.1 is to prove that the condition (3.1) is suf ficient. The proof we give here is elementary and completely constructive. In Exercise 21 in Ch. 8, a proof is outlined where one first takes an appropriate smooth solution to the problem and then modifies it to an analytic solution by solving a 8/8z-equation. 

First, we reformulate condition (3.1). We say that the sequence $\pmb { a } _ { j }$ is separated if 

$$
\left| \frac {a _ {j} - a _ {k}}{1 - \bar {a} _ {j} a _ {k}} \right| \geq c > 0, \quad j \neq k,
$$

uniformly. 

3.2 Lemma. The sequence ${ \pmb { a } } _ { j }$ atisfies the condition (3.1) if and only if it is separated and there is $C _ { \delta } > 0$ such that for all k 

$$
\sum_ {j = 1} ^ {\infty} \frac {(1 - | a _ {j} | ^ {2}) (1 - | a _ {k} | ^ {2})}{| 1 - \bar {a} _ {j} a _ {k} | ^ {2}} \leq C _ {\delta}.\tag{3.2}
$$

Proof. If $\mathbf { 0 } < \mathbf { c } \leq \pmb { x } \leq \mathbf { 1 }$ , then $1 - x \leq -$ ogx $\leq C ( 1 - x )$ for some C. If the terms in the sum in (3.2) are denoted $\pmb { A } _ { j k }$ , then 

$$
1 - A _ {j k} = \frac {\left| a _ {j} - a _ {k} \right| ^ {2}}{\left| 1 - \bar {a} _ {j} a _ {k} \right| ^ {2}}.
$$

If $\mathsf { c } \leq 1 - A _ { j k } < 1$ then 

$$
\sum_ {j \neq k} A _ {j k} \leq - \sum_ {j \neq k} \log (1 - A _ {j k}) \leq C \sum_ {j \neq k} A _ {j k},
$$

and hence the lemma follows. 

Proof of the Sufficiency. It is enough to find $\pmb { F } _ { \pmb { k } } ( \pmb { z } )$ such that 

$$
F _ {k} (a _ {j}) = \delta_ {j k}\tag{3.3}
$$

and 

$$
\sum_ {1} ^ {\infty} | F _ {k} (z) | \leq C,\tag{3.4}
$$

since then $\begin{array} { r } { f ( z ) = \sum _ { 1 } ^ { \infty } \beta _ { k } F _ { k } ( z ) } \end{array}$ olves the problem. 

A first attempt to find such $\pmb { F _ { k } }$ would be 

$$
F _ {k} (z) = \prod_ {j \neq k} \frac {z - a _ {j}}{1 - \bar {a} _ {j} z} / \frac {a _ {k} - a _ {j}}{1 - \bar {a} _ {j} a _ {k}},
$$

which converges, sinc $\pmb { a } _ { j }$ j satisfies the Blaschke condition; in fact $\begin{array} { r l } { F _ { k } ( z ) = } \end{array}$ $B _ { k } ( z ) / B _ { k } ( a _ { k } )$ if $B _ { k }$ denotes the Blaschke product with zeros i $\{ a _ { j } ; j \neq k \}$ The problem is that these $F _ { k }$ do not satisfy (3.4). Therefore we shall modify the construction with weight factors and le 

$$
F _ {k} (z) = \prod_ {j \neq k} \left(\frac {z - a _ {j}}{1 - \bar {a} _ {j} z} / \frac {a _ {k} - a _ {j}}{1 - \bar {a} _ {j} a _ {k}}\right) \left(\frac {1 - | a _ {k} | ^ {2}}{1 - \bar {a} _ {k} z}\right) ^ {2} W (a _ {k}, z),\tag{3.5}
$$

where $W ( \zeta , z )$ ) is analytic in z an $W ( \zeta , \zeta ) = 1$ . Then $F _ { k }$ still satisfy (3.3), and we are going to show that W can be chosen so that (3.4) also is satisfied. 

We assume that $\begin{array} { r } { \ldots | a _ { k } | \leq | a _ { k + 1 } | \leq \ldots } \end{array}$ . and first define 

$$
\psi (\zeta , z) = \sum_ {| a _ {j} | \geq | \zeta |} \left(\frac {1 + \bar {a} _ {j} z}{1 - \bar {a} _ {j} z} - \frac {1 + \bar {a} _ {j} \zeta}{1 - \bar {a} _ {j} \zeta}\right) (1 - | a _ {j} | ^ {2}), \quad \zeta , z \in U.
$$

Since $\sum 1 - | a _ { j } | < \infty$ the series converges uniformly for fixed $\zeta$ and $| z | \leq$ $\tau < 1$ and therefore $z \mapsto \psi ( \zeta , z )$ s analytic and ? $\psi ( \zeta , \zeta ) = 0$ Moreover, 

$$
\operatorname{Re} \psi (\zeta , z) = \sum_ {| a _ {j} | \geq | \zeta |} \left(\frac {1 - | a _ {j} | ^ {2} | z | ^ {2}}{| 1 - \bar {a} _ {j} z | ^ {2}} - \frac {1 - | a _ {j} | ^ {2} | \zeta | ^ {2}}{| 1 - \bar {a} _ {j} \zeta | ^ {2}}\right) (1 - | a _ {j} | ^ {2}).
$$

Observe that $1 - | a _ { j } | ^ { 2 } | \zeta | ^ { 2 } \leq 2 ( 1 - | \zeta | ^ { 2 } )$ if $| a _ { j } | \geq | \zeta |$ ; so if $W = \exp ( - \psi )$ then by (3.2), 

$$
\left| W \left(a _ {k}, z\right) \right| \leq \exp 2 C _ {\delta} \exp \left(- \sum_ {| a _ {j} | \geq | a _ {k} |} \frac {(1 - | a _ {j} | ^ {2}) (1 - | a _ {j} | ^ {2} | z | ^ {2})}{| 1 - \bar {a} _ {j} z | ^ {2}}\right)\tag{3.6}
$$

and $W ( a _ { k } , a _ { k } ) = 1$ 

From (3.1), (3.5), and (3.6) we now get that 

$$
\left| F _ {k} (z) \right| \leq \frac {\exp 2 C _ {\delta}}{\delta} c _ {k} \exp \left(- \sum_ {j \geq k} c _ {j}\right),
$$

where 

$$
c _ {k} = \left(\frac {1 - | a _ {k} | ^ {2}}{| 1 - \bar {a} _ {k} z |}\right) ^ {2}.
$$

If $\mathbf { c _ { 1 } } , \mathbf { c _ { 2 } } , \ldots$ are any positive numbers, then 

$$
c _ {k} \exp \left(- \sum_ {j \geq k} c _ {j}\right) \leq \int_ {\sum_ {j \geq k + 1} c _ {j}} ^ {\sum_ {j \geq k} c _ {j}} e ^ {- t} d t;
$$

therefore, 

$$
\sum_ {k} | F _ {k} (z) | \leq C \sum_ {k} c _ {k} \exp \left(- \sum_ {j \geq k} c _ {j}\right) \leq C \int_ {0} ^ {\infty} e ^ {- t} d t = C,
$$

and thus (3.4) holds. 

We now are going to study the meaning of the condition (3.1). To begin with, let us assume that all of the points lie on the positive real axis, i.e., $a _ { k } = r _ { k } = 1 - \epsilon _ { k }$ an $0 \leq r _ { 1 } < r _ { 2 } < . . . < 1$ . Notice that $1 - r _ { k } ^ { 2 } \sim 1 - r _ { k }$ and $1 - r _ { k } r _ { j } \sim \operatorname* { m a x } ( 1 - r _ { j } , 1 - r _ { k } )$ If r $\pmb { r _ { k } }$ s separated, we thus have that 

$$
c ^ {\prime} \leq \left| \frac {r _ {k} - r _ {k + 1}}{1 - r _ {k} r _ {k + 1}} \right| \sim \frac {\epsilon_ {k} - \epsilon_ {k + 1}}{\epsilon_ {k}},
$$

and therefore $\epsilon _ { k + 1 } \ \leq \ c \epsilon _ { k }$ for som $c < 1$ Conversely, if this inequality holds, then $\pmb { r _ { k } }$ actually satisfies (3.1). In fact, then it is certainly separated and since $\epsilon _ { k } \le c ^ { k - j } \epsilon _ { j }$ if $k \geq j$ , we have that 

$$
\begin{array}{r l} \sum_ {j = 0} ^ {\infty} \frac {(1 - r _ {j} ^ {2}) (1 - r _ {k} ^ {2})}{(1 - r _ {j} r _ {k}) ^ {2}} & \sim \sum_ {j \leq k} \frac {1 - r _ {k}}{1 - r _ {j}} + \sum_ {j > k} \frac {1 - r _ {j}}{1 - r _ {k}} \\ & \lesssim \sum_ {j \leq k} c ^ {k - j} + \sum_ {j > k} c ^ {j - k} \lesssim 1, \end{array}
$$

independently of k. By Lemma 3.2, (3.1) therefore holds. Notice that, for example, $r _ { k } = 1 - 1 / k ^ { 2 }$ atisfies the Blaschke condition but is not separated, and hence it is not an interpolation sequence. In the next section we shall see, however, that if $\pmb { r _ { k } }$ satisfies the Blaschke condition, one can always choose $\pmb { \theta _ { k } }$ k such that the sequence $a _ { k } = r _ { k } e ^ { i \theta _ { k } }$ satisfies (3.1) and hence is an interpolation sequence. 

## §4. Carleson Measures

The interpolation condition (3.1) does not only involve the modulii of the points ${ \pmb a } _ { { \pmb k } }$ , but also means that they are spread out in $\boldsymbol { \upsilon }$ in a certain sense. In order to understand this further one has to introduce the concept of a Carleson measure. If $z , \zeta \in U$ , then 

$$
\left| 1 - \bar {\zeta} z \right| \sim \max (1 - | z |, 1 - | \zeta |) + | \arg z - \arg \zeta |,\tag{4.1}
$$

if the arguments are chosen so that the last term is less than or equal to $\pmb { \pi } .$ . This simple observation will be used repeatedly in this section. Let 

$$
\omega (e ^ {i \theta}, t) = \{\zeta \in U; | 1 - e ^ {- i \theta} z | \leq t \}, \quad t > 0
$$

be the so-called Carleson tents a $e ^ { i \theta }$ 9. A positive measur $\pmb { \mu }$ in $\pmb { U }$ is a Carleson measure if 

$$
\mu (\omega (e ^ {i \theta}, t) \leq C t,
$$

uniformly for all t and 0. The infimum of all possible constants is called the Carleson norm of $\pmb { \mu } .$ 

4.1 Proposition. A positive measure p $\pmb { \mu }$ n U is a Carleson measure if and only if 

$$
\int_ {U} \frac {1 - | z | ^ {2}}{| 1 - \bar {\zeta} z | ^ {2}} d \mu (\zeta) \leq C\tag{4.2}
$$

uniformly in $z \in U$ 

The exact shape of the tents is not important. In this context it is often convenient to use dyadic cubes and a dyadic decomposition of U. Let 

$$
Q _ {k, \ell} = \left\{r e ^ {i \theta}; 2 ^ {- k} (\ell - 1) \leq \theta / \pi <   2 ^ {- k} \ell , 0 <   1 - r <   2 ^ {- k} \right\},
$$

wher $k = 0 , 1 , 2 , \ldots$ ... an $\ell = - 2 ^ { k } + 1 , - 2 ^ { k } + 2 , \ldots - 1 , 0 , 1 , \ldots , 2 ^ { k }$ . Then each set $\omega ( e ^ { i \theta } , t )$ ) is contained in the union of at most two dyadic cubes $Q _ { k , \ell }$ with $t \leq C 2 ^ { - k }$ for some absolute constant C (cf. (4.1)), and therefore $\pmb { \mu }$ is a Carleson measure if and only i $\mu ( Q _ { k , \ell } ) \leq C 2 ^ { - k }$ for all k and t. We also introduce the sets 

$$
B _ {k, \ell} = \left\{r e ^ {i \theta}; 2 ^ {- k} (\ell - 1) \leq \theta / \pi <   2 ^ {- k} \ell , 2 ^ {- (k + 1)} \leq 1 - r <   2 ^ {- k} \right\},
$$

which constitute a partition of $\boldsymbol { \imath } ;$ cf. Figure 1. 

Proof of Proposition 4.1. First assume that (4.2) holds and take an arbitrary cube $Q _ { k , \ell } . \quad \mathrm { I f ~ } z \ \in \ B _ { k , \ell }$ and $\zeta \in Q _ { k , \ell } ,$ t, then $1 - | z | ^ { 2 } \sim 2 ^ { - k }$ and $\vert 1 - \tilde { \zeta } z \vert \sim 2 ^ { - k } ( \mathrm { c f . \ } ( 4 . 1 ) )$ ), and if we restrict the integration in (4.2) to $Q _ { k , \ell } ,$ we thus get that $\mu ( Q _ { k , \ell } ) \leq C 2 ^ { - k }$ Conversely, fix $z \in U$ By invariance we may assume tha $z \in \mathcal { B } _ { k _ { 0 } , 1 }$ 1. If $\zeta \in Q _ { k _ { 0 } , \ell }$ ,t, the $| 1 - \zeta z | \sim 2 ^ { - k _ { 0 } } ( 1 + | \ell | )$ by (4.1), and hence 

$$
\sum_ {\ell} \int_ {Q _ {k _ {0}, \ell}} \frac {1 - | z | ^ {2}}{| 1 - \zeta z | ^ {2}} d \mu (\zeta) \sim \sum_ {\ell} \frac {1}{(1 + | \ell |) ^ {2}} 2 ^ {k _ {0}} \mu (Q _ {k _ {0}, \ell}) \leq C,
$$

independently of $\pmb { k _ { 0 } }$ . It remains to estimate the integral over the boxes $B _ { k , \ell }$ for $k < k _ { 0 }$ . However, on each such box we have the trivial estimate $\mu ( B _ { k , \ell } ) \leq \mu ( Q _ { k , \ell } ) \leq C 2 ^ { - k }$ and, moreover $\begin{array} { r } { | 1 - \bar { \zeta } z | \sim 2 ^ { - k } ( 1 + | \ell | ) \mathrm { i f } \zeta \in B _ { k , \ell } , } \end{array}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/996f518b-299e-42c2-916a-4def294adc64/b1b6e09c05117ea6c6c862b63118c3a14d49305d53a58a0dde18b332d910aac1.jpg)


and therefore we get 

$$
\sum_ {\ell} \sum_ {k <   k _ {0}} \frac {2 ^ {- k _ {0}}}{2 ^ {- 2 k} (1 + | \ell |) ^ {2}} C 2 ^ {- k} \leq C.
$$

Condition (3.2) means precisely tha $\mu = ( 1 - | \zeta | ) \sum \delta _ { a _ { j } }$ is a Carleson measure. In one direction it is obvious since condition (4.2) means that (3.2) holds for al $z ;$ ; in particular, fo $z = a _ { k }$ . For the other direction, fix a dyadic cube. Again we may assume that it is $Q _ { k _ { 0 } , 1 }$ . If there is some $a _ { k } \in B _ { k _ { 0 } , 1 }$ 1, then by (3.2) 

$$
\sum_ {a _ {j} \in Q _ {k _ {0}, 1}} \frac {(1 - | a _ {j} | ^ {2}) (1 - | a _ {k} | ^ {2})}{| 1 - \bar {a} _ {j} a _ {k} | ^ {2}} \leq C,
$$

which implies that $\begin{array} { r } { \mu ( Q _ { k _ { 0 } , 1 } ) = \sum _ { a , \in Q _ { k _ { 0 } , 1 } } ( 1 - | a _ { j } | ) \leq C 2 ^ { - k _ { 0 } } } \end{array}$ . If there is no ${ \pmb a } _ { { \pmb k } }$ in $B _ { k _ { 0 } , 1 }$ l, we instead can apply the same argument to the two cubes below $B _ { k _ { 0 } , 1 }$ , and so on. In this way we obtain an exhausting sequence of subsets of $Q _ { k _ { 0 } , 1 }$ I in which the measure of each set is bounded by $C 2 ^ { - k _ { 0 } }$ 

4.2 Example. Now suppose t $0 < r _ { 1 } \leq r _ { 2 } \leq . . . < 1$ an $\Sigma ( 1 -$ $r _ { j } ) < \infty$ We claim that one can choose $\theta _ { j }$ j such tha $a _ { j } = r _ { j } e ^ { i \theta _ { j } ^ { - } }$ is an interpolation sequence. Let $E _ { k } = \big \{ r _ { i } ; ~ 2 ^ { - ( k + \bar { 1 } ) } \le 1 - r _ { j } < \bar { 2 } ^ { - k } \big \}$ and let $\pmb { c _ { k } }$ be its cardinality. Then $\textstyle \sum _ { k } 2 ^ { - k } c _ { k } ^ { \phantom { - } } < \infty$ . Notice that c points always can be distributed into two boxes so that no box contains more than $_ { c / 2 + 1 / 2 }$ points. Now fix a k. We can choose poin $a _ { j } = r _ { j } e ^ { i \theta _ { j } } , r _ { j } \in E _ { k }$ , such that the union of all $B _ { k , \ell }$ t that are contained in the same $Q _ { k ^ { \prime } , \ell ^ { \prime } }$ contains at most $2 ^ { - k ^ { \prime } } \mathbf { c } _ { k } + \textstyle \sum _ { i = 1 } ^ { k ^ { \prime } } 2 ^ { - i }$ points. In fact, first arrange the points so that at most ${ \bf c } _ { k } / 2 + 1 / 2$ of them lie in eac $Q _ { 0 , \ell ^ { \prime } } , \ell ^ { \prime } = 0 , 1$ ; then proceed so that at most $( \mathbf { c } _ { k } / 2 + 1 / 2 ) / 2 + 1 / 2$ points occur in each $Q _ { 1 , \ell ^ { \prime } }$ and so on. Let $\boldsymbol { \tau } = \sum \delta _ { \boldsymbol { a } , \boldsymbol { j } }$ and $\pmb { \mu } = ( \pmb { 1 } - | \pmb { z } | ) \tau$ If now $Q _ { k _ { 0 } , \ell _ { 0 } }$ is a fixed cube, then 

$$
\mu (Q _ {k _ {0}, \ell_ {0}}) \sim \sum_ {k = k _ {0}} ^ {\infty} 2 ^ {- k} \sum_ {B _ {k, \ell} \subset Q _ {k _ {0}, \ell_ {0}}} \tau (B _ {k, \ell}) \leq \sum_ {k = k _ {0}} 2 ^ {- k} (\mathrm{c} _ {k} 2 ^ {- k _ {0}} + 1) \leq C 2 ^ {- k _ {0}}.
$$

We leave it as an exercise to verify that one also can arrange things so that the sequence becomes separated and hence an interpolation sequence. A simple way to do this is instead just to distribute ${ \pmb { a } } _ { j }$ in $B _ { k , \ell }$ with positive e when for example k is odd and with negative $\pmb { \ell }$ when k is even. Furthermore, if the points in each box are appropriately spread out, the sequence will be separated. 

We now shall consider another interpretation of condition (4.2). If we write $d \mu ( \zeta ) = ( 1 - | \zeta | ^ { 2 } ) d \nu ( \zeta )$ where dv is another positive (possibly infinite) measure, then the condition become $\begin{array} { r } { \int _ { U } K ( \zeta , z ) d \nu \leq C } \end{array}$ where 

$$
K (\zeta , z) = \frac {(1 - | z | ^ {2}) (1 - | \zeta | ^ {2})}{| 1 - \bar {\zeta} z | ^ {2}}.
$$

By the proof of Lemma 3.2 $\kappa ( \zeta , z )$ is of the same size as the Green kernel away from the singularit $\zeta = z$ . Thus $\kappa ( \zeta , z )$ can be seen as a regularization of the Green kernel, and condition (4.2) then says that a regularization of $\pmb { d \nu }$ can be written as the Laplacian of a bounded function. (For measures related to the interpolation theorem, this is the content of condition (3.1).) This point of view leads to a simple proof of the following inequality for Carleson measures. 

4.3 Theorem (Carleson's Inequality). Suppose that $\pmb { \mu }$ is a positive measure in U. Then $\pmb { \mu }$ is a Carleson measure if and only if 

$$
\int_ {U} | f (\zeta) | ^ {p} d \mu (\zeta) \leq C \| f \| _ {H ^ {p}} ^ {p}, \quad f \in H ^ {p}, p > 0.\tag{4.3}
$$

Clearly, (4.3) holds for al ${ \pmb p } > { \pmb 0 } \mathrm { i } { \pmb f }$ it holds for some fixed $\pmb { p }$ since we can divide out the zeros and then take arbitrary ${ \pmb p } ^ { \prime } { \pmb t } { \bf h }$ roots. In view of Theorem 1.7 in Ch. 6, it also holds for $h ^ { p }$ if $\pmb { p } > 1$ (though only with a constant that depends on ${ \pmb p } )$ . In Chs. 8 and 9 Carleson measures occur, but only as measures satisfying (4.3). 

Proof. First suppose that u $\pmb { \mu }$ atisfies (4.3) for $\pmb { p } = 2$ Since $\zeta \mapsto ( 1 - \zeta \bar { z } ) ^ { - 1 }$ is analytic for $z \in U$ , it follows that (4.2) holds and therefore $\pmb { \mu }$ is a Carleson measure according to Proposition 4.1. 

Conversely, assume that p is a Carleson measure. It is enough to show the inequality for sa $\pmb { p } = 1$ and $f \in A ( U )$ that are smooth up to the boundary. By Proposition 4.1 

$$
M \mu (z) = - \int_ {U} \frac {1 - | z | ^ {2}}{| 1 - \bar {\zeta} z | ^ {2}} d \mu (\zeta)
$$

is a bounded function $- C \leq M \mu \leq 0$ and C $C ^ { \infty }$ in U. Moreover, a straightforward computation shows that it is subharmonic and, more precisely, 

$$
\frac {1}{4} \Delta M \mu (z) = \int_ {U} \frac {1 - | \zeta | ^ {2}}{| 1 - \bar {\zeta} z | ^ {4}} d \mu (\zeta).
$$

By formula (2.6) in Ch. 8 (applied to the disk $D ( \boldsymbol { \mathbf { 0 } } , \pmb { r } )$ and letting r increase to 1) we get 

$$
\int_ {U} (1 - | z | ^ {2}) | f (z) | \Delta M \mu (z) d \lambda (z) \leq C \| f \| _ {H ^ {1}}.
$$

In view of Fubini's theorem it is therefore enough to show that 

$$
| f (\zeta) | \leq C \int_ {U} \frac {(1 - | \zeta | ^ {2}) (1 - | z | ^ {2})}{| 1 - \bar {\zeta} z | ^ {4}} | f (z) | d \lambda (z).\tag{4.4}
$$

However, for an $h \in A ( U ) \cap C ^ { 1 } ( { \overline { { U } } } )$ 

$$
h (\zeta) = \frac {2}{\pi} \int_ {U} \frac {(1 - | z | ^ {2}) h (z) d \lambda (z)}{(1 - \bar {z} \zeta) ^ {3}}, \quad \zeta \in U;
$$

see, e.g., Exercise 15 in Ch. 3. Hence (4.4) follows by takin $h ( z ) =$ $f ( z ) / ( 1 - \bar { \zeta } z )$ □ 

4.4 Remark. The inequality (4.4) is true for any positive subharmonic u instead of $\vert f \vert$ 1. In fact, if $\phi ( z ) = \phi _ { \zeta } ( z ) = ( \zeta - z ) / ( 1 - \bar { z } \zeta )$ then $\pmb { u } \circ \phi ^ { - 1 }$ is subharmonic and hence 

$$
u \circ \phi^ {- 1} (0) \leq C \int_ {| w | <   \epsilon} u \circ \phi^ {- 1} (w) d \lambda (w);
$$

and so we get that 

$$
u (\zeta) \leq C \int_ {| \phi (z) | <   e} \frac {(1 - | z | ^ {2}) ^ {2}}{| 1 - \bar {\zeta} z | ^ {4}} u (z) d \lambda (z).
$$

However, in the se $| \phi ( z ) | < \epsilon , 1 - | \zeta | \sim 1 - | z |$ nd hence (4.4) follows. 

## Supplementary Exercises

Exercise 1. Show that $f \in A ( U )$ is in N if and only if $\scriptstyle f = g / h$ for some $f , g \in H ^ { \infty }$ where h is nonvanishing. 

Exercise 2. Show that N is in fact a linear space. 

Exercise 3. Suppose tha $f \in A ( U )$ . Show tha $f \in H ^ { p } , 0 < p \leq \infty$ if and only if there is a harmonic u in U such that $| f ( z ) | ^ { p } \leq u ( z )$ . Also show that if there is some harmonic majorant, then there is at least one ${ \pmb u } _ { f }$ . Finally, show that $\| f \| _ { H ^ { p } } = { \pmb u } _ { f } ( 0 )$ 

Exercise 4. Suppose tha $f \in A ( U )$ ). Show tha $\pmb { f } \in \mathcal N$ f and only if $\log ^ { + } | f |$ has a harmonic majorant. 

Exercise 5. Show that the polynomials are dense in $H ^ { p } , p > 0$ 

Exercise 6. Suppose that $f \in A ( U )$ Show that f is a Blaschke product if and only i $\begin{array} { r } { \operatorname* { l i m } _ { r \nearrow 1 } ( 1 / 2 \pi ) \int | \log | f ( r e ^ { \mathsf { i } \theta } ) \big | | d \theta = 0 . } \end{array}$ 

Exercise 7. Suppose tha $f \in A ( U )$ and R $\pmb { f } > 0$ . Show that f is an outer function. Hint: Notice that arg f is bounded. 

Exercise 8. Show tha $f ( z ) = ( 1 - z ) ^ { - 1 } \log ( 1 - z )$ in H $H ^ { p }$ or all $0 < p < 1$ and that f has unbounded Taylor coefficients. 

Exercise 9. Suppose tha $\pmb { f } \in \mathcal N$ and $f ^ { * } \in L ^ { 1 } ( T )$ Does it follow that ${ \mathcal { F } } f ^ { * } ( n ) = 0$ for $n < 0 ?$ Answer: No!) 

Exercise 10. Suppose tha $\pmb { f } \in \mathcal N$ Show that $f \in \mathcal { N } ^ { + }$ f and only if 

$$
\lim \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} | f (r e ^ {i \theta}) | d \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log^ {+} | f ^ {*} (e ^ {i \theta}) | d \theta .
$$

Hint: Compare to Exercise 11 in Ch. 6. 

Exercise 11. Suppose tha $0 < r < s < \infty$ Show that the inclusions $\mathcal { N } \supset H ^ { r } \supset H ^ { s } \supset H ^ { \infty }$ are proper. 

Exercise 12. Suppose that $f \in A ( U )$ nd that $f ( U )$ s not dense in C. Show tha $f ^ { * } = \operatorname* { l i m } f _ { r }$ xists for a.e. 0. 

Exercise 13. Suppose that K is a compact proper subset of T. Prove that each $f \in C ( K )$ an be approximated uniformly by analytic polynomials. Hint: Use the Hahn-Banach theorem. 

Exercise 14. Show that i $f \in \mathcal { N } ^ { + }$ and $1 / f \in \mathcal { N } ^ { + }$ then f is an outer function. 

Exercise 15. Show that if $f , g \in H ^ { p }$ nd If $\left| f \right| \leq \left| g \right|$ hen I $| M _ { f } | \leq | M _ { g } |$ and $| Q _ { f } | \leq | Q _ { g } |$ 

Exercise 16. Show that i $f \in \mathcal { N } ^ { + }$ , then 

$$
\log | f (0) | \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \log | f ^ {*} | d t,\tag{4.5}
$$

with equality if and only if $M _ { f }$ is constant. 

Exercise 17. Suppose that $\pmb { f } \in \mathcal N$ nd (4.5) holds. Does it follow that $f \in \mathcal { N } ^ { + } ?$ 

Exercise 18. Show Theorem 2.3 without referring to Theorem 2.1: Since trivially $\mathcal { P } ( g ) \subset M _ { g } H ^ { 2 }$ we have to prove the opposite inclusion. Since $\| M _ { g } f - g p \| _ { H ^ { 2 } } = \| \hat { f } - Q _ { g } p \| _ { H ^ { 2 } }$ 2, it is enough to show tha $\mathcal { P } ( g ) = H ^ { 2 }$ if $\pmb { \mathscr { g } }$ is outer. If $h \perp \mathcal { P } ( g )$ , then 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} g ^ {*} \bar {h} ^ {*} \mathrm{e} ^ {- i n t} d t = 0, \quad n \leq 0,
$$

and therefor $g ^ { * } { \bar { h } } ^ { * } = k ^ { * }$ or some $\smash { \pmb { k } } \in \ H ^ { 1 }$ However, since g is outer, $k / g \in \mathcal { N } ^ { + }$ and $( k / g ) ^ { * } = \acute { h } ^ { * } \in L ^ { 2 } ( T )$ and therefore $k / g \in H ^ { 2 }$ . It now follows tha $h ^ { \ast }$ is constant and hence $h = 0$ since otherwise $g \in H ^ { 2 }$ and $\boldsymbol { \mathscr { f } } \boldsymbol { g } ^ { * } = \boldsymbol { \mathbf { 0 } }$ which would imply that g were divisible by z. 

Exercise 19. Show Theorem 2.3 fo $1 < p <$ oo instead of just $\pmb { p } = \pmb { 2 }$ Hint: Recall Theorem 2.3 in Ch. 6. 

Exercise 20. Show directly that any interpolation sequence must be the zero set of some bounde $\pmb { f } \not \equiv \mathbf { 0 }$ 

Exercise 21. Show that if $\alpha , \beta \in U$ have given modulii, the $\lvert \alpha - \beta \rvert / \lvert 1 -$ $\bar { \alpha } \beta |$ is minimal if and only if they lie on the same radius. 

Exercise 22. Let T be the operator in the proof of the necessity part of the interpolation theorem. Show that Ke $T = \{ g B ; \ g \in H ^ { \infty } \}$ , where $\pmb { B }$ is the Blaschke product with zeros ${ \pmb { a } } _ { j }$ 

Exercise 23. Show that the sequenc $r _ { k } = 1 - 1 / k ^ { 2 }$ is not separated. Does it satisfy (3.2)? 

Exercise 24. Suppose that $\pmb { a } _ { j }$ s a sequence in U with no limit points and $\beta \in l ^ { \infty }$ . Show that if there is som $f \in H ^ { \infty }$ ° that interpolate $\beta$ 3 i ${ \pmb { a } } _ { j }$ then it is unique if and only if $\sum 1 - | a _ { j } | = \infty$ 

Exercise 25. Show (4.1). Hint: Notice that 1 $\left| 1 ~ \dots ~ r _ { a } \mathrm { e } ^ { - i \theta _ { 1 } } r _ { 2 } \mathrm { e } ^ { i \theta _ { 2 } } \right|$ is the Euclidean distance betwee $r _ { 1 } r _ { 2 } \mathbf { e } ^ { \mathbf { i } \left( \pmb { \theta } _ { 2 } - \pmb { \theta } _ { 1 } \right) }$ and the point 1. 

Exercise 26. Let $\mu$ e a finite measure in U. Show that one can rearrange the mass on each leve $\{ 2 ^ { - ( k + 1 ) } \leq | z | < 2 ^ { - k } \} = \cup _ { \ell } B _ { k , \ell }$ so that the new measure is a Carleson measure. 

Exercise 27. Fill in the details in the construction in Example 4.2. 

Exercise 28. Let $M f$ e Hardy-Littlewood's maximal function; see Section 1 in Ch. 6. Use Carleson's inequality to prove that 

$$
\int_ {T} | M f ^ {*} | ^ {p} d \theta \leq C \| f \| _ {H ^ {p}} ^ {p}\tag{4.6}
$$

fo $\textbf { \em p } > \textbf { 0 }$ The same holds fo $h ^ { p }$ p i $\nu > 1$ . Hint: First prove it for $\tilde { M }$ instead of M. Choose a piecewise $C ^ { 1 }$ urve $\theta \mapsto r ( \theta ) \mathbf { e } ^ { i \theta }$ such that $| f ( r ( \theta ) e ^ { i \theta } ) | ~ \geq ~ 1 / 2 \tilde { M } f ( e ^ { i \theta } )$ <sub>.</sub> Define a measure on this curve so that the measure of any segment is precisely the <sup>length</sup> <sup>of</sup> <sup>its</sup> <sup>projection</sup> <sup>onto</sup> $\mathbf { \Omega } ^ { \pmb { T } } .$ Then this measure is a Carleson measure if it is considered as a measure in U. Now Carleson's inequality implies (4.6). 

The hyperbolic distance $\mathbf { \Gamma } _ { d ( z , w ) }$ between the points z and w in U is defined in the following way: 

$$
d (0, z) = d (z, 0) = \frac {1}{2} \log \frac {1 + | z |}{1 - | z |},
$$

and 

$$
d (z, w) = d (0, \phi_ {z} (w)).
$$

Exercise 29. Show that $\mathbf { \Gamma } _ { d ( z , w ) }$ s well defined for al $z , w \in U$ , that $d ( z , w ) = d ( w , z )$ ), and that 

$$
d (z, w) = d (\phi (z), \phi (w))
$$

for any $\phi$ that is either an automorphism or the conjugate of some automorphism of $\pmb { U }$ 

A hyperbolic line in U is the intersection of U with a circle in C that intersects $_ { \pmb { T } }$ orthogonally. Thus, hyperbolic lines through the origin are just ordinary lines. 

Exercise 30. Show that through each disjoint pair of points there is one and only one hyperbolic line. 

Exercise 31. Show that all automorphisms and their conjugates map (hyperbolic) lines onto (hyperbolic) lines. 

Exercise 32. Show that 

$$
d (z, w) \leq d (z, z ^ {\prime}) + d (z ^ {\prime}, z)
$$

with equality if and only if $z , z ^ { \prime }$ , and w are consecutive points on the same hyperbolic line. 

Exercise 33. Show that there are constants c and C such that 

$$
\frac {1}{C} d (z, w) \leq \left| \frac {z - w}{1 - \bar {z} w} \right| \leq C d (z, w),
$$

for all $z , w$ such that ${ \pmb d } ( { \pmb z } , { \pmb w } ) < { \pmb c } .$ 

The unit disk with this geometry provides a model for non-Euclidean geometry. In fact, all of the Euclidean axioms hold except the axiom of parallels. 

Exercise 34. Show that through any point outside some given hyperbolic line there are infinitely many lines that do not intersect the given line. 

## Notes

We recommend (D] and [G] for further results and references. 

The key to the HP-theory here is Theorem 1.1. There is an analogous result in the upper half-plane. Instead of Theorem 1.1, one can rely on the fact that $1 f 1 ^ { p }$ is subharmonic for al ${ \pmb p } > { \bf 0 }$ . There is a generalization of the Hr-theory to the upper half-space $\mathbb { R } ^ { n + 1 }$ ' fo $p > ( n - 1 ) / n$ , but then there is no analogue to Theorem 1.1. This theory instead is based on subharmonicity; see (S]. 

Theorem 1.1 is due to F. Riesz, 1923, and the main theorem (Theorem 1.8) is due to Smirnoff, 1929. See [D] for more historical remarks. 

Theorems 2.1 and 2.3 are due to Beurling, 1949. These theorems have been generalized by Gamelin to ${ \pmb p } > { \bf 0 } ;$ see TAMS, vol. 124 (1966), 158-167. See also Exercise 19. 

The interpolation theorem (Theorem 3.1) was proved by Carleson in 1958. The hard direction is to prove that (3.1) is sufficient. The explicit proof given here was discovered by Jones (Acta. Math., vol. 150 (1983), 137-152). 

There is a generalization of the interpolation theorem (Theorem 3.1) to $H ^ { p } , p > 0$ see [D]. 

If the sequence $\mathbf { c } _ { \pmb { k } }$ k in Example 4.2 satisfi $\sum c _ { k } ^ { 2 } 2 ^ { - k } < \infty$ which is more restrictive than the Blaschke condition, then for almost all choices of $\theta _ { k }$ (interpreted in an appropriate sense) $a _ { k } = r _ { k } e ^ { i \theta _ { k } }$ is an interpolation sequence; see Rudowicz, Bull. London Math. Soc., vol 26 (1994), 160-164. 

The proof given here of Carleson's inequality (Theorem 4.3) is due to Berndtsson. The underlying idea that essentially all Carleson measures are of the form $( 1 - | \zeta | ) \Delta \phi ,$ where $\pmb { \phi }$ s a bounded subharmonic function, is from Proc. Univ. of Maryland 1985--86, Springer-Verlag (1987). The usual proof of Carleson's inequality proceeds via an $\scriptstyle { { \cal L } ^ { p } } ( T )$ )-estimate for the Hardy-Littlewood maximal function. Incidentally, this estimate follows quite easily from Carleson's inequality; see Exercise 28. 

# Ideals and the Corona Theorem

## §1. Ideals in A(S2)

We begin with 

1.1 Theorem. $H f g _ { 1 } , \ldots , g _ { n } \in A ( \Omega )$ ave no common zeros in $\Omega _ { i }$ , then there are $u _ { 1 } , \ldots , u _ { n } \in A ( \Omega )$ such that $\begin{array} { r } { \sum _ { 1 } ^ { n } g _ { j } u _ { j } = 1 } \end{array}$ 

One can obtain Theorem 1.1 quite easily from Weierstrass' and Mittag-Leffier's theorems (see Exercise 1), but we will give a proof ttlat relies on the existence of solutions to the inhomogenous Cauchy-Riemann equation (Theorem 2.3 in Ch. 3). The advantage is that one obtains estimates of the solution $( u _ { 1 } , \ldots , u _ { n } )$ if one can solve th $\partial / \partial { \bar { z } } .$ -equation with estimates. This will be used in the proof of the corona theorem in the next section. 

Proof of Theorem 1.1. Consider $g = ( g _ { 1 } , \ldots , g _ { n } )$ s a row matrix and $u = ( u _ { 1 } , \ldots , u _ { n } ) ^ { t }$ as a column matrix (thus t denotes transpose). We are looking for an analytic u such that $\mathbf { \nabla } _ { \mathbf { \pmb { g } } \pmb { u } } = 1$ . If $\begin{array} { r } { | g | ^ { 2 } = \sum | g _ { j } | ^ { 2 } } \end{array}$ and 

$$
\gamma = \frac {\bar {g} ^ {t}}{| g | ^ {2}},
$$

then $\gamma \in C ^ { \infty } ( \Omega )$ ) an $g \gamma = 1$ 1. We then want to modify $\gamma$ to be an analytic solution, and to this end we set 

$$
\boldsymbol {u} = \gamma + w g ^ {t},
$$

where w is an antisymmetri $( n \times n ) – \mathbf { m a t r i x } , \mathrm { i . e . , } w ^ { t } = - w$ Since $g w g ^ { t }$ is a scalar (a 1 x 1-matrix), $g w g ^ { t } = ( g w g ^ { t } ) ^ { t } = g w ^ { t } g ^ { t } = - g w g ^ { t }$ which gives $g w g ^ { t } = 0$ , and hence u solves $\mathbf { \nabla } _ { \mathbf { \pmb { g } } \pmb { u } } = \mathbf { 1 }$ . If w is now an antisymmetric solution to 

$$
\frac {\partial w}{\partial \bar {z}} = \left(\left(\frac {\partial \gamma}{\partial \bar {z}} \bar {g}\right) ^ {t} - \frac {\partial \gamma}{\partial \bar {z}} \bar {g}\right) \frac {1}{| g | ^ {2}} = F\tag{1.1}
$$

$( \partial / \partial { \bar { z } }$ f course acts componentwise on matrices; observe that the righthand side in (1.1) is antisymmetric), then 

$$
\begin{array}{r l} & {\frac {\partial u}{\partial \bar {z}} = \frac {\partial \gamma}{\partial \bar {z}} + \frac {\partial w}{\partial \bar {z}} g ^ {t} = \frac {\partial \gamma}{\partial \bar {z}} + \bar {g} ^ {t} \left(\frac {\partial \gamma}{\partial \bar {z}}\right) ^ {t} g ^ {t} \frac {1}{| g | ^ {2}} - \frac {\partial \gamma}{\partial \bar {z}}} \\ & {\qquad = \bar {g} ^ {t} \frac {\partial}{\partial \bar {z}} (g \gamma) ^ {t} / | g | ^ {2} = \bar {g} ^ {t} \frac {\partial 1}{\partial \bar {z}} \frac {1}{| g | ^ {2}} = 0,} \end{array}
$$

and hence u is in fact an analytic solution as desired. 

Let 

$$
\left[ g _ {1}, \dots , g _ {n} \right] = \left\{\sum_ {1} ^ {n} v _ {j} g _ {j}; v _ {j} \in A (\Omega) \right\}
$$

denote the ideal i $A ( \Omega )$ generated by $g _ { 1 } , \ldots , g _ { n }$ . Theorem 1.1 then says that $\left[ g _ { 1 } , \ldots , g _ { n } \right] = \left[ 1 \right] = A ( \Omega )$ ) if (and only if) $g _ { 1 } , \ldots , g _ { n }$ have no common zeros. 

1.2 Corollary. For given h $\boldsymbol { h } _ { 1 } , \ldots , \boldsymbol { h } _ { n } \in A ( \Omega )$ there is a $\phi \in A ( \Omega )$ such that 

$$
[ h _ {1}, \dots , h _ {n} ] = [ \phi ].
$$

Thus, each finitely generated ideal in A(Q) is a principal ideal. 

Proof. According to Weierstrass' theorem there is $\phi \in { \cal A } ( \Omega )$ that has zeros with right multiplicities exactly where all $\pmb { h } _ { j }$ have common zeros (this is a set with no limit points unless all $\pmb { h } _ { j }$ vanish on some component). However, then the functions $g _ { j } = h _ { j } / \phi$ have no common zeros, and hence by Theorem 1.1 there a $\pmb { \mathscr { u } } _ { j }$ uj such th $\sum u _ { j } h _ { j } / \phi = 1$ 1, i.e $\sum u _ { j } h _ { j } = \phi$ and therefor $\phi \in [ h _ { 1 } , \ldots , h _ { n } ]$ ]. Since $h _ { j } \in [ \phi ]$ for each j, the corollary is proved. 0 

## §2. The Corona Theorem

Suppose tha $g _ { 1 } , . . . , g _ { h } \in H ^ { \infty } = H ^ { \infty } ( U )$ nd there are $u _ { j } \in H ^ { \infty }$ such that $\sum g _ { j } u _ { j } = 1$ Then by Cauchy-Schwarz' inequality, $\sum | g _ { j } | ^ { 2 } \geq \delta ^ { 2 }$ , where $1 / \delta = { \sqrt { n } }$ axi II uj II H= Conversely, we have 

2.1 The Corona Theorem. Suppose that $g _ { 1 } , \ldots , g _ { n } \in H ^ { \infty }$ and there is a $\delta > 0$ such that 

$$
\sum_ {1} ^ {n} | g _ {j} | ^ {2} \geq \delta^ {2}.\tag{2.1}
$$

Then there ar $u _ { 1 } , \ldots , u _ { n } \in H ^ { \infty }$ such that 

$$
\sum g _ {j} u _ {j} = 1.
$$

The corona theorem was stated as a conjecture in the 1940s in connection with the study of Banach algebras (this is where the name "corona theorem" originates). It was first proved by Carleson in 1961, and a different proof based on functional analysis was found by Hormander in 1967. Around 1980 this proof was simplified by Wolff. The proof we give here is a slight modification of Wolff's proof. 

To begin with, one can reduce to 

2.2 Proposition. There is $C _ { \delta , n } > 0$ uch that if $g _ { 1 } , . . , g _ { n } \in H ^ { \infty } \cap C ^ { \infty } ( \overline { { U } } )$ and $\delta \ \le \ | { \pmb g } | \ \le \ 1$ then there are $u _ { j } ~ \in ~ H ^ { \infty }$ with $| u | \le C _ { \delta , n }$ such that $\begin{array} { r } { \sum g _ { j } u _ { j } = 1 } \end{array}$ 

Proof that Proposition 2.2 Implies Theorem 2.1. In fact, we mayassume tha $\delta \ < \ | { \pmb g } | \ \le \ 1$ in the corona theorem. Then $\begin{array} { r } { g ^ { r } ( z ) \ = \ g ( r z ) } \end{array}$ satisfies the assumptions in Proposition 2.2, and therefore we get analytic$\pmb { u } ^ { \pmb { r } }$ with $| u ^ { r } | \leq C _ { \delta , n }$ and $\begin{array} { r } { g ^ { r } u ^ { r } = \sum g _ { j } ^ { r } u _ { j } ^ { r } = 1 } \end{array}$ . Sinc $\lbrace u ^ { r } \rbrace _ { r < 1 }$ is a normalfamily (Proposition 1.7 in Ch. 2), we can extract a-convergent subsequence$u ^ { r _ { j } } \to u$ when $r _ { j } \nearrow 1$ hen of course J $| u | \leq C _ { \delta , n }$ and $\mathbf { \nabla } g \mathbf { \mathfrak { u } } = 1$ , and thus thecorona theorem follows. 口

In what follows we therefore may assume that g satisfies the hypotheses in Proposition 2.2. We shall reformulate it as a $\partial / \partial { \bar { z } }$ problem; but in order to give the precise statement, we need the following formalism. Suppose that $\partial V / \partial { \bar { z } } = f , V \in C ^ { \infty } ( \overrightarrow { U } )$ and v $\begin{array} { r } { \mathbf { \nabla } { \boldsymbol { v } } = \mathbf { \nabla } V | _ { \mathbf { r } } } \end{array}$ Then, by Stokes' theorem ((1.5) in Ch. 1), 

$$
2 i \int_ {U} f h d \lambda = \int_ {T} v h d z, \quad \forall h \in A (U) \cap C ^ {\infty} (\overline {{U}}).\tag{2.2}
$$

If $f \in L ^ { 1 } ( U ) , \upsilon \in L ^ { 1 } ( T )$ (or $v \in \mathcal { M } ( T ) )$ and (2.2) holds, one says that v solves the $\partial / \partial { \bar { z } }$ equation on the boundary and writes 

$$
\overline {{{\partial}}} _ {b} v = f.
$$

Note that $\overline { { \partial } } _ { b }$ is linear, and tha $\overline { { \partial } } _ { b } a v \ = \alpha f$ if a $\in \ A ( U ) \cap C ^ { \infty } ( { \overrightarrow { U } } )$ and $\widehat { \partial } _ { b } \boldsymbol { v } = f$ To be precise, $\overline { { \partial } } _ { b } \upsilon$ defines an element in the quotient space 

$$
L ^ {1} (U) / \left\{g \in L ^ {1} (U); \int_ {U} g h d \lambda = 0 \quad \forall h \in A (U) \cap C ^ {\infty} (\overline {{U}}) \right\}.
$$

We claim that if, for example $f \in C ^ { \infty } ( { \overline { { U } } } )$ and $\overline { { { \partial } } } _ { b } v = f ;$ then $^ { \pmb { v } }$ is the restriction to the boundary of a unique solution V to $\partial V / \partial \bar { z } = f$ In fact, let W be an arbitrary solution in $C ^ { \infty } ( { \bar { U } } )$ ) to $\partial W / \partial \bar { z } = f$ (such a solution always exists; however, the reader may just as well assume that f is smooth in a $\pmb { f }$ neighborhood o $\boldsymbol { \overline { { v } } } ;$ ; see also Exercise 10). I ${ \pmb w } = { \pmb W } | _ { \pmb { T } }$ T, the $\overline { { \partial } } _ { b } ( \pmb { \nu } - \pmb { w } ) = \pmb { 0 }$ which means in particular that $\begin{array} { r } { \int _ { T } ( v - w ) z ^ { n } d z = 0 , \ n = 0 , 1 , 2 , \ldots , \mathrm { i . e . } } \end{array}$ , all negative Fourier coefficients $\mathbf { \nabla } \pmb { v } - \mathbf { \nabla } \pmb { w }$ vanish; and therefor $\mathbf { \nabla } \pmb { v } - \mathbf { \nabla } \pmb { w }$ is the boundary values of an analytic functio $H \in H ^ { 1 }$ i. However, then v is the boundary values of the functio $V = W + H$ that solve $\partial V / \partial { \bar { z } } = f$ 

We shall use the following weak formulation of th $\hat { \partial } _ { \dot { \ O } }$ equation. 

2.3 Proposition. Suppose that $f \in C ^ { \infty } ( { \overline { { U } } } )$ . The equation $\bar { \partial } _ { \mathfrak { d } } \mathfrak { v } = \mathfrak { f }$ has a solution v with $\| \pmb { v } \| _ { L ^ { \infty } } \leq C$ if and only if 

$$
\left| 2 \int_ {U} f h d \lambda \right| \leq C \int_ {T} | h | d \theta , \quad h \in A (U) \cap C ^ {\infty} (\overline {{U}}).\tag{2.3}
$$

Proof. Suppose that (2.3) holds; for (the restriction to $_ { \pmb { T } }$ of) $h \in A ( U ) \cap$ $C ^ { \infty } ( { \overline { { U } } } )$ , let 

$$
\Lambda h = 2 i \int_ {U} f h d \lambda .
$$

Then $\begin{array} { r } { | \Lambda h | \le C \int _ { T } | h | d \theta } \end{array}$ O and by the Hahn-Banach theorem, A can be extended to a bounded linear functional o $L ^ { 1 } ( T )$ with norm $\le c$ . Hence there is an $\pmb { \alpha } \in L ^ { \infty } ( T )$ such that $\| \pmb { \alpha } \| _ { L ^ { \infty } } \leq C$ and 

$$
2 i \int_ {U} f h d \lambda = \Lambda h = \int_ {T} h a d \theta , \quad h \in A (U) \cap C ^ {\infty} (\overline {{{U}}}).
$$

If now ${ \pmb v } ( z ) = - i \bar { z } { \pmb a } ( z )$ then $\left( \mathbf { c f . ~ } ( 2 . 2 ) \right) \overline { { \partial } } _ { b } v = f$ The converse is trivial and we leave it as an exercise. 0 

So far we only have made a preliminary reduction (Proposition 2.2) and expressed it in terms of a system of $\mathbf { \widetilde { \partial } } _ { \mathbf { \delta } \mathbf { b - e q u a t i o n s } }$ s. The next theorem due to Wolff is in fact the heart of the matter. 

2.4 Theorem. There is a $C > 0$ uch that if 0 $\phi , f \in C ^ { \infty } ( { \overline { { U } } } ) , \phi r \mathbf { e } a l , | \phi | \leq 1$ 

$$
\left| f \right| ^ {2} \leq \Delta \phi ,\tag{2.4}
$$

and 

$$
\left| \frac {\partial f}{\partial z} \right| \leq \Delta \phi ,\tag{2.5}
$$

then there is a solution $v \in L ^ { \infty } ( T )$ to $\overline { { \partial } } _ { b } v = f$ with $\left\{ \left| \pmb { v } \right| \right| _ { L ^ { \infty } } \leq C$ 

Proof of Proposition 2.2. If $\gamma = \bar { g } ^ { t } / | g | ^ { 2 }$ then $\gamma \in C ^ { \infty } ( \overline { { U } } ) , g \gamma = 1$ 1, and $| \gamma | \leq 1 / \delta$ . Assume that we can find an (antisymmetric) solution <sub>to</sub> 

$$
\overline {{{{\partial}}}} _ {b} w = \left(\left(\frac {\partial \gamma}{\partial \bar {z}} \bar {g}\right) ^ {t} - \frac {\partial \gamma}{\partial \bar {z}} \bar {g}\right) \frac {1}{| g | ^ {2}} = F
$$

such that $w \in L ^ { \infty } ( T )$ and $| w | \le C _ { \delta , n } ^ { \prime }$ where $C _ { \delta , n } ^ { \prime }$ depends only on 6 and n. If $\textbf { \em u } = \boldsymbol { \gamma } + w \boldsymbol { g } ^ { t }$ , then (as before $\overline { { { \partial } } } _ { b } u \ : = \ : 0 , \ : g u \ : = \ : 1$ on $\pmb { T } _ { : }$ and $| u | \le 1 / \delta + C _ { \delta , n } ^ { \prime } = C _ { \delta , n }$ n. However, then u is the boundary values of a $U \in H ^ { 1 }$ and since $\| u \| _ { L ^ { \infty } } \leq C _ { \delta , n } , U$ is actually in $H ^ { \infty }$ and $\| U \| _ { H ^ { \infty } } \leq C _ { \delta , n }$ Finally, $g U \equiv 1$ since $g U - 1 \in H ^ { \infty }$ and the equality holds on $\pmb { T }$ 

Thus, we have to solve $\overline { { \partial } } _ { b } w = F$ with $L ^ { \infty } ( T )$ -control of the solution. Note that 

$$
\frac {\partial \gamma}{\partial \bar {z}} = \frac {\partial}{\partial \bar {z}} | g | ^ {- 2} \bar {g} = - 2 \frac {(g \cdot \bar {g} ^ {\prime}) \bar {g}}{| g | ^ {4}} + \frac {\bar {g} ^ {\prime}}{| g | ^ {2}},
$$

and therefore $| \partial \gamma / \partial { \bar { z } } | \lesssim | g ^ { \prime } |$ , which implies that 

$$
| F | ^ {2} \lesssim | g ^ {\prime} | ^ {2} \sim \Delta | g | ^ {2}.
$$

Here, $" \lesssim '$ means "less than or equal to $\mathbf { \mathit { C } } _ { \delta , n }$ n time $\cdots ^ { n }$ where $C _ { \delta , n }$ depends only on n and 6. By a similar computation one finds that 

$$
\left| \frac {\partial F}{\partial z} \right| \lesssim \left| \frac {\partial \gamma}{\partial \bar {z}} \right| | g ^ {\prime} | + \left| \frac {\partial^ {2} \gamma}{\partial z \partial \bar {z}} \right| \lesssim | g ^ {\prime} | ^ {2} \sim \Delta | g | ^ {2}.
$$

Therefore, Proposition 2.2 follows from Theorem 2.4 with 1 $| g | ^ { 2 } = \phi$ 

What remains is to prove Theorem 2.4, and to this end we will apply the following simple but useful lemma. 

2.5 Lemma. $I f g , \psi \in C ^ { \infty } ( \overline { { U } } )$ , 0 real, and g is analytic, then 

$$
\frac {1}{2} \int_ {U} (1 - | z | ^ {2}) (\Delta \psi) | g | e ^ {\psi} \leq \int_ {T} | g | e ^ {\psi} d \theta ,\tag{2.6}
$$

$$
\int_ {U} (1 - | z | ^ {2}) (\Delta \psi) | g | \leq 4 e \| \psi \| _ {L ^ {\infty} (U)} \int_ {T} | g | d \theta ,\tag{2.7}
$$

and 

$$
\frac {1}{2} \int_ {U} (1 - | z | ^ {2}) \frac {| g ^ {\prime} | ^ {2}}{| g |} \leq \int_ {T} | g | d \theta .\tag{2.8}
$$

The inequality (2.7) means that $( 1 - | z | ^ { 2 } ) \Delta \psi$ is a Carleson measure; cf. Section 4 in Ch. 7. 

Proof. First suppose that $\pmb { g } \equiv 1$ . Then 

$$
\begin{array}{r l} & {\frac {1}{4} \int_ {U} (1 - | z | ^ {2}) \Delta \psi e ^ {\psi} \leq \int_ {U} (1 - | z | ^ {2}) \left(\frac {\partial^ {2} \psi}{\partial z \partial \bar {z}} + \left| \frac {\partial \psi}{\partial z} \right| ^ {2}\right) e ^ {\psi}} \\ & {\qquad = \int_ {U} (1 - | z | ^ {2}) \frac {\partial^ {2}}{\partial z \partial \bar {z}} e ^ {\psi} = - \int_ {U} e ^ {\psi} + \frac {1}{2} \int_ {T} e ^ {\psi} d \theta \leq \frac {1}{2} \int_ {T} e ^ {\psi} d \theta ,} \end{array}
$$

where we have used Green's identity in the last equality. To obtain (2.6) in the general case, note that l $\log ( | g | ^ { 2 } + \epsilon )$ is subharmonic, then replace z/i by $\psi + \left( 1 / 2 \right) \log \left( | g | ^ { 2 } + \epsilon \right)$ e), and finally l $\epsilon \searrow 0$ . One gets (2.7) from (2.6) if 0 is replaced by $\psi / 2 \| \psi \| _ { L ^ { \infty } ( U ) }$ ) From the computation above it also follows that 

$$
\int_ {U} (1 - | z | ^ {2}) \left| \frac {\partial \psi}{\partial z} \right| ^ {2} e ^ {\psi} \leq \frac {1}{2} \int_ {T} e ^ {\psi} d \theta
$$

if $\Delta \psi \ge 0$ and (2.8) follows if one takes $\psi = ( 1 / 2 ) \log ( | g | ^ { 2 } + \epsilon )$ and lets $\epsilon \searrow 0$ □ 

Proof of Theorem 2.4. In view of Proposition 2.3 we have to estimate $\scriptstyle \int _ { U } f h$ , and we first rewrite it: 

$$
\int_ {U} f h = \int_ {U} | z | ^ {2} f h + \int_ {U} (1 - | z | ^ {2}) f h
$$

and 

$$
\begin{array}{r l} \int_ {U} | z | ^ {2} f h & = \int_ {U} f h z \frac {\partial}{\partial z} (| z | ^ {2} - 1) = \int_ {U} (1 - | z | ^ {2}) \frac {\partial}{\partial z} (z f h) \\ & = \int_ {U} (1 - | z | ^ {2}) \frac {\partial f}{\partial z} z h + \int_ {U} (1 - | z | ^ {2}) f \frac {\partial}{\partial z} (z h), \end{array}
$$

where the second equality follows from Stokes' theorem (the boundary integral vanishes). Thus, 

$$
\begin{array}{l} \int_ {U} f h = \int_ {U} (1 - | z | ^ {2}) \frac {\partial f}{\partial z} z h + \int_ {U} (1 - | z | ^ {2}) f \frac {\partial}{\partial z} (z h) + \int_ {U} (1 - | z | ^ {2}) f h \\ = I _ {1} + I _ {2} + I _ {3}, \end{array}
$$

and we have to show that 

$$
\left| I _ {j} \right| \lesssim \int_ {T} | h |, \quad j = 1, 2, 3.\tag{2.9}
$$

From (2.7) we immediately get 

$$
\left| I _ {1} \right| \leq \int_ {U} (1 - | z | ^ {2}) \Delta \phi | h | \lesssim \int_ {T} | h |.
$$

If $g = z h$ , we have 

$$
\begin{array}{r l} | I _ {2} | ^ {2} & \leq \left(\int (1 - | z | ^ {2}) \sqrt {\Delta \phi} | g ^ {\prime} |\right) ^ {2} \\ & \leq \int_ {U} (1 - | z | ^ {2}) \Delta \phi | g | \int_ {U} (1 - | z | ^ {2}) \frac {| g ^ {\prime} | ^ {2}}{| g |} \lesssim \left(\int_ {T} | g |\right) ^ {2} = \left(\int_ {T} | h |\right) ^ {2} \end{array}
$$

by (2.7) and (2.8), and therefore (2.9) holds fo $j = 2 .$ . The estimation of $\pmb { I _ { 3 } }$ is left as an exercise. □ 

2.6 Remark. Wolff's original formulation of Theorem 2.4 reads: Suppose that the Carleson norms $o { \bar { f } } \left( 1 - | z | \right) | f | ^ { 2 }$ I2 a $( 1 - | z | ) | \partial f / \partial z |$ $\alpha r e \leq 1$ 1. Then there is a solutio $v \in L ^ { \infty } ( T )$ to $\overline { { \partial } } _ { b } v = f$ with $\| \pmb { v } \| _ { L ^ { \infty } } \leq C ,$ , where C is an absolute constant. See Exercise 19. The discussion preceding Theorem 4.3 motivates the relation between the two formulations. Notice that, contrary to the case of the interpolation theorem, the Carleson measures that appear in the proof of the corona theorem are already smooth, and therefore we do not need to worry about regularizations. See also Exercises 20 and 22. 

In this context it is natural to mention that there is a very general result due to Hormander about $L ^ { 2 } .$ estimates of solutions to the inhomogeneous Cauchy-Riemann equation(s) in several complex variables. Here is the one-variable case. A proof is outlined in Exercises 23 and 24. 

2.7 Theorem. Suppose that n $\Omega \subset \mathbb { C }$ bounded and 1 $\psi$ is any subharmonic function in S2. For any smooth function f there is a (smooth) solution u to $\partial u / \partial \bar { z } = f$ such that 

$$
\int_ {\Omega} | u | ^ {2} e ^ {- \psi} \leq C ^ {2} \int_ {\Omega} | f | ^ {2} e ^ {- \psi},
$$

where C is the diameter of Q. 

## Supplementary Exercises

Exercise 1. Here is an outline of an alternative proof of Theorem 1.1: Suppose that it is true fo $\pmb { n } - 1$ generators. Take a $\phi$ that has exactly the zeros that are common to $g _ { 1 } , \ldots , g _ { n - 1 }$ 1. Then by the induction hypothesis there are $\upsilon _ { j }$ such that $g _ { 1 } v _ { 1 } + \ldots g _ { n - 1 } v _ { n - 1 } = \phi$ Since ${ \pmb g } _ { \pmb n }$ is nonvanishing at the zeros of $\phi ,$ , there is by Corollary 1.6 to Weierstrass' theorem a h such tha $( 1 - g _ { n } h ) / \phi = f$ s analytic. Hence, $1 = \phi f - g _ { n } h = g _ { 1 } f v _ { 1 } \ : +$ $\cdot \cdot \cdot g _ { n - 1 } f v _ { n - 1 } - g _ { n } h .$ 

Exercise 2. For $N = 1 , 2 , 3 , \ldots$ let 

$$
g _ {N} (z) = \prod_ {n = N} ^ {\infty} \left(1 - \frac {z ^ {2}}{n ^ {2}}\right).
$$

Show that the ideal in the ring of entire functions, generated by $\left\{ g _ { N } \right\}$ ), is not a principal ideal. 

Exercise 3. Show that the solution - $\gamma = \bar { g } ^ { t } / \vert g \vert ^ { 2 }$ is the solution to $g \gamma = 1$ that has the pointwise minimal Euclidean norm. 

Exercise 4. Suppose that $\pmb { \mu }$ is a measure on ${ \pmb T } .$ . Show that $\mu = f d \theta$ for some $f \in L ^ { 2 } ( T )$ if and only if $( 1 - | \zeta | ^ { 2 } ) | \nabla P \mu ( \zeta ) | ^ { 2 }$ is integrable over U. 

Exercise 5. Suppose that $\pmb { f }$ s $C ^ { \infty }$ in a neighborhood of $\overline { { v } } , \mu \in \mathcal { M } ( T )$ and $\overline { { \partial } } _ { b } \mu = f$ Show that $\pmb { \mu }$ is absolutely continuous. 

Exercise 6. Prove the "only $\mathbf { i } \mathbf { f } ^ { n }$ part of Proposition 2.3. 

Exercise T. Suppose tha $h , g _ { 1 } , \ldots , g _ { n } \in H ^ { \infty }$ nd I $| h | \leq | g | ^ { 3 }$ . Show that there are $u _ { 1 } , \ldots , u _ { n } \in H ^ { \infty }$ such tha $\sum g _ { j } u _ { j } = h$ . Hint: Copy the proof of the corona theorem. 

Exercise S. Show that 3 in the preceding exercise may be replaced by $2 + \epsilon$ . First show that 

$$
\left| g ^ {\prime} \right| ^ {2} / g ^ {2 - 2 \epsilon} \leq C _ {\epsilon} \Delta | g | ^ {2 \epsilon}.
$$

Exercise 9. Suppose that $g _ { j } \in H ^ { \infty } , j = 1 , \ldots , n$ and $\sum | g _ { j } | ^ { 2 } \geq \delta ^ { 2 }$ 2. Let 

$$
\psi (\zeta , z) = \left(\frac {1 - | \zeta | ^ {2}}{1 - \bar {\zeta} z}\right) ^ {\alpha} \left(\frac {\sum g _ {j} (z) \overline {{g _ {j} (\zeta)}}}{\sum | g _ {j} (\zeta) | ^ {2}}\right) ^ {2}, \quad \alpha > 0.
$$

Show that if $\phi \in A ( U ) \cap C ^ { \infty } ( { \overline { { U } } } )$ , then 

$$
\phi (z) = - \frac {1}{\pi} \int_ {U} \phi (\zeta) \frac {\partial \psi / \partial \bar {\zeta} (\zeta , z)}{\zeta - z} d \lambda (\zeta),
$$

and that $\partial \psi / \partial \tilde { \zeta } ( \zeta , z ) / ( \zeta - z ) \in C ^ { \infty } ( \overline { { U \times U } } )$ . Give explicit $u _ { j } = T _ { j } \phi \in$ $A ( U ) \cap C ^ { \infty } ( { \overrightarrow { U } } )$ ) such th $\sum g _ { j } \pmb { u } _ { j } = \phi$ . Show tha $T _ { j } \phi \in H ^ { p }$ if $\phi \in H ^ { p }$ $1 \leq p < \infty$ 

Exercise 10. Show that 

$$
u (z) = - \frac {1}{\pi} \int_ {U} \frac {f (\zeta) d \lambda (\zeta)}{\zeta - z}
$$

is a $C ^ { \infty } ( { \overline { { U } } } )$ U)-solution $\partial u / \partial \bar { z } = f \ \mathrm { i f } \ f \in C ^ { \infty } ( \overline { { U } } )$ ). Hint: First show that if there is some solution i $C ^ { \infty } ( { \overrightarrow { U } } )$ ) or at least i $C ^ { k } ( { \overline { { U } } } )$ ), then ${ \pmb u } ( { \pmb z } )$ is in $C ^ { k - 1 } ( { \overline { { U } } } )$ ). To this end use Cauchy's formula 1.6 in Ch. 1. (Since $\pmb { f }$ has some $C ^ { k }$ -extension (in fact a $C ^ { \infty }$ -extension) to a neighborhood of $\boldsymbol { \overline { { \sigma } } }$ , it also has a Ck-solution on $\overline { { U } } . )$ 1 

Alternatively, one can verify the formula 

$$
\frac {\partial^ {m} u}{\partial z ^ {m}} = - \frac {m}{\pi} \int_ {U} \left(\frac {1 - | \zeta | ^ {2}}{1 - \bar {\zeta} z}\right) ^ {m} \frac {(\partial^ {m} f / \partial \zeta^ {m}) (\zeta) d \lambda (\zeta)}{\zeta - z}.
$$

Exercise 11. Show the corona theorem i $A = \left\{ 1 < | z | < 2 \right\}$ Hint: Note that the corona theorem is true in any simply connected domain, in particular in $D = \{ 0 < \mathbf { R e } z < \log 2 \}$ . There is a one-to-one correspondence between functions in A and functions i $\pmb { D }$ such tha $g ( z + m 2 \pi i ) = g ( z )$ If $f _ { \mathcal { I } } \in H ^ { \infty } ( D )$ are periodic in this way and $\sum | f _ { j } | ^ { 2 } \geq \dot { \delta } ^ { 2 }$ , show that there are periodic $u _ { j } \in H ^ { \infty } ( D )$ such that $\sum f _ { j } u _ { j } = 1$ 

Exercise 12. Show that if $f \in C ^ { \infty } ( { \overline { { U } } } )$ , then 

$$
u (z) = \frac {1}{\pi} \int_ {U} \frac {\bar {z} f (\zeta) d \lambda (\zeta)}{1 - \bar {\zeta} z}, \quad z \in T,
$$

is a solution to $\overline { { \partial } } _ { b } u = f .$ 

Exercise 13. Show that if $\phi \in H ^ { p } , 1 < p < \infty$ and f satisfies (2.4) and (2.5), then 

$$
v (z) = \frac {1}{\pi} \int_ {U} \frac {\bar {z} f (\zeta) \phi (\zeta) d \lambda (\zeta)}{1 - \bar {\zeta} z}, \quad z \in T,
$$

is a solution to $\overline { { \partial } } _ { b } u = f \phi$ and 

$$
\int_ {T} | v | ^ {p} \leq C _ {p} \int_ {T} | \phi | ^ {p}.
$$

What happens for $\pmb { p } = 1 2$ 

Exercise 14. Prove (2.9) for $j = 3$ Show that 

$$
\int_ {U} (1 - | z | ^ {2}) | h | \leq C \int_ {T} | h | d \theta
$$

for holomorphic h. 

Exercise 15. Suppose that $f \in H ^ { \infty }$ Show that ( $( 1 - | z | ) | f ^ { \prime } | ^ { 2 }$ s a Carleson measure. 

Exercise 16. Assume that $\pmb { g } \in H ^ { 2 }$ . Show that 

$$
2 \int_ {U} (1 - | z | ^ {2}) | g ^ {\prime} | ^ {2} \leq \int_ {T} | g | ^ {2} d \theta .\tag{2.10}
$$

Exercise 17. Show that for the proof of Theorem 2.4 all one needs is (2.10). Note that $\Delta \phi$ s actually only (a constant times) $| \boldsymbol { g } ^ { \prime } | ^ { 2 }$ for a (sum of) bounded analytic functions. 

Exercise 18. Suppose that a $\psi$ is bounded and subharmonic in U. Show that $\mu = ( 1 - | \zeta | ) \Delta \psi d \lambda ( \zeta )$ is a Carleson measure. Hint: Cf. (2.7). 

Exercise 19. Prove Wolff's theorem as it is stated in Remark 2.6. Hint: Use Theorem 4.3 in Ch. 7. 

Exercise 20. Suppose that $\pmb { \mu }$ is a Carleson measure in U. Prove that there is a solution $v \in L ^ { \infty } ( T )$ to $\overline { { \partial } } _ { b } v = \mu$ 

Exercise 21. Here is an outline of a proof of Carleson's interpolation theorem (Theorem 3.1 in Ch. 7) based on the $\overline { { \partial } } _ { b }$ equation: The separation hypothesis ensures that we can find $x _ { j } \in C _ { 0 } ^ { \infty } ( U )$ with mutually disjoint supports such that $x _ { j } = 1$ when $d ( z , a _ { j } ) < \epsilon$ and vanish when $d ( z , a _ { j } ) > 2 \epsilon$ $( d ( z , w ) \sim | z - w | / | 1 ^ { - } \bar { z } w | )$ ). Then $\begin{array} { r } { \phi = \sum \beta _ { j } \chi _ { j } } \end{array}$ is a smooth solution to the interpolation problem. Let B be the Blaschke product with zeros at $\pmb { a } _ { j }$ Then 

$$
F = \sum_ {j} \beta_ {j} \frac {\partial \chi_ {j}}{\partial \bar {z}} / B
$$

is a Carleson measure (note tha $\textstyle \int | \partial \chi _ { j } / \partial { \bar { \zeta } } | \leq C ( 1 - | a _ { j } | ) )$ ). Solve ${ \overline { { \partial } } } _ { b } v = F$ and take $\pmb { \mathscr { s } }$ such that $g | \tau = \phi - \upsilon$ One can in fact assume that there are only a finite number of points $\pmb { a } _ { j }$ since the occurring constants will be uniform. The general case then follows by a normal family argument. 

Exercise 22. In Carleson's original proof of the corona theorem one of the main steps was to find a $C ^ { \infty }$ solution -y to $g \gamma = 1$ such that $| \partial \gamma / \partial \bar { z } |$ is a Carleson measure. Given such a -y, complete the proof of the corona theorem. 

Exercise 23. If $\psi \in C ^ { 2 } ( \Omega )$ ) is real an $\Delta \psi > 0$ then 

$$
\frac {\partial u}{\partial \bar {z}} = f\tag{2.11}
$$

has a solution (in the distribution sense) such that 

$$
\int_ {\Omega} | u | ^ {2} e ^ {- \psi} \leq 4 \int_ {\Omega} | f | ^ {2} e ^ {- \psi} / \Delta \psi
$$

provided the right-hand side is finite. Sketch of proof: Le $\begin{array} { r } { ( g , \chi ) = \int _ { \Omega } g \bar { \chi } e ^ { - \psi } } \end{array}$ and let 

$$
\vartheta = - \frac {\partial}{\partial z} + \frac {\partial \psi}{\partial z}.
$$

Then $( \partial g / \partial \bar { \zeta } , \chi ) = ( g , \vartheta \chi )$ for $\boldsymbol { x } \in C _ { 0 } ^ { \infty } ( \Omega )$ Q). Show that (2.11) has a solution with $( u , u ) \ \leq \ C ^ { 2 }$ f and only if J $| ( f , \chi ) | ^ { 2 } \leq C ^ { 2 } ( \vartheta \chi , \vartheta \chi )$ for $x \in C _ { 0 } ^ { \infty } ( \Omega )$ Verify the equality 

$$
- \vartheta \frac {\partial}{\partial \bar {\zeta}} + \frac {\partial}{\partial \bar {\zeta}} \vartheta = \frac {\partial^ {2}}{\partial \zeta \partial \bar {\zeta}} \psi = \frac {1}{4} \Delta \psi .
$$

Use it to prove that $| ( f , \chi ) | ^ { 2 } \leq 4 ( \vartheta \chi , \vartheta \chi ) ( f / ( \Delta \psi ) , f )$ and conclude the theorem. 

Exercise 24. Use the results in the preceding exercise to prove Theorem 2.7. 

Exercise 25. Let $A = A ( U ) \cap C ( { \overline { { U } } } )$ the so-called disk algebra. Suppose that $g _ { 1 } , \dotsc , g _ { m } \in A$ and $\sum | g _ { j } | > 0$ Show that there are $u _ { j } \in A$ such that $\sum g _ { j } u _ { j } = 1$ Hint: First, construct a solution $\gamma _ { j }$ to $\sum g _ { j } \gamma _ { j } = 1$ such that $\gamma _ { j } , \partial \gamma _ { j } / \partial \bar { z } \in C ( \overline { { U } } )$ To this end, take preliminarily $\gamma _ { j }$ as $1 / g _ { j }$ times the characteristic function of the se $E _ { j } = \{ z \in \overline { { U } } ; | g _ { j } ( z ) | > 0 \}$ and use a smooth partition of unity. Then proceed as in the proof of Theorem 1.1. 

## Notes

A thorough discussion of the history of the corona problem and various aspects of proofs are given in [G). The best known constant (in Proposition 2.2), due to Uchiyama, is $\dot { C _ { \delta } } = \mathcal { O } ( \delta ^ { - 2 } \log \delta )$ ), which is independent of the number of generators n. For the proof and various vector-valued versions of the corona theorem, see [N] Appendix 3, and the references given there. 

The corona theorem is closely related to the interpolation theorem (Theorem 3.1 in Ch. 7). Both can be reduced to the problem of finding a bounded solution to a certain $\mathbf { \overline { { \partial } } } \overline { { \partial } } _ { b } \mathbf { - p r o b l e m }$ . In the case of the interpolation theorem, the occurring right-hand side is a Carleson measure (cf. Exercise 21) and is therefore readily solved by Carleson's inequality (Theorem 4.3 in Ch. 7) and Proposition 2.3. However, in the case of the corona problem, the most obvious right-hand side occurring from the smooth solutio $\gamma = \ddot { g } ^ { t } / | g | ^ { 2 }$ requires the more involved Theorem 2.4 to get a bounded solution. However, in Carleson's original proof a more refined $\gamma$ y occurs such tha $\partial \gamma / \partial { \bar { z } }$ is actually a Carleson measure. By this choice of $\gamma$ the corona theorem readily follows; cf. Exercise 22. 

In the paper by Jones referred to in the notes to the previous chapter, an explicit bounded solution t $\overline { { \partial } } _ { b } u \ : = \ : f$ is constructed, provided f is a Carleson measure. No such formula is known if f satisfies the hypothesis in Wolff's theorem. 

The corona theorem holds in, e.g., multiply connected domains (a finite number of holes), but the general case is not known; cf. Exercise 11. 

The analogue question fo $A = A ( U ) \cap C ( { \overline { { U } } } )$ is true, i.e., if $g _ { j } \in A$ has no common zeros, then there ar ${ \pmb u } _ { j } \in { \pmb A }$ such tha $\sum g _ { j } u _ { j } = 1$ 1. This is a simple result in the theory of Banach algebras; see, e.g., Ch. 18 in [Rul]. See also Exercise 25, where another proof is suggested. 

Hormander's theorem (of which Theorem 2.7 is a special case) was published in Acta Math., vol 113 (1965). This is of particular importance in the theory of several complex variables. 

If the power 3 in Exercise 7 is replaced by 1, the statement is false. The case with power 2 is unknown; see [G] and [N]. 

# $H ^ { 1 }$ and BMO

## §1. Bounded Mean Oscillation

Recall from Ch. 6 that a function u on $_ { \pmb { T } }$ is in $L ^ { p } ( T )$ if and only if its Hilbert transform $\pmb { H } \pmb { u }$ is. By virtue of (2.8) in Ch. 6, we can define the Hilbert transform even for $u \in L ^ { 1 } ( T )$ as a formal Fourier series; in general, it will not belong to $L ^ { 1 } ( T )$ but merely be a distribution; cf. Remark 2.1 in Ch. 6. More precisely, Hu is i $L ^ { 1 } ( T )$ if and only i $u = \mathbb { R } \mathrm { e } f ^ { \ast }$ for some $f \in H ^ { 1 }$ 

Definition. $H _ { \mathbf { R } } ^ { 1 }$ s the space of (complex-valued) functions in $u \in L ^ { 1 } ( T )$ such that also $\ddot { H } u \in L ^ { 1 } ( T )$ with norm 

$$
\| u \| _ {H _ {\mathbb {R}} ^ {1}} = \| u \| _ {L ^ {1}} + \| H u \| _ {L ^ {1}}.
$$

Some observations are immediate: 

(i) Since H is a real opererator, u is in $H _ { \mathbf { R } } ^ { 1 }$ if and only if both Re u and Im u are. 

(ii) The Hilbert transform H maps $H _ { \mathbf { R } } ^ { 1 }$ into itself. 

(iii) There are strict inclusions 

$$
L ^ {1} (T) \supset H _ {\mathbb {R}} ^ {1} \supset L ^ {p} (T) \quad \text { if } \quad p > 1.\tag{1.1}
$$

(iv) If u is real, then $u \in H _ { \mathbb { R } } ^ { 1 }$ if and only i $u = \ R e f ^ { * }$ for som $f \in H ^ { 1 }$ and there is a constan $C > 0$ such that 

$$
\frac {1}{C} \| u \| _ {H _ {\mathbb {R}} ^ {1}} \leq \| f \| _ {H ^ {1}} \leq C \| u \| _ {H _ {\mathbb {R}} ^ {1}}\tag{1.2}
$$

if ${ \pmb f } ( 0 )$ is real. 

(v) If functions in $H ^ { 1 }$ are identified by their boundary values, then $H ^ { 1 }$ is a subspace of $H _ { \mathbf { R } } ^ { 1 }$ and the Szego projection maps S: $H _ { \mathbf { R } } ^ { 1 } \to H ^ { 1 }$ 

Thus, $H _ { \mathbf { R } } ^ { 1 }$ is a somewhat smaller space than $L ^ { 1 } ( T )$ ), but with the advantage that the Hilbert and Szego transforms are bounded. In some respect $H _ { \mathbf { R } } ^ { 1 }$ therefore serves as an approriate surrogate for $L ^ { 1 } ( T )$ . Because of the inclusions (1.1) the dual space of HR has to be something between $H _ { \mathbf { R } } ^ { 1 }$ $L ^ { \infty } ( T )$ and $L ^ { p } ( T )$ ), and the main objective in this chapter is to determine this dual space. It should be pointed out that the HR condition is not a simple $H _ { \mathbf { R } } ^ { 1 }$ condition on the size of if 1. In fact, if If I is in HR, then f also is, but the $\vert f \vert$ $\left| f \right|$ $H _ { \mathbf { R } } ^ { 1 }$ $\pmb { f }$ converse is not true; see Exercises 6 and 7. 

1.1 Proposition. H $H _ { \mathbb { R } } ^ { 1 }$ a Banach space and C $C ^ { \infty } ( T )$ is a dense subspace. 

Proof. It is enough to consider the subspace of real functions. By (1.2) this subspace is isomorphic t $\smash { \{ f \in H ^ { 1 } ; f ( 0 ) } $ is real}, which is clearly a Banach space. Moreover, any f in this space can be approximated by, e.g., the $C ^ { \infty }$ functions $f _ { r } ( e ^ { i t } ) { = } f ( r e ^ { i t } )$ H $H ^ { 1 }$ orm; cf. Theorem 1.2 in Ch. 7. 

If I is an interval on $_ { \pmb { T } }$ and u is an integrable function, let ${ \pmb u } _ { I }$ denote the mean value over $t ,$ 

$$
u _ {I} = \frac {1}{| I |} \int_ {I} u (t) d t,
$$

where $| I |$ is the length of I (for simplicity we often writ ${ \pmb u } ( t )$ ) rather than $u ( e ^ { i t } ) )$ ). 

Definition. BMO is the space of all functions $u \in L ^ { 2 } ( T )$ such that 

$$
\| u \| _ {*} ^ {2} = \sup _ {I} \frac {1}{| I |} \int_ {I} | u (t) - u _ {I} | ^ {2} d t + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | u (t) | ^ {2} d t\tag{1.3}
$$

is finite, where the supremum runs over all intervals I on the unit circle. 

It is readily verified that 11 11. is a norm and BMO actually is a Banach space; in fact, any Cauchy sequence in BMO must have a limit at least in $L ^ { 2 } ( T )$ , and it is easy to see that this sequence actually converges to this limit in the BMO norm. (Sometimes the last term in (1.3) is omitted in the definition. Then II II. is just a seminorm since it is independent of additive constants, and BMO then becomes a space of functions modulo constants.) Moreover, 

$$
\| u \| _ {*} \leq \sqrt {5} \| u \| _ {L ^ {\infty}},
$$

and therefore BMO contains $L ^ { \infty } ( T )$ However, the inclusion is proper; one can show directly from the definition that, e.g., log Its (or $\log | 1 - e ^ { i t } | )$ is in $_ { B M O }$ whereas on the other hand $( t / | t | )$ og ItI is not; see Example 1.5 below and Exercise 2. However, if f belongs t $_ { B M O }$ , then $| f |$ also does (Exercise 3). 

Exercise 1. For $u \in L ^ { 2 } ( T )$ let $u _ { r } ( e ^ { i t } ) = P u ( r e ^ { i t } )$ where $_ { p } { \boldsymbol { \mathbf { \mathit { u } } } }$ s the Poisson integral of u. Prove that $\| u _ { r } \| _ { * } \to \| u \|$ l when $r \nearrow 1$ if $u \in B M O$ 

1.2 Remark. BMO stands for bounded mean oscillation, and in our definition we have measured this mean oscillation in the $L ^ { 2 } ( T ) \mathbf { - n o r m }$ . It is more common to define BMO with $L ^ { 1 } ( T )$ -norms instead. This definition is as follows: A $f \in L ^ { 1 } ( T )$ is in BMO if 

$$
\sup _ {I} \frac {1}{| I |} \int_ {I} | f - f _ {I} | d t + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f | d t
$$

is finite. It is trivial that $\pmb { f }$ satisfies this definition if it is in BMO in ou sense. The converse is also true and is a consequence of the John-Nirenberg theorem, and so these two definitions are equivalent. The reason to use $L ^ { 2 }$ instead of $L ^ { 1 }$ is merely practical; it simplifies the proofs of the main results. 

The main result in this chapter is Fefferman's theorem, which states that BMO is the dual of $H _ { \mathbf { R } } ^ { 1 }$ (Theorem 2.1). However, we first shall consider some useful alternative ways to express the BMO norm (Proposition 1.3 below). To this end we need the Riesz decomposition in its simplest form for functions that are smooth up to the boundary; cf. (2.6) in Ch. 4: If $\xi \in C ^ { \infty } ( \overline { { U } } )$ , then 

$$
\xi (z) = P \xi (z) + \mathcal {G} (\Delta \xi) (z), \quad z \in U,\tag{1.4}
$$

where P is the Poisson integral and $\mathfrak { s }$ the Green potential. 

1.3 Proposition. Suppose that $u \in L ^ { 2 } ( T )$ . Then 

$$
\begin{array}{l} \sup _ {I} \frac {1}{| I |} \int_ {I} | u - u _ {I} | ^ {2} d t \\ \qquad \sim \sup _ {a \in U} P (| u - P u (a) | ^ {2}) (a) = \sup _ {a \in U} - \mathcal {G} (| \nabla P u | ^ {2}) (a). \end{array}\tag{1.5}
$$

In particular, all of them are finite if one of them is. 

1.4 Corollary. The Hilbert transform maps BMO into BMO boundedly. 

Proof. Let $u \in L ^ { 2 } ( T )$ . Since $P u + i P H u$ s analytic, 

$$
(\partial / \partial \bar {z}) P u = - i (\partial / \partial \bar {z}) P H u;
$$

so 

$$
\left| \nabla P H u \right| ^ {2} = \left| \nabla P u \right| ^ {2}\tag{1.6}
$$

for real u. The complex case then follows. Hence, by Proposition 1.3, u is in BMO if and only Hu is. □ 

1.5 Remark. The function $\upsilon ( t ) = \log | 1 - e ^ { i t } |$ is in BMO since it is the Hilbert transform of the bounded function ar $( 1 - e ^ { i t } )$ 

Proof of Proposition 1.3. First suppose that $u \in C ^ { \infty } ( T )$ . Then $\pmb { P } \pmb { u } \in$ $C ^ { \infty } ( { \overrightarrow { U } } )$ and we therefore can apply the Riesz decomposition (1.4) t $\xi =$ $\vert P u - P u ( a ) \vert ^ { 2 }$ . If we evaluate at the point $z = a$ , we get that 

$$
- \mathcal {G} (| \nabla P u | ^ {2}) (a) = P (| u - P u (a) | ^ {2}) (a),
$$

which shows the second part of (1.5) for smooth u. For the general case we approximate u with ${ \pmb u } _ { r }$ as in Exercise 1. Then it is enough to verify that for fixed $\pmb { \mathscr { a } } \in U$ ， 

$$
P (| u _ {r} - P u _ {r} (a) | ^ {2}) (a) \rightarrow P (| u - P u (a) | ^ {2}) (a)
$$

and 

$$
\mathcal {G} (| \nabla P u _ {r} | ^ {2}) (a) \rightarrow \mathcal {G} (| \nabla P u | ^ {2}) (a)
$$

when $r \nearrow 1$ The first limit is quite trivial, and so we concentrate on the second one. Since the Green kernel is $\mathcal { O } ( 1 - | \zeta | )$ for fixed $z \in U$ it is enough to verify that 

$$
\int_ {U} (1 - | \zeta |) | \nabla P u _ {r} | ^ {2} \rightarrow \int_ {U} (1 - | \zeta |) | \nabla P u | ^ {2}.
$$

Noting tha $P u _ { r } ( \zeta ) = P u ( r \zeta )$ and therefor $\nabla P u _ { r } ( \zeta ) = r \nabla P u ( r \zeta )$ , this follows by a substitution of variables and monotone convergence. 

We now prove that the first expression in (1.5) is dominated by the second one. By rotation symmetry it is enough to consider intervals ${ \boldsymbol { \mathit { I } } } ,$ centered at the origin. If $\pmb { \chi _ { \pmb { \rho } } }$ denotes the characteristic function of the interva $( - \pmb { \rho } , \pmb { \rho } )$ then there is a constant $C _ { i }$ independent of ${ \pmb \rho } ,$ such that 

$$
\frac {1}{2 \rho} \chi_ {\rho} (t) \leq C P _ {r} (t),
$$

wher $P _ { \tau } ( t )$ is the Poisson kernel an $r = 1 - \rho$ . Thus, 

$$
\frac {1}{2 \rho} \int_ {- \rho} ^ {\rho} | u (e ^ {i t}) - P u (r) | ^ {2} d t \leq C P (| u - P u (r) | ^ {2}) (r),
$$

and now the $\lesssim$ part of - follows by 

1.6 Lemma. $H u \in L ^ { 2 } ( T )$ and to each interval I we have a number $\pmb { a } _ { I }$ , then 

$$
\frac {1}{4} \sup _ {I} \frac {1}{| I |} \int_ {I} | u - u _ {I} | ^ {2} \leq \sup _ {I} \frac {1}{| I |} \int_ {I} | u - a _ {I} | ^ {2}.
$$

Proof. Denote the right-hand side by $A ^ { 2 }$ . Then 

$$
\begin{array}{r l} \sqrt {\frac {1}{| I |} \int_ {I} | u - u _ {I} | ^ {2}} & \leq \sqrt {\frac {1}{| I |} \int_ {I} | u - a _ {I} | ^ {2}} + \sqrt {\frac {1}{| I |} \int_ {I} | u _ {I} - a _ {I} | ^ {2}} \\ & \leq A + | u _ {I} - a _ {I} | \leq A + \sqrt {\frac {1}{| I |} \int_ {I} | u - a _ {I} | ^ {2}} \leq 2 A. \end{array}
$$

In the next to last inequality we have applied Jensen's inequality. 

It remains to show the $\gtrsim$ part of (1.5). By the variant of Lemma 1.6 where the Poisson kernel and the $\scriptstyle \chi _ { \pmb { \rho } }$ are interchanged, it is enough to find for each $\pmb { \mathscr { a } } \in \pmb { U }$ a number $\pmb { a } ^ { \prime }$ such that $\begin{array} { r } { \operatorname* { s u p } _ { a \in U } P ( | u - a ^ { \prime } | ^ { 2 } ) ( a ) } \end{array}$ is dominated by the left-most expression in (1.5). We may assume tha $\pmb { \alpha } = \pmb { r } > \pmb { 0 }$ . Then we choos $a ^ { \prime } = u _ { \rho } = u _ { ( - \rho , \rho ) }$ (again $r = 1 - \rho )$ . Now 

$$
P (| u - u _ {\rho} | ^ {2}) (r) = \int_ {| t | \leq \rho} P _ {r} (t) | u (t) - u _ {\rho} | ^ {2} d t + \int_ {\rho \leq | t | \leq \pi} P _ {r} (t) | u (t) - u _ {\rho} | ^ {2} d t.
$$

The first of these integrals is easily estimated by the expression on the left in (1.5) since 

$$
P _ {r} (t) \leq C \frac {1}{2 \rho} \chi_ {\rho} (t)
$$

if $| t | \leq \rho$ . For the last one, first note that 

$$
P _ {r} (t) = \frac {1 - r ^ {2}}{| 1 - r e ^ {i t} | ^ {2}} \lesssim \frac {\rho}{\rho^ {2} + t ^ {2}} \lesssim \frac {\rho}{t ^ {2}}
$$

if $| t | \geq \rho$ _ Thus, the proof is concluded with 

1.7 Lemma. $H u \in L ^ { 2 }$ , then 

$$
\int_ {\rho \leq | t | \leq \pi} \frac {\rho}{t ^ {2}} | u (t) - u _ {\rho} | ^ {2} d t \leq C \sup _ {I} \frac {1}{| I |} \int_ {I} | u - u _ {I} | ^ {2} = C B ^ {2},
$$

where C is an absolute constant. 

Proof of Lemma 1.7. Note that 

$$
\begin{array}{r l} | u _ {2 ^ {k - 1} \rho} - u _ {2 ^ {k} \rho} | ^ {2} & = \left| \frac {1}{2 ^ {k - 1} \rho} \int_ {| t | \leq 2 ^ {k - 1} \rho} (u - u _ {2 ^ {k} \rho}) \right| ^ {2} \\ & \leq \frac {1}{2 ^ {k - 1} \rho} \int_ {| t | \leq 2 ^ {k} \rho} | u - u _ {2 ^ {k} \rho} | ^ {2} \leq 2 B ^ {2}, \end{array}
$$

so that $| u _ { 2 ^ { k - 1 } \rho } - u _ { 2 ^ { k } \rho } | \leq \sqrt { 2 } B$ . Therefore, 

$$
\left| u _ {2 ^ {k} \rho} - u _ {\rho} \right| \leq k \sqrt {2} B
$$

and hence 

$$
\int_ {| t | \leq 2 ^ {k} \rho} | u - u _ {\rho} | ^ {2} \leq 2 ^ {k} \rho 2 (1 + 2 k ^ {2}) B ^ {2}.\tag{1.7}
$$

(Here we have the convention that the integration is performed over the whole unit circle if $2 ^ { k } \rho > \pi . )$ Hence, 

$$
\begin{array}{r l} \int_ {\rho \leq | t | \leq \pi} \frac {\rho}{t ^ {2}} | u (t) - u _ {\rho} | ^ {2} d t & \leq \sum_ {1} ^ {\infty} \int_ {2 ^ {k - 1} \rho \leq | t | \leq 2 ^ {k} \rho} \frac {\rho}{t ^ {2}} | u (t) - u _ {\rho} | ^ {2} d t \\ & \leq \sum_ {1} ^ {\infty} \frac {\rho 2 (1 + 2 k ^ {2}) 2 ^ {k} \rho}{(2 ^ {k - 1} \rho) ^ {2}} B ^ {2} \sim B ^ {2}, \end{array}
$$

and thus the lemma is proved. 

As noted above, Proposition 1.3 now is also proved. 

## §2 The Duality o $H ^ { 1 }$ 1 and BMO

Now we are prepared for the main theorem. In this chapter the notion of a Carleson measure refers to a positive measure in U that satisfies Carleson's inequality (4.3) in Ch. 7. 

2.1 Theorem (Fefferman). Suppose that u $u \in L ^ { 2 } ( T )$ Then the following four statements are equivalent: 

(i) $u \in B M O ,$ 

(ii) $( 1 - | \zeta | ^ { 2 } ) | \nabla P u | ^ { 2 }$ is a Carleson measure in $\boldsymbol { \tau }$ . 

(iii) u operates on $H _ { \mathbb { R } } ^ { 1 }$ in the sense that the functional 

$$
\phi \mapsto (\phi , u) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \bar {u} \phi d t
$$

has a continuous extension fro $C ^ { \infty } ( T )$ ) t $H _ { \mathbf { R } } ^ { 1 }$ 

(iv) ${ \pmb u } = { \pmb a } + H { \pmb U }$ r some $a , b \in L ^ { \infty } ( T )$ 

The BMO-norm of u is equivalent to the functional norm in (iii), and to the square root of the Carleson norm in (ii) plus the $L ^ { 2 } ( T ) { \bf - } n { \bf o } r { \bf m }$ of u. 

Before the proof we consider a few consequences and corollaries of this theorem. The equivalence of (i) and (iii) can be rephrased as 

$$
(H _ {\mathbb {R}} ^ {1}) ^ {*} = B M O.
$$

In fact, $\mathrm { ( i )  ( i i i ) }$ means that any $u \in B M O$ corresponds to a (unique) functional on HR and any functional on $H _ { \mathbb { R } } ^ { 1 }$ $H _ { \mathbf { \overline { { R } } } } ^ { 1 }$ is in particular a functional on $L ^ { 2 } ( T )$ ), and so it is given by some $u \in L ^ { \tilde { 2 } } ( T )$ . However, then (iii) -+ (i) means that actually $u \in B M O$ 

It also follows that we have a continuous inclusion 

$$
B M O \subset L ^ {p} (T)
$$

for al $\pmb { p } < \infty$ 

Definition. We let BMOA denote the space of analytic functions in $\scriptstyle { H ^ { 2 } }$ such that their boundary values are in BMO. 

As we sometimes conside $H ^ { p } \ ( 1 \leq p \leq \infty )$ to be a subspace of ${ \pmb { L } } ^ { { \pmb { p } } } ( { \pmb { T } } )$ , it is reasonable to think of BMOA as a subspace of BMO. Since the Hilbert transform is bounded on BMO, it follows that the Szego projection is also. In view of Theorem 2.1, an $b \in B M O A$ operates on $H ^ { 1 }$ via the pairing $( f , b )$ ), a priori defined fo $f \in H ^ { 2 }$ and we get the following extension of Theorem 2.3 in Ch. 6 (by a similar argument). 

## 2.2 Theorem.

(a) The Szego projection is a bounded map 

$$
S \colon B M O \to B M O A \quad \text { and } \quad S \colon H _ {\mathbf {R}} ^ {1} \to H ^ {1}.
$$

(b) BMOA operates on $H ^ { 1 }$ in the sense that the pairing $( \pmb { f } , \pmb { b } )$ has a continuous extension from $H ^ { 2 }$ to $H ^ { 1 } \mathrm { \Sigma } _ { i f b } \in B M O A$ Conversely, any bounded functional on $H ^ { 1 }$ occurs in this way, and the functional norm is equivalent to the BMOA norm of b. 

Proof of Theorem 2.1. (i) -+ (ii): By Proposition 1.3 

$$
C ^ {2} = \sup - \mathcal {G} (| \nabla P u | ^ {2}) \lesssim \| u \| _ {*} ^ {2}.
$$

Recall that $\Delta \mathcal { G } \chi = \chi \mathrm { i f } \chi$ is smooth up to the boundary. If f is analytic, then (2.7) in Ch. 8 gives (first replace u b ${ \pmb u } _ { r }$ and then take limits) 

$$
\int_ {U} | f | (1 - | \zeta | ^ {2}) | \nabla P u | ^ {2} = \int_ {U} | f | (1 - | \zeta | ^ {2}) \Delta \mathcal {G} (| \nabla P u | ^ {2}) \lesssim C ^ {2} \int_ {T} | f | d \theta .
$$

(ii) -- (iii): It is enough to show that there is a constant such that 

$$
\left| (\phi , u) \right| \leq C \| \phi \| _ {H _ {\mathbb {R}} ^ {1}} \| u \| _ {*}
$$

for rea $u , \phi \in C ^ { \infty } ( T )$ . Then the inequality follows for any $b \in B M O$ by an approximation as in Exercise 1. By Jensen's formula (2.7) in Ch. 4, 

$$
(u, \phi) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u \phi d t = \frac {1}{\pi} \int_ {U} \log \frac {1}{| \zeta |} \nabla P u \cdot \nabla P \phi d \lambda (\zeta) + P u (0) P \phi (0).
$$

Since-lo $| \zeta | \sim 1 - | \zeta |$ 1/ $1 / 2 \le | \zeta | < 1$ we get that 

$$
| (\phi , u) | \leq \int_ {U} (1 - | \zeta |) | \nabla P u | | \nabla P \phi | d \lambda + C \sup _ {| \zeta | \leq 1 / 2} | P u | | P \phi |.\tag{2.1}
$$

However, 

$$
\sup _ {| \zeta | \leq 1 / 2} | P u | | P \phi | \lesssim \| u \| _ {L ^ {2}} \| \phi \| _ {L ^ {2}} \lesssim \| \phi \| _ {H _ {\mathbb {R}} ^ {1}} \| u \| _ {*},
$$

and so it remains to estimate the integral in (2.1). Let f be the unique element in $H ^ { 1 }$ such that Im $\pmb { f } ( 0 ) = \pmb { 0 }$ and Re $\pmb { f } = P \phi$ Then II $\| u \| _ { H _ { \frac { 1 } { 8 } } ^ { 1 } } \sim \| f \| _ { H ^ { 1 } }$ and $\vert \nabla P \phi \vert \sim \vert f ^ { \prime } \vert$ 'I. Thus, the square of the integral is 

$$
\begin{array}{l} \lesssim \left(\int_ {U} (1 - | \zeta |) | f ^ {\prime} | | \nabla P u |\right) ^ {2} \\ \lesssim \int_ {U} (1 - | \zeta |) \frac {| f ^ {\prime} | ^ {2}}{| f |} \int_ {U} (1 - | \zeta |) | f | | \nabla P u | ^ {2} \lesssim \left(\int_ {T} | f | d \theta\right) ^ {2}, \end{array}
$$

where the last inequality follows from (2.8) in Ch. 8 and the assumption (ii). 

We now prove that (iii) implies (iv). If u satisfies (iii), then it defines a bounded functional A on $H _ { \mathbb { R } } ^ { 1 }$ t, but $H _ { \mathbf { R } } ^ { 1 }$ can be isometrically identified with the subspace of $L ^ { 1 } ( T ) \times L ^ { 1 } { \ddot { ( T ) } }$ of elements of the form $( \phi , H \phi )$ ; and so by the Hahn-Banach theorem, A can be extended to a bounded functional on $L ^ { 1 } ( T ) \times L ^ { 1 } ( T )$ Thus, it is represented by an element $( a , - b ) \in L ^ { \infty } ( T ) \times$ $L ^ { \infty } ( T )$ ), and for al $\langle \phi , H \phi \rangle$ we thus have 

$$
(\phi , u) = \Lambda \phi = (\phi , a) + (H \phi , - b) = (\phi , a + H b)
$$

for smooth $\phi$ (cf. formula (2.9) in Ch. 6), and hence ${ \pmb u } = { \pmb a } + H { \pmb b }$ . Also note that $\| a \| _ { L ^ { \infty } } + \| b \| _ { L ^ { \infty } }$ is equivalent to the functional norm of u. 

The implication $\mathrm { ( i v ) \to ( i ) }$ follows from Corollary 1.4, and hence Theorem 2.1 is completely proved. □ 

## Supplementary Exercises

Exercise 2. Show directly from the definition that log ItI is in $| t |$ $_ { B M O }$ but that $( t / | t | )$ log Iti is not. Also show that log 1 $| 1 - e ^ { i t } |$ is in $_ { B M O }$ 

Exercise 3. Show that 1 $\| | f | \| _ { * } \leq 2 \| f \| _ { * }$ 

Exercise 4. Suppose that $f \in L ^ { 1 } ( T )$ (or that f is in $M ( T ) )$ Show that if $H f \in { \mathcal { M } } ( T )$ ), the $f \in H _ { \mathbb { R } } ^ { 1 }$ 

Exercise 5. Suppose tha $f \in L ^ { 1 } ( T )$ (or that f is any distribution on $_ { T ) }$ Show that $f \in H _ { \mathbf { R } } ^ { 1 }$ if and only if $| \int f { \widehat { b } } | \leq C \| b \|$ hj. for a $b \in C ^ { \infty } ( T )$ ). Hint: Use the preceding exercise. 

Exercise 6. Show that $| f | \in H _ { \mathbb { R } } ^ { 1 }$ implies th $f \in H _ { \mathbf { R } } ^ { 1 }$ . Hint: Use the preceding exercise and Exercise 3. 

Exercise 7. Show that there are $f \in H _ { \mathbb { R } } ^ { 1 }$ such that If I do not belong to $\left| f \right|$ $H _ { \mathbb { R } } ^ { 1 }$ 

Exercise 8. Show that there is a continuous inclusion $B M O \subset L ^ { p } ( T )$ for al $\pmb { p } < \infty$ 

Exercise 9. Show that if $\phi \in C ^ { 1 } ( T )$ , then the operato $\mathbf { \nabla } \pmb { u } \mapsto \phi \pmb { u }$ is bounded on BMO and $H _ { \mathbf { R } } ^ { 1 }$ 

Exercise 10. Suppose that $h \in H ^ { \infty }$ Show that the mapping $b \mapsto \bar { h } b$ is bounded from BMOA to BMO. Is it still bounded if $\ddot { h }$ is replaced by $h ?$ 

Exercise 11. Let $B M O _ { 0 } = \{ f \in B M O ; \ \hat { f } ( 0 ) = 0 \}$ nd define $H _ { \mathbf { R } , 0 } ^ { 1 }$ analogously. Show that H: $B M O  B M O _ { 0 }$ and $H \colon H _ { \mathbb { R } } ^ { 1 } \to H _ { \mathbb { R } , 0 } ^ { 1 }$ are surjective. 

Exercise 12. Show that $s$ n fact maps $L ^ { \infty } ( T )$ onto BMOA. 

Exercise 13. Derive Theorem 2.1 from Theorem 2.2. 

Exercise 14. Let $x$ be a smooth function on $\mathbf { \delta } _ { \mathbf { \mathcal { T } } , \mathbf { \delta } }$ and let $d \sigma = e ^ { - x } d \theta$ . Show that BMO is the dual of $H _ { \mathbf { R } } ^ { 1 }$ with respect to the pairing 

$$
\langle f, g \rangle = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f \bar {g} d \sigma .
$$

Exercise 15. Let $P$ be the orthogonal projectio $P \colon L ^ { 2 } ( T ) \to H ^ { 2 }$ with respect to $\langle ~ , ~ \rangle$ . Show that $\pmb { P }$ maps $L ^ { p } ( T )$ onto $H ^ { p } , B M O$ onto BMOA, and $H _ { \mathbf { R } } ^ { 1 }$ onto $H ^ { 1 }$ . Moreover, show that $H ^ { q }$ is the dual of $H ^ { p }$ and BMOA is the dual o $H ^ { 1 }$ with respect to this pairing. Also show tha $P \colon L ^ { \infty } ( T ) \to$ BMOA is surjective. Hint: Note tha ${ \pmb S } { \pmb P } = { \pmb P }$ and $P S \ = \ S$ and so $S ^ { \bullet } P = S ^ { \bullet }$ the star denotes adjoint with respect to $\langle ~ , ~ \rangle$ . Hence $\boldsymbol { P } =$ $S ^ { * } + ( S ^ { * } - S ) P$ First, assume that $\pmb { f }$ s in $L ^ { \boldsymbol { p } } ( T ) , 2 \le \boldsymbol { p } <$ oo or in BMO. Then $P f \in L ^ { 2 } ( T )$ 

Exercise 16. Let $\pmb { \mu }$ be a Carleson measure in U. Show that 

$$
u (z) = - \frac {1}{\pi} \int_ {U} \frac {\bar {z} d \mu (\zeta)}{1 - \zeta \bar {z}}, \quad z \in T,
$$

is in BMO and that $\bar { \partial } _ { \boldsymbol { b } } \boldsymbol { u } = \mu$ 

Notes 

The space BMO was introduced by John and Nirenberg in Comm. Pure Appl. Math., 14 (1961). The John- Nirenberg theorem states that i $f \in$ BMO (defined with $L ^ { 1 }$ instead of $L ^ { 2 }$ norms; cf. Remark 1.2), then 

$$
\left| \left\{t \in I; | f - f _ {I} | > \lambda \right\} \right| \leq C | I | \exp \left(\frac {- c \lambda}{\| f \| _ {*}}\right);
$$

see [G]. It implies that the two definitions agree; it also immediately implies that $\bar { B } M O \subset L ^ { p } ( T )$ 

Fefferman's duality theorem is from 1971; see [G]. 

The space $H _ { \mathbb { R } } ^ { 1 }$ can be defined by atoms. An atom is either the function 1 or a function $a ^ { \prime } ( t ) \in L ^ { \infty } ( T )$ that has support on some interval I and such that $\textstyle \int _ { I } a d t = 0$ and $| \alpha | \leq 1 / | I |$ One can prove that $H _ { \mathbf { R } } ^ { 1 }$ is the space of all sums 

$$
f (t) = \sum \lambda_ {j} a _ {j} (t),
$$

where $\pmb { a } _ { j }$ are atoms and $\lambda _ { j } \in \ell ^ { 1 }$ , and the norm of $\pmb { f }$ is equivalent to the infimum of al $\sum \vert \lambda _ { j } \vert$ I over all possible representations o $\pmb { f } .$ . This definition has considerable advantages; basically, many results are reduced to checking its validity for a single atom; for instance, it is almost immediate that any $b \in B M O$ defines a functional on $H _ { \mathbf { R } } ^ { 1 }$ , and also that usual singular integral operators are bounded. This definition with atoms was introduced by Coifman (Studia Math. 269-274 (1974)), and has several important generalizations to $H ^ { p }$ spaces fo $\pmb { p } < 1$ in one and several dimensions in $\mathbb { R } ^ { n }$ and on spaces of homogeneous type. 

In general, the operator $b \mapsto h b$ is not bounded on BMO if h is only a bounded function. There is a precise characterization (due to Stegenga, Amer. J. Math. 98 (1976), 573-589) of the multiplicators of BMO: A function h is a multiplicator if and only if it is in $L ^ { \infty } ( T )$ and 

$$
\frac {1}{| I |} \log \frac {1}{| I |} \int_ {I} | h - h _ {I} | d \theta \leq C.\tag{2.2}
$$

The condition is satisfied if h has some regularity $( C ^ { 1 }$ is more than enough); cf. Exercise 9. An analytic function h is a multiplicator on BMOA if and only if $f \in H ^ { \infty }$ and (2.2) holds. 

There is no linear operator that provides a bounded solution to $\overline { { \partial } } _ { b } \mathfrak { u } = \mu$ for each Carleson measure $\pmb { \mu } ;$ however, Exercise 16 shows that the Cauchy integral at least gives a solution in $_ { B M O }$ 

## Bibliography



[Al] L.V. Ahlfors, Complex Analysis, 2d ed., McGraw-Hill Book Company, New York, 1966. 





[A2J , Conformal Invariants, 2d ed., McGraw-Hill Book Company, New York, 1973. 





[B] R.P. Boas, Entire Functions, Academic Press Inc., New York, 1954. 





(D] P. Duren, Theory of H9 Spaces, Academic Press Inc., New York, 1970. 





(F) G. Folland, Real Analysis, John Wiley & Sons, New York Chichester Brisbane Toronto Singapore, 1984. 





[G] J. Garnett, Bounded Analytic Functions, Academic Press, 1981. 





(Hi] E. Hille, Analytic Function Theory, vols. I & 11, Ginn and Company, Boston, 1959 & 1962. 





(Ho] L. Hormander, The Analysis of Linear Partial Differential Operators I, 2nd ed., Springer-Verlag, Berlin Heidelberg New York, 1990. 





[NJ N.K. Nikolskii, Treatise on the Shift Operator, Springer-Verlag, Berlin Heidelberg New York Tokyo, 1986. 





(Ra] T. Ransford, Potential Theory in the Complex Plane, Cambridge University Press, Cambridge, 1995. 





[Rul] W. Rudin, Real and Complex Analysis, 3rd ed., McGraw-Hill Book Company, New York, 1986. 





[Ru2] , Functional Analysis, McGraw-Hill Book Company, New York, 1973. 





IS) E.M. Stein, Singular Integrals and Differentiability Properties of F ac tions, Princeton University Press, Princeton, NJ, 1970. 





[S-W) E.M. Stein & G. Weiss, Introduction to Fourier Analysis on Euclidean Spaces, Princeton University Press, Princeton, NJ, 1971. 



## List of Symbols

<table><tr><td><eq>A(\Omega)</eq> 6</td><td><eq>M\mu</eq> 101</td></tr><tr><td><eq>Bf</eq> 56</td><td><eq>\tilde{M}\mu</eq> 102</td></tr><tr><td><eq>B_{\theta}f</eq> 57</td><td><eq>M_f</eq> 115</td></tr><tr><td><eq>B_f</eq> 115</td><td><eq>\mathcal{N}</eq> 86</td></tr><tr><td><eq>B_{k,\ell}</eq> 122</td><td><eq>\mathcal{N}^+</eq> 114</td></tr><tr><td><eq>BMO</eq> 142</td><td><eq>n(r,f), N(r,f)</eq> 85</td></tr><tr><td><eq>BMOA</eq> 147</td><td><eq>n(r,f,a), N(r,f,a)</eq> 88</td></tr><tr><td><eq>\mathbb{C}</eq> 5</td><td><eq>Pf</eq> 69, 97</td></tr><tr><td><eq>\overline{\partial}_b</eq> 132</td><td><eq>P_r(t)</eq> 68</td></tr><tr><td><eq>D(\infty,r)</eq> 33</td><td><eq>\mathbb{P}</eq> 33</td></tr><tr><td><eq>\delta(f,a)</eq> 89</td><td><eq>Q_{k,\ell}</eq> 122</td></tr><tr><td><eq>\partial/\partial z, \partial/\partial \bar{z}</eq> 5</td><td><eq>Q_f</eq> 115</td></tr><tr><td><eq>\mathcal{F}\mu(n)</eq> 104</td><td><eq>\text{Res}(f,a)</eq> 16</td></tr><tr><td><eq>\mathcal{F}_{N}\mu</eq> 104</td><td><eq>Sf</eq> 107</td></tr><tr><td><eq>\phi_\alpha</eq> 30</td><td><eq>S_f</eq> 115</td></tr><tr><td><eq>G(\zeta,z)</eq> 76</td><td><eq>\mathcal{S}</eq> 35</td></tr><tr><td><eq>Gu</eq> 102</td><td><eq>Sf</eq> 116</td></tr><tr><td><eq>\mathcal{G}f</eq> 76</td><td><eq>SH(\Omega)</eq> 71</td></tr><tr><td><eq>Hf</eq> 104</td><td><eq>T(r,f)</eq> 85</td></tr><tr><td><eq>H^p</eq> 106, 112</td><td><eq>u_r(e^{i\theta})</eq> 97</td></tr><tr><td><eq>h^1</eq> 97</td><td><eq>u^*(e^{i\theta})</eq> 101</td></tr><tr><td><eq>H_{\mathbf{R}}^1</eq> 141</td><td><eq>W_p(z)</eq> 83</td></tr><tr><td><eq>H_\omega</eq> 56</td><td><eq>Z(f)</eq> 14</td></tr><tr><td><eq>\text{Ind}_\Gamma(z)</eq> 19</td><td><eq>\hat{\mu}(n)</eq> 104</td></tr><tr><td><eq>L^p(T), \| \|_{L^p}</eq> 97</td><td><eq>\| \|_*</eq> 142</td></tr><tr><td><eq>\mathcal{M}(T), \| \|</eq> 97</td><td>( , ) 105</td></tr><tr><td><eq>m(r,f,a)</eq> 91</td><td></td></tr></table>

## Index

Ahlfors, 96 analytic continuation, 51 function, 6 functional, 55 area theorem, 36 atom, 150 automorphism, 30 

Banach-Alaoglu theorem, 99 Banach algebra, 132 Bergman projection, 51 Bergman space, 51 Berndtsson, 129 Beurling, 129 Bieberbach, 45 Bieberbach's conjecture, 37 Blaschke condition, 86 Blaschke product, 88 Bloch, 45 Bloch's theorem, 39 constant, 45 Borel transform, 56 bounded mean oscillation, 143 de Branges, 37,45 

carrier of an analytic functional, 55 capacity, 81 Carleson, 66, 111, 118, 129, 132, 140 measure, 122 tent, 122 

Carleson's inequality, 124 Cauchy's estimate, 14 Cauchy's formula, 8 Cauchy's integral theorem, 8, 20, 22 Cauchy-Riemann equation, 6, 49 characteristic function, 85 Coifman, 150 complex interpolation, 26 conformal equivalence, 29 conformal mapping, 29 convex function, 78 set, 56 corona theorem, 131 

defect, 89 defect relation, 90 Dirichlet's problem, 44, 66, 69 disk algebra, 139 dyadic decomposition, 122 

essential singularity, 16 exponential type, 56 

Fatou, 111 Fefferman's theorem, 146 finite order, 88 first fundamental (main) theorem, 96 form ((1,0)-form and (0,1)-form), 34 Fourier-Laplace transform, 56 

Fourier coefficients, 104 Fourier series, 104-106 function element, 51 

Gamelin, 129 gamma function, 52 Goursat's theorem, 6 Green potential, 76 

Hardy--Littlewood maximal function, 101 Hardy space, 112 harmonic function, 67 Harnack's theorem, 70 Hausdorfi-Young inequality, 27, 105 Hermite's formula, 27 Hilbert transform, 104 holomorphic function, 6 homologous, 20 homotopic, 21 Hormander, 132, 136, 140 Hunt, 111 hyperbolic distance, 128 line, 128 

ideal, 131 index of a curve, 19 inner function, 114 interpolation sequence, 118 invariant subspace, 116 isolated singularity, 15 

Jensen's formula for analytic functions, 86 for subharmonic functions, 77 John, 149 Jones, 129 

Koebe, 44, 45 Koebe's theorem, 36 

Landau's constant, 45 Laurent series expansion, 15 Liouville's theorem, 13 Liu, 45 logarithm, 19 

Main theorem, 115 maximum principle for analytic functions, 12 for harmonic functions, 68 for subharmonic functions, 71 mean value property for analytic functions, 9 for harmonic functions, 67 Mergelyan's theorem, 58 meromorphic, 17 Minda, 45 Mittag-Leffler's theorem, 48 monodromy theorem, 53 Morera's theorem, 11 multiplicity of pole, 16 multiplicity of zero, 14 Miintz-Szasz theorem, 96 

Nevanlinna class, 86 Nevanlinna condition, 87 Nevanlinna, 96 Newton potential, 76 Nirenberg, 149 nontangential boundary values, I11 null-homologous, 20 

outer function, 115 

Paley-Wiener's theorem, 57 Picard's theorem, 16, 38-40 big Picard theorem, 16, 38-40 little Picard theorem, 38-39, 90 Poisson kernel, 68 integral, 69, 97 polar set, 80 pole, 16 order of, 16 ,Polya's theorem, 56 polynomial convexity, 55, 62 potential theory, 80 principal part, 16, 34, 48 principle of argument, 20 Phragme n-Lindelof, 26 projective space, 33 proximity function, 91 

removable singularity, 15 residue, 16 Riesz decomposition, 76, 100 Riesz, F., 129 Riesz, M., 111 Riesz theorem, F. & M., 108 Riemann-Lebesgue lemma, 105 Riemann mapping theorem, 30 Riemann sphere, 33 Rouche's theorem, 18 Rudowicz, 129 Runge's theorem, 46 

Schottky's inequality, 40 Schwarz' lemma, 30 Schwarz' reflection principle, 70 second fundamental (main) theorem, 96 

separated sequence, 119 shift operator, 117 simply connected, 22 singular inner function, 114 

Smirnoff, 129 Stegenga, 150 Stein, P., 111 subharmonic function, 71 Szego projection, 107 

three-circle theorem, 80 trigonometric polynomial, 102 

Uchiyama, 140 uniqueness theorem, 14 univalent, 32, 35 

Weierstrass' theorem, 83 Weyl's lemma for analytic functions, 10 for harmonic functions, 70 Wolff, 132, 136 

zero order of, 14 set, 14, 82 

# Universitext

Tracts in Mathematics 

This book provides a concise treatment of topics in complex analysis, suitable for a one-semester course. It is an outgrowth of lectures given by the author over the last ten years at the University of Goteborg and Chalmers University of Technology. While treating classical complex function theory, the author emphasizes connections to real and harmonic analysis, and presents general tools that might be useful in other areas of analysis. The book introduces all of the basic ideas in beginning complex analysis and still has time to reach many topics near the frontier of the subject. It covers classical highlights in the field such as Fatou theorems and some Nevanlinna theory, as well as more recent topics, for example, the corona theorem and the H '-BMO duality. 

The reader is expected to have an understanding of basic integration theory and functional analysis. Many exercises illustrate and sharpen the theory, and extended exercises give the reader an active part in complementing the material presented in the text. 

