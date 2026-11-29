CALCUL DIFFÉRENTIEL 

# Continuité des fonctions réelles d'une variable réelle

## 13.1 <sub>L'ensemble</sub> <sub>des</sub> <sub>applications</sub> <sub>de</sub> <sub>D</sub> <sub>dans</sub> <sub>lR</sub>

## 13.1.l Propriétés algébriques

Soit D un sous-ensemble non vide de R On note ${ \mathcal { A } } ( D , \mathbb { R } )$ l'ensemble des applications de D dans R On désigne momentanément par $\mathbf { \times } _ { \mathtt { S } } \mathtt { e t } + \mathbf { \_ }$ le produit et la somme dans le corps R 

On munit ${ \mathcal { A } } ( D , \mathbb { R } )$ <sub>de</sub> <sub>2</sub> <sub>lois</sub> <sub>de</sub> <sub>composition</sub> <sub>interne</sub> <sub>+</sub> <sub>et</sub> x <sub>définies</sub> <sub>par</sub> 

$$
\begin{array}{r l} (\forall (f, g) \in \mathcal {A} (D, \mathbb {R}) ^ {2}) & (\forall x \in D) \quad (f + g) (x) = f (x) + _ {\mathbb {R}} g (x), \\ & (f \times g) (x) = f (x) \times_ {\mathbb {R}} g (x). \end{array}
$$

La loi + est une loi de composition interne sur ${ \mathcal { A } } ( D , \mathbb { R } )$ ayant les propriétés suivantes : 

1 . elle est associative : $\forall ( f , g , h ) \in A ( D , \mathbb { R } ) ^ { 3 } \quad ( f + g ) + h = f + ( g + h )$ ; 

2. elle est commutative : $\begin{array} { r } { \forall ( f , g ) \in A ( D , \mathbb { R } ) ^ { 2 } \quad f + g = g + f ; } \end{array}$ 

3. elle possède pour élément neutre l'application nulle : 

$$
0 _ {\mathcal {A} (D, \mathbb {R})}: x \in D \mapsto 0 \in \mathbb {R};
$$

tout élément f d e ${ \mathcal { A } } ( D , \mathbb { R } )$ possède u n symétrique dans ${ \mathcal { A } } ( D , \mathbb { R } )$ qui est l'application notée - f définie par : $x \in D \mapsto - f ( x ) \in \mathbb { R }$ 

<sub>La</sub> <sub>loi</sub> x <sub>est</sub> <sub>une</sub> <sub>loi</sub> <sub>de</sub> <sub>composition</sub> <sub>interne</sub> <sub>sur</sub> ${ \mathcal { A } } ( D , \mathbb { R } )$ ayant les propriétés suivantes : 

5. <sub>elle</sub> <sub>est</sub> <sub>associative :</sub> $\forall ( f , g , h ) \in \boldsymbol { \mathcal { A } } ( D , \mathbb { R } ) ^ { 3 } \quad ( f \times g ) \times h = f \times ( g \times h )$ ; 

6. elle est distributive par rapport la loi + : 

$$
\forall (f, g, h) \in \mathcal {A} (D, \mathbb {R}) ^ {3} \quad f \times (g + h) = (f \times g) + (f \times h);
$$

7. elle est commutative : $\begin{array} { r } { \forall ( f , g ) \in A ( D , \mathbb { R } ) ^ { 2 } \quad f \times g = g \times f ; } \end{array}$ 

8. elle possède pour élément neutre l'application : $1 _ { A ( D , \mathbb { R } ) } : x \in D \mapsto 1 \in \mathbb { R } .$ 

On résume les propriétés qui viennent d'être énoncées pour les lois de composition interne + et par la proposition suivante. 

PROPOSITION 13.1 L'ensemble $\mathcal{A}(D,\mathbb{R})$ muni des lois + et × est un anneau commutatif $^{(1)}$ . 

Remarque L'ensemble structuré $( \mathcal { A } ( D , \mathbb { R } ) , + , \times )$ n 'est pas un corps car un<sub>e</sub> fonction réelle $\mathbf { n } ^ { \prime } \mathbf { a }$ <sub>pas</sub> <sub>nécessairement</sub> <sub>de</sub> <sub>symétrique</sub> <sub>pour</sub> <sub>la</sub> <sub>loi</sub> x <sub>(voir</sub> <sub>la</sub> proposition 13 .3 ci-après) . 

On munit également ${ \mathcal { A } } ( D , \mathbb { R } )$ d'une loi de composition externe · définie par 

$$
\left(\forall f \in \mathcal {A} (D, \mathbb {R}) \quad \forall \lambda \in \mathbb {R}\right) \quad \left(\forall x \in D \quad (\lambda \cdot f) (x) = \lambda \times_ {\mathfrak {x}} f (x)\right).
$$

Cette loi possède les propriétés suivantes : 

$$
9. \forall (f, g) \in \mathcal {A} (D, \mathbb {R}) ^ {2} \quad \forall \lambda \in \mathbb {R} \quad \lambda \cdot (f + g) = \lambda \cdot f + \lambda \cdot g;
$$

$$
1 0. \forall f \in \mathcal {A} (D, \mathbb {R}) \quad \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad (\lambda + _ {\mathbb {R}} \mu) \cdot f = \lambda \cdot f + \mu \cdot f;
$$

$$
1 1. \forall f \in \mathcal {A} (D, \mathbb {R}) \quad \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad (\lambda \times_ {\mathbb {R}} \mu) \cdot f = \lambda \cdot (\mu \cdot f);
$$

12. $1 \cdot f = f .$ 

On peut donc énoncer la proposition suivante 

PROPOSITION 13.2 L'ensemble $\mathcal{A}(D,\mathbb{R})$ muni de la loi de composition interne + et de la loi de composition externe $\cdot$ est un espace vectoriel $^{(2)}$ sur le corps des réels. 

Si on se restreint aux applications ne s'annulant en aucun point de l'ensemble $D _ { \tau }$ alors on peut définir un symétrique pour la loi 

PROPOSITION 13.3 Si $g \in \mathcal { A } ( D , \mathbb { R } )$ vérifie $( \forall x \in D g ( x ) \neq 0 )$ alors g admet un symétrique pour la loi produit qui est l 'application notée 1 / g définie par 

$$
x \in D \longmapsto \frac {1}{g (x)} \in \mathbb {R}.
$$

## Remarques

l . I l n e faut pas utiliser la notation $g ^ { - 1 }$ pour désigner le symétrique de g pour <sub>la</sub> <sub>loi</sub> x. <sub>Cette</sub> <sub>notation</sub> <sub>est</sub> <sub>réservée</sub> <sub>pour</sub> <sub>désigner</sub> <sub>la</sub> <sub>bijection</sub> <sub>réciproque</sub> <sub>de</sub> <sub>9</sub> (lorsque celle-ci existe) . 

2. On note $\frac { f } { g }$ ou encore $f / g$ , l'application $f \times 1 / g$ et $f - g$ l'application $f + ( - g )$ 

DÉFINITION 13. 1 Soient f une application de D dans JR, J un sous- ensemble de lR telle que $f ( D ) \subset J$ et g une application de J dans On appelle composée des applications f et $^ { g , }$ et on note $g \circ f ,$ l 'application définie $p a r ^ { ( 3 ) }$ 

$$
x \in D \longmapsto g (f (x)).
$$

Remarque Il ne faut pas confondre l'application $g \circ f$ qui est la composée des applications $f$ et $g$ et l'application $f \circ g$ qui est la composée des applications $g$ et $f$ . La composition d'applications n 'est pas commutative. Ainsi, si l'on considère 

$$
f: t \in \mathbb {R} ^ {+} \longmapsto \sqrt {t} \quad \text { et } \quad g: t \in \mathbb {R} \longmapsto \cos (t)
$$

alors $g \circ f : t \in \mathbb { R } ^ { + } \mapsto \cos ( { \sqrt { t } } )$ et 

$$
f \circ g: t \in \bigcup_ {n \in \mathbb {Z}} [ (4 n - 1) \frac {\pi}{2}, (4 n + 1) \frac {\pi}{2} ] \longmapsto \sqrt {\cos (t)}.
$$

On remarquera également que l 'ensemble de définition de go f n'est pas obligatoirement identique à celui de $f .$ On peut schématiser la composition des applications $f : D \longrightarrow \mathbb { R }$ et $g : J \longrightarrow \mathbb { R }$ de la manière suivante 

$$
D \longrightarrow f (D) \subset J \longrightarrow \mathbb {R}
$$

$$
x \quad \longmapsto \quad y = f (x) \quad \longmapsto \quad z = g (y) = g (f (x))
$$

Relation d'ordre ${ \mathcal { A } } ( D , \mathbb { R } )$ 

On définit <sup>(4></sup> sur ${ \mathcal { A } } ( D , \mathbb { R } )$ la relation � par 

$$
\forall (f, g) \in \mathcal {A} (D, \mathbb {R}) ^ {2} \quad \left(f \leqslant g \Longleftrightarrow (\forall x \in D \quad f (x) \leqslant_ {\mathbb {R}} g (x))\right)
$$

où $\leqslant _ { 3 }$ désigne la relation d'ordre sur R 

$\leqslant$ ${ \mathcal { A } } ( D , \mathbb { R } )$ 

- elle est réflexive : $\forall f \in { \mathcal { A } } ( D , \mathbb { R } ) \quad f \leqslant f$ 

- elle est anti-symétrique $\forall ( f , g ) \in { \mathcal { A } } ( D , \mathbb { R } ) ^ { 2 } ~ \left( f \leqslant g \mathrm { ~ \ e t ~ \ } g \leqslant f \right) \implies f = g ;$ 

- elle est transitive : $\forall ( f , g , h ) \in ( A ( D , \mathbb { R } ) ) ^ { 3 } \quad ( f \leqslant g \mathrm { ~ e t ~ } g \leqslant h ) \implies f \leqslant h .$ 

La relation $\leqslant$ <sub>est</sub> <sub>une</sub> <sub>relation</sub> <sub>compatible</sub> <sub>avec</sub> <sub>les</sub> <sub>lois</sub> <sub>+</sub> <sub>et</sub> x : 

$$
\begin{array}{r l} {- \forall (f, g, h) \in (\mathcal {A} (D, \mathbb {R})) ^ {3}} & {\left(f \leqslant g \implies f + h \leqslant g + h\right);} \\ {- \forall (f, g, h) \in (\mathcal {A} (D, \mathbb {R})) ^ {3}} & {\left(\left(f \leqslant g\right) \mathrm{et} \left(0 \leqslant h\right) \implies f \times h \leqslant g \times h\right).} \end{array}
$$

Ces propriétés découlent de manière directe des propriétés de la relation d'ordre $\leqslant _ { \mathtt { R } }$ dans IR, voir page 100. 

La relation n 'est pas une relation d 'ordre total<sup><6l</sup> . En efet , considérons le<sub>s</sub> applications $f : x \in \mathbb { R } \mapsto x$ et $g : x \in \mathbb { R } \mapsto x ^ { 2 }$ • On a 

$$
\forall x \in [ 0, 1 ] \quad f (x) \geqslant_ {\mathbb {R}} g (x) \quad \text {   et   } \quad \forall x \notin [ 0, 1 ] \quad f (x) \leqslant_ {\mathbb {R}} g (x).
$$

Par conséquent on $\mathbf { n ^ { \prime } a }$ ni $f \leqslant g$ , ni $g \leqslant f$ sur R 

Remarque On écrit aussi $g \geqslant f$ au lieu de $f \leqslant g$ . On définit égalemen<sub>t</sub> relation < sur $\mathcal { A } ( D , \mathbb { R } )$ par 

$$
\forall (f, g) \in \mathcal {A} (D, \mathbb {R}) ^ {2} \quad \left(f <   g \Longleftrightarrow (\forall x \in D \quad f (x) <   _ {\mathfrak {R}} g (x))\right)
$$

et on écrit aussi $g > f$ au lieu de $f < g .$ 

## 13.1.2 Monotonicité, parité et périodicité

Soit f une application de IR dans R 

0 d <sup>.</sup> <sup>f</sup> <sup>.</sup> n it que est paire s1 .(7) : vx <sup>E</sup> .ir; -<sup>x</sup> = <sup>x</sup> <sup>.)</sup> 

La représentation graphique d'une fonction paire admet l'axe des ordonnées comme axe de symétrie. 

0 d<sup>.</sup> <sup>f</sup> t <sup>.</sup> n it que es impaire . si .(7) : vx <sup>E</sup> .ir; <sup>-x</sup> = <sup>-</sup> x .<sup>)</sup> 

La représentation graphique d'une fonction impaire admet l 'origine du repère comme axe de symétrie. 

On dit que f est périodique s 'il existe un réel T strictement positif tel que<sup><s)</sup> 

$$
\forall x \in \mathbb {R} f (x + T) = f (x).
$$

On appelle période fondamentale de f le plus petit réel T strictement positif, 

Exemple $\mathbf { L a }$ fonction sinus est impaire et périodique, de période $2 \pi$ et la fonction cosinus est paire et périodique, de période 27f. 

EXERCICE 1 Montrer que l'application $x \in \mathbb { R } \mapsto x - \operatorname { E } ( x )$ est périodique de période 1. 

oient D un sous-ensemble non vide de et f une application de D dans On dit que f est croissante sur D si 

$$
\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad \left(x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \leqslant f (x _ {2})\right).
$$

On dit que f est strictement croissante sur D si 

$$
\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad \left(x _ {1} <   x _ {2} \implies f (x _ {1}) <   f (x _ {2})\right).
$$

On dit que f est décroissante sur D si 

$$
\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad \left(x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \geqslant f (x _ {2})\right).
$$

On dit que f est strictement décroissante sur D si 

$$
\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad \left(x _ {1} <   x _ {2} \implies f (x _ {1}) > f (x _ {2})\right).
$$

On dit que f est monotone sur D si f est croissante sur D ou si f est décroissante sur $D ,$ autrement dit si 

$$
\begin{array}{l l} & \left(\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad (x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \leqslant f (x _ {2}))\right) \\ \text {ou} & \left(\forall (x _ {1}, x _ {2}) \in D ^ {2} \quad (x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \geqslant f (x _ {2}))\right). \end{array}
$$

La place des quantificateurs est extrêmement importante. Ainsi l'assertion 

$$
\begin{array}{r l} \forall (x _ {1}, x _ {2}) \in D ^ {2} & \Big ( \begin{array}{l l l} (x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \leqslant f (x _ {2})) & \text {ou} \\ (x _ {1} \leqslant x _ {2} \implies f (x _ {1}) \geqslant f (x _ {2})) & \end{array} \Big) \end{array}
$$

est vraie pour toute application définie sur D et ne traduit pas le fait que f est monotone sur D. 

On dit que f est strictemen t monotone sur D si f est strictement croissante sur D ou si f est strictement décroissante sur D. 

Remarque La négation de l'assertion $\ll f$ est monotone sur $D \gg$ est $\ll f$ n 'est pas croissante sur $D$ et f n 'est pas décroissante sur $D \gg$ Sous forme d'assertion quantifiée, cela se traduit par : 

$$
\left(\exists (x _ {1}, x _ {2}) \in D ^ {2} \quad \left(x _ {1} \leqslant x _ {2} \text {   et   } f (x _ {1}) > f (x _ {2})\right)\right)
$$

et 

$$
\left(\exists (x _ {1} ^ {\prime}, x _ {2} ^ {\prime}) \in D ^ {2} \quad \left(x _ {1} ^ {\prime} \leqslant x _ {2} ^ {\prime} \text {   et   } f (x _ {1} ^ {\prime}) <   f (x _ {2} ^ {\prime})\right)\right).
$$

Ainsi l 'application $f : x \in \mathbb { R } \mapsto x \left( x - 2 \right)$ n'est pas monotone sur lR puisque 

$$
\left(- 1 \leqslant 0 \text {   et   } f (- 1) > f (0)\right) \quad \text { et } \quad \left(1 \leqslant 3 \text {   et   } f (1) <   f (3)\right).
$$

## Exemples

1. La fonction sinus est strictement croissante sur $[ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ . En efet, voir page 1<sub>5</sub>7<sub>,</sub> quels que soient $x _ { 1 } , x _ { 2 }$ dans $\textstyle \left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ avec $x _ { 1 } < x _ { 2 }$ , on a 

$$
\sin (x _ {2}) - \sin (x _ {1}) = 2 \sin \left(\frac {1}{2} (x _ {2} - x _ {1})\right) \cos \left(\frac {1}{2} (x _ {2} + x _ {1})\right)
$$

avec $\textstyle { \frac { 1 } { 2 } } { \bigl ( } x _ { 2 } - x _ { 1 } { \bigr ) } \in ] 0 , { \frac { \pi } { 2 } } ]$ et $\begin{array} { r } { \frac { 1 } { 2 } ( x _ { 2 } + x _ { 1 } ) \ \in \vert \ - \ \frac { \pi } { 2 } , \frac { \pi } { 2 } \vert . } \end{array}$ La fonction cosinus es strictement positive sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et la fonction sinus est strictement positive sur $\textstyle \left| 0 , { \frac { \pi } { 2 } } \right]$ On en déduit que sin $\begin{array} { r } { \left( \frac { 1 } { 2 } \big ( x _ { 2 } - x _ { 1 } \big ) \right) } \end{array}$ cos $\left( { \frac { 1 } { 2 } } ( x _ { 2 } + x _ { 1 } ) \right) \ > \ 0$ puis que $\sin ( x _ { 2 } ) { \overset { \ } { > } } \sin ( x _ { 1 } )$ . D'après la définition, cela permet de conclure que la fonction sinus est strictement croissante sur $[ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ 

<sub>2 .</sub> <sub>Montrons</sub> <sub>que</sub> <sub>l a</sub> <sub>fonction</sub> <sub>partie</sub> <sub>entière,</sub> <sub>voir</sub> <sub>page</sub> <sub>110,</sub> <sub>est</sub> <sub>croissante</sub> <sub>sur</sub> JFt Soient x et y deux réels tels que $x \leqslant y$ . Notons $n = \operatorname { E } ( x )$ ; on a $x \in [ n , n + 1 [$ Procédons par disjonction de cas. 

- Ou bien $y \in [ n , n + 1 [$ et dans ce cas $\operatorname { E } ( y ) = n = \operatorname { E } ( x )$ 

- Ou bien $y \notin [ n , n + 1 ]$ et dans ce cas , il existe $p \in \mathbb Z$ avec $p > n$ tel que $y \in [ p , p + 1 [ . \mathrm { \ O n } \mathrm { \ a } \mathrm { \ E } ( y ) = p > n = \mathrm { E } ( x )$ 

Dans tous les cas , $\operatorname { E } ( y ) \geqslant \operatorname { E } ( x )$ , ce qui permet d'afirmer que la fonction partie entière est croissante sur 

EXERCICE 2 Montrer que la fonction cosinus est strictement décrois sante sur $[ 0 , \pi ]$ 

## PROPOSITION 13.4

<sub>)< La</sub> <sub>somme</sub> <sub>de</sub> 2 <sub>applications</sub> <sub>paires</sub> <sub>(resp.</sub> <sub>impaires)</sub> <sub>est</sub> <sub>une</sub> <sub>application</sub> <sub>paire</sub> (resp. impaire) . Le produit de applications paires ou de applications impaires est une application paire. Le produit d 'une application paire et d'une application impaire est une application impaire. 

<sub>)< La</sub> <sub>somme</sub> <sub>et</sub> <sub>le</sub> <sub>produit</sub> <sub>de</sub> 2 <sub>applications</sub> <sub>périodiques</sub> <sub>de</sub> <sub>même</sub> <sub>période</sub> <sub>T</sub> <sub>est</sub> une une application périodique. 

<sub>)< La</sub> <sub>somme</sub> <sub>de</sub> 2 <sub>applications</sub> <sub>croissantes</sub> <sub>(resp.</sub> <sub>décroissantes)</sub> <sub>est</sub> <sub>une</sub> <sub>appli-</sub> cation croissante (resp. décroissante) . 

Démonstration Ces propriétés se démontrent sans dificulté en revenant aux définitions. Considérons par exemple deux applications $f$ et g paires. L'application $h = f + g$ vérifie pour tout $x \in \mathbb { R }$ , 

$$
h (- x) = f (- x) + g (- x) = f (x) + g (x) = h (x).
$$

<sub>On</sub> <sub>en</sub> <sub>déduit</sub> <sub>que</sub> <sub>h</sub> <sub>est</sub> <sub>une</sub> <sub>application</sub> <sub>paire,</sub> <sub>autrement</sub> <sub>dit</sub> <sub>que</sub> <sub>la</sub> <sub>som</sub>me de 2 applications paires est une application paire. D 

Remarque $\mathbf { L a }$ somme (resp. le produit) de 2 applications périodiques d<sup>e</sup> même période $T$ est une une application périodique, mais la période de ce<sup>tte</sup> application n'est pas nécessairement égale T. Par exemple, les fonctions $f : x \mapsto \cos ( x )$ et $g : x \mapsto - \cos ( x )$ sont périodiques de période 27r et $f + g$ qui est la fonction nulle est périodique mais n'a pas de période, $f \times g$ est périodique de période 7r. 

Le produit de 2 applications monotones n'est pas nécessairement une application monotone. Par exemple, l'application $f : x \in \mathbb { R } \mapsto x \left( x - 2 \right)$ est le produit des deux applications strictement croissantes $g _ { 1 } : x \in \mathbb { R } \mapsto x$ et $g _ { 2 } : x \in \mathbb { R } \mapsto x - 2$ mais comme cela a été indiqué la remarque précédente, il ne s'agit pas d'une application monotone. 

```txt
PROPOSITION 13.5 Soient f et g deux applications définies sur R.
✗ Si f est périodique alors g o f est une application périodique.
✗ Si f est croissante (resp. décroissante) et g est croissante (resp. décroissante) alors g o f est une application croissante.
✗ Si f est croissante (resp. décroissante) et g est décroissante (resp. croissante) alors g o f est une application décroissante.
✗ Si f est paire alors g o f est une application paire (sans hypothèse sur la parité g). Si f est impaire et g est paire (resp. impaire) alors g o f est paire (resp. impaire). 
```

Démonstration Ces propriétés se démontrent en revenant aux définitions. Montrons la première propriété, la vérification des autres propriétés est laissée en exercice. Si f est périodique alors il existe $T \in \mathbb { R } _ { + } ^ { * }$ tel que $f ( x + T ) = f ( x )$ pour tout $x \in \mathbb { R }$ Quelle que soit l'application g définie sur IR, on obtient 

$$
\forall x \in \mathbb {R} \quad (g \circ f) (x + T) = g (f (x + T)) = g (f (x)) = (g \circ f) (x).
$$

On en déduit que $g \circ f$ est une application périodique <sup>tio></sup> 

## 13.1.3 Applications bornées

J<On dit que $f \in \mathcal { A } ( D , \mathbb { R } )$ est majorée sur D si : 

$$
\exists M \in \mathbb {R} \quad \forall x \in D \qquad f (x) \leqslant M.
$$

Si $f$ est majorée sur D alors on appelle borne supérieure de f sur D et on < 1> note $\operatorname { s u p } _ { x \in D } f ( x )$ la borne supérieure de l'image de D par $f .$ On a donc 

$$
\sup _ {x \in D} f (x) = \sup \left\{f (x) \mid x \in D \right\} = \sup f (D).
$$

<sub>R</sub> <sub>1</sub> <sub>1</sub> <sub>"'t'</sub> <sub>d</sub> 1 <sub>b</sub> , . (l2) <sub>appe</sub> <sub>ons</sub> <sub>es</sub> <sub>propne</sub> <sub>es</sub> <sub>e</sub> <sub>a</sub> <sub>orne</sub> <sub>supeneure</sub> 

1. $\forall x \in D \quad f ( x ) \ \leqslant \ \operatorname* { s u p } _ { t \in D } f ( t )$ • 

2. $\forall \varepsilon \in \mathbb { R } _ { + } ^ { * } \quad \exists x \in D \quad f ( x ) \ > \ \operatorname* { s u p } _ { t \in D } f ( t ) - \varepsilon .$ 

XOn dit que $f \in \mathcal { A } ( D , \mathbb { R } )$ est sur D si: 

$$
\exists m \in \mathbb {R} \quad \forall x \in D \qquad f (x) \geqslant m.
$$

<sub>Si</sub> <sub>f</sub> <sub>est</sub> <sub>minorée</sub> <sub>sur</sub> <sub>D</sub> <sub>alors</sub> <sub>on</sub> <sub>appelle</sub> borne inférieure de <sub>f</sub> <sub>sur</sub> <sub>D</sub> <sub>et</sub> <sub>on</sub> <sub>note</sub> $\operatorname { i n f } _ { x \in D } f ( x )$ la borne inférieure de l'image de D par f. On a donc 

$$
\inf _ {x \in D} f (x) = \inf \left\{f (x) \mid x \in D \right\} = \inf f (D).
$$

Rappelons les propriétés de la borne inférieure <sup><1 ></sup> 

1. '<lx E D f (x) � inf J(t) , tED 

2. Vs E �+ 3x E D f (x) < inf f (t) + s. tED 

X dit que $f \in \mathcal { A } ( D , \mathbb { R } )$ <sub>est</sub> bornée <sub>sur</sub> <sub>D</sub> <sub>si</sub> <sub>elle</sub> <sub>est</sub> <sub>à</sub> <sub>la</sub> <sub>fois</sub> <sub>majorée</sub> <sub>sur</sub> <sub>D</sub> et minorée sur D, autrement dit si 

$$
\exists (M, m) \in \mathbb {R} ^ {2} \quad \forall x \in D \qquad m \leqslant f (x) \leqslant M.
$$

De manière équivalente<sup><13></sup> , l'application f est bornée sur D si 

$$
\exists K \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad | f (x) | \leqslant K.
$$

On dit que $f \in \mathcal { A } ( D , \mathbb { R } )$ est bornée en $\boldsymbol { x } _ { 0 } \in D$ si f est bornée sur un voisinage <sup>< 4></sup> de xo . 

15> Remarque En utilisant les règles de négation d'une assertion quantifiée on obtient qu'une application $f \in \mathcal { A } ( D , \mathbb { R } )$ n 'est pas sur D si : $\forall M \in \mathbb { R } \exists x \in D f ( x ) > M$ . Elle n 'est pas majorée si $\forall m \in \mathbb { R } \exists x \in D f ( x ) < m .$ Enfin, elle n 'est pas bornée $\forall K \in \mathbb { R } _ { + } ^ { * } \ \exists x \in D \ | f ( x ) | > K .$ 

## Exemples

1. Les applications sinus et cosinus sont bornées sur � car 

$$
\left(\forall x \in \mathbb {R} \quad - 1 \leqslant \sin (x) \leqslant 1\right) \quad \text { et } \quad \left(\forall x \in \mathbb {R} \quad - 1 \leqslant \cos (x) \leqslant 1\right).
$$

L'application $\boldsymbol { x } \in \mathbb { R } \mapsto \mathrm { e } ^ { \boldsymbol { x } }$ est minorée et sa borne inférieure est O. Elle n'est pas majorée car quel que soit le réel M, le réel $x = \ln ( 1 + | M | )$ est tel $\begin{array} { r } { \mathrm { e } ^ { x } = | M | + 1 > M . } \end{array}$ 

3. L'application $x \in \mathbb { R } ^ { * } \mapsto 1 / x \mathrm { ~ n ~ } ^ { \prime }$ est pas bornée en O. Pour le prouver, raison nons par l'absurde. Considérons un voisinage V de 0 et supposons que f soi <sub>b</sub>ornée sur V, c'est-à-dire supposons que 

$$
\exists M \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in \mathcal {V} \quad | f (x) | = | 1 / x | \leqslant M.
$$

On déduit de l'inégalité $| 1 / x | \leqslant M$ que $| x | \geqslant 1 / M$ , ce qui implique que x appartient à l'ensemble $E = ] - \infty , 1 / M ] \cup [ 1 / M , + \infty [ .$ . Cela contredit le fait que $x \in \nu$ car E n'est pas un voisinage de O . 

PROPOSITION 13.6 Soient f et g deux applications définies sur D.
✗ Si f et g sont majorées sur D et si f ≤ g sur D alors $\sup_{x \in D} f(x) \leqslant \sup_{x \in D} g(x).$ ✗ Si f et g sont minorées sur D et si f ≤ g sur D alors $\inf_{x \in D} f(x) \leqslant \inf_{x \in D} g(x).$ ✗ f est minorée si et seulement si (-f) est majorée et $\inf_{x \in D} f(x) = -\sup_{x \in D} (-f(x)).$ 

Démonstration Ces propriétés se démontrent en revenant à la définition de la borne supérieure (resp. borne inférieure) d 'une fonction et en utilisant les Démontrons la première de ces relations . Pour tout $x \in D ,$ , on a d'après les hypothèses $f ( x ) \ \leqslant \ g ( x )$ et par définition de la borne supérieure on a $\begin{array} { r c l } { g ( x ) } & { \leqslant } & { \operatorname* { s u p } _ { t \in D } g ( t ) } \end{array}$ . On en déduit que $M = \operatorname* { s u p } _ { t \in D } g ( t )$ est un majorant de f (D) . Comme par définition <sub>su</sub> $\mathsf { p } _ { t \in D } f ( t )$ est le plus petit des majorants de f(D) on a nécessairement $\begin{array} { r } { \operatorname* { s u p } _ { t \in D } f ( \bar { t } ) \leqslant M } \end{array}$ . La première relation est démon trée. La vérification des autres relations est laissée en exercice. □ 

PROPOSITION 13.7 Soient f et g deux applications définies sur D et λ un réel positif.

✗ Si f est majorée sur D alors λ · f est majorée sur D et $\sup_{x \in D} (\lambda \cdot f)(x) = \lambda \sup_{x \in D} f(x).$ ✗ Si f et g sont majorées sur D alors f + g est majorée sur D et $\sup_{x \in D} ((f + g)(x)) \leqslant \sup_{x \in D} f(x) + \sup_{x \in D} g(x).$ ✗ Si f et g sont majorées et à valeurs positives sur D alors f × g est majorée sur D et $\sup_{x \in D} ((f \times g)(x)) \leqslant \sup_{x \in D} f(x) \times \sup_{x \in D} g(x).$ 

Démonstration Ces propriétés se démontrent en revenant à la définition <sub>de</sub> la borne supérieure d 'une fonction et en utilisant les propriétés de la bor<sub>ne</sub> 

$$
\sup _ {x \in D} \bigl ((f + g) (x) \bigr) = \sup \{f (x) + g (x) \mid x \in D \}.
$$

Or, pour tout $\begin{array} { r c l c l } { x \in D , f ( x ) } & { \leqslant } & { \operatorname* { s u p } _ { t \in D } f ( t ) \mathrm { ~ e t ~ } g ( x ) } & { \leqslant } & { \operatorname* { s u p } _ { t \in D } g ( t ) } \end{array}$ . On <sub>en</sub> déduit que 

$$
f (x) + g (x) \leqslant M \quad \text {   où   } \mathrm{M} = \sup _ {t \in D} f (t) + \sup _ {t \in D} g (t)
$$

et par conséquent M est un majorant de l'ensemble $\{ f ( x ) + g ( x ) \mid x \in D \}$ Comme la borne supérieure de cet ensemble est, par définition, le plus peti<sub>t</sub> des majorants, on a nécessairement 

$$
\sup _ {x \in D} \bigl ((f + g) (x) \bigr) \leqslant M.
$$

La deuxième propriété est démontrée. La vérification des autres relations est laissée en exercice. O 

Exemple Soient $f : x \in [ 0 , 1 ] \mapsto x { \mathrm { ~ e t ~ } } g : x \in [ 0 , 1 ] \mapsto 1 - x$ . On a 

$$
\sup _ {x \in [ 0, 1 ]} (f + g) (x) = 1 \quad \text { et } \quad \sup _ {x \in [ 0, 1 ]} f (x) + \sup _ {x \in [ 0, 1 ]} g (x) = 1 + 1 = 2,
$$

et 

$$
\sup _ {x \in [ 0, 1 ]} (f \times g) (x) = \frac {1}{4} \quad \text {et} \quad \left(\sup _ {x \in [ 0, 1 ]} f (x)\right) \times \left(\sup _ {x \in [ 0, 1 ]} g (x)\right) = 1.
$$

On désigne par $B ( D , \mathbb { R } )$ l'ensemble des applications de $\mathcal { A } ( D , \mathbb { R } )$ qui sont bornées sur D. Il s'agit d 'un sous-espace vectoriel de $\mathcal { A } ( D , \mathbb { R } )$ . Pour $f \in B ( D , \mathbb { R } )$ , on note $\| f \| _ { \infty } = \operatorname* { s u p } _ { x \in D } | f ( x ) |$ 

PROPOSITION 13.8 Pour tout $( f , g ) \in B ( D , \mathbb { R } ) ^ { 2 }$ et pour tout $\lambda \in \mathbb { R }$ , <sup>on</sup> a les propriétés suivantes : 

1. $\| f \| _ { \infty } = 0 \iff f = 0 \quad$ ; 

2. $\| \boldsymbol { \lambda } \cdot \boldsymbol { f } \| _ { \infty } = | \boldsymbol { \lambda } | \ \| \boldsymbol { f } \| _ { \infty } ,$ 

$$
\mathcal {3}. \quad \| f + g \| _ {\infty} \leqslant \| f \| _ {\infty} + \| g \| _ {\infty};
$$

$$
4. \quad \| f \times g \| _ {\infty} \leqslant \| f \| _ {\infty} \times \| g \| _ {\infty}.
$$

Démonstration Les propriétés 2 à 4 découlent des relations données proposition 13. 7 en les considérant avec $| f |$ et $| g |$ . Démontrons la première propriété. Si f est l'application nulle, alors 

$$
\| f \| _ {\infty} = \sup _ {x \in D} | f (x) | = \sup \left\{| f (x) |; x \in D \right\} = \sup \{0 \} = 0.
$$

Réciproquement, si $\| f \| _ { \infty } = 0$ alors $| f |$ est une application majorée par 0, i.e. 

$$
\forall x \in D \quad | f (x) | \leqslant 0.
$$

Comme $| f |$ est positive, on a nécessairement $| f ( x ) | = 0$ pour tout $x \in D _ { \mathrm { : } }$ trement dit ${ \bf \Psi } ^ { ( 1 7 ) } { \bf \Psi } _ { f ( x ) } = 0 $ L'application f est l'application nulle. D 

Remarque Soit E un espace vectoriel sur le corps des réels. Toute application $N : \mathbf { u } \in E \mapsto N ( \mathbf { u } ) \in \mathbb { R } ^ { + }$ vérifiant les 3 premières conditions de la proposi-<sub>t</sub>ion 13 .8 , à savoir : pour tout $( \mathbf { u } , \mathbf { v } ) \in E ^ { 2 }$ et pour tout $\lambda \in \mathbb { R }$ 

1. $N ( \mathbf { u } ) = 0 \Longleftrightarrow \mathbf { u } = 0 ,$ 

2. $N ( \lambda . { \bf u } ) = | \lambda | \ N ( { \bf u } )$ 

3. $N ( \mathbf { u } + \mathbf { v } ) \leqslant N ( \mathbf { u } ) + N ( \mathbf { v } ) ,$ 

est appelée une norme sur E. Un espace vectoriel muni d 'une norme est appelé un espace vectoriel normé. Cette notion est détaillée dans le Cours de deuxième année, chap. 7. 

## 13.2 <sub>Limites</sub>

## 13.2.1 Définitions

DÉFINITION 13.2 Soient D un sous-ensemble non vide de R et $x_{0} \in R$ un point adhérent $^{(18)}$ à D. On dit que l'application f de D dans R admet pour limite le réel $\ell$ en $x_{0}$ si $\forall \varepsilon \in R_{+}^{*} \exists \eta \in R_{+}^{*} \forall x \in R \quad \left( (x \in D \text{ et } |x - x_{0}| \leqslant \eta) \implies |f(x) - \ell| \leqslant \varepsilon \right).$ 

## Exemples

1. Considérons l'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto 2 x / ( x + 2 )$ et montrons qu'elle a pour limite 0 en O. Pour $x \in ] - 1 , 1 [$ [ on a $1 \leqslant 2 + x \leqslant 3$ et par conséquent 

$$
\forall x \in ] - 1, 1 [ \quad | f (x) | \leqslant 2 | x |.
$$

Pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé, la quantité $\left| f ( x ) - 0 \right|$ peut être rendue plus petite que prenant x tel que $2 | x | \leqslant \varepsilon .$ On a ainsi établi que pour tout réel strictement positif $\varepsilon _ { \mathrm { i } }$ on peut trouver un réel strictement positif $\eta ~ ( \eta = ~ \textstyle { \frac { 1 } { 2 } } \varepsilon$ convient) tel que 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/61e6ee0b880a4380eb081a1905f2f1d0eeebf02e70c7dcde200fdafd5499b229.jpg)



Fig. 1 Illustration de l'assertion l'application $f$ admet pour limite R en xo » : pour tout réel strictement positif $\varepsilon ,$ on peut trouver un réel strictement positif $\eta$ tel que $| f ( x ) - \ell | \leqslant \varepsilon$ pour tout $x \in [ x _ { 0 } - \eta , x _ { 0 } + \eta ]$


$$
\forall x \in \mathbb {R} \quad \left(\left(x \in ] - 1, 1 [ \text {   et   } | x | \leqslant \eta\right) \implies | f (x) - 0 | \leqslant \varepsilon\right).
$$

D 'après la définition 13.2, on en conclut que $f$ admet 0 pour limite en O. 

2 . L'application $S : x \in ] 0 , + \infty [ \mapsto 1$ admet pour limite 1 en 0 puisque pour tout réel strictement positif $\varepsilon ,$ , on peut trouver un réel strictement p ositif $\eta$ $( \eta = \varepsilon { \mathrm { ~ c o n v i e n t } } )$ tel que 

$$
\forall x \in \mathbb {R} \qquad \Big ((x \in ] 0, + \infty [ \text {   et   } | x | \leqslant \eta) \implies \underbrace {| S (x) - 1 |} _ {= 0} \leqslant \varepsilon \Big).
$$

## Remarques

1 . On exprime aussi sous forme d'assertion quantifiée le fait que l'application f de D dans admet pour limite le réel f en $x _ { 0 }$ de la manière suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon \big).\tag{1}
$$

2 . L'assertion (1) est équivalente à 

$$
\forall \widetilde {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \frac {1}{2} \widetilde {\varepsilon}\right)\tag{2}
$$

et on peut bien entendu remplacer $\textstyle { \frac { 1 } { 2 } }$ par $\textstyle { \frac { 1 } { 3 } }$ ou tout autre réel stricte<sup>ment</sup> positif. En efet , si l'assertion (1) est vraie pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , elle est vraie pour $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } \widetilde { \varepsilon } } \end{array}$ où $\widetilde { \varepsilon }$ désigne un réel strictement positif quelconque et inversement, s 'assertion (2) est vraie pour tout $\widetilde { \varepsilon } \in \mathbb { R } _ { + } ^ { * }$ , elle est vraie pour $\widetilde { \varepsilon } = 2 \varepsilon$ où e désigne un réel strictement positif quelconque. Ces formes alternatives correspondant à <sub>la</sub> définition 1 3 . 2 seront largement utilisées dans les raisonnements. 

3. Soient D un sous-ensemble de lR et $x _ { 0 }$ un point adhérent à D. D'après la définition 13.2, l 'application $f$ de D dans lR n 'admet pas le réel f pour limite . ( 19) en $_ { x _ { 0 } }$ s1 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in D \qquad \big (| x - x _ {0} | \leqslant \eta \text { et } | f (x) - \ell | > \varepsilon \big).
$$

Le fait que l'application f de D dans lR n'admette pas de limite en $x _ { 0 }$ s'exprime sous forme d'assertion quantifiée de la manière suivante : 

$$
\forall \ell \in \mathbb {R} \quad \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in D \qquad \big (| x - x _ {0} | \leqslant \eta \text {et} | f (x) - \ell | > \varepsilon \big).
$$

Exemple Montrons que l'application 

$$
S: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{r l} - 1 & \text { si } x <   0 \\ 0 & \text { si } x = 0 \\ 1 & \text { si } x > 0 \end{array} \right.
$$

n'admet pas de limite en 0 (voir la figure 2) . D 'une part, pour tout réel f non nul, il existe un réel strictement positif $\begin{array} { r } { \varepsilon \left( \varepsilon = \frac { 1 } { 2 } | \ell | \right. } \end{array}$ convient) tel que 

$$
\forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in \mathbb {R} \qquad \left(| x - 0 | \leqslant \eta \text {et} | S (x) - \ell | = | \ell | > \varepsilon\right)
$$

(par exemple $x = 0$ convient) . Ainsi , S n'admet pas un réel non nul pour limite en O. D 'autre part, elle n'admet pas non plus 0 comme limite en 0 car en prenant $\begin{array} { r } { \epsilon = \frac { 1 } { 2 } } \end{array}$ et pour tout $\eta \in \mathbb { R } _ { + } ^ { \ast }$ en considérant le réel $x = \eta ,$ on a 

$$
| x - 0 | \leqslant \eta \quad \text { et } \quad | S (x) | = 1 > \varepsilon .
$$

EXERCICE 3 Soit D un sous-ensemble de lR et $x _ { 0 }$ un point adhérent à D. Montrer que $f$ admet pour limite 0 en $x _ { 0 }$ si et seulement si $| f |$ admet pour limite 0 en $x _ { 0 }$ , autrement dit montrer que 

$$
\lim _ {x \to x _ {0}} f (x) = 0 \quad \Longleftrightarrow \quad \lim _ {x \to x _ {0}} | f (x) | = 0.
$$

Que peut-on dire si $f$ admet une limite non nulle en $x _ { 0 } ?$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/ca12bb0af9431869666ee3a125fea6fe4385fbb3efbfac93f89e3889c0a001e5.jpg)



Fig. 2 Représentation graphique de la fonction signe S.


La notion de limite pour une application donnée est étroitement liée à l'ensemble de départ de l'application considérée. Ainsi dans l'exemple précédent l'application S de lR dans lR $\mathbf { n } ^ { \prime } \mathbf { a }$ pas de limite en O. Par contre l'application $S _ { + }$ de $\scriptstyle | 0 , + \infty |$ dans lR définie comme la restriction de $S \triangleq \mathbb { S } \operatorname { a } \mathbb { I } 0 , + \infty [$ admet 1 pour limite en 0 et l'application $S _ { - } ~ \mathrm { d e } ~ \mathrm { \large ~ J } - \infty , 0 \mathrm { \large ] }$ dans lR définie comme la restriction de $S \textrm { \ i } \partial \big | - \infty , 0 \big |$ admet - 1 pour limite en 0 (voir la figure 2) . 

PROPOSITION 13.9 Soient D un sous-ensemble de et $x _ { 0 }$ un point adhérent à D. Si l'application f de D dans admet une limite en x0 alors cette limite est unique. 

Démonstration Raisonnons par l'absurde. Supposons que l'application f ad mette 2 deux réels $\ell _ { 1 }$ et $\ell _ { 2 }$ distincts pour limite en $x _ { 0 }$ et considérons le rée strictement positif $\begin{array} { r } { \varepsilon = \frac { 1 } { 3 } | \ell _ { 1 } - \ell _ { 2 } | } \end{array}$ - D'après la définition 13.2, d'une part 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(\left| x - x _ {0} \right| \leqslant \eta_ {1} \implies | f (x) - \ell_ {1} | \leqslant \varepsilon\right)
$$

et d'autre part 

$$
\exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(\left| x - x _ {0} \right| \leqslant \eta_ {2} \implies | f (x) - \ell_ {2} | \leqslant \varepsilon\right).
$$

Notons $\eta = \operatorname* { m i n } ( \eta _ { 1 } , \eta _ { 2 } )$ tout $x \in ] x _ { 0 } - \eta , x _ { 0 } + \eta [ \cap D$ on obtient 

$$
| \ell_ {1} - \ell_ {2} | = | \ell_ {1} - f (x) + f (x) - \ell_ {2} | \leqslant | f (x) - \ell_ {1} | + | f (x) - \ell_ {2} | \leqslant 2 \varepsilon \leqslant \frac {2}{3} | \ell_ {1} - \ell_ {2} |.
$$

$\mathrm { L a }$ relation $\begin{array} { r } { | \ell _ { 1 } - \ell _ { 2 } | \leqslant \frac { 2 } { 3 } | \ell _ { 1 } - \ell _ { 2 } | } \end{array}$ étant impossible si $\ell _ { 1 } \neq \ell _ { 2 }$ , on aboutit à une <sub>contr</sub>adiction. Cela signifie que l 'hypothèse de deux limites distinctes pour f <sub>en</sub> x0 est absurde. On a ainsi démontré que si l'application $f$ admettait une limite en $x _ { 0 }$ celle-ci était nécessairement unique. □ 

<sub>Puis</sub>que lorsque l'application f de D dans admet un réel l' pour limite en $x _ { 0 } \in \overline { { D } }$ celui ci est unique on peut introduire, sans ambiguïté possible, un ymbole pour désigner cette limite. On désigne par $\operatorname* { l i m } _ { x \to x _ { 0 } } f ( x )$ la limite de l ' ap-<sub>pli</sub>cation f de D dans en $x _ { 0 } \in \overline { { D } }$ . Lorsqu 'il n'y a pas d'ambiguïté possible <sub>s</sub>ur l'ensemble de départ de l'application $f ,$ on écrit plus simplement $\operatorname* { l i m } _ { x \to x _ { 0 } } f ( x )$ 

Remarque Dans la définition 1 3 . 2 , on peut indiféremment écrire des inégalités « larges » ou « strictes $\mathfrak { P } \ \left( \leqslant \ \mathsf { o u } \ < \right)$ . En efet , 

$$
| x - x _ {0} | <   \eta \quad \Longrightarrow \quad | x - x _ {0} | \leqslant \eta .
$$

Réciproquement, s'il existe un réel $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que pour tout $x \in D , | x - x _ { 0 } | \leqslant \eta$ implique que $| f ( x ) - \ell | \leqslant \varepsilon$ alors pour tout réel $\eta ^ { \prime } \in \mathbb { R } _ { + } ^ { * }$ avec $\eta ^ { \prime } < \eta$ la condition $| x - x _ { 0 } | < \eta ^ { \prime }$ implique aussi $| f ( x ) - \ell | \leqslant \varepsilon$ . De même, 

$$
| f (x) - \ell | <   \varepsilon \quad \Longrightarrow \quad | f (x) - \ell | \leqslant \varepsilon .
$$

Réciproquement pour $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé, s'il existe un réel $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que pour tout $x \in D , | x - x _ { 0 } | \leqslant \eta$ implique $| f ( x ) - \ell | \leqslant \varepsilon$ alors on peut trouver $\eta ^ { \prime } \in \mathbb { R } _ { + } ^ { * }$ avec $\eta ^ { \prime } < \eta$ tel que $| x - x _ { 0 } | \leqslant \eta ^ { \prime }$ implique $| f ( x ) - \ell | < \varepsilon$ 

EXERCICE 4 Soit D un sous-ensemble de et $x _ { 0 }$ un point adhérent à D. Montrer que $f$ admet pour limite l' en $x _ { 0 }$ si et seulement si $- f$ admet pour limite $- \ell$ en $x _ { 0 }$ , autrement dit montrer que 

$$
\lim _ {x \to x _ {0}} f (x) = \ell \quad \Longleftrightarrow \quad \lim _ {x \to x _ {0}} - f (x) = - \ell .
$$

Il est possible de définir la notion de limite d'une fonction en +o ou en -o et de définir la notion de limite pour une application non bornée en $x _ { 0 }$ 

Soient D un sous-ensemble non vide de et $x _ { 0 }$ un point adhérent à D. On dit que l'application $f$ de $D$ dans admet pour limite $+ \infty$ en $x _ { 0 }$ et on note $\operatorname* { l i m } _ { x \to x _ { 0 } } f ( x ) = + \infty { \mathrm { ~ s i ~ } }$ i, voir la figure 3 , 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies f (x) \geqslant \kappa\right).
$$

X <sub>On</sub> <sub>dit</sub> <sub>que</sub> <sub>l'application</sub> <sub>f</sub> <sub>de</sub> $\textstyle | a , + \infty |$ <sub>dans</sub> lR. <sub>admet</sub> <sub>pour</sub> <sub>limite</sub> <sub>le</sub> <sub>réel</sub> l' en +o et on note $\operatorname* { l i m } _ { x \to + \infty } f ( x ) = \mathring { \ell } \mathrm { s i } ^ { ( 2 1 ) }$ 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} \quad \forall x \in ] a, + \infty [ \quad (x \geqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/163fab7f8bb6c1d8eb356346d370a907c2ce24151b8c6fabc7f4bb42f2a56018.jpg)



Fig. 3 Illustration de l'assertion l'application f admet pou limite +o en pour tout réel on peut trouver un réel 'T/ strictement positif tel que $f ( x ) \geqslant \kappa$ pour tout $x \in [ x _ { 0 } - \eta , x _ { 0 } + \eta ]$


)( On dit que l'application f de $| a , + \infty [$ dans lR admet pour limite $+ \infty \mathrm { e n } + \infty$ et on note $\operatorname* { l i m } _ { x \to + \infty } f ( x ) = + \infty { \mathrm { \ s i } } ^ { ( 2 1 ) }$ 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta \in \mathbb {R} \quad \forall x \in ] a, + \infty [ \quad (x \geqslant \eta \implies f (x) \geqslant \kappa).
$$

)(On dit que l'application $f \ \mathrm { d e } \ \mathrm { \bf { \mathrm { ] } } } - \infty , b \mathrm { \bf { \mathrm { I } } }$ dans lR admet pour limite le réel en -o et on note $\operatorname* { l i m } _ { x  - \infty } f ( x ) = \ell \mathbf { s ^ { \scriptscriptstyle ( 2 2 ) } }$ 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} \quad \forall x \in ] - \infty , b [ \quad (x \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon).
$$

)(On dit que l'application $f \mathrm { d e } ] _ { . ^ { ( 2 2 ) } } \infty , b [$ dans lR admet pour limite +o en -o et on note $\operatorname* { l i m } _ { x \to - \infty } f ( x ) = + \infty$ s1 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta \in \mathbb {R} \quad \forall x \in ] - \infty , b [ \quad (x \leqslant \eta \implies f (x) \geqslant \kappa).
$$

On remarquera que les assertions quantifiées intervenant dans les définitions des diférentes situations possibles en ce qui concerne la limite de $f$ ont une forme très voisine et sont construites à l'aide de diférents blocs quantifiés. La «limite en $x _ { 0 } \mathrm { ~ } \gg$ est traduite par le bloc $\ast \exists \eta \in \mathbb { R } _ { + } ^ { * } \ \forall x \in D \ | x - x _ { 0 } | \leqslant \eta \ \gg$ , la « limite en <sup>+o</sup> » fait intervenir le bloc « <sup>37</sup> E lR 'V<sup>x</sup> E <sup>] a ,</sup> <sup>+o[</sup> <sup>x</sup> <sup>7</sup> ». De <sub>mê</sub>me, la « limite vaut f est traduite par le bloc $\ast \forall \varepsilon \in \mathbb { R } _ { + } ^ { \ast } \ \cdot \cdot \ | f ( x ) - \ell | \leqslant \varepsilon \gg$ <sub>et</sub> la « limite vaut +o est traduite par le bloc $\ast \forall \kappa \in \mathbb { R } \ \cdot \cdot \cdot \ f ( x ) \geqslant \kappa \ \ast$ 

�Soit D un sous-ensemble de lR et xo un point adhérent à D. On dit que l'application f de D dans lR admet pour limite -o en xo si l'application -f met pour limite +o en xo. De même, on dit que f admet pour limite -o en +o (resp . -o) si l'application -f admet pour limite +o en +o (resp. -o). <sub>On</sub> ne particularisera donc pas le cas d'une application ayant pour limite -o dans l 'énoncé des résultats de ce chapitre. 

## Remarques

1. On dit que l'application f admet une limite finie en $x _ { 0 } \in \overline { { \mathbb { R } } }$ si cette limite est un réel . 

2. On montre que si f est une application admettant une limite finie en +o (resp . en -o) alors cette limite est unique. Cette vérification est laissée en exercice (s'inspirer de la démonstration de la proposition 1 3 . 9 en prenant la définition idoine) . 

EXERCICE 5 Montrer que si une fonction périodique admet pour limite en +o le réel f alors il s'agit d'une fonction constante, la constante étant égale à f (on pourra utiliser la proposition 3 . 1 2 , page 1 13) . 

## 13.2.2 Propriétés

PROPOSITION 13.10 Soient D un sous-ensemble de et xo un point adhé- rent à D. Si l'application f de D dans lR admet un réel pour limite en xo alors f est bornée sur {l'intersection de D avec) un voisinage de xo. 

Démonstration Supposons que f admette le réel f pour limite en x0. D'après la définition 13.2 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon\right).
$$

Prenons $\varepsilon = 1$ ; il existe un réel strictement positif 7 tel que pour tout $x \in D$ 

$$
| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant 1.
$$

<sub>0</sub> . . n <sub>en</sub> <sub>dedmt</sub> <sub>que</sub> <sub>pour</sub> $x \in [ x _ { 0 } - \eta , x _ { 0 } + \eta ] \cap D$ on a (23) 

$$
| f (x) | = | f (x) - \ell + \ell | \leqslant | f (x) - \ell | + | \ell | \leqslant 1 + | \ell |.
$$

L'application f est donc bornée sur $\left[ x _ { 0 } - \eta , x _ { 0 } + \eta \right] \cap { \cal D }$ 

On a un résultat analogue dans le cas d'une limite en ±o : si f adme<sub>t</sub> <sub>un</sub> réel pour limite en +o (resp . -o) alors $f$ est bornée sur un voisinage de +o (resp. -o) . 

La proposition suivante fait le lien entre les notions de limite pour une suite <sub>et</sub> pour une application. On rappelle que l'on note $\overline { { \mathbb { R } } } = \mathbb { R } \cup \{ + \infty , - \infty \}$ 

PROPOSITION 13.1 1 Soient D un sous-ensemble de lR et xo un point adhé- rent à D. L'application f de D dans lR admet pour limite $\ell \in \overline { { \mathbb { R } } }$ en $x _ { 0 }$ si et seulement si pour toute suite réelle $( u _ { n } ) _ { n }$ d'éléments de D convergeant vers x0 la suite de terme général $f ( u _ { n } )$ tend vers f. 

Démonstration On suppose que $\ell \in \mathbb { R } ,$ le cas des limites valant ±o se traite de manière analogue en prenant la définition idoine pour la limite donnée page 601 . 

!: Supposons que f admette pour limite f en $x _ { 0 }$ et considérons une suite $( u _ { n } ) _ { n }$ convergeant vers $x _ { 0 }$ . Soit $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé. Puisque $f$ admet pour limite f en $x _ { 0 }$ 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon\right)
$$

et pmsque la smte $( u _ { n } ) _ { n }$ converge vers ${ x _ { 0 } } ^ { ( 2 4 ) }$ 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | u _ {n} - x _ {0} | \leqslant \eta)  .
$$

Pour $n \geqslant N$ on a $\left| u _ { n } - x _ { 0 } \right| \leqslant \eta$ donc $| f ( u _ { n } ) - \ell | \leqslant \varepsilon .$ . Ainsi, 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | f (u _ {n}) - \ell | \leqslant \varepsilon),
$$

ce qui d'après la définition 5 . 1 page 1 72 signifie que la suite de terme général $f ( u _ { n } )$ tend vers f. 

!: Pour montrer la réciproque, raisonnons par l'absurde. Supposons que pour toute suite réelle $( u _ { n } ) _ { n }$ convergeant vers $x _ { 0 }$ la suite de terme général $f ( u _ { n } )$ tend vers f et que f n'admet pas pour limite f en $x _ { 0 }$ . Montrons que l'on aboutit une contradiction. La négation de l'assertion $\ll f$ admet pour limite $\ell$ en $x _ { 0 }$ » s 'écrit : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\eta} \in D \quad \big (| y _ {\eta} - x _ {0} | \leqslant \eta \text {et} | f (y _ {\eta}) - \ell | > \varepsilon \big).
$$

Pour cet c, en prenant pour 7 des valeurs de la forme $1 / n$ où $n \in \mathbb { N } ^ { * }$ , on obtient 

$$
\forall n \in \mathbb {N} \exists y _ {n} \in D \left(| y _ {n} - x _ {0} | \leqslant 1 / n \text { et } | f (y _ {n}) - \ell | > \varepsilon\right).
$$

< 2 51 On dispose donc d'une suite $( y _ { n } ) _ { n }$ qui converge vers $x _ { 0 }$ mais pour laquelle la suite de terme général $f ( y _ { n } )$ avec nos hypothèses. D 

## Remarques

1. <sub>La</sub> proposition 13.11 <sub>se</sub> <sub>généralise</sub> <sub>au</sub> <sub>cas</sub> <sub>des</sub> <sub>limites</sub> <sub>en</sub> <sub>±o</sub> : <sub>une</sub> <sub>condition</sub> <sub>néc</sub>essaire et sufisante pour que l'application f définie au voisinage de +o $\mathrm { ( r e s p . ~ - \infty ) }$ admette pour limite $\ell \in \overline { { \mathbb { R } } } \mathrm { e n } + \infty$ (resp . - o) est que pour toute <sub>s</sub>uite réelle $( u _ { n } ) _ { n }$ tendant vers +o (resp . - o) la suite de terme général $f ( u _ { n } )$ end verse. 

2. De la proposition 13.11, on déduit que si l'on trouve une suite $( u _ { n } ) _ { n }$ qui tend vers $x _ { 0 }$ et pour laquelle la suite de terme général $f ( u _ { n } )$ diverge alors la fo<sub>n</sub>ction f n'a pas de limite en $x _ { 0 }$ 

On peut également prouver que la fonction f n'a pas de limite en $x _ { 0 }$ en exhibant deux suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ convergeant toutes les deux vers $x _ { 0 }$ mais pour lesquelles les suites de terme général $f ( u _ { n } )$ et $f ( v _ { n } )$ tendent vers deux réels distincts. 

## Exemples

L'application $f : x \in \big \vert - 1 , 0 \lbrack \cup \rbrack 0 , 1 \lbrack \mapsto \cos ( 1 / x )$ n'a pas de limite en O. En efet, la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = 1 / ( n \pi )$ converge vers 0 mais la suite de terme général $f ( u _ { n } )$ diverge puisque $f ( u _ { n } ) = ( - 1 ) ^ { n }$ 

2. Montrons que l'application $f : x \in \mathbb { R } \mapsto x \sin ( x )$ n'a pas de limite en $+ \infty .$ Considérons la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \frac { \pi } { 2 } + 2 \pi n } \end{array}$ . Cette suite tend vers +o et la suite de terme général $\begin{array} { r } { f ( u _ { n } ) = \frac { \pi } { 2 } \bar { + } 2 \pi n } \end{array}$ tend vers +o. Par ailleurs , considérons la suite $( v _ { n } ) _ { n }$ de terme général $\upsilon _ { n } = 2 ( n + 1 ) \pi$ . Cette suite tend vers +o et la suite de terme général $f ( u _ { n } ) = 0$ converge vers O. La proposition 13.11 indique que f n'a pas de limite en +o. 

EXERCICE 6 Montrer que la fonction $f : x \mapsto \sin ( 1 / x )$ n'a pas de limite en O. 

THÉORÈME 13.1 (Théorème d'encadrement)
Soient D un sous-ensemble de R et $x_{0}$ un point adhérent à D. Soient f, $g_{1}$ , $g_{2}$ , trois applications de D dans R. On suppose que $g_{1}$ et $g_{2}$ admettent pour limite en $x_{0}$ les réels $\ell_{1}$ et $\ell_{2}$ .
✗ Si pour tout $x \in D$ on a $(g_{1}(x) \leqslant f(x) \leqslant g_{2}(x))$ et si f admet une limite en $x_{0}$ alors $\ell_{1} \leqslant \lim_{\substack{x \to x_{0} \\ x \in D}} f(x) \leqslant \ell_{2}.$ ✗ Si pour tout $x \in D$ on a $(g_{1}(x) \leqslant f(x) \leqslant g_{2}(x))$ et si $\ell_{1} = \ell_{2}$ alors f admet une limite en $x_{0}$ et $\lim_{\substack{x \to x_{0} \\ x \in D}} f(x) = \ell_{1}.$ 

<sub>D</sub>émo<sub>nstration</sub> � <sub>Soit</sub> $( u _ { n } ) _ { n }$ une suite de D convergeant vers $x _ { 0 } \in { \overline { { D } } } .$ D'après les hypothèses, pour tout $n \in \mathbb { N }$ on a 

$$
g _ {1} (u _ {n}) \leqslant f (u _ {n}) \leqslant g _ {2} (u _ {n}).
$$

D 'après la proposition 1 3 . 1 1 , puisque f admet une limite f en $x _ { 0 }$ , la suite de terme général $f ( u _ { n } )$ converge vers f. De même, puisque $g _ { 1 }$ et $g _ { 2 }$ admettent pour limite en $x _ { 0 }$ les réels $\ell _ { 1 }$ et $\ell _ { 2 }$ , on a 

$$
\lim _ {n \to + \infty} g _ {1} (u _ {n}) = \ell_ {1} \qquad \text { et } \qquad \lim _ {n \to + \infty} g _ {2} (u _ {n}) = \ell_ {2}.
$$

D'après le théorème 5 . 1 p. 185, on en déduit que 

$$
\ell_ {1} \leqslant \ell \leqslant \ell_ {2}.
$$

:'. Supposons que $\ell _ { 1 } = \ell _ { 2 }$ . D 'après ce qui précède, la suite de terme génér<sub>al</sub> $f ( u _ { n } )$ converge vers $\ell _ { 1 }$ . Ce résultat est acquis pour toute suite $( u _ { n } ) _ { n }$ convergeant vers x0 . D 'après la proposition <sup>13. 1 1 ,</sup> on en déduit d'une part que f admet une limite en $x _ { 0 }$ et d'autre part que cette limite est $\ell _ { 1 }$ O 

## Remarques

1 . On peut énoncer un résultat analogue au théorème d'encadrement dans le cas des limites en +o et - o . 

On se convaincra que l 'hypothèse $\textit { \textbf { \textit { \textbf { \textit { q } } } } } _ { f }$ admet une limite en $x _ { 0 } \mathrm { ~ \gg ~ }$ est indispensable dans le premier énoncé, mais ne l'est plus dans le second en lisant attentivement la démonstration de la proposition. 

Exemple Intéressons-nous à la limite en 0 de l'application $f : x \in \mathbb { R } ^ { * } \mapsto \textstyle { \frac { \sin ( x ) } { x } }$ Soit $x \in ] 0 , { \frac { \pi } { 2 } } [$ [ la mesure en radian <sup>(27)</sup> d'un angle de sommet 0 (voir la figure 4) et $c$ le cercle centré en de rayon $R = O A = 1$ 

Il est clair que l'aire d u triangle $O A P$ est strictement plus petite que l'aire du secteur angulaire $O A P ;$ elle-même strictement plus petite que l'aire du triangle $O A E { \mathrm { , } }$ autrement $\mathrm { { \bar { d i t } } } ^ { ( 2 8 ) }$ on $\mathbf { a } ,$ 

$$
\frac {1}{2} O A \times C P <   \frac {x}{2} <   \frac {1}{2} O A \times A E.
$$

$\mathrm { O r , ~ } O A \ = \ 1 , \ O C \ = \ \cos ( x ) , \ C P \ =$ sin(x) et $A E = \tan ( x )$ . On a donc 

$$
0 <   \sin (x) <   x <   \tan (x).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/e591d7f7def7dd424badec61d6565658e6575f7665b9b5cbe153e32bc7f99446.jpg)



Fig. 4 Notations utilisées.


On en déduit que pour tout $x \in ] 0 , { \frac { \pi } { 2 } } [ ,$ 

$$
1 <   \frac {x}{\sin (x)} <   \frac {1}{\cos (x)} \quad \text { autrement   dit   que } \quad \cos (x) <   \frac {\sin (x)}{x} <   1.
$$

La parité des fonctions sinus et cosinus implique que 

$$
\forall x \in ] - \frac {\pi}{2}, 0 [ \cup ] 0, \frac {\pi}{2} [ \cos (x) <   \frac {\sin (x)}{x} <   1.
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } \cos ( x ) = 1 } \end{array}$ , le théorème d'encadrement permet de conclure que 

$$
\lim _ {x \to 0} \frac {\sin (x)}{x} = 1.
$$

Par « passage la limite » certaines inégalités strictes peuvent devenir des inégalités larges , i.e. même si pour tout $x \in \left] a , b \right[$ on a $g _ { 1 } ( x ) < f ( x ) < g _ { 2 } ( x )$ , on ne peut pas conclure que $\ell _ { 1 } < \operatorname* { l i m } _ { x  x _ { 0 } } f ( x ) < \bar { \ell } _ { 2 }$ 

Un contre-exemple est fourni par l'a plication $f : x \in ] 0 , + \infty [ \mapsto { \frac { 1 } { x + 1 } }$ . On a $0 < f ( x ) < 1$ pour tout $x \in ] 0 , + \infty [$ mais $\operatorname* { l i m } _ { x \to 0 } f ( x ) = 1 { \mathrm { ~ e t ~ } } \operatorname* { l i m } _ { x \to + \infty } f ( x ) { \stackrel { . } { = } } 0 .$ 

THÉORÈME 13.2 Soient D un sous-ensemble de R et $x_{0}$ un point adhérent à D. Soient f et g deux applications de D dans R telles que $\forall x \in D \quad f(x) \geqslant g(x).$ 1. $Si \lim_{x \to x_{0}} g(x) = +\infty$ alors $\lim_{x \to x_{0}} f(x) = +\infty.$ 2. $Si \lim_{x \to x_{0}} f(x) = -\infty$ alors $\lim_{x \to x_{0}} g(x) = -\infty.$ 

Démonstration Soit $( u _ { n } ) _ { n }$ une suite valeurs dans D et convergeant vers $x _ { 0 }$ D 'après les hypothèses , pour tout $n \in \mathbb { N }$ on a 

$$
f (u _ {n}) \geqslant g (u _ {n}).\tag{3}
$$

Puisque g tend vers +o en $x _ { 0 }$ , la proposition 1 3 . 1 1 indique que la suite de terme général $g ( u _ { n } )$ tend vers +o. D'après la proposition 5 . 1 5 , page 186, on déduit de la relation (3) que la suite de terme général $f ( u _ { n } )$ tend vers +o. Ce résultat est vrai pour toute suite $( u _ { n } ) _ { n }$ convergeant vers $x _ { 0 }$ . D ' après l a proposition 1 3. 1 1 cela implique que 

$$
\lim _ {x \rightarrow x _ {0}} f (x) = + \infty .
$$

Ç: <sub>La</sub> <sub>seconde</sub> <sub>assertion</sub> <sub>de</sub> <sub>la</sub> <sub>proposition</sub> <sub>se</sub> <sub>déduit</sub> <sub>de</sub> <sub>la</sub> <sub>première</sub> <sub>assertion</sub> <sub>et</sub> de l'équivalence 

$$
\bigl (\forall x \in D \quad f (x) \geqslant g (x) \bigr) \quad \Longleftrightarrow \quad \bigl (\forall x \in D \quad - g (x) \geqslant - f (x) \bigr).
$$

Si $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } } f ( x ) = - \infty } \end{array}$ alors $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } - f ( x ) = + \infty } \end{array}$ et on en déduit d'après <sup>l</sup>a première partie de la démonstration que $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } } - g ( x ) = + \infty } \end{array}$ . On a donc $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } g ( x ) = - \infty } \end{array}$ D 

<sup>L</sup>e résultat du théorème 1 3 . 2 reste exact si $x _ { 0 } = + \infty$ ou si $x _ { 0 } = - \infty$ 

## 13.2.3 Opérations algébriques sur les fonctions admettant une limite

PROPOSITION 13.12 (Cas des limites finies)
Soient D un sous-ensemble de R, $x_{0}$ un point adhérent à D et f et g deux applications de D dans R. Si f a pour limite $\ell$ en $x_{0}$ et g a pour limite $\ell'$ en $x_{0}$ alors,
1. $\lim_{x\to x_{0}}|f(x)|=|\ell|$ ;
2. $\forall\lambda\in\mathbb{R}\quad\lim_{x\to x_{0}}(\lambda\cdot f)(x)=\lambda\ell;$ 3. $\lim_{x\to x_{0}}(f+g)(x)=\ell+\ell';$ 4. $\lim_{x\to x_{0}}(f\times g)(x)=\ell\ell'.$ 5. Si de plus on suppose que $\ell'\neq0$ alors $\lim_{x\to x_{0}}\left(\frac{f}{g}(x)\right)=\frac{\ell}{\ell'}$ . 

Démonstration $\trianglerighteq$ Supposons que f admette pour limite f en $x _ { 0 }$ ; on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon \big).\tag{4}
$$

D 'après la seconde inégalité triangulaire , on <29 > $\mathrm { ~ a ~ } \big | | f ( x ) | - | \ell | \big | \leqslant | f ( x ) - \ell | .$ L'assertion (4) implique donc que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (| x - x _ {0} | \leqslant \eta \implies | | f (x) | - | \ell | | \leqslant \varepsilon \big).
$$

D 'après la définition 13.2, ceci signifie que l'application $| f |$ admet pour limite en $x _ { 0 }$ le réel l fl. 

I'.: <sub>La</sub> <sub>seconde</sub> <sub>assertion</sub> <sub>résulte</sub> <sub>de</sub> <sub>l'égalité</sub> <sub>suivante</sub> <sub>pour</sub> $x \in D$ et $\lambda \in \mathbb { R }$ $| ( \lambda \cdot f ) ( x ) | = | \lambda | | f ( x ) |$ 

Supposons que $f$ admette pour limite $\ell$ en $x _ { 0 }$ et que g admette pour limite $\ell ^ { \prime }$ en $x _ { 0 }$ et considérons un réel strictement positif e. En utilisant la première inégalité triangulaire, on obtient pour tout $\boldsymbol { x } \in D$ 

$$
\left| (f (x) + g (x)) - (\ell + \ell^ {\prime}) \right| = \left| (f (x) - \ell) + (g (x) - \ell^ {\prime}) \right| \leqslant \left| f (x) - \ell \right| + \left| g (x) - \ell^ {\prime} \right|.
$$

cso D 'après la définition 13.2, on a 

$$
\begin{array}{l l l l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists \eta^ {\prime} \in \mathbb {R} _ {+} ^ {*} & \forall x \in D & \big (| x - x _ {0} | \leqslant \eta^ {\prime} \implies | g (x) - \ell^ {\prime} | \leqslant \frac {1}{2} \varepsilon \big), \\ \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists \eta \in \mathbb {R} _ {+} ^ {*} & \forall x \in D & \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \frac {1}{2} \varepsilon \big). \end{array}
$$

et 

On en déduit que pour tout réel $x \in D$ tel que $\left| x - x _ { 0 } \right| \leqslant \tau$ où $\tau = \operatorname* { m i n } \{ \eta , \eta ^ { \prime } \}$ on a 

$$
\left| (f (x) + g (x)) - (\ell + \ell^ {\prime}) \right| \leqslant \left| f (x) - \ell \right| + \left| g (x) - \ell^ {\prime} \right| \leqslant \frac {1}{2} \varepsilon + \frac {1}{2} \varepsilon = \varepsilon .
$$

On a donc établi que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \tau \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (| x - x _ {0} | \leqslant \tau \implies | (f + g) (x) - (\ell + \ell^ {\prime}) | \leqslant \varepsilon \big).
$$

D 'après la définition 1 3 . 2 , on en conclut que $f + g$ admet pour limite $\ell + \ell ^ { \prime }$ en $x _ { 0 }$ 

La démonstration d e l a quatrième assertion fait l'objet d e l'exercice 7. $\mathrm { L } \mathbf { a }$ dernière assertion est admise. □ 

Le résultat de la proposition 1 3 . 1 2 reste exact si $x _ { 0 } = + \infty$ ou si $x _ { 0 } = - \infty$ 

Remarque Dans le cas où $\ell ^ { \prime } = 0 ,$ , la limite du quotient $f / g$ dépend du <sub>co</sub>mportement des fonctions f et g au voisinage de $x _ { 0 }$ . Si $\ell \in \mathbb { R } ^ { * }$ et si g est de signe constant au voisinage de $x _ { 0 }$ alors $f / g$ tend vers +o ou -o suivant les signes de $g$ et de f. Si $\ell = 0 ,$ on a une forme indéterminée et on ne peut rien conclure sans transformer l 'écriture de $f / g$ 

Exemple Considérons les applications 

$$
f: x \in \mathbb {R} ^ {*} \longmapsto \frac {\sin (x)}{x} \quad \text { et } \quad g: x \in \mathbb {R} \longmapsto \cos (x).
$$

On a $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } f ( x ) = 1 } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } g ( x ) = 1 } \end{array}$ . D 'après la proposition 1 3 . 1 2 on en déduit que 

$$
\lim _ {x \rightarrow 0} \frac {f (x)}{g (x)} = 1 \quad \text {   autrement   dit   que   } \quad \lim _ {x \rightarrow 0} \frac {\tan (x)}{x} = 1.
$$

EXERCICE 7 Soient $f$ et g deux applications définies sur un sousensemble D de lR et $x _ { 0 }$ un point adhérent à D. On suppose que $f$ admet pour limite f en $x _ { 0 }$ et que g admet pour limite $\ell ^ { \prime }$ en $x _ { 0 }$ . 

1 - Montrer que pour tout $\boldsymbol { x } \in D$ on a 

$$
\left| f (x) g (x) - \ell \ell^ {\prime} \right| \leqslant \left| f (x) - \ell \right| \left| g (x) - \ell^ {\prime} \right| + \left| \ell^ {\prime} \right| \left| f (x) - \ell \right| + \left| \ell \right| \left| g (x) - \ell^ {\prime} \right|.
$$

2 - En déduire que l'application $f \times g$ admet pour limite $\ell \ell ^ { \prime }$ en $x _ { 0 }$ (on pourra s'inspirer de ce qui a été fait dans la démonstration de la proposition 1 3 . 1 2 ) . 

E n <sub>ce</sub> <sub>qui</sub> <sub>concerne</sub> <sub>les</sub> <sub>fonctions</sub> <sub>ayant</sub> <sub>pour</sub> <sub>limite</sub> $\pm \infty$ e n $x _ { 0 }$ , o n a les résultats 1 suivant que nous admettrons 

## PROPOSITION 13. 13 (Cas des limites infinies)

Soient D un sous-ensemble de � et $\scriptstyle x _ { 0 }$ un point adhérent à D. Soient f et g deux applications de D dans 

$$
1. S i \lim _ {x \rightarrow x _ {0}} g (x) = + \infty e t \lim _ {x \rightarrow x _ {0}} f (x) = \ell a v e c \ell \in \mathbb {R} \cup \{+ \infty \} a l o r s
$$

$$
\lim _ {x \to x _ {0}} (f + g) (x) = + \infty .
$$

$$
2. S i \lim _ {x \to x _ {0}} g (x) = + \infty e t \lim _ {x \to x _ {0}} f (x) = \ell a v e c \ell \in \mathbb {R} _ {+} ^ {*} \cup \{+ \infty \} a l o r s
$$

$$
\lim _ {x \to x _ {0}} (f \times g) (x) = + \infty .
$$

$$
3. S i \lim _ {x \to x _ {0}} g (x) = + \infty e t \lim _ {x \to x _ {0}} f (x) = \ell a v e c \ell \in \mathbb {R} _ {-} ^ {*} \cup \{- \infty \} a l o r s
$$

$$
\lim _ {x \to x _ {0}} (f \times g) (x) = - \infty .
$$

$$
4. S i \lim _ {x \to x _ {0}} g (x) = + \infty e t \lim _ {x \to x _ {0}} f (x) = \ell a v e c \ell \in \mathbb {R} a l o r s
$$

$$
\lim _ {x \to x _ {0}} \frac {f}{g} (x) = 0.
$$

<sub>Le</sub> <sub>résultat</sub> <sub>de</sub> <sub>la</sub> <sub>proposition</sub> 1 3 . 1 3 <sub>reste</sub> <sub>exact</sub> <sub>si</sub> $x _ { 0 } = + \infty$ ou si $x _ { 0 } = - \infty$ 

On ne peut absolument rien conclure de manière générale en ce qui concerne les fonctions qui n'ont pas de limite (dans Par exemple les fonctions 

$$
f: x \longmapsto \sin (x) \quad \text { et } \quad g: x \longmapsto 1 + \sin (x)
$$

n'ont pas de limite en +o. La fonction $f + g$ n'a pas non plus de limite en +o mais la fonction $f - g$ admet pour limite 1 en $+ \infty$ . Par ailleurs , si $f$ admet une limite dans $\overline { { \mathbb { R } } }$ en $\scriptstyle x _ { 0 }$ et $g$ n'admet pas de limite en $x _ { 0 }$ , alors les fonctions $f + g$ et $f \times g$ n 'ont pas de limite en $\scriptstyle x _ { 0 }$ 

On peut résumer les propriétés qui ont été énoncées sous forme de tableaux. Le tableau suivant indique la limite éventuelle de la fonction $f { + } g$ relativement aux valeurs de la limite des fonctions $f$ et g. On écrit IND pour forme indéterminée lorsque les hypothèses ne permettent pas de conclure. 

<table><tr><td>f + g</td><td><eq>\ell&#x27;</eq></td><td>+∞</td><td>-∞</td></tr><tr><td><eq>\ell</eq></td><td><eq>\ell + \ell&#x27;</eq></td><td>+∞</td><td>-∞</td></tr><tr><td>+∞</td><td>+∞</td><td>+∞</td><td>IND</td></tr><tr><td>-∞</td><td>-∞</td><td>IND</td><td>-∞</td></tr></table>


$\mathrm { L e }$ tableau suivant indique la limite éventuelle d e l a fonction $f \times g$ relativement $\mathtt { a u x }$ valeurs de la limite des fonctions $f$ et $g .$ .


<table><tr><td><eq>f \times g</eq></td><td><eq>\ell&#x27; &gt; 0</eq></td><td><eq>\ell&#x27; = 0</eq></td><td><eq>\ell&#x27; &lt; 0</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td></tr><tr><td><eq>\ell &gt; 0</eq></td><td><eq>\ell \times \ell&#x27;</eq></td><td>0</td><td><eq>\ell \times \ell&#x27;</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td></tr><tr><td><eq>\ell = 0</eq></td><td>0</td><td>0</td><td>0</td><td>IND</td><td>IND</td></tr><tr><td><eq>\ell &lt; 0</eq></td><td><eq>\ell \times \ell&#x27;</eq></td><td>0</td><td><eq>\ell \times \ell&#x27;</eq></td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>+\infty</eq></td><td><eq>+\infty</eq></td><td>IND</td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td></tr><tr><td><eq>-\infty</eq></td><td><eq>-\infty</eq></td><td>IND</td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td></tr></table>


Le tableau suivant indique la limite éventuelle de la fonction $f / g$ relativement aux valeurs de la limite des fonctions f et $g .$


<table><tr><td>f / g</td><td><eq>\ell&#x27; &gt; 0</eq></td><td><eq>\ell&#x27; = 0</eq></td><td><eq>\ell&#x27; &lt; 0</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td></tr><tr><td><eq>\ell &gt; 0</eq></td><td><eq>\ell/\ell&#x27;</eq></td><td>IND (<eq>\pm\infty</eq>)</td><td><eq>\ell/\ell&#x27;</eq></td><td>0</td><td>0</td></tr><tr><td><eq>\ell = 0</eq></td><td>0</td><td>IND</td><td>0</td><td>0</td><td>0</td></tr><tr><td><eq>\ell &lt; 0</eq></td><td><eq>\ell/\ell&#x27;</eq></td><td>IND (<eq>\pm\infty</eq>)</td><td><eq>\ell/\ell&#x27;</eq></td><td>0</td><td>0</td></tr><tr><td><eq>+\infty</eq></td><td><eq>+\infty</eq></td><td>IND (<eq>\pm\infty</eq>)</td><td><eq>-\infty</eq></td><td>IND</td><td>IND</td></tr><tr><td><eq>-\infty</eq></td><td><eq>-\infty</eq></td><td>IND (<eq>\pm\infty</eq>)</td><td><eq>+\infty</eq></td><td>IND</td><td>IND</td></tr></table>

Les seules méthodes valables pour le calcul de limites sont celles qui dé coulent de manière directe de l'utilisation de l'une des règles énoncées dans dans le cours doit faire l'objet d 'une j ustification . Il existe de nombreuses méthodes de raisonnement incorrectes qui aboutissent à la valeur attendue pour la limite. Bien entendu le calcul est alors sans valeur. 

Nous admettons le résultat suivant concernant la limite de la composée de 2 applications. 

PROPOSITION 13.14 (Limite de la composée de 2 applications) Soient D un sous-ensemble de JR, $x _ { 0 }$ un point adhérent à D et $\ell \in { \overline { { \mathbb { R } } } }$ . So<sub>ient</sub> f une application de D dans JR, $D ^ { \prime }$ un sous-ensemble de lR tel que $f ( D ) \subset D ^ { \prime }$ et g une application de $D ^ { \prime }$ dans Si f admet pour limite Yo en $x _ { 0 }$ et si g admet pour limite f, en y0 alors $g \circ f$ admet pour limite f, en $x _ { 0 }$ 

Le résultat de la proposition 13 . 14 reste exact s $x _ { 0 } = + \infty$ ou si $x _ { 0 } = - \infty$ 

U n cas particulier important d e la proposition 13. 14 est celui o ù $D \subset D ^ { \prime }$ e t o ù $D$ $D ^ { \prime }$ $g \circ f$ est la restriction de g à l'ensemble $D$ : 

$$
g \circ f: \quad x \in D \longmapsto x \in D ^ {\prime} \longmapsto g (x) \in \mathbb {R}.
$$

D ' après la proposition 1 3 . 1 4 si $g$ admet pour limite f, en $\boldsymbol { x } _ { 0 } \in \overline { { \boldsymbol { D } } }$ alors l ' application $g \circ f = g | _ { D }$ admet également pour limite $\ell$ en $x _ { 0 }$ . La réciproque est bi<sub>en</sub> entendu fausse. 

Exemple Considérons les ensembles $D = ] 0 , + \infty [ , D ^ { \prime } = \mathbb { R }$ et l'application $g : x \in D ^ { \prime } \mapsto x ^ { 2 }$ . On a $\operatorname* { l i m } _ { { \boldsymbol { x } } \to 0 \atop { \boldsymbol { x } } \in D ^ { \prime } } g ( { \boldsymbol { x } } ) = 0$ donc $\operatorname * { l i m } _ { x  0 } g | _ { D } ( x ) = 0 .$ 

Sous ces mêmes hypothèses , supposons maintenant que $x _ { 0 }$ soit un point d'accumulation de $D ^ { \prime }$ et que $D = D ^ { \prime } \backslash \{ x _ { 0 } \}$ . Dans le cas où l'application $g | _ { D }$ admet pour limite $\ell$ en $x _ { 0 }$ sans que $g$ ait une limite en $x _ { 0 }$ , on note 

$$
\ell = \lim_{\substack{x\to x_{0}\\ x\neq x_{0}}}g(x).
$$

Exemple L'application $g : x \in \mathbb { R } \mapsto \left\{ \begin{array} { l l } { - x } & { \mathrm { ~ s i ~ } x < 0 } \\ { \mathrm { ~ 1 ~ } } & { \mathrm { ~ s i ~ } x = 0 } \\ { \ x } & { \mathrm { ~ s i ~ } x > 0 } \end{array} \right.$ n 'a pas de limite en 0 mais $\operatorname* { l i m } _ { x  0 \atop x \neq 0 } g ( x ) = 0 .$ 

On remarquera que si $\operatorname* { l i m } _ { x \to x _ { 0 } \atop x \neq x _ { 0 } } g ( x ) = \ell$ et si $g ( x _ { 0 } ) = \ell$ alors $_ \textit { g a }$ <sub>pour</sub> <sub>limite</sub> f en $x _ { 0 }$ . 

Supposons à présent que $x _ { 0 }$ est un point d'accumulation de $D = D ^ { \prime } \cap | x _ { 0 } , + \infty [ .$ Dans le cas où l'application $g | _ { D }$ admet pour limite $\ell$ en $x _ { 0 }$ , on note 

$$
\ell = \lim_{\substack{x\to x_{0}\\ x > x_{0}}}g(x)\quad \text{ou}\quad \ell = \lim_{x\to x_{0}^{+}}g(x)
$$

et on dit que $g | _ { D }$ admet $\ell$ pour limite à droite en $x _ { 0 }$ . De la même manière, dans le cas où $x _ { 0 }$ est un point $\mathrm { d } '$ accumulation de $D = D ^ { \prime } \cap ] - \infty , x _ { 0 } [$ et où l'application $g | _ { D }$ admet pour limite $\ell$ en $x _ { 0 }$ , on note 

$$
\ell = \lim_{\substack{x\to x_{0}\\ x <   x_{0}}}g(x)\quad \text{ou}\quad \ell = \lim_{x\to x_{0}^{-}}g(x)
$$

<sub>e</sub>t on dit que $g | _ { D }$ admet R pour limite à gauche en $x _ { 0 }$ . 

On remarquera que si g admet le réel R pour limite à gauche et à droite en xo et si $g ( x _ { 0 } ) = \ell$ alors g admet pour limite R en $x _ { 0 }$ . On peut exprimer à l'aide d 'assertions quantifiées les notions de limite à gauche et de limite à droite. 

DÉFINITION 13.3 (Limite à gauche et limite à droite)
Soient D un sous-ensemble de R et $x_{0}$ un point adhérent à D.
✗ On dit que l'application f de D dans R admet pour limite à droite le réel ℓ en $x_{0}$ si $\forall \varepsilon \in R_{+}^{*} \quad \exists \eta \in R_{+}^{*} \quad \forall x \in D \quad (0 < x - x_{0} \leqslant \eta \implies |f(x) - \ell| \leqslant \varepsilon).$ ✗ On dit que l'application f de D dans R admet pour limite à gauche le réel ℓ' en $x_{0}$ si $\forall \varepsilon \in R_{+}^{*} \quad \exists \eta \in R_{+}^{*} \quad \forall x \in D \quad (0 < x_{0} - x \leqslant \eta \implies |f(x) - \ell'| \leqslant \varepsilon).$ 

## Exemples

1. L'application $\begin{array} { r } { f : x \in \big \vert - 1 , 0 [ \cup ] 0 , 1 \big [ \mapsto x \cos ( \frac { 1 } { x } ) } \end{array}$ admet 0 pour limite à droite en O. En efet , pour tout réel x non nul on a $| f ( x ) | \leqslant x$ . On en déduit que que que soit $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe un réel $\eta \in \mathbb { R } _ { + } ^ { \ast }$ (il sufit de prendre $\eta = \varepsilon )$ tel que $| f ( x ) | \leqslant \varepsilon$ pour tout $x \in \left] 0 , \eta \right]$ . On vérifie de même que l'application f admet 0 pour limite à gauche en O. 

```txt
> f:=x->x*cos(1/x):
> limit(f(x), x=0, right);
0
> plot(f(x), x=-1..1); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/0611430b2a86bed53ea6db91dd08ba58e59fa23468ae0f4d133b5521a579c710.jpg)


2. L'application $g : x \in ] - \pi , 0 [ \cup ] 0 , \pi [ \mapsto \frac { 1 } { x } |$ sin $x |$ admet 1 pour limite à droite en <sup>0</sup> et - 1 pour limite à gauche. Cet exemple sera détaillé par la suite. 

```matlab
> g:=x->abs(sin(x))/x:
> limit(g(x), x=0, left);
-1
> limit(g(x), x=0, right);
1
> plot(g(x), x=-Pi..Pi, discont=true); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/0e713651843f4f1b8bfbe85e5ab2a8fdf32efab4ff2ab36be2b45af86c60b71e.jpg)


Remarque Soient $f$ une application de D dans $\mathbb { R } , D ^ { \prime }$ un sous-ensemble de JR; tel que $f ( D ) \subset D ^ { \prime }$ et g une application de $D ^ { \prime }$ dans R La proposition 1 3 . 1 4 

indique que pour $\boldsymbol { x } _ { 0 } \in D$ 

$$
\text { si } \quad \lim _ {x \to x _ {0}} f (x) = y _ {0}, \quad \text { et } \quad \lim _ {y \to y _ {0}} g (y) = \ell \quad \text { alors } \quad \lim _ {x \to x _ {0}} g (f (x)) = \ell .
$$

On a donc 

$$
\lim _ {x \to x _ {0}} g (f (x)) = \lim _ {y \to f (x _ {0})} g (y).
$$

On dit parfois que l'on efectue le « changement de variable $\ast \boldsymbol { y } = f ( \boldsymbol { x } )$ dans la limite. En particulier, 

$$
\lim _ {x \to 0} g (y _ {0} + x) = \lim _ {y \to y _ {0}} g (y).
$$

## Exemples

1 . Considérons les applications $f : x \in \mathbb { R } ^ { * } \mapsto \sin ( x ) / x$ et $g : y \in \mathbb { R } \mapsto y ^ { 2 }$ de sorte que $g \circ f : x \in \mathbb { R } ^ { * } \mapsto \left( \sin ( x ) / x \right) ^ { 2 }$ . On a $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } f ( x ) = 1 } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { y \to 1 } g ( y ) = 1 } \end{array}$ et on en déduit que 

$$
\lim _ {x \to 0} g (f (x)) = \lim _ {x \to 0} \left(\frac {\sin (x)}{x}\right) ^ {2} = \lim _ {y \to 1} g (y) = 1.
$$

2 . Considérons les applications $f : x \in \mathbb { R } ^ { * } \mapsto { \frac { 1 } { 2 } } x \in \mathbb { R } ^ { * }$ et $g : y \in \mathbb { R } ^ { * } \mapsto \sin ( y ) / y$ de sorte que $g \circ f : x \in \mathbb { R } \mapsto { \frac { 2 } { x } }$ sin $\left( { \frac { x } { 2 } } \right)$ . On a $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = 0 } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { y \to 0 } g ( y ) = 1 } \end{array}$ et on en déduit que 

$$
\lim _ {x \to 0} g (f (x)) = \lim _ {x \to 0} \frac {2}{x} \sin \left(\frac {x}{2}\right) = \lim _ {y \to 0} g (y) = 1.
$$

EXERCICE 8 Déterminer la limite en 0 de la fonction $f : x \mapsto x \operatorname { E } ( 1 / x )$ où E désigne la fonction partie entière. 

## 13.2.4 Limites usuelles

X lndiquons quelques limites usuelles (d'autres seront données ultérieurement) . 

<table><tr><td><eq>\lim_{x\to 0}\frac{\sin(x)}{x}=1,\quad\quad\quad\lim_{x\to 0}\frac{1-\cos(x)}{x^{2}}=\frac{1}{2},\quad\quad\quad\lim_{x\to 0}\frac{\tan(x)}{x}=1.</eq></td></tr></table>

On a déjà déterminé précédemment la valeur de la première et la troisième limite. Pour obtenir la seconde limite, on part de la relation 

$$
\cos (x) = \cos \left(2 \frac {1}{2} x\right) = 1 - 2 \sin^ {2} \left(\frac {1}{2} x\right)
$$

qui permet d'écrire 

$$
{\frac {1 - \cos (x)}{x ^ {2}}} = {\frac {2 \sin^ {2} ({\frac {1}{2}} x)}{x ^ {2}}} = {\frac {1}{2}} \left({\frac {\sin ({\frac {1}{2}} x)}{{\frac {1}{2}} x}}\right) ^ {2}.
$$

En utilisant la proposition 1 3 . 1 4 e t la première des limites usuelles rappelées ( 34 ) on obtient 

$$
\lim _ {x \to 0} \frac {1 - \cos (x)}{x ^ {2}} = \frac {1}{2} \lim _ {x \to 0} \left(\frac {\sin (\frac {1}{2} x)}{\frac {1}{2} x}\right) ^ {2} = \frac {1}{2} \lim _ {t \to 0} \left(\frac {\sin (t)}{t}\right) ^ {2} = \frac {1}{2}.
$$

X La limite d'une fonction rationnelle<sup><35J</sup> (quotient de deux fonctions polynomiales) en +o et -o est la même que celle du quotient des monômes de plus haut degré du numérateur et du dénominateur. Autrement dit, 

1 . si le degré du numérateur est inférieur au degré du dénominateur, la limite de la fonction rationnelle est 0 ; 

2. si le degré du numérateur est égal au degré du dénominateur, la limite de la fonction rationnelle est égale au quotient des coeficients des monômes de plus haut degré du numérateur et du dénominateur ; 

si le degré du numérateur est supérieur au degré du dénominateur, la limite de la fonction rationnelle est ±o selon le signe du numérateur et du dénominateur au voisinage de +o (resp. - o) . 

Exemple O n obtient immédiatement , en appliquant les règles précédentes , les valeurs des limites suivantes : 

$$
\lim _ {x \to + \infty} \frac {x ^ {2} + 4 x ^ {3}}{x ^ {2} + 3 x ^ {4}} = 0, \quad \lim _ {x \to + \infty} \frac {1 + x ^ {3}}{x - 3 x ^ {3}} = - \frac {1}{3}, \quad \lim _ {x \to + \infty} \frac {x ^ {2} + 4 x ^ {4}}{x + 3 x ^ {3}} = + \infty .
$$

X La limite d'une fonction rationnelle en 0 est la même que celle du quotient des monômes de plus bas degré du numérateur et du dénominateur. Autrement dit , 

1 . si la valuation du polynôme au numérateur est supérieure à la valuation du polynôme au dénominateur, la limite de la fonction rationnelle est 0 ; 

2. si la valuation du polynôme au numérateur est égale à la valuation du polynôme au dénominateur, la limite de la fonction rationnelle est égale au quotient des coeficients des monômes de plus bas degré du numérateur et du dénominateur ; 

si la valuation du polynôme au numérateur est inférieure à la valuation du polynôme au dénominateur, la fonction rationnelle n'a pas de limite (finie) en O. 

Exemple On obtient immédiatement, en appliquant les règles précédentes, les valeurs des limites suivantes : 

$$
\lim _ {x \to 0} {\frac {x ^ {2} + 4 x ^ {3}}{x + x ^ {2} + x ^ {4}}} = 0, \quad \lim _ {x \to 0} {\frac {x ^ {2} + 4 x ^ {3}}{2 x ^ {2} + x ^ {4}}} = {\frac {1}{2}}, \quad \lim _ {x \to 0} {\frac {1 + x ^ {2} + 4 x ^ {3}}{- 3 + 2 x ^ {2} + x ^ {4}}} = - {\frac {1}{3}}.
$$

X On donne par ailleurs les limites suivantes concernant les fonctions logarithme et exponentielle. Ces résultats sont démontrés au chap . 14, voir la proposi tion 14.4, page 665 et la proposition 14.7, page 669. 

$$
\lim _ {x \to + \infty} \frac {\ln (x)}{x} = 0;
$$

$$
\lim _ {x \to 0 ^ {+}} x \ln (x) = 0;
$$

$$
\lim _ {x \to 0} \frac {\ln (1 + x)}{x} = 1.
$$

$$
\lim _ {x \to + \infty} \frac {\mathrm{e} ^ {x}}{x} = + \infty ;
$$

$$
\lim _ {x \to - \infty} x \mathrm{e} ^ {x} = 0;
$$

$$
\lim _ {x \to 0} \frac {\mathrm{e} ^ {x} - 1}{x} = 1.
$$

EXERCICE 9 <sup>É</sup>tudier la limite éventuelle des. fonctions suivantes aux extrémités de leur ensemble de définition : 

$$
1 - f: x \mapsto \frac {\sqrt {x ^ {2} - 1} + x}{x}
$$

$$
2 - f: x \mapsto \sqrt {x - 1} - \sqrt {x + 2}
$$

$$
3 - f: x \mapsto \frac {x \cos^ {2} (x)}{\sin (x)}
$$

$$
4 - f: x \mapsto \frac {\sqrt {x ^ {2} - 1 0 x + 2 5}}{x - 5}
$$

$$
5 - f: x \mapsto \frac {\sin (x)}{x ^ {2} - x}
$$

$$
6 - f: x \mapsto \sqrt {x ^ {2} - 1} - x
$$

$$
7 - f: x \mapsto x ^ {2} \sin (1 / x)
$$

$$
8 - f: x \mapsto \sin (x) \ln (x)
$$

## 13.3 <sub>Continuité</sub>

## 13.3.1 <sub>Définitions</sub> <sub>et</sub> <sub>premières</sub> <sub>propriétés</sub>

$$
x _ {0} \in I
$$

X On dit que f est continue e n x o si f admet pour limite f (x0 ) e n x0 , autrement dit si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \quad \big (| x - x _ {0} | \leqslant \eta_ {\varepsilon} \Longrightarrow | f (x) - f (x _ {0}) | \leqslant \varepsilon \big).
$$

X On dit que xo est un point de discontinuité pour f si f n'est pas continue .(36) ' . ,<sub>en</sub> <sub>xo ,</sub> <sub>c'est-a- dire</sub> <sub>si</sub> 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in I \quad \big (| x - x _ {0} | \leqslant \eta \quad e t \quad | f (x) - f (x _ {0}) | > \varepsilon \big).
$$

X On dit que f est continue sur l'intervalle si f est continue en xo pour tout $x _ { 0 } \in I$ On note $\mathcal { C } ( I )$ ou ${ \mathcal { C } } ^ { 0 } ( I )$ l'ensemble des applications de dans continues sur 

Pour une illustration graphique de la définition de la continuité, on pourra se reporter à la figure 1, page 598. 

## Exemples

Montrons que l'application $f : x \in \mathbb { R } \mapsto x ^ { 2 }$ est continue sur $\mathbb { R } , { \mathrm { c } } ^ { \mathrm { { ' } e s t - a - } }$ dire montrons que pour tout $x _ { 0 } \in \mathbb { R } , f$ est continue en $_ { x _ { 0 } }$ . Commençons par remarquer que pour $x _ { 0 } \in \mathbb { R }$ et $\eta \in \mathbb { R } _ { + } ^ { * }$ , on a pour tout $x \in [ x _ { 0 } - \eta , x _ { 0 } + \eta ]$ 

$$
| f (x) - f (x _ {0}) | = | x ^ {2} - x _ {0} ^ {2} | = | x - x _ {0} | | x + x _ {0} | \leqslant \eta | x + x _ {0} | \leqslant \eta (2 | x _ {0} | + \eta).
$$

Soient $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ et $\eta ~ \in ~ \mathbb { R } _ { + } ^ { * }$ tel que $\eta ( 2 | x _ { 0 } | + \eta ) ~ \leqslant ~ \varepsilon ~ \mathrm { c } ^ { \prime } \mathrm { e s t - \mathsf { \vec { a } } - \mathrm { d i r e } }$ tel que $\eta \leqslant \sqrt { x _ { 0 } ^ { 2 } + \varepsilon } - \left| x _ { 0 } \right|$ · On a 

$$
\forall x \in \mathbb {R} \quad (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon),
$$

ce qui d'après la définition 13.4 permet d'afirmer que f est continue en $x _ { 0 }$ 

2. Montrons que l'application signe définie par $S ( x ) = - 1$ si $x < 0 , S ( 0 ) = 0$ et $S ( x ) = 1 { \mathrm { ~ s i ~ } } x > 0$ n'est pas continue en $x _ { 0 } = 0 .$ . Pour tout $x \in \mathbb { R } ^ { * }$ , on $\mathrm { ~ a ~ } | f ( x ) - f ( 0 ) | = 1$ , voir la figure 5 . Ainsi, en considérant $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } } \end{array}$ ' pour tout $\eta \in \mathbb { R } _ { + } ^ { \ast }$ , il existe $x \in \mathbb { R }$ (le réel $\begin{array} { r } { x = \frac { 1 } { 2 } \eta } \end{array}$ convient) tel que 

$$
| x | \leqslant \eta \quad \text { et } \quad | f (x) - f (0) | = 1 > \varepsilon .
$$

La définition 13.4 permet de conclure que S n 'est pas continue en O. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/db5b6534aa1b4ddddcf814b3b197410c2ffc72d0de9abc8fcc9f20faa54fb134.jpg)



Fig. 5 La fonction signe n'est pas continue en O.


Par contre, cette application est continue sur $\jmath - \infty , 0 [$ (et sur $\textstyle | 0 , + \infty [ )$ puisque pour tout $x _ { 0 } \in ] - \infty , 0 [$ et pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ en considérant le réel $\eta = 1$ , on $\mathbf { a } ^ { ( 3 7 ) }$ 

$$
\forall x \in \mathbb {R} \quad (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | = 0 \leqslant \varepsilon).
$$

Plus généralement, ce raisonnement montre que toute application constante su un intervalle ouvert est continue sur cet intervalle. 

<sub>3.</sub> <sub>La</sub> <sub>fonction</sub> <sub>sinus</sub> <sub>est</sub> <sub>continue</sub> <sub>sur</sub> R <sub>En</sub> <sub>efet</sub> <sub>si</sub> $\scriptstyle x _ { 0 }$ et x sont deux réels , on a 

$$
\sin (x) - \sin (x _ {0}) = 2 \cos \left(\frac {1}{2} (x + x _ {0})\right) \sin \left(\frac {1}{2} (x - x _ {0})\right)
$$

$$
\operatorname{donc} ^ {(3 8)}: | \sin (x) - \sin (x _ {0}) | \leqslant 2 \left| \sin \left(\frac {1}{2} (x - x _ {0})\right) \right| \leqslant | x - x _ {0} |.
$$

Par conséquent, pour tout réel strictement positif $\varepsilon ,$ il existe un réel strictemen<sub>t</sub> positif $\eta$ (il sufit de prendre $\eta = \varepsilon )$ tel que pour tout réel $x ,$ 

$$
| x - x _ {0} | \leqslant \eta \implies | \sin (x) - \sin (x _ {0}) | \leqslant \varepsilon .
$$

## Remarques

1. Un réel $\scriptstyle x _ { 0 }$ est qualifié de point de discontinuité de première espèce de $f ,$ s 'il est point de discontinuité de f et si f admet un réel pour limite à gauche et à droite en $\scriptstyle x _ { 0 }$ . Les autres points de discontinuité sont qualifiés de points de discontinuité de seconde espèce. 

2. Graphiquement le fait que f soit une application continue sur l'intervalle d 'extrémités a et b se traduit par le fait que la représentation graphique de $f$ joint les points de coordonnées $( a , f ( a ) )$ et $( b , f ( b ) )$ sans interruption dans le tracé. 

EXERCICE 10 Montrer, en ayant recours à la définition 13.4, que la fonc <sub>tion</sub> <sub>cosinus</sub> <sub>est</sub> <sub>continue</sub> <sub>sur</sub> R 

## DÉFINITION 13.5 Soit f une application définie sur un intervalle de

$\scriptstyle x _ { 0 }$ <sub>On</sub> <sub>dit</sub> <sub>que</sub> <sub>f</sub> <sub>est</sub> continue <sub>à</sub> gauche <sub>en</sub> $x _ { 0 } ~ \in ~ I$ si $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } ^ { - } } f ( x ) = f ( x _ { 0 } ) } \end{array}$ autrement dit si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \quad (0 <   x _ {0} - x \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon).
$$

$x _ { 0 }$ $x _ { 0 } . \ O n$ <sub>dit</sub> <sub>que</sub> <sub>f</sub> <sub>est</sub> continue <sub>à</sub> droite <sub>en</sub> $x _ { 0 } \in I$ si $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } ^ { + } } f ( x ) = f ( x _ { 0 } ) } \end{array}$ , autrement dit si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \quad (0 <   x - x _ {0} \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon).
$$

## Remarques

Il résulte des propriétés des limites que l'application f est continue droite en $x _ { 0 }$ et est continue gauche en $x _ { 0 }$ si et seulement si f est continue en $x _ { 0 }$ 

2 . La notion de continuité d 'une application sur un intervalle a été introduite dans le cas d 'un intervalle ouvert, voir la définition 1 3 .4 . On dit que f est continue sur l 'intervalle fermé $[ a , b ]$ si $f$ est continue sur l 'intervalle ouvert $| a , b |$ et est continue droite en a et gauche en b. 

## Exemples

$$
f: x \in [ - \pi , \pi ] \mapsto \left\{ \begin{array}{l l} \sin (x) / | x | & \text { si } x \neq 0 \\ 1 & \text { si } x = 0 \end{array} \right.
$$

droite en 0 puisque, voir page 614, 

$$
\lim _ {x \to 0 ^ {+}} \frac {\sin (x)}{| x |} - \lim _ {x \to 0 ^ {+}} \frac {\sin (x)}{x} = 1.
$$

<sub>Elle</sub> <sub>n'est</sub> <sub>pas</sub> <sub>continue</sub> à <sub>gauche</sub> <sub>puisque</sub> $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { - } } \sin ( x ) / | x | = - 1 } \end{array}$ . Par ailleurs, <sub>elle</sub> <sub>est</sub> <sub>continue</sub> à <sub>droite</sub> <sub>en</sub> <sub>et</sub> <sub>elle</sub> <sub>est</sub> <sub>continue</sub> à <sub>gauche</sub> <sub>en</sub> <sub>puisque</sub> 

$$
\lim _ {x \rightarrow - \pi^ {+}} \frac {\sin (x)}{| x |} = 0 = f (- \pi) \quad \text { et } \quad \lim _ {x \rightarrow \pi^ {-}} \frac {\sin (x)}{| x |} = 0 = f (\pi).
$$

L'application $f$ est continue sur $[ - \pi , 0 [$ et sur $[ 0 , \pi ]$ . Illustrons la situation en ayant recours MAPLE. 

$> \ f : = \ x - >$ piecewise (x=0 , 1 , s in (x) /abs (x) ) : 

> plot ( f (x) , x=-Pi . . P i , di scont=true ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/f5b920e130316d4bc5a0fca18012e7ed9d682e12ae316371d3aa38afa44e0682.jpg)


$f : x \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ] \mapsto \left\{ \begin{array} { l l } { { \tan ( x ) } / { x } } \\ { { 1 } } \end{array} \right.$ Si $x \neq 0$ 2. Considérons l'application si $x \in \{ 0 , { \frac { \pi } { 2 } } , - { \frac { \pi } { 2 } } \}$ 

Elle est continue en 0 puisque, voir page 614, $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \tan ( x ) / x = 1 } \end{array}$ . Cette application n'est pas continue gauche en $- \frac { \pi } { 2 }$ car $\begin{array} { r } { \operatorname* { l i m } _ { x \to - \frac { \pi } { 2 } } \tan ( x ) / x = - \infty \neq 1 } \end{array}$ <sub>et</sub> <sub>elle</sub> <sub>n'est</sub> <sub>pas</sub> <sub>continue</sub> à <sub>droite</sub> <sub>en</sub> � car $\begin{array} { l c l } { \operatorname* { l i m } _ { x \to { \frac { \pi } { 2 } } } \tan ( x ) / x } & { = } & { + \infty } & { \neq } & { 1 } \end{array}$ . Comme l'indique la proposition 1 3 . 1 0 , l'application $f { \mathrm { ~ } } \mathrm { n } ^ { \prime } \in \mathrm { t a n t }$ pas bornée au voisinage de $- \frac { \pi } { 2 }$ , ni au voisinage de $\textstyle { \frac { \pi } { 2 } }$ , on ne peut espérer qu'elle ait une limite en ces points. 

Illu<sub>strons</sub> <sub>la</sub> <sub>situation</sub> <sub>en</sub> <sub>ayant</sub> <sub>recours</sub> à <sub>MAPLE.</sub> 

> f : =x- >piecewi se (x=0 , 1 , x=P i/2 , 1 , x=- Pi /2 , 1 , tan (x) /x) : > plot (f (x) , x=-Pi/2 . . P i / 2 , y=O . . 1 0 ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/c6c25eca75e92a2b0d722d83abc99aa69f3f040ed58b4a39915895f84ee0065b.jpg)


Nous allons déduire des résultats établis lors de l 'étude des limites , un certa<sub>in</sub> nombre de propriétés concernant les applications continues. Ainsi, le résult<sub>a</sub> suivant découle de la proposition 1 3 . 1 0 . 

PROPOSITION 13.15 Soient f une application définie sur un intervalle $o u \textmd { - }$ vert I de IR; et $x _ { 0 } \in I$ . Si f est continue en $x _ { 0 }$ alors f est bornée sur $( l ^ { \prime } i n t e r .$ section de I avec} un voisinage de $\scriptstyle x _ { 0 }$ 

## Exemples

1. L'application $f : x \in \mathbb { R } \mapsto { \left\{ \begin{array} { l l } { \sin ( x ) / x } & { { \mathrm { ~ s i ~ } } x \neq 0 } \\ { 1 } & { { \mathrm { ~ s i ~ } } x = 0 } \end{array} \right. }$ est continue en 0 ca<sub>r</sub> $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \sin ( x ) / x = 1 = f ( 0 ) . \mathrm { D } ^ { } } \end{array}$ 'après la proposition 1 3 . 1 5 , elle est donc bornée sur un voisinage de O. Une étude de cette application permettrait d'établi<sub>r</sub> $\mathrm { \ q u ` e l l e }$ est en fait bornée sur R 

2. L'application $x \in ] 0 , + \infty [ \mapsto 1 / x \in \mathbb { R }$ n'est pas continue en 0 car elle n'est pas bornée en 0 (voir page 594) . 

Le résultat énoncé à la proposition 1 3 . 1 5 , comme ceux qui suivront, pourraient également être formulés avec une conclusion inchangée pour une application continue sur un intervalle fermé et borné $[ a , b ]$ en considérant la continuité à droite en a et à gauche en b. 

PROPOSITION 13.16 Soient f une application définie sur un intervalle $o u \textmd { - }$ vert I de et $x _ { 0 } \in I .$ . Si f est continue en $\scriptstyle x _ { 0 }$ et si $f ( x _ { 0 } ) \neq 0$ alors f ne s'annule pas dans un voisinage de $x _ { 0 }$ 

Démonstration L'application f étant continue en xo , d'après la définition 13.4 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon \big).
$$

Prenons $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } | f ( x _ { 0 } ) | } \end{array}$ ; il existe $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que 

$$
\forall x \in I \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \frac {1}{2} | f (x _ {0}) |\right).
$$

Soit $\mathcal { V } = I \cap \left[ x _ { 0 } - \eta , x _ { 0 } + \eta \right]$ ; il s'agit d 'un voisinage de $_ { x _ { 0 } }$ . Pour $x \in \mathcal { V } ,$ en 

$$
\left| f (x _ {0}) \right| - \left| f (x) \right| \leqslant \left| \left| f (x) \right| - \left| f (x _ {0}) \right| \right| \leqslant \left| f (x) - f (x _ {0}) \right| \leqslant \frac {1}{2} \left| f (x _ {0}) \right|.
$$

O n en déduit que pour $x \in \nu$ on a $\begin{array} { r } { | f ( x ) | \geqslant \frac { 1 } { 2 } | f ( x _ { 0 } ) | > 0 , } \end{array}$ autrement dit que f ne s'annule pas sur l'ensemble V qui est un voisinage de $x _ { 0 }$ D 

PROPOSITION 13.17 Soient f une application définie sur un intervalle I de IR; et $x _ { 0 } \in I .$ . L'application f est continue en $x _ { 0 }$ si et seulement si pour toute suite réelle $( u _ { n } ) _ { n }$ d'éléments de I convergeant vers $x _ { 0 }$ , la suite de terme général $f ( u _ { n } )$ converge vers $f ( x _ { 0 } )$ 

Démonstration Ce résultat découle de la proposition 13. 1 1 . 

La proposition 1 3 . 1 7 est peu pratique à utiliser pour montrer qu'une application est continue. Par contre, elle est très utile pour établir qu 'une application n'est pas continue : s 'il existe une suite $( u _ { n } ) _ { n }$ qui converge vers xo sans que la suite de terme général $f ( u _ { n } )$ ne converge vers $f ( x _ { 0 } )$ alors $x _ { 0 }$ est un point de discontinuité de $f .$ 

## Exemples

1. La fonction partie entière E n 'est pas continue en 0 car la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = - 1 / n$ converge vers 0 mais la suite de terme général $\operatorname { E } ( u _ { n } )$ qui est la suite constante égale $\dot { \bf a } - 1$ converge vers - 1 et $\mathrm { E } ( 0 ) = 0 \neq - 1$ 

2 . Soit f l'application de lR dans lR définie par 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} + 1 & \text { si } x \in \mathbb {Q} \\ x & \text { si } x \in \mathbb {R} \setminus \mathbb {Q} \end{array} \right..
$$

L'application f n'est continue en aucun point. Pour le vérifier, raisonnons par l'absurde. 

!'.: <sub>Supposons</sub> <sub>que</sub> <sub>f</sub> <sub>est</sub> <sub>continue</sub> <sub>en</sub> $x _ { 0 } \in \mathbb { Q }$ et considérons une suite $( u _ { n } ) _ { n }$ < • ' l d'éléments de lR \ Ql qui converge vers x0 . D 'après la proposition 13. 17, la suite de terme général $f ( u _ { n } )$ converge vers $f ( x _ { 0 } )$ . Par ailleurs, pour $n \in \mathbb { N } ^ { * }$ on a $f ( u _ { n } ) = u _ { n }$ . La suite de terme général $f ( u _ { n } )$ converge donc aussi vers Xo Par unicité de la limite on doit avoir $f ( x _ { 0 } ) = x _ { 0 }$ . C 'est impossible puisque $f ( x _ { 0 } ) = x _ { 0 } ^ { 2 } + 1 \neq x _ { 0 }$ (l'équation $x ^ { 2 } - x + 1 = 0$ n'a pas de solution réelle) Puisque l'on aboutit à une contradiction, cela signifie que notre hypothèse est erronée ; l'application f n'est donc pas continue en $x _ { 0 } \in \mathbb { Q }$ 

Supposons à présent que f est continue en $x _ { 0 } \in \mathbb { R } \backslash \mathbb { Q }$ et considérons une suite <• 2 l $( u _ { n } ) _ { n }$ d'éléments de Ql qui converge vers xo . D 'après la proposition 1 3 . 1 7 , la suite de terme général $f ( u _ { n } )$ converge vers $f ( x _ { 0 } )$ . Par ailleurs , pour $n \in \mathbb { N } ^ { * }$ on a $f ( u _ { n } ) = u _ { n } ^ { 2 } + 1$ et la suite de terme général $f ( u _ { n } )$ converge donc aussi vers $x _ { 0 } ^ { 2 } + 1$ . Par unicité de la limite d 'une suite, on doit avoir $f ( x _ { 0 } ) = x _ { 0 } ^ { 2 } + 1$ . C 'est impossible puisque $f ( x _ { 0 } ) = x _ { 0 } \neq x _ { 0 } ^ { 2 } + 1$ . On obtient là encore une contradiction. L'application f n'est donc pas continue en $x _ { 0 } \in \mathbb { R } \setminus \mathbb { Q } .$ . Finalement f n'est continue nulle part. Bien entendu, ceci implique qu'il est impossible d'en obtenir une représentation graphique de la façon usuelle. 

Il arrive parfois qu'une fonction f définie sur un ensemble $] a , x _ { 0 } [ \cup ] x _ { 0 }$ , b[ soit continue sur son ensemble de définition et admette une limite en x0 . C'est le cas par exemple de la fonction $x \mapsto \sin ( x ) / x$ qui est continue sur $] - \infty , 0 [$ et sur $\textstyle | 0 , + \infty [$ et qui admet pour limite 1 en O. La représentation graphique d'une telle fonction ne présente pas de « discontinuité visuelle » au point $( 0 , 1 )$ et on envie de la considérer comme la restriction à l'ensemble $\vert a , x _ { 0 } [ \cup ] x _ { 0 } , b [$ d'une fonction continue sur $| a , b [$ . Ces constatations motivent la définition suivante. 

DÉFINITION 13.6 (Prolongement par continuité)
Soient $(a,b)\in\overline{\mathbb{R}}^{2}$ et $x_{0}\in]a,b[$ . Étant donnée une application f continue sur $]a,x_{0}[\cup]x_{0},b[$ et admettant pour limite en $x_{0}$ le réel $\ell$ , l'application $\widetilde{f}$ définie sur $]a,b[$ par $\widetilde{f}(x)=\left\{\begin{array}{ll}f(x)&si x\in]a,x_{0}[\cup]x_{0},b[\\ \ell&si x=x_{0}\end{array}\right.$ est une application continue sur $]a,b[$ appelée prolongement par continuité de l'application f en $x_{0}$ . 

Exemple Le rolongement par continuité en 0 de $f : x \in \mathbb { R } ^ { * } \mapsto \sin ( x ) / x$ est l'application $\widetilde { f }$ définie par 

$$
\widetilde {f} (x) = \left\{ \begin{array}{c l} \sin (x) / x & \text {si} x \in \mathbb {R} ^ {*} \\ 1 & \text {si} x = 0 \end{array} \right.
$$

Remarque Il est fréquent de confondre au niveau des notations l'application f et son prolongement par continuité en notant également f ce dernier. 

## 13.3.2 <sub>Opérations</sub> <sub>algébriques</sub> <sub>sur</sub> <sub>les</sub> <sub>applications</sub> <sub>continues</sub>

PROPOSITION 13.18 Soient λ un réel et f et g deux applications définies sur un intervalle I de R. Si f et g sont continues en $x_0 \in I$ (resp. sur I) alors on a les propriétés suivantes :
1. |f| est continue en $x_0$ (resp. sur I);
2. f + g est continue en $x_0$ (resp. sur I);
3. f × g est continue en $x_0$ (resp. sur I);
4. λ · f est continue en $x_0$ (resp. sur I);
5. si de plus $g(x_0) \neq 0$ (resp. g ne s'annule pas sur I) alors f/g est continue en $x_0$ (resp. sur I). 

## Démonstration Ce résultat découle de la proposition 1 3 . 1 2 .

## Exemples

1 . On a démontré précédemment que l'application $x \in \mathbb { R } \mapsto x ^ { 2 }$ est continue sur R En utilisant la troisième assertion de la proposition 1 3 . 1 8 , on peut montrer par récurrence que pour tout entier supérieur à 2 l 'application $x \in \mathbb { R } \mapsto x ^ { n }$ est continue sur R La troisième et la quatrième assertion de la proposition 1 3 . 1 8 permettent alors d'en déduire que toute fonction polyn<sup>o-</sup> <sub>miale</sub> <sub>est</sub> <sub>continue</sub> <sub>sur</sub> R <sub>Enfin,</sub> <sub>la</sub> <sub>cinquième</sub> <sub>des</sub> <sub>assertions</sub> <sub>permet</sub> <sub>d 'ét</sub>ablir $\mathrm { \ q u ^ { \prime } u n e }$ fonction rationnelle est continue en tout réel qui n 'est pas un pôle de <sup>la</sup> fraction rationnelle. 

2. Nous avons établi que les fonctions sinus et cosinus sont continues sur IR. La fonction cosinus s'annulant pour $\begin{array} { r } { x = ( k + \frac { 1 } { 2 } ) } \end{array}$ 7r avec $k \in \mathbb { Z } ,$ , on déduit de <sub>l</sub>a cinquième assertion de la proposition 1 3 . 1 8 que la fonction tangente est continue sur IR $\backslash \{ ( k + \textstyle { \frac { 1 } { 2 } } ) \pi \mid k \in \mathbb { Z } \}$ 

On a les résultats suivants concernant la composition d'applications continues . Ces résultats découlent de la proposition 1 3 . 1 4 . 

PROPOSITION 13.19 Soient I un intervalle ouvert, f une application de I dans IR, J une partie de IR telle que $f ( I ) \subset J$ et g une application de J dans IR . Soient $x _ { 0 } \in I$ et $y _ { 0 } = f ( x _ { 0 } )$ . Si f est continue e n x o {resp . sur I) et s i g est continue en Yo {resp. sur J) alors $g \circ f$ est continue en xo (resp. sur I) . 

COROLLAIRE 13. 1 Soient f une application définie au voisinage de x0 et g une application définie au voisinage de $y _ { 0 } = f ( x _ { 0 } )$ . Si $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } } f ( x ) = y _ { 0 } } \end{array}$ et si g est continue en Yo alors $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } g ( f ( x ) ) = g ( y _ { 0 } ) } \end{array}$ 

Exemple Puisque $\mathrm { l i m } _ { x \to 0 } \sin ( x ) / x = 1$ et que l a fonction exponentielle est continue en 1 , on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \exp ( \sin ( x ) / x ) = \mathbf { e } } \end{array}$ 

EXERCICE 11 Montrer que l'application 

$$
f: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{c l} x \sin (1 / x) & \text { si } x \in \mathbb {R} ^ {*} \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est continue sur IR. 

## 13.3.3 Continuité intervalle

BOLZANO, Bernhard ( 1 78 1 , Prague - 1848, Prague) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/c0e51dd9efcd5c57ae77317841ea2e652c37b5fe1b0a9be6d18c80e72996c919.jpg)


Après des études de théologie et de mathématiques, Bolzano est ordonné prêtre en 1805 . Professeur de sciences de la religion, il consacre son temps libre à l'étude des mathématiques. Bolzano s'est intéressé à la logique mathématique et à une refonte rigoureuse de la théorie des fonctions d'une variable réelle où il définit clairement les concepts de continuité et de dérivabilité. Bolzano donna avant Weierstrass, par une construction géomé- trique, un exemple de fonction continue en tout point, dérivable en aucun point. Il publia une démonstration du théorème des valeurs intermédiaires en 1817. 

Dans cette section a et b désignent deux réels tels que $a < b$ . On rappelle <sub>qu 'une</sub> application est continue sur l 'intervalle fermé borné [a, b], si elle est con<sub>tinue</sub> en tout point de l 'intervalle ouvert $| a , b |$ et qu'elle est continue à droite en <sub>et</sub> à gauche en b. 

THÉORÈME 13.3 (Théorème des valeurs intermédiaires) Soit f une application continue sur un intervalle [a, b]. Si $f ( a ) \times f ( b ) < 0$ alors il existe $c \in \left| a , b \right|$ tel que $f ( c ) = 0$ 

<sub>Démonstration</sub> t <sub>Supposons</sub> <sub>que</sub> $f ( a ) < 0$ et que $f ( b ) > 0$ . L'ensemble 

$$
F = \{x \in [ a, b ] \mid f (x) \leqslant 0 \}
$$

est une partie non vide $( a \in F )$ e t majorée (par b) d e R I l admet donc <sub>une</sub> borne supérieure c telle que $c \leqslant b .$ . Nous allons montrer que $f ( c ) = 0$ 

t <sub>Puisque</sub> <sub>c</sub> <sub>est</sub> <sub>borne</sub> <sub>supérieure</sub> <sub>de</sub> F, <sub>d'après</sub> <sub>la</sub> <sub>proposition</sub> 3.2 <sub>page</sub> <sub>1</sub>0<sub>1,</sub> 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists x _ {\varepsilon} \in F \quad c - \varepsilon <   x _ {\varepsilon} \leqslant c.
$$

En considérant des réels c de la forme $\varepsilon = 1 / n$ où $n \in \mathbb { N } ^ { * }$ dans l'assertion précédente, on obtient 

$$
\forall n \in \mathbb {N} ^ {*} \quad \exists x _ {n} \in F \quad c - 1 / n <   x _ {n} \leqslant c.
$$

Le théorème d 'encadrement<sup><43J</sup> indique que la suite $( x _ { n } ) _ { n }$ converge vers c. Comme f est continue en $c ,$ d'après la proposition 1 3. 17, la suite de terme général $f ( x _ { n } )$ converge vers $f ( c ) . \mathrm { O r } ,$ , puisque $x _ { n } \in F$ pour tout $n \in \mathbb { N } ^ { * }$ , on a $f ( x _ { n } ) \leqslant 0$ . On en déduit d'après le théorème 13. 1 que $f ( c ) \leqslant 0$ . Cela implique en particulier que $c < b$ car $c \in F$ et b qui est un majorant de $F$ n'appartient pas à F puisque $f ( b ) > 0$ 

Considérons la suite $( y _ { n } ) _ { n }$ de terme général 

$$
y _ {n} = c + \frac {b - c}{n}.
$$

Puisque $c < b$ la suite $( y _ { n } ) _ { n }$ est strictement décroissante et converge vers c. Comme f est continue en c, d'après la proposition 13. 17, la suite de terme général $f ( y _ { n } )$ converge vers $f ( c )$ . Puisque pour tout $n \in \mathbb { N } ^ { * } , y _ { n } \notin F$ on a $f ( y _ { n } ) > 0$ . D 'après le théorème 13. 1, on en déduit que $f ( c ) \geqslant 0$ 

Finalement pour le réel c on a $f ( c ) \geqslant 0$ e t $f ( c ) \leqslant 0$ . Cela implique que $f ( c ) = 0 .$ Le théorème est démontré dans le cas où $f ( a ) < 0$ et $f ( b ) > 0$ 

Dans le cas où $f ( a ) > 0$ e t $f ( b ) < 0$ le résultat se déduit de ce qui précè<sup>de</sup> en appliquant ce qui vient d'être démontré à l'application - f . D 

## Remarques

Le réel $c \in \left| a , b \right|$ pour lequel $f ( c ) = 0 \ \mathrm { n } ^ { \prime }$ 'est pas nécessairement unique 

2. On peut démontrer que si f est une application continue sur un intervalle [<sub>a</sub> , b] telle que $f ( a ) f ( b ) \leqslant 0$ alors il existe $c \in [ a , b ]$ tel que $f ( c ) = 0$ . En efet , si ${ \dot { f } } ( a ) f ( b ) < 0 .$ , d'après le théorème des valeurs intermédiaires , il existe $c \in \left| a , b \right|$ tel que $f ( c ) = 0$ e t s i $f ( a ) f ( b ) = 0$ alors ou bien $f ( a ) = 0$ ou bien $f ( b ) = 0$ donc il existe $c \in [ a , b ]$ tel que $f ( c ) = 0$ 

Exemple Considérons l'application $f : x \in [ 0 , 2 \pi ] \mapsto \sin ( x ) + ( x - 1 ) \cos ( x )$ Cette application est continue car les fonctions sinus et cosinus ainsi que la fonc tion polynomiale $x \mapsto \ x - \ 1$ sont continues sur [O, 2n] . Puisque $f ( 0 ) = - 1 < 0$ et $f ( 2 \pi ) = 2 \pi - 1 > 0 _ { }$ , d'après le théorème des valeurs intermédiaires , il existe (au moins) un réel $c \in ] 0 , 2 \pi$ [ tel que $f ( c ) = 0$ . On peut avoir recours à MAPLE pour illustrer la situation . 

> f : =x - > s in (x) + (x- 1 ) * c o s (x) : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/9dfe344f834e8c15afdd683864bd1698d93c5a4a834b5048382af12d5be170d1.jpg)


Comme on peut l'observer sur la figure, le réel $c \ \mathrm { n ^ { \circ } e s t }$ pas unique. On peut obtenir avec MAPLE des valeurs approchées des 3 réels annulant f sur l 'intervalle $| 0 , 2 \pi |$ 

> fsolve ( f (x) =O , x=0 . . 1 ) ; 

0 . 47973 1 0073 

> fsolve (f (x) =O , x=2 . . 3 ) ; 

2 . 24679 1377 

> fsolve ( f (x) =O , x=4 . . 5 ) ; 

## 4 . 959757475

Le théorème des valeurs intermédiaires admet la généralisation suivante appelée théorème des valeurs intermédiaires généralisé) . 

PROPOSITION 13.20 Soit f une application continue sur l 'intervalle $[ a , b ]$ 

$- \ S i \ f ( a ) < f ( b )$ alors étant donné un élément Î de $[ f ( a ) , f ( b ) ]$ , il existe un réel $c \in [ a , b ]$ tel que $f ( c ) = \gamma$ 

$- \ S i \ f ( a ) > f ( b )$ alors étant donné u n élément Î d e $[ f ( b ) , f ( a ) ]$ , i l existe un réel $c \in [ a , b ]$ tel que $f ( c ) = \gamma .$ 

Démonstration Supposons $f ( a ) < f ( b )$ et considérons un élément / appartenant à $] f ( a ) , f ( b ) [$ . La fonction g définie sur $[ a , b ]$ par $g ( x ) = f ( x ) - \gamma$ est continue sur $[ a , b ]$ et 

$$
g (a) \times g (b) = (\underbrace {f (a) - \gamma} _ {<   0}) (\underbrace {f (b) - \gamma} _ {> 0}) <   0.
$$

D 'après l e théorème des valeurs intermédiaires , i l existe u n réel $c \in \left| a , b \right|$ [ te<sub>l</sub> que $g ( c ) = 0$ . Si $\gamma = f ( a )$ (resp . si $\gamma = f ( b ) )$ alors $g ( a ) = 0$ (resp . $g ( b ) = 0 )$ O n e n déduit que quel que soit $\gamma \in [ f ( a ) , f ( b ) ]$ ] , i l existe u n réel $c \in [ a , b ]$ tel que $g ( c ) = 0 ,$ , autrement dit tel que $f ( c ) = \gamma .$ · Dans le cas où $f ( a ) > f ( b )$ un raisonnement en tout point similaire, où les rôles de $f ( a )$ et $f ( b )$ sont inversés, permet d'établir le résultat . D 

```txt
PROPOSITION 13.21 L'image par une application continue d'un intervalle est un intervalle. 
```

Démonstration Soient I un intervalle et $f$ une application de I dans IR continue. Notons $J = f ( I )$ l 'image de I par f. D 'après la définition 3 . 9 , page 1 16, pour montrer que J est un intervalle, il faut montrer l'assertion suivante : 

$$
\forall (\alpha , \beta , \gamma) \in \mathbb {R} ^ {3} \quad \big ((\alpha \in J \text { et } \beta \in J \text { et } \alpha \leqslant \gamma \leqslant \beta) \implies \gamma \in J \big).
$$

Considérons trois réels $\alpha , \beta$ et $\gamma$ tels que a et $\beta$ appartiennent à J et $\alpha \leqslant \gamma \leqslant \beta$ Si $\alpha = \beta$ alors nécessairement $\gamma = \alpha = \beta$ donc $\gamma$ appartient à J. Supposons à présent que $\alpha < \beta .$ Puisque a et $\beta$ appartiennent à $\begin{array} { r } { J = f ( I ) } \end{array}$ , il existe deux réels a et b dans l 'intervalle I tels que $\alpha = f ( a )$ et $\beta = f ( b )$ . Comme $\alpha = f ( a ) < \beta = f ( b )$ , d'après la proposition 1 3 . 2 0 , pour tout réel $\gamma \in [ \alpha , \beta ]$ , il existe $c \in [ a , b ]$ tel que $\gamma = f ( c )$ . Le réel $\gamma$ est donc l 'image par $f$ d 'un réel c de l 'intervalle $[ a , b ]$ , et donc de l'intervalle I puisque $a \in I$ et $b \in I .$ . On en conclut que $\gamma \in f ( I )$ donc que $\gamma \in J$ D 

Nous admettons le théorème suivant qui indique qu'une application continue sur un intervalle fermé et borné est bornée et atteint ses bornes . 

```txt
THEORÈME 13.4 Soit f une application continue sur l'intervalle fermé borné [a, b]. L'application f est bornée sur [a, b] et atteint ses bornes, i.e.

∃ (x₁, x₂) ∈ [a, b]² tel que f(x₁) = ∏_{x∈[a,b]} f(x) et f(x₂) = ∫_{x∈[a,b]} f(x). 
```

Dans le théorème 13.4, l'hypothèse qui impose à l 'intervalle d'être fermé est indispensable. Par exemple la fonction $x \mapsto 1 / x$ est continue sur J O, 1] mais n 'est pas bornée sur l 'intervalle J O , 1] . De même elle est continue sur $] 1 , 2 [$ [ et bornée sur ] 1 , 2 [ mais n'atteint pas ses bornes sur l 'intervalle ] 1 , 2 [ (sa borne inférieure est atteinte en 2 et sa borne supérieure en 1 ) . 

## Remarques

1 . D'après la proposition 1 3 . 2 1 , l 'image par une application continue d 'un intervalle est un intervalle. De plus , d'après le théorème 1 3 . 4 , l'image par une application continue d'un intervalle fermé et borné est un intervalle qui est fermé et borné. Par contre, l'image d'un intervalle ouvert (borné ou non) par une application continue n'est pas nécessairement un intervalle ouvert . Par exemple, l'image par la fonction sinus de l'intervalle ouvert $] \frac { \pi } { 4 } , \frac { 7 \pi } { 4 } [$ est l 'inter-<sub>v</sub>alle fermé [- 1 , l ] . 

2. L e théorème 13.4 indique que l'image par une application continue d'un intervalle $[ a , b ]$ fermé et borné est un intervalle qui est fermé et borné. En général , cet intervalle n 'est pas $[ f ( a ) , f ( b ) ]$ . Toutefois, si $f$ est une application continue et croissante (resp. décroissante) sur un intervalle $[ a , b ]$ alors on a $f ( [ a , b ] ) = [ f ( a ) , f ( b ) ] \ ( \mathrm { r e s p . } \ f ( [ a , b ] ) = [ f ( b ) , f ( a ) ] )$ 

EXERCICE 12 L 'objet de cet exercice est de démontrer une variante du théorème des valeurs intermédiaires dans le cas d'un intervalle non borné. 1 - Soit f une fonction continue sur IR vérifiant 

$$
\lim _ {x \to - \infty} f (x) = - \infty \quad \text { et } \quad \lim _ {x \to + \infty} f (x) = + \infty .
$$

Montrer qu'il existe un réel c tel que $f ( c ) = 0$ 

2 - En déduire <sup>c44l</sup> qu'un polynôme de degré impair possède nécessairement une racine réelle. 

## 13.3.4 Continuité uniforme

Considérons une application f continue sur un intervalle I. Si l'on se reporte à la définition de la continuité, voir page 616, en choisissant une valeur $x _ { 0 } \in I$ et un réel $\varepsilon$ strictement positif, on peut trouver un réel $\eta$ strictement positif tel que pour tout $x \in ] x _ { 0 } - \eta , x _ { 0 } + \eta [ \cap I$ on ait $| f ( x ) - f ( x _ { 0 } ) | \leqslant \varepsilon$ . Le réel TJ dépend du réel $\varepsilon$ et en général de $x _ { 0 }$ et il varie si l 'on choisit une autre valeur dans I pour $x _ { 0 }$ . Dans certains cas , on peut trouver un réel $\eta$ strictement positif qui reste le même pour toute valeur $x _ { 0 }$ choisie dans l 'intervalle I. On dit alors que l'application $f$ est uniformément continue sur I. 

De manière plus précise, on définit l'uniforme continuité de la manière suivante. 

DÉFINITION 13. 7 Soit f une application définie sur un intervalle I . On dit que f est uniformément continue sur I si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists \eta \in \mathbb {R} _ {+} ^ {*} \forall (x, x _ {0}) \in I ^ {2} \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon \big).
$$

Exemple Montrons que l'application $f : x \in [ 0 , 1 ] \mapsto x ^ { 2 }$ est uniforméme<sub>nt</sub> continue sur [O, l ] . Soient $\eta \in \mathbb { R } _ { + } ^ { \ast }$ et $( x , x _ { 0 } ) \in [ 0 , \overset { \cdot } { 1 } ] ^ { 2 }$ avec $\vert x - x _ { 0 } \vert \leqslant \eta$ · On a 

$$
| f (x) - f (x _ {0}) | = | x ^ {2} - x _ {0} ^ {2} | = (x + x _ {0}) | x - x _ {0} | \leqslant 2 \eta .
$$

On en déduit que pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe $\eta \in \mathbb { R } _ { + } ^ { * }$ (par exemple $\begin{array} { r } { \eta = \frac { 1 } { 2 } \varepsilon ) } \end{array}$ tel que pour tout $\bar { ( x , x _ { 0 } ) } \in [ 0 , 1 ] ^ { 2 }$ avec $| x - x _ { 0 } | \leqslant \eta$ on a $\vert f ( x ) - f ( x _ { 0 } ) \vert \leqslant \varepsilon . \mathrm { D } ^ { 2 }$ 'après la définition 13.7, cela signifie que f est uniformément continue sur [O, 1] . 

La comparaison de la position de l'expression $( \forall x _ { 0 } \in I )$ entre la définition de l 'uniforme continuité (définition 13. 7) et la définition de la continuité (définition 1 3 . 4) aboutit au résultat suivant . 

PROPOSITION 13.22 Soit f une application définie sur l 'intervalle <sup>I.</sup> Si J est uniformément continue sur I alors f est continue sur I . 

Remarque La réciproque est fausse : une application peut être continue sur un intervalle sans être uniformément continue sur cet intervalle. Par exemple l'application $f : x \in \mathbb { R } \mapsto x ^ { 2 }$ est continue sur IR mais n 'est pas uniformément continue sur Pour vérifier que f n'est pas uniformément continue sur JR, ( 4 <sup>)</sup> montrons que 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists (x, y) \in \mathbb {R} ^ {2} \quad \big (| x - y | \leqslant \eta \text {et} | x ^ {2} - y ^ {2} | > \varepsilon \big).
$$

Prenons $\varepsilon = 1$ et pour $\eta \in \mathbb { R } _ { + } ^ { \ast }$ quelconque, déterminons un couple $( x , y ) \in \mathbb { R } ^ { 2 }$ avec $x > 0$ et $y > x$ tel que $| x - y | \leqslant \eta$ et $| x ^ { 2 } - y ^ { 2 } | > 1$ . Le couple $( x , y )$ recherché doit donc vérifier $y - x \leqslant \eta$ et $y ^ { 2 } - \dot { x ^ { 2 } } > 1$ . Pour $y = x + \eta$ on a 

$$
y ^ {2} - x ^ {2} = 2 \eta x + \eta^ {2} > 2 \eta x
$$

donc $y ^ { 2 } - x ^ { 2 } > 1$ si $\begin{array} { r } { x \geqslant \frac { 1 } { 2 \eta } } \end{array}$ . On en conclut que pour tout $\eta \in \mathbb { R } _ { + } ^ { * }$ , le couple $\begin{array} { r } { ( x , y ) = ( \frac { 1 } { 2 \eta } , \eta + \frac { 1 } { 2 \eta } ) } \end{array}$ vérifie $\dot { \left| x - y \right| } \leqslant \eta \mathrm { ~ e t ~ } { \left| x ^ { 2 } - y ^ { 2 } \right| } > 1$ 

De même, on peut vérifier que l'application $x \in ] 0 , 1 [ \mapsto 1 / x$ est continue sur ] O , 1 ] mais n 'est pas uniformément continue sur ] O , 1 ] . 

O n a toutefois l e résultat suivant, que nous admettons, qui indique qu'une application continue sur un intervalle fermé borné est uniformément continue sur cet intervalle. 

THÉORÈME 13.5 (Théorème de Heine <sup><46></sup> ) Une application continue sur un intervalle fermé et borné est uniformémen<sup>t</sup> continue sur cet intervalle. 

Un autre critère pour établir l'uniforme continuité d'une application est associé (47) à <sub>la</sub> notion d'application lipschitzienne 

## DÉFINITION 13.8 (Application lipschitzienne)

Soit f une application définie sur un intervalle l. On dit que f est lipschitzienne de rapport K sur l si 

$$
\exists K \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, y) \in I ^ {2} \quad | f (x) - f (y) | \leqslant K | x - y |.
$$

On dit que $f$ est contractante sur $I$ si $f$ est lipschitzienne de rapport $K$ sur $I$ avec $K \in ]0,1[$ . 

Exemple Montrons que la fonction sinus est lipschitzienne sur R Pour tout $( x , y ) \in \mathbb { R } ^ { 2 }$ , on a 8 

$$
\sin (x) - \sin (y) = 2 \cos \left(\frac {1}{2} (x + y)\right) \sin \left(\frac {1}{2} (x - y)\right).
$$

Compte tenu du fait que la fonction cosinus est bornée par 1 et que pour tout reel t, on $\mathrm { ~ a ~ } ^ { ( 4 9 ) } \ | \sin ( t ) | \leqslant | t |$ , on obtient 

$$
| \sin (x) - \sin (y) | \leqslant 2 \left| \sin \left(\frac {1}{2} (x - y)\right) \right| \leqslant | x - y |.
$$

La fonction sinus est donc lipschitzienne sur lR de constante de Lipschitz $K = 1$ On montrerait de même que l a fonction cosinus est lipschitzienne sur R 

PROPOSITION 13.23 Si f est une application lipschitzienne sur un intervalle l donné alors elle est uniformément continue sur l (et en particulier, elle est continue sur l) . 

Démonstration Supposons que f est lipschitzienne sur l'intervalle l, i.e. supposons que 

$$
\exists K \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, y) \in I ^ {2} \quad | f (x) - f (y) | \leqslant K | x - y |.
$$

Montrons que f est uniformément continue sur J, i. e. montrons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, x _ {0}) \in I ^ {2} \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon \big).
$$

Soient $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ et $( x , x _ { 0 } ) \in I ^ { 2 }$ on a 

$$
| f (x) - f (x _ {0}) | \leqslant L | x - x _ {0} |.
$$

O n en déduit que si $| x - x _ { 0 } | \leqslant \varepsilon / L$ alors $| f ( x ) - f ( x _ { 0 } ) | \leqslant \varepsilon$ . Ainsi , pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * } ,$ , il existe $\eta \in \mathbb { R } _ { + } ^ { * } \ ( \eta = \varepsilon / L$ convient) tel que pour tout $( x , x _ { 0 } ) \in I ^ { 2 }$ avec $| x - x _ { 0 } | \leqslant \eta$ on $\mathrm { ~ a ~ } | f ( x ) - f ( x _ { 0 } ) | \leqslant \varepsilon . \mathrm { ~ D ^ { \prime } ~ }$ 'après la définition 13.7, on en concl<sub>ut</sub> que f est uniformément continue sur l. O 

## 13.4 É<sub>tude</sub> <sub>des</sub> <sub>suites</sub> <sub>récurrentes</sub>

<sub>DÉFINITION</sub> <sub>13.9</sub> <sub>Soit</sub> f <sub>une</sub> <sub>application</sub> <sub>définie</sub> <sub>sur</sub> <sub>un</sub> <sub>ensemble</sub> D. On appelle point fixe de f tout réel $\zeta \in D$ tel que $f ( \zeta ) = \zeta$ 

## Remarques

1 . Un point fixe de f est donc une solution de l'équation $f ( x ) = x$ . C 'est aussi un zéro de la fonction $g : x \mapsto f ( x ) - x$ 

2 . S i $f ( D ) \cap D = \emptyset$ alors f ne peut pas avoir de point fixe dans D. 

3 . Géométriquement les points fixes d e f sont les abscisses des points d'inter section de la représentation graphique de f et de la première bissectrice (droite d'équation $y = x )$ 

## Exemples

1 . Le réel 0 est un point fixe de la fonction sinus car sin $( 0 ) = 0$ 

2 . Comme la fonction cosinus a pour image l'intervalle $[ - 1 , 1 ]$ , si elle admet des points fixes, ceux-ci appartiennent nécessairement à l 'intervalle [- 1 , l ] . Considérons l'application $g : x \in [ - 1 , 1 ] \mapsto \cos ( x ) - x .$ . Cette application est continue et strictement décroissante sur [ - 1 , l ] . Elle est strictement positive sur [ - 1 , ü] car $f ( 0 ) = 1$ ; elle n'admet donc aucun zéro sur [- 1 , O] . Comme $f ( 0 ) = \mathrm { 1 } > 0$ et $f ( 1 ) = \cos ( 1 ) - 1 < 0$ , le théorème des valeurs intermédiaires indique qu'i existe au moins un réel $c \in ] 0 , 1 [$ [ tel que $g ( c ) = 0$ . Le fait que g soit strictement décroissante sur [O, 1 ] assure l'unicité de ce réel On en conclut que la fonction g admet un unique zéro, ce qui signifie que la fonction cosinus admet un unique point fixe c et que celui-ci appartient à l 'intervalle J O , 1 [. Illustrons la situation avec MAPLE Illustrons la situation avec MAPLE. 

```txt
> solve(cos(x)=x);
RootOf(_Z - cos(_Z))
> fsolve(cos(x)=x);
0.7390851332
> plot([cos(x),x],x=-1..1); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/9044554e8ed4ea8798aa47d145e67bbf7b6e42e049a035469fb06c151eba2871.jpg)


EXERCICE 13 L'objet de cet exercice est l'étude des conditions d'existence d'un point fixe pour une application $f$ définie sur un intervalle fermé borné $[ a , b ]$ à valeurs dans $[ a , b ]$ (i.e. telle que $f ( [ a , b ] ) \subset [ a , b ] )$ 

1 - On suppose que $f$ est continue sur $[ a , b ]$ et on considère l'application $g : x \in [ a , b ] \mapsto f ( x ) - x$ Montrer que $g ( a ) \geqslant 0$ et que $g ( b ) \leqslant 0$ . En déduire que l'application $f$ admet un point fixe dans $[ a , b ]$ 

2 - On suppose que $f$ est croissante sur [a , b] et on considère l'ensemble $\Omega = \{ x \in [ a , b ] \mid f ( x ) \geqslant x \}$ 

) Montrer que admet une borne supérieure $M \in [ a , b ]$ 

b) Montrer que $M \in \Omega$ . (On pourra utiliser un raisonnement par l'absurde. ) 

c) En déduire que $f$ admet pour point fixe M. 

3 - Une application de $[ a , b ]$ dans $[ a , b ]$ décroissante admet-elle nécessairement un point fixe $\mathord { ? }$ 

Soit $f$ une application définie sur un intervalle I telle que $f ( I ) \subset I .$ . On peut définir une suite $( u _ { n } ) _ { n }$ par la donnée conjointe : 

L de son terme initial $u _ { 0 } = \alpha$ où a est un élément de $I$ ; 

2. d'une relation de récurrence de la forme $\forall n \in \mathbb { N } u _ { n + 1 } = f ( u _ { n } )$ 

On dit alors que la suite $( u _ { n } ) _ { n }$ est définie par récurrence. Un certain nombre de propriétés de la suite $( u _ { n } ) _ { n }$ que nous allons détailler, découlent des propriétés de l'application $f .$ 

PROPOSITION 13.24 Si la suite $( u _ { n } ) _ { n }$ définie par la relation de récurrence $u _ { n + 1 } = f ( u _ { n } )$ converge vers le réel f et si f est continue en f alors f est un point fixe de $f$ 

Démonstration Supposons que la suite $( u _ { n } ) _ { n }$ converge vers le réel f alors la suite $( v _ { n } ) _ { n }$ de terme général $\textstyle v _ { n } = u _ { n + 1 }$ converge elle aussi vers R. D 'après la proposition 1 3 . 1 7 , puisque la fonction j est continue en $\ell ,$ la suite $( w _ { n } ) _ { n }$ de terme général $\textstyle w _ { n } \ = \ f ( u _ { n } )$ converge vers $f ( \ell ) , \mathrm { O r } ,$ , les suites $( v _ { n } ) _ { n }$ et $( w _ { n } ) _ { n }$ <sup>s</sup>ont égales puisque pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } = f ( u _ { n } )$ · Comme il y a unicité de la limite d'une suite, on en déduit que $f ( \ell ) = \ell ,$ , autrement dit que .e <sub>est</sub> <sub>un</sub> point fixe de $f .$ O 

PROPOSITION 13.25 Soit f une application définie sur un intervalle <sub>telle</sub> que $f ( I ) \subset I$ et soit $( u _ { n } ) _ { n }$ la suite définie par 

$$
\left\{ \begin{array}{l l} u _ {0} = \alpha & (o \dot {u} \alpha \in I) \\ u _ {n + 1} = f (u _ {n}) & p o u r t o u t n \in \mathbb {N} \end{array} \right.
$$

)< Si l 'application f est croissante sur alors la suite $( u _ { n } ) _ { n }$ est monotone Plus précisément, elle est croissante si $f ( \alpha ) \geqslant \alpha$ et décroissante si $f ( \alpha ) \leqslant \alpha$ )< Si l 'application f est décroissante sur alors l a sous-suite $( u _ { 2 n } ) _ { n \in \mathbb { N } }$ des termes d 'indices pairs et la sous-suite $( u _ { 2 n + 1 } ) _ { n \in \mathbb { N } }$ des termes d 'indices impairs extraites de $( u _ { n } ) _ { n }$ sont monotones de sens de variation opposés. 

Démonstration ['. Supposons que f est croissante sur avec $f ( \alpha ) \geqslant \alpha$ et montrons que la suite $( u _ { n } ) _ { n }$ est croissante, c'est-à-dire montrons que pour tout $n \in \mathbb { N }$ la quantité $u _ { n + 1 } - u _ { n } = f ( u _ { n } ) - u _ { n }$ est positive. Utilisons un raisonnement par récurrence. Pour $n = 0 ,$ , la propriété est vraie puisque $u _ { 1 } - u _ { 0 } = f ( \alpha ) - \alpha$ et que par hypothèse $f ( \alpha ) \geqslant \alpha$ Supposons que pour $k \in \mathbb N$ donné on ait $f ( u _ { k } ) \geqslant u _ { k }$ et montrons que aussi $f ( u _ { k + 1 } ) \geqslant u _ { k + 1 }$ · On a 

$$
f (u _ {k + 1}) - u _ {k + 1} = f (f (u _ {k})) - f (u _ {k}).
$$

Par hypothèse f est croissante et $f ( u _ { k } ) \geqslant u _ { k }$ ce qui implique que $f ( f ( u _ { k } ) ) \geqslant f ( u _ { k } )$ , c'est-à-dire que $f ( u _ { k + 1 } ) \geqslant u _ { k + 1 }$ · La propriété est donc héré- ditaire ce qui conclut notre raisonnement par récurrence. Sur le même principe, on montre que si $f ( \alpha ) \leqslant \alpha$ alors la suite $( u _ { n } ) _ { n }$ est décroissante. 

['. Désignons par $( v _ { n } ) _ { n }$ la sous-suite $( u _ { 2 n } ) _ { n \in \mathbb { N } }$ des termes d'indices pairs extraite de la suite $( u _ { n } ) _ { n }$ · On a $v _ { 0 } = \alpha$ et pour tout $n \in \mathbb { N }$ 

$$
v _ {n + 1} = u _ {2 n + 2} = f (u _ {2 n + 1}) = f (f (u _ {2 n})) = f (f (v _ {n})).
$$

Notons g la fonction $f \circ f$ . D ' après la proposition 1 3 . 5 , puisque $f$ est décroissante l'application $g$ est croissante. En utilisant la première partie de la proposition, on en déduit que la suite $( v _ { n } ) _ { n }$ est monotone et que son sens de monotonie dépend du signe de $g ( v _ { 0 } ) - v _ { 0 }$ 

Désignons par $( w _ { n } ) _ { n }$ la sous-suite $( u _ { 2 n + 1 } ) _ { n \in \mathbb { N } }$ des termes d 'indices impairs extraite de la suite $( u _ { n } ) _ { n }$ · On a $w _ { 0 } = f ( \alpha )$ et pour tout $n \in \mathbb { N }$ • 

$$
w _ {n + 1} = u _ {2 n + 3} = f (u _ {2 n + 2}) = f (f (u _ {2 n + 1})) = f (f (w _ {n})) = g (w _ {n}).
$$

En utilisant la première partie de la proposition , on en déduit que la suite $( w _ { n } ) _ { n }$ est monotone et que son sens de variation dépend du signe de $g ( w _ { 0 } ) - w _ { 0 }$ 

Si on suppose que $g ( \alpha ) \geqslant \alpha$ alors d'après la première partie de la proposition<sup>,</sup> on peut en déduire que la suite $( v _ { n } ) _ { n }$ est croissante. La condition $g ( \alpha ) \geqslant \alpha$ implique aussi , puisque f est décroissante, que $f ( g ( \alpha ) ) \leqslant f ( \alpha )$ ou de manière équivalente, puisque $g = f \circ f ,$ , que 

$$
g (f (\alpha)) = f (f (f (\alpha))) \leqslant f (\alpha).
$$

On a donc $g ( w _ { 0 } ) \leqslant w _ { 0 }$ , ce qui implique, d'après la première partie de la proposition , que la suite $( w _ { n } ) _ { n }$ est décroissante. On en conclut que si $g ( \alpha ) \leqslant$ a alors la suite $( v _ { n } ) _ { n }$ est croissante et la suite $( w _ { n } ) _ { n }$ est décroissante. 

On démontrerait sur le même principe que si $g ( \alpha ) \leqslant \alpha$ alors la suite $( v _ { n } ) _ { n }$ est décroissante et la suite $( w _ { n } ) _ { n }$ est croissante. Finalement , on a établi que les deux suites $( v _ { n } ) _ { n }$ et $( w _ { n } ) _ { n }$ sont monotones , de sens de variation opposé. D 

THÉORÈME 13.6 (Théorème du point fixe de Cauchy)
Soient I un intervalle fermé et f une application de I dans R, contractante $^{(50)}$ sur I et telle que $f(I) \subset I$ .
✗ L'application f admet un unique point fixe $\zeta \in I$ .
✗ De plus, pour tout réel $\alpha \in I$ , la suite réelle $(u_n)_n$ définie par $\left\{\begin{array}{l}u_0 = \alpha \\ u_{n+1} = f(u_n)\end{array}\right.$ pour tout $n \in N$ converge vers $\zeta$ . 

Démonstration Montrons tout d'abord que $f$ ne peut pas admettre deux points fixes $\zeta$ et T/ distincts. Puisque $f$ est une application contractante <sup>5 ></sup> sur ( 0 $I ,$ il existe un réel $k \in [ 0 , 1 [$ tel que 

$$
\forall (x, y) \in I ^ {2} \quad | f (x) - f (y) | \leqslant k | x - y |.
$$

On a alors, 

$$
| \zeta - \eta | = | f (\zeta) - f (\eta) | \leqslant k | \zeta - \eta |
$$

<sup>et</sup> <sup>par</sup> <sup>conséquent</sup> : $\left( k - 1 \right) \left| \zeta - \eta \right| \geqslant 0$ . Puisque $k \in [ 0 , 1 [ ,$ , o n a $k - 1 \leqslant 0$ c e qui impose que $| \zeta - \eta | = 0 ,$ c'est-à-dire que $\eta = \zeta$ 

Considérons la suite réelle $( u _ { n } ) _ { n }$ définie par 

$$
\left\{ \begin{array}{l l} u _ {0} = \alpha , \\ u _ {n + 1} = f (u _ {n}) & \text { pour   tout } n \in \mathbb {N}. \end{array} \right.
$$

Remarquons que puisque $u _ { 0 } \in I$ et que $f ( I ) \subset I ,$ on a $u _ { n } \in I$ pour tout $n \in \mathbb { N }$ Montrons, en ayant recours à un raisonnement par récurrence, que 

$$
\forall i \in \mathbb {N} \quad | u _ {i + 1} - u _ {i} | \leqslant k ^ {i} | u _ {1} - u _ {0} |.
$$

On a $\vert u _ { 1 } - u _ { 0 } \vert \leqslant k ^ { 0 } \vert u _ { 1 } - u _ { 0 } \vert$ car $k ^ { 0 } = 1$ ce qui initialise la récurrence. Sup posons la relation vraie pour un entier i donné ; en utilisant le fait que $f$ est contractante de rapport k, on obtient 

$$
| u _ {i + 2} - u _ {i + 1} | = | f (u _ {i + 1}) - f (u _ {i}) | \leqslant k | u _ {i + 1} - u _ {i} | \leqslant k ^ {i + 1} | u _ {1} - u _ {0} |,
$$

ce qui prouve l'hérédité de la propriété et achève le raisonnement par récurrenc<sub>e</sub> Ces résultats préliminaires établis, montrons que la suite $( u _ { n } ) _ { n }$ converge en naturels tels que $m \geqslant n .$ 

$$
\begin{array}{l} | u _ {m} - u _ {n} | = \left| \sum_ {i = n} ^ {m - 1} u _ {i + 1} - u _ {i} \right| \leqslant \sum_ {i = n} ^ {m - 1} | u _ {i + 1} - u _ {i} | \\ \leqslant \sum_ {i = n} ^ {m - 1} k ^ {i} | u _ {1} - u _ {0} | = | u _ {1} - u _ {0} | k ^ {n} \sum_ {j = 0} ^ {m - n - 1} k ^ {j} \\ = | u _ {1} - u _ {0} | k ^ {n} \frac {1 - k ^ {m - n}}{1 - k} \leqslant \frac {k ^ {n}}{1 - k} | u _ {1} - u _ {0} |. \end{array}
$$

Puisque $k \in [ 0 , 1 [ ,$ , l a suite de terme général $\begin{array} { r } { v _ { n } = \frac { k ^ { n } } { 1 - k } \left| u _ { 1 } - u _ { 0 } \right| } \end{array}$ est une suite à termes positifs qui converge vers O . On a don 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | v _ {n} | \leqslant \varepsilon).
$$

Compte tenu du fait que pour tout $( m , n ) \in \mathbb { N } ^ { 2 }$ avec $m \geqslant n$ on a $\left| u _ { m } - u _ { n } \right| \leqslant v _ { n }$ on en déduit que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad ((n \geqslant N \text {   et   } m \geqslant N) \implies | u _ {m} - u _ {n} | \leqslant \varepsilon).
$$

D 'après la définition 5.8, page 198, la suite $( u _ { n } ) _ { n }$ est une suite de Cauchy. Le théorème 5 . 5 , page 199, indique que la suite $( u _ { n } ) _ { n }$ converge. De plus, comme I est un intervale fermé, la proposition 5.3, page 1 74, indique que la limite ( de la suite $( u _ { n } ) _ { n }$ est une application contractante sur $I ,$ elle est continue sur I ce qui d'après la proposition 13 . 24 assure que $\zeta$ est un point fixe de $f .$ □ 

Exemple Considérons la suite $( u _ { n } ) _ { n }$ définie par la relation de récurrence $u _ { n + 1 } = \textstyle { \frac { 1 } { 6 } } ( u _ { n } ^ { 2 } + 8 )$ où $\scriptstyle { \boldsymbol { u } } _ { 0 }$ est un réel positif donné. Il est aisé de vérifier en utilisant par exemple un raisonnement par récurrence que cette suite est termes strictement positifs . Introduisons l'application $f : \dot { x } \in \mathbb { R } ^ { + } \mapsto { \frac { 1 } { 6 } } ( x ^ { 2 } + 8 )$ 

On vérifie facilement que l'application $f$ est croissante sur $\mathbb { R } ^ { + }$ et qu 'elle admet pour tableau de variation : 

<table><tr><td>x</td><td>0</td><td>2</td><td>4</td><td>+∞</td></tr><tr><td>f</td><td colspan="4"><eq>\frac{4}{3}</eq> ↗ 2 ↗ 4 ↗ +∞</td></tr></table>

On en déduit , d'après la proposition 1 3 . 2 5 , que la suite $( u _ { n } ) _ { n }$ est monotone et que le sens de monotonie de la suite dépend du signe de $f ( u _ { 0 } ) - u _ { 0 }$ 

Par ailleurs, d'après la proposition 1 3 . 24 si la suite $( u _ { n } ) _ { n }$ converge alors sa limite ne peut être que l 'un des points fixes de l'application $f$ . Déterminons ces points fixes en résolvant l'équation $f ( x ) = x$ . On a 

$$
f (x) = x \quad \Longleftrightarrow \quad \frac {1}{6} x ^ {2} - x + \frac {8}{6} = 0 \quad \Longleftrightarrow \quad x ^ {2} - 6 x + 8 = 0.
$$

Les points fixes de f sont donc 2 et 4. 

Envisageons maintenant les diférents comportements possibles de la suite 

1 . Si $u _ { 0 } \in [ 0 , 2 [$ alors 

$$
f (u _ {0}) - u _ {0} = \frac {1}{6} (u _ {0} - 4) (u _ {0} - 2) > 0.
$$

La suite est donc croissante. Par ailleurs , on constate à partir du tableau de variation de f que $f ( [ 0 , 2 [ ) \subset [ 0 , 2 [$ [. Cela nous assure que la suite $( u _ { n } ) _ { n }$ est bornée. D 'après le théorème 5 . 2 , page 189, la suite $( u _ { n } ) _ { n }$ converge. Puisqu 'elle est majorée par 2 et que les seules limites possibles pour cette suite sont les réels 2 et $^ { 4 , }$ on en déduit que si $u _ { 0 } \in [ 0 , 2 ]$ , la suite $( u _ { n } ) _ { n }$ converge vers 2 . 

2 . S i $u _ { 0 } = 2$ alors l a suite $( u _ { n } ) _ { n }$ est constante puisque $f ( 2 ) = 2$ 

3. S i $u _ { 0 } \in ] 2 , 4 [$ alors 

$$
f (u _ {0}) - u _ {0} = \frac {1}{6} (u _ {0} - 4) (u _ {0} - 2) > 0.
$$

La suite est donc décroissante. Par ailleurs , il est aisé de vérifier à parti du tableau de variation de f que $f ( | 2 , 4 [ ) \subset | 2 , 4 [$ . Cela nous assure que la suite $( u _ { n } ) _ { n }$ est minorée. D 'après le théorème 5 . 2 , la suite $( u _ { n } ) _ { n }$ converge. Puisqu 'elle est minorée par 2 et que les seules limites possibles pour cette suite sont les réels 2 et 4, on en déduit que si $u _ { 0 } \in ] 2 , 4 [$ [ , la suite $( u _ { n } ) _ { n }$ converge vers 2. 

4 . S i $u _ { 0 } = 4$ alors la suite $( u _ { n } ) _ { n }$ est constante puisque $f ( 4 ) = 4$ 

5 . S i $u _ { 0 } \in ] 2 , 4 [$ alors 

$$
f (u _ {0}) - u _ {0} = \frac {1}{6} (u _ {0} - 4) (u _ {0} - 2) <   0.
$$

La suite est donc décroissante. Par ailleurs , il est aisé de vérifier à partir du tableau de variation de f que $f ( | 4 , + \infty | ) \subset ] 4 , + \infty [$ . Puisque la suite $( u _ { n } ) _ { n }$ est croissante (et non constante) , qu 'elle est minorée par 4 et que les seules limites possibles pour cette suite sont les réels 2 et 4 , on en déduit que la suite $( u _ { n } ) _ { n }$ diverge et $\mathrm { \ q u ` e l l e }$ tend vers + o . 

Le programme MAPLE suivant permet de représenter graphiquement le compo<sub>r-</sub> tement de la suite $( u _ { n } ) _ { n }$ selon la valeur de ua . La figure proposée ici correspon<sub>d</sub> au choix $\begin{array} { r } { u _ { 0 } = \frac { 1 } { 2 } } \end{array}$ · Nous pouvons observer, comme cela a été établi que la suite $( u _ { n } ) _ { n }$ converge vers 2 . 

```txt
> with(plottools):
> f:=x->(x^2+8)/6:
> N:=10: u[0]:=1/2:
> for i from 1 to N do
    u[i]:=evalf(f(u[i-1])):
    end:
> for i from 0 to N-1 do
    L1[i]:=line([u[i],0],[u[i],u[i+1]],linestyle=3):
    L2[i]:=line([u[i],u[i+1]],[u[i+1],u[i+1]],linestyle=3):
    L3[i]:=line([u[i+1],u[i+1]],[u[i+1],0],linestyle=3):
    end:
> G1:=plot([f(x),x], x=0..2.5, y=0..2.5):
> L:=seq(L1[i],i=0..N-1),seq(L2[i],i=0..N-1),seq(L3[i],i=0..N-1):
> plots(display]({L,G1},scaling=constrained); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/3a827e0ec60bf802c4e6ae0f6e8ecb359ec12e8e3370f4784ee5cab181d04a45.jpg)


## 13.5 <sub>La</sub> <sub>dichotomie</sub> <sub>ou</sub> <sub>l'art</sub> <sub>de</sub> <sub>couper</sub> <sub>en</sub> <sub>deux</sub>

On considère une application f continue sur un intervalle I de On désire calculer les solutions (on appelle ces solutions les zéros de J) de l 'équation 

$$
(\mathcal {E}) \quad f (x) = 0.
$$

Une telle équation peut admettre plusieurs solutions (voire une infinité) , une seule solution , ou pas de solution du tout . Dans de nombreux cas , il est impossible de calculer explicitement ces solutions. On cherche alors à obtenir une valeur approchée, arbitrairement précise, de ces solutions par une méthode d'approximation. 

Une étude détaillée de la fonction <sup>f</sup> peut permettre de savoir si l'équation (l') admet des solutions et , le cas échéant , le nombre de solutions. De plus, à partir du tableau de variation de $f$ et du théorème des valeurs intermédiaires , on peut en général localiser chaque zéro de $f$ dans un intervalle $\textstyle | a , b |$ de sorte que dans un intervalle donné, il $\mathbf { n } ^ { \prime } \mathbf { y }$ ait qu'un seul zéro. Supposons donc que l'équation (l') admette une solution unique, que l'on note $\beta ,$ dans un intervalle $| a , b [$ donné. Supposons de plus que $f$ est continue sur l 'intervalle $\textstyle | a , b |$ et que l 'on a 

$$
f (a) \times f (b) <   0.
$$

Notons $x _ { 0 }$ le centre de l 'intervalle $| a , b [ ,$ , i . e . $\begin{array} { r } { x _ { 0 } = \frac { 1 } { 2 } ( a + b ) } \end{array}$ . Calculons $f ( x _ { 0 } )$ et comparons son signe avec $f ( a )$ . Les trois cas suivants sont possibles : 

1 . Si $f ( a ) \times f ( x _ { 0 } ) < 0$ alors , d'après le théorème des valeurs intermédiaires , $\beta$ appartient à l 'intervalle $] a , x _ { 0 } [$ 

2. Si $f ( a ) \times f ( x _ { 0 } ) > 0$ alors /3 appartient à l 'intervalle $] x _ { 0 } , b [$ 

3 . Si $f ( a ) \times f ( x _ { 0 } ) = 0$ alors $\beta = x _ { 0 }$ . Dans ce cas , le zéro de f a été trouvé 

On s'aperçoit qu'on a pu améliorer la localisation du zéro de $f :$ on avait localisé $\beta$ dans un intervalle $\textstyle | a , b |$ de longueur $h = b - a ,$ on sait à l'issue de cette $\beta$ $\left| a , x _ { 0 } \right| \left( \cos { 1 } \right)$ ou dans l 'intervalle $\left| x _ { 0 } , b \right|$ (cas 2) qui sont de longueur $h / 2$ . On peut bien entendu répéter le processus pour localiser le zéro de $f$ dans des intervalles de longueurs $h / 4 , h / 8 , h / 1 6 , . . . \mathrm { j u s q u " a }$ obtenir un intervalle de longueur égale à la précision souhaitée pour la valeu approchée de $\beta$ (par exemple $1 0 ^ { - 3 } )$ 

On possède donc un algorithme relativement simple à mettre en œuvre pou construire une suite $( x _ { n } ) _ { n \in \mathbb { N } }$ qui converge vers $\beta$ . L'algorithme se formalise de la façon suivante : on définit $a _ { 0 } = a , b _ { 0 } = b$ et $x _ { 0 } = { \textstyle \frac { 1 } { 2 } } ( a _ { 0 } + b _ { 0 } )$ . À partir de l'intervalle $I _ { 0 } = \big ] a _ { 0 } , b _ { 0 } \big [ ,$ on construit une suite de sous-intervalles $I _ { n } = ] a _ { n } , b _ { n } [ ,$ $n \in \mathbb { N }$ , vérifiant : 

$$
I _ {n} \subset I _ {n - 1} \subset \dots \subset I _ {1} \subset I _ {0}.
$$

Les bornes $a _ { n }$ et $b _ { n }$ de l 'interva.tle $I _ { n }$ sont obtenues par récurrence de la manière suivante : 

$$
\begin{array}{l} - a _ {n} = a _ {n - 1} \text {et} b _ {n} = x _ {n - 1} \text {si} f (a _ {n - 1}) f (x _ {n - 1}) <   0, \\ - a _ {n} = x _ {n - 1} \text {et} b _ {n} = b _ {n - 1} \text {si} f (a _ {n - 1}) f (x _ {n - 1}) > 0, \end{array}
$$

et on définit !'itéré suivant par $\begin{array} { r } { x _ { n } = \frac { 1 } { 2 } ( a _ { n } + b _ { n } ) } \end{array}$ , voir l a figure 6 . Par l e choix qui est fait pour les bornes de l 'intervalle $I _ { n }$ , on préserve à l'étape la condition 

$$
f (a _ {n}) \times f (b _ {n}) <   0
$$

qui d'après le théorème des valeurs intermédiaires, nous assure que $\beta \in I _ { n }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/5c6e79a22f6a12ae91b2952aea3d768d6b1048594196f3b5c3e4067eab1f3583.jpg)



Fig. 6 Interprétation graphique de la méthode de dichotomie.


À chaque étape, la longueur $\ell _ { n }$ de l 'intervalle $I _ { n }$ est divisée par 2. On a donc $\begin{array} { r } { \ell _ { n } = \frac { 1 } { 2 } \ell _ { n - 1 } } \end{array}$ et on déduit par récurrence que 

$$
\forall n \in \mathbb {N} \qquad \ell_ {n} = \frac {\ell_ {0}}{2 ^ {n}} = \frac {b - a}{2 ^ {n}}.
$$

Pour tout $n \in \mathbb { N }$ on a $\beta \in I _ { n } , x _ { n } \in I _ { n }$ et par conséquent 

$$
0 \leqslant | x _ {n} - \beta | \leqslant \ell_ {n}.
$$

Puisque $\begin{array} { r } { \operatorname* { l i m } _ { n  \infty } \ell _ { n } = 0 , } \end{array}$ , on déduit du théorème d'encadrement que $\scriptstyle \operatorname* { l i m } _ { n \to \infty } x _ { n } = \beta .$ Cela établit que la suite $( x _ { n } ) _ { n \in \mathbb { N } }$ construite par la méthode de dichotomie converge vers $\beta$ . 

En pratique, il est rarement possible d'atteindre la limite. On se fixe donc la précision $\varepsilon$ souhaitée pour l'approximation de $\beta$ (par exemple $1 0 ^ { - 3 } )$ et on décide d'arrêter les itérations à l'étape $n _ { \varepsilon }$ si la longueur $\ell _ { n _ { \epsilon } }$ de l'intervalle ${ { I } _ { { { n } _ { \epsilon } } } }$ 

$$
\left| x _ {n _ {\varepsilon}} - \beta \right| \leqslant \ell_ {n _ {\varepsilon}} \leqslant \varepsilon .
$$

<sup>Cela</sup> <sup>nous</sup> <sup>donne</sup> <sup>d'ailleurs</sup> <sup>une</sup> <sup>information</sup> a priori <sup>sur</sup> <sup>le</sup> <sup>nombre</sup> <sup>d'itérations</sup> $n _ { \varepsilon }$ <sub>à</sub> efectuer pour atteindre la précision E:. En efet, pour obtenir $\left. x _ { n _ { \epsilon } } - \beta \right. \leqslant \varepsilon ,$ , il sufit que 

$$
\frac {b - a}{2 ^ {n _ {\varepsilon}}} \leqslant \varepsilon \quad \text {   autrement   dit   que   } \quad n _ {\varepsilon} \geqslant \log_ {2} \left(\frac {b - a}{\varepsilon}\right).
$$

Illustrons l'utilisation de la méthode de dichotomie avec MAPLE pour résoudre l'équation cos(x) = x. Nous avons établi page 630 que cette équation admet une unique solution et que celle-ci appartient à l'intervalle [ü, l] . Le programme MAPLE suivant permet d'obtenir une valeur approchée de la solution avec une précision inférieure à = 1 0 <sup>-6</sup> . 

```matlab
> restart: # on résout f(x)=0 sur [a,b]
> f:=x->cos(x)-x:
> a:=0: b:=1: eps:=1E-6:
> N:=log[2]((b-a)/eps): # nombre d'itérations requises pour
    # la précision eps souhaitée
> for n from 1 to N while f(c)<0 do
    c:=(a+b)/2;
    if evalf(f(c)*f(a)) > 0 then a:=c:
    else b:=c:
    end if:
    printf("Intervalle I_%g pour n = %g : [%8.6f,%8.6f] \n",
    n,n,a,b);
end do:
> printf("\n L'approximation obtenue est c = %g
    et on a f(c) = %g",c,f(c)); 
```

```txt
Intervalle I_1 pour n = 1 : [0.500000,1.000000]
Intervalle I_2 pour n = 2 : [0.500000,0.750000]
Intervalle I_3 pour n = 3 : [0.625000,0.750000]
Intervalle I_4 pour n = 4 : [0.687500,0.750000]
Intervalle I_5 pour n = 5 : [0.718750,0.750000]
Intervalle I_6 pour n = 6 : [0.734375,0.750000]
Intervalle I_7 pour n = 7 : [0.734375,0.742188]
Intervalle I_8 pour n = 8 : [0.738281,0.742188]
Intervalle I_9 pour n = 9 : [0.738281,0.740234]
Intervalle I_10 pour n = 10 : [0.738281,0.739258]
Intervalle I_11 pour n = 11 : [0.738770,0.739258]
Intervalle I_12 pour n = 12 : [0.739014,0.739258]
Intervalle I_13 pour n = 13 : [0.739014,0.739136]
Intervalle I_14 pour n = 14 : [0.739075,0.739136]
Intervalle I_15 pour n = 15 : [0.739075,0.739105]
Intervalle I_16 pour n = 16 : [0.739075,0.739090]
Intervalle I_17 pour n = 17 : [0.739082,0.739090]
Intervalle I_18 pour n = 18 : [0.739082,0.739086]
Intervalle I_19 pour n = 19 : [0.739084,0.739086] 
```

```txt
L'approximation obtenue est c = 0.739084 et on a f(c) = 1.4885e-06 
```

## 13.6 <sub>Exercices</sub> <sub>de</sub> <sub>synthèse</sub>

EXERCICE 14 Soit f une application injective de I dans <sub>JR,</sub> continue sur J . 

$\textit { 1 - O n }$ suppose que f n'est pas strictement monotone sur I . Montrer que dan<sub>s</sub> ce cas, il existe 4 réels $a , b , x , y$ dans I avec $x < y$ et $a < b$ tels que 

$$
f (x) > f (y) \text { et } f (a) <   f (b).
$$

$\textit { 2 - O n }$ considère l 'application 

$$
\Phi : \lambda \in [ 0, 1 ] \longmapsto f ((1 - \lambda) b + \lambda y) - f ((1 - \lambda) a + \lambda x).
$$

Montrer qu 'il existe un rée $\lambda _ { 0 } \in ] 0 , 1 [$ tel que $\Phi ( \lambda _ { 0 } ) = 0$ 

3 - Montrer que la relation $\Phi ( \lambda _ { 0 } ) = 0$ est incompatible avec l 'hypothèse $\approx f$ une application injective En déduire qu 'une application injective de I dans continue est nécessairement strictement monotone. 

## <sub>EXERCICE</sub> 15

1 - Montrer que l 'application $f : x \in \mathbb { R } \longmapsto \frac { 1 } { | x | + 1 }$ <sup>t</sup> <sup>l '</sup> <sup>h .</sup> . <sup>(57)</sup> <sup>e s</sup> <sup>ips c</sup> <sup>itzienne</sup> de rapport 1 sur lR. 

Montrer qu 'une application f est lipschitzienne sur lR si et seulement si l 'ensemble 

$$
\left\{\frac {f (x _ {1}) - f (x _ {2})}{x _ {1} - x _ {2}} \Big | (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}, x _ {1} \neq x _ {2} \right\}
$$

est borné. En déduire que l 'application $f : x \in \mathbb { R } \mapsto x ^ { 2 } \in \mathbb { R }$ n'est pas lipschit zienne sur JR . 

3 - Montrer que toute application lipschitzienne sur lR est continue sur IR . 

4 - Montrer que l a somme d e applications lipschitziennes est u n e application lipschitzienne mais que le produit de applications lipschitziennes n'est pas nécessairement une application lipschitzienne. 

<sub>EXERCICE</sub> 16 Soit f une application continue sur l 'intervalle $[ 0 , 1 ]$ à valeurs dans lR. On note $\| f \| _ { \infty }$ le réel $\operatorname* { s u p } _ { x \in [ 0 , 1 ] } | f ( x ) |$ 

- <sup>Justifier</sup> <sup>que</sup> $\| f \| _ { \infty }$ est égale à la valeur maximale prise par $| f |$ sur l 'intervalle [O , 1 ] . 

Pour $t \in [ 0 , 1 ]$ , on définit l 'ensemble 

$$
\Omega_ {t} = \left\{\left| f (x) - f (y) \right| \mid (x, y) \in [ 0, 1 ] ^ {2} \quad | x - y | \leqslant t \right\}.
$$

2 Montrer que pour tout $t \in [ 0 , 1 ]$ l 'ensemble $\Omega _ { t }$ est majoré. 

Pour $t \in [ 0 , 1 ]$ , on note $\omega ( t )$ la borne supérieure de l 'ensemble $\Omega _ { t }$ . L 'application $\omega : t \in [ 0 , 1 ] \mapsto \omega ( t )$ est appelé le module de continuité de f . 

3 <sub>- Calculer</sub> $\omega ( 0 )$ e t montrer que $\omega : t \in [ 0 , 1 ] \mapsto \omega ( t )$ est une application croissante. 

Montrer que le module de continuité de l 'application $f : x \in [ 0 , 1 ] \mapsto { \sqrt { x } }$ est $\dot { \omega } : t \in [ 0 , 1 ] \mapsto \sqrt { t }$ 

## 13. 7 <sub>Solution</sub> <sub>des</sub> <sub>exercices</sub>

## Solution de l'exercice

L'application $f : x \in \mathbb { R } \mapsto x - E ( x )$ est périodique puisque pour tout $x \in$ IR on a 

$$
f (x + 1) = (x + 1) - E (x + 1) = (x + 1) - (E (x) + 1) = x - E (x) = f (x).
$$

Montrons que la période de f est 1 en montrant qu'il ne peut pas exister de réel $T \in ] 0 , 1 [$ tel que $f ( x + T ) = f ( x )$ pour tout réel x. Remarquons que si $T \in ] 0 , 1 [$ [ alors $E ( T ) = 0$ et 

$$
f (0. + T) = T - E (T) = T \neq 0 = f (0).
$$

L'application f est donc périodique de période 1 . 

## Solution de l'exercice 2

Montrons, en utilisant la définition, que la fonction cosinus est strictement décroissante sur $[ 0 , \pi ]$ . Pour $( x _ { 1 } , x _ { 2 } ) \in [ 0 , \pi ] ^ { 2 }$ avec $x _ { 1 } < x _ { 2 }$ , on a (58) 

$$
\cos \left(x _ {1}\right) - \cos \left(x _ {2}\right) = 2 \sin \left(\frac {1}{2} \left(x _ {2} - x _ {1}\right)\right) \sin \left(\frac {1}{2} \left(x _ {2} + x _ {1}\right)\right)
$$

avec ${ \textstyle \frac { 1 } { 2 } } { \big ( } x _ { 2 } - x _ { 1 } { \big ) } \in ] 0 , { \textstyle \frac { \pi } { 2 } } { \big [ } \operatorname { e t } { \textstyle \frac { 1 } { 2 } } { \big ( } x _ { 2 } + x _ { 1 } { \big ) } \in ] 0 , \pi [ . \operatorname { O r }$ , la fonction sinus est strictement positive sur $| 0 , \pi |$ donc 

$$
\sin \left(\frac {1}{2} (x _ {2} - x _ {1})\right) \sin \left(\frac {1}{2} (x _ {2} + x _ {1})\right) > 0
$$

et par conséquent cos $( x _ { 1 } ) > \cos ( x _ { 2 } )$ . Cela permet de conclure que la fonction cosinus est strictement décroissante sur $[ 0 , \pi ]$ 

## Solution de l'exercice 3

1 - L'application f de D dans IR admet pour limite 0 en $x _ { 0 } \in \overline { { D } }$ si et seulement si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - 0 | \leqslant \varepsilon\right).
$$

L'application $| f |$ de D dans admet pour limite 0 en $x _ { 0 }$ si et seulement s 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \big (| x - x _ {0} | \leqslant \eta \implies \big | | f (x) | - 0 \big | \leqslant \varepsilon \big).
$$

Or pour tout $x \in D , \left| | f ( x ) | - 0 \right| = | f ( x ) | = | f ( x ) - 0 |$ . Les deux assertion<sub>s</sub> quantifiées sont donc les mêmes. On en déduit que la fonction f définie sur D admet pour limite 0 en $x _ { 0 }$ si et seulement si la fonction $| f |$ admet pour limit<sub>e</sub> o en $x _ { 0 }$ 

$\ell \in \mathbb { R }$ et pour tout $x \in D$ 3 

$$
\left| \left| f (x) \right| - | \ell | \right| \leqslant | f (x) - \ell |.
$$

Donc, si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon\right)
$$

alors 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | | f (x) | - | \ell | \right| \leqslant \varepsilon).
$$

Autrement dit, si la fonction f définie sur D admet pour limite f en $\boldsymbol { x } _ { 0 } \in \overline { { D } }$ alors la fonction $| f |$ admet pour limite $| \ell |$ en $x _ { 0 }$ . Dans le cas où $\ell \neq 0 ,$ la réciproque est fausse. Par exemple la fonction 

$$
f: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 1 & \text {si} x \in \mathbb {R} ^ {+} \\ - 1 & \text {si} x \in \mathbb {R} _ {-} ^ {*} \end{array} \right.
$$

n'a pas de limite en 0 mais $| f |$ qui est la fonction constante égale à 1 admet 1 pour limite en O . 

## Solution de l'exercice

L'application f de D dans admet pour limite f en $\boldsymbol { x } _ { 0 } \in \overline { { \boldsymbol { D } } }$ si et seulement si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon\right).
$$

L'application $- f$ de <sub>D</sub> dans lR. admet pour limite <sub>-f</sub> en $x _ { 0 } \in \overline { { D } }$ si et seulement si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \big (| x - x _ {0} | \leqslant \eta \implies | - f (x) - (- \ell) | \leqslant \varepsilon \big).
$$

O r pour tout $x \in D$ 2 

$$
\mid - f (x) - (- \ell) \mid = \mid - f (x) + \ell \mid = | f (x) - \ell |.
$$

Les deux assertions quantifiées sont donc les mêmes. Ainsi la fonction f définie sur D admet pour limite f en $\boldsymbol { x } _ { 0 } \in \overline { { \boldsymbol { D } } }$ si et seulement si a fonction - f définie sur D admet pour limite $- \ell$ en $x _ { 0 }$ 

## Solution de l'exercice

Considérons une fonction f définie sur JR, périodique, de période T et admettant en +o pour limite C. Montrons que pour tout réel xo on a $f ( x _ { 0 } ) = \ell .$ . D 'après la proposition 3 . 1 2 p. 1 1 3, pour montrer que $f ( x _ { 0 } ) = \ell ,$ il sufit de montrer que pour tout réel strictement positif on a 

$$
\left| f (x _ {0}) - \ell \right| \leqslant \varepsilon .
$$

Soit $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé et quelconque. Par hypothèse $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = + \infty } \end{array}$ , ce qui signifie que 

$$
\exists \kappa \in \mathbb {R} \quad \forall x \in \mathbb {R} \quad (x \geqslant \kappa \implies | f (x) - \ell | \leqslant \varepsilon).\tag{5}
$$

Soit $n _ { 0 }$ un entier tel que $x _ { 0 } + n _ { 0 } T \geqslant \kappa$ (un tel entier existe , il sufit de prendre un entier supérieur à $( \kappa - x _ { 0 } ) / T )$ . D 'après (5) , on a 

$$
\left| f \left(x _ {0} + n _ {0} T\right) - \ell \right| \leqslant \varepsilon .
$$

Puisque $f$ est périodique de période T, $f ( x _ { 0 } + n _ { 0 } T ) = f ( x _ { 0 } )$ ce qui implique que pour tout réel strictement positif on a 

$$
\left| f (x _ {0}) - \ell \right| \leqslant \varepsilon .
$$

On en conclut que $f ( x _ { 0 } ) = \ell$ pour tout réel $x _ { 0 }$ ce qui signifie que f est la fonction constante égale à C. 

## S<sub>olution</sub> <sub>de</sub> <sub>l'exercice</sub> 6

Considérons la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \frac { 2 } { ( 2 n + 1 ) \pi } } \end{array}$ . Elle converge vers O . Par contre l a suite d e terme général $f ( u _ { n } )$ diverge puisque 

$$
\forall n \in \mathbb {N} f (u _ {n}) = \sin ((2 n + 1) \pi / 2) = (- 1) ^ {n}.
$$

D'après la proposition 13. 1 1 , on en conclut que f n'a pas de limite en O 

## Solution de l'exercice

On suppose que C et $\ell ^ { \prime }$ sont des réels non nuls. Le cas où C ou $\ell ^ { \prime }$ sont nuls nécessite une adaptation mineure du raisonnement qui n'est pas détaillée 

1 - On a pour tout $x \in D$ 

$$
\begin{array}{r c l} | f (x) g (x) - \ell \ell^ {\prime} | & = & | f (x) (g (x) - \ell^ {\prime}) + \ell^ {\prime} (f (x) - \ell) | \\ & \leqslant & | f (x) | | (g (x) - \ell^ {\prime}) | + | \ell^ {\prime} | | (f (x) - \ell) |. \end{array}
$$

Or 

$$
| f (x) | = | (f (x) - \ell) + \ell | \leqslant | f (x) - \ell | + | \ell |.
$$

En combinant ces deux majorations, on obtient : 

$$
\left| f (x) g (x) - \ell \ell^ {\prime} \right| \leqslant \left| f (x) - \ell \right| \left| g (x) - \ell^ {\prime} \right| + \left| \ell^ {\prime} \right| \left| f (x) - \ell \right| + \left| \ell \right| \left| g (x) - \ell^ {\prime} \right|.
$$

2 - Par hypothèse, f admet pour limite $\ell$ en $_ { x _ { 0 } }$ j autrement dit, 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon \big).\tag{6}
$$

De même, par hypothèse, g admet pour limite $\ell ^ { \prime }$ en $\scriptstyle x _ { 0 }$ ; autrement dit , 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(| x - x _ {0} | \leqslant \eta \implies | g (x) - \ell^ {\prime} | \leqslant \varepsilon\right).\tag{7}
$$

On souhaite montrer que $f \times g$ admet pour limite $\ell \ell ^ { \prime }$ en $x _ { 0 }$ ; <sup>autremen</sup>t dit que 

$$
\forall \varepsilon^ {\prime} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta^ {\prime} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \big (| x - x _ {0} | \leqslant \eta^ {\prime} \implies | f (x) g (x) - \ell \ell^ {\prime} | \leqslant \varepsilon^ {\prime} \big).
$$

Considérons un réel strictement positif $\varepsilon ^ { \prime }$ quelconque. D 'après (6) , 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \left(| x - x _ {0} | \leqslant \eta_ {1} \implies | f (x) - \ell | \leqslant \frac {\varepsilon^ {\prime}}{3 | \ell^ {\prime} |}\right)
$$

et 

$$
\exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \Big (| x - x _ {0} | \leqslant \eta_ {2} \implies | f (x) - \ell | \leqslant \sqrt {\frac {\varepsilon^ {\prime}}{3}} \Big).
$$

D 'après (7) , 

$$
\exists \eta_ {3} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \left(| x - x _ {0} | \leqslant \eta_ {3} \right. \Longrightarrow | g (x) - \ell^ {\prime} | \leqslant \frac {\varepsilon^ {\prime}}{3 | \ell |}\left. \right)
$$

et 

$$
\exists \eta_ {4} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \qquad \Big (| x - x _ {0} | \leqslant \eta_ {4} \implies | g (x) - \ell^ {\prime} | \leqslant \sqrt {\frac {\varepsilon^ {\prime}}{3}} \Big).
$$

Posons $\stackrel { ( 6 0 ) } { , } \eta ^ { \prime } = \mathrm { m i n } \{ \eta _ { 1 } , \eta _ { 2 } , \eta _ { 3 } , \eta _ { 4 } \}$ et prenons $x \in [ x _ { 0 } - \eta ^ { \prime } , x _ { 0 } + \eta ^ { \prime } ] \cap D$ . D 'après la majoration de la question 1 , on obtient 

$$
\begin{array}{r c l} | f (x) g (x) - \ell \ell^ {\prime} | & \leqslant & | f (x) - \ell | | g (x) - \ell^ {\prime} | + | \ell^ {\prime} | | f (x) - \ell | + | \ell | | g (x) - \ell^ {\prime} | \\ & \leqslant & \sqrt {\frac {\varepsilon^ {\prime}}{3}} \sqrt {\frac {\varepsilon^ {\prime}}{3}} + | \ell^ {\prime} | \frac {\varepsilon^ {\prime}}{3 | \ell | ^ {\prime}} + | \ell | \frac {\varepsilon^ {\prime}}{3 | \ell |} \\ & = & \varepsilon^ {\prime}. \end{array}
$$

Finalement , on a établi que pour tout réel strictement positif $\varepsilon ^ { \prime } ,$ il existait un réel strictement positif $\eta ^ { \prime }$ tel que pour tout réel $x \in D$ , 

$$
| x - x _ {0} | \leqslant \eta^ {\prime} \implies | f (x) g (x) - \ell \ell^ {\prime} | \leqslant \varepsilon^ {\prime}.
$$

D'après la définition 13. 1 , cela signifie que la fonction $f \times g$ admet pour limite $\ell \ell ^ { \prime }$ en $x _ { 0 }$ 

Signalons que l'on peut également montrer ce résultat à partir de la majoration de la question et du théorème d 'encadrement. 

## Solution de l'exercice 8

La fonction $f : x \mapsto x \operatorname { E } ( { \textstyle { \frac { 1 } { x } } } )$ est définie sur $\mathbb { R } ^ { \ast }$ . D 'après les propriétés de la 

$$
\frac {1}{x} \leqslant \mathrm{E} (\frac {1}{x}) <   \frac {1}{x} + 1.\tag{8}
$$

On en déduit que pour tout réel x strictement positif 

$$
1 \leqslant x \operatorname{E} (\frac {1}{x}) <   1 + x.
$$

Ainsi, d'après le théorème d'encadrement, f admet 1 pour limite à droite en O. Pour tout réel x strictement négatif, on obtient d'après la relation (8) 

$$
1 \geqslant x \operatorname{E} (\frac {1}{x}) > 1 + x.
$$

D 'après le théorème d'encadrement , on en déduit que f admet 1 pour limite à gauche en O. Finalement , f admet pour limite 1 en O. 

## Solution de l'exercice 9

1 - La fonction $f : x \mapsto { \frac { { \sqrt { x ^ { 2 } - 1 } } + x } { x } }$ est définie sur $] - \infty , - 1 ] \cup [ 1 , + \infty [ .$ On a 

$$
f (x) = \frac {| x | \sqrt {1 - \frac {1}{x}} + x}{x} = \left\{ \begin{array}{c l} - \sqrt {1 - \frac {1}{x}} + 1 & \text {si} x \in ] - \infty , - 1 ] \\ \sqrt {1 - \frac {1}{x}} + 1 & \text {si} x \in [ 1, + \infty [ \end{array} \right.
$$

O n en déduit que f admet pour limite 2 e n +o e t 0 e n - o . E n 1 e t - 1 l'expression de f ne correspond pas à une forme indéterminée pour l a limite ; on obtient par simple évaluation que f admet pour limite 1 en - 1 et 1 . 

On peut illustrer ces calculs avec MAPLE. 

```matlab
> f:= x-> (sqrt(x^2-1)+x)/x;
> plot([f(x),1,2],x=-4..4]);
> limit(f(x),x=1,right);
1
> limit(f(x),x=-1,left);
1
> limit(f(x),x=+infinity);
2
> limit(f(x),x=-infinity);
0 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/86b1852c3c879730fda09f482b6d66cf75948b1779c4acf57249f41da4bc0b17.jpg)


2 - La fonction $f : x \mapsto { \sqrt { x - 1 } } - { \sqrt { x + 2 } }$ est définie sur $[ 1 , + \infty [$ , les deux termes sous les radicaux devant être positifs simultanément . La limite de f en 1 est $- { \sqrt { 3 } }$ . En multipliant par la quantité conjuguée, on obtient $\begin{array} { r } { f ( x ) = \frac { 1 } { \sqrt { x - 1 } + \sqrt { x - 2 } } . } \end{array}$ On en déduit que f admet pour limite 0 en +o . 

3 - La fonction $\begin{array} { r } { f : x \mapsto \frac { x \cos ^ { 2 } ( x ) } { \sin ( x ) } } \end{array}$ est définie pour toute valeur de x tel<sub>le</sub> <sub>que</sub> sin $( x ) \neq 0$ . L'ensemble de définition est donc $D = \mathbb { R } \setminus E$ où $E = \{ k \pi \mid k \in \mathbb { Z } \}$ On peut remarquer que $f$ est une fonction paire ce qui permet de l'étu<sub>dier</sub> uniquement sur $\mathbb { R } ^ { + } \cap D$ . Étudions la limite de $f$ en $x _ { k } = k \pi$ où $k \in \mathbb N$ 

Si $k \neq 0$ alors le numérateur dans l 'expression de $f ( x )$ vaut br et le déno<sub>mina-</sub> teur tend vers 0 en $x _ { k }$ . On en déduit que $f \mathrm { n } ^ { \prime } \mathrm { a }$ pas de limite en Xk pour $\boldsymbol { k } \in \mathbb { N } ^ { * }$ Si k est impair, elle tend vers + o à gauche en $x _ { k }$ et vers $- \infty$ à droite en $x _ { k }$ et si k est pair elle tend vers -o à gauche en $x _ { k }$ et vers +o à droite en $x _ { k }$ Considérons à présent la limite en $x _ { 0 } = 0$ . On a 

$$
f (x) = \frac {1}{\frac {\sin (x)}{x}} \cos^ {2} (x) \quad \text { et } \quad \lim _ {x \to 0} \frac {\sin (x)}{x} = 1, \quad = \lim _ {x \to 0} \cos^ {2} (x) = 1.
$$

On en déduit que f admet 1 pour limite en O. Illustrons ces résultats avec MAPLE. 

```matlab
> f:= x-> x*cos(x)^2/(sin(x)):
> plot(f(x),x=-3*Pi..3*Pi,y=-5..5, discont=true)
> assume(k,integer);
additionally(k>0);
> limit(f(x),x=k*Pi);
undefined
> limit(f(x),x=k*Pi,left);
-infinity
> limit(f(x),x=k*Pi,right);
infinity 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/99d2e2e851d211f46347ece33d71287488db893a5650381966c63fb6051da792.jpg)


On pourra être un peu surpris par les résultats indiqués par MAPLE qui ne semble pas distinguer le cas où k est pair et celui où k est impair 

4 - Pour étudier la fonction $f : x \mapsto { \frac { \sqrt { x ^ { 2 } - 1 0 x + 2 5 } } { x - 5 } } .$ <sup>,</sup> on peut remarquer que $x ^ { 2 } - 1 0 x + 2 5 = ( x - 5 ) ^ { 2 }$ . On a donc pour tout $x \in \mathbb { R } \setminus \{ 5 \}$ 1 

$$
f (x) = \frac {| x - 5 |}{x - 5} = \left\{ \begin{array}{r l} 1 & \text { si } x > 5 \\ - 1 & \text { si } x <   5 \end{array} \right..
$$

On en déduit que $f$ est définie sur lR \ { 5 } et que $f \ \mathbf { n } ^ { \prime } \mathbf { a }$ pas de limite en 5. limite à gauche est - 1 alors que la limite à droite est 1 . 

On sera vigilant sur la simplification de $\sqrt { ( x - 5 ) ^ { 2 } }$ . On rappelle que ${ \sqrt { u ^ { 2 } } } = u$ uniquement si u est un réel positif. Sans hypothèse sur le signe de $u ,$ on a ${ \sqrt { u ^ { 2 } } } = | u |$ 

$5 \textrm { - } \mathrm { L } \mathbf { a }$ fonction $f : x \mapsto { \frac { \sin ( x ) } { x ^ { 2 } - x } }$ est définie sur $\mathbb { R } \setminus \{ 0 , 1 \}$ . On a 

$$
\forall x \in \mathbb {R} \setminus \{0, 1 \} \quad f (x) = \frac {\sin (x)}{x} \frac {1}{x - 1}.
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \frac { \sin x } { x } = 1 } \end{array}$ , la limite en 0 de f existe et vaut - 1 . De plus , $f \ \mathbf { n } ^ { \prime } \mathbf { a }$ pas de limite en $x = 1$ . Plus précisément , 

- la fonction f tend vers -o à gauche en 1 car sin $( 1 ) > 0$ et $\operatorname* { l i m } _ { x \to 1 \atop x < 1 } { \frac { 1 } { x - 1 } } = - \infty$ 

- et f tend vers +o à droite en 1 car $\operatorname* { l i m } _ { x \to 1 \atop x > 1 } { \frac { 1 } { x - 1 } } = + \infty .$ 

- La fonction $f : x \mapsto { \sqrt { x ^ { 2 } - 1 } } - x$ est définie pour tout réel x tel que $x ^ { 2 } - 1 \geqslant 0 ,$ c'est-à-dire sur $D = ] - \infty , - 1 ] \cup [ 1 , + \infty [$ . La limite de f en - 1 <sub>va</sub>ut 1 et la limite de f en 1 vaut - 1 . On a 

$$
\lim _ {x \to - \infty} \sqrt {x ^ {2} - 1} = + \infty \quad \mathrm{et} \quad \lim _ {x \to - \infty} - x = + \infty ,
$$

donc $f$ tend vers +o en - o . En multipliant par la quantité conjuguée, on obtient pour $x \in D _ { \mathrm { : } }$ 

$$
f (x) = \frac {1}{\sqrt {x ^ {2} - 1} + x}.
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \sqrt { x ^ { 2 } - 1 } + x = + \infty } \end{array}$ , la fonction f admet pour limite 0 en +o. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/a203490bcd0a4e1ba9f2b71617bd5ad40c8aa795200762870ae853ec51e1ed8e.jpg)


7 - La fonction $f : x \mapsto x ^ { 2 } \sin ( { \textstyle { \frac { 1 } { x } } } )$ est définie sur $\mathbb { R } ^ { * }$ et est impaire. Pour $x \in \mathbb { R } ^ { * }$ on a $| f ( x ) | \leqslant x ^ { 2 }$ donc, d'après le théorème d'encadrement, on peut afirmer que f admet 0 pour limite en O. Par ailleurs 

$$
\forall x \in \mathbb {R} ^ {*} \quad f (x) = x \frac {\sin (\frac {1}{x})}{\frac {1}{x}}.
$$

Comme $\operatorname* { l i m } _ { x \to + \infty } { \frac { \sin ( { \frac { 1 } { x } } ) } { \frac { 1 } { r } } } = \operatorname* { l i m } _ { t \to 0 ^ { + } } { \frac { \sin ( t ) } { t } } = 1$ , on en déduit que f tend vers +o en +o . Illustrons la situation en ayant recours à MAPLE. 

```matlab
> f:= x-> x^2*sin(1/x):
> limit(f(x),x=0);
0
> limit(f(x),x=+infinity);
infinity
> plot(f(x),x=-1..1);
> plot([f(x),x^2,-x^2],x=-0.1..0.1); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/90f8b484cbdcfeb7c31b84fe4ac91c14f74b85e210e5730d644874b2eba8944d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/9ad8199faf766099badcb5de47010190507345b9d1b90200900e806cb97dd14e.jpg)


8 - La fonction $f : x \mapsto \sin ( x ) \ln ( x )$ est définie sur $\mathbb { R } _ { + } ^ { * }$ et $\begin{array} { r } { f ( x ) = x \ln ( x ) \frac { \sin x } { x } } \end{array}$ Comme 

$$
\lim _ {x \to 0} \frac {\sin (x)}{x} = 1 \quad \text { et } \quad \lim _ {x \to 0 ^ {+}} x \ln (x) = 0
$$

on en déduit que f admet pour 0 limite à droite en O. 

Considérons la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = ( 2 n + 1 ) \frac { \pi } { 2 } } \end{array}$ . Cette suite <sub>tend</sub> vers + o . D 'après la proposition 1 3 . 1 1 p. 604 , si f a une limite en +o alors suite $( v _ { n } ) _ { n }$ de terme général $v _ { n } = f ( u _ { n } )$ converge vers cette limite. $\mathrm { O r }$ 

$$
v _ {n} = f ((2 n + 1) \frac {\pi}{2}) = \sin (\frac {\pi}{2} + n \pi) \ln ((2 n + 1) \frac {\pi}{2}) = (- 1) ^ {n} \ln ((2 n + 1) \frac {\pi}{2}).
$$

L a suite $( v _ { n } ) _ { n }$ diverge car l a sous-suite des termes d 'indice pair tend vers +o alors que la sous-suite des termes d 'indice impair tend vers -o. On en conclut que f n'a pas de limite en +o. Illustrons la situation en ayant recours à MAPLE. 

```txt
> f:=x-> sin(x)*ln(x):
> limit(f(x), x=0);
0
> limit(f(x), x=+infinity);
undefined
> plot([f(x), ln(x), -ln(x)], x=0..100, color=[blue, black, black]);
> plot([f(x), ln(x), -ln(x)], x=0..2, color=[blue, black, black]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/906f8e8f340c0ac725240c25f4aa4d4e31c1441b3c565226a7b59fd8276d083d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/4cc2cb8913cefceaec584aaca28c6cb271e5867987a720e54389cc532fe5129d.jpg)


## Solution de l'exercice 10

Montrons que la fonction cosinus est continue en $x _ { 0 }$ pour tout $x _ { 0 } \in \mathbb { R }$ Soit $_ x$ ( 62 ) un réel ; on a 

$$
\cos (x) - \cos (x _ {0}) = - 2 \sin (\frac {1}{2} (x + x _ {0})) \sin (\frac {1}{2} (x - x _ {0}))
$$

donc, puisque l a fonction sinus est majorée par 1 , 

$$
\left| \cos (x) - \cos (x _ {0}) \right| \leqslant 2 \left| \sin \frac {1}{2} (x - x _ {0}) \right|.
$$

Comme de plus, $| \sin ( u ) | \leqslant | u |$ pour tout $u \in \mathbb { R }$ (voir l'exemple de la p . 606) , on obtient $| \cos ( x ) - \cos ( x _ { 0 } ) | \leqslant | x - x _ { 0 } |$ . Par conséquent , pour tout réel strictement positif $\varepsilon ,$ il existe un réel strictement positif $\eta$ (par exemple $\eta = \varepsilon$ convient) tel que pour tout rée $x ,$ 

$$
| x - x _ {0} | \leqslant \eta \implies | \cos (x) - \cos (x _ {0}) | \leqslant \varepsilon .
$$

$\operatorname { L a }$ fonction cosinus est donc continue en $x _ { 0 }$ pour tout réel $x _ { 0 }$ ; elle est par conséquent continue sur $\mathbb { R } .$ 

## Solution de l'exercice 1 1

L'application $x \in \mathbb { R } ^ { * } \mapsto \sin ( \frac { 1 } { x } )$ est continue sur $] - \infty , 0 [$ [ et sur $\scriptstyle \mathbf { \omega } \log , + \infty [$ puisque c'est la composée de l'application $\begin{array} { r } { x \in \mathbb { R } ^ { * } \mapsto \frac { 1 } { x } } \end{array}$ qui est continue sur $] - \infty , 0 [$ [ et sur $\textstyle | 0 , + \infty [$ à valeurs dans $\mathbb { R } ^ { \ast }$ et de la fonction sinus qui est continue sur $\mathbb { R } ^ { \ast }$ On en déduit que l'application $\begin{array} { r } { x \mapsto x \sin \bigl ( \frac { 1 } { x } \bigr ) } \end{array}$ est continue sur $] - \infty , 0 [$ et sur $\textstyle \left| 0 , + \infty \right|$ en tant que produit de deux applications continues sur ces intervalles Par ailleurs , comme la fonction sinus est bornée par 1 , on a pour tout $x \in \mathbb { R } ^ { * }$ 

$$
0 \leqslant \left| x \sin (\frac {1}{x}) \right| \leqslant x.
$$

D 'après le théorème d'encadrement<sup>c63></sup> , on en déduit que 

$$
\lim _ {x \to 0} x \sin (\frac {1}{x}) = 0.
$$

On peut donc conclure que l'application 

$$
f: x \longmapsto \left\{ \begin{array}{l l} x \sin (\frac {1}{x}) & \text { si } x \in \mathbb {R} ^ {*} \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est continue sur IR. L'application $f$ est le prolongement par continuité en 0 de l'application $x \in \mathbb { R } ^ { * } \mapsto x \sin ( { \frac { 1 } { x } } )$ 

## Solution de l'exercice 12

1 - Traduisons en termes d'assertion quantifiée les hypothèses 

$$
\lim _ {x \to - \infty} f (x) = - \infty \quad \text { et } \quad \lim _ {x \to + \infty} f (x) = + \infty .
$$

On a 

$$
\begin{array}{r l} & \forall \kappa_ {1} \in \mathbb {R} \quad \exists \eta_ {1} \in \mathbb {R} ^ {-} \quad \forall x \in \mathbb {R} \quad (x \leqslant \eta_ {1} \implies f (x) \leqslant \kappa_ {1}) \\ \text {et} & \forall \kappa_ {2} \in \mathbb {R} \quad \exists \eta_ {2} \in \mathbb {R} ^ {+} \quad \forall x \in \mathbb {R} \quad (x \leqslant \eta_ {2} \implies f (x) \geqslant \kappa_ {2}). \end{array}
$$

En considérant les réels $\kappa _ { 1 } = - 1$ et $\kappa _ { 2 } = 1$ , on obtient : 

$$
\begin{array}{r l} & \exists \eta_ {1} \in \mathbb {R} ^ {-} \quad \forall x \in \mathbb {R} \quad (x \leqslant \eta_ {1} \implies f (x) \leqslant - 1) \\ \text {et} & \exists \eta_ {2} \in \mathbb {R} ^ {+} \quad \forall x \in \mathbb {R} \quad (x \leqslant \eta_ {2} \implies f (x) \geqslant 1). \end{array}
$$

On déduit de ces assertions quantifiées que $f ( \eta _ { 1 } ) \leqslant - 1$ et $f ( \eta _ { 2 } ) \geqslant 1$ et par conséquent que $f ( \eta _ { 1 } ) f ( \eta _ { 2 } ) < 0$ . Puisque f est continue sur R, elle est conti<sub>nue</sub> sur l 'intervalle $[ \eta _ { 1 } , \eta _ { 2 } ]$ . D 'après le théorème des valeurs intermédiaires, on <sub>en</sub> déduit qu 'il existe un réel $c \in [ \eta _ { 1 } , \eta _ { 2 } ]$ tel que $f ( c ) = 0$ . Le résultat est démontré 

Sur le même principe, on montre que si f est une fonction continue sur vérifiant 

$$
\lim _ {x \to - \infty} f (x) = \ell_ {1} \quad \text { et } \quad \lim _ {x \to + \infty} f (x) = \ell_ {2}
$$

avec $\ell _ { 1 } \ell _ { 2 } < 0$ alors il existe un réel c tel que $f ( c ) = 0 .$ 

2 - Soit P un polynôme de $\mathbb { R } [ X ]$ de degré impair. La fonction polynomiale f associée à ce polynôme est continue sur R et 

- si le coeficient du monôme de plus haut degré est positif, $\begin{array} { r } { \operatorname* { l i m } _ { x  - \infty } f ( x ) = - \infty } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } f ( x ) = + \infty } \end{array}$ ; 

- si le coeficient du monôme de plus haut degré est négatif $\begin{array} { r } { \operatorname* { l i m } _ { x  - \infty } f ( x ) = + \infty } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = - \infty . } \end{array}$ 

Dans l e premier cas , l e résultat d e la question précédente indique qu 'il existe un réel c tel que $f ( c ) = 0$ . Cela signifie que c est racine de P. Dans le second cas, on peut appliquer le résultat de la question précédente à la fonction - f. Il existe un réel c tel ${ \mathrm { q u e } } - f ( c ) = 0 { \mathrm { . } }$ , autrement dit tel que $f ( c ) = 0 .$ . Cela signifie là encore que c est racine de P. Dans tous les cas, le polynôme P a une racine réelle. 

## Solution de l'exercice 13

1 - Remarquons que puisque f est à valeurs dans $[ a , b ]$ on a $a \leqslant f ( x ) \leqslant b$ pour tout $x \in [ a , b ]$ . On en déduit que $g ( a ) = f ( a ) - a \geqslant 0$ et que $g ( b ) = { \dot { f } } ( b ) - b \leqslant 0 .$ On a donc $g ( a ) g ( b ) \leqslant 0$ . Procédons par disjonction de cas : ou bien $g ( a ) g ( b ) = 0 .$ ou bien $g ( a ) g ( b ) < 0$ 

- Dans le second cas, on peut utiliser le théorème des valeurs intermédiaires. L'application g est continue sur $[ a , b ]$ car $f$ est continue sur $[ a , b ]$ . Il existe par conséquent un réel $c \in \left] a , b \right[$ tel que $g ( c ) = 0$ autrement dit tel que $f ( c ) = c ,$ . Dans ce cas aussi on a établi l'existence d'un point fixe 

On en conclut que si f est une application continue de $[ a , b ]$ dans $[ a , b ]$ alors f admet un point fixe. 

$2 - \alpha )$ Puisque f est à valeurs dans $[ a , b ]$ on a $a \leqslant f ( x ) \leqslant b$ pour tout $x \in [ a , b ]$ En particulier $f ( a ) \geqslant a ,$ donc D est non vide. De plus, D est majoré par b. D 'après la proposition 3.2 p. 101 , on peut afirmer que l'ensemble n admet une <sub>borne</sub> <sub>supérieure</sub> Jvl . <sub>Remarquons</sub> <sub>que</sub> <sub>l'on</sub> <sub>a</sub> $M \geqslant$ a car $a \in \Omega$ . De plus, ou bien $f ( b ) = b$ et alors $M = b ,$ , ou bien $f ( b ) < b$ et $M \leqslant b$ car $b \notin \Omega .$ On a donc bien $M \in [ a , b ]$ 

On a donc établi l'existence d'une borne supérieure pour l 'ensemble D. D'après la proposition 3 . 2 p. 1 0 1 , cette borne supérieure vérifie 

$$
(\forall x \in \Omega \quad x \leqslant M) \text {   et   } (\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists x _ {\varepsilon} \in \Omega \quad M - \varepsilon <   x _ {\varepsilon}).
$$

b) Pour montrer que $M \in \Omega$ , raisonnons par l'absurde et supposons que M $\ncong \Omega .$ . On a alors $f ( M ) < M$ et comme M est la borne supérieure de n 

$$
\forall x \in \Omega \quad x \leqslant M.
$$

Cela implique, puisque f est croissante que 

$$
\forall x \in \Omega \quad x \leqslant f (x) \leqslant f (M),
$$

autrement dit que $f ( M )$ est un majorant de $\Omega .$ . On a alors $f ( M ) \geqslant M$ car M est le plus petit des majorants de D. Ce résultat contredit l'hypothèse $f ( M ) < M$ Finalement o n peut conclure que $M \in \Omega$ , autrement dit que est l'élément maximum de n. 

c) Remarquons que puisque $M \in \Omega$ on a $f ( M ) \geqslant M$ . L'application f étant croissante, cela implique que $\begin{array} { r l r } { f ( f ( M ) ) } & { { } \geqslant } & { f ( M ) } \end{array}$ , autrement dit que $f ( M ) \in \Omega$ . Comme M est la borne supérieure de D on a forcément $f ( M ) \leqslant M$ Les relations $f ( M ) \geqslant M$ et $f ( M ) \leqslant M$ permettent de conclure que $f ( M ) = M$ autrement dit que M est un point fixe de $f .$ 

3 - Une application d e $[ a , b ]$ dans $[ a , b ]$ décroissante n'admet pas nécessairement de point fixe comme le prouve le contre-exemple suivant : 

$$
f: x \in [ 0, 1 ] \longmapsto \left\{ \begin{array}{l l} - \frac {1}{2} x + 1 & \mathrm{si} x \in [ 0, \frac {1}{2} ] \\ - \frac {1}{2} x + \frac {1}{2} & \mathrm{si} x \in ] \frac {1}{2}, 1 ] \end{array} \right.
$$

## Sol<sub>ution</sub> <sub>de</sub> <sub>l'exercice</sub> 14

1 - L'application f est strictement monotone s u r I si elle est strictement croissante sur I ou si elle est strictement décroissante sur $I ,$ autrement dit si 

$$
\begin{array}{l l} & \left(\forall (x, y) \in I ^ {2} \quad \big (x <   y \implies f (x) <   f (y) \big)\right) \\ \text {ou} & \left(\forall (x, y) \in I ^ {2} \quad \big (x <   y \implies f (x) > f (y) \big)\right). \end{array}
$$

On en déduit, en prenant la négation de cette assertion composée (G4) , <sub>que</sub> (64) n 'est pas strictement monotone sur si 

$$
\begin{array}{l l} & \left(\exists (x, y) \in I ^ {2} \quad \left(x <   y \text {et} f (x) \geqslant f (y)\right)\right) \\ \text {et} & \left(\exists (a, b) \in I ^ {2} \quad \left(a <   b \text {et} f (a) \leqslant f (b)\right)\right). \end{array}
$$

On prend soin de distinguer les variables par des lettres distinctes car le couple $( x , y )$ satisfaisant la première condition n'est pas nécessairement le même que celui satisfaisant la deuxième condition. 

Comme f est injective, si $x \neq y$ (resp. $a \neq b )$ alors $f ( x ) \neq f ( y )$ (resp. $f ( a ) \neq f ( b ) )$ . Ainsi, on peut afirmer que 

$$
\begin{array}{l l} & \left(\exists (x, y) \in I ^ {2} \quad \left(x <   y \text {et} f (x) > f (y)\right)\right) \\ \text {et} & \left(\exists (a, b) \in I ^ {2} \quad \left(a <   b \text {et} f (a) <   f (b)\right)\right), \end{array}
$$

autrement dit qu'il existe 4 réels $a , b , x , y$ <sub>dans</sub> I <sub>avec</sub> $x < y$ et $a < b$ tels que $( f ( x ) > f ( y )$ et $f ( a ) < f ( b ) )$ 

2 - L'application $\Phi : \lambda \in [ 0 , 1 ] \mapsto f ( ( 1 - \lambda ) b + \lambda y ) - f ( ( 1 - \lambda ) a + \lambda x )$ est continue sur [ü , 1] car f est continue sur et pour tout $\lambda \in [ 0 , 1 ]$ 

i) l e réel $( 1 - \lambda ) b + \lambda y$ est compris entre b e t y donc appartient à I ; 

ii) le réel $( 1 - \lambda ) a + \lambda x$ est compris entre a et x donc appartient à J. 

On a $\Phi ( a ) = \Phi ( b ) = 0$ et puisque $\Phi$ est continue sur [O, 1 ] , le théorème des valeurs intermédiaires permet d'afirmer qu'il existe un réel $\lambda _ { 0 } \in ] 0 , 1 [$ tel que $\Phi ( \lambda _ { 0 } ) = 0$ 

3 - On a 

$$
\Phi (\lambda_ {0}) = 0 \iff f ((1 - \lambda_ {0}) b + \lambda_ {0} y) = f ((1 - \lambda_ {0}) a + \lambda_ {0} x).
$$

<sub>Puisque</sub> f <sub>est</sub> <sub>injective</sub> <sub>sur</sub> , <sub>cela</sub> <sub>implique</sub> <sub>que</sub> 

$$
(1 - \lambda_ {0}) b + \lambda_ {0} y = (1 - \lambda_ {0}) a + \lambda_ {0} x
$$

soit encore 

$$
(1 - \lambda_ {0}) (b - a) = \lambda_ {0} (x - y).
$$

Puisque $\lambda _ { 0 } \in ] 0 , 1 [$ les réels $\lambda _ { 0 }$ et $1 - \lambda _ { 0 }$ sont strictement positifs . Par ailleurs, puisque $a < b$ et que $x < y ,$ , on a 

$$
(1 - \lambda_ {0}) (b - a) > 0 \quad \text { et } \quad \lambda_ {0} (x - y) <   0.
$$

L'égalité $( 1 - \lambda _ { 0 } ) ( b - a ) = \lambda _ { 0 } ( x - y )$ est donc impossible . 

Cette contradiction a été obtenue sous l'hypothèse qu'une application injec tive de I dans � continue n'était pas strictement monotone. On peut donc conclure qu'une application injective de dans � continue est nécessairement strictement monotone. 

## Solution de l'exercice 15

1 - <sub>Pour</sub> <sub>tout</sub> $( x _ { 1 } , x _ { 2 } ) \in \mathbb { R } ^ { 2 }$ , on a 

$$
| f (x _ {1}) - f (x _ {2}) | = \left| \frac {1}{| x _ {1} | + 1} - \frac {1}{| x _ {2} | + 1} \right| = \left| \frac {| x _ {2} | - | x _ {1} |}{(| x _ {1} | + 1) (| x _ {2} | + 1)} \right|.
$$

Or $| x _ { 1 } | + 1 \geqslant 1$ et $| x _ { 2 } | + 1 \geqslant 1$ donc 

$$
| f (x _ {1}) - f (x _ {2}) | \leqslant \left| | x _ {2} | - | x _ {1} | \right| \leqslant | x _ {1} - x _ {2} |
$$

d'après la seconde inégalité triangulaire. On en déduit que l'application $f : x \in \mathbb { R } \mapsto { \frac { 1 } { | x | + 1 } }$ est lipschitzienne de rapport 1 sur R 

2 - Supposons que f est lipschitzienne sur lR de rapport $k \in \mathbb { R } ^ { + }$ ; pour tout $( x _ { 1 } , x _ { 2 } ) \in \mathbb { R } ^ { 2 }$ , on a 

$$
\left| f (x _ {1}) - f (x _ {2}) \right| \leqslant k \left| x _ {1} - x _ {2} \right|
$$

et on en déduit que pour tout $( x _ { 1 } , x _ { 2 } ) \in \mathbb { R } ^ { 2 }$ avec $x _ { 1 } \neq x _ { 2 }$ 

$$
\frac {| f (x _ {1}) - f (x _ {2}) |}{| x _ {1} - x _ {2} |} \leqslant k.
$$

Cela implique que l'ensemble 

$$
E _ {f} = \left\{\frac {f (x _ {1}) - f (x _ {2})}{x _ {1} - x _ {2}} \Big | (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}, x _ {1} \neq x _ {2} \right\}
$$

est borné par $k .$ . 

- Intéressons-nous à la réciproque. Notons $D = \left\{ \left( x _ { 1 } , x _ { 2 } \right) \in \mathbb { R } ^ { 2 } \ \vert \ x _ { 1 } = x _ { 2 } \right\}$ et supposons que l 'ensemble $E _ { f }$ est borné, i.e. supposons que 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall e \in E _ {f} \quad | e | \leqslant M,
$$

autrement dit que 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \setminus D \quad \left| \frac {f (x _ {1}) - f (x _ {2})}{x _ {1} - x _ {2}} \right| \leqslant M.
$$

Soient $x _ { 1 }$ et $x _ { 2 }$ deux réels. Ou bien $x _ { 1 } \neq x _ { 2 }$ et dans ce cas 

$$
\left| \frac {f (x _ {1}) - f (x _ {2})}{x _ {1} - x _ {2}} \right| \leqslant M;
$$

ou bien $x _ { 1 } = x _ { 2 }$ et dans ce cas 

$$
\left| f \left(x _ {1}\right) - f \left(x _ {2}\right) \right| = 0 = M \left| x _ {1} - x _ {2} \right|.
$$

Dans les deux cas, on a $| f ( x _ { 1 } ) - f ( x _ { 2 } ) | \leqslant M | x _ { 1 } - x _ { 2 } |$ · L'application f est donc lipschitzienne de rapport M sur 

- Considérons l'application $g : x \in \mathbb { R } \mapsto x ^ { 2 }$ . On a 

$$
\begin{array}{r c l} E _ {g} & = & \left\{\frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} - x _ {2}}   \Big |   (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}, x _ {1} \neq x _ {2} \right\} \\ & = & \left\{x _ {1} + x _ {2}   \Big |   (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}, x _ {1} \neq x _ {2} \right\}. \end{array}
$$

L'ensemble $E _ { g }$ n 'est pas borné car 

$$
\forall M \in \mathbb {R} ^ {+} \quad \exists (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \setminus D \quad | x _ {1} + x _ {2} | > M.
$$

Il sufit en efet de prendre $x _ { 1 } = 1 + { \textstyle { \frac { 1 } { 2 } } } M$ et $x _ { 2 } = { \textstyle \frac { 1 } { 2 } } M$ . On en déduit <sub>que</sub> l'application g n 'est pas lipschitzienne sur R 

3 - Soit f application lipschitzienne sur lR de rapport k. 

- Si $k = 0$ l'application $f$ est constante sur lR et par conséquent est continu<sub>e</sub> sur R 

- Supposons $k > 0$ Pour $x _ { 0 } \in \mathbb { R }$ et $\varepsilon \in \mathbb { R } _ { + } ^ { \ast }$ , notons $\eta = \varepsilon / k$ ; puisque $f$ est lipschitzienne de rapport $k ,$ on a pour tout $x \in \mathbb { R }$ avec $| x - x _ { 0 } | \leqslant \eta ,$ 

$$
| f (x) - f (x _ {0}) | \leqslant k | x - x _ {0} | \leqslant k \eta = k \frac {\varepsilon}{k} = \varepsilon .
$$

Ainsi, pour tout $x _ { 0 } \in \mathbb { R } ,$ , on a établi l'assertion 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in \mathbb {R} \quad (| x - x _ {0} | \leqslant \eta \Longrightarrow | f (x) - f (x _ {0}) | \leqslant \varepsilon),
$$

ce qui , d'après la définition 1 3.4 indique que l'application f est continue sur - On peut également démontrer que l 'application $f$ est continue sur lR en re marquant que puisque $f$ est lipschitzienne de rapport k sur lR 

$$
\forall x _ {0} \in \mathbb {R} \quad \forall x \in \mathbb {R} \qquad 0 \leqslant | f (x) - f (x _ {0}) | \leqslant k | x - x _ {0} |.
$$

D'après le théorème d'encadrement, on en déduit que 

$$
\lim _ {x \to x _ {0}} f (x) - f (x _ {0}) = 0.
$$

On a donc $\operatorname* { l i m } _ { x \to x _ { 0 } } f ( x ) = f ( x _ { 0 } )$ ce qui traduit le fait que $f$ est continue en $x _ { 0 }$ (et cela est vrai pour tout réel $x _ { 0 } )$ 

4 - Soient $f$ <sub>et</sub> g <sub>deux</sub> <sub>applications</sub> <sub>lipschitziennes</sub> <sub>sur</sub> lR <sub>de</sub> <sub>rapport</sub> <sub>respectifs</sub> k et $k ^ { \prime }$ et soient $x _ { 1 } , x _ { 2 }$ deux réels. L'application $f + g$ vérifie, 

$$
\begin{array}{r c l} \big | (f + g) (x _ {2}) - (f + g) (x _ {1}) \big | & = & \big | f (x _ {2}) + g (x _ {2}) - f (x _ {1}) - g (x _ {1}) \big | \\ & \leqslant & \big | f (x _ {2}) - f (x _ {1}) \big | + \big | g (x _ {2}) - g (x _ {1}) \big | \\ & \leqslant & k   | x _ {1} - x _ {2} | + k ^ {\prime}   | x _ {1} - x _ {2} | \\ & = & (k + k ^ {\prime}) | x _ {1} - x _ {2} |. \end{array}
$$

On en déduit que si $f$ et $g$ sont deux applications lipschitziennes sur R de rapports respectifs $k$ et $k ^ { \prime }$ alors l ' application $f + g$ est lipschitziennes sur rapport $k + k ^ { \prime }$ 

_ Nous avons vu que l'application $x \in \mathbb { R } \mapsto x$ était lipschitzienne sur lR mais <sub>q</sub>ue l'application $\boldsymbol { x } \in \mathbb { R } \mapsto \boldsymbol { x } ^ { 2 }$ n'était pas lipschitzienne sur R On en déduit <sub>que</sub> le produit de 2 applications lipschitziennes n'est pas nécessairement une <sub>a</sub>pplication lipschitzienne. 

## Solution de l'exercice 16

Puisque f est continue sur l 'intervalle [O, 1] et que la fonction valeur absolue <sub>e</sub>st continue sur JR, la fonction $| f |$ est continue sur [O, 1 ] . L'intervalle [O, 1] étant <sub>u</sub>n intervalle fermé et borné, on en déduit d'après le théorème 13.4 que $| f |$ est <sub>un</sub>e application bornée sur [O, 1] et qu 'elle atteint ses bornes : 

$$
\exists x _ {1} \in [ 0, 1 ] \quad | f (x _ {1}) | = \sup _ {x \in [ 0, 1 ]} | f (x) | = \max _ {x \in [ 0, 1 ]} | f (x) |.
$$

2 Pour $( x , y ) \in [ 0 , 1 ] ^ { 2 }$ , on a d'après la première inégalité triangulaire 

$$
| f (x) - f (y) | = | f (x) + (- f (y)) | \leqslant | f (x) | + | - f (y) | = | f (x) | + | f (y) |.
$$

On en déduit que pour tout $t \in [ 0 , 1 ]$ , l'ensemble 

$$
\Omega_ {t} = \left\{\left| f (x) - f (y) \right| \mid (x, y) \in [ 0, 1 ] ^ {2} \text { et } | x - y | \leqslant t \right\}
$$

est majoré par $2 \| f \| _ { \infty }$ · Cet ensemble admet donc une borne supérieure dans 3 <sup>-</sup> Considérons l'application $\omega : t \in [ 0 , 1 ] \mapsto \omega ( t )$ où $\omega ( t )$ désigne la borne supérieure de l'ensemble $\Omega _ { t }$ . On a 

$$
\begin{array}{r c l} \omega (0) & = & \sup \Omega_ {0} = \sup \bigl \{| f (x) - f (y) | \bigm | (x, y) \in [ 0, 1 ] ^ {2} \text {et} | x - y | \leqslant 0 \bigr \} \\ & = & \sup \bigl \{| f (x) - f (y) | \bigm | (x, y) \in [ 0, 1 ] ^ {2} \text {et} x = y \bigr \} \\ & = & \sup \bigl \{0 \bigr \} = 0. \end{array}
$$

Considérons deux réels $t _ { 1 } , t _ { 2 }$ dans $[ 0 , 1 ]$ tels que $t _ { 1 } \leqslant t _ { 2 }$ et comparons les valeurs $\omega ( t _ { 1 } )$ et $\omega ( t _ { 2 } )$ . Comme $t _ { 1 } \leqslant t _ { 2 }$ , l 'ensemble $\Omega _ { t _ { 1 } }$ est inclus dans l'ensemble $\Omega _ { t _ { 2 } }$ puisque tous les couples $( x , y ) \in [ 0 , 1 ] ^ { 2 }$ vérifiant $| x - y | \leqslant t _ { 1 }$ vérifient automatiquement $| x - y | \leqslant t _ { 2 }$ . Cela implique que la borne supérieure de $\Omega _ { 1 }$ est nécessairement plus petite que la borne supérieure de $\Omega _ { 2 }$ car tous les majorants de $\Omega _ { 2 }$ (et donc le plus petit d'entre eux $\omega ( t _ { 2 } ) )$ sont aussi des majorants de $\Omega _ { 1 }$ (et par conséquent ils sont plus grands que le plus petit des majorants de $\Omega _ { 1 }$ qui est $\omega ( t _ { 1 } ) )$ . Puisque $\omega ( t _ { 1 } ) \leqslant \omega ( t _ { 2 } )$ pour tous réels $t _ { 1 } , t _ { 2 }$ dans [O, 1] tels que $t _ { 1 } \leqslant t _ { 2 }$ , on en déduit que l'application w est croissante. 

$4 - { \mathrm { S i ~ } } f : x \in [ 0 , 1 ] \mapsto { \sqrt { x } }$ alors pour tout $t \in [ 0 , 1 ]$ , on a 

$$
\Omega_ {t} = \left\{\left| \sqrt {x} - \sqrt {y} \right| \mid (x, y) \in [ 0, 1 ] ^ {2} \text {   et   } | x - y | \leqslant t \right\}.
$$

Soient $( x , y ) \in [ 0 , 1 ] ^ { 2 }$ tel que $| x - y | \leqslant t .$ Sans perte de généralité, on peut supposer que $^ { ( 6 5 ) } \ y \geqslant x$ . On a alors 

$$
\left| x - y \right| \leqslant t \iff 0 \leqslant y - x \leqslant t \iff 0 \leqslant y \leqslant t + x.
$$

Cela implique que 

$$
| \sqrt {x} - \sqrt {y} | = \sqrt {y} - \sqrt {x} \leqslant \sqrt {t + x} - \sqrt {x}.
$$

En utilisant l 'inégalité ${ \sqrt { a + b } } \leqslant { \sqrt { a } } + { \sqrt { b } }$ $a$ et $b ,$ on obtient 

$$
\left| \sqrt {x} - \sqrt {y} \right| \leqslant \sqrt {t}.
$$

Cela permet d'afirmer que $\sqrt { t }$ est un majorant de $\Omega _ { t }$ . Remarquons que si $y = t$ et $x = 0$ on a bien $| x - y | \leqslant t$ et que dans ce cas $| { \sqrt { x } } - { \sqrt { y } } | = { \sqrt { t } }$ . On en dédu<sub>i</sub> que $\sqrt { t } \in \Omega _ { t }$ et que par conséquent $\sqrt { t }$ est l'élément maximal de $\Omega _ { t } , \mathbf { C } ^ { \prime }$ est donc aussi la borne supérieure. 

$$
\sqrt {a + b} \leqslant \sqrt {a} + \sqrt {b} \iff (a + b) \leqslant (\sqrt {a} + \sqrt {b}) ^ {2}.
$$

## Fonctions usuelles

## 14. 1 <sub>Application</sub> <sub>réciproque</sub>

Soient I un intervalle de IR, 1 une application définie sur I et $J = f ( I )$ . On s'intéresse aux conditions d'existence d'une bijection réciproque pour 1, c'est-à-dire à l'existence d'une application $f ^ { - 1 }$ de J dans I telle que 

$$
\bigl (\forall x \in I \quad f ^ {- 1} (f (x)) = x \bigr) \quad \text { et } \quad \bigl (\forall y \in J \quad f (f ^ {- 1} (y)) = y \bigr).
$$

L'application 1 est , par définition <sup>Cll</sup> , une surjection de I dans $J = f ( I )$ . On cherche donc à établir des critères , simples à utiliser, permettant de s 'assurer qu'une application définie sur un intervalle I est injective < 2 

PROPOSITION 14.1 Soit I un intervalle et f une application définie sur I. Si f est continue et strictement monotone sur I alors f est une bijection de I dans J = f(I) et admet une bijection réciproque $f^{-1}$ de J dans I qui possède les propriétés suivantes :
1. $f^{-1}$ est strictement monotone sur J et de même sens de monotonie que f;
2. $f^{-1}$ est continue sur J. 

Démonstration Rappelons<sup><3l</sup> que l'image J d e l'intervalle I par l'application continue 1 est un intervalle. Supposons que $f$ est strictement croissante sur I , le cas où 1 est strictement décroissante se traite d 'une manière analogue 

� <sub>Pour</sub> <sub>montrer</sub> <sub>que</sub> <sub>1</sub> <sub>est</sub> <sub>injective,</sub> <sub>considérons</sub> $( x _ { 1 } , x _ { 2 } ) \in I ^ { 2 }$ tel que $x _ { 1 } \neq x _ { 2 }$ et montrons que $\stackrel { ( 4 ) } { \cdot } \quad f ( x _ { 1 } ) \neq f ( x _ { 2 } )$ . Si $x _ { 1 }$ est diférent de $x _ { 2 }$ alors on a $x _ { 1 } < x _ { 2 }$ ou $x _ { 1 } > . x _ { 2 }$ . Dans le premier cas , puisque 1 est strictement croissante, cela $f ( x _ { 1 } ) < f ( x _ { 2 } )$ et dans le deuxième cas que $f ( x _ { 1 } ) > f ( x _ { 2 } )$ . Dans tous les cas on a $f ( x _ { 1 } ) \neq f ( x _ { 2 } )$ et par conséquent I est injective. L'application f est donc une bijection de I dans $J = f ( I )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/fdfb137be41e5ab5657cfd8269f53b5f28a1977b638618243a9f66a1ddc9b1bc.jpg)



Fig. 1 Situation considérée.


$\trianglerighteq$ Montrons que si I est strictement croissante sur I alors $f ^ { - 1 }$ est strictement $J ,$ $f$ 

$$
\forall (y _ {1}, y _ {2}) \in J ^ {2} \quad \left(y _ {1} <   y _ {2} \implies f ^ {- 1} (y _ {1}) <   f ^ {- 1} (y _ {2})\right).
$$

Pour $( y _ { 1 } , y _ { 2 } ) ~ \in ~ J ^ { 2 }$ avec $y _ { 1 } ~ < ~ y _ { 2 }$ considérons les réels $x _ { 1 } ~ = ~ f ^ { - 1 } ( y _ { 1 } )$ et $x _ { 2 } = f ^ { - 1 } ( y _ { 2 } )$ . On a $y _ { 1 } = f ( x _ { 1 } )$ et $y _ { 2 } = f ( x _ { 2 } )$ . Si $y _ { 1 } < y _ { 2 }$ , comme I est strictement croissante, on a nécessairement $x _ { 1 } < x _ { 2 } , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } { \mathrm { - } } { \mathrm { \ddot { a } - d i r e } }$ a $f ^ { - 1 } ( y _ { 1 } ) < f ^ { - 1 } ( y _ { 2 } )$ On en conclut que $f ^ { - 1 }$ est strictement croissante sur 

$\trianglerighteq$ Montrons à présent que $f ^ { - 1 }$ <sub>est</sub> <sub>continue</sub> <sub>sur</sub> J. <sub>Soit</sub> $y _ { 0 } \in J$ et $x _ { 0 } \in I$ tel que $y _ { 0 } = f ( x _ { 0 } )$ . On suppose que Yo appartient à l'intérieur de l 'intervalle $J ,$ , la démonstration s'adapte aisément en prenant les définitions de la continuité à gauche ou à droite dans le cas où $_ { y _ { 0 } }$ est l 'une des extrémités de l 'intervalle J. Pour montrer que $f ^ { - 1 }$ est continue en $_ { y _ { 0 } }$ , il faut montrer que pour tout < 6 J $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , on peut trouver $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que pour tout $y \in [ y _ { 0 } - \eta , y _ { 0 } + \eta ]$ on ait 

$$
\left| f ^ {- 1} (y) - f ^ {- 1} \left(y _ {0}\right) \right| \leqslant \varepsilon .
$$

Soit $x \in [ x _ { 0 } - \varepsilon , x _ { 0 } + \varepsilon ]$ ; comme $f$ est continue et strictement croissante a $f ( x ) \in [ f ( x _ { 0 } - \varepsilon ) , f ( x _ { 0 } + \varepsilon ) ]$ (en supposant assez petit pour que l'on ait $[ x _ { 0 } - \varepsilon , x _ { 0 } + \varepsilon ] \subset I )$ . Considérons les réels strictement positifs $\alpha _ { 1 } = y _ { 0 } - f ( x _ { 0 } - \varepsilon )$ et $\alpha _ { 2 } = f ( x _ { 0 } + \varepsilon ) - y _ { 0 }$ , voir la figure 1 . 

## O n a

- d'une part $y _ { 0 } - \alpha _ { 1 } = f ( x _ { 0 } - \varepsilon ) { \mathrm { ~ d } } ^ { \prime } { \mathrm { o } } { \dot { \mathrm { u } } } x _ { 0 } - \varepsilon = f ^ { - 1 } ( y _ { 0 } - \alpha _ { 1 } )$ ; 

- et d'autre part $y _ { 0 } + \alpha _ { 2 } = f ( x _ { 0 } + \varepsilon ) \mathrm { ~ d } ^ { \prime } \mathrm { o } \dot { { \mathrm { u } } } x _ { 0 } + \varepsilon = f ^ { - 1 } ( y _ { 0 } + \alpha _ { 2 } ) .$ 

Pour $y \in [ y _ { 0 } - \alpha , y _ { 0 } + \alpha ]$ où $\alpha = \operatorname* { m i n } ( \alpha _ { 1 } , \alpha _ { 2 } )$ on a $y _ { 0 } - \alpha _ { 1 } \leqslant y \leqslant y _ { 0 } + \alpha _ { 2 }$ Puisque $f ^ { - 1 }$ est strictement croissante, 

$$
f ^ {- 1} (y _ {0} - \alpha_ {1}) \leqslant f ^ {- 1} (y) \leqslant f ^ {- 1} (y _ {0} + \alpha_ {2}),
$$

ce qui s 'écrit encore 

$$
f ^ {- 1} (y _ {0}) - \varepsilon \leqslant f ^ {- 1} (y) \leqslant f ^ {- 1} (y _ {0}) + \varepsilon .
$$

Finalement, pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , le réel $\eta = \operatorname* { m i n } ( \alpha _ { 1 } , \alpha _ { 2 } )$ est strictement positif et on a 

$$
\forall y \in J \quad \left(| y - y _ {0} | \leqslant \eta \implies | f ^ {- 1} (y) - f ^ {- 1} (y _ {0}) | \leqslant \varepsilon\right)
$$

ce qui permet de conclure que $f ^ { - 1 }$ est continue en Yo pour tout $y _ { 0 } \in J$ et par conséquent que $f ^ { - 1 }$ est continue sur J. D 

## Remarques

1 . On a établi à l'exercice 14, page 640, qu 'une application d'un intervalle I de lR à valeurs dans lR qui est continue et injective est nécessairement strictement monotone sur I. 

2. Dans un repère orthonormé les représentations graphiques de I et de $f ^ { - 1 }$ sont symétriques par rapport à l a première bissectrice, i.e. l a droite d 'équation $y = x ,$ voir la figure 2 . En efet , si $( x , y )$ est appartient au graphe de I alors $y = f ( x )$ et $x = f ^ { - 1 } ( y )$ , ce qui montre que $( y , x )$ appartient au graphe de $f ^ { - 1 }$ 

PROPOSITION 14 . 2 Soient I et J deux intervalles ouverts et I une bijection de I dans J. Si I est dérivable en $x _ { 0 } \in I$ et de dérivée non nulle, alors $f ^ { - 1 }$ est dérivable e n $y _ { 0 } = f ( x _ { 0 } )$ et 

$$
\left(f ^ {- 1}\right) ^ {\prime} \left(y _ {0}\right) = \frac {1}{f ^ {\prime} \left(x _ {0}\right)} = \frac {1}{f ^ {\prime} \left(f ^ {- 1} \left(y _ {0}\right)\right)}.
$$

Démonstration Pour montrer que l'application $f ^ { - 1 }$ est dérivable en y0 , il faut montrer que <sup><7></sup> la quantité 

$$
\Delta_ {f ^ {- 1}} (y) = \frac {f ^ {- 1} (y _ {0}) - f ^ {- 1} (y)}{y _ {0} - y}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/ed051674b7ab4e8d681dece239b278aa46b6dd0536c94687a4a135339997445e.jpg)



Fig. 2 Allure de la représentation graphique d'une application bijective et de sa bijection réciproque.


admet une limite lorsque y tend vers $y _ { 0 }$ . Cette limite, dans la mesure où elle existe, sera la dérivée de $f ^ { - 1 }$ en $_ { y _ { 0 } }$ · Pour tout $y \in J ,$ on a 

$$
\Delta_ {f ^ {- 1}} (y) = \frac {f ^ {- 1} \left(y _ {0}\right) - f ^ {- 1} (y)}{y _ {0} - y} = \frac {x _ {0} - f ^ {- 1} (y)}{y _ {0} - y} = \frac {x _ {0} - f ^ {- 1} (y)}{f \left(x _ {0}\right) - f \left(f ^ {- 1} (y)\right)}.
$$

Comme $f$ est continue en $x _ { 0 }$ , d'après la proposition 1 4 . 1 , l'application $f ^ { - 1 }$ est continue en Yo ; on a donc 

$$
\lim _ {y \to y _ {0}} f ^ {- 1} (y) = f ^ {- 1} (y _ {0}) = x _ {0}.
$$

Par conséquent la limite en Yo de $\Delta _ { f ^ { - 1 } } ( y )$ coïncide avec la limite en $x _ { 0 }$ de 

$$
\delta_ {f} (x) = \frac {x _ {0} - x}{f (x _ {0}) - f (x)}.
$$

Par hypothèse l'application I étant dérivable en $x _ { 0 }$ de dérivée $f ^ { \prime } ( x _ { 0 } )$ non nulle, on a 

$$
\lim _ {x \rightarrow x _ {0}} \frac {f (x _ {0}) - f (x)}{x _ {0} - x} = f ^ {\prime} (x _ {0}) \quad \text { et } \quad \lim _ {x \rightarrow x _ {0}} \delta_ {f} (x) = \frac {1}{f ^ {\prime} (x _ {0})}.
$$

On obtient finalement que 

$$
\lim _ {y \rightarrow y _ {0}} \Delta_ {f ^ {- 1}} (y) = \lim _ {x \rightarrow x _ {0}} \delta_ {f} (x) = \frac {1}{f ^ {\prime} (x _ {0})} = \frac {1}{f ^ {\prime} (f ^ {- 1} (y _ {0}))},
$$

ce qui indique que $f ^ { - 1 }$ est dérivable en Yo avec $\left( f ^ { - 1 } \right) ^ { \prime } ( y _ { 0 } ) = \frac { 1 } { f ^ { \prime } ( f ^ { - 1 } ( y _ { 0 } ) ) }$ 0 

EXERCICE 1 Soit f une bijection de I dans J. Montrer que si $f$ est impaire, alors la bijection réciproque $f ^ { - 1 }$ est elle aussi une application impaire. Que dire si f est paire $\mathord { ? }$ 

Exemple Considérons les fonctions puissances $f _ { n } : x \in \mathbb { R } \mapsto x ^ { n }$ où $n \in \mathbb { N } ^ { * }$ - Si n est un entier impair alors l'application $f _ { n }$ est continue, strictement <sub>c</sub>roissante sur R et a pour image $f _ { n } ( \mathbb { R } ) = \mathbb { R }$ D 'après la proposition 1 4 . 1 , elle admet une bijection réciproque $f _ { n } ^ { - 1 }$ définie sur R à valeurs dans R qui est <sub>co</sub>ntinue et strictement croissante sur R, voir la figure 3. Par ailleurs , $f _ { n }$ est dérivable sur R de dérivée $f _ { n } ^ { \prime } : x \in \mathbb { R } \mapsto n x ^ { n - 1 }$ . Puisque $f _ { n } ^ { \prime } ( x ) = 0$ si et seulement si $x = 0$ et que $f _ { n } ( 0 ) = 0 ,$ , la proposition 14.2 indique que $f _ { n } ^ { - 1 }$ est dérivable sur $\mathbb { R } ^ { * }$ 

- Si n est un entier pair alors l'application $f _ { n }$ est continue mais n 'est pas strictement monotone sur Toutefois l'application $f _ { n }$ restreinte à $\mathbb { R } ^ { + }$ est strictement croissante. D 'après la proposition 14. 1 , elle admet une bijection réciproque $f _ { n } ^ { - 1 }$ définie sur $\mathbb { R } ^ { + }$ à valeurs dans $\mathbb { R } ^ { + }$ qui est continue et strictement croissante sur $\mathbb { R } ^ { + }$ , voir la figure 3. Par ailleurs, $f _ { n }$ est dérivable sur $\mathbb { R } ^ { + }$ de dérivée $f _ { n } ^ { \prime } : x \in \mathbb { R } ^ { + } \mapsto n x ^ { n - 1 }$ . Puisque $f _ { n } ^ { \prime } ( x ) = 0$ si et seulement si $x = 0$ et que $f _ { n } ( 0 ) = 0 ,$ la proposition 14.2 indique que $f _ { n } ^ { - 1 }$ est dérivable sur $\mathbb { R } _ { + } ^ { * }$ L'application $f _ { n }$ restreint à $\mathbb { R } ^ { - }$ est strictement décroissante et admet également sur cet intervalle une bijection réciproque. Cette bijection réciproque définie sur $\mathbb { R } ^ { - }$ est continue et strictement décroissante sur $\mathbb { R } ^ { - }$ , voir la figure 3. 

DÉFINITION 14.1 Pour $n \in \mathbb { N } ^ { * }$ , on appelle<sup><s></sup> fonction racine n-ième l 'application qui est sur $\mathbb { R } ^ { + }$ la bijection réciproque de la fonction puissance entière d 'exposant $^ { n . }$ On la note $x \mapsto \sqrt [ n ] { x }$ ou $x \mapsto x ^ { \frac { 1 } { n } }$ 

On remarquera que la fonction racine n-ième est définie uniquement sur $\mathbb { R } ^ { + }$ bien que les fonctions puissances entières admettent également des bijections réciproques sur $\mathbb { R } ^ { - }$ . Cette bijection réciproque sur $\mathbb { R } ^ { - }$ ne doit pas être appelée fonction racine n-ième, ni être notée $\ell ^ { \prime }$ 

## Remarques

1. En utilisant la proposition 1 4 . 2 , on établit que l'application racine n-ième est dérivable sur $\mathbb { R } _ { + } ^ { * }$ et qu 'elle admet pour dérivée l'application 

$$
y \in \mathbb {R} _ {+} ^ {*} \longmapsto (\sqrt [ n ]{y}) ^ {\prime} \quad \text {   où   } \quad (\sqrt [ n ]{y}) ^ {\prime} = \frac {1}{n (\sqrt [ n ]{y}) ^ {n - 1}} = \frac {\sqrt [ n ]{y}}{n (\sqrt [ n ]{y}) ^ {n}} = \frac {\sqrt [ n ]{y}}{n y}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/e5f73b191edb3dffc125a663e86dcd0544017f9e2fea56f5c076133984193ba4.jpg)



Fig. 3 gauche : représentation graphique de la bijection ré- ciproque de la fonction puissance d'exposant entier impair. droite : représentation graphique des bijections réciproques de la fonction puissance d'exposant entier pair sur ] - o , O] et (0, +o(


2 . Pour $\alpha \in \mathbb { Q } _ { + } ^ { * }$ avec $\alpha = m / n , ( m , n ) \in \mathbb { N } ^ { * 2 }$ , on définit la fonction puissance d 'exposant rationnel a comme la composée de la fonction puissance entière d 'exposant n et de la bijection réciproque de la fonction puissance entière d'ex posant i.e. 

$$
x \in \mathbb {R} ^ {+} \longmapsto x ^ {\alpha} \quad \text { où } x ^ {\alpha} = (x ^ {m}) ^ {1 / n}.
$$

3. Pour $\beta \in \mathbb { Q } _ { - } ^ { * }$ avec $\beta \ = \ - \alpha , \ \alpha \in \mathbb { Q } _ { + } ^ { * }$ , on définit la fonction puissance d'exposant rationnel négatif $\beta$ par 

$$
x \in \mathbb {R} ^ {+} \longmapsto x ^ {\beta} \quad \text {   où   } x ^ {\beta} = \frac {1}{x ^ {\alpha}} = \left(\frac {1}{x}\right) ^ {\alpha}.
$$

Nous définirons ultérieurement les fonctions puissance d'exposant réel 

EXERCICE 2 Montrer que l'application $f : x \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto 1 / \sin ( x )$ est une bijection de $\textstyle \left| 0 , { \frac { \pi } { 2 } } \right|$ [ dans un intervalle que l'on déterminera. Calculer la dérivé<sup>e</sup> de la bijection réciproque $f ^ { - 1 }$ et tracer les représentations graphiques de et de $f ^ { - 1 }$ 

## 14.2 <sub>Fonctions</sub> <sub>logarithmes</sub>

## 14.2 La fonction logarithme népérien

NAPIER, John ( 1550, Edimbourg - 1617, Edimbourg) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/694052e15f5b2247bfc3f688fd5363fef31f250bae82a28512f3baeef46d935e.jpg)


Le mathématicien écossais John Napier, plus connu sous son nom francisé de Néper, était préoccupé par le fait que le progrès scientifique était freiné par les calculs longs et pénibles. Connu de ses contemporains comme théologien, ses activités mathématiques ne constituaient toutefois qu'un passe temps. Il lui faudra plus de vingt ans de réflexion pour mettre au point sa découverte des logarithmes qu 'il publie en 1614. Utilisé par les astronomes et les commerçants, ce nouvel instrument rendant les calculs plu simples et plus rapides s'est propagé três rapidement 

```txt
DÉFINITION 14.2 On appelle fonction logarithme népérien et on note ln ou log la primitive sur ]0, +∞[ de l'application x ∈ R*+ ↦ 1/x qui s'annule en x = 1, autrement dit la fonction vérifiant
∀x ∈ ]0, +∞[ (ln(x))' = 1/x    et    ln(1) = 0. 
```

## Remarques

l. Par abus de notation, on note souvent ln x ce que l'on devrait écrire ln(x) . 

2. D'après la définition 14.2, la fonction logarithme népérien est dérivable sur $\mathbb { b } , + \infty [ .$ $\mathrm { l } 0 , + \infty [ $ . La dérivée de la fonction logarithme népérien est strictement positive sur $\mathrm { \Delta } ] 0 , + \infty [$ ; la fonction logarithme népérien est donc strictement croissante sur $\mathrm { \Delta } ] 0 , + \infty [$ Comme la fonction logarithme népérien est continue et strictement croissante sur $| 0 , + \infty [ ,$ d'après la proposition 14. 1 , il s'agit d 'une bijection de $\mathrm { \Delta } ] 0 , + \infty [$ dans son image qui est R On en déduit qu'il existe un unique réel, noté $e ,$ tel que ln (e) = 1 . 

PROPOSITION 14.3 Pour $(x,y)\in ]0, + \infty[$ $^2$ et $\alpha \in \mathbb{Q}$ , on a  
1. $\ln (x\times y) = \ln (x) + \ln (y)$ ;  
2. $\ln (1 / x) = -\ln (x)$ ;  
3. $\ln (y / x) = \ln (y) - \ln (x)$ ;  
4. $\ln (x^{\alpha}) = \alpha \ln (x)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/2e9bdba43c84c36c0e255c5224e54522f57df99e1c4cf6b388294dafc5de2133.jpg)



Fig. 4 Représentation graphique de la fonction logarithme népérien


Démonstration !'.: La première de ces relations se démontre en revenant à la définition de la fonction logarithme népérien. Pour $y \in ] 0 , + \infty [$ fixé, dérivons par rapport à x la fonction $g : x \mapsto \ln ( x \times y )$ . On obtient , 

$$
g ^ {\prime} (x) = \left(\ln (x \times y)\right) ^ {\prime} = \frac {y}{x y} = \frac {1}{x} = \left(\ln (x)\right) ^ {\prime}.
$$

Les fonctions g et ln ont mêmes dérivées sur $\mathbb { R } _ { + } ^ { * }$ et sont toutes les deux continues sur $\mathbb { R } _ { + } ^ { * }$ . Il existe donc un réel tel que pour tout $x \in \mathbb { R } _ { + } ^ { * } , g ( x ) = \ln ( x ) + c . { \mathrm { ~ O r } } ,$ $\ln ( 1 ) \stackrel { . } { = } 0$ d'où $g ( 1 ) = \ln ( y ) = c .$ On a donc pour tout $y \in ] 0 , + \infty [$ et pour tout $x \in ] 0 , + \infty [ ,$ 

$$
\ln (x \times y) = \ln (x) + \ln (y).\tag{1}
$$

Les autres relations se démontrent en utilisant cette relation . 

!'.: Pour $x \in ] 0 , + \infty [$ on a l'égalité $\textstyle 1 = x { \frac { 1 } { x } }$ - En utilisant la relation ( 1 ) , on obtient 

$$
0 = \ln (1) = \ln \left(x \frac {1}{x}\right) = \ln (x) + \ln \left(\frac {1}{x}\right),
$$

ce qui prouve que $\begin{array} { r } { \ln ( \frac { 1 } { x } ) = - \ln ( x ) } \end{array}$ 

!'.: Pour $( x , y ) \in ] 0 , + \infty [ \ ^ { 2 }$ on a l'égalité $\begin{array} { r } { x = y \frac { x } { y } } \end{array}$ - En utilisant la relation ( 1 ) , on obtient 

$$
\ln (x) = \ln \left(y \frac {x}{y}\right) = \ln (y) + \ln \left(\frac {x}{y}\right),
$$

ce qui prouve que ln $\begin{array} { r } { \left( \frac { x } { y } \right) = \ln ( x ) - \ln ( y ) } \end{array}$ 

$\trianglerighteq$ Un raisonnement par récurrence utilisant la relation ( 1 ) permet d'établir <sup>que</sup> 

$$
\forall x \in \mathbb {R} _ {+} ^ {*} \quad \forall n \in \mathbb {N} ^ {*} \qquad \ln (x ^ {n}) = n \ln (x).
$$

On vérifie ensuite que la relation est vraie pour tout entier relatif en écrivant pour tout entier relatif n strictement négatif, $x ^ { n } = 1 / x ^ { - n }$ . En utilisant la seconde relation de la proposition et le fait que -n est un entier naturel, on obtient 

$$
\ln (x ^ {n}) = \ln \left(\frac {1}{x ^ {- n}}\right) = - \ln (x ^ {- n}) = - (- n) \ln (x) = n \ln (x).
$$

Dans un deuxième temps, on prouve la relation pour les racines n-ième en remarquant que $y = x ^ { 1 / n }$ si et seulement si $y ^ { n } = x$ . On obtient 

$$
\ln (y ^ {n}) = \ln (x) \quad \text { ou   encore } \quad n \ln (y) = \ln (x).
$$

Cela implique que 

$$
\ln (y) = \ln \left(x ^ {1 / n}\right) = \frac {1}{n} \ln (x).
$$

On obtient la relation dans le cas général d 'un rationnel a en posant $\alpha = p / q$ avec $p \in \mathbb { Z } , q \in \mathbb { N } ^ { * }$ . On a d'après ce qui précède, 

$$
\ln \left(x ^ {\alpha}\right) = \ln \left(\left(x ^ {p}\right) ^ {1 / q}\right) = \frac {1}{q} \ln \left(x ^ {p}\right) = \frac {1}{q} p \ln (x) = \alpha \ln (x).
$$

La dernière propriété est démontrée. 

□ 

## Remarques

1. Si $( x , y ) \in ] - \infty , 0 [ ^ { 2 }$ alors $x \times y \in ] 0 , + \infty [$ . Le terme $\ln ( x \times y )$ est donc bien défini et on a ln $( x \times y ) = \ln ( | x | ) + \ln ( | y | )$ 

2. O n a l a majoration suivante (que l'on peut établir en étudiant l a fonction $x \mapsto \ln ( x ) - x )$ : 

$$
\forall x \in \mathbb {R} _ {+} ^ {*} \quad \ln (x) <   x.
$$

EXERCICE 3 Résoudre les équations suivantes : 

$$
\ln (x ^ {2} - 1) - \ln (2 x - 1) + \ln (2) = 0;
$$

$$
2. \ln (x + 2) + \ln (x - 4) - 2 \ln (x + 1) = 0.
$$

<sub>Démonstration</sub> ç: <sub>Pour</sub> <sub>montrer</sub> <sub>que</sub> <sub>la</sub> <sub>fonction</sub> <sub>logarithme</sub> <sub>admet</sub> <sub>pour</sub> <sub>li-</sub> mite +o en $+ \infty ,$ montrons $\kappa \in \mathbb { R } _ { + } ^ { * }$ il existe un réel $\eta \in \mathbb { R } _ { + } ^ { \ast }$ tel que si x est un réel supérieur à 'T) alors ln $( x ) \geqslant \kappa$ 

Soient $\begin{array} { r } { \kappa \in \mathbb { R } _ { + } ^ { * } , n = \operatorname { E } \left( \frac { \kappa } { \ln \left( 2 \right) } \right) + 1 } \end{array}$ et $\eta = 2 ^ { n }$ . Puisque la fonction logarithme <sub>est</sub> croissante, pour tout $x \geqslant \eta$ on a 

$$
\ln (x) \geqslant \ln (\eta) = n \ln (2) > \kappa .
$$

Ainsi , pour tout réel $\kappa ~ \in ~ \mathbb { R } _ { + } ^ { * }$ , si x est un réel supérieur à $\eta ~ = ~ 2 ^ { n }$ où $\begin{array} { r } { n = \operatorname { E } \left( { \frac { \kappa } { \ln ( 2 ) } } \right) + 1 } \end{array}$ alors $\ln ( x ) \geqslant \kappa ,$ ce qui permet d'afirmer que la fonctio<sub>n</sub> logarithme admet pour limite +o en +o 

Ç: <sub>En</sub> <sub>utilisant</sub> <sub>les</sub> <sub>propriétés</sub> <sub>du</sub> <sub>logarithme</sub> <sub>énoncées</sub> <sub>à</sub> <sub>la</sub> <sub>proposition</sub> <sub>14.3,</sub> <sub>on</sub> obtient 

$$
\lim _ {x \to 0 ^ {+}} \ln (x) = \lim _ {t \to + \infty} \ln \left(\frac {1}{t}\right) = - \lim _ {t \to + \infty} \ln (t) = - \infty .
$$

Pour tout $t \in ] 1 , + \infty [$ on a $\begin{array} { r } { \frac { 1 } { t } < \frac { 1 } { \sqrt { t } } } \end{array}$ · Ainsi, en utilisant la définition <sub>14. 2,</sub> <sub>on</sub> obtient pour tout $x \in ] 1 , + \infty [$ 

$$
0 <   \ln (x) = \int_ {1} ^ {x} \frac {1}{t} \mathrm{d} t \leqslant \int_ {1} ^ {x} \frac {1}{\sqrt {t}} \mathrm{d} t = [ 2 \sqrt {t} ] _ {1} ^ {x} = 2 (\sqrt {x} - 1) <   2 \sqrt {x}.
$$

On en déduit que pour tout $x \in ] 1 , + \infty [ ,$ on a 

$$
0 <   \frac {\ln (x)}{x} <   \frac {2}{\sqrt {x}}.
$$

D'après le théorème d'encadrement (théorème 13. 1 , page 605) , on en conclut que 

$$
\lim _ {x \to + \infty} \frac {\ln (x)}{x} = 0.
$$

En utilisant les propriétés du logarithme énoncées à la proposition 14.3 et le changement de variable $t = 1 / x$ , on obtient 

$$
\lim _ {x \to 0 ^ {+}} x \ln (x) = \lim _ {t \to + \infty} \frac {\ln \left(\frac {1}{t}\right)}{t} \lim _ {t \to + \infty} - \frac {\ln (t)}{t} = 0.
$$

La fonction logarithme étant dérivable en 1 de dérivée 1 , on a par définition ( 1 1 ) d l d , e a envee 

$$
\lim _ {h \rightarrow 0} \frac {\ln (1 + h)}{h} = \lim _ {h \rightarrow 0} \frac {\ln (1 + h) - \ln (1)}{h} = \ln^ {\prime} (1) = 1.
$$

□ 

## 14.2.2 <sub>La</sub> <sub>fonction</sub> <sub>logarithme</sub> <sub>de</sub> <sub>base</sub>

DÉFINITION 14.3 Pour $a \in ] 0 , 1 [ \cup ] 1 , + \infty [$ [, on appelle fonction logarithme de base l 'application 

$$
\log_ {a}: x \in ] 0, + \infty [ \longmapsto \frac {\ln (x)}{\ln (a)}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/326fccdca10673f2f4a68edcc13a5b6328efc90e05c720f43aaa49cf6982d858.jpg)



Fig. 5 Représentation graphique des fonctions logarithme né périen et logarithmes de base a pour $\begin{array} { r } { a = \frac { 1 } { 2 } } \end{array}$ , $a = 2$ et $a = 1 0$


## Remarques

1. La fonction logarithme de base a vérifie des relations analogues à celles énoncées dans la proposition 14.3 pour la fonction logarithme népérien. 

2. Dans les sciences de l'ingénieur, on a souvent recours au logarithme base 10 au logarithme base 2. 

<sub>EXERCICE</sub> 4 <sub>Déterminer</sub> <sub>en</sub> <sub>fonction</sub> <sub>de</sub> <sub>la</sub> <sub>valeur</sub> <sub>de</sub> <sub>a</sub> <sub>les</sub> <sub>limites</sub> <sub>sui-</sub> vantes : 

$$
\begin{array}{l l} \lim _ {x \to + \infty} \log_ {a} (x); & \quad \lim _ {x \to 0 ^ {+}} \log_ {a} (x); \\ \lim _ {x \to + \infty} \frac {\log_ {a} (x)}{x}; & \quad \lim _ {x \to 0 ^ {+}} x \log_ {a} (x); \\ & \quad \lim _ {x \to 0} \frac {\log_ {a} (1 + x)}{x}. \end{array}
$$

## 14.3 <sub>Fonctions</sub> <sub>exponentielles</sub>

## 14.3.1 <sub>I,a</sub> <sub>fonction</sub> <sub>exponentielle</sub>

La fonction logarithme népérien est continue et strictement croissante sur $| 0 , + \infty [$ et son image est R D 'après la proposition 14. 1 , elle admet une fonction réciproque appelée fonction exponentielle <sup><12></sup> et notée exp qui est continue et strictement croissante sur JR, d 'image $\textstyle | 0 , + \infty |$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/33614d4606781e79c1fe4c0bb6eddc6fb40b7f8123009ac114e734badf1c9471.jpg)



Fig. 6 Représentation graphique de la fonction logarithme né périen et de sa bijection réciproque, la fonction exponentielle.


Les relations données à la proposition 2.5, page 45, s'écrivent 

$$
\left(\forall x \in \mathbb {R} _ {+} ^ {*} \quad \exp (\ln (x)) = x\right) \quad \text { et } \quad \left(\forall y \in \mathbb {R} \quad \ln (\exp (y)) = y\right).
$$

De plus, pour tout $x \in \mathbb { R } _ { + } ^ { * }$ et pour tout $y \in \mathbb { R }$ 

$$
\ln (x) = y \Longleftrightarrow x = \exp (y).
$$

En particulier, puisque ln( l ) = 0 on a $\exp ( 0 ) = 1$ et puisque $\ln ( e ) = 1$ on exp ( l ) = e. On utilise aussi la notation $\boldsymbol { \mathrm { e } } ^ { x }$ au lieu de exp(x) . 

<sub>PROPOSITION</sub> 14.5 <sub>La</sub> <sub>fonction</sub> <sub>exponentielle</sub> <sub>est</sub> <sub>dérivable</sub> <sub>sur</sub> <sub>lR</sub> <sub>et</sub> <sub>a</sub> <sub>pour</sub> dérivée l 'application 

$$
x \in \mathbb {R} \longmapsto \exp (x).
$$

Démonstration La fonction exponentielle ne $\mathbf { s } ^ { \prime }$ annule pas sur R D'après la proposition 14<sup>.</sup> 2 , on a pour $x \in \mathbb { R }$ et $y = \exp ( x )$ 

$$
(\exp (x)) ^ {\prime} = \frac {1}{(\ln (y)) ^ {\prime}} = \frac {1}{1 / y} = y = \exp (x).
$$

$\mathrm { L a }$ fonction exponentielle est donc dérivable sur � et sa dérivée lui est égale. 

PROPOSITION 14.6 Pour $(x,y)\in \mathbb{R}^2$ et $\alpha \in \mathbb{Q}$ , on a  
1. $\exp (x + y) = \exp (x)\times \exp (y);$ 2. $\exp (-x) = \frac{1}{\exp(x)};$ 3. $\exp (y - x) = \frac{\exp(y)}{\exp(x)};$ 4. $\exp (\alpha x) = \left(\exp (x)\right)^{\alpha}.$ 

Démonstration Ces relations découlent des propriétés du logarithme népé- rien. Démontrons la première relation ; les autres relations se démontrent sur le même principe et sont laissées en exercice. Pour $( x , y ) \in \mathbb { R } ^ { 2 }$ , on a 

$$
\ln \bigl (\exp (x) \times \exp (y) \bigr) = \ln (\exp (x)) + \ln (\exp (y)) = x + y.
$$

On en déduit, puisque la fonction exponentielle est la bijection réciproque de la fonction logarithme, que $\exp ( x + y ) = \exp ( x ) \times \exp ( y )$ □ 

## <sub>1</sub> <sub>EXERCICE</sub> 5 <sub>Résoudre</sub> <sub>l'équation</sub> $\mathrm { e } ^ { 2 x } - \mathrm { e } ^ { x } - 6 = 0$

PROPOSITION 14.7 On a les limites suivantes: $\lim_{x \to +\infty} \exp(x) = +\infty; \quad \lim_{x \to -\infty} \exp(x) = 0; \quad \lim_{x \to +\infty} \frac{\exp(x)}{x} = +\infty;$ $\lim_{x \to -\infty} x \exp(x) = 0; \quad \lim_{x \to 0} \frac{\exp(x) - 1}{x} = 1.$ 

<sub>D</sub>é<sub>monstration</sub> t: <sub>Pour</sub> <sub>montrer</sub> <sub>que</sub> <sub>la</sub> <sub>fonction</sub> <sub>exponentielle</sub> <sub>tend</sub> <sub>vers</sub> <sub>+o</sub> en $+ \infty$ , utilisons la définition de la limite <sup><</sup> 13<sup>></sup> et montrons que pour tout réel $( 1 3 )$ $\kappa ,$ il existe un réel 'T/ tel que exp $( x ) \geqslant \kappa$ si $x \geqslant \eta$ . Seul le cas où est positif est à considérer puisque la fonction exponentielle est à valeurs positives. $\mathrm { O n }$ a $\kappa = \exp ( \ln ( \kappa ) )$ et puisque la fonction exponentielle est strictement croissant<sub>e</sub> <sub>,</sub> 

$$
\exp (x) \geqslant \kappa \quad \Longleftrightarrow \quad x \geqslant \ln (\kappa).
$$

Ainsi pour tout $\kappa \in \mathbb { R } _ { + } ^ { * } ,$ on trouve un réel rJ (il sufit de prendre rJ plus <sub>gra</sub> $\eta$ que $\ln ( \kappa ) )$ tel que $\exp ( x ) \geqslant \kappa$ si $x \geqslant \eta$ 

En utilisant le changement de variable $t = - x$ et les propriétés de la fonctio<sub>n</sub> exponentielle précédemment démontrées, on obtient 

$$
\lim _ {x \to - \infty} \exp (x) = \lim _ {t \to + \infty} \exp (- t) = \lim _ {t \to + \infty} \frac {1}{\exp (t)} = 0.
$$

Pour montrer que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \exp ( x ) / x = + \infty , } \end{array}$ , considérons le changement de variable $y = \exp ( x )$ . On $\mathrm { ~ a ~ } x = \ln ( y )$ et quand x tend vers $+ \infty , y = \exp ( x )$ tend vers $+ \infty . { \mathrm { D } } { \mathrm { { a p r } } } { \dot { \mathrm { { e s } } } }$ la proposition 1 3 . 1 4 , page 6 1 2 , on a 

$$
\lim _ {x \to + \infty} \frac {\exp (x)}{x} = \lim _ {y \to + \infty} \frac {y}{\ln (y)} = \lim _ {y \to + \infty} \frac {1}{\frac {\ln (y)}{y}}.
$$

D ' après la proposition 14.4, on a $\begin{array} { r } { \operatorname* { l i m } _ { y  + \infty } \ln ( y ) / y = 0 } \end{array}$ et sur $\mathrm { ~ l ~ } , + \infty [$ [ la fonction $y \mapsto \ln ( y ) / y$ est strictement positive. D 'après la proposition 1 3 . 1 3 , page 610, on en conclut que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \exp ( x ) / x = + \infty , } \end{array}$ 

En utilisant le changement de variable $t = - x$ , on obtient 

$$
\lim _ {x \to - \infty} x \exp (x) = \lim _ {t \to + \infty} - t \exp (- t) = \lim _ {t \to + \infty} - \frac {1}{\frac {\exp (t)}{t}}.
$$

Comme lim $_ { \cdot t \to + \infty } \exp ( t ) / t = + \infty ,$ , on en conclut que lim $. { \scriptstyle x \to - \infty } x \exp ( x ) = 0 $ 

$\trianglerighteq { 2 } \mathbf { L a }$ <sub>dérivée</sub> <sub>de</sub> <sub>la</sub> <sub>fonction</sub> <sub>exponentielle</sub> <sub>en</sub> <sub>0</sub> <sub>vaut</sub> <sub>1 .</sub> <sub>Par</sub> <sub>définition</sub> <sub>de</sub> la 

$$
\lim _ {x \rightarrow 0} \frac {\exp (x) - 1}{x} = \lim _ {x \rightarrow 0} \frac {\exp (x) - \exp (0)}{x} = \exp (0) = 1.
$$

La proposition est démontrée. 

EXERCICE 

1 Montrer que $x ( 1 - x ) \leqslant \ln ( 1 + x ) \leqslant x$ pour tout $x \in \ [ 0 , + \infty [$ 

2 En déduire que pour tout $n \in \mathbb { N } ^ { * }$ et pour tout $x \in \mathbb { R } ^ { + }$ , o n a 

$$
\mathrm{e} ^ {x} \mathrm{e} ^ {- x ^ {2} / n} \leqslant \left(1 + \frac {x}{n}\right) ^ {n} \leqslant \mathrm{e} ^ {x}
$$

et déterminer $\operatorname* { l i m } _ { n \to + \infty } \left( 1 + { \frac { x } { n } } \right) ^ { n }$ pour tout $x \in \mathbb { R } ^ { + }$ 

## 14.3 La fonction exponentielle de base a

Pour $a \in ] 0 , 1 [ \cup ] 1 , + \infty [ ,$ , la fonction logarithme de base a est continue sur $| 0 , + \infty [$ [, strictement monotone (croissante si $a > 1$ , décroissante si $a \textless 1 )$ ) , d'image Elle admet donc une bijection réciproque appelée fonction exponentiele de base a qui est continue et strictement monotone sur IR (croissante si $a > 1$ , décroissante si $a < 1 )$ , d 'image $\mathrm { \Delta } ] 0 , + \infty [$ 

La fonction exponentielle de base a est l'application $x \in \mathbb { R } \mapsto \exp ( x \ln ( a ) )$ En efet, compte tenu d u fait que l a fonction exponentielle est la bijection réciproque de la fonction logarithme népérien, on a 

$$
\forall x \in \mathbb {R} \quad \log_ {a} (\exp (x \ln (a))) = \frac {\ln (\exp (x \ln (a)))}{\ln (a)} = x,
$$

$$
\forall y \in ] 0, + \infty [ \quad \exp (\log_ {a} (y) \ln (a)) = \exp (\ln (y)) = y.
$$

On note $a ^ { x } = \exp ( x \ln ( a ) )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/b3bf47fc3ba023e1ce83d7c6e1eadb7068132a4d45935b1e1ca3f5a01f3374e3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/6d868ad5d1eaffb5b9b96f42f48cadeceb43d341c0126c68d81514ae45b0b6c4.jpg)



Fig. 7 Représentation graphique des fonctions exponentielle exponentielle de base a pour $\begin{array} { r } { a = \frac { 1 } { 2 } } \end{array}$ et $a = 4$


a fonction exponentielle de base a vérifie des propriétés analogues à celles énoncées dans la proposition 14.6 pour la fonction exponentielle. 

E<sub>XERCICE</sub> 7 <sub>Déterminer</sub> <sub>selon</sub> <sub>la</sub> <sub>valeur</sub> <sub>de</sub> $a \in ] 0 , 1 [ \cup ] 1 , + \infty [$ les limites suivantes : 

$$
\lim _ {x \to - \infty} a ^ {x}; \qquad \lim _ {x \to + \infty} a ^ {x}; \qquad \lim _ {x \to + \infty} \frac {a ^ {x}}{x}; \qquad \lim _ {x \to - \infty} x a ^ {x}; \qquad \lim _ {x \to 0} \frac {a ^ {x} - 1}{x}.
$$

## 14.4 <sub>Fonctions</sub> <sub>puissances</sub>

Nous avons défini à la page 661 les fonctions puissances d 'exposant rationnel Dans ce paragraphe nous allons définir les fonctions puissances d'exposant réel 

```txt
DÉFINITION 14.4 Pour tout réel α, on appelle fonction fonction puissance d'exposant α l'application qui à x ∈ ]0, +∞[ associe le réel noté xα défini par
xα = eα ln(x). 
```

Remarque $\smash { \mathrm { S i } _ { \perp } \alpha \in \mathbb { N } ^ { * } }$ , on a d'après la proposition 1 4 . 6 , 

$$
\exp (\alpha \ln (x)) = \exp \left(\sum_ {k = 1} ^ {\alpha} \ln (x)\right) = \prod_ {k = 1} ^ {\alpha} \exp (\ln (x)) = \prod_ {k = 1} ^ {\alpha} x = \underbrace {x \times \cdots \times x} _ {\alpha \text {   fois }}.
$$

La définition que l'on a donnée de la fonction puissance d'exposant réel est donc bien cohérente dans le cas $\mathrm { d } '$ un exposant o: entier avec la définition des fonctions polynomiales $x \mapsto x ^ { \alpha }$ . On remarquera toutefois que cette définition ne donne un sens à $x ^ { \alpha }$ que pour x strictement positif alors que la définition par récurrence des fonctions polynomiales $x \mapsto x ^ { \alpha }$ donne un sens à $x ^ { \alpha }$ pour tout réel x. On peut vérifier que cette définition est également cohérente avec la définition des fonctions puissances d'exposant rationnel donnée à la page 662. 

PROPOSITION 14.8
✗ Pour $\alpha \in R^{*}$ , la fonction fonction puissance d'exposant $\alpha$ est une application continue sur ]0, +∞[ et strictement monotone (croissante si $\alpha > 0$ et décroissante si $\alpha < 0$ ).
✗ Elle est dérivable sur ]0, +∞[ de dérivée : x ∈]0, +∞[ ↦ α x^α - 1.
✗ On a $\lim_{x \to +\infty} x^{\alpha} = \left\{\begin{array}{ll}0 & si \alpha < 0 \\1 & si \alpha = 0 \\+\infty & si \alpha > 0\end{array}\right.$ et $\lim_{x \to 0^{+}} x^{\alpha} = \left\{\begin{array}{ll}+\infty & si \alpha < 0 \\1 & si \alpha = 0 \\0 & si \alpha > 0\end{array}\right.$ 

Démonstration $\trianglerighteq$ Les fonctions exponentielle et logarithme sont continues sur lR et $\mathbb { R } _ { + } ^ { * }$ respectivement . La fonction puissance est continue en tant que composée des deux applications $x \in \mathbb { R } _ { + } ^ { * } \mapsto \alpha \ln ( x ) \in \mathbb { R }$ et $\boldsymbol { y } \in \mathbb { R } \mapsto \mathrm { e } ^ { \boldsymbol { y } }$ qui sont continues sur leur ensemble de définition (voir la proposition 1 3 . 1 9 page 623) . 

[:'. <sub>Les</sub> <sub>fonctions</sub> <sub>exponentielle</sub> <sub>et</sub> <sub>logarithme</sub> <sub>sont</sub> <sub>croissantes.</sub> <sub>Si</sub> $\alpha > 0$ la fonction puissance d'exposant $\alpha$ est croissante en tant que composée de 2 appli cations croissantes (voir la proposition 1 3 . 5 page 593) . Si $\alpha < 0$ la fonction puissance d'exposant a est décroissante en tant que composée d'une application décroissante et d'une application croissante. 

$\trianglerighteq$ Les fonctions exponentielle et logarithme sont dérivables sur IR et $\mathbb { R } _ { + } ^ { * }$ respectivement. La fonction puissance est donc dérivable en tant que composée de deux applications $x \in \mathbb { R } _ { + } ^ { * } \mapsto \alpha \ln ( x ) \in \mathbb { R }$ et $\boldsymbol { y } \in \mathbb { R } \mapsto \mathrm { e } ^ { \boldsymbol { y } }$ , voir la proposition 1 6 . 4 page 754. De plus, pour $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
\left(x ^ {\alpha}\right) ^ {\prime} = \left(\exp (\alpha \ln (x))\right) ^ {\prime} = \frac {\alpha}{x} \exp (\alpha \ln (x)).
$$

$$
\mathrm{Or} \frac {1}{x} = \frac {1}{\exp (\ln (x))} = \exp (- \ln (x)) \mathrm{d} ^ {\prime} \mathrm{o} \dot {\mathrm{u}}
$$

$$
\left(x ^ {\alpha}\right) ^ {\prime} = \alpha \exp (- \ln (x)) \times \exp (\alpha \ln (x)) = \alpha \exp ((\alpha - 1) \ln (x)) = \alpha x ^ {\alpha - 1}.
$$

[> Pour tout $\alpha \in \mathbb { R }$ et pour tout $x \in \mathbb { R } _ { + } ^ { * }$ on a $x ^ { \alpha } = \mathrm { e } ^ { \alpha \ln ( x ) }$ . Les résultats concernant les limites se déduisent de manière directe des limites en -o et +o des fonctions logarithme et exponentielle (voir les propositions 14 .4 et 1 4 . 7) . 

Remarque On observera que les propriétés de la fonction puissance d'exposant réel données à la proposition 14.8 généralisent les propriétés $\twoheadleftarrow$ bien connues de la fonction puissance d 'exposant entier. 

<sub>EXERCICE</sub> 8 <sub>Soient</sub> I <sub>un</sub> <sub>intervalle</sub> <sub>et</sub> $u ,$ v deux applications dérivables sur I. On suppose que u ne prend que des valeurs strictement positives sur I. 1 Montrer que l'application f définie sur I par $x \in I \mapsto ( u ( x ) ) ^ { \upsilon ( x ) }$ est dérivable sur I, puis calculer sa dérivée. 

2 Étudier la fonction $g : x \mapsto x ^ { 1 / x }$ 

PROPOSITION 14.9 Pour $x \in \mathbb{R}_+^*$ et $(\alpha, \beta) \in \mathbb{R}^2$ on a les relations suivantes :  
1. $x^{\alpha + \beta} = x^{\alpha} x^{\beta}$ ;  
2. $x^{-\alpha} = \frac{1}{x^{\alpha}} = \left(\frac{1}{x}\right)^{\alpha}$ ;  
3. $x^{\alpha - \beta} = \frac{x^{\alpha}}{x^{\beta}}$ ;  
4. $x^{\alpha \beta} = (x^{\alpha})^{\beta} = (x^{\beta})^{\alpha}$ . 

Démonstration Ces relations se démontrent en utilisant les propriétés de la fonction exponentielle données à la proposition 14.6. Vérifions la première relation ; pour $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ et $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ , on a 

$$
\begin{array}{c} x ^ {\alpha + \beta} = \mathrm{e} ^ {(\alpha + \beta) \ln (x)} = \mathrm{e} ^ {\alpha \ln (x) + \beta \ln (x)} = \mathrm{e} ^ {\alpha \ln (x)} \mathrm{e} ^ {\beta \ln (x)} \\ = \left(\mathrm{e} ^ {\ln (x)}\right) ^ {\alpha} \left(\mathrm{e} ^ {\ln (x)}\right) ^ {\beta} = x ^ {\alpha} x ^ {\beta}. \end{array}
$$

Les autres relations se démontrent d'une manière analogue et sont laissées en exercice. □ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/2f1204c55cbc0fe404448cad8f5320942d6546d63a8a610edfceab0dc18bbd7c.jpg)



Fig. 8 Représentation graphique des fonctions puissances d'ex posant suivant la valeur de


EXERCICE 9 <sub>Il</sub> <sub>y</sub> <sub>a</sub> <sub>manifestement</sub> <sub>une</sub> <sub>erreur</sub> <sub>dans</sub> <sub>le</sub> <sub>calcul</sub> <sub>suivant.</sub> diquer où est commise l'erreur. 

$$
- 1 = (- 1) ^ {1} = (- 1) ^ {2 \frac {1}{2}} = ((- 1) ^ {2}) ^ {\frac {1}{2}} = 1 ^ {\frac {1}{2}} = 1.
$$

Remarque Pour tout $\alpha \in \mathbb { R } ^ { \ast }$ , les applications $x \in \mathbb { R } _ { + } ^ { * } \mapsto x ^ { \alpha } \in \mathbb { R } _ { + } ^ { * }$ et $x \in \mathbb { R } _ { + } ^ { * } \mapsto x ^ { \frac { 1 } { \alpha } } \in \mathbb { R } _ { + } ^ { * }$ sont bijections réciproques l'une de l'autre. 


14.5 Comparaison locale des fonctions logarithme, exponentielle et puissances


<table><tr><td>PROPOSITION 14.10 Pour tout <eq>(\alpha, \beta) \in \mathbb{R} \times \mathbb{R}_{+}^{*}</eq>, on a<eq>\lim_{x \to +\infty} \frac{(\ln(x))^{\alpha}}{x^{\beta}} = 0</eq> et <eq>\lim_{x \to 0^{+}} x^{\beta} |\ln(x)|^{\alpha} = 0.</eq></td></tr></table>

Démonstration Remarquons que pour $\alpha \in \mathbb { R } ^ { - }$ on a 

$$
\frac {(\ln (x)) ^ {\alpha}}{x ^ {\beta}} = \frac {1}{x ^ {\beta} (\ln (x)) ^ {| \alpha |}}
$$

et, puisque $\beta > 0$ et $\left| \alpha \right| \geqslant 0$ on a lim $x ^ { \beta } ~ ( \ln ( x ) ) ^ { \left| \alpha \right| } = + \infty$ . Cela implique que x->+o $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } ( \ln ( x ) ) ^ { \alpha } / x ^ { \beta } = 0 . } \end{array}$ 

: Supposons que $( \alpha , \beta ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R } _ { + } ^ { * }$ . Pour tout $x \in ] 1 , + \infty [$ on a 

$$
\frac {(\ln (x)) ^ {\alpha}}{x ^ {\beta}} = \left(\frac {\ln (x)}{x ^ {\beta / \alpha}}\right) ^ {\alpha} = \left(\frac {\frac {\alpha}{\beta} \ln (x ^ {\beta / \alpha})}{x ^ {\beta / \alpha}}\right) ^ {\alpha} = \left(\frac {\alpha}{\beta}\right) ^ {\alpha} \left(\frac {\ln (x ^ {\beta / \alpha})}{x ^ {\beta / \alpha}}\right) ^ {\alpha}
$$

Puisque $\beta / \alpha > 0$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } x ^ { \beta / \alpha } = + \infty } \end{array}$ . D 'après la proposition 1 3 . 14, page 612, on en déduit que 

$$
\lim _ {x \to + \infty} \frac {\ln (x ^ {\beta / \alpha})}{x ^ {\beta / \alpha}} = \lim _ {t \to + \infty} \frac {\ln (t)}{t} = 0
$$

puis que 

$$
\lim _ {x \rightarrow + \infty} \frac {(\ln (x)) ^ {\alpha}}{x ^ {\beta}} = \left(\frac {\alpha}{\beta}\right) ^ {\alpha} \lim _ {y \rightarrow 0} y ^ {\alpha}.
$$

On conclut en utilisant la proposition 1 4 . 8 que lim $\scriptstyle 1 _ { x \to + \infty } ( \ln ( x ) ) ^ { \alpha } / x ^ { \beta } = 0$ 

En efectuant le changement de variable $t = 1 / x$ et en utilisant la proposition 1 3 . 1 4 , page 6 1 2 , on obtient 

$$
\begin{array}{c} \lim _ {x \to 0 ^ {+}} x ^ {\beta} | \ln (x) | ^ {\alpha} = \lim _ {t \to + \infty} (\frac {1}{t}) ^ {\beta} | \ln (\frac {1}{t}) | ^ {\alpha} = \lim _ {t \to + \infty} \frac {1}{t ^ {\beta}} | - \ln (t) | ^ {\alpha} \\ = \lim _ {t \to + \infty} \frac {| \ln (t) | ^ {\alpha}}{t ^ {\beta}} = \lim _ {t \to + \infty} \frac {(\ln (t)) ^ {\alpha}}{t ^ {\beta}}. \end{array}
$$

On conclut en utilisant la première partie de la démonstration 

On dit que les puissances du logarithme sont dominées par les puissances d'ex posant strictement positif en +o et en O . 

PROPOSITION 1 4. 1 1 <sub>Pour</sub> <sub>tout</sub> $( \alpha , \beta ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R }$ , on a 

$$
\lim _ {x \to + \infty} \frac {\mathrm{e} ^ {\alpha x}}{x ^ {\beta}} = + \infty \qquad e t \qquad \lim _ {x \to - \infty} | x | ^ {\beta} \mathrm{e} ^ {\alpha x} = 0.
$$

<sub>Démonstration</sub> ['.: <sub>En</sub> <sub>efectuant</sub> <sub>le</sub> <sub>changement</sub> <sub>de</sub> <sub>variable</sub> $t = \mathrm { e } ^ { x }$ , on obtient $\mathrm { e } ^ { \alpha x } = t ^ { \alpha } , x ^ { \beta } = ( \ln ( t ) ) ^ { \beta }$ et 

$$
\lim _ {x \rightarrow + \infty} \frac {\mathrm{e} ^ {\alpha x}}{x ^ {\beta}} = \lim _ {t \rightarrow + \infty} \frac {t ^ {\alpha}}{(\ln (t)) ^ {\beta}} = \lim _ {t \rightarrow + \infty} \frac {1}{\frac {(\ln (t)) ^ {\beta}}{t ^ {\alpha}}} = + \infty ,
$$

puisque la fonction $t \in ] 1 , + \infty [ \mapsto ( \ln ( t ) ) ^ { \beta } / t ^ { \alpha }$ est positive et admet , d'après <sub>la</sub> proposition 14. 1 0 , pour limite 0 en + o . 

En efectuant le changement de variable $t = - x \operatorname { e t }$ e n utilisant la premiè<sub>r</sub> partie de la démonstration, on obtient 

$$
\lim _ {x \to - \infty} | x | ^ {\beta} \mathrm{e} ^ {\alpha x} = \lim _ {t \to + \infty} | t | ^ {\beta} \mathrm{e} ^ {- \alpha t} = \lim _ {t \to + \infty} \frac {t ^ {\beta}}{\mathrm{e} ^ {\alpha t}} = \lim _ {t \to + \infty} \frac {1}{\frac {\mathrm{e} ^ {\alpha t}}{t ^ {\beta}}} = 0.
$$

On résume souvent la proposition 14. 1 1 en disant que les puissances d'expos<sub>ant</sub> strictement positif sont dominées par la fonction exponentielle en $\pm \infty$ 

## 14.6 <sub>Fonctions</sub> <sub>hyperboliques</sub>

Toute application f définie sur � peut être décomposée de manière unique en une somme de fonctions, l'une paire, l'autre impaire. En efet, pour tout $x \in \mathbb { R }$ on peut écrire $f ( x ) = f _ { p } ( x ) + f _ { i } ( x )$ où 

$$
f _ {p}: x \in \mathbb {R} \longmapsto \frac {f (x) + f (- x)}{2} \quad \text { et } \quad f _ {i}: x \in \mathbb {R} \longmapsto \frac {f (x) - f (- x)}{2}.
$$

On vérifie sans dificulté que $f _ { p }$ est une fonction paire et que $f _ { i }$ est une fonction impaire et on montre que cette décomposition est unique. 

On appelle fonction sinus hyperbolique la partie impaire de la fonction exponentielle et fonction cosinus hyperbolique la partie paire. On appelle fonction tangente hyperbolique le quotient de la fonction sinus hyperbolique par la fonction cosinus hyperbolique. La proposition suivante est alors évidente. 

## PROPOSITION 14.12

)< La fonction sinus hyperbolique notée s h o u sinh vérifie 

$$
\forall x \in \mathbb {R} \qquad \operatorname{sh} (x) = \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{2}.
$$

)< La fonction cosinus hyperbolique notée ch ou cosh vérifie 

$$
\forall x \in \mathbb {R} \qquad \operatorname{ch} (x) = \frac {\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}{2}.
$$

)< La fonction tangente hyperbolique notée th ou tanh vérifie 

$$
\forall x \in \mathbb {R} \quad \operatorname{th} (x) = \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}.
$$

Remarque Par abus de notation on écrit souvent sh $x ,$ ch x et th x ce que l'on devrait écrire sh(x) , ch (x) et th(x). 

## PROPOSITION 14.13

X L a fonction sinus hyperbolique est une application définie sur JR, continue, strictement croissante, impaire, dérivable sur lR de dérivée la fonction cosinus hyperbolique. Son image est R 

X La fonction cosinus hyperbolique est une application définie sur JR, continue, paire, dérivable sur lR de dérivée la fonction sinus hyperbolique. Son image est [1 , +o[. 

La fonction tangente hyperbolique est une application définie sur $\mathbb { R } ,$ continue, impaire, dérivable sur lR de dérivée l 'application $x \in \mathbb { R } \mapsto 1 - \operatorname { t h } ^ { 2 } ( x )$ Son image est ] - 1 , 1[. 

Démonstration Ces propriétés se démontrent en utilisant les propriétés de la fonction exponentielle. Intéressons-nous à la fonction tangente hyperbolique , l'étude des fonctions sinus e t cosinus hyperboliques est laissée e n exercice. La fonction tangente hyperbolique est définie par 

$$
\forall x \in \mathbb {R} \quad \operatorname{th} (x) = \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}.
$$

['.: La fonction exponentielle étant continue sur lR et ne s'annulant pas, on déduit de la proposition 1 3 . 1 8 , page que th est continue sur R Elle est impair puisque pour tout $x \in \mathbb { R }$ , 

$$
\operatorname{th} (- x) = \frac {\mathrm{e} ^ {- x} - \mathrm{e} ^ {x}}{\mathrm{e} ^ {- x} + \mathrm{e} ^ {x}} = - \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}} = - \operatorname{th} (x).
$$

['.:Pour tout $x \in \mathbb { R } ,$ on a 

$$
\operatorname{th} (x) = \frac {1 - \mathrm{e} ^ {- 2 x}}{1 + \mathrm{e} ^ {- 2 x}} = \frac {\mathrm{e} ^ {2 x} - 1}{\mathrm{e} ^ {2 x} + 1}.
$$

Puisque pour tout $x \in \mathbb { R }$ on a $\mathrm { e } ^ { - 2 x } \geqslant 0$ , on en déduit que $1 - \mathsf { e } ^ { - 2 x } \leqslant 1$ et que $\begin{array} { r } { 0 \leqslant \frac { 1 } { 1 + \mathrm { e } ^ { - 2 x } } \leqslant 1 } \end{array}$ . Il en résulte que th $( x ) \leqslant 1$ pour tout $x \in \mathbb { R }$ Par ailleurs , puisque pour tout $x \in \mathbb { R }$ on aü $\leqslant \mathsf { e } ^ { 2 x }$ , on en déduit que $- 1 \leqslant \mathsf { e } ^ { 2 x } - 1$ et $\begin{array} { r } { 0 \leqslant \frac { 1 } { \mathtt { e } ^ { 2 x } + 1 } \leqslant 1 } \end{array}$ . Il en résulte que pour tout $x \in \mathbb { R }$ on a $\operatorname { t h } ( x ) \geqslant - 1$ 

$x \in \mathbb { R }$ 

$$
\left(\operatorname{th} (x)\right) ^ {\prime} = \left(\frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}\right) ^ {\prime} = \frac {\left(\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}\right) \left(\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}\right) - \left(\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}\right) \left(\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}\right)}{\left(\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}\right) ^ {2}}.
$$

Après simplification, il vient 

$$
\left(\operatorname{th} (x)\right) ^ {\prime} = 1 + \frac {\left(\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}\right) ^ {2}}{\left(\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}\right) ^ {2}} = 1 - \operatorname{th} ^ {2} (x)
$$

ou encore $( \operatorname { t h } ( x ) ) ^ { \prime } = { \frac { 4 } { ( \mathrm { e } ^ { x } + \mathrm { e } ^ { - x } ) ^ { 2 } } } = { \frac { 1 } { \mathrm { c h } ^ { 2 } ( x ) } } .$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/1a58e64ea930bd6e0cfbf24e295b4ba22f787807962b89f159e45a172723a995.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/e6da1fdcc1dc2f0810b903a182a3b3f18e0883f1732198f220bac22a502833d9.jpg)



Fig. 9 Représentation graphique des fonctions sinus hyperbo lique et cosinus hyperbolique.


## Remarques

1. On peut également exprimer la dérivée de la fonction tangente hyperbolique de la manière suivante : $\mathbf { \dot { \bar { \rho } } } \mathbf { ( t h } ( x ) \mathbf { \rho } ) ^ { \prime } = 1 / \mathbf { c h } ^ { 2 } ( x )$ pour tout $x \in \mathbb { R }$ 

On vérifie facilement à partir de l'expression des fonctions hyperboliques à 

$$
\operatorname{sh} (0) = 0, \qquad \operatorname{ch} (0) = 1, \qquad \operatorname{th} (0) = 0.
$$

3. On vérifie également que 

$$
\lim _ {x \to - \infty} \operatorname{sh} (x) = - \infty , \quad \lim _ {x \to - \infty} \operatorname{ch} (x) = + \infty , \quad \lim _ {x \to - \infty} \operatorname{th} (x) = - 1,
$$

et que 

$$
\lim _ {x \to + \infty} \operatorname{sh} (x) = + \infty , \quad \lim _ {x \to + \infty} \operatorname{ch} (x) = + \infty , \quad \lim _ {x \to + \infty} \operatorname{th} (x) = 1.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/c41b05a71897451b402fedde37913758b268eaf2f29e411bcdeb8d7257d6905c.jpg)



Fig. 10 Représentation graphique de la fonction tangente hyperbolique


On peut regrouper les résultats précédents sous forme de tableaux 

- Fonction sinus hyperbolique : 

<table><tr><td><eq>x</eq></td><td><eq>-\infty</eq></td><td colspan="3">0</td><td><eq>+\infty</eq></td></tr><tr><td><eq>\text{sh}&#x27;(x)</eq></td><td><eq>+\infty</eq></td><td>+</td><td>1</td><td>+</td><td><eq>+\infty</eq></td></tr><tr><td rowspan="3"><eq>\text{sh}(x)</eq></td><td></td><td></td><td></td><td></td><td><eq>+\infty</eq></td></tr><tr><td></td><td></td><td>0</td><td></td><td></td></tr><tr><td><eq>-\infty</eq></td><td></td><td></td><td></td><td></td></tr></table>

- Fonction cosinus hyperbolique 

<table><tr><td><eq>x</eq></td><td><eq>-\infty</eq></td><td colspan="3">0</td><td><eq>+\infty</eq></td></tr><tr><td><eq>\text{ch}&#x27;(x)</eq></td><td><eq>-\infty</eq></td><td>-</td><td>0</td><td>+</td><td><eq>+\infty</eq></td></tr><tr><td rowspan="2"><eq>\text{ch}(x)</eq></td><td><eq>+\infty</eq></td><td></td><td></td><td></td><td><eq>+\infty</eq></td></tr><tr><td></td><td colspan="3">1</td><td></td></tr></table>

- Fonction tangente hyperbolique : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/673c29fa0ee102e7a514a1436502f25943f31e7c9ba1739f353eeb1181394778.jpg)


EXERCICE 10 Montrer que pour tout $n \in \mathbb { N }$ et pour tout $x \in \mathbb { R }$ on a 

$$
\left(\frac {1 + \operatorname{th} (x)}{1 - \operatorname{th} (x)}\right) ^ {n} = \frac {1 + \operatorname{th} (n x)}{1 - \operatorname{th} (n x)}.
$$

PROPOSITION 14.14 Pour tout réel $x$ , on a $\operatorname{ch}(x) + \operatorname{sh}(x) = \mathrm{e}^x$ , $\operatorname{ch}(x) - \operatorname{sh}(x) = \mathrm{e}^{-x}$ , $\operatorname{ch}^2(x) - \operatorname{sh}^2(x) = 1$ . 

Démonstration Ces formules se démontrent par un simple calcul utilisant les expressions des fonctions hyperboliques à l'aide de la fonction exponentielle données à la proposition 1 4 . 1 2 . 0 

PROPOSITION 14.15 (Formules d'addition)
Pour tout $(x,y)\in\mathbb{R}^{2}$ , on a les relations suivantes :
✗ ch $(x+y)=\text{ch}(x)\text{ch}(y)+\text{sh}(x)\text{sh}(y)$ ✗ ch $(x-y)=\text{ch}(x)\text{ch}(y)-\text{sh}(x)\text{sh}(y)$ ✗ sh $(x+y)=\text{sh}(x)\text{ch}(y)+\text{ch}(x)\text{sh}(y)$ ✗ sh $(x-y)=\text{sh}(x)\text{ch}(y)-\text{ch}(x)\text{sh}(y)$ ✗ th $(x+y)=\frac{\text{th}(x)+\text{th}(y)}{1+\text{th}(x)\text{th}(y)}$ ✗ th $(x-y)=\frac{\text{th}(x)-\text{th}(y)}{1-\text{th}(x)\text{th}(y)}$ 

Démonstration Ces formules se démontrent par un simple calcul utilisant les expressions des fonctions hyperboliques à l'aide de la fonction exponentielle données à la proposition 14. 12. Montrons la première relation 

$$
\operatorname{ch} (x + y) = \operatorname{ch} (x) \operatorname{ch} (y) + \operatorname{sh} (x) \operatorname{sh} (y)
$$

On obtient , en utilisant l'expression de cosinus hyperbolique et de sinus hyperbolique à l'aide de la fonction exponentielle, puis en développant 

$$
\begin{array}{r c l} \operatorname{ch} (x) \operatorname{ch} (y) + \operatorname{sh} (x) \operatorname{sh} (y) & = & \frac {1}{4} \left(\left(\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}\right) \left(\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}\right) \right. \\ & & \left. + \left(\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}\right) \left(\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}\right)\right) \\ & = & \frac {1}{4} \left(2 \mathrm{e} ^ {x} \mathrm{e} ^ {y} + 2 \mathrm{e} ^ {- x} \mathrm{e} ^ {- y}\right) = \frac {1}{2} \left(\mathrm{e} ^ {x + y} + \mathrm{e} ^ {- (x + y)}\right) \\ & = & \operatorname{ch} (x + y). \end{array}
$$

Les autres relations sont à démontrer en exercice sur le même modèle. 

```txt
COROLLAIRE 14.1 (Formules de duplication)
Pour tout réel x, on a
✗ ch(2x) = ch²(x) + sh²(x)
✗ sh(2x) = 2 sh(x) ch(x)
✗ th(2x) = 2 th(x) / 1 + th²(x) 
```

Les formules suivantes se déduisent des formules d'addition données à la proposition 14. 1 5 . 

$$
\mathbf {x} \operatorname{sh} (x) \operatorname{sh} (y) = \frac {1}{2} \big (\operatorname{ch} (x + y) - \operatorname{ch} (x - y) \big)
$$

$$
\times \operatorname{ch} (x) \operatorname{ch} (y) = \frac {1}{2} \left(\operatorname{ch} (x + y) + \operatorname{ch} (x - y)\right)
$$

$$
\mathbf {x} \operatorname{sh} (x) \operatorname{ch} (y) = \frac {1}{2} \big (\operatorname{sh} (x + y) + \operatorname{sh} (x - y) \big)
$$

On a aussi les formules de factorisation suivantes : 

$$
\times \operatorname{sh} (x) + \operatorname{sh} (y) = 2 \operatorname{sh} \left(\frac {1}{2} (x + y)\right) \operatorname{ch} \left(\frac {1}{2} (x - y)\right)
$$

$$
\mathbf {X} \operatorname{sh} (x) - \operatorname{sh} (y) = 2 \operatorname{ch} \left(\frac {1}{2} (x + y)\right) \operatorname{sh} \left(\frac {1}{2} (x - y)\right)
$$

$$
\mathbf {x} \operatorname{ch} (x) + \operatorname{ch} (y) = 2 \operatorname{ch} \left(\frac {1}{2} (x + y)\right) \operatorname{ch} \left(\frac {1}{2} (x - y)\right)
$$

$$
\mathbf {X} \operatorname{ch} (x) - \operatorname{ch} (y) = 2 \operatorname{sh} \left(\frac {1}{2} (x + y)\right) \operatorname{sh} \left(\frac {1}{2} (x - y)\right)
$$

$$
\times \operatorname{th} (x) + \operatorname{th} (y) = \frac {\operatorname{sh} (x + y)}{\operatorname{ch} (x) \operatorname{ch} (y)}
$$

$$
\mathbf {x} \operatorname{th} (x) - \operatorname{th} (y) = \frac {\operatorname{sh} (x - y)}{\operatorname{ch} (x) \operatorname{ch} (y)}
$$

## Remarques

1. On comparera les relations concernant les fonctions hyperboliques à celles ( 1 ) 1 c . <sup>.</sup> . concernant es i onct10ns tngonométnques 

2. On déduit de la relation $\mathrm { c h } ^ { 2 } ( x ) - \mathrm { s h } ^ { 2 } ( x ) = 1$ que l'hyperbole d'équatio<sub>n</sub> $x ^ { 2 } / a ^ { 2 } - y ^ { 2 } / b ^ { 2 } = 1 \ \mathrm { ~ } ( a , b \in \mathbb { R } _ { + } ^ { * } )$ admet pour représentation paramétrique<sup><</sup>'s<sup>J</sup> 

$$
\left\{ \begin{array}{r c l} x & = & \varepsilon a \operatorname{ch} (t) \\ y & = & b \operatorname{sh} (t) \end{array} \right. \qquad (\varepsilon , t) \in \{- 1, 1 \} \times \mathbb {R}
$$

ce qui explique le terminologie « fon ctions hyperboliques $\gg$ . 

EXERCICE 11 On appelle fon ction co-tangente hyperbolique le quotien<sub>t</sub> de la fonction cosinus hyperbolique par la fonction sinus hyperbolique. Étudier cette fonction. 

## 14. 7 Fonctions circulaires réciproques

## 14.7.1 La fonction arc-sinus

La fonction sinus est continue et strictement croissante sur $\textstyle \left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ . L'image de l 'intervalle $[ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ est $[ - 1 , 1 ]$ . La fonction sinus réalise donc une bijection de $[ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ dans $[ - 1 , 1 ]$ . On appelle fonction arc-sinus et on note arcsin ou $\sin ^ { - 1 }$ la bijection réciproque de l'application sinus sur $\left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ 

D ' après l a proposition 14 . 1 , l a fonction arc-sinus est continue et strictement croissante sur $[ - 1 , 1 ]$ , d'image $\left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ . On a 

$$
\forall x \in [ - \frac {\pi}{2}, \frac {\pi}{2} ] \qquad \arcsin (\sin (x)) = x
$$

et 

$$
\forall y \in [ - 1, 1 ] \quad \sin (\arcsin (y)) = y.
$$

De plus 

$$
\forall x \in [ - \frac {\pi}{2}, \frac {\pi}{2} ] \quad \forall y \in [ - 1, 1 ] \quad (\sin (x) = y \iff x = \arcsin (y)).
$$

On a ainsi 

<table><tr><td>sin(0) = 0</td><td>arcsin(0) = 0</td></tr><tr><td>sin(π/6) = 1/2</td><td>arcsin(1/2) = π/6</td></tr><tr><td>sin(π/4) = 1/√2</td><td>arcsin(1/√2) = π/4</td></tr><tr><td>sin(π/3) = √3/2</td><td>arcsin(√3/2) = π/3</td></tr><tr><td>sin(π/2) = 1</td><td>arcsin(1) = π/2</td></tr></table>

Par ailleurs , puisque la fonction sinus est impaire, la fonction arc-sinus est elle 1 • • • aussi 1mpa!fe 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/3e2e1ce83e7e88dfe458dc678b05a1d6503977da46ade6e55429a3082b5406e5.jpg)



Fig. 11 Représentation graphique des fonctions sinus et arc-sinus.


Remarque La fonction sinus est continue et strictement monotone sur chaque intervalle $\begin{array} { r } { [ n \pi - \frac { \pi } { 2 } , n \pi + \frac { \pi } { 2 } ] , n \in \mathbb { Z } . } \end{array}$ . Elle admet donc une bijection réciproque pour chacun de ces intervalles. Attention, pour $n \in \mathbb { Z } ^ { * }$ , la fonction arc-sinus n'est pas la bijection réciproque de la fonction sinus sur $\begin{array} { r } { [ n \pi - \frac { \pi } { 2 } , n \pi + \frac { \pi } { 2 } ] } \end{array}$ . On peut montrer que la bijection réciproque de la fonction sinus sur l 'intervalle $\textstyle { \left[ n \pi - { \frac { \pi } { 2 } } , n \pi + { \frac { \pi } { 2 } } \right] } , n \in \mathbb { Z } ^ { * }$ est l 'application 

$$
x \in [ - 1, 1 ] \longmapsto n \pi + (- 1) ^ {n} \arcsin (x).
$$

La relation arcsin $( \sin ( x ) ) = x { \mathrm { ~ n ' e s t } }$ vraie que si $x \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ . On se gardera de faire des simplifications trop rapides Si $x \notin [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ , on utilise la périodicité de la fonction sinus pour se ramener à l'intervalle $\textstyle \left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ . Par exemple, 

$$
\arcsin (\sin (\frac {3 \pi}{2})) = \arcsin (\sin (- \frac {\pi}{2})) = - \frac {\pi}{2}.
$$

Par contre pour tout $x \in [ - 1 , 1 ]$ on a sin (arcsin(x) ) x. 

EXERCICE 1 2 Il a été établi dans l'exercice 2 , page 662, que l'application $f : x \in \left] 0 , { \frac { \pi } { 2 } } \right[ \mapsto 1 / \sin ( x )$ est une bijection de $| 0 , { \frac { \pi } { 2 } } |$ [ dans $\scriptstyle | 1 , + \infty |$ [ . Exprimer la bijection réciproque $f ^ { - 1 }$ l'aide de la fonction arc-sinus. 

PROPOSITION 14. 1 6 La fonction arc-sinus est dérivable sur $] - 1 , 1 [$ de dé- rivée l 'application 

$$
x \in ] - 1, 1 [ \longmapsto \frac {1}{\sqrt {1 - x ^ {2}}}.
$$

Démonstration D’après la proposition 14.2, puisque sinus est dérivable et que cette dérivée ne s’annule pas sur $\begin{array} { r } { \mathrm { ~ l ~ - ~ } \frac { \pi } { 2 } , \frac { \pi } { 2 } [ , } \end{array}$ la fonction arc-sinus est dérivable sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et on a pour tout $x \in ] - { \bar { 1 } } , { \bar { 1 } } [ .$ 

$$
\left(\arcsin (x)\right) ^ {\prime} = \frac {1}{\cos (\arcsin (x))}.
$$

On remarquera que sinus est de dérivée nulle en $\begin{array} { l } { { \frac { \pi } { 2 } } \mathrm { ~ e t ~ } - { \frac { \pi } { 2 } } } \end{array}$ 

Pour $\begin{array} { r } { y \in ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ . } \end{array}$ , on $\mathtt { a } \cos ( y ) > 0$ et d’après la relation $\cos ^ { 2 } ( y ) + \sin ^ { 2 } ( y ) = 1$ 1 on en déduit que cos $( y ) = + \sqrt { 1 - \sin ^ { 2 } ( y ) }$ . Puisque pour tout $x \in ] - 1 , 1 [$ on a $\begin{array} { r } { y = \arcsin ( x ) \in ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ } \end{array}$ , on obtient 

$$
\cos (\arcsin (x)) = \sqrt {1 - \sin^ {2} (\arcsin (x))} = \sqrt {1 - x ^ {2}}.
$$

On peut conclure que pour tout $x \in ] - 1 , 1 [ ,$ , on a ${ \bigl ( } \arcsin ( x ) { \bigr ) } ^ { \prime } = { \frac { 1 } { \sqrt { 1 - x ^ { 2 } } } } .$ · D 

Exemple Montrons que pour tout $x \in [ - 1 , 1 ]$ on a 

$$
\cos^ {2} \left(\frac {1}{2} \arcsin (x)\right) = \frac {1}{2} \left(1 + \sqrt {1 - x ^ {2}}\right).
$$

Une première méthode consiste à utiliser l’identité $\begin{array} { r } { \cos ^ { 2 } ( \theta ) = \frac { 1 } { 2 } \left( 1 + \cos 2 \theta \right) } \end{array}$ qui permet dans un premier temps d’établir que 

$$
\cos^ {2} \left(\frac {1}{2} \arcsin (x)\right) = \frac {1}{2} \left(1 + \cos (\arcsin (x))\right).
$$

Puisque pour tout $x \in [ - 1 , 1 ]$ on a arcsin $( x ) \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ |, le réel cos(arcsin(x)) est positif et d’après la relatior $\cos ^ { 2 } ( \theta ) + \sin ^ { 2 } ( \theta ) = { \overset { \cdot } { 1 } }$ , on obtient 

$$
\cos (\arcsin (x)) = \sqrt {1 - \sin^ {2} (\arcsin (x))} = \sqrt {1 - x ^ {2}}
$$

ce qui permet d’établir l’égalité. 

Une seconde méthode consiste à considérer les fonctions 

$$
f: x \in [ - 1, 1 ] \longmapsto \cos^ {2} \left(\frac {1}{2} \arcsin (x)\right) \quad \text {et} \quad g: x \in [ - 1, 1 ] \longmapsto \frac {1}{2} \left(1 + \sqrt {1 - x ^ {2}}\right).
$$

Ces deux fonctions sont continues et dérivables sur $] - 1 , 1 [ .$ . Pour tout $x \in ] - 1$ , 1[ on a 

$$
g ^ {\prime} (x) = \frac {1}{2} \left(- 2 x \frac {1}{2 \sqrt {1 - x ^ {2}}}\right) = - \frac {x}{2 \sqrt {1 - x ^ {2}}}
$$

et 

$$
\begin{array}{r l} & f ^ {\prime} (x) = \left(\frac {1}{2} \arcsin (x)\right) ^ {\prime} \left(- 2 \sin \left(\frac {1}{2} \arcsin (x)\right) \cos \left(\frac {1}{2} \arcsin (x)\right)\right) \\ & \qquad = - \frac {1}{2 \sqrt {1 - x ^ {2}}} \sin \left(2 \left(\frac {1}{2} \arcsin (x)\right)\right) = - \frac {x}{2 \sqrt {1 - x ^ {2}}}. \end{array}
$$

Puisque $f$ et g sont continues sur $[ - 1 , 1 ]$ et admettent la même dérivée sur $| - 1 , 1 |$ , on en $\mathrm { d } \mathrm { e } \mathrm { d } \mathrm { u i t } ^ { ( 2 0 ) }$ que ces deux fonctions sont égales à une constante près, i.e. qu’il existe $C \in \mathbb { R }$ tel que pour tout $x \in [ - 1 , 1 ]$ 

$$
f (x) = g (x) + C.
$$

Pour $x = 0$ on a $f ( 0 ) = 1$ et $g ( 0 ) = 1$ donc $C = 0$ et les deux fonctions $f$ et $g$ sont égales sur $[ - 1 , 1 ]$ 

EXERCICE 13 É $f$ définie par $f ( x ) = \arcsin \left( { \frac { 2 x } { 1 + x ^ { 2 } } } \right)$ 

## fonction arc-cosinus

La fonction cosinus est continue et strictement décroissante sur $[ 0 , \pi ]$ . L'image de l’intervalle $[ 0 , \pi ]$ est [-1, 1]. La fonction cosinus réalise donc une bijection de $[ 0 , \pi ]$ dans $[ - 1 , 1 ]$ fonction arc-cosinus $\cos ^ { - 1 }$ la bijection réciproque de l’application cosinus sur $[ 0 , \pi ]$ 

D'après la proposition 14.1, la fonction arc-cosinus est continue et strictement décroissante sur $[ - 1 , 1 ]$ , d’image [0, π]. On a 

$$
\forall x \in [ 0, \pi ] \quad \arccos (\cos (x)) = x
$$

et 

$$
\forall y \in [ - 1, 1 ] \quad \cos (\arccos (y)) = y.
$$

De plus, 

$$
\forall x \in [ 0, \pi ] \quad \forall y \in [ - 1, 1 ] \quad (\cos (x) = y \iff x = \arccos (y)).
$$

On a ainsi 

<table><tr><td>cos(0) = 1</td><td>arccos(1) = 0</td></tr><tr><td>cos(π/6) = <eq>\sqrt{3}/2</eq></td><td>arccos(<eq>\sqrt{3}/2</eq>) = π/6</td></tr><tr><td>cos(π/4) = <eq>1/\sqrt{2}</eq></td><td>arccos(<eq>1/\sqrt{2}</eq>) = π/4</td></tr><tr><td>cos(π/3) = <eq>1/2</eq></td><td>arccos(<eq>1/2</eq>) = π/3</td></tr><tr><td>cos(π/2) = 0</td><td>arccos(0) = π/2</td></tr><tr><td>cos(5π/6) = <eq>-\sqrt{3}/2</eq></td><td>arccos(<eq>-\sqrt{3}/2</eq>) = 5π/6</td></tr><tr><td>cos(3π/4) = <eq>-1/\sqrt{2}</eq></td><td>arccos(<eq>-1/\sqrt{2}</eq>) = 3π/4</td></tr><tr><td>cos(2π/3) = <eq>-1/2</eq></td><td>arccos(<eq>-1/2</eq>) = 2π/3</td></tr><tr><td>cos(π) = -1</td><td>arccos(<eq>-1</eq>) = π</td></tr></table>

La relation arccos $( \cos ( x ) ) = x$ n’est vraie que si $x \in [ 0 , \pi ]$ . On se gardera de faire des simplifications hâtives! Si $x \notin [ 0 , \pi ]$ dera<sub>,</sub> la fonction cosinus pour se ramener à l’intervalle [0, π]. Par exemple, 

$$
\arccos \bigl (\cos (- \frac {\pi}{4}) \bigr) = \arccos \bigl (\cos (\frac {\pi}{4}) \bigr) = \frac {\pi}{4}.
$$

Par contre on a toujours cos $( \operatorname { a r c c o s } ( x ) ) = x$ lorsque ces quantités sont défi . e. $x \in [ - 1 , 1 ]$ 

P ROPOSITION 14 .17 La fonction arc-cosinus est dérivable sur $] - 1 , 1 [ \ d e$ dérivée l 'application 

$$
x \in ] - 1, 1 [ \longmapsto \frac {- 1}{\sqrt {1 - x ^ {2}}}.
$$

Démonstration D'après la proposition 14.2, puisque cosinus est dérivable sur $| 0 , \pi |$ et que sa dérivée ne s’annule pas sur $| 0 , \pi [ ,$ la fonction arc-cosinus est dérivable sur $| 0 , \pi |$ et pour tout $x \in ] - 1 , 1 [$ on a 

$$
\left(\arccos (x)\right) ^ {\prime} = \frac {1}{\cos^ {\prime} (\arccos (x))} = \frac {1}{- \sin (\arccos (x))}.
$$

On remarquera que cosinus est de dérivée nulle en π et -π. Pour $y \in ] 0 , \pi [ ,$ on a sin $( y ) > 0$ et d’après la relation $\cos ^ { 2 } ( y ) + \sin ^ { 2 } ( y ) = 1$ , on obtient que sin $( y ) = + \sqrt { 1 - \cos ^ { 2 } ( y ) }$ . On a donc 

$$
\sin (\arccos (x)) = \sqrt {1 - \cos^ {2} (\arccos (x))} = \sqrt {1 - x ^ {2}}.
$$

On en conclut que ${ \bigl ( } \operatorname { a r c c o s } ( x ) { \bigr ) } ^ { \prime } = - { \frac { 1 } { \sqrt { 1 - x ^ { 2 } } } }$ pour tout $x \in ] - 1 , 1 [ .$ 

PROPOSITION 14.18 Pour $x \in [ - 1 , 1 ] \ o n \ a : \operatorname { a r c c o s } ( x ) + \arcsin ( x ) = { \frac { \pi } { 2 } } .$ 

Démonstration $f : x \mapsto \operatorname { a r c c o s } ( x ) + \arcsin ( x )$ . Elle est définie et continue sur $[ - 1 , 1 ]$ car c’est la somme de deux fonctions continues sur [-1, 1]. Elle est dérivable sur ]–1, 1[ car les fonctions arc-sinus et arc-cosinus sont dérivables sur $] - 1 , 1 [$ . Pour $x \in ] - 1 , 1 [ ,$ on a 

$$
f ^ {\prime} (x) = (\arccos (x)) ^ {\prime} + (\arcsin (x)) ^ {\prime} = - \frac {1}{\sqrt {1 - x ^ {2}}} + \frac {1}{\sqrt {1 - x ^ {2}}} = 0.
$$

On en déduit ${ \mathsf { q u e } } ^ { ( 2 1 ) } \ f$ est constante sur $[ - 1 , 1 ]$ . Comme 

$$
f (0) = \arccos (0) + \arcsin (0) = \frac {\pi}{2},
$$

la valeur dela constante est $\begin{array} { l } { { \frac { \pi } { 2 } } } \end{array}$ . On a donc arccos $\begin{array} { r } { ( x ) + \arcsin ( x ) = \frac { \pi } { 2 } } \end{array}$ pour tout $x \in [ - 1 , 1 ]$ ut 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/5d4e653e1de99ec862ab7d1f5c92066ac7eb1eb86b84eecc78ad2ec330e403e6.jpg)



Fig. 12 Représentation graphique des fonctions cosinus et arc-cosinus.


## 14.7.3 La fonction arc-tangente

Rappelons que la fonction tangente est définie comme le quotient de la fonctior sinus par la fonction cosinus. Cette fonction est définie sur l’ensemble 

$$
\mathcal {D} = \left\{x \in \mathbb {R} \mid x \neq (2 k + 1) \frac {\pi}{2}, k \in \mathbb {Z} \right\}.
$$

Elle est périodique, de période π. Elle est continue et dérivable sur son ensemble de définition et pour tout $x \in \mathcal { D }$ , 

$$
\left(\tan (x)\right) ^ {\prime} = 1 + \tan^ {2} (x) = \frac {1}{\cos^ {2} (x)}.
$$

La représentation graphique de la fonction tangente est donnée à la figure 13. Considérons la fonction tangente en restriction à l’intervalle $\begin{array} { r } { \int - \ \frac { \pi } { 2 } , \ \frac { \pi } { 2 } [ . } \end{array}$ . Elle est continue et strictement croissante sur cet intervalle et a pour image R. La fonction tangente réalise donc une bijection de $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ dans R. On appelle fonction arc-tangente $\tan ^ { - 1 }$ la fonction réciproque de l’application tangente sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ 

La fonction arc-tangente est continue et strictement croissante sur R, à valeurs a fo $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ . On a 

$$
\forall x \in ] - \frac {\pi}{2}, \frac {\pi}{2} [ \quad \arctan (\tan (x)) = x
$$

et 

$$
\forall y \in \mathbb {R} \quad \tan (\arctan (y)) = y.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/b4a69cff113663642f0a98efb1d8f73a4937a1f6b52961f29ced2cde051832b6.jpg)



Fig. 13 Représentation graphique de la fonction tangente sur l'intervalle $\textstyle { \int - \frac { 5 } { 2 } \pi , \frac { 5 } { 2 } \pi [ . }$


De plus, 

$$
\forall x \in ] - \frac {\pi}{2}, \frac {\pi}{2} [ \quad \forall y \in \mathbb {R} \quad \left(\tan (x) = y \iff x = \arctan (y)\right).
$$

On a ainsi 

<table><tr><td>tan(0) = 0</td><td>arctan(0) = 0</td></tr><tr><td>tan(π/6) = 1/√3</td><td>arctan(1/√3) = π/6</td></tr><tr><td>tan(π/4) = 1</td><td>arctan(1) = π/4</td></tr><tr><td>tan(π/3) = √3</td><td>arctan(√3) = π/3</td></tr></table>

Par ailleurs, puisque la fonction tangente est impaire, la fonction arc-tangente la( 22) est elle aussi impaire 

Remarque La fonction tangente est continue et strictement croissante sur chaque intervalle $\begin{array} { r } { | n \pi - \frac { \pi } { 2 } , n \pi + \frac { \pi } { 2 } \big [ , ~ n ~ \in ~ \mathbb { Z } } \end{array}$ . Elle admet donc une bijection réciproque pour chacun de ces intervalles. Attention, pour $n \in \mathbb { Z ^ { \ast } }$ , la fonction arc-tangente n’est pas la bijection réciproque de la fonction tangente sur $\begin{array} { r } { | n \pi - \frac { \pi } { 2 } , n \pi + \frac { \pi } { 2 } | } \end{array}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/312fdc0f3e2921a1ef328b28f9b5ad5c0505390bb0465c8381b476d98d7a81bf.jpg)



Fig. 14 Représentation graphique des fonctions tangente et arc-tangente.


PROPOSITION 14. 19 La fonction arc-tangente est dérivable sur de dérivée l 'application 

$$
x \in \mathbb {R} \longmapsto \frac {1}{1 + x ^ {2}}.
$$

Démonstration Puisque la fonction tangente est dérivable sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et que sa dérivée ne s’annule pas sur $] - \textstyle { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [ ,$ d’après la proposition 14.2 la fonction arc-tangente est dérivable sur R et pour tout $x \in \mathbb { R }$ on a 

$$
\left(\arctan (x)\right) ^ {\prime} = \frac {1}{1 + \tan^ {2} (\arctan (x))} = \frac {1}{1 + x ^ {2}}.
$$

La proposition est démontrée 

PROPOSITION 14. 20 )( Pour tout réel strictement positif on a 

$$
\arctan (x) + \arctan \left(\frac {1}{x}\right) = \frac {\pi}{2}.
$$

X Pour tout réel strictement négatif on a 

$$
\arctan (x) + \arctan \left(\frac {1}{x}\right) = - \frac {\pi}{2}.
$$

Démonstration Considérons l'application $f : x \in \mathbb { R } ^ { * } \mapsto \arctan ( x ) + \arctan ( { \frac { 1 } { \cdot } } )$ Cette application est dérivable sur $\mathbb { R } ^ { \ast }$ car l a fonction $\begin{array} { r } { x \mapsto \frac { 1 } { x } } \end{array}$ est dérivable sur Ji• à valeurs dans $\mathbb { R } ^ { \ast }$ et la fonction arc-tangente est dérivable sur $\mathbb { R } ^ { \ast }$ . Pour tou<sub>t</sub> $x \in \mathbb { R } ^ { \ast }$ , on a 

$$
f ^ {\prime} (x) = \frac {1}{1 + x ^ {2}} + \left(\frac {1}{x}\right) ^ {\prime} \frac {1}{1 + (\frac {1}{x}) ^ {2}} = \frac {1}{1 + x ^ {2}} - \frac {1}{x ^ {2}} \frac {x ^ {2}}{x ^ {2} + 1} = 0.
$$

$f$ des intervalles où elle est continue, à savoir sur $] - \infty , 0 [$ et sur $\mathrm { l } 0 , + \infty [ $ . L 'application f n'est pas prolongeable par continuité en 0 puisque 

$$
\lim _ {x \to 0 ^ {-}} f (x) = \lim _ {x \to 0 ^ {-}} \arctan (\frac {1}{x}) = \lim _ {t \to - \infty} \arctan (t) = - \frac {\pi}{2}
$$

et 

$$
\lim _ {x \to 0 ^ {+}} f (x) = \lim _ {x \to 0 ^ {+}} \arctan (\frac {1}{x}) = \lim _ {t \to + \infty} \arctan (t) = + \frac {\pi}{2}.
$$

On en déduit qu'il existe deux constantes réelles $C _ { 1 }$ et $C _ { 2 }$ telles que 

$$
\bigl (\forall x \in ] - \infty , 0 [ f (x) = C _ {1} \bigr) \quad \text { et } \quad \bigl (\forall x \in ] 0, + \infty [ f (x) = C _ {2} \bigr).
$$

Comme 

$$
f (1) = 2 \arctan (1) = \frac {\pi}{2} \quad \mathrm{et} \quad f (- 1) = 2 \arctan (- 1) = - \frac {\pi}{2},
$$

on en déduit qu ${ } ; { } ^ { ( 2 4 ) } C _ { 1 } = - \frac { \pi } { 2 }$ et $\begin{array} { r } { C _ { 2 } = \frac { \pi } { 2 } } \end{array}$ 

## 14.8 Fonctions hyperboliques réciproques

## 14.8.1 La fonction argument sinus hyperbolique

La fonction sinus hyperbolique est continue et strictement croissante sur et son image est Elle réalise donc une bijection de lR dans On appelle fonction argument sinus hyperbolique et on note argsh (ou encore argsinh ou $\sinh ^ { - 1 } )$ la fonction réciproque de l'application sinus hyperbolique. 

La fonction argument sinus hyperbolique est définie sur Elle est continue sur JR, strictement croissante et a pour image R On a 

$$
\forall x \in \mathbb {R} \quad \operatorname{argsh} (\operatorname{sh} (x)) = x \qquad \text { et } \qquad \forall y \in \mathbb {R} \quad \operatorname{sh} (\operatorname{argsh} (y)) = y.
$$

De plus 

$$
\forall (x, y) \in \mathbb {R} ^ {2} \quad \left(y = \operatorname{sh} (x) \iff x = \operatorname{argsh} (y)\right).
$$

Par ailleurs, puisque la fonction sinus hyperbolique est impaire, la fonction <25> argument sinus hyperbolique est elle aussi impaire 

PROPOSITION 14. 2 1 La fonction argument sinus hyperbolique est dérivable sur lR de dérivée l 'application 

$$
x \in \mathbb {R} \longmapsto \frac {1}{\sqrt {1 + x ^ {2}}}.
$$

Démonstration D 'après l a proposition 14.2, puisque l a fonction sinus hyperbolique est dérivable sur JR, de dérivée la fonction cosinus hyperbolique qui ne s'annule pas sur JR, la fonction argument sinus hyperbolique est dérivable sur R De plus , pour tout $x \in \mathbb { R }$ on a 

$$
(\operatorname{argsh} (x)) ^ {\prime} = \frac {1}{\operatorname{sh} ^ {\prime} (\operatorname{argsh} (x))} = \frac {1}{\operatorname{ch} (\operatorname{argsh} (x))}.
$$

Pour tout $y \in \mathbb { R }$ , on a $\mathrm { c h } ^ { 2 } ( y ) - \mathrm { s h } ^ { 2 } ( y ) = 1$ , d'où ch $( y ) = \sqrt { 1 + \mathsf { s h } ^ { 2 } ( y ) }$ car la fonction cosinus hyperbolique est positive. On a donc pour tout $x \in \mathbb { R } ,$ , 

$$
\operatorname{ch} (\operatorname{argsh} (x)) = \sqrt {1 + \left(\operatorname{sh} (\operatorname{argsh} (x))\right) ^ {2}} = \sqrt {1 + x ^ {2}}
$$

ce qui établit l a relation. 

D 

PROPOSITION 14.22 

$$
\forall x \in \mathbb {R} \quad \operatorname{argsh} (x) = \ln \left(x + \sqrt {x ^ {2} + 1}\right).
$$

Démonstration Nous allons donner deux méthodes pour établir ce résultat. La fonction 

$$
f: x \longmapsto \ln \left(x + \sqrt {x ^ {2} + 1}\right)
$$

est définie sur lR car pour tout $x \in \mathbb { R }$ on a ${ \sqrt { x ^ { 2 } + 1 } } > { \sqrt { x ^ { 2 } } } = | x |$ et par consé- quent $x + { \sqrt { x ^ { 2 } + 1 } } > 0$ . Elle est continue sur lR car il s'agit de la composée de l'application $g : x \in \mathbb { R } \mapsto x + { \sqrt { x ^ { 2 } + 1 } }$ qui est continue sur lR à valeurs dans $\mathbb { R } _ { + } ^ { * }$ et de la fonction logarithme qui est continue sur $\mathbb { R } _ { + } ^ { * }$ . Comme g est dérivable sur lR et que la fonction logarithme est dérivable sur $\mathbb { R } _ { + } ^ { * }$ , l'application $f$ est <sub>bl</sub> lTl <sub>Il</sub> <sub>d</sub> <sub>d'</sub> <sub>enva</sub> <sub>e</sub> <sub>sur �</sub> <sub>et</sub> <sub>e</sub> <sub>e</sub> <sub>a</sub> <sub>met</sub> <sub>pour</sub> <sub>envee</sub> <26> 

$$
f ^ {\prime} (x) = \left(1 + \frac {2 x}{2 \sqrt {x ^ {2} + 1}}\right) \frac {1}{x + \sqrt {x ^ {2} + 1}} = \frac {1}{\sqrt {x ^ {2} + 1}}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/fe3ac238c3b324f624c67cfbf904e5bc5f3cef2c475107ec3eecf3771cfed9c3.jpg)



Fig. 15 Représentation graphique des fonctions sinus hyperbolique et argument sinus hyperbolique.


Ainsi f et argsh sont 2 fonctions continues sur lR ayant même dérivée sur 

$$
\exists C \in \mathbb {R} \quad \forall x \in \mathbb {R} \quad \operatorname{argsh} (x) = \ln \left(x + \sqrt {x ^ {2} + 1}\right) + C.
$$

Puisque sh $. ( 0 ) = 0$ on a $\mathrm { a r g s h } ( 0 ) = 0$ . Par ailleurs $f ( 0 ) = \ln ( 1 ) = 0 .$ . Cela permet d'établir que $C = 0$ 

!: On peut également démontrer le résultat en remarquant que $y = \mathrm { a r g s h } ( x )$ si et seulement si $x = \operatorname { s h } ( y )$ . Compte tenu de la définition de la fonction sinus hyperbolique, pour tout $y \in \mathbb R$ on a 

$$
x = \operatorname{sh} (y) \quad \Longleftrightarrow \quad \frac {1}{2} (\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}) = x \quad \Longleftrightarrow \quad \mathrm{e} ^ {2 y} - 2 x \mathrm{e} ^ {y} - 1 = 0.
$$

Posons $Y = \mathbf { e } ^ { y } \in \mathbb { R } _ { + } ^ { * }$ ; on a $Y ^ { 2 } - 2 x Y - 1 = 0$ . Cette équation polynomiale second degré admet deux racines réelles distinctes (son discriminant qui vaut $4 x ^ { 2 } + 4$ est strictement positif) qui sont : 

$$
x + \sqrt {x ^ {2} + 1} > 0 \qquad \mathrm{et} \qquad x - \sqrt {x ^ {2} + 1} <   0.
$$

Comme $Y > 0$ , la seule expression possible pour Y est $x + { \sqrt { x ^ { 2 } + 1 } }$ . On déduit que $Y = \mathrm { e } ^ { y } = x + { \sqrt { x ^ { 2 } + 1 } }$ ce qui implique que $y = \ln ( x + { \sqrt { x ^ { 2 } + 1 } } )$ . 

a donc établi que 

$$
x = \operatorname{sh} (y) \quad \Longleftrightarrow \quad y = \ln (x + \sqrt {x ^ {2} + 1}).
$$

Comme par ailleurs $y = \mathrm { a r g s h } ( x )$ si et seulement si $x = \operatorname { s h } ( y )$ , on en conclut que pour tout $y \in \mathbb { R } { \mathrm { ~ o n ~ a ~ a r g s h } } ( y ) = \ln \left( y + { \sqrt { 1 + y ^ { 2 } } } \right)$ □ 

## La fonction argument cosinus hyperbolique

La fonction cosinus hyperbolique est continue et strictement croissante sur $[ 0 , + \infty [$ et l 'image de l 'intervalle $[ 0 , + \infty [$ par la fonction cosinus hyperbolique est $[ 1 , + \infty [$ . La fonction cosinus hyperbolique réalise donc une bijection de $[ 0 , + \infty [$ dans $[ 1 , + \infty [$ . On appelle fonction argument cosinus hyperbolique et on note argch (ou encore argcosh ou $\mathsf { c o s h } ^ { - 1 } )$ ) la fonction réciproque de l'application cosinus hyperbolique. 

La fonction argument cosinus hyperbolique est définie sur $[ 1 , + \infty [$ . Elle est continue sur $[ 1 , + \infty [$ , elle est strictement croissante et a pour image $[ 0 , + \infty [$ On a 

$$
\forall x \in [ 0, + \infty [ \quad \operatorname{argch} (\operatorname{ch} (x)) = x
$$

et 

$$
\forall y \in [ 1, + \infty [ \quad \operatorname{ch} (\operatorname{argch} (y)) = y.
$$

De plus 

$$
\forall x \in [ 0, + \infty [ \quad \forall y \in [ 1, + \infty [ \quad (y = \operatorname{ch} (x) \iff x = \operatorname{argch} (y)).
$$

PROPOSITION 14. 23 La fonction argument cosinus hyperbolique est dérivable sur ] 1 , +o[ et admet pour dérivée l 'application 

$$
x \in ] 1, + \infty [ \longmapsto \frac {1}{\sqrt {x ^ {2} - 1}}.
$$

Démonstration La rédaction de la preuve est laissée en exercice ; on s'inspirera de celle de la proposition 1 4 . 2 1 . □ 

PROPOSITION 14.24 

$$
\forall x \in ] 1, + \infty [ \quad \operatorname{argch} (x) = \ln \left(x + \sqrt {x ^ {2} - 1}\right).
$$

<sup>Dé</sup>monstration La rédaction de la preuve est laissée en exercice ; on s'inspirera de celle de la proposition 1 4 . 2 2 . □ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/999d9277abc4110aa6e7578a89c5d78848c88202491babf4789f79853bafb1b9.jpg)



Fig. 16 Représentation graphique des fonctions cosinus hyperbolique et argument cosinus hyperbolique.


## 14.8.3 La fonction argument tangente hyperbolique

La fonction tangente hyperbolique est continue et strictement croissante sur IR. et son image est J - 1 , 1 [. Elle réalise donc une bijection de � dans $] - 1 , 1 [ .$ . On appelle fonction argument tangente hyperbolique et on note argth (ou encore argtanh ou $\operatorname { t a n h } ^ { - 1 } )$ la fonction réciproque de l'application tangente hyperbolique . 

La fonction argument tangente hyperbolique est définie sur $] - 1 , 1 [ .$ . Elle est continue sur $| { \bar { - } } 1 , 1 | ,$ strictement croissante et a pour image R On a 

$$
\forall x \in \mathbb {R} \quad \operatorname{argth} (\operatorname{th} (x)) = x
$$

et 

$$
\forall y \in ] - 1, 1 [ \quad \operatorname{th} (\operatorname{argth} (y)) = y.
$$

De plus 

$$
\forall x \in \mathbb {R} \quad \forall y \in ] - 1, 1 [ \quad (y = \operatorname{th} (x) \iff x = \operatorname{argth} (y)).
$$

Par ailleurs, puisque la fonction tangente hyperbolique est impaire, la fonction ( 28) h b argument tangente yper o 1que est e e aussi impaire 

PROPOSITION 14. 25 La fonction argument tangente hyperbolique est $d \acute { e } r i -$ vable sur ] - 1 , 1 [ et admet pour dérivée l 'application 

$$
x \in ] - 1, 1 [ \longmapsto \frac {1}{1 - x ^ {2}}.
$$

Démonstration La rédaction de la preuve est laissée en exercice ; on $\mathrm { \ s ^ { \prime } i n s p i - }$ rera de celle de la proposition 14 . 2 1 . □ 

PROPOSITION 14.26 

$$
\forall x \in ] - 1, 1 [ \quad \operatorname{argth} (x) = \frac {1}{2} \ln \left(\frac {1 + x}{1 - x}\right).
$$

Démonstration Pour $y \in \mathbb R$ la relation 

$$
\operatorname{th} (y) = \frac {\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}}{\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}} = \frac {\mathrm{e} ^ {2 y} - 1}{\mathrm{e} ^ {2 y} + 1}
$$

permet d'établir que 

$$
\frac {1 + \operatorname{th} (y)}{1 - \operatorname{th} (y)} = \mathrm{e} ^ {2 y}.
$$

Puisque la fonction tangente hyperbolique est une bijection de � dans ] - 1 , 1 [ de bijection réciproque la fonction argument tangente hyperbolique, pour tout $y \in \mathbb { R }$ il existe un unique réel $x \in ] - 1$ , 1 [ tel que $y = \mathrm { a r g t h } ( x )$ . On déduit de ce qui précède que 

$$
\exp (2 y) = \exp (2 \operatorname{argth} (x)) = \frac {1 + \operatorname{th} (\operatorname{argth} (x))}{1 - \operatorname{th} (\operatorname{argth} (x))} = \frac {1 + x}{1 - x} = \exp \left(\ln \left(\frac {1 + x}{1 - x}\right)\right).
$$

Puisque la fonction exponentielle est injective sur � cela implique que 

$$
2 \operatorname{argth} (x) = \ln \left(\frac {1 + x}{1 - x}\right).
$$

Comme dans la preuve de la proposition 14.22, on peut également établir le résultat en étudiant les deux fonctions argth et $\begin{array} { r } { x \mapsto \frac { 1 } { 2 } } \end{array}$ ln $\left( { \frac { 1 + x } { 1 - x } } \right)$ □ 

EXERCICE 14 Montrer que la fonction co-tangente hyperbolique étudiée à l'exercice 1 1 réalise une bijective de son ensemble de définition dans un ensemble que l'on précisera. On appelle fonction argument co-tangente hyperbolique sa bijection réciproque. Étudier cette fonction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/279a7e2d79112d0abf01229944c063fcbd6c031deaff80a9e411d10f6bab3193.jpg)



Fig. 17 Représentation graphique des fonctions tangente hyperbolique et argument tangente hyperbolique.


## 14.9 Exercices de synthèse

## EXERCICE 15

Pour $n \in \mathbb { N } ^ { * }$ , on s 'intéresse à l 'étude des solutions de l 'équation 

$$
(\mathcal {E} _ {n}) \quad x + \ln (x) = n
$$

On note f la fonction définie par $f ( x ) = x + \ln ( x )$ 

1 Donner le tableau de variation de la fonction f en indiquant toutes les limites utiles. 

2 Montrer que f définit une bijection. Donner les propriétés de la bijection réciproque $f ^ { - 1 }$ qui peuvent être déduites des propriétés de f . 

Montrer que l 'équation $( { \mathcal { E } } _ { n } )$ admet une unique solution (que l 'on note $x _ { n } )$ Que vaut $x _ { 1 } \ { \overset { \ell } { : } }$ Montrer que la suite $( x _ { n } ) _ { n }$ est strictement croissante et $q u ' e l l e$ tend vers + o . 

Montrer que pour tout $n \in \mathbb { N } ^ { * }$ on a $f ( x _ { n } ) \leqslant f ( n )$ puis montrer que $x _ { n } \leqslant n$ 

5 On considère la fonction $\phi$ définie par $\phi ( x ) = f ( x - \ln ( x ) ) - x$ . Quel est l 'ensemble de définition de $\phi : { \ell }$ Donner le tableau de variation sur l 'intervall<sup>e</sup> [ 1 , + o [ de la fonction cp en indiquant toutes les limites utiles. 

Montrer que pour tout $n \in \mathbb { N } ^ { * }$ on a $f ( n - \ln ( n ) ) \leqslant n$ puis en déduire qu<sup>e</sup> $x _ { n } \geqslant n - \ln ( n )$ 

- Soit $( a _ { n } ) _ { n }$ la suite de terme général $\begin{array} { r } { a _ { n } = \frac { 1 } { n } ( x _ { n } - n ) } \end{array}$ . Montrer que la suite $( a _ { n } ) _ { n }$ converge vers O. 

8 <sup>-</sup> Montrer que pour tout $n \in \mathbb { N } ^ { * }$ on $a : n a _ { n } + \ln ( n ) = - \ln ( a _ { n } + 1 )$ ; en déduire que $\begin{array} { r } { \operatorname* { l i m } _ { n \to + \infty } \left( n \ a _ { n } + \ln ( n ) \right) = 0 , } \end{array}$ 

9 <sup>-</sup> Montrer que $x _ { n } = n - \ln ( n ) + \varepsilon _ { n }$ avec $\scriptstyle \operatorname* { l i m } _ { n \to + \infty } \varepsilon _ { n } = 0$ 

## EXERCICE 16

On considère l a fonction f définie par 

$$
f (x) = \arctan \left(\frac {\sqrt {1 - x ^ {2}}}{x}\right).
$$

- Déterminer sur quel ensemble f est continue puis indiquer si f peut être prolongée par continuité. On justifiera très précisément chaque résultat. 

- Étudier la fonction f . 

- Tracer la représentation graphique d e $f .$ 

$4 - a )$ Montrer que pour $x \in ] 0 , 1 ]$ o n a $f ( x ) = \operatorname { a r c c o s } ( x )$ 

b) Donner une expression plus simple de f sur l 'intervalle $[ - 1 , 0 [$ 

EXERCICE 1 7 On considère le filtre passe-bas représenté sur la figure suivante où v1 et v désignent les tensions sinusoïdales d 'entrée et de sortie. On a $R = 1 0 0 \Omega , R _ { L } = 1 0 0 0 \Omega$ et $C = 0 . 2 \mu F$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/e1678fe431452af3c778c3f17e1917c0df0520936fd48a71d7babc945d0b09a8.jpg)



Fig. 18 Filtre passe-bas considéré.


L 'atténuation complexe en Jonction de la fréquence v est donnée par 

$$
A (\nu) = \frac {v _ {2}}{v _ {1}} = \frac {R _ {L}}{2 R + R _ {L} + 2 \pi i \nu R C (R _ {L} + R)}.
$$

1 - Calculer le module de l 'atténuation complexe et étudier la fonction $\nu \mapsto | A ( \nu ) |$ . Déterminer la valeur maximale M du module de l 'atténuation complexe. 

2 - On appelle bande passante d 'un filtre, l 'ensemble des fréquences v telles que 

$$
\frac {M}{\sqrt {2}} \leqslant | A (\nu) | \leqslant M.
$$

Déterminer la bande passante du filtre passe- bas considéré ici. 

$\textit { 3 - O n }$ note $\widehat { A }$ le module de l 'atténuation complexe exprimé en décibels, 

$$
\widehat {A} (\nu) = 2 0 \log_ {1 0} | A (\nu) |.
$$

<sup>É</sup>tudier la fonction $\nu \mapsto \widehat { A } ( \nu )$ et tracer sa représentation graphique. 

$\textit { 4 - O n }$ s 'intéresse au déphasage <P qui est défini comme l 'argument du complexe A. Montrer que 

$$
\phi (\nu) = - \arctan (k \nu) \qquad o \dot {u} k = 2 \pi R C \frac {R _ {L} + R}{R _ {L} + 2 R}.
$$

<sup>É</sup>tudier la fonction $\nu \mapsto \phi ( \nu )$ et tracer sa représentation graphique. 

## 14.10 Solution des exercices

## Solution de l'exercice 1

Pour montrer que $f ^ { - 1 }$ est impaire, il vaut vérifier que pour tout $y \in J$ on a $f ^ { - 1 } ( - y ) = - f ^ { - 1 } ( y )$ . Soit y un élément de J et x l'élément de I défini par $x = f ^ { - 1 } ( y )$ ; on a $y = f ( x )$ et puisque 1 est impaire : $y = - f ( - x )$ . On en déduit que $f ( - x ) = - y$ autrement dit que $- x = f ^ { - 1 } ( y )$ . Puisque $x = f ^ { - 1 } ( y )$ on a bien $f ^ { - 1 } ( - y ) = - f ^ { - 1 } ( y )$ 

Une application paire n'est pas injective puisque $f ( x ) = f ( - x )$ pour tout $x \in I .$ Il n'existe donc aucune bijection qui soit paire. 

## Solution de l'exercice 2

1 - L'application $f : x \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto 1 / \sin ( x )$ est continue (resp . dérivable) su $| 0 , { \frac { \pi } { 2 } } |$ car la fonction sinus est continue (resp . dérivable) sur cet intervalle et ne s'annule pas. Pour tout $x \in ] 0 , { \frac { \pi } { 2 } } [ ,$ on a 

$$
f ^ {\prime} (x) = - \frac {\cos (x)}{\sin^ {2} (x)}.
$$

Puisque la fonction cosinus est strictement positive sur l 'intervalle $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| , } \end{array}$ , l'application $f$ est strictement décroissante sur cet intervalle. Elle est à valeurs dans $f ( | 0 , { \frac { \pi } { 2 } } [ ) = ] 1 , + \infty [ . \ \mathrm { D } ^ { \prime } \mathrm { a p r } \dot { \mathrm { e s } }$ la proposition 14. 1 , on peut afirmer que $f$ est une bijection de $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ dans $\textstyle \left| 1 , + \infty \right[ .$ 

2 - Pour calculer la dérivée de la bijection réciproque $f ^ { - 1 }$ nous utilisons la proposition 14.2. Remarquons tout d'abord que la dérivée de $f$ ne s'annule pas sur l 'intervalle $| 0 , { \frac { \pi } { 2 } } |$ . L'application $f ^ { - 1 }$ est donc dérivable sur $\scriptstyle \left| 1 , + \infty \right|$ de dérivée en $y \in ] 1 , + \infty [$ 

$$
\left(f ^ {- 1}\right) ^ {\prime} (y) = \frac {1}{f ^ {\prime} \left(f ^ {- 1} (y)\right)} = - \frac {\sin^ {2} \left(f ^ {- 1} (y)\right)}{\cos \left(f ^ {- 1} (y)\right)}.
$$

Puisque et $f ^ { - 1 }$ sont bijection réciproque l'une de l'autre, on a $f ( f ^ { - 1 } ( y ) ) = y$ pour tout $y \in ] 1 , + \infty [$ , autrement dit 

$$
y = \frac {1}{\sin (f ^ {- 1} (y))} \quad \text {ce qui implique que} \quad \sin (f ^ {- 1} (y)) = \frac {1}{y}.
$$

Comme $f ^ { - 1 } ( y ) \in ] 0 , \frac { \pi } { 2 } [$ et que cosinus est positif sur l 'intervalle $] 0 , { \frac { \pi } { 2 } } [ ,$ on a également d'après la relation $\cos ^ { 2 } ( \theta ) + \sin ^ { 2 } ( \theta ) = 1$ 

$$
\cos \left(f ^ {- 1} (y)\right) = \sqrt {1 - \sin^ {2} \left(f ^ {- 1} (y)\right)} = \sqrt {1 - \frac {1}{y ^ {2}}}.
$$

Finalement, on en déduit que pour tout $y \in ] 1 , + \infty [$ 

$$
\left(f ^ {- 1}\right) ^ {\prime} (y) = - \frac {1}{y ^ {2} \sqrt {1 - \frac {1}{y ^ {2}}}} = - \frac {| y |}{y ^ {2} \sqrt {y ^ {2} - 1}} = - \frac {1}{y \sqrt {y ^ {2} - 1}}.
$$

Puisque est une application continue strictement décroissante, d'après la proposition 14. 1 , l'application $f ^ { - 1 }$ est elle aussi continue et strictement décroissante. De plus les représentations graphiques de et de $f ^ { - 1 }$ sont symétriques par rapport à la première bissectrice. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/0ddd542945e9ad7ad8d2ea3ff4dd358801895756ac5373b159a1425d150834e0.jpg)



Fig. 19 Représentation graphique de $f : x \mapsto$ 1/ sin (x) et de sa bijection réciproque.


## Solution de l'exercice 3

Les solutions de l'équation $( { \mathcal { E } } _ { 1 } ) : \ln ( x ^ { 2 } - 1 ) - \ln ( 2 x - 1 ) + \ln ( 2 ) = 0$ vérifient nécessairement $x ^ { 2 } - 1 > 0$ et $2 x - 1 > 0 .$ . Elles appartiennent donc $\dot { \mathrm { ~ a ~ } } ] 1 , + \infty [$ Pour $x \in ] 1 , + \infty [$ , d'après la proposition on a 

$$
\ln (x ^ {2} - 1) - \ln (2 x - 1) + \ln (2) = \ln \left(\frac {2 (x ^ {2} - 1)}{2 x - 1}\right).
$$

Les solutions de l’équation $( \mathcal { E } _ { 1 } )$ sont donc les réels de l’intervalle $\scriptstyle \mathbf { \left| 1 , + \infty \right| \ v { \dot { \mathrm { e r i } } } } .$ fiant 

$$
\frac {2 (x ^ {2} - 1)}{2 x - 1} = 1,
$$

autrement dit $2 x ^ { 2 } - 2 x - 1 = 0$ . Les solutions de cette équation sont 

$$
x _ {1} = \frac {1 + \sqrt {3}}{2} \quad \text { et } \quad x _ {2} = \frac {1 - \sqrt {3}}{2}.
$$

Seul $x _ { 1 }$ appartient à l’intervalle $\textstyle | 1 , + \infty [$ , donc l’équation $( \mathcal { E } _ { 1 } )$ admet pour unique solution $\textstyle { \frac { 1 + { \sqrt { 3 } } } { 2 } }$ 

2 - Les solutions de l’équation $( { \mathcal { E } } _ { 2 } ) : \ln ( x + 2 ) + \ln ( x - 4 ) - 2 \ln ( x + 1 ) = 0$ vérifient nécessairement $x + 2 > 0 , x - 4 > 0 \mathrm { ~ e t ~ } x + 1 > 0 .$ Elles appartiennent donc $\dot { \mathrm { ~ a ~ } } ] 4 , + \infty [$ . Pour $x \in ] 4 , + \infty [$ , 14 . 3 , 

$$
\ln (x + 2) + \ln (x - 4) - 2 \ln (x + 1) = \ln \left(\frac {(x + 2) (x - 4)}{(x + 1) ^ {2}}\right).
$$

Les solutions de l’équation $( \mathcal { E } _ { 2 } )$ sont donc les réels de l’intervalle $\textstyle | 4 , + \infty [$ vérifiant 

$$
\frac {(x + 2) (x - 4)}{(x + 1) ^ {2}} = 1,
$$

autrement dit $( x + 2 ) ( x - 4 ) = ( x + 1 ) ^ { 2 }$ . Cette équation admet pour unique solution $x _ { 0 } = - 9 / 4$ 2)(x - 4) $x _ { 0 }$ (x 1) . Cette équation adm<sub>à</sub> $] 4 , + \infty [$ , on en conclut que l’équation $( \mathcal { E } _ { 2 } )$ n’admet pas de solution 

## Solution de l'exercice 4

Pour tout $x \in \mathbb { R } _ { + } ^ { * }$ et pour tout $a \in ] 0 , 1 [ \cup ] 1 , + \infty [$ on a 

$$
\log_ {a} (x) = \frac {\ln (x)}{\ln (a)}.
$$

Si $a \in ] 0 , 1 [$ alors $\ln ( a ) < 0$ et si $a \in ] 1 , + \infty [$ alors $\ln ( a ) > 0$ . On déduit de la 14 .4 

$$
\lim _ {x \to + \infty} \log_ {a} (x) = \lim _ {x \to + \infty} \frac {\ln (x)}{\ln (a)} = \left\{ \begin{array}{l l} - \infty & \text {si} a \in ] 0, 1 [ \\ + \infty & \text {si} a \in ] 1, + \infty [ \end{array} ; \right.
$$

$$
\lim _ {x \to 0 ^ {+}} \log_ {a} (x) = \lim _ {x \to 0 ^ {+}} \frac {\ln (x)}{\ln (a)} = \left\{ \begin{array}{l l} + \infty & \text {si} a \in ] 0, 1 [ \\ - \infty & \text {si} a \in ] 1, + \infty [ \end{array} ; \right.
$$

$$
\lim _ {x \to + \infty} \frac {\log_ {a} (x)}{x} = \lim _ {x \to + \infty} \frac {1}{\ln (a)} \frac {\ln (x)}{x} = 0 \quad \forall a \in ] 0, 1 [ \cup ] 1, + \infty [;
$$

$$
\lim _ {x \to 0 ^ {+}} x \log_ {a} (x) = \lim _ {x \to 0 ^ {+}} \frac {1}{\ln (a)} x \ln (x) = 0 \quad \forall a \in ] 0, 1 [ \cup ] 1, + \infty [;
$$

$$
\lim _ {x \to 0} \frac {\log_ {a} (1 + x)}{x} = \lim _ {x \to 0} \frac {1}{\ln (a)} \frac {\ln (1 + x)}{x} = \frac {1}{\ln (a)} \quad \forall a \in ] 0, 1 [ \cup ] 1, + \infty [.
$$

## Solution de l'exercice 5

Pour résoudre l’équation $\mathrm { e } ^ { 2 x } - \mathrm { e } ^ { x } - 6 = 0$ , introduisons l’inconnue auxiliaire $X ~ = ~ \operatorname { e } ^ { x }$ et cherchons dans un premier temps les solutions de l’équation $X ^ { 2 } - X - 6 = 0$ . Cette équation polynomiale du second degré admet pour solutions $X ~ = ~ - 2$ et $X \ : = \ : 3$ . Seule la seconde est positive, donc l’équation proposée admet pour unique solution $x = \ln ( 3 )$ 

## Solution de l'exercice 6

1 - Considérons l’application f définie sur $[ 0 , + \infty [$ par $f ( x ) = \ln ( 1 + x ) - x .$ L’application f est dérivable sur $[ 0 , + \infty [$ car la fonction logarithme est dérivable sur $[ 1 , + \infty [$ et 

$$
f ^ {\prime} (x) = \frac {1}{1 + x} - 1 = - \frac {x}{1 + x}.
$$

On en déduit que $f$ est décroissante sur $[ 0 , + \infty [ .$ On a donc $f \left( x \right) \leqslant f \left( 0 \right)$ pour tout $x \in [ 0 , + \infty [$ . Comme $f ( 0 ) = 0 ,$ pour tout $x \in ] - 1 , + \infty [ \mathrm { ~ o n ~ a ~ } f ( x ) \leqslant 0$ On en conclut que 

$$
\forall x \in [ 0, + \infty [ \quad \ln (1 + x) \leqslant x.
$$

Considérons à présent l’application $g : x \in [ 0 , + \infty [ \mapsto \ln ( 1 + x ) - x ( 1 - x )$ L’application g est dérivable sur $[ 0 , + \infty [$ car la fonction logarithme est dérivable sur $[ 1 , + \infty [$ et 

$$
g ^ {\prime} (x) = \frac {1}{1 + x} - (1 - x) + x = \frac {x (1 + 2 x)}{1 + x}.
$$

Sur $[ 0 , + \infty [$ l'application $g ^ { \prime }$ est positive et par conséquent g est croissante. On a donc $g ( x ) \geqslant g ( 0 )$ pour tout $x \in [ 0 , + \infty [$ t par con<sub>.</sub> $g ( 0 ) = 0$ on a $g ( x ) \geqslant 0$ pour tout $x \in [ 0 , + \infty [$ . On en conclut que 

$$
\forall x \in [ 0, + \infty [ \quad \ln (1 + x) \leqslant x (1 - x).
$$

2 - Pour tout $x \in [ 0 , + \infty [$ et pour tout $x \in \mathbb { N } ^ { * }$ , le réel x/n étant positif, la relation établie à la question précédente indique que 

$$
{\frac {x}{n}} \left(1 - {\frac {x}{n}}\right) \leqslant \ln \left(1 + {\frac {x}{n}}\right) \leqslant {\frac {x}{n}}.
$$

En multipliant chaque membre par n, on obtient 

$$
x - \frac {x ^ {2}}{n} \leqslant n \ln \left(1 + \frac {x}{n}\right) \leqslant x.
$$

On a n ln $\begin{array} { r } { \left( 1 + \frac { x } { n } \right) = \ln { \left( \left( 1 + \frac { x } { n } \right) ^ { n } \right) } } \end{array}$ et la fonction exponentielle étant croissante, on obtient 

$$
\mathrm{e} ^ {x} \mathrm{e} ^ {- x ^ {2} / n} \leqslant \left(1 + \frac {x}{n}\right) ^ {n} \leqslant \mathrm{e} ^ {x}.
$$

Comme $\scriptstyle \operatorname* { l i m } _ { n \to + \infty } x ^ { 2 } / n = 0$ et que $\mathrm { e } ^ { 0 } = 1$ , le théorème d’encadrement indique que 

$$
\lim _ {n \to + \infty} \left(1 + \frac {x}{n}\right) ^ {n} = \mathrm{e} ^ {x}.
$$

## Solution de l'exercice 7

Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ et pour tout $a \in ] 0 , 1 [ \cup ] 1 , + \infty [ \mathrm { ~ o n ~ a ~ } ; a ^ { x } = \exp ( x \ln ( a ) )$ Si $a \in ] 0 , 1 [$ alors $\ln ( a ) < 0$ et si $a \in ] 1 , + \infty [$ alors $\ln ( a ) > 0$ . On déduit de $\mathbf { l a }$ 1 4 . 7 

$$
\begin{array}{r l} & {\underset {x \to - \infty} {\lim} a ^ {x} = \underset {x \to - \infty} {\lim} \exp (x \ln (a)) = \left\{ \begin{array}{l l} + \infty & \mathrm{si} a \in ] 0, 1 [ \\ 0 & \mathrm{si} a \in ] 1, + \infty [ \end{array} ; \right.} \\ & {\underset {x \to + \infty} {\lim} a ^ {x} = \underset {x \to + \infty} {\lim} \exp (x \ln (a)) = \left\{ \begin{array}{l l} 0 & \mathrm{si} a \in ] 0, 1 [ \\ + \infty & \mathrm{si} a \in ] 1, + \infty [ \end{array} ; \right.} \\ & {\underset {x \to + \infty} {\lim} \frac {a ^ {x}}{x} = \underset {x \to + \infty} {\lim} \ln (a) \frac {\exp (x \ln (a))}{x \ln (a)} = \left\{ \begin{array}{l l} 0 & \mathrm{si} a \in ] 0, 1 [ \\ + \infty & \mathrm{si} a \in ] 1, + \infty [ \end{array} ; \right.} \\ & {\underset {x \to - \infty} {\lim} x \exp (x \ln (a)) = \underset {x \to - \infty} {\lim} \frac {1}{\ln (a)} (x \ln (a)) \exp (x \ln (a))} \\ & {\qquad = \left\{ \begin{array}{l l} - \infty & \mathrm{si} a \in ] 0, 1 [ \\ 0 & \mathrm{si} a \in ] 1, + \infty [ \end{array} ; \right.} \\ & {\underset {x \to 0} {\lim} \frac {a ^ {x} - 1}{x} = \underset {x \to 0} {\lim} \ln (a) \frac {\exp (x \ln (a)) - 1}{x \ln (a)} = \ln (a) \quad \forall a \in ] 0, 1 [ \cup ] 1, + \infty [.} \end{array}
$$

## Solution de l'exercice 8

1 - Puisque u ne prend que des valeurs strictement positives sur $I ,$ l’application $f$ u <sub>I</sub> 

$$
\forall x \in I \quad f (x) = \exp (v (x) \ln (u (x))).
$$

L’application u étant dérivable sur I et à valeurs dans $\mathbb { R } _ { + } ^ { * }$ et la fonction logarithme étant dérivable sur $\mathbb { R } _ { + } ^ { * }$ , on en déduit que la fonction $x \mapsto \ln ( u ( x ) )$ est est dérivable sur $I ,$ le produit $\boldsymbol { v } \times ( \ln \circ \boldsymbol { u } )$ est une application dérivable sur $I .$ Enfin puisque la fonction exponentielle est dérivable sur $\mathbb { R } ,$ , on en conclut que f est dérivable sur I en tant que composée d’applications dérivables. En utilisant $x \in I$ , 

$$
\begin{array}{r l} & f ^ {\prime} (x) = \left(v (x) \ln (u (x))\right) ^ {\prime} \exp \left(v (x) \ln (u (x))\right) \\ & \qquad = \left(v ^ {\prime} (x) \ln (u (x)) + v (x) \frac {u ^ {\prime} (x)}{u (x)}\right) \exp \left(v (x) \ln (u (x))\right) \\ & \qquad = \left(v ^ {\prime} (x) \ln (u (x)) + v (x) \frac {u ^ {\prime} (x)}{u (x)}\right) f (x). \end{array}
$$

2 - La fonction $g : x \mapsto x ^ { 1 / x }$ correspond au cas particulier de l’étude précédente où $u : x \in \mathbb { R } _ { + } ^ { * } \mapsto x$ et $v : x \in \mathbb { R } _ { + } ^ { * } \mapsto 1 / x$ . On en déduit que g est dérivable sur $\mathbb { R } _ { + } ^ { * }$ de dérivée l’application $g ^ { \prime }$ défnie par 

$$
g ^ {\prime} (x) = \left(\frac {1 - \ln (x)}{x ^ {2}}\right) \exp \left(\frac {\ln (x)}{x}\right) = \left(\frac {1 - \ln (x)}{x ^ {2}}\right) x ^ {1 / x}.
$$

On a $g ^ { \prime } ( x ) = 0$ si et seulement si $\ln ( x ) = 1$ et $g ^ { \prime }$ est positive sur ]0, e[ et négative sur $| e , + \infty [$ . On en déduit que l’application g est strictement croissante sur ]0, e] et strictement décroissante sur $[ e , + \infty [$ . Intéressons-nous aux limites de $g$ en 0 et en +∞. On a 

$$
g (x) = \exp \left(\frac {\ln (x)}{x}\right).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { + } } \ln ( x ) / x = - \infty } \end{array}$ et que la fonction exponentielle a pour limite 0 en $- \infty ,$ on $\begin{array} { r } { \mathrm { a } ^ { ( \ast \cup ) } \operatorname* { l i m } _ { x  0 ^ { + } } g ( x ) = 0 . } \end{array}$ . Par ailleurs, $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \ln ( x ) / x = 0 } \end{array}$ et la en x x<sub>0 ;</sub> $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } g ( x ) = 1 } \end{array}$ 

Intéressons-nous maintenant aux limites de $g ^ { \prime }$ en +∞ (nous ne disposons pas pour le moment de critère permettant d’établir simplement la limite de $g ^ { \prime }$ 0 ). On a 

$$
g ^ {\prime} (x) = \left(\frac {1 - \ln (x)}{x ^ {2}}\right) \exp \left(\frac {\ln (x)}{x}\right).
$$

Puisque 

$$
\lim _ {x \rightarrow + \infty} \frac {\ln (x) - 1}{x ^ {2}} = \lim _ {x \rightarrow + \infty} \frac {\ln (x)}{x ^ {2}} - \frac {1}{x ^ {2}} = 0
$$

et que 

$$
\lim _ {x \rightarrow + \infty} \exp \left(\frac {\ln (x)}{x}\right) = \lim _ {t \rightarrow 0 ^ {+}} \mathrm{e} ^ {t} = 1,
$$

on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } g ^ { \prime } ( x ) = 0 } \end{array}$ . La représentation graphique de l’application g possède la droite d’équation $y = 1$ pour asymptote en +∞. L’équation $g ( x ) = 1$ n’admet qu’une solution qui est $x = 1$ . On en déduit que la repré- sentation graphique de l’application g coupe son asymptote en +∞ au point d’abscisse 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/58dcc2dd40fb36fdae1e8d081bc0171dc392f412d2dbaf61d1d93a735005661e.jpg)



Fig. 20 Représentation graphique de la fonction $x \mapsto x ^ { 1 / x }$


## Solution de l'exercice 9

L’erreur est 

$$
- 1 = (- 1) ^ {1} = (- 1) ^ {2 \frac {1}{2}} \underbrace {=} _ {\dots i c i} \left((- 1) ^ {2}\right) ^ {\frac {1}{2}} = 1 ^ {\frac {1}{2}} = 1.
$$

La relation $x ^ { \alpha \beta } = ( x ^ { \alpha } ) ^ { \beta }$ est valable 

1. pour tout réel x si α et $\beta$ sont des entiers 

2. uniquement pour les réels x strictement positifs si α et $\beta$ ne sont pas des entiers (voir la proposition 14.9). 

On a ici $\alpha = 2 \in \mathbb { N }$ et $\beta = 1 / 2 \notin \mathbb { N }$ donc on ne peut pas utiliser cette relation avec un réel négatif 

## Solution de l'exercice 10

Soient $n \in \mathbb { N }$ et $x \in \mathbb { R }$ . La relation proposée est triviale si $n = 0$ . Supposons $n \in \mathbb { N } ^ { * }$ ; on a 

$$
\left(\frac {1 + \operatorname{th} (x)}{1 - \operatorname{th} (x)}\right) ^ {n} = \left(\frac {\operatorname{ch} (x) + \operatorname{sh} (x)}{\operatorname{ch} (x) - \operatorname{sh} (x)}\right) ^ {n} = \left(\frac {2 \mathrm{e} ^ {x}}{2 \mathrm{e} ^ {- x}}\right) ^ {n} = \mathrm{e} ^ {2 n x}
$$

et 

$$
\frac {1 + \operatorname{th} (n x)}{1 - \operatorname{th} (n x)} = \frac {\operatorname{ch} (n x) + \operatorname{sh} (n x)}{\operatorname{ch} (n x) - \operatorname{sh} (n x)} = \left(\frac {2 \mathrm{e} ^ {n x}}{2 \mathrm{e} ^ {- n x}}\right) ^ {n} = \mathrm{e} ^ {2 n x}.
$$

Par transitivité de la relation d’égalité, le résultat est établi 

## Solution de l'exercice 11

La fonction cosinus hyperbolique est défnie sur R et la fonction sinus hyperbolique est définie sur R et s’annule uniquement en 0. La fonction co-tangente hyperbolique est donc définie sur $\mathbb { R } ^ { \ast }$ . Elle est impaire car la fonction sinus hyperbolique est impaire et la fonction cosinus hyperbolique est paire. Elle est dérivable sur $\mathbb { R } ^ { \ast }$ car la fonction cosinus hyperbolique est dérivable sur R et la fonction sinus hyperbolique est dérivable sur R et s’annule uniquement en 0. Pour tout $x \in \mathbb { R } ^ { \ast }$ on a 

$$
\coth^ {\prime} (x) = \left(\frac {\operatorname{ch} (x)}{\operatorname{sh} (x)}\right) ^ {\prime} = \frac {\operatorname{sh} ^ {2} (x) - \operatorname{ch} ^ {2} (x)}{\operatorname{sh} ^ {2} (x)} = - \frac {1}{\operatorname{sh} ^ {2} (x)}.
$$

On a aussi 

$$
\coth^ {\prime} (x) = 1 - \frac {1}{\operatorname{th} ^ {2} (x)} = 1 - \coth^ {2} (x).
$$

On en déduit que la fonction co-tangente hyperbolique est strictement décroissante sur $] - \infty , 0 [$ et sur $\mathrm { \Delta } ] 0 , + \infty [$ 

Le tableau de variation de la fonction co-tangente hyperbolique est le suivant : 

<table><tr><td>x</td><td>0</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>-∞</td><td>- 0</td></tr><tr><td>f(x)</td><td>+∞</td><td>\1</td></tr></table>

La droite d’équation $y = 1$ est asymptote en +∞. $\mathrm { O n }$ a la représentation graphique suivante : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/a728ca61606e59aecfa5a68d274fd57cd786a5079ee820121c13cd2db370ec58.jpg)


## Solution de l'exercice 1 2

L'application $f : x \in | 0 , \frac { \pi } { 2 } [ \mapsto 1 / \sin ( x ) \in ] 1 , + \infty [$ est une bijection. Sa bijection réciproque $f ^ { - 1 }$ vérifie 

$$
\forall x \in ] 0, \frac {\pi}{2} [ \quad \forall y \in ] 1, + \infty [ \quad \left(y = f (x) \iff x = f ^ {- 1} (y)\right).
$$

Pour $\begin{array} { r } { x \in \left] 0 , \frac { \pi } { 2 } \right[ , } \end{array}$ on a 

$$
y = \frac {1}{\sin (x)} \iff \sin (x) = \frac {1}{y}.
$$

Comme $x \in \left] 0 , { \frac { \pi } { 2 } } [ \right.$ et $\mathrm { \ q u ^ { \prime } e n }$ restriction à $\textstyle \left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ la fonction sinus admet la fonction arc-sinus comme bijection réciproque, on a 

$$
\sin (x) = \frac {1}{y} \iff x = \arcsin (1 / y).
$$

On en conclut que $f ^ { - 1 } : y \in \left] 1 , + \infty \right[ \mapsto \arcsin ( 1 / y )$ 

## Solution de l'exercice 13

## Ensemble de définition

Désignons par $\psi$ la fonction définie sur R par $\psi ( x ) = 2 x / ( 1 + x ^ { 2 } )$ On a $f = \arcsin \circ \psi .$ . La fonction arc-sinus étant défnie sur $[ - 1 , 1 ]$ , la quantité $f ( x )$ est définie pour tout réel x tel que $\psi ( x ) \in [ - 1 , 1 ]$ . Or, 

$$
\begin{array}{r l} \frac {2 x}{1 + x ^ {2}} \in [ - 1, 1 ] & \Longleftrightarrow \left| \frac {2 x}{1 + x ^ {2}} \right| \leqslant 1 \iff 2 | x | \leqslant 1 + x ^ {2} \iff x ^ {2} - 2 | x | + 1 \geqslant 0 \\ & \Longleftrightarrow (| x | - 1) ^ {2} \geqslant 0. \end{array}
$$

La relation $\left( \left| x \right| - 1 \right) ^ { 2 } \geqslant 0$ étant vraie pour tout réel $x ,$ on en déduit que $f$ est définie sur R. L’application $f$ est continue sur R car r(31) c'est la composée de l'application $\psi$ qui est continue sur R et à valeurs dans $[ - 1 , 1 ]$ et de l’application arc-sinus qui est continue sur $[ - 1 , 1 ]$ 

## Propriétés de la fonction

La fonction $f$ <3<sub>2</sub>l $\psi$ qui est impaire avec la fonction arc-sinus qui est elle aussi impaire 

## Étude de la dérivée

La fonction arc-sinus étant dérivable sur $] - 1 , 1 [ ,$ la fonction $f$ est dérivable en tout $x \in \mathbb { R }$ vérifiant $\psi ( { \boldsymbol { x } } ) \in ] - 1 , 1 [ .$ . D'après le calcul précédent, 

$$
\frac {2 x}{1 + x ^ {2}} \in ] - 1, 1 [ \Longleftrightarrow (| x | - 1) ^ {2} > 0.
$$

L’ensemble de dérivabilité de $f$ est donc $\mathbb { R } \setminus \left\{ - 1 , 1 \right\}$ . Calculons la dérivée de $f$ en $x \in \mathbb { R } \setminus \left\{ - 1 , 1 \right\}$ en utilisant la formule de dérivation composée a d<33l 

$$
f ^ {\prime} (x) = \left(\frac {2 x}{1 + x ^ {2}}\right) ^ {\prime} \frac {1}{\sqrt {1 - \left(\frac {2 x}{1 + x ^ {2}}\right) ^ {2}}} = \frac {2 (1 - x ^ {2})}{1 + x ^ {2}} \frac {1}{\sqrt {(1 - x ^ {2}) ^ {2}}} = \frac {2}{1 + x ^ {2}} \frac {1 - x ^ {2}}{| 1 - x ^ {2} |}.
$$

Compte tenu de la parité de la fonction $f ,$ , on se contente de l’étudier sur $\mathbb { R } ^ { + }$ Sur cet intervalle, la dérivée de f est donnée par 

$$
f ^ {\prime} (x) = \frac {2}{1 + x ^ {2}} \quad \text { si } 0 \leqslant x <   1 \quad \text { et } \quad f ^ {\prime} (x) = - \frac {2}{1 + x ^ {2}} \quad \text { si } x > 1.
$$

Cette fonction est positive sur $[ 0 , 1 [$ et admet pour limite le réel 2 en 0 et pour limite le réel 1 en 1. Elle est négative sur $\mathrm { ~ l ~ } , + \infty [$ et admet pour limite le rée -1 en 1 et pour limite 0 en +∞. La fonction $f$ est donc croissante sur [0, 1] et décroissante sur $\mathrm { ~ l ~ } , + \infty [$ . Puisque la fonction $\psi$ prend la valeur 1 en 1 et que la fonction arc-sinus est continue en 1, on $\mathbf { a } ^ { ( 3 4 ) }$ 

$$
\lim _ {x \to 1} f (x) = \arcsin (1) = \frac {\pi}{2}.
$$

Par ailleurs la fonction ψ tend vers 0 en +∞ et prend la valeur 0 en 0. Comme la fonction arc-sinus est continue en 0 avec arcsin(0) = 0, on a 

$$
\lim _ {x \to 0} f (x) = 0 \quad \text { et } \quad \lim _ {x \to + \infty} f (x) = 0.
$$

L’axe des abscisses est asymptote à la courbe en +∞. 

<table><tr><td>x</td><td>0</td><td>1</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td colspan="3">2 + +1||-1 - 0</td></tr><tr><td>f(x)</td><td colspan="2">π/200</td><td>0</td></tr></table>

## Recherche de points particuliers

L’étude qui précède indique que la représentation graphique de f possède un point anguleux en $( 1 , f ( 1 ) )$ . D’après le tableau de variation, les demi-tangentes auront pour pentes 1 à gauche du point anguleux et -1 à droite 

La courbe ne possède pas de point d’inflexion puisque la dérivée seconde de f qui est l’application 

$$
f ^ {\prime \prime}: x \in [ 0, 1 [ \cup ] 1, + \infty [ \longmapsto \left\{ \begin{array}{c l} - \frac {4 x}{(1 + x ^ {2}) ^ {2}} & \text {si} 0 \leqslant x <   1 \\ \frac {4 x}{(1 + x ^ {2}) ^ {2}} & \text {si} x > 1 \end{array} \right.
$$

ne s’annule jamais. La fonction f est concave sur [0, 1 et convexe sur $\textstyle \left| 1 , + \infty \right[ .$ Représentation graphique 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/836cd57204f05cffd268061082171770f8f03971f14faa9a08f1d2799efa0dbc.jpg)


## Solution de l'exercice 14

La fonction co-tangente hyperbolique a été étudiée au cours de l’exercice 11, Elle est continue et strictement décroissante sur $\mathbf { \epsilon } ] 0 , + \infty [ \dot { \mathbf { a } }$ valeurs dans $\begin{array} { r } { \mathrm { l } 1 , + \infty [ \ ] . } \end{array}$ Elle est continue et strictement décroissante sur $] - \infty , 0 [$ et elle est à valeurs dans $\begin{array} { r } { ] - \infty , - 1 [ . } \end{array}$ aleurs<sub>.</sub> de R* dans $] \bar { - } \infty , - 1 [ \cup ] 1 , + \infty [ .$ . La bijection réciproque de la fonction cotangente hyperbolique est continue, strictement décroissante sur $] - \infty , - 1 [$ et elle est continue, strictement décroissante sur $\displaystyle { \mathrm { l } } 1 , + \infty [ $ . Le tableau de variation de la fonction argument co-tangente hyperbolique déduit de ces considérations est le suivant 

<table><tr><td>x</td><td>-∞</td><td>-1</td><td>1</td><td>+∞</td></tr><tr><td>f(x)</td><td>0</td><td>-∞</td><td>+∞</td><td>0</td></tr></table>

La fonction co-tangente hyperbolique est dérivable sur $\mathbb { R } ^ { \ast } ,$ , de dérivée l’application $x \in \mathbb { R } ^ { * } \mapsto 1 ^ { - } \coth ^ { 2 } ( x )$ , et ne s’annule pas sur $\mathbb { R } ^ { \ast }$ . La proposition 14.2 indique que la fonction argument co-tangente hyperbolique est dérivable sur $\big | - \infty , - 1 [ \cup ] 1 , + \infty [$ et que pour tout $y \in ] - \infty , - 1 [ \cup ] 1 , + \infty [$ on a 

$$
\operatorname{argcoth} ^ {\prime} (y) = \frac {1}{\coth^ {\prime} (\operatorname{argcoth} (y))} = \frac {1}{1 - \coth^ {2} (\operatorname{argcoth} (y))} = \frac {1}{1 - y ^ {2}}.
$$

La représentation graphique de la fonction argument co-tangente hyperbolique s'obtient en prenant le symétrique, par rapport à la droite $y = x$ , de la repré- sentation graphique de la fonction co-tangente hyperbolique 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/295f6e73df729d8912e060a369d54f0d7640dfcc3d1595c62e2ffe142e969e8e.jpg)



Fig. 2 1 Représentation graphique des fonctions co-tangente hyperbolique et argument co-tangente hyperbolique.


## Solution de l'exercice 15

1 - La fonction $f : x \mapsto x { + } \ln ( x )$ est défnie sur $\mathbb { R } _ { + } ^ { * }$ . Elle est continue et dérivable sur cet intervalle, de dérivée l’application $f ^ { \prime } : \dot { x } \in \mathbb { R } _ { + } ^ { * } \mapsto 1 + 1 / x$ . L'applicasu $f ^ { \prime }$ étant strictement positive sur $\mathbb { R } _ { + } ^ { * }$ , on en déduit que l’application $f$ est strictement croissante sur $\mathbb { R } _ { + } ^ { * }$ . Les limites de $f$ aux bornes de l’intervalle de définition se déduisent aisément de celles de la fonction logarithme 

On obtient le tableau de variation suivant : 

<table><tr><td>x</td><td colspan="2">0</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>+∞</td><td>+</td><td>1</td></tr><tr><td>f(x)</td><td>-∞</td><td>↗</td><td>+∞</td></tr></table>

2 - L’application f est continue et strictement croissante sur $\mathbb { R } _ { + } ^ { * }$ et $f ( \mathbb { R } _ { + } ^ { * } ) = \mathbb { R }$ Elle définit donc une bijection de $\mathbb { R } _ { + } ^ { * }$ dans R et sa bijection réciproque $f ^ { - 1 }$ est une application continue sur R et strictement croissante sur R (voir la proposition 14.1). Par ailleurs, puisque l'application $f$ est dérivable sur $\mathbb { R } _ { + } ^ { * }$ et que sa dérivée ne s’annule pas sur $\mathbb { R } _ { + } ^ { * }$ , 1 4 . 2 réciproque $f ^ { - 1 }$ est dérivable sur R et pour tout $y \in \mathbb R$ on a 

$$
(f ^ {- 1}) ^ {\prime} (y) = \frac {1}{f ^ {\prime} (f ^ {- 1} (y))} = \frac {1}{1 + \frac {1}{f ^ {- 1} (y)}}.
$$

On déduit de ces considérations le tableau de variation suivant pour $f ^ { - 1 }$ 

<table><tr><td>x</td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>f^{-1}(x)</eq></td><td>0</td><td><eq>+\infty</eq></td></tr></table>

3 - Puisque f définit une bijection de $\mathbb { R } _ { + } ^ { * }$ IR, 

$$
\forall y \in \mathbb {R} \quad \exists ! x \in \mathbb {R} _ {+} ^ {*} \quad y = f (x)
$$

en particulier 

$$
\forall n \in \mathbb {N} \exists ! x _ {n} \in \mathbb {R} _ {+} ^ {*} f (x _ {n}) = n.\tag{2}
$$

Ainsi, pour tout $n \in \mathbb { N } ^ { * }$ l’équation $( { \mathcal { E } } _ { n } )$ admet une unique solution $x _ { n }$ . Ain $x _ { 1 }$ pour tout l'équa $( \mathcal { E } _ { 1 } )$ 

$$
x + \ln (x) = 1.
$$

Cette équation admet pour solution évidente 1. Puisque la solution de cette équation est unique on en déduit que $x _ { 1 } = 1$ . Pour tout $n \in \mathbb { N } ^ { * }$ , on a d’après quation est <sub>(2)</sub> $x _ { n } = f ^ { - 1 } ( n )$ ). Puisque la fonction $f ^ { - 1 }$ est strictement croissante, on en déduit que la suite $( x _ { n } ) _ { n }$ est strictement croissante. De plus 

$$
\lim _ {n \to + \infty} x _ {n} = \lim _ {n \to + \infty} f ^ {- 1} (n) = + \infty .
$$

4 - Pour tout $n \in \mathbb { N } ^ { * }$ , on a ln $( n ) \geqslant 0$ et 

$$
f (n) = n + \ln (n) \geqslant n = f (x _ {n}).
$$

cela implique que $n \geqslant x _ { n }$ 5 - Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on $\mathbf { a } ^ { ( 3 6 ) } \ln ( x ) < x$ . Puisque $f$ est définie sur $\mathbb { R } _ { + } ^ { * }$ on en déduit que $\phi$ est-elle même définie sur $\mathbb { R } _ { + } ^ { * }$ on en<sub>.</sub> logarithme et f sont dérivables sur $\mathbb { R } _ { + } ^ { * }$ , on en déduit que $\phi$ est dérivable sur $\mathbb { R } _ { + } ^ { \ast }$ 

$$
\begin{array}{c} \phi^ {\prime} (x) = \left(x - \ln (x)\right) ^ {\prime} f ^ {\prime} (x - \ln (x)) - 1 = \left(1 - \frac {1}{x}\right) \left(1 + \frac {1}{x - \ln (x)}\right) - 1 \\ = \frac {\ln (x) - 1}{x (x - \ln (x))}. \end{array}
$$

Intéressons-nous à la fonction $\phi$ sur l’intervalle $[ 1 , + \infty [$ . Dans l’expression de $\phi ^ { \prime }$ donnée par la relation précédente, le dénominateur est strictement positif puisque pour tout $x \in \mathbb { R } _ { + } ^ { * }$ on $\overset { \cdot } { \mathrm { ~ a ~ } } ^ { ( 3 8 ) } \ln ( x ) < x$ . Le signe de $\phi ^ { \prime } ( x )$ dépend donc de celui de $\ln ( x ) - 1$ . Ce réel est strictement négatif si $x \in [ 1 , e [$ et strictement positif si $x \in ] e , + \infty [$ . De plus 

$$
\phi^ {\prime} (1) = \frac {\ln (1) - 1}{1 - \ln (1)} = - 1, \quad \phi (1) = f (1) - 1 = 0
$$

$$
\text { et } \quad \phi (e) = f (e - 1) - e = (e - 1) + \ln (e - 1) - e = \ln \left(\frac {e - 1}{e}\right).
$$

Par ailleurs, pour tout $x \in [ 1 , + \infty [$ 

$$
\phi^ {\prime} (x) = \frac {\ln (x) - 1}{x (x - \ln (x))} = \left(\frac {\ln (x)}{x} - \frac {1}{x}\right) \frac {1}{x} \frac {1}{1 - \frac {\ln (x)}{x}}
$$

et comme $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \ln ( x ) / x = 0 , } \end{array}$ on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \phi ^ { \prime } ( x ) = 0 } \end{array}$ . Enfin, 

$$
\phi (x) = f (x - \ln (x)) - x = \ln \left(\frac {x - \ln (x)}{x}\right) = \ln \left(1 - \frac {\ln (x)}{x}\right)
$$

et comme $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \ln ( x ) / x = 0 , } \end{array}$ on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \phi ( x ) = 0 } \end{array}$ . On est en mesure de dresser le tableau de variation de $\phi$ 

<table><tr><td>x</td><td>1</td><td>e</td><td>+∞</td></tr><tr><td><eq>\phi&#x27;(x)</eq></td><td>-1</td><td>0</td><td>+ 0</td></tr><tr><td><eq>\phi(x)</eq></td><td>0</td><td><eq>\ln\left(\frac{e-1}{e}\right)</eq></td><td>0</td></tr></table>

6 - Le tableau de variation de <P indique que $\phi ( x ) \leqslant 0$ pour tout $x \in [ 1 , + \infty [ .$ En particulier, pour tout $n \in \mathbb { N } ^ { * }$ on a $\phi ( n ) = f ( n - \ln ( n ) ) - n \leqslant 0$ et par conséquent 

$$
f (n - \ln (n)) \leqslant n = f (x _ {n}).
$$

Puisque la fonction f est croissante, on en déduit que pour tout $n \in \mathbb { N } ^ { * }$ on a $x _ { n } \geqslant n - \ln n$ 

7 - D 'après les questions 4 et 6 , on a 

$$
\forall n \in \mathbb {N} ^ {*} \quad n - \ln (n) \leqslant x _ {n} \leqslant n.
$$

On en déduit que 

$$
- \frac {\ln (n)}{n} \leqslant \underbrace {\frac {x _ {n}}{n} - 1} _ {= a _ {n}} \leqslant 0.
$$

$( a _ { n } ) _ { n }$ converge vers O . 

8 - Pour tout $ { \mathcal { n } } \in  { \mathbb { N } } ^ { * }$ on a $n a _ { n } + \ln ( n ) = x _ { n } - n + \ln ( n )$ . Comme $f ( x _ { n } ) = n = x _ { n } + \ln ( x _ { n } )$ , on a $x _ { n } - n = - \ln ( x _ { n } )$ et 

$$
n a _ {n} + \ln (n) = \ln (n) - \ln (x _ {n}) = - \ln \left(\frac {x _ {n}}{n}\right) = - \ln (a _ {n} + 1).
$$

Comme la suite $( a _ { n } ) _ { n }$ tend vers 0 et que la fonction logarithme vaut 0 en 1 , la proposition 13. 1 1 p. 604 indique que $\scriptstyle \operatorname* { l i m } _ { n \to + \infty }$ n $a _ { n } + \ln ( n ) = 0$ 

${ \mathfrak { g } } _ { - } \mathrm { D }$ 'après la question précédente, la suite $( \varepsilon _ { n } ) _ { n }$ de terme général 

$$
\varepsilon_ {n} = x _ {n} - n + \ln (n) = (n a _ {n} + n) - n + \ln (n) = n a _ {n} + \ln (n)
$$

admet pour limite O. Par conséquent, $x _ { n } = n - \ln ( n ) + \varepsilon _ { n }$ avec $\scriptstyle \operatorname* { l i m } _ { n \to + \infty } \varepsilon _ { n } = 0$ Interprétation : lorsque n est grand la solution d e l 'équation $( { \mathcal { E } } _ { n } ) : x { + } \ln ( x ) = n$ vaut approximativement $n { \mathrm { - l n } } ( n )$ . On peut illustrer cette étude en ayant recours à MAPLE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/b7fe62541423da6d23920cbf64dd870b7cafd45a2cf7ce2d9eec5cfbff9b0b58.jpg)


```txt
712 Solution des exercices
> for i from 1 to 4 do
    n:=10^i;
    solex := fsolve(f(x)=n,x);
    solap := evalf(n-ln(n));
    eps := solex-solap;
end do;
n := 10    n := 1000
solex := 7.929420095    solex := 993.0991695
solap := 7.697414907    solap := 993.0922447
eps := 0.232005188    eps := 0.0069248
n := 100    n := 10000
solex := 95.44148665    solex := 9990.790581
solap := 95.39482981    solap := 9990.789660
eps := 0.04665684    eps := 0.000921 
```

## Solution de l'exercice 16

1 La fonction arc-tangente est continue sur R Désignons par g la fonction $x \mapsto { \sqrt { 1 - x ^ { 2 } } } / x$ . Cette fonction est définie sur $D = \bar { [ - 1 , 0 [ \cup ] 0 , 1 ] }$ . Elle est continue sur D en tant que quotient de deux applications continues sur cet ensemble, la fonction au dénominateur ne s'annulant pas sur D . On en déduit que la fonction f est continue sur D en tant que composée de l'application g continue sur cet ensemble, à valeurs dans IR, et de la fonction arc-tangente qui est continue sur R On a par ailleurs 

et 

$$
\begin{array}{c c} \underset {x \to 0 ^ {+}} {\lim} g (x) = + \infty & \text {et} \quad \underset {x \to 0 ^ {-}} {\lim} g (x) = - \infty \\ \underset {y \to + \infty} {\lim} \arctan (y) = \frac {\pi}{2} & \text {et} \quad \underset {y \to - \infty} {\lim} \arctan (y) = - \frac {\pi}{2}. \end{array}
$$

On en déduit que f n'est pas prolongeable par continuité en 0 puisqu'elle admet deux réels distincts pour limites à gauche et à droite en O . 

2 <sub>- La</sub> <sub>fonction</sub> <sub>f</sub> <sub>est</sub> <sub>impaire</sub> <sub>car</sub> <sub>les</sub> <sub>fonctions</sub> <sub>g</sub> <sub>et</sub> <sub>arc-tangente</sub> <sub>sont</sub> <sub>impaires.</sub> On se contentera donc d 'étudier l'application f sur l'intervalle J O , 1] . L'application f est dérivable sur ] O , 1 [ car c'est la composée de l'application g qui est dérivable sur ] O , 1 [ à valeurs dans $\mathbb { R } _ { + } ^ { * }$ et de la fonction arc-tangente qui est dérivable sur $\mathbb { R } _ { + } ^ { * }$ . Pour $x \in ] 0 , 1 [$ [, on a 

$$
\begin{array}{r l} f ^ {\prime} (x) & = g ^ {\prime} (x) \frac {1}{1 + g (x) ^ {2}} \\ & = \frac {(\sqrt {1 - x ^ {2}}) ^ {\prime} x - \sqrt {1 - x ^ {2}}}{x ^ {2}} \frac {x ^ {2}}{x ^ {2} + (1 - x ^ {2})} = - \frac {1}{\sqrt {1 - x ^ {2}}}. \end{array}
$$

Bien que la quantité $- 1 / { \sqrt { 1 - x ^ { 2 } } }$ soit définie pour x = 0 l'application f n'est pas dérivable en 0 puisqu'elle n'est pas définie en 0 et qu'elle ne peut être prolongée par continuité en O. Insistons sur le fait qu'un calcul formel de la dérivée d'une fonction ne permet pas de déterminer l'ensemble de dérivabilité de la fonction. 

La dérivée de f est strictement négative sur l 'intervalle JO, 1 [ ; on en déduit que f est strictement décroissante sur l 'intervalle J O , l J . Par ailleurs , on a clairement 

$$
\lim _ {x \to 0 ^ {+}} f ^ {\prime} (x) = - 1 \quad \text { et } \quad \lim _ {x \to 1 ^ {-}} f ^ {\prime} (x) = - \infty .
$$

Le tableau de variation de f est l e suivant : 

<table><tr><td>x</td><td>0</td><td>1</td></tr><tr><td>f&#x27;(x)</td><td>-1</td><td>-∞</td></tr><tr><td>f(x)</td><td><eq>\frac{\pi}{2}</eq></td><td>0</td></tr></table>

- Il résulte du tableau de variation que la représentation graphique de f présente une demi-tangente de pente - 1 en 0 et une demi-tangente verticale en 1 . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/efbcf22f36272137e06ca95f9bae37ebfd1d06e92d70533dbb20288d2fa52149.jpg)


4 - Pour tout $x \in ] 0 , 1 [$ , on a 

$$
f ^ {\prime} (x) = - \frac {1}{\sqrt {1 - x ^ {2}}} = (\arccos (x)) ^ {\prime}.
$$

On en déduit que les applications $f$ et arc-cosinus sont « égales à une constante près » sur J 0, 1 [ (et sur J 0, 1 J puisque ces deux fonctions sont continues sur J 0, 1] ) , i . e . 

$$
\exists C \in \mathbb {R} \quad \forall x \in ] 0, 1 ] \quad f (x) = C + \arccos (x).
$$

Or $f ( 1 ) = 0$ et arccos( l ) = 0 donc la constante vaut 0 et pour tout $x \in ] 0 , 1 ]$ on a $f ( x ) = \operatorname { a r c c o s } ( x )$ . Compte tenu de la relation arcsin(x) + arccos $\begin{array} { r } { ( x ) = \frac { \pi } { 2 } } \end{array}$ valable pour tout $x \in [ - 1 , 1 ]$ , on a aussi $\begin{array} { r } { f ( x ) = \frac { \pi } { 2 } - \arcsin ( x ) } \end{array}$ pour tout $x \in \left] 0 , 1 \right]$ Enfin, puisque f est impaire sur l'intervalle $[ - 1 , 0 [$ on a 

$$
f (x) = - \arccos (- x).
$$

Sur $[ - 1 , 0 [$ , on a aussi $\begin{array} { r } { f ( x ) = - \pi + \operatorname { a r c c o s } ( x ) = - \frac { \pi } { 2 } - \arcsin ( x ) . } \end{array}$ 

Solution de l'exercice 17 

1 - On a 

$$
| A (\nu) | = \frac {R _ {L}}{\sqrt {(2 R + R _ {L}) ^ {2} + (2 \pi \nu R C) ^ {2} (R _ {L} + R) ^ {2}}}.
$$

2 - Notons $\alpha = 2 R + R _ { L }$ et $\beta = 2 \pi R C ( R _ { L } + R )$ et considérons la fonction j définie sur $[ 0 , + \infty [ \mathrm { ~ p a r }$ 

$$
f (x) = \frac {R _ {L}}{\sqrt {\alpha^ {2} + \beta^ {2} x ^ {2}}}.
$$

Cette application est continue et dérivable sur $[ 0 , + \infty ]$ et pour tout $x \in [ 0 , + \infty ]$ on a 

$$
f ^ {\prime} (x) = \frac {- 2 \beta R _ {L} x}{(\alpha^ {2} + \beta^ {2} x ^ {2}) ^ {3 / 2}}.
$$

L'application f est donc décroissante sur $[ 0 , + \infty [$ . Elle atteint par conséquent sa valeur maximale en O. Cette valeur maximale est 

$$
M = \frac {R _ {L}}{\alpha} = \frac {R _ {L}}{2 R + R _ {L}}.
$$

$3 \textrm { - } \mathrm { L a }$ bande passante du filtre est l'ensemble des fréquences v telles que 

$$
\frac {M}{\sqrt {2}} \leqslant | A (\nu) | \leqslant M.
$$

Nous avons montré à la question précédente que la fonction $\nu \mapsto | A ( \nu ) |$ est décroissante et que $\vert A ( 0 ) \vert = M$ . On en déduit que la bande passante du filtre est l 'intervalle $[ 0 , \nu ^ { * } ]$ où 

$$
\left| A \left(\nu^ {*}\right) \right| = \frac {M}{\sqrt {2}}.
$$

Résolvons cette équation. On a 

$$
\begin{array}{r l} {| A (\nu^ {*}) | = \frac {R _ {L}}{\sqrt {2} (2 R + R _ {L})}} & {\Longleftrightarrow \alpha^ {2} + \beta^ {2} \nu^ {* 2} = 2 (2 R + R _ {L}) ^ {2}} \\ & {\Longleftrightarrow \nu^ {* 2} = \frac {2 (2 R + R _ {L}) ^ {2} - \alpha^ {2}}{\beta^ {2}}} \\ & {\Longleftrightarrow \nu^ {*} = \frac {1}{2 \pi R C} \frac {R _ {L} + 2 R}{R _ {L} + R}.} \end{array}
$$

4 - Considérons la fonction g définie sur $[ 0 , + \infty [$ par 

$$
g (x) = 2 0 \log_ {1 0} (f (x)) = \frac {2 0}{\ln (1 0)} \left(\ln \left(R _ {L}\right) - \frac {1}{2} \ln \left(\alpha^ {2} + \beta^ {2} x ^ {2}\right)\right).
$$

Cette application est continue et dérivable sur $[ 0 , + \infty [$ et pour tout $x \in [ 0 , + \infty [$ on a o2 

$$
g ^ {\prime} (x) = - \frac {2 0}{\ln (1 0)} \frac {\beta^ {2} x}{\alpha^ {2} + \beta^ {2} x ^ {2}}.
$$

On a par conséquent le tableau de variation suivant : 

<table><tr><td>x</td><td>0</td><td>+∞</td></tr><tr><td>g&#x27;(x)</td><td>0</td><td>- 0</td></tr><tr><td>g(x)</td><td><eq>\frac{20}{\ln(10)} \ln \left( \frac{R_L}{\alpha} \right)</eq></td><td>-∞</td></tr></table>

La représentation graphique du module de l'atténuation complexe exprimée en décibels en fonction de la fréquence est la suivante. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/2f3576b45ba01328936fb7aa3660843075748e37ea81eab3be060db64f0434ad.jpg)


5 - On a 

$$
A (\nu) = \frac {R _ {L}}{\alpha + \mathrm{i} \beta \nu} = \frac {R _ {L} (\alpha - \mathrm{i} \beta \nu)}{\alpha^ {2} + \beta \nu^ {2}} = \frac {R _ {L} \alpha}{\alpha^ {2} + \beta \nu^ {2}} - \mathrm{i} \frac {R _ {L} \beta \nu}{\alpha^ {2} + \beta \nu^ {2}}.
$$

On en déduit que 

$$
\tan (\Phi (\nu)) = - \frac {\beta \nu}{\alpha} = - \frac {2 \pi R C (R _ {L} + R)}{2 R + R _ {L}} \nu
$$

et 

$$
\Phi (\nu) = \arctan \left(- \frac {2 \pi R C (R _ {L} + R)}{2 R + R _ {L}} \nu\right) = - \arctan \left(\frac {2 \pi R C (R _ {L} + R)}{2 R + R _ {L}} \nu\right)
$$

car la fonction arc-tangente est impaire. 

Étudions la fonction <I> sur $[ 0 , + \infty [$ [. Elle est strictement décroissante sur cet i<sub>n-</sub> tervalle car la fonction arc-tangente est croissante sur $[ 0 , + \infty [$ . Elle est contin<sub>ue</sub> dérivable sur $[ 0 , + \infty [ ,$ , de dérivée l'application 

$$
\Phi^ {\prime} (x): x \in [ 0, + \infty [ \longmapsto - \frac {k}{1 + k ^ {2} x ^ {2}}.
$$

On a le tableau de variation suivant : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/4600803cbced617f7aea0eb65e44a7cb7b8f2bfa1485daaedd01b7b5e8218691.jpg)


La représentation graphique du déphasage en fonction de la fréquence est la suivante. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/d2b3008798504255e65db48b00dec2bf11c146239abaf74dff78d2d42192403b.jpg)


# Comparaison locale de fonctions

## 15.1 Prépondérance et Domination

Pour $x _ { 0 } \in \overline { { \mathbb { R } } } = \mathbb { R } \cup \{ + \infty , - \infty \}$ , on dit qu'une fonction $f$ est définie au voisinage de $x _ { 0 } \ \mathbf { s } ^ { \mathrm { * } } \mathbf { i } \mathbf { l }$ existe un voisinage <sup>< ' l</sup> V de $x _ { 0 }$ tel que $f$ soit définie sur $V \backslash \{ x _ { 0 } \}$ . Si $f$ est définie sur un voisinage de $\scriptstyle x _ { 0 }$ alors elle est définie au voisinage de $\scriptstyle x _ { 0 }$ Une fonction définie au voisinage de $\scriptstyle x _ { 0 }$ est définie sur un voisinage de $\scriptstyle x _ { 0 }$ sauf peut-être en $x _ { 0 }$ 

Exemple Les fonctions $x \mapsto 1 / x$ et $x \mapsto \sin ( x ) / x$ sont définies au voisinage de 0 mais pas sur un voisinage de O. 

DÉFINITION 15 . 1 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } _ { i }$ , f et $\phi$ deux applications définies au voisinage de $x _ { 0 }$ . On dit que $f$ est négligeable<sup>< l</sup> devant $\phi$ au voisinage de $x _ { 0 }$ (ou encore que $\phi$ est prépondérante devant $f$ au voisinage de $x _ { 0 } )$ $s \romannumeral 2$ existe un voisinage V de $\scriptstyle x _ { 0 }$ et une application $\epsilon$ définie sur $V \setminus \{ x _ { 0 } \}$ telle $q u e ,$ 

$$
\left\{ \begin{array}{l l} e t & \forall x \in V \setminus \{x _ {0} \} \qquad f (x) = \epsilon (x) \times \phi (x), \\ & \lim _ {x \to x _ {0}} \epsilon (x) = 0. \end{array} \right.
$$

On note $f = \mathcal { O } _ { x _ { 0 } } ( \phi ) \ o u \ f ( x ) = \mathcal { O } _ { x _ { 0 } } ( \phi ( x ) ) \ o u \ f = \mathcal { O } ( \phi )$ au voisinage de $x _ { 0 }$ 

On remarquera que d'après la définition 1 5 . 1 , la seule fonction négligeable devant la fonction nulle est la fonction nulle elle même. 

## Exemples

1 . Les fonctions $x \mapsto \ln ( | x | )$ et $x \mapsto - 1 / | x |$ sont définies sur IR* ; elle sont $\mathbb { R } ^ { * }$ donc définies au voisinage de O. On a $\operatorname * { l i m } _ { x  0 } \ln ( | x | ) = \operatorname * { l i m } _ { x  0 } - 1 / | x | = - \infty$ et $\ln ( | x | ) = \mathcal { O } _ { 0 } ( - 1 / | x | )$ car 

$$
\ln (| x |) = - \frac {\epsilon (x)}{| x |} \quad \text { avec } \quad \epsilon (x) = - | x | \ln (| x |) \quad \text { et } \quad \lim _ {x \to 0} \epsilon (x) = 0.
$$

2. On a sin $\iota ( x ) = \mathcal { O } _ { 0 } ( \cos ( x ) )$ car pour tout $\textstyle x \in ] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [$ on a sin(x) <sub>=</sub> E(x) cos(x<sub>)</sub> où $\epsilon : x \mapsto \tan ( x )$ vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon ( x ) = 0 } \end{array}$ 

3. On a $\sin ( x ) = \mathcal { O } _ { 0 } ( \sqrt { | x | } )$ car pour tout $x \in \mathbb { R } ^ { * }$ on a $\sin ( x ) = \epsilon ( x ) \sqrt { | x | }$ où la fonction E qui est définie par $\epsilon ( x ) = \sin ( x ) / \sqrt { | x | }$ vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon ( x ) = 0 } \end{array}$ car 

$$
| \epsilon (x) | = \sqrt {| x |} \left| \frac {\sin (x)}{x} \right| \quad \text { et } \quad \lim _ {x \to 0} \sqrt {| x |} = 0, \quad \lim _ {x \to 0} \frac {\sin (x)}{x} = 1.
$$

4. On a $\ln ( x ) = \mathcal { O } _ { + \infty } ( x )$ car pour $x \in \mathbb { R } _ { + } ^ { * }$ on a $\ln ( x ) = \epsilon ( x ) x \ \mathrm { o u } \ \epsilon : x \mapsto \ln ( x ) / x$ a pour limite 0 en +o. 

La notation $\textit { f } = \ O _ { x _ { 0 } } ( g )$ peut laisser croire que $O _ { x _ { 0 } } ( g )$ est une fonction . Ce n 'est pas le cas . On devrait écrire $f \in \mathcal { O } _ { x _ { 0 } } ( g )$ où ${ \mathcal { O } } _ { x _ { 0 } } ( g )$ dé- signe l 'ensemble de toutes les fonctions négligeables devant g au voisinage de $x _ { 0 }$ . L'emploi du symbole = est lié au fait que l'on a un certain nombre de relations algébriques entre fonctions négligeables (voir la proposition 1 5 . 2) qu'il est commode d'exprimer en utilisant le symbole d'égalité On a par ailleurs sin $( x ) = \mathcal { O } _ { 0 } ( \cos ( x ) )$ et s $\mathrm { n } ( x ) = \mathcal { O } _ { 0 } ( \sqrt { | x | } )$ , mais écrire $\mathcal { O } _ { 0 } ( \cos ( x ) ) = \mathcal { O } _ { 0 } ( \sqrt { | x | } )$ n'a pas de sens. 

La proposition suivante résulte de la définition 1 5 . 1 . 

P ROPOSITION 15. 1 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } , f$ e t cf> deux applications définies au voisinage de xa . Si cf> ne s 'annule pas au voisinage de $x _ { 0 }$ alors 

$$
f = \mathcal {O} _ {x _ {0}} (\phi) \quad \Longleftrightarrow \quad \lim _ {x \to x _ {0}} \frac {f (x)}{\phi (x)} = 0.
$$

Remarque En utilisant la notion de limite à gauche (resp . à droite) , il est naturel de définir la notion de prépondérance dans un voisinage à gauche (resp. à droite) du réel $x _ { 0 }$ de la manière suivante. 

- On dit que f est négligeable devant cf> à gauche de $x _ { 0 }$ et on note $f = \mathcal { O } _ { x _ { 0 } ^ { - } } ( \phi )$ .<sub>Sl</sub> $\operatorname* { l i m } _ { x \to x _ { 0 } ^ { - } } { \frac { f ( x ) } { \phi ( x ) } } = 0 .$ 

- On dit que f est négligeable devant cf> à droite de $\scriptstyle x _ { 0 }$ et on note $f = \mathcal { O } _ { x _ { 0 } ^ { + } } ( \phi )$ .<sub>Sl</sub> $\operatorname* { l i m } _ { x \to x _ { 0 } ^ { + } } { \frac { f ( x ) } { \phi ( x ) } } = 0 .$ 

Par exemple si $\begin{array} { r } { \mathfrak { i } ( x ) = \mathcal { O } _ { 0 ^ { + } } ( \sqrt { x } ) \mathrm { e t } \ln ( x ) = \mathcal { O } _ { 0 ^ { + } } ( - \frac { 1 } { x } ) , } \end{array}$ 

PROPOSITION 15.2 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } , \lambda \in \mathbb { R }$ et $f , g , \phi , \psi$ quatre applications définies au voisinage de $x _ { 0 }$ . On $^ { a , }$ 

$$
\left\{ \begin{array}{l} f = \mathcal {O} _ {x _ {0}} (\phi) \\ g = \mathcal {O} _ {x _ {0}} (\phi) \end{array} \right. \quad \Longrightarrow \quad f + g = \mathcal {O} _ {x _ {0}} (\phi);
$$

$$
2. \qquad f = \mathcal {O} _ {x _ {0}} (\phi) \qquad \Longrightarrow \qquad \lambda \cdot f = \mathcal {O} _ {x _ {0}} (\phi)  ;
$$

$$
3. \qquad \left\{ \begin{array}{l} f = \mathcal {O} _ {x _ {0}} (\phi) \\ g = \mathcal {O} _ {x _ {0}} (\psi) \end{array} \right. \qquad \Longrightarrow \qquad f \times g = \mathcal {O} _ {x _ {0}} (\phi \times \psi); \tag {3.}
$$

$$
4. \quad \left\{ \begin{array}{l} f = \mathcal {O} _ {x _ {0}} (\phi) \\ \phi = \mathcal {O} _ {x _ {0}} (\psi) \end{array} \right. \quad \Longrightarrow \quad f = \mathcal {O} _ {x _ {0}} (\psi) .
$$

Démonstration Ces propriétés se démontrent en revenant à la définition de la relation de négligeabilité. Démontrons la première propriété ; les autres propriétés sont à vérifier en exercice sur le même modèle. D 'après la définition 1 5 . 1 , si $f = \mathcal { O } _ { x _ { 0 } } ( \phi )$ et $g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ alors il existe un voisinage $V$ de $x _ { 0 }$ et une application f définie sur $D = V \setminus \{ x _ { 0 } \}$ telle que, 

$$
\forall x \in D \quad f (x) = \epsilon (x) \phi (x) \quad \text {   avec   } \quad \lim _ {x \to x _ {0}} \epsilon (x) = 0
$$

et il existe une application a définie sur D telle que, 

$$
\forall x \in D \quad g (x) = \sigma (x) \phi (x) \quad \text {   avec   } \quad \lim _ {x \to x _ {0}} \sigma (x) = 0.
$$

On a donc pour tout $x \in D$ 

$$
(f + g) (x) = f (x) + g (x) = \epsilon (x) \phi (x) + \sigma (x) \phi (x) = (\epsilon (x) + \sigma (x)) \phi (x)
$$

avec, d'après les hypothèses, 

$$
\lim _ {x \to x _ {0}} (\epsilon (x) + \sigma (x)) = 0.
$$

Soit $\mu : x \in D \mapsto \epsilon ( x ) + \sigma ( x )$ . On a donc pour tout $x \in D$ 

$$
(f + g) (x) = \mu (x) \phi (x) \quad \text { et } \quad \lim _ {x \to x _ {0}} \mu (x) = 0.
$$

D 'après la définition 1 5 . 1 , on en déduit que $f + g = o ( \phi )$ 

## Remarques

1. En prenant $\lambda = - 1$ dans la deuxième propriété, on obtient en particulier que 

$$
f = \mathcal {O} _ {x _ {0}} (\phi) \quad \Longrightarrow \quad - f = \mathcal {O} _ {x _ {0}} (\phi).
$$

On a donc 

$$
\left\{ \begin{array}{l} f = \mathcal {O} _ {x _ {0}} (\phi) \\ g = \mathcal {O} _ {x _ {0}} (\phi) \end{array} \right. \quad \Longrightarrow \quad g - f = \mathcal {O} _ {x _ {0}} (\phi)
$$

ce que l 'on écrit aussi $g = f + \mathcal { O } _ { x _ { 0 } } ( \phi )$ 

2 . Si f et $\phi$ ne s'annulent pas au voisinage de $x _ { 0 }$ et si $f ~ = ~ \sigma _ { x _ { 0 } } ( \phi )$ alors $1 / \phi = \mathcal { O } _ { x _ { 0 } } \left( 1 / f \right)$ . On sera attentif au renversement de la relation de négli geabilité. 

On se gardera de faire des simplifications hasardeuses lors de la manipulation de relations de négligeabilité . Ainsi , si $f = \mathcal { O } _ { x _ { 0 } } ( \phi )$ et $g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ alors on a $f + g \ L = \mathcal { O } _ { x _ { 0 } } ( \phi )$ (voir la démonstration précédente) mais on n'écrira pas $f + g = 2 \mathcal { O } _ { x _ { 0 } } ( \phi )$ . De même, on a $f - g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ et on n'écrira surtout pas $f - g = 0$ Rappelons que la notation $f = \mathcal { O } _ { x _ { 0 } } ( \phi )$ est là pour signifier qu'au voisinage de $x _ { 0 }$ la fonction $f$ est égale $\dot { \hat { \mathbf { a } } } \epsilon \times \boldsymbol { \phi }$ où E est une fonction qui tend vers 0 quand x tend vers $x _ { 0 }$ . La notation $g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ signifie quant à elle qu'au voisinage de $x _ { 0 }$ la fonction $g$ est égale à $\epsilon \times \phi$ où E est une fonction qui tend vers 0 quand x tend vers $\scriptstyle x _ { 0 }$ sans que ce soit nécessairement la même fonction que pour $f$ (et en général ces 2 fonctions sont diférentes ; on pourra les noter $\epsilon _ { f }$ et $\epsilon _ { g }$ pour les distinguer) . Il est alors clair qu'au voisinage de $\scriptstyle x _ { 0 }$ 

$$
(f - g) (x) = (\epsilon_ {f} (x) - \epsilon_ {g} (x)) \phi (x) \neq 0.
$$

Par exemple, on a 

$$
\sin (x) = x + \mathcal {O} _ {0} (x) \quad \text { et } \quad \sin (3 x) = 3 x + \mathcal {O} _ {0} (x)
$$

donc d'après la proposition 1 5 . 2 , si $\mathrm { n } ( x ) + \sin ( 3 x ) = 4 x + \mathcal { O } _ { 0 } ( x )$ . On n'écrira pas sin $\mathfrak { i } ( x ) + \sin ( 3 x ) = 4 x + 2 \mathcal { O } _ { 0 } ( x )$ . La proposition 1 5 . 2 indique aussi que $\sin ( x ) - \sin ( 3 x ) = - 2 x + \cos ( x )$ mais on n 'écrira surtout pas que $\sin ( x ) - \sin ( 3 x ) = - 2 x$ . On se préservera de telles erreurs d'une part en se rappelant de la signification très particulière du symbole d'égalité utilisé avec la relation de négligeabilité et d'autre part en confrontant le résultat obtenue à la définition de la relation de négligeabilité. 

## Exemples usuels

)< Soient $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ . Il résulte de la proposition 1 4 . 8 , page 672, que<sup><3</sup> 

$$
x ^ {\alpha} = \mathcal {O} _ {+ \infty} (x ^ {\beta}) \qquad \mathrm{si} \alpha <   \beta \qquad \mathrm{et} \qquad x ^ {\alpha} = \mathcal {O} _ {0 ^ {+}} (x ^ {\beta}) \qquad \mathrm{si} \alpha > \beta .
$$

En efet ${ \mathrm { l i m } } _ { x  + \infty } x ^ { \alpha - \beta } = 0$ si et seulement s $\alpha - \beta < 0$ et $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 ^ { + } } x ^ { \alpha - \beta } = 0 } \end{array}$ si et seulement si $\alpha - \beta > 0$ 

Par exemple, $x = \mathcal { O } _ { + \infty } ( x ^ { 2 } ) , x ^ { 2 } = \mathcal { O } _ { 0 } ( x ) \mathrm { ~ e t ~ } x = \mathcal { O } _ { 0 ^ { + } } ( \sqrt { x } ) .$ 

X Nous avons établi à la proposition <sup>14. 10,</sup> page <sup>674,</sup> que pour $( \alpha , \beta ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R } _ { + } ^ { * }$ 

$$
\lim _ {x \to + \infty} \frac {(\ln (x)) ^ {\alpha}}{x ^ {\beta}} = 0 \qquad \text { et } \qquad \lim _ {x \to 0 ^ {+}} x ^ {\beta} | \ln (x) | ^ {\alpha} = 0.
$$

On peut encore exprimer ces relations sous la forme 

$$
(\ln (x)) ^ {\alpha} = \mathcal {O} _ {+ \infty} (x ^ {\beta}) \qquad \mathrm{et} \qquad | \ln (x) | ^ {\alpha} = \mathcal {O} _ {0 ^ {+}} (\frac {1}{x ^ {\beta}}).
$$

Par exemple, $\begin{array} { r } { \ln ( x ) = \mathcal { O } _ { + \infty } ( \sqrt { x } ) \mathrm { ~ e t ~ } | \ln ( x ) | = \mathcal { O } _ { 0 ^ { + } } \big ( \frac { 1 } { \sqrt { x } } \big ) , | \ln ( x ) | ^ { \pi } = \mathcal { O } _ { 0 ^ { + } } \big ( \frac { 1 } { \sqrt { x } } \big ) . } \end{array}$ 

X Nous avons également établi à la proposition <sup>14. 10</sup> que pour $( \alpha , \beta ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R } _ { + } ^ { * }$ 

$$
\lim _ {x \to + \infty} \frac {\mathrm{e} ^ {\alpha x}}{x ^ {\beta}} = + \infty \qquad \text { et } \qquad \lim _ {x \to - \infty} | x | ^ {\beta}   \mathrm{e} ^ {\alpha x} = 0.
$$

On peut encore exprimer ces relations sous la forme 

$$
x ^ {\beta} = \mathcal {O} _ {+ \infty} (\mathrm{e} ^ {\alpha x}) \qquad \text {et} \qquad | x | ^ {\beta} = \mathcal {O} _ {- \infty} (\mathrm{e} ^ {- \alpha x}).
$$

Par exemple, $x ^ { 2 } = \mathcal { O } _ { + \infty } ( \mathrm { e } ^ { x } )$ et $x ^ { 2 } = \mathcal { O } _ { - \infty } ( \mathrm { e } ^ { - x } )$ 

DÉFINITION 15.2 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } , f$ et $\phi$ deux applications définies au voisinage de $x _ { 0 }$ . On dit que $f$ est dominée par $\phi$ au voisinage de $x _ { 0 } \ s ^ { \prime } i l$ existe un voisinage V de $x _ { 0 }$ et une application C définie sur $V \setminus \{ x _ { 0 } \}$ telle que, 

$$
\left| \begin{array}{c} \left\{ \begin{array}{l l} & \forall x \in V \setminus \{x _ {0} \} \qquad f (x) = C (x) \phi (x), \\ e t & \\ & C e s t b o r n é e s u r V \setminus \{x _ {0} \}. \end{array} \right. \\ O n n o t e f = \mathcal {O} _ {x _ {0}} (\phi) o u f (x) = \mathcal {O} _ {x _ {0}} (\phi (x)) o u e n c o r e f = \mathcal {O} (\phi) a u v o i s i n a g e \\ d e x _ {0}. \end{array} \right.
$$

Remarque On peut montrer que $f$ est dominée par $\phi$ au voisinage de $x _ { 0 }$ si et seulement s 'il existe un réel positif M tel que pour tout $x \in V \setminus \{ x _ { 0 } \}$ on ait $| f ( x ) | \leqslant M | \phi ( x ) |$ 

## Exemples

1. On a $x \sin ( x ) = \mathcal { O } _ { 0 } ( x )$ car x sin $( x ) = C ( x ) x$ où $C : x \mapsto \sin ( x )$ est bornée au voisinage de 0 (pour tout $x \in \mathbb { R }$ on $\textbf { a } | \sin ( x ) | \leqslant 1 )$ 

2. On a sin $( x ) = \mathcal { O } _ { 0 } ( \cos ( x ) )$ car $\sin ( x ) = C ( x ) \cos ( x )$ avec $C : x \mapsto \tan ( x )$ et 1 c t" a 1onc 10n tangente est $\mathrm { b o r n } \acute { \mathrm { e } } \mathrm { e } ^ { ( 4 ) }$ <sup>)</sup> • • au v01smage d e .0 

Dire que $f$ est dominée par $\phi$ au voisinage de $x _ { 0 }$ ne signifie pas que l'on a $f \leqslant \phi$ au voisinage de $x _ { 0 }$ ; par exemple ${ } ^ { ( 5 ) } 2 x = \mathcal { O } _ { 0 } ( x )$ . Il ne faut donc pas se laisser abuser par la signification dans le langage usuel du terme « dominé » . 

<sup>On</sup> <sup>a</sup> <sup>la</sup> <sup>proposition</sup> <sup>suivante</sup> <sup>qui</sup> <sup>est</sup> <sup>une</sup> <sup>simple</sup> <sup>réécriture</sup> <sup>de</sup> <sup>la</sup> <sup>définiti</sup>on 1 5 .2. 

P ROPOSITION 15.3 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } .$ f et $\phi$ deux applications définies au voisinage de $x _ { 0 }$ . On suppose que $\phi$ ne s 'annule pas au voisinage de $x _ { 0 }$ . Une condition nécessaire et sufisante pour que $f = \mathcal { O } _ { x _ { 0 } } ( \phi )$ est que l 'application $x \mapsto f ( x ) / \phi ( x )$ soit bornée au voisinage de $x _ { 0 }$ 

## Remarques

1 . On rappelle (voir la proposition 13. 10, page 603) que si une application définie au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } }$ admet une limite finie en $\scriptstyle x _ { 0 }$ alors cette application est bornée sur un voisinage de $\scriptstyle x _ { 0 }$ . Ainsi, 

$$
\left(\exists \ell \in \mathbb {R} \quad \lim _ {x \to x _ {0}} \frac {f (x)}{\phi (x)} = \ell\right) \quad \Longrightarrow \quad f = \mathcal {O} _ {x _ {0}} (\phi).
$$

2 . On a les mêmes propriétés algébriques pour la relation de domination $\scriptscriptstyle \mathcal { O }$ que celles énoncées à la proposition 15.2 pour la relation de négligeabilité $\scriptscriptstyle \mathcal { O } .$ De plus , 

$$
f = \mathcal {O} _ {x _ {0}} (\phi) \quad \Longrightarrow \quad f = \mathcal {O} _ {x _ {0}} (\phi).
$$

## 15.2 Équivalence

## 15.2.1 Définition et propriétés

DÉFINITION 15.3 Soient $\boldsymbol { x } _ { 0 } \in \overline { { \mathbb { R } } } ,$ f et $\phi$ deux applications définies au voisinage de $x _ { 0 }$ . On dit que f est équivalente à $\phi$ au voisinage de xo s ${ \romannumeral 2}$ existe un voisinage V de $x _ { 0 }$ et une application A définie sur $V \setminus \{ x _ { 0 } \}$ telle que, 

$$
\left\{ \begin{array}{l l} e t & \forall x \in V \setminus \{x _ {0} \} \qquad f (x) = \Lambda (x) \phi (x), \\ & \lim _ {x \to x _ {0}} \Lambda (x) = 1. \end{array} \right.
$$

On note $f _ { \mathbf { \Phi } _ { \mathbf { x _ { 0 } } } } \sim \mathbf { \Phi } _ { \mathbf { \Phi } } \mathrm { ~ \phi ~ }$ ou $f ( x ) \underset { x _ { 0 } } { \sim } \phi ( x )$ ou encore $f \sim \phi$ au voisinage de xo . 

Il résulte de la définition 15.3 que la seule fonction équivalente à la fonction nulle est la fonction nulle. Tout calcul aboutissant au résultat $f _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim 0$ est donc erroné si $f$ n'est pas égale à la fonction nulle. 

## Exemples

1 . On a $\sin ( x ) \ \underset { 0 } { \sim }$ X car pour tout $x \in \mathbb { R } ^ { \ast }$ on a sin $( x ) = \Lambda ( x )$ X où $\Lambda : x \mapsto { \frac { \sin ( x ) } { x } }$ vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \Lambda ( x ) = 1 } \end{array}$ , voir page 606. 

2. On a $\mathrm { e } ^ { x } - 1 \ \underset { \mathrm { { \widehat { \alpha } } } } { \sim } \ x$ car pour tout $x \in \mathbb { R } ^ { \ast }$ on a $\mathbf { e } ^ { x } = \Lambda ( x )$ X où $\Lambda : x \mapsto { \frac { \mathrm { e } ^ { x } - 1 } { x } }$ rv vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \Lambda ( x ) = 1 } \end{array}$ , voir la proposition 14.7, page 669 . 

3. $\mathrm { ~ a ~ } x ^ { 3 } + 2 x ^ { 2 } - 1 \underset { + \infty } { \sim } x ^ { 3 }$ car pour tout $x \in \mathbb { R } ^ { \ast }$ on a $x ^ { 3 } + 2 x ^ { 2 } - 1 = \Lambda ( x ) \ x ^ { 3 }$ où $\textstyle \Lambda : x \mapsto 1 + { \frac { 2 } { x } } - { \frac { 1 } { x ^ { 3 } } }$ vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \Lambda ( x ) \ = \ 1 } \end{array}$ 

EXERCICE 1 $\operatorname { E } ( x ) \sim x$ et que $\operatorname { E } ( x ) \underset { + \infty } { \sim } x$ où E désigne la fonction partie entière. 

Remarque Il est correct d’après la définition d’écrire cos $( x ) \sim 1 - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 }$ puisque $\cos ( x ) = \Lambda ( x ) ( 1 - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 } )$ où $\textstyle \Lambda : x \mapsto { \frac { 2 \cos ( x ) } { 2 - x ^ { 2 } } }$ vérifie $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \Lambda ( x ) = 1 } \end{array}$ Toutefois cela $\mathbf { n } \mathbf { \dot { a } }$ pas d’intérêt car on a aussi, $\begin{array} { r } { \cos ( x ) \ \underset { 0 } { \sim } \ 1 - \frac { 1 } { 2 0 0 3 } x ^ { 2 0 0 3 } } \end{array}$ . En pratique, un équivalent ne doit comporter $\mathrm { \tt q u ' u n }$ seul terme si $\operatorname { l } ^ { \prime } \mathtt { u n }$ des deux est négligeable devant l’autre. En effet si $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim \phi$ alors quelle que soit la fonction g vérifiant $g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ , on a $f _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \phi + g$ o <sub>.</sub> $1 - \cos ( x ) \underset { 0 } { \sim } \frac { 1 } { 2 } x ^ { 2 }$ mais cette fois-ci on $\mathbf { n } ^ { \prime } \mathbf { a }$ pas $1 - \cos ( x ) \underset { 0 } { \sim } \frac { 1 } { 2 0 0 3 } x ^ { 2 0 0 3 }$ 

On a la proposition suivante qui est une simple réécriture de la définition 15.3. 

PROPOSITION 15.4 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } ,$ et $\phi$ deux applications définies au voisinage de $x _ { 0 }$ Si $\phi$ ne s 'annule pas au voisinage de $x _ { 0 }$ alors 

$$
f \underset {x _ {0}} {\sim} \phi \quad \Longleftrightarrow \quad \lim _ {x \rightarrow x _ {0}} \frac {f (x)}{\phi (x)} = 1.
$$

Remarque En utilisant la notion de limite à gauche (resp. à droite), on peut définir la notion d’équivalence à gauche (resp. à droite) de $x _ { 0 }$ 

- On dit que f est équivalente à φ à gauche de $x _ { 0 }$ et on note $f \underset { x _ { 0 } ^ { - } } { \sim } \phi$ si 

$$
\lim _ {x \rightarrow x _ {0} ^ {-}} \frac {f (x)}{\phi (x)} = 1.
$$

$- \mathrm { \ O n }$ dit que f est équivalente à φ à droite de $x _ { 0 }$ et on note $f _ { \mathbf { \Phi } _ { \mathbf { x _ { 0 } ^ { + } } } } \phi$ si 

$$
\lim _ {x \to x _ {0} ^ {+}} \frac {f (x)}{\phi (x)} = 1.
$$

Par $| \sin ( x ) | \underset { 0 ^ { + } } { \sim } x \operatorname { e t } | \sin ( x ) | \underset { 0 ^ { - } } { \sim } - x .$ 

Le résultat suivant est une conséquence immédiate de la proposition 15.4 

COROLLAIRE 15. 1 Soient $x _ { 0 } \ \in \ { \overline { { \mathbb { R } } } } ,$ et deux applications définies au voisinage de $s { \mathrm { \Omega } } _ { i l }$ 0  <sub>existe</sub> <sub>un</sub> <sub>réel</sub> <sub>f,</sub> <sub>non</sub> <sub>nul</sub> <sub>tel</sub> <sub>que</sub> $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } } f ( x ) = \ell } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \phi ( x ) = \ell } \end{array}$ alors $f _ { \mathbf { \Gamma } _ { x _ { 0 } } } \sim \mathbf { \Gamma } _ { \phi } .$ 

En d’autres termes, deux applications ayant en $x _ { 0 }$ la même limite, supposée non nulle, sont équivalentes. 

PROPOSITION 15.5 Soient $x _ { 0 } \in \overline { { \mathbb { R } } } ,$ , f et $\phi$ deux applications définies au voisinage de $\scriptstyle x _ { 0 }$ . On suppose que cjJ ne s 'annule pas au voisinage de xo . On a les propriétés suivantes : 

$$
1. f \underset {x _ {0}} {\sim} \phi \quad \Longrightarrow \quad \left\{ \begin{array}{l l} f = \mathcal {O} _ {x _ {0}} (\phi) \\ \phi = \mathcal {O} _ {x _ {0}} (f) \end{array} \right.
$$

$$
2. f \underset {x _ {0}} {\sim} \phi \quad \Longleftrightarrow \quad (f - \phi) = \mathcal {O} _ {x _ {0}} (\phi)
$$

Démonstration $\begin{array} { r } { \trianglerighteq S ^ { \mathrm { i } }  { f } \underset { x _ { 0 } } { \sim } \phi } \end{array}$ alors il existe une application A définie au voisinage de $\scriptstyle x _ { 0 }$ sur un ensemble $D = V \setminus \{ x _ { 0 } \}$ , où V désigne un voisinage de $x _ { 0 }$ , telle que pour tout $x \in D$ ， 

$$
f (x) = \Lambda (x) \phi (x) \quad \text { et } \quad \lim _ {x \to x _ {0}} \Lambda (x) = 1.
$$

L'application A est définie au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } }$ et a une limite en $x _ { 0 }$ ; d'après la proposition 1 3 . 1 0 , page 603, elle est bornée sur un voisinage de $\scriptstyle x _ { 0 }$ . D 'après la définition 1 5 . 2 cela signifie que $f = { \mathcal { O } } _ { x _ { 0 } } ( \phi )$ . Puisque $f$ et $\phi$ ne s'annulent pas sur $D _ { \mathrm { { i } } }$ , l'application A ne $\mathbf { s } ^ { \prime }$ annule pas non plus sur $D$ et pour tout $x \in D _ { \mathrm { i } }$ on a 

$$
\phi (x) = \frac {1}{\Lambda (x)} f (x).
$$

Puisque l'application A admet pour limite 1 en $\scriptstyle x _ { 0 }$ <sup>,</sup> il existe un voisinage W de $x _ { 0 }$ tel $\mathtt { q u e } ^ { ( 6 ) }$ pour tout $x \in W$ on ait $\begin{array} { r } { \frac { 1 } { 2 } < \Lambda ( x ) < \frac { 3 } { 2 } } \end{array}$ · On en déduit que pour tout $x \in W$ on a $\textstyle { \frac { 2 } { 3 } } < 1 / \Lambda ( x ) < 2$ et donc l'application $1 / \Lambda$ est elle aussi bornée sur un voisinage de $\scriptstyle x _ { 0 }$ . D 'après la définition 1 5 . 2 , on en conclut que $\phi = \mathcal { O } _ { x _ { 0 } } ( f )$ 

Supposons que $f _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \phi .$ . D ' après la définition 1 5 . 3 , il existe une application définie au voisinage de $x _ { 0 }$ sur un ensemble $D = V \setminus \{ x _ { 0 } \}$ , où V désigne un voisinage de $x _ { 0 }$ , telle que pour tout $x \in D$ , 

$$
f (x) = \Lambda (x) \phi (x) \quad \text { et } \quad \lim _ {x \to x _ {0}} \Lambda (x) = 1.
$$

On en déduit que pour tout $x \in D$ 

$$
(f - \phi) (x) = \Lambda (x) \phi (x) - \phi (x) = (\Lambda (x) - 1) \phi (x).
$$

Désignons par E l 'application définie sur D par $\epsilon ( x ) = \Lambda ( x ) - 1$ . Pour tout $x \in D$ on a $( f - \phi ) ( x ) = \epsilon ( x ) \phi ( x )$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \epsilon ( x ) = 0 } \end{array}$ . D 'après la définition 1 5 . 1 cela permet d'afirmer que $( f - \phi ) = \mathcal { O } _ { x _ { 0 } } ( \phi )$ 

Réciproquement supposons que $( f - \phi ) = \mathcal { O } _ { x _ { 0 } } ( \phi )$ . Il existe alors une application $\epsilon$ définie au voisinage de $x _ { 0 }$ sur un ensemble $D = V \setminus \{ x _ { 0 } \}$ , où V désigne un voisinage de $x _ { 0 }$ , telle que pour tout $x \in D$ 3 

$$
(f - \phi) (x) = \epsilon (x) \phi (x) \quad \text { et } \quad \lim _ {x \to x _ {0}} \epsilon (x) = 0.
$$

On en déduit que pour tout $x \in D$ 

$$
f (x) = (\epsilon (x) + 1) \phi (x).
$$

Désignons par A l'application définie sur $D$ par $\Lambda ( x ) = \epsilon ( x ) + 1$ . Pour tout $x \in D$ on a $f ( x ) = \Lambda ( x ) \phi ( x )$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Lambda ( x ) = 1 } \end{array}$ . D 'après la définition 1 5 . 3 , cela permet d'afirmer que $f _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \phi .$ □ 

Remarque La réciproque de la première propriété de la proposition 1 5 . 5 est fausse : prenons pour $f$ et $\phi$ les fonctions constantes égales respectivement à 1 et à 2. Au voisinage de 0 on a $f = { \mathcal { O } } ( \phi )$ et $\phi = \mathcal { O } ( f )$ mais on $\mathbf { n } ^ { \prime } \mathbf { a }$ pas $f \sim \phi .$ 

## Opérations sur les équivalents

Les principales propriétés des équivalents sont données dans la proposition suivante. Nous n'en donnons pas la démonstration qui consiste à revenir à la définition de la relation d 'équivalence et qui ne contient pas de dificulté. On pourra s'inspirer de la démonstration de la proposition 1 5 . 5 . 

PROPOSITION 15.6 Soient $x_0 \in \overline{\mathbb{R}}$ et $f, g, \phi, \psi$ quatre applications définies au voisinage de $x_0$ sur un ensemble $D$ et ne s'annulant pas sur $D$ . On a les propriétés suivantes,

1. $f \underset{x_0}{\sim} f$ (la relation est réflexive);

2. $f \underset{x_0}{\sim} \phi \implies \phi \underset{x_0}{\sim} f$ (la relation est symétrique);

3. $\left\{ \begin{array}{c} f \underset{x_0}{\sim} \phi \\ \phi \underset{x_0}{\sim} \psi \end{array} \right. \implies f \underset{x_0}{\sim} \psi$ (la relation est transitive);

4. $\left\{ \begin{array}{c} f \underset{x_0}{\sim} \phi \\ g \underset{x_0}{\sim} \psi \end{array} \right. \implies f \times g \underset{x_0}{\sim} \phi \times \psi$ ;

5. $\forall n \in \mathbb{N}^*$ $f \underset{x_0}{\sim} \phi \implies f^n \underset{x_0}{\sim} \phi^n$ .

6. $f \underset{x_0}{\sim} \phi \implies 1/f \underset{x_0}{\sim} 1/\phi$ . 

Remarque D'après la proposition 1 5 . 6 , la relation $\underset { x _ { 0 } } { \sim }$ est une relation d'équivalence<sup><7></sup> sur l'ensemble des fonctions définies au voisinage de $x _ { 0 }$ et ne s'annulant pas au voisinage de 0 : elle est réflexive, symétrique et transitive. 

En général $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim \phi$ et $g _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \psi$ n'implique pas que $f + g \underset { x _ { 0 } } { \sim } \phi + \psi$ . Ainsi $x + x ^ { 2 } \sim x \operatorname { e t } { - x + x ^ { 3 } } \sim - x$ mais $( x + x ^ { 2 } ) + ( - x + x ^ { 3 } ) = x ^ { 2 } + x ^ { 3 } \sim { x ^ { 2 } }$ On e gardera donc bien d'additionner des équivalents sans prendre de pr<sub>é</sub>- caut10ns. 

Sous certaines hypothèses sur les fonctions manipulées , il est toutefois p ossib<sub>le</sub> de sommer les équivalents. 

<table><tr><td>Règle 1: si <eq>f \sim_{x_0} \phi</eq> et <eq>g \sim_{x_0} \psi</eq> et si <eq>\phi</eq> et <eq>\psi</eq> sont de même signe au voisinage de <eq>x_0</eq> (strictement positives ou strictement négatives) alors <eq>f + g \sim_{x_0} \phi + \psi</eq>.</td></tr></table>

Démonstration Si $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim \phi$ e t si $g _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \psi$ alors il existe deux applications $\Lambda _ { f }$ et $\Lambda _ { g }$ définies au voisinage de $x _ { 0 }$ sur un ensemble $D = V \setminus \{ x _ { 0 } \}$ , où V désigne un voisinage de $x _ { 0 }$ , telles que pour tout $x \in D$ 

$$
\begin{array}{l l} & f (x) = \Lambda_ {f} (x) \phi (x) \qquad \text { avec } \qquad \lim _ {x \to x _ {0}} \Lambda_ {f} (x) = 1 \\ \text { et } \quad & g (x) = \Lambda_ {g} (x) \psi (x) \qquad \text { avec } \qquad \lim _ {x \to x _ {0}} \Lambda_ {g} (x) = 1. \end{array}
$$

On en déduit que 

$$
\begin{array}{l} (f + g) (x) = \Lambda_ {f} (x)   \phi (x) + \Lambda_ {g} (x)   \psi (x) \\ \qquad = \left(\Lambda_ {f} (x)   \frac {\phi (x)}{\phi (x) + \psi (x)} + \Lambda_ {g} (x)   \frac {\psi (x)}{\phi (x) + \psi (x)}\right) (\phi (x) + \psi (x)). \end{array}
$$

Désignons par r l'application 

$$
x \in D \longmapsto \Lambda_ {f} (x) \frac {\phi (x)}{\phi (x) + \psi (x)} + \Lambda_ {g} (x) \frac {\psi (x)}{\phi (x) + \psi (x)}.
$$

On a 

$$
\begin{array}{r l} & {\Gamma (x) = \Lambda_ {f} (x) + (\Lambda_ {g} (x) - \Lambda_ {f} (x)) \frac {\psi (x)}{\phi (x) + \psi (x)}} \\ & {\qquad = \Lambda_ {f} (x) + (\Lambda_ {g} (x) - \Lambda_ {f} (x)) A (x) \quad \mathrm{ou} \quad A (x) = \frac {1}{1 + \frac {\phi (x)}{\psi (x)}}.} \end{array}
$$

Puisque $\phi$ et $\psi$ sont supposées de même signe au voisinage de $\scriptstyle x _ { 0 }$ , la quantité $A ( x )$ reste bornée dans un voisinage de $x _ { 0 }$ (elle est minorée p ar 0 et est majorée par 1 ) . On en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } ( \Lambda _ { g } ( x ) - \Lambda _ { f } ( x ) ) { \cal A } ( x ) = 0 } \end{array}$ et conséquent que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Gamma ( x ) = 1 } \end{array}$ . Comme $\breve { f } ( x ) ^ { \ l } + g ( x ) \doteq \bar { \Gamma } ( x ) \left( \phi ( x ) + \psi ( x ) \right)$ et que r a pour limite 1 en $x _ { 0 }$ , on en conclut que $f + g \underset { x _ { 0 } } { \sim } \phi + \psi .$ □ 

Exemple Au voisinage de $+ \infty$ les fonctions $f : x \mapsto { \sqrt { 1 + x ^ { 2 } } }$ et $g : x \mapsto x$ sont strictement positives et on a ${ \sqrt { 1 + x ^ { 2 } } } \simeq x \cdot$ . On en déduit que 

$$
x + \sqrt {1 + x ^ {2}} \underset {+ \infty} {\sim} 2 x.
$$

Règle 2 : s'il existe deux réels $c_1$ et $c_2$ tels que $f \sim_{x_0} c_1 \phi$ et $g \sim_{x_0} c_2 \phi$ et $\mathsf{X}$ si $c_1 + c_2 \neq 0$ alors $f + g \sim_{x_0} (c_1 + c_2) \phi$ ; $\mathsf{X}$ si $c_1 + c_2 = 0$ alors $f + g = \mathcal{O}_{x_0}(\phi)$ . 

Démonstration Si $f _ { \mathbf { \alpha } _ { x _ { 0 } } } \sim$ C1 $\phi$ et $g \underset { x _ { 0 } } { \sim } c _ { 2 } \phi$ alors on peut trouver un voisinage V de $x _ { 0 }$ et deux applications $\Lambda _ { 1 }$ et $\Lambda _ { 2 }$ définies sur l'ensemble $D = V \setminus \{ x _ { 0 } \}$ telles que pour tout $x \in D$ 

$$
f (x) = c _ {1} \Lambda_ {1} (x) \phi (x) \quad \text {   avec   } \lim _ {x \to x _ {0}} \Lambda_ {1} (x) = 1;
$$

$$
g (x) = c _ {2} \Lambda_ {2} (x) \phi (x) \quad \text {   avec   } \lim _ {x \to x _ {0}} \Lambda_ {2} (x) = 1.
$$

$$
x \in D,
$$

$$
f (x) + g (x) = \left(c _ {1} \Lambda_ {1} (x) + c _ {2} \Lambda_ {2} (x)\right) \phi (x).\tag{1}
$$

$\geq \mathbf { S i } \ c _ { 1 } + c _ { 2 } \neq 0$ alors , d'après la relation ( 1 ) , pour tout $x \in D$ on a 

$$
f (x) + g (x) = \Gamma (x) \left(c _ {1} + c _ {2}\right) \phi (x) \quad \text {   où   } \quad \Gamma (x) = \frac {c _ {1} \Lambda_ {1} (x) + c _ {2} \Lambda_ {2} (x)}{c _ {1} + c _ {2}}.
$$

Comme $\Lambda _ { 1 }$ et $\Lambda _ { 2 }$ ont pour limite 1 en $x _ { 0 }$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Gamma ( x ) = 1 } \end{array}$ et la définition 15.3 permet de conclure que $f + g \underset { x _ { 0 } } { \sim } \left( c _ { 1 } + c _ { 2 } \right) \phi .$ 

$\trianglerighteq S { \mathbf i } \ c _ { 1 } + c _ { 2 } = 0$ alors comme $\Lambda _ { 1 }$ et $\Lambda _ { 2 }$ ont pour limite 1 en $x _ { 0 } ,$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } ( c _ { 1 } \Lambda _ { 1 } ( x ) + c _ { 2 } \Lambda _ { 2 } ( x ) ) = c _ { 1 } + c _ { 2 } = 0 , } \end{array}$ . Compte tenu de la relation ( 1 ) , la définition 1 5 . 1 permet de conclure que $f + g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ □ 

Exemple On a $x ^ { 2 } - 3 x \underset { 0 } { \sim } - 3 x$ et sin(x) rv X donc<sub>0</sub> $x ^ { 2 } - 3 x + \sin ( x ) \ \underset { 0 } { \sim }$ 2x et $x ^ { 2 } - 3 x + 3 \sin ( x ) = \mathcal { O } _ { 0 } ( x )$ 

Règle 3 : si $f = \mathcal{O}_{x_0}(\phi)$ alors $f + \phi \underset{x_0}{\sim} \phi$ . 

Démonstration Si $f = \mathcal { O } _ { x _ { 0 } } ( \phi )$ alors il existe une application E définie au voisinage de $\scriptstyle x _ { 0 }$ sur un ensemble $D = V \setminus \{ x _ { 0 } \}$ , où $V$ désigne un voisinage de $x _ { 0 }$ , telle que pour tout $x \in D$ 

$$
f (x) = \epsilon (x)   \phi (x) \qquad \text { et } \qquad \lim _ {x \to x _ {0}} \epsilon (x) = 1.
$$

On en déduit que pour tout $x \in D$ 2 

$$
f (x) + \phi (x) = (1 + \epsilon (x)) \phi (x) = \Lambda (x) \phi (x)
$$

où $\Lambda : x \in D \mapsto 1 + \epsilon ( x )$ . Comme l'application A admet pour limite 1 en $x _ { 0 } ,$ d'après la définition 1 5 . 3 on a $f + \phi \underset { x _ { 0 } } { \sim } \phi .$ O 

## Exemples

1. Puisque sin $\mathbf { \rho } _ { ( } x ) = \mathcal { O } _ { + \infty } ( x )$ on a sin(x) + x " x. +o 

2 . Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ , on a $\ln ( 2 x ) = \ln ( x ) + \ln ( 2 )$ . Comme $\ln ( 2 ) = \mathcal { O } _ { + \infty } ( \ln ( x ) )$ on en déduit que ln $\mathbb { i } ( 2 x ) \underset { + \infty } { \sim } \ln ( x )$ 

$$
\text {   Règle   4   :   si   } f \underset {x _ {0}} {\sim} \phi \text {   et   } g = \mathcal {O} _ {x _ {0}} (\phi) \text {   alors   } f + g \underset {x _ {0}} {\sim} \phi .
$$

Démonstration Si $f _ { \mathbf { \Phi } _ { x _ { 0 } } } \sim \phi$ et $g = \mathcal { O } _ { x _ { 0 } } ( \phi )$ <sup>alors</sup> <sup>on</sup> <sup>peut</sup> <sup>trouver</sup> <sup>un</sup> <sup>voisinage</sup> V de $x _ { 0 }$ et deux applications A et E définies sur l'ensemble $D = V \setminus \{ x _ { 0 } \}$ telles que pour tout $x \in D$ 

$$
\begin{array}{l l} & f (x) = \Lambda (x)   \phi (x) \qquad \text { avec }    \lim _ {x \to x _ {0}} \Lambda (x) = 1; \\ \text { et } & g (x) = \epsilon (x)   \phi (x) \qquad \text { avec }    \lim _ {x \to x _ {0}} \epsilon (x) = 0. \end{array}
$$

On a donc 

$$
f (x) + g (x) = (\Lambda (x) + \epsilon (x)) \phi (x) \quad \forall x \in D.
$$

Puisque $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \bigl ( \Lambda ( x ) + \epsilon ( x ) \bigr ) = 1 } \end{array}$ , d'après la définition 15.3 on a $f + g \underset { x _ { 0 } } { \sim } \phi .$ . D 

## Exemples

1 . Puisque $\sin ( x ) \sim x$ et que $x ^ { 2 } = \mathcal { O } _ { 0 } { ( x ) }$ on a $\sin ( x ) + x ^ { 2 } \ \underset { 0 } { \sim } \ x .$ 

2 . Puisque ${ \sqrt { x ^ { 2 } + 1 } } \sim x$ et que $\ln ( x ) = \mathcal { O } _ { + \infty } ( x )$ on a $\ln ( x ) + { \sqrt { x ^ { 2 } + 1 } } \simeq x .$ 

EXERCICE 2 

1 Montrer que ${ \mathrm { c h } } ( x ) \sim { \frac { 1 } { 2 } } { \mathrm { e } } ^ { - x }$ et que ${ \mathrm { s h } } ( x ) \sim { \frac { 1 } { 2 } } { \mathrm { e } } ^ { x }$ <sup>puis</sup> que $\mathbf { s h } ( x ) \underset { + \infty } { \sim } \mathbf { c h } ( x )$ 

2 - Donner des équivalents en 0 aux fonctions sinus hyperbolique et cosinus hyperbolique. 

Remarque Dans tous les autres cas, on justifiera le calcul de l 'équivalen<sup>t</sup> en revenant à la définition de la relation d'équivalence. Nous verrons au chap. 17 que les développements limités fournissent une alternative pour le calcul d'équivalents faisant intervenir des sommes . 

PROPOSITION 15.8 Soient $x_0 \in \overline{\mathbb{R}}$ , $f$ et $\phi$ deux applications définies au voisinage de $x_0$ et supposée continues. On suppose que $\phi$ est strictement positive au voisinage de $x_0$ (pas nécessairement en $x_0$ ). $\times Si f(x) \underset{x_0}{\sim} \phi(x)$ alors pour tout $\alpha \in \mathbb{R}$ on a $(f(x))^{\alpha} \underset{x_0}{\sim} (\phi(x))^{\alpha}$ . $\times$ On suppose de plus que $\phi$ admet pour limite en $x_0$ le réel $\ell \in [0, 1[\cup]1, +\infty[$ ou bien que $\phi$ tend vers $+\infty$ en $x_0$ . Sous ces hypothèses, si $f(x) \underset{x_0}{\sim} \phi(x)$ alors $\ln(f(x)) \underset{x_0}{\sim} \ln(\phi(x))$ . 

## Composition de fonctions équivalentes

Il est possible de composer à droite des fonctions équivalentes. 

PROPOSITION 15.7 Soient $f$ et $\phi$ deux applications définies au voisinage de $y_0 \in \overline{\mathbb{R}}$ , ne s'annulant pas au voisinage de $y_0$ . Soit $h$ une application définie au voisinage de $x_0 \in \overline{\mathbb{R}}$ . $\left(f \underset{y_0}{\sim} \phi \quad \text{et} \quad \lim_{x \to x_0} h(x) = y_0\right) \Longrightarrow f(h(x)) \underset{x_0}{\sim} \phi(h(x)).$ 

Démonstration Puisque $\phi$ ne s'annule pas au voisinage de $y _ { 0 }$ , on a d'après la proposition 1 5 . 4 , 

$$
f \underset {y _ {0}} {\sim} \phi \quad \Longleftrightarrow \quad \lim _ {y \to y _ {0}} \frac {f (y)}{\phi (y)} = 1.
$$

Puisque $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } h ( x ) = y _ { 0 } } \end{array}$ , d'après la proposition 1 3 . 1 4 , page 6 1 2 , on a 

$$
\lim _ {x \rightarrow x _ {0}} \frac {f (h (x))}{\phi (h (x))} = 1.
$$

D 'après la proposition 1 5 . 4 , cela implique que $f ( h ( x ) ) \underset { x _ { 0 } } { \sim } \phi ( h ( x ) )$ 

## Exemples

1 . Soit $h : x \mapsto \sin ( x )$ ; on a $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } h ( x ) = 0 . } \end{array}$ . Puisque <sup>c8l</sup> $\mathrm { e } ^ { x } \mathrm { ~ - ~ } 1 \mathrm { ~ } \underset { 0 } { \sim } \mathrm { ~ } x ,$ on a $\mathrm { e } ^ { h ( x ) } - 1 \sim h ( x ) \mathrm { c } ^ { \prime } \mathrm { e s t - a - d i r e } \mathrm { e } ^ { \sin ( x ) } - 1 \sim \sin ( x )$ . Comme par ailleurs $\sin ( x ) \sim x$ on a aussi $\mathrm { e } ^ { \mathsf { s i n } ( x ) } - 1 \underset { 0 } { \sim } x .$ 

2. Soit $h : x \mapsto x ^ { 2 }$ ; on a $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } h ( x ) = + \infty } \end{array}$ . De l'équivalent $\mathbf { s h } ( x ) \underset { + \infty } { \sim } \mathbf { c h } ( x )$ on déduit que sh $( h ( x ) ) \mathop { \sim } _ { + \infty } \mathrm { c h } ( h ( x ) )$ , autrement dit que $\mathbb { s h } ( x ^ { 2 } ) \underset { + \infty } { \sim } \mathbb { c h } ( x ^ { 2 } )$ 

On prendra garde que la composition à gauche de fonctions équivalentes n'est que rarement possible. La proposition 1 5 . 8 indique les deux situations usuelles où il est licite de composer $\grave { \mathbf { a } }$ gauche des fonctions équivalentes. Dans tous les autres cas on justifiera le résultat, par exemple en revenant à la définition de l'équivalence. 

Démonstration Supposons que $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim \phi$ ; d'après la définition 1 5 . 3 , il exi<sub>ste</sub> une application A définie au voisinage de $x _ { 0 }$ sur un ensemble $D = V \backslash \{ x _ { 0 } \}$ } , où V désigne un voisinage de $x _ { 0 }$ , telle que pour tout $\boldsymbol { x } \in D$ on ait $f ( x ) = \Lambda ( x ) \stackrel { \cdot \cdot } { \phi } ( x )$ avec $\begin{array} { r } { \operatorname* { l i m } _ { x \to x _ { 0 } } \Lambda ( x ) = 1 } \end{array}$ . Comme $f$ est $\phi$ sont continues et que $\phi$ ne s'annule pas au voisinage de $x _ { 0 }$ , A est continue au voisinage de $\scriptstyle x _ { 0 }$ <sup>.</sup> <sup>Le</sup> <sup>fait</sup> <sup>que</sup> A ait $\scriptstyle x _ { 0 }$ $x _ { 0 }$ est strictement positive. Puisque par ailleurs $\phi$ est strictement positive, $f$ est également strictement positive au voisinage de $x _ { 0 }$ 

� Commençons par établir la seconde assertion. Pour $x \in V \setminus \{ x _ { 0 } \}$ on a 

$$
\ln (f (x)) = \ln (\Lambda (x) \phi (x)) = \ln (\Lambda (x)) + \ln (\phi (x)) = \Gamma (x) \ln (\phi (x)).
$$

ou $\Gamma : x \in D \longmapsto 1 + { \frac { \ln \bigl ( \Lambda ( x ) \bigl ) } { \ln \bigl ( \phi ( x ) \bigl ) } } .$ 

Comme la fonction A admet pour limite 1 en $x _ { 0 }$ on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \ln \bigl ( \Lambda ( x ) \bigr ) = 0 , } \end{array}$ Dans le cas où $\phi$ admet pour limite en $x _ { 0 }$ le réel $\ell \in [ 0 , 1 [ \cup ] 1 , + \infty [ \mathrm { { o n } \ a }$ 

$$
\lim _ {x \to x _ {0}} \ln (\phi (x)) = \ln (\ell) \neq 0
$$

et par conséquent $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Gamma ( x ) = 1 } \end{array}$ . Dans le cas où $\phi$ tend vers +o en $x _ { 0 }$ la fonction $x \mapsto \ln ( \phi ( x ) )$ tend vers +o quand x tend vers $x _ { 0 }$ et par conséquent $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Gamma ( x ) = 1 } \end{array}$ . On en déduit dans tous les cas que $\ln ( f ) \underset { x _ { 0 } } { \sim } \ln ( \phi )$ 

$\trianglerighteq$ Intéressons-nous maintenant à la première assertion. Pour $x \in D$ , on a $f ( x ) = \Lambda ( x ) \phi ( x )$ et par conséquent pour tout rée $\alpha ,$ 

$$
\alpha \ln (f (x)) = \alpha \ln (\Lambda (x)) + \alpha \ln (\phi (x)).
$$

On en déduit que 

$$
\underbrace {\exp (\alpha \ln (f (x)))} _ {= f (x) ^ {\alpha}} = \underbrace {\exp (\alpha \ln (\Lambda (x)))} _ {= \theta (x)} \underbrace {\exp (\alpha \ln (\phi (x)))} _ {= \phi (x) ^ {\alpha}}.
$$

Comme la fonction A admet pour limite 1 en $\scriptstyle x _ { 0 } .$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \theta ( x ) = 1 } \end{array}$ . D 'après la définition 15.3, on en conclut que $f ^ { \alpha } \underset { x _ { 0 } } { \sim } \phi ^ { \alpha }$ □ 

## Exemples

1 . Considérons la fonction $f : x \mapsto 1 { + } x ^ { 2 }$ . Cette fonction est strictement p ositive sur R On a $1 + x ^ { 2 } \underset { + \infty } { \sim } x ^ { 2 }$ d'où $\sqrt { 1 + x ^ { 2 } } \underset { + \infty } { \sim } x$ (car ${ \sqrt { x ^ { 2 } } } = \left| x \right| = x$ dans tout voisinage de +o inclus dans $\scriptstyle | 0 , + \infty [ )$ 

2 . Considérons la fonction $f : x \mapsto x + { \sqrt { 1 + x ^ { 2 } } }$ qui est strictement positive au voisinage de +o. On a $x + { \sqrt { 1 + x ^ { 2 } } } \approx 2 x \operatorname { d } ^ { \prime } \mathrm { o } \hat { \mathbf { u } } \ln \left( f ( x ) \right) \sim \sim \ln ( 2 x )$ . Par ailleurs 

$$
\ln (2 x) \underset {+ \infty} {\sim} \ln (x) \text {   et   } ^ {(1 0)} \ln (f (x)) = \operatorname{argsh} (x). \text {   On   a   donc }
$$

$$
\operatorname{argsh} (x) \underset {+ \infty} {\sim} \ln (x).
$$

De la même manière, en utilisant la relation ) $\operatorname { a r g c h } ( x ) = \ln \left( x + { \sqrt { x ^ { 2 } - 1 } } \right)$ on montre que argch $( x ) \sim \ln ( x )$ 

Remarque Si cjJ admet pour limite 1 en $\scriptstyle x _ { 0 }$ et si $f ( x ) \underset { x _ { 0 } } { \sim } \phi ( x )$ alors on ne peut pas conclure que ln $( f ( x ) ) \underset { x _ { 0 } } { \sim } \ln ( \phi ( x ) )$ <sub>•</sub> { 1 2)  <sub>comme</sub> <sub>le</sub> <sub>montre</sub> <sub>l'exemple</sub> <sub>suivant</sub> <sub>:</sub> $1 + x \ \underset { 0 } { \sim } \ 1 + 2 x$ mais $\ln ( 1 + x ) \underset { 0 } { \sim } x$ et $\ln ( 1 + 2 x ) \ { \underset { 0 } { \sim } } \quad$ 2x donc ln( l + x) n 'est pas équivalent à $\ln ( 1 + 2 x )$ au voisinage de O. 

EXERCICE 3 Déterminer un équivalent en +o aux fonctions 

$$
x \longmapsto \ln (x ^ {2} + 1) - \ln (x) \quad \text { et } \quad x \longmapsto \ln (x ^ {2} + 1) - 2 \ln (x).
$$

On ne peut en général pas composer les équivalents avec la fonction exponentielle. Autrement dit, $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim \phi$ n'implique pas nécessairement que $\mathrm { e } ^ { f } \ \underset { x _ { 0 } } { \sim } \ \mathrm { e } ^ { \phi }$ comme le montre l'exemple suivant : $x + 1 \sim x$ mais $\mathrm { e } ^ { x + 1 }$ n 'est pas équi valent $\triangleq \mathtt { a } ^ { x }$ au voisinage de +o puisque $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \frac { \mathrm { e } ^ { x + 1 } } { \mathrm { e } ^ { x } } = e \neq 1 } \end{array}$ 

Toutefois si $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } ( f ( x ) - \phi ( x ) ) = 0 } \end{array}$ alors $\mathrm { e } ^ { f } \ \underset { x _ { 0 } } { \sim } \ \mathrm { e } ^ { \phi }$ puisque dans ce cas 

$$
\lim _ {x \to x _ {0}} \frac {\mathrm{e} ^ {f (x)}}{\mathrm{e} ^ {\phi (x)}} = \lim _ {x \to x _ {0}} \mathrm{e} ^ {f (x) - \phi (x)} = 1.
$$

## Équivalents aux fonctions usuelles

X Si $f$ est dérivable en x0 de dérivée $f ^ { \prime } ( x _ { 0 } )$ alors l 

$$
\lim _ {x \rightarrow x _ {0}} \frac {f (x) - f (x _ {0})}{x - x _ {0}} = f ^ {\prime} (x _ {0}).
$$

Si $f ^ { \prime } ( x _ { 0 } ) \neq 0$ alors on obtient 

$$
\lim _ {x \rightarrow x _ {0}} \frac {f (x) - f (x _ {0})}{(x - x _ {0}) f ^ {\prime} (x _ {0})} = 1.
$$

D 'après la définition 15.3, cela signifie que 

$$
f (x) - f (x _ {0}) \underset {x _ {0}} {\sim} (x - x _ {0}) f ^ {\prime} (x _ {0}).\tag{2}
$$

Cette relation permet d'obtenir les équivalents aux fonctions usuelles suivan<sub>ts</sub> (a désigne un réel non nul) . 

<table><tr><td><eq>\mathrm{e}^{x}-1 \sim_{0} x</eq></td><td><eq>\ln(x+1) \sim_{0} x</eq></td><td><eq>(1+x)^{\alpha}-1 \sim_{0} \alpha x</eq></td></tr><tr><td><eq>\sin(x) \sim_{0} x</eq></td><td><eq>\operatorname{sh}(x) \sim_{0} x</eq></td><td><eq>\tan(x) \sim_{0} x</eq> <eq>\operatorname{th}(x) \sim_{0} x</eq></td></tr><tr><td><eq>\arcsin(x) \sim_{0} x</eq></td><td><eq>\arg\operatorname{sh}(x) \sim_{0} x</eq></td><td><eq>\arctan(x) \sim_{0} x</eq> <eq>\arg\operatorname{th}(x) \sim_{0} x</eq></td></tr></table>

Remarque Nous avons vu que l'on ne devait pas composer à gauche avec la fonction logarithme des fonctions équivalentes lorsque leur limite est 1 . La relation ln $( x + 1 ) \underset { 0 } { \sim } x$ permet de traiter ce cas . Si f admet pour limite 1 en 0 alors pour x au voisinage de 0 on a $f ( x ) = ( f ( x ) - 1 ) + 1$ et d'après la proposition 1 5 . 7 , 

$$
\ln (f (x)) = \ln (1 + (f (x) - 1)) \underset {0} {\sim} f (x) - 1.
$$

Par exemple, en considérant $f : x \mapsto 1 + \tan ( x )$ , on obtient 

$$
\ln (1 + \tan (x))   \underset {0} {\sim}   \tan (x)   \underset {0} {\sim}   x.
$$

Une autre façon de procéder consiste à remarquer que la relation (2) appliquée à la fonction $x \mapsto \ln ( x )$ en $x _ { 0 } = 1$ permet d'établir que ln $( x ) \underset { 1 } { \sim } ( x - 1 )$ 

)< En utilisant les égalités trigonométriques 

$$
1 - \cos (x) = 2 \left(\sin (\frac {1}{2} x)\right) ^ {2} \quad \mathrm{et} \quad \operatorname{ch} (x) - 1 = 2 \left(\operatorname{sh} (\frac {1}{2} x)\right) ^ {2},
$$

on obtient les équivalents suivants. 

$$
1 - \cos (x) \underset {0} {\sim} \frac {x ^ {2}}{2} \qquad \mathrm{ch} (x) - 1 \underset {0} {\sim} \frac {x ^ {2}}{2}
$$

)< Toute fonction polynomiale est équivalente en ±o à son monôme de plus quotient des monômes de plus haut degré du numérateur et du dénominateur. 

)( Toute fonction polynomiale est équivalente en O à son monôme de plus degré. Toute fonction fraction rationnelle est équivalente en 0 au quotient des monômes de plus bas degré du numérateur et du dénominateur. 

,K Les équivalents suivants ont été établis à l'exercice 2 page 728 et dans les exemples de la page 730. 

$$
\boxed { \begin{array}{c c c c} \operatorname{sh} (x) \underset {+ \infty} {\sim} \frac {1}{2}   \mathrm{e} ^ {x} & \operatorname{ch} (x) \underset {+ \infty} {\sim} \frac {1}{2}   \mathrm{e} ^ {x} & \operatorname{argsh} (x) \underset {+ \infty} {\sim} \ln (x) & \operatorname{argch} (x) \underset {+ \infty} {\sim} \ln (x) \\ \hline \end{array} }
$$

## .5 Changement de variable

Les équivalents usuels étant souvent donnés au voisinage de 0 , il est parfois utile d'efectuer un changement de variable pour $\mathbf { s } ^ { \prime } \mathbf { y }$ ramener lorsque l'on cherche un équivalent au voisinage d'un réel diférent de O. La proposition suivante, qui est un corollaire de la proposition 15.7, en fournit le moyen. 

PROPOSITION 15.9 Soient f et $\phi$ deux applications définies au voisinage de 0 et h une application définie au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } }$ Si 

$$
f (t) \underset {0} {\sim} \phi (t) e t \lim _ {x \to x _ {0}} h (x) = 0
$$

alors 

$$
f (h (x)) \underset {x _ {0}} {\sim} \phi (h (x)).
$$

Remarque En pratique, on considère souvent les changements de variables suivants . 

1 . Pour $x _ { 0 } \in \mathbb { R } ,$ le changement de variable $t = h ( x )$ où $h$ est l'application $x \in \mathbb { R } \mapsto x - x _ { 0 }$ ou l'application $x \in \mathbb { R } \mapsto x _ { 0 } - x$ ; au réel x dans un voisinage de x0 on associe le réel t qui est dans un voisinage de O. 

2. Pour $x _ { 0 } \in \{ + \infty , - \infty \}$ , le changement de variable $t = h ( x )$ où h est l'application $x \in \mathbb { R } \mapsto 1 / x$ qui au réel x dans un voisinage de +o (resp. -o) associe le réel t qui est dans un voisinage à droite (resp . à gauche) de O . On utilise aussi le changement de variable défini par $h : x \in \mathbb { R } \mapsto - 1 / x$ 

## Exemples

1. Déterminons un équivalent au voisinage de 2 à la fonction $g : x \mapsto \ln ( x - 1 )$ On considère le changement de variable défini par $h : x \mapsto x - 2$ . Pour x dans un voisinage de 2, $t = x - 2$ est dans un voisinage de O. Soit f la fonction définie au <sup>voisinage</sup> <sup>de</sup> <sup>0</sup> <sup>par</sup> $f ( t ) = g ( t + 2 )$ . On a 

$$
f (t) = \ln (t + 1) \quad \text { et } \quad \ln (t + 1) \underset {0} {\sim} t.
$$

On a donc $f ( t ) \sim \phi ( t )$ où $\phi : t \mapsto t .$ On en déduit que pour x au voisinage de 2, on a 

$$
g (x) = f (x - 2) = f (h (x)) \underset {2} {\sim} \phi (h (x)) = \phi (x - 2) = x - 2.
$$

2. Déterminons un équivalent au voisinage de $+ \infty$ à la fonction 

$$
g: x \longmapsto \sqrt {x + \sqrt {x}} + \sqrt {x}
$$

en considérant<sup>cis)</sup> le changement de variable $t = h ( x )$ où $h : x \mapsto 1 / x$ . Pour $_ x$ dans un voisinage de +o, t est dans un voisinage à droite de O. Soit $f$ la fonction définie dans un voisinage à droite de 0 par $f ( t ) = g ( 1 / t )$ . On a 

$$
f (t) = \sqrt {\frac {1}{t} + \frac {1}{\sqrt {t}}} + \frac {1}{\sqrt {t}} = \frac {1}{\sqrt {t}} \left(\sqrt {1 + \sqrt {t}} + 1\right).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 ^ { + } } \sqrt { 1 + \sqrt { t } } + 1 = 2 , } \end{array}$ on en déduit que $f ( t ) \underset { 0 ^ { + } } { \sim } 2 / \sqrt { t }$ puis en utilisant le changement de variable inverse $t = 1 / x$ que $g ( x ) \underset { + \infty } { \sim } 2 \sqrt { x } .$ 

EXERCICE 4 Déterminer un équivalent dans un voisinage à gauche de $\frac { \pi } { 2 }$ à la fonction tangente. En déduire un équivalent en +o à la fonction 

$$
f: x \longmapsto \tan \left(\frac {2 \pi x}{4 x + 3}\right).
$$

## 15.2.6 Application au calcul de limites

PROPOSITION 15 . 10 Deux fonctions équivalentes au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } }$ $o n t ,$ ou bien la même limite, ou bien pas de limite en xo . 

Démonstration Si $f _ { \mathbf { \lambda } _ { x _ { 0 } } } \sim$ </> alors il existe une application A définie au voisinage de $x _ { 0 }$ sur un ensemble ${ \dot { D } } = V \setminus \{ x _ { 0 } \}$ , où $V$ désigne un voisinage de $x _ { 0 }$ , telle que pour tout $x \in D$ 

$$
f (x) = \Lambda (x) \phi (x) \quad \text { et } \quad \lim _ {x \to x _ {0}} \Lambda (x) = 1.
$$

Supposons que $\phi$ admette une limite $\ell \in { \overline { { \mathbb { R } } } }$ en $\scriptstyle x _ { 0 }$ . On déduit des propositions 1 3 . 1 2 et 1 3 . 1 3 page 608, que $f$ a pour limite $\ell$ en $\scriptstyle x _ { 0 }$ . Inversement , puisque la relation d'équivalence est une relation symétrique, si on suppose que $f$ admet pour limite $\ell$ en $x _ { 0 }$ alors $\phi$ admet aussi pour limite $\ell$ en $\scriptstyle x _ { 0 }$ . Puisqu'on a établi l'équivalence entre l 'existence d'une limite pour $f$ en $x _ { 0 }$ et l 'existence d'une limite pour $\phi$ en $x _ { 0 }$ , on en déduit que si l'une des deux fonctions n'a pas de limite en $\scriptstyle x _ { 0 }$ alors l'autre non plus. □ 

## Exemples

1 . Déterminons la limite en 0 de $f : x \mapsto \ln ( 1 + 2 \tan ( x ) ) / \sin ( x )$ On a 

$$
\ln (1 + 2 \tan (x)) \underset {0} {\sim} 2 \tan (x) \underset {0} {\sim} 2 x
$$

et $\sin ( x ) \sim x$ . On en déduit que $f ( x ) \underset { 0 } { \sim } 2$ puis que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = 2 } \end{array}$ 

2. Déterminons la limite en +o de $\begin{array} { r } { g : x \mapsto \left( 1 + \frac { 1 } { x } \right) ^ { x } } \end{array}$ On a 

$$
\left(1 + \frac {1}{x}\right) ^ {x} = \exp \left(x \ln \left(1 + \frac {1}{x}\right)\right).
$$

Comme ln $\left( 1 + u \right) \underset { 0 } { \sim } u$ et $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \frac { 1 } { x } = 0 ; } \end{array}$ , d'après la proposition 1 5 . 9 on a ln $\left( 1 + { \frac { 1 } { x } } \right) \sim { \frac { 1 } { x } }$ . On en déduit que 

$$
x \ln \left(1 + \frac {1}{x}\right) \underset {+ \infty} {\sim} 1,\tag{3}
$$

autrement $\mathrm { d i t } ,$ que $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } x \ln \left( 1 + { \frac { 1 } { x } } \right) = 1 } \end{array}$ . Comme la fonction exponentielle est continue en 1 , on déduit de la proposition 1 3. 1 , page 623, que 

$$
\lim _ {x \to + \infty} \exp \left(x \ln \left(1 + \frac {1}{x}\right)\right) = \mathrm{e}.
$$

On remarquera que l'on aurait également pu déduire de la relation (3) que 

$$
\exp \left(x \ln \left(1 + \frac {1}{x}\right)\right) \underset {+ \infty} {\sim} \mathrm{e} ^ {1}
$$

car $\scriptstyle \operatorname* { l i m } _ { x \to + \infty }$ x ln $\begin{array} { r } { \left( 1 + \frac { 1 } { x } \right) - 1 = 0 . } \end{array}$ , ce qui signifie que nous sommes dans une situation où il est possible de composer un équivalent avec la fonction exponentielle ( t B J 

EXERCICE 5 Calculer les limites suivantes : 

$$
1 - \lim _ {x \rightarrow 0} \left(\frac {1 + x}{1 - x}\right) ^ {1 / \sin (x)} 2 - \lim _ {x \rightarrow 0 ^ {+}} x \operatorname{argch} (x \operatorname{sh} (1 / x))
$$

## 15.2. 7 Suites équivalentes

Nous avons défini page 171 une suite réelle comme une application d'un sousensemble infini $\mathbb { N } _ { 1 }$ de N dans R On peut dès lors adapter aisément au cas des suites réelles la notion d'équivalence que nous avons introduit pour les fonctions réelles . 

DÉFINITION 15.4 Soient $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ deux suites réelles. On dit que <sub>la</sub> suite $( u _ { n } ) _ { n }$ est équivalente à la suite $( v _ { n } ) _ { n }$ (sous- entendu : lorsque n tend vers +o) s 'il existe un entier naturel p et une suite $( \Lambda _ { n } ) _ { n }$ convergeant ver<sub>s</sub> <sub>1</sub> tels que pour tout entier n supérieur à p 

$$
u _ {n} = \Lambda_ {n} \times v _ {n}.
$$

$$
\text { On   écrit } u _ {n} \underset {+ \infty} {\sim} v _ {n} \text { ou } (u _ {n}) _ {n} \sim (v _ {n}) _ {n}.
$$

## Exemples

1 . On a $( 2 n + 1 ) ^ { 2 } \underset { + \infty } { \sim } 4 n ^ { 2 }$ puisque pour tout $n \in \mathbb { N } ^ { * }$ ， 

$$
(2 n + 1) ^ {2} = 4 n ^ {2} \Lambda_ {n} \quad \text {   où   } \Lambda_ {n} = \left(1 + \frac {1}{2 n}\right) ^ {2} \quad \text {   et   } \lim _ {n \to + \infty} \Lambda_ {n} = 1.
$$

2 . On ${ \mathrm { a } } \ln ( n + 1 ) \underset { + \infty } { \sim } \ln ( n )$ puisque pour tout $n \in \mathbb { N } ^ { * }$ ， 

$$
\ln (n + 1) = \ln (n) \Lambda_ {n} \quad \text { o   u } \quad \Lambda_ {n} = \frac {\ln (n + 1)}{\ln (n)} = 1 + \frac {\ln \left(1 + \frac {1}{n}\right)}{\ln (n)}
$$

et $\scriptstyle \operatorname* { l i m } _ { n \to + \infty } \Lambda _ { n } = 1$ 

Il résulte de la définition 1 5 . 4 que si la suite $( v _ { n } ) _ { n }$ ne s'annule plus à partir d'un certain rang, 

$$
(u _ {n}) _ {n} \sim (v _ {n}) _ {n} \iff \lim _ {n \to + \infty} \frac {u _ {n}}{v _ {n}} = 1.
$$

Par ailleurs , toutes les propriétés de la relation d 'équivalence pour les fonctions réelles au voisinage de +o, voir par exemple la proposition 15.6, sont également vraies pour la relation d'équivalence des suites 

PROPOSITION 15.11 Soient $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ deux suites équivalentes. Ou bien les deux suites ont une m€me limite $\ell \in { \overline { { \mathbb { R } } } }$ ou bien les deux suites n'ont pas de limite dans 

Démonstration Puisque la suite $( u _ { n } ) _ { n }$ est équivalente à la suite $( v _ { n } ) _ { n } .$ , il existe un entier $p$ et une suite $( \Lambda _ { n } ) _ { n }$ convergeant vers 1 tels que pour tout entier n supérieur à p 

$$
u _ {n} = \Lambda_ {n} \times v _ {n}.
$$

Si la suite $( v _ { n } ) _ { n }$ admet pour limite $\ell \in \overline { { \mathbb { R } } }$ alors d'après les propositions 5.9, page 18 1 et 5 . 1 1 , page 1 8 2 , la suite $( u _ { n } ) _ { n }$ admet aussi pour limite $\ell \in { \overline { { \mathbb { R } } } }$ En prenant la contraposée de l'assertion qui vient d'être démontrée, on établi<sup>t</sup> que si la suite $( u _ { n } ) _ { n }$ diverge alors la suite $( v _ { n } ) _ { n }$ diverge aussi . La relatio<sup>n</sup> d'équivalence étant une relation symétrique, la proposition est démontrée. D 

## Exemples

1 . La suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = ( n ^ { 2 } + 1 ) / ( n + 1 )$ tend vers +o puisque $u _ { n } \underset { + \infty } { \sim } n .$ 

2 . La suite $( v _ { n } ) _ { n }$ de terme général $\upsilon _ { n } = \ln ( n + 1 ) / ( 2 n + 1 ) ^ { 2 }$ converge vers 0 puisque $v _ { n } \underset { + \infty } { \sim } \ln ( n ) / ( 4 n ^ { 2 } )$ 

## 15.3 Exercices de synthèse

EXERCICE 6 

Montrer que ${ \frac { 1 } { x } } \ln ( x + 1 ) - { \frac { 1 } { x + 1 } } \ln ( x ) \sim { \frac { \ln ( x ) } { + \infty } } { \frac { \ln ^ { 2 } } { x ^ { 2 } } }$ 

$\textit { 2 - E n }$ déduire que $x ^ { \frac { 1 } { x + 1 } } - ( x + 1 ) ^ { \frac { 1 } { x } } \underset { + \infty } { \sim } - \frac { \ln ( x ) } { x ^ { 2 } } .$ 

EXERCICE 7 

Déterminer un équivalent au voisinage de 0 à la fonction 

$$
x \longmapsto \frac {1}{\tan (4 x)} \ln \left(\frac {1 + \tan (x)}{1 - \tan (x)}\right).
$$

En déduire la limite en $\frac { \pi } { 4 }$ de la fonction $x \mapsto ( \tan ( x ) ) ^ { \mathsf { c o t a n } ( 4 x ) }$ 

EXERCICE 8 Soit f la fonction définie par $f ( x ) = \ln ( 1 + \operatorname { t h } ( x ) )$ 

1 <sup>É</sup>tudier la fonction 1 e t tracer aussi précisément que possible s a représentation graphique. 

Montrer que $f ( x ) \ \underset { 0 } { \sim } \ x .$ 

Justifier que 1 définit une bijection de lR dans un intervalle I que l 'on précisera. On note $f ^ { - 1 }$ la bijection réciproque de 1. Déduire de ce qui précède le tableau de variation de $f ^ { - 1 }$ et tracer son graphe. 

Déterminer l 'expression de $f ^ { - 1 } ( y )$ pour tout $y \in I$ et donner un équivalent à $f ^ { - 1 }$ au voisinage de 

5 Calculer l a dérivée de $f ^ { - 1 }$ de manières diférentes : en utilisant la relation liant les dérivées de 1 et de $f ^ { - 1 }$ puis directement à partir de l 'expression de $f ^ { - 1 }$ 

## 15.4 Solution des exercices

Solution de l'exercice 1 

Pour tout réel x non nul, on a 

$$
\mathrm{E} (x) = \Lambda (x) x \quad \text { o   u } \Lambda : x \in \mathbb {R} ^ {*} \longmapsto \mathrm{E} (x) / x.
$$

( 1 7) Or pour tout réel x on a 

$$
x - 1 <   \operatorname{E} (x) \leqslant x,
$$

donc pour tout réel x non nul, 

$$
1 - \frac {1}{x} <   \Lambda (x) \leqslant 1.
$$

On en déduit que $\operatorname* { l i m } _ { x  - \infty } \Lambda ( x ) = 1$ et par conséquent que $\operatorname { E } ( x ) \sim x .$ . On a aussi $\operatorname* { l i m } _ { x  + \infty } \Lambda ( x ) = 1 { \mathrm { ~ e t ~ } } \operatorname { E } ( x ) \sim x .$ 

Solution de l'exercice 2 

1 - On a d'une part ch $\begin{array} { r } { \left( x \right) = \frac { 1 } { 2 } ( \mathrm { e } ^ { x } + \mathrm { e } ^ { - x } ) } \end{array}$ et d'autre part $\mathrm { e } ^ { x } = \mathcal { O } _ { - \infty } ( \mathrm { e } ^ { - x } )$ puisque 

$$
\lim _ {x \to - \infty} \frac {\mathrm{e} ^ {x}}{\mathrm{e} ^ {- x}} = \lim _ {x \to - \infty} \mathrm{e} ^ {2 x} = 0.
$$

On est donc dans la situation de la règle 3, p. 727, et l 'on peut écrire 

$$
\frac {\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}{2} \stackrel {\sim} {- \infty} \frac {\mathrm{e} ^ {- x}}{2}.
$$

L'argumentation pour vérifier la relation sh $\begin{array} { r } { . ( x ) \underset { + \infty } { \sim } \frac { 1 } { 2 }  { \mathrm { e } } ^ { x } } \end{array}$ est identique et utilise la relation $\begin{array} { r } { \mathrm { s h } ( x ) = \frac { 1 } { 2 } ( \mathrm { e } ^ { x } - \mathrm { e } ^ { - x } ) } \end{array}$ . Puisque la fonction cosinus hyperbolique est paire, on déduit de la proposition 15.9 que 

$$
\operatorname{ch} (x) \underset {+ \infty} {\sim} \frac {\mathrm{e} ^ {x}}{2}.
$$

La relation d'équivalence ,. étant transitive (voir la proposition 15.6) on a $\underset { + \infty } { \sim }$ l 'implication 

$$
\left(\operatorname{ch} (x) \underset {+ \infty} {\sim} \frac {\mathrm{e} ^ {x}}{2} \text {et} \operatorname{sh} (x) \underset {+ \infty} {\sim} \frac {\mathrm{e} ^ {x}}{2}\right) \quad \Longrightarrow \quad \operatorname{ch} (x) \underset {+ \infty} {\sim} \operatorname{sh} (x).
$$

2 - Comme ch(O) = 1, on a $\operatorname { c h } ( x ) ~ { \underset { 0 } { \sim } } ~$ 1 . Pour $x \in \mathbb { R } ^ { * }$ , on a 

$$
{\frac {\operatorname{sh} (x)}{x}} = {\frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{2 x}} = \mathrm{e} ^ {- x} {\frac {\mathrm{e} ^ {2 x} - 1}{2 x}}.
$$

(18) On a 

$$
\lim _ {x \rightarrow 0} \mathrm{e} ^ {- x} = 1 \quad \text {et} \quad \lim _ {x \rightarrow 0} \frac {\mathrm{e} ^ {2 x} - 1}{2 x}. = \lim _ {y \rightarrow 0} \frac {\mathrm{e} ^ {y} - 1}{y} = 1
$$

On en déduit que $\operatorname* { l i m } _ { x \to 0 } { \frac { \operatorname { s h } ( x ) } { x } } = 1$ ce qui permet d'afirmer que $\operatorname { s h } ( x ) \ \sim \ x .$ 

## Solution de l'exercice 3

1 - La fonction $x \mapsto \ln ( x ^ { 2 } + 1 ) - \ln ( x )$ est définie sur $\mathbb { R } _ { + } ^ { * }$ . Pour $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
\ln (x ^ {2} + 1) - \ln (x) = \ln \left(\frac {x ^ {2} + 1}{x}\right) = \ln \left(x + \frac {1}{x}\right).
$$

Or $x + { \textstyle { \frac { 1 } { x } } } \sim x$ et cette quantité tend vers +o quand x tend vers +o. D 'après la proposition 15.8, on en déduit que 

$$
\ln (x ^ {2} + 1) - \ln (x) \underset {+ \infty} {\sim} \ln (x).
$$

2 - La fonction $x \mapsto \ln ( x ^ { 2 } + 1 ) - 2 \ln ( x )$ est définie sur $\mathbb { R } _ { + } ^ { * }$ . Pour $x \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
\ln (x ^ {2} + 1) - 2 \ln (x) = \ln \left(\frac {x ^ {2} + 1}{x ^ {2}}\right) = \ln \left(1 + \frac {1}{x ^ {2}}\right).
$$

Cette fois-ci , on a $\begin{array} { r } { 1 + \frac { 1 } { x ^ { 2 } } \underset { + \infty } { \sim } 1 } \end{array}$ et on ne peut donc pas utiliser la proposition 1 5 . 8 Toutefois $\ln ( 1 + u ) \underset { 0 } { \sim } u$ et $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \frac { 1 } { x ^ { 2 } } = 0 } \end{array}$ donc d'après la proposition 1 5 . 7 on a 

$$
\ln \left(1 + \frac {1}{x ^ {2}}\right) \underset {+ \infty} {\sim} \frac {1}{x ^ {2}}.
$$

## Solution de l'exercice 4

1 - Afin de déterminer un équivalent dans un voisinage à gauche de $\begin{array} { l } { { \frac { \pi } { 2 } } } \end{array}$ à la fonction tangente $\left( u \mapsto \tan ( u ) \right)$ , considérons le changement de variable $\begin{array} { r } { t = \frac { \pi } { 2 } - u } \end{array}$ calculons un équivalent dans un voisinage à droite de 0 pour la fonction $\begin{array} { r } { \psi ( t ) = \tan ( \frac { \pi } { 2 } - t ) } \end{array}$ . On a 

$$
\psi (t) = \frac {\sin (\frac {\pi}{2} - t)}{\cos (\frac {\pi}{2} - t)} = \frac {1}{\tan (t)}.
$$

Or $\tan ( t ) \ \underset { 0 ^ { + } } { \sim }$ t d'où tan $( u ) \underset { \frac { \pi } { 2 } ^ { - } } { \sim } \frac { 1 } { \frac { \pi } { 2 } - u }$ 

$2 \cdot 0 \mathrm { n }$ a tan $u \underset { \frac { \pi } { 2 } - } { \sim } \frac { 1 } { \frac { \pi } { 2 } - u } \mathrm { e t } \underset { x  + \infty } { \operatorname* { l i m } } \frac { 2 \pi x } { 4 x + 3 } = \frac { \pi } { 2 }$ . D 'après la proposition 1 5 . 7, on en déduit que 

$$
\tan \left(\frac {2 \pi x}{4 x + 3}\right) \underset {+ \infty} {\sim} \frac {1}{\frac {\pi}{2} - \frac {2 \pi x}{4 x + 3}} = \frac {8 x + 3}{3 \pi} \underset {+ \infty} {\sim} \frac {8 x}{3 \pi}.
$$

## Solution de l'exercice 5

- Les fonctions puissances d'exposant réel étant définies sur $| 0 , + \infty [$ , la fonction 

$$
f: x \longmapsto \left(\frac {1 + x}{1 - x}\right) ^ {\frac {1}{\sin (x)}}
$$

est définie pour tout $x \in \mathbb { R } \setminus \{ k \pi \mid \pi \in \mathbb { Z } \}$ tel que $\textstyle { \frac { 1 + x } { 1 - x } } \in ] 0 , + \infty [ .$ [. L'ensemble de définition de $f$ est donc $] - 1 , 0 [ \cup ] 0 , 1 [$ . Remarquons que la limite de $f$ en constitue une forme indéterminée. Pour $x \in ] - 1 , 0 [ \cup ] 0 , 1 [ ,$ [, on a 

$$
f (x) = \exp \left(\frac {1}{\sin (x)} \ln \left(\frac {1 + x}{1 - x}\right)\right) = \exp \left(\frac {\ln (1 + x)}{\sin (x)} - \frac {\ln (1 - x)}{\sin (x)}\right).
$$

Or 

$$
\ln (1 + x) \underset {0} {\sim} x, \qquad \ln (1 - x) \underset {0} {\sim} - x \quad \text { et } \quad \sin (x) \underset {0} {\sim} x
$$

donc 

$$
\lim _ {x \rightarrow 0} \frac {\ln (1 + x)}{\sin (x)} = 1 \quad \text { et } \quad \lim _ {x \rightarrow 0} \frac {\ln (1 - x)}{\sin (x)} = - 1.
$$

On en déduit que 

$$
\lim _ {x \rightarrow 0} \left(\frac {\ln (1 + x)}{\sin (x)} - \frac {\ln (1 - x)}{\sin (x)}\right) = 2
$$

et par conséquent , puisque la fonction exponentielle est continue en 2, que 

$$
\lim _ {x \to 0} \left(\frac {1 + x}{1 - x}\right) ^ {\frac {1}{\sin (x)}} = \mathrm{e} ^ {2}.
$$

Remarquons que l'usage des équivalents (dont la manipulation nécessite de nombreuses précautions calculatoires) est restreint à son minimum : une fois l 'indétermination levée, on raisonne avec les limites dont l'emploi est plus fami lier et surtout moins sujet à erreur. On veillera à ne pas conclure trop rapidement en sommant brutalement les équivalents en 0 de $\ln ( 1 + x )$ et de $- \ln ( 1 - x )$ On peut également procéder de manière un peu diférente en remarquant que 

$$
\frac {1 + x}{1 - x} = 1 + \frac {2 x}{1 - x}
$$

et que si x est au voisinage de 0 alors $u = 2 x / ( 1 - x )$ est également au voisinage de O. Puisque $\ln ( 1 + u ) \ \underset { 0 } { \sim }$ u on en déduit que 

$$
\ln \left(\frac {1 + x}{1 - x}\right) \sim \frac {2 x}{1 - x} \sim 2 x.
$$

Par ailleurs , sin $( x ) \underset { 0 } { \sim } x$ donc 

$$
{\frac {1}{\sin (x)}} \ln \left({\frac {1 + x}{1 - x}}\right) \sim 2
$$

et on conclut là encore que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = \mathrm { e } ^ { 2 } } \end{array}$ puisque la fonction exponentielle est continue en 2. 

On peut visualiser la fonction f en ayant recours à 

$$
> f := x - > ((1 + x) / (1 - x)) ^ {\wedge} (1 / \sin (x)):
$$

> l imit (f (x) , x=O) ; 

exp (2) 

> $\mathbf { \Sigma } ) , \mathbf { \Sigma } ) . 0 1 0 \mathbf { t } \left( \mathbf { f } \left( \mathbf { x } \right) , \mathbf { x } { = } - 1 . . 1 , \mathbf { y } { = } 0 . . 5 0 , \mathbf { d i s c o n t { = } t r u e } \right)$ ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/77e250ca27481cfd9d3ffa91f4574a0c653b1a20dba99d62fc1d505a41b0c212.jpg)


2 Soit $f : x \mapsto$ x argch $( x { \mathrm { ~ s h } } ( 1 / x ) )$ . Comme la fonction sh est impaire, la fonction f est impaire. La fonction argch est définie sur $[ 1 , + \infty [$ et pour tout $y \in \mathbb { R } ^ { + }$ , on $\begin{array} { r } { \mathbf { a } ^ { ( 1 9 ) } \mathbf { \Pi } \bar { \mathbf { s h } } ( y ) \geqslant y . } \end{array}$ . On en déduit que pour $x \in \mathbb { R } _ { + } ^ { * }$ , on a sh $\begin{array} { r } { \left( \frac { 1 } { x } \right) \geqslant \frac { 1 } { x } } \end{array}$ ce qui permet d'afirmer que f est définie sur $\mathbb { R } ^ { \ast }$ 

Remarquons que la limite de f en 0 est d 'une forme indéterminée. Pour calculer cette limite, utilisons la relation (voir p. 733) 

$$
\operatorname{argch} (x) \underset {+ \infty} {\sim} \ln (x).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { + } } x \ S \mathrm { h } ( 1 / x ) = + \infty } \end{array}$ , la proposition 1 5 . 7 indique que 

$$
\operatorname{argch} \left(x   \operatorname{sh} (1 / x)\right) \underset {0 ^ {+}} {\sim} \ln (x   \operatorname{sh} (1 / x)).
$$

Puisque sh $( u ) \underset { + \infty } { \sim } \frac { 1 } { 2 } \mathsf { e } ^ { u }$ , on a sh $\begin{array} { r } { ( 1 / x ) \underset { 0 ^ { + } } { \sim } \frac { 1 } { 2 } \mathrm { e } ^ { 1 / x } } \end{array}$ et 

$$
x \operatorname{sh} (1 / x) \underset {0 ^ {+}} {\sim} \frac {1}{2} x \mathrm{e} ^ {1 / x}.
$$

De plus, comme la limite en 0 de $x \mapsto x \ S { \mathrm { h } } ( 1 / x )$ est diférente de 1 , la proposition 15.8 indique que 

$$
\operatorname{argch} \left(x \operatorname{sh} (1 / x)\right) \underset {0 ^ {+}} {\sim} \ln \left(\frac {x e ^ {1 / x}}{2}\right).
$$

On a 

$$
\ln \left(\frac {x e ^ {1 / x}}{2}\right) = \ln (x) + \ln \left(e ^ {1 / x}\right) - \ln (2) = \ln (x) + \frac {1}{x} - \ln (2)
$$

et $\begin{array} { r } { \ln ( x ) - \ln ( 2 ) = \mathcal { O } _ { 0 ^ { + } } \left( 1 / x \right) \mathrm { c a r } \operatorname* { l i m } _ { x \to 0 ^ { + } } x \ln ( x ) = 0 \mathrm { e t } \operatorname* { l i m } _ { x \to 0 ^ { + } } x \ln ( 2 ) = 0 . \mathrm { O n } ( \mathrm { O } ^ { + } ) = x \to 0 } \end{array}$ en déduit que 

$$
\operatorname{argch} \left(x \operatorname{sh} (1 / x)\right) \underset {0 ^ {+}} {\sim} \frac {1}{x},
$$

puis que $f ( x ) \underset { 0 ^ { + } } { \sim } 1$ , Ce qui permet de conclure que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { + } } x \operatorname { a r g c h } ( x \operatorname { s h } ( 1 / x ) ) = 1 } \end{array}$ <sup>On</sup> <sup>peut</sup> <sup>visualiser</sup> <sup>l a</sup> <sup>fonction</sup> <sup>f</sup> <sup>e n</sup> <sup>ayant</sup> <sup>recours</sup> <sup>à</sup> MAPLE. 

> f : =x - >x*arc cosh $( \mathbf { x } * \mathbf { s i n h } ( 1 / \mathbf { x } ) )$ : > l imit (f (x) , x=O , right ) ; 

1 

$> 1 \mathrm { i } \mathrm { m } \mathrm { i } \mathrm { t } \left( \mathrm { f } \left( \mathrm { x } \right) , \mathrm { x } { = } { + } \mathrm { i } \mathrm { n } \mathrm { f } \mathrm { i } \mathrm { n } \mathrm { i } \mathrm { t } \mathrm { y } \right)$ ; 

$$
\frac {1}{3} \sqrt {3}
$$

$\mathbf { \Sigma } > \mathbf { \ p l o t } \left( \mathbf { f } \left( \mathbf { x } \right) , \mathbf { x } { = } \mathbf { - } \mathbf { 4 } \mathbf { . } \mathbf { \Sigma } . 4 , \mathbf { y } { = } \mathbf { - } \mathbf { 1 } \mathbf { . \Sigma } . \mathbf { 1 } , \mathsf { d i s c o n t { = } } \mathbf { t r u e } \right)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/8ed3cc757703c16959d62266645aeb3c1b30b5ed60503cb858d4c5e3ceda875f.jpg)


Solution de l'exercice 6 

1 - On a 

$$
\begin{array}{r c l} \frac {1}{x} \ln (x + 1) - \frac {1}{x + 1} \ln (x) & = & \frac {1}{x + 1} \ln (x + 1) \left(1 + \frac {1}{x} - \frac {\ln (x)}{\ln (x + 1)}\right) \\ & \underset {+ \infty} {\sim} & \frac {1}{x} \ln (x) \left(1 + \frac {1}{x} - \frac {\ln (x)}{\ln (x + 1)}\right) \end{array}
$$

car $x + 1 \underset { + \infty } { \sim } x .$ Vérifions que 

$$
1 + \frac {1}{x} - \frac {\ln (x)}{\ln (x + 1)} \underset {+ \infty} {\sim} \frac {1}{x}
$$

en montrant que la limite du quotient de ces deux fonctions vaut 1 . On a 

$$
\begin{array}{c} x \left(1 + \frac {1}{x} - \frac {\ln (x)}{\ln (x + 1)}\right) = 1 + x - \frac {x \ln (x)}{\ln (x + 1)} = 1 + \frac {x \ln (x + 1) - x \ln (x)}{\ln (x + 1)} \\ = 1 + \frac {x}{\ln (x + 1)} \ln \left(1 + \frac {1}{x}\right). \end{array}
$$

Or 

$$
\ln \left(1 + \frac {1}{x}\right) \underset {+ \infty} {\sim} \frac {1}{x} \quad \text { et } \quad \frac {x}{\ln (x + 1)} \underset {+ \infty} {\sim} \frac {x}{\ln (x)}
$$

d'où 

$$
{\frac {x}{\ln (x + 1)}} \ln \left(1 + {\frac {1}{x}}\right) \underset {+ \infty} {\sim} {\frac {1}{\ln (x)}}.
$$

On en déduit que 

$$
\lim _ {x \rightarrow + \infty} \frac {x}{\ln (x + 1)} \ln \left(1 + \frac {1}{x}\right) = 0
$$

puis que 

$$
\lim _ {x \rightarrow + \infty} x \left(1 + \frac {1}{x} - \frac {\ln (x)}{\ln (x + 1)}\right) = 1.
$$

On peut donc conclure que 

$$
{\frac {1}{x}} \ln (x + 1) - {\frac {1}{x + 1}} \ln (x) \underset {+ \infty} {\sim} {\frac {\ln (x)}{x ^ {2}}}.
$$

2 On a 

$$
x ^ {\frac {1}{x + 1}} - (x + 1) ^ {\frac {1}{x}} = \exp \left(\frac {\ln (x)}{x + 1}\right) \left(1 - \exp \left(\frac {\ln (x)}{x + 1} - \frac {\ln (x + 1)}{x}\right)\right).
$$

Comme la fonction $\scriptstyle x \mapsto \exp \left( { \frac { \ln ( x ) } { x + 1 } } \right)$ admet pour limite 1 en $+ \infty$ , on a 

$$
\exp \left(\frac {\ln (x)}{x + 1}\right) \underset {+ \infty} {\sim} 1.
$$

Par ailleurs puisque $\mathrm { e } ^ { u } - 1 \mathrm { ~ ‰ ~ }$ u on a d'après la première partie de l'exercice 

$$
\exp \left(\frac {\ln (x)}{x + 1} - \frac {\ln (x + 1)}{x}\right) - 1 \underset {+ \infty} {\sim} \frac {\ln (x)}{x ^ {2}}.
$$

Finalement on peut conclure que 

$$
x ^ {\frac {1}{x + 1}} - (x + 1) ^ {\frac {1}{x}} \underset {+ \infty} {\sim} - \frac {\ln (x)}{x ^ {2}}.
$$

Solution de l'exercice 7 

1 - On a tan $( 4 u ) \ \underset { 0 } { \sim }$ 4u. On a également pour $\textstyle u \in ] - { \frac { \pi } { 4 } } , { \frac { \pi } { 4 } } [$ [ , 

$$
\ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) = \ln (1 + \tan (u)) - \ln (1 - \tan (u))
$$

et 

$$
\ln (1 + \tan (u)) \underset {0} {\sim} \tan (u) \underset {0} {\sim} u, \qquad \ln (1 - \tan (u)) \underset {0} {\sim} - \tan (u) \underset {0} {\sim} - u
$$

mais nous ne sommes pas dans une situation où il est licite de sommer les deu<sub>x</sub> équivalents. Pour « lever cette indétermination » nous pouvons écrire 

$$
\ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) = \ln \left(\frac {(1 + \tan (u)) ^ {2}}{1 - \tan^ {2} (u)}\right) = 2 \ln (1 + \tan (u)) - \ln (1 - \tan^ {2} (u)).
$$

On a $\ 2 \ln ( 1 + \tan ( u ) ) \ \underset { 0 } { \sim } \ 2 u , - \ln ( 1 - \tan ^ { 2 } ( u ) ) \ \underset { 0 } { \sim } \ u ^ { 2 } \mathrm { e t } \ u ^ { 2 } = \mathcal { O } _ { 0 } ( u )$ donc d'après la règle 3 page 727, on en déduit que 

$$
\ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) \sim 2 u.
$$

Une autre façon de procéder consiste à écrire 

$$
\ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) = \ln \left(1 + \frac {2 \tan (u)}{1 - \tan (u)}\right) \underset {0} {\sim} \frac {2 \tan (u)}{1 - \tan (u)} \underset {0} {\sim} 2 u.
$$

Finalement , 

$$
\frac {1}{\tan (4 u)} \ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) \sim \frac {2 u}{4 u} = \frac {1}{2}.
$$

2 - La fonction $f : x \mapsto ( \tan ( x ) ) ^ { \arctan ( 4 x ) }$ est définie sur $\mathbb { R } _ { + } ^ { * }$ et 

$$
(\tan (x)) ^ {\cot \tan (4 x)} = \exp \left(\frac {\ln (\tan (x))}{\tan (4 x)}\right).
$$

On a 

$$
\lim _ {x \to \frac {\pi}{4}} f (x) = \lim _ {u \to 0} f (u + \frac {\pi}{4}) = \lim _ {u \to 0} \exp \left(\frac {\ln (\tan (u + \frac {\pi}{4}))}{\tan (4 u + \pi)}\right).
$$

Or 

$$
\tan (u + \frac {\pi}{4}) = \frac {1 + \tan (u)}{1 - \tan (u)} \quad \text {et} \quad \tan (4 u + \pi) = \tan (4 u),
$$

donc 

$$
\lim _ {x \to \frac {\pi}{4}} f (x) = \lim _ {u \to 0} \exp \left(\frac {1}{\tan (4 u)} \ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right)\right).
$$

D 'après la question précédente, on a 

$$
\lim _ {u \rightarrow 0} \frac {1}{\tan (4 u)} \ln \left(\frac {1 + \tan (u)}{1 - \tan (u)}\right) = \frac {1}{2}.
$$

La fonction exponentielle étant continue en $\textstyle { \frac { 1 } { 2 } }$ , on en déduit $\operatorname* { l i m } _ { x \to { \frac { \pi } { 4 } } } f ( x ) = { \mathrm { e } } ^ { \frac { 1 } { 2 } }$ 

## Solution de l'exercice 8

1 - La fonction tangente hyperbolique est définie sur R Elle est à valeurs dans $] - 1 , 1 [$ . On a donc $0 < 1 + \operatorname { t h } ( x ) < 2$ pour tout $x \in \mathbb { R }$ On en déduit que $f$ est définie sur R La fonction I n 'est ni paire, ni impaire, ni périodique. Elle est continue sur IR car la fonction tangente hyperbolique est continue sur IR et la fonction logarithme est continue sur JO, 2 [. Elle est dérivable sur $\mathbb { R } ,$ , de dérivée en $x \in \mathbb { R }$ 

$$
f ^ {\prime} (x) = \frac {1 - \operatorname{th} ^ {2} (x)}{1 + \operatorname{th} (x)} = 1 - \operatorname{th} (x).
$$

La fonction $f ^ { \prime }$ est strictement positive sur $\mathbb { R } ,$ et par conséquent $f$ est strictement croissante sur R On a le tableau de variation suivant : 

<table><tr><td>x</td><td><eq>-\infty</eq></td><td></td><td><eq>+\infty</eq></td></tr><tr><td><eq>f&#x27;(x)</eq></td><td>2</td><td>+</td><td>0</td></tr><tr><td><eq>f(x)</eq></td><td><eq>-\infty</eq></td><td><eq>\nearrow</eq></td><td><eq>\ln(2)</eq></td></tr></table>

2 - On a ln $\left( 1 + u \right) \underset { 0 } { \sim } u$ et $\operatorname* { l i m } _ { x  0 } \operatorname { t h } ( x ) = 0$ donc $\ln ( 1 + \operatorname { t h } ( x ) ) \ \underset { 0 } { \sim } \ \operatorname { t h } ( x )$ . Puisque $\operatorname { t h } ( x ) \ \sim \ x$ On obtient $\ln ( 1 + \operatorname { t h } ( x ) ) \ \underset { 0 } { \sim } \ x .$ 

- L'application $f$ est continue et strictement croissante sur R Elle définit donc une bijection de IR dans $f ( \mathbb { R } ) = ] - \infty ,$ ln 2 [ . Sa bijection réciproque $f ^ { - 1 } { } .$ est une application continue et de même sens de monotonie. Elle admet le tableau de variation suivant : 

<table><tr><td>x</td><td>-∞</td><td>ln 2</td></tr><tr><td><eq>f^{-1}(x)</eq></td><td>-∞</td><td>+∞</td></tr></table>

Les représentations graphiques d e $f ^ { - 1 }$ e t d e I sont symétriques l 'une d e l'autre, par la symétrie axiale par rapport à la droite d 'équation $y = x$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/76baf3fc2ac7a310a78bc1c3e98d167c8589713c5ba9f9aed899d38109db5875.jpg)


4 - Les applications I et $f ^ { - 1 }$ sont liées par la relation 

$$
\forall x \in \mathbb {R} \quad \forall y \in ] - \infty , \ln 2 [ \quad \left(y = f (x) \quad \Longleftrightarrow \quad x = f ^ {- 1} (y)\right).
$$

O n a les équivalences suivantes 

$$
\begin{array}{r c l} y = \ln (1 + \operatorname{th} (x)) & \Longleftrightarrow & 1 + \operatorname{th} (x) = \mathrm{e} ^ {y} \quad \Longleftrightarrow \quad \operatorname{th} (x) = \mathrm{e} ^ {y} - 1 \\ & \Longleftrightarrow & x = \operatorname{argth} (\mathrm{e} ^ {y} - 1). \end{array}
$$

Ainsi, 

$$
f ^ {- 1}: y \in ] - \infty , \ln 2 [ \longmapsto \operatorname{argth} (\mathrm{e} ^ {y} - 1).
$$

On a $\mathrm { a r g t h } ( u ) \mathbf { \Sigma } _ { 0 } \sim \left( u \right)$ et $\operatorname* { l i m } _ { y  0 } \mathrm { e } ^ { y } - 1 = 0$ , donc $\mathrm { a r g t h } ( \mathrm { e } ^ { y } - 1 ) \underset { 0 } { \sim } \mathrm { e } ^ { y } - 1$ . Puisque $\mathrm { e } ^ { y } - 1 \ \underset { 0 } { \sim } \ y$ on en conclut que $f ^ { - 1 } ( y ) \underset { 0 } { \sim } y .$ 

5 - En utilisant la proposition 1 4 . 2 , on obtient pour tout $y \in ] - \infty ,$ ln $2 [ $ , 

$$
\left(f ^ {- 1}\right) ^ {\prime} (y) = \frac {1}{f ^ {\prime} \left(f ^ {- 1} (y)\right)} = \frac {1}{1 - \operatorname{th} \left(f ^ {- 1} (y)\right)} = \frac {1}{2 - \mathrm{e} ^ {y}}.
$$

Par ailleurs , par un calcul direct, on obtient 

$$
\left(f ^ {- 1}\right) ^ {\prime} (y) = \left(\operatorname{argth} \left(\mathrm{e} ^ {y} - 1\right)\right) ^ {\prime} = \frac {\mathrm{e} ^ {y}}{1 - \left(\mathrm{e} ^ {y} - 1\right) ^ {2}} = \frac {1}{2 - \mathrm{e} ^ {y}}.
$$

# Dérivabilité des fonctions réelles d'une variable réelle

## 16.1 Dérivée d'une fonction réelle

## Définitions

## DÉFINITION 16. 1

� Soient I un intervalle ouvert, x 0 u n élément de I e t f une application définie sur I . On dit que f est dérivable en $\scriptstyle x _ { 0 }$ si la quantité 

$$
\Delta_ {x _ {0}} (h) = \frac {f (x _ {0} + h) - f (x _ {0})}{h}
$$

admet une limite quand h tend vers O . Cette limite, notée $f ^ { \prime } ( x _ { 0 } )$ , est appelée dérivée de f en xo . 

� On dit que f est dérivable sur un intervalle ouvert $J \subset I$ si pour tout $x \in J _ { : }$ f est dérivable en x. On appelle dans ce cas dérivée de f et on note $f ^ { \prime }$ l 'application de dans lR qui à $x \in J$ associe $f ^ { \prime } ( x )$ la dérivée de f en x . 

## Exemples

La dérivée de l'application $\boldsymbol { x } \in \mathbb { R } \mapsto \boldsymbol { x } ^ { 2 }$ en $\scriptstyle x _ { 0 }$ vaut $2 { x } _ { 0 }$ . En efet , pour tout $h \in \mathbb { R } ^ { * }$ on a 

$$
\Delta_ {x _ {0}} (h) = \frac {(x _ {0} + h) ^ {2} - x _ {0} ^ {2}}{h} = \frac {2 x _ {0} h + h ^ {2}}{h} = 2 x _ {0} + h
$$

d'où lim $_ { \cdot h  0 } \ \Delta _ { x _ { 0 } } ( h ) = 2 x _ { 0 }$ 

2. La dérivée de la fonction sinus en x0 vaut $\cos ( x _ { 0 } )$ . En efet , pour tout $h \in \mathbb { R } ^ { * }$ 

$$
\begin{array}{r l} \Delta_ {x _ {0}} (h) & = \frac {\sin (x _ {0} + h) - \sin (x _ {0})}{h} = \frac {\sin (x _ {0}) \cos (h) + \cos (x _ {0}) \sin (h) - \sin (x _ {0})}{h} \\ & = \cos (x _ {0}) \frac {\sin (h)}{h} - \sin (x _ {0}) \frac {1 - \cos (h)}{h}. \end{array}
$$

On a $\cos ( h ) - 1 _ { \mathrm { ~ \scriptsize ~  ~ } } \sim - \frac { 1 } { 2 } h ^ { 2 } \mathrm { ~ d } ^ { \mathrm { { \tiny ~ \circ ~ } } } \mathsf { u } _ { \mathrm { ~ \tiny ~  ~ } } ^ { \frac { 1 } { h } } ( 1 - \cos ( h ) ) _ { \mathrm { ~ \scriptsize ~  ~ } } \sim - \frac { 1 } { 2 } h \mathrm { ~ e t ~ } \operatorname* { l i m } _ { h  0 } \frac { 1 } { h } \sin ( h ) = 1 . \mathrm { ~ O n ~ }$ en déduit que $\operatorname* { l i m } _ { h  0 } \Delta _ { x _ { 0 } } ( h ) = \cos ( x _ { 0 } )$ 

3 . L'application $f : x \in \mathbb { R } \mapsto { \left\{ \begin{array} { l l } { x \sin ( 1 / x ) } & { { \mathrm { ~ s i ~ } } x \neq 0 } \\ { 0 } & { { \mathrm { ~ s i ~ } } x = 0 } \end{array} \right. }$ mais n'est pas dérivable en O. En efet, pour tout $h \in \mathbb { R } ^ { \ast }$ 

$$
\Delta_ {x _ {0}} (h) = \frac {f (h) - f (0)}{h} = \sin (1 / h)
$$

et cette quantité $\mathbf { n ^ { \prime } a }$ pas de limite <sup>c</sup>2> lorsque h tend vers O. 

EXERCICE 1 Montrer que l a dérivée de l a fonction cosinus en $x _ { 0 } \in \mathbb { R }$ vaut $- \sin ( x _ { 0 } )$ 

## Remarques

1 . La quantité $\begin{array} { r } { \Delta _ { x _ { 0 } } ( h ) = \frac { 1 } { h } ( f ( x _ { 0 } + h ) - f ( x _ { 0 } ) ) } \end{array}$ est appelée taux d 'accroissemen<sub>t</sub> de $f$ entre $x _ { 0 } + h$ et xo . Il résulte de la définition 1 6 . 1 que f a une limite en $x _ { 0 }$ si son taux d'accroissement entre $x _ { 0 } + h$ et xo a une limite quand h tend vers O 

2 . La dérivée de f en $x _ { 0 }$ est parfois notée $\textstyle { \frac { \mathrm { d } f } { \mathrm { d } x } } ( x _ { 0 } )$ et si $f$ est dérivable en $\scriptstyle x _ { 0 }$ alors on obtient également en considérant le changement de variable $x = x _ { 0 } + h$ 

$$
f ^ {\prime} (x _ {0}) = \lim _ {x \to x _ {0}} \frac {f (x) - f (x _ {0})}{x - x _ {0}}.
$$

3 . La tangente à la représentation graphique de f au point $( x _ { 0 } , y _ { 0 } )$ <sup>a</sup> pour équation $y = y _ { 0 } + f ^ { \prime } ( x _ { 0 } ) ( x - x _ { 0 } )$ , voir la figure 1 . 

EXERCICE 2 Soit f une application dérivable sur un intervalle ouvert I et $x _ { 0 } \in I$ Calculer les deux limites suivantes : 

$$
\lim _ {h \rightarrow 0} \frac {f (x _ {0} + h ^ {2}) - f (x _ {0} + h)}{h} \quad \text { et } \quad \lim _ {h \rightarrow 0} \frac {f (x _ {0} + h) - f (x _ {0} - h)}{2 h}.
$$

DÉFINITION 16 . 2 Soient f une application définie sur un intervalle ouvert I et $x _ { 0 } \in I$ On dit que f est dérivable à droite (resp. à gauche) en $x _ { 0 }$ si la quantité 

$$
\Delta_ {x _ {0}} (h) = \frac {f (x _ {0} + h) - f (x _ {0})}{h}
$$

admet une limite à droite (resp. à gauche) en x0 . Cette limite est notée $f _ { d } ^ { \prime } ( x _ { 0 } )$ $( r e s p . \ f _ { g } ^ { \prime } ( x _ { 0 } ) )$ et elle est appelée dérivée à droite (resp. à gauche) de f en xo <sup>.</sup> 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/0d252cf88dfaf03e2cd7625dc257e6333bf04f472cf6871abac52c0039023809.jpg)



Fig. 1 Tangente en $( x _ { 0 } , y _ { 0 } )$ à la représentation graphique de la fonction f.


## Exemples

1. Considérons la fonction valeur absolue. Puisque pour tout $h \in \mathbb { R } ^ { \ast }$ 

$$
\Delta_ {0} (h) = \frac {| h | - | 0 |}{h} = \frac {| h |}{h},
$$

on a $\begin{array} { r } { \operatorname* { l i m } _ { h  0 ^ { + } } \Delta _ { 0 } ( h ) = 1 } \end{array}$ . La fonction valeur absolue est donc dérivable à droite en 0 de dérivée égale à 1. Par ailleurs, puisque $\begin{array} { r } { \operatorname* { l i m } _ { h  0 ^ { - } } \Delta _ { 0 } ( h ) = - 1 } \end{array}$ , la fonction valeur absolue est dérivable à gauche en 0 de dérivée égale à - 1 . Elle n'est pas dérivable en 0 car $\Delta _ { 0 } ( h )$ n'a pas de limite quand h tend vers O. 

2. Considérons l'application $f : x \in \mathbb { R } ^ { * } \mapsto | \arctan ( 1 / x ) |$ . Elle est définie et continue sur IR* car la fonction arc-tangente est continue sur IR* à valeurs dans $\begin{array} { r } { J = \rfloor - \frac { \pi } { 2 } , 0 [ \cup ] 0 , \frac { \pi } { 2 } [ } \end{array}$ et la fonction valeur absolue est continue sur Elle est prolongeable par continuité en 0 en posant $\begin{array} { r } { f ( 0 ) = \frac { \pi } { 2 } } \end{array}$ car 

$$
\lim _ {x \to 0 ^ {+}} \arctan (1 / x) = \lim _ {t \to + \infty} \arctan (t) = \frac {\pi}{2}
$$

et f est paire. Pour $h \in \mathbb { R } _ { + } ^ { * }$ , o n a 

$$
\Delta_ {0} (h) = \frac {f (h) - f (0)}{h} = \frac {| \arctan (1 / h) | - \frac {\pi}{2}}{h} = \frac {\arctan (1 / h) - \frac {\pi}{2}}{h}.
$$

0 r, pour tout $x \in \mathbb { R } _ { + } ^ { * } \ \mathrm { o n } \ \mathsf { a } ^ { ( 3 ) } \ \arctan ( 1 / x ) + \arctan ( x ) = { \frac { \pi } { 2 } } \ \mathsf { e t } \ \arctan ( x ) \ \sim \ x ;$ 

on a donc 

$$
\Delta_ {0} (h) = - \frac {\arctan (h)}{h} \underset {0 ^ {+}} {\sim} - 1.
$$

On en déduit que f est dérivable à droite en 0 de dérivée à droite $f _ { d } ^ { \prime } ( 0 ) = - 1$ Un calcul en tout point similaire permet d'établir que f est dérivable à gauch<sub>e</sub> en 0 de dérivée à gauche $f _ { g } ^ { \prime } ( 0 ) = 1$ 

3 . L a fonction racine carré n 'est pas dérivable à droite en 0 car pour $h \in \mathbb { R } _ { + } ^ { * }$ la quantité 

$$
\Delta_ {0} (h) = \frac {f (h) - f (0)}{h} = \frac {1}{\sqrt {h}}
$$

n'a pas de limite à droite en 0 ; on a $\begin{array} { r } { \operatorname* { l i m } _ { h  0 ^ { + } } \Delta _ { 0 } ( h ) = + \infty } \end{array}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/293a1490ee3e3a2792024232751c97574e0e3eeadf224f82492285b226cbb167.jpg)



Fig. 2 Représentations graphiques des fonctions $x \mapsto { \sqrt { x } }$ et x f- 1 arctan ( l/x) I .


L a proposition suivante résulte des propriétés des limites , voir page 613 

PROPOSITION 1 6 . 1 Une condition nécessaire et sufisante pour qu 'une fonc tion f soit dérivable en xo est qu 'elle soit dérivable à droite en x0 et dérivable à gauche en xo et que $f _ { g } ^ { \prime } ( x _ { 0 } ) = f _ { d } ^ { \prime } ( x _ { 0 } )$ 

Remarque On dit qu'une fonction f est dérivable sur l'intervalle fermé [a, b] , si elle est dérivable en tout $x _ { 0 } \in \left| a , b \right|$ et si elle est dérivable à droite en a et à gauche en b. 

## Interprétation graphique

X Si li $\mathrm { m } _ { h  0 ^ { \pm } } \Delta _ { x _ { 0 } } ( h ) = \pm \infty$ alors la représentation graphique de f possède une demie tangente verticale au point $( x _ { 0 } , y _ { 0 } )$ . C 'est le cas par exemple de la fonction racine carrée en (0, 0 ) , voir la figure 2 . 

X Si f est continue en xo et admet des dérivées à gauche et à droite en $x _ { 0 }$ telles que $f _ { d } ^ { \prime } ( x _ { 0 } ) \neq f _ { g } ^ { \prime } ( x _ { 0 } )$ alors la représentation graphique de f présente un oint anguleux en $( x _ { 0 } , f ( x _ { 0 } ) )$ . C 'est le cas par exemple de la fonction valeur absol<sup>ue</sup> en (0, 0) ou de la fonction f définie par $f ( x ) = | \arctan ( 1 / x ) |$ pour $x \in \mathbb { R } ^ { * }$ e $\begin{array} { r } { f ( 0 ) = \frac { \pi } { 2 } } \end{array}$ , voir la figure 2 . 

L'ensemble des points où une fonction est dérivable est appelé l 'ensemble d dérivabilité de la fonction. 

L'ensemble de dérivabilité n'est pas toujours identique à l'ensemble de définition de la fonction. Ainsi, la fonction valeur absolue est définie sur JR, continue sur lR mais elle est dérivable sur $\mathbb { R } ^ { \ast }$ (elle est dérivable à gauche et à droite en 0 mais n'est pas dérivable en 0) . 

L'ensemble de dérivabilité d'une fonction f n'est pas l'ensemble des réels x où l'expression de la dérivée $f ^ { \prime } ( x )$ a un sens. Par exemple, la dérivée de la fonction argument tangente hyperbolique est $\textstyle x \mapsto { \frac { 1 } { 1 - x ^ { 2 } } }$ et $\scriptstyle { \frac { 1 } { 1 - x ^ { 2 } } }$ est défini pour tout $x \in \mathbb { R } \backslash \{ - 1 , 1 \}$ mais la fonction argument tangente hyperbolique qui est définie sur ] - 1 , l [ ne peut pas avoir pour ensemble de dérivabilité JR $\backslash \{ - 1 , 1 \}$ 

PROPOSITION 1 6 . 2 Soient f une application définie sur un intervalle ouvert I et $x _ { 0 } \in I .$ . Si f est dérivable en xo alors f est continue en $x _ { 0 }$ 

Démonstration Soit $h \in \mathbb { R } ^ { * }$ tel que $x _ { 0 } + h \in I .$ . On peut écrire, vérifier que le membre de droite se simplifie, 

$$
f (x _ {0} + h) = f (x _ {0}) + h \frac {f (x _ {0} + h) - f (x _ {0})}{h}.
$$

$\operatorname { O r } , f$ étant dérivable en $\scriptstyle x _ { 0 } .$ , on a 

$$
\lim _ {h \to 0} \frac {f (x _ {0} + h) - f (x _ {0})}{h} = f ^ {\prime} (x _ {0}),
$$

et par conséquent 

$$
\lim _ {h \to 0} h \frac {f (x _ {0} + h) - f (x _ {0})}{h} = 0.
$$

On a donc lim $1 _ { h  0 } f ( x _ { 0 } + h ) = f ( x _ { 0 } )$ , ce qui d'après la définition signifie que f est continue en $x _ { 0 }$ □ 

Remarque La réciproque est fausse : une fonction peut être continue en un point sans être dérivable en ce point. C 'est le cas de la fonction valeur absolue en O. On ne peut donc pas déduire l'ensemble de continuité d'une fonction à partir de son ensemble de dérivabilité (sauf si l'ensemble de dérivabilité coïncide avec l'ensemble de définition de la fonction) . 

EXERCICE 3 En utilisant la définition 1 6 . 1 , justifier les résultats sui vants : 

$$
\lim _ {h \to 0} \frac {\ln (h + 1)}{h} = 1 \quad \text {et} \quad \lim _ {h \to 0} \frac {\mathrm{e} ^ {h} - 1}{h} = 1.
$$

## 16.1.2 Dérivées des fonctions usuelles

On rappelle les dérivées des fonctions usuelles et leur ensemble de dérivabilité 

<table><tr><td>f</td><td>Ens. de dérivabilité</td><td><eq>f&#x27;(x)</eq></td></tr><tr><td><eq>x \mapsto x^n \quad (n \in \mathbb{N})</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>nx^{n-1}</eq></td></tr><tr><td><eq>x \mapsto \sin(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>\cos(x)</eq></td></tr><tr><td><eq>x \mapsto \cos(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>-\sin(x)</eq></td></tr><tr><td><eq>x \mapsto \tan(x)</eq></td><td><eq>\mathbb{R} \setminus \{\frac{\pi}{2} + k\pi; k \in \mathbb{Z}\}</eq></td><td><eq>1 + \tan^2(x) \quad \text{ou} \quad \frac{1}{\cos^2(x)}</eq></td></tr><tr><td><eq>x \mapsto x^\alpha \quad (\alpha \in \mathbb{R})</eq></td><td><eq>\mathbb{R}_+^*</eq></td><td><eq>\alpha x^{\alpha-1}</eq></td></tr><tr><td><eq>x \mapsto \ln(x)</eq></td><td><eq>\mathbb{R}_+^*</eq></td><td><eq>\frac{1}{x}</eq></td></tr><tr><td><eq>x \mapsto e^x</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>e^x</eq></td></tr><tr><td><eq>x \mapsto \text{sh}(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>\text{ch}(x)</eq></td></tr><tr><td><eq>x \mapsto \text{ch}(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>\text{sh}(x)</eq></td></tr><tr><td><eq>x \mapsto \text{th}(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>1 - \text{th}^2(x) \quad \text{ou} \quad \frac{1}{\text{ch}^2(x)}</eq></td></tr><tr><td><eq>x \mapsto \arcsin(x)</eq></td><td><eq>]-1,1[</eq></td><td><eq>\frac{1}{\sqrt{1-x^2}}</eq></td></tr><tr><td><eq>x \mapsto \arccos(x)</eq></td><td><eq>]-1,1[</eq></td><td><eq>\frac{-1}{\sqrt{1-x^2}}</eq></td></tr><tr><td><eq>x \mapsto \arctan(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>\frac{1}{1+x^2}</eq></td></tr><tr><td><eq>x \mapsto \argsh(x)</eq></td><td><eq>\mathbb{R}</eq></td><td><eq>\frac{1}{\sqrt{1+x^2}}</eq></td></tr><tr><td><eq>x \mapsto \argch(x)</eq></td><td><eq>]1,+\infty[</eq></td><td><eq>\frac{1}{\sqrt{x^2-1}}</eq></td></tr><tr><td><eq>x \mapsto \argth(x)</eq></td><td><eq>]-1,1[</eq></td><td><eq>\frac{1}{1-x^2}</eq></td></tr></table>

## 1 Propriétés algébriques de la dérivée

PROPOSITION 16.3 Soient f et g deux application définies sur un intervalle ouvert I. Si f et g sont dérivables en $x_0 \in I$ (resp. sur I) alors
✗ f + g est dérivable en $x_0$ (resp. sur I) et $(f + g)'(x_0) = f'(x_0) + g'(x_0)$ ;
✗ pour tout $\lambda \in \mathbb{R}$ , la fonction $\lambda \cdot f$ est dérivable en $x_0$ (resp. sur I) et $(\lambda \cdot f)'(x_0) = \lambda f'(x_0)$ ;
✗ f × g est dérivable en $x_0$ (resp. sur I) et $(f \times g)'(x_0) = f'(x_0) g(x_0) + f(x_0) g'(x_0)$ ;
✗ si de plus $g(x_0) \neq 0$ (resp. g ne s'annule pas sur I), $\frac{f}{g}$ est dérivable en $x_0$ (resp. sur I) et $\left(\frac{f}{g}\right)'(x_0) = \frac{f'(x_0) g(x_0) - f(x_0) g'(x_0)}{g(x_0)^2}$ . 

Démonstration Ces relations se démontrent toutes en utilisant la définition de la dérivée comme limite du taux d'accroissement , voir la définition 1 6 . 1 , et en exploitant les propriétés des limites . Démontrons la dernière relation ; les autres vérifications sont laissées en exercice. On a 

$$
\left(\frac {f}{g}\right) ^ {\prime} \left(x _ {0}\right) = \lim _ {x \rightarrow x _ {0}} \frac {\frac {f}{g} (x) - \frac {f}{g} \left(x _ {0}\right)}{x - x _ {0}}.
$$

Or 

$$
\begin{array}{r c l} \frac {\frac {f}{g} (x) - \frac {f}{g} (x _ {0})}{x - x _ {0}} & = & \frac {1}{x - x _ {0}} \frac {g (x _ {0}) f (x) - g (x) f (x _ {0})}{g (x) g (x _ {0})} \\ & = & \frac {1}{x - x _ {0}} \frac {g (x _ {0}) (f (x) - f (x _ {0})) + f (x _ {0}) (g (x _ {0}) - g (x))}{g (x) g (x _ {0})} \\ & = & \frac {1}{g (x)} \frac {f (x) - f (x _ {0})}{x - x _ {0}} - \frac {f (x _ {0})}{g (x) g (x _ {0})} \frac {g (x _ {0}) - g (x)}{x _ {0} - x}. \end{array}
$$

Étudions la limite du premier terme : 

$$
\begin{array}{r c l} \lim _ {x \to x _ {0}} \frac {1}{g (x)} \frac {f (x) - f (x _ {0})}{x - x _ {0}} & = & \left(\lim _ {x \to x _ {0}} \frac {1}{g (x)}\right) \left(\lim _ {x \to x _ {0}} \frac {f (x) - f (x _ {0})}{x - x _ {0}}\right) \\ & = & \frac {1}{g (x _ {0})} f ^ {\prime} (x _ {0}), \end{array}
$$

car g étant dérivable en $x _ { 0 } , g$ $\scriptstyle x _ { 0 }$ $g ( x _ { 0 } ) \neq 0 , 1 / g$ est continue en $\scriptstyle x _ { 0 }$ (voir la proposition 1 3 . 1 8 , page 622) 

Étudions la limite du second terme : 

$$
\begin{array}{r l r} \lim _ {x \to x _ {0}} \frac {f (x _ {0})}{g (x) g (x _ {0})} \frac {g (x _ {0}) - g (x)}{x _ {0} - x} & = & \left(\lim _ {x \to x _ {0}} \frac {f (x _ {0})}{g (x) g (x _ {0})}\right) \left(\lim _ {x \to x _ {0}} \frac {g (x _ {0}) - g (x)}{x _ {0} - x}\right) \\ & = & \frac {f (x _ {0})}{g (x _ {0}) ^ {2}} g ^ {\prime} (x _ {0}), \end{array}
$$

car $g$ étant dérivable en $x _ { 0 } , g$ est continue en $x _ { 0 }$ et puisque $g ( x _ { 0 } ) \neq 0 , 1 / g$ est continue en $\scriptstyle x _ { 0 }$ . On en déduit que 

$$
\begin{array}{r c l} \left(\frac {f}{g}\right) ^ {\prime} (x _ {0}) & = & \lim _ {x \to x _ {0}} \frac {\frac {f}{g} (x) - \frac {f}{g} (x _ {0})}{x - x _ {0}} = \frac {1}{g (x _ {0})} f ^ {\prime} (x _ {0}) - \frac {f (x _ {0})}{g (x _ {0}) ^ {2}} g ^ {\prime} (x _ {0}) \\ & = & \frac {f ^ {\prime} (x _ {0}) g (x _ {0}) - f (x _ {0}) g ^ {\prime} (x _ {0})}{g (x _ {0}) ^ {2}}. \end{array}
$$

La relation est démontrée. 

Exemple La fonction tangente est dérivable sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ car elle est définie comme le quotient de 2 fonctions , sinus et cosinus, dérivables sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ ,$ la fonction cosinus ne s'annulant pas sur cet intervalle. D ' après la quatrième relation de la proposition 16.3, la dérivée de la fonction tangente en $\boldsymbol { x } _ { 0 } \in ] - \frac { \pi } { 2 }$ , � [ est 

$$
\begin{array}{c} \tan^ {\prime} (x _ {0}) = \left(\frac {\sin}{\cos}\right) ^ {\prime} (x _ {0}) = \frac {\sin^ {\prime} (x _ {0}) \cos (x _ {0}) - \sin (x _ {0}) \cos^ {\prime} (x _ {0})}{\cos (x _ {0}) ^ {2}} \\ = \frac {\cos^ {2} (x _ {0}) + \sin^ {2} (x _ {0})}{\cos^ {2} (x _ {0})} = \frac {1}{\cos^ {2} (x _ {0})}. \end{array}
$$

On a aussi tan $\prime ( x _ { 0 } ) = 1 + \tan ^ { 2 } ( x _ { 0 } )$ 

Intéressons-nous à l a dérivée e n $x _ { 0 } = 0$ de l a fonction tangente. L a relation précédente indique que cette dérivée vaut 1 . Le taux d'accroissement pour la fonction tangente entre 0 et h vaut 

$$
\Delta_ {0} (h) = \frac {\tan (h) - \tan (0)}{h} = \frac {\tan (h)}{h}.
$$

D 'après la définition 1 6 . 1 , on a donc $\mathrm { l i m } _ { h  0 } \tan ( h ) / h = 1$ 

Nous admettons le résultat suivant concernant la dérivation des applications composées . 

PROPOSITION 16.4 Soient f une application définie sur un intervalle $o u \textmd { - }$ vert $I , J$ une partie de lR telle que $f ( I ) \subset J$ et g une application de dans � Soient $x _ { 0 } \in I$ et $y _ { 0 } = f ( x _ { 0 } ) \in J$ Si f est dérivable en $x _ { 0 }$ et si g est dérivable en y0 alors l 'application composée $g \circ f$ est dérivable en x0 et 

$$
(g \circ f) ^ {\prime} (x _ {0}) = f ^ {\prime} (x _ {0}) \times g ^ {\prime} (f (x _ {0})).
$$

## Exemples

1. Considérons l'application $\phi : x \in \mathbb { R } \mapsto \arcsin ( \cos ( x ) )$ . On a $\phi = g \circ f$ f où $f : x \in \mathbb { R } \mapsto \cos ( x ) \in [ - 1 , 1 ]$ et $g : x \in [ - 1 , 1 ] \mapsto$ arcsin(x) . L'application $\phi$ < est périodique de période 27r. L'application $f$ étant dérivable sur IR à valeurs dans $[ - 1 , 1 ]$ et l'application $g$ étant dérivable sur ] - I , I [, d'après la proposition I 6 . 4 , l'application <jJ est dérivable en tout $x _ { 0 } \in \mathbb { R }$ tel que $y _ { 0 } = f ( x _ { 0 } ) \in \left] - 1 , 1 \right[ , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } }$ à-dire pour $x _ { 0 } \in \cup _ { n \in \mathbb { Z } } ] k \pi , ( k + 1 ) \pi [$ . De plus , 

$$
\begin{array}{c} \phi^ {\prime} (x _ {0}) = f ^ {\prime} (x _ {0}) \times g ^ {\prime} (f (x _ {0})) = - \sin (x _ {0}) \frac {1}{\sqrt {1 - \cos^ {2} (x _ {0})}} \\ = - \frac {\sin (x _ {0})}{\sqrt {\sin^ {2} (x _ {0})}} = - \frac {\sin (x _ {0})}{| \sin (x _ {0}) |}. \end{array}
$$

<sup>On</sup> <sup>peut</sup> <sup>avoir</sup> <sup>recours</sup> à MAPLE <sup>pour</sup> <sup>illustrer</sup> <sup>cet</sup> <sup>exemple.</sup> <sup>La</sup> <sup>commande</sup> diff permet le calcul de dérivée. 

> f : =x - > arc s in ( cos (x) ) : 

> diff ( f (x) , x) ; 

$$
- \frac {\sin (x)}{\sqrt {1 - \cos^ {2} (x)}}
$$

> s impl ify (%) ; - csgn(sin(x)) 

La fonction csgn désigne sous la fonction signe qui vaut - I sur $\mathbb { R } _ { - } ^ { \ast }$ , 0 en et I sur $\mathbb { R } _ { + } ^ { * }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/e5ed946777456187e834345ee658400aa7f1c8ed8f074fa4359d81e1f6348552.jpg)


$$
> \text { plot } (f (x), x = - 3 * P i.. 3 * P i);
$$

2. Calculons la dérivée de $f : x \mapsto ( 1 + 1 / x ^ { 2 } ) ^ { x }$ . Les fonctions puissances d'exposant réel sont définies sur $\mathbb { R } _ { + } ^ { * }$ ; comme pour tout $x \in \mathbb { R }$ on a $1 + 1 / x ^ { 2 } \in \left[ 1 , + \infty \right]$ l'ensemble de définition de f est R Pour tout $x \in \mathbb { R }$ , on a 

$$
f (x) = \exp \left(x \ln (1 + 1 / x ^ {2})\right).
$$

L'application $\phi : x \in \mathbb { R } \mapsto 1 + 1 / x ^ { 2 }$ est dérivable sur $\mathbb { R } ^ { * }$ et $\phi ^ { \prime } : x \in \mathbb { R } ^ { * } \mapsto - 2 / x ^ { 3 }$ L'application $\psi : x \mapsto \ln ( 1 + 1 / x ^ { 2 } )$ est dérivable sur $\mathbb { R } ^ { \ast }$ car $\phi$ est dérivable sur $\mathbb { R } ^ { \ast }$ à valeurs dans $\mathrm { l } 1 , + \infty [$ e t l a fonction logarithme est dérivable sur $\mathrm { l } 1 , + \infty [$ D 'après l a proposition I 6 . 4 , pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ , o n a 

$$
\psi^ {\prime} (x) = \phi^ {\prime} (x) \ln^ {\prime} (\phi (x)) = - \frac {2}{x ^ {3}} \frac {1}{1 + \frac {1}{x ^ {2}}} = - \frac {2}{x (x ^ {2} + 1)}.
$$

Comme $\psi$ est dérivable sur $\mathbb { R } ^ { * }$ et que la fonction exponentielle est dérivable sur IR, l'application $f$ est dérivable sur $\mathbb { R } ^ { * }$ et pour tout $x \in \mathbb { R } ^ { * }$ on a 

$$
\begin{array}{r l} & f ^ {\prime} (x) = \left(x \psi (x)\right) ^ {\prime} \exp^ {\prime} \left(x \psi (x)\right) = \left(\psi (x) + x \psi^ {\prime} (x)\right) \exp \left(x \psi (x)\right) \\ & \qquad = \left(x \ln \left(1 + 1 / x ^ {2}\right) - \frac {2}{x ^ {2} + 1}\right) \left(1 + 1 / x ^ {2}\right) ^ {x}. \end{array}
$$

EXERCICE 4 Déterminer sur quel ensemble les fonctions suivantes sont dérivables puis calculer leur dérivée. 

$$
\begin{array}{l l} 1 - f _ {1}: x \mapsto \ln (\sqrt {x + 1}) & 2 - f _ {2}: x \mapsto \mathrm{e} ^ {\sqrt {x ^ {2} + 1}} \\ 4 - f _ {4}: x \mapsto \arctan \left(\frac {\sqrt {1 - x ^ {2}}}{x}\right) & 5 - f _ {5}: x \mapsto \cos (x) ^ {\frac {1}{x}} \end{array} \quad 3 - f _ {3}: x \mapsto x 2 ^ {x}
$$

```txt
PROPOSITION 16.5 Soit f une application dérivable sur R.
✗ Si f est paire alors f' est impaire.
✗ Si f est impaire alors f' est paire.
✗ Si f est périodique alors f' est périodique. 
```

<sup>Démonstration</sup> !:'. <sup>L'application</sup> $g : x \in \mathbb { R } \mapsto f ( - x )$ est dérivable sur de dérivée en $x \in \mathbb { R }$ 

$$
g ^ {\prime} (x) = - f ^ {\prime} (- x).
$$

Supposons que $f$ soit paire ; pour tout $x \in \mathbb { R }$ on a $f ( x ) = f ( - x ) = g ( x )$ et les fonctions $f$ et g sont donc égales. Ceci implique qu'elles ont même dérivée sur $\mathbb { R } ,$ autrement dit, pour tout $x \in \mathbb { R }$ on a $f ^ { \prime } ( x ) = g ^ { \prime } ( x )$ . On peut donc conclure que si $f$ est paire alors $f ^ { \prime } ( x ) = - f ^ { \prime } ( - x )$ . On a ainsi établi que la dérivée d 'une application paire et dérivable est une application impaire. On peut montrer, par un raisonnement analogue, que la dérivée d'une application impaire et dérivable est une application paire. 

La preuve de la troisième propriété de la proposition fait l'objet de l'exercice suivant. □ 

EXERCICE 5 Soit f une application définie sur IR et périodique. Montrer que si $f$ est dérivable sur IR alors sa dérivée est une application périodique. 

## Coment étudier la dérivabilité d'une fonction ?

Considérons l'application $f$ définie pour $x \in \mathbb { R } ^ { * }$ par $f ( x ) = \sin ( x ) / x$ et par $f ( 0 ) = 1$ . Cette application est continue sur R Déterminons son ensemble d<sup>e</sup> dérivabilité. 

Commençons, en utilisant les propriétés algébriques des fonctions dérivables, par déterminer sur quels intervalles ouverts l'application $f$ est dérivable. Elle est dérivable sur l'intervalle ouvert $] - \infty , 0 [$ car elle est définie comme le quotient des fonctions $x \mapsto \sin ( x )$ et $x \mapsto x$ qui sont dérivables sur $] - \infty , 0 [$ [ , la fonction au dénominateur ne s'annulant pas sur $] - \infty , 0 [$ (voir la proposition 16 . 3) . Pour la même raison , elle est dérivable sur $\mathrm { l } 0 , + \infty [ $ 

12: <sup>Intéressons-nous</sup> <sup>à</sup> <sup>la</sup> <sup>dérivabilité</sup> <sup>en</sup> <sup>O.</sup> <sup>L'application</sup> f <sup>ayant</sup> <sup>été</sup> <sup>définie</sup> <sup>en</sup> <sup>0</sup> par prolongement par continuité, il convient pour étudier sa dérivabilité en 0 de revenir à la définition 16. 1 . On a 

$$
\Delta_ {0} (h) = \frac {f (h) - f (0)}{h} = \frac {\sin (h) - h}{h ^ {2}}.
$$

L'étude des fonctions $x \mapsto x - \sin ( x )$ et $\begin{array} { r } { x \mapsto x - \sin ( x ) - \frac { 1 } { 6 } x ^ { 3 } } \end{array}$ permet d 'établir que pour tout $x \in \mathbb { R } ^ { + }$ , on a 

$$
0 \leqslant x - \sin (x) \leqslant \frac {1}{6} x ^ {3}.
$$

On en déduit que pour tout $h \in \mathbb { R } _ { + } ^ { * }$ , on $a \mathrm { ~ - ~ } \frac { 1 } { 6 } h \leqslant \Delta _ { 0 } ( h ) \leqslant 0$ . Le théorème d'encadrement indique que la limite à droite en 0 de $\Delta _ { 0 } ( h )$ vaut O. Comme $\Delta _ { 0 } ( - h ) = - \Delta _ { 0 } ( h )$ pour tout $h \in \mathbb { R } _ { + } ^ { * }$ , on en déduit aussi $\mathsf { q u e } ^ { ( 5 ) }$ la limite à gauche en 0 de $\Delta _ { 0 } ( h )$ vaut O. Finalement , l'application f est dérivable en 0 de nombre dérivé $f ^ { \prime } ( 0 ) = 0$ . Elle admet donc pour ensemble de dérivabilité lR. 

Ce n'est pas parce que l'on peut formellement calculer la dérivée en un point que la fonction considérée est dérivable en ce point. La détermination de l'ensemble de dérivabilité d'une fonction doit être efectuée préalablement à tout calcul en se basant sur les ensembles de dérivabilité des fonctions usuelles et sur les propriétés algébriques de la dérivée. Pour s'en convaincre il sufit de considérer les exemples suivants. 

## Exemples Exemples

1 . L'application f définie sur $\scriptstyle \mathbf { \ l } , + \infty [$ par $f ( x ) = \ln \Big ( \sqrt { \frac { x ^ { 2 } + 1 } { x ^ { 2 } - 1 } } \Big )$ est dérivable sur $\mathrm { { l } 1 , + \infty [ . \ C  ' }$ est e n efet l a composée d e l'application 

$$
g: x \in ] 1, + \infty [ \longmapsto \frac {x ^ {2} + 1}{x ^ {2} - 1} \in ] 0, + \infty [
$$

qui est dérivable sur $] 1 , + \infty [ \dot { \mathrm { \ a } }$ valeurs dans $\mathrm { \Delta } ] 0 , + \infty [$ avec d'une part la fonction racine carrée, qui est dérivable sur $] 0 , + \infty [ { \dot { \mathrm { \ a } } }$ valeurs dans $\mathrm { l } 0 , + \infty [$ , et d'autre part avec la fonction logarithme qui est dérivable sur $\mathrm { \Delta } ] 0 , + \infty [$ . Pour $x \in ] 1 , + \infty [$ • on a 

$$
f (x) = \frac {1}{2} \ln (x ^ {2} + 1) - \frac {1}{2} \ln (x ^ {2} - 1) \quad \mathrm {d^ {\prime} o\dot {u}} \quad f ^ {\prime} (x) = - \frac {2 x}{x ^ {4} - 1}.
$$

On remarquera que l'expression donnant $f ^ { \prime } ( x )$ est définie pour $x \in \mathbb { R } \backslash \{ - 1 , 1 \}$ mais l 'ensemble d e dérivabilité n 'est pas $\mathbb { R } \setminus \{ - 1 , 1 \}$ , voir l a mise en garde ci-dessus . 

2. L'application $f : x \in [ - 1 , 0 [ \cup ] 0 , 1 ] \mapsto$ arctan $\scriptstyle \left( { \frac { 1 } { x } } { \sqrt { 1 - x ^ { 2 } } } \right)$ n 'est pas prolongeable par continuité en 0 car $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 ^ { + } } f ( x ) = \frac { \pi } { 2 } } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 ^ { - } } f ( x ) = - \frac { \pi } { 2 } } \end{array}$ . En vertu de la proposition 1 6 . 2 , ou plus exactement de sa contraposée, l'application f ne peut pas être dérivable en O. On a établi à l'exercice 4 que $f$ est dérivable sur $] - 1 , 0 [ \cup ] 0 , 1 [$ et que pour $x \in ] - 1 , 0 [ \cup ] 0 , 1 [ ,$ , on a 

$$
f ^ {\prime} (x) = - \frac {1}{\sqrt {1 - x ^ {2}}}.
$$

La quantité $- { \frac { 1 } { \sqrt { 1 - x ^ { 2 } } } }$ est bien définie en 0 et vaut - 1 mais $f \ \mathrm { n } ^ { \prime } \mathrm { e s t }$ pas dérivable en 0 donc - 1 ne peut pas être la valeur de $f ^ { \prime } ( 0 )$ qui n 'existe pas . Avant de se lancer dans le calcul de la dérivée d'une application, il faut donc déterminer avec soin quel est son ensemble de dérivabilité. 

On $\mathbf { n } ^ { \prime } \mathbf { a }$ pas nécessairement $f ^ { \prime } ( x _ { 0 } ) \ = \ \operatorname* { l i m } _ { x \to x _ { 0 } } f ^ { \prime } ( x )$ et on ne peut pas <sub>conclure</sub> <sub>à</sub> <sub>la</sub> <sub>non</sub> <sub>dérivabilité</sub> <sub>d'une</sub> <sub>application</sub> <sub>de</sub> <sub>cette</sub> <sub>manière</sub> <6l . <sub>Pour</sub> $\mathbf { s } ^ { \prime } \mathrm { e n }$ convaincre il sufit de considérer l 'exemple suivant. 

Exemple L'application $f : x \in \mathbb { R } \mapsto { \left\{ \begin{array} { l l } { \lambda \sin ( 1 / x ) } & { { \mathrm { ~ s i ~ } } x \neq 0 } \\ { 0 } & { { \mathrm { ~ s i ~ } } x = 0 } \end{array} \right. }$ est dérivable sur $\mathbb { R } ^ { \ast }$ de dérivée $f ^ { \prime } : x \in \mathbb { R } ^ { * } \mapsto 2 x \sin ( 1 / x ) - \cos ( 1 / x )$ ) . D ' autre part , f est $f$ dérivable en 0 de dérivée 0 puisque 

$$
\lim _ {x \rightarrow 0} \frac {f (x) - f (0)}{x} = \lim _ {x \rightarrow 0} x \sin (1 / x) = 0.
$$

Par contre $f ^ { \prime }$ n'a pas de limite en 0 car la fonction cosinus $\mathbf { n } ^ { \prime } \mathbf { a }$ pas de limite en l'infini. On a donc une fonction dérivable en 0 pour laquelle la limite en O de $f ^ { \prime } ( x )$ n'existe pas . 

Remarque On peut toutefois démontrer le résultat suivant (voir la proposition 1 6 . 9 , page 770) : si $f$ est continue en $x _ { 0 }$ , dérivable au voisinage de x0 et si $f ^ { \prime }$ admet pour limite le réel $\ell$ en $x _ { 0 }$ alors $f$ est dérivable en $x _ { 0 }$ et $f ^ { \prime } ( x _ { 0 } ) = \ell .$ 

## Diférentielle

La définition de la dérivée donnée à la définition 1 6 . 1 , page 747, ne permet pas de généraliser de manière naturelle la notion de dérivée aux fonctions de plusieurs variables . Cette généralisation passe par la notion de diférentielle nous allons étudier dans le cas des fonctions d'une variable réelle. Le chap. 10 du Cours de deuxième année est consacré à l'étude de la diférentielle. 

DÉFINITION 16.3 Soient I un intervalle ouvert de IR et f une application de I dans IR. On dit que f est diférentiable en $x _ { 0 } \in I \ s ^ { \prime } i l$ existe une applica tion f définie dans un voisinage V de 0 et un réel a tel que 

$$
\forall h \in V \quad f (x _ {0} + h) - f (x _ {0}) = \alpha h + h \epsilon (h) \quad a v e c \lim _ {h \to 0} \epsilon (h) = 0.
$$

L 'application linéaire $\mathrm { d } f _ { x _ { 0 } } \in \mathcal { L } ( \mathbb { R } , \mathbb { R } )$ définie par 

$$
\mathrm{d} f _ {x _ {0}}: h \in \mathbb {R} \longmapsto \alpha h
$$

est appelée diférentielle de $f$ en $\scriptstyle x _ { 0 }$ . 

Exemple Considérons l'application $f : x \in \mathbb { R } \mapsto x ^ { 2 }$ . Pour $x _ { 0 } \in \mathbb { R }$ et $h \in \mathbb { R }$ on a 

$$
f (x _ {0} + h) - f (x _ {0}) = (x _ {0} + h) ^ {2} - x _ {0} ^ {2} = 2 x _ {0} h + h ^ {2} = 2 x _ {0} h + h \epsilon (h)
$$

où $\epsilon : h \in \mathbb { R } \mapsto h$ admet pour limite 0 en O. On en déduit que l'application f admet pour diférentielle en $x _ { 0 } \in \mathbb { R }$ l'application 

$$
\mathrm{d} f _ {x _ {0}}: h \in \mathbb {R} \longmapsto 2 x _ {0} h
$$

Le lien entre la dérivée de f en $x _ { 0 }$ et la diférentielle de f en $x _ { 0 }$ est donné par la proposition suivante. 

PROPOSITION 16.6 Soient I un intervalle ouvert de JR, x0 un élément de I et f une fonction application de I dans R f est diférentiable en xo si et seulement si f est dérivable en xo . De plus, la diférentielle de f en xo est 

$$
\mathrm{d} f _ {x _ {0}}: h \in \mathbb {R} \longmapsto f ^ {\prime} (x _ {0}) h.
$$

Démonstration $\trianglerighteq$ Supposons que f soit diférentiable en $\scriptstyle x _ { 0 }$ . Il existe dans ce cas une application E définie dans un voisinage V de 0 et un réel a tels que 

$$
\forall h \in V \quad f (x _ {0} + h) - f (x _ {0}) = \alpha h + h \epsilon (h) \quad \text { avec } \lim _ {h \to 0} \epsilon (h) = 0.
$$

On en déduit que pour tout $h \in V \setminus \{ 0 \}$ on a 

$$
\Delta_ {x _ {0}} (h) = \frac {f (x _ {0} + h) - f (x _ {0})}{h} = \alpha + \epsilon (h)
$$

et par conséquent que lim $_ { \lfloor h \longrightarrow 0 } \Delta _ { x _ { 0 } } ( h ) = \alpha$ . D 'après la définition 1 6 . 1 cela implique que $f$ est dérivable en $\scriptstyle x _ { 0 }$ , de dérivée en $\scriptstyle x _ { 0 }$ le réel a. 

� Supposons que f soit dérivable en xo de dérivée $f ^ { \prime } ( x _ { 0 } )$ . On a alors 

$$
\lim _ {h \to 0} \frac {f (x _ {0} + h) - f (x _ {0})}{h} = f ^ {\prime} (x _ {0})
$$

autrement dit 

$$
\lim _ {h \rightarrow 0} \frac {f (x _ {0} + h) - f (x _ {0}) - h f ^ {\prime} (x _ {0})}{h} = 0.
$$

Considérons la fonction E définie par $\epsilon ( 0 ) = 0$ et pour tout $h \in \mathbb { R } ^ { * }$ vérifiant $h + x _ { 0 } \in I$ par 

$$
\epsilon (h) = \frac {f (x _ {0} + h) - f (x _ {0}) - h f ^ {\prime} (x _ {0})}{h}.
$$

Pour tout réel h dans un voisinage de 0, on a donc 

$$
f (x _ {0} + h) - f (x _ {0}) = f ^ {\prime} (x _ {0}) h + h \epsilon (h) \quad \text { avec } \lim _ {h \to 0} \epsilon (h) = 0.
$$

<sup>D</sup> 'après la définition 16.3, cela signifie que f est diférentiable en $\scriptstyle x _ { 0 }$ de difé- rentielle en $\scriptstyle x _ { 0 }$ l'application $\mathrm { d } f _ { x _ { 0 } } : h \in \mathbb { R } \mapsto f ^ { \prime } ( x _ { 0 } ) h$ □ 

DÉFINITION 16 .4 Soient I un intervalle ouvert de lR et f une applicatio<sub>n</sub> de I dans lR admettant une diférentielle $\mathrm { d } f _ { x _ { 0 } }$ en tout $x _ { 0 } \in I .$ . On appel<sub>le</sub> diférentielle de $f ,$ et on note $\mathrm { d } f .$ , l 'application de I dans $\mathcal { L } ( \mathbb { R } , \mathbb { R } )$ définie p<sub>ar</sub> 

$$
\mathrm{d} f: x _ {0} \in I \longmapsto \mathrm{d} f _ {x _ {0}} \in \mathcal {L} (\mathbb {R}, \mathbb {R}).
$$

## Exemples

1 . Considérons l'application identité $f : x \in \mathbb { R } \mapsto x .$ Pour tout $x _ { 0 } \in \mathbb { R } ,$ , on a $f ^ { \prime } ( x _ { 0 } ) = 1$ et la diférentielle de $f$ est donc 

$$
\mathrm{d} f: x _ {0} \in \mathbb {R} \longmapsto \mathrm{d} f _ {x _ {0}} \in \mathcal {L} (\mathbb {R}, \mathbb {R}) \quad \text {   où   } \quad \mathrm{d} f _ {x _ {0}}: h \in \mathbb {R} \longmapsto h \in \mathbb {R}.
$$

On a coutume de noter dx l'application dx : $h \in \mathbb { R } \mapsto h \in \mathbb { R } .$ 

2 . Considérons l'application $g : x \in \mathbb { R } \mapsto x ^ { 2 }$ . La diférentielle de g est 

$$
\mathrm{d} g: x _ {0} \in \mathbb {R} \longmapsto \mathrm{d} g _ {x _ {0}} \in \mathcal {L} (\mathbb {R}, \mathbb {R}) \quad \text { o   u } \quad \mathrm{d} g _ {x _ {0}}: h \in \mathbb {R} \longmapsto 2 x _ {0} h \in \mathbb {R}.
$$

Autrement dit , on a 

$$
\mathrm{d} g _ {x _ {0}} (h) = 2 x _ {0} h = 2 x _ {0} \mathrm{d} x (h),
$$

ce que l'on écrit $\begin{array} { r } { \mathrm { d } g _ { x _ { 0 } } \ = \ 2 x _ { 0 } \mathrm { d } x } \end{array}$ . Il arrive fréquemment que l'on $\mathrm { n o t e } ^ { ( 7 ) }$ $\mathrm { d } g = 2 x$ dx la diférentielle de $g .$ 

## 16.1.5 Dérivées successives

L EIBNIZ, Gottfried ( 1 646, Leipzig - 1716, Hanovre) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/7b847e8eaef3a075da27c1394023423cdb8ff0ebfefac4e852533e4b14201569.jpg)


Leibniz fut non seulement philosophe et mathématicien, mais aussi linguiste, juriste, historien, géographe, diplomate et théologien. Il fut l'inventeur en 1686, en même temps que Newton, du calcul diférentiel et intégral. Leibniz a précisé le concept de fonction (le terme est de lui : en latin functio accomplissement exécution) et de fonction dérivée, à travers celui de diférentielle que Newton appela fluxion. Les dernières années de la vie de Leibniz furent marquées par la retentissante controverse avec Newton sur l'antériorité de l'invention du calcul diférentiel. 

Soit $f$ une fonction réelle définie sur un intervalle ouvert I et dérivable sur I. Si la dérivée de $f$ est à son tour dérivable, on note $f ^ { \prime \prime }$ ou $f ^ { ( 2 ) }$ la dérivée de $f ^ { \prime }$ qui est appelée dérivée seconde de $f .$ On peut ainsi de proche en proche définir pour $n \in \mathbb { N } ^ { * }$ la dérivée n-ième (ou d'ordre $^ { n ) }$ de $f$ que l'on note $f ^ { ( n ) }$ l . convention $f ^ { ( 0 ) } = f$ et $f ^ { ( 1 ) } = f ^ { \prime }$ . On dit que $f$ est indéfiniment dérivable sur $J \subset I$ si pour tout $n \in \mathbb { N } ^ { * }$ la dérivée n-ième de f est définie sur $J .$ 

## Remarques

1 . Il se peut que les ensembles de définition de $f , f ^ { \prime } , f ^ { ( 2 ) }$ , etc soient distincts. C 'est le cas par exemple pour $x \mapsto x ^ { 3 / 2 }$ qui est dérivable sur $\mathbb { R } ^ { + }$ mais dont la dérivée x $\mapsto \ { \frac { 3 } { 2 } } { \sqrt { x } }$ n'est dérivable que sur $\mathbb { R } _ { + } ^ { * }$ 

2 . L'existence de $f ^ { ( n ) } ( x _ { 0 } )$ suppose que $f ^ { ( n - 1 ) }$ soit définie sur un voisinage de xo et pas uniquement en x0 . 

## Exemples

1. On vérifie par un raisonnement par récurrence que la dérivée n-ième de la fonction cosinus est l'application $x \in \mathbb { R } \mapsto \cos ( x + n { \frac { \pi } { 2 } } )$ . De même, on vérifie que la dérivée n-ième de la fonction sinus est $x \in \mathbb { R } \mapsto { \mathsf { \bar { s i n } } } ( x + n { \frac { \pi } { 2 } } )$ 1 

2. O n vérifie par un raisonnement par récurrence que pour tout $( n , p ) \in \mathbb { N } ^ { 2 }$ la dérivée n-ième de l'application $\boldsymbol { x } \in \mathbb { R } \mapsto \boldsymbol { x } ^ { p }$ est 

$$
x \in \mathbb {R} \longmapsto (x ^ {p}) ^ {(n)} = \left\{ \begin{array}{l l} 0 & \text {si} p <   n \\ n! & \text {si} p = n \\ p \cdot \cdot \cdot (p - n + 1) x ^ {p - n} = \frac {p !}{(n - p) !} x ^ {p - n} & \text {si} p > n \end{array} \right.
$$

PROPOSITION 16.7 Soient f et g deux applications définies sur un intervalle ouvert I, $x_0 \in I$ et $n \in \mathbb{N}^*$ . Si f et g admettent des dérivées jusqu'à l'ordre n en $x_0$ (resp. sur I) alors $\times f + g$ est dérivable jusqu'à l'ordre n en $x_0$ (resp. sur I) et $(f + g)^{(n)}(x_0) = f^{(n)}(x_0) + g^{(n)}(x_0)$ ; $\times$ pour tout $\lambda \in \mathbb{R}$ , $\lambda \cdot f$ est dérivable jusqu'à l'ordre n en $x_0$ (resp. sur I) et $(\lambda \cdot f)^{(n)}(x_0) = \lambda f^{(n)}(x_0)$ ; $\times f \times g$ est dérivable jusqu'à l'ordre n en $x_0$ (resp. sur I) et $\forall k \in \{1, \ldots, n\}$ , $(f \times g)^{(k)}(x_0) = \sum_{i=0}^{k} \binom{k}{i} f^{(i)}(x_0) g^{(k-i)}(x_0) \quad (\text{formule de Leibniz})$ ; $\times$ si de plus $g(x_0) \neq 0$ (resp. g ne s'annule pas sur I), $f/g$ est dérivable $^{(s)}$ jusqu'à l'ordre n en $x_0$ (resp. sur I). 

Démonstration Ces propriétés se démontrent par récurrence à partir des relations pour la dérivée première données à la proposition 16.3. Démontrons la formule de Leibniz. Soient $f$ et g deux applications admettant des dérivées j usqu 'à l'ordre n sur I et soit $x _ { 0 } \in I$ Pour $n = 1$ , la formule de Leibniz s 'écri 

$$
(f \times g) ^ {\prime} (x _ {0}) = \binom{1}{0} f (x _ {0})   g ^ {\prime} (x _ {0}) + \binom{1}{1} f ^ {\prime} (x _ {0})   g (x _ {0}) = f (x _ {0})   g ^ {\prime} (x _ {0}) + f ^ {\prime} (x _ {0})   g ^ {\prime} (x _ {0}).
$$

Elle a été établie à l a proposition 1 6 . 3 . Supposons l a formule d e Leibniz vr<sub>aie</sub> pour un entier k donné où $k \in \left\{ 1 , \ldots , n - 1 \right\}$ , i.e. supposons que 

$$
(f \times g) ^ {(k)} (x _ {0}) = \sum_ {i = 0} ^ {k} {\binom {k} {i}} f ^ {(i)} (x _ {0}) g ^ {(k - i)} (x _ {0})
$$

et montrons que la formule de Leibniz est vraie pour l'entier $k { + 1 } ,$ , i.e. montrons que 

$$
(f \times g) ^ {(k + 1)} (x _ {0}) = \sum_ {i = 0} ^ {k + 1} \binom {k + 1} {i} f ^ {(i)} (x _ {0}) g ^ {(k + 1 - i)} (x _ {0}).
$$

La dérivée $( k + 1 ) ^ { \mathsf { e } }$ de $f \times g$ étant la dérivée de la dérivée $k ^ { \mathfrak { e } }$ de $f \times g _ { ; }$ , on a 

$$
(f \times g) ^ {(k + 1)} (x _ {0}) = \big ((f \times g) ^ {(k)} \big) ^ {\prime} (x _ {0}) = \left(\sum_ {i = 0} ^ {k} \binom {k} {i} f ^ {(i)} (x _ {0}) g ^ {(k - i)} (x _ {0})\right) ^ {\prime}.
$$

La dérivée d 'une somme de deux fonctions étant égale à la somme des dérivées de ces deux fonctions, voir la proposition 16.3, on en déduit que 

$$
(f \times g) ^ {(k + 1)} (x _ {0}) = \sum_ {i = 0} ^ {k} \binom {k} {i} \left(f ^ {(i)} (x _ {0}) g ^ {(k - i)} (x _ {0})\right) ^ {\prime}.
$$

En utilisant la relation exprimant la dérivée du produit de deux fonctions $( { \mathrm { c } } { \mathrm { e s t - } }$ à-dire la formule de Leibniz pour $k = 1$ , voir la proposition 16.3) , on obtient 

$$
\left(f ^ {(i)} \left(x _ {0}\right) g ^ {(k - i)} \left(x _ {0}\right)\right) ^ {\prime} = f ^ {(i + 1)} \left(x _ {0}\right) g ^ {(k - i)} \left(x _ {0}\right) + f ^ {(i)} \left(x _ {0}\right) g ^ {(k + 1 - i)} \left(x _ {0}\right).
$$

O n en déduit que 

$$
(f \times g) ^ {(k + 1)} (x _ {0}) = \sum_ {i = 0} ^ {k} \binom {k} {i} f ^ {(i + 1)} (x _ {0})   g ^ {(k - i)} (x _ {0}) + \sum_ {i = 0} ^ {k} \binom {k} {i} f ^ {(i)} (x _ {0})   g ^ {(k + 1 - i)} (x _ {0}).
$$

Or, 

$$
\sum_ {i = 0} ^ {k} \binom {k} {i} f ^ {(i + 1)} (x _ {0}) g ^ {(k - i)} (x _ {0}) = \sum_ {j = 1} ^ {k + 1} \binom {k} {j - 1} f ^ {(j)} (x _ {0}) g ^ {(k + 1 - j)} (x _ {0}),
$$

d'où 

$$
\begin{array}{l} (f \times g) ^ {(k + 1)} (x _ {0}) = \sum_ {i = 1} ^ {k} \left(\binom {k} {i - 1} + \binom {k} {i}\right) f ^ {(i)} (x _ {0}) g ^ {(k + 1 - i)} (x _ {0}) \\ \qquad + \binom {k} {0} f ^ {(0)} (x _ {0}) g ^ {(k + 1)} (x _ {0}) + \binom {k} {k} f ^ {(k + 1)} (x _ {0}) g ^ {(0)} (x _ {0}) \end{array}
$$

On a 

$$
\begin{array}{r l} \binom {k} {i - 1} + \binom {k} {i} & = \frac {k !}{(i - 1) ! (k + 1 - i) !} + \frac {k !}{i ! (k - i) !} = \frac {k !   i + k !   (k + 1 - i)}{i ! (k + 1 - i) !} \\ & = \frac {(k + 1) !}{i ! (k + 1 - i) !} = \binom {k + 1} {i} \end{array}
$$

et ${ \binom { k } { 0 } } = 1 = { \binom { k + 1 } { 0 } } , { \binom { k } { k } } = { \binom { k + 1 } { k + 1 } } = 1$ . On en dedmt donc que 

$$
(f \times g) ^ {(k + 1)} (x _ {0}) = \sum_ {i = 0} ^ {k + 1} \binom {k + 1} {i} f ^ {(i)} (x _ {0}) g ^ {(k + 1 - i)} (x _ {0}).
$$

La formule de Leibniz est donc vraie pour l'entier $k + 1$ ce qui prouve l'hérédité de la relation et achève la raisonnement par récurrence. □ 

Remarque Le produit de fonctions étant commutatif, il peut être selon les cas plus j udicieux de considérer le produit $g \times f$ plutôt que le produi $f \times g$ pour utiliser la formule de Leibniz. 

Exemple Calculons la dérivée n-ième de l'application $\phi : x \in \mathbb { R } \mapsto x ^ { 3 } \mathrm { e } ^ { 3 x }$ en ayant recours à la formule de Leibniz. Soient f et g les fonctions définies sur R par 

$$
f (x) = x ^ {3} \quad \mathrm{et} \quad g (x) = \mathrm{e} ^ {3 x}
$$

de sorte que $\phi = f \times g .$ . Pour tout $x \in \mathbb { R }$ , on a 

$$
f ^ {\prime} (x) = 3 x ^ {2}, \quad f ^ {\prime \prime} (x) = 6 x, \quad f ^ {(3)} (x) = 6 \quad \text {et} \quad f ^ {(i)} (x) = 0 \quad \forall i \in \mathbb {N}, i \geqslant 4.
$$

Un raisonnement par récurrence permet d'établir que pour tous $i \in \mathbb N$ et $x \in \mathbb { R }$ 

$$
g ^ {(i)} (x) = 3 ^ {i} \mathrm{e} ^ {3 x}.
$$

Par ailleurs, on vérifie aisément que pour tout $x \in \mathbb { R }$ 

$$
\phi^ {\prime} (x) = (3 x ^ {3} + 3 x ^ {2}) \mathrm{e} ^ {3 x}, \quad \phi^ {\prime \prime} (x) = (9 x ^ {3} + 1 8 x ^ {2} + 6 x) \mathrm{e} ^ {3 x}
$$

Pour $n \in \mathbb { N }$ avec $n \geqslant 3$ , la formule de Leibniz indique que 

$$
\phi^ {(n)} (x) = \sum_ {i = 0} ^ {n} {\binom {n} {i}} f ^ {(i)} (x) g ^ {(n - i)} (x) = \sum_ {i = 0} ^ {3} {\binom {n} {i}} f ^ {(i)} (x) g ^ {(n - i)} (x)
$$

car $f ^ { ( i ) } ( x ) = 0$ pour $i \geqslant 4$ . On en déduit que 

$$
\begin{array}{r l} & {\phi^ {(n)} (x) = f (x) g ^ {(n)} (x) + n f ^ {\prime} (x) g ^ {(n - 1)} (x) + \frac {1}{2} n (n - 1) f ^ {\prime \prime} (x) g ^ {(n - 2)} (x)} \\ & {\qquad + \frac {1}{6} n (n - 1) (n - 2) f ^ {(3)} (x) g ^ {(n - 3)} (x)} \\ & {\qquad = \mathrm{e} ^ {3 x} \Big (x ^ {3} 3 ^ {n} + 3 ^ {n} n x ^ {2} + 3 ^ {n - 1} n (n - 1) x + n (n - 1) (n - 2) 3 ^ {n - 3} \Big).} \end{array}
$$

EXERCICE 6 En utilisant la formule de Leibniz, montrer que la dérivée n-ième de l'application $f : x \in \mathbb { R } \mapsto x ^ { n } ( 1 + 2 x ) ^ { n }$ est 

$$
f ^ {(n)}: x \in \mathbb {R} \longmapsto \sum_ {k = 0} ^ {n} 2 ^ {k} n! \binom {n} {k} ^ {2} x ^ {k} (1 + 2 x) ^ {n - k}.
$$

Remarque La formule donnant l'expression de la dérivée $k ^ { \mathbf { e } }$ du quotient $f / g$ à l'aide des dérivées successives de $f$ et de g ne $\mathbf { s } ^ { \prime }$ <sup>exprime</sup> <sup>pas</sup> <sup>simple</sup>ment<sup>.</sup> O pourra toutefois remarquer que la formule de Leibniz indique que 

$$
\left(\frac {f}{g}\right) ^ {(k)} (x _ {0}) = \sum_ {i = 0} ^ {k} \binom {k} {i} f ^ {(k - i)} (x _ {0}) \left(\frac {1}{g}\right) ^ {(i)} (x _ {0}).
$$

Bien entendu, il n'y a pas égalité entre $\begin{array} { r } { \left( \frac { 1 } { g } \right) ^ { ( i ) } } \end{array}$ et $\frac { 1 } { \phi ^ { i ) } }$ . Par exemple, 

$$
\left(\frac {1}{g}\right) ^ {(2)} = \frac {2 (g ^ {\prime}) ^ {2} - g g ^ {(2)}}{g ^ {3}} \quad \text {et} \quad \left(\frac {1}{g}\right) ^ {(3)} = \frac {- 6 (g ^ {\prime}) ^ {3} + 6 g g ^ {\prime} g ^ {(2)} - g ^ {(3)} g ^ {2}}{g ^ {4}}.
$$

On sera attentif aux diférents exposants dans ces formules et on ne confondra pas puissance et ordre de dérivation. 

DÉFINITION 16.5 Soit f une application définie sur un intervalle ouvert I.
✗ Pour $n \in N^{*}$ , on dit que f est de classe $C^{n}$ sur I si f est dérivable jusqu'à l'ordre n sur I et si $f^{(n)}$ est continue sur I. On note $\mathcal{C}^{n}(I)$ l'ensemble des applications de classe $C^{n}$ sur I.
✗ On dit que f est de classe $C^{\infty}$ sur l'intervalle I si f est indéfiniment dérivable sur I. On note $\mathcal{C}^{\infty}(I)$ l'ensemble des applications de classe $C^{\infty}$ sur I. 

## Exemples

1 . Les fonctions sinus, cosinus, sinus hyperbolique, cosinus hyperbolique, exponentielle sont de classe ${ \mathcal { C } } ^ { \infty }$ sur R La fonction logarithme est de classe $\mathcal { C } ^ { \infty }$ sur $\mathbb { R } _ { + } ^ { * }$ 

2 . Considérons l'application $f : x \in \mathbb { R } \mapsto { \left\{ \begin{array} { l l } { \lambda \sin ( 1 / x ) } & { { \mathrm { ~ s i ~ } } x \neq 0 } \\ { 0 } & { { \mathrm { ~ s i ~ } } x = 0 } \end{array} \right. }$ 

Elle est dérivable sur $\mathbb { R } ^ { * }$ en tant que produit des deux applications $\boldsymbol { x } \in \mathbb { R } ^ { * } \mapsto \boldsymbol { x } ^ { 3 }$ et $x \in \mathbb { R } ^ { * } \mapsto \sin ( 1 / x )$ qui sont dérivables sur $\mathbb { R } ^ { \ast }$ . Elle admet pour dérivée en $x \in \mathbb { R } ^ { * } \ f ^ { \prime } ( x ) = 3 x ^ { 2 } \sin ( 1 / x ) - x \cos ( 1 / x )$ . D 'autre part ( 9 ) 

$$
\lim _ {x \rightarrow 0} \frac {f (x) - f (0)}{x} = \lim _ {x \rightarrow 0} x ^ {2} \sin (1 / x) = 0,
$$

ce qui indique que $f$ est dérivable en 0 avec $f ^ { \prime } ( 0 ) = 0 .$ . On a donc 

$$
f ^ {\prime}: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 3 x ^ {2} \sin (1 / x) - x \cos (1 / x) & \text { si } x \neq 0 \\ 0 & \text { si } x = 0 \end{array} \right..
$$

L'application $f ^ { \prime }$ est continue sur $\mathbb { R } ^ { \ast }$ ; de plus, comme $0 \leqslant | f ^ { \prime } ( x ) | \leqslant 3 x ^ { 2 } + | x | ,$ le théorème d'encadrement indique que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ^ { \prime } ( x ) = 0 } \end{array}$ et par conséquent que $f ^ { \prime }$ est continue en O. L'application $f ^ { \prime }$ est donc continue sur lR ce qui se traduit en disant que $f$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur R L'application $f ^ { \prime }$ est elle-même dérivable sur $\mathbb { R } ^ { \ast }$ et pour $x \in \mathbb { R } ^ { * }$ on a 

$$
f ^ {\prime \prime} (x) = (6 x - 1 / x) \sin (1 / x) - 4 \cos (1 / x).
$$

On établit sans dificulté que $f ^ { \prime \prime }$ est continue sur $\mathbb { R } ^ { * }$ . Par contre le taux d'accroissement entre 0 et h pour $f ^ { \prime }$ qui vaut 

$$
\frac {f ^ {\prime} (h) - f ^ {\prime} (0)}{h} = 3 h \sin (1 / h) - \cos (1 / h)
$$

n'a pas de limite quand h tend vers O. L'application f n'est donc pas deux fois dérivable en 0 et par conséquent f n'est pas de classe $\mathcal { C } ^ { 2 }$ sur R Toutefois , f est de classe $\mathcal { C } ^ { 2 }$ sur chacun des intervalles ] - o , O[ et $\mathrm { \Delta } ] 0 , + \infty [$ 

## Remarques

1 . On désigne par ${ \mathcal { C } } ^ { 0 } ( I )$ l'ensemble des applications de 1 dans lR continues sur 1. Soient m et n deux entiers naturels tels que m $< n$ et 1 un intervalle ouvert. Il résulte de la définition 16.5 que $\begin{array} { r } { \mathcal { C } ^ { \infty } ( I ) \subset \mathcal { C } ^ { n } ( I ) \subset \mathcal { C } ^ { m } ( I ) \subset \mathcal { C } ^ { 0 } ( I ) } \end{array}$ 

2. Une application peut être dérivable jusqu 'à l'ordre n sur un intervalle donné sans être de classe ${ \mathcal { C } } ^ { n }$ sur cet intervalle. C 'est le cas de l'application 

$$
f: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} x ^ {2} \sin (1 / x) & \quad \text { si } x \neq 0 \\ 0 & \quad \text { si } x = 0 \end{array} \right.
$$

qui est dérivable sur JR, de dérivée l'application 

$$
f ^ {\prime}: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 2 x \sin (1 / x) - \cos (1 / x) & \text {si} x \neq 0 \\ 0 & \text {si} x = 0 \end{array} \right..
$$

L'application $f ^ { \prime }$ n'est pas continue en 0 ce qui implique que f n'est pas de classe ${ \mathcal C } ^ { 1 }$ sur R 

La proposition suivante découle de la proposition 16. 7 et de la proposition 1 3 . 1 8 , page 622 . 

PROPOSITION 16.8 Soient f et g deux applications de classe $C^{n}$ (où $n \in N$ ) sur un intervalle ouvert I.

✗ f + g est de classe $C^{n}$ sur I.

✗ Pour tout $\lambda \in R$ , $\lambda \cdot f$ de classe $C^{n}$ sur I.

✗ f × g est de classe $C^{n}$ sur I.

✗ Si g ne s'annule pas sur I alors f/g est de classe $C^{n}$ sur I. 

## 16.2 Le théorème des accroissements finis

Dans cette section, a et b désignent deux réels tels que $a < b$ 

## Le théorème de Rolle

THÉORÈME 16.1 (Théorème de Rolle $^{(10)}$ )
Soit f une application de [a,b] dans R. Si
1. f est continue sur [a,b] $^{(11)}$ ;
2. f est dérivable sur ]a,b[ ;
3. f(a) = f(b) ;
alors il existe un réel c ∈ ]a, b[ tel que f'(c) = 0. 

<sup>Démonstration</sup> !:'. L'application f est continue sur l 'intervalle fermé borné $[ a , b ]$ . D 'après le théorème 13.4 page elle est donc bornée et atteint ses bornes sur $[ a , b ]$ , i . e . 

$$
\exists c _ {1}, c _ {2} \in [ a, b ] \quad \text { tel   que } \quad f (c _ {1}) = \sup _ {x \in [ a, b ]} f (x) \quad \text { et } \quad f (c _ {2}) = \inf _ {x \in [ a, b ]} f (x).
$$

Soient $M = f ( c _ { 1 } )$ et $m = f ( c _ { 2 } )$ . Si $M = m$ alors f est constante et l 'assertion est évidente. On suppose donc que $M > m .$ Trois cas sont possibles : 

1 - le maximum de f sur $[ a , b ]$ est atteint en a (et b) et le minimum est atteint dans $| a , b |$ (on a $c _ { 2 } \in \left] a , b \right[$ et $c _ { 1 } = a \ \mathrm { o u } \ c _ { 1 } = b )$ ; 

2 - le minimum de f sur [a, b] est atteint en a (et b) et le maximum est atteint dans $| a , b |$ (on ${ \mathrm { a } } c _ { 1 } \in \left] a , b \right[$ et $c _ { 2 } = a \ \mathrm { o u } \ c _ { 2 } = b )$ ; 

3 - le minimum et le maximum de f sur $[ a , b ]$ sont tous les deux atteints dans ] a , b[ (on a $c _ { 1 } \in \left] a , b \right[$ et $c _ { 2 } \in \left] a , b \right[ )$ 

On a donc dans tous les cas $c _ { 1 } \in \left] a , b \right[$ ou $c _ { 2 } \in \left] a , b \right[$ 

Supposons dans un premier temps que l'on ait $c _ { 1 } \in \left] a , b \right[$ 

Pour tout $h \in \mathbb { R } _ { + } ^ { * }$ vérifiant $c _ { 1 } + h \in [ a , b ]$ on $\mathfrak { a } : f ( c _ { 1 } + h ) \leqslant M = f ( c _ { 1 } )$ . Par conséquent, 

$$
\forall h \in \mathbb {R} _ {+} ^ {*} \quad \frac {f (c _ {1} + h) - f (c _ {1})}{h} \leqslant 0 \quad \text { et } \quad f _ {d} ^ {\prime} (c _ {1}) = \lim _ {h \to 0 ^ {+}} \frac {f (c _ {1} + h) - f (c _ {1})}{h} \leqslant 0.
$$

Pour tout $h \in \mathbb { R } _ { - } ^ { * }$ vérifiant $c _ { 1 } + h \in [ a , b ]$ on a $f ( c _ { 1 } + h ) \leqslant M = f ( c _ { 1 } )$ . Par conséquent, 

$$
\forall h \in \mathbb {R} _ {-} ^ {*} \quad \frac {f (c _ {1} + h) - f (c _ {1})}{h} \geqslant 0 \quad \text { et } \quad f _ {g} ^ {\prime} (c _ {1}) = \lim _ {h \to 0 ^ {-}} \frac {f (c _ {1} + h) - f (c _ {1})}{h} \geqslant 0.
$$

Comme $f$ est denvable en $c _ { 1 } \in \left] a , b \right[$ on $\begin{array} { r } { \mathrm { ~ a ~ } ^ { ( 1 2 ) } ~ f ^ { \prime } ( c _ { 1 } ) = f _ { g } ^ { \prime } ( c _ { 1 } ) = f _ { d } ^ { \prime } ( c _ { 1 } ) } \end{array}$ . Compte tenu des signes de $f _ { g } ^ { \prime } ( c _ { 1 } )$ et $f _ { d } ^ { \prime } ( c _ { 1 } )$ , cela implique que $\begin{array} { r } { f ^ { \prime } ( c _ { 1 } ) = 0 } \end{array}$ 

$\underline { { \sf D } } \mathrm { ~ S i ~ } c _ { 1 } \notin \mathrm { l } a , b [$ alors on a nécessairement $c _ { 2 } \in \left| a , b \right|$ . On peut alors reprendre un raisonnement analogue à celui efectué dans le cas où $c _ { 1 } \in \vert a , b \vert .$ . On établit par ce moyen que 

$$
f _ {d} ^ {\prime} (c _ {2}) = \lim _ {h \to 0 ^ {+}} \frac {f (c _ {2} + h) - f (c _ {2})}{h} \geqslant 0
$$

et que 

$$
f _ {g} ^ {\prime} (c _ {2}) = \lim _ {h \to 0 ^ {-}} \frac {f (c _ {2} + h) - f (c _ {2})}{h} \leqslant 0.
$$

Là encore, puisque f est dérivable en $c _ { 2 } \in \left| a , b \right|$ on a $f ^ { \prime } ( c _ { 2 } ) = f _ { g } ^ { \prime } ( c _ { 2 } ) = f _ { d } ^ { \prime } ( c _ { 2 } )$ ， ce qui, compte tenu des signes de $f _ { g } ^ { \prime } ( c _ { 2 } )$ et de $f _ { d } ^ { \prime } ( c _ { 2 } )$ , implique que $f ^ { \prime } ( c _ { 2 } ) = 0$ Dans tous les cas on a donc existence d'un réel dans l 'intervalle $\textstyle | a , b |$ pour lequel $f ^ { \prime }$ s'annule. 0 

Interprétation graphique du théorème de Rolle. Au point de coordonnées $( c , f ( c ) )$ la représentation graphique de f admet une tangente horizontale, voir la figure 3 . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/4cf0501c085ebaff3fda5d123d0dea6f8a0d21130d9126ab9936e79f125b1e21.jpg)



Fig. 3 Illustration du théorème de Rolle et de la non unicité du réel c.


## Remarques

l . En général , il $\mathbf { n } ^ { \prime } \mathbf { y }$ a pas unicité du réel c annulant la dérivée. Par exemple <sub>la</sub> fonction cosinus est continue sur $\begin{array} { r } { \left[ - { \frac { \pi } { 2 } } , { \frac { 3 \pi } { 2 } } \right] } \end{array}$ , dérivable sur $] ~ - ~ { \frac { \pi } { 2 } } , { \frac { 3 \bar { \pi } } { 2 } } [$ et $\begin{array} { r } { \cos ( - \frac { \pi } { 2 } ) = \cos ( \frac { 3 \pi } { 2 } ) = 0 , } \end{array}$ , donc elle satisfait les hypothèses d u théorème de Rolle. La dérivée s'annule en 0 et en $\pi ,$ voir la figure 3. 

<sup>2 .</sup> <sup>Chacune</sup> <sup>des</sup> <sup>hypothèses</sup> <sup>du</sup> <sup>théorème</sup> <sup>de</sup> <sup>Rolle</sup> <sup>est</sup> <sup>importante.</sup> <sup>La</sup> figure 4 donne la représentation graphique de $f : x \mapsto \left| \arctan \left( { \frac { 1 } { x - 2 } } \right) \right|$ prolongée par continuité en posant $\begin{array} { r } { f ( 2 ) = \frac { \pi } { 2 } } \end{array}$ Cette application est continue sur $[ 1 , 3 ]$ et on a $\begin{array} { r } { f ( 1 ) = f ( 3 ) = \frac { \pi } { 4 } } \end{array}$ mais il n 'existe pas de réel c vérifiant $f ^ { \prime } ( c ) = 0$ L'hypothès<sub>e</sub> de <sup>dérivabilité</sup> <sup>de</sup> <sup>f</sup> <sup>sur</sup> <sup>] 1 ,</sup> <sup>3 [</sup> <sup>n 'est</sup> <sup>pas</sup> <sup>satisfaite</sup> <sup>car</sup> <sup>f</sup> <sup>n 'est</sup> <sup>pas</sup> <sup>dérivab</sup>le en . Le théorème de Rolle ne s'applique pas. Si l'on considère la même fonction sur 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/485b0916838752edd7057daab128f61d161264dbfea1ae7865fb5af35c12a39a.jpg)



Fig. 4 Représentation graphique de $f : x \mapsto \left| \arctan \left( { \textstyle { \frac { 1 } { x - 2 } } } \right) \right|$


l 'intervalle ] 2 , 3] et si l 'on pose $\begin{array} { r } { f ( 2 ) = \frac { \pi } { 4 } } \end{array}$ alors on a une fonction dérivable sur ] 2 , 3 [ pour laquelle $f ( 2 ) = f ( 3 )$ mais il n'existe pas de réel c vérifiant $f ^ { \prime } ( c ) = 0$ L 'hypothèse de continuité de f sur [2, 3] n 'est pas satisfaite car f n'est pas continue en 2. Le théorème de Rolle ne s'applique pas . 

3 . Les hypothèses du théorème de Rolle sont des conditions sufisantes pour conclure à l 'existence $\mathrm { d } ^ { \prime } \mathtt { u n }$ réel c annulant la dérivée. Ces conditions ne sont pas des conditions nécessaires . 

EXERCICE 7 Soit un polynôme de $\mathbb { R } [ X ]$ de degré N ayant n racines réelles distinctes (avec $2 \leqslant n \leqslant N )$ . Montrer que le polynôme $P ^ { \prime }$ admet au moins $n - 1$ racines réelles distinctes et qu 'entre deux racines de $P ^ { \prime }$ il Y a une racine de $P$ (on dit que les racines de $P$ séparent les racines de $P ^ { \prime } )$ 

## Le théorème des accroissements finis

THÉORÈME 16.2 (Théorème des accroissements finis)
Soit f une application de [a, b] dans R. Si
1. f est continue sur $^{(13)}$ [a, b];
2. f est dérivable sur ]a, b[;
alors il existe un réel c ∈ ]a, b[ tel que : f(b) - f(a) = f'(c) (b - a). 

Démonstration On considère l'application <I> définie sur $[ a , b ]$ par 

$$
\Phi (x) = f (x) - \frac {f (b) - f (a)}{b - a} x.
$$

L'application $\Phi$ est la somme de l'application $f$ et d'une fonction polynomiale. Elle est continue sur $[ a , b ]$ car $f$ est continue sur $[ a , b ]$ . Elle est dérivable sur $| a , b |$ car f est dérivable sur $\textstyle | a , b |$ et on a pour tout $x \in \left| a , b \right|$ 

$$
\Phi^ {\prime} (x) = f ^ {\prime} (x) - \frac {f (b) - f (a)}{b - a}.
$$

Par ailleurs, on a les égalités 

$$
\Phi (a) = f (a) - \frac {f (b) - f (a)}{b - a} a = \frac {b f (a) - a f (b)}{b - a} = f (b) - \frac {f (b) - f (a)}{b - a} b = \Phi (b).
$$

D 'après le théorème de Rolle, il existe donc un réel $c \in \left| a , b \right|$ [ tel que $\Phi ^ { \prime } ( c ) = 0$ Puisque 

$$
\Phi^ {\prime} (c) = f ^ {\prime} (c) - \frac {f (b) - f (a)}{b - a},
$$

on en déduit qu'il existe un réel $c \in \left| a , b \right|$ tel que $f ^ { \prime } ( c ) = \frac { f ( b ) - f ( a ) } { b - a } \mathrm { c } ^ { \prime } \mathrm { e s t - a - d i r e }$ tel que $f ( b ) - f ( a ) = f ^ { \prime } ( c ) ( b - a )$ . Le théorème est démontré. □ 

Interprétation graphique du théorème des accroissements finis. Désignons par V la droite d'équation $y = \delta \ ( x - a ) + f ( a )$ où $\begin{array} { r } { \delta = \frac { f ( b ) - f ( a ) } { b - a } } \end{array}$ est l'accroissement de f entre a et b. Cette droite passe par les points A et de coordonnées $( a , f ( a ) )$ et $( b , f ( b ) )$ et a pour vecteur directeur $( 1 , \delta )$ . Le théorème des ac croissements finis indique qu 'il existe un réel $c \in \left| a , b \right|$ tel que la tangente à la représentation graphique de f au point $C$ de coordonnées $( c , f ( c ) )$ (qui a pour vecteur directeur $( 1 , f ^ { \prime } ( c ) ) )$ est parallèle à la droite $\mathcal { D } ,$ voir la figure 5 . 

Avant de détailler dans la section suivante les nombreuses applications du théorème des accroissements finis en analyse, intéressons-nous à une première utilisation de ce théorème à la caractérisation des applications dérivables. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/fa768e5887cdf80851df79e87367e73f6fe3b9c222b30161c40232bc7d5fee0c.jpg)



Fig. 5 Interprétation graphique du théorème des accroisse ments finis.


PROPOSITION 1 6 . 9 Soient I un intervalle ouvert, $x _ { 0 } \in I$ et f une application de I dans R Si $f$ est continue sur $I ,$ dérivable sur $I \backslash \{ x _ { 0 } \}$ et si $f ^ { \prime }$ admet pour limite en $x _ { 0 }$ le réel C alors f est dérivable en $_ { x _ { 0 } }$ et $f ^ { \prime } ( x _ { 0 } ) = \ell .$ 

Démonstration Puisque $f ^ { \prime }$ admet pour limite en $x _ { 0 }$ l e réel $\ell ,$ d'après l a définition 1 3 . 2 , page 597, pour tout réel strictement positif $\varepsilon$ fixé 

$$
\exists \eta_ {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \setminus \{x _ {0} \} \quad \left(| x - x _ {0} | \leqslant \eta_ {\varepsilon} \Longrightarrow | f ^ {\prime} (x) - \ell | \leqslant \varepsilon\right).\tag{1}
$$

Soit $_ x$ un élément de $I \backslash \{ x _ { 0 } \}$ vérifiant $| x - x _ { 0 } | \leqslant \eta _ { \varepsilon }$ · Désignons par l'intervalle fermé $\mathrm { d } '$ extrémités x et $x _ { 0 }$ et par $\mathring { J }$ l 'intervalle ouvert d'extrémités x et $x _ { 0 }$ . La restriction de f à l 'intervalle $J$ est une application continue sur $J$ et dérivable sur ${ \mathring { J } } .$ D 'après le théorème des accroissements finis, il existe un réel $c \in \mathring { J }$ tel que 

$$
f (x) - f \left(x _ {0}\right) = \left(x - x _ {0}\right) f ^ {\prime} (c).
$$

Le réel c vérifie $| c - x _ { 0 } | \leqslant | x - x _ { 0 } | \leqslant \eta _ { \varepsilon }$ ' donc d'après ( 1 ) on en déduit que $| f ^ { \prime } ( c ) - \ell | \leqslant \varepsilon .$ Le taux d'accroissement $\Delta _ { x _ { 0 } } ( x )$ de $f$ entre x et $\scriptstyle x _ { 0 }$ vérifie donc 

$$
\left| \Delta_ {x _ {0}} (x) - \ell \right| = \left| \frac {f (x) - f \left(x _ {0}\right)}{x - x _ {0}} - \ell \right| = \left| f ^ {\prime} (c) - \ell \right| \leqslant \varepsilon .
$$

Ainsi, on a prouvé que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in I \setminus \{x _ {0} \} \quad (| x - x _ {0} | \leqslant \eta_ {\varepsilon} \Longrightarrow | \Delta_ {x _ {0}} (x) - \ell | \leqslant \varepsilon),
$$

autrement dit , d'après la définition 1 3 . 2 , page 597, que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \Delta _ { x _ { 0 } } ( x ) = \ell . } \end{array}$ D'après la définition 16. 1 , cela permet de conclure que $f$ est dérivable en xo de dérivée $f ^ { \prime } ( x _ { 0 } ) = \ell$ □ 

## Remarques

1 . Dans l 'énoncé de la proposition 1 6 . 9 , on peut remplacer $\textit { \textbf { \textit { \textbf { \textit { q } } } } } _ { f }$ est continue sur $I \gg \mathrm { p a r } \ll f$ est continue en $x _ { 0 } \gg$ car f étant supposée dérivable sur $I \backslash \{ x _ { 0 } \}$ ， elle est automatiquement continue sur $I \setminus \{ x _ { 0 } \}$ 

2. Sous les hypothèses de la proposition 16.9, on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } f ^ { \prime } ( x ) = \ell = f ^ { \prime } ( x _ { 0 } ) } \end{array}$ ; on peut donc aussi en conclure que la fonction $f ^ { \prime }$ est continue en $x _ { 0 }$ 

## 16.3 Applications du théorème des accroissements finis

## <sup>É</sup>tude de la monotonie d'une fonction dérivable

Soient a et b deux réels tels que $a < b .$ On rappelle, c'est la définition donnée page 591 , qu'une application $f$ de $[ a , b ]$ dans IR est croissante sur [a , b] si 

$$
\forall (x _ {1}, x _ {2}) \in [ a, b ] ^ {2} \quad \left(x _ {1} \leqslant x _ {2} \Longrightarrow f (x _ {1}) \leqslant f (x _ {2})\right)
$$

et qu 'elle est décroissante sur $[ a , b ]$ si 

$$
\forall (x _ {1}, x _ {2}) \in [ a, b ] ^ {2} \quad \left(x _ {1} \leqslant x _ {2} \Longrightarrow f (x _ {1}) \geqslant f (x _ {2})\right).
$$

On rappelle aussi que f est constante sur $[ a , b ]$ si 

$$
\forall (x _ {1}, x _ {2}) \in [ a, b ] ^ {2} \quad f (x _ {1}) = f (x _ {2}).
$$

Dans le cas où l'application est dérivable, on peut caractériser sa monotonie à l'aide du signe de sa dérivée. 

PROPOSITION 16 . 10 Soit f une application de $[ a , b ]$ dans $\mathbb { R } ,$ continue sur [a, b] et dérivable sur $| a , b [$ . Si f' est nulle sur $\textstyle | a , b |$ alors f est constante sur [a, b] . A utrement dit, 

$$
\bigl (\forall x \in ] a, b [ \quad f ^ {\prime} (x) = 0 \bigr) \quad \Longrightarrow \quad \bigl (\exists K \in \mathbb {R} \quad \forall x \in [ a, b ] \quad f (x) = K \bigr).
$$

Démonstration Soient $x _ { 1 }$ et $x _ { 2 }$ deux éléments de $[ a , b ]$ tels que $x _ { 1 } ~ < ~ x _ { 2 }$ D 'après les hypothèses de la proposition, l'application f est continue sur $[ x _ { 1 } , x _ { 2 } ]$ et dérivable sur $\mathrm { l } x _ { 1 } , x _ { 2 } \mathrm { [ . }$ Le théorème des accroissements finis indique par consé- quent qu'il existe un réel $c \in ] x _ { 1 } , x _ { 2 } [$ tel que 

$$
f (x _ {2}) - f (x _ {1}) = f ^ {\prime} (c) (x _ {2} - x _ {1}).
$$

Puisque par hypothèse $f ^ { \prime }$ est nulle sur $| a , b [$ , on a $f ^ { \prime } ( c ) = 0$ et par conséquent $f ( x _ { 2 } ) = f ( x _ { 1 } )$ . Cette égalité ayant lieu pour tous réels $x _ { 1 } , x _ { 2 }$ pris dans l 'intervalle $| a , b [$ , cela signifie que $f$ est constante sur $| a , b [$ . Désignons par $K$ cette constante. Comme $f$ est continue à droite en $^ { a , }$ on a 

$$
f (a) = \lim _ {x \to a ^ {+}} f (x) = \lim _ {x \to a ^ {+}} K = K
$$

```txt
PROPOSITION 16.11 Soit f une application de [a,b] dans R, continue sur [a,b] et dérivable sur ]a,b[.
✗ L'application f est croissante sur [a,b] si et seulement si
    ∀x ∈ ]a,b[    f'(x) ≥ 0.
✗ L'application f est décroissante sur [a,b] si et seulement si
    ∀x ∈ ]a,b[    f'(x) ≤ 0. 
```

et comme f est continue à gauche en b, on a 

$$
f (b) = \lim _ {x \to b ^ {-}} f (x) = \lim _ {x \to b ^ {-}} K = K.
$$

On en conclut que l'application f est constante sur $[ a , b ]$ 

Démonstration Nous nous contenterons de démontrer la première assertion ; la deuxième assertion $\mathbf { s } ^ { \prime } \mathrm { e n }$ déduira en considérant<sup><14l</sup> la fonction $- f$ 

Supposons f croissante sur $[ a , b ]$ e t considérons $x \in \left| a , b \right|$ e t $h \in \mathbb { R } ^ { * }$ tel que $x + h \in [ a , b ]$ 

1 . Si $h > 0$ alors $x + h > x$ et $f ( x + h ) \geqslant f ( x )$ 

2 . Si $h < 0$ alors $x + h < x$ et $f ( x + h ) \leqslant f ( x )$ 

Dans les deux cas (i.e. pour tout $ { \boldsymbol { h } } ^ { \mathrm { ~ \tiny ~ \textnormal ~ { ~  ~ } ~ } \mathbb { R } ^ { * } ) }$ le taux d'accroissement $\Delta _ { x } ( h ) \ = \ { \frac { 1 } { h } } ( f ( x + h ) - f ( x ) )$ de $f$ entre x et $x + h$ est positif. Puisque f est dérivable en $x ,$ le taux d'accroissement $\Delta _ { x } ( h )$ admet une limite quand tend vers 0 qui est $f ^ { \prime } ( x )$ . D'après le théorème 1 3 . 1 page 605, on a 

$$
f ^ {\prime} (x) = \lim _ {h \to 0} \Delta_ {x} (h) \geqslant 0.
$$

Réciproquement, supposons que $f ^ { \prime }$ soit positive sur $| a , b [ .$ . Considérons deux réels $x _ { 1 }$ et $x _ { 2 }$ dans $[ a , b ]$ avec $x _ { 1 } < x _ { 2 }$ . Par hypothèse $f$ est continue sur $[ x _ { 1 } , x _ { 2 } ]$ et dérivable sur $| x _ { 1 } , x _ { 2 } [$ . D 'après le théorème des accroissements finis, il existe un réel $c$ dans l 'intervalle $| x _ { 1 } , x _ { 2 } |$ tel que 

$$
f (x _ {2}) - f (x _ {1}) = f ^ {\prime} (c) (x _ {2} - x _ {1}).
$$

Or, par hypothèse, $f ^ { \prime } ( c ) \geqslant 0$ et $x _ { 2 } - x _ { 1 } > 0$ . On en déduit que $f ( x _ { 2 } ) \geqslant f ( x _ { 1 } )$ et cela quels que soient $x _ { 1 }$ et $x _ { 2 }$ appartenant $\textsf { \textsf { a } } [ a , b ]$ et vérifiant $x _ { 1 } < x _ { 2 }$ . en conclut que $f$ est croissante sur $[ a , b ]$ □ 

Remarque La deuxième partie de la démonstration permet de conclure que si $f ^ { \prime }$ est strictement positive sur l 'intervalle $\textstyle | a , b |$ alors f est strictement crois sante sur $[ a , b ]$ . Par contre la réciproque est fausse : une application dérivable sur un intervalle peut être strictement croissante sur cet intervalle sans pour autant que sa dérivée soit strictement positive. $\mathrm { C } { \mathrm { e s t } }$ le cas par exemple de l'application $x \in [ - 1 , 1 ] \mapsto x ^ { 3 }$ qui est strictement croissante mais dont la dérivée s'annule à l'origine. La raison pour laquelle la réciproque est fausse est que si pour tout h au voisinage de 0 on a $\Delta _ { x } ( h ) > 0$ alors on peut seulement conclure que lim $_ { \mathscr { h } \mathscr { \to 0 } } \Delta _ { \mathscr { x } } ( h ) \geqslant 0$ (voir la mise en garde et le contre-exemple donnés à la page 607) . 

Signalons que les résultats donnés ici s'étendent aux applications définies sur IR (et pas seulement sur un intervalle compact $[ a , b ] )$ . 

## Application la recherche d'extremum

DÉFINITION 16.6 Soient D un sous-ensemble de R et f une application de D dans R.

✗ On dit que f admet un maximum local (resp. un minimum local) en $x_{0} \in D$ s'il existe un voisinage $^{(15)}$ V de $x_{0}$ inclus dans D tel que $\forall x \in V \quad f(x) \leqslant f(x_{0}) \quad (\text{resp. } f(x) \geqslant f(x_{0}))$ .

Un maximum ou un minimum local est appelé un extremum local.

✗ On dit que f admet un maximum global (resp. un minimum global) en $x_{0} \in D$ si $\forall x \in D \quad f(x) \leqslant f(x_{0}) \quad (\text{resp. } f(x) \geqslant f(x_{0}))$ . 

Remarque Si f admet $f ( x _ { 0 } )$ pour maximum local en $x _ { 0 } \in D$ alors - f admet $- f ( x _ { 0 } )$ pour minimum local en $\scriptstyle x _ { 0 }$ 

PROPOSITION 16.12 Soit $x_0 \in \mathbb{R}$ et $f$ une application dérivable sur un voisinage de $x_0$ . $\times$ Si $f(x_0)$ est un extremum local de $f$ alors $f'(x_0) = 0$ . $\times$ Si $f'(x_0) = 0$ et si $f'$ change de signe en $x_0$ ( $f'$ est positive à gauche de $x_0$ et négative à droite de $x_0$ ou inversement) alors $f(x_0)$ est un extremum local de $f$ . 

Démonstration $\trianglerighteq { 2 } 0 \mathfrak { n }$ utilise une idée analogue à celle mise e n œuvre dans la démonstration du théorème de Rolle, voir page 766 . Supposons que $f$ admette un maximum local en $\scriptstyle x _ { 0 }$ (le cas où f admet un minimum local en $\scriptstyle x _ { 0 }$ s 'en déduira d 'après la remarque précédente) . D 'après la définition 16.6, il existe <sub>un</sub> intervalle I de centre $x _ { 0 }$ tel que $f ( x ) \leqslant f ( x _ { 0 } )$ pour tout $x \in I .$ . Désignons par $\Delta _ { x _ { 0 } } ( h )$ le taux d'accroissement de f entre x et x0 , i.e. 

$$
\Delta_ {x _ {0}} (h) = \frac {f (x) - f (x _ {0})}{x - x _ {0}}.
$$

On déduit de ce qui précède que 

et 

$$
\begin{array}{r l} \forall x \in I & (x > x _ {0} \quad \Longrightarrow \quad \Delta_ {x _ {0}} (h) \leqslant 0) \\ \forall x \in I & (x <   x _ {0} \quad \Longrightarrow \quad \Delta_ {x _ {0}} (h) \geqslant 0). \end{array}
$$

Puisque $f$ est dérivable en $x _ { 0 }$ , d'après le théorème 13. 1 page 605 , cela implique que les dérivées de f à gauche et à droite en 0 vérifient 

$$
f _ {g} ^ {\prime} (x _ {0}) = \lim _ {x \to x _ {0} ^ {-}} \Delta_ {x _ {0}} (h) \leqslant 0 \quad \text { et } \quad f _ {d} ^ {\prime} (x _ {0}) = \lim _ {x \to x _ {0} ^ {+}} \Delta_ {x _ {0}} (h) \geqslant 0.
$$

Mais puisque f est dérivable en $\scriptstyle x _ { 0 }$ , on a 

$$
f ^ {\prime} (x _ {0}) = f _ {g} ^ {\prime} (x _ {0}) = f _ {d} ^ {\prime} (x _ {0}).
$$

Comme $f _ { g } ^ { \prime } ( x _ { 0 } ) \leqslant 0$ et $f _ { d } ^ { \prime } ( x _ { 0 } ) \geqslant 0$ on a nécessairement $f ^ { \prime } ( x _ { 0 } ) = 0$ 

Supposons que $f ^ { \prime } ( x _ { 0 } ) = 0$ et que $f ^ { \prime }$ change de signe en $\scriptstyle { \boldsymbol { x } } _ { 0 }$ (pour fixer les idées, supposons que $f ^ { \prime }$ est négative sur un voisinage à gauche de $\scriptstyle x _ { 0 }$ et positive sur un voisinage à droite de xo ) . Cela implique, d'après la proposition 1 6 . 1 1 , qu'il existe u n réel $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que $f$ soit décroissante sur $\left[ x _ { 0 } - \eta , x _ { 0 } \right]$ e t croissante sur $[ x _ { 0 } , x _ { 0 } + \eta ]$ . On a donc 

$$
\big (\forall x \in ] x _ {0} - \eta , x _ {0} [ f (x) \geqslant f (x _ {0}) \big) \quad \mathrm{et} \quad \big (\forall x \in ] x _ {0}, x _ {0} + \eta [ f (x) \geqslant f (x _ {0}) \big),
$$

autrement dit $f ( x ) \geqslant f ( x _ { 0 } )$ pour tout $x \in ] x _ { 0 } - \eta , x _ { 0 } + \eta [$ . D 'après la défini tion 1 6 . 6 , on en conclut que l'application $f$ admet un minimum local en $\scriptstyle x _ { 0 }$ 

Si on suppose que $f ^ { \prime }$ est positive à gauche de $x _ { 0 }$ et négative à droite de $x _ { 0 } ,$ , alors on vérifie, en utilisant un raisonnement similaire, que $f$ admet un maximum local en $x _ { 0 }$ □ 

La condition $f ^ { \prime } ( x _ { 0 } ) = 0$ seule n'implique pas l'existence $\mathrm { d } ^ { \prime } \mathtt { u n }$ extremum local . Il est impératif qu'en plus $f ^ { \prime }$ change de signe en $\scriptstyle x _ { 0 }$ . Par exemple la fonction $f : x \mapsto x ^ { 3 }$ est strictement croissante sur $\mathbb { R } ,$ , donc elle n'admet pas d'extremum sur JR. Pourtant on a $f ^ { \prime } ( 0 ) = 0$ 

Remarque Sous l'hypothèse que $f$ est deux fois dérivable au voisinage de $x _ { 0 } .$ , la seconde propriété énoncée à la proposition 16. 1 2 peut s'exprimer de la manière suivante : si $f ^ { \prime } ( x _ { 0 } ) = 0$ et $f ^ { \prime \prime } ( x _ { 0 } ) \neq 0$ alors $f ( x _ { 0 } )$ est un extremum local de $f .$ 

EXERCICE <sup>8</sup> Un tracteur partant d'un point A situé sur une route rectiligne doit atteindre un point situé dans un champ. Le tracteur va deux fois plus vite sur la route que dans le champ. On suppose que le tracteur se déplace sur la route et dans le champ vitesse constante. La distance $_ { A C }$ est désignée par L et la distance par Déterminer le point D où le tracteur doit quitter la route pour que le temps de parcours de soit minimal. On discutera la solution suivant les valeurs de L et $d .$ 

## <sup>É</sup>tude de la convexité

DÉFINITION 16.7
✗ Une application f de [a,b] dans R est dite convexe sur [a,b] si : $\forall(x_{1},x_{2})\in[a,b]^{2}\;\forall\lambda\in[0,1]$ $f(\lambda x_{1}+(1-\lambda)x_{2})\leqslant\lambda f(x_{1})+(1-\lambda)f(x_{2}).$ ✗ Une application f de [a,b] dans R est dite concave sur [a,b] si -f est convexe sur [a,b], c'est-à-dire, si : $\forall(x_{1},x_{2})\in[a,b]^{2}\;\forall\lambda\in[0,1]$ $f(\lambda x_{1}+(1-\lambda)x_{2})\geqslant\lambda f(x_{1})+(1-\lambda)f(x_{2}).$ 

Exemple L'application $f : x \in \mathbb { R } \mapsto x ^ { 2 }$ est convexe sur R En efet pour tout $( x _ { 1 } , x _ { 2 } ) \in \mathbb { R } ^ { 2 }$ et pour tout $\lambda \in [ 0 , 1 ]$ , on a 

$$
\begin{array}{r c l} f (\lambda x _ {1} + (1 - \lambda) x _ {2}) & - & (\lambda f (x _ {1}) + (1 - \lambda) f (x _ {2})) \\ & = & (\lambda x _ {1} + (1 - \lambda) x _ {2}) ^ {2} - (\lambda x _ {1} ^ {2} + (1 - \lambda) x _ {2} ^ {2}) \\ & = & \lambda (\lambda - 1) (x _ {1} ^ {2} - 2 x _ {1} x _ {2} + x _ {2} ^ {2}) \\ & = & \lambda (\lambda - 1) (x _ {1} - x _ {2}) ^ {2}. \end{array}
$$

Cette quantité est négative pour $\lambda \in [ 0 , 1 ]$ , donc, pour tout $( x _ { 1 } , x _ { 2 } ) \in \mathbb { R } ^ { 2 }$ et pour tout $\lambda \in [ 0 , 1 ]$ on a 

$$
f (\lambda x _ {1} + (1 - \lambda) x _ {2}) \leqslant \lambda f (x _ {1}) + (1 - \lambda) f (x _ {2}).
$$

Interprétation graphique de la convexité. Soient $( x _ { 1 } , x _ { 2 } ) \in [ a , b ] ^ { 2 } , \lambda \in [ 0 , 1 ]$ et $x ^ { \star } = \lambda x _ { 1 } + ( 1 - \lambda ) x _ { 2 }$ . Si f est convexe sur $[ a , b ]$ l'inégalité de convexité indique que le point M de coordonnées $( x ^ { \star } , f ( x ^ { \star } ) )$ est au-dessous du point de coordonnées $\left( x ^ { \star } , \lambda f ( x _ { 1 } ) + ( 1 - \lambda ) f ( x _ { 2 } ) \right)$ , voir la figure 6. Si on désigne par $M _ { 1 }$ et $M _ { 2 }$ les points de la représentation graphique r de $f$ de coordonnées $( x _ { 1 } , f ( x _ { 1 } ) )$ et $( x _ { 2 } , f ( x _ { 2 } ) )$ , la convexité de $f$ sur $[ a , b ]$ signifie que l'arc d'extrémités $M _ { 1 } , M _ { 2 }$ de r est situé sous le segment $[ M _ { 1 } , M _ { 2 } ]$ qui le sous-tend 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/1a5d981b-d521-49d6-8ecb-c6056c82624f/40bedb3e04ffd03efe997e3bd9bba453f79bcc6b65001f90955c9343eac96969.jpg)



Fig. 6 Interprétation graphique de la convexité


PROPOSITION 16. 13 Soit f une application de $[ a , b ]$ dans $\mathbb { R } ,$ , continue sur $[ a , b ]$ et dérivable sur ] a , b[ . Une condition nécessaire et sufisante pour que f soit convexe sur $[ a , b ]$ est que $f ^ { \prime }$ soit croissante sur ] a, b [ . 

<sup>Démonstration</sup> !'.: Montrons que la condition est sufisante. Supposons que $f ^ { \prime }$ est croissante sur $[ a , b ]$ et considérons deux réels $x _ { 1 } , x _ { 2 }$ dans $[ a , b ]$ avec $x _ { 1 } < x _ { 2 }$ $\lambda \in ] 0 , 1 [ \mathrm { ~ e t ~ } x ^ { \star } = \lambda x _ { 1 } + ( 1 - \lambda ) x _ { 2 }$ 

D 'après les hypothèses, l'application f est continue sur $[ x _ { 1 } , x ^ { \star } ]$ et dérivable sur $\left| x _ { 1 } , x ^ { \star } \right|$ [. D 'après le théorème des accroissements finis , n en déduit l'existence d 'un réel $c _ { 1 } \in \left| x _ { 1 } , x ^ { \star } \right|$ tel que 

$$
f (x ^ {\star}) - f (x _ {1}) = \left(x ^ {\star} - x _ {1}\right) f ^ {\prime} (c _ {1}).
$$

Comme $x ^ { \star } - x _ { 1 } = \left( 1 - \lambda \right) \left( x _ { 2 } - x _ { 1 } \right)$ , le réel $c _ { 1 }$ vérifie 

$$
f ^ {\prime} (c _ {1}) = \frac {f (x ^ {\star}) - f (x _ {1})}{(1 - \lambda) (x _ {2} - x _ {1})}.
$$

De même, d 'après les hypothèses, l'application $f$ est continue sur $[ x ^ { \star } , x _ { 2 } ]$ et dérivable sur $| x ^ { \star } , x _ { 2 } [ .$ On en déduit, d'après le théorème des accroissements finis , l'existence d 'un réel $c _ { 2 } \in \left| x ^ { \star } , x _ { 2 } \right|$ tel que 

$$
f (x _ {2}) - f (x ^ {\star}) = \left(x _ {2} - x ^ {\star}\right) f ^ {\prime} (c _ {2}).
$$

Comme $x _ { 2 } - x ^ { \star } = \lambda \left( x _ { 2 } - x _ { 1 } \right)$ , le réel $c _ { 2 }$ vérifie 

$$
f ^ {\prime} (c _ {2}) = \frac {f (x _ {2}) - f (x ^ {\star})}{\lambda (x _ {2} - x _ {1})}.
$$
Puisque $f ^ { \prime }$ est croissante sur $[ a , b ]$ et que $c _ { 2 } > c _ { 1 }$ , on a $f ^ { \prime } ( c _ { 2 } ) \geqslant f ^ { \prime } ( c _ { 1 } )$ , i .e. 

$$
\frac {f (x _ {2}) - f (x ^ {\star})}{\lambda (x _ {2} - x _ {1})} \geqslant \frac {f (x ^ {\star}) - f (x _ {1})}{(1 - \lambda) (x _ {2} - x _ {1})}.
$$

On en déduit que pour tout $( x _ { 1 } , x _ { 2 } ) \ \in \ [ a , b ] ^ { 2 }$ avec $x _ { 1 } ~ < ~ x _ { 2 }$ , et pour tout $\lambda \in ] 0 , 1 [$ , 

$$
f (\lambda x _ {1} + (1 - \lambda) x _ {2}) \leqslant \lambda f (x _ {1}) + (1 - \lambda) f (x _ {2}).
$$

Remarquons enfin que si $x _ { 1 } = x _ { 2 }$ ou s i $\lambda = 0$ ou À = 1 , l'inégalité de convexité est trivialement vérifiée car on a dans ce cas 

$$
f (\lambda x _ {1} + (1 - \lambda) x _ {2}) = \lambda f (x _ {1}) + (1 - \lambda) f (x _ {2}).
$$

O n en conclut que pour tout $( x _ { 1 } , x _ { 2 } ) \in [ a , b ] ^ { 2 }$ et pour tout $\lambda \in [ 0 , 1 ]$ 

$$
f (\lambda x _ {1} + (1 - \lambda) x _ {2}) \leqslant \lambda f (x _ {1}) + (1 - \lambda) f (x _ {2})
$$

c'est-à-dire, d'après la définition 1 6 . 7 , que $f$ est convexe sur $[ a , b ]$ 

!'.: Nous admettons que la condition est nécessaire. 

0 

COROLLAIRE 16.1 Soit f une application de $[ a , b ]$ dans $\mathbb { R } ,$ , <sup>continue</sup> <sup>sur</sup> $[ a , b ]$ admettant une dérivée seconde sur $| a , b [$ . Une condition nécessaire et sufisante pour que $f$ soit convexe sur $[ a , b ]$ est que $f ^ { \prime \prime }$ soit positive sur $| a , b [$ 

Exemple La fonction exponentielle est convexe sur $\mathbb { R }$ car sa dérivée seconde est positive sur JR. La fonction logarithme est concave sur $\mathbb { R } _ { + } ^ { * }$ car sa dérivée seconde $x \mapsto - 1 / x ^ { 2 }$ est négative sur $\mathbb { R } _ { + } ^ { * }$ , voir la figure 7. L'application $f : x \in \mathbb { R } \mapsto \ln ( 1 + \mathrm { e } ^ { x } )$ est convexe sur car 

$$
\forall x \in \mathbb {R} \quad f ^ {\prime \prime} (x) = \left(\frac {\mathrm{e} ^ {x}}{1 + \mathrm{e} ^ {x}}\right) ^ {\prime} = \left(\frac {1}{\mathrm{e} ^ {- x} + 1}\right) ^ {\prime} = \frac {\mathrm{e} ^ {- x}}{(1 + \mathrm{e} ^ {- x}) ^ {2}} <   0.
$$

Remarque On montre qu'une fonction convexe sur l'intervalle $[ a , b ]$ est nécessairement continue sur l'intervalle $\textstyle | a , b |$ et qu'elle admet en tout point de $| a , b |$ une dérivée à gauche et une dérivée à droite. 

## Application à la construction de la représentation graphique d'une application

Soient f une fonction deux fois dérivable sur $\textstyle | a , b |$ et $x _ { 0 } \in \left| a , b \right[ .$ . On dit que le point M de coordonnées $( x _ { 0 } , f ( x _ { 0 } ) )$ est un point d 'inflexion du graphe de $f$ si l'on a $f ^ { \prime \prime } ( x _ { 0 } ) = 0$ et si $f ^ { \prime \prime }$ change de signe au voisinage de $x _ { 0 }$ . Dans ce cas , d'une application convexe à gauche de $x _ { 0 }$ , l ' application $f$ devient une applica-$x _ { 0 }$ représentation graphique r change de concavité en IV!. Le sens de la concavité donne une information utile pour le tracé de la représentation graphique d'une fonction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/bc98f0c68d0307ecf93a8c259c372307cab10e55524f3e732c6acb4cf2cd733a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/0b76652e7d03e4d7a4ba9843260f5e068c2a72ea9903c7817ea3bdbf8007f007.jpg)



Fig. 7 Illustration de la convexité de la fonction exponentielle (à gauche) et de la concavité de la fonction logarithme (à droite).


Exemple La fonction sinus hyperbolique admet un point d'inflexion à l'ori gine. 

En efet, la fonction sinus hyperbolique est indéfiniment dérivable sur lR et pour tout réel x on a $f ^ { \prime \prime } ( x ) = { \mathrm { s h } } ( x )$ ce qui implique que 

$$
\left\{ \begin{array}{l l} f ^ {\prime \prime} (x) <   0 & \text {si} x <   0, \\ f ^ {\prime \prime} (0) = 0, \\ f ^ {\prime \prime} (x) > 0 & \text {si} x > 0. \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/0966fc5c0db62665012addd9689bd096213eca577e036f0931bd045023f4675f.jpg)


Ainsi, la fonction sinus hyperboliqu est concave sur $\mathbb { R } ^ { - }$ et elle est convexe sur $\mathbb { R } ^ { + }$ 

La condition $f ^ { \prime \prime } ( x _ { 0 } ) = 0$ seule ne sufit pas pour conclure que le point $( x _ { 0 } , f ( x _ { 0 } ) )$ est un point d'inflexion du graphe de $f .$ . Il faut en plus s'assurer que la dérivée seconde de $f$ change de signe en $x _ { 0 }$ . Ainsi l'application $\boldsymbol { x } \in \mathbb { R } \mapsto \boldsymbol { x } ^ { 4 }$ a une dérivée seconde qui est nulle pour $x _ { 0 } = 0 .$ . Toutefois cette application est convexe sur lR et son graphe n'admet donc pas de point d'inflexion. 

EXERCICE 9 Montrer que la fonction $f : x \mapsto { \frac { 1 } { \sqrt { 2 \pi } } } ~ \mathrm { e } ^ { - x ^ { 2 } / 2 }$ a deux points d'inflexion qui sont 1 et - 1 . 

## 16.3.4 La règle de L'Hôpital

Le théorème des accroissements finis (théorème 16.2) admet la généralisation $\twoheadleftarrow$ 

THÉORÈME 16.3 (Théorème des accroissements finis généralisés) Soient $f$ et $g$ deux fonctions réelles continues sur $[ a , b ]$ et dérivables $s u r \left| a , b \right| .$ Il existe u n réel $c \in \left| a , b \right|$ tel que 

$$
(g (b) - g (a)) f ^ {\prime} (c) = (f (b) - f (a)) g ^ {\prime} (c).
$$

Démonstration On considère la disjonction de cas suivante : ou bien $g ( a ) = g ( b )$ , ou bien $g ( a ) \neq g ( b )$ 

[:'. Supposons que $g ( a ) = g ( b )$ . D'après le théorème de Rolle, il existe un réel $c \in \left| a , b \right|$ tel que $g ^ { \prime } ( c ) = 0$ . On a 

$$
\underbrace {(g (b) - g (a))} _ {= 0} f ^ {\prime} (c) = 0 \qquad \text {et} \qquad (f (b) - f (a)) \underbrace {g ^ {\prime} (c)} _ {= 0} = 0,
$$

donc $( g ( b ) - g ( a ) ) \ f ^ { \prime } ( c ) = ( f ( b ) - f ( a ) ) \ g ^ { \prime } ( c )$ . Le Théorème est démontré dans le cas où $g ( a ) = g ( b )$ 

[:'. Supposons maintenant que $g ( a ) \neq g ( b )$ et considérons l'application $\phi$ définie sur $[ a , b ]$ par 

$$
\phi (x) = f (x) - \frac {f (b) - f (a)}{g (b) - g (a)} g (x).\tag{2}
$$

Par hypothèse $f$ et $g$ sont continues sur $[ a , b ]$ et dérivables sur $] a , b [$ ; l ' application $\phi$ est donc continue sur $[ a , b ]$ et dérivable sur $| a , b [$ , Elle vérifie par ailleurs 

$$
\phi (a) = \phi (b) = \frac {f (a) g (b) - g (a) f (b)}{g (b) - g (a)}.
$$

D'après le théorème de Rolle, il existe un réel $c \in \left] a , b \right[$ tel que $\phi ^ { \prime } ( c ) = 0 . \mathrm { O r }$ d'après (2) , 

$$
\phi^ {\prime} (c) = f ^ {\prime} (c) - \frac {f (b) - f (a)}{g (b) - g (a)} g ^ {\prime} (c)
$$

donc il existe un réel $c \in \left| a , b \right|$ tel que 

$$
(g (b) - g (a)) f ^ {\prime} (c) = (f (b) - f (a)) g ^ {\prime} (c).
$$

Le théorème est démontré dans le cas où $g ( a ) \neq g ( b )$ 

PROPOSITION 16.14 (Règle de $\mathbf { L } ^ { \prime } \mathbf { H \hat { o } p i t a l } ^ { ( 1 8 ) } )$ Soient $x _ { 0 } \in \mathbb { R }$ et $f , g$ deux fonctions réelles continues sur un voisinage de $x _ { 0 }$ $x _ { 0 }$ $g ^ { \prime }$ voisinage de $x _ { 0 }$ . On a 

$$
\left(\exists \ell \in \overline {{{\mathbb {R}}}} \quad \lim _ {x \rightarrow x _ {0}} \frac {f ^ {\prime} (x)}{g ^ {\prime} (x)} = \ell\right) \quad \Longrightarrow \quad \lim _ {x \rightarrow x _ {0}} \frac {f (x) - f (x _ {0})}{g (x) - g (x _ {0})} = \ell .
$$

Démonstration Les deux fonctions f et g sont continues sur un intervall<sub>e</sub> ouvert $\nu$ contenant $x _ { 0 }$ et dérivables en tout point de cet intervalle sauf éventuellement en xa . Supposons que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } f ^ { \prime } ( x ) / g ^ { \prime } ( x ) = \ell } \end{array}$ avec $\ell \in { \overline { { \mathbb { R } } } }$ . Pour $x \in \mathcal { V } \setminus \{ x _ { 0 } \}$ , la formule des accroissements finis généralisés appliquée à $f$ et à g sur l 'intervalle $\mathrm { d ^ { \prime } e x t r { \ ' e m i t { \ ' e s } } ^ { ( 2 0 ) } \ } x _ { 0 }$ et x assure l'existence d 'un réel ${ c _ { x , x _ { 0 } } }$ dans l'intervalle d 'extrémités $x _ { 0 }$ et x tel que 

$$
\left(f (x) - f (x _ {0})\right) g ^ {\prime} (c _ {x, x _ {0}}) = \left(g (x) - g (x _ {0})\right) f ^ {\prime} (c _ {x, x _ {0}}).
$$

<sup>•</sup> Pmsque $g ^ { \prime }$ ne s'annule pas sur $\nu ,$ <sup>,</sup> <sup>•</sup> <sup>(2 1 )</sup>  on en dedmt que $g ( x ) - g ( x _ { 0 } ) \neq 0$ pour tout $x \in \mathcal { V } \setminus \{ x _ { 0 } \}$ et par conséquent que 

$$
\frac {f (x) - f \left(x _ {0}\right)}{g (x) - g \left(x _ {0}\right)} = \frac {f ^ {\prime} \left(c _ {x , x _ {0}}\right)}{g ^ {\prime} \left(c _ {x , x _ {0}}\right)}.
$$

Or, $\operatorname* { l i m } _ { x \to x _ { 0 } } c _ { x , x _ { 0 } } = x _ { 0 } \operatorname { e t } \operatorname* { l i m } _ { x \to x _ { 0 } } { \frac { f ^ { \prime } ( x ) } { g ^ { \prime } ( x ) } } = \ell \operatorname { d o n c } ^ { ( 2 2 ) } \operatorname* { l i m } _ { x \to x _ { 0 } } { \frac { f ^ { \prime } ( c _ { x , x _ { 0 } } ) } { g ^ { \prime } ( c _ { x , x _ { 0 } } ) } } = \ell .$ On en conclut que 

$$
\lim _ {x \to x _ {0}} \frac {f (x) - f (a)}{g (x) - g (a)} = \ell ,
$$

ce qui établit la règle de L'Hôpital . 

## Exemples

1 . Utilisons la règle de L 'Hôpital pour calculer la limite en 0 de la fonction $\phi : x \mapsto { \frac { \sin ( x ) - x } { x ^ { 2 } } }$ Posons $f : x \mapsto \sin ( x ) - x$ et $g : x \mapsto x ^ { 2 }$ . On a $f ( 0 ) = g ( 0 ) = 0 .$ Les applications f et g sont continues et dérivables sur lR et 

$$
f ^ {\prime}: x \longmapsto \cos (x) - 1, \qquad g ^ {\prime}: x \longmapsto 2 x.
$$

Puisque $\cos ( x ) - 1 \underset { 0 } { \sim } - \frac { x ^ { 2 } } { 2 }$ , on a- ${ \frac { f ^ { \prime } ( x ) } { g ^ { \prime } ( x ) } } \ \underset { 0 } { \sim } \ - { \frac { x } { 4 } }$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } f ^ { \prime } ( x ) / g ^ { \prime } ( x ) = 0 } \end{array}$ . La Règle de L'Hôpital permet de conclure que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \phi ( x ) = 0 . } \end{array}$ 

2. Calculons la limite suivante : 

$$
\lim _ {x \to 1} \frac {\operatorname{argsh} (x) - \ln (1 + \sqrt {2})}{x ^ {2} - 1}
$$

Soient $f$ et $g$ les applications définies sur � par $f ( x ) = \operatorname { a r g s h } ( x ) \operatorname { e t } g ( x ) = x ^ { 2 }$ On a 

$$
\frac {f ^ {\prime} (x)}{g ^ {\prime} (x)} = \frac {1}{2 x \sqrt {1 + x ^ {2}}} \quad \text { et } \quad f (1) = \ln (1 + \sqrt {2}), \quad g (1) = 1.
$$

On en déduit que : 

$$
\lim _ {x \rightarrow 1} \frac {\operatorname{argsh} (x) - \ln (1 + \sqrt {2})}{x ^ {2} - 1} = \lim _ {x \rightarrow 1} \frac {1}{2 x \sqrt {1 + x ^ {2}}} = \frac {1}{2 \sqrt {2}}.
$$

EXERCICE 10 En utilisant la Règle de L'Hôpital, calculer $\operatorname* { l i m } _ { x \to 1 } { \frac { \mathrm { e } ^ { x ^ { 2 } + x } - \mathrm { e } ^ { 2 x } } { \cos \left( { \frac { \pi } { 2 } } x \right) } }$ 

L'implication réciproque dans la règle de L 'Hôpital est fausse. Considérons les applications f et g définies sur � par 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \sin (1 / x) & \quad \text { si } x \neq 0 \\ 0 & \quad \text { si } x = 0 \end{array} \right. \qquad \text { et } \qquad g (x) = \sin (x).
$$

On a $\textstyle \operatorname* { l i m } _ { x \to 0 } f ( x ) / g ( x ) = 0$ mais 

$$
{\frac {f ^ {\prime} (x)}{g ^ {\prime} (x)}} = {\frac {1}{\cos (x)}} \left(2 x \sin (1 / x) - \cos (1 / x)\right)
$$

<sup>(23)</sup> <sup>•</sup> <sup>•</sup> n'a pas de hm1te en O . 

## 16.3.5 Interpolation de Lagrange

Les fonctions polynomiales étant les fonctions les plus faciles à évaluer numériquement, on a souvent recours à l'approximation d'une fonction quelconque sur un intervalle donné par une fonction polynomiale. C 'est par exemple cette approche qui est utilisée dans la construction de certaines méthodes d'intégration numérique, voir la section 1 8.4.3. Parmi les diférentes méthodes d'approximation d'une fonction par une fonction polynomiale, la méthode de référence est la méthode d'interpolation de Lagrange que nous présentons dans cette section 

LAGRANGE, Joseph (1736, Turin - 1813, Paris) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/6ba1a20c323a872fe4dceb64e13f7ba8e6fba09a338d09983f2e2748fa511172.jpg)


Lagrange est considéré comme l'un des plus grands math<sub>émati-</sub> ciens du $1 8 ^ { \circ }$ siècle. En 1 766, il est nommé Président de $\mathrm { l ^ { \prime } A c a \mathrm { . } }$ démie de Berlin par Frédéric II pour succéder à Euler. En $^ { 1 7 8 7 , }$ Lagrange arrive à Paris à l'invitation de Louis XVI. Il échapp� de justesse à la mort durant la révolution française. Il contr<sub>ibua</sub> à la création du système métrique, à la fondation du Bureau <sub>des</sub> Longitudes et de !'École Polytechnique. Il fut membre de <sub>l'Ins-</sub> titut, sénateur, Comte <l'Empire et Grand Oficier de la Lé<sub>gion</sub> d'Honneur. 

Soient $n \in \mathbb { N } ^ { * }$ et $f$ une fonction réelle de classe $\mathcal { C } ^ { n + 1 }$ sur $[ a , b ]$ . Soient $( n + 1 )$ réels distincts $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ de l 'intervalle $[ a , b ]$ vérifiant 

$$
a \leqslant x _ {0} <   x _ {1} <   \dots <   x _ {n} \leqslant b.
$$

On s'intéresse au problème suivant : trouver un polynôme $P _ { n }$ de degré au plus n qui prenne les mêmes valeurs que $f$ en $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ , voir la figure 8 . Les réels $( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ sont appelés les nœuds d'interpolation. Le problème peut également se formuler de la manière suivante : étant donnés $( n + 1 )$ réels $y _ { 0 } , \ldots , y _ { n }$ trouver un polynôme $P _ { n }$ de degré au plus n tel que $P _ { n } ( x _ { i } ) = y _ { i }$ pour tout $i \in \{ 0 , \ldots , n \}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/b1b09ed435868371d38986b9d4bb209ce21ba3ff2d41c20d8fe4c1f65ff3eb2d.jpg)



Fig. 8 Illustration de l'interpolation polynomiale.


La proposition suivante nous assure que ce problème est $\twoheadleftarrow$ bien posé » au sens où il admet une unique solution. Le résultat a été démontré au cours <sup>de</sup> l'exercice 10 page 258. On pourra consulter également l'exercice $^ { 7 , }$ page 359. 

PROPOSITION 16.15 Il <sup>existe</sup> <sup>un</sup> <sup>unique</sup> <sup>polynôme</sup> $P _ { n }$ de degré au plus n tel que $P _ { n } ( x _ { i } ) = f ( x _ { i } )$ pour tout $i \in \{ 0 , \ldots , n \}$ . Ce polynôme est appelé polynôme d 'interpolation de Lagrange de f aux nœuds x0 , $x _ { 1 } , \ldots , x _ { n }$ 

## Coment se calcule le polynôme d'interpolation de Lagrange?

Désignons par $a _ { k } , k \in \{ 0 , \ldots , n \}$ les coeficients du polynôme d'interpolation de Lagrange de f; on a $\textstyle P _ { n } = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ . Trouver le polynôme $P _ { n }$ c 'est dé- terminer les valeurs des coeficients $a _ { k } , k \in \{ 0 , \ldots , n \}$ . Le polynôme $P _ { n }$ est défini par les relations $P _ { n } ( x _ { i } ) = f ( x _ { i } )$ pour tout $i \in \{ 0 , \ldots , n \}$ . Les coeficients $a _ { k } , k \in \{ 0 , \ldots , n \}$ sont donc solutions du système linéaire 

$$
\cdot \left\{ \begin{array}{r c l} a _ {0} + a _ {1} x _ {0} + a _ {2} x _ {0} ^ {2} + \ldots + a _ {n} x _ {0} ^ {n} & = & f (x _ {0}) \\ a _ {0} + a _ {1} x _ {1} + a _ {2} x _ {1} ^ {2} + \ldots + a _ {n} x _ {1} ^ {n} & = & f (x _ {1}) \\ \vdots & & \vdots \\ a _ {0} + a _ {1} x _ {n} + a _ {2} x _ {n} ^ {2} + \ldots + a _ {n} x _ {n} ^ {n} & = & f (x _ {n}) \end{array} \right.\tag{S}
$$

qui admet l'écriture matricielle MU = F où 

$$
\mathrm{U} = \left( \begin{array}{c} a _ {0} \\ a _ {1} \\ \vdots \\ a _ {n} \end{array} \right), \quad \mathrm{F} = \left( \begin{array}{c} f (x _ {0}) \\ f (x _ {1}) \\ \vdots \\ f (x _ {n}) \end{array} \right) \quad \text {et} \quad \mathrm{M} = \left( \begin{array}{c c c c c} 1 & x _ {0} & x _ {0} ^ {2} & & x _ {0} ^ {n} \\ 1 & x _ {1} & x _ {1} ^ {2} & & x _ {1} ^ {n} \\ & \vdots & & & \vdots \\ 1 & x _ {n} & x _ {n} ^ {2} & & x _ {n} ^ {n} \end{array} \right).
$$

La matrice M est appelée matrice de Vandermonde <sup><24)</sup> . La proposition 16. 1 5 nous assure que l a matrice d e Vandermonde est inversible e t que l e système linéaire (S) admet une unique solution. Une autre méthode pour démontrer que le système linéaire (S) admet une unique solution consisterait à établir que le déterminant de la matrice de Vandermonde est non nul. 

À titre d 'illustration, considérons la fonction sinus sur l 'intervalle $[ - \pi , \pi ]$ et dé- terminons son polynôme d'interpolation de Lagrange aux nœuds $\begin{array} { r } { - \pi , - \frac { \pi } { 2 } , 0 , \frac { \pi } { 2 } , \pi } \end{array}$ en ayant recours à MAPLE. Le programme MAPLE suivant calcule le polynôme d'interpolation de Lagrange de la fonction $f$ aux noeuds spécifiés dans le tableau x. Il dessine la représentation graphique de $f$ ainsi que celle de son polynôme d'interpolation de Lagrange. On pourra très facilement explorer le comportement de l'interpolation de Lagrange en modifiant dans le programme l'expression de f et celle des noeuds d'interpolation. 

```txt
> restart: with(linalg):
> f:=x->sin(x): # Les données du problème
    n:=4:
    x:=[-Pi,-Pi/2,0,Pi/2,Pi]:
> F:=[seq(f(x[i]),i=1..n+1)]; # Le second membre du système linéaire 
```

$$
F := [ 0, - 1, 0, 1, 0 ]
$$

> M : =matrix (n+ 1 , n+ 1 , [seq ( s eq ( x [i] -j , j=O . . n) , i=1 . . n+ 1 ) ] ) ; 

$$
M := \left[ \begin{array}{c c c c c} 1 & - \pi & \pi^ {2} & - \pi^ {3} & \pi^ {4} \\ 1 & - \frac {1}{2} \pi & \frac {1}{4} \pi^ {2} & - \frac {1}{8} \pi^ {3} & \frac {1}{1 6} \pi^ {4} \\ 1 & 0 & 0 & 0 & 0 \\ 1 & \frac {1}{2} \pi & \frac {1}{4} \pi^ {2} & \frac {1}{8} \pi^ {3} & \frac {1}{1 6} \pi^ {4} \\ 1 & \pi & \pi^ {2} & \pi^ {3} & \pi^ {4} \end{array} \right]
$$

> U : =evalm ( inverse (M) &*F) ; 

$$
U := [ 0, \frac {8}{3 \pi}, 0, - \frac {8}{3 \pi^ {3}}, 0 ]
$$

> P : =x-> sum (U [k+ 1 ] *x- (k) , k=O . . n) : 

> P (X) ; 

$$
\frac {8}{3 \pi} X - \frac {8}{3 \pi^ {3}} X ^ {3}
$$

> plot ( [f (t ) , P ( t ) ] , t=x [1] . . x [n+ 1] , l inestyle= [DASH , SOLID] ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/7b0c4eb70bcfe36892debcac73d531ac0fc73e28d9e0f1ee85c83aacc820003a.jpg)


Signalons que nous aurions pu construire la matrice M sous MAPLE en ayant recours à la commande vandermonde. Par ailleurs, pour résoudre le système linéaire, plutôt que de calculer l 'inverse de la matrice M , on pourra préférer résoudre le système linaire en ayant recours à la commande l insol ve : 

> U : =l insolve (M , F) ; 

Cette façon de procéder est même indispensable si l'on souhaite considérer de grande valeurs de n en raison du temps de calcul prohibitif de l'inverse d'une (2 ) matnce 

La fonction polynomiale $P _ { n }$ prend les mêmes valeurs que la fonction $f$ aux nœuds $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ et « approche $\gg f$ entre ces points . Pour estimer l'erreur d'interpolation , c 'est-à-dire l'écart entre $f ( x )$ et $P _ { n } ( x )$ pour $x \in [ a , b ]$ , nous avons besoin du lemme 16. 1 qui constitue une généralisation du théorème de Rolle. 

LEMME 16.1 Soit g une fonction réelle de classe $\mathcal{C}^{p-1}$ ( $p \in \mathbb{N}^*$ ) sur $[a, b]$ , admettant une dérivée p-ième sur $]a, b[$ et soient $c_0, c_1, \ldots, c_p$ ( $p+1$ ) réels distincts de l'intervalle $[a, b]$ tels que $g(c_i) = g(c_0)$ pour tout $i \in \{1, \ldots, p\}$ . Il existe un réel $\zeta \in ]a, b[$ tel que $g^{(p)}(\zeta) = 0$ .

Démonstration En utilisant le théorème de Rolle et un raisonnement par récurrence sur l'entier $p$ démontrons la propriété:
« si $g$ est une fonction réelle de classe $\mathcal{C}^{p-1}$ sur $[a, b]$ admettant une dérivée p-ième sur $]a, b[$ et vérifiant $g(c_i) = g(c_0)$ pour tout $i \in \{1, \ldots, p\}$ alors il existe un réel $\zeta \in ]a, b[$ tel que $g^{(p)}(\zeta) = 0$ ». $\geq$ La propriété est vraie pour $p = 1: c'$ est le théorème de Rolle. $\geq$ Supposons la propriété vraie pour un entier $p$ donné et montrons qu'elle est vraie pour l'entier suivant, c'est-à-dire montrons que
« si $\widetilde{g}$ est une fonction réelle de classe $\mathcal{C}^p$ sur $[a, b]$ admettant une dérivée $(p+1)$ -ième sur $]a, b[$ et vérifiant $\widetilde{g}(\widetilde{c}_i) = \widetilde{g}(\widetilde{c}_0)$ pour tout $i \in \{1, \ldots, p+1\}$ alors il existe un réel $\widetilde{\zeta} \in ]a, b[$ tel que $\widetilde{g}^{(p+1)}(\widetilde{\zeta}) = 0$ ».

Puisque $\widetilde{g}(\widetilde{c}_i) = \widetilde{g}(\widetilde{c}_0)$ pour tout $i \in \{1, \ldots, p+1\}$ on a:
- $\widetilde{g}(\widetilde{c}_0) = \widetilde{g}(\widetilde{c}_1)$ et d'après le théorème de Rolle, il existe $c_0 \in ]\widetilde{c}_0, \widetilde{c}_1[$ tel que $\widetilde{g}'(c_0) = 0$ ;

- $\widetilde{g}(\widetilde{c}_1) = \widetilde{g}(\widetilde{c}_2)$ et d'après le théorème de Rolle, il existe $c_1 \in ]\widetilde{c}_1, \widetilde{c}_2[$ tel que $\widetilde{g}'(c_1) = 0$ ; $\vdots$ - $\widetilde{g}(\widetilde{c}_p) = \widetilde{g}(\widetilde{c}_{p+1})$ et d'après le théorème de Rolle, il existe $c_p \in ]\widetilde{c}_p, \widetilde{c}_{p+1}[$ tel que $\widetilde{g}'(c_p) = 0$ .

La fonction $\widetilde{g}'$ satisfait aux conditions de l'hypothèse de récurrence, donc il existe un réel $\zeta \in ]c_0, c_p[$ tel que $(\widetilde{g}')^{(p)}(\zeta) = 0$ . Or, $(\widetilde{g}')^{(p)}(\zeta) = \widetilde{g}^{(p+1)}(\zeta)$ et $]c_0, c_p[ \subset ]a, b[$ . La propriété est donc vraie pour l'entier ( $p+1$ ) et la récurrence est achevée.

PROPOSITION 16.16 Soit f une fonction réelle de classe $\mathcal{C}^n$ sur $[a, b]$ admettant une dérivée $(n+1)$ -ième sur $]a, b[$ et soit $P_n$ son polynôme d'interpolation de Lagrange aux nœuds $x_0, x_1, \ldots, x_n$ de $[a, b]$ . Pour tout $t \in [a, b]$ , il existe un réel $\zeta_t \in ]a, b[$ tel que $f(t) - P_n(t) = \frac{\Pi_{n+1}(t)}{(n+1)!} f^{(n+1)}(\zeta_t)$ où $\Pi_{n+1}$ désigne le polynôme défini par $\Pi_{n+1} = (X - x_0) \times (X - x_1) \times \ldots \times (X - x_n)$ . 

Démonstration Pour $t \in [ a , b ] { \mathrm { ~ f i x } } { \hat { \mathrm { e } } } , t \not \in \{ x _ { i } \mid 0 \leqslant i \leqslant n \}$ , on note $c ^ { \star }$ le réel défini par la relation $f ( t ) - P _ { n } ( t ) = c ^ { \star } \ : \Pi _ { n + 1 } ( t )$ et on considère l 'application 

$$
g: x \in [ a, b ] \longmapsto f (x) - P _ {n} (x) - c ^ {\star} \Pi_ {n + 1} (x).
$$

Pour tout $i \in \{ 0 , \ldots , n \}$ , on a 

$$
g (x _ {i}) = \underbrace {f (x _ {i}) - P _ {n} (x _ {i})} _ {= 0} - c ^ {\star} \underbrace {\Pi_ {n + 1} (x _ {i})} _ {= 0} = 0.
$$

De plus, $g ( t ) = f ( t ) - P _ { n } ( t ) - c ^ { \star } \Pi _ { n + 1 } ( t ) = 0$ . D'après le lemme 16.1, il existe donc un réel $\zeta _ { t } \in ] a , b [$ tel que $g ^ { ( n + 1 ) } ( \zeta _ { t } ) = 0$ . Par ailleurs, on a d 'après la relation définissant $g _ { \mathrm { { i } } }$ 

$$
g ^ {(n + 1)} (\zeta_ {t}) = f ^ {(n + 1)} (\zeta_ {t}) - P _ {n} ^ {(n + 1)} (\zeta_ {t}) - c ^ {\star} \Pi_ {n + 1} ^ {(n + 1)} (\zeta_ {t}).
$$

Le polynôme $P _ { n }$ étant de degré $n , P _ { n } ^ { ( n + 1 ) }$ est le polynôme nul. Le polynôme $\Pi _ { n + 1 }$ est un polynôme normalisé <26<sub>J</sub> de degré $( n + 1 )$ donc $\Pi _ { n + 1 } ^ { ( n + 1 ) } ( \zeta _ { t } ) = ( n + 1 ) !$ On a ainsi 

$$
g ^ {(n + 1)} (\zeta_ {t}) = f ^ {(n + 1)} (\zeta_ {t}) - c ^ {\star} (n + 1)!
$$

et par conséquent $c ^ { \star } = \frac { f ^ { ( n + 1 ) } ( \zeta _ { t } ) } { ( n + 1 ) ! }$ . On en déduit que 

$$
f (t) - P _ {n} (t) = c ^ {\star} \Pi_ {n + 1} (t) = \frac {\Pi_ {n + 1} (t)}{(n + 1) !} f ^ {(n + 1)} (\zeta_ {t})
$$

pour tout réel $t \in [ a , b ]$ avec $t \not \in \{ x _ { i } \mid 0 \leqslant i \leqslant n \}$ 

$\mathbf { L a }$ relation est également vraie pour $t \in \{ x _ { i } \mid 0 \leqslant i \leqslant n \}$ car pour tout $i \in \{ 0 , \ldots , n \}$ on a 

$$
f (x _ {i}) - P _ {n} (x _ {i}) = 0 = \Pi_ {n + 1} (x _ {i}),
$$

donc pour tout $\zeta _ { t } \in ] a , b [$ 

$$
f (x _ {i}) - P _ {n} (x _ {i}) = \frac {\Pi_ {n + 1} (c _ {i})}{(n + 1) !} f ^ {(n + 1)} (\zeta_ {t}).
$$

On a ainsi établi que pour tout $t \in [ a , b ]$ , il existe un réel $\zeta _ { t } \in ] a , b [$ tel que 

$$
f (t) - P _ {n} (t) = \frac {\Pi_ {n + 1} (t)}{(n + 1) !} f ^ {(n + 1)} (\zeta_ {t}).
$$

La proposition est démontrée. 

Rappelons voir p. 596) que si $\phi$ désigne une application bornée sur un intervalle $[ a , b ]$ , on note $\| \phi \| _ { \infty }$ la borne supérieure de $| \phi |$ sur $[ a , b ]$ 

$$
\| \phi \| _ {\infty} = \sup _ {x \in [ a, b ]} | \phi (x) |.
$$

COROLLAIRE 16.2 Soit f une fonction réelle de classe ${ \mathcal { C } } ^ { n }$ sur $[ a , b ]$ admettant une dérivée $( n { + } 1 )$ -ième $s u r \left| a , b \right|$ et soit $P _ { n }$ son polyn{)me d 'interpolation de Lagrange aux nœuds $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ de $[ a , b ]$ . On a 

$$
\| f - P _ {n} \| _ {\infty} \leqslant \frac {1}{(n + 1) !} \| f ^ {(n + 1)} \| _ {\infty} \| \Pi_ {n + 1} \| _ {\infty}.
$$

Démonstration D 'après la proposition 16. 16, pour tout réel $t \in [ a , b ]$ on a 

$$
| f (t) - P _ {n} (t) | = \frac {| \Pi_ {n + 1} (t) |}{(n + 1) !} | f ^ {(n + 1)} (\zeta_ {t}) | \leqslant \frac {1}{(n + 1) !} \| f ^ {(n + 1)} \| _ {\infty} \| \Pi_ {n + 1} \| _ {\infty}.\tag{3}
$$

Comme la relation (3) est vraie pour tout $t \in [ a , b ]$ , on a 

$$
\sup _ {t \in [ a, b ]} | f (t) - P _ {n} (t) | \leqslant \frac {1}{(n + 1) !} \| f ^ {(n + 1)} \| _ {\infty} \| \Pi_ {n + 1} \| _ {\infty}.
$$

Le résultat est démontré. 

D 

On remarque que l'erreur d'interpolation dépend à la fois de $f ^ { ( n + 1 ) }$ et de $\Pi _ { n + 1 }$ ， c'est-à-dire de la façon dont sont choisis les nœuds d 'interpolation . 

Exemple Considérons à nouveau la fonction sinus sur l'intervalle $[ - \pi , \pi ]$ ]. Son polynôme d'interpolation de Lagrange aux nœuds $\begin{array} { r } { - \pi , - \frac { \pi } { 2 } , 0 , \frac { \pi } { 2 } , \pi } \end{array}$ est $\begin{array} { r } { P _ { 4 } = { \frac { 8 } { 3 \pi } } X - { \frac { 8 } { 3 \pi ^ { 3 } } } X ^ { 3 } } \end{array}$ . On a de manière évidente $\| \sin ^ { ( n + 1 ) } \| _ { \infty } \stackrel { - } { = } 1$ . Le poly-4 nôme Ils a pour expression 

$$
\Pi_ {5} = (X + \pi) (X + \frac {\pi}{2}) X (X - \pi) (X - \frac {\pi}{2}).
$$

Sur l 'intervalle $[ - \pi , \pi ]$ la fonction polynomiale $\Pi _ { 5 }$ admet des extrema locaux en les réels a tels que $\Pi _ { 5 } ^ { \prime } ( \alpha ) = 0$ . Le polynôme $\Pi _ { 5 } ^ { \prime }$ a pour expression 

$$
\Pi_ {5} ^ {\prime} = 5 X ^ {4} - \frac {1 5 \pi^ {2}}{4} X ^ {2} + \frac {\pi^ {4}}{4}.
$$

Le changement d'indéterminée $Y = X ^ { 2 }$ permet d'exprimer $\Pi _ { 5 } ^ { \prime }$ comme un polynôme de degré 2 en Y et ainsi de calculer ses racines. Il admet 4 racines réelles dans l 'intervalle $[ - \pi , \pi ]$ qui sont 

$$
\alpha_ {1} = \frac {\pi}{2} \sqrt {\frac {3}{2} + \frac {\sqrt {1 4 5}}{1 0}}, \qquad \alpha_ {2} = \frac {\pi}{2} \sqrt {\frac {3}{2} - \frac {\sqrt {1 4 5}}{1 0}},
$$

$$
\alpha_ {3} = - \frac {\pi}{2} \sqrt {\frac {3}{2} + \frac {\sqrt {1 4 5}}{1 0}}, \quad \alpha_ {4} = - \frac {\pi}{2} \sqrt {\frac {3}{2} - \frac {\sqrt {1 4 5}}{1 0}}.
$$

On a 

$$
\left\| \Pi_ {5} \right\| _ {\infty} = \max \left\{\left| \Pi_ {5} \left(\alpha_ {1}\right) \right|, \left| \Pi_ {5} \left(\alpha_ {2}\right) \right|, \left| \Pi_ {5} \left(\alpha_ {3}\right) \right|, \left| \Pi_ {5} \left(\alpha_ {4}\right) \right| \right\} = \left| \Pi_ {5} \left(\alpha_ {1}\right) \right|.
$$

On en conclut que 

$$
\| f - P _ {4} \| _ {\infty} \leqslant \frac {| \Pi_ {5} (\alpha_ {1}) |}{5 !} \approx 0. 2 8 9.
$$

Autrement dit , en tout point de l'intervalle $[ - \pi , \pi ] ;$ ], on a un écart entre P4 et $P _ { 4 }$ la fonction sinus inférieur à 0.289. 

Le corollaire 16.2 indique que l 'écart entre une fonction f donnée et son polynôme d'interpolation de Lagrange $P _ { n }$ dépend des valeurs prises par la dérivé<sub>es</sub> $( n + 1 ) ^ { \mathsf { e } }$ de $f$ et de celles du polynôme $\Pi _ { n + 1 } , { \mathsf { c } }$ 'est-à-dire du choix des noeud<sub>s</sub> d'interpolation. Compte tenu du terme $\scriptstyle { \frac { 1 } { ( n + 1 ) ! } }$ qui est en facteur, on pourrai<sub>t</sub> s 'attendre à ce que l'écart entre $f$ et $P _ { n } ^ { \mathrm { ~ \ ~ } }$ décroisse très vite lorsque l 'on augmente le nombre de noeuds d'interpolation. C 'est efectivement ce qui ce passe dans la plupart des cas. Toutefois , on a mis en évidence le fait que lorsque les noeuds d'interpolation sont régulièrement espacés (la distance entre deux noeuds étant toujours la même) l 'erreur croit de manière très importante à proximité des extrémités a et b de l 'intervalle sur lequel la fonction est interprogramme MAPLE suivant permet d'illustrer le phénomène de Runge appa raissant lors de l 'interpolation de Lagrange de la fonction sinus sur $[ - \pi , \pi ]$ en prenant 42 noeuds d'interpolation équidistants. 

```txt
> f:=x->sin(x):
> n:=41: a:=-Pi: b:=Pi: h:=(b-a)/n:
> x:=[seq(a+i*h, i=0..n)]:
> F:=[seq(f(x[i]),i=1..n+1)]:
> M:=matrix(n+1,n+1,[seq(seq(x[i]^j,j=0..n),i=1..n+1)]);
> U:=linsolve(M,F):
> P:=x-> sum(U[k+1]*x^(k),k=0..n):
> plot([f(t),P(t)],t=x[1]..x[n+1],y=-1..1,linestyle=[DASH,SOLID])); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/09d8e08b266378e139b5fc0fa0d01fd3645cabd14e07473703d0ff474515ad5c.jpg)


On voit très nettement l 'écart important entre la fonction sinus et son polynôme d'interpolation de Lagrange aux extrémités de l'intervalle $[ - \pi , \pi ]$ 

## 16.4 La formule de Taylor-Lagrange

TAYLOR, Brook (1685, Edmonton - 1 73 1 , Londres) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/25b3bc88ff51f22a6711c9f3b1b788427b7a3bb49b5d7e78e3049abf8032fc70.jpg)


Taylor a publié la méthode, connue maintenant sous le nom de formule de Taylor, permettant de d'approcher une fonction par une fonction polynomiale dans Methodus incrementorum directa et inversa en 1 7 1 5 . Il utilise cette formule en 1717 pour la recherche de solutions approchées de l'équation $f ( x ) = 0$ L'importance de ce résultat n'est reconnue qu'en 1 772, date à laquelle Lagrange le qualifie de $\nprec$ principe de base du calcul diférentiel ». 

Nous avons déjà rencontré lors de l'étude des polynômes une relation appelée $\pmb { \mathcal { K } }$ formule de Taylor $\gg$ (voir le théorème 6 . 3 page 240) qui indique que si $P$ un polynôme de $\mathbb { R } [ X ]$ de degré n et a, b deux réels alors 

$$
P (b) = \sum_ {k = 0} ^ {n} \frac {P ^ {(k)} (a)}{k !} (b - a) ^ {k}.
$$

Cette formule admet une généralisation dans le cas des fonctions non nécessairement polynomiales. 

THÉORÈME 16.4 (Formule de Taylor-Lagrange) Soient f une fonction réelle de classe ${ \mathcal { C } } ^ { n }$ sur un intervalle I et $^ { a , }$ b deux réels distincts appartenant à I. On suppose que f admet une dérivée $( n + 1 ) ^ { e }$ sur I. <sub>Sous</sub> <sub>ces</sub> <sub>hypothèses,</sub> <sub>il</sub> <sub>existe</sub> <sub>un</sub> <sub>réel</sub> c <sub>dans</sub> <sub>l 'intervalle</sub> <sub>ouvert</sub>'28) <sub>d 'extrémités</sub> a et b tel que 

$$
f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \frac {f ^ {(n + 1)} (c)}{(n + 1) !} (b - a) ^ {n + 1}.
$$

Démonstration Nous allons supposer que $a < b ,$ , le cas où $b < a$ nécessite seulement d'adapter les notations. Pour $\lambda \in \mathbb { R }$ , considérons les applications et $v _ { \lambda }$ définies sur $[ a , b ]$ par 

$$
u (x) = f (b) - \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (x)}{k !} (b - x) ^ {k} \quad \text { et } \quad v _ {\lambda} (x) = u (x) - \lambda \frac {(b - x) ^ {n + 1}}{(n + 1) !}.
$$

$\trianglerighteq$ Comme f admet une dérivée $( n + 1 ) ^ { \mathsf { e } }$ sur $| a , b [$ , l'application u est dérivab<sub>le</sub> sur $] a , b [$ . Pour tout $x \in ] a , b [$ , on a 

$$
u (x) = f (b) - \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (x)}{k !} (b - x) ^ {k} = f (b) - f (x) - \sum_ {k = 1} ^ {n} \frac {f ^ {(k)} (x)}{k !} (b - x) ^ {k}
$$

et par conséquent 

$$
\begin{array}{l} u ^ {\prime} (x) = - f ^ {\prime} (x) + \sum_ {k = 1} ^ {n} \left(\frac {f ^ {(k)} (x)}{(k - 1) !} (b - x) ^ {k - 1} - \frac {f ^ {(k + 1)} (x)}{k !} (b - x) ^ {k}\right) \\ = - f ^ {\prime} (x) + \sum_ {k = 1} ^ {n} \frac {f ^ {(k)} (x)}{(k - 1) !} (b - x) ^ {k - 1} - \sum_ {k = 1} ^ {n} \frac {f ^ {(k + 1)} (x)}{k !} (b - x) ^ {k} \\ = - f ^ {\prime} (x) + \sum_ {\ell = 0} ^ {n - 1} \frac {f ^ {(\ell + 1)} (x)}{\ell !} (b - x) ^ {\ell} - \sum_ {k = 1} ^ {n} \frac {f ^ {(k + 1)} (x)}{k !} (b - x) ^ {k} \\ = - \frac {f ^ {(n + 1)} (x)}{n !} (b - x) ^ {n}. \end{array}
$$

[: Puisque u est dérivable sur $| a , b [ ,$ , l'application $v _ { \lambda }$ est dérivable sur $| a , b |$ et a pour dérivée 

$$
\begin{array}{r l} v _ {\lambda} ^ {\prime} (x) & = u ^ {\prime} (x) + \lambda \frac {(b - x) ^ {n}}{n !} = - \frac {f ^ {(n + 1)} (x)}{n !} (b - x) ^ {n} + \lambda \frac {(b - x) ^ {n}}{n !} \\ & = (\lambda - f ^ {(n + 1)} (x)) \frac {(b - x) ^ {n}}{n !}. \end{array}
$$

Par ailleurs , on a 

$$
v _ {\lambda} (b) = 0 \quad \text { et } \quad v _ {\lambda} (a) = u (a) - \lambda \frac {(b - a) ^ {n + 1}}{(n + 1) !}.
$$

Le paramètre ,\ étant quelconque, choisissons de lui assigner la valeur $\lambda ^ { * }$ pour laquelle $v _ { \lambda ^ { * } } ( a ) = 0 , \mathtt { c } ^ { \prime } \mathtt { e s t - a - d i }$ re 

$$
\lambda^ {*} = \frac {(n + 1) !}{(b - a) ^ {n + 1}} u (a) = \frac {(n + 1) !}{(b - a) ^ {n + 1}} \left(f (b) - \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k}\right).
$$

L'application $v _ { \lambda } ,$ est continue sur $[ a , b ]$ , dérivable sur $\left] a , b \right[$ [ et vérifie (par le choix qui vient d'être fait pour la valeur du paramètre $\lambda )$ la condition $v _ { \lambda ^ { * } } ( a ) = v _ { \lambda ^ { * } } ( b )$ $\mathbf { D } ^ { \prime }$ après le théorème de Rolle, il existe $c \in \left| a , b \right|$ tel que $v ^ { \prime } { } _ { \lambda ^ { * } } ( c ) = 0$ . On a les équivalences suivantes 

$$
\begin{array}{r c l} v _ {\lambda^ {*}} ^ {\prime} (c) = 0 & \Longleftrightarrow & \left(\lambda^ {*} - f ^ {(n + 1)} (c)\right) \frac {(b - c) ^ {n}}{n !} = 0 \\ & \Longleftrightarrow & \lambda^ {*} = f ^ {(n + 1)} (c) \\ & \Longleftrightarrow & \frac {(n + 1) !}{(b - a) ^ {n + 1}} \left(f (b) - \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k}\right) = f ^ {(n + 1)} (c) \\ & \Longleftrightarrow & f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \frac {(b - a) ^ {n + 1}}{(n + 1) !} f ^ {(n + 1)} (c). \end{array}
$$

```txt
> P:=x-> x-x^2/2:
> Q:=x-> x-x^2/2+x^3/3:
> f:=x-> log(1+x):
> plot([f(x),P(x),Q(x)],x=0..2); 
```

Le théorème est démontré : il existe $c \in \left| a , b \right|$ [ tel que 

$$
f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \frac {f ^ {(n + 1)} (c)}{(n + 1) !} (b - a) ^ {n + 1}.
$$

## Remarques

1 . Le terme ${ \frac { f ^ { ( n + 1 ) } ( c ) } { ( n + 1 ) ! } } ( b - a ) ^ { n + 1 }$ est appelé reste de Taylor-Lagrange d 'ordre n de f en a. 

2. On retrouve pour la formule de Taylor-Lagrange d'ordre 0, la formule des accroissements finis. 

Exemple La formule de Taylor-Lagrange peut être utilisée pour établir certaines inégalités. Montrons par exemple que pour tout $x \in \mathbb { R } ^ { + }$ , on a 

$$
x - \frac {1}{2} x ^ {2} \leqslant \ln (1 + x) \leqslant x - \frac {1}{2} x ^ {2} + \frac {1}{3} x ^ {3}.
$$

On considère l'application $f : x \in \mathbb { R } ^ { + } \mapsto \ln ( x + 1 )$ . Cette application est de classe ${ \mathcal { C } } ^ { \infty }$ sur $\mathbb { R } ^ { + }$ car la fonction logarithme est de classe ${ \mathcal { C } } ^ { \infty }$ sur $[ 1 , + \infty [ .$ Appliquons la formule de Taylor-Lagrange à l'ordre 2 en prenant $b = x$ et $a = 0 : \mathrm { i l }$ existe un réel $c \in ] 0$ , x[ tel que 

$$
f (x) = f (0) + x f ^ {\prime} (0) + \frac {1}{2} x ^ {2} f ^ {\prime \prime} (0) + \frac {1}{6} x ^ {3} f ^ {(3)} (c) = x - \frac {1}{2} x ^ {2} + \frac {1}{3 (1 + c) ^ {3}} x ^ {3}.
$$

Puisque $x \in \mathbb { R } ^ { + }$ et que $c \in ] 0 , x [$ , la quantité $\frac { 1 } { 3 ( 1 + c ) ^ { 3 } } x ^ { 3 }$ est positive. On en déduit que 

$$
\ln (1 + x) \geqslant x - \frac {1}{2} x ^ {2}.
$$

Par ailleurs $1 + c \geqslant 1$ donc $\textstyle { \frac { 1 } { 3 ( 1 + c ) ^ { 3 } } } x ^ { 3 } \leqslant { \frac { 1 } { 3 } } x ^ { 3 }$ . On en déduit que 

$$
\ln (1 + x) \leqslant x - \frac {1}{2} x ^ {2} + \frac {1}{3} x ^ {3}.
$$

On notera l'intérêt de disposer de la formule de Taylor-Lagrange pour établir ces deux inégalités. L'alternative consistant à étudier les deux fonctions $x \mapsto \ln ( 1 + x ) \ - \textstyle { \left( x - { \frac { 1 } { 2 } } x ^ { 2 } \right) }$ et $x \mapsto \ln ( 1 + x ) - ( x - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 } + { \textstyle { \frac { 1 } { 3 } } } x ^ { 3 } )$ nécessite beaucoup plus de calculs. Notons par ailleurs que la diférence entre les deux fonctions polynomiales $P : x \mapsto x - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 }$ et $Q : x \mapsto x - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 } + { \textstyle { \frac { 1 } { 3 } } } x ^ { 3 }$ en $x \in \mathbb { R } ^ { + }$ valant ${ \scriptstyle { \frac { 1 } { 3 } } } x ^ { \bar { 3 } }$ , l'encadrement est surtout pertinent pour $x \in \left[ 0 , 1 \right]$ comme l'illustre le programme MAPLE suivant. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/4595e25711fc29f942871095322d97912366e9812fa00ae06de056ac5028c361.jpg)



EXERCICE 1 1 Montrer que pour tout $x \in [ 0 , \frac { \pi } { 2 } ]$ on a


$$
x - \frac {1}{6} x ^ {3} \leqslant \sin (x) \leqslant x - \frac {1}{6} x ^ {3} + \frac {1}{1 2 0} x ^ {5}.
$$

## Formule de Taylor-Maclaurin

Soient a un réel, h un réel strictement positif et j une fonction réelle de classe $\mathcal { C } ^ { n }$ sur $[ a , a + h ]$ admettant une dérivée d'ordre $( n + 1 )$ sur $\left| a , a + h \right|$ [. La formule de Taylor-Lagrange indique qu'il existe un réel $c \in \left] a , a + h \right[$ tel que 

$$
f (a + h) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} h ^ {k} + \frac {f ^ {(n + 1)} (c)}{(n + 1) !} h ^ {n + 1}.
$$

Le réel $c$ de l 'intervalle $\left| a , a + h \right| \mathbf { s } ^ { \prime } \mathrm { e c r i t }$ de manière unique sous la forme $c = a + \theta h$ où $\theta \in ] 0 , 1 [$ . Ainsi , il existe un réel $\theta \in ] 0 , 1 [$ tel que 

$$
f (a + h) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} h ^ {k} + \frac {f ^ {(n + 1)} (a + \theta h)}{(n + 1) !} h ^ {n + 1}.
$$

Cette relation porte traditionnellement le nom de formule de Taylor-Maclaurin avec reste de Lagrange . On a une relation analogue dans le cas où $h \in \mathbb { R } _ { - } ^ { * }$ 

Exemple Soient a un réel, h un réel strictement positif et $p$ un entier naturel. En appliquant la formule de Taylor-Maclaurin à l'ordre p à la fonction polynomiale $f : x \mapsto x ^ { p }$ , on obtient 

$$
f (a + h) = (a + h) ^ {p} = \sum_ {k = 0} ^ {p} \frac {h ^ {k}}{k !} f ^ {(k)} (a).
$$

On remarquera que la dérivée $( p + 1 )$ -ième de $f$ est l'application nulle et que pour tout entier k compris entre 0 et $p$ on a 

$$
f ^ {(k)} (a) = p (p - 1) \dots (p - (k - 1)) a ^ {p - k}.
$$

On en déduit que 

$$
(a + h) ^ {p} = \sum_ {k = 0} ^ {p} \left(p (p - 1) \dots (p - (k - 1)) a ^ {p - k} \frac {h ^ {k}}{k !}\right) = \sum_ {k = 0} ^ {p} \binom {p} {k} a ^ {p - k} h ^ {k}.
$$

On retrouve la formule du binôme de Newton. 

## 16.5 Applications de la formule de Taylor-Lagrange

## 16.5.1 Approximation polynomiale

Soient I un intervalle et f une application de I dans lR de classe ${ \mathcal { C } } ^ { n }$ sur I qui admet une dérivée $( n + 1 ) ^ { \mathsf { e } }$ sur I. Pour $a \ \in \ I ,$ , considérons la fonction polynomiale $p$ définie sur lR par 

$$
p (x) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (x - a) ^ {k}.
$$

On vérifie sans peine que pour tout $k \in \mathbb N$ avec $0 \leqslant k \leqslant n$ on a $p ^ { ( k ) } ( a ) = f ^ { ( k ) } ( a )$ On peut donc $\mathbf { s } ^ { \prime }$ attendre à ce que pour n assez grand, la fonction polynomiale p constitue une bonne approximation de la fonction $f$ dans un voisinage de a. La précision de cette approximation est donnée par la formule de Taylor-Lagrange qui nous indique qu'il existe un réel c compris entre a et x tel que 

$$
f (x) = p (x) + \frac {f ^ {n + 1} (c)}{(n + 1) !} (x - a) ^ {n + 1}.
$$

Supposons que la dérivée $( n + 1 ) { \mathrm { - i e m e } }$ de $f$ sur l'intervalle I soit bornée par le réel positif lvl, i.e. supposons que 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall x \in I \qquad | f ^ {n + 1} (x) | \leqslant M.
$$

Dans ce cas, l'erreur dans l'approximation de $f$ par p en $x \in I$ est majorée par 

$$
\frac {| x - a | ^ {n + 1}}{(n + 1) !} M.
$$

Cette quantité est appelée la borne d 'erreur absolue. Cette erreur est petite si M $\mathrm { n ^ { \prime } }$ est pas trop grand et si a contrario n est choisi sufisamment grand. À titre d'exemple, considérons la fonction sinus sur l'intervalle $[ 0 , 1 ]$ . On vérifie par récurrence que 

$$
\forall n \in \mathbb {N} ^ {*} \quad \forall x \in \mathbb {R} \quad f ^ {(n + 1)} (x) = \sin (x + (n + 1) \frac {\pi}{2}).
$$

Prenons n = 4. La fonction sinus est approchée par la fonction polynomiale 

$$
p (x) = x - \frac {x ^ {3}}{3 !}
$$

avec une erreur qui est en tout point x plus petite que $x ^ { 5 } / 5 ! .$ . Il s ' agit là d'une majoration de l'erreur ; l'erreur en un point donné peut être beaucoup plus petite que l'estimation donnée par la borne d'erreur absolue. 

```txt
> n:=4:
> f:=x-> sin(x):
> p:= x-> convert(taylor(f(x),x=0,n),polynom):
> p(X); 
```

$$
X - \frac {1}{6} X ^ {3}
$$

```txt
> berr:= x-> x^(n+1)/(n+1) ! : 
```

```javascript
> plot([berr(x), abs(f(x) - p(x))], x = 0..Pi); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/1669d114e9ba170f1d299079ccb3f2acf6ac5aa8b043aa224828217499b7b206.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/17e497a1245cae355834f3cdabf80acf625ff4f027a58a8b64bbd3fc80e2d9b9.jpg)



La figure de gauche représente la fonction sinus et fe polynôme de Taylor sur l'intervalle [O, 7r . La figure de droite représente la borne absolue d'erreur ${ \frac { ( x - a ) ^ { n + 1 } } { ( n + 1 ) ! } } ~ M$ (tracé supérieur) et l'erreur efective (tracé inférieur) .


On remarquera que pour une valeur de n fixée, l'approximation devient moins bonne lorsque la distance entre les réels x et a croit car le terme $( x - a ) ^ { n + 1 }$ devient prédominant. C 'est ce que l 'on observe avec l'approximation de la fonction sinus sur l 'intervalle $[ 0 , \pi ]$ 

## 16.5.2 Position d'une courbe par rapport à sa tangente en un point

Soient I un intervalle ouvert, f une fonction de classe ${ \mathcal { C } } ^ { \infty }$ sur I et $x _ { 0 } \in I .$ On note A le point de coordonnées $( x _ { 0 } , f ( x _ { 0 } ) )$ . Au point A, la représentatio<sup>n</sup> graphique r de $f$ admet pour tangente la droite V d'équation 

$$
y = f (x _ {0}) + f ^ {\prime} (x _ {0}) (x - x _ {0}).
$$

On cherche à préciser la position de la représentation graphique de $f$ par rapport à la droite $\mathcal { D }$ au voisinage de ce point . Pour cela il faut connaître le signe de 

$$
u (x) = f (x) - \left(f (x _ {0}) + f ^ {\prime} (x _ {0}) (x - x _ {0})\right)
$$

lorsque x est proche de $x _ { 0 }$ . 

Soit $\nu = \operatorname* { m i n } \left\{ k \geqslant 2 \mid f ^ { ( k ) } ( x _ { 0 } ) \neq 0 \right\}$ . La formule de Taylor-Lagrange à l'ordre $\nu - 1$ en $x _ { 0 }$ indique qu'il existe un réel $c _ { x }$ dans l 'intervalle ouvert d'extrémités $x _ { 0 }$ et x tel que 

$$
f (x) = f (x _ {0}) + f ^ {\prime} (x _ {0}) (x - x _ {0}) + \frac {f ^ {(\nu)} (c _ {x})}{\nu !} (x - x _ {0}) ^ {\nu}.
$$

On a donc 

$$
u (x) = \frac {f ^ {(\nu)} (c _ {x})}{\nu !} (x - x _ {0}) ^ {\nu}.
$$

On détermine aisément le signe de $( x - x _ { 0 } ) ^ { \nu }$ en fonction de la parité de v. Par ailleurs 

$$
\lim _ {x \to x _ {0}} \frac {f ^ {(\nu)} (c _ {x})}{\nu !} = \frac {f ^ {(\nu)} (x _ {0})}{\nu !}
$$

et $f ^ { ( \nu ) } ( x _ { 0 } ) / \nu ! \neq 0$ donc on peut trouver un voisinage de $x _ { 0 }$ sur lequel la quantité $f ^ { ( \nu ) } ( c _ { x } )$ $x _ { 0 }$ $\dot { f } ^ { ( \nu ) } ( c _ { x } )$ est d u même signe que $f ^ { ( \nu ) } ( x _ { 0 } )$ 

Cela nous donne 4 possibilités pour le signe de u en fonction de la parité de v et du signe de $f ^ { ( \nu ) } ( x _ { 0 } )$ 

t> Supposons que v est pair. On a alors $( x - x _ { 0 } ) ^ { \nu } \geqslant 0$ 

1 . Si $f ^ { ( \nu ) } ( x _ { 0 } ) > 0 _ { ; }$ , alors $u \geqslant 0$ et la représentation graphique r reste, au voisinage de A, au-dessus de sa tangente en $A ,$ , voir la figure 9. 

2. Si $f ^ { ( \nu ) } ( x _ { 0 } ) < 0$ , alors $u \leqslant 0$ et la représentation graphique r reste, au voisinage de A, au-dessous de sa tangente en A, voir la figure 10. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/474f659e287da00d18ba6bf7a4b49a1cda4101653f2b5a74b081e81ffd2f23df.jpg)



Fig. 9 Cas v pair et $f ^ { ( \nu ) } ( x _ { 0 } ) > 0 .$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/76b31834014286bf6899e9d8946115a7f01093afa5a0ff2e15a6b1eaa0c1f0d8.jpg)



Fig. 10 Cas v pair et $f ^ { ( \nu ) } ( x _ { 0 } ) < 0 .$


r> Supposons que v est impair. Dans ce cas $( x - x _ { 0 } ) ^ { \nu }$ change de signe en $x _ { 0 } .$ 1. Si $f ^ { ( \nu ) } ( x _ { 0 } ) > 0 ,$ alors $u > 0$ si $x > x _ { 0 }$ et $u < 0$ si $x < x _ { 0 }$ . La représentatio<sub>n</sub> graphique r est au-dessous de sa tangente en A pour $x < x _ { 0 }$ et au-dessus de sa tangente en A pour $x > x _ { 0 }$ , voir la figure 1 1 . 

2 . Si $f ^ { ( \nu ) } ( x _ { 0 } ) < 0 ,$ alors $u < 0$ si $x > x _ { 0 }$ et $u > 0$ si $x < x _ { 0 }$ . La représentation graphique r est au-dessus de sa tangente en A pour $x < x _ { 0 }$ et au-dessous de sa tangente en A pour $x > x _ { 0 }$ , voir la figure 1 2 . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/5d2fcf3b8c544ad4b301bad7fb002208b37e4ad82d3557f1057308e0a425789e.jpg)



Fig. 11 Cas v impair et $f ^ { ( \nu ) } ( x _ { 0 } ) > 0 .$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/f0f9253e6209f594371c7e1ad15ffba8372b00d4e16a85edf85b038c8bdd9dff.jpg)



Fig. 12 Cas v impair et $f ^ { ( \nu ) } ( x _ { 0 } ) < 0$


## Exemples

1. Considérons la fonction sinus hyperbolique et $x _ { 0 } = 0 .$ . On a $\nu = 3$ car la fonction sinus hyperbolique admet en 0 pour dérivée ch $( 0 ) = 1$ , pour dérivée seconde sh $( 0 ) = 0$ et pour dérivée troisième ch $( 0 ) = 1$ . La tangente en 0 a pour équation $y = x$ . On est donc dans la situation correspondant au troisième cas : la représentation graphique de la fonction sinus hyperbolique est au-dessous de sa tangente à l'origine pour les valeurs négatives de x et au-dessus de sa tangente à l'origine pour les valeurs positives de x. 

2 . Considérons la fonction $f : x \mapsto ( x - 1 ) \mathrm { e } ^ { x } \mathrm { e t } x _ { 0 } = 1 . \mathrm { O n } \mathrm { ~ a ~ } f ( 1 ) = 0 , f ^ { \prime } ( 1 ) = \mathrm { e }$ et $f ^ { \prime \prime } ( 1 ) = 2 \mathrm { e }$ . La tangente à la représentation graphique de f au point (1,0) a donc pour équation $y = \mathbf { e } x - \mathbf { e }$ et on est dans la situation correspondant au premier cas $( \nu = 2 )$ . La représentation graphique de f reste au voisinage de $A = ( 0 , 1 )$ au-dessus de sa tangente. 

Le programme MAPLE suivant illustre la situation correspondant aux deux exemples traités. En modifiant l'expression de la fonction ou la valeur de xO, on pourra aisément explorer d'autres exemples 

```txt
> plot([sinh(x),x],x=-2..2); # Premier exemple
# Le second exemple traité automatiquement
> f:=x-(x-1)*exp(x): # la fonction
> f1:=unapply(diff(f(x),x),x); # sa dérivée
> x0:=1: # le point x0
> t:=x->f(x0)+(x-x0)*f1(x0): # la tangente en x0
> plot([f(x),t(x)],x=-2..2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/449152bf515ea26970003d0a702b96bd31f31b34ff76120aeff2d89d96d43d5a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/6ffcb4b2dd4e852216d3daa513dcda5e9284f7e5ac8a6fcc497be0fbcaf55e6e.jpg)



16.6 Exercices de synthèse


EXERCICE 12 Pour $n \in \mathbb { N }$ , on considère l 'application $f _ { n }$ définie sur � par 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} x ^ {n} \sin (1 / x) & s i x \neq 0 \\ 0 & s i x = 0 \end{array} \right.
$$

Étudier selon la valeur de $n \in \{ 0 , 1 , 2 , 3 \}$ la continuité et la dérivabilité des applications $f _ { n }$ sur R Pour quelle{s) valeur(s) den l 'application $f _ { n }$ est- elle de classe $\mathcal { C } ^ { 1 }$ 

EXERCICE 13 Soit f une application dérivable sur ] O , 1 [ telle que $f ( 0 ) = 0$ et $f ( 1 ) = 1$ et admettant une dérivée à droite nulle en 0 et une dérivée à gauche nulle en 1 . On souhaite montrer que cette application admet un point fixe dans l'intervalle $] 0 , 1 [ \textit { c } ^ { \prime } e s t - \dot { a } - d i r e$ montrer qu 'il existe $\alpha \in ] 0 , 1 [$ tel que $f ( \alpha ) = \alpha$ 

1 - Donner un exemple de fonction vérifiant les hypothèses de cet exercice. 

2 - Soit g l 'application définie sur J O , 1 [ par 

$$
g (x) = \frac {f (x)}{x} - \frac {f (x) - 1}{x - 1}.
$$

Calculer $\scriptstyle \operatorname* { l i m } _ { x \to 0 ^ { + } } g ( x )$ et $\scriptstyle \operatorname* { l i m } _ { x \to 1 ^ { - } } g ( x )$ ; en déduire que g est prolongeable par continuité sur [ü , 1 ] . 

3 - Montrer qu 'il existe $\alpha \in ] 0 , 1 [$ tel que 

$$
\frac {f (\alpha)}{\alpha} = \frac {f (\alpha) - 1}{\alpha - 1}.
$$

En déduire que $f ( \alpha ) = \alpha$ 

4 - Montrer qu 'il n'y a pas nécessairement unicité du point fixe en donnant un <sup>e</sup>xemple de fonction vérifiant les hypothèses de cet exercice et possédant deux points fixes (on pourra s 'intéresser aux fonctions polynomiales). 

EXERCICE 14 Méthode de la fausse position. 

On s'intéresse à la fonction 'ljJ définie par $\psi ( x ) = ( 1 + x ) + \arctan ( x )$ 

$\textit { 1 - a } )$ Donner le tableau de variation de la fonction 'ljJ (en indiquant toute<sub>s</sub> <sub>les</sub> limites utiles). 

b} En déduire qu'il existe un unique réel $\zeta \in ] - 1 , 0 [$ tel que $\psi ( \zeta ) = 0$ 

2 - Déterminer les asymptotes de $\phi$ et tracer la représentation graphique de <sub>la</sub> fonction $\psi$ . 

Dan s la suite du problème, on étudie une méthode permet tant de calculer <sub>une</sub> valeur approchée du réel $\zeta .$ 

Soit f une fonction de classe $\mathcal { C } ^ { 2 }$ sur $[ a , b ]$ vérifiant les conditions suivante<sub>s</sub> <sub>:</sub> $f ( a ) < 0 , f ( b ) > 0$ et pour tout réel $x \in [ a , b ] \ f ^ { \prime } ( x ) > 0$ et $f ^ { \prime \prime } ( x ) > 0$ 

- Montrer qu'il existe un unique rée $c \in \left| a , b \right|$ tel que $f ( c ) = 0$ 

Soi t $p _ { 0 }$ la fonction polynomiale de degré 1 définie par $p _ { 0 } ( a ) \ = \ f ( a )$ et $p _ { 0 } ( b ) = f ( b )$ . On désigne par $c _ { 1 }$ l 'unique réel vérifiant $p _ { 0 } ( c _ { 1 } ) = 0$ et on considèr<sub>e</sub> l 'application $g = f - p _ { 0 }$ 

$4 - a )$ Montrer que $g ^ { \prime \prime } ( x ) > 0$ pour tout $x \in [ a , b ]$ . En déduire que g ne s'annule pas sur $] a , b [$ (on pourra utiliser un raisonnement par l'absurde et le théorème de Rolle}. 

b} Montrer qu'il existe $x _ { 0 } \in \left| a , b \right|$ tel que $g ^ { \prime } ( x _ { 0 } ) = 0$ . En déduire que g est négative sur [a , b] (on pourra utiliser la formule de Taylor-Lagrange). 

c} Montrer que $p _ { 0 } ( c ) > 0$ et conclure que le réel $c _ { 1 }$ vérifie : $a < c _ { 1 } < c .$ 

On considère la suite $( c _ { n } ) _ { n \in \mathbb { N } ^ { \ast } }$ définie à partir de $c _ { 1 }$ par récurrence de la manière suivante. $O n$ note ${ \mathfrak { p } } _ { n }$ l 'unique fonction polynomiale de degré 1 telle que 

$$
p _ {n} (c _ {n}) = f (c _ {n}), \quad p _ {n} (b) = f (b).
$$

On définit $c _ { n + 1 }$ par $p _ { n } ( c _ { n + 1 } ) = 0$ . On admet que l 'on a $: a < c _ { n + 1 } < c .$ 

$5 \textmd { - } \em a \text)$ Donner l'expression de $p _ { n }$ en fonction de $c _ { n } , b , f ( c _ { n } ) , f ( b )$ 

b} En déduire que $c _ { n + 1 }$ e s t lié ${ \dot { a } } c _ { n }$ par une relation de la forme $c _ { n + 1 } = \phi ( c _ { n } )$ où $\phi$ est une fonction de lR dans lR que l'on explicitera. 

6 - Démontrer que la suite $( c _ { n } ) _ { n \in \mathbb { N } }$ * est strictement croissante. 

- Montrer que la suite $( c _ { n } ) _ { n \in \mathbb { N } ^ { * } }$ converge vers c . 

8 - Dans le cas particulier o ù la fonction f est la fonction 'ljJ étudiée <sup>à</sup> la question 1 $\left( e t \ c = \zeta \right)$ , tracer sur un m€me dessin la représentation graphique de la fonction 'ljJ sur l'intervalle $[ - 1 , 0 ]$ ainsi que les représentations graphiques des polynômes $p _ { 0 } , p _ { 1 }$ qui lui sont associés et placer les points $c _ { 1 } , c _ { 2 }$ 

La méthode de calcul d 'une solution de l 'équation $f ( x ) = 0$ étudiée ici est connue sous le nom de «méthode de la fausse position». Pour simplifier l'étude on a supposé que la fonction f était convexe mais la méthode peut s'utiliser avec des fonctions n 'ayant pas cette propriété. 

## 16. 7 Solution des exercices

## Solution de l'exercice 1

Pour tout $h \in \mathbb { R } ^ { \ast }$ , on a 

$$
\begin{array}{r l} \Delta_ {x _ {0}} (h) & = \frac {\cos (x _ {0} + h) - \cos (x _ {0})}{h} = \frac {\cos (x _ {0}) \cos (h) - \sin (x _ {0}) \sin (h) - \cos (x _ {0})}{h} \\ & = - \sin (x _ {0}) \frac {\sin (h)}{h} + \cos (x _ {0}) \frac {\cos (h) - 1}{h}. \end{array}
$$

Or $\sin ( h ) \ \underset { 0 } { \sim } \ h$ et cos $( h ) - 1 \mathbf { \Sigma } _ { \widetilde { 0 } } \mathbf { \Sigma } - \frac { 1 } { 2 } h ^ { 2 }$ , d'où 

$$
\lim _ {h \to 0} \frac {\sin (h)}{h} = 1 \quad \text { et } \quad \lim _ {h \to 0} \frac {\cos (h) - 1}{h} = \lim _ {h \to 0} h \frac {\cos (h) - 1}{h ^ {2}} = 0.
$$

On a donc 

$$
\lim _ {h \to 0} \Delta_ {x _ {0}} (h) = - \sin (x _ {0}).
$$

Solution de l'exercice 2 

1 - Il ne faut pas répondre $f ^ { \prime } ( x _ { 0 } )$ car 

$$
f ^ {\prime} (x _ {0}) = \lim _ {h \to 0} \frac {f (x _ {0} + h) - f (x _ {0})}{h}.
$$

Cela ressemble à la limite proposée (on va d'ailleurs utiliser ce résultat) , mais ce n'est pas la limite de la même quantité ! Pour tout $h \in \mathbb { R } ^ { * }$ tel que $x _ { 0 } + h \in I$ et $x _ { 0 } + h ^ { 2 } \in I$ on a 

$$
\begin{array}{r} \frac {f (x _ {0} + h ^ {2}) - f (x _ {0} + h)}{h} = \frac {\left(f (x _ {0} + h ^ {2}) - f (x _ {0})\right) - \left(f (x _ {0} + h) - f (x _ {0})\right)}{h} \\ = h \frac {f (x _ {0} + h ^ {2}) - f (x _ {0})}{h ^ {2}} - \frac {f (x _ {0} + h) - f (x _ {0})}{h} \end{array}
$$

Le second terme du membre de droite tend vers $f ^ { \prime } ( x _ { 0 } )$ . Par ailleurs, en efectuant le changement de variable ${ \ v O } ^ { ( 3 0 ) } ~ \delta = h ^ { 2 }$ , on obtient 

$$
\lim _ {h \to 0} \frac {f (x _ {0} + h ^ {2}) - f (x _ {0})}{h ^ {2}} = \lim _ {\delta \to 0} \frac {f (x _ {0} + \delta) - f (x _ {0})}{\delta} = f ^ {\prime} (x _ {0})
$$

et par conséquent 

$$
\lim _ {h \to 0} h \frac {f (x _ {0} + h ^ {2}) - f (x _ {0})}{h ^ {2}} = 0.
$$

On en déduit que 

$$
\lim _ {h \to 0} \frac {f (x _ {0} + h ^ {2}) - f (x _ {0} + h)}{h} = - f ^ {\prime} (x _ {0}).
$$

2 - Pour tout $h \in \mathbb { R } ^ { * }$ tel que $x _ { 0 } + h \in I$ on a 

$$
\begin{array}{r l} \frac {f (x _ {0} + h) - f (x _ {0} - h)}{2 h} & = \frac {(f (x _ {0} + h) - f (x _ {0})) - (f (x _ {0} - h) - f (x _ {0}))}{2 h} \\ & = \frac {1}{2} \frac {f (x _ {0} + h) - f (x _ {0})}{h} - \frac {1}{2} \frac {f (x _ {0} - h) - f (x _ {0})}{h}. \end{array}
$$

En efectuant le changement de variable $\delta = - h ,$ , on obtient 

$$
\begin{array}{r l} \lim _ {h \to 0} \frac {f (x _ {0} - h) - f (x _ {0})}{h} & = \lim _ {\delta \to 0} \frac {f (x _ {0} + \delta) - f (x _ {0})}{- \delta} \\ & = - \lim _ {\delta \to 0} \frac {f (x _ {0} + \delta) - f (x _ {0})}{\delta} = - f ^ {\prime} (x _ {0}). \end{array}
$$

On en déduit que 

$$
\lim _ {h \to 0} \frac {f (x _ {0} + h) - f (x _ {0} - h)}{2 h} = \frac {1}{2} f ^ {\prime} (x _ {0}) + \frac {1}{2} f ^ {\prime} (x _ {0}) = f ^ {\prime} (x _ {0}).
$$

Lorsque la quantité 

$$
\Lambda (h) = \frac {f (x _ {0} + h) - f (x _ {0} - h)}{2 h}
$$

admet une limite quand tend vers 0 on dit que f admet pour dérivée sy métrique en $x _ { 0 }$ le réel f. On vient de montrer que si une application f est dérivable en $x _ { 0 }$ elle admet une dérivée symétrique en $x _ { 0 }$ qui vaut $f ^ { \prime } ( x _ { 0 } )$ La réciproque est fausse : une application peut admettre une dérivée symé- trique en x0 sans être dérivable en x0 . C 'est le cas de la fonction g définie par $\begin{array} { r } { g ( x ) = x \sin { \frac { 1 } { x } } } \end{array}$ pour $x \in \mathbb { R } ^ { * }$ et $g ( 0 ) = 0$ qui n'est pas dérivable en 0 mais qui admet une dérivée symétrique en 0 qui vaut O. 

## Solution de l'exercice 3

- D 'après la définition 2 p . 663, la fonction logarithme est dérivable en 1, de dérivée égale à 1. On déduit de la définition 16.1 que 

$$
\lim _ {h \to 0} \frac {\ln (h + 1)}{h} = \lim _ {h \to 0} \frac {\ln (h + 1) - \ln (1)}{h - 0} = 1.
$$

2 - D'après la proposition 14.5 p . 668, la fonction exponentielle est dérivable en $0 ,$ de dérivée égale à 1 . On déduit de la définition 1 6 . 1 que 

$$
\lim _ {h \to 0} \frac {\mathrm{e} ^ {h} - 1}{h} = \lim _ {h \to 0} \frac {\mathrm{e} ^ {h} - \mathrm{e} ^ {0}}{h - 0} = 1.
$$

## Solution de l'exercice 4

1 - La fonction $f _ { 1 }$ est définie sur $] - 1 , + \infty [ .$ . Elle est obtenue par la compositi<sup>on</sup> d'applications suivante : 

$$
x \in ] - 1, + \infty [ \quad \longmapsto \quad y = \sqrt {x + 1} \in ] 0, + \infty [ \quad \longmapsto \quad \ln (y) = \ln (\sqrt {x + 1}).
$$

Ces applications étant dérivables sur les ensembles indiqués, l'application $f _ { 1 }$ est donc dérivable sur $] - 1 , + \infty [$ . En utilisant la formule de dérivation composée, on obtient pour tout $x \in ] - 1 , + \infty [$ 

$$
f _ {1} ^ {\prime} (x) = (\sqrt {x + 1}) ^ {\prime} \frac {1}{\sqrt {x + 1}} = \frac {1}{2 \sqrt {x + 1}} \frac {1}{\sqrt {x + 1}} = \frac {1}{2 (x + 1)}.
$$

2 - La fonction $f _ { 2 }$ est définie sur R Elle est obtenue par la composition d'applications suivante : 

$$
x \in \mathbb {R} \quad \longmapsto \quad y = \sqrt {x ^ {2} + 1} \in ] 1, + \infty [ \quad \longmapsto \quad \exp (y) = \exp (\sqrt {x ^ {2} + 1}).
$$

Ces applications étant dérivables sur les ensembles indiqués, l'application $f _ { 2 }$ est donc dérivable sur R En utilisant la formule de dérivation composée, on obtient pour tout $x \in \mathbb { R }$ 

$$
\begin{array}{c} {f _ {2} ^ {\prime} (x) = (\sqrt {x ^ {2} + 1}) ^ {\prime} \exp (\sqrt {x ^ {2} + 1}) = \frac {2 x}{2 \sqrt {x ^ {2} + 1}} \exp (\sqrt {x ^ {2} + 1})} \\ {= \frac {x}{\sqrt {x ^ {2} + 1}} \exp (\sqrt {x ^ {2} + 1}).} \end{array}
$$

3 - La fonction $f _ { 3 }$ est définie sur R Elle est obtenue par produit de l'application identité avec la composée d'applications suivante : 

$$
x \in \mathbb {R} \quad \longmapsto \quad y = x \ln (2) \in \mathbb {R} \quad \longmapsto \quad \exp (y) = \exp (x \ln (2)) = 2 ^ {x}.
$$

Ces applications étant dérivables sur les ensembles indiqués, la composée est donc dérivable sur lR et l'application $f _ { 3 }$ est dérivable sur lR en tant que produit d'applications dérivables sur R En utilisant la formule de dérivation d'un produit, on obtient pour tout $x \in \mathbb { R }$ 

$$
f _ {3} ^ {\prime} (x) = 2 ^ {x} + x \ln (2) \exp (x \ln (2)) = (1 + x \ln (2)) 2 ^ {x}.
$$

4 - La fonction arc-tangente est définie sur R La fonction $f _ { 4 }$ est donc définie pour tout $x \in \mathbb { R } ^ { \ast }$ tel que $1 - x ^ { 2 }$ , c'est-à-dire sur $[ - 1 , 0 [ \cup ] 0 , 1 ]$ . La fonction racine carrée est dérivable sur $\mathbb { R } _ { + } ^ { * }$ ce qui implique que $x \mapsto { \sqrt { 1 - x ^ { 2 } } }$ est dérivable sur ] - 1, 1 [. Comme la fonction arc-tangente est dérivable sur l'application $f _ { 4 }$ est dérivable sur ] - 1 , 0 [ U ] O , 1 [. L'application $\textstyle \psi : x \in ] - 1 , 0 [ \cup ] 0 , 1 [ \mapsto { \frac { \sqrt { 1 - x ^ { 2 } } } { x } }$ est dérivable et pour $x \in ] - 1 , 0 [ \cup ] 0 , 1 [ ,$ , on a 

$$
\begin{array}{c} \psi^ {\prime} (x) = \frac {1}{x ^ {2}} \left(x \left(\sqrt {1 - x ^ {2}}\right) ^ {\prime} - \sqrt {1 - x ^ {2}}\right) \\ = - \frac {1}{x ^ {2}} \left(\frac {x ^ {2}}{\sqrt {1 - x ^ {2}}} + \sqrt {1 - x ^ {2}}\right) = - \frac {1}{x ^ {2} \sqrt {1 - x ^ {2}}}. \end{array}
$$

Puisque $f _ { 4 } = \arctan \circ \psi$ , d'après la proposition 1 6 . 4 , pour $x \in ] - 1 , 0 [ \cup ] 0 , 1 [$ on a 

$$
f _ {4} ^ {\prime} (x) = \psi^ {\prime} (x) \arctan^ {\prime} (\psi (x)) = - \frac {1}{x ^ {2} \sqrt {1 - x ^ {2}}} \frac {1}{1 + \psi^ {2} (x)} = - \frac {1}{\sqrt {1 - x ^ {2}}}.
$$

L'application $f _ { 4 }$ n 'est pas prolongeable par continuité en 0 car 

$$
\lim _ {x \to 0 ^ {+}} f _ {4} (x) = \frac {\pi}{2} \qquad \text { et } \qquad \lim _ {x \to 0 ^ {-}} f _ {4} (x) = - \frac {\pi}{2}.
$$

En vertu de la proposition 16.2 p. 751, ou plus exactement de sa contraposé<sub>e</sub> l'application $f _ { 4 }$ ne peut pas être dérivable en O. 

$5 \mathrm { ~ - ~ } \mathrm { L e }$ réel $f _ { 5 } ( x ) = ( \cos ( x ) ) ^ { \frac { 1 } { x } } = \exp \left( { \textstyle { \frac { 1 } { x } } } \ln ( \cos ( x ) ) \right)$ est défini pour $x \neq 0$ tel que $\cos ( x ) > 0 , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } { - } { \dot { \mathrm { a } } - } { \mathrm { d i r e } }$ pour x appartenant à l'ensemble 

$$
\mathcal {D} = \left. \right] - \frac {\pi}{2}, 0 [ \cup ] 0, \frac {\pi}{2} [ \cup \left(\bigcup_ {k \in \mathbb {Z} ^ {*}} \right\rbrack - \frac {\pi}{2} + 2 k \pi , \frac {\pi}{2} + 2 k \pi [).
$$

La fonction cosinus est dérivable sur V à valeurs dans ]O, 1] et la fonction logarithme est dérivable sur à valeurs dans fi!.<sup>-</sup> . La fonction $x \mapsto \ln ( \cos ( x ) )$ est donc dérivable sur $\mathcal { D } .$ . De plus, la fonction $\begin{array} { r } { x \mapsto \frac { 1 } { x } } \end{array}$ est dérivable sur V donc la fonction $\begin{array} { r } { x \mapsto \frac { 1 } { x } } \end{array}$ ln(cos(x ) ) est dérivable sur V en tant que produit de deux fonctions dérivables sur $\mathcal { D }$ . Enfin, comme la fonction exponentielle est dérivable sur fi!., on peut en conclure que la fonction $f _ { 5 }$ est dérivable sur $\mathcal { D } .$ . Pour tout $x \in { \mathcal { D } } _ { i }$ , on a 

$$
\begin{array}{r} f _ {5} ^ {\prime} (x) = \left(\frac {1}{x} \ln (\cos (x))\right) ^ {\prime} \exp \left(\frac {1}{x} \ln (\cos (x))\right) \\ = - \left(\frac {1}{x ^ {2}} \ln (\cos (x)) + \frac {1}{x} \tan (x)\right) f _ {5} (x). \end{array}
$$

## Solution de l'exercice 5

Soit f une application dérivable sur fi!. et périodique ; il existe $T \in \mathbb { R } _ { + } ^ { * }$ tel que 

$$
\forall x \in \mathbb {R} \quad f (x + T) = f (x).
$$

Considérons l'application $g \ : \ x \ \in \ \mathbb { R } \ \mapsto \ f ( x + T )$ . Puisque l'application $x \in \mathbb { R } \mapsto x + T$ est dérivable sur fi!., on peut afirmer d'après la proposition 16.4 que g est dérivable sur fi!. et 

$$
\forall x \in \mathbb {R} \quad g ^ {\prime} (x) = (x + T) ^ {\prime} f ^ {\prime} (x + T) = f ^ {\prime} (x + T).
$$

Puisque $f$ est périodique, on a $g ( x ) = f ( x )$ pour tout $x \in \mathbb { R }$ , autrement dit, les deux applications $f$ et g sont égales. Ceci implique que leurs dérivées sont elles aussi égales ; on a donc pour tout $x \in \mathbb { R }$ 

$$
f ^ {\prime} (x) = f ^ {\prime} (x + T).
$$

On en conclut que $f ^ { \prime }$ est une application périodique. 

## Solution de l'exercice 6

Soient $f _ { 1 } : x \in \mathbb { R } \mapsto x ^ { n }$ et $f _ { 2 } : x \in \mathbb { R } \mapsto ( 1 + 2 x ) ^ { n }$ . Pour tout entier k $0 \leqslant k \leqslant n$ , les applications $f _ { 1 }$ et $f _ { 2 }$ admettent pour dérivées k-ième en $x \in \mathbb { R }$ 

$$
f _ {1} ^ {(k)} (x) = n (n - 1) \dots (n - k + 1) x ^ {n - k} = \frac {n !}{(n - k) !} x ^ {n - k},
$$

$$
f _ {2} ^ {(k)} (x) = 2 ^ {k} n (n - 1) \dots (n - k + 1) (1 + 2 x) ^ {n - k} = 2 ^ {k} \frac {n !}{(n - k) !} (1 + 2 x) ^ {n - k}.
$$

Puisque $f = f _ { 1 } \times f _ { 2 } ,$ on en déduit d'après la formule de Leibniz que 

$$
\begin{array}{l} f ^ {(n)} (x) = \sum_ {k = 0} ^ {n} \binom {n} {k} f _ {1} ^ {(n - k)} (x) f _ {2} ^ {(k)} (x) \\ = \sum_ {k = 0} ^ {n} \binom {n} {k} \frac {n !}{k !} x ^ {k} 2 ^ {k} \frac {n !}{(n - k) !} (1 + 2 x) ^ {n - k} \\ = \sum_ {k = 0} ^ {n} 2 ^ {n} n! \binom {n} {k} ^ {2} x ^ {k} (1 + 2 x) ^ {n - k}. \end{array}
$$

La relation est établie. 

## Solution de l'exercice 7

Désignons par $a _ { i } , i = 1 , \ldots , n$ les n racines distinctes de P que l 'on ordonne de la manière suivante : 

$$
a _ {1} <   a _ {2} <   \dots <   a _ {n - 1} <   a _ {n}.
$$

Considérons la fonction po nomiale $\widetilde { P }$ associée à P. Pour tout $i \in \mathbb N$ avec $1 \leqslant i \leqslant n - 1$ , l'application $\widetilde { P }$ est continue sur l 'intervalle $\left[ a _ { i } , a _ { i + 1 } \right]$ et dérivable sur l'intervalle $\ ] a _ { i } , a _ { i + 1 } [ .$ . De plus $\widetilde P ( a _ { i } ) = \widetilde P ( a _ { i + 1 } ) = 0$ . D'après le théorème de Rolle, il existe un réel $\alpha _ { i } \in ] a _ { i } , a _ { i + 1 } [$ tel que $\widetilde { P } ^ { \prime } ( \alpha _ { i } ) = 0$ . Le réel $\alpha _ { i }$ est par conséquent une racine de $P ^ { \prime }$ . On en déduit que le polynôme $P$ possède au moins $n - 1$ racines réelles et que ces racines sont séparées par les racines de $P$ : 

$$
a _ {1} <   \alpha_ {1} <   a _ {2} <   \alpha_ {2} <   \dots <   \alpha_ {n - 2} <   a _ {n - 1} <   \alpha_ {n - 1} <   a _ {n}.
$$

On peut illustrer cette propriété en considérant les polynômes de Legendre qu sont définis par récurrence 

$$
P _ {0} = 1, \quad P _ {1} = X \quad \text {et pour} k \in \mathbb {N} ^ {*} \quad P _ {k + 1} = \frac {2 k + 1}{k + 1} X P _ {k} - \frac {k}{k + 1} P _ {k - 1}.
$$

Le programme MAPLE suivant calcule le $( N + 1 ) ^ { \mathfrak { e } }$ polynôme de Legendre et en donne sa représentation graphique ainsi que celle de son polynôme dérivé. 

> P[0]:=1: P[1]:=x:
> N:=5:
> for k from 1 to N do
    P[k+1]:= (2*k+1)/(k+1)*x*P[k] - k/(k+1)*P[k-1]:
    od:
> simplify(P[N+1]); $\frac{231}{16} x^6 - \frac{315}{16} x^4 + \frac{105}{16} x^2 - \frac{5}{16}$ > plot([P[N+1], diff(P[N+1], x)], x=-1..1, y=-4..4); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/f8510b1267770ebdecf96078723e62d0d9f5c4d8113efac791dc9e1c176212a6.jpg)


On observe bien sur la figure l'alternance des racines du polynôme de Legendre et de celles de son polynôme dérivé. 

## Solution de l'exercice 8

On note x la distance AD , voir la figure 1 3 , et v la vitesse du tracteur sur la $x / v$ dans le champ est 

$$
B D = \sqrt {d ^ {2} + (L - x) ^ {2}}
$$

et le temps de parcours dans le champ est $B D / ( v / 2 )$ . Le temps de parcour total pour aller de A à B en fonction de la distance x parcourue sur la route est donc 

$$
T (x) = \frac {x}{v} + \frac {2 \sqrt {d ^ {2} + (L - x) ^ {2}}}{v} = \frac {1}{v} \left(x + 2 \sqrt {d ^ {2} + (L - x) ^ {2}}\right).
$$

On est donc conduit à déterminer le minimum de la fonction $T$ sur $[ 0 , L ]$ Commençons par déterminer les valeurs possibles pour les extremums de T. On vérifie que pour tout $x \in [ 0 , L ]$ • 

$$
T ^ {\prime} (x) = \frac {1}{v} \left(1 - \frac {2 (L - x)}{\sqrt {d ^ {2} + (L - x) ^ {2}}}\right).
$$

On a alors 

$$
\begin{array}{r c l} T ^ {\prime} (x) = 0 & \Longleftrightarrow & \sqrt {d ^ {2} + (L - x) ^ {2}} = 2 (L - x) \Longleftrightarrow d ^ {2} + (L - x) ^ {2} = 4 (L - x) ^ {2} \\ & \Longleftrightarrow & 3 (L - x) ^ {2} = d ^ {2} \Longleftrightarrow L - x = \frac {d}{\sqrt {3}}. \end{array}
$$

Le minimum de la fonction T sur $[ 0 , L ]$ est à rechercher parmi les valeurs 0, L et $\begin{array} { r } { x _ { 0 } = L - \frac { d } { \sqrt { 3 } } } \end{array}$ dans la mesure où $x _ { 0 } \in \left] 0 , L \right[$ . Il est aisé de vérifier que $x _ { 0 } \in \left] 0 , L \right[$ si et seulement si $L > d / \sqrt { 3 }$ . On a donc deux cas à envisager 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/567719d8f849baf87fcffa32bad3c45023d57824fd1c12b3156a7456f655f367.jpg)



Fig. 13 Situation considérée


1 . Si $L \leqslant d / \sqrt { 3 }$ alors $T ^ { \prime }$ ne s'annule pas sur $| 0 , L ]$ . Le signe de $T ^ { \prime }$ sur $[ 0 , L ]$ est celui de $T ^ { \prime } ( L ) = 1 / v$ ; il est positif. La fonction $T$ est alors strictement croissante sur $[ 0 , L ]$ <sub>et</sub> <sub>son</sub> <sub>minimum</sub> <sub>est</sub> <sub>atteint</sub> <sub>en</sub> 0 <sub>et</sub> <sub>vaut</sub> 

$$
T (0) = \frac {2}{v} \sqrt {L ^ {2} + d ^ {2}}.
$$

Pour minimiser le temps de parcours , le tracteur doit entrer dans le champ en A. 

2. Si $L > d / \sqrt { 3 }$ alors $T ^ { \prime }$ s'annule en $x _ { 0 } \in ] 0 , L [$ . On a $T ^ { \prime } ( L ) = 1 / v > 0$ et 

$$
T ^ {\prime} (0) = \frac {1}{v \sqrt {d ^ {2} + L ^ {2}}} \left(\sqrt {d ^ {2} + L ^ {2}} - 2 L\right) = \frac {1}{v \sqrt {d ^ {2} + L ^ {2}}} \frac {d ^ {2} - 3 L ^ {2}}{\sqrt {d ^ {2} + L ^ {2}} + 2 L} <   0,
$$

car $d ^ { 2 } - 3 L ^ { 2 } < 0$ <sup>'</sup> sous l'hypothese $L > d / { \sqrt { 3 } } .$ <sup>,</sup> . T est donc decrmssante (32 ) sur $[ 0 , x _ { 0 } ]$ et croissante sur $[ x _ { 0 } , L ]$ . On en déduit que $T$ admet un minimum en $x _ { 0 }$ . Pour minimiser le temps de parcours , le tracteur doit quitter la route à une distance 

$$
x _ {0} = L - \frac {d}{\sqrt {3}}
$$

du point A. Le temps de parcours est alors 

$$
T (x _ {0}) = \frac {L + d \sqrt {3}}{v}.
$$

## Solution de l'exercice 9

La fonction f est définie sur lR et est de classe $\scriptstyle { \mathcal { C } } ^ { \infty }$ sur lR (en tant que composée d'une fonction polynomiale par la fonction exponentielle) . Pour tout réel x on a 

$$
f ^ {\prime} (x) = \frac {- x}{\sqrt {2 \pi}} \mathrm{e} ^ {- x ^ {2} / 2} \quad \mathrm{et} \quad f ^ {\prime \prime} (x) = \frac {x ^ {2} - 1}{\sqrt {2 \pi}} \mathrm{e} ^ {- x ^ {2} / 2}.
$$

Ainsi, $f ^ { \prime \prime } ( x ) = 0$ si et seulement si $x ^ { 2 } - 1 = 0$ . Il y a deux points d'inflexion potentiels qui sont 1 et - 1 . Il reste à vérifier que $f ^ { \prime \prime }$ change bien de signe en ces deux points. Le signe de $f ^ { \prime \prime }$ est celui de $x ^ { 2 } - 1 = 0$ . On a donc $f ^ { \prime \prime } > 0$ sur $] - \infty , - 1 [ , f ^ { \prime \prime } > 0$ sur $] - 1 , 1 [$ et $f ^ { \prime \prime } > 0 \mathrm { \ s u r \ } | 1 , + \infty |$ . On en conclut que la fonction f admet 1 et - 1 pour points d'inflexion. 

## Solution de l'exercice 10

Considérons les applications suivantes 

$$
f: x \in ] 0, 2 [ \longmapsto \mathrm{e} ^ {x ^ {2} + x} - \mathrm{e} ^ {2 x} \quad \text {et} \quad g: x ] 0, 2 [ \longmapsto \cos (\frac {\pi}{2} x).
$$

Ces applications sont continues e t dérivables sur $\mathcal { V } = ] 0 , 2 [$ qui est u n voisinage de 1 , et $\boldsymbol { g } ^ { \prime }$ ne $\mathbf { s } ^ { \prime }$ annule pas sur $| 0 , 2 [$ . On a 

$$
f ^ {\prime}: x \in ] 0, 2 [ \longmapsto (2 x + 1) \mathrm{e} ^ {x ^ {2} + x} - 2 \mathrm{e} ^ {2 x} \quad \text { et } \quad g ^ {\prime}: x \in ] 0, 2 [ \longmapsto - \frac {\pi}{2} \sin (\frac {\pi}{2} x).
$$

La limite en 1 du quotient de $f ^ { \prime }$ et $g ^ { \prime }$ s 'obtient sans dificulté ; on a 

$$
\lim _ {x \to 1} f ^ {\prime} (x) = \mathrm{e} ^ {2} \quad \text { et } \quad \lim _ {x \to 1} g ^ {\prime} (x) = - \frac {\pi}{2},
$$

d'où 

$$
\lim _ {x \to 1} \frac {f ^ {\prime} (x)}{g ^ {\prime} (x)} = - \frac {2 \mathrm{e} ^ {2}}{\pi}.
$$

La règle de L'Hôpital indique que 

$$
\lim _ {x \rightarrow 1} \frac {f (x) - f (1)}{g (x) - g (1)} = \lim _ {x \rightarrow 1} \frac {f ^ {\prime} (x)}{g ^ {\prime} (x)} = - \frac {2 \mathrm{e} ^ {2}}{\pi}.
$$

## Solution de l'exercice 1 1

L'application sinus est de classe ${ \mathcal { C } } ^ { \infty }$ sur R Appliquons la formule de Taylor-Lagrange à l 'ordre 5 en prenant $b = x { \mathrm { ~ e t ~ } } a = 0$ : il existe un réel $c \in ] 0$ , x [ tel que 

$$
\begin{array}{r l} & {f (x) = f (0) + x f ^ {\prime} (0) + \frac {x ^ {2}}{2 !} f ^ {\prime \prime} (0) + \frac {x ^ {3}}{3 !} f ^ {(3)} (0) + \frac {x ^ {4}}{4 !} f ^ {(4)} (0) + \frac {x ^ {5}}{5 !} f ^ {(5)} (c)} \\ & {\qquad = x - \frac {x ^ {3}}{6} + \frac {x ^ {5}}{1 2 0} \cos (c).} \end{array}
$$

Puisque $x \in [ 0 , { \frac { \pi } { 2 } } ]$ et que $c \in \left] 0 , x \right[$ le réel $\cos ( c )$ est positif. On en déduit que pour tout $x \in [ 0 , \frac { \pi } { 2 } ]$ 

$$
\sin (x) \geqslant x - \frac {x ^ {3}}{6}.
$$

Par ailleurs, puisque $\cos ( c ) \leqslant 1$ , on a 

$$
\sin (x) \leqslant x - \frac {x ^ {3}}{6} + \frac {x ^ {5}}{1 2 0}.
$$

## Solution de l'exercice 1 2

Remarquons tout d'abord que pour tout $n \in \mathbb { N }$ l'application $f _ { n }$ est de classe ${ \mathcal { C } } ^ { \infty }$ sur $\mathbb { R } ^ { * }$ puisque $f _ { n }$ est le produit d 'une fonction polynomiale (qui est de classe C0 sur JR) et de la composée de la fonction sinus avec la fonction $x \mapsto 1 / x$ qui est de classe ${ \mathcal { C } } ^ { \infty }$ sur $\mathbb { R } ^ { * }$ . On s'intéressera donc uniquement au comportement des applications $f _ { n }$ en O. 

1 - Pour $n = 0$ , l'application $f _ { 0 }$ n 'est pas continue en 0 puisque sin $( 1 / x )$ n'a pas de limite lorsque x tend vers O. Elle ne peut donc pas être dérivable en O. 

2 - Pour $n = 1$ , on a 

$$
\forall x \in \mathbb {R} ^ {*} \quad | f _ {1} (x) | = | x \sin (1 / x) | \leqslant | x |.
$$

On en déduit par le théorème d'encadrement que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } f _ { 1 } ( x ) = 0 } \end{array}$ . L'application $f _ { 1 }$ est donc continue en O . Par ailleurs, pour $x \in \mathbb { R } ^ { * }$ on a 

$$
\frac {f _ {1} (x) - f _ {1} (0)}{x} = \sin (1 / x).
$$

Puisque la fonction $x \mapsto \sin ( 1 / x )$ n ' a pas de limite lorsque x tend vers $0 ,$ on en déduit que $f _ { 1 }$ n'est pas dérivable en O. 

3 - Pour $n = 2$ , on a 

$$
\forall x \in \mathbb {R} ^ {*} \quad | f _ {2} (x) | = | x ^ {2} \sin (1 / x) | \leqslant x ^ {2}.
$$

On en déduit par le théorème d 'encadrement que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } f _ { 2 } ( x ) = 0 } \end{array}$ . L'application $f _ { 2 }$ est donc continue en O. D'autre part, pour $x \in \mathbb { R } ^ { * }$ on a 

$$
\left| \frac {f _ {2} (x) - f _ {2} (0)}{x} \right| = | x \sin (1 / x) | \leqslant | x |.
$$

On en déduit par le théorème d 'encadrement que 

$$
\lim _ {x \to 0} \frac {f _ {2} (x) - f _ {2} (0)}{x} = 0
$$

c'est-à-dire que $f _ { 2 }$ est dérivable en 0 de dérivée $f _ { 2 } ^ { \prime } ( 0 ) = 0$ 

Par ailleurs pour $x \in \mathbb { R } ^ { * }$ , l ' application $f _ { 2 }$ admet pour dérivée en x 

$$
f _ {2} ^ {\prime} (x) = 2 x \sin (1 / x) - \cos (1 / x).
$$

Puisque $\cos ( 1 / x )$ n'a pas de limite lorsque x tend vers $0 ,$ on en déduit que $f _ { 2 } ^ { \prime }$ n'est pas continue en 0 et par conséquent que $f _ { 2 }$ n 'est pas de classe ${ \mathcal { C } } ^ { 1 }$ sur R 

4 - On peut remarquer que pour tout réel x on a $f _ { 3 } ( x ) = x f _ { 2 } ( x )$ . Puisque l' application $f _ { 2 }$ est continue sur $\mathbb { R } ,$ on en déduit que l'application $f _ { 3 }$ est également continue sur IR. en tant que produit de deux applications continues sur $\mathbb { R } . \mathrm { { O n } }$ en déduit également que $f _ { 3 }$ est dérivable sur IR. en tant que produit de deux applications dérivables sur IR. et pour tout $x \in \mathbb { R }$ , on a $f _ { 3 } ^ { \prime } ( x ) = f _ { 2 } ( x ) + x f _ { 2 } ^ { \prime } ( x )$ En particulier $f _ { 3 } ^ { \prime } ( 0 ) = f _ { 2 } ( 0 ) = 0$ et pour $x \in \mathbb { R } ^ { * }$ 

$$
f _ {3} ^ {\prime} (x) = 3 x ^ {2} \sin (1 / x) - x \cos (1 / x).
$$

Pour $x \in \mathbb { R } ^ { * }$ on a 

$$
\left| f _ {3} ^ {\prime} (x) \right| \leqslant 3 x ^ {2} | \sin (1 / x) | + | x | | \cos (1 / x) | \leqslant 3 x ^ {2} + | x |.
$$

Le théorème d'encadrement indique que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f _ { 3 } ^ { \prime } ( x ) = 0 . } \end{array}$ . On en conclut que l'application $f _ { 3 }$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur IR. car $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f _ { 3 } ^ { \prime } ( x ) = f _ { 3 } ^ { \prime } ( 0 ) } \end{array}$ . 

## Solution de l'exercice 13

1 - On cherche une application f définie sur [O, 1] telle que $f ( 0 ) = 0 , f ( 1 ) = 1$ et $f ^ { \prime } ( 0 ) = f ^ { \prime } ( 1 ) = 0 .$ On peut assez naturellement essayer de chercher une fonction polynomiale satisfaisant ces conditions. Compte tenu du fait que l'on dispose de 4 conditions, on peut chercher une fonction polynomiale de degré 3. On cherche donc les 4 réels $a , b , c$ et d tels que $f ( x ) = a x ^ { 3 } + b x ^ { 2 } + c x + d .$ Les conditions se traduisent par 

$$
d = 0, \quad a + b + c = 1, \quad c = 0, \quad 3 a + 2 b + c = 0.
$$

En résolvant le système linéaire formé par ces 4 équations, on établit que les seuls réels convenant sont $a = - 2 , b = 3 , c = 0 { \mathrm { ~ e t ~ } } d = 0 .$ Ainsi, l 'application $f : x \mapsto - 2 x ^ { 3 } + 3 x ^ { 2 } \cdot$ vérifie les hypothèses de l'exercice. On peut la représenter graphique avec MAPLE. 

> plot([-2*x^3+3*x^2,x],x=0..1); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/8e8634613001f755c7cac32eb5f8a9b046bfc8be7a4dc49945c5cbd68ff3a234.jpg)


déduit que l'application g est continue sur J O , 1 [. On a 

$$
\lim _ {x \rightarrow 0 ^ {+}} g (x) = \lim _ {x \rightarrow 0 ^ {+}} \frac {f (x)}{x} - \lim _ {x \rightarrow 0 ^ {+}} \frac {f (x) - 1}{x - 1} = f ^ {\prime} (0) + (f (0) - 1) = - 1
$$

et 

$$
\lim _ {x \rightarrow 1 ^ {-}} g (x) = \lim _ {x \rightarrow 1 ^ {-}} \frac {f (x)}{x} - \lim _ {x \rightarrow 1 ^ {-}} \frac {f (x) - f (1)}{x - 1} = f (1) - f ^ {\prime} (1) = 1.
$$

Ainsi, l'application g est continue sur [O, 1] . 

3 - L'application g est continue sur [O, 1] et $g ( 0 ) g ( 1 ) < 0$ . D'après le théorème des valeurs intermédiaires, il existe un réel $\alpha \in ] 0 , 1 [$ [ tel que $g ( \alpha ) = 0 . \mathrm { O r }$ 

$$
g (\alpha) = 0 \Longleftrightarrow \frac {f (\alpha)}{\alpha} - \frac {f (\alpha) - 1}{\alpha - 1} = 0 \Longleftrightarrow f (\alpha) = \alpha .
$$

4 - On cherche une application f définie sur [O, lJ telle que 

$$
f (0) = 0, \quad f (1) = 1, \quad f ^ {\prime} (0) = 0, \quad f ^ {\prime} (1) = 0
$$

(les hypothèses de l'exercice) et par exemple $\begin{array} { r } { f ( \frac { 1 } { 4 } ) = \frac { 1 } { 4 } , f ( \frac { 3 } { 4 } ) = \frac { 3 } { 4 } } \end{array}$ (ce qui assure l'existence d'au moins 2 points fixes) . On peut assez naturellement essayer de chercher une fonction polynomiale satisfaisant ces conditions. Compte tenu du fait que l'on dispose de conditions , on va chercher une fonction pol nomiale de degré 5 . On cherche donc les 6 réels $a _ { 0 } , \ldots , a _ { 5 }$ tels que $\textstyle f ( x ) = { \overline { { \sum _ { k = 0 } ^ { 5 } a _ { k } x ^ { k } } } }$ vérifie les 6 conditions données précédemment . On est conduit à résoudre un système linéaire de 6 équations à 6 inconnues (en fait, un système linéaire de 4 équations à 4 inconnues car les conditions f(O) = 0 et $f ^ { \prime } ( 0 ) = 0$ imposent que $a _ { 0 } = 0$ et que $a _ { 1 } = 0 )$ . On peut utiliser MAPLE pour automatiser les calculs . 

```txt
> n:=5:
> f:=x->a[0]+sum(a[k]*x^k,k=1..n):  # la fonction polynomiale
> f1:=unapply(diff(f(x),x),x):    # sa dérivée
> eqns:= f(0)=0, f1(0)=0, f(1)=1, f1(1)=0,
    f(1/4)=1/4, f(3/4)=3/4:
> sols:=solve({eqns},{seq(a[k],k=0..n)}); 
```

$$
\left\{a _ {5} = - \frac {3 2}{3}, a _ {4} = \frac {8 0}{3}, a _ {3} = - \frac {7 0}{3}, a _ {2} = \frac {2 5}{3}, a _ {0} = 0, a _ {1} = 0 \right\}
$$

> ass ign ( sols ) ; 

```txt
> plot([f(x),x],x=0..1,thickness=2,color=[black,blue]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/3ddcdec22d6dc08136286853e5c05cccfbe14ef4dfd9086c8c37cfc2f3a81f09.jpg)


On peut demander à MAPLE de déterminer les points fixes de $f .$ > solve $( \pmb { \mathscr { f } } \left( \mathbf { x } \right) = \mathbf { \mathscr { x } } , \mathbf { \mathscr { x } } )$ ; 

$$
0, 1, \frac {1}{2}, \frac {1}{4}, \frac {3}{4}
$$

## Solution de l'exercice 14

${ \bf 1 } - { \bf a } )$ La fonction $\psi$ est définie sur IR et est indéfiniment dérivable sur IR car la fonction arc-tangente en de classe $c ^ { \infty }$ sur IR. On a 

$$
\psi^ {\prime}: x \in \mathbb {R} \longmapsto 1 + \frac {1}{1 + x ^ {2}} \quad \text { et } \quad \psi^ {\prime \prime}: x \in \mathbb {R} \longmapsto \frac {- 2 x}{(1 + x ^ {2}) ^ {2}}.
$$

Comme pour tout $x \in \mathbb { R }$ on a ${ \psi } ^ { \prime } ( { \boldsymbol { x } } ) > 0$ , l'application $\psi$ est strictement croissante. De plus 

$$
\forall x \in \mathbb {R} ^ {-} \quad \psi^ {\prime \prime} (x) <   0 \quad \text { et } \quad \forall x \in \mathbb {R} ^ {+} \quad \psi^ {\prime \prime} (x) > 0.
$$

( 4 l L'application $\psi$ est donc <sup>3</sup> convexe sur $\mathbb { R } ^ { - }$ et concave sur $\mathbb { R } ^ { + }$ (0 est le seul point d'inflexion de 'ljJ) . La courbe passe par le point $( 0 , 1 )$ et admet en ce point une tangente de pente 2. On a le tableau de variation suivant pour $\psi .$ 

<table><tr><td>x</td><td>-∞</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>1</td><td>+1</td></tr><tr><td>f(x)</td><td>-∞</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/163d80bdff25ed8ca45e6b79bafdd44bf8a5fad18d80a4a2809aac0033985c9d.jpg"/> +∞</td></tr></table>

b) L'application $\psi$ est continue e t strictement croissante sur R Elle dé- finit donc une bijection de � dans $\psi ( \mathbb { R } ) = \mathbb { R }$ Par conséquent , 0 admet un unique antécédent par $\psi ,$ autrement dit , il existe un unique réel $c \in \mathbb { R }$ tel que $\psi ( c ) = 0$ . De plus , puisque $\psi ( - 1 ) = \arctan ( - 1 ) = - { \frac { \pi } { 4 } }$ , que $\psi ( 0 ) = 1$ et que 'lj; est continue sur [-1, O] , d'après le théorème des valeurs intermédiaires $c \in ] - 1 , 0 [$ . (Remarquer que le théorème des valeurs intermédiaires seul assure l'existence d'une racine $c \in ] - 1$ , O[ mais pas l ' unicité de cette racine. ) 

2 - On a $\scriptstyle \operatorname* { l i m } _ { x \to + \infty }$ arctan $\textstyle ( x ) = { \frac { \pi } { 2 } }$ donc la droite $\begin{array} { r } { y = x + 1 + \frac { \pi } { 2 } } \end{array}$ est asymptote en +o et la courbe est au-dessous de l'asymptote car arctan est croissante. On a $\scriptstyle \operatorname* { l i m } _ { x \to - \infty }$ arctan $\begin{array} { r } { ( x ) = - \frac { \pi } { 2 } } \end{array}$ donc la droite $\begin{array} { r } { y = x + 1 - \frac { \pi } { 2 } } \end{array}$ est asymptote en - o et la courbe est au-dessus de l'asymptote. La représentation graphique de $\psi$ est la suivante. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/015272accff5248f72273faa2f41a432c412624e9f90a5b4b587282cd41c2049.jpg)



3 - D'après le théorème des valeurs intermédiaires , puisque $f$ est continue sur $[ a , b ]$ et que $f ( a ) f ( b ) < 0$ , il existe $c \in \left| a , b \right|$ tel que $f ( c ) = 0 .$ . De plus f est continue et strictement croissante sur $[ a , b ]$ donc elle est injective de $[ a , b ]$ dans R Le réel c est par conséquent unique.


${ \mathfrak { 4 } } - { \mathfrak { a } } )$ Pour $x \in [ a , b ]$ , on a $g ^ { \prime \prime } ( x ) = f ^ { \prime \prime } ( x )$ car p est une fonction polynomiale de degré 1 . D 'après les hypothèses on a donc $g ^ { \prime \prime } > 0$ sur $[ a , b ]$ Supposons que g s'annule en $x ^ { * } \in \left| a , b \right[ .$ . Comme $g ( a ) = 0$ et que $g$ est continue sur $[ a , x ^ { * } ] \subset [ a , b ]$ et dérivable sur $| a , x ^ { * } [ \subset ] a , b [$ , le théorème de Rolle assure l'existence d'un réel $\zeta _ { 1 } \in \ ] a , x ^ { * } [$ [ tel que $g ^ { \prime } ( \zeta _ { 1 } ) = 0 .$ . D 'autre part comme $g ( b ) = 0$ et que g est continue sur $[ x ^ { * } , b ] \subset [ a , b ]$ et dérivable sur $| x ^ { * } , b [ \subset ] a , b [ ,$ , on déduit du théorème de Rolle $\mathrm { \ q u ^ { \prime } i l }$ existe un réel $\zeta _ { 2 } \in \left] a , x ^ { * } \right[$ tel que $g ^ { \prime } ( \zeta _ { 2 } ) = 0$ . En utilisant à nouveau le théorème de Rolle pour $g ^ { \prime }$ sur l 'intervalle $[ \zeta _ { 1 } , \zeta _ { 2 } ]$ on en déduit qu 'il existe $\zeta \in ] \zeta _ { 1 } , \zeta _ { 2 } [$ tel que $g ^ { \prime \prime } ( \zeta ) = 0$ . Cela contredit la propriété $g ^ { \prime \prime } > 0$ sur [a , b] . On en conclut que g ne peut pas s'annuler sur ] a , b [. 

b) On a $g ( a ) = 0$ et $g ( b ) = 0$ et g est continue sur $[ a , b ]$ , dérivable sur $| a , b | .$ D 'après le théorème de Rolle, il existe un réel $x _ { 0 } \in \left| a , b \right|$ tel que $g ^ { \prime } ( x _ { 0 } ) = \stackrel { . } { 0 }$ Puisque $g$ est de classe $\mathcal { C } ^ { 2 }$ sur $[ a , b ]$ , appliquons la formule de Taylor-Lagrang<sub>e</sub> sur l 'intervalle $[ x _ { 0 } , b ] : \mathrm { i l }$ existe $\gamma \in ] x _ { 0 } , b [$ tel que < l 

$$
g (b) = g (x _ {0}) + (b - x _ {0}) g ^ {\prime} (x _ {0}) + \frac {(b - x _ {0}) ^ {2}}{2} g ^ {\prime \prime} (\gamma),
$$

c 'est-à-dire tel que 

$$
0 = g (x _ {0}) + \frac {(b - x _ {0}) ^ {2}}{2} g ^ {\prime \prime} (\gamma).
$$

Puisque $g ^ { \prime \prime } > 0$ on a $g ( x _ { 0 } )$ qui est strictement négatif. Comme g garde un signe constant sur $| a , b |$ on en déduit que g est strictement négative sur $| a , b [$ 

c) Puisque $g ( x ) < 0$ pour tout $x \in \left| a , b \right|$ [ on a $g ( c ) = f ( c ) - p ( c ) = - p ( c ) < 0 ,$ donc $p ( c ) > 0$ . Par ailleurs $p ( a ) = f ( a ) < 0$ . D 'après le théorème des valeurs intermédiaires l'unique racine $c _ { 1 }$ de la fonction polynomiale $p _ { 0 }$ de degré 1 est comprise entre a et c. 

$5 \texttt { - a } p _ { n }$ est une fonction polynomiale de degré 1 de la forme $p _ { n } ( x ) = \alpha x + \beta$ avec $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ . Les conditions $p _ { n } ( c _ { n } ) = f ( c _ { n } )$ et $p _ { n } ( b ) = f ( b )$ imposent que a et $\beta$ satisfont au système linéaire 

$$
\left\{ \begin{array}{r c l} \alpha c _ {n} + \beta & = & f (c _ {n}) \\ \alpha b + \beta & = & f (b) \end{array} \right.
$$

La résolution de ce système linéaire fournit l'expression suivante pour $\scriptstyle { p _ { n } }$ : 

$$
p _ {n} (x) = \frac {f (b) - f (c _ {n})}{b - c _ {n}} (x - c _ {n}) + f (c _ {n}).
$$

b) Le terme $c _ { n + 1 }$ est défini par la relation $p _ { n } ( c _ { n + 1 } ) = 0$ qui s 'écrit encore 

$$
\frac {f (b) - f \left(c _ {n}\right)}{b - c _ {n}} \left(c _ {n + 1} - c _ {n}\right) + f \left(c _ {n}\right) = 0.
$$

Ainsi $c _ { n + 1 }$ et $c _ { n }$ sont liés par la relation 

$$
c _ {n + 1} = c _ {n} - f (c _ {n}) \frac {b - c _ {n}}{f (b) - f (c _ {n})}.
$$

On a donc $c _ { n + 1 } = \phi ( c _ { n } )$ avec $\begin{array} { r } { \phi : x \in \mathbb { R } \mapsto x - f ( x ) \frac { b - x } { f ( b ) - f ( x ) } } \end{array}$ 

6 - Pour tout $k \in \mathbb N$ , on a 

$$
c _ {k + 1} - c _ {k} = - f (c _ {k}) \frac {b - c _ {k}}{f (b) - f (c _ {k})}.
$$

Puisque $f ^ { \prime } > 0 ,$ f est croissante sur $[ a , b ]$ donc $f ( b ) - f ( c _ { k } ) > 0$ . D ' autre part, par hypothèse $c _ { k } \leqslant c$ et $f ( c ) = 0$ donc $f ( c _ { k } ) < 0$ . On en déduit que $c _ { k + 1 } - c _ { k } > 0$ et que la suite $\left( c _ { k } \right) _ { k }$ est croissante. 

${ \mathrm { ~ 7 ~ } } - { \mathrm { ~ L a } }$ suite $( c _ { k } ) _ { k }$ est croissante et majorée par b donc elle converge. Cette suite étant définie par la relation de récurrence $c _ { k + 1 } = \phi ( c _ { k } )$ , elle converge nécessairement vers l'une des solutions de l'équation $x = \phi ( x )$ . Or 

$$
\begin{array}{r l} x = \phi (x) & \quad \Longleftrightarrow \quad x = x - f (x) \frac {b - x}{f (b) - f (x)} \quad \Longleftrightarrow \quad f (x) \frac {b - x}{f (b) - f (x)} = 0 \\ & \quad \Longleftrightarrow \quad f (x) = 0 \end{array}
$$

(la dernière équivalence résultant du fait que $f$ est strictement croissante sur $[ a , b ] )$ . L'équation $f ( x ) = 0$ a une unique solution sur $[ a , b ]$ qui est c. La suite $( c _ { k } ) _ { k }$ converge donc vers c. 

8 - Les représentations graphiques de la fonction $\psi$ et des polynômes $p _ { 0 } , p _ { 1 }$ sur l 'intervalle [ - 1 , O] sont les suivantes . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/772d36179b03f1920caf268196bf3fe063c92f0ef04151381b283b9d7c5ef34f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/eb2e57cb29e0e86ec7bea72310f7213f2bece3376c64cb9dad48c657cda4511c.jpg)


Utilisons MAPLE pour mettre en oeuvre la méthode que nous venons d'étudier et calculer une approximation de la solution de l'équation $( 1 + x ) + \arctan ( x ) = 0 .$ 

$$
\text { RootOf } (_ Z - 1 + \tan (_ Z)) - 1
$$

On peut remarquer que MAPLE ne parvient pas à déterminer la solution « exacte de notre équation. 

```txt
> N:=9: 
```

# nombre de termes calculés 

```txt
> c[1]:= a- f(a)*(b-a)/(f(b)-f(a)): 
```

#init iali sat ion 

```txt
> for n from 1 to N-1 do 
```

```javascript
c[n+1] := evalf(phi[c[n])); 
```

o d ; 

$$
c [ 2 ] := - 0. 5 2 3 1 3 3 0 2 8 1
$$

$$
c [ 3 ] := - 0. 5 2 0 4 7 0 6 4 8 5
$$

$$
c [ 4 ] := - 0. 5 2 0 2 8 3 1 6 8 7
$$

$$
c [ 5 ] := - 0. 5 2 0 2 6 9 9 8 9 2
$$

$$
c [ 6 ] := - 0. 5 2 0 2 6 9 0 6 2 8
$$

$$
c [ 7 ] := - 0. 5 2 0 2 6 8 9 9 7 7
$$

$$
c [ 8 ] := - 0. 5 2 0 2 6 8 9 9 3 1
$$

$$
c [ 9 ] := - 0. 5 2 0 2 6 8 9 9 2 7
$$

On peut calculer f (cg) pour avoir une information sur la précision de l'approximation. 

> f ( c [9] ) ; 

## o .

On peut aussi comparer le résultat obtenu par notre méthode à celui retourné par la commande f solve de MAPLE. 

```txt
> fsolve(f(x)=0,x); 
```

$$
- 0. 5 2 0 2 6 8 9 9 2 7
$$

# Développements limités

## 1 7. 1 Définition et généralités

Soit f une fonction de lR dans lR et $x _ { 0 } \in \overline { { \mathbb { R } } }$ . On rappelle que l'on dit que $f$ est définie au voisinage de $x _ { 0 }$ s 'il existe un voisinage V de $x _ { 0 }$ telle que $V \setminus \{ x _ { 0 } \}$ soit inclus dans l'ensemble de définition de $f .$ . Si f est définie sur un voisinage de $x _ { 0 }$ alors elle est définie au voisinage de $x _ { 0 }$ . Une fonction définie au voisinage de $x _ { 0 }$ est définie sur un voisinage de $x _ { 0 }$ sauf peut-être en $x _ { 0 }$ . Dans ce chapitre, on confondra au niveau des notations un polynôme et la fonction polynomiale qui lui est associée , le contexte permettant toujours de lever l'ambiguïté 

DÉFINITION 1 7 . 1 Soient n un entier naturel et f une application définie au voisinage de O. $O n$ dit que f admet un développement limité d 'ordre n en 0 (on note de façon abrégée $D L _ { n } ( 0 ) )$ s 'il existe un polynôme $P \in \mathbb { R } [ X ]$ de degré au plus égal à $n ,$ un voisinage V de 0 et une application t: définie sur $V \backslash \{ 0 \}$ tels que 

$$
\forall x \in V \setminus \{0 \} \qquad f (x) = P (x) + x ^ {n} \epsilon (x) \qquad e t \qquad \lim _ {x \to 0} \epsilon (x) = 0.
$$

La fonction polynomiale P est appelée partie régulière du développement limité d 'ordre n en O . 

## Remarques

1. La fonction $R : x \mapsto x ^ { n } \epsilon ( x )$ est appelée reste du développement limité d'ordre n en O. On a $R ( x ) = f ( x ) - P ( x ) = \mathcal { O } _ { 0 } ( x ^ { n } )$ 

2. Il est clair d'après la définition, que toute fonction polynomiale f admet un développement limité à tout ordre en O. Si $\textstyle f ( x ) = \sum _ { k = 0 } ^ { m } a _ { k } x ^ { k }$ et $n \geqslant m$ alors la partie régulière du développement limité d'ordre n en 0 est la fonction elle-même et le reste est la fonction nulle. Si $n < m$ alors la partie régulière est $\scriptstyle \sum _ { k = 0 } ^ { n } a _ { k } x ^ { k }$ et le reste est 

$$
R (x) = \sum_ {k = n + 1} ^ {m} a _ {k} x ^ {k} = x ^ {n} \sum_ {k = 1} ^ {m - n} a _ {k + n} x ^ {k} = x ^ {n} \epsilon (x) \quad \text { où } \quad \epsilon (x) = \sum_ {k = 1} ^ {m - n} a _ {k + n} x ^ {k}.
$$

Ainsi la fonction polynomiale $f : x \in \mathbb { R } \mapsto 2 x ^ { 3 } + x + 4$ admet un développement limité à l'ordre 2 en 0 dont la partie régulière est $x + 4$ et elle adme<sub>t</sub> un développement limité à l'ordre 3 dont la partie régulière est $2 x ^ { 3 } + x + 4$ 

3 . Si une fonction f admet un développement limité d'ordre n en 0 de parti<sub>e</sub> régulière $P$ alors pour tout $\ell \in \mathbb N$ avec $0 \leqslant \ell \leqslant n ,$ f admet un développemen limité d'ordre C en 0 dont la partie régulière est obtenue en ne considérant que les monômes de degré au plus égal à $\ell$ de P. 

<sup>4 .</sup> <sup>S 'il</sup> <sup>existe</sup> <sup>un</sup> <sup>polynôme</sup> <sup>P</sup> <sup>de</sup> <sup>degré</sup> <sup>au</sup> <sup>plus</sup> <sup>égal</sup> <sup>à</sup> <sup>n</sup> <sup>tel</sup> <sup>qu'au</sup> <sup>voisinage</sup> de Q < 1 l on ait 

$$
f (x) = P (x) + \mathcal {O} _ {0} (x ^ {n + 1})\tag{1}
$$

alors on a a fortiori 

$$
f (x) = P (x) + \mathcal {O} _ {0} (x ^ {n})\tag{2}
$$

et $P$ est la partie régulière du développement limité d'ordre n en 0 de $f .$ Les notations ( 1 ) et (2) sont toutes deux utilisées pour écrire un développement limité. La première notation en dit plus sur le comportement de f au voisinage de O. On dit qu'elle correspond à un développement limité d'ordre n en O au sens fort de f . C 'est l 'écriture qui est utilisée par le logiciel de calcul formel MAPLE pour exprimer les développements limités avec la commande taylor. 

> taylor ( f (x) , x=0 , 3) ; 

$$
4 + x + \mathcal {O} _ {0} (x ^ {3})
$$

> taylor ( f (x) , x=0 , 4) ; 

$$
4 + x + 2 x ^ {3}
$$

PROPOSITION 17.1 (Unicité du développement limité) Si une fonction f admet un développement limité d 'ordre n en 0, celui-ci est unique. 

Démonstration On utilise un raisonnement par l'absurde. 

!: Supposons que f admette en 0 deux développements limités d 'ordre n distincts. Il existe alors un polynôme $P _ { 1 } \in \mathbb { R } [ X ]$ de degré au plus égal à $n ,$ un voisinage $V _ { 1 }$ de 0 et une application $\epsilon _ { 1 }$ définie sur $V _ { 1 } \setminus \{ 0 \}$ tels que 

$$
\forall x \in V _ {1} \setminus \{0 \} \qquad f (x) = P _ {1} (x) + x ^ {n} \epsilon_ {1} (x) \qquad \text {et} \qquad \lim _ {x \to 0} \epsilon_ {1} (x) = 0
$$

et il existe un polynôme $P _ { 2 } \in \mathbb { R } [ X ]$ de degré au plus égal à $n ,$ , un voisinage $V _ { 2 }$ de 0 et une application $\epsilon _ { 2 }$ définie sur $V _ { 2 } \setminus \{ 0 \}$ tels que 

$$
\forall x \in V _ {2} \setminus \{0 \} \qquad f (x) = P _ {2} (x) + x ^ {n} \epsilon_ {2} (x) \qquad \text {et} \qquad \lim _ {x \to 0} \epsilon_ {2} (x) = 0.
$$

L'hypothèse que les deux développements limités sont distincts se traduit par : ou bien $P _ { 1 } ~ \neq ~ P _ { 2 }$ ou bien $P _ { 1 } ~ = ~ P _ { 2 }$ et $\epsilon _ { 1 } ~ \neq ~ \epsilon _ { 2 }$ · Notons $U ~ = ~ V _ { 1 } \cap V _ { 2 }$ , $\textstyle P _ { 1 } = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ et $\begin{array} { r } { P _ { 2 } = \sum _ { k = 0 } ^ { n } b _ { k } X ^ { k } } \end{array}$ 

$\trianglerighteq$ Envisageons tout d'abord le cas où $P _ { 1 } = P _ { 2 }$ sur $U \setminus \{ 0 \}$ . Par diférence de deux développements limités , on obtient 

$$
0 = x ^ {n} \left(\epsilon_ {2} (x) - \epsilon_ {1} (x)\right) \quad \forall x \in U \setminus \{0 \}.
$$

Cela implique que $\epsilon _ { 1 } = \epsilon _ { 2 }$ sur $U \setminus \{ 0 \}$ . Les deux développements limités sont donc égaux. 

!:'. Supposons maintenant que $P _ { 1 } \neq P _ { 2 }$ et désignons par $Q$ le polynôme (non nul) $P _ { 1 } - P _ { 2 }$ . La valuation v de Q vérifie $0 \leqslant \nu \leqslant$ n et on a 

$$
Q (x) \underset {0} {\sim} (a _ {\nu} - b _ {\nu}) x ^ {\nu}.
$$

D'autre part pour tout $x \in U \setminus \{ 0 \}$ , on a 

$$
\begin{array}{r l} Q (x) = P _ {1} (x) - P _ {2} (x) & = \big (f (x) - x ^ {n} \epsilon_ {1} (x) \big) - \big (f (x) - x ^ {n} \epsilon_ {2} (x) \big) \\ & = x ^ {n} (\epsilon_ {2} (x) - \epsilon_ {1} (x)). \end{array}
$$

O n aboutit à l a contradiction suivante : $Q ( x ) \underset { \mathrm { ~ n ~ } } { \sim } ( a _ { \nu } - b _ { \nu } ) x ^ { \nu }$ et $Q ( x ) = \mathcal { O } _ { 0 } { \left( x ^ { n } \right) }$ avec $n \geqslant \nu .$ Si la fonction polynomiale Q est équivalente au voisinage de 0 à $( a _ { \nu } - b _ { \nu } ) x ^ { \nu }$ alors on a $x ^ { k } = \mathcal { O } _ { 0 } { \bigl ( } Q ( x ) { \bigr ) }$ pour $k \geqslant \nu .$ Puisque $n \geqslant \nu ,$ on ne peut donc pas avoir $Q ( x ) = \mathcal { O } _ { 0 } { \left( x ^ { n } \right) }$ . On a donc nécessairement $P _ { 1 } = P _ { 2 }$ . D 'après la première partie de la démonstration, on en déduit que cela implique que $\epsilon _ { 1 } = \epsilon _ { 2 }$ · Les deux développements limités sont donc égaux. 

On a ainsi démontré que, si une fonction admettait un développement limité d'ordre n en 0, celui-ci était nécessairement unique. D 

## PROPOSITION 17.2 (Développement limité et parité)

Soit f une fonction admettant un développement limité d 'ordre n en 0 de partie régulière P . 

X Si f est paire alors l a fonction polynomiale P est paire. Autrement dit, les coeficients des monômes de degré impair de P sont nuls. 

X Si f est impaire alors la fonction polynomiale P est impaire. Autrement dit, les coeficients des monômes de degré pair de P sont nuls. 

Démonstration Si f admet un développement limité d'ordre n en 0 de partie régulière $P$ alors il existe un voisinage V de 0 et une application E définie sur $V \bar { \backslash } \{ 0 \}$ tels que pour tout $x \in V \backslash$ { O } 

$$
f (x) = P (x) + x ^ {n} \epsilon (x) \quad \text { et } \quad \lim _ {x \to 0} \epsilon (x) = 0.
$$

Puisque V est un voisinage de 0, il existe <sup><2l</sup> un réel T/ strictement positif tel que l 'intervalle ouvert $I = ] - \eta , \eta [$ soit inclus dans V. Pour $x \in I \backslash \{ 0 \}$ on a 

$$
f (- x) = P (- x) + (- 1) ^ {n} x ^ {n} \epsilon (- x) = P (- x) + x ^ {n} \epsilon_ {2} (x),
$$

où la fonction $\epsilon _ { 2 }$ est définie sur I par $\epsilon _ { 2 } ( x ) = ( - 1 ) ^ { n } \epsilon ( - x )$ et vérifie donc $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon _ { 2 } ( x ) = 0 . } \end{array}$ 

$\trianglerighteq f$ est paire alors pour tout $x \in I$ on a $f ( - x ) = f ( x )$ . Par unicité du développement limité d'ordre n en 0, on en déduit que $P ( - x ) = P ( x )$ pour tout $x \in I$ (et par conséquent pour tout $x \in \mathbb { R } )$ . Autrement dit la fonction polynomiale P est paire. 

$\trianglerighteq { \bigstar } \mathbf { S } \mathbf { i }$ f est impaire alors pour tout $x \in I$ on a $f ( - x ) = - f ( x )$ . Par unicité du développement limité d'ordre n en 0, on en déduit que $P ( - x ) = - P ( x )$ pour tout $x \in I$ (et par conséquent pour tout $x \in \mathbb { R } )$ . Autrement dit , la fonction polynomiale P est impaire D 

PROPOSITION 17.3 )< Pour qu 'une fonction f admette un développement limité d 'ordre 0 en 0, il faut et il sufit que f soit continue en 0 (ou prolongeable par continuité en 0) . Dans ce cas, on a 

$$
f (x) = f (0) + \mathcal {O} _ {0} (1).
$$

)< Pour qu 'une fonction f admette un développement limité d 'ordre 1 en 0, il faut et il sufit que f soit dérivable en O . Dans ce cas, on a 

$$
f (x) = f (0) + x f ^ {\prime} (0) + \mathcal {O} _ {0} (x).
$$

D . t t" emons ra ion $\trianglerighteq  ( 2 \pi $ 1 , . 1 <sup>.</sup> t <sup>(3)</sup>  a es eqmva ences smvan es : 

$$
\begin{array}{r c l} f \text {   est   continue   en   } 0 & \Longleftrightarrow & \lim _ {x \to 0} \bigl (f (x) - f (0) \bigr) = 0 \\ & \Longleftrightarrow & f (x) - f (0) = \mathcal {O} _ {0} (1) \quad \text { au   voisinage   de   } 0. \end{array}
$$

On en déduit que si f est continue en 0 alors elle admet un développement limité d'ordre 0 en 0 de partie régulière $f ( 0 )$ . Réciproquement , supposons que f admette un développement limité d'ordre 0 en O. Il existe dans ce cas un voisinage V de 0 , un polynôme P de degré au plus 0 et une application E définie sur $V \setminus \{ 0 \}$ tels que pour tout $x \in V \setminus$ { O } 

$$
f (x) = P (x) + \epsilon (x) \quad \text { et } \quad \lim _ {x \to 0} \epsilon (x) = 0.
$$

On en déduit que l'application f admet pour limite en 0 le réel $P ( 0 )$ . Elle est 

ç: On a les équivalences suivantes : 

$$
\begin{array}{r c l} f \text {est derivable en 0} & \Longleftrightarrow & \lim _ {x \to 0} \frac {f (x) - f (0)}{x} = f ^ {\prime} (0) \\ & \Longleftrightarrow & \frac {f (x) - f (0)}{x} - f ^ {\prime} (0) = \mathcal {O} _ {0} (1) \text {au voisinage de 0} \\ & \Longleftrightarrow & f (x) = f (0) + x   f ^ {\prime} (0) + \mathcal {O} _ {0} (x) \text {au voisinage de 0}. \end{array}
$$

On en déduit que si f est dérivable en 0 alors elle admet un développement limité d 'ordre 1 en 0 de partie régulière $f ( 0 ) + x f ^ { \prime } ( 0 )$ . Réciproquement , suppo • l sons que f admette un développement limité d 'ordre 1 en O. Elle admet aussi un développement limité d'ordre 0 en 0 et, d'après la première partie de la dé- monstration, f est continue en O . Par ailleurs , d ' après la définition 17. 1 , il existe un voisinage V de 0, un polynôme P de degré au plus 1 et une application f définie sur $V \setminus \{ 0 \}$ tels que pour tout $x \in V \setminus \{ 0 \}$ 

$$
f (x) = P (x) + x \epsilon (x) \quad \text { et } \quad \lim _ {x \to 0} \epsilon (x) = 0.
$$

Le polynôme P est de la forme $P = f ( 0 ) + \alpha X$ avec $\alpha \in \mathbb { R }$ On en déduit que 

$$
\frac {f (x) - f (0)}{x} = \alpha + \epsilon (x)
$$

et par conséquent que 

$$
\lim _ {x \to 0} \frac {f (x) - f (0)}{x} = \alpha .
$$

Cela permet de conclure que f est dérivable en 0 , de nombre dérivé a en O. 0 

## Remarques

1. La proposition 17.3 contient un abus de langage fréquent : la fonction f peut admettre un développement limité d'ordre n en 0 sans être définie en O. On ne peut pas alors vraiment parler de la continuité de f en O . Dans ce cas il faut lire : pour que f admette un développement limité d'ordre 0 en 0, il faut et il sufit que f soit prolongeable par continuité en O. Pour ne pas alourdir inutilement les énoncés nous ferons systématiquement cet abus de langage, en précisant les choses si nécessaire. 

2 On déduit de la proposition 17.3 qu'une fonction qui n 'est pas continue en 0 n'admet de développement limité à aucun ordre en 0 (c'est le cas par exemple de la fonction $x \mapsto \ln ( | x | ) )$ 

## Exemples

1. Considérons l'application f définie sur $\mathbb { R } ^ { * }$ par $f ( x ) = x + x ^ { 3 } \sin ( 1 / x ^ { 2 } )$ . Cette application admet un développement limité d'ordre 1 en 0 de partie régulière x. En efet, l'encadrement 

$$
\forall x \in \mathbb {R} ^ {*} \quad 0 \leqslant \left| x ^ {2} \sin \left(1 / x ^ {2}\right) \right| \leqslant x ^ {2}
$$

permet d 'établir que $\scriptstyle \operatorname* { l i m } _ { x \to 0 } x ^ { 2 }$ sin $( 1 / x ^ { 2 } ) = 0$ puis que 

$$
x ^ {3} \sin \left(1 / x ^ {2}\right) = \mathcal {O} _ {0} (x).
$$

On a donc $f ( x ) = x + \mathcal { O } _ { 0 } ( x )$ . D ' après la proposition 1 7 . 3 , la fonction f es prolongeable par continuité en 0 en posant $f ( 0 ) = 0$ et que ce prolongemen est dérivable en 0 de dérivée $f ^ { \prime } ( 0 ) = 1$ 

2 . Considérons l'application f définie sur $\mathbb { R } ^ { \ast }$ par $f ( x ) = x ^ { 2 } \ln ( | x | )$ . Cette ap plication est prolongeable par continuité en 0 en posant $f ( 0 ) = 0$ . Elle est dérivable en 0 de dérivée 0 puisque 

$$
\lim _ {x \to 0} {\frac {f (x) - f (0)}{x}} = \lim _ {x \to 0} x \ln (| x |) = 0.
$$

Elle admet donc un développement limité d'ordre 1 en 0 de partie régulière nulle. Par contre, f n'admet pas de développement limité d'ordre 2 en O ; en efet, si f admettait un développement limité d'ordre 2 en 0, celui-ci serait de la forme $a x ^ { 2 } + x ^ { 2 } \epsilon ( x )$ avec $a \in \mathbb { R }$ et $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon ( x ) = 0 . \mathrm { O r } } \end{array}$ 

$$
\epsilon (x) = \frac {f (x) - a x ^ {2}}{x ^ {2}} = \ln (| x |) - a
$$

et quelle que soit la valeur de $^ { a , }$ cette quantité ne tend pas vers 0 lorsque x tend vers O . 

Pour $\mathbf { n } \geqslant { \mathbf { 2 } }$ une application peut admettre un développement limité d 'ordre n en 0 sans être n fois dérivable en 0 comme le montre l'exemple suivant. L'application 

$$
f: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} x + x ^ {3} \sin (1 / x ^ {2}) & \quad \text { si } x \neq 0 \\ 0 & \quad \text { si } x = 0 \end{array} \right.
$$

est continue sur IR, dérivable sur IR, de dérivée l'application (à vérifier à titre d'exercice) , 

$$
f ^ {\prime}: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 1 + 3 x ^ {2} \sin (1 / x ^ {2}) - 2 \cos (1 / x ^ {2}) & \quad \text { si } x \neq 0 \\ 1 & \quad \text { si } x = 0 \end{array} \right..
$$

L'application f admet un développement limité d'ordre 2 en 0 de partie régulière x (voir l'exemple précédent) . Cependant f n'est pas deux fois dé- rivable en 0 car $f ^ { \prime }$ n 'est pas continue <5J à l 'origine (cela est dû au terme $2 \cos ( 1 / x ^ { 2 } )$ qui n'a pas de limite quand x tend vers 0) 

On peut se demander à quelle condition une fonction admet un développement limité d'ordre n en 0 pour $n \geqslant 2$ . La réponse est donnée par le théorème de Taylor-Young. Ce théorème est également l'outil de base pour calculer un développement limité. 

## 17.2 Le théorème de Taylor-Young

THÉORÈME 17.1 (Formule de Taylor-Young<sup><6l</sup> ) Soient f une application définie sur un intervalle ouvert I, $n \in \mathbb { N } ^ { * }$ et $x _ { 0 } \in I$ O n suppose que f est $\left( n - 1 \right)$ fois dérivable sur I e t admet une dérivée n-ième en xo . Pour tout $x \in I _ { : }$ , on a 

$$
f (x) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (x _ {0})}{k !} (x - x _ {0}) ^ {k} + \mathcal {O} _ {x _ {0}} ((x - x _ {0}) ^ {n}).
$$

Cette relation est appelée formule de Taylor- Young à l 'ordre n . 

Démonstration Nous allons montrer l e résultat e n utilisant u n raisonnement par récurrence. 

!?: Pour $n = 1 ,$ considérons une application f définie sur un intervalle ouvert I possédant une dérivée en $x _ { 0 } \in I .$ La quantité 

$$
\frac {f (x) - f \left(x _ {0}\right)}{x - x _ {0}} - f ^ {\prime} \left(x _ {0}\right) = \frac {f (x) - f \left(x _ {0}\right) - f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right)}{x - x _ {0}}
$$

admet pour limite 0 lorsque x tend vers xo car $\begin{array} { r } { f ^ { \prime } ( x _ { 0 } ) = \operatorname* { l i m } _ { x  x _ { 0 } } \frac { f ( x ) - f ( x _ { 0 } ) } { x - x _ { 0 } } } \end{array}$ Cela se traduit $\mathrm { p a r } ^ { ( \tau ) } f ( x ) - f ( x _ { 0 } ) - f ^ { \prime } ( x _ { 0 } ) ( x - x _ { 0 } ) = \mathcal { O } _ { x _ { 0 } } ( x - x _ { 0 } )$ . On a donc 

$$
f (x) = f (x _ {0}) + f ^ {\prime} (x _ {0}) (x - x _ {0}) + \mathcal {O} _ {x _ {0}} (x - x _ {0})
$$

et la formule de Taylor-Young à l'ordre 1 est vraie. 

!?: Supposons que la formule de Taylor-Young à l'ordre $( n - 1 )$ soit vraie et montrons qu'elle est également vraie à l'ordre n. Nous supposons donc que pour toute application g qui est $( n - 2 )$ fois dérivable sur I et qui admet une dérivée (n - 1 )-ième en x0 on ait 

$$
g (x) = \sum_ {k = 0} ^ {n - 1} \frac {g ^ {(k)} \left(x _ {0}\right)}{k !} \left(x - x _ {0}\right) ^ {k} + \mathcal {O} _ {x _ {0}} \left(\left(x - x _ {0}\right) ^ {n - 1}\right)
$$

et nous allons montrer que pour toute application f qui est (n - 1 ) fois dérivable sur I et qui admet une dérivée n-ième en xo on a 

$$
f (x) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (x _ {0})}{k !} (x - x _ {0}) ^ {k} + \mathcal {O} _ {x _ {0}} ((x - x _ {0}) ^ {n}).
$$

Considérons la fonction <P définie sur I par 

$$
\phi (x) = f (x) - \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} \left(x _ {0}\right)}{k !} \left(x - x _ {0}\right) ^ {k}.\tag{3}
$$

La formule de Taylor-Young à l'ordre n sera démontrée si l 'on établit q<sub>ue</sub> $\phi ( x ) = \mathcal { O } _ { x _ { 0 } } { \big ( } ( x - x _ { 0 } ) ^ { n } { \big ) }$ , autrement dit , si l 'on établit que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } \frac { \phi ( x ) } { ( x - x _ { 0 } ) ^ { n } } = \stackrel { . } { 0 } } \end{array}$ 

Pour montrer ce résultat nous allons avoir recours à la règle de $\mathrm { L ^ { \prime } H \hat { o } p i t a l } ^ { ( 8 ) }$ Puisque par hypothèse $f$ est $( n - 1 )$ fois dérivable sur I, d'après la rela tion (3) l ' application $\phi$ est également $( n - 1 )$ fois dérivable sur I et pour tout $i \in \left\{ 1 , \ldots , n - 1 \right\}$ , on a 

$$
\forall x \in I \quad \phi^ {(i)} (x) = f ^ {(i)} (x) - \sum_ {k = i} ^ {n} \frac {f ^ {(k)} \left(x _ {0}\right)}{(k - i) !} \left(x - x _ {0}\right) ^ {k - i}.\tag{4}
$$

On en déduit ${ \mathrm { q u e } } ^ { ( 9 ) } ~ \phi ^ { ( i ) } ( x _ { 0 } ) = 0$ pour tout $i \in \{ 1 , \ldots , n - 1 \}$ . Par ailleurs, d'après la relation (4) pour tout $x \in I$ on a 

$$
\begin{array}{r c l} \frac {\phi^ {(n - 1)} (x) - \phi^ {(n - 1)} (x _ {0})}{x - x _ {0}} & = & \frac {f ^ {(n - 1)} (x) - f ^ {(n - 1)} (x _ {0}) - f ^ {(n)} (x _ {0}) (x - x _ {0})}{x - x _ {0}} \\ & = & \underbrace {\frac {f ^ {(n - 1)} (x) - f ^ {(n - 1)} (x _ {0})}{x - x _ {0}}} _ {= \Delta_ {x _ {0}} (x)} - f ^ {(n)} (x _ {0}). \end{array}
$$

Puisque $f$ admet une dérivée n-ième en $x _ { 0 } .$ , la quantité $\Delta _ { x _ { 0 } } ( x )$ tend vers $f ^ { ( n ) } ( x _ { 0 } )$ lorsque x tend vers $x _ { 0 }$ . On en déduit que $\phi$ admet une dérivée n-ième en x0 qui prend la valeur O. On a donc établi que la fonction $\phi$ est $( n - 1 )$ fois dérivable sur I et qu 'elle admet une dérivée n-ième en $x _ { 0 }$ . Cela implique que la fonction $\phi ^ { \prime }$ est $( n - 2 )$ fois dérivable sur I et qu'elle admet une dérivée $( n - 1 )$ -ième en $x _ { 0 }$ . La fonction $\phi ^ { \prime }$ satisfait donc aux conditions de l'hypothèse de récurrence et on peut lui appliquer la formule de Taylor-Young à l'ordre $( n - 1 )$ . On obtient 

$$
\begin{array}{r c l} \phi^ {\prime} (x) & = & \sum_ {k = 0} ^ {n - 1} \frac {(\phi^ {\prime}) ^ {(k)} (x _ {0})}{k !} (x - x _ {0}) ^ {k} + \mathcal {O} _ {x _ {0}} ((x - x _ {0}) ^ {n - 1}) \\ & = & \sum_ {k = 0} ^ {n - 1} \frac {1}{k !} \underbrace {\phi^ {(k + 1)} (x _ {0})} _ {= 0} (x - x _ {0}) ^ {k} + \mathcal {O} _ {x _ {0}} ((x - x _ {0}) ^ {n - 1}) \\ & = & \mathcal {O} _ {x _ {0}} ((x - x _ {0}) ^ {n - 1}). \end{array}
$$

On a donc 

$$
\lim _ {x \rightarrow x _ {0}} \frac {\phi^ {\prime} (x)}{\left((x - x _ {0}) ^ {n}\right) ^ {\prime}} = \frac {1}{n} \lim _ {x \rightarrow x _ {0}} \frac {\phi^ {\prime} (x)}{(x - x _ {0}) ^ {n - 1}} = 0.
$$

Les fonctions $\phi$ et $r : x \mapsto ( x - x _ { 0 } ) ^ { n }$ étant continues et dérivables sur un voisinage de $x _ { 0 }$ et $\phi ( x _ { 0 } ) = r ( x _ { 0 } ) = 0 ,$ la règle de L'Hôpital indique que 

$$
\lim _ {x \rightarrow x _ {0}} \frac {\phi (x)}{(x - x _ {0}) ^ {n}} = \lim _ {x \rightarrow x _ {0}} \frac {\phi (x) - \phi (x _ {0})}{r (x) - r (x _ {0})} = \lim _ {x \rightarrow x _ {0}} \frac {\phi^ {\prime} (x)}{r ^ {\prime} (x)} = \lim _ {x \rightarrow x _ {0}} \frac {\phi^ {\prime} (x)}{\left((x - x _ {0}) ^ {n}\right) ^ {\prime}} = 0.
$$

On en conclut que $\phi ( x ) \ = \ \mathcal { O } _ { x _ { 0 } } ( ( x - x _ { 0 } ) ^ { n } )$ . L a formule d e Taylor-Young à l'ordre n est démontrée et le raisonnement par récurrence achevé. D 

Remarque Les hypothèses du théorème de Taylor-Young sont plus faibles que celles du théorème de Taylor-Lagrange (on ne suppose pas que $f ^ { ( n + 1 ) }$ existe sur !) , mais on $\mathbf { n } ^ { \prime } \mathbf { a }$ pas d'expression précise pour le reste (on sait seulement qu'il est négligeable devant $( x - x _ { 0 } ) ^ { n }$ au voisinage de $x _ { 0 } )$ 

La commande MAPLE taylor permet d'obtenir le développement de Taylor-Young à l'ordre n en x0 E lR d'une fonction f donnée. MAPLE note le reste de Taylor-Young à l'ordre n par $O ( ( x - x _ { 0 } ) ^ { n + 1 } )$ au lieu de $\mathcal { O } \big ( ( x - x _ { 0 } ) ^ { n } \big )$ comme cela est fait dans ce cours. 

> taylor ( s in (x) , x=0 , 5) ; 

$$
x - \frac {1}{6} x ^ {3} + \mathcal {O} (x ^ {5})
$$

> taylor ( s in (x) , x=Pi/2 , 5 ) ; 

$$
1 - \frac {1}{2} \left(x - \frac {\pi}{2}\right) ^ {2} + \frac {1}{2 4} \left(x - \frac {\pi}{2}\right) ^ {4} + \mathcal {O} \left(\left(x - \frac {\pi}{2}\right) ^ {5}\right)
$$

La commande convert de MAPLE permet d'isoler la partie polynomiale du développement de Taylor. 

> p : =unapply ( convert (taylor ( s in (x) , x=Pi/2 , 5) , polynom) , x) ; 

$$
p := x \longrightarrow 1 - \frac {1}{2} \left(x - \frac {\pi}{2}\right) ^ {2} + \frac {1}{2 4} \left(x - \frac {\pi}{2}\right) ^ {4}
$$

Cela permet d'observer graphiquement comment l a fonction polynomiale p correspondant à la partie polynomiale du développement de Taylor approche la fonction f considérée au voisinage du point $x _ { 0 }$ 

> plot ( [s in (x) , p (x) ] , x=-Pi/2 . . 3*Pi/2 , l inestyle= [ 1 , 2] ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/18fc57dcf7f2368beb75da8ea32438b1fd84b03f55f54967c9ae6e477491269c.jpg)


On observera sur la figure une caractéristique importante de l'approximation polynomiale par la formule de Taylor : la fonction polynomiale p approche assez bien la fonction $f$ au voisinage de $x _ { 0 }$ (on a même $p ( x _ { 0 } ) = f ( x _ { 0 } ) )$ mais la qualité de l'approximation se dégrade lorsque l'on $\mathbf { s } ^ { \prime } \mathbf { \dot { e } l o i g n e }$ de la valeur $x _ { 0 }$ 

COROLLAIRE 1 7 . 1 Une fonction f qui est n fois dérivable en 0 admet <sub>un</sub> développement limité d 'ordre n en 0 de la forme 

$$
f (x) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (0)}{k !} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}).
$$

## Remarques

1 . On déduit du théorème 1 7. 1 qu'une fonction de classe ${ \mathcal { C } } ^ { \infty }$ sur un voisinage de 0 admet des développements limités à tout ordre en O. 

2. Rappelons (voir le contre-exemple donné dans la section précédente) que la réciproque est fausse : une fonction peut admettre un développement limité d'ordre n en 0 sans être n fois dérivable en O 

La formule de Taylor-Young permet d'obtenir le développement limité d'ordre n en 0 de plusieurs fonctions usuelles. 

0 Considérons l'application $f : x \in \mathbb { R } \mapsto \mathbf { e } ^ { x }$ . Pour tout $k \in \mathbb { N } ,$ on a $f ^ { ( k ) } ( 0 ) = 1$ On e n déduit que l e développement limité d'ordre n e n 0 d e l a fonction exponentielle est : 

$$
\mathrm{e} ^ {x} = 1 + x + \frac {x ^ {2}}{2 !} + \dots + \frac {x ^ {n}}{n !} + \mathcal {O} _ {0} (x ^ {n}) = \sum_ {k = 0} ^ {n} \frac {x ^ {k}}{k !} + \mathcal {O} _ {0} (x ^ {n}).
$$

Considérons l'application $f : x \in \mathbb { R } \mapsto \sin ( x )$ . Pour tout entier pair $( \ell = 2 k$ avec $k \in \mathbb { N } )$ on a $\bar { f } ^ { ( \bar { \ell } ) } ( 0 ) = 0$ et pour tout entier e impair $( \ell = 2 k + 1$ avec $k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = ( - 1 ) ^ { k }$ . On en déduit que le développement limité d'ordre $2 p + 2$ en 0 de la fonction sinus est : 

$$
\begin{array}{r l r} \sin (x) & = & x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \ldots + (- 1) ^ {p} \frac {x ^ {2 p + 1}}{(2 p + 1) !} + \mathcal {O} _ {0} (x ^ {2 p + 2}) \\ & = & \sum_ {k = 0} ^ {p} (- 1) ^ {k} \frac {x ^ {2 k + 1}}{(2 k + 1) !} + \mathcal {O} _ {0} (x ^ {2 p + 2}). \end{array}
$$

On remarquera que le développement limité d'ordre $2 p + 1$ en 0 de la fonction sinus admet la même partie régulière que le développement limité d'ordre $2 p + 2$ en $0 ,$ cela en raison de la parité de la fonction sinus . 

0 Considérons l'application $f : x \in \mathbb { R } \mapsto \cos ( x )$ . Pour tout entier f, pair $( \ell = 2 k$ avec $k \in \mathbb { N } )$ on a ${ \bf \bar { \Lambda } } ^ { ( \ell ) } ( 0 ) = ( - 1 ) ^ { k }$ et pour tout entier f, impair $( \ell = 2 k + 1$ avec $k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = 0$ . On en déduit que le développement limité d'ordre $2 p { + } 1$ en 0 de la fonction cosinus est : 

$$
\begin{array}{r l r} \cos (x) & = & 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \ldots + (- 1) ^ {p} \frac {x ^ {2 p}}{(2 p) !} + \mathcal {O} _ {0} (x ^ {2 p + 1}) \\ & = & \sum_ {k = 0} ^ {p} (- 1) ^ {k} \frac {x ^ {2 k}}{(2 k) !} + \mathcal {O} _ {0} (x ^ {2 p + 1}). \end{array}
$$

On remarquera que le développement limité d'ordre $2 p$ en 0 de la fonction cosinus admet la même partie régulière que le développement limité d'ordre $2 p + 1$ en 0, cela en raison de la parité de la fonction cosinus. 

0 Considérons l'application $f : x \in \mathbb { R } \mapsto \mathrm { s h } ( x )$ . Pour tout entier pair $( \ell = 2 k$ avec $k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = 0$ et pour tout entier f, impair $( \ell = 2 k + 1 , k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = 1$ . On en déduit que le développement limité d'ordre $n = 2 p { + } 2 , p \in \mathbb { N }$ en 0 de la fonction sinus hyperbolique est : 

$$
\begin{array}{r l r} \mathrm{sh} (x) & = & x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \ldots + \frac {x ^ {2 p + 1}}{(2 p + 1) !} + \mathcal {O} _ {0} (x ^ {2 p + 2}) \\ & = & \sum_ {k = 0} ^ {p} \frac {x ^ {2 k + 1}}{(2 k + 1) !} + \mathcal {O} _ {0} (\dot {x} ^ {2 p + 2}). \end{array}
$$

On remarquera que le développement limité d 'ordre $n = 2 p + 1 , p \in \mathbb { N } ,$ en 0 de la fonction sinus hyperbolique admet la même partie régulière que le développement limité d'ordre $n = 2 p + 2 , p \in \mathbb { N }$ , en 0, cela en raison de la parité de la fonction sinus hyperbolique. 

0 Considérons l'application $f : x \in \mathbb { R } \mapsto \mathrm { c h } ( x )$ . Pour tout entier f, pair $( \ell = 2 k$ avec $k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = 1$ et pour tout entier impair $( \ell = 2 k + 1 \mathrm { a v e c } k \in \mathbb { N } )$ on a $f ^ { ( \ell ) } ( 0 ) = 0$ . On en déduit que le développement limité d'ordre $2 p + 1$ en 0 de la fonction cosinus hyperbolique est : 

$$
\begin{array}{r l r} \operatorname{ch} (x) & = & 1 + \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \ldots + \frac {x ^ {2 p}}{(2 p) !} + \mathcal {O} _ {0} (x ^ {2 p + 1}) \\ & = & \sum_ {k = 0} ^ {p} \frac {x ^ {2 k}}{(2 k) !} + \mathcal {O} _ {0} (x ^ {2 p + 1}). \end{array}
$$

On remarquera que le développement limité d'ordre $2 p$ en 0 de la fonction cosinus admet la même partie régulière que le développement limité d'ordr $2 p + 1 \ \mathrm { e n \ 0 } ,$ cela en raison de la parité de la fonction cosinus. 

0 Considérons l'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto 1 / ( 1 - x )$ . Par récurrence, o<sub>n</sub> vérifie que pour tout $k \in \mathbb { N } ^ { * }$ , on a $f ^ { ( k ) } : x \in ] - 1 , 1 [ \mapsto k ! / ( 1 - x ) ^ { k + 1 }$ . On en déduit le développement limité suivant : 

$$
\frac {1}{1 - x} = 1 + x + x ^ {2} + \dots + x ^ {n} + \mathcal {O} _ {0} (x ^ {n}) = \sum_ {k = 0} ^ {n} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}).
$$

0 Considérons l'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto 1 / ( 1 + x )$ . On vérifie que pour tout $k \in \mathbb { N } ^ { * }$ , on a $f ^ { ( k ) } : x \in \big { 1 - 1 , \dot { 1 } \big [ \mapsto ( - \dot { 1 } ) ^ { k } k ! / ( 1 - x ) ^ { k + 1 } }$ . On en déduit le développement limité suivant : 

$$
\begin{array}{r c l} \frac {1}{1 + x} & = & 1 - x + x ^ {2} + \ldots + (- 1) ^ {n} x ^ {n} + \mathcal {O} _ {0} (x ^ {n}) \\ & = & \sum_ {k = 0} ^ {n} (- 1) ^ {k} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}). \end{array}
$$

0 De mamere plus générale, pour $\alpha \in \mathbb { R }$ considérons l 'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto ( 1 + x ) ^ { \alpha }$ qui est une application de classe ${ \mathcal { C } } ^ { \infty }$ sur ] - 1 , 1 [. On vérifie par récurrence que pour tout $k \in \mathbb N$ , 

$$
f ^ {(k)}: x \in ] - 1, 1 [ \longmapsto \alpha (\alpha - 1) \dots (\alpha - k + 1) (1 + x) ^ {\alpha - k}.
$$

On en déduit le développement limité suivant : 

$$
\begin{array}{r c l} (1 + x) ^ {\alpha} & = & 1 + \alpha x + \alpha (\alpha - 1) \frac {x ^ {2}}{2 !} + \dots \\ & & \dots + \alpha (\alpha - 1), \dots (\alpha - n + 1) \frac {x ^ {n}}{n !} + \mathcal {O} _ {0} (x ^ {n}). \end{array}
$$

## 1 7.3 Opérations sur les développements limités

Lorsque l'application f a une expression un peu plus compliquée que celles envisagées jusqu'ici, la formule de Taylor-Young conduit rapidement à des calculs longs et compliqués. Le calcul des dérivées successives devient pénible lorsque l'ordre de dérivation s 'élève. Aussi , en pratique, on utilise rarement la formule de Taylor-Young et on préfère déduire le développement limité de la fonction considérée de ceux de fonctions plus simples par diverses « opérations » . 

## 17.3.1 Opérations algébriques

```txt
PROPOSITION 17.4 Soient f et g deux fonctions admettant des développements limités de même ordre n en 0, de parties régulières respectives P et Q.
✗ Pour tout (α,β) ∈ ℝ², la fonction αf + βg admet un développement limité d'ordre n en 0 de partie régulière αP + βQ.
✗ La fonction f × g admet un développement limité d'ordre n en 0 dont la partie régulière est obtenue en conservant les monômes de degré au plus égal à n du polynôme P × Q.
✗ Si g(0) ≠ 0 alors la fonction f/g admet un développement limité d'ordre n en 0 dont la partie régulière est le quotient de la division selon les puissances croissantes à l'ordre n de P par Q. 
```

Démonstration � Les deux premières assertions se démontrent aisément en utilisant la définition 1 7 . 1 et l 'unicité du développement limité . 

!?: Démontrons la troisième assertion. Par hypothèse, f admettant un développement limité d'ordre $_ n$ en 0 de partie régulière $P ,$ il existe un voisinage $V _ { 1 }$ de 0 et une application $\epsilon _ { 1 }$ définie sur $V _ { 1 } \setminus \{ 0 \}$ tels que pour tout $x \in V _ { 1 } \setminus \{ 0 \}$ 

$$
f (x) = P (x) + x ^ {n} \epsilon_ {1} (x) \quad \text { et } \quad \lim _ {x \to 0} \epsilon_ {1} (x) = 0.
$$

Puisque g admet un développement limité en 0, d'après la proposition 1 7.3 , g est continue en O. De plus , comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } g ( x ) \neq 0 , } \end{array}$ , on peut trouver, d'après la proposition 13. 16, page 620 , un voisinage $V _ { 2 }$ de 0 sur lequel $g$ ne s'annule pas . D ' autre part , il existe un voisinage $V _ { 3 }$ de 0 et une application $\epsilon _ { 2 }$ définie sur $V _ { 3 } \setminus \{ 0 \}$ tels que pour tout $x \in V _ { 3 } \setminus \{ 0 \}$ 

$$
g (x) = Q (x) + x ^ {n} \epsilon_ {2} (x) \quad \text { et } \quad \lim _ {x \to 0} \epsilon_ {2} (x) = 0.
$$

On a $Q ( 0 ) = g ( 0 ) \neq 0$ ; on peut donc efectuer la division selon les puissances $Q : \mathrm { i l }$ existe $( U , R ) \in \mathbb { R } [ X ] ^ { 2 }$ tel que 

$$
P = Q \times U + X ^ {n + 1} \times R \quad \text {   avec   } \deg (U) \leqslant n.
$$

Pour $x \in V = V _ { 1 } \cap V _ { 2 } \cap V _ { 3 } ,$ , on obtient 

$$
\begin{array}{r l} \frac {f (x)}{g (x)} & = \frac {P (x) + x ^ {n} \epsilon_ {1} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)} = \frac {Q (x) U (x) + x ^ {n + 1} R (x) + x ^ {n} \epsilon_ {1} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)} \\ & = \frac {Q (x) U (x) + x ^ {n} U (x) \epsilon_ {2} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)} + \frac {- x ^ {n} U (x) \epsilon_ {2} (x) + x ^ {n + 1} R (x) + x ^ {n} \epsilon_ {1} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)} \\ & = U (x) + x ^ {n} \frac {- U (x) \epsilon_ {2} (x) + x R (x) + \epsilon_ {1} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)}. \end{array}
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon _ { 1 } ( x ) = 0 , \operatorname* { l i m } _ { x  0 } \epsilon _ { 2 } ( x ) = 0 \mathrm { ~ e t ~ } Q ( 0 ) \neq 0 , } \end{array}$ le terme 

$$
\epsilon_ {3} (x) = \frac {- U (x) \epsilon_ {2} (x) + x R (x) + \epsilon_ {1} (x)}{Q (x) + x ^ {n} \epsilon_ {2} (x)}
$$

a pour limite 0 lorsque x tend vers O. On a donc établi que pour tout $x \in V$ , 

$$
\frac {f (x)}{g (x)} = U (x) + x ^ {n} \epsilon_ {3} (x) \qquad \text {   avec   } \quad \deg (U) \leqslant n \quad \text {   et   } \quad \lim _ {x \to 0} \epsilon_ {3} (x) = 0.
$$

Cela constitue un développement limité d'ordre n en 0 de $f / g$ et puisque le développement limité d'une fonction en un point et à un ordre donnés est unique, cela constitue le développement limité d'ordre n en 0 de $f / g$ D 

Exemple Les fonctions sinus et cosinus admettent pour développements limités en 0 à l 'ordre 3 , 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3}) \qquad \mathrm{et} \qquad \cos (x) = 1 - \frac {x ^ {2}}{2 !} + \mathcal {O} _ {0} (x ^ {3}).
$$

D ' après l a proposition 1 7 .4, les développements limités à l'ordre 3 en O pour les fonctions sin + cos et sin x cos s 'obtiennent de la manière suivante : 

$$
\begin{array}{r l} & {\sin (x) + \cos (x) = \left(x - \frac {x ^ {3}}{3 !}\right) + \left(1 - \frac {x ^ {2}}{2 !}\right) + \mathcal {O} _ {0} (x ^ {3})} \\ & {\qquad = 1 + x - \frac {x ^ {2}}{2 !} - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3});} \\ & {\sin (x) \times \cos (x) = \left(x - \frac {x ^ {3}}{3 !}\right) \times \left(1 - \frac {x ^ {2}}{2 !}\right) + \mathcal {O} _ {0} (x ^ {3})} \\ & {\qquad = x - \frac {x ^ {3}}{2 !} - \frac {x ^ {3}}{3 !} + \underbrace {\frac {x ^ {5}}{1 2}} _ {= \mathcal {O} _ {0} (x ^ {3})} + \mathcal {O} _ {0} (x ^ {3}) = x - \frac {2 x ^ {3}}{3} + \mathcal {O} _ {0} (x ^ {3}).} \end{array}
$$

EXERCICE 1 Montrer que le développement limité d'ordre 3 en 0 de la fonction $x \mapsto \operatorname { c h } ( x ) \sin ( x )$ a pour partie régulière $x + { \textstyle { \frac { 1 } { 3 } } } x ^ { 3 }$ 

Exemple Déterminons le développement limité d'ordre 3 en 0 de la fonction tangente. Pour $\textstyle x \in ] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [$ on a $\tan ( x ) = \sin ( x ) / \cos ( x )$ et les fonctions sinus et cosinus admettent en 0 pour développements limités d'ordre 3 : 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3}) \qquad \mathrm{et} \qquad \cos (x) = 1 - \frac {x ^ {2}}{2 !} + \mathcal {O} _ {0} (x ^ {3}).
$$

Puisque cos $( 0 ) \ = \ 1 \ \neq \ 0 .$ , on peut efectuer la division selon les puissances croissantes à l'ordre 3 de $\textstyle { \mathcal { x } } - { \frac { 1 } { 6 } } x ^ { 3 }$ par $1 - { \textstyle { \frac { 1 } { 2 } } } x ^ { 2 }$ 

$$
\begin{array}{c} \left| \begin{array}{c} 1 - \frac {1}{2} X ^ {2} \\ \overline {{\overline {{X + \frac {1}{3} X ^ {3}}}}} \\ \frac {\frac {1}{3} X ^ {3}}{- (\frac {1}{3} X ^ {3} - \frac {1}{6} X ^ {5})} \\ \frac {\frac {1}{6} X ^ {5}} \end{array} \right| \\ \hline \end{array}
$$

Le développement limité d 'ordre 3 en 0 de la fonction tangente est donc 

$$
\tan (x) = x + \frac {x ^ {3}}{3} + \mathcal {O} _ {0} (x ^ {3}).
$$

On remarquera par ailleurs que, puisque l a fonction tangente est impaire, la partie régulière du développement limité d 'ordre 4 en 0 de la fonction tangente est également $x + { \textstyle { \frac { 1 } { 3 } } } x ^ { 3 }$ 

Si $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } g ( x ) = 0 } \end{array}$ alors la fonction $f / g$ peut admettre un développement limité d'ordre n en 0 mais celui-ci ne peut pas être calculé par division selon les puissances croissantes car la valuation de $Q$ est alors non nulle (on a $Q ( 0 ) = 0 )$ et la division selon les puissances croissantes n 'est pas définie dans ce cas . 

Ainsi le développement limité d'ordre 3 en 0 de la fonction $x \mapsto \sin ( x ) / x$ ne peut être calculé par division suivant les puissances croissantes . Par contre ce développement limité existe. En efet, il existe une application E définie sur lR. telle que pour tout $x \in \mathbb { R }$ 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + x ^ {4} \epsilon (x) \quad \text {   avec   } \lim _ {x \to 0} \epsilon (x) = 0.
$$

On en déduit que pour tout $x \in \mathbb { R } ^ { * }$ ， 

$$
\frac {\sin (x)}{x} = 1 - \frac {x ^ {2}}{6} + x ^ {3} \epsilon (x) \quad \text {   avec   } \lim _ {x \to 0} \epsilon (x) = 0.
$$

La fonction $x \mapsto \sin ( x ) / x$ admet donc un développement limité d'ordre 3 en 0 de partie régulière $1 - { \frac { 1 } { 6 } } x ^ { 2 }$ . On remarquera que l'on a dû utiliser le développement <sup>li</sup>mité d'ordre 4 en 0 de la fonction sinus pour obtenir ce développement limité d'ordre 3 en O. 

EXERCICE 2 Montrer que le développement limité d'ordre 5 en 0 de <sub>la</sub> fonction tangente est 

$$
\tan (x) = x + \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5})
$$

et que le développement limité d'ordre 5 en 0 de la fonction tangente hyperbolique est 

$$
\operatorname{th} (x) = x - \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5}).
$$

En déduire le développement limité d'ordre 5 en 0 de la fonction $\textstyle x \mapsto { \frac { \tan ( x ) } { \tan ( x ) } }$ 

PROPOSITION 1 7 . 5 Soient f et g deux fonctions admettant des développements limités de même ordre n en 0, de parties régulières respectives P et Q . Si $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = 0 } \end{array}$ alors la fonction g o f admet un développement limité d 'ordre n en 0 dont la partie régulière est obtenue en conservant les monômes de degré au plus égal à n de la fonction polynomiale $x \mapsto Q ( P ( x ) )$ 

Démonstration Ce résultat est admis. O n pourra rédiger la démonstration en s 'inspirant de la démonstration de la proposition 1 7.4. D 

## Exemples

1 . La fonction $g : x \mapsto { \textstyle { \frac { 1 } { 1 + x } } }$ admet pour développement limité d'ordre 4 en 0 $g ( x ) = 1 - x + x ^ { 2 } - x ^ { 3 } + \stackrel { . . . } { x ^ { 4 } } + \mathcal { O } _ { 0 } ( x ^ { 4 } )$ et la fonction polynomiale $f : x \mapsto x ^ { 2 }$ , qui vaut 0 en $0 ,$ est égale à la partie régulière de son développement limité d'ordre 4 en O. On en déduit que 

$$
g (f (x)) = \frac {1}{1 - x ^ {2}} = 1 - x ^ {2} + (x ^ {2}) ^ {2} + \mathcal {O} _ {0} (x ^ {4}) = 1 - x ^ {2} + x ^ {4} + \mathcal {O} _ {0} (x ^ {4}).
$$

2 . Les fonctions sinus et exponentielle admettent en 0 pour développements limités : 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {4}) \qquad \mathrm{et} \qquad \mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2 !} + \frac {u ^ {3}}{3 !} + \frac {u ^ {4}}{4 !} + \mathcal {O} _ {0} (u ^ {4}).
$$

On a $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \sin ( x ) = 0 } \end{array}$ . O n obtient donc l e développement limité d'ordre 4 en 0 suivant pour la fonction $h : x \mapsto \exp ( \sin ( x ) )$ , 

$$
\begin{array}{r l} & h (x) = 1 + \left(x - \frac {x ^ {3}}{3 !}\right) + \frac {1}{2 !} \left(x - \frac {x ^ {3}}{3 !}\right) ^ {2} + \frac {1}{3 !} \left(x - \frac {x ^ {3}}{3 !}\right) ^ {3} + \frac {1}{4 !} \left(x - \frac {x ^ {3}}{3 !}\right) ^ {4} + \mathcal {O} _ {0} (x ^ {4}) \\ & \qquad = 1 + \left(x - \frac {x ^ {3}}{3 !}\right) + \frac {1}{2 !} \left(x - \frac {x ^ {4}}{3}\right) + \frac {1}{3 !} \left(x ^ {3}\right) + \frac {1}{4 !} \left(x ^ {4}\right) + \mathcal {O} _ {0} (x ^ {4}) \\ & \qquad = 1 + x + \frac {x ^ {2}}{2} - \frac {x ^ {4}}{8} + \mathcal {O} _ {0} (x ^ {4}). \end{array}
$$

Bien entendu, il est inutile de développer complètement chacun des termes $\textstyle \left( x - { \frac { 1 } { 3 ! } } x ^ { 3 } \right) ^ { k }$ selon la formule du binôme de Newton. On se contente d'écrire les monômes de degré strictement inférieur à 5. Les autres termes, négligeables au voisinage de 0 devant $x ^ { 4 }$ , sont pris en compte dans le reste $o _ { 0 } ( x ^ { 4 } )$ 

Une source fréquente d'erreur est due à l'utilisation d e l a proposition 17.5 alors que $\textstyle \operatorname* { l i m } _ { x \to 0 } f ( x ) \neq 0$ 

Pour calculer le développement limité d'ordre 4 en 0 de $h : x \mapsto \mathrm { e } ^ { \cos ( x ) }$ on ne peut pas procéder de la même manière que pour celui de $x \mapsto \operatorname { e } ^ { \sin ( x ) }$ puisque $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \cos ( x ) = 1 } \end{array}$ . Pour mener à bien ce calcul, on remarque que 

$$
\exp (\cos (x)) = \mathrm{e} \exp (\cos (x) - 1),
$$

que l a fonction $f : x \mapsto \cos ( x ) - 1$ a pour limite 0 en 0 et a pour développement limité d 'ordre 4 en $0 : \cos ( x ) - 1 = - x ^ { 2 } / 2 ! + x ^ { 4 } / 4 ! + { \mathcal O } _ { 0 } ( x ^ { 4 } )$ . En utilisant la proposition 1 7 .5 , on obtient 

$$
\begin{array}{r l} & {\mathrm{e} ^ {\cos (x) - 1} = 1 + \left(- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) + \frac {1}{2 !} \left(- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {2} + \frac {1}{3 !} \left(- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {3}} \\ & {\qquad + \frac {1}{4 !} \left(- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {4} + \mathcal {O} _ {0} (x ^ {4})} \\ & {\qquad = 1 + \left(- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) + \frac {1}{2 !} \left(\frac {x ^ {4}}{4}\right) + \mathcal {O} _ {0} (x ^ {4})} \\ & {\qquad = 1 - \frac {x ^ {2}}{2} + \frac {x ^ {4}}{6} + \mathcal {O} _ {0} (x ^ {4}).} \end{array}
$$

On en déduit que le développement limité d'ordre 4 en 0 de $h : x \mapsto \mathrm { e } ^ { \cos ( x ) }$ est 

$$
\mathrm{e} ^ {\cos (x)} = \mathrm{e} \mathrm{e} ^ {\cos (x) - 1} = \mathrm{e} - \frac {\mathrm{e} x ^ {2}}{2} + \frac {\mathrm{e} x ^ {4}}{6} + \mathcal {O} _ {0} (x ^ {4}).
$$

Comme la fonction h est paire, la partie régulière de son développement limité en 0 ne contient que des monômes de degré pair. On a donc sans calcu supplémentaire le développement limité d'ordre 5 en 0 de h : 

$$
\mathrm{e} ^ {\cos (x)} = \mathrm{e} - \frac {\mathrm{e} x ^ {2}}{2} + \frac {\mathrm{e} x ^ {4}}{6} + \mathcal {O} _ {0} (x ^ {5}).
$$

Même en développant tous les termes $\textstyle ( - { \frac { x ^ { 2 } } { 2 ! } } + { \frac { x ^ { 4 } } { 4 ! } } ) ^ { k }$ par la formule du binôme de Newton, on ne peut obtenir mieux que le développement limité d'ordre 5 en 0 de h. En efet , la présence d 'un terme $- \textstyle { \frac { 1 } { 4 8 } } { \bar { x ^ { 6 } } }$ n'indique pas que le développement limité a été efectué à l'ordre 6 car tous les monômes de degré 6 dans le calcul du développement limité à l'ordre 6 ne sont pas pris en compte. 

Conformément à ce qui est précisé dans la proposition 17.5, pour obtenir le développement limité d'ordre 6 en 0 de la fonction h, il faut partir des développement limité d'ordre 6 en 0 suivants : 

$$
\mathrm{e} ^ {u} = \sum_ {k = 0} ^ {6} \frac {u ^ {k}}{k !} + \mathcal {O} _ {0} (u ^ {6}) \quad \text {et} \quad \cos (x) - 1 = - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} - \frac {x ^ {6}}{6 !} + \mathcal {O} _ {0} (x ^ {6}).
$$

La proposition 17.5 indique que 

$$
\begin{array}{c} \mathrm{e} ^ {\cos (x) - 1} = \sum_ {k = 0} ^ {6} \frac {1}{k !} \Big (- \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} - \frac {x ^ {6}}{6 !} \Big) ^ {k} + \mathcal {O} _ {0} (x ^ {6}) \\ = 1 - \frac {x ^ {2}}{2} + \frac {x ^ {4}}{6} - \frac {3 1 x ^ {6}}{7 2 0} + \mathcal {O} _ {0} (x ^ {6}). \end{array}
$$

Le calcul $\mathrm { \vec { d } } ^ { \prime } \mathrm { u n }$ développement limité nécessite donc de la rigueur. 

EXERCICE 3 Déterminer l'expression du développement limité d'ordre 4 en 0 de l'application $h : x \in \left] - 1 , 1 [ \mapsto - 1 / ( 1 + x ) ^ { 2 } \right.$ en utilisant la décom position $h = g \circ f$ où 

$$
f: x \in \mathbb {R} \longmapsto x ^ {2} + 2 x \quad \text {et} \quad g: y \in ] - 1, 1 [ \longmapsto - \frac {1}{1 + y}.
$$

## 17.3.2 Dérivation et primitivation d'un développement limité

PROPOSITION 1 7 .6 (Primitivation d'un développement limité) Soit f une fonction dérivable sur un intervalle ouvert contenant O . 

Si $f ^ { \prime }$ admet u n développement limité d 'ordre n e n 0 d e partie régulière P alors f admet un développement limité d 'ordre $( n + 1 )$ en 0 dont la partie régulière est la primitive de $P$ qui vaut $f ( 0 )$ en O . A utrement dit, f admet un développement limité d 'ordre $( n + 1 )$ en 0 de la forme 

$$
f (x) = f (0) + \int_ {0} ^ {x} P (t) \mathrm{d} t + \mathcal {O} _ {0} (x ^ {n + 1}).
$$

Démonstration D 'après la définition 17. 1 , puisque $f ^ { \prime }$ admet un développement limité d 'ordre n en 0 de partie régulière $P ,$ il existe un voisinage V de 0 et une application E définie sur $V \setminus \{ 0 \}$ tels que 

$$
\forall x \in V \setminus \{0 \} \quad f ^ {\prime} (x) = P (x) + x ^ {n} \epsilon (x)\tag{5}
$$

avec $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \epsilon ( x ) = 0 } \end{array}$ . Le polynôme $P$ est de degré au plus n. D 'après la proposition 1 7 .3 , $f ^ { \prime }$ est continue sur V. D 'autre part, pour $x \in V$ on $\bar { \mathsf { a } } ^ { ( 1 1 ) }$ 

$$
f (x) = f (0) + \int_ {0} ^ {x} f ^ {\prime} (t) \mathrm{d} t = f (0) + \int_ {0} ^ {x} P (t) \mathrm{d} t + \int_ {0} ^ {x} t ^ {n} \epsilon (t) \mathrm{d} t.
$$

Soit Q la fonction polynomiale de degré au plus $( n + 1 )$ définie par la relation $\begin{array} { r } { Q ( x ) = f ( 0 ) + \int _ { 0 } ^ { x } P ( t ) } \end{array}$ dt. Pour démontrer la proposition 17.6, nous devons montrer que la quantité $\textstyle \int _ { 0 } ^ { x } t ^ { n } \epsilon ( t )$ dt est négligeable devant $x ^ { n + 1 }$ au voisinage de O. Pour $x \in V ,$ , on a 

$$
\int_ {0} ^ {x} t ^ {n} \epsilon (t) \mathrm{d} t = f (x) - Q (x)
$$

et la fonction $\phi ~ = ~ f - Q$ est continue et dérivable sur V. Montrer que $\phi ( x ) = \mathcal { O } _ { 0 } ( x ^ { n + 1 } )$ revient à montrer que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \phi ( x ) / x ^ { n + 1 } = 0 . } \end{array}$ 

D 'après le théorème des accroissements finis , il existe un réel $c _ { x }$ dans l 'intervalle ouvert d'extrémités 0 et x tel que, 

$$
\phi (x) = \underbrace {\phi (0)} _ {= 0} + x \phi^ {\prime} (c _ {x}) = x \left(f ^ {\prime} (c _ {x}) - \underbrace {Q ^ {\prime} (c _ {x})} _ {= P (c _ {x})}\right) = x \left(f ^ {\prime} (c _ {x}) - P (c _ {x})\right).
$$

En utilisant la relation (5) , on en déduit que pour $x \in V \setminus \{ 0 \}$ 

$$
\frac {\phi (x)}{x ^ {n + 1}} = \frac {f ^ {\prime} \left(c _ {x}\right) - P \left(c _ {x}\right)}{x ^ {n}} = \frac {c _ {x} ^ {n} \epsilon \left(c _ {x}\right)}{x ^ {n}} = \left(\frac {c _ {x}}{x}\right) ^ {n} \epsilon \left(c _ {x}\right).
$$

L e réel $c _ { x }$ appartenant à l'intervalle ouvert d'extrémités 0 e t $x ,$ on a 

$$
0 \leqslant \left(\frac {c _ {x}}{x}\right) ^ {n} \leqslant 1 \quad \text { et } \quad \lim _ {x \to 0} c _ {x} = 0.
$$

Puisque lim $_ { \ t i  0 } \epsilon ( t ) \ = \ 0$ , on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } ( c _ { x } / x ) ^ { n } \epsilon ( c _ { x } ) \ = \ 0 } \end{array}$ et par conséquent que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \phi ( x ) / x ^ { n + 1 } = 0 } \end{array}$ . La proposition est démontrée. □ 

La proposition 1 7.6 permet d'obtenir les développements limités d'ordre n en 0 de plusieurs fonctions usuelles . 

0 La dérivée de l'application $f : x \in \left] - 1 , + \infty \right[ \mapsto \ln ( 1 + x )$ admet pour développement limité d'ordre $n - 1$ en 0, 

$$
f ^ {\prime} (x) = \frac {1}{1 + x} = \sum_ {k = 0} ^ {n - 1} (- 1) ^ {k} x ^ {k} + \mathcal {O} _ {0} (x ^ {n - 1}).
$$

Puisque $f ( 0 ) = 0 ,$ , on obtient le développement limité suivant . 

$$
\begin{array}{r c l} \ln (1 + x) & = & x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} + \ldots + (- 1) ^ {n - 1} \frac {x ^ {n}}{n} + \mathcal {O} _ {0} (x ^ {n}) \\ & = & \sum_ {k = 1} ^ {n} (- 1) ^ {k - 1} \frac {x ^ {k}}{k} + \mathcal {O} _ {0} (x ^ {n}). \end{array}
$$

0 $\mathrm { L a }$ dérivée de l'application $f : x \in \big \vert - \infty , 1 \big \vert \mapsto \ln ( 1 - x )$ <sup>admet</sup> <sup>pour</sup> développement limité d'ordre $n - 1$ en 0, 

$$
f ^ {\prime} (x) = - \frac {1}{1 - x} = - \sum_ {k = 0} ^ {n - 1} x ^ {k} + \mathcal {O} _ {0} (x ^ {n - 1}).
$$

Puisque $f ( 0 ) = 0$ , on obtient le développement limité suivant 

$$
\ln (1 - x) = - x - \frac {x ^ {2}}{2} - \frac {x ^ {3}}{3} - \dots - \frac {x ^ {n}}{n} + \mathcal {O} _ {0} (x ^ {n}) = - \sum_ {k = 1} ^ {n} \frac {x ^ {k}}{k} + \mathcal {O} _ {0} (x ^ {n}).
$$

0 Soient p un entier et $n = 2 p + 1$ . La dérivée de $f : x \in \mathbb { R } \mapsto \arctan ( x )$ admet pour développement limité d'ordre $n - 1$ en 0, 

$$
f ^ {\prime} (x) = \frac {1}{1 + x ^ {2}} = \sum_ {k = 0} ^ {p} (- 1) ^ {k} x ^ {2 k} + \mathcal {O} _ {0} (x ^ {2 p}).
$$

Puisque $f ( 0 ) = 0 ,$ on obtient le développement limité suivant. 

$$
\begin{array}{r c l} \arctan (x) & = & x - \frac {x ^ {3}}{3} + \frac {x ^ {5}}{5} + \ldots + (- 1) ^ {p} \frac {x ^ {2 p + 1}}{2 p + 1} + \mathcal {O} _ {0} (x ^ {2 p + 1}) \\ & = & \sum_ {k = 0} ^ {p} (- 1) ^ {k} \frac {x ^ {2 k + 1}}{2 k + 1} + \mathcal {O} _ {0} (x ^ {2 p + 1}). \end{array}
$$

Remarquons que puisque la fonction arc-tangente est impaire, les développements limités à l'ordre $2 p + 1$ et à l'ordre $2 p + 2$ ont même partie régulière. 

0 Soient $p \in \mathbb N$ et $n = 2 p + 1$ . La dérivée de $f : x \in ] - 1 , 1 [ \mapsto$ arcsin(x) qui est l'application $f ^ { \prime } : x \in \big ] - 1 , 1 \big [ \mapsto \big ( 1 - x ^ { 2 } \big ) ^ { - \frac { 1 } { 2 } }$ <sup>(</sup> <sup>12)</sup> admet pour développement limité d'ordre $n - 1$ en 0, 

$$
f ^ {\prime} (x) = 1 + \frac {1}{2} x ^ {2} + \frac {1 \times 3}{2 \times 4} x ^ {4} + \dots + \frac {1 \times 3 \times \cdots \times (2 p - 1)}{2 \times 4 \times \cdots \times 2 p} x ^ {2 p} + \mathcal {O} _ {0} (x ^ {2 p}).
$$

Puisque $f ( 0 ) = 0 ,$ on obtient le développement limité suivant. 

$$
\begin{array}{r c l} \arcsin (x) & = & x + \frac {1}{2} \frac {x ^ {3}}{3} + \frac {1 \times 3}{2 \times 4} \frac {x ^ {5}}{5} + \dots \\ & & \dots + \frac {1 \times 3 \times \cdots \times (2 p - 1)}{2 \times 4 \times \cdots \times 2 p} \frac {x ^ {2 p + 1}}{2 p + 1} + \mathcal {O} _ {0} (x ^ {2 p + 1}). \end{array}
$$

Remarquons que puisque la fonction arc-sinus est impaire, les développements limités à l'ordre $2 p + 1$ et à l'ordre $2 p + 2$ ont même partie régulière 

Nous avons établi à la proposition 1 4 . 1 8 , page 686, que pour tout $x \in [ - 1 , 1 ]$ on a 

$$
\arccos (x) + \arcsin (x) = \frac {\pi}{2}.
$$

On en déduit que la fonction arc-cosinus admet le développement limité suivant en $0 ,$ 

$$
\begin{array}{r c l} \arccos (x) & = & \frac {\pi}{2} - x - \frac {1}{2} \frac {x ^ {3}}{3} - \frac {1 \times 3}{2 \times 4} \frac {x ^ {5}}{5} - \dots \\ & & \dots - \frac {1 \times 3 \times \cdots \times (2 p - 1)}{2 \times 4 \times \cdots \times 2 p} \frac {x ^ {2 p + 1}}{2 p + 1} + \mathcal {O} _ {0} (x ^ {2 p + 1}). \end{array}
$$

## EXERCICE 4

1 - Calculer le développement limité d'ordre 2p en 0 de l'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto - 1 / \sqrt { 1 - x ^ { 2 } } .$ 

2 - En utilisant la proposition 17.6, retrouver l'expression du développement limité d'ordre $2 p + 1$ en 0 de la fonction arc-cosinus 

## COROLLAIRE 17.2 (Dérivation d'un développement limité)

Soit f une fonction dérivable sur un intervalle ouvert contenant O . Si f admet un développement limité d 'ordre n en 0 de partie régulière $Q$ et si $f ^ { \prime }$ admet un développement limité d 'ordre $n - 1$ en 0 de partie régulière P alors $Q ^ { \prime } = P$ 

Démonstration Supposons que $f ^ { \prime }$ admet un développement limité d'ordre $( n - 1 )$ en $0$ de partie régulière P. D 'après la proposition 1 7 . 6 , $f$ admet un développement limité d'ordre n en 0 qui $\mathsf { s } ^ { \prime }$ exprime sous la forme 

$$
f (x) = f (0) + \int_ {0} ^ {x} P (t) \mathrm{d} t + \mathcal {O} _ {0} (x ^ {n}).
$$

Puisque par hypothèse $f$ admet un développement limité d'ordre n en 0 de partie régulière $Q ,$ par unicité du développement limité on a 

$$
Q (x) = f (0) + \int_ {0} ^ {x} P (t) \mathrm{d} t
$$

ce qui signifie que $Q$ est la primitive de $P$ qui vaut $f ( 0 )$ en $0 ,$ voir la proposition 18. 10, page 908. On a par conséquent $Q ^ { \prime } = P$ D 

Exemple L'application $f : x \in \big \vert - 1 , 1 \big \vert \mapsto 1 / ( 1 + x )$ admet un développement limité d'ordre n en 0 de partie $\mathrm { r e g u l i e r e 1 } - x + x ^ { 2 } + \ldots + ( - 1 ) ^ { n } x ^ { n }$ . Elle a pour dérivée l'application $f ^ { \prime } : x \in \big \vert - 1 , 1 \big \vert \mapsto - 1 / ( 1 + x ) ^ { 2 }$ qui est une application de classe ${ \mathcal { C } } ^ { \infty }$ sur $] - 1 , 1 [$ et qui par conséquent admet des développements limités à tout ordre en O . D 'après la proposition 1 7 . 6 , l'application $f ^ { \prime }$ admet un développement limité à l'ordre $( n - 1 )$ de partie régulière 

$$
- 1 + 2 x - 3 x ^ {2} + \dots + (- 1) ^ {n} n x ^ {n - 1}.
$$

On peut également obtenir ce développement limité par d'autres méthodes. Par exemple en efectuant une division selon les puissances croissantes de - 1 par $1 + 2 X + X ^ { 2 }$ , ou en efectuant le produit du développement limité de $1 / ( 1 + x )$ par lui même, ou encore en utilisant la composition de développements limités comme cela est proposé dans l'exercice 3 . 

L e corollaire 17.2 n e dit pas que s i f admet u n développement limité d'ordre n en 0 de partie régulière $Q$ alors on peut en déduire que $f ^ { \prime }$ admet un développement limité d'ordre $n - 1$ en 0 dont la partie régulière est $P = Q ^ { \prime }$ . Il est nécessaire de s'assurer au préalable que $f ^ { \prime }$ admet bien un développement limité : f peut admettre un développement limité sans que $f ^ { \prime }$ n'admette de développement limité. 

A titre de contre-exemple, considérons l'application 

$$
f: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} x ^ {2} + x ^ {3} \sin (1 / x ^ {2}) & \quad \text {si} x \neq 0 \\ 0 & \quad \text {si} x = 0 \end{array} \right..
$$

Cette application est continue sur IR, dérivable sur IR, de dérivée l'application 

$$
f ^ {\prime}: x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 2 x + 3 x ^ {2} \sin (1 / x ^ {2}) - 2 \cos (1 / x ^ {2}) & \quad \text { si } x \neq 0 \\ 0 & \quad \text { si } x = 0 \end{array} \right..
$$

Nous avons démontré précédemment que la fonction f admettait un développement limité d'ordre 2 en 0 de partie régulière $x ^ { 2 }$ mais d'après la proposition 17.3, la fonction $f ^ { \prime }$ qui n'est pas continue en 0 ne peut pas posséder de développement limité en O. Il serait donc inexact d'afirmer que le développement limité d 'ordre 1 en 0 de $f ^ { \prime }$ a pour partie régulière 2x. 

EXERCICE 5 Calculer le développement limité au voisinage de 0 des fonctions suivantes à l'ordre indiqué : 

$$
1 - x \mapsto \sin (x) \cos 2 x \text {   à   l'ordre   } 6 \quad 2 - x \mapsto \cos (x) \ln (1 + x) \text {   à   l'ordre   } 4
$$

$$
3 - x \mapsto (x ^ {3} + 1) \sqrt {1 - x} \text {à l'ordre} 3 \quad 4 - x \mapsto \frac {\sin (x) - 1}{\cos (x) + 1} \text {à l'ordre} 2
$$

$$
5 - x \mapsto \frac {\ln (1 + x)}{\sin (x)} \text {   à   l'ordre   3   }
$$

$$
6 - x \mapsto \exp (\arcsin (x)) \text {   à   l'ordre   3   }
$$

$$
7 - x \mapsto x (\operatorname{ch} (x)) ^ {\frac {1}{x}} \text {   à   l'ordre   } 4
$$

$$
8 - x \mapsto \operatorname{argth} (x) \text {   à   l'ordre   3   }
$$

$$
9 - x \mapsto (1 + \arctan (x)) ^ {x / \sin^ {2} (x)} \text {   à   l'ordre   } 2
$$

## 17.4 Extensions de la notion de développement limité

Nous avons vu qu'une condition nécessaire pour que $f$ admette un développement limité en 0 est que $f$ soit continue sur un voisinage de 0 (et qu'une condition sufisante pour que $f$ admette un développement limité à l'ordre n est que $f$ soit de classe ${ \mathcal { C } } ^ { n }$ sur un voisinage de 0) . Dans cette partie nous allons généraliser la notion de développement limité en considérant des fonctions non nécessairement continues et des points autres que O. 

## 17.4.1 Développements limités à gauche ou à droite

La notion de développement limité possède pour généralisation naturelle les notions de développements limités à gauche ou à droite. Par exemple, l'appli cation $f : x \in \mathbb { R } \mapsto ( 1 + | x | ) ^ { - 1 }$ n 'est pas dérivable en 0 donc n'admet pas en 0 de développement limité d'ordre supérieur à 1 . On peut toutefois remarquer que 

$$
f (x) = \left\{ \begin{array}{l l} \frac {1}{1 + x} & \mathrm{si} x \geqslant 0 \\ \frac {1}{1 - x} & \mathrm{si} x \leqslant 0 \end{array} \right.
$$

et que les applications $f _ { 1 } : x \in ] - 1 , 1 [ \mapsto ( 1 + x ) ^ { - 1 } \mathrm { ~ e t ~ } f _ { 2 } : x \in ] - 1 , 1 [ \mapsto ( 1 - x ) ^ { - 1 } $ admettent pour développement limité d 'ordre n en 0 respectivement 

$$
f _ {1} (x) = \sum_ {k = 0} ^ {n} (- 1) ^ {k} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}) \qquad \text {et} \qquad f _ {2} (x) = \sum_ {k = 0} ^ {n} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}).
$$

On en déduit que pour tout $x \in \mathbb { R } ^ { + }$ on a $\begin{array} { r } { f ( x ) = \sum _ { k = 0 } ^ { n } ( - 1 ) ^ { k } x ^ { k } + \mathcal { O } _ { 0 } ( x ^ { n } ) } \end{array}$ et que pour tout $x \in \mathbb { R } ^ { - }$ on a $\begin{array} { r } { f ( x ) = \sum _ { k = 0 } ^ { n } x ^ { k } + \mathcal { O } _ { 0 } \left( x ^ { n } \right) } \end{array}$ . Ces considérations motivent la définition suivante. 

DÉFINITION 17.2 X On dit que la fonction f admet un développement limité d 'ordre n à gauche de 0 s 'il existe un polynôme P de $\mathbb { R } [ X ]$ de degré au plus égal à $n ,$ , un réel $\eta$ strictement négatif et une application E définie sur $] \eta , 0 [$ tels que pour tout $x \in ] \eta , 0 [ .$ 

$$
f (x) = P (x) + x ^ {n} \epsilon (x) \quad a v e c \lim _ {x \to 0 ^ {-}} \epsilon (x) = 0.
$$

On note $f ( x ) = P ( x ) + \mathcal { O } _ { 0 ^ { - } } \left( x ^ { n } \right)$ 

X On dit que la fonction f admet un développement limité d 'ordre n à droite de $0 \ s \prime { } d$ existe un polynôme $P$ de $\mathbb { R } [ X ]$ de degré au plus égal à $n ,$ , un rée T/ strictement positif et une application E définie sur JO, TJ [ tels que pour tout $x \in \left] 0 , \eta \right. ,$ 

$$
f (x) = P (x) + x ^ {n} \epsilon (x) \quad a v e c \lim _ {x \to 0 ^ {+}} \epsilon (x) = 0.
$$

On note $f ( x ) = P ( x ) + \mathcal { O } _ { 0 ^ { + } } ( x ^ { n } ) ,$ 

Exemple Considérons l'application $f \ : \ x \ \in ] 0 , \pi ] \ \mapsto \ { \sqrt { \sin ( x ) / | x | } }$ l ; pour $x \in \left] 0 , \pi \right]$ , on a 

$$
\frac {\sin (x)}{| x |} = \frac {\sin (x)}{x} \quad \text { et } \quad \frac {\sin (x)}{x} = 1 - \frac {x ^ {2}}{3 !} + \mathcal {O} _ {0} (x ^ {3}).
$$

D e plus , 

$$
\sqrt {1 + u} = (1 + u) ^ {\frac {1}{2}} = 1 + \frac {u}{2} - \frac {u ^ {2}}{8} + \frac {u ^ {3}}{1 6} + \mathcal {O} _ {0} (u ^ {3}).
$$

On en déduit que pour $x \in \left] 0 , \pi \right]$ , on a 

$$
\begin{array}{r l} & {f (x) = \sqrt {\frac {\sin (x)}{x}} = \sqrt {1 + \left(\frac {\sin (x)}{x} - 1\right)}} \\ & {\quad = 1 + \frac {1}{2} \left(- \frac {1}{6} x ^ {2}\right) - \frac {1}{8} \left(- \frac {1}{6} x ^ {2}\right) ^ {2} + \frac {1}{1 6} \left(- \frac {1}{6} x ^ {2}\right) ^ {3} + \mathcal {O} _ {0} (x ^ {3})} \\ & {\quad = 1 - \frac {x ^ {2}}{1 2} + \mathcal {O} _ {0} (x ^ {3}).} \end{array}
$$

On en conclut que f admet un développement limité d'ordre 3 à droite de O qui est 

$$
f (x) = 1 - \frac {x ^ {2}}{1 2} + \mathcal {O} _ {0 ^ {+}} (x ^ {3}).
$$

## 17.4.2 Développement limité au voisinage d'un réel non nul

DÉFINITION 17.3 Soit $x_0$ un réel non nul. On dit que $f$ admet un développement limité d'ordre $n$ en $x_0$ si la fonction $f_0: t \mapsto f(x_0 + t)$ admet un développement limité d'ordre $n$ en 0.

Le développement limité d'ordre $n$ en $x_0$ de $f$ est donné par $f(x) = P(x - x_0) + (x - x_0)^n \epsilon(x)$ où
- le polynôme $P \in \mathbb{R}[X]$ de degré inférieur ou égal à $n$ est la partie régulière du développement limité d'ordre $n$ en 0 de la fonction $f_0$ ;
- l'application $\epsilon$ définie au voisinage de $x_0$ vérifie $\lim_{x \to x_0} \epsilon(x) = 0$ . 

## Remarques

l. Le développement limité d'ordre n en $x _ { 0 }$ de f peut s 'écrire 

$$
f (x) = P (x - x _ {0}) + \mathcal {O} _ {x _ {0}} \left((x - x _ {0}) ^ {n}\right).
$$

2. La formule de Taylor-Young à l'ordre n en $x _ { 0 }$ permet d'obtenir l'expression du développement limité d'ordre n en $x _ { 0 }$ pour tout réel $x _ { 0 }$ . Toutefois , cette formule impose souvent des calculs longs et pénibles. 

3 . Les propriétés qui ont été données pour les développements limités en 0 se généralisent aux développements limités en $x _ { 0 }$ 

## Exemples

1 . Calculons le développement limité à l'ordre 5 en $\pi$ de la fonction $f : x \mapsto \sin ( x ) / ( \pi - x )$ . Pour cela considérons la fonction $f _ { 0 }$ définie par $f _ { 0 } ( t ) = f ( \pi + t )$ . On a 

$$
f _ {0} (t) = \frac {\sin (\pi + t)}{- t} = \frac {\sin t}{t} = 1 - \frac {t ^ {2}}{6} + \frac {t ^ {4}}{1 2 0} + \mathcal {O} _ {0} (t ^ {5}).
$$

On en déduit que le développement limité d 'ordre 5 en 7r de f est 

$$
f (x) = 1 - \frac {(x - \pi) ^ {2}}{6} + \frac {(x - \pi) ^ {4}}{1 2 0} + \mathcal {O} _ {\pi} ((x - \pi) ^ {5}).
$$

2. Calculons le développement limité à l'ordre en 1 de la fonction sinus hyperbolique. Pour cela considérons la fonction $f _ { 0 }$ définie par $f _ { 0 } ( t ) = \mathrm { s h } ( 1 + t )$ ; pour $t \in \mathbb { R }$ , on a 

$$
f _ {0} (t) = \operatorname{ch} (1) \operatorname{sh} (t) + \operatorname{sh} (1) \operatorname{ch} (t).
$$

On a les développements limités suivant en 0, 

$$
\operatorname{sh} (t) = t + \frac {t ^ {3}}{3 !} + \mathcal {O} _ {0} (t ^ {3}) \quad \mathrm{et} \quad \operatorname{ch} (t) = 1 + \frac {t ^ {2}}{2 !} + \mathcal {O} _ {0} (t ^ {3}).
$$

On en déduit que le développement limité d'ordre en 0 de $f _ { 0 }$ est 

$$
f _ {0} (t) = \mathrm{sh} (1) + \mathrm{ch} (1) t + \frac {\mathrm{sh} (1)}{2 !} t ^ {2} + \frac {\mathrm{ch} (1)}{3 !} t ^ {3} + \mathcal {O} _ {0} (t ^ {3}).
$$

O n en conclut que le développement limité d 'ordre en 1 de l a fonction sinus hyperbolique est 

$$
\operatorname{sh} (t) = \operatorname{sh} (1) + \operatorname{ch} (1) (x - 1) + \frac {\operatorname{sh} (1)}{2 !} (x - 1) ^ {2} + \frac {\operatorname{ch} (1)}{3 !} (x - 1) ^ {3} + \mathcal {O} _ {1} ((x - 1) ^ {3}).
$$

EXERCICE 6 

1 - Calculer le développement limité à l'ordre 4 en $\pi / 6$ de $x \mapsto \cos ^ { 2 } ( 2 x )$ 

2 - Calculer l e développement limité à l'ordre 2 e n 1 de $x \mapsto \ln ( x ) / ( x ^ { 2 } - 1 )$ 

O n veillera à toujours exprimer l a partie régulière d u développement limité d'ordre n en $x _ { 0 }$ suivant les puissances croissantes de ${ \boldsymbol { x } } - { \boldsymbol { x } } _ { 0 }$ et non pas suivant celles de x. 

Cette mise en garde est destinée à prévenir des calculs erronés comme nous allons l 'illustrer avec l'exemple suivant 

Exemple Considérons la fonction $f : x \mapsto \ln ( x ) / ( x ^ { 2 } - 1 )$ dont le développement limité d 'ordre 2 en 1 est 

$$
f (x) = \frac {1}{2} - \frac {1}{2} (x - 1) + \frac {5}{1 2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}).
$$

La partie régulière de ce développement $\mathbf { s } ^ { \prime }$ écrit encore $\textstyle { \frac { 1 7 } { 2 } } - { \frac { 4 } { 3 } } x + { \frac { 5 } { 1 2 } } x ^ { 2 }$ . II est <sup>alors</sup> <sup>tentant</sup> <sup>d 'en</sup> <sup>déduire</sup> <sup>que</sup> <sup>la</sup> <sup>partie</sup> <sup>régulière</sup> <sup>développement</sup> <sup>lim</sup>ité en 1 de la fonction $g : x \mapsto x ^ { 2 } \ln ( x ) / ( x ^ { 2 } - 1 )$ est $\textstyle { \frac { 1 7 } { 2 } } x ^ { 2 } - { \frac { 4 } { 3 } } x ^ { \bar { 3 } } + { \frac { 5 } { 1 2 } } x ^ { 4 }$ ; ce qui est <sup>2 2</sup>inexact. Pour calculer le développement limité d'ordre 2 en 1 de ${ \mathfrak { g } } ,$ on peut procéder comme indiqué dans la définition 17.3, ou plus simplement remarqu<sub>er</sub> que $g ( x ) = x ^ { 2 } f ( x )$ et que 

$$
x ^ {2} = \big ((x - 1) + 1 \big) ^ {2} = 1 + 2 (x - 1) + (x - 1) ^ {2}
$$

ce qui constitue le développement limité d'ordre 2 en 1 de la fonction polynomiale $x \mapsto x ^ { 2 }$ . En utilisant la règle de calcul du développement limité d'un produit, on obtient le développement limité d'ordre 2 en 1 de $g$ : 

$$
\begin{array}{r l} & g (x) = \left(\frac {1}{2} - \frac {1}{2} (x - 1) + \frac {5}{1 2} (x - 1) ^ {2}\right) \times \big (1 + 2 (x - 1) + (x - 1) ^ {2} \big) + \mathcal {O} _ {1} ((x - 1) ^ {2}) \\ & \qquad = \frac {1}{2} + \frac {1}{2} (x - 1) - \frac {1}{1 2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}). \end{array}
$$

## 1 7 .4.3 Développement limité au voisinage de l'infini

DÉFINITION 17.4 On dit qu'une fonction f admet un développement limité généralisé d'ordre n au voisinage de +∞ (resp. -∞) si la fonction $f_0: t \mapsto f(1/t)$ admet un développement limité d'ordre n à droite (resp. à gauche) en 0. Ce développement limité généralisé est donné par $f(x) = P(1/x) + \epsilon(x)/x^n$ où
- le polynôme $P \in \mathbb{R}[X]$ de degré inférieur ou égal à n est la partie régulière du développement limité d'ordre n à droite (resp. à gauche) en 0 de $f_0$ ;
- l'application ε définie au voisinage de +∞ (resp. -∞) vérifie $\lim_{x \to +\infty} \epsilon(x) = 0$ (resp. $\lim_{x \to -\infty} \epsilon(x) = 0$ ). 

Remarque Le développement limité généralisé d'ordre n au voisinage de +o (resp . - o) peut s'écrire 

$$
f (x) = P (1 / x) + \mathcal {O} _ {\pm \infty} \left(1 / x ^ {n}\right).
$$

On dit également que $f$ admet un développement asymptotique dans l'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ au voisinage de +o (resp. -o) . 

## Exemples

1 . Calculons le développement limité généralisé d'ordre n au voisinage de +o de la fonction $f : x \mapsto x / ( x - 1 )$ . Pour cela, considérons la fonction $f _ { 0 }$ définie par $f _ { 0 } ( t ) = f ( 1 / t )$ . On a 

$$
f _ {0} (t) = \frac {\frac {1}{t}}{\frac {1}{t} - 1} = \frac {1}{1 - t}
$$

et le développement limité d'ordre n en 0 de $f _ { 0 }$ est $\begin{array} { r } { f _ { 0 } ( t ) = \sum _ { k = 0 } ^ { n } t ^ { n } + \mathcal { O } _ { 0 } ( t ^ { n } ) } \end{array}$ On en déduit que $f$ admet pour développement limité généralisé à l'ordre n au voisinage de +o 

$$
f (x) = \sum_ {k = 0} ^ {n} \frac {1}{x ^ {k}} + \mathcal {O} _ {+ \infty} (1 / x ^ {n}).
$$

2. Considérons l'application $f : x \in \mathbb { R } ^ { + } \mapsto \sqrt [ 3 ] { x ^ { 3 } + 1 } - \sqrt { x ^ { 2 } + x }$ et cherchons son développement limité généralisé d'ordre 1 au voisinage de +o . Pour cela, considérons la fonction $f _ { 0 }$ définie par $f _ { 0 } ( t ) = f ( 1 / t )$ ; pour $t \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
f _ {0} (t) = \left(\frac {1}{t ^ {3}} + 1\right) ^ {\frac {1}{3}} - \left(\frac {1}{t ^ {2}} - \frac {1}{t}\right) ^ {\frac {1}{2}} = \frac {1}{t} \left((1 + t ^ {3}) ^ {\frac {1}{3}} - (1 + t) ^ {\frac {1}{2}}\right).
$$

${ \mathrm { O r } } , ( 1 + u ) ^ { \frac { 1 } { 3 } } = 1 + { \textstyle { \frac { 1 } { 3 } } } u + \mathcal { O } _ { 0 } ( u )$ d'où $( 1 + t ^ { 3 } ) ^ { \frac { 1 } { 3 } } = 1 + \textstyle { \frac { 1 } { 3 } } t ^ { 3 } + \mathcal { O } _ { 0 } ( t ^ { 3 } ) = 1 + \mathcal { O } _ { 0 } ( t ^ { 2 } )$ J et $\begin{array} { r } { ( 1 + t ) ^ { \frac { 1 } { 2 } } = 1 + \frac { 1 } { 2 } t - \frac { 1 } { 8 } t ^ { 2 } + \mathcal { O } _ { 0 } ( t ^ { 2 } ) } \end{array}$ . On en déduit que 

$$
(1 + t ^ {3}) ^ {\frac {1}{3}} - (1 + t) ^ {\frac {1}{2}} = - \frac {t}{2} + \frac {t ^ {2}}{8} + \mathcal {O} _ {0} (t ^ {2})
$$

puis $\begin{array} { r } { f _ { 0 } ( t ) = - \frac { 1 } { 2 } + \frac { 1 } { 8 } t + \mathcal { O } _ { 0 } ( t ) } \end{array}$ . Finalement , on obtient le développement limité généralisé d'ordre 1 au voisinage de +o suivant 

$$
f (x) = - \frac {1}{2} + \frac {1}{8 x} + \mathcal {O} _ {0} (1 / x).
$$

3. Calculons le développement limité généralisé d'ordre 2 au voisinage de +o de la fonction $f : x \mapsto$ x arctan $\left( 1 / ( 1 + x ) \right)$ . Considérons la fonction $f _ { 0 }$ définie par $f _ { 0 } ( t ) = f ( 1 / t )$ . On a 

$$
f _ {0} (t) = \frac {1}{t} \arctan \left(\frac {1}{1 + \frac {1}{t}}\right) = \frac {1}{t} \arctan \left(\frac {t}{1 + t}\right).
$$

Pour obtenir le développement limité de $f _ { 0 }$ à l'ordre 2 en 0 , en raison de la présence du terme $1 / t ,$ nous devons considérer les développements limités à l'ordre 3 suivants au voisinage de 0, 

$$
\frac {t}{1 + t} = 1 - \frac {1}{1 + t} = t - t ^ {2} + t ^ {3} + \mathcal {O} _ {0} (t ^ {3}) \quad \text {et} \quad \arctan (u) = u - \frac {u ^ {3}}{3} + \mathcal {O} _ {0} (u ^ {3}).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { t  0 } \frac { t } { ( 1 + t ) } = 0 . } \end{array}$ , la proposition 1 7. 5 indique que 

$$
\arctan \left(\frac {t}{1 + t}\right) = (t - t ^ {2} + t ^ {3}) - \frac {1}{3} (t - t ^ {2} + t ^ {3}) ^ {3} + \mathcal {O} _ {0} (t ^ {3}) = t - t ^ {2} + \frac {2}{3} t ^ {3} + \mathcal {O} _ {0} (t ^ {3}).
$$

On en déduit que le développement limité d'ordre 2 en 0 de $f _ { 0 }$ est 

$$
f _ {0} (t) = 1 - t + \frac {2 t ^ {2}}{3} + \mathcal {O} _ {0} (t ^ {2}).
$$

$\mathrm { O n }$ en conclut que $f$ admet pour développement limité généralisé en +o à l 'ordre 2 

$$
f (x) = 1 - \frac {1}{x} + \frac {2}{3 x ^ {2}} + \mathcal {O} _ {+ \infty} (1 / x ^ {2}).
$$

Les développements limités généralisées au voisinage de +o s'obtiennent ave<sub>c</sub> MAPLE en utilisant la commande t aylor de la manière suivante : 

> taylor (x*arctan ( 1 / ( 1+x) ) , x=+inf inity , 3) ; 

$$
1 - \frac {1}{x} + \frac {2}{3 x ^ {2}} + \mathcal {O} \left(\frac {1}{x ^ {3}}\right)
$$

EXERCICE 7 Nous avons vu page 733 que argsh $( x ) \underset { + \infty } { \sim }$ argch(x) . Montrer que 

$$
\operatorname{argsh} (x) - \operatorname{argch} (x) = \frac {1}{2 x ^ {2}} + \frac {5}{4 8 x ^ {6}} + \mathcal {O} _ {+ \infty} (1 / x ^ {6}).
$$

(On pourra utiliser les relations établies à la proposition 14 . 2 2 , page 691 , et à la proposition 14.24, page 693 . ) 

## 17.4.4 Développement limité d'une fonction non bornée

DÉFINITION 1 7.5 Soit f une application définie au voisinage de 0 et non nécessairement bornée en O . On dit que $f$ admet un développement asymptotique en 0 à la précision $x ^ { \nu + n }$ dans l 'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \} ~ s ^ { \prime } i l$ existe un entier $\nu \in \mathbb { Z }$ et un polynôme $P \in \mathbb { R } [ X ]$ de degré au plus égal à n tels qu 'au voisinage de 0 on ait 

$$
f (x) = x ^ {\nu} \bigl (P (x) + \mathcal {O} _ {0} (x ^ {n}) \bigr).
$$

Remarque Cette définition s 'étend au cas d'un réel $x _ { 0 }$ non nul. 

## Exemples

1 . Calculons le développement asymptotique en 0 à la précision $x ^ { 2 }$ dans l'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ de la fonction $x \mapsto 1 / \sin ( x )$ . On a le développement limité suivant en 0 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {4}).
$$

On en déduit que 

$$
\frac {1}{\sin (x)} = \frac {1}{x - \frac {1}{3 !} x ^ {3} + \mathcal {O} _ {0} (x ^ {4})} = \frac {1}{x} \frac {1}{1 - \frac {1}{6} x ^ {2} + \mathcal {O} _ {0} (x ^ {3})}.
$$

Comme $\begin{array} { r } { \frac { 1 } { 1 - u } = 1 + u + u ^ { 2 } + u ^ { 3 } + \mathcal { O } _ { 0 } \big ( u ^ { 3 } \big ) } \end{array}$ , on en déduit que 

$$
{\frac {1}{1 - {\frac {1}{6}} x ^ {2} + \mathcal {O} _ {0} (x ^ {3})}} = 1 + {\frac {x ^ {2}}{6}} + \mathcal {O} _ {0} (x ^ {3})
$$

puis que 

$$
{\frac {1}{\sin (x)}} = {\frac {1}{x}} + {\frac {x}{6}} + \mathcal {O} _ {0} (x ^ {2}).
$$

2. Calculons le développement asymptotique en 0 à la précision $x ^ { 3 }$ dans l 'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ de la fonction co-tangente. Remarquons que la fonction cotangente n'est pas bornée en 0 ; elle tend vers - o quand x tend vers 0 pa valeurs inférieures et tend vers +o quand x tend vers 0 par valeurs supérieures Pour x au voisinage de 0 on a (voir l'exercice 2) 

$$
\tan (x) = x + \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5}) = x \left(1 + \frac {x ^ {2}}{3} + \frac {2 x ^ {4}}{1 5} + \mathcal {O} _ {0} (x ^ {4})\right).
$$

En efectuant la division selon les puissances croissantes de 1 par $\begin{array} { r } { 1 + \frac { X ^ { 2 } } { 3 } + \frac { 2 X ^ { 4 } } { 1 5 } } \end{array}$ à l 'ordre 4, on obtient 

$$
\cot \mathrm{an} (x) = \frac {1}{x} \left(1 - \frac {x ^ {2}}{3} - \frac {x ^ {4}}{4 5} + \mathcal {O} _ {0} (x ^ {4})\right) = \frac {1}{x} - \frac {x}{3} - \frac {x ^ {3}}{4 5} + \mathcal {O} _ {0} (x ^ {3}),
$$

ce qui constitue le développement asymptotique dans l'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ en 0 à la précision $x ^ { 3 }$ de la fonction co-tangente. 

Les développements asymptotiques s'obtiennent avec MAPLE grâce à la commande series. 

```txt
> taylor(1/sin(x), x=0,5);
Error, does not have a taylor expansion, try series()
> series(1/sin(x), x=0,5); 
```

$$
\frac {1}{x} + \frac {1}{6} x + \mathcal {O} (x ^ {3})
$$

EXERCICE 8 Calculer le développement asymptotique dans l'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ en 0 à la précision $x ^ { 3 }$ de la fonction co-tangente hyperbolique. 

Malgré la généralisation de la notion de développement limité apportée par la définition 17.5, il existe des fonctions qui n'admettent pas de développement asymptotique dans l'échelle $\{ 1 / x ^ { k }  | \ k \in \mathbb { N } \}$ . C 'est le cas par exemple de la fonction logarithme. Si la fonction logarithme admettait un tel développement asymptotique, elle serait équivalente en 0 à une certaine puissance de $1 / x ,$ , ce qui est impossible puisque d'après la proposition 1 4 . 1 0 , page 674, 

$$
\forall n \in \mathbb {N} \quad \lim _ {x \rightarrow 0 ^ {+}} \frac {\ln (x)}{\frac {1}{x ^ {n}}} = \lim _ {x \rightarrow 0 ^ {+}} x ^ {n} \ln (x) = 0.
$$

## 1 7. 5 Utilisations des développements limités

## 17.5.1 Utilisation pour la recherche d'équivalents

Les développements limités constituent un outil eficace pour la recherche de l 'équivalent d 'une fonction donnée au voisinage d'un point . La proposition sui-<sup>vante</sup> <sup>nous</sup> <sup>indique</sup> <sup>qu'une</sup> <sup>fonction</sup> <sup>est</sup> <sup>équivalente</sup> <sup>au</sup> <sup>voisinage</sup> <sup>d 'un</sup> <sup>p</sup>oint au monôme de plus bas degré de la partie régulière de son développement limité en ce point. 

PROPOSITION 1 7. 7 Soit f une fonction admettant un développement limité d 'ordre n en xo de partie régulière $\scriptstyle \sum _ { k = 0 } ^ { n } a _ { k } ( x - x _ { 0 } ) ^ { k }$ non nulle. On a 

$$
f (x) \underset {x _ {0}} {\sim} a _ {\nu} (x - x _ {0}) ^ {\nu}
$$

où v désigne la valuation du polynôme $\textstyle P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ 

Démonstration Les hypothèses indiquent que f admet un développement limité à l'ordre n en $x _ { 0 }$ dont la partie régulière est $P ( x - x _ { 0 } )$ où $\textstyle P = \sum _ { k = 0 } ^ { n } { \bullet } _ { k } X ^ { k }$ D 'après la définition 17.3, il existe un voisinage V de xo et une application E définie sur $V \setminus \{ x _ { 0 } \}$ tels que pour tout $x \in V \setminus \{ x _ { 0 } \}$ 

$$
f (x) = P (x - x _ {0}) + (x - x _ {0}) ^ {n} \epsilon (x - x _ {0}) \qquad \text {avec} \qquad \lim _ {x \to x _ {0}} \epsilon (x - x _ {0}) = 0.
$$

Pour $x \in V \setminus \left\{ x _ { 0 } \right\}$ , on a 

$$
\frac {f (x)}{a _ {\nu} \left(x - x _ {0}\right) ^ {\nu}} = 1 + \sum_ {k = \nu + 1} ^ {n} \frac {a _ {k}}{a _ {\nu}} \left(x - x _ {0}\right) ^ {k - \nu} + \frac {1}{a _ {\nu}} \left(x - x _ {0}\right) ^ {n - \nu} \epsilon \left(x - x _ {0}\right).
$$

Comme $\nu \leqslant n ,$ on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } ( x - x _ { 0 } ) ^ { n - \nu } \epsilon ( x - x _ { 0 } ) = 0 } \end{array}$ . D ' autre part , si $\nu < n$ alors pour tout entier k avec $\nu + 1 \leqslant k \leqslant n$ on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } ( x - x _ { 0 } ) ^ { k - \nu } = 0 } \end{array}$ . On en déduit que 

$$
\lim _ {x \to x _ {0}} \frac {f (x)}{a _ {\nu} (x - x _ {0}) ^ {\nu}} = 1,
$$

autrement dit ( 3 ) que $f ( x ) \underset { x _ { 0 } } { \sim } a _ { \nu } ( x - x _ { 0 } ) ^ { \nu } .$ 

0 

## Exemples

1 . On a vu page 842 que 

$$
{\frac {1}{\sin (x)}} = {\frac {1}{x}} + {\frac {x}{6}} + \mathcal {O} _ {0} (x ^ {2}).
$$

On en déduit que 

$$
{\frac {1}{\sin (x)}} - {\frac {1}{x}} \stackrel {\sim} {0} {\frac {x}{6}}.
$$

2. La dificulté lorsqu'on utilise les développements limités pour déterminer l'équivalent d'une fonction donnée est de prévoir (ou deviner) à quel ordre il faut calculer le développement limité. Si le développement limité n'est pas efectué à un ordre sufisamment élevé, on n'obtiendra pas l'équivalent cherché. S'il est efectué à un ordre très élevé, on aura l'équivalent recherché mais au prix de calculs inutiles . Par exemple, il est dificile de prévoir que pour trouver l'équivalent en de la fonction $x \mapsto \operatorname { s h } ( \sin ( x ) ) - \sin ( \operatorname { s h } ( x ) )$ , il faut efectuer les développements limités à l'ordre 7. Efectuons ce calcul ; on a 

$$
\operatorname{sh} (x) = x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \frac {x ^ {7}}{7 !} + \mathcal {O} _ {0} (x ^ {7}) \quad \mathrm{et} \quad \sin (x) = x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} - \frac {x ^ {7}}{7 !} + \mathcal {O} _ {0} (x ^ {7}).
$$

On en déduit que 

$$
\begin{array}{r l} & {\mathrm{sh} (\sin (x)) = \Big (x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} - \frac {x ^ {7}}{7 !} \Big) + \frac {1}{3 !} \Big (x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} - \frac {x ^ {7}}{7 !} \Big) ^ {3}} \\ & {\qquad + \frac {1}{5 !} \Big (x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} - \frac {x ^ {7}}{7 !} \Big) ^ {5} + \frac {1}{7 !} \Big (x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} - \frac {x ^ {7}}{7 !} \Big) ^ {7} + \mathcal {O} _ {0} (x ^ {7}),} \\ & {\mathrm{sin} (\mathrm{sh} (x)) = \Big (x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \frac {x ^ {7}}{7 !} \Big) - \frac {1}{3 !} \Big (x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \frac {x ^ {7}}{7 !} \Big) ^ {3}} \\ & {\qquad + \frac {1}{5 !} \Big (x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \frac {x ^ {7}}{7 !} \Big) ^ {5} - \frac {1}{7 !} \Big (x + \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \frac {x ^ {7}}{7 !} \Big) ^ {7} + \mathcal {O} _ {0} (x ^ {7}).} \end{array}
$$

En développant chacune des parenthèses selon la formule du binôme de Newton en ne conservant que les monômes de degré inférieur à 7, on trouve 

$$
\begin{array}{l} \operatorname{sh} (\sin (x)) = x - \frac {x ^ {5}}{1 5} + \frac {x ^ {7}}{9 0} + \mathcal {O} _ {0} (x ^ {7}), \\ \sin (\operatorname{sh} (x)) = x - \frac {x ^ {5}}{1 5} - \frac {x ^ {7}}{9 0} + \mathcal {O} _ {0} (x ^ {7}). \end{array}
$$

On en déduit que sh $( \sin ( x ) ) - \sin ( \sinh ( x ) ) \ \underset { 0 } { \sim } \ \frac { 1 } { 4 5 } x ^ { 7 } .$ 

Remarque Pour déterminer un équivalent au voisinage de ±o d'une fonc tion f donnée, on peut utiliser son développement limité généralisé au voisinage de ±o. Si f admet pour développement limité généralisé d'ordre n au voisinage de ±o 

$$
f (x) = P (1 / x) + \mathcal {O} _ {\pm \infty} \left(1 / x ^ {n}\right)
$$

et si le polynôme P est non nul alors $f ( x ) \underset { \pm \infty } { \sim } \frac { a _ { \nu } } { x ^ { \nu } }$ où v désigne la valuation de P. Par exemple la fonction $f : x \mapsto 1 - x \arctan \left( { \textstyle { \frac { 1 } { 1 + x } } } \right)$ admet pour développement limité généralisé à l'ordre 2 au voisinage de +o 

$$
f (x) = \frac {1}{x} - \frac {2}{3 x ^ {2}} + \mathcal {O} _ {+ \infty} \left(1 / x ^ {2}\right)
$$

donc $f ( x ) \underset { + \infty } { \sim } 1 / x$ 

## 17.5.2 Utilisation pour le calcul de limites

Les développements limités constituent un outil puissant pour le calcul de limites . En efet, si la fonction f admet un développement limité d 'ordre n en $x _ { 0 }$ de partie régulière non nulle $P ( x - x _ { 0 } )$ où $\textstyle P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ alors au voisinage de $x _ { 0 }$ on a $f ( x ) \sim a _ { \nu } ( x - x _ { 0 } ) ^ { \nu }$ où v désigne la valuation de P. Par conséquen<sub>t,</sub> 

$$
\lim _ {x \to x _ {0}} f (x) = \lim _ {x \to x _ {0}} a _ {\nu} (x - x _ {0}) ^ {\nu} = \left\{ \begin{array}{l l} a _ {0} & \text {si} \nu = 0 \\ 0 & \text {si} \nu > 0 \end{array} \right..
$$

La notion de développement limité généralisé permet de la même manière de procéder au calcul de limites en $\pm \infty$ 

## Exemples

1. Calculons la limite en 0 de $\begin{array} { r } { f : x \mapsto \frac { 1 } { \sin ^ { 2 } ( x ) } - \frac { 1 } { x ^ { 2 } } } \end{array}$ • On a vu page 842 que 

$$
\frac {1}{\sin (x)} = \frac {1}{x} + \frac {x}{6} + \mathcal {O} _ {0} (x ^ {2}).
$$

On en déduit que 

$$
{\frac {1}{\sin^ {2} (x)}} = \left({\frac {1}{x}} + {\frac {x}{6}} + \mathcal {O} _ {0} (x ^ {2})\right) ^ {2} = {\frac {1}{x ^ {2}}} + {\frac {1}{3}} + \mathcal {O} _ {0} (x).
$$

On notera en développant de carré que le reste d'ordre le plus bas correspond au produit $\begin{array} { r } { \frac { 1 } { x } \times \mathcal { O } _ { 0 } ( x ^ { 2 } ) = \mathcal { O } _ { 0 } ( x ) } \end{array}$ . C 'est le terme « limitant » et tous les monômes de degré supérieur ou égal à 2 doivent être incorporés dans ce reste. On a donc 

$$
{\frac {1}{\sin^ {2} (x)}} - {\frac {1}{x ^ {2}}} = {\frac {1}{3}} + \mathcal {O} _ {0} (x)
$$

et on en conclut que 

$$
\lim _ {x \rightarrow 0} \frac {1}{\sin^ {2} (x)} - \frac {1}{x ^ {2}} = \frac {1}{3}.
$$

2. Le développement limité généralisé à l'ordre 1 au voisinage de +o de la fonction $f : x \mapsto { \sqrt [ { 3 } ] { x ^ { 3 } + 1 } } - { \sqrt { x ^ { 2 } + x } }$ est $\begin{array} { r } { - \frac { 1 } { 2 } + \frac { 1 } { 8 x } + \mathcal { O } _ { + \infty } \left( \frac { 1 } { x } \right) } \end{array}$ , voir page 841. On en conclut que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = - \frac { 1 } { 2 } } \end{array}$ 

Remarque Il est souvent inutile de procéder au . calcul complet du développement limité d 'une fonction pour obtenir sa limite. Par exemple le calcul de la limite en 0 de la fonction 

$$
f: x \longmapsto \frac {2 x}{\ln \left(\frac {1 + x}{1 - x}\right)} - \cos (x)
$$

peut être obtenu de la manière suivante. Au voisinage de 0 on a 

$$
\ln (1 + x) = x + \mathcal {O} _ {0} (x) \qquad \text { et } \qquad \ln (1 - x) = - x + \mathcal {O} _ {0} (x).
$$

On a donc 

$$
\ln \left(\frac {1 + x}{1 - x}\right) = \ln (1 + x) - \ln (1 - x) = 2 x + \mathcal {O} _ {0} (x).
$$

On en déduit que 

$$
\ln \left(\frac {1 + x}{1 - x}\right) \underset {0} {\sim} 2 x \quad \text {   puis   que   } \quad \lim _ {x \to 0} \frac {2 x}{\ln \left(\frac {1 + x}{1 - x}\right)} = 1.
$$

Finalement, on obtient $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = 0 } \end{array}$ sans qu 'il ait été nécessaire de calculer un développement limité de $f .$ 

## 17.5.3 Étude des branches infinies

On dit que la représentation graphique $\mathcal { C }$ de la fonction f possède une branche infinie si l 'une des deux situations suivantes a lieu : 

1 . il existe un réel $\scriptstyle x _ { 0 }$ tel que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } ^ { + } } f ( x ) = + \infty ~ ( \mathrm { o u } - \infty ) } \end{array}$ et on dit dans ce cas que $f$ a une branche infinie à droite en $x _ { 0 }$ ; 

2 . il existe un réel $\scriptstyle x _ { 0 }$ tel que 1im $\mathfrak { i } _ { x \to x _ { 0 } ^ { - } } f ( x ) = + \infty \ ( \mathrm { o u } \ - \infty )$ et on dit dans ce cas que $f$ a une branche infinie à gauche en $\scriptstyle x _ { 0 }$ ; 

3. f admet pour limite +o (ou - o) lorsque x tend vers +o ou lorsque x tend vers $- \infty ;$ on dit dans ce cas que $f$ a une branche infinie en +o (ou en $- \infty )$ 

DÉFINITION 17.6 Une droite $\mathcal { D }$ est dite asymptote à la représentation graphique C d 'une fonction f admettant une branche infinie en $x _ { 0 } \in \overline { { \mathbb { R } } }$ si la distance<sup>< '•)</sup> du point de coordonnées $( x , f ( x ) )$ de C à la droite V tend vers 0 lorsque x tend vers $\scriptstyle x _ { 0 }$ 

Intéressons-nous dans un premier temps au cas où la représentation graphique de f possède une branche infinie en un réel $x _ { 0 }$ . Si V désigne la parallèle à l'axe des ordonnées passant par le point de coordonnées $( x _ { 0 } , 0 )$ alors la distance d du point de coordonnées $( x , f ( x ) )$ de C à la droite $\mathcal { D }$ vaut $\left| x - x _ { 0 } \right|$ · Cette distance tend vers 0 lorsque x tend vers $x _ { 0 }$ . La droite $\mathcal { D }$ est donc asymptote à la représentation graphique de $f$ en $x _ { 0 }$ . Par exemple la fonction $f : x \mapsto { \textstyle { \frac { 1 } { x - 1 } } }$ admet une branche infinie à droite et à gauche en $x _ { 0 } = 1$ puisque 

$$
\lim _ {x \to 1 ^ {+}} \frac {1}{x - 1} = + \infty \quad \text { et } \quad \lim _ {x \to 1 ^ {-}} \frac {1}{x - 1} = - \infty .
$$

La droite d'équation $x = 1$ est donc asymptote $\dot { \hat { \mathbf { a } } }$ la représentation graphique de $f$ en $x _ { 0 } = 1$ à gauche et à droite de $x _ { 0 }$ , voir la figure 1 . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/250afa9c2eff84b054dc74d492818fb789538b41022e003b6cee84905fae1e4a.jpg)



Fig. 1 La droite $x = 1$ est asymptote à la représentation graphique de la fonction $\scriptstyle x \mapsto { \frac { 1 } { ( x - 1 ) } }$ en 1.


Dans le cas où la représentation graphique C de la fonction f possède une branche infinie en +o aucune droite d'équation $x = b ,$ avec $b \in \mathbb { R }$ , ne peut être asymptote en +o. Si une asymptote existe, il s'agit nécessairement d'une droite V d'équation $y = a x + b$ avec $a \in \mathbb { R } ^ { * }$ . On peut montrer que la distance d du point de coordonnées $( x , f ( x ) )$ de C à la droite V vaut , voir la figure 2, 

$$
d = \frac {| f (x) - (a x + b) |}{\sqrt {1 + a ^ {2}}}.
$$

Cette quantité tend vers 0 quand x tend vers +o si et seulement si $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } f ( x ) - ( a x + b ) = 0 } \end{array}$ , c 'est-à-dire si au voisinage de +o il existe une fonction E telle que 

$$
f (x) = a x + b + \epsilon (x) \quad \text {   avec   } \lim _ {x \to + \infty} \epsilon (x) = 0.
$$

Cette condition peut encore s'exprimer sous la forme $f ( x ) = a x + b + \mathcal { O } _ { + \infty } ( 1 )$ qui s'interprète comme un développement asymptotique de f au voisinage de $+ \infty$ La condition $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) - ( a x + b ) = 0 } \end{array}$ s'exprime encore sous la forme $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } f ( x ) - a x = b . } \end{array}$ . De plus , elle implique que $\scriptstyle \operatorname* { l i m } _ { x \to + \infty } f ( x ) / x = a$ . On en déduit que la courbe C admet une asymptote en +o s'il existe deux réels a et b avec $a \neq 0$ tels que 

$$
\lim _ {x \to + \infty} \frac {f (x)}{x} = a \quad \text { et } \quad \lim _ {x \to + \infty} f (x) - a x = b.
$$

Les conditions nécessaires et sufisantes d'existence d'une asymptote en +o qui viennent d'être établies sont reprises dans la proposition suivante (on a u<sup>n</sup> résultat analogue $\mathrm { e n } - \infty )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/1e7b22b67116375940814465b705923b07ad9eebd19ccbaa2707f6375629d7fb.jpg)



Fig. 2 La droite V est asymptote à la courbe C en $+ \infty$


```txt
PROPOSITION 17.8 Soient f une fonction définie au voisinage de +∞. Les assertions suivantes sont équivalentes :
1. la représentation graphique C de f admet au voisinage de +∞ la droite d'équation y = ax + b comme asymptote;
2. ∃(a, b) ∈ R² tel que lim_{x→+∞} f(x)/x = a et lim_{x→+∞} f(x) - ax = b;
3. ∃(a, b) ∈ R² tel que f(x) = ax + b + O_{+∞}(1) au voisinage de +∞. 
```

## Remarques

1 . La $3 ^ { \mathfrak { e } }$ assertion s 'écrit encore : 

$$
\exists (a, b) \in \mathbb {R} ^ {2} \text {tel que} \frac {f (x)}{x} = a + \frac {b}{x} + \mathcal {O} _ {+ \infty} (1 / x).
$$

Cette expression constitue le développement limité généralisé à l'ordre 1 de la fonction $x \mapsto f ( x ) / x$ au voisinage de +o. 

2. On peut préciser la position de la courbe par rapport à son asymptote en étudiant le signe de la quantité $\delta = f ( x ) - ( a x + b )$ , voir la figure 2. Si au voisinage de +o (resp. -o) la quantité ô est négative alors la courbe se situe au dessous de l'asymptote au voisinage de +o (resp. -o) . Au contraire, si au voisinage de +o resp . -o) la quantité ô est positive alors la courbe se situe au dessus de l'asymptote au voisinage de + o (resp. -o) . Si l 'on dispose d'un développement limité généralisé de la fonction $x \mapsto f ( x ) / x$ au voisinage de +o resp. -o) de la forme 

$$
{\frac {f (x)}{x}} = a + {\frac {b}{x}} + {\frac {c}{x ^ {i}}} + \mathcal {O} _ {\pm \infty} (1 / x ^ {i})
$$

avec $i \in \mathbb { N } , i > 1$ et $c \in \mathbb { R } ^ { * }$ , alors la position de la courbe par rapport à son asymptote est donnée directement par le signe de c. On a 

$$
f (x) - (a x + b) = \frac {c}{x ^ {i - 1}} + \mathcal {O} _ {\pm \infty} (1 / x ^ {i - 1}).
$$

S i c est positif (resp. négatif) , la courbe se situe, au voisinage de $+ \infty ,$ audessus (resp. au-dessous) de l 'asymptote. Si c est positif et i est impair ou si c est négatif et i est pair la courbe se situe, au voisinage de - o , au-dessus de l'asymptote. Si c est positif et i est pair ou si c est négatif et i est impair la courbe se situe, au voisinage de - o , au-dessous de l'asymptote. 

3 . Pour afiner le tracé de la représentation graphique de f, il peut être utile de déterminer si l'asymptote V coupe ou non la courbe C. L'abscisse des éventuels points d'intersection est obtenu en résolvant l 'équation $f ( x ) - ( a x + b ) = 0$ 

## Exemples

1 . Soit f la fonction définie par $\begin{array} { r } { f ( x ) = \sqrt { \frac { x ^ { 3 } } { x - 1 } } } \end{array}$ Son ensemble de définition est $] - \infty , 0 ] \cup ] 1 , + \infty [ \cdot$ . Comme $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } f ( x ) = + \infty } \end{array}$ , la représentation graphique de la fonction f présente une branche infinie en +o. Pour déterminer s'il existe une asymptote en +o, intéressons-nous à un développement limité généralisé au voisinage de +o pour la fonction $g : x \mapsto f ( x ) / x$ . Pour cela calculons le développement limité à l'ordre 2 en 0 de $g _ { 0 } : t \mapsto g ( 1 / t )$ . Pour $t \in ] 0 , 1 [$ [ , on a<sup>c i s</sup>> 

$$
g _ {0} (t) = g (1 / t) = t f (1 / t) = t \sqrt {\frac {1}{t ^ {2} - t ^ {3}}} = \sqrt {\frac {1}{1 - t}} = (1 - t) ^ {- \frac {1}{2}}.
$$

En utilisant le développement limité d'ordre 2 en 0 

$$
(1 + u) ^ {\alpha} = 1 + \alpha u + \alpha (\alpha - 1) \frac {u ^ {2}}{2} + \mathcal {O} _ {0} (u ^ {2}),
$$

on obtient le développement limité d'ordre 2 en 0 suivant pour g0 

$$
g _ {0} (t) = 1 + \frac {t}{2} + \frac {3 t ^ {2}}{8} + \mathcal {O} _ {0} (t ^ {2}).
$$

On en déduit le développement limité généralisé à l 'ordre 2 en +o suivant pour g 

$$
g (x) = \frac {f (x)}{x} = 1 + \frac {1}{2 x} + \frac {3}{8 x ^ {2}} + \mathcal {O} _ {+ \infty} \left(1 / x ^ {2}\right).
$$

On en conclut que la représentation graphique de f admet une asymptote d'équation $y = x + 1 / 2 \mathrm { e n } + \infty$ et qu'au voisinage de +o , elle se situe au-dessus de son asymptote (la quantité $3 / 8 x ^ { 2 }$ est positive lorsque x est au voisinage de +o) . Par ailleurs, comme $\begin{array} { r } { \operatorname* { l i m } _ { x  1 ^ { + } } f ( x ) = + \infty , } \end{array}$ , la représentation graphique de f admet une asymptote verticale d'équation $x = 1$ . On peut avoir recours à MAPLE pour illustrer graphiquement la situation. 

> p : =unapply ( convert (taylor ( f (x) , x=+inf inity , 1 ) , polynom) , x) ; 

$$
p := x \to x + \frac {1}{2}
$$

La fonction p est la fonction afine dont la représentation graphique est l'asymp tote étudiée. 

> f ig 1 : =plot ( [f (x) , p (x) ] , x=O . . 10 , y=0 . . 10 , color= [black , red] ) : 

> f ig2 : =plot ( [ 1 , t , t=O . . 10] , color=red) : 

> with (plot s ) : di splay ( [f ig 1 , f ig2] , thickness=2 ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/72c5840e43dad8cbdcbe20318a7c81f7f967f40cae03a94f60cfb147f53c201b.jpg)


2. Considérons la fonction $f : x \mapsto 3 - { \frac { x \operatorname { s h } ( x ) } { \operatorname { c h } ( x ) - 1 } }$ 0 c1G) <sub>.</sub> <sub>n</sub> <sub>a</sub> <sub>sh</sub> $\left( x \right) _ { + \infty } \frac { 1 } { 2 } \mathrm { e } ^ { x }$ et ch $\mathsf { \Omega } _ { 1 } ( x ) \underset { + \infty } { \sim } \frac { 1 } { 2 } \mathsf { e } ^ { x }$ ce qui implique que 

$$
f (x) - 3 = - \frac {x \operatorname{sh} (x)}{\operatorname{ch} (x) - 1} \underset {+ \infty} {\sim} - x.
$$

On en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = - \infty } \end{array}$ et la représentation graphique de la fonction f présente une branche infinie en +o. Intéressons-nous à l'existence d'une éventuelle asymptote. On a $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) / x = - 1 } \end{array}$ et 

$$
\begin{array}{r l} f (x) + x & = 3 - \frac {x \operatorname{sh} (x)}{\operatorname{ch} (x) - 1} + x = 3 + \frac {2 x (\mathrm{e} ^ {- x} - 1)}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x} - 2} = 3 + \frac {2 x (1 - \mathrm{e} ^ {x})}{\mathrm{e} ^ {2 x} + 1 - 2 \mathrm{e} ^ {x}} \\ & = 3 - \frac {2 x}{\mathrm{e} ^ {x} - 1}. \end{array}
$$

Comme 

$$
\frac {2 x}{e ^ {x} - 1} \sim_ {+ \infty} \frac {2 x}{\mathrm{e} ^ {x}} \quad \mathrm{et} \quad \lim _ {x \to + \infty} \frac {x}{\mathrm{e} ^ {x}} = 0,
$$

on en déduit que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) + x = 3 . } \end{array}$ La droite d'équation $y = - x + 3$ est donc asymptote à la représentation graphique de f en +o. De plus, la quantité 

$$
f (x) - (- x + 3) = - \frac {2 x}{\mathrm{e} ^ {x} - 1}
$$

étant négative au voisinage de +o, la représentation graphique de f est sous son asymptote au voisinage de +o. On peut avoir recours à MAPLE pour illustrer graphiquement la situation. 

```matlab
> f:=x->3-x*sinh(x)/(cosh(x)-1):
> taylor(f(x), x=+infinity, 3);
Error, (in asympt) unable to compute series
> series(f(x), x=+infinity, 3);
Error, (in asympt) unable to compute series 
```

Il n 'est pas possible de calculer l 'équation de l'asymptote en ayant recours aux développements limités. 

```txt
> p:=x->3-x:
> plot([f(x),p(x)],x=0..10); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/f07036e3feaae43b25334a774d3dc1d592379b2730cab5554dfa0488f2b79e21.jpg)


EXERCICE 9 Déterminer les asymptotes à la représentation graphique de $f : x \mapsto ( x + 1 ) ^ { 2 }$ argsh ( l /x) . 

## Remarques

1 . Une fonction admettant une droite asymptote en +o ou en - o n'admet pas nécessairement de développement limité généralisé en +o ou en -o . Selon les situations , on est donc amené à utiliser l'une ou l'autre des deux méthodes de calcul d'une asymptote données à la proposition 17.8. C 'est le cas par exemple de l'application 

$$
f: x \in \mathbb {R} ^ {*} \longmapsto \frac {x}{\mathrm{e} ^ {x} - 1}
$$

qui admet la droite d'équation $y = - x$ pour asymptote en -o mais qui n'admet pas de développement limité généralisé en - o. On vérifie facilement que 

$$
\lim _ {x \to - \infty} \frac {f (x)}{x} = \lim _ {x \to - \infty} \frac {1}{\mathrm{e} ^ {x} - 1} = - 1
$$

et que 

$$
\lim _ {x \to - \infty} (f (x) + x) = \lim _ {x \to - \infty} {\frac {x \mathrm{e} ^ {x}}{\mathrm{e} ^ {x} - 1}} = 0
$$

ce qui d'après la proposition 17.8 indique que la droite d'équation $y = - x$ est asymptote en -o à la représentation graphique de f. Il est toutefois impossible de trouver un développement limité généralisé en +o à la fonction 

$$
g (x) = \frac {f (x)}{x} = \frac {1}{\mathrm{e} ^ {x} - 1}
$$

car on ne dispose pas de développement limité en 0 pour $\mathrm { e } ^ { \frac { 1 } { t } }$ 

2. La représentation graphique d 'une fonction peut avoir une branche infinie au voisinage de +o (ou de -o) sans pour autant posséder d'asymptote. $\mathrm { C } '$ est le cas si 

$$
\lim _ {x \to + \infty} \frac {f (x)}{x} = \pm \infty
$$

ou si 

$$
\lim _ {x \rightarrow + \infty} \frac {f (x)}{x} = a \quad \text { et } \quad \lim _ {x \rightarrow + \infty} f (x) - a x = \pm \infty .
$$

DÉFINITION 17. 7 Soient a un réel et f une fonction définie au voisinage de +o dont la représentation graphique C possède au voisinage de +o une branche infinie. 

${ \pmb x } O n$ dit que C admet au voisinage de +o une branche parabolique de direc tion $y = a x$ ou une direction asymptotique de pente a si 

$$
\lim _ {x \rightarrow + \infty} \frac {f (x)}{x} = a \quad e t \quad \lim _ {x \rightarrow + \infty} f (x) - a x = \pm \infty .
$$

)< On dit que C admet au voisinage de +o une branche parabolique verticale si 

$$
\lim _ {x \to + \infty} \frac {f (x)}{x} = \pm \infty .
$$

## Exemples

1 . La représentation graphique de la fonction $f : x \mapsto { \sqrt { x } }$ admet une branch<sub>e</sub> infinie de direction asymptotique de pente 0 au voisinage de +o car 

$$
\lim _ {x \rightarrow + \infty} \frac {f (x)}{x} = \lim _ {x \rightarrow + \infty} \frac {1}{\sqrt {x}} = 0 \quad \text { et } \quad \lim _ {x \rightarrow + \infty} f (x) = + \infty .
$$

2 . La représentation graphique de la fonction $f : x \mapsto x ^ { 2 }$ admet une branch<sub>e</sub> parabolique au voisinage de +o car 

$$
\lim _ {x \to + \infty} \frac {f (x)}{x} = \lim _ {x \to + \infty} x = + \infty .
$$

## 1 7.5.4 Étude des propriétés locales de la représentation graphique d'une application

Nous avons vu à la proposition 17.3 qu'une condition nécessaire et sufisante pour qu'une application $f$ soit dérivable en $x _ { 0 } ~ \in ~ \mathbb { R }$ est qu'elle admette un développement limité d'ordre 1 en $x _ { 0 }$ . Ce développement limité est 

$$
f (x) = f (x _ {0}) + (x - x _ {0}) f ^ {\prime} (x _ {0}) + \mathcal {O} _ {x _ {0}} (x - x _ {0}).
$$

Les développements limités constituent donc un moyen de déterminer si une fonction est prolongeable par continuité en un point $\scriptstyle x _ { 0 }$ et si la fonction définie par ce prolongement est dérivable en $x _ { 0 }$ 

Considérons à titre d'exemple, l'application $f : x \in \mathbb { R } ^ { * } \mapsto x / ( \mathrm { e } ^ { x } - 1 )$ . Au voisinage de 0 on a 

$$
\mathrm{e} ^ {x} - 1 = x + \frac {x ^ {2}}{2 !} + \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3}).
$$

On en déduit que f admet pour développement limité d'ordre 2 en 0 

$$
f (x) = 1 - \frac {x}{2} + \frac {x ^ {2}}{1 2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Cela nous permet d'afirmer que l'application $f$ est prolongeable par continuité en 0 en posant $f ( 0 ) = 1$ . De plus, ce prolongement est dérivable en $0 ,$ de nombre d , , envee $- \frac { 1 } { 2 }$ 

Il ne faut surtout pas déduire du développement limité d 'ordre 2 en 0 de $f$ que $f$ admet une dérivée seconde en 0 valant $\textstyle { \frac { 1 } { 1 2 } }$ • Nous avons vu à la proposition 17.3 que l'existence d'un développement limité d'ordre n en 0 n'était équivalent à l'existence d'une dérivée n-ième en 0 que pour $n \in \{ 0 , 1 \}$ 

S i l'on souhaite étudier l'existence d 'une dérivée seconde en 0 , on le fera en revenant à la définition et en considérant la limite en 0 du taux d'accroissement 

$$
\Delta_ {0} (h) = \frac {f ^ {\prime} (h) - f ^ {\prime} (0)}{h}.
$$

$f$ seconde en 0 alors celle-ci est égale à la moitié de la valeur du coeficient du monôme $x ^ { 2 }$ dans l'expression du développement limité de $f$ en O . 

Du développement limité d 'ordre 2 en 0 de $f ,$ , on peut déduire que la tan gente à la représentation graphique de $f$ au point (0, 1 ) est la droite d'équation $\begin{array} { r } { \bar { y } = 1 - \frac { 1 } { 2 } x } \end{array}$ . De plus, comme le terme ${ \scriptstyle { \frac { 1 } { 1 2 } } } x ^ { 2 }$ est positif au voisinage de $0 ,$ on en dé- duit que la représentation graphique est au-dessus de sa tangente au point (0, 1 ) (dans u n voisinage de ce point) . Une étude complète portant sur l a position de la représentation graphique d 'une application par rapport à sa tangente en un point a été efectuée à la section 1 6 .5 . 2 du chapitre 1 6 . 

## 17.6 Quelques notions sur les développements asymptotiques

Nous avons vu que pour qu'une application admette un développement limité d'ordre n en $x _ { 0 } \in \mathbb { R }$ , il sufit qu 'elle soit de classe ${ \mathcal { C } } ^ { n }$ dans un voisinage de $\scriptstyle x _ { 0 }$ Nous avons également vu $\mathrm { \ q u } ^ { \prime }$ 'au voisinage de +o (ou de -o) ou encore dans le cas d'une fonction non bornée en $x _ { 0 }$ la notion de développement limité $\mathbf { n } ^ { \prime }$ existe pas à proprement parler mais qu 'il est possible d'écrire un $\twoheadleftarrow$ développement » analogue en faisant intervenir des fonctions puissances d'exposant un entier relatif. Enfin nous avons pu constater qu'il existe des fonctions usuelles qu n'admette aucun développement faisant intervenir des fonctions puissances. C'est le cas par exemple de la fonction exponentielle au voisinage de +o ou de la fonction logarithme au voisinage de O . 

L'objet d e cette partie est d e montrer que l a notion d e développement limité entre dans un cadre beaucoup plus général de développements où interviennent d'autres fonctions de comparaison que les fonctions puissances. On parle alors de développement asymptotique. 

## 17.6.1 Échelle de comparaison

Soit $\mathcal { E }$ un ensemble de fonctions définies au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } }$ et supposées non identiquement nulles sur ce voisinage. On considère sur $\mathcal { E }$ la relation $\preceq$ définie par : 

$$
f \preceq g \quad \Longleftrightarrow \quad \left(f = \mathcal {O} _ {x _ {0}} (g) \quad \text {   ou   } \quad f = g \text {   au   voisinage   de   } x _ {0}\right).\tag{6}
$$

$\mathcal { E }$ 

1 . réflexive : $\forall f \in { \mathcal { E } } \quad f \preceq f$ ; 

2 . antisymétrique : $\begin{array} { r } { \forall ( f , g ) \in \mathcal { E } ^ { 2 } \quad ( f \preceq g \quad \mathrm { e t } \quad g \preceq f ) \implies f = g } \end{array}$ ; 

3. transitive : $\forall ( f , g , h ) \in \mathcal { E } ^ { 3 } \quad ( f \preceq g \quad \mathrm { e t } \quad g \preceq h ) \implies f \preceq h .$ 

DÉFINI<sub>'!</sub>ON 1 7 . 8 On dit que l 'ensemble $\mathcal { E }$ de fonctions définies au voisina<sub>g</sub>e de $x _ { 0 } \in \overline { { \mathbb { R } } }$ et supposées non identiquement nulles sur ce voisinage constitu<sub>e</sub> une échelle de comparaison au voisinage de $x _ { 0 } .$ , si la relation d 'ordre $\preceq ~ e s t$ une relation d 'ordre total'<sup>9</sup>J sur $\mathcal { E } ,$ c 'est- à- dire si : 

$$
\forall (f, g) \in \mathcal {E} ^ {2} \quad \left(f \preceq g \quad o u \quad g \preceq f\right).
$$

Remarque D 'après la définition de la relation d 'ordre $\preceq$ donnée par l'assertion (6) , la relation d 'ordre $\preceq$ est une relation d 'ordre total si 

$$
\forall (f, g) \in \mathcal {E} ^ {2} \quad \left(f \neq g \quad \Longrightarrow \quad \left(f = \mathcal {O} _ {x _ {0}} (g) \quad \text { ou } \quad g = \mathcal {O} _ {x _ {0}} (f)\right)\right).
$$

On obtient ainsi une autre caractérisation d'une échelle de comparaison 

## Exemples

1 . ${ \mathcal { P } } _ { \mathbb { Z } } = \{ x \mapsto x ^ { n } \mid n \in \mathbb { Z } \}$ constitue une échelle de comparaison au voisinage de +o, de - o , et de O. 

2 . ${ \mathcal { P } } _ { \mathbb { R } } = \{ x \mapsto | x | ^ { \alpha } \mid \alpha \in \mathbb { R } \}$ constitue une échelle de comparaison au voisinage de +o et de - o . 

3 . $\mathcal { L } _ { 1 } = \left\{ x \mapsto | x | ^ { \alpha } \ | \ln | x | | ^ { \beta } \ | \ ( \alpha , \beta ) \in \mathbb { R } ^ { 2 } \right\}$ constitue une échelle de comparaison au voisinage de +o, de -o, et de O 

4 . $\mathcal { F } _ { 1 } = \{ x \mapsto | x | ^ { \alpha } \ \mathrm { e } ^ { \beta x } \ | \ ( \alpha , \beta ) \in \mathbb { R } ^ { 2 } \}$ constitue une échelle de comparaison au voisinage de +o et de -o . 

## 17.6.2 Développement asymptotique

DÉFINITION 1 7. 9 Soient f une fonction définie au voisinage de $x _ { 0 } \in \overline { { \mathbb { R } } } , \mathcal { E }$ une échelle de comparaison au voisinage de x0 et $\phi$ un élément de E 

On dit que f admet un développement asymptotique au voisinage de xo dans l 'échelle E à la précision </> s 'il existe un ensemble $\{ \lambda _ { \psi } \} _ { \psi \in \mathcal { F } }$ de nombres réels presque tous nuls (c 'est-à-dire nuls sauf un nombre fini) vérifiant au voisinage de $x _ { 0 }$ , 

$$
f (x) = \sum_ {\psi \in \mathcal {F}} \lambda_ {\psi} \psi (x) + \mathcal {O} _ {x _ {0}} (\phi (x)),
$$

où ${ \mathcal { F } } = \left\{ \varphi \in { \mathcal { E } } \mid \phi \preceq \varphi \right\} \subset { \mathcal { E } } .$ 

## Exemples

1 . Un développement limité d 'ordre n en 0 est un développement asymptotique au voisinage de 0 dans l'échelle ${ \mathcal { P } } _ { \mathbb { N } } = \{ x \mapsto x ^ { k } \mid k \in \mathbb { N } \}$ à la précision $\phi : x \mapsto x ^ { n }$ 

2. Considérons l'application $f : x \in \mathbb { R } _ { + } ^ { * } \mapsto \ln ( \mathrm { s h } ( x ) )$ . Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
f (x) = \ln (x) + \ln \left(\frac {\operatorname{sh} (x)}{x}\right) \quad \text {et} \quad \frac {\operatorname{sh} (x)}{x} = 1 + \frac {x ^ {2}}{3 !} + \frac {x ^ {4}}{5 !} + \mathcal {O} _ {0} (x ^ {5}).
$$

On en déduit que 

$$
f (x) = \ln (x) + \frac {x ^ {2}}{6} - \frac {7 x ^ {4}}{6 0} + \mathcal {O} _ {0} (x ^ {5}).
$$

Cette expression constitue le développement asymptotique de f dans l'échelle ${ \mathcal { L } } _ { 1 } = \{ x \mapsto | x | ^ { \alpha } \mid \ln | x | | ^ { \beta } \mid ( \alpha , \beta ) \in \mathbb { R } ^ { 2 } \}$ à la précision $\phi : x \mapsto x ^ { 5 }$ 

## 1 7. 7 Plan d'étude d'une fonction

Avec ce chapitre sur les développements limités, nous disposons de tous les outils nécessaires pour mener à bien de manière complète l'étude d 'une fonction réelle de la variable réelle. Nous allons en rappeler les diférentes étapes et donner une illustration par un exemple. 

Les principales étapes dans l 'étude d'une fonction sont les suivantes. 

1 . On recherche l 'ensemble de définition de la fonction. 

2. On essaie d'obtenir un domaine d 'étude plus réduit que l'ensemble de dé finition en mettant en évidence d'éventuelles propriétés de périodicité, de parité ou de symétrie de la fonction. 

3. On détermine l'ensemble de continuité de la fonction. On étudie la nature des points de discontinuité et , si cela est possible, on prolonge par continuité la fonction. 

4. On détermine l'ensemble de dérivabilité de la fonction (celui-ci peut-être diférent de l'ensemble de continuité) . On calcule la dérivée de la fonction en tout point où elle est dérivable. On examine, s 'il y a lieu, la dérivabilité à gauche ou à droite. 

5. On étudie le signe de la dérivée afin d'établir les variations de la fonction. On calcule les limites de la fonction et de sa dérivée aux bornes de l'intervalle d'étude. On présente ces résultats dans un tableau de variation 

6. On précise la nature des branches infinies et on recherche l'équation d'éventuelles asymptotes. 

7. On étudie, s'il y a lieu, le signe de la dérivée seconde de la fonction afin de déterminer les points d'inflexion éventuels . 

8. On calcule les coordonnées des points remarquables : intersection de la représentation graphique de la fonction avec les axes de coordonnées, avec les asymptotes , etc. 

9. On trace la représentation graphique de la fonction en mettant en évidence tous les éléments utiles au tracé : tangentes aux points remarquables (points anguleux, points d'inflexion, etc) , asymptotes, etc. 

Exemple Étudions la fonction $\begin{array} { r } { f : x \mapsto x \exp \left( \frac { 1 } { 1 - x ^ { 2 } } \right) } \end{array}$ 

1 . La fonction exponentielle étant définie sur $\mathbb { R } , f$ est définie pour tout réel $_ x$ tel que $1 - x ^ { 2 } \neq { \bar { 0 } } .$ L'ensemble de définition de f est donc $\mathbb { R } \setminus \left\{ - 1 , 1 \right\}$ 

2 . L a fonction f est impaire. O n l'étudiera donc sur $[ 0 , 1 [ \cup ] 1 , + \infty [ .$ 

3 . La fonction f est continue sur $[ 0 , 1 [ \cup ] 1 , + \infty [$ car la fonction rationnelle 

$$
g: x \in [ 0, 1 [ \cup ] 1, + \infty [ \longmapsto \frac {1}{1 - x ^ {2}} \in \mathbb {R}
$$

est continue sur $[ 0 , 1 [ \cup ] 1 , + \infty [$ à valeurs dans lR et la fonction exponentielle est continue sur IR . On a 

$$
\lim _ {x \to 1 ^ {+}} \frac {1}{1 - x ^ {2}} = - \infty \quad \text { et } \quad \lim _ {x \to 1 ^ {-}} \frac {1}{1 - x ^ {2}} = + \infty .
$$

On en déduit que 

$$
\lim _ {x \to 1 ^ {+}} f (x) = 0 \quad \text { et } \quad \lim _ {x \to 1 ^ {-}} f (x) = + \infty .
$$

La fonction f n'est donc pas prolongeable par continuité en 1 . Elle est toutefois prolongeable par continuité à droite en 1 en posant $f ( 1 ) = 0$ 

4. La fonction rationnelle g est dérivable sur $[ 0 , 1 [ \cup ] 1 , + \infty [$ et la fonction exponentielle est dérivable sur R La fonction $f$ est donc dérivable sur $[ 0 , 1 [ \cup ] 1 , + \infty [$ et pour tout $x \in [ 0 , 1 [ \cup ] 1 , + \infty [$ on a 

$$
f ^ {\prime} (x) = \frac {x ^ {4} + 1}{(1 - x ^ {2}) ^ {2}} \mathrm{e} ^ {1 / (1 - x ^ {2})}.
$$

5 . Puisque la fonction exponentielle est à valeurs strictement positives, on en déduit que $f ^ { \prime }$ est strictement positive sur $[ 0 , 1 [ \cup ] 1 , + \infty [$ et par conséquent que $f$ est croissante sur chacun des intervalles [O , 1 [ et ] 1 , + o[. 

Par ailleurs , on a $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } g ( x ) = 0 } \end{array}$ donc $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } f ( x ) = + \infty } \end{array}$ . On a aussi 

$$
f (0) = 0 \qquad \text { et } \qquad f ^ {\prime} (0) = \mathrm{e}.
$$

Lorsque x tend vers 1 par valeurs inférieures, $1 - x ^ { 2 }$ tend vers 0 par valeurs supérieures et par conséquent $\begin{array} { r } { \operatorname* { l i m } _ { x \to 1 ^ { - } } \frac { 1 } { 1 - x ^ { 2 } } = + \infty } \end{array}$ . On en déduit que 

$$
\lim _ {x \rightarrow 1 ^ {-}} \frac {1}{(1 - x ^ {2}) ^ {2}} \mathrm{e} ^ {1 / (1 - x ^ {2})} = \lim _ {u \rightarrow + \infty} u ^ {2} \mathrm{e} ^ {u} = + \infty .
$$

On a donc $\begin{array} { r } { \operatorname* { l i m } _ { x  1 ^ { - } } f ^ { \prime } ( x ) = + \infty } \end{array}$ . Lorsque x tend vers 1 par valeurs supérieures, $\scriptstyle 1 - x ^ { 2 }$ tend vers 0 par valeurs inférieures et par conséquent lim $\scriptstyle 1 _ { x \to 1 ^ { + } } { \frac { 1 } { 1 - x ^ { 2 } } } = - \infty$ On en déduit que 

$$
\lim _ {x \rightarrow 1 ^ {+}} \frac {1}{(1 - x ^ {2}) ^ {2}} \mathrm{e} ^ {1 / (1 - x ^ {2})} = \lim _ {u \rightarrow - \infty} u ^ {2} \mathrm{e} ^ {u} = 0
$$

et $\begin{array} { r } { \operatorname* { l i m } _ { x \to 1 ^ { + } } f ^ { \prime } ( x ) = 0 } \end{array}$ . On obtient le tableau de variation suivant : 

<table><tr><td>x</td><td>0</td><td>1</td><td>1</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>e</td><td>+ +∞</td><td>0</td><td>+ 0</td></tr><tr><td>f(x)</td><td>0</td><td>+∞</td><td>0</td><td>+∞</td></tr></table>

La représentation graphique de f au point d'abscisse 1 possède une demie tangente à droite horizontale. 

6. La droite d'équation $x = 1$ est asymptote à la représentation graphique de $f .$ . Recherchons une éventuelle asymptote à la représentation graphique de $f$ en +o en cherchant un développement asymptotique pour $f$ au voisinage de +o. Pour t au voisinage de $0 ^ { + }$ , considérons la fonction $f _ { 0 }$ définie par 

$$
f _ {0} (t) = f (1 / t) = \frac {1}{t} \exp \left(\frac {t ^ {2}}{t ^ {2} - 1}\right).
$$

On a les développements limités suivants au voisinage de 0 : 

$$
\mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2 !} + \frac {u ^ {3}}{3 !} + \mathcal {O} _ {0} (u ^ {3}) \quad \mathrm{et} \quad \frac {1}{1 - t ^ {2}} = 1 + t ^ {2} + \mathcal {O} _ {0} (t ^ {2})
$$

d'où on déduit que $\begin{array} { r } { \frac { t ^ { 2 } } { t ^ { 2 } - 1 } = - t ^ { 2 } + \mathcal { O } _ { 0 } ( t ^ { 3 } ) } \end{array}$ puis que 

$$
\exp \left(\frac {t ^ {2}}{t ^ {2} - 1}\right) = 1 + (- t ^ {2}) + \frac {1}{2} (- t ^ {2}) ^ {2} + \frac {1}{6} (- t ^ {2}) ^ {3} + \mathcal {O} _ {0} (t ^ {3}) = 1 - t ^ {2} + \mathcal {O} _ {0} (t ^ {3}).
$$

On obtient le développement limité généralisé suivant pour $f _ { 0 }$ 

$$
f _ {0} (t) = \frac {1}{t} - t + \mathcal {O} _ {0} (t ^ {2})
$$

ce qui indique que la fonction f admet pour développement asymptotique au voisinage de +o, 

$$
f (x) = x - \frac {1}{x} + \mathcal {O} _ {+ \infty} (1 / x ^ {2}).
$$

Ainsi la droite d'équation y = x est asymptote à la représentation graphique de $f$ au voisinage de +o. La quantité - 1 /x étant négative au voisinage de +o, la courbe se situe au-dessous de l'asymptote. 

7. Intéressons-nous aux points d'inflexion de f . Pour $x \in [ 0 , 1 [ \cup ] 1 , + \infty [ .$ , on a 

$$
f ^ {\prime \prime} (x) = - \frac {2 x (x ^ {4} - 3)}{(1 - x ^ {2}) ^ {4}} \mathrm{e} ^ {1 / (1 - x ^ {2})}.
$$

Le signe de $f ^ { \prime \prime }$ dépend de celui de la fonction polynomiale $p : x \mapsto x ( x ^ { 4 } - 3 )$ Cette fonction polynomiale est impaire. I l est évident que ses racines réelles positives sont 0 et $\sqrt [ 4 ] { 3 }$ . Par ailleurs, la fonction polynomiale $p ^ { \prime } : x \mapsto 5 x ^ { 4 } - 3$ admet pour unique racine réelle positive $\sqrt [ 4 ] { \frac { 3 } { 5 } } .$ Remarquons que $\begin{array} { r } { \frac { 3 } { 5 } < 1 < 3 } \end{array}$ et que la fonction racine quatrième est strictement croissante sur $\mathbb { R } ^ { + }$ . On a donc $\sqrt [ 4 ] { \frac { 3 } { 5 } } < 1 < \sqrt [ 4 ] { 3 }$ . Le tableau de variation de p sur $[ 0 , + \infty [$ est le suivant : 

<table><tr><td><eq>x</eq></td><td>0</td><td><eq>\sqrt[4]{3/5}</eq></td><td><eq>\sqrt[4]{3}</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>p&#x27;(x)</eq></td><td>-</td><td>0</td><td>+</td><td></td></tr><tr><td><eq>p(x)</eq></td><td>0</td><td><eq>-\frac{12}{5}\sqrt[4]{\frac{3}{5}}</eq></td><td><eq>\nearrow</eq></td><td><eq>+\infty</eq></td></tr></table>

On en déduit le tableau de signes suivant : 

<table><tr><td>x</td><td>0</td><td>1</td><td><eq>\sqrt[4]{3}</eq></td><td>+∞</td></tr><tr><td>p(x)</td><td>0</td><td>-</td><td>-</td><td>0 +</td></tr><tr><td>f&#x27;&#x27;(x)</td><td>0</td><td>+ ||</td><td>+</td><td>0 -</td></tr></table>

Ainsi, sur le domaine d'étude, la fonction $f ^ { \prime \prime }$ s'annule en 0 et $\sqrt [ 4 ] { 3 }$ en changeant de signe. Ces valeurs correspondent donc à des points d'inflexion de $f .$ La fonction $f$ est par conséquent convexe sur [O , 1 [ et sur ] 1 , $\sqrt [ 4 ] { 3 } [$ et concave sur $] \sqrt [ 4 ] { 3 } , + \infty [$ 

8 . Déterminons les points d'intersection entre la représentation graphique de $f$ et l'asymptote en +o en résolvant l'équation $f ( x ) = x .$ . On a 

$$
f (x) = x \iff x \left(\mathrm{e} ^ {1 / \left(1 - x ^ {2}\right)} - 1\right) = 0 \iff \left(x = 0 \text {   ou   } \mathrm{e} ^ {1 / \left(1 - x ^ {2}\right)} = 1\right).
$$

Il n'y a donc $\mathtt { q u ' u n }$ seul point intersection entre la représentation graphique de f et la droite asymptote en +o qui est le point (0, 0) car l 'équation $1 / ( 1 - x ^ { 2 } ) = 0$ $\mathbf { n } ^ { \prime } \mathbf { a }$ pas de solution . 

9 . Représentation graphique de $f .$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/f654cbe64f33d39bf4540aeeacb9e2a9f8f73b25dbdd15a3ca2bed2892606ac6.jpg)


## 17 .8 Exercices de synthèse

EXERCICE 10 Pour $n \in \mathbb { N }$ , on désigne par $f _ { n }$ la fonction définie sur $\mathbb { R } _ { + } ^ { * }$ par 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} \frac {x ^ {n} \ln (x)}{x ^ {2} - 1} & s i x \neq 1 \\ \frac {1}{2} & s i x = 1 \end{array} \right.
$$

1 - Calculer le développement limité à l 'ordre 2 de fo au voisinage de 1 . En déduire le développement limité à l 'ordre 2 de $f _ { n }$ au voisinage de 1 pour $n \in \mathbb { N } ^ { * }$ 

2 - Montrer que pour tout $n \in \mathbb N$ l 'application $f _ { n }$ est dérivable en 1 et calculer $f _ { n } ^ { \prime } ( 1 )$ 

3 - Donner l 'équation de la tangente à la représentation graphique $\mathcal { C } _ { n }$ de $f _ { n }$ dans un repère orthonormé au point d 'abscisse 1 . Préciser la position de la courbe $\mathcal { C } _ { n }$ par rapport à sa tangente au point d 'abscisse 1 dans un voisinage de ce point. 

EXERCICE 1 1 Étudier la fonction f définie par $f ( x ) = x ^ { 2 }$ arctan $\left( { \frac { 1 } { 1 + x } } \right)$ en précisant quelles sont les branches infinies de $f .$ 

EXERCICE 12 Soit $f : x \longmapsto \left( \cos ( x ) \right) ^ { 1 / x }$ 

$\textit { 1 - S u r }$ quel ensemble $\mathcal { D } _ { f }$ <sup>la</sup> <sup>fonction</sup> f <sup>est- elle</sup> <sup>définie</sup> ? <sup>Vérifier</sup> <sup>que</sup> f <sup>est</sup> dérivable sur $\mathcal { D } _ { f }$ et calculer sa dérivée $f ^ { \prime }$ 

2 - Calculer le développement limité de f au voisinage de 0 à l 'ordre 2 . 

3 - Montrer que f est prolongeable par continuité sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ . O n note $\widetilde { f }$ le prolongement de $ { f } \dot { a } \left] - \frac { \pi } { 2 } , \frac { \pi } { 2 } \right]$ 

4 <sup>- Montrer</sup> <sup>que</sup> $\widetilde { f }$ est de classe $\begin{array}{c} \begin{array} { r } { \mathcal { C } ^ { 1 } \ s u r ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ . } \end{array}   \end{array}$ 

EXERCICE 13 

Soit f la fonction definie par $f ( x ) = 3 - x { \frac { \mathrm { s h } ( x ) } { \mathrm { c h } ( x ) - 1 } }$ 

1 - En utilisant la formule des accroissements finis, montrer que pour tout $x \in \mathbb { R } _ { + } ^ { * }$ on a $\operatorname { s h } ( x ) > x$ 

2 - Donner le développement limité au voisinage de à l 'ordre de f . Que <sup>peut- on</sup> <sup>en</sup> <sup>déduire</sup> <sup>en</sup> 0 <sup>pour</sup> f ? 

3 - Donner le tableau de variation de $f$ 

4 - Montrer que la droite d 'équation $y = - x + 3$ est une asymptote à la repré sentation graphique de f en +o . Préciser la position de la courbe par rapport à cette asymptote. 

5 - Montrer que $f ( 2 ) f ( 3 ) < 0$ . En déduire qu 'il existe un réel $c \in ] 2$ , 3[ tel que $f ( c ) = 0$ et que ce réel est le seul zéro de f sur $\mathbb { R } ^ { + }$ , c 'est- à-dire le seul réel positif à vérifier $f ( c ) = 0$ 

6 - Tracer l a représentation graphique d e $f .$ 

## 1 7.9 Solution des exercices

## Solution de l'exercice 1

Les développements limités d'ordre 3 en 0 des fonctions sinus hyperbolique <sub>et</sub> cosinus hyperbolique sont 

$$
\operatorname{ch} (x) = 1 + \frac {x ^ {2}}{2 !} + \mathcal {O} _ {0} (x ^ {3}) \quad \text {et} \quad \dot {\sin} (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3}).
$$

La partie régulière du développement limité d'ordre 3 en 0 de la fonction $x \mapsto \operatorname { c h } ( x ) \sin ( x )$ est obtenue en conservant les monômes de degré inférieu ou égal à 3 dans l 'expression du produit des parties régulières de ces deux développements limités. On a 

$$
\left(1 + \frac {x ^ {2}}{2 !}\right) \times \left(x - \frac {x ^ {3}}{3 !}\right) = x - \frac {x ^ {3}}{6} + \frac {x ^ {3}}{2} - \frac {x ^ {5}}{1 2} = x + \frac {x ^ {3}}{3} - \frac {x ^ {5}}{1 2}.
$$

La partie régulière du développement limité d'ordre 3 en 0 de $x \mapsto \operatorname { c h } ( x ) \sin ( x )$ est donc $x + { \frac { 1 } { 3 } } x ^ { 3 }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/ee9d350e9a7f3c55381c4b5bdb2dbcd36260d5b0346ee4ec30fb1b68147610d6.jpg)


Comme cela est indiqué dans la mise en garde de la page 831 , même si le monôme $x ^ { 5 }$ est présent lorsque le produit est explicité, on ne dispose pas pour autant du développement limité d'ordre 5 en 0 de la fonction car d'autres termes faisant intervenir le monôme $x ^ { 5 }$ n 'ont pas été pris en compte dès le départ dans les développements limités des fonctions sinus et cosinus hyperbolique. 

## Solution de l'exercice 2

Le développement limité d'ordre 5 en 0 de la fonction tangente s'obtient en efectuant la division selon les puissances croissantes à l'ordre 5 de la partie régulière du développement limité d'ordre 5 en 0 de la fonction sinus par la partie régulière du développement limité d'ordre 5 en 0 de la fonction cosinus, autrement dit en efectuant la division de $P _ { 1 }$ par $Q _ { 1 }$ où 

$$
P _ {1} = X - \frac {X ^ {3}}{3 !} + \frac {X ^ {5}}{5 !} \quad \text { et } \quad Q _ {1} = 1 - \frac {X ^ {2}}{2 !} + \frac {X ^ {4}}{4 !}.
$$

On obtient 

$$
\tan (x) = x + \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5}).
$$

Le développement limité d'ordre 5 en 0 de l a fonction tangente hyperbolique s'obtient en efectuant la division selon les puissances croissantes à l'ordre 5 de la partie régulière du développement limité d'ordre 5 en 0 de la fonction sinus hyperbolique par la partie régulière du développement limité d'ordre 5 en 0 de la fonction cosinus hyperbolique, autrement dit en efectuant la division de $P _ { 2 }$ par $Q _ { 2 }$ où 

$$
P _ {2} = x + \frac {X ^ {3}}{3 !} + \frac {X ^ {5}}{5 !} \quad \mathrm{et} \quad Q _ {2} = 1 + \frac {X ^ {2}}{2 !} + \frac {X ^ {4}}{4 !}.
$$

On obtient 

$$
\operatorname{th} (x) = x - \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5}).
$$

Le développement limité d'ordre 5 e n 0 de $x \mapsto \tan ( x ) / \operatorname { t h } ( x )$ n e peut pas s 'obtenir en efectuant la division selon les puissances croissantes à l 'ordre 5 du polynôme de la partie régulière du développement limité d'ordre 5 en 0 de la fonction tangente par le polynôme de la partie régulière du développement limité d'ordre 5 en 0 de la fonction tangente hyperbolique car celui-ci est de valuation non nulle. On commence par écrire 

$$
{\frac {P _ {3}}{Q _ {3}}} = {\frac {X + {\frac {1}{3}} X ^ {3} + {\frac {2}{1 5}} X ^ {5}}{X - {\frac {1}{3}} X ^ {3} + {\frac {2}{1 5}} X ^ {5}}} = {\frac {1 + {\frac {1}{3}} X ^ {2} + {\frac {2}{1 5}} X ^ {4}}{1 - {\frac {1}{3}} X ^ {2} + {\frac {2}{1 5}} X ^ {4}}}
$$

puis on efectue la division selon les puissances croissantes à l'ordre 4 (et non pas à l'ordre 5) de $P _ { 4 }$ par $Q _ { 4 }$ où 

$$
P _ {4} = 1 + \frac {X ^ {2}}{3} + \frac {2 X ^ {4}}{1 5} \quad \mathrm{et} \quad Q _ {4} = 1 - \frac {X ^ {2}}{3} + \frac {2 X ^ {4}}{1 5}.
$$

O n obtient 

$$
\frac {\tan (x)}{\operatorname{th} (x)} = 1 + \frac {2 x ^ {2}}{3} + \frac {2 x ^ {4}}{9} + \mathcal {O} _ {0} (x ^ {4}).
$$

On remarquera que la fonction $x \mapsto \tan ( x ) / \operatorname { t h } ( x )$ étant paire, la partie régulière de son développement limité ne possède que des monômes de degré pair. On peut ainsi écrire 

$$
{\frac {\tan (x)}{\operatorname{th} (x)}} = 1 + {\frac {2 x ^ {2}}{3}} + {\frac {2 x ^ {4}}{9}} + \mathcal {O} _ {0} (x ^ {5})
$$

ce qui constitue le développement limité d'ordre 5 en 0 de la fonction étudiée. 

## Solution de l'exercice 3

Remarquons que $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) = 0 } \end{array}$ et que $f$ est un polynôme de degré 2 donc qu'il constitue son propre développement limité d'ordre n en 0 pour tout entier n supérieur à 2 . Par ailleurs , le développement limité d 'ordre 4 en 0 de g en 0 est 

$$
g (y) = - 1 + y - y ^ {2} + y ^ {3} - y ^ {4} + \mathcal {O} _ {0} (y ^ {4}).
$$

D'après la proposition 17.5, l a partie régulière du développement limité d 'ordre 4 en 0 de $g \circ f$ est obtenue en conservant les monômes de degré inférieur ou égal à 4 de la fonction polynomiale $Q \circ P$ où 

$$
P = 2 X + X ^ {2} \quad \mathrm{et} \quad Q = - 1 + X - X ^ {2} + X ^ {3} - X ^ {4}.
$$

On a 

$$
\begin{array}{r l} & {Q \circ P = - 1 + (2 X + X ^ {2}) - (2 X + X ^ {2}) ^ {2} + (2 X + X ^ {2}) ^ {3} - (2 X + X ^ {2}) ^ {4}} \\ & {\qquad = - 1 + 2 X + X ^ {2} - 4 X ^ {2} - 4 X ^ {3} - X ^ {4} + 8 X ^ {3} + 1 2 X ^ {4} + 6 X ^ {5} + X ^ {6}} \\ & {\qquad \qquad - 1 6 X ^ {4} - 3 2 X ^ {5} - 2 4 X ^ {6} - 8 X ^ {7} - X ^ {8}} \\ & {\qquad = - 1 + 2 X - 3 X ^ {2} + 4 X ^ {3} - 5 X ^ {4} - 2 6 X ^ {5} - 2 3 X ^ {6} - 8 X ^ {7} - X ^ {8}.} \end{array}
$$

On notera qu 'il n 'est pas utile d'écrire les monômes de degré supérieur strictement à 4 lorsque l 'on efectue les diférents calculs avec la formule du binôme de Newton. On déduit du calcul précédent que le développement limité d'ordre 4 en 0 de $g \circ f$ a pour partie régulière 

$$
- 1 + 2 x - 3 x ^ {2} + 4 x ^ {3} - 5 x ^ {4}.
$$

Il ne faut surtout pas penser que le développement limité d'ordre 5 en O de $g \circ f$ a pour partie régulière 

$$
- 1 + 2 x - 3 x ^ {2} + 4 x ^ {3} - 5 x ^ {4} - 2 6 x ^ {5}.
$$

Le coeficient du monôme $X ^ { 5 }$ est erroné puisqu'il manque la contribution $( 2 X ) ^ { 5 }$ issue du terme $( 2 X + X ^ { 2 } ) ^ { 5 }$ que l 'on devrait rajouter à notre calcul pour obtenir un développement limité d'ordre 5 en 0 . 

## Solution de l'exercice 4

1 - Pour tout $x \in ] - 1 , 1 [ ,$ on a 

$$
- \frac {1}{\sqrt {1 - x ^ {2}}} = - (1 - x ^ {2}) ^ {- \frac {1}{2}}.
$$

${ \mathrm { O r } } ^ { ( 2 0 ) }$ pour $\alpha \in \mathbb { R } _ { + } ^ { * }$ ， 

$$
(1 + u) ^ {\alpha} = 1 + \alpha u + \alpha (\alpha - 1) \frac {u ^ {2}}{2 !} + \ldots + \alpha (\alpha - 1) \dots (\alpha - n + 1) \frac {u ^ {n}}{n !} + \mathcal {O} _ {0} (u ^ {n}).
$$

Pour $\alpha = - { \textstyle { \frac { 1 } { 2 } } } .$ , on obtient 

$$
(1 + u) ^ {- \frac {1}{2}} = 1 - \frac {1}{2} u + \frac {1}{2} \frac {3}{2} \frac {1}{2 !} u ^ {2} + \ldots + (- 1) ^ {n} \frac {1}{2} \frac {3}{2} \dots (n - \frac {1}{2}) \frac {1}{n !} u ^ {n} + \mathcal {O} _ {0} (u ^ {n}).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } x ^ { 2 } = 0 , } \end{array}$ on en déduit que 

$$
(1 - x ^ {2}) ^ {- \frac {1}{2}} = 1 + \frac {1}{2} x ^ {2} + \frac {1}{2} \frac {3}{2} \frac {1}{2 !} x ^ {4} + \ldots + \frac {1}{2} \frac {3}{2} \dots (n - \frac {1}{2}) \frac {1}{n !} x ^ {2 n} + \mathcal {O} _ {0} (x ^ {2 n}).
$$

On a donc 

$$
- \frac {1}{\sqrt {1 - x ^ {2}}} = - 1 - \frac {1}{2} x ^ {2} - \frac {1}{2} \frac {3}{2} \frac {1}{2 !} x ^ {4} - \ldots - \frac {1}{2} \frac {3}{2} \dots \left(n - \frac {1}{2}\right) \frac {1}{n !} x ^ {2 n} + \mathcal {O} _ {0} (x ^ {2 n}).
$$

2 - L a fonction arc-cosinus est dérivable sur ] - 1 , 1 [ e t pour $x \in ] - 1 , 1 [$ on a 

$$
\arccos (x) ^ {\prime} = - \frac {1}{\sqrt {1 - x ^ {2}}}.
$$

Comme $\begin{array} { r } { \operatorname { a r c c o s } ( 0 ) = \frac { \pi } { 2 } } \end{array}$ , la proposition 17.6 indique que 

$$
\begin{array}{c} \operatorname{arccos} (x) = \frac {\pi}{2} - x - \frac {1}{2} \frac {1}{3} x ^ {3} - \frac {1}{2} \frac {3}{2} \frac {1}{2 !} \frac {1}{5} x ^ {5} - \frac {1}{2} \frac {3}{2} \frac {5}{2} \frac {1}{3 !} \frac {1}{7} x ^ {7} - \dots \\ \dots - \frac {1}{2} \frac {3}{2} \dots \left(n - \frac {1}{2}\right) \frac {1}{n !} \frac {1}{2 n + 1} x ^ {2 n + 1} + \mathcal {O} _ {0} (x ^ {2 n + 1}). \end{array}
$$

Pour tout $k \in \mathbb { N } ^ { * }$ , on a 

$$
\frac {1}{2} \frac {3}{2} \dots \left(k - \frac {1}{2}\right) \frac {1}{k !} = \frac {1 3 5 \cdots (2 k - 1)}{2 ^ {k} k !}
$$

et 

$$
2 ^ {k}   k! = 2 ^ {k}   \underbrace {(1   2   3   \cdots   k)} _ {k \text { terms }} = 2   2   2   2   3   \dots   2   k = 2   4   6   \dots   2   k.
$$

On a donc 

$$
\frac {1}{2} \frac {3}{2} \dots \left(k - \frac {1}{2}\right) \frac {1}{k !} = \frac {1 3 5 \cdots (2 k - 1)}{2 4 6 \cdots 2 k}.
$$

On en conclut que 

$$
\begin{array}{c} \arccos (x) = \frac {\pi}{2} - x - \frac {1}{2} \frac {1}{3} x ^ {3} - \frac {1 3}{2 4} \frac {1}{5} x ^ {5} - \frac {1 3 5}{2 4 6} \frac {1}{7} x ^ {7} - \dots \\ \dots - \frac {1 3 5 \cdots (2 n - 1)}{2 4 6 \cdots 2 n} \frac {x ^ {2 n + 1}}{2 n + 1} + \mathcal {O} _ {0} (x ^ {2 n + 1}). \end{array}
$$

Solution de l'exercice 5 

1 - On a les développements limités suivants en 0 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \mathcal {O} _ {0} (x ^ {6}) \quad \mathrm{et} \quad \cos (x) = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} - \frac {x ^ {6}}{6 !} + \mathcal {O} _ {0} (x ^ {6}).
$$

On en déduit que 

$$
\begin{array}{c} {{\cos (2 x) = 1 - \frac {(2 x) ^ {2}}{2 !} + \frac {(2 x) ^ {4}}{4 !} - \frac {(2 x) ^ {6}}{6 !} + \mathcal {O} _ {0} (x ^ {6})}} \\ {{= 1 - 2 x ^ {2} + \frac {2}{3} x ^ {4} - \frac {4}{4 5} x ^ {6} + \mathcal {O} _ {0} (x ^ {6}).}} \end{array}
$$

D'après la proposition 1 7.4, le développement limité d'ordre 6 en 0 de l'appli cation $f : x \in \mathbb { R } \mapsto \sin ( x )$ cos(2x) est donné par 

$$
f (x) = \left(x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !}\right) \times \left(1 - 2 x ^ {2} + \frac {2}{3} x ^ {4} - \frac {4}{4 5} x ^ {6}\right) + \mathcal {O} _ {0} (x ^ {6}).
$$

En développant le produit et en ne retenant que les monômes de degré inférieur ${ \dot { \hat { \mathbf { a } } } } \ 6 ,$ on obtient 

$$
f (x) = x - \frac {1 3 x ^ {3}}{6} + \frac {1 2 1 x ^ {5}}{1 2 0} + \mathcal {O} (x ^ {6}).
$$

2 - On a les développements limités suivants en 0 

$$
\ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \mathcal {O} _ {0} (x ^ {4}) \quad \mathrm{et} \quad \cos (x) = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \mathcal {O} _ {0} (x ^ {4}).
$$

D'après la proposition 1 7.4, le développement limité d'ordre 4 en 0 de l'application $f : x \in \mathbb { R } \mapsto \cos ( x )$ ln ( l + x) est donné par 

$$
f (x) = \left(1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) \times \left(x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4}\right) + \mathcal {O} _ {0} (x ^ {4}).
$$

En développant le produit et en ne retenant que les monômes de degré inférieur à 4, on obtient 

$$
f (x) = x - \frac {x ^ {2}}{2} - \frac {x ^ {3}}{6} + \mathcal {O} (x ^ {4})
$$

3 - On a le développement limité suivant en 0 

$$
\begin{array}{r l} & {\sqrt {1 + u} = (1 + u) ^ {\frac {1}{2}} = 1 + \frac {1}{2} u + \frac {1}{2} \left(- \frac {1}{2}\right) \frac {u ^ {2}}{2 !} + \frac {1}{2} \left(- \frac {1}{2}\right) \left(- \frac {1}{2}\right) \left(- \frac {3}{2}\right) \frac {u ^ {3}}{3 !} + \mathcal {O} _ {0} (u ^ {3})} \\ & {\qquad = 1 + \frac {u}{2} - \frac {u ^ {2}}{8} + \frac {u ^ {3}}{1 6} + \mathcal {O} _ {0} (u ^ {3}).} \end{array}
$$

On en déduit que 

$$
\sqrt {1 - x} = 1 - \frac {x}{2} - \frac {x ^ {2}}{8} - \frac {x ^ {3}}{1 6} + \mathcal {O} _ {0} (x ^ {3}).
$$

La fonction polynomiale $x \mapsto x ^ { 3 } + 1$ de degré 3 ${ \mathrm { e s t } } ^ { ( 2 1 ) }$ son propre développement limité d'ordre 3 en O . D 'après la proposition 1 7.4, le développement limité d 'ordre 3 en 0 de l'application $f : x \in \mathbb { R } \mapsto \left( x ^ { 3 } + 1 \right) { \sqrt { 1 - x } }$ est donné par 

$$
f (x) = \left(x ^ {3} + 1\right) \times \left(1 - \frac {x}{2} - \frac {x ^ {2}}{8} - \frac {x ^ {3}}{1 6}\right) + \mathcal {O} _ {0} (x ^ {3}).
$$

En développant le produit et en ne retenant que les monômes de degré inférieur à 3 , on obtient 

$$
f (x) = 1 - \frac {x}{2} - \frac {x ^ {2}}{8} + \frac {1 5 x ^ {3}}{1 6} + \mathcal {O} _ {0} (x ^ {3}).
$$

4 - On a les développements limités suivants en 0 

$$
\sin (x) = x + \mathcal {O} _ {0} (x ^ {2}) \quad \mathrm{et} \quad \cos (x) = 1 - \frac {x ^ {2}}{2 !} + \mathcal {O} _ {0} (x ^ {2})
$$

d'où 

$$
\sin (x) - 1 = - 1 + x + \mathcal {O} _ {0} (x ^ {2}) \quad \mathrm{et} \quad \cos (x) + 1 = 2 - \frac {x ^ {2}}{2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \cos ( x ) + 1 = 2 \neq 0 } \end{array}$ , on obtient le développement limité d'ordre 2 en 0 de $\textstyle x \mapsto { \frac { \sin ( x ) - 1 } { \cos ( x ) + 1 } }$ en efectuant la division selon les puissances croissantes de $- 1 + X$ par $\textstyle { \dot { 2 } } - { \frac { 1 } { 2 } } X ^ { 2 }$ à l'ordre 2 . 

$$
\begin{array}{c c} - 1 + X & \frac {2 - \frac {1}{2} X ^ {2}}{- \frac {1}{2} + \frac {1}{2} X - \frac {1}{8} X ^ {2}} \\ - (- 1 \qquad + \frac {1}{4} X ^ {2}) \\ \hline X - \frac {1}{4} X ^ {2} & \\ - (X \qquad - \frac {1}{4} X ^ {3}) & \\ \hline - \frac {1}{4} X ^ {2} + \frac {1}{4} X ^ {3} & \\ - (- \frac {1}{4} X ^ {2} \qquad + \frac {1}{1 6} X ^ {4}) & \\ \hline \frac {1}{4} X ^ {3} - \frac {1}{1 6} X ^ {4} & \end{array}
$$

On en conclut que le développement limité d'ordre 2 en 0 de $\textstyle x \mapsto { \frac { \sin ( x ) - 1 } { \cos ( x ) + 1 } }$ est 

$$
{\frac {\sin (x) - 1}{\cos (x) + 1}} = - {\frac {1}{2}} + {\frac {1}{2}} x - {\frac {1}{8}} x ^ {2} + \mathcal {O} (x ^ {2}).
$$

5 - On a les développements limités suivants en 0 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {3}) \quad \mathrm{et} \quad \ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} + \mathcal {O} _ {0} (x ^ {3})
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } \sin ( x ) = 0 , } \end{array}$ il n'est pas possible d'obtenir le développement limité de $f : x \mapsto { \frac { \ln ( 1 + x ) } { \sin ( x ) } }$ en efectuant une division selon les puissances croissantes . Considérons les développements limités à l'ordre 4 en 0 des fonctions au numérateur et dénominateur de la fonction définissant f. 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {4}) \quad \mathrm{et} \quad \ln (1 + x) = x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \mathcal {O} _ {0} (x ^ {4}).
$$

On en déduit que 

$$
f (x) = \frac {\ln (1 + x)}{\sin (x)} = \frac {x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \mathcal {O} _ {0} (x ^ {4})}{x - \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {4})} = \frac {1 - \frac {x}{2} + \frac {x ^ {2}}{3} - \frac {x ^ {3}}{4} + \mathcal {O} _ {0} (x ^ {3})}{1 - \frac {x ^ {2}}{6} + \mathcal {O} _ {0} (x ^ {3})}.
$$

On obtient le développement limité d'ordre 3 en 0 de en efectuant la division selon les puissances croissantes de $\textstyle 1 - { \frac { 1 } { 2 } } X + { \frac { 1 } { 3 } } X ^ { 2 } - { \frac { 1 } { 4 } } X ^ { 3 }$ par $1 - { \textstyle { \frac { 1 } { 6 } } } X ^ { 2 }$ à l'ordre 3 . 

$$
\left| \begin{array}{cccc} 1 & - \frac {1}{2} X & + \frac {1}{3} X ^ {2} & - \frac {1}{4} X ^ {3} &  \\ - (1 &  & - \frac {1}{6} X ^ {2}) &  &  \\ \hline  & - \frac {1}{2} X & + \frac {1}{2} X ^ {2} & - \frac {1}{4} X ^ {3} &  \\ - ( & X &  & - \frac {1}{1 2} X ^ {3}) &  \\ \hline  &  & - \frac {1}{2} X ^ {2} & - \frac {1}{3} X ^ {3} &  \\ - ( &  & - \frac {1}{4} X ^ {2} &  & - \frac {1}{1 2} X ^ {4}) \\ \hline  &  &  & - \frac {1}{3} X ^ {3} & + \frac {1}{1 2} X ^ {4} \\ - ( &  &  &  & - \frac {1}{1 8} X ^ {5}) \\ \hline  &  &  & \frac {1}{1 2} X ^ {4} & + \frac {1}{1 8} X ^ {5} \\ \end{array} \right|
$$

On en conclut que le développement limité d'ordre 3 en 0 de f est 

$$
f (x) = 1 - \frac {1}{2} x + \frac {1}{2} x ^ {2} - \frac {1}{3} x ^ {3} + \mathcal {O} (x ^ {3}).
$$

6 - Commençons par déterminer le développement limité d'ordre 3 en 0 de la fonction arc-sinus. Pour $x \in ] - 1 , 1 [$ on a 

$$
\arcsin (x) ^ {\prime} = \frac {1}{\sqrt {1 - x ^ {2}}} = (1 - x ^ {2}) ^ {- \frac {1}{2}}.
$$

De plus, du développement limité suivant au voisinage de 0 

$$
(1 + u) ^ {\alpha} = 1 + \alpha u + \mathcal {O} _ {0} (u),
$$

on déduit que 

$$
(1 + u) ^ {- \frac {1}{2}} = 1 - \frac {u}{2} + \mathcal {O} _ {0} (u)
$$

puis que 

$$
(1 - x ^ {2}) ^ {- \frac {1}{2}} = 1 + \frac {x ^ {2}}{2} + \mathcal {O} _ {0} (x ^ {2})
$$

Comme arcsin(O) = 0, on obtient en utilisant la proposition 1 7 . 6 , 

$$
\arcsin (x) = x + \frac {x ^ {3}}{6} + \mathcal {O} _ {0} (x ^ {3}).
$$

Par ailleurs, on a le développement limité suivant au voisinage de 0 

$$
\mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2 !} + \frac {u ^ {3}}{3 !} + \mathcal {O} _ {0} (u ^ {3}).
$$

Comme $\operatorname* { l i m } _ { x \to 0 }$ arcsin(x) = 0 , la proposition 1 7 . 5 indique que 

$$
\begin{array}{r l} & {\exp (\arcsin (x)) = 1 + \left(x + \frac {x ^ {3}}{6}\right) + \frac {1}{2} \left(x + \frac {x ^ {3}}{6}\right) ^ {2} + \frac {1}{6} \left(x + \frac {x ^ {3}}{6}\right) ^ {3} + \mathcal {O} _ {0} (x ^ {3})} \\ & {\qquad = 1 + x + \frac {x ^ {3}}{6} + \frac {1}{2} x ^ {2} + \frac {1}{6} x ^ {3} + \mathcal {O} _ {0} (x ^ {3})} \\ & {\qquad = 1 + x + \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} + \mathcal {O} _ {0} (x ^ {3}).} \end{array}
$$

7 - Pour $x \in \mathbb { R } ^ { \ast }$ , on a 

$$
f (x) = x \operatorname{ch} (x) ^ {\frac {1}{x}} = x \exp \left(\frac {1}{x} \ln (\operatorname{ch} (x))\right).
$$

On peut remarquer le terme x intervenant en produit dans l'expression de f. Pour obtenir le développement limité d'ordre 4 en 0 de $f ,$ , on peut donc se contenter de calculer le développement limité d'ordre 3 en 0 de x f-t exp $\textstyle { \left( { \frac { 1 } { x } } \ln ( \cosh ( x ) ) \right) }$ . Pour se faire, on a besoin du développement limité d'ordre 4 en 0 de x f-t ln(ch(x) ) et non du développement limité d'ordre 3 en 0 en raison du terme $\textstyle { \frac { 1 } { x } }$ 

On a les développements limités suivants au voisinage de 0 

$$
\begin{array}{r l r} & & {\mathrm{ch} (x) = 1 + \frac {x ^ {2}}{2 !} + \frac {x ^ {\dot {4}}}{4 !} + \mathcal {O} _ {0} (x ^ {4})} \\ & {\mathrm{et}} & {\ln (1 + u) = u - \frac {u ^ {2}}{2} + \frac {u ^ {3}}{3} - \frac {u ^ {4}}{4} + \mathcal {O} _ {0} (u ^ {4}).} \end{array}
$$

On en déduit que 

$$
\begin{array}{r l} & {\ln (\operatorname{ch} (x)) = \ln (1 + (\operatorname{ch} (x) - 1)) = \left(\frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) - \frac {1}{2} \left(\frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {2}} \\ & {\qquad + \frac {1}{3} \left(\frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {3} - \frac {1}{4} \left(\frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !}\right) ^ {4} + \mathcal {O} _ {0} (x ^ {4})} \\ & {\qquad = \frac {x ^ {2}}{2} - \frac {x ^ {4}}{1 2} + \mathcal {O} _ {0} (x ^ {4}).} \end{array}
$$

On a donc 

$$
\frac {1}{x} \ln (\operatorname{ch} (x)) = \frac {x}{2} - \frac {x ^ {3}}{1 2} + \mathcal {O} _ {0} (x ^ {3})
$$

On a le développement limité suivant au voisinage de 0 

$$
\mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2 !} + \frac {u ^ {3}}{3 !} + \mathcal {O} _ {0} (u ^ {3})
$$

d'où 

$$
\begin{array}{r} \exp \left(\frac {1}{x} \ln (\operatorname{ch} (x))\right) = 1 + \left(\frac {x}{2} - \frac {x ^ {3}}{1 2}\right) + \frac {1}{2} \left(\frac {x}{2} - \frac {x ^ {3}}{1 2}\right) ^ {2} + \frac {1}{6} \left(\frac {x}{2} - \frac {x ^ {3}}{1 2}\right) ^ {3} + \mathcal {O} _ {0} (x ^ {3}) \\ = 1 + \frac {x}{2} + \frac {x ^ {2}}{8} - \frac {x ^ {3}}{1 6} + \mathcal {O} _ {0} (x ^ {3}). \end{array}
$$

Finalement, le développement limité d'ordre 4 en 0 de f est 

$$
f (x) = x \exp \left(\frac {1}{x} \ln (\operatorname{ch} (x))\right) = x + \frac {x ^ {2}}{2} + \frac {x ^ {3}}{8} - \frac {x ^ {4}}{1 6} + \mathcal {O} _ {0} (x ^ {4}).
$$

8 - La dérivée de la fonction argument tangente hyperbolique est $\textstyle x \mapsto { \frac { 1 } { 1 - x ^ { 2 } } }$ On a le développement limité d'ordre 2 en 0 suivant : 

$$
\mathbf {\Pi} _ {1 - u} ^ {1} = 1 + u + u ^ {2} + \mathcal {O} _ {0} (u ^ {2})
$$

d'où on déduit que 

$$
\frac {1}{1 - x ^ {2}} = 1 + x ^ {2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Comme la fonction argument tangente hyperbolique prend la valeur 0 en O, la proposition 1 7.6 indique que 

$$
\operatorname{argth} (x) = x + \frac {1}{3} x ^ {3} + \mathcal {O} _ {0} (x ^ {3}).
$$

9 - O n a 

$$
f (x) = (1 + \arctan (x)) ^ {x / \sin^ {2} (x)} = \exp \left(\frac {x \ln (1 + \arctan (x))}{\sin^ {2} (x)}\right).
$$

Commençons par déterminer un développement limité au voisinage de 0 pour la fonction arc-tangente. Pour $\begin{array} { r } { x \in ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ , } \end{array}$ on a 

$$
\arctan (x) ^ {\prime} = \frac {1}{1 + x ^ {2}}.
$$

On a 

$$
\frac {1}{1 + u} = 1 - u + \mathcal {O} _ {0} (u) \quad \mathrm{d} ^ {\prime} \mathrm{o} \grave {\mathrm{u}} \quad \frac {1}{1 + x ^ {2}} = 1 - x ^ {2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Comme arctan(O) = 0, on obtient en utilisant la proposition 1 7 . 6 , 

$$
\arctan (x) = x - \frac {x ^ {3}}{3} + \mathcal {O} _ {0} (x ^ {3}).
$$

O n a le développement limité suivant au voisinage de 0 

$$
\ln (1 + u) = u - \frac {u ^ {2}}{2} + \frac {u ^ {3}}{3} + \mathcal {O} _ {0} (u ^ {3})
$$

Comme $\scriptstyle \operatorname* { l i m } _ { x \to 0 }$ arctan(x) = 0, la proposition 1 7.5 indique que 

$$
\begin{array}{r} \ln (1 + \arctan (x)) = \left(x - \frac {x ^ {3}}{3}\right) - \frac {1}{2} \left(x - \frac {x ^ {3}}{3}\right) ^ {2} + \frac {1}{3} \left(x - \frac {x ^ {3}}{3}\right) ^ {3} + \mathcal {O} _ {0} (x ^ {3}) \\ = x - \frac {x ^ {3}}{3} - \frac {1}{2} x ^ {2} + \frac {1}{3} x ^ {3} + \mathcal {O} _ {0} (x ^ {3}) = x - \frac {1}{2} x ^ {2} + \mathcal {O} _ {0} (x ^ {3}). \end{array}
$$

On a 

$$
\sin (x) = x - \frac {x ^ {3}}{3 !} + {\mathcal {O}} _ {0} (x ^ {4}) \quad \mathrm {d^ {\prime} o\dot {u}} \quad \sin^ {2} (x) = x ^ {2} - \frac {x ^ {4}}{3} + {\mathcal {O}} _ {0} (x ^ {4}).
$$

On en déduit que 

$$
\frac {x \ln (1 + \arctan (x))}{\sin^ {2} (x)} = \frac {x ^ {2} - \frac {1}{2} x ^ {3} + \mathcal {O} _ {0} (x ^ {4})}{x ^ {2} - \frac {1}{3} x ^ {4} + \mathcal {O} _ {0} (x ^ {4})} = \frac {1 - \frac {1}{2} x + \mathcal {O} _ {0} (x ^ {2})}{1 - \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2})}.
$$

De plus, 

$$
\frac {1}{1 + u} = 1 - u + u ^ {2} + \mathcal {O} _ {0} (u ^ {2}) \quad \mathrm{d} ^ {\prime} \text {où} \quad \frac {1}{1 - \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2})} = 1 + \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2})
$$

et 

$$
\frac {x \ln (1 + \arctan (x))}{\sin^ {2} (x)} = \left(1 - \frac {1}{2} x + \mathcal {O} _ {0} (x ^ {2})\right) \left(1 + \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2})\right) = 1 - \frac {1}{2} x + \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Enfin, on a le développement limité suivant au voisinage de 0 

$$
\mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2 !} + \mathcal {O} _ {0} (u ^ {2}),
$$

mais, comme $\begin{array} { r } { \operatorname* { l i m } _ { x  0 } x \ln ( 1 + \arctan ( x ) ) / \sin ^ { 2 } ( x ) = 1 } \end{array}$ , pour utiliser la proposition 17.5 une étape préliminaire est indispensable 

$$
f (x) = \exp \left(\frac {x \ln (1 + \arctan (x))}{\sin^ {2} (x)}\right) = \mathrm{e} \exp \left(\frac {x \ln (1 + \arctan (x))}{\sin^ {2} (x)} - 1\right).
$$

On obtient finalement 

$$
\begin{array}{r l} & {f (x) = \mathrm{e} \exp (- \frac {1}{2} x + \frac {1}{3} x ^ {2} + \mathcal {O} _ {0} (x ^ {2}))} \\ & {\quad = \mathrm{e} \left(1 + \left(- \frac {1}{2} x + \frac {1}{3} x ^ {2}\right) + \frac {1}{2} \left(- \frac {1}{2} x + \frac {1}{3} x ^ {2}\right) ^ {2} + \mathcal {O} _ {0} (x ^ {2})\right)} \\ & {\quad = \mathrm{e} \left(1 - \frac {x}{2} + \frac {1 1 x ^ {2}}{2 4}\right) + \mathcal {O} _ {0} (x ^ {2}) = \mathrm{e} - \frac {\mathrm{e} x}{2} + \frac {1 1 \mathrm{e} x ^ {2}}{2 4} + \mathcal {O} _ {0} (x ^ {2}).} \end{array}
$$

## Solution de l'exercice 6

1 - Soit $f : x \in \mathbb { R } \mapsto \cos ^ { 2 } ( 2 x )$ . Considérons au voisinage de 0 la fonction $f _ { 0 }$ définie par $\begin{array} { r } { f _ { 0 } ( t ) = f ( t + \frac { \pi } { 6 } ) } \end{array}$ . On a 

$$
f _ {0} (t) = \left(\cos \left(2 t + \frac {\pi}{3}\right)\right) ^ {2} = \left(\frac {1}{2} \cos (2 t) - \frac {\sqrt {3}}{2} \sin (2 t)\right) ^ {2}.
$$

Les développements limités en 0 à l'ordre <sup>4</sup> de sinus et cosinus sont 

$$
\sin (u) = u - \frac {u ^ {3}}{3 !} + \mathcal {O} _ {0} (u ^ {4}) \quad \mathrm{et} \quad \cos (u) = 1 - \frac {u ^ {2}}{2 !} + \frac {u ^ {4}}{4 !} + \mathcal {O} _ {0} (u ^ {4}).
$$

On en déduit, en efectuant la substitution $u = 2 t$ et en sommant les deux développements limités, que 

$$
\frac {1}{2} \cos (2 t) - \frac {\sqrt {3}}{2} \sin (2 t) = \frac {1}{2} - \sqrt {3} t - t ^ {2} + \frac {2 \sqrt {3}}{3} t ^ {3} + \frac {1}{3} t ^ {4} + \mathcal {O} _ {0} (t ^ {4}).
$$

Finalement , 

$$
\begin{array}{r} f _ {0} (t) = \left(\frac {1}{2} - \sqrt {3} t - t ^ {2} + \frac {2 \sqrt {3}}{3} t ^ {3} + \frac {1}{3} t ^ {4}\right) ^ {2} + \mathcal {O} _ {0} (t ^ {4}) \\ = \frac {1}{4} - \sqrt {3} t + 2 t ^ {2} + \frac {8}{\sqrt {3}} t ^ {3} - \frac {8}{3} t ^ {4} + \mathcal {O} _ {0} (t ^ {4}). \end{array}
$$

On en déduit que le développement limité à l'ordre 4 au voisinage de $\frac { \pi } { 6 }$ de la fonction $f : x \in \mathbb { R } \mapsto \cos ^ { 2 } ( 2 x )$ est 

$$
f (x) = \frac {1}{4} - \sqrt {3} \left(x - \frac {\pi}{6}\right) + 2 \left(x - \frac {\pi}{6}\right) ^ {2} + \frac {8}{\sqrt {3}} \left(x - \frac {\pi}{6}\right) ^ {3} - \frac {8}{3} \left(x - \frac {\pi}{6}\right) ^ {4} + \mathcal {O} _ {0} \left(\left(x - \frac {\pi}{6}\right) ^ {4}\right)
$$

2 - Soient $\begin{array} { r } { f : x \mapsto \frac { \ln ( x ) } { ( x ^ { 2 } - 1 ) } } \end{array}$ et $f _ { 0 }$ la fonction définie pour t au voisinage de 0 par $f _ { 0 } ( t ) = f ( 1 + t )$ . On a 

$$
f _ {0} (t) = \frac {\ln (1 + t)}{(1 + t) ^ {2} - 1} = \frac {\ln (1 + t)}{t (t + 2)}.
$$

Compte tenu du fait que nous allons être amené à diviser par $t ,$ considérons le développement limité à l'ordre 3 suivant en 0 

$$
\ln (1 + t) = t - \frac {t ^ {2}}{2} + \frac {t ^ {3}}{3} + \mathcal {O} _ {0} (t ^ {3}).
$$

On a donc 

$$
\frac {\ln (1 + t)}{t} = 1 - \frac {t}{2} + \frac {t ^ {2}}{3} + \mathcal {O} _ {0} (t ^ {2}).
$$

Par ailleurs, pour tout $t \in ] - 2 , + \infty [$ on a 

$$
{\frac {1}{2 + t}} = {\frac {1}{2}} {\frac {1}{1 + \frac {t}{2}}}.
$$

En utilisant le développement limité à l'ordre 2 en 0 

$$
{\frac {1}{1 + u}} = 1 - u + u ^ {2} + \mathcal {O} _ {0} (u ^ {2})
$$

on obtient 

$$
{\frac {1}{2 + t}} = {\frac {1}{2}} - {\frac {t}{4}} + {\frac {t ^ {2}}{8}} + \mathcal {O} _ {0} (t ^ {2}).
$$

Le développement limité à l'ordre 2 de $f _ { 0 }$ en $0$ est donc 

$$
f _ {0} (t) = \left(1 - \frac {1}{2} t + \frac {1}{3} t ^ {3}\right) \times \left(\frac {1}{2} - \frac {1}{4} t + \frac {1}{8} t ^ {2}\right) + \mathcal {O} _ {0} (t ^ {2}) = \frac {1}{2} - \frac {1}{2} t + \frac {5}{1 2} t ^ {2} + \mathcal {O} _ {0} (t ^ {2}).
$$

Finalement, le développement limité à l'ordre 2 de $f$ en 1 est 

$$
f (x) = \frac {1}{2} - \frac {1}{2} (x - 1) + \frac {5}{1 2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}).
$$

## Solution de l'exercice 7

Soit $f : x \mapsto \mathrm { a r g s h } ( x ) - \mathrm { a r g c h } ( x )$ . Pour obtenir le développement limité généralisé à l 'ordre 6 de $f$ au voisinage de $+ \infty$ , nous allons calculer le développement limité à l'ordre 6 dans un voisinage à droite de 0 de la fonction $f _ { 0 } : t \mapsto f ( 1 / t )$ La fonction argument sinus hyperbolique est définie sur � et la fonction argument cosinus hyperbolique est définie sur $[ 1 , + \infty [$ . La fonction f est donc définie sur $[ 1 , + \infty [$ . Par conséquent, la fonction $f _ { 0 }$ est définie sur J O , lJ . D ' après les propositions 14.22 p. 691 et 14. 24 p. 693 , nous avons pour $t \in \left] 0 , 1 \right]$ 

$$
\begin{array}{c} f _ {0} (t) = \operatorname{argsh} (\frac {1}{t}) - \operatorname{argch} (\frac {1}{t}) = \ln \left(\frac {1}{t} + \sqrt {\frac {1}{t ^ {2}} + 1}\right) - \ln \left(\frac {1}{t} + \sqrt {\frac {1}{t ^ {2}} - 1}\right) \\ = \ln \left(\frac {\frac {1}{t} + \sqrt {\frac {1}{t ^ {2}} + 1}}{\frac {1}{t} + \sqrt {\frac {1}{t ^ {2}} - 1}}\right) = \ln \left(\frac {1 + \sqrt {1 + t ^ {2}}}{1 + \sqrt {1 - t ^ {2}}}\right). \end{array}
$$

On a le développement limité suivant à l'ordre 3 en $0$ : 

$$
\sqrt {1 + u} = 1 + \frac {u}{2} - \frac {u ^ {2}}{8} + \frac {u ^ {3}}{1 6} + \mathcal {O} _ {0} (u ^ {3}).
$$

On en déduit que 

$$
\begin{array}{r l} & {\sqrt {1 + t ^ {2}} = 1 + \frac {t ^ {2}}{2} - \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6} + \mathcal {O} _ {0} (t ^ {6})} \\ {\mathrm{et}} & {\sqrt {1 - t ^ {2}} = 1 - \frac {t ^ {2}}{2} - \frac {t ^ {4}}{8} - \frac {t ^ {6}}{1 6} + \mathcal {O} _ {0} (t ^ {6}).} \end{array}
$$

On a donc 

$$
\frac {1 + \sqrt {1 + t ^ {2}}}{1 + \sqrt {1 - t ^ {2}}} = \frac {2 + \frac {t ^ {2}}{2} - \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6} + \mathcal {O} _ {0} (t ^ {6})}{2 - \frac {t ^ {2}}{2} - \frac {t ^ {4}}{8} - \frac {t ^ {6}}{1 6} + \mathcal {O} _ {0} (t ^ {6})}.
$$

La division selon les puissances croissantes à l'ordre 6 de $2 + { \textstyle \frac { 1 } { 2 } } X ^ { 2 } - { \textstyle \frac { 1 } { 8 } } X ^ { 4 } + { \textstyle \frac { 1 } { 1 6 } } X ^ { 6 }$ Par $\textstyle 2 - { \frac { 1 } { 2 } } X ^ { 2 } - { \frac { 1 } { 8 } } X ^ { 4 } - { \frac { 1 } { 1 6 } } X ^ { 6 }$ permet d'établir que 

$$
\frac {1 + \sqrt {1 + t ^ {2}}}{1 + \sqrt {1 - t ^ {2}}} = 1 + \frac {t ^ {2}}{2} + \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6} + \mathcal {O} _ {0} (t ^ {6}).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { t \to 0 } \frac { 1 } { 2 } t ^ { 2 } + \frac { 1 } { 8 } t ^ { 4 } + \frac { 1 } { 1 6 } t ^ { 6 } + \mathcal { O } _ { 0 } ( t ^ { 6 } ) = 0 , } \end{array}$ , en utilisant le développement limité suivant à l'ordre 3 en 0 : 

$$
\ln (1 + u) = u - \frac {u ^ {2}}{2} + \frac {u ^ {3}}{3} + \mathcal {O} _ {0} (u ^ {3}),
$$

on obtient 

$$
\begin{array}{r l} & f _ {0} (t) = \left(\frac {t ^ {2}}{2} + \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6}\right) - \frac {1}{2} \left(\frac {t ^ {2}}{2} + \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6}\right) ^ {2} + \frac {1}{3} \left(\frac {t ^ {2}}{2} + \frac {t ^ {4}}{8} + \frac {t ^ {6}}{1 6}\right) ^ {3} + \mathcal {O} _ {0 +} (t ^ {6}) \\ & \qquad = \frac {t ^ {2}}{2} + \frac {5 t ^ {6}}{4 8} + \mathcal {O} _ {0 +} (t ^ {6}). \end{array}
$$

On notera qu'il a été sufisant de considérer le développement limité à l'ordre 3 de $\ln ( 1 + u )$ , les termes d 'ordre supérieur de ce développement limité fournissent lors de la composition avec $\begin{array} { r } { \frac { t ^ { 2 } } { 2 } + \frac { t ^ { 4 } } { 8 } + \frac { t ^ { 6 } } { 1 6 } } \end{array}$ des monômes de degré supérieur ou égal à 8. Finalement , on en conclut que f admet pour développement limité généralisé à l'ordre 6 au voisinage de +o 

$$
f (x) = \frac {1}{2 x ^ {2}} + \frac {5}{4 8 x ^ {6}} + \mathcal {O} _ {+ \infty} (1 / x ^ {6}).
$$

## Solution de l'exercice 8

La fonction co-tangente hyperbolique n'est pas bornée en 0 ; elle tend vers -o quand x tend vers 0 par valeurs inférieures et tend vers +o quand x tend vers 0 par valeurs supérieures. Pour x au voisinage de 0 on a, voir l 'exercice 2, 

$$
\operatorname{th} (x) = x - \frac {x ^ {3}}{3} + \frac {2 x ^ {5}}{1 5} + \mathcal {O} _ {0} (x ^ {5}) = x \left(1 - \frac {x ^ {2}}{3} + \frac {2 x ^ {4}}{1 5} + \mathcal {O} _ {0} (x ^ {4})\right).
$$

En efectuant la division selon les puissances croissantes de 1 par $\begin{array} { r } { 1 - \frac { X ^ { 2 } } { 3 } + \frac { 2 X ^ { 4 } } { 1 5 } } \end{array}$ à l'ordre 4 on obtient 

$$
\coth (x) = \frac {1}{x} \left(1 + \frac {x ^ {2}}{3} - \frac {x ^ {4}}{4 5} + \mathcal {O} _ {0} (x ^ {4})\right) = \frac {1}{x} + \frac {x}{3} - \frac {x ^ {3}}{4 5} + \mathcal {O} _ {0} (x ^ {3}),
$$

ce qui constitue le développement asymptotique dans l'échelle $\{ 1 / x ^ { k } \mid k \in \mathbb { N } \}$ en 0 à la précision $x ^ { 3 }$ de la fonction co-tangente. 

## Solution de l'exercice 9

Pour obtenir le développement limité d 'ordre 3 en 0 de la fonction argument sinus hyperbolique, déterminons le développement limité d'ordre 2 en 0 de sa dérivée $t \in \mathbb { R } \mapsto ( 1 + t ^ { 2 } ) ^ { - \frac { 1 } { 2 } }$ . Pour $t \in \mathbb { R } ,$ , on a $\begin{array} { r } { ( 1 + t ) ^ { - \frac { 1 } { 2 } } = 1 - \frac { t } { 2 } + \frac { 3 t ^ { 2 } } { 8 } \mathcal { O } _ { 0 } ( t ^ { 2 } ) } \end{array}$ d'où 

$$
(1 + t ^ {2}) ^ {- \frac {1}{2}} = 1 - \frac {t ^ {2}}{2} + \mathcal {O} _ {0} (t ^ {2}).
$$

Comme argsh(O) = 0, la proposition 17.6 indique que 

$$
\operatorname{argsh} (t) = t - \frac {t ^ {3}}{6} + \mathcal {O} _ {0} (t ^ {3}).
$$

On a donc 

$$
g _ {0} (t) = \left(\frac {1}{t} + 2 + t\right) \left(t - \frac {t ^ {3}}{6} + \mathcal {O} _ {0} (t ^ {3})\right).
$$

En développant le produit et en ne retenant que les monômes de degré inférieur à 2, on obtient 

$$
g _ {0} (t) = 1 + 2 t + \frac {5 t ^ {2}}{6} + \mathcal {O} _ {0} (t ^ {2}).
$$

On en déduit que 

$$
f (x) = x g (x) = x g _ {0} (\frac {1}{x}) = x + 2 + \frac {5}{6 x} + \mathcal {O} _ {\pm \infty} (1 / x).
$$

On peut conclure de cette expression que : 

- la droite d'équation y = x + 2 est asymptote à la représentation graphique de f en +o et la représentation graphique de f est située au dessus de l'asymptote car $\begin{array} { r } { f ( x ) - ( x + 2 ) = \frac { 5 } { 6 x } + \mathcal { O } _ { + \infty } ( 1 / x ) } \end{array}$ est positif au voisinage de +o ; 

- la droite d'équation y = x + 2 est asymptote à la représentation graphique de f en -o et la représentation graphique de f est située au dessous de l'asymptote car $\begin{array} { r } { f ( x ) - ( x + 2 ) = \frac { 5 } { 6 x } + \mathcal { O } _ { - \infty } ( 1 / x ) } \end{array}$ est négatif au voisinage de -O. 

On peut illustrer graphiquement la situation avec MAPLE. 

```txt
> f:=x->(x+1)^2*arcsinh(1/x): 
```

```javascript
> taylor(f(x), x=+infinity, 2); 
```

$$
x + 2 + \frac {5}{6 x} + \mathcal {O} \left(\frac {1}{x ^ {2}}\right)
$$

```txt
> fig1:=plot([f(x),x+2],x=-10..10,y=-10..10,discont=true): 
```

```txt
> fig2:=plot([0,t,t=-10..10]): 
```

```javascript
> display[plots]([fig1, fig2], thickness=2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/e810ccc3801f15c32fce48a37db4e3fd5ad9279ca8e8782a3e73781f6916df73.jpg)


Solution de l'exercice 10 

1 - Pour $x \in ] 0 , 1 [ \cup ] 1 , + \infty [$ on a 

$$
f _ {0} (x) = \frac {\ln (x)}{x ^ {2} - 1}.
$$

On considère le changement de variable $t = x - 1$ et la fonction $g _ { 0 }$ définie par $g _ { 0 } ( t ) = f _ { 0 } ( t + 1 )$ . Pour x au voisinage de 1 , la variable $t$ est au voisinage de O. On s'intéresse donc au développement limité au voisinage de 0 de 

$$
g _ {0} (t) = \frac {\ln (t + 1)}{t ^ {2} + 2 t} = \frac {1}{2 t} \ln (t + 1) \frac {1}{1 + \frac {t}{2}}.
$$

On a 

$$
\ln (t + 1) = t - \frac {t ^ {2}}{2} + \frac {t ^ {3}}{3} + \mathcal {O} _ {0} (t ^ {3}) \quad \mathrm{et} \quad \frac {1}{1 + \frac {t}{2}} = 1 - \frac {t}{2} + \frac {t ^ {2}}{4} + \mathcal {O} _ {0} (t ^ {2})
$$

d'où 

$$
\frac {1}{2 t} \ln (t + 1) = \frac {1}{2 t} \Bigl (t - \frac {t ^ {2}}{2} + \frac {t ^ {3}}{3} + \mathcal {O} _ {0} (t ^ {3}) \Bigr) = \frac {1}{2} - \frac {t}{4} + \frac {t ^ {2}}{6} + \mathcal {O} _ {0} (t ^ {2})
$$

et 

$$
g _ {0} (t) = \left(\frac {1}{2} - \frac {t}{4} + \frac {t ^ {2}}{6}\right) \left(1 - \frac {t}{2} + \frac {t ^ {2}}{4}\right) + \mathcal {O} _ {0} (t ^ {2}) = \frac {1}{2} - \frac {t}{2} + \frac {5 t ^ {2}}{1 2} + \mathcal {O} _ {0} (t ^ {2}).
$$

Ainsi $f _ { 0 }$ admet pour développement limité d'ordre 2 au voisinage d e 1 

$$
f _ {0} (x) = \frac {1}{2} - \frac {1}{2} (x - 1) + \frac {5}{1 2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}).
$$

La relation $f _ { n } ( x ) \ = \ x ^ { n } f _ { 0 } ( x )$ pour $x \in \mathbb { R } _ { + } ^ { * }$ va nous permettre d'obtenir le développement limité à l'ordre 2 au voisinage de 1 de $f _ { n }$ à partir de celui calculé pour $f _ { 0 }$ . Il faut pour cela déterminer le développement limité d'ordre 2 en 1 de la fonction $x \mapsto x ^ { n }$ . Une manière d'obtenir ce développement limité est d'avoir recours à la formule de Newton ; on a 

$$
\begin{array}{r l} & x ^ {n} = ((x - 1) + 1) ^ {n} = 1 + \mathcal {C} _ {n} ^ {1} (x - 1) + \mathcal {C} _ {n} ^ {2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}) \\ & \qquad = 1 + n (x - 1) + \frac {n (n - 1)}{2} (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}). \end{array}
$$

On en déduit que le développement limité d'ordre 2 en 1 de $f _ { n }$ est 

$$
\begin{array}{r l} & f _ {n} (x) = \left(\frac {1}{2} - \frac {1}{2} (x - 1) + \frac {5}{1 2} (x - 1) ^ {2}\right) \times \left(1 + n (x - 1) \right. \\ & \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad + \frac {1}{2} n (n - 1) (x - 1) ^ {2}) + \mathcal {O} _ {1} ((x - 1) ^ {2}) \\ & \qquad = \frac {1}{2} + \frac {1}{2} (n - 1) (x - 1) + \left(\frac {5}{1 2} - \frac {1}{2} n + \frac {1}{4} n (n - 1)\right) (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}). \end{array}
$$

2 - Une condition nécessaire et sufisante pour que $f _ { n }$ admette u n développe-22 ment limité à l'ordre 1 au voisinage de 1 est que $f _ { n }$ soit dérivable en ce point Puisque $f _ { n }$ admet un développement limité à l'ordre 2, $f _ { n }$ est continue en 1 et elle est dérivable en 1 . L'expression du développement limité d'ordre 2 en 1 de $f _ { n }$ indique que $\begin{array} { r } { f _ { n } ^ { \prime } ( 1 ) = \frac { 1 } { 2 } ( n - 1 ) } \end{array}$ 

3 - L'équation de la tangente à la représentation graphique ${ \mathcal { C } } _ { n }$ de $f _ { n }$ en 1 est 

$$
y = f _ {n} (1) + f _ {n} ^ {\prime} (1) (x - 1) = \frac {1}{2} + \frac {1}{2} (n - 1) (x - 1).
$$

La position de la courbe $\mathcal { C } _ { n }$ par rapport à la tangente est donnée par le signe de $f ( x ) - ( { \textstyle { \frac { 1 } { 2 } } } + { \textstyle { \frac { 1 } { 2 } } } ( n - 1 ) ( x - 1 ) )$ . D 'après l'expression du développement limité à l'ordre 2 de $f _ { n }$ en 1 , on a 

$$
f (x) - \left(\frac {1}{2} + \frac {1}{2} (n - 1) (x - 1)\right) = \left(\frac {5}{1 2} - \frac {1}{2} n + \frac {1}{4} n (n - 1)\right) (x - 1) ^ {2} + \mathcal {O} _ {1} ((x - 1) ^ {2}).
$$

Pour x assez proche de 1 , le signe de cette quantité est celui de 

$$
S _ {n} = \left(\frac {5}{1 2} - \frac {1}{2} n + \frac {1}{4} n (n - 1)\right) (x - 1) ^ {2}
$$

c'est-à-dire, comme $( x - 1 ) ^ { 2 } \geqslant 0 ,$ celui de 

$$
T _ {n} = \frac {5}{1 2} - \frac {1}{2} n + \frac {1}{4} n (n - 1) = \frac {5}{1 2} - \frac {3}{4} n + \frac {1}{4} n ^ {2}.
$$

Le polynôme $\begin{array} { r } { P = { \frac { 5 } { 1 2 } } - { \frac { 3 } { 4 } } X + { \frac { 1 } { 4 } } X ^ { 2 } } \end{array}$ admet deux racines réelles qui sont 

$$
x _ {1} = \frac {3}{2} + \frac {\sqrt {2 1}}{6} \approx 0. 7 3 6 2 3 7 3 8 4 2, \qquad x _ {2} = \frac {3}{2} - \frac {\sqrt {2 1}}{6} \approx 2. 2 6 3 7 6 2 6 1 6.
$$

La fonction polynomiale P prend des valeurs négatives entre les deux racines car le monôme dominant qui est ${ \scriptstyle { \frac { 1 } { 4 } } } X ^ { 2 }$ est positif. On en déduit que $T _ { 0 } = P ( 0 ) > 0$ , que $T _ { 1 } = P ( 1 ) < 0$ , que $\ { { \dot { T } } _ { 2 } } = P ( 2 ) < 0$ et que pour $n \geqslant 3$ on a $T _ { n } = P ( n ) > 0$ . Les courbes $\scriptstyle { \mathcal { C } } _ { 0 }$ et $\scriptstyle { { \mathcal { C } } _ { n } }$ pour $n \geqslant 3$ sont donc au dessus de leur asymptote en 1 alors que les courbes $\mathcal { C } _ { 1 }$ et $\mathcal { C } _ { 2 }$ sont au dessous de leur asymptote. 

On peut avoir recours à MAPLE pour illustrer la situation 

$$
> f := (n, x) - > \text { piecewise } (x = 1, 1 / 2, x ^ {n} * \log (x) / (x ^ {2} - 1)):
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/681d2661ecb147c3a39d9096796038ea60742dd7f9d333d1c76b3b01722fb479.jpg)


Les droites concourantes au point $( 1 , { \frac { 1 } { 2 } } )$ sur la figure correspondent aux tangentes aux courbes représentations graphiques de $f _ { 0 } , f _ { 1 } , f _ { 2 }$ et $f _ { 3 }$ . 

## Solution de l'exercice 11

La fonction $f : x \mapsto x ^ { 2 }$ arctan $( 1 / ( 1 + x ) )$ est définie sur $\mathbb { R } \setminus \left\{ - 1 \right\}$ , elle est continue et dérivable sur son ensemble de définition $\mathcal { D } _ { f }$ . Pour $\boldsymbol { x } \in \mathcal { D } _ { f }$ on a 

$$
f ^ {\prime} (x) = x \left(2 \arctan \left(\frac {1}{1 + x}\right) - \frac {x}{1 + (1 + x) ^ {2}}\right).
$$

Le signe de $f ^ { \prime }$ dépend du signe de la fonction g définie sur lR \ { - 1 } par 

$$
g (x) = 2 \arctan \left(\frac {1}{1 + x}\right) - \frac {x}{1 + (1 + x) ^ {2}}.
$$

Cette fonction est dérivable sur $x \in \mathbb { R } \setminus \left\{ - 1 \right\}$ et pour tout $x \in \mathbb { R } \setminus \left\{ - 1 \right\}$ , on a 

$$
g ^ {\prime} (x) = - \frac {(2 + x) ^ {2} + 2}{(1 + (1 + x) ^ {2}) ^ {2}}.
$$

On en déduit le tableau de variation suivant pour g 

<table><tr><td><eq>x</eq></td><td><eq>-\infty</eq></td><td><eq>-1</eq></td><td><eq>-1</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>g&#x27;</eq></td><td colspan="2"><eq>-</eq></td><td colspan="2"><eq>-</eq></td></tr><tr><td><eq>g</eq></td><td><eq>0</eq></td><td><eq>\searrow</eq><eq>1-\pi</eq></td><td><eq>1+\pi</eq></td><td><eq>\searrow</eq><eq>0</eq></td></tr></table>


ce qui permet d'obtenir le tableau de variation de la fonction $f ,$


<table><tr><td><eq>x</eq></td><td><eq>-\infty</eq></td><td><eq>-1</eq></td><td><eq>-1</eq></td><td><eq>0</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>f&#x27;(x)</eq></td><td colspan="2">+ <eq>\pi/2-1</eq></td><td><eq>-\pi/2-1</eq></td><td>- <eq>0</eq></td><td>+</td></tr><tr><td><eq>f(x)</eq></td><td colspan="2"><eq>-\pi/2</eq><eq>-\infty</eq></td><td><eq>\pi/2</eq><eq>\searrow</eq></td><td><eq>0</eq></td><td><eq>+\infty</eq></td></tr></table>

Afin d'étudier les branches infinies de $f ,$ calculons le développement limité généralisé de $g ( x ) = f ( x ) / x$ au voisinage de +o. On considère au voisinage de 0 la fonction $g _ { 0 }$ définie par 

$$
g _ {0} (t) = \frac {f (1 / t)}{1 / t} = \frac {1}{t} \arctan \left(\frac {1}{1 + 1 / t}\right) = \frac {1}{t} \arctan \left(\frac {t}{1 + t}\right).
$$

On a $\frac { t } { 1 + t } = 1 - \frac { 1 } { 1 + t } = t - t ^ { 2 } + t ^ { 3 } + \mathcal { O } _ { 0 } ( t ^ { 3 } )$ et arctan $( u ) = u - \frac { u ^ { 3 } } { 3 } + \mathcal { O } _ { 0 } ( u ^ { 3 } )$ On en déduit que 

$$
g _ {0} (t) = \frac {1}{t} \left(\left(t - t ^ {2} + t ^ {3}\right) - \frac {1}{3} \left(t - t ^ {2} + t ^ {3}\right) ^ {3} + \mathcal {O} _ {0} (t ^ {3})\right) = 1 - t + \frac {2 t ^ {2}}{3} + \mathcal {O} _ {0} (t ^ {2})
$$

puis que $\begin{array} { r } { g ( x ) = 1 - \frac { 1 } { x } + \frac { 2 } { 3 x ^ { 2 } } + \mathcal { O } _ { + \infty } ( 1 / x ^ { 2 } ) } \end{array}$ . On a donc 

$$
f (x) = x - 1 + \frac {2}{3 x} + \mathcal {O} _ {+ \infty} (1 / x).
$$

La droite $y = x - 1$ est asymptote à la représentation graphique de $f \ { \mathrm { e n } } \ { + } { \infty }$ et la courbe est au-dessus de l'asymptote au voisinage de +o. Le même calcul indique que $\begin{array} { r } { f ( x ) = x - 1 + \frac { 2 } { 3 x } + \mathcal { O } _ { - \infty } ( 1 / x ) } \end{array}$ . La droite $y = x - 1$ est donc asymptote à la représentation graphique de f en -o et la courbe est audessous de l'asymptote au voisinage de -o. 

La représentation graphique de f donnée ci-dessous. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/525b84f1ea5eb5377695b11bf5d2f3772f9df756400a27194c6f2f98be51bd80.jpg)


## Solution de l'exercice 12

1- Le réel $\begin{array} { r } { f ( x ) = \left( \cos ( x ) \right) ^ { \frac { 1 } { x } } = \exp \left( \frac { 1 } { x } \ \ln ( \cos ( x ) ) \right) } \end{array}$ est défini pour $x \neq 0$ tel que cos $( x ) > 0 ,$ c'est-à-dire pour x appartenant à l'ensemble 

$$
\mathcal {D} _ {f} = \big ] - \frac {\pi}{2}, 0 \big [ \cup \big ] 0, \frac {\pi}{2} \big [ \cup \Big (\bigcup_ {k \in \mathbb {Z} ^ {*}} \big ] - \frac {\pi}{2} + 2 k \pi , \frac {\pi}{2} + 2 k \pi \big [ \Big).
$$

La fonction cosinus est dérivable sur $\mathcal { D } _ { f } \ \dot { \mathrm { ~ a ~ } }$ valeurs dans J O , 1] et la fonction logarithme est dérivable sur ] O , 1] à valeurs dans $\mathbb { R } ^ { - }$ . La fonction $x \mapsto \ln ( \cos ( x ) )$ est donc dérivable sur $\mathcal { D } _ { f }$ . De plus , la fonction $x \mapsto { \frac { 1 } { x } }$ est dérivable sur $\mathcal { D } _ { f }$ donc la fonction $\textstyle x \mapsto { \frac { 1 } { x } }$ ln(cos(x) ) est dérivable sur $\mathcal { D } _ { f }$ en tant que produit de deux fonctions dérivables sur $\mathcal { D } _ { f }$ . Enfin, comme la fonction exponentielle est dérivable sur JR, on peut en conclure que la fonction f est dérivable sur $\mathcal { D } _ { f }$ Pour tout $\boldsymbol { x } \in \mathcal { D } _ { f }$ , on a 

$$
f ^ {\prime} (x) = \left(\frac {1}{x} \ln (\cos (x))\right) ^ {\prime} \exp \left(\frac {1}{x} \ln (\cos (x))\right) = - \left(\frac {1}{x ^ {2}} \ln (\cos (x)) + \frac {1}{x} \tan (x)\right) f (x).
$$

2 - Le développement limité de f s'obtient en composant les développements limités de la manière suivante : 

$$
\cos (x) = 1 - \frac {x ^ {2}}{2} + \mathcal {O} _ {0} (x ^ {3}) \quad \mathrm{et} \quad \ln (1 + u) = u - \frac {u ^ {2}}{2} + \mathcal {O} _ {0} (u ^ {2})
$$

d'où 

$$
\ln (\cos (x)) = - \frac {x ^ {2}}{2} + \mathcal {O} _ {0} (x ^ {3}) \quad \mathrm{et} \quad \frac {1}{x} \ln (\cos (x)) = - \frac {x}{2} + \mathcal {O} _ {0} (x ^ {2}).
$$

Or 

$$
\mathrm{e} ^ {u} = 1 + u + \frac {u ^ {2}}{2} + \mathcal {O} _ {0} (u ^ {2}) \quad \mathrm{donc} \quad f (x) = 1 - \frac {x}{2} + \frac {x ^ {2}}{8} + \mathcal {O} _ {0} (x ^ {2}).
$$

3 - Le développement limité obtenu à la question précédente indique que $\begin{array} { r l r } { \operatorname* { l i m } _ { x \to 0 } f ( x ) } & { { } = } & { 1 } \end{array}$ . D'autre part comme $\begin{array} { r c l } { \operatorname* { l i m } _ { u \to 0 ^ { + } } \ln ( u ) } & { = } & { - \infty , } \end{array}$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { x \to \frac { \pi } { 2 } - \frac { 1 } { x } } \ln ( \cos ( x ) ) = - \infty } \end{array}$ et par conséquent $\begin{array} { r } { \operatorname* { l i m } _ { x \to \frac { \pi } { 2 } - } f ( x ) = 0 . } \end{array}$ . Ainsi, l'application 

$$
\widetilde {f}: x \in ] - \frac {\pi}{2}, \frac {\pi}{2} ] \longmapsto \left\{ \begin{array}{l l} f (x) & \text {si} x \in ] - \frac {\pi}{2}, 0 [ \cup ] 0, \frac {\pi}{2} [ \\ 0 & \text {si} x = \frac {\pi}{2} \\ 1 & \text {si} x = 0 \end{array} \right.
$$

· Q est contmue. n pourra remarquer que $\begin{array} { r } { \operatorname* { l i m } _ { x \to - \frac { \pi } { 2 } + } \frac { \ln \left( \cos ( x ) \right) } { x } = + \infty } \end{array}$ <sup>..</sup>  ce qm implique que $\begin{array} { r } { \operatorname* { l i m } _ { x  - \frac { \pi } { 2 } + } f ( x ) = + \infty } \end{array}$ . L'application $f \ \mathrm { n } ^ { \prime } \mathrm { e s t }$ donc pas prolongeable par continuité à droite en $- \frac { \pi } { 2 }$ 

4 - Nous avons établi à la première question que $f$ est dérivable sur $\mathcal { D } _ { f }$ . Par ailleurs, nous avons déterminé le développement limité d 'ordre 2 en 0 de f à la question 2. Puisque $f$ admet un développement limité d'ordre 2 en $0 ,$ elle admet aussi un développement limité d 'ordre 1 en O. D'après la proposition 1 7. 3 , cela implique que $f$ (ou plus exactement $\widetilde { f }$ son prolongement par continuité en 0) est dérivable en O. L'expression du développement limité d 'ordre 2 en 0 de $f$ indique que $\begin{array} { r } { f ^ { \prime } ( 0 ) = - \frac { 1 } { 2 } } \end{array}$ . L'application $f$ est donc dérivable sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et 

$$
\widetilde {f} ^ {\prime}: x \in ] - \frac {\pi}{2}, \frac {\pi}{2} [ \longmapsto \left\{ \begin{array}{l l} - \left(\frac {1}{x ^ {2}} \ln (\cos (x)) + \frac {\tan (x)}{x}\right) f (x) & \mathrm{si} \quad x \neq 0 \\ - \frac {1}{2} & \mathrm{si} \quad x = 0 \end{array} \right..
$$

Montrer que $\widetilde { f }$ est de classe $\mathcal { C } ^ { 1 }$ sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ revient à montrer que $\widetilde { f ^ { \prime } }$ est continue sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ .$ Notons $\begin{array} { r } { \mathcal { D } \ = \ \mathcal { ] } \ - \ \frac { \pi } { 2 } , 0 [ \cup ] 0 , \frac { \pi } { 2 } [ } \end{array}$ La fonction cosinus est continue sur V à valeurs dans J O , l [ et la fonction logarithme est continue sur J O , 1 [ à valeurs dans JR:_. La fonction $x \mapsto \ln ( \cos ( x ) )$ est donc continue sur V. De plus, la fonction $\textstyle x \mapsto { \frac { 1 } { x ^ { 2 } } }$ est continue sur V donc la fonction $\textstyle x \mapsto { \frac { 1 } { x ^ { 2 } } }$ ln(cos(x)) est continue sur $\mathcal { D }$ en tant que produit de deux fonctions continues sur V. Par ailleurs, la fonction tangente est continue sur $\mathcal { D }$ et la fonction $x \mapsto x$ est continue sur $\mathcal { D }$ et ne s'annule pas sur cet ensemble. On en déduit que la fonction $x \mapsto \tan ( x ) / x$ est continue sur $\mathcal { D }$ . Finalement comme $f$ est elle même continue sur $\mathcal { D } ,$ on en conclut que $\widetilde { f ^ { \prime } }$ est continue sur $\mathcal { D }$ . Intéressons nous à présent à la continuité de $\widetilde { f ^ { \prime } }$ en O. On a d'une part , voir la question 2 , 

$$
\ln (\cos (x)) = - \frac {x ^ {2}}{2} + \mathcal {O} _ {0} (x ^ {2}) \quad \mathrm {d^ {\prime} o\dot {u}} \quad \lim _ {x \to 0} \frac {\ln (\cos (x))}{x ^ {2}} = - \frac {1}{2}
$$

et d'autre part , 

$$
\lim _ {x \to 0} f (x) = 1 \quad \text { et } \quad \lim _ {x \to 0} \frac {\tan (x)}{x} = 1.
$$

On en déduit que 

$$
\lim _ {x \to 0} \widetilde {f} ^ {\prime} (x) = \lim _ {x \to 0} - \Bigl (\frac {1}{x ^ {2}} \ln (\cos (x)) + \frac {\tan (x)}{x} \Bigr) f (x) = - \frac {1}{2} = \widetilde {f} ^ {\prime} (0).
$$

On en conclut que $\widetilde { f }$ est de classe $\mathcal { C } ^ { 1 }$ sur] $] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [ .$ 

## Solution de l'exercice 13

1 - La fonction sinus hyperbolique est continue sur lR et dérivable sur JR. D 'après (23) 1 th, ' d fi  e eoreme es accrmssements ms 

$$
\forall x \in \mathbb {R} _ {+} ^ {*} \quad \exists c \in ] 0, x [ \quad \operatorname{sh} (x) = x \operatorname{ch} (c).
$$

Comme la fonction cosinus hyperbolique est minorée strictement par 1 sur $\mathbb { R } ^ { \ast }$ on en conclut que pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a sh $( x ) > x$ 

$2 \textrm { - } \mathrm { O n }$ dispose des développements limités suivants 

$$
\operatorname{sh} (x) = x + \frac {x ^ {3}}{3 !} + \mathcal {O} _ {0} (x ^ {4}) \quad \mathrm{et} \quad \operatorname{ch} (x) = 1 + \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \mathcal {O} _ {0} (x ^ {5})
$$

qui indiquent que 

$$
\frac {x \operatorname{sh} (x)}{\operatorname{ch} (x) - 1} = \frac {x ^ {2} + \frac {1}{6} x ^ {4} + \mathcal {O} (x ^ {5})}{\frac {1}{2} x ^ {2} + \frac {1}{2 4} x ^ {4} + \mathcal {O} (x ^ {5})} = \frac {1 + \frac {1}{6} x ^ {2} + \mathcal {O} (x ^ {3})}{\frac {1}{2} + \frac {1}{2 4} x ^ {2} + \mathcal {O} (x ^ {3})}.
$$

En efectuant la division selon les puissances croissantes à l 'ordre 3 de $1 + \textstyle { \frac { 1 } { 6 } } X ^ { 2 }$ par ${ \textstyle { \frac { 1 } { 2 } } } + { \frac { 1 } { 2 4 } } X ^ { 2 }$ on obtient le développement limité d'ordre 3 en 0 suivant pour $f$ 

$$
f (x) = 1 - \frac {x ^ {2}}{6} + \mathcal {O} (x ^ {3}).
$$

Les fonctions sinus hyperbolique et cosinus hyperbolique sont définies sur <sub>JR</sub> et ch $( x ) = 1$ si et seulement si $x = 0$ . On en déduit que $f$ est définie sur $\mathbb { R } ^ { \ast }$ . Par ailleurs, Les fonctions sinus hyperbolique et cosinus hyperbolique sont indéfiniment dérivables sur lR et la fonction $x \mapsto \operatorname { c h } ( x ) - 1$ ne $\mathbf { s } ^ { \prime }$ annule qu'en $0 ,$ donc $f$ est indéfiniment dérivable sur $\mathbb { R } ^ { * }$ . En particulier $f$ est continue et dérivable sur $\mathbb { R } ^ { \ast }$ . Comme $f$ admet un développement limité d'ordre 3 en $0 ,$ elle admet aussi un développement limité d'ordre 1 en 0 et d'après la proposition 17.3, d'une part que $f$ est prolongeable par continuité en 0 en posant $f ( 0 ) = 1$ et d'autre part que ce prolongement est dérivable en $0$ avec $f ^ { \prime } ( 0 ) = 0$ 

3 - On pourra noter que $f$ est paire car la fonction sinus hyperbolique est impaire et la fonction cosinus hyperbolique est paire. On peut donc se contenter d 'étudier $f$ sur $\mathbb { R } ^ { + }$ . Pour $x \in \mathbb { R } ^ { * }$ , on a 

$$
f ^ {\prime} (x) = - \frac {\operatorname{sh} (x) - x}{\operatorname{ch} (x) - 1}.
$$

La fonction $f ^ { \prime }$ est strictement négative sur $\mathbb { R } _ { + } ^ { * }$ car d'une part, d'après la question 1 , on a $\mathbf { s h } ( x ) < x$ pour tout $x \in \mathbb { R } _ { + } ^ { * }$ et d'autre part la fonction cosinus hyperbolique est minorée strictement par 1 sur $\mathbb { R } ^ { \ast }$ . Par ailleurs, on $\mathbf { a } ^ { ( 2 4 ) }$ 

$$
\operatorname{sh} (x) \underset {+ \infty} {\sim} \frac {1}{2} \mathrm{e} ^ {x} \quad \text { et } \quad \operatorname{ch} (x) \underset {+ \infty} {\sim} \frac {1}{2} \mathrm{e} ^ {x}
$$

d'où on déduit que 

$$
x \frac {\operatorname{sh} (x)}{\operatorname{ch} (x) - 1} \underset {+ \infty} {\sim} x \quad \text {et que} \quad \frac {\operatorname{sh} (x) - x}{\operatorname{ch} (x) - 1} \underset {+ \infty} {\sim} 1.
$$

Cela permet d'afirmer que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = - \infty } \end{array}$ et que $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ^ { \prime } ( x ) = - 1 } \end{array}$ 

On a donc le tableau de variation suivant pour l'application f sur $\mathbb { R } ^ { + }$ : 

<table><tr><td>x</td><td>0</td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>0</td><td>- -1</td></tr><tr><td>f(x)</td><td>1</td><td>-∞</td></tr></table>

4 - Pour montrer que la droite d'équation $y \ = \ - x + 3$ est asymptote à la représentation graphique de $f$ en +o, montrons que $h ( x ) = f ( x ) - ( - x + 3 )$ admet pour limite 0 en +o. On a 

$$
h (x) = f (x) - (- x + 3) = x \left(1 - \frac {\operatorname{sh} (x)}{\operatorname{ch} (x) - 1}\right) = \frac {x \mathrm{e} ^ {- x} \left(2 \mathrm{e} ^ {- x} - 1\right)}{1 + \mathrm{e} ^ {- x} \left(\mathrm{e} ^ {- x} - 1\right)}.
$$

Or $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \mathrm { e } ^ { - x } = 0 } \end{array}$ e t $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } x \mathrm { e } ^ { - x } = 0 } \end{array}$ donc $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } h ( x ) = 0 } \end{array}$ 

Pour préciser la position de la représentation graphique de f par rapport à son asymptote en $+ \infty ,$ , étudions au voisinage de +o le signe de 

$$
h (x) = \frac {x \mathrm{e} ^ {- x} (2 \mathrm{e} ^ {- x} - 1)}{1 + \mathrm{e} ^ {- x} (\mathrm{e} ^ {- x} - 1)}.
$$

Au voisinage de $+ \infty ,$ , le numérateur est négatif, le dénominateur est positif, donc h est négatif. On en déduit que la représentation graphique de $f$ est au voisinage de +o sous l'asymptote. 

5 - On a 

$$
\begin{array}{c} f (2) f (3) = \left(3 - \frac {2 \operatorname{sh} (2)}{\operatorname{ch} (2) - 1}\right) \times \left(3 - \frac {3 \operatorname{sh} (3)}{\operatorname{ch} (3) - 1}\right) \\ = \frac {3 \bigl (3 \operatorname{ch} (2) - 3 - 2 \operatorname{sh} (2) \bigr) \times (\operatorname{ch} (3) - \operatorname{sh} (3) - 1)}{(\operatorname{ch} (2) - 1) \times (\operatorname{ch} (3) - 1)}. \end{array}
$$

Puisque la fonction cosinus hyperbolique est minorée par 1 , le dénominateur est toujours positif. Par ailleurs, on a $\mathrm { d } '$ une part 

$$
\operatorname{ch} (3) - \operatorname{sh} (3) - 1 = \mathrm{e} ^ {- 3} - 1 = \mathrm{e} ^ {- 3} - \mathrm{e} ^ {0} <   0
$$

car la fonction exponentielle est strictement croissante et $- 3 < 0 ,$ , et d'autre part 

$$
3 \operatorname{ch} (2) - 3 - 2 \operatorname{sh} (2) = \frac {1}{2} \left(\mathrm{e} ^ {2} + 5 \mathrm{e} ^ {- 2} - 6\right) > 0
$$

car $\textstyle \mathrm { \mathsf { e } } > { \frac { \mathsf { 5 } } { 2 } }$ d'où $\begin{array} { r } { \mathrm { e } ^ { 2 } > \frac { 2 5 } { 4 } > \frac { 2 4 } { 4 } = 6 } \end{array}$ . On a donc bien $f ( 2 ) f ( 3 ) < 0$ 

L'application f est continue sur $\mathbb { R } ^ { + }$ e t strictement monotone sur $\mathbb { R } ^ { + }$ . Son image est $f ( \mathbb { R } ^ { + } ) = \big | - \infty , 1 \big [$ . D 'après la proposition 14. 1 , page 657, f est bijective de $\mathbb { R } ^ { + }$ dans ] - o, 1 [. On en conclut que 0 admet un unique antécédent par $f ,$ autrement dit , qu'il existe un unique réel $c \in \mathbb { R } ^ { + }$ tel que $f ( c ) = 0$ . Par ailleurs puisque $f ( 2 ) f ( 3 ) < 0$ , le théorème des valeurs intermédiaires permet d'afirmer que $c \in ] 2 , 3 [$ 

6 - La représentation graphique de f est donnée ci-dessous. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/cf48a57c54110010f647bbd5c93c96b4c294112e12c3bbad7484b19f66bad634.jpg)


SIXIÈME PARTIE 

