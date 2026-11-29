# ENSEMBLES NUMÉRIQUES FONDAMENTAUX

# Le corps des réels

## 3.1 Généralités

On suppose connues les propriétés de l'ensemble N des entiers naturels et de l'ensemble $\mathbb { Z }$ des entiers relatifs . On désigne par + et x l'addition et la multiplication entre entiers . 

## 3. 1 . 1 L e corps des rationels

La relation $\mathcal { R } _ { \mathbb { Q } }$ définie sur l'ensemble $\mathbb { Z } \times \mathbb { Z } ^ { * }$ par 

$$
\begin{array}{r l} \forall (m, n) \in \mathbb {Z} \times \mathbb {Z} ^ {*} & \forall (m ^ {\prime}, n ^ {\prime}) \in \mathbb {Z} \times \mathbb {Z} ^ {*} \\ & \big ((m, n) \mathcal {R} _ {\mathbb {Q}} (m ^ {\prime}, n ^ {\prime}) \Longleftrightarrow m \times n ^ {\prime} = n \times m ^ {\prime} \big) \end{array}
$$

est une relation d'équivalence<sup><</sup>' l . L'ensemble quotient de $\mathbb { Z } \times \mathbb { Z } ^ { * }$ par $\scriptstyle { \mathcal { R } } _ { \mathbb { Q } }$ est noté <Ql et est appelé ensemble des nombres rationnels. Remarquons que l'on peut identifier Z à un sous-ensemble de <Ql via l'injection $m \in \mathbb { Z } \mapsto ( m , 1 ) \in \mathbb { Q } .$ On note $\textstyle { \frac { m } { n } }$ ou $m / n$ la classe d'équivalence d'un élément $( m , n )$ de <Ql et plus simplement m la classe d'équivalence de $( m , 1 )$ . Si $m / n \in \mathbb { Q }$ , les éléments de la classe d'équivalence de $m / n$ pour la relation $\mathcal { R } _ { \mathbb { Q } } \mathrm { ~ ( c ' e s t - a - d i r e ~ }$ les éléments $( a , b )$ de $\mathbb { Z } \times \mathbb { Z } ^ { * }$ tels que $a / b = m / n )$ sont appelés les fractions qui représentent $m / n$ L'entier relatif a est appelé le numérateur et b le dénominateur de la fraction. On désigne aussi la fraction $a / b$ comme le quotient de a par b. Il résulte de la définition de la relation d'équivalence $\mathcal { R } _ { \mathbb { Q } }$ que 

$$
\forall d \in \mathbb {Z} \quad \frac {d \times a}{d \times b} = \frac {a}{b}.
$$

Il est de coutume de prendre pour représentant d'une classe d'équivalence la fraction $( \varepsilon m ) / n$ où $\varepsilon \in \{ - 1 , 1 \}$ et m et n sont deux entiers naturels premiers entre eux $( \mathrm { c } ^ { \mathrm { { \prime } } } \mathrm { e s t - \mathrm { a - d i r e } }$ sans diviseur commun autre que 1 ) 

On munit l'ensemble $\mathbb { Q }$ des 2 lois notées $+ _ { \mathfrak { Q } }$ et $\times _ { \mathbb { Q } }$ définies par 

$$
\frac {m}{n} + _ {\mathbb {Q}} \frac {m ^ {\prime}}{n ^ {\prime}} = \frac {m \times n ^ {\prime} + m ^ {\prime} \times n}{n \times n ^ {\prime}} \text {pour tout} \frac {m}{n} \in \mathbb {Q} \text {et} \frac {m ^ {\prime}}{n ^ {\prime}} \in \mathbb {Q};
$$

$$
\frac {m}{n} \times_ {\mathbb {Q}} \frac {m ^ {\prime}}{n ^ {\prime}} = \frac {m \times m ^ {\prime}}{n \times n ^ {\prime}} \quad \text { pour   tout } \frac {m}{n} \in \mathbb {Q} \text { et } \frac {m ^ {\prime}}{n ^ {\prime}} \in \mathbb {Q}.
$$

On vérifie que Q muni des lois $+ _ { \mathbb { Q } }$ et $\times _ { \mathfrak { Q } }$ ·r<2<sup>)</sup> ' , d est un corps commutat1 , c est-a- Ire que l'on a les propriétés suivantes. 

- La loi $+ _ { \mathfrak { Q } }$ est associative : $\forall ( x , y , z ) \in \mathbb { Q } ^ { 3 } \quad ( x + _ { \mathfrak { g } } y ) + _ { \mathfrak { g } } z = x + _ { \mathfrak { g } } ( y + _ { \mathfrak { g } } z ) .$ 

- La loi $+ _ { \mathbb { Q } }$ est commutative : $\forall ( x , y ) \in \mathbb { Q } ^ { 2 } \quad x + _ { \mathbb { Q } } y = y + _ { \mathbb { Q } } x .$ 

- La loi $+ _ { \mathbb { Q } }$ possède pour élément neutre $\mathrm { l ^ { \prime } \hat { e } l \hat { e } m e n t ^ { ( 3 ) } } ( 0 , 1 )$ noté $\dot { 0 _ { \mathbb { Q } } }$ . C e t élé- ment vérifie : $\forall x \in \mathbb { Q } \quad x + _ { \circ } 0 _ { \mathbb { Q } } = x$ 

- Tout élément $x = ( m , n )$ de Q possède un symétrique dans Q pour la loi $+ _ { \mathbb { Q } }$ Il s'agit de l'élément $^ { ( 3 ) } ( - m , n )$ , noté -x, qui vérifie : $x + _ { \circ } - x = 0 _ { \mathbb { Q } } .$ 

Ces premières propriétés indiquent que $( \mathbb { Q } , + \mathbb { \ Q } )$ est un groupe commutatif 

- La loi $\times _ { \mathbb { Q } }$ est associative : $\forall ( x , y , z ) \in \mathbb { Q } ^ { 3 } \quad ( x \times _ { \mathfrak { g } } y ) \times _ { \mathfrak { g } } z = x \times _ { \mathfrak { g } } ( y \times _ { \mathfrak { g } } z ) .$ 

- L a loi $\times _ { \mathbb { Q } }$ est commutative : $\forall ( x , y ) \in \mathbb { Q } ^ { 2 } \quad x \times _ { \mathbb { Q } } y = y \times _ { \mathbb { Q } } x .$ 

- La loi $\times _ { \mathfrak { Q } }$ possède pour élément neutre l'élément $^ { ( 3 ) } ( 1 , 1 )$ noté lQ. Cet élé- ment vérifie : $\forall x \in \mathbb { Q } \quad x \times _ { \circ } 1 _ { \mathbb { Q } } = x .$ 

- Tout élément $\boldsymbol { x } = ( m , n )$ de Q diférent de $0 _ { \mathbb { Q } }$ possède un symétrique dans Q pour la loi $\times _ { \mathfrak { Q } }$ . Il s'agit de $\boldsymbol { \mathrm { l } ^ { \prime } } \boldsymbol { \hat { \mathrm { e l } } } \boldsymbol { \mathrm { e m e n t } } ^ { ( 3 ) } \left( \boldsymbol { n } , \boldsymbol { m } \right)$ qui est noté $x ^ { - 1 }$ et qui vérifie : $x \times _ { \circ } x ^ { - 1 } = 1 _ { \mathbb { Q } }$ 

- la loi $\times _ { \mathbb { Q } }$ est distributive sur $+ _ { \mathbb { Q } }$ 

$$
\forall (x, y, z) \in \mathbb {Q} ^ {3} \quad (x + _ {\mathbb {Q}} y) \times_ {\mathbb {Q}} z = (x \times_ {\mathbb {Q}} z) + _ {\mathbb {Q}} (y \times_ {\mathbb {Q}} z).
$$

On note $\mathbb { Q } _ { + }$ l'ensemble $\left\{ \frac { m } { n } \in \mathbb { Q } \mid m \in \mathbb { N } , n \in \mathbb { N } ^ { * } \right\} \mathrm { { e t } } \mathbb { Q } _ { + } ^ { * } = \mathbb { Q } _ { + } \setminus \{ 0 _ { \mathbb { Q } } \} .$ 

## 3.1.2 Relation d'ordre sur un ensemble

Soit un ensemble non vide Une relatio ${ \bf \Phi } _ { \ell } ^ { ( 4 ) } \mathcal { R }$ de <sub>E</sub> dans <sub>E</sub> est appelée une relation d 'ordre sur <sub>E</sub> si elle est : 

- réflexive : $\forall x \in E$ x'Rx ; 

- anti-symétrique: $\forall ( x , y ) \in E ^ { 2 } \quad ( x \mathcal { R } y \textit { \textbf { e t } } y \mathcal { R } x ) \Longrightarrow x = y ;$ 

- transitive: $\begin{array} { r } { \forall ( x , y , z ) \in E ^ { 3 } \quad ( x \mathcal { R } y \textit { \textbf { e t } } y \mathcal { R } z ) \Longrightarrow x \mathcal { R } z } \end{array}$ 

## Exemples

1. On vérifie que sur Q la relation $\leqslant$ ( définie par 

$$
\forall (x, y) \in \mathbb {Q} \quad (x \leqslant y \Longleftrightarrow y - x \in \mathbb {Q} _ {+})
$$

est une relation d'ordre. On écrit également $y \geqslant x$ au lieu de $x \leqslant y .$ 

2. Sur Q la relation < définie par 

$$
\forall (x, y) \in \mathbb {Q} \quad (x <   y \Longleftrightarrow y - x \in \mathbb {Q} _ {+} ^ {*})
$$

n'est pas une relation d 'ordre (elle n 'est ni réflexive, ni anti-symétrique) . On écrit également $y > x$ au lieu de $x < y$ 

3. <sup>É</sup>tant donné un ensemble A, la relation d'inclusion c est une relation d'ordre sur ${ \mathcal { P } } ( A )$ 

DÉFINITION 3.2 Soit <sub>R</sub> une relation d 'ordre sur un ensemble <sub>E.</sub> Cette $r e \mathrm { - }$ lation d 'ordre est qualifiée de relation d 'ordre total sur <sub>E</sub> si 

$$
\forall (x, y) \in E ^ {2} \quad \left( \begin{array}{c c c} x \mathcal {R} y & o u & y \mathcal {R} x \end{array} \right).
$$

On vérifie aisément en revenant à la définition que la relation d'ordre $\leqslant$ sur Q est une relation d'ordre totale. Plus précisément , on a la proposition suivante. 

PROPOSITION 3.1 La relation d 'ordre $\leqslant s u r \mathbb { Q }$ a les propriétés suivantes : )< il s 'agit d 'une relation d 'ordre total : 

$$
\forall (x, y) \in \mathbb {Q} ^ {2} \quad (x \leqslant y) \quad o u \quad (y \leqslant x);
$$

)< elle est compatible avec les lois $+ _ { \mathbb { Q } }$ et $\times _ { \mathbb { Q } }$ : 

$$
\begin{array}{r l} \forall (x, y, z) \in \mathbb {Q} ^ {3} & \left(x \leqslant y \implies x + _ {\mathbb {Q}} z \leqslant y + _ {\mathbb {Q}} z\right) \\ e t & \Big ((x \leqslant y e t 0 \leqslant z) \implies x \times_ {\mathbb {Q}} z \leqslant y \times_ {\mathbb {Q}} z \Big). \end{array}
$$

On dit que le corps $( Q , + _ { \mathbb { Q } } , \times _ { \mathbb { Q } } )$ muni de la relation d 'ordre $\leqslant$ est un corps totalement ordonné. 

## 3.1.3 Bornes supérieure et inférieure

DÉFINITION 3.3 Soient <sub>E</sub> un ensemble muni d 'une relation d 'ordre total notée $\leqslant$ et A un sous- ensemble non vide de On dit qu 'un élément S de est un majorant de A si 

$$
\forall x \in A \quad x \leqslant S.
$$

Si l 'ensemble des majorants est non vide, on dit que l 'ensemble A est majoré. 

Si un élément J.;f de A est un majorant de $A ,$ alors il est unique et est appelé élément maximal de A. On note $M = \operatorname* { m a x } _ { E } A$ 

DÉFINITION <sub>3.4</sub> Soient <sub>E</sub> un ensemble muni d 'une relation d 'ordre total notée $\leqslant$ et A un sous- ensemble non vide de <sub>E.</sub> On dit qu 'un élément s de <sub>E</sub> est un minorant de A si 

$$
\forall x \in A \quad s \leqslant x.
$$

Si l 'ensemble des minorants est non vide, on dit que l 'ensemble A est minoré. 

Si un élément m de A est un minorant de A, alors il est unique et est appelé élément minimal de A. On note $m = \operatorname* { m i n } _ { E } A$ 

Un ensemble A qui est à la fois minoré et majoré est dit borné. 

DÉFINITION 3.5 Soient E un ensemble muni d'une relation d'ordre total notée ≤ et A un sous-ensemble non vide de E.

✗ Si A est majoré, on appelle supremum ou borne supérieure de A le plus petit élément, s'il existe, de l'ensemble des majorants. On le note sup $_{E}$ A.

✗ Si A est minoré, on appelle infimum ou borne inférieure de A le plus grand élément, s'il existe, de l'ensemble des minorants. On le note inf $_{E}$ A. 

## Exemples

1. Soient $E = \mathbb { Q }$ et $A = \left\{ x \in \mathbb { Q } \mid 0 \leqslant x \right.$ et $x \leqslant 2 \}$ 

L'ensemble des majorants $\left\{ x \in \mathbb { Q } \mid x \geqslant 2 \right\}$ possède pour plus petit élément 2 ; cet élément appartient à A. La borne supérieure de A est donc son élément maximal. 

2 . Soient $E = \mathbb { Q }$ et $A = \left\{ x \in \mathbb { Q } \mid 0 \leqslant x { \mathrm { ~ e t ~ } } x < 2 \right\}$ 

L'ensemble des majorants $\left\{ x \in \mathbb { Q } \mid x \geqslant 2 \right\}$ possède pour plus petit élément 2 ; cet élément n'appartient pas à A. L'ensemble A possède donc une borne supé- rieure mais pas d'élément maximal. 

Remarque On prendra garde que l'élément maximal (resp. l'élément minimal) ou la borne supérieure (resp. la borne inférieure) d'un ensemble A dépend de l 'ensemble dont A est un sous-ensemble . Ainsi si $A = \left\{ x \in E \mid 3 x < 5 \right\}$ on a 

$$
\sup _ {\mathbb {Q}} A = \frac {5}{3} \qquad \mathrm{et} \qquad \sup _ {\mathbb {Z}} A = 1.
$$

Dans $\mathbb { Q } ,$ la borne supérieure de A qui vaut $5 / 3$ n'est pas élément maximal de A. Dans Z, la borne supérieure de A qui vaut 1 est également l'élément maximal de A. Par ailleurs, un ensemble majoré n'admet pas nécessairement de borne supérieure. L'ensemble $A = \left\{ x \in \mathbb { Q } \mid x > 0 \right.$ et $\hat { x } ^ { 2 } < 2 \big \}$ est majoré 3 est un majorant) mais ne possède pas de borne supérieure dans $\mathbb { Q }$ (nous l 'établirons à la section suivante) . 

## 3.1.4 Les insufisances du corps des rationnels

## Une première insufsance

Il est aisé de vérifier que si r désigne un nombre rationnel , il n'existe pas nécessairement de nombre rationnel x tel que ${ \boldsymbol { x } } \times _ { \mathbb { Q } } { \boldsymbol { x } } = { \boldsymbol { r } } .$ . Autrement dit l'équation $x ^ { 2 } = r$ n'a pas forcément de solution dans $\mathbb { Q } . \ \mathbb { C } ^ { \dagger }$ est le cas par exemple de l'équation $x ^ { 2 } = 2$ . Si cette équation avait une solution x dans $\mathbb { Q } _ { + }$ , alors il existerait $( m , n ) \in \mathbb { N } \times \mathbb { N } ^ { * }$ avec m et n sans diviseur commun autre que 1 tels que $x = m / n$ autrement dit tels que $m ^ { 2 } = 2 n ^ { 2 }$ . Ceci impliquerait que $m ^ { 2 }$ est non nul tel que $m = 2 k$ . On aurait alors $2 n ^ { 2 } = m ^ { 2 } = 4 k ^ { 2 }$ ce qui impliquerait que $n ^ { 2 } = 2 k ^ { 2 }$ et donc n serait pair. Ceci contredirait notre hypothèse que m et n sont sans diviseur commun autre que 1. Par ailleurs si l'équation avait une solution x dans $\mathbb { Q } \setminus \mathbb { Q } _ { + }$ alors le rationnel -x qui appartiendrait à $\mathbb { Q } _ { + }$ serait aussi solution (car $( - x ) ^ { 2 } = x ^ { 2 } )$ . On vient de voir que ${ \mathfrak { c } } ^ { * }$ est impossible. Ce raisonnement par l'absurde permet de conclure $\mathtt { q u e } ^ { ( 6 ) }$ l'équation $x ^ { 2 } = 2 { \mathrm { ~ n } } ^ { } \mathrm { a }$ pas de solution dans Q. 

## Une seconde insufisance

On peut par ailleurs démontrer que l'ensemble $A = \left\{ x \in \mathbb { Q } _ { + } ^ { * } \mid x ^ { 2 } < 2 \right\}$ ne possède ni élément maximal ni borne supérieure dans Q. Pour le vérifier, raisonnons par l'absurde. 

Soit f l'application de $\mathbb { Q } _ { + } ^ { * }$ dans $\mathbb { Q } _ { + } ^ { * }$ définie par $f ( x ) = { \frac { x ( x ^ { 2 } + 6 ) } { 3 x ^ { 2 } + 2 } }$ . On montre aisément que 

$$
f (x) ^ {2} - 2 = \frac {(x ^ {2} - 2) ^ {3}}{(3 x ^ {2} + 2) ^ {2}}\tag{1}
$$

et 

$$
f (x) - x = \frac {2 x (2 - x ^ {2})}{3 x ^ {2} + 2}.\tag{2}
$$

1> Supposons que A possède un élément maximal a. On a $a ^ { 2 } < 2$ car $a \in A$ D 'après la relation ( 1 ) , $b = f ( a )$ est élément de A (car $f ( a ) ^ { 2 } - 2 < 0 )$ et d'après la relation (2) , $b > a$ (car $f ( a ) - a > 0 )$ . On a une contradiction car $b \in A$ est strictement supérieur à l'élément maximal a. L'ensemble A ne possède donc pas d'élément maximal. 

Supposons maintenant que A possède une borne supérieure a. L'ensemble des majorants de A est $\overset { \cdot } { M } = \left\{ x \overset { \cdot } { \in } \mathbb { Q } _ { + } ^ { * } \ | \ x ^ { 2 } \geqslant 2 \right\}$ On a donc $a ^ { 2 } \geqslant 2$ . D 'après la relation ( 1 ) , $b = f ( a )$ est élément de M (car $f ( a ) ^ { 2 } \mathrm { ~ - ~ } 2 \mathrm { ~ \geqslant ~ } 0 )$ et d'après la relation (2) , $b \leqslant a$ (car $f ( a ) - a \leqslant 0 )$ . D'après la définition de la borne supérieure cela implique que $b = a$ . On déduit de la relation (2) que $2 - a ^ { 2 } = 0$ C'est impossible car nous avons montré que 2 n'est le carré d'aucun rationnel. L'ensemble A ne possède donc pas de borne supérieure. 

Ainsi , dans Ql, un ensemble borné ne possède pas nécessairement de borne supérieure (ou de borne inférieure) . On peut montrer que le fait que l'équation $\scriptstyle x ^ { 2 } \ = \ r$ où $r \in \mathbb { Q }$ n'admet pas nécessairement de solution dans Ql est lié à cette même insufisance. Il est donc souhaitable de construire une extension de l'ensemble Ql qui , en plus d'être un corps commutatif totalement ordonné, posséderait la propriété suivante : « tout sous-ensemble borné possède une borne supérieure et une borne inférieure ». L'ensemble des nombres réels répond à ce besoin. Comme nous l'avons fait pour les nombres rationnels, il convient de construire avec rigueur l'ensemble des nombres réels et d'en étudier les proprié tés. 

## Extension du corps des rationels

La façon la plus simple de définir les nombres réels serait de dire qu 'il s'agit de ou 7f = 3, 14159. . . . Autrement dit, un nombre réel serait définit comme une suite $( x _ { n } ) _ { n }$ d'entiers naturels. Cela provoque un certain nombre de dificultés comme par exemple de connaître toutes les décimales de 7f ou encore d'expliquer pourquoi les développements 1, OO . . . et 0, 99 . . . désignent le même nombre 1. D ' autre part il serait délicat d'étendre à cet ensemble les lois somme et produit définies sur Ql. Si l'on essaie de généraliser aux développements décimaux illimités les règles d'addition et de multiplication des nombres décimaux, on se heurte au fait qu'il n'y a pas de « dernier chifre à droite 

Une méthode mathématiquement satisfaisante pour définir les nombres réels a été publiée en 1872 par Richard Dedekind<sup><s></sup> . Elle marque le début de « la modernité en mathématique, laquelle consiste à construire à l'aide de la logique et de la théorie des ensembles tous les objets mathématiques et à établir à peu intuitive revient à définir un réel comme une partie de l'ensemble Ql. Plus précisément, elle consiste à considérer dans Ql des sous-ensembles particuliers X appelés coupures et satisfaisant aux conditions suivantes : 

$$
- \forall x \in X \quad \forall y \in \mathbb {Q} \setminus X \quad y <   x;
$$

<sub>-</sub> X n'a pas de plus petit élément 

On définit alors un nombre réel comme étant une coupure. Intuitivement une coupure est l'ensemble de tous les nombres rationnels qui sont strictement supé .ieurs à un nombre réel donné et il n'y a aucune diférence de nature entre un no nbre réel et l'ensemble de tous les nombres rationnels qui lui sont supérieurs . 

Il existe d'autres méthodes pour construire l'ensemble des nombres réels , par 

l'année 1872, paraissent trois autres constructions du corps des nombres réels 

Pour une construction détaillée du corps des nombres réels et une présentation des diférentes méthodes de construction, nous renvoyons le lecteur intéressé à l'ouvrage La planète IR, voyage au pays des nombres réels par R. Brouzet et H. Boualem (Dunod, 2002) . 

## 3.1.5 Le corps des réels

Nous admettons l'existence d'un ensemble IR, contenant Q, muni de deux lois de composition interne + et x et d'une relation d'ordre total qui prolongent celles définies sur Q et qui possède les propriétés suivantes . 

## Propriétés de la some

- La loi + est associative : $\forall ( x , y , z ) \in \mathbb { R } ^ { 3 } \quad ( x + y ) + z = x + ( y + z ) ;$ 

- la loi + est commutative : $\forall ( x , y ) \in \mathbb { R } ^ { 2 } \quad x + y = y + x ;$ 

- l'ensemble lR possède un élément neutre pour + qui est l'entier 0 : 

$$
\forall x \in \mathbb {R} \quad x + 0 = x;
$$

- tout élément x de lR possède un symétrique dans lR pour la loi + appelé «opposé de $x \ \ast \ \mathrm { e t ~ n o t e } \ - x : \quad \forall x \in \mathbb { R } \quad \exists ( - x ) \in \mathbb { R } \quad x + ( - x ) = 0 .$ 

Pour x et y réels, on note x - y la somme de x avec l'opposé de y. On définit ainsi une loi de composition interne appelée soustraction qui n'est ni associative, ni commutative. 

La commutativité et l'associativité de la loi + ont pour conséquence la possibilité de considérer des sommes de réels de la forme $x _ { 1 } + x _ { 2 } + \ldots + x _ { n }$ sans se 

préoccuper de l'ordre des termes . On note une telle somme $\sum _ { k = 1 } x _ { k }$ 

## Propriétés du produit

- la loi x est associative : $\forall ( x , y , z ) \in \mathbb { R } ^ { 3 } \quad ( x \times y ) \times z = x \times ( y \times z ) \ : ;$ 

- la loi x est commutative : $\forall ( x , y ) \in \mathbb { R } ^ { 2 } \quad x \times y = y \times x ;$ 

- l'ensemble lR possède un élément neutre pour x qui est l'entier 1 : 

$$
\forall x \in \mathbb {R} \quad x \times 1 = x;
$$

- tout élément x de lR diférent de 0 possède un symétrique dans lR pour la loi x appelé « inverse de x » et noté $x ^ { - 1 }$ 

$$
\forall x \in \mathbb {R} \quad \exists x ^ {- 1} \in \mathbb {R} \quad x \times x ^ {- 1} = 1;
$$

- la loi x est distributive sur $+ :$ 

$$
\forall (x, y, z) \in \mathbb {R} ^ {3} \quad (x + y) \times z = (x \times z) + (y \times z).
$$

On note souvent le produit de deux réels x et y par juxtaposition x y plutôt que $x \times y$ 

Pour x et y réels , $y \ne 0$ , on note $x / y$ le produit de x avec l 'inverse de y. $\mathrm { O n }$ définit ainsi une loi de composition interne appelée division qui $\mathrm { n ^ { \prime } e s t }$ ni associative, ni commutative. 

La commutativité et l'associativité de la loi x ont pour conséquence la possibilité de considérer des produits de réels de la forme $x _ { 1 } \times x _ { 2 } \times \ldots \times x _ { n }$ sans se n 

préoccuper de l'ordre des termes. On note un tel produit $\prod _ { k = 1 } x _ { k }$ 

Pour tout réel $x ,$ on définit la puissance n-ième de x (ou n désigne un entier naturel) par la relation de récurrence : $x ^ { 0 } = 1$ et pour tout $n \in \mathbb { N } ^ { * } , \ x ^ { n } =$ $x \times x ^ { n - 1 }$ . Pour tout $n \in \mathbb { N }$ on a $1 ^ { n } = 1$ et pour tout $n \in \mathbb { N } ^ { * }$ on a $0 ^ { n } = 0 .$ . Si X est un réel non nul, on note $x ^ { - n }$ l'inverse du réel $x ^ { n }$ 

## Propriétés de la relation d'ordre

La relation $\leqslant$ est une relation d 'ordre sur $\mathbb { R }$ : 

- elle est réflexive : $\forall x \in \mathbb { R } \quad x \leqslant x$ ; 

- elle est anti-symétrique : $\forall ( x , y ) \in \mathbb { R } ^ { 2 } \quad \left( x \leqslant y \mathrm { ~ \ e t ~ \ } y \leqslant x \right) \implies x = y ;$ 

- elle est transitive : $\forall ( x , y , x ) \in \mathbb { R } ^ { 3 } \quad ( x \leqslant y \mathrm { ~ e t ~ } y \leqslant z ) \Longrightarrow x \leqslant z$ 

Cette relation d 'ordre est compatible avec les lois $+ \ e t \ x$ , 

$$
\begin{array}{r l} \forall (x, y, z) \in \mathbb {R} ^ {3} & \left(x \leqslant y \implies x + z \leqslant y + z\right) \\ \text { et } & \left(\left(x \leqslant y \text {   et   } 0 \leqslant z\right) \implies x \times z \leqslant y \times z\right). \end{array}
$$

On écrit aussi $x \geqslant y$ pour $y \leqslant x .$ On définit la relation < sur lR par : 

$$
\forall (x, y) \in \mathbb {R} ^ {2} \quad x <   y \quad \text { si } \quad (x \leqslant y \text {   et   } x \neq y).
$$

Il ne s'agit pas d'une relation d 'ordre sur lR (elle n'est ni réflexive, ni symé- trique) . On note aussi $y > x$ pour $x < y$ 

On note par ailleurs 

$$
\mathbb {R} ^ {+} = \left\{x \in \mathbb {R} \mid 0 \leqslant x \right\} \quad \text { l'ensemble   des   réels   positifs };
$$

JR- { x E lR 1 x :( 0} l'ensemble des réels négatifs ; 

lR:f- { x E lR 1 x > 0} l'ensemble des réels strictement positifs ; 

JR<sub>'."_</sub> { x E lR 1 x < 0} l'ensemble des réels strictement négatifs ; 

$\begin{array} { r l r } { \mathbb { R } ^ { * } } & { { } = } & { \left\{ x \in \mathbb { R } \mid x < 0 \mathrm { o u } x > 0 \right\} } \end{array}$ l'ensemble des réels non nuls. 

Propriétés de la borne supérieure 

PROPOSITION 3.2 X Tout sous-ensemble A non vide et majoré de fi; admet une borne supérieure <sub>b</sub> qui vérifie 

$$
(\forall x \in A \quad x \leqslant b) e t (\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists x _ {\varepsilon} \in A b - \varepsilon <   x _ {\varepsilon}).
$$

X Tout sous-ensemble A non vide et minoré de fi; admet une borne inférieure a qui vérifie 

$$
(\forall x \in A \quad x \geqslant a) e t (\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists x _ {\varepsilon} \in A a + \varepsilon > x _ {\varepsilon}).
$$

Dans la caractérisation de la borne supérieure donnée à la proposition 3.2, la condition $\ast \forall x \in A \quad x \leqslant b \ast$ exprime le fait que $b$ est un majorant de A. La condition $\ast \exists x _ { \epsilon } \in A \quad b - \epsilon < x _ { \epsilon } \gg$ exprime qu 'il s'agit du plus petit : dès que l'on veut retrancher une quantité E aussi petite soit-elle à $b ,$ on trouve des éléments de A qui sont plus grand que $b - \epsilon ,$ voir la figure 1. Le réel $b - \epsilon \mathrm { \ n ^ { \prime } e s t }$ donc pas un majorant de A. Dans la caractérisation de la borne inférieure, la condition $\ast \forall x \in A \quad x \geqslant a \gg$ exprime le fait que $^ { a }$ est un minorant de A. La condition $\ast \exists x _ { \epsilon } \in A a + \epsilon > x _ { \epsilon } \gg$ exprime qu 'il s'agit du plus grand : dès que l'on veut ajouter une quantité E aussi petite soit-elle à $^ { a , }$ on trouve des éléments de $A$ qui sont plus petits que $a + \epsilon ,$ , voir la figure 1. Le réel $a + \epsilon \mathrm { \tt n ^ { \prime } e s t }$ donc pas un minorant de A. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/c16320418d43f0ab0e2640a2ac3899b1599d133c2b6a22377c8942c81becd50c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/e132f1b0804f90e13c9047f52c87113639f0f4009c6922b8cbf283a6006cb363.jpg)



Fig. 1 Illustration de la situation décrite à la proposition 3.2.


Exemple Considérons l'ensemble $E = \left\{ 1 / ( 1 + x ^ { 2 } ) \mid x \in \mathbb { R } _ { + } ^ { * } , x \leqslant 1 \right\}$ . Sous l'hypothèse ${ \boldsymbol { x } } \in \mathbb { R } _ { + } ^ { * }$ , on a les équivalences suivantes : 

$$
\begin{array}{r c l} 0 <   x \leqslant 1 & \Longleftrightarrow & 0 <   x ^ {2} \leqslant 1 \quad \Longleftrightarrow \quad 1 <   1 + x ^ {2} \leqslant 2 \\ & \Longleftrightarrow & \frac {1}{2} \leqslant \frac {1}{1 + x ^ {2}} <   1. \end{array}
$$

On en déduit que l'ensemble $E$ est un sous-ensemble borné de IR. Il admet pour borne supérieure 1 mais n'admet pas d'élément maximal. Il admet pour borne inférieure $\textstyle { \frac { 1 } { 2 } }$ qui est également son élément minimal. 

THÉORÈME 3.1 (Propriété d'Archimède) 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in \mathbb {R} _ {+} ^ {*} \quad \exists n \in \mathbb {N} ^ {*} \qquad n \varepsilon > x.
$$

Démonstration Soient $\varepsilon$ et x deux réels strictement positifs fixés . L'ensemble $E \ = \ \{ n \in \mathbb { N } \mid n \varepsilon \leqslant x \}$ est un sous-ensemble non vide $( 0 ~ \in ~ E )$ et majoré $( \operatorname { p a r } x / \varepsilon )$ de IR. Il admet donc une borne supérieure b dans lR (qui par définition est le plus petit des majorants de E) . Puisque $b - 1 \ \mathrm { n } ^ { \prime }$ est pas un majorant de $E _ { : }$ i l existe $\widetilde { n } \in E$ tel que $\widetilde { n } > b - 1$ . On en déduit que $\widetilde { n } + 1 > b$ et par conséquent que l'entier non nul $n _ { 0 } = \widetilde { n } + 1$ n'appartient pas à E. On a donc $n _ { 0 } \varepsilon > x .$ . La propriété d'Archimède est démontrée : il existe un entier naturel non nul $n _ { 0 }$ tel que $n _ { 0 } \varepsilon > x$ D 

Remarque On appelle nombre irrationnel un élément de lR \ Q et on appelle nombre algébrique un réel qui est solution d'une équation algébrique à coeficients rationnels $( \mathrm { c } ^ { \mathrm { \prime } } \mathrm { e s t - \mathrm { a - d i r e } }$ de la forme $a _ { n } x ^ { n } + a _ { n - 1 } x ^ { n - 1 } + \ldots + a _ { 0 } = 0 ,$ , avec $a _ { k } \in \mathbb { Q } , k \in \{ 0 , . . . , n \} )$ . L'ensemble des nombres algébriques contient $\mathbb { Q }$ et est Par exemple $\sqrt { 2 }$ est un nombre irrationnel et un nombre algébrique (il est solution de l'équation algébrique $x ^ { 2 } - 2 = 0 )$ alors que n est un nombre irrationnel et un nombre transcendant . 

## 3.2 Propriétés des nombres réels

## 3.2.1 Propriétés calculatoires

L'objet de cette partie est de rappeler les principales propriétés et formules calculatoires concernant les nombres réels 

1 . 

$$
\forall (x, y, u, v) \in \mathbb {R} ^ {4} \quad ((x \leqslant y) \text {   et   } (u \leqslant v)) \Longrightarrow x + u \leqslant y + v
$$

$$
\left(\left(x \leqslant y\right) \text {et} (u <   v)\right) \Longrightarrow x + u <   y + v
$$

$$
\left(\left(x \leqslant y\right) \text {   et   } (u \geqslant 0)\right) \Longrightarrow x \times u \leqslant y \times u
$$

$$
\left((x \leqslant y) \text {   et   } (u \leqslant 0)\right) \Longrightarrow x \times u \geqslant y \times u
$$

2. 

$$
\forall (x, y) \in \mathbb {R} ^ {*} \times \mathbb {R} ^ {*} \quad 0 <   x \leqslant y \Longleftrightarrow 0 <   \frac {1}{y} \leqslant \frac {1}{x}
$$

$$
x \leqslant y <   0 \Longleftrightarrow \frac {1}{y} \leqslant \frac {1}{x} <   0
$$

$$
x <   0 <   y \Longleftrightarrow \frac {1}{x} <   0 <   \frac {1}{y}
$$

$$
3. \quad \forall n \in \mathbb {N} ^ {*} \quad \forall (x, y) \in \mathbb {R} ^ {+} \times \mathbb {R} ^ {+} \quad \left(x \leqslant y \Longleftrightarrow x ^ {n} \leqslant y ^ {n}\right)
$$

$$
4. \quad \forall x \in \mathbb {R} ^ {+} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (x \leqslant 1 \text {   et   } n \leqslant m \Longrightarrow x ^ {n} \geqslant x ^ {m})
$$

$$
(x \geqslant 1 \text {   et   } n \leqslant m \Longrightarrow x ^ {n} \leqslant x ^ {m})
$$

La proposition suivante est un simple corollaire de la proposition 2 . 1 2, page $7 7$ , démontrée dans le cas général $\mathrm { \Delta } \mathrm { d } ^ { \prime } \mathrm { u n }$ anneau. 

<sup>•</sup> <sup>A</sup> PROPOSITION 3.3 (Formule du bmome de Newton $^ { ( 1 3 ) } )$ Soient <sub>x</sub> et <sub>y</sub> deux réels et n un entier naturel non nul. On a 

$$
(x + y) ^ {n} = \sum_ {k = 0} ^ {n} \binom {n} {k} x ^ {k} y ^ {n - k} \quad o \dot {u} \quad \binom {n} {k} = \frac {n !}{k ! (n - k) !}.
$$

## Remarques

1 . On note aussi couramment $\mathcal { C } _ { n } ^ { k }$ au lieu de $\binom { n } { k }$ , le $( k + 1 ) ^ { \mathsf { e } }$ coeficient de la formule du binôme de Newton. 

2. La commutativité de la somme dans lR implique que l'on a également 

$$
(x + y) ^ {n} = \sum_ {k = 0} ^ {n} {\binom {n} {k}} x ^ {n - k} y ^ {k}
$$

et il peut être plus avantageux selon les situations d 'utiliser l 'une ou l'autre des deux expressions de la formule du binôme de Newton 

PROPOSITION <sub>3.4</sub> Pour tous réels <sub>x</sub> et <sub>y</sub> et pour tout $n \in \mathbb { N } ^ { \ast }$ , on a 

$$
\begin{array}{r c l} x ^ {n} - y ^ {n} & = & (x - y) \sum_ {k = 0} ^ {n - 1} x ^ {n - 1 - k} y ^ {k} \\ & = & (x - y) (x ^ {n - 1} + x ^ {n - 2} y + \ldots + x y ^ {n - 2} + y ^ {n - 1}). \end{array}
$$

Démonstration La formule se démontre par le calcul suivant : 

$$
\begin{array}{r c l} (x - y) \sum_ {k = 0} ^ {n - 1} x ^ {n - 1 - k} y ^ {k} & = & \sum_ {k = 0} ^ {n - 1} x ^ {n - k} y ^ {k} - \sum_ {k = 0} ^ {n - 1} x ^ {n - 1 - k} y ^ {k + 1} \\ & = & \sum_ {k = 0} ^ {n - 1} x ^ {n - k} y ^ {k} - \sum_ {\ell = 1} ^ {n} x ^ {n - \ell} y ^ {\ell} \end{array}
$$

(on a efectué le changement de variable $\ell = k + 1$ dans la $2 ^ { \mathfrak { e } }$ somme) 

$$
= x ^ {n} - y ^ {n},
$$

les termes des deux sommes s'annulant deux à deux à l'exception des termes extrêmes correspondant ${ \dot { \textbf { a } } } k = 0$ dans la première somme et à $\ell = n$ dans la seconde. 0 

P ROPOSITION <sub>3.5</sub> Pour tout entier naturel <sub>n</sub> non nul on $a ^ { ^ { ( 1 4 ) } }$ 

$$
\sum_ {k = 1} ^ {n} k = \frac {n (n + 1)}{2},
$$

$$
\sum_ {k = 1} ^ {n} k ^ {2} = \frac {n (n + 1) (2 n + 1)}{6},
$$

$$
\sum_ {k = 1} ^ {n} k ^ {3} = \left(\sum_ {k = 1} ^ {n} k\right) ^ {2} = \frac {n ^ {2} (n + 1) ^ {2}}{4}.
$$

Démonstratiorl<sup>1</sup>5> Soient (15) $u _ { 0 } , r$ deux réels et n un entier naturel non nul. On considère pour tout entier k tel que $1 \leqslant k \leqslant n + 1$ les réels $u _ { k }$ définis <sup><16</sup>> par la relation $u _ { k } = u _ { k - 1 } + r$ . Pour tout $m \in \mathbb { N } ^ { * }$ , on désigne par $S _ { m }$ la quantité 

$$
S _ {m} = \sum_ {k = 0} ^ {n} u _ {k} ^ {m}.
$$

D'après la formule du binôme de Newton, on a pour tout $k \in \{ 0 , \ldots , n \}$ 2 

$$
(u _ {k} + r) ^ {m} = \sum_ {i = 0} ^ {m} \binom {m} {i} r ^ {i} u _ {k} ^ {m - i} = u _ {k} ^ {m} + \sum_ {i = 1} ^ {m} \binom {m} {i} r ^ {i} u _ {k} ^ {m - i}.
$$

On en déduit en sommant ces relations pour k variant de 0 à n que 

$$
\begin{array}{r} \sum_ {k = 0} ^ {n} (u _ {k} + r) ^ {m} = \sum_ {k = 0} ^ {n} \left(u _ {k} ^ {m} + \sum_ {i = 1} ^ {m} \binom {m} {i} r ^ {i} u _ {k} ^ {m - i}\right) = \sum_ {k = 0} ^ {n} u _ {k} ^ {m} + \sum_ {k = 0} ^ {n} \left(\sum_ {i = 1} ^ {m} \binom {m} {i} r ^ {i} u _ {k} ^ {m - i}\right) \\ = S _ {m} + \sum_ {i = 1} ^ {m} \binom {m} {i} r ^ {i} \left(\sum_ {k = 0} ^ {n} u _ {k} ^ {m - i}\right) = S _ {m} + \sum_ {i = 1} ^ {m} \binom {m} {i} r ^ {i} S _ {m - i}. \end{array}
$$

Or, $u _ { k } + r = u _ { k + 1 }$ , de sorte que l 'on a aussi 

$$
\sum_ {k = 0} ^ {n} (u _ {k} + r) ^ {m} = \sum_ {k = 0} ^ {n} u _ {k + 1} ^ {m} = \sum_ {k = 1} ^ {n + 1} u _ {k} ^ {m} = S _ {m} - u _ {0} ^ {m} + u _ {n + 1} ^ {m}.
$$

En combinant ces deux relations, on obtient 

$$
u _ {n + 1} ^ {m} = u _ {0} ^ {m} + \sum_ {i = 1} ^ {m} {\binom {m} {i}} r ^ {i} S _ {m - i}.\tag{3}
$$

Prenons $u _ { 0 } = 0$ et $r = 1$ ; on a pour tout $k \in \mathbb { N } , u _ { k } = k$ et la relation (3) s 'écrit dans ce cas particulier 

$$
(n + 1) ^ {m} = \sum_ {i = 1} ^ {m} {\binom {m} {i}} S _ {m - i}.\tag{4}
$$

Prenons $m = 2$ , on obtient 

$$
(n + 1) ^ {2} = 2 S _ {1} + S _ {0}.
$$

Compte tenu du fait que $S _ { 0 } = \left( n + 1 \right)$ , on trouve que la somme des n premiers entiers naturels vaut 

$$
S _ {1} = \sum_ {k = 0} ^ {n} k = \sum_ {k = 1} ^ {n} k = \frac {n (n + 1)}{2}.
$$

En prenant $m = 3$ dans la relation (4) , on obtient 

$$
(n + 1) ^ {3} = 3 S _ {2} + 3 S _ {1} + S _ {0}
$$

d'où on déduit que la somme des carrés des n premiers entiers naturels vaut 

$$
S _ {2} = \sum_ {k = 1} ^ {n} k ^ {2} = \frac {n (n + 1) (2 n + 1)}{6}.
$$

En prenant $m = 4$ dans la relation (4) , on obtient 

$$
(n + 1) ^ {4} = 4 S _ {3} + 6 S _ {2} + 4 S _ {1} + S _ {0}
$$

d'où on déduit que la somme des cubes des n premiers entiers naturels vaut 

$$
S _ {3} = \sum_ {k = 1} ^ {n} k ^ {3} = \frac {n ^ {2} (n + 1) ^ {2}}{4} = \left(\sum_ {k = 1} ^ {n} k\right) ^ {2}.
$$

On peut poursuivre selon le même principe pour obtenir l'expression de la somme des puissances m-ième des n premiers entiers. On obtient ainsi 

$$
S _ {4} = \sum_ {k = 1} ^ {n} k ^ {4} = \frac {n (n + 1) (2 n + 1) (3 n ^ {2} + 3 n - 1)}{3 0}.
$$

EXERCICE 1 Redémontrer les relations données dans la proposition 3.5 en utilisant un raisonnement par récurrence. 

PROPOSITION 3.6 (Inégalité de Cauchy-Schwarz<sup><17l</sup> ) Étant donné $\boldsymbol { n } \in \mathbb { N } ^ { * }$ <sub>,</sub> pour tous $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbb { R } ^ { n }$ et $( y _ { 1 } , \dots , y _ { n } ) \in \mathbb { R } ^ { n }$ , on a 

$$
\left(\sum_ {i = 1} ^ {n} x _ {i} y _ {i}\right) ^ {2} \leqslant \left(\sum_ {i = 1} ^ {n} x _ {i} ^ {2}\right) \times \left(\sum_ {i = 1} ^ {n} y _ {i} ^ {2}\right).
$$

Démonstration Considérons l'application $\begin{array} { r } { T : \lambda \in \mathbb { R } \mapsto \sum _ { i = 1 } ^ { n } \left( \lambda x _ { i } + y _ { i } \right) ^ { 2 } } \end{array}$ Pour tout réel $\lambda , T ( \lambda )$ est positif car il s'agit d'une somme de carrés . De plus , 

$$
\begin{array}{r l} & T (\lambda) = \sum_ {i = 1} ^ {n} \left(\lambda^ {2} x _ {i} ^ {2} + 2 \lambda x _ {i} y _ {i} + y _ {i} ^ {2}\right) = \lambda^ {2} \underbrace {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} _ {= a} + 2 \lambda \underbrace {\sum_ {i = 1} ^ {n} x _ {i} y _ {i}} _ {= b} + \underbrace {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}} _ {= c} \\ & \qquad = a \lambda^ {2} + 2 b \lambda + c. \end{array}
$$

Si $a \neq 0$ , alors la fonction polynomiale du second degré T étant positive sur $\mathbb { R } .$ l'équation $a \lambda ^ { 2 } + 2 b \lambda + c = 0$ ne peut avoir qu'une racine double ou deux racines complexes (mais il ne peut y avoir deux racines réelles distinctes , sans quo $_ T$ serait négative sur un intervalle de longueur non nulle) . On a par conséquent un discriminant négatif pour le trinôme $T ,$ , i . e. $\Delta = 4 b ^ { 2 } - 4 a c \leqslant 0 .$ . Cette propriété se traduit par 

$$
b ^ {2} - a c = \left(\sum_ {i = 1} ^ {n} x _ {i} y _ {i}\right) ^ {2} - \left(\sum_ {i = 1} ^ {n} x _ {i} ^ {2}\right) \times \left(\sum_ {i = 1} ^ {n} y _ {i} ^ {2}\right) \leqslant 0.
$$

Si $a = 0$ alors pour tout $i \in \{ 1 , \ldots , n \}$ on a $x _ { i } = 0$ et l'inégalité de Cauchy-Schwarz qui s'écrit $0 = 0$ est vraie . D 

EXERCICE 2 En utilisant l'inégalité de Cauchy-Schwarz, démontrer l'in-$( x _ { 1 } , \ldots , x _ { n } ) \in \mathbb { R } ^ { n }$ et $( y _ { 1 } , \dots , y _ { n } ) \in \mathbb { R } ^ { n }$ , 

$$
\sqrt {\sum_ {i = 1} ^ {n} \left(x _ {i} + y _ {i}\right) ^ {2}} \leqslant \sqrt {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} + \sqrt {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}}.
$$

Remarque Si on désigne par $\overrightarrow { x }$ le vecteur de $\mathbb { R } ^ { n }$ de composantes $( x _ { 1 } , \ldots , x _ { n } )$ par $\overrightarrow { y }$ le vecteur de $\mathbb { R } ^ { n }$ de composantes $( y _ { 1 } , \ldots , y _ { n } )$ et par I l I l la norme euclidienne de !Rn , alors l'inégalité de Cauchy-Schwarz exprime le fait que $| \vec { x } \cdot \vec { y } | \leqslant \| \vec { x } \| \times \| \vec { y } \|$ e t l'inégalité de Minkowski correspond à l'inégalité : $\| { \overrightarrow { x } } + { \overrightarrow { y } } \| \leqslant \| { \overrightarrow { x } } \| + \| { \overrightarrow { y } } \|$ , voir la figure 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/1b093d3a10ab50fc59662296524169669f2f5d94256c7725727499dd4461afe7.jpg)



Fig. 2 Illustration de l'inégalité de Cauchy-Schwarz et de l'in-égalité de Minkowski.


## 3.2.2 La valeur absolue

DÉFINITION 3.6 On appelle valeur absolue du réel x le réel positif noté <sub>lx</sub> défini par 

$$
| x | = \left\{ \begin{array}{r l} {x} & {\quad s i x \geqslant 0} \\ {- x} & {\quad s i x <   0} \end{array} \right.
$$

Les principales propriétés de la valeur absolue sont données dans la proposition suivante. 

PROPOSITION 3.7 On a les propriétés suivantes :
1. $\forall x \in R$ $|x| = \max\{x, -x\}$ et $|-x| = |x|$ ;
2. $\forall x \in R$ $(|x| = 0 \Longleftrightarrow x = 0)$ ;
3. $\forall(x, y) \in \mathbb{R}^{2}$ $|x \times y| = |x| \times |y|$ ;
4. $\forall x \in R$ $\forall n \in N$ $|x^{n}| = |x|^{n}$ ;
5. $\forall(x, y) \in \mathbb{R}^{2}$ $|x + y| \leqslant |x| + |y|$ (1 $^{re}$ inégalité triangulaire);
6. $\forall(x, y) \in \mathbb{R}^{2}$ $||x| - |y|| \leqslant |x - y|$ (2 $^{e}$ inégalité triangulaire). 

Démonstration � Les deux premières assertions sont des conséquences im médiates de la définition de la valeur absolue. 

� La troisième assertion se démontre par disjonction des cas selon le signe de x et de y . 

i) Si $x \geqslant 0$ e t $y \geqslant 0$ alors d'une part $x \times y \geqslant 0$ et par conséquent $| x \times y | = x \times y$ et d'autre part $| x | = x , | y | = y$ . La relation $| x \times y | = | x | \times | y |$ est donc établie dans ce cas. 

ii) Si $x \geqslant 0$ et $y \leqslant 0$ alors d'une part $x \times y \leqslant 0$ et par conséquent $| x \times y | = - x \times y$ et d'autre part $| x | = x , | y | = - y$ . L a relation $| x \times y | = | x | \times | y |$ est donc établie dans ce cas. 

iii) Si $x \leqslant 0$ et $y \geqslant 0$ alors d'une part $x \times y \leqslant 0$ et par conséquent $| x \times y | = - x \times y$ et d'autre part $| x | = - x , | y | = y$ . La relation $| x \times y | = | x | \times | y |$ est donc établie dans ce cas. 

iv) Si $x \leqslant 0$ et $y \leqslant 0$ alors d'une part $x \times y \geqslant 0$ et par conséquent $| x \times y | = x \times y$ et d'autre part $| x | = - x , | y | = - y$ La relation $| x \times y | = | x | \times | y |$ est donc établie dans ce cas . 

On a démontré que dans les 4 cas envisageables selon les signes de x et de y, la relation était vraie. Elle est donc touj ours vraie. 

� La quatrième assertion se démontre aisément par récurrence en utilisant le résultat qui vient d 'être établi . 

� Pour démontrer la première inégalité triangulaire nous procédons à nouveau $x \leqslant y$ 

i) Ou bien $0 \leqslant x \leqslant y$ et dans ce cas $| x + y | = x + y = | x | + | y | .$ . La relation est vraie. 

ii) Ou bien $x \leqslant y \leqslant 0$ et dans ce cas $| x + y | = - ( x + y ) = - x + ( - y ) = | x | + | y | .$ La relation est vraie. 

iii) Ou bien $x \leqslant 0 \leqslant y$ avec $- x \geqslant y$ et 

$$
| x + y | = - (x + y) = (- x) - y = | x | - | y | \leqslant | x | + | y |.
$$

La relation est vraie dans ce cas . 

iv) Ou bien $x \leqslant 0 \leqslant y$ avec $- x \leqslant y$ et 

$$
| x + y | = x + y = - (- x) + y = - | x | + | y | \leqslant | x | + | y |.
$$

La relation est vraie dans ce cas aussi. 

Nous avons montré que dans les 4 cas envisageables, compte tenu de la com mutativité de la somme, la relation était vraie. Elle est donc touj ours vraie. 

['. Pour démontrer la seconde inégalité triangulaire, considérons deux réels x et y tels ${ \mathrm { q u e } } ^ { ( 1 9 ) } | x | \geqslant | y |$ On a alors, 

$$
\left| | x | - | y | \right| = | x | - | y | = | x - y + y | - | y |.
$$

En utilisant la première inégalité triangulaire, on obtient 

$$
\left| | x | - | y | \right| \leqslant | x - y | + | y | - | y | = | x - y |.
$$

La seconde inégalité triangulaire est démontrée. 

EXERCICE 3 Montrer, en utilisant une disjonction de cas, que pour tout $( x , y ) \in \mathbb { R } ^ { 2 }$ on a 

$$
\max \{x, y \} = \frac {1}{2} (x + y + | x - y |) \quad \text {et} \quad \min \{x, y \} = \frac {1}{2} (x + y - | x - y |).
$$

L'une des utilisations de la valeur absolue consiste à mesurer la distance entre deux points sur la droite réelle. 

DÉFINITION <sub>3.</sub> <sub>7</sub> On appelle distance usuelle sur <sub>IR</sub> l 'application 

$$
d: \mathbb {R} \times \mathbb {R} \longrightarrow \mathbb {R} ^ {+}
$$

$$
(x, y) \quad \longmapsto \quad | x - y |
$$

Étant donnés deux réels <sub>x</sub> et <sub>y,</sub> le réel $d ( x , y )$ est appelé distance de <sub>x</sub> à <sub>y .</sub> 

PROPO SITION <sub>3.8</sub> L a distance usuelle sur <sub>IR</sub> possède les propriétés suivante 

$$
\forall (x, y) \in \mathbb {R} ^ {2}
$$

$$
\big (d (x, y) = 0 \Longleftrightarrow x = y \big),
$$

$$
\forall (x, y) \in \mathbb {R} ^ {2}
$$

$$
d (x, y) = d (y, x),
$$

$$
\forall (x, y, z) \in \mathbb {R} ^ {3}
$$

$$
d (x, z) \leqslant d (x, y) + d (y, z).
$$

Démonstration Les deux premières assertions résultent des propriétés de la valeur absolue. Pour $( x , y , z ) \in \mathbb { R } ^ { 3 }$ , on obtient en utilisant la première inégalité triangulaire, 

$$
\begin{array}{r c l} d (x, z) & = & | x - z | = | x + (- y + y) - z | = | (x - y) + (y - z) | \\ & \leqslant & | x - y | + | y - z | = d (x, y) + d (y, z). \end{array}
$$

L a $3 ^ { \mathfrak { e } }$ assertion est démontrée. 

Remarque Plus généralement, on appelle distance sur un ensemble E toute application d vérifiant les 3 assertions de la proposition 3.8 . L'ensemble E muni de cette application est alors qualifié d'espace métrique. La notion d'espace métrique est abordée dans le chapitre 7 du Cours de deuxième année. Par exemple sur C l'application qui aux complexes $z _ { 1 }$ et $z _ { 2 }$ associe le module de $z _ { 1 } - z _ { 2 }$ définit une distance. 

## 3.2.3 Partie entière et racine n-ième

PROPOSITION 3.9 (Partie entière)
Pour tout $x \in R$ , il existe un unique $\alpha \in Z$ tel que $\alpha \leqslant x < \alpha + 1$ . L'entier relatif $\alpha$ est appelé partie entière du réel x et est noté $E(x)$ ou [x]. 

Démonstration On procède par disjonction de cas selon le signe de x. 

12'. Soit x u n réel positif e t $A = \{ n \in \mathbb { Z } \mid n \leqslant x \}$ L'ensemble A est non vide $( 0 \in A )$ et il est majoré dans $\mathbb { Z }$ car d'après la propriété $\mathrm { d } ^ { \prime } \mathrm { A r c h i m e d e } ^ { ( 2 0 ) }$ , il existe $N \in \mathbb { N }$ tel que $N > x$ donc 

$$
\forall n \in A \quad n \leqslant x <   N.
$$

L'ensemble A étant un sous-ensemble de Z non vide et majoré, il admet un plus grand élément (ou élément maximal) a. L'entier a appartient à A, donc $\alpha \leqslant x ,$ et puisqu'il s'agit de l'élément maximal de A on a a + 1 tj. A donc $\alpha + 1 > x$ 

12'. Considérons à présent un réel x strictement négatif et notons B l'ensemble $\{ n \in \mathbb { Z } \mid n > x \}$ . Cet ensemble est non vide $( 0 \in B )$ et il est minoré car d'après la propriété $\mathrm { d } ^ { \prime } \mathrm { \dot { A } r c h i m e d e } ^ { ( 2 1 ) }$ , il existe un entier N tel que $N > - x$ , autrement dit tel que $x > - N$ . L'ensemble B est donc un sous-ensemble de $\mathbb { Z } ,$ non vide et minoré ; il admet un unique élément minimal $\beta \in \mathbb { Z } .$ . Cet élément minimal vérifie d'une part $\beta \in B$ donc $\beta > x$ et d'autre part $\beta - 1 \notin B$ donc $\beta - 1 \leqslant x$ On e n déduit que l 'entier relatif $\alpha = \beta - 1$ vérifie $\alpha \leqslant x < \alpha + 1$ D 

Exemple On a $E ( \pi ) = 3 , \ E ( - \pi ) = - 4 , \ E ( 3 ) = 3 , \ E ( - 4 ) = - 4 .$ 

On appelle fonction partie entière l'application $E : x \in \mathbb { R } \mapsto E ( x )$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/8473eda11e5a2937308b64cf35d011b87fc476a535e15f193b2edb716b8bdf23.jpg)



Fig. 3 Représentation graphique de la fonction partie entière


La fonction partie entière possède les propriétés suivantes que l'on obtient directement à partir de la proposition 3 . 9 . 

PROPOSITION 3.10 Soit x un nombre réel. On a
1. $E(x) \leqslant x < E(x) + 1$ et $x - 1 < E(x) \leqslant x$ .
2. $E(x) = x \Longleftrightarrow x \in \mathbb{Z}$ .
3. $\forall n \in \mathbb{Z} \quad E(x + n) = E(x) + n.$ 

PROPOSITION 3.11 (Racine n-ième d'un réel positif)
Pour $a \in \mathbb{R}_{+}^{*}$ et $n \in \mathbb{N}^{*}$ donnés, il existe un unique réel positif b tel que $b^{n} = a$ .
Ce réel est noté $^{n}\sqrt{a}$ ou $a^{\frac{1}{n}}$ et est appelé racine n-ième $^{(22)}$ de a. 

Démonstration Nous verrons par l a suite que c e résultat découle d e manière évidente du fait que l'application $x \in \mathbb { R } ^ { + } \mapsto x ^ { n }$ est bijective de $\mathbb { R } ^ { + }$ dans $\mathbb { R } ^ { + }$ Nous allons cependant en donner une démonstration directe qui utilise la notion de borne supérieure d'un ensemble. Remarquons que le résultat est évident pour a = 0, a = 1 et pour $n = 1$ 

['. Montrons tout d'abord que si le réel b existe, il est nécessairement unique. Pour cela supposons qu'il existe deux réels positifs $b _ { 1 }$ et $b _ { 2 }$ tels que $b _ { 1 } ^ { n } = a$ et $b _ { 2 } ^ { n } = a$ . On a alors $b _ { 1 } ^ { n } = b _ { 2 } ^ { n }$ et , d'après la proposition 3 .4, 

$$
b _ {1} ^ {n} - b _ {2} ^ {n} = (b _ {1} - b _ {2}) \sum_ {k = 0} ^ {n - 1} b _ {1} ^ {n - 1 - k} b _ {2} ^ {k} = 0.
$$

C d 1 . 1 e pro mt est nu SI et seu ement $\mathrm { s i } ^ { ( 2 3 ) }$ on a $b _ { 1 } - b _ { 2 } = 0$ . ou SI pour tout $k \in \{ 0 , \ldots , n - 1 \}$ on a $b _ { 1 } ^ { n - 1 - k } b _ { 2 } ^ { k } = 0$ . Dans le premier cas cela implique que $b _ { 1 } = b _ { 2 }$ . Dans le deuxième cas cela implique que $b _ { 1 } = b _ { 2 } = 0$ (relation obtenue en considérant les valeurs $k = 0$ et $k = n - 1 )$ . On en déduit que s 'il existe, le réel b vérifiant $b ^ { n } = a$ est unique. 

� Établissons à présent l'existence du réel b dans le cas où $a \in [ 1 , + \infty [ .$ . Considérons l'ensemble $A = \left\{ x \in \mathbb { R } _ { + } ^ { * } \mid x ^ { n } \leqslant a \right\}$ ; cet ensemble est non vide (car par exemple $1 \in A )$ et il est majoré par $a \left( \sin { x } \geqslant 1 \right)$ alors $x \leqslant x ^ { n } \leqslant a$ et si $0 < x < 1$ alors $x \leqslant a \ \mathrm { c a r } \ a \geqslant 1 )$ <sup>'</sup> <sup>•</sup> <sup>{</sup>2<sup>4)</sup> . Il admet donc une borne supeneure b qui vérifie 

$$
\forall x \in A \quad x \leqslant b,\tag{5}
$$

$$
\text { et } \quad \forall \epsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists x _ {\epsilon} \in A \quad b - \epsilon <   x _ {\epsilon}.\tag{6}
$$

Notons que d'après (5) on a nécessairement $b > 0$ 

Trois cas sont envisageables : ou bien $b ^ { n } < a ,$ , ou bien $b ^ { n } > a ,$ , ou bien enfin $b ^ { n } = a$ . Nous allons montrer que les deux premiers cas ne peuvent avoir lieu. Le seul cas possible sera alors le cas où $b ^ { n } = a$ . Nous aurons ainsi démontré l'existence $\mathrm { d } ^ { \prime } \tt u n e$ racine n-ième de a. Pour montrer que les deux premiers cas ne peuvent avoir lieu, raisonnons par l'absurde. 

- Supposons que $b ^ { n } < a$ et considérons un réel $\alpha \in ] 0 , 1 [$ . D'après la formule du binôme, nous avons 

$$
\begin{array}{l l} (b + \alpha) ^ {n} - b ^ {n} & = \sum_ {k = 0} ^ {n} \binom {n} {k}   b ^ {k} \alpha^ {n - k} - b ^ {n} = \sum_ {k = 0} ^ {n - 1} \binom {n} {k}   b ^ {k} \alpha^ {n - k} \\ & \leqslant \alpha \sum_ {k = 0} ^ {n - 1} \binom {n} {k}   b ^ {k} \quad (\text {car} \alpha \in ] 0, 1 [ \Rightarrow \forall i \in \mathbb {N} ^ {*} \alpha^ {i} \leqslant \alpha) \\ & <   \alpha \sum_ {k = 0} ^ {n} \binom {n} {k}   b ^ {k} = \alpha (1 + b) ^ {n}. \end{array}
$$

On en déduit que si l'on choisit $\alpha \in ] 0 , 1 [$ tel que $\alpha < \frac { a - b ^ { n } } { ( 1 + b ) ^ { n } }$ alors 

$$
(b + \alpha) ^ {n} - b ^ {n} <   a - b ^ {n}
$$

et par conséquent $( b + \alpha ) ^ { n } < a .$ C 'est impossible car on aurait alors $b + \alpha$ qui serait un élément de A et qui serait strictement plus grand que la borne supérieure de cet ensemble. C 'est en contradiction avec la condition (5) . Le cas où $b ^ { n } < a$ est donc impossible. 

- Supposons que $b ^ { n } > a .$ . D 'après la proposition 3.4, pour tout élément x de A on a 

$$
b ^ {n} - a \leqslant b ^ {n} - x ^ {n} = (b - x) \sum_ {k = 0} ^ {n - 1} b ^ {k} x ^ {n - 1 - k}.
$$

Par ailleurs , $0 < x ^ { n } \leqslant a < b ^ { n }$ donc $( x / b ) ^ { n } < 1$ et par conséquent on a $0 < x / b < 1$ . Cela implique que l 'on a aussi $0 < x < b$ et donc $0 < x ^ { k } < b ^ { k }$ pour tout $k \in \mathbb { N } ^ { * }$ . On obtient en utilisant ces résultats la relation suivante 

$$
b ^ {n} - a \leqslant (b - x) \sum_ {k = 0} ^ {n - 1} b ^ {k} b ^ {n - 1 - k} = (b - x) \sum_ {k = 0} ^ {n - 1} b ^ {n - 1} \leqslant (b - x) n b ^ {n - 1}.
$$

Autrement dit, pour tout $x \in A$ on $\mathfrak { a } : b - x \geqslant \frac { b ^ { n } - a } { n b ^ { n - 1 } }$ . Posons $\varepsilon = { \frac { b ^ { n } - a } { n b ^ { n - 1 } } }$ ; on peut afirmer d'après ce qui précède que 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in A \quad b - x \geqslant \varepsilon .
$$

Notons que cette assertion est l a négation d e l'assertion (6) . On a donc établit une contradiction. Le cas où $b ^ { n } > a$ est donc lui aussi impossible. Le seul cas possible est le cas où $b ^ { n } = a$ et nous en déduisons l'existence d'une racine n-ième de a pour tout $a \in [ 1 , + \infty [$ 

(2: Pour terminer la démonstration, il faut considérer le cas où $a \in \left] 0 , 1 \right[ .$ . Posons $\alpha = 1 / a$ ; on a $\alpha \in ] 1 , + \infty [$ et d'après la partie précédente de la démonstration, on peut afirmer qu'il existe un unique rée $\beta \in \mathbb { R } _ { + } ^ { * }$ tel que $\beta ^ { n } = \alpha .$ Or 

$$
\beta^ {n} = \alpha \quad \Longleftrightarrow \quad \beta^ {n} = \frac {1}{a} \quad \Longleftrightarrow \quad \frac {1}{\beta^ {n}} = a \quad \Longleftrightarrow \quad \left(\frac {1}{\beta}\right) ^ {n} = a.
$$

On en déduit donc qu'il existe un unique réel $b \in \mathbb { R } _ { + } ^ { * }$ tel que $b ^ { n } = a ,$ ce réel M� $1 / \beta$ D 

EXERCICE 4 En utilisant la formule du binôme de Newton, montrer que pour tout $n \in \mathbb { N } ^ { * }$ on a $1 \leqslant \sqrt [ n ] { n } < 1 + \sqrt { 2 / n }$ 

S EXERCICE 5 oient $a \in \mathbb { R } _ { + } ^ { * }$ et $n \in \mathbb { N } ^ { * }$ ; montrer que ${ \sqrt [ n ] { \frac { 1 } { a } } } = { \frac { 1 } { \sqrt [ n ] { a } } } .$ 

## 3.2.4 Propriétés fondamentales

La proposition suivante sera utilisée à de nombreuses reprises dans la suite du cours. Elle indique que pour montrer qu 'un réel est nul , il sufit de montrer qu'on peut le rendre, en valeur absolue, plus petit que n'importe quel réel strictement positif. 

<sub>PROPOSITION</sub> <sub>3.12</sub> Soit <sub>x</sub> un réel<sub>.</sub> 

$$
\left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad | x | \leqslant \varepsilon\right) \quad \Longrightarrow \quad x = 0.
$$

<sup>.</sup> R <sup>.</sup> Démonstrat10n a.isonnons par l ' a sur e . b d <25> S upposons l'assertion fausse, ( 6) c'est-à-dire supposons que 

$$
\left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad | x | \leqslant \varepsilon\right) \text {et} x \neq 0.
$$

Puisque x est non nul, le réel $\begin{array} { r } { \eta = \frac { 1 } { 2 } \left| x \right| } \end{array}$ est strictement positif e t vérifie $| x | > \eta$ Cela contredit l'hypothèse $\begin{array} { r l } { ( \forall \varepsilon \in \bar { \mathbb { R } } _ { + } ^ { * } } & { { } | x | \leqslant \varepsilon ) } \end{array}$ . On en déduit que l'assertion énoncée dans la proposition est vraie. D 

DÉFINITION 3.8 <sup>On</sup> <sup>dit</sup> $q u ' u n$ sous- ensemble A de � est dense dans � si 

$$
\forall (x, y) \in \mathbb {R} ^ {2} \quad \left(x <   y \implies \exists a \in A x <   a <   y\right).
$$

## Remarques

1 . Dire que A est dense dans � signifie qu 'entre 2 réels distincts il y a touj ours (au moins) un élément de A. 

qu'un sous-ensemble A de � n'est pas dense dans � si 

$$
\exists (x, y) \in \mathbb {R} ^ {2} \quad (x <   y) \quad \text { et } \quad (\forall a \in A \quad (x \geqslant a \text {   ou   } y \leqslant a)).
$$

Exemple L'ensemble des entiers relatifs Z n'est pas dense dans � : pour $x = \pi$ et $\begin{array} { r } { y = \frac { 7 } { 2 } } \end{array}$ <sub>'</sub> on a pour tout $m \in \mathbb { Z } : m \leqslant \pi$ ou $\begin{array} { r } { m \geqslant \frac { 7 } { 2 } } \end{array}$ 

La proposition suivante indique que Q est dense dans R Cela signifie qu'entre deux nombres réels quelconques, il existe toujours un nombre rationnel. Il en existe même une infinité (dénombrable) comme on l'établira à la proposition 

<sub>PROPOSITION</sub> <sub>3.1 3</sub> L 'ensemble Q des nombres rationnels est dense dans l 'ensemble � des réels. 

Démonstration Soit $( x , y ) \in \mathbb { R } ^ { 2 }$ tel que $x < y$ . On utilise la propriété $\mathbf { d } ^ { \prime } \mathbf { A r } \mathbf { . }$ <sup>•</sup> <sup>'</sup> <sup>(</sup>2<sup>7)</sup> chunede en prenant $\varepsilon = y - x$ <sup>•</sup> (on a bien $\varepsilon > 0 )$ : 

$$
\forall \alpha \in \mathbb {R} _ {+} ^ {*} \quad \exists n _ {\alpha} \in \mathbb {N} ^ {*} \qquad n _ {\alpha} (y - x) > \alpha .
$$

En choisissant de prendre $\alpha = 1$ , on établit l'existence d 'un entier $n _ { 1 } \in \mathbb { N } ^ { * }$ tel que $n _ { 1 } ( y - x ) > 1$ . On a donc $y - x > { \frac { 1 } { n _ { 1 } } } { \mathrm { ~ c } } ^ { \prime } { \mathrm { e s t - a - d i r e ~ } } y > { \frac { n _ { 1 } x + 1 } { n _ { 1 } } }$ 

P osons $a = { \frac { E ( n _ { 1 } x ) + 1 } { n _ { 1 } } }$ · 1 t 1 · ; i es c air que $a \in \mathbb { Q }$ E · 1· 1 <sup>,</sup> ' d n ut1 isant es propnetes e la partie entière, voir la proposition 3 . 1 0 , on obtient 

$$
a > \frac {(n _ {1} x - 1) + 1}{n _ {1}} = x \quad \mathrm{et} \quad a \leqslant \frac {n _ {1} x + 1}{n _ {1}} = x + \frac {1}{n _ {1}} <   y.
$$

On a ainsi montré que pour tout couple $( x , y ) \in \mathbb { R } ^ { 2 }$ tel que $x < y$ , il existe un rationnel a vérifiant $x < a < y$ ce qui permet de conclure que Q est dense �m lR. D 

Remarque On peut montrer que l'ensemble lR \ Q des irrationnels est lui auss dense dans R 

PROPOSITION 3.14 <sup>Soient</sup> $( x , y ) \in \mathbb { R } ^ { 2 }$ avec $x \ : < y$ et A un sous- ensemble de R Si A est dense dans lR alors il existe une suite $( a _ { n } ) _ { n \in \mathbb { N } }$ d 'éléments de A, 

$$
\forall n \in \mathbb {N} \qquad x <   a _ {n} <   y.
$$

Démonstration On raisonne par récurrence. Puisque A est dense dans IR, d'après la définition 3.8, il existe $a _ { 0 } \in A$ tel que $x < a _ { 0 } < y$ . Supposons, c'est notre hypothèse de récurrence, que pour un entier k fixé, il existe $a _ { k } \in A$ tel que $x < a _ { k } < y .$ . Comme A est dense dans lR et que y et $a _ { k }$ sont deux réels , il existe $a _ { k + 1 } \in A$ tel que $a _ { k } < a _ { k + 1 } < y .$ On a ainsi prouvé l'existence d'une suite $( a _ { n } ) _ { n \in \mathbb { N } }$ d'éléments de A , strictement croissante telle que pour tout $n \in \mathbb { N }$ , $x < a _ { n } < y .$ Sur le même principe, il est aisé de construire une suite strictement décroissante en privilégiant cette fois-ci x et $a _ { k }$ D 

<sub>PROPOSITION</sub> <sub>3.1 5</sub> Si A est un sous- ensemble de lR dense dans lR alors pour tout réel <sub>x,</sub> il existe une suite $( a _ { n } ) _ { n \in \mathbb { N } }$ d 'éléments de A qui converge vers <sub>x .</sub> 

Démonstration Supposons que A est dense dans lR : pour tous réels x, y avec $x < y ,$ il existe un élément a de A tel que $x < a < y .$ Par conséquent , pour tout $n \in \mathbb { N } ^ { * }$ , on peut trouver un élément $a _ { n }$ de A vérifiant $x < a _ { n } < x + 1 / n$ $( a _ { n } ) _ { n \in \mathbb { N } }$ ainsi construite converge vers x . D 

## 3.3 Topologie de la droite réelle

Nous présentons dans cette partie quelques notions de topologie de la droite réelle utiles par la suite. Il s'agit également d'une introduction élémentaire aux notions de topologie qui seront abordées de manière plus détaillées dans le cadre des espaces métriques au chapitre 7 du Cours de deuxième année . 

## 3.3.1 Intervalles

DÉFINITION 3.9 On appelle intervalle de R tout sous-ensemble I de R tel que $\forall (\alpha, \beta, \gamma) \in \mathbb{R}^3 \quad ((\alpha \in I \quad et \quad \beta \in I \quad et \quad \alpha \leqslant \gamma \leqslant \beta) \Longrightarrow \gamma \in I)$ . 

Autrement dit , un intervalle est défini comme un ensemble où tout réel compri entre deux réels de l'ensemble appartient à l'ensemble. 

Soit $( a , b ) \in \mathbb { R } ^ { 2 } , a < b .$ . On définit les intervalles d'extrémités a et b suivants, 

$[a,b]\quad = \quad \{x\in \mathbb{R}\mid a\leqslant x\text{et} x\leqslant b\}$ , appelé intervalle fermé $[a,b]$ $]a,b[\quad = \quad \{x\in \mathbb{R}\mid a <   x\text{et} x <   b\}$ , appelé intervalle ouvert $]a,b[$ 

et 

$$
\begin{array}{r c l} {[ a, b [} & = & \{x \in \mathbb {R} \mid a \leqslant x \text {et} x <   b \}, \\ ] a, b ] & = & \{x \in \mathbb {R} \mid a <   x \text {et} x \leqslant b \}. \end{array}
$$

On appelle centre de chacun de ces intervalles le rée $\begin{array} { r } { x = \frac { 1 } { 2 } ( a + b ) } \end{array}$ 

On définit aussi les intervalles non bornés suivants, 

$$
[ a, + \infty [ = \{x \in \mathbb {R} | a \leqslant x \}, ] a, + \infty [ = \{x \in \mathbb {R} | a <   x \},
$$

$$
] - \infty , b [ = \{x \in \mathbb {R} \mid x <   b \}, ] - \infty , b ] = \{x \in \mathbb {R} \mid x \leqslant b \}.
$$

## 3.3.2 Ensemble ouvert et ensemble fermé

DÉFINITION 3.10 (Voisinage)
On dit que le sous-ensemble V de R est un voisinage du réel $x_{0}$ si V contient un intervalle ouvert de centre $^{(30)}x_{0}$ , autrement dit, si 

$$
\exists (a, b) \in \mathbb {R} ^ {2} \qquad \Big (a <   b e t x _ {0} = \frac {1}{2} (a + b) e t ] a, b [ \subset \mathcal {V} \Big).
$$

## Exemples

1 . Les intervalles ] - 1 , 1] et [ - 1 , �] sont des voisinages de O. La condition de la définition 3 . 1 0 est en particulier satisfaite avec $\textstyle { a = { \frac { 1 } { 4 } } }$ et $b = - a$ 

2 . Les intervalles J O , 1] , [O , 1 ] et [2, 3] ne sont pas des voisinages de O . Très clairement , il n'existe pas d'intervalle ouvert de centre 0 qui soit inclus dans ces ensembles. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/c114d3f87feef8546c3bb57c388f8ac0eae171e085383e59e384c252f3899f68.jpg)



Fig. 4 Illustration de la situation décrite à la définition 3 . 1 0 .


3 . L'ensemble { l } U] 2 , 3 [ n 'est pas u n voisinage d e 1 mais c'est u n voisinage de $\frac { 5 } { 2 }$ (la condition de la définition 3 . 1 0 est en particulier satisfaite avec $a = 2$ et $\bar { b ( \mathbf { \xi } ) } = 3 . )$ 

Remarque O n dit que le sous-ensemble V d e IR est u n voisinage à gauche du réel $x _ { 0 }$ si V contient un intervalle de la forme $] a , x _ { 0 } ]$ autrement dit s $\exists a \in \mathbb { R } \quad \left| a , x _ { 0 } \right| \subset \mathcal { V }$ . De même, on dit que le sous-ensemble V de IR est un voisinage droite du réel $\scriptstyle x _ { 0 }$ si V contient un intervalle de la forme $[ x _ { 0 } , b [$ autrement dit s i $\exists b \in \mathbb { R } \quad [ x _ { 0 } , b [ \subset \mathcal { V }$ 

```txt
DÉFINITION 3.11 (Ensemble ouvert, ensemble fermé)
✗ Un sous-ensemble O non vide de R est qualifié d'ensemble ouvert si pour tout élément x de O il existe un intervalle ouvert de centre x inclus dans O, autrement dit, un sous-ensemble O est ouvert s'il est voisinage de chacun de ses points.
✗ Un sous-ensemble F de R est appelé ensemble fermé si son complémentaire dans R est ouvert. 
```

## Exemples

1 . Tout intervalle ouvert $| a , b |$ avec $a < b$ est un ensemble ouvert de R En efet, soit $x \in ] a , b [$ et d = min $\left\{ { \textstyle { \frac { 1 } { 2 } } } ( \dot { x } - a ) , { \textstyle { \frac { 1 } { 2 } } } ( b - x ) \right\}$ . L'intervalle ouvert $] x - d , x + d [$ est inclus dans $| a , b |$ et admet x pour centre. 

2. L'ensemble Q des nombres rationnels n'est ni ouvert , ni fermé dans R En efet , considérons un rationnel $x ;$ si Q était un ensemble ouvert , il existerait un intervalle ouvert $| a , b |$ (où $a < b )$ de centre x inclus dans Q. Comme l'ensemble des nombres irrationnels $\mathbb { R } \setminus \mathbb { Q }$ est dense dans il existe au moins un nombre irrationnel entre a et $b ,$ ce qui revient à dire que l'intervalle $| a , b |$ n 'est pas inclus dans $\mathbb { Q } .$ . On a donc une contradiction. Par ailleurs, montrer que $\mathbb { Q }$ est fermé revient à montrer que son complémentaire IR \ Q est ouvert. Un raisonnement analogue au précédent utilisant le fait que $\mathbb { Q }$ est dense dans IR permet d'établir que ce $\mathrm { n ^ { \prime } e s t }$ pas le cas . 

3. Pour tout réel $^ { a , }$ l 'intervalle $\textstyle | a , + \infty |$ est un ouvert de IR car quel que soit $x \in ] a , + \infty [$ , l'intervalle $] x - \delta , x + \delta [$ où $\begin{array} { r } { \dot { \delta } = \frac { 1 } { 2 } ( { \boldsymbol x } - { \boldsymbol a } ) } \end{array}$ est un intervalle ouvert de centre inclus dans $\textstyle | a , + \infty [ .$ . Son complémentaire $\textstyle { \big ] } - \infty , a ]$ est donc un fermé de R De même, on montre que l'intervalle $\big | - \infty , a \big |$ est un ouvert. 

4. L'ensemble R est un ouvert . En efet quel que soit le réel x l 'intervalle ] x - 1 , x + 1 [ est un intervalle ouvert de centre x inclus dans R 

## Remarques

1 . Par convention, l'ensemble vide est un ouvert de R Son complémentaire qui est R est donc un fermé. Nous avons vu que R est un ensemble ouvert ; son complémentaire qui est l'ensemble vide est donc un fermé. On retiendra que l'ensemble vide et R sont à la fois des ouverts et des fermés. Ce sont les seuls à posséder cette propriété. 

2 . Un ensemble peut n'être ni ouvert ni fermé (c'est le cas par exemple de l'intervalle ] - 3, 3] ou de Q) . Contrairement à son sens dans le langage courant, fermé n'est pas le contraire d'ouvert . 

3 . Un sous-ensemble de R qui est fermé et borné est qualifié d'ensemble com pact. 

PROPOSITION 3.16 (Union et intersection d'ouverts ou de fermés) vert. L 'intersection d 'un nombre fini d 'ensembles ouverts est un ensemble ouvert. 

)< L 'intersection d 'un nombre quelconque d 'ensembles fermés est un ensemble fermé. L 'union d 'un nombre fini d 'ensembles fermés est un ensemble fermé. 

Démonstration Ce résultat est admis. Ces propriétés sont démontrées dans le cas plus général d'un espace métrique dans le Cours de deuxième année page 375 . La seconde partie de la proposition concernant les ensembles fermés s 'obtient à partir de la première partie de la proposition en utilisant les lois de Morgan, voir la proposition 2.3, page 30. D 

## Exemples

1 . Le complémentaire dans R de l 'intervalle [a, b] est un ensemble ouvert puis qu'il est la réunion des intervalles ouverts ] - o, a [ et ] b , +o [ . On en déduit qu'un intervalle fermé de R est fermé dans R ce qui explique la terminologie employée. 

2 . Les ensembles N et Z sont des fermés de R car leur complémentaire dans R est une réunion d'intervalles ouverts : $\complement \mathbb { N } = \bigcup | n , n + 1 [ \mathrm { ~ e t } \complement \mathbb { Z } = \bigcup | n , n + 1 [ .$ nEN nEZ 

## 3.3.3 Intérieur et adhérence d'un ensemble

<sub>3.12</sub> Soit A un sous- ensemble non vide de et x0 un réel. On dit que xo est un point intérieur à A si A est un voisinage de x0 . L 'ensemble des points intérieurs à A est noté A et est appelé intérieur de A . 

## Exemples

1 . Le réel 0 est intérieur à ] - 1 , 1] mais n 'est pas intérieur à ] O , 1] ni à [O, 1] . 

2 . L'intérieur de Q est l'ensemble vide. En efet , si un réel $x _ { 0 }$ était intérieur à Q alors Q serait voisinage de x0 . D 'après la définition 3 . 1 0 , il existerait deux réels a et b avec $a < b$ et ${ \frac { 1 } { 2 } } ( a + b ) = x _ { 0 }$ tels que $\textstyle | a , b [ \subset \mathbb { Q }$ . Cela est impossible car � \ Q étant dense dans � il existe au moins un nombre irrationnel entre a et b ce qui implique que $\textstyle | a , b [ \neq \mathbb { Q }$ 

## Remarques

1 . L'intérieur d'un sous-ense!1ble non vide A de � est le plus grand ouvert contenu dans A. On a donc ${ \overset { o } { A } } \subset A$ 

2 . L'intérieur d 'un intervalle d'extrémités a e t b est l 'intervalle ouvert ] a , b[. 

DÉFINITION 3.13 (Adhérence)
Soit A un sous-ensemble non vide de R et $x_{0}$ un réel.
✗ On dit que $x_{0}$ est un point adhérent à A si tout intervalle ouvert de centre $x_{0}$ contient au moins un élément de A. L'ensemble des points adhérents à A est noté $\overline{A}$ et est appelé adhérence de A.
✗ On dit que $x_{0}$ est un point d'accumulation de A si tout intervalle ouvert de centre $x_{0}$ contient au moins un élément de A autre que $x_{0}$ . 

De manière équivalente, $x _ { 0 }$ est un point adhérent à A si tout voisinage de x0 contient au moins un élément de A et $x _ { 0 }$ est un point d'accumulation de A si tout voisinage de $x _ { 0 }$ contient au moins un élément de A autre que x0 . 

## Exemples

1 . Soit $A = \left| 1 , 2 \right| \cup \{ 3 \}$ . Le réel 1 est un point d'accumulation de A et un point adhérent de A. Le réel 1 n'appartient pas à A. Le réel 2 est un point d'accumulation de A et un point adhérent de A. Le réel 2 appartient à A Le réel 3 est un point adhérent mais n'est pas un point d'accumulation. Le réel 3 appartient à A. Le réel 3/2 est un point d'accumulation de A et un point adhérent de A. Il appartient à A. 

2. Puisque Q est dense dans � tout réel est un point d'accumulation et un point d'adhérence de Q. L'adhérence de Q est donc l'ensemble R 

## Remarques

1 . Un point d'accumulation de A est un point adhérent de A mais la réciproque est fausse. 

2. Un point adhérent à l'ensemble A qui n'est pas un point d'accumulation est appelé un point isolé. 

3. L'adhérence de A est le plus petit ensemble fermé contenant A. On a donc $A \subset { \overline { { A } } }$ 

4. Si A est un ensemble borné dans R, $M = \operatorname { s u p } _ { \mathbb { R } } ( A )$ et $m = \operatorname { i n f } _ { \mathbb { R } } ( A )$ sont deux points d'adhérence de A. 

5 . L'adhérence d'un intervalle d 'extrémités a et b est l'intervalle fermé [a, b] . 

## 3.3.4 La droite numérique achevée

L'ensemble R n'a ni plus grand, ni plus petit élément . On lui adjoint 2 élé- ${ \overline { { \mathbb { R } } } } .$ $\overline { { \mathbb { R } } } = \mathbb { R } \cup \{ + \infty , - \infty \}$ 

On prolonge à $\overline { { \mathbb { R } } }$ la relation d'ordre total définie sur R en posant 

$$
\forall x \in \mathbb {R} - \infty <   x <   + \infty .
$$

On prolonge partiellement à $\overline { { \mathbb { R } } }$ la structure algébrique de R en posant 

$$
\begin{array}{r c l r c l} x + (+ \infty) & = & + \infty & & \forall x \in \mathbb {R} \cup \{+ \infty \} \\ x + (- \infty) & = & - \infty & & \forall x \in \mathbb {R} \cup \{- \infty \} \\ x \times (+ \infty) & = & + \infty & & \forall x \in \mathbb {R} _ {+} ^ {*} \cup \{+ \infty \} \\ x \times (- \infty) & = & - \infty & & \forall x \in \mathbb {R} _ {+} ^ {*} \cup \{+ \infty \} \end{array}
$$

c33J mais i l $\boldsymbol { \mathrm { n ^ { \prime } } }$ est pas possible d e définir 

$$
(+ \infty) + (- \infty), \qquad 0 \times (+ \infty), \qquad 0 \times (- \infty),
$$

<sub>d</sub> ' ' <sub>e</sub> <sub>mamere</sub> <sub>a</sub> <sub>ce</sub> <sub>que</sub> $\overline { { \mathbb { R } } }$ d ev1enne un anneau ( 3 ) 

DÉFINITION 3.14 (Voisinage de l'infini) On appelle voisinage de <sub>+o</sub> (resp . <sub>-o)</sub> tout sous- ensemble de $\overline { { \mathbb { R } } }$ contenant un intervalle de $\overline { { \mathbb { R } } }$ de la forme <sub>]a,</sub> <sub>+o]</sub> (resp. <sub>[ - o ,</sub> <sub>a [)</sub> où 

$$
] a, + \infty ] = ] a, + \infty [ \cup \{+ \infty \} \qquad e t \quad [ - \infty , a [ = ] - \infty , a [ \cup \{- \infty \}.
$$

S i A est u n sous-ensemble de $\overline { { \mathbb { R } } }$ , o n dit que $x _ { 0 } \in \overline { { \mathbb { R } } }$ est adhérent à A dans $\overline { { \mathbb { R } } }$ si tout voisinage de $x _ { 0 }$ contient au moins un point de A. 

## 3.4 Exercices de synthèse

<sub>EXERCICE</sub> 6 Soient $( a , b ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R } _ { + } ^ { * }$ tel que $a \leqslant b$ et 

$$
A = \left\{\frac {1}{m a} + \frac {1}{n b} \mid m, n \in \mathbb {N} ^ {*} \right\}.
$$

1 - <sup>Montrer</sup> <sup>que</sup> A <sup>possède</sup> <sup>un</sup> <sup>plus</sup> <sup>grand</sup> <sup>élément</sup> <sup>et</sup> <sup>que</sup> A <sup>est</sup> <sup>minoré</sup> 

2 - Montrer, en utilisant la propriété d 'Archimède, que <sub>A</sub> admet <sub>0</sub> pour born inférieure. 

3 <sub>-</sub> Montrer que $\forall k \in \mathbb { N } ^ { * }$ les réels $\scriptstyle { \frac { 1 } { k a } }$ et $\scriptstyle { \frac { 1 } { k b } }$ sont des points d 'accumulation de <sub>A .</sub> 

<sub>EXERCICE</sub> <sub>7</sub> O n appelle nombre dyadique tout nombre rationnel d e l a forme $m / 2 ^ { n }$ où $m \in \mathbb { Z }$ et $n \in \mathbb { N } .$ <sub>.</sub> Montrer en utilisant la propriété d 'Archimède que l 'ensemble des nombres dyadiques 

$$
\mathbb {D} = \left\{\frac {m}{2 ^ {n}} \mid m \in \mathbb {Z}, n \in \mathbb {N} \right\}
$$

est dense dans R On pourra également montrer que l 'ensemble des nombres décimaux est dense dans R 

EXERCICE 8 <sup>Soit</sup> f <sup>une</sup> <sup>application</sup> <sup>définie</sup> <sup>sur</sup> 1R'. <sup>telle</sup> <sup>que</sup> $f ( 1 ) = 1$ et 

i) $\forall x \neq 0 \quad \left( f ( x ) \neq 0 \ e t \ f \left( 1 / x \right) = 1 / f ( x ) \right)$ 

ii) $\forall ( x , y ) \in \mathbb { R } ^ { 2 } \quad f ( x + y ) = f ( x ) + f ( y ) .$ 

1 - <sup>Montrer</sup> <sup>que</sup> $f ( 0 ) = 0$ puis que <sub>f</sub> est impaire. 

2 - Montrer que pour tout $n \in \mathbb { N }$ on a $f ( n ) = n$ . En déduire que pour tout $x \in \mathbb { Q }$ , on a $f ( x ) = x$ 

3 Vérifier que pour tout réel <sub>x,</sub> $f ( x ^ { 2 } ) = f ( x ) ^ { 2 }$ (on pourra calculer $\scriptstyle f ( { \frac { 1 } { x ( 1 - x ) } } )$ de deux manières diférentes) . En déduire que <sub>f</sub> est croissante. 

4 - En utilisant la densité de Q dans IR'., prouver finalement que l 'application <sub>f</sub> est l 'application identité 

Cet exercice illustre bien comment certaines relations sur les réels (ici la propriété $f ( x ) = x$ pour tout $x \in \mathbb { R } )$ peuvent être démontrées en ayant recours à la densité de Q dans R On commence par établir que la propriété est vraie pour les entiers naturels ce qui peut être fait, par exemple, par récurence. On l 'étend ensuite aux entiers relatifs en ayant recours à une propriété de parité. Le fait que tou t nombre rationnel s 'écrit comme quotient de deux entiers relatifs est ensuite utilisé pour établir la relation pour tous les rationnels. Enfin, la densité de Q dans lR'. est exploitée pour établir la propriété dans le cas de tous les réels. 

## 3.5 Solution des exercices

## Solution de l'exercice 1

Vérifions par récurrence que l'on a bien 

$$
\sum_ {k = 1} ^ {n} k ^ {2} = \frac {n (n + 1) (2 n + 1)}{6}.
$$

Pour $n = 1$ la relat10n est vraie : ${ \frac { n ( n + 1 ) ( 2 n + 1 ) } { 6 } } = 1 = 1 ^ { 2 } .$ 

Supposons maintenant que la relation soit vraie pour un entier n donné, autrement dit supposons que 

$$
\sum_ {k = 1} ^ {n} k ^ {2} = \frac {n (n + 1) (2 n + 1)}{6}
$$

et montrons que l a relation est vraie pour l'entier suivant , autrement dit mon trons que 

$$
\sum_ {k = 1} ^ {n + 1} k ^ {2} = \frac {(n + 1) (n + 2) (2 n + 3)}{6}.
$$

On a 

$$
\begin{array}{r l} \sum_ {k = 1} ^ {n + 1} k ^ {2} & = (n + 1) ^ {2} + \sum_ {k = 1} ^ {n} k ^ {2} = (n + 1) ^ {2} + \frac {n (n + 1) (2 n + 1)}{6} \\ & = \frac {6 (n + 1) ^ {2} + n (n + 1) (2 n + 1)}{6} = \frac {(n + 1) (n + 2) (2 n + 3)}{6}. \end{array}
$$

Les autres raisonnements par récurrence sont à rédiger sur le même modèle, comme cela a été fait en page 20. 

## Solution de l'exercice 2

Soient $( x _ { 1 } , \ldots , x _ { n } ) \in \mathbb { R } ^ { n }$ et $( y _ { 1 } , \dots , y _ { n } ) \in \mathbb { R } ^ { n }$ . Démontrer l'inégalité de Min kowski revient à démontrer que 

$$
\sum_ {i = 1} ^ {n} (x _ {i} + y _ {i}) ^ {2} \leqslant \left(\sqrt {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} + \sqrt {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}}\right) ^ {2}.
$$

On a 

$$
\sum_ {i = 1} ^ {n} (x _ {i} + y _ {i}) ^ {2} = \sum_ {i = 1} ^ {n} x _ {i} ^ {2} + \sum_ {i = 1} ^ {n} y _ {i} ^ {2} + 2 \sum_ {i = 1} ^ {n} x _ {i} y _ {i}.
$$

et d'après l'inégalité de Cauchy-Schwar ${ \bf \delta z , }$ 

$$
\sum_ {i = 1} ^ {n} x _ {i} y _ {i} \leqslant \sqrt {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} \sqrt {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}}
$$

Par conséquent , 

$$
\begin{array}{r c l} \sum_ {i = 1} ^ {n} (x _ {i} + y _ {i}) ^ {2} & \leqslant & \sum_ {i = 1} ^ {n} x _ {i} ^ {2} + 2 \sqrt {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} \sqrt {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}} + \sum_ {i = 1} ^ {n} y _ {i} ^ {2} \\ & = & \left(\sqrt {\sum_ {i = 1} ^ {n} x _ {i} ^ {2}} + \sqrt {\sum_ {i = 1} ^ {n} y _ {i} ^ {2}}\right) ^ {2}. \end{array}
$$

L'inégalité de Minkowski est. démontrée. 

## Solution de l'exercice 3

Soient x et y deux réels. Deux cas sont possibles : ou bien $x \leqslant y$ ou bien $x > y$ 

- Si $x \leqslant y$ alors d'une part max $\{ x , y \} = y$ e t d'autre part $| x - y | = y - x$ donc ${ \begin{array} { r } { { \frac { 1 } { 2 } } ( x + y + | x - y | ) = y . } \end{array} }$ 

$- \ \mathrm { S i } \ x > y$ alors d'une part max $\{ x , y \} = x$ et d'autre part $| x - y | = x - y$ donc ${ \begin{array} { r } { { \frac { 1 } { 2 } } ( x + y + | x - y | ) = x . } \end{array} }$ 

Dans les deux cas, on a 

$$
\max \{x, y \} = \frac {1}{2} (x + y + | x - y |).
$$

Cette égalité est donc vraie pour tous réels x, y. On procède selon le même principe pour établir la seconde relation. 

## Solution de l'exercice 4

En utilisant la formule du binôme (voir la proposition 3 . 3 , p . 1 03) , on obtient pour tout $n \in \mathbb { N } ^ { * }$ , 

$$
\begin{array}{r c l} \left(1 + \sqrt {\frac {2}{n}}\right) ^ {n} & = & \sum_ {k = 0} ^ {n} \binom {n} {k} \left(\sqrt {\frac {2}{n}}\right) ^ {k} \\ & = & 1 + \underbrace {n \sqrt {\frac {2}{n}}} _ {> 0} + \frac {n !}{2 (n - 2) !} \frac {2}{n} + \sum_ {k = 3} ^ {n} \underbrace {\binom {n} {k} \left(\sqrt {\frac {2}{n}}\right) ^ {k}} _ {> 0} \\ & > & 1 + \frac {n !}{2 (n - 2) !} \frac {2}{n} = n. \end{array}
$$

On en déduit que $\sqrt [ n ] { n } < 1 + \sqrt { 2 / n }$ <sub>-</sub> Par ailleurs, 

$$
\sqrt [ n ]{n} \geqslant 1 \quad \Longleftrightarrow \quad n \geqslant (1) ^ {n} \quad \Longleftrightarrow \quad n \geqslant 1.
$$

On a donc démontré que pour tout $n \in \mathbb { N } ^ { * }$ on a $1 \leqslant \sqrt [ n ] { n } < 1 + \sqrt { 2 / n } .$ On peut illustrer avec MAPLE la propriété démontrée 

> N : =40 : E 1 : = [ [n , n- ( 1 /n) ] $n= 1 . . N] : 

> plot ( [E1 , E2] , style=point , symbol= [cross , diamond] ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/3472206accb8e8473da49a48dbe36d3a977dd8729d34429b9ba9416f41d046c5.jpg)


## Solution de l'exercice 5

Soit $a \in \mathbb { R } _ { + } ^ { * }$ . Le réel $1 / a$ est strictement positif, donc d'après la proposition 3 . 1 1 , il existe u n unique $\beta \in \mathbb { R } _ { + } ^ { * }$ tel que $\beta ^ { n } = 1 / a$ et par définition $\beta = \textstyle { \sqrt [ n ] { 1 / a } } .$ . O n a $( 1 / \beta ) ^ { n } = a$ et par conséquent $1 / \beta$ est la racine n-ième de a (celle-ci est unique) . Finalement, on a $\beta = \textstyle { \sqrt [ n ] { \frac { 1 } { a } } } \operatorname { e t } { \frac { 1 } { \beta } } = \textstyle { \sqrt [ n ] { a } }$ et par conséquent $\textstyle { \sqrt [ n ] { \frac { 1 } { a } } } = { \frac { 1 } { \sqrt [ n ] { a } } }$ 

## Solution de l'exercice 6

1 - Notons $\begin{array} { r } { a _ { m n } = \frac { 1 } { m a } + \frac { 1 } { n b } } \end{array}$ un élément de A. Il est clair que 

$$
0 <   a _ {m n} \leqslant \frac {1}{a} + \frac {1}{b}.
$$

L'ensemble A est donc minoré par 0 et admet pour plus grand élément a1 1 . 2 - Tout élément de A est strictement positif. Pour montrer que 0 est borne 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \alpha \in A \quad \alpha - \varepsilon <   0.
$$

<36> D'après la propriété d'Archimède 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in \mathbb {R} _ {+} ^ {*} \quad \exists n \in \mathbb {N} ^ {*} \cdot n \varepsilon > x.\tag{7}
$$

Pour $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé prenons $\begin{array} { r } { x = \frac { 1 } { a } + \frac { 1 } { b } } \end{array}$ ; on obtient l'existence d 'un entier naturel non nul n tel que 

$$
\frac {1}{a} + \frac {1}{b} <   n \varepsilon ,
$$

autrement dit, tel que 

$$
\frac {1}{n a} + \frac {1}{n b} - \varepsilon <   0.
$$

Comme $\begin{array} { r } { a _ { n n } = \frac { 1 } { n a } + \frac { 1 } { n b } } \end{array}$ est élément de A, on en conclut que 0 est bien la borne inférieure de A. 

3 - Soient e et d deux réels tels que $\begin{array} { r } { a _ { k } = \frac { 1 } { k a } } \end{array}$ appartienne à l 'intervalle $| c , d [ .$ . On veut montrer que cet intervalle contient un point de A. Soit e le réel strictement positif défini par 

$$
\varepsilon = \min \left\{\frac {1}{k a} - c, d - \frac {1}{k a} \right\}.
$$

$$
\begin{array}{c c c} c & a _ {k} = \frac {1}{k a} & d \\ \hline & \varepsilon \end{array}
$$

Fig. 5 Illustration de la situation considérée 

D'après la propriété d'Archimède (on prend $\begin{array} { r } { x = \frac { 1 } { b } } \end{array}$ dans la relation 7) , il existe $n \in \mathbb { N } ^ { * }$ tel que $\begin{array} { r } { \frac { 1 } { b } < n \varepsilon } \end{array}$ . On a donc 

$$
0 <   \frac {1}{n b} <   \varepsilon = \min \left\{\frac {1}{k a} - c, d - \frac {1}{k a} \right\}
$$

et on en déduit , voir la figure 5 , que 

$$
0 <   \frac {1}{k a} + \frac {1}{n b} <   \frac {1}{k a} + \varepsilon <   d
$$

et que 

$$
\frac {1}{k a} + \frac {1}{n b} > \frac {1}{k a} - \frac {1}{n b} > \frac {1}{k a} - \varepsilon > c.
$$

Ainsi $a _ { k n }$ appartient à $\displaystyle | c ,$ d[ et à A. Le réel $\scriptstyle { \frac { 1 } { k a } }$ est donc bien un point d'accumulation de A. Sur le même principe on vérifie que $\frac { 1 } { k b }$ est aussi un point d'accumulation de A. 

## Solution de l'exercice 7

Soient x et y deux réels tels que $x < y .$ . Pour montrer que lDJ est dense dans IR montrons que l'on peut trouver un nombre dyadique d tel que $x \textless d < y$ (37> Posons $\varepsilon = y - x$ . D'après la propriété d'Archimède 

$$
\exists n \in \mathbb {N} ^ {*} \quad n \varepsilon > 1.
$$

Par ailleurs, on vérifie facilement par récurrence que pour tout entier k on a $2 ^ { k } > k .$ On en déduit que 

$$
0 <   \frac {1}{2 ^ {n}} <   \frac {1}{n} <   \varepsilon .
$$

Posons $m = E ( 2 ^ { n } x ) + 1$ et considérons le nombre dyadique $\begin{array} { r } { d = \frac { m } { 2 ^ { n } } } \end{array}$ . Vérifions que l'on a bien $x < d < y .$ d'une part 

$$
d = \frac {m}{2 ^ {n}} = \frac {E (2 ^ {n} x) + 1}{2 ^ {n}} > \frac {2 ^ {n} x}{2 ^ {n}} = x
$$

et $\mathrm { d } '$ autre part 

$$
d = \frac {m}{2 ^ {n}} = \frac {E (2 ^ {n} x) + 1}{2 ^ {n}} <   \frac {2 ^ {n} x + 1}{2 ^ {n}} = x + \frac {1}{2 ^ {n}} <   x + \varepsilon = y.
$$

L'ensemble des nombres dyadiques est donc dense dans R 

Un raisonnement en tout point identique où l'entier 2 est remplacé par 1 0 permet d'établir que l'ensemble des nombres décimaux est dense dans fi;. 

## Solution de l'exercice 8

1 - Pour tout réel $x ,$ on a d'après la relation ii , 

$$
f (x + 0) = f (x) + f (0).
$$

On en déduit que $f ( 0 ) = f ( x + 0 ) - f ( x ) = 0 .$ . On a aussi, 

$$
f (0) = f (- x + x) = f (- x) + f (x).
$$

On en déduit que $f ( - x ) = - f ( x )$ , autrement dit que la fonction f est impaire 2 - L'assertion « pour tout $n \in \mathbb { N } f ( n ) = n \ \ast$ se vérifie par récurrence. On vient d'établir que $f ( 0 ) = 0$ ; elle est donc vraie pour $n = 0$ . Supposons-la vraie pour un entier n fixé. On a alors, en utilisant la relation ii et l'hypothèse de récurrence, 

$$
f (n + 1) = f (n) + f (1) = f (n) + 1 = n + 1.
$$

D 'après la relation $^ { i , }$ ceci implique que pour tout $p \in \mathbb { N } ^ { * }$ , 

$$
f (1 / p) = \frac {1}{f (p)} = \frac {1}{p}.
$$

Tout rationnel strictement positif x s 'écrit sous la forme $x = n / p$ avec $n \in \mathbb { N } ^ { * }$ et $p \in \mathbb { N } ^ { * }$ . L'assertion « pour tout $( n , p ) \in \mathbb { N } ^ { * } \times \mathbb { N } ^ { * } \ f ( n / p ) = n / p \ \gg$ se vérifie par récurrence sur n. Pour $n = 1$ la relation vient d'être démontrée. Si l'on suppose la relation vraie pour un entier n fixé alors la relation est également vraie pour l'entier $n + 1$ puisque 

$$
\begin{array}{c} f ((n + 1) / p) = f (n / p + 1 / p) = f (n / p) + f (1 / p) \\ = n f (1 / p) + f (1 / p) = \frac {n + 1}{p}. \end{array}
$$

Par ailleurs, puisque la fonction $f$ est impaire, si x est u n rationnel négatif, on a 

$$
f (x) = f (- | x |) = - f (| x |) = - | x | = x.
$$

La relation $f ( x ) = x$ est donc vraie pour tout rationnel $_ { x . }$ 

3 <sub>-</sub> En exploitant les propriétés de la fonction $f ,$ on obtient d'une part, 

$$
f \left(\frac {1}{x (1 - x)}\right) = \frac {1}{f (x (1 - x))} = \frac {1}{f (x) - f (x ^ {2})}
$$

et d'autre part, 

$$
\begin{array}{r l} f \left(\frac {1}{x (1 - x)}\right) & = f \left(\frac {1}{x} + \frac {1}{1 - x}\right) = f \left(\frac {1}{x}\right) + f \left(\frac {1}{1 - x}\right) \\ & = f \left(\frac {1}{x}\right) + \frac {1}{f (1 - x)} = \frac {1}{f (x)} + \frac {1}{f (1 - x)} \\ & = \frac {1}{f (x) (1 - f (x))}. \end{array}
$$

De ces deux relations, on déduit que 

$$
\frac {1}{f (x) - f \left(x ^ {2}\right)} = \frac {1}{f (x) \left(1 - f (x)\right)}
$$

autrement dit que $f ( x ^ { 2 } ) = f ( x ) ^ { 2 }$ 

Soient x et $_ y$ deux réels tels que $y \geqslant x .$ . Il existe un réel $\eta$ tel que $y = x + \eta ^ { 2 }$ On a 

$$
f (y) = f \left(x + \eta^ {2}\right) = f (x) + f \left(\eta^ {2}\right) = f (x) + f (\eta) ^ {2} \geqslant f (x).
$$

La fonction $f$ est donc croissante. 

4 Raisonnons par l'absurde et supposons que $f$ ne soit pas l'identité. Il existe alors un réel $x _ { 0 }$ tel que $f ( x _ { 0 } ) \neq x _ { 0 }$ . Supposons pour préciser les choses que $f ( x _ { 0 } ) < x _ { 0 }$ (un raisonnement analogue s'applique si l'on suppose $f ( x _ { 0 } ) > x _ { 0 } )$ Puisque Q est dense dans � , i l existe un rationnel $_ r$ dans l 'intervalle $] f ( x _ { 0 } ) , x _ { 0 } [$ Puisque f est croissante, on a 

$$
f (f (x _ {0})) \leqslant f (r) \leqslant f (x _ {0}).
$$

Or $f ( r ) = r$ puisque $_ r$ est un rationnel, donc $r \leqslant f ( x _ { 0 } )$ Ceci contredit le fait que $r \in ] f ( x _ { 0 } ) , x _ { 0 } [ .$ . On en déduit que l'application $f$ est l'application identité. 

# Le corps des complexes

Dans ce chapitre, fi?. désigne le corps des réels, muni des opérations usuelles l'addition $+ _ { \Xi }$ et la multiplication ${ \sf X } _ { \tt S }$ , que nous noterons plus simplement + et On note 0 et 1 les éléments neutres de fi?. pour l'addition et pour la multiplication . 

## 4.1 Structure de corps commutatif sur $\mathbb { R } ^ { 2 }$

Considérons l'ensemble produit $\mathbb { R } ^ { 2 } = \{ ( a , b ) \mid a \in \mathbb { R } , b \in \mathbb { R } \}$ Nous cherchons à munir cet ensemble de deux lois de composition interne afin de lui conférer une structure de corps commutatif. 

## 4.1.1 Première approche

Munissons l'ensemble $\mathbb { R } ^ { 2 }$ des deux lois EB et $\odot$ définies par 

$$
\begin{array}{l} (a, b) \oplus (a ^ {\prime}, b ^ {\prime}) \stackrel {{d e f.}} {{=}} (a + a ^ {\prime}, b + b ^ {\prime}), \\ (a, b) \odot (a ^ {\prime}, b ^ {\prime}) \stackrel {{d e f.}} {{=}} (a \times a ^ {\prime}, b \times b ^ {\prime}) \end{array}
$$

pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ . Ces deux lois définissent des lois de composition interne sur $\mathbb { R } ^ { 2 }$ puisque les lois + et x sont elles-mêmes des lois de composition interne sur R Les définitions de EB et 8 semblent assez naturelles (les opérations s 'efectuent termes à termes) . Confèrent-elles à $\mathbb { R } ^ { 2 }$ une structure de corps commutatif ? Pour répondre à cette question, examinons dans un premier temps les propriétés de la loi EB . 

## Propriétés de la loi EB

On vérifie aisément que la première loi EB possède sur $\mathbb { R } ^ { 2 }$ les propriétés suivantes (qui se déduisent des propriétés de l'addition sur fi?.) . 

- La loi $\oplus$ est associative sur $\mathbb { R } ^ { 2 }$ : pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) , ( a ^ { \prime \prime } , b ^ { \prime \prime } ) \in \mathbb { R } ^ { 2 }$ 

$$
\left((a, b) \oplus (a ^ {\prime}, b ^ {\prime})\right) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime}) = (a, b) \oplus \left((a ^ {\prime}, b ^ {\prime}) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime})\right).
$$

- La loi EB est commutative sur $\mathbb { R } ^ { 2 } : ( a , b ) \oplus ( a ^ { \prime } , b ^ { \prime } ) = ( a ^ { \prime } , b ^ { \prime } ) \oplus ( a , b )$ pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ 

- L'ensemble $\mathbb { R } ^ { 2 }$ possède un élément neutre pour la loi EB . C 'est l'élément $( 0 , 0 )$ puisque $( a , b ) \oplus ( 0 , 0 ) = ( a + 0 , b + 0 ) = ( a , b )$ pour tout $( a , b ) \in \mathbb { R } ^ { 2 }$ - Tout élément $( a , b )$ de $\mathbb { R } ^ { 2 }$ possède un symétrique pour la loi EB qui est l'élément $( - a , - b )$ car $( a , b ) \circledast ( - a , - b ) = ( 0 , 0 )$ 

L'ensemble produit $\mathbb { R } ^ { 2 }$ muni d e l a loi EB possède ainsi une structure d e groupe commutatif. Examinons à présent les propriétés de la seconde loi $\odot$ 

## Propriétés de la loi 8

Les propriétés suivantes se déduisent des propriétés des deux lois + et x définies sur R 

- La loi 8 est associative sur $\mathbb { R } ^ { 2 }$ car pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) , ( a ^ { \prime \prime } , b ^ { \prime \prime } ) \in \mathbb { R } ^ { 2 }$ 

$$
\left((a, b) \odot (a ^ {\prime}, b ^ {\prime})\right) \odot (a ^ {\prime \prime}, b ^ {\prime \prime}) = (a, b) \odot \left((a ^ {\prime}, b ^ {\prime}) \odot (a ^ {\prime \prime}, b ^ {\prime \prime})\right).
$$

- La loi $\odot$ est commutative sur $\mathbb { R } ^ { 2 }$ puisque $( a , b ) \odot ( a ^ { \prime } , b ^ { \prime } ) = ( a ^ { \prime } , b ^ { \prime } ) \odot ( a , b )$ pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ 

- L'ensemble $\mathbb { R } ^ { 2 }$ possède pour élément neutre pour la loi 8 l'élément ( 1 , 1 ) puisque 

$$
\forall (a, b) \in \mathbb {R} ^ {2} \quad (a, b) \odot (1, 1) = (a \times 1, b \times 1) = (a, b).
$$

- La loi 8 est distributive par rapport à la loi EB . En efet , pour tous $( a , b )$ $( a ^ { \prime } , b ^ { \prime } ) , ( a ^ { \prime \prime } , b ^ { \prime \prime } )$ appartenant à $\bar { \mathbb { R } ^ { 2 } }$ 

$$
(a, b) \odot ((a ^ {\prime}, b ^ {\prime}) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime})) = ((a, b) \odot (a ^ {\prime}, b ^ {\prime})) \oplus ((a, b) \odot (a ^ {\prime \prime}, b ^ {\prime \prime})),
$$

$$
\Big ((a ^ {\prime}, b ^ {\prime}) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime}) \Big) \odot (a, b) = \Big ((a ^ {\prime}, b ^ {\prime}) \odot (a, b) \Big) \oplus \Big ((a ^ {\prime \prime}, b ^ {\prime \prime}) \odot (a, b) \Big).
$$

Ainsi , l'ensemble structuré $\left( \mathbb { R } ^ { 2 } , \oplus , \odot \right)$ est un anneau commutatif. Pour que les deux lois EB et 8 confèrent à $\mathbb { R } ^ { 2 }$ une structure de corps , il reste à s 'assurer de l'existence d'un symétrique pour la loi 8 pour tout élément non nul de $\mathbb { R } ^ { 2 }$ 

## Existence de symétrique pour la loi 8

Un élément $( a , b )$ appartenant $\dot { \textbf { a } } \mathbb { R } ^ { 2 }$ , diférent de $( 0 , 0 )$ est symétrisable pour la loi $\odot \ { \bf s } ^ { \prime } { \bf i l }$ existe un élément $( x , y )$ appartenant $\dot { \textbf { a } } \mathbb { R } ^ { 2 }$ vérifiant 

$$
(a, b) \odot (x, y) = (1, 1)
$$

ou, de manière équivalente (en utilisant la définition de la loi $\odot )$ , vérifiant 

$$
\left\{ \begin{array}{l l} a \times x = 1 \\ b \times y = 1 \end{array} \right.
$$

Il est maintenant évident qu'un élément de $\mathbb { R } ^ { 2 }$ de la forme $( a , 0 )$ ou de la forme $( 0 , b )$ ne possède pas de symétrique pour la loi 8 . Par conséquent, muni des deux opérations EB et 8 , l'ensemble $\mathbb { R } ^ { 2 }$ ne possède pas une structure de corps commutatif. Cette première approche se solde donc par un échec. 

## 4.1.2 Seconde approche

D'après ce qui précède, la loi $\oplus$ confère à $\mathbb { R } ^ { 2 }$ une structure de groupe commutatif. Conservons-la et cherchons une nouvelle loi produit . Considérons su l'ensemble $\mathbb { R } ^ { 2 }$ la loi $\otimes$ définie par 

$$
(a, b) \otimes (a ^ {\prime}, b ^ {\prime}) \stackrel {{d e f.}} {{=}} (a a ^ {\prime} - b b ^ {\prime}, a b ^ {\prime} + a ^ {\prime} b)
$$

pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ . Cette nouvelle loi définit une loi de composition interne sur $\mathbb { R } ^ { 2 }$ (puisque + et x sont elles-mêmes des lois de composition interne sur IR) . Remarquons que sa définition apparaît de façon bien moins naturelle que celle de la loi 8 <sub>.</sub> Examinons ses propriétés . 

## Propriétés de la loi Q9

Les propriétés suivantes se déduisent des propriétés des lois + et x définies sur 1R. 

- La loi $\otimes$ est associative sur $\mathbb { R } ^ { 2 }$ : pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) , ( a ^ { \prime \prime } , b ^ { \prime \prime } ) \in \mathbb { R } ^ { 2 }$ 

$$
\left((a, b) \otimes (a ^ {\prime}, b ^ {\prime})\right) \otimes (a ^ {\prime \prime}, b ^ {\prime \prime}) = (a, b) \otimes \left((a ^ {\prime}, b ^ {\prime}) \otimes (a ^ {\prime \prime}, b ^ {\prime \prime})\right).
$$

- La loi $\otimes$ est commutative sur $\mathbb { R } ^ { 2 }$ car $( a , b ) \otimes ( a ^ { \prime } , b ^ { \prime } ) = ( a ^ { \prime } , b ^ { \prime } ) \otimes ( a , b )$ poùr tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ 

- L'ensemble $\textstyle \mathbb { R } ^ { 2 }$ possède un élément neutre pour la loi Q9 . C 'est l'élément $( 1 , 0 )$ puisque $( a , b ) \otimes ( 1 , 0 ) = ( a \times 1 - b \times 0 , a \times 0 + b \times 1 ) = ( a \times 1 , b \times 1 ) = ( a , b )$ pour tout $( a , b ) \in \mathbb { R } ^ { 2 }$ 

- La loi $\otimes$ est distributive par rapport à la loi $\oplus$ puisque 

$$
\begin{array}{l} (a, b) \otimes \Big ((a ^ {\prime}, b ^ {\prime}) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime}) \Big) = \Big ((a, b) \otimes (a ^ {\prime}, b ^ {\prime}) \Big) \oplus \Big ((a, b) \otimes (a ^ {\prime \prime}, b ^ {\prime \prime}) \Big), \\ \Big ((a ^ {\prime}, b ^ {\prime}) \oplus (a ^ {\prime \prime}, b ^ {\prime \prime}) \Big) \otimes (a, b) = \Big ((a ^ {\prime}, b ^ {\prime}) \otimes (a, b) \Big) \oplus \Big ((a ^ {\prime \prime}, b ^ {\prime \prime}) \otimes (a, b) \Big) \end{array}
$$

pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } ) , ( a ^ { \prime \prime } , b ^ { \prime \prime } )$ appartenant $\dot { \textbf { a } } \mathbb { R } ^ { 2 }$ 

Par conséquent , l'ensemble structuré $\left( \mathbb { R } ^ { 2 } , \oplus , \otimes \right)$ est un anneau commutatif Est-ce un corps ? 

## Existence de symétrique pour la loi

Un élément $( a , b )$ appartenant $\grave { \textbf { a } } \mathbb { R } ^ { 2 }$ , diférent de $( 0 , 0 )$ , est symétrisable pour la loi $\otimes \ { \bf s } ^ { * } { \bf i } ]$ existe un élément $( x , y )$ appartenant à $\mathbb { R } ^ { 2 }$ vérifiant 

$$
(a, b) \otimes (x, y) = (1, 0)
$$

ou, de manière équivalente d'après la définition de la loi $\otimes$ , vérifiant le système 

$$
\left\{ \begin{array}{l} a x - b y = 1 \\ b x + a y = 0 \end{array} \right..\tag{S}
$$

On obtient une équation ne portant que sur l'inconnue x en multipliant la première équation par a, la seconde par b et en additionnant le tout. De même on obtient une équation ne portant que sur l'inconnue $y$ en multipliant la première équation par $- b ,$ , la seconde par a et en additionnant le tout. Ces équations sont 

$$
(a ^ {2} + b ^ {2}) x = a \quad \mathrm{et} \quad (a ^ {2} + b ^ {2}) y = - b.
$$

Puisque $( a , b ) \neq ( 0 , 0 )$ , on a $a ^ { 2 } + b ^ { 2 } \neq 0$ et on déduit des deux égalités précé- dentes que (S) possède pour unique solution le couple $( \tilde { x } , \tilde { y } )$ de $\mathbb { R } ^ { \bar { 2 } }$ où 

$$
\tilde {x} = \frac {a}{a ^ {2} + b ^ {2}} \quad \mathrm{et} \quad \tilde {y} = \frac {- b}{a ^ {2} + b ^ {2}}.
$$

Par conséquent , tout élément non nul $( a , b )$ de $\mathbb { R } ^ { 2 }$ possède un unique symétrique pour la loi 0 qui est l'élément 

$$
\left(\frac {a}{a ^ {2} + b ^ {2}}, \frac {- b}{a ^ {2} + b ^ {2}}\right).
$$

On a ainsi vérifié que l 'ensemble structuré $\left( \mathbb { R } ^ { 2 } , \oplus , \otimes \right)$ était un corps commutatif. Cette seconde approche se solde donc par un succès. 

## 4.1.3 Structure de corps comutatif sur $\mathbb { R } \times \{ 0 \}$

Considérons le sous-ensemble $\mathbb { R } \times \{ 0 \} = \{ ( a , 0 ) \ | \ a \in \mathbb { R } \}$ de $\mathbb { R } ^ { 2 } . \mathrm { ~ S i ~ } ( a , 0 )$ et $( a ^ { \prime } , 0 )$ sont deux éléments de $\mathbb { R } \times \{ 0 \}$ alors $( a , 0 ) \oplus ( a ^ { \prime } , 0 )$ et $( a , 0 ) \ \otimes \ ( a ^ { \prime } , 0 )$ appartiennent aussi ${ \dot { \mathbf { a } } } \mathbb { R } \times \{ 0 \}$ puisque 

$$
(a, 0) \oplus (a ^ {\prime}, 0) = (a + a ^ {\prime}, 0 + 0) = (a + a ^ {\prime}, 0),
$$

$$
(a, 0) \otimes (a ^ {\prime}, 0) = (a \times a ^ {\prime} - 0 \times 0, a \times 0 + 0 \times a ^ {\prime}) = (a \times a ^ {\prime}, 0).
$$

Par conséquent, restreintes ${ \dot { \mathbf { a } } } \mathbb { R } \times \{ 0 \}$ , les deux lois $\oplus$ et $\otimes$ définissent des lois de composition interne sur $\mathbb { R } \times \{ 0 \}$ , que nous notons $\widetilde { \oplus }$ et $\widetilde { \otimes }$ . On les appelle les lois induites sur $\mathbb { R } \times \{ 0 \}$ par EB et 0 . On vérifie aisément les propriétés suivantes. 

- La loi induite $\widetilde { \oplus }$ est associative et commutative sur $\mathbb { R } \times \{ 0 \}$ (puisque EB l 'est sur $\mathbb { R } ^ { 2 } )$ 

- L a loi induite $\widetilde { \otimes }$ est distributive par rapport à l a loi induite $\widetilde { \oplus }$ (puisque 0 l'est par rapport $\textsf { \^ { a } } \oplus \lambda$ et associative sur $\mathbb { R } \times \{ 0 \}$ (puisque 0 l 'est) . 

- Les éléments neutres (0, 0) et $( 1 , 0 )$ de $\mathbb { R } ^ { 2 }$ pour les lois $\oplus$ et $\otimes$ appartiennent au sous-ensemble $\mathbb { R } \times \{ 0 \}$ Ce sont donc aussi les éléments neutres de $\mathbb { R } \times \{ 0 \}$ pour les lois induites fi e t $\widetilde { \otimes }$ 

- Soit $( a , 0 )$ un élément de $\mathbb { R } \times \{ 0 \}$ . Ses symétriques pour les lois $\oplus$ et $\otimes$ sont $( - a , 0 )$ et $( 1 / a , 0 )$ car 

$$
(a, 0) \oplus (- a, 0) = (a - a, 0) = (0, 0),
$$

$$
(a, 0) \otimes (1 / a, 0) = (a \times 1 / a - 0 \times 0, a \times 0 + 0 \times 1 / a) = (1, 0).
$$

Ils appartiennent au sous-ensemble $\mathbb { R } \times \{ 0 \}$ . Ce sont donc aussi ses éléments symétriques pour les deux lois induites œ et $\widetilde { \otimes }$ 

Ainsi, l'ensemble $\mathbb { R } \times \{ 0 \}$ muni des deux lois induites $\widetilde { \oplus }$ et $\widetilde { \otimes }$ possède aussi une structure de corps commutatif. Cette structure est induite par celle définie sur $\mathbb { R } ^ { 2 }$ • En ce sens , on dit que $\mathbb { R } \times \{ 0 \}$ hérite de la structure de corps définie sur $\mathbb { R } ^ { 2 }$ <sub>'</sub> ou encore que $( \mathbb { R } \times \{ 0 \} , \tilde { \oplus } , \tilde { \otimes } )$ est un sous-corps de $\left( \mathbb { R } ^ { 2 } , \oplus , \otimes \right)$ 

Afin d'alléger les écritures , nous notons par le même symbole EB la loi sur $\mathbb { R } ^ { 2 }$ et la loi $\tt q u ' e l l e$ induit sur $\mathbb { R } \times \{ 0 \}$ . Même commentaire pour $\otimes$ 

## Injection canonique de IR dans $\textstyle \mathbb { R } ^ { 2 }$

Il existe une injection naturelle de IR dans $\mathbb { R } ^ { 2 }$ . Considérons l'application $\Phi$ de IR dans $\mathbb { R } ^ { 2 }$ définie par $\Phi ( a ) = ( a , 0 )$ pour tout $a \in \mathbb { R }$ Il est clair que 

$$
\Phi (\mathbb {R}) = \mathbb {R} \times \{0 \}.
$$

De plus , $\Phi$ est injective. En efet, considérons deux nombres réels a et $a ^ { \prime }$ . Si $\Phi ( a ) = \Phi ( a ^ { \prime } )$ alors , par définition de <I>, $( a , 0 ) \ = \ ( a ^ { \prime } , 0 )$ , et par conséquent $\boldsymbol { a } = \boldsymbol { a } ^ { \prime }$ . L'injection <I> de IR dans $\mathbb { R } ^ { 2 }$ définit ainsi une bijection de IR sur $\mathbb { R } \times \{ 0 \}$ 

D e plus , l'application <I> transporte dans $\mathbb { R } \times \{ 0 \}$ les opérations définies sur R En efet, il est équivalent d'identifier à un couple de $\mathbb { R } \times \{ 0 \}$ le résultat d'une opération efectuée d'abord dans IR entre $a \ \in \ \mathbb { R }$ et $a ^ { \prime } \in \mathbb { R } ,$ ou d'identifier d'abord a et $a ^ { \prime }$ aux couples $( a , 0 )$ et $( a ^ { \prime } , 0 )$ puis d'efectuer l'opération dans $\mathbb { R } \times \{ 0 \}$ , puisque 

$$
\Phi (a + a ^ {\prime}) = (a + a ^ {\prime}, 0) = (a, 0) \oplus (a ^ {\prime}, 0) = \Phi (a) \oplus \Phi (a ^ {\prime}),
$$

$$
\Phi (a \times a ^ {\prime}) = (a \times a ^ {\prime}, 0) = (a, 0) \otimes (a ^ {\prime}, 0) = \Phi (a) \otimes \Phi (a ^ {\prime}).
$$

L'application $\Phi$ transporte aussi l'élément unité puisque $\Phi ( 1 ) = ( 1 , 0 )$ 

En résumé, le corps $( \mathbb { R } , + , \times )$ est isomorphe par $\Phi$ au sous-corps $( \mathbb { R } \times \{ 0 \} , \oplus , \otimes )$ de $( \mathbb { R } ^ { 2 } , \oplus , \otimes )$ 

## 4.2 Le corps des nombres complexes

## 4.2.1 Définition de l'ensemble des nombres complexes

La structure de corps commutatif de $( \mathbb { R } ^ { 2 } , \oplus , \otimes )$ donne un sens à la définition suivante (nous la devons au mathématicien William Hamilton) : 

<sub>D</sub>É<sub>FINITION</sub> 4.1 L 'ensemble $\mathbb { R } ^ { 2 }$ muni des opérations EB et $\otimes$ définies pour tous $( a , b ) , ( a ^ { \prime } , b ^ { \prime } )$ appartenant ${ \dot { a } } \mathbb { R } ^ { 2 }$ par 

$$
(a, b) \oplus (a ^ {\prime}, b ^ {\prime}) \stackrel {{d e f.}} {{=}} (a + a ^ {\prime}, b + b ^ {\prime})
$$

$$
(a, b) \otimes (a ^ {\prime}, b ^ {\prime}) \stackrel {d \acute {e} f.} {=} (a a ^ {\prime} - b b ^ {\prime}, a b ^ {\prime} + a ^ {\prime} b)
$$

possède une structure de corps commutatif. On le note C et on l 'appelle le corps des nombres complexes. 

Nous abandonnons les deux notations EB et $\otimes$ au profit des deux notations + et x (plus conventionnelles) $\mathbf { o u } ,$ lorsque le contexte l'exige, $+ _ { \mathbb { c } }$ et $\times _ { \mathbb { c } }$ . Nous notons $0 _ { \mathbb { C } }$ l 'élément zéro (0, 0) de C, et $1 _ { \mathbb { C } }$ l'élément unité ( 1 , 0) de C 

## HAMILTON , William ( 1 805, Dublin - 1865, Dublin) .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/1392c84bf9434efc0fc4ef2a154f1917aaabbf802d364cfa92cb02cbdfdd1fe7.jpg)


Astronome doté d'un esprit brillant (alors âgé de 16 ans, il décela une erreur dans le traité de mécanique céleste de Laplace) , il devint en 1832 membre de l'Académie Royale Irlandaise. On lui doit d'importants travaux en mécanique et en optique. Hamilton inventa les quaternions (adaptation des nombres complexes à un espace tridimensionnel) appelés aussi nombres hypercomplexes. Ses travaux constituent l'un des fondements de l'algèbre moderne. Nous lui devons le terme vecteur (du Latin vector : qui transporte) 

## Notations et conventions

On note i l'élément $( 0 , 1 ) \in \mathbb { R } ^ { 2 }$ dit unité imaginaire<sup>(</sup> <sup>'</sup> <sup>)</sup> . On vérifie que 

$$
\mathrm{i} ^ {2} = (0, 1) \times_ {\mathbb {C}} (0, 1) = (- 1, 0) = - 1 _ {\mathbb {C}}.
$$

On convient , conformément à l a discussion menée au paragraphe 4 . 1 .3, d'iden tifier l'élément $( a , 0 )$ de $\mathbb { R } ^ { 2 }$ à l'élément a de R On écrira donc a au lieu de $( a , 0 )$ . En particulier, 

$$
0 \stackrel {{\text {not.}}} {{=}} 0 _ {\mathbb {C}} = (0, 0), \quad 1 \stackrel {{\text {not.}}} {{=}} 1 _ {\mathbb {C}} = (1, 0) \quad \text {et} \quad i ^ {2} \stackrel {{\text {not.}}} {{=}} - 1.
$$

Il est important de noter que l'identification de $( a , 0 )$ avec a n'a de sens que parce qu'il existe une injection naturelle de lR. dans $\mathbb { R } ^ { 2 }$ . C 'est l'application $\Phi$ définie au paragraphe Ainsi, lorsque l'on écrit $\ast a = ( a , 0 ) \ast$ , l 'injection $\Phi$ est sous-entendue, l'écriture correcte étant $\Phi ( a ) = ( a , 0 )$ . On dit aussi souvent de manière abusive que lR est une partie de <C et on note $\mathbb { R } \subset \mathbb { C }$ < Là encore, l'injection <I> est sous-entendue. Nous devrions écrire $\Phi ( \mathbb { R } ) \subset \mathbb { C }$ et dire que l 'on identifie lR à une partie de C via l'injection canonique <I>. 

Soit $z = ( a , b ) \in \mathbb { R } ^ { 2 }$ . Compte tenu des conventions précédentes, nous avons 

$$
z \stackrel {d e f.} {=} (a, b) = (a, 0) + _ {\mathbb {C}} (0, b) = (a, 0) + _ {\mathbb {C}} (0, 1) \times_ {\mathbb {C}} (b, 0) \stackrel {n o t.} {=} a + _ {\mathbb {C}} \mathrm{i} \times_ {\mathbb {C}} b.
$$

Nous adoptons la notation $z = a + _ { \mathfrak { c } } { \mathrm { i } } \times _ { \mathfrak { c } } b$ appelée forme cartésienne, plutôt que la notation $z = ( a , b )$ et nous parlerons du nombre complexe z (ou du complexe z) plutôt que du couple z . 

- L e réel a est appelé partie réelle d u complexe z e t i l est noté $\mathcal { R } \mathrm { e } ( z )$ 

- Le réel b est appelé partie imaginaire du complexe z et il est noté $\tau _ { \mathrm { m } ( z ) }$ 

On peut donc écrire tout nombre complexe z sous la forme 

$$
z = \mathcal {R e} (z) + _ {\mathrm{c}} \mathrm{i} \times_ {\mathrm{c}} \mathcal {I m} (z)
$$

et cette écriture est unique. Deux nombres complexes sont égaux s'ils ont même partie réelle et même partie imaginaire. Autrement dit , pour tous $a , b , a ^ { \prime } , b ^ { \prime }$ appartenant à JR, 

$$
a + _ {\mathrm{c}} \mathrm{i} \times_ {\mathrm{c}} b = a ^ {\prime} + _ {\mathrm{c}} \mathrm{i} \times_ {\mathrm{c}} b ^ {\prime} \quad \Longleftrightarrow \quad (a = a ^ {\prime} \text {   et   } b = b ^ {\prime}).
$$

DÉFINITION <sub>4.2</sub> Un nombre complexe z est dit imaginaire pur si sa partie réelle est nulle, $c ^ { \prime } e s t { - } \dot { a } { - } d i r e$ si $z = \mathrm { i } b$ avec $b \in \mathbb { R }$ <sub>,</sub> et on note $z \in \mathrm { i } \mathbb { R }$ 

Afin d'alléger les écritures, nous abandonnons définitivement les deux notations indicielles $+ \epsilon$ et $\times _ { \varsigma }$ et nous convenons de noter $z + z ^ { \prime }$ (respectivement $z \times z$ ou $z z ^ { \prime } )$ l'addition (resp. la multiplication) des deux nombres complexes $z \cot z ^ { \prime }$ 

On note ainsi de la même manière les opérations dans C et dans lR. Cette similitude dans les notations $\mathrm { n ^ { \prime } e s t }$ en aucun cas gênante dans la pratique puisque les règles pour le calcul algébrique sont les mêmes dans lR ou dans C (ce sont deux corps commutatifs) . On peut manipuler les éléments de C comme l'on manipule ceux de R On peut donc factoriser et/ou développer des expressions dans C comme on en a pris l'habitude dans JR, en prenant soin néanmoins de remplacer $\mathrm { i } ^ { 2 } \ \mathrm { p a r - 1 }$ à chacune de ses apparitions dans une expression. Seule la nature des éléments que l'on manipule est diférente. Par exemple, 

$$
z ^ {2} + 3 \mathrm{i} z - 5 + 4 \mathrm{i} \stackrel {{n o t.}} {{=}} (a, b) \times_ {\mathbb {C}} (a, b) + _ {\mathbb {C}} (3, 0) \times_ {\mathbb {C}} (0, 1) \times_ {\mathbb {C}} (a, b) + _ {\mathbb {C}} (- 5, 4).
$$

La manipulation de l'expression de gauche est moins lourde que celle de droite. Elles représentent pourtant le même nombre complexe. Seule l'écriture difère. Remarquons que les opérations sur les nombres complexes, lorsqu'elles sont appliquées aux complexes particuliers que sont les nombres réels, redonnent les résultats connus dans lR. En ce sens, on dit que les opérations algébriques définies sur C prolongent celles définies sur 1R. 

On vérifie facilement la propriété suivante. 

PROPOSITION <sub>4.1</sub> Pour tous $z , z ^ { \prime }$ appartenant ${ \dot { a } } \ \mathbb { C } ,$ , 

$$
\mathcal {R} \mathrm{e} (z + z ^ {\prime}) = \mathcal {R} \mathrm{e} (z) + \mathcal {R} \mathrm{e} (z ^ {\prime}) e t \mathcal {I} \mathrm{m} (z + z ^ {\prime}) = \mathcal {I} \mathrm{m} (z) + \mathcal {I} \mathrm{m} (z ^ {\prime}).
$$

Remarque En général, $\mathcal { R } \mathrm { e } \left( z \times z ^ { \prime } \right) \ne \mathcal { R } \mathrm { e } \left( z \right) \times \mathcal { R } \mathrm { e } \left( z ^ { \prime } \right)$ et $\quad T \mathbf { m } \left( z \times z ^ { \prime } \right) \ne$ Im $( z ) \times \operatorname { \mathcal { T } m } \left( z ^ { \prime } \right)$ . Prenons par exemple $z = 1 + \mathrm { i } \operatorname { e t } z ^ { \prime } = 2 + \mathrm { i }$ . On a $: z \times z ^ { \prime } = 1 + 3 \mathrm { i }$ 

$$
\underbrace {\mathcal {R e} (z \times z ^ {\prime})} _ {= 1} \neq \underbrace {\mathcal {R e} (z)} _ {= 1} \times \underbrace {\mathcal {R e} (z ^ {\prime})} _ {= 2} \quad \mathrm{et} \quad \underbrace {\mathcal {I m} (z \times z ^ {\prime})} _ {= 3} \neq \underbrace {\mathcal {I m} (z)} _ {= 1} \times \underbrace {\mathcal {I m} (z ^ {\prime})} _ {= 1}.
$$

Conformément aux notations définies en page 70, on note, pour tout entier n non nul et pour tout $z \in \mathbb { C }$ 

$$
z ^ {n} \stackrel {\text {not.}} {=} \underbrace {z \times z \times \ldots \times z} _ {n \text {fois}}.
$$

En particulier en prenant $n = 1$ , on a $z ^ { 1 } = z$ pour tout $z \in \mathbb { C }$ et on convient que $z ^ { 0 } = 1$ pour tout $z \in \mathbb { C } .$ . Puisque $\mathbf { i } ^ { 2 } = - 1$ , on vérifie que 

$$
\mathrm{i} ^ {4 n} = 1, \quad \mathrm{i} ^ {4 n + 1} = \mathrm{i}, \quad \mathrm{i} ^ {4 n + 2} = - 1, \quad \mathrm{i} ^ {4 n + 3} = - \mathrm{i}
$$

pour tout $n \in \mathbb { N } .$ 

P ROPOSITION <sub>4.2</sub> On a les formules suivantes : 

$$
\mathbf {X} \forall n \in \mathbb {N} \quad \forall (z, z ^ {\prime}) \in \mathbb {C} ^ {2} \quad (z + z ^ {\prime}) ^ {n} = \sum_ {k = 0} ^ {n} {\binom {n} {k}} z ^ {k} (z ^ {\prime}) ^ {n - k}.
$$

$$
\pmb {\mathscr {X}} \forall n \in \mathbb {N} ^ {*} \quad \forall z \in \mathbb {C} \quad \sum_ {k = 0} ^ {n - 1} z ^ {k} = \left\{ \begin{array}{l l} \frac {1 - z ^ {n}}{1 - z} & s i z \neq 1 \\ n & s i z = 1 \end{array} \right.
$$

Démonstration La première formule est celle du binôme de Newton dans C Elle a été démontrée dans le cas général d'un anneau pour deux éléments $z \operatorname { e t } z ^ { \prime }$ tels que $z \times z ^ { \prime } = z ^ { \prime } \times z$ (voir la proposition 2. 1 2 , page 77) . Elle est donc vraie pour n'importe quel couple d'éléments d'un corps commutatif, par exemple C Montrons la deuxième formule. Soient $n \in \mathbb { N } ^ { * }$ e t $z \in \mathbb { C }$ . On a : 

$$
(1 - z) \times (1 + z + z ^ {2} + \dots + z ^ {n - 1}) = 1 - z ^ {n}.\tag{1}
$$

Cette égalité a été établie au chapitre 2 dans le cas général d'un anneau non nécessairement commutatif (voir l'exercice 5 , page 75) $\mathrm { S i } \ z \neq 1$ alors le nombre complexe $_ { 1 - z }$ est inversible (car il est non nul) . Multiplions alors l'égalité ( 1 ) par $( 1 - z ) ^ { - 1 }$ . O n obtient : 

EXERCICE 1 Soit j le nombre complexe défini par j $\stackrel{déf.}{=} -1/2 + i\sqrt{3}/2$ .  
1 - Montrer que $\bar{j} = \frac{1}{j} = j^2$ .  
2 - En déduire que $j^3 = 1$ et $1 + j + j^2 = 0$ . 

$$
1 + z + z ^ {2} + \ldots + z ^ {n - 1} = \frac {1 - z ^ {n}}{1 - z}.
$$

Si maintenant $z = 1$ , on obtient directement $1 + z + z ^ { 2 } + \ldots + z ^ { n - 1 } = n$ D 

## 4.2.2 Conjugaison d'un nombre complexe

DÉFINITION 4.3 On appelle conjugué du nombre complexe $z = a + \mathrm{ib}$ avec $a$ et $b$ deux réels, le nombre complexe, noté $\overline{z}$ , de partie réelle $a$ et de partie imaginaire $-b$ .

Autrement dit, si $z = a + \mathrm{ib}$ avec $a$ et $b$ dans $\mathbb{R}$ alors $\overline{z} = a - \mathrm{ib}$ .
Par exemple, $\overline{1 + 2\mathrm{i}} = 1 - 2\mathrm{i}, \overline{\mathrm{i}} = -\mathrm{i}, \overline{4} = 4$ .

PROPOSITION 4.3 On a les propriétés suivantes. $\times \forall z \in \mathbb{C} \quad z \times \overline{z} = (\mathcal{R}\mathrm{e}(z))^2 + (\mathcal{I}\mathrm{m}(z))^2$ . $\times \forall z \in \mathbb{C} \quad \mathcal{R}\mathrm{e}(z) = (z + \overline{z}) / 2 \text{ et } \mathcal{I}\mathrm{m}(z) = (z - \overline{z}) / 2\mathrm{i}$ . $\times \forall z \in \mathbb{C} \quad \overline{\overline{z}} = z$ . $\times \forall z \in \mathbb{C} \quad (z \in \mathbb{R} \iff z = \overline{z})$ . $\times \forall z \in \mathbb{C} \quad (z \in \mathrm{i}\mathbb{R} \iff \overline{z} = -z)$ . $\times \forall (z, z') \in \mathbb{C}^2 \quad \overline{z + z'} = \overline{z} + \overline{z'}, \quad \overline{z - z'} = \overline{z} - \overline{z'}, \quad \overline{z \times z'} = \overline{z} \times \overline{z'}$ . $\times \forall (z, z') \in \mathbb{C} \times \mathbb{C}^* \quad (\overline{z / z'}) = \overline{z} / \overline{z'}$ . 

Démonstration La démonstration de chacune des propriétés s'efectue en revenant aux définitions. La rédaction est laissée en exercice. D 

## 4.3 Module et argument

## 4.3.1 Module d'un nombre complexe

Le produit d'un nombre complexe z et de son conjugué $\overline { z }$ est un nombre rée positif ou nul puisque 

$$
z \times \overline {{{{z}}}} = \left(\mathcal {R e} (z)\right) ^ {2} + \left(\mathcal {I m} (z)\right) ^ {2} \geqslant 0
$$

pour tout $z \in \mathbb { C } ,$ , ce qui nous autorise à prendre la racine carrée de $z \times { \overline { { z } } } .$ . La définition suivante a alors un sens. 

D ÉFINITION <sub>4.4</sub> Soit $z \in \mathbb { C }$ < On appelle module de z et on note $| z |$ , le nombre réel positif ou nul défini par 

$$
| z | \stackrel {d e f.} {=} \sqrt {z \times \overline {{z}}} = \sqrt {\left(\mathcal {R e} (z)\right) ^ {2} + \left(\mathcal {I m} (z)\right) ^ {2}}.
$$

La notation est cohérente avec celle utilisée pour désigner la valeur absolu $\mathrm { d } ^ { \prime } \mathtt { u n }$ nombre réel puisque si un nombre complexe z est réel, c'est-à-dire si $z = a$ avec $a \in \mathbb { R }$ , alors son module est donné par 

$$
| z | = \sqrt {a ^ {2}}
$$

et il est égal à la valeur absolue de a. On dit que le module est un prolongement à <C de la valeur absolue définie sur IR. D 'ailleurs, certaines des propriétés (elles sont données ci-après) du module d'un nombre complexe sont des extensions des propriétés de la valeur absolue d'un nombre réel. 

PROPOSITION 4.4 On a les propriétés suivantes: $\mathcal{X} \forall z \in \mathbb{C} \quad (|z| = 0 \iff z = 0)$ . $\mathcal{X} \forall z \in \mathbb{C} \quad |\overline{z}| = |z|$ . $\mathcal{X} \forall z \in \mathbb{C} \quad |\mathcal{R}\mathrm{e}(z)| \leqslant |z| \text{ et } |\mathcal{I}\mathrm{m}(z)| \leqslant |z|$ . $\mathcal{X} \forall (z, z') \in \mathbb{C}^2 \quad |z \times z'| = |z| \times |z'|$ . $\mathcal{X} \forall (z, z') \in \mathbb{C} \times \mathbb{C}^* \quad |z/z'| = |z|/|z'|$ . $\mathcal{X} \forall (z, z') \in \mathbb{C}^2 \quad |z + z'| \leqslant |z| + |z'|. \quad (\text{première inégalité triangulaire})$ $\mathcal{X} \forall (z, z') \in \mathbb{C}^2 \quad ||z| - |z'|| \leqslant |z - z'|. \quad (\text{deuxième inégalité triangulaire})$ 

Démonstration Les démonstrations des trois premières propriétés sont immé- diates. Leur rédaction est laissée en exercice. Montrons la quatrième propriété. Pour montrer que les deux nombres réels positifs $| z \times z ^ { \prime } |$ et $| z | \times | z ^ { \prime } |$ sont égaux, il sufit de montrer que leurs carrés le sont . On a : 

$$
| z \times z ^ {\prime} | ^ {2} = (z \times z ^ {\prime}) (\overline {{z \times z ^ {\prime}}}) = (z \times \overline {{z}}) \times (z ^ {\prime} \times \overline {{z ^ {\prime}}}) = | z | ^ {2} \times | z ^ {\prime} | ^ {2}.
$$

On procède de la même manière pour montrer la cinquième propriété. Démontrons la première inégalité triangulaire. Soient z et $z ^ { \prime }$ dans <C. On a : 

$$
| z + z ^ {\prime} | ^ {2} = (z + z ^ {\prime}) (\overline {{z + z ^ {\prime}}}) = (z + z ^ {\prime}) (\overline {{z}} + \overline {{z ^ {\prime}}}) = z \overline {{z}} + z \overline {{z ^ {\prime}}} + z ^ {\prime} \overline {{z}} + z ^ {\prime} \overline {{z ^ {\prime}}}.
$$

Remarquons que $z ^ { \prime } { \overline { { z } } }$ est le conjugué de ${ \overline { { z ^ { \prime } } } } z .$ D 'où, en utilisant la deuxième propriété de la proposition 4 . 3 , $z { \overline { { z ^ { \prime } } } } + z ^ { \prime } { \overline { { z } } } = 2 { \mathcal { R } } \mathsf { e } ( z \times { \overline { { z ^ { \prime } } } } )$ . On obtient ainsi : 

$$
| z + z ^ {\prime} | ^ {2} = | z | ^ {2} + 2 \mathcal {R e} (z \times \overline {{{{z ^ {\prime}}}}}) + | z ^ {\prime} | ^ {2}.\tag{2}
$$

$_ { \mathrm { O r } , }$ en utilisant successivement la troisième, la quatrième et la deuxième propriété de la proposition 4.4 

$$
\mathcal {R e} (z \times \overline {{{{z ^ {\prime}}}}}) \leqslant | z \times \overline {{{{z ^ {\prime}}}}} | = | z | \times | \overline {{{{z ^ {\prime}}}}} | = | z | \times | z ^ {\prime} |.\tag{3}
$$

En regroupant (2) et (3) , on obtient finalement l'inégalité : 

$$
\left| z + z ^ {\prime} \right| ^ {2} \leqslant \left| z \right| ^ {2} + 2 \left| z \right| \left| z ^ {\prime} \right| + \left| z ^ {\prime} \right| ^ {2} = \left(\left| z \right| + \left| z ^ {\prime} \right|\right) ^ {2},
$$

d'où 

$$
\left| z + z ^ {\prime} \right| \leqslant \left| z \right| + \left| z ^ {\prime} \right|,
$$

ce qui termine la démonstration de la première inégalité triangulaire. 

Montrons à présent la deuxième inégalité triangulaire en raisonnant par disjonction de cas. Soient z et $z ^ { \prime }$ deux nombres complexes. Supposons dans un premier temps $| z | \geqslant | z ^ { \prime } |$ · Alors , $\left| \left| z \right| - \left| z ^ { \prime } \right| \right| = \left| z \right| - \left| \bar { z } ^ { \prime } \right|$ et on a : 

$$
| z | - | z ^ {\prime} | = | z - z ^ {\prime} + z ^ {\prime} | - | z ^ {\prime} | \leqslant | z - z ^ {\prime} | + | z ^ {\prime} | - | z ^ {\prime} | = | z - z ^ {\prime} |
$$

où on a utilisé la première inégalité triangulaire. Supposons maintenant $\vert z \vert < \vert z ^ { \prime } \vert$ · Alors , $\vert \vert z \vert - \vert z ^ { \prime } \vert \vert = - \vert z \vert + \vert z ^ { \prime } \vert$ et on a : 

$$
- | z | + | z ^ {\prime} | = - | z | + | z ^ {\prime} - z + z | \leqslant - | z | + | z ^ {\prime} - z | + | z | = | z ^ {\prime} - z | = | z - z ^ {\prime} |
$$

où on a encore utilisé la première inégalité triangulaire. 

Remarque Il est à noter que l'application $( z , z ^ { \prime } ) \in \mathbb { C } \times \mathbb { C } \mapsto | z - z ^ { \prime } | \in \mathbb { R } _ { + }$ définit une distance sur C. La notion de distance sur un ensemble est définie à la page 109. 

## 4.3.2 Argument d'un nombre complexe

Soit $z = x + \mathrm { i } y$ un nombre complexe non nul, avec x et y réels. On a alors : $| z | ^ { 2 } = x ^ { 2 } + y ^ { 2 } \neq 0$ et 

$$
z = \sqrt {x ^ {2} + y ^ {2}} \left(\frac {x}{\sqrt {x ^ {2} + y ^ {2}}} + \mathrm{i} \frac {y}{\sqrt {x ^ {2} + y ^ {2}}}\right)
$$

ou encore, $z = \left| z \right| ( \alpha + \mathrm { i } \beta )$ avec $\alpha ^ { 2 } + \beta ^ { 2 } = 1$ . Cela conduit naturellement à la définition suivante. 

DÉFINITION <sub>4.5</sub> Soit $z = x + \mathrm { i } y$ un nombre complexe non nul avec x et y réels. On appelle argument de z et on note $\mathbf { A r g } ( z )$ , tout nombre réel vérifiant : 

$$
\cos (\operatorname{Arg} (z)) = \frac {x}{\sqrt {x ^ {2} + y ^ {2}}} e t \sin (\operatorname{Arg} (z)) = \frac {y}{\sqrt {x ^ {2} + y ^ {2}}}.
$$

<sup>Parmi</sup> <sup>ces</sup> <sup>réels</sup> <sup>{il</sup> y <sup>en</sup> <sup>a</sup> <sup>une</sup> <sup>infinité),</sup> <sup>un</sup> <sup>seul</sup> <sup>appartient</sup> à <sup>l 'intervalle</sup> $] - \pi , \pi ]$ On l 'appelle argument principal. $\mathit { S i }$ on le note $\varphi ,$ alors tout argument $d e \ z$ vérifie : 

$$
\operatorname{Arg} (z) = \varphi + 2 k \pi a v e c k \in \mathbb {Z},
$$

ce que l 'on note $\mathbf { \partial } : \operatorname { A r g } ( z ) \equiv \varphi \mathbf { \partial } [ 2 \pi ]$ , et on dit que $\mathbf { A r g } ( z )$ est équivalent (ou ' congru) a $\varphi$ modulo $2 \pi$ (2) 

Contrairement au module qui est défini pour n'importe quel nombre complexe (nul ou non nul) , l'argument du nombre complexe nul n'est pas défini. On retiendra les arguments suivants : 

$$
\operatorname{Arg} (1) \equiv 0 [ 2 \pi ], \quad \operatorname{Arg} (\mathrm{i}) \equiv \frac {\pi}{2} [ 2 \pi ],
$$

$$
\operatorname{Arg} (- 1) \equiv \pi [ 2 \pi ], \quad \operatorname{Arg} (- \mathrm{i}) \equiv - \frac {\pi}{2} [ 2 \pi ].
$$

On peut alors écrire tout nombre complexe z non nul sous la forme suivante < 3 > appelée écriture trigonométrique ou forme trigonométrique : 

$$
z = | z | \left[ \cos (\operatorname{Arg} (z)) + \mathrm{i} \sin (\operatorname{Arg} (z)) \right].
$$

On vérifie qu'une condition nécessaire et sufisante pour que deux nombres complexes non nuls soient égaux est qu'ils aient même module et même argument (modulo 27r) . Autrement dit , pour tous $z , z ^ { \prime }$ appartenant à C \ { O } , 

$$
z = z ^ {\prime} \iff \left\{ \begin{array}{l l} | z ^ {\prime} | = | z | \\ \operatorname{Arg} (z ^ {\prime}) = \operatorname{Arg} (z) + 2 k \pi \text {   avec   } k \in \mathbb {Z} \end{array} \right..
$$

Il est immédiat de vérifier les deux caractérisations suivantes 

- Un nombre complexe non nul z est réel si et seulement si, 

$$
\operatorname{Arg} (z) \equiv 0 [ 2 \pi ] \quad \text { ou } \quad \operatorname{Arg} (z) \equiv \pi [ 2 \pi ].
$$

- Un nombre complexe non nul z est imaginaire pur si et seulement si, 

$$
\operatorname{Arg} (z) \equiv \frac {\pi}{2} [ 2 \pi ] \quad \mathrm{ou} \quad \operatorname{Arg} (z) \equiv - \frac {\pi}{2} [ 2 \pi ].
$$

P ROPOSITION <sub>4.5</sub> On a les propriétés suivantes. 

$$
\times \forall z \in \mathbb {C} ^ {*} \quad \operatorname{Arg} (\overline {{z}}) \equiv - \operatorname{Arg} (z) [ 2 \pi ].
$$

$$
\times \forall (z, z ^ {\prime}) \in \mathbb {C} ^ {*} \times \mathbb {C} ^ {*} \quad \operatorname{Arg} (z \times z ^ {\prime}) \equiv \operatorname{Arg} (z) + \operatorname{Arg} (z ^ {\prime}) [ 2 \pi ].
$$

$$
\forall (z, z ^ {\prime}) \in \mathbb {C} ^ {*} \times \mathbb {C} ^ {*} \quad \operatorname{Arg} (z / z ^ {\prime}) \equiv \operatorname{Arg} (z) - \operatorname{Arg} (z ^ {\prime}) [ 2 \pi ].
$$

$$
\times \forall n \in \mathbb {Z} \quad \forall z \in \mathbb {C} ^ {*} \quad \operatorname{Arg} (z ^ {n}) \equiv n \times \operatorname{Arg} (z) [ 2 \pi ].
$$

Démonstration Chacune des démonstrations s 'efectue en revenant à la dé- finition de l'argument d'un nombre complexe. Vérifions la deuxième propriété. Soient z et $z ^ { \prime }$ deux nombres complexes non nuls. Soient $z = r ( \cos \theta + \mathrm { i } \sin \theta )$ avec $r = \vert z \vert$ et $\theta \equiv \operatorname { A r g } ( z ) \ [ 2 \pi ]$ et $z ^ { \prime } = r ^ { \prime } ( \cos \theta ^ { \prime } + \mathrm { i } \sin \theta ^ { \prime } )$ avec $r ^ { \prime } = | z ^ { \prime } |$ et $\theta ^ { \prime } \equiv \mathrm { A r g } \left( z ^ { \prime } \right) \left[ 2 \pi \right]$ . On a : 

$$
\begin{array}{r c l} z \times z ^ {\prime} & = & r r ^ {\prime} (\cos \theta + \mathrm{i} \sin \theta) (\cos \theta^ {\prime} + \mathrm{i} \sin \theta^ {\prime}) \\ & = & r r ^ {\prime} [ (\cos \theta \cos \theta^ {\prime} - \sin \theta \sin \theta^ {\prime}) + \mathrm{i} (\sin \theta \cos \theta^ {\prime} + \cos \theta \sin \theta^ {\prime}) ]. \end{array}
$$

Par ailleurs , on a (voir le formulaire de trigonométrie, page 1 5 7) 

cos e cos $\theta ^ { \prime } - \sin \theta \sin \theta ^ { \prime } = \cos ( \theta + \theta ^ { \prime } ) , \quad \sin \theta \cos \theta ^ { \prime } + \cos \theta \sin \theta ^ { \prime } = \sin ( \theta + \theta ^ { \prime } ) .$ 

On obtient ainsi : 

$$
z \times z ^ {\prime} = r r ^ {\prime} \Big [ \cos (\theta + \theta^ {\prime}) + \mathrm{i} \sin (\theta + \theta^ {\prime}) \Big ].
$$

D'où $\operatorname { A r g } ( z \times z ^ { \prime } ) \equiv \theta + \theta ^ { \prime } \left[ 2 \pi \right]$ puisque ${ r r ^ { \prime } } > 0 ,$ , et , par transitivité de la relation d'équivalence, $\operatorname { A r g } ( z \times z ^ { \prime } ) \equiv \operatorname { A r g } ( z ) + \operatorname { A r g } ( z ^ { \prime } ) \ [ 2 \pi ]$ . La démonstration des autres propriétés est laissée en exercice D 

## 4.3.3 Notation exponentielle complexe et forme polaire

Il est pratique d'utiliser pour tout $\theta \in \mathbb { R }$ la notation exponentielle complexe 

$$
\mathrm{e} ^ {\mathrm{i} \theta} \stackrel {n o t.} {=} \cos \theta + \mathrm{i} \sin \theta .
$$

Tout nombre complexe z non nul peut alors s'écrire sous la forme suivante appelée écriture polaire ou encore forme polaire : 

$$
z = | z | \mathrm{e} ^ {\mathrm{i} \operatorname{Arg} (z)}
$$

avec $| z | \in \mathbb { R } _ { + } ^ { * }$ et $\mathbf { A r g } ( z ) \in \mathbb { R }$ 

PROPOSITION <sub>4.6</sub> On a les propriétés suivantes 

$$
\forall \theta \in \mathbb {R} \quad \cos \theta = \frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2} \quad e t \quad \sin \theta = \frac {\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta}}{2 \mathrm{i}} (\text { formules   d'Euler }).
$$

$$
\times \forall \theta \in \mathbb {R} \quad | e ^ {i \theta} | = 1, \quad \operatorname{Arg} (e ^ {i \theta}) \equiv \theta [ 2 \pi ], \quad \overline {{e ^ {i \theta}}} = e ^ {- i \theta} = \frac {1}{e ^ {i \theta}}.
$$

$$
\times \forall (\theta , \theta^ {\prime}) \in \mathbb {R} ^ {2} \quad \mathrm{e} ^ {\mathrm{i} \theta} \times \mathrm{e} ^ {\mathrm{i} \theta^ {\prime}} = \mathrm{e} ^ {\mathrm{i} (\theta + \theta^ {\prime})} \quad e t \frac {\mathrm{e} ^ {\mathrm{i} \theta}}{\mathrm{e} ^ {\mathrm{i} \theta^ {\prime}}} = \mathrm{e} ^ {\mathrm{i} (\theta - \theta^ {\prime})}.
$$

Démonstration Pour chacune des propriétés, la démonstration utilise les formules de trigonométrie données plus loin (laissée en exercice) . D 

La notation exponentielle complexe est cohérente avec la notation de l'exponentielle définie sur lR puisque la propriété $\mathrm { e } ^ { \mathrm { i } \theta } \times \mathrm { e } ^ { \mathrm { i } \theta ^ { \prime } } = \mathrm { e } ^ { \mathrm { i } ( \theta + \theta ^ { \prime } ) }$ est une extension à i!R de la propriété $\bar { \mathrm { e } } ^ { x } \times \bar { \mathrm { e } } ^ { x ^ { \prime } } = \bar { \mathrm { e } } ^ { x + x ^ { \prime } }$ définie sur R En particulier, en prenant $\theta = \theta ^ { \prime }$ , l ' égalité $\mathrm { e } ^ { \mathrm { i } \theta } \times \mathrm { e } ^ { \mathrm { i } \theta ^ { \prime } } = \mathrm { e } ^ { \mathrm { i } ( \theta + \theta ^ { \prime } ) }$ s 'écrit sous la forme trigonométrique suivante : 

$$
\left(\cos \theta + \mathrm{i} \sin \theta\right) ^ {2} = \cos (2 \theta) + \mathrm{i} \sin (2 \theta).
$$

Plus généralement, on a la formule suivante, dite de Moivre, du nom du ma-(4) thématicien anglais Abraham de Moivre ( 1667- 1 754) : 

COROLLAIRE 4.1 (Formule de Moivre) 

$$
\forall n \in \mathbb {Z} \quad \forall \theta \in \mathbb {R} \quad (\cos \theta + \mathrm{i} \sin \theta) ^ {n} = \cos (n \theta) + \mathrm{i} \sin (n \theta).
$$

Démonstration En utilisant la notation exponentielle, on doit donc montrer, pour tout $n \in \mathbb { Z }$ et pour tout $\theta \in \mathbb { R } , \left( \mathrm { e } ^ { \mathrm { i } \theta } \right) ^ { n } \overset { \cdot } { = } \mathrm { e } ^ { \mathrm { i } n \theta }$ . Supposons d'abord $n \in \mathbb { N }$ La démonstration s'efectue par récurrence sur n. La propriété est immédiate au rang 0 puisque nous avons, d'une part, $\left( \mathrm { e } ^ { \mathrm { i } \theta } \right) ^ { 0 } = 1$ (par convention) pour tout $\theta \in \mathbb { R } ,$ , et , d'autre part , ${ \mathrm { e } } ^ { \mathrm { i } 0 \theta } = { \mathrm { e } } ^ { \mathrm { i } 0 } = { \dot { 1 } }$ pour tout $\theta \in \mathbb { R }$ Soit $n \in \mathbb { N } .$ Supposons que l'on ait $\left( \dot { \mathrm { e } ^ { \mathrm { i } \theta } } \right) ^ { n } = \mathrm { e } ^ { \mathrm { i } n \theta }$ pour tout $\theta \in \mathbb { R }$ (c'est notre hypothèse de récurrence) et montrons que 

$$
\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {n + 1} = \mathrm{e} ^ {\mathrm{i} (n + 1) \theta}
$$

pour tout $\theta \in \mathbb { R }$ Soit $\theta \in \mathbb { R }$ Écrivons ${ \bigl ( } \mathrm { e } ^ { \mathrm { i } \theta } { \bigr ) } ^ { n + 1 } = { \bigl ( } \mathrm { e } ^ { \mathrm { i } \theta } { \bigr ) } ^ { n } \mathrm { e } ^ { \mathrm { i } \theta }$ . Utilisant alors l'hypothèse de récurrence, on obtient : 

$$
\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {n + 1} = \mathrm{e} ^ {\mathrm{i} n \theta} \mathrm{e} ^ {\mathrm{i} \theta}.
$$

Or, d'après la troisième propriété de la proposition 4 . 6 , $\mathrm { e } ^ { \mathrm { i } n \theta } \mathrm { e } ^ { \mathrm { i } \theta } = \mathrm { e } ^ { \mathrm { i } ( n \theta + \theta ) }$ . On a donc : 

$$
\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {n + 1} = \mathrm{e} ^ {\mathrm{i} (n + 1) \theta},
$$

ce qui termine la démonstration pour $n \in \mathbb { N } .$ . Supposons à présent $n \in \mathbb { Z } \backslash$ N. Soit $\theta \in \mathbb { R }$ Le nombre complexe $\mathrm { e } ^ { \mathrm { i } \theta }$ est non nul puisqu'il est de module égal à l . Ainsi , 

$$
\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {n} = \frac {1}{\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {- n}} = \frac {1}{\mathrm{e} ^ {- \mathrm{i} n \theta}} = \mathrm{e} ^ {\mathrm{i} n \theta}
$$

où on a utilisé l'égalité $\left( \mathrm { e } ^ { \mathrm { i } \theta } \right) ^ { - n } = \mathrm { e } ^ { - \mathrm { i } n \theta }$ puisque - n est strictement positif, et le fait que $1 / \mathrm { e } ^ { - \mathrm { i } n \theta } = \mathrm { e } ^ { i n \theta }$ d'après la deuxième propriété de la proposition 4.6. 0 

Remarque Soit e un réel. Il est important de savoir retrouver l'égalité 

$$
\boxed {\mathrm{e} ^ {\mathrm{i} \theta} + 1 = 2 \cos \left(\frac {\theta}{2}\right) \mathrm{e} ^ {\mathrm{i} \theta / 2}.}\tag{4}
$$

Elle s'obtient en utilisant la factorisation $1 = \mathrm { e } ^ { \mathrm { i } \theta / 2 } \mathrm { e } ^ { - \mathrm { i } \theta / 2 }$ • En efet , 

$$
\mathrm{e} ^ {\mathrm{i} \theta} + 1 = \mathrm{e} ^ {\mathrm{i} \theta / 2} \mathrm{e} ^ {\mathrm{i} \theta / 2} + \mathrm{e} ^ {\mathrm{i} \theta / 2} \mathrm{e} ^ {- \mathrm{i} \theta / 2} = \big (\mathrm{e} ^ {\mathrm{i} \theta / 2} + \mathrm{e} ^ {- \mathrm{i} \theta / 2} \big) \mathrm{e} ^ {\mathrm{i} \theta / 2} = 2 \cos \Bigl (\frac {\theta}{2} \Bigr) \mathrm{e} ^ {\mathrm{i} \theta / 2}
$$

car cos $( \theta / 2 ) = ( \mathrm { e } ^ { \mathrm { i } \theta / 2 } + \mathrm { e } ^ { - \mathrm { i } \theta / 2 } ) / 2$ (première formule d'Euler) . En procédant de la même manière, on a : 

$$
\mathrm{e} ^ {\mathrm{i} \theta} - 1 = \mathrm{e} ^ {\mathrm{i} \theta / 2} \mathrm{e} ^ {\mathrm{i} \theta / 2} - \mathrm{e} ^ {\mathrm{i} \theta / 2} \mathrm{e} ^ {- \mathrm{i} \theta / 2} = \left(\mathrm{e} ^ {\mathrm{i} \theta / 2} - \mathrm{e} ^ {- \mathrm{i} \theta / 2}\right) \mathrm{e} ^ {\mathrm{i} \theta / 2} = 2 \mathrm{i} \sin \left(\frac {\theta}{2}\right) \mathrm{e} ^ {\mathrm{i} \theta / 2}
$$

car sin $\mathrm { ( \theta / 2 ) ~ = ~ ( \mathrm { e } ^ { i \theta / 2 } ~ - ~ \mathrm { e } ^ { - i \theta / 2 } ) / ( 2 i ) }$ (deuxième formule d'Euler) . Puisque $\mathrm { i } = \mathrm { e } ^ { \mathrm { i } \pi / 2 }$ , on obtient finalement l'égalité 

$$
\boxed {\mathrm{e} ^ {\mathrm{i} \theta} - 1 = 2 \sin \left(\frac {\theta}{2}\right) \mathrm{e} ^ {\mathrm{i} (\theta + \pi) / 2}.}\tag{5}
$$

Soient $\theta$ et $\varphi$ deux réels . En utilisant les deux décompostions suivantes : 

$$
\theta - \frac {\theta + \varphi}{2} + \frac {\theta - \varphi}{2} \quad \text { et } \quad \varphi = \frac {\theta + \varphi}{2} - \frac {\theta - \varphi}{2},
$$

on obtient : 

$$
\boxed {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {\mathrm{i} \varphi} = 2 \cos \left(\frac {\theta - \varphi}{2}\right) \mathrm{e} ^ {\mathrm{i} (\theta + \varphi) / 2}.}\tag{6}
$$

Lorsque l'on écrit un nombre complexe z sous la forme $r \mathrm { e } ^ { \mathrm { i } \theta }$ avec $r \in \mathbb { R } ^ { * }$ et $\theta \in \mathbb { R }$ ' la forme obtenue n'est pas nécessairement la forme polaire de z. C 'est le cas si $\boldsymbol { r }$ est positif. En revanche, si $_ r$ est négatif, alors $- r \in \mathbb { R } _ { + } ^ { * }$ et 

$$
r \mathrm{e} ^ {\mathrm{i} \theta} = - (- r) \mathrm{e} ^ {\mathrm{i} \theta} = (- r) \mathrm{e} ^ {\mathrm{i} \pi} \mathrm{e} ^ {\mathrm{i} \theta}
$$

car $\mathrm { e } ^ { \mathrm { i } \pi } = - 1$ . L'écriture polaire de z est alors $( - r ) \mathrm { e } ^ { \mathrm { i } ( \theta + \pi ) }$ 

Par exemple, l'écriture polaire du nombre complexe $z = \mathrm { e } ^ { \mathrm { i } \theta } + 1$ se déduit de l'égalité ( 4) en discutant sur le signe du terme $\cos ( \theta / 2 )$ 

- Si cos $\left( \theta / 2 \right) > 0 ,$ c'est-à-dire si $\theta \in ] - \pi + 4 k \pi , \pi + 4 k \pi [$ avec $k \in \mathbb { Z }$ , alors $| z | = 2 \cos ( \theta / 2 ) \mathrm { e t } \mathrm { A r g } z \equiv \theta / 2 [ 2 \pi ]$ 

- Si cos(B/2) < 0, c'est-à-dire si $\theta \ \in ] \pi + 4 k \pi , 3 \pi + 4 k \pi [ \ \mathrm { a v e c } \ k \in \mathbb { Z } _ { \mathrm { : } }$ , alors $| z | = - 2 \cos ( \theta / 2 ) { \mathrm { ~ e t ~ } } \operatorname { A r g } z \equiv \theta / 2 + \pi \left[ 2 \pi \right] .$ 

Une discussion analogue s'impose si l'on désire obtenir les formes polaires des nombres complexes donnés par (5) et (6) . 

## 4.3.4 Représentation géométrique

En rapportant le plan euclidien $\mathcal { P }$ au repère orthonormé direct $\mathcal { R } = ( O ; \overrightarrow { O I } , \overrightarrow { O J } )$ on associe au nombre complexe $z = x + \mathrm { i } y$ , avec x et y réels, le point M du plan ${ \mathcal P } ,$ d’abscisse x et d’ordonnée y par rapport au repère R. Le plan P est plan complexe diagramme d 'Argand français (mais suisse d’origine) Jean-Robert Argand (né en 1768 à Genève, dé- cédé en <sub>1822</sub> à Paris) . <sub>A</sub> chaque nombre complexe correspond un point et un seul du plan complexe et, réciproquement, à chaque point du plan complexe correspond un nombre complexe et un seul. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/2311820724a5fcadfe6c849ee5b7db592935ce6bd6b8294d1814f2c52ff199c0.jpg)



Fig. 1 Représentation du nombre complexe $z ,$ , de module $| z |$ et d'argument $\mathbf { A r g } ( z )$ , dans le plan complexe.


Soit M le point du plan $\mathcal { P }$ associé au nombre complexe $z \in \mathbb { C }$ . Le complexe z <sup>est</sup> <sup>appelé</sup> l'afixe <sup>du</sup> <sup>point</sup> NI. <sup>De</sup> <sup>plus,</sup> $| z |$ représente la longueur du vecteur $\overrightarrow { O M }$ -> et $\operatorname { A r g } ( z )$ représente la mesure en radians de l’angle orienté $\widehat { I O M }$ , <sup>c'est-à-</sup> dire de l'angle que fait le vecteur $\overrightarrow { O M }$ _, avec l'axe des abscisses. Réciproquement, le point M est appelé <sub>l'image</sub> du complexe z, ce que l'on note : $M ( z )$ . L'axe des abscisses représente l’ensemble R des nombres réels. On l’appelle l’axe réel. L'image du nombre complexe <sub>1</sub> est le point <sub>I</sub> de coordonnées <sub>( 1 ,</sub> <sub>0)</sub> dans le repère R. L'axe des ordonnées représente l'ensemble i!R des imaginaires purs. On l'appelle <sub>l'axe</sub> <sub>imaginaire.</sub> L'image de l'unité imaginaire i est le point <sub>J</sub> de coordonnées <sub>(0,</sub> <sub>1 )</sub> dans le repère R. 

Soient M et $M ^ { \prime }$ deux points du plan P d'afixes respectives $z \neq 0$ et $z ^ { \prime } \neq 0$ On a les propriétés suivantes (voir la figure <sub>2) .</sub> 

<sup>- Les</sup> <sup>points</sup> NI <sup>et</sup> $M ^ { \prime }$ sont symétriques par rapport au point <sub>0</sub> si et seulement s i , $z ^ { \prime } = - z$ ou, de manière équivalente, $\vert z ^ { \prime } \vert = \vert z \vert$ et $\operatorname { A r g } ( z ^ { \prime } ) \equiv \operatorname { A r g } ( z ) +$ 7r [2n] . 

- Les points M et $M ^ { \prime }$ sont symétriques par rapport à l'axe réel si et seulement s i , $z ^ { \prime } = \overline { { z } } \mathrm { o u }$ , de manière équivalente, $| z ^ { \prime } | = | z |$ et $\operatorname { A r g } ( z ^ { \prime } ) \equiv - \operatorname { A r g } ( z )$ [2n] . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/e5aff91a378994147c537128a0bd7eed2ea31cd1f620ef213d55fde1184990b6.jpg)



Fig. 2 Points symétriques par rapport à l'origine (dessin de gauche) , par rapport à l'axe réel (dessin du centre) , par rapport à l'axe imaginaire (dessin de droite) .


– Les points M et $M ^ { \prime }$ sont symétriques par rapport à l’axe imaginaire si et seulement si, $z ^ { \prime } = - \overline { { z } }$ ou, de manière équivalente, si $\begin{array} { l } { | z ^ { \prime } | ~ = ~ | z | } \end{array}$ et $\operatorname { A r g } ( z ^ { \prime } ) \equiv \pi - \operatorname { A r g } \left( z \right) \left[ 2 \pi \right]$ 

## 4.4 Racines d'un nombre complexe

## 4.4.1 Racines deuxièmes d'un nombre complexe

<sub>D ÉFINITION</sub> <sub>4.6</sub> Soient <sub>a</sub> et b deux réels. On appelle <sub>racine</sub> <sub>deuxième</sub> du nombre complexe $a + \mathrm { i } b$ tout nombre complexe vérifiant : 

$$
z ^ {2} = a + \mathrm{i} b.
$$

Cherchons les racines deuxièmes du nombre complexe $Z = a + \mathrm { i } b .$ 

Supposons $Z = 0$ <sub>.</sub> Rappelons que $\mathbb { C }$ ne possède pas de diviseur de zéro (puisque c'est un corps) . Ainsi, l'unique racine deuxième de <sub>0</sub> est <sub>O.</sub> 

Supposons désormais $Z \neq 0$ <sub>.</sub> Considérons dans un premier temps le cas où $b = 0$ <sub>,</sub> c'est-à-dire le cas où $Z = a$ avec $a \in \mathbb { R } ^ { * }$ (le cas où $Z = 0$ a déjà été traité) . Considérons les deux cas : $a > 0$ et $a < 0$ 

- s i $a > 0$ alors les racines deuxièmes $z _ { 1 }$ et $z _ { 2 }$ du nombre réel positif <sub>a</sub> sont la racine carrée de $a , z _ { 1 } = { \sqrt { a } }$ , et son opposé, $z _ { 2 } = - { \sqrt { a } }$ . On a donc $: z _ { 1 } = - z _ { 2 }$ et $z _ { 1 } \neq z _ { 2 }$ 

- si $a < 0$ alors $z _ { 1 } = . \mathrm { i } \sqrt { - a }$ et $z _ { 2 } = - \mathrm { i } \sqrt { - a }$ sont les deux racines deuxièmes de $Z .$ <sub>.</sub> En efet, 

$$
\left(\mathrm{i} \sqrt {- a}\right) \times \left(\mathrm{i} \sqrt {- a}\right) = \mathrm{i} ^ {2} \times \left(\sqrt {- a}\right) ^ {2} = - (- a) = a,
$$

$$
\left(- \mathrm{i} \sqrt {- a}\right) \times \left(- \mathrm{i} \sqrt {- a}\right) = (- \mathrm{i}) ^ {2} \times \left(\sqrt {- a}\right) ^ {2} = - (- a) = a.
$$

On a encore : $z _ { 1 } = - z _ { 2 } \cot z _ { 1 } \neq z _ { 2 }$ 

Considérons maintenant le cas où $b \neq 0 , { \mathrm { ~ c } } ^ { \prime } { \mathrm { e s t - a - d i r e } }$ le cas où $Z \in \mathbb { C } \setminus$ <sub>lR</sub> et recherchons les racines deuxièmes de $z$ sous la forme $z = x + \mathrm { i } y$ où <sub>x</sub> et <sub>y</sub> désignent deux réels. On a les équivalences suivantes : 

$$
z ^ {2} = Z \quad \Longleftrightarrow \quad (x + \mathrm{i} y) ^ {2} = a + \mathrm{i} b \quad \Longleftrightarrow \quad x ^ {2} - y ^ {2} + 2 \mathrm{i} x y = a + \mathrm{i} b.
$$

En considérant le module, on peut aussi écrire $| z ^ { 2 } | = | z | ^ { 2 } = | Z |$ <sub>,</sub> c 'est-à-dire : 

$$
x ^ {2} + y ^ {2} = \sqrt {a ^ {2} + b ^ {2}}
$$

car $| z | ^ { 2 } = x ^ { 2 } + y ^ { 2 }$ et $| Z | = { \sqrt { a ^ { 2 } + b ^ { 2 } } }$ <sub>.</sub> On obtient alors le système de trois équations suivant : 

$$
\left\{ \begin{array}{l l} x ^ {2} - y ^ {2} = a \\ 2 x y = b \\ x ^ {2} + y ^ {2} = \sqrt {a ^ {2} + b ^ {2}} \end{array} \right..
$$

On déduit facilement de la première égalité et de la troisième égalité : 

$$
x ^ {2} = \frac {1}{2} \left(a + \sqrt {a ^ {2} + b ^ {2}}\right) \quad \text {et} \quad y ^ {2} = \frac {1}{2} \left(- a + \sqrt {a ^ {2} + b ^ {2}}\right).
$$

Posons alors : $\begin{array} { r } { \alpha = \frac { 1 } { 2 } \left( a + \sqrt { a ^ { 2 } + b ^ { 2 } } \right) } \end{array}$ et $\begin{array} { r } { \beta = \frac { 1 } { 2 } \left( - a + \sqrt { { a } ^ { 2 } + b ^ { 2 } } \right) } \end{array}$ <sub>.</sub> Les deux réels <sub>a</sub> et $\beta$ ainsi définis sont positifs puisque $x ^ { 2 } \overset { \cdot } { = } \alpha$ et $y ^ { 2 } = \beta$ . On en déduit : 

$$
x = \pm \sqrt {\alpha} \quad \mathrm{et} \quad y = \pm \sqrt {\beta}.
$$

Il y a donc quatre solutions envisageables qui sont les quatre couples suivants : $( { \sqrt { \alpha } } , { \sqrt { \beta } } ) , ( - { \sqrt { \alpha } } , { \sqrt { \beta } } ) , ( { \sqrt { \alpha } } , - { \sqrt { \beta } } )$ et $( - \sqrt { \alpha } , - \sqrt { \beta } )$ <sub>.</sub> Il reste à satisfaire la deuxième égalité $\left( 2 x y = b \right)$ <sub>.</sub> On vérifie que l'on a : 

$$
2 \sqrt {\alpha} \sqrt {\beta} = 2 \sqrt {\frac {1}{2} \left(a + \sqrt {a ^ {2} + b ^ {2}}\right)} \sqrt {\frac {1}{2} \left(- a + \sqrt {a ^ {2} + b ^ {2}}\right)} = \sqrt {b ^ {2}} = | b |.
$$

Considérons les cas : $b > 0$ et $b < 0$ (le cas où $b = 0$ a déjà été traité) . 

- Si $b > 0$ (c'est-à-dire si $| b | = b )$ alors $2 { \sqrt { \alpha } } { \sqrt { \beta } } = b .$ <sub>.</sub> Par conséquent, seuls les deux couples $( { \sqrt { \alpha } } , { \sqrt { \beta } } ) { \mathrm { ~ e t ~ } } ( - { \sqrt { \alpha } } , - { \sqrt { \beta } } )$ vérifient la deuxième équation du système. Les racines deuxièmes de <sub>Z</sub> sont donc : 

$$
z _ {1} = \sqrt {\alpha} + \mathrm{i} \sqrt {\beta} \quad \text {et} \quad z _ {2} = - \sqrt {\alpha} - \mathrm{i} \sqrt {\beta}.
$$

- Si $b < 0$ (c'est-à-dire si $| b | = - b )$ alors $2 { \sqrt { \alpha } } { \sqrt { \beta } } = - b .$ <sub>.</sub> Ce sont cette fois-ci les deux couples $( { \sqrt { \alpha } } , - { \sqrt { \beta } } )$ et $( - \sqrt { \alpha } , \sqrt { \beta } )$ qui vérifient la deuxième équation du système. Les racines deuxièmes de $z$ sont donc : 

$$
z _ {1} = \sqrt {\alpha} - \mathrm{i} \sqrt {\beta} \quad \text { et } \quad z _ {2} = - \sqrt {\alpha} + \mathrm{i} \sqrt {\beta}.
$$

Dans les deux cas, $z _ { 1 } = - z _ { 2 }$ et $z _ { 1 } \neq z _ { 2 }$ <sub>.</sub> On a démontré la proposition suivante. 

PROPOSITION 4. 7 Tout nombre complexe non nul possède exactement deux racines deuxièmes distinctes et opposées l 'une de l 'autre. 

## Remarques

1 . <sup>Nous</sup> <sup>verrons</sup> <sup>au</sup> <sup>paragraphe</sup> 4.4.3 (<sup>voir</sup> <sup>la</sup> <sup>remarque</sup> <sup>page</sup> 154) <sup>une</sup> <sup>méthode</sup> rapide permettant de trouver les formes polaires des deux racines deuxièmes d’un nombre complexe lorsque ce dernier sera lui-même écrit sous forme polaire 

2. Les racines deuxièmes d'un nombre complexe sont aussi appelées racines carrées de ce nombre complexe. Pour signifier que $z _ { 1 }$ et $z _ { 2 }$ sont les racines carrées d'un nombre complexe $z ,$ <sub>,</sub> nous n'utiliserons pas le symbole $\sqrt { \phantom { b } }$ mais nous écrirons plutôt que $z _ { 1 }$ et $z _ { 2 }$ vérifient les égalités : 

$$
(z _ {1}) ^ {2} = Z \quad \mathrm{et} \quad (z _ {2}) ^ {2} = Z.
$$

<sup>En</sup> <sup>efet,</sup> <sup>conformément</sup> à <sup>la</sup> <sup>proposition</sup> 3. 1 1 (<sup>donnée</sup> <sup>en</sup> <sup>page</sup> 1 1 1 ) , <sup>nous</sup> $\mathrm { r } \acute { \mathrm { e } } { } -$ servons l'usage du symbole $\sqrt { \mathbf { \beta } } ^ { - \mathrm { ~ a ~ } }$ la représentation de l’unique racine carrée <sup>positive</sup> (<sup>ou</sup> <sup>nulle</sup>) <sup>d'un</sup> <sup>nombre</sup> <sup>réel</sup> <sup>positif</sup> (<sup>ou</sup> <sup>nul</sup>) <sup>.</sup> <sup>Nous</sup> <sup>l'utiliserons</sup> <sup>donc</sup> dans le cas où le complexe $Z$ est un nombre réel positif pour représenter, parmi les deux racines deuxièmes, celle qui est positive, l'autre s'écrivant comme son opposé. 

## Exemples

1. La méthode générale permettant de calculer les racines deuxièmes d’un nombre complexe est celle qui est présentée en préambule à la proposition 4.7. Nous l'appliquons pour calculer les racines deuxièmes de $- 3 - 4 \mathrm { i } .$ . Nous les recherchons sous la forme cartésienne <sub>x</sub> <sub>+</sub> iy avec $( x , y ) \in \mathbb { R } ^ { 2 }$ En identifiant les parties réelles et les parties imaginaires dans l’égalité 

$$
(x + \mathrm{i} y) ^ {2} = - 3 - 4 \mathrm{i},
$$

et en considérant les modules, on obtient le système de trois équations suivant 

$$
\left\{ \begin{array}{l l} x ^ {2} - y ^ {2} = - 3 \\ 2 x y = - 4 \\ x ^ {2} + y ^ {2} = \sqrt {(- 3) ^ {2} + (- 4) ^ {2}} = 5 \end{array} \right.
$$

dont on déduit $x ^ { 2 } = 1$ et $y ^ { 2 } = 4 ,$ d'où $x = \pm { \sqrt { 1 } } = \pm 1$ et $y = \pm { \sqrt { 4 } } = \pm 2$ Parmi les quatre couples $( 1 , 2 ) , ( - 1 , 2 ) , ( 1 , - 2 )$ <sup>et</sup> ( <sup>- 1 ,</sup> <sup>-2</sup>) <sup>,</sup> <sup>seuls</sup> <sup>les</sup> <sup>couples</sup> ( - 1 , <sup>2</sup> ) <sup>et</sup> $( 1 , - 2 )$ vérifient l'égalité <sub>2xy</sub> <sub>=</sub> <sub>-4.</sub> Les racines deuxièmes de <sub>-3</sub> - 4i sont donc les deux nombres complexes $z _ { 1 } = - 1 + 2 \mathrm { i } \mathrm { e t } z _ { 2 } = 1 - 2 \mathrm { i }$ . Elles sont opposées l'une de l'autre. 

<sub>2.</sub> L'obtention des racines deuxièmes de <sub>- 16</sub> est immédiate car <sub>- 1 6</sub> est un nombre réel négatif. Ses racines deuxièmes sont les deux nombres imaginaires urs $z _ { 1 } = { \mathrm { i } } { \sqrt { - ( - 1 6 ) } } = 4 { \mathrm { i } } { \mathrm { e t } } z _ { 2 } = - { \mathrm { i } } { \sqrt { - ( - 1 6 ) } } = - 4 { \mathrm { i } }$ . On $\mathfrak { a } : z _ { 2 } = - z _ { 1 }$ 

<sub>3.</sub> De même, l'obtention des racines deuxièmes du nombre réel positif <sub>4</sub> est immédiate. Ses racines deuxièmes sont les deux nombres réels $z _ { 1 } = { \sqrt { 4 } } = 2$ et $z _ { 2 } = - { \sqrt { 4 } } = - 2$ . On a encore : $z _ { 2 } = - z _ { 1 }$ 

<sub>Remarque</sub> Comme cela a été illustré dans les deux derniers exemples, le <sup>calcul</sup> <sup>des</sup> <sup>racines</sup> <sup>deuxièmes</sup> <sup>d'un</sup> <sup>nombre</sup> <sup>réel</sup> (<sup>qu'il</sup> <sup>soit</sup> <sup>positif</sup> <sup>ou</sup> <sup>négatif</sup>) <sup>est</sup> immédiat puisqu’il ne nécessite pas la résolution d’un système de trois équations comme dans le premier exemple. Toutefois, un calcul analogue <sub>à</sub> celui mené dans le premier exemple, bien que lourd et inutile dans le cas présent, nous conduit au même résultat. Par exemple, pour calculer les deux racines deuxièmes de —16, on peut résoudre le système de trois équations suivant : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/fbea6203a1ca6d463dcb7feebb6e2aff707c80b565f678d55d5badffa04398ae.jpg)



Fig. 3 Représentation dans le plan complexe des points d'afixe z (par des disques noirs $\langle \langle \bullet \rangle \rangle$ et des points d'afixe Z (par des disques blancs « o » ) où $z ^ { 2 } = Z$ avec $Z = - 3 - 4 i$ (dessin de gauche) , $Z = - 1 6$ (dessin du centre) , $Z = 4$ (dessin de droite) .


$$
\left\{ \begin{array}{l l} x ^ {2} - y ^ {2} = - 1 6 \\ 2 x y = 0 \\ x ^ {2} + y ^ {2} = \sqrt {(- 1 6) ^ {2}} = 1 6 \end{array} \right.
$$

dont on déduit $x ^ { 2 } = 0$ et $y ^ { 2 } = 1 6$ <sub>,</sub> d'où $x = 0$ e t $y = \pm { \sqrt { 1 6 } } = \pm 4$ . Il n'y a cette fois-ci que deux couples <sub>(0,</sub> <sub>4)</sub> et $( 0 , - 4 )$ <sub>.</sub> Ils vérifient tous les deux l'égalité $2 x y = 0$ <sub>.</sub> On retrouve donc bien que les racines deuxièmes de <sub>- 16</sub> sont $z _ { 1 } = 4 \mathrm { i }$ et $z _ { 2 } = - 4 \mathrm { i }$ 

## 4.4.2 Calcul algébrique des racines d'un trinôme

On s'intéresse <sub>à</sub> présent <sub>à</sub> la résolution de l'équation du second degré 

$$
a z ^ {2} + b z + c = 0\tag{7}
$$

d'inconnue $z \in \mathbb { C }$ et où <sub>a,</sub> <sub>b</sub> et <sub>c</sub> sont des complexes fixés , avec $a \neq 0 .$ Toute solution sera qualifiée de <sub>racine</sub> <sub>du</sub> <sub>trinôme</sub> $a { \bar { z } } ^ { 2 } + b z + c .$ On commence par écrire le trinôme sous sa <sub>forme</sub> <sub>canonique</sub> <sub>:</sub> 

$$
a z ^ {2} + b z + c = a \left[ \left(z + \frac {b}{2 a}\right) ^ {2} - \frac {b ^ {2} - 4 a c}{4 a ^ {2}} \right].
$$

On note $\Delta = b ^ { 2 } - 4 a c$ . <sup>On</sup> <sup>l'appelle</sup> <sup>le</sup> discriminant <sup>du</sup> <sup>trinôme</sup> (<sup>c'est</sup> <sup>un</sup> <sup>nombre</sup> complexe<sub>)</sub> . En posant $Z = z + b / ( 2 a )$ <sub>,</sub> <sub>(7)</sub> s'écrit : 

$$
a \left[ Z ^ {2} - \frac {\Delta}{4 a ^ {2}} \right] = 0
$$

ou encore, puisque $a \neq 0 ,$ 

$$
Z ^ {2} = \frac {\Delta}{4 a ^ {2}}.
$$

Le problème de la résolution dans <C de <sub>(7)</sub> se ramène ainsi au calcul des deux ra cines deuxièmes du nombre complexe $\Delta , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } } { \mathrm { \hat { a } - d i r e } }$ au calcul des deux nombres complexes $\delta$ et $\delta ^ { \prime }$ vérifiant : $\delta ^ { 2 } = ( \delta ^ { \prime } ) ^ { 2 } = \Delta .$ <sub>.</sub> Bien sûr , $\delta = \delta ^ { \prime } = 0 \mathrm { \ s i \ } \Delta = 0$ D 'après la proposition <sub>4.7,</sub> le calcul d'une seule racine deuxième $\delta$ de $\Delta$ est sufisant car l'autre racine deuxième, $\delta ^ { \prime }$ <sub>,</sub> est l'opposé de $\delta .$ Les solutions de l’équation $\textstyle Z ^ { 2 } = \Delta / 4 a ^ { 2 }$ d'inconnue $Z \in \mathbb { C }$ sont : 

$$
Z _ {1} = \frac {\delta}{2 a} \quad \text {et} \quad Z _ {2} = - \frac {\delta}{2 a}.
$$

On en déduit alors les deux solutions de <sub>(7) .</sub> Ce sont les deux complexes 

$$
z _ {1} = \frac {- b + \delta}{2 a} \quad \text { et } \quad z _ {2} = \frac {- b - \delta}{2 a}.
$$

Ces deux solutions sont distinctes si $\Delta \neq 0$ et égales si $\Delta = 0$ <sub>.</sub> On a d'une part : 

$$
z _ {1} + z _ {2} = \frac {- b + \delta}{2 a} + \frac {- b - \delta}{2 a} = - \frac {b}{a}.
$$

D 'autre part, on a : 

$$
z _ {1} \times z _ {2} = \left(\frac {- b + \delta}{2 a}\right) \left(\frac {- b - \delta}{2 a}\right) = \frac {b ^ {2} - \delta^ {2}}{4 a ^ {2}} = \frac {b ^ {2} - \Delta}{4 a ^ {2}}.
$$

$\mathrm { O r } , \Delta = b ^ { 2 } - 4 a c .$ <sub>.</sub> Ainsi , 

$$
z _ {1} \times z _ {2} = \frac {c}{a}.
$$

Les relations $z _ { 1 } + z _ { 2 } = - b / a$ et $z _ { 1 } \times z _ { 2 } = c / a$ sont connues sous le nom de formules de Viète. En notant $s = z _ { 1 } + z _ { 2 }$ et $p = z _ { 1 } \times z _ { 2 }$ <sub>,</sub> on obtient la factorisation suivante : 

$$
a z ^ {2} + b z + c = a \left(z ^ {2} - s z + p\right).
$$

## PROPOSITION 4.8 Toute équation d 'inconnue $z \in \mathbb { C }$ de la forme

$$
a z ^ {2} + b z + c = 0
$$

avec $^ { a , }$ b et $c$ appartenant à $\mathbb { C } , \mathrm { ~ } a \mathrm { ~ } \neq \mathrm { ~ } 0 ,$ possède pour solution les nombres complexes $z _ { 1 }$ et $z _ { 2 }$ définis par 

$$
z _ {1} = \frac {- b + \delta}{2 a} \qquad e t \qquad z _ {2} = \frac {- b - \delta}{2 a}
$$

où $\delta$ est une racine deuxième du nombre complexe $\Delta = b ^ { 2 } -$ 4ac (appelé le discriminant du trinôme $a z ^ { 2 } + b z + c )$ . Si $\Delta \neq 0$ alors $z _ { 1 } \neq z _ { 2 }$ (les racines sont distinctes) et si $\Delta = 0$ alors $z _ { 1 } = z _ { 2 }$ (on dit que les racines sont confondues) . De plus, 

$$
z _ {1} + z _ {2} = - \frac {b}{a} \qquad e t \qquad z _ {1} \times z _ {2} = \frac {c}{a}.
$$

Lorsque les deux racines du trinôme $a z ^ { 2 } + b z + c$ sont confondues, on dit que le trinôme possède une racine double. On dira aussi que la racine est de multiplicité 2. 

Remarquons que s’il a été établi que les deux racines deuxièmes d’un nombre complexe non nul étaient opposées, il $\mathbf { n } ^ { \prime } \mathbf { y }$ a en revanche aucune raison pour qu'en général les racines d’un trinôme $a z ^ { 2 } + b z + c$ le soient, comme l’illustrent les exemples suivants. 

## Exemples

1. <sup>Le</sup> <sup>discriminant</sup> <sup>de</sup> <sup>l'équation</sup> $z ^ { 2 } - 3 z + 3 + \mathrm { i } = 0$ est le nombre complexe 

$$
\Delta = (- 3) ^ {2} - 4 (3 + \mathrm{i}) = - 3 - 4 \mathrm{i}.
$$

Comme nous l'avons vu précédemment, une de ses deux racines deuxièmes est le nombre complexe $\delta = - 1 + 2 \mathrm { i }$ car $( - 1 + 2 \mathrm { i } ) ^ { 2 } = - 3 - 4 \mathrm { i }$ . Les deux solutions de l’équation $z ^ { 2 } - 3 z + 3 + \mathrm { i } = 0$ s’écrivent ainsi: 

$$
z _ {1} = \frac {3 + (- 1 + 2 \mathrm{i})}{2} = 1 + \mathrm{i} \quad \text {et} \quad z _ {2} = \frac {3 - (- 1 + 2 \mathrm{i})}{2} = 2 - \mathrm{i}.
$$

2. Soit l’équation du second degré à coefficients réels $z ^ { 2 } + 2 z + 5 = 0$ . Une des deux racines deuxièmes du discriminant $\Delta = - 1 6$ est le nombre complexe imaginaire pur $\delta = 4 \mathrm { i } \ \mathrm { c a r } \ ( 4 \mathrm { i } ) ^ { 2 } = - 1 6$ . Les solutions de $z ^ { 2 } + 2 z + 5 = 0$ s 'écrivent : 

$$
z _ {1} = \frac {- 2 + 4 \mathrm{i}}{2} = - 1 + 2 \mathrm{i} \quad \text {et} \quad z _ {2} = \frac {- 2 - 4 \mathrm{i}}{2} = - 1 - 2 \mathrm{i}.
$$

On remarque que $z _ { 2 } = { \overline { { z _ { 1 } } } }$ . Nous verrons au chapitre 6 que cela vient du fait que l’équation considérée est à coefficients réels (voir la proposition 6.9, page 252). 

## EXERCICE 2

1 - <sup>Résoudre</sup> <sup>dans</sup> C <sup>l'équation</sup> $( 3 + \mathrm { i } ) z ^ { 2 } - ( 8 + 6 \mathrm { i } ) z + 2 5 + 5 \mathrm { i } = 0 .$ 

2 - On considère dans <sub>C</sub> l'équation 

$$
\mathrm{(E)} \quad z ^ {3} - (5 + 3 \mathrm{i}) z ^ {2} + (5 + 8 \mathrm{i}) z - 1 - 5 \mathrm{i} = 0.
$$

Trouver une racine évidente a de (E) . En déduire $a , b , c$ tels que 

$$
z ^ {3} - (5 + 3 \mathrm{i}) z ^ {2} + (5 + 8 \mathrm{i}) z - 1 - 5 \mathrm{i} = (z - \alpha) (a z ^ {2} + b z + c).
$$

Résoudre complètement (E) . 

## 4.4.3 Racines n-ièmes d'un nombre complexe

<sub>D ÉFINITION</sub> <sub>4.</sub> <sub>7</sub> Soient a et b deux réels. Pour tout $n \in \mathbb { N } ^ { \ast }$ , on appelle racine n-ième du nombre complexe $a + \mathrm { i } b$ tout nombre complexe z vérifiant : 

$$
z ^ {n} = a + \mathrm{i} b.
$$

On retrouve pour $n = 2$ la définition d'une racine deuxième ou <sub>racine</sub> <sub>carrée.</sub> Une racine troisième est aussi appelée racine cubique. En particulier, on appelle racine n-ième de l 'unité z 

$$
z ^ {n} = 1.
$$

De toute évidence, le nombre <sub>1</sub> est racine n-ième de l'unité pour tout $n \in \mathbb { N } ^ { * }$ En particulier, si n est pair alors -1 est aussi racine n-ième de l’unité puisque si $n = 2 p$ avec $p \in \mathbb { N } ^ { * }$ alors 

$$
(- 1) ^ {n} = (- 1) ^ {2 p} = \left((- 1) ^ {2}\right) ^ {p} = 1 ^ {p} = 1.
$$

Soit $n \in \mathbb { N } ^ { * }$ <sub>.</sub> Calculons les racines n-ièmes du nombre complexe $Z = a + \mathrm { i } b$ avec $^ { a }$ et b réels. Si $Z$ est nul alors l'unique racine n-ième est <sub>O.</sub> Supposons $Z$ non nul, c'est-à-dire $( a , b ) \neq ( 0 , 0 )$ <sub>.</sub> Nous commençons par écrire $Z$ sous forme polaire : $Z = \rho \mathrm { e } ^ { \mathrm { i } \theta }$ avec $\rho \in \mathbb { R } _ { + } ^ { * }$ et $\theta \in \mathbb { R }$ Notons <sub>z</sub> une racine n-ième de $Z$ et considérons sa forme polaire $: z = r \mathrm { e } ^ { \mathrm { i } \varphi }$ avec $r \in \mathbb { R } _ { + } ^ { * }$ et $\varphi \in \mathbb { R }$ Chercher $z \in \mathbb { C }$ tel que $z ^ { n } = Z$ équivaut à chercher le couple $( r , \varphi ) \in \mathbb { R } _ { + } ^ { * } \times \mathbb { R }$ tel que 

$$
\left(r \mathrm{e} ^ {\mathrm{i} \varphi}\right) ^ {n} = \rho \mathrm{e} ^ {\mathrm{i} \theta}.
$$

Suivant la formule de Moivre, $( r \mathrm { e } ^ { \mathrm { i } \varphi } ) ^ { n } = r ^ { n } \mathrm { e } ^ { \mathrm { i } n \varphi }$ <sub>< .</sub> On a les équivalences suivantes : 

$$
\begin{array}{r l} r ^ {n} \mathrm{e} ^ {\mathrm{i} n \varphi} = \rho \mathrm{e} ^ {\mathrm{i} \theta} & \Longleftrightarrow \left(r ^ {n} = \rho \quad \text {et} \quad n \varphi = \theta + 2 k \pi \text {avec} k \in \mathbb {Z}\right) \\ & \Longleftrightarrow \left(r = \sqrt [ n ]{\rho} \quad \text {et} \quad \varphi = \frac {\theta}{n} + \frac {2 k \pi}{n} \text {avec} k \in \mathbb {Z}\right). \end{array}
$$

D 'après la proposition 3 . 1 1 (voir page <sub>1 1 1 )</sub> le nombre réel strictement positif $_ r$ est déterminé de manière unique puisque $\rho$ est un nombre réel strictement positif. Les racines n-ièmes du nombre complexe non nul $Z = \rho \mathrm { e } ^ { \mathrm { i } \theta }$ s 'écrivent : 

$$
z _ {k} = \sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) \right] \quad \text { avec } k \in \mathbb {Z}.
$$

Leur module est ${ \sqrt [ n ] { \rho } } .$ . <sup>Il</sup> <sup>est</sup> <sup>indépendant</sup> <sup>de</sup> <sup>l'indice</sup> <sup>k.</sup> <sup>De</sup> <sup>plus,</sup> <sup>si</sup> <sup>k</sup> <sup>appartient</sup> ${ \dot { \mathrm { ~ a ~ } } } \{ 0 , \dots , n - 1 \}$ alors, pour tout $\ell \in \mathbb { Z } ,$ 

$$
\begin{array}{r l} & {\sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 (k + \ell n) \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 (k + \ell n) \pi}{n}\right) \right]} \\ & {= \sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 k \pi}{n} + 2 \ell \pi\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 k \pi}{n} + 2 \ell \pi\right) \right]} \\ & {= \sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) \right].} \end{array}
$$

On a ainsi vérifié que, pour tout $k \in \{ 0 , \ldots , n - 1 \}$ , 

$$
\forall \ell \in \mathbb {Z} z _ {k + \ell n} = z _ {k},
$$

ce qui montre que les racines n-ièmes de $Z = \rho \mathrm { e } ^ { \mathrm { i } \theta }$ sont en nombre fini : il y a en efet n racines distinctes les unes des autres . Ce sont les complexes $z _ { 0 } , \ldots ,$ $z _ { n - 1 }$ définis par 

$$
z _ {k} = \sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) \right] \text {   avec   } k \in \{0, \dots , n - 1 \}.
$$

Calculons maintenant l a somme de ces n racines n-ièmes. O n a : 

$$
\sum_ {k = 0} ^ {n - 1} z _ {k} = \sum_ {k = 0} ^ {n - 1} \sqrt [ n ]{\rho} \mathrm{e} ^ {\mathrm{i} (\theta / n + 2 k \pi / n)} = \sqrt [ n ]{\rho} \mathrm{e} ^ {\mathrm{i} \theta / n} \sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 \pi / n}\right) ^ {k}.
$$

Or, si $n \geqslant 2$ alors $\mathrm { e } ^ { \mathrm { i } 2 \pi / n } \ne 1$ . Ainsi, en appliquant la deuxième formule de la proposition 4 . 2 , on obtient : 

$$
\sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 \pi / n}\right) ^ {k} = \frac {1 - \left(\mathrm{e} ^ {\mathrm{i} 2 \pi / n}\right) ^ {n}}{1 - \mathrm{e} ^ {\mathrm{i} 2 \pi / n}} = \frac {1 - \mathrm{e} ^ {\mathrm{i} 2 \pi}}{1 - \mathrm{e} ^ {\mathrm{i} 2 \pi / n}} = 0
$$

car $\mathrm { e } ^ { \mathrm { i } 2 \pi } = \cos ( 2 \pi ) + \mathrm { i } \sin ( 2 \pi ) = 1$ . On en déduit que, pour $n \geqslant 2$ , la somme des n racines n-ièmes $\mathrm { \vec { d } } \mathrm { \tilde { u n } }$ nombre complexe non nul est nulle. 

P ROPOSITION 4.9 Tout nombre complexe Z non nul possède exactement n racines n -ièmes. Elles sont distinctes deux à deux et s 'écrivent : 

$$
z _ {k} = \sqrt [ n ]{\rho} \left[ \cos \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta}{n} + \frac {2 k \pi}{n}\right) \right]
$$

avec $k \in \{ 0 , \ldots , n - 1 \}$ , où $\rho \in \mathbb { R } _ { + } ^ { * }$ et $\theta \in \mathbb { R }$ désignent respectivement le module et l 'argument de Z . Si $n \geqslant 2$ alors 

$$
\sum_ {k = 0} ^ {n - 1} z _ {k} = 0.
$$

## Exemples

1 . Recherchons les racines troisièmes de $Z = ( { \sqrt { 2 } } + \mathrm { i } { \sqrt { 2 } } ) / 2$ sous forme polaire. Commençons par écrire $Z$ sous forme polaire : 

$$
Z = \frac {\sqrt {2}}{2} + \mathrm{i} \frac {\sqrt {2}}{2} = \cos {\frac {\pi}{4}} + \mathrm{i} \sin {\frac {\pi}{4}} = \mathrm{e} ^ {\mathrm{i} \pi / 4}.
$$

Soit $z = r \mathrm { e } ^ { \mathrm { i } \varphi }$ avec $r \in \mathbb { R } _ { + } ^ { * }$ et $\varphi \in \mathbb { R }$ On a les équivalences suivantes : 

$$
\begin{array}{r l} z ^ {3} = \frac {\sqrt {2}}{2} + \mathrm{i} \frac {\sqrt {2}}{2} & \Longleftrightarrow r ^ {3} \mathrm{e} ^ {\mathrm{i} 3 \varphi} = \mathrm{e} ^ {\mathrm{i} \pi / 4} \\ & \Longleftrightarrow \left(r ^ {3} = 1 \quad \text {et} \quad 3 \varphi = \frac {\pi}{4} + 2 k \pi \text {avec} k \in \mathbb {Z}\right) \\ & \Longleftrightarrow \left(r = 1 \quad \text {et} \quad \varphi = \frac {\pi}{1 2} + \frac {2 k \pi}{3} \text {avec} k \in \mathbb {Z}\right). \end{array}
$$

Les racines troisièmes de $Z = ( { \sqrt { 2 } } + \mathrm { i } { \sqrt { 2 } } ) / 2$ sont donc les complexes 

$$
z _ {k} = \cos \left(\frac {\pi}{1 2} + \frac {2 k \pi}{3}\right) + \mathrm{i} \sin \left(\frac {\pi}{1 2} + \frac {2 k \pi}{3}\right) \quad \text { avec } \quad k \in \{0, 1, 2 \},
$$

c'est-à-dire : $z _ { 0 } = \mathrm { e } ^ { \mathrm { i } \pi / 1 2 } , z _ { 1 } = \mathrm { e } ^ { \mathrm { i } 9 \pi / 1 2 }$ et $z _ { 2 } = \mathrm { e } ^ { \mathrm { i } 1 7 \pi / 1 2 } = \mathrm { e } ^ { - \mathrm { i } 7 \pi / 1 2 }$ . Leurs images sont représentées sur la figure 4 (dessin de gauche) . 

2. Calculons les racines quatrièmes (recherchées sous forme polaire) du nombre complexe $Z = - 1 6 = 1 6 \mathrm { e } ^ { \mathrm { i } \pi } \ \mathrm { c a r } \ - 1 = \mathrm { e } ^ { \mathrm { i } \pi }$ . Soit $z = r \mathrm { e } ^ { \mathrm { i } \varphi }$ avec $r \in \mathbb { R } _ { + } ^ { * }$ et $\varphi \in \mathbb { R }$ On en déduit les équivalences suivantes : 

$$
\begin{array}{r l} z ^ {4} = - 1 6 & \Longleftrightarrow r ^ {4} \mathrm{e} ^ {\mathrm{i} 4 \varphi} = 1 6 \mathrm{e} ^ {\mathrm{i} \pi} \\ & \Longleftrightarrow \left(r ^ {4} = 1 6 \text {et} 4 \varphi = \pi + 2 k \pi \text {avec} k \in \mathbb {Z}\right) \\ & \Longleftrightarrow \left(r = \sqrt [ 4 ]{1 6} = 2 \text {et} \varphi = \frac {\pi}{4} + \frac {k \pi}{2} \text {avec} k \in \mathbb {Z}\right). \end{array}
$$

Les racines quatrièmes de $Z = - 1 6$ sont donc les nombres complexes : 

$$
z _ {k} = 2 \left[ \cos \left(\frac {\pi}{4} + \frac {k \pi}{2}\right) + \mathrm{i} \sin \left(\frac {\pi}{4} + \frac {k \pi}{2}\right) \right] \quad \text { avec } k \in \{0, 1, 2, 3 \},
$$

c'est-à-dire les complexes $z _ { 0 } = 2 \mathrm { e } ^ { \mathrm { i } \pi / 4 } , z _ { 1 } = 2 \mathrm { e } ^ { \mathrm { i } 3 \pi / 4 } , z _ { 2 } = 2 \mathrm { e } ^ { \mathrm { i } 5 \pi / 4 } = 2 \mathrm { e } ^ { - \mathrm { i } 3 \pi / 4 }$ et $z _ { 3 } = 2 \mathrm { e } ^ { \mathrm { i } 7 \pi / 4 } = 2 \mathrm { e } ^ { - \mathrm { i } \overline { { \pi } } / 4 }$ . Les images sont représentées sur la figure 4 (dessin de droite) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/8bdc47d1bdf78766fe1b478576dac68b82752653920bf1c9d46db9aa8d769846.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/4b5f5fa5927fda16fdbf0d55a8102596970d3cc131cad7898fa088f5564ee881.jpg)



Représentation dans le plan complexe des images des racines cubiques de $( { \sqrt { 2 } } + \mathrm { i } { \sqrt { 2 } } ) / 2$ (dessin de gauche) et des racines quatrièmes de - 16 (dessin de droite) .


EXERCICE 3 Résoudre dans C les équations suivantes : 

$$
\begin{array}{l} 1 - z ^ {4} + 2 = 0, \\ 2 - z ^ {2} = \frac {1 + \mathrm{i}}{1 - \mathrm{i}}, \\ 3 - z ^ {6} - (1 - \mathrm{i}) z ^ {3} - \mathrm{i} = 0, \\ 4 - z ^ {7} = \overline {{z}}, \\ 5 - \left(\frac {z - \mathrm{i}}{z + \mathrm{i}}\right) ^ {3} + \left(\frac {z - \mathrm{i}}{z + \mathrm{i}}\right) ^ {2} + \frac {z - \mathrm{i}}{z + \mathrm{i}} + 1 = 0. \end{array}
$$

Remarque Les deux racines deuxièmes du nombre complexe $Z = \rho \mathrm { e } ^ { \mathrm { i } \theta }$ (avec $\rho \in \mathbb { R } _ { + } ^ { * }$ et $\theta \in \mathbb { R } )$ s'écrivent : 

$$
z _ {0} = \sqrt {\rho} \left(\cos \frac {\theta}{2} + \mathrm{i} \sin \frac {\theta}{2}\right) \quad \text {et} \quad z _ {1} = \sqrt {\rho} \left(\cos \left(\frac {\theta}{2} + \pi\right) + \mathrm{i} \sin \left(\frac {\theta}{2} + \pi\right)\right).
$$

Elles sont distinctes l 'une de l'autre et vérifient : 

$$
\begin{array}{r c l} z _ {1} & = & \sqrt {\rho} \left(\cos \left(\frac {\theta}{2} + \pi\right) + \mathrm{i} \sin \left(\frac {\theta}{2} + \pi\right)\right) \\ & = & \sqrt {\rho} \left(- \cos \frac {\theta}{2} - \mathrm{i} \sin \frac {\theta}{2}\right) = - \sqrt {\rho} \left(\cos \frac {\theta}{2} + \mathrm{i} \sin \frac {\theta}{2}\right) = - z _ {0}. \end{array}
$$

Nous retrouvons le résultat d e l a proposition 4.7, à savoir que tout nombre complexe non nul possède exactement deux racines deuxièmes distinctes l'une de l'autre et opposées l'une de l'autre. Par exemple, les deux racines carrées de - 1 6 (qui s'écrit sous la forme polaire $1 6 \mathrm { e } ^ { \mathrm { i } \pi } )$ sont 

$$
z _ {0} = 4 \left(\cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2}\right) = 4 \mathrm{i} \quad \text {et} \quad z _ {1} = 4 \left(\cos \frac {3 \pi}{2} + \mathrm{i} \sin \frac {3 \pi}{2}\right) = - 4 \mathrm{i}.
$$

Le résultat suivant est une conséquence directe de la proposition 4.9. 

COROLLAIRE 4.2 Pour tout entier naturel n non nul, il a exactement n racines n-ièmes de l 'unité. Elles sont distinctes deux à deux et s 'écrivent : 

$$
z _ {k} = \cos {\frac {2 k \pi}{n}} + \mathrm{i} \sin {\frac {2 k \pi}{n}} a v e c k \in \{0, \ldots , n - 1 \}.
$$

De plus, les racines n-ièmes de l 'unité non réelles sont deux à deux conjuguées. 

Démonstration Soit n un entier naturel non nul. Remarquons que le complexe 1 admet pour module 1 et pour argument principal O. D'après la proposition 4.9 (prendre $\rho = 1$ et $\theta = 0 )$ , les n racines n-ièmes $z _ { 0 } , \ldots , z _ { n - 1 }$ du nombre 1 s 'écrivent : $z _ { k } = \cos ( 2 k \pi / n ) + \mathrm { i } \sin ( 2 k \pi / n )$ avec $k \in \{ 0 , \ldots , n - 1 \}$ 

Ainsi, $z _ { 0 } = 1$ (on retrouve que 1 est une racine n-ième de l'unité) . En particulier , si $n \geqslant 1$ est un entier naturel pair, c'est-à-dire si $n = 2 p$ avec $p \in \mathbb { N } ^ { * }$ , alors la racine n-ième de l'unité correspondant à l 'indice <sub>p</sub> est - 1 puisque 

$$
z _ {p} = \cos {\frac {2 p \pi}{2 p}} + \mathrm{i} \sin {\frac {2 p \pi}{2 p}} = \cos \pi + \mathrm{i} \sin \pi = - 1.
$$

On a aussi $z _ { 0 } = z _ { n }$ et , pour tout $k \in \{ 0 , \ldots , n - 1 \}$ , 

$$
z _ {n - k} = \cos {\frac {2 (n - k) \pi}{n}} + \mathrm{i} \sin {\frac {2 (n - k) \pi}{n}} = \cos {\frac {2 k \pi}{n}} - \mathrm{i} \sin {\frac {2 k \pi}{n}} = \overline {{{{z _ {k}}}}}.
$$

Ainsi, pour tout k appartenant à $\{ 0 , \ldots , n - 1 \}$ , le nombre complexe $z _ { n - k }$ est le conjugué de $z _ { k }$ . <sub>En</sub> <sub>particulier,</sub> <sub>1</sub> <sub>est</sub> <sub>son</sub> <sub>propre</sub> <sub>conj ugué</sub> <sub>et</sub> <sub>si</sub> $n = 2 p$ avec $p \in \mathbb { N } ^ { \ast } \ ( \mathrm { c } ^ { \prime } \mathrm { e s t - \ a - d i r e }$ si n est pair) alors - 1 est aussi son propre conj ugué. D 

## Exemples

1 . Les racines cubiques de l 'unité sont les complexes 

$$
z _ {k} = \cos {\frac {2 k \pi}{3}} + \mathrm{i} \sin {\frac {2 k \pi}{3}} \quad \text { avec } \quad k \in \{0, 1, 2 \},
$$

c'est-à-dire $z _ { 0 } = 1 , z _ { 1 } = \mathrm { e } ^ { \mathrm { i } 2 \pi / 3 } = \mathrm { j } \mathrm { e t } z _ { 2 } = \mathrm { e } ^ { \mathrm { i } 4 \pi / 3 } = \mathrm { e } ^ { - \mathrm { i } 2 \pi / 3 } = \bar { \mathrm { j } } = \mathrm { j } ^ { 2 }$ . La racine $z _ { 0 } = 1$ est son propre conjugué. Les deux racines $z _ { 1 }$ et $z _ { 2 }$ sont conjuguées l'une de l'autre. Leurs images sont représentées sur la figure 5 (dessin de gauche) 

2. Les racines quatrièmes de l 'unité sont les complexes 

$$
z _ {k} = \cos {\frac {k \pi}{2}} + \mathrm{i} \sin {\frac {k \pi}{2}} \quad \mathrm{avec} \quad k \in \{0, 1, 2, 3 \},
$$

c'est-à-dire $z _ { 0 } = 1 , z _ { 1 } = \mathrm { e } ^ { \mathrm { i } \pi / 2 } = \mathrm { i } , z _ { 2 } = \mathrm { e } ^ { \mathrm { i } \pi } = - 1 \mathrm { e t } z _ { 3 } = \mathrm { e } ^ { \mathrm { i } 3 \pi / 2 } = \mathrm { e } ^ { - \mathrm { i } \pi } = - \mathrm { i }$ La racine $z _ { 0 } = 1$ est son propre conjugué. De même, la racine $z _ { 2 } = - 1$ est son propre conjugué. Les deux racines restantes sont conjuguées l'une de l'autre : $z _ { 3 } = - \mathrm { i } = \bar { \mathrm { i } } = \overline { { z _ { 1 } } }$ . Leurs images sont représentées sur la figure 5 (dessin du milieu) . 

3. Les racines cinquièmes de l'unité sont données par 

$$
z _ {k} = \cos \frac {2 k \pi}{5} + \mathrm{i} \sin \frac {2 k \pi}{5} \text {avec} k \in \{0, 1, 2, 3, 4 \},
$$

c'est-à-dire $z _ { 0 } = 1 , z _ { 1 } = \mathrm { e } ^ { \mathrm { i } 2 \pi / 5 } , z _ { 2 } = \mathrm { e } ^ { \mathrm { i } 4 \pi / 5 } ,$ 

$$
z _ {3} = \mathrm{e} ^ {\mathrm{i} 6 \pi / 5} = \mathrm{e} ^ {- \mathrm{i} 4 \pi / 5} \mathrm{et} z _ {4} = \mathrm{e} ^ {\mathrm{i} 8 \pi / 5} = \mathrm{e} ^ {- \mathrm{i} 2 \pi / 5}.
$$

À l'exception de l a racine $z _ { 0 } = 1$ qui est son propre conj ugué, les autres racines sont conjuguées deux à deux : 

$$
z _ {4} = \mathrm{e} ^ {- \mathrm{i} 2 \pi / 5} = \overline {{\mathrm{e} ^ {\mathrm{i} 2 \pi / 5}}} = \overline {{z _ {1}}} \quad \mathrm{et} \quad z _ {3} = \mathrm{e} ^ {- \mathrm{i} 4 \pi / 5} = \overline {{\mathrm{e} ^ {\mathrm{i} 4 \pi / 5}}} = \overline {{z _ {2}}}.
$$

Leurs images sont représentées sur la figure 5 (dessin de droite) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/f23f6558d08e6e78f803bc4df265b2051f166083c9b58e3418a58475c160b561.jpg)



Fig. 5 Représentation dans le plan complexe des images des racines cubiques de l'unité (dessin de gauche) , des racines quatrièmes de l'unité (dessin du centre) et des racines cinquièmes de l'unité (dessin de droite) .


EXERCICE 4 Soit n un entier naturel non nul. 

1 - Résoudre dans C l'équation $u ^ { 2 n } = 1$ . Possède-t-elle des solutions réelles ? 

2 - En déduire les solutions de l'équation (E) suivante : 

(E ) 

$$
(z + 1) ^ {2 n} - (1 - z) ^ {2 n} = 0.
$$

Vérifier que toutes les solutions sont des nombres complexes imaginaires purs . 

3 - En efectuant des changements d'indice, montrer que 

$$
\prod_ {k = n + 1} ^ {2 n - 1} \tan \left(\frac {k \pi}{2 n}\right) = \prod_ {k = 1} ^ {n - 1} \left[ - \tan \left(\frac {k \pi}{2 n}\right) \right], \quad \prod_ {k = 1} ^ {n - 1} \cos^ {2} \left(\frac {k \pi}{2 n}\right) = \prod_ {k = 1} ^ {n - 1} \sin^ {2} \left(\frac {k \pi}{2 n}\right).
$$

4 - Montrer que le produit des solutions non nulles de (E) vaut 1 . 

## Racine n-ième primitive de l'unité

Soient $z _ { 0 } , \ldots , z _ { n - 1 }$ les racines n-ièmes de l'unité. D 'après la formule de Moivre, on peut écrire, pour tout $k \in \{ 0 , \ldots , n - 1 \}$ , 

$$
z _ {k} = \cos {\frac {2 k \pi}{n}} + \mathrm{i} \sin {\frac {2 k \pi}{n}} = \left(\cos {\frac {2 \pi}{n}} + \mathrm{i} \sin {\frac {2 \pi}{n}}\right) ^ {k} = (\omega_ {n}) ^ {k}
$$

où le nombre complexe non nul $\omega _ { n }$ est défini par 

$$
\omega_ {n} \stackrel {d e f.} {=} \cos {\frac {2 \pi}{n}} + \mathrm{i} \sin {\frac {2 \pi}{n}}.
$$

Il est qualifié de racine n-ième primitive de l 'unité. Ainsi , pour tout entie naturel non nul $n ,$ chacune des racines n-ièmes de l'unité s'écrit comme une puissance de la racine primitive $\omega _ { n }$ En particulier, une racine cubique primitive de l'unité est le nombre complexe j défini par $\mathbf { j } = - 1 / 2 + \mathrm { i } \sqrt { 3 } / 2$ (voir l'exercice 1 ) e t une racine quatrième primitive d e l'unité est l'unité imaginaire i. 

Notons $\mathbb { U } _ { n }$ l'ensemble constitué des racines n-ièmes de l'unité. D 'après ce qu précède, 

$$
\mathbb {U} _ {n} = \left\{\left(\omega_ {n}\right) ^ {k} \mid k \in \{0, \dots , n - 1 \} \right\}.
$$

Par exemple, 

$$
- \mathbb {U} _ {1} = \{1 \},
$$

$$
- \mathbb {U} _ {2} = \{- 1, 1 \},
$$

$$
- \mathbb {U} _ {3} = \{1, j, j ^ {2} \},
$$

$$
- \mathbb {U} _ {4} = \{1, i, - 1, - i \},
$$

$$
- \mathbb {U} _ {5} = \left\{1, e ^ {i 2 \pi / 5}, e ^ {i 4 \pi / 5}, e ^ {- i 4 \pi / 5}, e ^ {- i 2 \pi / 5} \right\}.
$$

Soient $M _ { 0 } , M _ { 1 } , . . . , M _ { n - 1 }$ les points du plan complexe d'afixes respectives $z _ { 0 }$ $z _ { 1 } , \ldots , z _ { n - 1 }$ <sub>·</sub> Il est clair que ces points sont disposés sur le cercle unité du plan complexe (c'est-à-dire sur le cercle de rayon 1 et d'origine 0) et que les angles orientés $( \overrightarrow { O M _ { 0 } } , \overrightarrow { O M _ { 1 } } ) , ( \overrightarrow { O M _ { 1 } } , \overrightarrow { O M _ { 2 } } ) , \dots , ( \overrightarrow { O M _ { n - 1 } } , \overrightarrow { O M _ { 0 } } )$ ont tous $2 \pi / n$ pour mesure. Cela signifie que, pour tout $k \in \{ 1 , 2 , \ldots , n - 1 \}$ , le point $M _ { k }$ s'obtient à partir du point $M _ { k - 1 }$ en efectuant une rotation de centre $O$ et d'angle $2 \pi / n$ 3 le point $M _ { 0 }$ étant le point d'afixe 1 . 

Par conséquent, les points $M _ { 0 } , M _ { 1 } , \ldots , M _ { n - 1 }$ sont les n sommets d'un polygône régulier de n cotés inscrit dans le cercle unité et dont l 'un des sommets est le point d'afixe 1 . Nous en donnons des illlustrations pour n = 3, n = 4 et $n = 5$ sur la figure 5 . 

EXERCICE 5 Soit n u n entier naturel non nul. O n note $z _ { 0 } , z _ { 1 } , \ldots , z _ { n - 1 }$ les racines n-ièmes de l 'unité. 

1 - Calculer $S _ { q } = \sum _ { k = 0 } ^ { n - 1 } ( z _ { k } ) ^ { q }$ pour tout entier naturel $q .$ . 

2 - Montrer que $\sum _ { k = 0 } ^ { n - 1 } \left( z + \mathrm { e } ^ { \mathrm { i } 2 k \pi / n } \right) ^ { n } = n ( z ^ { n } + 1 )$ pour tout $z \in \mathbb { C }$ 

## 4.5 Application à la trigonométrie

## 4.5.1 Rappels des formules de trigonométrie

Commençons par donner, lorsque cela est possible, les valeurs de 

$$
\cos (a), \quad \sin (a), \quad \tan (a) = \frac {\sin (a)}{\cos (a)}, \quad \cot \mathrm{an} (a) = \frac {\cos (a)}{\sin (a)}
$$

en quelques valeurs particulières de a : 

<table><tr><td></td><td>0</td><td><eq>\pi/6</eq></td><td><eq>\pi/4</eq></td><td><eq>\pi/3</eq></td><td><eq>\pi/2</eq></td></tr><tr><td>cos</td><td>1</td><td><eq>\sqrt{3}/2</eq></td><td><eq>\sqrt{2}/2</eq></td><td>1/2</td><td>0</td></tr><tr><td>sin</td><td>0</td><td>1/2</td><td><eq>\sqrt{2}/2</eq></td><td><eq>\sqrt{3}/2</eq></td><td>1</td></tr><tr><td>tan</td><td>0</td><td><eq>\sqrt{3}/3</eq></td><td>1</td><td><eq>\sqrt{3}</eq></td><td>IND</td></tr><tr><td>cotan</td><td>IND</td><td><eq>\sqrt{3}</eq></td><td>1</td><td><eq>\sqrt{3}/3</eq></td><td>0</td></tr></table>

où « IND » signifie « indéfinie » . 

Relations entre les fonctions cos, sin, tan 

Soit $a \in \mathbb { R }$ Rappelons la relation fondamentale de la trigonométrie : 

$$
\boxed {\cos^ {2} (a) + \sin^ {2} (a) = 1.}
$$

On en déduit les deux relations suivantes : 

$$
\boxed {1 + \tan^ {2} (a) = \frac {1}{\cos^ {2} (a)}}
$$

avec $\begin{array} { r } { a \neq ( 2 k + 1 ) \frac { \pi } { 2 } , k \in \mathbb { Z } , } \end{array}$ et 

$$
\boxed {1 + \cot^ {2} (a) = \frac {1}{\sin^ {2} (a)}}
$$

avec $a \neq k \pi , k \in \mathbb { Z }$ . La première relation (respectivement la deuxième relation) donnée ci-dessus se déduit de relation $\dot { \cos ^ { 2 } ( a ) } + \sin ^ { 2 } ( a ) = 1$ en divisant , sous réserve que cela ait un sens, par $\cos ^ { 2 } ( a )$ (resp . par $\sin ^ { 2 } ( a ) )$ 

## Addition des arcs

Soit $( a , b ) \in \mathbb { R } ^ { 2 }$ . On a alors les quatre relations suivantes : 

$$
\cos (a + b) = \cos (a) \cos (b) - \sin (a) \sin (b),
$$

$$
\cos (a - b) = \cos (a) \cos (b) + \sin (a) \sin (b),
$$

$$
\sin (a + b) = \sin (a) \cos (b) + \cos (a) \sin (b),
$$

$$
\sin (a - b) = \sin (a) \cos (b) - \cos (a) \sin (b).
$$

Remarquons que la deuxième (respectivement la quatrième) de ces quatre égalités se déduit de la première (resp . de la troisième) en remplaçant b par - b. On en déduit que si $\begin{array} { r } { a + b \neq ( 2 k + 1 ) \frac { \pi } { 2 } } \end{array}$ avec $k \in \mathbb { Z } ,$ , alors 

$$
\tan (a + b) = \frac {\sin (a + b)}{\cos (a + b)} = \frac {\sin (a) \cos (b) + \cos (a) \sin (b)}{\cos (a) \cos (b) - \sin (a) \sin (b)}.
$$

En divisant numérateur et dénominateur par cos( a) cos (b) , ce qui suppose $a , b \neq$ $( 2 k + 1 ) \frac { \pi } { 2 }$ avec $k \in \mathbb { Z } ,$ on obtient : 

$$
\boxed {\tan (a + b) = \frac {\tan (a) + \tan (b)}{1 - \tan (a) \tan (b)}}
$$

avec $\begin{array} { r } { a , b , a + b \neq ( 2 k + 1 ) \frac { \pi } { 2 } , k \in \mathbb { Z } } \end{array}$ . En remplaçant b par -b, on obtient : 

$$
\boxed {\tan (a - b) = \frac {\tan (a) - \tan (b)}{1 + \tan (a) \tan (b)}}
$$

avec $\begin{array} { r } { a , b , a - b \neq ( 2 k + 1 ) \frac { \pi } { 2 } , k \in \mathbb { Z } . } \end{array}$ 

## Doublement des arcs

En prenant b égal à a dans les égalités précédentes, on obtient les formules suivantes (valables pour tout $a \in \mathbb { R } )$ : 

$$
\cos (2 a) = \cos^ {2} (a) - \sin^ {2} (a) \quad \text {et} \quad \sin (2 a) = 2 \cos (a) \sin (a).
$$

De plus, si $a \neq ( 2 k + 1 ) \frac { \pi } { 2 }$ et $\begin{array} { r } { a \neq ( 2 k + 1 ) \frac { \pi } { 4 } , k \in \mathbb { Z } , } \end{array}$ alors 

$$
\boxed {\tan (2 a) = \frac {2 \tan (a)}{1 - \tan^ {2} (a)}.}
$$

## Remarques

1 . En utilisant que $\cos ^ { 2 } ( a ) + \sin ^ { 2 } ( a ) = 1$ , on déduit de $\cos ( 2 a ) = \cos ^ { 2 } ( a ) - \sin ^ { 2 } ( a )$ les deux relations suivantes (valables pour tout $a \in \mathbb { R } )$ 

$$
\boxed {\frac {1 + \cos (2 a)}{2} = \cos^ {2} (a) \quad \text {et} \quad \frac {1 - \cos (2 a)}{2} = \sin^ {2} (a).}
$$

2 . En utilisant la relation $1 + \tan ^ { 2 } ( a ) = 1 / \cos ^ { 2 } ( a )$ , qui est valable pour tout $\begin{array} { r } { a \neq ( 2 k + 1 ) \frac { \pi } { 2 } , k \in \mathbb { Z } . } \end{array}$ , on a les égalités : 

$$
\cos (2 a) = \cos^ {2} (a) - \sin^ {2} (a) = 2 \cos^ {2} (a) - 1 = \frac {2}{1 + \tan^ {2} (a)} - 1 = \frac {1 - \tan^ {2} (a)}{1 + \tan^ {2} (a)},
$$

$$
\sin (2 a) = 2 \cos (a) \sin (a) = 2 \cos^ {2} (a) \times \frac {\sin (a)}{\cos (a)} = \frac {2 \tan (a)}{1 + \tan^ {2} (a)}.
$$

En résumé, pour tout $\begin{array} { r } { a \neq ( 2 k + 1 ) \frac { \pi } { 2 } , k \in \mathbb { Z } } \end{array}$ 

$$
\boxed {\cos (2 a) = \frac {1 - \tan^ {2} (a)}{1 + \tan^ {2} (a)} \quad \text {et} \quad \sin (2 a) = \frac {2 \tan (a)}{1 + \tan^ {2} (a)}.}
$$

## Transformations trigonométriques

Soit $( a , b ) \in \mathbb { R } ^ { 2 }$ . Les formules suivantes se déduisent immédiatement des quatre formules fondamentales données plus haut (voir addition des arcs) : 

$$
\boxed { \begin{array}{l} 2 \cos (a) \cos (b) = \cos (a + b) + \cos (a - b), \\ 2 \sin (a) \sin (b) = \cos (a - b) - \cos (a + b), \\ 2 \sin (a) \cos (b) = \sin (a + b) + \sin (a - b). \end{array} }
$$

En posant $A = a + b$ et $B = a - b , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } { \mathrm { - } } { \mathrm { a - d i r e } }$ 

$$
a = \frac {A + B}{2} \quad \mathrm{et} \quad b = \frac {A - B}{2},
$$

on trouve : 

$$
\sin (A) + \sin (B) = 2 \sin \left(\frac {A + B}{2}\right) \cos \left(\frac {A - B}{2}\right),
$$

$$
\sin (A) - \sin (B) = 2 \sin \left(\frac {A - B}{2}\right) \cos \left(\frac {A + B}{2}\right),
$$

$$
\cos (A) + \cos (B) = 2 \cos \Bigl (\frac {A + B}{2} \Bigr) \cos \Bigl (\frac {A - B}{2} \Bigr),
$$

$$
\cos (A) - \cos (B) = - 2 \sin \left(\frac {A + B}{2}\right) \sin \left(\frac {A - B}{2}\right).
$$

## 4.5.2 Développement de cos(nB) et sin(nB)

Pour tout entier naturel non nul n et pour tout réel $\theta ,$ on peut écrire cos $( n \theta )$ ) et sin(nB) comme des sommes de puissances de cos(B) et/ou de sin(B) . La méthode consiste à utiliser la formule de Moivre et la formule du binôme de Newton : 

$$
\cos (n \theta) + \mathrm{i} \sin (n \theta) = \left(\cos (\theta) + \mathrm{i} \sin (\theta)\right) ^ {n} = \sum_ {k = 0} ^ {n} {\binom {n} {k}} \cos^ {k} (\theta) \left(\mathrm{i} \sin (\theta)\right) ^ {n - k}.
$$

On a ainsi l'égalité : 

$$
\cos (n \theta) + \mathrm{i} \sin (n \theta) = \sum_ {k = 0} ^ {n} {\binom {n} {k}} \mathrm{i} ^ {n - k} \cos^ {k} (\theta) \sin^ {n - k} (\theta).\tag{8}
$$

Pour obtenir l'expression de cos $( n \theta )$ (respectivement de sin(nB)) comme une somme de puissances de cos (B) et sin(B) , on identifie les parties réelles (resp . les parties imaginaires) dans l'égalité (8) . 

Exemple En utilisant la méthode proposée, développons cos(38) (respective ment sin(38)) comme une somme de puissances de cos(B) (resp . de sin(B) ) . Soit $\theta \in \mathbb { R }$ On a : 

$$
\cos (3 \theta) + \mathrm{i} \sin (3 \theta) = \Big (\cos (\theta) + \mathrm{i} \sin (\theta) \Big) ^ {3} = \sum_ {k = 0} ^ {3} {\binom {3} {k}} \cos^ {k} (\theta) \big (\mathrm{i} \sin (\theta) \big) ^ {3 - k},
$$

$$
\begin{array}{r l} & {\mathrm {c^ {\prime} est- \grave {a} -dire:}} \\ & {\qquad \cos (3 \theta) + \mathrm{i} \sin (3 \theta)} \\ & {\qquad = \mathrm{i} ^ {3} \sin^ {3} (\theta) + 3 \mathrm{i} ^ {2} \cos (\theta) \sin^ {2} (\theta) + 3 \mathrm{i} \cos^ {2} (\theta) \sin (\theta) + \cos^ {3} (\theta)} \\ & {\qquad = - \mathrm{i} \sin^ {3} (\theta) - 3 \cos (\theta) \sin^ {2} (\theta) + 3 \mathrm{i} \cos^ {2} (\theta) \sin (\theta) + \cos^ {3} (\theta)} \\ & {\qquad = - 3 \cos (\theta) \sin^ {2} (\theta) + \cos^ {3} (\theta) + \mathrm{i} \big [ 3 \cos^ {2} (\theta) \sin (\theta) - \sin^ {3} (\theta) \big ].} \end{array}
$$

Identifions à présent les parties réelles et les parties imaginaires : 

$$
\begin{array}{r} \cos (3 \theta) = - 3 \cos (\theta) \sin^ {2} (\theta) + \cos^ {3} (\theta), \\ \sin (3 \theta) = 3 \cos^ {2} (\theta) \sin (\theta) - \sin^ {3} (\theta). \end{array}
$$

E n utilisant l a relation $\cos ^ { 2 } ( \theta ) + \sin ^ { 2 } ( \theta ) = 1$ , o n obtient : 

$$
\cos (3 \theta) = 4 \cos^ {3} (\theta) - 3 \cos (\theta) \quad \text { et } \quad \sin (3 \theta) = - 4 \sin^ {3} (\theta) + 3 \sin (\theta).
$$

EXERCICE 6 En utilisant la méthode proposée, vérifier que pour tout (;l E IR 

$$
\begin{array}{r} \cos (5 \theta) = 1 6 \cos^ {5} (\theta) - 2 0 \cos^ {3} (\theta) + 5 \cos (\theta), \\ \sin (5 \theta) = 1 6 \sin^ {5} (\theta) - 2 0 \sin^ {3} (\theta) + 5 \sin (\theta). \end{array}
$$

Remarque Pour obtenir l'expression de tan(nB) en fonction de puissances de tan(B) , on écrit (sous réserve que cela ait un sens) : 

$$
\tan (n \theta) = \frac {\sin (n \theta) / \cos^ {n} (\theta)}{\cos (n \theta) / \cos^ {n} (\theta)}
$$

et on utilise les développements de cos(nB) et sin(nB) comme des sommes de puissances, respectivement , de cos( B) et de sin( B) , et la relation 

$$
1 + \tan^ {2} (\theta) = \frac {1}{\cos^ {2} (\theta)}.
$$

Par exemple, développons tan(3B) comme une somme de puissances de tan(B) . Soit $\theta \in \mathbb { R }$ tel que $\theta \neq ( 2 k + 1 ) \frac { \pi } { 6 } , k \in \mathbb { Z } .$ On a : 

$$
\tan (3 \theta) = \frac {\frac {\sin (3 \theta)}{\cos^ {3} (\theta)}}{\frac {\cos (3 \theta)}{\cos^ {3} (\theta)}} = \frac {\frac {- 4 \sin^ {3} (\theta) + 3 \sin (\theta)}{\cos^ {3} (\theta)}}{\frac {4 \cos^ {3} (\theta) - 3 \cos (\theta)}{\cos^ {3} (\theta)}} = \frac {- 4 \tan^ {3} (\theta) + 3 \frac {\tan (\theta)}{\cos^ {2} (\theta)}}{4 - \frac {3}{\cos^ {2} (\theta)}}
$$

En utilisant la relation $1 + \tan ^ { 2 } ( \theta ) = { \frac { 1 } { \cos ^ { 2 } ( \theta ) } }$ , on obtient finalement : 

$$
\tan (3 \theta) = \frac {- \tan^ {3} (\theta) + 3 \tan (\theta)}{1 - 3 \tan^ {2} (\theta)}
$$

avec $\theta \neq ( 2 k + 1 ) \frac { \pi } { 6 }$ et $\theta \neq ( 2 k + 1 ) \frac { \pi } { 2 }$ avec $k \in \mathbb { Z } .$ 

## 4.5.3 Linéarisation de $\cos ^ { n } ( \theta )$ et $\sin ^ { n } ( \theta )$

Pour tout entier naturel non nul n et pour tout réel $\theta ,$ on peut écrire $\cos ^ { n } ( \theta )$ (respectivement sin $^ { n } ( \theta ) )$ comme des sommes de termes de la forme cos(mO) (respectivement de la forme sin $( m \theta ) )$ avec m un entier naturel tel que $m \leqslant n .$ La méthode consiste à utiliser la formule d'Euler et celle du binôme de Newton Par exemple, 

$$
\cos^ {n} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2}\right) ^ {n} = \frac {1}{2 ^ {n}} \sum_ {k = 0} ^ {n} \binom {n} {k} \mathrm{e} ^ {\mathrm{i} (n - k) \theta} \mathrm{e} ^ {- \mathrm{i} k \theta}.
$$

On a ainsi l 'égalité : 

$$
\cos^ {n} (\theta) = \frac {1}{2 ^ {n}} \sum_ {k = 0} ^ {n} {\binom {n} {k}} \mathrm{e} ^ {\mathrm{i} (n - 2 k) \theta}.\tag{9}
$$

On regroupe alors dans l'égalité (9) les termes en partant des extrêmes pour faire apparaître des éléments de la forme $\mathrm { e } ^ { \mathrm { i } m \theta } + \mathrm { e } ^ { - \bar { \mathrm { i } } m \theta }$ avec $m \in \mathbb { N }$ et $m \leqslant n$ Utilisant à nouveau la formule d'Euler, on a : 

$$
\mathrm{e} ^ {\mathrm{i} m \theta} + \mathrm{e} ^ {- \mathrm{i} m \theta} = 2 \cos (m \theta).
$$

On procède suivant une méthode analogue pour si $\boldsymbol { \mathbf { \imath } } ^ { n } ( \boldsymbol { \theta } )$ 

Exemple Commençons par linéariser $\cos ^ { 4 } ( \theta )$ en utilisant la méthode proposée. Soit $\theta \in \mathbb { R }$ On a : 

$$
\cos^ {4} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2}\right) ^ {4} = \frac {1}{1 6} \sum_ {k = 0} ^ {4} \binom {4} {k} \mathrm{e} ^ {\mathrm{i} (4 - k) \theta} \mathrm{e} ^ {- \mathrm{i} k \theta} = \frac {1}{1 6} \sum_ {k = 0} ^ {4} \binom {4} {k} \mathrm{e} ^ {\mathrm{i} (4 - 2 k) \theta},
$$

c'est-à-dire : 

$$
\begin{array}{r c l} \cos^ {4} (\theta) & = & \frac {1}{1 6} \left(\mathrm{e} ^ {\mathrm{i} 4 \theta} + 4 \mathrm{e} ^ {\mathrm{i} 2 \theta} + 6 + 4 \mathrm{e} ^ {- \mathrm{i} 2 \theta} + \mathrm{e} ^ {- \mathrm{i} 4 \theta}\right) \\ & = & \frac {1}{1 6} \Bigl (\underbrace {\left(\mathrm{e} ^ {\mathrm{i} 4 \theta} + \mathrm{e} ^ {- \mathrm{i} 4 \theta}\right)} _ {= 2 \cos (4 \theta)} + 4 \underbrace {\left(\mathrm{e} ^ {\mathrm{i} 2 \theta} + \mathrm{e} ^ {- \mathrm{i} 2 \theta}\right)} _ {= 2 \cos (2 \theta)} + 6 \Bigr) \end{array}
$$

où on a regroupé les termes en partant des extrêmes. Finalement, 

$$
\cos^ {4} (\theta) = \frac {1}{8} \bigl [ \cos (4 \theta) + 4 \cos (2 \theta) + 3 \bigr ].
$$

On aurait pu procéder directement comme suit (car le degré, ici 4, est petit) : 

$$
\begin{array}{r c l} \cos^ {4} (\theta) & = & \left[ \frac {\cos (2 \theta) + 1}{2} \right] ^ {2} = \frac {1}{4} \left[ \cos^ {2} (2 \theta) + 2 \cos (2 \theta) + 1 \right] \\ & = & \frac {1}{4} \left[ \frac {\cos (4 \theta) + 1}{2} + 2 \cos (2 \theta) + 1 \right] = \frac {1}{8} \left[ \cos (4 \theta) + 4 \cos (2 \theta) + 3 \right]. \end{array}
$$

Plus généralement, linéarisons $\cos ^ { 2 p } ( \theta )$ avec $p \in \mathbb { N } ^ { * }$ <sub>.</sub> Soit $\theta \in \mathbb { R }$ On a : 

$$
\cos^ {2 p} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2}\right) ^ {2 p} = \frac {1}{2 ^ {2 p}} \left(\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}\right) ^ {2 p}.
$$

Utilisons à présent la formule du binôme de Newton. On obtient : 

$$
\begin{array}{r c l} \cos^ {2 p} (\theta) & = & \frac {1}{2 ^ {2 p}} \sum_ {k = 0} ^ {2 p} \binom {2 p} {k} \mathrm{e} ^ {\mathrm{i} (2 p - k) \theta} \mathrm{e} ^ {- \mathrm{i} k \theta} = \frac {1}{2 ^ {2 p}} \sum_ {k = 0} ^ {2 p} \binom {2 p} {k} \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} \\ & = & \frac {1}{2 ^ {2 p}} \left[ \sum_ {k = 0} ^ {p - 1} \binom {2 p} {k} \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} + \binom {2 p} {p} + \sum_ {k = p + 1} ^ {2 p} \binom {2 p} {k} \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} \right]. \end{array}
$$

Efectuons le changement d'indice $k ^ { \prime } = 2 p - k$ dans la dernière somme 

$$
\sum_ {k = p + 1} ^ {2 p} \binom {2 p} {k} \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} = \sum_ {k ^ {\prime} = 0} ^ {p - 1} \binom {2 p} {2 p - k ^ {\prime}} \mathrm{e} ^ {\mathrm{i} (2 k ^ {\prime} - 2 p) \theta} = \sum_ {k ^ {\prime} = 0} ^ {p - 1} \binom {2 p} {k ^ {\prime}} \mathrm{e} ^ {\mathrm{i} (2 k ^ {\prime} - 2 p) \theta}
$$

car $\left( { \begin{array} { c } { { 2 p } } \\ { { 2 p - k ^ { \prime } } } \end{array} } \right) \ = \ \left( { \begin{array} { c } { { 2 p } } \\ { { k ^ { \prime } } } \end{array} } \right)$ . L'indice $k ^ { \prime }$ étant muet, nous pouvons le remplacer par n'importe quel autre indice. On peut donc lè remplacer par $k .$ . On obtient : 

$$
\cos^ {2 p} (\theta) = \frac {1}{2 ^ {2 p}} \left[ \sum_ {k = 0} ^ {p - 1} {\binom {2 p} {k}} \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} + {\binom {2 p} {p}} + \sum_ {k = 0} ^ {p - 1} {\binom {2 p} {k}} \mathrm{e} ^ {\mathrm{i} (2 k - 2 p) \theta} \right].
$$

D'où, en regroupant les deux sommes : 

$$
\cos^ {2 p} (\theta) = \frac {1}{2 ^ {2 p}} \left[ \sum_ {k = 0} ^ {p - 1} \binom {2 p} {k} \left(\mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} + \mathrm{e} ^ {- \mathrm{i} (2 p - 2 k) \theta}\right) + \binom {2 p} {p} \right].
$$

$$
\operatorname{Or}, \mathrm{e} ^ {\mathrm{i} (2 p - 2 k) \theta} + \mathrm{e} ^ {- \mathrm{i} (2 p - 2 k) \theta} = 2 \cos ((2 p - 2 k) \theta). \text {Ainsi,}
$$

$$
\cos^ {2 p} (\theta) = \frac {1}{2 ^ {2 p - 1}} \left[ \sum_ {k = 0} ^ {p - 1} {\binom {2 p} {k}} \cos \bigl ((2 p - 2 k) \theta \bigr) + \frac {1}{2} {\binom {2 p} {p}} \right].
$$

EXERCICE $\mathbf { 7 }$ Soit $\theta$ un réel. 

<sub>1</sub> - Linéariser $\cos ^ { 5 } ( \theta )$ et $\sin ^ { 5 } ( \theta )$ 

2 - Montrer que, pour tout $p \in \mathbb N$ 

$$
\cos^ {2 p + 1} (\theta) = \frac {1}{2 ^ {2 p}} \sum_ {k = 0} ^ {p} {\binom {2 p + 1} {k}} \cos \bigl ((2 p + 1 - 2 k) \theta \bigr).
$$

<sub>3</sub> - De même, montrer que, pour tout $p \in \mathbb N$ 

$$
\sin^ {2 p + 1} (\theta) = \frac {(- 1) ^ {p}}{2 ^ {2 p}} \sum_ {k = 0} ^ {p} (- 1) ^ {k} \binom {2 p + 1} {k} \sin \bigl ((2 p + 1 - 2 k) \theta \bigr).
$$

## 4.6 Solution des exercices

Solution de l'exercice 1 

1 - On vérifie que $\left| \mathbf { j } \right| ^ { 2 } = \mathbf { j } \times \mathbf { \bar { j } } = 1$ , d 'où $\bar { \bf j } = 1 / \mathrm j$ . On a aussi : 

$$
\mathrm{j} ^ {2} = (- 1 / 2 + \mathrm{i} \sqrt {3} / 2) ^ {2} = - 1 / 2 - \mathrm{i} \sqrt {3} / 2 = \bar {\mathrm{j}}.
$$

2 - De l'égalité $\mathrm { j } ^ { 2 } = 1 / \mathrm { j }$ on déduit $\mathbf { j } ^ { 3 } = 1$ . Utilisant l'égalité ${ \mathrm { j } } ^ { 2 } = { \bar { \mathrm { j } } } ,$ , on obtient : 

$$
1 + \mathrm{j} + \mathrm{j} ^ {2} = 1 + \mathrm{j} + \bar {\mathrm{j}} = 1 + 2 \mathcal {R e} (\mathrm{j}) = 1 + 2 \times (- 1 / 2) = 0.
$$

## Solution de l'exercice 2

1 - Le discriminant $\Delta$ du trinôme $( 3 + \mathrm { i } ) z ^ { 2 } - ( 8 + 6 \mathrm { i } ) z + 2 5 + 5 \mathrm { i }$ vaut $- 2 5 2 - 6 4 \mathrm { i }$ Ses deux racines deuxièmes s'obtiennent en résolvant le système suivant : 

$$
\left\{ \begin{array}{l l} x ^ {2} - y ^ {2} = - 2 5 2 \\ 2 x y = - 6 4 \\ x ^ {2} + y ^ {2} = \sqrt {(- 2 5 2) ^ {2} + (- 6 4) ^ {2}} = 2 6 0 \end{array} \right.
$$

dont on déduit $x ^ { 2 } = 4$ et $y ^ { 2 } = 2 5 6 , \mathrm { d } ^ { \prime }$ où $x = \pm 2$ et $y = \pm 1 6$ . Seuls les couples $( 2 , - 1 6 )$ et $( - 2 , 1 6 )$ vérifient l'égalité 2xy = -64. Par conséquent, une racine deuxième de $\Delta$ est $2 - 1 6 \mathrm { i }$ et les racines du trinôme $( 3 + \mathrm { i } ) z ^ { 2 } - ( 8 + 6 \mathrm { i } ) z + 2 5 + 5 \mathrm { i }$ sont les nombres complexes 

$$
z _ {1} = \frac {5 - 5 \mathrm{i}}{3 + \mathrm{i}} = 1 - 2 \mathrm{i} \quad \text { et } \quad z _ {2} = \frac {3 + 1 1 \mathrm{i}}{3 + \mathrm{i}} = 2 + 3 \mathrm{i}.
$$

2 - Une racine évidente est 1 . On peut alors factoriser par (z - 1 ) . Il existe $( a , b , c ) \in \mathbb { C } ^ { 3 }$ tel que 

$$
z ^ {3} - (5 + 3 \mathrm{i}) z ^ {2} + (5 + 8 \mathrm{i}) z - 1 - 5 \mathrm{i} = (z - 1) (a z ^ {2} + b z + c).
$$

En développant l'expression de droite, puis en identifiant les monômes de même degré, on obtient : $a = 1 , b = - 4 - 3 \mathrm { i }$ et $c = 1 + 5 \mathrm { i }$ , d'où 

$$
z ^ {3} - (5 + 3 \mathrm{i}) z ^ {2} + (5 + 8 \mathrm{i}) z - 1 - 5 \mathrm{i} = (z - 1) (z ^ {2} - (4 + 3 \mathrm{i}) z + 1 + 5 \mathrm{i}).
$$

Le discriminant $\Delta$ du trinôme $z ^ { 2 } - ( 4 + 3 \mathrm { i } ) z + 1 + 5 \mathrm { i }$ vaut $3 + 4 \mathrm { i }$ et une de ses racines deuxièmes est 2 + i car $( 2 + \mathrm { i } ) ^ { 2 } = 3 + 4 \mathrm { i }$ . Les racines du trinôme $z ^ { 2 } - ( 4 + 3 \mathrm { i } ) z + 1 + 5 \mathrm { i }$ sont donc $z _ { 1 } = 3 + 2 \mathrm { i }$ et $z _ { 2 } = 1 + \mathrm { i }$ . L'ensemble S constitué des racines du polynôme de degré 3 est $\mathcal { S } = \{ 1 , 3 + 2 \mathrm { i } , 1 + \mathrm { i } \}$ 

## Solution de l'exercice 3

1 - Les solutions de l'équation $z ^ { 4 } + 2 = 0$ sont les complexes 

$$
z _ {k} = \sqrt [ 4 ]{2} \left[ \cos \left(\frac {\pi}{4} + \frac {k \pi}{2}\right) + \mathrm{i} \sin \left(\frac {\pi}{4} + \frac {k \pi}{2}\right) \right] \quad \text { avec } k \in \{0, 1, 2, 3 \},
$$

$$
c ^ {\prime} \text { est - à - dire }: z _ {0} = \sqrt [ 4 ]{2} e ^ {i \pi / 4}, z _ {1} = \sqrt [ 4 ]{2} e ^ {i 3 \pi / 4},
$$

$$
z _ {2} = \sqrt [ 4 ]{2} \mathrm{e} ^ {\mathrm{i} 5 \pi / 4} = \sqrt [ 4 ]{2} \mathrm{e} ^ {- \mathrm{i} 3 \pi / 4} \quad \text {et} \quad z _ {3} = \sqrt [ 4 ]{2} \mathrm{e} ^ {\mathrm{i} 7 \pi / 4} = \sqrt [ 4 ]{2} \mathrm{e} ^ {- \mathrm{i} \pi / 4}.
$$

2 - On vérifie que l'on a : 

$$
{\frac {1 + \mathrm{i}}{1 - \mathrm{i}}} = {\frac {1 + \mathrm{i}}{1 - \mathrm{i}}} \times {\frac {1 + \mathrm{i}}{1 + \mathrm{i}}} = \mathrm{i}.
$$

Ainsi , les solutions de l 'équation $z ^ { 2 } = ( 1 + \mathrm { i } ) / ( 1 - \mathrm { i } )$ sont les racines deuxièmes de l'unité imaginaire, c'est-à-dire les deux complexes opposés $z _ { 0 } = \mathrm { e } ^ { \mathrm { i } \pi / 4 }$ et $z _ { 1 } = \mathrm { e } ^ { \mathrm { i } ( \pi / 4 + \pi ) } = - \mathrm { e } ^ { \mathrm { i } \pi / 4 }$ 

<sub>3</sub> - En posant $u = z ^ { 3 } ,$ , résoudre $z ^ { 6 } - ( 1 - \mathrm { i } ) z ^ { 3 } - \mathrm { i } = 0$ revient à trouver u tel que $u ^ { 2 } - ( 1 - \mathrm { i } ) u - \mathrm { i } = 0 ,$ . Le discriminant � du trinôme $u ^ { 2 } - ( 1 - \mathrm { i } ) u - \mathrm { i }$ vaut 2i et une de ses racines deuxièmes est 1 + i car $( 1 + \mathrm { i } ) ^ { 2 } = 2 \mathrm { i }$ . Les deux solutions du trinôme $u ^ { 2 } - ( 1 - \mathrm { i } ) u - \mathrm { i }$ sont u = 1 et $u ^ { \prime } = - \mathrm { i }$ . Il convient à présent de résoudre les équations $z ^ { 3 } = 1 \operatorname { e t } z ^ { 3 } = - \mathrm { i }$ 

- Les racines cubiques d e l 'unité sont 1 , j , }. 

- Les racines cubiques de -i sont $\mathrm { e } ^ { - \mathrm { i } \pi / 6 } , \mathrm { e } ^ { \mathrm { i } \pi / 2 } = \mathrm { i } , \mathrm { e } ^ { \mathrm { i } 7 \pi / 6 } = \mathrm { e } ^ { - \mathrm { i } 5 \pi / 6 } .$ 

On en déduit l'ensemble S des racines d u polynôme de degré 6 : 

$$
\mathcal {S} = \left\{1, j, \bar {j}, e ^ {- i \pi / 6}, i, e ^ {- i 5 \pi / 6} \right\}.
$$

4 - Il est clair que 0 est une racine évidente de l'équation $z ^ { 7 } = { \overline { { z } } }$ Cherchons à présent z sous la forme polaire $\rho \mathrm { e } ^ { \mathrm { i } \theta }$ avec $\rho \in \mathbb { R } _ { + } ^ { * }$ et $\theta \in \mathbb { R }$ On a $\overline { z } = \rho \mathrm { e } ^ { - \mathrm { i } \theta }$ et , d'après la formule de Moivre, $z ^ { 7 } = \rho ^ { 7 } \mathrm { e } ^ { \mathrm { i } 7 \theta }$ . On a alors les équivalences suivantes : 

$$
z ^ {7} = \overline {{z}} \iff \rho^ {7} \mathrm{e} ^ {\mathrm{i} 7 \theta} = \rho \mathrm{e} ^ {- \mathrm{i} \theta} \iff (\rho = 1 \text {   et   } \theta = k \pi / 4 \text {   avec   } k \in \mathbb {Z}).
$$

L'ensemble des solutions s 'écrit $\mathcal { S } = \left\{ 0 \right\} \cup \left\{ \mathrm { e } ^ { \mathrm { i } k \pi / 4 } \mid k \in \left\{ 0 , 1 , . . . , 7 \right\} \right\}$ 

5 - En posant $u = ( z { - } \mathrm { i } ) / ( z { + } \mathrm { i } )$ , on se ramène à la résolution de $u ^ { 3 } + u ^ { 2 } + u + 1 = 0$ qui s 'écrit aussi $( u + 1 ) ( u ^ { 2 } + 1 ) = 0$ et dont les racines sont - 1 , i et - i . De $u = ( z - \mathrm { i } ) / ( z + \mathrm { i } )$ , on obtient : 

$$
z = \mathrm{i} \frac {1 + u}{1 - u}.
$$

On déduit $z = 0$ de u = - 1 , z = - 1 de u = i et z = 1 de $u = - \mathrm { i }$ . L'ensemble S des solutions s 'écrit ainsi : $\mathcal { S } = \left\{ 0 , - 1 , 1 \right\}$ 

## Solution de l'exercice 4

1 - Les solutions complexes de $u ^ { 2 n } = 1$ sont les racines 2n-ièmes de l 'unité. Il y en a 2n. Elles s'écrivent : $u _ { k } = \mathrm { e } ^ { \mathrm { i } k \pi / n } , k \in \{ 0 , 1 , \ldots , 2 n - 1 \}$ . Cherchons parmi ces solutions , celle(s) qui est (sont) réelle (s) . Soit k un entier compris entre 0 et $2 n - 1$ . Clairement , $u _ { k } \in \mathbb { R }$ si et seulement si, sin $( k \pi / n ) = 0$ . On a de plus l'équivalence suivante : 

$$
\sin \left(\frac {k \pi}{n}\right) = 0 \iff (k = \ell n \text {   avec   } \ell \in \mathbb {Z}).
$$

Ainsi, une condition nécessaire et sufisante pour que $\boldsymbol { u } _ { k }$ appartienne à fi. est que k soit un multiple (dans Z) de $n , \mathrm { O r } ,$ k appartient à l'ensemble fini $\{ 0 , 1 , \ldots , 2 n - 1 \}$ . Par conséquent , les seules solutions réelles sont celles correspondant aux indices $k = 0$ et $k = n$ . On $\mathrm { a : } u _ { 0 } = \mathrm { e } ^ { \mathrm { i } 0 } = 1$ et $u _ { n } = \mathrm { e } ^ { \mathrm { i } \pi } = - 1$ 

2 - Puisque l e nombre 1 ne vérifie pas l'équation (E) (c'est immédiat) , résoudr (E) revient à résoudre l 'équation (E' ) suivante : 

$$
\left(\mathrm{E} ^ {\prime}\right) \quad \left(\frac {1 + z}{1 - z}\right) ^ {2 n} = 1.
$$

La résolution de cette dernière équation s'efectue facilement par changement d'inconnue. Posons $u = ( 1 + z ) / ( 1 - z )$ . On doit alors résoudre : $u ^ { 2 n } = 1 , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } }$ à-dire calculer les racines 2n-ièmes de l 'unité. D 'après la question précédente, $u _ { k } = \mathrm { e } ^ { \mathrm { i } k \pi / n } , k \in \{ 0 , 1 , \ldots , 2 n - 1 \}$ . De $u = ( 1 + z ) / ( 1 - z )$ (avec $z \neq 1 )$ , on obtient $z = ( u - 1 ) / ( u + 1 )$ (avec $u \neq - 1 )$ . Les solutions de (E) sont donc 

$$
z _ {k} = \frac {u _ {k} - 1}{u _ {k} + 1}, \quad k \in \{0, 1, \dots , 2 n - 1 \} \setminus \{n \}
$$

où la valeur n de l'indice a été exclue puisque $u _ { n } = - 1$ . En utilisant les formules d'Euler, on vérifie alors facilement que, pour tout $k \in \{ 0 , 1 , \ldots , 2 n - 1 \} \setminus \{ n \}$ A 

$$
z _ {k} = \frac {\mathrm{e} ^ {\mathrm{i} k \pi / n} - 1}{\mathrm{e} ^ {\mathrm{i} k \pi / n} + 1} = \frac {\mathrm{e} ^ {\mathrm{i} k \pi / 2 n} \left(\mathrm{e} ^ {\mathrm{i} k \pi / 2 n} - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}\right)}{\mathrm{e} ^ {\mathrm{i} k \pi / 2 n} \left(\mathrm{e} ^ {\mathrm{i} k \pi / 2 n} + \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}\right)} = \mathrm{i} \frac {\sin \frac {k \pi}{2 n}}{\cos \frac {k \pi}{2 n}} = \mathrm{i} \tan \frac {k \pi}{2 n},
$$

établissant ainsi que les solutions de (E) sont des nombres complexes imaginaires purs. 

3 - Le changement d'indice $k ^ { \prime } = 2 n - k$ permet d'écrire : 

$$
\prod_ {k = n + 1} ^ {2 n - 1} \tan \left(\frac {k \pi}{2 n}\right) = \prod_ {k ^ {\prime} = n - 1} ^ {1} \tan \left(\frac {(2 n - k ^ {\prime}) \pi}{2 n}\right) = \prod_ {k ^ {\prime} = 1} ^ {n - 1} \tan \left(\pi - \frac {k ^ {\prime} \pi}{2 n}\right).
$$

Puisque tan $( \pi - k ^ { \prime } \pi / 2 n ) = - \tan ( k ^ { \prime } \pi / 2 n )$ et remplaçant $k ^ { \prime }$ par k (l'indice est muet) , on obtient l'égalité demandée : 

$$
\prod_ {k = n + 1} ^ {2 n - 1} \tan \left(\frac {k \pi}{2 n}\right) = \prod_ {k = 1} ^ {n - 1} \left[ - \tan \left(\frac {k \pi}{2 n}\right) \right].
$$

Efectuons le changement d'indice $k ^ { \prime } = n - k$ 

$$
\prod_ {k = 1} ^ {n - 1} \cos^ {2} \left(\frac {k \pi}{2 n}\right) = \prod_ {k ^ {\prime} = n - 1} ^ {1} \cos^ {2} \left(\frac {(n - k ^ {\prime}) \pi}{2 n}\right) = \prod_ {k ^ {\prime} = 1} ^ {n - 1} \cos^ {2} \left(\frac {\pi}{2} - \frac {k ^ {\prime} \pi}{2 n}\right).
$$

Finalement , puisque cos $\begin{array} { r } { \left( \frac { \pi } { 2 } - \frac { k ^ { \prime } \pi } { 2 n } \right) = \sin { \left( \frac { k ^ { \prime } \pi } { 2 n } \right) } } \end{array}$ et l'indice $k ^ { \prime }$ étant muet , 

$$
\prod_ {k = 1} ^ {n - 1} \cos^ {2} \left(\frac {k \pi}{2 n}\right) = \prod_ {k = 1} ^ {n - 1} \sin^ {2} \left(\frac {k \pi}{2 n}\right).
$$

4 - Les solutions de (E) ont été trouvées à la deuxième question. Ce sont les complexes $z _ { k } , k \in \{ 0 , 1 , \ldots , 2 n - 1 \} \backslash \{ n \}$ . Noter que la solution nulle correspond à l'indice O. Le produit des solutions non nulles de (E) s'écrit ainsi : 

$$
\prod_ {k = 1, k \neq n} ^ {2 n - 1} z _ {k} = \left[ \prod_ {k = 1} ^ {n - 1} z _ {k} \right] \left[ \prod_ {k = n + 1} ^ {2 n - 1} z _ {k} \right].
$$

En utilisant alors les résultats des questions précédantes, on a : 

$$
\begin{array}{r c l} \prod_ {k = 1, k \neq n} ^ {2 n - 1} z _ {k} & = & \left[ \prod_ {k = 1} ^ {n - 1} \left(\mathrm{i} \tan \frac {k \pi}{2 n}\right) \right] \left[ \prod_ {k = n + 1} ^ {2 n - 1} \left(\mathrm{i} \tan \frac {k \pi}{2 n}\right) \right] \\ & = & \left[ \prod_ {k = 1} ^ {n - 1} \left(\mathrm{i} \tan \frac {k \pi}{2 n}\right) \right] \left[ \prod_ {k = 1} ^ {n - 1} \left(- \mathrm{i} \tan \frac {k \pi}{2 n}\right) \right] \\ & = & \prod_ {k = 1} ^ {n - 1} \left[ \left(\mathrm{i} \tan \frac {k \pi}{2 n}\right) \left(- \mathrm{i} \tan \frac {k \pi}{2 n}\right) \right] = \prod_ {k = 1} ^ {n - 1} \tan^ {2} \left(\frac {k \pi}{2 n}\right). \end{array}
$$

Par conséquent, 

$$
\prod_ {k = 1, k \neq n} ^ {2 n - 1} z _ {k} = \frac {\prod_ {k = 1} ^ {n - 1} \sin^ {2} \left(\frac {k \pi}{2 n}\right)}{\prod_ {k = 1} ^ {n - 1} \cos^ {2} \left(\frac {k \pi}{2 n}\right)} = \frac {\prod_ {k = 1} ^ {n - 1} \sin^ {2} \left(\frac {k \pi}{2 n}\right)}{\prod_ {k = 1} ^ {n - 1} \sin^ {2} \left(\frac {k \pi}{2 n}\right)} = 1.
$$

Solution de l'exercice 5 

1 - Soient $n \in \mathbb { N } ^ { * }$ et $q \in \mathbb { N } .$ Rappelons que les racines n-ièmes de l'unité sont les nombres complexes $z _ { k } = \mathrm { e } ^ { \mathrm { i } 2 k \pi / n } , 0 \leqslant k \leqslant n - 1$ . On a : 

$$
S _ {q} = \sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 \pi k / n}\right) ^ {q} = \sum_ {k = 0} ^ {n - 1} \mathrm{e} ^ {\mathrm{i} 2 \pi k q / n} = \sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 \pi q / n}\right) ^ {k}.
$$

Considérons les deux cas suivants. 

- Si q est multiple de $n , { \mathrm { ~ c } } ^ { \prime } { \mathrm { e s t - } } { \mathrm { \hat { a } } } { \mathrm { - d i r e } }$ si $q = \ell n$ avec $\ell \in \mathbb { N }$ , alors $\mathrm { e } ^ { \mathrm { i } 2 \pi q / n } =$ $\mathrm { e } ^ { \mathrm { i } 2 \pi \bar { \ell } } = 1$ et donc : $S _ { q } = \underline { { { 1 + 1 } } } + . . . + \underline { { { 1 } } } = n .$ 

n fois 

- Si $\textit { q } \mathrm { \mathbf { n } } ^ { \prime }$ est pas multiple de n alors $\mathrm { e } ^ { \mathrm { i } 2 \pi q / n } \ne 1$ et donc, d'après la proposition 4 . 2 (voir page 1 36) : 

$$
S _ {q} = \sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 \pi q / n}\right) ^ {k} = \frac {1 - \left(\mathrm{e} ^ {\mathrm{i} 2 \pi q / n}\right) ^ {n}}{1 - \mathrm{e} ^ {\mathrm{i} 2 \pi q / n}} = 0
$$

car $\left( \mathrm { e } ^ { \mathrm { i } 2 \pi q / n } \right) ^ { n } = \mathrm { e } ^ { \mathrm { i } 2 \pi q } = 1$ 

$\begin{array} { r } { S _ { q } = \sum _ { k = 0 } ^ { n - 1 } { ( z _ { k } ) ^ { q } } = \left\{ \begin{array} { l l } { n } \\ { 0 } \end{array} \right. } \end{array}$ si est multiple de n E <sup>,</sup> <sup>,</sup> n resume, sinon 

2 - Soient $z \in \mathbb { C }$ et $n \in \mathbb { N } ^ { \ast }$ . Grâce à la formule du binôme de Newton, on $\mathrm { ~ a ~ : ~ }$ 

$$
\sum_ {k = 0} ^ {n - 1} \left(z + \mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {n} = \sum_ {k = 0} ^ {n - 1} \left[ \sum_ {q = 0} ^ {n} \binom {n} {q} z ^ {n - q} \left(\mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {q} \right].
$$

On peut alors, dans un premier temps, intervertir les deux sommes , puis , dans un second temps faire sortir de la deuxième somme les termes qui ne dépendent pas de son indice de sommation : 

$$
\begin{array}{r l r} \sum_ {k = 0} ^ {n - 1} \left[ \sum_ {q = 0} ^ {n} {\binom {n} {q}} z ^ {n - q} \left(\mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {q} \right] & = & \sum_ {q = 0} ^ {n} \left[ \sum_ {k = 0} ^ {n - 1} {\binom {n} {q}} z ^ {n - q} \left(\mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {q} \right] \\ & = & \sum_ {q = 0} ^ {n} \left[ {\binom {n} {q}} z ^ {n - q} \sum_ {k = 0} ^ {n - 1} \left(\mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {q} \right]. \end{array}
$$

Or $\begin{array} { r } { \sum _ { k = 0 } ^ { n - 1 } \Bigl ( \mathrm { e } ^ { \mathrm { i } 2 k \pi / n } \Bigr ) ^ { q } = S _ { q } } \end{array}$ Ainsi <sub>·</sub> 

$$
\sum_ {k = 0} ^ {n - 1} \left(z + \mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {n} = \sum_ {q = 0} ^ {n} \binom {n} {q} z ^ {n - q} \dot {S _ {q}}.
$$

D 'après la question précédente, $S _ { 0 } = S _ { n } = n$ car 0 et n sont des multiples de $n ,$ et $S _ { 1 } = \ldots = S _ { n - 1 } = 0$ <sub>.</sub> Finalement, 

$$
\sum_ {k = 0} ^ {n - 1} \left(z + \mathrm{e} ^ {\mathrm{i} 2 k \pi / n}\right) ^ {n} = \binom {n} {0} z ^ {n} S _ {0} + \binom {n} {n} S _ {n} = n (z ^ {n} + 1).
$$

Solution de l'exercice 6 

D 'après la formule de Moivre et celle du binôme de Newton, on a : 

$$
\begin{array}{r c l} \cos (5 \theta) + \mathrm{i} \sin (5 \theta) & = & \big (\cos (\theta) + \mathrm{i} \sin (\theta) \big) ^ {5} \\ & = & \mathrm{i} \sin^ {5} (\theta) + 5 \cos (\theta) \sin^ {4} (\theta) - 1 0 \mathrm{i} \cos^ {2} (\theta) \sin^ {3} (\theta) \\ & & - 1 0 \cos^ {3} (\theta) \sin^ {2} (\theta) + 5 \mathrm{i} \cos^ {4} (\theta) \sin (\theta) + \cos^ {5} (\theta) \\ & = & \cos^ {5} (\theta) - 1 0 \cos^ {3} (\theta) \sin^ {2} (\theta) + 5 \cos (\theta) \sin^ {4} (\theta) \\ & & + \mathrm{i} \big [ \sin^ {5} (\theta) - 1 0 \cos^ {2} (\theta) \sin^ {3} (\theta) + 5 \cos^ {4} (\theta) \sin (\theta) \big ]. \end{array}
$$

En identifiant les parties réelles et les parties imaginaires, on obtient : 

$$
\begin{array}{r l} & {\cos (5 \theta) = \cos^ {5} (\theta) - 1 0 \cos^ {3} (\theta) \sin^ {2} (\theta) + 5 \cos (\theta) \sin^ {4} (\theta),} \\ & {\sin (5 \theta) = \sin^ {5} (\theta) - 1 0 \cos^ {2} (\theta) \sin^ {3} (\theta) + 5 \cos^ {4} (\theta) \sin (\theta).} \end{array}
$$

En utilisant la relation $\cos ^ { 2 } ( \theta ) + \sin ^ { 2 } ( \theta ) = 1$ , on obtient : 

$$
\begin{array}{r} \cos (5 \theta) = 1 6 \cos^ {5} (\theta) - 2 0 \cos^ {3} (\theta) + 5 \cos (\theta), \\ \sin (5 \theta) = 1 6 \sin^ {5} (\theta) - 2 0 \sin^ {3} (\theta) + 5 \sin (\theta). \end{array}
$$

## Solution de l'exercice 7

1 - D'après les formules d'Euler et en développant grâce à celle du binôme de Newton, on obtient : 

$$
\cos^ {5} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2}\right) ^ {5} = \frac {1}{1 6} \Big [ \cos (5 \theta) + 5 \cos (3 \theta) + 1 0 \cos (\theta) \Big ],
$$

$$
\sin^ {5} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta}}{2 \mathrm{i}}\right) ^ {5} = \frac {1}{1 6} \Big [ \sin (5 \theta) - 5 \sin (3 \theta) + 1 0 \sin (\theta) \Big ].
$$

2 - Soit $p \in \mathbb { N } .$ . D ' après les formules d 'Euler, on a : 

$$
\cos^ {2 p + 1} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2}\right) ^ {2 p + 1}
$$

$\mathbf { D } ^ { \prime } \circ \dot { \mathbf { u } } ,$ en utilisant la formule du binôme de Newton, 

$$
\cos^ {2 p + 1} (\theta) = \frac {1}{2 ^ {2 p + 1}} \sum_ {k = 0} ^ {2 p + 1} \binom {2 p + 1} {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta}.
$$

Décomposons alors la somme en deux sommes comme suit : 

$$
\cos^ {2 p + 1} (\theta) = \frac {1}{2 ^ {2 p + 1}} \left[ \sum_ {k = 0} ^ {p} \binom {2 p + 1} {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} + \sum_ {k = p + 1} ^ {2 p + 1} \binom {2 p + 1} {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} \right].
$$

Efectuons le changement d'indice $k ^ { \prime } = 2 p + 1 - k$ dans la dernière somme 

$$
\begin{array}{r l r} \sum_ {k = p + 1} ^ {2 p + 1} \binom {2 p + 1} {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} & = & \sum_ {k ^ {\prime} = 0} ^ {p} \binom {2 p + 1} {2 p + 1 - k ^ {\prime}} \mathrm{e} ^ {\mathrm{i} (2 k ^ {\prime} - (2 p + 1)) \theta} \\ & = & \sum_ {k ^ {\prime} = 0} ^ {p} \binom {2 p + 1} {k ^ {\prime}} \mathrm{e} ^ {\mathrm{i} (2 k ^ {\prime} - (2 p + 1)) \theta} \end{array}
$$

car $\binom { 2 p + 1 } { 2 p + 1 - k ^ { \prime } } = \binom { 2 p + 1 } { k ^ { \prime } }$ <sub>.</sub> L'indice est muet . On peut alors le remplacer par k. Ainsi, en regroupant les deux sommes : 

$$
\cos^ {2 p + 1} (\theta) = \frac {1}{2 ^ {2 p + 1}} \sum_ {k = 0} ^ {p} \binom {2 p + 1} {k} \Bigl (\mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} + \mathrm{e} ^ {- \mathrm{i} (2 p + 1 - 2 k) \theta} \Bigr).
$$

Or, e<sup>i(2P+ l -2k)!i</sup> + e<sup>- i (2p+ i - 2k)!i</sup> = 2 cos ( ( 2p + 1 - 2k)B) . On a donc : 

$$
\cos^ {2 p + 1} (\theta) = \frac {1}{2 ^ {2 p}} \sum_ {k = 0} ^ {p} {\binom {2 p + 1} {k}} \cos \bigl ((2 p + 1 - 2 k) \theta \bigr).
$$

3 - D 'après les formules d'Euler, 

$$
\sin^ {2 p + 1} (\theta) = \left(\frac {\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta}}{2 \mathrm{i}}\right) ^ {2 p + 1}
$$

Ainsi, en utilisant la formule du binôme de Newton, on obtient 

$$
\begin{array}{l} \sin^ {2 p + 1} (\theta) = \frac {1}{(2 \mathrm{i}) ^ {2 p + 1}} \sum_ {k = 0} ^ {2 p + 1} \binom {2 p + 1} {k} (- 1) ^ {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} \\ = \frac {1}{(2 \mathrm{i}) ^ {2 p + 1}} \left[ \sum_ {k = 0} ^ {p} \binom {2 p + 1} {k} (- 1) ^ {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} + \sum_ {k = p + 1} ^ {2 p + 1} \binom {2 p + 1} {k} (- 1) ^ {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} \right]. \end{array}
$$

Efectuons le changement d'indice $k ^ { \prime } = 2 p + 1 - k$ dans la dernière somme : 

$$
\begin{array}{l} \sum_ {k = p + 1} ^ {2 p + 1} \binom {2 p + 1} {k} (- 1) ^ {k} \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} \\ = \sum_ {k ^ {\prime} = 0} ^ {p} \binom {2 p + 1} {2 p + 1 - k ^ {\prime}} (- 1) ^ {2 p + 1 - k ^ {\prime}} \mathrm{e} ^ {- \mathrm{i} (2 p + 1 - 2 k ^ {\prime}) \theta} \\ = \sum_ {k ^ {\prime} = 0} ^ {p} \binom {2 p + 1} {k ^ {\prime}} (- 1) ^ {k ^ {\prime} + 1} \mathrm{e} ^ {- \mathrm{i} (2 p + 1 - 2 k ^ {\prime}) \theta} \end{array}
$$

Car ${ \binom { 2 p + 1 } { 2 p + 1 - k ^ { \prime } } } = { \binom { 2 p + 1 } { k ^ { \prime } } } \mathrm { ~ e t ~ } ( - 1 ) ^ { 2 p + 1 - k ^ { \prime } } = ( - 1 ) ^ { k ^ { \prime } + 1 }$ L 'indice. $k ^ { \prime }$ étant muet on le remplace par k. On en déduit : 

$$
\sin^ {2 p + 1} (\theta) = \frac {1}{(2 \mathrm{i}) ^ {2 p + 1}} \sum_ {k = 0} ^ {p} {\binom {2 p + 1} {k}} (- 1) ^ {k} \left(\mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} - \mathrm{e} ^ {- \mathrm{i} (2 p + 1 - 2 k) \theta}\right).
$$

$$
\mathrm{Or}, \mathrm{e} ^ {\mathrm{i} (2 p + 1 - 2 k) \theta} - \mathrm{e} ^ {- \mathrm{i} (2 p + 1 - 2 k) \theta} = 2 \mathrm{i} \sin ((2 p + 1 - 2 k) \theta). \text { Ainsi },
$$

$$
\sin^ {2 p + 1} (\theta) = \frac {(- 1) ^ {p}}{2 ^ {2 p}} \sum_ {k = 0} ^ {p} {\binom {2 p + 1} {k}} (- 1) ^ {k} \sin \bigl ((2 p + 1 - 2 k) \theta \bigr)\tag{car}
$$

$$
\frac {2 \mathrm{i}}{(2 \mathrm{i}) ^ {2 p + 1}} = \frac {1}{(2 \mathrm{i}) ^ {2 p}} = \frac {1}{2 ^ {2 p} \mathrm{i} ^ {2 p}} = \frac {1}{2 ^ {2 p} (\mathrm{i} ^ {2}) ^ {p}} = \frac {1}{2 ^ {2 p} (- 1) ^ {p}} = \frac {(- 1) ^ {p}}{2 ^ {2 p}}.
$$

# Suites numériques

## 5.1 Définitions et généralités

Dans ce chapitre lK désigne le corps lR ou C. Les éléments de lK sont appelés des scalaires . Si lK = lR le symbole 1 1 désigne la valeur absolue d'un réel . Si $\mathbb { K } = \mathbb { C }$ le symbole 1 1 désigne le module d'un complexe. Une suite numérique est une application d'un sous-ensemble infini $\mathbb { N } _ { 1 }$ de N dans !K. Au lieu de la noter 

$$
u: \begin{array}{c c c} \mathbb {N} _ {1} & \longrightarrow & \mathbb {K} \\ n & \longmapsto & u (n) \end{array}
$$

on la note $\boldsymbol { u } = ( u _ { n } ) _ { n \in  { \mathbb { N } } _ { 1 } }$ où $u _ { n } = u ( n )$ . Si $\mathbb { K } = \mathbb { R }$ on parle de suite réelle et si $\mathbb { K } = \mathbb { C }$ on parle de suite complexe. Pour $k \in  { \mathbb { N } } _ { 1 }$ , le terme $u _ { k }$ est appelé terme de rang k de la suite numérique $( u _ { n } ) _ { n }$ · On dit encore que $( u _ { n } ) _ { n }$ est la suite de terme général $u _ { n }$ 

On appelle suite stationnaire une suite dont les termes sont constants à parti d'un certain rang. On dit qu'une suite réelle $( u _ { n } ) _ { n }$ est à termes positifs resp négatifs) si pour tout $n \in  { \mathbb { N } } _ { 1 }$ on a $u _ { n } \geqslant 0$ (resp . $u _ { n } \leqslant 0 )$ 

Soit A un sous ensemble non vide de !K. On dit que la suite numérique $( u _ { n } ) _ { n }$ est une suite d'éléments de A si pour tout entier $n \in  { \mathbb { N } } _ { 1 }$ on a $u _ { n } \in A$ 

Une suite n'est pas nécessairement définie pour tout entier naturel n. Toutefois afin de simplifier l'exposé, nous ne considérerons que des suites définies sur N. li sera aisé d'adapter les énoncés aux cas de suites définies sur un sous-ensemble infini $\mathbb { N } _ { 1 }$ de N. 

## Exemples

1 . La suite de terme général $1 / n$ est une suite réelle définie sur $\mathbb { N } ^ { \ast }$ 

2 . La suite $( ( - 1 ) ^ { n } ) _ { n \in \mathbb { N } }$ est une suite réelle définie sur N dont les termes de rang pair valent 1 et ceux de rang impair - 1 . 

3 . La suite de terme général $\begin{array} { r } { u _ { n } = \cos \left( n \frac { \pi } { 4 } \right) + \mathrm { i } \sin \left( n \frac { \pi } { 4 } \right) } \end{array}$ est une suite complexe définie sur N. 

4. La suite de terme général $u _ { n } = ( \mathrm { i } / n ) ^ { n }$ est une suite complexe définie sur $\mathbb { N } ^ { \ast }$ 

5. La suite de terme général $\sqrt { n - 4 }$ est une suite réelle définie sur l'ensemble $\mathbb { N } _ { 1 } = \{ n \in \mathbb { N } \mid n \geqslant 4 \}$ 

On dit que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont égales si pour tout $n \in \mathbb { N }$ on a $u _ { n } = v _ { n }$ Par exemple les suites $\left( ( - 1 ) ^ { n } \right) _ { n \in \mathbb { N } }$ et $( \cos ( n \pi ) ) _ { n \in \mathbb { N } }$ sont égales . 

Une suite peut être définie par la donnée du terme de rang 0 et d'une relation de récurrence liant des termes consécutifs . On parle alors de suite récurrente ou de suite définie par récurrence. Par exemple la suite $( u _ { n } ) _ { n }$ définie par les relations : $u _ { 0 } = 2$ et $\begin{array} { r } { u _ { n + 1 } = 1 + \frac { 1 } { 2 } u _ { n } } \end{array}$ est une suite récurrente. 

## 5.1.1 Convergence d'une suite numérique

DÉFINITION 5.1 X On dit que la suite numérique $(u_n)_n$ converge vers le scalaire $\ell$ (ou qu'elle tend vers $\ell \in \mathbb{K}$ ) si $\forall \varepsilon \in \mathbb{R}_+^* \quad \exists N \in \mathbb{N} \quad \forall n \in \mathbb{N} \quad (n \geqslant N \Longrightarrow |u_n - \ell| \leqslant \varepsilon)$ .

Le scalaire $\ell$ est appelé limite de la suite.

X On dit que la suite numérique $(u_n)_n$ converge dans $\mathbb{K}$ s'il existe $\ell \in \mathbb{K}$ tel que la suite $(u_n)_n$ converge vers $\ell$ . Autrement dit, la suite $(u_n)_n$ converge dans $\mathbb{K}$ si $\exists \ell \in \mathbb{K} \quad \forall \varepsilon \in \mathbb{R}_+^* \quad \exists N \in \mathbb{N} \quad \forall n \in \mathbb{N} \quad (n \geqslant N \Longrightarrow |u_n - \ell| \leqslant \varepsilon)$ .

X On dit que la suite numérique $(u_n)_n$ diverge si elle ne converge pas. Autrement dit, la suite $(u_n)_n$ diverge si $\forall \ell \in \mathbb{K} \quad \exists \varepsilon \in \mathbb{R}_+^* \quad \forall N \in \mathbb{N} \quad \exists n \in \mathbb{N} \quad (n \geqslant N \quad et \quad |u_n - \ell| > \varepsilon)$ . 

## Remarques

1. L'assertion $\forall \varepsilon \in \mathbb { R } _ { + } ^ { * } \quad \exists N \in \mathbb { N } \quad \forall n \in \mathbb { N } \quad ( n \geqslant N \Longrightarrow | u _ { n } - \ell | \leqslant \varepsilon )$ définissant la convergence de la suite $( u _ { n } ) _ { n }$ vers f, s'interprète ainsi : une fois un réel c strictement positif fixé, on peut trouver un entier N à partir duquel tous les termes de rang supérieur à N sont à une « distance » de f, inférieure à c , voir la figure 1 . On peut donc trouver un rang à partir duquel les valeurs de la suite sont arbitrairement proches de R. 

2. On ne modifie pas la nature d 'une suite (le fait qu'elle converge ou diverge) ni la valeur de sa limite si on modifie ses termes jusqu'à un rang donné. 

3. Si la suite réelle $( u _ { n } ) _ { n }$ converge vers f, alors le réel f est un point d'adhé- $U = \{ u _ { n } \ | \ n \in \mathbb { N } \}$ puisque pour tout intervalle centré en f, de la forme $\lvert \ell - \varepsilon , \ell + \varepsilon \rvert$ avec $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ contient tous les termes de la suite à partir du rang N . 

La figure 1 représente graphiquement les 100 premiers termes de la suite $( u _ { n } ) _ { n }$ de terme général $\textstyle u _ { n } = { \frac { 1 } { n + 1 } }$ sin(n) qui converge vers O. Quelle que soit la valeur strictement positive de t:, à partir d'un certain rang N, tous les termes de la suite $( u _ { n } ) _ { n }$ sont compris dans une bande de largeur 2e autour de la valeur € de la limite. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/0cf9d28b-ec14-4495-ae42-f088ffe643dd/b8ba376ffb689b3a296a60310c7840ac495876a46fd840d1ff726d1efbc465a4.jpg)



Fig. 1 Illustration graphique de la définition de la convergence


EXERCICE 1 Soit A un sous-ensemble non vide de Montrer que le réel a est un point adhérent à A si et seulement si il existe une suite réelle < 2 ) $( x _ { n } ) _ { n }$ d'éléments de A qui converge vers $^ { a , }$ 

PROPOSITION <sub>5.1</sub> Si la suite numérique $( u _ { n } ) _ { n }$ converge, la limite de la suite est unique. On la note $\operatorname* { l i m } _ { n \to + \infty } u _ { n }$ 

Démonstration Raisonnons par l'absurde et supposons que la suite $( u _ { n } ) _ { n }$ converge et qu'elle a deux limites $\ell _ { 1 }$ et $\ell _ { 2 }$ distinctes . Posons $\begin{array} { r } { \varepsilon = \frac { 1 } { 3 } | \ell _ { 2 } - \ell _ { 1 } | } \end{array}$ 0n $\mathbf { a } \varepsilon \in \mathbb { R } _ { + } ^ { * }$ et d'après la définition 5 . 1 , 

$$
\begin{array}{l l l} \exists N _ {1} \in \mathbb {N} & \forall n \in \mathbb {N} & (n \geqslant N _ {1} \Longrightarrow | u _ {n} - \ell_ {1} | \leqslant \varepsilon) \\ \exists N _ {2} \in \mathbb {N} & \forall n \in \mathbb {N} & (n \geqslant N _ {2} \Longrightarrow | u _ {n} - \ell_ {2} | \leqslant \varepsilon). \end{array}
$$

et 

Notons $N = \operatorname* { m a x } \{ N _ { 1 } , N _ { 2 } \}$ . En utilisant la première inégalité triangulaire<sup><</sup>3<sup>J</sup> , on obtient 

$$
\left| \ell_ {2} - \ell_ {1} \right| \leqslant \left| \ell_ {2} - u _ {N} \right| + \left| u _ {N} - \ell_ {1} \right| \leqslant 2 \varepsilon = \frac {2}{3} \left| \ell_ {2} - \ell_ {1} \right|
$$

ce qui est absurde puisque $\textstyle 1 > { \frac { 2 } { 3 } }$ · On en conclut que si la suite numérique $( u _ { n } ) _ { n }$ converge alors la limite de la suite est unique. D 

PROPOSITION 5 . 2 Si une suite réelle à termes positifs converge, sa limite est un réel positif. 

Démonstration Considérons une suite $( u _ { n } ) _ { n }$ à termes positifs qui converge vers un réel R, c'est-à-dire, voir la définition 5 . 1 , supposons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon).\tag{1}
$$

Pour montrer que l e réel R est nécessairement positif, raisonnons par l'absurde Si on suppose que R est strictement négatif alors on établit en prenant $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } | \ell | } \end{array}$ dans la relation ( 1 ) (on a bien $\varepsilon \in \mathbb { R } _ { + } ^ { * } )$ l 'existence d'un entier naturel N te que pour tout entier n supérieur à N , 

$$
| u _ {n} - \ell | \leqslant \frac {| \ell |}{2}.
$$

On en déduit que pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ A 

$$
\frac {\ell}{2} \leqslant u _ {n} - \ell \leqslant - \frac {\ell}{2}.
$$

Ceci implique que $\begin{array} { r } { - \frac { 1 } { 2 } \ell \leqslant u _ { n } \leqslant \frac { 1 } { 2 } \ell < 0 } \end{array}$ ce qui est impossible puisque la suite $( u _ { n } ) _ { n }$ est à termes positifs. On en conclut que le réel R est nécessairement positif. D 

Remarque On démontrerait de même que si une suite réelle à termes négatifs converge, sa limite est un réel négatif. Par contre, on prendra garde que si une suite réelle à termes strictement positifs converge, sa limite n'est pas nécessai rement un réel strictement positif. Par exemple la suite de terme général 1 /n est une suite à termes strictement positifs qui converge vers 0 (qui n 'est pas un réel strictement positif) . 

Les résultats énoncés à la proposition 5 . 2 et dans la remarque précédente s'inscrivent dans un contexte plus général précisé dans la proposition suivante. Rappelons que la notion d'ensemble fermé dans lR a été introduite à la définition 3 . 1 1 page 1 1 7. 

PROPOSITION 5.3 Soit A un sous-ensemble de lR. L 'ensemble A est fermé si et seulement si toutes les suites d 'éléments de A qui convergent ont pour limite un élément de A . 

Démonstration Ç: Supposons que A est fermé e t considérons une suite $( u _ { n } ) _ { n }$ d'éléments de A qui converge vers un réel R. Montrons que $\ell \in \ A .$ Nous avons vu que la limite R de la suite $( u _ { n } ) _ { n }$ est un point adhérent à l'ensemble $U = \left\{ u _ { n } \ | \ n \in \mathbb { N } \right\} ( i . e . \ \ell \in \overline { { U } } )$ . Comme la suite $( u _ { n } ) _ { n }$ est une suite d 'éléments de A, on a $U \subset A$ et par conséquent $\overline { { U } } \subset \overline { { A } } . \mathrm { O r }$ , l'ensemble A étant fermé, on a $A = { \overline { { A } } } _ { \mathrm { { i } } }$ , donc ${ \overline { { U } } } \subset A$ . On en conclut que $\ell \in A$ 

ç: Supposons maintenant que toutes les suites d'éléments de A qui convergent ont pour limite un élément de A et montrons que A est fermé, autrement dit que $A = { \overline { { A } } }$ . Comme on a toujours $A \subset { \overline { { A } } }$ , il sufit de montrer que ${ \overline { { A } } } \subset A .$ . Soit x un élément de ${ \overline { { A } } } ;$ cet élément est un point adhérent de A et par conséquent dans tout intervalle ouvert de centre x il existe (au moins) un élément de A. En particulier, pour tout $n \in \mathbb { N } ^ { * }$ il existe un élément $u _ { n }$ appartenant à A dans l'intervalle $\begin{array} { r } { | x - \frac { 1 } { n } , x + \frac { 1 } { n } [ . } \end{array}$ La suite $( u _ { n } ) _ { n }$ converge c 4 J vers x. Comme la suite $( u _ { n } ) _ { n }$ est une suite d'éléments de A, d'après l'hypothèse sa limite x est un élément de A. On a donc $x \in A$ ce qui permet de conclure que A est fermé. 0 

Remarque La situation considérée dans la proposition 5 . 2 correspond à l'ensemble $A ~ = ~ \mathbb { R } ^ { + }$ . L'ensemble A est fermé dans lR car son complémentaire $\complement A = ] - \infty , 0 [$ $x \ \in \ \complement A .$ , l 'intervalle $\left| x - \delta , x + \delta \right|$ où $\begin{array} { r } { \delta = \frac { 1 } { 2 } | \boldsymbol { x } | } \end{array}$ est un intervalle ouvert centré en x et inclus dans D'après la proposition 5 . 3 , toutes les suites d'éléments de $\mathbb { R } ^ { + }$ qui convergent ont pour limite un élément de $\mathbb { R } ^ { + }$ , autrement dit un réel positif. 

Exemple Les termes de la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = \sin ( \mathrm { e } \pi n ! )$ appartiennent à l'intervalle fermé $[ - 1 , 1 ]$ . La proposition 5 . 3 indique que si la suite $( u _ { n } ) _ { n }$ converge alors sa limite appartient nécessairement à l'intervalle $[ - 1 , 1 ]$ On montre, voir l'exercice 1 . 16 , page 54 du Cours de deuxième année, que cette suite converge vers O. 

En complément à la proposition 5.2, l'exercice suivant permet d'établir une propriété qui constitue en quelque sorte une réciproque de la propriété énoncée à la proposition 5.2 (noter cependant la présence de « à partir $\mathrm { \Delta } \mathrm { d } ^ { \prime } \mathrm { u n }$ certain rang » ) . 

EXERCICE 2 Montrer que si une suite réelle converge vers un réel strictement positif alors tous les termes de la suite sont strictement positifs à partir d'un certain rang. (Indication : on pourra s 'inspirer de la démonstration de la proposition 5 . 2 . ) 

## Exemples

1 . Montrons que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = 1 / n$ converge vers O. Pour $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé, considérons l'entier $N = E ( 1 / \varepsilon ) + 1$ . D 'après les propriétés 

$N > \varepsilon$ . On en déduit que pour tout entier n avec $n \geqslant N ,$ on a 

$$
\left| u _ {n} - 0 \right| = \frac {1}{n} \leqslant \frac {1}{N} \leqslant \varepsilon .
$$

D'après la définition 5 . 1 , on en conclut que la suite $( u _ { n } ) _ { n }$ converge vers O. 

2. Considérons la suite de terme général $( - 1 ) ^ { n }$ . L'ensemble $U = \{ u _ { n } \mid n \in \mathbb { N } \}$ a deux points d'adhérence 1 et - 1 . Si la suite converge, elle ne peut donc avoir pour limite que 1 ou - 1 . La suite ne converge pas vers - 1 . En efet, si on prend $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } } \end{array}$ alors 

$$
\forall N \in \mathbb {N} \quad \text { l'entier } n = 2 N \text { vérifie } \quad (n \geqslant N \text { et } | u _ {n} - \ell | = 2 > \varepsilon).
$$

Elle ne converge pas non plus vers 1 car si on prend $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } } \end{array}$ alors 

$$
\forall N \in \mathbb {N} \quad \text { l'entier } n = 2 N + 1 \text { vérifie } \quad (n \geqslant N \text { et } | u _ {n} - \ell | = 2 > \varepsilon).
$$

Puisqu'aucun des points d'adhérence de l'ensemble U n'est limite de la suite $( u _ { n } ) _ { n }$ , on en déduit que la suite diverge, voir la remarque faite en page 1 72 

3 . Considérons la suite de terme général $u _ { n } = n$ . Remarquons que d'après la proposition 5 . 2 , si cette suite converge, sa limite est nécessairement un rée positif. Montrons que la suite $( u _ { n } ) _ { n }$ ne converge vers aucun réel positif, c'est-à-dire montrons que 

$$
\forall \ell \in \mathbb {R} ^ {+} \quad \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \geqslant N \text {et} | u _ {n} - \ell | > \varepsilon).
$$

Soit $\ell \in \mathbb { R } ^ { + }$ et $\varepsilon = 1$ . Pour tout $N \in \mathbb { N }$ considérons l'entier $n = N + E ( \ell ) + 2$ On a $n \geqslant N$ et 

$$
\left| u _ {n} - \ell \right| = | n - \ell | = \left| N + E (\ell) + 2 - \ell \right| > \left| N + 1 \right| \geqslant 1 = \varepsilon .
$$

On peut donc conclure que l a suite $( u _ { n } ) _ { n }$ diverge. 

EXERCICE 3 En utilisant la définition 5 . 1 , déterminer la nature des suites dont le terme général est ${ \frac { 1 } { \sqrt { n } } } , ( \mathrm { i } ) ^ { n } , n ^ { 2 }$ 

PROPOSITION 5 . 4 Si la suite numérique $( u _ { n } ) _ { n }$ converge vers le scalaire R alors la suite réelle de terme général $\left| u _ { n } \right|$ converge vers le réel positif $| \ell |$ 

Démonstration Supposons que la suite numérique $( u _ { n } ) _ { n }$ converge vers le scalaire $\ell ,$ c'est-à-dire d'après la définition 5 . 1 , supposons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon).
$$
D 'après la deuxième inégalité triangulaire<sup>c7J</sup> , on a $\left| \left| u _ { n } \right| - \left| \ell \right| \right| \leqslant \left| u _ { n } - \ell \right|$ . On en déduit que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | | u _ {n} | - | \ell | | \leqslant \varepsilon)
$$

c'est-à-dire que la suite numérique de terme général $\left| u _ { n } \right|$ converge vers $| \ell |$ . D 

En général, on ne peut rien conclure sur la nature de la suite de terme général $u _ { n }$ à partir de la nature de la suite de terme général $\left| u _ { n } \right|$ - Considérons la suite de terme général $u _ { n } = ( - 1 ) ^ { n }$ . La suite de terme général $\left| u _ { n } \right|$ converge vers 1 mais la suite $( u _ { n } ) _ { n }$ diverge. Dans le cas où la suite converge vers 0 on a toutefois le résultat suivant . 

PROPOSITION 5 . 5 La suite numérique $( u _ { n } ) _ { n }$ converge vers 0 s i e t seulement si la suite réelle de terme général $\left| u _ { n } \right|$ / converge vers O . 

Démonstration Les équivalences suivantes résultent de l a définition 5 . 1 et ?J des propriétés de la valeur absolue 

$$
\begin{array}{r l} & {\underset {n \to + \infty} {\lim} u _ {n} = 0} \\ {\iff} & {\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - 0 | \leqslant \varepsilon)} \\ {\iff} & {\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} | \leqslant \varepsilon)} \\ {\iff} & {\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | | u _ {n} | - 0 | \leqslant \varepsilon)} \\ {\iff} & {\underset {n \to + \infty} {\lim} | u _ {n} | = 0} \end{array}
$$

et permettent de démontrer la proposition 

EXERCICE 4 Vérifier que la suite complexe $( u _ { n } ) _ { n }$ converge vers {:'si et seulement si la suite réelle de terme général $( \mathcal { R } \mathbf { e } ( u _ { n } ) ) _ { n }$ converge vers $\textstyle { \mathcal { R } } \mathrm { e } ( \ell )$ et la suite réelle de terme général $( \operatorname { T m } ( u _ { n } ) ) _ { n }$ converge vers $\tau _ { \mathrm { m } \left( \ell \right) }$ 

DÉFINITION 5 . 2 .X On dit que la suite réelle $( u _ { n } ) _ { n }$ tend vers +o si 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant \kappa)
$$

et on note $\operatorname* { l i m } _ { n \to + \infty } u _ { n } = + \infty .$ 

.X On dit que la suite réelle $( u _ { n } ) _ { n }$ tend vers -o si 

$$
\forall \kappa \in \mathbb {R} _ {-} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \leqslant \kappa)
$$

et on note $\operatorname* { l i m } _ { n \to + \infty } u _ { n } = - \infty .$ 

Remarque Il résulte de manière immédiate de la définition 5.2 que la suite $( u _ { n } ) _ { n }$ tend vers +o si et seulement si la suite $( - u _ { n } ) _ { n }$ tend vers -o. 

Exemple Montrons que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = n$ tend vers +o. Soient K un réel strictement positif et $N = E ( \kappa ) + 1$ ; on a $N \geqslant \kappa$ et pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on a $u _ { n } = n \geqslant N \geqslant \kappa$ . Il en résulte que 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant \kappa),
$$

ce qui d'après la définition 5.2 établit que la suite $( u _ { n } ) _ { n }$ tend vers +o. 

EXERCICE 5 Montrer que la suite de terme général $n ^ { 2 }$ tend vers +o Montrer que la suite de terme général $\sqrt { n }$ tend vers +o. 

Remarque La nature d'une suite réelle est de l'un des trois types suivants : 

- convergente vers une limite $\ell \in \mathbb { R }$ (comme la suite de terme général $\textstyle { \frac { 1 } { n } } )$ ; 

- divergente en tendant vers +o ou -o (comme la suite de terme général n) ; 

- divergente sans tendre vers +o ou -o (comme la suite de terme géné- ral $( - 1 ) ^ { n } )$ 

Par abus de langage, on dit qu'une suite a pour limite +o (resp . -o) pour signifier qu'elle tend vers +o (resp . -o) . On s 'interdira toutefois de dire qu'une suite converge vers +o ou vers -o. On dit aussi qu'une suite admet une limite dans îR pour signifier qu'elle converge vers un réel ou diverge vers +o ou vers -o. 

## 5.1.2 Suites bornées

DÉFINITION 5 . 3 Une suite numérique $( u _ { n } ) _ { n }$ est dite bornée $s \romannumeral 2$ existe un réel positif M tel que pour tout $n \in \mathbb { N }$ on ait $| u _ { n } | \leqslant M$ 

## Exemples

1 . La suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = \sin ( n )$ est bornée car pour tout $n \in \mathbb { N }$ on a $\left| u _ { n } \right| \leqslant 1$ 

2. La suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = e ^ { n }$ n 'est pas bornée car<sup>csJ</sup> quel que soit le réel positif M, pour le terme de rang $n = \mathrm { E } ( \ln ( n + 1 ) ) + 1 \mathrm { o n } \mathrm { ~ a ~ } | u _ { n } | > M$ 

DÉFINITION 5.4 ✗ Une suite réelle $(u_n)_n$ est dite majorée s'il existe un réel A tel que pour tout $n \in \mathbb{N}$ on ait $u_n \leqslant A$ . Ce réel A est appelé un majorant de la suite $(u_n)_n$ .

✗ Une suite réelle $(u_n)_n$ est dite minorée s'il existe un réel B tel que pour tout $n \in \mathbb{N}$ on ait $u_n \geqslant B$ . Ce réel B est appelé un minorant de la suite $(u_n)_n$ . 

## Remarques

1. On rappelle que lR est un corps totalement ordonné mais que ce n 'est pas le cas de <C. La notion de suite minorée ou majorée $\mathbf { n } ^ { \prime } \mathbf { a }$ donc de sens que pour les suites réelles . 

2. Dire que la suite $( u _ { n } ) _ { n }$ est majorée (resp. minorée) revient à dire, voir la définition 3.3, page 95, que l'ensemble $U = \{ u _ { n } \mid n \in \mathbb { N } \}$ des valeurs prises par la suite est un ensemble majoré (resp . minoré) 

PROPOSITION 5.6 Toute suite numérique convergente est bornée. 

Démonstration Supposons que la suite $( u _ { n } ) _ { n }$ converge vers C. La définition 5.1, où l'assertion quantifiée est considérée avec $\varepsilon = 1$ , indique que 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \Longrightarrow | u _ {n} - \ell | \leqslant 1).
$$

Pour $n \geqslant N _ { 1 }$ on a 

$$
\left| u _ {n} \right| = \left| u _ {n} - \ell + \ell \right| \leqslant \left| u _ {n} - \ell \right| + \left| \ell \right| \leqslant 1 + \left| \ell \right|.
$$

La suite est donc majorée par $M = \operatorname* { m a x } ( u _ { 0 } , u _ { 1 } , \dots , u _ { N _ { 1 } - 1 } , 1 + | \ell | ) .$ 

```txt
PROPOSITION 5.7 ✗ Une suite réelle est bornée si et seulement si elle est à la fois majorée et minorée.
✗ Toute suite réelle tendant vers +∞ est minorée. Toute suite réelle tendant vers -∞ est majorée. 
```

Démonstration � La première assertion se démontre aisément en utilisant les propriétés de la valeur absolue. Si la suite réelle $( u _ { n } ) _ { n }$ est bornée par $M \in \mathbb { R } ^ { + }$ alors M est un majorant et - lvl est un minorant de la suite. Réciproquement , si la suite réelle $( u _ { n } ) _ { n }$ est majorée par le réel A et minorée par le réel B alors elle est bornée par $M = \operatorname* { m a x } ( | A | , | B | )$ 

� Montrons que toute suite réelle tendant vers +o est minorée. Supposons ( J que la suite $( u _ { n } ) _ { n }$ tend vers +o. On a 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \Longrightarrow u _ {n} \geqslant 1).
$$

La suite est donc minorée par $M = \operatorname* { m i n } ( u _ { 0 } , u _ { 1 } , \dots , u _ { N _ { 1 } - 1 } , 1 )$ . Sur le même principe, on vérifie que toute suite réelle tendant vers -o est majorée. 0 

## Remarques

1. Une suite bornée n 'est pas nécessairement convergente. C 'est le cas de la suite de terme général $( - 1 ) ^ { n }$ qui est bornée par 1 mais qui diverge. 

2. Une suite réelle tendant vers +o n 'est pas majorée mais une suite qui n 'est pas majorée ne tend pas nécessairement vers +o. C 'est le cas de la suite de terme général $( - 1 ) ^ { n }$ n qui n'est pas majorée et qui ne tend pas vers +o. 

## 5.2 Propriétés

## 5.2.1 Propriétés algébriques pour les suites numériques

On munit l'ensemble 8 des suites numériques de deux lois de composition interne $+ _ { \mathcal { s } }$ et $\times _ { s }$ définies de la manière suivante. Si $\boldsymbol { u } = ( u _ { n } ) _ { n }$ et $\boldsymbol { v } = ( v _ { n } ) _ { n }$ sont deux éléments de $s ,$ on définit $u + s v$ comme étant la suite de terme généra $u _ { n } + v _ { n }$ et $u \times _ { s } v$ comme étant la suite de terme général $u _ { n } \times v _ { n }$ 

On vérifie aisément les propriétés suivantes en utilisant les propriétés <sup>(</sup>loJ de la somme et du produit dans R 

1. La loi $+ _ { s }$ est associative : $\forall ( u , v , w ) \in \mathcal { S } ^ { 3 } \quad ( u + _ { s } v ) + _ { s } w = u + _ { s } ( v + _ { s } w )$ 

2. La loi $+ _ { s }$ est commutative : $\forall ( u , v ) \in \mathcal { S } ^ { 2 } \quad u + _ { s } v = v + _ { s } u$ 

3 . L'ensemble 8 possède un élément neutre pour $+ _ { s }$ , noté $( 0 ) _ { n }$ qui est la suite dont tous les termes sont nuls (cette suite est appelée la suite $n u l l e )$ . On a $\forall u \in { \mathcal { S } } \quad u + _ { s } ( 0 ) _ { n } = u .$ 

4. Tout élément $\boldsymbol { u } = ( u _ { n } ) _ { n }$ de 8 possède un symétrique pour la loi $+ _ { s }$ noté $^ { - u }$ qui est la suite de terme général $- u _ { n }$ . On a $u + _ { s } \left( - u \right) = 0$ 

5. La loi $\times _ { s }$ est associative : 

$$
\forall (u, v, w) \in \mathcal {S} ^ {3} \quad (u \times_ {\mathcal {S}} v) \times_ {\mathcal {S}} w = u \times_ {\mathcal {S}} (v \times_ {\mathcal {S}} w).
$$

6 . La loi $\times _ { s }$ est commutative : $\forall ( u , v ) \in \mathcal { S } ^ { 2 } \quad u \times _ { s } \upsilon = \upsilon \times _ { s } u$ 

7. La loi $\times _ { s }$ est distributive par rapport $\dot { \mathsf { a } } + \mathsf { \boldsymbol { s } }$ 

$$
\forall (u, v, w) \in \mathcal {S} ^ {3} \quad u \times_ {\mathcal {S}} (v + _ {\mathcal {S}} w) = (u \times_ {\mathcal {S}} v) + (u \times_ {\mathcal {S}} w).
$$

8. L'ensemble 8 possède un élément neutre pour $\times _ { s }$ , noté ( l ) n qui est la suite de terme général 1 . On a \lu $\in \mathcal { S } \quad u \times _ { s } ( 1 ) _ { n } = u .$ 

Si u est une suite dont tous les termes sont non nuls , on note $1 / u$ le symétrique de u pour la loi $\times _ { s }$ • Le terme général de la suite $1 / u$ est $1 / u _ { n }$ 

On munit l'ensemble 8 d'une loi de composition externe que l'on note · et que l'on définit de la manière suivante : si $u = ( u _ { n } ) _ { n } \in \mathcal { S }$ et, $\lambda \in \mathbb { R }$ , la suite $\lambda \cdot u$ est la suite de terme généra $\lambda \times u _ { n }$ . On a les propriétés suivantes. 

12. $\forall u\in S$ $1\cdot u = u$ 

$$
\forall (u, v) \in \mathcal {S} ^ {2} \quad \forall \lambda \in \mathbb {K} \quad \lambda \cdot (u + _ {s} v) = \lambda \cdot u + _ {s} \lambda \cdot v.
$$

10. $\forall u \in S \quad \forall ( \lambda , \mu ) \in \mathbb { K } ^ { 2 } \quad ( \lambda + \mu ) \cdot u = \lambda \cdot u + _ { s } \mu \cdot u .$ 

11. $\forall u \in S \quad \forall ( \lambda , \mu ) \in \mathbb { K } ^ { 2 } \quad \lambda \cdot ( \mu \cdot u ) = ( \lambda \times \mu ) \cdot u .$ 

PROPOSITION 5.8 L'ensemble S des suites numériques muni des lois de composition interne +s et ×s est un anneau commutatif $^{(11)}$ . 

Démonstration Cela traduit les propriétés 1 à 7 ci dessus, voir la définition 2.36, page 66. 0 

Nous verrons dans la suite de ce cours que les propriétés 1 à 4 et 9 à 1 2 confèrent à l'ensemble S des suites numériques une structure d'espace vectoriel. 

Nous noterons aussi plus simplement + et x les lois +s et x5 Les propositions qui suivent sont d'un grand intérêt pratique puisqu'elles permettent de déterminer la nature des suites u + v ou $u \times v$ en fonction de la nature des suites u et V . 

PROPOSITION 5.9 Soient u et v deux suites numériques de terme général $u_n$ et $v_n$ et soit $\lambda$ un scalaire. $\times$ Si les suites u et v convergent respectivement vers $\ell$ et $\ell'$ alors la suite $u + v$ converge vers $\ell + \ell'$ . $\times$ Si les suites u et v convergent respectivement vers $\ell$ et $\ell'$ alors la suite $u \times v$ converge vers $\ell \times \ell'$ . $\times$ Si la suite u converge vers $\ell$ alors la suite $\lambda \cdot u$ converge vers $\lambda \times \ell$ . $\times$ Si les suites u et v convergent respectivement vers $\ell$ et $\ell'$ et si $\ell' \neq 0$ alors la suite $u/v$ converge vers $\ell/\ell'$ . 

Démonstration Cette proposition est admise. Les assertions énoncées se dé- montrent en utilisant la définition de la convergence d'une suite, voir la dé- finition 5 .1. On pourra consulter la démonstration de la proposition 1 3 . 1 2 , page 608 , qui est très similaire. 0 

Remarque Si la suite u converge et la suite v diverge alors la suite $u + v$ diverge. Mais si les deux suites u et v divergent alors on ne peut rien conclure quant à la nature de la suite $u + v$ ; elle peut diverger ou converger. Considérons par exemple les suites de terme général $u _ { n } = ( - 1 ) ^ { n } \operatorname { e t } v _ { n } = ( - 1 ) ^ { n + 1 }$ . Ces deux suites divergent mais la suite de terme général $u _ { n } + v _ { n }$ est la suite nulle et converge. 

## 5.2.2 Autres propriétés algébriques pour les suites réelles

Dans le cas où les deux suites u et v ne convergent pas toutes les deux dans � la nature des suites u + v et u x v ne peut être établie que sous certaines hypothèses supplémentaires sur les suites u et v. Les cas où il est possible de statuer sur la nature des suites u + v et u x v sont indiqués dans les trois propositions suivantes . Tous les autres cas correspondent à des situations où il n 'est pas possible de conclure sur la nature de la suite sans une étude plus approfondie (on parle de forme indéterminée). 

## PROPOSITION 5.10 Soient u et v deux suites réelles.

)< Si la suite u tend vers +o et si la suite v est minorée (en particulier si la suite v a pour limite $\ell \in \mathbb { R } \cup \{ + \infty \} )$ alors la suite u + v tend vers + o . 

)< Si l a suite u tend vers - o et s i l a suite v est majorée (en particulier s i la suite v a pour limite $\ell \in \mathbb { R } \cup \{ - \infty \} )$ alors la suite u + v tend vers - o . 

## PROPOSITION 5.11 Soient u e t v deux suites réelles.



)< Si la suite u tend vers +o et si la suite v a pour limite $\ell \in \mathbb { R } _ { + } ^ { * } \cup \{ + \infty \}$ alors la suite u x v tend vers + o . 





)< Si l a suite u tend vers +o et s i l a suite v a pour limite $\ell \in \mathbb { R } _ { - } ^ { * } \cup \{ - \infty \}$ alors l a suite u x v tend vers - o . 





)< Si l a suite u tend vers -o e t s i l a suite v a pour limite f E � '._ U { - o } alors l a suite u x v tend vers + o . 





)< Si la suite u tend vers -o e t s i l a suite v a pour limite f E �+ U { + o } alors la suite u x v tend vers - o . 



## PROPOSITION 5.12 Soit u une suite réelle.



)< Si la suite u à termes tous non nuls tend vers + o ou vers - o alors la suite I/u converge vers O . 





)< Si l a suite à termes strictement positifs (resp. négatifs) u converge vers 0 alors la suite I/u tend vers +o (resp . -o). 





)< Si la suite u tend vers +o {resp. - o) et si À est un réel strictement positif alors la suite À· u tend vers +o (resp. - o) . 



)< Si l a suite u tend vers +o (resp . - o) et s i µ est u n réel strictement négatif alors la suiteµ· u tend vers -o (resp. +o}. 

On peut résumer les propriétés qui ont été énoncées dans les propositions pré cédentes sous forme de tableaux. Le tableau suivant indique la limite éventuelle de la suite u + v en fonction de la limite des suites u et v. On écrit IND pou forme indéterminée lorsque les hypothèses ne sont pas sufisantes pour conclure. On écrit PL pour signifier qu 'il n'y a pas de limite dans ÏR. 

<table><tr><td><eq>v + u</eq></td><td><eq>\ell&#x27;</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td>PL</td></tr><tr><td><eq>\ell</eq></td><td><eq>\ell + \ell&#x27;</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td>PL</td></tr><tr><td><eq>+\infty</eq></td><td><eq>+\infty</eq></td><td><eq>+\infty</eq></td><td>IND</td><td>IND</td></tr><tr><td><eq>-\infty</eq></td><td><eq>-\infty</eq></td><td>IND</td><td><eq>-\infty</eq></td><td>IND</td></tr><tr><td>PL</td><td>PL</td><td>IND</td><td>IND</td><td>IND</td></tr></table>


Le tableau suivant indique la limite éventuelle de la suite $u \times v$ en fonction de la limite des suites u et v .


<table><tr><td><eq>v \times u</eq></td><td><eq>\ell&#x27; &gt; 0</eq></td><td><eq>\ell&#x27; = 0</eq></td><td><eq>\ell&#x27; &lt; 0</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td>PL</td></tr><tr><td><eq>\ell &gt; 0</eq></td><td><eq>\ell\ell&#x27;</eq></td><td>0</td><td><eq>\ell\ell&#x27;</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td>PL</td></tr><tr><td><eq>\ell = 0</eq></td><td>0</td><td>0</td><td>0</td><td>IND</td><td>IND</td><td>IND</td></tr><tr><td><eq>\ell &lt; 0</eq></td><td><eq>\ell\ell&#x27;</eq></td><td>0</td><td><eq>\ell\ell&#x27;</eq></td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td><td>PL</td></tr><tr><td><eq>+\infty</eq></td><td><eq>+\infty</eq></td><td>IND</td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td>IND</td></tr><tr><td><eq>-\infty</eq></td><td><eq>-\infty</eq></td><td>IND</td><td><eq>+\infty</eq></td><td><eq>-\infty</eq></td><td><eq>+\infty</eq></td><td>IND</td></tr><tr><td>PL</td><td>PL</td><td>IND</td><td>PL</td><td>IND</td><td>IND</td><td>IND</td></tr></table>


On dispose à présent de la possibilité de déterminer la nature d'une suite numé- rique beaucoup plus simplement $\mathrm { \ q u ^ { \prime } e n }$ utilisant la définition 5. 1 . La méthode consiste à scinder le terme général de la suite à étudier en faisant apparaître le terme général de suites dont on connaît la nature (ou dont la nature est facile à déterminer) et on conclut en utilisant les résultats des propositions 5 .9 à 5 . 12 . 


## Exemples

1 . Nous avons montré que la suite de terme général n tendait vers +o. On en déduit que la suite de terme général $n ^ { 2 }$ (qui est le produit de cette suite par elle-même) tend également vers +o. On peut alors afirmer que la suite $( v _ { n } ) _ { n }$ de terme général $\upsilon _ { n } = 3 n ^ { 2 }$ et la suite $( w _ { n } ) _ { n }$ de terme général $w _ { n } = 5 n$ tendent toutes les deux vers +o. Finalement, on peut conclure que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = 3 n ^ { 2 } + 5 n$ tend vers +o car elle est la somme de la suite $( v _ { n } ) _ { n }$ et de la suite $( w _ { n } ) _ { n }$ 

2. Considérons la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = 3 n ^ { 2 } - 5 n$ . Elle est la somme de la suite $( v _ { n } ) _ { n }$ de terme général $v _ { n } = 3 n ^ { 2 }$ et de la suite $( w _ { n } ) _ { n }$ de terme général $w _ { n } = - 5 n$ . La suite $( v _ { n } ) _ { n }$ tend vers +o alors que la suite $( w _ { n } ) _ { n }$ tend vers -o. Nous sommes dans un cas d'indétermination quant à la nature de la suite $( u _ { n } ) _ { n }$ · Pour lever cette indétermination, remarquons que 

$$
u _ {n} = n ^ {2} \left(3 - \frac {5}{n}\right).
$$

La suite de terme général n tend vers +o donc d'après la proposition 5. 10 la suite de terme général $1 / n$ tend vers 0 et par conséquent la suite de terme général $5 / n$ tend également vers O. On en déduit que la suite de terme général $3 - 5 / n$ admet pour limite 3 qui est un réel strictement positif. On en conclut d'après la proposition 5 . 10 que la suite $( u _ { n } ) _ { n }$ tend vers +o. 

3 . Considérons la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = { \sqrt { 2 n - 1 } } - { \sqrt { 2 n + 1 } }$ . La suite de terme général $\sqrt { 2 n - 1 }$ tend vers +o alors que la suite de terme général $- { \sqrt { 2 n + 1 } }$ tend vers - o (nous le justifierons de manière précise dans la suite du chapitre) . Nous sommes là encore dans un cas d'indétermination quant à la nature de la suite $( u _ { n } ) _ { n }$ · Pour lever cette indétermination, remarquons que < 12) 

$$
u _ {n} = \frac {\left(\sqrt {2 n - 1} - \sqrt {2 n + 1}\right) \left(\sqrt {2 n - 1} + \sqrt {2 n + 1}\right)}{\sqrt {2 n - 1} + \sqrt {2 n + 1}} = - \frac {2}{\sqrt {2 n - 1} + \sqrt {2 n + 1}}.
$$

La suite de terme général $\sqrt { 2 n - 1 } + \sqrt { 2 n + 1 }$ tend vers +o. On en déduit d'après la proposition 5 . 10 que la suite $( u _ { n } ) _ { n }$ admet pour limite O. 

## 5.2.3 Propriétés d'ordre pour les suites réelles

La proposition suivante indique que si tous les termes d'une suite réelle convergente appartiennent à partir d'un certain rang à un intervalle fermé donné, alors la limite de la suite appartient nécessairement à ce même intervalle. Il s'agit suivants de l 'ensemble $A : [ a , + \infty [ , ] - \infty , b ]$ et $[ a , b ]$ 

PROPOSITION 5.13 (Passage à la limite dans les inégalités) Soient $( u _ { n } ) _ { n }$ une suite réelle convergeant vers le réel f, et $( a , b ) \in \mathbb { R } ^ { 2 }$ 

J( Si tous les termes de la suite $( u _ { n } ) _ { n }$ sont minorés par le réel a à partir d 'un certain rang alors $\ell \geqslant a .$ . A utrement dit, 

$$
\left(\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant a)\right) \quad \Longrightarrow \quad \ell \geqslant a.
$$

J( Si tous les termes de la suite $( u _ { n } ) _ { n }$ sont majorés par le réel b à partir d 'un certain rang alors $\ell \leqslant b .$ Autrement dit, 

$$
\left(\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \leqslant b)\right) \quad \Longrightarrow \quad \ell \leqslant b.
$$

J( Si tous les termes de la suite $( u _ { n } ) _ { n }$ à partir d 'un certain rang appartiennent à l 'intervalle [a, b] alors $\ell \in [ a , b ]$ . A utrement dit, 

$$
\left(\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow a \leqslant u _ {n} \leqslant b)\right) \quad \Longrightarrow \quad a \leqslant \ell \leqslant b.
$$

Remarque L'assertion $\left( \exists N \ \in \ \mathbb { N } \quad \forall n \ \in \ \mathbb { N } \quad ( n \ \geqslant \ N \implies u _ { n } \ > \ a ) \right)$ ne permet pas de conclure que $\ell > a .$ . On peut seulement conclure que la limite vérifie $\ell \geqslant a$ . Par exemple la suite de terme général $u _ { n } = 1 / n$ vérifie $u _ { n } > 0$ pour tout $n \in \mathbb { N } ^ { * }$ mais $\scriptstyle \operatorname* { l i m } _ { n \to + \infty } u _ { n } = 0$ 

La proposition suivante indique que si la limite d'une suite réelle appartient à un intervalle ouvert donné alors à partir d'un certain rang, tous les termes de la suite appartiennent à ce même intervalle. 

PROPOSITION 5.14 Soient $(u_n)_n$ une suite réelle convergeant vers le réel $\ell$ et $(a,b) \in \mathbb{R}^2$ . Si $a < \ell < b$ alors il existe un entier $N$ tel que $\forall n \in \mathbb{N}$ ( $n \geqslant N \Longrightarrow a < u_n < b$ ). 

Démonstration Considérons le réel $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } \operatorname* { m i n } ( b - \ell , \ell - a ) } \end{array}$ . On a $\varepsilon > 0 ,$ $\ell - \varepsilon > a$ e t $\ell + \varepsilon < b .$ . Puisque la suite $( u _ { n } ) _ { n }$ converge vers R, d'après la définition 5. 1 , 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | u _ {n} - \ell | \leqslant \varepsilon).
$$

Autrement dit, pour $n \geqslant N$ on a $\ell - \varepsilon \leqslant u _ { n } \leqslant \ell + \varepsilon .$ . Comme $\ell - \varepsilon > a$ et $\ell + \varepsilon < b ,$ , on en conclut que $a < u _ { n } < b$ pour tout entier n supérieur à N. D 

THÉORÈME 5.1 (Théorème d'encadrement)
Soient $(u_n)_n$ , $(v_n)_n$ et $(w_n)_n$ trois suites réelles vérifiant $\exists N \in \mathbb{N} \quad \forall n \in \mathbb{N} \quad (n \geqslant N \Longrightarrow u_n \leqslant v_n \leqslant w_n)$ .
✗ Si les suites $(u_n)_n$ , $(v_n)_n$ et $(w_n)_n$ convergent respectivement vers $\ell_1, \ell_2$ et $\ell_3$ alors $\ell_1 \leqslant \ell_2 \leqslant \ell_3$ .
✗ Si les suites $(u_n)_n$ et $(w_n)_n$ convergent vers une même limite $\ell \in \mathbb{R}$ alors la suite $(v_n)_n$ converge vers $\ell$ . 

Démonstration Ç'.: Considérons trois suites $( u _ { n } ) _ { n } , ( v _ { n } ) _ { n }$ et $( w _ { n } ) _ { n }$ convergeant respectivement vers $\ell _ { 1 } , \ell _ { 2 }$ et $\ell _ { 3 }$ . Utilisons un raisonnement par l'absurde pour montrer que si pour tout $n \in \mathbb N$ avec $n \geqslant N$ on a $u _ { n } \leqslant v _ { n }$ alors $\ell _ { 1 } \leqslant \ell _ { 2 }$ (14) <sup>(</sup>1<sup>4)</sup> Supposons par conséquent que $u _ { n } \leqslant v _ { n }$ pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ et que $\ell _ { 1 } > \ell _ { 2 }$ . On a dans ce cas $\begin{array} { r } { \ell _ { 1 } > \frac { 1 } { 2 } ( \ell _ { 1 } + \ell _ { 2 } ) } \end{array}$ et la proposition 5. 14 indique que 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N _ {1} \implies \frac {1}{2} (\ell_ {1} + \ell_ {2}) <   u _ {n}\right).
$$

On a aussi $\begin{array} { r } { \ell _ { 2 } < \frac { 1 } { 2 } ( \ell _ { 1 } + \ell _ { 2 } ) } \end{array}$ , donc d'après la proposition 5 . 14 , 

$$
\exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N _ {2} \implies v _ {n} <   \frac {1}{2} (\ell_ {1} + \ell_ {2})\right).
$$

On en déduit que pour tout entier n supérieur à max $( N _ { 1 } , N _ { 2 } )$ on a 

$$
v _ {n} <   \frac {1}{2} (\ell_ {1} + \ell_ {2}) <   u _ {n}.
$$

Ceci contredit l'hypothèse selon laquelle $u _ { n } \leqslant v _ { n }$ pour tout $n \geqslant N$ et achève le raisonnement par l'absurde. On procède de la même manière pour montrer que $\ell _ { 2 } \leqslant \ell _ { 3 }$ ce qui permet d'en déduire que l'on a $\ell _ { 1 } \leqslant \ell _ { 2 } \leqslant \ell _ { 3 }$ . La première partie du théorème est démontrée. 

� Soit E: un réel strictement positif fixé. Par hypothèse les suites $( u _ { n } ) _ { n }$ et $( w _ { n } ) _ { n }$ convergeant vers $\ell ,$ on a d'après la définition 5 . 1 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \implies | u _ {n} - \ell | \leqslant \varepsilon),\tag{2}
$$

$$
\exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \implies | w _ {n} - \ell | \leqslant \varepsilon).\tag{3}
$$

Par ailleurs, l 'hypothèse 

$$
\forall n \in \mathbb {N} \quad (n \geqslant N \implies u _ {n} \leqslant v _ {n} \leqslant w _ {n})
$$

implique que 

$$
\forall n \in \mathbb {N} \quad (n \geqslant N \implies u _ {n} - \ell \leqslant v _ {n} - \ell \leqslant w _ {n} - \ell).
$$

Soit $N _ { 3 } = \operatorname* { m a x } ( N , N _ { 1 } , N _ { 2 } )$ . Pour $n \geqslant N _ { 3 }$ on a d'après (2) et (3) , 

$$
- \varepsilon \leqslant u _ {n} - \ell \leqslant v _ {n} - \ell \leqslant w _ {n} - \ell \leqslant \varepsilon .
$$

Ainsi pour tout entier n supérieur à $N _ { 3 }$ on a $\left. v _ { n } - \ell \right. \leqslant \varepsilon$ . D 'après la définition 5. 1 , on en conclut que la suite $( v _ { n } ) _ { n }$ converge vers R. La seconde partie du théorème est démontrée. D 

Exemple Considérons la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \frac { 1 } { n } \sin ( n ) } \end{array}$ . Compte tenu du fait que la fonction sinus est majorée par 1 et minorée par - 1 , pour tout $n \in \mathbb { N } ^ { * }$ on a 

$$
- \frac {1}{n} \leqslant \frac {\sin (n)}{n} \leqslant \frac {1}{n}.
$$

Nous avons montré que la suite de terme général 1/n tendait vers O. Il en est de même d'après la proposition 5.9 de la suite de terme général $- 1 / n$ . Le théorème d'encadrement permet de conclure que la suite $( u _ { n } ) _ { n }$ converge vers O. 

La proposition suivante joue un rôle analogue au théorème d'encadrement dans le cas des suites qui tendent vers +o ou vers - o . 

PROPOSITION 5.15 Soient $( u _ { n } ) _ { n }$ e t $( v _ { n } ) _ { n }$ deux suites réelles vérifiant 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \leqslant v _ {n}).
$$

)< Si la suite $( u _ { n } ) _ { n }$ tend vers +o alors la suite $( v _ { n } ) _ { n }$ tend vers +o . 

)< Si la suite $( v _ { n } ) _ { n }$ tend vers o alors la suite $( u _ { n } ) _ { n }$ tend vers - o . 

Démonstration � Supposons que la suite $( u _ { n } ) _ { n }$ tend vers + o , c'est-à-dire d'après la définition 5.2, supposons que 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \implies u _ {n} \geqslant \kappa).
$$

Par hypothèse 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies u _ {n} \leqslant v _ {n}).
$$

On en déduit que pour tout entier n supérieur à $N _ { 2 } = \operatorname* { m a x } ( N _ { 1 } , N )$ on a $v _ { n } \geqslant u _ { n } \geqslant \kappa$ . Ainsi 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \implies v _ {n} \geqslant \kappa)
$$

et d'après la définition 5.2 , on en conclut que la suite $( v _ { n } ) _ { n }$ tend vers +o. 

[:'. Supposons que la suite $( v _ { n } ) _ { n }$ tend vers - o . La suite $( w _ { n } ) _ { n }$ de terme généra $w _ { n } = - v _ { n }$ tend vers +o et d'après l 'hypothèse de la proposition 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies w _ {n} \leqslant - u _ {n}).
$$

De la première partie de la démonstration, on en déduit que la suite de terme général $- u _ { n }$ tend vers +o. Cela implique que la suite $( u _ { n } ) _ { n }$ tend vers - o . D 

## 5.3 Monotonie

## 5.3.1 Suites réelles monotones

DÉFINITION 5.5
✗ On dit que la suite réelle $(u_n)_n$ est croissante si : $\forall n \in \mathbb{N} \quad u_{n+1} \geqslant u_n$ .
✗ On dit que la suite réelle $(u_n)_n$ est strictement croissante si : $\forall n \in \mathbb{N} \quad u_{n+1} > u_n$ .
✗ On dit que la suite réelle $(u_n)_n$ est décroissante si : $\forall n \in \mathbb{N} \quad u_{n+1} \leqslant u_n$ .
✗ On dit que la suite réelle $(u_n)_n$ est strictement décroissante si : $\forall n \in \mathbb{N} \quad u_{n+1} < u_n$ .
✗ On dit qu'une suite réelle est monotone si elle est croissante ou décroissante.
On dit qu'une suite réelle est strictement monotone si elle est strictement croissante ou strictement décroissante. 

## Remarques

1 . Une suite peut n 'être ni croissante, ni décroissante. C 'est le cas de la suite de terme général $( - 1 ) ^ { n }$ . La négation de l'assertion « la suite est croissante » n'est donc pas « la suite est décroissante» mais « il existe un entier naturel n pour lequel $u _ { n + 1 } < u _ { n } \gg$ 

2. Pour montrer qu'une suite réelle $( u _ { n } ) _ { n }$ est croissante, on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } - u _ { n } \geqslant 0$ . Pour montrer $\mathrm { \ q u } ^ { * }$ une suite réelle $( u _ { n } ) _ { n }$ est décroissante, on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } - u _ { n } \leqslant 0$ 

3 . Si tous les termes de la suite $( u _ { n } ) _ { n }$ sont strictement positifs, alors pour montrer que la suite est croissante on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } / u _ { n } \geqslant 1$ Pour montrer qu'elle est décroissante, on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } / u _ { n } \leqslant 1$ 

4 . S i tous les termes de la suite $( u _ { n } ) _ { n }$ sont strictement négatifs, alors pour montrer que la suite est croissante on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } / u _ { n } \leqslant 1$ Pour montrer qu'elle est décroissante, on peut montrer que pour tout $n \in \mathbb { N }$ on a $u _ { n + 1 } / u _ { n } \geqslant 1$ 

5 . Il résulte de manière directe de la définition que si la suite $( u _ { n } ) _ { n }$ est croissante (resp. décroissante) alors la suite de terme général $- u _ { n }$ est une suite décroissante (resp . croissante) . 

6. Rappelons que le corps <C n'étant pas muni de relation d'ordre, la notion de suite monotone ne peut pas avoir de sens pour une suite complexe. 

## Exemples

1. La suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k ^ { p } } } \end{array}$ où $p \in \mathbb { N } ^ { * }$ est strictement croissante puisque pour tout $n \in \mathbb { N }$ , 

$$
u _ {n + 1} - u _ {n} = \frac {1}{(n + 1) ^ {p}} > 0.
$$

2 . Montrons que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = \mathrm { e } ^ { 2 n + \frac { 1 } { n } }$ est strictement croissante. Il s'agit d 'une suite à termes strictement positifs . Pour tou $n \in \mathbb { N } ^ { * }$ ， on a 

$$
\frac {u _ {n + 1}}{u _ {n}} = \mathrm{e} ^ {2 - \frac {1}{n (n + 1)}}.
$$

Comme $\begin{array} { r } { 0 < \frac { 1 } { n ( n + 1 ) } < 1 } \end{array}$ pour tout $n \in \mathbb { N } ^ { * }$ , on a $\begin{array} { r } { 1 < 2 - \frac { 1 } { n ( n + 1 ) } < 2 } \end{array}$ . La fonction exponentielle étant croissante, on obtient $\begin{array} { r } { \frac { u _ { n + 1 } } { u _ { n } } > \mathrm { e } ^ { 1 } > 1 , \dot { } i . e . \mathrm { \ } u _ { n + 1 } > u _ { n } } \end{array}$ 

3. Considérons la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k } - \ln ( n ) } \end{array}$ . Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
u _ {n + 1} - u _ {n} = \frac {1}{n + 1} - \ln \left(\frac {n}{n + 1}\right).
$$

Pour déterminer le signe de $u _ { n + 1 } - u _ { n }$ , considérons la fonction f définie sur $\mathbb { R } _ { + } ^ { * }$ par 

$$
f (x) = \frac {1}{x + 1} - \ln \left(\frac {x}{x + 1}\right).
$$

L'application $f$ est dérivable sur $\mathbb { R } _ { + } ^ { * }$ et $f ^ { \prime } : x \in \mathbb { R } _ { + } ^ { * } \mapsto \frac { 1 } { x ( x + 1 ) ^ { 2 } }$ • Cette dérivée étant à valeurs strictement positives , l'application $f$ est strictement croissante sur $\mathbb { R } _ { + } ^ { * }$ . De plus, puisque $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } f ( x ) = 0 , } \end{array}$ f est nécessairement à valeurs strictement négatives sur $\mathbb { R } _ { + } ^ { * }$ . On en déduit que pour tout $n \in \mathbb { N } ^ { * }$ ， 

$$
u _ {n + 1} - u _ {n} = f (n) <   0.
$$

La suite $( u _ { n } ) _ { n }$ est donc strictement décroissante. 

```txt
PROPOSITION 5.16
✗ Si les suites réelles u et v sont croissantes (resp. décroissantes) alors la suite u + v est croissante (resp. décroissante).
✗ Si les suites réelles u et v sont à termes positifs et croissantes (resp. décroissantes) alors la suite u × v est croissante (resp. décroissante).
✗ Si la suite u est croissante (resp. décroissante) alors pour tout réel λ positif la suite λ · u est croissante (resp. décroissante) et pour tout réel μ négatif la suite μ · u est décroissante (resp. croissante). 
```

Démonstration La vérification est aisée en utilisant la définition 5.5 et les propriétés de la relation d'ordre sur R D 

## THÉORÈME 5.2

X Toute suite croissante et majorée est convergente. 

X Toute suite décroissante et minorée est convergente. 

Démonstration � Soit $( u _ { n } ) _ { n }$ une suite croissante et majorée par un réel NI. L'ensemble $U = \{ u _ { n } \mid n \in \mathbb { N } \}$ est une partie non vide et majorée (par M) de JR, ( 16) 

$$
\forall n \in \mathbb {N} \quad u _ {n} \leqslant \ell \quad \text { et } \quad \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad u _ {N _ {\varepsilon}} > \ell - \varepsilon
$$

Par ailleurs , comme la suite $( u _ { n } ) _ { n }$ est croissante, pour tout $n \in \mathbb { N }$ avec $n \geqslant N _ { \varepsilon }$ on a $u _ { n } \geqslant u _ { N _ { \epsilon } }$ . On en déduit que pour tout $n \in \mathbb { N }$ avec $n \geqslant N _ { \varepsilon }$ 

$$
\ell \geqslant u _ {n} \geqslant u _ {N _ {\varepsilon}} > \ell - \varepsilon ,
$$

autrement dit que $0 \leqslant \ell - u _ { n } < \varepsilon$ . Ainsi , pour tout réel strictement positif c il existe un entier $N _ { \epsilon }$ tel que pour tout entier n supérieur à $N _ { \epsilon }$ on ait $\left. u _ { n } - \ell \right. \leqslant \varepsilon$ D'après la définition 5. 1 , cela signifie que la suite $( u _ { n } ) _ { n }$ converge vers C. 

� La deuxième assertion se déduit de la première en appliquant le résultat qui vient d 'être établi à la suite $( v _ { n } ) _ { n }$ de terme général $\ v _ { n } = - u _ { n }$ . Si la suite $( u _ { n } ) _ { n }$ est décroissante e t minorée alors l a suite $( v _ { n } ) _ { n }$ est croissante e t majorée. D 

Exemple Nous avons établi page 188 que la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k } - \ln ( n ) } \end{array}$ est décroissante. Montrons qu'elle est minorée. Pour tout $k \in \mathbb { N } ^ { * }$ , la fonction $x \mapsto 1 / x$ est majorée sur l 'intervalle $\left[ k , k + 1 \right]$ par $1 / k$ et est minorée par 0, i.e : $\forall x \in [ k , k + 1 ] \quad 0 \leqslant 1 / x \leqslant 1 / k$ . On en déduit que 

$$
\forall k \in \mathbb {N} ^ {*} \quad 0 \leqslant \int_ {k} ^ {k + 1} \frac {1}{x} \mathrm{d} x \leqslant \int_ {k} ^ {k + 1} \frac {1}{k} \mathrm{d} x.
$$

Or, 

$$
\int_ {k} ^ {k + 1} \frac {1}{x} \mathrm{d} x = \ln (k + 1) - \ln (k) \quad \text {et} \quad \int_ {k} ^ {k + 1} \frac {1}{k} \mathrm{d} x = \frac {1}{k}.
$$

On a donc pour tout $n \in \mathbb { N } ^ { * }$ 

$$
0 \leqslant \sum_ {k = 1} ^ {n} (\ln (k + 1) - \ln (k)) \leqslant \sum_ {k = 1} ^ {n} \frac {1}{k}.
$$

La première somme vaut $\begin{array} { r } { \sum _ { k = 1 } ^ { n } \left( \ln ( k { + } 1 ) { - } \ln ( k ) \right) = \ln ( n { + } 1 ) { - } \ln ( 1 ) = \ln ( n { + } 1 ) } \end{array}$ O n e n conclut que pour tout $\boldsymbol { n } \in \mathbb { N } ^ { * }$ 

$$
u _ {n} = \sum_ {k = 1} ^ {n} \frac {1}{k} - \ln (n) \geqslant \sum_ {k = 1} ^ {n} \frac {1}{k} - \ln (n + 1) \geqslant 0.
$$

D ' après le théorème 5.2 , la suite $( u _ { n } ) _ { n }$ étant décroissante et minorée, elle converge. Sa limite est un réel appelé constante $d ^ { \prime } E u l e r ^ { ( 1 7 ) }$ et est notée $\gamma .$ 

on obtient la caractérisation suivante d'une suite qui ne converge pas : ou bien elle n'est pas bornée, ou bien elle n'est pas monotone. 

PROPOSITION 5.17 

)< Toute suite réelle croissante e t non majorée tend vers + o . 

)< Toute suite réelle décroissante e t non minorée tend vers - o . 

Démonstration $\trianglerighteq { \colon } \sum \mathrm { S o i t } ~ ( u _ { n } ) _ { n }$ une suite réelle non majorée, c'est-à-dire < 1 > telle que 

$$
\forall M \in \mathbb {R} \quad \exists N \in \mathbb {N} \quad u _ {N} > M.
$$

Si on suppose que la suite $( u _ { n } ) _ { n }$ est croissante alors pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on a $u _ { n } \geqslant u _ { N }$ . <sub>On</sub> <sub>en</sub> <sub>conclut</sub> <sub>que</sub> 

$$
\forall M \in \mathbb {R} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant M)
$$

$\mathrm { c } ^ { \prime } \mathrm { e s t - \ " a - d i r e } ^ { ( 2 0 ) }$ que la suite $( u _ { n } ) _ { n }$ tend vers $+ \infty$ 

$\trianglerighteq$ La deuxième assertion se déduit de la première en appliquant le résultat qui vient d'être établi à la suite $( v _ { n } ) _ { n }$ de terme général $\upsilon _ { n } = - u _ { n }$ . <sub>Si</sub> <sub>la</sub> <sub>suite</sub> $( u _ { n } ) _ { n }$ est décroissante et non minorée alors la suite $( v _ { n } ) _ { n }$ est croissante et non majorée. 0 

Exemple Soit $r \in ] 1 , + \infty [ .$ Montrons que la suite de terme général $u _ { n } = r ^ { n }$ tend vers Il s'agit d'une suite dont les termes sont strictement positifs et qui est strictement croissante puisque pour tout $n \in \mathbb { N }$ • 

$$
\frac {u _ {n + 1}}{u _ {n}} = r > 1.
$$

Cette suite n'est pas bornée : pour tout réel strictement positif $\kappa ,$ le terme de rang $n = 1 + E \left( \ln ( \kappa ) / \ln ( r ) \right)$ est supérieur strictement à K puisque 

$$
u _ {n} > \kappa \quad \Longleftrightarrow \quad r ^ {n} > \kappa \quad \Longleftrightarrow \quad n \ln (r) > \ln (\kappa) \quad \Longleftrightarrow \quad n > \frac {\ln (\kappa)}{\ln (r)},
$$

les deux dernières équivalences résultant du fait que la fonction logarithme est strictement croissante et strictement positive sur $\begin{array} { r } { \displaystyle | 1 , + \infty [ . } \end{array}$ D'après la proposition 5 . 17, on en déduit que si $r \in ] 1 , + \infty [ $ , la suite de terme généra $u _ { n } = r ^ { n }$ tend vers $+ \infty$ 

## 5.3.2 Suites adjacentes

DÉFINITION 5.6 Deux suites réelles $(u_n)_n$ et $(v_n)_n$ sont dites adjacentes si les deux conditions suivantes sont satisfaites :  
1. l'une des deux suites est croissante et l'autre est décroissante;  
2. $\lim_{n\to +\infty}(u_n - v_n) = 0.$ 

Exemple La suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 0 } ^ { n } \frac { 1 } { k ^ { 2 } } } \end{array}$ est croissante puisque pour tout $n \in \mathbb { N }$ 

$$
u _ {n + 1} - u _ {n} = \frac {1}{(n + 1) ^ {2}} > 0.
$$

La suite $( v _ { n } ) _ { n }$ de terme général $\begin{array} { r } { { \upsilon _ { n } } = u _ { n } + \frac { 1 } { n } } \end{array}$ est décroissante puisque pour tout $n \in \mathbb { N }$ 4 

$$
v _ {n + 1} - v _ {n} = \frac {1}{(n + 1) ^ {2}} + \frac {1}{n + 1} - \frac {1}{n} = \frac {1}{n + 1} \left(\frac {1}{n + 1} - \frac {1}{n}\right) <   0.
$$

Par ailleurs , $\begin{array} { r } { \operatorname* { l i m } _ { n \to + \infty } ( \upsilon _ { n } - u _ { n } ) = \operatorname* { l i m } _ { n \to + \infty } 1 / n = 0 } \end{array}$ . Les suites $( u _ { n } ) _ { n } \operatorname { e t } { ( v _ { n } ) _ { n } }$ sont donc adjacentes. Illustrons graphiquement cet exemple avec MAPLE. 

```txt
> u:=n -> sum(1/k^2,k=1..n):
> v:=n -> u(n)+1/n:
> N:=20: plot([[[n,u(n)] $n=1..N], [[n,v(n)] $n=1..N]],style=point); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/3e3673223da78811a4446fd7963be3757241694329ff873acd884516052ba98c.jpg)



THÉORÈME 5 . 3 Si deux suites réelles $( u _ { n } ) _ { n } ~ e t ~ ( v _ { n } ) _ { n }$ sont adjacentes alor elles convergent et ont même limite.


Démonstration Soient $( u _ { n } ) _ { n } \operatorname { e t } { ( v _ { n } ) _ { n } }$ deux suites adjacentes telles ${ \mathrm { q u e } } ^ { ( 2 1 ) }$ la suite $( u _ { n } ) _ { n }$ est croissante et la suite $( v _ { n } ) _ { n }$ est décroissante. Considérons la suite de terme général $\boldsymbol { w } _ { n } = \boldsymbol { v } _ { n } - \boldsymbol { u } _ { n }$ · En utilisant le fait que les suites $( u _ { n } ) _ { n } \operatorname { e t } { ( v _ { n } ) _ { n } }$ sont monotones, on obtient pour tout $n \in \mathbb { N }$ 

$$
w _ {n + 1} - w _ {n} = \underbrace {(v _ {n + 1} - v _ {n})} _ {\leqslant 0} - \underbrace {(u _ {n + 1} - u _ {n})} _ {\geqslant 0} \leqslant 0.
$$

La suite $( w _ { n } ) _ { n }$ est donc décroissante. Par ailleurs , puisque les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont adjacentes on a $\begin{array} { r } { \operatorname* { l i m } _ { n  + \infty } ( u _ { n } - v _ { n } ) = 0 } \end{array}$ et la suite $( w _ { n } ) _ { n }$ converge vers O. Les termes de la suite $( w _ { n } ) _ { n }$ sont donc nécessairement positifs. On en déduit que pour tout $n \in \mathbb { N }$ on a $u _ { n } \leqslant v _ { n }$ · En utilisant par ailleurs la monotonie des suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ , on obtient 

$$
\forall n \in \mathbb {N} u _ {n} \leqslant u _ {n + 1} \leqslant v _ {n + 1} \leqslant v _ {n}.
$$

Puisque la suite $( u _ { n } ) _ { n }$ est croissante et majorée (par exemple par $v _ { 0 } )$ , d'après le théorème 5.2 elle converge vers un réel $\ell _ { 1 }$ . Puisque la suite $( \upsilon _ { n } ) _ { n }$ est décroissant et minorée (par exemple par $u _ { 0 } )$ , d'après le théorème 5.2 elle converge vers un réel $\ell _ { 2 }$ . Des égalités 

$$
0 = \lim _ {n \to + \infty} w _ {n} = \lim _ {n \to + \infty} (u _ {n} - v _ {n}) = \ell_ {1} - \ell_ {2},
$$

on conclut que $\ell _ { 1 } = \ell _ { 2 }$ , ce qui achève la démonstration. 

Remarque Soient $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ deux suites adjacentes. Elles convergent vers une même limite f. Si l'on suppose que la suite $( u _ { n } ) _ { n }$ est croissante et que la suite $( v _ { n } ) _ { n }$ est décroissante alors la démonstration du théorème 5.3 indique que l'on a l'encadrement suivant : 

$$
\forall n \in \mathbb {N} \quad u _ {n} \leqslant \ell \leqslant v _ {n}.
$$

Cela signifie qu'on peut obtenir une valeur approchée de la limite commune /1, des deux suites adjacentes en calculant $\widetilde { \ell } _ { n } = \dot { \frac { 1 } { 2 } } ( u _ { n } + \upsilon _ { n } )$ pour n assez grand. L'erreur commise est inférieure à $\frac { 1 } { 2 } \left| v _ { n } - u _ { n } \right|$ 

Exemple Nous avons établi page 189 que la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \bar { \sum _ { k = 1 } ^ { n } \frac { 1 } { k } } - \mathrm { l n } ( n ) } \end{array}$ est convergente et que sa limite est la constante d'Euler $\gamma .$ · Nous avons établi page 188 que la suite $( u _ { n } ) _ { n }$ est décroissante. Considérons la suite $( v _ { n } ) _ { n }$ de terme général $\begin{array} { r } { \upsilon _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k } { - } \mathrm { l n } ( n { + } 1 ) } \end{array}$ . Par une méthode analogue à celle utilisée page 188 pour montrer que $( u _ { n } ) _ { n }$ est décroissante, on montre que la suite $( v _ { n } ) _ { n }$ est croissante. Comme par ailleurs 

$$
\lim _ {n \to + \infty} (u _ {n} - v _ {n}) = \lim _ {n \to + \infty} \ln (1 + \frac {1}{n}) = 0,
$$

les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont adj acentes. Elles convergent toutes les deux vers la même limite $\gamma .$ · On dispose ainsi $\mathrm { d } '$ une méthode pour calculer une valeur approchée de la constante d'Euler/. On a 

$$
\gamma \approx \frac {1}{2} (u _ {n} + v _ {n}) = \sum_ {k = 1} ^ {n} \frac {1}{k} - \frac {1}{2} \ln (n (n + 1))
$$

pour une valeur de n choisie assez grande. Supposons que l'on veuille une valeur approchée de $\gamma$ avec une erreur inférieure à c. Compte tenu de la remarque précédente, il faut choisir n tel 

$$
\frac {1}{2} \left| v _ {n} - u _ {n} \right| = \frac {1}{2} \ln \left(1 + \frac {1}{n}\right) \leqslant \varepsilon \quad \text {soit} \quad n \geqslant \frac {1}{\mathrm{e} ^ {2 \varepsilon} - 1}.
$$

> eps i lon : = 10� (-3) : n : =ceil ( 1 / ( exp ( 2*eps ilon) - 1 ) ) ; 

$$
n := 5 0 0
$$

$$
\begin{array}{r l} > \text { evalf } (\text { sum } (1 / k, k = 1.. n) - (1 / 2) * \log (n * (n + 1))); \\ & 0. 5 7 7 2 1 6 3 3 0 \end{array}
$$

Une valeur approchée de la constante d'Euler est donc 0. 577. 

EXERCICE 6 Soient a, b deux réels tels que $0 < a < b$ . On considère les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ définies par 

$$
u _ {0} = a, \quad u _ {n + 1} = \sqrt {u _ {n} v _ {n}} \quad \mathrm{et} \quad v _ {0} = b, \quad v _ {n + 1} = \frac {u _ {n} + v _ {n}}{2}.
$$

1 - Montrer que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont à valeurs positives et que $u _ { n } \leqslant v _ { n }$ pour tout $n \in \mathbb { N } .$ 

2 - En déduire que la suite $( u _ { n } ) _ { n }$ est croissante et majorée et que la suite $( v _ { n } ) _ { n }$ est décroissante et minorée. 

3 - Montrer que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont adjacentes. 

La limite commune des deux suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ est appelée moyenne arithmético-géométrique des réels a et b. 

## 5.4 Suites extraites

DÉFINITION 5.7 (Suite extraite)
La suite numérique $(v_{n})_{n}$ est une suite extraite ou une sous-suite de la suite $(u_{n})_{n}$ s'il existe une application h de N dans N strictement croissante, appelée extractrice, telle que $\forall n \in N \quad v_{n} = u_{h(n)}.$ 

## Exemples

1 . L'application $h : n \in \mathbb { N } \mapsto 2 n$ est strictement croissante à valeurs dans N. La suite de terme général $\textstyle v _ { n } = u _ { 2 n } $ est appelée suite des termes pairs extraite de la suite $( u _ { n } ) _ { n }$ 

2 . L'application $h : n \in \mathbb { N } \mapsto 2 n + 1$ est strictement croissante à valeurs dans N. La suite de terme général $\upsilon _ { n } ~ = ~ u _ { 2 n + 1 }$ est appelée suite des termes impairs extraite de la sui te $( u _ { n } ) _ { n }$ 

3. L a suite d e terme général $\upsilon _ { n } = u _ { \left| n ^ { 2 } - 9 n \right| } \mathrm { ~ n } ^ { \prime }$ est pas une suite extraite de la suite $( u _ { n } ) _ { n }$ car l'application $n \mapsto | n ^ { 2 } - 9 n | \mathrm {  ~ n ~ } ^ { \prime } \mathrm { e s t }$ pas strictement croissante. 

4. L'application $h : n \in \mathbb { N } \mapsto n ^ { 3 }$ est strictement croissante à valeurs dans N. La suite de terme généra $\upsilon _ { n } = u _ { n ^ { 3 } }$ est une suite extraite de la suite $( u _ { n } ) _ { n }$ 

## Remarques

1 . On vérifie par récurrence que si h est une extractrice alors pour tout $n \in \mathbb { N }$ on a $h ( n ) \geqslant n$ 

2 . Toute sous-suite d'une sous-suite de la suite $( u _ { n } ) _ { n }$ est une sous-suite de la suite $( u _ { n } ) _ { r }$ puisque la composée de deux applications croissantes est une application croissante (et par conséquent la composée de deux extractrices est une extractrice) . 

PROPOSITION 5 . 18 Si la suite numérique $( u _ { n } ) _ { n }$ converge vers $\ell \in \mathbb { K }$ alors toute sous-suite de la suite $( u _ { n } ) _ { n }$ converge également vers R. 

Démonstration Supposons que la suite $( u _ { n } ) _ { n }$ converge vers $\ell \in \mathbb { K }$ ; d'après la définition 5 . 1 , pour tout réel e strictement positif fixé, 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon).
$$

Considérons une extractrice h et montrons que la suite $( u _ { h ( n ) } ) _ { n \in \mathbb { N } }$ converge vers R. Comme $h$ est une extractrice, h est croissante et $h ( N ) \geqslant N$ . Donc , si $n \geqslant N$ on a $h ( n ) \geqslant h ( N ) \geqslant N$ et par conséquent $| u _ { h ( n ) } - \ell | \leqslant \varepsilon$ . On a donc établi l'assertion suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {h (n)} - \ell | \leqslant \varepsilon),
$$

qui d'après la définition 5 . 1 indique que la suite $( u _ { h ( n ) } ) _ { n \in \mathbb { N } }$ converge vers R. 0 

## Remarques

1 . On montrerait de même que si une suite réelle tend vers +o (resp . -o) alors toute sous-suite de cette suite tend également vers +o (resp. -o) . 

2. En prenant la contraposée de l'assertion énoncée dans la proposition 5 . 1 8 , on obtient une condition sufisante pour qu'une suite n'admette pas d e limite dans lK : il sufit que deux suites extraites aient deux limites distinctes . Ainsi , <sub>la</sub> <sub>suite</sub> <sub>de</sub> <sub>terme</sub> <sub>général</sub> ( <sub>- 1</sub> ) diverge car la suite des termes pairs converge vers 1 et la suite des termes impairs converge vers - 1 . 

3. O n appelle valeur d'adhérence d'une suite numérique tout scalaire qui est limite d 'une sous-suite de cette suite. D ' après la proposition 5 . 1 8 , une suite numérique convergente $\mathbf { n } ^ { \prime } \mathbf { a }$ qu'une seule valeur d'adhérence. D 'après la remarque précédente, une suite qui a plusieurs valeurs d'adhérence diverge. On peut montrer qu'une suite converge si et seulement si elle n'admet qu'une seule valeu d'adhérence. 

## Exemples

1 . La suite de terme général $1 / n ^ { 3 }$ converge vers 0 car il s'agit d'une suite extraite de la suite de terme général $1 / n$ dont on a montré la convergence vers O. 

2. La suite de terme général $\sqrt { 2 n + 1 }$ tend vers +o car il s'agit d'une suite extraite de la suite de terme général $\sqrt { n }$ qui tend vers +o. 

3. Montrons que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = \sin ( n )$ diverge. Raisonnons par l'absurde et supposons que la suite $( u _ { n } ) _ { n }$ converge vers un réel R. Dans ce cas, les deux suites $( v _ { n } ) _ { n }$ et $( w _ { n } ) _ { n }$ dont le terme général est 

$$
v _ {n} = u _ {n - 1} = \sin (n - 1) \quad \text { et } \quad w _ {n} = u _ {n + 1} = \sin (n + 1)
$$

convergent elles aussi vers R. Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
\sin (n + 1) - \sin (n - 1) = 2 \sin (1) \cos (n)
$$

d'où 

$$
\sin (n) \left(\sin (n + 1) - \sin (n - 1)\right) = \sin (1) \sin (2 n).\tag{4}
$$

La suite de terme général sin(2n) est la suite extraite de la suite $( u _ { n } ) _ { n }$ correspondant aux termes d'indices pairs. Elle converge donc également vers R. En considérant la limite quand n tend vers +o de chaque membre de la relation (4) , on obtient $0 = \sin ( 1 ) \ell ,$ , puis comme sin $( 1 ) \neq 0$ on en déduit que $\ell = 0$ <sub>.</sub> On a donc établi que si la suite $( u _ { n } ) _ { n }$ converge alors sa limite ne peut être que $\ell = 0 .$ La limite de la suite $( x _ { n } ) _ { n }$ de terme généra $x _ { n } = \cos ( n )$ est dans ce cas égale à 1 ou - 1 compte tenu de la relation $\cos ^ { 2 } ( n ) = 1 - \sin ^ { 2 } ( n )$ Pour conclure, i l sufit d e considérer l a relation 

$$
\cos (n + 1) = \cos (n) \cos (1) - \sin (n) \sin (1)
$$

qui quand n tend vers +o impose, compte tenu d e l a limite des suites $( u _ { n } ) _ { n }$ et $( x _ { n } ) _ { n }$ , que $\cos ( 1 ) = 1$ . Cette égalité qui est bien entendu fausse constitue la contradiction recherchée. On en conclut que la suite $( u _ { n } ) _ { n }$ de terme généra $u _ { n } = \sin ( n )$ diverge. 

L'assertion énoncée à la proposition 5 . 1 8 admet une réciproque. On peut montrer que si toutes les sous-suites d 'une suite convergent vers une même limite alors la suite dont sont extraites les sous-suites converge elle-même vers cette limite. Bien entendu cette propriété n 'est pas utilisable en pratique pour montrer qu'une suite converge (il est impossible d'étudier toutes les sous-suites d'une suite donnée, il en existe une infinité) . Toutefois, il est possible en étudiant certaines sous-suites bien choisies de pouvoir conclure à la convergence de la suite comme le montre la proposition 5 . 19 . 

P ROPOSITION 5 . 1 9 Une condition nécessaire et sufisante pour que l a suite numérique $( u _ { n } ) _ { n }$ converge est que la sous-suite des termes d 'indice pair et la sous-suite des termes d 'indice impair admettent la même limite. Dans ce cas, cette limite commune est la limite de la suite $( u _ { n } ) _ { n }$ 

Démonstration � D 'après la proposition 5 . 1 8 , si la suite $( u _ { n } ) _ { n }$ converge vers R alors la sous-suite des termes d'indice pair et la sous-suite des termes d'indice impair convergent toutes les deux vers R. 

� Réciproquement, supposons que la sous-suite des termes d'indice pair et la sous-suite des termes d'indice impair convergent vers une même limite R. D 'après la définition 5 . 1 , pour tout réel t: strictement positif, 

$$
\begin{array}{r l} & \exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \Longrightarrow | u _ {2 n} - \ell | \leqslant \varepsilon), \\ \text {et} & \exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \Longrightarrow | u _ {2 n + 1} - \ell | \leqslant \varepsilon). \end{array}\tag{5}
$$

Soient $N = \operatorname* { m a x } ( 2 N _ { 1 } , 2 N _ { 2 } + 1 )$ et $p \in \mathbb N$ tel que $p \geqslant N$ 

1 . Si p est pair, il existe un entier k tel que $p = 2 k$ et $k \geqslant N _ { 1 }$ 

2 . Si p est impair , il existe un entier k tel que $p = 2 k + 1 \mathrm { e t } k \geqslant N _ { 2 }$ 

D 'après (5) , dans les deux cas on a $| u _ { p } - \ell | \leqslant \varepsilon$ . Ainsi , pour tout réel e strictement positif, il existe un entier N tel que $\left. u _ { p } - \ell \right. \leqslant \varepsilon$ pour tout entier p supérieur à N. D 'après la définition 5 . 1 , cela signifie que la suite $( u _ { n } ) _ { n }$ converge vers e. 0 

EXERCICE 7 Soit $( u _ { n } ) _ { n }$ une suite numérique dont les sous-suites $( u _ { 2 n } ) _ { n }$ $( u _ { 2 n + 1 } ) _ { n }$ et $\left( u _ { n ^ { 2 } } \right) _ { n }$ convergent. Montrer que la suite $( u _ { n } ) _ { n }$ converge. 

WEIERSTRASS, Karl ( 1 8 1 5 , Osterfeld - 1897, Berlin) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/fda9a2e632446a361b7ff9e3b482b3f0e4d85afa81a0c48eba04fd2976ab20ff.jpg)


Weierstrass enseigna les mathématiques à l'université de Berlin. On le considère généralement comme un des plus grands mathématiciens du XIXe siècle. Il introduit en mathématiques une rigueur jusqu'ici ignorée, mettant fin à des conclusions hardies de convergence, de continuité ou de dérivabilité comme le firent imprudemment par exemple Fourier et Cauchy. On lui doit la première définition précise de la notion de limite d'une suite et d'une fonction ainsi que la définition formelle de la continuité d'une fonction. 

De toute suite numérique bornée on peut extraire une sous-suite convergente dans !K. 

Démonstration Ce théorème est admis. Une méthode pour le démontrer consiste à construire par récurrence, pour une suite $( u _ { n } ) _ { n }$ donnée, deux suites adjacentes $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ et une extractrice h telles que pour tout $n \in \mathbb N ,$ $u _ { h ( n ) } \in [ a _ { n } , b _ { n } ]$ · On aura alors 

$$
\left\{ \begin{array}{l l} a _ {n} \leqslant b _ {n} & \forall n \in \mathbb {N}, \\ [ a _ {n}, b _ {n} ] \subset [ a _ {n + 1}, b _ {n + 1} ] & \forall n \in \mathbb {N}, \\ \lim _ {n \to + \infty} a _ {n} - b _ {n} = 0. \end{array} \right.
$$

Les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ étant adj acentes, elles convergent vers une même limite e qui vérifie (cette propriété est appelée « propriété des segments emboî- tés » ) 

$$
\{\ell \} = \bigcap_ {n = 0} ^ {\infty} [ a _ {n}, b _ {n} ].
$$

Ainsi pour tout $n \in \mathbb { N }$ on aura $| u _ { h ( n ) } - \ell | \leqslant b _ { n } - a _ { n }$ et on pourra conclure que 

$$
\lim _ {n \to + \infty} (u _ {h (n)} - \ell) = 0,
$$

autrement dit qu'il existe une suite extraite de la suite $( u _ { n } ) _ { n }$ qui converge (vers f) . 0 

Exemple La suite $( \sin ( n ) ) _ { n \in \mathbb { N } }$ est bornée (par exemple 1 est un majorant et - 1 est un minorant) et on a montré page 196 qu'elle diverge. D 'après le théorème de Bolzano-Weierstrass on sait $\mathtt { q u } ^ { \prime } \mathtt { o n }$ peut toutefois extraire de cette suite une sous-suite qui converge. Le théorème de Bolzano-Weierstrass ne nous indique malheureusement pas comment obtenir une telle sous-suite. 

## 5.5 Suites de Cauchy

CAUCHY, Augustin-Louis ( 1 789, Paris - 1857, Sceaux) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/2196e2761b3f2027becc2bbee5aa68bfa58ba920448eee23bf8816c3164a2aed.jpg)


Augustin-Louis Cauchy commence sa carrière comme ingénieur militaire. En 1816, il obtient un poste de professeur à la Faculté des Sciences de Paris et à !'École Polytechnique et entre à !' Académie des Sciences. L'œuvre de Cauchy est considérable, surtout en analyse où il a su donner le cadre rigoureux nécessaire à son développement. Il introduit une notion précise de continuité et élabore une définition rigoureuse de l'intégrale. Son travail concerne tous les domaines des mathématiques, en particulier les équations diférentielles, la théorie des groupes et l'algèbre linéaire. 

## DÉFINITION 5.8 (Suite de Cauchy)

La suite numérique $( u _ { n } ) _ { n }$ est appelée suite de Cauchy dans OC si elle vérifie la condition : 

$$
\begin{array}{r l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \\ & ((n \geqslant N e t m \geqslant N) \Longrightarrow | u _ {n} - u _ {m} | \leqslant \varepsilon). \end{array}
$$

En d'autres termes , une suite $( u _ { n } ) _ { n }$ est une suite de Cauchy si en se fixant un « seuil $\rangle \ \varepsilon$ on peut trouver un rang N tel que la distance entre deux termes quelconques de la suite choisis au delà du rang N reste toujours plus petite que la valeur seuil fixée. Intuitivement, on a l 'impression qu 'une telle suite doit converger. $\mathrm { C } '$ est ce que nous établirons précisément au théorème 5 . 5 . 

Exemple Montrons que la suite $( u _ { n } ) _ { n }$ d e terme général $u _ { n } = 1 / n ^ { 2 }$ est une suite de Cauchy. Pour $( m , n ) \in \mathbb { N } ^ { 2 }$ avec $n \geqslant m ,$ on a 

$$
\left| u _ {n} - u _ {m} \right| = \left| \frac {1}{n ^ {2}} - \frac {1}{m ^ {2}} \right| = \left| \frac {n ^ {2} - m ^ {2}}{n ^ {2} m ^ {2}} \right| = \frac {(n + m) (n - m)}{n ^ {2} m ^ {2}}.
$$

Comme $0 \leqslant n - m \leqslant n$ et $0 \leqslant n + m \leqslant 2 n ,$ , on a $\left| u _ { n } - u _ { m } \right| \leqslant 2 / m ^ { 2 } .$ 

Soit t: un réel strictement positif et $N = E \big ( \sqrt { 2 / \varepsilon } \big ) + 1$ . Quels que soient le entiers m et n vérifiant $n \geqslant m \geqslant N$ on a $2 / m ^ { 2 } \leqslant \varepsilon$ et par conséquent 

$$
\left| u _ {n} - u _ {m} \right| \leqslant \varepsilon .
$$

D 'après la définition 5.8, la suite de terme général $1 / n ^ { 2 }$ est une suite de Cauchy 

THÉORÈME 5 . 5 Une condition nécessaire et sufisante pour qu 'une suite numérique soit une suite de Cauchy est qu 'elle converge. 

Démonstration � Supposons que la suite $( u _ { n } ) _ { n }$ converge vers $\ell \in \mathbb { K }$ [(et montrons qu'il s'agit d'une suite de Cauchy. Remarquons tout d'abord que pour < 23 l $( m , n ) \in \mathbb { N } ^ { 2 }$ , on obtient en utilisant la première inégalité triangulaire 

$$
\left| u _ {n} - u _ {m} \right| = \left| u _ {n} - \ell + \ell - u _ {m} \right| \leqslant \left| u _ {n} - \ell \right| + \left| u _ {m} - \ell \right|.\tag{6}
$$

Soit $\varepsilon$ un réel strictement positif. Puisque la suite $( u _ { n } ) _ { n }$ converge vers $\ell \in \mathbb { K }$ e < 24 l d'après la définition 5 . 1 on a 

$$
\exists N \in \mathbb {N} \quad \forall k \in \mathbb {N} \quad (k \geqslant N \implies | u _ {k} - \ell | \leqslant \frac {1}{2} \varepsilon).\tag{7}
$$

D'après la relation (7) , pour tous entiers m, n vérifiant $m > N$ et $n > N$ , on a 

$$
\left| u _ {n} - \ell \right| \leqslant \frac {1}{2} \varepsilon \quad \text {et} \quad \left| u _ {m} - \ell \right| \leqslant \frac {1}{2} \varepsilon .
$$

On déduit de la relation (6) que 

$$
\left| u _ {n} - u _ {m} \right| \leqslant \frac {1}{2} \varepsilon + \frac {1}{2} \varepsilon = \varepsilon .
$$

Ainsi, 

$$
\begin{array}{r l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \\ & ((n \geqslant N \text {et} m \geqslant N) \Longrightarrow | u _ {n} - u _ {m} | \leqslant \varepsilon). \end{array}
$$

La suite $( u _ { n } ) _ { n }$ est donc une suite de Cauchy. 

[:'." La démonstration de la réciproque fait l'objet de l'exercice 8. 

Exemple Montrons que la suite $( u _ { n } ) _ { n }$ de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k } } \end{array}$ diverge en montrant que cette suite $\boldsymbol { \mathrm { n ^ { \prime } } }$ est pas une suite de Cauchy. Il s'agit pour cela d'établir l 'assertion <sup><25l</sup> : 

$$
\begin{array}{r l} \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} & \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad \exists m \in \mathbb {N} \\ & ((n \geqslant N \text {et} m \geqslant N) \text {et} | u _ {n} - u _ {m} | > \varepsilon). \end{array}\tag{8}
$$

Étant donné $N \in \mathbb { N } ,$ , considérons les entiers $n = 2 ^ { N }$ et $m = 2 ^ { N + 1 }$ ; on a 

$$
u _ {m} - u _ {n} = \sum_ {k = 2 ^ {N} + 1} ^ {2 ^ {N + 1}} \frac {1}{k} > \left(2 ^ {N + 1} - 2 ^ {N}\right) \frac {1}{2 ^ {N + 1}} = \frac {1}{2}
$$

car dans la somme, il y a $2 ^ { N + 1 } - 2 ^ { N }$ termes positifs tous supérieurs à $1 / 2 ^ { N + 1 }$ On a donc montré l'assertion (8) avec $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } } \end{array}$ - La suite $( u _ { n } ) _ { n }$ n'est donc pas une ailleurs aisé de vérifier que la suite $( u _ { n } ) _ { n }$ est strictement croissante ; comme elle ne converge pas , la suite $( u _ { n } ) _ { n }$ tend donc vers +o, voir le théorème 5.2 et la proposition 5 .17. 

## Remarques

l . L'intérêt du théorème 5.5 est qu'il fournit un moyen de montrer qu'une suite converge sans qu'il soit besoin, comme lorsqu 'on utilise la définition 5.1, de connaître la valeur de la limite de la suite. 

2. On prendra garde que la condition li $\mathrm { m } _ { n  + \infty } \vert u _ { n + 1 } - u _ { n } \vert = 0$ n 'est pas sufisante pour conclure que la suite $( u _ { n } ) _ { n }$ est une suite de Cauchy. On pourra s'en convaincre en considérant la suite de terme général $\begin{array} { r } { u _ { n } = \sum _ { k = 1 } ^ { n } \frac { 1 } { k } } \end{array}$ pour laquelle 

$$
u _ {n + 1} - u _ {n} = \frac {1}{n + 1}
$$

tend vers 0 quand n tend vers +o sans que cette suite soit une suite de Cauchy, voir l'exemple précédent. 

EXERCICE 8 Le but de cet exercice est de montrer que toute suite numérique de Cauchy converge. 

1- Montrer en utilisant la définition 5 . 8 que toute suite de Cauchy est bornée (on pourra s'inspirer de la démonstration de la proposition 5.6, page 179). 

2 - Montrer qu'une suite de Cauchy qui possède une suite extraite convergente est une suite convergente. 

3 - En utilisant le théorème de Bolzano-Weierstrass, en déduire que toute suite numérique de Cauchy converge. 

Remarque Toute suite de Cauchy dans lR (resp. dans C) converge vers un unique réel (resp. complexe) . On dit que lR (resp. C) est un espace mé- au chap . 7 du Cours de deuxième année. Cette propriété n'est pas vérifiée par Q : une suite de nombres rationnels peut être une suite de Cauchy et ne pas converger dans $\mathbb { Q } \ ( \mathrm { i . e }$ . ne pas avoir pour limite un nombre rationnel) Bien entendu puisque $\mathbb { Q } \subset \mathbb { R }$ , cela implique que l a suite converge alors vers un nombre irrationnel dans lR. Un tel exemple de suite est fourni par la suite de terme général $x _ { n }$ où $x _ { n }$ désigne l'approximation décimale de $\sqrt { 2 }$ avec n chifres significatifs 

$$
x _ {0} = 1, \quad x _ {1} = 1. 4, \quad x _ {2} = 1. 4 1, \quad x _ {3} = 1. 4 1 4,
$$

La suite est une suite de Cauchy car pour tous entiers $m _ { i }$ , n vérifia.nt $n > m$ on $\mathrm { ~ a ~ } | x _ { n } - x _ { m } | \leqslant 1 0 ^ { - m }$ . Bien entendu la suite converge vers $\sqrt { 2 }$ qui n 'est pas un rationnel. 

## 5.6 Suites usuelles

## 5.6.1 Suites arithmétiques et suites géométriques

DÉFINITION 5.9 (Suite arithmétique)
On appelle suite arithmétique de raison $r \in K$ toute suite numérique $(u_{n})_{n}$ vérifiant $\forall n \in N \quad u_{n+1} = u_{n} + r.$ 

PROPOSITION 5.20 Soit $( u _ { n } ) _ { n }$ une suite arithmétique de raison $r \in \mathbb { K }$ Pour tout $n \in \mathbb { N }$ , on a 

$$
u _ {n} = u _ {0} + r n
$$

et la somme des n premiers termes de la suite arithmétique $( u _ { n } ) _ { n }$ est 

$$
S _ {n} = \sum_ {k = 0} ^ {n - 1} u _ {k} = \frac {n}{2} (u _ {0} + u _ {n - 1}).
$$

Démonstration � La première propriété se vérifie aisément en utilisant un raisonnement par récurrence. 

Ç: Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
\begin{array}{l} S _ {n} = \sum_ {k = 0} ^ {n - 1} u _ {k} = \sum_ {k = 0} ^ {n - 1} (u _ {0} + r k) = n u _ {0} + r \sum_ {k = 0} ^ {n - 1} k = n u _ {0} + r \frac {n (n - 1)}{2} \\ \qquad = \frac {n}{2} (2 u _ {0} + r (n - 1)) = \frac {n}{2} (2 u _ {0} + (u _ {n - 1} - u _ {0})) = \frac {n}{2} (u _ {0} + u _ {n - 1}). \end{array}
$$

La seconde propriété est établie. 

Exemple La suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = 2 n$ est une suite arithmétique de raison $r = 2$ car 

$$
u _ {n + 1} = 2 (n + 1) = 2 n + 2 = u _ {n} + r.
$$

D'après la proposition 5.20, pour tout $n \in \mathbb { N }$ on a $\begin{array} { r } { \sum _ { k = 0 } ^ { n - 1 } 2 k = n ( n - 1 ) } \end{array}$ , autrement dit, la somme des n premiers nombres pairs vaut $n ( n + 1 )$ 

Remarque Une suite arithmétique d e raison 0 est une suite constante. S $\mathbb { K } = \mathbb { R }$ , une suite arithmétique de raison $\boldsymbol { r }$ est strictement croissante (et tend vers +o) si $r > 0$ ; elle est strictement décroissante (et tend vers $- \infty )$ si $r < 0$ 

DÉFINITION 5.10 (Suite géométrique)
On appelle suite géométrique de raison $r \in K$ toute suite numérique $(u_{n})_{n}$ non nulle vérifiant $\forall n \in N \quad u_{n+1} = r u_{n}.$ 

PROPOSITION 5 . 2 1 Soit $( u _ { n } ) _ { n }$ une suite géométrique de raison r . Pour tout $n \in \mathbb N$ , on a 

$$
u _ {n} = u _ {0} r ^ {n}.
$$

Si r -:/ 1 , la somme des n premiers termes de la suite géométrique $( u _ { n } ) _ { n }$ est 

$$
S _ {n} = \sum_ {k = 0} ^ {n - 1} u _ {k} = u _ {0} \frac {1 - r ^ {n}}{1 - r}.
$$

Démonstration � La première assertion se vérifie facilement en utilisant un raisonnement par récurrence. 

� Pour tout $n \in \mathbb { N } ^ { * }$ , on a $\begin{array} { r } { S _ { n } = \sum _ { k = 0 } ^ { n - 1 } u _ { k } = u _ { 0 } ~ \sum _ { k = 0 } ^ { n - 1 } r ^ { k } } \end{array}$ . En multipliant cette relation par $1 - r ,$ on obtient 

$$
(1 - r) S _ {n} = u _ {0} (1 - r) \sum_ {k = 0} ^ {n - 1} r ^ {k} = u _ {0} \left(\sum_ {k = 0} ^ {n - 1} r ^ {k} - \sum_ {k = 0} ^ {n - 1} r ^ {k + 1}\right) = u _ {0} (1 - r ^ {n}),
$$

les termes des deux sommes s'annulant deux à deux. On en déduit la relation cherchée. 0 

P ROPOSITION 5 . 2 2 Une suite géométrique de raison r converge si et seule ment si $| r | < 1$ ou $r = 1$ 

Démonstration � Commençons par établir le résultat suivant : 

une suite géométrique qui converge admet nécessairement pour limite 0, sauf si elle est de raison 1 auquel cas il s 'agit d 'une suite constante 

Supposons que la suite géométrique $( u _ { n } ) _ { n }$ de raison r converge vers le scalaire e. Il est évident que la suite $( v _ { n } ) _ { n }$ de terme généra $\ v _ { n } = u _ { n - 1 }$ converge auss vers e. Par ailleurs pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
u _ {n} = u _ {0} r ^ {n} = u _ {0} r r ^ {n - 1} = r u _ {n - 1} = r v _ {n}.
$$

La suite de terme général $\scriptstyle { r v _ { n } }$ converge vers $r \ell$ alors que la suite $( u _ { n } ) _ { n }$ converge vers e. Puisque ces 2 suites sont égales , par unicité de la limite, on en déduit que nécessairement 

$$
\ell = r \ell .
$$

Cela implique ou bien $\ell = 0$ ou bien $r = 1$ 

$\trianglerighteq$ Considérons une suite géométrique d e raison r ; pour tout $n \in \mathbb { N } ,$ , on a 

$$
u _ {n} = u _ {0} r ^ {n} \quad \text { avec } \quad u _ {0} \neq 0.
$$

Pour étudier la nature de la suite $( u _ { n } ) _ { n }$ , procédons par disjonction des cas selon les valeurs de la raison. Trois cas sont envisageables : ou bien $| r | < 1$ , ou bien $| r | > 1$ ou bien $| r | = 1$ 

- Remarquons que si $| r | > 1$ alors l a suite de terme général $| r | ^ { n }$ tend vers +o car il s'agit d'une suite strictement croissante et non majorée, voir la proposition 5. 17. On en déduit que la suite $( | u _ { n } | ) _ { n \in \mathbb { N } }$ , dont le terme général est $\vert u _ { n } \vert = \vert u _ { 0 } \vert \ \vert r \vert ^ { n }$ , diverge. Nous avons vu<sup><28l</sup> que si la suite $( u _ { n } ) _ { n }$ convergeait alors nécessairement la suite $( | u _ { n } | ) _ { n \in \mathbb { N } }$ convergeait aussi. On en déduit , par contraposition , que si $| r | > 1$ alors la suite $( u _ { n } ) _ { n }$ diverge. 

- Montrons que si $| r | < 1$ alors la suite $( u _ { n } ) _ { n }$ converge vers O. Soit € un réel strictement positif fixé ; on a 

$$
\left| u _ {n} - 0 \right| = \left| r ^ {n} \right| = \left| r \right| ^ {n},
$$

de sorte que $\left| u _ { n } - 0 \right|$ est plus petit que E dès que $\eta \geqslant N = 1 + E \left( \ln \varepsilon / \ln | r | \right)$ - Lorsque $| r | = 1$ deux cas sont envisageables : 

· ou bien $r = 1$ et la suite $( u _ { n } ) _ { n }$ est une suite constante qui converge ; 

· ou bien $r \neq 1$ et dans ce cas si la suite converge c'est nécessairement vers 0 d'après la première partie de la démonstration. Ce n 'est pas possible car la suite $( | u _ { n } | ) _ { n \in \mathbb { N } }$ convergerait également vers 0 alors que pour tout $n \in \mathbb { N } ,$ , on a $\vert u _ { n } \vert = \vert u _ { 0 } \vert \vert r \vert ^ { n } = \vert u _ { 0 } \vert \ne 0$ 

On peut donc conclure que la suite géométrique de raison r converge vers 0 si et seulement si $| r | < 1$ et est une suite constante si et seulement si $r = 1$ . Elle diverge dans les autres cas . D 

## 5.6.2 Suites récurrentes

Soient E un sous-ensemble de JR; et f une application de E dans E. On peut définir une sui te $( u _ { n } ) _ { n }$ par 

1 . la donnée de son terme initial $u _ { 0 } = a$ où a est un élément de E ; 

2 . la donnée d'une relation de récurrence : $\forall n \in \mathbb { N } \quad u _ { n + 1 } = f ( u _ { n } )$ 

O n dit alors que l a suite $( u _ { n } ) _ { n }$ est définie par récurrence. 

On remarquera que pour assurer l'existence de la suite $( u _ { n } ) _ { n }$ , il faut que $f ( E ) \subset E$ et que $a \in E .$ 

Les propriétés générales d'une suite définie par récurrence sont étroitemen liées aux propriétés de la fonction $f$ et seront étudiées au chapitre 1 3 . Elles font intervenir de manière essentielle la notion de continuité. 

EXERCICE 9 Soit $( u _ { n } ) _ { n }$ la suite définie par $u _ { 0 } = 1$ et la relation de récurrence $\begin{array} { r } { u _ { n + 1 } = \frac { 1 } { 2 } \left( u _ { n } + 3 \right) } \end{array}$ 

1 <sub>-</sub> Soit $( v _ { n } ) _ { n }$ l a suite d e terme général $\upsilon _ { n } = u _ { n + 1 } - u _ { n }$ · Montrer que la suite $( v _ { n } ) _ { n }$ est une suite géométrique. 

2 Soit $( S _ { n } ) _ { n }$ la suite de terme général $\textstyle S _ { n } = \sum _ { k = 0 } ^ { n } v _ { k }$ · Déterminer la limite de la suite $( S _ { n } ) _ { n }$ · En déduire que la suite $( u _ { n } ) _ { n }$ est convergente et déterminer sa limite. 

## 5.7 Exercices de synthèse

## EXERCICE 10

Étant donnée une suite numérique $( u _ { n } ) _ { n }$ , o n considère l a suite $( v _ { n } ) _ { n }$ d e terme général 

$$
v _ {n} = \frac {u _ {1} + u _ {2} + \ldots + u _ {n}}{n}
$$

$$
C e s \dot {a} r o ^ {(2 9)}
$$

$$
(u _ {n}) _ {n}
$$

1 - On suppose que la suite $( u _ { n } ) _ { n }$ converge vers le scalaire f. 

a} Montrer que pour tout $n \in \mathbb { N }$ on $\begin{array} { r } { a \ \left| v _ { n } - \ell \right| \leqslant \frac { 1 } { n } \ \sum _ { k = 1 } ^ { n } \left| u _ { k } - \ell \right| } \end{array}$ 

b} En déduire que pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe $N \in \mathbb { N }$ tel que pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on $\begin{array} { r } { a \ | v _ { n } - \ell | \leqslant \frac { 1 } { n } } \end{array}$ N $\begin{array} { r } { M _ { N } + \frac { 1 } { 2 } \varepsilon } \end{array}$ où $M _ { N } = \operatorname* { m a x } _ { k = 1 , \ldots , N - 1 } | u _ { k } - \ell |$ 

c} En déduire que la suite $( v _ { n } ) _ { n }$ converge vers f. 

On a donc établi que si une suite $( u _ { n } ) _ { n }$ converge vers f alors 

$$
\lim _ {n \to + \infty} \frac {u _ {1} + u _ {2} + \ldots + u _ {n}}{n} = \ell .
$$

Lorsque $\begin{array} { r } { { v _ { n } } = \frac { 1 } { n } ( u _ { 1 } + u _ { 2 } + . . . + u _ { n } ) } \end{array}$ a une limite quand n tend vers +o, on dit que la suite $( u _ { n } ) _ { n }$ converge au sens de Cesàro. 

2 - Montrer qu 'une suite numérique $( u _ { n } ) _ { n }$ peut converger au sens de Cesàro sans converger au sens usuel de la définition 5. 1. 

3 - Démontrer que si une suite réelle $( u _ { n } ) _ { n }$ est monotone et bornée alor 

$$
\lim _ {n \to + \infty} v _ {n} = \ell \quad \Longleftrightarrow \lim _ {n \to + \infty} u _ {n} = \ell ,
$$

autrement dit que toute suite réelle monotone et bornée qui converge au sens de $\mathit { C e s d r o } ,$ converge au sens usuel et réciproquement. 

EXERCICE 1 1 Le bu t de cet exercice est d 'établir l a formule de Stirling 

$$
n! \approx \sqrt {2 \pi} n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}
$$

permettant d 'obtenir une expression approchée de factoriel n lorsque n est très grand. 

$\textit { 1 - a } )$ Soit $\phi$ la fonction définie par 

$$
\phi (x) = \frac {1}{2} \ln \left(\frac {1 + x}{1 - x}\right) - x.
$$

Montrer que $\phi$ est positive sur l 'intervalle [O, 1 [ . 

b} Soit 'ljJ la fonction définie par $\psi ( x ) = \phi ( x ) - { \frac { x ^ { 3 } } { 3 ( 1 - x ^ { 2 } ) } }$ . Montrer que 'ljJ est négative sur l 'intervalle [ü, l [ . En déduire que pour tou $x \in [ 0 , 1 [$ 

$$
0 \leqslant \frac {1}{2} \ln \left(\frac {1 + x}{1 - x}\right) - x \leqslant \frac {x ^ {3}}{3 (1 - x ^ {2})}.
$$

c} En considérant la suite $( x _ { n } ) _ { n }$ de terme général $x _ { n } = 1 / ( 2 n + 1 )$ , déduire de ce qui précède que pour tout $n \in \mathbb { N } ^ { * }$ 

$$
0 \leqslant \frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1 \leqslant \frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right).
$$

$\mathcal { Q } \mathrm { ~ - ~ } \alpha \mathcal { I }$ On considère les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ définies par 

$$
a _ {n} = \frac {n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}}{n !} \quad e t \quad b _ {n} = a _ {n} \mathrm{e} ^ {\frac {1}{1 2 n}}.
$$

Montrer que les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ sont adjacentes. On désigne par R leur limite commune. Justifier que $\ell > 0$ 

b} Justifier que pour les grandes valeurs de n, ${ \frac { 1 } { \ell } } n ^ { n + { \frac { 1 } { 2 } } } \mathbf { e } ^ { - n }$ peut €tre considéré comme une expression approchée de n! . 

On s'intéresse maintenant au calcul de f. On donne la formule suivante, connue 0 sous le nom de formule de Wallis 

$$
\lim _ {n \to + \infty} \frac {\left(\prod_ {k = 1} ^ {n} 2 k\right) ^ {2}}{n \left(\prod_ {k = 1} ^ {n} 2 k - 1\right) ^ {2}} = \lim _ {n \to + \infty} \frac {1}{n} \frac {2 ^ {2} \cdot 4 ^ {2} \cdots (2 n) ^ {2}}{1 ^ {2} \cdot 3 ^ {2} \cdots (2 n - 1) ^ {2}} = \pi .
$$

3 - Montrer en utilisant la formule de Wallis que 

$$
\lim _ {n \to + \infty} \frac {(n !) ^ {2} 2 ^ {2 n}}{(2 n) ! \sqrt {n}} = \sqrt {\pi}.
$$

En déduire que $\ell = 1 / \sqrt { 2 \pi }$ . (On pourra considérer la sous-suite des termes d 'indices pairs extraite de la suite $\left( a _ { n } \right) _ { n } . \mathrm { ~ } \mathrm { ~ }$ 

## 5.8 Solution des exercices

## Solution de l'exercice 1

1 - Supposons que le réel a est un point adhérent à A, autrement dit que 

$$
\forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in A \quad x \in ] a - \eta , a + \eta [.\tag{9}
$$

On veut montrer qu'il existe une suite $( x _ { n } ) _ { n }$ d'éléments de A qui converge vers $a , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } } { \mathrm { a - d i r e } }$ montrer qu'il existe une suite $( x _ { n } ) _ { n }$ telle que 

1 . $\forall n \in \mathbb { N } \quad x _ { n } \in A$ ; 

$$
2. \quad \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | x _ {n} - a | \leqslant \varepsilon).
$$

D 'après l'assertion (9) considérée avec des réels 7J d e l a forme $1 / n , n \in \mathbb { N } ^ { * }$ on établit que pour tout $n \in \mathbb { N } ^ { * }$ il existe un élément $x _ { n }$ dans A vérifiant $| x _ { n } - a | < 1 / n$ . La suite $( x _ { n } ) _ { n }$ ainsi obtenue est une suite d'éléments de A dont il reste à établir qu 'elle converge vers a. Soit é un réel strictement positif quelconque. Puisque $| x _ { n } - a | < 1 / n$ , on a $\left| x _ { n } - a \right| \leqslant \varepsilon$ pour tout entier n tel que $1 / n \leqslant \varepsilon ,$ , autrement dit pour tout entier n supérieur à $N = E ( 1 / \varepsilon ) + 1$ . On a donc montré la condition 2 . 

2 - Réciproquement, supposons qu'il existe une suite $( x _ { n } ) _ { n }$ d'éléments d e A qui converge vers a c'est-à-dire, supposons qu 'il existe suite $( x _ { n } ) _ { n }$ telle que 

1 . $\forall n \in \mathbb { N } \quad x _ { n } \in A ;$ ; 

$$
2. \quad \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | x _ {n} - a | \leqslant \varepsilon);
$$

et montrons que le réel a est un point adhérent à A, autrement dit que 

$$
\forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in A \quad x \in ] a - \eta , a + \eta [.
$$

Soit 7 un réel strictement positif quelconque. D ' après la relation 2 utilisée avec $\varepsilon = \eta / 2 ,$ , il existe un entier N tel que $| x _ { N } - a | \leqslant \eta / 2$ et d'après la relation 1 , $x _ { N } \in A .$ . On a donc établit l 'existence d'un réel $x _ { N } \in A$ tel que $x _ { N } \in ] a - \eta , a + \eta [$ puisque $[ a - \eta / 2 , a + \eta / 2 ] \subsetneqq a - \eta , a + \eta [ .$ 

## Solution de l'exercice 2

Considérons une suite $( u _ { n } ) _ { n }$ qui converge vers un réel e strictement positif D 'après la définition 5 . 1 p. 1 72 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon),
$$

autrement dit , pour tout réel e strictement positif, il existe un entier N tel que pour tout entier n supérieur à N on ait 

$$
\ell - \varepsilon \leqslant u _ {n} \leqslant \ell + \varepsilon .\tag{10}
$$

Prenons $\varepsilon = \ell / 2$ . Puisque $\ell > 0$ , on a $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ . D 'après la relation ( 1 0) , il existe $N \in \mathbb { N }$ tel que pour tout entier n supérieur à N on ait 

$$
\frac {\ell}{2} \leqslant u _ {n} \leqslant \frac {3 \ell}{2}.
$$

On en déduit que la suite $( u _ { n } ) _ { n }$ est à valeurs strictement positives au moins à partir du rang N (il n'est pas exclu que pour des entiers inférieurs à N, des valeurs $u _ { n }$ soient également strictement positives) . 

## Solution de l'exercice 3

1 - Montrons que la suite $( u _ { n } ) _ { n }$ de terme général est $1 / { \sqrt { n } }$ converge vers O. Soit e un réel strictement positif et $N = E ( 1 / \varepsilon ^ { 2 } ) + 1$ . Puisque $E ( 1 / \varepsilon ^ { 2 } ) + 1 > 1 / \varepsilon ^ { 2 }$ pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ , on a 

$$
\left| u _ {n} - 0 \right| = \frac {1}{\sqrt {n}} \leqslant \frac {1}{\sqrt {N}} = \frac {1}{\sqrt {E (1 / \varepsilon^ {2}) + 1}} \leqslant \frac {1}{\sqrt {1 / \varepsilon^ {2}}} = \varepsilon .
$$

D'après la définition 5 . 1 p . 172, on peut conclure que la suite $( u _ { n } ) _ { n }$ converge vers O. 

2 <sub>-</sub> Pour tout $n \in \mathbb { N }$ , on a 

$$
u _ {n} = \left\{ \begin{array}{l l} \mathrm{i} & \text {s'il existe k\in N tel que n = 4k + 1} \\ - 1 & \text {s'il existe k\in N tel que n = 4k + 2} \\ - \mathrm{i} & \text {s'il existe k\in N tel que n = 4k + 3} \\ 1 & \text {s'il existe k\in N tel que n = 4k + 4} \end{array} \right..
$$

L'ensemble $U = \{ u _ { n } \mid n \in \mathbb { N } \}$ a donc 4 points d'adhérence 1 , $\mathbf { i } , - \mathbf { i }$ et - 1 . Si la suite converge, elle ne peut donc avoir pour limite que l'une de ces 4 valeurs La suite ne converge pas vers i. En efet prenons $\varepsilon = 1$ 

$$
\forall N \in \mathbb {N} \quad n = 4 N + 3 \text {   vérifie   } (n \geqslant N \text {   et   } | u _ {n} - \mathrm{i} | = | - \mathrm{i} - \mathrm{i} | = 2 > \varepsilon).
$$

La suite ne converge pas vers -i. En efet prenons é = 1 , 

$$
\forall N \in \mathbb {N} \quad n = 4 N + 1 \text {   vérifie   } (n \geqslant N \text {   et   } | u _ {n} - (- \mathrm{i}) | = | \mathrm{i} + \mathrm{i} | = 2 > \varepsilon).
$$

La suite ne converge pas vers 1 . En efet prenons $\varepsilon = 1 / 2$ (pour changer) , 

$$
\forall N \in \mathbb {N} \quad n = 4 N + 2 \text {   vérifie   } (n \geqslant N \text {   et   } | u _ {n} - 1 | = | - 1 - 1 | = 2 > \varepsilon).
$$

La suite ne converge pas non plus vers - 1 . En efet prenons $\varepsilon = 1$ 

$$
\forall N \in \mathbb {N} \quad n = 4 N + 4 \text {   vérifie   } (n \geqslant N \text {   et   } | u _ {n} - (- 1) | = | 1 + 1 | = 2 > \varepsilon).
$$

O n en conclut que la suite de terme général $( - \mathrm { i } ) ^ { n }$ diverge. 

3 <sub>-</sub> Remarquons que d'après la proposition 5 . 2 , si la suite de terme généra $n ^ { 2 }$ converge, sa limite est nécessairement un réel positif. Montrons que la suite $( n ^ { 2 } ) _ { n \in \mathbb { N } }$ ne converge vers aucun réel positif, c'est-à-dire montrons que < 3 1 > 

$$
\forall \ell \in \mathbb {R} ^ {+} \quad \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \geqslant N \text {et} | u _ {n} - \ell | > \varepsilon).
$$

Soit $\ell \in \mathbb { R } ^ { + } \ \mathrm { e t } \ \varepsilon = 1 / 2$ . Pour tout $N \in \mathbb { N }$ considérons l 'entier $n = N + E ( \ell ) + 2$ On $\mathrm { ~ a ~ } n = N + 1 + E ( \ell ) + 1 > N + 1 + \ell .$ On en déduit que $n \geqslant N$ et que 

$$
\begin{array}{c} {| u _ {n} - \ell | = | n ^ {2} - \ell | = (n + \ell) | n - \ell | \geqslant (N + 1) (N + E (\ell) + 2 - \ell)} \\ {\geqslant (N + 1) ^ {2} > \frac {1}{2} = \varepsilon .} \end{array}
$$

On peut donc conclure que la suite $( n ^ { 2 } ) _ { n \in \mathbb { N } }$ diverge. 

## Solution de l'exercice 4

Pour $n \in \mathbb { N }$ désignons par $a _ { n }$ la partie réelle de $u _ { n }$ et par $b _ { n }$ sa partie imaginaire $\colon u _ { n } = a _ { n } + \mathrm { i } b _ { n }$ . Désignons par $\ell _ { 1 }$ la partie réelle de f et par $\ell _ { 2 }$ sa partie imaginaire : $\ell = \ell _ { 1 } + \mathrm { i } \ell _ { 2 }$ . On a $| u _ { n } - \ell | = \sqrt { ( a _ { n } - \ell _ { 1 } ) ^ { 2 } + ( b _ { n } - \ell _ { 2 } ) ^ { 2 } }$ 

� Supposons que la suite $( a _ { n } ) _ { n }$ converge vers $\ell _ { 1 }$ et que la suite $( b _ { n } ) _ { n }$ converge vers $\ell _ { 2 }$ et montrons que la suite $( u _ { n } ) _ { n }$ converge vers $\ell _ { 1 } + \mathrm { i } \ell _ { 2 }$ . D 'après la définition 5 . 1 p. 1 72 , les hypothèses se traduisent par 

$$
\forall \alpha \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant \eta \Longrightarrow | a _ {n} - \ell_ {1} | \leqslant \alpha)\tag{11}
$$

et 

$$
\forall \alpha \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant \eta \Longrightarrow | b _ {n} - \ell_ {2} | \leqslant \alpha)\tag{12}
$$

et il s'agit de montrer que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon)\tag{13}
$$

Pour $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ fixé considérons les assertions ( 1 1 ) et ( 1 2) avec $\begin{array} { r } { \alpha = \frac { 1 } { 2 } \varepsilon } \end{array}$ . On obtient pour $n \geqslant N = \operatorname* { m a x } ( \eta _ { 1 } , \eta _ { 2 } )$ 

$$
| u _ {n} - \ell | = \sqrt {(a _ {n} - \ell_ {1}) ^ {2} + (b _ {n} - \ell_ {2}) ^ {2}} \leqslant \sqrt {\frac {1}{4} \varepsilon^ {2} + \frac {1}{4} \varepsilon^ {2}} = \frac {1}{\sqrt {2}} \varepsilon \leqslant \varepsilon .
$$

L'assertion ( 13) est donc démontrée. 

12: Réciproquement, supposons que la suite $( u _ { n } ) _ { n }$ converge vers $\ell$ et montrons que la suite $( a _ { n } ) _ { n }$ converge vers $\ell _ { 1 }$ et que la suite $( b _ { n } ) _ { n }$ converge vers $\ell _ { 2 }$ . Pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
\begin{array}{r c l} | u _ {n} - \ell | \leqslant \varepsilon & \Longleftrightarrow & \sqrt {(a _ {n} - \ell_ {1}) ^ {2} + (b _ {n} - \ell_ {2}) ^ {2}} \leqslant \varepsilon \\ & \Longleftrightarrow & (a _ {n} - \ell_ {1}) ^ {2} + (b _ {n} - \ell_ {2}) ^ {2} \leqslant \varepsilon^ {2}. \end{array}
$$

Cela implique que 

$$
(a _ {n} - \ell_ {1}) ^ {2} \leqslant \varepsilon^ {2} \quad \text { et } \quad (b _ {n} - \ell_ {2}) ^ {2} \leqslant \varepsilon^ {2}
$$

autrement dit que 

$$
\left| a _ {n} - \ell_ {1} \right| \leqslant \varepsilon \quad \text { et } \quad \left| b _ {n} - \ell_ {2} \right| \leqslant \varepsilon .\tag{14}
$$

Par hypothèse, la suite $( u _ { n } ) _ { n }$ convergeant vers $\ell ,$ on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon).
$$

D'après la relation ( 14) , on en déduit d'une part que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | a _ {n} - \ell_ {1} | \leqslant \varepsilon)
$$

et d'autre part que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | b _ {n} - \ell_ {2} | \leqslant \varepsilon).
$$

D'après la définition 5 . 1 p . 1 72 , cela signifie que la suite $( a _ { n } ) _ { n }$ converge vers $\ell _ { 1 }$ et que la suite $( b _ { n } ) _ { n }$ converge vers $\ell _ { 2 }$ 

## Solution de l'exercice 5

1 - Nous avons déjà montré à l'exercice 3 que la suite de terme général $n ^ { 2 }$ divergeait. De manière plus précise, montrons que cette suite tend vers +o. D'après la définition 5 . 2 , il s'agit de montrer que 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant \kappa).
$$

Soient $\kappa \in \mathbb { R } _ { + } ^ { * }$ et $N = E ( \kappa ) + 1$ ; pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on a 

$$
u _ {n} = n ^ {2} \geqslant N ^ {2} = (E (\kappa) + 1) ^ {2} = E (\kappa) ^ {2} + 2 E (\kappa) + 1 \geqslant E (\kappa) + 1 \geqslant \kappa .
$$

L'assertion est démontrée et on en conclut que la suite de terme général $n ^ { 2 }$ tend vers $+ \infty$ 

2 <sub>-</sub> Montrons que la suite de terme général $\sqrt { n }$ tend vers +o. Soient $\kappa \in \mathbb { R } _ { + } ^ { * }$ et $N = ( E ( \kappa ) + 1 ) ^ { 2 }$ ; pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on a 

$$
u _ {n} = \sqrt {n} \geqslant \sqrt {N} = \sqrt {(E (\kappa) + 1) ^ {2}} = E (\kappa) + 1 \geqslant \kappa .
$$

Donc, 

$$
\forall \kappa \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow u _ {n} \geqslant \kappa)
$$

et d'après la définition 5.2, la suite de terme général $\sqrt { n }$ tend vers +o. 

## Solution de l'exercice 6

1 <sub>-</sub> Montrons par récurrence que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont à valeurs posi tives. La propriété est vraie au rang 0 puisque $0 < a < b$ . Supposons la propriété vraie pour un entier n donné et montrons que la propriété est alors vraie pour l 'entier suivant . Si $u _ { n } \geqslant 0$ et si $v _ { n } \geqslant 0$ alors $u _ { n } v _ { n } \geqslant 0$ et $u _ { n } + v _ { n } \geqslant 0$ et par conséquent 

$$
u _ {n + 1} = \sqrt {u _ {n} v _ {n}} \geqslant 0 \quad \text {et} \quad v _ {n + 1} = \frac {u _ {n} + v _ {n}}{2} \geqslant 0.
$$

Par ailleurs, pour tout $n \in \mathbb { N } ^ { * }$ 

$$
\begin{array}{r c l} v _ {n} - u _ {n} & = & \frac {u _ {n - 1} + v _ {n - 1}}{2} - \sqrt {u _ {n - 1} v _ {n - 1}} \\ & = & \frac {1}{2} \big (u _ {n - 1} - 2 \sqrt {u _ {n - 1} v _ {n - 1}} + v _ {n - 1} \big) = \frac {1}{2} \big (\sqrt {u _ {n - 1}} - \sqrt {v _ {n - 1}} \big) ^ {2}. \end{array}
$$

Puisque $v _ { n } - u _ { n } \geqslant 0 ,$ , on en déduit que $v _ { n } \geqslant u _ { n }$ 

2 Pour montrer que la suite $( u _ { n } ) _ { n }$ est croissante, montrons que pour tout $n \in \mathbb { N }$ la quantité $u _ { n + 1 } - u _ { n }$ est positive. D'après ce qui précède, on a 

$$
u _ {n + 1} - u _ {n} = \sqrt {u _ {n} v _ {n}} - u _ {n} \geqslant \sqrt {u _ {n} u _ {n}} - u _ {n} = 0.
$$

Pour montrer que la suite $( v _ { n } ) _ { n }$ est décroissante montrons que pour tout $n \in \mathbb { N }$ la quantité $\boldsymbol { v } _ { n + 1 } - \boldsymbol { v } _ { n }$ est négative. On a 

$$
v _ {n + 1} - v _ {n} = \frac {u _ {n} + v _ {n}}{2} - v _ {n} = \frac {u _ {n} - v _ {n}}{2}.
$$

Or $v _ { n } \geqslant u _ { n }$ pour tout $n \in \mathbb { N }$ donc ${ { v } _ { n + 1 } } - { { v } _ { n } } \leqslant 0$ et la suite $( v _ { n } ) _ { n }$ est décroissante. 

Puisque la suite $( u _ { n } ) _ { n }$ est croissante et que la suite $( v _ { n } ) _ { n }$ est décroissante on a pour tout $n \in \mathbb { N }$ 

$$
u _ {n} \geqslant u _ {0} \quad \text { et } \quad v _ {n} \leqslant v _ {0}.
$$

D 'après la première question, on en déduit que pour tout $n \in \mathbb { N }$ 

$$
u _ {0} \leqslant u _ {n} \leqslant v _ {n} \leqslant v _ {0},
$$

ce qui permet de conclure que la suite $( u _ { n } ) _ { n }$ est majorée par v0 et que la suite $( v _ { n } ) _ { n }$ est minorée par uo . D 'après le théorème 5 . 2 , les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ convergent. 

3 - Pour montrer que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { n }$ sont adjacentes , il reste à vérifier que $\begin{array} { r } { \operatorname* { l i m } _ { n  + \infty } ( u _ { n } - v _ { n } ) = 0 } \end{array}$ <sub>.</sub> Notons $\ell _ { 1 }$ la limite de la suite $( u _ { n } ) _ { n }$ et $\ell _ { 2 }$ celle de la suite $( v _ { n } ) _ { n }$ · La limite de la suite $( w _ { n } ) _ { n }$ de terme général $\begin{array} { r } { w _ { n } = \frac { 1 } { 2 } \left( u _ { n } + v _ { n } \right) } \end{array}$ est alors $\scriptstyle { \frac { 1 } { 2 } } ( \ell _ { 1 } + \ell _ { 2 } )$ . Par ailleurs la suite $( t _ { n } ) _ { n }$ de terme général $t _ { n } = v _ { n + 1 }$ converge vers $\ell _ { 2 }$ . Par ailleurs , puisque pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
v _ {n + 1} = \frac {u _ {n} + v _ {n}}{2}
$$

on en déduit que les suites $( t _ { n } ) _ { n } \operatorname { e t } { ( w _ { n } ) _ { n } }$ sont égales . Cela implique, par unicité de la limite, que leur limite est identique. On a donc 

$$
\frac {1}{2} (\ell_ {1} + \ell_ {2}) = \ell_ {2}.
$$

On en déduit que $\ell _ { 2 } \ = \ \ell _ { 1 }$ et par conséquent que les suites $( u _ { n } ) _ { n }$ et $( v _ { n } ) _ { \tau }$ n convergent vers une même limite. Cela implique que 

$$
\lim _ {n \to + \infty} (u _ {n} - v _ {n}) = \lim _ {n \to + \infty} u _ {n} - \lim _ {n \to + \infty} v _ {n} = \ell_ {1} - \ell_ {2} = 0.
$$

## Solution de l'exercice $\mathbf { 7 }$

Montrons que si les suites $( u _ { 2 n } ) _ { n } , ( u _ { 2 n + 1 } ) _ { n }$ et $( u _ { n ^ { 2 } } ) _ { n }$ extraites de la suite $( u _ { n } ) _ { n }$ conver'gent alors nécessairement la sous-suite des termes d'indice pair $( u _ { 2 n } ) _ { n }$ et la sous-suite des termes d 'indice impair $( u _ { 2 n + 1 } ) _ { n }$ convergent vers une même limite. On pourra alors conclure à la convergence de la suite $( u _ { n } ) _ { n }$ d'après la proposition 5 . 19. 

Signalons que l'énoncé indique que les sous-suites $( u _ { 2 n } ) _ { n }$ e t $( u _ { 2 n + 1 } ) _ { n }$ convergent mais il n'est pas possible de conclure directement à la convergence de la suite $( u _ { n } ) _ { n }$ en invoquant directement la proposition 5. 19 car on ne suppose pas dans l'énoncé que ces deux suites convergent vers une même limite. $\mathrm { C } '$ 'est ce que nous allons établir 

Supposons que la suite $( u _ { 2 n } ) _ { n }$ converge vers $\ell _ { 1 } \in \mathbb { K }$ et que la suite $( u _ { 2 n + 1 } ) _ { n }$ converge vers $\ell _ { 2 } \in \mathbb { K }$ . Considérons la suite $( v _ { n } ) _ { n }$ de terme général $\textstyle v _ { n } \ = u _ { n ^ { 2 } }$ Les termes de la sous-suite des termes d 'indice pairs $( v _ { 2 n } ) _ { n }$ extraite de la suite $( v _ { n } ) _ { n }$ ont pour expression 

$$
v _ {2 n} = u _ {(2 n) ^ {2}} = u _ {4 n ^ {2}} = u _ {2 (2 n ^ {2})}.
$$

On peut en déduire que cette suite est une suite extraite de la sous-suite des termes d'indice pair $( u _ { 2 n } ) _ { n }$ qui est extraite de la suite $( u _ { n } ) _ { n }$ · Par conséquent elle converge vers $\ell _ { 1 }$ . Les termes de la sous-suite des termes d 'indice impair $( v _ { 2 n + 1 } ) _ { n }$ extraite de la suite $( v _ { n } ) _ { n }$ ont pour expression 

$$
v _ {2 n + 1} = u _ {(2 n + 1) ^ {2}} = u _ {4 n ^ {2} + 2 n + 1} = u _ {2 (2 n ^ {2} + n) + 1}.
$$

On peut en déduire que cette suite est une suite extraite de la sous-suite des termes d 'indice impairs $( u _ { 2 n + 1 } ) _ { n }$ qui est extraite de la suite $( u _ { n } ) _ { n }$ · Par consé- quent elle converge vers $\ell _ { 2 }$ 

Par hypothèse la suite $( v _ { n } ) _ { n }$ converge. Elle admet deux sous-suites qui convergent vers $\ell _ { 1 }$ et $\ell _ { 2 }$ . Cela ne peut avoir lieu d'après la proposition 5 . 1 8 que si $\ell _ { 1 } = \ell _ { 2 }$ 

## Solution de l'exercice 8

1 - Soit $( u _ { n } ) _ { n }$ une suite numérique de Cauchy. D 'après la définition 5.8 (on prend $\varepsilon = 1 )$ , 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad ((n \geqslant N \text {   et   } m \geqslant N) \Longrightarrow | u _ {n} - u _ {m} | \leqslant 1).
$$

On en déduit que pour tout entier n supérieur à N, 

$$
\left| u _ {n} \right| \leqslant \left| u _ {n} - u _ {N} + u _ {N} \right| \leqslant \left| u _ {n} - u _ {N} \right| + \left| u _ {N} \right| \leqslant 1 + \left| u _ {N} \right|.
$$

Par ailleurs les termes $u _ { 0 } , \ldots , u _ { N - 1 }$ sont bornés par le module ou la valeur absolue (selon que OC = R ou <C) du plus grand d'entre eux. Finalement les termes de la suite $( u _ { n } ) _ { n }$ sont tous bornés par 

$$
M = \max (| u _ {1} |, | u _ {2} |, \dots , | u _ {N - 1} |, 1 + | u _ {N} |).
$$

2 - Soit $( u _ { n } ) _ { n }$ une suite numérique de Cauchy. D'après la définition 5.8, 

$$
\begin{array}{l l} \forall \varepsilon_ {1} \in \mathbb {R} _ {+} ^ {*} & \exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \\ & \big ((n \geqslant N _ {1} \text {   et   } m \geqslant N _ {1}) \Longrightarrow | u _ {n} - u _ {m} | \leqslant \varepsilon_ {1} \big). \end{array}\tag{15}
$$

Par hypothèse, la suite $( u _ { n } ) _ { n }$ possède une sous-suite $( u _ { h ( n ) } ) _ { n }$ qui converge. Soit $\ell \in \mathbb { R }$ la limite de cette sous-suite. D ' après la définition 5 . 1 p . 1 72 , 

$$
\forall \varepsilon_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \Longrightarrow | u _ {h (n)} - \ell | \leqslant \varepsilon_ {2}).\tag{16}
$$

Soit e u n réel strictement positif fixé. Prenons $\begin{array} { r } { \varepsilon _ { 1 } = \frac { 1 } { 2 } \varepsilon } \end{array}$ dans l a relation ( 1 5 ) et $\begin{array} { r } { \varepsilon _ { 2 } = \frac { 1 } { 2 } \varepsilon } \end{array}$ dans la relation ( 16) et notons $N = \operatorname* { m a x } \{ \mathbf { \bar { \boldsymbol { N } } } _ { 1 } , \boldsymbol { N } _ { 2 } \}$ . Pour tout entier n supérieur à N on a $h ( n ) \geqslant n \geqslant N$ car h est une extractrice, voir p. 194 . Par ailleurs , en utilisant la première inégalité triangulaire et les relations ( 1 5) et ( 1 6) , on obtient : 

$$
| u _ {n} - \ell | \leqslant \underbrace {| u _ {n} - u _ {h (n)} |} _ {\leqslant \frac {\varepsilon}{2}} + \underbrace {| u _ {h (n)} - \ell |} _ {\leqslant \frac {\varepsilon}{2}} \leqslant \varepsilon .
$$

On a donc montré que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \varepsilon)
$$

autrement dit que la suite $( u _ { n } ) _ { n }$ convergeait vers f. 

3 - Considérons une suite de Cauchy. D 'après la première question, on peut afirmer qu 'il s'agit d'une suite bornée. D ' après le théorème de Bolzano-Weierstrass , on en déduit qu'on peut extraire de cette suite une sous-suite convergente. On dispose donc d'une suite de Cauchy qui admet une sous-suite convergente. On peut afirmer, d'après la deuxième question, que cette suite converge. On a donc montré que toute suite de Cauchy était nécessairement convergente. 

## Solution de l'exercice 9

1 - Pour tout $n \in \mathbb { N }$ , on a 

$$
v _ {n} = u _ {n + 1} - u _ {n} = \frac {u _ {n} + 3}{2} - \frac {u _ {n - 1} + 3}{2} = \frac {u _ {n} - u _ {n - 1}}{2} = \frac {v _ {n - 1}}{2}.
$$

On en déduit que la suite $( v _ { n } ) _ { n }$ est une suite géométrique de raison � - D'après la proposition 5 . 2 1 p. 202, pour tout $n \in \mathbb { N }$ on a donc $\begin{array} { r } { v _ { n } = v _ { 0 } \left( { \frac { 1 } { 2 } } \right) ^ { n } = \frac { 1 } { 2 ^ { n } } } \end{array}$ 

2 - Pour tout $n \in \mathbb { N } ,$ , on a 

$$
S _ {n} = \sum_ {k = 0} ^ {n - 1} v _ {k} = v _ {0} \frac {1 - \frac {1}{2 ^ {n}}}{1 - \frac {1}{2}} = 2 - \frac {1}{2 ^ {n - 1}}.
$$

La suite $( S _ { n } ) _ { n }$ converge donc vers 2 . Par ailleurs, pour tout $n \in \mathbb { N }$ on a 

$$
S _ {n} = \sum_ {k = 0} ^ {n - 1} (u _ {k + 1} - u _ {k}) = \sum_ {k = 0} ^ {n - 1} u _ {k + 1} - \sum_ {k = 0} ^ {n - 1} u _ {k} = u _ {n} - u _ {0}.
$$

On en déduit que pour tout $n \in \mathbb { N }$ on a $u _ { n } = 1 + S _ { n }$ ce qui permet de conclure que la suite $( u _ { n } ) _ { n }$ converge vers 3. 

## Solution de l'exercice 10

1 - a) Pour tout $n \in \mathbb { N }$ , o n a 

$$
\begin{array}{c} | v _ {n} - \ell | = \left| \frac {u _ {1} + u _ {2} + \ldots + u _ {n}}{n} - \ell \right| = \left| \frac {u _ {1} + u _ {2} + \ldots + u _ {n} - n \ell}{n} \right| \\ = \left| \frac {(u _ {1} - \ell) + (u _ {2} - \ell) + \ldots + (u _ {n} - \ell)}{n} \right| \leqslant \sum_ {k = 1} ^ {n} \frac {| u _ {k} - \ell |}{n}. \end{array}\tag{17}
$$

b) Puisque par hypothèse la suite $( u _ { n } ) _ { n }$ admet pour limite $\ell ,$ d'après <sup>c32)</sup> la définition 5 . 1 , 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - \ell | \leqslant \frac {1}{2} \varepsilon).\tag{18}
$$

On déduit des relations ( 1 7) et (18) que pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ on a 

$$
\begin{array}{l} | v _ {n} - \ell | \leqslant \sum_ {k = 1} ^ {N - 1} \frac {| u _ {k} - \ell |}{n} + \sum_ {k = N} ^ {n} \frac {| u _ {k} - \ell |}{n} \leqslant \frac {1}{n} \sum_ {k = 1} ^ {N - 1} | u _ {k} - \ell | + \sum_ {k = N} ^ {n} \frac {\varepsilon}{2 n} \\ = \frac {1}{n} \sum_ {k = 1} ^ {N - 1} | u _ {k} - \ell | + (\underbrace {n - N + 1} _ {\leqslant n}) \frac {\varepsilon}{2 n} \\ \leqslant \frac {1}{n} \sum_ {k = 1} ^ {N - 1} M _ {N} + \frac {\varepsilon}{2} = \frac {N - 1}{n} M _ {N} + \frac {\varepsilon}{2} \leqslant \frac {N}{n} M _ {N} + \frac {\varepsilon}{2}, \end{array}\tag{19}
$$

où $M _ { N } = \operatorname* { m a x } _ { k = 1 , \ldots , N - 1 } | u _ { k } - \ell | .$ 

) P c msque $\operatorname * { l i m } _ { n  + \infty } \frac { N M _ { N } } { n } = 0 , \mathrm { d ^ { , } a p r \dot { e } s } ^ { ( 3 2 ) }$ l d ' fi ' ta e m 10n 5 1. , 

$$
\exists \widehat {N} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant \widehat {N} \Longrightarrow \left| \frac {N M _ {N}}{n} \right| \leqslant \frac {1}{2} \varepsilon\right).\tag{20}
$$

En combinant ( 19) et (20) on obtient, pour tout entier n avec $n \geqslant \operatorname* { m a x } ( N , \widehat { N } )$ 

$$
\left| v _ {n} - \ell \right| \leqslant \frac {1}{2} \varepsilon + \frac {1}{2} \varepsilon = \varepsilon .
$$

Finalement on a établi que pour tout réel strictement positif $\varepsilon$ on pouvait trouver un entier $\widetilde { N }$ (par exemple $\widetilde { N } = \operatorname* { m a x } ( N , \widehat { N } ) )$ tel que 

$$
\forall n \in \mathbb {N} (n \geqslant \widetilde {N} \Longrightarrow | v _ {n} - \ell | \leqslant \varepsilon).
$$

D'après la définition 5 . 1 , cela signifie que la suite $( v _ { n } ) _ { n }$ converge vers $\ell .$ 

2 <sub>-</sub> Considérons la suite de terme général $u _ { n } = ( - 1 ) ^ { n }$ . Cette suite diverge. La suite des moyennes de Cesàro est la suite de terme général $v _ { n }$ où $v _ { n } = 0$ si n est pair et $\begin{array} { r } { v _ { n } = - \frac { 1 } { n } } \end{array}$ si n est impair. Cette suite converge vers O. On a donc établi qu'une suite pouvait converger au sens de Cesàro sans converger au sens usuel. 

3 D 'après le théorème 5 . 2 p . 189, toute suite réelle $( u _ { n } ) _ { n }$ monotone et bornée converge, donc d'après la première question elle converge aussi au sens de Cesàro. Comme de plus, la limite au sens usuel coïncide avec la limite au sens de Cesàro, on a bien 

$$
\lim _ {n \to + \infty} v _ {n} = \ell \quad \Longrightarrow \lim _ {n \to + \infty} u _ {n} = \ell ,
$$

La réciproque correspond à la question 1 . Le résultat est démontré. 

## Solution de l'exercice 11

$1 - \mathsf { a } )$ L'application $\phi$ est définie sur $] - 1 , 1 [$ . Elle est dérivable sur cet intervalle et admet pour dérivée l'application 

$$
\phi^ {\prime}: x \in ] - 1, 1 [ \longmapsto \frac {x ^ {2}}{1 - x ^ {2}}.
$$

Puisque $\phi ^ { \prime }$ est positive sur $] - 1 , 1 [ ,$ , l'application $\phi$ est croissante sur $] - 1 , 1 [ .$ On a $\phi ( 0 ) = 0$ donc $\phi$ est positive sur [ü , 1 [. 

b) L'application $\psi$ est définie sur $] - 1 , 1 [$ . Elle est dérivable sur cet intervalle de dérivée 

$$
\psi^ {\prime}: x \in ] - 1, 1 [ \longmapsto - \frac {2 x ^ {4}}{3 (1 - x ^ {2}) ^ {2}}.
$$

Puisque $\psi ^ { \prime }$ est négative sur $] - 1 , 1 [ ,$ , l ' application $\psi$ est décroissante sur $] - 1 , 1 [ .$ On a $\psi ( 0 ) = 0$ donc $\psi$ est négative sur $[ 0 , 1 [ .$ . On a donc pour tout $x \in [ 0 , 1 [ ,$ 

$$
\phi (x) \leqslant \frac {x ^ {3}}{3 (1 - x ^ {2})}.
$$

On en déduit que pour tout $x \in [ 0 , 1 |$ [ , 

$$
0 \leqslant \phi (x) = \frac {1}{2} \ln \left(\frac {1 + x}{1 - x}\right) - x \leqslant \frac {x ^ {3}}{3 (1 - x ^ {2})}.
$$

c) La suite $( x _ { n } ) _ { n }$ de terme général $x _ { n } = 1 / ( 2 n + 1 )$ est à valeurs dans J O , 1 [ et pour tout $n \in \mathbb { N } ^ { * }$ 

$$
\phi (x _ {n}) = \frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1.
$$

D'après la question précédente, on en déduit que 

$$
0 \leqslant \frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1 \leqslant \frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right).
$$

$2 \texttt { - a } )$ Considérons les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ définies par 

$$
a _ {n} = \frac {n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}}{n !} \quad \mathrm{et} \quad b _ {n} = a _ {n} \mathrm{e} ^ {\frac {1}{1 2 n}}.
$$

Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
\begin{array}{l} \frac {a _ {n + 1}}{a _ {n}} = \frac {n !}{(n + 1) !} \frac {(n + 1) ^ {n + 3 / 2} \mathrm{e} ^ {- (n + 1)}}{n ^ {n + 1 / 2} \mathrm{e} ^ {- n}} \\ \qquad = \frac {1}{n + 1} \mathrm{e} ^ {- 1} \exp \big ((n + 3 / 2) \ln (n + 1) - (n + 1 / 2) \ln (n) \big) \\ \qquad = \frac {1}{n + 1} \mathrm{e} ^ {\ln (n + 1)} \exp \left((n + 1 / 2) \ln \left(\frac {n + 1}{n}\right) - 1\right) \\ \qquad = \exp \left(\frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1\right). \end{array}
$$

Puisque la fonction exponentielle est strictement croissante sur $\mathbb { R } ,$ , on déduit du résultat de la question précédente que 

$$
\frac {a _ {n + 1}}{a _ {n}} \geqslant \mathrm{e} ^ {0} = 1.
$$

La suite $( a _ { n } ) _ { n }$ est donc croissante. Montrons à présent que la suite $( b _ { n } ) _ { n }$ est décroissante. Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
\begin{array}{r l} \frac {b _ {n + 1}}{b _ {n}} & = \frac {a _ {n + 1}}{a _ {n}} \exp \left(\frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right)\right) \\ & = \exp \left(\frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1\right) \exp \left(\frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right)\right) \\ & = \exp \left(\frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1 - \frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right)\right). \end{array}
$$

D 'après la question précédente, 

$$
\frac {2 n + 1}{2} \ln \left(\frac {n + 1}{n}\right) - 1 - \frac {1}{1 2} \left(\frac {1}{n} - \frac {1}{n + 1}\right) \leqslant 0.
$$

Puisque la fonction exponentielle est strictement croissante sur $\mathbb { R } ,$ on en déduit que 

$$
\frac {b _ {n + 1}}{b _ {n}} \leqslant \mathrm{e} ^ {0} = 1.
$$

La suite $( b _ { n } ) _ { n }$ est donc décroissante. 

Pour montrer que les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ sont adjacentes , il reste à vérifier que $\begin{array} { r } { \operatorname* { l i m } _ { n \to + \infty } ( b _ { n } - a _ { n } ) = 0 . \mathrm { O n } } \end{array}$ a 

$$
b _ {n} - a _ {n} = a _ {n} \mathrm{e} ^ {\frac {1}{1 2 n}} - a _ {n} = a _ {n} (\mathrm{e} ^ {\frac {1}{1 2 n}} - 1).
$$

La suite $( a _ { n } ) _ { n }$ est croissante, la suite $( b _ { n } ) _ { n }$ est décroissante et pour tout $n \in \mathbb { N } ^ { * }$ on a $a _ { n } \leqslant b _ { n }$ puisque $\mathrm { e } ^ { \frac { 1 } { 1 2 n } } > 1$ . On en déduit que la suite $( a _ { n } ) _ { n }$ est majorée par $b _ { 0 }$ <sub>.</sub> <sub>D 'après</sub> <sub>le</sub> <sub>théorème</sub> 5 . 2 , <sub>p.</sub> <sub>189,</sub> <sub>puisque</sub> <sub>la</sub> <sub>suite</sub> $( a _ { n } ) _ { n }$ est croissante et majorée, elle converge. Par ailleurs , il est clair que $\operatorname* { l i m } _ { n  + \infty } ( { \mathrm { e } } ^ { \frac { 1 } { 1 2 n } } - 1 ) = 0$ Cela permet de conclure que lim $\left( b _ { n } - a _ { n } \right) = 0 ,$ autrement dit que les suites n-+o $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ sont adjacentes . Comme $a _ { 1 } = 1 / e > 0$ et que $\ell \geqslant a _ { 1 }$ , on peut en déduire que C est strictement positif. 

b) Les suites $( a _ { n } ) _ { n }$ et $( b _ { n } ) _ { n }$ étant adjacentes , elles convergent vers une même limite $\ell$ et pour tout $n \in \mathbb { N } ^ { * }$ on a (voir p. 1 93) $a _ { n } \leqslant \ell \leqslant b _ { n }$ autrement dit 

$$
\frac {n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}}{n !} \leqslant \ell \leqslant \frac {n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}}{n !} \mathrm{e} ^ {\frac {1}{1 2 n}}.
$$

On en déduit que pour tout $n \in \mathbb { N } ^ { \ast }$ 

$$
0 \leqslant n! - \frac {1}{\ell} n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n} \leqslant \mathrm{e} ^ {\frac {1}{1 2 n}} - 1.
$$

Lorsque n est très grand, l'expression ${ \frac { 1 } { \ell } } n ^ { n + { \frac { 1 } { 2 } } } \mathrm { e } ^ { - n }$ peut être considéré comme une expression approchée de n! car $\mathrm { e } ^ { \frac { 1 } { 1 2 n } }$ est alors très proche de 1 et par consé- quent $\mathrm { e } ^ { \frac { 1 } { 1 2 n } } - 1$ est très proche de O. Nous verrons ultérieurement avec les développements limités que $\begin{array} { r } { \mathrm { e } ^ { \frac { 1 } { 1 2 n } } - 1 \approx \frac { 1 } { 1 2 n } } \end{array}$ 

3 - D 'après l 'inégalité de Wallis , 

$$
\lim _ {n \rightarrow + \infty} \frac {1}{n} \frac {2 ^ {2} \cdot 4 ^ {2} \cdots (2 n) ^ {2}}{1 ^ {2} \cdot 3 ^ {2} \cdots (2 n - 1) ^ {2}} = \pi .
$$

On en déduit que la suite de terme général $u _ { n } = { \frac { 1 } { \sqrt { n } } } { \frac { 2 \cdot 4 \cdot \cdot \cdot ( 2 n ) } { 1 \cdot 3 \cdot \cdot \cdot ( 2 n - 1 ) } }$ converge vers $\sqrt { \pi }$ . Or 

$$
\begin{array}{r l} u _ {n} & = \frac {1}{\sqrt {n}} \frac {2 ^ {n} n !}{1 \cdot 3 \cdots (2 n - 1)} = \frac {2 ^ {n} n !}{\sqrt {n}} \frac {2 ^ {n} n !}{2 ^ {n} n ! (1 \cdot 3 \cdots (2 n - 1))} \\ & = \frac {2 ^ {n} n !}{\sqrt {n}} \frac {2 ^ {n} n !}{(2 n) !} = \frac {(n !) ^ {2} 2 ^ {2 n}}{(2 n) ! \sqrt {n}}. \end{array}
$$

On a donc $\operatorname* { l i m } _ { n  + \infty } { \frac { ( n ! ) ^ { 2 } 2 ^ { 2 n } } { ( 2 n ) ! { \sqrt { n } } } } = { \sqrt { \pi } } .$ 

La suite $( a _ { n } ) _ { n }$ converge vers f, donc la sous suite des termes d'indices pairs extraite de la suite $( a _ { n } ) _ { n }$ converge aussi vers f. Or 

$$
a _ {2 n} = \frac {2 n ^ {2 n + \frac {1}{2}} \mathrm{e} ^ {- 2 n}}{(2 n) !} = \sqrt {2} \times \underbrace {\frac {(n !) ^ {2} 2 ^ {2 n}}{(2 n) ! \sqrt {n}}} _ {= u _ {n}} \times \Big (\underbrace {\frac {n ^ {n + \frac {1}{2}} \mathrm{e} ^ {- n}}{n !}} _ {= a _ {n}} \Big) ^ {2}.
$$

La suite $( u _ { n } ) _ { n }$ converge vers $\sqrt { \pi }$ et la suite $( a _ { n } ) _ { n }$ converge vers f. En considérant la limite de chacun des termes des la relation $a _ { 2 n } ~ = ~ \sqrt { 2 } u _ { n } a _ { n } ^ { 2 }$ , on obtient $\ell = \sqrt { 2 } \sqrt { \pi } \ell ^ { 2 }$ . La limite f étant non nulle, on en déduit que $\ell = 1 / \sqrt { 2 \pi }$ 

On visualiser avec MAPLE l'approximation de n! par la formule de Stirling en fonction de n. Compte tenu des grandes valeurs prises par n! lorsque n est grand, on représente en ordonnée le logarithme décimal de n! (on a donc $n ! = 1 0 ^ { y }$ où y est la valeur en ordonnée) . 

$$
\begin{array}{l} > u := n - > \operatorname{sqrt} (2 * P i) * n ^ {\wedge} (n + 1 / 2) / \exp (n): \\ > N := 5 0: \text { plot } ([ [ n, \log 1 0 (\text { factorial } (n)) ] n = 1.. N ], \\ \quad [ [ n, \log 1 0 (u (n)) ] n = 1.. N ] ]); \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/7e05bd6dc6dc17c9113292e7ab201a242956db36981d677503cdd75f880b9c57.jpg)


TROISIÈME PARTIE 

