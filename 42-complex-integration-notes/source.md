## 4 <sub>.</sub> Com <sub>p</sub>lex i nte<sub>g</sub> ration : Ca uch<sub>y</sub> i nte<sub>g</sub> ra l theorem a nd Ca uch<sub>y</sub> i nte<sub>g</sub> ra l form u l a s

Definite in te<sub>g</sub>ra l o f a com<sub>p</sub>lex- va lued function o f a rea l varia ble 

C o n s i d e r a co m <sub>p</sub> l ex va l u ed fu n ct i o n $f ( t )$ of a rea l va r i a b l e t : 

$$
f (t) = u (t) + i v (t),
$$

w h i c h i s a ss u m ed to b e a <sub>p</sub> i ecew i se co n t i n u o u s fu n ct i o n d efi n ed i n t h e c l osed i n te rva l $a \leq t \leq b$ <sub>.</sub> T h e i n te<sub>g</sub> ra l of $f ( t )$ fro m $t = a$ to $t = b$ i s d efi n ed a s 

$$
\int_ {a} ^ {b} f (t) d t = \int_ {a} ^ {b} u (t) d t + i \int_ {a} ^ {b} v (t) d t.
$$

Pro<sub>p</sub> erties o f a com<sub>p</sub>lex in te<sub>g</sub>ra l with rea l varia ble o f in te<sub>g</sub>ra tion 

1 <sub>.</sub> 

$$
\mathsf {R e} \int_ {a} ^ {b} f (t) d t = \int_ {a} ^ {b} \mathsf {R e} f (t) d t = \int_ {a} ^ {b} u (t) d t.\tag{2.}
$$

$$
\operatorname{Im} \int_ {a} ^ {b} f (t) d t = \int_ {a} ^ {b} \operatorname{Im} f (t) d t = \int_ {a} ^ {b} v (t) d t.
$$

3 <sub>.</sub> 

$$
\int_ {a} ^ {b} [ \gamma_ {1} f _ {1} (t) + \gamma_ {2} f _ {2} (t) ] d t = \gamma_ {1} \int_ {a} ^ {b} f _ {1} (t) d t + \gamma_ {2} \int_ {a} ^ {b} f _ {2} (t) d t,
$$

w h e re $\gamma _ { 1 }$ a n d $\gamma _ { 2 }$ a re a n <sub>y</sub> co m <sub>p</sub> l ex co n sta n ts <sub>.</sub> 

4 <sub>.</sub> 

$$
\left| \int_ {a} ^ {b} f (t) d t \right| \leq \int_ {a} ^ {b} | f (t) | d t.
$$

To p rove (4) <sub>,</sub> we co n s i d e r 

$$
\left| \int_ {a} ^ {b} f (t) d t \right| = e ^ {- i \phi} \int_ {a} ^ {b} f (t) d t = \int_ {a} ^ {b} e ^ {- i \phi} f (t) d t,
$$

w h e re $\phi = \mathsf { A r g } \left( \int _ { a } ^ { b } f ( t ) ~ d t \right)$ <sub>.</sub> S i n ce $\left| \int _ { a } ^ { b } f ( t ) ~ d t \right|$ i s rea l we d ed u ce t h a t 

$$
\begin{array}{r l} \left| \int_ {a} ^ {b} f (t) d t \right| & = \mathsf {R e} \int_ {a} ^ {b} e ^ {- i \phi} f (t) d t = \int_ {a} ^ {b} \mathsf {R e} [ e ^ {- i \phi} f (t) ] d t \\ & \leq \int_ {a} ^ {b} | e ^ {- i \phi} f (t) | d t = \int_ {a} ^ {b} | f (t) | d t. \end{array}
$$

Exa m <sub>p</sub>le 

S u <sub>p p</sub> ose <sub>α</sub> i s rea l s h ow t h a t 

$$
| e ^ {2 \alpha \pi i} - 1 | \leq 2 \pi | \alpha |.
$$

Solution 

Let $f ( t ) = e ^ { i \alpha t }$ <sub>α</sub> a n d t a re rea l <sub>.</sub> We o bta i n 

$$
\left| \int_ {0} ^ {2 \pi} e ^ {i \alpha t} d t \right| \leq \int_ {0} ^ {2 \pi} | e ^ {i \alpha t} | d t = 2 \pi .
$$

T h e l eft- h a n d s i d e of t h e a b ove i n e<sub>q</sub> u a l i t<sub>y</sub> i s e<sub>q</sub> u a l to 

$$
\left| \int_ {0} ^ {2 \pi} e ^ {i \alpha t} d t \right| = \left| \frac {e ^ {i \alpha t}}{i \alpha} \right| _ {0} ^ {2 \pi} = \frac {| e ^ {2 \alpha \pi i} - 1 |}{| \alpha |}.
$$

C o m b i n i n <sub>g</sub> t h e res u l ts we o bta i n 

$$
| e ^ {2 \alpha \pi i} - 1 | \leq 2 \pi | \alpha |, \alpha \text {is real.}
$$

## Defi n ition of a contou r i nte<sub>g</sub> ra l

C o n s i d e r a c u rve C w h i c h i s a set of <sub>p</sub> o i n ts $z = ( x , y )$ i n t h e co m <sub>p</sub> l ex <sub>p</sub> l a n e d efi n ed b<sub>y</sub> 

$$
x = x (t), \quad y = y (t), \quad a \leq t \leq b,
$$

w h e re $x ( t )$ a n d $y ( t )$ a re co n t i n u o u s fu n ct i o n s of t h e rea l <sub>p</sub> a ra m ete r t <sub>.</sub> O n e m a<sub>y</sub> w r i te 

$$
z (t) = x (t) + i y (t), a \leq t \leq b.
$$

• T h e c u rve i s sa i d to b e sm o o th i f $z ( t )$ h a s co n t i n u o u s d e r i va t i ve $z ^ { \prime } ( t ) \neq 0$ fo r a l l <sub>p</sub> o i n ts a l o n <sub>g</sub> t h e c u rve <sub>.</sub> 

• A con to ur i s d efi n ed a s a c u rve co n s i st i n <sub>g</sub> of a fi n i te n u m b e r of s m o ot h c u rves j o i n ed e n d to e n d <sub>.</sub> A co n to u r i s sa i d to b e a sim<sub>p</sub>le closed con to ur i f t h e i n i t i a l a n d fi n a l va l u es of $z ( t )$ a re t h e sa m e a n d t h e co n to u r d o es n ot c ross i tse l f 

• Let $f ( z )$ b e a n <sub>y</sub> co m <sub>p</sub> l ex fu n ct i o n d efi n ed i n a d o m a i n D i n t h e co m <sub>p</sub> l ex <sub>p</sub> l a n e a n d l et C b e a n <sub>y</sub> co n to u r co n ta i n ed i n D w i t h i n i t i a l <sub>p</sub> o i n t $z _ { 0 }$ a n d te r m i n a l <sub>p</sub> o i n t <sub>z</sub> 

• We d i v i d e t h e co n to u r C i n to <sub>n</sub> s u b a rcs b<sub>y</sub> d i sc rete <sub>p</sub> o i n ts $z _ { 0 } , \ z _ { 1 } , \ z _ { 2 }$ $\ldots . . , z _ { n - 1 } , z _ { n } = z$ a r ra n <sub>g</sub> ed co n sec u t i ve l <sub>y</sub> a l o n <sub>g</sub> t h e d i rect i o n of i n - c rea s i n <sub>g</sub> t <sub>.</sub> 

• Let $\zeta _ { k }$ b e a n a r b i t ra r<sub>y p</sub> o i n t i n t h e s u b a rc $z _ { k } z _ { k + 1 }$ a n d fo r m t h e s u m 

$$
\sum_ {k = 0} ^ {n - 1} f (\zeta_ {k}) (z _ {k + 1} - z _ {k}).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/1444902d34e50f66bd2a96fc1c70a737717e733b166d1efed39675eb816f1b5b.jpg)



S u b d i v i s i o n of t h e co n to u r i n to <sub>n</sub> s u b a rcs b<sub>y</sub> d i sc rete <sub>p</sub> o i n ts $z _ { 0 } , z _ { 1 } , \dotsc$ $z _ { n - 1 } , z _ { n } = z$


We w r i te $\triangle z _ { k } = z _ { k + 1 } - z _ { k }$ <sub>.</sub> L e t $\lambda = \mathsf { m a x } | \triangle z _ { k } |$ a n d ta ke t h e l i m i t 

$$
\lim _ {\lambda \to 0 \atop n \to \infty} \sum_ {k = 0} ^ {n - 1} f (\zeta_ {k}) \triangle z _ {k}.
$$

T h e a b ove l i m i t i s d efi n ed to b e t h e con to ur in te<sub>g</sub>ra l of $f ( z )$ a l o n g t h e co n to u r C<sub>.</sub> 

If t h e a b ove l i m i t ex i sts t h e n t h e fu n ct i o n $f ( z )$ i s sa i d to b e in te-<sub>g</sub>ra ble a lon<sub>g</sub> the con tour C <sub>.</sub> 

If we w r i te 

$$
\frac {d z (t)}{d t} = \frac {d x (t)}{d t} + i \frac {d y (t)}{d t}, a \leq t \leq b,
$$

t h e n 

$$
\int_ {C} f (z) d z = \int_ {a} ^ {b} f (z (t)) \frac {d z (t)}{d t} d t.
$$

W r i t i n <sub>g</sub> $f ( z ) = u ( x , y ) + i v ( x , y )$ a n d $d z = d x + i d y$ <sub>,</sub> we h a ve 

$$
\begin{array}{r l} \int_ {C} f (z) d z & = \int_ {C} u d x - v d y + i \int_ {C} u d y + v d x \\ & = \int_ {a} ^ {b} \bigg [ u (x (t), y (t)) \frac {d x (t)}{d t} - v (x (t), y (t)) \frac {d y (t)}{d t} \bigg ] d t \\ & + i \int_ {a} ^ {b} \bigg [ u (x (t), y (t)) \frac {d y (t)}{d t} + v (x (t), y (t)) \frac {d x (t)}{d t} \bigg ] d t. \end{array}
$$

T h e u s u a l <sub>p</sub> ro <sub>p</sub> e rt i es of rea l l i n e i n te<sub>g</sub> ra l s a re ca r r i ed ove r to t h e i r co m <sub>p</sub> l ex co u n te r <sub>p</sub> a rts <sub>.</sub> S o m e of t h ese <sub>p</sub> ro <sub>p</sub> e rt i es a re : 

( i ) $\int _ { C } f ( z )$ d<sub>z</sub> i s i n d e <sub>p</sub> e n d e n t of t h e <sub>p</sub> a ra m ete r i za t i o n of $C _ { i }$ ; 

( i i ) $\int _ { - C } f ( z ) \ d z = - \int _ { C } f ( z ) \ d z$ <sub>,</sub> w h e re $- C$ i s t h e o <sub>p p</sub> os i te c u rve of $C ;$ 

( i i i ) T h e i n teg ra l s of $f ( z )$ a l o n <sub>g</sub> a st r i n <sub>g</sub> of co n to u rs i s e<sub>q</sub> u a l to t h e s u m of t h e i n te<sub>g</sub> ra l s of $f ( z )$ a l o n <sub>g</sub> ea c h of t h ese co n to u rs <sub>.</sub> 

## Exa m <sub>p</sub>le

Eva l u a te t h e i n te<sub>g</sub> ra l 

$$
\oint_ {C} \frac {1}{z - z _ {0}} d z,
$$

w h e re C i s a c i rc l e ce n te red a t $z _ { 0 }$ a n d of a n <sub>y</sub> ra d i u s <sub>.</sub> T h e <sub>p</sub> a t h i s t ra ced o u t o n ce i n t h e a n t i c l o c kw i se d i rect i o n 

Solution 

T h e c i rc l e ca n b e <sub>p</sub> a ra m ete ri zed b<sub>y</sub> 

$$
z (t) = z _ {0} + r e ^ {i t}, 0 \leq t \leq 2 \pi ,
$$

w h e re $r$ i s a n <sub>y</sub> <sub>p</sub> os i t i ve rea l n u m b e r <sub>.</sub> T h e co n to u r i n te<sub>g</sub> ra l b eco m es 

$$
\oint_ {C} \frac {1}{z - z _ {0}} d z = \int_ {0} ^ {2 \pi} \frac {1}{z (t) - z _ {0}} \frac {d z (t)}{d t} d t = \int_ {0} ^ {2 \pi} \frac {i r e ^ {i t}}{r e ^ {i t}} d t = 2 \pi i.
$$

T h e va l u e of t h e i n te<sub>g</sub> ra l i s i n d e <sub>p</sub> e n d e n t of t h e ra d i u s $r _ { \cdot }$ 

## Exa m <sub>p</sub>le

Eva l u a te t h e i n te<sub>g</sub> ra l 

( i ) $\int _ { C } | z | ^ { 2 }$ dz a n d ( i i ) $\int _ { C } { \frac { 1 } { z ^ { 2 } } } d z ,$ 

w h e re t h e co n to u r C i s 

( a ) t h e l i n e seg m e n t w i t h i n i t i a l p o i n t − 1 a n d fi n a l p o i n t $i ;$ 

( b ) t h e a rc of t h e u n i t c i rc l e I m $z \geq 0$ w i t h i n i t i a l <sub>p</sub> o i n t − 1 a n d fi n a l <sub>p</sub> o i n t i <sub>.</sub> 

D o t h e two res u l ts a <sub>g</sub> ree ? 

Solution 

( i ) C o n s i d e r $\int _ { C } | z | ^ { 2 } d z ,$ 

( a ) Pa ra m ete r i ze t h e l i n e seg m e n t by 

$$
z = - 1 + (1 + i) t, \qquad 0 \leq t \leq 1,
$$

so t h a t 

$$
| z | ^ {2} = (- 1 + t) ^ {2} + t ^ {2} \qquad \mathrm{and} \qquad d z = (1 + i) d t.
$$

T h e va l u e of t h e i n te<sub>g</sub> ra l b eco m es 

$$
\int_ {C} | z | ^ {2} d z = \int_ {0} ^ {1} (2 t ^ {2} - 2 t + 1) (1 + i) d t = \frac {2}{3} (1 + i).
$$

( b ) A l o n g t h e u n i t c i rc l e $| z | = 1$ a n d $z = e ^ { i \theta } , \ d z = i e ^ { i \theta } d \theta$ <sub>.</sub> T h e i n i t i a l <sub>p</sub> o i n t a n d t h e fi n a l <sub>p</sub> o i n t of t h e <sub>p</sub> a t h co r res <sub>p</sub> o n d to $\theta = \pi$ a n d $\theta = \textstyle { \frac { \pi } { 2 } }$ res <sub>p</sub> ect i ve l <sub>y</sub> T h e co n to u r i n te<sub>g</sub> ra l ca n b e eva l u a ted a s 

$$
\int_ {C} | z | ^ {2} d z = \int_ {\pi} ^ {\frac {\pi}{2}} i e ^ {i \theta} d \theta = e ^ {i \theta} \bigg | _ {\pi} ^ {\frac {\pi}{2}} = 1 + i.
$$

T h e res u l ts i n ( a ) a n d ( b ) d o n ot a g ree <sub>.</sub> H e n ce t h e va l u e of t h i s co n to u r i n te<sub>g</sub> ra l d o es d e <sub>p</sub> e n d o n t h e <sub>p</sub> a t h of i n te<sub>g</sub> ra t i o n <sub>.</sub> 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/a09706ad274a4d7370f5595871ef881c536d41f0214531583b32cd5bee81e2dc.jpg)


( i i ) C o n s i d e r $\int _ { C } { \frac { 1 } { z ^ { 2 } } } d z .$ 

( a ) l i n e seg m e n t fro m − 1 to i 

$$
\int_ {C} \frac {1}{z ^ {2}} d z = \int_ {0} ^ {1} \frac {1 + i}{[ - 1 + (1 + i) t ] ^ {2}} d t = - \frac {1}{- 1 + (1 + i) t} \bigg | _ {0} ^ {1} = - 1 - \frac {1}{i} = - 1 + i.
$$

( b ) s u b a rc fro m − 1 to i 

$$
\int_ {C} \frac {1}{z ^ {2}} d z = \int_ {\pi} ^ {\frac {\pi}{2}} \frac {1}{e ^ {2 i \theta}} i e ^ {i \theta} \left. d \theta = - e ^ {- i \theta} \right] _ {\pi} ^ {\frac {\pi}{2}} = - 1 + i.
$$

## Esti mation of the a bsol ute va l ue of a com <sub>p</sub>lex i nte<sub>g</sub> ra l

T h e u <sub>p p</sub> e r b o u n d fo r t h e a bso l u te va l u e of a co m <sub>p</sub> l ex i n te<sub>g</sub> ra l ca n b e re l a ted to t h e l e n <sub>g</sub> t h of t h e co n to u r C a n d t h e a bso l u te va l u e of $f ( z )$ a l o n <sub>g</sub> C <sub>.</sub> I n fa ct 

$$
\left| \int_ {C} f (z) d z \right| \leq M L,
$$

w h e re M i s t h e u <sub>p p</sub> e r b o u n d of $| f ( z )$ | a l o n g C a n d L i s t h e a rc l e n g t h of t h e co n to u r C 

We co n si d e r 

$$
\begin{array}{r l} \left| \int_ {C} f (z) d z \right| & = \left| \int_ {a} ^ {b} f (z (t)) \frac {d z (t)}{d t} d t \right| \\ & \leq \int_ {a} ^ {b} | f (z (t)) | \left| \frac {d z (t)}{d t} \right| d t \\ & \leq \int_ {a} ^ {b} M \left| \frac {d z (t)}{d t} \right| d t \\ & = M \int_ {a} ^ {b} \sqrt {\left(\frac {d x (t)}{d t}\right) ^ {2} + \left(\frac {d y (t)}{d t}\right) ^ {2}} d t = M L. \end{array}
$$

## Exa m <sub>p</sub>le

S h ow t h a t 

$\left| \int _ { C } { \frac { 1 } { z ^ { 2 } } } \ d z \right| \leq 2$ w h e re C i s t h e l i n e seg m e n t j o i n i n g − 1 + i a n d $1 + i$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/aa0c0fec51f4cb839a06b027fba11d1d586c47cbc03839aa27084b1148470062.jpg)


## Solution

A l o n <sub>g</sub> t h e co n to u r C we h a ve $z = x + i , \ - 1 \leq x \leq 1$ so t h a t $1 \leq$ $| z | \leq { \sqrt { 2 } }$ <sub>.</sub> C o r res <sub>p</sub> o n d i n <sub>g</sub> l <sub>y,</sub> $\frac { 1 } { 2 } \leq \frac { 1 } { | z | ^ { 2 } } \leq 1$ <sub>.</sub> H e r e <sub>,</sub> $M = \mathop { \sf m a x } _ { z \in C } \frac { 1 } { | z | ^ { 2 } } = 1$ a n d t h e a rc l e n <sub>g</sub> t h $L = 2$ <sub>.</sub> We h a ve 

$$
\left| \int_ {C} \frac {1}{z ^ {2}} d z \right| \leq M L = 2.
$$

## Exa m <sub>p</sub>le

Est i m a te a n u <sub>p p</sub> e r b o u n d of t h e m o d u l u s of t h e i n te<sub>g</sub> ra l 

$$
I = \int_ {C} \frac {\mathsf {L o g} z}{z - 4 i} d z
$$

w h e re C i s t h e c i rc l e $| z | = 3$ 

N ow <sub>,</sub> 

$$
\left| \frac {\operatorname{Log} z}{z - 4 i} \right| \leq \frac {\left| \ln | z | \right| + | \operatorname{Arg} z |}{| | z | - | 4 i | |} \text {so that}
$$

$$
\max _ {z \in C} \left| \frac {\operatorname{Log} z}{z - 4 i} \right| \leq \frac {\ln 3 + \pi}{| 3 - 4 |} = \ln 3 + \pi ; L = (2 \pi) (3) = 6 \pi .
$$

H e n ce $\left| \int _ { C } { \frac { \mathsf { L o g } \ z } { z - 4 i } } d z \right| \leq 6 \pi ( \pi + \mathsf { I n } 3 ) .$ 

## Exa m <sub>p</sub>le

F i n d a n u <sub>p p</sub> e r b o u n d fo r $\displaystyle \int _ { \Gamma } e ^ { z } / ( z ^ { 2 } + 1 ) \ d z$ w h e re Γ i s t h e c i rc l e $| z | = 2$ t ra ve rsed o n ce i n t h e co u n te rc l o c kw i se d i rect i o n 

## Solution

T h e <sub>p</sub> a t h of i n te<sub>g</sub> ra t i o n h a s l e n <sub>g</sub> t h $L = 4 \pi$ <sub>.</sub> N ext we see k a n u <sub>p p</sub> e r b o u n d M fo r t h e fu n ct i o n $e ^ { z } / ( z ^ { 2 } + 1 )$ w h e n $| z | = 2$ <sub>.</sub> W r i t i n <sub>g</sub> $z =$ $x + i y$ we h a ve 

$$
| e ^ {z} | = | e ^ {x + i y} | = e ^ {x} \leq e ^ {2}, \quad \mathrm{for} \quad | z | = \sqrt {x ^ {2} + y ^ {2}} = 2,
$$

a n d b<sub>y</sub> t h e t r i a n <sub>g</sub> l e i n e<sub>q</sub> u a l i t<sub>y</sub> 

$$
| z ^ {2} + 1 | \geq | z | ^ {2} - 1 = 4 - 1 = 3 \quad \mathrm{for} \quad | z | = 2.
$$

H e n ce <sub>,</sub> $| e ^ { z } / ( z ^ { 2 } + 1 ) | \le e ^ { 2 } / 3$ fo r $| z | = 2$ <sub>,</sub> a n d so 

$$
\left| \int_ {\Gamma} \frac {e ^ {z}}{z ^ {2} + 1} d z \right| \leq \frac {e ^ {2}}{3} \cdot 4 \pi .
$$

## Path i nde<sub>p</sub>endence

U n d e r w h a t co n d i t i o n s t h a t 

$$
\int_ {C _ {1}} f (z) d z = \int_ {C _ {2}} f (z) d z,
$$

w h e re $C _ { 1 }$ a n d $C _ { 2 }$ a re two co n to u rs i n a d o m a i n D w i t h t h e sa m e i n i t i a l a n d fi n a l <sub>p</sub> o i n ts a n d $f ( z )$ i s <sub>p</sub> i ecew i se co n t i n u o u s i n s i d e D T h e <sub>p</sub> ro <sub>p</sub> e rt<sub>y</sub> of <sub>p</sub> a t h i n d e <sub>p</sub> e n d e n ce i s va l i d for $\textstyle f ( z ) = { \frac { 1 } { z ^ { 2 } } }$ b u t i t fa i l s w h e n $f ( z ) = | z | ^ { 2 }$ <sub>.</sub> T h e a b ove <sub>q</sub> u e r<sub>y</sub> i s e<sub>q</sub> u i va l e n t to t h e <sub>q</sub> u est i o n : W h e n d o es 

$$
\oint_ {C} f (z) d z = 0
$$

h o l d <sub>,</sub> w h e re C i s a n <sub>y</sub> c l osed co n to u r l <sub>y</sub> i n <sub>g</sub> co m <sub>p</sub> l ete l <sub>y</sub> i n s i d e $\mathcal { D } ?$ T h e e<sub>q</sub> u i va l e n ce i s revea l ed i f we t rea t C a s $C _ { 1 } \cup { - } C _ { 2 }$ 

We o bse rve t h a t $\textstyle f ( z ) = { \frac { 1 } { z ^ { 2 } } }$ i s a n a l <sub>y</sub>t i c eve r<sub>y</sub>w h e re exce <sub>p</sub>t a t $z = 0$ b u t $f ( z ) = | z | ^ { 2 }$ i s n ow h e re a n a l <sub>y</sub>t i c <sub>.</sub> 

## Ca uch<sub>y</sub> i nte<sub>g</sub> ra l theorem

L et $f ( z ) = u ( x , y ) + i v ( x , y )$ b e a na l<sub>y</sub>tic on a nd inside a sim<sub>p</sub>le closed con tour C a nd let $f ^ { \prime } ( z )$ b e a lso con tin uous on a nd inside C then 

$$
\oint_ {C} f (z) d z = 0.
$$

## Proof

T h e <sub>p</sub> ro of of t h e C a u c h <sub>y</sub> i n te<sub>g</sub> ra l t h eo re m re<sub>q</sub> u i res t h e G ree n t h eore m fo r a <sub>p</sub> os i t i ve l <sub>y</sub> o r i e n ted c l osed co n to u r C : If t h e two rea l fu n ct i o n s $P ( x , y )$ a n d $Q ( x , y )$ h a ve co n t i n u o u s fi rst o rd e r <sub>p</sub> a rt i a l d e r i va - t i ves o n a n d i n s i d e $C ,$ t h e n 

$$
\oint_ {C} P d x + Q d y = \iint_ {\mathcal {D}} (Q _ {x} - P _ {y}) d x d y,
$$

w h e re $\mathcal { D }$ i s t h e s i m <sub>p</sub> l <sub>y</sub> co n n ected d o m a i n b o u n d ed b<sub>y</sub> $C .$ . 

S u <sub>p p</sub> ose we w rite $f ( z ) = u ( x , y ) + i v ( x , y ) , z = x + i y$ ; we h a ve 

$$
\oint_ {C} f (z) d z = \oint_ {C} u d x - v d y + i \oint_ {C} v d x + u d y.
$$

O n e ca n i n fe r fro m t h e co n t i n u i t<sub>y</sub> of $f ^ { \prime } ( z )$ t h a t $u ( x , y )$ a n d $v ( x , y )$ h a ve co n t i n u o u s d e r i va t i ves o n a n d i n s i d e C U s i n <sub>g</sub> t h e G ree n t h eo re m t h e two rea l l i n e i n te<sub>g</sub> ra l s ca n b e t ra n sfo r m ed i n to d o u b l e i n te<sub>g</sub> ra l s <sub>.</sub> 

$$
\oint_ {C} f (z) d z = \iint_ {\mathcal {D}} (- v _ {x} - u _ {y}) d x d y + i \iint_ {\mathcal {D}} (u _ {x} - v _ {y}) d x d y.
$$

B ot h i n te<sub>g</sub> ra n d s i n t h e d o u b l e i n te<sub>g</sub> ra l s a re e<sub>q</sub> u a l to ze ro d u e to t h e C a u c h <sub>y</sub>- R i e m a n n re l a t i o n s h e n ce t h e t h eo re m <sub>.</sub> 

I n 1 9 0 3 G o u rsa t wa s a b l e to o bta i n t h e sa m e res u l t with o u t assumin<sub>g</sub> the con tin uit<sub>y</sub> o f $f ^ { \prime } ( z )$ 

## Gou rsat Theorem

If a fu n ct i o n $f ( z )$ i s a n a l <sub>y</sub>t i c t h ro u <sub>g</sub> h o u t a s i m <sub>p</sub> l <sub>y</sub> co n n ected d o m a i n $\mathcal { D }$ t h e n fo r a n <sub>y</sub> s i m <sub>p</sub> l e c l osed co n to u r $C$ l <sub>y</sub> i n <sub>g</sub> co m <sub>p</sub> l ete l <sub>y</sub> i n s i d e $\mathcal { D } _ { : }$ we h a ve 

$$
\oint_ {C} f (z) d z = 0.
$$

## Corol lar<sub>y</sub> 1

T h e i n te<sub>g</sub> ra l of a fu n ct i o n $f ( z )$ w h i c h i s a n a l <sub>y</sub>t i c t h ro u <sub>g</sub> h o u t a s i m <sub>p</sub> l <sub>y</sub> co n n ected d o m a i n $\mathcal { D }$ d e <sub>p</sub> e n d s o n t h e e n d <sub>p</sub> o i n ts a n d n ot o n t h e <sub>p</sub> a rt i c u l a r co n to u r ta ke n <sub>.</sub> S u <sub>p p</sub> ose <sub>α</sub> a n d $\beta$ a re i n s i d e $\mathcal { D } , C _ { 1 }$ a n d $C _ { 2 }$ a re a n <sub>y</sub> co n to u rs i n s i d e $\mathcal { D }$ j o i n i n g $\alpha$ to $\beta ,$ <sub>,</sub> t h e n 

$$
\int_ {C _ {1}} f (z) d z = \int_ {C _ {2}} f (z) d z.
$$

## Exa m <sub>p</sub>le

If C i s t h e c u rve $y = x ^ { 3 } - 3 x ^ { 2 } + 4 x - 1$ j o i n i n g p o i n ts ( 1 1 ) a n d ( 2 3 ) <sub>,</sub> fi n d t h e va l u e of 

$$
\int_ {C} (1 2 z ^ {2} - 4 i z) d z.
$$

Meth o d 1 <sub>.</sub> T h e i n teg ra l i s i n d e p e n d e n t of t h e p a t h j o i n i n g ( 1 1 ) a n d ( 2 3 ) <sub>.</sub> H e n ce a n y p a t h ca n b e c h ose n <sub>.</sub> I n p a rt i c u l a r l et u s c h o ose t h e st ra i g h t l i n e p a t h s fro m ( 1 1 ) to ( 2 1 ) a n d t h e n fro m ( 2 1 ) t o ( 2 3 ) <sub>.</sub> 

Case 1 A l o n g t h e p a t h fro m ( 1 <sub>,</sub> 1 ) to $( 2 , 1 ) , y = 1 , d y = 0$ so t h a t $z = x + i y = x + i , d z = d x$ <sub>.</sub> T h e n t h e i n te<sub>g</sub> ra l e<sub>q</sub> u a l s 

$$
\int_ {1} ^ {2} \{1 2 (x + i) ^ {2} - 4 i (x + i) \} d x = \{4 (x + i) ^ {3} - 2 i (x + i) ^ {2} \} \Bigg | _ {1} ^ {2} = 2 0 + 3 0 i.
$$

Case 2 A l o n g t h e p a t h fro m ( 2 <sub>,</sub> 1 ) to $( 2 , 3 ) , x = 2 , d x = 0$ so t h a t $z = x + i y = 2 + i y , d z = i d y$ <sub>.</sub> T h e n t h e i n te<sub>g</sub> ra l e<sub>q</sub> u a l s 

$$
\int_ {1} ^ {3} \{1 2 (2 + i y) ^ {2} - 4 i (2 + i y) \} i d y = \left. \{4 (2 + i y) ^ {3} - 2 i (2 + i y) ^ {2} \} \right| _ {1} ^ {3} = - 1 7 6 + 8 i.
$$

T h e n a d d i n <sub>g</sub> t h e re<sub>q</sub> u i red $\mathsf { v a l u e } = ( 2 0 + 3 0 i ) + ( - 1 7 6 + 8 i ) =$ $- 1 5 6 + 3 8 i$ 

Metho d 2 <sub>.</sub> T h e <sub>g</sub> i ve n i n te<sub>g</sub> ra l e<sub>q</sub> u a l s 

$$
\int_ {1 + i} ^ {2 + 3 i} (1 2 z ^ {2} - 4 i z) d z = (4 z ^ {3} - 2 i z ^ {2}) \bigg | _ {1 + i} ^ {2 + 3 i} = - 1 5 6 + 3 8 i.
$$

It i s c l ea r t h a t M et h o d 2 i s ea s i e r <sub>.</sub> 

## Corol lar<sub>y</sub> 2

Let $f ( z )$ b e a n a l <sub>y</sub>t i c t h ro u <sub>g</sub> h o u t a s i m <sub>p</sub> l <sub>y</sub> co n n ected d o m a i n D <sub>.</sub> C o n - si d e r a fixed <sub>p</sub> o i n t $z _ { 0 } \in \mathcal { D }$ <sub>;</sub> b<sub>y</sub> v i rt u e of C o ro l l a r<sub>y</sub> 1 <sub>,</sub> 

$$
F (z) = \int_ {z _ {0}} ^ {z} f (\zeta) d \zeta , \mathrm{forany} z \in \mathcal {D},
$$

i s a we l l - d efi n ed fu n ct i o n i n D <sub>.</sub> C o n s i d e r i n <sub>g</sub> 

$$
\frac {F (z + \Delta z) - F (z)}{\Delta z} - f (z) = \frac {1}{\Delta z} \int_ {z} ^ {z + \Delta z} [ f (\zeta) - f (z) ] d \zeta .
$$

B<sub>y</sub> t h e C a u c h <sub>y</sub> T h eo re m t h e l a st i n te<sub>g</sub> ra l i s i n d e <sub>p</sub> e n d e n t of t h e <sub>p</sub> a t h j o i n i n g z a n d $z + \Delta z$ so l o n <sub>g</sub> a s t h e <sub>p</sub> a t h i s co m <sub>p</sub> l ete l <sub>y</sub> i n s i d e D We c h o ose t h e p a t h a s t h e st ra i g h t l i n e seg m e n t j o i n i n g z a n d $z + \Delta z$ a n d c h o ose $| \triangle z |$ s m a l l e n o u <sub>g</sub> h so t h a t i t i s co m <sub>p</sub> l ete l <sub>y</sub> i n s i d e D 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/e4463b68-56bd-41d4-ba76-0b05744fe074/aae06fb475b261ad08865e2571c3013fcfbdb429b698569dc533de2fa6942dd0.jpg)


B<sub>y</sub> co n t i n u i t<sub>y</sub> of $f ( z )$ we h a ve fo r a l l <sub>p</sub> o i n ts <sub>u</sub> o n t h i s st ra i <sub>g</sub> h t l i n e <sub>p</sub> a t h 

$$
| f (u) - f (z) | <   \epsilon \quad \text { whenever } \quad | u - z | <   \delta .
$$

N ote t h a t $| \triangle z | < \delta$ i s o bse rved i m <sub>p</sub> l i c i t l <sub>y.</sub> 

We h a ve 

$$
\left| \int_ {z} ^ {z + \Delta z} [ f (u) - f (z) ] d u \right| <   \epsilon | \Delta z |
$$

so t h a t 

$$
\left| \frac {F (z + \Delta z) - F (z)}{\Delta z} - f (z) \right| = \frac {1}{| \Delta z |} \left| \int_ {z} ^ {z + \Delta z} [ f (u) - f (z) ] d u \right| <   \epsilon
$$

fo r $| \triangle z | < \delta$ <sub>.</sub> T h i s a m o u n ts to sa<sub>y</sub> 

$$
\lim _ {\Delta z \to 0} \frac {F (z + \Delta z) - F (z)}{\Delta z} = f (z),
$$

t h a t i s $F ^ { \prime } ( z ) = f ( z )$ fo r a l l <sub>z</sub> i n D <sub>.</sub> H e n c e $F ( z )$ i s a n a l <sub>y</sub>t i c i n D s i n ce $F ^ { \prime } ( z )$ ex i sts a t a l l p o i n ts i n D (w h i c h i s a n o p e n set ) <sub>.</sub> 

• T h i s co ro l l a r<sub>y</sub> m a<sub>y</sub> b e co n s i d e red a s a co m <sub>p</sub> l ex co u n te r <sub>p</sub> a rt of t h e fu n d a m e n ta l t h eo re m of rea l ca l c u l u s <sub>.</sub> 

• If we i n te<sub>g</sub> ra te $f ( z )$ a l o n g a n y co n to u r j o i n i n g α a n d β i n s i d e D t h e n t h e va l u e of t h e i n te<sub>g</sub> ra l i s <sub>g</sub> i ve n b<sub>y</sub> 

$$
\begin{array}{r l} \int_ {\alpha} ^ {\beta} f (z) d z & = \int_ {z _ {0}} ^ {\beta} f (\zeta) d \zeta - \int_ {z _ {0}} ^ {\alpha} f (\zeta) d \zeta \\ & = F (\beta) - F (\alpha), \quad \alpha \mathrm{and} \beta \in \mathcal {D}. \end{array}
$$
## Corollary 3

Let $C, C_1, C_2, \ldots, C_n$ be positively oriented closed contours, where $C_1, C_2, \ldots, C_n$ are all inside $C$ . For $C_1, C_2, \ldots, C_n$ , each of these contours lies outside of the other contours. Let $\text{int } C_i$ denote the collection of all points bounded inside $C_i$ . Let $f(z)$ be analytic on the set $S: C \cup \text{int } C \setminus \text{int } C_1 \setminus \text{int } C_2 \setminus \cdots \setminus \text{int } C_n$ (see the shaded area in Figure), then 

$$
\oint_ {C} f (z) d z = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) d z.
$$

The proof for the case when n = 2 is presented below. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/181f2d5c-9091-44aa-b953-0e3815e0de75/d705617d0125c83ac478375dfa23c62dd2725edd2a6511e3c081319d140459ed.jpg)


- The constructed boundary curve is composed of $C \cup -C_1 \cup -C_2$ and the cut lines, each cut line travels twice in opposite directions. 

- To explain the negative signs in front of $C_1$ and $C_2$ , we note that the interior contours traverse in the clockwise sense as parts of the positively oriented boundary curve. 

- With the introduction of these cuts, the shaded region bounded within this constructed boundary curve becomes a simply connected set. 

We have 

$$
\oint_ {C} f (z) d z + \int_ {- C _ {1}} f (z) d z + \int_ {- C _ {2}} f (z) d z = 0,
$$

so that 

$$
\oint_ {C} f (z) d z = \int_ {C _ {1}} f (z) d z + \int_ {C _ {2}} f (z) d z.
$$

## Example

Let D be the domain that contains the whole complex plane except the origin and the negative real axis. Let $\Gamma$ be an arbitrary contour lying completely inside D, and $\Gamma$ starts from 1 and ends at a point $\alpha$ . Show that 

$$
\int_ {\Gamma} \frac {d z}{z} = \mathsf {L o g} \alpha .
$$

## Solution

Let $\Gamma_{1}$ be the line segment from 1 to $|\alpha|$ along the real axis, and $\Gamma_{2}$ be a circular arc centered at the origin and of radius $|\alpha|$ which extends from $|\alpha|$ to $\alpha$ . The union $\Gamma_{1} \cup \Gamma_{2} \cup -\Gamma$ forms a closed contour. Since the integrand $\frac{1}{z}$ is analytic everywhere inside $\mathcal{D}$ , by the Cauchy integral theorem, we have 

$$
\int_ {\Gamma} \frac {d z}{z} = \int_ {\Gamma_ {1}} \frac {d z}{z} + \int_ {\Gamma_ {2}} \frac {d z}{z}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/181f2d5c-9091-44aa-b953-0e3815e0de75/dfabb65e65e636698d06d76d115ccd3329060115e314f2d1af6af9786b3c983a.jpg)


The contour $\Gamma$ starts from $z = 1$ and ends at $z = \alpha$ . The arc $\Gamma_2$ is part of the circle $|z| = |\alpha|$ . 

Since $\alpha$ cannot lie on the negative real axis, so $\operatorname{Arg} \alpha$ cannot assume the value $\pi$ . If we write $\alpha = |\alpha| e^{i\operatorname{Arg} \alpha} (-\pi < \operatorname{Arg} \alpha < \pi)$ , then 

$$
\int_ {\Gamma_ {1}} \frac {d z}{z} = \int_ {1} ^ {| \alpha |} \frac {d t}{t} = \ln | \alpha |
$$

$$
\int_{\Gamma_2}\frac{dz}{z}=\int_0^{\operatorname{Arg}\alpha}\frac{ir e^{i\theta}}{r e^{i\theta}}\,d\theta=i\operatorname{Arg}\alpha.
$$

Combining the results, 

$$
\int_ {\Gamma} \frac {d z}{z} = \ln | \alpha | + i \mathrm{Arg} \alpha = \mathrm{Log} \alpha .
$$

Note that the given domain D is the domain of definition of Log z, the principal branch of the complex logarithm function. 

## Poisson integral

Consider the integration of the function $e^{-z^{2}}$ around the rectangular contour $\Gamma$ with vertices $\pm a$ , $\pm a+ib$ and oriented positively. By letting $a\to\infty$ while keeping b fixed, show that 

$$
\int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} e ^ {\pm 2 i b x} d x = \int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} \cos 2 b x d x = e ^ {- b ^ {2}} \sqrt {\pi}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/181f2d5c-9091-44aa-b953-0e3815e0de75/ad7e53ee3180c96858e86210eef44abc5a8e4ed9ac6038c4bf43cf8bdc5fe089.jpg)


The configuration of the closed rectangular contour $\Gamma$ . 

Solution 

Since $e^{-z^2}$ is an entire function, we have  (Take $b\ge0$ for this orientation; negative $b$ follows by symmetry.)

$$
\oint_ {\Gamma} e ^ {- z ^ {2}} d z = 0,
$$

by virtue of the Cauchy integral theorem. The closed contour $\Gamma$ consists of four line segments: $\Gamma = \Gamma_{1} \cup \Gamma_{2} \cup \Gamma_{3} \cup \Gamma_{4}$ , where 

$$
\Gamma_ {1} = \{x: - a \leq x \leq a \},
$$

$$
\Gamma_ {2} = \{a + i y: 0 \leq y \leq b \},
$$

$$
\Gamma_ {3} = \{x + i b: - a \leq x \leq a \},
$$

$$
\Gamma_ {4} = \{- a + i y: 0 \leq y \leq b \},
$$

and $\Gamma$ is oriented in the anticlockwise direction. 

The contour integral can be split into four contour integrals, namely, 

$$
\oint_ {\Gamma} e ^ {- z ^ {2}} d z = \int_ {\Gamma_ {1}} e ^ {- z ^ {2}} d z + \int_ {\Gamma_ {2}} e ^ {- z ^ {2}} d z + \int_ {\Gamma_ {3}} e ^ {- z ^ {2}} d z + \int_ {\Gamma_ {4}} e ^ {- z ^ {2}} d z.
$$

The four contour integrals can be expressed as real integrals as follows: 

$$
\begin{array}{r l} \int_ {\Gamma_ {1}} e ^ {- z ^ {2}} d z & = \int_ {- a} ^ {a} e ^ {- x ^ {2}} d x, \\ \int_ {\Gamma_ {2}} e ^ {- z ^ {2}} d z & = \int_ {0} ^ {b} e ^ {- (a + i y) ^ {2}} i d y, \\ \int_ {\Gamma_ {3}} e ^ {- z ^ {2}} d z & = \int_ {a} ^ {- a} e ^ {- (x + i b) ^ {2}} d x, \\ & = - e ^ {b ^ {2}} \left[ \int_ {- a} ^ {a} e ^ {- x ^ {2}} \cos 2 b x d x - i \int_ {- a} ^ {a} e ^ {- x ^ {2}} \sin 2 b x d x \right], \\ \int_ {\Gamma_ {4}} e ^ {- z ^ {2}} d z & = \int_ {b} ^ {0} e ^ {- (- a + i y) ^ {2}} i d y. \end{array}
$$

First, we consider the bound on the modulus of the second integral. 

$$
\begin{array}{r l} \left| \int_ {\Gamma_ {2}} e ^ {- z ^ {2}} d z \right| & \leq \int_ {0} ^ {b} | e ^ {- (a ^ {2} - y ^ {2} + 2 i a y)} i | d y \\ & = e ^ {- a ^ {2}} \int_ {0} ^ {b} e ^ {y ^ {2}} d y \\ & \leq e ^ {- a ^ {2}} \int_ {0} ^ {b} e ^ {b ^ {2}} d y \quad (\text {since} 0 \leq y \leq b) \\ & = \frac {b e ^ {b ^ {2}}}{e ^ {a ^ {2}}} \to 0 \text {as} a \to \infty \text {and} b \text {is fixed}. \end{array}
$$

Therefore, the value of $\int_{\Gamma_2} e^{-z^2} dz \to 0$ as $a \to \infty$ . 

By similar argument, the fourth integral can be shown to be zero as $a \rightarrow \infty$ . 

$$
\begin{array}{r l} \lim _ {a \to \infty} \oint_ {\Gamma} e ^ {- z ^ {2}} d z = & \lim _ {a \to \infty} \left(\int_ {- a} ^ {a} e ^ {- x ^ {2}} d x - e ^ {b ^ {2}} \int_ {- a} ^ {a} e ^ {- x ^ {2}} \cos 2 b x d x\right) \\ & + i \lim _ {a \to \infty} \left(e ^ {b ^ {2}} \int_ {- a} ^ {a} e ^ {- x ^ {2}} \sin 2 b x d x\right) = 0, \end{array}
$$

so that 

$$
\int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} \cos 2 b x d x - i \int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} \sin 2 b x d x = e ^ {- b ^ {2}} \int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} d x = e ^ {- b ^ {2}} \sqrt {\pi}.
$$

Either by equating the imaginary parts of the above equation or observing that $e^{-x^{2}}\sin2bx$ is odd, we deduce 

$$
\int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} \sin 2 b x d x = 0.
$$

Hence, we obtain 

$$
\int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} e ^ {\pm 2 i b x} d x = \int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} \cos 2 b x d x = e ^ {- b ^ {2}} \sqrt {\pi}.
$$

## Cauchy integral formula 欢迎加入复变函数研讨群：776545198

Let the function $f(z)$ be analytic on and inside a positively oriented simple closed contour C and z is any point inside C, then 

$$
f (z) = \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{\zeta - z} d \zeta .
$$

## Proof

We draw a circle $C_{r}$ , with radius r around the point z, small enough to be completely inside C. Since $\frac{f(\zeta)}{\zeta-z}$ is analytic in the region lying between $C_{r}$ and C, we have 

$$
\begin{array}{r l} \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{\zeta - z} d \zeta & = \frac {1}{2 \pi i} \oint_ {C _ {r}} \frac {f (\zeta)}{\zeta - z} d \zeta \\ & = \frac {1}{2 \pi i} \oint_ {C _ {r}} \frac {f (\zeta) - f (z)}{\zeta - z} d \zeta + \frac {f (z)}{2 \pi i} \oint_ {C _ {r}} \frac {1}{\zeta - z} d \zeta . \end{array}
$$

The last integral is seen to be equal to $f(z)$ . To complete the proof, it suffices to show that the first integral equals zero. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/181f2d5c-9091-44aa-b953-0e3815e0de75/04a53b4d76219225f8b2ff20adaa455fd04e3446ccbaaf0af35d2953353b6605.jpg)


The contour C is deformed to the circle $C_{r}$ , which encircles the point z. 

Since f is continuous at z, for each $\epsilon > 0$ , there exists $\delta > 0$ such that 

$$
| f (\zeta) - f (z) | <   \epsilon \quad \text {whenever} \quad | \zeta - z | <   \delta .
$$

Now, suppose we choose $r < \delta$ (it is necessary to guarantee that $C_{r}$ lies completely inside the contour C), the modulus of the first integral is bounded by 

$$
\begin{array}{r l} \left| \frac {1}{2 \pi i} \oint_ {C _ {r}} \frac {f (\zeta) - f (z)}{\zeta - z} d \zeta \right| & \leq \frac {1}{2 \pi} \oint_ {C _ {r}} \frac {| f (\zeta) - f (z) |}{| \zeta - z |} | d \zeta | \\ & = \frac {1}{2 \pi r} \oint_ {C _ {r}} | f (\zeta) - f (z) | | d \zeta | \\ & <   \frac {\epsilon}{2 \pi r} \oint_ {C _ {r}} | d \zeta | = \frac {\epsilon}{2 \pi r} 2 \pi r = \epsilon . \end{array}
$$

Since the modulus of the above integral is less than any positive number $\epsilon$ , however small, so the value of that integral is zero. 

By the Cauchy integral formula, the value of $f(z)$ at any point inside the closed contour C is determined by the values of the function along the boundary contour C. 

## Example

Apply the Cauchy integral formula to the integral 

$$
\oint_ {| z | = 1} \frac {e ^ {k z}}{z} d z, \quad k \text {is a real constant},
$$

to show that 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} e ^ {k \cos \theta} \sin (k \sin \theta) d \theta = 0} \\ & {\int_ {0} ^ {2 \pi} e ^ {k \cos \theta} \cos (k \sin \theta) d \theta = 2 \pi .} \end{array}
$$

## Solution

By Cauchy's integral formula: $\oint_{|z| = 1}\frac{e^{kz}}{z} dz = (2\pi i)e^{kz}\bigg|_{z = 0} = 2\pi i.$ On the other hand, 

$$
\begin{array}{r l} {2 \pi i} & {= \oint_ {| z | = 1} \frac {e ^ {k z}}{z} d z = \int_ {0} ^ {2 \pi} \frac {e ^ {k (\cos \theta + i \sin \theta)}}{e ^ {i \theta}} i e ^ {i \theta} d \theta} \\ & {= i \int_ {0} ^ {2 \pi} e ^ {k \cos \theta} [ \cos (k \sin \theta) + i \sin (k \sin \theta) ] d \theta .} \end{array}
$$

Equating the real and imaginary parts, we obtain 

$$
\begin{array}{r l r} {0} & {=} & {\int_ {0} ^ {2 \pi} e ^ {k \cos \theta} \sin (k \sin \theta) d \theta} \\ {2 \pi} & {=} & {\int_ {0} ^ {2 \pi} e ^ {k \cos \theta} \cos (k \sin \theta) d \theta .} \end{array}
$$

Example 

Evaluate 

$$
\oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{(z - 1) (z - 2)} d z,
$$

where C is the circle: $|z - i| = 3$ . 

Solution 

$$
\oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{(z - 1) (z - 2)} d z = \oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{z - 2} d z - \oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{z - 1} d z
$$

By Cauchy's integral formula, we have 

$$
\begin{array}{r c l} \oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{z - 2} d z & = & 2 \pi i \{\sin \pi (2) ^ {2} + \cos \pi (2) ^ {2} \} = 2 \pi i \\ \oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{z - 1} d z & = & 2 \pi i \{\sin \pi (1) ^ {2} + \cos \pi (1) ^ {2} \} = - 2 \pi i \end{array}
$$

since z = 1 and z = 2 are inside C and $\sin\pi z^{2} + \cos\pi z^{2}$ is analytic on and inside C. The integral has the value $2\pi i - (-2\pi i) = 4\pi i$ . 

## Remark

Alternately, by Corollary 3 of the Cauchy Integral Theorem, we have 

$$
\begin{array}{r l} \oint_ {C} \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{(z - 1) (z - 2)} d z & = \oint_ {C _ {1}} \frac {(\sin \pi z ^ {2} + \cos \pi z ^ {2}) / (z - 2)}{z - 1} d z \\ & + \oint_ {C _ {2}} \frac {(\sin \pi z ^ {2} + \cos \pi z ^ {2}) / (z - 1)}{z - 2} d z, \end{array}
$$

where $C_{1}$ and $C_{2}$ are closed contours completely inside C, $C_{1}$ encircles the point z = 1 while $C_{2}$ encircles the point z = 2. 

By the Cauchy Integral formula, choosing $f(z) = \frac{\sin\pi z^2 + \cos\pi z^2}{z - 2}$ , we obtain 

$$
\oint_ {C _ {1}} \frac {f (z)}{z - 1} d z = 2 \pi i f (1) = 2 \pi i \frac {\sin \pi + \cos \pi}{- 1} = 2 \pi i.
$$

In a similar manner 

$$
\oint_ {C _ {2}} \frac {(\sin \pi z ^ {2} + \cos \pi z ^ {2}) / (z - 1)}{z - 2} d z = 2 \pi i \frac {\sin \pi z ^ {2} + \cos \pi z ^ {2}}{z - 1} \Bigg | _ {z = 2} = 2 \pi i.
$$

Hence, the integral is equal to $2\pi i + 2\pi i = 4\pi i$ . 

The Cauchy integral formula can be extended to the case where the simple closed contour C can be replaced by the oriented boundary of a multiply connected domain. 

Suppose $C, C_1, C_2, \ldots, C_n$ and $f(z)$ are given the same conditions as in Corollary 3, then for any point $z \in C \cup \text{int } C \setminus \text{int } C_1 \setminus \text{int } C_2 \setminus \cdots \setminus \text{int } C_n$ , we have 

$$
f (z) = \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{\zeta - z} d \zeta - \sum_ {k = 1} ^ {n} \frac {1}{2 \pi i} \oint_ {C _ {k}} \frac {f (\zeta)}{\zeta - z} d \zeta .
$$

## Derivatives of contour integrals

Suppose we differentiate both sides of the Cauchy integral formula formally with respect to z (holding $\zeta$ fixed), assuming that differentiation under the integral sign is legitimate, we obtain 

$$
f ^ {\prime} (z) = \frac {1}{2 \pi i} \frac {d}{d z} \oint_ {C} \frac {f (\zeta)}{\zeta - z} d \zeta = \frac {1}{2 \pi i} \oint_ {C} \frac {d}{d z} \frac {f (\zeta)}{\zeta - z} d \zeta = \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta .
$$

How to justify the legitimacy of direct differentiation of the Cauchy integral formula? First, consider the expression 

$$
\begin{array}{r l} & {\frac {f (z + h) - f (z)}{h} - \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta} \\ {=} & {\frac {1}{h} \left\{\frac {1}{2 \pi i} \oint_ {C} \left[ \frac {f (\zeta)}{\zeta - z - h} - \frac {f (\zeta)}{\zeta - z} - h \frac {f (\zeta)}{(\zeta - z) ^ {2}} \right] d \zeta \right\}} \\ {=} & {\frac {h}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z - h) (\zeta - z) ^ {2}} d \zeta .} \end{array}
$$

It suffices to show that the value of the last integral goes to zero as $h \to 0$ . To estimate the value of the last integral, we draw the circle $C_{2d}$ : $|\zeta - z| = 2d$ inside the domain bounded by C and choose h such that $0 < |h| < d$ . 

For every point $\zeta$ on the curve C, it is outside the circle $C_{2d}$ so that 

$$
| \zeta - z | > d \quad \text {and} \quad | \zeta - z - h | > d.
$$

Let M be the upper bound of $|f(z)|$ on C and L is the total arc length of C. Using the modulus inequality and together with the above inequalities, we obtain 

$$
\left| \frac {h}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z - h) (\zeta - z) ^ {2}} d \zeta \right| \leq \frac {| h |}{2 \pi} \frac {M L}{d ^ {3}}.
$$

In the limit $h \rightarrow 0$ , we observe that 

$$
\lim _ {h \to 0} \left| \frac {h}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z - h) (\zeta - z) ^ {2}} d \zeta \right| \leq \lim _ {h \to 0} \frac {| h |}{2 \pi} \frac {M L}{d ^ {3}} = 0;
$$

therefore, 

$$
f ^ {\prime} (z) = \lim _ {h \to 0} \frac {f (z + h) - f (z)}{h} = \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta .
$$

By induction, we can show the general result 

$$
f ^ {(k)} (z) = \frac {k !}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {k + 1}} d \zeta , \qquad k = 1, 2, 3, \dots ,
$$

for any z inside C. This result is called the generalized Cauchy Integral Formula. 

## Theorem

If a function $f(z)$ is analytic at a point, then its derivatives of all orders are also analytic at the same point. 

Proof 

Suppose f is analytic at a point $z_{0}$ , then there exists a neighborhood of $z_{0}: |z - z_{0}| < \epsilon$ throughout which f is analytic. Take $C_{0}$ to be a positively oriented circle centered at $z_{0}$ and with radius $\epsilon/2$ such that f is analytic inside and on $C_{0}$ . We then have 

$$
f ^ {\prime \prime} (z) = \frac {1}{\pi i} \oint_ {C _ {0}} \frac {f (\zeta)}{(\zeta - z) ^ {3}} d \zeta
$$

at each point z interior to $C_{0}$ . The existence of $f''(z)$ throughout the neighborhood: $|z - z_{0}| < \epsilon/2$ means that $f'$ is analytic at $z_{0}$ . Repeating the argument to the analytic function $f'$ , we can conclude that $f''$ is analytic at $z_{0}$ . 

## Remarks

(i) The above theorem is limited to complex functions only. In fact, no similar statement can be made on real differentiable functions. It is easy to find examples of real valued function $f(x)$ such that $f'(x)$ exists but not so for $f''(x)$ at certain points. 

(ii) Suppose we express an analytic function inside a domain $\mathcal{D}$ as $f(z) = u(x,y) + iv(x,y)$ , $z = x + iy$ . Since its derivatives of all orders are analytic functions, it then follows that the partial derivatives of $u(x,y)$ and $v(x,y)$ of all orders exist and are continuous. 

To see this, since $f''(z)$ exists, we consider 

$$
f ^ {\prime \prime} (z) = \frac {\partial^ {2} u}{\partial x ^ {2}} + i \frac {\partial^ {2} v}{\partial x ^ {2}} = \frac {\partial^ {2} v}{\partial y \partial x} - i \frac {\partial^ {2} u}{\partial y \partial x} \left[ \mathrm{from} f ^ {\prime} (z) = \frac {\partial u}{\partial x} + i \frac {\partial v}{\partial x} \right]
$$

or 

$$
f ^ {\prime \prime} (z) = \frac {\partial^ {2} v}{\partial x \partial y} - i \frac {\partial^ {2} u}{\partial x \partial y} = - \frac {\partial^ {2} u}{\partial y ^ {2}} - i \frac {\partial^ {2} v}{\partial y ^ {2}} \left[ \mathrm{from} f ^ {\prime} (z) = \frac {\partial v}{\partial y} - i \frac {\partial u}{\partial y} \right].
$$

The continuity of $f''$ implies that all second order partials of u and v are continuous at points where f is analytic. Continuing with the process, we obtain the result. 

The mere assumption of the analyticity of $f(z)$ on and inside C is sufficient to guarantee the existence of the derivatives of $f(z)$ of all orders. Moreover, the derivatives are all continuous on and inside C. 

## Example

Suppose $f(z)$ is defined by the integral 

$$
f (z) = \oint_ {| \zeta | = 3} \frac {3 \zeta^ {2} + 7 \zeta + 1}{\zeta - z} d \zeta ,
$$

find $f'(1 + i)$ . 

Solution 

Setting $k = 1$ in the generalized Cauchy integral formula, 

$$
\begin{array}{r l} {f ^ {\prime} (z)} & {= \oint_ {| \zeta | = 3} \frac {3 \zeta^ {2} + 7 \zeta + 1}{(\zeta - z) ^ {2}} d \zeta} \\ & {= \oint_ {| \zeta | = 3} \frac {3 (\zeta - z) ^ {2} + (6 z + 7) (\zeta - z) + 3 z ^ {2} + 7 z + 1}{(\zeta - z) ^ {2}} d \zeta} \\ & {= \oint_ {| \zeta | = 3} 3 d \zeta + (6 z + 7) \oint_ {| \zeta | = 3} \frac {1}{\zeta - z} d \zeta} \\ & {+ (3 z ^ {2} + 7 z + 1) \oint_ {| \zeta | = 3} \frac {1}{(\zeta - z) ^ {2}} d \zeta .} \end{array}
$$

The first integral equals zero since the integrand is entire (a constant function). For the second integral, we observe that 

$$
\oint_ {| \zeta | = 3} \frac {1}{\zeta - z} d \zeta = \left\{ \begin{array}{c l} 0 & \mathrm{if} | z | > 3 \\ 2 \pi i & \mathrm{if} | z | <   3 \end{array} \right..
$$

Furthermore, we deduce that the third integral is zero since 

$$
\oint_ {| \zeta | = 3} \frac {1}{(\zeta - z) ^ {2}} d \zeta = \frac {d}{d z} \left[ \oint_ {| \zeta | = 3} \frac {1}{\zeta - z} d \zeta \right] = 0.
$$

Combining the results, we have 

$$
f ^ {\prime} (z) = (2 \pi i) (6 z + 7) \quad \mathrm{if} | z | <   3.
$$

We observe that $1 + i$ is inside $|z| < 3$ since $|1 + i| = \sqrt{2} < 3$ . Therefore, we obtain 

$$
f ^ {\prime} (1 + i) = 2 \pi i [ 6 (1 + i) + 7 ] = - 1 2 \pi + 2 6 \pi i.
$$

Example 

Evaluate 

$\oint_{C} \frac{e^{2z}}{(z + 1)^4} dz$ , where $C$ is the circle $|z| = 3$ . 

Solution 

Let $f(z) = e^{2z}$ and $a = -1$ in the Cauchy integral formula 

$$
f ^ {(n)} (a) = \frac {n !}{2 \pi i} \oint_ {C} \frac {f (z)}{(z - a) ^ {n + 1}} d z.
$$

If n = 3, then $f'''(z) = 8e^{2z}$ and $f'''(-1) = 8e^{-2}$ . Hence, 

$$
8 e ^ {- 2} = \frac {3 !}{2 \pi i} \oint \frac {e ^ {2 z}}{(z + 1) ^ {4}} d z
$$

from which we see the required integral has the value $8\pi ie^{-2}/3$ . 

## Cauchy inequality

Suppose $f(z)$ is analytic on and inside the disc $|z - z_0| = r$ , $0 < r < \infty$ , and let 

$$
M (r) = \max _ {| z - z _ {0} | = r} | f (z) |,
$$

then 

$$
\frac {| f ^ {(k)} (z_0) |}{k !} \leq \frac {M (r)}{r ^ {k}}, \quad k = 0, 1, 2, \ldots .
$$

This inequality follows from the generalized Cauchy integral formula. 

## Example

Suppose $f(z)$ is analytic inside the unit circle $|z| = 1$ and 

$$
| f (z) | \leq \frac {1}{1 - | z |},
$$

show that 

$$
| f ^ {(n)} (0) | \leq (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n}.
$$

## Solution

We integrate $\frac{f(\zeta)}{\zeta^{n+1}}$ around the circle $|\zeta|=\frac{n}{n+1}$ , where $f(\zeta)$ is analytic on and inside the circle. Using the generalized Cauchy integral formula, we have 

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi i} \oint_ {| \zeta | = \frac {n}{n + 1}} \frac {f (\zeta)}{\zeta^ {n + 1}} d \zeta
$$

$$
\begin{array}{r l} & {= \frac {n !}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {f \left(\frac {n}{n + 1} e ^ {i \theta}\right)}{\left(\frac {n}{n + 1}\right) ^ {n + 1} e ^ {i (n + 1) \theta}} \left(\frac {n}{n + 1}\right) e ^ {i \theta} i d \theta} \\ & {= \left(1 + \frac {1}{n}\right) ^ {n} \frac {n !}{2 \pi} \int_ {0} ^ {2 \pi} f \left(\frac {n}{n + 1} e ^ {i \theta}\right) e ^ {- i n \theta} d \theta .} \end{array}
$$

The modulus $|f^{(n)}(0)|$ is bounded by 

$$
\begin{array}{r c l} | f ^ {(n)} (0) | & \leq & \left(1 + \frac {1}{n}\right) ^ {n} \frac {n !}{2 \pi} \int_ {0} ^ {2 \pi} \left| f \left(\frac {n}{n + 1} e ^ {i \theta}\right) \right| d \theta \\ & \leq & \left(1 + \frac {1}{n}\right) ^ {n} \frac {n !}{2 \pi} \int_ {0} ^ {2 \pi} \frac {1}{1 - \frac {n}{n + 1}} d \theta \\ & = & \left(1 + \frac {1}{n}\right) ^ {n} \frac {n !}{2 \pi} [ (n + 1) 2 \pi ] \\ & = & (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n}. \end{array}
$$

## Gauss' mean value theorem

If $f(z)$ is analytic on and inside the disc $C_r$ : $|z - z_0| = r$ , then 

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta .
$$

Proof 

From the Cauchy integral formula, we have 

$$
\begin{array}{r l} {f (z _ {0})} & {= \frac {1}{2 \pi i} \oint_ {C _ {r}} \frac {f (z)}{z - z _ {0}} d z} \\ & {= \frac {1}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {f (z _ {0} + r e ^ {i \theta}) i r e ^ {i \theta}}{r e ^ {i \theta}} d \theta} \\ & {= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta .} \end{array}
$$

Write $u(z) = \text{Re } f(z)$ , it is known that u is harmonic. We have 

$$
u (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (z _ {0} + r e ^ {i \theta}) d \theta .
$$

## Example

Find the mean value of $x^{2}-y^{2}+x$ on the circle $|z-i|=2$ . 

Solution 

First, we observe that $x^{2}-y^{2}+x=\operatorname{Re}(z^{2}+z)$ . The mean value is defined by 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (i + 2 e ^ {i \theta}) d \theta ,
$$

where $u(z) = \mathrm{Re}(z^2 + z)$ . By Gauss' mean value theorem, 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (i + 2 e ^ {i \theta}) d \theta = \mathsf {R e} (z ^ {2} + z) \bigg | _ {z = i} = \mathsf {R e} (- 1 + i) = - 1.
$$

## Maximum modulus theorem

If $f(z)$ is analytic on and inside a domain D bounded by a simple closed curve C, then the maximum value of $|f(z)|$ occurs on C, unless $f(z)$ is a constant. 

## Example

Find the maximum value of $|z^2 + 3z - 1|$ in the disk $|z| \leq 1$ . 

Solution 

The triangle inequality gives 

$$
| z ^ {2} + 3 z - 1 | \leq | z ^ {2} | + 3 | z | + 1 \leq 5, \quad \mathrm{for} | z | \leq 1.
$$

However, the maximum value is actually smaller than this, as the following analysis shows. 

The maximum of $|z^{2}+3z-1|$ must occur on the boundary of the disk ( $|z|=1$ ). The latter can be parameterized as $z=e^{it},0\leq t\leq2\pi$ ; whence 

$$
| z ^ {2} + 3 z - 1 | ^ {2} = (e ^ {i 2 t} + 3 e ^ {i t} - 1) (e ^ {- i 2 t} + 3 e ^ {- i t} - 1).
$$

Expanding and gathering terms reduces this to $(11-2\cos2t)$ , whose maximum value is 13. The maximum value is obtained by taking $t=\pi/2$ or $t=3\pi/2$ . 

Thus the maximum value of $|z^2 + 3z - 1|$ is $\sqrt{13}$ , which occurs at $z = \pm i$ . 

## Example

Let R denote the rectangular region: 

$$
0 \leq x \leq \pi , \quad 0 \leq y \leq 1,
$$

the modulus of the entire function 

$$
f (z) = \sin z
$$

has a maximum value in R that occurs on the boundary. 

To verify the claim, consider 

$$
| f (z) | = \sqrt {\sin^ {2} x + \sinh^ {2} y},
$$

the term $\sin^{2}x$ is greatest at $x = \pi/2$ and the increasing function $\sinh^{2}y$ is greatest when y = 1. The maximum value of $|f(z)|$ in R occurs at the boundary point $\left(\frac{\pi}{2}, 1\right)$ and at no other point in R. 

## Proof of the Maximum Modulus Theorem

Proof by contradiction. Suppose $|f(z)|$ attains its maximum at $\alpha \in D$ . Using the Gauss Mean Value Theorem: 

$$
f (\alpha) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\alpha + r e ^ {i \theta}) d \theta
$$

where the neighborhood $N(\alpha;r)$ lies inside D. By the modulus inequality, 

$$
| f (\alpha) | \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (\alpha + r e ^ {i \theta}) | d \theta .
$$

Since $|f(\alpha)|$ is a maximum, then $|f(\alpha + re^{i\theta})| \leq |f(\alpha)|$ for all $\theta$ , giving 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (\alpha + r e ^ {i \theta}) | d \theta \leq \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (\alpha) | d \theta = | f (\alpha) |.
$$

Combining the results, we obtain 

$$
\int_ {0} ^ {2 \pi} \underbrace {[ | f (\alpha) | - | f (\alpha + r e ^ {i \theta}) | ]} _ {\mathrm{non-negative}} d \theta = 0.
$$

One then infer that $|f(\alpha)| = |f(\alpha + re^{i\theta})|$ . However, it may be possible to have $|f(\alpha + re^{i\theta})| < |f(\alpha)|$ at isolated points. We argue that this is not possible due to continuity of $f(z)$ . 

If $|f(\alpha + re^{i\theta})| < |f(\alpha)|$ at a single point, then $|f(\alpha + re^{i\theta})| < |f(\alpha)|$ for a finite arc on the circle, giving 

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (\alpha + r e ^ {i \theta}) | d \theta <   | f (\alpha) |,
$$

a contradiction. We can then deduce that 

$$
| f (\alpha) | = | f (\alpha + r e ^ {i \theta}) |
$$

for all points on the circle. 

- Since $r$ can be any value, $|f(z)|$ is constant in any neighborhood of $\alpha$ lying inside $\mathcal{D}$ . 

Finally, we need to show that $|f(z)|$ is constant at any point in D. Take any $z \in D$ , we can join $\alpha$ to z by a curve lying completely inside D. Taking a sequence of points $z_{0} = \alpha, z_{1}, \cdots, z_{n} = z$ such that each of these points is the center of a disc (plus its boundary) lying completely inside D and $z_{k}$ is contained in the disk centered at $z_{k-1}, k = 1, 2, \cdots, n$ . 

We then have $|f(z_{1})|=|f(\alpha)|$ . Also $z_{2}$ is contained inside the disc centered at $z_{1}$ , so $|f(z_{2})|=|f(z_{1})|,\cdots$ , and deductively $|f(z)|=|f(\alpha)|$ . 

Lastly, we use the result that if $|f(z)| = \text{constant throughout } \mathcal{D}$ , then $f(z) = \text{constant throughout } \mathcal{D}$ . 

## Liouville's Theorem

If f is entire and bounded in the complex plane, then $f(z)$ is constant throughout the plane. 

Proof 

It suffices to show that $f'(z) = 0$ for all $z \in \mathbb{C}$ . We integrate $\frac{f(\zeta)}{(\zeta - z)^2}$ around $C_R: |\zeta - z| = R$ . By the generalized Cauchy integral formula 

$$
f ^ {\prime} (z) = \frac {1}{2 \pi i} \oint_ {C _ {R}} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta ,
$$

which remains valid for any sufficiently large R since $f(z)$ is entire. Since $f(z)$ is bounded, so $|f(z)| \leq B$ for all $z \in C$ , 

$$
| f ^ {\prime} (z) | = \frac {1}{2 \pi} \bigg | \oint_ {C _ {R}} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta \bigg | \leq \frac {1}{2 \pi} \frac {B}{R ^ {2}} 2 \pi R = \frac {B}{R}.
$$

Now, B is independent of R and R can be arbitrarily large. The inequality can hold for arbitrarily large values of R only if $f'(z) = 0$ . 

Since the choice of $z$ is arbitrary, this means that $f'(z) = 0$ everywhere in the complex plane. Consequently, $f$ is a constant function. 

## Remark

Non-constant entire functions must be unbounded. For example, $\sin z$ and $\cos z$ are unbounded, unlike their real counterparts. 

