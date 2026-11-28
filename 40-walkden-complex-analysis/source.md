MATH20142 

Complex Analysis 

Dr Charles Walkden 

Department of Mathematics The University of Manchester 

$2 7 ^ { \mathrm { t h } }$ January, 2020 

## Contents

0 Preliminaries 2   
1 Introduction 5   
2 Limits and differentiation in the complex plane and the Cauchy-Riemann equations 11   
3 Power series and elementary analytic functions 22   
4 Complex integration and Cauchy's Theorem 37   
5 Cauchy's Integral Formula and Taylor's Theorem 58   
6 Laurent series and singularities 66   
7 Cauchy's Residue Theorem 75   
8 Solutions to Part 1 99   
9 Solutions to Part 2 102   
10 Solutions to Part 3 110   
11 Solutions to Part 4 119   
12 Solutions to Part 5 127   
13 Solutions to Part 6 130   
14 Solutions to Part 7 135 

## 0. Preliminaries

## 0.1 Contact details

The lecturer is Dr. Charles Walkden, Room 2.241, Tel: 0161 275 5805, Email: charles.walkden@manchester.ac.uk. 

My ofice hour is: Monday 10am–11am. If you want to see me at another time then please email me first to arrange a mutually convenient time. 

## 0.2 Course structure

## 0.2.1 Learning outcomes

At the end of the course you will be able to 

prove the Cauchy-Riemann Theorem and its converse and use them to decide whether a given function is holomorphic; 

use power series to define a holomorphic function and calculate its radius of convergence; 

define and perform computations with elementary holomorphic functions such as sin, cos, sinh, cosh, exp, log, and functions defined by power series; 

define the complex integral and use a variety of methods (the Fundamental Theorem of Contour Integration, Cauchy’s Theorem, the Generalised Cauchy Theorem and the Cauchy Residue Theorem) to calculate the complex integral of a given function; 

use Taylor’s Theorem and Laurent’s Theorem to expand a holomorphic function in terms of power series on a disc and Laurent series on an annulus, respectively; 

identify the location and nature of a singularity of a function and, in the case of poles, calculate the order and the residue; 

apply techniques from complex analysis to deduce results in other areas of mathematics, including proving the Fundamental Theorem of Algebra and calculating infinite real integrals, trigonometric integrals, and the summation of series. 

## 0.2.2 Lectures

There will be approximately 21 lectures in total. 

The lecture notes are available on the course webpage. The course webpage is available via Blackboard or directly at 

personalpages.manchester.ac.uk/staff/charles.p.walkden/complex-analysis. 

Please let me know of any mistakes or typos that you find in the notes. 

I will use the visualiser for the majority of the lectures. Each week, I will upload scanned copies of what I write on the visualiser onto the course webpage. 

The lectures will be recorded via the University’s ‘Lecture Capture’ (podcast) system. Remember that Lecture Capture is a useful revision tool but it is not a substitute for attending lectures. The support classes are not podcasted. 

## 0.2.3 Exercises

The lecture notes also contain the exercises (at the end of each section). The exercises are an integral part of the course and you should make a serious attempt at them. 

The lecture notes also contain the solutions to the exercises. I will trust you to have serious attempts at solving the exercises without looking at the solutions. 

## 0.2.4 Tutorials and support classes

The tutorial classes start in Week 2. There are 6 classes for this course but you only need go to one each week. You will be assigned to a class. Attendance at tutorial classes is recorded and monitored by the Teaching and Learning Ofice. If you go to a class other than the one you’ve been assigned to then you will normally be recorded as being absent. 

I try to run the tutorial classes so that the majority of people get some benefit from them. Each week I will prepare a worksheet. The worksheets will normally contain exercises from the lecture notes or from past exam questions. I will often break the exercises down into easier, more manageable, subquestions; the idea is that then everyone in the class can make progress on them within the class. (If you find the material in the examples classes too easy then great!—it means that you are progressing well with the course.) You still need to work on the remaining exercises (and try past exams) in your own time! 

There will be regular Kahoot quizzes in the tutorials. The Kahoot quizzes are designed so that you can get instant feedback on your understanding of important parts of the course. 

I will not normally put the worksheets (or their solutions) on the course webpage. There is nothing on the worksheets that isn’t already contained in either the exercises, lecture notes or past exam papers that are already on the course webpage. The worksheets tell you which exercises are being covered. When the worksheets contain material that you do not already have access to then I will make these available on the course webpage. 

## 0.2.5 Coursework

The coursework for this year will be a closed-book test taking place during Week 7. You can see the time and location on your personalised timetable, available via my.manchester.ac.uk. You will need to know 2,3,4 from the course for the test (this is the material that we will cover in weeks 1–5). 

Your coursework script, with feedback, will be returned to you within 15 working days of the test. You will be able to collect your script from the reception desk in the Alan Turing Building. 

## 0.2.6 The exam

In terms of what is examinable: 

Anything that I cover (including proofs) in the lectures can be regarded as being examinable (unless I explicitly say otherwise in the lectures). 

There may be a small amount of material in these lecture notes that I do not cover in the lectures; this will not be examinable. 

For the avoidance of doubt, the proofs of the following theorems will be discussed in the lectures but are not examinable: Proposition 2.5.2, Theorem 3.3.2, Lemma 3.3.2, Lemma 4.4.2, Proposition 4.5.1, Theorem 4.5.5, Theorem 5.1.1, Theorem 5.2.1, Theorem 6.2.1, Theorem 7.3.1. However, understanding the ideas in the proofs may help you gain a wider understanding of the subject and how diferent parts of the course relate to each other. 

The exercises are at a similar level (in terms of style/dificulty) to the (non-bookwork) parts of the exam. 

## 0.3 Recommended texts

The lecture notes cover everything that is in the course and you probably do not need to buy, or refer to, a book. 

If you do want a text to refer to then the most suitable is 

I.N. Stewart and D.O. Tall, Complex Analysis, Cambridge University Press, 1983. 

(This is also an excellent source of additional exercises.) 

The best book (in my opinion) on complex analysis is 

## L.V. Ahlfors, Complex Analysis, McGraw-Hill, 1979

although it is perhaps too advanced to be used as a substitute for the lectures/lecture notes for this course. There are many other books on complex analysis available either in the library, on Amazon, or online; many will be suitable for this course, although I should also warn you that some are not very good... 

## 1. Introduction

## 1.1 Where we are going

You are already familiar with how to diferentiate and integrate real-valued functions defined on the real line. For example, if $f : \mathbb { R } $ R is defined by $f ( x ) = 3 x ^ { 2 } +$ 2x then you already know that $f ^ { \prime } ( x ) = 6 x + 2$ and that $\textstyle \int f ( x ) d x = x ^ { 3 } + x ^ { 2 } + c .$ You saw how to formally Rdefine diferentiation and integration for functions that map the reals to the reals in the Real Analysis course. In this course, we will look at what it means for functions defined on the complex plane to be diferentiable or integrable and look at ways in which one can integrate complex-valued functions. Surprisingly, the theory turns out to be considerably easier than the real-valued case! Thus the word ‘complex’ in the title refers to the presence of complex numbers, and not that the analysis is harder! 

One of the highlights towards the end of the course is Cauchy’s Residue Theorem. This theorem gives a new method for calculating real integrals that would be dificult or impossible just using techniques that you know from real analysis. For example, let $0 < a < b$ and consider 

$$
\int_ {- \infty} ^ {\infty} \frac {x \sin x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} d x.\tag{1.1.1}
$$

If you try calculating this using techniques that you know (integration by substitution, integration by parts, etc) then you will quickly hit an impasse. However, using complex analysis one can evaluate (1.1.1) in about five lines of work!<sup>1</sup> 

## 1.2 Recap on complex numbers

A complex number is an expression of the form $x + i y$ where $x , y \in \mathbb { R }$ . (Here i denotes $\sqrt { - 1 }$ so that $i ^ { 2 } = - 1 . )$ We denote the set of complex numbers by C. We can represent C as the Argand diagram or complex plane by drawing the point $x + i y \in \mathbb { C }$ as the point with co-ordinates $( x , y )$ in the plane $\mathbb { R } ^ { 2 }$ (see Figure 1.2.1). 

If $a + i b , c + i d \in \mathbb { C }$ then we can add and multiply them as follows 

$$
(a + i b) + (c + i d) = (a + c) + i (b + d)
$$

$$
(a + i b) (c + i d) = a c + i a d + i b c + i ^ {2} b d = (a c - b d) + i (a d + b c).
$$

To divide complex numbers we use the following trick (often referred to as ‘realising the denominator’) 

$$
{\frac {1}{a + i b}} = {\frac {1}{a + i b}} {\frac {a - i b}{a - i b}} = {\frac {a - i b}{a ^ {2} - i ^ {2} b ^ {2}}} = {\frac {a - i b}{a ^ {2} + b ^ {2}}} = {\frac {a}{a ^ {2} + b ^ {2}}} - i {\frac {b}{a ^ {2} + b ^ {2}}}.
$$

We shall often denote a complex number by the letters z or w. Suppose that $z = x + i y$ where $x , y \in \mathbb { R }$ . We call x the real part of z and write $x = \operatorname { R e } ( z )$ . We call y the imaginary part of z and write $y = \operatorname { I m } ( z )$ . (Note: the imaginary part of $x + i y$ is y, and not $i y . )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/d1508fc006959415e8041986bc2ba0c0362157809a7642dc2cf427b408871d52.jpg)



Figure 1.2.1: The Argand diagram or the complex plane. Here $z = x + i y$


We say that $z \in \mathbb { C }$ is real if $\operatorname { I m } ( z ) = 0$ and we say that $z \in \mathbb { C }$ is imaginary if $\mathrm { R e } ( z ) = 0$ In the complex plane, the set of real numbers corresponds to the x-axis (which we will often call the real axis) and the set of imaginary numbers corresponds to the y-axis (which we will often call the imaginary axis). 

I ${ \mathrm { ~ f ~ } } z = x + i y , x , y \in \mathbb { R }$ then we define $\bar { z } = x - i y$ to be the complex conjugate $\operatorname { o f } z .$ 

Let $z = x + i y , x , y \in \mathbb { R }$ . The modulus (or absolute value) of z is 

$$
| z | = \sqrt {x ^ {2} + y ^ {2}} \geq 0.
$$

(If z is real then this is just the usual absolute value.) It is straightforward to check that $| \bar { z } | = | z |$ and that 

$$
z \bar {z} = (x + i y) (x - i y) = x ^ {2} + y ^ {2} = | z | ^ {2}.
$$

Here are some basic properties of $| z | ;$ 

Proposition 1.2.1 

Let $z , w \in \mathbb { C }$ . Then 

(i) $| z | = 0$ if and only $i f z = 0 ,$ ; 

(ii) $| z w | = | z | | w | ;$ 

(iii) $\begin{array} { r } { \left| \frac { 1 } { z } \right| = \frac { 1 } { | z | } \ i f \ z \neq 0 ; } \end{array}$ 

(iv) $| z + w | \leq | z | + | w | ;$ 

(v) $\begin{array} { r } { | | z | - | w | | \leq | z - w | . } \end{array}$ 

Remark. The inequality $| z + w | \leq | z | + | w |$ is often called the triangle inequality. The inequality $| | z | - | w | | \leq | z - w |$ is often called the reverse triangle inequality. 

Proof. Parts (i), (ii) and (iii) follow easily from the definition of $| z |$ . We leave (v) as an exercise (see Exercise 1.6). To see (iv), first note that ${ \mathrm { i f ~ } } z = x + i y$ then $\operatorname { R e } ( z ) = x \leq$ 

${ \sqrt { x ^ { 2 } + y ^ { 2 } } } = | z |$ . Then 

$$
\begin{array}{r c l} | z + w | ^ {2} & = & (z + w) \overline {{(z + w)}} \\ & = & (z + w) (\bar {z} + \bar {w}) \\ & = & z \bar {z} + w \bar {w} + z \bar {w} + \bar {z} w \\ & = & | z | ^ {2} + | w | ^ {2} + z \bar {w} + \overline {{z \bar {w}}} \\ & = & | z | ^ {2} + | w | ^ {2} + 2 \operatorname{Re} (z \bar {w}) \text {using Exercise 1.5(iv)} \\ & \leq & | z | ^ {2} + | w | ^ {2} + 2 | z \bar {w} | \\ & = & | z | ^ {2} + | w | ^ {2} + 2 | z | | \bar {w} | \\ & = & | z | ^ {2} + | w | ^ {2} + 2 | z | | w | \\ & = & (| z | + | w |) ^ {2}. \end{array}
$$

Let $z \neq 0$ . If we plot the point z in the complex plane then $| z |$ denotes the length of the vector joining the origin 0 to the point z. See Figure 1.2.2. The angle θ in Figure 1.2.2 is 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/93686b131541a2e3992f8c452dfc7bc1d8e83ebb42284788664779610905f65b.jpg)



Figure 1.2.2: The modulus $| z |$ and argument arg z of $z .$


called the argument of z and we write $\theta = \arg z$ . We have that tan $\theta = y / x$ . Note that θ is not uniquely determined: if we replace θ by θ + 2nπ, $n \in \mathbb { Z }$ , then we get the same point. However, there is a unique value of θ such that $- \pi < \theta \leq \pi ;$ this is called the principal value of arg z. We write $\mathrm { A r g } ( z )$ for the principal value of the argument of z. 

Let $z \in \mathbb { C }$ . We can represent z in polar co-ordinates as follows. First write $z = x + i y$ and draw z in the complex plane; see Figure 1.2.3. Then $x = r$ cos θ and $y = r$ sin θ where θ is the argument of z and $r = \sqrt { x ^ { 2 } + y ^ { 2 } } = | z |$ . We call $( r , \theta )$ the polar co-ordinates of z and write $z = r ( \cos \theta + i \sin \theta )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/d609decb3c13b2a824c20ef91096bbe70712f8bf84efcfa29fe442437a2e0034.jpg)



Figure 1.2.3: If z has polar co-ordinates $( r , \theta )$ then the real part of $z$ is r cos $\theta$ and the imaginary part of z is r sin $\theta ,$ and conversely.


## Exercises for Part 1

The following exercises are provided for you to revise complex numbers. 

## Exercise 1.1

Write the following expressions in the form $x + i y , x , y \in \mathbb { R }$ 

$$
\mathrm{(i)} (3 + 4 i) ^ {2}; \mathrm{(ii)} \frac {2 + 3 i}{3 - 4 i}; \mathrm{(iii)} \frac {1 - 5 i}{3 i - 1}; \mathrm{(iv)} \frac {1 - i}{1 + i} - i + 2; \mathrm{(v)} \frac {1}{i}.
$$

## Exercise 1.2

Find the modulus, the argument and the principal value of the argument for the following complex numbers: 

$$
\mathrm{(i)} 2 i; \mathrm{(ii)} - 1 - i \sqrt {3}; \mathrm{(iii)} - 4.
$$

## Exercise 1.3

By writing $z = x + i y$ find all solutions of the following equations: 

$$
\mathrm{(i)} z ^ {2} = - 5 + 1 2 i; \mathrm{(ii)} z ^ {2} + 4 z + 1 2 - 6 i = 0.
$$

## Exercise 1.4

Let $z , w \in \mathbb { C }$ . Show that (i) ${ \mathrm { R e } } ( z \pm w ) = { \mathrm { R e } } ( z ) \pm { \mathrm { R e } } ( w ) , { \mathrm { ~ ( i i ) ~ } } { \mathrm { I m } } ( z \pm w ) = { \mathrm { I m } } ( z ) \pm { \mathrm { I m } } ( w )$ Give examples to show that neither $\operatorname { R e } ( z w ) = \operatorname { R e } ( z ) \operatorname { R e } ( w )$ nor $\operatorname { I m } ( z w ) = \operatorname { I m } ( z ) \operatorname { I m } ( w )$ hold in general. 

## Exercise 1.5

Let $z , w \in \mathbb { C }$ . Show that ${ \mathrm { ( i ) ~ } } \overline { { { z \pm w } } } = \bar { z } \pm \bar { w } \mathrm { , ~ ( i i ) ~ } \overline { { { z w } } } = \bar { z } \bar { w } .$ , (iii) $\begin{array} { r } { \overline { { \left( \frac { 1 } { z } \right) } } = \frac { 1 } { \left( \bar { z } \right) } \mathrm { ~ i f ~ } z \ne 0 , } \end{array}$ (iv) $z + { \bar { z } } = 2 \operatorname { R e } ( z ) , ( \mathbf { v } ) \ z - { \bar { z } } = 2 i \operatorname { I m } ( z )$ 

## Exercise 1.6

Let $z , w \in \mathbb { C }$ . Show, using the triangle inequality, that the reverse triangle inequality holds: 

$$
| | z | - | w | | \leq | z - w |.
$$

## Exercise 1.7

Draw the set of all $z \in \mathbb { C }$ satisfying the following conditions 

$$
\text {(i)} \operatorname{Re} (z) > 2; \text {(ii)} 1 <   \operatorname{Im} (z) <   2; \text {(iii)} | z | <   3; \text {(iv)} | z - 1 | <   | z + 1 |.
$$

## Exercise 1.8

(i) Let $z , w \in \mathbb { C }$ and write them in polar form as $z = r ( \cos \theta + i \sin \theta ) , w = s ( \cos \phi + i \sin \phi )$ where $r , s > 0$ and $\theta , \phi \in \mathbb { R }$ . Compute the product zw. Hence, using formulæ for cos $( \theta + \phi )$ and sin $( \theta + \phi )$ , show that arg $z w = \arg z + \arg w$ (we write arg $z _ { 1 } = \arg z _ { 2 }$ if the principal argument of $z _ { 1 }$ difers from that of z<sub>2</sub> by 2kπ with $k \in \mathbb { Z } )$ . 

(ii) By induction on $n ,$ derive De Moivre’s Theorem: (cos $\theta + i \sin \theta ) ^ { n } = \cos n \theta + i \sin n \theta .$ 

(iii) Use De Moivre’s Theorem to derive formulæ for cos 3θ, sin 3θ, cos $4 \theta ,$ sin $4 \theta$ in terms of cos θ and sin θ. 

## Exercise 1.9

Let $w _ { 0 } \neq 0$ be a complex number such that $| w _ { 0 } | = r$ and arg $w _ { 0 } = \theta$ . Find the polar forms of all the solutions $z { \mathrm { ~ t o ~ } } z ^ { n } = w _ { 0 }$ , where $n \geq 1$ is a positive integer. 

## Exercise 1.10

Let $\mathrm { A r g } ( z )$ denote the principal value of the argument of z. Give an example to show that, in general, $\mathrm { A r g } ( z _ { 1 } z _ { 2 } ) \neq \mathrm { A r g } ( z _ { 1 } ) + \mathrm { A r g } ( z _ { 2 } )$ (c.f. Exercise 1.8(i)). 

## Exercise 1.11

Try evaluating the integral in (1.1.1), i.e. 

$$
\int_ {- \infty} ^ {\infty} \frac {x \sin x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} d x
$$

using the methods that you already know (substitution, partial fractions, integration by parts, etc). (There will be a prize for anyone who can do this integral by hand in under 2 pages using such methods!) 

# 2. Limits and diferentiation in the complex plane and the Cauchy-Riemann equations

## 2.1 Open sets and domains

In real analysis, one normally studies functions $f : ( a , b )  \mathbb { R } , f : [ a , b ]  \mathbb { R } { \mathrm { ~ o r ~ } } f : \mathbb { R } t o \mathbb { R }$ where $( a , b ) \subset \mathbb { R }$ is an open interval or $[ a , b ] \subset \mathbb { R }$ is a closed interval. Usually, when talking about continuity or diferentiability in real analysis, one studies functions defined on open intervals or on the entire real line. This is often because, when studying whether a function $f : ( a , b )  \mathbb { R }$ is continuous or diferentiable at a point $x _ { 0 } \in ( a , b )$ , we want to be able to look at points x near to $x _ { 0 }$ (either to the left or to the right of x<sub>0</sub>) and then take the limit at $x  x _ { 0 }$ . We will need the appropriate generalisation to complex analysis of the notion of ‘defined on a open interval’ that captures similar behaviour. 

A major diference between real and complex analysis is that the geometry of the complex plane is far richer than that of the real line. For example, the only connected subsets of R are intervals, whereas there are far more complicated connected subsets in C (‘connected’ has a rigorous meaning, but for now you can assume that a subset is connected if it ‘looks’ connected: i.e. any two points in the subset can be joined by a line that does not leave the subset). We need to make precise what we mean by convergence, open sets (generalising open intervals), etc, in $\mathbb { C }$ 

Remark. Throughout, we use (rather than ) to denote ‘is a subset of’. Thus $A \subset B$ means that A is a subset (indeed, possibly equal to) B. 

Definition. Let $z _ { 0 } \in \mathbb { C }$ and let $\varepsilon > 0$ . We write 

$$
B _ {\varepsilon} (z _ {0}) = \{z \in \mathbb {C} | | z - z _ {0} | <   \varepsilon \}
$$

to denote the open disc in C of complex numbers that are distance at most $\varepsilon$ from $z _ { \mathrm { 0 } }$ . We call $B _ { \varepsilon } ( z _ { 0 } )$ the ε-neighbourhood of $z _ { \mathrm { 0 } }$ 

Definition. Let $D \subset \mathbb { C } .$ . We say that D is an open set if for every $z _ { 0 } \in D$ there exists $\varepsilon > 0$ such that $B _ { \varepsilon } ( z _ { 0 } ) \subset D$ 

Definition. We call a set D closed if its complement $\mathbb { C } \setminus D$ is open 

Remark. Note that a set is closed precisely when the complement is open. A very common mistake is to think that ‘closed’ means ‘not open’: this is not the case, and it is easy to write down examples of sets that are neither open nor closed (can you think of any?). 

In our setting, one can often decide whether a set is open or not by looking at it and thinking carefully. (A more rigorous treatment of open sets is given in the MATH20122 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/710e51cd58c31a3fb024f8d947af48c6402c3217997f5589c22ccb8e0ee5ff88.jpg)



Figure 2.1.1: The open disc $B _ { r } ( z _ { 0 } )$ with centre $z _ { \mathrm { 0 } }$ and radius $r > 0$ . This is an open set as, given any point $z \in \mathbb { C }$ , we can find another open disc centred at z that is contained in $B _ { r } ( z _ { 0 } )$


Metric Spaces course.) For example, any open disc $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < r \}$ is an open set; see Figure 2.1.1 

We will also need the notion of a polygonal arc in $\mathbb { C }$ . Let $z _ { 0 } , z _ { 1 } \in \mathbb { C }$ . We denote the straight line from $z _ { \mathrm { 0 } }$ to $z _ { 1 }$ by $[ z _ { 0 } , z _ { 1 } ]$ . Now let $z _ { 0 } , z _ { 1 } , \dots , z _ { r } \in \mathbb { C }$ . We call the union of the straight lines $[ z _ { 0 } , z _ { 1 } ] , [ z _ { 1 } , z _ { 2 } ] , \dotsc , [ z _ { r - 1 } , z _ { r } ]$ a polygonal arc joining $z _ { \mathrm { 0 } }$ to $z _ { r }$ . 

Open subsets of $\mathbb { C }$ may be very complicated. We will only be interested in ‘nice’ open sets called domains. 

Definition. Let $D \subset \mathbb { C }$ be a non-empty set. Then we say that $D$ is a domain if 

(i) D is open; 

(ii) given any two point $z _ { 1 } , z _ { 2 } \in D$ , there exists a polygonal arc contained in D that joins $z _ { 1 }$ to $z _ { 2 }$ 

Examples. 

(i) The open disc $\left\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < r \right\}$ centred at $z _ { 0 } \in \mathbb { C }$ and of radius r is a domain. 

(ii) An annulus $\left\{ z \in \mathbb { C } \mid r _ { 1 } < | z - z _ { 0 } | < r _ { 2 } \right\}$ is a domain. 

(iii) A half-plane such as $\{ z \in \mathbb { C } \mid \operatorname { R e } ( z ) > a \}$ is a domain. 

(iv) A closed disc $\left\{ z \in \mathbb { C } \mid | z - z _ { 0 } | \leq r \right\}$ or a closed half-plane $\{ z \in \mathbb { C } \mid \operatorname { R e } ( z ) \geq a \}$ are not domains as they are not open sets. 

(v) The set $D = \{ z \in \mathbb { C } \mid \operatorname { I m } ( z ) \neq 0 \}$ , corresponding to the complex plane with the real axis deleted, is not a domain. Although it is an open set, there are points (such as $i ,$ i) that cannot be connected by a polygonal arc lying entirely in $D .$ 

See Figure 2.1.2 for examples of domains. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/c22bd048e5204eeb09bb29320bc6b64442b499914e12ec0962dc9d720b1486f3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/f783c9f4c47d9e6afce28bad82632eb645b7a4708ed1f1c50c4db3b3f8a993bb.jpg)



Figure 2.1.2: In (i), D is a domain. In (ii) D is not a domain as it is not connected.


## 2.2 Limits of complex sequences

Let $z _ { n } \in \mathbb { C }$ be a sequence of complex numbers. We say that $z _ { n }  z \ \mathrm { a s } \ n  \infty$ if: for all $\varepsilon > 0$ there exists $N \in  { \mathbb { N } }$ such that if $n \geq N$ then $| z _ { n } - z | < \varepsilon .$ . (Equivalently, we may say that $z _ { n }  z \mathrm { i f } | z _ { n } - z |$ is a null sequence.) 

## Lemma 2.2.1

Let $z _ { n } \in \mathbb { C }$ and write $z _ { n } = x _ { n } + i y _ { n } , x _ { n } , y _ { n } \in \mathbb { R }$ . Then $z _ { n }$ converges if and only if $x _ { n }$ and $y _ { n }$ converge. 

Proof. Suppose that $z _ { n }  z$ and write $z = x + i y$ . Then 

$$
| x _ {n} - x | \leq \sqrt {| x _ {n} - x | ^ {2} + | y _ {n} - y | ^ {2}} = | z _ {n} - z | \rightarrow 0
$$

as $n \to \infty$ . Hence $x _ { n } \to x .$ . A similar argument show that $y _ { n } \to y$ 

Conversely, suppose that $x _ { n } \to x$ and $y _ { n } \to y$ . Then 

$$
| z _ {n} - z | = \sqrt {| x _ {n} - x | ^ {2} + | y _ {n} - y | ^ {2}} \rightarrow 0
$$

so that $z _ { n }  z .$ 

## 2.3 Complex functions and continuity

Let $D \subset \mathbb { C } , D \neq \emptyset$ . A function $f : D  \mathbb { C }$ is a rule that assigns to each point $z \in D$ an image $f ( z ) \in \mathbb { C }$ 

Write $z = x + i y$ . Then saying that f is a function is equivalent to saying that there are two real-valued functions $u ( x , y )$ and $v ( x , y )$ of the two real variables $x , y$ such that 

$$
f (z) = u (x, y) + i v (x, y).
$$

Example. Let $f ( z ) = z ^ { 2 }$ . Then $f ( x + i y ) = ( x + i y ) ^ { 2 } = x ^ { 2 } - y ^ { 2 } + 2 i x y$ . Here $u ( x , y ) =$ $x ^ { 2 } - y ^ { 2 } , v ( x , y ) = 2 x y .$ 

Example. Let $\begin{array} { r } { f ( z ) = \bar { z } . } \end{array}$ Then $f ( x + i y ) = x - i y$ . Here $u ( x , y ) = x , v ( x , y ) = - y ,$ 

Let D be a domain and let $f : D  \mathbb { C }$ . Let $z _ { 0 } \in D$ . We say that lim $_ { 1 z  z _ { 0 } } f ( z ) = \ell \ ( \mathrm { o r } ,$ equivalently, $f ( z )$ tends to ℓ as z tends to $z _ { 0 } ) \ \mathrm { i f } ,$ for all $\varepsilon > 0$ , there exists $\delta > 0$ such that $\mathrm { i f } \ z \in D$ and $0 < | z - z _ { 0 } | < \delta$ then $| f ( z ) - \ell | < \varepsilon$ 

That is, $f ( z ) \to \ell { \mathrm { ~ a s ~ } } z \to z _ { 0 }$ means that $\operatorname { i f } z$ is very close (but not equal to) $z _ { \mathrm { 0 } }$ then $f ( z )$ is very close to ℓ. Note that in this definition we do not need to know the value of $f ( z _ { 0 } )$ 

Example. Let $f : \mathbb { C } \to \mathbb { C }$ be defined by $f ( z ) ~ = ~ 1 ~ \mathrm { i f } ~ z ~ \neq ~ 0$ and $f ( 0 ) = 0$ . Then $\begin{array} { r } { \operatorname* { l i m } _ { z \to 0 } f ( z ) = 1 } \end{array}$ . Here $\begin{array} { r } { \operatorname* { l i m } _ { z \to 0 } f ( z ) \neq f ( 0 ) } \end{array}$ 

We will be interested in functions which do behave nicely when taking limits. 

Definition. Let D be a domain and let $f : D  \mathbb { C }$ be a function. We say that $f$ is continuous at $z _ { 0 } \in D { \mathrm { ~ i f ~ } }$ 

$$
\lim _ {z \to z _ {0}} f (z) = f (z _ {0}).
$$

We say that $f$ is continuous on D if it is continuous at $z _ { \mathrm { 0 } }$ for all $z _ { 0 } \in D$ 

Continuity obeys the same rules as in Real Analysis. In particular, suppose that $f , g$ : $D \to \mathbb { C }$ are complex functions which are continuous at $z _ { \mathrm { 0 } }$ . Then 

$$
f (z) + g (z), f (z) g (z), c f (z) (c \in \mathbb {C})
$$

are all continuous at $z _ { \mathrm { 0 } }$ , as is $f ( z ) / g ( z )$ provided that $g ( z _ { 0 } ) \neq 0$ 

## 2.4 Diferentiable functions

Let us first consider how one diferentiates real valued functions defined on R. You will cover this properly in the Real Analysis course, and some of you will have seen ‘diferentiation from first principles’ at A-level or high school. Let $( a , b ) \subset \mathbb { R }$ be an open interval and let $f : ( a , b )  \mathbb { R }$ be a function. Let $x _ { 0 } \in ( a , b )$ . The idea is that $f ^ { \prime } ( x _ { 0 } )$ is the slope of the graph of $f$ at the point $x _ { 0 }$ . Heuristically, one takes a point x that is near $x _ { 0 }$ and looks at the gradient of the straight line drawn between the points $( x _ { 0 } , f ( x _ { 0 } ) )$ and $( x , f ( x ) )$ on the graph of $f ;$ this is an approximation to the slope at $x _ { 0 }$ , and becomes more accurate as $x$ approaches $x _ { 0 }$ . We then say that $f$ is diferentiable at $x _ { 0 }$ if this limit exists, and define the derivative of $f$ at $x _ { 0 }$ to be the value of this limit. 

Definition. Let $( a , b ) \subset \mathbb { R }$ be an interval and let $x _ { 0 } \in ( a , b )$ . A function $f : ( a , b ) $ R is diferentiable at $x _ { 0 }$ if 

$$
f ^ {\prime} (x _ {0}) = \lim _ {x \to x _ {0}} \frac {f (x) - f (x _ {0})}{x - x _ {0}}\tag{2.4.1}
$$

exists. We call $f ^ { \prime } ( x _ { 0 } )$ the derivative of $f$ at $x _ { 0 }$ . We say that $f$ is diferentiable if it is diferentiable at all points $x _ { 0 } \in \left( a , b \right)$ 

Remark. Notice that there are two ways that x can approach $x _ { 0 } \colon$ x can either approach x<sub>0</sub> from the left or from the right. The definition of the derivative in (2.4.1) requires the limit to exist from both the left and the right and for the value of these limits to be the same. 

(As an aside, one could instead look at left-handed and right-handed derivatives. For example, consider $f ( x ) = \left| x \right|$ defined on R. The left-handed derivative at 0 is 

$$
\lim _ {x \to 0 -} \frac {f (x) - f (0)}{x - 0} = \lim _ {x \to 0 -} \frac {- x}{x} = - 1
$$

and the right-handed derivative at $0$ is 

$$
\lim _ {x \to 0 +} \frac {f (x) - f (0)}{x - 0} = \lim _ {x \to 0 -} \frac {x}{x} = 1.
$$

(Here $x  0 - \ ( x  0 + )$ means x tends to 0 from the left-hand side (right-hand side, respectively).) Thus the left-handed and right-handed derivatives are not equal, so $f$ is not diferentiable at the origin. This corresponds to our intuition, as the graph of the function $f ( x ) = \left| x \right|$ has a corner at the origin and so there is no well-defined tangent.) 

Remark. The above remark illustrates why we are interested in functions defined on open sets: we want to approach the point $x _ { 0 }$ from either side. If $f$ was defined on the closed interval $[ a , b ]$ then we could only consider right-handed derivatives at a (and left-handed derivatives at b). 

The generalisation to complex functions is as one would expect. 

Definition. Let $D \subset \mathbb { C }$ be an open set and let $f : D  \mathbb { C }$ be a function. Let $z _ { 0 } \in D$ . We say that $f$ is diferentiable at $z _ { \mathrm { 0 } }$ if 

$$
f ^ {\prime} (z _ {0}) = \lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}}\tag{2.4.2}
$$

exists. (Note that in (2.4.2) we are allowing z to converge to $z _ { \mathrm { 0 } }$ from any direction.) We call $f ^ { \prime } ( z _ { 0 } )$ the derivative of $f$ at $z _ { \mathrm { 0 } }$ . If $f$ is diferentiable at every point $z _ { 0 } \in D$ then we say that $f$ is diferentiable on $D$ 

Remark. Sometimes we use the notation 

$$
\frac {d f}{d z} (z _ {0})
$$

to denote the derivative of $f$ at $z _ { \mathrm { 0 } }$ . 

Remark. Although the definition of diferentiability of a function in complex analysis is, essentially, the same as the definition in real analysis, we lose many of the geometrical interpretations of the derivative. For example, one cannot easily interpret $f ^ { \prime } ( z _ { 0 } )$ as the gradient or slope of $f$ at $z _ { \mathrm { 0 } }$ . As another example, in real analysis one can normally interpret points $x _ { 0 }$ for which $f ^ { \prime } ( x _ { 0 } ) = 0$ as turning points or local maxima/minima of $f$ . The notion of a local maximum or local minimum does not exist in complex analysis; this is because there is no natural ordering on the set of complex numbers. 

Diferentiability is a very strong property for a complex function to possess; it is much stronger than the real case. For example (as we shall see) there are many functions that are diferentiable when restricted to the real axis but that are not diferentiable as a function defined on C. For this reason, we shall often use the following alternative terminology. 

Definition. Suppose that $f : D \to \mathbb { C }$ is diferentiable on a domain D. Then we say that $f$ is holomorphic on D. If f is defined on a domain D and is holomorphic on that domain then we say that f is holomorphic. 

The higher derivatives are defined similarly, and we denote them by 

$$
f ^ {\prime \prime} (z _ {0}), f ^ {\prime \prime \prime} (z _ {0}), \ldots , f ^ {(n)} (z _ {0}).
$$

Example. Let $f ( z ) = z ^ { 2 }$ , defined on C. Let $z _ { 0 } \in \mathbb { C }$ be any point. Then 

$$
\lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} = \lim _ {z \to z _ {0}} \frac {z ^ {2} - z _ {0} ^ {2}}{z - z _ {0}} = \lim _ {z \to z _ {0}} \frac {(z + z _ {0}) (z - z _ {0})}{z - z _ {0}} = \lim _ {z \to z _ {0}} z + z _ {0} = 2 z _ {0}.
$$

Hence $f ^ { \prime } ( z _ { 0 } ) = 2 z _ { 0 }$ for all $z _ { 0 } \in \mathbb { C }$ . Thus f is diferentiable at every point in $\mathbb { C }$ and so is a holomorphic function on C. 

All of the standard rules of diferentiable functions continue to hold in the complex case: 

## Proposition 2.4.1

Let $f , g$ be holomorphic on D. Let $c \in \mathbb { C }$ . Then the following hold: 

(i) sum rule: $( f + g ) ^ { \prime } = f ^ { \prime } + g ^ { \prime }$ 

(ii) scalar rule: $( c f ) ^ { \prime } = c f ^ { \prime } ;$ 

(iii) product rule: $( f g ) ^ { \prime } = f ^ { \prime } g + f g ^ { \prime } ,$ 

(iv) quotient rule: $\begin{array} { r } { \left( \frac { f } { g } \right) ^ { \prime } = \frac { f ^ { \prime } g - f g ^ { \prime } } { g ^ { 2 } } , } \end{array}$ 

(v) chain rule: $( f \circ g ) ^ { \prime } = f ^ { \prime } \circ g \cdot g ^ { \prime } .$ 

Proof. The proofs are all very simple modifications of the corresponding arguments in the real-valued case. (Usually the only modification needed is to replace the absolute value $| \cdot |$ defined on R with the modulus $| \cdot |$ defined on C.) ✷ 

We will need the following fact. 

## Proposition 2.4.2

Suppose that f is diferentiable at $z _ { \mathrm { 0 } }$ . Then f is continuous at $z _ { \mathrm { 0 } }$ . 

Proof. To show that f is continuous, we need to show that lim $_ { 1 z  z _ { 0 } } f ( z ) = f ( z _ { 0 } )$ , i.e. $\begin{array} { r } { \operatorname* { l i m } _ { z \to z _ { 0 } } f ( z ) - f ( z _ { 0 } ) = 0 } \end{array}$ . Note that 

$$
\lim _ {z \to z _ {0}} f (z) - f (z _ {0}) = \lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} (z - z _ {0}) = f ^ {\prime} (z _ {0}) \times 0 = 0,
$$

as required. 

## 2.5 The Cauchy-Riemann equations

Throughout, let D be a domain. Let $z = x + i y \in D$ . Let $f : D  \mathbb { C }$ be a complex valued function. We write f as the sum of its real part and imaginary part by setting 

$$
f (z) = u (x, y) + i v (x, y)
$$

where $u , v : D \to \mathbb { R }$ are real-valued functions. 

Example. Let $f ( z ) = z ^ { 3 }$ . Then 

$$
f (z) = z ^ {3} = (x + i y) ^ {3} = x ^ {3} - 3 x y ^ {2} + i (3 x ^ {2} y - y ^ {3}) = u (x, y) + i v (x, y)
$$

where $u ( x , y ) = x ^ { 3 } - 3 x y ^ { 2 }$ and $v ( x , y ) = 3 x ^ { 2 } y - y ^ { 3 }$ 

If f is diferentiable, then the Cauchy-Riemann equations give two relationships between u and v. To state them, we need to recall the notion of a partial derivative. 

Definition. Suppose that $g ( x , y )$ is a real-valued function depending on two co-ordinates $x , y$ . Define 

$$
\frac {\partial g}{\partial x} (x, y) = \lim _ {h \to 0} \frac {g (x + h , y) - g (x , y)}{h}, \frac {\partial g}{\partial y} (x, y) = \lim _ {k \to 0} \frac {g (x , y + k) - g (x , y)}{k}
$$

(if these limits exist). For brevity (and provided there is no confusion), we leave out the $( x , y )$ and write 

$$
\frac {\partial g}{\partial x}, \frac {\partial g}{\partial y}.
$$

Thus, to calculate $\partial g / \partial x$ we treat y as a constant and diferentiate with respect to $x ,$ and to calculate $\partial g / \partial y$ we treat x as a constant and diferentiate with respect to $y .$ 

## Theorem 2.5.1 (The Cauchy-Riemann Theorem)

Let $f : D  \mathbb { C }$ and write $f ( x + i y ) = u ( x , y ) + i v ( x , y )$ . Suppose that f is diferentiable at $z _ { 0 } = x _ { 0 } + i y _ { 0 }$ . Then 

(i) the partial derivatives 

$$
\frac {\partial u}{\partial x}, \frac {\partial u}{\partial y}, \frac {\partial v}{\partial x}, \frac {\partial v}{\partial y}
$$

exist at $( x _ { 0 } , y _ { 0 } )$ and 

(ii) the following relations hold 

$$
\frac {\partial u}{\partial x} (x _ {0}, y _ {0}) = \frac {\partial v}{\partial y} (x _ {0}, y _ {0}), \frac {\partial u}{\partial y} (x _ {0}, y _ {0}) = - \frac {\partial v}{\partial x} (x _ {0}, y _ {0}).\tag{2.5.1}
$$

Remark. The relationships in (2.5.1) are called the Cauchy-Riemann equations. 

Proof. Recall from (2.4.2) that to calculate $f ^ { \prime } ( z _ { 0 } )$ we look at points that are close to z and then let these points tend to z. The trick is to calculate $f ^ { \prime } ( z _ { 0 } )$ in two diferent ways: by looking at points that converge to $z _ { \mathrm { 0 } }$ horizontally, and by looking at points that converge to $z _ { \mathrm { 0 } }$ vertically. 

Let h be real and consider $z _ { 0 } + h = ( x _ { 0 } + h ) + i y _ { 0 }$ . Then as $h  0$ we have $z _ { 0 } + h  z _ { 0 }$ Hence 

$$
\begin{array}{l l l} f ^ {\prime} (z _ {0}) & = & \lim _ {h \to 0} \frac {f (z _ {0} + h) - f (z _ {0})}{h} \\ & = & \lim _ {h \to 0} \frac {u (x _ {0} + h , y _ {0}) + i v (x _ {0} + h , y _ {0}) - u (x _ {0} , y _ {0}) - i v (x _ {0} , y _ {0})}{h} \\ & = & \lim _ {h \to 0} \frac {u (x _ {0} + h , y _ {0}) - u (x _ {0} , y _ {0})}{h} + i \frac {v (x _ {0} + h , y _ {0}) - v (x _ {0} , y _ {0})}{h} \\ & = & \frac {\partial u}{\partial x} (x _ {0}, y _ {0}) + i \frac {\partial v}{\partial x} (x _ {0}, y _ {0}). \end{array}\tag{2.5.2}
$$

Now take k to be real and consider $z _ { 0 } + i k = x _ { 0 } + i ( y _ { 0 } + k )$ . Then as $k  0$ we have $z _ { 0 } + i k  z _ { 0 }$ . Hence 

$$
\begin{array}{r c l} f ^ {\prime} (z _ {0}) & = & \lim _ {k \to 0} \frac {f (z _ {0} + i k) - f (z _ {0})}{i k} \\ & = & \lim _ {k \to 0} \frac {u (x _ {0} , y _ {0} + k) + i v (x _ {0} , y _ {0} + k) - u (x _ {0} , y _ {0}) - i v (x _ {0} , y _ {0})}{i k} \\ & = & \lim _ {k \to 0} \frac {u (x _ {0} , y _ {0} + k) - u (x _ {0} , y _ {0})}{i k} + i \frac {v (x _ {0} , y _ {0} + k) - v (x _ {0} , y _ {0})}{i k} \\ & = & - i \frac {\partial u}{\partial y} (x _ {0}, y _ {0}) + \frac {\partial v}{\partial y} (x _ {0}, y _ {0}), \end{array}\tag{2.5.3}
$$

recalling that $1 / i = - i$ . Comparing the real and imaginary parts of (2.5.2) and (2.5.3) gives the result. ✷ 

Example. We can use the Cauchy-Riemann equations to examine whether the function $f ( z ) = { \bar { z } }$ might be diferentiable on $\mathbb { C } .$ Note that writing $z = x + i y$ allows us to write $f ( z ) = { \bar { z } } = x - i y$ . Hence $f ( z ) = u ( x , y ) + i v ( x , y )$ with $u ( x , y ) = x$ and $v ( x , y ) = - y$ . Now 

$$
{\frac {\partial u}{\partial x}} = 1, {\frac {\partial u}{\partial y}} = 0, {\frac {\partial v}{\partial x}} = 0, {\frac {\partial v}{\partial y}} = - 1.
$$

Hence there are no points at which 

$$
{\frac {\partial u}{\partial x}} = {\frac {\partial v}{\partial y}}
$$

so that $f ( z ) = { \bar { z } }$ is not diferentiable at any point in $\mathbb { C } .$ 

Remark. Notice however that $f ( z ) ~ = ~ \bar { z }$ is continuous at every point in $\mathbb { C } .$ Hence $f ( z ) ~ = ~ { \bar { z } }$ is an example of an everywhere continuous but nowhere diferentiable function. Such functions also exist in real analysis, but they are much harder to write down and considerably harder to study (one of the simplest is known as Weierstrass’ function $\textstyle w ( x ) = \sum _ { n = 0 } ^ { \infty } 2 ^ { - n \alpha }$ cos $2 \pi b ^ { n } x$ where $\alpha \in ( 0 , 1 ) , b \geq 2 ;$ such functions are still of interest in Pcurrent research). 

We have seen that if $f$ is diferentiable at $z _ { \mathrm { 0 } }$ then the partial derivatives of $u$ and v exist at $z _ { \mathrm { 0 } }$ and the Cauchy-Riemann equations are satisfied. One could ask whether the converse is true: if the Cauchy-Riemann equations are satisfied at the point $z _ { \mathrm { 0 } }$ then is $f$ diferentiable at $z _ { 0 } ?$ The answer is no, as the following example shows. Define 

$$
f (x + i y) = \left\{ \begin{array}{l l} 0 \text {   if   } (x, y) \text {   lies   on   either   the   } x \text {   or   } y \text {   axes }, \\ 1 \text {   otherwise }. \end{array} \right.
$$

Note that if we write $f ( x + i y ) = u ( x , y ) + i v ( x , y )$ then $u ( x , y ) = f ( x + i y )$ and $v ( x , y ) = 0$ Then at the origin 

$$
\frac {\partial u}{\partial x} (0, 0) = \lim _ {h \to 0} \frac {u (h , 0) - u (0 , 0)}{h} = \lim _ {h \to 0} \frac {0 - 0}{h} = \lim _ {h \to 0} 0 = 0
$$

and similarly $\partial u / \partial y ( 0 , 0 )$ . Clearly, $\partial v / \partial x , \partial v / \partial y$ are all equal to zero at the origin. Hence the partial derivatives exist at the origin and the Cauchy-Riemann equations hold at the origin, so that the conclusions of the Cauchy-Riemann Theorem hold at the origin. However, f is not continuous at the origin; this is because $h + i h  0$ as $h  0$ but $1 = f ( h + i h ) \not \to$ $f ( 0 ) = 0 { \mathrm { ~ a s ~ } } h \to 0$ . As f is not continuous at the $\mathrm { { o r i g i n } }$ , it cannot be diferentiable at the origin. 

The problem with the above example is that in the definition of diferentiability (2.4.2) we need to let z tend to $z _ { \mathrm { 0 } }$ in an arbitrary way. In calculating the partial derivatives we only know what happens at z tends to $z _ { \mathrm { 0 } }$ either horizontally or vertically. Hence we need some extra hypotheses on $u , v$ at $z _ { 0 } ;$ the correct hypotheses are to assume the continuity of the partial derivatives. 

Proposition 2.5.2 (Converse to the Cauchy-Riemann Theorem) Let $f : D  \mathbb { C }$ be a continuous function and write $f ( x + i y ) = u ( x , y ) + i v ( x , y )$ . Let $z _ { 0 } = x _ { 0 } + i y _ { 0 } \in D$ . Suppose that 

$$
\frac {\partial u}{\partial x}, \frac {\partial u}{\partial y}, \frac {\partial v}{\partial x}, \frac {\partial v}{\partial y}
$$

exist and are continuous at $z _ { \mathrm { 0 } }$ , and further suppose that the Cauchy-Riemann equations hold at $z _ { \mathrm { 0 } }$ . Then f is diferentiable at $z _ { \mathrm { 0 } }$ 

Proof. The proof is based on the following lemma; we omit the proof. 

## Lemma 2.5.3

Suppose that $\partial w / \partial x , \partial w / \partial y$ exist at $( x _ { 0 } , y _ { 0 } )$ and ∂w/∂x is continuous at $( x _ { 0 } , y _ { 0 } )$ . Then there exist functions $\varepsilon ( h , k )$ and $\eta ( h , k )$ such that 

$$
w \left(x _ {0} + h, y _ {0} + k\right) - w \left(x _ {0}, y _ {0}\right) = h \left(\frac {\partial w}{\partial x} \left(x _ {0}, y _ {0}\right) + \varepsilon (h, k)\right) + k \left(\frac {\partial w}{\partial y} \left(x _ {0}, y _ {0}\right) + \eta (h, k)\right)
$$

and $\varepsilon ( h , k ) , \eta ( h , k ) \to 0$ as $h , k \to 0$ 

Now consider $z = z _ { 0 } + h + i k$ . Applying the above lemma to both u and v we can write 

$$
\begin{array}{l l} f (z) - f (z _ {0}) \\ = & u (x _ {0} + h, y _ {0} + k) + i v (x _ {0} + h, y _ {0} + k) - u (x _ {0}, y _ {0}) - i v (x _ {0}, y _ {0}) \\ = & h \left(\frac {\partial u}{\partial x} + \varepsilon_ {1}\right) + k \left(\frac {\partial u}{\partial y} + \eta_ {1}\right) + i h \left(\frac {\partial v}{\partial x} + \varepsilon_ {2}\right) + i k \left(\frac {\partial v}{\partial y} + \eta_ {2}\right) \end{array}
$$

where $\varepsilon _ { 1 } , \varepsilon _ { 2 } , \eta _ { 1 } , \eta _ { 2 }  0$ as $h , k \to 0$ 

Using the Cauchy-Riemann equations we can write the above expression as 

$$
\begin{array}{r c l} f (z) - f (z _ {0}) & = & (h + i k) \left(\frac {\partial u}{\partial x} + i \frac {\partial v}{\partial x}\right) + h \varepsilon_ {1} + k \eta_ {1} + i h \varepsilon_ {2} + i k \eta_ {2} \\ & = & (z - z _ {0}) \left(\frac {\partial u}{\partial x} + i \frac {\partial v}{\partial x}\right) + \rho \end{array}
$$

where $\rho = h \varepsilon _ { 1 } + k \eta _ { 1 } + i h \varepsilon _ { 2 } + i k \eta _ { 2 }$ . Hence 

$$
\frac {f (z) - f (z _ {0})}{z - z _ {0}} = \frac {\partial u}{\partial x} + i \frac {\partial v}{\partial x} + \frac {\rho}{z - z _ {0}}
$$

and so it remains to show that $\rho / ( z - z _ { 0 } ) \to 0 \ \mathrm { a s } \ z \to z _ { 0 }$ . To see this, note that 

$$
\left| \frac {\rho}{z - z _ {0}} \right| = \frac {| \rho |}{\sqrt {h ^ {2} + k ^ {2}}} \leq \frac {| h | | \varepsilon_ {1} | + | k | | \eta_ {1} | + | h | | \varepsilon_ {2} | + | k | | \eta_ {2} |}{\sqrt {h ^ {2} + k ^ {2}}} \leq | \varepsilon_ {1} | + | \eta_ {1} | + | \varepsilon_ {2} | + | \eta_ {2} |
$$

which tends to zero as $h , k \to 0$ 

## Exercises for Part 2

## Exercise 2.1

Which of the following sets are domains? 

(i) $\{ z \in \mathbb { C } \mid \operatorname { I m } ( z ) > 0 \}$ 

(ii) $\{ z \in \mathbb { C } \mid \operatorname { R e } ( z ) > 0 , \ | z | < 2 \}$ 

(iii) $\left\{ z \in \mathbb { C } \mid \left. z \right. \le 6 \right\}$ 

(iv) $\left\{ z \in \mathbb { C } \mid | z | < 2 \right\} \cup \left\{ z \in \mathbb { C } \mid | z | > 4 \right\}$ 

## Exercise 2.2

Using the definition in (2.4.2), diferentiate the following complex functions from first principles: 

$$
\text {(i)} f (z) = z ^ {2} + z; \text {(ii)} f (z) = 1 / z (z \neq 0); \text {(iii)} f (z) = z ^ {3} - z ^ {2}.
$$

## Exercise 2.3

(i) In each of the following cases, write $f ( z )$ in the form $u ( x , y ) + i v ( x , y )$ where $z = x + i y$ and $u , v$ are real-valued functions. 

$$
(a) f (z) = z ^ {2}; (b) f (z) = \frac {1}{z} (z \neq 0).
$$

(ii) Show that u and v satisfy the Cauchy-Riemann equations everywhere for (a), and for all $z \neq 0$ in (b). 

(iii) Write the function $f ( z ) = | z |$ in the form $u ( x , y ) + i v ( x , y )$ . Using the Cauchy-Riemann equations, decide whether there are any points in C at which f is diferentiable. 

## Exercise 2.4

(i) Show that the Cauchy-Riemann equations hold for the functions u, v given by $u ( x , y ) =$ $x ^ { 3 } - 3 x y ^ { 2 } , \ v ( x , y ) = 3 x ^ { 2 } y - y ^ { 3 }$ . Show that $u , v$ are the real and imaginary parts of a holomorphic function $f : \mathbb { C } \to \mathbb { C }$ 

(ii) Show that the Cauchy-Riemann equations hold for the functions u, v given by 

$$
u (x, y) = \frac {x ^ {4} - 6 x ^ {2} y ^ {2} + y ^ {4}}{(x ^ {2} + y ^ {2}) ^ {4}}, v (x, y) = \frac {4 x y ^ {3} - 4 x ^ {3} y}{(x ^ {2} + y ^ {2}) ^ {4}}
$$

where $( x , y ) \neq ( 0 , 0 )$ 

Show that u, v are the real and imaginary parts of a holomorphic function $f : \mathbb { C } \backslash \{ 0 \} $ C. 

## Exercise 2.5

Let $f ( z ) = { \sqrt { | x y | } }$ where $z = x + i y$ 

(i) Show from the definition (2.4.2) that f is not diferentiable at the origin. 

(ii) Show however that the Cauchy-Riemann equations are satisfied at the origin. Why does this not contradict Proposition 2.5.2? 

## Exercise 2.6

Suppose that $f ( z ) = u ( x , y ) + i v ( x , y )$ is holomorphic. Use the Cauchy-Riemann equations to show that both u and v satisfy Laplace’s equation: 

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0
$$

(you may assume that the second partial derivatives exist and are continuous). (Functions which satisfy Laplace’s equation are called harmonic functions.) 

## Exercise 2.7

Let $f ( z ) = z ^ { 3 } , f : \mathbb { C } \to \mathbb { C }$ . Determine real-valued functions u, v so that $f ( z ) = u ( x , y ) \cdot$ + $i v ( x , y )$ (where $z = x + i y )$ . Verify that both u and v satisfy Laplace’s equation. 

## Exercise 2.8

Suppose $f ( z ) = u ( x , y ) + i v ( x , y )$ is holomorphic on C. Suppose we know that $u ( x , y ) =$ $x ^ { 5 } - 1 0 x ^ { 3 } y ^ { 2 } + 5 x y ^ { 4 }$ . By using the Cauchy-Riemann equations, find all the possible forms of $v ( x , y )$ 

(The Cauchy Riemann equations have the following remarkable implication: suppose $f ( z ) = u ( x , y ) + i v ( x , y )$ is holomorphic and that we know a formula for $u ,$ then we can recover v (up to a constant); similarly, if we know v then we can recover u (up to a constant). Hence for complex diferentiable functions, the real part of a function determines the imaginary part (up to constants), and vice versa.) 

## Exercise 2.9

Suppose that 

$$
u (x, y) = x ^ {3} - k x y ^ {2} + 1 2 x y - 1 2 x
$$

for some constant $k \in \mathbb { C }$ . Find all values of k for which u is the real part of a holomorphic function $f : \mathbb { C } \to \mathbb { C }$ 

## Exercise 2.10

Show that if $f : \mathbb { C } \to \mathbb { C }$ is holomorphic and f has a constant real part then f is constant. 

## Exercise 2.11

Show that the only holomorphic function $f : \mathbb { C } \to \mathbb { C }$ of the form $f ( x + i y ) = u ( x ) + i v ( y )$ is given by $f ( z ) = \lambda z + a$ for some $\lambda \in \mathbb { R }$ and $a \in \mathbb { C }$ 

## Exercise 2.12

Suppose that $f ( z ) = u ( x , y ) + i v ( x , y ) , f : \mathbb { C } \to \mathbb { C } ,$ is a holomorphic function and that 

$$
2 u (x, y) + v (x, y) = 5 \text {   for   all   } z = x + i y \in \mathbb {C}.
$$

Show that $f$ is constant. 

## 3. Power series and elementary analytic functions

## 3.1 Recap on convergence and absolute convergence of series

Recall that we have already discussed what it means for an infinite sequence of complex numbers to converge. Recall that if $s _ { n } \in \mathbb { C }$ then we say that $s _ { n }$ converges to $s \in \mathbb { C }$ if for all $\varepsilon > 0$ there exists $N \in  { \mathbb { N } }$ such that $\left| s - s _ { n } \right| < \varepsilon$ for all $n \geq N$ 

Let $z _ { k } \in \mathbb { C }$ . We say that the series $\textstyle \sum _ { k = 0 } ^ { \infty } z _ { k }$ converges if the sequence of partial sums $\textstyle s _ { n } = \sum _ { k = 0 } ^ { n } z _ { k }$ Pconverges. The limit of this sequence of partial sums is called the sum of the Pseries. A series which does not converge is called divergent. 

Remark. One can show (see Exercise 3.1) that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is convergent if, and only if, both $\scriptstyle \sum _ { n = 0 } ^ { \infty } \operatorname { R e } ( z _ { n } )$ and $\scriptstyle \sum _ { n = 0 } ^ { \infty } \operatorname { I m } ( z _ { n } )$ are convergent. 

We will need a stronger property than just convergence. 

Definition. Let $z _ { n } \in \mathbb { C }$ . We say that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is absolutely convergent if the real series $\textstyle \sum _ { n = 0 } ^ { \infty } \left| z _ { n } \right|$ is convergent. 

## Lemma 3.1.1

Suppose that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is absolutely convergent. Then $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is convergent. 

Proof. Suppose that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is absolutely convergent. Let $z _ { n } ~ = ~ x _ { n } + i y _ { n }$ . Then $| x _ { n } | , | y _ { n } | \leq | z _ { n } |$ P. Hence by the comparison test, the real series $\textstyle \sum _ { n = 0 } ^ { \infty } x _ { n }$ and $\textstyle \sum _ { n = 0 } ^ { \infty }$ y<sub>n</sub> are absolutely convergent. As $x _ { n } , y _ { n }$ are real, we know that 

$$
\left| \sum_ {n = 0} ^ {\infty} x _ {n} \right| \leq \sum_ {n = 0} ^ {\infty} | x _ {n} |, \left| \sum_ {n = 0} ^ {\infty} y _ {n} \right| \leq \sum_ {n = 0} ^ {\infty} | y _ {n} |,
$$

so that $\textstyle \sum _ { n = 0 } ^ { \infty } x _ { n }$ and $\textstyle \sum _ { n = 0 } ^ { \infty } y _ { n }$ are convergent. By the above remark, $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is convergent. ✷ 

Remark. It is easy to give an example of a series which is convergent but not absolutely convergent. In fact, we can give an example using real series. Recall that $\scriptstyle \sum _ { n = 0 } ^ { \infty } ( - 1 ) ^ { n } / n$ is convergent but $\begin{array} { r } { \sum _ { n = 0 } ^ { \infty } | ( - 1 ) ^ { n } / n | = \sum _ { n = 0 } ^ { \infty } 1 / n } \end{array}$ is divergent. 

The reason for working with absolutely convergent series is that they behave well when multiplied together. Indeed, two series which converge absolutely may be multiplied in a similar way to two finite sums. First note that if we have two finite sums then we can multiply them together systematically as follows: 

$$
\begin{array}{r l} & (a _ {0} + a _ {1} + a _ {2} + a _ {3} + \dots + a _ {n}) (b _ {0} + b _ {1} + b _ {2} + b _ {3} + \dots + b _ {n}) \\ = & (a _ {0} b _ {0}) + (a _ {0} b _ {1} + a _ {1} b _ {0}) + (a _ {0} b _ {2} + a _ {1} b _ {1} + a _ {2} b _ {0}) + (a _ {0} b _ {3} + a _ {1} b _ {2} + a _ {2} b _ {1} + a _ {3} b _ {0}) + \dots \end{array}
$$

For absolutely convergent series the following proposition holds. (We remark that Proposition 3.1.2 is not true in general if one of the infinite series converges but is not absolutely convergent.) 

## Proposition 3.1.2

Let $a _ { n } , b _ { n } \in \mathbb { C }$ . Suppose that $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n }$ and $\textstyle \sum _ { n = 0 } ^ { \infty } b _ { n }$ are absolutely convergent. Then 

$$
\left(\sum_ {n = 0} ^ {\infty} a _ {n}\right) \left(\sum_ {n = 0} ^ {\infty} b _ {n}\right) = \sum_ {n = 0} ^ {\infty} c _ {n}
$$

where $c _ { n } = a _ { 0 } b _ { n } + a _ { 1 } b _ { n - 1 } + a _ { 2 } b _ { n - 2 } + \cdot \cdot \cdot + a _ { n } b _ { 0 }$ and $\textstyle \sum _ { n = 0 } ^ { \infty } c _ { n }$ is absolutely convergent. 

Proof. Omitted. 

From real analysis or sequences and series, you know some tests to see whether a real series converges. The same tests continue to hold for complex series and we state them below as propositions. 

Proposition 3.1.3 (The ratio test) 

Let $z _ { n } \in \mathbb { C }$ . Suppose that 

$$
\lim _ {n \to \infty} \frac {| z _ {n + 1} |}{| z _ {n} |} = \ell .\tag{3.1.1}
$$

$H \ell < 1$ then $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is absolutely convergent. $H \ell > 1$ then $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ diverges. 

Remark. If $\ell = 1$ in (3.1.1) then we can say nothing: the series may converge absolutely, it may converge but not absolutely converge, or it may diverge. 

Proposition 3.1.4 (The root test) 

Let $z _ { n } \in \mathbb { C } .$ Suppose that 

$$
\lim _ {n \to \infty} | z _ {n} | ^ {1 / n} = \ell .\tag{3.1.2}
$$

$H \ell < 1$ then $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is absolutely convergent. $H \ell > 1$ then $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ diverges. 

Remark. Again, if $\ell = 1$ in (3.1.2) then we can say nothing: the series may converge absolutely, it may converge but not absolutely converge, or it may diverge. 

Example. Consider the series 

$$
\sum_ {n = 0} ^ {\infty} \frac {i ^ {n}}{2 ^ {n}}.
$$

Here $z _ { n } = i ^ { n } / 2 ^ { n }$ . We can use the ratio test to show that this series converges absolutely. Indeed, note that 

$$
\left| \frac {z _ {n + 1}}{z _ {n}} \right| = \left| \frac {i ^ {n + 1}}{2 ^ {n + 1}} \frac {2 ^ {n}}{i ^ {n}} \right| = \left| \frac {i}{2} \right| = \frac {1}{2}.
$$

Hence lim $\rvert _ { n  \infty } \lvert z _ { n + 1 } / z _ { n } \rvert = 1 / 2 < 1$ and so by the ratio test the series converges absolutely. 

We could also have used the root test to show that this series converges absolutely. To see this, note that 

$$
\left| z _ {n} \right| ^ {1 / n} = \left| \frac {i ^ {n}}{2 ^ {n}} \right| ^ {1 / n} = \left(\frac {1}{2 ^ {n}}\right) ^ {1 / n} = 1 / 2.
$$

Hence lim $_ { n  \infty } | z _ { n } | ^ { 1 / n } = 1 / 2 < 1$ <sub>and</sub> <sub>so</sub> <sub>by</sub> <sub>the</sub> <sub>root</sub> <sub>test</sub> <sub>the</sub> <sub>series</sub> <sub>converges</sub> <sub>absolutely.</sub> 

## 3.2 Power series and the radius of convergence

Definition. A series of the form $\scriptstyle \sum _ { n = 0 } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n }$ where $a _ { n } \in \mathbb { C } , z \in \mathbb { C }$ is called a power series at $z _ { \mathrm { 0 } }$ 

By changing variables and replacing $z - z _ { 0 }$ by z we need only consider power series at $0 ,$ i.e. power series of the form 

$$
\sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}.
$$

When does a power series converge? Let 

$$
R = \sup \left\{r \geq 0 \mid \text { there   exists } z \in \mathbb {C} \text { such   that } | z | = r \text { and } \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} \text { converges } \right\}.
$$

(We allow $R = \infty$ if no finite supremum exists.) 

Theorem 3.2.1 

Let $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ be a power series and let R be defined as above. Then 

(i) $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges absolutely for $| z | < R ;$ 

(ii) $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ diverges for $| z | > R$ 

Remark. We cannot say what happens in the case when $| z | = R { \mathrm { : } }$ the power series may converge, it may converge but not absolutely converge, or it may diverge. 

Proof. Let $z \in \mathbb { C }$ be such that $| z | < R$ . Choose $z _ { 1 } \in \mathbb { C }$ such that $| z | < | z _ { 1 } | \leq R$ and such that $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z _ { 1 } ^ { n }$ converges. As $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z _ { 1 } ^ { n }$ converges, it follows that $a _ { n } z _ { 1 } ^ { n } \to 0$ as $n  \infty .$ Hence $| a _ { n } z _ { 1 } ^ { n } | \to 0$ as $n  \infty$ P. It follows that $\vert a _ { n } z _ { 1 } ^ { n } \vert$ is a bounded sequence; that is, there exists $K > 0$ such that $| a _ { n } z _ { 1 } ^ { n } | < K$ for all n. Let $q = | z | / | z _ { 1 } |$ . As $| z | < | z _ { 1 } |$ , we have that $q < 1$ . Now 

$$
\left| a _ {n} z ^ {n} \right| = \left| a _ {n} z _ {1} ^ {n} \right| \left| \frac {z}{z _ {1}} \right| ^ {n} <   K q ^ {n}.
$$

Hence by the comparison test, $\scriptstyle \sum _ { n = 0 } ^ { \infty } \left| a _ { n } z ^ { n } \right|$ converges (noting that $\textstyle \sum _ { n = 0 } ^ { \infty } K q ^ { n } = K / ( 1 - q ) )$ Hence $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ Pconverges absolutely, and so converges. 

PNow suppose that $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z _ { 2 } ^ { n }$ diverges. $\mathrm { I f } \ | z | \ > \ | z _ { 2 } |$ and $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges then Pthe above paragraph shows that $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z _ { 2 } ^ { n }$ Pmust also converge, a contradiction. Hence $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ diverges. 

These two facts show that R must exist. 

Definition. The number R given in Theorem 3.2.1 is called the radius of convergence of the power series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ . We call the set $\{ z \in \mathbb { C } \mid | z | < R \}$ the disc of convergence. 

We would like some ways of computing the radius of convergence of a power series. 

Proposition 3.2.2 

Let $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ be a power series. 

(i) $\scriptstyle H \operatorname* { l i m } _ { n \to \infty } | a _ { n + 1 } | / | a _ { n } |$ exists then 

$$
\frac {1}{R} = \lim _ {n \to \infty} \frac {| a _ {n + 1} |}{| a _ {n} |}.
$$

(ii) $\scriptstyle H \operatorname* { l i m } _ { n \to \infty } | a _ { n } | ^ { 1 / n }$ exists then 

$$
{\frac {1}{R}} = \lim _ {n \to \infty} | a _ {n} | ^ {1 / n}.
$$

(Here we interpret $1 / 0$ as  and $1 / \infty \ a s \ 0 . )$ 

Remark. If the limit in (i) exists then the limit in (ii) exists and they give the same answer for the radius of convergence. It is straightforward to find examples of sequences $a _ { n }$ for which the limit in (ii) exists but the limit in (i) does not. 

Remark. You may wonder why we state the above formulæ in terms of $1 / R$ rather than R, given that this introduces the extra notational dificulty of how to interpret $1 / 0$ and $1 / \infty$ . The reason is to make the formulæ in Proposition 3.2.2 resemble the ratio test and the root test (Propositions 3.1.3 and 3.1.4, respectively) for the convergence of infinite series. 

Example. Consider 

$$
\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n}.
$$

Here $a _ { n } = 1 / n$ . In this case 

$$
\left| \frac {a _ {n + 1}}{a _ {n}} \right| = \frac {n}{n + 1} \rightarrow 1 = \frac {1}{R}
$$

as $n \to \infty$ . Hence the radius of convergence is equal to 1. 

Example. Consider 

$$
\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}}.
$$

Here $a _ { n } = 1 / 2 ^ { n }$ . Using Proposition 3.2.2(i) we can calculate the radius of convergence as 

$$
{\frac {1}{R}} = \lim _ {n \to \infty} {\frac {| a _ {n + 1} |}{| a _ {n} |}} = \lim _ {n \to \infty} {\frac {2 ^ {n}}{2 ^ {n + 1}}} = \lim _ {n \to \infty} {\frac {1}{2}} = {\frac {1}{2}}
$$

so that $R = 2$ . Alternatively, we could use Proposition 3.2.2(ii) and see that 

$$
\frac {1}{R} = \lim _ {n \rightarrow \infty} | a _ {n} | ^ {1 / n} = \lim _ {n \rightarrow \infty} \left(\frac {1}{2 ^ {n}}\right) ^ {1 / n} = \frac {1}{2}
$$

so that again $R = 2$ 

Proof of Proposition 3.2.2. We prove (i). Suppose that $\left| { a _ { n + 1 } } / { a _ { n } } \right|$ converges to a limit, say $\ell ,$ as $n  \infty ,$ i.e. 

$$
\lim _ {n \to \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| = \ell .
$$

Then 

$$
\lim _ {n \to \infty} \frac {| a _ {n + 1} z ^ {n + 1} |}{| a _ {n} z ^ {n} |} \to \ell | z |.
$$

By the ratio test, the power series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges for $\ell | z | < 1$ and diverges for $\ell | z | > 1$ P. Hence the radius of convergence $R = 1 / \ell$ 

We prove (ii). Suppose that $| a _ { n } | ^ { 1 / n }  \ell$ as $n \to \infty$ . By the root test, the power series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges if lim $\begin{array} { r } { \mathfrak { l } _ { n \to \infty } | a _ { n } z ^ { n } | ^ { 1 / n } = \operatorname* { l i m } _ { n \to \infty } | a _ { n } | ^ { 1 / n } | z | = \ell | z | < 1 } \end{array}$ and diverges if $\begin{array} { r } { \operatorname* { l i m } _ { n \to \infty } | a _ { n } z ^ { n } | ^ { 1 / n } = \operatorname* { l i m } _ { n \to \infty } | a _ { n } | ^ { 1 / n } | z | = \ell | z | > 1 } \end{array}$ . Hence the radius of convergence $R = 1 / \ell .$ 

Remark. It may happen that neither of the limits in (i) nor (ii) of Proposition 3.2.2 exist. However, there is a formula for the radius of convergence R that works for any power series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ 

Let $x _ { n }$ be a sequence of real numbers. For each n, consider $\operatorname* { s u p } _ { k \geq n } x _ { k }$ . As n increases, this sequence decreases. Recall that any decreasing sequence of reals converges. Hence 

$$
\lim _ {n \to \infty} \left\{\sup _ {k \geq n} x _ {k} \right\}
$$

exists (although it may be equal to $\infty )$ . We denote the limit by lim su ${ \mathrm { p } } _ { n \to \infty } x _ { n }$ . Thus lim sup $x _ { n }$ exists for any sequence $x _ { n }$ . (One can show that if $\quad \operatorname* { l i m } _ { n \to \infty } x _ { n } = \ell$ then lim s ${ \mathrm { 1 p } } _ { n \to \infty } x _ { n } =$ ℓ.) 

With this definition, it is always the case that 

$$
\frac {1}{R} = \limsup _ {n \to \infty} | a _ {n} | ^ {1 / n}.
$$

## 3.3 Diferentiation of power series

We know that for a polynomial 

$$
p (z) = a _ {0} + a _ {1} z + \dots + a _ {n} z ^ {n}
$$

the derivative is given by 

$$
p ^ {\prime} (z) = a _ {1} + 2 a _ {2} z + \dots + n a _ {n} z ^ {n - 1}.
$$

This suggests that a power series 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}\tag{3.3.1}
$$

can be diferentiated term by term to give 

$$
f ^ {\prime} (z) = \sum_ {n = 1} ^ {\infty} n a _ {n} z ^ {n - 1}.\tag{3.3.2}
$$

However, because we are dealing with infinite sums, this needs to be proved. There are two steps to this: (i) we have to show that if (3.3.1) converges for $| z | < R$ then (3.3.2) converges for $| z | < R$ , and (ii) that $f ( z )$ is diferentiable for $| z | < R$ and the derivative is given by (3.3.2). 

Let $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ have radius ofconvergence R. Then $\begin{array} { r } { g ( z ) = \sum _ { n = 1 } ^ { \infty } n a _ { n } z ^ { n - 1 } } \end{array}$ converges for $| z | < R$ 

Proof. Let $| z | < R$ and choose r such that $| z | < r < R .$ . Then $\textstyle \sum _ { n = 1 } ^ { \infty } a _ { n } r ^ { n }$ converges Pabsolutely. Hence the summands must be bounded, so there exists $K > 0$ such that $| a _ { n } r ^ { n } | < K$ for all $n \geq 0$ 

Let $q = | z | / r$ and note that $0 < q < 1$ . Then 

$$
\left| n a _ {n} z ^ {n - 1} \right| = n \left| a _ {n} \right| \left| \frac {z}{r} \right| ^ {n - 1} r ^ {n - 1} <   n \frac {K}{r} q ^ {n - 1}.
$$

But $\scriptstyle \sum _ { n = 1 } ^ { \infty } n q ^ { n - 1 }$ converges to $( 1 - q ) ^ { - 2 }$ . Hence by the comparison test, $\scriptstyle \sum _ { n = 0 } ^ { \infty } \left| n a _ { n } z ^ { n - 1 } \right|$ Pconverges. Hence $\scriptstyle \sum _ { n = 0 } ^ { \infty } n a _ { n } z ^ { n - 1 }$ converges absolutely and so converges. ✷ 

## Theorem 3.3.2

Let $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ have radius of convergence R. Then $f ( z )$ is holomorphic on the disc Pof convergence $\{ z \in \mathbb { C } \mid | z | < R \}$ and $\begin{array} { r } { f ^ { \prime } ( z ) = \sum _ { n = 1 } ^ { \infty } n a _ { n } z ^ { n - 1 } } \end{array}$ 

Proof. Let $\begin{array} { r } { g ( z ) = \sum _ { n = 1 } ^ { \infty } n a _ { n } z ^ { n - 1 } } \end{array}$ . By Lemma 3.3.1 we know that this converges for $| z | < R$ 

We have to show that if $| z _ { 0 } | < R$ then $f ( z )$ is diferentiable at $z _ { \mathrm { 0 } }$ and, moreover, the derivative is equal to $g ( z _ { 0 } )$ , i.e. we have to show that $\mathrm { i f } \ | z _ { 0 } | < R$ then 

$$
f ^ {\prime} (z _ {0}) := \lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} = g (z _ {0})
$$

or equivalently 

$$
\lim _ {z \to z _ {0}} \left(\frac {f (z) - f (z _ {0})}{z - z _ {0}} - g (z _ {0})\right) = 0.
$$

For any $N \geq 1$ we have the following 

$$
\begin{array}{r l} & {\frac {f (z) - f (z _ {0})}{z - z _ {0}} - g (z _ {0})} \\ & {\quad = \sum_ {n = 1} ^ {\infty} \left(a _ {n} \frac {z ^ {n} - z _ {0} ^ {n}}{z - z _ {0}} - n a _ {n} z _ {0} ^ {n - 1}\right)} \\ & {\quad = \sum_ {n = 1} ^ {\infty} \left(a _ {n} (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \dots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1}) - n a _ {n} z _ {0} ^ {n - 1}\right)} \\ & {\quad = \sum_ {n = 1} ^ {\infty} a _ {n} (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \dots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1} - n z _ {0} ^ {n - 1})} \\ & {\quad = \sum_ {n = 1} ^ {N} a _ {n} (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \dots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1} - n z _ {0} ^ {n - 1})} \\ & {\qquad + \sum_ {n = N + 1} ^ {\infty} a _ {n} (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \dots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1} - n z _ {0} ^ {n - 1})} \\ & {\quad = \Sigma_ {1, N} (z) + \Sigma_ {2, N} (z), \mathrm{say}.} \end{array}
$$

Let $\varepsilon > 0$ . Choose r such that $| z _ { 0 } | < r < R$ . Then, as in the proof of Lemma 3.3.1, $\scriptstyle \sum _ { n = 1 } ^ { \infty } n a _ { n } r ^ { n - 1 }$ is absolutely convergent. Hence we can choose $N = N ( \varepsilon )$ such that 

$$
\sum_ {n = N + 1} ^ {\infty} | n a _ {n} r ^ {n - 1} | <   \frac {\varepsilon}{4}.
$$

Since $| z _ { 0 } | < r ,$ provided z is close enough to $z _ { \mathrm { 0 } }$ so that $| z | < r$ then we have that 

$$
| \Sigma_ {2, N} (z) | \leq \sum_ {n = N + 1} ^ {\infty} 2 n | a _ {n} | r ^ {n - 1} <   \frac {\varepsilon}{2}.\tag{3.3.3}
$$

Now consider $\Sigma _ { 1 , N } ( z )$ . This is a polynomial in z and so is a continuous function. Note that $\Sigma _ { 1 , N } ( z _ { 0 } ) = 0$ . Hence, as $z  z _ { 0 }$ , we have that $\Sigma _ { 1 , N } ( z ) \to 0$ . Hence, provided z is close enough to z<sub>0</sub> we have that 

$$
| \Sigma_ {1, N} (z) | <   \frac {\varepsilon}{2}.\tag{3.3.4}
$$

Finally, if z is close enough to $z _ { \mathrm { 0 } }$ so that both (3.3.3) and (3.3.4) hold then 

$$
\begin{array}{r c l} \left| \frac {f (z) - f (z _ {0})}{z - z _ {0}} - g (z _ {0}) \right| & = & | \Sigma_ {1, N} (z) + \Sigma_ {2, N} (z) | \\ & \leq & | \Sigma_ {1, N} (z) | + | \Sigma_ {2, N} (z) | \\ & \leq & \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon . \end{array}
$$

As ε is arbitrary, it follows that $f ^ { \prime } ( z _ { 0 } ) = g ( z )$ 

The above two results have a very important consequence. If $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges for $| z | < R$ Pthen we can diferentiate it as many times as we like within the disc of convergence. 

## Proposition 3.3.3

Let $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ have radius of convergence R. Then all of the higher derivatives $f ^ { \prime } , f ^ { \prime \prime } , f ^ { \prime \prime \prime } , \ldots , f ^ { ( k ) } , \ldots .$ of f exist for z within the disc of convergence. Moreover, 

$$
f ^ {(k)} (z) = \sum_ {n = k} ^ {\infty} n (n - 1) \cdot \cdot \cdot (n - k + 1) a _ {n} z ^ {n - k} = \sum_ {n = k} ^ {\infty} \frac {n !}{(n - k) !} a _ {n} z ^ {n - k}.
$$

Proof. This is a simple induction on $k .$ 

Instead of using a power series at the origin, by replacing z by $z - z _ { 0 }$ we can consider a power series at the point $z _ { \mathrm { 0 } }$ . (This will be useful later on when we look at Taylor series.) Suppose that $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ has disc of convergence $| z | < R$ . Then, replacing z by $z - z _ { 0 }$ P, we have that the power series $\begin{array} { r } { g ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n } } \end{array}$ has disc of convergence $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < R \}$ . That is, the power series $g ( z )$ converges for all z inside the disc with centre $z _ { \mathrm { 0 } }$ and radius $R .$ . Moreover, inside this disc of convergence all the higher derivatives of $g$ exist and 

$$
g ^ {(k)} (z) = \sum_ {n = k} ^ {\infty} \frac {n !}{(n - k) !} a _ {n} (z - z _ {0}) ^ {n - k}.
$$

## 3.4 Special functions

## 3.4.1 The exponential function

You have probably already met the exponential function $\textstyle e ^ { x } = \sum _ { n = 0 } ^ { \infty } x ^ { n } / n !$ , certainly in the Pcase when x is real. Here we study the (complex) exponential function. 

Definition. The exponential function is defined to be the power series 

$$
\exp z = \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !}.
$$

By Proposition 3.2.2(i) we see that the radius of convergence R for exp z is given by 

$$
{\frac {1}{R}} = \lim _ {n \to \infty} {\frac {n !}{(n + 1) !}} = \lim _ {n \to \infty} {\frac {1}{n + 1}} = 0
$$

so that $R = \infty$ . Hence this series has radius convergence $\infty ,$ and so converges absolutely for all $z \in \mathbb { C }$ 

By Theorem 3.3.2 we may diferentiate term-by-term to obtain 

$$
{\frac {d}{d z}} \exp z = \sum_ {n = 1} ^ {\infty} n {\frac {z ^ {n - 1}}{n !}} = \sum_ {n = 1} ^ {\infty} {\frac {z ^ {n - 1}}{(n - 1) !}} = \sum_ {n = 0} ^ {\infty} {\frac {z ^ {n}}{n !}} = \exp z,
$$

which we already knew to be true in the real-valued case. 

In the real case we know that if $x , y \in \mathbb { R }$ then $e ^ { x + y } = e ^ { x } e ^ { y }$ . This is also true in the complex-valued case, and the proof involves a neat trick. First we need the following fact: 

## Lemma 3.4.1

Suppose that $f$ is holomorphic on a domain D and $f ^ { \prime } ( z ) = 0$ for all $z \in D$ . Then $f$ is constant on $D .$ 

Remark. This is well-known in the real case: a function with zero derivative must be constant. The proof in the complex case is somewhat more involved and we omit it. (See Stewart and Tall, p.71.) 

## Proposition 3.4.2

Let $z _ { 1 } , z _ { 2 } \in \mathbb { C }$ . Then ex $\mathrm { p } ( z _ { 1 } + z _ { 2 } ) = \exp ( z _ { 1 } ) \exp ( z _ { 2 } )$ 

Proof. Let $c \in \mathbb { C }$ and define the function $f ( z ) = \exp ( z ) \exp ( c - z )$ . Then 

$$
f ^ {\prime} (z) = \exp (z) \exp (c - z) - \exp (z) \exp (c - z) = 0
$$

by the product rule. Hence by Lemma 3.4.1 we must have that $f ( z )$ is constant; in particular this constant must be $f ( 0 ) = \exp c .$ . Hence $\arg ( z ) \exp ( c - z ) = \exp ( c )$ . Putting $c = z _ { 1 } + z _ { 2 }$ and $z = z _ { 1 }$ gives the result. ✷ 

Remark. In particular, if we take $z _ { 1 } = z$ and $z _ { 2 } = - z$ in Proposition 3.4.2 then we have that 

$$
1 = \exp 0 = \exp (z - z) = \exp (z) \exp (- z).
$$

Hence $\exp z \neq 0$ for any $z \in \mathbb { C }$ . (We already knew that $e ^ { x } = 0$ has no real solutions; now we know that it has no complex solutions either.) 

Finally, we want to connect the real number e to the complex exponential function. We define e to be the real number $e = \exp 1$ . Then, iterating Proposition 3.4.2 inductively, we obtain 

$$
e ^ {n} = \exp (1) ^ {n} = \exp (1 + \dots + 1) = \exp n.
$$

For a rational number $m / n \ ( n > 0 )$ we have that 

$$
(\exp (m / n)) ^ {n} = \exp (n m / n) = \exp (m) = e ^ {m}
$$

so that $\exp ( m / n ) = e ^ { m / n }$ . Thus the notation $e ^ { z } = \exp z$ does not conflict with the usual definition of $e ^ { x }$ when z is real. Hence we shall normally write $e ^ { z }$ for exp z. In particular, if we write $z = x +$ iy then Proposition 3.4.2 tells us that 

$$
e ^ {x + i y} = e ^ {x} e ^ {i y}.
$$

We already understand real exponentials $e ^ { x }$ . Hence to understand complex exponentials we need to understand expressions of the form $e ^ { i y }$ 

## 3.4.2 Trigonometric functions

Define 

$$
\cos z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !}, \sin z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !}.
$$

$\mathrm { B y }$ Proposition 3.2.2(i) it is straightforward to check that these converge absolutely for all $z \in \mathbb { C }$ 

Substituting $z = - z$ we see that cos is an even function and that sin is an odd function, i.e. 

$$
\cos (- z) = \cos z, \sin (- z) = - \sin z.
$$

Moreover, $\cos ( 0 ) = 1 , \sin ( 0 ) = 0$ 

By Theorem 3.3.2 we can diferentiate term-by-term to see that 

$$
{\frac {d}{d z}} \cos z = - \sin z, {\frac {d}{d z}} \sin z = \cos z.
$$

Term-by-term addition of the power series for cos z and sin z shows that 

$$
\exp i z = \cos z + i \sin z.
$$

Replacing z by z we see that $e ^ { - i z } = \cos z - i \sin z$ . Hence 

$$
\cos z = \frac {1}{2} (e ^ {i z} + e ^ {- i z}), \sin z = \frac {1}{2 i} (e ^ {i z} - e ^ {- i z}).
$$

Squaring the above expressions and adding them gives $\cos ^ { 2 } z + \sin ^ { 2 } z = 1$ . These are all expressions that we already knew in the case when z is a real number; now we know that they continue to hold when z is any complex number. Carrying on in the same way, one can prove the addition formulæ $\cos ( z _ { 1 } + z _ { 2 } ) = \cos z _ { 1 } \cos z _ { 2 } - \sin z _ { 1 } \sin z _ { 2 } ,$ , etc, for complex $z _ { 1 } , z _ { 2 }$ , and all the other usual trigonometric identities. 

## 3.4.3 Hyperbolic functions

Define 

$$
\cosh z = \frac {1}{2} (e ^ {z} + e ^ {- z}), \sinh z = \frac {1}{2} (e ^ {z} - e ^ {- z}).
$$

Diferentiating these we see that 

$$
{\frac {d}{d z}} \cosh z = \sinh z, {\frac {d}{d z}} \sinh z = \cosh z.
$$

One can also prove addition formulæ for the hyperbolic trigonometric functions, and other identities including (for example) 

$$
\cosh^ {2} z - \sinh^ {2} z = 1 \mathrm{forall} z \in \mathbb {C}
$$

(again, we knew this already when $z \in \mathbb { R } )$ 

We also have the relations 

$$
\cos i z = \cosh z, \sin i z = i \sinh z;
$$

these follow from Exercise 3.6. 

## 3.4.4 Periods of the exponential and trigonometric functions

Definition. Let $f : \mathbb { C } \to \mathbb { C } .$ . We say that a number $p \in \mathbb { C }$ is a period for f if $f ( z + p ) = f ( z )$ for all $z \in \mathbb { C }$ 

Clearly if $p \in \mathbb { C }$ is a period and $n \in \mathbb { Z }$ is any integer then np is also a period. 

For the exponential function, we have that 

$$
e ^ {2 \pi i} = \cos 2 \pi + i \sin 2 \pi = 1
$$

so that 

$$
e ^ {z + 2 \pi i} = e ^ {z} e ^ {2 \pi i} = e ^ {z}.
$$

Hence 2πi is a period for exp, as is 2nπi for any integer n. In Exercise 3.11 we shall see that these are the only periods for exp. 

We shall also see in the exercises that the only complex periods for sin and cos are 2nπ. 

## 3.4.5 The logarithmic function

In real analysis, the (natural) logarithm is the inverse function to the exponential function. That is, if $e ^ { x } = y$ then x = ln y. (Throughout we will write ln to denote the (real) natural logarithm.) Here we consider the complex analogue of this. 

Let $z \in \mathbb { C } , z \neq 0$ , and consider the equation 

$$
\exp w = z.\tag{3.4.1}
$$

By 3.4.4, if $w _ { 1 }$ is a solution to (3.4.1) then so is $w _ { 1 } + 2 n \pi i .$ . Each of these values is called a logarithm of $z ,$ and we denote any of these values by log z. Thus, unlike in the real case, the complex logarithm is a multi-valued function. 

We want to find a formula for log z. In (3.4.1) write $w = x + i y$ . Then 

$$
z = \exp w = \exp (x + i y) = e ^ {x} (\cos y + i \sin y).\tag{3.4.2}
$$

By taking the modulus of both sides of (3.4.2) we see that $e ^ { x } = | z |$ . Note that both x and $| z |$ are real numbers. Hence $x = \ln | z |$ . By taking the argument of both sides of (3.4.2) we see that $y = \arg z ,$ . Hence we can make the following definition. 

Definition. Let $z \in \mathbb { C } , z \neq 0$ . Then a complex logarithm of z is 

$$
\log z = \ln | z | + i \arg z
$$

where arg z is any argument of z. 

The principal value of log z is the value of log z when arg z has its principal value Arg z, i.e. the unique value of the argument in $( - \pi , \pi ]$ . We denote the principal logarithm by Log z: 

$$
\mathrm{Log} z = \ln | z | + i \mathrm{Arg} z.
$$

Note that we say a complex logarithm (rather than the complex logarithm) to emphasise the fact that the complex logarithm is multi-valued. 

Dealing with multivalued functions is tricky. One way is to only consider the logarithm function on a subset of C. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/a849fc63b43182eb26097937aff66064aab5792912dced417683c46e5671a7fa.jpg)



Figure 3.4.1: The cut plane: this is the complex plane with the negative real axis removed.


Definition. The complex plane with the negative real-axis (including 0) removed is called the cut plane. See Figure 3.4.1. 

## Proposition 3.4.3

The principal logarithm Log z is continuous on the cut plane. 

Proof. This follows from the fact (which we shall not prove, although the proof is easy) that the principal value of the argument Arg z is continuous on the cut-plane. ✷ 

Having seen that the principal logarithm is continuous, we can go on to show that it is diferentiable. 

## Proposition 3.4.4

The principal logarithm Log z is holomorphic on the cut plane and 

$$
{\frac {d}{d z}} \mathrm{Log} z = {\frac {1}{z}}.
$$

Proof. Let $w = \mathrm { L o g } z$ . Then $z = \exp w$ . Let $\operatorname { L o g } ( z + h ) = w + k .$ . Then by Proposition 3.4.3 Log is continuous on the cut plane so we have that $k  0$ as $h  0$ . Then 

$$
\begin{array}{r c l} \frac {d}{d z} \operatorname{Log} z & = & \lim _ {h \to 0} \frac {\operatorname{Log} (z + h) - \operatorname{Log} (z)}{h} \\ & = & \lim _ {k \to 0} \frac {(w + k) - w}{\exp (w + k) - \exp (w)} \\ & = & \lim _ {k \to 0} \left(\frac {\exp (w + k) - \exp (w)}{k}\right) ^ {- 1} \\ & = & \left(\frac {d}{d w} \exp (w)\right) ^ {- 1} \\ & = & \frac {1}{z}. \end{array}
$$

Having defined the complex logarithm we can $_ \mathrm { g o }$ on to define complex powers. For $b , z \in \mathbb { C }$ with $b \neq 0$ we define the principal value of $b ^ { z }$ to be 

$$
b ^ {z} = \exp (z \operatorname{Log} b)
$$

and the subsidiary values to be exp(z log b). 

## Exercises for Part 3

## Exercise 3.1

Let $z _ { n } \in \mathbb { C }$ . Show that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is convergent if, and only if, both $\scriptstyle \sum _ { n = 0 } ^ { \infty } \operatorname { R e } ( z _ { n } )$ and $\scriptstyle \sum _ { n = 0 } ^ { \infty } \operatorname { I m } ( z _ { n } )$ P are convergent. 

## Exercise 3.2

Find the radius of convergence of each of the following power series: 

$$
\text {(i)} \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n} z ^ {n}}{n}, \text {(ii)} \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n !}, \text {(iii)} \sum_ {n = 1} ^ {\infty} n! z ^ {n}, \text {(iv)} \sum_ {n = 1} ^ {\infty} n ^ {p} z ^ {n} (p \in \mathbb {N}).
$$

## Exercise 3.3

Consider the power series 

$$
\sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}
$$

where $a _ { n } = 1 / 2 ^ { n }$ if n is even and $a _ { n } = 1 / 3 ^ { n }$ if n is odd. Show that neither of the formulæ for the radius of convergence for this power series given in Proposition 3.2.2 converge. Show by using the comparison test that this power series converges for $| z | < 2 .$ 

## Exercise 3.4

(i) By multiplying two series together, show using Proposition 3.1.2 that for $| z | < 1$ , we have 

$$
\sum_ {n = 1} ^ {\infty} n z ^ {n - 1} = \frac {1}{(1 - z) ^ {2}}.
$$

(ii) By multiplying two series together, show using Proposition 3.1.2 that for $z , w \in \mathbb { C }$ we have 

$$
\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \sum_ {n = 0} ^ {\infty} \frac {w ^ {n}}{n !} = \sum_ {n = 0} ^ {\infty} \frac {(z + w) ^ {n}}{n !}.
$$

## Exercise 3.5

Recall that if $| z | < 1$ then we can sum the geometric progression with common ratio z and initial term 1 as follows: 

$$
1 + z + z ^ {2} + z ^ {3} + \dots + z ^ {n} + \dots = \frac {1}{1 - z}.
$$

Use Theorem 3.3.2 to show that for each $k \geq 1$ 

$$
\frac {1}{(1 - z) ^ {k}} = \sum_ {n = k - 1} ^ {\infty} \binom{n}{k - 1} z ^ {n - (k - 1)}
$$

for $| z | < 1$ . (When $k = 2$ this gives an alternative proof of the result in Exercise 3.4 (i).) 

## Exercise 3.6

Show that for $z , w \in \mathbb { C }$ we have 

$$
\mathrm{(i)} \cos z = \frac {e ^ {i z} + e ^ {- i z}}{2}, \mathrm{(ii)} \sin z = \frac {e ^ {i z} - e ^ {- i z}}{2 i}.
$$

Show also that 

(iii) si $\operatorname { \mathrm { \Omega } } ( z + w ) = \sin { z } \cos { w } + \cos { z } \sin { w } ,$ 

(iv) $\quad \cos ( z + w ) = \cos z \cos w - \sin z \sin w .$ 

## Exercise 3.7

Derive formulæ for the real and imaginary parts of the following complex functions and check that they satisfy the Cauchy-Riemann equations: 

$$
\text {(i)} \sin z, \text {(ii)} \cos z, \text {(iii)} \sinh z, \text {(iv)} \cosh z.
$$

## Exercise 3.8

For each of the complex functions exp, cos, sin, cosh, sinh find the set of points on which it assumes (i) real values, and (ii) purely imaginary values. 

## Exercise 3.9

We know that the only real numbers $x \in \mathbb { R }$ for which sin $x = 0$ are $x = n \pi , n \in \mathbb { Z }$ . Show that there are no further complex zeros for sin, i.e., if sin $z = 0 , z \in \mathbb { C }$ , then $z = n \pi$ for some $n \in \mathbb { Z }$ . Also show that if cos $z = 0 , z \in \mathbb { C }$ then $z = ( n + 1 / 2 ) \pi , n \in \mathbb { Z }$ 

## Exercise 3.10

Find the zeros of the following functions 

$$
\mathrm{(i)} 1 + e ^ {z}, \mathrm{(ii)} 1 + i - e ^ {z}.
$$

Exercise 3.11 

(i) Recall that a complex number $p \in \mathbb { C }$ is called a period of $f : \mathbb { C } \to \mathbb { C } { \mathrm { ~ i f ~ } } f ( z + p ) = f ( z )$ for all $z \in \mathbb { C } .$ . Calculate the set of periods of sin z. 

(ii) We know that $p = 2 n \pi i , n \in \mathbb { Z }$ , are periods of exp z. Show that there are no other periods. 

## Exercise 3.12

(So far, there has been little diference between the real and the complex versions of elementary functions. Here is one instance of where they can difer.) 

Let $z _ { 1 } , z _ { 2 } \in \mathbb { C } \setminus \{ 0 \}$ . Show that 

$$
\mathrm{Log} z _ {1} z _ {2} = \mathrm{Log} z _ {1} + \mathrm{Log} z _ {2} + 2 n \pi i.
$$

where $n = n ( z _ { 1 } , z _ { 2 } )$ is an integer which need not be zero. Give an explicit example of two complex numbers $z _ { 1 } , z _ { 2 }$ for which Log $z _ { 1 } z _ { 2 } \neq \mathrm { L o g } z _ { 1 } + \mathrm { L o g } z _ { 2 }$ 

## Exercise 3.13

Calculate the principal value of $i ^ { i }$ and the subsidiary values. (Do you find it surprising that these turn out to be real?) 

## Exercise 3.14

(i) Let $\alpha \in \mathbb { C }$ and suppose that α is not a non-negative integer. Define the power series 

$$
\begin{array}{r c l} f (z) & = & 1 + \alpha z + \frac {\alpha (\alpha - 1)}{2 !} z ^ {2} + \frac {\alpha (\alpha - 1) (\alpha - 2)}{3 !} z ^ {3} + \dots \\ & = & 1 + \sum_ {n = 1} ^ {\infty} \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} z ^ {n}. \end{array}
$$

(Note that, as α is not a non-negative integer, this is an infinite series.) 

Show that the this power series has radius of convergence 1. 

(ii) Show that, for $| z | < 1$ , we have $f ^ { \prime } ( z ) = { \frac { \alpha f ( z ) } { 1 + z } } .$ 

(iii) By considering the derivative of the function $g ( z ) = { \frac { f ( z ) } { ( 1 + z ) ^ { \alpha } } }$ , show that $f ( z ) =$ $( 1 + z ) ^ { \alpha } { \mathrm { ~ f o r ~ } } | z | < 1$ 

## 4. Complex integration and Cauchy’s Theorem

## 4.1 Introduction

Consider the real integral 

$$
\int_ {a} ^ {b} f (x) d x.
$$

We often read this as ‘the integral of $f$ from a to $b ^ { \prime } .$ . That is, we think of starting at the point a and moving along the real axis to $b ,$ integrating $f$ as we go. 

Now let $z _ { 0 } , z _ { 1 } \in \mathbb { C }$ . How might we define 

$$
\int_ {z _ {0}} ^ {z _ {1}} f (z) d z?
$$

We want to start at $z _ { \mathrm { 0 } }$ , move through the complex plane to $z _ { 1 }$ , integrating $f$ as we $_ \mathrm { g o }$ . But in the complex plane there are lots of ways of moving from $z _ { \mathrm { 0 } }$ to $z _ { 1 }$ . Suppose $\gamma$ is a path from $z _ { \mathrm { 0 } }$ to $z _ { 1 }$ (we shall make precise what we mean by a path below, but intuitively just think of it as a continuous curve starting at $z _ { \mathrm { 0 } }$ and ending at $z _ { 1 } )$ . Then, using similar ideas to those from MATH10121/10131 Calculus and Vectors, we can define 

$$
\int_ {\gamma} f (z) d z.
$$

A priori this looks like it will depend on the path $\gamma$ . However, as we shall see, in complex analysis in many cases this quantity is independent of the path chosen. 

## 4.2 Paths and contours

First we need to make precise what we mean by a path. 

Definition. A path is a continuous function $\gamma : [ a , b ]  \mathbb { C }$ where $[ a , b ]$ is a real interval. 

Remark. $\mathrm { S o }$ , for each $a \leq t \leq b , \gamma ( t )$ is a point on the path. We say that the path $\gamma$ starts at $\gamma ( a )$ and ends at $\gamma ( b )$ 

Remark. Note that a path is a function. Sometimes, it is convenient to regard a path as a set of points in $\mathbb { C } ,$ i.e. we identify the function $\gamma$ with its image. However, we should regard this set of points as having an orientation: a path starts at one end-point and ends at the other. If we think of the path $\gamma$ in this way then we sometimes call the function $\gamma ( t )$ a parametrisation of the path $\gamma$ . Note that the same path can have diferent parametrisations. For example 

$$
\gamma_ {1} (t) = t + i t, \gamma_ {2} (t) = t ^ {2} + i t ^ {2}, 0 \leq t \leq 1
$$

are both parametrisations of the straight line that starts at 0 and ends at $1 + i$ . We shall see later (Proposition 4.3.1) that when we calculate an integral along a path then it is independent of the choice of parametrisation. 

As an example of a path, let $z _ { 0 } , z _ { 1 } \in \mathbb { C }$ . Define 

$$
\gamma (t) = (1 - t) z _ {0} + t z _ {1}, 0 \leq t \leq 1.\tag{4.2.1}
$$

Then $\gamma ( 0 ) = z _ { 0 } , \gamma ( 1 ) = z _ { 1 }$ and the image of $\gamma$ is the straight line joining $z _ { \mathrm { 0 } }$ to $z _ { 1 }$ . We sometimes denote this path by $[ z _ { 0 } , z _ { 1 } ]$ . See Figure 4.2.1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/5f6c39e0c91ad32be85943546f07a794dc11c103d378df7247a11c89c78dcbb2.jpg)



Figure 4.2.1: The path $\gamma ( t ) = ( 1 - t ) z _ { 0 } + t z _ { 1 } , 0 \leq t \leq 1$ , describes the straight line joining z<sub>0</sub> to $z - 1$ . We sometimes denote this path by $[ z _ { 0 } , z _ { 1 } ]$


Definition. Let $\gamma : [ a , b ] \to \mathbb { C }$ be a path. If $\gamma ( a ) = \gamma ( b )$ (i.e. if $\gamma$ starts and ends at the same point) then we say that $\gamma$ is a closed path or a closed loop. 

Example. An important example of a closed path is given by 

$$
\gamma (t) = e ^ {i t} = \cos t + i \sin t, 0 \leq t \leq 2 \pi .\tag{4.2.2}
$$

This is the path that describes the circle in C with centre 0 and radius 1, starting and ending at the point 1, travelling around the circle in an anticlockwise direction. See Figure 4.2.2. 

Definition. A path $\gamma$ is said to be smooth if $\gamma : [ a , b ] \to \mathbb { C }$ is diferentiable and $\gamma ^ { \prime }$ is continuous. (By diferentiable at a we mean that the one-sided derivative exists, similarly at b.) 

All of the examples of paths above are smooth. 

We can use integrals to define the lengths of paths: 

Definition. Let $\gamma : [ a , b ]  \mathbb { C }$ be a smooth path. Then the length of $\mathit { \check { \Psi } } _ { \gamma }$ is defined to be 

$$
\operatorname{length} (\gamma) = \int_ {a} ^ {b} | \gamma^ {\prime} (t) | d t.
$$

Example. It is straightforward to check from (4.2.1) that 

$$
\operatorname{length} ([ z _ {0}, z _ {1} ]) = | z _ {1} - z _ {0} |.
$$

If $\gamma ( t )$ is the path given in (4.2.2) then 

$$
\mathrm{length} (\gamma) = 2 \pi .
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/3152306d4f0d7b4eb90eb3bd1ad23af136fc94a95b6b318f6da32f03bf08117b.jpg)



Figure 4.2.2: The circular path $\gamma ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi$ . Note that it starts at 1 and travels anticlockwise around the unit circle.


Often we will want to integrate over a number of paths joined together. One could make the latter a path by constructing a suitable reparametrisation, but in practice this makes things complicated; in particular the joins may not be smooth. It is simpler to give a name to several smooth paths joined together. 

Definition. A contour $\gamma$ is a collection of smooth paths $\gamma _ { 1 } , \ldots , \gamma _ { n }$ where the end-point of $\gamma _ { r }$ coincides with the start point of $\gamma _ { r + 1 } , 1 \leq r \leq n - 1$ . We write 

$$
\gamma = \gamma_ {1} + \dots + \gamma_ {n}.
$$

If the end-point of $\gamma _ { n }$ coincides with the start point of $\gamma _ { 1 }$ then we call $\gamma \mathrm { ~ a ~ }$ closed contour. 

Thus a contour is a path that is smooth except at finitely many places. A contour looks like a smooth path but with finitely many corners. 

Example. Let $0 < \varepsilon < R$ . Define 

$$
\begin{array}{r l} \gamma_ {1}: [ \varepsilon , R ] \to \mathbb {C} & \gamma_ {1} (t) = t, \\ \gamma_ {2}: [ 0, \pi ] \to \mathbb {C} & \gamma_ {2} (t) = R e ^ {i t}, \\ \gamma_ {3}: [ - R, - \varepsilon ] \to \mathbb {C} & \gamma_ {3} (t) = t, \\ \gamma_ {4}: [ - \pi , 0 ] \to \mathbb {C} & \gamma_ {4} (t) = \varepsilon e ^ {- i t}. \end{array}
$$

Then $\gamma = \gamma _ { 1 } + \gamma _ { 2 } + \gamma _ { 3 } + \gamma _ { 4 }$ is a closed contour (see Figure 4.2.3). 

Definition. The length of a contour $\gamma = \gamma _ { 1 } + \cdot \cdot \cdot + \gamma _ { n }$ is defined to be 

$$
\operatorname{length} (\gamma) = \operatorname{length} \left(\gamma_ {1}\right) + \dots + \operatorname{length} \left(\gamma_ {n}\right).
$$

Suppose that $\gamma : [ a , b ]  \mathbb { C }$ is a path that starts at $\gamma ( a )$ and ends $\operatorname { a t } \gamma ( b )$ . Then we can consider the reverse of this path, where we start at $\gamma ( b )$ and, travelling backwards along γ, end at $\gamma ( a )$ . More formally, we make the following definition. 

Definition. Let $\gamma : [ a , b ]  \mathbb { C }$ be a path. Define $- \gamma : [ a , b ] \to \mathbb { C }$ to be the path 

$$
- \gamma (t) = \gamma (a + b - t).
$$

We call $- \gamma$ the reversed path of $\gamma$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/a3b460babe17781fbc58b24a70b2a0a7b328e4e88286da7f00037afeeeaffafe.jpg)



Figure 4.2.3: The contour $\gamma _ { 1 } + \gamma _ { 2 } + \gamma _ { 3 } + \gamma _ { 4 }$


## 4.3 Contour integration

Let $f : D  \mathbb { C }$ be a complex functions defined on a domain D. Let $\gamma : [ a , b ] \to D$ be a smooth path in D. 

Definition. The integral of f along $\gamma$ is defined to be 

$$
\int_ {\gamma} f (z) d z = \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t) d t.\tag{4.3.1}
$$

We will often write $\textstyle \int _ { \gamma } f$ for $\textstyle \int _ { \gamma } f ( z ) d z$ 

Remark. Strictly speaking we should write $f ( \gamma ( t ) ) \gamma ^ { \prime } ( t ) = u ( t ) + i v ( t )$ where $u , v : [ a , b ] \to$ R and define $\textstyle \int _ { \gamma } f$ to be $\textstyle \int _ { a } ^ { b } u ( t ) d t + i \int _ { a } ^ { b } v ( t ) d t$ 

Example. Take $f ( z ) = z ^ { 2 }$ and $\gamma ( t ) = t ^ { 2 } + i t , 0 \leq t \leq 1$ . Then $f ( \gamma ( t ) ) = ( t ^ { 2 } + i t ) ^ { 2 } =$ $t ^ { 4 } - t ^ { 2 } + 2 i t ^ { 3 }$ and $\gamma ^ { \prime } ( t ) = 2 t + i$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} f (z) d z & = & \int_ {0} ^ {1} f (\gamma (t)) \gamma^ {\prime} (t) d t = \int_ {0} ^ {1} (t ^ {4} - t ^ {2} + 2 i t ^ {3}) (2 t + i) d t \\ & = & \int_ {0} ^ {1} 2 t ^ {5} - 4 t ^ {3} d t + i \int_ {0} ^ {1} 5 t ^ {4} - t ^ {2} d t \\ & = & \left[ \frac {1}{3} t ^ {6} - t ^ {4} \right] _ {0} ^ {1} + i \left[ t ^ {5} - \frac {1}{3} t ^ {3} \right] _ {0} ^ {1} \\ & = & \frac {- 2}{3} + i \frac {2}{3}. \end{array}
$$

The following proposition shows that the definition (4.3.1) is independent of the choice of parametrisation of the path. 

## Proposition 4.3.1

Let $\gamma : [ a , b ]  \mathbb { C }$ be a smooth path. Let $\phi : [ c , d ]  [ a , b ]$ be an increasing smooth bijection. Then $\gamma \circ \phi : [ c , d ]  \mathbb { C }$ is a path that has the same image as $\gamma .$ Moreover, 

$$
\int_ {\gamma \circ \phi} f = \int_ {\gamma} f
$$

for any continuous function $f .$ 

Proof. It is clear that both $\gamma$ and $\gamma \textup { O }$ φ have the same image. Thus $\gamma$ and $\gamma \circ \phi$ are diferent parametrisations of the same path. Note that 

$$
\begin{array}{r c l} \int_ {\gamma \circ \phi} f & = & \int_ {c} ^ {d} f (\gamma (\phi (t))) (\gamma \phi) ^ {\prime} (t) d t \\ & = & \int_ {c} ^ {d} f (\gamma (\phi (t))) \gamma^ {\prime} (\phi (t)) \phi^ {\prime} (t) d t \mathrm{bythechainrule} \\ & = & \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t) d t \mathrm{bythechangeofvariablesformula.} \end{array}
$$

Remark. If $\phi$ in Proposition 4.3.1 is a decreasing smooth bijection then $\gamma \phi$ has the same image as $\phi$ but the path traverses this in the opposite direction, i.e. $\gamma \phi$ is a parametrisation of $- \gamma$ . Following the above calculation we see that $\textstyle \int _ { \gamma \phi } f = - \int _ { \gamma } f$ , corresponding to the fact stated below that $\textstyle \int _ { - \gamma } f = - \int _ { \gamma } f .$ 

Now suppose that $\gamma = \gamma _ { 1 } + \cdot \cdot \cdot + \gamma _ { n }$ is a contour in D. We define 

$$
\int_ {\gamma} f = \int_ {\gamma_ {1}} f + \dots + \int_ {\gamma_ {n}} f.
$$

The following basic properties of contour integration follow easily from this definition. 

Proposition 4.3.2 

Let $f , g : D \to \mathbb { C }$ be continuous and let $c \in \mathbb { C }$ . Suppose that $\gamma , \gamma _ { 1 } , \gamma _ { 2 }$ are contours in $D _ { \circ }$ Suppose that the end point $o f \gamma _ { 1 }$ is the start point $o f \gamma _ { 2 }$ . Then 

(i) 

$$
\int_ {\gamma_ {1} + \gamma_ {2}} f = \int_ {\gamma_ {1}} f + \int_ {\gamma_ {2}} f;\tag{ii}
$$

$$
\int_ {\gamma} (f + g) = \int_ {\gamma} f + \int_ {\gamma} g;\tag{iii}
$$

$$
\int_ {\gamma} c f = c \int_ {\gamma} f;\tag{iv}
$$

$$
\int_ {- \gamma} f = - \int_ {\gamma} f.
$$

Recall from real calculus (or, indeed, from A-level or high school) that one way to calculate the integral of $f$ is to find an anti-derivative, i.e. find a function $F$ such that $F ^ { \prime } = f$ . The Fundamental Theorem of Calculus then says that $\begin{array} { r } { \int _ { a } ^ { b } f ( x ) d x = F ( b ) - F ( a ) } \end{array}$ RWe have an analogue of this in for the complex integral. We first need the following definition. 

Definition. Let $f : D  \mathbb { C }$ be a continuous function. We say that a function $F : D  \mathbb { C }$ is an anti-derivative of f on D if $F ^ { \prime } = f$ 

## Theorem 4.3.3 (The Fundamental Theorem of Contour Integration)

Suppose that $f : D  \mathbb { C }$ is continuous, $F : D  \mathbb { C }$ is an antiderivative of $f$ on $D ,$ and $\gamma$ is a contour from z<sub>0</sub> to z<sub>1</sub>. Then 

$$
\int_ {\gamma} f = F (z _ {1}) - F (z _ {0}).\tag{4.3.2}
$$

Proof. It is suficient to prove the theorem for smooth paths. Let $\gamma : [ a , b ]  D , \gamma ( a ) = z _ { 0 }$ $\gamma ( b ) = z _ { 1 }$ , be a smooth path. 

Let $w ( t ) = f ( \gamma ( t ) ) \gamma ^ { \prime } ( t )$ and let $W ( t ) = F ( \gamma ( t ) )$ . Then by the chain rule 

$$
W ^ {\prime} (t) = F ^ {\prime} (\gamma (t)) \gamma^ {\prime} (t) = f (\gamma (t)) \gamma^ {\prime} (t) = w (t).
$$

Write $w ( t ) = u ( t ) + i v ( t )$ and $W ( t ) = U ( t ) + i V ( t )$ so that $\begin{array} { r } { U ^ { \prime } = u , \ : V ^ { \prime } = v } \end{array}$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} f & = & \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t) d t \\ & = & \int_ {a} ^ {b} w (t) d t \\ & = & \int_ {a} ^ {b} u (t) d t + i \int_ {a} ^ {b} v (t) d t \\ & = & U (t) | _ {a} ^ {b} + i V (t) | _ {a} ^ {b} \text {by the Fundamental Theorem of Calculus} \\ & = & W (t) | _ {a} ^ {b} \\ & = & F (z _ {1}) - F (z _ {0}). \end{array}
$$

Remark. Notice that (4.3.2) does not depend on the choice of path $\gamma$ from $z _ { \mathrm { 0 } }$ to $z _ { 1 } ;$ all we need to know is that there exists an anti-derivative for $f$ on a domain that contains $z _ { 0 } , z _ { 1 }$ 

Example. Let $f ( z ) = z ^ { 2 }$ and let $\gamma$ be any contour from $z _ { 0 } = 0 \mathrm { ~ t o ~ } z _ { 1 } = 1 + i$ . Then $F ( z ) = z ^ { 3 } / 3$ is an anti-derivative for $f$ and 

$$
\int_ {\gamma} z ^ {2} d z = \frac {1}{3} z _ {1} ^ {3} - \frac {1}{3} z _ {0} ^ {3} = \frac {(1 + i) ^ {3}}{3} = - \frac {2}{3} + \frac {2}{3} i.
$$

Remark. If $\gamma$ is a closed path (i.e. $\gamma$ starts and end at the same point) and $f$ has an anti-derivative on a domain that contains $\gamma$ then $\textstyle \int _ { \gamma } f = 0$ . However, possessing an antiderivative is a very strong hypothesis on $f$ R(see the following remarks). 

Remark. In real analysis, any suficiently nice function f has an anti-derivative: we define 

$$
F (x) = \int_ {0} ^ {x} f (t) d t.
$$

then $F ^ { \prime } = f$ . In complex analysis, however, the existence of an anti-derivative in on domain $D$ is a very strong hypothesis. Consider for example $f ( z ) = 1 / z \quad$ defined on $D = \mathbb { C } \setminus \{ 0 \}$ Does this function have an anti-derivative on D? The natural candidate would be Log z. However, Log z is only continuous on the cut-plane; Log z is not continuous on D and so cannot be diferentiable. So Log z is not an anti-derivative of $f ( z ) = 1 / z$ 

Remark. Let $\gamma ( t ) = e ^ { i t } , 0 \leq t \leq 2 \tau$ denote the unit circle in C described anticlockwise. note that $\gamma$ is a closed path. Let $f ( z ) = 1 / z$ . The above remark suggests that f does not have an anti-derivative on any domain that contains $\gamma$ . Thus to evaluate $\textstyle \int _ { \gamma } f$ we need to use the definition of the contour integral given in (4.3.1). We have 

$$
\int_ {\gamma} f = \int_ {0} ^ {2 \pi} f (\gamma (t)) \gamma^ {\prime} (t) d t = \int_ {0} ^ {2 \pi} \frac {1}{e ^ {i t}} i e ^ {i t} d t = 2 \pi i.
$$

If f had an anti-derivative on a domain that contains $\gamma$ then, by the Fundamental Theorem of Contour Integration, we would have that $\textstyle \int _ { \gamma } f = 0$ . Hence $f ( z ) = 1 / z$ does not have an Ranti-derivative on any domain that contains γ. 

In general, looking for an anti-derivative is not the best way of calculating complex integrals. There are much more powerful techniques that allows us to calculate many complex integrals without having to worry about anti-derivatives. One such technique that applies in the case when $\gamma$ is a closed contour is Cauchy’s Theorem. Before discussing Cauchy’s Theorem, we need a technical result about integration known as the Estimation Lemma. 

## 4.4 The Estimation Lemma

There are two results about real integration that are obvious from considering the integral of $f ( x )$ over $[ a , b ]$ as the area underneath the graph of $f .$ . Firstly 

$$
\left| \int_ {a} ^ {b} f (x) d x \right| \leq \int_ {a} ^ {b} | f (x) | d x\tag{4.4.1}
$$

and secondly, if $| f ( x ) | \leq M$ then 

$$
\left| \int_ {a} ^ {b} f (x) d x \right| \leq M (b - a).\tag{4.4.2}
$$

See Figures 4.4.1 and 4.4.2. 

Both of these results have analogies in the context of complex analysis. However, the proofs are surprisingly intricate. 

Here is the complex analogue of (4.4.1). 

Lemma 4.4.1 

Let $u , v : [ a , b ] \to \mathbb { R }$ be continuous functions. Then 

$$
\left| \int_ {a} ^ {b} u (t) + i v (t) d t \right| \leq \int_ {a} ^ {b} | u (t) + i v (t) | d t.\tag{4.4.3}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/32960f1bdc3ff4b9ddfaaa42f47cbe339d38bf1453246177f5cb7c79b9b11c59.jpg)



Figure 4.4.1: If $f [ a , b ]  \mathbb { R }$ is negative on some subset of $[ a , b ]$ then the area underneath that part of the graph is negative. When $f$ is replaced by $| f |$ , this area becomes positive.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/0861e5d0907a2155fa71c0b2baaa6abb25ebbb470cf083e4efd8a604b37f4467.jpg)



Figure 4.4.2: The graph of f is contained inside the rectangle of width $b - a$ and height M. Hence the area underneath the graph is at most $M ( b - a )$


Proof. Write 

$$
\int_ {a} ^ {b} u (t) + i v (t) d t = X + i Y.
$$

Then 

$$
\begin{array}{r c l} X ^ {2} + Y ^ {2} & = & (X - i Y) (X + i Y) \\ & = & \int_ {a} ^ {b} (X - i Y) (u (t) + i v (t)) d t \\ & = & \int_ {a} ^ {b} X u (t) + Y v (t) d t + i \int_ {a} ^ {b} X v (t) - Y u (t) d t. \end{array}
$$

However, $X ^ { 2 } + Y ^ { 2 }$ is real, hence the imaginary part of the above expression must be zero, i.e. 

$$
\int_ {a} ^ {b} X v (t) - Y u (t) d t = 0
$$

so that 

$$
X ^ {2} + Y ^ {2} = \int_ {a} ^ {b} X u (t) + Y v (t) d t.\tag{4.4.4}
$$

Notice that the integrand in (4.4.4) is the real part of $( X - i Y ) ( u ( t ) + i v ( t ) )$ . Recalling that for any complex number $z$ we have that $\mathrm { R e } ( z ) \leq | z |$ , we have that 

$$
\begin{array}{r c l} X u (t) + Y v (t) & \leq & | (X - i Y) (u (t) + i v (t)) | \\ & = & | X - i Y | | u (t) + i v (t) | \\ & = & \sqrt {X ^ {2} + Y ^ {2}} | u (t) + i v (t) |. \end{array}
$$

Hence 

$$
\begin{array}{r c l} {X ^ {2} + Y ^ {2}} & = & {\int_ {a} ^ {b} X u (t) + Y v (t) d t} \\ & \leq & {\sqrt {X ^ {2} + Y ^ {2}} \int_ {a} ^ {b} | u (t) + i v (t) | d t} \end{array}
$$

and cancelling the term $\sqrt { X ^ { 2 } + Y ^ { 2 } }$ gives 

$$
\left| \int_ {a} ^ {b} u (t) + i v (t) d t \right| = | X + i Y | = \sqrt {X ^ {2} + Y ^ {2}} \leq \int_ {a} ^ {b} | u (t) + i v (t) | d t
$$

as claimed. 

We can now prove the following important result—the complex analogue of (4.4.2)— which we will use many times in the remainder of the course. 

## Lemma 4.4.2 (The Estimation Lemma)

Let $f : D \to \mathbb { C }$ be continuous and let $\gamma$ be a contour in D. Suppose that $| f ( z ) | \leq M$ for all z on γ. Then 

$$
\left| \int_ {\gamma} f \right| \leq M \operatorname{length} (\gamma).
$$

Remark. We shall use the Estimation Lemma in two diferent ways: (i) suppose $f$ is a function which takes small (in modulus) values along a contour $\gamma _ { : }$ , then $\textstyle \int _ { \gamma } f$ is small; (ii) if $f$ is any continuous function and $\gamma$ is a contour with small length, then $\textstyle { \int _ { \gamma } f }$ is small. 

Proof. Simply note that by Lemma 4.4.1 we have that 

$$
\begin{array}{r c l} \left| \int_ {\gamma} f \right| & = & \left| \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t)   d t \right| \\ & \leq & \int_ {a} ^ {b} | f (\gamma (t)) | | \gamma^ {\prime} (t) |   d t \\ & \leq & M \int_ {a} ^ {b} | \gamma^ {\prime} (t) |   d t \\ & = & M \text {length} (\gamma). \end{array}
$$

Example. Let $f ( z ) = 1 / ( z ^ { 2 } + z + 1 )$ and let $\gamma ( t ) = 5 e ^ { i t } , 0 \leq t \leq 2 \pi$ , be the circle of radius 5 centred at 0. We use the Estimation Lemma to bound $\textstyle \int _ { \gamma } f ( z ) d z$ 

First note that $\operatorname { i f } z$ is a point on $\gamma$ then $| z | = 5$ . Hence 

$$
\begin{array}{r c l} | z ^ {2} + z + 1 | & \geq & | z | ^ {2} - | z + 1 | \text {by the reverse triangle inequality} \\ & \geq & | z | ^ {2} - | z | - 1 \text {by the triangle inequality} \\ & = & 2 5 - 5 - 1 = 1 9. \end{array}
$$

Thus for z on $\gamma$ we have that 

$$
| f (z) | = \left| \frac {1}{z ^ {2} + z + 1} \right| \leq \frac {1}{1 9}.
$$

Next we note that lengt $\mathrm { h } ( \gamma ) = 2 \pi \times 5 = 1 0 \pi$ 

Thus, by the Estimation Lemma, 

$$
\left| \int_ {\gamma} f (z) d z \right| \leq \frac {1 0 \pi}{1 9}.
$$

## 4.5 Winding numbers and Cauchy’s Theorem

Suppose that $f : D \to \mathbb { C } .$ . The Fundamental Theorem of Contour Integration (Theorem 4.3.3) tells us that if $f$ has an anti-derivative $F$ in $D$ and $\gamma$ is any path in $D$ from $z _ { \mathrm { 0 } }$ to $z _ { 1 }$ then 

$$
\int_ {\gamma} f = F (z _ {1}) - F (z _ {0}).
$$

We say that $\gamma : [ a , b ] \to \mathbb { D }$ is closed if it begins and ends at the same point, i.e. if $z _ { 0 } = \gamma ( a ) = \gamma ( b ) = z _ { 1 }$ 

In particular, it follows from Theorem 4.3.3 that if f has an anti-derivative $F$ on D then 

$$
\int_ {\gamma} f = 0\tag{4.5.1}
$$

for all closed paths $\gamma$ in D. What happens if we do not know if f has an anti-derivative? In this case, Cauchy’s Theorem $\mathrm { g i }$ ves conditions under which (4.5.1) continues to hold. (Actually, there are many diferent theorems of this kind, most of which are either due $^ { \mathrm { t o , } }$ or were known to, Cauchy and are often referred to as ‘Cauchy’s Theorem’. We will give one version expressed in terms of winding numbers.) 

Let $\gamma$ be a closed path and let $z _ { \mathrm { 0 } }$ be a point that is not on $\gamma .$ Imagine you have a piece of string. Tie one end to (say) a pencil and place the tip of the pencil on the point $z _ { \mathrm { 0 } }$ . Now trace around the closed path $\gamma$ with the other end of the piece of string. When you get back to where you started, the string will be wrapped around the pencil some number of times. This number (counted positively for anti-clockwise turns and negatively for clockwise turns) is the winding number of $\gamma$ at $z _ { \mathrm { 0 } }$ . See Figure 4.5.1 for examples of winding numbers. 

In examples, it is easy to calculate winding numbers by eye and this is how we shall always do it. However, in order to use winding numbers to develop the theory of integration, we shall need an analytic expression for the winding number $w ( \gamma , z )$ of a closed path $\gamma$ around a point $z .$ . Let us first consider the case when the closed path $\gamma$ does not pass through the origin 0. We need the following result, which we state without proof. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/747349c0f561c846b7058a498e54c62040c0fe5111ba54599b1ef022ded0a592.jpg)



(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/15f0823257427ad6ba6d43adc3c7a9a994e77766f7fa543fba9d0bcbe533ad50.jpg)



(ii)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/6f5848def11e64b7feec8398ac97aba83b2c609c15097711c3cf9aef03f3447a.jpg)



(iii)



Figure 4.5.1: In (i), $w ( \gamma _ { 1 } , z _ { 0 } ) ~ = ~ 1$ and $w ( \gamma _ { 1 } , z _ { 1 } ) ~ = ~ 0$ . In (ii), $w ( \gamma _ { 2 } , z _ { 0 } ) ~ = ~ - 1$ and $w ( \gamma _ { 2 } , z _ { 1 } ) ~ = ~ 0$ as $\gamma _ { 2 }$ winds clockwise around $z _ { \mathrm { 0 } }$ . In (iii), $w ( \gamma _ { 3 } , z _ { 0 } ) ~ = ~ 2 , w ( \gamma _ { 3 } , z _ { 1 } ) ~ =$ $1 , w ( \gamma _ { 3 } , z _ { 2 } ) = 0$ as $\gamma _ { 3 }$ winds anticlockwise twice around $z _ { 0 }$ , anticlockwise once around $z _ { 1 }$ and does not wind at all around $z _ { 2 }$


## Proposition 4.5.1

Let $\gamma$ be a path in $\mathbb { C } \setminus \{ 0 \}$ . Then there exists a parametrisation $\gamma : [ a , b ]  \mathbb { C } \backslash \{ 0 \}$ of $\gamma$ for which $t \mapsto \arg \gamma ( t )$ is a continuous function. Any other choice of parametrisation with a continuous choice of argument difers from this argument by a constant integer multiple of $2 \pi$ 

Example. For example, consider 

$$
\gamma (t) = \left\{ \begin{array}{l l} e ^ {i t}, 0 \leq t \leq \pi \\ e ^ {i (t + 2 \pi)}, \pi <   t \leq 2 \pi . \end{array} \right.
$$

Then $\gamma$ describes the unit circle with centre 0 and radius 1. Here 

$$
\arg \gamma (t) = \left\{ \begin{array}{l} t, 0 \leq t \leq \pi \\ t + 2 \pi , \pi <   t \leq 2 \pi . \end{array} \right.
$$

and this is not continuous. However, we can find a parametrisation of $\gamma$ for which the argument is continuous, for example 

$$
\gamma (t) = e ^ {i t}, 0 \leq t \leq 2 \pi
$$

and note that $\arg \gamma ( t ) = t , 0 \leq t \leq 2 \pi$ , is continuous. 

Now consider the closed path $\gamma .$ . We can reinterpret the winding number $w ( \gamma , 0 )$ of $\gamma$ around 0 as the multiple of 2π giving the total change in argument along γ. 

## Proposition 4.5.2

Let $\gamma$ be a closed path that does not pass through the origin. Then 

$$
w (\gamma , 0) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z} d z.
$$

Example. Let $\gamma ( t ) = e ^ { 4 \pi i t } , 0 \leq t \leq 1$ . Intuitively, this winds around the origin twice anticlockwise, and so should have winding number $w ( \gamma , 0 ) = 2$ . We can check this using 

Proposition 4.5.2 as follows: 

$$
\begin{array}{r c l} \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z} d z & = & \frac {1}{2 \pi i} \int_ {0} ^ {1} \frac {1}{e ^ {4 \pi i t}} 4 \pi i e ^ {4 \pi i t} d t \\ & = & \int_ {0} ^ {1} 2 d t = 2. \end{array}
$$

Example. Let $\gamma ( t ) = e ^ { - i t } , 0 \leq t \leq 2 \pi$ . In this case, γ winds around the origin once, but clockwise. Thus $w ( \gamma , 0 ) = - 1$ . Again, we can check this using Proposition 4.5.2 as follows: 

$$
\begin{array}{r c l} \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z} d z & = & \frac {1}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {1}{e ^ {- i t}} (- i) e ^ {- i t} d t \\ & = & \int_ {0} ^ {2 \pi} \frac {- 1}{2 \pi} d t = - 1. \end{array}
$$

Proof of Proposition 4.5.2. Intuitively this is clear: let $\gamma : [ a , b ]  \mathbb { C } \setminus \{ 0 \}$ be a closed path that does not pass through the origin. Note that $\gamma ( a ) = \gamma ( b )$ . Then (and we put quotes around the following to indicate that this is not a valid proof) 

$$
\begin{array}{r c l} “ \int_ {\gamma} \frac {1}{z} d z & = & \int_ {a} ^ {b} \frac {1}{\gamma (t)} \gamma^ {\prime} (t) \\ & = & [ \log (\gamma (t)) ] _ {a} ^ {b} \\ & = & (\ln | \gamma (b) | + i \arg \gamma (b)) - (\ln | \gamma (a) | + i \arg \gamma (a)) \\ & = & i (\arg \gamma (b) - \arg \gamma (a)) \\ & = & 2 \pi i w (\gamma , 0) ”. \end{array}
$$

The reason that the above computation does not work is that $1 / z$ does not have log(z) (or, indeed, the principal logarithm Log(z)) as an antiderivative on $\mathbb { C } \setminus \{ 0 \}$ . This is because $\log ( z )$ is not continuous on $\mathbb { C } \setminus \{ 0 \}$ and so cannot be diferentiable. However, Log(z) is continuous and is an anti-derivative for $1 / z$ on the cut plane, where we remove the negative real axis from C. More generally, one can define a logarithm continuously on a cut plane where one removes any ray from C. (A ray is an infinite straight line starting at 0; for example, the negative real axis is a ray.) 

For each $\alpha \in [ - \pi , \pi )$ define the cut plane at angle α to be 

$$
\mathbb {C} _ {\alpha} = \mathbb {C} \setminus \{r e ^ {i \alpha} \mid r > 0 \},
$$

i.e. the complex plane with the ray inclined at angle α from the positive x-axis removed. On $\mathbb { C } _ { \alpha }$ we can define arg z to be $\arg _ { \alpha } z = \theta$ where 

$$
z = r e ^ {i \theta}, r > 0, \alpha - 2 (m + 1) \pi <   \theta \leq \alpha - 2 m \pi
$$

where we have the freedom to choose any $m \in \mathbb { Z }$ . (The case $\alpha = \pi , m = 0$ corresponds to the usual principal value of the argument.) 

Let $\gamma$ be a closed path that does not pass through the origin. In general, γ will not lie in one cut plane. Split $\gamma$ up into pieces $\gamma _ { 1 } , \ldots , \gamma _ { n }$ defined on $[ t _ { 0 } , t _ { 1 } ] , \ldots , [ t _ { n - 1 } , t _ { n } ]$ so that each $\gamma _ { r }$ lies in a single cut plane, $\mathbb { C } _ { \alpha _ { r } } , \ \mathrm { s a y }$ . Along each $\gamma _ { r }$ we will choose a value of the argument $\mathrm { a r g } _ { \alpha _ { \eta } }$ which is continuous on $\mathbb { C } _ { \alpha _ { r } }$ and such that $\arg _ { \alpha _ { r } } \gamma _ { r } ( t _ { r } ) = \arg _ { \alpha _ { r + 1 } } \gamma _ { r + 1 } ( t _ { r } )$ ， $0 \leq r \leq n - 1$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma_ {r}} \frac {1}{z} d z & = & \log \gamma (t _ {r}) - \log (\gamma (t _ {r - 1})) \\ & = & \log | \gamma (t _ {r}) | - \log | \gamma (t _ {r - 1}) | + i \left(\arg_ {\alpha_ {r}} (\gamma (t _ {r})) - \arg_ {\alpha_ {r}} (\gamma (t _ {r - 1}))\right). \end{array}
$$

Now 

$$
\begin{array}{r c l} \int_ {\gamma} \frac {1}{z} d z & = & \sum_ {r = 1} ^ {n} \int_ {\gamma_ {r}} \frac {1}{z} d z \\ & = & \sum_ {r = 1} ^ {n} (\log | \gamma (t _ {r}) | - \log | \gamma (t _ {r - 1}) |) + i \sum_ {r = 1} ^ {n} \left(\arg_ {\alpha_ {r}} (\gamma (t _ {r})) - \arg_ {\alpha_ {r}} (\gamma (t _ {r - 1}))\right). \end{array}
$$

The real parts cancel. The imaginary parts sum to 

$$
\arg_ {\alpha_ {n}} (\gamma (t _ {n})) - \arg_ {\alpha_ {0}} (\gamma (t _ {0})),
$$

the total change in argument around $\gamma _ { ; }$ , i.e. 2πw $( \gamma , 0 )$ 

More generally, we have the following formula for the winding number around $z _ { \mathrm { 0 } }$ for a closed path that does not pass through $z _ { \mathrm { 0 } }$ 

## Proposition 4.5.3

Let $\gamma$ be a closed path that does not pass through $z _ { \mathrm { 0 } }$ . Then 

$$
w (\gamma , z _ {0}) = \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z - z _ {0}} d z.
$$

Proof. This is just a change-of-origin argument. Let $\gamma : [ a , b ]  \mathbb { C }$ be a closed path that does not pass through $z _ { \mathrm { 0 } }$ . Consider the path $\gamma _ { 1 } ( t ) = \gamma ( t ) - z _ { 0 } ;$ this is $\gamma$ translated by $z _ { \mathrm { 0 } }$ Then $w ( \gamma , z _ { 0 } ) = w ( \gamma _ { 1 } , 0 )$ . Now 

$$
\begin{array}{r c l} \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z - z _ {0}} d z & = & \frac {1}{2 \pi i} \int_ {a} ^ {b} \frac {1}{\gamma (t) - z _ {0}} \gamma^ {\prime} (t) d t \\ & = & \frac {1}{2 \pi i} \int_ {a} ^ {b} \frac {1}{\gamma_ {1} (t)} \gamma_ {1} ^ {\prime} (t) d t \mathrm{as} \gamma^ {\prime} (t) = \gamma_ {1} ^ {\prime} (t) \\ & = & \frac {1}{2 \pi i} \int_ {\gamma_ {1}} \frac {1}{z} d z \\ & = & w (\gamma_ {1}, 0). \end{array}
$$

The following results are obvious in terms of the geometric meaning of winding number. 

## Proposition 4.5.4

(i) Let $\gamma _ { 1 } , \gamma _ { 2 }$ be closed paths that do not pass through $z _ { \mathrm { 0 } }$ . Then 

$$
w (\gamma_ {1} + \gamma_ {2}, z _ {0}) = w (\gamma_ {1}, z _ {0}) + w (\gamma_ {2}, z _ {0}).
$$

(ii) Let $\gamma$ be a closed path that does not pass through $z _ { \mathrm { 0 } }$ . Then 

$$
w (- \gamma , z _ {0}) = - w (\gamma , z _ {0}).
$$

Proof. We prove (i). To see this, note that by Proposition 4.3.2(i) we have that 

$$
\begin{array}{r c l} {w (\gamma_ {1} + \gamma_ {2}, z _ {0})} & = & {\frac {1}{2 \pi i} \int_ {\gamma_ {1} + \gamma_ {2}} \frac {1}{z - z _ {0}} d z} \\ & = & {\frac {1}{2 \pi i} \int_ {\gamma_ {1}} \frac {1}{z - z _ {0}} d z + \frac {1}{2 \pi i} \int_ {\gamma_ {2}} \frac {1}{z - z _ {0}} d z} \\ & = & {w (\gamma_ {1}, z _ {0}) + w (\gamma_ {2}, z _ {0}).} \end{array}
$$

We prove (ii). By Proposition 4.3.2(i) we have that 

$$
\begin{array}{r c l} {w (- \gamma , z _ {0})} & = & {\frac {1}{2 \pi i} \int_ {- \gamma} \frac {1}{z - z _ {0}} d z} \\ & = & {- \frac {1}{2 \pi i} \int_ {\gamma} \frac {1}{z - z _ {0}} d z} \\ & = & {w (\gamma , z _ {0}).} \end{array}
$$

We can now state Cauchy’s Theorem. 

## Theorem 4.5.5 (Cauchy’s Theorem)

Let $f$ be holomorphic on a domain D and let γ be a closed contour in D that does not wind around any point outside D (i.e. $w ( \gamma , z ) = 0$ for $a l l \ z \notin D )$ . Then $\textstyle \int _ { \gamma } f = 0$ 

Remark. The strength of Cauchy’s Theorem is that we do not need to know if $f$ has an anti-derivative on D. (If f did have an antiderivative on D then $\textstyle \int _ { \gamma } f = 0$ follows Rimmediately from the Fundamental Theorem of Contour Integration; however, possessing an antiderivative is an extremely strong assumption on $f .$ See Theorem 4.3.3 and the remarks following it.) 

Remark. See Figure 4.5.2 for examples of the hypotheses of Cauchy’s Theorem. 

Proof. There are many proofs of Cauchy’s Theorem; here we give one based on Green’s Theorem (see MATH10121 Calculus and Vectors). We assume (in addition to the hypotheses stated) that $f$ has continuous partial derivatives. 

Green’s theorem states the following: suppose that $\gamma$ is a piecewise smooth closed contour bounding a region Γ, g, h are $C ^ { 1 }$ functions defined on an open set containing $\Gamma _ { \mathrm { { ; } } }$ then 

$$
\int_ {\gamma} g (x, y) d x + h (x, y) d y = \int \int_ {\Gamma} \left(\frac {\partial h}{\partial x} - \frac {\partial g}{\partial y}\right) d x d y.\tag{4.5.2}
$$

Let $f$ be as in the hypotheses and write $f ( z ) = f ( x + i y ) = u ( x , y ) + i v ( x , y )$ . Note that $d z = d x + i d y$ . Then 

$$
\int_ {\gamma} f d z = \int_ {\gamma} (u + i v) (d x + i d y)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/f9c06b5ee6227547604caa5cd99c31e863d33e2fbe0dde7fa3187cf0070dd250.jpg)



(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/072753a0fe372083041f9d9024f72a7d9be156ce561f41030983ecc60357b80f.jpg)



(ii)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/4381fdf01128da32de17dd82d8925c54ef90ae5e70c3d294644ccec94b122d6e.jpg)



(iii)



Figure 4.5.2: In (i) and (ii), γ has winding number zero around every point outside $D ,$ so the hypotheses of Cauchy’s Theorem (Theorem 4.5.5 hold. In $( \mathrm { i i i } ) ~ \gamma$ has winding number 1 around points inside the ‘hole’ in D, hence the hypothesis of Cauchy’s Theorem do not hold.


$$
\begin{array}{r l} {=} & {\int_ {\gamma} u d x - v d y + i \int_ {\gamma} v d x + u d y} \\ {=} & {\int \int_ {\Gamma} \left(- \frac {\partial v}{\partial x} - \frac {\partial u}{\partial y}\right) d x d y + \int \int_ {\Gamma} \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) d x d y} \\ {=} & {0} \end{array}
$$

as, by the Cauchy-Riemann equations, $\partial u / \partial x = \partial v / \partial y$ and $\partial u / \partial y = - \partial v / \partial x$ hold everywhere on Γ. ✷ 

Remark. In many ways, this proof is cheating: Green’s Theorem is a deep theorem and not easy to prove. There are direct proofs of Cauchy’s theorem, but they are lengthy and dificult. (The idea is to build D up from smaller pieces, often starting with the case when D is a triangle; see Stewart and Tall, p.143.) 

Another reason for why the above proof is cheating is that Green’s theorem requires the partial derivatives in (4.5.2) to be continuous. In general, the statement of Cauchy’s Theorem only requires the partial derivatives to exist in D (i.e. we do not need to assume that they are continuous). In fact, as we shall see, the existence of the derivative on a domain forces the derivative (and so the partial derivatives) to be continuous (indeed, if the derivative exists on a domain then the function is diferentiable infinitely many times). However the proof of this fact uses Cauchy’s Theorem. 

There are many variants of Cauchy’s Theorem. Here we give just two simple modifications. 

Our first variant deals with simply connected domains. Heuristically, a domain is simply connected if it does not have any holes in it. (For example, in Figure 4.5.2(i) the domain $D$ is simply connected; however the domains D in Figures 4.5.2(ii) and (iii) are not simply connected as they have holes in them.) More precisely: 

Definition. A domain D is simply connected if for all closed contours $\gamma$ in $D$ and for all $z \not \in D$ , we have $w ( \gamma , z ) = 0$ 

## Theorem 4.5.6 (Cauchy’s Theorem for simply connected domains)

Suppose that D is a simply connected domain and f is a holomorphic function on D. Then for any closed contour γ we have that $\textstyle \int _ { \gamma } f = 0$ 

More generally, we can ask about integrating around several closed contours. 

## Theorem 4.5.7 (The Generalised Cauchy Theorem)

Let D be a domain and let f be holomorphic on D. Let $\gamma _ { 1 } , \ldots , \gamma _ { n }$ be closed contours in D. Suppose that 

$$
w (\gamma_ {1}, z) + \dots + w (\gamma_ {n}, z) = 0 \text {   for   all   } z \notin D.
$$

Then 

$$
\int_ {\gamma_ {1}} f + \dots + \int_ {\gamma_ {n}} f = 0.
$$

Remark. The hypotheses of the Generalised Cauchy Theorem (Theorem 4.5.7) give one way of extending Cauchy’s Theorem to non-simply connected domains. Consider the example in Figure 4.5.3. Here, if z is ‘outside’ D then clearly $w ( \gamma _ { 1 } , z ) = w ( \gamma _ { 2 } , z ) = 0$ . If z is in the ‘hole’ in D then $w ( \gamma _ { 1 } , z ) = 1 , w ( \gamma _ { 2 } , z ) = - 1$ so that $w ( \gamma _ { 1 } , z ) + w ( \gamma _ { 2 } , z ) = 0$ . Hence the hypotheses of the Generalised Cauchy Theorem hold. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/0986f44a37b0a236e423b62028ca0424fac4f17d77a816c775bb32dc79e7abfa.jpg)



Figure 4.5.3: An example of closed contours that satisfy the hypotheses in the Generalised Cauchy Theorem (Theorem 4.5.7).


Proof of Theorem 4.5.7. Suppose that $\gamma _ { r }$ starts and ends at $z _ { j } \in D , 1 \leq j \leq n$ Choose any $z _ { 0 } \in D$ and contours $\sigma _ { 1 } , \ldots , \sigma _ { n }$ in D which join $z _ { \mathrm { 0 } }$ to $z _ { 1 } , \dots , z _ { n } .$ respectively. (See Figure 4.5.4.) Note that, for each $j , \sigma _ { j } + \gamma _ { j } - \sigma _ { j }$ is a closed contour that starts and ends at $z _ { \mathrm { 0 } }$ and, moreover, that for $z \not \in D$ we have $w ( \sigma _ { j } + \gamma _ { j } - \sigma _ { j } , z ) = w ( \gamma _ { j } , z )$ . We see that 

$$
\gamma = \sigma_ {1} + \gamma_ {1} - \sigma_ {1} + \dots + \sigma_ {n} + \gamma_ {n} - \sigma_ {n}
$$

is a closed contour that starts and ends at $z _ { 0 } .$ . Let $z \not \in D$ . Then, using Proposition 4.5.4, 

$$
w (\gamma , z) = w \left(\sigma_ {1} + \gamma_ {1} - \sigma_ {1} + \dots + \sigma_ {n} + \gamma_ {n} - \sigma_ {n}, z\right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/0f6c0129c4ae3ac896eb83d4ffc54bee1841a65ec5f7cdacc3c492d308d2e6e2.jpg)



Figure 4.5.4: The path $\gamma$ is formed by starting at $z _ { \mathrm { 0 } }$ , traversing $\sigma _ { 1 }$ , then around $\gamma _ { 1 }$ , then back along $\sigma _ { 1 }$ , then along $\sigma _ { 2 }$ , around $\gamma _ { 2 }$ , back along $\sigma _ { 2 }$ , along $\sigma _ { 3 }$ , around $\gamma _ { 3 }$ and back along $\sigma _ { 3 }$ , ending at $z _ { \mathrm { 0 } }$ .


$$
\begin{array}{l l} = & \sum_ {j = 1} ^ {n} w (\sigma_ {j} + \gamma_ {j} - \sigma_ {j}, z) \\ = & \sum_ {j = 1} ^ {n} w (\gamma_ {j}, z) \\ = & 0. \end{array}
$$

Hence by Cauchy’s Theorem $\textstyle \int _ { \gamma } f = 0$ . Hence 

$$
\sum_ {j = 1} ^ {n} \left(\int_ {\sigma_ {j}} f + \int_ {\gamma_ {j}} f + \int_ {- \sigma_ {j}} f\right) = \sum_ {j = 1} ^ {n} \int_ {\gamma_ {j}} f
$$

as $\textstyle \int _ { - \sigma _ { j } } f = - \int _ { \sigma _ { j } } f .$ 

✷ 

# Exercises for Part 4

## Exercise 4.1

Draw the following paths: 

(i) $\gamma ( t ) = e ^ { - i t } , 0 \leq t \leq \pi ,$ 

(ii) $\gamma ( t ) = 1 + i + 2 e ^ { i t } , 0 \leq t \leq 2 \pi .$ 

(iii) $\gamma ( t ) = t + i \cosh t , - 1 \leq t \leq 1 ,$ 

(iv) γ(t) = cosh t + i sinh t, $\cdot 1 \leq t \leq 1$ 

## Exercise 4.2

Find the values of 

$$
\int_ {\gamma} x - y + i x ^ {2} d z
$$

where $z = x +$ iy and $\gamma$ is: 

(i) the straight line joining 0 to $1 + i ;$ 

(ii) the imaginary axis from 0 to $i ;$ 

(iii) the line parallel to the real axis from i to $1 + i .$ 

## Exercise 4.3

Let 

$$
\gamma_ {1} (t) = 2 + 2 e ^ {i t}, 0 \leq t \leq 2 \pi ,
$$

$$
\gamma_ {2} (t) = i + e ^ {- i t}, 0 \leq t \leq \pi / 2.
$$

Draw the paths $\gamma _ { 1 } , \gamma _ { 2 }$ 

From the definition $\textstyle \int _ { \gamma } f = \int _ { a } ^ { b } f ( \gamma ( t ) ) \gamma ^ { \prime } ( t )$ dt, calculate 

$$
\mathrm{(i)} \int_ {\gamma_ {1}} \frac {d z}{z - 2}, \mathrm{(ii)} \int_ {\gamma_ {2}} \frac {d z}{(z - i) ^ {3}}.
$$

## Exercise 4.4

Let $\gamma$ denote the circular path with centre 1 and radius 1, described once anticlockwise and starting at the point 2. Let $f ( z ) = | z | ^ { 2 }$ . Write down a parametrisation of $\gamma .$ Hence calculate $\begin{array} { r } { \int _ { \gamma } | z | ^ { 2 } d z } \end{array}$ 

## Exercise 4.5

For each of the following functions find an anti-derivative and calculate the integral along any smooth path from 0 to i: 

(i) $f : \mathbb { C } \to \mathbb { C } , f ( z ) = z ^ { 2 } \sin z ;$ 

(ii) $f : \mathbb { C } \to \mathbb { C } , f ( z ) = z e ^ { i z }$ 

## Exercise 4.6

Calculate $\begin{array} { r } { \int _ { \gamma } | z | ^ { 2 } } \end{array}$ dz where 

(i) γ denotes the contour that goes vertically from 0 to i then horizontally from i to $1 + i ;$ 

(ii) γ denotes the contour that goes horizontally from 0 to 1 then vertically from 1 to $1 + i .$ 

What does this tell you about possibility of the existence of an anti-derivative for $f ( z ) =$ $| z | ^ { 2 } \rangle$ 

## Exercise 4.7

Let $\gamma$ denote the semi-circular path along a circle with centre 0 and radius 3 which starts at 3 and ends at 3. Write down a parametrisation of $\gamma$ 

Let $f ( z ) = 1 / z ^ { 2 }$ defined on the domain $D = \mathbb { C } \setminus \{ 0 \}$ . Calculate $\textstyle \int _ { \gamma } f .$ 

Write down a parametrisation of $- \gamma$ . Calculate $\textstyle \int _ { - \gamma } f$ R<sub>from</sub> <sub>the</sub> <sub>definition</sub> <sub>of</sub> <sub>the</sub> <sub>contour</sub> integral and check that, in this case, $\textstyle \int _ { - \gamma } f = - \int _ { \gamma } f .$ 

## Exercise 4.8

Prove Proposition $4 . 3 . 2 ( \mathrm { i v ) }$ : Let D be a domain, γ a contour in $D ,$ and let $f : D  \mathbb { C }$ be continuous. Let $- \gamma$ denote the reversed path of $\gamma .$ . Show that 

$$
\int_ {- \gamma} f = - \int_ {\gamma} f.
$$

## Exercise 4.9

Let $f , g : D \to \mathbb { C }$ be holomorphic. Let $\gamma$ be a smooth path in D starting at $z _ { \mathrm { 0 } }$ and ending at $z _ { 1 }$ . Prove the complex analogue of the integration by parts formula: 

$$
\int_ {\gamma} f g ^ {\prime} = f (z _ {1}) g (z _ {1}) - f (z _ {0}) g (z _ {0}) - \int_ {\gamma} f ^ {\prime} g.
$$

## Exercise 4.10

Calculate (by eye) the winding number around any point which is not on the path. 

## Exercise 4.11

Let 

$$
\gamma_ {1} (t) = - 1 + \frac {1}{2} e ^ {i t}, 0 \leq t \leq 2 \pi ,
$$

$$
\gamma_ {2} (t) = 1 + \frac {1}{2} e ^ {i t}, 0 \leq t \leq 2 \pi ,
$$

$$
\gamma (t) = 2 e ^ {i t}, 0 \leq t \leq 2 \pi .
$$

Let $f ( z ) = 1 / ( z ^ { 2 } - 1 )$ . Use the Generalised Cauchy Theorem to deduce that 

$$
\int_ {\gamma} f d z = \int_ {\gamma_ {1}} f d z + \int_ {\gamma_ {2}} f d z.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/0d7a6ce28e6d7ffbcf7d9668424947ca0a5d21d4887e4d3c7973d37450f658a6.jpg)



Figure 4.6.1: See Exercise 4.10.


## Exercise 4.12

Let $\gamma _ { 1 }$ denote the unit circle centred at 0, radius 1, described anti-clockwise. Let $f ( z ) = 1 / z$ Show that $\textstyle \int _ { \gamma _ { 1 } } f = 2 \pi i$ . Let $\gamma _ { 2 }$ be the closed contour as illustrated in Figure 4.6.2. Use the Generalised Cauchy Theorem on an appropriate domain to calculate $\textstyle \int _ { \gamma _ { 2 } } f .$ 

## Exercise 4.13

Let D be the domain $\mathbb { C } \setminus \{ z _ { 1 } , z _ { 2 } \}$ . Suppose that $\gamma , \gamma _ { 1 } , \gamma _ { 2 }$ are closed contours in D as illustrated in Figure 4.6.3. Suppose that 

$$
\int_ {\gamma_ {1}} f = 3 + 4 i, \quad \int_ {\gamma_ {2}} f = 5 + 6 i.
$$

Use the Generalised Cauchy Theorem to calculate $\textstyle \int _ { \gamma } f .$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/85b51cfa0b79161569d935485e03330bafbcef8fda9b13734e641c762fbbfaa4.jpg)



Figure 4.6.2: Here $\gamma _ { 1 }$ denotes the unit circle described anticlockwise and $\gamma _ { 2 }$ is an arbitrary closed contour that winds once around 0.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/542a987f-ad5f-48e3-bd91-56810869114e/4574b4c69d36f87f294310e2c4320ad2a990e5d219583f79b8c6e695750e11d4.jpg)



Figure 4.6.3: See Exercise 4.13.


## 5. Cauchy’s Integral Formula and Taylor’s Theorem

## 5.1 Cauchy’s Integral Formula

One of the most remarkable facts in complex analysis is Cauchy’s Integral Formula. This says that, in a sense, one can diferentiate a function just by knowing how to integrate it. (This partly explains why complex analysis is so much easier than real analysis. In real analysis, we say that a function is $C ^ { r }$ if it can be diferentiated r times and the rth derivative is continuous. Then $C ^ { 1 } \supset C ^ { 2 } \supset \cdots$ and we think of a function that is $C ^ { r }$ for a large r as being ‘nice’. If we diferentiate a $C ^ { r }$ function then we obtain a $C ^ { r - 1 }$ function, i.e. diferentiation takes nice functions and makes them slightly ‘less nice’. Integration, however, works the other way: the indefinite integral of a $C ^ { r }$ function is $C ^ { r + 1 }$ . Hence integration makes nice functions ‘even nicer’. In terms of complex analysis, this distinction into $C ^ { r }$ functions does not have any meaning: as we shall see, if a function is diferentiable once then it is diferentiable infinitely many times!) 

## Theorem 5.1.1 (Cauchy’s Integral Formula for a circle)

Suppose that f is holomorphic on the disc $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < R \}$ . For $0 < r < R$ let $C _ { r }$ be the path $C _ { r } ( t ) = z _ { 0 } + r e ^ { i t } , 0 \leq t \leq 2 \pi$ (so that $C _ { r }$ is the circle with centre $z _ { \mathrm { 0 } }$ and radius $r )$ . Then for $| w - z _ { 0 } | < r$ we have that 

$$
f (w) = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{z - w} d z.\tag{5.1.1}
$$

Remark. Equation (5.1.1) has the following remarkable corollary: if we know the value of the function $f$ along the closed path $C _ { r }$ then we know the values of the function at all points inside the disc $C _ { r }$ . This does not have an analogue in real analysis. 

Remark. Theorem 5.1.1 is formulated in terms of the function being holomorphic on a disc and integrating around circles. This is not necessary, and a more general version of Cauchy’s Integral Formula holds provided that f is holomorphic on a simply connected domain D and we replace $C _ { r }$ by an appropriate simple closed loop. (A closed loop γ is called simple ${ \mathrm { i f } } ,$ for every point z not on $\gamma ,$ the winding number is either $w ( \gamma , z ) = 0$ or $w ( \gamma , z ) = 1 . )$ 

Proof. Fix w such that $| w - z _ { 0 } | < r$ . Consider the function 

$$
g (z) = \frac {f (z) - f (w)}{z - w}.
$$

Then $g$ is diferentiable in the domain $D = \{ z \in \mathbb { C } \mid | z - z _ { 0 } | < R , z \neq w \}$ . Define the circle $S _ { \varepsilon }$ to be the circle centred at w and of radius $\varepsilon > 0$ 

$$
S _ {\varepsilon} (t) = w + \varepsilon e ^ {i t}, 0 \leq t \leq 2 \pi .
$$

Then, provided $\varepsilon > 0$ is suficiently small, both $C _ { r }$ and $S _ { \varepsilon }$ lie inside $D .$ 

We apply the Generalised Cauchy Theorem (Theorem 4.5.7) to the contours $S _ { \varepsilon }$ and $- C _ { r }$ . Suppose that z is not in the domain D. Then either $| z - z _ { 0 } | > R { \mathrm { ~ o r ~ } } z = w$ . In the first case, if $| z - z _ { 0 } | > R$ then $w ( S _ { \varepsilon } , z ) = w ( C _ { r } , z ) = 0$ . In the second case, ${ \mathrm { i f ~ } } z = w$ then $w ( S _ { \varepsilon } , z ) = 1$ and $w ( - C _ { r } , z ) = - 1$ . Hence we have that $w ( S _ { \varepsilon } , z ) + w ( - C _ { r } , z ) = 0$ for all $z \not \in D$ . Noting that $\textstyle { \int _ { - C _ { r } } g = - \int _ { C _ { r } } g }$ we have that, by the Generalised Cauchy Theorem (Theorem 4.5.7), 

$$
\int_ {C _ {r}} g (z) d z = \int_ {S _ {\varepsilon}} g (z) d z.\tag{5.1.2}
$$

Now, from the definition of $^ { g , }$ we have that li $\operatorname { a } _ { z \to w } g ( z ) = f ^ { \prime } ( w )$ . As $\left| f ^ { \prime } ( w ) \right|$ is finite, it follows that $g ( z )$ is bounded for z suficiently close to w, i.e. there exist $\delta > 0$ and $M > 0$ such that if $0 < | w - z | < \delta$ then $| g ( z ) | < M$ 

Hence, if $\varepsilon < \delta$ , the Estimation Lemma (Lemma 4.4.2) implies that 

$$
\left| \int_ {S _ {\varepsilon}} g (z) d z \right| \leq M 2 \pi \varepsilon .
$$

By (5.1.2) it follows that 

$$
\left| \int_ {C _ {r}} g (z) d z \right| \leq M 2 \pi \varepsilon ,
$$

and since we can take $\varepsilon > 0$ to be arbitrarily small, it follows that 

$$
\int_ {C _ {r}} g (z) d z = 0.\tag{5.1.3}
$$

Recalling that $g ( z ) = ( f ( z ) - f ( w ) ) / ( z - w )$ and that $f ( w )$ is constant, we can substitute this expression for $g$ into (5.1.3) to obtain 

$$
\begin{array}{r c l} \int_ {C _ {r}} \frac {f (z)}{z - w} d z & = & \int_ {C _ {r}} \frac {f (w)}{z - w} d z \\ & = & f (w) \int_ {C _ {r}} \frac {1}{z - w} d z \\ & = & f (w) 2 \pi i w (C _ {r}, w) \\ & = & f (w) 2 \pi i \end{array}
$$

as $C _ { r }$ winds once anticlockwise around w. Hence 

$$
f (w) = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{z - w} d z.
$$

## §<sup>5.2</sup> <sup>Taylor</sup> <sup>series</sup>

The integral formula allows us to express a diferentiable function as a power series (the Taylor series expansion). Hence by Theorem 3.3.2 it follows that if f is diferentiable once then it is diferentiable arbitrarily many times. 

## Theorem 5.2.1 (Taylor’s Theorem)

Suppose that f is holomorphic in the domain D. Then all of the higher derivatives of $f$ exist in D and, on any disc 

$$
\{z \in \mathbb {C} | | z - z _ {0} | <   R \} \subset D,
$$
f has a Taylor series expansion given by 

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (z _ {0})}{n !} (z - z _ {0}) ^ {n}.
$$

Furthermore, $i f 0 < r < R$ and $C _ { r } ( t ) = z _ { 0 } + r e ^ { i t } , 0 \leq t \leq 2 \pi$ , then 

$$
f ^ {(n)} (z _ {0}) = \frac {n !}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z.
$$

Remark. This version of Taylor’s Theorem is false in the case of real analysis in the following sense: there are functions that are diferentiable an arbitrary number of times but that are not equal to their Taylor series. For example, if 

$$
f (x) = \left\{ \begin{array}{l l} e ^ {- 1 / x ^ {2}}, & x \neq 0 \\ 0, & x = 0 \end{array} \right.
$$

then $f$ is diferentiable arbitrarily many times. However, one can check (by diferentiation from first principles) that $f ^ { ( n ) } ( 0 ) = 0$ for all $n ,$ so $f$ has Taylor series 0 at 0. As $f \neq 0$ near 0, it follows that $f$ is not equal to its Taylor series. 

Definition. If, for each $z _ { 0 } \in D .$ , a function $f : D  \mathbb { C }$ is equal to its Taylor series at $z _ { \mathrm { 0 } }$ on some open disc then we say that $f$ is analytic. (It follows from Theorem 5.2.1 that all complex diferentiable functions are analytic; however the example in the remark above shows that not all infinitely real-diferentiable functions are analytic.) 

Proof of Theorem 5.2.1. First recall that for any $w \in \mathbb { C }$ we have 

$$
1 + w + \dots + w ^ {m} = \frac {1 - w ^ {m + 1}}{1 - w}\quad(w\ne1).
$$

Put $w = h / ( z - z _ { 0 } )$ . Then 

$$
\begin{array}{r c l} {1 + \frac {h}{z - z _ {0}} + \dots + \frac {h ^ {m}}{(z - z _ {0}) ^ {m}}} & = & {\frac {1 - \left(\frac {h}{z - z _ {0}}\right) ^ {m + 1}}{1 - \frac {h}{z - z _ {0}}}} \\ & = & {\frac {\left(1 - \left(\frac {h}{z - z _ {0}}\right) ^ {m + 1}\right)}{z - z _ {0} - h} \times (z - z _ {0}).} \end{array}
$$

Hence 

$$
{\frac {1}{z - (z _ {0} + h)}} = {\frac {1}{z - z _ {0} - h}} = {\frac {1}{z - z _ {0}}} + {\frac {h}{(z - z _ {0}) ^ {2}}} + \dots + {\frac {h ^ {m}}{(z - z _ {0}) ^ {m + 1}}} + {\frac {h ^ {m + 1}}{(z - z _ {0}) ^ {m + 1} (z - z _ {0} - h)}}.
$$

Fix h such that $0 < | h | < R$ and suppose, for the moment, that $| h | < r < R$ Then Cauchy’s Integral formula, together with the above identity, gives 

$$
\begin{array}{l} f (z _ {0} + h) \\ = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{z - (z _ {0} + h)} d z \end{array}
$$

$$
\begin{array}{r l} {=} & {\frac {1}{2 \pi i} \int_ {C _ {r}} f (z) \left(\frac {1}{z - z _ {0}} + \frac {h}{(z - z _ {0}) ^ {2}} + \dots + \frac {h ^ {m}}{(z - z _ {0}) ^ {m + 1}} \right.} \\ & {\left. + \frac {h ^ {m + 1}}{(z - z _ {0}) ^ {m + 1} (z - z _ {0} - h)}\right) d z} \\ {=} & {\sum_ {n = 0} ^ {m} a _ {n} h ^ {n} + A _ {m}.} \end{array}
$$

where 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

and 

$$
A _ {m} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z) h ^ {m + 1}}{(z - z _ {0}) ^ {m + 1} (z - z _ {0} - h)} d z.
$$

We show that $A _ { m } \to 0$ as $m \to \infty$ 

As $f$ is diferentiable on $C _ { r }$ , it is bounded. So there exists $M > 0$ such that $| f ( z ) | \leq M$ for all z on $C _ { r }$ 

By the reverse triangle inequality, using the facts that $\left| h \right| < r = \left| z - z _ { 0 } \right|$ for $z \ \mathrm { o n } \ C _ { r }$ , we have that 

$$
| z - z _ {0} - h | \geq | | z - z _ {0} | - | h | | = r - | h |.
$$

Hence, by the Estimation Lemma (Lemma 4.4.2) 

$$
| A _ {m} | \leq \frac {1}{2 \pi} \frac {M | h | ^ {m + 1}}{r ^ {m + 1} (r - | h |)} 2 \pi r = \frac {M | h |}{r - | h |} \left(\frac {| h |}{r}\right) ^ {m}.
$$

Since $| h | < r ,$ this tends to zero as $m \to \infty$ . Hence 

$$
f (z _ {0} + h) = \sum_ {n = 0} ^ {\infty} a _ {n} h ^ {n}
$$

for $| h | < R$ with 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

provided that r satisfies $| h | < r < R$ . However, the integral is unchanged if we vary r in the whole range $0 < r < R$ . Hence this formula is valid for the whole of this range of $r .$ . 

Finally, we put $h = z - z _ { 0 }$ . Then we have that 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

for $| z - z _ { 0 } | < R .$ with $a _ { n }$ given as above. From Theorem 3.3.2 we know that a power series can be diferentiated term-by-term as many times as we please and that 

$$
a _ {n} = \frac {f ^ {(n)} (z _ {0})}{n !}.
$$

One immediate consequence of Taylor’s Theorem is that the coeficients of the Taylor series expansion for f are uniquely defined. More precisely, we have the following result. 

## Proposition 5.2.2

Suppose that 

$$
\sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} = \sum_ {n = 0} ^ {\infty} b _ {n} (z - z _ {0}) ^ {n}\tag{5.2.1}
$$

for all $z \in \mathbb { C }$ such that $| z - z _ { 0 } | < R$ . Then $a _ { n } = b _ { n }$ for all $n \in \mathbb { N }$ 

Proof. Subtracting the right-hand side from the left-hand side in (5.2.1), it is suficient to prove that if 

$$
\sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} = 0\tag{5.2.2}
$$

for all $z \in \mathbb { C }$ with $| z - z _ { 0 } | < R$ then $a _ { n } = 0$ . Diferentiate both sides of (5.2.2) k times to see that, for each $k \in \mathbb { N } , \sum _ { n = k } ^ { \infty } n ( n - 1 ) \cdots ( n - ( k - 1 ) ) a_n ( z - z _ { 0 } ) ^ { n - k } = 0$ . Putting $z = z _ { 0 }$ Pinto this expression for each k then gives that $a _ { k } = 0$ ✷ 

Often, if we are given a function f and want to calculate the Taylor series of f on some disc, then we may be able to use Proposition5.2.2 to obtain the Taylor series of $f$ without using the formula for the coeficients $a _ { n }$ given in Theorem 5.2.1. 

Example. We can find the Taylor series for $f ( z ) = \sin ^ { 2 } z$ as follows. 

Recall that cos $\begin{array} { r } { z = \sum _ { n = 0 } ^ { \infty } ( - 1 ) ^ { n } z ^ { 2 n } / ((2n)!) } \end{array}$ and that this converges for all $z \in \mathbb { C }$ . Also recall that $s i n ^ { 2 } z = 1 - \cos { 2 z }$ . Hence 

$$
\sin^2 z=\frac{1-\cos(2z)}2=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}2^{2n-1}}{(2n)!}z^{2n}.
$$

As this is a power series that is equal to $f ( z )$ and is valid for all $z \in \mathbb { C }$ , by Proposition 5.2.2 this must be the Taylor series of f on $\mathbb { C }$ 

## 5.3 Applications of Cauchy’s Integral Formula

Cauchy’s Integral Formula has many applications; here we give just three. 

## 5.3.1 Cauchy’s Estimate

As a consequence of the formula for the nth derivative of $f$ in terms of an integral given in Taylor’s Theorem, we have the following estimate. 

## Lemma 5.3.1 (Cauchy’s Estimate)

Suppose that $f$ is holomorphic on $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < R \}$ $I f 0 < r < R$ and $| f ( z ) | \leq M$ for all z such that $| z - z _ { 0 } | = r$ then, for all $n \geq 0$ 

$$
| f ^ {(n)} (z _ {0}) | \leq \frac {M n !}{r ^ {n}}.
$$

Proof. $\mathrm { B y }$ Theorem 5.2.1 we know that 

$$
f ^ {(n)} (z _ {0}) = \frac {n !}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z.
$$

By the Estimation Lemma (Lemma 4.4.2), 

$$
\begin{array}{r c l} | f ^ {(n)} (z _ {0}) | & = & \frac {n !}{2 \pi} \left| \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z \right| \\ & \leq & \frac {n !}{2 \pi} \frac {M}{r ^ {n + 1}} 2 \pi r \\ & = & \frac {M n !}{r ^ {n}}. \end{array}
$$

## 5.3.2 Liouville’s Theorem

## Theorem 5.3.2 (Liouville’s Theorem)

Suppose that f is holomorphic and bounded on the whole of C. Then $f$ is a constant. 

Remark. By bounded we mean that there exists $M > 0$ such that $| f ( z ) | \leq M$ for all $z \in \mathbb { C } .$ 

Remark. This theorem has no analogue in real analysis. It is easy to think of functions $f : \mathbb { R }  \mathbb { R }$ that are diferentiable and bounded but not constant. (For example $f ( x ) =$ sin x.) 

Proof. Choose M such that $| f ( z ) | \leq M$ for all $z \in \mathbb { C }$ . Let $z _ { 0 } \in \mathbb { C }$ . Since f is holomorphic on the whole of $\mathbb { C } ,$ , it is holomorphic in the disc $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < R \}$ of radius R centred at z<sub>0</sub> for R as large as we please. By Cauchy’s Estimate (Lemma 5.3.1), we have for $0 < r < R$ 

$$
| f ^ {\prime} (z _ {0}) | \leq \frac {M}{r}.
$$

Since we can choose R as large as we please, so we can choose r as large as we please. Hence we can let $r  \infty$ . Hence $f ^ { \prime } ( z _ { 0 } ) = 0$ for every $z _ { 0 } \in \mathbb { C }$ . Hence f is a constant. ✷ 

## 5.3.3 The Fundamental Theorem of Algebra

Consider the equation $x - n = 0$ where $n \in \mathbb N .$ . This equation always has solutions $x \in \mathbb { N }$ (indeed, $x = n )$ . If, however, we consider $x + n = 0 , n \in \mathbb { N }$ , then we need to introduce negative integers to be able to solve this equation. More generally, consider the equation $p x - q = 0$ where $p , q \in \mathbb { Z } ;$ then we need to introduce rational numbers $\mathbb { Q }$ to be able to solve this equation. Continuing this theme, one can see that one needs to introduce surds (to solve $x ^ { 2 } - 2 = 0 )$ and complex numbers (to solve $x ^ { 2 } + 1 = 0 )$ . Let us ask the ultimate question along these lines: if we have a polynomial equation where the coeficients are complex numbers, do we need to invent a larger class of numbers to be able to solve this equation or will complex numbers sufice? The answer is that complex numbers are suficient. 

## Theorem 5.3.3 (The Fundamental Theorem of Algebra)

$L e t p ( z ) = z ^ { n } + a _ { n - 1 } z ^ { n - 1 } + \cdot \cdot \cdot + a _ { 1 } z + a _ { 0 }$ be a polynomial of degree $n \geq 1$ with coeficients $a _ { j } \in \mathbb { C }$ . Then there exists $\alpha \in \mathbb { C }$ such that $p ( \alpha ) = 0$ 

## Corollary 5.3.4

Let $p ( z ) = z ^ { n } + a _ { n - 1 } z ^ { n - 1 } + \cdot \cdot \cdot + a _ { 1 } z + a _ { 0 }$ be a polynomial of degree $n \geq 1$ with coeficients $a _ { j } \in \mathbb { C }$ . Then we can factorise $p ( z )$ : there exist $\alpha _ { j } \in \mathbb { C } , 1 \le j \le n$ such that 

$$
p (z) = \prod_ {j = 1} ^ {n} (z - \alpha_ {j}).
$$

Proof of Theorem 5.3.3. Suppose for a contradiction that there are no solutions to $p ( z ) = 0 , \mathrm { i . e }$ . suppose that $p ( z ) \neq 0$ for all $z \in \mathbb { C }$ 

If $p ( z ) \neq 0$ for all $z \in \mathbb { C }$ then $1 / p ( z )$ is holomorphic for all $z \in \mathbb { C }$ . We shall show that $1 / p ( z )$ is bounded and then use Liouville’s theorem to show that $p$ is constant. 

For $z \neq 0$ 

$$
{\frac {p (z)}{z ^ {n}}} = 1 + {\frac {a _ {n - 1}}{z}} + \dots + {\frac {a _ {1}}{z ^ {n - 1}}} + {\frac {a _ {0}}{z ^ {n}}} \to 1
$$

as $| z | \to \infty$ . Hence there exists $K > 0$ such that $\operatorname { i f } \left| z \right| > K$ then 

$$
\left| \frac {p (z)}{z ^ {n}} \right| \geq \frac {1}{2}.
$$

Re-arranging this implies that for $| z | > K$ we have that 

$$
\left| \frac {1}{p (z)} \right| \leq \frac {2}{| z ^ {n} |} \leq \frac {2}{K ^ {n}}.
$$

Hence $1 / p ( z )$ is bounded $\operatorname { i f } \left| z \right| > K$ 

We shall show that this bound continues to hold for $| z | \leq K$ . Let $z _ { 0 } \in \mathbb { C } , | z _ { 0 } | \le K$ Let $C _ { r } ( t ) = z _ { 0 } + r e ^ { i t } , 0 \leq t \leq 2 \pi$ , denote the circular path with centre $z _ { \mathrm { 0 } }$ and radius r. By choosing r suficiently large, we can assume that $C _ { r }$ is contained in $\{ z \in \mathbb { C } \mid | z | > K \}$ Hence, for such an $^ { r , }$ if z is any point on $C _ { r }$ then $| z | > K$ . Hence $\operatorname { i f } z$ is any point on $C _ { r }$ then $| 1 / p ( z ) | \leq 2 / K ^ { n }$ . By Cauchy’s Estimate (Lemma 5.3.1) it follows that 

$$
\left| \frac {1}{p (z _ {0})} \right| \leq \frac {2}{K ^ {n}}.
$$

Hence $| 1 / p ( z ) | \leq 2 / K ^ { n }$ for all $z \in \mathbb { C }$ , so that $p$ is a bounded holomorphic function on $\mathbb { C } .$ $\mathrm { B y }$ Liouville’s Theorem (Theorem 5.3.2), this implies that $p$ is constant, a contradiction. 

Proof of Corollary 5.3.4. Let $p ( z )$ be a degree n polynomial with coeficients in C. By Theorem 5.3.3 we can find $\alpha _ { 1 } \in \mathbb { C }$ such that $p ( \alpha _ { 1 } ) = 0$ . Write $p ( z ) = ( z - \alpha _ { 1 } ) q ( z )$ where $q ( z )$ is a degree $n - 1$ polynomial with coeficients in C. The proof then follows by induction on n. ✷ 

# Exercises for Part 5

## Exercise 5.1

Find the Taylor expansion of the following functions around 0 and find the radius of convergence: 

$$
\text {(i)} \sin^ {2} z, \text {(ii)} (2 z + 1) ^ {- 1}, \text {(iii)} f (z) = e ^ {z ^ {2}}.
$$

## Exercise 5.2

Calculate the Taylor series expansion of $\mathrm { L o g } ( 1 + z )$ around 0. What is the radius of convergence? 

## Exercise 5.3

Show that every polynomial p of degree at least 1 is surjective (that is, for all $a \in \mathbb { C }$ there exists $z \in \mathbb { C }$ such that $p ( z ) = a )$ 

## Exercise 5.4

Suppose that f is holomorphic on the whole of C and suppose that $| f ( z ) | \leq K | z | ^ { k }$ for some real constant $K > 0$ and some positive integer $k \geq 0$ . Prove that $f$ is a polynomial function of degree at most k. 

(Hint: Calculate the coeficients of $z ^ { n } , n \geq k$ , in the Taylor expansion of $f$ around 0.) 

## Exercise 5.5

(Sometimes one can use Cauchy’s Integral formula even in the case when f is not holomorphic.) 

Let $f ( z ) = | z + 1 | ^ { 2 } . \ \mathrm { L e t } \ \gamma ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi$ be the path that describes the unit circle with centre 0 anticlockwise. 

(i) Show that $f$ is not holomorphic on any domain that contains $\gamma .$ (Hint: use the Cauchy-Riemann Theorem.) 

(ii) Find a function g that is holomorphic on some domain that contains γ and such that $f ( z ) = g ( z )$ at all points on the unit circle $\gamma .$ (It follows that $\begin{array} { r } { \int _ { \gamma } f = \int _ { \gamma } g . ) } \end{array}$ (Hint: recall that if $w \in \mathbb { C }$ then $| w | ^ { 2 } = w \bar { w } . )$ 

(iii) Use Cauchy’s Integral formula to show that 

$$
\int_ {\gamma} | z + 1 | ^ {2} d z = 2 \pi i.
$$

## 6. Laurent series and singularities

## 6.1 Introduction

We have already seen that a holomorphic function f can be expressed as a Taylor series: i.e. if f is diferentiable on a domain D and $z _ { 0 } \in D$ then we can write 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}\tag{6.1.1}
$$

for suitable coeficients $a _ { n }$ , and this expression is valid for z such that $| z - z _ { 0 } | < R .$ , for some $R > 0 .$ . The idea of Laurent series is to generalise (6.1.1) to allow negative powers of $( z - z _ { 0 } )$ . This turns out to be a remarkably useful tool. 

## 6.2 Laurent series

Definition. A Laurent series is a series of the form 

$$
\sum_ {n = - \infty} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}.\tag{6.2.1}
$$

As (6.2.1) is a doubly infinite sum, we need to take care as to what it means. We define (6.2.1) to mean 

$$
\sum_ {n = 1} ^ {\infty} a _ {- n} (z - z _ {0}) ^ {- n} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} = \Sigma^ {-} + \Sigma^ {+}.
$$

The first question to address is when does (6.2.1) converge? For this, we need both Σ and $\Sigma ^ { + }$ to converge. 

Now $\Sigma ^ { + }$ converges for $| z - z _ { 0 } | < R _ { 2 }$ for some $R _ { 2 } ~ \geq ~ 0 .$ , where $R _ { 2 }$ is the radius of convergence of $\Sigma ^ { + }$ 

We can recognise $\Sigma ^ { - }$ as a power series in $( z - z _ { 0 } ) ^ { - 1 }$ . This has a radius of convergence equal to, say, $R _ { 1 } ^ { - 1 } \ge 0$ . That is, $\Sigma ^ { - }$ converges when $| ( z - z _ { 0 } ) ^ { - 1 } | < R _ { 1 } ^ { - 1 }$ . In other words, $\Sigma ^ { - }$ converges when $| z - z _ { 0 } | > R _ { 1 }$ 

Combining these, we see that if $0 \leq R _ { 1 } < R _ { 2 } \leq \infty$ then (6.2.1) converges on the annulus 

$$
\{z \in \mathbb {C} | R _ {1} <   | z - z _ {0} | <   R _ {2} \}.
$$

See Figure 6.2.1. 

The following theorem says that if we have a function f that is holomorphic on an annulus then it can be expressed as a Laurent series. (Compare this with Taylor’s Theorem: if f is holomorphic on a disc then it can be expressed as a Taylor series.) Moreover, we can obtain an expression for the coeficients $a _ { n }$ in terms of the function $f .$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/4f2813bdf6b3c90519aa9e15687a301c4130a6587caba56ad85ccb6ff7a98c1c.jpg)



Figure 6.2.1: An annulus in $\mathbb { C }$ with centre $z _ { \mathrm { 0 } }$ and radii $R _ { 1 } < R _ { 2 }$


## Theorem 6.2.1 (Laurent’s theorem)

Suppose that f is holomorphic on the annulus $\{ z \ \in \ \mathbb { C } \ | \ R _ { 1 } \ < \ | z - z _ { 0 } | \ < \ R _ { 2 } \}$ , where $0 \leq R _ { 1 } < R _ { 2 } \leq \infty$ . Then we can write f as a Laurent series: on $\{ z \in \mathbb { C } \mid R _ { 1 } < | z - z _ { 0 } | < R _ { 2 } \}$ we have 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 1} ^ {\infty} a _ {- n} (z - z _ {0}) ^ {- n}\tag{6.2.2}
$$

Moreover, let $R _ { 1 } < r < R _ { 2 }$ and let $C _ { r } ( t ) = z _ { 0 } + r e ^ { i t } , 0 \leq t \leq 2 \pi$ be the circular path around $z _ { \mathrm { 0 } }$ of radius r. Then 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z\tag{6.2.3}
$$

for $n \in \mathbb { Z }$ 

Remark. Note that in this case we cannot conclude that $a _ { n } = f ^ { ( n ) } ( z _ { 0 } ) / n !$ as we do not know that f is diferentiable at $z _ { \mathrm { 0 } }$ (indeed, it may not even be defined at z<sub>0</sub>). 

Remark. The proof is similar to the proof of Taylor’s Theorem and can be found in Stewart and Tall’s book (Theorem 11.1). 

We call the series (6.2.2) the Laurent series of $f ( z )$ about $z _ { \mathrm { 0 } }$ or the Laurent expansion of $f ( z )$ 

We call 

$$
\sum_ {n = - \infty} ^ {- 1} a _ {n} (z - z _ {0}) ^ {n}
$$

the principal part of the Laurent series. Thus the principal part of a Laurent series is the part that contains all the negative powers of $( z - z _ { 0 } )$ 

## 6.2.1 Calculating Laurent series

The following result tells us that the coeficients in the Laurent series expansion are uniquely determined (compare with the analogous result for Taylor series in Proposition 5.2.2). 

Proposition 6.2.2 

Suppose that 

$$
\sum_ {n = - \infty} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} = \sum_ {n = \infty} ^ {\infty} b _ {n} (z - z _ {0}) ^ {n}\tag{6.2.4}
$$

for all $z \in \mathbb { C }$ such that $R _ { 1 } < | z - z _ { 0 } | < R _ { 2 }$ . Then $a _ { n } = b _ { n }$ for all $n \in \mathbb { Z }$ 

Proof. Subtracting one side of (6.2.4) from the other tells us that it is suficient to prove that if 

$$
\sum_ {n = - \infty} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} = 0\tag{6.2.5}
$$

for all $z \in \mathbb { C }$ such that $R _ { 1 } < | z - z _ { 0 } | < R _ { 2 }$ then $a _ { n } \ = \ 0$ for all $n \in \mathbb { Z }$ . Let $f ( z ) =$ $\scriptstyle \sum _ { n = - \infty } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n }$ . Then $f$ is identically equal to 0. By Laurent’s Theorem we have that 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

where $C _ { r }$ is a circular path with centre $z _ { \mathrm { 0 } }$ and radius $r$ (with $R _ { 1 } < r < R _ { 2 } )$ , described once anticlockwise. As $f$ is identically equal to zero, the integrand in this expression is identically equal to 0. Hence $a _ { n } = 0$ ✷ 

Remark. Suppose that $f : D  \mathbb { C }$ is a holomorphic function. Suppose that the two (diferenet) annuli $\{ z \in \mathbb { C } \mid R _ { 1 } < | z - z _ { 0 } | < R _ { 2 } \} , \{ z \in \mathbb { C } \mid R _ { 1 } ^ { \prime } < | z - z _ { 0 } ^ { \prime } | < R _ { 2 } ^ { \prime } \} \subset D$ . Then by Laurent’s Theorem, we can expand $f$ on these two annuli as two Laurent series: 

$$
\sum_ {n = - \infty} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}, \quad \sum_ {n = - \infty} ^ {\infty} a _ {n} ^ {\prime} (z - z _ {0} ^ {\prime}) ^ {n},
$$

respectively. As these two annuli are diferent, there is no reason why the coeficients $a _ { n } .$ $a _ { n } ^ { \prime }$ should be the same. Indeed, we shall see some specific examples of this below. 

Given a specific function $f$ that is holomorphic on an annulus, we want to be calculate the Laurent series of $f ;$ that is, we want to be able to calculate the coeficients $a _ { n }$ . If we were to appeal directly to Theorem 6.2.1 we would have to evaluate the integral in (6.2.3). In general, this is dificult or time-consuming (Exercise 7.12 in the next section leads you through one example of this). Instead, we can appeal to Proposition 6.2.4: given a function f that is holomorphic on an annulus $R _ { 1 } < | z - z _ { 0 } | < R _ { 2 }$ , if we can find an expression of the form (6.2.1) that si equal to f on this annulus then it must be the Laurent series. 

Example. Let $f ( z ) = e ^ { z } + e ^ { 1 / z }$ . Recall that $\textstyle e ^ { z } = \sum _ { n = 0 } ^ { \infty } z ^ { n } / n !$ for all $z \in \mathbb { C }$ . Hence $\begin{array} { r } { e ^ { 1 / z } = \sum _ { n = 0 } ^ { \infty } z ^ { - n } / n ! } \end{array}$ for all $z \neq 0$ . Hence 

$$
f (z) = \sum_ {n = - \infty} ^ {\infty} a _ {n} z ^ {n} = \dots + \frac {1}{n ! z ^ {n}} + \dots + \frac {1}{2 ! z ^ {2}} + \frac {1}{z} + 2 + z + \frac {z ^ {2}}{2} + \dots + \frac {z ^ {n}}{n !} + \dots .
$$

where 

$$
a _ {n} = \frac {1}{n !} \text {   for   } n \geq 1, a _ {0} = 2, a _ {- n} = \frac {1}{n !} \text {   for   } n \geq 1.
$$

This expansion if valid for all $z \neq 0 .$ , i.e. $R _ { 1 } = 0 , R _ { 2 } = \infty$ 

Example. Let 

$$
f (z) = \frac {1}{z} + \frac {1}{1 - z}
$$

and let us calculate the Laurent series at $z _ { 0 } = 0 ,$ 

Now $1 / z$ is already a Laurent series at 0 (the only non-zero coeficient is $a _ { - 1 } = 1 )$ . Note that this converges if $z \neq 0$ (in this case, as there is only one term, checking convergence just means checking when this formula makes sense!). 

Now, by summing a geometric progression, we have that $\textstyle 1 / ( 1 - z ) = \sum _ { n = 0 } ^ { \infty } z ^ { n }$ and this power series converges for $| z | < 1$ 

Hence $f ( z )$ has Laurent series 

$$
f (z) = \frac {1}{z} + 1 + z + z ^ {2} + z ^ {3} + \dots = \sum_ {n = - 1} ^ {\infty} z ^ {n}
$$

and this expression is valid on the annulus $\{ z \in \mathbb { C } \mid 0 < | z | < 1 \}$ 

Example. Let 

$$
f (z) = \frac {1}{z - 1} - \frac {1}{z - 2}
$$

We will expand $f$ as three diferent Laurent series about $z _ { 0 } = 0$ , valid in three diferent annuli. 

First note that we can write 

$$
{\frac {1}{z - 1}} = {\frac {- 1}{1 - z}} = - \sum_ {n = 0} ^ {\infty} z ^ {n}\tag{6.2.6}
$$

(summing a geometric progression) and that this is valid for $| z | < 1$ . We can also write 

$$
{\frac {1}{z - 1}} = {\frac {1}{z}} {\frac {1}{\left(1 - {\frac {1}{z}}\right)}} = {\frac {1}{z}} \sum_ {n = 0} ^ {\infty} z ^ {- n} = \sum_ {n = 1} ^ {\infty} {\frac {1}{z ^ {n}}}
$$

by again noting that $\textstyle \sum _ { n = 0 } ^ { \infty } z ^ { - n } = 1 / ( 1 - z ^ { - 1 } )$ is the sum to infinity of a geometric progres-Psion with common ratio $z ^ { - 1 }$ . This converges for $| z ^ { - 1 } | < 1$ , i.e. $| z | > 1$ . Hence 

$$
{\frac {1}{z - 1}} = \sum_ {n = 1} ^ {\infty} {\frac {1}{z ^ {n}}}\tag{6.2.7}
$$

and this is valid for $| z | > 1$ 

Similarly, we can write 

$$
{\frac {1}{z - 2}} = {\frac {- 1}{2 - z}} = - {\frac {1}{2}} \left({\frac {1}{1 - {\frac {z}{2}}}}\right) = - {\frac {1}{2}} \sum_ {n = 0} ^ {\infty} \left({\frac {z}{2}}\right) ^ {n}\tag{6.2.8}
$$

by noting that $\textstyle \sum _ { n = 0 } ^ { \infty } ( z / 2 ) ^ { n } \ = \ 1 / ( 1 - z / 2 )$ is the sum of a geometric progression with common ratio $z / 2 .$ . This expansion is valid when $| z / 2 | < 1$ , i.e. when $| z | < 2$ 

We can also write 

$$
{\frac {1}{z - 2}} = {\frac {1}{z}} {\frac {1}{\left(1 - {\frac {2}{z}}\right)}} = {\frac {1}{z}} \sum_ {n = 0} ^ {\infty} \left({\frac {z}{2}}\right) ^ {- n} = \sum_ {n = 1} ^ {\infty} {\frac {2 ^ {n - 1}}{z ^ {n}}}\tag{6.2.9}
$$

by recognising the middle term as the sum of a geometric progression with common ratio $( z / 2 ) ^ { - 1 }$ . This converges when $| ( 2 / z ) ^ { - 1 } | < 1$ , i.e. when $| z | > 2$ 

Using (6.2.6) and (6.2.8) we see that we can expand 

$$
f (z) = - \sum_ {n = 0} ^ {\infty} z ^ {n} + \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{2}\right) ^ {n} = \sum_ {n = 0} ^ {\infty} \left(- 1 + \frac {1}{2 ^ {n + 1}}\right) z ^ {n}
$$

and this is valid on the annulus $\{ z \in \mathbb { C } \mid 0 \leq | z | < 1 \}$ 

Using (6.2.7) and (6.2.8) we can expand 

$$
\begin{array}{r c l} f (z) & = & \sum_ {n = 1} ^ {\infty} \frac {1}{z ^ {n}} + \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{2}\right) ^ {n} \\ & = & \dots + \frac {1}{z ^ {n}} + \dots + \frac {1}{z} + \frac {1}{2} + \frac {z}{2 ^ {2}} + \dots + \frac {z ^ {n}}{2 ^ {n + 1}} + \dots \end{array}
$$

and this is valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z | < 2 \}$ 

Using (6.2.7) and (6.2.9) we can expand 

$$
\begin{array}{r c l} {f (z)} & = & {\sum_ {n = 1} ^ {\infty} \frac {1}{z ^ {n}} - \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n - 1}}{z ^ {n}}} \\ & = & {\sum_ {n = 1} ^ {\infty} \frac {1 - 2 ^ {n - 1}}{z ^ {n}}} \end{array}
$$

and this is valid on the annulus $\{ z \in \mathbb { C } \mid 2 < | z | < \infty \}$ 

In the above examples we have expanded functions as Laurent series on annuli centred at the origin. If we want to expand a function $f ( z )$ as a Laurent series on an annulus centred at z<sub>0</sub> then it is often convenient to first change co-ordinates to $w = z - z _ { 0 }$ , calculate the Laurent series in terms of w, and then change co-ordinates back to z 

## Example. Let

$$
f (z) = \frac {e ^ {z}}{(z - 1) ^ {2}}.
$$

We will expand $f$ as a Laurent series on the annulus $\left\{ z \in \mathbb { C } \mid 0 < | z - 1 | < \infty \right\}$ 

We first change co-ordinates and let $w = z - 1$ . Then $z = 1 + w$ and we are interested in expanding 

$$
\frac {e ^ {1 + w}}{w ^ {2}}.
$$

Now $\begin{array} { r } { e ^ { 1 + w } = e e ^ { w } = e \sum _ { n = 0 } ^ { \infty } w ^ { n } / n ! } \end{array}$ . Hence 

$$
{\frac {e ^ {1 + w}}{w ^ {2}}} = {\frac {e}{w ^ {2}}} \sum_ {n = 0} ^ {\infty} {\frac {w ^ {n}}{n !}} = {\frac {e}{w ^ {2}}} + {\frac {e}{w}} + {\frac {e}{2 !}} + {\frac {e}{3 !}} w + {\frac {e}{4 !}} w ^ {2} + \dots + {\frac {e}{n !}} w ^ {n - 2} + \dots ,
$$

and this is valid provided that w $\neq 0$ . Changing co-ordinates back to z we obtain 

$$
f (z) = \frac {e}{(z - 1) ^ {2}} + \frac {e}{z - 1} + \frac {e}{2 !} + \frac {e}{3 !} (z - 1) + \frac {e}{4 !} (z - 1) ^ {2} + \dots + \frac {e}{n !} (z - 1) ^ {n - 2} + \dots ,
$$

valid for $z \neq 1$ , i.e. on $\{ z \in \mathbb { C } \mid 0 < | z - 1 | \}$ 

## 6.3 Singularities

Definition. A singularity of a function $f ( z )$ is a point $z _ { \mathrm { 0 } }$ at which $f ( z )$ is not diferentiable. 

Remark. Here is a common way for a singularity to occur: if f is not defined at $z _ { \mathrm { 0 } }$ then it cannot be diferentiable at $z _ { \mathrm { 0 } }$ 

Example. If $f ( z ) = 1 / z$ then $f$ is not defined at the origin (we are not allowed to divide by 0). Hence f has a singularity at $z = 0$ 

Suppose that f has a singularity at $z _ { \mathrm { 0 } }$ . 

Definition. If there exists a punctured disc $0 < | z - z _ { 0 } | < R$ such that f is diferentiable on this punctured disc then we say that $z _ { \mathrm { 0 } }$ is an isolated singularity of f. 

Example. In the above example, 0 is an isolated singularity of $f ( z ) = 1 / z .$ 

In this course we will only be interested in isolated singularities. Suppose that f has an isolated singularity at $z _ { \mathrm { 0 } }$ . Then f is holomorphic on an annulus of the form $\{ z \in \mathbb { C } \mid 0 <$ $| z - z _ { 0 } | < R \}$ . We expand f as a Laurent series around $z _ { \mathrm { 0 } }$ on this annulus to obtain 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 1} ^ {\infty} b _ {n} (z - z _ {0}) ^ {- n},
$$

and this is valid for $0 < | z - z _ { 0 } | < R$ . Consider the principal part of the Laurent series 

$$
\sum_ {n = 1} ^ {\infty} b _ {n} (z - z _ {0}) ^ {- n}.\tag{6.3.1}
$$

There are three possibilities: the principal part of f may have 

(i) no terms, 

(ii) a finite number of terms, 

(iii) an infinite number of terms. 

## 6.3.1 Removable singularities

Suppose that f has an isolated singularity at $z _ { \mathrm { 0 } }$ and that the principal part of the Laurent series (6.3.1) has no terms in it. In this case, for $0 < | z - z _ { 0 } | < R$ we have that 

$$
f (z) = a _ {0} + a _ {1} (z - z _ {0}) + \dots + a _ {n} (z - z _ {0}) ^ {n} + \dots .
$$

The radius of convergence of this power series is at least $R ,$ and so $f ( z )$ extends to a function that is diferentiable at $z _ { \mathrm { 0 } }$ 

Example. Let 

$$
f (z) = \frac {\sin z}{z}, z \neq 0.
$$

Then $f$ has an isolated singularity at 0 as $f ( z )$ is not defined at $z = 0$ . However, we know that 

$$
{\frac {\sin z}{z}} = 1 - {\frac {z ^ {2}}{3 !}} + {\frac {z ^ {4}}{5 !}} - \dots
$$

for $z \neq 0 .$ . Define $f ( 0 ) = 1$ . Then $f ( z )$ is diferentiable for all $z \in \mathbb { C }$ . Hence f has a removable singularity at $z = 0$ 

## §<sup>6.3.2</sup> <sup>Poles</sup>

Suppose that $f$ has an isolated singularity at $z _ { \mathrm { 0 } }$ and that the principal part of the Laurent series (6.3.1) has finitely many terms in it. In this case, for $0 < | z - z _ { 0 } | < R$ we can write 

$$
f (z) = \frac {b _ {m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {b _ {1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

where $b _ { m } \neq 0$ . In this case, we say that $f$ has a pole of order m at $z _ { \mathrm { 0 } }$ . A pole of order 1 is called a simple pole. 

Example. Let 

$$
f (z) = \frac {\sin z}{z ^ {4}}, z \neq 0.
$$

Then f has an isolated singularity at $z = 0$ . We can write 

$$
{\frac {\sin z}{z ^ {4}}} = {\frac {1}{z ^ {3}}} - {\frac {1}{3 !}} {\frac {1}{z}} + {\frac {1}{5 !}} z - {\frac {1}{7 !}} z ^ {3} + \dots .
$$

Hence f has a pole of order $3$ at $z = 0$ 

We will often consider functions $f : D \to \mathbb { C }$ defined on a domain D that are diferentiable except at finitely many points in D and f has either removable singularities or poles at these points. 

Definition. Let D be a domain. A function $f : D  \mathbb { C }$ is said to be meromorphic if $f$ is diferentiable on D except at finitely many points, and these points are either removable singularities or poles. 

## 6.3.3 Isolated essential singularities

Suppose that f has an isolated singularity at $z _ { \mathrm { 0 } }$ and that the principal part of the Laurent series (6.3.1) has infinitely many terms in it. In this case we say that f has an isolated essential singularity. 

Isolated essential singularities are dificult to deal with and we will not consider them in this course. 

Example. Let $f ( z ) = \sin 1 / z , z \neq 0$ . Then f has a singularity at $z = 0$ and 

$$
\sin \left(\frac {1}{z}\right) = \frac {1}{z} - \frac {1}{3 ! z ^ {3}} + \frac {1}{5 ! z ^ {5}} - \dots .
$$

Hence $f$ has an isolated essential singularity at $z = 0$ 

## Exercises for Part 6

## Exercise 6.1

Find the Laurent expansions of the following around $z = 0$ 

(i) $( z - 3 ) ^ { - 1 }$ , valid for $3 < | z | < \infty ;$ 

(ii) $1 / ( z ( 1 - z ) )$ , valid for $0 < | z | < 1$ ; 

(iii) $z ^ { 3 } e ^ { 1 / z }$ , valid for $0 < | z | < \infty ;$ 

(iv) $\cos ( 1 / z )$ , valid for $0 < | z | < \infty$ 

## Exercise 6.2

Find Laurent expansions for the function 

$$
f (z) = \frac {1}{z + 1} + \frac {1}{z - 3}.
$$

valid on the annuli 

$$
\text {(i)} 0 \leq | z | <   1, \text {(ii)} 1 <   | z | <   3, \text {(iii)} 3 <   | z | <   \infty .
$$

Exercise 6.3 

(i) Find a Laurent series expansion for 

$$
f (z) = \frac {1}{z ^ {2} (z - 1)}
$$

valid for $0 < | z | < 1$ 

(ii) Find a Laurent series expansion for 

$$
f (z) = \frac {1}{z ^ {2} (z - 1)}
$$

valid for $0 < | z - 1 | < 1$ 

(Hint: introduce $w = z - 1$ and recall that $\textstyle 1 / ( 1 - w ) ^ { 2 } = \sum _ { n = 1 } ^ { \infty } n w ^ { n - 1 }$ , provided that $| w | < 1 . )$ 

Exercise 6.4 

Let $f ( z ) = ( z - 1 ) ^ { - 2 }$ . Find Laurent series for f valid on the following annuli: 

(i) $\left\{ z \in \mathbb { C } \mid 0 < | z - 1 | < \infty \right\}$ 7 

(ii) $\{ z \in \mathbb { C } \mid 0 \leq | z | < 1 \}$ 

(iii) $\{ z \in \mathbb { C } \mid 1 < | z | < \infty \}$ 

## Exercise 6.5

Find the poles and their orders of the functions 

$$
\mathrm{(i)} \frac {1}{z ^ {2} + 1}, \mathrm{(ii)} \frac {1}{z ^ {4} + 1 6}, \mathrm{(iii)} \frac {1}{z ^ {4} + 2 z ^ {2} + 1}, \mathrm{(iv)} \frac {1}{z ^ {2} + z - 1}.
$$

## Exercise 6.6

Describe the type of singularity at 0 of each of the following functions: 

$$
\mathrm{(i)} \sin (1 / z), \mathrm{(ii)} z ^ {- 3} \sin^ {2} z, \mathrm{(iii)} \frac {\cos z - 1}{z ^ {2}}.
$$

## Exercise 6.7

Let D be a domain and let $z _ { 0 } \in D$ . Suppose that f is holomorphic on $D \setminus \{ z _ { 0 } \}$ and is bounded on $D \backslash \{ z _ { 0 } \}$ (that is, there exists $M > 0$ such that $| f ( z ) | \leq M$ for all $z \in D \backslash \{ z _ { 0 } \} )$ ). Show that f has a removable singularity at $z _ { \mathrm { 0 } }$ . 

## 7. Cauchy’s Residue Theorem

## 7.1 Introduction

One of the more remarkable applications of integration in the complex plane in general, and Cauchy’s Theorem in particular, is that it gives a method for calculating real integrals that, up until now, would have been dificult or even impossible (assuming that you only had the tools of 1st year calculus or A-level mathematics to hand). As another application: you may remember from Real Analysis or Sequences and Series that you studied whether an infinite series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n }$ converged or not. However, in only very few examples were you Pable to say what the limit actually is! Using complex analysis, it becomes very easy to evaluate infinite series such as $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 4 } = \pi ^ { 4 } / 9 0$ 

## 7.2 Zeros and poles of holomorphic functions

Recall that a function f has a singularity at $z _ { \mathrm { 0 } }$ if f is not diferentiable at $z _ { \mathrm { 0 } }$ . We will only consider the case when f has poles as singularities. In the examples we have seen so far $f ( z )$ has a pole at $z _ { \mathrm { 0 } }$ because we have been able to write $f ( z ) = p ( z ) / q ( z )$ and $q ( z _ { 0 } ) = 0$ (so that $f$ is not even defined at $z _ { \mathrm { 0 } } )$ . Thus it makes sense to first study zeros of functions. 

Definition. A function f defined on a domain D has a zero at $z _ { 0 } \in D { \mathrm { ~ i f ~ } } f ( z _ { 0 } ) = 0$ 

We will only be interested in isolated zeros. Intuitively, a function f has an isolated zero at $z _ { \mathrm { 0 } }$ if there are no other zeros nearby. More formally, we have the following definition. 

Definition. A function f defined on a domain D has an isolated zero at $z _ { \mathrm { 0 } }$ if $f ( z _ { 0 } ) = 0$ and there exists $\varepsilon > 0$ such that $f ( z ) \neq 0$ for all z such that $0 < | z - z _ { 0 } | < \varepsilon$ 

Let $f : D \to \mathbb { C }$ be holomorphic and suppose that $f$ has an isolated zero at $z _ { \mathrm { 0 } }$ . By Taylor’s Theorem (Theorem 5.2.1), we can expand f as a Taylor series in some neighbourhood around $z _ { \mathrm { 0 } }$ . That is we can wrote 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}\tag{7.2.1}
$$

for all z in some disc that contains $z _ { \mathrm { 0 } }$ 

Definition. We say that $f$ has a zero of order m at $z _ { \mathrm { 0 } }$ if $a _ { 0 } = a _ { 1 } = \cdot \cdot \cdot = a _ { m - 1 } = 0$ but $a _ { m } \neq 0$ . We say that $z _ { \mathrm { 0 } }$ is a simple zero if it is a zero of order 1. 

Example. (i) Let $f ( z ) = z ^ { 2 }$ . Then f has a zero of order 2 at 0. 

(ii) Let $f ( z ) = z ( z + 2 i ) ^ { 3 }$ . Then f has a zero of order 1 at 0 and a zero of order $3 \mathrm { a t } - 2 i$ 

(iii) Let $f ( z ) = z ^ { 2 } + 4$ . Then, noting that $z ^ { 2 } + 4 = ( z - 2 i ) ( z + 2 i )$ , we see that f has simple zeros at 2i. 

Remark. The coeficients $a _ { n }$ in the Taylor expansion are given by $a _ { n } = f ^ { ( n ) } ( z _ { 0 } ) / n !$ . Thus f has a zero of order m at z if and only if $f ^ { ( k ) } ( z _ { 0 } ) = 0$ for $0 \leq k \leq m - 1$ but $f ^ { ( m ) } ( z _ { 0 } ) \neq 0$ In partiocular, if $f ( z _ { 0 } ) = 0$ but $f ^ { \prime } ( z _ { 0 } ) \neq 0$ then $z _ { \mathrm { 0 } }$ is a simple zero. 

Example. $\mathrm { ( i ) }$ Let $f ( z ) = \sin { z } .$ . Then $f ( z )$ has zeros at kπ, $k \in \mathbb { Z }$ . Note that $f ^ { \prime } ( k \pi ) =$ cos $k \pi = ( - 1 ) ^ { k } \neq 0$ . Hence all the zeros are simple zeros. 

(ii) Let $f ( z ) = 1 - \cos z $ . Then $f ( z )$ has zeros at 2kπ, $k \in \mathbb { Z }$ . Now $f ^ { \prime } ( z ) =$ sin z and $f ^ { \prime } ( 2 k \pi ) = 0$ , but $f ^ { \prime \prime } ( 2 k \pi ) = \cos 2 k \pi = 1 \neq 0$ . Hence all the zeros have order 2. 

## Lemma 7.2.1

Suppose that the holomorphic function f has a zero of order m at $z _ { \mathrm { 0 } }$ . Then, on some disc centred at $z _ { \mathrm { 0 } }$ , we can write 

$$
f (z) = (z - z _ {0}) ^ {m} g (z)
$$

where g is a holomorphic function on an open disc centred on $z _ { \mathrm { 0 } }$ and $g ( z _ { 0 } ) \neq 0$ 

Proof. By (7.2.1) we can write 

$$
f (z) = a _ {m} \left(z - z _ {0}\right) ^ {m} + a _ {m + 1} \left(z - z _ {0}\right) ^ {m + 1} + \dots = \left(z - z _ {0}\right) ^ {m} \sum_ {n = 0} ^ {\infty} a _ {n + m} \left(z - z _ {0}\right) ^ {n}
$$

where $a _ { m } \neq 0$ . Take $\begin{array} { r } { g ( z ) = \sum _ { n = 0 } ^ { \infty } a _ { n + m } ( z - z _ { 0 } ) ^ { n } } \end{array}$ . Then g is holomorphic on an open disc centred on $z _ { \mathrm { 0 } }$ and $g ( z _ { 0 } ) = a _ { m } \neq 0$ ✷ 

We can now link poles of a function $f ( z ) = p ( z ) / q ( z )$ with zeros of the function $q .$ 

## Lemma 7.2.2

Suppose that $f ( z ) = p ( z ) / q ( z )$ where 

(i) p is holomorphic and $p ( z _ { 0 } ) \neq 0$ 

(ii) q is holomorphic and q has a zero of order m at $z _ { \mathrm { 0 } }$ . 

Then f has a pole of order m at $z _ { \mathrm { 0 } }$ . 

Proof. By Lemma 7.2.1, we can write $q ( z ) = ( z - z _ { 0 } ) ^ { m } r ( z )$ where r is holomorphic and $r ( z _ { 0 } ) \neq 0$ . Define $g ( z ) = p ( z ) / r ( z )$ . Then $g ( z )$ is holomorphic at $z _ { \mathrm { 0 } }$ , and so we can expand it as a Taylor series at z<sub>0</sub> as 

$$
g (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

and this expression is valid in some disc $| z - z _ { 0 } | < R$ , for some $R > 0$ . Then 

$$
\begin{array}{r c l} f (z) & = & \frac {p (z)}{q (z)} \\ & = & \frac {p (z)}{(z - z _ {0}) ^ {m} r (z)} \\ & = & \frac {g (z)}{(z - z _ {0}) ^ {m}} \\ & = & \frac {1}{(z - z _ {0}) ^ {m}} \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} \\ & = & \frac {a _ {0}}{(z - z _ {0}) ^ {m}} + \frac {a _ {1}}{(z - z _ {0}) ^ {m - 1}} + \frac {a _ {2}}{(z - z _ {0}) ^ {m - 2}} + \dots . \end{array}
$$

However, $a _ { 0 } = g ( z _ { 0 } ) = p ( z _ { 0 } ) / r ( z _ { 0 } ) \neq 0$ , as $p ( z _ { 0 } ) \neq 0$ . Hence f has a pole of order m at $z _ { \mathrm { 0 } }$ ✷ 

Example. (i) Let 

$$
f (z) = \frac {\sin z}{(z - 3) ^ {2}}.
$$

Then $f$ has a pole of order 2 at $z = 3$ . This is because sin $z \neq 0$ when $z = 3$ and $( z - 3 ) ^ { 2 }$ has a zero of order 2 at $z = 3$ 

(ii) Let 

$$
f (z) = \frac {z + 3}{\sin z}.
$$

Then $f$ has a simple pole at kπ for each $k \in  { \mathbb { Z } }$ . This is because sin z has a simple zero at $z = k \pi$ for each $k \in \mathbb { Z }$ but $z + 3 \neq 0$ when $z = k \pi$ 

## 7.3 Residues and Cauchy’s Residue Theorem

We begin with the following important definition. 

Definition. Suppose that $f$ is holomorphic on a domain D except for an isolated singularity at $z _ { 0 } \in D$ . Suppose that on $\{ z \in \mathbb { C } \mid 0 < | z - z _ { 0 } | < R \} \subset D ,$ f has Laurent expansion 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 1} ^ {\infty} b _ {n} (z - z _ {0}) ^ {- n}.
$$

The residue of f at $z _ { \mathrm { 0 } }$ is defined to be 

$$
\operatorname{Res} (f, z _ {0}) = b _ {1}.
$$

That is, the residue of $f$ at the isolated singularity $z _ { \mathrm { 0 } }$ is the coeficient of $( z - z _ { 0 } ) ^ { - 1 }$ in the Laurent expansion. 

Let $0 < r < R$ . By Laurent’s Theorem (Theorem 6.2.1) we have the alternative expression 

$$
\mathrm{Res} (f, z _ {0}) = \frac {1}{2 \pi i} \int_ {C _ {r}} f (z) d z
$$

where $C _ { r } ( t ) = z _ { 0 } + r e ^ { i t } , 0 \leq t \leq 2 \pi$ is a circular anticlockwise path around $z _ { \mathrm { 0 } }$ in the annulus of convergence. This shows that residues are related to integration. 

Cauchy’s Residue Theorem relies on using Cauchy’s Theorem in just the right way. In particular, we have to be careful about the paths that we integrate over. We make the following definition. 

Definition. A closed contour $\gamma$ is said to be a simple closed loop if, for every point z not on γ, the winding number is either $w ( \gamma , z ) = 0 \mathrm { o r } w ( \gamma , z ) = 1 . \mathrm { I f } w ( \gamma , z ) = 1 $ then we say that z is inside γ. 

Thus a simple closed loop is a loop that goes round anticlockwise in a loop once, and without intersecting itself; see Figure 7.3.1. In practice, we will look at simple closed loops that are made up of line segments and arcs of circles. 

We can now state the main result of this section. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/7ed8c3f6c12419a546b6234132d062b17b08b3f72352ce52bbfa9078adc5653a.jpg)



Figure 7.3.1: Here $\gamma _ { 1 }$ is a simple closed loop. The closed loops $\gamma _ { 2 }$ and $\gamma _ { 3 }$ are not simple because there are points where the winding number is 1.


## Theorem 7.3.1 (Cauchy’s Residue Theorem)

Let D be a domain containing a simple closed loop γ and the points inside γ. Suppose that f is meromorphic on D with finitely many poles at $z _ { 1 } , z _ { 2 } , \ldots , z _ { n }$ inside $\gamma .$ . Then 

$$
\int_ {\gamma} f (z) d z = 2 \pi i \sum_ {j = 1} ^ {n} \operatorname{Res} (f, z _ {j}).
$$

Remark. A word of warning: you will have noticed that many expressions in complex analysis have a factor of 2πi in them. A very common mistake is to either miss a 2πi out, or put one in by mistake. 

We shall defer the proof of Cauchy’s Residue Theorem until later. 

## 7.4 Calculating residues

In order to use Cauchy’s Residue Theorem we need to be able to easily calculate residues. In some cases, ad hoc manipulations have to be used to calculate the Laurent series, but there are many cases where one can calculate them more systematically. 

First recall that if f(z) has Laurent series 

$$
f (z) = \frac {b _ {m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {b _ {1}}{(z - z _ {0})} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

with $b _ { m } \neq 0$ then we say that f has a pole of order m at $z _ { \mathrm { 0 } }$ . We say that a pole of order 1 is a simple pole. 

Remark. If we can write $f ( z ) = p ( z ) / q ( z )$ where p and q are diferentiable and $p ( z ) \neq 0$ when $q ( z ) = 0$ then the poles of $f$ occur at the zeros of $q .$ . Moreover $f$ has a pole of order m at z<sub>0</sub> if q has a zero of order m at $z _ { \mathrm { 0 } }$ 

It is easy to calculate the residue at a simple pole. 

Lemma 7.4.1 

(i) If f has a simple pole at $z _ { \mathrm { 0 } }$ then 

$$
\mathrm{Res} (f, z _ {0}) = \lim _ {z \to z _ {0}} (z - z _ {0}) f (z).
$$

(ii) $I f f ( z ) = p ( z ) / q ( z )$ where $p , q$ are diferentiable, $p ( z _ { 0 } ) \neq 0 , q ( z _ { 0 } ) = 0$ but $q ^ { \prime } ( z _ { 0 } ) \neq 0$ then 

$$
\operatorname{Res} (f, z _ {0}) = \frac {p (z _ {0})}{q ^ {\prime} (z _ {0})}.
$$

Proof. (i) If $f$ has a simple pole at $z _ { \mathrm { 0 } }$ then it has a Laurent series 

$$
f (z) = \frac {b _ {1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

valid on some punctured disc $0 < | z - z _ { 0 } | < R$ . Hence 

$$
(z - z _ {0}) f (z) = b _ {1} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n + 1}
$$

so that li $\mathrm { n } _ { z  z _ { 0 } } ( z - z _ { 0 } ) f ( z ) = b _ { 1 }$ 

(ii) The hypotheses imply that $f$ has a simple pole at $z _ { \mathrm { 0 } }$ . By part (i) and the fact that $q ( z _ { 0 } ) = 0$ , the residue is 

$$
\lim _ {z \to z _ {0}} \frac {(z - z _ {0}) p (z)}{q (z)} = \lim _ {z \to z _ {0}} \frac {p (z)}{\left(\frac {q (z) - q (z _ {0})}{z - z _ {0}}\right)} = \frac {p (z _ {0})}{q ^ {\prime} (z _ {0})}.
$$

Example. For example, let 

$$
f (z) = \frac {\cos \pi z}{(1 - z ^ {3})}.
$$

This has a simple pole at $z = 1$ and satisfies the hypothesis of Lemma 7.4.1. Hence 

$$
\mathrm{Res} (f, 1) = \frac {\cos \pi}{(- 3) \times 1 ^ {2}} = \frac {1}{3}.
$$

We can generalise Lemma 7.4.1 to poles of order $m$ . 

## Lemma 7.4.2

Suppose that f has a pole of order m at $z _ { \mathrm { 0 } }$ . Then 

$$
\operatorname{Res} (f, z _ {0}) = \lim _ {z \rightarrow z _ {0}} \left(\frac {1}{(m - 1) !} \frac {d ^ {m - 1}}{d z ^ {m - 1}} \left((z - z _ {0}) ^ {m} f (z)\right)\right).
$$

Proof. If f has a pole of order m at $z _ { \mathrm { 0 } }$ then it has a Laurent series 

$$
f (z) = \frac {b _ {m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {b _ {1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}
$$

valid for $0 < | z - z _ { 0 } | < R$ , for some $R > 0$ . Hence 

$$
(z - z _ {0}) ^ {m} f (z) = b _ {m} + (z - z _ {0}) b _ {m - 1} + \dots + (z - z _ {0}) ^ {m - 1} b _ {1} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {m + n}.
$$

Diferentiating this $m - 1$ times $\mathrm { g i }$ ves 

$$
\frac {d ^ {m - 1}}{d z ^ {m - 1}} (z - z _ {0}) ^ {m} f (z) = (m - 1)! b _ {1} + \sum_ {n = 0} ^ {\infty} \frac {(m + n) !}{(n + 1) !} a _ {n} (z - z _ {0}) ^ {n + 1}.
$$

Dividing by $( m - 1 ) !$ and letting $z  z _ { 0 }$ gives the result. 

Example. Let 

$$
f (z) = \left(\frac {z + 1}{z - 1}\right) ^ {3}.
$$

This has a pole of order 3 at $z = 1$ . To calculate the residue we note that $( z - 1 ) ^ { 3 } f ( z )$ = $( z + 1 ) ^ { 3 }$ . Hence 

$$
\frac {1}{2 !} \frac {d ^ {2}}{d z ^ {2}} \left((z - 1) ^ {3} f (z)\right) = \frac {6}{2 !} (z + 1) \rightarrow \frac {6}{2 !} \times 2 = 6
$$

as $z  1$ . Hence $\operatorname { R e s } ( f , 1 ) = 6 .$ 

Let us check this by calculating the Laurent series. First let us change variables by writing $w = z - 1$ . Then $z = w + 1$ and we can write 

$$
\begin{array}{r c l} \left(\frac {z + 1}{z - 1}\right) ^ {3} & = & \frac {(w + 2) ^ {3}}{w ^ {3}} \\ & = & \frac {w ^ {3} + 6 w ^ {2} + 1 2 w + 8}{w ^ {3}} \\ & = & \frac {8}{w ^ {3}} + \frac {1 2}{w ^ {2}} + \frac {6}{w} + 1 \\ & = & \frac {8}{(z - 1) ^ {3}} + \frac {1 2}{(z - 1) ^ {2}} + \frac {6}{(z - 1)} + 1. \end{array}
$$

Hence $f$ has a pole of order 3 at $z = 1$ and we can read of $\operatorname { R e s } ( f , 1 ) = 6$ as the coeficient of $1 / ( z - 1 )$ . 

In other cases, one has to manipulate the formula for f to calculate the residue. 

Example. Let 

$$
f (z) = \frac {1}{z ^ {2} \sin z}.
$$

This has singularities whenever the denominator is zero. Hence the singularities are at $z = 0 , k \pi$ . We will use Laurent series to calculate the residue at $z = 0$ 

Recalling the power series for sin z we can write 

$$
\begin{array}{r c l} f (z) & = & \frac {1}{z ^ {2} \sin z} \\ & = & \frac {1}{z ^ {2} \left(z - \frac {z ^ {3}}{6} + \cdots\right)} \\ & = & \frac {1}{z ^ {3}} \left(1 - \frac {z ^ {2}}{6} + \dots\right) ^ {- 1} \\ & = & \frac {1}{z ^ {3}} \left(1 + \frac {z ^ {2}}{6} + \dots\right) \\ & = & \frac {1}{z ^ {3}} + \frac {1}{6 z} + \dots \end{array}
$$

where we have omitted higher order terms. (Note that when doing computations such as these, one can usually ignore terms that will not contribute to the coeficient of $1 / z . )$ Hence $\operatorname { R e s } ( f , 0 ) = 1 / 6$ 

For the poles at kπ, $k \neq 0 .$ we could change variables to $w = z - k \pi$ and calculate the Laurent series. Alternatively, we can use Lemma 7.4.1(ii). First note that we can write 

$$
f (z) = \frac {p (z)}{q (z)}
$$

where $p ( z ) = 1$ and $q ( z ) ~ = ~ z ^ { 2 }$ sin z. Now, for $k \neq 0$ , kπ is a simple zero of sin z (as sin $' k \pi = \cos k \pi \neq 0 )$ and so is a simple zero of $q ( z )$ . Hence 

$$
\mathrm{Res} (f, k \pi) = \frac {p (k \pi)}{q ^ {\prime} (k \pi)} = \frac {(- 1) ^ {k}}{(k \pi) ^ {2}}
$$

as $q ^ { \prime } ( z ) = 2 z \sin z + z ^ { 2 }$ cos z so that $q ^ { \prime } ( k \pi ) = ( k \pi ) ^ { 2 } \cos { k \pi } = ( - 1 ) ^ { k } ( k \pi ) ^ { 2 }$ 

## §<sup>7.5</sup> <sup>Applications</sup>

## 7.5.1 Easy examples

We shall evaluate some simple integrals around the circular contours $C _ { 2 } ( t ) = 2 e ^ { i t } , 0 \leq t \leq$ 2π and $C _ { 4 } ( t ) = 4 e ^ { i t } , 0 \leq t \leq 2 \pi$ . Thus $C _ { 2 }$ is the circle of radius 2 centred at 0 described anticlockwise, and $C _ { 4 }$ is the circle of radius 4 centred at 0 described anticlockwise. Hence both $C _ { 2 }$ and $C _ { 4 }$ are simple closed loops. 

Consider the function 

$$
f (z) = \frac {3}{z - 1}
$$

Then $f$ has a pole at $z = 1$ and no other poles. We can read of from the definition of $f$ that $\operatorname { R e s } ( f , 1 ) = 3$ . As the pole at $z = 1$ lies inside $C _ { 2 }$ , by Cauchy’s Residue Theorem we have that 

$$
\int_ {C _ {2}} f d z = 2 \pi i \operatorname{Res} (f, 1) = 6 \pi i.
$$

Similarly, the pole at $z = 1$ lies inside $C _ { 4 }$ , hence 

$$
\int_ {C _ {4}} f d z = 2 \pi i \operatorname{Res} (f, 1) = 6 \pi i.
$$

See Figure 7.5.1. 

Now consider the function 

$$
f (z) = \frac {1}{z ^ {2} + (i - 3) z - 3 i}.
$$

Then $f$ has a pole when the denominator has a zero. To find the poles we first factorise the denominator 

$$
z ^ {2} + (i - 3) z - 3 i = (z - 3) (z + i)
$$

(to do this we could either use the quadratic formula or inspired guesswork). Thus $f$ has simple poles $z = 3$ and $z = - i$ . Using Lemma 7.4.1 we can calculate that 

$$
\operatorname{Res} (f, - i) = \frac {- 1}{3 + i}, \operatorname{Res} (f, 3) = \frac {1}{3 + i}.
$$

See Figure 7.5.2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/2b219943b08a389b394f83f9704459e9b2d4f057f516669058d110aa0072163a.jpg)



Figure 7.5.1: The function $f ( z ) = 3 / ( z - 1 )$ has a pole at $z = 1$ which lies inside both $C _ { 2 }$ and $C _ { 4 }$


Now consider $\textstyle \int _ { C _ { 2 } } f d z$ . The pole $z = - i$ is inside $C _ { 2 }$ but the pole $z = 3$ is outside. Hence 

$$
\begin{array}{r c l} \int_ {C _ {2}} f d z & = & 2 \pi i \operatorname{Res} (f, - i) = 2 \pi i \left(\frac {- 1}{3 + i}\right) = \frac {- 2 \pi i (3 - i)}{1 0} \\ & = & \frac {- 2 \pi - 6 \pi i}{1 0} = \frac {- \pi}{5} (1 + 3 i). \end{array}
$$

Now consider $\textstyle \int _ { C _ { 4 } } f d z$ . In this case, both the poles at $z = - i$ and $z = 3$ lie inside $C _ { 4 }$ Hence 

$$
\int_ {C _ {4}} f d z = 2 \pi i (\operatorname{Res} (f, - i) + \operatorname{Res} (f, 3)) = 2 \pi i \left(\frac {- 1}{3 + i} + \frac {1}{3 + i}\right) = 0.
$$

## 7.5.2 Infinite real integrals

In this section we shall show how to use Cauchy’s Residue Theorem to calculate some infinite real integrals, i.e. integrals of the form 

$$
\int_ {- \infty} ^ {\infty} f (x) d x\tag{7.5.1}
$$

where $f$ is a real-valued function defined on the real line. 

First we need to make precise what (7.5.1) means. Formally, we say that $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists if 

$$
\lim _ {A, B \to \infty} \int_ {- A} ^ {B} f (x) d x\tag{7.5.2}
$$

converges, where the limits can be taken in either order. We then define $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx to be equal to this limit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/4e624a8f88df0b47c36ed0474c7a441897f39403125bdd3f24d766122daaf7f8.jpg)



Figure 7.5.2: The function $f ( z ) = 1 / ( z ^ { 2 } + ( i - 3 ) z - 3 i )$ has simple poles at $z = - i$ and $z = 3$


If $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists then it is equal to its principal value, defined by 

$$
\mathcal {P} \int_ {- \infty} ^ {\infty} f (x) d x = \lim _ {R \to \infty} \int_ {- R} ^ {R} f (x) d x.\tag{7.5.3}
$$

However, there are many functions f for which the principal value of the integral (7.5.3) exists but (7.5.2) does not. For example, take $f ( x ) = x$ . Then 

$$
\int_ {- R} ^ {R} f (x) d x = \int_ {- R} ^ {R} x d x = \left. \frac {1}{2} x ^ {2} \right| _ {x = - R} ^ {R} = \frac {R ^ {2}}{2} - \frac {R ^ {2}}{2} = 0
$$

and so converges to 0 as $R \to \infty$ . Hence $\begin{array} { r } { \mathcal { P } \int _ { - \infty } ^ { \infty } x d x = 0 } \end{array}$ . However 

$$
\int_ {- A} ^ {B} f (x) d x = \int_ {- A} ^ {B} x d x = \left. \frac {1}{2} x ^ {2} \right| _ {x = - A} ^ {B} = \frac {B ^ {2}}{2} - \frac {A ^ {2}}{2}
$$

does not converge if we first let B tend to $\infty$ and then let A tend to $\infty$ . Hence $\int _ { - \infty } ^ { \infty }$ x dx does not exist. 

The following gives a criterion for (7.5.2) to converge. 

## Lemma 7.5.1

Suppose that $f : \mathbb { R } \to \mathbb { C }$ is a continuous function and there exist constants $K > 0 , C > 0$ and $r > 1$ such that $f o r \left| x \right| \geq K$ we have 

$$
| f (x) | \leq \frac {C}{| x | ^ {r}}.\tag{7.5.4}
$$

Then $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists and is equal to its principal value $\begin{array} { r } { \mathcal { P } \int _ { - \infty } ^ { \infty } f ( x ) d x . } \end{array}$ 

Instead of giving a general theorem, let us consider an example that will illustrate the method. We will show how to use Cauchy’s Residue Theorem to evaluate 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x\tag{7.5.5}
$$

(the fact that 1 and 4 are squares will make the calculations notationally easier, but this is not essential to the method). 

First note that the complex contour integral $\int _ { [ - R , R ] } f$ is equal to the real integral $\textstyle \int _ { - R } ^ { R } f ( x ) d x$ . To see this, first recall from (4.2.1) that $[ - R , R ]$ denotes the straight line Rpath from <sub>−</sub>R to R and that this has parametrisation $\gamma ( t ) = t , - R \leq t \leq R$ . Hence 

$$
\int_ {[ - R, R ]} f = \int_ {- R} ^ {R} f (\gamma (t)) \gamma^ {\prime} (t) d t = \int_ {- R} ^ {R} f (t) d t.
$$

Note that there exists a constant $C > 0$ such that 

$$
\left| \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} \right| \leq \frac {C}{x ^ {4}}.
$$

Hence, by Lemma 7.5.1, the infinite integral $\textstyle \int _ { - \infty } ^ { \infty } 1 / ( x ^ { 2 } + 1 ) ( x ^ { 2 } + 4 )$ dx exists and is equal to its principal value 

$$
\mathcal {P} \int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x = \lim _ {R \to \infty} \int_ {- R} ^ {R} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x.
$$

We will calculate the principal value of integral using Cauchy’s Residue Theorem. 

$$
f (z) = \frac {1}{(z ^ {2} + 1) (z ^ {2} + 4)}
$$

(note that we have introduced a complex variable). Let $[ - R , R ]$ denote the path along the real axis that starts at R and ends at $R .$ This has parametrisation $t , - R \leq t \leq R$ . Note that we can equate the real integral (7.5.5) with the complex integral as follows: 

$$
\int_ {- R} ^ {R} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x = \int_ {[ - R, R ]} f (z) d z.
$$

To use Cauchy’s Residue Theorem, we need a closed contour. Introduce a semi-circular path $S _ { R } ( t ) = R e ^ { i t } , 0 \leq t \leq \pi$ and the ‘D-shaped’ contour $\Gamma _ { R } = [ - R , R ] + S _ { R }$ (see Figure $7 . 5 . 3 )$ 

Now $\Gamma _ { R }$ is a simple closed loop. To use Cauchy’s Residue Theorem, we need to know the poles and residues of $f ( z )$ . Now 

$$
f (z) = \frac {1}{(z ^ {2} + 1) (z ^ {2} + 4)} = \frac {1}{(z - i) (z + i) (z - 2 i) (z + 2 i)}.
$$

Hence $f ( z )$ has simple poles at $z = + i , - i , + 2 i , - 2 i$ . If we take $R > 2$ then the poles at $z = i , 2 i$ lie inside $\Gamma _ { R }$ (note that the poles at $z = - i , - 2 i$ lie outside $\Gamma _ { R } )$ . Now by Lemma 7.4.1, 

$$
\begin{array}{r c l} \operatorname{Res} (f, i) & = & \lim _ {z \to i} (z - i) f (z) \\ & = & \lim _ {z \to i} \frac {1}{(z + i) (z - 2 i) (z + 2 i)} \\ & = & \frac {1}{6 i} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/9901ed7204d65410504ceaab704957b4886acfb826d3f4cc5defce1fd688fdd6.jpg)



Figure 7.5.3: The ‘D-shaped’ contour $\Gamma _ { R } .$ It starts $\operatorname { a t } - R ,$ , travels along the real axis to R, and then anticlockwise along the semicircle $S _ { R }$ with centre 0 and radius $R .$


and 

$$
\begin{array}{r c l} \mathrm{Res} (f, 2 i) & = & \lim _ {z \to 2 i} (z - 2 i) f (z) \\ & = & \lim _ {z \to 2 i} \frac {1}{(z - i) (z + i) (z + 2 i)} \\ & = & \frac {- 1}{1 2 i}. \end{array}
$$

Hence by Cauchy’s Residue Theorem 

$$
\begin{array}{r c l} \int_ {[ - R, R ]} f (z), d z + \int_ {S _ {R}} f (z) d z & = & \int_ {\Gamma_ {R}} f (z) d z \\ & = & 2 \pi i (\operatorname{Res} (f, i) + \operatorname{Res} (f, 2 i)) \\ & = & 2 \pi i \left(\frac {1}{6 i} - \frac {1}{1 2 i}\right) = \frac {\pi}{6}. \end{array}
$$

If we can show that 

$$
\lim _ {R \to \infty} \int_ {S _ {R}} f (z) d z = 0\tag{7.5.6}
$$

then we will have that 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x = \lim _ {R \to \infty} \int_ {[ - R, R ]} f (z) d z = \frac {\pi}{6}.
$$

To complete the calculation, we show that (7.5.6) holds. We shall use the Estimation Lemma. Let z be a point on $S _ { R }$ . Note that $| z | = R .$ Hence 

$$
| (z ^ {2} + 1) (z ^ {2} + 4) | \geq (R ^ {2} - 1) (R ^ {2} - 4)
$$

so that 

$$
\left| \frac {1}{(z ^ {2} + 1) (z ^ {2} + 4)} \right| \leq \frac {1}{(R ^ {2} - 1) (R ^ {2} - 4)}.
$$

Hence, by the Estimation Lemma, 

$$
\begin{array}{r c l}\left| \int_ {S _ {R}} f (z) d z \right|&\leq&\frac {1}{(R ^ {2} - 1) (R ^ {2} - 4)} \operatorname{length} (S _ {R})\\&=&\frac {\pi R}{(R ^ {2} - 1) (R ^ {2} - 4)}\\&\rightarrow&0\end{array}
$$

as $R \to \infty ,$ , which is what we wanted to check. 

Remark. As a general method, to evaluate 

$$
\int_ {- R} ^ {R} f (x) d x
$$

one uses the following steps: 

(i) Check that $f ( x )$ satisfies the hypotheses of Lemma 7.5.1. 

(ii) Construct a ‘D-shaped’ contour $\Gamma _ { R }$ as in Figure 7.5.3. 

(iii) Find the poles and residues of $f ( z )$ that lie inside $\Gamma _ { R }$ when R is large. 

(iv) Use Cauchy’s Residue Theorem to write down $\int _ { \Gamma _ { R } } f ( z ) d z$ 

(v) Split this integral into an integral over $[ - R , R ]$ and an integral over $S _ { R }$ . Use the Estimation Lemma to conclude that the integral over $S _ { R }$ converges to 0 as $R \to \infty$ 

For a particular example, one may need to make small modifications to the above process, but the general method is normally as above. 

Remark. It is very easy to lose minus signs or factors of $2 \pi i$ when doing these computations. You should always check that your answer makes sense. For example, if I had missed out a factor of i in the above then I would have obtained an expression of the form 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} d x = \frac {i}{6}.
$$

This is obviously wrong: the left-hand side is a real number, whereas the (incorrect) righthand side is imaginary. Similarly, in this example the integrand on the left-hand side is a positive function, and so the integral must be positive; hence if the right-hand side is negative then there must be a mistake somewhere in the calculation. 

## 7.5.3 Trigonometric integrals

We can use Cauchy’s Residue Theorem to calculate integrals of the form 

$$
\int_ {0} ^ {2 \pi} Q (\cos t, \sin t) d t\tag{7.5.7}
$$

where $Q$ is some function. (Integrands such as $\cos ^ { 4 } t \sin ^ { 3 } t - 7$ sin $t ,$ or cos $t + \sin ^ { 2 } t ,$ etc, fall into this category.) 

The first step is to turn (7.5.7) into a complex integral. Set $z = e ^ { i t }$ . Then 

$$
\cos t = \frac {z + z ^ {- 1}}{2}, \sin t = \frac {z - z ^ {- 1}}{2 i}.
$$

Also $[ 0 , 2 \pi ]$ transforms into the unit circle $C _ { 1 } ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi$ . Finally, note that $d z = i e ^ { i t }$ dt so that 

$$
d t = \frac {d z}{i z}.
$$

Hence 

$$
\int_ {0} ^ {2 \pi} Q (\cos t, \sin t) d t = \int_ {C _ {1}} Q \left(\frac {z + z ^ {- 1}}{2}, \frac {z - z ^ {- 1}}{2 i}\right) \frac {d z}{i z}.
$$

Then in principle we can evaluate this integral by finding the poles of 

$$
Q \left(\frac {z + z ^ {- 1}}{2}, \frac {z - z ^ {- 1}}{2 i}\right) \frac {1}{i z}
$$

inside $C _ { 1 }$ , together with their associated residues, and then use Cauchy’s Residue Theorem. 

Instead of stating a general theorem, we shall compute some examples to illustrate the method. 

Example. We shall how to compute 

$$
\int_ {0} ^ {2 \pi} (\cos^ {3} t + \sin^ {2} t) d t.
$$

Let $z = e ^ { i t }$ so that $d t = d z / i z$ . Then 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} (\cos^ {3} t + \sin^ {2} t) d t} \\ & {= \int_ {C _ {1}} \left(\left(\frac {z + z ^ {- 1}}{2}\right) ^ {3} + \left(\frac {z - z ^ {- 1}}{2 i}\right) ^ {2}\right) \frac {d z}{i z}} \\ & {= \int_ {C _ {1}} \left(\frac {z ^ {3}}{8} + \frac {3 z}{8} + \frac {3 z ^ {- 1}}{8} + \frac {z ^ {- 3}}{8} - \frac {z ^ {2}}{4} + \frac {1}{2} - \frac {z ^ {- 2}}{4}\right) \frac {d z}{i z}} \\ & {= \int_ {C _ {1}} \frac {1}{i} \left(\frac {z ^ {2}}{8} + \frac {3}{8} + \frac {3 z ^ {- 2}}{8} + \frac {z ^ {- 4}}{8} - \frac {z}{4} + \frac {z ^ {- 1}}{2} - \frac {z ^ {- 3}}{4}\right) d z} \end{array}
$$

The integrand has a pole of order 4 at $z = 0$ with residue $1 / 2 i .$ , and no other poles. Hence 

$$
\int_ {0} ^ {2 \pi} \left(\cos^ {3} t + \sin^ {2} t\right) d t = 2 \pi i \frac {1}{2 i} = \pi .
$$

Example. We shall compute 

$$
\int_ {0} ^ {2 \pi} \cos t \sin t d t.
$$

Again, substituting $z = e ^ { i t }$ we have that 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} \cos t \sin t d t} \\ & {= \int_ {C _ {1}} \frac {1}{4 i} (z + z ^ {- 1}) (z - z ^ {- 1}) \frac {d z}{i z}} \\ & {= \int_ {C _ {1}} \frac {1}{4 i} (z ^ {2} - z ^ {- 2}) \frac {d z}{i z}} \\ & {= \int_ {C _ {1}} \left(\frac {- 1}{4}\right) \left(z - \frac {1}{z ^ {3}}\right) d z.} \end{array}
$$

The integrand has a pole of order $3$ at $z = 0$ with residue 0. There are no other poles. Hence 

$$
\int_ {0} ^ {2 \pi} \cos t \sin t d t = 0.
$$

Remark. The above illustrates a more general method. For example, one can also evaluate integrals of the form 

$$
\int_ {0} ^ {\pi} Q (\cos t, \sin t) d t
$$

by using the substitution $z = e ^ { 2 i t }$ . In this case, as t varies from 0 to $\pi$ then z describes the unit circle in C with centre 0 and radius 1 described anti-clockwise. 

## 7.5.4 Summation of series

Recall that cot πz = cos πz/ sin πz. Then cot πz has a pole whenever sin $\pi z \ = \ 0 .$ , i.e. whenever $z = n , n \in \mathbb { Z }$ . First note that sin $\pi z$ has a simple zero at $z = n$ (as sin $\mathbf { \chi } ^ { \prime } \pi z =$ π cos π $z \neq 0$ when $z = n )$ . Hence cot πz has a simple pole at $z = n$ . By Lemma $7 . 4 . 1 ( \mathrm { i i } )$ we have 

$$
\mathrm{Res} (\cot \pi z, n) = \frac {\cos \pi n}{\pi \cos \pi n} = \frac {1}{\pi}.
$$

This suggests a method for summing infinite series of the form $\textstyle \sum _ { n = 1 } ^ { \infty } a _ { n }$ . Let $f ( z )$ be a meromorphic function defined on C such that $f ( n ) = a _ { n }$ P. Consider the function $f ( z )$ cot πz. Then, if $f ( n ) \neq 0$ , we have 

$$
\mathrm{Res} (f (z) \cot \pi z, n) = \frac {a _ {n}}{\pi}
$$

and we can use Cauchy’s Residue Theorem to calculate $\textstyle \sum _ { n = 1 } ^ { \infty } a _ { n }$ . For example, we will show how to use this method to calculate $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 2 }$ 

PThere are two technicalities to overcome. First of all, we need to choose a good contour to integrate around. We will want to use the Estimation Lemma along this contour, so we will need some bounds on $| f ( z ) \cot ( \pi z ) |$ . Secondly, $f ( z )$ may have poles of its own and these will need to be taken into account. (In the above example, to calculate $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 2 }$ we will take $f ( z ) = 1 / z ^ { 2 }$ , which has a pole at $z = 0 . )$ 

Instead of choosing a D-shaped contour, here we use a square contour. Let $C _ { N }$ denote the square in C with vertices at 

$$
\begin{array}{c} \left(N + \frac {1}{2}\right) - i \left(N + \frac {1}{2}\right), \left(N + \frac {1}{2}\right) + i \left(N + \frac {1}{2}\right), \\ - \left(N + \frac {1}{2}\right) + i \left(N + \frac {1}{2}\right), - \left(N + \frac {1}{2}\right) - i \left(N + \frac {1}{2}\right) \end{array}
$$

(see Figure 7.5.4). This is a square with each side having length $2 N + 1$ . (The factors of $1 / 2$ are there so that the sides of this square do not pass through the integer points on the real axis.) 

## Lemma 7.5.2

There is a bound, independent of N, on cot πz where $z \in C _ { N }$ , i.e. there exists $M > 0$ such that for all N and all $z \in C _ { N }$ , we have  cot $\pi z | \leq M$ 

Proof. Consider the square $C _ { N }$ . This has two horizontal sides and two vertical sides, parallel to the real and imaginary axes, respectively. 

Consider first the horizontal sides. Let $z = x + i y$ be a point on one of the horizontal sides of $C _ { N }$ . Then $| y | \ge 1 / 2$ . Hence 

$$
{| \cot \pi z |} = {\left| \frac {e ^ {i \pi z} + e ^ {- i \pi z}}{e ^ {i \pi z} - e ^ {- i \pi z}} \right|}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/2c079bd48df6852f031d193d54454443b68a00aefb20e371306f33145f7d6068.jpg)



Figure 7.5.4: The square contour $C _ { N }$


$$
\begin{array}{r l} \leq & \left| \frac {| e ^ {i \pi z} | + | e ^ {- i \pi z} |}{| e ^ {i \pi z} | - | e ^ {- i \pi z} |} \right| \\ \leq & \left| \frac {e ^ {- \pi y} + e ^ {\pi y}}{e ^ {- \pi y} - e ^ {\pi y}} \right| \\ = & \coth | \pi y | \\ \leq & \coth \left(\frac {\pi}{2}\right) \end{array}
$$

as $| y | \geq 1 / 2$ 

Consider now the vertical sides. If z is on a vertical side of $C _ { N }$ then 

$$
z = \pm \left(N + \frac {1}{2}\right) + i y.
$$

Hence 

$$
\begin{array}{r c l} \left| \cot \pi z \right| & = & \left| \frac {e ^ {i \pi z} + e ^ {- i \pi z}}{e ^ {i \pi z} - e ^ {- i \pi z}} \right| \\ & = & \left| \frac {e ^ {2 \pi i z} + 1}{e ^ {2 \pi i z} - 1} \right| \\ & = & \left| \frac {e ^ {i \pi - 2 \pi y} + 1}{e ^ {i \pi - 2 \pi y} - 1} \right| \\ & = & \left| \frac {- e ^ {- 2 \pi i y} + 1}{- e ^ {- 2 \pi i y} - 1} \right| \\ & = & \frac {1 - e ^ {- 2 \pi y}}{1 + e ^ {2 \pi y}} \\ & \leq & 1. \end{array}
$$

Hence  cot πz  max 1, coth π/2 for all $z \in C _ { N }$ 

Instead of stating a general theorem on how to use Cauchy’s Residue Theorem to evaluate infinite sums, we will work through an example to illustrate the method. Very similar techniques and slight modifications to the argument work for many other examples. 

We will evaluate $\textstyle \sum _ { n = 0 } ^ { \infty } 1 / n ^ { 2 }$ . Let $f ( z ) = 1 / z ^ { 2 }$ and consider the function 

$$
f (z) \cot \pi z = \frac {\cot \pi z}{z ^ {2}} = \frac {\cos \pi z}{z ^ {2} \sin \pi z}.
$$

This has a pole whenever the denominator has a zero. These occur when $z ^ { 2 }$ sin $\pi z = 0 .$ , i.e. when $z = n , n \in \mathbb { Z }$ . Note that when $n \neq 0$ we have a simple pole and when $n = 0$ we have a pole of order 3. 

Let us calculate the residue when $n \neq 0$ . We use Lemma 7.4.1(ii). Then 

$$
\begin{array}{r c l} \mathrm{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) & = & \frac {\cos \pi n}{\pi n ^ {2} \cos \pi n + 2 n \sin \pi n} \\ & = & \frac {1}{\pi n ^ {2}}. \end{array}
$$

Now consider the pole at $z = 0$ . There are (at least) three ways to work out the residue here, and for completeness we’ll discuss them all. Firstly, we can write 

$$
\begin{array}{l} \frac {1}{z ^ {2}} \frac {\cos \pi z}{\sin \pi z} \\ = \frac {1}{z ^ {2}} \left(1 - \frac {(\pi z) ^ {2}}{2 !} + \frac {(\pi z) ^ {4}}{4 !} - \dots\right) \left((\pi z) - \frac {(\pi z) ^ {3}}{3 !} + \frac {(\pi z) ^ {5}}{5 !} - \dots\right) ^ {- 1} \\ = \frac {1}{z ^ {2}} \frac {1}{\pi z} \left(1 - \frac {(\pi z) ^ {2}}{2 !} + \frac {(\pi z) ^ {4}}{4 !} - \dots\right) \left(1 - \frac {(\pi z) ^ {2}}{3 !} + \frac {(\pi z) ^ {4}}{5 !} - \dots\right) ^ {- 1} \\ = \frac {1}{z ^ {2}} \frac {1}{\pi z} \left(1 - \frac {(\pi z) ^ {2}}{2 !} + \frac {(\pi z) ^ {4}}{4 !} - \dots\right) \left(1 + \frac {(\pi z) ^ {2}}{3 !} - \frac {(\pi z) ^ {4}}{5 !} + \dots\right) \\ = \frac {1}{\pi z ^ {3}} \left(1 - \frac {(\pi z) ^ {2}}{3} + \dots\right) \end{array}
$$

so that $\operatorname { R e s } ( \cot \pi z / z ^ { 2 } , 0 ) = - \pi / 3$ . (We used the expansion $( 1 - x ) ^ { - 1 } = 1 + x + x ^ { 2 } + \cdot \cdot \cdot . )$ Note that to calculate the residue we need only calculate the coeficient of the term involving $1 / z ;$ hence we need to be very careful when manipulating these infinite sums to ensure that we account for all the possible terms which may contribute towards $1 / z$ 

Alternatively, as another method for calculating the residue at 0, we can use the following power series expansion for cot z: 

$$
\cot z = \frac {1}{z} - \frac {z}{3} - \frac {z ^ {3}}{4 5} - \frac {2 z ^ {5}}{9 4 5} - \dots .
$$

Hence 

$$
{\frac {\cot \pi z}{z ^ {2}}} = {\frac {1}{\pi z ^ {3}}} - {\frac {\pi}{3 z}} - {\frac {\pi^ {3} z}{4 5}} - {\frac {2 \pi^ {5} z ^ {3}}{9 4 5}} - \dots
$$

from which it is clear that $z = 0$ is a pole of order 3 with residue $- \pi / 3$ 

Finally, as a third method of calculating the residue at 0, one could use Lemma 7.4.2. Finally, as a third method of calculating the residue at 0, one could use Lemma 7.4.2. 

Now let $C _ { N }$ be the square contour illustrated above. Note that each side of the square has length $2 N + 1$ . Hence the length of $C _ { N }$ is $4 ( 2 N + 1 )$ 

Note that the poles that lie inside $C _ { N }$ occur at $z = 0 , \pm 1 , \cdots , \pm N$ . By Cauchy’s Residue Theorem we have that 

$$
2 \pi i \sum_ {n = - N} ^ {N} \mathrm{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) = \int_ {C _ {N}} \frac {\cot \pi z}{z ^ {2}} d z.
$$

Recall from Lemma 7.5.2 that $| \cot \pi z | \le M$ on $C _ { N }$ , where $M$ is independent of N. Also note that $| 1 / z ^ { 2 } | \le 1 / N ^ { 2 }$ for z on $C _ { N }$ . By the Estimation Lemma we have 

$$
\left| \int_ {C _ {N}} \frac {\cot \pi z}{z ^ {2}} d z \right| \leq \frac {M}{N ^ {2}} \mathrm{length} C _ {N} = \frac {M}{N ^ {2}} 4 (2 N + 1)
$$

which tends to $0$ as $N \to \infty$ . Hence 

$$
\lim _ {N \to \infty} \sum_ {n = - N} ^ {N} \operatorname{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) = 0.\tag{7.5.8}
$$

Now 

$$
\begin{array}{l} \sum_ {n = - N} ^ {N} \operatorname{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) \\ = \sum_ {n = - N} ^ {- 1} \operatorname{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) + \operatorname{Res} \left(\frac {\cot \pi z}{z ^ {2}}, 0\right) + \sum_ {n = 1} ^ {N} \operatorname{Res} \left(\frac {\cot \pi z}{z ^ {2}}, n\right) \\ = 2 \sum_ {n = 1} ^ {N} \frac {1}{\pi n ^ {2}} - \frac {\pi}{3} \end{array}
$$

and combining this with (7.5.8) we see that 

$$
2 \sum_ {n = 1} ^ {\infty} \frac {1}{\pi n ^ {2}} - \frac {\pi}{3} = 0.
$$

This rearranges to give 

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {2}} = \frac {\pi^ {2}}{6}.
$$

## 7.6 Proof of Cauchy’s Residue Theorem

Let us first recall the statement of Cauchy’s Residue Theorem: 

## Theorem 7.6.1 (Cauchy’s Residue Theorem)

Let D be a domain containing a simple closed loop $\gamma$ and the points inside $\gamma .$ . Suppose that $f$ is holomorphic on $D$ except for finitely many poles at $z _ { 1 } , z _ { 2 } , \ldots , z _ { n }$ inside $\gamma$ . Then 

$$
\int_ {\gamma} f (z) d z = 2 \pi i \sum_ {j = 1} ^ {n} \operatorname{Res} (f, z _ {j}).
$$

Proof. The proof is a simple application of the Generalised Cauchy Theorem (Theorem 4.5.7). 

Since $D$ is open, for each $j = 1 , \dotsc , n$ , we can find circles 

$$
S _ {j} (t) = z _ {j} + \varepsilon_ {j} e ^ {i t}, 0 \leq t \leq 2 \pi
$$

centred at $z _ { j }$ and of radii $\varepsilon _ { j } .$ each described once anticlockwise, such that $S _ { j }$ and the points inside $S _ { j }$ lie in $D$ and such that $S _ { j }$ contains no singularity other than $z _ { j }$ (see Figure 7.6.1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/c1e14bd4424834bee4387042932985c428a9ef43fa471c03dd0e929e1a6bf3fd.jpg)



Figure 7.6.1: Here we have $3$ poles at $z _ { 1 } , z _ { 2 } , z _ { 3 }$ inside $\gamma .$ . The circles $S _ { 1 } , S _ { 2 } , S _ { 3 }$ (centred on $z _ { 1 } , z _ { 2 } , z _ { 3 }$ , respectively) have been chosen so that they lie inside $\gamma$ and do not intersect each other.


Let $D ^ { \prime } = D \setminus \left\{ z _ { 1 } , \ldots , z _ { n } \right\}$ . We claim that the collection of paths 

$$
- \gamma , S _ {1}, \ldots , S _ {n}
$$

satisfy the hypotheses of the Generalised Cauchy Theorem (Theorem 4.5.7) with respect to $D ^ { \prime } { : }$ i.e. their winding numbers sum to zero for every point not in $D ^ { \prime }$ 

To see this, first note that 

$$
w (- \gamma , z) = w (S _ {j}, z) = 0 \text { for } z \notin D.
$$

Hence the hypotheses of the Generalised Cauchy Theorem hold for points z not in $D .$ . It remains to consider points in $D$ that are not in $D ^ { \prime }$ , i.e. the poles $z _ { j }$ 

Since each pole $z _ { j }$ lies inside $\gamma _ { : }$ we have that 

$$
w (- \gamma , z _ {j}) = - w (\gamma , z _ {j}) = - 1.
$$

Moreover, 

$$
w (S _ {k}, z _ {j}) = \left\{ \begin{array}{l l} 0 \text {   if   } k \neq j \\ 1 \text {   if   } k = j. \end{array} \right.
$$

Hence 

$$
w (- \gamma , z _ {j}) + w (S _ {1}, z _ {j}) + \dots + w (S _ {n}, z _ {j}) = 0.
$$

Hence, by the Generalised Cauchy Theorem, 

$$
\int_ {- \gamma} f + \int_ {S _ {1}} f + \dots + \int_ {S _ {n}} f = 0.
$$

By Laurent’s Theorem (Theorem 6.2.1) we have that 

$$
\mathrm{Res} (f, z _ {j}) = \frac {1}{2 \pi i} \int_ {S _ {j}} f (z) d z.
$$

Hence 

$$
\begin{array}{r c l} \int_ {\gamma} f & = & \int_ {S _ {1}} f + \dots + \int_ {S _ {n}} f \\ & = & 2 \pi i (\operatorname{Res} (f, z _ {1}) + \dots + \operatorname{Res} (f, z _ {n})), \end{array}
$$

concluding the proof. 

# Exercises for Part 7

## Exercise 7.1

Using Lemma 7.2.2 to determine the poles of the following functions. For each pole, use Lemmas 7.4.1, and 7.4.2 (as appropriate) to calculate the residue at each pole. 

$$
\mathrm{(i)} \frac {1}{z (1 - z ^ {2})}, \mathrm{(ii)} \tan z, \mathrm{(iii)} \frac {z}{1 + z ^ {4}}, \mathrm{(iv)} \left(\frac {z + 1}{z ^ {2} + 1}\right) ^ {2}.
$$

## Exercise 7.2

Determine the singularities of the following functions. By considering Taylor series, calculate the residue at each singularity. 

$$
\mathrm{(i)} \frac {\sin z}{z ^ {2}}, \mathrm{(ii)} \frac {\sin^ {2} z}{z ^ {4}}.
$$

## Exercise 7.3

(i) Let $f ( z ) = 1 / z ( 1 - z ) ^ { 2 }$ . Then f has singularities at 0 and 1. Expand f as a Laurent series at 0 and as a Laurent series at 1. In each case, read of from the Laurent series the order of the pole and the residue of the pole. 

(Hint: recall that $1 / ( 1 - z ) ^ { 2 } = 1 + 2 z + 3 z ^ { 2 } + \cdot \cdot \cdot + n z ^ { n - 1 } + \cdot \cdot \cdot { \mathrm { ~ i f ~ } } | z | < 1 . )$ 

(ii) Check your answer by using Lemmas 7.2.2, 7.4.1 and 7.4.2. 

## Exercise 7.4

Suppose that $f , g : D \to \mathbb { C }$ are holomorphic and that $z _ { 0 } \in D$ . Suppose that f has a zero of order n at $z _ { \mathrm { 0 } }$ and $g$ has a zero of order m at $z _ { \mathrm { 0 } }$ . Show that $f ( z ) g ( z )$ has a zero of order $n + m$ at $z _ { \mathrm { 0 } }$ 

## Exercise 7.5

Let $C _ { r }$ be the circle $C _ { r } ( t ) = r e ^ { i t } , 0 \leq t \leq 2 \pi$ , with centre 0 and radius r. Use Cauchy’s Residue Theorem to evaluate the integrals 

$$
\text {(i)} \int_ {C _ {4}} \frac {1}{z ^ {2} - 5 z + 6} d z, \text {(ii)} \int_ {C _ {5 / 2}} \frac {1}{z ^ {2} - 5 z + 6} d z, \text {(iii)} \int_ {C _ {2}} \frac {e ^ {a z}}{1 + z ^ {2}} d z (a \in \mathbb {R}).
$$

## Exercise 7.6

(a) Consider the following real integral: 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{x ^ {2} + 1} d x.
$$

(i) Explain why this integral is equal to its principal value. 

(ii) Use Cauchy’s Residue Theorem to evaluate this integral. (How would you have done this without using complex analysis?) 

(b) (i) Now evaluate, using Cauchy’s Residue Theorem, the integral 

$$
\int_ {- \infty} ^ {\infty} \frac {e ^ {2 i x}}{x ^ {2} + 1} d x.
$$

(ii) By taking real and imaginary parts, calculate 

$$
\int_ {- \infty} ^ {\infty} \frac {\cos 2 x}{x ^ {2} + 1} d x, \int_ {- \infty} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x.
$$

(Why is it obvious, without having to use complex integration, that one of these integrals is zero?) 

(iii) Why does the ‘D-shaped’ contour used in the lectures for calculating such integrals fail when we try to integrate 

$$
\int_ {- \infty} ^ {\infty} \frac {e ^ {- 2 i x}}{x ^ {2} + 1} d x?
$$

By choosing a diferent contour, explain how one could evaluate this integral using Cauchy’s Residue Theorem. 

Exercise 7.7 

Use Cauchy’s Residue Theorem to evaluate the following real integrals: 

$$
\text {(i)} \int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 3)} d x, \text {(ii)} \int_ {- \infty} ^ {\infty} \frac {1}{2 8 + 1 1 x ^ {2} + x ^ {4}} d x.
$$

Exercise 7.8 

By considering the function 

$$
f (z) = \frac {e ^ {i z}}{z ^ {2} + 4 z + 5}
$$

integrated around a suitable contour, show that 

$$
\int_ {- \infty} ^ {\infty} \frac {\sin x}{x ^ {2} + 4 x + 5} d x = \frac {- \pi \sin 2}{e}.
$$

Exercise 7.9 

Consider the integral 

$$
\int_ {0} ^ {2 \pi} \frac {1}{1 3 + 5 \cos t} d t
$$

(i) Use the substitution $z = e ^ { i t }$ to show that 

$$
\int_ {0} ^ {2 \pi} \frac {1}{1 3 + 5 \cos t} d t = \frac {2}{i} \int_ {C _ {1}} \frac {1}{5 z ^ {2} + 2 6 z + 5} d z
$$

where $C _ { 1 }$ is the circle with centre 0, radius 1, described once anticlockwise. 

(ii) Show that $f ( z ) = 1 / ( 5 z ^ { 2 } + 2 6 z + 5 )$ has simple poles at $z = - 5 { \mathrm { ~ a n d ~ } } z = - 1 / 5$ . Show that $\operatorname { R e s } ( f , - 1 / 5 ) = 1 / 2 4$ 

(iii) Use Cauchy’s Residue Theorem to show that 

$$
\int_ {0} ^ {2 \pi} \frac {1}{1 3 + 5 \cos t} d t = \frac {\pi}{6}.
$$

## Exercise 7.10

Convert the following real integrals into complex integrals around the unit circle in the complex plane. Hence use Cauchy’s Residue Theorem to evaluate them. 

$$
\mathrm{(i)} \int_ {0} ^ {2 \pi} 2 \cos^ {3} t + 3 \cos^ {2} t d t, \mathrm{(ii)} \int_ {0} ^ {2 \pi} \frac {1}{1 + \cos^ {2} t} d t.
$$

## Exercise 7.11

Use the method of summation of series to show that $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 4 } = \pi ^ { 4 } / 9 0$ 

Why doesn’t the method work for evaluating $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 3 } ?$ 

Remark. Cauchy’s Residue Theorem has a lot of applications. The exercises below provide more practice at using Cauchy’s Residue Theorem to calculate integrals, summations, etc. You may find them useful if you want more practice at using Cauchy’s Residue Theorem. If you are focussing solely on doing well in the exam then you should concentrate on Exercises 7.1–7.11 above. 

## Exercise 7.12

(This exercise shows how to use Cauchy’s Residue Theorem to explicitly calculate the coeficients in Laurent’s Theorem using the formula therein.) 

Recall that Laurent’s Theorem (Theorem 6.2.1) says the following: Suppose that $f$ is holomorphic on the annulus $\{ z \in \mathbb { C } \mid R _ { 1 } < | z - z _ { 0 } | < R _ { 2 } \}$ . Then $f$ can be written as a Laurent series on this annulus in the form 

$$
f (z) = \sum_ {n = - \infty} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n}.
$$

The coeficients are given by 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

and $C _ { r } ( t ) = z + r e ^ { i t } , 0 \leq t \leq 2 \pi$ , denotes the circular path around $z _ { \mathrm { 0 } }$ of radius $r$ where r is chosen such that $R _ { 1 } < r < R _ { 2 }$ 

By using Cauchy’s Residue Theorem to evaluate $a _ { n }$ , determine the Laurent series for the function 

$$
f (z) = \frac {1}{z (z - 1)}
$$

valid on the annuli 

(i) $0 < | z | < 1 ,$ 

(ii) $1 < | z | < \infty ,$ 

(iii) $0 < | z - 1 | < 1$ 

(iv) $1 < | z - 1 | < \infty .$ 

(Thus we are using Cauchy’s Residue Theorem to evaluate $\textstyle \int _ { C _ { r } } f ( z ) / ( z - z _ { 0 } ) ^ { n + 1 }$ dz around a suitable closed contour $C _ { r }$ Rof radius r and centred at an appropriate z $( z _ { 0 } = 0$ in $( \mathrm { i } ) , ( \mathrm { i i } )$ and $z _ { 0 } = 1 \ \mathrm { i n \ ( i i i ) , ( i v ) } )$ by locating the poles of $f ( z ) / ( z - z _ { 0 } )$ that lie inside $C _ { r }$ and calculating their residues.) 

In each case, check your answer by directly calculate the Laurent series using the methods described in 6.2. 

## Exercise 7.13

(This exercise uses Cauchy’s Residue Theorem to calculate an integral that is (I believe) impossible to calculate using common techniques of real analysis/calculus.) 

Let $0 < a < b$ . Evaluate the integral discussed in 1.1: 

$$
\int_ {- \infty} ^ {\infty} \frac {x \sin x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} d x
$$

by integrating a suitable function around a suitable contour. 

## Exercise 7.14

Suppose $a \neq 0 .$ . Consider the function 

$$
\frac {\cot \pi z}{z ^ {2} + a ^ {2}}
$$

Show that this function has poles at $z = n , n \in \mathbb { Z }$ and $z = \pm i a$ . Calculate the residues at these poles. 

Hence show that 

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {2} + a ^ {2}} = \frac {\pi}{2 a} \coth \pi a - \frac {1}{2 a ^ {2}}.
$$

## Exercise 7.15

(The method used in 7.5.3 can be used evaluate other, more complicated, integrals.) 

Let $C _ { 1 } ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi$ , denote the unit circle in C centred at 0 and with radius 1. 

(i) Prove, using Cauchy Residue Theorem, that 

$$
\int_ {C _ {1}} \frac {e ^ {z}}{z} d z = 2 \pi i.
$$

(ii) By using the substitution $z = e ^ { i t }$ , prove that 

$$
\int_ {0} ^ {2 \pi} e ^ {\cos t} \cos (\sin t) d t = 2 \pi , \int_ {0} ^ {2 \pi} e ^ {\cos t} \sin (\sin t) d t = 0.
$$

## Exercise 7.16

(Sometimes, to calculate an indefinite integral, one has to be rather creative in picking the right contour.) 

Let $0 < a < 1$ . Show that 

$$
\int_ {- \infty} ^ {\infty} \frac {e ^ {a z}}{1 + e ^ {z}} = \frac {\pi}{\sin a \pi}
$$

using the following steps. 

(i) Show that this integral exists and is equal to its principal value. 

(ii) Let $f ( z ) = e ^ { a z } / ( 1 + e ^ { z } )$ . Show that f is holomorphic except for simple poles at $z = ( 2 k + 1 ) \pi i , k \in \mathbb { Z }$ . Draw a diagram to illustrate where the poles are. Calculate the residue ${ \mathrm { R e s } } ( f , \pi i )$ 

(iii) On the diagram from (ii), draw the contour $\Gamma _ { R } = \gamma _ { 1 , R } + \gamma _ { 2 , R } + \gamma _ { 3 , R } + \gamma _ { 4 , R }$ where: 

$\gamma _ { 1 , R }$ is the horizontal straight line from R to R, 

$\gamma _ { 2 , R }$ is the vertical straight line from R to $R + 2 \pi i$ 

$\gamma _ { 3 , R }$ is the horizontal straight line from $R + 2 \pi i ~ \mathrm { t o } ~ - R + 2 \pi i$ 

$\gamma _ { 4 , R }$ is the vertical straight line from $- R + 2 \pi i { \mathrm { ~ t o ~ } } - R .$ 

Which poles does $\Gamma _ { R }$ wind around? Use Cauchy’s Residue Theorem to calculate $\int _ { \Gamma _ { R } } f .$ 

(iv) Show, by choosing suitable parametrisations of the paths $\gamma _ { 1 , R }$ and $\gamma _ { 3 , R }$ and direct computation, that $\begin{array} { r } { \int _ { \gamma _ { 3 } } f = - e ^ { 2 \pi i a } \int _ { \gamma _ { 1 } } f } \end{array}$ 

(v) Show, using the Estimation Lemma, that 

$$
\lim _ {R \to \infty} \int_ {\gamma_ {2, R}} f = \lim _ {R \to \infty} \int_ {\gamma_ {4, R}} f = 0.
$$

(vi) Deduce the claimed result. 

## 8. Solutions to Part 1

Solution 1.1 

(i) $( 3 + 4 i ) ^ { 2 } = 9 + 2 4 i - 1 6 = - 7 + 2 4 i .$ 

(ii) 

$$
{\frac {2 + 3 i}{3 - 4 i}} = {\frac {2 + 3 i}{3 - 4 i}} {\frac {3 + 4 i}{3 + 4 i}} = {\frac {(2 + 3 i) (3 + 4 i)}{2 5}} = {\frac {- 6}{2 5}} + i {\frac {1 7}{2 5}}.\tag{iii}
$$

$$
{\frac {1 - 5 i}{- 1 + 3 i}} = {\frac {- 8}{5}} + i {\frac {1}{5}}.
$$

(iv) 

$$
\frac {1 - i}{1 + i} - i + 2 = - i - i + 2 = 2 - 2 i.
$$

(v) 

$$
\frac {1}{i} = - i.
$$

Solution 1.2 

(i) We have $| 2 i | = 2$ , arg $2 i = \pi / 2 + 2 k \pi$ for any $k \in \mathbb { Z } , \mathrm { A r g } 2 i = \pi / 2$ 

(ii) We have $| - 1 - i { \sqrt { 3 } } | = { \sqrt { 1 + 3 } } = 2 , \arg ( - 1 - i { \sqrt { 3 } } ) = \tan ^ { - 1 } { \frac { - { \sqrt { 3 } } } { - 1 } } = - \pi / 3 + 2 k \pi$ for any $k \in \mathbb { Z } , \operatorname { A r g } ( - 1 - i { \sqrt { 3 } } ) = - \pi / 3 .$ 

(iii) We have $| - 4 | = 4 , \arg - 4 = \pi + 2 k$ π for any $k \in \mathbb { Z } , \operatorname { A r g } - 4 = \pi$ 

Solution 1.3 

(i) Write $z = x + i y$ . Then $x ^ { 2 } + 2 i x y - y ^ { 2 } = - 5 + 1 2 i$ . Comparing real and imaginary parts gives the simultaneous equations $x ^ { 2 } - y ^ { 2 } = - 5 , 2 x y = 1 2$ . The second equation gives $y = 6 / x$ and substituting this into the first gives $x ^ { 4 } + 5 x ^ { 2 } - 3 6 = 0 .$ , a quadratic in $x ^ { 2 }$ . Solving this quadratic equation gives $x ^ { 2 } = 4$ , hence $x = \pm 2$ . When $x = 2$ we have $y = 3 ;$ when $x = - 2$ we have $y = - 3 .$ Hence $z = 2 + 3 i , - 2 - 3 i$ are the solutions. 

(ii) A bare-hands computation as in (i) will work, but is very lengthy. The trick is to instead first complete the square. Write 

$$
z ^ {2} + 4 z + 1 2 - 6 i = (z + 2) ^ {2} + 8 - 6 i.
$$

Write z + 2 = x+iy. Then $( x + i y ) ^ { 2 } = - 8 + 6 i$ . Solving this as in (i) gives $x = 1 , y = 3$ or $x = - 1 , y = - 3 .$ Hence $z = - 1 + 3 i { \mathrm { ~ o r ~ } } z = - 3 - 3 i$ 

## Solution 1.4

(i) Let $z = a { + } i b , w = c { + } i d .$ Then ${ \mathrm { R e } } ( z + w ) = { \mathrm { R e } } ( a + i b + c + i d ) = { \mathrm { R e } } ( ( a + c ) + i ( b + d ) ) =$ $a + c = \operatorname { R e } ( z ) + \operatorname { R e } ( w )$ . Similarly R ${ \mathfrak { s } } ( z - w ) = \operatorname { R e } ( z ) - \operatorname { R e } ( w )$ 

(ii) Note that ${ \begin{array} { r l } & { \operatorname { I m } ( z + w ) = \operatorname { I m } ( a + i b + c + i d ) = \operatorname { I m } ( ( a + c ) + i ( b + d ) ) = b + d = \operatorname { I m } ( z ) + \operatorname { I m } ( w ) } \\ & { \operatorname { I m } ( z - w ) = \operatorname { I m } ( z ) - \operatorname { I m } ( w ) . } \end{array} }$ Similarly 

Almost any two complex numbers picked at random will give an example for which $\operatorname { R e } ( z w ) \neq \operatorname { R e } ( z ) \operatorname { R e } ( w )$ . For example, choose $z = i , w = - i .$ Then zw = 1. However, $\mathrm { R e } ( z w ) = 1 \neq \mathrm { R e } ( z ) \mathrm { R e } ( w ) = 0 \times 0 = 0 . \mathrm { \ S i m i l a r l y , \ I m } ( z w ) = 0 \neq \mathrm { I m } ( z ) \mathrm { I m } ( w ) = 0 .$ $1 \times ( - 1 ) = - 1$ 

## Solution 1.5

Throughout write $z = a + i b , w = c + i d .$ 

(i) z + w = (a + ib) + (c + id) = (a + c) + i(b + d) = (a+c) i(b+d) = (a ib)+(c id) = z¯ + ¯w. Similarly for ${ \overline { { z - w } } } .$ 

<sup>(ii)</sup> <sup>zw</sup> <sup>=</sup> <sup>(a</sup> <sup>+</sup> <sup>ib)(c</sup> <sup>+</sup> <sup>id)</sup> <sup>=</sup> <sup>(ac</sup> − <sup>bd)</sup> <sup>+</sup> <sup>i(ad</sup> <sup>+</sup> <sup>bc)</sup> <sup>=</sup> <sup>(ac</sup> − <sup>bd)</sup> − <sup>i(ad</sup> <sup>+</sup> <sup>bc)</sup> <sup>=</sup> <sup>(a</sup> − <sup>ib)(c</sup> − id) = zw. 

(iii) First note that ${ \begin{array} { r } { { \overline { { \left( { \frac { 1 } { z } } \right) } } } = { \overline { { \left( { \frac { 1 } { a + i b } } \right) } } } = { \overline { { \left( { \frac { a - i b } { a ^ { 2 } + b ^ { 2 } } } \right) } } } = { \frac { a + i b } { a ^ { 2 } + b ^ { 2 } } } } \end{array} }$ . We also have $\begin{array} { r } { \frac { 1 } { \bar { z } } = \frac { 1 } { a - i b } = \frac { a + i b } { a ^ { 2 } + b ^ { 2 } } } \end{array}$ , so the result follows. 

$$
\text {(iv)} z + \bar {z} = (x + i y) + (x - i y) = 2 x = 2 \operatorname{Re} (z).
$$

$$
\left(\mathrm{v}\right) z - \bar {z} = (x + i y) - (x - i y) = 2 i y = 2 i \operatorname{Im} (z).
$$

## Solution 1.6

Let z, $w \in \mathbb { C }$ . Then 

$$
| z | = | z - w + w | \leq | z - w | + | w |
$$

by the reverse triangle inequality. Hence 

$$
| z | - | w | \leq | z - w |.
$$

Similarly, $| w | - | z | \leq | z - w |$ . Hence 

$$
| | z | - | w | | \leq | z - w |.
$$

## Solution 1.7

(i) Writing $z = x + i y$ we obtain $\operatorname { R e } ( z ) = \{ ( x , y ) \mid x > 2 \}$ , i.e. a half-plane. 

(ii) Here we have the open strip $\{ ( x , y ) \mid 1 < y < 2 \}$ 

(iii) The condition $| z | < 3$ is equivalent to $x ^ { 2 } + y ^ { 2 } < 9$ ; hence the set is the open disc of radius 3 centred at the origin. 

(iv) Write $z = x + i y$ . We have $| x + i y - 1 | < | x + i y + 1 | , { \mathrm { i . e . ~ } } ( x - 1 ) ^ { 2 } + y ^ { 2 } < ( x + 1 ) ^ { 2 } + y ^ { 2 }$ Multiplying this out (and noting that the ys cancel) gives $x > 0$ , i.e. an open halfplane. 

## Solution 1.8

(i) We have 

$$
\begin{array}{r c l} z w & = & r s \left((\cos \theta \cos \phi - \sin \theta \sin \phi) + i (\cos \theta \sin \phi + \sin \theta \cos \phi)\right) \\ & = & r s \left(\cos (\theta + \phi) + i \sin (\theta + \phi)\right). \end{array}
$$

Hence arg $z w = \theta + \phi = \arg z + \arg w .$ 

(ii) From (i) we have that $\arg z ^ { 2 } = 2 \arg z$ . By induction arg $z ^ { n } = n ( \arg z )$ . Put $z =$ cos $\theta + i$ sin θ so that arg $z = \theta .$ . Note that $| z | ^ { 2 } = \cos ^ { 2 } \theta + \sin ^ { 2 } \theta = 1$ . Hence $| z ^ { n } | = 1$ Hence $z ^ { n } = \cos n \theta + i \sin n \theta .$ 

(iii) Applying De Moivre’s theorem in the case $n = 3$ gives 

$$
\begin{array}{r c l} {(\cos \theta + i \sin \theta) ^ {3}} & = & {\cos^ {3} \theta + 3 i \cos^ {2} \theta \sin \theta - 3 \cos \theta \sin^ {2} \theta - i \sin^ {3} \theta} \\ & = & {\cos 3 \theta + i \sin 3 \theta .} \end{array}
$$

Hence, comparing real and imaginary parts and using the fact that $\cos ^ { 2 } \theta + \sin ^ { 2 } \theta = 1$ ， we obtain 

$$
\cos 3 \theta = \cos^ {3} \theta - 3 \cos \theta \sin^ {2} \theta = 4 \cos^ {3} \theta - 3 \cos \theta ,
$$

$$
\sin 3 \theta = 3 \cos^ {2} \theta \sin \theta - \sin^ {3} \theta = 3 \sin \theta - 4 \sin^ {3} \theta .
$$

Similarly, 

$$
\begin{array}{r} \cos 4 \theta = \sin^ {4} \theta - 6 \cos^ {2} \theta \sin^ {2} \theta + \cos^ {4} \theta , \\ \sin 4 \theta = - 4 \cos \theta \sin^ {3} \theta + 4 \cos^ {3} \theta \sin \theta . \end{array}
$$

## Solution 1.9

Let $w _ { 0 } = r e ^ { i \theta }$ and suppose that $z ^ { n } = w _ { 0 }$ . Write $z = \rho e ^ { i \phi }$ . Then $z ^ { n } = \rho ^ { n } e ^ { i n \phi }$ . Hence $\rho ^ { n } = r$ and $n \phi = \theta + 2 k \pi , k \in \mathbb { Z }$ . Thus we have that $\rho = r ^ { 1 / n }$ and we get distinct values of the argument φ of z when $k = 0 , 1 , \ldots , n - 1$ . Hence 

$$
z = r ^ {1 / n} e ^ {i \left(\frac {\theta + 2 k \pi}{n}\right)}, k = 0, 1, \ldots , n - 1.
$$

## Solution 1.10

Take $z _ { 1 } = z _ { 2 } = - 1 + i .$ . Then $\mathrm { A r g } ( z _ { 1 } ) = \mathrm { A r g } ( z _ { 2 } ) = 3 \pi / 4$ . However, $z _ { 1 } z _ { 2 } = - 2 i$ and $\mathrm { A r g } ( z _ { 1 } z _ { 2 } ) = - \pi / 2$ . (Draw a picture!) In this case, $\mathrm { A r g } ( z _ { 1 } z _ { 2 } ) \neq \mathrm { A r g } ( z _ { 1 } ) + \mathrm { A r g } ( z _ { 2 } )$ 

(More generally, any two points $z _ { 1 } , z _ { 2 }$ for which $\mathrm { A r g } ( z _ { 1 } ) + \mathrm { A r g } ( z _ { 2 } ) \not \in ( - \pi , \pi ]$ will work.) 

## Solution 1.11

As far as I know it isn’t possible to evaluate this integral using some combination of integration by substitution, integration by parts, etc. However, there is one technique that may work (I haven’t tried it), and it’s one that was a favourite of Richard Feynman (Nobel laureate in physics, safe-cracker, and bongo-player, amongst many other talents). Feynman claimed to have never learned complex analysis but could perform many real integrals using a trick called ‘diferentiation under the integral sign’. See http://www.math.uconn.edu/ ~kconrad/blurbs/analysis/diffunderint.pdf for an account of this, if you’re interested. 

## 9. Solutions to Part 2

## Solution 2.1

Drawing a picture and describing informally whether a set is a domain or not will be suficient in this course. 

(i) This set is domain. Let $D = \{ z \in \mathbb { C } \mid \operatorname { I m } ( z ) > 0 \}$ . Then D is open: if $z _ { 0 } \in D$ and $z \in \mathbb { C }$ is suficiently close to $z _ { 0 } \ \mathrm { ( i . e . } \ | z - z _ { 0 } |$ is small) then $z \in D$ . Also, the straight-line between any two points in D lies in $D ;$ hence there is a polygonal arc between any two points in D. 

(If one wanted to show in more detail that D is open then one could argue as follows. Let $D = \{ z \in \mathbb { C } \mid \operatorname { I m } ( z ) > 0 \}$ . Let $z _ { 0 } \in D$ . We have to find $\varepsilon > 0$ such that $B _ { \varepsilon } ( z _ { 0 } ) \subset D$ . To do this, write $z _ { 0 } = x _ { 0 } + i y _ { 0 }$ and let $\varepsilon = y _ { 0 } / 2 > 0$ . Suppose that $z = x + i y \in B _ { \varepsilon } ( z _ { 0 } )$ . Then 

$$
| y - y _ {0} | \leq \sqrt {| x - x _ {0} | ^ {2} + | y - y _ {0} | ^ {2}} = | z - z _ {0} | \leq \frac {y _ {0}}{2}.
$$

Hence 

$$
- \frac {y _ {0}}{2} <   y - y _ {0} <   \frac {y _ {0}}{2}
$$

so that $y > y _ { 0 } / 2$ i.e. $\operatorname { I m } ( z ) > 0$ . Hence $z \in D$ . See Figure 9.1(i).) 

(ii) This set is domain. Let $D = \{ z \in \mathbb { C } \mid \operatorname { R e } ( z ) > 0 , \ | z | < 2 \}$ . Intuitively, we can see why D is open. Let $z _ { 0 } \in D$ so that $\mathrm { R e } ( z _ { 0 } ) > 0$ and $| z _ { 0 } | < 2$ . If z is very close to $z _ { \mathrm { 0 } }$ (in the sense that $| z - z _ { 0 } |$ is small) then $\mathrm { R e } ( z ) > 0$ and $| z | < 2 ;$ hence $z \in D$ (We could calculate exactly how small one needs $| z - z _ { 0 } |$ to be; this is done below for completeness.) Also, the straight-line between any two points in D lies in $D ;$ hence there is a polygonal arc between any two points in D. Hence $D$ is a domain. 

(The detailed argument to show that D is open is as follows. We have to find $\varepsilon > 0$ such that $B _ { \varepsilon } ( z _ { 0 } ) \subset D$ . That one can do this is clear from Figure 9.1(ii). In order to produce ε we argue as follows. Let 

$$
\varepsilon = \min \left\{\frac {x _ {0}}{2}, \frac {2 - | z _ {0} |}{2} \right\} > 0
$$

(note that $| z _ { 0 } | < 2$ as $z _ { 0 } \in D )$ . Let $z = x + i y \in B _ { \varepsilon } ( z _ { 0 } )$ so that $| z - z _ { 0 } | < x _ { 0 } / 2$ and $| z - z _ { 0 } | \leq ( 2 - | z _ { 0 } | ) / 2$ . Then arguing as in (i) we see that 

$$
| x - x _ {0} | \leq \sqrt {| x - x _ {0} | ^ {2} + | y - y _ {0} | ^ {2}} = | z - z _ {0} | \leq \frac {x _ {0}}{2}
$$

so that 

$$
- \frac {x _ {0}}{2} <   x - x _ {0} <   \frac {x _ {0}}{2}
$$

from which it follows that $x > x _ { 0 } / 2 > 0 \AA$ , i.e. $\operatorname { R e } ( z ) > 0 .$ . We also have that 

$$
| z | = | z - z _ {0} + z _ {0} | \leq | z - z _ {0} | + | z _ {0} | \leq \frac {2 - | z _ {0} |}{2} + | z _ {0} | = 1 + \frac {| z _ {0} |}{2} <   2
$$

as $| z _ { 0 } | < 2 \AA$ . Hence $| z | < 2$ . It follows that $z \in D .$ ) 

(iii) Let $D = \{ z \in \mathbb { C } \mid | z | \le 6 \}$ . This set is not open and so is not a domain. If we take the point $z _ { 0 } = 6$ on the real axis, then no matter how small $\varepsilon > 0$ is, there are always points in $B _ { \varepsilon } ( z _ { 0 } )$ that are not in D. See Figure 9.1(iii). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/3d11614918fe1d6fb92472c8166d4e9067fab63e1591d8fbb2bfdf8dbdfebbb7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/caf692d6d041d3c2d15aa41d2ba626e379df15b8b215f9fe7fd843005ef8d4d2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/cbf77e65e8321a716188665a237f6760873593110c8294ca99746f59b2c37c85.jpg)



Figure 9.1: See Solution 2.1.


(iv) Let $D = \{ z \in \mathbb { C } \mid | z | < 2 \} \cup \{ z \in \mathbb { C } \mid | z | > 4 \}$ . This set is open, but it is not a domain. Let $z _ { 1 }$ be such that $| z _ { 1 } | < 2$ and let $z _ { 2 }$ be such that $| z _ { 2 } | > 4$ . Then there is no polygonal arc between $z _ { 1 }$ and $z _ { 2 }$ that is within D. 

## Solution 2.2

(i) For any $z _ { 0 } \in \mathbb { C }$ we have 

$$
\begin{array}{r c l} {f ^ {\prime} (z _ {0})} & = & {\underset {z \to z _ {0}} {\lim} \frac {z ^ {2} + z - (z _ {0} ^ {2} + z _ {0})}{z - z _ {0}}} \\ & = & {\underset {z \to z _ {0}} {\lim} \frac {(z - z _ {0}) (z + z _ {0} + 1)}{z - z _ {0}}} \\ & = & {\underset {z \to z _ {0}} {\lim} z + z _ {0} + 1} \\ & = & {2 z _ {0} + 1} \end{array}
$$

so that $f ^ { \prime } ( z ) = 2 z + 1$ 

(ii) For $z _ { 0 } \neq 0$ we have 

$$
\begin{array}{r c l} {f ^ {\prime} (z _ {0})} & = & {\lim _ {z \to z _ {0}} \frac {1 / z - 1 / z _ {0}}{z - z _ {0}}} \\ & = & {\lim _ {z \to z _ {0}} \frac {z _ {0} - z}{z _ {0} z (z - z _ {0})}} \\ & = & {\lim _ {z \to z _ {0}} \frac {- 1}{z _ {0} z}} \\ & = & {\frac {- 1}{z _ {0} ^ {2}}} \end{array}
$$

so that $f ^ { \prime } ( z ) = - 1 / z ^ { 2 }$ 

(iii) For each $z _ { 0 } \in \mathbb { C }$ we have 

$$
{f ^ {\prime} (z _ {0})} = {\lim _ {z \to z _ {0}} \frac {(z ^ {3} - z ^ {2}) - (z _ {0} ^ {3} - z _ {0} ^ {2})}{z - z _ {0}}}
$$

$$
{ \begin{array}{r l} {=} & {\lim _ {z \to z _ {0}} {\frac {(z - z _ {0}) (z ^ {2} + z _ {0} z + z _ {0} ^ {2} - z - z _ {0})}{z - z _ {0}}}} \\ {=} & {\lim _ {z \to z _ {0}} z ^ {2} + z _ {0} z + z _ {0} ^ {2} - z - z _ {0}} \\ {=} & {3 z _ {0} ^ {2} - 2 z _ {0}} \end{array} }
$$

so that $f ^ { \prime } ( z ) = 3 z ^ { 2 } - 2 z .$ 

Notice that the complex derivatives are identical to and can be computed in the same way as their real analogues (‘bring down the power and knock one of the power’, etc). 

## Solution 2.3

(i) Throughout write $z = x + i y$ 

(a) Note that $f ( z ) = ( x + i y ) ^ { 2 } = x ^ { 2 } + 2 i x y - y ^ { 2 }$ . Hence $u ( x , y ) = x ^ { 2 } - y ^ { 2 } , v ( x , y ) =$ 2xy. 

(b) Note that for $z \neq 0$ 

$$
f (x + i y) = \frac {1}{x + i y} = \frac {x - i y}{x ^ {2} + y ^ {2}} = \frac {x}{x ^ {2} + y ^ {2}} + i \frac {- y}{x ^ {2} + y ^ {2}}
$$

so that $u ( x , y ) = x / ( x ^ { 2 } + y ^ { 2 } ) , v ( x , y ) = - y / ( x ^ { 2 } + y ^ { 2 } ) .$ 

(ii) (a) Here 

$$
{\frac {\partial u}{\partial x}} = 2 x = {\frac {\partial v}{\partial y}}, {\frac {\partial u}{\partial y}} = - 2 y = - {\frac {\partial v}{\partial x}}
$$

so that the Cauchy-Riemann equations are satisfied. 

(b) Here 

$$
{\frac {\partial u}{\partial x}} = {\frac {- x ^ {2} + y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}}, {\frac {\partial u}{\partial y}} = {\frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}},
$$

$$
{\frac {\partial v}{\partial x}} = {\frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}}, {\frac {\partial v}{\partial y}} = {\frac {- x ^ {2} + y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}}.
$$

Hence $\partial u / \partial x \ : = \ : \partial v / \partial y$ and $\partial u / \partial y = - \partial v / \partial x$ so that the Cauchy-Riemann equations hold. 

(iii) When $f ( z ) = | z |$ we have $f ( x + i y ) = \sqrt { x ^ { 2 } + y ^ { 2 } }$ so that $u ( x , y ) = \sqrt { x ^ { 2 } + y ^ { 2 } } , v ( x , y ) =$ 0. Then for $( x , y ) \neq ( 0 , 0 )$ we have 

$$
{\frac {\partial u}{\partial x}} = {\frac {x}{(x ^ {2} + y ^ {2}) ^ {1 / 2}}}, {\frac {\partial u}{\partial y}} = {\frac {y}{(x ^ {2} + y ^ {2}) ^ {1 / 2}}}, {\frac {\partial v}{\partial x}} = 0, {\frac {\partial v}{\partial y}} = 0.
$$

If the Cauchy-Riemann equations hold then $x / ( x ^ { 2 } + y ^ { 2 } ) ^ { 1 / 2 } = 0 , y / ( x ^ { 2 } + y ^ { 2 } ) ^ { 1 / 2 } = 0$ 2 which imply that $x = y = 0$ , which is impossible as we are assuming that $( x , y ) \neq$ (0, 0). 

At $( x , y ) = ( 0 , 0 )$ we have 

$$
{\frac {\partial u}{\partial x}} = \lim _ {h \to 0} {\frac {| h |}{h}}
$$

which does not exist. (To see this, note that if $h  0 , h > 0$ , then $| h | / h \to 1$ ; however, if $h  0 , h < 0$ , then $| h | / h = - h / h \to - 1 . )$ 

Hence f is not diferentiable anywhere. 

## Solution 2.4

(i) Here 

$$
{\frac {\partial u}{\partial x}} = 3 x ^ {2} - 3 y ^ {2}, {\frac {\partial v}{\partial y}} = 3 x ^ {2} - 3 y ^ {2},
$$

and 

$$
{\frac {\partial u}{\partial y}} = - 6 x y, {\frac {\partial v}{\partial x}} = 6 x y
$$

so that the Cauchy-Riemann equations hold. 

(ii) Here 

$$
{\frac {\partial u}{\partial x}} = {\frac {4}{(x ^ {2} + y ^ {2}) ^ {5}} (- x ^ {5} + 1 0 x ^ {3} y ^ {2} - 5 x y ^ {4}),}
$$

$$
{\frac {\partial v}{\partial y}} = {\frac {4}{(x ^ {2} + y ^ {2}) ^ {5}} (- x ^ {5} + 1 0 x ^ {3} y ^ {2} - 5 x y ^ {4}),}
$$

and 

$$
{\frac {\partial u}{\partial y}} = {\frac {4}{(x ^ {2} + y ^ {2}) ^ {5}} (- 5 x ^ {4} + 1 0 x ^ {2} y ^ {3} - y ^ {5}),}
$$

$$
{\frac {\partial v}{\partial x}} = {\frac {4}{(x ^ {2} + y ^ {2}) ^ {5}} (5 x ^ {4} - 1 0 x ^ {2} y ^ {3} + y ^ {5})}
$$

so that the Cauchy-Riemann equations hold. 

Let $z _ { 0 } \in \mathbb { C } .$ . In both cases, the partial derivatives of u and v exist at $z _ { 0 }$ . The partial derivatives of u and v are continuous at $z _ { 0 }$ . The Cauchy-Riemann equations holds at $z _ { 0 } .$ Thus u and v satisfy the hypotheses of Proposition 2.5.2. Hence $f = u +$ iv is diferentiable at $z _ { 0 } . \mathrm { ~ A s ~ } z _ { 0 } \in \mathbb { C }$ is arbitrary, we see that f is holomorphic on C. 

## Solution 2.5

(i) Recall that 

$$
f ^ {\prime} (0) = \lim _ {z \to 0} \frac {f (z) - f (0)}{z}.
$$

As $f ( z ) = 0$ for the function in the question we need to investigate the limit 

$$
\lim _ {z \to 0} \frac {f (z)}{z}.
$$

Put $z = x + i x$ with $x > 0$ . Then $f ( x ) = x$ and 

$$
\lim _ {z \to 0} \frac {f (z)}{z} = \lim _ {x \to 0} \frac {x}{x + i x} = \frac {1}{1 + i}.
$$

However, ${ \mathrm { i f ~ } } z = x - i x , x > 0$ then 

$$
\lim _ {z \to 0} \frac {f (z)}{z} = \lim _ {x \to 0} \frac {x}{x - i x} = \frac {1}{1 - i}.
$$

Hence there is no limit of $( f ( z ) - f ( 0 ) ) / z \ \mathrm { a s } \ z \to 0$ 

(ii) For $f ( x + i y ) = { \sqrt { | x y | } }$ we have $u ( x , y ) = { \sqrt { | x y | } }$ and $v ( x , y ) = 0$ . Then clearly 

$$
\frac {\partial v}{\partial x} (0, 0) = \frac {\partial v}{\partial y} (0, 0).
$$

Now 

$$
\frac {\partial u}{\partial x} (0, 0) = \lim _ {h \to 0} \frac {u (h , 0) - u (0 , 0)}{h} = \lim _ {h \to 0} \frac {0}{h} = 0
$$

and 

$$
\frac {\partial u}{\partial y} (0, 0) = \lim _ {k \to 0} \frac {u (0 , k) - u (0 , 0)}{k} = \lim _ {k \to 0} \frac {0}{k} = 0.
$$

Hence the Cauchy-Riemann equations are satisfied. 

This does not contradict Proposition 2.5.2 because the partial derivative $\partial u / \partial x$ is not continuous at (0, 0). To see this, note that for $x > 0 , y > 0$ 2 

$$
\frac {\partial u}{\partial x} (x, y) = \frac {\sqrt {y}}{2 \sqrt {x}}
$$

so that 

$$
\lim _ {(x, y) \to (0, 0)} \frac {\partial u}{\partial x} (x, y)
$$

does not exist. 

## Solution 2.6

By the Cauchy-Riemann equations we have that 

$$
{\frac {\partial^ {2} u}{\partial x ^ {2}}} = {\frac {\partial}{\partial x}} {\frac {\partial u}{\partial x}} = {\frac {\partial}{\partial x}} {\frac {\partial v}{\partial y}} = {\frac {\partial^ {2} v}{\partial x \partial y}} = {\frac {\partial^ {2} v}{\partial y \partial x}} = {\frac {\partial}{\partial y}} {\frac {\partial v}{\partial x}} = - {\frac {\partial}{\partial x}} {\frac {\partial u}{\partial y}} = - {\frac {\partial^ {2} u}{\partial y ^ {2}}}
$$

so that 

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0.
$$

Similarly 

$$
\begin{array}{r c l} \frac {\partial^ {2} v}{\partial x ^ {2}} & = & \frac {\partial}{\partial x} \frac {\partial v}{\partial x} = - \frac {\partial}{\partial x} \frac {\partial u}{\partial y} = - \frac {\partial^ {2} u}{\partial x \partial y} = - \frac {\partial^ {2} u}{\partial y \partial x} \\ & = & - \frac {\partial}{\partial y} \frac {\partial u}{\partial x} = - \frac {\partial}{\partial y} \frac {\partial v}{\partial y} = - \frac {\partial^ {2} v}{\partial y ^ {2}} \end{array}
$$

so that 

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0.
$$

Solution 2.7 

Let $f ( z ) = z ^ { 3 }$ and write $z = x +$ iy so that 

$$
f (x + i y) = (x + i y) ^ {3} = x ^ {3} - 3 x y ^ {2} + i (3 x ^ {2} y - y ^ {3}).
$$

Hence $u ( x , y ) = x ^ { 3 } - 3 x y ^ { 2 }$ and $v ( x , y ) = 3 x ^ { 2 } y - y ^ { 3 }$ 

Now 

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} = 6 x, \frac {\partial^ {2} u}{\partial y ^ {2}} = - 6 x
$$

and 

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} = 6 y, \frac {\partial^ {2} v}{\partial y ^ {2}} = - 6 y
$$

so that 

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0.
$$

Hence both u and v are harmonic. 

## Solution 2.8

Suppose we know that $u ( x , y ) = x ^ { 5 } - 1 0 x ^ { 3 } y ^ { 2 } + 5 x y ^ { 4 }$ . Then 

$$
{\frac {\partial u}{\partial x}} = 5 x ^ {4} - 3 0 x ^ {2} y ^ {2} + 5 y ^ {4} = {\frac {\partial v}{\partial y}}.
$$

Integrating with respect to y gives 

$$
v (x, y) = 5 x ^ {4} y - 1 0 x ^ {2} y ^ {3} + y ^ {5} + \alpha (x)\tag{9.0.1}
$$

for some function $\alpha ( x )$ that depends only on x and not on $y .$ (Recall that we are looking for an anti-partial derivative and $\partial \alpha ( x ) / \partial y = 0 .$ ) 

Similarly, 

$$
\frac {\partial u}{\partial y} = - 2 0 x ^ {3} y + 2 0 x y ^ {3} = - \frac {\partial v}{\partial x}
$$

and integrating with respect to x gives 

$$
v (x, y) = 5 x ^ {4} y - 1 0 x ^ {2} y ^ {3} + \beta (y)\tag{9.0.2}
$$

for some arbitrary function $\beta ( y )$ 

Comparing (9.0.1) and (9.0.2) we see that $y ^ { 5 } + \alpha ( x ) = \beta ( y )$ , i.e. 

$$
\alpha (x) = \beta (y) - y ^ {5}.
$$

The right-hand side depends only on y and the left-hand side depends only on x. This is only possible if both $\alpha ( x )$ and $\beta ( y ) - y ^ { 5 }$ is a constant. Hence 

$$
v (x, y) = 5 x ^ {4} y - 1 0 x ^ {2} y ^ {3} + y ^ {5} + c
$$

for some constant $c \in \mathbb { R }$ 

## Solution 2.9

From Exercise 2.6, we know that if u is the real part of a holomorphic function then u is harmonic, i.e. u satisfies Laplace’s equation. Note that 

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} = 6 x, \quad \frac {\partial^ {2} u}{\partial y ^ {2}} = - 2 k x
$$

so that 

$$
0 = \frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = (6 - 2 k) x.
$$

Hence $k = 3 .$ 

It remains to show that in the case $k = 3$ , u is the real part of a holomorphic function. We argue as in Exercise 2.8. First note that if $u ( x , y ) = x ^ { 3 } - 3 x y ^ { 2 } + 1 2 x y - 1 2 x$ then 

$$
{\frac {\partial u}{\partial x}} = 3 x ^ {2} - 3 y ^ {2} + 1 2 y - 1 2 = {\frac {\partial v}{\partial y}}.
$$

Hence 

$$
v (x, y) = 3 x ^ {2} y - y ^ {3} + 6 y ^ {2} - 1 2 y + \alpha (x)\tag{9.0.3}
$$

for some arbitrary function $\alpha ( x )$ depending only on x. Similarly 

$$
\frac {\partial u}{\partial y} = - 6 x y + 1 2 x = - \frac {\partial v}{\partial y}
$$

so that 

$$
v (x, y) = 3 x ^ {2} y - 6 x ^ {2} + \beta (y)\tag{9.0.4}
$$

for some arbitrary function $\beta ( y )$ depending only on y. Comparing (9.0.3) and (9.0.4) we see that 

$$
\alpha (x) + 6 x ^ {2} = \beta (y) + y ^ {3} - 6 y ^ {2} + 1 2 y;
$$

as the left-hand side depends only on x and the right-hand side depends only on $y ,$ the above two expressions must be equal to a constant $c \in \mathbb { R }$ . Hence 

$$
v (x, y) = 3 x ^ {2} y - 6 x ^ {2} - y ^ {3} + 6 y ^ {2} - 1 2 y + c.
$$

Note that the partial derivatives for both u and v exist and are continuous at every point in $\mathbb { C }$ and the Cauchy-Riemann equations hold at every point in $\mathbb { C } .$ it follows from the converse of the Cauchy-Riemann Theorem that $f ( x + i y ) = u ( x , y ) + i v ( x , y )$ is a holomorphic function on $\mathbb { C } .$ 

## Solution 2.10

Suppose that $f ( x + i y ) = u ( x , y ) + i v ( x , y )$ and $u ( x , y ) = c ,$ a constant. Then $\partial u / \partial x = 0$ Hence by the Cauchy-Riemann equations $\partial v / \partial y = 0$ . Integrating with respect to y gives that $v ( x , y ) = \alpha ( x )$ for some function $\alpha ( x )$ that depends only on x. 

Similarly, $\partial u / \partial y = 0$ . Hence by the Cauchy-Riemann equations $- \partial v / \partial x = 0$ . Integrating with respect to x gives that $v ( x , y ) = \beta ( y )$ for some function $\beta ( y )$ that depends only on y. 

Hence 

$$
v (x, y) = \alpha (x) = \beta (y).
$$

As $\alpha ( x )$ depends only on x and $\beta ( y )$ depends only on $y ,$ , this is only possible if both $\alpha ( x )$ and $\beta ( y )$ are constant. Hence $v ( x , y )$ is constant and it follows that $f$ is constant. 

## Solution 2.11

Suppose that $f ( x + i y ) = u ( x ) + i v ( y )$ where the real part depends only on $x$ and the imaginary part depends only on y. Then 

$$
\frac {\partial u}{\partial x} = u ^ {\prime} (x), \frac {\partial v}{\partial y} = v ^ {\prime} (y).
$$

By the Cauchy-Riemann equations, $u ^ { \prime } ( x ) = v ^ { \prime } ( y )$ . As the left-hand side of this equation depends only on x and the right-hand side depends only on $y ,$ we must have that 

$$
u ^ {\prime} (x) = v ^ {\prime} (y) = \lambda
$$

for some real constant λ. From $u ^ { \prime } ( x ) = \lambda$ we have that $u ( x ) = \lambda x + c _ { 1 }$ , for some constant $c _ { 1 } \in \mathbb { R }$ . From $v ^ { \prime } ( y ) = \lambda$ we have that $v ( y ) = \lambda y + c _ { 2 }$ for some constant $c _ { 2 } \in \mathbb { R }$ . Let $a = c _ { 1 } + i c _ { 2 }$ . Then $f ( z ) = \lambda z + a$ 

## Solution 2.12

Suppose that $f ( z ) = u ( x , y ) + i v ( x , y )$ and $2 u ( x , y ) + v ( x , y ) = 5$ . Partially diferentiating the latter expression with respect to x gives 

$$
2 \frac {\partial u}{\partial x} + \frac {\partial v}{\partial x} = 0
$$

and using the Cauchy-Riemann equations gives 

$$
2 \frac {\partial u}{\partial x} - \frac {\partial u}{\partial y} = 0.
$$

Similarly, partially diferentiating $2 u ( x , y ) + v ( x , y ) = 5$ with respect to y and using the Cauchy-Riemann equations gives 

$$
\frac {\partial u}{\partial x} + 2 \frac {\partial u}{\partial y} = 0.
$$

This gives us two simultaneous equations in $\partial u / \partial x$ and $\partial u / \partial y$ . Solving these equations gives 

$$
\frac {\partial u}{\partial x} = 0, \quad \frac {\partial u}{\partial y} = 0.
$$

From $\partial u / \partial x = 0$ it follows that $u ( x , y ) = \alpha ( y )$ , an arbitrary function of $y .$ From $\partial u / \partial y = 0$ it follows that $u ( x , y ) = \beta ( x )$ , an arbitrary function of x. This is only possible if u is constant. 

If u is constant then 

$$
0 = \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}
$$

(so that v depends only on $x )$ and 

$$
0 = \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

(so that v depends only on y). Hence v must also be constant. 

## 10. Solutions to Part 3

## Solution 3.1

Let $z _ { n } \in \mathbb { C }$ . Let 

$$
s _ {n} = \sum_ {k = 0} ^ {n} z _ {k}, x _ {n} = \sum_ {k = 0} ^ {n} \operatorname{Re} (z _ {k}), y _ {n} = \sum_ {k = 0} ^ {n} \operatorname{Im} (z _ {k})
$$

denote the partial sums of $z _ { n } , \ \mathrm { R e } ( z _ { n } ) , \ \mathrm { I m } ( z _ { n } )$ , respectively. Let $\begin{array} { r } { s = \sum _ { k = 0 } ^ { \infty } z _ { n } , \ x = } \end{array}$ $\begin{array} { r } { \sum _ { k = 0 } ^ { \infty } \operatorname { R e } ( z _ { k } ) , y = \sum _ { k = 0 } ^ { \infty } \operatorname { I m } ( z _ { k } ) } \end{array}$ , if these exist. 

Suppose that $\textstyle \sum _ { n = 0 } ^ { \infty } z _ { n }$ is convergent. Let $\varepsilon > 0$ . Then there exists N such that if $n \geq N$ we have $\left| s - s _ { n } \right| < \varepsilon .$ . As 

$$
\left| x - x _ {n} \right| \leq \left| s - s _ {n} \right| <   \varepsilon ,
$$

and 

$$
\left| y - y _ {n} \right| \leq \left| s - s _ {n} \right| <   \varepsilon
$$

(using the facts that $| \mathrm { R e } ( w ) | \leq | w |$ and $| \operatorname { I m } ( w ) | \leq | w |$ for any complex number w), provided $n \geq N$ , it follows that ${ \textstyle \sum _ { k = 0 } ^ { \infty } } \mathrm { R e } ( z _ { k } )$ and $\scriptstyle \sum _ { k = 0 } ^ { \infty } \operatorname { I m } ( z _ { k } )$ exist. 

PConversely, suppose that $\scriptstyle \sum _ { k = 0 } ^ { \infty } \operatorname { R e } ( z _ { k } )$ and $\scriptstyle \sum _ { k = 0 } ^ { \infty } \operatorname { I m } ( z _ { k } )$ exist. Let $\varepsilon > 0$ . Choose $N _ { 1 }$ such that if $n \geq N _ { 1 }$ then $| x - x _ { n } | < \varepsilon / 2$ . Choose $N _ { 2 }$ such that if $n \geq N _ { 2 }$ then $| y - y _ { n } | < \varepsilon / 2$ Then if $n \geq \operatorname* { m a x } \{ N _ { 1 } , N _ { 2 } \}$ we have that 

$$
\left| z - z _ {n} \right| \leq \left| x - x _ {n} \right| + \left| y - y _ {n} \right| <   \varepsilon .
$$

Hence $\textstyle \sum _ { k = 0 } ^ { \infty } z _ { k }$ converges. 

## Solution 3.2

Recall that a formula for the radius of convergence R of $\sum a _ { n } z ^ { n }$ is given by $1 / R \ =$ $\begin{array} { r } { \operatorname* { l i m } _ { n  \infty } | a _ { n + 1 } | / | a _ { n } | } \end{array}$ (if this limit exists). 

(i) Here $a _ { n } = 2 ^ { n } / n$ so that 

$$
{\frac {| a _ {n + 1} |}{| a _ {n} |}} = {\frac {2 ^ {n + 1}}{n + 1}} {\frac {n}{2 ^ {n}}} = {\frac {2 n}{n + 1}} \rightarrow 2 = {\frac {1}{R}}
$$

as $n \to \infty$ . Hence the radius of convergence is $R = 1 / 2$ 

(ii) Here $a _ { n } = 1 / n !$ so that 

$$
{\frac {| a _ {n + 1} |}{| a _ {n} |}} = {\frac {n !}{(n + 1) !}} = {\frac {1}{n + 1}} \rightarrow 0 = {\frac {1}{R}}
$$

${ \mathrm { a s ~ } } n \to \infty$ . Hence the radius of convergence is $R = \infty$ and the series converges for all $z \in \mathbb { C }$ 

(iii) Here $a _ { n } = n !$ so that 

$$
\frac {| a _ {n + 1} |}{| a _ {n} |} = \frac {(n + 1) !}{n !} = n \rightarrow \infty = \frac {1}{R}
$$

as $n  \infty$ . Hence the radius of convergence is $R = 0$ and the series converges for $z = 0 \ \mathrm { o n l y } .$ 

(iv) Here $a _ { n } = n ^ { p }$ so that 

$$
\frac {| a _ {n + 1} |}{| a _ {n} |} = \frac {(n + 1) ^ {p}}{n ^ {p}} = \left(\frac {n + 1}{n}\right) ^ {p} \rightarrow 1 ^ {p} = 1 = \frac {1}{R}
$$

as $n \to \infty$ . Hence the radius of convergence is $R = 1$ 

## Solution 3.3

To see that the expression in Proposition 3.2.2(i) does not converge, note that 

$$
\left| \frac {a _ {n + 1}}{a _ {n}} \right| = \left\{ \begin{array}{l} \frac {2 ^ {n}}{3 ^ {n + 1}} \text {if n is even,} \\ \frac {3 ^ {n}}{2 ^ {n + 1}} \text {if n is odd.} \end{array} \right.
$$

Hence lim $_ { 1 n  \infty } | a _ { n + 1 } / a _ { n } | = 0$ if we let $n \to \infty$ through the subsequence of even values of n but lim $\mathfrak { i } _ { n  \infty } | a _ { n + 1 } / a _ { n } | = \infty$ if we let $n \to \infty$ through the subsequence of odd values of n. Hence li $\begin{array} { r } { \operatorname* { m } _ { n  \infty } \vert a _ { n + 1 } / a _ { n } \vert } \end{array}$ does not exist. 

To see that the expression in Proposition 3.2.2(ii) does not converge, note that 

$$
| a _ {n} | ^ {1 / n} = \left\{ \begin{array}{l l} 1 / 2 \text {   if   } n \text {   is   even }, \\ 1 / 3 \text {   if   } n \text {   is   odd }. \end{array} \right.
$$

Hence lim $_ { \cdot n  \infty } | a _ { n + 1 } / a _ { n } |$ does not exist. 

Note, however, that $a _ { n } \leq 1 / 2 ^ { n }$ for all n. Hence 

$$
\left| \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} \right| \leq \left| \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \right| \leq \sum_ {n = 0} ^ {\infty} \left| \frac {z}{2} \right| ^ {n},
$$

which converges provided that $| z / 2 | < 1$ , i.e. $\mathrm { i f ~ } | z | < 2$ . Hence, by the comparison test, $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ converges for $| z | < 2$ 

## Solution 3.4

(i) We know that for $| z | < 1$ 

$$
\sum_ {n = 0} ^ {\infty} z ^ {n} = \frac {1}{1 - z}
$$

(this is the sum of a geometric progression). Hence 

$$
\left(\frac {1}{1 - z}\right) ^ {2} = \left(\frac {1}{1 - z}\right) \left(\frac {1}{1 - z}\right) = \left(\sum_ {n = 0} ^ {\infty} z ^ {n}\right) \left(\sum_ {n = 0} ^ {\infty} z ^ {n}\right).
$$

Using Proposition 3.1.2 we can easily see that the coeficient of $z ^ { n - 1 }$ in the above product is equal to n. Hence 

$$
\left(\frac {1}{1 - z}\right) ^ {2} = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1}.
$$

(ii) Using Proposition 3.1.2 we see that 

$$
\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \sum_ {n = 0} ^ {\infty} \frac {w ^ {n}}{n !} = \sum_ {n = 0} ^ {\infty} c _ {n}
$$

where 

$$
c _ {n} = \sum_ {r = 0} ^ {n} \frac {1}{r ! (n - r) !} z ^ {r} w ^ {n - r}.
$$

The claimed result follows by noting that 

$$
c _ {n} = \frac {1}{n !} \sum_ {r = 0} ^ {n} \binom{n}{r} z ^ {r} w ^ {n - r} = \frac {1}{n !} (z + w) ^ {n}
$$

by the Binomial Theorem. 

## Solution 3.5

Let $\textstyle f ( z ) = \sum _ { n = 0 } ^ { \infty } z ^ { n }$ . Then $f ( z )$ defines a power series with radius of convergence 1. Moreover, $f ( z ) = 1 / ( 1 - z )$ by summing the geometric progression. 

By Theorem 3.3.2 we can diferentiate $\textstyle \sum _ { n = 0 } ^ { \infty } z ^ { n } = 1 / ( 1 - z )$ k-times and obtain a power series that converges for $| z | < 1$ P. We obtain, for each $k \geq 1$ 

$$
\sum_ {n = k - 1} ^ {\infty} n (n - 1) \dots (n - (k - 2)) z ^ {n - (k - 1)} = (k - 1)! (1 - z) ^ {- k}
$$

for $| z | < 1$ . Dividing both sides by $( k - 1 ) !$ gives the result. 

## Solution 3.6

(i) We have that $e ^ { i z } = \cos z + i \sin z$ and $e ^ { - i z } = \cos z - i$ sin z. Adding these expressions gives 2 cos $z = e ^ { i z } + e ^ { i z }$ so that cos $z = ( e ^ { i z } + e ^ { - i z } ) / 2$ 

(ii) Subtracting the above expressions for $e ^ { i z }$ and $e ^ { - i z }$ gives 2i sin $z = e ^ { i z } - e ^ { - i z }$ so that sin $z = ( e ^ { i z } - e ^ { - i z } ) / 2 i$ 

(iii) It is easier to start with the right-hand side: 

$$
\begin{array}{r l} & {\sin z \cos w + \cos z \sin w} \\ {=} & {\frac {1}{4 i} (e ^ {i z} - e ^ {- i z}) (e ^ {i w} + e ^ {- i w}) + \frac {1}{4 i} (e ^ {i z} + e ^ {- i z}) (e ^ {i w} - e ^ {- i w})} \\ {=} & {\frac {1}{2 i} \left(e ^ {i (z + w)} - e ^ {- i (z + w)}\right)} \\ {=} & {\sin (z + w).} \end{array}
$$

(iv) Similarly, 

$$
\begin{array}{r l} & {\cos z \cos w - \sin z \sin w} \\ & {= \frac {1}{4} (e ^ {i z} + e ^ {- i z}) (e ^ {i w} + e ^ {- i w}) - \frac {1}{4 i ^ {2}} (e ^ {i z} - e ^ {- i z}) (e ^ {i w} - e ^ {- i w})} \\ & {= \frac {1}{2} \left(e ^ {i (z + w)} + e ^ {- i (z + w)}\right)} \\ & {= \cos (z + w).} \end{array}
$$

Solution 3.7 

(i) We have 

$$
\begin{array}{r c l} \sin z & = & \sin (x + i y) \\ & = & \frac {1}{2 i} \left(e ^ {i (x + i y)} - e ^ {- i (x + i y)}\right) \\ & = & \frac {1}{2 i} (e ^ {i x} e ^ {- y} - e ^ {- i x} e ^ {y}) \\ & = & \frac {1}{2 i} ((e ^ {- y} \cos x - e ^ {y} \cos x) + i (e ^ {- y} \sin x + e ^ {y} \sin x)) \\ & = & \left(\frac {e ^ {- y} \sin x + e ^ {y} \sin x}{2}\right) + i \left(\frac {e ^ {y} \cos x - e ^ {- y} \cos x}{2}\right) \\ & = & \sin x \cosh y + i \cos x \sinh y. \end{array}
$$

Hence the real and imaginary parts of sin z are $u ( x , y ) = \sin { x } \cosh y$ and $v ( x , y ) =$ cos x sinh y, respectively. 

Now 

$$
{\frac {\partial u}{\partial x}} = \cos x \cosh y, {\frac {\partial v}{\partial y}} = \cos x \cosh y,
$$

and 

$$
{\frac {\partial u}{\partial y}} = \sin x \sinh y, {\frac {\partial v}{\partial x}} = - \sin x \sinh y,
$$

so that the Cauchy-Riemann equations are satisfied. 

(ii) Here we have that 

$$
\begin{array}{r c l} \cos z & = & \cos (x + i y) \\ & = & \frac {1}{2} \left(e ^ {i (x + i y)} + e ^ {- i (x + i y)}\right) \\ & = & \frac {1}{2} (e ^ {i x} e ^ {- y} + e ^ {- i x} e ^ {y}) \\ & = & \frac {1}{2} ((e ^ {- y} \cos x + e ^ {y} \cos x) + i (e ^ {- y} \sin x - e ^ {y} \sin x)) \\ & = & \cos x \cosh y - i \sin x \sinh y. \end{array}
$$

Hence the real and imaginary parts of cos z are u(x, y) = cos x cosh y and $v ( x , y ) =$ sin x sinh y, respectively. 

Now 

$$
{\frac {\partial u}{\partial x}} = - \sin x \cosh y, {\frac {\partial v}{\partial y}} = - \sin x \cosh y,
$$

and 

$$
{\frac {\partial u}{\partial y}} = \cos x \sinh y, {\frac {\partial v}{\partial x}} = - \cos x \sinh y,
$$

so that the Cauchy-Riemann equations are satisfied. 

Alternatively, one could note that 

$$
{ \begin{array}{l l l} {\cos z} & {=} & {\sin \left(z + \frac {\pi}{2}\right)} \\ & {=} & {\sin \left(x + \frac {\pi}{2}\right) \cosh y + i \cos \left(x + \frac {\pi}{2}\right) \sinh y} \\ & {=} & {\cos x \cosh y - i \sin x \sinh y.} \end{array} }
$$

(iii) Here we have that 

$$
\begin{array}{r c l} \sinh z & = & \sinh (x + i y) \\ & = & \frac {1}{2} \left(e ^ {x + i y} - e ^ {- (x + i y)}\right) \\ & = & \frac {1}{2} (e ^ {x} e ^ {i y} - e ^ {- x} e ^ {- i y}) \\ & = & \frac {1}{2} ((e ^ {x} \cos y - e ^ {- x} \cos y) + i (e ^ {x} \sin y + e ^ {- x} \sin y)) \\ & = & \sinh x \cos y + i \cosh x \sin y. \end{array}
$$

Hence the real and imaginary parts of sinh z are $u ( x , y ) = \sinh x \cos y$ and $v ( x , y ) =$ cosh x sin y, respectively. 

Now 

$$
{\frac {\partial u}{\partial x}} = \cosh x \cos y, {\frac {\partial v}{\partial y}} = \cosh x \cos y,
$$

and 

$$
{\frac {\partial u}{\partial y}} = - \sinh x \sin y, {\frac {\partial v}{\partial x}} = \sinh x \sin y,
$$

so that the Cauchy-Riemann equations are satisfied. 

(One can also argue, assuming the results of (i), by using the fact that sinh $z =$ i sin iz.) 

(iv) Here we have that 

$$
\begin{array}{r c l} \cosh z & = & \cosh (x + i y) \\ & = & \frac {1}{2} \left(e ^ {x + i y} + e ^ {- (x + i y)}\right) \\ & = & \frac {1}{2} (e ^ {x} e ^ {i y} + e ^ {- x} e ^ {- i y}) \\ & = & \frac {1}{2} ((e ^ {x} \cos y + e ^ {- x} \cos y) + i (e ^ {x} \sin y - e ^ {- x} \sin y)) \\ & = & \cosh x \cos y + i \sinh x \sin y. \end{array}
$$

Hence the real and imaginary parts of cosh z are $u ( x , y ) = \cosh x \cos y$ and $v ( x , y ) =$ sinh x sin y, respectively. 

Now 

$$
{\frac {\partial u}{\partial x}} = \sinh x \cos y, {\frac {\partial v}{\partial y}} = \sinh x \cos y,
$$

and 

$$
{\frac {\partial u}{\partial y}} = - \cosh x \sin y, {\frac {\partial v}{\partial x}} = \cosh x \sin y,
$$

so that the Cauchy-Riemann equations are satisfied. 

(Alternatively, using the results of (ii), one can use the fact that cosh $z = \cos i z$ to derive this.) 

## Solution 3.8

(i) A complex-valued function takes real values if and only its imaginary part equals 0. 

For exp z: note that if $z = x + i y$ then 

$$
e ^ {z} = e ^ {x} \cos y + i e ^ {x} \sin y
$$

and this is real if and only $e ^ { x }$ sin $y = 0$ . As $e ^ { x } > 0$ for all $x \in \mathbb { R }$ , this is zero if and only if sin $y = 0 ,$ i.e. $y = k \pi , k \in \mathbb { Z }$ 

Using the results of the previous exercise, sin z is real if and only if cos x sinh $y = 0 ,$ i.e. either $\begin{array} { r } { x = { \frac { \pi } { 2 } } + k \pi , k \in \mathbb { Z } \ \mathrm { o r } \ y = 0 } \end{array}$ 

Similarly, the imaginary part of cos z is  sin x sinh y and this equals zero if and only ${ \mathrm { i f ~ } } x = k \pi , k \in \mathbb { Z } , { \mathrm { o r ~ } } y = 0$ 

The imaginary part of cosh z is sinh x sin y and this equals zero if and only if $x = 0$ or $y = k \pi , k \in \mathbb { Z }$ 

The imaginary part of sinh z is cosh x sin y and this equals zero if and only if $y = k \pi$ 2 $k \in \mathbb { Z }$ (as cosh $x > 0$ for all $x \in \mathbb { R } )$ . 

(ii) A complex-valued function takes purely imaginary values if and only if its real part is zero. 

Now $e ^ { z } = e ^ { x } \cos y + i e ^ { x }$ sin y has zero real part if and only if $e ^ { x } \cos y \ = \ 0$ , i.e. if cos $y = 0$ . Hence $e ^ { z }$ takes purely imaginary values when $\begin{array} { r } { y = \frac { \pi } { 2 } + k \pi , k \in \mathbb { Z } . } \end{array}$ 

The real part of sin z is sin x cosh y and this equals zero if and only if sin $x = 0 ,$ i.e. $x = k \pi , k \in \mathbb { Z } .$ 

The real part of cos z is cos x cosh y and this equals zero if and only if cos x = 0, i.e. $\begin{array} { r } { x = \frac { \pi } { 2 } + k \pi , k \in \mathbb { Z } . } \end{array}$ 

The real part of sinh z is sinh x cos y and this equals zero if and only if either $x = 0$ or $\begin{array} { r } { y = \frac { \pi } { 2 } + k \pi , k \in \mathbb { Z } . } \end{array}$ 

The real part of cosh z is cosh x cos y and this equals zero if and only if $\begin{array} { r } { y = \frac { \pi } { 2 } + k \pi } \end{array}$ 2 $k \in \mathbb { Z }$ 

## Solution 3.9

Let $z = x + i y$ . Then sin $z = 0$ if and only if both the real parts and imaginary parts of sin z are equal to 0. This happens if and only if sin x cosh y = 0 and cos x sinh $y = 0$ . We know cosh $y > 0$ for all $y \in \mathbb { R }$ so the first equation gives $x = k \pi , k \in \mathbb { Z }$ . Now cos $k \pi = ( - 1 ) ^ { k }$ so the second equation gives sinh y = 0, i.e. $y = 0$ . Thus the solutions to sin $z = 0 { \mathrm { ~ a r e ~ } } z = k \pi$ 2 $k \in \mathbb { Z }$ 

For cos z, we note that the real part of cos z is cos x cosh y and the imaginary part is sin x sinh y. Now cos x cosh $y = 0$ implies cos $x = 0$ so that $x = ( k + 1 / 2 ) \pi , k \in \mathbb { Z } .$ As sin $. ( k + 1 / 2 ) \pi = ( - 1 ) ^ { k }$ , it follows that the second equation gives sinh $y = 0$ , i.e. $y = 0$ Hence the solutions to cos $z = 0 \ \mathrm { a r e } \ z = ( k + 1 / 2 ) \pi , k \in \mathbb { Z }$ 

## Solution 3.10

(i) Let $z = x + i y$ and suppose that $1 + e ^ { z } = 0$ . Then 

$$
e ^ {z} = e ^ {x} \cos y + i e ^ {x} \sin y = - 1.
$$

Comparing real and imaginary parts we have that $e ^ { x }$ cos $y = - 1$ and $e ^ { x }$ sin $y = 0$ . As $e ^ { x } > 0$ for all $x \in \mathbb { R }$ the second equation gives that sin $y = 0 , \mathrm { i . e . } y = k \pi , k \in \mathbb { Z } .$ Substituting this into the first equation gives $( - 1 ) ^ { k } e ^ { x } = - 1$ . When k is even this gives $e ^ { x } = - 1$ which has no real solutions. When k is odd this gives $e ^ { x } = 1 , { \mathrm { i . e . ~ } } x = 0$ Hence the solutions are $z = ( 2 k + 1 ) \pi i , k \in \mathbb { Z }$ 

(ii) Let $z = x + i y$ and suppose that $1 + i - e ^ { z } = 0$ . Then 

$$
e ^ {z} = e ^ {x} \cos y + i e ^ {x} \sin y = 1 + i
$$

and comparing real and imaginary parts gives 

$$
e ^ {x} \cos y = 1, e ^ {x} \sin y = 1.
$$

As $e ^ { x } \mathrm { ~ > ~ } 0$ for $x \in \mathbb { R } .$ , it follows that cos y = sin y, i.e. either $y = \pi / 4 + 2 k \pi$ or $y = 5 \pi / 4 + 2 k \pi , k \in \mathbb { Z }$ . In the first case, $\cos ( \pi / 4 + 2 k \pi ) = \sin ( \pi / 4 + 2 k \pi ) = 1 / \sqrt { 2 }$ and so we have $e ^ { x } = { \sqrt { 2 } } ;$ hence $x = \log { \sqrt { 2 } }$ . In the second case, $\cos ( 5 \pi / 4 + 2 k \pi ) =$ $\sin ( 5 \pi / 4 + 2 k \pi ) = - 1 / \sqrt { 2 }$ so that $e ^ { x } = - { \sqrt { 2 } } .$ which has no real solutions. Hence $z = \log \sqrt { 2 } + i ( \pi / 4 + 2 k \pi ) , k \in \mathbb { Z }$ 

## Solution 3.11

(i) Write $z = x + i y$ . Suppose that sin $1 ( z + p ) = \sin z$ for all $z \in \mathbb { C }$ , for some $p \in \mathbb { C }$ Putting $z = 0$ we get sin $p = \sin 0 = 0 .$ , so that $p = k \pi , k \in \mathbb { Z }$ . Now 

$$
\begin{array}{r c l} \sin (z + n \pi) & = & \sin (z + (n - 1) \pi + \pi) \\ & = & \sin (z + (n - 1) \pi) \cos \pi + \cos (z + (n - 1) \pi) \sin \pi \\ & = & - \sin (z + (n - 1) \pi). \end{array}
$$

Continuing inductively, we see that $\sin ( z + n \pi ) = ( - 1 ) ^ { n } \sin z$ . Hence sin $( z + n \pi ) =$ sin z if and only if n is even. Hence the periods of sin are $p = 2 \pi n , n \in \mathbb { Z } .$ 

(ii) Suppose that exp $( z + p ) = \exp { z }$ for all $z \in \mathbb { C }$ . Putting $z = 0$ gives exp $p = \exp 0 = 1$ Put $p = x + i y$ . Then 

$$
\exp p = e ^ {x} \cos y + i e ^ {x} \sin y = 1
$$

and comparing real and imaginary parts gives $e ^ { x } \cos y = 1 , e ^ { x } \sin y = 0$ . As $e ^ { x } > 0$ for all $x \in \mathbb { R }$ , the second equation gives sin $y = 0 , \mathrm { i . e . } y = n \pi , n \in \mathbb { Z }$ . The first equation then gives $( - 1 ) ^ { n } e ^ { x } = 1$ . When n is odd this has no real solutions. When n is even this gives $e ^ { x } = 1 , { \mathrm { i . e . ~ } } x = 0$ . Hence the periods of exp are 2nπi, $n \in \mathbb { Z }$ 

## Solution 3.12

Let $z _ { 1 } = r _ { 1 } e ^ { i \theta _ { 1 } } , z _ { 2 } = r _ { 2 } e ^ { i \theta _ { 2 } } \in \mathbb { C } \setminus \{ 0 \}$ . We choose $\theta _ { 1 } , \theta _ { 2 } \in ( - \pi , \pi ]$ to be the principal value of the arguments of $z _ { 1 } , z _ { 2 }$ . Hence 

$$
\mathrm{Log} z _ {1} = \ln r _ {1} + i \theta_ {1}, \mathrm{Log} z _ {2} = \ln r _ {2} + i \theta_ {2}.
$$

Then 

$$
z _ {1} z _ {2} = r _ {1} e ^ {i \theta_ {1}} r _ {2} e ^ {i \theta_ {2}} = r _ {1} r _ {2} e ^ {i (\theta_ {1} + \theta_ {2})}
$$

so that $z _ { 1 } z _ { 2 }$ has argument $\theta _ { 1 } + \theta _ { 2 }$ . However, $\theta _ { 1 } + \theta _ { 2 } \in \left( - 2 \pi , 2 \pi \right]$ and is not necessarily a principle value of the argument for $z _ { 1 } z _ { 2 }$ . However, by adding or subtracting $2 \pi$ to $\theta _ { 1 } + \theta _ { 2 }$ we can obtain the principal value of the argument of $z _ { 1 } z _ { 2 }$ . Thus 

$$
\begin{array}{r c l} \mathrm{Log} z _ {1} z _ {2} & = & \ln r _ {1} r _ {2} + i (\theta_ {1} + \theta_ {2} + 2 \pi n) \\ & = & \mathrm{Log} z _ {1} + \mathrm{Log} z _ {2} + 2 \pi n \end{array}
$$

for some integer $n \in \{ - 1 , 0 , 1 \}$ 

For example, take $z _ { 1 } = z _ { 2 } = - 1 + i$ . Then $| z _ { 1 } | = | z _ { 2 } | = \sqrt { 2 }$ and $\mathrm { A r g } z _ { 1 } = \mathrm { A r g } z _ { 2 } = 3 \pi / 4$ Moreover $z _ { 1 } z _ { 2 } = - 2 i$ and the principal value of the argument of $z _ { 1 } z _ { 2 } \ \mathrm { i s } \ - \pi / 2$ . Hence 

$$
\mathrm{Log} z _ {1} = \mathrm{Log} z _ {2} = \ln {\sqrt {2}} + \frac {3 \pi i}{4}, \mathrm{Log} z _ {1} z _ {2} = \ln 2 - \frac {\pi i}{2}
$$

so that 

$$
\mathrm{Log} z _ {1} + \mathrm{Log} z _ {2} = \ln 2 + \frac {3 \pi i}{2}.
$$

Hence 

$$
\mathrm{Log} z _ {1} z _ {2} = \mathrm{Log} z _ {1} + \mathrm{Log} z _ {2} - 2 \pi i.
$$

(Any two complex numbers $z _ { 1 } , z _ { 2 }$ where the principal values of the arguments of $z _ { 1 } , z _ { 2 }$ add to either more than π or less than $- \pi$ will also work.) 

## Solution 3.13

Take $b = z = i .$ Then $| i | = 1 , \arg i = \pi / 2 + 2 n \pi$ and the principal value of the argument is $\pi / 2$ . Hence 

$$
\begin{array}{r c l} \operatorname{Log} (i) & = & \ln (1) + i \frac {\pi}{2} = i \frac {\pi}{2} \\ \log (i) & = & \ln (1) + i \left(\frac {\pi}{2} + 2 n \pi\right) = i \left(\frac {\pi}{2} + 2 n \pi\right). \end{array}
$$

Hence 

$$
i ^ {i} = \exp (i \log i) = \exp \left(\frac {- \pi}{2}\right)
$$

and the subsidiary values are 

$$
\exp (i \log i) = \exp \left(\frac {- \pi}{2} + 2 n \pi\right).
$$

## Solution 3.14

(i) Using Proposition 3.2.2(i), the radius of convergence of this power series is given by 

$$
\frac {1}{R} = \lim _ {n \rightarrow \infty} \left| \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1) (\alpha - n)}{(n + 1) !} \frac {n !}{\alpha (\alpha - 1) \cdots (\alpha - n + 1)} \right|,
$$

if this limit exists. Note that 

$$
\lim _ {n \to \infty} \left| \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1) (\alpha - n)}{(n + 1) !} \frac {n !}{\alpha (\alpha - 1) \cdots (\alpha - n + 1)} \right| = \lim _ {n \to \infty} \left| \frac {\alpha - n}{n + 1} \right| = 1
$$

Hence the power series has radius of convergence $R = 1$ 

(ii) Recall from Theorem 3.3.2 that a power series is holomorphic on its disc of convergence and can be diferentiated term by term. Hence for $| z | < 1$ we have 

$$
f ^ {\prime} (z) = \alpha + \alpha (\alpha - 1) z + \frac {\alpha (\alpha - 1) (\alpha - 2)}{2 !} z ^ {2} + \dots + \frac {\alpha (\alpha - 1) (\alpha - 2) \cdots (\alpha - n)}{n !} z ^ {n} + \dots .
$$

Multiply this by $1 + z$ . Using Proposition 3.1.2 we see that the coeficient of $z ^ { n }$ for $n \geq 1 \mathrm { ~ i n ~ } ( 1 + z ) f ^ { \prime } ( z )$ is given by 

$$
\frac {\alpha (\alpha - 1) (\alpha - 2) \cdots (\alpha - (n - 1)) (\alpha - n)}{n !} + \frac {\alpha (\alpha - 1) (\alpha - 2) \cdots (\alpha - (n - 1))}{(n - 1) !}
$$

which can be rearranged to 

$$
\frac {\alpha (\alpha - 1) (\alpha - 2) \cdots (\alpha - (n - 1))}{(n - 1) !} \left(\frac {\alpha - n}{n} + 1\right) = \frac {\alpha^ {2} (\alpha - 1) (\alpha - 2) \cdots (\alpha - (n - 1))}{n !},
$$

which is α times the coeficient of $z ^ { n }$ in the power series $f ( z )$ . Clearly the constant term of $( 1 + z ) f ^ { \prime } ( z )$ is α. Hence $( 1 + z ) f ^ { \prime } ( z ) = \alpha f ( z )$ for $| z | < 1$ 

(iii) Let $g ( z ) = f ( z ) / ( 1 + z ) ^ { \alpha }$ . Then for $| z | < 1$ we have that 

$$
g ^ {\prime} (z) = \frac {(1 + z) ^ {\alpha} f ^ {\prime} (z) - \alpha (1 + z) ^ {\alpha - 1} f (z)}{(1 + z) ^ {2 \alpha}} = 0,
$$

using (ii). Hence $g ^ { \prime } ( z ) = 0$ on $\{ z \in \mathbb { C } \mid | z | < 1 \}$ . By Lemma 3.4.1 we have that $g ( z )$ is equal to a constant on $\{ z \in \mathbb { C } \mid | z | < 1 \}$ . Noting that $g ( 0 ) = 1$ we have that $g ( z ) = 1$ for all z with $| z | < 1$ . Hence $f ^ { \prime } ( z ) = ( 1 + z ) ^ { \alpha }$ for $| z | < 1$ 

## 11. Solutions to Part 4

## Solution 4.1

(i) We have $\gamma ( t ) = e ^ { - i t } = \cos t - i \sin t , 0 \leq t \leq \pi$ , so the path is the semicircle of radius 1 centre 0 that starts at 1 and travels clockwise to 1. See Figure 11.1(i). 

(ii) Here $\gamma ( t ) = x ( t ) + i y ( t ) , x ( t ) = 1 + 2 \cos t , y ( t ) = 1 + 2 \sin t , 0 \leq t \leq 2 \pi$ . Hence $( x - 1 ) ^ { 2 } + ( y - 1 ) ^ { 2 } = 2 ^ { 2 } , { \mathrm { i . e . ~ } } \gamma$ is the circle centred at 1 + i with radius 2, where we start at $2 + i$ and travel anticlockwise. See Figure 11.1(ii). 

(iii) Here $\gamma ( t ) = x ( t ) + i y ( t )$ where $x ( t ) = t , y ( t ) =$ cosh $t , - 1 \leq t \leq 1$ , i.e. y = cosh x. <sup>Hence</sup> <sup>γ</sup> <sup>describes</sup> <sup>the</sup> <sup>piece</sup> <sup>of</sup> <sup>the</sup> <sup>graph</sup> <sup>of</sup> <sup>cosh</sup> <sup>from</sup> −<sup>1</sup> <sup>to</sup> <sup>1.</sup> <sup>See</sup> <sup>Figure</sup> <sup>11.1(iii).</sup> 

(iv) Here $\gamma ( t ) = x ( t ) + i y ( t )$ where $x ( t ) = \cosh t , y ( t ) = \sinh t , - 1 \leq t \leq 1$ . Hence $x ( t ) ^ { 2 } -$ $y ( t ) ^ { 2 } = \cosh ^ { 2 } t - \sinh ^ { 2 } t = 1$ , i.e. γ describes a hyperbola from (cosh( 1), sinh( 1)) to (cosh(1), sinh(1)). See Figure 11.1(iv). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/97581c7b748cd7066183265e0d6aa30d2094bee79b302ccd41cb60f1d3c2052b.jpg)



(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/16a0cbc587eef76503493099c8aa1f9d8011cdb3f1a92a8460707bd1d1874db8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/6adcae43e9dcd3a7b812eb3aa9844684a82a04fe0f365747d3b470e2e1be7c4f.jpg)



(iii)



(ii)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/f56ea4efc26963c2aa0177e3b4b50a203d8921e3e0ba85b98783b0b8ef01e1db.jpg)



(iv)



Figure 11.1: See Solution 4.1.


Solution 4.2 

Let $f ( z ) = x - y + i x ^ { 2 }$ where $z = x + i y$ 

(i) The straight line from 0 to $1 + i$ has parametrisation $\gamma ( t ) = t + i t , 0 \leq t \leq 1$ . Here $\gamma ^ { \prime } ( t ) = 1 + i$ and $f ( \gamma ( t ) ) = t - t + i t ^ { 2 } = i t ^ { 2 }$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} x - y + i x ^ {2} & = & \int_ {0} ^ {1} i t ^ {2} (1 + i) d t \\ & = & \int_ {0} ^ {1} - t ^ {2} + i t ^ {2} d t \\ & = & \left[ \frac {- 1}{3} t ^ {3} + \frac {i}{3} t ^ {3} \right] _ {0} ^ {1} \\ & = & \frac {- 1}{3} + \frac {i}{3}. \end{array}
$$

(ii) The imaginary axis from 0 to $i$ has parametrisation $\gamma ( t ) = i t , 0 \leq t \leq 1$ . Here $\gamma ^ { \prime } ( t ) = i$ and $f ( \gamma ( t ) ) = - t$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} x - y + i x ^ {2} & = & \int_ {0} ^ {1} - i t d t \\ & = & \left[ \frac {- i t ^ {2}}{2} \right] _ {0} ^ {1} \\ & = & \frac {- i}{2}. \end{array}
$$

(iii) The line parallel to the real axis from i to $1 + i$ has parametrisation $\gamma ( t ) = t + i ;$ $0 \leq t \leq 1$ . Here $\gamma ^ { \prime } ( t ) = 1$ and $f ( \gamma ( t ) ) = t - 1 + i t ^ { 2 }$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} x - y + i x ^ {2} & = & \int_ {0} ^ {1} (t - 1 + i t ^ {2}) d t \\ & = & \left[ \frac {t ^ {2}}{2} - t + \frac {i t ^ {3}}{3} \right] _ {0} ^ {1} \\ & = & \frac {- 1}{2} + \frac {i}{3}. \end{array}
$$

## Solution 4.3

The path $\gamma _ { 1 }$ is the circle of radius $^ { 2 , }$ centre 2, described anticlockwise. The path $\gamma _ { 2 }$ is the arc of the circle of radius 1, centre $i ,$ from $i + 1$ to $0 ,$ , described clockwise. 

(i) Let $f ( z ) = 1 / ( z - 2 )$ . Note that 

$$
f (\gamma_ {1} (t)) = \frac {1}{2 e ^ {i t}}
$$

and 

$$
\gamma_ {1} ^ {\prime} (t) = 2 i e ^ {i t}.
$$

Hence 

$$
\int_ {\gamma_ {1}} \frac {d z}{z - 2} = \int_ {0} ^ {2 \pi} \frac {1}{2 e ^ {i t}} 2 i e ^ {i t} d t = 2 \pi i.
$$

(ii) Let $f ( z ) = 1 / ( z - i ) ^ { 3 }$ . Note that 

$$
f (\gamma_ {2} (t)) = \frac {1}{e ^ {- 3 i t}}
$$

and 

$$
\gamma_ {2} ^ {\prime} (t) = - i e ^ {- i t}.
$$

Hence 

$$
\int_ {\gamma_ {2}} \frac {d z}{(z - i) ^ {3}} = \int_ {0} ^ {\pi / 2} \frac {1}{e ^ {- 3 i t}} (- i e ^ {- i t}) d t = - i \int_ {0} ^ {\pi / 2} e ^ {2 i t} d t = \frac {- i}{2 i} \left[ e ^ {2 i t} \right] _ {0} ^ {\pi / 2} = 1.
$$

## Solution 4.4

Let γ denote the path determined by the circle with centre 1 and radius 1 described once anti-clockwise and starting from the point 2. Then $\gamma$ has parametrisation $\gamma ( t ) = 1 + e ^ { i t } =$ $1 + \cos t + i \sin t , 0 \leq t \leq 2 \pi$ . Here $\gamma ^ { \prime } ( t ) = i e ^ { i t }$ . Note that 

$$
f (\gamma (t)) = | \gamma (t) | ^ {2} = (1 + e ^ {i t}) (1 + e ^ {- i t}) = 2 + e ^ {i t} + e ^ {- i t}
$$

where we have used the fact that $| z | ^ { 2 } = z \bar { z }$ for $z \in \mathbb { C }$ .Hence 

$$
\begin{array}{r c l} \int_ {\gamma} f (z) d z & = & \int_ {0} ^ {2 \pi} f (\gamma (t)) \gamma^ {\prime} (t) d t \\ & = & \int_ {0} ^ {2 \pi} (2 + e ^ {i t} + e ^ {- i t}) i e ^ {i t} d t \\ & = & \int_ {0} ^ {2 \pi} 2 i e ^ {i t} + i e ^ {2 i t} + i d t \\ & = & 2 e ^ {i t} + \frac {1}{2} e ^ {2 i t} + i t \bigg | _ {0} ^ {2 \pi} \\ & = & 2 \pi i. \end{array}
$$

(Alternatively, we could have written $\gamma ( t ) = 1 + \cos t + i \sin t )$ and the n write $f ( \gamma ( t ) ) =$ $( 1 + \cos t ) ^ { 2 } + \sin ^ { 2 } = 2 ( 1 +$ cos t) and $\gamma ^ { \prime } ( t ) = - \sin t + i \cos t$ . We can then use standard trig integrals to calculate $\begin{array} { r } { \int _ { 0 } ^ { 2 \pi } 2 ( 1 + \cos t ) ( - \sin t + i \cos t ) d t . ) } \end{array}$ 

## Solution 4.5

(i) We want to find a function F such that $F ^ { \prime } ( z ) = f ( z )$ . We know that diferentiation for complex functions obeys the same rules (chain rule, product rule, etc) as for real functions, so we first find an anti-derivative for the real function $f ( x ) = x ^ { 2 }$ sin x. Note that by integration by parts we have 

$$
\begin{array}{r c l} \int x ^ {2} \sin x d x & = & - x ^ {2} \cos x + \int 2 x \cos x d x \\ & = & - x ^ {2} \cos x + 2 x \sin x - \int 2 \sin x d x \\ & = & - x ^ {2} \cos x + 2 x \sin x + 2 \cos x. \end{array}
$$

Let $F ( z ) = - z ^ { 2 } \cos z + 2 z \sin z + 2 \cos z$ . Then clearly F is defined on C and one can check that $F ^ { \prime } ( z ) = z ^ { 2 }$ sin z. 

Hence, by the Fundamental Theorem of Contour Integration (Theorem 4.3.3), if $\gamma$ is any smooth path from 0 to i then 

$$
\begin{array}{r c l} \int_ {\gamma} f = F (i) - F (0) & = & - i ^ {2} \cos i + 2 i \sin i + 2 \cos i - 2 \cos 0 \\ & = & 3 \cosh 1 - 2 \sinh 1 - 2. \end{array}
$$

(ii) Again, let us first find an anti-derivative for $f ( x ) = x e ^ { i x }$ . Integrating by parts gives 

$$
\begin{array}{r c l} \int x e ^ {i x} d x & = & - i x e ^ {i x} + \int i e ^ {i x} d x \\ & = & - i x e ^ {i x} + e ^ {i x} \end{array}
$$

(noting that $1 / i = - i )$ . Hence $F ( z ) = - i z e ^ { i z } + e ^ { i z }$ is an anti-derivative for $f .$ . Hence $\operatorname { i f } \gamma$ is any smooth path from 0 to i then 

$$
\int_ {\gamma} f = F (i) - F (0) = (- i ^ {2} e ^ {- 1} + e ^ {- 1}) - (0 + 1) = 2 e ^ {- 1} - 1.
$$

## Solution 4.6

(i) The contour $\gamma$ that goes vertically from 0 to i and then horizontally from i to $1 + i$ is the sum of the two paths 

$$
\begin{array}{r c l} \gamma_ {1} (t) & = & i t, 0 \leq t \leq 1, \\ \gamma_ {2} (t) & = & t + i, 0 \leq t \leq 1. \end{array}
$$

Note that $| \gamma _ { 1 } ( t ) | ^ { 2 } = t ^ { 2 } , \gamma ^ { \prime } ( t ) = i , | \gamma _ { 2 } ( t ) | ^ { 2 } = t ^ { 2 } + 1 , \gamma ^ { \prime } ( t ) = 1$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} | z | ^ {2} d z & = & \int_ {\gamma_ {1}} | z | ^ {2} d z + \int_ {\gamma_ {2}} | z | ^ {2} d z \\ & = & \int_ {0} ^ {1} i t ^ {2} d t + \int_ {0} ^ {1} t ^ {2} + 1 d t \\ & = & \left[ \frac {i t ^ {3}}{3} \right] _ {0} ^ {1} + \left[ \frac {t ^ {3}}{3} + t \right] _ {0} ^ {1} \\ & = & \frac {4}{3} + \frac {i}{3}. \end{array}
$$

(ii) Similarly, the contour $\gamma$ that goes horizontally from 0 to 1 and then vertically from 1 to $1 + i$ is the sum of the paths 

$$
\begin{array}{r c l} \gamma_ {3} (t) & = & t, 0 \leq t \leq 1 \\ \gamma_ {4} (t) & = & 1 + i t, 0 \leq t \leq 1. \end{array}
$$

Here $| \gamma _ { 3 } ( t ) | ^ { 2 } = t ^ { 2 } , \gamma _ { 3 } ^ { \prime } ( t ) = 1 , | \gamma _ { 4 } ( t ) | ^ { 2 } = 1 + t ^ { 2 } , \gamma _ { 4 } ^ { \prime } ( t ) = i$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} | z | ^ {2} d z & = & \int_ {\gamma_ {3}} | z | ^ {2} d z + \int_ {\gamma_ {4}} | z | ^ {2} d z \\ & = & \int_ {0} ^ {1} t ^ {2} d t + \int_ {0} ^ {1} (1 + t ^ {2}) i d t \\ & = & \left[ \frac {1}{3} t ^ {3} \right] _ {0} ^ {1} + \left[ i t + \frac {i t ^ {3}}{3} \right] _ {0} ^ {1} \\ & = & \frac {1}{3} + \frac {4 i}{3}. \end{array}
$$

As the integral from 0 to $1 + i$ depends on the choice of path, this tells us (by the Fundamental Theorem of Contour Integration) that $| z | ^ { 2 }$ does not have an anti-derivative. 

## Solution 4.7

One needs to be very careful with minus signs in this question! 

Let $\gamma$ denote the semi-circular path with centre 0 and radius 3, starting from 3 and travelling anticlockwise to 3. Then $\gamma$ has a parametrisation given by $\gamma ( t ) = 3 e ^ { i t } , 0 \leq t \leq$ π. 

Let $f ( z ) = 1 / z ^ { 2 }$ . Then 

$$
f (\gamma (t)) = \frac {1}{(3 e ^ {i t}) ^ {2}} = \frac {1}{9 e ^ {2 i t}}
$$

and $\gamma ^ { \prime } ( t ) = 3 i e ^ { i t }$ . Hence 

$$
\begin{array}{r c l} \int_ {\gamma} f & = & \int_ {0} ^ {\pi} \frac {1}{9 e ^ {2 i t}} \times 3 i e ^ {i t} d t \\ & = & \int_ {0} ^ {\pi} \frac {i}{3} e ^ {- i t} d t \\ & = & \left. \frac {- 1}{3} e ^ {- i t} \right| _ {0} ^ {\pi} \\ & = & \frac {- 1}{3} \left[ e ^ {- i \pi} - 1 \right] = \frac {2}{3}. \end{array}
$$

Recall that if $\gamma : [ a , b ]  D$ is a parametrisation then $- \gamma$ has the parametrisation 

$$
- \gamma (t) = \gamma (a + b - t): [ a, b ] \to D.
$$

Here $- \gamma ( t ) = \gamma ( 0 + \pi - t ) , 0 \leq t \leq \pi , { \mathrm { i . e . ~ } } - \gamma ( t ) = - 3 e ^ { - i t } , 0 \leq t \leq \pi$ . One can check that this is correct by noting that $- \gamma ( 0 ) = - 3$ (so we start at the point where $\gamma \ { \mathrm { e n d s } } )$ $- \gamma ( \pi ) = - 3 e ^ { - i \pi } = 3$ (so we end where γ begins), and $- \gamma ( \pi / 2 ) = - 3 e ^ { - i \pi / 2 } = 3 i$ (so we are going around the $\cdot _ { \mathrm { t o p } } ,$ half of the semi-circle, as we require). 

Note that $( - \gamma ) ^ { \prime } ( t ) = 3 i e ^ { - i t }$ and $f ( - \gamma ( t ) ) = 1 / ( - 3 e ^ { - i t } ) ^ { 2 } = 1 / 9 e ^ { - 2 i t }$ . Hence 

$$
\begin{array}{r c l} \int_ {- \gamma} f & = & \int_ {0} ^ {\pi} \frac {1}{9 e ^ {- 2 i t}} \times 3 i e ^ {- i t} d t \\ & = & \int_ {0} ^ {\pi} \frac {i}{3} e ^ {i t} d t \\ & = & \left. \frac {1}{3} e ^ {i t} \right| _ {0} ^ {\pi} \\ & = & \frac {1}{3} [ e ^ {i \pi} - 1 ] = \frac {- 2}{3} \\ & = & - \int_ {\gamma} f. \end{array}
$$

## Solution 4.8

Let $\gamma : [ a , b ]  D$ be a parametrisation of the contour γ. Then $- \gamma$ has 

$$
- \gamma (t) = \gamma (a + b - t): [ a, b ] \to D
$$

as a parametrisation. Note that $( - \gamma ) ^ { \prime } ( t ) = \gamma ^ { \prime } ( a + b - t ) = - ( \gamma ^ { \prime } ( a + b - t ) )$ , using the chain rule for diferentiation. Hence 

$$
\begin{array}{r c l} \int_ {- \gamma} f & = & \int_ {a} ^ {b} f (- \gamma (t)) (- \gamma^ {\prime} (t))   d t \\ & = & - \int_ {a} ^ {b} f (\gamma (a + b - t)) \gamma^ {\prime} (a + b - t)   d t \\ & = & \int_ {b} ^ {a} f (\gamma (u)) \gamma^ {\prime} (u)   d u \text {using the substitution} u = a + b - t \\ & = & - \int_ {a} ^ {b} f (\gamma (t)) \gamma^ {\prime} (t)   d t \\ & = & - \int_ {\gamma} f. \end{array}
$$

## Solution 4.9

Let $\gamma : [ a , b ] \to \mathbb { C }$ be a parametrisation of $\gamma$ . Using the formula for integration by parts from real analysis, we can write 

$$
\begin{array}{r c l} \int_ {\gamma} f g ^ {\prime} & = & \int_ {a} ^ {b} f (\gamma (t)) g ^ {\prime} (\gamma (t)) \gamma^ {\prime} (t) d t \\ & = & \int_ {a} ^ {b} f (\gamma (t)) \frac {d}{d t} (g (\gamma (t))) d t \\ & = & f (\gamma (t)) g (\gamma (t)) | _ {t = a} ^ {b} - \int_ {a} ^ {b} \frac {d}{d t} (f (\gamma (t))) g (\gamma (t)) d t \\ & = & f (z _ {1}) g (z _ {1}) - f (z _ {0}) g (z _ {0}) - \int_ {a} ^ {b} f ^ {\prime} (\gamma (t)) g (\gamma (t)) \gamma^ {\prime} (t) d t \\ & = & f (z _ {1}) g (z _ {1}) - f (z _ {0}) g (z _ {0}) - \int_ {\gamma} f ^ {\prime} g. \end{array}
$$

## Solution 4.10

See Figure 11.2. 

## Solution 4.11

Note that the function $f ( z ) = 1 / ( z ^ { 2 } - 1 )$ is not diferentiable at $z = \pm 1$ (because it is not defined at $z = \pm 1 )$ . To use the Generalised Cauchy Theorem, we need a domain that excludes these points. Let $D$ be the domain 

$$
D = \{z \in \mathbb {C} \mid | z | <   3, | z - 1 | > 1 / 3, | z + 1 | > 1 / 3 \}.
$$

(There are lots of choices of D that will work. The 3 may be replaced by anything larger than 2; the $1 / 3$ by anything less than $1 / 2 \mathrm { - } \mathrm { t h e }$ point is that D should contain $\gamma _ { 1 } , \gamma _ { 2 }$ and $\gamma$ but not $\pm 1$ . Alternatively, one could take $D = \mathbb { C } \setminus \{ \pm 1 \} . )$ Obviously in this case $D$ contains $\gamma , \gamma _ { 1 }$ and $\gamma _ { 2 }$ . Let $\gamma _ { 3 } ( t ) = 2 e ^ { - i t } , 0 \leq t \leq 2 \pi$ , i.e. γ<sub>3</sub> is $\gamma$ but described in the opposite direction. 

Suppose $z \not \in D$ . If $| z | \geq 3$ then $w ( \gamma _ { 1 } , z ) = w ( \gamma _ { 2 } , z ) = w ( \gamma _ { 3 } , z ) = 0 . \mathrm { ~ I f ~ } | z - 1 | \leq 1 / 3$ then z is inside the contours $\gamma _ { 2 }$ and $\gamma _ { 3 } \mathrm { ~ s o ~ t h a t ~ } w ( \gamma _ { 1 } , z ) = 0 , w ( \gamma _ { 2 } , z ) = + 1 , w ( \gamma _ { 3 } , z ) = - 1$ Similarly if $| z + 1 | \leq 1 / 3$ then $w ( \gamma _ { 1 } , z ) = 0 , w ( \gamma _ { 2 } , z ) = - 1 , w ( \gamma _ { 3 } , z ) = + 1$ . Hence for each 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/2c1afdd9c5b635b870543ad655504967b6f3d724944174cd80abab74fd6b6cb7.jpg)



Figure 11.2: See Solution 4.7.


$z \not \in D$ we have 

$$
w (\gamma_ {1}, z) + w (\gamma_ {2}, z) + w (\gamma_ {3}, z) = 0.
$$

Furthermore, since $\pm 1 \notin D$ , the function f is holomorphic on D. Applying the Generalised Cauchy Theorem we have that 

$$
\int_ {\gamma_ {1}} f + \int_ {\gamma_ {2}} f + \int_ {\gamma_ {3}} f = 0
$$

and the claim follows by noting that $\textstyle \int _ { \gamma _ { 3 } } f = - \int _ { \gamma } f .$ 

## Solution 4.12

Let $\gamma _ { 1 } ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi$ . Then 

$$
\int_ {\gamma_ {1}} f = \int_ {0} ^ {2 \pi} f (\gamma (t)) \gamma^ {\prime} (t) d t = \int_ {0} ^ {2 \pi} \frac {1}{e ^ {i t}} i e ^ {i t} d t = 2 \pi i.
$$

Let $D = \mathbb { C } \setminus \{ 0 \}$ . We apply the Generalised Cauchy Theorem to the contours $\gamma _ { 2 } , - \gamma _ { 1 }$ The only point not in $D { \mathrm { ~ i s ~ } } z = 0$ . Note that $w ( \gamma _ { 1 } , 0 ) = 1$ (so that $w ( - \gamma _ { 1 } , 0 ) = - 1 )$ and $w ( \gamma _ { 2 } , 0 ) = 1$ . Hence 

$$
w (\gamma_ {2}, z) + w (- \gamma_ {1}, z) = 1 - 1 = 0
$$

for all $z \not \in D$ . By the Generalised Cauchy Theorem we have that 

$$
\int_ {\gamma_ {2}} f + \int_ {- \gamma_ {1}} f = 0.
$$

Hence 

$$
\int_ {\gamma_ {2}} f = - \int_ {- \gamma_ {1}} f = \int_ {\gamma_ {1}} f = 2 \pi i.
$$

## Solution 4.13

We apply the Generalised Cauchy Theorem (Theorem 4.5.7) to the closed contours $\gamma , - \gamma _ { 1 } , \gamma _ { 2 }$ 

There are only two points not in $D _ { ; }$ namely $z _ { 1 }$ and $z _ { 2 }$ . Note that 

$$
w (\gamma , z _ {1}) = 1, w (- \gamma_ {1}, z _ {1}) = - 1, w (\gamma_ {2}, z _ {1}) = 0
$$

and 

$$
w (\gamma , z _ {2}) = - 1, w (- \gamma_ {1}, z _ {2}) = 0, w (\gamma_ {2}, z _ {2}) = 1.
$$

Hence $w ( \gamma , z ) + w ( - \gamma _ { 1 } , z ) + w ( \gamma _ { 2 } , z ) = 0$ whenever $z \not \in D$ 

By the Generalised Cauchy Theorem, we have 

$$
\int_ {\gamma} f + \int_ {- \gamma_ {1}} f + \int_ {\gamma_ {2}} f = 0.
$$

Re-arranging this and noting that $\textstyle \int _ { - \gamma _ { 1 } } f = - \int _ { \gamma _ { 1 } } f$ we have that 

$$
\int_ {\gamma} f = - \int_ {- \gamma_ {1}} f - \int_ {\gamma_ {2}} f = (3 + 4 i) - (5 + 6 i) = - 2 - 2 i.
$$

## 12. Solutions to Part 5

Solution 5.1 

(i) Since si $\mathrm { n } ^ { 2 } z = ( 1 - \cos 2 z ) / 2$ and 

$$
\cos z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !}\tag{12.0.1}
$$

we have that 

$$
\sin^ {2} z = \frac {1 - \cos 2 z}{2} = \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n + 1} 4 ^ {n}}{2 (2 n) !} z ^ {2 n}.\tag{12.0.2}
$$

As the radius of convergence for (12.0.1) is $R = \infty$ , it follows that the radius of convergence for (12.0.2) is also $R = \infty$ . (Alternatively, one could check this using the fact that 

$$
1 / R = \lim _ {n \to \infty} \frac {| a _ {n + 1} |}{| a _ {n} |} = \lim _ {n \to \infty} \frac {4 ^ {n + 1}}{2 (2 (n + 1)) !} \frac {2 (2 n) !}{4 ^ {n}} = \lim _ {n \to \infty} \frac {4}{2 n (2 n + 1)} = 0
$$

where $a _ { n }$ denote the coeficients in (12.0.2).) 

(ii) Here 

$$
{\frac {1}{1 + 2 z}} = 1 - 2 z + 4 z ^ {2} - 8 z ^ {3} + \dots = \sum_ {n = 0} ^ {\infty} (- 2 z) ^ {n}
$$

(by recognising this as a sum of a geometric progression). The radius of convergence is given, using Proposition 3.2.2(ii), by 

$$
1 / R = \lim _ {n \to \infty} (2 ^ {n}) ^ {1 / n} = 2
$$

so $R = 1 / 2 .$ 

(iii) We have 

$$
e ^ {z ^ {2}} = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n}}{n !}
$$

and the radius of convergence is $R = \infty$ 

Solution 5.2 

Let $f ( z ) = \log ( 1 + z )$ . This is defined and holomorphic on the domain $\mathbb { C } \setminus \left\{ z \in \mathbb { C } \mid \operatorname { I m } ( z ) = \right.$ $0 , \mathrm { R e } ( z ) < - 1 \}$ . By Taylor’s Theorem, we can expand f as a Taylor series at 0 valid on some disc centred at 0 as 

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}
$$

where $\begin{array} { r } { a _ { n } = \frac { 1 } { n ! } f ^ { ( n ) } ( 0 ) } \end{array}$ . Here 

$$
f ^ {\prime} (z) = \frac {1}{1 + z}, f ^ {\prime \prime} (z) = \frac {- 1}{(1 + z) ^ {2}}, \ldots
$$

and in general 

$$
f ^ {(n)} (z) = \frac {(- 1) ^ {n + 1} (n - 1) !}{(1 + z) ^ {n}}.
$$

Hence $a _ { n } = ( - 1 ) ^ { n + 1 } ( n - 1 ) ! / n ! = ( - 1 ) ^ { n + 1 } / n$ for $n \neq 0$ and $a _ { 0 } = 0$ 

By the ratio test, this power series has radius of convergence 1. 

## Solution 5.3

Let $p ( z )$ be a polynomial of degree at least 1. Let $a \in \mathbb { C }$ . We want to find $z _ { 0 } \in \mathbb { C }$ such that $p ( z _ { 0 } ) = a$ . Let $q ( z ) = p ( z ) - a$ . Then $q$ is a polynomial of degree at least 1. By the Fundamental Theorem of Algebra, there exists $z _ { 0 } \in \mathbb { C }$ such that $q ( z _ { 0 } ) = 0$ . Hence $p ( z _ { 0 } ) = a$ 

## Solution 5.4

Since $f$ is diferentiable everywhere, for any $r > 0$ and any $m \geq 1$ we have that 

$$
| f ^ {(k + m)} (0) | \leq \frac {M _ {r} (k + m) !}{r ^ {k + m}}
$$

where $M _ { r } = \operatorname* { s u p } \{ | f ( z ) | \mid | z | = r \}$ . Applying the bound on $| f ( z ) |$ we have that $M _ { r } \le K r ^ { k }$ Hence 

$$
| f ^ {(k + m)} (0) | \leq \frac {K (k + m) ! r ^ {k}}{r ^ {k + m}} = \frac {K (k + m) !}{r ^ {m}}.
$$

Since this holds for r arbitrarily large, by letting $r  \infty$ we see that $f ^ { ( k + m ) } ( 0 ) ~ = ~ 0 .$ Substituting this into the Taylor expansion of $f$ shows that $f$ is a polynomial of degree at most k. 

## Solution 5.5

(i) Let $f ( z ) = | z + 1 | ^ { 2 }$ and let $z = x + i y$ . Then 

$$
f (z) = | (x + 1) + i y | ^ {2} = (x + 1) ^ {2} + y ^ {2}.
$$

Writing $f ( z ) = u ( x , y ) + i v ( x , y )$ we have that $u ( x , y ) = ( x + 1 ) ^ { 2 } + y ^ { 2 }$ and $v ( x , y ) = 0$ Hence 2 

$$
{\frac {\partial u}{\partial x}} = 2 (x + 1), \quad {\frac {\partial v}{\partial y}} = 0
$$

and 

$$
{\frac {\partial u}{\partial y}} = 2 y, \quad {\frac {\partial v}{\partial x}} = 0.
$$

Suppose that z is a point on the unit circle $\gamma$ and that $z \neq 1$ ; then at least one of $\partial u / \partial x \neq \partial v / \partial y , \partial u / \partial y \neq - \partial v / \partial x$ holds. (Note that the Cauchy-Riemann equations do hold at the point $z ~ = ~ - 1$ and that the partial derivatives are continuous at $x = - 1 , y = 0$ , hence by Proposition 2.5.2 f is diferentiable at $z = - 1 . )$ Hence $f$ is not holomorphic on any domain that contains the unit circle $\gamma .$ 

(ii) Let z be a point on the unit circle γ. Then $\bar { z } = 1 / z$ . Hence 

$$
| z + 1 | ^ {2} = (z + 1) \overline {{(z + 1)}} = (z + 1) \left(\frac {1}{z} + 1\right) = \frac {(z + 1) ^ {2}}{z}
$$

(note that this only holds on the unit circle $\gamma )$ . Let $g ( z ) = ( z + 1 ) ^ { 2 } / z$ . Then $g$ is holomorphic on $\mathbb { C } \setminus \{ 0 \}$ 

(iii) Let $h ( z ) = ( z + 1 ) ^ { 2 }$ . Then 

$$
\begin{array}{r c l} \int_ {\gamma} | z + 1 | ^ {2} d z & = & \int_ {\gamma} \frac {(z + 1) ^ {2}}{z} d z \\ & = & \int_ {\gamma} \frac {h (z)}{z - 0} d z \\ & = & 2 \pi i h (0) \mathrm {by Cauch y ^ {\prime} s Integral Formula} \\ & = & 2 \pi i. \end{array}
$$

## 13. Solutions to Part 6

Solution 6.1 

Let $\begin{array} { r } { f ( z ) = \sum _ { m = - \infty } ^ { \infty } a _ { m } z ^ { m } } \end{array}$ denote the Laurent series of f around $z = 0$ 

(i) Since we are looking for an expansion valid for $| z | > 3 ,$ we should look at powers of $1 / z \colon$ 

$$
{ \begin{array}{r c l} {{\frac {1}{z - 3}}} & {{=}} & {{{\frac {1 / z}{1 - (3 / z)}}}} \\ & {{=}} & {{{\frac {1}{z}} \left(1 + {\frac {3}{z}} + {\frac {3 ^ {2}}{z ^ {2}}} + \dots\right)}} \\ & {{=}} & {{{\frac {1}{z}} + {\frac {3}{z ^ {2}}} + {\frac {3 ^ {2}}{z ^ {3}}} + \dots + {\frac {3 ^ {n}}{z ^ {n + 1}}} + \dots .}} \end{array} }
$$

(ii) Here 

$$
{\frac {1}{1 - z}} = 1 + z + z ^ {2} + \dots
$$

and this is valid for $| z | < 1$ . Hence 

$$
{\frac {1}{z (1 - z)}} = {\frac {1}{z}} + 1 + z + z ^ {2} + \dots
$$

is valid for $0 < | z | < 1$ 

(iii) For $z \neq 0$ we have 

$$
e ^ {1 / z} = \sum_ {m = 0} ^ {\infty} \frac {1}{m ! z ^ {m}} = \dots + \frac {1}{n ! z ^ {n}} + \dots + \frac {1}{2 ! z ^ {2}} + \frac {1}{z} + 1.
$$

Hence 

$$
z ^ {3} e ^ {1 / z} = \dots + \frac {1}{(n + 3) ! z ^ {n}} + \dots + \frac {1}{4 ! z} + \frac {1}{3 !} + \frac {z}{2 !} + z ^ {2} + z ^ {3}.
$$

(iv) Recall that 

$$
\cos z = 1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots + \frac {(- 1) ^ {n} z ^ {2 n}}{(2 n) !} + \dots .
$$

For $z \neq 0$ we have 

$$
\cos 1 / z = \dots + \frac {(- 1) ^ {n}}{(2 n) ! z ^ {2 n}} + \dots + \frac {1}{4 ! z ^ {4}} - \frac {1}{2 ! z ^ {2}} + 1.
$$

Solution 6.2 

Note that 

$$
{\frac {1}{z + 1}} = {\frac {1}{1 - (- z)}} = \sum_ {n = 0} ^ {\infty} (- z) ^ {n} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {n},\tag{13.0.1}
$$

summing a geometric progression with common ratio $- z$ . This expression converges for $| - z | < 1$ , i.e. for $| z | < 1$ 

We also have that 

$$
{\frac {1}{z + 1}} = {\frac {1}{z}} {\frac {1}{1 - \left({\frac {- 1}{z}}\right)}} = {\frac {1}{z}} \sum_ {n = 0} ^ {\infty} \left({\frac {- 1}{z}}\right) ^ {n} = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} {\frac {1}{z ^ {n}}},\tag{13.0.2}
$$

summing a geometric progression with common ratio $- 1 / z$ . This expression converges for $1 / z | < 1$ , i.e. for $| z | > 1$ 

Similarly, we have that 

$$
{\frac {1}{z - 3}} = {\frac {- 1}{3}} \left({\frac {1}{1 - {\frac {z}{3}}}}\right) = {\frac {- 1}{3}} \sum_ {n = 0} ^ {\infty} \left({\frac {z}{3}}\right) ^ {n}\tag{13.0.3}
$$

and this is valid when $| z | < 3$ . We also have that 

$$
{\frac {1}{z - 3}} = {\frac {1}{z}} {\frac {1}{1 - \frac {3}{z}}} = {\frac {1}{z}} \sum_ {n = 0} ^ {\infty} \left(\frac {3}{z}\right) ^ {n} = \sum_ {n = 1} ^ {\infty} \frac {3 ^ {n - 1}}{z ^ {n}},\tag{13.0.4}
$$

valid for $| z | > 3$ 

Hence when $| z | < 1$ we have the Laurent expansion 

$$
f (z) = \sum_ {n = 0} ^ {\infty} \left((- 1) ^ {n} - \frac {1}{3 ^ {n + 1}}\right) z ^ {n}.
$$

For $1 < | z | < 3$ we have the Laurent expansion 

$$
f (z) = \dots + (- 1) ^ {n + 1} \frac {1}{z ^ {n}} + \dots - \frac {1}{z ^ {2}} + \frac {1}{z} - \frac {1}{3} - \frac {1}{3 ^ {2}} z - \dots - \frac {1}{3 ^ {n} + 1} z ^ {n} - \dots .
$$

For $| z | > 3$ we have the Laurent expansion 

$$
f (z) = \sum_ {n = 1} ^ {\infty} \left((- 1) ^ {n + 1} + 3 ^ {n - 1}\right) \frac {1}{z ^ {n}}.
$$

Solution 6.3 

(i) First note that 

$$
\begin{array}{r c l} \frac {1}{z ^ {2} (z - 1)} & = & \frac {1}{z ^ {2}} \frac {- 1}{1 - z} \\ & = & \frac {- 1}{z ^ {2}} (1 + z + z ^ {2} + \dots + z ^ {n} + \dots) \end{array}
$$

and that this expansion is valid for $0 < | z | < 1$ . Hence $f ( z )$ has Laurent series 

$$
- \frac {1}{z ^ {2}} - \frac {1}{z} - 1 - z - z ^ {2} - \dots - z ^ {n} - \dots
$$

valid for $0 < | z | < 1$ 

(ii) Let $w = z - 1$ . Then $z = w + 1$ so that 

$$
{\frac {1}{z ^ {2} (z - 1)}} = {\frac {1}{(w + 1) ^ {2} w}} = {\frac {1}{w (1 + w) ^ {2}}}
$$

Note that, using the hint, 

$$
\begin{array}{r c l} \frac {1}{w (1 + w) ^ {2}} & = & \frac {1}{w} \sum_ {n = 0} ^ {\infty} n (- w) ^ {n - 1} \\ & = & \frac {1}{w} (1 - 2 w + 3 w ^ {2} - 4 w ^ {3} + \dots + (- 1) ^ {n} n w ^ {n - 1} + \dots) \\ & = & \frac {1}{w} - 2 + 3 w - 4 w ^ {2} + \dots + (- 1) ^ {n} n w ^ {n - 2} + \dots \end{array}
$$

and that this is valid provided that $0 < | w | < 1$ . Substituting in for z we then have that 

$$
f (z) = \frac {1}{z - 1} - 2 + 3 (z - 1) - 4 (z - 1) ^ {2} + \dots + (- 1) ^ {n} n (z - 1) ^ {n - 2} + \dots
$$

and that this is valid for $0 < | z - 1 | < 1$ 

## Solution 6.4

Let $f ( z ) = 1 / ( z - 1 ) ^ { 2 }$ 

(i) Note that $1 / ( z - 1 ) ^ { 2 }$ is already a Laurent series centred at 1. Hence f has Laurent series 

$$
f (z) = \frac {1}{(z - 1) ^ {2}}
$$

valid on the annulus $\left\{ z \in \mathbb { C } \mid 0 < | z - 1 | < \infty \right\}$ 

(ii) Note that $f ( z ) = 1 / ( z - 1 ) ^ { 2 }$ is holomorphic on the disc $\{ z \in \mathbb { C } \mid | z | < 1 \}$ . Therefore we can apply Taylor’s theorem and expand f as a power series 

$$
f (z) = 1 + 2 z + 3 z ^ {2} + \dots + (n + 1) z ^ {n} + \dots
$$

valid on the disc $\{ z \in \mathbb { C } \mid | z | < 1 \}$ . (To calculate the coeficients, recall that if $f$ has Taylor series $\textstyle \sum _ { n = 0 } ^ { \infty } a _ { n } z ^ { n }$ then $a _ { n } = f ^ { ( n ) } ( 0 ) / n !$ . Here we can easily compute that $f ^ { ( n ) } ( z ) = ( - 1 ) ^ { n } ( \overline { { n + 1 } } ) ! ( z - 1 )$ −<sup>n</sup>−<sup>2</sup> so that $f ^ { ( n ) } ( 0 ) = ( n + 1 ) !$ . Hence $a _ { n } = n + 1$ Alternatively, use the method given in Exercise 3.4.) As a Taylor series is a particular case of a Laurent series, we see that $f$ has Laurent series 

$$
f (z) = 1 + 2 z + 3 z ^ {2} + \dots + (n + 1) z ^ {n} + \dots
$$

valid on the disc $\{ z \in \mathbb { C } \mid | z | < 1 \}$ 

(iii) Note that 

$$
{\frac {1}{(z - 1) ^ {2}}} = {\frac {1}{z ^ {2}}} {\frac {1}{\left(1 - {\frac {1}{z}}\right) ^ {2}}}.
$$

Replacing z by $1 / z$ in the first part of the computation in (ii) above, we see that 

$$
{\frac {1}{\left(1 - {\frac {1}{z}}\right) ^ {2}}} = 1 + {\frac {2}{z}} + {\frac {3}{z ^ {2}}} + \dots + {\frac {n + 1}{z ^ {n}}} + \dots
$$

provided $| 1 / z | < 1$ , i.e. provided $| z | > 1$ . Multiplying by $1 / z ^ { 2 }$ we see that 

$$
f (z) = \frac {1}{z ^ {2}} + \frac {2}{z ^ {3}} + \frac {3}{z ^ {4}} + \dots + \frac {n - 1}{z ^ {n}} + \dots
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z | < \infty \}$ 

## Solution 6.5

Recall that a function $f ( z )$ has a pole at $z _ { \mathrm { 0 } }$ if f is not diferentiable at $z _ { \mathrm { 0 } }$ (indeed, it may not even be defined at z<sub>0</sub>). 

(i) The poles of $1 / ( z ^ { 2 } { + } 1 )$ occur when the denominator vanishes. Now $z ^ { 2 } + 1 = ( z - i ) ( z + i )$ so the denominator has zeros at $z = \pm i$ and both zeros are simple. Hence the poles of $1 / ( z ^ { 2 } + 1 )$ occur at $z = \pm i$ and both poles are simple. 

(ii) The poles occur at the roots of the polynomial $z ^ { 4 } + 1 6 = 0$ . Let $z = r e ^ { i \theta }$ . Then we have 

$$
z ^ {4} = r ^ {4} e ^ {4 i \theta} = - 1 6 = 1 6 e ^ {i \pi}.
$$

Hence $r = 2 , 4 \theta = \pi + 2 k \pi , k \in \mathbb { Z }$ . We get distinct values of z for $k = 0 , 1 , 2 , 3$ . Hence the poles are at 

$$
2 e ^ {\frac {i \pi}{4} + \frac {i k \pi}{2}}, k = 0, 1, 2, 3,
$$

or in algebraic form 

$$
\sqrt {2} (1 + i), \sqrt {2} (1 - i), \sqrt {2} (- 1 + i), \sqrt {2} (- 1 - i).
$$

All the poles are simple. 

(iii) The poles occur at the roots of $z ^ { 4 } + 2 z ^ { 2 } + 1 = ( z ^ { 2 } + 1 ) ^ { 2 } = ( z + i ) ^ { 2 } ( z - i ) ^ { 2 }$ . The roots of this polynomial are at $z = \pm i$ , each with multiplicity 2. Hence the poles occur at $z = \pm i$ and each pole is a pole of order 2. 

(iv) The poles occur at the roots of $z ^ { 2 } + z - 1$ , i.e. at $z = ( - 1 \pm { \sqrt { 5 } } ) / 2$ , and both poles are simple. 

## Solution 6.6

(i) Since 

$$
\sin {\frac {1}{z}} = \sum_ {m = 0} ^ {\infty} (- 1) ^ {2 m + 1} \frac {1}{(2 m + 1) ! z ^ {2 m + 1}}
$$

our function has infinitely many non-zero term in the principal part of its Laurent series. Hence we have an isolated essential singularity $\mathrm { a t } ~ z = 0$ 

(ii) By Exercise 5.1, the function si $\boldsymbol { \mathrm { n ^ { 2 } } } \boldsymbol { z }$ has Taylor series 

$$
\sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n + 1}}{2} \frac {2 ^ {2 n} z ^ {2 n}}{(2 n) !}.
$$

Hence 

$$
z ^ {- 3} \sin^ {2} z = \frac {1}{z} - \frac {2 ^ {4}}{2 \cdot 4 !} z + \frac {2 ^ {6}}{2 \cdot 6 !} z ^ {3} - \dots
$$

so that $z ^ { - 3 } \sin ^ { 2 } z$ has a simple pole at $z = 0$ 

(iii) Since 

$$
\cos z = 1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots
$$

we have 

$$
{\frac {\cos z - 1}{z ^ {2}}} = {\frac {- 1}{2}} + {\frac {z ^ {2}}{4 !}} - \dots
$$

so that there are no terms in the principal part of the Laurent series. Hence 0 is a removable singularity. 

## Solution 6.7

Expand f as a Laurent series at $z _ { \mathrm { 0 } }$ and write 

$$
f (z) = \sum_ {n = 1} ^ {\infty} b _ {n} (z - z _ {0}) ^ {- n} + \sum_ {n = 0} ^ {\infty} a _ {n} (z - z _ {0}) ^ {n},
$$

valid in some annulus centred at $z _ { \mathrm { 0 } }$ . Notice from Laurent’s Theorem (Theorem 6.2.1) that 

$$
b _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} f (z) (z - z _ {0}) ^ {n - 1} d z
$$

where $C _ { r }$ is a circular path that lies on the domain $D ,$ centred at $z _ { \mathrm { 0 } }$ of radius $r > 0$ , and described anticlockwise. By the Estimation Lemma we have that 

$$
| b _ {n} | \leq \frac {1}{2 \pi} \times 2 \pi r \times M r ^ {n - 1} = M r ^ {n}
$$

as $| f ( z ) | \leq M$ at all points on $C _ { r } . { \mathrm { ~ A s ~ } } r$ is arbitrary and M is independent of $^ { r , }$ we can let $r  0$ and conclude that $b _ { n } = 0$ for all n. Hence there are no terms in the principal part of the Laurent series expansion of $f$ at $z _ { \mathrm { 0 } }$ , and so $f$ has a removable singularity at $z _ { \mathrm { 0 } }$ 

## 14. Solutions to Part 7

Solution 7.1 

(i) The function $f ( z ) = 1 / z ( 1 - z ^ { 2 } )$ is diferentiable except when the denominator vanishes. The denominator vanishes when $z = 0 , \pm 1$ and these are all simple zeros. Hence there are simple poles at $z = 0 , \pm 1$ . Then by Lemma 7.4.1(i) we have 

$$
\operatorname{Res} (f, 0) = \lim _ {z \to 0} z \frac {1}{z (1 - z ^ {2})} = \lim _ {z \to 0} \frac {1}{1 - z ^ {2}} = 1;
$$

$$
\operatorname{Res} (f, 1) = \lim _ {z \to 1} (z - 1) \frac {1}{z (1 - z ^ {2})} = \lim _ {z \to 1} \frac {- 1}{z (1 + z)} = \frac {- 1}{2};
$$

$$
\operatorname{Res} (f, - 1) = \lim _ {z \to - 1} (z + 1) \frac {1}{z (1 - z ^ {2})} = \lim _ {z \to - 1} \frac {1}{z (1 - z)} = \frac {- 1}{2}.
$$

(ii) Let $f ( z ) = \tan z = \sin z / \cos z$ . Both sin z and cos z are diferentiable on $\mathbb { C } ,$ so $f ( z )$ is diferentiable except when the denominator is 0. Hence f has poles at z where cos $z ~ = ~ 0$ , i.e. there are poles at $( n + 1 / 2 ) \pi , \ n \in \mathbb { Z }$ . These poles are simple (as $( n + 1 / 2 ) \pi$ is a simple zero of cos z). By Lemma 7.4.1(ii) we see that 

$$
\mathrm{Res} (f, (n + 1 / 2) \pi) = \frac {\sin (n + 1 / 2) \pi}{- \sin (n + 1 / 2) \pi} = - 1.
$$

(iv) Let $f ( z ) = z / ( 1 + z ^ { 4 } )$ . This has poles when the denominator vanishes, i.e. when $z ^ { 4 } = - 1$ . To solve this equation, we work in polar coordinates. Let $z = r e ^ { i \theta }$ . Then $z ^ { 4 } = - 1$ implies that $r ^ { 4 } e ^ { 4 i \theta } = e ^ { i \pi }$ . Hence $r = 1$ and $4 \theta = \pi + 2 k \pi$ . Hence the four quartic roots of 1 are: 

$$
e ^ {i \pi / 4}, e ^ {3 i \pi / 4}, e ^ {- i \pi / 4}, e ^ {- 3 i \pi / 4}.
$$

These are all simple zeros of $z ^ { 4 } ~ = ~ - 1$ . Hence by Lemma 7.4.1(ii) we have that Res $( f , z _ { 0 } ) = z _ { 0 } / 4 z _ { 0 } ^ { 3 } = 1 / 4 z _ { 0 } ^ { 2 }$ so that 

$$
\mathrm{Res} (f, e ^ {i \pi / 4}) = \frac {1}{4 e ^ {i \pi / 2}} = \frac {1}{4 i} = \frac {- i}{4}
$$

$$
\mathrm{Res} (f, e ^ {3 i \pi / 4}) = \frac {1}{4 e ^ {3 \pi / 2}} = \frac {1}{- 4 i} = \frac {i}{4}
$$

$$
\mathrm{Res} (f, e ^ {- i \pi / 4}) = \frac {1}{4 e ^ {- i \pi / 2}} = \frac {1}{- 4 i} = \frac {i}{4}
$$

$$
\mathrm{Res} (f, e ^ {- 3 i \pi / 4}) = \frac {1}{4 e ^ {- 3 i \pi / 2}} = \frac {1}{4 i} = \frac {- i}{4}.
$$

(v) Let $f ( z ) = ( z + 1 ) ^ { 2 } / ( z ^ { 2 } + 1 ) ^ { 2 }$ . Then the poles occur when the denominator is zero, i.e. when $z = \pm i$ . Note that we can write 

$$
f (z) = \frac {(z + 1) ^ {2}}{(z + i) ^ {2} (z - i) ^ {2}}.
$$

Hence the poles $\mathrm { a t } ~ z = \pm i$ are poles of order 2. By Lemma 7.4.2 (with $m = 2 )$ we have that 

$$
\begin{array}{r c l} \operatorname{Res} (f, i) & = & \lim _ {z \to i} \frac {d}{d z} (z - i) ^ {2} f (z) \\ & = & \lim _ {z \to i} \frac {d}{d z} \frac {(z + 1) ^ {2}}{(z + i) ^ {2}} \\ & = & \lim _ {z \to i} \frac {2 (z + i) ^ {2} (z + 1) - 2 (z + 1) ^ {2} (z - i)}{(z + i) ^ {4}} \\ & = & \frac {2 (2 i) ^ {2} (i + 1) - 2 (i + 1) ^ {2} (2 i)}{(2 i) ^ {4}} \\ & = & \frac {- i}{2}. \end{array}
$$

and 

$$
\begin{array}{r c l} \operatorname{Res} (f, - i) & = & \lim _ {z \to - i} \frac {d}{d z} (z + i) ^ {2} f (z) \\ & = & \lim _ {z \to - i} \frac {d}{d z} \frac {(z + 1) ^ {2}}{(z - i) ^ {2}} \\ & = & \lim _ {z \to - i} \frac {2 (z - i) ^ {2} (z + 1) - 2 (z + 1) ^ {2} (z - i)}{(z - i) ^ {4}} \\ & = & \frac {i}{2}. \end{array}
$$

Solution 7.2 

(i) Let $f ( z ) = ( \sin z ) / z ^ { 2 }$ . As sin z and $z ^ { 2 }$ are diferentiable on $\mathbb { C } .$ , the poles occur when $z ^ { 2 } = 0$ . By considering the Taylor expansion of sin z around 0 we have that 

$$
\begin{array}{r c l} \frac {\sin z}{z ^ {2}} & = & \frac {1}{z ^ {2}} \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right) \\ & = & \frac {1}{z} - \frac {z}{3 !} + \frac {z ^ {2}}{5 !} - \dots . \end{array}
$$

Hence $z = 0$ is a simple pole and Res $( f , 0 ) = 1$ 

(ii) Let $f ( z ) = ( \sin ^ { 2 } z ) / z ^ { 4 }$ . Recall that si $1 ^ { 2 } z = ( 1 - \cos 2 z ) / 2$ . Hence 

$$
\begin{array}{r c l} \frac {1}{z ^ {4}} \sin^ {2} z & = & \frac {1}{2 z ^ {4}} (1 - \cos 2 x) \\ & = & \frac {1}{2 z ^ {4}} \left(1 - 1 + \frac {(2 z) ^ {2}}{2 !} - \frac {(2 z) ^ {4}}{4 !} + \frac {(2 z) ^ {6}}{6 !} + \dots\right) \\ & = & \frac {1}{z ^ {2}} - \frac {2 ^ {3}}{4 !} + \frac {2 ^ {5}}{6 !} z ^ {2} + \dots \end{array}
$$

Hence f has a pole of order 2 at $z = 0$ . The coeficient of the $1 / z$ term in the above Laurent series for $( \sin ^ { 2 } z ) / z ^ { 4 }$ is 0. Hence $\operatorname { R e s } ( f , 0 ) = 0$ 

Solution 7.3 

(i) We have 

$$
\frac {1}{z (1 - z) ^ {2}} = \frac {1}{z} (1 + 2 z + 3 z ^ {2} + \dots)
$$

$$
= \frac {1}{z} + 2 + 3 z + 4 z ^ {4} + \dots .
$$

Hence f has a simple pole at $z = 0$ (as the most negative power appearing in the Laurent series at 0 is $1 / z )$ . The residue ${ \mathrm { R e s } } ( f , 0 )$ is the coeficient of the term $1 / z$ in the above Laurent series. Hence Res $( f , 0 ) = 1$ 

To calculate the Laurent series at $z = 1$ we change variables and introduce $w =$ $z - 1$ . Then $z = 1 + w$ . Hence (noting that $w ^ { 2 } = ( - w ) ^ { 2 }$ and summing a geometric progression) 

$$
\begin{array}{r c l} \frac {1}{z (1 - z) ^ {2}} & = & \frac {1}{w ^ {2} (1 + w)} \\ & = & \frac {1}{w ^ {2} (1 - (- w))} \\ & = & \frac {1}{w ^ {2}} \left(1 - w + w ^ {2} - w ^ {3} + \dots\right) \\ & = & \frac {1}{w ^ {2}} - \frac {1}{w} + 1 - w + w ^ {2} - \dots \\ & = & \frac {1}{(z - 1) ^ {2}} - \frac {1}{(z - 1)} + 1 - (z - 1) + (z - 1) ^ {2} - \dots \end{array}
$$

Hence f has a pole of order 2 at $z = 1$ (as the most negative power appearing in the Laurent series at 1 is $1 / ( z - 1 ) ^ { 2 } )$ . The residue ${ \mathrm { R e s } } ( f , 1 )$ is the coeficient of the term $( z - 1 ) ^ { - 1 }$ in the above Laurent series. Hence $\operatorname { R e s } ( f , 1 ) = - 1$ 

(ii) By Lemma 7.2.2, $f ( z ) = 1 / z ( 1 - z ) ^ { 2 }$ has a pole of order 1 at $z = 0$ and a pole of order 2 at $z = 1$ 

By Lemma 7.4.1(i) we have 

$$
\operatorname{Res} (f, 0) = \lim _ {z \to 0} z \times \frac {1}{z (1 - z) ^ {2}} = \lim _ {z \to 0} \frac {1}{(1 - z) ^ {2}} = 1.
$$

By Lemma 7.4.2 we have 

$$
\operatorname{Res} (f, 1) = \lim _ {z \rightarrow 0} \frac {d}{d z} \left((z - 1) ^ {2} \times \frac {1}{z (1 - z) ^ {2}}\right) = \lim _ {z \rightarrow 0} \frac {d}{d z} z = \lim _ {z \rightarrow 0} 1 = 1.
$$

## Solution 7.4

Suppose that f has a zero of order n at $z _ { \mathrm { 0 } }$ . Then we can expand f as a Taylor series valid on a disc $\{ z \in \mathbb { C } \mid | z - z _ { 0 } | < r \} \subset D$ 

$$
f (z) = a _ {n} (z - z _ {0}) ^ {n} + a _ {n + 1} (z - z _ {0}) ^ {n + 1} + \dots
$$

with $a _ { n } \neq 0$ . Taking out a common factor of $( z - z _ { 0 } ) ^ { n }$ we can write 

$$
f (z) = (z - z _ {0}) ^ {n} \phi (z)
$$

where $\phi$ is holomorphic on $\left\{ z \in \mathbb { C } \mid \left. z - z _ { 0 } \right. < r \right\}$ and $\phi ( z _ { 0 } ) = a _ { n } \neq 0$ 

Similarly, we can write $g ( z ) = ( z - z _ { 0 } ) ^ { m } \psi ( z )$ where ψ is holomorphic on a disc centred at $z _ { \mathrm { 0 } }$ and $\boldsymbol { \psi } ( z _ { 0 } ) \neq 0$ 

Multiplying these together gives $f ( z ) g ( z ) = ( z - z _ { 0 } ) ^ { n + m } \phi ( z ) \psi ( z )$ where $\phi ( z ) \psi ( z )$ is holomorphic on a disc centred at $z _ { \mathrm { 0 } }$ and $\phi ( z _ { 0 } ) \psi ( z _ { 0 } ) \neq 0$ . Hence $f ( z ) g ( z )$ has a zero of order $n + m$ at $z _ { \mathrm { 0 } }$ 

## Solution 7.5

(i) Let $f$ denote the integrand. Note that 

$$
\frac {1}{z ^ {2} - 5 z + 6} = \frac {1}{(z - 2) (z - 3)}
$$

so that $f$ has simple poles at $z = 2 , z = 3$ . Both of these poles are inside $C _ { 4 }$ . Hence 

$$
\int_ {C _ {4}} \frac {1}{z ^ {2} - 5 z + 6} d z = 2 \pi i \operatorname{Res} (f, 2) + 2 \pi i \operatorname{Res} (f, 3).
$$

Now by Lemma 7.4.1(i) 

$$
\operatorname{Res} (f, 2) = \lim _ {z \rightarrow 2} \frac {(z - 2)}{(z - 2) (z - 3)} = \lim _ {z \rightarrow 2} \frac {1}{z - 3} = - 1
$$

$$
\operatorname{Res} (f, 3) = \lim _ {z \to 3} \frac {(z - 3)}{(z - 2) (z - 3)} = \lim _ {z \to 3} \frac {1}{z - 2} = 1.
$$

Hence 

$$
\int_ {C _ {4}} \frac {1}{z ^ {2} - 5 z + 6} d z = 2 \pi i - 2 \pi i = 0.
$$

(ii) Here we have the same integrand as in (i) but integrated over the smaller circle $C _ { 5 / 2 }$ This time only the pole $z = 2$ lies inside $C _ { 5 / 2 }$ . Hence 

$$
\int_ {C _ {5 / 2}} \frac {1}{z ^ {2} - 5 z + 6} d z = 2 \pi i \operatorname{Res} (f, 2) = - 2 \pi i.
$$

(iii) Let $f$ denote the integrand. Note that 

$$
\frac {e ^ {a z}}{1 + z ^ {2}} = \frac {e ^ {a z}}{(z + i) (z - i)}.
$$

Hence f has simple poles at $z = \pm i$ . Now 

$$
\operatorname{Res} (f, i) = \lim _ {z \to i} \frac {(z - i) e ^ {a z}}{(z - i) (z + i)} = \lim _ {z \to i} \frac {e ^ {a z}}{z + i} = \frac {e ^ {i a}}{2 i}
$$

$$
\operatorname{Res} (f, - i) = \lim _ {z \to - i} \frac {(z + i) e ^ {a z}}{(z - i) (z + i)} = \lim _ {z \to - i} \frac {e ^ {a z}}{z - i} = - \frac {e ^ {- i a}}{2 i}.
$$

Hence 

$$
\begin{array}{r c l} \int_ {C _ {2}} \frac {e ^ {a z}}{1 + z ^ {2}} d z & = & 2 \pi i (\mathrm{Res} (f, i) + \mathrm{Res} (f, - i)) \\ & = & 2 \pi i \left(\frac {e ^ {i a}}{2 i} - \frac {e ^ {- i a}}{2 i}\right) \\ & = & 2 \pi i \sin a. \end{array}
$$

Solution 7.6 

(a) (i) Note that $x ^ { 2 } + 1 \geq x ^ { 2 }$ . Hence $1 / ( x ^ { 2 } + 1 ) \leq 1 / x ^ { 2 }$ . By Lemma 7.5.1, it follows that the integral is equal to its principal value. 

(ii) Let $R > 1$ . Let $S _ { R }$ denote the semi-circular path $R e ^ { i t } , \ 0 \ \leq \ t \ \leq \ \pi$ and let $\Gamma _ { R } = [ - R , R ] + S _ { R }$ denote the ‘D-shaped’ contour that travels along the real axis from $- R$ to R and then travels around the semi-circle of centre 0 and radius R lying in the top half of the complex plane from R to $- R$ 

Let $f ( z ) = 1 / ( z ^ { 2 } + 1 )$ . Then 

$$
{\frac {1}{z ^ {2} + 1}} = {\frac {1}{(z + i) (z - i)}}
$$

so $f$ has simple poles at $z = \pm i$ . Only the pole at $z = i$ lies inside $\Gamma _ { R }$ (assuming that $R > 1 )$ . Note that 

$$
\operatorname{Res} (f, i) = \lim _ {z \to i} \frac {(z - i)}{(z + i) (z - i)} = \lim _ {z \to i} \frac {1}{z + i} = \frac {1}{2 i}.
$$

By Cauchy’s Residue Theorem, 

$$
\int_ {[ - R, R ]} f + \int_ {S _ {R}} f = \int_ {\Gamma_ {R}} f = 2 \pi i \operatorname{Res} (f, i) = 2 \pi i \frac {1}{2 i} = \pi .
$$

Now we show that the integral over $S _ { R }$ tends to zero as $R \to \infty$ . On $S _ { R }$ we have that 

$$
\left| z ^ {2} + 1 \right| \geq \left| z ^ {2} \right| - 1 = R ^ {2} - 1.
$$

Hence by the Estimation Lemma, 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {1}{R ^ {2} - 1} \mathrm{length} (S _ {R}) = \frac {\pi R}{R ^ {2} - 1} \rightarrow 0
$$

as $R \to \infty$ . Hence 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{x ^ {2} + 1} d x = \lim _ {R \to \infty} \int_ {[ - R, R ]} f = \pi .
$$

(Without using complex analysis, you could have done this by noting that, in R, $( x ^ { 2 } + 1 ) ^ { - 1 }$ has anti-derivative arctan x.) 

(b) (i) Let $f ( z ) = e ^ { 2 i z } / ( z ^ { 2 } + 1 )$ . Note that when x is real 

$$
| f (x) | = \left| \frac {e ^ {2 i x}}{x ^ {2} + 1} \right| \leq \frac {1}{| x ^ {2} + 1 |} \leq \frac {1}{x ^ {2}}.
$$

By Lemma 7.5.1, the integral is equal to its principal value. 

Note that 

$$
f (z) = \frac {e ^ {2 i z}}{z ^ {2} + 1} = \frac {e ^ {2 i z}}{(z - i) (z + i)}
$$

so that $f$ has simple poles at $z = \pm i$ Let $\Gamma _ { R }$ be the path as described in $\mathrm { ( a ) ( i i ) }$ above. Only the pole at $z = i$ lies inside this contour. See Figure 14.1. Note that 2 

$$
\operatorname{Res} (f, i) = \lim _ {z \to i} \frac {(z - i) e ^ {2 i z}}{(z - i) (z + i)} = \lim _ {z \to i} \frac {e ^ {2 i z}}{z + i} = \frac {e ^ {- 2}}{2 i}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/875e66c62fc17860daa8cdfaa5513a5203cfc278145784706969f8371bcacc35.jpg)



Figure 14.1: The contour $\Gamma _ { R }$ and the poles at $\pm i$ .


By Cauchy’s Residue Theorem, 

$$
\int_ {[ - R, R ]} f + \int_ {S _ {R}} f = \int_ {\Gamma_ {R}} f = 2 \pi i \operatorname{Res} (f, i) = 2 \pi i \frac {e ^ {- 2}}{2 i} = \pi e ^ {- 2}.
$$

Now we show that the integral over $S _ { R }$ tends to zero as $R \to \infty$ . On $S _ { R }$ we have that 

$$
| z ^ {2} + 1 | \geq | z ^ {2} | - 1 = | z | ^ {2} - 1 = R ^ {2} - 1.
$$

Also, let $z = x + i y$ be a point on $S _ { R } .$ . Then $0 \leq y \leq R$ , so $- R \leq - y \leq 0$ 

$$
| e ^ {2 i z} | = | e ^ {2 i (x + i y)} | = | e ^ {- 2 y + 2 i x} | = e ^ {- 2 y} \leq 1.\tag{14.0.1}
$$

Hence $| f ( z ) | \leq 1 / ( R ^ { 2 } - 1 )$ 

Hence by the Estimation Lemma, 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {1}{R ^ {2} - 1} \operatorname{length} (S _ {R}) = \frac {\pi R}{R ^ {2} - 1} \rightarrow 0
$$

as $R \to \infty$ . Hence 

$$
\int_ {- \infty} ^ {\infty} \frac {e ^ {2 i x}}{x ^ {2} + 1} d x = \lim _ {R \to \infty} \int_ {[ - R, R ]} f = \pi e ^ {- 2}.
$$

(ii) Taking real and imaginary parts in the above we see that 

$$
\int_ {- \infty} ^ {\infty} \frac {\cos 2 x}{x ^ {2} + 1} d x = \pi e ^ {- 2}, \int_ {- \infty} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x = 0.
$$

That the latter integral is equal to zero is obvious and we do not need to use complex integration to see this. Indeed, note that 

$$
\begin{array}{r c l} \int_ {- \infty} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x & = & \int_ {- \infty} ^ {0} \frac {\sin 2 x}{x ^ {2} + 1} d x + \int_ {0} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x \\ & = & - \int_ {0} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x + \int_ {0} ^ {\infty} \frac {\sin 2 x}{x ^ {2} + 1} d x \\ & = & 0 \end{array}
$$

where we have used the substitution $x \mapsto - x$ in the first integral. 

(iii) Now consider $f ( z ) = e ^ { - 2 i z } / ( z ^ { 2 } + 1 )$ . Suppose we tried to use the ‘D-shaped’ contour used in (ii) to calculate $\textstyle \int _ { - \infty } ^ { \infty } f ( x ) d x$ . Then, with $S _ { R }$ as the semi-circle Rdefined above, we would have to bound $| f ( z ) |$ on $S _ { R }$ in order to use the Estimation Lemma. However, ${ \mathrm { i f ~ } } z = x + i y$ is a point on $S _ { R }$ then, noting that $y \leq R ,$ 

$$
| e ^ {- 2 i (x + i y)} | = | e ^ {2 y - 2 i x} | = | e ^ {2 y} | \leq e ^ {2 R}.
$$

We still have the bound $1 / | z ^ { 2 } + 1 | \le 1 / ( R ^ { 2 } - 1 )$ . So, using the Estimation Lemma, 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {e ^ {2 R}}{R ^ {2} - 1} \mathrm{length} (S _ {R}) = \frac {e ^ {2 R} \pi R}{R ^ {2} - 1}
$$

which does not tend to 0 as $R \to \infty$ (indeed, it tends to $\infty )$ 

Instead, we use a ‘D-shaped’ contour with the ‘negative’ semi-circle $S _ { R } ^ { \prime }$ described by 

$$
R e ^ {- i t}, 0 \leq t \leq \pi .
$$

We need to be careful about winding numbers and ensure that we travel around a contour in the correct direction to ensure that the contour is simple. Consider the contour $\Gamma _ { R } ^ { \prime }$ which starts at $- R$ travels along the real axis to $R ,$ and then follows the negative semi-circle $S _ { R } ^ { \prime }$ lying in the bottom half of the plane. If z is outside $\Gamma _ { R } ^ { \prime }$ then w $( \Gamma _ { R } ^ { \prime } , z ) = 0$ ; however, $\operatorname { i f } z$ is inside $\Gamma _ { R } ^ { \prime }$ then $w ( \Gamma _ { R } ^ { \prime } , z ) = - 1$ , so that $\Gamma _ { R } ^ { \prime }$ is not a simple closed loop. However, $- \Gamma _ { R } ^ { \prime }$ is a simple closed loop and, moreover, 

$$
\int_ {\Gamma_ {R} ^ {\prime}} f = - \int_ {- \Gamma_ {R} ^ {\prime}} f.
$$

See Figure 14.2. 

The poles of $f$ occur at $z = \pm i$ and both of these are simple poles. The only pole inside $\Gamma _ { R } ^ { \prime }$ occurs at $z = - i$ . Here 

$$
\mathrm{Res} (f, - i) = \lim _ {z \to - i} \frac {(z + i) e ^ {- 2 i z}}{(z + i) (z - i)} = \lim _ {z \to - i} \frac {e ^ {- 2 i z}}{z - i} = - \frac {e ^ {- 2}}{2 i}.
$$

Hence 

$$
\int_ {- \Gamma_ {R} ^ {\prime}} f = 2 \pi i \operatorname{Res} (f, - i) = - \pi e ^ {- 2}.
$$

Note that ${ \mathrm { i f ~ } } z = x + i y$ is a point on $S _ { R }$ then 

$$
| z ^ {2} + 1 | \geq | z | ^ {2} - 1 = R ^ {2} - 1
$$

and, as $- R \leq y \leq 0$ 

$$
| e ^ {- 2 i z} | = | e ^ {2 y - 2 i x} | = | e ^ {2 y} | \leq 1.
$$

Hence $| f ( z ) | \leq 1 / ( R ^ { 2 } - 1 )$ for z on $\Gamma _ { R } ^ { \prime }$ . By the Estimation Lemma 

$$
\left| \int_ {S _ {R} ^ {\prime}} f \right| \leq \frac {1}{R ^ {2} - 1} \mathrm{length} (S _ {R} ^ {\prime}) = \frac {\pi R}{R ^ {2} - 1} \rightarrow 0
$$

as $R \to \infty$ . Hence 

$$
- \int_ {- R} ^ {R} f (x) d x - \int_ {S _ {R} ^ {\prime}} f = \int_ {- \Gamma_ {R} ^ {\prime}} f = - \pi e ^ {- 2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/7268c90e25e03d0aa0f58ba1dc3628f7098ad5f5b7fb1fa1628da1be855f088e.jpg)



Figure 14.2: The contours (i) $\Gamma _ { R } ^ { \prime }$ and $( \mathrm { i i } ) - \Gamma _ { R } ^ { \prime }$ and the poles $\mathrm { a t } \pm i$ . Note that $\Gamma _ { R } ^ { \prime }$ is not <sup>a</sup> <sup>simple</sup> <sup>closed</sup> <sup>loop</sup> <sup>but</sup> <sup>that</sup> − $\cdot \Gamma _ { R } ^ { \prime }$ is.


and letting $R \to \infty$ gives that 

$$
\int_ {- \infty} ^ {\infty} \frac {e ^ {- 2 i x}}{x ^ {2} + 1} d x = \pi e ^ {- 2}.
$$

## Solution 7.7

We will use the same notation as in $9 7 . 5 . 2 \colon S _ { R }$ denotes the positive semicircle with centre 0 radius $R , \Gamma _ { R }$ denotes the contour $[ - R , R ] + S _ { R }$ 

(i) Let $f ( z ) = 1 / ( z ^ { 2 } + 1 ) ( z ^ { 2 } + 3 )$ . Note that $( x ^ { 2 } + 1 ) ( x ^ { 2 } + 4 ) \geq x ^ { 4 }$ so that $| f ( x ) | \leq 1 / x ^ { 4 }$ Hence by Lemma 7.5.1 the integral converges and equals its principal value. 

$$
f (z)
$$

$$
z = \pm i, \pm i \sqrt {3}.
$$

$$
R > 3
$$

$$
z = i, i \sqrt {3}
$$

$$
\Gamma_ {R}
$$

$$
\begin{array}{r c l} \operatorname{Res} (f, i) & = & \lim _ {z \to i} \frac {z - i}{(z ^ {2} + 1) (z ^ {2} + 3)} \\ & = & \lim _ {z \to i} \frac {1}{(z + i) (z ^ {2} + 3)} \\ & = & \frac {1}{2 i (- 1 + 3)} \end{array}
$$

$$
\begin{array}{r l} \mathrm{Res} (f, i \sqrt {3}) & = \frac {1}{4 i} \\ & = \lim _ {z \to i \sqrt {3}} \frac {z - i \sqrt {3}}{(z ^ {2} + 1) (z ^ {2} + 3)} \\ & = \lim _ {z \to i \sqrt {3}} \frac {1}{(z ^ {2} + 1) (z + i \sqrt {3})} \\ & = \frac {1}{(- 3 + 1) 2 i \sqrt {3}} \\ & = \frac {- 1}{4 i \sqrt {3}}. \end{array}
$$

Hence 

$$
\begin{array}{r c l} \int_ {[ - R, R ]} f + \int_ {S _ {R}} f & = & \int_ {\Gamma_ {R}} f \\ & = & 2 \pi i \left(\mathrm{Res} (f, i) + \mathrm{Res} (f, i \sqrt {3})\right) \\ & = & 2 \pi i \left(\frac {1}{4 i} - \frac {1}{4 i \sqrt {3}}\right) \\ & = & \frac {\pi}{2} \left(1 - \frac {1}{\sqrt {3}}\right). \end{array}
$$

Now we show that the integral over $S _ { R }$ tends to 0 as $R \to \infty$ . For $z \ \mathrm { o n } \ S _ { R }$ we have that 

$$
| (z ^ {2} + 1) (z ^ {2} + 3) | \geq (| z | ^ {2} - 1) (| z | ^ {2} - 3) = (R ^ {2} - 1) (R ^ {2} - 3).
$$

Hence by the Estimation Lemma 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {1}{(R ^ {2} - 1) (R ^ {2} - 3)} \operatorname{length} (S _ {R}) = \frac {\pi R}{(R ^ {2} - 1) (R ^ {2} - 3)} \to 0
$$

as $R \to \infty$ 

Hence 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 3)} = \lim _ {R \to \infty} \int_ {[ - R, R ]} f = \frac {\pi}{2} \left(1 - \frac {1}{\sqrt {3}}\right).
$$

(ii) Note that 

$$
2 8 + 1 1 x ^ {2} + x ^ {4} = (x ^ {2} + 4) (x ^ {2} + 7).
$$

Let $f ( z ) = 1 / ( z ^ { 2 } + 4 ) ( z ^ { 2 } + 7 )$ . Note that $( x ^ { 2 } + 4 ) ( x ^ { 2 } + 7 ) \geq x ^ { 4 }$ so that $| f ( x ) | \leq 1 / x ^ { 4 }$ Hence by Lemma 7.5.1 the integral converges and equals its principal value. 

Now $f ( z )$ has simple poles at $z = \pm 2 i , \pm i { \sqrt { 7 } }$ . Suppose $R > { \sqrt { 7 } }$ . Then the poles at $z = 2 i , i \sqrt { 7 }$ are contained in the ‘D-shaped’ contour $\Gamma _ { R } .$ . Now 

$$
\begin{array}{r c l} \mathrm{Res} (f, 2 i) & = & \lim _ {z \to 2 i} \frac {z - 2 i}{(z ^ {2} + 4) (z ^ {2} + 7)} \\ & = & \lim _ {z \to 2 i} \frac {1}{(z + 2 i) (z ^ {2} + 7)} \\ & = & \frac {1}{4 i (- 4 + 7)} \end{array}
$$

$$
\begin{array}{r l} {\mathrm{Res} (f, i \sqrt {7})} & {= \frac {1}{1 2 i}} \\ & {= \lim _ {z \to i \sqrt {7}} \frac {z - i \sqrt {7}}{(z ^ {2} + 4) (z ^ {2} + 7)}} \\ & {= \lim _ {z \to i \sqrt {7}} \frac {1}{(z ^ {2} + 4) (z + i \sqrt {7})}} \\ & {= \frac {1}{(- 7 + 4) 2 i \sqrt {7}}} \\ & {= \frac {- 1}{6 i \sqrt {7}}.} \end{array}
$$

Hence 

$$
\begin{array}{r c l} \int_ {[ - R, R ]} f + \int_ {S _ {R}} f & = & \int_ {\Gamma_ {R}} f \\ & = & 2 \pi i \left(\mathrm{Res} (f, 2 i) + \mathrm{Res} (f, i \sqrt {7})\right) \\ & = & 2 \pi i \left(\frac {1}{1 2 i} - \frac {1}{6 i \sqrt {7}}\right) \\ & = & \frac {\pi}{3} \left(\frac {1}{2} - \frac {1}{\sqrt {7}}\right). \end{array}
$$

Now we show that the integral over $S _ { R }$ tends to 0 as $R \to \infty$ . For z on $S _ { R }$ we have that 

$$
| (z ^ {2} + 4) (z ^ {2} + 7) | \geq (| z | ^ {2} - 4) (| z | ^ {2} - 7) = (R ^ {2} - 4) (R ^ {2} - 7).
$$

Hence by the Estimation Lemma 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {1}{(R ^ {2} - 4) (R ^ {2} - 7)} \operatorname{length} (S _ {R}) = \frac {\pi R}{(R ^ {2} - 4) (R ^ {2} - 7)} \to 0
$$

as $R \to \infty$ 

Hence 

$$
\int_ {- \infty} ^ {\infty} \frac {1}{(x ^ {2} + 4) (x ^ {2} + 7)} = \lim _ {R \to \infty} \int_ {[ - R, R ]} f = \frac {\pi}{3} \left(\frac {1}{2} - \frac {1}{\sqrt {7}}\right).
$$

Solution 7.8 

Let 

$$
f (z) = \frac {e ^ {i z}}{z ^ {2} + 4 z + 5}.
$$

Then $\begin{array} { r } { | f ( x ) | \leq \frac { C } { x ^ { 2 } } } \end{array}$ for some constant $C > 0$ . Hence by Lemma 7.5.1 the integral $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists and is equal to its principal value. 

Now $f ( z )$ has poles when $z ^ { 2 } + 4 z + 5 = 0$ , i.e. at $z = - 2 \pm i$ . Both of these poles are simple. Let $\Gamma _ { R }$ denote the ‘D-shaped’ contour $[ - R , R ] + S _ { R }$ . Provided R is suficiently large, only the pole $\mathrm { a t } - 2 + i$ lies inside $\Gamma _ { R }$ . Now 

$$
\begin{array}{r c l} \mathrm{Res} (f, - 2 + i) & = & \lim _ {z \to - 2 + i} \frac {(z - (- 2 + i)) e ^ {i z}}{(z - (- 2 + i)) (z - (- 2 - i))} \\ & = & \lim _ {z \to - 2 + i} \frac {e ^ {i z}}{z - (- 2 - i)} \end{array}
$$

$$
{ \begin{array}{r l} {=} & {\frac {e ^ {i (- 2 + i)}}{- 2 + i - (- 2 - i)}} \\ {=} & {\frac {e ^ {- 1 - 2 i}}{2 i}.} \end{array} }
$$

Hence 

$$
\int_ {[ - R, R ]} f + \int_ {S _ {R}} f = \int_ {\Gamma_ {R}} f = 2 \pi i \left(\frac {e ^ {- 1 - 2 i}}{2 i}\right) = \pi e ^ {- 1} \cos 2 - i \pi e ^ {- 1} \sin 2.
$$

Let $z = x + i y$ be a point on $S _ { R } .$ Then $0 \leq y \leq R ,$ so $e ^ { - y } \leq 1$ 

$$
| e ^ {i z} | = | e ^ {i (x + i y)} | = | e ^ {- y} | \leq 1.
$$

Also, $| z ^ { 2 } + 4 z + 5 | \geq | z | ^ { 2 } - 4 | z | - 5 = R ^ { 2 } - 4 R - 5$ . Hence on $S _ { R }$ 

$$
| f (z) | \leq \frac {1}{R ^ {2} - 4 R + 5}.
$$

By the Estimation Lemma, 

$$
\left| \int_ {S _ {R}} f \right| \leq \frac {1}{R ^ {2} - 4 R + 5} \operatorname{length} (S _ {R}) = \frac {\pi R}{R ^ {2} - 4 R + 5} \rightarrow 0
$$

as $R \to \infty$ . Hence 

$$
\lim _ {R \to \infty} \int_ {[ - R, R ]} f = \pi e ^ {- 1} \cos 2 - i \pi e ^ {- 1} \sin 2.
$$

Taking the imaginary part we see that 

$$
\int_ {- \infty} ^ {\infty} \frac {\sin x}{x ^ {2} + 4 x + 5} d x = - \frac {\pi \sin 2}{e}.
$$

Solution 7.9 

(i) Let $z = e ^ { i t }$ so that cos $t = ( z + z ^ { - 1 } ) / 2$ and $d z = i e ^ { i t } d t = i z d z$ . Then 

$$
\begin{array}{r c l} \int_ {0} ^ {2 \pi} \frac {1}{1 3 + 5 \cos t} d t & = & \int_ {C _ {1}} \frac {1}{1 3 + 5 \left(\frac {z + z ^ {- 1}}{2}\right)} \frac {d z}{i z} \\ & = & \frac {2}{i} \int_ {C _ {1}} \frac {1}{5 z ^ {2} + 2 6 z + 5} d z. \end{array}
$$

(ii) Note that $5 z ^ { 2 } + 2 6 z + 5 = ( z + 5 ) ( 5 z + 1 )$ . Hence $f ( z )$ has simple poles at $z = - 5$ and $z = - 1 / 5$ 

We use Lemma 7.4.1(i) to calculate $\operatorname { R e s } ( f , - 1 / 5 )$ . Note that 

$$
\begin{array}{r c l} \mathrm{Res} (f, - 1 / 5) & = & \lim _ {z \to - 1 / 5} (z + 1 / 5) \frac {1}{(z + 5) (5 z + 1)} \\ & = & \lim _ {z \to - 1 / 5} \frac {5 z + 1}{5} \frac {1}{(z + 5) (5 z + 1)} \\ & = & \lim _ {z \to - 1 / 5} \frac {1}{5 z + 2 5} \\ & = & \frac {1}{2 4}. \end{array}
$$

(iii) Note that only the pole at $z = - 1 / 5$ lies inside $C _ { 1 }$ . Hence, by Cauchy’s Residue Theorem, 

$$
\begin{array}{r c l} \int_ {0} ^ {2 \pi} \frac {1}{1 3 + 5 \cos t} d t & = & \frac {2}{i} \int_ {C _ {1}} \frac {1}{5 z ^ {2} + 2 6 z + 5} d z \\ & = & 2 \pi i \times \frac {2}{i} \times \mathrm{Res} (f, - 1 / 5) \\ & = & 2 \pi i \times \frac {2}{i} \times \frac {1}{2 4} \\ & = & \pi / 6. \end{array}
$$

## Solution 7.10

Denote by C the unit circle $C ( t ) = e ^ { i t } , 0 \leq t \leq 2 \pi .$ 

(i) Substitute $z = e ^ { i t }$ . Then $d z = i e ^ { i t } d t = i z d t$ so that $d t = d z / i z$ and [0, 2π] transforms to C. Also, cos $t = ( z + z ^ { - 1 } ) / 2$ . Hence 

$$
\int_ {0} ^ {2 \pi} 2 \cos^ {3} t + 3 \cos^ {2} t d t = \int_ {C} \left(\frac {(z + z ^ {- 1}) ^ {3}}{4} + \frac {3 (z + z ^ {- 1}) ^ {2}}{4}\right) \frac {d z}{i z}.
$$

Now 

$$
\begin{array}{r c l} \frac {(z + z ^ {- 1}) ^ {3}}{4} & = & \frac {z ^ {3} + 3 z + 3 z ^ {- 1} + z ^ {- 3}}{4}, \\ \frac {(z + z ^ {- 1}) ^ {2}}{4} & = & \frac {3 z ^ {2} + 6 + 3 z ^ {- 1}}{4}. \end{array}
$$

Hence 

$$
\begin{array}{l} \int_ {0} ^ {2 \pi} 2 \cos^ {3} t + 3 \cos^ {2} t d t \\ = \int_ {C} \frac {1}{i} \left(\frac {1}{4 z ^ {4}} + \frac {3}{4 z ^ {3}} + \frac {3}{4 z ^ {2}} + \frac {3}{2 z} + \frac {3}{4} + \frac {2 z}{4} + \frac {z ^ {2}}{4}\right) d z. \end{array}
$$

Now the integrand has a pole of order 4 at $z = 0$ , which is inside $C ,$ and no other poles. We can immediately read of the residue at $z = 0$ as the coeficient of $1 / z ,$ namely $3 / 2 i$ . Hence by the Residue Theorem 

$$
\int_ {0} ^ {2 \pi} 2 \cos^ {3} t + 3 \cos^ {2} t d t = 2 \pi i \frac {3}{2 i} = 3 \pi .
$$

(ii) As before, substitute $z = e ^ { i t }$ . Then $d t \ : = \ : d z / i z$ , cos $t = ( z + z ^ { - 1 } ) / 2$ and [0, 2π] transforms to C. Hence 

$$
\int_ {0} ^ {2 \pi} {\frac {1}{1 + \cos^ {2} t}} d t = \int_ {C} {\frac {1}{1 + (z + z ^ {- 1}) ^ {2} / 4}} {\frac {d z}{i z}} = {\frac {1}{i}} \int_ {C} {\frac {4 z}{z ^ {4} + 6 z ^ {2} + 1}} d z
$$

Let 

$$
f (z) = \frac {4 z}{z ^ {4} + 6 z ^ {2} + 1}.
$$

This has poles where the denominator vanishes. The denominator is a quadratic in $z ^ { 2 }$ and we can find the zeros by the quadratic formula. Hence $f ( z )$ has poles where 

$$
z ^ {2} = \frac {- 6 \pm \sqrt {3 6 - 4}}{2} = - 3 \pm 2 \sqrt {2}.
$$

Now $- 3 - 2 \sqrt { 2 } < - 1$ . Hence the poles at $z = \pm i { \sqrt { 3 + 2 { \sqrt { 2 } } } }$ lie outside C. Note that $- 1 < - 3 + 2 \sqrt { 2 } < 0$ . Hence there are poles at $z = \pm i \sqrt { 3 - 2 \sqrt { 2 } }$ that lie inside C. Both of these poles are simple. 

We have that 

$$
\begin{array}{l l} \operatorname{Res} \left(f, i \sqrt {3 - 2 \sqrt {2}}\right) \\ = & \lim _ {z \to i \sqrt {3 - 2 \sqrt {2}}} \frac {(z - i \sqrt {3 - 2 \sqrt {2}}) 4 z}{(z - i \sqrt {3 - 2 \sqrt {2}}) (z + i \sqrt {3 - 2 \sqrt {2}}) (z ^ {2} - (- 3 - 2 \sqrt {2}))} \\ = & \lim _ {z \to i \sqrt {3 - 2 \sqrt {2}}} \frac {4 z}{(z + i \sqrt {3 - 2 \sqrt {2}}) (z ^ {2} - (- 3 - 2 \sqrt {2}))} \\ = & \frac {4 i \sqrt {3 - 2 \sqrt {2}}}{2 i \sqrt {3 - 2 \sqrt {2}} (- 3 + 2 \sqrt {2} + 3 + 2 \sqrt {2})} \\ = & \frac {1}{2 \sqrt {2}} \end{array}
$$

and 

$$
\begin{array}{r l} & {\mathrm{Res} \left(f, - i \sqrt {3 - 2 \sqrt {2}}\right)} \\ & {= \lim _ {z \to - i \sqrt {3 - 2 \sqrt {2}}} \frac {(z + i \sqrt {3 - 2 \sqrt {2}}) 4 z}{(z + i \sqrt {3 - 2 \sqrt {2}}) (z - i \sqrt {3 - 2 \sqrt {2}}) (z ^ {2} - (- 3 - 2 \sqrt {2}))}} \\ & {= \lim _ {z \to - i \sqrt {3 - 2 \sqrt {2}}} \frac {4 z}{(z - i \sqrt {3 - 2 \sqrt {2}}) (z ^ {2} - (- 3 - 2 \sqrt {2}))}} \\ & {= \frac {- 4 i \sqrt {3 - 2 \sqrt {2}}}{- 2 i \sqrt {3 - 2 \sqrt {2}} (- 3 + 2 \sqrt {2} + 3 + 2 \sqrt {2})}} \\ & {= \frac {1}{2 \sqrt {2}}.} \end{array}
$$

Hence 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} \frac {1}{1 + \cos^ {2} t} d t} \\ & {= \frac {1}{i} \int_ {C} \frac {4 z}{z ^ {4} + 6 z ^ {2} + 1} d z} \\ & {= \frac {1}{i} 2 \pi i \left(\mathrm{Res} \left(f, i \sqrt {3 - 2 \sqrt {2}}\right) + \mathrm{Res} \left(f, - i \sqrt {3 - 2 \sqrt {2}}\right)\right)} \\ & {= 2 \pi \left(\frac {1}{2 \sqrt {2}} + \frac {1}{2 \sqrt {2}}\right)} \\ & {= \sqrt {2} \pi .} \end{array}
$$

Solution 7.11 

Let 

$$
f (z) = \frac {1}{z ^ {4}} \cot \pi z = \frac {\cos \pi z}{z ^ {4} \sin \pi z}
$$

Then f has poles when the denominator vanishes, i.e. poles at $z = n , n \in \mathbb { Z }$ . The pole at $z = n , n \neq 0$ , is simple and by Lemma 7.4.1(ii) we have that 

$$
\mathrm{Res} (f, n) = \frac {\cos \pi n}{4 n ^ {3} \sin \pi n + n ^ {4} \pi \cos \pi n} = \frac {1}{\pi n ^ {4}}.
$$

When $z = 0$ , we use the expansion for cot z: 

$$
\cot z = \frac {1}{z} - \frac {z}{3} - \frac {z ^ {3}}{4 5} - \frac {2 z ^ {5}}{9 4 5} - \dots .
$$

Hence 

$$
\frac {\cot \pi z}{z ^ {4}} = \frac {1}{\pi z ^ {5}} - \frac {\pi}{3 z ^ {3}} - \frac {\pi^ {3}}{4 5 z} - \frac {2 \pi^ {5} z}{9 4 5} - \dots
$$

so that $z = 0$ is a pole of order 5 and we can read of the residue as the coeficient of $1 / z .$ Hence $\operatorname { R e s } ( f , 0 ) = - \pi ^ { 3 } / 4 5$ 

Consider the square contour $C _ { N }$ described in 7.5.4. The poles at $z = - N , \dots , 0 , \dots , N$ lie inside $C _ { N }$ . Hence, by Cauchy’s Residue Theorem 

$$
\begin{array}{r c l} \int_ {C _ {N}} f & = & 2 \pi i \sum_ {n = - N} ^ {N} \mathrm{Res} (f, n) \\ & = & 2 \pi i \left(\sum_ {n = - N} ^ {- 1} \frac {1}{\pi n ^ {4}} - \frac {\pi^ {3}}{4 5} + \sum_ {n = 1} ^ {N} \frac {1}{\pi n ^ {4}}\right) \\ & = & 2 \pi i \left(\frac {2}{\pi} \sum_ {n = 1} ^ {N} \frac {1}{n ^ {4}} - \frac {\pi^ {3}}{4 5}\right). \end{array}
$$

By Lemma 7.5.2, we have for $z \ \mathrm { o n } \ C _ { N }$ 

$$
| f (z) | \leq \frac {M}{| z | ^ {4}} \leq \frac {M}{N ^ {4}}.
$$

Also, length $( C _ { N } ) = 4 ( 2 N + 1 )$ . By the Estimation Lemma, 

$$
\left| \int_ {C _ {N}} f \right| \leq \frac {4 M (2 N + 1)}{N ^ {4}} \rightarrow 0
$$

as $N \to \infty$ . Hence 

$$
\lim _ {N \to \infty} \frac {2}{\pi} \sum_ {n = 1} ^ {N} \frac {1}{n ^ {4}} - \frac {\pi^ {3}}{4 5} = 0
$$

and rearranging this gives 

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {4}} = \frac {\pi^ {4}}{9 0}.
$$

(This method doesn’t work for $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 3 }$ . If we write $f ( z ) = z ^ { - 3 }$ cot $\pi z$ then $\operatorname { R e s } ( f , n ) =$ $1 / \pi n ^ { 3 }$ for $n \neq 0$ and $\operatorname { R e s } ( f , 0 ) = 0 .$ P Summing over the residues we get 

$$
\sum_ {n = - N} ^ {N} \frac {1}{\pi n ^ {3}} = \sum_ {n = - N} ^ {- 1} \frac {1}{\pi n ^ {3}} + \sum_ {n = 1} ^ {N} \frac {1}{\pi n ^ {3}} + 0
$$

and the first two terms cancel, as $( - n ) ^ { 3 } = n ^ { 3 }$ . So the residues on the negative integers cancel with the residues at the positive integers. Suppose we took a square contour that just enclosed the poles at the positive integers, say a square contour with corners at 

$$
\frac {1}{2} + i N, \frac {1}{2} - i N, N + \frac {1}{2} + i N, N + \frac {1}{2} - i N
$$

(draw a picture!) then we cannot bound $f ( z )$ on the edge from $\begin{array} { r } { \frac { 1 } { 2 } + i N , \frac { 1 } { 2 } - i N } \end{array}$ in such a way that the Estimation Lemma will then ensure that $\mid \int f \mid$ tends to zero. In fact, there is no known closed formula for $\textstyle \sum _ { n = 1 } ^ { \infty } 1 / n ^ { 3 }$ R. See http://en.wikipedia.org/wiki/Apery’s constant.) 

## Solution 7.12

Suppose f has Laurent series $\scriptstyle \sum _ { n = - \infty } ^ { \infty } a _ { n } ( z - z _ { 0 } ) ^ { n }$ valid on the annulus $\{ z \in \mathbb { C } \mid R _ { 1 } <$ $| z - z _ { 0 } | < R _ { 2 } \}$ P. By Theorem 6.2.1 the coeficients $a _ { n }$ are given by 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} d z
$$

where $C _ { r }$ is a circular path described anticlockwise centred at $z _ { \mathrm { 0 } }$ and with radius r, where $r$ is chosen such that $R _ { 1 } < r < R _ { 2 }$ 

(i) We calculate that Laurent series of $f ( z ) = 1 / z ( z - 1 )$ valid on the annulus $\{ z \in \mathbb { C } \mid$ $0 < | z | < 1 \}$ . Here $z _ { 0 } = 0$ . Choose $r \in ( 0 , 1 )$ . We have that 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{z ^ {n + 1}} d z = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {1}{z ^ {n + 2} (z - 1)} d z
$$

where $C _ { r }$ is the circular path with centre 0 and radius $r \in \mathsf { \Gamma } ( 0 , 1 )$ , described once anticlockwise. 

It is straightforward to locate the singularities of the integrand. For all $n \in \mathbb { Z }$ the integrand has a simple pole at 1. When $n \geq - 1$ , the integrand also has a pole of order $n + 2$ at 0. 

For $n = - 2 , - 3 , . . .$ . the integrand has no poles inside $C _ { r }$ when $r \ < \ 1$ . Hence, by Cauchy’s Residue Theorem, $a _ { n } = 0$ for $n = - 2 , - 3 , . . .$ . For $n \geq - 1$ , the pole at 0 lies inside $C _ { r }$ . We can calculate the residue of the integrand at 0 by using, for example, Lemma 7.4.2. Here 

$$
\begin{array}{r c l} \operatorname{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 0\right) & = & \lim _ {z \to 0} \frac {1}{(n + 1) !} \frac {d ^ {n + 1}}{d z ^ {n + 1}} \left(z ^ {n + 2} \frac {1}{z ^ {n + 2} (z - 1)}\right) \\ & = & \lim _ {z \to 0} \frac {1}{(n + 1) !} \frac {d ^ {n + 1}}{d z ^ {n + 1}} \left(\frac {1}{z - 1}\right) \\ & = & \lim _ {z \to 0} \frac {1}{(n + 1) !} (- 1) ^ {n} (n + 1)! \frac {1}{(z - 1) ^ {n + 1}} = - 1. \end{array}
$$

Hence, by Cauchy’s Residue Theorem, $a _ { n } = - 1$ for $n = - 1 , 0 , 1 , 2 , . . .$ . Hence $f$ has Laurent series 4 

$$
f (z) = - \frac {1}{z} - 1 - z - z ^ {2} - z ^ {3} - \dots
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 0 < | z | < 1 \}$ 

We can check this directly by noting that 

$$
{ \begin{array}{l l l} {\frac {1}{z (z - 1)}} & = & {\frac {- 1}{z (1 - z)}} \\ & = & {\frac {- 1}{z} (1 + z + z ^ {2} + z ^ {3} + \dots)} \\ & = & {\frac {- 1}{z} - 1 - z - z ^ {2} - z ^ {3} - \dots} \end{array} }
$$

valid for $0 ~ < ~ | z | ~ < ~ 1$ (where we have used the sum to infinity of the geometric progression $1 + z + z ^ { 2 } + \cdots = 1 / ( 1 - z ) )$ . 

(ii) We calculate the Laurent series of f valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z | < \infty \}$ Here $z _ { 0 } = 0$ and $a _ { n }$ is given by 

$$
\frac {1}{2 \pi i} \int_ {C _ {r}} \frac {1}{z ^ {n + 2} (z - 1)} d z
$$

where $C _ { r }$ is the circular path with centre 0 and radius r where r is now chosen such that $r \in ( 1 , \infty )$ . The integrand has, for all $n \in \mathbb { Z } ,$ a simple pole at $z = 1$ and, for $n \geq - 1$ , a pole of order $n + 2$ at 0. Both of these poles lie inside $C _ { r }$ 

We have already calculated, for $n \geq - 1$ , the residue of the pole at 0. Indeed, 

$$
\mathrm{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 0\right) = - 1
$$

for $n \geq - 1$ . The residue of the pole at 1 is given by 

$$
\operatorname{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 1\right) = \lim _ {z \rightarrow 1} (z - 1) \frac {1}{z ^ {n + 2} (z - 1)} = 1.
$$

Hence, by Cauchy’s Residue Theorem, 

$$
a _ {n} = \left\{ \begin{array}{l l} \operatorname{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 0\right) + \operatorname{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 1\right) = 0, \text {for} n \geq - 1, \\ \operatorname{Res} \left(\frac {1}{z ^ {n + 2} (z - 1)}, 1\right) = 1, \text {for} n = - 2, - 3, \ldots . \end{array} \right.
$$

Hence f has Laurent series 

$$
f (z) = \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \frac {1}{z ^ {4}} + \dots
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z | < \infty \}$ 

To check this directly, first observe that 

$$
\left(1 - \frac {1}{z}\right) ^ {- 1} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots
$$

provided that $| z | > 1$ , by summing the geometric progression. Hence 

$$
\begin{array}{r c l} \frac {1}{z (z - 1)} & = & \frac {1}{z ^ {2} \left(1 - \frac {1}{z}\right)} = \frac {1}{z ^ {2}} \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots\right) \\ & = & \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \frac {1}{z ^ {4}} + \dots \end{array}
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z | < \infty \}$ 

(iii) We calculate the Laurent series of f valid on the annulus $\left\{ z \in \mathbb { C } \mid 0 < | z - 1 | < 1 \right\}$ Here $z _ { 0 } = 1$ and $a _ { n }$ is given by 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - 1) ^ {n + 1}} d z = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {1}{z (z - 1) ^ {n + 2}} d z
$$

where $C _ { r }$ is the circular path with centre 1 and radius $^ { r , }$ described once anticlockwise, where r is chosen such that $r \in ( 0 , 1 )$ . The integrand has, for all $n \in \mathbb { Z } ,$ , a simple pole at 0 and, for $n \geq - 1$ , a pole of order $n + 2$ at 1. $\mathrm { A s } < 1$ , only the pole at 1 lies inside $C _ { r }$ . Hence, by Cauchy’s Residue Theorem, $a _ { n } = 0$ for $n = - 2 , - 3 , - 4 , . .$ . and 

$$
a _ {n} = \operatorname{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 1\right)
$$

for $n \geq - 1$ . Using Lemma 7.4.2 we have that 

$$
\begin{array}{r c l} \operatorname{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 1\right) & = & \lim _ {z \to 1} \frac {1}{(n + 1) !} \frac {d ^ {n + 1}}{d z ^ {n + 1}} \left((z - 1) ^ {n + 2} \frac {1}{z (z - 1) ^ {n + 2}}\right) \\ & = & \lim _ {z \to 1} \frac {1}{(n + 1) !} \frac {d ^ {n + 1}}{d z ^ {n + 1}} \left(\frac {1}{z}\right) \\ & = & \lim _ {z \to 1} \frac {1}{(n + 1) !} (n + 1)! \frac {1}{z ^ {n + 2}} (- 1) ^ {n + 1} = (- 1) ^ {n + 1}. \end{array}
$$

Hence f has Laurent series 

$$
f (z) = \frac {1}{z - 1} - 1 + (z - 1) - (z - 1) ^ {2} + (z - 1) ^ {3} - \dots .
$$

To check this directly, it is convenient to change variables and let $w = z - 1$ . Then 

$$
{\frac {1}{z (z - 1)}} = {\frac {1}{w (w + 1)}} = {\frac {1}{w}} \left(1 - w + w ^ {2} - w ^ {3} + \dots\right)
$$

where we have used the fact that 

$$
{\frac {1}{1 + w}} = {\frac {1}{1 - (- w)}} = 1 - w + w ^ {2} - w ^ {3} + \dots ,
$$

summing the geometric progression. Hence 

$$
f (z) = \frac {1}{z - 1} - 1 + (z - 1) - (z - 1) ^ {2} + (z - 1) ^ {3} - \dots .
$$

valid on the annulus $\left\{ z \in \mathbb { C } \mid 0 < | z - 1 | < 1 \right\}$ 

(iv) We calculate the Laurent series of f valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z - 1 | < \infty \}$ Hence $z _ { 0 } = 1$ and $a _ { n }$ is given by 

$$
a _ {n} = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {f (z)}{(z - 1) ^ {n + 1}} d z = \frac {1}{2 \pi i} \int_ {C _ {r}} \frac {1}{z (z - 1) ^ {n + 2}} d z
$$

where $C _ { r }$ is the circular path with centre 1 and radius $^ { r , }$ described once anticlockwise, where r is chosen such that $r \in ( 1 , \infty )$ . The integrand has, for all $n \in \mathbb { Z }$ , a simple pole at 0 and, for $n \geq - 1$ , a pole of order $n + 2$ at 1. Both of these poles lie inside $C _ { r }$ . We have already calculated that, for $n \geq 1$ 

$$
\mathrm{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 1\right) = (- 1) ^ {n + 1}.
$$

The residue of the pole at 0 is given by 

$$
\operatorname{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 0\right) = \lim _ {z \to 0} z \frac {1}{z (z - 1) ^ {n + 2}} = (- 1) ^ {n + 2} = (- 1) ^ {n}.
$$

We can now calculate the coeficients $a _ { n }$ by using Cauchy’s Residue Theorem. When $n \geq - 1$ we have that 

$$
a _ {n} = \operatorname{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 0\right) + \operatorname{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 1\right) = (- 1) ^ {n} + (- 1) ^ {n + 1} = 0.
$$

When $n = - 2 , - 3 , . . .$ . we have that 

$$
a _ {n} = \mathrm{Res} \left(\frac {1}{z (z - 1) ^ {n + 2}}, 1\right) = (- 1) ^ {n}.
$$

Hence f has Laurent series 

$$
f (z) = \frac {1}{(z - 1) ^ {2}} - \frac {1}{(z - 1) ^ {3}} + \frac {1}{(z - 1) ^ {4}} - \dots
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z - 1 | < \infty \}$ 

To see this directly we again change variables and let $w = z - 1$ . Hence 

$$
\begin{array}{r c l} \frac {1}{z (z - 1)} & = & \frac {1}{w (w + 1)} \\ & = & \frac {1}{w ^ {2} \left(1 + \frac {1}{w}\right)} \\ & = & \frac {1}{w ^ {2}} \left(1 - \frac {1}{w} + \frac {1}{w ^ {2}} - \frac {1}{w ^ {3}} + \dots\right) \\ & = & \frac {1}{w ^ {2}} - \frac {1}{w ^ {3}} + \frac {1}{w ^ {4}} - \dots \end{array}
$$

for $| w | > 1$ , by summing the geometric progression. Hence 

$$
f (z) = \frac {1}{(z - 1) ^ {2}} - \frac {1}{(z - 1) ^ {3}} + \frac {1}{(z - 1) ^ {4}} - \dots
$$

valid on the annulus $\{ z \in \mathbb { C } \mid 1 < | z - 1 | < \infty \}$ 

## Solution 7.13

We use the same notation as in 7.5.2: S<sub>R</sub> denotes the positive semi-circle with centre 0 and radius $R , \Gamma _ { R }$ denotes the contour $[ - R , R ] + S _ { R }$ 

We will actually integrate 

$$
f (z) = \frac {z e ^ {i z}}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})}.
$$

Note that $| f ( x ) | \leq C / | x | ^ { 3 }$ for some constant $C > 0$ . Hence by Lemma 7.5.1 the integral $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists and is equal to its principal value. 

This has poles where the denominator vanishes, i.e. at $z = \pm i a , \pm i b$ , and all of these poles are simple. If R is taken to be larger than b then the poles inside $\Gamma _ { R }$ occur at $z = i a , i b$ We can calculate 

$$
\begin{array}{r c l} \mathrm{Res} (f, i a) & = & \lim _ {z \to i a} \frac {(z - i a) z e ^ {i z}}{(z - i a) (z + i a) (z ^ {2} + b ^ {2})} \\ & = & \lim _ {z \to i a} \frac {z e ^ {i z}}{(z + i a) (z ^ {2} + b ^ {2})} \\ & = & \frac {i a e ^ {- a}}{2 i a (b ^ {2} - a ^ {2})} \\ & = & \frac {e ^ {- a}}{2 (b ^ {2} - a ^ {2})}. \end{array}
$$

Similarly, 

$$
\begin{array}{r c l} \mathrm{Res} (f, i b) & = & \lim _ {z \to i b} \frac {(z - i b) z e ^ {i z}}{(z - i b) (z + i b) (z ^ {2} + a ^ {2})} \\ & = & \lim _ {z \to i b} \frac {z e ^ {i z}}{(z + i b) (z ^ {2} + a ^ {2})} \\ & = & \frac {i b e ^ {- b}}{2 i b (- b ^ {2} + a ^ {2})} \\ & = & \frac {- e ^ {- b}}{2 (b ^ {2} - a ^ {2})}. \end{array}
$$

Hence 

$$
\begin{array}{r c l} \int_ {[ - R, R ]} f d z + \int_ {S _ {R}} f d z & = & \int_ {\Gamma_ {R}} f d z \\ & = & 2 \pi i (\mathrm{Res} (f, i a) + R e s (f, i b)) \\ & = & \frac {2 \pi i}{2 (b ^ {2} - a ^ {2})} (e ^ {- a} - e ^ {- b}) \end{array}
$$

provided that $R > b$ 

Now if z is a point on $S _ { R }$ then $| z | > R$ . Hence 

$$
| (z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2}) | \geq (| z | ^ {2} - a ^ {2}) (| z | ^ {2} - b ^ {2}) = (R ^ {2} - a ^ {2}) (R ^ {2} - b ^ {2}).
$$

Also, writing $z = x + i y$ so that $0 \le y \le R$ , we have that $| e ^ { i z } | = | e ^ { i ( x + i y ) } | = | e ^ { - y + i x } | =$ $| e ^ { - y } | \leq 1$ . Hence 

$$
| f (z) | \leq \frac {R}{(R ^ {2} - a ^ {2}) (R ^ {2} - b ^ {2})}.
$$

By the Estimation Lemma, 

$$
\int_ {S _ {R}} f (z) d z \leq \frac {R}{(R ^ {2} - a ^ {2}) (R ^ {2} - b ^ {2})} \operatorname{length} (S _ {R}) = \frac {\pi R ^ {2}}{(R ^ {2} - a ^ {2}) (R ^ {2} - b ^ {2})}
$$

which tends to zero as $R \to \infty$ . Hence 

$$
\int_ {[ - R, R ]} f d z = \frac {\pi i}{(b ^ {2} - a ^ {2})} (e ^ {- a} - e ^ {- b}).
$$

By taking the imaginary part, we see that 

$$
\int_ {- R} ^ {R} \frac {x \sin x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} d x = \frac {\pi}{(b ^ {2} - a ^ {2})} (e ^ {- a} - e ^ {- b}).
$$

(As a check to see if we have made a mistake, note that the real part is zero. Hence 

$$
\int_ {- \infty} ^ {\infty} \frac {x \cos x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} d x = 0.
$$

This is obvious as the integrand is an even function, and so must integrate (from $- \infty$ to ) to zero.) 

## Solution 7.14

Let 

$$
f (z) = \frac {\cot \pi z}{z ^ {2} + a ^ {2}}, a \neq 0.
$$

As 

$$
f (z) = \frac {\cos \pi z}{(z ^ {2} + a ^ {2}) \sin \pi z}
$$

this has poles where the denominator vanishes, i.e. poles at $z = \pm i a$ and at $z = n , n \in \mathbb { Z }$ These poles are all simple. We can calculate 

$$
\begin{array}{r c l} \mathrm{Res} (f, i a) & = & \lim _ {z \to i a} \frac {(z - i a) \cos \pi z}{(z - i a) (z + i a) \sin \pi z} \\ & = & \lim _ {z \to i a} \frac {\cos \pi z}{(z + i a) \sin \pi z} \\ & = & \frac {\cos i \pi a}{2 i a \sin i \pi a} \\ & = & \frac {\cosh \pi a}{- 2 a \sinh \pi a} \\ & = & \frac {- \coth \pi a}{2 a} \end{array}
$$

using the facts that cos $i z = \cosh z ,$ sin $i z = i \sinh z$ . Similarly, 

$$
\begin{array}{r c l} \mathrm{Res} (f, - i a) & = & \lim _ {z \to - i a} \frac {(z + i a) \cos \pi z}{(z + i a) (z - i a) \sin \pi z} \\ & = & \lim _ {z \to - i a} \frac {\cos \pi z}{(z - i a) \sin \pi z} \\ & = & \frac {\cos (- i \pi a)}{- 2 i a \sin (- i \pi a)} \\ & = & \frac {\cosh \pi a}{- 2 a \sinh \pi a} \\ & = & \frac {- \coth \pi a}{2 a}. \end{array}
$$

For $z = n$ , we use Lemma 7.4.1(ii) to see that 

$$
\operatorname{Res} (f, n) = \frac {\cos \pi n}{2 n \sin \pi n + (n ^ {2} + a ^ {2}) \pi \cos \pi n} = \frac {1}{\pi (n ^ {2} + a ^ {2})}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/30d7324d91cd30e285c15167e78a963db80743146fb6d866c21e1977b9c3db35.jpg)



Figure 14.3: The contour $C _ { N }$ encloses the poles at $- N , \dots , - 1 , 0 , 1 , \dots , N$ and at $- i a .$ , ia $( { \mathrm { i f ~ } } N > | a | )$ .


(Note that unlike in the previous question this is valid for $z = 0$ as well. This is because $f ( z )$ does not have a pole at $z = 0$ and so we have a simple pole at $z = 0$ for $f ( z ) \cot \pi z . )$ 

Let $C _ { N }$ denote the square contour as described in $\ S 7 . 5 . 4 ;$ see Figure 14.3. If $N > | a |$ then $C _ { N }$ encloses the poles at $z = - N , \dots , 0 , \dots , N$ and $z = \pm i a$ . Hence by Cauchy’s Residue Theorem 

$$
\begin{array}{r c l} \int_ {C _ {N}} f & = & 2 \pi i \left(\sum_ {n = - N} ^ {N} \mathrm{Res} (f, n) + \mathrm{Res} (f, i a) + \mathrm{Res} (f, - i a)\right) \\ & = & 2 \pi i \left(\sum_ {n = - N} ^ {N} \frac {1}{\pi (n ^ {2} + a ^ {2})} - \frac {\coth \pi a}{2 a} - \frac {\coth \pi a}{2 a}\right) \\ & = & 2 \pi i \left(\sum_ {n = - N} ^ {- 1} \frac {1}{\pi (n ^ {2} + a ^ {2})} + \frac {1}{\pi a ^ {2}} + \sum_ {n = 1} ^ {N} \frac {1}{\pi (n ^ {2} + a ^ {2})} - \frac {1}{a} \coth \pi a\right) \\ & = & 2 \pi i \left(2 \sum_ {n = 1} ^ {N} \frac {1}{\pi (n ^ {2} + a ^ {2})} + \frac {1}{\pi a ^ {2}} - \frac {1}{a} \coth \pi a\right) \end{array}
$$

Note that if $z$ is on $C _ { N }$ then $| z ^ { 2 } + a ^ { 2 } | \geq | z | ^ { 2 } - a ^ { 2 } \geq N ^ { 2 } - a ^ { 2 }$ . Hence, by the bound on cot $\pi z$ from Lemma 7.5.2, and the Estimation Lemma we have that 

$$
\left| \int_ {C _ {N}} f \right| \leq \frac {4 M (2 N + 1)}{N ^ {2} - a ^ {2}}
$$

(as $\mathrm { l e n g t h } ( C _ { N } ) = 4 ( 2 N + 1 ) )$ , which tends to zero as $N \to \infty$ . Hence 

$$
\lim _ {N \rightarrow \infty} 2 \pi i \left(2 \sum_ {n = 1} ^ {N} \frac {1}{\pi \left(n ^ {2} + a ^ {2}\right)} + \frac {1}{\pi a ^ {2}} - \frac {1}{a} \coth \pi a\right) = 0
$$

and rearranging this gives 

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n ^ {2} + a ^ {2}} = \frac {\pi}{2 a} \coth \pi a - \frac {1}{2 a ^ {2}}.
$$

## Solution 7.15

(i) Let $f ( z ) = e ^ { z } / z$ . Note that $e ^ { z }$ is holomorphic and non-zero on $\mathbb { C }$ and that $1 / z$ is holomorphic on C except at $z = 0$ where it has a simple pole. Hence $f ( z )$ has a simple pole at $z = 0$ 

By Lemma 7.4.1(i), we have 

$$
\mathrm{Res} (f, 0) = \lim _ {z \to 0} z \frac {e ^ {z}}{z} = \lim _ {z \to 0} e ^ {z} = 1.
$$

Noting that 0 lies inside $C _ { 1 }$ , Cauchy’s Residue Theorem tells us that 

$$
\int_ {C _ {1}} \frac {e ^ {z}}{z} d z = 2 \pi i \operatorname{Res} (f, 0) = 2 \pi i.
$$

(ii) Let $z = e ^ { i t }$ . Then $d z = i e ^ { i t } d t = i z d t$ . As z moves along $C _ { 1 }$ , we have that t varies between 0 and 2π. Hence, noting that $z = e ^ { i t } = \cos t + i \sin t$ 2 

$$
\begin{array}{r c l} {2 \pi i} & {=} & {\int_ {C _ {1}} \frac {e ^ {z}}{z} d z} \\ & {=} & {\int_ {0} ^ {2 \pi} \frac {e ^ {\cos t + i \sin t}}{e ^ {i t}} i e ^ {i t} d t} \\ & {=} & {i \int_ {0} ^ {2 \pi} e ^ {\cos t + i \sin t} d t} \\ & {=} & {i \int_ {0} ^ {2 \pi} e ^ {\cos t} e ^ {i \sin t} d t} \\ & {=} & {i \int_ {0} ^ {2 \pi} e ^ {\cos t} (\cos (\sin t) + i \sin (\sin t)) d t} \\ & {=} & {- \int_ {0} ^ {2 \pi} e ^ {\cos t} \sin (\sin t) d t + i \int_ {0} ^ {2 \pi} e ^ {\cos t} \cos (\sin t) d t} \end{array}
$$

Comparing real and imaginary parts gives the claimed integrals. 

## Solution 7.16

(i) Note that $e ^ { x } < 1 + e ^ { x }$ so that $1 / ( 1 + e ^ { x } ) < 1 / e ^ { x }$ . Hence 

$$
\frac {e ^ {a x}}{1 + e ^ {x}} \leq e ^ {(a - 1) x}.
$$

As $a \in ( 0 , 1 )$ , we have that $a - 1 < 0$ . Note that, if $x > 1$ , we can choose $C > 0$ such that $x ^ { 2 } \leq \dot { C } e ^ { ( 1 - a ) x }$ . Hence $e ^ { ( a - 1 ) x } \leq C / x ^ { 2 }$ , provided $x > 1$ . Hence the hypotheses of Lemma 7.5.1 hold so that $\textstyle \int _ { - \infty } ^ { \infty } f ( x )$ dx exists and is equal to the principal value lim $\begin{array} { r } { { \bf \nabla } . R  \infty \int _ { - R } ^ { R } f ( x ) d x } \end{array}$ 

(ii) Let $f ( z ) = e ^ { a z } / ( 1 { + } e ^ { z } )$ . Then f is holomorphic except when the denominator vanishes. $\operatorname { L e t } z = x + i y$ . The denominator vanishes precisely when $e ^ { x + i y } = - 1$ . Taking the modulus we have that $e ^ { x } = 1 , { \mathrm { ~ s o ~ } } x = 0$ . The solutions of $e ^ { i y } = - 1$ are precisely $y = ( 2 k + 1 ) \pi , k \in \mathbb { Z }$ . Hence $f$ has singularities at $z = ( 2 k + 1 ) \pi i , k \in \mathbb { Z }$ 

Write $f ( z ) = p ( z ) / q ( z )$ with $p ( z ) = e ^ { a z } , q ( z ) = 1 + e ^ { z }$ . As $q ^ { \prime } ( z ) = e ^ { z }$ , we have $q ^ { \prime } ( ( 2 k + 1 ) \pi i ) = - 1 \neq 0$ . So $( 2 k + 1 ) \pi i$ is a simple zero of $q .$ . As $p ( ( 2 k + 1 ) \pi i ) \neq 0$ , it follows that (2k + 1)πi is a simple pole, for each $k \in \mathbb { Z }$ 

From Lemma 7.4.1(ii), the residue at πi is $p ( \pi i ) / q ^ { \prime } ( \pi i ) = - e ^ { a \pi i }$ 

The locations of the poles are illustrated in Figure 14.4. 

(iii) The contour $\Gamma _ { R }$ is illustrated in Figure 14.4. The contour $\Gamma _ { R }$ winds once around the 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/42a40c20983e08b8ef8434a3aad5df833d256ab9e3b6df5a21c002b588133d55.jpg)



Figure 14.4: The poles of $f ( z ) = e ^ { a z } / ( 1 + e ^ { z } )$ and the contour $\Gamma _ { R } .$


pole at $\pi i$ but not around any other pole. Hence, by Cauchy’s Residue Theorem, 

$$
\int_ {\Gamma_ {R}} f = 2 \pi i \operatorname{Res} (f, \pi i) = - 2 \pi i e ^ {- a \pi i}.
$$

(iv) Choose the parametrisations 

$$
\gamma_ {1, R} (t) = t, - R \leq t \leq R
$$

and 

$$
\gamma_ {2, R} (t) = - t + 2 \pi i, - R \leq t \leq R
$$

(note that $\gamma _ { 2 , R } ( t )$ starts at $R + 2 \pi i$ and ends at $- R + 2 \pi i )$ . Then 

$$
\int_ {\gamma_ {1, R}} f = \int_ {- R} ^ {R} \frac {e ^ {a t}}{1 + e ^ {t}} d t
$$

and 

$$
\begin{array}{r c l} \int_ {\gamma_ {2, R}} f & = & \int_ {- R} ^ {R} \frac {e ^ {a (- t + 2 \pi i)}}{1 + e ^ {- t + 2 \pi i}} (- 1) d t \\ & = & - \int_ {- R} ^ {R} \frac {e ^ {a (s + 2 \pi i)}}{1 + e ^ {s + 2 \pi i}} d s (\mathrm{substituting} s = - t) \\ & = & - e ^ {2 \pi i a} \int_ {- R} ^ {R} \frac {e ^ {a s}}{1 + e ^ {s}} d s \\ & = & - e ^ {2 \pi i a} \int_ {\gamma_ {1, R}} f. \end{array}
$$

(v) First note that length $. ( \gamma _ { 2 , R } ) = 2 \pi$ $\operatorname { I f } z$ is a point on $\gamma _ { R , 2 }$ then $z = R + i t$ for some $0 \leq t \leq 2 \pi$ . Then, for z on $\gamma _ { R , 2 }$ we have 

$$
| f (z) | \leq \sup _ {t \in [ 0, 2 \pi ]} \frac {| e ^ {a (R + i t)} |}{| 1 + e ^ {R + i t} |} \leq \frac {e ^ {a R}}{e ^ {R} - 1}
$$

(where we have used the reverse triangle inequality to bound the denominator). Hence, by the Estimation Lemma, 

$$
\left| \int_ {\gamma_ {2, R}} f \right| \leq \frac {2 \pi e ^ {a R}}{e ^ {R} - 1} \rightarrow 0
$$

as $R \to \infty$ , as $0 < a < 1$ 

The case of $\gamma _ { R , 4 }$ is similar. Again, leng $\operatorname { \mathrm { \cdot h } } ( \gamma _ { 4 , R } ) = 2 \pi$ . If z is a point on $\gamma _ { R , 4 }$ then $z = - R + i t$ for some $0 \leq t \leq 2 \pi$ . Then, for z on γ<sub>R,4</sub> we have 

$$
| f (z) | \leq \sup _ {t \in [ 0, 2 \pi ]} \frac {| e ^ {a (- R + i t)} |}{| 1 + e ^ {- R + i t} |} \leq \frac {e ^ {- a R}}{1 - e ^ {- R}}.
$$

Hence, by the Estimation Lemma, 

$$
\left| \int_ {\gamma_ {4, R}} f \right| \leq \frac {2 \pi e ^ {- a R}}{1 - e ^ {- R}} \rightarrow 0
$$

as $R \to \infty .$ , as $0 < a < 1$ 

(vi) By parts (iii) and (iv) we know that 

$$
\begin{array}{r c l} - 2 \pi i e ^ {a \pi i} & = & \int_ {\Gamma_ {R}} f \\ & = & \int_ {\gamma_ {1, R}} f + \int_ {\gamma_ {2, R}} f + \int_ {\gamma_ {3, R}} f + \int_ {\gamma_ {4, R}} f \\ & = & (1 - e ^ {2 \pi i a}) \int_ {- R} ^ {R} \frac {e ^ {a x}}{1 + e ^ {x}} d x + \int_ {\gamma_ {2, R}} f + \int_ {\gamma_ {4, R}} f. \end{array}
$$

Letting $R \to \infty$ and using part (v) we see that 

$$
\lim _ {R \to \infty} \int_ {- R} ^ {R} \frac {e ^ {a x}}{1 + e ^ {x}} d x = - \frac {2 \pi i e ^ {a \pi i}}{1 - e ^ {2 \pi i a}} = \frac {\pi}{\sin \pi a}.
$$

