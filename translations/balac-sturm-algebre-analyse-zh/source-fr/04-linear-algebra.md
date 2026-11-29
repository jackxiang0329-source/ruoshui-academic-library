ALGÈBRE LINÉAIRE 

DÉFINITION 8.1 On dit que E est un espace vectoriel sur K si :
- (E, +) est un groupe commutatif,
- la loi externe · possède les propriétés suivantes : $\forall\alpha\in\mathbb{K}\quad\forall(\boldsymbol{x},\boldsymbol{y})\in E^{2}\quad\alpha\cdot(\boldsymbol{x}+\boldsymbol{y})=\alpha\cdot\boldsymbol{x}+\alpha\cdot\boldsymbol{y},$ $\forall(\alpha,\beta)\in\mathbb{K}^{2}\quad\forall\boldsymbol{x}\in E\quad(\alpha+\underset{\sim}{x}\beta)\cdot\boldsymbol{x}=\alpha\cdot\boldsymbol{x}+\beta\cdot\boldsymbol{x},$ $\forall(\alpha,\beta)\in\mathbb{K}^{2}\quad\forall\boldsymbol{x}\in E\quad\alpha\cdot(\beta\cdot\boldsymbol{x})=(\alpha\times_{\mathbb{K}}\beta)\cdot\boldsymbol{x},$ $\forall\boldsymbol{x}\in E\quad1_{K}\cdot\boldsymbol{x}=\boldsymbol{x}.$ Les éléments de E sont appelés vecteurs et les éléments de K sont appelés scalaires. 

# Les espaces vectoriels

En accord avec la notation utilisée dans les chapitres précédents, OC désigne un corps commutatif, muni de l'addition $+ _ { \mathbb { z } }$ et de la multiplication $\times _ { \tt X }$ . Ce corp peut être $\mathbb { Q } ,$ , lR ou <C <sub>.</sub> On note 0 et 1 les éléments neutres pour l'addition et pour la multiplication. Il nous arrivera parfois de les noter $0 _ { \mathbb { K } }$ et $1 _ { \mathbb { K } }$ pour marquer leur appartenance au corps OC. 

## 8.1 Structure d'espace vectoriel

## 8.1.1 Définition d'un espace vectoriel

On considère un ensemble E muni d'une loi de composition interne + : 

$$
(\boldsymbol {x}, \boldsymbol {y}) \in E \times E \longmapsto \boldsymbol {x} + \boldsymbol {y} \in E,
$$

et muni d'une loi de composition externe <sub>·</sub> (sur le corps OC) : 

$$
(\alpha , \boldsymbol {x}) \in \mathbb {K} \times E \longmapsto \alpha \cdot \boldsymbol {x} \in E.
$$

Un espace vectoriel sur OC est aussi appelé OC-espace vectoriel ou encore OC­ < 1 > espace. 

C 'est au mathématicien et logicien italien Giuseppe Peano que nous devons la première définition axiomatique d 'un espace vectoriel sur le corps R 

P EANO, Giuseppe ( 1858, Cuneo - 1932, Turin) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/f791b55627fc26dcaec50a8b4e97c9949274b66ffd9b81706f76d8cf6c748f3e.jpg)


Professeur de mathématiques à l'Université de Turin, il ensei gna aussi à l'Académie Militaire. C 'est en relisant les travaux abscons de Grassmann qu'il dégagea la notion d'espace vectorie abstrait (sur IR!.) et en donna le premier, en 1888, une définition axiomatique (et claire ! ) . Nous lui devons aussi la définition formelle d'une application linéaire. Profondément intéressé par la linguistique, il voulut imposer, sans succès, une langue artifi cielle appelée Latina sine fiexione, qui se voulait universelle et qui était basée sur le Latin et dont les mots étaient empruntés à l' Anglais, l' Allemand, le Français et le Latin. Il alla même jusqu'à rédiger la dernière édition de son œuvre Formulario M athematico dans cette langue. 

## Remarques

1 . Afin de faciliter la distinction entre les scalaires et les vecteurs , nous avons convenu de noter en gras les vecteurs. Par exemple, les éléments x , y, z, a, b, c désignent des vecteurs et $\alpha , \beta , \gamma , a , b , c$ des scalaires . ( 2 ) 

2. On note $\mathbf { 0 } _ { E }$ le vecteur nul . <sup>(3)</sup> C 'est un vecteur de E , c'est-à-dire $\mathbf { 0 } _ { E } \in E$ . Il ne faut pas le confondre avec le zéro du corps OC 

3. On vérifie que tout C-espace vectoriel est aussi un JR.-espace vectoriel. De même, tout JR.-espace vectoriel est aussi un Q-espace vectoriel. 

## 8.1.2 Principaux exemples d'espaces vectoriels

## L'ensemble $\mathbb { K } ^ { n }$ des n-uplets

Soit n un entier non nul. On munit l'ensemble $\mathbb { K } ^ { n }$ défini par 

$$
\mathbb {K} ^ {n} \stackrel {{d e f.}} {{=}} \left\{\left(x _ {1}, \dots , x _ {n}\right) \mid x _ {1} \in \mathbb {K}, \dots , x _ {n} \in \mathbb {K} \right\}
$$

des deux lois + et · définies pour tous $( x _ { 1 } , \ldots , x _ { n } )$ et $( y _ { 1 } , \ldots , y _ { n } )$ appartenant $\textsf { ‰}$ et pour tout $\alpha \in \mathbb { K }$ par 

$$
\begin{array}{r l} (x _ {1}, \ldots , x _ {n}) + (y _ {1}, \ldots , y _ {n}) & \stackrel {{d e f.}} {{=}} (x _ {1} + _ {\mathbb {K}} y _ {1}, \ldots , x _ {n} + _ {\mathbb {K}} y _ {n}), \quad (l o i i n t e r n e) \\ \alpha \cdot (x _ {1}, \ldots , x _ {n}) & \stackrel {{d e f.}} {{=}} (\alpha \times_ {\mathbb {K}} x _ {1}, \ldots , \alpha_ {n} \times_ {\mathbb {K}} x _ {n}). \quad (l o i e x t e r n e) \end{array}
$$

Muni d e ces deux lois, l'ensemble produit $\mathbb { K } ^ { n }$ possède une structure d e OC-espace vectoriel. Il est qualifié d'espace produit. Un vecteur de $\mathbb { K } ^ { n }$ est un n-uplet et on le note ${ \pmb x } = ( x _ { 1 } , \dots , x _ { n } )$ · L'élément neutre pour l'addition est le vecteur ${ \bf 0 } _ { \mathbb { K } ^ { n } } = ( 0 _ { \mathbb { K } } , \ldots , 0 _ { \mathbb { K } } ) \in { \mathbb { K } } ^ { n }$ , que l'on note plus simplement $\mathbf { 0 } = ( 0 , \ldots , 0 )$ . En particulier $( n = 1 )$ , le corps OC est lui-même un espace vectoriel sur OC. La loi interne est l'addition définie sur OC et la loi externe est la multiplication définie sur OC. On ne peut pas , dans ce cas , faire la distinction entre les vecteurs (de l'espace OC) et les scalaires (du corps OC) . 

## L'ensemble produit $E _ { 1 } \times \ldots \times E _ { n }$

Considérons les espaces $E _ { 1 } , \ldots , E _ { n }$ sur le même corps commutatif OC. Pour $i \in \{ 1 , \ldots , n \}$ , on note $+ _ { E _ { i } ^ { ' } }$ et $\cdot _ { E _ { i } }$ les deux lois relatives à l'espace $E _ { i }$ . On peut alors enrichir l 'ensemble produit $E _ { 1 } \times \ldots \times E _ { n }$ défini par 

$$
E _ {1} \times \ldots \times E _ {n} \stackrel {d e f.} {=} \left\{\left(\boldsymbol {x} _ {1}, \ldots , \boldsymbol {x} _ {n}\right) \mid \boldsymbol {x} _ {1} \in E _ {1}, \ldots , \boldsymbol {x} _ {n} \in E _ {n} \right\}
$$

d'une structure de OC-espace vectoriel. Il sufit de munir $E _ { 1 } \times \ldots \times E _ { n }$ des deux lois + et · définies pour tous $( \pmb { x } _ { 1 } , \dots , \pmb { x } _ { n } )$ et $( { \pmb y } _ { 1 } , \dots , { \pmb y } _ { n } )$ appartenant à $E _ { 1 } \times \ldots \times E _ { n }$ et pour tout a appartenant à OC par 

$$
\begin{array}{c} \left(\boldsymbol {x} _ {1}, \dots , \boldsymbol {x} _ {n}\right) + \left(\boldsymbol {y} _ {1}, \dots , \boldsymbol {y} _ {n}\right) \stackrel {{d e f.}} {{=}} \left(\boldsymbol {x} _ {1} + _ {E _ {1}} \boldsymbol {y} _ {1}, \dots , \boldsymbol {x} _ {n} + _ {E _ {n}} \boldsymbol {y} _ {n}\right), (l o i i n t e r n e) \\ \alpha \cdot \left(\boldsymbol {x} _ {1}, \dots , \boldsymbol {x} _ {n}\right) \stackrel {{d e f.}} {{=}} \left(\alpha \cdot_ {E _ {1}} \boldsymbol {x} _ {1}, \dots , \alpha \cdot_ {E _ {n}} \boldsymbol {x} _ {n}\right). (l o i e x t e r n e) \end{array}
$$

Le OC-espace vectoriel ainsi défini est alors qualifié d'espace produit des OC-espaces $E _ { 1 } , \ldots , E _ { n }$ . En notant $\mathbf { 0 } _ { E _ { i } }$ l'élément neutre de $E _ { i }$ pour l'addition $+ _ { E _ { i } }$ pour $i \in \{ 1 , \ldots , n \}$ , l'élément $\mathbf { 0 } _ { E _ { 1 } \times \ldots \times E _ { n } }$ de $E _ { 1 } \times \ldots \times E _ { n }$ défini par 

$$
\mathbf {0} _ {E _ {1} \times \ldots \times E _ {n}} \stackrel {d \acute {e} f.} {=} (\mathbf {0} _ {E _ {1}}, \ldots , \mathbf {0} _ {E _ {n}})
$$

est l'élément neutre de $E _ { 1 } \times \ldots \times E _ { n }$ pour l'addition + . 

## L'ensemble OC[X] des polynômes sur OC

L'ensemble OC[X] des polynômes à coeficients dans OC est un espace vectoriel sur lK. La loi de composition interne sur $\mathbb { K } [ X ]$ est l'addition de polynômes et la loi de compostion externe est la multiplication d'un polynôme par un élément de lK. Les vecteurs de $\mathbb { K } [ X ]$ sont les polynômes et les scalaires sont les éléments de OC. Le vecteur nul est le polynôme 

$$
0 _ {\mathbb {K} [ X ]} \stackrel {{d e f.}} {{=}} (0 _ {\mathbb {K}}, 0 _ {\mathbb {K}}, \dots , 0 _ {\mathbb {K}}, \dots) \in \mathbb {K} [ X ].
$$

## L'ensemble des applications de I vers OC

Soit I un ensemble non vide. Considérons l'ensemble des applications de I vers OC, que l'on note $\scriptstyle A ( \tau , \mathbb { K } )$ , muni des deux lois + et <sub>·</sub> 

- La première loi + est une loi de composition interne. A partir des applications $f : \mathcal { T } \longrightarrow \mathbb { K }$ et $g : \mathcal { I } \longrightarrow \mathbb { K } ,$ on définit une nouvelle application $f + g : T \longrightarrow \mathbb { K }$ de la manière suivante : 

$$
\forall x \in \mathcal {I} (f + g) (x) \stackrel {{d e f.}} {{=}} f (x) + _ {z} g (x).
$$

- La deuxième loi est une loi de composition externe sur K A partir d'une application $f : \mathcal { T } \longrightarrow \mathbb { K }$ et d 'un scalaire $\alpha \in \mathbb { K }$ , on définit la nouvelle application $\alpha \cdot f : \mathcal { T } \longrightarrow \mathbb { K }$ comme suit : 

$$
\forall x \in \mathcal {I} (\alpha \cdot f) (x) \stackrel {{d e f.}} {{=}} \alpha \times_ {\mathbb {R}} f (x).
$$

L'ensemble $\mathcal { A } ( \mathcal { T } , \mathbb { K } )$ muni de ces deux lois est un espace vectoriel sur OC (s'en convaincre) . Les vecteurs de $\mathcal { A } ( \mathbb { Z } , \mathbb { K } )$ sont ici les applications de I vers OC et les scalaires sont les éléments du corps K Il ne faut pas confondre une application $f : \mathcal { T } \longrightarrow \mathbb { K } \ ( \mathrm { c } ^ { \prime } \mathrm { e s t }$ un vecteur de $ { \mathcal { A } } (  { \mathbb { Z } } ,  { \mathbb { K } } ) )$ ) avec sa valeur $f ( x )$ en un élément x de I, qui est un scalaire. Le vecteur nul est l'application qui à tout $x \in \tau$ associe $0 _ { \mathbb { K } }$ . On l ' appelle l'application nulle. 

Plus généralement, considérons un OC-espace vectoriel E muni des lois $+ _ { E }$ (loi interne) et $\cdot _ { E }$ (loi externe) . L 'ensemble $ { \mathcal { A } } (  { \mathbb { Z } } , E )$ des applications de I vers E muni des deux opérations + et · définies pour tous $f , g \in { \mathcal { A } } ( { \mathcal { T } } , E )$ et pour tout $\alpha \in \mathbb { K }$ par 

$$
\forall x \in \mathcal {I} \quad \left((f + g) (x) \stackrel {{d e f.}} {{=}} f (x) + _ {E} g (x) \text {et} (\alpha \cdot f) (x) \stackrel {{d e f.}} {{=}} \alpha \cdot_ {E} f (x)\right)
$$

possède une structure d'espace vectoriel sur OC. Le vecteur nul est l'application $x \in { \mathcal { T } } \longmapsto \mathbf { 0 } _ { E } \in E .$ 

## L'ensemble des suites à valeurs dans OC

L'ensemble $\mathcal { A } ( \mathbb { N } , \mathbb { K } )$ avec $\mathbb { K } = \mathbb { R }$ ou $\mathbb { K } = \mathbb { C }$ représente l'ensemble des suites à valeurs réelles (si $\mathbb { K } = \mathbb { R } )$ ou à valeurs complexes (si $\mathbb { K } = \mathbb { C } )$ . On rappelle que l'addition des suites $( u _ { n } ) _ { n \in \mathbb { N } }$ et $( v _ { n } ) _ { n \in \mathbb { N } }$ est la suite $\left( u _ { n } \right) _ { n \in \mathbb { N } } + \left( v _ { n } \right) _ { n \in \mathbb { N } }$ définie par 

$$
(u _ {n}) _ {n \in \mathbb {N}} + (v _ {n}) _ {n \in \mathbb {N}} \stackrel {d e f.} {=} (u _ {n} + _ {\mathbb {K}} v _ {n}) _ {n \in \mathbb {N}},
$$

et la multiplication de la suite $\left( u _ { n } \right) _ { n \in \mathbb { N } }$ par le scalaire $\alpha \in \mathbb { K }$ est la suite $\alpha \cdot ( u _ { n } ) _ { n \in \mathbb { N } }$ définie par 

$$
\alpha \cdot (u _ {n}) _ {n \in \mathbb {N}} \stackrel {d e f.} {=} (\alpha \times_ {\mathbb {K}} u _ {n}) _ {n \in \mathbb {N}}.
$$

Muni de ces deux lois, l 'ensemble $\mathcal { A } ( \mathbb { N } , \mathbb { K } )$ possède une structure de OC-espace vectoriel . Un vecteur est ici une suite $\left( u _ { n } \right) _ { n \in \mathbb { N } } .$ ' On écrit $( u _ { n } ) _ { n \in \mathbb { N } } \in \mathcal { A } ( \mathbb { N } , \mathbb { K } )$ Le vecteur nul est la suite de terme général nul. 

## Pourquoi parlons-nous d'espaces vectoriels et de vecteurs ?

Les vecteurs de l'espace réel à trois dimensions de la géométrie classique possèdent une structure d 'espace vectoriel sur R On note ${ \mathbb R } ^ { 3 }$ cet ensemble. De même, l'ensemble des vecteurs du plan réel de la géométrie classique est un espace vectoriel sur R On le note $\mathbb { R } ^ { 2 }$ . Ce sont là les origines de la terminologie employée ( « espaces vectoriels » et « vecteurs » ) . Les deux opérations (addition de deux vecteurs et multiplication d 'un vecteur par un scalaire) sont familières. Elles sont illustrées sur la figure 1 . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/77583e245b97d7c398b1dbf2528629dcced6762ffb77c747e2d0a21688765abd.jpg)



Fig. 1 Illustration de l'addition de deux vecteurs de $\mathbb { R } ^ { 2 }$ (dessin de gauche) et de la multiplication d'un vecteur de $\mathbb { R } ^ { 2 }$ par un scalaire (dessin de droite) .


On rappelle que deux vecteurs sont égaux s'ils ont même direction , même sens et même longueur. Ainsi deux vecteurs sont égaux si on peut passer de l 'un à l'autre par une simple translation. Bien que l'ouvrage se veuille d'une portée plus générale, nous utiliserons des illustrations graphiques dans $\mathbb { R } ^ { 2 }$ et dans $\mathbb { R } ^ { 3 }$ 

Il ne faut pas confondre les points constituant le plan réel (respectivement l'espace réel de la géométrie classique (on parle d'espaces afines et on les note respectivement $\mathcal { E } _ { 2 }$ et $\mathcal { E } _ { 3 } )$ avec les vecteurs constituant l'espace vectoriel $\mathbb { R } ^ { 2 }$ (resp . $\mathbb { R } ^ { 3 } )$ qui lui est associé. Ce sont deux entités mathématiques distinctes . L'espace afine $\mathcal { E } _ { 2 }$ (resp . $\mathcal { E } _ { 3 } )$ est un ensemble de points tandis que l'espace $\mathbb { R } ^ { 2 }$ $\mathbb { R } ^ { 3 } )$ étroit entre ces deux notions puisque le choix d'un repère d'origine 0 permet d'identifier les points aux vecteurs d 'origine O. Par exemple, en rapportant l'espace afine $\mathcal { E } _ { 3 }$ à un repère $\mathcal { R } = ( O ; \overrightarrow { O I } , \overrightarrow { O J } , \overrightarrow { O K } )$ , on peut associer à tout point $M \in \mathcal { E } _ { 3 }$ l'unique vecteur $\overrightarrow { O M } \in \mathbb { R } ^ { 3 }$ défini par : 

$$
\overrightarrow {O M} = x \cdot \overrightarrow {O I} + y \cdot \overrightarrow {O J} + z \cdot \overrightarrow {O K}
$$

où les scalaires x, y et z appartenant à IR sont appelés coordonnées du point A1 dans le repère $\mathcal { R } .$ 

## 8.1.3 Propriétés élémentaires

PROPOSITION 8.1 Soit E un K-espace vectoriel. On a: $\forall x \in E \quad 0_{K} \cdot x = 0_{E};$ $\forall \alpha \in K \quad \alpha \cdot 0_{E} = 0_{E};$ $\forall \alpha \in K \quad \forall x \in E \quad (-\alpha) \cdot x = -(\alpha \cdot x) = \alpha \cdot (-x);$ $\forall \alpha \in K \quad \forall x \in E \quad (\alpha \cdot x = 0_{E} \iff (\alpha = 0_{K} ou x = 0_{E})).$ 

Démonstration La démonstration est aisée. On s'attachera à bien comprendre le sens des opérations et notations employées. 

['.: Soit $\pmb { x } \in E .$ Montrons que ${ 0 } _ { \mathbb { K } } { \cdot } { \pmb x } = { \bf 0 } _ { E }$ . Soit $\lambda \in \mathbb { K }$ On $\mathbf { a } : \lambda { \cdot } \pmb { x } = ( 0 _ { \mathbb { K } } + _ { \mathtt { K } } \lambda ) { \cdot } \pmb { x }$ $\mathrm { O r } , ( 0 _ { \mathbb { K } } + _ { \mathbb { K } } \lambda ) \cdot { \pmb x } = 0 _ { \mathbb { K } } \cdot { \pmb x } + \lambda \cdot { \pmb x }$ . Ainsi, 

$$
\lambda \cdot \boldsymbol {x} = 0 _ {\mathbb {K}} \cdot \boldsymbol {x} + \lambda \cdot \boldsymbol {x}.
$$

E n additionnant l e vecteur $- ( \lambda \cdot { \pmb x } )$ à droite et à gauche dans cette égalité, on obtient $\mathbf { 0 } _ { E } = 0 _ { \mathbb { K } } \cdot { \pmb x } \operatorname { c a r } \lambda \cdot { \pmb x } + ( - ( \lambda \cdot { \pmb x } ) ) = \mathbf { 0 } _ { E }$ 

['.: Soit $\alpha \in \mathbb { K }$ Montrons que $\mathbf { 0 } _ { E } = \alpha \cdot \mathbf { 0 } _ { E }$ . Soit $\pmb { x } \in E .$ . On $\mathbf { a } : \alpha { \cdot } \pmb { x } = \alpha { \cdot } ( \pmb { x } + \mathbf { 0 } _ { E } )$ $\operatorname { O r } , \alpha \cdot \left( { \pmb { x } } + { \pmb { 0 } } _ { E } \right) = \alpha \cdot { \pmb { x } } + \alpha \cdot { \pmb { 0 } } _ { E }$ . On a donc : 

$$
\boldsymbol {\alpha} \cdot \boldsymbol {x} = \boldsymbol {\alpha} \cdot \boldsymbol {x} + \boldsymbol {\alpha} \cdot \mathbf {0} _ {E}.
$$

En additionnant $- ( { \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { x } } } )$ à droite et à gauche dans cette dernière égalité, on obtient $\mathbf { 0 } _ { E } = { \boldsymbol { \alpha } } \cdot \mathbf { 0 } _ { E } { \mathrm { ~ c a r ~ } } - { \left( { \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { x } } } \right) } + { \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { x } } } = \mathbf { 0 } _ { E }$ 

['.: Soient $\alpha \in \mathbb { K }$ et $\pmb { x } \in E .$ . Montrons que $( - \alpha ) \cdot x = - ( \alpha \cdot x )$ . On a : 

$$
\alpha \cdot \boldsymbol {x} + (- \alpha) \cdot \boldsymbol {x} = (\alpha + _ {\mathbb {K}} (- \alpha)) \cdot \boldsymbol {x} = 0 _ {\mathbb {K}} \cdot \boldsymbol {x}
$$

car $\alpha + _ { \kappa } \left( - \alpha \right) = 0 _ { \mathbb { K } }$ . Or, d'après la première propriété, $0 _ { \mathbb { K } } \cdot \pmb { x } = \mathbf { 0 } _ { E }$ . Ainsi, $\alpha \cdot { \pmb x } + ( - \alpha ) \cdot { \pmb x } = { \pmb 0 } _ { E }$ . Puisque le vecteur a · x admet pour symétrique le vecteur - (a · x ) , on a aussi $\alpha \cdot \pmb { x } + ( - ( \alpha \cdot \pmb { x } ) ) = \mathbf { 0 } _ { E }$ . On en déduit alors , par unicité du symétrique, que $( - \alpha ) \cdot x \ = \ - ( \alpha \cdot x )$ . Montrons maintenant que $\alpha \cdot ( - { \pmb x } ) = - ( { \alpha \cdot \pmb x } )$ . On a : 

$$
\alpha \cdot \boldsymbol {x} + \alpha \cdot (- \boldsymbol {x}) = \alpha \cdot (\boldsymbol {x} + (- \boldsymbol {x})) = \alpha \cdot \mathbf {0} _ {E}
$$

car ${ \pmb x } + ( - { \pmb x } ) = { \pmb 0 } _ { E }$ . Or, d'après la seconde propriété, ${ \boldsymbol { \alpha } } \cdot \mathbf { 0 } _ { E } = \mathbf { 0 } _ { E }$ . Ainsi , 

$$
\boldsymbol {\alpha} \cdot \boldsymbol {x} + \boldsymbol {\alpha} \cdot (- \boldsymbol {x}) = \mathbf {0} _ {E}.
$$

Par unicité d u symétrique, on en déduit que $\alpha \cdot ( - x ) = - ( \alpha \cdot x )$ 

['.: La réciproque découle directement des deux premières propriétés. Montrons l'implication. Supposons que l 'on ait l'égalité ${ \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { x } } } = \mathbf { 0 } _ { E }$ et considérons dans un premier temps le cas où $\alpha \neq 0 _ { \mathbb { K } }$ . Multiplions chacun des membres de cette égalité par $\alpha ^ { - 1 }$ (qui existe car IK est un corps) . On a : 

$$
\alpha^ {- 1} \cdot (\alpha \cdot \boldsymbol {x}) = (\alpha^ {- 1} \times_ {\mathbb {K}} \alpha) \cdot \boldsymbol {x} = 1 _ {\mathbb {K}} \cdot \boldsymbol {x} = \boldsymbol {x} \quad \text {et} \quad \alpha^ {- 1} \cdot \mathbf {0} _ {E} = \mathbf {0} _ {E}.
$$

Ainsi, de la multiplication de ${ \pmb { \alpha } } \cdot { \pmb { x } } = { \pmb { 0 } } _ { E }$ par $\alpha ^ { - 1 }$ on déduit que $\mathbf { \vec { x } } = \mathbf { 0 } _ { E }$ Supposons maintenant que x $\neq \mathbf { 0 } _ { E }$ . On a nécessairement $\alpha = 0 _ { \mathbb { K } }$ car sinon on pourrait (comme ci-dessus) multiplier ${ \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { x } } } = \mathbf { 0 } _ { E }$ par $\alpha ^ { - 1 }$ , ce qui impliquerait que $\pmb { x } = \mathbf { 0 } _ { E }$ , et serait contraire à notre hypothèse. D 

Afin d'alléger les écritures, nous convenons de l'abus suivant : pour tout sca laire a de IK et pour tout vecteur x de $E ,$ on note ax le vecteur $\alpha \cdot x$ de E. 

## 8.1.4 Combinaison linéaire

Commençons par définir la notion de famille de vecteurs d'un espace vectoriel. 

DÉFINITION 8.2 Soient I un ensemble et E un K-espace vectoriel.
✗ On appelle famille de vecteurs indexée par I toute application $i \in I \longmapsto v_i \in E.$ On la note $(v_i)_{i \in I}$ . L'ensemble de départ I est appelé ensemble des indices de la famille.
✗ Lorsque I est un ensemble fini (respectivement infini) on dit que $(v_i)_{i \in I}$ est une famille finie (resp. infinie).
✗ Soit J un sous-ensemble de I. La famille $(v_j)_{j \in J}$ est appelée une sous-famille de $(v_i)_{i \in I}$ . Réciproquement, la famille $(v_i)_{i \in I}$ est appelée une sur-famille de $(v_j)_{j \in J}$ . On note parfois $(v_j)_{j \in J} \subset (v_j)_{j \in I}$ . 

Remarquons que l'ensemble des indices d 'une famille est un ensemble quelconque. Il peut être fini (par exemple, $I = \{ 1 , \ldots , n \}$ avec $n \in \mathbb { N } ^ { * } )$ . Il peut aussi être infini (par exemple $I = \mathbb { N }$ ou encore $I = \mathbb { R } )$ . En particulier, lorsque $I = \{ 1 , \ldots , n \}$ on note parfois la famille $( v _ { i } ) _ { i \in I }$ sous la forme $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant n }$ et on la confond avec le n-uplet $( { \pmb v } _ { 1 } , \ldots , { \pmb v } _ { n } )$ de l'espace produit $E ^ { n }$ voir la définition page 3 1 1 ) . La notion de famille généralise ainsi les notions de n-uplet (cas où $I = \{ 1 , \ldots , n \} )$ et de suites (cas où $I = \mathbb { N } )$ 

Il ne faut pas confondre une famille de vecteurs de E et un ensemble de vecteurs de E. Insistons sur les diférences fondamentales entre « famille » et « ensemble ». Pour une famille, l 'ordre des éléments est pris en compte alors qu'il n'a aucune importance pour un ensemble. Par exemple, pour ${ \pmb v } _ { 1 } , { \pmb v } _ { 2 } , { \pmb v } _ { 3 }$ trois vecteurs (distincts deux-à-deux) d 'un espace vectoriel E, 

$$
\left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) \neq \left(\boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}, \boldsymbol {v} _ {1}\right) \quad \text { et } \quad \left\{\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3} \right\} = \left\{\boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}, \boldsymbol {v} _ {1} \right\}.
$$

De plus, dans une famille, deux éléments peuvent être égaux. Dans un ensemble, tous les éléments sont distincts. Par exemple, si v désigne un vecteur quelconque d'un espace E, 

$$
(\boldsymbol {v}, \boldsymbol {v}, \boldsymbol {v}) \neq (\boldsymbol {v}, \boldsymbol {v}) \neq (\boldsymbol {v}) \quad \text { et } \quad \{\boldsymbol {v}, \boldsymbol {v}, \boldsymbol {v} \} = \{\boldsymbol {v}, \boldsymbol {v} \} = \{\boldsymbol {v} \}.
$$

## Combinaison linéaire d'une famille finie

DÉFINITION 8.3 Soient E un K-espace vectoriel et $v_{1}, v_{2}, \ldots, v_{p}$ des vecteurs de E. On dit qu'un vecteur x de E est combinaison linéaire de la famille $\mathcal{F} = (v_{i})_{1 \leqslant i \leqslant p}$ s'il existe $(\alpha_{1}, \alpha_{2}, \ldots, \alpha_{p}) \in \mathbb{K}^{p}$ tel que $x = \sum_{i=1}^{p} \alpha_{i} v_{i}.$ Les scalaires $\alpha_{1}, \alpha_{2}, \ldots, \alpha_{p}$ se nomment coefficients de la combinaison linéaire. 

## Exemples

1. Tout vecteur ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ de ${ \mathbb K } ^ { 3 }$ est combinaison linéaire de la famille finie $\mathcal { F } = ( e _ { i } ) _ { 1 \leqslant i \leqslant 3 }$ où e 1 = ( 1 , 0, 0 ) , $\boldsymbol { e } _ { 2 } = ( 0 , 1 , 0 )$ et $\boldsymbol { e } _ { 3 } = ( 0 , 0 , 1 )$ ) , car 

$$
\begin{array}{r c l} \boldsymbol {x} & = & (x _ {1}, x _ {2}, x _ {3}) = (x _ {1}, 0, 0) + (0, x _ {2}, 0) + (0, 0, x _ {3}) \\ & = & x _ {1} (1, 0, 0) + x _ {2} (0, 1, 0) + x _ {3} (0, 0, 1) = x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2} + x _ {3} \boldsymbol {e} _ {3}. \end{array}
$$

Les coeficients de la combinaison linéaire sont $x _ { 1 } , x _ { 2 }$ et $x _ { 3 }$ . 

Soit $n \in \mathbb { N } .$ Tout polynôme P de $\mathbb { K } [ X ]$ qui est de degré inférieur ou égal à n est combinaison linéaire de la famille finie $\mathcal F _ { n } ~ = ~ ( X ^ { i } ) _ { 0 \leqslant i \leqslant n }$ · En efet , $P = ( a _ { 0 } , a _ { 1 } , a _ { 2 } , \ldots , a _ { n } , 0 , \ldots )$ se décompose sous la forme (voir page 227) : 

$$
P = a _ {0} 1 _ {\mathbb {K} [ X ]} + a _ {1} X + a _ {2} X ^ {2} + \ldots + a _ {n} X ^ {n}.
$$

Les coeficients de la combinaison linéaire sont $a _ { 0 } , a _ { 1 } , a _ { 2 } , \ldots , a _ { n }$ 

## Combinaison linéaire d'une famille infinie

La définition d 'une combinaison linéaire n'a été donnée que dans le cas particulier d 'une famille finie de vecteurs de E. Néanmoins, elle se généralise au cas d'une famille ${ \mathcal { F } } = \left( { \pmb { v } } _ { i } \right) _ { i \in I }$ de vecteurs de $E ,$ indexée par un ensemble infini /. 

D ÉFINITIO N 8 . 4 Soient E un OC-espace vectoriel et ${ \mathcal { F } } = \left( \boldsymbol { v } _ { i } \right) _ { i \in I }$ une famille infinie de vecteurs de E. On dit qu 'un vecteur x de E est combinaison linéaire de ${ \mathcal F } = ( { \pmb v } _ { i } ) _ { i \in { I } }$ s 'il existe un ensemble fini J inclus dans I (autrement dit, vérifiant $J \subset I$ et card $( J ) < + \infty )$ et $( \alpha _ { i } ) _ { i \in J } \in \mathbb { K } ^ { \operatorname { c a r d } ( J ) }$ tels que 

$$
\boldsymbol {x} = \sum_ {i \in J} \alpha_ {i} \boldsymbol {v} _ {i}.
$$

Les scalaires $\alpha _ { i } , i \in J _ { ; }$ , se nomment coeficients de la combinaison linéaire. 5> 

Exemple Tout polynôme de $\mathbb { K } [ X ]$ est combinaison linéaire de la famille infinie $\mathcal { F } _ { \infty } = \left( X ^ { i } \right) _ { i \in \mathbb { N } } \left( \mathrm { i c i } I = \mathbb { N } \right)$ . En efet, pour tout polynôme P appartenant à IK [X] , il existe $J \subset \mathbb { N } ,$ card $( J ) < + \infty ,$ , et $( \alpha _ { i } ) _ { i \in J } \in \mathbb { K } ^ { \operatorname { c a r d } ( J ) }$ tels que 

$$
P = \sum_ {i \in J} \alpha_ {i} X ^ {i}.
$$

Ici, J désigne l'ensemble des entiers $j$ pour lesquels le coeficient de rang $j$ du polynôme $P$ est non nul. Bien évidemment , le sous-ensemble fini $J$ et les coeficients $\alpha _ { i } , i \in J$ , dépendent du polynôme P. À titre d'exemple, prenons les deux polynômes réels $P = - X + 1 2 X ^ { 1 7 }$ et $Q = { \sqrt { 3 } } + X ^ { 3 }$ . Pour $P ,$ on peut prendre $J = \{ 1 , 1 7 \}$ et $\alpha _ { 1 } = - 1 , \alpha _ { 1 7 } = 1 2$ puisque 

$$
P = \sum_ {i \in \{1, 1 7 \}} \alpha_ {i} X ^ {i} = \alpha_ {1} X + \alpha_ {1 7} X ^ {1 7} = - X + 1 2 X ^ {1 7}.
$$

Pour $Q ,$ , on peut prendre $J ^ { \prime } = \{ 0 , 3 \}$ et $\alpha _ { 0 } ^ { \prime } = \sqrt { 3 } , \alpha _ { 3 } ^ { \prime } = 1$ puisque 

$$
Q = \sum_ {i \in \{0, 3 \}} \alpha_ {i} ^ {\prime} X ^ {i} = \alpha_ {0} ^ {\prime} + \alpha_ {3} ^ {\prime} X ^ {3} = \sqrt {3} + X ^ {3}.
$$

## Remarques

1 . Qu'une famille soit finie ou infinie, une combinaison linéaire de cette famille est, par définition, toujours une somme finie de vecteurs 

2. Tout vecteur extrait d 'une famille est lui-même combinaison linéaire de cette famille. Par exemple, étant donnée la famille finie $\mathcal { F } = ( \pmb { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ avec $p \in \mathbb { N } ^ { * }$ pour tout $\ell \in \{ 1 , \ldots , p \}$ , le vecteur $\pmb { v } \ell$ peut s'écrire comme une combinaison linéaire de $\mathcal { F } = ( \pmb { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ puisque 

$$
\boldsymbol {v} _ {\ell} = \sum_ {i = 1} ^ {p} \alpha_ {i} \boldsymbol {v} _ {i} \quad \text {avec} \quad \left\{ \begin{array}{l l} \alpha_ {\ell} = 1 \\ \forall i \in \{1, \ldots , p \} \setminus \{\ell \} & \alpha_ {i} = 0 \end{array} \right..
$$

3. Remarquons que le vecteur $\mathbf { 0 } _ { E }$ peut s'écrire comme une combinaison linéaire de n'importe quelle famille de vecteurs $\left( \pmb { v } _ { i } \right) _ { i \in I }$ avec I u n ensemble fini o u infini. Il sufit de prendre tous les coeficients de la combinaison linéaire égaux à Ooc . 

## 8.2 Structure de sous-espace vectoriel

## 8.2.1 Définition d'un sous-espace vectoriel

En pratique, les espaces vectoriels donnés en exemple au paragraphe 8 . 1 .2 sont peu utilisés car trop généraux. Par exemple, l'espace $\mathbb { K } [ X ]$ des polynômes de degré quelconque ou encore l'espace des suites à valeurs dans C sont des espaces bien trop vastes . Dans la pratique, on est amené à efectuer les calculs en ne manipulant que certains vecteurs de l 'espace vectoriel considéré (bien que les calculs soient autorisés pour tous les éléments de l 'espace) . 

C 'est le cas lorsqu'on décide de ne travailler qu'avec les polynômes de degré au plus égal à $n ,$ c'est-à-dire avec l 'ensemble 

$$
\mathbb {K} _ {n} [ X ] \stackrel {{d e f.}} {{=}} \left\{P \in \mathbb {K} [ X ] \mid \deg (P) \leqslant n \right\}
$$

où $n \in \mathbb { N } .$ . Remarquons que l'ensemble $\mathbb { K } _ { n } [ X ]$ ainsi défini contient le polynôme nul puisqu'il a été convenu que $\mathrm { d e g } ( 0 _ { \mathbb { K } [ X ] } ) = - \infty$ . On constate que si $P$ et $Q$ sont deux éléments du sous-ensemble $\dot { \mathbb { K } _ { n } } [ X ]$ alors $P + Q$ est un élément de ce même sous-ensemble $\mathbb { K } _ { n } [ X ]$ et si $\alpha \in \mathbb { K }$ alors $\alpha P$ est encore un élément de $\mathbb { K } _ { n } [ X ]$ . De manière plus générale, on constate que toute combinaison linéaire d 'éléments de $\mathbb { K } _ { n } [ X ]$ est encore un élément de $\mathbb { K } _ { n } [ X ]$ . Ainsi, bien que les calculs (loi interne et loi externe) soient définis initialement sur l 'espace $\mathbb { K } [ X ]$ englobant le sous-ensemble $\mathbb { K } _ { n } [ X ]$ , le résultat d 'un calcul portant sur n 'importe quel élément du sous-ensemble $\mathbb { K } _ { n } [ X ]$ reste dans $\mathbb { K } _ { n } [ X ]$ . En ce sens , on dit que $\mathbb { K } _ { n } [ X ]$ est un sous-espace vectoriel du OC-espace $\mathbb { K } [ X ]$ 

C 'est encore le cas lorsque l'on s 'intéresse à l'ensemble des suites à valeurs complexes $( u _ { n } ) _ { n \in \mathbb { N } }$ satisfaisant à la relation de double récurrence (on parle alors de suites de Fibonacci généralisées) : 

$$
\forall n \in \mathbb {N} u _ {n + 2} + p u _ {n + 1} + q u _ {n} = 0\tag{1}
$$

où $( p , q ) \in \mathbb { C } \times \mathbb { C }$ . Par exemple, la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ vérifiant 

$$
\left\{ \begin{array}{l l} u _ {0} = 0, & u _ {1} = 1, \\ \forall n \in \mathbb {N} & u _ {n + 2} = u _ {n + 1} + u _ {n}, \end{array} \right.
$$

qualifiée de suite de $F i b o n a c c i ^ { ( 6 ) }$ , vous est peut-être familière puisqu 'elle a été popularisée par le film Da Vinci Code avec Tom Hanks et la ravissante Audrey Tautou, film policier adapté du roman éponyme de Dan Brown. Ses premiers termes sont les entiers 0, 1 , 1 , 2, 3, 5, 8, 1 3 , 2 1 , 34, etc. Ces derniers sont d'ailleurs qualifiés de nombres de Fibonacci. Citons aussi les nombres de Lu-${ c a s } ^ { ( 7 ) }$ (les entiers 2, 1 , 3 , 4, 7, 1 1 , 1 8, 29, 47, etc) correspondant à la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ vérifiant 

$$
\left\{ \begin{array}{l l} u _ {0} = 2, & u _ {1} = 1, \\ \forall n \in \mathbb {N} & u _ {n + 2} = u _ {n + 1} + u _ {n}, \end{array} \right.
$$

ou encore les nombres de ${ P e l l } ^ { ( 8 ) }$ (les entiers 0 , 1 , 2 , 5 , 1 2 , 29, 70 , etc) correspondant à la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ vérifiant 

$$
\left\{ \begin{array}{l l} u _ {0} = 0, & u _ {1} = 1, \\ \forall n \in \mathbb {N} & u _ {n + 2} = 2 u _ {n + 1} + u _ {n}. \end{array} \right.
$$

Fixons les deux complexes p et q et désignons par Fp, $F _ { p , q }$ l'ensemble des suites complexes vérifiant la relation de double récurrence ( 1 ) . L'ensemble $F _ { p , q }$ constitue un sous-ensemble du C-espace vectoriel $\mathcal { A } ( \mathbb { N } , \mathbb { C } )$ . Il est non vide puisqu 'i contient (au moins) la suite nulle. c9J De plus , si deux suites $( u _ { n } ) _ { n \in \mathbb { N } }$ et $( v _ { n } ) _ { n \in \mathbb { N } }$ satisfont à la relation de double récurrence ( 1 ) , il en est de même pour toute suite de la forme $( \alpha u _ { n } + \beta v _ { n } ) _ { n \in \mathbb { N } }$ avec a et $\beta$ dans C puisque, pour tout $n \in \mathbb { N } ,$ 

$$
\begin{array}{r l} & {(\alpha u _ {n + 2} + \beta v _ {n + 2}) + p (\alpha u _ {n + 1} + \beta v _ {n + 1}) + q (\alpha u _ {n} + \beta v _ {n})} \\ & {= \alpha (\underbrace {u _ {n + 2} + p u _ {n + 1} + q u _ {n}} _ {= 0 \mathrm{car} (u _ {n}) _ {n \in \mathbb {N}} \in F _ {p, q}}) + \beta (\underbrace {v _ {n + 2} + p v _ {n + 1} + q v _ {n}} _ {= 0 \mathrm{car} (v _ {n}) _ {n \in \mathbb {N}} \in F _ {p, q}}) = 0.} \end{array}
$$

Ainsi, $F _ { p , q } \neq \emptyset$ e t $\alpha ( u _ { n } ) _ { n \in \mathbb { N } } + \beta ( v _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ pour tous $( u _ { n } ) _ { n \in \mathbb { N } } , \ ( v _ { n } ) _ { n \in \mathbb { N } }$ dans $F _ { p , q } \in \mathfrak { c } , \beta$ dans C. Pour ces raisons, on dit que l'ensemble $F _ { p , q }$ forme un sous-espace vectoriel du C-espace $A ( \mathbb { N } , \mathbb { C } )$ 

La notion de sous-espace vectoriel se généralise au cas d'un espace vectoriel quelconque. 

DÉFINITION 8 . 5 Soient E un OC-espace vectoriel et F une partie de E . On dit que F est un sous-espace vectoriel'0J de E si F est non vide et si 

$$
\forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall \boldsymbol {x} \in F \quad \forall \boldsymbol {y} \in F \quad \alpha \boldsymbol {x} + \beta \boldsymbol {y} \in F.
$$

On vérifie facilement les points suivants. 

1. Si un ensemble est un sous-espace vectoriel de E alors il contient nécessairement le vecteur $\mathbf { 0 } _ { E }$ 

2 . Les deux ensembles $\left\{ \mathbf { 0 } _ { E } \right\}$ et E constituent deux sous-espaces vectoriels de E, appelés sous-espaces triviaux. 

3. Si G est un sous-espace de F et F un sous-espace de E alors G est aussi un sous-espace de E. 

4<sub>.</sub> Si F est un sous-espace de E alors le complémentaire de F dans E n'est pas un sous-espace de E. Il sufit de remarquer que $\mathbf { 0 } _ { E } \notin \complement _ { E } \left( F \right)$ 

## Héritage de la structure de OC-espace vectoriel

Dire que F est un sous-espace vectoriel de E signifie que F est lui-même un OC-espace vectoriel. La loi interne sur F est la restriction à $F \times F$ de la loi interne + et la loi externe est la restriction à $\mathbb { K } \times F$ de la loi externe . On dit alors que F hérite de la structure de OC-espace vectoriel de E. 

Ainsi, pour montrer qu'un ensemble est un OC-espace vectoriel, il est souvent plus rapide de vérifier que l'ensemble en question est un sous-espace vectoriel d'un OC-espace l'englobant. 

## Exemples

1 . Soient E un OC-espace diférent de $\{ \mathbf { 0 } _ { E } \}$ et u un vecteur de E. L'ensemble 

$$
\mathbb {K} \boldsymbol {u} \stackrel {{d e f.}} {{=}} \left\{\boldsymbol {x} \in E \mid \exists \alpha \in \mathbb {K} \right. \left. \boldsymbol {x} = \alpha \boldsymbol {u} \right\} = \left\{\alpha \boldsymbol {u} \mid \alpha \in \mathbb {K} \right\}
$$

est un sous-espace vectoriel de E. Si $\pmb { u } = \mathbf { 0 } _ { E }$ alors OCu est le sous-espace tri vial $\{ \mathbf { 0 } _ { E } \}$ · Si $\pmb { u } \neq \mathbf { 0 } _ { E }$ alors OCu est appelé droite vectorielle engendrée par le vecteur u. 

2 . Soit $E = \mathbb { R }$ et $F = ] 0 , 1 [ .$ . Il est facile de vérifier que F n 'est pas un sousespace de E. Par exemple pour les éléments $x = 1 / 2 \in F$ et $y = 3 / 4 \in F _ { \mathrm { : } }$ , on a $x + y = 1 / 2 + 3 / 4 = 5 / 4 \notin F .$ . Plus généralement, on peut vérifier que les seuls sous-espaces du OC-espace vectoriel OC sont {O} et OC. 

3 . Les trois parties $F _ { 1 } , F _ { 2 } , F _ { 3 }$ définies ci-dessous sont des sous-espaces vecto-. 1 ( 1 1 ) d ! ' ne s e espace ${ \mathbb K } ^ { 3 }$ : 

$$
F _ {1} = \{0 \} \times \mathbb {K} \times \mathbb {K} = \left\{\left(0, x _ {2}, x _ {3}\right) \in \mathbb {K} ^ {3} \mid x _ {2} \in \mathbb {K}, x _ {3} \in \mathbb {K} \right\},
$$

$$
F _ {2} = \mathbb {K} \times \{0 \} \times \mathbb {K} = \left\{\left(x _ {1}, 0, x _ {3}\right) \in \mathbb {K} ^ {3} \mid x _ {1} \in \mathbb {K}, x _ {3} \in \mathbb {K} \right\},
$$

$$
F _ {3} = \mathbb {K} \times \mathbb {K} \times \{0 \} = \left\{\left(x _ {1}, x _ {2}, 0\right) \in \mathbb {K} ^ {3} \mid x _ {1} \in \mathbb {K}, x _ {2} \in \mathbb {K} \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/14f0c7d159c20c9ad9ba740aeb2cb3974fe2f91c968146cae0149b7b94834e75.jpg)



Fig. 2 Représentation de trois sous-espaces de $\mathbb { R } ^ { 3 } - F _ { 1 } = \{ 0 \} \times$ $\mathbb { R } \times \mathbb { R }$ (à gauche) , $F _ { 2 } = \mathbb { R } \times \{ 0 \} \times \mathbb { R }$ (au centre) , $F _ { 3 } = \mathbb { R } \times \mathbb { R } \times \{ 0 \}$ (à droite) .


EXERCICE 1 

$$
F = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3} \mid - x _ {1} - x _ {2} + x _ {3} = 0 \right\}
$$

$$
\mathbb {R} ^ {3}
$$

2 - Montrer que $G = \left\{ ( x _ { 1 } , x _ { 2 } , x _ { 1 } + x _ { 2 } , 2 x _ { 1 } + x _ { 2 } ) \in \mathbb { R } ^ { 4 } \mid x _ { 1 } \in \mathbb { R } , x _ { 2 } \in \mathbb { R } \right\}$ est un sous-espace vectoriel de $\mathbb { R } ^ { 4 }$ 

## 8.2.2 Intersection d'une famille de sous-espaces vectoriels

On appelle famille de sous-ensembles de $E$ toute application $i \in I \longmapsto F _ { i } \in { \mathcal { P } } ( E )$ Elle se note $( F _ { i } ) _ { i \in I }$ 

PROPOSITION 8 . 2 Soient E un OC-espace vectoriel et $( F _ { i } ) _ { i \in I }$ une famille $( \hbar -$ nie ou infinie) de sous- espaces vectoriels de E . L 'ensemble $\bigcap _ { i \in I } F _ { i }$ est un sous- espace vectoriel de E . 

Démonstration Puisque $\mathbf { 0 } _ { E }$ appartient à chacun des sous-espaces vectoriels $F _ { i } , i \in I ,$ il appartient aussi à leur intersection , ce qui prouve que l'ensemble $\cap _ { i \in I } F _ { i }$ est non vide. Si X et y sont deux vecteurs de $\cap _ { i \in I } F _ { i }$ alors , pour tout $i \in I ,$ , x et $\pmb { y }$ appartiennent à $F _ { i }$ et , pour tous $\alpha , \beta \in \mathbb { K }$ , le vecteur $\alpha \pm \beta \pmb { y }$ appartient aussi à $F _ { i }$ (puisque $F _ { i }$ est un sous-espace de E) . Le vecteur $\alpha { \pmb x } + \beta { \pmb y }$ appartient donc ${ \dot { \hat { \mathbf { a } } } } \bigcap _ { i \in I } F _ { i }$ D 

Remarquons que deux sous-espaces vectoriels $F$ et G d'un même OC-espace E ne sont j amais disj oints car $\mathbf { 0 } _ { E } \in F \cap G$ 

## Exemples

1. Soient $F _ { 1 } = \{ 0 \} \times \mathbb { R } \times \mathbb { R }$ et $F _ { 3 } = \mathbb { R } \times \mathbb { R } \times \{ 0 \}$ deux sous-espaces de ${ \mathbb { R } } ^ { 3 }$ . Soit ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ un vecteur de ${ \mathbb R } ^ { 3 }$ . Supposons que $\pmb { x } \in F _ { 1 } \cap F _ { 3 }$ . De ${ \pmb x } \in { \cal F } _ { 1 }$ il vient $x _ { 1 } = 0$ et de ${ \pmb x } \in F _ { 3 }$ il vient $x _ { 3 } = 0 _ { ; }$ , d'où ${ \pmb x } = ( 0 , x _ { 2 } , 0 )$ . Ainsi , 

$$
F _ {1} \cap F _ {3} = \left\{\left(0, x _ {2}, 0\right) \in \mathbb {R} ^ {3} \mid x _ {2} \in \mathbb {R} \right\} = \{0 \} \times \mathbb {R} \times \{0 \}
$$

ou encore, puisque $( 0 , x _ { 2 } , 0 ) = x _ { 2 } ( 0 , 1 , 0 )$ ， 

$$
F _ {1} \cap F _ {3} = \mathbb {R} e _ {2} \text {   avec   } e _ {2} = (0, 1, 0).
$$

2. Soient $F$ et $G$ les sous-ensembles du JR-espace vectoriel $\mathcal { A } ( \mathbb { R } , \mathbb { R } )$ , constitués des applications respectivement paires et impaires : 

$$
\begin{array}{l} F = \big \{f \in \mathcal {A} \big (\mathbb {R}, \mathbb {R} \big) | \forall x \in \mathbb {R} f (x) = f (- x) \big \}, \\ G = \big \{f \in \mathcal {A} \big (\mathbb {R}, \mathbb {R} \big) | \forall x \in \mathbb {R} f (- x) = - f (x) \big \}. \end{array}
$$

On vérifie facilement que $F$ et G sont deux sous-espaces de $\mathcal { A } ( \mathbb { R } , \mathbb { R } )$ . Soit $f \in F \cap G$ . D 'une part, puisque $f \in F , f ( x ) = f ( - x )$ pour tout $x \in \mathbb { R } . { \mathrm { D } } ^ { \mathrm { 3 a u t r e } }$ part, puisque $f \in G , f ( x ) = - f ( - x )$ pour tout $x \in \mathbb { R }$ O n en déduit : 

$$
\forall x \in \mathbb {R} f (x) + f (x) = f (- x) - f (- x),
$$

d'où $f ( x ) = 0$ pour tout $x \in \mathbb { R } ; f$ est donc l'application nulle. Ainsi , 

$$
F \cap G = \left\{x \in \mathbb {R} \longmapsto 0 \in \mathbb {R} \right\}.
$$

Contrairement à l'intersection , l'union d'une famille (finie ou infinie) de sous-espaces vectoriels· de $E { \mathrm { ~ n } } { \mathrm { { e s t } } }$ pas nécessairement un sous-espace vectoriel de $E .$ . Par exemple, considérons les deux sous-espaces $F _ { 1 }$ et $F _ { 2 }$ de l'espace produit $\mathbb { R } ^ { 2 }$ définis par 

$$
\begin{array}{r c l} F _ {1} & = & \mathbb {R} \times \{0 \} = \{(x _ {1}, 0) \in \mathbb {R} ^ {2} \mid x _ {1} \in \mathbb {R} \}, \\ F _ {2} & = & \{0 \} \times \mathbb {R} = \{(0, x _ {2}) \in \mathbb {R} ^ {2} \mid x _ {2} \in \mathbb {R} \}. \end{array}
$$

L'ensemble $F _ { 1 } \cup F _ { 2 }$ n'est pas un sous-espace de $\mathbb { R } ^ { 2 }$ puisque $( 1 , 0 ) \in \ F _ { 1 }$ $( 0 , 1 ) \in F _ { 2 }$ et $( 1 , 0 ) + ( 0 , 1 ) = ( 1 , 1 ) \not \in { \cal F } _ { 1 } \cup { \cal F } _ { 2 }$ 

## 8.2.3 Sous-espace engendré par une famille finie

Définissons à présent la notion de sous-espace engendré par une famille de vecteurs. Limitons-nous dans un premier temps au cas d'une famille finie $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ de vecteurs d'un OC:-espace E. Remarquons que si x et $_ { \boldsymbol { \mathsf { \mathbf { \mathit { \mathbf { \delta \mathit } } } } } } \mathbf  \mathbf { \mathbf { \mathbf { \mathit { \mathbf { \varepsilon } } } } } \mathbf { \mathbf { \mathbf { \mathbf { \mathit { \varepsilon } } } } } \mathbf { \mathbf { \mathbf { \mathbf { \mathit { \mathbf { \varepsilon } } } } } } \mathbf { \mathbf { \mathbf { \mathbf { \mathit { \varepsilon } } } } } \mathbf  \mathbf { \mathbf { \mathbf { \mathit { \varepsilon } } } } \mathbf { \mathbf { \mathbf { \mathbf { \varepsilon } } } } \mathbf { \mathbf { \mathbf { \mathbf { \varepsilon } } } } \mathbf { \mathbf { \mathbf { \Xi } } } \mathbf { \mathbf { \mathbf { \Xi } } } \mathbf { \mathbf { \mathbf { \Xi } } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \mathbf { \Xi } } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi \Xi } \mathbf { \Xi } \mathbf { \Xi } \mathbf { \Xi \Xi } \mathbf \mathbf { \Xi } \mathbf { \Xi } \mathbf \Xi \Xi \mathbf { \Xi } \mathbf { \Xi } \mathbf \Xi \Xi \mathbf { \Xi } \mathbf \Xi \Xi \mathbf { \Xi } \mathbf \Xi \Xi \mathbf { \Xi } \mathbf \Xi \Xi \mathbf \Xi \Xi \Xi \Xi \mathbf { } \mathbf \Xi \Xi \mathbf \Xi \Xi \Xi \mathbf \Xi \Xi \Xi \Xi \mathbf \Xi \Xi \mathbf \Xi \Xi \mathbf \Xi \Xi \Xi$ deux vecteurs de E sont combinaison linéaire de $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ alors tout vecteur de la forme $\alpha \pm \beta \pmb { y }$ avec a: et $\beta$ appartenant à $\mathbb { K } ,$ est aussi combinaison linéaire de $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ · En efet , x étant combinaison linéaire de $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m } ,$ 

$$
\exists (\alpha_ {1}, \dots , \alpha_ {m}) \in \mathbb {K} ^ {m} \quad \boldsymbol {x} = \alpha_ {1} \boldsymbol {v} _ {1} + \dots + \alpha_ {m} \boldsymbol {v} _ {m},
$$

et $\pmb { y }$ étant combinaison linéaire de $\begin{array} { r } { \big ( \pmb { v } _ { i } \big ) _ { 1 \leqslant i \leqslant m } , } \end{array}$ 

$$
\exists (\beta_ {1}, \dots , \beta_ {m}) \in \mathbb {K} ^ {m} \quad \boldsymbol {y} = \beta_ {1} \boldsymbol {v} _ {1} + \dots + \beta_ {m} \boldsymbol {v} _ {m}.
$$

On obtient alors : 

$$
\begin{array}{r c l} \alpha \boldsymbol {x} + \beta \boldsymbol {y} & = & \alpha (\alpha_ {1} \boldsymbol {v} _ {1} + \ldots + \alpha_ {m} \boldsymbol {v} _ {m}) + \beta (\beta_ {1} \boldsymbol {v} _ {1} + \ldots + \beta_ {m} \boldsymbol {v} _ {m}) \\ & = & (\alpha \alpha_ {1} + \beta \beta_ {1}) \boldsymbol {v} _ {1} + \ldots + (\alpha \alpha_ {m} + \beta \beta_ {m}) \boldsymbol {v} _ {m} \end{array}
$$

avec $\alpha \alpha _ { i } + \beta \beta _ { i } \in \mathbb { K } , 1 \leqslant i \leqslant m$ . Le vecteur a:x $+ \beta \pmb { y }$ s'écrit bien comme une combinaison linéaire de la famille $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ · Rappelons que le vecteur nul est combinaison linéaire de n'importe quell<sup>�</sup> famille de vecteurs. Ainsi, l'ensemble des combinaisons linéaires de la famille $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ est non vide (il contient le vecteur nul) et il possède une structure de soiÎs�space vectoriel de l'espace E. La définition suivante a alors un sens. 

DÉFINITION 8 . 6 Soient E un OC: - espace vectoriel et $\mathcal { F } = ( \pmb { v } _ { i } ) _ { 1 \leqslant i \leqslant m }$ une $f a -$ mille finie de vecteurs de E . On appelle sous-espace engendré par $\mathcal { F }$ et on note Vect $( \mathcal { F } )$ ou Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ l 'ensemble des combinaisons linéaires des vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ . Autrement $d i t ,$ 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}\right) \stackrel {{d e f.}} {{=}} \left\{\alpha_ {1} \boldsymbol {v} _ {1} + \dots + \alpha_ {m} \boldsymbol {v} _ {m} \mid \left(\alpha_ {1}, \dots , \alpha_ {m}\right) \in \mathbb {K} ^ {m} \right\}.
$$

Inversement, la famille $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ est dite génératrice du sous- espace vectoriel Vect $\big ( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \big )$ de $E .$ 

Le sous-espace Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ est donc constitué par les vecteurs de E qu <sub>s</sub>e décomposent suivant les vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ · En d'autres termes , dire que x appartient à Vect $( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } )$ signifie qu 'il existe $( \alpha _ { 1 } , \ldots , \alpha _ { m } ) \in \mathbb { K } ^ { m }$ tel que 

$$
\pmb {x} = \alpha_ {1} \pmb {v} _ {1} + \dots + \alpha_ {m} \pmb {v} _ {m}.
$$

tt d <sup>'</sup> . ' c <sup>'</sup> Remarquons que ce e ecompos1tion n est pas iorcement $\mathrm { u n i q u e } ^ { ( 1 2 ) }$ et que Vect $\big ( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \big )$ est un sous-espace a priori distinct de l'espace E. ( l a ) 

## Exemples

1 . On a : Vect $( { \bf 0 } _ { E } ) = \left\{ { \bf 0 } _ { E } \right\}$ 

2 . Si u est u n vecteur d 'un OC-espace vectoriel E alors 

$$
\operatorname{Vect} (\boldsymbol {u}) = \{\alpha \boldsymbol {u} \mid \alpha \in \mathbb {K} \} = \mathbb {K} \boldsymbol {u}.
$$

On retrouve que Vect $( { \bf 0 } _ { E } ) = \left\{ { \bf 0 } _ { E } \right\}$ (cas où $\pmb { u } = \mathbf { 0 } _ { E } )$ et si $\pmb { u } \neq \mathbf { 0 } _ { E }$ alors Vect (u) est la droite vectorielle engendrée par u. Nous en donnons quelques illustrations dans l'espace ${ \mathbb R } ^ { 3 }$ sur la figure 3 . 

3. Considérons à présent deux vecteurs u, v d e l 'espace E. On a : 

$$
\operatorname{Vect} (\boldsymbol {u}, \boldsymbol {v}) = \{\alpha \boldsymbol {u} + \beta \boldsymbol {v} | \alpha \in \mathbb {K}, \beta \in \mathbb {K} \}.
$$

En particulier, si les deux vecteurs u et v sont tels que $u \neq$ "(V et $v \neq$ "fU pour tout $\gamma \in \mathbb { K }$ alors Vect $( { \pmb u } , { \pmb v } )$ est appelé plan vectoriel (voir la fig. 3 pour quelques illustrations dans l'espace $\mathbb { R } ^ { 3 } )$ 

## Remarques

1. Les vecteurs générateurs d'un sous-espace sont eux-mêmes des éléments de ce sous-espace. Par conséquent , si parmi les vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ , un vecteur est non nul alors Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ est nécessairement non réduit au vecteur nul. Insistons sur le point suivant . Le corps OC étant IR ou <C , il y a une infinité d'éléments dans lK. Par conséquent, tout sous-espace vectoriel d'un OC-espace non réduit au vecteur nul possède une infinité de vecteurs. En particulier, le sous-espace Vect $( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } )$ ne déroge pas à la règle. Il possède une infinité de vecteurs (à la condition, bien sûr, qu'au moins un des vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ soit non nul) , et ce bien que la famille génératrice $\mathcal { F } = ( \pmb { v } _ { i } ) _ { 1 \leqslant i \leqslant m }$ ne possède qu'un nombre fini de vecteurs. 

2. Soient $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ des vecteurs d'un OC-espace vectoriel E. On a : 

$$
\forall \boldsymbol {w} \in E \quad \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}\right) \subset \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}, \boldsymbol {w}\right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/2930713a5f89ea0ab02c8fbeb7c2afac7393130edff3485bff4f0c61340e533c.jpg)



Fig. 3 Sur les trois dessins supérieurs sont représentés par des droites en gras des sous-espaces Vect (u) de ${ \mathbb R } ^ { 3 }$ . Les dessins infé- rieurs représentent (en grisé) des sous-espaces Vect $( { \pmb u } , { \pmb v } )$ de ${ \mathbb R } ^ { 3 }$


puisque $\alpha _ { 1 } \pmb { v } _ { 1 } + . . . + \alpha _ { m } \pmb { v } _ { m } = \alpha _ { 1 } \pmb { v } _ { 1 } + . . . + \alpha _ { m } \pmb { v } _ { m } + 0 \pmb { w }$ pour tout $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { m } )$ appartenant à $\mathbb { K } ^ { m }$ . De plus, pour tout $\pmb { w } \in E$ le sous-espace Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ constitue lui-même un sous-espace vectoriel de Vect $( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } , \pmb { w } )$ 

3 . Soient u et V deux vecteurs d'un OC-espace E. Pour tout $( \lambda , \mu ) \ \in \ \mathbb { K } ^ { 2 }$ Vect $( \lambda \pmb { u } + \mu \pmb { v } )$ constitue un sous-espace de Vect $( { \pmb u } , { \pmb v } )$ . En particulier, en pre nant $\lambda = 1$ et $\mu = 0$ respectivement $\lambda = 0$ et $\mu = 1 )$ le sous-espace Vect u (resp . le sous-espace Vect (v) ) constitue un sous-espace de Vect $( { \pmb u } , { \pmb v } )$ 

## 8.2.4 Propriétés

Les propriétés que nous énonçons dans cette partie seront à l 'origine de la méthode des « zéros échelonnés » présentée au paragraphe 8.4.4 en page 345. 

P ROPOSITION 8 . 3 Soient E un OC- espace vectoriel et $\pmb { v } _ { 1 } , \ \ldots , \ \pmb { v } _ { m }$ des vecteurs de E . Pour toute permutation cr de l 'ensemble $\{ 1 , 2 , \ldots , m \}$ 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {\sigma (1)}, \dots , \boldsymbol {v} _ {\sigma (m)}\right).
$$

Autrement dit, le sous-espace engendré par une famille de vecteurs est in-(14) changé lorsqu 'on modifie [ 'ordre des vecteurs de la famille. 

Démonstration Cette propriété se déduit du fait que l'ordre des termes est sans influence dans une combinaison linéaire (l'addition de vecteurs est associative et commutative) . D 

Remarque Puisque le sous-espace engendré par une famille $\left( \pmb { v } _ { i } \right) _ { 1 \leqslant i \leqslant m }$ de vecteurs est inchangé lorsqu'on modifie l'ordre des vecteurs de la fa<sup>�</sup>i<sup>l</sup>e, on dit aussi que les vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ (sans nécessairement en préciser l'ordre) sont générateurs de Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ ou encore que la partie $\left\{ \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right\}$ est génératrice de Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ 

PROPOSITION 8.4 Soient E un K-espace vectoriel et $v_{1},\ldots,v_{m},v_{m+1}$ des vecteurs de E. Si le vecteur $v_{m+1}$ est combinaison linéaire des m autres vecteurs $v_{1},\ldots,v_{m}$ alors
Vect $(v_{1},\ldots,v_{m},v_{m+1})=\text{Vect}(v_{1},\ldots,v_{m})$ .
Autrement dit, l'espace vectoriel engendré par une famille de vecteurs est inchangé lorsqu'on augmente cette famille d'une combinaison linéaire de ses vecteurs.
En particulier, Vect $(v_{1},\ldots,v_{m},0_{E})=\text{Vect}(v_{1},\ldots,v_{m})$ . 

Démonstration Montrons l'égalité (ensembliste) Vect $( v _ { 1 } , \ldots , v _ { m } , v _ { m + 1 } ) =$ Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ · Il est clair que l'inclusion 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}\right) \subset \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}, \boldsymbol {v} _ {m + 1}\right)
$$

est vérifiée ( cf. la deuxième remarque du paragraphe 8.2.3, page 323) . Inversement, considérons x dans Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } , \pmb { v } _ { m + 1 } \right)$ et montrons que x appartient à Vect $\big ( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \big )$ · Supposer x dans Vect $( v _ { 1 } , \ldots , v _ { m } , v _ { m + 1 } )$ signifie qu 'il existe $( \alpha _ { 1 } , \ldots , \alpha _ { m } , \alpha _ { m + 1 } ) \in \mathbb { K } ^ { m + 1 }$ tel que 

$$
\pmb {x} = \alpha_ {1} \pmb {v} _ {1} + \dots + \alpha_ {m} \pmb {v} _ {m} + \alpha_ {m + 1} \pmb {v} _ {m + 1}.
$$

$^ { \mathrm { O r } , }$ par hypothèse, $v _ { m + 1 }$ est combinaison linéaire des vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { m }$ · Il existe donc $( \beta _ { 1 } , \ldots , \beta _ { m } ) \in \mathbb { K } ^ { m }$ tel que $\pmb { v } _ { m + 1 } = \beta _ { 1 } \pmb { v } _ { 1 } + . . . + \beta _ { m } \pmb { v } _ { m }$ . On en déduit que 

$$
\pmb {x} = (\alpha_ {1} + \alpha_ {m + 1} \beta_ {1}) \pmb {v} _ {1} + \ldots + (\alpha_ {m} + \alpha_ {m + 1} \beta_ {m}) \pmb {v} _ {m}
$$

avec $\alpha _ { i } + \alpha _ { m + 1 } \beta _ { i } \in \mathbb { K }$ pour tout $i \in \{ 1 , \ldots , m \}$ , ce qui montre l'existence de $( \gamma _ { 1 } , \ldots , \gamma _ { m } ) \in \mathbb { K } ^ { m }$ (prendre $\gamma _ { i } = \alpha _ { i } + \alpha _ { m + 1 } \beta _ { i }$ pour tout $i \in \{ 1 , \ldots , m \} )$ tel que 

$$
\boldsymbol {x} = \gamma_ {1} \boldsymbol {v} _ {1} + \dots + \gamma_ {m} \boldsymbol {v} _ {m},
$$

autrement dit que x E Vect $\left( \pmb { v } _ { 1 } , \dots , \pmb { v } _ { m } \right)$ · On ·a donc montré l 'inclusion 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}, \boldsymbol {v} _ {m + 1}\right) \subset \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}\right).
$$

$$
\text { Finalement,   on   a:   } \operatorname{Vect} (\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}, \boldsymbol {v} _ {m + 1}) = \operatorname{Vect} (\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {m}).
$$

L a deuxième propriété est un cas particulier de la première. Elle se déduit du fait que le vecteur nul peut s 'écrire comme une combinaison linéaire de n 'importe quelle famille de vecteurs (voir page 3 1 7) . D 

On déduit facilement de la proposition précédente le corollaire suivant (la dé monstration est aisée. Sa rédaction est laissée en exercice) : 

COROLLAIRE 8 . 1 )( On ne modifie pas l 'espace engendré par une famille de vecteurs lorsqu 'on multiplie un des vecteurs par un scalaire non nul. 

)( On ne modifie pas l 'espace engendré par une famille de vecteurs lorsqu 'on additionne à un des vecteurs une combinaison linéaire des autres (et unique ment des autres) vecteurs. 

Exemple Considérons dans $\mathbb { R } ^ { 4 }$ les vecteurs $\pmb { v } _ { 1 } = ( 1 , 1 , 0 , - 1 ) , \pmb { v } _ { 2 } = ( 1 , 2 , 1 , 0 )$ et $\pmb { v } _ { 3 } = ( 3 , 5 , 2 , - 1 )$ . On a $\boldsymbol { v } _ { 3 } = \boldsymbol { v } _ { 1 } + 2 \boldsymbol { v } _ { 2 }$ . Le vecteur V3 est ainsi combinaison linéaire des deux vecteurs ${ \pmb v } _ { 1 }$ et ${ \pmb v } _ { 2 }$ . En utilisant la première propriété de la proposition 8.4, on en déduit que 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}\right).
$$

D e manière équivalente, on écrit : 

$$
\begin{array}{r c l} \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}) & = & \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3} - (\boldsymbol {v} _ {1} + 2 \boldsymbol {v} _ {2})) \quad \text { d'après   le   corollaire   8.1 } \\ & = & \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \mathbf {0} _ {\mathbb {R} ^ {4}}) \quad \text { car   } \boldsymbol {v} _ {3} = \boldsymbol {v} _ {1} + 2 \boldsymbol {v} _ {2} \\ & = & \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}) \quad \text { d'après   la   proposition   8.4 }. \end{array}
$$

Remarque L 'opération qui consiste à additionner à un vecteur une combinai son linéaire des autres vecteurs doit être manipulée avec précaution. Considé rons par exemple deux vecteurs non nuls ${ \pmb v } _ { 1 }$ et ${ \pmb v } _ { 2 }$ d'un OC-espace vectoriel E et supposons $\pmb { v } _ { 1 } \neq \gamma \pmb { v } _ { 2 }$ et $\pmb { v } _ { 2 } \neq \gamma \pmb { v } _ { 1 }$ pour tout $\gamma \in \mathbb { K }$ On verra plus loin que cela revient à supposer les deux vecteurs ${ \pmb v } _ { 1 }$ et ${ \pmb v } _ { 2 }$ non colinéaires . D ' après le corollaire 8 . 1 , on ne modifie pas l'espace engendré par ces deux vecteurs lorsqu'on retranche le premier vecteur au second (premier cas) ou lorsqu'on retranche le second vecteur au premier (deuxième cas) . Autrement dit, on peut écrire : 

$$
\begin{array}{l l} \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}) = \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2} - \boldsymbol {v} _ {1}), & \text {(premier cas)} \\ \operatorname{Vect} (\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}) = \operatorname{Vect} (\boldsymbol {v} _ {1} - \boldsymbol {v} _ {2}, \boldsymbol {v} _ {2}). & \text {(deuxième cas)} \end{array}
$$

En revanche, ces deux opérations ne peuvent pas s 'efectuer simultanément. En efet , si on retranche simultanément le premier vecteur au second et le second au premier, on obtient le sous-espace Vect $( \pmb { v } _ { 1 } - \pmb { v } _ { 2 } , \pmb { v } _ { 2 } - \pmb { v } _ { 1 } )$ et on a : 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}\right) \neq \operatorname{Vect} \left(\boldsymbol {v} _ {1} - \boldsymbol {v} _ {2}, \boldsymbol {v} _ {2} - \boldsymbol {v} _ {1}\right).
$$

Pour s'en convaincre, il sufit de remarquer d'une part (d'après la proposi tion 8.4) que Vect $\begin{array} { r } { ( { \pmb v } _ { 1 } - { \pmb v } _ { 2 } , { \pmb v } _ { 2 } - { \pmb v } _ { 1 } ) = \mathbb { K } ( { \pmb v } _ { 2 } - { \pmb v } _ { 1 } ) } \end{array}$ et d'autre part que l 'inclusion de JK $\left( \pmb { v } _ { 2 } - \pmb { v } _ { 1 } \right)$ dans Vect $( v _ { 1 } , v _ { 2 } )$ est stricte puisque ni ${ \pmb v } _ { 1 }$ , ni ${ \pmb v } _ { 2 }$ n'appartiennent à la droite vectorielle $\mathbb { K } ( \pmb { v } _ { 2 } - \pmb { v } _ { 1 } )$ 

Efectuer plusieurs opérations simultanément n'est cependant pas interdit , à la condition que l'on ait pris soin de vérifier qu 'elles pouvaient être réalisées les unes après les autres. Le meilleur moyen d'éviter d'aboutir à un résultat faux est de laisser un vecteur inchangé et de n' utiliser que celui-ci dans les autres combinaisons linéaires. Considérons par exemple trois vecteurs non nuls ${ \pmb v } _ { 1 }$ , v<sub>2</sub> et v3 d'un OC-espace vectoriel E. En laissant le premier vecteur ${ \pmb v } _ { 1 }$ inchangé, on a pour tous $\alpha , \beta \in \mathbb { K }$ 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2} + \alpha \boldsymbol {v} _ {1}, \boldsymbol {v} _ {3} + \beta \boldsymbol {v} _ {1}\right).
$$

On peut alors réitérer l'opération en laissant cette fois-ci le second vecteur ${ \pmb v } _ { 2 } + \alpha { \pmb v } _ { 1 }$ inchangé. On a, pour tout $\gamma \in \mathbb { K }$ : 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2} + \alpha \boldsymbol {v} _ {1}, \boldsymbol {v} _ {3} + \beta \boldsymbol {v} _ {1}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2} + \alpha \boldsymbol {v} _ {1}, \boldsymbol {v} _ {3} + \beta \boldsymbol {v} _ {1} + \gamma \left(\boldsymbol {v} _ {2} + \alpha \boldsymbol {v} _ {1}\right)\right).
$$

Cette manière de procéder sera reprise de façon systématique dans la méthode des zéros échelonnés (voir page 345) . 

## 8.2.5 Sous-espace engendré par une famille infinie

Donnons à présent la définition d'un sous-espace engendré par une famille ${ \mathcal F } = ( { \pmb v } _ { i } ) _ { i \in I }$ de vecteurs de E, indexée par un ensemble infini J. Motivons cette définition comme nous l'avons fait dans le cas d'une famille finie (voi page 322 ) . Considérons deux vecteurs x et y de E. Supposons que x et y soient des combinaisons linéaires de la famille ${ \mathcal F } = ( { \pmb v } _ { i } ) _ { i \in { I } }$ " Il existe $J _ { 1 } \subset I$ card $\left( J _ { 1 } \right) < { + \infty }$ tel que 

$$
\boldsymbol {x} = \sum_ {i \in J _ {1}} \alpha_ {i} \boldsymbol {v} _ {i}
$$

avec $\alpha _ { i } \in \mathbb { K }$ pour tout $i \in J _ { 1 }$ . De même, il existe $J _ { 2 } \subset I ,$ , c $\mathrm { { r d } } ( J _ { 2 } ) < + \infty$ , tel que 

$$
\boldsymbol {y} = \sum_ {i \in J _ {2}} \beta_ {i} \boldsymbol {v} _ {i}
$$

avec $\beta _ { i } \in \mathbb { K }$ pour tout $i \in J _ { 2 }$ . Définissons l'ensemble J comme l'union des deux ensembles $J _ { 1 }$ et $J _ { 2 } ( J$ est fini car les deux ensembles $J _ { 1 }$ et $J _ { 2 }$ le sont) et posons $\alpha _ { i } = 0$ pour tout $i \in J \backslash J _ { 1 }$ et $\beta _ { i } = 0$ pour tout $i \in J \backslash J _ { 2 }$ . Cela permet d'écrire les vecteurs x et y comme suit : 

$$
\boldsymbol {x} = \sum_ {i \in J} \alpha_ {i} \boldsymbol {v} _ {i} \quad \text { et } \quad \boldsymbol {y} = \sum_ {i \in J} \beta_ {i} \boldsymbol {v} _ {i}.
$$

On obtient alors , pour tout $( \alpha , \beta ) \in \mathbb { K } ^ { 2 }$ 

$$
\alpha \boldsymbol {x} + \beta \boldsymbol {y} = \sum_ {i \in J} (\alpha \alpha_ {i} + \beta \beta_ {i}) \boldsymbol {v} _ {i}
$$

avec $\alpha \alpha _ { i } + \beta \beta _ { i } \in \mathbb { K }$ pour tout $i \in J$ . Le vecteur ax + f3y s'écrit donc bien comme une combinaison linéaire de la famille $\left( \boldsymbol { v } _ { i } \right) _ { i \in I }$ · L'ensemble des combinaisons linéaires de la famille $( v _ { i } ) _ { i \in I }$ (qui est non vide puisqu 'il contient le vecteur nul) possède ainsi une structure de sous-espace vectoriel de l'espace E. Cela donne un sens à la définition suivante. 

DÉFINITION 8.7 Soient E un K-espace vectoriel et $(\boldsymbol{v}_{i})_{i\in I}$ une famille infinie de vecteurs de E. On appelle sous-espace engendré par $(\boldsymbol{v}_{i})_{i\in I}$ le sous-espace de E constitué des combinaisons linéaires de $(\boldsymbol{v}_{i})_{i\in I}$ . Autrement dit,

 [ \mathrm{Vect}\left((\boldsymbol{v}_{i})_{i\in I}\right)\stackrel{\mathrm{def.}}{=} \left\{\sum_{i\in J}\alpha_{i}\boldsymbol{v}_{i}\mid J\subset I,\mathrm{card}(J)<+\infty,\alpha_{i}\in\mathbb{K},\forall i\in J\right\}. ] 

La famille $(\boldsymbol{v}_{i})_{i\in I}$ est dite génératrice de Vect $((\boldsymbol{v}_{i})_{i\in I})$ . 

Remarque Considérons un ensemble A constitué de vecteurs de $E ,$ dépourvu a priori de toute structure algébrique. <sup>< 15></sup> Il est possible de construire à partir de A un sous-espace vectoriel de E contenant A. Il sufit pour cela de considérer tous les sous-espaces vectoriels de E contenant le sous-ensemble A. Remarquons qu'il en existe au moins un (à savoir l'espace E lui-même) et que l 'intersec tion de tous les sous-espaces de E contenant A constitue un sous-espace de E (d'après la proposition 8.2) . Par conséquent, on définit le sous-espace engendré par l 'ensemble A et on note Vect (A) , l'intersection de tous les sous-espaces de E contenant A. Le sous-espace Vect (A) est ainsi défini comme le plus petit (au sens de l 'inclusion) des sous-espaces de $E$ contenant A. En particulier, 

$$
\operatorname{Vect} (\emptyset) = \left\{\mathbf {0} _ {E} \right\} \quad \text { et } \quad \operatorname{Vect} (E) = E.
$$

On vérifie que, $A _ { 1 }$ et $A _ { 2 }$ désignant deux sous-ensembles d'un OC-espace $E ,$ si $A _ { 1 } \subset A _ { 2 }$ alors Vect $\left( A _ { 1 } \right) \subset \mathrm { { V e c t } } \left( A _ { 2 } \right)$ . Bien sûr, si A est un sous-espace de E alors le plus petit sous-espace de E contenant A est le sous-espace A lui-même et $\operatorname { V e c t } ( A ) = A$ 

## 8.3 Indépendance linéaire

## 8.3.1 Famille liée et famille libre

Commençons par donner la définition d'une famille liée et celle d'une famille libre dans le cas où la famille est finie. Le cas d 'une famille infinie sera traité dans un deuxième temps . 

DÉFINITION 8.8 Soit $\mathcal { F } = ( \boldsymbol { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ une famille finie de vecteurs d 'un OCespace vectoriel E . 

X La famille :F est dite liée si l 'on peut trouver des scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p }$ appartenant a OC, dont un au moins est non $n u l ^ { ( 1 6 ) }$ tels que 

$$
\alpha_ {1} \pmb {v} _ {1} + \alpha_ {2} \pmb {v} _ {2} + \dots + \alpha_ {p} \pmb {v} _ {p} = \mathbf {0} _ {E}.
$$

On dit également que les vecteurs $v _ { 1 } , v _ { 2 } , \ldots , v _ { p }$ sont linéairement dépendants. X Si la famille n'est pas $l i \acute { e } e ,$ on dit qu 'elle est libre (ou que les vecteurs sont linéairement indépendants) . 

En d'autres termes , on dit qu'une famille finie $\mathcal { F } = ( \boldsymbol { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ est libre si la seule possibilité pour que la combinaison linéaire $\alpha _ { 1 } \pmb { v } _ { 1 } + \ldots + \alpha _ { p } \pmb { v } _ { p }$ soit nulle, est que les coeficients $\alpha _ { 1 } , \dotsc , \alpha _ { p }$ soient tous nuls. 

En pratique, pour montrer que la famille $\mathcal { F } = ( \boldsymbol { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ est libre, on montre que la relation (appelée relation de liaison) 

$$
\alpha_ {1} \pmb {v} _ {1} + \alpha_ {2} \pmb {v} _ {2} + \dots + \alpha_ {p} \pmb {v} _ {p} = \mathbf {0} _ {E}
$$

où $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p }$ appartiennent à OC, entraîne que 

$$
\alpha_ {1} = \alpha_ {2} = \dots = \alpha_ {p} = 0 _ {\mathbb {K}}.
$$

## Exemples

1. Dans $\mathbb { C } ^ { 4 }$ , les vecteurs v 1 = ( 1 , 0 , 1 , 1 ) , ${ \pmb v } _ { 2 } = ( 0 , 2 , 2 \mathrm { i } , 6 )$ et $\pmb { v } _ { 3 } = ( 1 , \mathrm { i } , 0 , 1 + 3 \mathrm { i } )$ où $\mathrm { i } ^ { 2 } = - 1$ , sont liés puisque 

$$
\pmb {v} _ {1} + \frac {\mathrm{i}}{2} \pmb {v} _ {2} - \pmb {v} _ {3} = \mathbf {0} _ {\mathbb {C} ^ {4}}.
$$

2. Dans $\mathbb { R } ^ { 4 }$ , les trois vecteurs $\pmb { v } _ { 1 } = \left( 1 , 0 , 0 , 0 \right)$ , v 2 = (0 , 2 , 0, 0 ) et $\pmb { v } _ { 3 } = ( 0 , 0 , 0 , 0 )$ sont liés puisque $0 \pmb { v } _ { 1 } + 0 \pmb { v } _ { 2 } + \pmb { v } _ { 3 } = \mathbf { 0 } _ { \mathbb { R } ^ { 4 } }$ 

3. Soit n un entier non nul. Dans $\mathbb { K } [ X ]$ , la famille $\mathcal { F } _ { n } = \left( 1 _ { \mathbb { K } [ X ] } , X , X ^ { 2 } , \ldots , X ^ { n } \right)$ est libre puisque la relation 

$$
\alpha_ {0} 1 _ {\mathbb {K} [ X ]} + \alpha_ {1} X + \alpha_ {2} X ^ {2} + \ldots + \alpha_ {n} X ^ {n} = 0 _ {\mathbb {K} [ X ]}
$$

où $\alpha _ { 0 } , \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { n }$ appartiennent à OC, entraîne que $\alpha _ { 0 } = \alpha _ { 1 } = \alpha _ { 2 } = . . . =$ $\alpha _ { n } = 0$ 

4. Dans $\mathbb { K } ^ { 4 } .$ , la famille $\mathcal { F } = ( v _ { 1 } , v _ { 2 } , v _ { 3 } )$ où ${ \pmb v } _ { 1 } = ( 1 , 0 , 0 , 0 ) , { \pmb v } _ { 2 } = ( 0 , 1 , 0 , 0 )$ et ${ \pmb v } _ { 3 } = ( 0 , 0 , 1 , 0 )$ est libre puisque la relation 

$$
\alpha_ {1} (1, 0, 0, 0) + \alpha_ {2} (0, 1, 0, 0) + \alpha_ {3} (0, 0, 1, 0) = (0, 0, 0, 0)
$$

où $\alpha _ { 1 } , \alpha _ { 2 }$ , a3 appartiennent à OC, s'écrit : 

$$
(\alpha_ {1}, \alpha_ {2}, \alpha_ {3}, 0) = (0, 0, 0, 0),
$$

d'où (par identification) : $\alpha _ { 1 } = \alpha _ { 2 } = \alpha _ { 3 } = 0 .$ 

## Vecteurs faisant apparaître un système échelonné de zéros

Considérons les quatre vecteurs $a , \ b , \ c ,$ d de $\mathbb { K } ^ { 5 }$ que nous plaçons en lignes superposées comme suit 

$$
\begin{array}{r c l l} \pmb {a} & = & (a _ {1}, a _ {2}, a _ {3}, a _ {4}, a _ {5}) & \mathrm{avec} a _ {1} \neq 0 \\ \pmb {b} & = & (0, b _ {2}, b _ {3}, b _ {4}, b _ {5}) & \mathrm{avec} b _ {2} \neq 0 \\ \pmb {c} & = & (0, 0, c _ {3}, c _ {4}, c _ {5}) & \mathrm{avec} c _ {3} \neq 0 \\ \pmb {d} & = & (0, 0, 0, d _ {4}, d _ {5}) & \mathrm{avec} d _ {4} \neq 0 \end{array}
$$

où seuls les scalaires $a _ { 1 } , b _ { 2 } , c _ { 3 }$ et $d _ { 4 }$ sont supposés non nuls , les autres scalaires pouvant être nuls ou non nuls . La relation de liaison (c'est une égalité dans $\mathbb { K } ^ { 5 } )$ 

$$
\alpha_ {1} \pmb {a} + \alpha_ {2} \pmb {b} + \alpha_ {3} \pmb {c} + \alpha_ {4} \pmb {d} = \mathbf {0} _ {\mathbb {K} ^ {5}}
$$

où $\alpha _ { 1 } , \alpha _ { 2 } , \alpha _ { 3 } , \alpha _ { 4 }$ appartiennent à JK, s'écrit sous la forme d 'un système de 5 équations : 

$$
\left\{ \begin{array}{l l} \alpha_ {1} a _ {1} & = 0 \\ \alpha_ {1} a _ {2} + \alpha_ {2} b _ {2} & = 0 \\ \alpha_ {1} a _ {3} + \alpha_ {2} b _ {3} + \alpha_ {3} c _ {3} & = 0 \\ \alpha_ {1} a _ {4} + \alpha_ {2} b _ {4} + \alpha_ {3} c _ {4} + \alpha_ {4} d _ {4} & = 0 \\ \alpha_ {1} a _ {5} + \alpha_ {2} b _ {5} + \alpha_ {3} c _ {5} + \alpha_ {4} d _ {5} & = 0 \end{array} \right..
$$

On déduit de la première équation que $\alpha _ { 1 } = 0$ puisque $a _ { 1 } \neq 0 ,$ puis , fort de ce résultat, on déduit de la deuxième équation que $\alpha _ { 2 } = 0$ puisque $b _ { 2 } \neq 0 ,$ et ainsi de suite. Finalement , on obtient (en cascade) que 

$$
\alpha_ {1} = \alpha_ {2} = \alpha_ {3} = \alpha_ {4} = 0.
$$

<sup>•</sup> La famille ${ \mathcal { F } } = ( a , b , c , d )$ <sup>•</sup> est donc libre. 1 

Plus généralement, considérons p vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dotsc , \pmb { v } _ { p }$ de $\mathbb { K } ^ { n }$ avec $p \leqslant n$ et plaçons ces vecteurs en lignes superposées . On obtient ainsi un tableau de p lignes et n colonnes. Si cette disposition fait apparaître un système échelonné de zéros , c'est-à-dire un triangle formé 

- de p - 1 zéros dans la première colonne, 

- de p - 2 zéros dans la deuxième colonne, 

- de 1 zéro dans la (p - 1 )-ième colonne, 

et si les éléments appartenant à la diagonale placée directement au-dessus de ce triangle de zéros sont tous non nuls alors les vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dotsc , \pmb { v } _ { p }$ forment une famille libre dans $\mathbb { K } ^ { n }$ . On résume cela dans la proposition suivante. 

PROPOSITION 8.5 Soient $v _ { 1 } , v _ { 2 } , \ldots , v _ { p }$ des vecteurs de $\mathbb { K } ^ { n }$ tels que 

$$
\left\{ \begin{array}{r c l r c l} \boldsymbol {v} _ {1} & = & (a _ {1 1}, a _ {1 2}, a _ {1 3}, \ldots , a _ {1, p - 1}, & a _ {1 p}, \ldots , a _ {1 n}) \\ \boldsymbol {v} _ {2} & = & (0, a _ {2 2}, a _ {2 3}, \ldots , a _ {2, p - 1}, & a _ {2 p}, \ldots , a _ {2 n}) \\ \boldsymbol {v} _ {3} & = & (0, 0, a _ {3 3}, \ldots , a _ {3, p - 1}, & a _ {3 p}, \ldots , a _ {3 n}) \\ & & \vdots \quad \vdots \quad \ddots \quad \ddots \quad \vdots & \vdots & \vdots \\ \boldsymbol {v} _ {p - 1} & = & (0, 0, \ldots , 0, a _ {p - 1, p - 1}, a _ {p - 1, p}, \ldots , a _ {p - 1, n}) \\ \boldsymbol {v} _ {p} & = & (0, 0, \ldots , 0, 0, & a _ {p p}, \ldots , a _ {p n}) \end{array} \right.
$$

Si $a _ { i i } \neq 0$ pour tout $i \in \{ 1 , 2 \ldots , p \}$ alors ces vecteurs f arment 1me famille libre dans $\mathbb { K } ^ { n }$ 

Les définitions de familles libres et liées données ci-avant pour des familles finies se généralisent au cas de familles infinies. 

```txt
DÉFINITION 8.9 ✗ Une famille infinie est libre si toutes ses sous-familles finies sont libres.
✗ Une famille infinie est liée si elle n'est pas libre. Autrement dit, une famille infinie est liée s'il existe une sous-famille finie qui est liée. 
```

Exemple Soient n un entier naturel et $\mathcal { F } _ { \infty } \overset { d \acute { e } f . } { = } \left( 1 , X , X ^ { 2 } , \ldots , X ^ { n } , \ldots \right)$ . On se convainc facilement que tout famille finie extraite de ${ \mathcal F } _ { \infty }$ est nécessairement libre. La famille infinie ${ \mathcal F } _ { \infty }$ est donc libre dans JK[X] . En revanche la famille infinie $\left( 1 , X , 1 - X ^ { 2 } , X ^ { 2 } , \ldots , X ^ { n } , \ldots \right)$ possède une sous-famille finie et liée (prendre par exemple la sous-famille finie $\left( 1 , 1 - X ^ { 2 } , X ^ { 2 } \right)$ pour laquelle on peut écrire la relation : $- 1 + ( 1 - X ^ { 2 } ) + X ^ { 2 } = \stackrel { \cdot } { = } 0 )$ . Elle est donc liée. 

La proposition suivante donne une caractérisation d 'une famille liée 

PROPOSITION 8.6 Une famille est liée si et seulement si, un de ses éléments peut s'écrire comme une combinaison linéaire des autres éléments de la famille. Ainsi, la famille finie $(\pmb{v}_i)_{1 \leqslant i \leqslant p}$ est liée, si et seulement si, il existe $\ell \in \{1, 2, \ldots, p\}$ tel que $\pmb{v}_{\ell} = \sum_{i=1, i \neq \ell}^{p} \beta_i \pmb{v}_i$ avec $\beta_i$ appartenant à $\mathbb{K}$ pour tout $i \in \{1, 2, \ldots, p\} \setminus \{\ell\}$ . 

Démonstration Efectuons la démonstration pour une famille finie. Le cas d<sup>'</sup>une famille infinie se démontre suivant le même modèle. La rédaction est laissée en exercice. S 'il existe un entier l' appartenant à $\{ 1 , 2 , \ldots , p \}$ tel que 

$$
\boldsymbol {v} _ {\ell} = \sum_ {i = 1, i \neq \ell} ^ {p} \beta_ {i} \boldsymbol {v} _ {i}
$$

alors il est clair que la famille $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ est liée puisque l'on peut trouver p scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ,$ , dont un au moins est non nul, tels que 

$$
\sum_ {i = 1} ^ {p} \alpha_ {i} \pmb {v} _ {i} = \mathbf {0} _ {E}.
$$

I l sufit pour cela d e prendre $\alpha _ { \ell } = 1 \mathrm { e t } \alpha _ { i } = - \beta _ { i }$ pour tout $i \in \{ 1 , 2 , \ldots , p \}$ tel que $i \neq \ell ,$ et parmi les scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ,$ , il en existe bien un, à savoir $\alpha _ { \ell } = 1$ , qui est non nul . Réciproquement, supposons que la famille $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ soit liée. Il existe $p$ scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p }$ , dont un au moins est non nu (notons-le $\alpha _ { \ell }$ avec $\ell \in \{ 1 , 2 , \ldots , p \} )$ ) tels que 

$$
\sum_ {i = 1} ^ {p} \alpha_ {i} \pmb {v} _ {i} = \mathbf {0} _ {E}.
$$

Il convient alors d 'isoler le vecteur $\pmb { v } \ell$ comme suit $( \alpha \ell \neq 0 )$ : 

$$
\pmb {v} _ {\ell} = - \sum_ {i = 1, i \neq \ell} ^ {p} \frac {\alpha_ {i}}{\alpha_ {\ell}} \pmb {v} _ {i} = \sum_ {i = 1, i \neq \ell} ^ {p} \beta_ {i} \pmb {v} _ {i}
$$

avec $\beta _ { i } = - \alpha _ { i } / \alpha _ { \ell }$ pour tout $i \in \{ 1 , 2 , . . . , p \} \setminus \{ \ell \}$ 

Exemple Dans $\mathbb { R } ^ { 4 }$ les trois vecteurs $\pmb { v } _ { 1 } = ( 1 , 1 , 0 , - 1 ) , \pmb { v } _ { 2 } = ( 1 , 2 , 1 , 0 )$ et $\pmb { v } _ { 3 } = ( 3 , 5 , 2 , - 1 )$ sont liés puisque l'un des vecteurs (à savoir le vecteur $\mathbf { \sigma } _ { v _ { 3 } } )$ s 'exprime comme une combinaison linéaire des deux autres vecteurs. En efet 

$$
\pmb {v} _ {3} = \pmb {v} _ {1} + 2 \pmb {v} _ {2}.
$$

La méthode qui nous a permis de trouver cette relation sera explicitée ultérieurement (voir la méthode dite « des zéros échelonnés », page 345) 

## Remarques

1 . Pour qu'une famille à un seul élément ${ \pmb v } \in E$ soit liée, il faut et il sufit que ${ \pmb v } = { \bf 0 } _ { E }$ . Une famille réduite à un seul élément non nul est librè. 

2 . Toute famille contenant le vecteur $\mathbf { 0 } _ { E }$ est liée. 

3 . Pour tout vecteur v de $E ,$ la famille $\mathcal { F } = ( \pmb { v } , \pmb { v } )$ est liée. Il en résulte que le vecteurs $\mathrm { d }  ' \mathrm { u n e }$ famille libre sont nécessairement tous distincts . 

4 . Le fait qu 'une famille de vecteurs soit libre ou liée est inchangé si l'on ré ordonne ses éléments. Autrement dit , si $\mathcal { F } = ( \boldsymbol { v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ est une famille libre et si $\sigma$ désigne une permutation de $\{ 1 , 2 , \ldots , p \}$ alors la nouvelle famille ${ \mathcal F } _ { \sigma } =$ $( { \pmb v } _ { \sigma ( i ) } ) _ { 1 \leqslant i \leqslant p }$ est encore libre. Par exemple, si la famille $( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \pmb { v } _ { 3 } )$ est libre alors $( \pmb { v } _ { 3 } , \pmb { v } _ { 1 } , \pmb { v } _ { 2 } )$ est encore libre. Cette remarque donne un sens à la définition d'une partie libre comme étant une famille libre dans $E$ puisque l'ordre des vecteurs , propre à la notion de famille, n'influe pas sur le fait qu'une famille soit libre ou liée 

```txt
PROPOSITION 8.7 Soient E un K-espace vectoriel et F une famille d'éléments de E.
× Si F est libre alors toute sous-famille de F est libre.
× Si F est liée alors toute sur-famille de F est liée. 
```

Démonstration Montrons la deuxième propriété dans le cas d'une famille finie. Soit $\mathcal F = ( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant p }$ une famille liée. Il existe $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ) \in \mathbb { K } ^ { p }$ $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ) \neq ( 0 , 0 , \ldots , 0 )$ , tel que 

$$
\alpha_ {1} \pmb {v} _ {1} + \alpha_ {2} \pmb {v} _ {2} + \dots + \alpha_ {p} \pmb {v} _ {p} = \mathbf {0} _ {E}.\tag{2}
$$

Étant donné un vecteur $v _ { p + 1 }$ de $E ,$ on considère la famille $\mathcal { F } ^ { \prime } = ( \pmb { v } _ { i } ) _ { 1 \leqslant i \leqslant p + 1 }$ C 'est une sur-famille de $\mathcal { F }$ . Puisque $0 { \pmb v } _ { p + 1 } = { \pmb 0 } _ { E }$ , on déduit de (2) que 

$$
\alpha_ {1} \pmb {v} _ {1} + \alpha_ {2} \pmb {v} _ {2} + \dots + \alpha_ {p} \pmb {v} _ {p} + 0 \pmb {v} _ {p + 1} = \mathbf {0} _ {E}
$$

avec $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } , 0 ) \in \mathbb { K } ^ { p + 1 }$ et $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } , 0 ) \neq ( 0 , 0 , \ldots , 0 , 0 )$ puisque $( \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { p } ) \neq ( 0 , 0 , \ldots , 0 )$ , ce qui montre que la sur-famille ${ \mathcal { F } } ^ { \prime }$ est liée. Le cas d'une famille infinie est admis. La première propriété se démontre sur le même modèle. D 

EXERCICE 2 Soient ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ l 'ensemble des applications de lR. vers lR. indé finiment dérivables sur lR. et (o:k ) kEN une suite de réels strictement croissante. 1 - Montrer que la famille infinie $\mathcal { F } _ { \infty } = \left( f _ { k } \right) _ { k \in \mathbb { N } }$ avec 

$$
f _ {k}: x \in \mathbb {R} \longmapsto \exp (\alpha_ {k} x) \in \mathbb {R}
$$

est libre dans ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ 2 - Montrer que ${ \mathcal { L } } _ { \infty } = \left( x \in \mathbb { R } \longmapsto \sin ( \alpha _ { k } x ) \in \mathbb { R } \right) _ { k \in \mathbb { N } }$ est libre dans ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ 

DÉFINITION 8 . 1 0 Lorsque deux vecteurs (respectivement trois vecteurs) non nuls d 'un OC-espace vectoriel sont liés, on dit qu 'ils sont colinéaires (resp coplanaires) . 

## Lien entre cardinal d'une famille génératrice et indépendance linéaire

Soient ${ \pmb v } _ { 1 } , { \pmb v } _ { 2 } , { \pmb v } _ { 3 }$ trois vecteurs quelconques appartenant à un OC-espace E et ${ \pmb x } _ { 1 } , { \pmb x } _ { 2 } , { \pmb x } _ { 3 }$ et $\pmb { x } _ { 4 }$ quatre vecteurs qui s'écrivent tous comme des combinaisons linéaires des trois vecteurs ${ \pmb v } _ { 1 } , { \pmb v } _ { 2 } , { \pmb v } _ { 3 }$ . Par exemple, 

$$
\left\{ \begin{array}{r c l r c l r} x _ {1} & = & 3 v _ {1} & + & v _ {2} & + & v _ {3} \\ x _ {2} & = & v _ {1} & - & 2 v _ {2} & + & v _ {3} \\ x _ {3} & = & - v _ {1} & - & 2 v _ {2} & + & v _ {3} \\ x _ {4} & = & v _ {1} & - & v _ {2} & + & v _ {3} \end{array} \right.
$$

Nous allons vérifier que ces quatre vecteurs forment nécessairement une famille liée. Pour obtenir la relation liant les quatre vecteurs ${ \pmb x } _ { 1 } , ~ { \pmb x } _ { 2 } , ~ { \pmb x } _ { 3 } , ~ { \pmb x } _ { 4 }$ , nous procédons en trois étapes. 

Étape 1 : on isole le vecteur ${ \pmb v } _ { 3 }$ à partir de la quatrième relation , c'est-à-dire ${ \pmb v } _ { 3 } = { \pmb x } _ { 4 } - { \pmb v } _ { 1 } + { \pmb v } _ { 2 }$ , et on l 'injecte dans les trois autres . On obtient alors les trois nouvelles relations suivantes : 

$$
\left\{ \begin{array}{r c l r c l r} \boldsymbol {x} _ {1} & = & 2 \boldsymbol {v} _ {1} & + & 2 \boldsymbol {v} _ {2} & + & \boldsymbol {x} _ {4} \\ \boldsymbol {x} _ {2} & = & & - & \boldsymbol {v} _ {2} & + & \boldsymbol {x} _ {4} \\ \boldsymbol {x} _ {3} & = & - 2 \boldsymbol {v} _ {1} & - & \boldsymbol {v} _ {2} & + & \boldsymbol {x} _ {4} \end{array} . \right.
$$

Étape 2 : on isole maintenant le vecteur ${ \pmb v } _ { 2 }$ à partir de la troisième et dernière relation, c'est-à-dire ${ \pmb v } _ { 2 } = - 2 { \pmb v } _ { 1 } - { \pmb x } _ { 3 } + { \pmb x } _ { 4 }$ , on l 'injecte dans les deux autres et on obtient les deux nouvelles relations : 

$$
\left\{ \begin{array}{r c l r c l} \boldsymbol {x} _ {1} & = & - 2 \boldsymbol {v} _ {1} & - & 2 \boldsymbol {x} _ {3} & + & 3 \boldsymbol {x} _ {4} \\ \boldsymbol {x} _ {2} & = & 2 \boldsymbol {v} _ {1} & + & \boldsymbol {x} _ {3} \end{array} \right.
$$

Étape 3 : enfin, on isole le vecteur $\pmb { v } _ { 1 } \ \hat { \mathbf { a } }$ partir de la deuxième des deux dernières relations , c'est-à-dire ${ \pmb v } _ { 1 } = \textstyle { \frac { 1 } { 2 } } { \pmb x } _ { 2 } - \textstyle { \frac { 1 } { 2 } } { \pmb x } _ { 3 }$ et on l 'injecte dans la première Finalement, on obtient la relation de liaison recherchée : 

$$
\pmb {x} _ {1} + \pmb {x} _ {2} + \pmb {x} _ {3} - 3 \pmb {x} _ {4} = \mathbf {0} _ {E}
$$

que l'on peut vérifier directement à partir des relations donnant les vecteurs ${ \pmb x } _ { 1 } , { \pmb x } _ { 2 } , { \pmb x } _ { 3 } , { \pmb x } _ { 4 }$ en fonction des vecteurs ${ \pmb v } _ { 1 } , { \pmb v } _ { 2 } , { \pmb v } _ { 3 }$ 

On vient donc de vérifier que les quatre vecteurs ${ \pmb x } _ { 1 } , { \pmb x } _ { 2 } , { \pmb x } _ { 3 }$ et $\pmb { x } _ { 4 } ,$ , appartenant tous au sous-espace Vect $( \pmb { v } _ { 1 } , \pmb { v } _ { 1 } , \pmb { v } _ { 3 } )$ , forment une famille liée. Ce résultat se généralise au cas de m vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m }$ et en prenant au moins $m + 1$ vecteurs $\pmb { x } _ { 1 } , \pmb { x } _ { 2 } , \dots , \pmb { x } _ { m } , \pmb { x } _ { m + 1 }$ s'écrivant tous comme des combinaisons linéaires des vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m }$ 

P ROPOSITION 8 . 8 Soient E un espace vectoriel et $v _ { 1 } , v _ { 2 } , \ldots , v _ { m }$ des vecteurs de E . Toute famille constituée d 'au moins $m + 1$ vecteurs appartenant à Vect $( v _ { 1 } , v _ { 2 } , \ldots , v _ { m } )$ est liée. 

Démonstration Comme dans l'exemple précédent, la démonstration est basée sur un procédé d'élimination. Elle s'efectue par récurrence sur l'entier naturel m. On l'admet . D 

On déduit de la proposition 8.8 le corollaire suivant. 

COROLLAIRE 8 . 2 Si un espace vectoriel E est engendré par m vecteurs alors toute famille constituée d 'au moins $m + 1$ vecteurs de E est liée. 

## <sub>8.3.2</sub> Base algébrique d'un espace vectoriel

Commençons par quelques remarques. Soit $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant n }$ une famille génératrice de l'espace E. D'après ce qui est mentionné au paragraphe 8.2.3, dire que la famille $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant n }$ est génératrice de E signifie que 

$$
\forall \boldsymbol {x} \in E \quad \exists (\alpha_ {1}, \alpha_ {2}, \dots , \alpha_ {n}) \in \mathbb {K} ^ {n} \quad \boldsymbol {x} = \alpha_ {1} \boldsymbol {v} _ {1} + \alpha_ {2} \boldsymbol {v} _ {2} + \dots + \alpha_ {n} \boldsymbol {v} _ {n}.
$$

Pour tout vecteur de l'espace $E ,$ on est donc assuré de l'existence d'une décom position de ce vecteur par rapport aux vecteurs $v _ { 1 } , v _ { 2 } , \ldots , v _ { n }$ , mais , a priori, rien ne nous assure l'unicité d'une telle décomposition. 

Cherchons à présent à quelle condition l'unicité est assurée. Supposons $\mathrm { \ q u ^ { \prime } \dot { a } }$ un vecteur x de E correspondent deux ensembles de scalaires, $\{ \alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { n } \}$ et $\{ \beta _ { 1 } , \beta _ { 2 } , \dots , \beta _ { n } \}$ , tels que 

$$
\boldsymbol {x} = \alpha_ {1} \boldsymbol {v} _ {1} + \alpha_ {2} \boldsymbol {v} _ {2} + \dots + \alpha_ {n} \boldsymbol {v} _ {n} = \beta_ {1} \boldsymbol {v} _ {1} + \beta_ {2} \boldsymbol {v} _ {2} + \dots + \beta_ {n} \boldsymbol {v} _ {n},
$$

c'est-à-dire tels que 

$$
(\alpha_ {1} - \beta_ {1}) \boldsymbol {v} _ {1} + (\alpha_ {2} - \beta_ {2}) \boldsymbol {v} _ {2} + \dots + (\alpha_ {n} - \beta_ {n}) \boldsymbol {v} _ {n} = \mathbf {0} _ {E}.
$$

Si $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \ldots , \pmb { v } _ { n }$ forment une famille libre dans E alors on en déduit : 

$$
\alpha_ {1} - \beta_ {1} = 0, \quad \alpha_ {2} - \beta_ {2} = 0, \quad \ldots , \quad \alpha_ {n} - \beta_ {n} = 0,
$$

c'est-à-dire : $\alpha _ { 1 } = \beta _ { 1 } , \alpha _ { 2 } = \beta _ { 2 } , . . . , \alpha _ { n } = \beta _ { n }$ · Le fait que la famille $( { \pmb v } _ { i } ) _ { 1 \leqslant i \leqslant n }$ soit libre nous assure ainsi l'unicité de la décomposition. Réciproquement, de l'égalité 

$$
\lambda_ {1} \boldsymbol {v} _ {1} + \lambda_ {2} \boldsymbol {v} _ {2} + \dots + \lambda_ {n} \boldsymbol {v} _ {n} = \mathbf {0} _ {E},
$$

on déduit , par unicité de la décomposition du vecteur nul par rapport aux vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { n }$ , que 

$$
\lambda_ {1} = \lambda_ {2} = \dots = \lambda_ {n} = 0.
$$

Une famille à la fois génératrice de E et libre est appelée une base algébrique de E. 

DÉFINITION 8 . 1 1 Soient E un OC - espace vectoriel et B une famille $d ^ { \prime } e l e \mathrm { - }$ ments de E. On dit que B est une base algébrique (ou plus simplement une base) de E si B est à la fois libre et génératrice de E. 

PROPOSITION 8.9 Soit E un K-espace vectoriel.
✗ La famille finie $\mathcal{B} = (e_1, \ldots, e_n)$ est une base de E si et seulement si, $\forall x \in E \quad \exists! (\alpha_1, \ldots, \alpha_n) \in \mathbb{K}^n \quad x = \alpha_1 e_1 + \ldots + \alpha_n e_n.$ ✗ La famille infinie $\mathcal{B} = (e_i)_{i \in I}$ où I est un ensemble infini, est une base de E si et seulement si, $\forall x \in E \quad \exists J \subset I \quad \text{card}(J) < +\infty \quad \exists! (\alpha_i)_{i \in J} \subset \mathbb{K}^{\text{card}(J)} \quad x = \sum_{i \in J} \alpha_i e_i.$ ✗ Les éléments $\alpha_1, \ldots, \alpha_n$ (cas d'une base finie) ou $(\alpha_i)_{i \in J}$ (cas d'une base infinie) de K sont appelés coordonnées de x par rapport à la base B. 

Démonstration Considérons dans un premier temps le cas d'une famille finie $\boldsymbol { B } = ( e _ { 1 } , \ldots , e _ { n } )$ · D 'une part, l 'existence de $( \alpha _ { 1 } , \ldots , \alpha _ { n } ) \in \mathbb { K } ^ { n }$ pour tout vecteur x de E est équivalente au fait que la famille $( e _ { 1 } , \ldots , e _ { n } )$ est génératrice de E. D 'autre part , l 'unicité de $( \alpha _ { 1 } , \ldots , \alpha _ { n } ) \in \mathbb { K } ^ { n }$ est équivalente au fait que la famille $( e _ { 1 } , \ldots , e _ { n } )$ est libre dans E. Le cas d 'une famille infinie ${ \boldsymbol { B } } = ( e _ { i } ) _ { i \in I }$ s 'obtient en suivant un raisonnement analogue (la rédaction est laissée en exercice) . 0 

Comme le montrent les exemples suivants, une base algébrique peut être finie ou infinie. En revanche, les coordonnées d'un vecteur par rapport à une base algébrique sont toujours en nombre fini, même si la base considérée est infinie 

## Exemples

Considérons dans $\mathbb { K } ^ { 2 }$ les vecteurs $e _ { 1 } = ( 1 , 0 )$ et $\boldsymbol { e } _ { 2 } = ( 0 , 1 )$ . Ces deux vecteurs forment une famille génératrice de $\mathbb { K } ^ { 2 }$ puisque tout vecteur $( x _ { 1 } , x _ { 2 } )$ appartenant à $\mathbb { K } ^ { 2 }$ se décompose comme suit : 

$$
(x _ {1}, x _ {2}) = x _ {1} (1, 0) + x _ {2} (0, 1) = x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2}.
$$

De plus , les deux vecteurs $e _ { 1 }$ et $e _ { 2 }$ forment un système de zéros échelonnés. Ils constituent ainsi une famille libre . La famille $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } )$ est donc une base de $\mathbb { K } ^ { 2 }$ . Plus généralement, tout vecteur $( x _ { 1 } , x _ { 2 } , \ldots , x _ { n } )$ de l'espace produit $\mathbb { K } ^ { n }$ où $n \in \mathbb { N } ^ { * }$ , s 'écrit sous la forme : 

$$
\begin{array}{r c l} (x _ {1}, x _ {2}, \ldots , x _ {n}) & = & x _ {1} (1, 0, \ldots , 0) + x _ {2} (0, 1, \ldots , 0) + \ldots + x _ {n} (0, 0, \ldots , 1) \\ & = & x _ {1} e _ {1} + x _ {2} e _ {2} + \ldots + x _ {n} e _ {n} \end{array}
$$

où on a noté $\boldsymbol e _ { 1 } = ( 1 , 0 , \dots , 0 ) , \boldsymbol e _ { 2 } = ( 0 , 1 , \dots , 0 ) , \dots , \boldsymbol e _ { n } = ( 0 , 0 , \dots , 1 )$ . Cette décomposition étant unique, la famille $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ est une base de $\mathbb { K } ^ { n }$ On l'appelle base canonique de $\mathbb { K } ^ { n }$ . Les scalaires $x _ { 1 } , x _ { 2 } , \ldots , x _ { n } \in \mathbb { K }$ sont donc les coordonnées du vecteur $( x _ { 1 } , x _ { 2 } , \ldots , x _ { n } )$ de $\mathbb { K } ^ { n }$ par rapport à la base canonique. 

2. Tout polynôme $P$ de $\mathbb { K } _ { n } [ X ]$ où $n \in \mathbb { N }$ , s'écrit sous la forme suivante : 

$$
P = a _ {0} 1 _ {\mathbb {K} [ X ]} + a _ {1} X + a _ {2} X ^ {2} + \ldots + a _ {n} X ^ {n}
$$

et cette décomposition est unique. Par conséquent, la famille finie 

$$
\mathcal {B} _ {n} = \left(X ^ {i}\right) _ {0 \leqslant i \leqslant n} = \left(1 _ {\mathbb {K} [ X ]}, X, X ^ {2}, \dots , X ^ {n}\right)
$$

est une base de $\mathbb { K } _ { n } [ X ]$ . On l'appelle base canonique de $\mathbb { K } _ { n } [ X ]$ . Les éléments $a _ { 0 } , a _ { 1 } , a _ { 2 } , \ldots , a _ { n }$ de OC sont donc les coordonnées de $P$ par rapport à la base canonique. Remarquons que tout polynôme $P$ de $\mathbb { K } _ { n } [ X ]$ s'écrit aussi sous la $\mathrm { f o r m e } ^ { ( 1 8 ) }$ 

$$
P = \widetilde {P} (a) 1 _ {\mathbb {K} [ X ]} + \frac {\widetilde {P ^ {\prime}} (a)}{1 !} (X - a) + \frac {\widetilde {P ^ {\prime \prime}} (a)}{2 !} (X - a) ^ {2} + \ldots + \frac {\widetilde {P ^ {(n)}} (a)}{n !} (X - a) ^ {n}
$$

où, pour tout entier k compris entre 0 et $n , { \widetilde { P ^ { ( k ) } } }$ désigne la fonction polynomiale associée au polynôme $P ^ { ( k ) }$ , et où a désigne un élément quelconque de $\mathbb { K } ,$ et cette décomposition est unique (pour tout a fixé) . Ainsi, pour tout $a \in \mathbb { K }$ , la famille finie 

$$
\mathcal {B} _ {n} ^ {(a)} = \left((X - a) ^ {i}\right) _ {0 \leqslant i \leqslant n} = \left(1 _ {\mathbb {K} [ X ]}, X - a, (X - a) ^ {2}, \dots , (X - a) ^ {n}\right)
$$

est une base de $\mathbb { K } _ { n } [ X ]$ . Les éléments $\widetilde { P } ( a ) , \widetilde { P ^ { \prime } } ( a ) / 1 ! , \widetilde { P ^ { \prime \prime } } ( a ) / 2 ! , . . . , \widetilde { P ^ { ( n ) } } ( a ) / n !$ de OC sont les coordonnées de P par rapport à $B _ { n } ^ { ( a ) }$ 

3. La famille infinie $B _ { \infty } = \left( X ^ { i } \right) _ { i \in \mathbb { N } }$ est une base de $\mathbb { K } [ X ]$ . On l'appelle base canonique de $\mathbb { K } [ X ]$ 

Il ne faut pas oublier qu 'une base est avant tout une famille. L'ordre des éléments y a donc une importance puisque changer l'ordre des éléments d'une base revient à changer de base. Par exemple, si $\pmb { \mathcal { B } } = ( a , b , c , d )$ est une base d'un OC-espace $E$ alors $\boldsymbol { B } ^ { \prime } = \left( a , b , d , c \right)$ et $\mathcal { B } ^ { \prime \prime } = ( b , a , c , d )$ sont aussi des bases de E. Les trois bases $B , B ^ { \prime }$ et $B ^ { \prime \prime }$ sont distintes deux à deux. 

EXERCICE 3 Dans ${ \mathbb R } ^ { 3 }$ muni de sa structure usuelle de IR-espace vectoriel, on considère les trois vecteurs $\pmb { u } _ { 1 } = ( 1 , 1 , 2 ) , \pmb { u } _ { 2 } = ( 1 , - 1 , 0 ) , \pmb { u } _ { 3 } = ( 0 , 0 , - 1 )$ et le vecteur $\pmb { x } = ( 1 , 1 , 1 )$ 

1 - Quelles sont les coordonnées de x dans la base canonique de $\mathbb { R } ^ { 3 } ?$ 

2 - Montrer que les vecteurs ${ \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 }$ et ${ \bf \delta u } _ { 3 }$ forment une base de $\mathbb { R } ^ { 3 }$ . 

3 - Déterminer les coordonnées du vecteur x dans cette nouvelle base. 

## Tout espace non réduit au vecteur nul possède-t-il une base algébrique ?

Pour répondre à cette question, commençons par énoncer le résultat suivant. 

LEMME 8.1 Soit $E$ u n OC-espace vectoriel. Si ${ \mathcal G } = ( { \pmb v } _ { i } ) _ { i \in I }$ est une famille génératrice de E et ${ \mathcal { L } } = ( { \pmb { v } } _ { i } ) _ { i \in I ^ { \prime } }$ est une famille libre dans $E$ avec $I ^ { \prime } \subset I$ alors il existe (au moins} $I ^ { \prime \prime }$ tel que $I ^ { \prime } \subset I ^ { \prime \prime } \subset I$ et tel que $B = ( \boldsymbol { v } _ { i } ) _ { i \in I ^ { \prime \prime } }$ est une base algébrique de $E$ . 

U n premier corollaire d e c e résultat est que tout espace vectoriel non réduit au vecteur nul possède (au moins) une base algébrique. En efet, puisque l'espace E n 'est pas réduit à $\mathbf { 0 } _ { E }$ , il possède un vecteur x autre que le vecteur nul. I sufit alors d'appliquer le lemme 8 . 1 en prenant la famille libre $\mathcal { L }$ constituée uniquement du vecteur x et la famille génératrice $\mathscr { G }$ constituée de tous les vecteurs appartenant à E. 

Un commentaire s'impose. D 'un point de vue théorique, ce résultat est inté- ressant puisqu'il nous assure l 'existence d' (au moins) une base algébrique pour tout espace vectoriel non réduit au vecteur nul. En revanche, sa démonstration dans le cas général (J infini) , basée sur une version équivalente de l'axiome du choix (on l'admet) , ne nous donne aucune stratégie de calcul pour trouver les vecteurs de cette base. Elle est alors qualifiée de non constructive et, en ce sens, le résultat d'existence dans le cas où I est infini est décevant $\mathrm { d } ^ { \prime } \mathtt { u n }$ point de vue pratique. 

Dans le cas particulier où l'ensemble I est fini, la démonstration est constructive car basée sur un algorithme itératif fini. Donnons-la. Considérons un ensemble fini J, une famille génératrice $\mathcal { G } = ( \pmb { v } _ { i } ) _ { i \in I }$ et une famille libre ${ \mathcal { L } } = ( { \pmb v } _ { i } ) _ { i \in I ^ { \prime } }$ avec $I ^ { \prime } \subset I .$ . Le but est de montrer qu'il existe un ensemble $I ^ { \prime \prime }$ tel que $I ^ { \prime } \subset I ^ { \prime \prime } \subset I$ et $B = ( \pmb { v } _ { i } ) _ { i \in I ^ { \prime \prime } }$ base de E. Remarquons que $\mathscr { G }$ constitue une sur-famille finie de .C. La famille .C est donc elle-même finie. 

Commençons par initialiser l'algorithme comme suit . Pour cela, introduisons la famille $\mathcal { L } _ { 0 } = \mathcal { L }$ . La famille $\scriptstyle { \mathcal { L } } _ { 0 }$ est libre. Est-elle génératrice de l 'espace $E ?$ Si oui alors la base $\textstyle B = { \mathcal { L } } _ { 0 }$ convient. Intéressons-nous au cas où $\scriptstyle { \mathcal { L } } _ { 0 }$ n'est pas génératrice de E et procédons comme suit : 

Étape 1 : On construit à partir de ${ \mathcal { L } } _ { 0 }$ et d'un vecteur v pris dans $\mathcal { G }$ qui n'est pas combinaison linéaire des vecteurs de $\scriptstyle { \mathcal { L } } _ { 0 }$ , la sur-famille $\mathcal { L } _ { 1 } = ( \mathcal { L } _ { 0 } , v )$ Trouver ce vecteur v est toujours possible. En efet, supposer que tous les vecteurs de $\mathcal { G }$ sont combinaison linéaire des vecteurs de $\scriptstyle { \mathcal { L } } _ { 0 }$ signifierait que tous les vecteurs de $E ,$ qui sont combinaison linéaire des vecteurs de $\mathcal { G }$ puisque $\mathcal { G }$ est génératrice de $E )$ , sont combinaison linéaire des vecteurs de ${ \mathcal { L } } _ { 0 }$ et contredit le fait que la famille ${ \mathcal { L } } _ { 0 }$ n'est pas génératrice de $E .$ . Que pouvons-nous dire de la sur-famille $\mathcal { L } _ { 1 } ?$ Ainsi construite, elle est nécessairement libre puisque le vecteur v n'est pas combinaison linéaire des vecteurs de $\mathcal { L } _ { 0 } )$ mais est-elle génératrice de l 'espace $E ?$ Si oui alors la base $\boldsymbol { B } = \boldsymbol { \mathcal { L } } _ { 1 }$ convient . Si non, on poursuit la démonstration. 

- Étape 2 : On construit alors la sur-famille $\mathcal { L } _ { 2 } = ( \mathcal { L } _ { 1 } , v ^ { \prime } )$ où $\pmb { v } ^ { \prime }$ désigne un vecteur extrait de $\mathcal { G }$ qui $\boldsymbol { \mathrm { n ^ { \prime } } }$ est pas combinaison linéaire des vecteurs de $\mathcal { L } _ { 1 }$ 

À l'évidence, la sur-famille $\mathcal { L } _ { 2 }$ est libre. Si, de plus , elle est génératrice de E alors la démonstration est terminée (il sufit de prendre $\boldsymbol { B } = \mathcal { L } _ { 2 } )$ ) . Si elle ne l 'est pas alors il convient de réitéter le processus et passer à l 'étape 3 

On comprend donc l'agorithme itératif sur lequel est basée la démonstration : $\grave { \mathbf { a } }$ la k-ième étape, on construit une sur-famille $\mathcal { L } _ { k }$ à partir de la famille $\mathcal { L } _ { k - 1 }$ obtenue à l 'étape $k - 1$ et d'un vecteur pris dans Q qui n'est pas combinaison linéaire des vecteurs de $\mathcal { L } _ { k - 1 }$ · L'ensemble I étant fini, cet algorithme s'efectue nécessairement en un nombre fini K d'étapes. Ainsi , à l 'issue de la K-ième étape, la sur-famille $\mathcal { L } _ { K }$ est nécessairement libre et génératrice de l 'espace E. Il sufit alors de prendre $\boldsymbol { B } = \mathcal { L } _ { K }$ 

Un second corollaire du lemme 8.1 est le théorème suivant, dit de la base incom plète, dont la justification est immédiate en considérant la famille $\mathcal { G }$ constituée de tous les vecteurs de E dans le lemme 8. 1 . 

THÉORÈME 8.1 (Théorème de la base incomplète)
Si $\mathcal{L} = (\boldsymbol{v}_i)_{i\in I'}$ est une famille libre dans un espace vectoriel $E$ alors il existe au moins une base algébrique $\mathcal{B} = (\boldsymbol{v}_i)_{i\in I''}$ de $E$ telle que $I' \subset I''$ . 

## 8.4 Espace vectoriel de dimension finie

## 8.4.1 Définition d'un espace vectoriel de dimension finie

```txt
DÉFINITION 8.12 On dit qu'un espace vectoriel E est de dimension finie s'il possède une famille finie génératrice de E. Dans le cas contraire, on dit que l'espace est de dimension infinie. 
```

## Exemples

1. Il est clair que tout espace vectoriel possédant une base finie (à savoir une famille finie libre et génératrice de E) est nécessairement de dimension finie. Par exemple, $\mathbb { K } ^ { n }$ avec $n \in \mathbb { N } ^ { * }$ et $\mathbb { K } _ { n } [ X ]$ avec $n \in \mathbb { N }$ sont des IK-espaces de dimension finie. 

2. Considérons l'ensemble $\mathbb { K } [ X ]$ des polynômes à coeficients dans K Il n'existe pas de famille de $\mathbb { K } [ X ]$ qui soit à la fois finie et génératrice de $\mathbb { K } [ X ]$ . En efet , si $\mathcal { F }$ désigne une famille finie de $\mathbb { K } [ X ]$ , on pourra toujours exhiber un polynôme P de OC[X] qui ne s'écrit pas comme une combinaison linéaire de $\mathcal { F }$ (prendre par exemple $\bar { P } = X ^ { N + 1 }$ où N désigne le plus haut degré des polynômes appartenant à F) . Par conséquent, OC[X] est un OC-espace de dimension infinie. 

3. Soient E un OC-espace vectoriel et $v _ { 1 } , v _ { 2 } , \ldots , v _ { m }$ des vecteurs de E avec $m \in \mathbb { N } ^ { * }$ . L'espace E n'est pas nécessairement de dimension finie. En revanche, le sous-espace $F = \mathrm { V e c t } \left( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m } \right)$ est , lui , par construction, de dimension finie puisque les vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m }$ , appartenant tous à F, forment une famille finie génératrice de F. 

La proposition suivante exprime que si $E$ est de dimension finie alors de toute famille génératrice de $E ,$ on peut extraire une sous-famille qui est d 'une part libre (dans E) , et d'autre part encore génératrice de E. Elle exprime aussi que toutes les bases d'un même OC-espace ont même cardinal. Cela nous sera utile par la suite pour définir la dimension d 'un espace vectoriel (voir le § 8 .4 . 2) <sub>.</sub> 

PROPOSITION 8 . 1 0 Un OC- espace de dimension finie non réduit au vecteur nul possède au moins une base finie. Toutes les bases $d ' u n$ même espace de dimension finie ont même cardinal. 

Démonstration � Commençons par montrer qu'un OC-espace E de dimension finie, non réduit au vecteur nul, possède au moins une base finie. Supposer E de dimension finie signifie qu'il possède une famille finie génératrice de E. Notonsla $\mathcal { G } _ { m } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m } )$ . Cette famille n 'est pas nécessairement libre et ne définit donc pas obligatoirement une base de E. Il faut par conséquent considé rer les deux cas suivants . Si la famille $\mathcal { G } _ { m }$ est libre alors le résultat est démontré. En revanche, si la famille $\mathcal { G } _ { m }$ est liée alors cela signifie qu 'il existe un vecteur de $\mathcal { G } _ { m }$ qui est combinaison linéaire des autres vecteurs de $\mathcal { G } _ { m }$ · Supposons (sans perte de généralité) que ce vecteur soit $v _ { m }$ <sub>·</sub> D ' après la proposition 8 . 4 , la sousfamille $\mathcal { G } _ { m - 1 } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { m - 1 } )$ est encore génératrice de E. On répète alors le même raisonnement sur la famille $\mathcal { G } _ { m - 1 }$ et ainsi de suite jusqu 'à l'obtention à un rang $M \leqslant m$ d'une famille $\mathcal { G } _ { M }$ libre et génératrice de E . 

� Montrons maintenant que toutes les bases d'un même espace E de dimension finie ont même cardinal. Considérons pour cela $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ et $\mathcal { C } = ( \boldsymbol { \mathfrak { u } } _ { 1 } , \boldsymbol { \mathfrak { u } } _ { 2 } , \ldots , \boldsymbol { \mathfrak { u } } _ { p } )$ deux bases distinctes de E où on a noté $\operatorname { c a r d } ( B ) = n$ et card $( { \mathcal { C } } ) = p$ 

- On ne peut pas avoir $p > n$ . En efet , si on avait $p > n ,$ , alors les vecteurs $\mathbf { \Delta } u _ { 1 } , \mathbf { \Delta } u _ { 2 } , \ldots , \mathbf { \Delta } u _ { p }$ (ceux de C) constitueraient une famille de p vecteurs dans un espace engendré par n vecteurs avec n strictement inférieur à p. D'après le corollaire 8 2 , ils seraient alors nécessairement liés , ce qui est impossible puisque C est libre (c'est une base de E) . 

- De même, on ne peut pas avoir $n > p$ . Pour $\mathbf { s } ^ { \prime } \mathrm { e n }$ convaincre, il sufit d'utiliser le même raisonnement mais en inversant les rôles j oués par les bases !3 et C. Ainsi , $n > p$ signifie que les vecteurs $e _ { 1 } , e _ { 2 } , \ldots , e _ { n }$ (ceux de !3) forment une famille de n vecteurs dans un espace engendré par p vecteurs avec p strictement inférieur à n. Ils sont alors nécessairement liés (cela toujour d'après le corollaire 8. 2) . C 'est bien sûr impossible puisque la famille !3 est libre (c'est une base de E) 

Par conséquent , la seule possibilité est que l 'on ait $n = p , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - a - d i r e } }$ 

$$
\operatorname{card} (\mathcal {B}) = \operatorname{card} (\mathcal {C}).
$$

La démonstration est terminée. 

## <sub>8.4</sub>.2 Dimension d'un espace vectoriel

Puisque toutes les bases d 'un espace vectoriel de dimension finie ont même cardinal, la définition suivante a un sens . 

DÉFINITION 8 . 1 3 Soit E un espace vectoriel de dimension finie sur ][( non réduit au vecteur nul. On appelle dimension de $E$ et on note dimJK (E) , le cardinal d 'une base de E, c 'est- à-dire : 

$$
\dim_ {\mathbb {K}} (E) \stackrel {{d e f.}} {{=}} \operatorname{card} (\mathcal {B})
$$

où B désigne une base quelconque de E. On convient que dimJK $( \{ \mathbf { 0 } _ { E } \} ) \stackrel { d \epsilon f . } { = } 0$ 

On rappelle que le cardinal d'une famille finie $( { \pmb v } _ { i } ) _ { i \in I }$ de vecteurs de $E ,$ , indexée par un ensemble (fini) I, est défini comme le cardinal de l'ensemble $I , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } { - \dot { \mathrm { a } } } { - }$ d $\operatorname { r e } : \operatorname { c a r d } ( ( \pmb { v } _ { i } ) _ { i \in I } ) = \operatorname { c a r d } ( I )$ ) . 

## Exemples

1 Pour tout $n \in \mathbb { N } ^ { * }$ , la famille finie $( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ avec $\boldsymbol { e } _ { 1 } = ( 1 , 0 , \dots , 0 )$ $e _ { 2 } = ( 0 , 1 , \ldots , 0 ) , \ldots , e _ { n } = ( 0 , 0 , \ldots , 1 )$ est une base de $\mathbb { K } ^ { n }$ . Cette famille est constituée de n éléments. Par conséquent , 

$$
\dim_ {\mathbb {K}} \left(\mathbb {K} ^ {n}\right) = \operatorname{card} ((e _ {1}, e _ {2}, \dots , e _ {n})) = n.
$$

En particulier, lorsque n = 1 , dimJK $( \mathbb { K } ) \ = \ 1$ . On a donc : $\dim _ { \mathbb { Q } } ( \mathbb { Q } ) \ = \ 1$ 5 dimJR (IR) = 1 et dime (C) = 1 . 

2. Pour tout $z \in \mathbb { C } , z = \mathcal { R } \mathrm { e } ( z ) \times 1 + \mathcal { T } \mathrm { m } ( z ) \times \mathrm { i }$ avec $\mathcal { R } \mathbf { e } ( z ) \in \mathbb { R }$ et $\mathcal { T } \mathbf { m } ( z ) \in \mathbb { R }$ Cette décomposition est unique. La famille ( 1 , i) , constituée de 2 éléments, est donc une base du IR-espace vectoriel C et dimJR $( \mathbb { C } ) = \mathrm { c a r d } ( ( 1 , \mathrm { i } ) ) = 2$ 

3 . Pour tout $n \in \mathbb N ,$ l a famille finie $\left( 1 , X , X ^ { 2 } , \ldots , X ^ { n } \right)$ , constituée d e $n + 1$ éléments , est une base de $\mathbb { K } _ { n } [ X ]$ . Par conséquent, 

$$
\dim_ {\mathbb {K}} \left(\mathbb {K} _ {n} [ X ]\right) = \operatorname{card} \bigl (\bigl (1, X, X ^ {2}, \dots , X ^ {n} \bigr) \bigr) = n + 1.
$$

## Lien entre cardinal d'une famille génératrice ou libre et celui d'une base

Dans un espace de dimension finie, le cardinal de toute famille génératrice (respectivement libre) est minoré (respectivement majoré) par celui d'une base. Cela se vérifie très simplement de la manière suivante. 

� D'après la proposition 8 . 1 0 , on sait que de toute famille génératrice $\mathcal { G }$ d'un IK-espace $E$ de dimension finie $^ { n , }$ on peut extraire une base $_ B$ de $E$ et on a card $( { \mathcal { G } } ) \geqslant$ card (B) . Toujours d'après cette proposition, toutes les bases de $E$ ont même cardinal. On a donc $n = \operatorname { c a r d } \left( B \right)$ et on en déduit : 

$$
\operatorname{card} (\mathcal {G}) \geqslant n.
$$

En particulier, lorsque card $( { \mathcal { G } } ) = n ,$ , la famille $\mathcal { G }$ est elle-même une base de E. 

[: Par ailleurs , d'après le corollaire 8 . 2 , on sait que toute famille constituée d'au moins $n { + 1 }$ vecteurs dans un OC-espace E de dimension finie $_ n$ est nécessairement liée. Par contraposition, on peut écrire qu'une famille libre $\mathcal { L }$ d'un espace E d dimension finie n est constituée d'au plus n vecteurs. On a donc : 

$$
\operatorname{card} (\mathcal {L}) \leqslant n.
$$

En particulier, lorsque card $( { \mathcal { L } } ) = n ,$ , la famille $\mathcal { L }$ est elle-même une base de E. En efet , si $\mathcal { L }$ n 'était pas une base de E alors, d'après le théorème 8 1 de la base incomplète, on pourrait compléter cette famille en une base dont le cardinal serait strictement supérieur à n, ce qui est bien sûr impossible puisque toutes les bases ont le même nombre d'éléments, ici n. 

On résume ces résultats dans la proposition suivante. 

```txt
PROPOSITION 8.11 Soit E un K-espace de dimension finie n.
✗ Toute famille G génératrice de E vérifie card (G) ≥ n. En particulier, toute famille génératrice constituée de n vecteurs est une base de E.
✗ Toute famille L libre dans E vérifie nécessairement : card (L) ≤ n. En particulier, toute famille libre constituée de n vecteurs est une base de E. 
```

Remarque Pour toute famille $\mathcal { L }$ libre e t finie d'un espace E d e dimension finie non réduit au vecteur nul, il existe une base finie B de $E$ telle que $\mathcal { L } \subset B$ C 'est le thèorème 8 . 1 de la base incomplète. D ans le cas particulier où E est de dimension $^ { n , }$ cela signifie que si $\mathcal { L } = ( \boldsymbol { u } _ { 1 } , \boldsymbol { u } _ { 2 } , \ldots , \boldsymbol { u } _ { p } )$ est une famille libre avec $p < n ,$ alors on peut trouver n - p vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dotsc , \pmb { v } _ { n - p }$ de $E$ tels que la famille $\pmb { \cal B } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \ldots , \pmb { u } _ { p } , \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \ldots \pmb { v } _ { n - p } )$ soit une base de E. 

Intéressons-nous maintenant à la dimension d 'un sous-espace vectoriel d'un espace de dimension finie. 

P ROPOSITION 8 . 1 2 Tout sous-espace vectoriel F d 'un OC-espace vectoriel E de dimension finie est lui-même de dimension finie et 

$$
\dim_ {\mathbb {K}} (F) \leqslant \dim_ {\mathbb {K}} (E).
$$

En particulier, si dimoc (F) = dimoc (E) alors F = E . 

Démonstration $\geq \mathrm { S o i t } n = \dim _ { \mathbb { K } } ( E )$ . Supposons $F \neq \{ \mathbf { 0 } _ { E } \}$ le cas ${ \cal F } = \{ { \bf 0 } _ { E } \}$ est trivial . Il est clair que toute famille $\mathcal { L }$ libre dans F est nécessairement libre dans E puisque $F$ est un sous-espace de $E )$ , d'où card $( { \mathcal { L } } ) \leqslant n$ (d'après la proposition 8 . 1 1 ) . Parmi toutes les familles libres de $F ,$ choisissons une famille ayant le nombre maximal d'éléments possibles . Notons $\mathcal { L } _ { \mathrm { m a x } }$ une telle famille libre maximale. On a : 

$$
\operatorname{card} \left(\mathcal {L} _ {\max}\right) \leqslant n.
$$

Soit $p = \mathrm { c a r d } ( \mathcal { L } _ { \mathrm { m a x } } )$ · Cela signifie qu'une famille constituée de plus de $p$ vecteurs de $F$ est nécessairement liée. Tout vecteur x de $F$ est alors combinaison linéaire de la famille $\mathcal { L } _ { \mathrm { m a x } }$ car s 'il ne l'était pas , la sur-famille $( \mathcal { L } _ { \mathrm { m a x } } , \pmb { x } )$ serait bre, ce qui contredirait la propriété de maximalité de $\mathcal { L } _ { \mathrm { m a x } }$ · La famille libre $\mathcal { L } _ { \mathrm { m a x } }$ est donc génératrice de F. C 'est une base de $F _ { \cdot }$ . On a ainsi montré que le sous-espace $F$ était de dimension finie et que sa dimension était inférieure ou égale à celle de l'espace $E .$ 

1> Supposons maintenant que $\dim _ { \mathbb { K } } ( F ) \ : = \ : \dim _ { \mathbb { K } } ( E )$ . Soit B une base de $F$ La famille B est libre dans $F _ { : }$ , donc dans $E _ { : }$ , et elle engendre le sous-espace $F$ C 'est aussi une base de E puisque, par hypothèse, le nombre de vecteurs qu'elle contient est égal à $\dim _ { \mathbb { K } } ( E )$ . Par conséquent , elle engendre aussi l'espace $E ,$ autrement dit : ${ \mathrm { V e c t } } ( B ) = E$ , ce qui montre que $F$ et $E$ sont égaux puisque on a aussi $F = \mathrm { V e c t } ( B )$ D 

L'égalité des dimensions de deux sous-espaces d'un même OC-espace vectoriel ne permet pas de conclure que les deux sous-espaces sont égaux (par exemple, dans $\mathbb { K } ^ { 3 }$ , les deux sous-espaces $\mathbb { K } ( 1 , 0 , 1 )$ et $\mathbb { K } ( 0 , 1 , 0 )$ ne sont pas égaux, bien qu'ils soient tous les deux de dimension 1 ) . En revanche, comme le stipule la proposition 8 . 1 2 , si l'un des deux sous-espaces est inclus dans l'autre, alors l'égalité des dimensions implique l'égalité des sous-espaces . 

Remarque Soient E un OC-espace et $F , G$ deux sous-espaces de E tels que $F \subset G .$ . Alors F est aussi un sous-espace du OC-espace G. En particulier, 

- si G est de dimension finie alors tous ses sous-espaces sont aussi de dimension finie et $\dim _ { \mathbb { K } } ( F ) \leqslant \dim _ { \mathbb { K } } ( G )$ ; 

- si, de plus , les deux sous-espaces F et G sont de même dimension alors cela signifie nécessairement que ces deux sous-espaces sont identiques . 

Droite vectorielle, plan vectoriel et hyperplan vectoriel 

DÉFINITION 8.14 Soient E un K-espace vectoriel (de dimension non nécessairement finie) et F un sous-espace de E.

✗ Le sous-espace F est appelé droite vectorielle si dim $_{K}$ (F) = 1.

✗ Le sous-espace F est appelé plan vectoriel si dim $_{K}$ (F) = 2.

✗ En particulier, lorsque E est de dimension n ≥ 1, le sous-espace F est appelé hyperplan vectoriel si dim $_{K}$ (F) = n - 1. 

## Exemples

<sup>1</sup> . Soit $F$ le sous-espace de ${ \mathbb R } ^ { 3 }$ défini pa<sup>/19l</sup> 

$$
F = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3} \mid - x _ {1} - x _ {2} + x _ {3} = 0 \right\}.
$$

La représentation de $F$ est dite cartésienne. Soit $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ avec $x _ { 1 } \in \mathbb { R } ,$ $x _ { 2 } \in \mathbb { R } , x _ { 3 } \in \mathbb { R }$ , un vecteur appartenant à F. De $- x _ { 1 } - x _ { 2 } + x _ { 3 } = 0$ , il vient $x _ { 3 } = x _ { 1 } + x _ { 2 }$ . On en déduit : 

$$
(x _ {1}, x _ {2}, x _ {3}) = (x _ {1}, x _ {2}, x _ {1} + x _ {2}) = x _ {1} (1, 0, 1) + x _ {2} (0, 1, 1).
$$

Tout vecteur de $F$ s 'écrit comme une combinaison linéaire des deux vecteurs $\pmb { v } _ { 1 } = ( 1 , 0 , 1 )$ et $\pmb { v } _ { 2 } = ( 0 , 1 , 1 )$ , c'est-à-dire $F = \mathrm { V e c t } \left( v _ { 1 } , v _ { 2 } \right)$ , et les deux vec teurs ${ \pmb v } _ { 1 }$ et ${ \pmb v } _ { 2 }$ forment une famille libre. Ainsi , di $\boldsymbol { \mathrm { n } } _ { \mathbb { R } } ( F ) = 2$ . Le sous-espace $F$ est donc un plan vectoriel de $\mathbb { R } ^ { 3 } . \mathrm { { C } ^ { \prime } }$ est aussi un hyperplan vectoriel de ${ \mathbb { R } } ^ { 3 }$ 

2. Soit $G$ le sous-espace de $\mathbb { R } ^ { 4 }$ défini par 

$$
G = \left\{\left(x _ {1}, x _ {2}, x _ {1} + x _ {2}, 2 x _ {1} + x _ {2}\right) \text {   où   } x _ {1} \in \mathbb {R}, x _ {2} \in \mathbb {R} \right\}.
$$

La représentation de $G$ est dite paramétrique. Soit $( x _ { 1 } , x _ { 2 } , x _ { 1 } + x _ { 2 } , 2 x _ { 1 } + x _ { 2 } )$ avec $x _ { 1 } \in \mathbb { R } , x _ { 2 } \in \mathbb { R } ,$ un vecteur appartenant à G. On a : 

$$
(x _ {1}, x _ {2}, x _ {1} + x _ {2}, 2 x _ {1} + x _ {2}) = x _ {1} (1, 0, 1, 2) + x _ {2} (0, 1, 1, 1).
$$

Ainsi $G = \mathrm { V e c t } \left( u _ { 1 } , u _ { 2 } \right)$ avec ${ \pmb u } _ { 1 } = ( 1 , 0 , 1 , 2 )$ et ${ \pmb u } _ { 2 } = ( 0 , 1 , 1 , 1 )$ , et les deux vecteurs $\pmb { u } _ { 1 }$ et $\mathbf { \delta } \mathbf { u } _ { 2 }$ forment une famille libre. Ainsi, $\dim _ { \mathbb { R } } ( G ) = 2$ <sub>.</sub> Le sous-espace $G$ est donc un plan vectoriel de $\mathbb { R } ^ { 4 }$ , mais ce n'est pas un hyperplan vectoriel de $\mathbb { R } ^ { 4 }$ 

## 8.4.3 Rang d'une famille finie de vecteurs

DÉFINITION 8 . 1 5 Soient E un espace vectoriel sur OC et $\mathcal { F }$ une famille finie constituée de $p$ vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \ldots , \pmb { v } _ { p }$ de E. On appelle ra.ng de ${ \mathcal { F } } ,$ et $l ^ { \prime } o n$ note rg (.F) ou $\arg \left( { \pmb v } _ { 1 } , { \pmb v } _ { 2 } , \ldots , { \pmb v } _ { p } \right)$ , la dimension du sous- espace de $E$ engendré par $\mathcal { F }$ . En d 'autres termes, 

$$
\operatorname{rg} \left(\mathcal {F}\right) \stackrel {{d e f.}} {{=}} \dim_ {\mathbb {K}} \bigl (\operatorname{Vect} \left(\mathcal {F}\right) \bigr).
$$

La définition du rang d'une famille n'a de sens que pour une famille finie de vecteurs. Comme l'illustre l'exemple donné ci-après, déterminer le rang d'une famille finie $\mathcal { F }$ revient à extraire de $\mathcal { F }$ la plus grande (au sens de l 'inclusion) sous-famille libre dans E. Le rang de $\mathcal { F }$ est alors le cardinal de cette sous-famille libre maximale. La famille .F n'étant elle-même pas nécessairement libre, on a : 

$$
\operatorname{rg} (\mathcal {F}) \leqslant \operatorname{card} (\mathcal {F}).
$$

En particulier , si l'espace $E$ est de dimension finie alors tout sous-espace vectoriel de E ( a fortiori le sous-espace engendré par la famille $\mathcal { F } )$ est nécessairement de dimension inférieure ou égale $\dot { \mathrm { \ a \ d i m } } _ { \mathbb { K } } ( E )$ . Ainsi , 

$$
\operatorname{rg} (\mathcal {F}) \leqslant \min \left\{\dim_ {\mathbb {K}} (E), \operatorname{card} (\mathcal {F}) \right\}.
$$

On résume ces résultats dans la proposition suivante 

PROPOSITION 8 . 1 3 Soit E un OC-espace vectoriel $S i \ : \boldsymbol { v } _ { 1 } , \ : \boldsymbol { v } _ { 2 } , \ldots , \ : \boldsymbol { v } _ { p }$ désignent des vecteurs de E alors 

$$
\operatorname{rg} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \dots , \boldsymbol {v} _ {p}\right) \leqslant p.
$$

De plus, si E est de dimension finie avec dim $\mathbb { \kappa } ( E ) = n ,$ alors 

$$
\operatorname{rg} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \dots , \boldsymbol {v} _ {p}\right) \leqslant \min \{n, p \}.
$$

Exemple Dans $\mathbb { R } ^ { 4 }$ , la famille $\begin{array} { r c l } { \mathcal { F } } & { = } & { ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \pmb { v } _ { 3 } ) } \end{array}$ où $\begin{array} { r c l } { { { \pmb v } _ { 1 } } } & { { = } } & { { \left( 1 , 1 , 0 , - 1 \right) } } \end{array}$ $\pmb { v } _ { 2 } = ( 1 , 2 , 1 , 0 )$ et $\pmb { v } _ { 3 } = ( 3 , 5 , 2 , - 1 )$ est liée puisque $\boldsymbol { v } _ { 3 } = \boldsymbol { v } _ { 1 } + 2 \boldsymbol { v } _ { 2 }$ . D 'après la proposition 8 .4, on a : 

$$
\operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}\right).
$$

Il est facile de vérifier que la sous-famille $\mathcal { F } ^ { \prime } = ( v _ { 1 } , v _ { 2 } )$ est libre. C 'est donc une base du sous-espace Vect $\left( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \pmb { v } _ { 3 } \right)$ . D 'où $\arg \left( \mathcal { F } \right) = \operatorname { c a r d } \left( \mathcal { F } ^ { \prime } \right) = 2$ 

## 8.4.4 La méthode des zéros échelonés

La méthode des « zéros échelonnés » est une méthode qui permet de calculer le rang d'une famille de vecteurs d'un espace de dimension finie, et de fournir une base du sous-espace vectoriel engendré par cette famille de vecteurs. 

Commençons par énoncer le résultat suivant qui est une généralisation du ré- sultat de la proposition 8 . 5 (sa démonstration est laissée en exercice) . 

PROPOSITION 8.14 Soient E un K-espace de dimension n muni d'une base $\mathcal{B} = (e_1, e_2, \ldots, e_n)$ et $u_1, u_2, \ldots, u_r$ des vecteurs de E où $r \leqslant n$ , tels que
[\left\{\begin{array}{l}\boldsymbol{u}_1 = a_{11}\boldsymbol{e}_1 + a_{12}\boldsymbol{e}_2 + a_{13}\boldsymbol{e}_3 + \ldots + a_{1r}\boldsymbol{e}_r + \ldots + a_{1n}\boldsymbol{e}_n \\ \boldsymbol{u}_2 = a_{22}\boldsymbol{e}_2 + a_{23}\boldsymbol{e}_3 + \ldots + a_{2r}\boldsymbol{e}_r + \ldots + a_{2n}\boldsymbol{e}_n \\ \boldsymbol{u}_3 = a_{33}\boldsymbol{e}_3 + \ldots + a_{3r}\boldsymbol{e}_r + \ldots + a_{3n}\boldsymbol{e}_n \\ \vdots \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \text{$\cdot$}\\ \boldsymbol{u}_r = a_{rr}\boldsymbol{e}_r + \ldots + a_{rn}\boldsymbol{e}_n\end{array}\right.]
Si $a_{ii} \neq 0$ pour tout $i \in \{1, 2, 3, \ldots, r\}$ , alors les vecteurs $u_1, u_2, u_3, \ldots, u_r$ forment une famille libre dans $E$ et $\operatorname{rg}\big(u_1, u_2, u_3, \ldots, u_r\big) = r$ . 

La méthode des « zéros échelonnés » est basée sur le fait que le sous-espace engendré par une famille finie $\mathcal { F }$ est inchangé, et par voie de conséquence que sa dimension est inchangée, si l'on efectue sur les vecteurs de $\mathcal { F }$ les opérations suivantes : 

- si l'on échange l'ordre des vecteurs , 

- si l'on multiplie un vecteur par un scalaire non nul, 

- si l'on ajoute à un des vecteurs une combinaison linéaire des autres vecteurs 

La méthode consiste alors à efectuer ces opérations sur les vecteurs de $\mathcal { F }$ de telle sorte que l'on obtienne une nouvelle famille dont les vecteurs non nul possèdent la propriété de la proposition 8. 14. Cette nouvelle famille se prête ainsi mieux au calcul du rang puisqu'elle fait apparaître un système de zéros échelonnés. 

Illustrons la méthode sur l'exemple suivant . 

Exemple Considérons la famille $\mathcal { F } = ( v _ { 1 } , v _ { 2 } , v _ { 3 } )$ de $\mathbb { R } ^ { 4 }$ avec $\pmb { v } _ { 1 } = \left( 1 , 1 , 0 , - 1 \right)$ 7 $\pmb { v } _ { 2 } = ( 1 , 2 , 1 , 0 )$ et ${ \pmb v } _ { 3 } = ( 3 , 5 , 2 , - 1 )$ . Commençons par disposer ces vecteurs en lignes superposées : 

$$
\left\{ \begin{array}{r c l} \boldsymbol {v} _ {1} & = & (1, 1, 0, - 1) \\ \boldsymbol {v} _ {2} & = & (1, 2, 1, \quad 0) \\ \boldsymbol {v} _ {3} & = & (3, 5, 2, - 1) \end{array} \right..
$$

Intéressons-nous d'abord à la première colonne, le but étant de faire apparaître des zéros au-dessous du premier élément de la première colonne. On définit les trois vecteurs ${ \pmb v } _ { 1 } ^ { \prime } , { \pmb v } _ { 2 } ^ { \prime } , { \pmb v } _ { 3 } ^ { \prime }$ comme suit : 

$$
\left\{ \begin{array}{r c l r c l} \boldsymbol {v} _ {1} ^ {\prime} & = & \boldsymbol {v} _ {1} & = & (1, 1, 0, - 1) \\ \boldsymbol {v} _ {2} ^ {\prime} & = & \boldsymbol {v} _ {2} - \boldsymbol {v} _ {1} & = & (0, 1, 1, \quad 1) \\ \boldsymbol {v} _ {3} ^ {\prime} & = & \boldsymbol {v} _ {3} - 3 \boldsymbol {v} _ {1} & = & (0, 2, 2, \quad 2) \end{array} \right..
$$

Le sous-espace $F$ engendré par les trois vecteurs ${ \boldsymbol { v } } _ { 1 } , { \boldsymbol { v } } _ { 2 }$ et ${ \pmb v } _ { 3 }$ est aussi engendré par les trois vecteurs $\pmb { v } _ { 1 } ^ { \prime } , \pmb { v } _ { 2 } ^ { \prime }$ et $\pmb { v } _ { 3 } ^ { \prime }$ . En efet, 

$$
F = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2} - \boldsymbol {v} _ {1}, \boldsymbol {v} _ {3} - 3 \boldsymbol {v} _ {1}\right) = \operatorname{Vect} \left(\boldsymbol {v} _ {1} ^ {\prime}, \boldsymbol {v} _ {2} ^ {\prime}, \boldsymbol {v} _ {3} ^ {\prime}\right).
$$

Intéressons-nous maintenant à la deuxième colonne et faisons apparaître un zéro au-dessous du deuxième élément. On obtient 

$$
\left\{ \begin{array}{r c l r c l} \boldsymbol {v} _ {1} ^ {\prime \prime} & = & \boldsymbol {v} _ {1} ^ {\prime} & = & (1, 1, 0, - 1) \\ \boldsymbol {v} _ {2} ^ {\prime \prime} & = & \boldsymbol {v} _ {2} ^ {\prime} & = & (0, 1, 1, 1) \\ \boldsymbol {v} _ {3} ^ {\prime \prime} & = & \boldsymbol {v} _ {3} ^ {\prime} - 2 \boldsymbol {v} _ {2} ^ {\prime} & = & (0, 0, 0, 0) \end{array} \right..
$$

Là encore, le sous-espace engendré par les trois vecteurs ${ \pmb v } _ { 1 } ^ { \prime \prime } , \ { \pmb v } _ { 2 } ^ { \prime \prime }$ et $\pmb { v } _ { 3 } ^ { \prime \prime }$ est identique à celui engendré par les trois vecteurs $\pmb { v } _ { 1 } ^ { \prime } , \pmb { v } _ { 2 } ^ { \prime }$ et $\pmb { v } _ { 3 } ^ { \prime }$ : 

$$
\operatorname{Vect} \left(\pmb {v} _ {1} ^ {\prime}, \pmb {v} _ {2} ^ {\prime}, \pmb {v} _ {3} ^ {\prime}\right) = \operatorname{Vect} \left(\pmb {v} _ {1} ^ {\prime}, \pmb {v} _ {2} ^ {\prime}, \pmb {v} _ {3} ^ {\prime} - 2 \pmb {v} _ {2} ^ {\prime}\right) = \operatorname{Vect} \left(\pmb {v} _ {1} ^ {\prime \prime}, \pmb {v} _ {2} ^ {\prime \prime}, \pmb {v} _ {3} ^ {\prime \prime}\right) = \operatorname{Vect} \left(\pmb {v} _ {1} ^ {\prime \prime}, \pmb {v} _ {2} ^ {\prime \prime}\right)
$$

car $\pmb { v } _ { 3 } ^ { \prime \prime } = \mathbf { 0 } _ { \mathbb { R } ^ { 4 } }$ . On a donc $: F = \mathrm { V e c t } \left( \pmb { v } _ { 1 } ^ { \prime \prime } , \pmb { v } _ { 2 } ^ { \prime \prime } \right)$ . Les deux vecteurs $\pmb { v } _ { 1 } ^ { \prime \prime }$ et $\pmb { v } _ { 2 } ^ { \prime \prime }$ engendrent le sous-espace $F$ et ils forment une famille libre puisqu 'ils possèdent la propriété de la proposition 8. 14. Ils constituent donc une base de F. On a : 

$$
\operatorname{rg} \left(\mathcal {F}\right) = \dim_ {\mathbb {R}} \left(\operatorname{Vect} \left(\boldsymbol {v} _ {1} ^ {\prime \prime}, \boldsymbol {v} _ {2} ^ {\prime \prime}\right)\right) = \operatorname{card} ((\boldsymbol {v} _ {1} ^ {\prime \prime}, \boldsymbol {v} _ {2} ^ {\prime \prime})) = 2.
$$

La famille $\mathcal { F } = ( v _ { 1 } , v _ { 2 } , v _ { 3 } )$ s e révèle ainsi être une famille liée. De plus, l a relation de liaison entre les trois vecteurs ${ \boldsymbol { v } } _ { 1 } , { \boldsymbol { v } } _ { 2 }$ , V3 nous est donnée explicitement par la méthode. Elle s'obtient en efectuant à l 'envers les opérations utilisées. De $\pmb { v } _ { 3 } ^ { \prime \prime } = \mathbf { 0 } _ { \mathbb { R } ^ { 4 } }$ il vient 

$$
\boldsymbol {v} _ {3} ^ {\prime} - 2 \boldsymbol {v} _ {2} ^ {\prime} = \mathbf {0} _ {\mathbb {R} ^ {4}}
$$

• puisque $\pmb { v _ { 3 } ^ { \prime \prime } } = \pmb { v _ { 3 } ^ { \prime } } - 2 \pmb { v _ { 2 } ^ { \prime } } . \mathrm { ~ O r } , \pmb { v _ { 3 } ^ { \prime } } = \pmb { v _ { 3 } } - 3 \pmb { v _ { 1 } } \mathrm { ~ e t ~ } \pmb { v _ { 2 } ^ { \prime } } = \pmb { v _ { 2 } } - \pmb { v _ { 1 } }$ 0 <sub>b</sub> <sub>•</sub> <sub>•</sub> <sub>•</sub> <sub>.</sub> <sub>n o</sub> <sub>tient</sub> <sub>ams1 :</sub> 

$$
\boldsymbol {v} _ {3} - \boldsymbol {v} _ {1} - 2 \boldsymbol {v} _ {2} = \mathbf {0} _ {\mathbb {R} ^ {4}}
$$

c'est-à-dire : $\boldsymbol { v } _ { 3 } = \boldsymbol { v } _ { 1 } + 2 \boldsymbol { v } _ { 2 }$ 

## Disposition pratique et méthode systématique

Soit $\mathcal { F } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { p } )$ une famille constituée de p vecteurs appartenant à un OC-espace vectoriel E de dimension n. Décomposons chacun des vecteurs ${ \pmb v } _ { 1 }$ $\pmb { v } _ { 2 } , \ldots , \pmb { v } _ { p }$ dans une base (quelconque) $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ de $E$ : 

$$
\left\{ \begin{array}{r c l} \boldsymbol {v} _ {1} & = & a _ {1 1} \boldsymbol {e} _ {1} + a _ {1 2} \boldsymbol {e} _ {2} + \ldots + a _ {1 n} \boldsymbol {e} _ {n} \\ \boldsymbol {v} _ {2} & = & a _ {2 1} \boldsymbol {e} _ {1} + a _ {2 2} \boldsymbol {e} _ {2} + \ldots + a _ {2 n} \boldsymbol {e} _ {n} \\ \vdots & & \\ \boldsymbol {v} _ {p} & = & a _ {p 1} \boldsymbol {e} _ {1} + a _ {p 2} \boldsymbol {e} _ {2} + \ldots + a _ {p n} \boldsymbol {e} _ {n} \end{array} \right.
$$

et disposons les coordonnées de ces p vecteurs $\pmb { v } _ { 1 } , \ \pmb { v } _ { 2 } , \ \ldots , \ \pmb { v } _ { p }$ en lignes superposées. On obtient ainsi un tableau à p lignes et n colonnes . Notons $\tau _ { 0 }$ ce tableau : 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} & a _ {1 4} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} & a _ {2 4} & & a _ {2 n} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} & a _ {3 4} & & a _ {3 n} \\ \vdots & \vdots & \vdots & \vdots & & \vdots \\ a _ {p 1} & a _ {p 2} & a _ {p 3} & a _ {p 4} & & a _ {p n} \end{array} \right).
$$

Par commodité, on convient de noter chacune des trois opérations élémentaires que l'on efectue sur les lignes d'un même tableau comme suit : 

- lorsque l'on échange les lignes $\mathrm { L } _ { k }$ et $\mathrm { L } _ { k ^ { \prime } }$ , on note : $\mathbf { L } _ { k } \longleftrightarrow \mathbf { L } _ { k ^ { \prime } }$ ; 

- lorsque l'on multiplie la ligne $\mathrm { L } _ { k }$ par le scalaire a $\neq 0$ , on note : $\mathrm { L } _ { k } \longleftarrow \alpha \mathrm { L } _ { k }$ 

- lorsque l'on additionne la ligne $\beta \mathbf { L } _ { k ^ { \prime } }$ avec $\beta \in \mathbb { R } ,$ , à la ligne $\mathbf { L } _ { k }$ , on note : $\mathrm { L } _ { k } \longleftarrow \mathrm { L } _ { k } + \beta \mathrm { L } _ { k ^ { \prime } }$ 

Il est clair que l'écriture du tableau $\tau _ { 0 }$ dépend du choix de la base $_ B$ et que ce choix est arbitraire. En efet , au lieu de $\begin{array} { r } { B , } \end{array}$ nous pourrions choisir toute autre base obtenue à partir de $_ B$ par permutation de ses vecteurs. Un tel choix aurait pour efet une permutation de colonnes dans le tableau $\tau _ { 0 }$ . Nous nous autorisons ainsi d'éventuelles permutations de colonnes et pour signifier que l'on échange les colonnes $\mathrm { C } _ { k }$ et $\mathrm { C } _ { k ^ { \prime } }$ , on note : $\mathrm { C } _ { k } \longleftrightarrow \mathrm { C } _ { k ^ { \prime } }$ 

Lorsque tous les coeficients du tableau $\tau _ { 0 }$ sont nuls , cela signifie que tous les vecteurs $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dotsc , \pmb { v } _ { p }$ sont nuls. On en déduit alors que le rang de la famille $\mathcal { F }$ est nul. Supposons à présent que les coeficients de $\tau _ { 0 }$ ne sont pas tous nuls. Supposons en particulier $a _ { 1 1 } \neq 0$ , ce qui est touj ours possible en permutant les lignes entre elles et/ ou les colonnes entre elles . La première étape consiste, en utilisant les trois opérations élémentaires sur les lignes données ci-dessus, à faire apparaître $p - 1$ zéros dans la première colonne au-dessous de $a _ { 1 1 }$ . On peut procéder à l'élimination simultanée des coeficients $a _ { 2 1 } , \ : a _ { 3 1 } , \ : . . . , \ : a _ { p 1 }$ en efectuant sur les lignes $\mathrm { L } _ { 2 } , \mathrm { L } _ { 3 } , \ldots , \mathrm { L } _ { p }$ de $\tau _ { 0 }$ les opérations sui vantes <sub>:</sub> c2oJ 

$$
\forall \ell \in \{2, \dots , p \} \quad \mathrm{L} _ {\ell} \longleftarrow \mathrm{L} _ {\ell} - \frac {a _ {\ell 1}}{a _ {1 1}} \mathrm{L} _ {1}
$$

puisque $a _ { 1 1 } \neq 0$ , et on dit que l'on a utilisé le coeficient $a _ { 1 1 }$ comme pivot . À l 'issue de cette première étape, on obtient le tableau suivant : 

$$
\mathcal {T} _ {1} = \left( \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} & a _ {1 4} & & a _ {1 n} \\ 0 & a _ {2 2} ^ {\prime} & a _ {2 3} ^ {\prime} & a _ {2 4} ^ {\prime} & & a _ {2 n} ^ {\prime} \\ 0 & a _ {3 2} ^ {\prime} & a _ {3 3} ^ {\prime} & a _ {3 4} ^ {\prime} & & a _ {3 n} ^ {\prime} \\ \vdots & \vdots & \vdots & \vdots & & \vdots \\ 0 & a _ {p 2} ^ {\prime} & a _ {p 3} ^ {\prime} & a _ {p 4} ^ {\prime} & & a _ {p n} ^ {\prime} \end{array} \right).
$$

Si tous les coeficients $a _ { i j } ^ { \prime } , i \in \{ 2 , \dots , p \} , j \in \{ 2 , \dots , n \}$ , sont nuls alors on peut conclure directement que $\mathbf { r g } ( \mathcal { F } ) = 1$ . D ans le cas contraire, on doit poursuivre. Supposons $a _ { 2 2 } ^ { \prime } \neq 0 . ^ { ^ { ( 2 1 ) } }$ La deuxième étape consiste à éliminer les $p - 2$ coeficients $a _ { 3 2 } ^ { \prime } , \ldots , a _ { p 2 } ^ { \prime }$ situés dans la deuxième colonne au-dessous du coeficient $a _ { 2 2 } ^ { \prime }$ , ce qui s 'obtient en efectuant sur les lignes $\mathrm { L } _ { 3 } , \mathrm { L } _ { 4 } , \ldots , \mathrm { L } _ { p }$ du tableau $\mathcal { T } _ { 1 }$ les opérations suivantes 

$$
\forall \ell \in \{3, \dots , p \} \quad \mathrm{L} _ {\ell} \longleftarrow \mathrm{L} _ {\ell} - \frac {a _ {\ell 2} ^ {\prime}}{a _ {2 2} ^ {\prime}} \mathrm{L} _ {2}
$$

puisque $a _ { 2 2 } ^ { \prime } \neq 0$ . Cette fois-ci, c 'est le coeficient $a _ { 2 2 } ^ { \prime }$ qui a été utilisé comme pivot. À l'issue de cette deuxième étape, on obtient le tableau suivant : 

$$
\mathcal {T} _ {2} = \left( \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} & a _ {1 4} & & a _ {1 n} \\ 0 & a _ {2 2} ^ {\prime} & a _ {2 3} ^ {\prime} & a _ {2 4} ^ {\prime} & & a _ {2 n} ^ {\prime} \\ 0 & 0 & a _ {3 3} ^ {\prime \prime} & a _ {3 4} ^ {\prime \prime} & & a _ {3 n} ^ {\prime \prime} \\ \vdots & \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & a _ {p 3} ^ {\prime \prime} & a _ {p 4} ^ {\prime \prime} & & a _ {p n} ^ {\prime \prime} \end{array} \right).
$$

La discussion porte alors sur les coeficients $a _ { i j } ^ { \prime \prime } , i \in \{ 3 , \ldots , p \} , j \in \{ 3 , \ldots , n \}$ S 'ils sont tous nuls, on conclut que $\displaystyle \mathbf { r g } ( { \mathcal F } ) = 2 \mathbf { \dot { \varepsilon } }$ . Sinon, on réitère le processus. Et ainsi de suite jusqu'à l'obtention à l 'issue de l 'étape $r \mathrm { d }  ' \mathrm { u n }$ tableau $\mathcal { T } _ { r }$ de la 

forme 

$$
\mathcal {T} _ {r} = \left( \begin{array}{c c c c c} a _ {1 1} & * & & * & * \\ 0 & a _ {2 2} ^ {\prime} & & * & * \\ \vdots & \ddots & \ddots & \vdots & \vdots \\ 0 & & 0 & a _ {r r} ^ {(r - 1)} & * \\ 0 & & 0 & 0 & 0 \\ \vdots & & \vdots & \vdots & \vdots \\ 0 & & 0 & 0 & 0 \end{array} \right)
$$

1 fi où es coe Cients $a _ { 1 1 } , a _ { 2 2 } ^ { \prime } , \ldots , a _ { r r } ^ { ( r - 1 ) }$ sont tous non nu1 c 1 s . e sont es piv• ots. Les coeficients matérialisés par le symbole * sont quelconques. En procédant ainsi , on dit que l 'on a écrit le tableau $\tau _ { 0 }$ sous une forme échelonnée (celle du tableau $\textstyle { \mathcal { T } } _ { r } )$ . D'après la proposition 8 . 14, on déduit du tableau $\mathcal { T } _ { r }$ que $\mathbf { r g } ( { \mathcal { F } } ) = r$ 

Exemple Considérons la famille $\mathcal { F } = ( P _ { 1 } , P _ { 2 } , P _ { 3 } , P _ { 4 } )$ de $\mathbb { R } _ { 4 } [ X ]$ où 

$$
\left\{ \begin{array}{l c l} P _ {1} & = & 1 - X + X ^ {2} + X ^ {3} - X ^ {4} \\ P _ {2} & = & 2 - 2 X + 3 X ^ {2} + X ^ {4} \\ P _ {3} & = & - 1 + X + X ^ {2} + 2 X ^ {3} + X ^ {4} \\ P _ {4} & = & - 3 + 3 X + 2 X ^ {2} + X ^ {4} \end{array} \right..
$$

Pour calculer le rang de cette famille, commençons par disposer les coordonnées de chacun des polynômes $P _ { 1 } , P _ { 2 } , P _ { 3 }$ et $P _ { 4 }$ relativement à une base de $\mathbb { R } _ { 4 } [ X ]$ (la base canonique $B = \left( 1 , X , X ^ { 2 } , X ^ { 3 } , X ^ { 4 } \right)$ semble tout indiquée ici) dans le tableau $4 \times 5$ suivant : 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c c c} 1 & - 1 & 1 & 1 & - 1 \\ 2 & - 2 & 3 & 0 & 1 \\ - 1 & 1 & 1 & 2 & 1 \\ - 3 & 3 & 2 & 0 & 1 \end{array} \right).
$$

En efectuant sur le tableau $\tau _ { 0 }$ les trois opérations élémentaires $\mathrm { L } _ { 2 } \longleftarrow \mathrm { L } _ { 2 } { - 2 \mathrm { L } _ { 1 } }$ • $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } + \mathrm { L } _ { 1 }$ et $\mathrm { L } _ { 4 } \longleftarrow \mathrm { L } _ { 4 } + 3 \mathrm { L } _ { 1 }$ , on obtient le tableau $\mathcal { T } _ { 1 } ^ { \mathrm { i n t } }$ , et en permutant la deuxième et la troisième colonne de $\mathcal { T } _ { 1 } ^ { \mathrm { i n t } }$ , on obtient le tableau $\mathcal { T } _ { 1 }$ : 

$$
\mathcal {T} _ {1} ^ {\text {int}} = \left( \begin{array}{c c c c c} 1 & - 1 & 1 & 1 & - 1 \\ 0 & 0 & 1 & - 2 & 3 \\ 0 & 0 & 2 & 3 & 0 \\ 0 & 0 & 5 & 3 & - 2 \end{array} \right) \text {et} \mathcal {T} _ {1} = \left( \begin{array}{c c c c c} 1 & 1 & - 1 & 1 & - 1 \\ 0 & 1 & 0 & - 2 & 3 \\ 0 & 2 & 0 & 3 & 0 \\ 0 & 5 & 0 & 3 & - 2 \end{array} \right).
$$

Puis en efectuant sur l e tableau $\mathcal { T } _ { 1 }$ les deux opérations élémentaires $\mathrm { L } _ { 3 } \gets$ $\mathrm { L } _ { 3 } \mathrm { ~ - ~ } 2 \mathrm { L } _ { 2 }$ et $\mathrm { L } _ { 4 } \longleftarrow \mathrm { L } _ { 4 } - 5 \mathrm { L } _ { 2 }$ , on obtient le tableau $\mathcal { T } _ { 2 } ^ { \mathrm { i n t } }$ , et en efectuant l'opération $\mathrm { C } _ { 3 } \longleftrightarrow \mathrm { C } _ { 4 }$ sur $\mathcal { T } _ { 2 } ^ { \mathrm { i n t } }$ , on obtient le tableau $\mathcal { T } _ { 2 }$ : 

$$
\mathcal {T} _ {2} ^ {\text {int}} = \left( \begin{array}{c c c c c} 1 & 1 & - 1 & 1 & - 1 \\ 0 & 1 & 0 & - 2 & 3 \\ 0 & 0 & 0 & 7 & - 6 \\ 0 & 0 & 0 & 1 3 & - 1 7 \end{array} \right) \text {et} \mathcal {T} _ {2} = \left( \begin{array}{c c c c c} 1 & 1 & 1 & - 1 & - 1 \\ 0 & 1 & - 2 & 0 & 3 \\ 0 & 0 & 7 & 0 & - 6 \\ 0 & 0 & 1 3 & 0 & - 1 7 \end{array} \right).
$$

Enfin, en efectuant l'unique opération élémentaire $\begin{array} { r } { \mathrm { L } _ { 4 } \longleftarrow \mathrm { L } _ { 4 } - \frac { 1 3 } { 7 } \mathrm { L } _ { 3 } } \end{array}$ sur $\mathcal { T } _ { 2 }$ on obtient le tableau $\mathcal { T } _ { 3 } ^ { \mathrm { i n t } }$ , et en efectuant l 'opération élémentaire $\mathrm { C } _ { 4 } \longleftrightarrow \mathrm { C } _ { 5 }$ sur $\mathcal { T } _ { 3 } ^ { \mathrm { i n t } }$ , on obtient le tableau $\mathcal { T } _ { 3 }$ : 

$$
\mathcal {T} _ {3} ^ {\text {int}} = \left( \begin{array}{c c c c c} 1 & 1 & 1 & - 1 & - 1 \\ 0 & 1 & - 2 & 0 & 3 \\ 0 & 0 & 7 & 0 & 2 \\ 0 & 0 & 0 & 0 & - \frac {4 1}{7} \end{array} \right) \text {et} \mathcal {T} _ {3} = \left( \begin{array}{c c c c c} 1 & 1 & 1 & - 1 & - 1 \\ 0 & 1 & - 2 & 3 & 0 \\ 0 & 0 & 7 & 2 & 0 \\ 0 & 0 & 0 & - \frac {4 1}{7} & 0 \end{array} \right).
$$

La forme échelonnée du dernier tableau, $\mathcal { T } _ { 3 }$ , permet alors de conclure que $\mathbf { r g } { \left( P _ { 1 } , P _ { 2 } , P _ { 3 } , P _ { 4 } \right) } = 4$ 

EXERCICE 4 Dans $\mathbb { R } ^ { n } , n \in \mathbb { N } ^ { * }$ , muni de sa structure usuelle de JR-espace vectoriel , quel est le rang des familles suivantes ? 

$1 - \mathcal{F}_1 = \big((1, - 1, - 1), (1, 0, - 1), (1, 1, 0)\big);$ $2 - \mathcal{F}_2 = \big((1, 1, 0), (3, 2, 1), (2, - 1, 3)\big);$ $3 - \mathcal{F}_3 = \big((-2, 1, 1, 0, 2), (1, 3, - 2, 4, 4), (-3, 2, 2, 0, 0)\big);$ $4 - \mathcal{F}_4 = \big((b, a, a), (-a, - b, - a), (-a, - a, b)\big)$ avec $a$ et $b$ deux réels. 

## 8.5 Somme de sous-espaces vectoriels

Dans certaines situations, il arrive que l'on cherche à décomposer un vecteur x d 'un espace vectoriel E non pas par rapport à une base algébrique (c'est-à-dire par rapport à un ensemble ad 'hoc de vecteurs de E choisis indépendamment du vecteur x considéré) mais plutôt par rapport à certaines catégories de vecteurs. Par exemple, considérons l'ensemble E des applications de lR vers JR, c'est-à- dire $E = { \mathcal { A } } ( \mathbb { R } , \mathbb { R } )$ . Il s'agit d 'un lR-espace vectoriel. Désignons par F l'ensemble des applications paires et par $G$ celui des applications impaires : 

$$
\begin{array}{l} F = \big \{f \in \mathcal {A} \big (\mathbb {R}, \mathbb {R} \big) | \forall x \in \mathbb {R} f (x) = f (- x) \big \}, \\ G = \big \{f \in \mathcal {A} \big (\mathbb {R}, \mathbb {R} \big) | \forall x \in \mathbb {R} f (- x) = - f (x) \big \}. \end{array}
$$

Il est facile de vérifier que $F$ et G sont tous deux des sous-espaces de E. Il est possible d 'écrire toute application $f : \mathbb { R } \longrightarrow \mathbb { R }$ comme la somme d 'une application paire $g : \mathbb { R } \longrightarrow \mathbb { R }$ et d'une application impaire $h : \mathbb { R } \longrightarrow \mathbb { R }$ En efet, pour tout x E JR, on a : 

$$
f (x) = \underbrace {\left(f (x) + f (- x)\right) / 2} _ {= g (x)} + \underbrace {\left(f (x) - f (- x)\right) / 2} _ {= h (x)}
$$

où g est une application paire (puisque $\begin{array} { r } { g ( x ) = g ( - x ) } \end{array}$ pour tout $x \in \mathbb { R } )$ et h est une application impaire (puisque $h ( - x ) = - h ( x )$ pour tout $x \in \mathbb { R } )$ . On dit que l'espace E est la somme des deux sous-espaces F et G et on note $E = F + G $ Cela nous amène à définir de façon plus générale la somme de deux sous-espaces vectoriels. 

## 8.5.1 Some de deux sous-espaces vectoriels

DÉFINITION 8 . 1 6 Soient E un OC-espace et F, G deux sous-espaces de E . X La somme de F et G est le sous-espace de $E ,$ noté $F + G ,$ defini $p a r ^ { ^ { ( 2 2 ) } }$ 

$$
F + G \stackrel {d e f.} {=} \left\{\boldsymbol {x} _ {F} + \boldsymbol {x} _ {G} \mid \boldsymbol {x} _ {F} \in F, \boldsymbol {x} _ {G} \in G \right\}.
$$

X En particulier, la somme de F et G est dite directe si 

$$
\forall \boldsymbol {x} \in F + G \quad \exists ! \boldsymbol {x} _ {F} \in F \quad \exists ! \boldsymbol {x} _ {G} \in G \quad \boldsymbol {x} = \boldsymbol {x} _ {F} + \boldsymbol {x} _ {G}.
$$

Les vecteurs x F et $\pmb { x } _ { G }$ sont alors appelés les composants du vecteur x respectivement dans $F$ et dans $G$ et le sous- espace $F + G$ se note $F \oplus G$ 

X Enfin, on dit que F et G sont supplémentaires dans E si $F \oplus G = E .$ 

Pour apprécier pleinement la portée de ces nouvelles définitions, quelques commentaires s'imposent . Efectuer la somme de deux sous-espaces $F$ et $G ,$ c'est construire un nouveau sous-espace que l'on a noté $F + G )$ tel que, pour tout vecteur x appartenant à $F + G$ , il existe deux vecteurs , $\scriptstyle { \pmb { x } } _ { F }$ et $\pmb { x } _ { G }$ , le premier dans $F$ et le second dans $G ,$ tels que 

$$
\pmb {x} = \pmb {x} _ {F} + \pmb {x} _ {G}.
$$

Bien entendu, les deux vecteurs XF et $\pmb { x } _ { G }$ dépendent<sup><23l</sup> du vecteur x considéré. Ainsi, pour n'importe quel vecteur x appartenant à $F + G ,$ l'existence d'une telle décomposition est assurée. En revanche, rien n 'est dit sur son unicité. On apprécie maintenant pleinement 

- la définition d'une somme directe (qui nous assure l'unicité) ; 

- et celle de deux sous-espaces supplémentaires dans E (qui nous assure l 'existence et l'unicité pour n'importe quel vecteur de l'espace E tout entier) . 

Les définitions de somme, somme directe et sous-espaces supplémentaires se généralisent au cas de plus de deux sous-espaces ( cf. chapitre 1 2) . 

## Remarques

1 . Les deux sous-espaces $F$ et G de E constituent deux sous-espaces évidents du sous-espace $F + G .$ De plus , si $F$ et G sont de dimensions finies non nécessai rement égales) alors le sous-espace $F + G$ est lui-même de dimension finie et ce, même si l'espace E est de dimension infinie ! En efet, si $F$ (respectivement G) 

est de dimension finie alors il existe une famille $\mathcal { G } _ { F } \ ( \mathrm { r e s p . } \mathcal { G } _ { G } )$ génératrice de $F$ (resp . de G) et finie. La famille $\mathcal { G } _ { F + G }$ , constituée des vecteurs de $\mathcal { G } _ { F }$ et de ceux de $\mathcal { G } _ { G }$ , est alors génératrice de $F + G$ et elle est finie, ce qui montre que le sousespace $F + G$ est de dimension finie. Bien sûr, la famille génératrice $\mathcal { G } _ { F + G }$ ainsi construite n 'est pas nécessairement libre. Ce n'est donc pas obligatoirement une base de $F + G .$ On a ainsi : 

$$
\dim_ {\mathbb {K}} (F + G) \leqslant \operatorname{card} (\mathcal {G} _ {F + G}) = \operatorname{card} (\mathcal {G} _ {F}) + \operatorname{card} (\mathcal {G} _ {G}).
$$

En particulier, si $\mathcal { G } _ { F }$ et $\mathcal { G } _ { G }$ sont des bases respectives de $F$ et $G ,$ on obtient : 

$$
\dim_ {\mathbb {K}} (F + G) \leqslant \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G).
$$

2 . Tout sous-espace d'un JK-espace vectoriel E possède au moins un supplémentaire dans E. Ce dernier résultat est une conséquence directe du théorème 8. 1 d e l a base incomplète. 

Si l'espace E est de dimension finie alors on a le résultat suivant . 

PROPOSITION 8 . 1 5 Soient E un OC-espace de dimension finie et F, G deux sous- espaces de E . Si F et G sont supplémenta.ires dans E alors 

$$
\dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G).
$$

Démonstration Puisque E est de dimension finie, ses deux sous-espaces F et $G$ le sont aussi. Notons $p \ = \ \dim _ { \mathbb { K } } ( F )$ et $q \ = \ \dim _ { \mathbb { K } } ( G )$ . Considérons $B _ { F } = ( f _ { i } ) _ { 1 \leqslant i \leqslant p }$ une base de $F$ et ${ \pmb { { \cal B } } } _ { G } = ( { \pmb { { g } } } _ { i } ) _ { 1 \leqslant i \leqslant q }$ une base de $G .$ . Les deux sous-espaces $F$ et $G$ étant supplémentaires dans $E ,$ pour tout x appartenant à $E ,$ 

$$
\exists ! \boldsymbol {x} _ {F} \in F \quad \exists ! \boldsymbol {x} _ {G} \in G \quad \boldsymbol {x} = \boldsymbol {x} _ {F} + \boldsymbol {x} _ {G}.
$$

L e vecteur $\pmb { x } _ { F }$ appartenant à F, i l existe $( \alpha _ { 1 } , \ldots , \alpha _ { p } ) \in \mathbb { K } ^ { p }$ tel que $\begin{array} { r l } { \pmb { x } _ { F } } & { { } = } \end{array}$ $\alpha _ { 1 } f _ { 1 } + \ldots + \alpha _ { p } f _ { p }$ · De même, xe appartenant à $G ,$ il existe $( \beta _ { 1 } , \dots , \beta _ { q } ) \in \mathbb { K } ^ { q }$ tel que $\pmb { x } _ { G } = \beta _ { 1 } \pmb { g } _ { 1 } + . . . + \beta _ { q } \pmb { g } _ { q }$ . On a ainsi obtenu, pour tout $\qquad \mathbf { { \boldsymbol { x } } } \in E ,$ l'existence et l'unicité d 'un (p + q)-uplet $( \alpha _ { 1 } , \ldots , \alpha _ { p } , \beta _ { 1 } , \ldots , \beta _ { q } )$ de $\mathbb { K } ^ { p + q }$ tel que 

$$
\boldsymbol {x} = \alpha_ {1} \boldsymbol {f} _ {1} + \dots + \alpha_ {p} \boldsymbol {f} _ {p} + \beta_ {1} \boldsymbol {g} _ {1} + \dots + \beta_ {q} \boldsymbol {g} _ {q}.
$$

On en déduit, d'après la proposition 8.9 , que la famille $\boldsymbol { B } = \left( \boldsymbol { B } _ { F } , \boldsymbol { B } _ { G } \right)$ constitue une base de l'espace $E ,$ , et donc que 

$$
\dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G)
$$

$$
\text {   puisque   } \operatorname{card} (\mathcal {B}) = \operatorname{card} (\mathcal {B} _ {F}) + \operatorname{card} (\mathcal {B} _ {G}).
$$

Lorsque deux sous-espaces $F$ et $G$ sont supplémentaires dans un espace $E ,$ on ne peut en général pas extraire une base de $F$ et une base de G d'une base quelconque de E. En revanche, la base $\boldsymbol { B } = \left( \boldsymbol { B } _ { F } , \boldsymbol { B } _ { G } \right)$ considérée dans la démonstration de la proposition 8 . 1 5 a précisément été construite à partir d'une base $B _ { F }$ de $F$ et d'une base $B _ { G }$ de $G .$ En ce sens , elle est dite a.da.ptée à la décomposition $E = F \oplus G .$ 

## Remarques

1. Soit E un OC-espace vectoriel de dimension $n \geqslant 1$ . Il vient immédiatement de la proposition 8. 1 5 qu'un supplémentaire d 'un hyperplan vectoriel est nécessairement une droite vectorielle. 

2. On vérifie que tout sous-espace vectoriel de E contenant $F \cup G$ contient nécessairement $F + G$ . Ainsi , la somme $F + G$ s'avère être le plus petit sousespace (au sens de l'inclusion) contenant F U G. En d'autres termes : 

$$
\operatorname{Vect} (F \cup G) = F + G.
$$

De cette caractérisation, on en déduit que si $F \subset G$ a.lors $F + G = G .$ . De plus , l'union de deux ensembles étant commutative, la somme est commutative : $F + G = G + F$ 

Quelle(s) condition(s) deux sous-espaces doivent-ils remplir pour que leur some soit directe ? 

Pour répondre à cette question, considérons deux sous-espaces $F$ et $G$ d'un même OC-espace vectoriel E. Soit $x \in F + G$ . Supposons d'une part qu'il existe $( { \pmb x } _ { F } , { \pmb x } _ { G } ) \in F \times G$ tel que ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ , et supposons d'autre part qu 'il existe $( { \pmb x } _ { F } ^ { \prime } , { \pmb x } _ { G } ^ { \prime } ) \in F \times G$ tel que ${ \pmb x } = { \pmb x } _ { F } ^ { \prime } + { \pmb x } _ { G } ^ { \prime }$ . On a ainsi $\pmb { x } _ { F } + \pmb { x } _ { G } = \pmb { x } _ { F } ^ { \prime } + \pmb { x } _ { G } ^ { \prime } . \mathrm { \bf ~ D } ^ { \prime } \mathrm { \bf o u }$ 

$$
\underbrace {\boldsymbol {x} _ {F} - \boldsymbol {x} _ {F} ^ {\prime}} _ {\in F} = \underbrace {\boldsymbol {x} _ {G} ^ {\prime} - \boldsymbol {x} _ {G}} _ {\in G}.
$$

Remarquons que le vecteur ${ \pmb x } _ { F } - { \pmb x } _ { F } ^ { \prime }$ appartient à $F$ puisque $F$ est un sousespace de E. De même, le vecteur ${ \pmb x } _ { G } ^ { \prime } - { \pmb x } _ { G }$ appartient à G puisque G est un sous-espace de E. L'égalité entre les deux éléments ${ \pmb x } _ { F } - { \pmb x } _ { F } ^ { \prime }$ et ${ \pmb x } _ { G } ^ { \prime } - { \pmb x } _ { G }$ , le premier appartenant à $F ,$ , le second à $G ,$ implique nécessairement que ces deux éléments appartiennent à ! 'intersection de $F$ et $G$ : 

$$
\boldsymbol {x} _ {F} - \boldsymbol {x} _ {F} ^ {\prime} \in F \cap G \quad \text {   et   } \quad \boldsymbol {x} _ {G} ^ {\prime} - \boldsymbol {x} _ {G} \in F \cap G.
$$

Il $\mathbf { s } ^ { \prime } \mathrm { e n }$ déduit l 'unicité de Ja décomposition (c'est-à-dire $\pmb { x } _ { F } = \pmb { x } _ { F } ^ { \prime }$ et $\pmb { x } _ { G } = \pmb { x } _ { G } ^ { \prime } )$ lorsque l'intersection des deux sous-espaces $F$ et $G$ est réduite au vecteur nul. 

La condition $F \cap G = \left\{ \mathbf { 0 } _ { E } \right\}$ apparaît ainsi comme une condition sufisante assurant l 'unicité. Elle est également nécessaire. Pour le prouver, on utilise un raisonnement par contraposée : on suppose que $F \cap G \neq \{ \mathbf { 0 } _ { E } \}$ et on montre que la décomposition d'un vecteur x de $F + G \ \mathbf { n } ^ { \prime }$ est alors pas unique. Soient $\pmb { x } _ { F } \in F$ et $\pmb { x } _ { G } \in G$ tels que ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ . Puisque $F \cap G \neq \{ \mathbf { 0 } _ { E } \}$ , il existe un vecteur non nul, que l'on note w , appartenant à $F \cap G$ et on peut écrire : 

$$
\boldsymbol {x} = \underbrace {\boldsymbol {x} _ {F} + \boldsymbol {w}} _ {\in F} + \underbrace {\boldsymbol {x} _ {G} - \boldsymbol {w}} _ {\in G}
$$

avec ${ \pmb x } _ { F } + { \pmb w }$ appartenant à F et $\pmb { x } _ { G } - \pmb { w }$ appartenant à G car $F$ et $G$ sont deux sous-espaces vectoriels de $E ,$ et $( { \pmb x } _ { F } , { \pmb x } _ { G } ) \neq ( { \pmb x } _ { F } + { \pmb w } , { \pmb x } _ { G } - { \pmb w } )$ car w $\neq \mathbf { 0 } _ { E }$ , ce qui montre que tout vecteur de $F + G$ peut se décomposer sur $F$ et $G$ de deux manières distinctes 

On a ainsi trouvé une condition nécessaire et sufisante pour que la somme des deux sous-espaces $F$ et G soit directe. On peut énoncer la proposition suivante 

PROPOSITION 8 . 1 6 Soient E un OC-espace et F, G deux sous-espaces de E. Une condition nécessaire et sufisante pour que la somme de $F$ et $G$ soit directe est que leur intersection soit réduite au vecteur nul, c 'est- à- dire : 

$$
F \cap G = \{\mathbf {0} _ {E} \}.
$$

On déduit de la proposition 8 . 1 6 le corollaire suivant 

C O ROLLAIRE 8 . 3 Soient E un OC-espace et deux sous-espaces de $E .$ Une condition nécessaire et sufisante pour que les deux sous-espaces $F$ et G soient supplémentaires dans E est que, d 'une part, la somme de F et G soit égale à E et que, d 'autre part, l 'intersection de et $G$ soit réduite au vecteur nul. Autrement dit, on a l 'équivalence suivante : 

$$
E = F \oplus G \iff \left( \begin{array}{c c c} E = F + G & e t & F \cap G = \{\mathbf {0} _ {E} \} \end{array} \right).
$$

Illustrons ces résultats par quelques exemples . 

## Exemples

1 . La seule application de lR. dans lR. qui soit à la fois paire et impaire est l'application nulle (voir page 321 ) . En notant F l'ensemble des applications paires et G celui des applications impaires, cela signifie que 

$$
F \cap G = \left\{x \in \mathbb {R} \longmapsto 0 \in \mathbb {R} \right\}.
$$

D e plus , il a été établi que toute application de lR. dans lR. pouvait s'écrire comme la somme d 'une application paire et d'une application impaire. D 'après le corollaire 8.3, on en déduit que les deux sous-espaces $F$ et $G$ sont supplémentaires dans $\mathcal { A } ( \mathbb { R } , \mathbb { R } )$ , ce que l 'on note : 

$$
\mathcal {A} (\mathbb {R}, \mathbb {R}) = F \oplus G.
$$

2. Considérons dans ${ \mathbb R } ^ { 3 }$ les plans vectoriels $F$ et $G$ définis par 

$$
F = \mathbb {R} \times \mathbb {R} \times \{0 \} = \left\{\left(x _ {1}, x _ {2}, 0\right) \in \mathbb {R} ^ {3} \mid x _ {1} \in \mathbb {R}, x _ {2} \in \mathbb {R} \right\},
$$

$$
G = \mathbb {R} \times \{0 \} \times \mathbb {R} = \left\{\left(x _ {1}, 0, x _ {3}\right) \in \mathbb {R} ^ {3} \mid x _ {1} \in \mathbb {R}, x _ {3} \in \mathbb {R} \right\}.
$$

Déterminons le sous-espace $F + G .$ Soient $( x _ { 1 } , x _ { 2 } , 0 )$ avec $x _ { 1 } \in \mathbb { R }$ et $x _ { 2 } \in \mathbb { R }$ un vecteur de $F$ et $( y _ { 1 } , 0 , y _ { 3 } )$ avec $y _ { 1 } \in \mathbb { R }$ et $y _ { 3 } \in \mathbb { R }$ un vecteur de On a : 

$$
(x _ {1}, x _ {2}, 0) + (y _ {1}, 0, y _ {3}) = (x _ {1} + y _ {1}, x _ {2}, y _ {3}).
$$

En particulier, lorsque $y _ { 1 } = 0$ et lorsque $x _ { 1 }$ , x2 et y3 parcourent IR, le vecteur $( x _ { 1 } + y _ { 1 } , x _ { 2 } , y _ { 3 } )$ décrit tout l 'espace ${ \mathbb R } ^ { 3 }$ . On a donc : 

$$
F + G = \mathbb {R} ^ {3}.
$$

De plus, on vérifie facilement que $F \cap G = \mathbb { R } ( 1 , 0 , 0 )$ . Ainsi, la somme de $F$ et $G \ " \mathrm { n } ^ { \prime }$ est pas directe et , a fortiori, les deux sous-espaces $F$ et G ne sont pas supplémentaires dans ${ \mathbb R } ^ { 3 }$ 

3. Toujours dans ${ \mathbb R } ^ { 3 }$ , considérons les droites vectorielles $F = \mathbb { R } ( 1 , 0 , 0 )$ et $G = \mathbb { R } ( 0 , 1 , 0 )$ . Clairement , $F \cap G \ : = \ : \{ ( 0 , 0 , 0 ) \}$ . La somme de $F$ et $G$ est donc directe. $\mathrm { O n }$ la note alors F EB G au lieu de $F + G$ . Soient $( x _ { 1 } , 0 , 0 )$ avec $x _ { 1 } \in \mathbb { R }$ un vecteur de $F$ et $( 0 , y _ { 2 } , 0 )$ avec $y _ { 2 } \in \mathbb { R }$ un vecteur de G. On a 

$$
(x _ {1}, 0, 0) + (0, y _ {2}, 0) = (x _ {1}, y _ {2}, 0).
$$

Ainsi, lorsque $x _ { 1 }$ et $y _ { 2 }$ parcourent IR, le vecteur $( x _ { 1 } , y _ { 2 } , 0 )$ décrit tout le plan vectoriel $\mathbb { R } \times \mathbb { R } \times \{ 0 \}$ , d'où 

$$
F \oplus G = \mathbb {R} \times \mathbb {R} \times \{0 \}.
$$

Remarquons que le sous-espace F EB G n'est pas égal à l'espace ${ \mathbb R } ^ { 3 }$ . Les deux sous-espaces $F$ et G ne sont donc pas supplémentaires dans ${ \mathbb R } ^ { 3 }$ 

## 8.5.2 Cas de sous-espaces de dimensions finies

```latex
THÉORÈME 8.2 (de Grassmann)
Soient E un K-espace vectoriel et F, G deux sous-espaces de E. Si F et G sont de dimensions finies alors
 [ \dim_{\mathbb{K}}(F + G) = \dim_{\mathbb{K}}(F) + \dim_{\mathbb{K}}(G) - \dim_{\mathbb{K}}(F \cap G). ] 
```

Démonstration Les deux sous-espaces $F$ et G étant de dimensions finies (mais non nécessairement égales) , $F + G$ et $F \cap G$ le sont aussi . Afin d'alléger les écritures, notons H la somme des deux sous-espaces $F$ et G. Soit S un supplémentaire de $F \cap G$ dans G. 

� Montrons que F et S sont supplémentaires dans H. Commençons par montrer que $H = F + S$ . Soit $\pmb { x } \in H$ . Puisque $H = F + G ,$ , il existe $( { \pmb x } _ { F } , { \pmb x } _ { G } ) \in F \times G$ tel que ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G } . \ 0 \mathrm { r } , G$ est la somme (directe) de $F \cap G$ et S . Il existe donc $( { \pmb x } _ { F \cap G } , { \pmb x } _ { S } ) \in ( F \cap G ) \times S$ tel que $\pmb { x } _ { G } = \pmb { x } _ { F \cap G } + \pmb { x } _ { S }$ (cette décomposition est d'ailleurs unique car la somme de $F \cap G$ et S est directe) . On a donc : 

$$
\boldsymbol {x} = \underbrace {\boldsymbol {x} _ {F} + \boldsymbol {x} _ {F \cap G}} _ {\in F} + \boldsymbol {x} _ {S}
$$

avec, comme indiqué sous l'accolade, $\pmb { x } _ { F } + \pmb { x } _ { F \cap G } \in \pmb { F }$ car $F \cap G \subset F$ et $F$ sous-espace vectoriel de E. Le vecteur x se décompose ainsi comme la somme d'un vecteur appartenant à $F$ et d'un vecteur appartenant à S. Il appartient donc à $F + S _ { : }$ , montrant ainsi l'inclusion $H \subset F { + } S$ . Réciproquement , de $S \subset G$ (puisque S est un supplémentaire de $F \cap G$ dans G) il vient $F + S \subset F + G$ ${ \mathrm { O r } } , F + G = H $ . On a donc l'inclusion $F + S \subset H .$ . De la double inclusion on déduit $F + S = H$ . Montrons à présent que $F \cap S = \left\{ { \bf 0 } _ { E } \right\}$ . On a : 

$$
\begin{array}{r c l} F \cap S & = & F \cap (G \cap S) \quad \text { car }   S \subset G \\ & = & (F \cap G) \cap S \end{array}
$$

car l 'intersection est associative. Or, la somme des deux sous-espaces $F \cap G$ et S est directe puisque S est le supplémentaire de $F \cap G$ dans G. On a donc $( F \cap G ) \cap S = \{ \mathbf { 0 } _ { E } \}$ , d'où 

$$
F \cap S = \{\mathbf {0} _ {E} \}.
$$

O n a donc obtenu que $F + S = H$ et $F \cap S = \left\{ \mathbf { 0 } _ { E } \right\}$ , c'est-à-dire (d'après le corollaire 8.3) que $F \oplus S = H$ 

ç: Passons à présent aux dimensions. Les deux sous-espaces F et S étant supplémentaires dans H, on a, d'après la proposition 8 . 1 5 : 

$$
\dim_ {\mathbb {K}} (H) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (S).\tag{3}
$$

Les deux sous-espaces $F \cap G$ et S étant supplémentaires dans $G ,$ on a aussi, d'après la proposition 8 . 1 5 : 

$$
\dim_ {\mathbb {K}} (G) = \dim_ {\mathbb {K}} (F \cap G) + \dim_ {\mathbb {K}} (S).\tag{4}
$$

On en déduit alors , en combinant (3) et (4) , que 

$$
\dim_ {\mathbb {K}} (H) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G) - \dim_ {\mathbb {K}} (F \cap G),
$$

t l d ' ce qm ermme a emonstrat10n pmsque $H \overset { n o t . } { = } F + G .$ 

Une conséquence immédiate du thèorème de Grassmann est que si F et G sont deux sous-espaces de dimensions finies $\mathrm { d } ^ { \prime } \mathtt { u n }$ même OC-espace E tels que $F \cap G = \left\{ \mathbf { 0 } _ { E } \right\}$ alors : 

$$
\dim_ {\mathbb {K}} (F \oplus G) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G).
$$

## Exemples

1 . Dans $\mathbb { R } ^ { 3 }$ , considérons les deux plans vectoriels $F ~ = ~ \mathbb { R } \times \mathbb { R } \times \{ 0 \}$ et $G = \mathbb { R } \times \{ 0 \} \times \mathbb { R }$ On a vu que $F + G = \mathbb { R } ^ { 3 }$ et $F \cap G = \mathbb { R } ( 1 , 0 , 0 )$ . On a : 

$$
\underbrace {\dim_ {\mathbb {R}} (F + G)} _ {= 3} = \underbrace {\dim_ {\mathbb {R}} (F)} _ {= 2} + \underbrace {\dim_ {\mathbb {R}} (G)} _ {= 2} - \underbrace {\dim_ {\mathbb {R}} (F \cap G)} _ {= 1}.
$$

2 . Considérons les deux droites vectorielles $F = \mathbb { R } ( 1 , 0 , 0 )$ et $G = \mathbb { R } ( 0 , 1 , 0 )$ dans ${ \mathbb R } ^ { 3 }$ . On a vu que ${ \cal F } \cap { \cal G } = \{ ( 0 , 0 , 0 ) \}$ (la somme est donc directe ; on la note alors $F \oplus G )$ et $F \oplus G = \mathbb { R } \times \mathbb { R } \times \{ 0 \}$ et on vérifie que 

$$
\underbrace {\dim_ {\mathbb {R}} (F \oplus G)} _ {= 2} = \underbrace {\dim_ {\mathbb {R}} (F)} _ {= 1} + \underbrace {\dim_ {\mathbb {R}} (G)} _ {= 1}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/ee2a94790b439191c076dccd1ef6d26b685edc96bc4f9002475a99851a890e82.jpg)


GRASSMANN, Hermann Günther ( 1 809, Stettin en Prusse - 1877, Stettin) 

Mathématicien autodidacte, c'est en s'intéressant au phéno mène des marées qu'il a développé le calcul vectoriel et défini le concept (nouveau pour l'époque) d'espace vectoriel de dimension supérieure à 3 . Publiés pour la première fois en 1844 dans un premier traité intitulé Die lineale Ausdehnungslehre, ein neuer Zweig der M athematik, puis dans un second traité en 1862, ses travaux eurent en fait peu de succès car trop confus et il faudra attendre Giuseppe Peano pour formaliser plus clai rement la notion d'espace vectoriel. C'est à l'âge de 53 ans déçu par le manque d'intérêt que portait la communauté ma thématique de son temps à ses idées pourtant novatrices, que Grassmann se consacra à l'étude du Sanskrit. 

Le résultat suivant donne une condition sufisante qui s'avère très pratique pour montrer que deux sous-espaces sont supplémentaires dans un espace vectoriel dans le cas où cet espace est de dimension finie. 

COROLLAIRE 8 . 4 Soient E un OC- espace vectoriel de dimension finie et $F ,$ G deux sous-espaces de E . On a alors l 'implication suivante : 

$$
\left(\dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G) = \dim_ {\mathbb {K}} (E) e t F \cap G = \{\mathbf {0} _ {E} \}\right) \Longrightarrow F \oplus G = E.
$$

Démonstration L'espace E étant de dimension finie, tous ses sous-espaces sont aussi de dimensions finies . $\mathrm { C } '$ est en particulier le cas de $F , G , F \cap G$ et $F + G$ . En appliquant le théorème de Grassmann, de la première hypothèse, dimoc $( F ) + \dim _ { \mathbb { K } } ( G ) = \dim _ { \mathbb { K } } ( E )$ , il vient : 

$$
\dim_ {\mathbb {K}} (F + G) + \dim_ {\mathbb {K}} (F \cap G) = \dim_ {\mathbb {K}} (E).\tag{5}
$$

Utilisons à présent la deuxième hypothèse, $F \cap G = \left\{ \mathbf { 0 } _ { E } \right\}$ · On en déduit que $\mathrm { d i m } _ { \mathbb { K } } ( F \cap G ) = 0$ . De plus , d'après la proposition 8 . 1 6 , du fait que $F \cap G = \left\{ \mathbf { 0 } _ { E } \right\}$ il vient que l a somme des deux sous-espaces $F$ et $G$ est directe. Le sous-espace $F + G$ se note ainsi F œ G. L'égalité (5) s'écrit alors : 

$$
\dim_ {\mathbb {K}} (F \oplus G) = \dim_ {\mathbb {K}} (E).
$$

D'après la proposition 8 . 1 2 , puisque $F \oplus G$ est un sous-espace de $E _ { : }$ , de l 'égalité des dimensions on peut déduire l'égalité ensembliste $F \oplus G = E .$ D 

Remarque D'après la démonstration donnée ci-dessus, il est clair que l'on a aussi l'implication suivante : 

$$
\left(\dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (G) = \dim_ {\mathbb {K}} (E) \text {et} F + G = E\right) \implies F \oplus G = E.
$$

Exemple Considérons dans ${ \mathbb { R } } ^ { 3 }$ la droite vectorielle IR'.u et le plan vectoriel Vect $( { \pmb v } , { \pmb w } )$ c On suppose que u $\notin \mathrm { V e c t } ( \pmb { v } , \pmb { w } )$ . On vérifie facilement que $\mathbb { R } \pmb { u } \cap$ $\mathrm { V e c t } ( \pmb { v } , \pmb { w } ) = \{ \mathbf { 0 } _ { \mathbb { R } ^ { 3 } } \}$ . De plus , 

$$
\underbrace {\dim_ {\mathbb {R}} (\mathbb {R} \boldsymbol {u})} _ {= 1} + \underbrace {\dim_ {\mathbb {R}} (\operatorname{Vect} (\boldsymbol {v} , \boldsymbol {w}))} _ {= 2} = \underbrace {\dim_ {\mathbb {R}} (\mathbb {R} ^ {3})} _ {= 3}.
$$

Utilisant alors le corollaire 8.4, on en déduit que les sous-espaces $\mathbb { R } \mathbf { \pmb { u } }$ et Vect $( \pmb { v } , \pmb { w } )$ sont supplémentaires dans ${ \mathbb R } ^ { 3 }$ , ce que l'on note IR'.u $\oplus \operatorname { V e c t } ( \pmb { v } , \pmb { w } ) = \mathbb { R } ^ { 3 }$ 

EXERCICE 5 Dans $\mathbb { R } ^ { 4 }$ muni de sa structure usuelle de IR'.-espace vectoriel on considère les deux sous-espaces vectoriels suivants : 

$$
F = \operatorname{Vect} \big ((1, 2, 0, 1), (2, 1, 3, 1), (2, 4, 0, 2) \big),
$$

$$
G = \mathrm{Vect} \big ((1, 2, 1, 0), (- 1, \dot {1}, 1, 1), (2, - 1, 0, 1) \big).
$$

1 - Calculer dimJR (F). Trouver une base de F. Donner une représentation paramétrique de F. 

2 - Montrer que G constitue un hyperplan de $\mathbb { R } ^ { 4 }$ . Expliciter une base de G. Donner une représentation paramétrique et une représentation cartésienne de G. 

3 - Déterminer une base de $F + G$ et une base de $F \cap G$ 

## 8.6 Exercices de synthèse

EXERCICE 6 Soient E et F deux OC- espaces vectoriels de dimensions finies (non nécessairement égales) munis, respectivement, de la base $B _ { E } = ( e _ { 1 } , \ldots , e _ { n } )$ et de la base $B _ { F } = ( f _ { 1 } , \ldots , f _ { m } )$ 

1 - Montrer que la famille $B _ { E \times F }$ définie par 

$$
\mathcal {B} _ {E \times F} \stackrel {{d e f.}} {{=}} \left(\left(e _ {1}, \mathbf {0} _ {F}\right), \dots , \left(e _ {n}, \mathbf {0} _ {F}\right), \left(\mathbf {0} _ {E}, \boldsymbol {f} _ {1}\right), \dots , \left(\mathbf {0} _ {E}, \boldsymbol {f} _ {m}\right)\right)
$$

est une base de l 'espace produit $E \times F$ 

2 - En déduire que $\dim _ { \mathbb { K } } ( E \times F ) = \dim _ { \mathbb { K } } ( E ) + \dim _ { \mathbb { K } } ( F )$ 

<sub>E</sub>XERCICE 7 Soient $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ des éléments de � deux à deux distincts. 1 - On considère les polynômes Lo , $L _ { 1 } , \ldots , L _ { n }$ de $\mathbb { R } _ { n } [ X ]$ définis par : 

$$
\forall i\in \{0,1,\ldots ,n\} \quad \Big(\forall x\in \mathbb{R}\quad \widetilde{L}_{i}(x) = \prod_{\substack{j = 0\\ j\neq i}}^{n}\frac{x - x_{j}}{x_{i} - x_{j}}\Big).
$$

Ces polynômes s 'appellent polynômes caractéristiques (de Lagrange) associes aux nœuds $x _ { 0 } , \ x _ { 1 } , \ \ldots , \ x _ { n }$ · Montrer que $L _ { 0 } , \ L _ { 1 } , \ . . . , \ L _ { n }$ forment une base de $\mathbb { R } _ { n } [ X ]$ . Étant donnée une application $f : \mathbb { R } \longmapsto \mathbb { R } _ { \cdot }$ on note I1 l 'unique polynôme de $\mathbb { R } _ { n } [ X ]$ tel que $\widetilde { \Pi } _ { f } ( x _ { 0 } ) = f ( x _ { 0 } ) , \ldots , \widetilde { \Pi } _ { f } ( x _ { n } ) = f ( x _ { n } )$ · Le polynôme I f s 'appelle le polynôme d 'interpolation (de Lagrange) de f aux nœuds $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ 

2 - Soit $E = { \mathcal { A } } ( \mathbb { R } , \mathbb { R } )$ l 'ensemble des applications de � vers � muni de sa structure usuelle de �- espace vectoriel. On désigne par F l 'ensemble des applications $\varphi : \mathbb { R }  \mathbb { R }$ telles que 

$$
\varphi (x _ {0}) = \varphi (x _ {1}) = \dots = \varphi (x _ {n}) = 0,
$$

et par G l 'ensemble des applications polynomiales de � dans � de degré in férieur ou égal à n. Montrer que F et $G$ sont deux sous- espaces de E, puis montrer que $E = F \oplus G$ 

## 8. 7 Solution des exercices

## Solution de l'exercice 1

1 - Clairement , F est non vide puisqu'il contient $( 0 , 0 , 0 )$ . Soient ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 1 } )$ 1 $\pmb { y } = ( y _ { 1 } , y _ { 2 } , y _ { 1 } )$ deux vecteurs de F et $\alpha , \beta$ deux réels. Montrons que le vecteur $\alpha \pm \beta \mathbf { \mathscr { y } }$ appartient aussi à F. On $\mathbf { a } : \alpha \mathbf { x } + \beta \mathbf { y } = \left( z _ { 1 } , z _ { 2 } , z _ { 3 } \right)$ avec $z _ { 1 } = \alpha x _ { 1 } + \beta y _ { 1 }$ , $z _ { 2 } = \alpha x _ { 2 } + \beta y _ { 2 }$ et $z _ { 3 } = \alpha x _ { 3 } + \beta y _ { 3 }$ . De plus , 

$$
\begin{array}{r c l} {- z _ {1} - z _ {2} + z _ {3}} & = & {- (\alpha x _ {1} + \beta y _ {1}) - (\alpha x _ {2} + \beta y _ {2}) + (\alpha x _ {3} + \beta y _ {3})} \\ & = & {\alpha (- x _ {1} - x _ {2} + x _ {3}) + \beta (- y _ {1} - y _ {2} + y _ {3}) = 0} \end{array}
$$

$\mathrm { c a r } - x _ { 1 } - x _ { 2 } + x _ { 3 } = 0 = - y _ { 1 } - y _ { 2 } + y _ { 3 }$ (les deux vecteurs x et y appartiennent en efet à F) . Le vecteur $\alpha \pm \beta \pmb { y }$ appartient donc à F. 

2 - Le sous-ensemble G est non vide puisque $( 0 , 0 , 0 , 0 ) \in G$ . Soient x, y deux vecteurs de G et $\alpha , \beta$ deux réels . Puisque ${ \pmb x } \in G , { \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 1 } + x _ { 2 } , 2 x _ { 1 } + x _ { 2 } )$ avec $x _ { 1 } \in \mathbb { R }$ et $x _ { 2 } \in \mathbb { R }$ De même, puisque ${ \pmb y } \in G , { \pmb y } = ( y _ { 1 } , y _ { 2 } , y _ { 1 } + y _ { 2 } , 2 y _ { 1 } + y _ { 2 } )$ avec $y _ { 1 } \in \mathbb { R }$ et $y _ { 2 } \in \mathbb { R }$ On a : 

$$
\begin{array}{l} \alpha \pmb {x} + \beta \pmb {y} = \alpha (x _ {1}, x _ {2}, x _ {1} + x _ {2}, 2 x _ {1} + x _ {2}) + \beta (y _ {1}, y _ {2}, y _ {1} + y _ {2}, 2 y _ {1} + y _ {2}) \\ = (\alpha x _ {1} + \beta y _ {1}, \alpha x _ {2} + \beta y _ {2}, \alpha x _ {1} + \beta y _ {1} + \alpha x _ {2} + \beta y _ {2}, 2 (\alpha x _ {1} + \beta y _ {1}) + \alpha x _ {2} + \beta y _ {2}) \\ = (z _ {1}, z _ {2}, z _ {1} + z _ {2}, 2 z _ {1} + z _ {2}) \end{array}
$$

avec $z _ { 1 } = \alpha x _ { 1 } + \beta y _ { 1 } \in \mathbb { R }$ et $z _ { 2 } = \alpha x _ { 2 } + \beta y _ { 2 } \in \mathbb { R }$ , ce qui montre que le vecteur $\alpha \pm \beta \pmb { y }$ appartient à G. 

## Solution de l'exercice 2

Remarquons que, pour tout $k \in \mathbb N$ , les applications $x \in \mathbb { R } \longmapsto \exp ( \alpha _ { k } x ) \in \mathbb { R }$ et $x \in \mathbb { R } \longmapsto \sin ( \alpha _ { k } x ) \in \mathbb { R }$ sont indéfiniment dérivables sur IR. Elles appartiennent ainsi bien ${ \dot { \mathsf { a } } } \ { \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ 

1 - On procède en deux étapes. 

- La première étape consiste à montrer que les sous-familles finies de ${ \mathcal F } _ { \infty }$ de la forme $\mathcal { F } _ { n } = ( f _ { k } ) _ { 0 \leqslant k \leqslant n }$ avec $n \in \mathbb N ,$ sont libres. On procède pour cela par récurrence sur $^ { n . }$ Le cas $n = 0$ est immédiat . En efet , de l'égalité $\lambda _ { 0 } f _ { 0 } = 0 ,$ c'est-à-dire de $\lambda _ { 0 } \exp ( \alpha _ { 0 } x ) = 0$ où $_ x$ désigne un réel quelconque, on en déduit $\lambda _ { 0 } = 0$ . Supposons à présent la propriété vraie au rang n et montrons qu'elle est alors vraie au rang $n + 1$ , autrement dit , $\lambda _ { 1 } , \lambda _ { 2 } , . . . ,$ $\lambda _ { n + 1 }$ désignant des réels , montrons l 'implication suivante : 

$$
\left(\forall x \in \mathbb {R} \quad \sum_ {k = 0} ^ {n + 1} \lambda_ {k} \exp (\alpha_ {k} x) = 0\right) \quad \Longrightarrow \quad \lambda_ {0} = \dots = \lambda_ {n} = \lambda_ {n + 1} = 0.
$$

De 

$$
\forall x \in \mathbb {R} \quad \sum_ {k = 0} ^ {n + 1} \lambda_ {k} \exp (\alpha_ {k} x) = 0,\tag{6}
$$

il vient 

$$
\forall x \in \mathbb {R} \quad \lambda_ {n + 1} = - \sum_ {k = 0} ^ {n} \lambda_ {k} \exp \Big ((\alpha_ {k} - \alpha_ {n + 1}) x \Big).\tag{7}
$$

$_ { \mathrm { O r } , }$ par hypothèse, $( \alpha _ { n } ) _ { n \in \mathbb { N } }$ est strictement croissante. On a donc $\alpha _ { k } < \alpha _ { n + 1 }$ pour tout k $\in \{ 0 , 1 , \ldots , n \}$ et donc $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \exp \bigl ( ( \alpha _ { k } - \alpha _ { n + 1 } ) x \bigr ) = 0 } \end{array}$ pour tout $k \in \{ 0 , 1 , \ldots , n \}$ . On déduit alors de $( 7 )$ que $\lambda _ { n + 1 } = 0$ par passage à la limite. Ainsi , (6) se simplifie comme suit : 

$$
\forall x \in \mathbb {R} \quad \sum_ {k = 0} ^ {n} \lambda_ {k} \exp (\alpha_ {k} x) = 0.
$$

On en déduit alors que $\lambda _ { 0 } = . . . = \lambda _ { n } = 0$ grâce à l'hypothèse de récurrence. 

- La deuxième étape consiste à montrer que toutes les sous-familles finies de ${ \mathcal F } _ { \infty }$ sont libres. Il sufit pour cela de remarquer que si $\mathcal { F }$ est une sous-famille finie de ${ \mathcal F } _ { \infty }$ , il existe nécessairement une sur-famille finie de $\mathcal { F }$ de la forme de ${ \mathcal { F } } _ { n } . 0 \mathbf { r } ,$ nous venons de montrer que, pour tout $n \in \mathbb { N } ,$ , la famille ${ \mathcal { F } } _ { n }$ était libre. Ainsi , toute famille finie $\mathcal { F }$ est sous-famille d 'une famille libre . Toute sous-famille d 'une famille libre étant elle-même libre (voir proposition 8. 7) , on en déduit que $\mathcal { F }$ est libre . 

En résumé, nous avons montré que la famille infinie ${ \mathcal F } _ { \infty }$ est libre puisque toutes ses sous-familles finies sont libres . 

2 - Comme pour la question précédente, on procède en deux étapes. Seule la première étape est présentée. Soient $\lambda _ { 0 } , \ldots , \lambda _ { n } , \lambda _ { n + 1 }$ des réels tels que 

$$
\forall x \in \mathbb {R} \quad \sum_ {k = 0} ^ {n + 1} \lambda_ {k} \sin (\alpha_ {k} x) = 0.\tag{8}
$$

En dérivant deux fois on obtient : 

$$
\forall x \in \mathbb {R} - \sum_ {k = 0} ^ {n + 1} \lambda_ {k} \alpha_ {k} ^ {2} \sin (\alpha_ {k} x) = 0.\tag{9}
$$

Multiplions l'égalité (8) par $\alpha _ { n + 1 } ^ { 2 }$ , puis additionnons avec l'égalité (9) : 

$$
\forall x \in \mathbb {R} \quad \sum_ {k = 0} ^ {n} \lambda_ {k} (\alpha_ {n + 1} ^ {2} - \alpha_ {k} ^ {2}) \sin (\alpha_ {k} x) = 0.
$$

Il est à noter qu'en procédant ainsi, on a fait disparaître de la somme le terme d'inde $n + 1$ . En utilisant alors l'hypothèse de récurrence, on en déduit : 

$$
\lambda_ {0} (\alpha_ {n + 1} ^ {2} - \alpha_ {0} ^ {2}) = \ldots = \lambda_ {n} (\alpha_ {n + 1} ^ {2} - \alpha_ {n} ^ {2}) = 0,
$$

puis $\lambda _ { 0 } = . . . = \lambda _ { n } = 0$ car $\alpha _ { n + 1 } \neq \alpha _ { k }$ pour tout $k \in \{ 0 , \ldots , n \}$ . Finalement , en injectant ces résultats dans (8) , on obtient que $\lambda _ { n + 1 } \sin ( \alpha _ { n + 1 } x ) = 0$ pour tout $x \in \mathbb { R }$ , d 'où $\lambda _ { n + 1 } = 0$ (il sufit de choisir x de telle manière que sin $\left( \alpha _ { n + 1 } x \right)$ soit non nul) . 

## Solution de l'exercice 3

1 Soient $\boldsymbol { e } _ { 1 } = ( 1 , 0 , 0 ) , \boldsymbol { e } _ { 2 } = ( 0 , 1 , 0 )$ et $\boldsymbol { e } _ { 3 } = ( 0 , 0 , 1 )$ les trois vecteurs de la base canonique $\pmb { { \cal B } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ de ${ \mathbb R } ^ { 3 }$ . Les coordonnées $x _ { 1 } , x _ { 2 } , x _ { 3 }$ du vecteur $\pmb { x } = ( 1 , 1 , 1 )$ dans la base B sont $x _ { 1 } = 1 , x _ { 2 } = 1$ et $x _ { 3 } = 1$ car 

$$
(1, 1, 1) = (1, 0, 0) + (0, 1, 0) + (0, 0, 1) = e _ {1} + e _ {2} + e _ {3}.
$$

2 - L'espace vectoriel ${ \mathbb R } ^ { 3 }$ étant de dimension $^ { 3 , }$ il sufit de vérifier que la famille $\mathcal { C } = ( u _ { 1 } , u _ { 2 } , u _ { 3 } )$ est libre, autrement dit que la relation de liaison $\alpha { \pmb u } _ { 1 } + \beta { \pmb u } _ { 2 } +$ $\gamma \pmb { u } _ { 3 } = \mathbf { 0 } _ { \mathbb { R } ^ { 3 } }$ où $\alpha , \beta$ et $\gamma$ désignent trois réels , implique $\alpha = \beta = \gamma = 0 .$ . Soient $\alpha , \beta$ et î' trois réels. La relation de liaison $\mathbf { s } { \ ' } \mathrm { e c r i t }$ 

$$
\alpha (1, 1, 2) + \beta (1, - 1, 0) + \gamma (0, 0, - 1) = (0, 0, 0),
$$

ou encore $( \alpha + \beta , \alpha - \beta , 2 \alpha - \gamma ) = ( 0 , 0 , 0 )$ d'où, par identification, 

$$
\left\{ \begin{array}{r r r r r r} \alpha & + & \beta & & = & 0 \\ \alpha & - & \beta & & = & 0 \\ 2 \alpha & & & - & \gamma & = & 0 \end{array} \right.
$$

dont on déduit facilement $\alpha = \beta = \gamma = 0$ 

3 - Notons $x _ { 1 } ^ { \prime } , x _ { 2 } ^ { \prime } , x _ { 3 } ^ { \prime }$ les coordonnées de x dans la nouvelle base $\mathcal { C } = ( \boldsymbol { \mathsf { u } } _ { 1 } , \boldsymbol { \mathsf { u } } _ { 2 } , \boldsymbol { \mathsf { u } } _ { 3 } )$ $\begin{array} { r } { \mathrm { O n } \ \textbf { a } : \ \pmb { x } \ = \ x _ { 1 } ^ { \prime } \pmb { \bar { u } } _ { 1 } + x _ { 2 } ^ { \prime } \pmb { u } _ { 2 } + x _ { 3 } ^ { \prime } \pmb { u } _ { 3 } } \end{array}$ . D'après l a question 1 , o n a aussi : ${ \pmb x } = e _ { 1 } + e _ { 2 } + e _ { 3 }$ . Exprimons les vecteurs $e _ { 1 } , e _ { 2 } , e _ { 3 }$ en fonction des vecteurs ${ \pmb u } _ { 1 } , { \pmb u } _ { 2 } , { \pmb u } _ { 3 }$ . Puisque $\pmb { u } _ { 1 } = ( 1 , 1 , 2 ) , \pmb { u } _ { 2 } = ( 1 , - 1 , 0 ) , \pmb { u } _ { 3 } = ( 0 , 0 , - 1 )$ , on a : 

$$
\pmb {u} _ {1} = \pmb {e} _ {1} + \pmb {e} _ {2} + 2 \pmb {e} _ {3}, \quad \pmb {u} _ {2} = \pmb {e} _ {1} - \pmb {e} _ {2} \quad \mathrm{et} \quad \pmb {u} _ {3} = - \pmb {e} _ {3}.
$$

On en déduit : 

$$
\boldsymbol {e} _ {1} = \boldsymbol {u} _ {3} + \frac {1}{2} (\boldsymbol {u} _ {1} + \boldsymbol {u} _ {2}), \quad \boldsymbol {e} _ {2} = \boldsymbol {u} _ {3} + \frac {1}{2} (\boldsymbol {u} _ {1} - \boldsymbol {u} _ {2}) \quad \text { et } \quad \boldsymbol {e} _ {3} = - \boldsymbol {u} _ {3}.
$$

On obtient ainsi ${ \pmb x } = { \pmb e } _ { 1 } + { \pmb e } _ { 2 } + { \pmb e } _ { 3 } = { \pmb u } _ { 1 } + { \pmb u } _ { 3 }$ . Puisque ${ \pmb x } = x _ { 1 } ^ { \prime } { \pmb u } _ { 1 } + x _ { 2 } ^ { \prime } { \pmb u } _ { 2 } + x _ { 3 } ^ { \prime } { \pmb u } _ { 3 }$ par identification, on trouve $x _ { 1 } ^ { \prime } = 1 , x _ { 2 } ^ { \prime } = 0 \operatorname* { e t } x _ { 3 } ^ { \prime } = 1$ 

O n se gardera d'écrire que le vecteur x est égal au vecteur ( 1 , 0 , 1 ) . Il n 'en est rien . Les scalaires 1 , 0 et 1 sont simplement les coordonnées de x dans la nouvelle base C. D'ailleurs, le vecteur x ne peut pas être égal au vecteur $( 1 , 0 , 1 )$ puisque, tel qu'il a été défini, le vecteur x est le vecteur ( 1 , 1 , 1 ) . 

## Solution de l'exercice 4

1 - Soit $\mathcal { F } _ { 1 } = \big ( ( 1 , - 1 , - 1 ) , ( 1 , 0 , - 1 ) , ( 1 , 1 , 0 ) \big )$ . En efectuant successivement à partir du tableau $\tau _ { 0 }$ les opérations $\mathrm { L } _ { 2 } \longleftarrow \mathrm { L } _ { 2 } - \mathrm { L } _ { 1 } , \mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } - \mathrm { L } _ { 1 }$ (étape 1 ) , puis $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } - 2 \mathrm { L } _ { 2 }$ (étape 2) , on obtient les tableaux $\tau _ { 1 }$ e t $\mathcal { T } _ { 2 }$ suivants : 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c} 1 & - 1 & - 1 \\ 1 & 0 & - 1 \\ 1 & 1 & 0 \end{array} \right),   \mathcal {T} _ {1} = \left( \begin{array}{c c c} 1 & - 1 & - 1 \\ 0 & 1 & 0 \\ 0 & 2 & 1 \end{array} \right),   \mathcal {T} _ {2} = \left( \begin{array}{c c c} \framebox {1} & - 1 & - 1 \\ 0 & \framebox {1} & 0 \\ 0 & 0 & \framebox {1} \end{array} \right).
$$

On déduit de $\mathcal { T } _ { 2 }$ que $\deg ( \mathcal { F } _ { 1 } ) = 3$ 

2 - Soit $\mathcal { F } _ { 2 } = \big ( ( 1 , 1 , 0 ) , ( 3 , 2 , 1 ) , ( 2 , - 1 , 3 ) \big )$ . En efectuant successivement à partir du tableau $\tau _ { 0 }$ les opérations $\mathrm { L _ { 2 } } \longleftarrow \mathrm { L _ { 2 } } - 3 \mathrm { L _ { 1 } } , \mathrm { L _ { 3 } } \longleftarrow \mathrm { L _ { 3 } } - 2 \mathrm { L _ { 1 } }$ (étape 1 ) , puis $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } - 3 \mathrm { L } _ { 2 }$ (étape 2) , on obtient les tableaux $\tau _ { 1 }$ e t $\mathcal { T } _ { 2 }$ suivants : 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 3 & 2 & 1 \\ 2 & - 1 & 3 \end{array} \right),   \mathcal {T} _ {1} = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 0 & - 1 & 1 \\ 0 & - 3 & 3 \end{array} \right),   \mathcal {T} _ {2} = \left( \begin{array}{c c c} \framebox {1} & 1 & 0 \\ 0 & \framebox {- 1} & 1 \\ 0 & 0 & 0 \end{array} \right).
$$

On déduit de $\tau _ { 2 }$ que $\begin{array} { r } { \operatorname { r g } ( \mathcal { F } _ { 2 } ) = 2 . } \end{array}$ Remarquons que la dernière ligne de $\mathcal { T } _ { 2 }$ est nulle. Il s 'en déduit la relation liant les trois vecteurs $\pmb { v } _ { 1 } = ( 1 , 1 , 0 ) , \pmb { v } _ { 2 } = ( 3 , 2 , 1 )$ et ${ \pmb v } _ { 3 } = ( 2 , - 1 , 3 )$ , en efectuant à l'envers les opérations utilisées pour aboutir à ce résultat . En efet , en efectuant à partir de l'égalité : 

$$
\mathrm{L} _ {3} = 0
$$

l'opération $\mathrm { L } _ { 3 } \longrightarrow \mathrm { L } _ { 3 } - 3 \mathrm { L } _ { 2 }$ (opération inverse de celle efectuée à l'étape 2) , on obtient : $\mathrm { L } _ { 3 } - 3 \mathrm { L } _ { 2 } = 0 ,$ puis en efectuant à partir de cette égalité les deux opérations $\mathrm { L } _ { 2 } \longrightarrow \mathrm { L } _ { 2 } - 3 \mathrm { L } _ { 1 }$ et $\mathrm { L } _ { 3 } \longrightarrow \mathrm { L } _ { 3 } - 2 \mathrm { L } _ { 1 }$ (opérations inverses de celles efectuées à l 'étape 1 ) , on obtient : 

$$
\left(\mathrm{L} _ {3} - 2 \mathrm{L} _ {1}\right) - 3 \left(\mathrm{L} _ {2} - 3 \mathrm{L} _ {1}\right) = 0,
$$

c'est-à-dire : $\mathrm { L } _ { 3 } = - 7 \mathrm { L } _ { 1 } + 3 \mathrm { L } _ { 2 }$ . On obtient ainsi la relation de liaison : 

$$
\boldsymbol {v} _ {3} = - 7 \boldsymbol {v} _ {1} + 3 \boldsymbol {v} _ {2}.
$$

3 - Soit $\mathcal { F } _ { 3 } = \big ( ( - 2 , 1 , 1 , 0 , 2 ) , ( 1 , 3 , - 2 , 4 , 4 ) , ( - 3 , 2 , 2 , 0 , 0 ) \big )$ . En efectuant suc cessivement à partir du tableau $\tau _ { 0 }$ (où nous avons choisi de permuter directe ment les deux premiers vecteurs) 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c c c} 1 & 3 & - 2 & 4 & 4 \\ - 2 & 1 & 1 & 0 & 2 \\ - 3 & 2 & 2 & 0 & 0 \end{array} \right),
$$

les opérations 12 <- 12 + 21 1 , 13 <- 13 + 31 1 (étape 1 ) , puis l'opération $\mathrm { L } _ { 3 } \longleftarrow 7 \mathrm { L } _ { 3 } - 1 1 \mathrm { L } _ { 2 }$ (étape 2) , on obtient les tableaux 

$$
\mathcal {T} _ {1} = \left( \begin{array}{c c c c c} 1 & 3 & - 2 & 4 & 4 \\ 0 & 7 & - 3 & 8 & 1 0 \\ 0 & 1 1 & - 4 & 1 2 & 1 2 \end{array} \right),   \mathcal {T} _ {2} = \left( \begin{array}{c c c c c} \framebox {1} & 3 & - 2 & 4 & 4 \\ 0 & \framebox {7} & - 3 & 8 & 1 0 \\ 0 & 0 & \framebox {5} & - 4 & - 2 6 \end{array} \right).
$$

On déduit de $\mathcal { T } _ { 2 }$ que $\arg ( \mathcal { F } _ { 3 } ) = 3$ 

4 - Soit $\mathcal { F } _ { 4 } = \left( ( b , a , a ) , ( - a , - b , - a ) , ( - a , - a , b ) \right)$ avec $a \in \mathbb { R }$ et $b \in \mathbb { R }$ Il est clair que si $a = 0$ alors $\arg ( \mathcal { F } _ { 4 } ) = 3$ si $b \neq 0$ et $\mathrm { r g } ( \mathcal { F } _ { 4 } ) = 0$ si $b = 0 .$ . Supposons à présent $a \neq 0$ . Par commodité, commençons par multiplier la deuxième ligne et la troisième ligne du tableau $\mathcal { T } _ { 0 } ^ { \mathrm { i n t } }$ par $- 1$ , puis permutons la première ligne et la troisième ligne. On obtient le tableau $\tau _ { 0 }$ : 

$$
\mathcal {T} _ {0} ^ {\text {int}} = \left( \begin{array}{c c c} b & a & a \\ - a & - b & - a \\ - a & - a & b \end{array} \right), \qquad \mathcal {T} _ {0} = \left( \begin{array}{c c c} a & \bullet & - b \\ a & b & a \\ b & a & a \end{array} \right).
$$

En efectuant successivement à partir de $\tau _ { 0 }$ les opérations $\mathrm { L } _ { 2 } \longleftarrow \mathrm { L } _ { 2 } - \mathrm { L } _ { 1 }$ ${ \mathrm { L } } _ { 3 } \longleftarrow a { \mathrm { L } } _ { 3 } - b { \mathrm { L } } _ { 1 }$ (cette opération est permise puisque l'on a supposé a non nul) ; puis $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } + a \mathrm { L } _ { 2 }$ (étape 2) , on obtient les tableaux suivants : 

$$
\mathcal {T} _ {1} = \left( \begin{array}{c c c} a & a & - b \\ 0 & b - a & a + b \\ 0 & a ^ {2} - b a & a ^ {2} + b ^ {2} \end{array} \right), \quad \mathcal {T} _ {2} = \left( \begin{array}{c c c} a & a & - b \\ 0 & b - a & a + b \\ 0 & 0 & 2 a ^ {2} + a b + b ^ {2} \end{array} \right).
$$

Le discriminant $\Delta$ du trinôme $P ( b ) = b ^ { 2 } + a b + 2 a ^ { 2 }$ est strictement négatif puisque $\Delta = - 7 a ^ { 2 }$ avec $a \neq 0 .$ On en déduit $P ( b ) \neq 0$ pour tout $b \in \mathbb { R }$ On déduit alors du tableau $\mathcal { T } _ { 2 }$ que si $a \neq 0$ alors $\mathbf { r g } ( \mathcal { F } _ { 4 } ) = 3$ si $b \neq a ,$ , et $\mathrm { r g } ( \mathcal { F } _ { 4 } ) = 2$ si $b = a$ 

## Solution de l'exercice 5

d'où $\dim _ { \mathbb { R } } ( F ) \ : = \ : 2 .$ Le sous-espace $F$ est donc un plan vectoriel de $\mathbb { R } ^ { 4 }$ . Il se peut que l 'on n'ait pas remarqué la relation liant ${ \bf { u } } _ { 3 }$ et $\pmb { u } _ { 1 }$ . Dans ce cas , pour connaître le rang des trois vecteurs ${ \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 } , { \mathbf { } } u _ { 3 } .$ , et donc la dimension du sous-espace $F ,$ on peut utiliser la méthode des zéros échelonnés. Pour cela, on commence par ranger dans un tableau $\tau _ { 0 }$ les coordonnées (par rap port à une base de $\mathbb { R } ^ { 4 }$ ; prenons pour simplifier la base canonique) de ${ \mathbf { } } { \mathbf { } } { \mathbf { } } ^ { } { \mathbf { } } { \mathbf { } } u _ { 1 } , \mathrm { ~ } u _ { 2 }$ et $\mathbf { \delta } \mathbf { u } _ { 3 }$ . En efectuant alors à partir de $\tau _ { 0 }$ les deux opérations $\mathrm { L } _ { 2 } \longleftarrow \mathrm { L } _ { 2 } - 2 \mathrm { L } _ { 1 }$ $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } - 2 \mathrm { L } _ { 1 }$ , on obtient le tableau $\mathcal { T } _ { 1 }$ suivant : 

$$
\mathcal {T} _ {0} = \left( \begin{array}{c c c c} 1 & 2 & 0 & 1 \\ 2 & 1 & 3 & 1 \\ 2 & 4 & 0 & 2 \end{array} \right), \quad \mathcal {T} _ {1} = \left( \begin{array}{c c c c} 1 & 2 & 0 & 1 \\ 0 & - 3 & 3 & - 1 \\ 0 & 0 & 0 & 0 \end{array} \right).
$$

On déduit alors du tableau $\mathcal { T } _ { 1 }$ que $\mathrm { r g } ( { \pmb u } _ { 1 } , { \pmb u } _ { 2 } , { \pmb u } _ { 3 } ) = 2$ , ce qui nous indique que ${ \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 } , { \mathbf { } } u _ { 3 }$ sont liés. De plus, la dernière ligne de $\mathcal { T } _ { 1 }$ étant nulle, on en déduit que $\mathbf { \Delta } u _ { 3 } = 2 u _ { 1 }$ (il sufit pour cela d'efectuer l'opération ${ \mathrm { L } } _ { 3 } \longrightarrow { \mathrm { L } } _ { 3 } - 2 { \mathrm { L } } _ { 1 }$ correspondant à l 'inverse de celle que l'on a efectuée) . Le tableau $\mathcal { T } _ { 1 }$ nous ofre d'ailleurs une nouvelle base $B _ { F } ^ { \prime }$ du sous-espace $F$ : 

$$
\mathcal {B} _ {F} ^ {\prime} = \left(\boldsymbol {u} _ {1}, \boldsymbol {u} _ {2} - 2 \boldsymbol {u} _ {1}\right) = \big ((1, 2, 0, 1), (0, - 3, 3, - 1) \big).
$$

Soit $( x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 } )$ un vecteur de F. Puisque $\boldsymbol { B } _ { F }$ est une base de $F ,$ il existe un unique couple $( a , b )$ de $\mathbb { R } ^ { 2 }$ tel que 

$$
\begin{array}{r c l} (x _ {1}, x _ {2}, x _ {3}, x _ {4}) & = & a \pmb {u} _ {1} + b \pmb {u} _ {2} = a (1, 2, 0, 1) + b (2, 1, 3, 1) \\ & = & (a + 2 b, 2 a + b, 3 b, a + b). \end{array}
$$

On en déduit une représentation paramétrique de $F$ : 

$$
F = \left\{\left(a + 2 b, 2 a + b, 3 b, a + b\right) \text {   où   } a \in \mathbb {R}, b \in \mathbb {R} \right\}.
$$

Cette représentation n 'est bien sûr pas unique. En efet , en utilisant cette fois-ci que $B _ { F } ^ { \prime }$ est une base de $F ,$ , on peut aussi écrire qu'il existe un unique couple $( a ^ { \prime } , b ^ { \prime } )$ de $\textstyle \mathbb { R } ^ { 2 }$ tel que 

$$
(x _ {1}, x _ {2}, x _ {3}, x _ {4}) = a ^ {\prime} (1, 2, 0, 1) + b ^ {\prime} (0, - 3, 3, - 1) = \left(a ^ {\prime}, 2 a ^ {\prime} - 3 b ^ {\prime}, 3 b ^ {\prime}, a ^ {\prime} - b ^ {\prime}\right).
$$

D 'où $F = \left\{ \left( a ^ { \prime } , 2 a ^ { \prime } - 3 b ^ { \prime } , 3 b ^ { \prime } , a ^ { \prime } - b ^ { \prime } \right) \mathrm { o u } a ^ { \prime } \in \mathbb { R } , b ^ { \prime } \in \mathbb { R } \right\}$ 

2 - On note $\pmb { v } _ { 1 } = ( 1 , 2 , 1 , 0 ) , \pmb { v } _ { 2 } = ( - 1 , 1 , 1 , 1 )$ et $\pmb { v } _ { 3 } = ( 2 , - 1 , 0 , 1 )$ . On vérifie facilement que les vecteurs ${ \pmb v } _ { 1 } , ~ { \pmb v } _ { 2 } , ~ { \pmb v } _ { 3 }$ sont libres . Une base de $G$ est alors donnée par la famille 

$$
\mathcal {B} _ {G} = \left(\boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}, \boldsymbol {v} _ {3}\right) = \big ((1, 2, 1, 0), (- 1, 1, 1, 1), (2, - 1, 0, 1) \big),
$$

d'où dimrn: $\left( G \right) = 3 .$ , ce qui montre que G constitue un hyperplan vectoriel de $\mathbb { R } ^ { 4 }$ Soit $( x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 } )$ un vecteur appartenant à G. Puisque $B _ { G }$ est une base de $G ,$ il existe un unique triplet $( c , d , e ) \in \mathbb { R } ^ { 3 }$ tel que 

$$
\begin{array}{r c l} (x _ {1}, x _ {2}, x _ {3}, x _ {4}) & = & c \pmb {v} _ {1} + d \pmb {v} _ {2} + e \pmb {v} _ {3} \\ & = & c (1, 2, 1, 0) + d (- 1, 1, 1, 1) + e (2, - 1, 0, 1) \\ & = & (c - d + 2 e, 2 c + d - e, c + d, d + e). \end{array}
$$

Une représentation paramétrique de G s 'écrit alors : 

$$
G = \left\{\left(c - d + 2 e, 2 c + d - e, c + d, d + e\right) \text {   où   } c \in \mathbb {R}, d \in \mathbb {R}, e \in \mathbb {R} \right\}.
$$

Déterminer la représentation cartésienne de $G , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } }$ trouver quatre réels $\lambda _ { 1 } , \lambda _ { 2 }$ $\lambda _ { 3 } , \lambda _ { 4 }$ (dont un au moins est non nul) tels que $\lambda _ { 1 } x _ { 1 } + \lambda _ { 2 } x _ { 2 } + \lambda _ { 3 } x _ { 3 } + \lambda _ { 4 } x _ { 4 } = 0$ pour tout $( x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 } )$ appartenant à G. Pour les obtenir, il sufit de considérer en particulier les trois vecteurs $\mathbf { { \mathscr { v } } } _ { 1 } , \ \mathbf { { \mathscr { v } } } _ { 2 } , \ \mathbf { { \mathscr { v } } } _ { 3 }$ (ces vecteurs appartiennent à G puisqu 'ils engendrent $G )$ . On obtient ainsi le système (S) constitué de trois équations à quatre inconnues : 

$$
\left\{ \begin{array}{r r r r r r r r r} \lambda_ {1} & + & 2 \lambda_ {2} & + & \lambda_ {3} & & & = & 0 \\ - \lambda_ {1} & + & \lambda_ {2} & + & \lambda_ {3} & + & \lambda_ {4} & = & 0 \\ 2 \lambda_ {1} & - & \lambda_ {2} & & & + & \lambda_ {4} & = & 0 \end{array} \right..\tag{S}
$$

Traitons $\lambda _ { 4 }$ comme un paramètre. De (S) il vient $\lambda _ { 1 } = 0$ (il sufit d'additionner la première équation et la troisième équation, et de retrancher la deuxième équation) , puis $\lambda _ { 2 } = \lambda _ { 4 }$ et enfin $\lambda _ { 3 } = - 2 \lambda _ { 4 } . { \mathrm { ~ D } } ^ { \prime } { \mathrm { o } } { \dot { { \mathrm { u } } } }$ , en prenant $\lambda _ { 4 } = 1$ , 

$$
G = \left\{\left(x _ {1}, x _ {2}, x _ {3}, x _ {4}\right) \in \mathbb {R} ^ {4} \mid x _ {2} - 2 x _ {3} + x _ {4} = 0 \right\}.
$$

Nous aurions pu obtenir la représentation cartésienne de $G$ directement à partir de sa représentation paramétrique en remarquant que 

$$
\underbrace {(2 c + d - e)} _ {= x _ {2}} - 2 \underbrace {(c + d)} _ {= x _ {3}} + \underbrace {(d + e)} _ {= x _ {4}} = 0.
$$

$3 \mathrm { ~ - ~ } \mathrm { P a r }$ définition, u1 , u , U3 engendrent $F$ et $\mathbf { \psi } _ { v _ { 1 } , \ v _ { 2 } }$ , V3 engendrent G. Il s'en déduit que ${ \mathbf { } } u _ { 1 } , \ u _ { 2 } , \ u _ { 3 } , \ v _ { 1 } , \ v _ { 2 } , \ v _ { 3 }$ engendrent $F + G ,$ soit $F + G =$ Vect $( { \pmb u } _ { 1 } , { \pmb u } _ { 2 } , { \pmb u } _ { 3 } , { \pmb v } _ { 1 } , { \pmb v } _ { 2 } , { \pmb v } _ { 3 } )$ . Remarquons que le sous-espace $F + G$ est nécessairement de dimension inférieure ou égale à 4 car c'est un sous-espace de $\mathbb { R } ^ { 4 }$ Ainsi , parmi les six vecteurs ${ \mathbf { } } u _ { 1 } , u _ { 2 } , u _ { 3 } , v _ { 1 } , v _ { 2 } , v _ { 3 }$ , au moins deux sont liés aux autres. Il convient donc d'en enlever au moins deux. Mais lesquels ? D 'après ce qui précède, on peut enlever directement le vecteur $\mathbf { \delta } \mathbf { u } _ { 3 }$ puisqu 'il est colinéaire à $\pmb { u } _ { 1 }$ . Il convient à présent d'en enlever un autre, disons ${ \pmb v } _ { 3 }$ , choix tout à fait arbitraire ici mais heureux car il s'avère que les vecteurs $\mathbf { \Delta } u _ { 1 } , \mathbf { \Delta } u _ { 2 } , \mathbf { \Delta } v _ { 1 } , \mathbf { \Delta } v _ { 2 }$ forment une famille libre (cela se vérifie facilement en utilisant la méthode des zéros échelonnés) . On en déduit que dim $\displaystyle { \mathfrak { g } } ( F + G ) = 4 . \operatorname { O r }$ , le IR-espace $\mathbb { R } ^ { 4 }$ est lui même de dimension 4 On a donc : $F + G = \mathbb { R } ^ { 4 }$ . Une base de $F + G$ est , par exemple, 

$$
\mathcal {B} _ {F + G} = \left(\boldsymbol {u} _ {1}, \boldsymbol {u} _ {2}, \boldsymbol {v} _ {1}, \boldsymbol {v} _ {2}\right) = \big ((1, 2, 0, 1), (2, 1, 3, 1), (1, 2, 1, 0), (- 1, 1, 1, 1) \big).
$$

Bien sûr, toute base de $\mathbb { R } ^ { 4 }$ est aussi une base de $F { + } G . \operatorname { C }$ est le cas en particulier de la base canonique de $\mathbb { R } ^ { 4 }$ . D'après le théorème de Grassmann, 

$$
\underbrace {\dim_ {\mathbb {R}} (F + G)} _ {= 4} = \underbrace {\dim_ {\mathbb {R}} (F)} _ {= 2} + \underbrace {\dim_ {\mathbb {R}} (G)} _ {= 3} - \dim_ {\mathbb {R}} (F \cap G),
$$

d'où $\dim _ { \mathbb { R } } ( F \cap G ) = 1$ . Le sous-espace $F \cap G$ est donc une droite vectorielle de $\mathbb { R } ^ { 4 }$ . Pour obtenir une représentation paramétrique de $F \cap G ,$ , la méthode consiste à injecter une représentation paramétrique de $F$ dans la représentation cartésienne de G. Soit $( x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 } )$ un vecteur appartenant à $F \cap G$ il appartient ainsi à la fois $\texttt { \textbf { d } } F$ et à G. Puisqu 'il appartient à $F ,$ on a : $( x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 } ) \ = \ ( a + 2 b , 2 a + b , 3 b , a + b )$ avec $a \in \mathbb { R } , \ b \in \mathbb { R }$ De même, puisqu 'il appartient à G, il vérifie aussi $: x _ { 2 } - 2 x _ { 3 } + x _ { 4 } = 0$ On a ainsi : 

$$
(2 a + b) - 2 (3 b) + (a + b) = 0,
$$

c'est-à-dire : 3a - 4b = 0 ou encore : $b = 3 a / 4$ . On en déduit : 

$$
(x _ {1}, x _ {2}, x _ {3}, x _ {4}) = (5 a / 2, 1 1 a / 4, 9 a / 4, 7 a / 4).
$$

La représentation paramétrique de $F \cap G \ { \mathrm { s } } ^ { \prime } { \mathrm { \acute { e } c r i t } }$ alors : 

$$
F \cap G = \left\{\left(5 a / 2, 1 1 a / 4, 9 a / 4, 7 a / 4\right) \text {   où   } a \in \mathbb {R} \right\}
$$

et une base de $F \cap G$ est, par exemple, $B _ { F \cap G } = ( { \pmb w } )$ avec $\pmb { w } = ( 1 0 , 1 1 , 9 , 7 )$ que l'on obtient en prenant $a = 4$ . On écrit alors : $F \cap G = \mathbb { R } w .$ 

## Solution de l'exercice 6

1 - Montrons dans un premier temps que le famille $B _ { E \times F }$ est libre dans $E \times F$ Soient $\lambda _ { i } \in \mathbb { K } , 1 \leqslant i \leqslant n$ et $\mu _ { i } \in \mathbb { K } , 1 \leqslant i \leqslant m$ . Écrivons la relation de liaison 

$$
\sum_ {i = 1} ^ {n} \lambda_ {i} (\boldsymbol {e} _ {i}, \mathbf {0} _ {F}) + \sum_ {i = 1} ^ {m} \mu_ {i} (\mathbf {0} _ {E}, \boldsymbol {f} _ {i}) = (\mathbf {0} _ {E}, \mathbf {0} _ {F})
$$

qui s'écrit aussi : 

$$
\left(\sum_ {i = 1} ^ {n} \lambda_ {i} e _ {i}, \sum_ {i = 1} ^ {m} \mu_ {i} f _ {i}\right) = (\mathbf {0} _ {E}, \mathbf {0} _ {F}).
$$

Par identification, on obtient : 

$$
\sum_ {i = 1} ^ {n} \lambda_ {i} \boldsymbol {e} _ {i} = \mathbf {0} _ {E} \quad \text {et} \quad \sum_ {i = 1} ^ {m} \mu_ {i} \boldsymbol {f} _ {i} = \mathbf {0} _ {F}.
$$

On déduit de l'égalité de gauche que $\lambda _ { 1 } = . . . = \lambda _ { n } = 0$ car la famille $\boldsymbol { B } _ { E }$ est libre dans E (puisque c'est une base de $E )$ . De même, on déduit de l'égalité de droite que $\mu _ { 1 } = . . . = \mu _ { m } = 0$ car la famille $\boldsymbol { B } _ { F }$ est libre dans $F$ (puisque c'est une base de $F )$ . Montrons maintenant que la famille $B _ { E \times F }$ est génératrice du OC-espace produit $E \times F .$ . Soit $( { \pmb x } _ { E } , { \pmb x } _ { F } )$ un élément de $E \times F .$ . Puisque la famille $\boldsymbol { B } _ { E }$ est une base de $E ,$ elle engendre E. Ainsi, il existe $( \lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { n } ) \in \mathbb { K } ^ { n }$ tel que $\pmb { x } _ { E } = \lambda _ { 1 } \pmb { e } _ { 1 } + \lambda _ { 2 } \pmb { e } _ { 2 } + . . . + \lambda _ { n } \pmb { e } _ { n }$ . De même, puisque $\boldsymbol { B } _ { F }$ est une base de $F ,$ elle engendre $F .$ . Ainsi , il existe $( \mu _ { 1 } , \mu _ { 2 } , \ldots , \mu _ { m } ) \in \mathbb { K } ^ { m }$ tel que $\mathbf { \mathcal { x } } _ { F } =$ $\mu _ { 1 } \pmb { f } _ { 1 } + \mu _ { 2 } \pmb { f } _ { 2 } + . . . + \mu _ { m } \pmb { f } _ { m }$ O n peut alors écrire : 

$$
\begin{array}{r c l} (\boldsymbol {x} _ {E}, \boldsymbol {x} _ {F}) & = & \left(\sum_ {i = 1} ^ {n} \lambda_ {i} \boldsymbol {e} _ {i}, \sum_ {i = 1} ^ {m} \mu_ {i} \boldsymbol {f} _ {i}\right) = \left(\sum_ {i = 1} ^ {n} \lambda_ {i} \boldsymbol {e} _ {i}, \mathbf {0} _ {F}\right) + \left(\mathbf {0} _ {E}, \sum_ {i = 1} ^ {m} \mu_ {i} \boldsymbol {f} _ {i}\right) \\ & = & \sum_ {i = 1} ^ {n} \lambda_ {i} (\boldsymbol {e} _ {i}, \mathbf {0} _ {F}) + \sum_ {i = 1} ^ {m} \mu_ {i} (\mathbf {0} _ {E}, \boldsymbol {f} _ {i}), \end{array}
$$

ce qui montre que tout vecteur de $E \times F$ est combinaison linéaire des vecteurs de $B _ { E \times F }$ ; la famille $B _ { E \times F }$ est donc génératrice de $E \times F$ 

2 - On a card $\begin{array} { r } { \left( \mathcal { B } _ { E \times F } \right) = \mathrm { c a r d } \left( \mathcal { B } _ { E } \right) + \mathrm { c a r d } \left( \mathcal { B } _ { F } \right) = n + m } \end{array}$ . Nous avons montr à la question précédente que la famille $B _ { E \times F }$ était une base de $E \times F , \ 0 \mathrm { n }$ a donc : 

$$
\dim_ {\mathbb {K}} (E \times F) = \operatorname{card} \left(\mathcal {B} _ {E \times F}\right) = n + m,
$$

d'où dimoc $( E \times F ) \ = \ \dim _ { \mathbb { K } } ( E ) + \dim _ { \mathbb { K } } ( F )$ puisque $\begin{array} { r } { n \ = \ \dim _ { \mathbb { K } } ( E ) } \end{array}$ et $m = \dim _ { \mathbb { K } } ( F )$ 

## Solution de l'exercice 7

1 - Rappelons que $\mathbb { R } _ { n } [ X ]$ est un espace vectoriel de dimension $n + 1$ . Ainsi , pour montrer que les polynômes $L _ { 0 } , L _ { 1 } , . . . , L _ { n }$ forment une base de $\mathbb { R } _ { n } [ X ]$ il sufit de vérifier qu 'ils forment une famille libre dans $\mathbb { R } _ { n } [ X ]$ , autrement dit que la relation de liaison $\alpha _ { 0 } L _ { 0 } + \alpha _ { 1 } L _ { 1 } + . . . + \alpha _ { n } L _ { n } = 0$ où $\alpha _ { 0 } , \alpha _ { 1 } , \ldots , \alpha _ { n }$ désignent des réels, implique que $\alpha _ { 0 } = \alpha _ { 1 } = \ldots = \alpha _ { n } = 0 \quad$ . Considérons donc $\alpha _ { 0 } , \alpha _ { 1 } , \ldots , \alpha _ { n }$ dans lR et supposons que 

$$
\alpha_ {0} L _ {0} + \alpha_ {1} L _ {1} + \dots + \alpha_ {n} L _ {n} = 0,
$$

c'est-à-dire que 

$$
\forall x \in \mathbb {R} \quad \alpha_ {0} \widetilde {L} _ {0} (x) + \alpha_ {1} \widetilde {L} _ {1} (x) + \ldots + \alpha_ {n} \widetilde {L} _ {n} (x) = 0.\tag{10}
$$

Soit $\ell \in \{ 0 , 1 , \ldots , n \}$ . Considérons en particulier $x = x _ { \ell }$ . On a $\widetilde { L } _ { i } ( x _ { \ell } ) = 0$ pour tout entier $i \in \{ 0 , 1 , \ldots , n \} \setminus \{ \ell \}$ et $\widetilde L _ { \ell } ( x _ { \ell } ) = 1$ Par conséquent , en prenant $x = x _ { \ell }$ dans ( 10) on obtient $\alpha _ { \ell } = 0 .$ En répétant ce raisonnement pour tout $\ell \in \{ 0 , 1 , \ldots , n \}$ , on obtient $\alpha _ { 0 } = . . . = \alpha _ { n } = 0$ 

2 - Il est clair que G est un sous-espace de E puisque $G = \mathbb { R } _ { n } [ X ]$ . Montrons à présent que F est aussi un sous-espace de E. De manière évidente, $F$ est non vide puisqu'il contient l'application nulle. Considérons $\varphi ,$ 'I/; deux éléments de $F , \alpha , \beta$ deux réels et montrons que $\alpha \varphi + \beta \psi$ appartient à F. Pour tout $i \in \{ 0 , 1 , \ldots , n \}$ , 

$$
(\alpha \varphi + \beta \psi) (x _ {i}) = \alpha \varphi (x _ {i}) + \beta \psi (x _ {i}) = 0
$$

car $\varphi ( x _ { i } ) = 0 = \psi ( x _ { i } ) , 0 \leqslant i \leqslant n \ ( \varphi \in F$ et $\psi \in F )$ , ce qui montre bien que F est un sous-espace de E. Commençons par montrer que $E = F { + } G$ . Soit $f \in E .$ On sait, d'après la question 1, qu'il existe un unique polynôme $\widetilde { \Pi } _ { f } \in \mathbb { R } _ { n } [ X ]$ vérifiant $\widetilde { \Pi } _ { f } ( x _ { 0 } ) = f ( x _ { 0 } ) , \ldots , \widetilde { \Pi } _ { f } ( x _ { n } ) = f ( x _ { n } )$ · C 'est le polynôme de Lagrange associé aux nœuds $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ . On peut donc écrire : 

$$
f = (f - \widetilde {\Pi} _ {f}) + \widetilde {\Pi} _ {f}
$$

et on vérifie que $f - \widetilde { \Pi } _ { f } \in F$ puisque 

$$
(f - \widetilde {\Pi} _ {f}) (x _ {0}) = 0, \quad (f - \widetilde {\Pi} _ {f}) (x _ {1}) = 0, \quad \ldots , \quad (f - \widetilde {\Pi} _ {f}) (x _ {n}) = 0.
$$

Ainsi, f s'écrit comme la somme d'un élément (l'application $f - \widetilde { \Pi } _ { f } )$ appartenant à $F$ et d'un élément (le polynôme d'interpolation $\widetilde { \Pi } _ { f } )$ appartenant à G. On a donc $E = F { + } G$ . Montrons à présent que la somme est directe, c'est-à-dire que l'ensemble $F \cap G$ est réduit à l'application nulle. Considérons un élément de $F \cap G$ . Notons $P$ cet élément . Dire que $P$ appartient à $F \cap G$ signifie que $P$ est un polynôme de degré inférieur ou égal à $_ n$ (puisqu 'il appartient $\textsf { \textsf { a } } G )$ et qui s'annule en $n + 1$ points (puisqu 'il appartient à $F )$ . $_ { \mathrm { O r } , }$ , tout polynôme non nul de degré au plus n possède au plus n racines distinctes . Le polynôme $P$ en possède $n + 1 ; { \mathrm { c } } ^ { \prime } { \mathrm { e s t } }$ donc nécessairement le polynôme nul. 

# Les applications linéaires

## 9.1 Application linéaire

## 9.1.1 Définition d'une application linéaire

Dans cette partie, E et F désignent deux espaces vectoriels sur le même corps commutatif OC (OC = lR ou <C) . Ces deux espaces ont des dimensions quelconques (finies ou infinies) et non nécessairement égales. 

- On note $+ _ { E }$ la loi interne et $\cdot _ { E }$ la loi externe définies sur $E .$ 

- De même, on note $+ _ { F }$ la loi interne et $\cdot _ { F }$ la loi externe définies sur $F .$ 

Lorsqu 'il $\mathbf { n } ^ { \prime } \mathbf { y }$ aura aucune ambiguïté sur les espaces sur lequels ces lois opèrent nous les noterons plus simplement + et afin d'alléger les écritures . 

Commençons par une définition 

DÉFINITION 9.1 Soient E, F deux K-espaces vectoriels. On appelle application linéaire de E vers F toute application $f: E \longrightarrow F$ vérifiant
- $\forall x \in E \quad \forall x' \in E \quad f(x + _{E} x') = f(x) + _{F} f(x')$ ,
- $\forall x \in E \quad \forall \alpha \in K \quad f(\alpha \cdot_{E} x) = \alpha \cdot_{F} f(x)$ .
Une application linéaire est encore appelée morphisme d'espaces vectoriels.
On note $\mathcal{L}_{\mathbb{K}}(E,F)$ l'ensemble des applications linéaires de E dans $F.^{(1)}$ On appelle forme linéaire une application linéaire d'un K-espace E dans K. 

Remarque La première relation traduit le fait que $f$ est un morphisme de groupe additif de $( E , + _ { E } )$ dans $( F , + _ { F } )$ . <2> En particulier , 

$$
f (\mathbf {0} _ {E}) = \mathbf {0} _ {F}
$$

et on dit que $f$ transporte le neutre. Pour tout vecteur x de $E _ { : }$ 

$$
f (- \boldsymbol {x}) = - f (\boldsymbol {x})
$$

et on dit que $f$ transporte le symétrique (voir à ce propos l'exercice $^ { 7 , }$ page 83) La seconde relation traduit la compatibilité de l'application $f$ avec les deux lois externes $\cdot _ { E }$ et $\cdot _ { F }$ 

Structure de OC-espace vectoriel sur $\mathcal { L } _ { \mathbb { K } } ( E , F )$ 

Soient E et F deux OC-espaces vectoriels. L 'ensemble $\mathcal { L } _ { \mathbb { K } } ( E , F )$ possède une $f , g \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ et pour tous $\alpha , \beta \in \mathbb { K } , \alpha f + \beta g \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ . En efet, pour tout $( { \pmb x } , { \pmb x } ^ { \prime } ) \in E ^ { 2 }$ 

$$
\begin{array}{r c l} (\alpha f + \beta g) (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) & = & \alpha \cdot_ {F} f (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) + _ {F} \beta \cdot_ {F} g (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) \\ & = & \alpha \cdot_ {F} (f (\boldsymbol {x}) + _ {F} f (\boldsymbol {x} ^ {\prime})) + _ {F} \beta \cdot_ {F} (g (\boldsymbol {x}) + _ {F} g (\boldsymbol {x} ^ {\prime})) \\ & = & \alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} \beta \cdot_ {F} g (\boldsymbol {x}) + _ {F} \alpha \cdot_ {F} f (\boldsymbol {x} ^ {\prime}) + _ {F} \beta \cdot_ {F} g (\boldsymbol {x} ^ {\prime}) \\ & = & (\alpha f + \beta g) (\boldsymbol {x}) + _ {F} (\alpha f + \beta g) (\boldsymbol {x} ^ {\prime}). \end{array}
$$

Pour tout $\pmb { x } \in E$ et pour tout $\gamma \in \mathbb { K }$ 

$$
\begin{array}{r c l} (\alpha f + \beta g) (\gamma \cdot_ {E} \boldsymbol {x}) & = & \alpha \cdot_ {F} f (\gamma \cdot_ {E} \boldsymbol {x}) + _ {F} \beta \cdot_ {F} g (\gamma \cdot_ {E} \boldsymbol {x}) \\ & = & \alpha \cdot_ {F} \left(\gamma \cdot_ {F} f (\boldsymbol {x})\right) + _ {F} \beta \cdot_ {F} \left(\gamma \cdot_ {F} g (\boldsymbol {x})\right) \\ & = & \gamma \cdot_ {F} \left(\alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} \beta \cdot_ {F} g (\boldsymbol {x})\right) \\ & = & \gamma \cdot_ {F} \left((\alpha f + \beta g) (\boldsymbol {x})\right). \end{array}
$$

Si E et $F$ sont de dimensions finies alors l'espace vectoriel $\mathcal { L } _ { \mathbb { K } } ( E , F )$ est aussi de dimension finie et dimo $\left( \mathcal { L } _ { \mathbb { K } } ( E , F ) \right) = \dim _ { \mathbb { K } } ( E ) \times \dim _ { \mathbb { K } } ( F )$ . Nous admettons pour l'instant ce résultat . Il sera démontré au chapitre suivant (voir page 439) . 

## Composition d'applications linéaires

Soient E, F et G trois OC-espaces vectoriels . Pour tout $f \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ et pour tout $g \in { \mathcal { L } } _ { \mathbb { K } } ( F , G ) , g \circ f \in { \mathcal { L } } _ { \mathbb { K } } ( E , G )$ . En efet , pour tout $( { \pmb x } , { \pmb x } ^ { \prime } ) \in E ^ { 2 }$ 

$$
\begin{array}{r c l} (g \circ f) (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) & = & g \big (f (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) \big) \\ & = & g \big (f (\boldsymbol {x}) + _ {F} f (\boldsymbol {x} ^ {\prime}) \big) \qquad \text { par   linéarité   de } f \\ & = & g \big (f (\boldsymbol {x}) \big) + _ {G} g \big (f (\boldsymbol {x} ^ {\prime}) \big) \qquad \text { par   linéarité   de } g \\ & = & (g \circ f) (\boldsymbol {x}) + _ {G} (g \circ f) (\boldsymbol {x} ^ {\prime}). \end{array}
$$

Pour tout $\pmb { x } \in E$ et pour tout $\alpha \in \mathbb { K }$ 

$$
\begin{array}{r c l} (g \circ f) (\alpha \cdot_ {E} x) & = & g \big (f (\alpha \cdot_ {E} x) \big) \\ & = & g \big (\alpha \cdot_ {F} f (x) \big) \quad \text { par   linéarité   de } f \\ & = & \alpha \cdot_ {G} g \big (f (x) \big) \quad \text { par   linéarité   de } g \\ & = & \alpha \cdot_ {G} (g \circ f) (x). \end{array}
$$

O n a la caractérisation suivante. 

PROP OSITION 9 . 1 Soient E, F deux OC-espaces vectoriels et f une appli cation de E vers F. Une condition nécessaire et sufisante pour que f soit une application linéaire est que, pour tous vecteurs ${ \pmb x } , { \pmb x } ^ { \prime }$ de E et pour tous scalaires $\alpha , \beta$ de IK, 

$$
f (\alpha \cdot_ {E} \boldsymbol {x} + _ {E} \beta \cdot_ {E} \boldsymbol {x} ^ {\prime}) = \alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} \beta \cdot_ {F} f (\boldsymbol {x} ^ {\prime}).
$$

Démonstration Supposons f linéaire. Soient ${ \pmb x } , { \pmb x } ^ { \prime }$ deux vecteurs de E et $\alpha , \beta$ deux scalaires de !K. On a : 

$$
f (\alpha \cdot_ {E} \boldsymbol {x} + _ {E} \beta \cdot_ {E} \boldsymbol {x} ^ {\prime}) = f (\alpha \cdot_ {E} \boldsymbol {x}) + _ {F} f (\beta \cdot_ {E} \boldsymbol {x} ^ {\prime}) = \alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} \beta \cdot_ {F} f (\boldsymbol {x} ^ {\prime}).
$$

Réciproquement, en prenant $\alpha = \beta = 1 _ { \mathbb { K } }$ et $( { \pmb x } , { \pmb x } ^ { \prime } ) \in E ^ { 2 }$ et en utilisant que $\pmb { x } = 1 _ { \mathbb { K } } \cdot _ { E } \pmb { x }$ et $\pmb { x } ^ { \prime } = 1 _ { \mathbb { K } } \cdot _ { E } \pmb { x } ^ { \prime }$ , on obtient : 

$$
\begin{array}{r c l} f (\boldsymbol {x} + _ {E} \boldsymbol {x} ^ {\prime}) & = & f (1 _ {\mathbb {K}} \cdot_ {E} \boldsymbol {x} + 1 _ {\mathbb {K}} \cdot_ {E} \boldsymbol {x} ^ {\prime}) \\ & = & 1 _ {\mathbb {K}} \cdot_ {F} f (\boldsymbol {x}) + _ {F} 1 _ {\mathbb {K}} \cdot_ {F} f (\boldsymbol {x} ^ {\prime}) = f (\boldsymbol {x}) + _ {F} f (\boldsymbol {x} ^ {\prime}) \end{array}
$$

car $1 _ { \mathbb { K } } \cdot _ { F } f ( \pmb { x } ) = f ( \pmb { x } ) \operatorname { e t } 1 _ { \mathbb { K } } \cdot _ { F } f ( \pmb { x } ^ { \prime } ) = f ( \pmb { x } ^ { \prime } )$ . En prenant $\beta = 0 _ { \mathbb { K } }$ , on a 

$$
f (\alpha \cdot_ {E} \boldsymbol {x} + _ {E} 0 _ {\mathbb {K}} \cdot_ {E} \boldsymbol {x} ^ {\prime}) = \alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} 0 _ {\mathbb {K}} \cdot_ {F} f (\boldsymbol {x} ^ {\prime}) = \alpha \cdot_ {F} f (\boldsymbol {x}) + \mathbf {0} _ {F} = \alpha \cdot_ {F} f (\boldsymbol {x})
$$

car $0 _ { \mathbb { K } } \cdot _ { F } f ( { \pmb x } ^ { \prime } ) = { \bf 0 } _ { F }$ . Or, puisque $0 _ { \mathbb { K } } \cdot _ { E } { \pmb x } ^ { \prime } = \mathbf { 0 } _ { E }$ 

$$
f (\alpha \cdot_ {E} \boldsymbol {x} + _ {E} 0 _ {\mathbb {K}} \cdot_ {E} \boldsymbol {x} ^ {\prime}) = f (\alpha \cdot_ {E} \boldsymbol {x} + \mathbf {0} _ {E}) = f (\alpha \cdot_ {E} \boldsymbol {x}).
$$

On a ainsi montré que $f ( \alpha \cdot _ { E } x ) = \alpha \cdot _ { F } f ( x )$ 

## Exemples

1. L'application qui à un polynôme $P \in \mathbb { K } [ X ]$ associe son polynôme dérivé $P ^ { \prime } \in \mathbb { K } [ X ]$ est un morphisme de l'espace $\mathbb { K } [ X ]$ dans lui-même puisque pour tous $P , Q \in \mathbb { K } [ X ]$ et pour tous $\alpha , \beta \in \mathbb { K }$ 

$$
\left(\alpha \cdot P + \beta \cdot Q\right) ^ {\prime} = \alpha \cdot P ^ {\prime} + \beta \cdot Q ^ {\prime}.
$$

< 4 l 2 . Soit $a \in \mathbb { K }$ L'application $f : x \in \mathbb { K } \longmapsto a x \in \mathbb { K }$ est une application linéaire car pour tous $x , x ^ { \prime } \in \mathbb { K }$ et pour tous $\alpha , \beta \in \mathbb { K }$ 2 

$$
f (\alpha x + \beta x ^ {\prime}) = a (\alpha x + \beta x ^ {\prime}) = \alpha (a x) + \beta (a x ^ {\prime}) = \alpha f (x) + \beta f (x ^ {\prime}).
$$

En revanche, l'application $f : x \in \mathbb { K } \longmapsto x ^ { 2 } \in \mathbb { K }$ n 'est pas linéaire car 

$$
f (x + x ^ {\prime}) = (x + x ^ {\prime}) ^ {2} = x ^ {2} + (x ^ {\prime}) ^ {2} + 2 x x ^ {\prime} \neq f (x) + f (x ^ {\prime}) \quad \text { si } x \neq 0 \text {   et   } x ^ {\prime} \neq 0.
$$

DÉFINITION 9.2 Soient E, F deux K-espaces vectoriels.

✗ Soit f une application linéaire de E dans F. Si f est bijective alors on dit que f est un isomorphisme d'espaces vectoriels et que E et F sont isomorphes par f.

✗ On appelle endomorphisme de E une application linéaire de l'espace E dans lui-même. On note $\mathcal{L}_{\mathbb{K}}(E)$ l'ensemble des endomorphismes de E.

✗ En particulier, si un endomorphisme f est bijectif alors on dit que f est un automorphisme de l'espace E. On note $\mathcal{GL}_{\mathbb{K}}(E)$ l'ensemble des automorphismes de E. 

Exemple L'application Il qui à u n couple $( x , y )$ d e $\mathbb { R } ^ { 2 }$ associe l e scalaire $x + \mathrm { i } y$ de C est un morphisme du IR-espace $\mathbb { R } ^ { 2 }$ dans le IR-espace $\mathbb { C } ^ { ^ { ( 5 ) } }$ puisque d'une part , pour tout $( x , y ) \in \mathbb { R } ^ { 2 }$ et pour tout $( x ^ { \prime } , y ^ { \prime } ) \in \mathbb { R } ^ { 2 }$ ， 

$$
\begin{array}{r c l} \Psi \big ((x, y) + _ {\mathbb {R} ^ {2}} (x ^ {\prime}, y ^ {\prime}) \big) & = & \Psi \big ((x + x ^ {\prime}, y + y ^ {\prime}) \big) \\ & = & (x + x ^ {\prime}) + \mathrm{i} (y + y ^ {\prime}) = x + \mathrm{i} y + x ^ {\prime} + \mathrm{i} y ^ {\prime} \\ & = & \Psi \big ((x, y) \big) + _ {\mathbb {C}} \Psi \big ((x ^ {\prime}, y ^ {\prime}) \big), \end{array}
$$

et d'autre part , pour tout $( x , y ) \in \mathbb { R } ^ { 2 }$ et pour tout $\alpha \in \mathbb { R }$ 

$$
\begin{array}{r c l} \Psi \big (\alpha \cdot_ {\mathbb {R} ^ {2}} (x, y) \big) & = & \Psi \big ((\alpha x, \alpha y) \big) \\ & = & \alpha x + \mathrm{i} (\alpha y) = \alpha (x + \mathrm{i} y) \\ & = & \alpha \times_ {\mathbb {C}} \Psi \big ((x, y) \big). \end{array}
$$

Remarquons que l'application $\Psi : \mathbb { R } ^ { 2 } \longrightarrow \mathbb { C }$ est injective. En efet , de 

$$
\Psi \big ((x, y) \big) = \Psi \big ((x ^ {\prime}, y ^ {\prime}) \big),
$$

c'est-à-dire de $x + \mathrm { i } y = x ^ { \prime } + \mathrm { i } y ^ { \prime }$ , il vient immédiatement $x = x ^ { \prime }$ et $y = y ^ { \prime }$ , c'est-à-dire $( x , y ) = ( x ^ { \prime } , y ^ { \prime } )$ . L'application $\Psi : \mathbb { R } ^ { 2 } \longrightarrow \mathbb { C }$ est aussi surj ective puisqu'à tout $z \in \mathbb { C }$ on peut associer le couple $( \mathcal { R } \mathbf { e } ( z ) , \mathcal { T } \mathbf { m } ( z ) ) \in \mathbb { R } ^ { 2 }$ tel que 

$$
\Psi \big ((\mathcal {R e} (z), \mathcal {I m} (z)) \big) = \mathcal {R e} (z) + \mathrm{i} \times \mathcal {I m} (z) = z.
$$

L'application $\Psi : \mathbb { R } ^ { 2 } \longrightarrow \mathbb { C }$ est donc bijective. C 'est un isomorphisme de $\mathbb { R } ^ { 2 }$ dans C. Les deux IR-espaces vectoriels $\mathbb { R } ^ { 2 }$ et C sont donc isomorphes 

## Structure d'anneau sur $\mathcal { L } _ { \mathbb { K } } ( E )$

Soit E un OC-espace vectoriel. Muni de l'addition, l'ensemble $\mathcal { L } _ { \mathbb { K } } ( E )$ possède une structure de groupe commutatif. Il possède la loi o comme seconde loi de composition interne : $g \circ f \in { \mathcal { L } } _ { \mathbb { K } } ( E )$ pour tous $f , g \in { \mathcal { L } } _ { \mathbb { K } } ( E )$ . On vérifie les propriétés suivantes : 

- la loi o est associative : pour tous $f , g , h \in { \mathcal { L } } _ { \mathbb { K } } ( E )$ 

$$
\left(f \circ g\right) \circ h = f \circ \left(g \circ h\right);
$$

- la loi o est distributive par rapport à la loi + : pour tous $f , g , h \in { \mathcal { L } } _ { \mathbb { K } } ( E )$ 

$$
f \circ (g + h) = (f \circ g) + (f \circ h) \quad \text { et } \quad (g + h) \circ f = (g \circ f) + (h \circ f);
$$

- l'application ide appartient à $\mathcal { L } _ { \mathbb { K } } ( E )$ . C 'est l 'élément neutre de $\mathcal { L } _ { \mathbb { K } } ( E )$ pour la loi o car I o id $\ v { x } = \operatorname { i d } _ { E } \circ f = f$ pour tout $f \in { \mathcal { L } } _ { \mathbb { K } } ( E )$ 

En revanche, la loi o n'est en général pas commutative (sauf si $\dim _ { \mathbb { K } } ( E ) = 1 )$ L'ensemble structuré $( \mathcal { L } _ { \mathbb { K } } ( E ) , + , \circ )$ est donc u n anneau en général non commutatif. Remarquons que la composée de deux endomorphismes peut être nulle sans que l'un des deux endomorphismes le soit . Considérons par exemple un espace E de dimension 2 muni d'une base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } )$ et $f , g$ deux endomorphismes de E définis par 

$$
\left\{ \begin{array}{l l} f (\boldsymbol {e} _ {1}) = \boldsymbol {e} _ {1} \text {et} f (\boldsymbol {e} _ {2}) = \mathbf {0} _ {E} \\ g (\boldsymbol {e} _ {1}) = \mathbf {0} _ {E} \text {et} g (\boldsymbol {e} _ {2}) = \boldsymbol {e} _ {2} \end{array} \right.
$$

On a $( g \circ f ) ( e _ { 1 } ) = ( g \circ f ) ( e _ { 2 } ) = \mathbf { 0 } _ { E }$ et on en déduit que $( g \circ f ) ( \pmb { x } ) = \mathbf { 0 } _ { E }$ pour tout $\pmb { x } \in E$ . En efet , pour tout $\pmb { x } \in E _ { : }$ 

$$
\begin{array}{r c l} (g \circ f) (\boldsymbol {x}) & = & g (f (\boldsymbol {x})) = g (f (x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2})) \\ & = & x _ {1} g (f (\boldsymbol {e} _ {1})) + x _ {2} g (f (\boldsymbol {e} _ {2})) = \mathbf {0} _ {E}. \end{array}
$$

Par conséquent, l'anneau $( \mathcal { L } _ { \mathbb { K } } ( E ) , + , \circ )$ possède des diviseurs de zéros . Ainsi, $( \mathcal { L } _ { \mathbb { K } } ( E ) , + , \circ )$ est un anneau non commutatif et non intègre pour $\mathrm { d i m } _ { \mathbb { K } } ( E ) \geqslant 2$ 

## Isomorphisme réciproque

PROP OSITION 9 . 2 Soient E, F deux OC- espaces vectoriels et I une applica tion linéaire de E vers F. Si I est bijective alors son application réciproque $f ^ { - 1 }$ est une application linéaire de F vers E, autrement dit, pour tous vecteurs ${ \pmb y } , { \pmb y } ^ { \prime }$ de F et pour tous scalaires $\alpha , \beta$ de lK 

$$
f ^ {- 1} \left(\alpha \cdot_ {F} \boldsymbol {y} + _ {F} \beta \cdot_ {F} \boldsymbol {y} ^ {\prime}\right) = \alpha \cdot_ {E} f ^ {- 1} (\boldsymbol {y}) + _ {E} \beta \cdot_ {E} f ^ {- 1} \left(\boldsymbol {y} ^ {\prime}\right).
$$

Démonstration Soit y (respectivement $\pmb { y } ^ { \prime } )$ un vecteur de F. Il existe un unique vecteur x (resp. x' ) de E tel que $f ( { \pmb x } ) = { \pmb y }$ (resp . $f ( { \pmb x } ^ { \prime } ) = { \pmb y } ^ { \prime } )$ ou de manière équivalente tel que ${ \pmb x } = f ^ { - 1 } ( { \pmb y } )$ (resp . $\pmb { x } ^ { \prime } = f ^ { - 1 } ( \pmb { y } ^ { \prime } ) )$ . On a 

$$
\begin{array}{r c l} \alpha \cdot_ {F} \boldsymbol {y} + _ {F} \beta \cdot_ {F} \boldsymbol {y} ^ {\prime} & = & \alpha \cdot_ {F} f (\boldsymbol {x}) + _ {F} \beta \cdot_ {F} f (\boldsymbol {x} ^ {\prime}) \\ & = & f (\alpha \cdot_ {E} \boldsymbol {x} + _ {E} \beta \cdot_ {E} \boldsymbol {x} ^ {\prime}) \quad \text {car f est linéaire.} \end{array}
$$

Le vecteur $\alpha \cdot _ { \kappa } \pmb { x } + _ { \kappa } \beta \cdot _ { \kappa } \pmb { x } ^ { \prime }$ de E est donc un antécédent par l'application I du vecteur $\alpha \cdot _ { F } { \pmb y } + _ { F } \beta \cdot _ { F } { \pmb y } ^ { \prime }$ de F. La propriété de bijectivité de $\dot { \boldsymbol { f } }$ nous assure l'unicité d'un tel antécédent. Par conséquent, on peut écrire 

$$
f ^ {- 1} (\alpha \cdot_ {F} \pmb {y} + _ {F} \beta \cdot_ {F} \pmb {y} ^ {\prime}) = \alpha \cdot_ {E} \pmb {x} + _ {E} \beta \cdot_ {E} \pmb {x} ^ {\prime}.
$$

On en déduit que 

$$
f ^ {- 1} \left(\alpha \cdot_ {F} \boldsymbol {y} + _ {F} \beta \cdot_ {F} \boldsymbol {y} ^ {\prime}\right) = \alpha \cdot_ {E} f ^ {- 1} (\boldsymbol {y}) + _ {E} \beta \cdot_ {E} f ^ {- 1} \left(\boldsymbol {y} ^ {\prime}\right)
$$

puisque ${ \pmb x } = f ^ { - 1 } ( { \pmb y } ) \operatorname { e t } { \pmb x } ^ { \prime } = f ^ { - 1 } ( { \pmb y } ^ { \prime } )$ 

Remarque Considérons le cas où $F = E .$ Alors , muni de la loi de composition interne $^ { \circ , }$ l'ensemble $\mathcal { G L } _ { \mathbb { K } } ( E )$ possède une structure de groupe (en général non commutatif, sauf si dimoc $( E ) = 1 )$ . L'ensemble structuré $( \mathcal G \mathcal L _ { \mathbb K } ( E ) , \circ )$ s'appelle groupe linéaire de $E ,$ d 'où les initiales . 

## Application linéaire de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$

X Soit $( a , b ) \in \mathbb { K } ^ { 2 }$ . L'application $f : x = ( x _ { 1 } , x _ { 2 } ) \in \mathbb { K } ^ { 2 } \longmapsto a x _ { 1 } + b x _ { 2 } \in \mathbb { K }$ est une application linéaire. En efet, pour tous ${ \pmb x } = ( x _ { 1 } , x _ { 2 } ) , { \pmb x } ^ { \prime } = ( x _ { 1 } ^ { \prime } , x _ { 2 } ^ { \prime } )$ appartenant $\grave { \mathbf { a } } \mathbb { K } ^ { 2 }$ et pour tous $\alpha , \beta$ appartenant à IK, $\alpha \cdot { \pmb x } + \beta \cdot { \pmb x } ^ { \prime } = ( \alpha x _ { 1 } + \beta x _ { 1 } ^ { \prime } , \alpha x _ { 2 } + \beta x _ { 2 } ^ { \prime } ) ,$ d'où 

$$
\begin{array}{r c l} f (\alpha \cdot \boldsymbol {x} + \beta \cdot \boldsymbol {x} ^ {\prime}) & = & a (\alpha x _ {1} + \beta x _ {1} ^ {\prime}) + b (\alpha x _ {2} + \beta x _ {2} ^ {\prime}) \\ & = & \alpha (a x _ {1} + b x _ {2}) + \beta (a x _ {1} ^ {\prime} + b x _ {2} ^ {\prime}) = \alpha f (\boldsymbol {x}) + \beta f (\boldsymbol {x} ^ {\prime}). \end{array}
$$

X Soit $( a , b ) \in \mathbb { K } ^ { 2 }$ . L'application $f : x \in \mathbb { K } \longmapsto ( a x , b x ) \in \mathbb { K } ^ { 2 }$ est une application linéaire. En efet , pour tout $x \in \mathbb { K }$ et pour tout $\boldsymbol { x } ^ { \prime } \in \mathbb { K }$ 

$$
f (x + x ^ {\prime}) = (a (x + x ^ {\prime}), b (x + x ^ {\prime})) = (a x, b x) + (a x ^ {\prime}, b x ^ {\prime}) = f (x) + f (x ^ {\prime}),
$$

et pour tous $x \in \mathbb { K } , \alpha \in \mathbb { K }$ 8 

$$
f (\alpha x) = (a (\alpha x), b (\alpha x)) = \alpha \cdot (a x, b x) = \alpha \cdot f (x).
$$

X Soit $( a , b , c , d ) \in \mathbb { K } ^ { 4 }$ . Considérons l'application 

$$
f: \boldsymbol {x} = (x _ {1}, x _ {2}) \in \mathbb {K} ^ {2} \longmapsto (a x _ {1} + b x _ {2}, c x _ {1} + d x _ {2}) \in \mathbb {K} ^ {2}.
$$

$\mathrm { C } { \tt e s t }$ une application linéaire. En efet, d'une part, pour tous vecteurs ${ \pmb x } = ( x _ { 1 } , x _ { 2 } ) , { \pmb x } ^ { \prime } = ( x _ { 1 } ^ { \prime } , x _ { 2 } ^ { \prime } )$ de $\mathbb { K } ^ { 2 }$ on a $\pmb { x } + \pmb { x } ^ { \prime } = \left( x _ { 1 } + x _ { 1 } ^ { \prime } , x _ { 2 } + x _ { 2 } ^ { \prime } \right)$ , d'où 

$$
\begin{array}{r c l} f (\boldsymbol {x} + \boldsymbol {x} ^ {\prime}) & = & (a (x _ {1} + x _ {1} ^ {\prime}) + b (x _ {2} + x _ {2} ^ {\prime}), c (x _ {1} + x _ {1} ^ {\prime}) + d (x _ {2} + x _ {2} ^ {\prime})) \\ & = & (a x _ {1} + b x _ {2}, c x _ {1} + d x _ {2}) + (a x _ {1} ^ {\prime} + b x _ {2} ^ {\prime}, c x _ {1} ^ {\prime} + d x _ {2} ^ {\prime}) \\ & = & f (\boldsymbol {x}) + f (\boldsymbol {x} ^ {\prime}). \end{array}
$$

D ' autre part , pour tout $\textbf { \em x } = \mathbf { \beta } ( x _ { 1 } , x _ { 2 } ) ~ \in ~ \mathbb { K } ^ { 2 }$ et pour tout $\alpha ~ \in ~ \mathbb { K }$ on a ${ \boldsymbol { \alpha } } \cdot { \boldsymbol { \mathbf { \mathit { x } } } } = \left( \alpha x _ { 1 } , \alpha x _ { 2 } \right)$ , d'où 

$$
\begin{array}{r c l} f (\alpha \cdot \boldsymbol {x}) & = & (a (\alpha x _ {1}) + b (\alpha x _ {2}), c (\alpha x _ {1}) + d (\alpha x _ {2})) \\ & = & \alpha \cdot (a x _ {1} + b x _ {2}, c x _ {1} + d x _ {2}) = \alpha \cdot f (\boldsymbol {x}). \end{array}
$$

On vérifie sur le même principe le résultat suivant . 

PROPOSITION 9.3 Considérons l'application f de $\mathbb{K}^p$ dans $\mathbb{K}^n$ qui au vecteur $(x_1, x_2, \ldots, x_p)$ de $\mathbb{K}^p$ associe le vecteur $(y_1, y_2, \ldots, y_n)$ de $\mathbb{K}^n$ avec
[\left\{\begin{array}{lll}y_1 & = & a_{11}x_1 + a_{12}x_2 + \ldots + a_{1p}x_p \\ y_2 & = & a_{21}x_1 + a_{22}x_2 + \ldots + a_{2p}x_p \\ & \vdots \\ y_n & = & a_{n1}x_1 + a_{n2}x_2 + \ldots + a_{np}x_p\end{array}\right.]

où $a_{ij} \in \mathbb{K}$ pour tout $i \in \{1, 2, \ldots, n\}$ et pour tout $j \in \{1, 2, \ldots, p\}$ . Alors, $f$ est une application linéaire. On note $f \in \mathcal{L}_{\mathbb{K}}(\mathbb{K}^p, \mathbb{K}^n)$ . 

## 9.1.2 Propriétés

PROPOSITION 9.4 Soient $E$ , $F$ deux $\mathbb{K}$ -espaces vectoriels et $f$ une application linéaire de $E$ dans $F$ . Pour tous vecteurs $\boldsymbol{v}_1, \boldsymbol{v}_2, \ldots, \boldsymbol{v}_k$ de $E$ et pour tous scalaires $\alpha_1, \alpha_2, \ldots, \alpha_k$ de $\mathbb{K}$ , $f(\alpha_1 \boldsymbol{v}_1 + \alpha_2 \boldsymbol{v}_2 + \ldots + \alpha_k \boldsymbol{v}_k) = \alpha_1 f(\boldsymbol{v}_1) + \alpha_2 f(\boldsymbol{v}_2) + \ldots + \alpha_k f(\boldsymbol{v}_k)$ . 

Démonstration Elle s 'efectue par récurrence sur k. La rédaction est laissée en exercice. D 

On en déduit le résultat suivant . 

COROLLAIRE 9.1 Soient E, F deux K-espaces vectoriels et f une application linéaire de E dans F. On suppose E de dimension finie et on désigne par $\mathcal{B} = (e_i)_{1\leqslant i\leqslant p}$ une base de E. Pour tout vecteur x de E, $f(x) = x_1f(e_1) + x_2f(e_2) + \ldots +x_pf(e_p)$ où $x_1,x_2,\ldots ,x_p$ appartenant à K sont les coordonnées de x dans la base B. 

Démonstration Soit x un vecteur de E se décomposant dans la base $\pmb { { \cal B } } = ( e _ { i } ) _ { 1 \leqslant i \leqslant p }$ comme suit $: { \pmb x } = x _ { 1 } { \pmb e } _ { 1 } + x _ { 2 } { \pmb e } _ { 2 } + . . . + x _ { p } { \pmb e } _ { p }$ . En appliquant $f ,$ , on obtient 

$$
\begin{array}{r c l} f (\boldsymbol {x}) & = & f (x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2} + \ldots + x _ {p} \boldsymbol {e} _ {p}) \\ & = & x _ {1} f (\boldsymbol {e} _ {1}) + x _ {2} f (\boldsymbol {e} _ {2}) + \ldots + x _ {p} f (\boldsymbol {e} _ {p}) \end{array}
$$

où on a utilisé l e résultat d e l a proposition 9 . 4 

## Détermination d'une application linéaire par son action sur une base

Une conséquence du corollaire 9 . 1 est $\mathsf { q u ' u n e }$ application linéaire est entièrement déterminée par les images des vecteurs d'une base. Pour s'en convaincre, considérons deux OC-espaces vectoriels E, F, avec E de dimension $\mathrm { f i n i e } ^ { ( 6 ) }$ muni d'une base $\pmb { { \cal B } } = ( e _ { i } ) _ { 1 \leqslant i \leqslant p }$ , et deux applications linéaires f , g de E dans $F$ telles que 

$$
\forall i \in \{1, \dots , p \} f (\boldsymbol {e} _ {i}) = g (\boldsymbol {e} _ {i}).\tag{1}
$$

Montrons que $f$ et g sont alors identiques, c'est-à-dire montrons que $f ( { \pmb x } ) =$ $g ( { \pmb x } )$ pour tout $x \in E .$ . Soit x un vecteur de $E$ de coordonnées $x _ { 1 } , x _ { 2 } , \ldots , x _ { p }$ dans B. D 'après le corollaire 9 . 1 , 

$$
\begin{array}{r c l} f (\boldsymbol {x}) & = & x _ {1} f \left(\boldsymbol {e} _ {1}\right) + x _ {2} f \left(\boldsymbol {e} _ {2}\right) + \ldots + x _ {p} f \left(\boldsymbol {e} _ {p}\right), \\ g (\boldsymbol {x}) & = & x _ {1} g \left(\boldsymbol {e} _ {1}\right) + x _ {2} g \left(\boldsymbol {e} _ {2}\right) + \ldots + x _ {p} g \left(\boldsymbol {e} _ {p}\right), \end{array}
$$

On déduit alors de ( 1 ) que 

$$
f (\boldsymbol {x}) = g (\boldsymbol {x}).
$$

Autrement dit, si deux applications linéaires agissent de la même manière sur les vecteurs d 'une base alors elles sont nécessairement identiques . Il est clair que la réciproque est vraie. On a donc l'équivalence suivante 

$$
\left(\forall i \in \{1, \dots , p \} f (\boldsymbol {e} _ {i}) = g (\boldsymbol {e} _ {i})\right) \quad \Longleftrightarrow \quad \left(\forall \boldsymbol {x} \in E f (\boldsymbol {x}) = g (\boldsymbol {x})\right).
$$

Ainsi , pour connaître une application linéaire, il est nécessaire et sufisant de connaître son action sur une base (quelconque) de l'ensemble de départ. 

## 9.1.3 Endomorphismes particuliers

Étant donné un endomorphisme f de $E ,$ on convient de noter, pour tout entier k non nul, 

$$
f ^ {k} \stackrel {{n o t.}} {{=}} \underbrace {f \circ f \circ \ldots \circ f} _ {k \text {   fois }}.
$$

On convient que $f ^ { 0 } = \operatorname { i d } _ { E }$ où id $\boldsymbol { E }$ désigne l'application identité de E 

DÉFINITION 9 . 3 Soit E un OC-espace vectoriel. Un endomorphisme $f$ de E est dit nilpotent s 'il existe un entier naturel non nul k tel que $f ^ { k } = 0$ 

Ainsi, un endomorphisme f d'un OC-espace $E$ est nilpotent s 'il existe $k \in \mathbb { N } ^ { * }$ tel que $f ^ { k } ( { \pmb x } ) = \mathbf { 0 } _ { E }$ pour tout $x \in E .$ . Bien évidemment , si $f ^ { k } = 0$ alors, en composant par $f _ { \mathrm { ~ ~ } }$ , on en déduit $f ^ { k + 1 } = 0$ , et plus généralement, 

$$
\forall k ^ {\prime} \geqslant k f ^ {k ^ {\prime}} = 0.
$$

L'entier k n'est donc pas l e plus grand indice pour lequel $f ^ { k } = 0$ I l n'est d'ailleurs pas nécessairement le plus petit . On définit l'indice de nilpotence de $f$ comme suit : 

$$
p \stackrel {{d e f.}} {{=}} \min \{k \in \mathbb {N} ^ {*} \mid f ^ {k} = 0 \}.
$$
Si l'espace $E$ est de dimension finie alors on peut montrer que l'indice de nil-<sub>p</sub>otence d'un endomorphisme de E est nécessairement inférieur ou égal à la <sub>d</sub>imension de l'espace E. C 'est le but de l'exercice suivant . 

EXERCICE 1 Soient E un OC-espace vectoriel de dimension n et $f$ un endomorphisme nilpotent de $E ,$ d'indice de nilpotence $p .$ 

1 - Montrer qu 'il existe $\tilde { { \boldsymbol { x } } } \in E , \tilde { { \boldsymbol { x } } } \neq { \boldsymbol { 0 } } _ { E }$ , tel que $f ^ { p - 1 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ 

2 - Montrer que la famille $\mathcal { F } = \big ( \tilde { \pmb { x } } , f ( \tilde { \pmb { x } } ) , \ldots , f ^ { p - 1 } ( \tilde { \pmb { x } } ) \big )$ est libre dans E 

3 - En déduire que l'indice de nilpotence p est inférieur ou égal à n. 

Exemple Considérons l'endomorphisme f de $\mathbb { R } ^ { 3 }$ qui au vecteur ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe le vecteur ${ \pmb y } = ( 2 x _ { 1 } + x _ { 2 } , - 3 x _ { 1 } - x _ { 2 } + x _ { 3 } , x _ { 1 } - x _ { 3 } )$ . Pour montrer que $f$ possède la propriété de nilpotence, il sufit de trouver un entier k (nécessairement compris entre 1 et 3 d'après l'exercice 1 ) tel que 

$$
f ^ {k} (\boldsymbol {e} _ {1}) = f ^ {k} (\boldsymbol {e} _ {2}) = f ^ {k} (\boldsymbol {e} _ {3}) = (0, 0, 0)
$$

où $e _ { 1 } , \thinspace e _ { 2 }$ et $e _ { 3 }$ désignent trois vecteurs d'une base de $\mathbb { R } ^ { 3 }$ . En efe $\mathbf { t } ,$ si la propriété est vraie pour les trois vecteurs $e _ { 1 } , e _ { 2 }$ et $e _ { 3 }$ , elle est nécessairement vraie pour n'importe quel vecteur $_ { \pmb { x } }$ de $\mathbb { R } ^ { 3 }$ puisque, en notant $\alpha _ { 1 } , \alpha _ { 2 }$ , a3 les coordonnées du vecteur x dans la base $_ B$ 6 

$$
\begin{array}{r c l} f ^ {k} (\boldsymbol {x}) & = & f ^ {k} (\alpha_ {1} \boldsymbol {e} _ {1} + \alpha_ {2} \boldsymbol {e} _ {2} + \alpha_ {3} \boldsymbol {e} _ {3}) \\ & = & \alpha_ {1} f ^ {k} (\boldsymbol {e} _ {1}) + \alpha_ {2} f ^ {k} (\boldsymbol {e} _ {2}) + \alpha_ {3} f ^ {k} (\boldsymbol {e} _ {3}) = (0, 0, 0) \end{array}
$$

où on a utilisé que $f ^ { k } ( e _ { 1 } ) = f ^ { k } ( e _ { 2 } ) = f ^ { k } ( e _ { 3 } ) = ( 0 , 0 , 0 )$ . Comme nous avons le choix de la base, prenons la base canonique. On a : 

$$
f (\boldsymbol {e} _ {1}) = (2, - 3, 1), \quad f ^ {2} (\boldsymbol {e} _ {1}) = (1, - 2, 1), \quad f ^ {3} (\boldsymbol {e} _ {1}) = (0, 0, 0),
$$

$$
f (\boldsymbol {e} _ {2}) = (1, - 1, 0), \quad f ^ {2} (\boldsymbol {e} _ {2}) = (1, - 2, 1), \quad f ^ {3} (\boldsymbol {e} _ {2}) = (0, 0, 0),
$$

$$
f (\boldsymbol {e} _ {3}) = (0, 1, - 1), \quad f ^ {2} (\boldsymbol {e} _ {3}) = (1, - 2, 1). \quad f ^ {3} (\boldsymbol {e} _ {3}) = (0, 0, 0).
$$

L'indice de nilpotence de $f$ est 3 . 

## Projections et symétries vectorielles

Soient $E$ un][( espace vectoriel et $F , G$ deux sous-espaces de $E ,$ supplémentaires dans E $( \mathrm { c } ^ { \prime } \mathrm { e s t - } \dot { \mathrm { a } } \mathrm { - d i r e } : E = F \oplus G )$ . Ainsi , pour tout vecteur x de $E ,$ , il existe un unique couple $( \pmb { x } _ { F } , \pmb { x } _ { G } )$ de $F \times G$ tel que ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ 

Considérons alors l'application qui au vecteur x de E associe le vecteur $\pmb { x } _ { F }$ de $F .$ . Notons $p$ cette application . Montrons qu 'elle est linéaire. Considéronsa, pour cela deux vecteursse ${ \pmb x } , { \pmb x } ^ { \prime }$ de E et deux scalaires $\alpha , \beta$ de $\mathbb { K }$ . Le vecteur x décompose de manière unique sous la forme : 

$$
\pmb {x} = \pmb {x} _ {F} + \pmb {x} _ {G}\tag{2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/3864ad668c8276ba182858ef341781a1caccb9fd3c8cba93944906aa3f0066a6.jpg)



Fig. 1 Illustration des projections et symétries vectorielles.


où $( { \pmb x } _ { F } , { \pmb x } _ { G } ) \in F \times G$ . De même, le vecteur $\pmb { x } ^ { \prime }$ se décompose de manière unique sous la forme : 

$$
\pmb {x} ^ {\prime} = \pmb {x} _ {F} ^ {\prime} + \pmb {x} _ {G} ^ {\prime}\tag{3}
$$

où $( { \pmb x } _ { F } ^ { \prime } , { \pmb x } _ { G } ^ { \prime } ) \in F \times G .$ . On a donc, par définition de $p , p ( { \pmb x } ) = { \pmb x } _ { F }$ et $p ( { \pmb x } ^ { \prime } ) = { \pmb x } _ { F } ^ { \prime }$ Déterminons à présent l'image par $p$ du vecteur $\pmb { x } ^ { \prime \prime } = \alpha \pmb { x } + \beta \pmb { x } ^ { \prime }$ . Utilisant (2) et (3) , on a : 

$$
\pmb {x} ^ {\prime \prime} = \alpha \pmb {x} + \beta \pmb {x} ^ {\prime} = \alpha (\pmb {x} _ {F} + \pmb {x} _ {G}) + \beta (\pmb {x} _ {F} ^ {\prime} + \pmb {x} _ {G} ^ {\prime}) = \pmb {x} _ {F} ^ {\prime \prime} + \pmb {x} _ {G} ^ {\prime \prime}
$$

où les deux vecteurs ${ \pmb x } _ { F } ^ { \prime \prime } = \alpha { \pmb x } _ { F } + \beta { \pmb x } _ { F } ^ { \prime }$ et ${ \pmb x } _ { G } ^ { \prime \prime } = \alpha { \pmb x } _ { G } + \beta { \pmb x } _ { G } ^ { \prime }$ appartiennent respectivement à $F$ et ${ \textsf { \textsf { a } } } G ,$ précisément car $F$ et $G$ sont deux sous-espaces vectoriels de $E .$ Par définition de ${ p , }$ , l'image par $p$ du vecteur ${ \pmb x } ^ { \prime \prime }$ de $E$ est donc le vecteur ${ \pmb x } _ { F } ^ { \prime \prime }$ de $F ,$ c'est-à-dire : $p ( \alpha \pmb { x } + \beta \pmb { x } ^ { \prime } ) = \alpha \pmb { x } _ { F } + \beta \pmb { x } _ { F } ^ { \prime }$ $\mathbf { D } _ { } ^ { } \mathbf { o } \dot { \mathbf { u } }$ , puisque ${ \pmb x } _ { F } = p ( { \pmb x } )$ et ${ \pmb x } _ { F } ^ { \prime } = p ( { \pmb x } ^ { \prime } )$ ， 

$$
p (\alpha \boldsymbol {x} + \beta \boldsymbol {x} ^ {\prime}) = \alpha p (\boldsymbol {x}) + \beta p (\boldsymbol {x}),
$$

ce qui montre que $p$ est linéaire. $\mathrm { C } '$ est donc un endomorphisme de E. On l'appelle projection vectorielle sur $F$ parallèlement à $G ^ { ( 7 ) }$ et on a immédiatement la propriété suivante : 

$$
p \circ p = p.
$$

Montrons-la. Soit $\pmb { x } \in E .$ . Par définition de ${ \boldsymbol { p } } ,$ si ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ avec $\pmb { x } _ { F } \in F$ et $\pmb { x } _ { G } \in G$ alors $p ( { \pmb x } ) = { \pmb x } _ { F }$ . Quelle est l'image par p du vecteur $p ( { \pmb x } ) ?$ Il sufit de remarquer que $p ( { \pmb x } ) = { \pmb x } _ { F } + { \pmb 0 } _ { E }$ avec $\pmb { x } _ { F } \in F$ et $\mathbf { 0 } _ { E } \in G$ . Par définition de $p ,$ l'image par $p$ du vecteur $p ( { \pmb x } )$ est donc le vecteur XF, c'est-à-dire : 

$$
p (p (\boldsymbol {x})) = \boldsymbol {x} _ {F}.
$$

On a donc : $p ( p ( { \pmb x } ) ) = p ( { \pmb x } )$ car $\pmb { x } _ { F } = p ( \pmb { x } )$ , ce qui montre que $p \circ p = p .$ 

E n procédant de façon analogue, on montre que l'application qui au vecteur x de E associe le vecteur $_ { \pmb { x } _ { G } }$ de G constitue aussi un endomorphisme de E. N<sub>o</sub>tons-la q. On l'appelle projection vectorielle sur G parallèlement à F. Elle <sub>s</sub>e déduit de la projection vectorielle p. En efet, par définition de p et $q ,$ on a : 

$$
\forall \boldsymbol {x} \in E \quad \boldsymbol {x} = p (\boldsymbol {x}) + q (\boldsymbol {x}), \quad \text { c'est - à - dire }: \quad \mathrm{id} _ {E} = p + q.
$$

On en déduit : 

$$
q = \mathrm{id} _ {E} - p.\tag{4}
$$

On a aussi la propriété suivante $: q \circ q = q ,$ qui se démontre en mimant la démonstration de la propriété $p \circ p = p$ donnée plus haut . <8l De plus , 

$$
p \circ q = q \circ p = 0.
$$

Pour montrer cette propriété, il sufit de remplacer q par id ${ \boldsymbol { \mathbf { \mathit { E } } } } - { \boldsymbol { \mathbf { \mathit { p } } } } $ . Par exemple, 

$$
p \circ q = p \circ (\mathrm{id} _ {E} - p) = p \circ \mathrm{id} _ {E} - p \circ p = p - p = 0
$$

on a utilisé que $p \circ p = p .$ . On dit que p et q sont les projections vectorielles associées à la décomposition $E = F \oplus G$ 

L'application notée s qui à x de E associe ${ \pmb x } _ { F } - { \pmb x } _ { G }$ constitue aussi un endomorphisme de E. On l'appelle symétrie vectorielle par rapport à F parallèlement $\dot { a } \ : G . ^ { ( 9 ) }$ Déterminons $s \circ s .$ . Soit $\pmb { x } \in E .$ . Puisque ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ avec $\pmb { x } _ { F } \in F$ et $\mathbf { \Delta } \mathbf { x } _ { G } \in G ,$ , on a, par définition de s, ${ \pmb s } ( { \pmb x } ) = { \pmb x } _ { F } - { \pmb x } _ { G }$ . Décomposons à présent le vecteur $s ( { \pmb x } )$ sur F et G. D 'après l 'égalité ci-dessus , ${ \pmb s } ( { \pmb x } ) = { \pmb x } _ { F } + ( - { \pmb x } _ { G } )$ avec ${ \pmb x } _ { F } \in F \mathrm { ~ e t ~ } - { \pmb x } _ { G } \in G$ . Ainsi , par définition de s , 

$$
s (s (\boldsymbol {x})) = \boldsymbol {x} _ {F} - (- \boldsymbol {x} _ {G}) = \boldsymbol {x} _ {F} + \boldsymbol {x} _ {G}.
$$

$0 \mathbf { r } , \pmb { x } _ { F } + \pmb { x } _ { G } = \pmb { x }$ . O n a donc : $\begin{array} { r } { s ( { \boldsymbol s } ( \pmb { x } ) ) = \pmb { x } } \end{array}$ , montrant ainsi que : 

$$
s \circ s = \mathrm{id} _ {E}.
$$

La symétrie vectorielle s s e déduit de l a projection vectorielle p. Vérifions-le. Soit $\pmb { x } \in E .$ Utilisant (4) , on a : 

$$
s (\boldsymbol {x}) = \boldsymbol {x} _ {F} - \boldsymbol {x} _ {G} = p (\boldsymbol {x}) - q (\boldsymbol {x}) = p (\boldsymbol {x}) - (\mathrm{id} _ {E} - p) (\boldsymbol {x}) = 2 p (\boldsymbol {x}) - \mathrm{id} _ {E} (\boldsymbol {x}).
$$

On a ainsi obtenu : 

$$
s = 2 p - \mathrm{id} _ {E}.
$$

De même, l'application notée $s ^ { \prime }$ qui à x de E associe $\pmb { x } _ { G } - \pmb { x } _ { F }$ constitue auss un endomorphisme de E. On l'appelle symétrie vectorielle par rapport à G parallèlement à F. Elle vérifie $s ^ { \prime } \circ s ^ { \prime } = \mathrm { i d } _ { E }$ et $s ^ { \prime } = 2 q - \mathrm { i d } _ { E } = - s$ 

Plus généralement, la définition suivante permet de définir les notions de pro jections et symétries vectorielles indépendamment de toute décomposition en somme directe comme nous venons de le faire à l 'instant . 

```txt
DÉFINITION 9.4 Soit E un K-espace vectoriel.
✗ Un endomorphisme p de E est un projecteur de E si p o p = p, autrement dit si p(p(x)) = p(x) pour tout x ∈ E.
✗ Un endomorphisme s de E est une involution linéaire de E si s o s = idE, autrement dit si s(s(x)) = x pour tout x ∈ E.
✗ Soit k ∈ K*. Un endomorphisme h de E est une homothétie vectorielle de rapport k si h = kidE, autrement dit si h(x) = kx pour tout x ∈ E. 
```

Étant donnés E u n OC-espace vectoriel e t F , G deux sous-espaces supplémentaires dans E, il est clair que la projection vectorielle sur F (respectivement sur G) parallèlement à G (resp. à F) est un projecteur de E. Réciproquement, nous verrons (ceci fait l'objet de l'exercice 2 , page 385) qu'un projecteur p de E est une projection vectorielle sur lm p parallèlement à Ker p. Les deux sous-espaces Im p et Ker p font l 'objet de la section 9 . 2 . 

De même, i l est clair que l a symétrie vectorielle par rapport à F (respectivement à G) parallèlement à G (resp . à F) est une involution linéaire de E et , réciproquement, nous verrons à l 'exercice 2 donné en page 385, qu'une involution linéaire s de E est une symétrie vectorielle par rapport à Inv s parallèlement à Opp s. Les deux sous-espaces Inv s et Opp s seront définis en page 384. 

De part leurs définitions, une involution linéaire s de E et une homothétie vectorielle h (de E dans E) de rapport $k \in \mathbb { K } ^ { \ast }$ constituent des bijections de E. Ce sont des automorphismes de $E ,$ ce que l 'on note s $, h \in { \mathcal { G L } } _ { \mathbb { K } } ( E )$ et on a : 

$$
s ^ {- 1} = s \quad \mathrm{et} \quad h ^ {- 1} = \frac {1}{k} \mathrm{id} _ {E}.
$$

Remarque Il est à noter que s i p est u n projecteur de E alors $s = 2 p - \mathrm { i d } _ { E }$ est une involution linéaire de E. En efet 

$$
\begin{array}{r c l} s \circ s & = & (2 p - \mathrm{id} _ {E}) \circ (2 p - \mathrm{id} _ {E}) \\ & = & 2 p \circ 2 p - 2 p \circ \mathrm{id} _ {E} - \mathrm{id} _ {E} \circ 2 p + \mathrm{id} _ {E} \circ \mathrm{id} _ {E} \\ & = & 4 (p \circ p) - 2 p - 2 p + \mathrm{id} _ {E} = 4 p - 4 p + \mathrm{id} _ {E} ^ {\prime} = \mathrm{id} _ {E} \end{array}
$$

où on a utilisé que $p \circ p = p$ car p est un projecteur de E. Réciproquement, si s est une involution linéaire de E alors les deux endomorphismes 

$$
p = \frac {1}{2} (\mathrm{id} _ {E} + s) \quad \mathrm{et} \quad q = \frac {1}{2} (\mathrm{id} _ {E} - s)
$$

sont des projecteurs de E. Par exemple, 

$$
p \circ p = \frac {1}{2} (\mathrm{id} _ {E} + s) \circ \frac {1}{2} (\mathrm{id} _ {E} + s) = \frac {1}{4} (\mathrm{id} _ {E} \circ \mathrm{id} _ {E} + \mathrm{id} _ {E} \circ s + s \circ \mathrm{id} _ {E} + s \circ s).
$$

Or , idE o id $\mathtt { \Pi } _ { E } = \mathrm { i d } _ { E } , \mathrm { i d } _ { E } \circ s = s \circ \mathrm { i d } _ { E } = s \mathrm { \ e t \ } s \circ s = \mathrm { i d } _ { E }$ car s est une involution linéaire de E. Ainsi, 

$$
p \circ p = \frac {1}{4} (\mathrm{id} _ {E} + s + s + \mathrm{id} _ {E}) = \frac {1}{2} (s + \mathrm{id} _ {E}) = p.
$$

On vérifie de la même manière que $q \circ q = q$ 

## 9.2 Image et noyau

## 9.2.l Image d'une application linéaire

Soient f une application de E dans F et A un sous-ensemble de E. On rappelle (voir la définition 2 . 1 5 , page 36) que l'image (directe) par $f$ de A, que l 'on note $f ( A )$ , est le sous-ensemble de $F$ défini comme suit : 

$$
f (A) \stackrel {{d e f.}} {{=}} \{f (\boldsymbol {x}) \mid \boldsymbol {x} \in A \}.
$$

Si l'ensemble A ne possède aucune structure algébrique particulière et si $f$ est une application quelconque alors, a priori, l'ensemble $f ( A )$ ne possède lui non plus aucune structure algébrique remarquable. En revanche, la situation est diférente si A possède une structure de sous-espace vectoriel et si $f$ est une application linéaire. On a le résultat suivant 

PROPOSITION 9.5 Soient E et F deux OC-espaces vectoriels<sub>.</sub> Si A est un sous-espace vectoriel de E et si f est une application linéaire de E dans $F$ alors $f ( A )$ est un sous- espace vectoriel de F. 

Démonstration L'ensemble $f ( A )$ est non vide puisque le sous-espace vectoriel A est non vide (par définition d 'un sous-espace vectoriel) . Soient $\mathbf { \delta } _ { \mathbf { \mathcal { Y } } _ { 1 } } , \mathbf { \delta } _ { \mathbf { \mathcal { Y } } _ { 2 } }$ deux vecteurs de $f ( A )$ et $\alpha , \beta$ deux scalaires. Montrons que le vecteur $\alpha y _ { 1 } + \beta y _ { 2 }$ appartient à $f ( A )$ . Puisque $y _ { 1 } \in f ( A )$ , il existe $\pmb { x } _ { 1 } \in A$ tel que= ${ \pmb y } _ { 1 } = f ( { \pmb x } _ { 1 } )$ . De même, puisque $y _ { 2 } \in f ( A )$ , il existe $\pmb { x } _ { 2 } \in A$ tel que $\pmb { y } _ { 2 } = f ( \pmb { x } _ { 2 } )$ . On a alors : 

$$
\alpha \boldsymbol {y} _ {1} + \beta \boldsymbol {y} _ {2} = \alpha f (\boldsymbol {x} _ {1}) + \beta f (\boldsymbol {x} _ {2}) = f (\alpha \boldsymbol {x} _ {1} + \beta \boldsymbol {x} _ {2})
$$

car $f$ est linéaire. De plus , le vecteur $\alpha { \pmb x } _ { 1 } + \beta { \pmb x } _ { 2 }$ appartient à A puisque A est un sous-espace vectoriel de E. On a ainsi trouvé un vecteur appartenant à A, à savoir le vecteur $\alpha { \pmb x } _ { 1 } + \beta { \pmb x } _ { 2 }$ , qui a pour image le vecteur $\alpha y _ { 1 } + \beta y _ { 2 }$ par $f ,$ , ceD qui montre que $\alpha { \pmb y } _ { 1 } + \beta { \pmb y } _ { 2 } \in f ( A )$ □ 

On rappelle que l'image de f est le sous-ensemble $f ( E )$ de $F$ défini par : 

$$
f (E) \stackrel {{d e f.}} {{=}} \{f (\boldsymbol {x}) \mid \boldsymbol {x} \in E \}.
$$

<sup>L</sup>orsque f est linéaire, nous particularisons la notation comme suit : 

$$
\operatorname{Im} f \stackrel {{n o t.}} {{=}} f (E).
$$

En appliquant la proposition précédente avec $A = E ,$ , on obtient le résultat suivant. 

COROLLAIRE 9. 2 Soient E et F deux OC- espaces vectoriels. Si f est une application linéaire de E dans F alors lm f est un sous-espace vectoriel de $F .$ 

## 9.2.2 Noyau d'une application linéaire

Définissons à présent le noyau d'une application linéaire. 

D ÉFINITION 9. 5 Soient E, F deux OC-espaces vectoriels et f une application linéaire de E dans F. L 'ensemble des vecteurs de E qui ont pour image $0 _ { F }$ par f est appelé noyau de f et se note Ker f. En d 'autres termes, 

$$
\operatorname{Ker} f \stackrel {d e f.} {=} \left\{\boldsymbol {x} \in E \mid f (\boldsymbol {x}) = \mathbf {0} _ {F} \right\}.
$$

D 'après la définition 2 . 1 5 (voir page 36) , le noyau de f est l'image réciproque par f du singleton $\{ \mathbf { 0 } _ { F } \}$ , c'est-à-dire : 

$$
\operatorname{Ker} f = f ^ {- 1} (\{\mathbf {0} _ {F} \}),
$$

ce qui , rappelons-le, ne suppose en aucun cas que f soit bijective. 

La propriété de linéarité de l'application f nous assure que l'ensemble Ker f n 'est j amais vide. En efet, $\mathbf { 0 } _ { E } \in \mathop { \mathrm { K e r } } { \mathfrak { f } }$ 

De la linéarité de f, on déduit également la propriété suivante. 

PROPOSITION 9.6 Soient E et F deux OC -espaces vectoriels. Si f est une application linéaire de E dans F alors Ker f est un sous-espace vectoriel de E. 

Démonstration D 'après la remarque précédente, le noyau est non vide. Soient ${ \mathbf x } _ { 1 } , { \mathbf x } _ { 2 }$ deux vecteurs de Ker $f$ et $\alpha , \beta$ deux scalaires. Montrons que le vecteur $\alpha { \pmb x } _ { 1 } + \beta { \pmb x } _ { 2 }$ appartient à Ker f. Utilisant la linéarité de $f ,$ , on a : 

$$
f (\alpha \boldsymbol {x} _ {1} + \beta \boldsymbol {x} _ {2}) = \alpha f (\boldsymbol {x} _ {1}) + \beta f (\boldsymbol {x} _ {2}) = \mathbf {0} _ {F}
$$

car $f ( { \pmb x } _ { 1 } ) = f ( { \pmb x } _ { 2 } ) = { \pmb 0 } _ { F }$ (les vecteurs ${ \mathbf { \mathit { x } } } _ { 1 } , { \mathbf { \mathit { x } } } _ { 2 }$ appartiennent en efet à $\operatorname { K e r } f )$ Le vecteur $\alpha { \pmb x } _ { 1 } + \beta { \pmb x } _ { 2 }$ a ainsi pour image par f le vecteur nul. Il appartientD donc à Ker <sub>f.</sub> □ 

## Remarques

1 . Si le noyau et l'image d'une application linéaire f de E dans $F$ ont en commun la propriété de posséder une structure de sous-espace vectoriel, ils sont contenus en revanche dans des espaces diférents : 

- le noyau est contenu dans l'espace de départ (ici E) , 

- l'image est contenu dans l'espace d'arrivée (ici F) . 

Bien sûr, pour un endormorphisme f de $E ,$ , noyau et image de f vivent dans le même· espace (ici E) . 

2. Étant donnés trois OC-espaces vectoriels E, F, G, une application linéaireE $f$ de dans $F$ et une application linéaire g de $F$ dans $G ,$ on a l'inclusion suivante : 

$$
\operatorname{Ker} f \subset \operatorname{Ker} (g \circ f).
$$

Montrons c e résultat. Soit x u n vecteur appartenant au noyau d e f. On a donc $\pmb { x } \in E$ et $f ( \pmb { x } ) = \mathbf { 0 } _ { F } , \mathrm { d } ^ { \prime } \mathrm { o } \hat { \mathbf { u } }$ , en appliquant g, $g ( f ( { \pmb x } ) ) = g ( { \bf 0 } _ { F } )$ , c'est-à-dire : $( g \circ f ) ( { \pmb x } ) = { \pmb 0 } _ { G }$ car $g ( { \bf 0 } _ { F } ) = { \bf 0 } _ { G }$ . L 'image par $g \circ f$ du vecteur x est le vecteur nul de G. Cela signifie que le vecteur x appartient au noyau deA $g \circ f$ . L 'inclusion Ker $f \subset \mathop { \mathrm { K e r } } ( g \circ f )$ s 'en trouve démontrée. toutes fins utiles , rappelons (voir page 41) que pour les images, l'inclusion est renversée : 

$$
\operatorname{Im} (g \circ f) \subset \operatorname{Im} g.
$$

## Exemples

1. Soit f un endomorphisme de E. Si f est nilpotent d'indice p alors 

$$
\operatorname{Ker} f ^ {p} = E \quad \text { et } \quad \operatorname{Im} f ^ {p} = \{\mathbf {0} _ {E} \}.
$$

2. Soient E un OC-espace vectoriel et F, G deux sous-espaces supplémentaires dans E. Si p désigne la projection vectorielle sur F parallèlement à G alors 

$$
\operatorname{Im} p = F \quad \text { et } \quad \operatorname{Ker} p = G.
$$

Vérifions ces résultats. Commençons par montrer que Im $p = F$ 

l'évidence, Im $p \subset F$ . En efet , l'image par $p$ d'un vecteur de E est son composant sur F. C 'est donc un vecteur de F. 

- Réciproquement, tout vecteur XF de F est sa propre image par $p \ ( { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } } { \dot { \mathrm { a } } } -$ dire : $p ( { \pmb x } _ { F } ) = { \pmb x } _ { F } )$ puisque ${ \pmb x } _ { F } = { \pmb x } _ { F } + { \pmb 0 } _ { E }$ avec ${ \mathbf { 0 } } _ { E } \in G ,$ , ce qui montre que ${ \pmb x } _ { F } \in$ Im p. L'inclusion $F \subset$ Im p s'en trouve démontrée. On a donc montré, par double inclusion, que Im $p = F$ 

Montrons à présent que Ker p = G 

- Soit $\pmb { x } \in \mathrm { K e r } p$ . Le vecteur x, qui appartient aussi à E, se décompose de manière unique sous la forme ${ \bf \nabla } : { \bf x } = { \bf x } _ { F } + { \bf x } _ { G }$ avec $( { \pmb x } _ { F } , { \pmb x } _ { G } ) \in F \times G$ . On a donc : $p ( { \pmb x } ) = { \pmb x } _ { F } . \ \mathrm { O r } , p ( { \pmb x } ) = { \bf 0 } _ { E }$ puisque x appartient au noyau de $p .$ On a donc : $\pmb { x } _ { F } = \mathbf { 0 } _ { E }$ , d'où ${ \pmb x } = { \pmb 0 } _ { E } + { \pmb x } _ { G }$ , c'est-à-dire : ${ \pmb x } = { \pmb x } _ { G }$ , ce qui montre que x appartient à G puisqu 'il est égal à un vecteur de G. L'inclusion Ker $p \subset G$ est donc démontrée 

- Réciproquement, considérons un vecteur $\pmb { x } _ { G }$ dans G. On a alors : ${ \pmb x } _ { G } = { \bf 0 } _ { E } + { \pmb x } _ { G }$ avec ${ \mathbf { 0 } } _ { E } \in F ,$ , ce qui signifie que $p ( { \pmb x } _ { G } ) = { \pmb 0 } _ { E }$ , autrement dit que $\pmb { x } _ { G } \in \mathrm { K e r } p$ et montre que $G$ est inclus dans Ker p. Par double inclusion , on a montré que Ker $p = G$ 

De même, si q désigne la projection vectorielle sur G parallèlement à F alors 

$$
\operatorname{Im} q = G \quad \text { et } \quad \operatorname{Ker} q = F.
$$

## Invariants et opposés

Soient E un OC-espace vectoriel et f un endomorphisme de E. Alors l'ensemble noté Inv f appelé ensemble des invariants de f et l'ensemble noté Opp f appelé ensemble des opposés de f définis par 

$$
\operatorname{Inv} f \stackrel {d e f.} {=} \{\boldsymbol {x} \in E \mid f (\boldsymbol {x}) = \boldsymbol {x} \} \quad \mathrm{et} \quad \operatorname{Opp} f \stackrel {d e f.} {=} \{\boldsymbol {x} \in E \mid f (\boldsymbol {x}) = - \boldsymbol {x} \}
$$

sont des sous-espaces de E. Pour s'en convaincre, il sufit de remarquer que Inv $f = \operatorname { K e r } \left( f - \operatorname { i d } _ { E } \right)$ puisque, pour tout $\pmb { x } \in E _ { : }$ 

$$
f (\boldsymbol {x}) = \boldsymbol {x} \iff f (\boldsymbol {x}) - \boldsymbol {x} = \mathbf {0} _ {E} \iff (f - \mathrm{id} _ {E}) (\boldsymbol {x}) = \mathbf {0} _ {E}.
$$

En procédant de même, on vérifie que Opp $f = \operatorname { K e r } \left( f + \operatorname { i d } _ { E } \right)$ · D ' après la proposition 9.6, Inv f et Opp f sont bien deux sous-espaces de E. 

Exemple Soient E un OC-espace vectoriel et F, G deux sous-espaces supplé- mentaires dans E. Si s désigne la symétrie vectorielle par rapport à F parallè- lement $\textsf { \textsf { a } } G$ alors 

$$
\operatorname{Inv} s = F \quad \text { et } \quad \operatorname{Opp} s = G.
$$

Commençons par vérifier la première égalité (ensembliste) Inv $s = F$ 

- Soit x E Inv s. Le vecteur x appartient à E et vérifie $\pmb { s } ( \pmb { x } ) = \pmb { x }$ . Puisque $E = F \oplus G ,$ x se décompose de manière unique sous la forme ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ avec $\pmb { x } _ { F } \in F$ et $\pmb { x } _ { G } \in G .$ . Par définition de s, on a : ${ \pmb s } ( { \pmb x } ) = { \pmb x } _ { F } - { \pmb x } _ { G }$ . L'égalité $\pmb { s } ( \pmb { x } ) = \pmb { x }$ s'écrit ainsi : 

$$
\pmb {x} _ {F} - \pmb {x} _ {G} = \pmb {x} _ {F} + \pmb {x} _ {G}.
$$

D 'où, après simplification par X F de part et d'autre de l 'égalité, x $\mathbf { \sigma } _ { G } = \mathbf { 0 } _ { E }$ Ainsi, $\pmb { x } = \pmb { x } _ { F } + \pmb { 0 } _ { E } = \pmb { x } _ { F }$ . Le vecteur x appartient donc à F puisqu'il est égal à un vecteur de F, ce qui montre l'inclusion Inv $s \subset F$ 

- Réciproquement, soit XF un vecteur de F. On a : ${ \pmb x } _ { F } = { \pmb x } _ { F } + { \pmb 0 } _ { E }$ avec ${ \mathbf { 0 } } _ { E } \in G .$ Par définition de s, on a alors : $\begin{array} { r } { s ( { \pmb x } _ { F } ) = { \pmb x } _ { F } - { \pmb 0 } _ { E } = { \pmb x } _ { F } } \end{array}$ , autrement dit $: ~ { \pmb x } _ { F } ~ \in \mathrm { \Sigma }$ Inv s . L'inclusion $_ F \subset$ Inv s est donc démontrée. On a donc montré l'égalité ensembliste Inv $s = F$ 

Vérifions maintenant la deuxième égalité (ensembliste) Opp s = G. la démonstration est très proche de la démonstration précédente 

- Soit $\pmb { x } \in \operatorname { O p p } s$ . Ainsi , $\textbf { \em x } \in \textbf { \em E }$ et $\pmb { s } ( \pmb { x } ) = - \pmb { x }$ . Puisque ${ \pmb x } = { \pmb x } _ { F } + { \pmb x } _ { G }$ avec $\pmb { x } _ { F } \in F$ et $\pmb { x } _ { G } \in G ,$ et par définition de s, l'égalité ${ \mathfrak { s } } ( { \pmb x } ) = - { \pmb x } ~ { \mathsf { s } } ^ { \prime } { \mathsf { e c r i t } }$ : 

$$
\boldsymbol {x} _ {F} - \boldsymbol {x} _ {G} = - (\boldsymbol {x} _ {F} + \boldsymbol {x} _ {G}).
$$

D 'où, en simplifiant cette fois-ci par $- \pmb { x } _ { G }$ à gauche et à droite de l'égalité,de $\pmb { x } _ { F } = \mathbf { 0 } _ { E }$ . Ainsi , ${ \pmb x } = { \pmb 0 } _ { E } + { \pmb x } _ { G } = { \pmb x } _ { G }$ . Le vecteur x est égal à un vecteur G. Il appartient donc à G. L'inclusion Opp $s \subset G$ est démontrée. 

- Soit ${ \pmb x } _ { G } \in G .$ À l'évidence, ${ \bf { x } } _ { G } ~ = ~ { \bf { 0 } } _ { E } + { \bf { x } } _ { G }$ avec ${ \bf 0 } _ { E } ~ \in ~ F$ . Ainsi, $\mathbf { \sigma } _ { s ( \pmb { x } _ { G } ) } = \mathbf { 0 } _ { E } - \mathbf { \sigma } _ { \pmb { x } _ { G } }$ (par définition de s) . On a donc : $\mathbf { \nabla } _ { \mathbf { \boldsymbol { s } } } ( \mathbf { \boldsymbol { x } } _ { G } ) \mathbf { \nabla } = \mathbf { \nabla } - \mathbf { \boldsymbol { x } } _ { G }$ , ce qui montre que $\pmb { x } _ { G } \in \operatorname { O p p } s _ { \mathrm { ; } }$ , l'inclusion G C Opp s s'en trouve démontrée. 

EXERCICE 2 Soit E un OC-espace vectoriel. 

1 - Soit p un projecteur de E. Montrer que 

$$
E = \operatorname{Im} p \oplus \operatorname{Ker} p.
$$

En déduire que p est la projection vectorielle sur lm p parallèlement à Ker p. 2 - Soit s une involution linéaire de E. Montrer que 

$$
E = \operatorname{Inv} s \oplus \operatorname{Opp} s.
$$

En déduire que s est la symétrie vectorielle par rapport à Inv s parallèlement à Opp s. 

Énonçons à présent une première caractérisation d'une application linéaire injective. 

PROPOSITION 9. 7 Soient E et F deux OC-espaces vectoriels. Pour qu 'une application linéaire f de E dans F soit injective, il faut et il sufit que 

$$
\operatorname{Ker} f = \{\mathbf {0} _ {E} \}.
$$

Démonstration Supposons f injective et montrons que Ker $f = \left\{ \mathbf { 0 } _ { E } \right\}$ . Soit x un vecteur appartenant au noyau de $f .$ . Le vecteur x appartient ainsi à E et vérifie $f ( { \pmb x } ) = { \pmb 0 } _ { F }$ . Remarquons que le vecteur ${ \bf 0 } _ { F }$ est l'image par f du vecteur $\mathbf { 0 } _ { E }$ . Ainsi , $f ( \pmb { x } ) = f ( \mathbf { 0 } _ { E } )$ et on en déduit que $\pmb { x } = \mathbf { 0 } _ { E }$ car $f$ est injective montrant ainsi que l 'unique élément du noyau est le vecteur nul. Réciproquement, supposons Ker $f = \left\{ \mathbf { 0 } _ { E } \right\}$ et déduisons-en que $f$ est injective. Considérons deux vecteurs x et y de E tels que $f ( { \pmb x } ) = f ( { \pmb y } )$ et montrons que ${ \pmb x } = { \pmb y }$ . On a les équivalences : 

$$
f (\boldsymbol {x}) = f (\boldsymbol {y}) \quad \Longleftrightarrow \quad f (\boldsymbol {x} - \boldsymbol {y}) = \mathbf {0} _ {F} \quad \Longleftrightarrow \quad \boldsymbol {x} - \boldsymbol {y} \in \operatorname{Ker} f.
$$

Le noyau Ker f étant réduit au vecteur nul, on a nécessairement $\pmb { x } - \pmb { y } = \pmb { 0 } _ { E }$ 2c'est-à-dire ${ \pmb x } = { \pmb y }$ 口

Remarque Soit f une application quelconque (en particulier non nécessaire ment linéaire) de E dans F. Alors, f est surjective si et seulement si, lm $f = F$ Cette caractérisation est vraie même si f n 'est pas linéaire. Par contre, i l n ' ya équivalence entre $\ll f$ est injective » e t « Ker $f = \left\{ \mathbf { 0 } _ { E } \right\} \gg$ que lorsque f est linéaire. 

L'exemple suivant illustre les notions de noyau et d'image pour un endomorphisme de $\mathbb { R } ^ { 3 }$ 

Exemple $\mathrm { O n }$ considère l'endomorphisme $f$ de ${ \mathbb { R } } ^ { 3 }$ qui au vecteur ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe le vecteur 

$$
\boldsymbol {y} = \left(x _ {1} + x _ {2}, x _ {2} + x _ {3}, x _ {1} + 2 x _ {2} + x _ {3}\right).
$$

Cherchons le noyau et l'image de $f .$ Commençons par chercher le noyau. Soit ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } ) \in \mathrm { K e r } { \pmb f }$ . On a : 

$$
f (\boldsymbol {x}) = (0, 0, 0).
$$

Autrement dit, $x _ { 1 } , x _ { 2 } , x _ { 3 }$ vérifient : 

$$
\left\{ \begin{array}{c c c c c c c} 0 & = & x _ {1} & + & x _ {2} \\ 0 & = & & & x _ {2} & + & x _ {3} \\ 0 & = & x _ {1} & + & 2 x _ {2} & + & x _ {3} \end{array} \right..
$$

Remarquons que la dernière équation est la somme des deux premières. On peut ainsi l 'éliminer. On se ramène à un système de deux équations à trois inconnues (qui sont $x _ { 1 } , \ x _ { 2 } \ \cot \ x _ { 3 } )$ . Pour résoudre ce système, on doit privilégier deux inconnues (disons $x _ { 1 }$ et $x _ { 2 } )$ et exprimer la solution en fonction de la troisième. On obtient $x _ { 1 } = x _ { 3 }$ et $x _ { 2 } = - x _ { 3 }$ . Un vecteur ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ appartenant à Ker f s 'écrit ainsi sous la forme générale : 

$$
\boldsymbol {x} = (x _ {3}, - x _ {3}, x _ {3}) = x _ {3} (1, - 1, 1)
$$

avec $x _ { 3 } \in \mathbb { R }$ Le noyau de f est donc la droite vectorielle de ${ \mathbb R } ^ { 3 }$ engendrée par le vecteur (non nul) $\pmb { u } = \left( 1 , - 1 , 1 \right)$ , ce que l 'on note : 

$$
\operatorname{Ker} f = \mathbb {R} \boldsymbol {u} \text {   avec   } \boldsymbol {u} = (1, - 1, 1).
$$

C 'est un sous-espace de dimension 1 . Déterminons maintenant l 'image de $f .$ Soit $\pmb { y } = ( y _ { 1 } , y _ { 2 } , y _ { 3 } )$ avec Y1 , y2 , y3 des réels, un vecteur appartenant à lm f. Ses coordonnées vérifient la relation $y _ { 3 } - y _ { 1 } - y _ { 2 } = 0$ puisque 

$$
\left(x _ {1} + 2 x _ {2} + x _ {3}\right) - \left(x _ {1} + x _ {2}\right) - \left(x _ {2} + x _ {3}\right) = 0.
$$

C 'est l'équation d'un plan vectoriel de ${ \mathbb R } ^ { 3 }$ . On a donc : 

$$
\operatorname{Im} f \subset \left\{\left(y _ {1}, y _ {2}, y _ {3}\right) \in \mathbb {R} ^ {3} \mid y _ {3} - y _ {1} - y _ {2} = 0 \right\},\tag{5}
$$

ce qui signifie en particulier que l'image de $f$ est un sous-espace de dimension au plus égale à 2. Remarquons que lm $f$ contient les vecteurs $\boldsymbol { \mathbf { \mathit { c } } } _ { 1 } = ( 1 , 0 , 1 )$ 1 $\boldsymbol { c } _ { 2 } = ( 1 , 1 , 2 )$ e t $\boldsymbol { c } _ { 3 } = \left( 0 , 1 , 1 \right)$ qui sont les images des trois vecteurs d e l a base canonique de ${ \mathbb R } ^ { 3 }$ , c 'est-à-dire : 

$$
\boldsymbol {c} _ {1} = f ((1, 0, 0)), \quad \boldsymbol {c} _ {2} = f ((0, 1, 0)) \quad \text { et } \quad \boldsymbol {c} _ {3} = f ((0, 0, 1)).
$$

Les trois vecteurs $\mathbf { { c } } _ { 1 } , \mathbf { { c } } _ { 2 } , \mathbf { { c } } _ { 3 }$ sont liés puisque ${ \pmb { c } } _ { 2 } = { \pmb { c } } _ { 1 } + { \pmb { c } } _ { 3 }$ . Les deux vecteurs $c _ { 1 }$ et $c _ { 3 }$ ne sont pas colinéaires ; ils forment ainsi une famille libre. On a donc : 

$$
\operatorname{Vect} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {3}\right) \subset \operatorname{Im} f.\tag{6}
$$

$\mathrm { L } \mathrm { { i m a g e } }$ de f est un sous-espace de dimension au moins égale à 2. En combi-<sub>n</sub>ant (5) et (6) on en déduit que l'image de $f$ est un sous-espace de dimension 2 et 

$$
\operatorname{Im} f = \left\{\left(y _ {1}, y _ {2}, y _ {3}\right) \in \mathbb {R} ^ {3} \mid y _ {3} - y _ {1} - y _ {2} = 0 \right\} = \operatorname{Vect} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {3}\right).
$$

L'application f n'est ni injective puisque Ker $f \neq \{ \mathbf { 0 } _ { \mathbb { R } ^ { 3 } } \}$ , ni surjective puisque <sub>l'</sub>ensemble lm $f$ est strictement inclus dans $F$ 

EXERCICE 3 On considère l'ensemble $\mathbb { R } _ { 2 } [ X ]$ muni d e sa structure usuelle de JR-espace vectoriel.= 

1 - Montrer que $\mathcal { C } = \left( 1 , X - 1 , ( X + 1 ) ^ { 2 } \right)$ est une base de $\mathbb { R } _ { 2 } [ X ]$ 

2 - Soit f l'application qui à tout polynôme $P$ de $\mathbb { R } _ { 2 } [ X ]$ lui associe 

$$
f (P) = 2 (X + 1) P - (X ^ {2} - 2 X + 1) P ^ {\prime}
$$

où $P ^ { \prime }$ désigne le polynôme dérivé de P. Montrer que $f$ est un endomorphisme de $\mathbb { R } _ { 2 } [ X ]$ . Déterminer lm $f$ et Ker $f$ . 

## 9.3 Image d'une famille de vecteurs par une application linéaire

## 9.3.1 Image d'une famille génératrice

Soit f une application linéaire de E dans F. Considérons une famille $\mathcal { G }$ génératrice de l'espace de départ E. Son image par $f ,$ la famille $f ( { \mathcal { G } } )$ , est génératrice de Vect $( f ( { \mathcal { G } } ) )$ qui est un sous-espace de l'espace d'arrivée F. Cet espace est en fait remarquable puisqu'il est égal à lm $f .$ . On a en efet le résultat suivant . 

PROPOSITION 9.8 Soient E et F deux OC- espaces vectoriels et f une application linéaire de E dans F. Si Ç est une famille génératrice de $E$ alors l 'image par f de $\mathcal { G }$ est génératrice du sous-espace lm $f$ de F. En d 'autres termes, 

$$
E = \operatorname{Vect} (\mathcal {G}) \quad \Longrightarrow \quad \operatorname{Im} f = \operatorname{Vect} (f (\mathcal {G})).
$$

Démonstration Soit $\mathcal { G }$ une famille génératrice de l'espace E. Supposons cette famille finie. La démonstration dans le cas d'une famille infinie ne pose pas de dificulté. Sa rédaction est laissée en exercice. Supposons $\mathcal { G } = \left( v _ { i } \right) _ { 1 \leqslant i \leqslant m } .$ Montrons que tout vecteur de lm f s'écrit comme une combinaison linéaire de= = la famille $f ( \mathcal { G } ) = \left( f ( \pmb { v } _ { i } ) \right) _ { 1 \leqslant i \leqslant m }$ . Soit $y \in \operatorname { I m } f .$ Il existea1, $\pmb { x } \in E$ tel que ${ \pmb y } = f ( { \pmb x } )$ Or, E étant engendré par97 il existe un <sub>m-uplet</sub> $( \alpha _ { 1 } , \ldots , \alpha _ { m } ) \in \mathbb { K } ^ { m }$ tel que 

$$
\pmb {x} = \alpha_ {1} \pmb {v} _ {1} + \dots + \alpha_ {m} \pmb {v} _ {m}.
$$

On en déduit alors, en appliquant $f ,$ l 'égalité suivante : 

$$
f (\pmb {x}) = f (\alpha_ {1} \pmb {v} _ {1} + \dots + \alpha_ {m} \pmb {v} _ {m}).
$$

Par linéarité de f et puisque $\pmb { y } = f ( \pmb { x } )$ , on obtient : 

$$
\boldsymbol {y} = \alpha_ {1} f (\boldsymbol {v} _ {1}) + \dots + \alpha_ {m} f (\boldsymbol {v} _ {m}),
$$

ce qui montre que y est combinaison linéaire des vecteurs $f ( \pmb { v } _ { 1 } ) , \dots , f ( \pmb { v } _ { m } )$ etO termine donc la démonstration. □ 

Exemple Reprenons l'exemple de l'endomorphisme f de ${ \mathbb R } ^ { 3 }$ qui au vecteur $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe le vecteur 

$$
\left(x _ {1} + x _ {2}, x _ {2} + x _ {3}, x _ {1} + 2 x _ {2} + x _ {3}\right).
$$

En utilisant la proposition 9 .8 , il est maintenant facile de trouver une famille génératrice de lm $f .$ Il sufit de calculer les images· des vecteurs d'une famille génératrice de l 'espace de départ $\mathbb { R } ^ { 3 }$ . Naturellement, la base canonique $B _ { c }$ de ${ \mathbb R } ^ { 3 }$ vient à l 'esprit , $\mathcal { B } _ { c } = ( ( 1 , 0 , 0 ) , ( 0 , 1 , 0 ) , ( 0 , 0 , 1 ) )$ . En notant 

$$
\boldsymbol {c} _ {1} = f ((1, 0, 0)), \quad \boldsymbol {c} _ {2} = f ((0, 1, 0)) \quad \text { et } \quad \boldsymbol {c} _ {3} = f ((0, 0, 1)),
$$

on a : 

$$
\begin{array}{r c l} \operatorname{Im} f & = & \operatorname{Vect} \big (f (\mathcal {B} _ {c}) \big) = \operatorname{Vect} \big (f ((1, 0, 0)), f ((0, 1, 0)), f ((0, 0, 1)) \big) \\ & = & \operatorname{Vect} \big (\underbrace {(1 , 0 , 1)} _ {= \boldsymbol {c} _ {1}}, \underbrace {(1 , 1 , 2)} _ {= \boldsymbol {c} _ {2}}, \underbrace {(0 , 1 , 1)} _ {= \boldsymbol {c} _ {3}} \big) = \operatorname{Vect} \big (\underbrace {(1 , 0 , 1)} _ {= \boldsymbol {c} _ {1}}, \underbrace {(0 , 1 , 1)} _ {= \boldsymbol {c} _ {3}} \big) \end{array}
$$

car $\pmb { c } _ { 2 } = \pmb { c } _ { 1 } + \pmb { c } _ { 3 }$ , On en déduit que $\dim _ { \mathbb { R } } ( \operatorname { I m } f ) = 2$ car $c _ { 1 }$ et $\mathbf { c } _ { 3 }$ forment une famille libre . 

## Cas d'un espace de départ de dimension finie

Considérons un OC-espace E de dimension finie égale à $p , F$ un OC-espace non nécessairement de dimension finie et $f$ une application linéaire de E vers F.E Soit $\pmb { \mathcal { B } } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { p } )$ une base de E, La famille B étant génératrice de (puisque c'est une base) , son image par f est génératrice de lm $f .$ . On a donc : 

$$
\operatorname{Im} f = \operatorname{Vect} \left(f (\boldsymbol {e} _ {1}), f (\boldsymbol {e} _ {2}), \dots , f (\boldsymbol {e} _ {p})\right).
$$

On en déduit l'égalité des dimensions : 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) = \dim_ {\mathbb {K}} \bigl (\operatorname{Vect} \left(f (e _ {1}), f (e _ {2}), \dots , f (e _ {p})\right) \bigr).
$$

Bien évidemment , les p vecteurs $f ( e _ { 1 } ) , f ( e _ { 2 } ) , \ldots , f ( e _ { p } )$ de l 'espace d 'arrivée F ne constituent pas nécessairement une famille libre dans F. Ainsi, la dimension du sous-espace lm f qu'ils engendrent est inférieure ou égale à $p .$ . Autrement dit , 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) \leqslant p = \dim_ {\mathbb {K}} (E).
$$

On a ainsi démontré le corollaire suivant . 

COROLLAIRE 9.3 Soient E et $F$ deux OC- espaces vectoriels et $f$ une $\ . a p p l i -$ cation linéaire de E dans F. Si E est de dimension finie alors lm $f$ est de dimension finie et 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) \leqslant \dim_ {\mathbb {K}} (E).
$$

Insistons sur le résultat de ce corollaire. Il stipule que si l'espace de départ E <sub>e</sub>st de dimension finie alors le sous-espace lm $f$ de l'espace d'arrivée $F$ est non seulement un sous-espace de dimension finie (et ce indépendamment de la dimension de l'espace d'arrivée $F _ { ; }$ , qui peut être finie ou infinie) , mais de plus , sa dimension est inférieure ou égale à celle de l'espace de départ E. En résumé, on dit qu'une application linéaire ne peut pas « augmenter » la dimension. 

## 9.3.2 Image d'une famille libre

Cherchons maintenant à répondre à la question suivante : l'image par une application linéaire d'une famille libre est-elle encore une famille libre ? Considérons pour cela une application linéaire $f$ de $E$ dans $F$ et $\mathcal { L }$ une famille libre de E . Par souci de simplification , supposons cette famille finie : $\mathcal { L } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { q } )$ $\mathtt { L a }$ famille $f ( { \mathcal { L } } ) = ( f ( v _ { 1 } ) , f ( v _ { 2 } ) , \ldots , f ( v _ { q } ) )$ ) est-elle libre ? Bien sûr, si deux vecteurs de $\mathcal { L }$ ont même image par f alors , clairement , la famille $f ( \mathcal { L } )$ n 'est pas libre puisqu'elle contient deux vecteurs identiques. Remarquons que cette situation $\boldsymbol { \mathrm { n ^ { \prime } } }$ arrive pas si $f$ est injective. Revenons au cas général et essayons de voir $\grave { \mathbf { a } }$ quelle condition les vecteurs de $f ( \mathcal { L } )$ forment une famille libre dans $F$ Partons d e la relation d e liaison : 

$$
\alpha_ {1} f (\boldsymbol {v} _ {1}) + \alpha_ {2} f (\boldsymbol {v} _ {2}) + \dots + \alpha_ {q} f (\boldsymbol {v} _ {q}) = \mathbf {0} _ {F}
$$

où $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { q }$ appartiennent à Remarqua.nt que ${ \bf 0 } _ { F } = f ( { \bf 0 } _ { E } )$ et utilisant la linéarité de $f ,$ cette relation de liaison s'écrit : 

$$
f (\alpha_ {1} \boldsymbol {v} _ {1} + \alpha_ {2} \boldsymbol {v} _ {2} + \dots + \alpha_ {q} \boldsymbol {v} _ {q}) = f (\mathbf {0} _ {E}).\tag{7}
$$

Sans aucune hypothèse supplémentaire sur l'application $f ,$ on ne peut rien en déduire. Si maintenant on suppose que f est injective alors de (7) il vient 

$$
\alpha_ {1} \pmb {v} _ {1} + \alpha_ {2} \pmb {v} _ {2} + \dots + \alpha_ {q} \pmb {v} _ {q} = \mathbf {0} _ {E},
$$

d'où $\alpha _ { 1 } = \alpha _ { 2 } = \ldots = \alpha _ { q } = 0$ puisque $\mathcal { L }$ est précisément une famille libre dans E. On a ainsi démontré (dans le cas d 'une famille finie libre) la proposition suivante. 

PROPOSITION 9.9 Soient E, F deux OC- espaces vectoriels et $f$ une applica tion linéaire injective de E dans $F$ . Si $\mathcal { L }$ est une famille libre dans $E$ alors $f ( \mathcal { L } )$ est une famille libre dans $F .$ 

<sup>D</sup>émonstration I l reste à démontrer c e résultat dans l e cas d'une famille $\mathcal { L }$ infinie libre dans E. C'est immédiat en appliquant le raisonnement précédentD pour chaque famille finie extraite de $f ( \mathcal { L } )$ □ 

Étant donnée une application linéaire J de $E$ dans $F ,$ le fait que l 'ima<sub>g</sub>e par $f$ d 'une famille libre $\mathcal { L }$ de $E$ soit libre dans $F$ ne permet pas de conclure que $f$ est inj ective. Pour $\mathbf { s } ^ { \prime } \mathbf { e n }$ convaincre, il sufit de considérer l'endomorphisme $f$ de $\mathbb { K } ^ { 3 }$ qui à $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe $( x _ { 1 } , x _ { 2 } , 0 )$ . La famille $\mathcal { L } = \left( ( 1 , 0 , 1 ) , ( 0 , 1 , 1 ) \right)$ est libre dans ${ \mathbb K } ^ { 3 }$ (c'est immédiat) . Son image par $f ,$ la famille $f ( \mathcal { L } ) = \big ( ( 1 , 0 , 0 ) , ( 0 , 1 , 0 ) \big )$ , est libre aussi dans $\mathbb { K } ^ { 3 }$ et pourtan $f$ n 'est pas injective car son noyau n'est pas réduit au vecteur nul : 

$$
f ((0, 0, 1)) = (0, 0, 0).
$$

En revanche, si l'image de toute famille libre de $E$ est libre dans $F$ alors , cette fois-ci, on peut en déduire que $f$ est inj ective. Montrons-le. Soit x un vecteur appartenant au noyau de $f .$ . On a donc $\pmb { x } \in E$ et ${ f } ( { \pmb x } ) = { \bf 0 } _ { F }$ . Considérons alors la famille notée $\mathcal { L } _ { x }$ constituée de l 'unique vecteur x. Autrement dit , 

$$
\mathcal {L} _ {\boldsymbol {x}} = (\boldsymbol {x}).
$$

L'image par f de $\mathcal { L } _ { x }$ est la famille 

$$
f (\mathcal {L} _ {\boldsymbol {x}}) = (f (\boldsymbol {x})) = (\mathbf {0} _ {F})
$$

puisque x E Ker f. Utilisons à présent notre hypothèse, à savoir que l'imageCœ par $f$ de toute famille libre dans $E$ est libre dans $F .$ Clairement , la famille $\mathcal { L } _ { x }$ ne peut pas être libre dans E car sinon son image par $f$ serait elle-même libre dans $F ,$ ce qui n'est pas le cas . Si $\mathcal { L } _ { x }$ n 'est pas libre, c'est qu 'elle est liée. Comme elle est constituée d'un seul vecteur, cela signifie que ce vecteur est nécessairement nul . En d'autres termes , $\pmb { x } = \mathbf { 0 } _ { E }$ . Le noyau de $f$ étant réduit au vecteur nul, $f$ est donc injective. 

L'image par une application linéaire d'une famille liée est-elle encore liée? 

Pour répondre à cette question, considérons une application linéaire $f$ de dans $F ,$ avec $E , F$ deux :OC-espaces vectoriels, et $\mathcal { L } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { q } )$ une famille (finie) liée. D 'après la définition 8.8 (voir en page 329) , cela signifie qu'il existe $q$ scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { q }$ appartenant à= $\mathbb { K } ,$ , dont un au moins est non nul, tels que $\alpha _ { 1 } \pmb { v } _ { 1 } + \alpha _ { 2 } \pmb { v } _ { 2 } + . . . + \alpha _ { q } \pmb { v } _ { q } = \pmb { 0 } _ { E }$ et donc, en appliquant $f$ et en utilisant la linéarité de $f ,$ , tels que 

$$
\alpha_ {1} f (\boldsymbol {v} _ {1}) + \alpha_ {2} f (\boldsymbol {v} _ {2}) + \dots + \alpha_ {q} f (\boldsymbol {v} _ {q}) = \mathbf {0} _ {F}.
$$

La famille $f ( { \mathcal { L } } ) = ( f ( v _ { 1 } ) , f ( v _ { 2 } ) , \ldots , f ( v _ { q } ) )$ est donc liée dans $F .$ . Par consé- quent , à la question « L'image par une application linéaire d 'une famille liée est-elle encore liée $? \ \gg$ on peut répondre par l'afirmative, et ce sans supposer que l'application $f$ soit injective (il lui sufit d 'être linéaire) . Par contraposition si $f ( \mathcal { L } )$ est une famille libre dans $F$ alors la famille $\mathcal { L }$ est libre dans $E .$ 

En particulier, si en plus d 'être linéaire, l'application $f$ est inj ective alors, d ' après la proposition 9 . 9 , si $\mathcal { L }$ est une famille libre dans $E$ alors $f ( \mathcal { L } )$ est une famille libre dans F. Nous venons de montrer que la réciproque était tou-,C <sub>jo</sub>urs vraie. Ainsi, si f est inj ective alors $\mathcal { L }$ est libre dans E si et seulement si, $\dot { \boldsymbol f } ( \mathcal { L } )$ est libre dans $F .$ 

## 9.3.3 Image d'une base

Après s'être intéressé à l'image d 'une famille génératrice à la proposition 9 .8 , <sub>p</sub>uis à celle d'une famille libre à la proposition 9 . 9 , il est à présent naturel <sub>d</sub>e s 'intéresser à l 'image d 'une famille qui est à la fois libre et génératrice , <sub>a</sub>utrement dit à l'image d 'une base. Se pose alors la question suivante : l'image par une application linéaire $f$ de E dans F d'une base de E constitue-t-elle une base de $F ?$ 

Pour y répondre, considérons une application linéaire f de E dans F, avec E, F deux OC-espaces, et B une base de $E ,$ et examinons les deux questions suivantes . 

- De quel sous-espace de l 'espace d'arrivée F la famille f (B) est-elle génératrice ? D 'après la proposition 9 .8 , on sait que la famille f (B) est génératrice du sous-espace lm f puisque B est génératrice de E 

- La famille f (B) est-elle libre dans F ? La famille B étant libre dans $E ,$ on a vu que pour que f (B) soit libre dans F , il sufit que $f$ soit inj ective (voir la proposition 9.9) . 

Par conséquent , on peut donner un premier élément de réponse : si l'application linéaire f est injective alors l'image par f d'une base de E est une base, non pas de tout l'espace d'arrivée F, mais seulement de son sous-espace lm f. La proposition suivante complète cette réponse. Elle fournit une seconde caractérisation d'une application linéaire injective. 

PROPOSITION 9. 1 0 Soient E, F deux OC- espaces vectoriels, f une application linéaire de E dans $F$ et B une base de E. L 'application f est injective si et seulement si, f ( B) est une base de lm f . 

Démonstration Nous avons déjà établi e n préambule que s i f est injective alors l'image par f de B est une base du sous-espace lm f. Réciproquement, supposons que $f ( B )$ est une base de lm $f$ et déduisons-en que le noyau de= $f$ est réduit au vecteur nul . Intéressons-nous en particulier au cas où $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ (la rédaction dans le cas d'une base infinie est laissée en exercice) . Soit x E Ker $f .$ Puisque x appartient à $E ,$ nous pouvons le décomposer dans la base B. Notant $x _ { 1 } , x _ { 2 } , \ldots , x _ { n }$ ses coordonnées par rapport à $B _ { ; }$ on a : 

$$
\pmb {x} = x _ {1} \pmb {e} _ {1} + x _ {2} \pmb {e} _ {2} + \dots + x _ {n} \pmb {e} _ {n}.
$$

D'où, en appliquant $f ,$ en utilisant la linéarité de f et le fait que $f ( { \pmb x } ) = { \bf 0 } _ { F }$ (puisque x E Ker !) : 

$$
\mathbf {0} _ {F} = x _ {1} f (\boldsymbol {e} _ {1}) + x _ {2} f (\boldsymbol {e} _ {2}) + \dots + x _ {n} f (\boldsymbol {e} _ {n}).
$$

Or, par hypothèse, les vecteurs $f ( e _ { 1 } ) , f ( e _ { 2 } ) , . . . , f ( e _ { n } )$ sont libres dans $F$ (puisqu'ils forment une base de $F )$ . On déduit de la relation précédente que $x _ { 1 } \ = \ x _ { 2 } \ = \ \dots \ = \ x _ { n } \ = \ 0$ et donc que $\textbf { \em x } = \textbf { 0 } _ { E }$ . On a ainsi montré queO Ker $f = \left\{ \mathbf { 0 } _ { E } \right\}$ · L'application f est injective. □ 

Si en plus d'être injective, l'application linéaire f de E dans $F$ est surjective (c'est-à-dire si lm $f = F )$ alors l'image de la base B par f est une base de l'espace F tout entier. 

On a donc aussi le résultat suivant qui fournit une caractérisation d'une application linéaire bijective. 

COROLLAIRE 9.4 Soient E, F deux OC-espaces vectoriels, B une base de et f une application linéaire de E dans F . L 'application f est bijective si e seulement si, f (B) est une base de F . 

L e résultat d u corollaire 9 . 4 peut nous aider à trouver l a dimension d'un espace $F _ { ; }$ , et par la même occasion à en construire une base. La méthode consiste à trouver un isomorphisme f de E dans $F$ où $E$ est un espace de notre choix dont on connaît à la fois la dimension et une base. Si l'espace de départ E est de dimension finie alors l'espace d'arrivée $F$ est lui aussi de dimension finieF De plus, et c'est là tout l'intérêt de la méthode, on connaît la dimension de F. puisque dimoc $( F ) = \dim _ { \mathbb { K } } ( E )$ . Enfin, on sait comment obtenir une base de Il sufit de calculer l'image d'une base (quelconque) de E. Illustrons ces propo avec l'exemple des suites de Fibonacci généralisées. 

Exemple (Suites de Fibonacci généralisées) Soit $( p , q ) \in \mathbb { C } \times \mathbb { C }$ On sait que l'ensemble $F _ { p , q }$ constitué des suites complexes $( u _ { n } ) _ { n \in \mathbb { N } }$ vérifiant la relation de double récurrence suivante : 

$$
\forall n \in \mathbb {N} u _ {n + 2} + p u _ {n + 1} + q u _ {n} = 0\tag{8}
$$

est un sous-espace de l'espace vectoriel $E = { \mathcal { A } } ( \mathbb { N } , \mathbb { C } )$ (voir page 3 18) . On sait aussi que l'espace $E$ est de dimension infinie mais qu'en est-il du sous-espace $F _ { p , q } ?$ Est-il de dimension finie ou infinie ? On remarque que toute suite de Fibonacci généralisée est entièrement caractérisée par la donnée de ses deux premiers termes . En efet, si $( u _ { n } ) _ { n \in \mathbb { N } }$ et $( v _ { n } ) _ { \mathfrak { n } \in \mathbb { N } }$ sont deux suites de $F _ { p , q }$ telles que $u _ { 0 } = v _ { 0 }$ et $u _ { 1 } = v _ { 1 }$ alors on vérifie, par récurrence sur $n _ { \mathfrak { s } }$ que $u _ { n } = v _ { n }$ pour tout $n \in \mathbb { N } .$ Les deux suites $( u _ { n } ) _ { n \in \mathbb { N } }$ e t $( v _ { n } ) _ { n \in \mathbb { N } }$ sont donc identiquesIC On a ainsi identifié une application de $\mathbb { C } ^ { 2 }$ dans $F _ { p , q }$ , qui au couple $( \alpha , \beta ) \in \mathbb { C } ^ { 2 }$ associe l'unique suite $( u _ { n } ) _ { n \in \mathbb { N } }$ de $F _ { p , q }$ caractérisée par ses deux premiers termes u0 = a et $u _ { 1 } = \beta$ {. Notons $\Phi _ { p , q }$ cette application. 

Nous allons vérifier que $\Phi _ { p , q }$ définit bien un isomorphisme de $\mathbb { C } ^ { 2 }$ dans $F _ { p , q }$ 

- Commençons par vérifier que>., $\Phi _ { p , q }$ est linéaire. Soient $( \alpha , \beta ) , ( \alpha ^ { \prime } , \beta ^ { \prime } )$ deux couples de $\mathbb { C } ^ { 2 }$ et $\lambda , \lambda ^ { \prime }$ deux complexes. L'image par $\Phi _ { p , q }$ du couple $( \alpha , \beta )$ est la suite $( u _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ caractérisée par $u _ { 0 } = \alpha$ et $u _ { 1 } = \beta$ {. De même,par l'image par $\Phi _ { p , q }$ du couple $( \alpha ^ { \prime } , \beta ^ { \prime } )$ est la suite $( v _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ caractérisée $v _ { 0 } = \alpha ^ { \prime }$ et $v _ { 1 } = \beta ^ { \prime }$ '. Ainsi , $\lambda \Phi _ { p , q } ( \ l ( \alpha , \beta ) ) + \lambda ^ { \prime } \Phi _ { p , q } ( \ l ( \alpha ^ { \prime } , \beta ^ { \prime } ) )  ( w _ { n } ) _ { n \in \mathbb { N } } \in { \cal F } _ { p , q }$ où $w _ { n } = \lambda u _ { n } + \lambda ^ { \prime } v _ { n }$ pour tout $n \in \mathbb { N }$ . En particulier, en prenant $n = 0$ et $n = 1 ,$ , on a : 

$$
w _ {0} = \lambda u _ {0} + \lambda^ {\prime} v _ {0} \quad \mathrm{et} \quad w _ {1} = \lambda u _ {1} + \lambda^ {\prime} v _ {1}.
$$

Intéressons-nous à présent à l 'image par $\Phi _ { p , q }$ de $\lambda ( \alpha , \beta ) + \lambda ^ { \prime } ( \alpha ^ { \prime } , \beta ^ { \prime } )$ . On a : 

$$
\lambda (\alpha , \beta) + \lambda^ {\prime} (\alpha^ {\prime}, \beta^ {\prime}) = (\lambda \alpha + \lambda^ {\prime} \alpha^ {\prime}, \lambda \beta + \lambda^ {\prime} \beta^ {\prime}).
$$

Ainsi, l 'image par $\Phi _ { p , q }$ de $\lambda ( \alpha , \beta ) + \lambda ^ { \prime } ( \alpha ^ { \prime } , \beta ^ { \prime } )$ est la suite $( t _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ caractérisée par $t _ { 0 } = \lambda \alpha + \lambda ^ { \prime } \alpha ^ { \prime }$ et $t _ { 1 } = \lambda \beta + \lambda ^ { \prime } \beta ^ { \prime }$ . Or, u0 = a et $u _ { 1 } = \beta$ d'une part, et $v _ { 0 } = \alpha ^ { \prime }$ et $\upsilon _ { 1 } = \beta ^ { \prime }$ d'autre part . On a donc : 

$$
t _ {0} = \lambda u _ {0} + \lambda^ {\prime} v _ {0} \quad \mathrm{et} \quad t _ {1} = \lambda u _ {1} + \lambda^ {\prime} v _ {1}.
$$

Les suites $( w _ { n } ) _ { n \in \mathbb { N } }$ et $( t _ { n } ) _ { n \in \mathbb { N } }$ , toutes les deux dans $F _ { p , q } { \mathrm { : } }$ , coïncident pour $n = 0 \mathrm { ~ e t ~ } n = 1$ . Elles sont donc identiques , établissant ainsi que 

$$
\Phi_ {p, q} (\lambda (\alpha , \beta) + \lambda^ {\prime} (\alpha^ {\prime}, \beta^ {\prime})) = \lambda \Phi_ {p, q} ((\alpha , \beta)) + \lambda^ {\prime} \Phi_ {p, q} ((\alpha^ {\prime}, \beta^ {\prime})).
$$

L'application $\Phi _ { p , q }$ est donc linéaire. 

- Elle est surjective puisque toute suite $( u _ { n } ) _ { n \in \mathbb { N } }$ de $F _ { p , q }$ possède au moins un antécédent par $\Phi _ { p , q }$ (il sufit de prendre $\alpha = u _ { 0 }$ et $\beta = u _ { 1 } )$ 

- Enfin, elle est injective. Pour s'en convaincre, prenons un élément $( \alpha , \beta )$ de Ker $\Phi _ { p , q }$ · Son image par $\Phi _ { p , q }$ est la suite nulle. En particulier , ses deux premiers termes sont nuls, autrement dit $: \alpha = \beta = 0$ 

Comme nous l'avions annoncé, l'application $\Phi _ { p , q }$ ainsi construite définit bien un isomorphisme de $\mathbb { C } ^ { 2 }$ dans $F _ { p , q }$ · L'espace $\mathbb { C } ^ { 2 }$ étant de dimension 2, l 'espace d'arrivée, $F _ { p , q ; \ l }$ , est alors lui-même de dimension 2. On en obtient une base en calculant l'image parBe $\Phi _ { p , q }$ d'une base de l'espace de départ $\mathbb { C } ^ { 2 }$ . Choisissons la base canonique $\boldsymbol { B } _ { \mathrm { c } } = \big ( ( \mathrm { i } , \mathrm { 0 } ) , ( 0 , 1 ) \big )$ de $\mathbb { C } ^ { 2 }$ . L 'image de ( 1 , 0) par $\Phi _ { p , q }$ est la suite $( a _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ caractérisée par $a _ { 0 } = 1$ et $a _ { 1 } = 0$ . De (8) , il vient : $a _ { 2 } = - q$ $a _ { 3 } = p q , a _ { 4 } = - p ^ { 2 } q + q ^ { 2 }$ , etc. On a donc : 

$$
(a _ {n}) _ {n \in \mathbb {N}} = \Phi_ {p, q} ((1, 0)) = (1, 0, - q, p q, - p ^ {2} q + q ^ {2}, \dots).
$$

L'image de $( 0 , 1 )$ par $\Phi _ { p , q }$ est la suite $( b _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ caractérisée par $b _ { 0 } = 0$ et $b _ { 1 } = 1$ . De (8) , il vient : $b _ { 2 } = - p , b _ { 3 } = p ^ { 2 } - q , b _ { 4 } = 2 p q - p ^ { 3 }$ , etc. On a donc : 

$$
(b _ {n}) _ {n \in \mathbb {N}} = \Phi_ {p, q} ((0, 1)) = (0, 1, - p, p ^ {2} - q, 2 p q - p ^ {3}, \dots).
$$

Les deux suites $( a _ { n } ) _ { n \in \mathbb { N } }$ et $( b _ { n } ) _ { n \in \mathbb { N } }$ ainsi construites sont en pratique peu utilisées car peu maniables. On leur préfèrera d'autres bases. La recherche de ces nouvelles bases fait l'objet de l'exercice 7 donné en fin de chapitre. 

PROPOSITION 9. 1 1 Soient E et F deux OC-espaces vectoriels de dimensions finies. Une condition nécessaire et sufisante pour que E et F soient isomorphes est que 

$$
\dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (F).
$$

Démonstration Supposons E et $F$ isomorphes. Il existe donc un isomor phisme <I> de E vers F. Soit B une base de E. On a card(B) = dimoc E( ) D 'après le corollaire 9.4, <I> (B) est une base de F. On a donc card(<I> (B) ) : dimoc (F) . Or, B et $\Phi ( B )$ sont deux familles de même cardinal . On en dédui que $\dim _ { \mathbb { K } } ( E ) = \dim _ { \mathbb { K } } ( F )$ . Réciproquement, supposons les deux espaces E et $F$ de même dimension p. Soient $\pmb { { \cal B } } = ( e _ { i } ) _ { 1 \leqslant i \leqslant p }$ une base de E et ${ \mathcal B } ^ { \prime } = ( e _ { i } ^ { \prime } ) _ { 1 \leqslant i \leqslant p }$ une base de F. Considérons l'application <I> qui transforme $_ { \mathfrak { z } }$ en $B ^ { \prime }$ , définie par : 

$$
\forall i \in \{1, 2, \dots , p \} \quad \Phi (\boldsymbol {e} _ {i}) = \boldsymbol {e} _ {i} ^ {\prime}.
$$

On en déduit que les deux espaces $E$ et $F$ sont isomorphes puisque l'application <I> définit un isomorphisme de E vers $F$ (cela se justifie en utilisant leO corollaire 9 .4) . □ 

Remarque D'après la proposition 9. 1 1 , tout IK-espace vectoriel E de dimension $n \geqslant 1$ est isomorphe à $\mathbb { K } ^ { n }$ . L'application <I> de $\mathbb { K } ^ { n }$ dans l'espace E muni de la base $\pmb { \mathcal { B } } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \dots , \pmb { u } _ { n } )$ , définie par 

$$
\Phi : \left(x _ {1}, x _ {2}, \dots , x _ {n}\right) \in \mathbb {K} ^ {n} \longmapsto x _ {1} \boldsymbol {u} _ {1} + x _ {2} \boldsymbol {u} _ {2} + \dots + x _ {n} \boldsymbol {u} _ {n} \in E
$$

constitue un isomorhisme entre $\mathbb { K } ^ { n }$ et E. Elle transforme la base canonique de $\mathbb { K } ^ { n }$ en B. En efet, $\Phi ( ( 1 , 0 , \dots , 0 ) ) = \pmb { u } _ { 1 } , \dots , \Phi ( ( 0 , 0 , \dots , 1 ) ) = \pmb { u } _ { n }$ 

EXERCICE 4 Soient E un JR.-espace vectoriel de dimension 2 muni d'une base $\boldsymbol { B } = ( u , v )$ et m un réel. On considère l 'endomorphisme $f _ { m }$ de $E$ défini par : 

$$
\left\{ \begin{array}{l l} f _ {m} (\boldsymbol {u}) = m \boldsymbol {u} + (m + 1) \boldsymbol {v} \\ f _ {m} (\boldsymbol {v}) = (m - 1) \boldsymbol {u} + (m - 2) \boldsymbol {v} \end{array} \right.
$$

1 - Pour quelles valeurs de m l 'endomorphisme $f _ { m }$ est-il bij ectif ? 

2 - Déterminer Ker $f _ { m }$ et lm $f _ { m }$ suivant m. 

<sup>•</sup> <sup>•</sup> 3 - Rechercher les mvanants $( \bar { 1 } 0 )$ de $f _ { m }$ · 

## 9.4 Rang d'une application linéaire

Dans ce paragraphe, E désigne un IK-espace vectoriel de dimension finie. Tout sous-espace vectoriel de E est nécessairement de dimension finie. 

## 9.4.1 Rang d'une application linéaire

Comme on l'a vu au corollaire 9.3, si E est un IK-espace de dimension finie et si f est une application linéaire de E dans F alors lm f est de dimension finie La définition suivante a donc un sens. 

D ÉFINITION 9.6 Soient E un OC - espace vectoriel de dimension finie et F un ][{-espace vectoriel (non nécessairement de dimension finie) . Le rang d'une aplication linéaire f de E dans $F$ est la dimension de l 'image de f. On le <sub>n</sub>ote rg f. Autrement dit, 

$$
\operatorname{rg} f \stackrel {d e f.} {=} \dim_ {\mathbb {K}} (\operatorname{Im} f).
$$

I sistons sur le fait que cette définition est indépendante de la dimension de <sub>l'</sub>espace d'arrivée $F ,$ ce dernier pouvant être de dimension finie ou infinie. 

Rappelons que si dimoc (E) = p et $\pmb { \mathcal { B } } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { p } )$ est une base de E alor Im $\bar { \boldsymbol { f } } = \mathrm { V e c t } \left( f ( \boldsymbol { e } _ { 1 } ) , f ( \boldsymbol { e } _ { 2 } ) , \ldots , f ( \boldsymbol { e } _ { p } ) \right)$ , d'où en passant aux dimensions, 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) = \dim_ {\mathbb {K}} \left(\operatorname{Vect} \left(f \left(e _ {1}\right), f \left(e _ {2}\right), \dots , f \left(e _ {p}\right)\right)\right).
$$

On a donc : 

$$
\operatorname{rg} f = \operatorname{rg} \left(f (e _ {1}), f (e _ {2}), \dots , f (e _ {p})\right).
$$

D'après le corollaire 9 . 3 , di $\mathtt { n _ { \mathbb { K } } } ( \operatorname { I m } f ) \leqslant \dim _ { \mathbb { K } } ( E )$ . On a donc : 

$$
\operatorname{rg} f \leqslant \dim_ {\mathbb {K}} (E).\tag{9}
$$

De plus, si l'espace d'arrivée F est de dimension finie alors, lm f étant un� sous-espace vectoriel de $F ,$ on a aussi : dim $\mathsf { \iota } _ { \mathbb { K } } ( \operatorname { I m } f ) \leqslant \dim _ { \mathbb { K } } ( F ) , \mathsf { c } ^ { \prime } \mathsf { e s t - a - d i r e }$ : 

$$
\operatorname{rg} f \leqslant \dim_ {\mathbb {K}} (F).\tag{10}
$$

combinant (9) et ( 1 0) , on obtient $\mathrm { { r g } } f \leqslant \mathrm { { m i n } } \big \{ \mathrm { { d i m } } _ { \mathbb { K } } ( E ) , \mathrm { { d i m } } _ { \mathbb { K } } ( F ) \big \}$ . On résume ces résultats dans la proposition suivante 

PROPOSITION 9.12 Soient E, F deux OC-espaces vectoriels avec E de dimension finie et F de dimension quelconque, et f une application linéaire de E� dans F. Alors� $\arg f \leqslant \dim _ { \mathbb { K } } ( E )$ . De plus, si F est de dimension finie alors $\mathfrak { r g } f \leqslant \mathrm { m i n } \big \{ \mathrm { d i m } _ { \mathbb { K } } ( E ) , \mathrm { d i m } _ { \mathbb { K } } ( F ) \big \}$ 

## 9.4.2 Théorème du rang

Le théorème suivant est fondamental en algèbre linéaire. Nous l'utiliserons àde multiples reprises. 

THÉORÈME 9.1 (du rang) Soient E un OC-espace vectoriel de dimension finie et F un OC-espace vectoriel non nécessairement de dimension finie. Pour toute application linéaire f deE dans F, on a : 

$$
\dim_ {\mathbb {K}} (E) = \operatorname{rg} f + \dim_ {\mathbb {K}} (\operatorname{Ker} f).
$$

Démonstration Supposons l'application $f$ non nulle (la démonstration es<sub>t</sub> immédiate lorsque $f$ est nulle) . Puisque E est de dimension finie, Ker f et lmj= sont aussi de dimensions finies. Notons= $q = \dim _ { \mathbb { K } } ( \operatorname { K e r } f )$ et $r =$ dimoc (lm f). Soient $B _ { \mathrm { K e r } f } = ( \pmb { w } _ { 1 } , \dots , \pmb { w } _ { q } )$ une base de Ker f et $\mathcal { B } _ { \mathrm { I m } f } = ( \ell _ { 1 } , \ldots , \ell _ { r } )$ une ba se de lm $f .$ Notons que $\scriptstyle B _ { \mathrm { K e r } f }$ et $B _ { \mathrm { I m } f }$ sont constitués de vecteurs n'appartenant pas au même espace vectoriel : les vecteurs de $\scriptstyle B _ { \mathrm { K e r } f }$ sont contenus dans l'espace de départ et ceux de $B _ { \mathrm { I m } f }$ dans l'espace d'arrivée. Pour tout $i \in \{ 1 , \ldots , r \}$ il existe un vecteur $\pmb { u } _ { i }$ appartenant à E tel que $f ( \boldsymbol { u } _ { i } ) = \ell _ { i }$ . La démonstration consiste à montrer que la famille B constituée des q vecteurs $\boldsymbol w _ { 1 } , \ldots , \boldsymbol w _ { q }$ augmentés des r vecteurs $\mathbf { } u _ { 1 } , \ldots , \mathbf { } u _ { r }$ constitue une base de E. 

Montrons que les $q + r$ vecteurs ${ \pmb w } _ { 1 } , \ldots , { \pmb w } _ { q } , { \pmb u } _ { 1 } , \ldots , { \pmb u } _ { r }$ sont libres dans Considérons la relation de liaison : 

$$
\alpha_ {1} \pmb {w} _ {1} + \dots + \alpha_ {q} \pmb {w} _ {q} + \beta_ {1} \pmb {u} _ {1} + \dots + \beta_ {r} \pmb {u} _ {r} = \mathbf {0} _ {E}\tag{11}
$$

où ${ \alpha } _ { 1 } , \ldots , { \alpha } _ { q } , { \beta } _ { 1 } , \ldots , { \beta } _ { r }$ appartiennent à K En appliquant f à ( 1 1) et en utilisant le fait que f est linéaire, on obtient : 

$$
\alpha_ {1} f (\boldsymbol {w} _ {1}) + \dots + \alpha_ {q} f (\boldsymbol {w} _ {q}) + \beta_ {1} f (\boldsymbol {u} _ {1}) + \dots + \beta_ {r} f (\boldsymbol {u} _ {r}) = \mathbf {0} _ {F}.
$$

Or $f ( { \pmb w } _ { 1 } ) = . . . = f ( { \pmb w } _ { q } ) = \mathbf { 0 } _ { F }$ puisque $w _ { i } \in \operatorname { K e r } f$ pour tout $i \in \{ 1 , \ldots , q \}$ et $f ( \pmb { u } _ { 1 } ) = \ell _ { 1 } , \ldots , f ( \pmb { u } _ { r } ) = \ell _ { r }$ . L'égalité précédente s'écrit ainsi : 

$$
\beta_ {1} \ell_ {1} + \dots + \beta_ {r} \ell_ {r} = \mathbf {0} _ {F}.
$$

On en déduit $\beta _ { 1 } = . . . = \beta _ { r } = 0$ puisque $\mathcal { B } _ { \mathrm { I m } f } = ( \ell _ { 1 } , \ldots , \ell _ { r } )$ est une base de lm $f$ et donc, a fortiori, une famille libre dans F. La relation de liaison (11) s'écrit maintenant : 

$$
\alpha_ {1} \boldsymbol {w} _ {1} + \dots + \alpha_ {q} \boldsymbol {w} _ {q} = \mathbf {0} _ {E}.
$$

Il en résulte que $\alpha _ { 1 } = . . . = \alpha _ { q } = 0$ car $B _ { \mathrm { K e r } f } = ( \pmb { w } _ { 1 } , \dots , \pmb { w } _ { q } )$ est une base de Ker $f$ et donc, a fortiori, une famille libre dans E. 

Montrons à présent que les $q + r$ vecteurs ${ \pmb w } _ { 1 } , \ldots , { \pmb w } _ { q } , { \pmb u } _ { 1 } , \ldots , { \pmb u } _ { r }$ . sont générateurs de l'espace E. Soit x un vecteur appartenant à E. Son image par f appartient à lm $f .$ Les vecteurs $\ell _ { 1 } , \ldots , \ell _ { r }$ étant générateurs de l 'image de f (puisqu 'ils en constituent une base) , il existe un r-uplet $( \beta _ { 1 } , \ldots , \beta _ { r } ) \in \mathbb { K } ^ { r }$ tel que 

$$
f (\boldsymbol {x}) = \beta_ {1} \ell_ {1} + \dots + \beta_ {r} \ell_ {r} = \beta_ {1} f (\boldsymbol {u} _ {1}) + \dots + \beta_ {r} f (\boldsymbol {u} _ {r}).
$$

Par linéarité de $f ,$ on en déduit : 

$$
f \left(\boldsymbol {x} - \left(\beta_ {1} \boldsymbol {u} _ {1} + \dots + \beta_ {r} \boldsymbol {u} _ {r}\right)\right) = \mathbf {0} _ {F},
$$

ce qui montre que le vecteur $\pmb { x } - ( \beta _ { 1 } \pmb { u } _ { 1 } + . . . + \beta _ { r } \pmb { u } _ { r } )$ appartient à Ker $f . \mathrm { O r } .$ , les vecteurs $\boldsymbol w _ { 1 } , \ldots , \boldsymbol w _ { q }$ sont générateurs du noyau de f (puisqu 'ils en constituent une base) . Il existe donc un q-uplet $( \alpha _ { 1 } , \ldots , \alpha _ { q } ) \in \mathbb { K } ^ { q }$ tel que 

$$
\boldsymbol {x} - \left(\beta_ {1} \boldsymbol {u} _ {1} + \dots + \beta_ {r} \boldsymbol {u} _ {r}\right) = \alpha_ {1} \boldsymbol {w} _ {1} + \dots + \alpha_ {q} \boldsymbol {w} _ {q}.
$$

On a ainsi montré l'existence d 'un $( q ^ { \cdot } + r ) – \mathrm { u p l e t } \ ( \alpha _ { 1 } , \dots , \alpha _ { q } , \beta _ { 1 } , \dots , \beta _ { r } ) \in \mathbb { K } ^ { q + r }$ tel que 

$$
\pmb {x} = \alpha_ {1} \pmb {w} _ {1} + \dots + \alpha_ {q} \pmb {w} _ {q} + \beta_ {1} \pmb {u} _ {1} + \dots + \beta_ {r} \pmb {u} _ {r}.
$$

Tout vecteur de E peut ainsi s'écrire comme une combinaison linéaire des vecteurs ${ \pmb w } _ { 1 } , \ldots , { \pmb w } _ { q } , { \pmb u } _ { 1 } , \ldots , { \pmb u } _ { r }$ . Ces derniers engendrent donc E. 

$\trianglerighteq { 2 } \mathbf { L a }$ famille B étant libre dans E et génératrice de E, c'est une base de E. On <sub>a</sub> donc dim $\mathbb { K } ( E ) = \operatorname { c a r d } ( \mathcal { B } ) = q + r$ , autrement dim $\begin{array} { r } { { \bf \Pi } _ { \mathrm { \tiny \ K } } ( E ) = \mathrm { d i m } _ { \mathbb { K } } ( \mathrm { K e r } f ) + } \end{array}$ dimoc (lm f) car $q = \dim _ { \mathbb { K } } ( \operatorname { K e r } f )$ et $r = \dim _ { \mathbb { K } } ( \operatorname { I m } f )$ □ 

Exemple Soient E un OC-espace vectoriel de dimension $n \geqslant 1$ et $f : E \longrightarrow \mathbb { K }$ une forme linéaire. Il est facile de vérifier que si f n'est pas identiquement nulle alors son noyau est un hyperplan vectoriel de E. En efet , rappelons que les!K. seuls sous-espaces du OC-espace vectoriel OC sont {O} et L'image de f étant non réduite à 0 puisque f n'est pas identiquement nulle, elle est nécessairement égale à OC. On a donc : 

$$
\operatorname{rg} f = \dim_ {\mathbb {K}} (\mathbb {K}) = 1.
$$

En appliquant le théorème du rang à l a forme linéaire f , on obtient : 

$$
\underbrace {\dim_ {\mathbb {K}} (E)} _ {= n} = \underbrace {\operatorname{rg} f} _ {= 1} + \dim_ {\mathbb {K}} (\operatorname{Ker} f), \quad \text { c'est - à - dire: } \quad \dim_ {\mathbb {K}} (\operatorname{Ker} f) = n - 1.
$$

Nous avons ainsi vérifié que le noyau de f était de dimension n - 1 . C 'est donc un <sub>hyperplan</sub> <sub>vectoriel</sub> <sub>de</sub> <sub>E.</sub> 

EXERCICE 5 Soient E un OC-espace vectoriel de dimension 3 muni d'une base $\pmb { \mathcal { B } } = ( \pmb { u } , \pmb { v } , \pmb { w } )$ et p un endomorphisme de E défini par 

$$
p (\pmb {u}) = \pmb {u} + \pmb {v} + \pmb {w}, \quad p (\pmb {v}) = - \frac {1}{2} (\pmb {u} + \pmb {v} + \pmb {w}), \quad p (\pmb {w}) = \frac {1}{2} (\pmb {u} + \pmb {v} + \pmb {w}).
$$

Montrer que p est un projecteur de E, puis caractériser lmp et Ker p. 

## 9.4.3 Conséquences du théorème du rang

La relation donnée par le théorème 9 . 1 est indépendante de la dimension de l'espace d'arrivée F, ce dernier pouvant être de dimension finie ou infinie. Considérons en particulier le cas où l 'espace F est lui aussi de dimension finie. 

```matlab
PROPOSITION 9.13 Soient E, F deux K-espaces de dimensions finies (non nécessairement identiques) et f une application linéaire de E dans F. On a alors les équivalences suivantes:

✗ f est surjective si et seulement si, rg f = dim_K(F);

✗ f est injective si et seulement si, rg f = dim_K(E);

✗ f est bijective si et seulement si, rg f = dim_K(E) = dim_K(F). 
```

COROLLAIRE 9.5 Soient E, F deux K-espaces vectoriels de dimensions finies et f une application linéaire de E dans F. Si $\dim_{\mathbb{K}}(E) = \dim_{\mathbb{K}}(F)$ alors il y a équivalence entre les propriétés d'injectivité, de surjectivité et de bijectivité de f :
f est bijective $\Longleftrightarrow$ f est injective $\Longleftrightarrow$ f est surjective. 

Démonstration Montrons les trois propriétés. 

- La propriété de surjectivité de f est équivalente à la propriété « lm f » qui est elle-même équivalente à la propriété $\ast \ \mathrm { r g } \ f = \dim _ { \mathbb { K } } ( F ) \ \ast .$ 

- La propriété d 'injectivité de f est équivalente à la propriété « Ker $f = \left\{ \mathbf { 0 } _ { E } \right\} \gg$ qui est elle-même équivalente, d'après le théorème du rang, à la propriété= $\ast \dim _ { \mathbb { K } } ( E ) = { \mathrm { r g ~ } } f \ \ast$ 

- La troisième propriété est immédiate d'après ce qui précède. 

□ 

On vérifie facilement les trois points suivants. 

- Supposons f surjective (c'est-à-dire $\arg f = \dim _ { \mathbb { K } } ( F ) )$ . On a alors grâce au théorème du rang, 

$$
\dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (F) + \dim_ {\mathbb {K}} (\operatorname{Ker} f) \geqslant \dim_ {\mathbb {K}} (F)
$$

puisque dimoc (Ker f) O. On a ainsi l 'implication suivante : 

$$
f \text {   est   surjective   } \implies \dim_ {\mathbb {K}} (E) \geqslant \dim_ {\mathbb {K}} (F).\tag{12}
$$

- Supposons f injective (c'est-à-dire Ker $f = \left\{ \mathbf { 0 } _ { E } \right\}$ ou encore dimoc (Ker J) = 0). Grâce au théorème du rang, 

$$
\dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (\operatorname{Im} f) \leqslant \dim_ {\mathbb {K}} (F)
$$

puisque lm f est un sous-espace de F . On a ainsi l 'implication suivante : 

$$
f \text {   est   injective   } \implies \dim_ {\mathbb {K}} (E) \leqslant \dim_ {\mathbb {K}} (F).\tag{13}
$$

- En combinant les deux résultats précédents, on obtient 

$$
f \text {   est   bijective   } \implies \dim_ {\mathbb {K}} (E) = \dim_ {\mathbb {K}} (F).\tag{14}
$$

En général , les réciproques des implications (1 2) , (1 3) et ( 14) sont fausses.= Par exemple, on ne peut pas déduire de l'égalité dimoc (E) dimoc (F) qu'une application f de E dans F est bijective (voir page 386 pour un contre-exemple) 

On déduit de la proposition 9 . 13 le résultat suivant . 

Démonstration D 'après la proposition 9 . 13 , lorsque les deux espaces E et sont de même dimension, les propriétés de bij ectivité, d 'inj ectivité et de surje<sup>c-</sup> tivité de f sont toutes les trois équivalentes à la propriété $\ast \mathrm { \bf ~ r g } f = \mathrm { d i m } _ { \mathrm { \bf K } } ( E ) \ast $ Elles sont donc toutes les trois équivalentes entre elles . □ résultat suivant stipule, entre autres , que l'on ne change pas le rang d'une <sub>a</sub>pplication linéaire lorsque l'on compose celle-ci à droite par une application <sub>li</sub>néaire surjective ou à gauche par une application linéaire injective 

PROPOSITION 9.14 Soient E, F, G trois K-espaces vectoriels de dimensions finies, f une application linéaire de E vers F et g une application linéaire de F vers G. Alors, $\operatorname{rg}(g \circ f) \leqslant \min\{\operatorname{rg} f, \operatorname{rg} g\}$ .
En particulier,
- Si f est surjective alors $\operatorname{rg}(g \circ f) = \operatorname{rg} g$ .
- Si g est injective alors $\operatorname{rg}(g \circ f) = \operatorname{rg} f$ . 

Démonstration Rappelons que, par définition, $\mathrm { r g } ( g \circ f ) = \dim _ { \mathbb { K } } { \bigl ( } \mathrm { I m } ( g \circ f ) { \bigr ) }$ et Im $( g \circ f ) = g ( f ( E ) )$ . Commençons par montrer que $\mathbf { r g } ( g \circ f ) \leqslant \operatorname* { m i n } \{ \mathbf { r g } f , \mathbf { r g } g \}$ On sait que Ker $f \subset \mathop { \mathrm { K e r } } ( g \circ f )$ (voir en page 383) . Passant aux dimensions 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) \leqslant \dim_ {\mathbb {K}} (\operatorname{Ker} (g \circ f)).\tag{15}
$$

Appliquant le théorème du rang à f et $g \circ f$ , on obtient : 

$$
\begin{array}{l} \dim_ {\mathbb {K}} (E) = \operatorname{rg} f + \dim_ {\mathbb {K}} (\operatorname{Ker} f), \\ \dim_ {\mathbb {K}} (E) = \operatorname{rg} (g \circ f) + \dim_ {\mathbb {K}} (\operatorname{Ker} (g \circ f)). \end{array}
$$

L'inégalité ( 1 5) devient alors : 

$$
\dim_ {\mathbb {K}} (E) - \operatorname{rg} f \leqslant \dim_ {\mathbb {K}} (E) - \operatorname{rg} (g \circ f),
$$

c'est-à-dire $: \mathbf { r g } ( g \circ f ) \leqslant \mathbf { r g } f . \mathrm { O r } , \mathbf { r g } ( g \circ f ) \leqslant \mathbf { r g } g . \mathrm { C } ^ { \prime }$ 'est immédiat en remarquant que Im $( g \circ f ) = g ( f ( E ) ) \subset g ( F ) = \operatorname { I m } g$ (voir en page 41 ou en page 383) et en passant aux dimensions. Finalement, on a obtenu que $\operatorname { r g } ( g \circ f )$ était inférieur ou égal à la fois à rg f et à rg g, ce qui montre que $\mathbf { r g } ( g \circ f ) \leqslant \operatorname* { m i n } \{ \mathbf { r g } f , \mathbf { r g } g \}$ Intéressons-nous à présent aux deux cas particuliers suivants. 

Supposons f surjective (et g quelconque) et montrons alors que $\operatorname { r g } ( g \circ f ) = \operatorname { r g } g .$ L'application f étant surjective, $f ( E ) = F _ { \ast }$ . Ainsi, 

$$
\operatorname{rg} (g \circ f) = \dim_ {\mathbb {K}} \bigl (g (f (E)) \bigr) = \dim_ {\mathbb {K}} \bigl (g (F) \bigr) = \dim_ {\mathbb {K}} \bigl (\operatorname{Im} g \bigr) = \operatorname{rg} g.
$$

Supposons g injective (et f quelconque) et déduisons-en que $\operatorname { r g } ( g \circ f ) = \operatorname { r g } f$ L'injectivité d e g conduit à l 'égalité ensembliste : 

$$
\operatorname{Ker} (g \circ f) = \operatorname{Ker} f.
$$

Vérifions-le. Soit x un vecteur appartenant au noyau de $g \circ f .$ On a donc $\pmb { x } \in E$ et $g ( f ( x ) ) = 0 _ { G } . \mathrm { O r } , 0 _ { G } = g ( \mathbf { 0 } _ { F } )$ . Ainsi , $g ( f ( { \pmb x } ) ) = g ( { \bf 0 } _ { F } )$ et on en déduit que $f ( { \pmb x } ) = { \hat { \mathbf 0 } } _ { F }$ car g est injective. Le vecteur x appartient donc au noyau de $f ,$ ce qui montre l 'inclusion ${ \mathrm { K e r } } ( g \circ f ) \subset$ Ker $f .$ . L'inclusion Ker $f \subset \mathop { \mathrm { K e r } } ( g \circ f )$ 

est toujours vraie (voir en page 383) . De la double inclusion on déduit queo = $\operatorname { K e r } ( g \circ f ) = \operatorname { K e r } f$ . En passant aux dimensions , Ker $( g \circ f ) = \operatorname { K e r } f$ devient : 

$$
\dim_ {\mathbb {K}} \bigl (\operatorname{Ker} (g \circ f) \bigr) = \dim_ {\mathbb {K}} \bigl (\operatorname{Ker} f \bigr).
$$

Utilisant alors le théorème du rang pour f et $g \circ f$ séparément (comme nous l'avons fait plus haut) , on obtient : 

$$
\dim_ {\mathbb {K}} (E) - \operatorname{rg} f = \dim_ {\mathbb {K}} (E) - \operatorname{rg} (g \circ f),
$$

c'est-à-dire : rg (g f) rg f . 

Remarque On déduit de la proposition 9. 14 que si $f \in \mathcal { L } _ { \mathbb { K } } ( E , F ) , g \in \mathcal { L } _ { \mathbb { K } } ( F , G )$ et $h \in { \mathcal { L } } _ { \mathbb { K } } ( G , H )$ avec $E , F , G$ et H quatre OC-espaces vectoriels de dimensions finies, f surjective et h injective alors 

$$
\operatorname{rg} (h \circ g \circ f) = \operatorname{rg} g.
$$

## 9.5 Exercices de synthèse

EXERCICE 6 Soient E un OC-espace de dimension 3 et f un endomorphisme de E vérifiant 

$$
f ^ {2} \neq 0 e t f ^ {3} = 0
$$

où on a noté $f ^ { 2 } = f \circ$ f et $f ^ { 3 } = f \circ f \circ f .$ 

1 - Montrer les deux séries d 'inclusion 

$$
\left\{\mathbf {0} _ {E} \right\} = \operatorname{Im} f ^ {3} \subset \operatorname{Im} f ^ {2} \subset \operatorname{Im} f \subset E,
$$

$$
\left\{\mathbf {0} _ {E} \right\} \subset \operatorname{Ker} f \subset \operatorname{Ker} f ^ {2} \subset \operatorname{Ker} f ^ {3} = E.
$$

- Montrer que lm $f ^ { 2 } \subset \mathop { \mathrm { K e r } } f$ et en déduire que $\arg f ^ { 2 } \leqslant \mathrm { d i m } _ { \mathbb { K } } ( \mathrm { K e r } f ^ { 2 } )$ 

- Justifier que $2 \leqslant \dim _ { \mathbb { K } } ( \operatorname { K e r } f ^ { 2 } ) \leqslant 3$ . Le cas $\dim _ { \mathbb { K } } ( \operatorname { K e r } f ^ { 2 } ) = 3$ est-il possible ? En déduire dimoc (Ker f<sup>2</sup> ) puis rg f 2. 

- Justifier que $1 \leqslant \arg f \leqslant 3$ . Montrer que lm $f ^ { 2 } \neq$ lm f . En déduire que $\operatorname { r g } f \neq 1$ . Le cas rg $f = 3$ est-il possible ? En déduire rg f et $\dim _ { \mathbb { K } } ( \operatorname { K e r } f )$ 

EXERCICE 7 (Suites de Fibonacci généralisées) Soit $( p , q ) \in \mathbb { C } \times \mathbb { C }$ . On désigne par $F _ { p , q }$ l 'ensemble des suites complexes $( u _ { n } ) _ { n \in \mathbb { N } }$ vérifiant 

$$
\forall n \in \mathbb {N} u _ {n + 2} + p u _ {n + 1} + q u _ {n} = 0.
$$

$\textit { 1 - O n }$ suppose dans un premier temps $p ^ { 2 } - 4 q \neq 0$ . Soient $r _ { 1 }$ et $r _ { 2 }$ les deux racines de l 'équation caractéristique $r ^ { 2 } + p r + q = 0$ 

$^ { a ) }$ Montrer que les deux suites géométriques $( r _ { 1 } ^ { n } ) _ { n \in \mathbb { N } }$ et $( r _ { 2 } ^ { n } ) _ { n \in \mathbb { N } }$ appartiennent à $F _ { p , q }$ et qu 'elles en forment une base 

b} En déduire les coordonnées d 'une suite $( u _ { n } ) _ { n \in \mathbb { N } }$ $F _ { p , q }$ dans cette base. 

c) En déduire l 'expression en fonction de n de la suite $( \widetilde { u } _ { n } ) _ { n \in \mathbb { N } }$ vérifiant $\widetilde { u } _ { 0 } = 0 , \widetilde { u } _ { 1 } = 1$ et $\widetilde { u } _ { n + 2 } = \widetilde { u } _ { n + 1 } + \widetilde { u } _ { n }$ pour tout $n \in \mathbb { N }$ 

$2 \cdot O n$ suppose à présent $p ^ { 2 } - 4 q = 0$ et $q \ne 0$ . Soit s la racine double de l 'équation caractéristique $r ^ { 2 } + p r + q = 0$ 

a} Montrer que les deux suites $( s ^ { n } ) _ { n \in \mathbb { N } }$ et $( n s ^ { n } ) _ { n \in \mathbb { N } }$ appartiennent à $F _ { p , q }$ 

b} Soient $( u _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q } \ e t \ ( v _ { n } ) _ { n \in \mathbb { N } }$ vérifiant $u _ { n } = s ^ { n } v _ { n }$ pour tout $n \in \mathbb { N }$ Montrer que $\upsilon _ { n + 2 } - \upsilon _ { n + 1 } = \upsilon _ { n + 1 } - \upsilon _ { n }$ pour tout $n \in \mathbb { N }$ . En déduire que 

$$
\forall n \in \mathbb {N} u _ {n} = \left(\frac {u _ {1}}{s} - u _ {0}\right) n s ^ {n} + u _ {0} s ^ {n}.
$$

c} Les deux suites $( s ^ { n } ) _ { n \in \mathbb { N } }$ et $( n s ^ { n } ) _ { n \in \mathbb { N } }$ forment- elles une base de $F _ { p , q }$ ? Si oui, quelles sont les coordonnées de $( u _ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q }$ dans cette base $\ell$ 

EXERCICE 8 Soient E un OC- espace vectoriel de dimension quelconque et f un endomorphisme de E vérifiant 

$$
(\mathrm{E}) \quad f ^ {2} = - f
$$

où on a noté $f ^ { 2 } = f \circ f$ . On rappelle que id $\boldsymbol { \varepsilon } : \boldsymbol { E } \longrightarrow \boldsymbol { E }$ désigne l 'application identité de E . 

1 - Montrer que $f ( { \pmb x } ) + { \pmb x } \in \mathrm { K }$ er f pour tout $\pmb { x } \in E$ 

2 - L 'application $- \mathrm { i d } _ { E }$ est- elle solution de (E) ? Si oui, est- elle bijective ? 

- En supposant que $f \neq - \mathrm { i d } _ { E }$ , montrer $q u ' i l$ existe $\pmb { x } _ { 0 } \in E$ tel que $f ( { \pmb x } _ { 0 } ) +$ ${ \pmb x } _ { 0 } \neq { \bf 0 } _ { E }$ . En déduire que f n 'est pas bijective. 

4 - Déduire de la question 1 que $E = \mathrm { K }$ er f + lm f . Montrer que 

$$
\operatorname{Ker} f \cap \operatorname{Im} f = \left\{\mathbf {0} _ {E} \right\}.
$$

En déduire que $E = \mathrm { K }$ er f EB lm $f$ . 

## 9.6 Solution des exercices

## Solution de l'exercice 1

1 - Cette question est immédiate. En efet, par définition de l'indice de nilpo-f tencef ${ p , }$ pour tout entier inférieur strictement à ${ p , }$ et donc en particulier pour $\ell = p - 1$ , l'application $f ^ { \ell }$ n'est pas identiquement nulle. On est donc assuré de l'existence d'au moins un vecteur $\tilde { \pmb { x } }$ appartenant à E (ce vecteur n'est pas nécessairement unique) tel que $f ^ { p - 1 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ . Le vecteur $\tilde { \pmb { x } }$ est nécessairement non nul car sinon, l'application $f ^ { p - 1 }$ étant linéaire (puisque $f \ { \mathrm { l } } ^ { \mathrm { , } } { \mathrm { e s t } } )$ , son image par $f ^ { p - 1 }$ serait nulle. 

2 - Considérons à présent la famille $\mathcal { F } = \big ( \tilde { \pmb { x } } , f ( \tilde { \pmb { x } } ) , \ldots , f ^ { p - 2 } ( \tilde { \pmb { x } } ) , f ^ { p - 1 } ( \tilde { \pmb { x } } ) \big )$ . Remarquons que tous les vecteurs de sont nécessairement non nuls. En efet,f pour tout $\bar { \ell } \in \{ 1 , 2 , \ldots , p - 1 \} , f ^ { \ell - 1 } ( \tilde { \pmb { x } } )$ est l'antécédent de $f ^ { \ell } ( \tilde { { \pmb x } } )$ par f (on rappelle que, par convention, $f ^ { 0 } = \operatorname { i d } _ { E }$ ; on a donc $f ^ { 0 } ( { \tilde { \pmb x } } ) \ = \ { \tilde { \pmb x } } )$ . Ainsi, de $f ^ { p - 1 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ on déduit successivement que $f ^ { p - 2 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ , puis $f ^ { p - 3 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ et ainsi de suite j usqu'à $f ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ et enfin $\tilde { \pmb { x } } \neq \mathbf { 0 } _ { E } ,$ , ce dernier résultat ayant déjà été établi à la première question. Bien sür, le fait que tous les vecteurs de $\mathcal { F }$ soient non nuls est une condition nécessaire mais nullement sufisante pour que $\mathcal { F }$ soit une famille libre dans E. Ainsi, pour montrer que $\mathcal { F }$ est libre il convient d'écrire la relation de liaison : 

$$
\alpha_ {0} \tilde {\boldsymbol {x}} + \alpha_ {1} f (\tilde {\boldsymbol {x}}) + \dots + \alpha_ {p - 2} f ^ {p - 2} (\tilde {\boldsymbol {x}}) + \alpha_ {p - 1} f ^ {p - 1} (\tilde {\boldsymbol {x}}) = \mathbf {0} _ {E}\tag{16}
$$

où $\alpha _ { 0 } , \alpha _ { 1 } , \ldots , \alpha _ { p - 2 } , \alpha _ { p - 1 }$ appartiennent à et d'en déduire que $\alpha _ { 0 } = \alpha _ { 1 } =$ $\dots = \alpha _ { p - 2 } = \alpha _ { p - 1 } = 0$ . Appliquons dans un premier temps $f ^ { p - 1 }$ à l 'égalité ( 1 6) . On obtient : 

$$
\alpha_ {0} f ^ {p - 1} (\tilde {\boldsymbol {x}}) + \alpha_ {1} f ^ {p} (\tilde {\boldsymbol {x}}) + \ldots + \alpha_ {p - 2} f ^ {2 p - 3} (\tilde {\boldsymbol {x}}) + \alpha_ {p - 1} f ^ {2 p - 2} (\tilde {\boldsymbol {x}}) = \mathbf {0} _ {E}.\tag{17}
$$

$\operatorname { O r } , f$ étant nilpotente d'indice $p , f ^ { \ell } ( \tilde { \pmb { x } } ) = \mathbf { 0 } _ { E }$ pour tout entier $\ell \geqslant p .$ . On a donc $f ^ { p } ( { \tilde { x } } ) = \ldots = f ^ { 2 p - 3 } ( { \tilde { x } } ) = f ^ { 2 p - 2 } ( { \tilde { x } } ) = \mathbf { 0 } _ { E }$ , et ( 1 7) se simplifie sous la forme : $\alpha _ { 0 } f ^ { p - 1 } ( \tilde { \pmb { x } } ) = \mathbf { 0 } _ { E }$ . On en déduit que $\alpha _ { 0 } = 0$ car $\tilde { \pmb { x } }$ a précisément été choisi de telle sorte que $f ^ { p - 1 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ . Utilisant alors que $\alpha _ { 0 } = 0$ , la relation de liaison ( 16) s'écrit maintenant : 

$$
\alpha_ {1} f (\tilde {\boldsymbol {x}}) + \ldots + \alpha_ {p - 2} f ^ {p - 2} (\tilde {\boldsymbol {x}}) + \alpha_ {p - 1} f ^ {p - 1} (\tilde {\boldsymbol {x}}) = \mathbf {0} _ {E}.
$$

La méthode consiste alors à réitérer le processus en composant par $f ^ { p - 2 }$ pour obtenir $\alpha _ { 1 } = 0 ,$ , puis en composant par $f ^ { p - 3 }$ pour obtenir $\alpha _ { 2 } = 0 , \ldots ,$ et enfin en composant par f pour obtenir $\alpha _ { p - 2 } = 0$ . On obtient alors, à l 'issue de la dernière étape, que $\alpha _ { 0 } = \alpha _ { 1 } = \ldots = \alpha _ { p - 2 } = 0 \nonumber$ . La relation de liaison ( 16) s'écrit alors $\alpha _ { p - 1 } f ^ { p - 1 } ( \tilde { \pmb { x } } ) = \mathbf { 0 } _ { E }$ et impose que $\alpha _ { p - 1 } = 0$ puisque $f ^ { p - 1 } ( \tilde { \pmb { x } } ) \neq \mathbf { 0 } _ { E }$ 

3 - D 'aprés l a proposition 8 . 1 1 (voir en page 342) , l a famille $\mathcal { F }$ étant libre, son cardinal (l'entier p) ne peut excéder la dimension de l'espace E, c'est-à-dire n.:; On a donc nécessairement $p \leqslant n$ 

## Solution de l'exercice 2

1 - Soit p un projecteur de E. Une condition nécessaire et sufisante pour que les deux sous-espaces lm p et Ker p soient supplémentaires dans $E$ est que l'on ait, à la fois , $E = \operatorname { I m } p + \operatorname { K e r } p$ et Ker p n lm $\boldsymbol { p } = \{ \mathbf { 0 } _ { E } \}$ 

- Commençons par vérifier que E = lm p + Ker p. Soit $\pmb { x } \in E$ . On a : 

$$
\boldsymbol {x} = p (\boldsymbol {x}) + (\boldsymbol {x} - p (\boldsymbol {x})).
$$

De manière évidente, $p ( { \pmb x } )$ appartient à lm p. De plus, $\pmb { x } - p ( \pmb { x } )$ appartient à Ker p puisque 

$$
p (\boldsymbol {x} - p (\boldsymbol {x})) = p (\boldsymbol {x}) - (p \circ p) (\boldsymbol {x}) = p (\boldsymbol {x}) - p (\boldsymbol {x}) = \mathbf {0} _ {E}
$$

où on a utilisé que $p \circ p = p$ puisque p est un projecteur de $E .$ . On a ains vérifié que tout vecteur de E pouvait s'écrire comme la somme d 'un vecteur de Im $p$ et d'un vecteur de Ker $p ,$ , montrant ainsi que $E = \operatorname { I m } p + \operatorname { K e r } p .$ 

- Vérifions à présent que Ker p n lm $p = \{ \mathbf { 0 } _ { E } \}$ Soit $\pmb { y } \in \mathrm { K e r } p \cap$ lm p. Puisque ${ \pmb y } \in \mathrm { K e r } p , p ( { \pmb y } ) = { \pmb 0 } _ { E }$ . De même, puisque $\begin{array} { r } { \pmb { y } \in \mathrm { I m } p , } \end{array}$ , il existe $\pmb { x } \in E$ tel que $\pmb { y } = \pmb { p } ( \pmb { x } )$ . On en déduit que 

$$
p (p (\boldsymbol {x})) = \mathbf {0} _ {E},
$$

d'où ${ \pmb p } ( { \pmb x } ) = { \bf 0 } _ { E }$ puisque $p \circ p = p , { \mathrm { c } } ^ { \prime } { \mathrm { e s t - } } { \dot { \mathbf { a } } } \mathbf { - } { \mathrm { d i r e } } \ y = \mathbf { 0 } _ { E } { \mathrm { c a r } } \ y = p ( \pmb { x } )$ 

On a donc montré que $E = \operatorname { I m } p \oplus$ Ker $p .$ . 

Soit x un vecteur de E. On a $: { \pmb x } = p ( { \pmb x } ) + ( { \pmb x } - p ( { \pmb x } ) )$ avec $p ( { \pmb x } ) \in \mathrm { I m } p$ et ${ \pmb x } - p ( { \pmb x } ) \in \mathrm { K e r } p$ et cette décomposition est unique. Par définition, l'image de x par la projection vectorielle sur lm p parallèlement à Ker p est donc le vecteur $p ( { \pmb x } )$ , ce qui montre que le projecteur p coïncide avec la projection vectorielle sur lm p parallèlement à Ker p. 

2 - Soit s une involution linéaire de E. Procédons comme ci-dessus en deux étapes. 

- Commençons par vérifier que $E = { \mathrm { I n v } } s + { \mathrm { O p p } } s .$ Utilisons cette fois-ci un mode de raisonnement par analyse-synthèse. Soit $\pmb { x } \in E .$ . L'étape $\mathrm { d } ^ { \flat } \ll$ analyse » consiste à supposer qu'il existe un vecteur ${ \pmb x } ^ { \prime } \in$ Inv s et un vecteur $\pmb { x } ^ { \prime \prime } \in \operatorname { O p p } s$ tels que $\pmb { x } = \pmb { x } ^ { \prime } + \pmb { x } ^ { \prime \prime }$ . Appliquons s à cette égalité. On obtient : 

$$
s (\boldsymbol {x}) = s \left(\boldsymbol {x} ^ {\prime}\right) + s \left(\boldsymbol {x} ^ {\prime \prime}\right) = \boldsymbol {x} ^ {\prime} - \boldsymbol {x} ^ {\prime \prime}
$$

car $\pmb { s } ( \pmb { x } ^ { \prime } ) = \pmb { x } ^ { \prime }$ (puisque $\pmb { x } ^ { \prime } \in \operatorname { I n v } s )$ et $s ( \pmb { x } ^ { \prime \prime } ) = - \pmb { x } ^ { \prime \prime }$ (puisque $\pmb { x } ^ { \prime \prime } \in \operatorname { O p p } s )$ On est donc en présence d'un système de deux équations à deux inconnues (qui sont $\mathbf { { x } ^ { \prime } }$ et $\pmb { x } ^ { \prime \prime } )$ : 

$$
\left\{ \begin{array}{c} \boldsymbol {x} = \boldsymbol {x} ^ {\prime} + \boldsymbol {x} ^ {\prime \prime} \\ s (\boldsymbol {x}) = \boldsymbol {x} ^ {\prime} - \boldsymbol {x} ^ {\prime \prime} \end{array} \right..
$$

Un tel système impose pour $\pmb { x } ^ { \prime }$ et ${ \pmb x } ^ { \prime \prime }$ les expressions suivantes : 

$$
\boldsymbol {x} ^ {\prime} = \frac {1}{2} (\boldsymbol {x} + s (\boldsymbol {x})) \quad \text { et } \quad \boldsymbol {x} ^ {\prime \prime} = \frac {1}{2} (\boldsymbol {x} - s (\boldsymbol {x})).
$$

L'étape de « synthèse $\gg$ (étape indispensable pour que notre raisonnement soit complet) consiste maintenant à vérifier que les deux vecteurs $\mathbf { { x } ^ { \prime } }$ et ${ \pmb x } ^ { \prime \prime }$ que l'on vient d'obtenir conviennent . Utilisant la linéarité de $s ,$ on a : 

$$
s \Big (\frac {1}{2} (\boldsymbol {x} + s (\boldsymbol {x})) \Big) = \frac {1}{2} (s (\boldsymbol {x}) + (s \circ s) (\boldsymbol {x})) = \frac {1}{2} (s (\boldsymbol {x}) + \boldsymbol {x})
$$

car $s \circ s = \operatorname { i d } _ { E }$ puisque s est une involution linéaire de $E ,$ ce qui montre que $\pmb { s } ( \pmb { x } ^ { \prime } ) = \pmb { x } ^ { \prime }$ , autrement dit que $\mathbf { { x } ^ { \prime } }$ appartient à Inv s. De même, 

$$
s \Big (\frac {1}{2} (\pmb {x} - s (\pmb {x})) \Big) = \frac {1}{2} (s (\pmb {x}) - (s \circ s) (\pmb {x})) = \frac {1}{2} (s (\pmb {x}) - \pmb {x}) = - \frac {1}{2} (\pmb {x} - s (\pmb {x}))
$$

où on a encore utilisé que $s \circ s = \operatorname { i d } _ { E }$ , ce qui montre que $s ( \pmb { x } ^ { \prime \prime } ) = - \pmb { x } ^ { \prime \prime }$ autrement dit que ${ \pmb x } ^ { \prime \prime }$ appartient ${ \dot { \mathsf { a } } } \operatorname { O p p } s$ . Enfin, on a : 

$$
\frac {1}{2} (\pmb {x} + s (\pmb {x})) + \frac {1}{2} (\pmb {x} - s (\pmb {x})) = \pmb {x},
$$

c e qui montre que ${ \pmb x } ^ { \prime } + { \pmb x } ^ { \prime \prime } = { \pmb x }$ . E n conclusion, o n a montré que tout vecteur de $E$ pouvait s'écrire comme la somme $\mathrm { \vec { d } } ^ { \prime } \mathrm { u n }$ vecteur de Inv s et $\mathrm { \Delta } \mathrm { d } ^ { \prime } \mathrm { u n }$ vecteur de $\mathrm { O p p } s ,$ montrant ainsi que $E = \operatorname { I n v } s + \operatorname { O p p } s$ 

- Vérifions à présent que Invf $s \cap \mathrm { O p p } s = \left\{ \mathbf { 0 } _ { E } \right\}$ . Soit $\in \operatorname { I n v } s \cap \operatorname { O p p } s$ . De x E Inv s il vient $f ( { \pmb x } ) = { \pmb x }$ et de $\pmb { x } \in \operatorname { O p p } s$ il vient $f ( { \pmb x } ) = - { \pmb x }$ . On en déduit que $2 \pmb { x } = f ( \pmb { x } ) - f ( \pmb { x } ) = \mathbf { 0 } _ { E } , \mathrm { c } ^ { \prime } \mathrm { e s t } { \ - \hat { \mathbf { a } } } { \mathrm { - } } \mathrm { d i r e } \ \pmb { x } = \mathbf { 0 } _ { E }$ 

On a donc montré que $E = { \mathrm { I n v } } s \oplus \operatorname { O p p } s$ 

Soit x un vecteur de E. On $\begin{array} { r } { \mathbf { a } : \pmb { x } = \frac { 1 } { 2 } ( \pmb { x } + s ( \pmb { x } ) ) + \frac { 1 } { 2 } ( \pmb { x } - s ( \pmb { x } ) ) } \end{array}$ avec ${ \frac { 1 } { 2 } } ( { \pmb x } +  \pmb $ $s ( { \pmb x } ) ) ~ \in$ lnv s et $\frac { 1 } { 2 } ( { \pmb x } - s ( { \pmb x } ) ) \in \mathrm { O p p } s .$ . Cette décomposition est unique. Par définition, l 'image du vecteur x par la symétrie vectorielle par rapport à lnv s parallèlement à Opp s est donc le vecteur $\begin{array} { r } { \frac { 1 } { 2 } ( { \pmb x } + { \pmb s } ( { \pmb x } ) ) - \frac { 1 } { 2 } ( { \pmb x } - { \pmb s } ( { \bf \bar { x } } ) ) . \ \mathrm { O r } _ { 1 } } \end{array}$ 

$$
{\frac {1}{2}} (\pmb {x} + s (\pmb {x})) - {\frac {1}{2}} (\pmb {x} - s (\pmb {x})) = s (\pmb {x}).
$$

Ainsi, l'involution linéaire s est précisément la symétrie vectorielle par rapport à lnv s parallèlement à Opp s. 

## Solution de l'exercice 3

Rappelons que $\mathbb { R } _ { 2 } [ X ]$ , qui est de dimension finie $: \dim _ { \mathbb { R } } ( \mathbb { R } _ { 2 } [ X ] ) = 3 ,$ est un sous-espace vectoriel du �-espace �[X] (de dimension infinie) . 

$1 \mathrm { ~ - ~ } \mathrm { L e }$ fait que $\mathcal { C } = \big ( 1 , X - 1 , ( X + 1 ) ^ { 2 } \big )$ soit une base de $\mathbb { R } _ { 2 } [ X ]$ se déduit du fait que la famille $( 1 , X , X ^ { 2 } )$ est libre dans $\mathbb { R } _ { 2 } [ X ]$ (c'est d ' ailleurs sa base canonique) . En efet, de la relation de liaison $: \alpha + \beta ( X - 1 ) + \gamma ( X + 1 ) ^ { 2 } = 0 _ { \mathbb { R } } [ X ]$ où $\alpha , \beta , \gamma$ appartiennent à � qui s'écrit aussi : 

$$
(\alpha - \beta + \gamma) + (\beta + 2 \gamma) X + \gamma X ^ {2} = 0 _ {\mathbb {R} [ X ]},
$$

on déduit (puisque les trois polynômes 1 , X et $X ^ { 2 }$ forment une famille libre) le système suivant : 

$$
\left\{ \begin{array}{c c c c c c c} \alpha & - & \beta & + & \gamma & = & 0 \\ & & \beta & + & 2 \gamma & = & 0 \\ & & & & \gamma & = & 0 \end{array} \right.
$$

qui admet pour solution $\alpha = \beta = \gamma = 0 .$ . La famille ${ \mathcal { C } } ,$ , qui est de cardinal égalune à 3, est libre dans l'espace $\mathbb { R } _ { 2 } [ X ]$ qui est de dimension 3 . Elle définit donc base de $\mathbb { R } _ { 2 } [ X ]$ 

2 - La linéarité de $f$ ne présente aucune dificulté. En efet , pour tous $P , Q \in$ $\mathbb { R } _ { 2 } [ X ]$ et pour tous $\alpha , \gamma \in \mathbb { K }$ 

$$
\begin{array}{r l} & f (\alpha P + \beta Q) = 2 (X + 1) (\alpha P + \beta Q) - (X ^ {2} - 2 X + 1) (\alpha P + \beta Q) ^ {\prime} \\ & = \alpha \big [ 2 (X + 1) P - (X ^ {2} - 2 X + 1) P ^ {\prime} \big ] + \beta \big [ 2 (X + 1) Q - (X ^ {2} - 2 X + 1) Q ^ {\prime} \big ] \\ & = \alpha f (P) + \beta f (Q). \end{array}
$$

Il faut maintenant p $\mathbf { s } ^ { \prime }$ assurer quea, $f ( P ) \in \mathbb { R } _ { 2 } [ X ]$ pour tout $P \in \mathbb { R } _ { 2 } [ X ]$ . Soit $P = a X ^ { 2 } + b X + c$ avec $a , b , c$ trois réels, un polynôme de� $\mathbb { R } _ { 2 } [ X ]$ . De manière évidente, $f ( P ) \in \mathbb { R } [ X ]$ . Il reste à vérifier que deg $\left( f ( P ) \right) \leqslant 2 .$ On a : 

$$
f (P) = 2 (X + 1) (a X ^ {2} + b X + c) - (X ^ {2} - 2 X + 1) (2 a X + b).
$$

En développant, les monômes de degré 3 se simplifient. On obtient : 

$$
f (P) = (6 a + b) X ^ {2} + (- 2 a + 4 b + 2 c) X - b + 2 c.\tag{18}
$$

On a bien $\deg ( f ( P ) ) \leqslant 2$ Déterminons à présent l'image de $f .$ Puisque la fa.mille $\mathcal { C } = \left( \bar { 1 } , X - 1 , ( X + 1 ) ^ { 2 } \right)$ est une base de $\mathbb { R } _ { 2 } [ X ]$ , lm $f = \mathop { \mathrm { V e c t } } \left( f ( \mathcal { C } ) \right)$ Ainsi , 

$$
\begin{array}{r c l} \operatorname{Im} f & = & \operatorname{Vect} \left(f (1), f (X - 1), (f (X + 1) ^ {2})\right) \\ & = & \operatorname{Vect} \left(2 (X + 1), (X - 1) (X + 3), 8 X (X + 1)\right). \end{array}
$$

Pour montrer que la famille $f ( \mathcal C )$ est libre, il faut vérifier que la relation 

$$
\alpha 2 (X + 1) + \beta (X - 1) (X + 3) + \gamma 8 X (X + 1) = 0 _ {\mathbb {R} [ X ]}
$$

où $\alpha , \beta , \gamma$ appartiennent à IR, implique que $\alpha = \beta = \gamma = 0$ . Cela se vérifie sans aucune dificulté et se déduit encore du fait que $( 1 , X , X ^ { 2 } )$ est une famille libre dans $\mathbb { R } _ { 2 } [ X ]$ . Ainsi, $\dim _ { \mathbb { R } } ( \operatorname { I m } f ) = 3$ et la famille $f ( \mathcal { C } )$ constitue une base de lm ${ f . } ^ { ( 1 1 ) }$ Déterminons le noyau de f. Soit $P \in \operatorname { K e r } f .$ . D ' après (1 8) , 

$$
f (P) = 0 _ {\mathbb {R} [ X ]} \iff (6 a + b) X ^ {2} + (- 2 a + 4 b + 2 c) X - b + 2 c = 0 _ {\mathbb {R} [ X ]},
$$

c'est-à-dire : 

$$
\left\{ \begin{array}{r c c c c c c} 6 a & + & b & & & = & 0 \\ - 2 a & + & 4 b & + & 2 c & = & 0 \\ & & - b & + & 2 c & = & 0 \end{array} \right.
$$

dont on déduit $a = b = c = 0 .$ . On a donc Ker $f = \{ 0 _ { \mathbb { R } [ X ] } \}$ 

## Solution de l'exercice 4

1 - L'endomorphisme $f _ { m }$ est bijectif si et seulement si, ${ f _ { m } ( B ) }$ est une base de E. Cherchons pour quelle (s) valeur(s) de m la famille $f _ { m } ( \mathcal { B } ) = \bigl ( f _ { m } ( \boldsymbol { u } ) , f _ { m } ( \boldsymbol { v } ) \bigr )$ est libre (ce sera alors nécessairement une base de $E { \mathrm { ~ p u i s q u e ~ c a r d } } ( f _ { m } ( { \boldsymbol { B } } ) ) = $ dimJR (E) ) . Partons de la relation de liaison $\alpha f _ { m } ( \pmb { u } ) + \beta f _ { m } ( \pmb { v } ) = \mathbf { 0 } _ { E }$ où a et $\beta$ désignent deux réels , qui s'écrit encore : 

$$
\alpha \big [ m \pmb {u} + (m + 1) \pmb {v} \big ] + \beta \big [ (m - 1) \pmb {u} + (m - 2) \pmb {v} \big ] = \mathbf {0} _ {E}.
$$

Réarrangeons cette expression comme suit : 

$$
\left[ m \alpha + (m - 1) \beta \right] \pmb {u} + \left[ (m + 1) \alpha + (m - 2) \beta \right] \pmb {v} = \mathbf {0} _ {E}.
$$

Les vecteurs u et v étant libres entre eux (puisqu'ils forment une base de $E )$ cette égalité vectorielle est alors équivalente au système suivant : 

$$
\left\{ \begin{array}{r c l c r} m \alpha & + & (m - 1) \beta & = & 0 \\ (m + 1) \alpha & + & (m - 2) \beta & = & 0 \end{array} \right..
$$

En multipliant la première équation par $m + 1$ , la deuxième équation par -m et en additionnant le tout , on obtient la relation : 

$$
(- 1 + 2 m) \beta = 0.
$$

Si m $\neq \frac { 1 } { 2 }$ alors on peut en déduire que $\beta = 0$ , puis, en injectant cette valeur dans les deux équations du système, que $\alpha = 0$ . L'endomorphisme! $f _ { m }$ est donc bijectif pour tout réel m $\neq \frac { 1 } { 2 }$ . Que pouvons-nous dire pour $f _ { \frac { 1 } { 2 } } \ ?$ On a : 

$$
f _ {\frac {1}{2}} (\boldsymbol {u}) = \frac {1}{2} \boldsymbol {u} + \frac {3}{2} \boldsymbol {v} \quad \text { et } \quad f _ {\frac {1}{2}} (\boldsymbol {v}) = - \frac {1}{2} \boldsymbol {u} - \frac {3}{2} \boldsymbol {v}.
$$

On remarque que $f _ { \frac { 1 } { 2 } } ( \pmb { v } ) = - f _ { \frac { 1 } { 2 } } ( \pmb { u } )$ . Les deux vecteurs $f _ { \frac { 1 } { 2 } } ( { \pmb u } )$ et $f _ { \frac { 1 } { 2 } } ( \pmb { v } )$ sont donc liés . La famille $f _ { \frac { 1 } { 2 } } ( { \bar { \boldsymbol { B } } } )$ n'étant pas libre, l'endomorphisme $f _ { \frac { 1 } { 2 } }$ n 'est pas bijectif. 

$2 \mathrm { ~ - ~ } \mathrm { D } ^ { \prime } \mathrm { a p r e s }$ ce qui précède, si m $\neq \frac { 1 } { 2 }$ alors $f _ { m }$ est bijectif. Il est donc à la fois surjectif (son image est alors égale à l'ensemble d'arrivée, ici E puisque $f _ { m }$ est un endomorphisme de E) et injectif (son noyau est réduit au vecteur nul de E) . En résumé, si $m \neq { \frac { 1 } { 2 } }$ alors 

$$
\operatorname{Im} f _ {m} = E \quad \text { et } \quad \operatorname{Ker} f _ {m} = \{\mathbf {0} _ {E} \}.
$$

Supposons à présentu $\begin{array} { r } { m = \frac { 1 } { 2 } } \end{array}$ - Commençons par déterminer l 'image d e $f _ { \frac { 1 } { 2 } }$ . Les deux vecteurs et v engendrent E. D 'où 

$$
\operatorname{Im} f _ {\frac {1}{2}} = \operatorname{Vect} \left(f _ {\frac {1}{2}} (\boldsymbol {u}), f _ {\frac {1}{2}} (\boldsymbol {v})\right) = \operatorname{Vect} \left(f _ {\frac {1}{2}} (\boldsymbol {u})\right)
$$

car $f _ { \frac { 1 } { 7 } } ( { \pmb u } )$ et $f _ { \frac { 1 } { 2 } } ( \pmb { v } )$ sont liés . Le vecteur $f _ { \frac { 1 } { 2 } } ( u ) = \textstyle \frac { 1 } { 2 } ( u + 3 v )$ engendre doncque lm $f _ { \frac { 1 } { 2 } } { \mathrm { . } }$ . Il est non nul. Il constitue une base de lm $f _ { \frac { 1 } { 2 } }$ . On peut donc écrire lm $f _ { \frac { 1 } { 2 } } ^ { ^ { \mathbf { ^ { \alpha } } } } = \mathbb { R } ( { \pmb u } + 3 { \pmb v } )$ . D 'après le théorème du rang, le noyau est de dimension l . On a ainsi Ker $f _ { \frac { 1 } { 2 } } = \mathbb { R }$ w avec un w vecteur non nul. Cherchons un vecteur non nul appartenant au noyau de $f _ { \frac { 1 } { 2 } }$ . On a : 

$$
f _ {\frac {1}{2}} (\boldsymbol {u}) = - f _ {\frac {1}{2}} (\boldsymbol {v}) \iff f _ {\frac {1}{2}} (\boldsymbol {u}) + f _ {\frac {1}{2}} (\boldsymbol {v}) = \mathbf {0} _ {E} \iff f _ {\frac {1}{2}} (\boldsymbol {u} + \boldsymbol {v}) = \mathbf {0} _ {E}.
$$

Le vecteur $\pmb { u } + \pmb { v }$ appartient ainsi au noyau de $f _ { \frac { 1 } { 2 } }$ et il est non nul . On a donc : 

$$
\operatorname{Ker} f _ {\frac {1}{2}} = \mathbb {R} (\boldsymbol {u} + \boldsymbol {v}).
$$

<sub>3</sub> - Les invariants de $f _ { m }$ sont les vecteurs x de E qui vérifient $f _ { m } ( { \pmb x } ) = { \pmb x } .$ Soit x un invariant de $f _ { m }$ et $x _ { 1 } , x _ { 2 }$ ses coordonnées dans la base On a : 

$$
f _ {m} (\boldsymbol {x}) = \left[ m x _ {1} + (m - 1) x _ {2} \right] \boldsymbol {u} + \left[ (m + 1) x _ {1} + (m - 2) x _ {2} \right] \boldsymbol {v}.
$$

Ainsi, l'égalité $f _ { m } ( { \pmb x } ) = { \pmb x }$ est équivalente au système linéaire suivant : 

$$
\left\{ \begin{array}{l c l c l} (m - 1) x _ {1} & + & (m - 1) x _ {2} & = & 0 \\ (m + 1) x _ {1} & + & (m - 3) x _ {2} & = & 0 \end{array} \right..
$$

Si $m = 1$ alors le système impose $x _ { 2 } = x _ { 1 }$ . L'ensemble des invariants est doncR égal à l'ensemble des vecteurs de la forme $x _ { 1 } \pmb { u } + x _ { 2 } \pmb { v } = x _ { 1 } ( \pmb { u } + \pmb { v } )$ avec $x _ { 1 } \in \mathbb { R }$ $\mathrm { C } ^ { \prime } \mathrm { e s t } \mathbb { R } ( { \pmb u } + { \pmb v } )$ . Si $m \neq 1$ alors du système il vient $x _ { 1 } = x _ { 2 } = 0 .$ . Cette fois-ci , seul le vecteur nul est invariant . 

## Solution de l'exercice 5

Pour montrer que $( p \circ p ) ( { \pmb x } ) = p ( { \pmb x } )$ pour tout $\qquad x \in E ,$ il est nécessaire et sufisant de montrer que $( p \circ p ) ( { \pmb u } ) = p ( { \pmb u } ) , ( p \circ p ) ( { \pmb v } ) = p ( { \pmb v } )$ et $( p \circ p ) ( \pmb { w } ) = p ( \pmb { w } )$ . Par exemple, 

$$
(p \circ p) (\boldsymbol {u}) = p (p (\boldsymbol {u})) = p (\boldsymbol {u} + \boldsymbol {v} + \boldsymbol {w}) = p (\boldsymbol {u}) + p (\boldsymbol {v}) + p (\boldsymbol {w}) = p (\boldsymbol {u})
$$

car $\begin{array} { r } { p ( \pmb { v } ) = - \frac { 1 } { 2 } p ( \pmb { u } ) } \end{array}$ et $\begin{array} { r } { p ( { \boldsymbol w } ) = \frac { 1 } { 2 } p ( { \boldsymbol u } ) } \end{array}$ . L 'image de p est le sous-espace engendré par $p ( { \pmb u } ) , p ( { \pmb v } )$ et $p ( \pmb { w } ) )$ . Les deux vecteurs $p ( \pmb { v } )$ et $p ( \pmb { w } )$ étant colinéaires au vecteur $p ( { \pmb u } )$ , on a : 

$$
\operatorname{Im} p = \operatorname{Vect} (p (\boldsymbol {u}), p (\boldsymbol {v}), p (\boldsymbol {w})) = \operatorname{Vect} (p (\boldsymbol {u}))
$$

avec $p ( \pmb { u } ) = \pmb { u } + \pmb { v } + \pmb { w }$ non nul (puisque u , v , w sont les trois vecteurs $\mathrm { d } '$ une base de E) . Ainsi , $\dim _ { \mathbb { R } } ( \operatorname { I m } p ) \ = \ 1$ . Comme base de l'image de ${ \boldsymbol { p } } ,$ on peut prendre la famille 

$$
\mathcal {B} _ {\operatorname{Im} p} = (\boldsymbol {u} + \boldsymbol {v} + \boldsymbol {w}).
$$

D 'après le théorème du rang, on en déduit que $\dim _ { \mathbb { K } } ( \ker p ) = 2$ . Il reste à identifier une base de Ker p. On sait déjà que son cardinal est égal à 2. Soit $_ { \pmb { x } }$ un vecteur de Ker p. C 'est un vecteur de E d'image nulle parB $\scriptstyle p .$ Décomposons-le dans la base $\boldsymbol { B } = ( u , v , w )$ de E. Il existe un unique triplet $( x _ { 1 } , x _ { 2 } , x _ { 3 } ) \in \mathbb { K } ^ { 3 }$ tel que ${ \pmb x } = x _ { 1 } { \pmb u } + x _ { 2 } { \pmb v } + x _ { 3 } { \pmb w }$ . Utilisant la linéarité de ${ p , }$ l'égalité $p ( { \pmb x } ) = { \bf 0 } _ { E }$ $\operatorname { s } ^ { \prime } \mathrm { e c r i t }$ 

$$
x _ {1} p (\pmb {u}) + x _ {2} p (\pmb {v}) + x _ {3} p (\pmb {w}) = \mathbf {0} _ {E}
$$

ou encore, puisque $\begin{array} { r } { p ( \pmb { v } ) = - \frac { 1 } { 2 } p ( \pmb { u } ) \operatorname { e t } p ( \pmb { w } ) = \frac { 1 } { 2 } p ( \pmb { u } ) } \end{array}$ • 

$$
(x _ {1} - \frac {x _ {2}}{2} + \frac {x _ {3}}{2}) p (\pmb {u}) = \mathbf {0} _ {E}.
$$

Le vecteur $p ( { \pmb u } )$ n'étant pas nul, on a nécessairement : $x _ { 1 } = ( x _ { 2 } - x _ { 3 } ) / 2$ . Ainsi, un vecteur x de Ker p s 'écrit : 

$$
\boldsymbol {x} = \frac {x _ {2} - x _ {3}}{2} \boldsymbol {u} + x _ {2} \boldsymbol {v} + x _ {3} \boldsymbol {w} = x _ {2} (\frac {1}{2} \boldsymbol {u} + \boldsymbol {v}) + x _ {3} (- \frac {1}{2} \boldsymbol {u} + \boldsymbol {w}),
$$

ce qui montre que les deux vecteurs $\begin{array}{c} { \begin{array} { c } { { \frac { 1 } { 2 } } u \mathrm { ~ + ~ } v \mathrm { ~ e t ~ } - { \frac { 1 } { 2 } } u \mathrm { ~ + ~ } w \end{array} } } \end{array}$ engendrent Ker p Ils sont nécessairement linéairement indépendants puisque le sous-espace qu 'ils engendrent est de dimension 2. Une base du noyau de $p$ est donc la famille 

$$
\mathcal {B} _ {\text { Ker } p} = \big (\boldsymbol {u} + 2 \boldsymbol {v}, - \boldsymbol {u} + 2 \boldsymbol {w} \big).
$$

## Solution de l'exercice 6

Rappelons que l'espace E étant de dimension finie, tout sous-espace $F$ de $E$ est lui-même de dimension finie et sa dimension est nécessairement inférieure ou égale à celle de $E$ (voir la proposition 8 . 1 2 , page 342) . On a donc $\dim _ { \mathbb { K } } ( F ) = 0 ,$ 1 , 2 ou 3 puisque dimoc $( E ) = 3$ . En préambule à cet exercice, traduisons en termes de quantificateurs les deux hypothèses faites sur l'endomorphisme $f$ : 

$- \ \forall { \pmb x } \in E \ f ^ { 3 } ( { \pmb x } ) = \mathbf { 0 } _ { E }$ (traduction de $\ll f ^ { 3 } = 0 \gg )$ 

$- \ \exists x \in E \ f ^ { 2 } ( { \pmb x } ) \neq { \bf 0 } _ { E }$ (traduction de $\ll f ^ { 2 } \neq 0 \gg )$ 

1 - Soit $k \in \mathbb { N } ^ { * }$ 

- Commençons par montrer l'inclusion lm $f ^ { k + 1 } \subset \operatorname { I m } f ^ { k }$ . Considérons pour cela un vecteur z de lm $f ^ { k + 1 }$ . Cela signifie qu 'il existe $\pmb { x } \in E$ tel que 

$$
\boldsymbol {z} = f ^ {k + 1} (\boldsymbol {x}) = f ^ {k} (f (\boldsymbol {x})).
$$

Il existe donc un vecteur y appartenant à E, à savoir $f ( { \pmb x } )$ , tel que $z =$ $f ^ { k } ( y )$ , montrant ainsi que $z \in \operatorname { I m } f ^ { k }$ . L 'inclusion lm $f ^ { k + 1 } \subset \operatorname { I m } f ^ { k }$ est donc vérifiée. Cette inclusion est valable aussi pour $k = 0$ puisque, par convention, $f ^ { 0 } = \mathrm { i d } _ { E } \ ( \mathrm { d } ^ { \prime } { \sf o } \dot { \mathrm { u } } \ \mathrm { I m } ( \mathrm { i d } _ { E } ) = E )$ et lm $f \subset E .$ 

- Montrons à présent que Ker $f ^ { k } \subset \mathop { \mathrm { K e r } } f ^ { k + 1 }$ • Soit x un vecteur de Ker $f ^ { k }$ On a : $f ^ { k } ( { \pmb x } ) = { \bf 0 } _ { E } . \mathrm { \ D } ^ { \prime } \mathrm { o } { \dot { \mathbf { u } } }$ , en appliquant $f ,$ 

$$
f ^ {k + 1} (\boldsymbol {x}) = \mathbf {0} _ {E}
$$

car $f ( { \bf 0 } _ { E } ) = { \bf 0 } _ { E } ,$ , ce qui montre que le vecteur x appartient à Ker $f ^ { k + 1 }$ L 'inclusion Ker $f ^ { k } \subset { \bar { \operatorname { K e r } } } f ^ { k + 1 }$ est donc vérifiée. 

Enfin, puisque tout vecteur de E a pour image par $f ^ { 3 }$ le vecteur nul, on a Ker $f ^ { 3 } = E$ et lm $f ^ { 3 } = \left\{ \mathbf { 0 } _ { E } \right\}$ 

2 Montrons l 'inclusion lm $f ^ { 2 } \subset \mathop { \mathrm { K e r } } f$ . Soit $\pmb { x } ^ { \prime \prime } \in \operatorname { I m } f ^ { 2 }$ . Il existe $\pmb { x } \in E$ tel que ${ \pmb x } ^ { \prime \prime } = f ^ { 2 } ( { \pmb x } )$ . En appliquant $f ,$ on obtient : $f ( { \pmb x } ^ { \prime \prime } ) = f ^ { 3 } ( { \pmb x } ) . \operatorname { O r } , f ^ { 3 } ( { \pmb x } ) = \mathbf { 0 } _ { E }$ . On a donc : $f ( \pmb { x } ^ { \prime \prime } ) = \mathbf { 0 } _ { E }$ , ce qui signifie que ${ \pmb x } ^ { \prime \prime } \in$ Ker f. Passant aux dimensions, on déduit de l'inclusion lm $f ^ { 2 } \subset \mathop { \mathrm { K e r } } f$ l'inégalité : 

$$
\operatorname{rg} f ^ {2} \leqslant \dim_ {\mathbb {K}} (\operatorname{Ker} f).
$$

D'après la question précédente Ker $f \subset \mathop { \mathrm { K e r } } \mathop { f ^ { 2 } }$ . On a donc aussi : 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) \leqslant \dim_ {\mathbb {K}} (\operatorname{Ker} f ^ {2}).
$$

O n déduit alors des deux inégalités précédentes que rg $f ^ { 2 } \leqslant \mathrm { d i m } _ { \mathbb { K } } ( \mathrm { K e r } f ^ { 2 } )$ 

3 - Grâce au théorème du rang, on peut écrire : 

$$
\dim_ {\mathbb {K}} (E) = \operatorname{rg} f ^ {2} + \dim_ {\mathbb {K}} (\operatorname{Ker} f ^ {2})
$$

d'où, en tenant compte de rg $f ^ { 2 } \leqslant \mathrm { d i m } _ { \mathbb { R } } ( \mathrm { K e r } f ^ { 2 } )$ ( cf. question précédente) , 

$$
3 \leqslant 2 \times \dim_ {\mathbb {K}} (\operatorname{Ker} f ^ {2}).
$$

Or $\operatorname { K e r } f ^ { 2 }$ étant un sous-espace de $E ,$ , dim $\kappa ( \operatorname { K e r } f ^ { 2 } ) = 0 , 1 , 2$ ou 3. On a donc pour dimoc $( \mathrm { K e r } f ^ { 2 } )$ les deux seules possibilités : dimoc (Ker $f ^ { 2 } ) = 2$ ou 3. Le cas dimoc (Ker $f ^ { 2 } ) = 3$ est impossible. Pour le montrer, raisonnons par l'absurde. Supposons que l'on ait dimoc $( \operatorname { K e r } f ^ { 2 } ) = 3$ . Cela signifierait que Ker $f ^ { 2 } = E$ ou, de manière équivalente, que $f ^ { 2 } = 0$ , ce qui est contraire à l'hypothèse $f ^ { 2 } \neq 0$ . Par conséquent, dimoc (Ker 1<sup>2</sup>) = 2, ce qui implique rg $f ^ { 2 } = 1$ (grâce au théorème du rang) . 

4 - De lm $f ^ { 2 } \subset$ lm l il vient rg $f ^ { 2 } \leqslant \arg f$ . Or, d'après la question précédente rg $f ^ { 2 } = 1$ . On a donc rg 1 = 1, 2 ou 3 . Pour montrer que lm $f ^ { 2 } \neq$ lm $f ,$ raisonnons par l'absurde. Supposons que l'on ait lm $f ^ { 2 } = \operatorname { I m } f$ . Cela signifierait que lm $f \subset \mathop { \mathrm { K e r } } { } f$ (on a en efet établi plus haut que lm $f ^ { 2 } \subset \mathop { \mathrm { K e r } } f )$ , soit que $f ^ { 2 } ( { \pmb x } ) = \mathbf { 0 } _ { E }$ pour tout ${ \pmb x } \in E , ^ { ^ { ( 1 2 ) } }$ ce qui serait contraire aux hypothèses. 

- Le cas $\operatorname { r g } f = 1$ est par conséquent impossible car il signifierait que l 'on ait lm $f ^ { 2 } = \operatorname { I m } f$ (puisque lm $f ^ { 2 } \subset$ lm l et rg $f ^ { 2 } = \arg f = 1 )$ ) , ce qui est impossible. 

- Vérifions maintenant que le cas rg $f = 3$ est aussi à exclure. Raisonnons par l'absurde. Supposons que l'on ait $\operatorname { r g } f = 3$ . Cela équivaudrait à $f$ bijective et impliquerait $f ^ { 3 }$ bijective, ce qui est impossible puisque $f ^ { 3 } = 0$ 

Ainsi, l e seul cas possible est $\operatorname { r g } f = 2$ , ce qui implique dimoc (Ker 1) = 1 (grâce au théorème du rang) . 

En résumé, nous avons obtenu successivement les résultats suivants : 

$\mathrm { d i m } _ { \mathbb { K } } ( \mathrm { K e r } f ^ { 3 } ) = 3$ et rg $f ^ { 3 } = 0$ (première question) , 

- dimoc (Ker j<sup>2</sup> ) = 2 et $\operatorname { r g } f ^ { 2 } = 1$ (troisième question) , 

- dimoc (Ker f ) = 1 et rg 1 = 2 (quatrième question) . 

## Solution de l'exercice $\mathbf { 7 }$

On rappelle que, pour tout $( p , q ) \in \mathbb { C } ^ { 2 }$ , l'ensemble $F _ { p , q }$ constitue un sous-espace de dimension finie du IC-espace vectoriel des suites à valeurs complexes qui, lui, est de dimension infinie. On a vu (voir page 393) que dimc $\left( F _ { p , q } \right) = 2$ pour tout $\left( p , q \right) \in \mathbb { C } ^ { 2 }$ 

1 - Soit $( p , q ) \in \mathbb { C } ^ { 2 }$ tel que $p ^ { 2 } - 4 q \neq 0$ 

a) Les deux racines complexes $\boldsymbol { r } _ { 1 }$ et $\boldsymbol { r _ { 2 } }$ sont distinctes l 'une de l'autre car $p ^ { 2 } - 4 q \neq 0 .$ . De $r _ { 1 } ^ { 2 } + p r _ { 1 } + q = 0$ et $r _ { 2 } ^ { 2 } + p r _ { 2 } + q = 0$ il vient (en multipliant respectivement par $r _ { 1 } ^ { n }$ et $r _ { 2 } ^ { n } )$ : 

$$
r _ {1} ^ {n + 2} + p r _ {1} ^ {n + 1} + q r _ {1} ^ {n} = 0 \quad \mathrm{et} \quad r _ {2} ^ {n + 2} + p r _ {2} ^ {n + 1} + q r _ {2} ^ {n} = 0
$$

pour tout $n \in \mathbb N ,$ ce qui montre que les deux suites géométriques $( r _ { 1 } ^ { n } ) _ { n \in \mathbb { N } }$ et $( r _ { 2 } ^ { n } ) _ { n \in \mathbb { N } }$ appartiennent à $F _ { p , q }$ · Pour montrer que ces deux suites forment une base de $F _ { p , q }$ , il est sufisant de montrer qu'elles sont linéairement indépendantes. Écrivons pour cela la relation de liaison : $\alpha ( r _ { 1 } ^ { n } ) _ { n \in \mathbb { N } } + \beta ( r _ { 2 } ^ { n } ) _ { n \in \mathbb { N } } = 0$ avec o: et $\beta$ dans $\mathbb { C } ,$ et déduisons-en que $\alpha = \beta = 0 .$ . La relation de liaison exprime que $\alpha r _ { 1 } ^ { n } + \beta r _ { 2 } ^ { n } = 0$ pour tout $n \in \mathbb { N }$ . En particulier, en prenant $n = 0$ et $n = 1$ , on obtient le système de deux équations à deux inconnues suivant : 

$$
\left\{ \begin{array}{r c l r c l} \alpha & + & \beta & = & 0 & (n = 0) \\ \alpha r _ {1} & + & \beta r _ {2} & = & 0 & (n = 1) \end{array} \right..
$$

De l a première équation, i l vient $\alpha = - \beta$ . L a deuxième équation s'écrit alors $\beta ( r _ { 2 } - r _ { 1 } ) = 0$ et impose $\beta = 0$ puisque $r _ { 1 } \neq r _ { 2 }$ , et donc $\alpha = 0$ . Les deux suites $( r _ { 1 } ^ { n } ) _ { n \in \mathbb { N } }$ et $( r _ { 2 } ^ { n } ) _ { n \in \mathbb { N } }$ constituent ainsi une famille libre. Elles forment donc une base de $F _ { p , q }$ 

b) D 'après la question précédente, pour toute suite $( u _ { n } ) _ { n \in \mathbb { N } }$ de $F _ { p , q }$ , il existe un unique couple $( a , b )$ de $\mathbb { C } ^ { 2 }$ tel que 

$$
\forall n \in \mathbb {N} u _ {n} = a r _ {1} ^ {n} + b r _ {2} ^ {n}.
$$

Les scalaires a et $^ { b , }$ qui appartiennent $\mathbb { C } ,$ sont les coordonnées de la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ dans la base $\left( ( r _ { 1 } ^ { n } ) _ { n \in \mathbb { N } } , ( r _ { 2 } ^ { n } ) _ { n \in \mathbb { N } } \right)$ · Déterminons-les. Comme nous l'avons déj à fait plus haut , la méthode Consiste à écrire l'égalité $u _ { n } = a r _ { 1 } ^ { n } + b r _ { 2 } ^ { n }$ pour deux valeurs particulières parmi toutes les valeurs autorisées de n (on a l'embarras du choix puisque $n \in \mathbb { N } )$ . Ainsi, en prenant $n = 0 \mathrm { ~ e t ~ } n = 1$ , on obtient le système suivant : 

$$
\left\{ \begin{array}{r c l r c l} u _ {0} & = & a & + & b & (n = 0) \\ u _ {1} & = & a r _ {1} & + & b r _ {2} & (n = 1) \end{array} \right..
$$

On e n déduit les expressions d e a e t b suivantes : 

$$
a = \frac {u _ {1} - u _ {0} r _ {2}}{r _ {1} - r _ {2}} \quad \text { et } \quad b = \frac {u _ {0} r _ {1} - u _ {1}}{r _ {1} - r _ {2}}.
$$

Remarquons que a et b dépendent de $u _ { 0 } , u _ { 1 } , r _ { 1 }$ et $\boldsymbol { r _ { 2 } }$ . 

c) Ici , $p = q = - 1$ . Les racines d e l'équation caractéristique $r ^ { 2 } - r - 1 = 0$ sont $\varphi = ( 1 + { \sqrt { 5 } } ) / 2$ (c'est le nombre d'or, la notation en lettre grecque faisan <sub>r</sub>éférence au sculpteur grec Phidias qui participa à la décoration du Parthé- non de !'Acropole d'Athènes) et $\varphi ^ { \prime } = ( 1 - { \sqrt { 5 } } ) / 2$ . La suite $( \widetilde { u } _ { n } ) _ { n \in \mathbb { N } }$ vérifiant $\widetilde { u } _ { 0 } = 0 , \widetilde { u } _ { 1 } = 1$ et $\widetilde { u } _ { n + 2 } = \widetilde { u } _ { n + 1 } + \widetilde { u } _ { n }$ pour tout $n \in \mathbb { N } ,$ , appartient au sousespace $F _ { - 1 , - 1 } . \mathrm { ~ D ~ } ^ { \prime }$ après les questions précédentes, les deux suites géométriques $( \varphi ^ { n } ) _ { n \in \mathbb { N } }$ et $( \varphi ^ { \prime n } ) _ { n \in \mathbb { N } }$ forment une base de $F _ { - 1 , - 1 }$ ; les coordonnées de la suitea = $( \widetilde { u } _ { n } ) _ { n \in \mathbb { N } }$ (c'est la suite de Fibonacci) dans cette base sont $a = 1 / ( \varphi - \varphi ^ { \prime } )$ et $\dot { b } = - 1 / ( \varphi - \varphi ^ { \prime } )$ . Or, $\varphi - \varphi ^ { \prime } = { \sqrt { 5 } }$ . On en déduit : 

$$
\forall n \in \mathbb {N} \quad \widetilde {u} _ {n} = \frac {1}{\sqrt {5}} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right].
$$

Cette expression est connue sous le nom de formule de Binet, du nom du mathématicien et astronome français Jacques Binet (né à Rennes en 1 786, décédé à Paris en 1 856) . 

2 - Supposons à présent $p ^ { 2 } - 4 q = 0 { \mathrm { ~ e t ~ } } q \neq 0 .$ 

a) La racine double $s = - p / 2$ est non nulle puisque $p ^ { 2 } = 4 q \neq 0$ . Clairement, la suite géométrique $( s ^ { n } ) _ { n \in \mathbb { N } }$ appartient à $F _ { p , q }$ (pour le j ustifier, il sufit de procéder comme à la question précédente ; c'est immédiat) . La suite $( n s ^ { n } ) _ { n \in \mathbb { N } }$ appartient aussi à $F _ { p , q }$ · En efet , pour tout $n \in \mathbb { N }$ 

$$
\begin{array}{r l} & {(n + 2) s ^ {n + 2} + p (n + 1) s ^ {n + 1} + q n s ^ {n}} \\ & {= n (\underbrace {s ^ {n + 2} + p s ^ {n + 1} + q s ^ {n}} _ {= 0}) + s ^ {n + 1} (\underbrace {2 s + p} _ {= 0}) = 0} \end{array}
$$

où, comme indiqué sous les accolades, on a utilisé que $s ^ { n + 2 } + p s ^ { n + 1 } + q s ^ { n } = 0$ (puisque $( s ^ { n } ) _ { n \in \mathbb { N } } \in F _ { p , q } )$ et $2 s + p = 0$ (puisque $s = - p / 2 )$ 

b) La suite (un)nEN appartenant à= $F _ { p , q } , u _ { n + 2 } + p u _ { n + 1 } + q u _ { n } = 0$ pour tout= $n \in \mathbb { N }$ . Or, $( u _ { n } ) _ { n \in \mathbb { N } } = ( s ^ { n } v _ { n } ) _ { n \in \mathbb { N } }$ · On a donc $: s ^ { n + 2 } v _ { n + 2 } + p s ^ { n + 1 } v _ { n + 1 } + q s ^ { n } v _ { n } = 0 \quad$ pour tout $n \in \mathbb { N }$ . D 'où, en simplifiant par $s ^ { n }$ 

$$
\forall n \in \mathbb {N} s ^ {2} v _ {n + 2} + p s v _ {n + 1} + q v _ {n} = 0.
$$

Remplaçons alors s par $- p / 2$ et q par $p ^ { 2 } / 4$ (puisque $p ^ { 2 } - 4 q = 0 )$ . On obtient après simplification par $p ^ { 2 } / 4$ 

$$
\forall n \in \mathbb {N} v _ {n + 2} - 2 v _ {n + 1} + v _ {n} = 0
$$

qui s'écrit aussi : 

$$
\forall n \in \mathbb {N} v _ {n + 2} - v _ {n + 1} = v _ {n + 1} - v _ {n}.
$$

Il vient alors que $\upsilon _ { n + 1 } - \upsilon _ { n } = \upsilon _ { n } - \upsilon _ { n - 1 } = . . . = \upsilon _ { 1 } - \upsilon _ { 0 }$ , établissant ainsi que, pour tout $n \in \mathbb { N } , v _ { n + 1 } = v _ { n } + r$ avec= $r = v _ { 1 } - v _ { 0 }$ . La suite $( v _ { n } ) _ { n \in \mathbb { N } }$ est donc une suite arithmétique de raison $r = v _ { 1 } - v _ { 0 }$ . Ainsi , 

$$
\forall n \in \mathbb {N} v _ {n} = v _ {0} + n (v _ {1} - v _ {0}).\tag{19}
$$

Revenons maintenant à la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ de terme général $u _ { n } = s ^ { n } v _ { n }$ . Multiplions pour cela ( 19) par $s ^ { n }$ et remplaçons $v _ { 0 }$ par uo et $_ { v _ { 1 } }$ par $u _ { 1 } / s . \ 0 \mathrm { n }$ obtient : 

$$
\forall n \in \mathbb {N} u _ {n} = u _ {0} s ^ {n} + \left(\frac {u _ {1}}{s} - u _ {0}\right) n s ^ {n}.
$$

c) Comme précédemment , pour montrer que les deux suites $( s ^ { n } ) _ { n \in \mathbb { N } }$ et $( n s ^ { n } ) _ { n \in \mathbb { N } }$ forment une base de $F _ { p , q } { \mathrm { : } }$ , il sufit de montrer qu'elles forment une= f3 famille libre. La relation de liaison : $\alpha ( s ^ { n } ) _ { n \in \mathbb { N } } + \beta ( n s ^ { n } ) _ { n \in \mathbb { N } } = 0$ où a et $\beta$ désignent deux nombres complexes, s'écrit := $\alpha s ^ { n } + \beta n s ^ { n } = 0$ pour tout $n \in \mathbb { N }$ En particulier, en choisissant $n = 0$ , on obtient $\alpha = 0$ ; en choisissant= $n = 1$ on obtient $\alpha s + \beta s = 0$ , c'est-à-dire $\beta s = 0$ puisque $\alpha = 0$ , et donc $\beta = 0$ car $s \neq 0 ,$ , ce qui montre que $( s ^ { n } ) _ { n \in \mathbb { N } } \operatorname { e t } { \big ( } n s ^ { n } { \big ) } _ { n \in \mathbb { N } }$ forment une famille libre. Ainsi,a , pour tout suite $( u _ { n } ) _ { n \in \mathbb { N } }$ de $F _ { p , q }$ > il existe un unique couple $( a ^ { \prime } , b ^ { \prime } )$ de $\mathbb { C } ^ { 2 }$ tel que 

$$
\forall n \in \mathbb {N} u _ {n} = a ^ {\prime} s ^ {n} + b ^ {\prime} n s ^ {n}.
$$

Les scalaires $a ^ { \prime }$ et $b ^ { \prime }$ sont les coordonnées de la suite $( u _ { n } ) _ { n \in \mathbb { N } }$ dans la base $\left( ( s ^ { n } ) _ { n \in \mathbb { N } } , ( n s ^ { n } ) _ { n \in \mathbb { N } } \right)$ Nous les avons obtenus plus haut : 

$$
a ^ {\prime} = u _ {0} \quad \mathrm{et} \quad b ^ {\prime} = \frac {u _ {1}}{s} - u _ {0}.
$$

Remarquons $a ^ { \prime }$ et $b ^ { \prime }$ dépendent de $u _ { 0 } , u _ { 1 }$ et s . 

## Solution de l'exercice 8

1 - On vérifie facilement les équivalences suivantes : 

$$
\begin{array}{r l} {f ^ {2} = - f} & {\iff \forall x \in E f ^ {2} (x) = - f (x)} \\ & {\iff \forall x \in E f ^ {2} (x) + f (x) = \mathbf {0} _ {E}} \\ & {\iff \forall x \in E f (f (x) + x) = \mathbf {0} _ {E}} \\ & {\iff \forall x \in E f (x) + x \in \mathrm{Ker} f.} \end{array}
$$

$2 \mathrm { ~ - ~ } \mathrm { O n }$ vérifie que $( - \mathrm { i } \mathrm { d } _ { E } ) \circ ( - \mathrm { i } \mathrm { d } _ { E } ) = \mathrm { i } \mathrm { d } _ { E } = - ( - \mathrm { i } \mathrm { d } _ { E } )$ Ainsi , $- \mathrm { i d } _ { E }$ vérifie (E) . L'application $- \mathrm { i d } _ { E }$ est bien évidemmment bijective puisque l'application identité est elle-même bijective. 

3 - Supposons $f \neq - \mathrm { i d } _ { E }$ . Cela signifie qu'il existe $\pmb { x } _ { 0 } \in E$ tel que $f ( { \pmb x } _ { 0 } ) \not =$ $( - \mathrm { i d } _ { E } ) ( { \pmb x } _ { 0 } )$ , c'est-à-dire tel que $f ( { \pmb x } _ { 0 } ) \neq - { \pmb x } _ { 0 }$ . Autrement dit , 

$$
\exists \boldsymbol {x} _ {0} \in E f (\boldsymbol {x} _ {0}) + \boldsymbol {x} _ {0} \neq \mathbf {0} _ {E}.
$$

D 'après la question 1 , tout vecteur de la forme $\pmb { f } ( \pmb { x } ) + \pmb { x }$ avec x un vecteur quelconque de $E ,$ appartient au noyau de $f .$ C 'est donc a fortiori vrai pour le vecteur $\pmb { x } _ { 0 }$ . Remarquons que l 'existence d 'un vecteur $\pmb { x } _ { 0 }$ vérifiant $f ( { \pmb x } _ { 0 } ) +$ ${ \pmb x } _ { 0 } \neq { \pmb 0 } _ { E }$ nous assure que le noyau de f n'est pas réduit au vecteur nul. P<sup>ar</sup> conséquent, $f { \mathrm { ~ n } } { \mathrm { { e s t } } }$ pas injective. Puisque la propriété de bijectivité entraîne celle d'injectivité, on en déduit (par contraposition) que $f \ \mathrm { n ` e s t }$ pas bijective. 

- Soit x un vecteur de E. Pour montrer queu $E = \operatorname { K e r } f + \operatorname { I m } f ;$ , i l faut montrer qu 'il existe $\pmb { \mathscr { u } } \in \mathrm { K e r } \ f$ et qu'il existe ${ \pmb v } \in$ lm f tels que $\pmb { x } = \pmb { u } + \pmb { v } .$ . D 'après la question 1 , c'est immédiat puisque tout vecteur x de E peut se décomposer comme suit : 

$$
\boldsymbol {x} = \underbrace {\boldsymbol {x} + f (\boldsymbol {x})} _ {= \boldsymbol {u}} + \underbrace {(- f (\boldsymbol {x}))} _ {= \boldsymbol {v}}
$$

avecon ${ \pmb u } = { \pmb x } + f ( { \pmb x } ) \in \mathrm { K e r } f$ et ${ \pmb v } = - f ( { \pmb x } ) = f ( - { \pmb x } ) \in \mathrm { I m }$ f. Si x E Ker f n lm f, a d'une part ${ f } ( { \pmb x } ) = { \pmb 0 } _ { E }$ puisque ${ \pmb x } \in \mathrm { K e r } \ f ,$ et d'autre part il existe un vecteur $z \in E$ tel que $\pmb { f } ( \pmb { z } ) = \pmb { x }$ puisque x E lm f . Ainsi, 

$$
\mathbf {0} _ {E} = f (\boldsymbol {x}) = f (f (\boldsymbol {z})) = - f (\boldsymbol {z}) = - \boldsymbol {x}
$$

on a utilisé $f ^ { 2 } = - f . \mathrm { O n }$ a donc obtenu que $\pmb { x } = \mathbf { 0 } _ { E }$ . Finalement, puisque l'on a à la fois $E = \operatorname { K e r } f + \operatorname { I m } f$ et Ker f n lm $f = \left\{ \mathbf { 0 } _ { E } \right\}$ , les deux sous-espaces Ker f et lm $f$ sont supplémentaires dans $E ,$ ce que l'on note : $E = { \mathrm { K e r } } f \oplus { \mathrm { I m } } f$ 

# Les matrices

Dans cette partie, tous les espaces vectoriels considérés sont des espaces deC. dimensions finies sur le même corps commutatif lK égal à Q, lR ou $\mathbb { C } . ^ { ( \hat { 1 } ) }$ 

## 10.1 Calcul matriciel

## 10.1.1 Définition d'une matrice

DÉFINITION 1 0 . 1 Soient n et p deux entiers naturels non nuls. 

X Une matrice A de type $( n , p )$ sur lK est un tableau à n lignes et p colonnes constitué d 'éléments appartenant au corps $\mathbb { K }$ : 

$$
\text {A} \stackrel {{d e f.}} {{=}} \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right).
$$

On la note aussi $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ où $a _ { i j } \in \mathbb { K }$ est l 'élément correspondant à la i-ième ligne et à la j -ième colonne du tableau. Cet élément s 'appelle un terme (ou un coeficient) de la matrice A . 

X O n note $\mathrm { M } _ { n , p } ( \mathbb { K } )$ l 'ensemble des matrices rectangulaires à n lignes e t $p$ colonnes et à coeficients dans $\mathbb { K }$ 

X O n appelle rangée de A toute ligne ou toute colonne d e A . 

$\mathrm { L e }$ mot $\twoheadleftarrow$ matrice $\gg$ (matrix en anglais) a été introduit par James Sylvester en 1850 pour désigner des tableaux de nombres. 

Au lieu de $\ll \mathsf { A }$ est une matrice de type $( n , p ) \ \gg$ , on dit parfois $\ll \mathsf { A }$ est une matrice $n \times p \gg$ 

SYLVESTER, James Joseph (1814, Londres - 1897, Londres) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/8da036ca0fd22fc31fe0ac823c1ac39f44b9aa89d5565fb92c7b9d535c79b33d.jpg)


Avocat et ami intime de Cayley, Sylvester se consacra très vit<sub>e</sub> aux mathématiques. Une part importante de ses travaux, en col laboration avec Cayley, portent sur le calcul matriciel et , en particulier, sur son utilisation qu 'il juge relativement pratique pour Je calcul des déterminants. En 1877 il accepta une chaire à l'Univerthe sité Johns Hopkins (États-Unis d'Amérique) et fonda Ameri-can Journal of Mathematics, le premier journal de mathématiques des États-Unis. Il enseigna aussi les mathématiques à l'Univers<sub>ité</sub> d'Oxford en Angleterre. 

Lorsqu'on écrit ${ \mathrm { A } } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p } $ , la notation indicielle a la signification suivante : le premier indice (ici i) est l 'indice correspondant aux lignes et le second indice (ici j) est celui correspondant aux colonnes . La notation indicielle a la même signification pour la notation $\ L \ll \mathrm { M } _ { n , p } ( \mathbb { K } )$ ». On a : 

$$
l i g n e i \to \left( \begin{array}{c} c o l o n n e j \\ \downarrow \\ \vdots \\ a _ {i j} \\ \vdots \end{array} \right)
$$

On a les définitions suivantes. 

DÉFINITION 10.2 Soit A une matrice de type $(n,p)$ sur $\mathbb{K}$ . $\times$ Si $n = p$ alors A est dite carrée d'ordre $n$ et on note $\mathrm{A} \in \mathrm{M}_n(\mathbb{K})$ . On appelle diagonale principale d'une matrice carrée $\mathrm{A} = (a_{ij})_{1 \leqslant i,j \leqslant n}$ d'ordre $n$ le $n$ -uplet: $(a_{11}, a_{22}, \ldots, a_{nn}) \in \mathbb{K}^n$ . $\times$ Si $p = 1$ alors A appartient à $\mathrm{M}_{n,1}(\mathbb{K})$ et est appelée matrice-colonne. $\times$ Si $n = 1$ alors A appartient à $\mathrm{M}_{1,p}(\mathbb{K})$ et est appelée matrice-ligne. 

Une matrice-colonne (respectivement une matrice-ligne) est appelée parfois abusivement un vecteur-colonne (resp. un vecteur-ligne) 

## Exemples

1 . $\left( \begin{array} { c c c } { \sqrt { 2 } } & { 2 \mathrm { i } } & { 1 } \\ { 3 } & { - \mathrm { i } } & { 1 / 2 + 5 \mathrm { i } } \end{array} \right) \in \mathrm { M } _ { 2 , 3 } ( \mathbb { C } )$ . C 'est une matrice rectangulaire. 

2. $\left( \begin{array} { c c } { { 2 } } & { { 3 } } \\ { { 4 } } & { { - 1 } } \end{array} \right) \in \mathrm { M } _ { 2 } ( \mathbb { R } )$ . C 'est une matrice carrée, d'ordre 2 et de diagonale principale $( 2 , - 1 ) \in \mathbb { R } ^ { 2 }$ 

3 . $\left( \begin{array} { c } { \sqrt { 2 } } \\ { - 1 } \end{array} \right) \in \mathrm { M } _ { 2 , 1 } ( \mathbb { R } )$ . C 'est une matrice-colonne. 

4. $\big ( \begin{array} { l l l } { - 2 } & { 1 / 2 } & { 3 } \end{array} \big ) \in \mathrm { M } _ { 1 , 3 } ( \mathbb { R } )$ . C 'est une matrice-ligne. 

DÉFINITION 10.3 Soient $\mathrm { ~ \bf ~ A ~ } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ et $\textsf { B } = \ ( b _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ deux matrices de même type $( n , p )$ sur $\mathbb { K }$ . Les matrices A et B sont égales, et on note $\begin{array} { r } { \mathbf { A } = \mathbf { B } , } \end{array}$ si 

$$
a _ {i j} = b _ {i j}
$$

pour tout $i \in \{ 1 , \ldots , n \}$ et pour tout $j \in \{ 1 , \ldots , p \}$ 

DÉFINITION 10.4 On note $0 _ { { n } , { p } }$ la matrice rectangulaire de type $( n , p )$ dont tous les coeficients sont nuls. On l 'appelle matrice nulle de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ 

On note $\mathrm { I } _ { n }$ la matrice carrée d 'ordre n dont les coeficients diagonaux sont égaux à 1 et les autres coeficients égaux à O. On l 'appelle matrice identité (ou <sub>unité</sub>) d 'ordre n. 

Autrement dit, 

$$
0 _ {n, p} = \left( \begin{array}{c c c c} 0 & 0 & & 0 \\ 0 & 0 & & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & & 0 \end{array} \right) \quad \text {et} \quad I _ {n} = \left( \begin{array}{c c c c} 1 & 0 & & 0 \\ 0 & 1 & & \vdots \\ \vdots & & \ddots & 0 \\ 0 & & 0 & 1 \end{array} \right).
$$

Remarquons que, contrairement à la matrice $\mathrm { I } _ { n }$ qui est carrée, la matrice $0 _ { n , p }$ est rectangulaire si $n \neq p$ . Si $n = p ,$ on la note plus simplement $0 _ { n }$ . Pour alléger les écritures , les matricesOn $0 _ { n , p }$ et $\mathrm { I } _ { n }$ sont parfois notées respectivement 0 et I. écrit aussi : 

$$
\mathrm{I} _ {n} = (\delta_ {i j}) _ {1 \leqslant i, j \leqslant n}
$$

oùj $\delta _ { i j }$ est le symbole de Kronecker défini, pour tout $i \in \{ 1 , \ldots , n \}$ et pour tout $j \in \{ 1 , \ldots , n \}$ , par 

$$
\delta_ {i j} = \left\{ \begin{array}{l l} 1 \mathrm{si} i = j \\ 0 \mathrm{si} i \neq j \end{array} \right.
$$

D ÉFINITION 10.5 Soit $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ une matrice carrée d 'ordre n à coeficients dans JK. On dit que A est diagonale si tous ses coeficients situés en dehors de la diagonale principale sont nuls, c 'est- à-dire si 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} \quad (i \neq j \implies a _ {i j} = 0).
$$

$O n$ la note parfois diag $( a _ { 1 1 } , a _ { 2 2 } , \dotsc , a _ { n n } )$ · En particulier, on dit que A estK une matrice-scalaire si $\mathbf { A } = \mathrm { d i a g } \left( \lambda , \lambda , \ldots , \lambda \right)$ avec $\lambda \in \mathbb { K }$ 

DÉFINITION 10.6 SoitK $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ une matrice carrée d 'ordre n à coeficients dans 

)( On dit que A est triangulaire supérieure si tous ses coeficients situés audessous de la diagonale principale sont nuls, c 'est-à- dire si 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} \quad (i > j \implies a _ {i j} = 0).
$$

)( On dit que A est triangulaire inférieure si tous ses coeficients situés audessus de la diagonale principale sont nuls, c 'est- à- dire si 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} \quad (i <   j \implies a _ {i j} = 0).
$$

Une matrice triangulaire supérieureTinf $\mathrm { T } _ { \mathbf { s u p } } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ et une matrice triangulaire inférieure $\mathrm { T } _ { \mathrm { i n f } } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ s 'écrivent : 

$$
\mathrm{T} _ {\mathrm{sup}} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ 0 & a _ {2 2} & & a _ {2 n} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & a _ {n n} \end{array} \right) \quad \text {et} \quad \mathrm{T} _ {\mathrm{inf}} = \left( \begin{array}{c c c c} a _ {1 1} & 0 & & 0 \\ a _ {2 1} & a _ {2 2} & & \vdots \\ \vdots & \vdots & & 0 \\ a _ {n 1} & a _ {n 2} & & a _ {n n} \end{array} \right).
$$

En particulier, une matrice diagonale $\mathrm { D } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est la fois triangulaire supérieure et triangulaire inférieure. Elle $\mathsf { s } ^ { \prime } \mathrm { e c r i t }$ 

$$
\mathrm{D} = \left( \begin{array}{c c c c} a _ {1 1} & 0 & & 0 \\ 0 & a _ {2 2} & & \vdots \\ \vdots & \ddots & \ddots & 0 \\ 0 & \dots & 0 & a _ {n n} \end{array} \right) \stackrel {{\text { not. }}} {{=}} \operatorname{diag} \left(a _ {1 1}, a _ {2 2}, \ldots , a _ {n n}\right).
$$

## 10.1.2 Opérations sur les matrices

Addition de matrices et multiplication d'une matrice par un scalaire 

DÉFINITION 10.7 )( Soient $\mathrm { ~ \AA ~ } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ et $\mathbf { B } = ( b _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ deux matrices de type $( n , p )$ sur On appelle somme de A et B , et on note $\mathbf { A } + \mathbf { B }$ , la matrice de type $( n , p )$ sur $\mathbb { K }$ définie par 

$$
\mathrm{A} + \mathrm{B} \stackrel {d e f.} {=} (a _ {i j} + _ {\mathbb {K}} b _ {i j}) _ {1 \leqslant i \leqslant n, 1 \leqslant j \leqslant p}.
$$

)( Soient $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ une matrice de type $( n , p )$ sur $\mathbb { K }$ et $\alpha \in \mathbb { K }$ . On appelle produit de A par $\alpha ,$ et on note $\alpha \cdot \mathbf { A }$ ou aA, la matrice de type $( n , p )$ sur lK définie par 

$$
\alpha \cdot \mathrm{A} \stackrel {d e f.} {=} (\alpha \times_ {\kappa} a _ {i j}) _ {1 \leqslant i \leqslant n, 1 \leqslant j \leqslant p}.
$$

CAYLEY, Arthur (182 1 , Richmond (Angleterre) - 1895 , Cambridge) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/5efdc4ff6603a46132361b6d1196aad0a9bd01cab5b4614ff3127e2d9e092832.jpg)


Avocat de formation , il fut Professeur de mathématiques à l'Uni versité de Cambridge et membre de la Royal Society of London (l'équivalent anglais de l'Académie des Sciences) . Il publie en 1858Memoir on the Theory of Matrices, un article intitulé jugé comme fondateur, sur le calcul matriciel. Dans cet article, sont exposées formellement les diférentes opérations algébriques définies sur l 'ensemble des matrices, comme la somme et le produit de deux matrices, l 'inverse et la puissance d'une matrice. 

On ne somme que des matrices de même type. 

Structure de JK-espace vectoriel sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$ 

L'ensemble $\mathrm { M } _ { n , p } ( \mathbb { K } )$ muni de l'addition possède une structure de groupe commutatif. En efet, l'addition définit une loi de composition interne sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$ (car l'addition de deux matrices de type $( n , p )$ sur lK est encore une matrice de type $( n , p )$ sur JK) et on peut vérifier que 

- l'addition est associative puisque, pour tous $\mathbf { A } , \mathbf { B } , \mathbf { C } \in \mathrm { M } _ { n , p } ( \mathbb { K } )$ 

$$
\mathrm{A} + (\mathrm{B} + \mathrm{C}) = (\mathrm{A} + \mathrm{B}) + \mathrm{C},
$$

- l'élément neutre pour l'addition est l a matrice $0 _ { n , p }$ car 

$$
\forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \mathrm{A} + 0 _ {n, p} = 0 _ {n, p} + \mathrm{A} = \mathrm{A},
$$

– l'opposé de $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ est $- \mathrm { A } = ( - a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ car 

$$
\forall \mathbf {A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \mathbf {A} + (- \mathbf {A}) = (- \mathbf {A}) + \mathbf {A} = 0 _ {n, p}.
$$

D e plus $\mathbf { A } + \mathbf { B } = \mathbf { B } + \mathbf { A }$ pour toutes matrices A e t B appartenant à $\mathrm { M } _ { n , p } ( \mathbb { K } )$ L'addition est donc commutative. La multiplication d'une matrice de type $( n , p )$ par un élément de lK est une loi de composition externe sur JK. On vérifie que la loi externe · possède les propriétés suivantes : 

$$
\begin{array}{r l} & {\forall \alpha \in \mathbb {K} \quad \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \forall \mathrm{B} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \alpha \cdot (\mathrm{A} + \mathrm{B}) = \alpha \cdot \mathrm{A} + \alpha \cdot \mathrm{B},} \\ & {\quad \forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad (\alpha + _ {\mathbb {K}} \beta) \cdot \mathrm{A} = \alpha \cdot \mathrm{A} + \beta \cdot \mathrm{A},} \\ & {\quad \forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \alpha \cdot (\beta \cdot \mathrm{A}) = (\alpha \times_ {\mathbb {K}} \beta) \cdot \mathrm{A},} \\ & {\qquad \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad 1 _ {\mathbb {K}} \cdot \mathrm{A} = \mathrm{A}.} \end{array}
$$

Par conséquent , l'ensemble $\mathrm { M } _ { n , p } ( \mathbb { K } )$ muni de l'addition et de la multiplicationlK. par un élément de lK possède une structure d'espace vectoriel sur Remar-<sup>q</sup>uons que toute matrice $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ appartenant à $\mathrm { M } _ { n , p } ( \mathbb { K } )$ peut se 

décomposer sous la forme : 

$$
\mathrm{A} = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {p} a _ {i j} \mathrm{E} ^ {(i, j)}
$$

où la matrice $\mathtt { E } ^ { ( i , j ) }$ , qualifiée de matrice élémentaire, désigne la matrice de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ dont tous les termes sont nuls à l'exception du terme placé à la i-ième ligne et à la j-ième colonne, qui vaut 1 . Par exemple, 

$$
\left( \begin{array}{c c} 2 & 3 \\ 4 & - 1 \end{array} \right) = 2 \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right) + 3 \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right) + 4 \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) - \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right).
$$

Les matrices $\begin{array} { r } { \mathrm { E } ^ { ( i , j ) } , 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p _ { \mathrm { f } } } \end{array}$ , engendrent ainsi $\mathrm { M } _ { n , p } ( \mathbb { K } )$ . Formentelles une famille libre ? De la relation de liaison $\begin{array} { r } { \sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { p } \alpha _ { i j } \dot { \mathrm { E } } ^ { ( i , j ) } = 0 _ { n , p } } \end{array}$ avec $\alpha _ { i j }$ dans OC pour tous $i \in \{ 1 , 2 , \ldots , n \}$ et $j \in \{ 1 , 2 , . . . , \check { p } \}$ , qui s'écrit aussi : 

$$
\left( \begin{array}{c c c c} \alpha_ {1 1} & \alpha_ {1 2} & & \alpha_ {1 p} \\ \alpha_ {2 1} & \alpha_ {2 2} & & \alpha_ {2 p} \\ \vdots & \vdots & & \vdots \\ \alpha_ {n 1} & \alpha_ {n 2} & & \alpha_ {n p} \end{array} \right) = \left( \begin{array}{c c c c} 0 & 0 & & 0 \\ 0 & 0 & & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & & 0 \end{array} \right),
$$

il vient , par identification, que $\alpha _ { i j } ~ = ~ 0$ pour tous $i \in \{ 1 , 2 , \ldots , n \}$ et $j \in \left\{ 1 , 2 , \ldots , p \right\}$ . Les $n \times p$ matrices élémentaires sont libres dans $\mathrm { M } _ { n , p } ( \mathbb { K } )$ ) . Elles forment donc une base du OC-espace vectoriel $\mathrm { M } _ { n , p } ( \mathbb { K } )$ . Il y a $n \times p$ matrices élémentaires. Par conséquent, $\mathrm { M } _ { n , p } ( \mathbb { K } )$ est un OC-espace vectoriel de dimension finie et dimoc $\left( \mathrm { M } _ { n , p } ( \mathbb { K } ) \right) = n \times p .$ . Pour tous $i \in \{ 1 , 2 , . . . , n \}$ et $j \in \{ 1 , 2 , . . . , p \}$ le coeficient $a _ { i j }$ est donc la coordonnée de A par rapport à $\mathbb { E } ^ { ( i , j ) }$ 

## Multiplication de matrices

Définissons à présent le produit de deux matrices. 

DÉFINITION 10.8 Soient $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ une matrice de type!K. $( n , p )$ sur OC et $\mathbf { B } = ( b _ { i j } ) _ { 1 \leqslant i \leqslant p , 1 \leqslant j \leqslant q }$ une matrice de type $( p , q )$ sur On appelle1K produit de A et B, et on note $\mathbf A \times \mathbf B$ ou AB, la matrice de type $( n , q )$ sur définie par $\mathrm { A } \times \mathrm { B } = \left( c _ { i j } \right) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant q }$ où 

$$
c _ {i j} \stackrel {{d e f.}} {{=}} \sum_ {k = 1} ^ {p} a _ {i k} b _ {k j} = a _ {i 1} b _ {1 j} + a _ {i 2} b _ {2 j} + \dots + a _ {i p} b _ {p j}
$$

pour tous $i \in \{ 1 , 2 , \ldots , n \}$ et $j \in \left\{ 1 , 2 , \ldots , q \right\}$ 

Le produit $\mathbf { A } \times \mathbf { B } \ \mathbf { n } ^ { \prime }$ est défini que si le nombre de colonnes de la premi<sup>è</sup>re <sub>matrice</sub> <sub>(ici</sub> <sub>A)</sub> <sub>est</sub> <sub>égal</sub> <sub>au</sub> <sub>nombre</sub> <sub>de</sub> <sub>lignes</sub> <sub>de</sub> <sub>la</sub> <sub>deuxième</sub> <sub>matrice</sub> <sub>(ici</sub> <sub>B) .</sub> On retiendra le schéma suivant : 

matrice de type $( n , p ) \ \times$ matrice de type $( p , q ) \ = \ { \mathrm { m a t r i c e } }$ de type $( n , q )$ 

Comme l'illustre l'exemple suivant , le produit $\mathbf A \times \mathbf B$ peut exister sans que le produit B x A existe : 

$$
A = \left( \begin{array}{c c} 2 & i \\ 1 & 2 \\ - i & 3 \end{array} \right), \quad B = \left( \begin{array}{c c} 2 & i \\ i & 2 \end{array} \right) \quad \text {et} \quad A \times B = \left( \begin{array}{c c} 3 & 4 i \\ 2 + 2 i & i + 4 \\ i & 7 \end{array} \right).
$$

En revanche, le produit B x A n'est pas défini car le nombre de colonnes de B n'est pas égal au nombre de lignes de A . 

## Disposition pratique

En pratique, pour efectuer le produit $\mathbf { A } \times \mathbf { B }$ , on utilise la disposition suivante : 

$$
\begin{array}{c}j \text {-ième colonne de B}\\p \text {lignes} \left\{\left(\begin{array}{c c c c}&b _ {1 j} ^ {\downarrow}&&\\&b _ {2 j}&&\\&\vdots&&\\&b _ {p j}&&\end{array}\right) \right.\\i \text {-ième ligne de A} \rightarrow \overbrace {\left(\begin{array}{c c c c}a _ {i 1}&a _ {i 2}&a _ {i p}\\&\cdots \cdots&\end{array}\right)} ^ {p \text {colonnes}} \left(\begin{array}{c c c c}&\dots&&\\&\sum_ {k = 1} ^ {p} a _ {i k} b _ {k j}&\\&\dots&\end{array}\right)\end{array}
$$

qui permet de repérer visuellement les sommes et produits à efectuer pour calculer le coeficient $c _ { i j }$ 

PROPOSITION 1 0 . 1 Soient $n , p , q .$ , m quatre entiers naturels non nuls. 

)( Pour tout A de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ et pour tous B, C de $\mathrm { M } _ { p , q } ( \mathbb { K } )$ 

$$
\mathrm{A} \times (\mathrm{B} + \mathrm{C}) = \mathrm{A} \times \mathrm{B} + \mathrm{A} \times \mathrm{C}.
$$

)( Pour tous B, C de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ e t pour tout A de $\mathrm { M } _ { p , q } ( \mathbb { K } )$ 

$$
(\mathrm{B} + \mathrm{C}) \times \mathrm{A} = \mathrm{B} \times \mathrm{A} + \mathrm{C} \times \mathrm{A}.
$$

)( Pour tout A de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ , pour tout B de $\mathrm { M } _ { p , q } ( \mathbb { K } )$ et pour tout C d e $\mathrm { M } _ { q , m } ( \mathbb { K } )$ 

$$
\mathrm{A} \times (\mathrm{B} \times \mathrm{C}) = (\mathrm{A} \times \mathrm{B}) \times \mathrm{C}.
$$

Démonstration Chacune des démonstrations est longue mais n e présente pas de dificulté. Il sufit de revenir à la définition des lois + et x et de travailler sur les éléments des matrices . On s'attachera à bien justifier chacune des sommesD matricielles et chacun des produits matriciels que l 'on écrit . □ 

On vérifie facilement que le produit de deux matrices diagonales d'ordre n est une matrice diagonale d 'ordre n et on a : 

$$
\operatorname{diag} \left(a _ {1 1}, \dots , a _ {n n}\right) \times \operatorname{diag} \left(b _ {1 1}, \dots , b _ {n n}\right) = \operatorname{diag} \left(a _ {1 1} \times b _ {1 1}, \dots , a _ {n n} \times b _ {n n}\right).
$$

## 10.1.3 Transposition de matrices

D ÉFINITION 1 0 .9 Soit A une matrice de type $( n , p )$ sur On appelle ma trice transposée de A et on note $\mathsf { A } ^ { T }$ {ou parfois $^ { t } \mathrm { A } \rangle ,$ , la matrice de type $( p , n )$ sur OC obtenue à partir de A en échangeant les lignes et les colonnes 

Si A est une une matrice de type $( n , p )$ alors sa transposée, la matrice $\mathsf { A } ^ { T }$ , est une matrice rectangulaire dont le type $( p , n )$ est a priori diférent de celui de A , sauf si $n = p .$ . Par exemple, 

$$
\mathrm{A} = \left( \begin{array}{c c} 2 & \sqrt {2} \\ 1 / 2 & 3 \mathrm{i} \\ 4 & \sqrt {3} \end{array} \right) \quad \text {et} \quad \mathrm{A} ^ {T} = \left( \begin{array}{c c c} 2 & 1 / 2 & 4 \\ \sqrt {2} & 3 \mathrm{i} & \sqrt {3} \end{array} \right).
$$

La matrice A est de type (3 , 2) et sa transposée est de type ( 2 , 3) . En particulier, si A est une matrice carrée d'ordre n alors $\mathsf { A } ^ { T }$ est aussi une matrice carrée d 'ordre n. Toute matrice diagonale est sa propre matrice transposée. C 'est le cas de la matrice identité : $\mathbf { I } _ { n } ^ { T } = \mathbf { I } _ { n }$ pour tout $n \in \mathbb { N } ^ { * }$ . Si A est une matrice-ligne alors $\mathsf { A } ^ { T }$ est une matrice-colonne. Réciproquement, si A est une matrice-colonne alors $\mathsf { A } ^ { T }$ est une matrice-ligne. Par exemple, 

$$
\mathbf {A} = \left( \begin{array}{c} 7 \\ \sqrt {2} \\ - 1 \end{array} \right) \quad \text {et} \quad \mathbf {A} ^ {T} = \left( \begin{array}{c c c} 7 & \sqrt {2} & - 1 \end{array} \right).
$$

Remarque Soit A une matrice de type $( n , p )$ . Pour tout entier k compris entre 1 et $p ,$ la matrice-ligne formée de la k-ième ligne extraite de $\mathsf { A } ^ { T }$ est égale à la transposée de la matrice-colonne formée de la k-ième colonne extraite de A. Schématiquement, 

$$
\mathrm{A} = \left( \begin{array}{c c c c} | & | & & | \\ \mathrm{C} _ {1} & \mathrm{C} _ {2} & & \mathrm{C} _ {p} \\ | & | & & | \end{array} \right) \quad \Longrightarrow \quad \mathrm{A} ^ {T} = \left( \begin{array}{c c c} - & \mathrm{C} _ {1} ^ {T} & - \\ - & \mathrm{C} _ {2} ^ {T} & - \\ \vdots & \vdots & \vdots \\ - & \mathrm{C} _ {p} ^ {T} & - \end{array} \right).
$$

De même, pour tout entier f compris entre 1 et $n ,$ la matrice-colonne formée de la f-ième colonne extraite de $\mathsf { A } ^ { T }$ est égale à la transposée de la matrice-ligne formée de f-ième ligne extraite de A. Schématiquement 

$$
\mathrm{A} = \left( \begin{array}{c c c} - & \mathrm{L} _ {1} & - \\ \vdots & \vdots & \vdots \\ - & \mathrm{L} _ {n} & - \end{array} \right) \quad \Longrightarrow \quad \mathrm{A} ^ {T} = \left( \begin{array}{c c c} | & & | \\ \mathrm{L} _ {1} ^ {T} & \dots & \mathrm{L} _ {n} ^ {T} \\ | & & | \end{array} \right).
$$

On a les propriétés suivantes . 

$$
\begin{array}{l l} \hline \textbf {P R O P O S I T I O N 1 0 . 2 S o i e n t n , p , q t r o i s e n t i e r s n a t u r e l s n o n n u l s}. \\ \times \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad (\mathrm{A} ^ {T}) ^ {T} = \mathrm{A}. \\ \times \forall \mathrm{A}, \mathrm{B} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad (\mathrm{A} + \mathrm{B}) ^ {T} = \mathrm{A} ^ {T} + \mathrm{B} ^ {T}. \\ \times \forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \forall \alpha \in \mathbb {K} \quad (\alpha \cdot \mathrm{A}) ^ {T} = \alpha \cdot \mathrm{A} ^ {T}. \\ \times \forall \mathrm{A} \in \mathrm{M} _ {n, q} (\mathbb {K}) \quad \forall \mathrm{B} \in \mathrm{M} _ {q, p} (\mathbb {K}) \quad (\mathrm{A} \times \mathrm{B}) ^ {T} = \mathrm{B} ^ {T} \times \mathrm{A} ^ {T}. \end{array}
$$

Démonstration Il sufit de revenir à la définition de la transposée d'une matrice. La démonstration pour chacune des trois premières propriétés est aisée (la rédaction est laissée en exercice) . Montrons la quatrième propriété. Soient A une matrice de typea $( n , q )$ et B une matrice de type $( q , p )$ . Le produit $\mathbf { A } \times \mathbf { B }$ un sens puisque le nombre de colonnes de A est égal au nombre de lignes de B. $\mathrm { C } \mathrm { e s t }$ une matrice de type $\left( n , p \right)$ . En notant $\mathrm { A } = ( a _ { i k } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant k \leqslant q }$ et $\mathrm { B } = ( b _ { k j } ) _ { 1 \leqslant k \leqslant q , ~ 1 \leqslant j \leqslant p }$ , on a : $\mathrm { A } \times \mathrm { B } = \left( c _ { i j } \right) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ avec 

$$
c _ {i j} = \sum_ {k = 1} ^ {q} a _ {i k} b _ {k j}
$$

pour tous $i \in \{ 1 , \ldots , n \}$ et $j \in \{ 1 , \ldots , p \}$ . La matrice $( \mathbf { A } \times \mathbf { B } ) ^ { T }$ est donc de type $( p , n )$ et $( \dot { \mathbf { A } } \times \mathbf { B } ) ^ { T } = \left( c _ { i j } ^ { \prime } \right) _ { 1 \leqslant i \leqslant p , 1 \leqslant j \leqslant n }$ avec 

$$
c _ {i j} ^ {\prime} = c _ {j i} = \sum_ {k = 1} ^ {q} a _ {j k} b _ {k i}\tag{1}
$$

pour tous $i \in \{ 1 , \ldots , p \}$ e t $j \in \{ 1 , \ldots , n \}$ . L a matrice $\mathsf { B } ^ { T }$ est d e type $( p , q )$ et la matrice $\mathbf { A } ^ { T }$ de type $( q , n )$ . Le nombre de colonnes de $\mathsf { B } ^ { T }$ est égal au nombre de lignes de $\mathbf { A } ^ { T }$ . Le produit $\mathbf { B } ^ { T } \times \mathbf { A } ^ { T }$ a donc un sens. C 'est une matrice de type $( p , n )$ . En notant $\mathrm { B } ^ { T } = ( b _ { i k } ^ { \prime } ) _ { 1 \leqslant i \leqslant p , 1 \leqslant k \leqslant q }$ et $\begin{array} { r } { \mathsf { A } ^ { T } = ( a _ { k j } ^ { \prime } ) _ { 1 \leqslant k \leqslant q , 1 \leqslant j \leqslant n } , } \end{array}$ on a alors :j $\mathrm { B } ^ { T } \times \mathrm { A } ^ { T } = \left( d _ { i j } \right) _ { 1 \leqslant i \leqslant p , 1 \leqslant j \leqslant n }$ avec, pour tous $i \in \{ 1 , \ldots , p \}$ et $j \in \{ 1 , \ldots , n \}$ 

$$
d _ {i j} = \sum_ {k = 1} ^ {q} b _ {i k} ^ {\prime} a _ {k j} ^ {\prime} = \sum_ {k = 1} ^ {q} b _ {k i} a _ {j k}\tag{2}
$$

puisque 

$$
\forall i \in \{1, \dots , p \} \quad \forall k \in \{1, \dots , q \} \quad b _ {i k} ^ {\prime} = b _ {k i},
$$

$$
\forall k \in \{1, \dots , q \} \quad \forall j \in \{1, \dots , n \} \quad a _ {k j} ^ {\prime} = a _ {j k}.
$$

En comparant (1) et (2) , on en déduit quej $d _ { i j } = c _ { i j } ^ { \prime }$ pour tous $i \in \{ 1 , \ldots , p \}$ et $j \in \{ 1 , \ldots , n \}$ . On a ainsi vérifié l'égalité matricielle $\mathbf { B } ^ { T } \times \mathbf { A } ^ { T } = \left( \mathbf { A } \times \mathbf { B } \right) ^ { T }$ . 

D ÉFINITION 1 0 . 1 0 Soit A une matrice carrée<sup>(2)</sup> sur !K. )< On dit que A est une matrice symétrique si $\mathbf { A } ^ { T } = \mathbf { A }$ )< O n dit que A est une matrice antisymétrique s i $\mathbf { A } ^ { T } = - \mathbf { A }$ 

Autrement dit , l a matrice $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est symétrique lorsque 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} a _ {j i} = a _ {i j}.
$$

De même, la matrice $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est antisymétrique lorsque 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} a _ {j i} = - a _ {i j}.
$$

On se convainc facilement (prendre $i = j )$ que les coeficients diagonaux d'une matrice antisymétrique sont nécessairement tous nuls. 

## Exemples

1 . La matrice $\left( \begin{array} { c c c } { { 2 + 3 \mathrm { i } } } & { { 3 } } & { { - \mathrm { i } } } \\ { { 3 } } & { { \sqrt { 2 } } } & { { 1 } } \\ { { - \mathrm { i } } } & { { 1 } } & { { 0 } } \end{array} \right)$ de $\mathrm { M } _ { 3 } ( \mathbb { C } )$ est symêtdque 

2. La matdœ $\left( { \begin{array} { c c c } { 0 } & { 1 - \mathrm { i } } & { 0 } \\ { - 1 + \mathrm { i } } & { 0 } & { - { \sqrt { 3 } } } \\ { 0 } & { { \sqrt { 3 } } } & { 0 } \end{array} } \right)$ de $\mathrm { M } _ { 3 } ( \mathbb { C } )$ est antisymétdque. 

Sous-espaces supplémentaires dans $\mathbf { M } _ { n } ( \mathbb { K } )$ 

Toute matrice carrée peut s 'écrire de manière unique comme la somme d'une matrice symétrique et d'une matrice antisymétrique. En efet , pour toute ma trice M appartenant à $\mathbf { M } _ { n } ( \mathbb { K } )$ ， 

$$
\mathrm{M} = \underbrace {\frac {1}{2} \left(\mathrm{M} + \mathrm{M} ^ {T}\right)} _ {= \mathrm{S}} + \underbrace {\frac {1}{2} \left(\mathrm{M} - \mathrm{M} ^ {T}\right)} _ {= \mathrm{A}}\tag{3}
$$

Comme indiqué sous les accolades, posons $\begin{array} { r } { \mathbf { S } = \frac { 1 } { 2 } \left( \mathbf { M } + \mathbf { M } ^ { T } \right) } \end{array}$ et $\begin{array} { r } { \mathbf { A } = \frac { 1 } { 2 } \left( \mathbf { M } - \mathbf { M } ^ { T } \right) } \end{array}$ La matrice S est symétrique et A est antisymétrique puisque , utilisant les propriétés de la proposition 1 0 . 2 , on a : 

$$
\mathbf {S} ^ {T} = \left(\frac {1}{2} (\mathbf {M} + \mathbf {M} ^ {T})\right) ^ {T} = \frac {1}{2} (\mathbf {M} ^ {T} + (\mathbf {M} ^ {T}) ^ {T}) = \frac {1}{2} (\mathbf {M} ^ {T} + \mathbf {M}) = \mathbf {S},
$$

$$
\mathbf {A} ^ {T} = \left(\frac {1}{2} (\mathbf {M} - \mathbf {M} ^ {T})\right) ^ {T} = \frac {1}{2} (\mathbf {M} ^ {T} - (\mathbf {M} ^ {T}) ^ {T}) = \frac {1}{2} (\mathbf {M} ^ {T} - \mathbf {M}) = - \mathbf {A}.
$$

On a, par exemple, dans $\mathrm { M } _ { 3 } ( \mathbb { R } )$ la décomposition suivante 

$$
\left( \begin{array}{c c c} 2 & - 1 & 2 \\ 3 & 2 & 1 \\ - 1 & 2 & - 1 \end{array} \right) = \left( \begin{array}{c c c} 2 & 1 & \frac {1}{2} \\ 1 & 2 & \frac {3}{2} \\ \frac {1}{2} & \frac {3}{2} & - 1 \end{array} \right) + \left( \begin{array}{c c c} 0 & - 2 & \frac {3}{2} \\ 2 & 0 & - \frac {1}{2} \\ - \frac {3}{2} & \frac {1}{2} & 0 \end{array} \right).
$$

Désignons par $\mathbf { S } _ { n } ( \mathbb { K } )$ (respectivement par $\mathbf { A } _ { n } ( \mathbb { K } ) )$ l'ensemble des matrices symétriques (resp . antisymétriques) d'ordre n à coeficients dans K Ces deux ensembles constituent deux sous-espaces vectoriels du OC-espace $\mathrm { M } _ { n } ( \mathbb { K } )$ (c'est <sub>i</sub>mmédiat en utilisant les propriétés de la transposition) . On vérifie facilement que la seule matrice qui est à la fois symétrique et antisymétrique est la matrice nulle d'ordre n. On a donc : 

$$
\mathrm{S} _ {n} (\mathbb {K}) \cap \mathrm{A} _ {n} (\mathbb {K}) = \{0 _ {n} \}.\tag{4}
$$

Les deux propriétés (3) et (4) sufisent à montrer que les deux sous-espaces $\mathsf { S } _ { n } ( \mathbb { K } )$ et $\mathbf { A } _ { n } ( \mathbb { K } )$ sont supplémentaires dans $\mathrm { M } _ { n } ( \mathbb { K } )$ , ce que l'on note : 

$$
\mathrm{S} _ {n} (\mathbb {K}) \oplus \mathrm{A} _ {n} (\mathbb {K}) = \mathrm{M} _ {n} (\mathbb {K}).
$$

## 10.1.4 Cas particulier des matrices carrées

Intéressons-nous à présent à l'ensemble des matrices carrées . 

## Structure d'anneau su $\mathrm { M } _ { n } ( \mathbb { K } )$

Vérifions que $\mathrm { M } _ { n } ( \mathbb { K } )$ , l'ensemble des matrices carrées d'ordre $n ,$ muni de l'addition et de la multiplication possède une structure d'anneau. D 'après ce que nous avons dit pour $\mathrm { M } _ { n , p } ( \mathbb { K } )$ (voir la remarque page 419) , $\mathrm { M } _ { n } ( \mathbb { K } )$ muni de l'addition est un groupe commutatif. Contrairement au cas des matrices rectangulaires de type $( n , p )$ pour lesquelles la multiplication n 'est pas définie si $n \neq p ,$ , la multiplication de deux matrices carrées du même ordre est toujours définie. Le produit de deux matrices carrées d'ordre n étant encore une matrice carré d'ordre $n ,$ la multiplication définit une seconde loi de composition interne sur $\mathrm { M } _ { n } ( \mathbb { K } )$ . De plus , on vérifie les points suivants. 

- La multiplication est distributive par rapport à l'addition : pour tous A , B , C appartenant à $\mathrm { M } _ { n } ( \mathbb { K } )$ , 

$$
\mathrm{A} \times (\mathrm{B} + \mathrm{C}) = \mathrm{A} \times \mathrm{B} + \mathrm{A} \times \mathrm{C} \quad \text {et} \quad (\mathrm{B} + \mathrm{C}) \times \mathrm{A} = \mathrm{B} \times \mathrm{A} + \mathrm{C} \times \mathrm{A}.
$$

- La multiplication est associative : pour tous A, B , C appartenant à $\mathrm { M } _ { n } ( \mathbb { K } )$ 

$$
\mathrm{A} \times (\mathrm{B} \times \mathrm{C}) = (\mathrm{A} \times \mathrm{B}) \times \mathrm{C}.
$$

- La matrice $\mathrm { I } _ { n }$ est l 'élément neutre pour l a multiplication : 

$$
\forall \mathrm{A} \in \mathrm{M} _ {n} (\mathbb {K}) \quad \mathrm{I} _ {n} \times \mathrm{A} = \mathrm{A} \times \mathrm{I} _ {n} = \mathrm{A}.
$$

Contrairement à l'addition, la multiplication de deux matrices carrées $\mathrm { n ^ { \prime } e s t }$ pas commutative pour $n \geqslant 2 .$ . Par exemple, considérons les deux matrices 

$$
\mathrm{A} = \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right) \quad \text {et} \quad \mathrm{B} = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right).
$$

On vérifie facilement que $\mathbf { A } \times \mathbf { B } \neq \mathbf { B } \times \mathbf { A }$ 

$$
\left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right) \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) = \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right) \neq \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right) = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right).
$$

L'ensemble structuré= $( \mathrm { M } _ { n } ( \mathbb { K } ) , + , \times )$ n'est donc pas un anneau commutatif (sauf si $n = 1 )$ . On veillera donc manipuler le produit matriciel avec précaution Bien sûr, le fait que la multiplication dans;: $\mathbf { M } _ { n } ( \mathbb { K } )$ ne soit pas commutative lorsque $n \geqslant 2$ n'exclut pas l'existence de matrices qui permutent entre elles. Par exemple, une matrice-scalaire permute avec n'importe quelle matrice carrée du même ordre. Autrement dit, 

$$
\forall \lambda \in \mathbb {K} \quad \forall \mathrm{A} \in \mathrm{M} _ {n} (\mathbb {K}) \quad (\lambda \cdot \mathrm{I} _ {n}) \times \mathrm{A} = \mathrm{A} \times (\lambda \cdot \mathrm{I} _ {n}).
$$

De plus, lorsque $n \geqslant 2$ , le produit de deux matrices peut être nul sans que l'une des deux matrices soit nulle. Par exemple, 

$$
\left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right) \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right) = \left( \begin{array}{c c} 0 & 0 \\ 0 & 0 \end{array} \right).
$$

Ainsi, lorsque $n \geqslant 2$ , l'anneau $( \mathrm { M } _ { n } ( \mathbb { K } ) , + , \times )$ possède des diviseurs de zéro. Ce n 'est donc pas un anneau intègre. 

Puissance k-ième d'une matrice 

Pour toute matrice $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ , on pose $\mathbf { A } ^ { 0 } = \mathbf { I } _ { n }$ et 

$$
\forall k \in \mathbb {N} ^ {*} \quad \mathrm{A} ^ {k} \stackrel {{n o t.}} {{=}} \overbrace {\mathrm{A} \times \mathrm{A} \times \dots \times \mathrm{A}} ^ {k \text {   fois }}.
$$

La matrice $\mathbf { A } ^ { k }$ s'appelle A. On vérifie facilement les troisà propriétés suivantes (il sufit de revenir la définition de la puissance k-ième d'une matrice. La démonstration est laissée en exercice) . 

P ROPOSITION Soit A une matrice carrée à coeficients dans 

$$
\mathbf {X} \forall k \in \mathbb {N} \quad \forall k ^ {\prime} \in \mathbb {N} \quad A ^ {k} \times A ^ {k ^ {\prime}} = A ^ {k + k ^ {\prime}};
$$

$$
\mathbf {x} \forall k \in \mathbb {N} \quad \forall k ^ {\prime} \in \mathbb {N} \quad \left(\mathrm{A} ^ {k}\right) ^ {k ^ {\prime}} = \mathrm{A} ^ {k \times k ^ {\prime}};
$$

$$
\mathbf {x} \forall \alpha \in \mathbb {K} \quad \forall k \in \mathbb {N} \quad (\alpha \cdot \mathrm{A}) ^ {k} = \alpha^ {k} \cdot \mathrm{A} ^ {k}.
$$

Il est noter qu'en général , lorsque la matrice A est d 'ordre n avec $n \geqslant 2 ,$ il $\mathbf { n } ^ { \prime } \mathbf { y }$ a pas de lien immédiat entre les coeficients de $\mathsf { A } ^ { k }$ et ceux de A (sauf pour $k = 1$ bien sûr) . Ainsi, les coeficients de $\mathsf { A } ^ { k }$ ne s'obtiennent pas en élevant à la puissance k les coeficients de A . C 'est pourtant ce qui se produit pour lesk, matrices diagonales. En efet , on vérifie, par récurrence sur l'entier naturel= $k ,$ que si $\mathrm { A } = \operatorname { d i a g } \left( a _ { 1 1 } , a _ { 2 2 } , \dotsc , a _ { n n } \right)$ alors, pour tout $k \in \mathbb { N } .$ 

$$
\mathrm{A} ^ {k} = \operatorname{diag} \left(a _ {1 1} ^ {k}, a _ {2 2} ^ {k}, \dots , a _ {n n} ^ {k}\right).
$$

Si A et B désignent deux matrices carrées du même ordre, alors, a priori, les matrices $( \mathrm { A } \times \mathrm { B } ) ^ { 2 }$ et $\mathrm { A } ^ { 2 } \times \mathrm { B } ^ { 2 }$ ne sont pas égales. En efet, 

$$
(\mathbf {A} \times \mathbf {B}) ^ {2} = (\mathbf {A} \times \mathbf {B}) \times (\mathbf {A} \times \mathbf {B}).
$$

L a multiplication n'étant pas commutative, $( \mathbf { A } \times \mathbf { B } ) \times ( \mathbf { A } \times \mathbf { B } )$ n 'est pas obligatoirement égal à $\mathbb { A } ^ { 2 } \times \mathbb { B } ^ { 2 }$ . Plus généralement , pour tout entier $k \geqslant 2 ,$ $( \mathbf { A } \times \mathbf { \bar { B } } ) ^ { k }$ n'est pas obligatoirement égal à $\mathsf { A } ^ { k } \times \mathsf { B } ^ { k }$ . E n revanche, i l est clair que si le produit des deux matrices A et B commute, c'est-à-dire si $\mathbf { A } \times \mathbf { B } = \mathbf { B } \times \mathbf { A }$ , alors $( \mathbf { A } \times \mathbf { B } ) ^ { 2 } = \mathbf { A } ^ { 2 } \times \mathbf { B } ^ { 2 }$ , ou, plus généralement, $( \mathbf { A } \times \mathbf { B } ) ^ { k } = \mathbf { A } ^ { k } \times \mathbf { B } ^ { k }$ pour tout entier k. 

## Matrice nilpotente

La définition suivante est cohérente avec celle donnée pour une application linéaire (voir la définition 9.3, page 376) . 

D ÉFINITION 1 0 . 1 1 Une matrice carrée A d 'ordre n est nilpotente s 'il existe un entier naturel non nul k tel que $\mathrm { A } ^ { k } = 0$ . L 'indice de nilpotence de la matrice A e.st l 'entier non nul p défini par 

$$
p \stackrel {{d e f.}} {{=}} \min \left\{k \in \mathbb {N} ^ {*} \mid A ^ {k} = 0 \right\}.
$$

Par exemple, la matrice A définie ci-dessous est nilpotente et son indice de nilpotence est 3 car 

$$
A = \left( \begin{array}{r r r} 2 & 1 & 0 \\ - 3 & - 1 & 1 \\ 1 & 0 & - 1 \end{array} \right), A ^ {2} = \left( \begin{array}{r r r} 1 & 1 & 1 \\ - 2 & - 2 & - 2 \\ 1 & 1 & 1 \end{array} \right) \text {et} A ^ {3} = \left( \begin{array}{r r r} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right).
$$

Formule du binôme de Newton dans $( \mathrm { M } _ { n } ( \mathbb { K } ) , + , \times )$ 

Considérons deux matrices carrées A et B , toutes les deux d'ordre n. Commen-çons par développer l 'expression $\left( \mathrm { A } + \mathrm { B } \right) ^ { 2 }$ . On a : 

$$
(\mathrm{A} + \mathrm{B}) ^ {2} = (\mathrm{A} + \mathrm{B}) \times (\mathrm{A} + \mathrm{B}) = \mathrm{A} ^ {2} + \mathrm{AB} + \mathrm{BA} + \mathrm{B} ^ {2}.
$$

Si on suppose que les matrices A et B commutent alors 

$$
\left(\mathrm{A} + \mathrm{B}\right) ^ {2} = \mathrm{A} ^ {2} + 2 \mathrm{AB} + \mathrm{B} ^ {2}.
$$

Poursuivons en développant l'expression $\left( \mathbf { A } + \mathbf { B } \right) ^ { 3 } . \mathrm { ~ O n ~ a ~ }$ 

$$
\begin{array}{r c l} \left(\mathrm{A} + \mathrm{B}\right) ^ {3} & = & \left(\mathrm{A} + \mathrm{B}\right) \times \left(\mathrm{A} + \mathrm{B}\right) ^ {2} \\ & = & \left(\mathrm{A} + \mathrm{B}\right) \times \left(\mathrm{A} ^ {2} + \mathrm{AB} + \mathrm{BA} + \mathrm{B} ^ {2}\right) \\ & = & \mathrm{A} ^ {3} + \mathrm{A} ^ {2} \mathrm{B} + \mathrm{ABA} + \mathrm{AB} ^ {2} + \mathrm{BA} ^ {2} + \mathrm{BAB} + \mathrm{B} ^ {2} \mathrm{A} + \mathrm{B} ^ {3}. \end{array}
$$

Si on suppose que les matrices A et B commutent alors 

$$
(\mathrm{A} + \mathrm{B}) ^ {3} = \mathrm{A} ^ {3} + 3 \mathrm{A} ^ {2} \mathrm{B} + 3 \mathrm{AB} ^ {2} + \mathrm{B} ^ {3}.
$$

Plus généralement, on a le résultat suivant qui se démontre par récurrence sur le même principe (voir la démonstration de la proposition <sub>2 . 1 2 ,</sub> page 77) . 

PROPOSITION (Formule du binôme de Newton) Soient A, B deux matrices du même ordre. Si $\mathrm { A B } = \mathrm { B A }$ alors, pour tout $m \in \mathbb { N } _ { i }$ 

$$
\left(\mathrm{A} + \mathrm{B}\right) ^ {m} = \sum_ {k = 0} ^ {m} {\binom {m} {k}} \mathrm{A} ^ {k} \mathrm{B} ^ {m - k}
$$

où, pour tout $k \in \{ 0 , \ldots , m \}$ , le coeficient binomial est défini par 

$$
\binom {m} {k} \stackrel {{d e f.}} {{=}} \frac {m !}{(m - k) !   k !}.
$$

Comme l'illustre l'exercice suivant , la formule du binôme de Newton peut s'avé- rer utile pour calculer les puissances d'une matrice $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { K } )$ dés lors que celle-ci s 'écrit sous la forme suivante : 

$$
\mathbf {A} = \boldsymbol {\alpha} \cdot \mathbf {I} _ {n} + \boldsymbol {\beta} \cdot \mathbf {B}
$$

avec $( \alpha , \beta ) \in \mathbb { K } ^ { 2 }$ , où les puissances de la matrice B s 'obtiennent facilement (paa, exemple, <sub>B</sub> est nilpotente) , puisque pour tous $\alpha , \beta$ appartenant à OC, 

$$
\left(\alpha \cdot \mathrm{I} _ {n}\right) \times (\beta \cdot \mathrm{B}) = (\beta \cdot \mathrm{B}) \times (\alpha \cdot \mathrm{I} _ {n}).
$$

EXERCICE Soient $\begin{array} { r } { \mathrm { A } = \left( \begin{array} { l l l } { 1 } & { 0 } & { 0 } \\ { a } & { 1 } & { 0 } \\ { c } & { b } & { 1 } \end{array} \right) \in \mathrm { M } _ { 3 } ( \mathbb { C } ) \ \mathrm { e t \ B } = \mathrm { A } - \mathrm { I } . } \end{array}$ 

1 - Calculer $\mathrm { B } , \mathrm { B } ^ { 2 } , \mathrm { B } ^ { 3 }$ . En déduire l'expression de $\mathsf { A } ^ { n }$ pour tout1 . $n \in \mathbb { N } .$ 

2 - Montrer que $\mathsf { A } ^ { 3 }$ est combinaison linéaire de $\textstyle \mathbf { A } ^ { 2 } , \mathbf { A }$ et 

3 - En déduire que $\mathsf { A } ^ { n }$ est combinaison linéaire de ${ \mathrm { A } } ^ { n - 1 } , { \mathrm { A } } ^ { n - 2 } , { \mathrm { A } } ^ { n - 3 }$ si $n \geqslant 3$ 

## 10.2 Matrices et applications linéaires

## 10.2.1 Matrice associée une application linéaire

Soient $E , F$ deux OC-espaces vectoriels et $\varphi$ une application linéaire de $E$ dans $F .$ On suppose que $\dim _ { \mathbb { K } } ( E ) = p$ et $\dim _ { \mathbb { K } } ( F ) = n$ . Munissons l'espace E d'une base $B _ { E } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { p } )$ et l'espace $F$ d'une base $B _ { F } = ( f _ { 1 } , f _ { 2 } , . . . , f _ { n } )$ 

Puisque la base $\boldsymbol { B } _ { E }$ (respectivement ${ \ v B } _ { { \ / F } } )$ est constituée de vecteurs appartenan à l'espace de départ $E$ (resp. l'espace d'arrivée $F )$ , on la qualifie parfois de base de départ (resp . base d'arrivée) . Décomposons chacun des vecteurs $\varphi ( e _ { 1 } )$ $\varphi ( e _ { 2 } ) , \ldots , \varphi ( e _ { p } )$ de $F$ dans la base d'arrivée $B _ { F }$ . Pour j variant de 1 à p , on désigne par $a _ { 1 j } , a _ { 2 j } , . . . , a _ { n j }$ les coordonnées du vecteur $\varphi ( e _ { j } )$ dans la base $\boldsymbol { B _ { F } }$ , autrement dit : 

$$
\left\{ \begin{array}{r c l} \varphi (\boldsymbol {e} _ {1}) & = & a _ {1 1} \boldsymbol {f} _ {1} + a _ {2 1} \boldsymbol {f} _ {2} + \ldots + a _ {n 1} \boldsymbol {f} _ {n} \\ \varphi (\boldsymbol {e} _ {2}) & = & a _ {1 2} \boldsymbol {f} _ {1} + a _ {2 2} \boldsymbol {f} _ {2} + \ldots + a _ {n 2} \boldsymbol {f} _ {n} \\ \vdots & & \\ \varphi (\boldsymbol {e} _ {p}) & = & a _ {1 p} \boldsymbol {f} _ {1} + a _ {2 p} \boldsymbol {f} _ {2} + \ldots + a _ {n p} \boldsymbol {f} _ {n} \end{array} \right.
$$

On rappelle qu 'une application linéaire est entièrement déterminée dès que l'on connaît les images des vecteurs d 'une base. Il apparaît ainsi judicieux de regrouper chacun des vecteurs $\varphi ( e _ { 1 } ) , \varphi ( e _ { 2 } ) , \ldots , \varphi ( e _ { p } )$ (ou plutôt leurs coordonnées dans la base $\boldsymbol { B } _ { F } )$ dans un même tableau, ce dernier caractérisant complètement l'application linéaire $\varphi .$ 

Cela nous conduit à la définition suivante. 

DÉFINITION 10.12 Soient E un K-espace vectoriel de dimension p muni d'une base $\mathcal{B}_E$ , F un K-espace vectoriel de dimension n muni d'une base $\mathcal{B}_F$ et $\varphi$ une application linéaire de E dans F.

✗ On appelle matrice associée à $\varphi$ relativement à $\mathcal{B}_E$ et $\mathcal{B}_F$ la matrice de type (n,p) sur K dont la j-ième colonne est constituée par les coordonnées de l'image par $\varphi$ du j-ième vecteur de la base de départ $\mathcal{B}_E$ par rapport à la base d'arrivée $\mathcal{B}_F$ . On la note: $\mathrm{Mat}_{\mathcal{B}_E,\mathcal{B}_F}(\varphi)$ ou $\mathrm{Mat}(\varphi,\mathcal{B}_E,\mathcal{B}_F)$ et on dit que la matrice $\mathrm{Mat}_{\mathcal{B}_E,\mathcal{B}_F}(\varphi)$ représente $\varphi$ dans les bases $\mathcal{B}_E,\mathcal{B}_F$ .

✗ En particulier, lorsque $E = F$ on peut choisir $\mathcal{B}_E = \mathcal{B}_F \stackrel{\text{not.}}{=} \mathcal{B}$ . Soit $\varphi$ un endomorphisme de E. On appelle matrice associée à $\varphi$ relativement à $\mathcal{B}$ la matrice $\mathrm{Mat}_{\mathcal{B},\mathcal{B}}(f)$ . On la note plus simplement $\mathrm{Mat}_{\mathcal{B}}(\varphi)$ ou $\mathrm{Mat}(\varphi,\mathcal{B})$ . 

Avec les notations utilisées, on a de façon symbolique : 

$$
\mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \stackrel {{d e f.}} {{=}} \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right) \begin{array}{c} \boldsymbol {f} _ {1} \\ \boldsymbol {f} _ {2} \\ \vdots \\ \boldsymbol {f} _ {n} \end{array} .
$$

Remarque Pour signifier que la représentation matricielle d'une application linéaire $\varphi$ de $E$ dans $F$ s'efectue par rapport aux deux bases $B _ { E }$ et $B _ { F }$ , nous avons convenu de noter en indice ces deux bases dans $\ll \mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi ) \ \gg$ . Il est à remarquer l'ordre des deux bases dans cette notation. La première base désigne toujours la base de départ (ici ${ \ v { u } } _ { B _ { E } } )$ et la seconde toujours la base d 'arrivée (ici $\scriptstyle { { \cal B } _ { F } } )$ . Il faut touj ours respecter cet ordre. On pourra retenir le schéma suivant : 

$$
\begin{array}{c} \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \\ (E, \mathcal {B} _ {E}) \xrightarrow {} (F, \mathcal {B} _ {F}). \end{array}
$$

En revanche, lorsqu'on note « $\mathrm { M a t } _ { { B _ { E } } , { B _ { F } } } ( \varphi ) \ \in \ \mathrm { M } _ { n , p } ( \mathbb { K } ) \ \gg$ , l'ordre des deux indices n et p dans $\ L \ll \mathrm { ~ M ~ } _ { n , p } ( \mathbb { K } ) \ \ L \rangle$ » est inversé par rapport à l 'ordre des deux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ dans $\ll \mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi ) \rrangle$ . Le premier indice (ici n) correspond à la dimension de l'espace d'arrivée (ici F) et le second (ici p) à la dimension de l'espace de départ (ici E) . Cette notation est , certes , malheureuse mais il s'agit de la notation usuelle. 

## Exemples

1 . Soient E un OC-espace vectoriel de dimension 2 muni de la base $\boldsymbol { B } _ { E } = ( e _ { 1 } , e _ { 2 } )$ et $F$ un OC-espace vectoriel de dimension 3 muni de la base<p $\pmb { { \cal B } } _ { F } = ( \pmb { { f } } _ { 1 } , \pmb { { f } } _ { 2 } , \pmb { { f } } _ { 3 } )$ Soit $\varphi$ une application linéaire d e $E$ dans $F$ définie par son action sur les deux vecteurs de la base $\boldsymbol { B } _ { E }$ 

$$
\varphi \left(\boldsymbol {e} _ {1}\right) = 2 \boldsymbol {f} _ {1} + 3 \boldsymbol {f} _ {2} - \boldsymbol {f} _ {3}, \quad \varphi \left(\boldsymbol {e} _ {2}\right) = \boldsymbol {f} _ {1} - \boldsymbol {f} _ {2} + 4 \boldsymbol {f} _ {3}.
$$

La matrice associée à relativement aux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ est une matrice $3 \times 2$ et on note $\mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi ) \in \mathrm { M } _ { 3 , 2 } ( \mathbb { K } )$ . Elle s 'écrit : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) = \left( \begin{array}{c c} 2 & 1 \\ 3 & - 1 \\ - 1 & 4 \end{array} \right) \begin{array}{c} \boldsymbol {f} _ {1} \\ \boldsymbol {f} _ {2} \\ \boldsymbol {f} _ {3} \end{array} .
$$

Inversons à présent l'ordre des vecteurs de la base $\boldsymbol { B } _ { E }$ de l'espace de départ. On obtient la nouvelle base $\mathcal { C } _ { E } = ( e _ { 2 } , e _ { 1 } )$ . Rappelons que l'ordre des vecteurs a une importance dans la définition d'une famille. Les deux bases $\boldsymbol { B } _ { E }$ et $\mathcal { C } _ { E }$ bien qu'appartenant au même espace vectoriel, sont donc distinctes. De même, inversons l'ordre des vecteurs de la base $\boldsymbol { B } _ { F }$ de l'espace d'arrivée. On obtient la nouvelle base $\mathcal { C } _ { F } = ( f _ { 3 } , f _ { 2 } , f _ { 1 } )$ . Écrivons alors la matrice associée à $\varphi$ relativement à ces deux nouvelles bases. C 'est bien sûr encore une matrice $3 \times 2 .$ Elle s 'écrit : 

$$
\operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {C} _ {F}} (\varphi) = \left( \begin{array}{c c} \varphi (\boldsymbol {e} _ {2}) & \varphi (\boldsymbol {e} _ {1}) \\ 4 & - 1 \\ - 1 & 3 \\ 1 & 2 \end{array} \right) \begin{array}{c} \boldsymbol {f} _ {3} \\ \boldsymbol {f} _ {2} \\ \boldsymbol {f} _ {1} \end{array} .
$$

2. Dans le OC-espace vectoriel $\mathbb { K } _ { n } [ X ]$ de dimension $n + 1$ , muni de sa base canonique $\tilde { B } _ { \mathbb { K } _ { n } [ X ] } = ( 1 , X , X ^ { 2 } , . . . , \bar { X } ^ { n } )$ , on considère l'endomorphisme $\varphi$ de $\mathbb { K } _ { n } [ X ]$ qui au polynôme $P$ associe son polynôme dérivé $P ^ { \prime }$ . La matrice associée à cp relativement à ${ \cal B } _ { \mathbb { K } _ { n } \left[ X \right] }$ est une matrice carrée d'ordre $n + 1$ et on note Ma $\mathsf { \Gamma } _ { \mathsf { \Gamma } } ( \varphi , B _ { \mathbb { K } _ { n } \left[ X \right] } ) \in \mathbb { M } _ { n + 1 } \mathrm { \ddot { ( } \mathbb { K } ) }$ . On a : 

$$
\left\{ \begin{array}{r c l r c l} \varphi (1) & = & (1) ^ {\prime} & = & 0, \\ \varphi (X) & = & (X) ^ {\prime} & = & 1, \\ \varphi (X ^ {2}) & = & (X ^ {2}) ^ {\prime} & = & 2 X, \\ & \vdots & & \\ \varphi (X ^ {n}) & = & (X ^ {n}) ^ {\prime} & = & n X ^ {n - 1}. \end{array} \right.
$$

On en déduit : 

$$
\operatorname{Mat} (\varphi , \mathcal {B} _ {\mathbb {K} _ {n} [ X ]}) = \begin{array}{l l} & \varphi (1)   \varphi (X)   \varphi (X ^ {2})   \ldots   \varphi (X ^ {n}) \\ & \left( \begin{array}{c c c c c} 0 & 1 & 0 & \dots & 0 \\ 0 & 0 & 2 & & \vdots \\ \vdots & & \ddots & \ddots & 0 \\ 0 & & 0 & 0 & n \\ 0 & & 0 & 0 & 0 \end{array} \right)   \begin{array}{l} 1 \\ X \\ \vdots \\ X ^ {n - 1} \\ X ^ {n} \end{array} \end{array}
$$

Comme l 'illustre l'exercice 2 ci-après , la représentation matricielle d 'un endomorphisme dépend non seulement du choix, mais aussi de l'ordre des deux bases de départ et d'arrivée. 

EXERCICE 2 Soit f l'endomorphisme de $\mathbb { R } ^ { 3 }$ qui au vecteur $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe le vecteur $\left( { { y } _ { 1 } } , { { y } _ { 2 } } , { { y } _ { 3 } } \right)$ où 

$$
\left\{ \begin{array}{r c l} y _ {1} & = & 2 x _ {1} + x _ {2} + x _ {3} \\ y _ {2} & = & x _ {1} + 2 x _ {2} + x _ {3} \\ y _ {3} & = & x _ {1} + x _ {2} + 2 x _ {3} \end{array} \right..
$$

On considère dans ${ \mathbb R } ^ { 3 }$ les deux bases $\boldsymbol { \mathcal { B } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ et $\mathcal { C } = ( u _ { 1 } , u _ { 2 } , u _ { 3 } )$ avec 

$$
\boldsymbol {e} _ {1} = (1, 0, 0), \quad \boldsymbol {e} _ {2} = (0, 1, 0), \quad \boldsymbol {e} _ {3} = (0, 0, 1),
$$

$$
\boldsymbol {u} _ {1} = (1, 0, - 1), \quad \boldsymbol {u} _ {2} = (1, - 1, 0), \quad \boldsymbol {u} _ {3} = (1, 1, 1).
$$

Expliciter les matrices $\operatorname { M a t } _ { B } ( f )$ $\operatorname { M a t } _ { C } ( f )$ , $\operatorname { M a t } s _ { , c } ( f )$ et $\operatorname { M a t } c , s ( f )$ 

## Remarques

1 . Soit E un OC-espace vectoriel de dimension n. On vérifie (c'est immédiat) que la matrice associée à l'application identité relativement à n 'importe quelle base= de E est la matrice identité d'ordre n. Autrement dit , $\mathrm { M a t } _ { B } ( \mathrm { i d } _ { E } ) = \mathrm { I } _ { n }$ pour toute base B de E. 

2. Soient E un OC-espace vectoriel de dimension n muni d'une base $_ B$ et $\varphi$ un <sup>e</sup>ndomorphisme de E. Si, relativement à $B ,$ la matrice représentative de $\varphi$ est <sup>tr</sup>iangulaire supérieure, alors, relativement à la base C obtenue $\grave { \mathbf { a } } ,$ partir de B en inversant l 'ordre des vecteurs, la matrice représentative de $\varphi$ est triangulaire inférieure. Par exemple, avec $n = 4 ,$ si 

$$
\operatorname{Mat} _ {\mathcal {B}} (\varphi) = \left( \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & t _ {1 3} & t _ {1 4} \\ 0 & t _ {2 2} & t _ {2 3} & t _ {2 4} \\ 0 & 0 & t _ {3 3} & t _ {3 4} \\ 0 & 0 & 0 & t _ {4 4} \end{array} \right)
$$

avec $\pmb { | 3 = ( e _ { 1 } , e _ { 2 } , e _ { 3 } , e _ { 4 } ) }$ , alors 

$$
\operatorname{Mat} _ {\mathcal {C}} (\varphi) = \left( \begin{array}{c c c c} t _ {4 4} & 0 & 0 & 0 \\ t _ {3 4} & t _ {3 3} & 0 & 0 \\ t _ {2 4} & t _ {2 3} & t _ {2 2} & 0 \\ t _ {1 4} & t _ {1 3} & t _ {1 2} & t _ {1 1} \end{array} \right)
$$

avec $\mathcal { C } = ( e _ { 4 } , e _ { 3 } , e _ { 2 } , e _ { 1 } )$ 

## Matrices associées des projections et symétries vectorielles

Soient E un OC-espace vectoriel et F, G deux sous-espaces supplémentaires dans E, ${ \mathrm { c } } ^ { * } { \mathrm { e s t - a - d i r e } } : E = F \oplus G .$ . Supposons l'espace E de dimension finie et notons n = dim!K ( E) . Les deux sous-espaces $F$ et G sont nécessairement de dimensions finies. Notons $r = \dim _ { \mathbb { K } } ( F )$ d'où dim $\mathbb { \alpha } ( G ) = n - r$ . SoientG. $\pmb { \mathcal { B } } _ { F } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \dots , \pmb { u } _ { r } )$ une base de $F$ et $\pmb { \mathcal { B } } _ { G } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { n - r } )$ une base de $G .$ Il est clair que la famille $\mathcal { B } _ { E } = \left( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , . . . , \pmb { u } _ { r } , \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , . . . , \pmb { v } _ { n - r } \right)$ constitue une base de E. Elle est dite adaptée à la décomposition $E = F \oplus G$ 

- Désignons par p la projection vectorielle sur F parallèlement à G. La trice P associée à p relativement à la base $\scriptstyle B _ { E }$ ainsi construite s'écrit : 

$$
P = \left( \begin{array}{c c} I _ {r} & 0 _ {r, n - r} \\ \hline 0 _ {n - r, r} & 0 _ {n - r, n - r} \end{array} \right).
$$

On a en efet d'une part, pour tout $k \in \{ 1 , 2 , . . . , r \} , p ( \boldsymbol { u } _ { k } ) = \boldsymbol { u } _ { k }$ puisque= ${ \pmb u } _ { k } \in { \cal F } =$ Im ${ \boldsymbol { p } } ,$ et d'autre part, pour tout $k \in \{ 1 , 2 , \ldots , n - r \} , p ( \pmb { v } _ { k } ) = \pmb { 0 } _ { E }$ puisque ${ \pmb v } _ { k } \in G = \mathrm { K e r } p$ (voir au chapitre 9 , page 383) 

- Si s désigne la symétrie vectorielle par rapport à F parallèlement à G alors la matrice S associée à s relativement à $\scriptstyle B _ { E }$ s'écrit : 

$$
\mathrm{S} = \left( \begin{array}{c c} \mathrm{I} _ {r} & 0 _ {r, n - r} \\ \hline 0 _ {n - r, r} & - \mathrm{I} _ {n - r} \end{array} \right).
$$

En efet, pour tout $k \in \{ 1 , 2 , \ldots , r \} , s ( \boldsymbol { u } _ { k } ) = \boldsymbol { u } _ { k }$ puisque $\begin{array} { r } { { \mathbf { \em u } } _ { k } \in { \cal F } = \operatorname { I n v } s , } \end{array}$ et d'autre part , pour tout $k \ \in \ \{ 1 , 2 , \ldots , n - r \} , \ s ( \pmb { v } _ { k } ) \ = \ - \pmb { v } _ { k }$ puisque ${ \pmb v } _ { k } \in G = \mathrm { O p p } s$ (voir au chapitre 9, page 384) . 

## 10.2.2 <sup>É</sup>criture matricielle d'une égalité vectorielle

L'intérêt de connaître la matrice associée à une application linéaire $\varphi$ (relativement à deux bases $\scriptstyle B _ { E }$ et ${ \ v B } _ { { \ / F } } )$ est de pouvoir réécrire une égalité vectorielle de la forme ${ \pmb y } = \varphi ( { \pmb x } )$ sous la <sup>f</sup>orme d'une égalité matricielle . $\mathrm { C } '$ 'est ce que nous allons voir dans ce paragraphe. Considérons la matrice $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ associée à l'application linéaire !3F $\varphi$ relativement aux bases ${ \pmb { { \cal B } } } _ { E } = ( { \pmb { e } } _ { j } ) _ { 1 \leqslant j \leqslant p }$ et ${ \pmb { { \cal B } } } _ { F } = ( { \pmb { { f } } } _ { i } ) _ { 1 \leqslant i \leqslant n }$ · Décomposons le vecteur x de $E$ dans $\boldsymbol { B } _ { E }$ : 

$$
\pmb {x} = \sum_ {j = 1} ^ {p} x _ {j} \pmb {e} _ {j}.
$$

Décomposons à présent son image y par $\varphi$ (c'est un vecteur de F) dans $B _ { F }$ : 

$$
\boldsymbol {y} = \sum_ {i = 1} ^ {n} y _ {i} \boldsymbol {f} _ {i}\tag{5}
$$

et cherchons à exprimer chacune des coordonnéesx1 , x2 , $y _ { 1 } , y _ { 2 } , \ldots , y _ { n }$ du vecteur y en fonction des coordonnées $x _ { 1 } , x _ { 2 } , \dotsc , x _ { p }$ du vecteur x. Pour cela, commençons par calculer $\varphi ( { \pmb x } )$ . Utilisant la linéarité de $\varphi ,$ on a : 

$$
\varphi (\boldsymbol {x}) = \varphi \left(\sum_ {j = 1} ^ {p} x _ {j} \boldsymbol {e} _ {j}\right) = \sum_ {j = 1} ^ {p} x _ {j} \varphi (\boldsymbol {e} _ {j}) = \sum_ {j = 1} ^ {p} \left[ x _ {j} \left(\sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {f} _ {i}\right) \right]
$$

puisque $\varphi \left( { { e _ { j } } } \right) = \sum _ { i = 1 } ^ { n } { { a _ { i j } } { f _ { i } } }$ pour $j = 1 , 2 , \ldots , p . \mathrm { O r } ,$ 

$$
\begin{array}{r c l} \sum_ {j = 1} ^ {p} \Big [ x _ {j} \Big (\sum_ {i = 1} ^ {n} a _ {i j} f _ {i} \Big) \Big ] & = & \sum_ {j = 1} ^ {p} \Big [ \sum_ {i = 1} ^ {n} x _ {j} a _ {i j} f _ {i} \Big ] \\ & = & \sum_ {i = 1} ^ {n} \Big [ \sum_ {j = 1} ^ {p} x _ {j} a _ {i j} f _ {i} \Big ] = \sum_ {i = 1} ^ {n} \Big [ \Big (\sum_ {j = 1} ^ {p} a _ {i j} x _ {j} \Big) f _ {i} \Big ] \end{array}
$$

où on $\mathbf { a } ,$ dans un premier temps , fait passer le scalaire $x _ { j }$ à l'intérieur de la deuxième somme (puisqu 'il ne dépend pas de l'indice $i )$ , interverti dans un second temps les deux sommes, et enfin fait sortir le vecteur $\pmb { f } _ { i }$ de la deuxième somme (puisqu'il ne dépend pas de l'indice $j )$ . On a donc obtenu : 

$$
\varphi (\boldsymbol {x}) = \sum_ {i = 1} ^ {n} \left[ \left(\sum_ {j = 1} ^ {p} a _ {i j} x _ {j}\right) \boldsymbol {f} _ {i} \right].\tag{6}
$$

De (5) et (6) il vient l ' égalité : 

$$
\sum_ {i = 1} ^ {n} y _ {i} \boldsymbol {f} _ {i} = \sum_ {i = 1} ^ {n} \left[ \left(\sum_ {j = 1} ^ {p} a _ {i j} x _ {j}\right) \boldsymbol {f} _ {i} \right].
$$

Par identification des coordonnées (la décomposition d'un vecteur dans une base étant unique) , on obtient : 

$$
\forall i \in \{1, 2, \dots , n \} y _ {i} = \sum_ {j = 1} ^ {p} a _ {i j} x _ {j},
$$

c'est-à-dire : 

$$
\left\{ \begin{array}{r c l} y _ {1} & = & a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 p} x _ {p} \\ y _ {2} & = & a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \ldots + a _ {2 p} x _ {p} \\ & \vdots \\ y _ {n} & = & a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + a _ {n p} x _ {p} \end{array} \right.
$$

Ces relations se nomment équations (ou représentation analytique) de $\varphi$ relativement à $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ . Regroupons-les sous une forme matricielle plus compacte Introduisons pour cela les deux matrices-colonnes X et Y 

- La matrice-colonne X est constituée des coordonnées $x _ { 1 } , x _ { 2 } , . . . , x _ { p }$ du vecteur x dans la base $\boldsymbol { B } _ { E }$ . On la note ainsi parfois $\mathrm { M a t } _ { B _ { E } } ( { \pmb x } )$ ou $\mathrm { M a t } ( { \pmb x } , { \pmb B } _ { E } )$ L a matrice-colonne X appartient à $\mathrm { M } _ { p , 1 } ( \mathbb { K } )$ 

- La matrice-colonne Y est constituée des coordonnées $y _ { 1 } , \ y _ { 2 } , \ \ldots , \ y _ { n }$ du vecteur y dans la base $\boldsymbol { B } _ { F }$ . On la note aussi $\mathrm { M a t } _ { B _ { F } } ( { \pmb y } )$ ou $\mathrm { M a t } ( { \pmb y } , { \pmb B } _ { F } )$ . La matrice-colonne Y appartient à $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ 

Le système d 'équations précédent s'écrit aussi sous la forme matricielle : 

$$
\left( \begin{array}{c} y _ {1} \\ y _ {2} \\ \vdots \\ y _ {n} \end{array} \right) = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {p} \end{array} \right).
$$

On a donc l 'égalité matricielle : 

$$
\underbrace {\operatorname{Mat} _ {\mathcal {B} _ {F}} (\boldsymbol {y})} _ {= \mathrm{Y}} = \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E} , \mathcal {B} _ {F}} (\varphi)} _ {= \mathrm{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E}} (\boldsymbol {x})} _ {= \mathrm{X}}.
$$

On a établi la proposition suivante 

PROPOSITION 1 0 . 5 Soient E un OC-espace de dimension p muni d 'une base $B _ { E } , F$ un OC -espace de dimension n muni d 'une base= $\boldsymbol { B } _ { F }$ et $\varphi$ une application linéaire de E dans F. Si $\mathbf { A } = \mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi )$ alors l 'égalité vectorielle : 

$$
\boldsymbol {y} = f (\boldsymbol {x})
$$

s 'écrit, relativement aux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ , sous la forme matricielle : 

$$
\mathrm{Y} = \mathrm{AX}
$$

où la matrice-colonne X de $\mathrm { M } _ { p , 1 } ( \mathbb { K } )$ est constituée des coordonnées du vec- = teur x dans $\scriptstyle B _ { E }$ , ce que l 'on note $\ X = \operatorname { M a t } _ { B _ { E } } ( \pmb { x } )$ ou ${ \bf X } = { \mathrm { M a t } } ( { \pmb x } , { \pmb B } _ { E } )$ , et où la matrice- colonne Y de $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ est constituée des coordonnées du vecteur Y= dans $\boldsymbol { B } _ { F }$ , ce que l 'on note $\Upsilon = \mathrm { M a t } s _ { F } ( \pmb { y } )$ ou ${ \bf Y } = { \bf M a t } ( { \pmb y } , { \pmb B _ { F } } )$ 

## Remarques

1 . Remarquons que lorsqu 'on écrit Y = A X, l'égalité matricielle $\mathbf { n } ^ { \prime } \mathbf { a }$ de sens que dans l 'ensemble des matrices de type $( n , 1 )$ . En efet, à gauche de l'égalité, onA trouve la matrice Y qui est une matrice de type $( n , 1 )$ ) . droite de l 'égalité, on trouve le produit matriciel A X, c'est-à-dire le produit de la matrice A de type $( n , p )$ et de la matrice X de type $( p , 1 )$ . Le résultat de ce produit matriciel est une matrice de type $( n , 1 )$ . C 'est donc une matrice-colonne de type identique à celui de Y. 

2 . Si $n \neq p$ alors les deux matrices-colonnes X et Y ne sont pas du même type puisque leurs nombres de lignes difèrent . 

Exemple Reprenons l'exemple de l'application linéaire $\varphi$ de E dans $F ,$ avec E, F deux OC-espaces de dimensions respectives 2 et 3, définie par 

$$
\varphi (e _ {1}) = 2 f _ {1} + 3 f _ {2} - f _ {3}, \quad \varphi (e _ {2}) = f _ {1} - f _ {2} + 4 f _ {3}
$$

où $\boldsymbol { B } _ { E } = ( e _ { 1 } , e _ { 2 } )$ est une base de E et $\pmb { { \cal B } } _ { F } = ( \pmb { { f } } _ { 1 } , \pmb { { f } } _ { 2 } , \pmb { { f } } _ { 3 } )$ une base de F. Soient x un vecteur de E et ${ \pmb y } = \varphi ( { \pmb x } )$ . Décomposons x dans la base de départ $\boldsymbol { B } _ { E }$ et $\pmb { y }$ dans la base d'arrivée $\boldsymbol { B } _ { F }$ . On a : 

$$
\boldsymbol {x} = x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2} \quad \text {et} \quad \boldsymbol {y} = y _ {1} \boldsymbol {f} _ {1} + y _ {2} \boldsymbol {f} _ {2} + y _ {3} \boldsymbol {f} _ {3}.
$$

Puisque $\varphi$ est linéaire, on a : 

$$
\begin{array}{r c l} \varphi (x _ {1} \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2}) & = & x _ {1} \varphi (\boldsymbol {e} _ {1}) + x _ {2} \varphi (\boldsymbol {e} _ {2}) \\ & = & x _ {1} (2 \boldsymbol {f} _ {1} + 3 \boldsymbol {f} _ {2} - \boldsymbol {f} _ {3}) + x _ {2} (\boldsymbol {f} _ {1} - \boldsymbol {f} _ {2} + 4 \boldsymbol {f} _ {3}) \\ & = & (2 x _ {1} + x _ {2}) \boldsymbol {f} _ {1} + (3 x _ {1} - x _ {2}) \boldsymbol {f} _ {2} + (- x _ {1} + 4 x _ {2}) \boldsymbol {f} _ {3}. \end{array}
$$

L'égalité vectorielle ${ \pmb y } = \varphi ( { \pmb x } )$ se réécrit alors : 

$$
y _ {1} \boldsymbol {f} _ {1} + y _ {2} \boldsymbol {f} _ {2} + y _ {3} \boldsymbol {f} _ {3} = (2 x _ {1} + x _ {2}) \boldsymbol {f} _ {1} + (3 x _ {1} - x _ {2}) \boldsymbol {f} _ {2} + (- x _ {1} + 4 x _ {2}) \boldsymbol {f} _ {3}.
$$

En procédant à l'identification des coordonnées, on en déduit les expressions de Y1 , Y2 , y3 en fonction de $x _ { 1 } , x _ { 2 }$ : 

$$
\left\{ \begin{array}{l c l} y _ {1} & = & 2 x _ {1} + x _ {2} \\ y _ {2} & = & 3 x _ {1} - x _ {2} \\ y _ {3} & = & - x _ {1} + 4 x _ {2} \end{array} \right.
$$

Ce sont les équations de $\varphi$ relativement aux deux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ . Ce système s'écrit aussi sous la forme matricielle : 

$$
\left( \begin{array}{c} y _ {1} \\ y _ {2} \\ y _ {3} \end{array} \right) = \left( \begin{array}{c c} 2 & 1 \\ 3 & - 1 \\ - 1 & 4 \end{array} \right) \binom{x _ {1}}{x _ {2}}.
$$

## 10.2.3 Application canoniquement associée une matrice

Faisons le point . 

- Nous venons de voir que toute application linéaire peut être représentée relativement à deux bases, sous forme matricielle (à condition, bien sûr, que les espaces de départ et d'arrivée soient tous deux de dimensions finies !) 

- Inversement, pouvons-nous afirmer $\mathsf { q u ' u n e }$ matrice rectangulaire est tou jours la représentation d'une application linéaire ? Le cas échéant , quelle est cette application linéaire ? Quels sont les espaces vectoriels mis en jeu ? Quelles en sont les bases ? 

La proposition suivante donne une réponse à ces interrogations 

PROPOSITION Soit A une matrice de type $( n , p )$ sur Il existe une unique application linéaire de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ admettant A pour matrice associée relativement aux bases canoniques. On dit qu 'une telle application linéaire est canoniquement associée à la matrice A . 

Démonstration Soit $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ une matrice d e type $( n , p )$ sur JKP Montrons dans un premier temps l'existence d 'une application linéaire de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ admettant A pour matrice associée relativement aux bases canoniques. Considérons l'application $\varphi _ { \mathsf { c } }$ de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ qui au vecteur $( x _ { 1 } , x _ { 2 } , \ldots , x _ { p } )$ associe le vecteur $\left( y _ { 1 } , y _ { 2 } , \ldots , y _ { n } \right)$ où 

$$
\left\{ \begin{array}{r c l} y _ {1} & = & a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 p} x _ {p} \\ y _ {2} & = & a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \ldots + a _ {2 p} x _ {p} \\ & \vdots \\ y _ {n} & = & a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + a _ {n p} x _ {p} \end{array} \right.
$$

avec $a _ { i j }$ appartenant à OC pour $1 \leqslant i \leqslant n$ et $1 \leqslant j \leqslant p$ . On a déj à vu (voir la proposition 9 .3, page 375) que $\varphi _ { \mathbf { c } }$ était linéaire . On note alors= $\varphi _ { \mathrm { c } } \in \mathcal { L } _ { \mathbb K } ( \mathbb K ^ { p } , \mathbb K ^ { n } )$ Soient $\mathcal { B } _ { \mathbb { K } ^ { p } } ^ { \mathrm { c } } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { p } )$ et $B _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } } = ( f _ { 1 } , f _ { 2 } , \ldots , f _ { n } )$ les bases canoniques respectives de $\mathbb { K } ^ { p }$ et $\mathbb { K } ^ { n }$ . Exprimons $\varphi _ { \mathrm { c } } ( e _ { 1 } ) , \ldots , \varphi _ { \mathrm { c } } ( e _ { p } )$ dans $B _ { \mathbb { K } ^ { n } } ^ { \mathsf { c } }$ . On a : 

$$
\begin{array}{r c l} \varphi_ {\mathrm{c}} (\pmb {e} _ {1}) & = & \varphi_ {\mathrm{c}} ((1, 0, \dots , 0)) = (a _ {1 1}, a _ {2 1}, \dots , a _ {n 1}) \\ & = & a _ {1 1} (1, 0, \dots , 0) + a _ {2 1} (0, 1, \dots , 0) + \dots + a _ {n 1} (0, 0, \dots , 1) \\ & = & a _ {1 1} \pmb {f} _ {1} + a _ {2 1} \pmb {f} _ {2} + \dots + a _ {n 1} \pmb {f} _ {n}, \end{array}
$$

$$
\begin{array}{r c l} \varphi_ {\mathrm{c}} (\boldsymbol {e} _ {2}) & = & \varphi_ {\mathrm{c}} ((0, 1, \ldots , 0)) = (a _ {1 2}, a _ {2 2}, \ldots , a _ {n 2}) \\ & = & a _ {1 2} (1, 0, \ldots , 0) + a _ {2 2} (0, 1, \ldots , 0) + \ldots + a _ {n 2} (0, 0, \ldots , 1) \\ & = & a _ {1 2} \boldsymbol {f} _ {1} + a _ {2 2} \boldsymbol {f} _ {2} + \ldots + a _ {n 2} \boldsymbol {f} _ {n}, \end{array}
$$

$$
\begin{array}{r c l} \varphi_ {\mathrm{c}} (\pmb {e} _ {p}) & = & \varphi_ {\mathrm{c}} ((0, 0, \dots , 1)) = (a _ {1 p}, a _ {2 p}, \dots , a _ {n p}) \\ & = & a _ {1 p} (1, 0, \dots , 0) + a _ {2 p} (0, 1, \dots , 0) + \dots + a _ {n p} (0, 0, \dots , 1) \\ & = & a _ {1 p} \pmb {f} _ {1} + a _ {2 p} \pmb {f} _ {2} + \dots + a _ {n p} \pmb {f} _ {n}. \end{array}
$$

On en déduit : 

$$
\operatorname{Mat} (\varphi_ {\mathrm{c}}, \mathcal {B} _ {\mathbb {K} ^ {p}} ^ {\mathrm{c}}, \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {\mathrm{c}}) = \left( \begin{array}{c c c c} \varphi_ {\mathrm{c}} (\boldsymbol {e} _ {1}) & \varphi_ {\mathrm{c}} (\boldsymbol {e} _ {2}) & & \varphi_ {\mathrm{c}} (\boldsymbol {e} _ {p}) \\ a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right) \begin{array}{c} \boldsymbol {f} _ {1} \\ \boldsymbol {f} _ {2} \\ \vdots \\ \boldsymbol {f} _ {n} \end{array} .
$$

On retrouve précisément la matrice A, vérifiant ainsi que $\mathsf { A } = \mathrm { M a t } ( \varphi _ { \mathrm { c } } , \mathcal { B } _ { \mathbb { K } ^ { p } } ^ { \mathrm { c } } , \mathcal { B } _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } } )$ Montrons à présent l'unicité d'une telle application linéaire. Supposons qu'il existe deux applications linéaires $\varphi _ { 1 }$ et $\varphi _ { 2 }$ de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ admettant A pou matrice associée relativement aux bases canoniques. De l'égalité matricielle : 

$$
\operatorname{Mat} \left(\varphi_ {1}, \mathcal {B} _ {\mathbb {K} ^ {p}} ^ {\mathrm{c}}, \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {\mathrm{c}}\right) = \operatorname{Mat} \left(\varphi_ {2}, \mathcal {B} _ {\mathbb {K} ^ {p}} ^ {\mathrm{c}}, \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {\mathrm{c}}\right),
$$

il vient immédiatement : 

$$
\forall j \in \{1, \dots , p \} \quad \varphi_ {1} (\boldsymbol {e} _ {j}) = \varphi_ {2} (\boldsymbol {e} _ {j}),
$$

c'est-à-dire ${ \vdots } ^ { ( 3 ) } \varphi _ { 1 } ( { \pmb x } ) = \varphi _ { 2 } ( { \pmb x } )$ pour tout vecteur x de $\mathbb { K } ^ { p }$ . Les deux applicationsD $\varphi _ { 1 }$ et $\varphi _ { 2 }$ sont donc identiques. L 'unicité est démontrée. □ 

Exemple Reprenons l'exemple de la matrice A, matrice carrée d'ordre $n + 1$ à coeficients dans $\mathbb { K } ,$ définie par 

$$
A = \left( \begin{array}{c c c c c} 0 & 1 & 0 & & 0 \\ 0 & 0 & 2 & & \vdots \\ \vdots & & \ddots & \ddots & 0 \\ 0 & & 0 & 0 & n \\ 0 & & 0 & 0 & 0 \end{array} \right).
$$

Nous avons vu (voir page 43 1 ) que A est la matrice associée à l'endomorphisme $\varphi$ de $\mathbb { K } _ { n } [ X ]$ défini par $\varphi ( P ) = P ^ { \prime }$ pour tout $\textstyle P \in \mathbb { K } _ { n } [ X ]$ , relativement à la base canonique de $\mathbb { K } _ { n } [ X ]$ . La matrice A est aussi la matrice associée à l'endomorphisme $\varphi _ { \mathbf { c } }$ de $\mathbb { K } ^ { n + 1 }$ qui à $( x _ { 1 } , x _ { 2 } , \ldots , x _ { n + 1 } )$ associe $\left( y _ { 1 } , y _ { 2 } , \ldots , y _ { n + 1 } \right)$ avec 

$$
\left\{ \begin{array}{l} y _ {k} = k   x _ {k + 1}    \text { pour }    k \in \{1, 2, \ldots , n \}, \\ y _ {n + 1} = 0, \end{array} \right.
$$

e t c e relativement à l a base canonique d e $\mathbb { K } ^ { n + 1 }$ . Les deux applications linéaires $\varphi : \mathbb { K } _ { n } [ X ] \longrightarrow \mathbb { K } _ { n } [ X ]$ et $\varphi _ { \mathsf { c } } : \mathbb { K } ^ { n + 1 } \longrightarrow \mathbb { K } ^ { n + 1 }$ sont toutes les deux associées à la même matrice A. En revanche, seule l'application $\varphi _ { \mathbf { c } }$ est qualifiée d'application canoniquement associée à A. 

PROPOSITION 10.7 Soient E, F deux K-espaces vectoriels de dimensions finies, $B_{E}$ une base de E et $B_{F}$ une base de F. Si $\varphi_{1}$ et $\varphi_{2}$ sont deux applications linéaires de E vers F, $\alpha \in K$ et $\beta \in K$ , alors $\mathrm{Mat}_{\mathcal{B}_{E},\mathcal{B}_{F}}(\alpha\varphi_{1}+\beta\varphi_{2})=\alpha\cdot\mathrm{Mat}_{\mathcal{B}_{E},\mathcal{B}_{F}}(\varphi_{1})+\beta\cdot\mathrm{Mat}_{\mathcal{B}_{E},\mathcal{B}_{F}}(\varphi_{2}).$ En particulier, si E=F et $B_{E}=B_{F}\stackrel{not.}{=}B$ alors $\mathrm{Mat}_{\mathcal{B}}(\alpha\varphi_{1}+\beta\varphi_{2})=\alpha\cdot\mathrm{Mat}_{\mathcal{B}}(\varphi_{1})+\beta\cdot\mathrm{Mat}_{\mathcal{B}}(\varphi_{2}).$ 

## 10.2.4 Propriétés

Démonstration Il sufit de revenir à l a définition d 'une matrice associée à une application linéaire. Rappelons que l'ensemble des applications linéaires de E dans F possède une structure de OC-espace vectoriel (voir en page 370) Par conséquent, $\alpha \varphi _ { 1 } + \beta \varphi _ { 2 } \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ puisque $\varphi _ { 1 }$ e t cp 2 appartiennent à $\mathcal { L } _ { \mathbb { K } } ( E , F )$ . Soient $\boldsymbol { \mathcal { B } } _ { E } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { p } )$ une base de $E$ et $\boldsymbol { \mathcal { B } _ { F } } = ( \boldsymbol { f } _ { 1 } , \boldsymbol { f } _ { 2 } , \dots , \boldsymbol { f } _ { n } )$ une base de $F .$ Notons $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ (resp. $\mathbf { B } = ( b _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p } )$ la matrice de type $( n , p )$ sur OC représentant $\varphi _ { 1 } \mathrm { ( r e s p . } \varphi _ { 2 } \mathrm { ) }$ dans les bases $\scriptstyle B _ { E }$ et $B _ { F }$ Ainsi, par définition , on a : 

$$
\varphi_ {1} (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {f} _ {i} \quad \text { et } \quad \varphi_ {2} (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} b _ {i j} \boldsymbol {f} _ {i}\tag{7}
$$

pour tout $j \in \left\{ 1 , 2 , \dots , p \right\}$ . Puisque $\alpha \varphi _ { 1 } + \beta \varphi _ { 2 } \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ , la matrice repré- sentative de $\alpha \varphi _ { 1 } + \beta \varphi _ { 2 }$ dans les bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ est de type $( n , p )$ . Notons $\mathrm { C } = ( c _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ cette matrice. Par définition de $\mathrm { C } ,$ on a : 

$$
(\alpha \varphi_ {1} + \beta \varphi_ {2}) (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} c _ {i j} \boldsymbol {f} _ {i}\tag{8}
$$

pour tout $j \in \left\{ 1 , 2 , \ldots , p \right\}$ . Pour déterminer $\mathrm { C } ,$ , calculons $( \alpha \varphi _ { 1 } + \beta \varphi _ { 2 } ) ( e _ { j } )$ pour $j \in \{ 1 , 2 , \ldots , p \}$ . Soit j un entier compris entre 1 et $p .$ . On a : 

$$
(\alpha \varphi_ {1} + \beta \varphi_ {2}) (\boldsymbol {e} _ {j}) = \alpha \varphi_ {1} (\boldsymbol {e} _ {j}) + \beta \varphi_ {2} (\boldsymbol {e} _ {j}) = \alpha \sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {f} _ {i} + \beta \sum_ {i = 1} ^ {n} b _ {i j} \boldsymbol {f} _ {i}
$$

où nous avons utilisé ( 7) , c'est-à-dire 

$$
(\alpha \varphi_ {1} + \beta \varphi_ {2}) (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} (\alpha a _ {i j} + \beta b _ {i j}) \boldsymbol {f} _ {i}.\tag{9}
$$

De (8) et (9) , on déduit l'égalité 

$$
\sum_ {i = 1} ^ {n} c _ {i j} \boldsymbol {f} _ {i} = \sum_ {i = 1} ^ {n} (\alpha a _ {i j} + \beta b _ {i j}) \boldsymbol {f} _ {i},
$$

d'où, par identification des coordonnées , $\begin{array} { r c l } { { c _ { i j } } } & { { = } } & { { \alpha a _ { i j } + \beta b _ { i j } } } \end{array}$ pour tous $i \in \{ 1 , \ldots , n \}$ et $j \in \{ 1 , \ldots , p \}$ , c'est-à-dire $\mathrm { C } = \alpha \cdot \mathrm { A } + \beta \cdot \mathrm { B }$ , ce qui ter-0 mine la démonstration □ 

## Isomorphisme d'espaces vectoriels entre $\mathcal { L } _ { \mathbb { K } } ( E , F )$ et $\mathrm { M } _ { n , p } ^ { \ \cdot \ } ( \mathbb { K } )$

Si E et F désignent deux OC-espaces vectoriels de dimensions respectives p et n alors il existe une bijection entre l'ensemble des applications linéaires . de E dans F et l'ensemble des matrices rectangulaires de typeOC. $( n , p )$ à coeficients dans C 'est l'application $\mathrm { M a t } _ { B _ { E } , B _ { F } }$ qui à toute application linéaire de E dans F fait correspondre sa matrice représentative relativement à une base fixée $\boldsymbol { \mathcal { B } } _ { E } = ( e _ { 1 } , \ldots , e _ { p } )$ de E et une base fixée $B _ { F } = ( f _ { 1 } , \ldots , f _ { n } )$ de $F$ : 

$$
\begin{array}{r c l} \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}}: \mathcal {L} _ {\mathbb {K}} (E, F) & \longrightarrow & \operatorname{M} _ {n, p} (\mathbb {K}) \\ \varphi & \longmapsto & \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \end{array} .
$$

Cette application est en efet injective puisque de l'égalité matricielle : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi_ {1}) = \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi_ {2})
$$

où $\varphi _ { 1 }$ et $\varphi _ { 2 }$ désignent deux applications linéaires de E dans $F ,$ il vient immé- diatement $\varphi _ { 1 } ( e _ { j } ) = \varphi _ { 2 } ( e _ { j } )$ pour tout $j \in \{ 1 , \ldots , p \}$ , et donc $\varphi _ { 1 } ( { \pmb x } ) = \varphi _ { 2 } ( { \pmb x } )$ pour tout vecteur x de $E$ . Il est clair qu 'elle est aussi surjective puisque pour tout $\mathbf { A } \in \mathbf { M } _ { n , p } ( \mathbb { K } )$ , il existe $\varphi \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ tel que l\!Ia ${ \bf \nabla } \cdot { \bf \vec { \sigma } } _ { E } , { \ B _ { F } } ( \varphi ) = \mathrm { \bf A }$ . Il sufit en efet de considérer l'application linéaire $\varphi$ définie par 

$$
\forall j \in \{1, \dots , p \} \quad \varphi (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {f} _ {i}.
$$

De plus , d'après la proposition 1 0 . 7 , l ' application $\mathrm { M a t } _ { B _ { E } , B _ { F } }$ définit un morphisme du OC-espace vectoriel $\mathcal { L } _ { \mathbb { K } } ( E , F )$ dans le OC-espace vectoriel $\mathrm { M } _ { n , p } ( \mathbb { K } )$ C'est donc un isomorphisme d'espaces vectoriels . Cet isomorphisme est subordonné au choix des deux bases $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ . Il n 'est donc pas unique. 

Remarquons que les deux espaces vectoriels $\mathcal { L } _ { \mathbb { K } } ( E , F )$ et $\mathrm { M } _ { n , p } ( \mathbb { K } )$ étant isomorphes, ils ont nécessairement la même dimension . Nous avons établi plus haut que dimoc $\left( \mathrm { M } _ { n , p } ( \mathbb { K } ) \right) = n \times p$ (voir page 420) . Or, $p = \dim _ { \mathbb { K } } ( E )$ et $n = \dim _ { \mathbb { K } } ( F )$ Par conséquent, lorsque E et F désignent deux OC-espaces de dimensions finies 

$$
\dim_ {\mathbb {K}} \bigl (\mathcal {L} _ {\mathbb {K}} (E, F) \bigr) = \dim_ {\mathbb {K}} (E) \times \dim_ {\mathbb {K}} (F).
$$

Nous avions déjà énoncé ce résultat au chapitre 9, page 370 , sans le démontrer 

P ROPOSITION 1 0 . 8 Soient E, F, G trois OC- espaces vectoriels de dimensions finies. Soient $\scriptstyle B _ { E }$ une base de E, $\boldsymbol { B } _ { F }$ une base de $F$ et $_ { B _ { G } }$ une base de $G .$ . Si $\varphi$ est une application linéaire de E vers $F$ et 'ljJ une application linéaire de $F$ vers $G ,$ , alors 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {G}} (\psi \circ \varphi) = \operatorname{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {G}} (\psi) \times \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi).
$$

En particulier, si $E = F = G$ et $\ B _ { E } = B _ { F } = B _ { G } \ { \stackrel { n o t . } { = } } \quad$ B alors 

$$
\operatorname{Mat} _ {\mathcal {B}} (\psi \circ \varphi) = \operatorname{Mat} _ {\mathcal {B}} (\psi) \times \operatorname{Mat} _ {\mathcal {B}} (\varphi).
$$

Démonstration Comme pour la démonstration de la proposition 1 0 . 7, il suf-fit encore de revenir à la définition $\mathrm { d } '$ une matrice associée à une application linéaire. La composée d'applications linéaires étant elle-même linéaire (voiro <p <p en page 370) , 'If; $\varphi \in { \mathcal { L } } _ { \mathbb { K } } ( E , G )$ car $\varphi \in { \mathcal { L } } _ { \mathbb { K } } ( E , F )$ et $\psi \in { \mathcal { L } } _ { \mathbb { K } } ( F , G )$ ) . Soient ${ \boldsymbol { \mathcal { B } } _ { E } } = ( { e _ { 1 } , e _ { 2 } , . . . , e _ { p } } )$ une base de $E ,$ $\boldsymbol { \mathcal { B } _ { F } } = \left( \boldsymbol { f } _ { 1 } , \boldsymbol { f } _ { 2 } , \ldots , \boldsymbol { f } _ { q } \right)$ une base de $F$ et $B _ { G } = ( \pmb { g } _ { 1 } , \pmb { g } _ { 2 } , \dots , \pmb { g } _ { n } )$ une base de G. Notons $\mathbf { A } = ( a _ { k j } ) _ { 1 \leqslant k \leqslant q , 1 \leqslant j \leqslant p }$ la matrice représentant $\varphi$ dans les bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ (c'est une matrice de type $( q , p ) )$ ) . O n a alors, par définition de $\mathtt { A }$ : 

$$
\varphi (\boldsymbol {e} _ {j}) = \sum_ {k = 1} ^ {q} a _ {k j} \boldsymbol {f} _ {k}\tag{10}
$$

pour tout $j \in \{ 1 , 2 , . . . , p \}$ . Notons $\mathbf { B } = ( b _ { i k } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant k \leqslant q }$ la matrice représentant $\psi$ dans les bases $B _ { F }$ et $B _ { G }$ (la matrice B est de type $( n , q ) )$ ) . Par définition de la matrice B , on $\mathbf { a } ,$ pour tout $k \in \{ 1 , 2 , \ldots , q \}$ 

$$
\psi (\boldsymbol {f} _ {k}) = \sum_ {i = 1} ^ {n} b _ {i k} \boldsymbol {g} _ {i}.\tag{11}
$$

Puisque 'If; $\varphi \in { \mathcal { L } } _ { \mathbb { K } } ( E , G )$ , la matrice représentative de 'If; $\varphi$ dans les bases $B _ { E }$ et $_ { B _ { G } }$ est de type $( n , p )$ . Notons-la $\mathrm { C } = ( c _ { i j } ) _ { 1 \leqslant i \leqslant n , 1 \leqslant j \leqslant p }$ · Ainsi, par définition de $\mathrm { C } ,$ on a, pour tout $j \in \{ 1 , 2 , \dots , p \}$ 

$$
\psi (\varphi (\boldsymbol {e} _ {j})) = \sum_ {i = 1} ^ {n} c _ {i j} \boldsymbol {g} _ {i}.\tag{12}
$$

Pour expliciter $\mathrm { C } ,$ calculons $( \psi \circ \varphi ) ( e _ { j } )$ pour $j \in \{ 1 , 2 , . . . , p \}$ . Soit $j$ un entier compris entre 1 et $p .$ Utilisant successivement ( 10) , la linéarité de $\psi$ et ( 1 1 ) , 

$$
\psi (\varphi (e _ {j})) = \psi \Bigl (\sum_ {k = 1} ^ {q} a _ {k j} \boldsymbol {f} _ {k} \Bigr) = \sum_ {k = 1} ^ {q} a _ {k j} \psi (\boldsymbol {f} _ {k}) = \sum_ {k = 1} ^ {q} \Bigl [ a _ {k j} \Bigl (\sum_ {i = 1} ^ {n} b _ {i k} \boldsymbol {g} _ {i} \Bigr) \Bigr ].
$$

Faisons alors entrer sous la deuxième somme le scalaire $a _ { k j }$ (puisqu'il ne dépend pas de l'indice $i )$ , puis intervertissons les deux sommes , et enfin sortons de la deuxième somme le vecteur $\pmb { g } _ { i }$ (puisqu'il ne dépend pas de l 'indice $k )$ . On obtient alors : 

$$
\begin{array}{r c l} \sum_ {k = 1} ^ {q} \Big [ a _ {k j} \Big (\sum_ {i = 1} ^ {n} b _ {i k} \pmb {g} _ {i} \Big) \Big ] & = & \sum_ {k = 1} ^ {q} \Big [ \sum_ {i = 1} ^ {n} b _ {i k} a _ {k j} \pmb {g} _ {i} \Big ] \\ & = & \sum_ {i = 1} ^ {n} \Big [ \sum_ {k = 1} ^ {q} b _ {i k} a _ {k j} \pmb {g} _ {i} \Big ] = \sum_ {i = 1} ^ {n} \Big [ \Big (\sum_ {k = 1} ^ {q} b _ {i k} a _ {k j} \Big) \pmb {g} _ {i} \Big ]. \end{array}
$$

Nous obtenons, pour $j \in \left\{ 1 , 2 , \ldots , p \right\}$ 

$$
\psi (\varphi (e _ {j})) = \sum_ {i = 1} ^ {n} \left[ \left(\sum_ {k = 1} ^ {q} b _ {i k} a _ {k j}\right) \boldsymbol {g} _ {i} \right].\tag{13}
$$

D e ( 1 2) et ( 1 3 ) , on déduit l'égalité : 

$$
\sum_ {i = 1} ^ {n} c _ {i j} \pmb {g} _ {i} = \sum_ {i = 1} ^ {n} \Big [ \Big (\sum_ {k = 1} ^ {q} b _ {i k} a _ {k j} \Big) \pmb {g} _ {i} \Big ],
$$

d 'où, par identification des coordonnées, $\begin{array} { r c l } { c _ { i j } } & { = } & { \sum _ { k = 1 } ^ { q } b _ { i k } a _ { k j } } \end{array}$ pour tous $i \in \{ 1 , \ldots , n \}$ et $j \in \{ 1 , \ldots , p \}$ , c'est-à-dire $\mathrm {  ~ C ~ } = \mathrm {  ~ B ~ } \times \mathrm {  ~ A } ,$ , ce qui termine laD démonstration. □ 

Remarque D e manière symbolique, si $\boldsymbol { E } \stackrel { \varphi } { \longrightarrow } \boldsymbol { F } \stackrel { \psi } { \longrightarrow } \boldsymbol { G }$ alors ${ \cal { E } } stackrel { \psi \circ \varphi } { \longrightarrow } { \cal { G } } .$ De la même manière, en munissant chacun des trois espaces d'une base et en remplaçant chacune des deux applications (linéaires) par sa représentation matricielle relativement aux bases choisies , si 

$$
\begin{array}{c} \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \\ (E, \mathcal {B} _ {E}) \xrightarrow {} (F, \mathcal {B} _ {F}) \end{array} \xrightarrow {\operatorname{Mat} _ {\mathcal {B} _ {F} , \mathcal {B} _ {G}} (\psi)} (G, \mathcal {B} _ {G})
$$

alors 

$$
\begin{array}{c} \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {G}} (\psi \circ \varphi) \\ (E, \mathcal {B} _ {E}) \xrightarrow {} (G, \mathcal {B} _ {G}) ^ {.} \end{array}
$$

Exemple Soient E un OC-espace vectoriel de dimension 4 muni de la base $B _ { E } ~ = ~ \left( e _ { 1 } , e _ { 2 } , e _ { 3 } , e _ { 4 } \right)$ $F$ un OC-espace de dimension 3 muni de la base $B _ { F } ~ = ~ \left( f _ { 1 } , f _ { 2 } , f _ { 3 } \right)$ et G un OC-espace de dimension 2 muni de la base $B _ { G } = ( \pmb { g } _ { 1 } , \pmb { g } _ { 2 } )$ . On considère l'application linéaire $\varphi$ de $E$ dans $F$ définie par 

$$
\varphi (\boldsymbol {e} _ {1}) = 2 \boldsymbol {f} _ {1} - 5 \boldsymbol {f} _ {2} + 7 \boldsymbol {f} _ {3}, \quad \varphi (\boldsymbol {e} _ {2}) = \boldsymbol {f} _ {1} - 2 \boldsymbol {f} _ {2} + 3 \boldsymbol {f} _ {3},
$$

$$
\varphi (e _ {3}) = 2 f _ {1} - 3 f _ {2} - 4 f _ {3}, \quad \varphi (e _ {4}) = 6 f _ {1} - 2 f _ {2} - 3 f _ {3}.
$$

On considère l'application linéaire 'ljJ de $F$ dans G définie par 

$$
\psi (\boldsymbol {f} _ {1}) = 2 \boldsymbol {g} _ {1} + 3 \boldsymbol {g} _ {2}, \quad \psi (\boldsymbol {f} _ {2}) = 2 \boldsymbol {g} _ {1} - 2 \boldsymbol {g} _ {2}, \quad \psi (\boldsymbol {f} _ {3}) = \boldsymbol {g} _ {1} + \boldsymbol {g} _ {2}.
$$

Le but est ici de déterminer les équations de $\psi \circ \varphi$ relativement aux bases $\scriptstyle B _ { E }$ et $B _ { G }$ . Soient x un vecteur de $E$ et $_ { z }$ son image par l'application composée $\psi \circ \varphi .$ Notons $x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 }$ les coordonnées de x dans $\scriptstyle B _ { E }$ et $z _ { 1 } , z _ { 2 }$ celles de $_ { z }$ dans $B _ { G }$ . Relativement à $\scriptstyle B _ { E }$ et $B _ { G }$ , l'égalité vectorielle ${ \pmb z } = ( \psi \circ \varphi ) ( { \pmb x } )$ s'écrit sous la forme matricielle (voir la proposition 10 . 5 , page 434) : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {G}} (\boldsymbol {z}) = \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {G}} (\psi \circ \varphi) \times \operatorname{Mat} _ {\mathcal {B} _ {E}} (\boldsymbol {x}).
$$

Il convient donc de déterminer la matrice représentative de 'ljJ cp dans les bases $B _ { E }$ et $B _ { G } , \mathrm { D }$ 'après la proposition 1 0 . 1 2 , 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {G}} (\psi \circ \varphi) = \operatorname{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {G}} (\psi) \times \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi).
$$

On déduit facilement des définitions de $\varphi$ et $\psi$ que 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) = \left( \begin{array}{r r r r} 2 & 1 & 2 & 6 \\ - 5 & - 2 & - 3 & - 2 \\ 7 & 3 & - 4 & - 3 \end{array} \right), \quad \operatorname{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {G}} (\psi) = \left( \begin{array}{r r r} 2 & 2 & 1 \\ 3 & - 2 & 1 \end{array} \right)
$$

et on vérifie que l 'on a : 

$$
\left( \begin{array}{c c c} 2 & 2 & 1 \\ 3 & - 2 & 1 \end{array} \right) \left( \begin{array}{c c c c} 2 & 1 & 2 & 6 \\ - 5 & - 2 & - 3 & - 2 \\ 7 & 3 & - 4 & - 3 \end{array} \right) = \left( \begin{array}{c c c c} 1 & 1 & - 6 & 5 \\ 2 3 & 1 0 & 8 & 1 9 \end{array} \right).
$$

Relativement aux bases $\boldsymbol { B } _ { E }$ et $\ B _ { G } , \ z = ( \psi \circ \varphi ) ( { \pmb x } )$ s'écrit ainsi : 

$$
\binom{z _ {1}}{z _ {2}} = \left( \begin{array}{c c c c} 1 & 1 & - 6 & 5 \\ 2 3 & 1 0 & 8 & 1 9 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right).
$$

On en déduit alors les équations de $\psi \circ \varphi$ relativement à $\boldsymbol { B } _ { E }$ e t $B _ { G }$ : 

$$
\left\{ \begin{array}{r c l} z _ {1} & = & x _ {1} + x _ {2} - 6 x _ {3} + 5 x _ {4} \\ z _ {2} & = & 2 3 x _ {1} + 1 0 x _ {2} + 8 x _ {3} + 1 9 x _ {4} \end{array} \right.
$$

## Conséquence

Soient E un OC-espace de dimension n muni d'une base $B , \varphi$ un endomorphisme de E et $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ . On vérifie , par récurrence sur k , que si A est la matrice associée à cp relativement à B alors $\mathsf { A } ^ { k }$ avec $k \in \mathbb { N } ^ { * }$ est la matrice associée à l'application composée $\varphi ^ { k }$ relativement à B où on a noté : 

$$
\mathrm{A} ^ {k} = \underbrace {\mathrm{A} \times \mathrm{A} \times \ldots \times \mathrm{A}} _ {k \text {   fois }} \quad \text {et} \quad \varphi^ {k} = \underbrace {\varphi \circ \varphi \circ \ldots \circ \varphi} _ {k \text {   fois }}.
$$

Rappelons d'une part que, par convention, 

$$
\mathrm{A} ^ {0} = \mathrm{I} _ {n} \quad \text { et } \quad \varphi^ {0} = \mathrm{id} _ {E},
$$

et d'autre part que $\mathrm { I } _ { n } = \mathrm { M a t } _ { B } ( \mathrm { i d } _ { E } )$ pour toute base $_ { \mathfrak { z } }$ de E. Par conséquent, si $\mathbf { A } = \mathbf { M a t } _ { B } ( \varphi )$ alors , pour tout $k \in \mathbb { N }$ , 

$$
\mathrm{A} ^ {k} = \operatorname{Mat} _ {\mathcal {B}} (\varphi^ {k}).
$$

En particulier , si l 'endomorphisme $\varphi$ est nilpotent alors la matrice carrée A es<sup>t</sup> nilpotente et de même indice de nilpotence que $\varphi .$ 

EXERCICE 3 Soit A une matrice carrée d'ordre n à coeficients dans� $\mathbb { K }$ <sub>1</sub> - Montrer que si $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { K } )$ est nilpotente d'indice $p$ alors $p \leqslant n .$ 

<sub>2</sub> - Une matrice $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est dite triangulaire supérieure stricte si 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} \quad (i \geqslant j \implies a _ {i j} = 0).
$$

Montrer que si A est triangulaire supérieure stricte alors A est nilpotente. Indication : utiliser un endomorphisme cp d'un OC-espace vectoriel E dont la matrice représentative par rapport à une base $\pmb { \cal B } = ( e _ { 1 } , \ldots , e _ { n } )$ de $E$ est A et montrer que, pour tout $k \in \left\{ 1 , \ldots , n - 1 \right\}$ 

$$
\left\{ \begin{array}{l} \varphi^ {k} (\boldsymbol {e} _ {j}) = \mathbf {0} _ {E} \text {   pour   tout   } j \in \{1, 2, \ldots , k \}, \\ \varphi^ {k} (\boldsymbol {e} _ {j}) \in \operatorname{Vect} \left(\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \ldots , \boldsymbol {e} _ {j - k}\right) \text {   pour   tout   } j \in \{k + 1, \ldots , n \}. \end{array} \right.
$$

<sub>3</sub> - Soit $m \in \mathbb { N } .$ Calculer $\mathsf { A } ^ { m }$ avec 

$$
A = \left( \begin{array}{c c c} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{array} \right).
$$

## 10.3 Rang d'une matrice rectangulaire

## 10.3.1 Définition du rang d'une matrice

La notion de rang a déjà été définie pour une famille finie de vecteurs (voir la définition 8 . 1 5 , page 344) . Cela nous avait alors permis de définir le rang d'une application linéaire $\varphi$ de $E$ dans $F$ comme la dimension du sous-espace Im $\varphi$ de $F ,$ à la condition que E soit de dimension finie (voir la définition 9.6, page 395) . 

Nous définissons maintenant le rang d'une matrice rectangulaire. 

D ÉFINITION 1 0 . 1 3 Soit A une matrice de type $( n , p )$ sur $\mathbb { K }$ . On appelle rang de A, et on note rg A, le rang de la famille des p vecteurs correspondant aux colonnes de A, dans l 'espace vectoriel $\mathbb { K } ^ { n }$ . En d 'autres termes, 

$$
\operatorname{rg} A \stackrel {d e f.} {=} \operatorname{rg} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {p}\right)
$$

$o \dot { u } ,$ pour $j \in \{ 1 , 2 , \dotsc , p \} , \ : c _ { j }$ désigne le vecteur de $\mathbb { K } ^ { n }$ dont les coordonnées dans la base canonique sont rangées dans la j -ième colonne de A . 

## Isomorphisme canonique entre $\mathbb { K } ^ { n }$ et $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$

Rappelons que deux OC-espaces vectoriels de dimensions finies sont isomorphes si et seulement si, ils sont de même dimension (voir la proposition 9 . 1 1 , page 393) Par conséquent , tout OC-espace vectoriel $E$ d e dimension n est isomorphe à $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ puisque $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ est lui-même un OC-espace de dimension n. Il est d'ailleurs relativement aisé d'exhiber un isomorphisme entre= $E$ et $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ Il sufit de munir l'espace $E$ d'une base $B _ { E } = \left( e _ { 1 } , \ldots , e _ { n } \right)$ et de considérerX l'application notée $\Phi _ { B _ { E } }$ qui au vecteur x de E associe la matrice-colonne de $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ dont les coeficients sont les coordonnées de x dans $\boldsymbol { B } _ { E }$ , autrement dit l'application : 

$$
\boldsymbol {x} = x _ {1} \boldsymbol {e} _ {1} + \dots + x _ {n} \boldsymbol {e} _ {n} \longmapsto \mathrm{X} = \left( \begin{array}{c} x _ {1} \\ \vdots \\ x _ {n} \end{array} \right).
$$

Un tel isomorphisme $\Phi _ { B _ { E } }$ n'est bien évidemment pas unique car il est subor donné au choix de la base $\boldsymbol { B } _ { E }$ · En particulier , $\mathbb { K } ^ { n }$ est isomorphe à $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ et l ' application : 

$$
\boldsymbol {x} = (x _ {1}, \dots , x _ {n}) \longmapsto \mathrm{X} = \left( \begin{array}{c} x _ {1} \\ \vdots \\ x _ {n} \end{array} \right)
$$

est qualifiée d'isomorphisme canonique car les scalaires $x _ { 1 } , \ldots , x _ { n }$ coïncident avec les coordonnées de x dans la base canonique de $\mathbb { K } ^ { n }$ . Nous notons $\Phi _ { \mathrm { c } }$ cet isomorphisme. 

Soient A une matrice sur OC comportant n lignes et p colonnes et $c _ { 1 } , \ldots , c _ { p }$ les vecteurs de $\mathbb { K } ^ { n }$ dont les coordonnées dans la base canonique sont rangéesCi respectivement dans les colonnes $\mathrm { C } _ { 1 } , \ldots , \mathrm { C } _ { p }$ de A. On a alors $\Phi _ { \mathrm { c } } ( \mathbf { c } _ { j } ) = \mathrm { C } _ { j }$ pour tout $j \in \{ 1 , \ldots , p \}$ et , puisque $\Phi _ { \mathrm { c } }$ est un isomorphisme, 

$$
\operatorname{rg} \left(\boldsymbol {c} _ {1}, \dots , \boldsymbol {c} _ {p}\right) = \operatorname{rg} \left(\Phi_ {\mathrm{c}} (\boldsymbol {c} _ {1}), \dots , \Phi_ {\mathrm{c}} (\boldsymbol {c} _ {p})\right) = \operatorname{rg} \left(\mathrm{C} _ {1}, \dots , \mathrm{C} _ {p}\right).
$$

Ainsi, le rang de la matrice A est aussi égal au rang de la famille de ses p matrices-colonnes $\mathrm { C } _ { 1 } , \ldots , \mathrm { C } _ { p }$ considérées comme des vecteurs du OC-espace vectoriel $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ . Autrement dit, rg $\mathbf { A } = \mathbf { r g } \left( \mathbf { C } _ { 1 } , \cdot \cdot \cdot , \mathbf { C } _ { p } \right)$ 

Exemple Considérons la matrice rectangulaire suivante : 

$$
\mathrm{A} = \left( \begin{array}{c c} 2 & 2 \\ 4 & 0 \\ 0 & 1 \end{array} \right). \quad \text {Alors}, \quad \mathrm{C} _ {1} = \left( \begin{array}{c} 2 \\ 4 \\ 0 \end{array} \right) \quad \text {et} \quad \mathrm{C} _ {2} = \left( \begin{array}{c} 2 \\ 0 \\ 1 \end{array} \right).
$$

Ce sont deux matrices-colonnes. Elles appartiennent à= = $\mathrm { M } _ { 3 , 1 } ( \mathbb { R } )$ . On a $\mathbf { r g A } = 2$ car les vecteurs $\pmb { c } _ { 1 } = ( 2 , 4 , 0 )$ et $\boldsymbol { \mathbf { \mathit { c } } } _ { 2 } = ( 2 , 0 , 1 )$ de ${ \mathbb R } ^ { 3 }$ associés aux deux matricescolonnes $\mathrm { C } _ { 1 }$ et $\mathrm { C } _ { 2 }$ forment une famille libre dans ${ \mathbb R } ^ { 3 }$ 

On a le résultat suivant . 

PROPOSITION 1 0 .9 Si A est une matrice de type $( n , p )$ alors 

$$
\operatorname{rg} \mathrm{A} \leqslant \min \{n, p \}.
$$

Démonstration Comme dans la définition 10.13, désignons par $c _ { j }$ le vecteur de $\mathbb { K } ^ { n }$ correspondant à la j-ième colonne de A, et ce pour $j \in \{ 1 , 2 , \dots , p \}$ . De l'égalité : 

$$
\operatorname{rg} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {p}\right) = \dim_ {\mathbb {K}} \left(\operatorname{Vect} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {p}\right)\right),
$$

il vient d'une part que $\arg \left( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , \ldots , { \pmb { c } } _ { p } \right) \leqslant p$ puisque les vecteurs $c _ { 1 } , c _ { 2 } , \ldots , c _ { p }$ ne sont pas nécessairement linéairement indépendants, et !( $\mathrm { d } '$ autre part que rg $( c _ { 1 } , c _ { 2 } , \ldots , c _ { p } ) \leqslant n$ puisque Vect!( $( c _ { 1 } , c _ { 2 } , \ldots , c _ { p } )$ est un sous-espace de!( $\mathbb { K } ^ { n }$ On a donc $\arg \left( c _ { 1 } , c _ { 2 } , \ldots , c _ { p } \right) \leqslant \operatorname* { m i n } \{ n , p \}$ , c'est-à-dire rg $\mathbf { A } \leqslant \operatorname* { m i n } \{ n , p \}$ □ 

## 10.3.2 Lien entre le rang d'une matrice et celui d'une application associée

Considérons une matrice A de type $( n , p )$ à coeficients dans Posons 

$$
\mathrm{A} = (a _ {i j}) _ {1 \leqslant i \leqslant n, 1 \leqslant j \leqslant p}.
$$

Y-a-t-il un lien entre le rang de A et celui d 'une application linéaire qui lu est associée ? Pour répondre à cette question, commençons par nous intéresser à l'application linéaire $\varphi _ { \mathsf { c } }$ canoniquement associée à A. Rappelons (voir en page 436) que $\varphi _ { \mathsf { c } }$ est l'unique application linéaire de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ dont la matrice associée relativement aux bases canoniques $\mathcal { B } _ { \mathbb { K } ^ { p } } ^ { \mathrm { c } } = ( e _ { 1 } , \ldots , e _ { p } )$ de $\mathbb { K } ^ { p }$ et $B _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } } = ( \ b { f } _ { 1 } , \ldots , \ b { f } _ { n } )$ de $\mathbb { K } ^ { n }$ est A. On a donc : 

$$
\varphi_ {\mathrm{c}} (\boldsymbol {e} _ {j}) = \sum_ {i = 1} ^ {n} a _ {i j} f _ {i}\tag{14}
$$

pour toutégal $j \in \{ 1 , \dotsc , p \}$ . Montrons que le rang de l'application linéaire $\varphi _ { \mathtt { c } }$ est au rang de la matrice A. Rappelons que le rang de $\varphi _ { \mathsf { c } }$ est défini comme la dimension du sous-espace lm $\varphi _ { \mathsf { c } }$ , ce dernier étant engendré par les images par $\varphi _ { \mathsf { c } }$ des vecteurs de $\boldsymbol { B } _ { \mathbb { K } ^ { p } } ^ { \mathrm { c } }$ . Soit $j$ un entier compris entre 1 et $p .$ . On vérifie : 

$$
\begin{array}{r c l} \varphi_ {\mathrm{c}} (\boldsymbol {e} _ {j}) & = & a _ {1 j} \boldsymbol {f} _ {1} + a _ {2 j} \boldsymbol {f} _ {2} + \ldots + a _ {n j} \boldsymbol {f} _ {n} \\ & = & a _ {1 j} (1, 0, \ldots , 0) + a _ {2 j} (0, 1, \ldots , 0) + \ldots + a _ {n j} (0, 0, \ldots , 1) \\ & = & (a _ {1 j}, 0, \ldots , 0) + (0, a _ {2 j}, \ldots , 0) + \ldots + (0, 0, \ldots , a _ {n j}) \\ & = & (a _ {1 j}, a _ {2 j}, \ldots , a _ {n j}). \end{array}
$$

Or, $( a _ { 1 j } , a _ { 2 j } , \dotsc , a _ { n j } )$ est précisément le vecteur de $\mathbb { K } ^ { n }$ dont les coeficients sont rangés dans la j-ième colonne= $\mathrm { C } _ { j }$ de la matrice A. Nous l'avons noté $c _ { j }$ On a ainsi montré que Im $\varphi _ { \mathtt { c } } = \mathrm { V e c t } \big ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , \dots , { \pmb { c } } _ { p } \big )$ , d'où en passant aux dimensions 

$$
\mathrm{rg} \varphi_ {\mathrm{c}} = \mathrm{rgA}
$$

puisque, par définition, $\arg { \varphi _ { \mathrm { c } } } = \dim _ { \mathbb { K } } ( \operatorname { I m } \varphi _ { \mathrm { c } } )$ et $\mathrm { r g } \mathrm { A } = \dim _ { \mathbb { K } } \left( \mathrm { V e c t } ( c _ { 1 } , . . . , c _ { p } ) \right)$ Considérons à présent deux OC-espaces vectoriels $E$ et $F ,$ le premier de dimension $p$ et le second de dimension $n ,$ munis respectivement des basesE ${ \pmb { \mathcal { B } } } _ { E } = ( { \pmb { u } } _ { 1 } , \dots , { \pmb { u } } _ { p } )$ et $B _ { F } = ( \pmb { v } _ { 1 } , \ldots , \pmb { v } _ { n } )$ et $\varphi$ une application linéaire de dans $F$ dont la matrice associée relativement à $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ est aussi A. Puisque A représente $\varphi$ dans les bases $B _ { E }$ et $\boldsymbol { B } _ { F }$ , on a : 

$$
\varphi (\pmb {u} _ {j}) = \sum_ {i = 1} ^ {n} a _ {i j} \pmb {v} _ {i}\tag{15}
$$

pour tout $j \in \{ 1 , \ldots , p \}$ . Il existe une relation liant $\varphi$ et $\varphi _ { \mathbf { c } }$ · Pour l 'établir, nou devons considérer l'isomorphisme $\Psi$ de $\mathbb { K } ^ { p }$ dans $E$ qui transforme $B _ { \mathbb { K } ^ { p } } ^ { \mathrm { c } }$ en $B _ { E }$ (c'est-à-dire : $\Psi ( e _ { j } ) = { \pmb u } _ { j }$ pour tout $j \in \left\{ 1 , \ldots , p \right\} )$ ainsi que l 'isomorphisme $\Phi$ de $\mathbb { K } ^ { n }$ dans F qui transforme $B _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } }$ en $\boldsymbol { B } _ { F }$ (c'est-à-dire : $\Phi ( f _ { i } ) = \boldsymbol { v } _ { i }$ pour tout $i \in \{ 1 , \ldots , n \} )$ . Soit $j$ un entier entre 1 et $p .$ Calculons $( \Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 } ) ( { \boldsymbol { \mathsf { u } } } _ { j } )$ Utilisant que $\Psi ^ { - 1 } ( { \pmb u } _ { j } ) = { \pmb e } _ { j }$ 

$$
\left(\Phi \circ \varphi_ {\mathrm{c}} \circ \Psi^ {- 1}\right) (\boldsymbol {u} _ {j}) = \Phi \left[ \varphi_ {\mathrm{c}} \left(\Psi^ {- 1} (\boldsymbol {u} _ {j})\right) \right] = \Phi \left[ \varphi_ {\mathrm{c}} \left(\boldsymbol {e} _ {j}\right) \right].
$$

Ainsi , utilisant ( 14) , puis la linéarité de $\Phi _ { i }$ , 

$$
\left(\Phi \circ \varphi_ {c} \circ \Psi^ {- 1}\right) (\boldsymbol {u} _ {j}) = \Phi \left(\sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {f} _ {i}\right) = \sum_ {i = 1} ^ {n} a _ {i j} \Phi (\boldsymbol {f} _ {i}).
$$

Utilisant enfin que $\Phi ( f _ { i } ) = \boldsymbol { v } _ { i }$ pour tout $i \in \{ 1 , \ldots , n \}$ , on obtient : 

$$
\big (\Phi \circ \varphi_ {\mathrm{c}} \circ \Psi^ {- 1} \big) (\boldsymbol {u} _ {j}) = \sum_ {i = 1} ^ {n} a _ {i j} \boldsymbol {v} _ {i},
$$

d'où, en comparant avec ( 15) , $\big ( \Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 } \big ) ( { \pmb u } _ { j } ) = \varphi ( { \pmb u } _ { j } )$ . Les deux applications linéaires $\Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 }$ et $\varphi$ sont nécessairement identiques puisqu'elles agissent de la même manière sur les vecteurs de la base $\boldsymbol { B } _ { E }$ de $E .$ . On a donc montré l'égalité $\varphi = \Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 }$ , schématisée par 

$$
\begin{array}{c c c} & \varphi = \Phi \circ \varphi_ {\mathrm{c}} \circ \Psi^ {- 1} \\ E & \xrightarrow {} & F \\ \Psi^ {- 1} \Big \downarrow & & \uparrow \Phi . \\ \mathbb {K} ^ {p} & \xrightarrow {} & \mathbb {K} ^ {n} \\ & \varphi_ {\mathrm{c}} & \end{array}
$$

De $\varphi = \Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 }$ il vient rg $\varphi = \mathrm { r g } \left( \Phi \circ \varphi _ { \mathrm { c } } \circ \Psi ^ { - 1 } \right)$ . Rappelons que l'on ne change pas le rang d'une application linéaire en composant à droite et à gauche par deux applications linéaires bij ectives (voir la proposition 9 . 1 4 , page 399, et la remarque page 400) . Les deux applications <I> et $\Psi ^ { \bar { - } 1 }$ étant bijectives puisqu<sup>e</sup> ce sont des isomorphismes, on $\mathsf { a } : \mathrm { r g } \left( \Phi \circ \varphi _ { \mathsf { c } } \circ \Psi ^ { - 1 } \right) = \mathrm { r g } \varphi _ { \mathsf { c } }$ et donc $\mathbf { r g } \varphi = \mathbf { r g } \varphi \mathbf { { c } } ;$ établissant ainsi que 

$$
\mathrm{rg} \varphi = \mathrm{rgA}
$$

puisqu 'il a été établi plus haut que rg $\varphi _ { \mathrm { c } } = \mathrm { r g } \mathrm { A }$ 

$_ { 0 \mathrm { n } }$ est donc en mesure d'énoncer le résultat suivant. 

PROPOSITION 1 0 . 1 0 Soit A une matrice rectangulaire. Si r.p est une appli cation linéaire de E dans $F ,$ avec $E$ un OC- espace muni d 'une base $\scriptstyle B _ { E }$ et $F$ un OC-espace muni d 'une base $B _ { F }$ , telle que $\mathbf { A } = \mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi )$ alors 

$$
\operatorname{rg} \mathrm{A} = \operatorname{rg} \varphi .
$$

E n d'autres termes , la proposition 1 0 . 1 0 stipule que l e rang d 'une matrice est égal au rang de toute application linéaire dont elle est représentative. Réciproquement , on vérifie que le rang d'une application linéaire est égal au rang de n'importe quelle matrice associée. Cela sous-entend que le rang d 'une application linéaire $\varphi$ de $E$ dans $F$ peut s 'efectuer en calculant le rang de la matrice A associée à $\varphi$ relativement à deux bases $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ et que ce calcul ne dépend pas du choix des bases $\scriptstyle B _ { E }$ et $B _ { F }$ définissant A . 

## 10.3.3 Lien entre le rang d'une matrice et celui de sa transposée

Soit A une matrice rectangulaire de type $( n , p )$ . Le rang de la famille des p vecteurs-colonnes de A est égal au rang de la famille des n vecteurs-lignes de A puisque le rang d'une matrice et celui de sa transposée sont égaux : 

$$
\forall \mathrm{A} \in \mathrm{M} _ {n, p} (\mathbb {K}) \quad \operatorname{rg} \left(\mathrm{A}\right) = \operatorname{rg} \left(\mathrm{A} ^ {T}\right).
$$

Ce résultat est , pour l 'instant , admis . Il sera démontré plus loin (voir le corollaire 1 0 . 3 , page 472) . 

Ainsi, pour calculer le rang d 'une matrice A de type $( n , p )$ , on peut soit calculer le rang de la famille des n vecteurs-lignes $\mathrm { L } _ { 1 } , \ldots , \mathrm { L } _ { n }$ , soit calculer le rang de la famille des $p$ vecteurs-colonnes $\mathrm { C } _ { 1 } , \ldots , \mathrm { C } _ { p } ,$ , ce qu 'on écrit : 

$$
\operatorname{rg} \mathrm{A} = \operatorname{rg} \left(\mathrm{C} _ {1}, \dots , \mathrm{C} _ {p}\right) = \operatorname{rg} \left(\mathrm{L} _ {1}, \dots , \mathrm{L} _ {n}\right).
$$

Par exemple, calculons le rang de la matrice $\mathbf { A } \in \mathrm { M } _ { 3 , 4 } ( \mathbb { R } )$ définie par 

$$
A = \left( \begin{array}{c c c c} 1 & 1 & 1 & 2 \\ 1 & 2 & 0 & 1 \\ 1 & - 1 & 3 & 4 \end{array} \right).
$$

Commençons par calculer le rang de la famille des trois vecteurs-lignes $\mathrm { L } _ { 1 }$ $\mathrm { L } _ { 2 }$ et $\mathrm { L } _ { 3 }$ . En efectuant à partir de A les opérations élémentaires suivantes : $\mathrm { L } _ { 2 } \longleftarrow \mathrm { L } _ { 2 } - \mathrm { L } _ { 1 }$ et $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } - \mathrm { L } _ { 1 }$ (première étape) , puis $\mathrm { L } _ { 3 } \longleftarrow \mathrm { L } _ { 3 } + 2 \mathrm { L } _ { 2 }$ (deuxième étape) , on obtient les matrices $\mathbf { A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ suivantes : 

$$
\mathrm{A} _ {1} = \left( \begin{array}{c c c c} 1 & 1 & 1 & 2 \\ 0 & 1 & - 1 & - 1 \\ 0 & - 2 & 2 & 2 \end{array} \right) \quad \text {et} \quad \mathrm{A} _ {2} = \left( \begin{array}{c c c c} \framebox {1} & 1 & 1 & 2 \\ 0 & \framebox {1} & - 1 & - 1 \\ 0 & 0 & 0 & 0 \end{array} \right).
$$

Les deux premiers vecteurs-lignes $\mathrm { L } _ { 1 }$ et $\mathrm { L } _ { 2 }$ de $\mathbf { A } _ { 2 }$ font apparaître un système de zéros échelonnés et le vecteur-ligne $\mathrm { L } _ { 3 }$ de $\mathbf { A } _ { 2 }$ est nul. On en déduit que le rang de $\mathbf { A } _ { 2 }$ est égal à 2 , d 'où $\mathrm { r g } ( \mathrm { A } ) = 2$ 

Calculons à présent le rang de la famille des quatre vecteurs-colonnes $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 }$ $\mathrm { C } _ { 3 }$ et $\mathrm { C } _ { 4 }$ . Appliquons la méthode des zéros échelonnés cette fois-ci non pas sur les lignes mais sur les colonnes de A. En efectuant à partir de A les opérations élémentaires suivantes : $\mathrm { C } _ { 2 } \longleftarrow \mathrm { C } _ { 2 } - \mathrm { C } _ { 1 } , \mathrm { C } _ { 3 } \longleftarrow \mathrm { C } _ { 3 } - \mathrm { C } _ { 1 }$ et $\mathrm { C } _ { 4 } \longleftarrow \mathrm { C } _ { 4 } - 2 \mathrm { C } _ { 1 }$ (première étape) , puis $\mathrm { C } _ { 3 } \longleftarrow \mathrm { C } _ { 3 } + \mathrm { C } _ { 2 }$ et $\mathrm { C } _ { 4 } \longleftarrow \mathrm { C } _ { 4 } + \mathrm { C } _ { 2 }$ (deuxième étape) , on obtient les matrices $\mathbf { A } _ { 1 } ^ { \prime }$ et ${ \bf A } _ { 2 } ^ { \prime }$ suivantes : 

$$
\mathrm{A} _ {1} ^ {\prime} = \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 1 & 1 & - 1 & - 1 \\ 1 & - 2 & 2 & 2 \end{array} \right) \quad \text {et} \quad \mathrm{A} _ {2} ^ {\prime} = \left( \begin{array}{c c c c} \boxed {1} & 0 & 0 & 0 \\ 1 & \boxed {1} & 0 & 0 \\ 1 & - 2 & 0 & 0 \end{array} \right).
$$

Les vecteurs-colonnes $\mathrm { C } _ { 3 }$ et $\mathrm { C _ { 4 } }$ de ${ \bf A } _ { 2 } ^ { \prime }$ sont nuls et les vecteurs-colonnes $\mathrm { C } _ { 1 }$ et $\mathrm { C } _ { 2 }$ de ${ \bf A } _ { 2 } ^ { \prime }$ font apparaître un système de zéros échelonnés. Ainsi $\mathbf { r g } ( \mathsf { A } _ { 2 } ^ { \prime } ) = 2$ et on retrouve que $\mathrm { r g } ( \mathrm { A } ) = 2$ 

## 10.4 Matrices carrées inversibles

## 10.4.1 Définition d'une matrice inversible

DÉFINITION 10.14 Soit A une matrice carrée d'ordre n sur K.
✗ On dit que A est inversible (on dit aussi régulière) s'il existe une matrice carrée d'ordre n sur K, notée A $^{-1}$ et appelée matrice inverse de A, telle que
A $^{-1}$ × A = I $_{n}$ et    A × A $^{-1}$ = I $_{n}$ .
On note GL $_{n}$ (K) l'ensemble des matrices inversibles d'ordre n.
✗ Lorsqu'une matrice carrée n'est pas inversible, on dit qu'elle est singulière. 

Cela $\mathbf { n ^ { \prime } a }$ pas de sens de parler de matrice inversible pour des matrices non carrées. Observons $\mathrm { \ q u ^ { \prime } e n }$ notant $\mathsf { A } ^ { - 1 }$ la matrice inverse de A , cela sous-entend son unicité, ce dont on se convainc facilement. En efet , supposons que A soiLa une matrice d'ordre n et qu'elle admette deux matrices inverses $\mathsf { A } ^ { \prime }$ et $\mathrm { A } ^ { \prime \prime }$ . matrice A admettant $\mathsf { A } ^ { \prime }$ pour inverse, on a alors 

$$
\mathbf {A} \times \mathbf {A} ^ {\prime} = \mathbf {I} _ {n}.
$$

Multiplions à gauche cette égalité par $\mathrm { A } ^ { \prime \prime }$ . On obtient : 

$$
\mathbf {A} ^ {\prime \prime} \times (\mathbf {A} \times \mathbf {A} ^ {\prime}) = \mathbf {A} ^ {\prime \prime},
$$

ou encore, la multiplication des matrices étant associative, 

$$
\left(\mathrm{A} ^ {\prime \prime} \times \mathrm{A}\right) \times \mathrm{A} ^ {\prime} = \mathrm{A} ^ {\prime \prime},
$$

d'où, en tenant compte de l'égalité $\mathbf { A } ^ { \prime \prime } \times \mathbf { A } = \mathbf { I } _ { n }$ (puisque A admet auss $\mathrm { A } ^ { \prime \prime }$ pour inverse) , 

$$
\mathrm{A} ^ {\prime} = \mathrm{A} ^ {\prime \prime}.
$$

Ceci démontre l'unicité de l'inverse de A et autorise la notation employée. 

R<sub>e</sub>marque Soit A une matrice d'ordre n sur 

- S 'il existe une matrice B d 'ordre n sur lK telle que $\mathbf { B } \times \mathbf { A } = \mathbf { I } _ { n }$ alors on peut en déduire directement que A est inversible (son inverse est alors la matrice B) et il n 'est pas nécessaire dans ce cas-là de vérifier l'autre égalité à savoir que ${ \sf A } \times { \sf B } = { \sf I } _ { n }$ 

- De même, s'il existe une matrice B d'ordre n sur lK telle que ${ \sf A } \times { \sf B } = { \sf I } _ { n }$ alors on peut aussi en déduire directement que A est inversible, son inverse étant la matrice B, et il n 'est pas nécessaire cette fois-ci de vérifier l'égalité $\mathbf { B } \times \mathbf { A } = \mathbf { I } _ { n }$ 

Nous admettons pour l'instant ces deux résultats. Une démonstration en sera donnée plus loin (voir page 455) . 

Revenons un instant sur la définition d'une matrice inversible. Comprenons nous bien . La propriété d'inversibilité d 'une matrice carrée� $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ d'ordre n équivaut à l'existence de $n ^ { 2 }$ scalaires $a _ { i j } ^ { \prime } , 1 \leqslant i , j \leqslant n$ (ce sont les coeficients de la matrice inverse de A) vérifiant : 

$$
\left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n n} \end{array} \right) \left( \begin{array}{c c c c} a _ {1 1} ^ {\prime} & a _ {1 2} ^ {\prime} & & a _ {1 n} ^ {\prime} \\ a _ {2 1} ^ {\prime} & a _ {2 2} ^ {\prime} & & a _ {2 n} ^ {\prime} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} ^ {\prime} & a _ {n 2} ^ {\prime} & & a _ {n n} ^ {\prime} \end{array} \right) = \left( \begin{array}{c c c c} 1 & 0 & & 0 \\ 0 & 1 & & \vdots \\ \vdots & \ddots & \ddots & 0 \\ 0 & \dots & 0 & 1 \end{array} \right)
$$

ou , de manière équivalente (d'après les règles de calcul sur les matrices) , vérifiant les $n ^ { 2 }$ équations suivantes : 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} \quad \sum_ {k = 1} ^ {n} a _ {i k} a _ {k j} ^ {\prime} = \delta_ {i j}\tag{16}
$$

où on rappelle que $\delta _ { i j }$ , désignant le symbole de Kronecker, est défini par. - 

$$
\delta_ {i j} = \left\{ \begin{array}{l l} 1 \text {si} i = j \\ 0 \text {si} i \neq j \end{array} \right.
$$

pour tous i , j appartenant à $\{ 1 , \ldots , n \}$ . Déterminer l'inverse d'une matrice d'ordre n revient donc à résoudre un système de $n ^ { 2 }$ équations à $n ^ { 2 }$ inconnues, ce qui peut vite conduire à des calculs longs et générer de multiples erreurs d'étourderie . D 'ailleurs , mis à part la lourdeur des calculs , se lancer directement dans le calcul de l'inverse d'une matrice peut s'avérer être une perte de temps . . . car la matrice en question n 'est peut-être pas inversible ! Nous verrons à la proposition 1 0 . 1 3 une condition nécessaire et sufisante d 'inversibilité� � d'une matrice (et donc de l'existence des coeficients $a _ { i j } ^ { \prime } , 1 \leqslant i , j \leqslant n )$ . Nous verrons aussi en page 46 1 comment ramener le calcul des $n ^ { 2 }$ coeficients de $\mathsf { A } ^ { - 1 }$ (lorsque celle-ci existe, bien sûr ! ) à la résolution $\mathrm { d } ^ { \prime } \mathrm { u n }$ unique système linéaire de n équations à n inconnues. 

## Cas des matrices diagonales

Cherchons à quelle condition une matrice diagonale A est inversible, et le ca<sub>s</sub> échéant , calculons sa matrice inverse. Posons $\mathrm { A } = \operatorname { d i a g } \left( a _ { 1 1 } , a _ { 2 2 } , \dotsc , a _ { n n } \right)$ . La matrice A étant diagonale, $a _ { i j } = 0$ si $i \neq j$ . En tenant compte de ce résultat ( 1 6 ) se simplifie comme suit 

$$
\forall (i, j) \in \{1, \dots , n \} \times \{1, \dots , n \} a _ {i i} \times a _ {i j} ^ {\prime} = \delta_ {i j}.
$$

Intéressons-nous en particulier aux relations pour lesquelles $i = j$ . On a : 

$$
a _ {i i} \times a _ {i i} ^ {\prime} = 1
$$

pour tout $i \in \{ 1 , \ldots , n \}$ ou encore, de manière équivalente, $a _ { i i } \neq 0 , a _ { i i } ^ { \prime } \neq 0$ et $a _ { i i } ^ { \prime } = 1 / a _ { i i }$ pour tout $i \in \{ 1 , \ldots , n \}$ . Intéressons-nous à présent aux relations pour lesquelles $i \neq j$ . Soit $i \in \{ 1 , \ldots , n \}$ . On a : 

$$
a _ {i i} \times a _ {i j} ^ {\prime} = 0
$$

pour tout $j \in \left\{ 1 , \ldots , n \right\} \setminus \left\{ i \right\}$ . On a donc $a _ { i j } ^ { \prime } = 0$ pour tout $j \in \left\{ 1 , \ldots , n \right\} \backslash \{ i \}$ puisque $a _ { i i } \neq 0$ . On a ainsi démontré le résultat suivant : une condition nécessaire et sufisante pour qu'une matrice diagonale soit inversible est que tous ses coeficients diagonaux soient non nuls et $\mathbf { \bar { A } } ^ { - 1 } = \operatorname { d i a g } \left( a _ { 1 1 } ^ { - 1 } , a _ { 2 2 } ^ { - 1 } , \ldots , a _ { n n } ^ { - 1 } \right)$ . Par exemple, la matrice diagonale 

$$
\mathrm{A} = \left( \begin{array}{c c c} \sqrt {2} & 0 & 0 \\ 0 & 1 + 2 \mathrm{i} & 0 \\ 0 & 0 & 1 / 3 \end{array} \right)
$$

est inversible (puisque ses éléments diagonaux sont tous non nuls) et on a 

$$
A ^ {- 1} = \left( \begin{array}{c c c} 1 / \sqrt {2} & 0 & 0 \\ 0 & 1 / (1 + 2 \mathrm{i}) & 0 \\ 0 & 0 & 3 \end{array} \right).
$$

Il ne faut cependant pas se laisser griser par ce résultat , ni même se laisser abuser par la terminologie employée : à l'exception des matrices diagonales, les coeficients de la matrice inverse de A ne sont pas, en général, les inverses des coeficients de la matrice A. Il n'y a pas de lien immédiat entre les coeficients de $\mathsf { A } ^ { - 1 }$ et ceux de A. Ainsi, ce n'est pas parce qu'une matrice possède un ou plu sieurs coeficients nuls qu'elle est nécessairement singulière. Réciproquement, une matrice dont tous les coeficients sont non nuls n 'est pas nécessairement inversible. Les deux exemples donnés ci-dessous illustrent cela 

## Exemples

1 . $\begin{array} { r } { \mathsf { A } = \left( \begin{array} { r r r } { 1 } & { 1 } & { 1 } \\ { 0 } & { - 1 } & { 1 } \\ { - 1 } & { 0 } & { 1 } \end{array} \right) } \end{array}$ est inversible et $\mathsf { A } ^ { - 1 } = \frac { 1 } { 3 } \left( \begin{array} { r r r } { 1 } & { 1 } & { - 2 } \\ { 1 } & { - 2 } & { 1 } \\ { 1 } & { 1 } & { 1 } \end{array} \right)$ car 

$$
\left( \begin{array}{c c c} 1 / 3 & 1 / 3 & - 2 / 3 \\ 1 / 3 & - 2 / 3 & 1 / 3 \\ 1 / 3 & 1 / 3 & 1 / 3 \end{array} \right) \left( \begin{array}{c c c} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

2. $\mathbf { A } = { \left( \begin{array} { l l } { 1 } & { 1 } \\ { 1 } & { 1 } \end{array} \right) }$ n’est pas inversible. Supposons en effet qu’elle le soit, c’est-à-dire qu’il existe une matrice $\left( \begin{array} { c c } { { a _ { 1 1 } ^ { \prime } } } & { { a _ { 1 2 } ^ { \prime } } } \\ { { a _ { 2 1 } ^ { \prime } } } & { { a _ { 2 2 } ^ { \prime } } } \end{array} \right)$ telle que 

$$
\left( \begin{array}{c c} 1 & 1 \\ 1 & 1 \end{array} \right) \left( \begin{array}{c c} a _ {1 1} ^ {\prime} & a _ {1 2} ^ {\prime} \\ a _ {2 1} ^ {\prime} & a _ {2 2} ^ {\prime} \end{array} \right) = \left( \begin{array}{c c} 1 & 0 \\ 0 & 1 \end{array} \right),
$$

ou, de manière équivalente, telle que 

$$
\left\{ \begin{array}{l c l} a _ {1 1} ^ {\prime} + a _ {2 1} ^ {\prime} & = & 1 \\ a _ {1 1} ^ {\prime} + a _ {2 1} ^ {\prime} & = & 0 \\ a _ {1 2} ^ {\prime} + a _ {2 2} ^ {\prime} & = & 0 \\ a _ {1 2} ^ {\prime} + a _ {2 2} ^ {\prime} & = & 1 \end{array} \right..
$$

Un tel système est bien sûr impossible (par exemple, retrancher la deuxième équation à la première conduit à une absurdité), ce qui montre que A n’est pas inversible. 

Remarque Soient A une matrice d’ordre n inversible et $\mathsf { A } ^ { - 1 }$ son inverse. Comme nous l'avons déjà souligné, le calcul des coefficients de $\mathsf { A } ^ { - 1 }$ nécessite, en théorie, la résolution d’un système de $n ^ { 2 }$ équations à $n ^ { 2 }$ inconnues, ce qui peut sembler vite insurmontable, même pour des valeurs de n petites, car source de multiples erreurs lors des calculs! Fort heureusement, on remarque $( \mathbf { s } ^ { \prime } \mathbf { e n }$ convaincre) que l’équation matricielle : 

$$
\mathrm{A} \times \mathrm{A} ^ {- 1} = \mathrm{I} _ {n}
$$

dont l’inconnue est la matrice $\mathsf { A } ^ { - 1 }$ , se décompose en n équations matricielles : 

$$
\forall j \in \{1, \dots , n \} \quad \mathrm{AC} _ {j} ^ {\prime} = \mathrm{I} _ {n} ^ {(j)}
$$

où $\mathrm { C } _ { j } ^ { \prime }$ désigne la j-ième colonne de $\mathsf { A } ^ { - 1 }$ et $\mathbb { I } _ { n } ^ { ( j ) }$ désigne la j-ième colonne de $\mathrm { I } _ { n }$ Supposons A inversible. Notons $\mathrm { ~ \bf ~ A ~ } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ et $\mathsf { A } ^ { - 1 } = ( a _ { i j } ^ { \prime } ) _ { 1 \leqslant i , j \leqslant n }$ . Le calcul de $\mathsf { A } ^ { - 1 }$ peut donc être mené en résolvant successivement, pour $j$ variant de 1 à n, 

$$
\left( \begin{array}{c c c c} a _ {1 1} & & a _ {1 j} & & a _ {1 n} \\ \vdots & & \vdots & & \vdots \\ a _ {i 1} & & a _ {i j} & & a _ {i n} \\ \vdots & & \vdots & & \vdots \\ a _ {n 1} & & a _ {n j} & & a _ {n n} \end{array} \right) \left( \begin{array}{c} a _ {1 j} ^ {\prime} \\ \vdots \\ a _ {i j} ^ {\prime} \\ \vdots \\ a _ {n j} ^ {\prime} \end{array} \right) = \left( \begin{array}{c} \vdots \\ 0 \\ 1 \\ 0 \\ \vdots \end{array} \right) \longleftarrow j \text {-ième ligne}
$$

dont les inconnues sont les n scalaires $a _ { 1 j } ^ { \prime } , \ldots , a _ { n j } ^ { \prime }$ (ce sont les coefficients de la j-ième matrice-colonne extraite de $\mathbf { A } ^ { - 1 } )$ ). À titre d’exemple, considérons la matrice inversible suivante : 

$$
A = \left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & - 1 & - 2 \\ 0 & - 1 & - 2 \end{array} \right).
$$

La détermination des coeficients de la première colonne de $\mathrm { A } ^ { - 1 }$ se ramène à la résolution du système : 

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & - 1 & - 2 \\ 0 & - 1 & - 2 \end{array} \right) \left( \begin{array}{c} a _ {1 1} ^ {\prime} \\ a _ {2 1} ^ {\prime} \\ a _ {3 1} ^ {\prime} \end{array} \right) = \left( \begin{array}{c} 1 \\ 0 \\ 0 \end{array} \right)
$$

qui impose $a _ { 1 1 } ^ { \prime } = 0 , a _ { 2 1 } ^ { \prime } = 1 , a _ { 3 1 } ^ { \prime } = - 1 / 2$ . Les coeficients de la deuxième colonne de $\mathrm { A } ^ { - 1 }$ vérifient : 

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & - 1 & - 2 \\ 0 & - 1 & - 2 \end{array} \right) \left( \begin{array}{c} a _ {1 2} ^ {\prime} \\ a _ {2 2} ^ {\prime} \\ a _ {3 2} ^ {\prime} \end{array} \right) = \left( \begin{array}{c} 0 \\ 1 \\ 0 \end{array} \right).
$$

On obtient $a _ { 1 2 } ^ { \prime } = 1 , a _ { 2 2 } ^ { \prime } = 0 , a _ { 3 2 } ^ { \prime } = 0 .$ . Enfin , les coeficients de la troisième colonne de $\mathrm { A } ^ { \bar { - 1 } }$ vérifient : 

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & - 1 & - 2 \\ 0 & - 1 & - 2 \end{array} \right) \left( \begin{array}{c} a _ {1 3} ^ {\prime} \\ a _ {2 3} ^ {\prime} \\ a _ {3 3} ^ {\prime} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ 1 \end{array} \right).
$$

O n obtient $a _ { 1 3 } ^ { \prime } = - 1 , a _ { 2 3 } ^ { \prime } = 0 , a _ { 3 3 } ^ { \prime } = - 1 / 2$ . D 'où 

$$
\mathrm{A} ^ {- 1} = \left( \begin{array}{c c c} {0} & {1} & {- 1} \\ {1} & {0} & {0} \\ {- \frac {1}{2}} & {0} & {- \frac {1}{2}} \end{array} \right).
$$

Il est évident que cette méthode s'avère vite lourde à utiliser dès que n dit . Nous donnerons plus loin (voir en page 461) une alternative, basée sur l'interprétation d'une matrice inversible comme une matrice de passage. Cette nouvelle méthode sera plus rapide car elle ne nécessitera la résolution que d'un seul système de n équations à n inconnues (contre la résolution de n systèmes de n équations à n inconnues pour la méthode exposée ci-dessus) 

## 10.4.2 Propriétés

PROPOSITION 10.11 )< Si une matrice carrée A est inversible alors sa matrice inverse est elle-même inversible et $( \mathbf { A } ^ { - 1 } ) ^ { - 1 } = \mathbf { A }$ 

)< Si A et B sont deux matrices carrées inversibles du même ordre, alors la matrice produit A x B est inversible et $( \mathtt { A } \times \mathtt { B } ) ^ { - 1 } = \mathtt { B } ^ { - 1 } \times \mathtt { A } ^ { - 1 }$ 

)< Si une matrice carrée A est inversible alors sa matrice transposée est ellemême inversible $e t ^ { ( 4 ) } \left( \mathrm { A } ^ { T } \right) ^ { - 1 } = \left( \mathrm { A } ^ { - 1 } \right) ^ { T }$ 

Démonstration Soit A une matrice inversible. D 'après la définition 10. 14, il est clair que la matrice inverse de A est elle-même inversible , son inverse étant la matrice A. Montrons maintenant la deuxième propriété. Considérons deux matrices A et B inversibles et d 'ordre n. On vérifie : 

$$
\begin{array}{r c l} (B ^ {- 1} \times A ^ {- 1}) \times (A \times B) & = & B ^ {- 1} \times (A ^ {- 1} \times A) \times B \quad \text {car} \times \text {est associative} \\ & = & B ^ {- 1} \times I _ {n} \times B \quad \text {car} A ^ {- 1} \text {est l'inverse de A} \\ & = & B ^ {- 1} \times B = I _ {n} \quad \text {car} B ^ {- 1} \text {est l'inverse de B}. \end{array}
$$

D 'après l a remarque efectuée pageA $^ { 4 4 9 , }$ o n e n déduit directement que l a matrice $\mathsf { A } \times \mathsf { B }$ est inversible (son inverse est alors la matrice $\mathbf { B } ^ { - 1 } \times \mathbf { A } ^ { - 1 } )$ et il n 'est pas nécessaire de vérifier l'égalité $( \mathtt { A } \times \mathtt { B } ) \times ( \mathtt { B } ^ { - 1 } \times \mathtt { A } ^ { - 1 } ) = \mathtt { I } _ { n }$ . Montrons enfin la troisième propriété. Soit A une matrice carrée inversible d 'ordre n. En passant à la transposition dans l'égalité $\mathbf { A } ^ { - 1 } \times \mathbf { A } = \mathbf { I } _ { n }$ , et en tenant compte que $( \operatorname { I } _ { n } ) ^ { T } = \operatorname { I } _ { n }$ on obtient : 

$$
\mathrm{A} ^ {T} \times (\mathrm{A} ^ {- 1}) ^ {T} = \mathrm{I} _ {n}.
$$

On en déduit que $\mathsf { A } ^ { T }$ est inversible et que son inverse est $\left( \mathbf { A } ^ { - 1 } \right) ^ { T } . ^ { ( 5 ) }$ 

## Structure de groupe pour $\bigl ( \mathrm { G L } _ { n } ( \mathbb { K } ) , \times \bigr )$

L'ensemble des matrices inversibles d 'ordre n est inclus dans celui des matrices carrées d 'ordre n. La loi x (qui est une loi interne sur $\mathrm { M } _ { n } ( \mathbb { K } ) )$ induit sur ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ une loi interne puisque, d'après la proposition 1 0 . 1 1 , le produit de deux matrices inversibles est encore une matrice inversible. On vérifie les propriétés suivantes. 

- La loi x est associative sur ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ puisqu 'elle l'est sur $\mathrm { M } _ { n } ( \mathbb { K } )$ 

- La matrice ${ \mathrm { I } } _ { n } ,$ qui est l'élément neutre de $\mathrm { M } _ { n } ( \mathbb { K } )$ pour la loi x , est inversible et on a ${ \mathrm { I } } _ { n } ^ { - 1 } = { \mathrm { I } } _ { n }$ . C 'est aussi l'élément neutre de ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ pour la loi induite x . 

Toute matrice A de ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ possède un symétrique pour la loi $\times . \mathrm { { \ C } ^ { \bullet } \mathrm { { e s t } } }$ la matrice inverse $\mathsf { A } ^ { - 1 }$ puisque $\mathsf { A } ^ { - 1 }$ appartient à ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ et vérifie : 

$$
\mathrm{A} ^ {- 1} \times \mathrm{A} = \mathrm{A} \times \mathrm{A} ^ {- 1} = \mathrm{I} _ {n}.
$$

Attention, la multiplication n 'est pas commutative sur= ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ sauf bien sûr pour $n = 1$ . Par conséquent , muni de la multiplication , l'ensemble= ${ \mathrm { G L } } _ { n } ( \mathbb { K } )$ possède une structure de groupe non commutatif (sauf pour $n = 1 )$ . L'ensemble structuré $( \mathrm { G L } _ { n } ( \mathbb { K } ) , \times )$ est appelé groupe linéaire d'ordre n sur le corps lK $( \mathrm { d } ^ { \prime } \mathrm { o } \dot { \mathrm { u } }$ les initiales) . 

## La matrice associée une application linéaire bijective est-elle inversible ?

La réponse est « oui ». Pour s 'en convaincre, considérons une matrice A carrée d 'ordre $n ,$ deux OC-espaces vectoriels E, F, munis des bases respectives $B _ { E }$ $\boldsymbol { B } _ { F }$ , et une application linéaire $\varphi$ de $E$ dans $F$ telle que $\mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi ) = \mathrm { A }$ ce qui suppose que $E$ et $F$ soient tous les deux de dimension n (puisque A est d 'ordre $n )$ . Supposons l'application linéaire $\varphi$ bijective. Il existe alors une application $\varphi ^ { - 1 }$ (nécessairement linéaire puisque $\varphi$ l 'est) de $F$ dans $E$ telle que 

$$
\varphi^ {- 1} \circ \varphi = \mathrm{id} _ {E} \quad \text { et } \quad \varphi \circ \varphi^ {- 1} = \mathrm{id} _ {F}.
$$

Écrivons l'une de ces deux égalités fonctionnelles (disons la première) sous forme matricielle. D 'après la proposition 1 0 . 8 , 

$$
\mathrm{Mat} _ {\mathcal {B} _ {E}} (\varphi^ {- 1} \circ \varphi) = \mathrm{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {E}} (\varphi^ {- 1}) \times \mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi).
$$

Ainsi, puisque Ma ${ \boldsymbol { \cdot } } { \boldsymbol { B } } _ { E } { \big ( } { \mathrm { i d } } _ { E } { \big ) } = { \mathrm { I } } _ { n }$ l'égalité fonctionnelle $\varphi ^ { - 1 } \circ \varphi = \mathrm { i d } _ { E } \ : \mathrm { s } ^ { \prime } \mathrm { e c r i t }$ matriciellement comme suit : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {E}} (\varphi^ {- 1}) \times \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) = I _ {n}.
$$

On en déduit que la matrice associée à l'isomorphisme $\varphi$ relativement aux bases $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ est inversible et que son inverse est la matrice associée à l 'isomorphisme réciproque $\varphi ^ { - 1 }$ relativement aux bases $\boldsymbol { B } _ { F }$ et $\scriptstyle B _ { E }$ et 

$$
\left[ \mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \right] ^ {- 1} = \mathrm{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {E}} (\varphi^ {- 1}).
$$

Il est à noter l 'inversion de l 'ordre des bases . On retiendra ce résultat grâce schéma suivant : 

$$
(E, \mathcal {B} _ {E}) \xrightarrow [ \text {Mat} _ {\mathcal {B} _ {F} , \mathcal {B} _ {E}} (\varphi^ {- 1}) ]{\operatorname{Mat} _ {\mathcal {B} _ {E} , \mathcal {B} _ {F}} (\varphi)} (F, \mathcal {B} _ {F}).
$$

Réciproquement, o n vérifie que s i l a matrice associée à une application linéaire $\varphi$ de $E$ dans $F ,$ relativement à des bases quelconques $\scriptstyle B _ { E }$ de $E$ et $\boldsymbol { B } _ { F }$ de $F ,$ , est inversible, alors l ' application $\varphi$ est bijective. On a alors le résultat suivant . 

PROPOSITION 1 0 . 1 2 Une application linéaire <p d 'un OC-espace E de dimen sion finie dans un OC-espace $F$ de m €me dimension est bijective si et seulemen $^ { s i , }$ la matrice carrée associée à <p relativement à des bases quelconques $\scriptstyle B _ { E }$ de $E$ et $\boldsymbol { B } _ { F }$ de $F _ { \mathrm { { : } } }$ , est inversible. Si $\varphi$ est bijective alors 

$$
\left[ \mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \right] ^ {- 1} = \mathrm{Mat} _ {\mathcal {B} _ {F}, \mathcal {B} _ {E}} (\varphi^ {- 1})
$$

$e t ,$ en particulier, lorsque $E = F$ et ${ \boldsymbol { \it B } } _ { E } = { \boldsymbol { \it B } } _ { F } \overset { n o t . } { = } { \boldsymbol { \it B } } _ { \mathrm { . } }$ 

$$
\left[ \mathrm{Mat} _ {\mathcal {B}} (\varphi) \right] ^ {- 1} = \mathrm{Mat} _ {\mathcal {B}} (\varphi^ {- 1}).
$$

Remarque Soit A une matrice carrée d'ordre n sur OC. Il est maintenant aisé de montrer que l'existence d'une matriceB $\mathrm { B , }$ carrée d'ordre n sur OC, telle que $\mathbf { B } \times \mathbf { A } = \mathbf { I } _ { n }$ , permet de conclure directement que A est inversible, son inverse <sub>é</sub>tant la matrice B, sans devoir vérifier que $\mathbf { A } \times \mathbf { B } = \mathbf { I } _ { n }$ . Pour cela, considérons <sub>l</sub>es endomorphismes $\varphi _ { \mathbf { c } }$ et $\psi _ { \mathrm { c } }$ de $\mathbb { K } ^ { n }$ canoniquement associés, respectivement , aux matrices A et B , et désignons par $B _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } }$ . la base canonique de $\mathbb { K } ^ { n }$ . Alors , <sub>l'</sub>égalité matricielle $\mathbf { B } \times \mathbf { A } = \mathrm { I } _ { n } { \mathrm { ~ } } \mathbf { s } ^ { \prime } { \mathrm { e c r i t } }$ 

$$
\underbrace {\operatorname{Mat} (\psi_ {c} , \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {c})} _ {\text { B }} \times \underbrace {\operatorname{Mat} (\varphi_ {c} , \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {c})} _ {\text { A }} = \underbrace {\operatorname{Mat} (\mathrm{id} _ {\mathbb {K} ^ {n}} , \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {c})} _ {\text { I } _ {n}}
$$

et, passant aux applications linéaires , devient : 

$$
\psi_ {\mathrm{c}} \circ \varphi_ {\mathrm{c}} = \mathrm{id} _ {\mathbb {K} ^ {n}}.
$$

Rappelons que l 'identité est bijective. Elle est donc en particulier injective. L'application composée $\psi _ { \mathsf { c } } \circ \varphi _ { \mathsf { c } }$ est injective puisqu 'elle est égale à l'identité. On en déduit que $\varphi _ { \mathsf { c } }$ est injective (voir la remarque page 43) . Elle est donc bijective car pour un endomorphisme d'un OC-espace vectoriel de dimension finie, les propriétés d 'injectivité, de surjectivité et de bijectivité sont équivalentes. De $\psi _ { \mathrm { c } } \circ \varphi _ { \mathrm { c } } = \mathrm { i d } _ { \mathbb { K } ^ { \prime } }$ n il vient (voir la remarque page 46) : 

$$
\varphi_ {\mathrm{c}} ^ {- 1} = \psi_ {\mathrm{c}}
$$

et, revenant aux matrices associées, 

$$
\operatorname{Mat} \left(\varphi_ {\mathrm{c}} ^ {- 1}, \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {\mathrm{c}}\right) = \underbrace {\operatorname{Mat} \left(\psi_ {\mathrm{c}} , \mathcal {B} _ {\mathbb {K} ^ {n}} ^ {\mathrm{c}}\right)} _ {\text {B}}.
$$

Utilisant alors que Mat $\left( \varphi _ { \mathrm { c } } ^ { - 1 } , \mathcal { B } _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } } \right) = \left[ \mathrm { M a t } ( \varphi _ { \mathrm { c } } , \mathcal { B } _ { \mathbb { K } ^ { n } } ^ { \mathrm { c } } ) \right] ^ { - 1 } = \mathrm { A } ^ { - 1 }$ , on obtient : 

$$
\mathbf {A} ^ {- 1} = \mathbf {B}.
$$

On démontrerait selon le même modèle que l 'existence d'une matriceB ${ \mathrm { B } } \in { \mathrm { M } } _ { n } ( \mathbb { K } )$ telle que $\mathbf { A } \times \mathbf { B } = \mathbf { I } _ { n }$ permet de conclure directement que A est inversible et que $\mathbf { A } ^ { - 1 } = \mathbf { B } ,$ sans même devoir vérifier que $\mathbf { B } \times \mathbf { A } = \mathbf { I } _ { n }$ 

Isomorphisme de groupes entre $\left( \mathcal { G L } _ { \mathbb { K } } ( E ) , \circ \right)$ et $\bigl ( \mathrm { G L } _ { n } ( \mathbb { K } ) , \times \bigr )$ 

Soit E un OC-espace vectoriel de dimension n. Étant donnée une base B fixéeE, de $E ,$ il est clair que l ' application : 

$$
\begin{array}{r c l} \operatorname{Mat} _ {\mathcal {B}}: \mathcal {G L} _ {\mathbb {K}} (E) & \longrightarrow & \operatorname{GL} _ {n} (\mathbb {K}) \\ \varphi & \longmapsto & \operatorname{Mat} _ {\mathcal {B}} (\varphi) \end{array}
$$

définit une bijection . De plus , d'après la proposition 10.8, pour tous $\varphi , \psi$ appartenant à $\mathcal { G L } _ { \mathbb { K } } ( E )$ , 

$$
\operatorname{Mat} _ {\mathcal {B}} (\psi \circ \varphi) = \operatorname{Mat} _ {\mathcal {B}} (\psi) \times \operatorname{Mat} _ {\mathcal {B}} (\varphi).
$$

Ainsi, MatB définit un isomorphisme de l'ensemble structuré $( \mathcal G \mathcal L _ { \mathbb K } ( E ) , \circ )$ dans l'ensemble structuré $\left( \mathrm { { G L } } _ { n } ( \mathbb { K } ) , \times \right)$ . Puisque ces derniers possèdent des structures de groupes (non commutatifs sauf pour $n = 1 )$ , l 'isomorphisme $\mathbf { M a t } _ { B }$ est qualifié d'isomorphisme de groupes. 

Donnons à présent une caractérisation d'une matrice inversible. 

PROPOSITION 10.13 Une condition nécessaire et sufisante pour qu 'une matrice soit inversible est que son rang soit égal à son ordre. Autrement dit, pour toute matrice A carrée d 'ordre n sur JK, 

$$
\mathrm{A} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \Longleftrightarrow \quad \operatorname{rg} \mathrm{A} = n.
$$

Démonstration Soit E un OC-espace vectoriel de dimension n muni d'une base B. Considérons l'endomorphisme $\varphi$ de $E$ dont la matrice associée relativement à B est A. D ' après la proposition 1 0 . 1 2 , 

$$
\mathrm{A} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \Longleftrightarrow \quad \varphi \in \mathcal {G L} _ {\mathbb {K}} (E).\tag{17}
$$

D 'après la proposition 9 . 1 3 (voir page 397) , une condition nécessaire et suffisante pour que l'application $\varphi$ soit bijective est que son rang soit égal à la dimension de l'espace E. Autrement dit, 

$$
\varphi \in \mathcal {G L} _ {\mathbb {K}} (E) \quad \Longleftrightarrow \quad \operatorname{rg} \varphi = n.\tag{18}
$$

En regroupant les deux équivalences ( 1 7) et ( 18) , et en tenant compte que le rang de l'endomorphisme $\varphi$ est égal à celui de la matrice A (d'après la proposition 10. 10) , on obtient l'équivalence suivante : 

$$
\mathrm{A} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \Longleftrightarrow \quad \operatorname{rg} \mathrm{A} = n,
$$

ce qui termine la démonstration. 

## Exemples

1. La matdce $\left( \begin{array} { r r r } { { 1 } } & { { 1 } } & { { 1 } } \\ { { 0 } } & { { - 1 } } & { { 1 } } \\ { { - 1 } } & { { 0 } } & { { 1 } } \end{array} \right)$ est invccsible cax son rnng "' 3 . 

2 . La matrice $\left( \begin{array} { l l } { 1 } & { 1 } \\ { 1 } & { 1 } \end{array} \right)$ n 'est pas inversible car son rang est 1 . 

La proposition suivante est la version matricielle de la proposition 9 . 1 4 . co<sup>J</sup> Elle stipule que l 'on ne change pas le rang d'une matrice lorsque l'on multiplie <sup>à</sup> gauche et/ou à droite cette matrice par une matrice inversible. 

PROPOSITION 10.14 Soit A une matrice de type $(n,p)$ sur K.
✗ Si B ∈ GL $_{n}$ (K) alors rg(B × A) = rg A.
✗ Si C ∈ GL $_{p}$ (K) alors rg(A × C) = rg A.
✗ Si B ∈ GL $_{n}$ (K) et C ∈ GL $_{p}$ (K) alors rg(B × A × C) = rg A. 

Démonstration La démonstration de chacune des deux propriétés est immé diate. Il sufit de considérer les applications linéaires canoniquement associées à chacune des matrices et d'utiliser les résultats de la proposition 9 . 14. La ré- daction est laissée en exercice. Il est à noter que la troisième propriété se déduitD des deux premières. □ 

## 10.5 Changement de bases

Nous avons vu au paragraphe 1 0 . 2 . 1 comment représenter sous forme matricielle une application linéaire $\varphi$ de E dans $F$ relativement à deux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ , la première base, $\boldsymbol { B } _ { E }$ , appartenant à l'espace d e départ $E$ et l a seconde , $\boldsymbol { B } _ { F }$ , à l'espace d'arrivée ${ \cal F } . ^ { ( 7 ) }$ Le choix de ces deux bases étant arbitraire, l'utilisation de toutes autres bases $\mathcal { C } _ { E }$ de $E$ et $\scriptstyle { { \mathcal { C } } _ { F } }$ de $F$ est a priori acceptable. <sup><8l</sup> On a alors les deux représentations matricielles de $\varphi$ suivantes : 

<sub>-</sub> représentation relativement aux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { \mathcal { B } } _ { F } : \mathrm { M a t } _ { \boldsymbol { B } _ { E } , \boldsymbol { B } _ { F } } ( \varphi )$ 

- représentation relativement aux bases $\mathcal { C } _ { E }$ et $\mathcal { C } _ { F } : \mathrm { M a t } _ { { \mathcal { C } _ { E } } , { \mathcal { C } _ { F } } } ( \varphi )$ 

Ces deux matrices, bien que diférentes, représentent la même application linéaire, seules les bases de départ et d'arrivée difèrent . 

Une application linéaire possède ainsi autant de représentations matricielles qu 'il est possible de choisir de bases diférentes . Se pose alors la question de savoir $\mathsf { s } ^ { \ast } \mathrm { 1 1 }$ est possible de passer directement d 'une représentation matricielle à une autre ? Autrement dit, pouvons-nous déduire de la matrice $\mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi )$ l'expression de la matrice $\mathrm { M a t } _ { { \mathcal { C } } _ { E } , { \mathcal { C } } _ { F } } ( \varphi )$ sans même connaître l'application linéaire $\varphi ?$ Le cas échéant, suivant quel mode opératoire ? La réponse à ces questions fait l'objet des paragraphes suivants. 

## 10.5.1 Définition d'une matrice de passage

Considérons dans un espace vectoriel E de dimension n deux bases distinctese1 , e2 , . . . , en u 1 , u2 , . . . , un · $B _ { E } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ et $\mathcal { C } _ { E } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \dots , \pmb { u } _ { n } )$ Qualifions la base $B _ { E } \ \mathrm { d } ^ { \prime } \ \ll$ ancienne base » et la base $\mathcal { C } _ { E }$ de « nouvelle base ». Décomposons chacun des vecteurs $\mathbf { \psi } _ { \mathbf { \psi } _ { u _ { 1 } } , \ \mathbf { \psi } _ { u _ { 2 } } , \ \dots , \ \mathbf { \psi } _ { u _ { n } } }$ de la nouvelle base $\mathcal { C } _ { E }$ dans l'ancienne base $B _ { E }$ : 

$$
\left\{ \begin{array}{r c l} \boldsymbol {u} _ {1} & = & p _ {1 1} \boldsymbol {e} _ {1} + p _ {2 1} \boldsymbol {e} _ {2} + \ldots + p _ {n 1} \boldsymbol {e} _ {n} \\ \boldsymbol {u} _ {2} & = & p _ {1 2} \boldsymbol {e} _ {1} + p _ {2 2} \boldsymbol {e} _ {2} + \ldots + p _ {n 2} \boldsymbol {e} _ {n} \\ & \vdots \\ \boldsymbol {u} _ {n} & = & p _ {1 n} \boldsymbol {e} _ {1} + p _ {2 n} \boldsymbol {e} _ {2} + \ldots + p _ {n n} \boldsymbol {e} _ {n} \end{array} \right.
$$

c'est-à-dire : 

$$
\forall j \in \{1, 2, \dots , n \} \quad \boldsymbol {u} _ {j} = \sum_ {i = 1} ^ {n} p _ {i j} \boldsymbol {e} _ {i}
$$

où, pour $j$ variant d e 1 à $^ { n , }$ les scalaires $p _ { 1 j } , ~ p _ { 2 j } , ~ . . . , ~ p _ { n j }$ représentent les coordonnées du vecteur $\pmb { u } _ { j }$ dans l'ancienne base $\scriptstyle B _ { E }$ de $E$ . 

D ÉFINITION 1 0 . 1 5 Soient E un OC- espace vectoriel de dimension n et $\boldsymbol { B } _ { E }$ $\mathcal { C } _ { E }$ deux bases de E . On appelle matrice de passage de $\scriptstyle B _ { E } { \dot { \hat { a } } } . { \mathcal { C } } _ { E }$ la matrice carrée d 'ordre n dont la j -ième colonne est formée des coordonnées dan $\boldsymbol { B } _ { E }$ du j -ième vecteur de la base $\mathcal { C } _ { E }$ 

Avec les notations utilisées , la matrice de passage de $B _ { E } \ \hat { \textbf { a } } \mathcal { C } _ { E }$ est donc la matrice $\mathrm { P }$ définie par 

$$
\text {P} \stackrel {{d e f.}} {{=}} \left( \begin{array}{c c c c} \boldsymbol {u} _ {1} & \boldsymbol {u} _ {2} & & \boldsymbol {u} _ {n} \\ p _ {1 1} & p _ {1 2} & & p _ {1 n} \\ p _ {2 1} & p _ {2 2} & & p _ {2 n} \\ \vdots & \vdots & & \vdots \\ p _ {n 1} & p _ {n 2} & & p _ {n n} \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \vdots \\ \boldsymbol {e} _ {n} \end{array} .
$$

C'est une matrice carrée d'ordre n. 

Exemple On munit l'espace $\mathbb { R } ^ { 3 }$ de la base $\mathcal { B } _ { \mathbb { R } ^ { 3 } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ où $\boldsymbol { e } _ { 1 } = ( 1 , 0 , 0 )$ 1， $\boldsymbol { e } _ { 2 } = ( 0 , 1 , 0 )$ et $\boldsymbol { e } _ { 3 } = ( 0 , 0 , 1 )$ (c'est la base canonique de $\mathbb { R } ^ { 3 } )$ et de la base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = ( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { u } _ { 3 } )$ où ${ \pmb u } _ { 1 } = ( 1 , 0 , - 1 ) , { \pmb u } _ { 2 } = ( 1 , - 1 , 0 )$ et ${ \pmb u } _ { 3 } = ( 1 , 1 , 1 )$ ) . Pour expliciter la matrice de passage de $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ à $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ , il faut d'abord écrire les trois vecteurs de $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ en fonction des trois vecteurs de $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ . Cette étape préliminaire est ici très facile puisque $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ est la base canonique. On a immédiatement : 

$$
\boldsymbol {u} _ {1} = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {3}, \quad \boldsymbol {u} _ {2} = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {2}, \quad \boldsymbol {u} _ {3} = \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + \boldsymbol {e} _ {3}.
$$

On en déduit alors l'expression de la matrice P de passage de $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ à $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ … 

$$
P = \left( \begin{array}{c c c} u _ {1} & u _ {2} & u _ {3} \\ 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) \begin{array}{c} e _ {1} \\ e _ {2} \\ e _ {3} \end{array} .
$$

$\mathrm { C } '$ est une matrice carrée d'ordre 3. 

## 10.5.2 Propriétés des matrices de passage

La question suivante se pose naturellement : quelle application linéaire remarquable est associée à une matrice de passage ? La réponse donnée par la proposition 1 0 . 1 5 nous sera d 'une grande utilité. 

PROPOSITION 10.15 Soit E un K-espace vectoriel muni des bases $B_{E}$ et $C_{E}$ . La matrice de passage P de $B_{E}$ à $C_{E}$ est la matrice représentant l'application identité $id_{E}: x \in E \longmapsto x \in E$ relativement aux bases $C_{E}$ et $B_{E}$ . En d'autres termes, $P = \text{Mat}_{\mathcal{C}_{E}, \mathcal{B}_{E}}(\text{id}_{E})$ . 

Démonstration Soit $n = \dim _ { \mathbb { K } } ( E )$ . Écrivons la matrice $\mathrm { M a t } _ { C _ { E } , B _ { E } } ( \mathrm { i d } _ { E } )$ associée à l'application id $\boldsymbol { \kappa }$ relativement à la base de départ $\mathcal { C } _ { E } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \dots , \pmb { u } _ { n } )$ et à la base d'arrivée $\boldsymbol { B } _ { E }$ . En appliquant la définition 1 0 . 1 2 (voir page 429) , pour $j$ variant de 1 à $n ,$ la j-ième colonne de $\mathrm { M a t } _ { C _ { E } , B _ { E } } ( \mathrm { i d } _ { E } )$ est constituée des= coordonnées du vecteur id $\mathbf { \Omega } _ { E } ( \pmb { u } _ { j } )$ dans la base d'arrivée $B _ { E } . ~ \mathrm { O r } , ~ \mathrm { i d } _ { E } ( { \bf u } _ { j } ) = { \bf u } _ { j }$ pour $j = 1 , \dotsc , n$ . Ainsi, la j-ième colonne de la matrice $\mathrm { M a t } _ { C _ { E } , B _ { E } } ( \mathrm { i d } _ { E } )$ est constituée des coordonnées du vecteur $\mathbf { \Delta } \pmb { u } _ { j }$ dans la base $\scriptstyle B _ { E }$ . C'est précisémentD la matrice $\mathrm { P }$ (d'après la définition 1 0 . 1 5) . □ 

Si P est la matrice de passage de $\boldsymbol { B } _ { E } \ \dot { \boldsymbol { \mathrm { a } } } \ \mathcal { C } _ { E }$ alors P représente l'application identité avec pour base de départ la nouvelle base $\mathcal { C } _ { E }$ et pour base d'arrivée l'ancienne base $\scriptstyle B _ { E }$ , et non l'inverse ! Schématiquement , 

$$
\begin{array}{c} \mathrm{P} = \operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {B} _ {E}} (\mathrm{id} _ {E}) \\ (E, \mathcal {C} _ {E}) \xrightarrow {} (E, \mathcal {B} _ {E}). \end{array}
$$

L'identité de E n 'est pas la seule application linéaire que l 'on peut associer à la matrice de passage $\mathrm { P }$ de $\boldsymbol { B } _ { E }$ à $\mathcal { C } _ { E }$ . Considérons par exemple l'endomorphisme <1> de E qui transforme $\boldsymbol { B } _ { E }$ en CE , c'est-à-dire l'unique endomorphisme de $E$ qui vérifie : $\Phi ( e _ { 1 } ) = { \mathbf { { u } } } _ { 1 } , \Phi ( e _ { 2 } ) = { \mathbf { { u } } } _ { 2 } , \dots , \Phi ( e _ { n } ) = { \mathbf { { u } } } _ { n }$ . Alors, on vérifie aisément que $\mathrm { P }$ est aussi la matrice associée à cl> relativement à la base= $\scriptstyle B _ { E }$ (prise comme base de départ et d'arrivée) . Autrement dit , on a aussi : $\mathrm { P } = \mathrm { M a t } _ { B _ { E } } ( \Phi )$ 

## Remarques

1. Soit E un OC-espace vectoriel de dimension n muni d'une base $\boldsymbol { B } _ { E }$ · La matrice de passage de $\scriptstyle B _ { E }$ à elle-même est la matrice unité $\mathrm { I } _ { n }$ puisque 

$$
\mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {E}} (\mathrm{id} _ {E}) = \mathrm{Mat} _ {\mathcal {B} _ {E}} (\mathrm{id} _ {E}) = \mathrm{I} _ {n}.
$$

2. <sup>U</sup>ne matrice de passage P est nécessairement inversible puisque c'est la matrice associée à une application bij ective (par exemple l'application identité) . Si P est d 'ordre $n ,$ on écrit alors $ { \mathrm { P } } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ 

Connaissant la matrice de passage de à $\scriptstyle B _ { E }$ à $\mathcal { C } _ { E }$ , pouvons-nous en déduire $\mathbf { l a }$ matrice de passage de $\mathcal { C } _ { E }$ à $\boldsymbol { B } _ { E } \boldsymbol { ? }$ 

Appelons $\mathsf { Q } \in \mathop { \mathrm { G L } } _ { n } ( \mathbb { K } )$ la matrice de passage de $\mathcal { C } _ { E }$ à $\scriptstyle B _ { E }$ . En appliquant l<sub>a</sub> proposition 1 0 . 1 5 , Q est la matrice associée à l ' application $\mathrm { i d } _ { E }$ relativemen<sub>t</sub> aux bases $\scriptstyle B _ { E }$ et $\mathcal { C } _ { E }$ (remarquer l'ordre des deux bases) , $\mathrm { c } ^ { \prime } \mathrm { e s t - a - d i r e }$ 

$$
\mathrm{Q} = \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {C} _ {E}} (\mathrm{id} _ {E}).
$$

Soit $\mathsf { P } \in \mathsf { G L } _ { n } ( \mathbb { K } )$ la matrice de passage de $\boldsymbol { B } _ { E }$ à $\mathcal { C } _ { E }$ . D ' après la proposition 1 0 . 1 5 , P est la matrice associée à l'application id $\mathbf { \nabla } \cdot \mathbf { E }$ relativement cette fois-<sub>ci</sub> aux bases $\mathcal { C } _ { E }$ et $\scriptstyle B _ { E }$ , soit : 

$$
\mathrm{P} = \mathrm{Mat} _ {\mathcal {C} _ {E}, \mathcal {B} _ {E}} (\mathrm{id} _ {E}).
$$

Calculons $\scriptstyle { \mathrm { l } ^ { \prime } } \mathtt { u n }$ des deux produits matriciels $\mathrm { Q } \times \mathrm { P }$ et $\mathrm { \nabla { P } \times Q }$ . Rappelons que la matrice associée à l'application identité relativement à n'importe quelle base est la matrice unité. On a : 

$$
\begin{array}{r c l} \mathbf {Q} \times \mathbf {P} & = & \mathrm{Mat} _ {\mathcal {B} _ {E}, \mathcal {C} _ {E}} (\mathrm{id} _ {E}) \times \mathrm{Mat} _ {\mathcal {C} _ {E}, \mathcal {B} _ {E}} (\mathrm{id} _ {E}) \\ & = & \mathrm{Mat} _ {\mathcal {C} _ {E}, \mathcal {C} _ {E}} (\mathrm{id} _ {E} \circ \mathrm{id} _ {E}) = \mathrm{Mat} _ {\mathcal {C} _ {E}} (\mathrm{id} _ {E}) = \mathrm{I} _ {n}. \end{array}
$$

O n en déduit directement que $\mathbf { P } ^ { - 1 } = \mathbf { Q }$ et o n peut énoncer le résultat suivant 

P ROPOSITION Soit E un OC- espace vectoriel muni des bases $\scriptstyle B _ { E }$ et $\mathcal { C } _ { E } .$ Si P est la matrice de passage de $B _ { E } \ \dot { a } \ C _ { E }$ alors $\mathrm { P } ^ { - 1 }$ , la matrice inverse P, est la matrice de passage de $\mathcal { C } _ { E }$ à $\scriptstyle B _ { E }$ . 

Exemple Reprenons l'exemple de l'espace ${ \mathbb R } ^ { 3 }$ muni de sa base canonique $\mathcal { B } _ { \mathbb { R } ^ { 3 } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ et de la base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = ( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { u } _ { 3 } )$ où $u _ { 1 } = e _ { 1 } - e _ { 3 } , u _ { 2 } = e _ { 1 } - e _ { 2 }$ et $\pmb { u } _ { 3 } = \pmb { e } _ { 1 } + \pmb { e } _ { 2 } + \pmb { e } _ { 3 }$ . La matrice de passage $\mathrm { \Delta Q }$ de $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ à $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ s 'écrit 

$$
Q = \left( \begin{array}{c c c} e _ {1} & e _ {2} & e _ {3} \\ 1 / 3 & 1 / 3 & - 2 / 3 \\ 1 / 3 & - 2 / 3 & 1 / 3 \\ 1 / 3 & 1 / 3 & 1 / 3 \end{array} \right) \begin{array}{c} u _ {1} \\ u _ {2} \\ u _ {3} \end{array}
$$

car de $u _ { 1 } = e _ { 1 } - e _ { 3 } , u _ { 2 } = e _ { 1 } - e _ { 2 } \mathrm { e t } u _ { 3 } = e _ { 1 } + e _ { 2 } + e _ { 3 }$ , il vient : 

$$
\boldsymbol {e} _ {1} = \frac {1}{3} (\boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}), \quad \boldsymbol {e} _ {2} = \frac {1}{3} (\boldsymbol {u} _ {1} - 2 \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}), \quad \boldsymbol {e} _ {3} = \frac {1}{3} (- 2 \boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}).
$$

On voit que l'on a efectivement $\mathbf { Q } = \mathbf { P } ^ { - 1 }$ en vérifiant l'une des deux égalités ${ \sf Q } \times { \sf P } = { \mathrm { I } } _ { 3 }$ ou $\mathrm { P } \times \mathrm { Q } = \mathrm { I } _ { 3 }$ . Par exemple, 

$$
\left( \begin{array}{c c c} 1 / 3 & 1 / 3 & - 2 / 3 \\ 1 / 3 & - 2 / 3 & 1 / 3 \\ 1 / 3 & 1 / 3 & 1 / 3 \end{array} \right) \left( \begin{array}{c c c} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

## A<sub>pp</sub>lication au calcul de l'inverse d'une matrice

Nous avons vu plus haut que toute matrice de passage est nécessairement inver-<sub>s</sub>ible. Réciproquement, on se convainc facilement que toute matrice inversible <sub>d</sub>éfinit une matrice de passage. Cette remarque nous fournit une méthode de <sub>c</sub>alcul de l 'inverse d 'une matrice, qui ne nécessite l 'inversion que d 'un seul sys-<sub>t</sub>ème. Présentons la méthode sur un exemple. Considérons la matrice inversible : 

$$
\mathrm{A} = \left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & - 1 & - 2 \\ 0 & - 1 & - 2 \end{array} \right).
$$

Interprétons A comme l a matrice d e passage d'une base $\boldsymbol { \mathcal { B } } _ { E } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ à une base $\mathcal { C } _ { E } = ( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { u } _ { 3 } )$ , ce qui revient à écrire le système : 

$$
\left\{ \begin{array}{c c c c c c c} u _ {1} & = & & & e _ {2} & & \\ u _ {2} & = & e _ {1} & - & e _ {2} & - & e _ {3} \\ u _ {3} & = & & - & 2 e _ {2} & - & 2 e _ {3} \end{array} \right..
$$

Son inverse, la matrice $\mathsf { A } ^ { - 1 }$ , peut alors s 'interpréter comme la matrice de passage de $\mathcal { C } _ { E }$ à $\scriptstyle B _ { E }$ · Une méthode pour l'obtenir consiste à exprimer les vecteurs de l'ancienne base $\scriptstyle B _ { E }$ en fonction des vecteurs de la nouvelle base $\mathcal { C } _ { E }$ . On déduit facilement du système précédent le nouveau système : 

$$
\left\{ \begin{array}{r c l c r c l} e _ {1} & = & & u _ {2} & - & \frac {1}{2} u _ {3} \\ e _ {2} & = & u _ {1} & & & \\ e _ {3} & = & - u _ {1} & & - & \frac {1}{2} e _ {3} \end{array} \right.
$$

Il contient les coeficients de la matrice $\mathsf { A } ^ { - 1 }$ . On obtient finalement : 

$$
\mathrm{A} ^ {- 1} = \left( \begin{array}{c c c} 0 & 1 & - 1 \\ 1 & 0 & 0 \\ - \frac {1}{2} & 0 & - \frac {1}{2} \end{array} \right).
$$

Cette méthode que nous venons de présenter dans le cas d 'une matrice inversible d'ordre 3 se généralise au cas des matrices inversibles d'ordre quelconque. 

## 10.5.3 Changement de bases pour un vecteur

Soit E un OC-espace de dimension n muni des deux bases= ${ \mathcal { B } } _ { E } = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ et $\mathcal { C } _ { E } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \dots , \pmb { u } _ { n } )$ · Un vecteur x appartenant à E peut se décomposer dans chacune des deux bases $\scriptstyle B _ { E }$ et $\mathcal { C } _ { E }$ . On note $x _ { 1 } , x _ { 2 } , \ldots , x _ { n }$ les coordonnées du vecteur x dans l'ancienne base $\scriptstyle B _ { E }$ et on qualifie ces coordonnées $\mathrm { d } ^ { \prime } \ll$ anciennes » : 

$$
\boldsymbol {x} = \sum_ {i = 1} ^ {n} x _ {i} \boldsymbol {e} _ {i}.\tag{19}
$$

On désigne par $x _ { 1 } ^ { \prime } , \ x _ { 2 } ^ { \prime } , \ \ldots , \ x _ { n } ^ { \prime }$ les $\twoheadleftarrow$ nouvelles » coordonnées de x dans la nouvelle base $\mathcal { C } _ { E }$ : 

$$
\boldsymbol {x} = \sum_ {j = 1} ^ {n} x _ {j} ^ {\prime} \boldsymbol {u} _ {j}.\tag{20}
$$

On cherche les relations liant anciennes et nouvelles coordonnées du vecteur x. En partant de (20) , on a : 

$$
\boldsymbol {x} = \sum_ {j = 1} ^ {n} x _ {j} ^ {\prime} \boldsymbol {u} _ {j} = \sum_ {j = 1} ^ {n} \left[ x _ {j} ^ {\prime} \left(\sum_ {i = 1} ^ {n} p _ {i j} \boldsymbol {e} _ {i}\right) \right]
$$

puisque $u _ { j } = \sum _ { i = 1 } ^ { n } p _ { i j } e _ { i }$ pour tout $j \in \{ 1 , \ldots , n \}$ (par définition de P) . $\mathrm { O r } ,$ 

$$
\begin{array}{r c l} \sum_ {j = 1} ^ {n} \left[ x _ {j} ^ {\prime} \Big (\sum_ {i = 1} ^ {n} p _ {i j} e _ {i} \Big) \right] & = & \sum_ {j = 1} ^ {n} \Big [ \sum_ {i = 1} ^ {n} x _ {j} ^ {\prime} p _ {i j} e _ {i} \Big ] \\ & = & \sum_ {i = 1} ^ {n} \Big [ \sum_ {j = 1} ^ {n} p _ {i j} x _ {j} ^ {\prime} e _ {i} \Big ] = \sum_ {i = 1} ^ {n} \Big [ \Big (\sum_ {j = 1} ^ {n} p _ {i j} x _ {j} ^ {\prime} \Big) e _ {i} \Big ] \end{array}
$$

où on a d'abord fait passer le scalaire $\boldsymbol { x } _ { j } ^ { \prime }$ à l'intérieur de la deuxième somme (puisqu 'il ne dépend pas de l'indice i) , puis interverti les deux sommes , et enfin fait sortir le vecteur $e _ { i }$ de la deuxième somme (puisqu 'il ne dépend pas de l 'indice j ) . On a donc : 

$$
\boldsymbol {x} = \sum_ {i = 1} ^ {n} \left[ \left(\sum_ {j = 1} ^ {n} p _ {i j} x _ {j} ^ {\prime}\right) \boldsymbol {e} _ {i} \right].\tag{21}
$$

En comparant ( 19) et ( 2 1 ) , on en déduit l'égalité : 

$$
\sum_ {i = 1} ^ {n} x _ {i} e _ {i} = \sum_ {i = 1} ^ {n} \left[ \left(\sum_ {j = 1} ^ {n} p _ {i j} x _ {j} ^ {\prime}\right) e _ {i} \right].
$$

En identifiant les coordonnées, on obtient l'expression des anciennes coordon nées du vecteur x en fonction de ses nouvelles coordonnées : 

$$
\forall i \in \{1, 2, \dots , n \} x _ {i} = \sum_ {j = 1} ^ {n} p _ {i j} x _ {j} ^ {\prime},
$$

c'est-à-dire : 

$$
\left\{ \begin{array}{r c l} x _ {1} & = & p _ {1 1} x _ {1} ^ {\prime} + p _ {1 2} x _ {2} ^ {\prime} + \ldots + p _ {1 n} x _ {n} ^ {\prime} \\ x _ {2} & = & p _ {2 1} x _ {1} ^ {\prime} + p _ {2 2} x _ {2} ^ {\prime} + \ldots + p _ {2 n} x _ {n} ^ {\prime} \\ & \vdots & \\ x _ {n} & = & p _ {n 1} x _ {1} ^ {\prime} + p _ {n 2} x _ {2} ^ {\prime} + \ldots + p _ {n n} x _ {n} ^ {\prime} \end{array} \right.
$$

ou encore, sous une forme matricielle plus compacte, 

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right) = \left( \begin{array}{c c c c} p _ {1 1} & p _ {1 2} & & p _ {1 n} \\ p _ {2 1} & p _ {2 2} & & p _ {2 n} \\ \vdots & \vdots & & \vdots \\ p _ {n 1} & p _ {n 2} & & p _ {n n} \end{array} \right) \left( \begin{array}{c} x _ {1} ^ {\prime} \\ x _ {2} ^ {\prime} \\ \vdots \\ x _ {n} ^ {\prime} \end{array} \right),
$$

ce qui démontre la proposition suivante. 

PROPOSITION Soit E un OC- espace vectoriel muni des basesX $\boldsymbol { B } _ { E }$ et $\mathcal { C } _ { E }$ Si et ${ \mathrm { X } } ^ { \prime }$ désignent les matrices- colonnes des coordonnées de x dans les bases respectives $B _ { E }$ et $\mathcal { C } _ { E }$ et $\mathrm { P }$ est la matrice de passage de $B _ { E } \ \dot { a } \ C _ { E }$ alors 

$$
\mathrm{X} = \mathrm{PX} ^ {\prime}.
$$

D 'une manière plus concise (par rapport à la justification donnée en préambule à la proposition 1 0 . 1 7) , l 'égalité $\mathbf { X } = \mathbf { P } \mathbf { X } ^ { \prime }$ correspond à l'écriture matricielle, relativement à la base de départ $\mathcal { C } _ { E }$ et à la base d'arrivée $B _ { E } ,$ , de l 'égalité vectorielle : 

$$
\boldsymbol {x} = \operatorname{id} _ {E} (\boldsymbol {x}).
$$

En efet , la matrice-colonne $\mathrm { X } ^ { \prime } \in \mathrm { M } _ { n , 1 } ( \mathbb { K } )$ étant constituée des coordonnées du vecteur x dans la base de départ $\mathcal { C } _ { E }$ et la matrice-colonne X étant constituée des coordonnées de son image par idE (c'est-à-dire ici du même vecteur ${ \pmb x } )$ dans la base d'arrivée $\boldsymbol { B } _ { E }$ , on a, d'après la proposition 1 0 . 5 , l 'équivalence suivante : 

$$
\boldsymbol {x} = \operatorname{id} _ {E} (\boldsymbol {x}) \quad \Longleftrightarrow \quad \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E}} (\boldsymbol {x})} _ {= \mathrm{X}} = \underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E} , \mathcal {B} _ {E}} (\operatorname{id} _ {E})} _ {= \mathrm{P}} \times \underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E}} (\boldsymbol {x})} _ {= \mathrm{X} ^ {\prime}}
$$

puisque P désigne la matrice associée à l'application idE relativement à la base de départ $\mathcal { C } _ { E }$ et à la base d ' arrivée $\boldsymbol { B } _ { E }$ 

L'égalité matricielle $\mathbf { X } = \mathbf { P } \mathbf { X } ^ { \prime }$ signifie que les coordonnées de x dans l'an cienne base $\scriptstyle B _ { E }$ s'écrivent en fonction des coordonnées de x dans la nouvelle base $\mathcal { C } _ { E }$ . La matrice P étant la matrice de passage de $\boldsymbol { B } _ { E } \ \dot { \boldsymbol { \mathrm { ~ a ~ } } } \boldsymbol { C } _ { E }$ , on serait pourtant tenté d'écrire l'inverse (chose qu'il ne faut bien évidemment pas faire ! ) . 

Si l'on désire exprimer cette fois-ci les nouvelles coordonnées d u vecteur x en fonction de ses anciennes coordonnées, il sufit de multiplier l'égalité matricielle $\mathbf { \vec { X } } = \mathbf { \vec { P } } \mathbf { \vec { X } } ^ { \prime }$ par la matrice $\mathrm { P } ^ { - 1 }$ (qui existe car $ { \mathrm { P } } \in \mathrm { G L } _ { n } ( \mathbb { K } ) )$ . On a en efet : 

$$
\mathrm{X} = \mathrm{PX} ^ {\prime} \quad \Longleftrightarrow \quad \mathrm{P} ^ {- 1} \mathrm{X} = \mathrm{P} ^ {- 1} \mathrm{PX} ^ {\prime},
$$

et, puisque ${ \mathrm { P } } ^ { - 1 } { \mathrm { P } } = { \mathrm { I } } _ { n }$ , on obtient : 

$$
\mathrm{X} ^ {\prime} = \mathrm{P} ^ {- 1} \mathrm{X}.
$$

Exemple Reprenons l 'exemple desa $\mathbb { R } ^ { 3 }$ muni de la base $B _ { \mathbb { R } ^ { 3 } } = \left( e _ { 1 } , e _ { 2 } , e _ { 3 } \right) ( \mathrm { c } ^ { \prime } \mathrm { e s t }$ base canonique) et de la base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } \ = \ ( \mathbf { { u } } _ { 1 } , \mathbf { { u } } _ { 2 } , \mathbf { { u } } _ { 3 } )$ avec ${ \pmb u } _ { 1 } ~ = ~ ( 1 , 0 , - 1 )$ ${ \pmb u } _ { 2 } = ( 1 , - 1 , 0 )$ et ${ \pmb u } _ { 3 } = ( 1 , 1 , 1 )$ . Considérons l e vecteur $\pmb { x } = ( 3 , 6 , 9 )$ d e $\mathbb { R } ^ { 3 }$ Puisque $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ est la base canonique de $\mathbb { R } ^ { 3 }$ , on a immédiatement : 

$$
(3, 6, 9) = 3 \underbrace {(1 , 0 , 0)} _ {= e _ {1}} + 6 \underbrace {(0 , 1 , 0)} _ {= e _ {2}} + 9 \underbrace {(0 , 0 , 1)} _ {= e _ {3}} = 3 e _ {1} + 6 e _ {2} + 9 e _ {3}.
$$

On note $x _ { 1 } ^ { \prime } , \ x _ { 2 } ^ { \prime }$ et $\boldsymbol { x } _ { 3 } ^ { \prime }$ les coordonnées de ce même vecteur x dans la nouvelle base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = ( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { u } _ { 3 } )$ . On $\mathbf { a } : { \pmb x } = x _ { 1 } ^ { \prime } { \pmb u } _ { 1 } + x _ { 2 } ^ { \prime } { \pmb u } _ { 2 } + x _ { 3 } ^ { \prime } { \pmb u } _ { 3 }$ . Calculons $x _ { 1 } ^ { \prime } , \ x _ { 2 } ^ { \prime }$ et $\boldsymbol { x } _ { 3 } ^ { \prime }$ . On a : 

$$
\underbrace {\left( \begin{array}{r r r} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right)} _ {= \mathrm{P}} \underbrace {\left( \begin{array}{l} x _ {1} ^ {\prime} \\ x _ {2} ^ {\prime} \\ x _ {3} ^ {\prime} \end{array} \right)} _ {= \mathrm{X} ^ {\prime}} = \underbrace {\left( \begin{array}{l} 3 \\ 6 \\ 9 \end{array} \right)} _ {= \mathrm{X}},
$$

ou encore, de manière équivalente, 

$$
\underbrace {\left( \begin{array}{c} x _ {1} ^ {\prime} \\ x _ {2} ^ {\prime} \\ x _ {3} ^ {\prime} \end{array} \right)} _ {= \mathrm{X} ^ {\prime}} = \underbrace {\frac {1}{3} \left( \begin{array}{c c c} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right)} _ {= \mathrm{P} ^ {- 1}} \underbrace {\left( \begin{array}{c} 3 \\ 6 \\ 9 \end{array} \right)} _ {= \mathrm{X}}.
$$

Le vecteur- 3 , $\mathbf { X } ^ { \prime }$ s 'obtient en efectuant le produit matriciel= $\mathrm { P } ^ { - 1 } \mathrm { X }$ . On obtient $x _ { 1 } ^ { \prime } = - 3 , x _ { 2 } ^ { \prime } = 0$ et $x _ { 3 } ^ { \prime } = 6 ,$ c'est-à-dire : 

$$
\boldsymbol {x} = - 3 \boldsymbol {u} _ {1} + 6 \boldsymbol {u} _ {3}.
$$

Attention, il ne faut surtout pas écrire-3e 1 $\textbf { \em x } = ~ ( - 3 , 0 , 6 )$ ». C'est faux car $( - 3 , 0 , 6 )$ représente le vecteur $- 3 e _ { 1 } + 6 e _ { 3 }$ 

## 10.5.4 Efet d'un changement de bases pour une application linéaire

On considère une application linéaire $\varphi$ de E dans F où l'espace de départ E est de dimension $p$ et l'espace d'arrivée $F$ de dimension n. On munit l'espace des bases $\scriptstyle B _ { E }$ et $\mathcal { C } _ { E }$ . On note X et ${ \mathrm { X } } ^ { \prime }$ les matrices-colonnes de $\mathrm { M } _ { p , 1 } ( \mathbb { K } )$ constituées des coordonnées d'un vecteur x de $E$ respectivement dans $\scriptstyle B _ { E }$ et $\mathcal { C } _ { E }$ . Si $\mathrm { P } \in \mathrm { G L } _ { p } ( \mathbb { K } )$ désigne la matrice de passage de $B _ { E } \ \hat { \mathbf { a } } \ C _ { E }$ alors on a entre $\mathrm { x }$ et ${ \mathrm { X } } ^ { \prime }$ la relation matricielle suivante : 

$$
\mathrm{X} = \mathrm{PX} ^ {\prime}.
$$

On munit l'espace $F$ des bases $\boldsymbol { B } _ { F }$ et $\mathcal { C } _ { F }$ . On note Y et ${ \mathrm { Y ^ { \prime } } }$ les matricescolonnes (elles appartiennent à $\mathrm { M } _ { n , 1 } ( \mathbb { K } ) )$ constituées des coordonnées du vec teur ${ \pmb y } = \varphi ( { \pmb x } )$ de $F$ respectivement dans $\boldsymbol { B } _ { F }$ et $\mathcal { C } _ { F }$ . Si $\mathrm { Q } \in \operatorname { G L } _ { n } ( \mathbb { K } )$ désigne la matrice de passage de $B _ { F } \hat { \textmd a } C _ { F }$ alors on a entre Y et ${ \mathrm { \Delta Y ^ { \prime } } }$ la relation matricielle suivante : 

$$
\mathrm{Y} = \mathrm{QY} ^ {\prime}
$$

ou encore, puisque $\mathsf { Q }$ est inversible, 

$$
\mathrm{Y} ^ {\prime} = \mathrm{Q} ^ {- 1} \mathrm{Y}.
$$

On désigne par A (respectivement par B) la matrice associée à $\varphi$ relativement aux deux bases $\boldsymbol { B } _ { E }$ et $\boldsymbol { B } _ { F }$ (resp. $\mathcal { C } _ { E }$ et $\scriptstyle { { \mathcal { C } } _ { F } ) }$ , c'est-à-dire : 

$$
\mathrm{A} = \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \quad \text { et } \quad \mathrm{B} = \operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {C} _ {F}} (\varphi).
$$

D 'après la proposition 1 0 . 5 , l 'égalité vectorielle $\pmb { y } = \varphi ( \pmb { x } )$ peut s'écrire 

- relativement aux bases $\scriptstyle B _ { E }$ et $\boldsymbol { B } _ { F }$ sous la forme matricielle : 

$$
\underbrace {\operatorname{Mat} _ {\mathcal {B} _ {F}} (\boldsymbol {y})} _ {= \mathrm{Y}} = \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E} , \mathcal {B} _ {F}} (\varphi)} _ {= \mathrm{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E}} (\boldsymbol {x})} _ {= \mathrm{X}}, \quad . \text {c'est-à-dire:} \quad \mathrm{Y=AX}.\tag{22}
$$

- relativement aux bases $\mathcal { C } _ { E }$ et $\mathcal { C } _ { F }$ sous la forme matricielle : 

$$
\underbrace {\operatorname{Mat} _ {\mathcal {C} _ {F}} (\boldsymbol {y})} _ {= \mathrm{Y} ^ {\prime}} = \underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E} , \mathcal {C} _ {F}} (\varphi)} _ {= \mathrm{B}} \times \underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E}} (\boldsymbol {x})} _ {= \mathrm{X} ^ {\prime}}, \quad \text {c'est - à - dire:} \quad \mathrm{Y} ^ {\prime} = \mathrm{BX} ^ {\prime}.\tag{23}
$$

On cherche une relation liant les deux matrices A et B . Partons de (22) . Multiplions (à gauche) l'égalité (22) par $\mathrm { Q } ^ { - 1 }$ (la matrice $\mathrm { \Delta Q }$ est inversible ; $\mathsf Q ^ { - 1 }$ existe) . On obtient : 

$$
\mathrm{Q} ^ {- 1} \mathrm{Y} = \mathrm{Q} ^ {- 1} \mathrm{AX}.
$$

$\operatorname { O r } , \operatorname { Q } ^ { \mathrm { - 1 } } \mathrm { Y } = \mathrm { Y } ^ { \prime }$ et $\mathbf { X } = \mathbf { P } \mathbf { X } ^ { \prime }$ . On obtient ainsi : 

$$
\mathrm{Y} ^ {\prime} = \mathrm{Q} ^ {- 1} \mathrm{A} (\mathrm{PX} ^ {\prime})
$$

ou encore, le produit matriciel étant associatif 

$$
\mathrm{Y} ^ {\prime} = (\mathrm{Q} ^ {- 1} \mathrm{AP}) \mathrm{X} ^ {\prime}.\tag{24}
$$

En comparant (24) avec (23) , on en déduit , par identification, une relation donnant B en fonction de A : 

$$
\mathrm{B} = \mathrm{Q} ^ {- 1} \mathrm{AP}.
$$

On a ainsi démontré le théorème suivant. 

THÉORÈME 10.1 Soient E un espace vectoriel muni des deux bases $\mathcal{B}_E$ et $\mathcal{C}_E$ , $F$ un espace vectoriel muni des deux bases $\mathcal{B}_F$ et $\mathcal{C}_F$ . Soit $\varphi$ une application linéaire de $E$ dans $F$ . Alors les deux matrices A = $\mathrm{Mat}_{\mathcal{B}_E, \mathcal{B}_F}(\varphi)$ et B = $\mathrm{Mat}_{\mathcal{C}_E, \mathcal{C}_F}(\varphi)$ , toutes les deux du même type, vérifient l'égalité matricielle : B = Q $^{-1}$ AP

où P est la matrice de passage de $\mathcal{B}_E$ à $\mathcal{C}_E$ et où Q est la matrice de passage de $\mathcal{B}_F$ à $\mathcal{C}_F$ . 

Il est à noter que les deux matrices rectangulaires A et B sont du même type puisqu'elles représentent la même application linéaire $\varphi .$ En revanche, les deux matrices carrées inversibles P et Q ne sont a priori pas du même ordre, sauf si $\dim _ { \mathbb { K } } ( E ) = \dim _ { \mathbb { K } } ( F )$ , auquel cas A , B , P et $\mathrm { Q }$ sont quatre matrices carrées du même ordre. 

L'égalité $\mathsf { B } = \mathsf { Q } ^ { - 1 } \mathsf { A P } \ \mathsf { n } ^ { \prime }$ est rien d'autre que l'écriture matricielle de l'égalitéo <sup>fo</sup>nctionnelle $\varphi = \operatorname { i d } _ { F } \circ \varphi \circ$ idE que l'on vérifie aisément puisque 

$$
\left(\operatorname{id} _ {F} \circ \varphi \circ \operatorname{id} _ {E}\right) (\boldsymbol {x}) = \operatorname{id} _ {F} \left(\varphi \left(\operatorname{id} _ {E} (\boldsymbol {x})\right)\right) = \operatorname{id} _ {F} \left(\varphi (\boldsymbol {x})\right) = \varphi (\boldsymbol {x})
$$

pour tout $\qquad \mathbf { { \boldsymbol { x } } } \in E ,$ et que l'on schématise par 

$$
\begin{array}{c c c} E & \xrightarrow {\varphi} & F \\ \mathrm{id} _ {E} \uparrow & & \downarrow \mathrm{id} _ {F} \\ E & \xrightarrow {\varphi = \mathrm{id} _ {F} \circ \varphi \circ \mathrm{id} _ {E}} & F \end{array} .
$$

Il sufit alors de compléter ce schéma en munissant l'espace E des deux base $\boldsymbol { B } _ { E }$ et $\mathcal { C } _ { E }$ , et l'espace $F$ des deux bases $\boldsymbol { B } _ { F }$ et $\mathcal { C } _ { F }$ , puis en écrivant les matrices associées à chacune des applications relativement aux bases des espaces de départ et des espaces d'arrivée (le sens des flêches nous indique dans chaque cas l'espace de départ et l 'espace d'arrivée) . On obtient alors le schéma : 

$$
\begin{array}{c c c} & \mathrm{A} = \operatorname{Mat} _ {\mathcal {B} _ {E}, \mathcal {B} _ {F}} (\varphi) \\ (E, \mathcal {B} _ {E}) & \xrightarrow {} & (F, \mathcal {B} _ {F}) \\ \mathrm{P} = \operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {B} _ {E}} (\mathrm{id} _ {E}) \uparrow & & \downarrow \operatorname{Mat} _ {\mathcal {B} _ {F}, \mathcal {C} _ {F}} (\mathrm{id} _ {F}) = \mathrm{Q} ^ {- 1} \\ (E, \mathcal {C} _ {E}) & \xrightarrow {} & (F, \mathcal {C} _ {F}) \\ & \mathrm{B} = \operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {C} _ {F}} (\varphi) \end{array}
$$

et on retrouve l 'égalité matricielle : 

$$
\underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E} , \mathcal {C} _ {F}} (\varphi)} _ {= \mathrm{B}} = \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {F} , \mathcal {C} _ {F}} (\mathrm{id} _ {F})} _ {= \mathrm{Q} ^ {- 1}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B} _ {E} , \mathcal {B} _ {F}} (\varphi)} _ {= \mathrm{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {C} _ {E} , \mathcal {B} _ {E}} (\mathrm{id} _ {E})} _ {= \mathrm{P}}.
$$

En particulier , lorsque $\varphi$ est un endomorphisme de $E ,$ on peut choisir 

$$
\mathcal {B} _ {E} = \mathcal {B} _ {F} \stackrel {{n o t.}} {{=}} \mathcal {B} \quad \mathrm{et} \quad \mathcal {C} _ {E} = \mathcal {C} _ {F} \stackrel {{n o t.}} {{=}} \mathcal {C}.
$$

La matrice associée à $\varphi$ dans la base B se note alors $\operatorname { M a t } _ { B } ( \varphi )$ et la matrice associée $\textsf { \textsf { d } } \varphi$ dans la base C se noteà $\mathtt { M a t } c ( \varphi )$ . La matrice Q , matrice de passage, de $B _ { F } \ \hat { \mathrm { ~ a ~ } } \mathcal { C } _ { F }$ , est donc égale la matrice matrice de passage de $\scriptstyle B _ { E }$ à $\mathcal { C } _ { E }$ puisque $\boldsymbol { B } _ { F } = \boldsymbol { B } _ { E }$ et $\mathcal { C } _ { F } = \mathcal { C } _ { E }$ . On a alors le résultat suivant . 

COROLLAIRE 1 0 . 1 Soient E un espace vectoriel muni des deux bases et C<p A et $\varphi$ un endomorphisme de E . Alors les deux matrices carrées $\mathbf { A } = \mathrm { M a t } _ { B } ( \varphi )$ et $\mathbf { B } = \mathbf { M a t } c ( \varphi )$ , toutes les deux du même ordre, vérifient l 'égalité matricielle : 

$$
\mathbf {B} = \mathbf {P} ^ {- 1} \mathbf {A P}
$$

où P est la matrice de passage de ${ \textbf { \textit { B } } } { \dot { a } } { \mathcal { C } } . ^ { \mathbf { \beta ^ { ( 9 ) } } }$ 

On retrouve cette écriture matricielle à partir de l'égalité fonctionnellecp o o $\varphi = \operatorname { i d } _ { E } \circ \varphi \circ \operatorname { i d } _ { E }$ en munissant l'espace E des deux bases B et ${ \mathcal { C } } ,$ puis en écrivant les matrices associées à chacune des applications . On obtient le schéma suivant : 

$$
\begin{array}{c c c} (E, \mathcal {B}) & \xrightarrow {\mathrm{A} = \mathrm{Mat} _ {\mathcal {B}} (\varphi)} & (E, \mathcal {B}) \\ \mathrm{P} = \mathrm{Mat} _ {\mathcal {C}, \mathcal {B}} (\mathrm{id} _ {E}) \uparrow & & \downarrow \mathrm{Mat} _ {\mathcal {B}, \mathcal {C}} (\mathrm{id} _ {E}) = \mathrm{P} ^ {- 1} . \\ (E, \mathcal {C}) & \xrightarrow {\mathrm{B} = \mathrm{Mat} _ {\mathcal {C}} (\varphi)} & (E, \mathcal {C}) \end{array}
$$

On retrouve l'égalité matricielle : 

$$
\underbrace {\operatorname{Mat} _ {\mathcal {C}} (\varphi)} _ {= \mathrm{B}} = \underbrace {\operatorname{Mat} _ {\mathcal {B} , \mathcal {C}} (\mathrm{id} _ {E})} _ {= \mathrm{P} ^ {- 1}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B}} (\varphi)} _ {= \mathrm{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {C} , \mathcal {B}} (\mathrm{id} _ {E})} _ {= \mathrm{P}}.
$$

Exemple Reprenons l'exemple de l'endomorphisme $\varphi$ de ${ \mathbb R } ^ { 3 }$ qui à $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe $( 2 x _ { 1 } + x _ { 2 } + x _ { 3 } , x _ { 1 } + 2 x _ { 2 } + x _ { 3 } , x _ { 1 } + x _ { 2 } + 2 x _ { 3 } )$ . Soient $\mathcal { B } _ { \mathbb { R } ^ { 3 } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ la base canonique de ${ \mathbb R } ^ { 3 }$ . On a : 

$$
\begin{array}{r l} & {\varphi (e _ {1}) = \varphi \big ((1, 0, 0) \big) = (2, 1, 1) = 2 e _ {1} + e _ {2} + e _ {3},} \\ & {\varphi (e _ {2}) = \varphi \big ((0, 1, 0) \big) = (1, 2, 1) = e _ {1} + 2 e _ {2} + e _ {3},} \\ & {\varphi (e _ {3}) = \varphi \big ((0, 0, 1) \big) = (1, 1, 2) = e _ {1} + e _ {2} + 2 e _ {3}.} \end{array}
$$

On en déduit alors l'expression de la matrice A représentative de $\varphi$ dans $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ : 

$$
\mathrm{A} = \left( \begin{array}{c c c} \varphi (e _ {1}) & \varphi (e _ {2}) & \varphi (e _ {3}) \\ 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right) e _ {1}   e _ {2}   e _ {3}  .
$$

Soit $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = ( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { u } _ { 3 } )$ la base de $\mathbb { R } ^ { 3 }$ où ${ \pmb u } _ { 1 } = ( 1 , 0 , - 1 ) , { \pmb u } _ { 2 } = ( 1 , - 1 , 0 )$ et $u _ { 3 } = \left( 1 , 1 , 1 \right)$ . On a : 

$$
\begin{array}{r l} & {\varphi (\pmb {u} _ {1}) = \varphi \big ((1, 0, - 1) \big) = (1, 0, - 1) = \pmb {u} _ {1},} \\ & {\varphi (\pmb {u} _ {2}) = \varphi \big ((1, - 1, 0) \big) = (1, - 1, 0) = \pmb {u} _ {2},} \\ & {\varphi (\pmb {u} _ {3}) = \varphi \big ((1, 1, 1) \big) = (4, 4, 4) = 4 \pmb {u} _ {3}.} \end{array}
$$

La matrice B , matrice représentative de $\varphi$ dans $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ , s ' écrit ainsi : 

$$
\mathrm{B} = \begin{array}{c c c} \varphi (\boldsymbol {u} _ {1}) & \varphi (\boldsymbol {u} _ {2}) & \varphi (\boldsymbol {u} _ {3}) \\ \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{array} \right) \boldsymbol {u} _ {1} \\ \boldsymbol {u} _ {2} & \boldsymbol {u} _ {3} \end{array} .
$$

Notons P la matrice de passage de $\scriptstyle B _ { \mathbb { R } ^ { 3 } }$ à $\mathcal { C } _ { \mathbb { R } ^ { 3 } }$ . On rappelle que 

$$
P = \left( \begin{array}{r r r} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) \quad \text {et} \quad P ^ {- 1} = \frac {1}{3} \left( \begin{array}{r r r} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right).
$$

On vérifie que l 'on a bien : 

$$
\underbrace {\left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{array} \right)} _ {= \mathrm{B}} = \underbrace {\frac {1}{3} \left( \begin{array}{c c c} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right)} _ {= \mathrm{P} ^ {- 1}} \underbrace {\left( \begin{array}{c c c} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right)} _ {= \mathrm{A}} \underbrace {\left( \begin{array}{c c c} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right)} _ {= \mathrm{P}}.
$$

Remarque Efectuer le produit matriciel $\mathrm { P } ^ { - 1 } \mathrm { A }$ (au lieu du produit $\mathrm { P } ^ { - 1 } \mathrm { A P } )$ revient à calculer la matrice associée à $\varphi$ relativement à $_ { \mathfrak { z } }$ (base de départ) et C (base d'arrivée) . Vérifions-le. Aidons-nous du schéma suivant : 

$$
\begin{array}{c c c} & \mathrm{A} = \mathrm{Mat} _ {\mathcal {B}} (\varphi) \\ (E, \mathcal {B}) & \xrightarrow {} & (E, \mathcal {B}) \\ \mathrm{I} _ {n} = \mathrm{Mat} _ {\mathcal {B}, \mathcal {B}} (\mathrm{id} _ {E})   \uparrow & & \downarrow   \mathrm{Mat} _ {\mathcal {B}, \mathcal {C}} (\mathrm{id} _ {E}) = \mathrm{P} ^ {- 1} . \\ (E, \mathcal {B}) & \xrightarrow {} & (E, \mathcal {C}) \\ & \mathrm{Mat} _ {\mathcal {B}, \mathcal {C}} (\varphi) & \end{array}
$$

On en déduit l 'égalité : 

$$
\operatorname{Mat} _ {\mathcal {B}, \mathcal {C}} (\varphi) = \underbrace {\operatorname{Mat} _ {\mathcal {B} , \mathcal {C}} (\mathrm{id} _ {E})} _ {= \mathrm{P} ^ {- 1}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B}} (\varphi)} _ {= \mathrm{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B} , \mathcal {B}} (\mathrm{id} _ {E})} _ {= \mathrm{I} _ {n}},
$$

c'est-à-dire : Mats,c (cp) =  A . 

De même, efectuer le produit matriciel AP revient à calculer la matrice associée à $\varphi$ relativement , cette fois-ci , à $\mathcal { C }$ (base de départ) et $_ { \mathfrak { z } }$ (base d'arrivée) . Comme précédemment, aidons-nous d'un schéma : 

$$
\begin{array}{c c c} & \mathrm{A} = \mathrm{Mat} _ {\mathcal {B}} (\varphi) \\ (E, \mathcal {B}) & \xrightarrow {} & (E, \mathcal {B}) \\ \mathrm{P} = \mathrm{Mat} _ {\mathcal {C}, \mathcal {B}} (\mathrm{id} _ {E}) \uparrow & & \downarrow \mathrm{Mat} _ {\mathcal {B}, \mathcal {B}} (\mathrm{id} _ {E}) = \mathrm{I} _ {n} . \\ (E, \mathcal {C}) & \xrightarrow {} & (E, \mathcal {B}) \\ & \mathrm{Mat} _ {\mathcal {C}, \mathcal {B}} (\varphi) & \end{array}
$$

On déduit de ce schéma l'égalité suivante : 

$$
\operatorname{Mat} _ {\mathcal {C}, \mathcal {B}} (\varphi) = \underbrace {\operatorname{Mat} _ {\mathcal {B} , \mathcal {B}} (\mathrm{id} _ {E})} _ {= \operatorname{I} _ {n}} \times \underbrace {\operatorname{Mat} _ {\mathcal {B}} (\varphi)} _ {= \operatorname{A}} \times \underbrace {\operatorname{Mat} _ {\mathcal {C} , \mathcal {B}} (\mathrm{id} _ {E})} _ {= \operatorname{P}},
$$

c'est-à-dire : Matc , s (cp) = AP. 

reprenant l'exemple précédent , on obtient deux nouvelles représentations matricielles de l'application $\varphi$ (voir aussi la solution de l 'exercice 2, page 475) : 

$$
\begin{array}{r l} & {\underbrace {\frac {1}{3} \left( \begin{array}{r r r} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 4 & 4 & 4 \end{array} \right)} _ {= \operatorname{Mat} (\varphi , \mathcal {B} _ {\mathbb {R} ^ {3}}, \mathcal {C} _ {\mathbb {R} ^ {3}})} = \underbrace {\frac {1}{3} \left( \begin{array}{r r r} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right)} _ {= \operatorname{P} ^ {- 1}} \underbrace {\left( \begin{array}{r r r} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right)} _ {= \operatorname{Mat} (\varphi , \mathcal {B} _ {\mathbb {R} ^ {3}})},} \\ & {\underbrace {\left( \begin{array}{r r r} 1 & 1 & 4 \\ 0 & - 1 & 4 \\ - 1 & 0 & 4 \end{array} \right)} _ {\operatorname{Mat} (\varphi , \mathcal {C} _ {\mathbb {R} ^ {3}}, \mathcal {B} _ {\mathbb {R} ^ {3}})} = \underbrace {\left( \begin{array}{r r r} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right)} _ {= \operatorname{Mat} (\varphi , \mathcal {B} _ {\mathbb {R} ^ {3}})} \underbrace {\left( \begin{array}{r r r} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right)} _ {= \operatorname{P}}.} \end{array}
$$

EXERCICE 4 Soient $f \in \mathcal { L } _ { \mathbb { R } } ( \mathbb { R } ^ { 3 } )$ , B la base canonique de $\mathbb { R } ^ { 3 }$ et $\textrm { \textbf { A } } =$ $\operatorname { M a t } _ { B } ( f )$ définie par 

$$
A = \left( \begin{array}{c c c} a & b & b \\ b & a & b \\ b & b & a \end{array} \right).
$$

1 - Déterminer B, matrice associée à f dans la nouvelle baseU $\mathcal { C } = ( \mathbf { { u } } _ { 1 } , \mathbf { { u } } _ { 2 } , \mathbf { { u } } _ { 3 } )$ OÙ ${ \pmb u } _ { 1 } = ( 1 , 0 , - 1 ) , { \pmb u } _ { 2 } = ( 1 , - 1 , 0 )$ et ${ \pmb u } _ { 3 } = ( 1 , 1 , 1 )$ 

2 - Calculer $\mathrm { B } ^ { n }$ pour tout entier n . 

3 - En déduire que, pour tout $\boldsymbol { n } \in \mathbb { N } ^ { * }$ ， 

$$
\mathrm{A} ^ {n} = \frac {(a - b) ^ {n}}{3} \left( \begin{array}{c c c} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ - 1 & - 1 & 2 \end{array} \right) + \frac {(a + 2 b) ^ {n}}{3} \left( \begin{array}{c c c} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{array} \right).
$$

## 10.5.5 Matrices équivalentes, matrices semblables

DÉFINITION Soient n et p deux entiers naturels non nuls. 

X Soient A et B deux matrices rectangulaires de type $( n , p )$ sur JK. On di que A est équivalente à B si 

$$
\exists \mathrm{P} \in \operatorname{GL} _ {p} (\mathbb {K}) \quad \exists \mathrm{Q} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \mathrm{B} = \mathrm{Q} ^ {- 1} \mathrm{AP}.
$$

Ainsi, deux matrices rectangulaires et de même type sont équivalentes si elles représentent la même application linéaire dans des bases diférentes. 

X Soient A et B deux matrices carrées d 'ordre p sur JK . On dit que A est semblable à B si 

$$
\exists \mathrm{P} \in \operatorname{GL} _ {p} (\mathbb {K}) \quad \mathrm{B} = \mathrm{P} ^ {- 1} \mathrm{AP}.
$$

Ainsi, deux matrices carrées et de même ordre sont semblables si elles repré- sentent le même endomorphisme dans deux bases diférentes. 

## Relation d'équivalence sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$

La notion d 'équivalence entre matrices de type $( n , p )$ définit une relation d'équivalence sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$ au sens de la définition 2 . 28 donnée en page 57. On a e<sub>n</sub> efet les trois propriétés suivantes. 

- Toute matrice A de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ est équivalente à elle-même (propriété de ré- flexivité) puisqu'on peut écrire $\begin{array} { r } { \mathrm { ~  ~ A ~ } = \mathrm { ~  ~ I ~ } _ { n } ^ { - 1 } { \sf A } \mathrm { I } _ { p } } \end{array}$ avec $\begin{array} { r } { \mathrm { I } _ { p } \in \mathsf { G L } _ { p } ( \mathbb { K } ) } \end{array}$ et $\mathrm { I } _ { n } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ 

- Soient A et B deux matrices de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ . Si A est équivalente à B alors B estB , équivalente à A (propriété de symétrie) . En efet, A étant équivalente à il existe $\mathrm { P } \in \mathrm { G L } _ { p } ( \mathbb { K } ) \ \mathrm { e t } \ \mathrm { Q } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ telles que $\mathsf { B } = \mathsf { Q } ^ { - 1 } \mathsf { A P }$ . E n multipliant cette égalité à gauche par $\mathsf { Q }$ et à droite par $\mathrm { P } ^ { - 1 }$ , on en déduit la relation $\mathbf { A } = \mathbf { Q } \bar { \mathbf { B } } \mathbf { P } ^ { - 1 }$ , c'est-à-dire : 

$$
\mathrm{A} = \left(\mathrm{Q} ^ {- 1}\right) ^ {- 1} \mathrm{BP} ^ {- 1}
$$

avec $\mathrm { P } ^ { - 1 } \in \mathrm { G L } _ { p } ( \mathbb { K } )$ et $\mathsf { Q } ^ { - 1 } \in \mathop { \mathrm { G L } } _ { n } ( \mathbb { K } )$ , vérifiant ainsi que la matrice B est équivalente à la matrice A. 

- Soient A , B et C trois matrices de $\mathrm { M } _ { n , p } ( \mathbb { K } )$ . Si A est équivalente à B et si est équivalente à C alors A est équivalente à C (propriété de transitivité). En efet , A étant équivalente à B, 

$$
\exists \mathrm{P} _ {1} \in \operatorname{GL} _ {p} (\mathbb {K}) \quad \exists \mathrm{Q} _ {1} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \mathrm{B} = \mathrm{Q} _ {1} ^ {- 1} \mathrm{AP} _ {1}.\tag{25}
$$

De même, B étant équivalente à C, 

$$
\exists \mathrm{P} _ {2} \in \operatorname{GL} _ {p} (\mathbb {K}) \quad \exists \mathrm{Q} _ {2} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \mathrm{C} = \mathrm{Q} _ {2} ^ {- 1} \mathrm{BP} _ {2}.\tag{26}
$$

En injectant alors (25) dans (26) , on obtient 

$$
\mathrm{C} = \mathrm{Q} _ {2} ^ {- 1} \mathrm{Q} _ {1} ^ {- 1} \mathrm{AP} _ {1} \mathrm{P} _ {2},
$$

qui s 'écrit aussi , puisque $\mathsf Q _ { 2 } ^ { - 1 } \mathsf Q _ { 1 } ^ { - 1 } = \left( \mathsf Q _ { 1 } \mathsf Q _ { 2 } \right) ^ { - 1 }$ 

$$
\mathrm{C} = \left(\mathrm{Q} _ {1} \mathrm{Q} _ {2}\right) ^ {- 1} \mathrm{A} \left(\mathrm{P} _ {1} \mathrm{P} _ {2}\right)
$$

avec $\mathsf { P } _ { 1 } \mathsf { P } _ { 2 } \in \mathrm { G L } _ { p } ( \mathbb { K } )$ e t $\mathrm { Q } _ { 1 } \mathrm { Q } _ { 2 } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ . On a ainsi vérifié que C était équivalente à A. 

En procédant comme ci-dessus, on vérifie facilement que la relation $\ll \mathrm { ~ \bf ~ A ~ }$ est semblable à B » définit une relation d 'équivalence sur $\mathbf { M } _ { p } ( \mathbb { K } )$ au sens de la définition 2.28. 

PROPOSITION 10.18 Soit $\mathbf { A } \in \mathbf { M } _ { n , p } ( \mathbb { K } )$ . Une condition nécessaire et $s u f \mathbb { \beta } \mathrm { . }$ sante pour que A soit de rang r est qu 'elle soit équivalente à la matrice $\mathrm { J } _ { r }$ definze $p a r ^ { ( 1 0 ) }$ 

$$
J _ {r} = \left( \begin{array}{c c} I _ {r} & 0 _ {r, p - r} \\ \hline 0 _ {n - r, r} & 0 _ {n - r, p - r} \end{array} \right).
$$

Démonstration Supposons A équivalente à $\mathbf { J } _ { r }$ . Cela signifie qu 'il existe une matrice inversible P d'ordre $p$ et une matrice inversible $\mathsf { Q }$ d 'ordre n telles que $\mathbf { J } _ { r } = \mathsf { Q } ^ { - 1 } \mathbf { A } \mathbf { P }$ , d'où 

$$
\operatorname{rg} \left(\mathrm{J} _ {r}\right) = \operatorname{rg} \left(\mathrm{Q} ^ {- 1} \mathrm{AP}\right).
$$

Or , $\operatorname { r g } \left( \operatorname { Q } ^ { - 1 } \mathrm { A P } \right) = \operatorname { r g } \left( \mathrm { A } \right)$ puisque les deux matrices ${ { \sf Q } ^ { - 1 } }$ et $\mathrm { P }$ sont inversibles (voir la proposition 1 0 . 1 4) , et il est clair que le rang de la matrice $\mathrm { J } _ { r }$ est $^ { r , }$ . Par conséquent, 

$$
r = \operatorname{rg} (\mathrm{A}).
$$

Réciproquement, supposons A de rang $r$ et montrons que A est alors équivalente à ${ \mathrm { J } } _ { r }$ . Utilisons pour cela une application linéaire $\varphi$ de $E$ dans $F$ telle que $\mathrm { M a t } _ { B _ { E } , B _ { F } } ( \varphi ) = \mathbf { A }$ avec $\boldsymbol { B } _ { E }$ une base de $E$ et $\boldsymbol { B } _ { F }$ une base de $F .$ . Le but est ic de trouver une base $\mathcal { C } _ { E }$ de $E$ et une base $\mathcal { C } _ { F }$ de $F$ de telle sorte que la matrice associée à $\varphi$ relativement à $\mathcal { C } _ { E }$ et $\mathcal { C } _ { F }$ soit $\mathrm { J } _ { r _ { \mathrm { i } } }$ i ce qui terminera la démonstration puisque les deux matrices A et $\mathbf { J } _ { r }$ représentant la même application linéaire $\varphi$ relativement à des bases diférentes, nous aurons ainsi montré $\mathrm { \ q u } ^ { * }$ 'elles sont équivalentes. Rappelons que $r \leqslant p$ et $r \leqslant n$ . Nous n'efectuons la démonstration que dans le cas où $\textit { r } < \textit { p }$ et $r \ < \ n$ . Dans les autres cas , elle $\mathbf { s } ^ { \prime }$ efectue selon le même modèle. Elle est laissée en exercice. Reprenons les notations de la démonstration du théorème 9 . 1 (théorème du rang, voir pape 395) . On désigne par $B _ { \mathrm { K e r } \varphi } = ( \pmb { w } _ { 1 } , \dots , \pmb { w } _ { p - r } )$ une base de Ker $\varphi$ et par $\mathcal { B } _ { \mathrm { I m } \varphi } = ( \ell _ { 1 } , \ldots , \ell _ { r } )$ une base de lm $\varphi .$ . Les vecteurs $\mathbf { \boldsymbol { w } } _ { 1 } , \dots , \mathbf { \boldsymbol { w } } _ { p - r }$ appartiennent au noyau de $\varphi .$ . Ils vérifient ainsi : 

$$
\forall i \in \{1, \dots , p - r \} \quad \varphi (\boldsymbol {w} _ {i}) = \mathbf {0} _ {F}.\tag{27}
$$

Soit $\mathcal C _ { E } = ( \boldsymbol u _ { 1 } , \dots , \boldsymbol u _ { r } , \boldsymbol w _ { 1 } , \dots , \boldsymbol w _ { p - r } )$ où les vecteurs $\mathbf { } u _ { 1 } , \ldots , \mathbf { } u _ { r }$ r de E vérifient 

$$
\forall i \in \{1, \dots , r \} \quad \varphi (\boldsymbol {u} _ {i}) = \ell_ {i}.\tag{28}
$$

D'après la démonstration du théorème 9 . 1 , la famille $\mathcal { C } _ { E }$ constitue bien une base de E. La baseF. $\mathcal { C } _ { F }$ de F s'obtient en complétant $B _ { \mathrm { I m } \varphi }$ par $n - r$ vecteurs de $F .$ Notons-les $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { n - r }$ · On $\mathbf { a } : { \mathcal { C } } _ { F } = ( \ell _ { 1 } , \ldots , \ell _ { r } , v _ { 1 } , \ldots , v _ { n - r } )$ Écrivons à présent la matrice associée à $\varphi$ relativement aux nouvelles bases $\mathcal { C } _ { E }$ et $\mathcal { C } _ { F }$ . Elle se déduit de (27) et (28) : 

$$
\varphi (\boldsymbol {u} _ {1}) \varphi (\boldsymbol {u} _ {2}) \dots \varphi (\boldsymbol {u} _ {r}) \varphi (\boldsymbol {w} _ {1}) \dots \varphi (\boldsymbol {w} _ {p - r})
$$

$$
\operatorname{Mat} _ {\mathcal {C} _ {E}, \mathcal {C} _ {F}} (\varphi) = \left( \begin{array}{c c c c c c c c c} \hline 1 & 0 & \dots & 0 & 0 & \dots & 0 \\ 0 & 1 & & \vdots & \vdots & & \vdots \\ \vdots & \ddots & \ddots & 0 & \vdots & & \vdots \\ 0 & \dots & 0 & 1 & 0 & \dots & 0 \\ \hline \hline 0 & \dots & \dots & 0 & 0 & \dots & 0 \\ \vdots & & & \vdots & \vdots & & \vdots \\ 0 & \dots & \dots & 0 & 0 & \dots & 0 \\ \hline \end{array} \right) \begin{array}{l} \ell_ {1} \\ \ell_ {2} \\ \vdots \\ \ell_ {r} \\ v _ {1} \\ \vdots \\ v _ {n - r} \end{array}
$$

C'est la matrice $\mathrm { J } _ { r }$ . La démonstration est terminée. 

Il vient immédiatement de la proposition 1 0 . 1 8 les résultats suivants. 

Soient A, B deux matrices rectangulaires de type $( n , p )$ sur JK. Une condition nécessaire et sufisante pour que A et B soient équiva lentes est que 

$$
\operatorname{rg} (\mathrm{A}) = \operatorname{rg} (\mathrm{B}).
$$

Démonstration Il est clair que si A et B sont équivalentes alors elles on<sub>t</sub> même rang (puisqu'elles représentent la même application linéaire dans des bases diférentes) . Réciproquement , si elles ont même rang, alors , d'après la proposition 1 0 . 1 8 , elles sont toutes les deux équivalentes à la matrice $\mathrm { J } _ { r }$ . . Elles sont donc équivalentes entre elles par transitivité de la relation d'équivalenceD entre matrices . □ 

Le rang d 'une matrice et celui de sa transposée sont égaux. Autrement dit, pour tout $\mathbf { A } \in \mathbf { M } _ { n , p } ( \mathbb { K } )$ 

$$
\operatorname{rg} (\mathbf {A}) = \operatorname{rg} \left(\mathbf {A} ^ {T}\right).
$$

Démonstration Soit A une matrice de type $( n , p )$ à coeficients dans lK et de rang r . D ' après la proposition 1 0 . 1 8 , il existe deux matrices P et ${ \sf Q } , { \sf P } \in \mathop { \bf G L } _ { p } ( \mathbb { K } )$ et $\mathrm { Q } \in \operatorname { G L } _ { n } ( \mathbb { K } )$ , telles que ${ \bf J } _ { r } = { \bf Q } ^ { - 1 } { \bf A } { \bf P }$ , d 'où, en passant à la transposition, 

$$
\mathbf {J} _ {r} ^ {T} = \left(\mathbf {Q} ^ {- 1} \mathbf {A} \mathbf {P}\right) ^ {T} = \mathbf {P} ^ {T} \mathbf {A} ^ {T} (\mathbf {Q} ^ {- 1}) ^ {T},
$$

c'est-à-dire, en tenant compte que $( \mathsf { Q } ^ { - 1 } ) ^ { T } = ( \mathsf { Q } ^ { T } ) ^ { - 1 }$ • 

$$
\mathrm{J} _ {r} ^ {T} = \mathrm{P} ^ {T} \mathrm{A} ^ {T} (\mathrm{Q} ^ {T}) ^ {- 1}.
$$

En multipliant à gauche par $( \mathsf { P } ^ { T } ) ^ { - 1 }$ et à droite par $\mathsf { Q } ^ { T }$ , on obtient 

$$
\mathbf {A} ^ {T} = \left(\mathbf {P} ^ {T}\right) ^ {- 1} \mathbf {J} _ {r} ^ {T} \mathbf {Q} ^ {T},
$$

et, en passant au rang, 

$$
\operatorname{rg} \left(\mathrm{A} ^ {T}\right) = \operatorname{rg} \left(\left(\mathrm{P} ^ {T}\right) ^ {- 1} \mathrm{J} _ {r} ^ {T} \mathrm{Q} ^ {T}\right) = \operatorname{rg} \left(\mathrm{J} _ {r} ^ {T}\right)
$$

puisque les deux matrices $( \mathsf { P } ^ { T } ) ^ { - 1 }$ et $\mathsf { Q } ^ { T }$ sont inversibles . Il sufit pour conclure de remarquer que $\mathrm { r g } \big ( \mathrm { J } _ { r } ^ { T } \big ) = r$ . On en déduit alors que rg $\left( \mathbf { A } ^ { T } \right) = r$ , ce qui ter-D mine la démonstration puisque nous avons ainsi vérifié que rg $\left( \mathbf { A } ^ { T } \right) = \mathbf { r g } \left( \mathbf { A } \right)$ . 

Remarque Deux matrices semblables sont nécessairement équivalentes (c'estne immédiat) . La réciproque est fausse : deux matrices équivalentes peuvent pas être semblables. Par exemple, les deux matrices 

$$
\left( \begin{array}{c c c} 1 & 1 & 4 \\ 0 & - 1 & 4 \\ - 1 & 0 & 4 \end{array} \right) \quad \text {et} \quad \left( \begin{array}{c c c} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right)
$$

<sub>s</sub>ont équivalentes puisque, d'après la corollaire 1 0 . 2 , elles ont le même rang (qui <sub>v</sub>aut 3) . Elles ne sont pourtant pas semblables puisque les traces sont diférentes <sub>(</sub>nous utilisons ici la notion de trace d 'une matrice carrée qui fait l 'objet de <sub>l'</sub>exercice 5 ci-après , et en particulier la contraposition de l 'implication « si deux matrices sont semblables alors elles ont la même trace » (voir la question 4 du même exercice) . 

## 10.6 Exercices de synthèse

ExERCICE 5 Soit $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ . On appelle trace de A, et on note $\operatorname { T r } ( \mathbf { A } )$ , la somme des éléments de sa diagonale. A utrement dit, si $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ alors 

$$
\mathrm{Tr} (\mathrm{A}) \stackrel {d \acute {e} f.} {=} \sum_ {i = 1} ^ {n} a _ {i i}.
$$

1 Montrer que TI· constitue une forme linéaire sur $\mathrm { M } _ { n } ( \mathbb { K } )$ 

- Soit $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { R } )$ . Montrer que $\mathrm { T r } ( \mathrm { A } ^ { T } \mathrm { A } ) = 0 \iff \mathrm { A } = 0 _ { n }$ 

- Montrer que $\mathrm { T r } ( \mathrm { A B } ) = \mathrm { T r } ( \mathrm { B A } )$ pour tous $\mathrm { A } \in \mathrm { M } _ { n , p } ( \mathbb { K } ) \ e t \ \mathrm { B } \in \mathrm { M } _ { p , n } ( \mathbb { K } )$ 

4 - Soient A et B deux matrices de $\mathrm { M } _ { n } ( \mathbb { K } )$ . Déduire de la question précédente que si A et B sont semblables alors $\operatorname { T r } ( \mathbf { A } ) = \operatorname { T r } ( \mathbf { B } )$ 

5 - Avons-nous $\mathrm { T r } ( \mathrm { A B C } ) = \mathrm { T r } ( \mathrm { B A C } )$ pour tous A, $\mathrm { B } , \mathrm { C } \in \mathrm { M } _ { n } ( \mathbb { K } ) \ \sharp$ Indication : on pourra considérer les matrice 

$$
\mathrm{A} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right), \quad \mathrm{B} = \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right) \quad e t \quad \mathrm{C} = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right).
$$

6 Les matrices suivantes sont- elles semblables ? 

$$
\mathrm{A} = \left( \begin{array}{c c c} 1 & - 1 & 4 \\ 2 & - 2 & 8 \\ 3 & - 3 & 1 2 \end{array} \right) \quad e t \quad \mathrm{B} = \left( \begin{array}{c c c} 1 & 3 & 4 \\ 0 & - 2 & 6 \\ 0 & 8 & 1 2 \end{array} \right).
$$

O n considère l 'application f qui à tout polynôme P d e $\mathbb { R } _ { 3 } [ X ]$ associe le reste de la division euclidienne de P par $X ^ { 2 } - 1$ . On note B la base canonique de $\mathbb { R } _ { 3 } [ X ]$ 

1 - Montrer que f est un endomorphisme de $\mathbb { R } _ { 3 } [ X ]$ 

2 - Montrer que $\mathcal { C } ~ = ~ \big ( 1 , X - 1 , X ^ { 2 } - 1 , ( X ^ { 2 } - 1 ) ( X + 1 ) \big )$ est une base de $\mathbb { R } _ { 3 } [ X ]$ . Expliciter les deux matrices $\operatorname { M a t } _ { B } ( f )$ et $\operatorname { M a t } _ { C } ( f )$ 

3 - Calculer rg f . Déterminer l 'image et le noyau de f et montrer que Ker f EB lm $f = E$ 

4 - Montrer que f e s t u n projecteur d e $\mathbb { R } _ { 3 } [ X ]$ 

Soient E un �- espace de dimension 3 muni d 'une base $\boldsymbol { B } =$ $( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ et f l 'endomorphisme de E dont la matrice relativement à B est 

$$
M = \left( \begin{array}{r r r} 2 & 1 & 0 \\ - 3 & - 1 & 1 \\ 1 & 0 & - 1 \end{array} \right).
$$

1 - Déterminer le rang de f . L 'application f est-elle bijective ? En déduir<sub>e</sub> $\dim _ { \mathbb { R } } ( \operatorname { K e r } f )$ 

- Soit $k \in \mathbb { N } , k \geqslant 2$ . Calculer $\operatorname { M a t } _ { B } ( f ^ { k } )$ . Déterminer le rang de $f ^ { k }$ et $e n$ <sub>déduire</sub> <sub>dimIR (Ker</sub> <sub>J</sub>k <sub>) .</sub> 

- Soit v � Ker $f ^ { 2 }$ . Montrer que ${ \mathcal C } = ( f ^ { 2 } ( v ) , - f ( v ) , v )$ est une base de Écrire $\mathbf { M } ^ { \prime } = \mathbf { M a t } c ( f )$ 

$\textit { 4 - O n }$ désigne par P la matrice de passage de B à Calculer P et $\mathrm { P } ^ { - 1 }$ lorsque $\pmb { v } = \pmb { e } _ { 3 }$ et vérifier que $\mathrm { M } ^ { \prime } = \mathrm { P } ^ { - 1 } \mathrm { M } \bar { \mathrm { P } }$ 

5 - On pose ${ \bf N } = { \bf M } + { \bf I }$ Calculer $\mathrm { N } ^ { n }$ en fonction de M pour $n \in \mathbb { N }$ . En déduire l 'expression de $\mathrm { N } ^ { n }$ 

6 - Soient $( p _ { n } ) _ { n \in \mathbb { N } } , ( q _ { n } ) _ { n \in \mathbb { N } }$ et $( r _ { n } ) _ { n \in \mathbb { N } }$ trois suites réelles définies par récurrenceE N* , $p a r \ p _ { 0 } = 0 , q _ { 0 } = 1 , r _ { 0 } = 0 \ e t ,$ pour $\boldsymbol { n } \in \mathbb { N } ^ { * }$ par 

$$
p _ {n} = 3 p _ {n - 1} + q _ {n - 1}, \quad q _ {n} = - 3 p _ {n - 1} + r _ {n - 1}, \quad r _ {n} = p _ {n - 1}.
$$

Trouver les expressions de $p _ { n } , q _ { n } , r _ { n }$ en fonction de n . 

## 10.7 Solution des exercices

Solution de l'exercice 1 

1 - Calculons les premières puissances de B : 

$$
\mathrm{B} = \left( \begin{array}{c c c} 0 & 0 & 0 \\ a & 0 & 0 \\ c & b & 0 \end{array} \right), \quad \mathrm{B} ^ {2} = \left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 0 \\ a b & 0 & 0 \end{array} \right), \quad \mathrm{B} ^ {3} = \left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right).
$$

Ainsi , $\mathrm { ~ B ^ { \ / k } ~ } = \mathrm { ~ 0 ~ }$ pour tout entier $k \geqslant 3$ . Puisque la matrice unité commutebinôme de avec toute matrice (du même ordre) , on peut utiliser la formule du E N, Newton pour calculer $\mathsf { A } ^ { n }$ . Pour tout $n \in \mathbb { N }$ 2 

$$
\mathrm{A} ^ {n} = (\mathrm{B} + \mathrm{I}) ^ {n} = \sum_ {k = 0} ^ {n} {\binom {n} {k}} \mathrm{B} ^ {k} \mathrm{I} ^ {n - k} = \mathrm{I} + n \mathrm{B} + \frac {n (n - 1)}{2} \mathrm{B} ^ {2}.
$$

On obtient, pour tout $n \in \mathbb { N } .$ 

$$
\mathrm{A} ^ {n} = \left( \begin{array}{c c c} 1 & 0 & 0 \\ n a & 1 & 0 \\ n c + \frac {n (n - 1)}{2} a b & n b & 1 \end{array} \right).
$$

2 - De $\begin{array} { r } { \mathrm { ~ B ~ } = \mathrm { ~ A ~ } - \mathrm { ~ I ~ } } \end{array}$ il vient $\mathrm { B } ^ { 3 } = ( \mathrm { A } - \mathrm { I } ) ^ { 3 } = \mathrm { A } ^ { 3 } - 3 \mathrm { A } ^ { 2 } + 3 \mathrm { A } - \mathrm { I } = 0 ,$ , d'où $\mathrm { A } ^ { 3 } = 3 \mathrm { A } ^ { 2 } - 3 \mathrm { A } + \mathrm { I } .$ 

_ Pour $n \geqslant 3 .$ , en multipliant l 'égalité $\mathrm { A } ^ { 3 } = 3 \mathrm { A } ^ { 2 } - 3 \mathrm { A } + \mathrm { I }$ par $\mathsf { A } ^ { n - 3 }$ , on obtient : $\overset { \vartriangle } { \mathrm { A } ^ { n } } = 3 \mathrm { A } ^ { n - 1 } - 3 \mathrm { A } ^ { n - 2 } + \mathrm { A } ^ { n - 3 }$ pour tout entier $n \geqslant 3$ 

## Solution de l'exercice

La base B est la base canonique de l'espace vectoriel $\mathbb { R } ^ { 3 }$ . première vue, <sub>l</sub>a deuxième base $\mathcal { C }$ semble quelconque. Il $\mathbf { n } ^ { \prime } \mathrm { e n }$ est rien . Les vecteurs qui la composent sont ce qu'on appelle des vecteurs propres. Ils dépendent de l'endomorphisme $f$ considéré. Pour les obtenir, nous avons dû procéder à un calcul préalable non explicité pour l'instant. L 'étude et la recherche de vecteurs propres pour un endomorphisme feront l 'objet du chapitre 1 2 . On a entre les vecteurs de $_ { \mathfrak { z } }$ et ceux de $\mathcal { C }$ les deux systèmes de relations 

$$
\left(\mathrm{S} _ {1}\right) \left\{ \begin{array}{l} \boldsymbol {u} _ {1} = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {3} \\ \boldsymbol {u} _ {2} = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {2} \\ \boldsymbol {u} _ {3} = \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + \boldsymbol {e} _ {3} \end{array} \quad \text {et} \quad \left(\mathrm{S} _ {2}\right) \left\{ \begin{array}{l} \boldsymbol {e} _ {1} = \frac {1}{3} (\boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}) \\ \boldsymbol {e} _ {2} = \frac {1}{3} (\boldsymbol {u} _ {1} - 2 \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}) \\ \boldsymbol {e} _ {3} = \frac {1}{3} (- 2 \boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}) \end{array} \right. \right.
$$

Pour calculer la matrice associée à f relativement à la base $B ,$ il faut au préalable calculer les trois vecteurs $f ( e _ { 1 } ) , f ( e _ { 2 } ) , f ( e _ { 3 } )$ et les exprimer par rapport aux trois vecteurs $e _ { 1 } , e _ { 2 }$ et e3 . On a : 

$$
\left(\mathrm{S} _ {3}\right) \left\{ \begin{array}{l l} f \left(\boldsymbol {e} _ {1}\right) = (2, 1, 1) = 2 \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + \boldsymbol {e} _ {3} \\ f \left(\boldsymbol {e} _ {2}\right) = (1, 2, 1) = \boldsymbol {e} _ {1} + 2 \boldsymbol {e} _ {2} + \boldsymbol {e} _ {3} \\ f \left(\boldsymbol {e} _ {3}\right) = (1, 1, 2) = \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + 2 \boldsymbol {e} _ {3} \end{array} \right..
$$

Remarquons que, puisque $_ { \mathfrak { z } }$ est la base canonique, les décompositions de $f ( e _ { 1 } )$ $f ( e _ { 2 } ) , f ( e _ { 3 } )$ par rapport à $e _ { 1 } , e _ { 2 }$ , e3 sont immédiates . O n en déduit alors : 

$$
\operatorname{Mat} _ {\mathcal {B}} (f) = \left( \begin{array}{c c c} f (\boldsymbol {e} _ {1}) & f (\boldsymbol {e} _ {2}) & f (\boldsymbol {e} _ {3}) \\ 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \boldsymbol {e} _ {3} \end{array} .
$$

Pour calculer la matrice associée à f relativement à la base ${ \mathcal { C } } ,$ , il faut cette fois-ci commencer par calculer $f ( \pmb { u } _ { 1 } ) , f ( \pmb { u } _ { 2 } ) , f ( \pmb { u } _ { 3 } )$ . On a : 

$$
\left(\mathrm{S} _ {4}\right) \left\{ \begin{array}{l l} f (\boldsymbol {u} _ {1}) = (1, 0, - 1) = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {3} \\ f (\boldsymbol {u} _ {2}) = (1, - 1, 0) = \boldsymbol {e} _ {1} - \boldsymbol {e} _ {2} \\ f (\boldsymbol {u} _ {3}) = (4, 4, 4) = 4 \boldsymbol {e} _ {1} + 4 \boldsymbol {e} _ {2} + 4 \boldsymbol {e} _ {3} \end{array} \right.
$$

Attention, il faut maintenant décomposer ces vecteurs par rapport aux trois vecteurs ${ \mathbf { } } { \mathbf { } } { \mathbf { } } _ { 1 } , { \mathbf { } } { \mathbf { } } { \mathbf { } } { \mathbf { } } _ { 2 }$ et u3 . En utilisant le système de relations $\left( \mathbf { S } _ { 2 } \right)$ , on obtient : 

$$
f \left(\boldsymbol {u} _ {1}\right) = \boldsymbol {u} _ {1}, \quad f \left(\boldsymbol {u} _ {2}\right) = \boldsymbol {u} _ {2}, \quad f \left(\boldsymbol {u} _ {3}\right) = 4 \boldsymbol {u} _ {3}.
$$

On en déduit l'expression suivante (au chapitre 1 2, nous verrons que ce n <sup>'</sup>es<sub>t</sub> pas un hasard si cette matrice est diagonale. Les éléments diagonaux s'appellen<sub>t</sub> des valeurs propres) : 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) = \left( \begin{array}{c c c} f (\boldsymbol {u} _ {1}) & f (\boldsymbol {u} _ {2}) & f (\boldsymbol {u} _ {3}) \\ 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 4 \end{array} \right) \begin{array}{c} \boldsymbol {u} _ {1} \\ \boldsymbol {u} _ {2} \\ \boldsymbol {u} _ {3} \end{array} .
$$

Pour calculer la matrice associée à f relativement aux bases $_ { \mathfrak { z } }$ et ${ \mathcal { C } } ,$ , il faut cette fois-ci décomposer les vecteurs $f ( e _ { 1 } ) , f ( e _ { 2 } ) , f ( e _ { 3 } )$ (nous les avons déjà calculés plus haut , voir le système $\left( \mathsf { S } _ { 3 } \right) )$ par rapport aux vecteurs ${ \mathbf { } } { \mathbf { } } { \mathbf { } } { \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 }$ et $\mathbf { \delta } \mathbf { \em { u } } _ { 3 }$ En injectant les relations du système $\left( \mathbf { S } _ { 2 } \right)$ dans celles du système (83 ) , il vient : 

$$
\left\{ \begin{array}{l} f (e _ {1}) = \frac {1}{3} (\boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + 4 \boldsymbol {u} _ {3}) \\ f (e _ {2}) = \frac {1}{3} (\boldsymbol {u} _ {1} - 2 \boldsymbol {u} _ {2} + 4 \boldsymbol {u} _ {3}) \\ f (e _ {3}) = \frac {1}{3} (- 2 \boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + 4 \boldsymbol {u} _ {3}) \end{array} \right.
$$

On en déduit alors l'expression suivante : 

$$
\operatorname{Mat} _ {\mathcal {B}, \mathcal {C}} (f) = \frac {1}{3} \left( \begin{array}{c c c} f (\boldsymbol {e} _ {1}) & f (\boldsymbol {e} _ {2}) & f (\boldsymbol {e} _ {3}) \\ 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 4 & 4 & 4 \end{array} \right) \begin{array}{c} \boldsymbol {u} _ {1} \\ \boldsymbol {u} _ {2} \\ \boldsymbol {u} _ {3} \end{array} .
$$

Enfin, pour calculer la matrice associée à f relativement aux bases $\mathcal { C }$ et $_ { \mathfrak { z } }$ , il faut décomposer les vecteurs $f ( \pmb { u } _ { 1 } ) , f ( \pmb { u } _ { 2 } ) , f ( \pmb { u } _ { 3 } )$ par rapport aux vecteurs $e _ { 1 }$ $e _ { 2 }$ et e3 • C 'est précisément ce que contient le système (84 ) . O n a donc : 

$$
\operatorname{Mat} _ {\mathcal {C}, \mathcal {B}} (f) = \left( \begin{array}{c c c} f (\boldsymbol {u} _ {1}) & f (\boldsymbol {u} _ {2}) & f (\boldsymbol {u} _ {3}) \\ 1 & 1 & 4 \\ 0 & - 1 & 4 \\ - 1 & 0 & 4 \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \boldsymbol {e} _ {3} \end{array} .
$$

Remarquons que ces quatre matrices, bien que diférentes, représentent néanmoins le même endomorphisme. 

## Solution de l'exercice

Dans cet exercice, A désigne une matrice carrée d'ordre n sur On suppose que A est la matrice associée à un endomorphisme $\varphi$ de $E ,$ où E désigne un OC-espace vectoriel de dimension n, relativement à une base $_ { \mathfrak { z } }$ de $E .$ Notons $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ 

1 L'indice de nilpotence de l a matrice A est égal à celui de l'endomorphisme 'P De plus , on sait ( cf. exercice 1 , page 377) que si� $\varphi$ est nilpotent d 'indice $p$ alors $p \leqslant n ,$ ce qui termine la démonstration. 

Supposons $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ triangulaire supérieure stricte. Pour montrer que A est nécessairement nilpotente, nous procédons en n étapes. Nous commençons (première étape) par exprimer les images par $\varphi$ des vecteurs de la base B. Les informations recherchées sont contenues dans la matrice A. En efet , A étant la matrice représentative de $\varphi$ dans $B ,$ la j-ième colonne de A contient les coordonnées dans la base d'arrivée (ici égale à la base de départ B) du vecteur $\varphi ( e _ { j } )$ · Puisque $a _ { i j } = 0$ dès que $i \geqslant j$ , on a : 

$$
\mathrm{A} = \left( \begin{array}{c c c c c} \varphi (e _ {1}) & \varphi (e _ {2}) & \varphi (e _ {3}) & & \varphi (e _ {n}) \\ 0 & a _ {1 2} & a _ {1 3} & & a _ {1 n} \\ 0 & 0 & a _ {2 3} & & a _ {2 n} \\ 0 & 0 & 0 & & a _ {3 n} \\ \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & 0 & & a _ {n - 1, n} \\ 0 & 0 & 0 & & 0 \end{array} \right) \begin{array}{c} e _ {1} \\ e _ {2} \\ e _ {3} \\ \vdots \\ e _ {n - 1} \\ e _ {n} \end{array}
$$

et on en déduit : 

$$
\left\{ \begin{array}{r c l} \text {pour} j = 1: & \varphi (e _ {1}) & = \mathbf {0} _ {E}, \\ \text {pour} j = 2: & \varphi (e _ {2}) & = a _ {1 2} e _ {1}, \\ \text {pour} j = 3: & \varphi (e _ {3}) & = a _ {1 3} e _ {1} + a _ {2 3} e _ {2}, \\ \vdots \\ \text {pour} j = n: & \varphi (e _ {n}) & = a _ {1 n} e _ {1} + a _ {2 n} e _ {2} + a _ {3 n} e _ {3} + \ldots + a _ {n - 1, n} e _ {n - 1}. \end{array} \right.
$$

En résumé, on a obtenu queE $\varphi ( e _ { 1 } ) = \mathbf { 0 } _ { E }$ etE $\varphi ( e _ { j } ) \in$ Vect $\displaystyle ( e _ { 1 } , \ldots , e _ { j - 1 } )$ pour tout $j \in \{ 2 , 3 , . . . , n \}$ . En particulier , $\varphi ( e _ { 2 } ) \in \mathrm { V e c t } \left( e _ { 1 } \right)$ 

Nous nous intéressons à présent (c'est la deuxième étape) aux images par $\varphi ^ { 2 }$ des vecteurs de B. À l'évidence, l'image par $\varphi ^ { 2 }$ de $e _ { 1 }$ est le vecteur nul . En efet, 

$$
\varphi^ {2} (\pmb {e} _ {1}) = \varphi (\varphi (\pmb {e} _ {1})) = \varphi (\pmb {0} _ {E}) = \pmb {0} _ {E}
$$

puisque $\varphi ( e _ { 1 } ) = \mathbf { 0 } _ { E }$ et cp est linéaire. L 'image parE $\varphi ^ { 2 }$ de $e _ { 2 }$ est aussi le vecteurE nul. En efet ,OE $\varphi ^ { 2 } ( e _ { 2 } ) = \varphi ( \varphi ( e _ { 2 } ) )$ . Or, $\varphi ( e _ { 2 } ) \in \operatorname { K e r } \varphi$ car $\varphi ( e _ { 2 } ) \in \mathrm { V e c t } \left( e _ { 1 } \right)$ et $\varphi ( e _ { 1 } ) = \mathbf { 0 } _ { E }$ (résultats établis à la première étape) . Donc,E $\varphi ^ { 2 } ( e _ { 2 } ) = \mathbf { 0 } _ { E }$ Soit $j \in \{ 3 , \ldots , n \}$ . De $\varphi ( e _ { j } ) \in$ Vect $( e _ { 1 } , \ldots , e _ { j - 1 } )$ ( cf. étape 1), il vient : 

$$
\varphi^ {2} (\boldsymbol {e} _ {j}) \in \operatorname{Vect} \left(\varphi (\boldsymbol {e} _ {1}), \dots , \varphi (\boldsymbol {e} _ {j - 1})\right).
$$

$$
\operatorname{Or}, \varphi (\boldsymbol {e} _ {1}) = \mathbf {0} _ {E}, \varphi (\boldsymbol {e} _ {2}) \in \operatorname{Vect} (\boldsymbol {e} _ {1}), \dots , \varphi (\boldsymbol {e} _ {j - 1}) \in \operatorname{Vect} (\boldsymbol {e} _ {1}, \dots , \boldsymbol {e} _ {j - 2}). D ^ {\prime} o u
$$

$$
\varphi^ {2} (\boldsymbol {e} _ {j}) \in \operatorname{Vect} \left(\boldsymbol {e} _ {1}, \dots , \boldsymbol {e} _ {j - 2}\right).
$$

En résumé, on a obtenu d 'une part queE $\varphi ^ { 2 } ( e _ { 1 } ) = \varphi ^ { 2 } ( e _ { 2 } ) = \mathbf { 0 } _ { E }$ et d'autre part queE $\varphi ^ { 2 } ( e _ { j } ) \in \mathrm { V e c t } \left( e _ { 1 } , \dots , e _ { j - 2 } \right)$ pour tout $j \in \{ 3 , . . . , n \}$ . En particulier, $\varphi ^ { 2 } ( e _ { 3 } ) \in \dot { \mathrm { V e c t } } ( e _ { 1 } )$ 

Nous nous intéressons dans cette troisième étape aux images parE OE $\varphi ^ { 3 }$ des vecteurs de B. Si $j \in \{ 1 , 2 \}$ alors de $\varphi ^ { 2 } ( e _ { j } ) = \mathbf { 0 } _ { E } \ ( c f .$ étape 2) il vient : 

$$
\varphi^ {3} (\boldsymbol {e} _ {j}) = \varphi (\varphi^ {2} (\boldsymbol {e} _ {j})) = \varphi (\mathbf {0} _ {E}) = \mathbf {0} _ {E}.
$$

De plus, $\varphi ^ { 3 } ( e _ { 3 } ) = \varphi ( \varphi ^ { 2 } ( e _ { 3 } ) ) . \mathrm { O r } , \varphi ^ { 2 } ( e _ { 3 } ) \in$ Ker <p car $\varphi ^ { 2 } ( e _ { 3 } ) \in \mathrm { V e c t } ( e _ { 1 } )$ (ré- sultat établi à l'étape 2) etE E $\varphi ( { \boldsymbol { e } } _ { 1 } ) = \mathbf { 0 } _ { E } ~ . ~ \mathrm { O n }$ a donc aussi $\varphi ^ { 3 } ( e _ { 3 } ) = \mathbf { 0 } _ { E }$ Soit $j \in \{ 4 , \ldots , n \}$ . De $\varphi ^ { 2 } ( e _ { j } ) \in \mathrm { V e c t } \left( e _ { 1 } , \ldots , e _ { j - 2 } \right)$ ( cf. étape 2) il vient 

$$
\varphi^ {3} (\boldsymbol {e} _ {j}) \in \operatorname{Vect} \left(\varphi (\boldsymbol {e} _ {1}), \dots , \varphi (\boldsymbol {e} _ {j - 2})\right).
$$

$$
\operatorname{Or}, \varphi (\boldsymbol {e} _ {1}) = \mathbf {0} _ {E}, \varphi (\boldsymbol {e} _ {2}) \in \operatorname{Vect} \left(\boldsymbol {e} _ {1}\right), \dots , \varphi (\boldsymbol {e} _ {j - 2}) \in \operatorname{Vect} \left(\boldsymbol {e} _ {1}, \dots , \boldsymbol {e} _ {j - 3}\right). D ^ {\prime} o u
$$

$$
\varphi^ {3} (\pmb {e} _ {j}) \in \mathrm{Vect} (\pmb {e} _ {1}, \dots , \pmb {e} _ {j - 3}).
$$

En résumé, on a obtenu, à l 'issue de la troisième étape, queOE E E $\varphi ^ { 3 } ( e _ { 1 } ) = \varphi ^ { 3 } ( e _ { 2 } ) =$ $\varphi ^ { 3 } ( e _ { 3 } ) = \mathbf { 0 } _ { E }$ et $\varphi ^ { 3 } ( e _ { j } ) \in \mathrm { V e c t } \left( e _ { 1 } , \dots , e _ { j - 3 } \right)$ pour tou $j \in \{ 4 , \ldots , n \}$ avec, en particulier, $\varphi ^ { 3 } ( e _ { 4 } ) \in \mathrm { \dot { V } e c t } \left( e _ { 1 } \right)$ 

Plus généralement, o n obtient, à l'issue de l a k-ième étape, queE E $\varphi ^ { k } ( e _ { j } ) = \mathbf { 0 } _ { E }$ pour touE $j ~ \in ~ \{ 1 , 2 , \ldots , k \}$ et $\varphi ^ { k } ( e _ { j } ) ~ \in ~ \operatorname { V e c t } \left( e _ { 1 } , e _ { 2 } , \ldots , e _ { j - k } \right)$ pour tout $j \in \{ k + 1 , \ldots , n \}$ 

A l 'issue de la (n - 1 )-ième étape, on obtient queE E $\varphi ^ { n - 1 } ( e _ { j } ) = \mathbf { 0 } _ { E }$ pour tout $j \in \{ 1 , 2 , \ldots , n - 1 \}$ et $\varphi ^ { n - 1 } ( e _ { n } ) \ \in \ \mathrm { V e c t } \left( e _ { 1 } \right)$ . Par conséquent, pour tout $j \in \{ 1 , 2 , \ldots , n - 1 \}$ 3 

$$
\varphi^ {n} (\pmb {e} _ {j}) = \varphi (\varphi^ {n - 1} (\pmb {e} _ {j})) = \varphi (\mathbf {0} _ {E}) = \mathbf {0} _ {E}.
$$

On a aussi $\varphi ^ { n } ( e _ { n } ) = \varphi ( \varphi ^ { n - 1 } ( e _ { n } ) ) = \mathbf { 0 } _ { E }$ car $\varphi ^ { n - 1 } ( e _ { n } ) \in \mathrm { K e r } \varphi$ . On a ainsi vérifié que l'image par $\varphi ^ { n }$ de chacun de vecteurs de B était le vecteur nul. L'application composée $\varphi ^ { n }$ est donc l'application nulle, ce qui implique $\mathrm { A } ^ { n } = 0$ et montre que A est nilpotente. Son indice de nilpotence est inférieur ou éga à n. 

3 - Décomposons la matrice A comme la somme de la matrice identité et d'une matrice triangulaire supérieure stricte , $\mathbf { A } = \mathbf { I } + \mathbf { B }$ avec 

$$
\mathrm{B} = \left( \begin{array}{c c c} 0 & 2 & 3 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{array} \right).
$$

D 'après la question précédente, B est nécessairement nilpotente. On a : 

$$
\mathrm{B} ^ {2} = \left( \begin{array}{c c c} 0 & 0 & 4 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right), \qquad \mathrm{B} ^ {3} = \left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right).
$$

Ainsi, grâce à la formule du binôme de Newton, on obtient : 

$$
\mathrm{A} ^ {m} = \mathrm{I} + m \mathrm{B} + \frac {m (m - 1)}{2} \mathrm{B} ^ {2} = \left( \begin{array}{c c c} 1 & 2 m & 2 m ^ {2} + m \\ 0 & 1 & 2 m \\ 0 & 0 & 1 \end{array} \right).
$$

## Solution de l'exercice 4

Commençons par déterminer la matrice de passage P de B à C. Il convient pour cela de décomposer chacun des vecteurs de C dans la base $B ,$ ce qui est <sub>i</sub>mmédiat puisque $_ B$ est la base canonique. En efet, on $\mathbf { a } : \pmb { u } _ { 1 } = \pmb { e } _ { 1 } - \pmb { e } _ { 3 }$ , $u _ { 2 } = e _ { 1 } - e _ { 2 } , u _ { 3 } = e _ { 1 } + e _ { 2 } + e _ { 3 }$ . D 'où 

$$
\mathrm{P} = \left( \begin{array}{c c c} \boldsymbol {u} _ {1} & \boldsymbol {u} _ {2} & \boldsymbol {u} _ {3} \\ 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \boldsymbol {e} _ {3} \end{array} .
$$

Pour déterminer $\mathrm { P } ^ { - 1 }$ , matrice de passage de C à B, il faut décomposer chacun des vecteurs de $_ B$ dans la base $c .$ . Cela nécessite cette fois-ci quelques calculs. On déduit des équations précédentes le système suivant : 

$$
\boldsymbol {e} _ {1} = \frac {1}{3} (\boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}), \quad \boldsymbol {e} _ {2} = \frac {1}{3} (\boldsymbol {u} _ {1} - 2 \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}), \quad \boldsymbol {e} _ {3} = \frac {1}{3} (- 2 \boldsymbol {u} _ {1} + \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}).
$$

D'où 

$$
\mathrm{P} ^ {- 1} = \left( \begin{array}{c c c} e _ {1} & e _ {2} & e _ {3} \\ 1 / 3 & 1 / 3 & - 2 / 3 \\ 1 / 3 & - 2 / 3 & 1 / 3 \\ 1 / 3 & 1 / 3 & 1 / 3 \end{array} \right) \begin{array}{c} u _ {1} \\ u _ {2} \\ u _ {3} \end{array} = \frac {1}{3} \left( \begin{array}{c c c} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right).
$$

La matrice B , matrice associée à f relativement à ${ \mathcal { C } } ,$ , est alors donnée par la relation : $\mathbf { B } = \mathbf { P } ^ { - 1 } \mathbf { A } \mathbf { P }$ , qui fait apparaître un double produit matriciel. On obtient : 

$$
\mathrm{B} = \left( \begin{array}{c c c} a - b & 0 & 0 \\ 0 & a - b & 0 \\ 0 & 0 & a + 2 b \end{array} \right).
$$

Bien sûr, le produit matriciel étant associatif, l'expression de B est indépendante de l'ordre dans lequel on calcule $\mathrm { P } ^ { - 1 } \mathrm { A P }$ . On peut, au choix, soit calculer le produit AP, suivi du produit $\mathrm { P } ^ { - 1 } ( \mathrm { A P } )$ , soit calculer dans un premier temps le produit $\mathrm { P } ^ { - 1 } \mathrm { A }$ , puis le produit $( \mathrm { P } ^ { - 1 } \mathrm { A } ) \mathrm { P }$ 

2 - La matrice B étant diagonale, il vient immédiatement , pour tout $n \in \mathbb { N }$ 

$$
\mathrm{B} ^ {n} = \left( \begin{array}{c c c} (a - b) ^ {n} & 0 & 0 \\ 0 & (a - b) ^ {n} & 0 \\ 0 & 0 & (a + 2 b) ^ {n} \end{array} \right).
$$

3- <sub>Multipliant</sub> <sub>à</sub> <sub>gauche</sub> <sub>par</sub> <sub>P et</sub> <sub>à</sub> <sub>droite</sub> <sub>par</sub> $\mathrm { P } ^ { - 1 }$ dans l'égalité $\mathrm { B } = \mathrm { P } ^ { - 1 } \mathrm { A P }$ , on obtient l 'égalité $\mathrm { \bar { P B P } ^ { - 1 } = ( P P ^ { - 1 } ) A ( P P ^ { - 1 } ) }$ , c 'est-à-dire $\mathbf { \bar { P } B P ^ { - 1 } = A }$ puisque ${ \mathrm { P P } } ^ { - 1 } = { \mathrm { P } } ^ { - 1 } { \mathrm { P } } = { \mathrm { I } }$ Soit n un entier naturel non nul. On a : 

$$
\underbrace {\mathrm{A} \times \ldots \times \mathrm{A}} _ {n \text {fois}} = \underbrace {(\mathrm{PBP} ^ {- 1}) \times \ldots \times (\mathrm{PBP} ^ {- 1})} _ {n \text { fois}} = \mathrm{P} (\underbrace {\mathrm{B} \times \ldots \times \mathrm{B}} _ {n \text { fois}}) \mathrm{P} ^ {- 1},
$$

c 'est-à-dire : $\mathrm { A } ^ { n } = \mathrm { P B } ^ { n } \mathrm { P } ^ { - 1 }$ . Cette égalité est encore vraie pour $n = 0$ puisque $\mathsf { A } ^ { 0 } = \mathrm { I } \mathsf { e t } \mathsf { P B } ^ { 0 } \mathsf { P } ^ { - 1 } = \mathsf { P I } \mathsf { P } ^ { - 1 } = \mathsf { P P } ^ { - 1 } = \mathrm { I }$ . Avant d 'aller plus loin, décomposon<sub>s</sub> $\boldsymbol { \mathrm { B } ^ { n } }$ pour tout $n \in \mathbb { N }$ comme suit : 

$$
\mathrm{B} ^ {n} = (a - b) ^ {n} \mathrm{M} + (a + 2 b) ^ {n} \mathrm{N}
$$

avec M et N les deux matrices suivantes : 

$$
M = \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{array} \right), \quad N = \left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

On en déduit alors : 

$$
\begin{array}{r c l} \mathrm{PB} ^ {n} \mathrm{P} ^ {- 1} & = & \mathrm{P} \Big ((a - b) ^ {n} \mathrm{M} + (a + 2 b) ^ {n} \mathrm{N} \Big) \mathrm{P} ^ {- 1} \\ & = & (a - b) ^ {n} \mathrm{PMP} ^ {- 1} + (a + 2 b) ^ {n} \mathrm{PNP} ^ {- 1}. \end{array}
$$

On vérifie facilement : 

$$
\left( \begin{array}{r r r} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) \left( \begin{array}{r r r} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{array} \right) \left( \begin{array}{r r r} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right) = \left( \begin{array}{r r r} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ - 1 & - 1 & 2 \end{array} \right),
$$

$$
\left( \begin{array}{r r r} 1 & 1 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right) \left( \begin{array}{r r r} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{array} \right) \left( \begin{array}{r r r} 1 & 1 & - 2 \\ 1 & - 2 & 1 \\ 1 & 1 & 1 \end{array} \right) = \left( \begin{array}{r r r} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{array} \right).
$$

On obtient alors, pour tout $n \in \mathbb { N } ,$ , l 'expression de $\mathsf { A } ^ { n }$ demandée : 

$$
A ^ {n} = \frac {(a - b) ^ {n}}{3} \left( \begin{array}{r r r} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ - 1 & - 1 & 2 \end{array} \right) + \frac {(a + 2 b) ^ {n}}{3} \left( \begin{array}{r r r} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{array} \right).
$$

## Solution de l'exercice 5

1 Soient $\alpha , ~ \beta$ deux scalaires et $\mathrm { ~ \bf ~ A ~ } = ~ ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n } , \mathrm { ~ \bf ~ B ~ } = ~ ( b _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ deux matrices d 'ordre n sur OC. On a : $\alpha \mathrm { A } + \beta \mathrm { B } = ( \alpha a _ { i j } + \beta b _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ · L 'application trace est linéaire car 

$$
\operatorname{Tr} (\alpha \mathrm{A} + \beta \mathrm{B}) = \sum_ {i = 1} ^ {n} (\alpha a _ {i i} + \beta b _ {i i}) = \alpha \sum_ {i = 1} ^ {n} a _ {i i} + \beta \sum_ {i = 1} ^ {n} b _ {i i} = \alpha \operatorname{Tr} (\mathrm{A}) + \beta \operatorname{Tr} (\mathrm{B}).
$$

Elle est à valeurs dans OC. C 'est donc une forme linéaire sur $\mathrm { M } _ { n } ( \mathbb { K } )$ 

2 Soit $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ · Cherchons l 'expression de $\mathrm { T r } ( \mathbf { A } ^ { T } \mathbf { A } )$ . On $\mathbf { a } : \mathsf { A } ^ { T } =$ $( a _ { i j } ^ { \prime } ) _ { 1 \leqslant i , j \leqslant n }$ avec $a _ { i j } ^ { \prime } = a _ { j i }$ pour tous $i , j$ appartenant à $\left\{ 1 , \ldots , n \right\}$ . D 'où $\mathrm { A } ^ { T } \mathrm { A } =$ $\big ( c _ { i j } \big ) _ { 1 \leqslant i , j \leqslant n }$ avec 

$$
c _ {i j} = \sum_ {k = 1} ^ {n} a _ {i k} ^ {\prime} a _ {k j} = \sum_ {k = 1} ^ {n} a _ {k i} a _ {k j}
$$

<sub>p</sub>our tous $i , j$ dans $\{ 1 , \ldots , n \}$ . On obtient : 

$$
\mathrm{Tr} (\mathbf {A} ^ {T} \mathbf {A}) = \sum_ {i = 1} ^ {n} c _ {i i} = \sum_ {i = 1} ^ {n} \left[ \sum_ {k = 1} ^ {n} a _ {k i} ^ {2} \right].
$$

Ainsi, $\mathrm { T r } ( \mathrm { A } ^ { T } \mathrm { A } ) = 0$ si et seulement si, $a _ { k i } = 0$ pour tous $k ,$ , i appartenant à $\{ 1 , \ldots , n \}$ , ce qui montre que $\mathrm { { T r } } ( \mathbf { A } ^ { T } \mathbf { A } ) = 0$ si et seulement si, A est nulle 

3 Remarquons que si A appartient à $\mathrm { M } _ { n , p } ( \mathbb { K } )$ et si B appartient à $\mathrm { M } _ { p , n } ( \mathbb { K } )$ <sub>alors</sub> les deux produits matriciels AB et BA sont bien définis et on a $\mathrm { A B ~ \in ~ }$ $\mathbb { M } _ { n } ( \mathbb { K } )$ et $\mathrm { B A } \in \mathrm { M } _ { p } ( \mathbb { K } )$ avec 

$$
\mathrm{AB} = \left(\sum_ {k = 1} ^ {p} a _ {i k} b _ {k j}\right) _ {1 \leqslant i, j \leqslant n} \text {et} \mathrm{BA} = \left(\sum_ {k = 1} ^ {n} b _ {i k} a _ {k j}\right) _ {1 \leqslant i, j \leqslant p}.
$$

On vérifie que l 'on a : 

$$
\operatorname{Tr} (\mathrm{AB}) = \sum_ {i = 1} ^ {n} \left[ \sum_ {k = 1} ^ {p} a _ {i k} b _ {k i} \right] = \sum_ {k = 1} ^ {p} \left[ \sum_ {i = 1} ^ {n} b _ {k i} a _ {i k} \right] = \sum_ {i = 1} ^ {p} \left[ \sum_ {k = 1} ^ {n} b _ {i k} a _ {k i} \right]
$$

on ${ \mathbf { a } } ,$ dans un premier temps, permuté les deux sommes, puis remplacé en même temps i par k et k par i (ce que l 'on a le droit de faire puisque les indices <sub>sont</sub> <sub>muets</sub>) <sub>.</sub> <sub>On</sub> <sub>reconnaît</sub> <sub>dans</sub> <sub>le</sub> <sub>terme</sub> <sub>de</sub> <sub>droite</sub> <sub>l 'expression</sub> <sub>de</sub> $\mathrm { { T r } ( B A ) }$ . On a ainsi vérifié que Tr(AB) et $\mathrm { { T r } ( B A ) }$ étaient égaux. 

- <sub>Les</sub> <sub>matrices</sub> A <sub>et</sub> B <sub>de</sub> $\mathrm { M } _ { n } ( \mathbb { K } )$ étant semblables , il existe $ { \mathrm { P } } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ telle que $\mathrm { B } = \mathrm { P } ^ { - 1 } \mathrm { A P }$ . <sub>D 'après</sub> <sub>la</sub> <sub>question</sub> <sub>pré</sub>è<sub>édente,</sub> $\mathrm { T r } \big ( \big ( \mathrm { P } ^ { - 1 } \mathrm { A } \big ) \mathrm { P } \big ) = \mathrm { T r } \big ( \mathrm { P } \big ( \mathrm { P } ^ { - 1 } \mathrm { A } \big ) \big )$ On en déduit : 

$$
\operatorname{Tr} (\mathrm{B}) = \operatorname{Tr} \left(\mathrm{P} ^ {- 1} \mathrm{AP}\right) = \operatorname{Tr} \left(\mathrm{PP} ^ {- 1} \mathrm{A}\right) = \operatorname{Tr} \left(\mathrm{I} _ {n} \mathrm{A}\right) = \operatorname{Tr} (\mathrm{A}).
$$

5 L<sub>a</sub> <sub>réponse</sub> <sub>est</sub> <sub>non</sub> <sub>car</sub> $\mathbf { A \times B \times C } = { \left( \begin{array} { l l } { 1 } & { 0 } \\ { 0 } & { 0 } \end{array} \right) }$ et $\mathbf { B } \times \mathbf { A } \times \mathbf { C } = { \left( \begin{array} { l l } { 0 } & { 0 } \\ { 0 } & { 0 } \end{array} \right) }$ 

<sub>6</sub> - <sub>Bien</sub> <sub>que</sub> <sub>l 'on</sub> <sub>ait</sub> $\mathrm { { T r } ( A ) = \mathrm { { T r } ( B ) } }$ , on ne peut pas en déduire que A et B sont semblables. L 'égalité des traces est une condition nécessaire (pour que deux <sub>matrices</sub> <sub>soient</sub> <sub>semblables</sub>) <sub>mais</sub> <sub>non</sub> <sub>sufisante.</sub> <sub>En</sub> <sub>revanche,</sub> <sub>rappelons</sub> <sub>que</sub> <sub>si</sub> A et B sont semblables alors $\mathrm { r g } ( \mathrm { A } ) = \mathrm { r g } ( \mathrm { B } )$ (puisqu 'elles sont associées à la <sub>même</sub> <sub>application</sub> <sub>linéaire</sub>) <sub>.</sub> <sub>Procédons</sub> <sub>par</sub> <sub>contraposition.</sub> <sub>On</sub> <sub>a</sub> <sub>:</sub> $\arg ( \mathbf { A } ) = 1 \neq$ $\mathrm { r g } ( \mathrm { B } ) = 3$ <sub>.</sub> On peut alors en déduire que A et B ne sont pas semblables . 

## <sub>Solution</sub> <sub>de</sub> <sub>l'exercice</sub> 6

1- <sub>Commençons</sub> <sub>par</sub> <sub>vérifier</sub> <sub>que</sub> $f$ est une application de $\mathbb { R } _ { 3 } [ X ]$ dans lui-même. L'image d'un polynôme P deP $\mathbb { R } _ { 3 } [ X ]$ par $f$ est le reste de la division euclidienne de par $X ^ { 2 } - 1$ . C 'est donc un polynôme de degré strictement inférieur auc degré de $X ^ { 2 } - 1$ . Ainsi , $f ( P ) \in \mathbb { R } _ { 1 } [ X ] . \mathrm { O r } , \mathbb { R } _ { 1 } [ \bar { X } ] \subset \mathbb { R } _ { 3 } [ X ]$ . On a donc, a fortiori, $f ( P ) \in \mathbb { R } _ { 3 } [ X ]$ . Vérifions maintenant la propriété de linéarité de $f .$ Soient $P _ { 1 }$ et $P _ { 2 }$ deux polynômes de $\mathbb { R } _ { 3 } [ X ]$ 

$$
\exists ! \left(Q _ {1}, R _ {1}\right) \in \mathbb {R} [ X ] \times \mathbb {R} [ X ] \quad P _ {1} = Q _ {1} (X ^ {2} - 1) + R _ {1} \quad \text { et } \quad \deg (R _ {1}) <   2,
$$

$$
\exists ! (Q _ {2}, R _ {2}) \in \mathbb {R} [ X ] \times \mathbb {R} [ X ] \quad P _ {2} = Q _ {2} (X ^ {2} - 1) + R _ {2} \quad \text { et } \quad \deg (R _ {2}) <   2.
$$

Ainsi , pour tout $\alpha \in \mathbb { R }$ et pour tout $\beta \in \mathbb { R }$ ， 

$$
\alpha P _ {1} + \beta P _ {2} = (\alpha Q _ {1} + \beta Q _ {2}) (X ^ {2} - 1) + \alpha R _ {1} + \beta R _ {2}
$$

et on vérifie : 

$$
\begin{array}{r c l} \deg (\alpha R _ {1} + \beta R _ {2}) & \leqslant & \max \bigl \{\deg (\alpha R _ {1}), \deg (\beta R _ {2}) \bigr \} \\ & \leqslant & \max \bigl \{\deg (R _ {1}), \deg (R _ {2}) \bigr \} <   2. \end{array}
$$

O n a donc $f ( \alpha P _ { 1 } + \beta P _ { 2 } ) = \alpha R _ { 1 } + \beta R _ { 2 } . \mathrm { O r } , \ R _ { 1 } = f ( P _ { 1 } )$ et $R _ { 2 } = f ( P _ { 2 } )$ . P<sub>ar</sub> conséquent, $f ( \alpha P _ { 1 } + \beta P _ { 2 } ) = \alpha f ( P _ { 1 } ) + \beta f ( P _ { 2 } ) ,$ 

2 - Rappelons que= $\dim _ { \mathbb { R } } ( \mathbb { R } _ { 3 } [ X ] ) = 4 .$ . Il est donc sufisant de vérifier que l<sub>a</sub> famille $\mathcal { C } ~ = ~ \bigl ( 1 , X - 1 , X ^ { 2 } - 1 , ( X ^ { 2 } - 1 ) ( X + 1 ) \bigr )$ est libre dans $\mathbb { R } _ { 3 } [ X ]$ . S<sub>oit</sub> $( \alpha , \beta , \gamma , \delta ) \in \mathbb { R } ^ { 4 }$ . De la relation de liaison 

$$
\alpha + \beta (X - 1) + \gamma (X ^ {2} - 1) + \delta (X ^ {2} - 1) (X + 1) = 0 _ {\mathbb {R} [ X ]}
$$

qui se réécrit : 

$$
(\alpha - \beta - \gamma - \delta) + (\beta - \delta) X + (\gamma + \delta) X ^ {2} + \delta X ^ {3} = 0 _ {\mathbb {R} [ X ]},
$$

on déduit, par identification, que= $\alpha - \beta - \gamma - \delta = 0 , \beta - \delta = 0 , \gamma + \delta = 0 , \delta = 0 .$ D 'où $\alpha = \beta = \gamma = \delta = 0 .$ . Explicitons les deux matrices $\operatorname { M a t } _ { B } ( f )$ et $\operatorname { M a t } _ { C } ( f )$ Commençons par $\operatorname { M a t } _ { C } ( f )$ . Les deux polynômes 1 et $X - 1$ ont des degrés inférieurs strictement à celui de $X ^ { 2 } - 1$ . Le reste dans la division euclidienne de 1 (respectivement= $X - 1 )$ par $X ^ { 2 } - 1$ est donc égal à 1 (resp . $X - 1 )$ . On a donc :+ $f ( 1 ) = 1 \mathrm { e t } f ( X - 1 ) = X - 1$ . Les deux polynômes $X ^ { 2 } - 1$ et $( X ^ { 2 } - 1 ) ( X + 1 )$ sont divisibles par $X ^ { 2 } - 1$ . Leur reste dans la division euclidienne par $X ^ { 2 } - 1$ est donc le polynôme nul. On a donc : $f ( X ^ { 2 } - 1 ) = 0 \operatorname { e t } f ( ( X ^ { 2 } - 1 ) ( X + 1 ) ) = 0 .$ On en déduit : 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) = \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array} \right).
$$

Explicitons à présent la matrice $\operatorname { M a t } _ { B } ( f )$ . Suivant u n raisonnement analogue $X - 1$ , on obtient := $f ( X ) = X$ . On $\mathrm { ~ a ~ } \colon X ^ { 2 } = ( X ^ { 2 } - 1 ) + 1$ . Donc, $f ( X ^ { 2 } ) = 1$ De même, $X ^ { 3 } = ( X ^ { 2 } - \overset { \cdot } { 1 } ) X + X$ . Donc, $f ( X ^ { 3 } ) = X$ . On en déduit : 

$$
\operatorname{Mat} _ {\mathcal {B}} (f) = \left( \begin{array}{c c c c} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array} \right).
$$

3 - Le rang de f est égal au rang de n'importe quelle matrice qui lui est associée. A l'évidence, $\mathbf { r g } \big ( \mathrm { M } c ( f ) \big ) = 2$ . On a donc $\mathbf { r } \mathbf { g } f = 2$ . Ainsi , lm $f$ est un sous-espace de $\mathbb { R } _ { 3 } [ X ]$ de dimension 2. On a : 

$$
\begin{array}{r c l} \operatorname{Im} f & = & \operatorname{Vect} (f (1), f (X - 1), f (X ^ {2} - 1), f ((X ^ {2} - 1) (X + 1))) \\ & = & \operatorname{Vect} (1, X - 1, 0, 0) = \operatorname{Vect} (1, X - 1). \end{array}
$$

Une base de lm f est donc $\mathcal { B } _ { \mathrm { I m } f } = \left( 1 , X - 1 \right)$ . D'après le théorème du rang, 

$$
\dim_ {\mathbb {R}} \left(\operatorname{Ker} f\right) = \underbrace {\dim_ {\mathbb {R}} \left(\mathbb {R} _ {3} [ X ]\right)} _ {= 4} - \underbrace {\dim_ {\mathbb {R}} \left(\operatorname{Im} f\right)} _ {= 2} = 2.
$$

<sub>P</sub>our déterminer une base de Ker $f ,$ , il sufit de trouver deux polynômes de Ker $f$ linéairement indépendants. Les polynômes $X ^ { 2 } - 1$ et $( X ^ { 2 } - 1 ) ( X + 1 )$ <sub>a</sub>ppartiennent à Ker $f$ car $f ( X ^ { 2 } - 1 ) = f ( ( X ^ { 2 } - 1 ) ( X + 1 ) ) = 0$ et ils forment <sub>u</sub>ne famille libre (c'est immédiat) . Ainsi , 

$$
\operatorname{Ker} f = \operatorname{Vect} (X ^ {2} - 1, (X ^ {2} - 1) (X + 1))
$$

<sub>et</sub> <sub>une</sub> base de Ker f est $\mathcal { B } _ { \mathrm { K e r f } } = \big ( X ^ { 2 } - 1 , ( X ^ { 2 } - 1 ) ( X + 1 ) \big )$ . Nous avons montré que la famille $\mathcal { C } = \big ( 1 , X - 1 , X ^ { 2 } - 1 , ( X ^ { 2 } - 1 ) ( X + 1 ) \big )$ constituait une base de $\mathbb { R } _ { 3 } [ X ]$ . Les deux premiers polynômes, 1 et $X - 1$ , forment une base de Ker $f .$ Les deux derniers , $X ^ { 2 } - 1 \operatorname { e t } \left( X ^ { 2 } - 1 \right) ( X + 1 )$ , forment une base de lm $f .$ . Ainsi , tout polynôme de $\mathbb { R } _ { 3 } [ X ]$ se décompose de manière unique comme la somme d'un polynôme appartenant à Ker $f$ et d'un polynôme appartenant à lm $f .$ . Les deux espaces KerEB $f$ et lm $f$ sont donc supplémentaires dans $\mathbb { R } _ { 3 } [ X ]$ , ce que l 'on note : Ker f lm $\boldsymbol { f } = \mathbb { R } _ { 3 } [ X ]$ 

Il sufit de vérifier que Ma $\mathrm { t } _ { \mathcal { C } } ( f ) \times \mathrm { M a t } _ { \mathcal { C } } ( f ) = \mathrm { M a t } _ { \mathcal { C } } ( f )$ . C'est immédiat 

## Solution de l'exercice $\mathbf { 7 }$

En préambule, remarquons que $f ( e _ { 1 } ) = 2 e _ { 1 } - 3 e _ { 2 } + e _ { 3 } , f ( e _ { 2 } ) = e _ { 1 } - e _ { 2 } ,$ $f ( e _ { 3 } ) = e _ { 2 } - e _ { 3 }$ puisque $\mathbf { M } = \mathbf { M } \mathbf { a } \mathbf { t } _ { B } ( f )$ 

1 Notons= $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 }$ et $\mathrm { C } _ { 3 }$ les trois colonnes de la matrice M. On remarque que $\mathrm { C } _ { 3 } = - \mathrm { C } _ { 1 } + 2 \mathrm { C } _ { 2 }$ . Les trois colonnes sont liées . En revanche, $\mathrm { C } _ { 2 }$ et $\mathrm { C } _ { 3 }$ sont libres , d'où rg M = 2 (la matrice M est singulière) . On en déduit $\operatorname { r g } f = 2 ,$ f n'est donc pas bijective, et , grâce au théorème du rang appliqué à $f _ { i }$ , 

$$
\underbrace {\dim_ {\mathbb {R}} (E)} _ {= 3} = \underbrace {\operatorname{rg} f} _ {= 2} + \dim_ {\mathbb {R}} (\operatorname{Ker} f), \quad \text {d'où:} \quad \dim_ {\mathbb {R}} (\operatorname{Ker} f) = 1.
$$

2 <sub>Puisque</sub> $\mathbf { M } = \mathbf { M } \mathbf { a } \mathbf { t } _ { B } ( f )$ , on a $\mathrm { M } ^ { k } = \mathrm { M a t } _ { \mathcal { B } } \left( f ^ { k } \right)$ pour tout $k \in \mathbb { N }$ . On obtient : 

$$
M ^ {2} = \left( \begin{array}{r r r} 1 & 1 & 1 \\ - 2 & - 2 & - 2 \\ 1 & 1 & 1 \end{array} \right) \quad \text {et} \quad M ^ {3} = \left( \begin{array}{r r r} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right),
$$

d'où ${ \mathrm { M } } ^ { k } = 0$ pour tout $k \geqslant 3 ,$ , ce qui signifie que $\mathrm { M } ,$ et donc aussi l'application associée $f ,$ est nilpotente d'indice 3. De l'expression de $\mathrm { M } ^ { 2 }$ , il vient $\mathrm { r g } ( \mathrm { M } ^ { 2 } ) = 1$ et donc $\operatorname { r g } ( f ^ { 2 } ) = 1$ . Appliquant alors le théorème du rang à $f ^ { 2 }$ , 

$$
\underbrace {\dim_ {\mathbb {R}} (E)} _ {= 3} = \underbrace {\operatorname{rg} f ^ {2}} _ {= 1} + \dim_ {\mathbb {R}} (\operatorname{Ker} f ^ {2}), \quad \text {d'où:} \quad \dim_ {\mathbb {R}} (\operatorname{Ker} f ^ {2}) = 2.
$$

Pour tout $k \geqslant 3$ , rg $f ^ { k } = 0$ et donc, grâce au théorème du rang appliqué à $f ^ { k }$ 

$$
\underbrace {\dim_ {\mathbb {R}} (E)} _ {= 3} = \underbrace {\operatorname{rg} f ^ {k}} _ {= 0} + \dim_ {\mathbb {R}} (\operatorname{Ker} f ^ {k}), \quad \text {d'où:} \quad \dim_ {\mathbb {R}} (\operatorname{Ker} f ^ {k}) = 3.
$$

3 - Soit v <sub>(j.</sub> Ker $f ^ { 2 }$ . Puisque l'espace E est de dimension 3, les trois vecte<sub>urs</sub> $f ^ { 2 } ( v ) , - f ( v )$ et v forment une base s'ils constituent une famille libre. Re<sub>mar-</sub> quons que l'hypothèse v $\not \in \mathrm { K e r } f ^ { 2 }$ nous assure que le vecteurOE = $f ^ { 2 } ( v )$ est non nul. De plus , puisque l 'on a l 'implication $f ( v ) = 0 _ { E } \Longrightarrow f ^ { 2 } ( v ) = 0 _ { E }$ on en déduit par contraposition, que le vecteur $f ( v )$ est non nul. Suivant un raisonnemen� analogue, on vérifie que le vecteur v est aussi non nul. Écrivons la relation <sub>de</sub> liaison : 

$$
\alpha f ^ {2} (\pmb {v}) - \beta f (\pmb {v}) + \gamma \pmb {v} = \mathbf {0} _ {E}\tag{29}
$$

où $\alpha , \beta$ et $\gamma$ désignent trois réels quelconques . En appliquant $f ^ { 2 }$ à l ' égalité ( 29) , o n obtient : 

$$
\alpha f ^ {4} (\pmb {v}) - \beta f ^ {3} (\pmb {v}) + \gamma f ^ {2} (\pmb {v}) = \mathbf {0} _ {E}.
$$

Or, pour toutE. $k \geqslant 3 , f ^ { k } = 0$ . Ainsi $f ^ { 4 } ( v ) = f ^ { 3 } ( v ) = 0 _ { E }$ Puisque v <sub>(j.</sub> Ker $f ^ { 2 } ,$ $f ^ { 2 } ( \pmb { v } ) \neq \mathbf { 0 } _ { E }$ On en déduit alors que $\gamma = 0$ et la relation de liaison ( 29) s'écrit : 

$$
\alpha f ^ {2} (\pmb {v}) - \beta f (\pmb {v}) = \mathbf {0} _ {E}.
$$

En appliquant cette fois-ci f à cette égalité, on obtient : 

$$
\alpha f ^ {3} (\pmb {v}) - \beta f ^ {2} (\pmb {v}) = \mathbf {0} _ {E}.
$$

Puisque $f ^ { 3 } ( { \pmb v } ) = { \pmb 0 } _ { E }$ et, $f ^ { 2 } ( v ) \neq \mathbf { 0 } _ { E }$ il vient $\beta = 0$ et la relation de liaiso devientE. $\alpha f ^ { 2 } ( \pmb { v } ) = \mathbf { 0 } _ { E }$ dont on déduit $\alpha = 0$ puisque, encore une fois, $f ^ { 2 } ( v ) \neq$ $\mathbf { 0 } _ { E }$ On a ainsi vérifié que la famille ${ \mathcal C } = ( f ^ { 2 } ( v ) , - f ( v ) , v )$ était libre. Calculons les images par $f$ des vecteurs de $\mathcal { C }$ et décomposons ces images dans C. On a : 

$$
\left\{ \begin{array}{l l} f (f ^ {2} (\boldsymbol {v})) = f ^ {3} (\boldsymbol {v}) = \mathbf {0} _ {E} = 0 f ^ {2} (\boldsymbol {v}) + 0 (- f (\boldsymbol {v})) + 0 \boldsymbol {v}, \\ f (- f (\boldsymbol {v})) = - f ^ {2} (\boldsymbol {v}) = (- 1) f ^ {2} (\boldsymbol {v}) + 0 (- f (\boldsymbol {v})) + 0 \boldsymbol {v}, \\ f (\boldsymbol {v}) = 0 f ^ {2} (\boldsymbol {v}) + (- 1) (- f (\boldsymbol {v})) + 0 \boldsymbol {v}. \end{array} \right.
$$

L a matrice M' associée à f relativement à cette nouvelle base C s 'écrit alors : 

$$
\mathrm{M} ^ {\prime} = \begin{array}{c c c} f ^ {3} (\boldsymbol {v}) & - f ^ {2} (\boldsymbol {v}) & f (\boldsymbol {v}) \\ \left( \begin{array}{c c c} 0 & - 1 & 0 \\ 0 & 0 & - 1 \\ 0 & 0 & 0 \end{array} \right) & f ^ {2} (\boldsymbol {v}) \\ & - f (\boldsymbol {v}) \\ & \boldsymbol {v} \end{array} .
$$

4 - Soit P la matrice de passage de B à ${ \mathcal { C } } ~ = ~ ( f ^ { 2 } ( e _ { 3 } ) , - f ( e _ { 3 } ) , e _ { 3 } )$ . Notons ${ \pmb u } _ { 1 } = f ^ { 2 } ( e _ { 3 } ) , { \pmb u } _ { 2 } = - f ( e _ { 3 } )$ et ${ \pmb u } _ { 3 } = { \pmb e } _ { 3 }$ . Exprimons les trois vecteurs ${ \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 } ,$ U3 dans la base B. Pour u3, c'est immédiat ! Les coordonnées de $f ^ { 2 } ( e _ { 3 } )$ dans $\boldsymbol { B }$ sont rangées dans la troisième colonne de $\mathrm { M } ^ { 2 }$ . On a donc : 

$$
f ^ {2} (e _ {3}) = e _ {1} - 2 e _ {2} + e _ {3}, \quad \mathrm{d} ^ {\prime} \text {où:} \quad u _ {1} = e _ {1} - 2 e _ {2} + e _ {3}.
$$

es coordonnées de $f ( e _ { 3 } )$ dans $_ B$ sont rangées dans la troisième colonne de M . On a donc : 

$$
f (e _ {3}) = e _ {2} - e _ {3}, \quad \mathrm{d} ^ {\prime} \text { o   u }: \quad u _ {2} = - e _ {2} + e _ {3}.
$$

$\mathrm { L a }$ matrice P sécrit alors : 

$$
P = \left( \begin{array}{r r r} 1 & 0 & 0 \\ - 2 & - 1 & 0 \\ 1 & 1 & 1 \end{array} \right).
$$

De $u _ { 1 } = e _ { 1 } - 2 e _ { 2 } + e _ { 3 } , u _ { 2 } = - e _ { 2 } + e _ { 3 } , u _ { 3 } = e _ { 3 }$ , il vient facilement: 

$$
e _ {1} = u _ {1} - 2 u _ {2} + u _ {3}, \quad e _ {2} = - u _ {2} + u _ {3}, \quad e _ {3} = u _ {3}.
$$

On en déduit : 

$$
P ^ {- 1} = \left( \begin{array}{r r r} 1 & 0 & 0 \\ - 2 & - 1 & 0 \\ 1 & 1 & 1 \end{array} \right)
$$

et on remarque que= ${ \mathrm { P } } ^ { - 1 } = { \mathrm { P } }$ (on vérifie en efet que $\mathrm { P } ^ { 2 } = \mathrm { I } )$ . Pour vérifier que $\begin{array} { r } { \mathrm { { M } } ^ { \prime } = \mathrm { { P } } ^ { - 1 } \mathrm { { M P } } . } \end{array}$ , on peut , au choix, soit efectuer le produit matriciel MP (respectivement ${ \mathrm { P } } ^ { - 1 } { \mathrm { M } } )$ , suivi du produit matriciel $\mathrm { P } ^ { - 1 } ( \mathrm { M P } )$ (resp . $\big ( \mathrm { P } ^ { - 1 } \mathrm { M } \big ) \mathrm { P } \big )$ et remarquer que l 'on obtient bien la matrice $\mathrm { { \mathbf { M } } ^ { \prime } }$ , soit remarquer que M et M représentent le même endomorphismeM $f$ mais dans des bases diférentes, B pour et $\mathcal { C }$ pour $\mathbf { M } ^ { \prime } ,$ , et que $\mathrm { P }$ est précisément la matrice de passage de la base B à la= base ${ \mathcal { C } } ,$ ce qui est sufisant pour conclure que $\mathrm { M } ^ { \prime } = \mathrm { P } ^ { - 1 } \mathrm { M P }$ (c <sub>corollaire</sub> 10. 1 ). 

5 <sub>Soit</sub> $n \in \mathbb { N } .$ La matrice unité, ${ \mathrm { I } } ,$ commute avec toutes les matrices. On peut alors utiliser la formule du binôme de Newton pour calculerMk = $\mathrm { N } ^ { n }$ . Puisque $\mathrm { M } ^ { k } = 0$ pour tout entier $k \geqslant 3$ , on obtient : 

$$
\mathrm{N} ^ {n} = \mathrm{I} + n \mathrm{M} + \frac {n (n - 1)}{2} \mathrm{M} ^ {2}.
$$

Des expressions de I, M et $\mathrm { M } ^ { 2 }$ , on déduit celle de $\mathrm { N } ^ { n }$ : 

$$
\mathrm{N} ^ {n} = \left( \begin{array}{c c c} 1 + 2 n + \frac {n (n - 1)}{2} & n + \frac {n (n - 1)}{2} & \frac {n (n - 1)}{2} \\ - 3 n - n (n - 1) & 1 - n - n (n - 1) & n - n (n - 1) \\ n + \frac {n (n - 1)}{2} & \frac {n (n - 1)}{2} & 1 - n + \frac {n (n - 1)}{2} \end{array} \right).\tag{30}
$$

6 Pour tout $n \in \mathbb { N } ^ { * }$ , on a : 

$$
\left( \begin{array}{c} p _ {n} \\ q _ {n} \\ r _ {n} \end{array} \right) = \left( \begin{array}{c c c} 3 & 1 & 0 \\ - 3 & 0 & 1 \\ 1 & 0 & 0 \end{array} \right) \left( \begin{array}{c} p _ {n - 1} \\ q _ {n - 1} \\ r _ {n - 1} \end{array} \right),
$$

qui s'écrit sous la forme suivante : $\mathrm { X } _ { n } = \mathrm { N } \mathrm { X } _ { n - 1 }$ avec, pour tout $n \in \mathbb N ,$ , la matrice-colonne $\mathrm { X } _ { n }$ définie comme suit : 

$$
\mathrm{X} _ {n} \stackrel {{d e f.}} {{=}} \left( \begin{array}{c} p _ {n} \\ q _ {n} \\ r _ {n} \end{array} \right).
$$

On établit alors , par récurrence sur l'entier n, que $\mathrm { X } _ { n } = \mathrm { N } ^ { n } \mathrm { X } _ { 0 }$ pour tout $n \in \mathbb { N }$ Ainsi, en tenant compte de (30), on obtient, pour tout $n \in \mathbb { N }$ 

$$
p _ {n} = \frac {n (n + 1)}{2}, \quad q _ {n} = 1 - n ^ {2}, \quad r _ {n} = \frac {n (n - 1)}{2}.
$$

## Systèmes d'équations linéaires

## 11.1 Un outil pratique : le déterminant

## 11.1.1 Tel Monsieur Jourdain

En introduction à la théorie des déterminants, nous commençons par quelques rappels et commentaires sur les systèmes linéaires réels $2 \times 2 ,$ puis sur les systèmes linéaires réels $3 \times 3$ . Dans les deux cas, la notion de déterminant associé à un système linéaire y apparaît de manière naturelle. Ainsi, tel Mon-ciJ sieur Jourdain faisant de la prose sans le savoir, vous manipulez la notion de déterminant depuis plusieurs années sans même le savoir. 

## Le déterminant d'un système $2 \times 2$

On considère dans IR le système linéaire de deux équations à deux inconnues $( x _ { 1 } \cot x _ { 2 } )$ suivant : 

$$
\left(\mathrm{S} _ {2 \times 2}\right) \quad \left\{ \begin{array}{l c l c l} a _ {1 1} x _ {1} & + & a _ {1 2} x _ {2} & = & b _ {1} \\ a _ {2 1} x _ {1} & + & a _ {2 2} x _ {2} & = & b _ {2} \end{array} \right.
$$

où $a _ { 1 1 } , a _ { 1 2 } , b _ { 1 } , a _ { 2 1 } , a _ { 2 2 }$ et $b _ { 2 }$ désignent des réels donnés. Soit $s$ l'ensemble des solutions du système linéaire $\left( \mathbf { S } _ { 2 \times 2 } \right)$ . Il vérifie : 

$$
\mathcal {S} = \mathcal {D} _ {1} \cap \mathcal {D} _ {2}
$$

où $\mathcal { D } _ { 1 }$ et $\mathcal { D } _ { 2 }$ sont les deux sous-ensembles de $\mathbb { R } ^ { 2 }$ définis par (2) 

$$
\begin{array}{r l} & {\mathcal {D} _ {1} \stackrel {d e f.} {=} \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mid a _ {1 1} x _ {1} + a _ {1 2} x _ {2} = b _ {1} \right\},} \\ & {\mathcal {D} _ {2} \stackrel {d e f.} {=} \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mid a _ {2 1} x _ {1} + a _ {2 2} x _ {2} = b _ {2} \right\}.} \end{array}
$$

Nous donnons une interprétation graphique au système linéaire $\left( \mathbf { S } _ { 2 \times 2 } \right)$ sur la figure 1 où les deux sous-ensembles $\mathcal { D } _ { 1 }$ et $\mathcal { D } _ { 2 }$ sont représentés par des droites . Pour obtenir une équation ne portant que sur l'inconnue $x _ { 1 }$ , on peut multiplier la première équation par $a _ { 2 2 }$ , la seconde par $- a _ { 1 2 }$ et on additionne le tout. De même, pour obtenir une équation ne portant que sur l'inconnue $x _ { 2 }$ , on peut multiplier la première équation par $- a _ { 2 1 }$ , la seconde par $a _ { 1 1 }$ et on additionne le tout. On obtient alors le système suivant : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/c46d78e3d8f69d885b36f9897cccfc0aa708e3a39b838848c1e181c7c8f102f0.jpg)



Interprétation géométrique d'un système linéaire réel2 2. $2 \times 2 .$ Les représentations graphiques des deux équations corres-à pondent des droites. Trois cas sont possibles : il n'y a pas de solution (les droites sont strictement parallèles, dessin de gauche) , il y a une unique solution (les droites se coupent, dessin cen tral) , il y a une infinité de solutions (les droites sont confondues, dessin de droite) .


$$
\left(\mathrm{S} _ {2 \times 2} ^ {\prime}\right) \quad \left\{ \begin{array}{l c l} \left(a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}\right) x _ {1} & = & b _ {1} a _ {2 2} - a _ {1 2} b _ {2} \\ \left(a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}\right) x _ {2} & = & a _ {1 1} b _ {2} - b _ {1} a _ {2 1} \end{array} \right.
$$

La quantité réelle $a _ { 1 1 } a _ { 2 2 } - a _ { 1 2 } a _ { 2 1 }$ est présente en facteur dans les deux équations. On l'appelle le déterminant du système $2 \times 2$ . Cette quantité joue un rôle capital. Discutons de sa valeur. 

- Supposons $a _ { 1 1 } a _ { 2 2 } - a _ { 1 2 } a _ { 2 1 } \neq 0$ . Le système linéaire $\left( \mathsf { S } _ { 2 \times 2 } \right)$ possède alors une unique solution (on dit qu'il est déterminé) . Notons-la $( \widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } )$ où 

$$
\widetilde {x} _ {1} = \frac {b _ {1} a _ {2 2} - a _ {1 2} b _ {2}}{a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}} \quad \text {et} \quad \widetilde {x} _ {2} = \frac {a _ {1 1} b _ {2} - b _ {1} a _ {2 1}}{a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}}.
$$

<sub>On</sub> <sub>a</sub> <sub>donc</sub> : $\boldsymbol { \mathcal { S } } = \{ ( \widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } ) \}$ . D 'un point de vue géométrique, cela signifie que les droites associées aux deux équations se coupent . 

- Supposons maintenant $a _ { 1 1 } a _ { 2 2 } - a _ { 1 2 } a _ { 2 1 } = 0$ . Alors le système $( \mathsf { S } _ { 2 \times 2 } ^ { \prime } )$ s'écrit 

$$
\left\{ \begin{array}{r c l} 0 & = & b _ {1} a _ {2 2} - a _ {1 2} b _ {2} \\ 0 & = & a _ {1 1} b _ {2} - b _ {1} a _ {2 1} \end{array} \right.
$$

Il est clair que si l 'un (ou les deux à la fois) des deux scalaires $b _ { 1 } a _ { 2 2 } - a _ { 1 2 } b _ { 2 }$ et $a _ { 1 1 } b _ { 2 } - b _ { 1 } a _ { 2 1 }$ est non nul alors ce système est absurde $\mathbf { e t , \Omega }$ dans ce cas, <sup>i</sup>l $\mathbf { n } ^ { \prime } \mathbf { y }$ a pas de solution $( S = \varnothing ) . \mathrm { D } ^ { \prime } \mathrm { u n }$ point de vue géométrique, les droite= sont parallèles. En revanche, si l'on a simultanément= $b _ { 1 } a _ { 2 2 } - a _ { 1 2 } b _ { 2 } = 0$ et $a _ { 1 1 } b _ { 2 } - b _ { 1 } a _ { 2 1 } = 0$ alors ce système est trivial puisque les deux équation= sont de la forme $0 = 0$ . D 'un point de vue géométrique, cela signifie que le droites sont confondues. Il y a donc cette fois-ci une infinité de solutions. Pour les obtenir, on supprime une des deux équations du système linéaire initial $\left( \mathsf { S } _ { 2 \times 2 } \right)$ , disons la deuxième, et on résout par rapport à l'une des deux inconnues. On obtient, par exemple, si $a _ { 1 1 } \neq 0$ 

$$
x _ {1} = \frac {1}{a _ {1 1}} \big (b _ {1} - a _ {1 2} x _ {2} \big).
$$

Les deux inconnues $x _ { 1 }$ et $x _ { 2 }$ sont dépendantes l'une de l'autre. Les solution sont tous les couples $\left( ( b _ { 1 } - a _ { 1 2 } x _ { 2 } ) / a _ { 1 1 } , x _ { 2 } \right)$ où $x _ { 2 }$ parcourt IR. On a donc : 

$$
\mathcal {S} = \left\{\left(\frac {b _ {1}}{a _ {1 1}} - \frac {a _ {1 2}}{a _ {1 1}} x _ {2}, x _ {2}\right) \mid x _ {2} \in \mathbb {R} \right\}
$$

et on dit que le système linéaire $\left( \mathbf { S } _ { 2 \times 2 } \right)$ est indéterminé. 

Pour être cohérent avec les notations que nous allons utiliser par la suite, nous introduisons dès à présent les trois matrices-colonne $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 }$ et B définies comme suit : 

$$
\mathrm{C} _ {1} = \binom{a _ {1 1}}{a _ {2 1}}, \quad \mathrm{C} _ {2} = \binom{a _ {1 2}}{a _ {2 2}}, \quad \mathrm{B} = \binom{b _ {1}}{b _ {2}},
$$

ce qui nous permet de noter sous la forme plus concise <let $\left( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } \right)$ le déterminant du système linéaire $( \mathsf { S } _ { 2 \times 2 } )$ 

$$
\det \left(\mathrm{C} _ {1}, \mathrm{C} _ {2}\right) = a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}.
$$

On remarque alors que l'on a : 

$$
\det \left(\mathrm{B}, \mathrm{C} _ {2}\right) = b _ {1} a _ {2 2} - a _ {1 2} b _ {2} \quad \text { et } \quad \det \left(\mathrm{C} _ {1}, \mathrm{B}\right) = a _ {1 1} b _ {2} - b _ {1} a _ {2 1}.
$$

Ainsi, lorsque <let $\left( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } \right)$ est non nul, les coordonnées $\widetilde { x } _ { 1 }$ et $\widetilde { x } _ { 2 }$ de l'unique solution du système linéaire $\left( \mathbf { S } _ { 2 \times 2 } \right)$ s'écrivent : 

$$
\widetilde {x} _ {1} = \frac {\det (\mathrm{B} , \mathrm{C} _ {2})}{\det (\mathrm{C} _ {1} , \mathrm{C} _ {2})} \quad \text { et } \quad \widetilde {x} _ {2} = \frac {\det (\mathrm{C} _ {1} , \mathrm{B})}{\det (\mathrm{C} _ {1} , \mathrm{C} _ {2})}.
$$

Nous remarquons, non sans intérêt, que le déterminant d'un système linéairex $2 \times 2$ vérifie les propriétés suivantes : pour toutes matrices-colonnes 

$$
\mathrm{C} _ {1} = \binom{a _ {1 1}}{a _ {2 1}}, \quad \mathrm{C} _ {1} ^ {\prime} = \binom{a _ {1 1} ^ {\prime}}{a _ {2 1} ^ {\prime}} \qquad \text {et} \qquad \mathrm{C} _ {2} = \binom{a _ {1 2}}{a _ {2 2}}
$$

appartenant à $\mathrm { M } _ { 2 , 1 } ( \mathbb { R } )$ , et pour tous $\alpha , \beta$ appartenant à IR, 

$$
\begin{array}{r c l} \det (\alpha C _ {1} + \beta C _ {1} ^ {\prime}, C _ {2}) & = & (\alpha a _ {1 1} + \beta a _ {1 1} ^ {\prime}) a _ {2 2} - (\alpha a _ {2 1} + \beta a _ {2 1} ^ {\prime}) a _ {1 2} \\ & = & \alpha (a _ {1 1} a _ {2 2} - a _ {2 1} a _ {1 2}) + \beta (a _ {1 1} ^ {\prime} a _ {2 2} - a _ {2 1} ^ {\prime} a _ {1 2}) \\ & = & \alpha \det (C _ {1}, C _ {2}) + \beta \det (C _ {1} ^ {\prime}, C _ {2}) \end{array}
$$

et on dit que le déterminant est linéaire par rapport $\\\dot { \textbf { a } } \mathbf { C } _ { 1 }$ . On vérifie suivan<sub>t</sub> le même modèle qu'il est aussi linéaire par rapport à $\mathrm { C } _ { 2 }$ . De plus, on vérifi<sub>e</sub> facilement que si les matrices-colonnes $\mathrm { C } _ { 1 }$ et $\mathrm { C } _ { 2 }$ sont égales alors 

$$
\det \left(\mathrm{C} _ {1}, \mathrm{C} _ {2}\right) = 0.
$$

Ces remarques motiveront la définition générale d'une forme bilinéaire alternée11.1, sur un OC-espace vectoriel (voir la définition page 493). 

## Le déterminant d'un système $3 \times 3$

Considérons maintenant dans IR le système linéaire de trois équations à trois inconnues $( x _ { 1 } , x _ { 2 }$ $x _ { 3 } )$ suivant : 

$$
\left(\mathrm{S} _ {3 \times 3}\right) \quad \left\{ \begin{array}{l l l l l l} a _ {1 1} x _ {1} & + & a _ {1 2} x _ {2} & + & a _ {1 3} x _ {3} = & b _ {1} \\ a _ {2 1} x _ {1} & + & a _ {2 2} x _ {2} & + & a _ {2 3} x _ {3} = & b _ {2} \\ a _ {3 1} x _ {1} & + & a _ {3 2} x _ {2} & + & a _ {3 3} x _ {3} = & b _ {3} \end{array} \right.
$$

où $a _ { 1 1 }$ , a1 2 , a 1 3 , b1 , a21 , a22 , a23 , b2 , a3i , a32 , a33 et $b _ { 3 }$ désignent des réels <sub>donnés.</sub> <sub>Conformément</sub> <sub>à</sub> <sub>la</sub> <sub>notation</sub> <sub>utilisée</sub> <sub>plus</sub> <sub>haut,</sub> S <sub>désigne</sub> <sub>l'ensemble</sub> des solutions du système $\left( \mathbf { S } _ { 3 \times 3 } \right)$ . Il vérifie : 

$$
\mathcal {S} = \mathcal {P} _ {1} \cap \mathcal {P} _ {2} \cap \mathcal {P} _ {3}
$$

où $\mathcal { P } _ { 1 } , \mathcal { P } _ { 2 }$ et $\mathcal { P } _ { 3 }$ sont les trois sous-ensembles de ${ \mathbb R } ^ { 3 }$ définis $\mathrm { p a r } ^ { ( 3 ) }$ 

$$
\begin{array}{r l} & {\mathcal {P} _ {1} \stackrel {d e f.} {=} \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mid a _ {1 1} x _ {1} + a _ {1 2} \dot {x} _ {2} + a _ {1 3} x _ {3} = b _ {1} \right\},} \\ & {\mathcal {P} _ {2} \stackrel {d e f.} {=} \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mid a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + a _ {2 3} x _ {3} = b _ {2} \right\},} \\ & {\mathcal {P} _ {3} \stackrel {d e f.} {=} \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mid a _ {3 1} x _ {1} + a _ {3 2} x _ {2} + a _ {3 3} x _ {3} = b _ {3} \right\}.} \end{array}
$$

Pour une interprétation graphique du système linéaire $\left( \operatorname { S } _ { 3 \times 3 } \right)$ , nous nous réfé- rons à la figure 2 où $\mathcal { P } _ { 1 } , \mathcal { P } _ { 2 }$ et $\mathcal { P } _ { 3 }$ sont représentés par des plans . En notant 

$$
\mathrm{C} _ {1} = \left( \begin{array}{l} a _ {1 1} \\ a _ {2 1} \\ a _ {3 1} \end{array} \right), \quad \mathrm{C} _ {2} = \left( \begin{array}{l} a _ {1 2} \\ a _ {2 2} \\ a _ {3 2} \end{array} \right), \quad \mathrm{C} _ {3} = \left( \begin{array}{l} a _ {1 3} \\ a _ {2 3} \\ a _ {3 3} \end{array} \right) \quad \text {et} \quad \mathrm{B} = \left( \begin{array}{l} b _ {1} \\ b _ {2} \\ b _ {3} \end{array} \right),
$$

le système linéaire $\left( \mathbf { S } _ { 3 \times 3 } \right)$ s'écrit aussi sous la forme suivante : 

$$
x _ {1} \mathrm{C} _ {1} + x _ {2} \mathrm{C} _ {2} + x _ {3} \mathrm{C} _ {3} = \mathrm{B}.\tag{1}
$$

Nous pouvons déduire de l 'équation précédente trois équations, portant chacune uniquement sur une des trois inconnues x1 , x2 et $x _ { 3 }$ . Pour ce faire, nous allons profiter du fait que nous travaillons ici dans l'espace ${ \mathbb { R } } ^ { 3 }$ , ce qui nous autorise à utiliser successivement les deux opérations de calcul vectoriel que sont le produit scalaire et le produit vectoriel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/95623c2f1eee95d035b6299e2db77ecebdb9c3c6866885ae4506dbc879c576be.jpg)



Interprétation géométrique d'un système linéaire réel $3 \ \times \ 3 .$ Les représentations graphiques des trois équations cor-à respondent des plans (deux plans confondus sont représentés par un unique plan ) . Trois cas sont possibles. Il n'y a pas de solution (dessins du haut) . Il y a une unique solution (les plans s'intersectent en un point; dessin du milieu) . Il y a une infinité de solutions (dessins du bas).


- Pour obtenir une équation portant uniquement sur l'inconnue $x _ { 1 }$ , on procède en deux étapes. On commence par efectuer le produit vectoriel de ( 1 ) par/\ = . $\mathrm { C } _ { 2 }$ , ce qui permet d 'éliminer $x _ { 2 }$ puisque $\mathrm { C } _ { 2 } \wedge \mathrm { C } _ { 2 } = 0$ On a : 

$$
x _ {1} (\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}) + x _ {3} (\mathrm{C} _ {3} \wedge \mathrm{C} _ {2}) = \mathrm{B} \wedge \mathrm{C} _ {2}.
$$

On efectue ensuite le produit scalaire de cette dernière égalité avec/\ = $\mathrm { C } _ { 3 }$ . On élimine ainsi $x _ { 3 }$ puisque $( \mathrm { C } _ { 3 } \wedge \mathrm { C } _ { 2 } ) \cdot \mathrm { C } _ { 3 } = 0$ . On obtient : 

$$
x _ {1} \left(\left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{C} _ {3}\right) = (\mathrm{B} \wedge \mathrm{C} _ {2}) \cdot \mathrm{C} _ {3}.\tag{2}
$$

- De même, pour obtenir une équation ne portant que sur $x _ { 2 }$ , on efectue d 'abord le produit vectoriel de ( 1 ) par $\mathrm { C } _ { 1 }$ , puis on efectue le produit scalaire avec $\mathrm { C } _ { 3 }$ . On obtient : 

$$
x _ {2} \left(\left(\mathrm{C} _ {2} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {3}\right) = (\mathrm{B} \wedge \mathrm{C} _ {1}) \cdot \mathrm{C} _ {3}.
$$

<sub>On</sub> <sub>vérifie</sub> (<sub>revenir</sub> <sub>à</sub> <sub>la</sub> <sub>définition</sub> <sub>du</sub> <sub>produit</sub> <sub>scalaire</sub> <sub>et</sub> <sub>à</sub> <sub>celle</sub> <sub>du</sub> <sub>produit</sub> vectoriel dans $\mathbb { R } ^ { 3 } )$ que 

$$
\left(\mathrm{C} _ {2} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {3} = - \left(\left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{C} _ {3}\right) \quad \text { et } \quad \left(\mathrm{B} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {3} = - \left(\mathrm{C} _ {1} \wedge \mathrm{B}\right) \cdot \mathrm{C} _ {3}.
$$

On en déduit : 

$$
x _ {2} \left(\left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{C} _ {3}\right) = \left(\mathrm{C} _ {1} \wedge \mathrm{B}\right) \cdot \mathrm{C} _ {3}.\tag{3}
$$

- Enfin, en efectuant dans l'ordre le produit vectoriel de (1) par $\mathrm { C } _ { 1 }$ et le produit scalaire avec $\mathrm { C } _ { 2 }$ , on obtient une équation ne portant que sur l'inconnue x3 . Elle s'écrit : 

$$
x _ {3} \left(\left(\mathrm{C} _ {3} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {2}\right) = \left(\mathrm{B} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {2}.
$$

En revenant aux définitions du produit scalaire et du produit vectoriel dans $\mathbb { R } ^ { 3 } .$ , on vérifie que 

$$
\left(\mathrm{C} _ {3} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {2} = \left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{C} _ {3} \quad \text {et} \quad \left(\mathrm{B} \wedge \mathrm{C} _ {1}\right) \cdot \mathrm{C} _ {2} = \left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{B}.
$$

On en déduit : 

$$
x _ {3} \left(\left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{C} _ {3}\right) = \left(\mathrm{C} _ {1} \wedge \mathrm{C} _ {2}\right) \cdot \mathrm{B}.\tag{4}
$$

On remarque la présence de la quantité réelle $\left( \mathrm { C } _ { 1 } \wedge \mathrm { C } _ { 2 } \right) \cdot \mathrm { C } _ { 3 }$ en facteur de $x _ { 1 }$ dans (2) , en facteur de/\ $x _ { 2 }$ dans (3) et en facteur de $x _ { 3 }$ dans (4). On reconnaît en $\left( \mathrm { C } _ { 1 } \wedge \mathrm { C } _ { 2 } \right) \cdot \mathrm { C } _ { 3 }$ le produit mixte de $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \mathrm { C } _ { 3 }$ . Nous l'appelons déterminant du système $3 \times 3$ et nous le notons det $\left( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \mathrm { C } _ { 3 } \right)$ . On vérifie : 

$$
\begin{array}{r c l} \det \left(\mathrm{C} _ {1}, \mathrm{C} _ {2}, \mathrm{C} _ {3}\right) & = & a _ {1 1} a _ {2 2} a _ {3 3} + a _ {2 1} a _ {3 2} a _ {1 3} + a _ {3 1} a _ {1 2} a _ {2 3} \\ & & - a _ {3 1} a _ {2 2} a _ {1 3} - a _ {2 1} a _ {1 2} a _ {3 3} - a _ {1 1} a _ {3 2} a _ {2 3}. \end{array}
$$

Il est clair que si sa valeur est non nulle alors le système linéaireE $\left( \mathbf { S } _ { 3 \times 3 } \right)$ possède une unique solution $( \widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } , \widetilde { x } _ { 3 } ) \in \mathbb { R } ^ { 3 }$ où 

$$
\widetilde {x} _ {1} = \frac {\det (\mathrm{B} , \mathrm{C} _ {2} , \mathrm{C} _ {3})}{\det (\mathrm{C} _ {1} , \mathrm{C} _ {2} , \mathrm{C} _ {3})}, \quad \widetilde {x} _ {2} = \frac {\det (\mathrm{C} _ {1} , \mathrm{B} , \mathrm{C} _ {3})}{\det (\mathrm{C} _ {1} , \mathrm{C} _ {2} , \mathrm{C} _ {3})}, \quad \widetilde {x} _ {3} = \frac {\det (\mathrm{C} _ {1} , \mathrm{C} _ {2} , \mathrm{B})}{\det (\mathrm{C} _ {1} , \mathrm{C} _ {2} , \mathrm{C} _ {3})}.
$$

Le système linéaire est alors dit déterminé. $\mathbf { D } ^ { \prime } \mathbf { u n }$ point de vue géométrique, cela signifie que les plans associés aux équations du système $\left( \mathbf { S } _ { 3 \times 3 } \right)$ s 'intersectent en un seul point. 

Afin d'alléger l'exposé, nous laissons là la discussion et nous renvoyons le lecteu aux commentaires de la figure 2 . Nous pouvons néanmoins déjà remarquer que la quantité det $\left( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \mathrm { C } _ { 3 } \right)$ joue le même rôle (capital) vis-à-vis d 'un systèmex 2 linéaire $3 \times 3 ,$ que la quantité det $\left( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } \right)$ vis-à-vis d 'un système linéaire $2 \times 2$ et on peut vérifier que le déterminant d'un système linéaire $3 \times 3$ possède desx propriétés analogues à celles du déterminant $\mathrm { d }  ' _ { \mathrm { u n } }$ système linéaire $2 \times 2$ . En efet, i l est facile d e vérifier que l e déterminant d 'un système linéaire $3 \times 3$ est linéaire par rapport à $\mathrm { C } _ { 1 }$ , par rapport à $\mathrm { C } _ { 2 }$ et par rapport à $\mathrm { C } _ { 3 }$ . De plus , il est nul si, parmi les trois matrices-colonnes $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \mathrm { C } _ { 3 }$ , deux sont identiques Ces remarques seront à l 'origine de la définition générale d'une forme trilinéaire alternée sur un lK-espace vectoriel (voir la définition 11.3, page 495). 

Le but est maintenant de définir le déterminant pour un système linéaire comportant n équations et n inconnues (avec n un entier naturel non nul que<sup>l-</sup> <sub>conque)</sub> <sub>et</sub> <sub>à</sub> <sub>coeficients</sub> <sub>dans</sub> <sub>lK</sub> <sub>(égal</sub> <sub>à</sub> lR <sub>ou</sub> <C). <sub>Pour</sub> <sub>y</sub> <sub>arriver,</sub> nous le déduirons, comme cas particulier, de la définition encore plus générale d'<sup>un</sup> déterminant $\mathrm { d }  ' \mathrm { u n e }$ famille de n vecteurs dans un espace vectoriel de dimen-= sion n. Nous nous intéressons dans un premier temps aux cas $n = 2$ et $n = 3$ 

## 11 . 1 . 2 Déterminant d'ordre 2

Commençons par donner la définition $\dot { \mathrm { d } } ^ { \prime } \mathrm { u n e }$ forme bilinéaire alternée 

DÉFINITION 11.1 Soit E un espace vectoriel sur K.
✗ Une application $(c_{1}, c_{2}) \in E \times E \longmapsto \varphi(c_{1}, c_{2}) \in \mathbb{K}$ est une forme bilinéaire si elle est linéaire en chacune des variables $c_{1}$ et $c_{2}$ .
✗ Une forme bilinéaire $\varphi: E \times E \longrightarrow K$ est dite alternée si $\varphi(c, c) = 0$ pour tout $c \in E$ . 

Autrement dit, une application $\varphi$ de $E \times E$ dans OC est une forme bilinéaire si - pour tous $\mathbf { { c } } _ { 1 } , \mathbf { { c } } _ { 1 } ^ { \prime } , \mathbf { { c } } _ { 2 }$ dans $E$ et pour tous $\alpha , \beta$ dans OC, 

$$
\varphi (\alpha \boldsymbol {c} _ {1} + \beta \boldsymbol {c} _ {1} ^ {\prime}, \boldsymbol {c} _ {2}) = \alpha \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) + \beta \varphi (\boldsymbol {c} _ {1} ^ {\prime}, \boldsymbol {c} _ {2}),
$$

- pour tous $c _ { 1 } , c _ { 2 } , c _ { 2 } ^ { \prime }$ dans $E$ et pour tous $\alpha , \beta$ dans OC, 

$$
\varphi (\boldsymbol {c} _ {1}, \alpha \boldsymbol {c} _ {2} + \beta \boldsymbol {c} _ {2} ^ {\prime}) = \alpha \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) + \beta \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2} ^ {\prime}).
$$

## Propriété d'antisymétrie

Considérons $\varphi : E \times E \longrightarrow \mathbb { K }$ une forme bilinéaire alternée. Soient $\pmb { c } _ { 1 }$ et $\scriptstyle { c _ { 2 } }$ deux vecteurs de E. Puisque $\varphi$ est alternée, 

$$
\varphi (\pmb {c} _ {1} + \pmb {c} _ {2}, \pmb {c} _ {1} + \pmb {c} _ {2}) = 0.\tag{5}
$$

${ \mathrm { O r } } , \varphi$ étant bilinéaire , on a : 

$$
\begin{array}{r c l} \varphi (\boldsymbol {c} _ {1} + \boldsymbol {c} _ {2}, \boldsymbol {c} _ {1} + \boldsymbol {c} _ {2}) & = & \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {1} + \boldsymbol {c} _ {2}) + \varphi (\boldsymbol {c} _ {2}, \boldsymbol {c} _ {1} + \boldsymbol {c} _ {2}) \\ & = & \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {1}) + \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) + \varphi (\boldsymbol {c} _ {2}, \boldsymbol {c} _ {1}) + \varphi (\boldsymbol {c} _ {2}, \boldsymbol {c} _ {2}). \end{array}
$$

Utilisant à nouveau que $\varphi$ est alternée, $\varphi ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 1 } ) = \varphi ( { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 2 } ) = 0$ . Ains i , l 'égalité (5) <sub>se</sub> <sub>réécrit</sub> <sub>:</sub> 

$$
\varphi (\pmb {c} _ {1}, \pmb {c} _ {2}) = - \varphi (\pmb {c} _ {2}, \pmb {c} _ {1})
$$

et <sub>montre</sub> <sub>que</sub> <sub>le</sub> <sub>signe</sub> <sub>de</sub> $\varphi ( c _ { 1 } , c _ { 2 } )$ change lorsque l'on permute les deux vecteurs $c _ { 1 }$ et $\scriptstyle { c _ { 2 } }$ . On dit que $\varphi$ est antisymétrique. 

## Quel intérêt avons-nous à disposer d'une forme bilinéaire alternée ?

Notre motivation résulte de la constatation suivante . Soit $\varphi : E \times E \longrightarrow \mathbb { K }$ une= forme bilinéaire alternée. Si $\pmb { c } _ { 1 }$ et $\scriptstyle { c _ { 2 } }$ sont deux vecteurs liés alorsE $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 2 } ) = 0$ En <sub>efet ,</sub> <sub>si</sub> $\mathbf { c } _ { 1 }$ et= $\scriptstyle { c _ { 2 } }$ sont liés alors il existe $( \alpha , \beta ) \in \mathbb { K } ^ { 2 }$ avec $( \alpha , \beta ) \neq ( 0 , 0 )$ tel que $\alpha \pmb { c } _ { 1 } + \beta \pmb { c } _ { 2 } = 0 _ { E }$ <sub>.</sub> <sub>Supposons</sub> (<sub>sans</sub> <sub>perte</sub> <sub>de</sub> <sub>généralité</sub>) <sub>que</sub> $\beta$ soit non nul . Alors ${ \pmb { c } } _ { 2 } = - ( \alpha / \beta ) { \pmb { c } } _ { 1 }$ et 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) = \varphi \left(\boldsymbol {c} _ {1}, - \frac {\alpha}{\beta} \boldsymbol {c} _ {1}\right) = - \frac {\alpha}{\beta} \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {1})
$$

car $\varphi$ est bilinéaire. D 'où $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 2 } ) = 0$ car $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 1 } ) = 0$ (cp alternée) . Une conséquence est que $\varphi ( c _ { 1 } , c _ { 2 } )$ ne change pas lorsqu'on ajoute à l'un des vecteurs un multiple de l'autre. Par exemple, pour tout $( c _ { 1 } , c _ { 2 } ) \in E ^ { 2 }$ et pour tout $\gamma \in \mathbb { K }$ 1 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2} + \gamma \boldsymbol {c} _ {1}) = \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) + \gamma \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {1}) = \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2})
$$

car $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 1 } ) = 0$ (cp alternée) . 

## Cas d'un espace vectoriel de dimension 2

Vous remarquerez qu'à ce stade du chapitre, nous ne connaissons toujours pas de forme qui soit à la fois bilinéaire et alternée. Pour trouver une telle forme, nous nous plaçons dans le cas particulier d'un espace E de dimension 2. Nou nous donnons une base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } )$ de E ainsi qu'une forme bilinéaire alternée $\varphi : E \times E \longrightarrow \mathbb { K } .$ Calculons $\varphi ( c _ { 1 } , c _ { 2 } )$ où $_ { c _ { 1 } }$ et $\scriptstyle { c _ { 2 } }$ sont deux vecteurs de E rapportés à la base B : 

$$
\boldsymbol {c} _ {1} = a _ {1 1} \boldsymbol {e} _ {1} + a _ {2 1} \boldsymbol {e} _ {2} \quad \text {et} \quad \boldsymbol {c} _ {2} = a _ {1 2} \boldsymbol {e} _ {1} + a _ {2 2} \boldsymbol {e} _ {2}
$$

où $\left( a _ { 1 1 } , a _ { 2 1 } \right) \in \mathbb { K } ^ { 2 } { \mathrm { ~ e t ~ } } ( a _ { 1 2 } , a _ { 2 2 } ) \in \mathbb { K } ^ { 2 }$ . Puisque $\varphi$ est bilinéaire, 

$$
\begin{array}{l} \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) = \varphi (a _ {1 1} \boldsymbol {e} _ {1} + a _ {2 1} \boldsymbol {e} _ {2}, a _ {1 2} \boldsymbol {e} _ {1} + a _ {2 2} \boldsymbol {e} _ {2}) \\ = \varphi (a _ {1 1} \boldsymbol {e} _ {1}, a _ {1 2} \boldsymbol {e} _ {1} + a _ {2 2} \boldsymbol {e} _ {2}) + \varphi (a _ {2 1} \boldsymbol {e} _ {2}, a _ {1 2} \boldsymbol {e} _ {1} + a _ {2 2} \boldsymbol {e} _ {2}) \\ = \varphi (a _ {1 1} \boldsymbol {e} _ {1}, a _ {1 2} \boldsymbol {e} _ {1}) + \varphi (a _ {1 1} \boldsymbol {e} _ {1}, a _ {2 2} \boldsymbol {e} _ {2}) + \varphi (a _ {2 1} \boldsymbol {e} _ {2}, a _ {1 2} \boldsymbol {e} _ {1}) + \varphi (a _ {2 1} \boldsymbol {e} _ {2}, a _ {2 2} \boldsymbol {e} _ {2}) \\ = a _ {1 1} a _ {1 2} \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {1}) + a _ {1 1} a _ {2 2} \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}) + a _ {2 1} a _ {1 2} \varphi (\boldsymbol {e} _ {2}, \boldsymbol {e} _ {1}) + a _ {2 1} a _ {2 2} \varphi (\boldsymbol {e} _ {2}, \boldsymbol {e} _ {2}), \end{array}
$$

d'où, puisque $\varphi ( e _ { 1 } , e _ { 1 } ) = \varphi ( e _ { 2 } , e _ { 2 } ) = 0$ (cp est alternée) , 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) = a _ {1 1} a _ {2 2} \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}) + a _ {2 1} a _ {1 2} \varphi (\boldsymbol {e} _ {2}, \boldsymbol {e} _ {1}).
$$

En tenant compte du fait que $\varphi ( e _ { 2 } , e _ { 1 } ) = - \varphi ( e _ { 1 } , e _ { 2 } )$ , on obtient finalement : 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) = (a _ {1 1} a _ {2 2} - a _ {2 1} a _ {1 2}) \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}),\tag{6}
$$

ce qui signifie qu'une forme bilinéaire alternée $\varphi : E \times E \longrightarrow \mathbb { K }$ où E est un IKespace de dimension 2 , est entièrement déterminée par son action sur une base de E. Étant donné le choix d'une base $B ,$ parmi toutes les formes bilinéaires alternées existantes, une seule joue un rôle privilégié en algèbre linéaire. C'est celle qui vérifie : $\varphi ( e _ { 1 } , e _ { 2 } ) = 1$ . Notons-la <lets : $E \times E \longrightarrow \mathbb { K }$ . La notation indicielle utilisée pour B rappelle que cette forme est définie relativement à la base B. Pour obtenir l'expression de deta, il sufit de remplacer $\varphi$ par deta dans (6) : 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}\right) = \left(a _ {1 1} a _ {2 2} - a _ {2 1} a _ {1 2}\right) \det _ {\mathcal {B}} \left(\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}\right).
$$

Or, det $\boldsymbol { \mathsf { \Pi } } _ { B } ( e _ { 1 } , e _ { 2 } ) = 1$ . Ainsi , 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}\right) = a _ {1 1} a _ {2 2} - a _ {2 1} a _ {1 2}.
$$

On peut vérifier que la forme <lets est efectivement bilinéaire et alternée (il sufit de le vérifier à partir de son expression) . De plus, elle est unique. Ceci se déduit de l'unicité de son écriture. La définition suivante a alors un sens. 

```txt
DÉFINITION 11.2 Soient E un K-espace vectoriel de dimension 2 muni d'une base B = (e₁, e₂).

✗ On appelle déterminant d'ordre 2 dans la base B l'unique forme bilinéaire alternée notée detB : E × E → K vérifiant : detB(e₁, e₂) = 1.

✗ Si c₁ = a₁₁e₁ + a₂₁e₂ et c₂ = a₁₂e₁ + a₂₂e₂ alors

detB(c₁, c₂) déf. = a₁₁a₂₂ - a₂₁a₁₂. 
```

On note symboliquement : 

$$
\det _ {\mathcal {B}} (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}) \stackrel {{n o t.}} {{=}} \left| \begin{array}{c c} \boldsymbol {c} _ {1} & \boldsymbol {c} _ {2} \\ a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right| \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \end{array} .
$$

Par exemple, étant donné un OC-espace vectoriel E de dimension 2 muni d'une= = = base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } )$ , les deux vecteurs $c _ { 1 } = 2 e _ { 1 } + 3 e _ { 2 }$ et $c _ { 2 } = 1 0 e _ { 1 } + 1 5 e _ { 2 }$ sont liés car : 

$$
\det _ {\mathcal {B}} (c _ {1}, c _ {2}) \stackrel {{n o t.}} {{=}} \left| \begin{array}{l l} 2 & 1 0 \\ 3 & 1 5 \end{array} \right| = 2 \times 1 5 - 3 \times 1 0 = 0.
$$

## 1 1 .1.3 Déterminant d'ordre 3

Commençons par donner la définition d 'une forme trilinéaire alternée. 

DÉFINITION 1 1 . 3 Soit E un espace vectoriel sur $\mathbb { K }$ 

$$
\left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {2}\right) \in E ^ {3} \longmapsto \varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}\right) \in \mathbb {K}
$$

$$
\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}
$$

X Une forme trilinéaire $\varphi : E ^ { 3 } \longrightarrow \mathbb { K }$ est dite alternée si $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 2 } , \pmb { c } _ { 3 } ) = 0$ dès que deux des trois vecteurs $c _ { 1 } , \ : c _ { 2 }$ et $\mathbf { c } _ { 3 }$ sont égaux. Autrement dit, la forme trilinéaire $\varphi : E ^ { 3 } \longrightarrow \mathbb { K }$ est alternée si 

$$
\forall (\boldsymbol {c}, \boldsymbol {c} ^ {\prime}) \in E ^ {2} \quad \varphi (\boldsymbol {c}, \boldsymbol {c}, \boldsymbol {c} ^ {\prime}) = \varphi (\boldsymbol {c}, \boldsymbol {c} ^ {\prime}, \boldsymbol {c}) = \varphi (\boldsymbol {c} ^ {\prime}, \boldsymbol {c}, \boldsymbol {c}) = 0.
$$

En d'autres termes, une application $\varphi$ de $E ^ { 3 }$ dans OC est une forme trilinéaire si 

- pour tous $\mathbf { { c } } _ { 1 } , \mathbf { { c } } _ { 1 } ^ { \prime } , \mathbf { { c } } _ { 2 } , \mathbf { { c } } _ { 3 }$ dans $E$ et pour tous $\alpha , \beta$ dans $\mathbb { K } ,$ , 

$$
\varphi (\alpha \pmb {c} _ {1} + \beta \pmb {c} _ {1} ^ {\prime}, \pmb {c} _ {2}, \pmb {c} _ {3}) = \alpha \varphi (\pmb {c} _ {1}, \pmb {c} _ {2}, \pmb {c} _ {3}) + \beta \varphi (\pmb {c} _ {1} ^ {\prime}, \pmb {c} _ {2}, \pmb {c} _ {3}),
$$

- pour tous $c _ { 1 } , c _ { 2 } , c _ { 2 } ^ { \prime } , c _ { 3 }$ dans E et pour tous $\alpha , \beta$ dans $\mathbb { K } ,$ 

$$
\varphi (\boldsymbol {c} _ {1}, \alpha \boldsymbol {c} _ {2} + \beta \boldsymbol {c} _ {2} ^ {\prime}, \boldsymbol {c} _ {3}) = \alpha \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) + \beta \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2} ^ {\prime}, \boldsymbol {c} _ {3}),
$$

- pour tous $c _ { 1 } , c _ { 2 } , c _ { 3 } , c _ { 3 } ^ { \prime }$ dans E et pour tous $\alpha , \beta$ dans OC, 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \alpha \boldsymbol {c} _ {3} + \beta \boldsymbol {c} _ {3} ^ {\prime}) = \alpha \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) + \beta \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3} ^ {\prime}).
$$

## Propriétés

Si l 'on fixe l'un des trois vecteurs alors <p devient une forme bilinéaire alternée par rapport aux deux autres. On en déduit les propriétés suivantes. 

- Dès que l 'on permute deux vecteurs parmi les trois, la valeur par $\varphi$ change de signe. Par exemple, pour tous c1 , c2 , c3 appartenant à E, 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) = - \varphi (\boldsymbol {c} _ {3}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {1}) = - (- \varphi (\boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}, \boldsymbol {c} _ {1})) = \varphi (\boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}, \boldsymbol {c} _ {1}).
$$

- S i l 'un des trois vecteurs est combinaison linéaire des deux autres alors la valeur par $\varphi$ est nulle. Par exemple, considérons trois vecteurs= $c _ { 1 } , c _ { 2 } , c _ { 3 }$ de E et supposons qu 'il existe $( \alpha , \beta ) \in \mathbb { K } ^ { 2 }$ tel que $\pmb { c } _ { 3 } = \alpha \pmb { c } _ { 1 } + \beta \pmb { c } _ { 2 }$ . Alors , 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) = \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \alpha \boldsymbol {c} _ {1} + \beta \boldsymbol {c} _ {2}) = \alpha \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {1}) + \beta \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {2})
$$

d'où, puisque $\varphi ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 1 } ) = 0 = \varphi ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 2 } )$ (<p est alternée) , 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \alpha \boldsymbol {c} _ {1} + \beta \boldsymbol {c} _ {2}) = 0.
$$

- Lorsqu'on ajoute à l'un des trois vecteurs une combinaison linéaire des deux autres, la valeur par cp ne change pas. Par exemple, pour tous $\alpha , \beta$ appartenant à OC et pour tous $c _ { 1 } , c _ { 2 }$ , c3 appartenant à E, 

$$
\varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3} + \alpha \boldsymbol {c} _ {1} + \beta \boldsymbol {c} _ {2}\right) = \varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}\right) + \alpha \varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {1}\right) + \beta \varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {2}\right),
$$

d'où, puisque $\varphi ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 1 } ) = 0 = \varphi ( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 2 } )$ ( <p est alternée) , 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3} + \alpha \boldsymbol {c} _ {1} + \beta \boldsymbol {c} _ {2}) = \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}).
$$

## Cas d'un espace vectoriel de dimension 3

Plaçons-nous dans un espace E de dimension 3 muni d'une base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ et cherchons à caractériser une forme trilinéaire alternée $\varphi : E ^ { 3 } \longrightarrow \mathbb { K }$ . Procé- dons comme au paragraphe précédent en calculant $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 2 } , \pmb { c } _ { 3 } )$ où c1 , c2 et $\mathbf { c 3 }$ sont trois vecteurs de E rapportés à la base $_ B$ : 

$$
\boldsymbol {c} _ {1} = \sum_ {i _ {1} = 1} ^ {3} a _ {i _ {1}, 1} \boldsymbol {e} _ {i _ {1}}, \quad \boldsymbol {c} _ {2} = \sum_ {i _ {2} = 1} ^ {3} a _ {i _ {2}, 2} \boldsymbol {e} _ {i _ {2}}, \quad \boldsymbol {c} _ {3} = \sum_ {i _ {3} = 1} ^ {3} a _ {i _ {3}, 3} \boldsymbol {e} _ {i _ {3}}.
$$

En utilisant que $\varphi$ est une forme trilinéaire, on a : 

$$
\begin{array}{r c l} \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) & = & \varphi \Big (\sum_ {i _ {1} = 1} ^ {3} a _ {i _ {1}, 1} \boldsymbol {e} _ {i _ {1}}, \sum_ {i _ {2} = 1} ^ {3} a _ {i _ {2}, 2} \boldsymbol {e} _ {i _ {2}}, \sum_ {i _ {3} = 1} ^ {3} a _ {i _ {3}, 3} \boldsymbol {e} _ {i _ {3}} \Big) \\ & = & \sum_ {i _ {1} = 1} ^ {3} a _ {i _ {1}, 1} \varphi \Big (\boldsymbol {e} _ {i _ {1}}, \sum_ {i _ {2} = 1} ^ {3} a _ {i _ {2}, 2} \boldsymbol {e} _ {i _ {2}}, \sum_ {i _ {3} = 1} ^ {3} a _ {i _ {3}, 3} \boldsymbol {e} _ {i _ {3}} \Big) \\ & & = \sum_ {i _ {1} = 1} ^ {3} \sum_ {i _ {2} = 1} ^ {3} a _ {i _ {1}, 1} a _ {i _ {2}, 2} \varphi \Big (\boldsymbol {e} _ {i _ {1}}, \boldsymbol {e} _ {i _ {2}}, \sum_ {i _ {3} = 1} ^ {3} a _ {i _ {3}, 3} \boldsymbol {e} _ {i _ {3}} \Big) \\ & = & \sum_ {i _ {1} = 1} ^ {3} \sum_ {i _ {2} = 1} ^ {3} \sum_ {i _ {3} = 1} ^ {3} a _ {i _ {1}, 1} a _ {i _ {2}, 2} a _ {i _ {3}, 3} \varphi \big (\boldsymbol {e} _ {i _ {1}}, \boldsymbol {e} _ {i _ {2}}, \boldsymbol {e} _ {i _ {3}} \big) \end{array}
$$

Utilisons à présent que $\varphi$ est alternée : 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) = a _ {1 1} a _ {1 2} a _ {1 3} \underbrace {\varphi (\boldsymbol {e} _ {1} , \boldsymbol {e} _ {1} , \boldsymbol {e} _ {1})} _ {= 0} + a _ {1 1} a _ {1 2} a _ {2 3} \underbrace {\varphi (\boldsymbol {e} _ {1} , \boldsymbol {e} _ {1} , \boldsymbol {e} _ {2})} _ {= 0} + \dots
$$

Nous n'avons explicité que les deux premiers termes de la somme. Il a en= = fait $3 ^ { 3 } = 2 7$ . Il est inutile de les écrire tous car on sait que $\varphi ( e _ { i _ { 1 } } , e _ { i _ { 2 } } , e _ { i _ { 3 } } ) = 0$ dès que deux indices sont égaux. Ainsi, parmi les 27 termes, on ne considère que les termes où les indices $i _ { 1 } , i _ { 2 }$ et $i _ { 3 }$ sont tous les trois distincts. Autrement= dit, on ne considère que les termes pour lesquels $\{ i _ { 1 } , i _ { 2 } , i _ { 3 } \} = \sigma ( \{ 1 , 2 , 3 \} )$ avec a une permutation de l'ensemble { 1 , 2 , 3} (c'est-à-direy = $\sigma \in \mathfrak { S } _ { 3 } )$ . On sait qu'il a $3 ! = 6$ permutations possibles de l 'ensemble { 1 , 2 , 3 } (voir page 49) . Elles s'écrivent : 

$$
\sigma_ {1} = \mathrm{id} _ {\{1, 2, 3 \}} = \left[ \begin{array}{c c c} 1 & 2 & 3 \\ 1 & 2 & 3 \end{array} \right], \qquad \sigma_ {2} = \tau_ {1, 2} = \left[ \begin{array}{c c c} 1 & 2 & 3 \\ 2 & 1 & 3 \end{array} \right],
$$

$$
\sigma_ {3} = \tau_ {2, 3} = \left[ \begin{array}{l l l} 1 & 2 & 3 \\ 1 & 3 & 2 \end{array} \right], \qquad \sigma_ {4} = \tau_ {1, 3} = \left[ \begin{array}{l l l} 1 & 2 & 3 \\ 3 & 2 & 1 \end{array} \right],
$$

$$
\sigma_ {5} = \tau_ {2, 3} \circ \tau_ {1, 3} = \left[ \begin{array}{l l l} 1 & 2 & 3 \\ 2 & 3 & 1 \end{array} \right], \quad \sigma_ {6} = \tau_ {2, 3} \circ \tau_ {1, 2} = \left[ \begin{array}{l l l} 1 & 2 & 3 \\ 3 & 1 & 2 \end{array} \right],
$$

où $\tau _ { i , j }$ désigne la permutation (c'est en fait une transposition) qui opère uni quement sur le sous-ensemble $\{ i , j \}$ de l'ensemble { 1 , 2 , 3 } , en échangeant $_ i$ et $j$ , et en laissant invariant l 'élément de { 1 , 2 , 3 } \ {i, j} . Ainsi , 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) = \sum_ {\sigma \in \mathfrak {S} _ {3}} a _ {\sigma (1), 1} a _ {\sigma (2), 2} a _ {\sigma (3), 3} \varphi \big (\boldsymbol {e} _ {\sigma (1)}, \boldsymbol {e} _ {\sigma (2)}, \boldsymbol {e} _ {\sigma (3)} \big),\tag{7}
$$

c'est-à-dire : 

$$
\begin{array}{r c l} \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) & = & a _ {1 1} a _ {2 2} a _ {3 3}   \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}) + a _ {2 1} a _ {3 2} a _ {1 3}   \varphi (\boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}, \boldsymbol {e} _ {1}) \\ & & + a _ {3 1} a _ {1 2} a _ {2 3}   \varphi (\boldsymbol {e} _ {3}, \boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}) + a _ {3 1} a _ {2 2} a _ {1 3}   \varphi (\boldsymbol {e} _ {3}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {1}) \\ & & + a _ {2 1} a _ {1 2} a _ {3 3}   \varphi (\boldsymbol {e} _ {2}, \boldsymbol {e} _ {1}, \boldsymbol {e} _ {3}) + a _ {1 1} a _ {3 2} a _ {2 3}   \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {3}, \boldsymbol {e} _ {2}). \end{array}
$$

Montrons que, pour tout $\sigma \in \mathfrak { S } _ { 3 }$ , le terme $\varphi \big ( e _ { \sigma ( 1 ) } , e _ { \sigma ( 2 ) } , e _ { \sigma ( 3 ) } \big )$ est égal , à un signe multiplicatif près , à $\varphi ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ . Le cas de $\sigma _ { 1 }$ est immédiat puisque $\sigma _ { 1 }$ est la permutation identique de { 1 , 2 , 3} : 

$$
\varphi \big (\boldsymbol {e} _ {\sigma_ {1} (1)}, \boldsymbol {e} _ {\sigma_ {1} (2)}, \boldsymbol {e} _ {\sigma_ {1} (3)} \big) = \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}).
$$

Considérons les cinq autres cas : 

$$
- \text {   cas   où   } \sigma_ {2} = \tau_ {1, 2}: \varphi (e _ {\sigma_ {2} (1)}, e _ {\sigma_ {2} (2)}, e _ {\sigma_ {2} (3)}) = \varphi (e _ {2}, e _ {1}, e _ {3}) = - \varphi (e _ {1}, e _ {2}, e _ {3}),
$$

$$
- \text {   cas   où   } \sigma_ {3} = \tau_ {2, 3}: \varphi (e _ {\sigma_ {3} (1)}, e _ {\sigma_ {3} (2)}, e _ {\sigma_ {3} (3)}) = \varphi (e _ {1}, e _ {3}, e _ {2}) = - \varphi (e _ {1}, e _ {2}, e _ {3}),
$$

$$
- \text {cas} \mathrm{ou} \sigma_ {4} = \tau_ {1, 3}: \varphi \big (\boldsymbol {e} _ {\sigma_ {4} (1)}, \boldsymbol {e} _ {\sigma_ {4} (2)}, \boldsymbol {e} _ {\sigma_ {4} (3)} \big) = \varphi (\boldsymbol {e} _ {3}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {1}) = - \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}),
$$

$$
\begin{array}{l} - \text {cas ou} \sigma_ {5} = \tau_ {2, 3} \circ \dot {\tau} _ {1, 3}: \varphi \big (e _ {\sigma_ {5} (1)}, e _ {\sigma_ {5} (2)}, e _ {\sigma_ {5} (3)} \big) = \varphi (e _ {2}, e _ {3}, e _ {1}) = \varphi (e _ {1}, e _ {2}, e _ {3}), \\ - \text {cas ou} \sigma_ {6} = \tau_ {2, 3} \circ \tau_ {1, 2}: \varphi \big (e _ {\sigma_ {6} (1)}, e _ {\sigma_ {6} (2)}, e _ {\sigma_ {6} (3)} \big) = \varphi (e _ {3}, e _ {1}, e _ {2}) = \varphi (e _ {1}, e _ {2}, e _ {3}). \end{array}
$$

En résumé, nous avons montré que 

$$
\forall \sigma \in \mathfrak {S} _ {3} \quad \varphi \big (\boldsymbol {e} _ {\sigma (1)}, \boldsymbol {e} _ {\sigma (2)}, \boldsymbol {e} _ {\sigma (3)} \big) = \varepsilon (\sigma) \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}).
$$

Ici , $\varepsilon ( \sigma )$ est la sign ature de la permut ation $\sigma .$ . <sub>Elle</sub> <sub>vaut</sub> <sub>-1</sub> <sub>(respectivement</sub> 1) lorsque $\sigma$ est une tr ansposition (resp. la composée de deux tr anspositions ou la permutation identique) . On déduit de (7) que 

$$
\varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) = \Bigl (\sum_ {\sigma \in \mathfrak {S} _ {3}} \varepsilon (\sigma) a _ {\sigma (1), 1} a _ {\sigma (2), 2} a _ {\sigma (3), 3} \Bigr) \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}),\tag{8}
$$

c'est-à-dire : 

$$
\begin{array}{r c l} \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) & = & \Big (a _ {1 1} a _ {2 2} a _ {3 3} + a _ {2 1} a _ {3 2} a _ {1 3} + a _ {3 1} a _ {1 2} a _ {2 3} \\ & & - a _ {3 1} a _ {2 2} a _ {1 3} - a _ {2 1} a _ {1 2} a _ {3 3} - a _ {1 1} a _ {3 2} a _ {2 3} \Big) \varphi (\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}), \end{array}
$$

ce qui signifie qu'une forme trilinéaire alternée $\varphi : E ^ { 3 } \longrightarrow \mathbb { K }$ o ù $E$ est un $\mathbb { K } \mathrm { . }$ espace de dimension $^ { 3 , }$ est entièrement déterminée par son action sur une base de E. Là encore, étant donné le choix d'une base $B ,$ <sub>parmi</sub> <sub>toutes</sub> <sub>les</sub> formes trilinéaires alternées existantes , une seule joue un rôle privilégié en algèbre= linéaire. C'est celle qui vérifie $\varphi ( e _ { 1 } , e _ { 2 } , e _ { 3 } ) = 1$ . On la note $\begin{array} { r } { \operatorname* { d e t } _ { B } : E ^ { 3 } \longrightarrow \mathbb { K } } \end{array}$ En remplaçant $\varphi$ par det13 dans (8) , on obtient : 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}\right) = \left(\sum_ {\sigma \in \mathfrak {S} _ {3}} \varepsilon (\sigma) a _ {\sigma (1), 1} a _ {\sigma (2), 2} a _ {\sigma (3), 3}\right) \det _ {\mathcal {B}} \left(\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}\right).
$$

D 'où , puisque det ${ \mathfrak { z } } ( e _ { 1 } , e _ { 2 } , e _ { 3 } ) = 1$ 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}\right) = \sum_ {\sigma \in \mathfrak {S} _ {3}} \varepsilon (\sigma) a _ {\sigma (1), 1} a _ {\sigma (2), 2} a _ {\sigma (3), 3}.
$$

On peut vérifier qu'elle est efectivement trilinéaire et alternée. Une fois de plus, l 'unicité de l'écriture prouve l'unicité de la forme. Tout cela nous conduit à la définition suivante. 

DÉFINITION 1 1 .4 Soit E un OC-espace vectoriel de dimension 3 muni= $d ' u n e$ base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ 

X On appelle déterminant d'ordre 3 dans la base B l 'unique forme trilinéaire= alternée notée de ${ \bf \Phi } _ { B } : E ^ { 3 } \longrightarrow \mathbb { K }$ vérifiant $: \operatorname* { d e t } _ { B } ( e _ { 1 } , e _ { 2 } , e _ { 3 } ) = 1$ 

$\pmb { x } S i ,$ pour tout $j \in \{ 1 , 2 , 3 \}$ , les scalaires $a _ { 1 j } , a _ { 2 j } , a _ { 3 j }$ désignent les coordon nées du vecteur $\boldsymbol { c } _ { j }$ dans la base $_ B$ alors 

$$
\det _ {\mathcal {B}} (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) \stackrel {{d e f.}} {{=}} \sum_ {\sigma \in \mathfrak {S} _ {3}} \varepsilon (\sigma) a _ {\sigma (1), 1} a _ {\sigma (2), 2} a _ {\sigma (3), 3}.
$$

On a donc : 

$$
\begin{array}{r c l} \det _ {\mathcal {B}} (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \boldsymbol {c} _ {3}) & = & a _ {1 1} a _ {2 2} a _ {3 3} + a _ {2 1} a _ {3 2} a _ {1 3} + a _ {3 1} a _ {1 2} a _ {2 3} \\ & & - a _ {3 1} a _ {2 2} a _ {1 3} - a _ {2 1} a _ {1 2} a _ {3 3} - a _ {1 1} a _ {3 2} a _ {2 3} \end{array}
$$

et on note symboliquement : 

$$
\det _ {\mathcal {B}} (c _ {1}, c _ {2}, c _ {3}) \stackrel {{n o t.}} {{=}} \left| \begin{array}{c c c} c _ {1} & c _ {2} & c _ {3} \\ a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right| \begin{array}{c} e _ {1} \\ e _ {2} \\ e _ {3} \end{array} .
$$

Exemple Soit E un K-espace de dimension 3 muni de la base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ Les trois vecteurs $\pmb { c } _ { 1 } = \pmb { e } _ { 1 } - \pmb { e } _ { 3 } , \pmb { c } _ { 2 } = - \pmb { e } _ { 2 } + 2 \pmb { e } _ { 3 }$ et $\pmb { c } _ { 3 } = - \pmb { e } _ { 1 } + \pmb { e } _ { 2 }$ forment une famille libre car leur déterminant dans la base B est non nul : 

$$
\det _ {\mathcal {B}} (c _ {1}, c _ {2}, c _ {3}) \stackrel {{n o t.}} {{=}} \left| \begin{array}{r r r} 1 & 0 & - 1 \\ 0 & - 1 & 1 \\ - 1 & 2 & 0 \end{array} \right| = - 1.
$$

## Développement selon la règle de Sarrus

Pour se souvenir de la formule du déterminant d’ordre 3, on peut utiliser la disposition pratique suivante: 

$$
\left| \begin{array}{c c c c c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} & a _ {1 1} & a _ {1 2} & a _ {1 3} \\ \searrow & \nearrow & \nearrow & \nearrow & & \\ a _ {2 1} & a _ {2 2} & a _ {2 3} & a _ {2 1} & a _ {2 2} & a _ {2 3} \\ \nearrow & \nearrow & \nearrow & \searrow & & \\ a _ {3 1} & a _ {3 2} & a _ {3 3} & a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right|.
$$

Ainsi, dans l’expression de $\operatorname* { d e t } { \boldsymbol { B } } ( c _ { 1 } , c _ { 2 } , c _ { 3 } )$ , les trois premiers termes (ceux pré- cédés d’un signe +) se retrouvent grâce aux trois premières diagonales descendantes, et les trois derniers termes (ceux précédés d’un signe -) se retrouvent grâce aux trois premières diagonales montantes. En procédant ainsi, on dit que (4) l’on a developpé le déterminant d’ordre 3 selon la règle de Sarrus 

## Remarques

1. Les coordonnées par rapport à la base B de chacun des trois vecteurs $c _ { 1 } , c _ { 2 }$ et c3 peuvent être disposées soit en colonne, soit en ligne. Cela n’influe pas sur la valeur finale de detß $\left( { { c _ { 1 } } , { c _ { 2 } } , { c _ { 3 } } } \right)$ . En effet, on vérifie facilement l’égalité 

$$
\left| \begin{array}{c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right| = \left| \begin{array}{c c c} a _ {1 1} & a _ {2 1} & a _ {3 1} \\ a _ {1 2} & a _ {2 2} & a _ {3 2} \\ a _ {1 3} & a _ {2 3} & a _ {3 3} \end{array} \right|.
$$

2 . Un déterminant d'ordre 3 peut se décomposer en une combinaison linéaire de 3 déterminants d'ordre 2. Par exemple, 

$$
\begin{array}{r l} & {\left| \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right|} \\ & {= a _ {1 1} a _ {2 2} a _ {3 3} + a _ {2 1} a _ {3 2} a _ {1 3} + a _ {3 1} a _ {1 2} a _ {2 3} - a _ {3 1} a _ {2 2} a _ {1 3} - a _ {2 1} a _ {1 2} a _ {3 3} - a _ {1 1} a _ {3 2} a _ {2 3}} \\ & {= a _ {1 1} (a _ {2 2} a _ {3 3} - a _ {3 2} a _ {2 3}) - a _ {2 1} (a _ {1 2} a _ {3 3} - a _ {3 2} a _ {1 3}) + a _ {3 1} (a _ {1 2} a _ {2 3} - a _ {2 2} a _ {1 3})} \\ & {= a _ {1 1} \left| \begin{array}{l l} a _ {2 2} & a _ {2 3} \\ a _ {3 2} & a _ {3 3} \end{array} \right| - a _ {2 1} \left| \begin{array}{l l} a _ {1 2} & a _ {1 3} \\ a _ {3 2} & a _ {3 3} \end{array} \right| + a _ {3 1} \left| \begin{array}{l l} a _ {1 2} & a _ {1 3} \\ a _ {2 2} & a _ {2 3} \end{array} \right|.} \end{array}
$$

On dit que l 'on a développé le déterminant d'ordre 3 par rapport à sa première colonne. Nous reviendrons sur cette remarque au § 1 1 . 1 .5. 

## 11.1.4 Déterminant d'ordre n

Nous généralisons maintenant les notions de forme bilinéaire alternée et de forme trilinéaire alternée en introduisant celle de forme multilinéaire alternée 

DÉFINITION 11.5 Soient E un K-espace vectoriel et $n \in N$ , $n \geqslant 2$ .

✗ Une application $(c_{1}, c_{2}, \ldots, c_{n}) \in E^{n} \longmapsto \varphi(c_{1}, c_{2}, \ldots, c_{n}) \in \mathbb{K}$ est une forme n-linéaire si elle est linéaire en chacune de ses variables.

✗ Une forme n-linéaire $\varphi: E^{n} \longrightarrow K$ est dite alternée si $\varphi(c_{1}, c_{2}, \ldots, c_{n}) = 0$ dès que au moins deux des vecteurs $c_{1}, c_{2}, \ldots, c_{n}$ sont égaux. 

Commentons cette définition. 

- Dire qu'une application $\varphi$ de $E ^ { n }$ dans lK est n-linéaire signifie que pour tout entier $i \in \{ 1 , 2 , \ldots , n \}$ et pour tous vecteurs $c _ { j } , j \in \{ 1 , 2 , . \dots , n \} \setminus \{ i \}$ appartenant à E, l'application 

$$
\boldsymbol {c} _ {i} \in E \longrightarrow \varphi (\boldsymbol {c} _ {1}, \dots , \boldsymbol {c} _ {i - 1}, \boldsymbol {c} _ {i}, \boldsymbol {c} _ {i + 1}, \dots , \boldsymbol {c} _ {n}) \in \mathbb {K}
$$

est linéaire. 

- Lorsque l 'on permute les vecteurs $\displaystyle { \pmb { c } } _ { 1 } , \ldots , { \pmb { c } } _ { n } ,$ , la valeur de $\varphi ( \pmb { c } _ { 1 } , \ldots , \pmb { c } _ { n } )$ est inchangée à un signe multiplicatif près. On rappelle que toute permutation est décomposable d 'au moins une manière en un produit de transpositions (voir l'exercice $^ { 8 , }$ page 83). En notant ${ \mathfrak { S } } _ { n }$ l 'ensemble constitué de toutes les permutations de l'ensemble $\{ 1 , 2 , \ldots , n \}$ , on a : 

$$
\forall \sigma \in \mathfrak {S} _ {n} \quad \varphi \big (\boldsymbol {c} _ {\sigma (1)}, \boldsymbol {c} _ {\sigma (2)}, \dots , \boldsymbol {c} _ {\sigma (n)} \big) = \varepsilon (\sigma) \varphi (\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {n})
$$

où $\varepsilon ( \sigma )$ désigne la signature de la permutation $\sigma$ et vaut + 1 (respective ment - 1 ) lorsque $\sigma$ peut $\mathsf { s } ^ { \prime } \mathsf { e c r i r e }$ comme le produit d'un nombre pair (res<sup>p.</sup> impair) de transpositions. On rappelle que, par convention, la signature <sup>de</sup> la permutation identique est égal à 1 (voir page 5 1 ) . 

## Cas d'un espace vectoriel de dimension n

On suppose $n \geqslant 2 .$ Pou:r trouver une forme n-linéaire alterné $\varphi : E ^ { n } \longrightarrow \mathbb { K } .$ nous nous plaçons dans un espace= $E$ de dimension n que nous munissons d'une base $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ · L'expression de $\varphi$ s 'obtient alors en développant $\varphi ( \pmb { c } _ { 1 } , \pmb { c } _ { 2 } , \ldots , \pmb { c } _ { n } )$ où chacun des vecteurs $c _ { 1 } , c _ { 2 } , \ldots , c _ { n }$ est décomposé dans la base B comme suit 

$$
\boldsymbol {c} _ {1} = \sum_ {i _ {1} = 1} ^ {n} a _ {i _ {1}, 1} \boldsymbol {e} _ {i _ {1}}, \quad \boldsymbol {c} _ {2} = \sum_ {i _ {2} = 1} ^ {n} a _ {i _ {2}, 2} \boldsymbol {e} _ {i _ {2}}, \quad \dots , \quad \boldsymbol {c} _ {n} = \sum_ {i _ {n} = 1} ^ {n} a _ {i _ {n}, n} \boldsymbol {e} _ {i _ {n}}.
$$

On a donc, puisque $\varphi$ est une forme n-linéaire, 

$$
\begin{array}{l l l} \varphi (c _ {1}, c _ {2}, \ldots , c _ {n}) & = & \varphi \Big (\sum_ {i _ {1} = 1} ^ {n} a _ {i _ {1}, 1} e _ {i _ {1}}, \sum_ {i _ {2} = 1} ^ {n} a _ {i _ {2}, 2} e _ {i _ {2}}, \ldots , \sum_ {i _ {n} = 1} ^ {n} a _ {i _ {n}, n} e _ {i _ {n}} \Big) \\ & = & \sum_ {i _ {1} = 1} ^ {n} \sum_ {i _ {2} = 1} ^ {n} \ldots \sum_ {i _ {n} = 1} ^ {n} \Big \{a _ {i _ {1}, 1} a _ {i _ {2}, 2} \ldots a _ {i _ {n}, n}   \varphi \big (e _ {i _ {1}}, e _ {i _ {2}}, \ldots , e _ {i _ {n}} \big) \Big \}. \end{array}
$$

Or, $\varphi$ est aussi alternée. Ainsi, parmi les termes présents dans la somme (il en= a $n ^ { n } )$ , tous sont nuls sauf ceux pour lesquels $\{ i _ { 1 } , i _ { 2 } , . . . , i _ { n } \} = \sigma \big ( \{ 1 , 2 , . . . , n \} \big )$ avec O" une permutation de l'ensemble { 1 , 2 , . . . , n} (c'est-à-direy $\sigma \in \mathfrak { S } _ { n } )$ · Rappelons qu'il a n ! permutations de l'ensemble $\{ 1 , 2 , \ldots , n \}$ . Par conséquent 

$$
\varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {n}\right) = \sum_ {\sigma \in \mathfrak {S} _ {n}} \left\{a _ {\sigma (1), 1} a _ {\sigma (2), 2} \dots a _ {\sigma (n), n} \varphi \left(\boldsymbol {e} _ {\sigma (1)}, \boldsymbol {e} _ {\sigma (2)}, \dots , \boldsymbol {e} _ {\sigma (n)}\right) \right\}.
$$

Par commodité, nous utilisons la notation indicielle suivante : 

$$
\prod_ {i = 1} ^ {n} a _ {\sigma (i), i} = a _ {\sigma (1), 1} \times a _ {\sigma (2), 2} \times \ldots \times a _ {\sigma (n), n}.
$$

De plus, puisque $\varphi ( e _ { \sigma ( 1 ) } , \ldots , e _ { \sigma ( n ) } ) = \varepsilon ( \sigma ) \varphi ( e _ { 1 } , \ldots , e _ { n } )$ pour tout $\sigma \in { \mathfrak { S } } _ { n }$ 

$$
\varphi \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {n}\right) = \left[ \sum_ {\sigma \in \mathfrak {S} _ {n}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i}\right) \right] \varphi \left(\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \dots , \boldsymbol {e} _ {n}\right).\tag{9}
$$

Afin d'alléger les notations, on note parfois= $\varphi ( \pmb { c } _ { 1 } , \dots , \pmb { c } _ { n } )$ sous la forme $\varphi ( \mathcal { F } )$ où $\mathcal { F }$ est la famille définie par ${ \mathcal { F } } = \left( { \mathfrak { c } } _ { 1 } , \ldots , { \mathfrak { c } } _ { n } \right)$ · Ainsi, l'égalité (9) donnée ci-dessus s'écrit : 

$$
\varphi (\mathcal {F}) = \left[ \sum_ {\sigma \in \mathfrak {S} _ {n}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i}\right) \right] \varphi (\mathcal {B}).\tag{10}
$$

Une forme n-linéaire alternéen, $\varphi : E ^ { n } \longrightarrow \mathbb { K }$ où $E$ est un OC-espace de dimension $n ,$ est par conséquent entièrement déterminée par son action sur une base de E. La <sub>définition</sub> <sub>suivante</sub> <sub>a</sub> <sub>alors</sub> <sub>un</sub> <sub>sens .</sub> 

DÉFINITION 1 1.6 Soit E un OC- espace vectoriel de dimension $n \geqslant 2$ muni d 'une base $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ 

)< On appelle déterminant d'ordre n dans la base B l 'unique forme $n { - } l i n e a i r e$ alternée notée detB : $E ^ { n } \longrightarrow \mathbb { K } \ u \mathit { v e r i f a n t } : \operatorname* { d e t } _ { \mathit { B } } ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } ) = 1$ 

)<Si, pour tout $j \in \{ 1 , 2 , \ldots , n \}$ , les scalaires $a _ { 1 j } , a _ { 2 j } , . . . , a _ { n j }$ désignent les coordonnées du vecteur $\mathbf { \boldsymbol { c } } _ { j }$ dans la base $_ B$ alors 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {n}\right) \stackrel {{d e f.}} {{=}} \sum_ {\sigma \in \mathfrak {S} _ {n}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i}\right)
$$

où ${ \mathfrak { S } } _ { n }$ désigne l 'ensemble des permutations de $\{ 1 , 2 , \ldots , n \}$ 

On note symboliquement : 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}, \dots , \boldsymbol {c} _ {n}\right) \stackrel {{n o t.}} {{=}} \left| \begin{array}{c c c c c} \boldsymbol {c} _ {1} & \boldsymbol {c} _ {2} & & \boldsymbol {c} _ {n} \\ a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & & a _ {2 n} \\ \vdots & \vdots & \ddots & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right| \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \vdots \\ \boldsymbol {e} _ {n} \end{array} .
$$

Il est évident que la formule donnant l'expression d'un déterminant d'ordre n généralise celle $\mathrm { d } ^ { \prime } \mathtt { u n }$ <sub>déterminant</sub> <sub>d'ordre</sub> <sub>3</sub> <sub>(voir</sub> <sub>la</sub> <sub>définition</sub> <sub>1 1 .4,</sub> <sub>page</sub> 498). On retrouve aussi l'expression d'un déterminant d 'ordre 2. Vérifions-le. D'aprè la définition 1 1 . 6, on a : 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}\right) = \sum_ {\sigma \in \mathfrak {S} _ {2}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {2} a _ {\sigma (i), i}\right).
$$

On $\iota : { \mathfrak { S } } _ { 2 } = \{ \sigma _ { 1 } , \sigma _ { 2 } \}$ avec $\sigma _ { 1 } = { \left[ \begin{array} { l l } { 1 } & { 2 } \\ { 1 } & { 2 } \end{array} \right] } { \mathrm { ~ e t ~ } } \sigma _ { 2 } = { \left[ \begin{array} { l l } { 1 } & { 2 } \\ { 2 } & { 1 } \end{array} \right] }$ . Ainsi , 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}\right) = \varepsilon \left(\sigma_ {1}\right) a _ {\sigma_ {1} (1), 1} a _ {\sigma_ {1} (2), 2} + \varepsilon \left(\sigma_ {2}\right) a _ {\sigma_ {2} (1), 1} a _ {\sigma_ {2} (2), 2}.
$$

$\mathrm { O r } , a _ { \sigma _ { 1 } ( 1 ) , 1 } = a _ { 1 1 }$ et $a _ { \sigma _ { 1 } ( 2 ) , 2 } = a _ { 2 2 }$ car $\sigma _ { 1 } ( 1 ) = 1$ et $\sigma _ { 1 } ( 2 ) = 2$ . On a aussi $a _ { \sigma _ { 2 } ( 1 ) , 1 } = a _ { 2 1 }$ et $a _ { \sigma _ { 2 } ( 2 ) , 2 } = a _ { 1 2 }$ car $\sigma _ { 2 } ( 1 ) = 2$ et $\sigma _ { 2 } ( 2 ) = 1$ . De plus , $\varepsilon ( \sigma _ { 1 } ) = 1$ et $\varepsilon ( \sigma _ { 2 } ) = - 1$ . Finalement , 

$$
\det _ {\mathcal {B}} \left(\boldsymbol {c} _ {1}, \boldsymbol {c} _ {2}\right) = a _ {1 1} a _ {2 2} - a _ {2 1} a _ {1 2}.
$$

On a ainsi retrouvé l 'expression d'un déterminant d'ordre 2 (voir la définition 1 1 . 2 ) . 

En pratique, la formule du déterminant d'ordre n donnée dans la définition 11.6 est rarement utilisée. On lui préfère la formule de récurrence (sur l'ordre) don née au paragraphe 1 1 . 1 .5 . 

## Notations

Soit $n \geqslant 2 .$ Pour toute famille ${ \mathcal { F } } = \left( { \mathfrak { c } } _ { 1 } , \ldots , { \mathfrak { c } } _ { n } \right)$ de vecteurs de $E ,$ on note parfois de $\mathrm { t } _ { B } ( \pmb { c } _ { 1 } , \ldots , \pmb { c } _ { n } )$ sous la forme det $\scriptstyle { \mathfrak { s } } ( { \mathcal { F } } )$ . En particulier , l'égalité 

$$
\det _ {\mathcal {B}} (e _ {1}, e _ {2}, \dots , e _ {n}) = 1
$$

s'écrit aussi : $\operatorname* { d e t } s ( B ) = 1$ 

## Remarques

1. D'après la définition de la forme <lets $E ^ { n } \longrightarrow \mathbb { K }$ , <sub>l ' égalité</sub> <sub>( 1 0 )</sub> <sub>s'écrit</sub> maintenant sous la forme suivante : 

$$
\varphi (\mathcal {F}) = \det _ {\mathcal {B}} (\mathcal {F}) \times \varphi (\mathcal {B})\tag{11}
$$

où $\mathcal { F }$ désigne une famille d e n vecteurs d e $E$ e t o ù $\varphi : E ^ { n } \longrightarrow \mathbb { K }$ désigne une forme n-linéaire alternée (quelconque) . En particulier, puisque la forme <lets est elle-même n-linéaire alternée, elle vérifie aussi l 'égalité ( 1 1 ) et , dans ce cas , <sub>cette</sub> <sub>dernière</sub> <sub>est</sub> <sub>triviale.</sub> <sub>(</sub><sup>s</sup>) <sub>On</sub> <sub>peut</sub> <sub>aussi</sub> <sub>considérer</sub> <sub>comme</sub> <sub>forme</sub> <sub>n-linéaire</sub> alternée, le déterminant dans n'importe quelle autre base C de E. Ainsi, pour toute famille $\mathcal { F }$ de n vecteurs de $E$ 

$$
\det _ {\mathcal {C}} (\mathcal {F}) = \det _ {\mathcal {B}} (\mathcal {F}) \times \det _ {\mathcal {C}} (\mathcal {B})\tag{12}
$$

ou encore, en inversant les rôles des deux bases $_ B$ et $c _ { i }$ , 

$$
\det _ {\mathcal {B}} (\mathcal {F}) = \det _ {\mathcal {C}} (\mathcal {F}) \times \det _ {\mathcal {B}} (\mathcal {C}).\tag{13}
$$

Cette dernière égalité nous sera utile pour démontrer la première propriété de la proposition 1 1 . 3 . En particulier , en choisissant $\mathcal { F }$ égale à C dans ( 12) , ou encore $\mathcal { F }$ égale à B dans ( 1 3) , on obtient : 

$$
1 = \det _ {\mathcal {B}} (\mathcal {C}) \times \det _ {\mathcal {C}} (\mathcal {B})
$$

car $\begin{array} { r } { \operatorname* { d e t } c ( \mathcal { C } ) = 1 = \operatorname* { d e t } { } _ { \mathcal { B } } ( \mathcal { B } ) } \end{array}$ . Nous utiliserons ce résultat dans la démonstration de la proposition 1 1 . 1 . 

L'intérêt de disposer d'une forme n-linéaire alternée devient évident au vu de la proposition suivante . 

PROPOSITION 1 1 . 1 Soient E un OC-espace vectoriel de dimension $\textit { n } \geqslant \textit { 2 }$ muni d 'une base B et $v _ { 1 } , v _ { 2 } , \ldots , v _ { n }$ des vecteurs de E. Une condition né- cessaire et sufisante pour que $\pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \ldots , \pmb { v } _ { n }$ forment une base de E est que dets $\left( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \ldots , \pmb { v } _ { n } \right) \neq 0$ 

$$
\det _ {\mathcal {B}} (\mathcal {F}) = \det _ {\mathcal {B}} (\mathcal {F}) \times \det _ {\mathcal {B}} (\mathcal {B}),
$$

Démonstration Notons $\mathcal { F } = ( \pmb { v } _ { 1 } , \pmb { v } _ { 2 } , \dots , \pmb { v } _ { n } )$ 

$\trianglerighteq$ Montrons que si $\operatorname* { d e t } _ { B } ( \mathcal { F } ) \neq 0$ alors $\mathcal { F }$ est libre (elle constituera alors un<sub>e</sub> base de E puisque card $( \mathcal { F } ) = \dim _ { \mathbb { K } } ( E ) )$ . Utilisons un raisonnement par contraposée. Supposons la famille $\mathcal { F }$ liée et montrons que $\operatorname* { d e t } _ { B } ( \mathcal { F } ) = 0 . \mathrm { ~ D ~ }$ 'après la proposition 8. 6 (voir page 33 1 ) , puisque $\mathcal { F }$ est liée, un de ses vecteurs $\mathbf { s } ^ { \prime } \mathrm { e c r i t }$ comme une combinaison linéaire des autres vecteurs. Il existe ainsi un entier <sub>i</sub> appartenant à $\{ 1 , 2 , \ldots , n \}$ tel que 

$$
\boldsymbol {v} _ {i} = \sum_ {j = 1, j \neq i} ^ {n} \beta_ {j} \boldsymbol {v} _ {j}
$$

où $\beta _ { j } \in \mathbb { K }$ pour tout $j \in \left\{ 1 , 2 , \ldots , n \right\} \setminus \left\{ i \right\}$ . On en déduit : 

$$
\det _ {\mathcal {B}} (\mathcal {F}) = \det _ {\mathcal {B}} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {i - 1}, \sum_ {j = 1, j \neq i} ^ {n} \beta_ {j} \boldsymbol {v} _ {j}, \boldsymbol {v} _ {i + 1}, \dots , \boldsymbol {v} _ {n}\right)
$$

ou encore, utilisant la linéarité de la forme detB par rapport à sa i-ième variable, 

$$
\det _ {\mathcal {B}} (\mathcal {F}) = \sum_ {j = 1, j \neq i} ^ {n} \beta_ {j} \det _ {\mathcal {B}} \left(\boldsymbol {v} _ {1}, \dots , \boldsymbol {v} _ {i - 1}, \boldsymbol {v} _ {j}, \boldsymbol {v} _ {i + 1}, \dots , \boldsymbol {v} _ {n}\right).
$$

Il apparaît ainsi $n - 1$ déterminants dans la somme de droite. Pour chacun $\vec { \mathrm { d } } { \ ' } \mathrm { e u x } ,$ le vecteur $\boldsymbol { v } _ { j } \mathrm { ~ } \boldsymbol { y }$ est répété deux fois . Puisque la forme $\mathtt { d e t } _ { B }$ est alternée, chacun de ces $n - 1$ déterminants est nul et on en déduit que $\operatorname* { d e t } { } _ { B } \left( \mathcal { F } \right)$ est nul. 

� Montrons maintenant la réciproque. Supposons la famille F libre et montrons que $\begin{array} { r } { \operatorname* { d e t } _ { B } ( \mathcal { F } ) \neq 0 . } \end{array}$ . Puisque $\mathcal { F }$ est libre et puisque son cardinal est égal à la dimension de $E , \mathrm { ~ c ~ } ^ { \ast }$ est donc une base de E. Notons-la désormais C. On peut ainsi définir l'unique forme n-linéaire alternée notée detc : $E ^ { n } \longrightarrow \mathbb { K }$ vérifiant $\mathtt { d e t } _ { \mathcal { C } } ( \mathcal { C } ) = 1$ . La relation suivante (nous l'avons établie plus haut) : 

$$
1 = \det _ {\mathcal {B}} (\mathcal {C}) \times \det _ {\mathcal {C}} (\mathcal {B})
$$

permet de conclure directement car il est clair que $\tt d e t  _ { B } ( \boldsymbol { \mathcal { C } } )$ ne peut être nul. D 

## Déterminant d'une matrice carrée

En s'inspirant de la formule donnée dans la définition 1 1 .6 , on peut définir le déterminant d'une matrice carrée indépendamment de tout contexte vectoriel. 

DÉFINITION 1 1 . 7 Soit $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ une matrice carrée d 'ordre $n \geqslant 2$ à coeficients dans !K. On appelle déterminant de A et on note det (A) , le scalaire 

$$
\det (\mathrm{A}) \stackrel {d \acute {e} f.} {=} \sum_ {\sigma \in \mathfrak {S} _ {n}} \Bigl (\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i} \Bigr).
$$

déf. Par convention, si n = 1 , c 'est-à- dire si $\mathbf { A } = \left( a _ { 1 1 } \right)$ , alors det(A) dfj-au. 

La notion de déterminant est dépourvue de sens pour des matrices rectangu <sub>l</sub>aires et non carrées. Il ne faut pas faire l'amalgame avec le rang d 'une matrice qui , lui, est défini pour n'importe quel type de matrice (qu 'elle soit rectan-= gulaire ou carrée) . Le déterminant de la matrice $\mathrm { ~ \bf ~ A ~ } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est aussi noté 

$$
\left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n n} \end{array} \right|.
$$

Donnons à présent une interprétation vectorielle au déterminant d'une matrice A d'ordre $^ { n . }$ Considérons un OC-espace vectoriel E de dimension. . . , Cn $n ,$ muni d'une base $_ B$ et désignons par $c _ { 1 } , \ldots , c _ { n }$ les vecteurs de E dont les coordonnées par rapport à B correspondent aux colonnes $\mathrm { C } _ { 1 } , \ldots , \mathrm { C } _ { n }$ de A. Le déterminant de. . . , Cn A s'interprète alors comme le déterminant des vecteurs $\mathbf { c } _ { 1 } , \ldots , \mathbf { c } _ { n }$ de $E$ par rapport à la base $_ B$ : 

$$
\det (\mathbf {A}) = \det _ {\mathcal {B}} (\pmb {c} _ {1}, \dots , \pmb {c} _ {n})
$$

et on écrit parfois 

$$
\det (\mathrm{A}) = \det (\mathrm{C} _ {1}, \dots , \mathrm{C} _ {n}).
$$

C'est l'écriture que nous avions utilisée au paragraphe 1 1 . 1 . 1 . 

Remarque Il est clair que $\operatorname* { d e t } s ( B ) = 1$ pour toute base B d'un OC-espace vectoriel $E$ de dimension $n \geqslant 2$ . On en déduit que 

$$
\det (\mathrm{I} _ {n}) = 1
$$

pour tout entier $n \geqslant 2$ . Cette égalité est vraie aussi lorsque $n = 1$ 

La caractérisation suivante est très utile en pratique 

P ROPOSITION 1 1 . 2 Pour qu 'une matrice carrée soit inversible il faut et il sufit que son déterminant soit non nul. En d 'autres termes, pour toute ma trice carrée A d 'ordre n sur OC, 

$$
\mathrm{A} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \Longleftrightarrow \quad \det (\mathrm{A}) \neq 0.
$$

Démonstration L'inversibilité de la matrice A carrée d'ordre n équivaut à l'indépendance linéaire de ses n vecteurs colonnes, qui équivaut à son tour à det $( \mathrm { A } ) \neq 0$ D 

PROPOSITION 1 1 . 3 Pour tous A, $\mathbf { B } \in \mathrm { M } _ { n } ( \mathbb { K } )$ , on a : 

$$
\det (\mathrm{A} \times \mathrm{B}) = \det (\mathrm{A}) \times \det (\mathrm{B}).
$$

En particulier, si A est inversible alors det $( \mathbf { A } ^ { - 1 } ) = { \frac { 1 } { \operatorname* { d e t } ( \mathbf { A } ) } }$ 

Démonstration ['. C'est immédiat lorsque $n = 1$ . Supposons $n \geqslant 2 .$ La dé- monstration s 'efectue en considérant séparément les cas où A est inversib<sub>le</sub> et où A n 'est pas inversible. Supposons dans un premier temps A inversible La matrice A s'interprète alors comme une matrice de passage d 'une base B d'un OC-espace vectoriel E de dimension n à une base $\mathcal { C }$ du même espace. Cela signifie que sa j-ième colonne est formée des coordonnées dans la base B du j-ième vecteur de la base C . On a ainsi : 

$$
\det (\mathrm{A}) = \det _ {\mathcal {B}} (\mathcal {C}).\tag{14}
$$

Soient $\mathrm { C } _ { 1 } ^ { \prime } , \mathrm { C } _ { 2 } ^ { \prime } , \ldots , \mathrm { C } _ { n } ^ { \prime }$ les colonnes de la matrice B et $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { n }$ celles de la matrice-produit $\mathbf A \times \mathbf B$ : 

$$
\mathrm{B} = \left( \begin{array}{c c c c} | & | & & | \\ \mathrm{C} _ {1} ^ {\prime} & \mathrm{C} _ {2} ^ {\prime} & & \mathrm{C} _ {n} ^ {\prime} \\ | & | & & | \end{array} \right), \qquad \mathrm{A} \times \mathrm{B} = \left( \begin{array}{c c c c} | & | & & | \\ \mathrm{C} _ {1} & \mathrm{C} _ {2} & & \mathrm{C} _ {n} \\ | & | & & | \end{array} \right).
$$

Désignons par $\mathcal { F }$ la famille constituée des vecteurs de E dont les coordonnées par rapport à c correspondent à $\mathrm { C } _ { 1 } ^ { \prime } , \ldots , \mathrm { C } _ { n } ^ { \prime }$ , autrement dit telle que 

$$
\det (\mathrm{B}) = \det _ {\mathcal {C}} (\mathcal {F}).\tag{15}
$$

On vérifie sans peine que l'on a : 

$$
\mathrm{A} \times \mathrm{B} = \mathrm{A} \times \left( \begin{array}{c c c c} | & | & & | \\ \mathrm{C} _ {1} ^ {\prime} & \mathrm{C} _ {2} ^ {\prime} & & \mathrm{C} _ {n} ^ {\prime} \\ | & | & & | \end{array} \right) = \left( \begin{array}{c c c c} | & | & & | \\ \mathrm{AC} _ {1} ^ {\prime} & \mathrm{AC} _ {2} ^ {\prime} & \dots & \mathrm{AC} _ {n} ^ {\prime} \\ | & | & & | \end{array} \right).
$$

On en déduit que $\mathrm { C } _ { j } = \mathrm { A C } _ { j } ^ { \prime }$ pour tout $j \in \{ 1 , \ldots , n \}$ , ce qui montre, puisqu A est la matrice de passage de B à C , que les colonnes de la matrice-produit $\mathbf A \times \mathbf B$ contiennent les coordonnées des vecteurs de la famille $\mathcal { F }$ par rapport à la base B. On a donc : 

$$
\det (\mathrm{A} \times \mathrm{B}) = \det _ {\mathcal {B}} (\mathcal {F}).\tag{16}
$$

Or, nous avons vu que l'on pouvait écrire (voir page 503) : 

$$
\det _ {\mathcal {B}} (\mathcal {F}) = \det _ {\mathcal {C}} (\mathcal {F}) \times \det _ {\mathcal {B}} (\mathcal {C}).
$$

Ainsi , en tenant compte des égalités (14) , ( 1 5 ) et ( 1 6) , on en déduit : 

$$
\det (\mathrm{A} \times \mathrm{B}) = \det (\mathrm{B}) \times \det (\mathrm{A}).
$$

Le cas où A n 'est pas inversible est immédiat . On a $\begin{array} { r } { \operatorname* { d e t } ( \mathbf { A } ) = 0 } \end{array}$ (d'après la proposition 1 1 .2) et la matrice-produit $\mathbf { A } \times \mathbf { B }$ est nécessairement non inversible car , sinon , il existerait une matrice C telle que $( \mathrm { A B } ) \mathrm { C } = \mathrm { I } _ { n }$ , ou encore, pa associativité du produit matriciel, telle que $\operatorname { A } ( \operatorname { B C } ) = \operatorname { I } _ { n }$ et A serait inversible. On a donc det $( \mathbf { A } \times \mathbf { B } ) = 0$ et l'égalité det $( \mathbf { A } \times \mathbf { B } ) = \det ( \mathbf { B } ) \times \det ( \mathbf { A } )$ est satisfaite 

['. Montrons à présent que det $( \mathrm { A } ^ { - 1 } ) = 1 / \operatorname* { d e t } ( \mathrm { A } )$ lorsque A est inversible. Supposons donc A inversible. En prenant la matrice B égale à $\mathsf { A } ^ { - 1 }$ (qui existe puisque A est inversible) et en utilisant le fait que det $\left( \operatorname { I } _ { n } \right) = 1$ pour tout $n \in \mathbb { N }$ tel que $n \geqslant 2$ , on obtient : 

$$
1 = \det (A) \times \det (A ^ {- 1}).
$$

On en déduit d'une part que les deux scalaires det (A) et det $( \mathsf { A } ^ { - 1 } )$ sont non <sub>n</sub>uls puisque leur produit est non nul, et d'autre part que 

$$
\det (\mathrm{A} ^ {- 1}) = 1 / \det (\mathrm{A}),
$$

<sub>ce</sub> qui termine la démonstration. 

D 

## Remarques

1. Puisque le produit est commutatif dans $\mathbb { K } ,$ on déduit de la proposition 1 1 .3 que, pour tous $\mathbf { A } , \mathbf { B } \in \mathrm { M } _ { n } ( \mathbb { K } )$ 

$$
\det (\mathrm{A} \times \mathrm{B}) = \det (\mathrm{B} \times \mathrm{A}).
$$

Soient A et B deux matrices de $\mathrm { M } _ { n } ( \mathbb { K } )$ avec $n \geqslant 2$ . Si A et B sont semblables alors leurs déterminants ont la même valeur. En efet , supposer A et B semblables signifie qu'il existe une matrice inversible P, d'ordre n et à coeficients dans OC, telle que $\mathrm { B } = \mathrm { P } ^ { - 1 } \mathrm { A P }$ et on en déduit 

$$
\det (B) = \det (P ^ {- 1} A P) = \det (P ^ {- 1}) \times \det (A) \times \det (P) = \det (A)
$$

car $\operatorname* { d e t } ( \mathrm { P } ^ { - 1 } ) = 1 / \mathrm { d e t } ( \mathrm { P } )$ . Par conséquent , si $E$ est un OC-espace vectoriel de dimension n muni d'une base B et $f$ un endomorphisme de E alorsGJ $\operatorname* { d e t } { } _ { B } ( f ( B ) )$ (6) ne dépend pas de la base B choisie. 

$$
\text { PROPOSITION   11.4   Pour   tout   } A \in M _ {n} (\mathbb {K}), \det (A) = \det (A ^ {T}).
$$

Démonstration C'est immédiat lorsque $n = 1$ . Supposons $n \geqslant 2$ . Rappelons que si $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ alors $\mathsf { A } ^ { T } = ( a _ { i j } ^ { \prime } ) _ { 1 \leqslant i , j \leqslant n }$ avec $a _ { i j } ^ { \prime } = a _ { j i } , 1 \leqslant i , j \leqslant n .$ On doit montrer que det $( \mathbf { A } ) = \det ( \mathbf { A } ^ { T } )$ , c 'est-à-dire : 

$$
\sum_ {\sigma \in \mathfrak {S} _ {n}} \Bigl (\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i} \Bigr) = \sum_ {\sigma \in \mathfrak {S} _ {n}} \Bigl (\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {i, \sigma (i)} \Bigr).\tag{17}
$$

Soit $\sigma \in { \mathfrak { S } } _ { n }$ . En posant $j = \sigma ( i )$ , <sub>soit</sub> $i = \sigma ^ { - 1 } ( j )$ on a : 

$$
\prod_ {i = 1} ^ {n} a _ {\sigma (i), i} = \prod_ {j = 1} ^ {n} a _ {j, \sigma^ {- 1} (j)}.\tag{18}
$$

Un tel changement d'indice revient en fait à réordonner le produit des scalaire<sub>s</sub> $a _ { \sigma ( 1 ) , 1 } , a _ { \sigma ( 2 ) , 2 } , . . . , a _ { \sigma ( n ) , n }$ mutation $\sigma$ et celle de sa réciproque, la permutation $\sigma ^ { - 1 }$ , sont identiques <sub>.</sub> En <sub>multipliant</sub> <sub>le</sub> <sub>terme</sub> <sub>de</sub> <sub>gauche</sub> <sub>dans</sub> ( 1 8) <sub>par</sub> $\varepsilon ( \sigma )$ et celui de droite par $\varepsilon ( \sigma ^ { - 1 } )$ on obtient : 

$$
\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i} = \varepsilon (\sigma^ {- 1}) \prod_ {j = 1} ^ {n} a _ {j, \sigma^ {- 1} (j)}.\tag{19}
$$

Il revient au même de sommer le terme de gauche dans <sup>(19)</sup> par rapport à $\sigma \in \mathfrak { S } _ { n }$ que de sommer le terme de droite de (19) par rapport à $\sigma ^ { - 1 } \in \mathfrak { S } _ { n }$ Ainsi, 

$$
\sum_ {\sigma \in \mathfrak {S} _ {n}} \Bigl (\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {\sigma (i), i} \Bigr) = \sum_ {\sigma^ {- 1} \in \mathfrak {S} _ {n}} \Bigl (\varepsilon (\sigma^ {- 1}) \prod_ {j = 1} ^ {n} a _ {j, \sigma^ {- 1} (j)} \Bigr).\tag{20}
$$

On reconnaît à gauche dans l'égalité (20) , l'expression du déterminant de A. Intéressons-nous à celle de droite. On a : 

$$
\sum_ {\sigma^ {- 1} \in \mathfrak {S} _ {n}} \Big (\varepsilon (\sigma^ {- 1}) \prod_ {j = 1} ^ {n} a _ {j, \sigma^ {- 1} (j)} \Big) = \sum_ {\sigma \in \mathfrak {S} _ {n}} \Big (\varepsilon (\sigma) \prod_ {i = 1} ^ {n} a _ {i, \sigma (i)} \Big)\tag{21}
$$

où on a remplacé $\sigma ^ { - 1 }$ par $\sigma$ (<sub>puisque</sub> <sub>l'indice</sub> <sub>de</sub> <sub>sommation</sub> <sub>est</sub> <sub>muet</sub>) <sub>et</sub> <sub>j</sub> <sub>par i</sub> (<sub>puisque</sub> <sub>l'indice</sub> <sub>de</sub> <sub>produit</sub> <sub>est</sub> <sub>aussi</sub> <sub>muet</sub>) <sub>.</sub> <sub>On</sub> <sub>reconnaît</sub> <sub>cette</sub> <sub>fois-ci</sub> <sub>à</sub> <sub>droite</sub> <sub>dans</sub> <sub>l 'égalité</sub> (2 1 ) <sub>l'expression</sub> <sub>du</sub> <sub>déterminant</sub> <sub>de</sub> $\mathsf { A } ^ { T }$ <sub>.</sub> <sub>En</sub> <sub>regroupant</sub> (20) <sub>et</sub> ( 2 1 ) , on obtient finalement ( 1 7) , c'est-à-dire $\mathrm { d e t } ( \mathbf { A } ) = \mathrm { d e t } ( \mathbf { A } ^ { T } )$ D 

Remarque Soit $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { K } )$ . Rappelons que les colonnes de la matrice $\mathsf { A } ^ { T }$ correspondent aux lignes de la matrice A. Puisque le déterminant de A et celui de sa matrice transposée, la matrice $\mathsf { A } ^ { T }$ , sont égaux, le déterminant de A s'obtient aussi en calculant le déterminant de ses lignes $\mathrm { L } _ { 1 } , \mathrm { L } _ { 2 } , \ldots , \mathrm { L } _ { n }$ et on écrit : 

$$
\det (\mathrm{A}) = \det (\mathrm{L} _ {1}, \mathrm{L} _ {2}, \dots , \mathrm{L} _ {n}).
$$

## 11.l.5 Développement d'un déterminant suivant une colonne ou une ligne

Soient A une matrice carrée d’ordre $n \geqslant 2$ et $i , j$ deux éléments de $\{ 1 , 2 , \ldots , n \}$ On note $\Delta _ { i , j }$ le déterminant de la matrice carrée d'ordre $n - 1$ obtenue en supprimant dans A la i-ième ligne et la j-ième colonne. Par exemple, si 

$$
\mathrm{A} = \left( \begin{array}{c c c} 2 & 0 & 0 \\ 5 & - 1 & 2 \\ 3 & 0 & 1 \end{array} \right)
$$

alors 

$$
\Delta_ {1, 2} = \left| \begin{array}{l l} 5 & 2 \\ 3 & 1 \end{array} \right|, \quad \Delta_ {2, 2} = \left| \begin{array}{l l} 2 & 0 \\ 3 & 1 \end{array} \right|, \quad \Delta_ {3, 2} = \left| \begin{array}{l l} 2 & 0 \\ 5 & 2 \end{array} \right|.
$$

Soient $\mathrm { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ une matrice carrée d’ordre $n \geqslant 2$ . Son déterminant est donné par 

$$
\det (\mathrm{A}) = \sum_ {i = 1} ^ {n} \left(a _ {i j} (- 1) ^ {i + j} \Delta_ {i j}\right)
$$

où l'indice $j$ prend une valeur quelconque entre 1 et n. On dit que l’on a développé le déterminant suivant la j-ième colonne. Afin d’alléger l’exposé, nous décidons de ne pas démontrer ce résultat.(⁸) Pour tous $i , j \in \{ 1 , 2 , . . . , n \}$ $\Delta _ { i j }$ mineur de $a _ { i j }$ dans A et le produit $( - 1 ) ^ { i + j } \Delta _ { i j }$ s’appelle le cofacteur de $a _ { i j }$ dans 

Ainsi, un déterminant d’ordre n se décompose en une combinaison linéaire de n déterminants d’ordre $n - 1$ , ces derniers se décomposant chacun en une combinaison linéaire de $n - 1$ déterminants d’ordre $n - 2 ,$ et ainsi de suite jusqu'à s’être ramené à l’ordre 3. À ce niveau-là, on a le choix entre 

– calculer directement chacun des déterminants d’ordre 3 en utilisant la règle de Sarrus, ( 9 ), 

- ou développer chacun des déterminants d’ordre 3 par rapport à une ligne ou à une colonne pour faire apparaître une combinaison linéaire de déterminants d’ordre 2. 

Nous insistons sur le fait que le calcul d’un déterminant est indépendant du choix de la colonne par rapport à laquelle on effectue le développement. Ainsi. on développera de préférence par rapport à la colonne comportant le moins de termes non nuls. Par exemple, en utilisant un développement par rapport à la première colonne $( j = 1 )$ 

$$
\left| \begin{array}{ccc} 2 ^ {(+)} & 0 & 0 \\ 5 ^ {(-)} & - 1 & 2 \\ 3 ^ {(+)} & 0 & 1 \end{array} \right| = 2 \underbrace {\left| \begin{array}{cc} - 1 & 2 \\ 0 & 1 \end{array} \right|} _ {= \Delta_ {1, 1}} - 5 \underbrace {\left| \begin{array}{cc} 0 & 0 \\ 0 & 1 \end{array} \right|} _ {= \Delta_ {2, 1}} + 3 \underbrace {\left| \begin{array}{cc} 0 & 0 \\ - 1 & 2 \end{array} \right|} _ {= \Delta_ {3, 1}} = - 2
$$

car $\Delta _ { 1 , 1 } = ( - 1 ) \times 1 - 0 \times 2 = - 1$ et ${ \Delta } _ { 2 , 1 } = { \Delta } _ { 3 , 1 } = 0$ . Il est à noter la présence symbolique du signe de $( - 1 ) ^ { i + j }$ (où i est l’indice de la ligne et j celui de la colonne correspondant au coefficient considéré) en exposant de chacun des termes de la j-ième colonne par rapport à laquelle on choisit de développer Cela aide à ne pas les oublier lorsque l’on développe! On peut aussi (ce qui est préférable) choisir de développer par rapport à la deuxième colonne $( j = 2 )$ 

$$
\left| \begin{array}{c c c} 2 & 0 ^ {(-)} & 0 \\ 5 & - 1 ^ {(+)} & 2 \\ 3 & 0 ^ {(-)} & 1 \end{array} \right| = - \underbrace {\left| \begin{array}{c c} 2 & 0 \\ 3 & 1 \end{array} \right|} _ {= \Delta_ {2, 2}} = - 2
$$

car $\Delta _ { 2 , 2 } = 2 \times 1 - 3 \times 0 = 2$ . Puisque le déterminant d’une matrice et celui 1 1 .4 , 507) , on peut aussi développer le déterminant suivant n’importe quelle ligne. Le calcul est alors indépendant du choix de la ligne. Par exemple, en développant par <sub>à</sub> (i = 2) , 

$$
\left| \begin{array}{ccc} 2 & 0 & 0 \\ 5 ^ {(-)} & - 1 ^ {(+)} & 2 ^ {(-)} \\ 3 & 0 & 1 \\ \end{array} \right| = - 5 \underbrace {\left| \begin{array}{cc} 0 & 0 \\ 0 & 1 \end{array} \right|} _ {= \Delta_ {2, 1}} - \underbrace {\left| \begin{array}{cc} 2 & 0 \\ 3 & 1 \end{array} \right|} _ {= \Delta_ {2, 2}} - 2 \underbrace {\left| \begin{array}{cc} 2 & 0 \\ 3 & 0 \end{array} \right|} _ {= \Delta_ {2, 3}} = - 2
$$

car $\Delta _ { 2 , 1 } = \Delta _ { 2 , 3 } = 0$ et $\Delta _ { 2 , 2 } = 2$ , <sub>à</sub> i <sub>1 ) ,</sub> 

$$
\left| \begin{array}{c c c} 2 ^ {(+)} & 0 ^ {(-)} & 0 ^ {(+)} \\ 5 & - 1 & 2 \\ 3 & 0 & 1 \end{array} \right| = 2 \underbrace {\left| \begin{array}{c c} - 1 & 2 \\ 0 & 1 \end{array} \right|} _ {= \Delta_ {1, 1}} = - 2
$$

car $\Delta _ { 1 , 1 } = - 1$ 

## Déterminant d'une matrice triangulaire

La formule de récurrence d’un déterminant nous donne immédiatement l’ex pression du déterminant d’une matrice triangulaire 

PROPOSITION 1 1 . 5 Le déterminant d 'une matrice triangulaire (inférieure ou supérieure) est égal au produit de ses coeficients diagonaux. 

Démonstration Rappelons que si une matrice est triangulaire supérieure alors sa transposée est une matrice triangulaire inférieure. Le déterminant d’une matrice et celui de sa transposée étant égaux, nous n’effectuons la démonstration que dans le cas d’une matrice triangulaire supérieure. Démontrons la propriété en utilisant un raisonnement par récurrence sur l’ordre n. Il est clain que la propriété est vraie pour n = 1. Supposons-la vraie à l’ordre n – 1 (c’est notre hypothèse de récurrence) et montrons qu'elle est vraie à l’ordre n. Soit $\mathrm { T } = ( t _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ une matrice triangulaire supérieure d’ordre n : 

$$
\mathrm{T} = \left( \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & & t _ {1 n} \\ 0 & t _ {2 2} & & t _ {2 n} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n n} \end{array} \right).
$$

En développant par rapport à la n-ième ligne, on obtient : 

$$
\left| \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & & t _ {1 n} \\ 0 & t _ {2 2} & & t _ {2 n} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n n} \end{array} \right| = (- 1) ^ {2 n} t _ {n n} \left| \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & & t _ {1, n - 1} \\ 0 & t _ {2 2} & & t _ {2, n - 1} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n - 1, n - 1} \end{array} \right|.\tag{22}
$$

Or, $( - 1 ) ^ { 2 n } = ( ( - 1 ) ^ { 2 } ) ^ { n } = 1$ . Utilisons à présent notre hypothèse de récurrence. Elle s’écrit : 

$$
\left| \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & & t _ {1, n - 1} \\ 0 & t _ {2 2} & & t _ {2, n - 1} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n - 1, n - 1} \end{array} \right| = \prod_ {i = 1} ^ {n - 1} t _ {i i}.\tag{23}
$$

(23) ( 2 2 ) , 

$$
\det (\mathrm{T}) = t _ {n n} \prod_ {i = 1} ^ {n - 1} t _ {i i},
$$

c’est-à-dire : $\operatorname* { d e t } ( \mathrm { T } ) = \prod _ { i = 1 } ^ { n } t _ { i i }$ , ce qui termine la récurrence sur n. 

On déduit immédiatement des deux propositions 11.2 et 11.5 la caractérisation suivante. 

COROLLAIRE 1 1 . 1 Une condition nécessaire et sufisante pour qu 'une matrice triangulaire (supérieure ou inférieure) soit inversible est que ses coefi cients diagonaux soient tous non nuls. 

## 11.1 .6 Propriétés des déterminants

Chacune des propriétés que nous énonçons dans ce paragraphe se justifie en considérant le déterminant comme une forme multilinéaire alternée. Pour bien les assimiler, nous conseillons de les vérifier sur un déterminant d’ordre 2 ou sur un déterminant d’ordre 3. Rappelons que le déterminant d’une matrice et celui de sa matrice transposée sont égaux. Par conséquent, toute propriété énoncée par rapport aux colonnes reste valable si elle est énoncée par rapport aux lignes. il nous semble plus approprié d’énoncer chacune des propriétés du déterminant par rapport aux rangées, englobant ainsi lignes et colonnes. 

- PRoPRIÉTÉ 1 : si tous les éléments d’une même rangée sont nuls alors le déterminant est nul 

– PRoPRIÉTÉ 2 : si l’on permute deux rangées du même type (ligne ou co lonne) alors le déterminant change de signe. 

- PROPRIÉTÉ 3 a $\in \mathbb { K }$ tous les éléments d’une même rangée alors le déterminant est multiplié par α. Par exemple 

$$
\left| \begin{array}{c c c} 1 2 & 4 & 4 \\ 3 & 1 & 0 \\ 3 & 0 & 1 \end{array} \right| = 4 \left| \begin{array}{c c c} 3 & 1 & 1 \\ 3 & 1 & 0 \\ 3 & 0 & 1 \end{array} \right| = 4 \times 3 \left| \begin{array}{c c c} 1 & 1 & 1 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{array} \right| = 4 \times 3 \times (- 1).
$$

En particulier, si toutes les rangées d’une matrice d’ordre n sont multi pliées par le même scalaire α alors son déterminant est multiplié par $\alpha ^ { n }$ Autrement dit, pour tout $\alpha \in \mathbb { K }$ et pour tout $\mathrm { A } \in \mathrm { M } _ { n } ( \mathbb { K } )$ 1 

$$
\det (\alpha \mathrm{A}) = \alpha^ {n} \det (\mathrm{A}).
$$

Par exemple, 

$$
\left| \begin{array}{l l l} 4 & 0 & 4 \\ 4 & 8 & 0 \\ 0 & 4 & 1 2 \end{array} \right| = 4 ^ {3} \left| \begin{array}{l l l} 1 & 0 & 1 \\ 1 & 2 & 0 \\ 0 & 1 & 3 \end{array} \right| = 4 ^ {3} \times 7.
$$

- PRoPRIÉTÉ 4 : si une rangée s’écrit comme une combinaison linéaire des autres rangées du même type alors son déterminant est nul. En particulier si deux rangées parallèles sont égales alors le déterminant est nul 

- PROPRIÉTÉ 5 : à rangée une combinaison linéaire des rangées du même type, à l’exception de la rangée considérée. 

Les propriétés du déterminant que nous venons d’énoncer sont très utiles dans les calculs. En effet, avant de procéder au développement par rapport à une colonne ou à une ligne, on a souvent intérêt à faire apparaître le plus de zéros sur la ligne ou la colonne par rapport à laquelle on a choisi de développer. 

## Exemples

1. Calculons le déterminant $D _ { 1 }$ suivant : 

$$
D _ {1} = \left| \begin{array}{c c c} \frac {1 + \mathrm{i}}{3} & \frac {1 - 2 \mathrm{i}}{3} & \frac {1 + \mathrm{i}}{3} \\ \frac {1 - 2 \mathrm{i}}{3} & \frac {1 + \mathrm{i}}{3} & \frac {1 + \mathrm{i}}{3} \\ \frac {1 + \mathrm{i}}{3} & \frac {1 + \mathrm{i}}{3} & \frac {1 - 2 \mathrm{i}}{3} \end{array} \right|
$$

où $\mathrm { i } ^ { 2 } = - 1$ . Toutes les lignes étant multipliées par $1 / 3 ,$ , on en déduit 

$$
D _ {1} = \frac {1}{2 7} \left| \begin{array}{c c c} 1 + \mathrm{i} & 1 - 2 \mathrm{i} & 1 + \mathrm{i} \\ 1 - 2 \mathrm{i} & 1 + \mathrm{i} & 1 + \mathrm{i} \\ 1 + \mathrm{i} & 1 + \mathrm{i} & 1 - 2 \mathrm{i} \end{array} \right|.
$$

En retranchant la colonne 1 aux colonnes 2 et $^ { 3 , }$ on obtient 

$$
D _ {1} = \frac {1}{2 7} \left| \begin{array}{c c c} 1 + \mathrm{i} & - 3 \mathrm{i} & 0 \\ 1 - 2 \mathrm{i} & 3 \mathrm{i} & 3 \mathrm{i} \\ 1 + \mathrm{i} & 0 & - 3 \mathrm{i} \end{array} \right|.
$$

Puis, en additionnant la ligne 3 à la ligne 2, il vient 

$$
D _ {1} = \frac {1}{2 7} \left| \begin{array}{c c c} 1 + \mathrm{i} & - 3 \mathrm{i} & 0 \\ 2 - \mathrm{i} & 3 \mathrm{i} & 0 \\ 1 + \mathrm{i} & 0 & - 3 \mathrm{i} \end{array} \right|.
$$

Enfin, en développant par rapport à la dernière colonne, on trouve 

$$
D _ {1} = - \frac {3 \mathrm{i}}{2 7} \left| \begin{array}{c c} 1 + \mathrm{i} & - 3 \mathrm{i} \\ 2 - \mathrm{i} & 3 \mathrm{i} \end{array} \right| = 1
$$

$$
\operatorname{car} \left| \begin{array}{c c} 1 + \mathrm{i} & - 3 \mathrm{i} \\ 2 - \mathrm{i} & 3 \mathrm{i} \end{array} \right| = 9 \mathrm{i}.
$$

2 . <sub>à</sub> $D _ { 2 }$ suivant : 

$$
D _ {2} = \left| \begin{array}{l l l} 1 & 1 & 1 \\ 1 & \mathrm{j} & \mathrm{j} ^ {2} \\ 1 & \mathrm{j} ^ {2} & \mathrm{j} \end{array} \right|
$$

où $\mathrm { j } = \mathrm { e } ^ { 2 \mathrm { i } \pi / 3 }$ . En additionnant les colonnes 1 et 2 à la troisième colonne, et en tenant compte de l’égalité $1 + \mathrm { j } + \mathrm { j } ^ { 2 } = 0$ , il vient 

$$
D _ {2} = \left| \begin{array}{c c c} 1 & 1 & 3 \\ 1 & \mathrm{j} & 0 \\ 1 & \mathrm{j} ^ {2} & 0 \end{array} \right|,
$$

d'où, <sub>à</sub> 

$$
D _ {2} = 3 \left| \begin{array}{c c} 1 & j \\ 1 & j ^ {2} \end{array} \right| = 3 j (j - 1).
$$

EXERCICE 1 $n \in \mathbb { N } ^ { * }$ . Calculer les déterminants d’ordre n suivants : 

$$
\Delta_ {n} = \left| \begin{array}{c c c c c} 1 & 1 & 1 & & 1 \\ 1 & 1 & 0 & & 0 \\ 1 & 0 & 1 & & \vdots \\ \vdots & \vdots & & \ddots & 0 \\ 1 & 0 & & 0 & 1 \end{array} \right| \quad \text {et} \quad D _ {n} = \left| \begin{array}{c c c c c} 1 & n & n & & n \\ n & 2 & n & & n \\ n & n & 3 & & \vdots \\ \vdots & \vdots & & \ddots & n \\ n & n & & n & n \end{array} \right|.
$$

## Application au calcul du rang d'une matrice rectangulaire

Nous donnons dans ce paragraphe une méthode de calcul du rang d’une matrice rectangulaire, basée sur la théorie des déterminants 

DÉFINITION 1 1 . 8 Soit $\mathbf { A } \in \mathrm { M } _ { n , p } ( \mathbb { K } )$ On appelle déterminant d'ordre k extrait de A tout déterminant d 'une matrice carrée d 'ordre k déduite de A par suppression de - k lignes et de p - k colonnes. 

En particulier, une matrice carrée déduite de A par suppression de n – 1 lignes et de $p { - } 1$ colonnes est d’ordre 1. On l’identifie alors à un scalaire et on rappelle que son déterminant est égal au scalaire lui-même. 

Le résultat suivant peut s’avèrer très utile en pratique. 

PROPOSITION 1 1 .6 Soit A une matrice non nulle dep $\mathrm { M } _ { n , p } ( \mathbb { K } )$ Le rang dep A est le plus grand entier tel qu 'il existe un déterminant non nul d 'ordre $\rho$ extrait de A. 

Démonstration Pour une démonstration, nous renvoyons le lecteur à l'ou-<sub>Algèbre</sub> <sub>I,</sub> ( <sub>2000) .</sub> D 

Calculons par exemple le rang de la matrice rectangulaire 4 × 3 suivante : 

$$
A = \left( \begin{array}{c c c} 1 & 2 & 0 \\ 3 & 2 & 2 \\ 4 & 4 & 2 \\ 5 & 6 & 0 \end{array} \right).
$$

Son rang est au moins égal à deux puisqu’il existe (au moins) une matrice extraite d’ordre 2 dont le déterminant est non nul. Par exemple, la matrice obtenue à partir de A par suppression des deux dernières lignes et de la dernière colonne convient car 

$$
\left| \begin{array}{c c} 1 & 2 \\ 3 & 2 \end{array} \right| = - 4 \neq 0.
$$

Examinons à présent les déterminants d’ordre 3 extraits de A. Intéressons-nous d’abord à la matrice extraite correspondant aux trois premières lignes de A Son déterminant est nul : 

$$
\left| \begin{array}{c c c} 1 & 2 & 0 \\ 3 & 2 & 2 \\ 4 & 4 & 2 \end{array} \right| = 0.
$$

Il suffit en effet de remarquer que la dernière ligne est égale à la somme des deux autres lignes. En revanche, la matrice extraite obtenue en supprimant la première ligne a un déterminant non nul ; 

$$
\left| \begin{array}{c c c} 3 & 2 & 2 \\ 4 & 4 & 2 \\ 5 & 6 & 0 \end{array} \right| = - 8 \neq 0.
$$

On a donc exhibé un déterminant non nul d’ordre 3 extrait de A. Il est clair $\mathrm { \ q u ^ { \prime } o n }$ ne peut pas extraire de déterminant d’ordre supérieur à 3 (puisque la (4, 3 ) ) . A à 3. peut vérifier que la méthode des zéros échelonnés confirme ce résultat. 

## 11.2 Généralités sur les systèmes d'équations linéaires

## U.2.1 Définition

Commençons par la définition générale d’un système linéaire. 

DÉFINITION 1 1 . 9 Soient et deux entiers naturels non nuls. 

X On appelle système linéaire de équations à inconnues et à coeficients dans OC (on dit aussi un système linéaire de type $( n , p )$ ou $n \times p )$ un système d 'équations de la forme : 

$$
\left\{ \begin{array}{r c l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 p} x _ {p} & = & b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \ldots + a _ {2 p} x _ {p} & = & b _ {2} \\ & \vdots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + a _ {n p} x _ {p} & = & b _ {n} \end{array} \right.\tag{S}
$$

les inconnues sont les scalaires $x _ { 1 } , x _ { 2 } , \ldots , x _ { p }$ de OC et où les données sont les scalaires $a _ { i j }$ de OC pour $1 \leqslant i \leqslant n$ et $1 \leqslant j \leqslant p$ (appelés coeficients du système linéaire) et les scalaires $b _ { i }$ de OC pour $1 \leqslant i \leqslant n$ (appelés seconds membres du système linéaire) . 

X On appelle solu tion du système linéaire tout p-uplet $( x _ { 1 } , x _ { 2 } , \ldots , x _ { p } ) \in \mathbb { K } ^ { p }$ qui vérifie les équations du système précédent 

X Un système linéaire est dit homogène si tous les seconds membres sont nuls 

Un système linéaire peut avoir plus d’équations que d’inconnues (c’est le cas si $n > p ;$ ; le système est alors dit surabondant), moins d’équations que d’inconnues (c’est le cas si $\textstyle n < p$ ; le système est alors dit sousabondant), autant d’équations que d’inconnues (c’est le cas si $n = p )$ 

Notons S l’ensemble de tous les p-uplets $( x _ { 1 } , x _ { 2 } , \ldots , x _ { p } ) \in \mathbb { K } ^ { p }$ vérifiant les n équations du système linéaire (S). Il vérifie : 

$$
\mathcal {S} = \bigcap_ {i = 1} ^ {n} \mathcal {H} _ {i}
$$

où, $i \in \{ 1 , 2 , \ldots , n \} , \mathcal { H } _ { i }$ est le sous-ensemble de $\mathbb { K } ^ { p }$ défini par 

$$
\mathcal {H} _ {i} \stackrel {{d e f.}} {{=}} \left\{(x _ {1}, x _ {2}, \ldots , x _ {p}) \in \mathbb {K} ^ {p} \mid a _ {i 1} x _ {1} + a _ {i 2} x _ {2} + \ldots + a _ {i p} x _ {p} = b _ {i} \right\}.
$$

Il est à noter que, pour tout $i \in \{ 1 , 2 , . . . , n \}$ $\mathcal { H } _ { i }$ as le vecteur nul, sous-espace vectoriel de $\mathbb { K } ^ { p }$ puisqu’il ne contient pas le vecteur nul, sauf si $b _ { i } = 0 . ^ { \overset { \triangledown } { ( \bar { 1 } 0 ) } }$ 

Comme nous le verrons, un système linéaire de type $( n , p )$ peut, soit ne posséder aucune solution, soit en posséder une seule, soit en posséder une infinité, et il $\mathbf { n } ^ { \prime } \mathbf { y }$ possède autant d’équations que d’inconnues $\mathrm { \ q u ` i l }$ possède nécessairement une solution. Le « bon » critère porte non pas sur la taille du système linéaire mais <sup>1 1 .2.3)</sup> <sup>.</sup> 'remarquons dès présent qu'un système linéaire homogène de type remarquons dès à présent qu'un système linéaire homogène de type $( n , p )$ admet toujours pour solution le vecteur $( 0 , 0 , \ldots , 0 ) \in \mathbb { K } ^ { p }$ , solution banalep. <sub>solution</sub> <sub>triviale,</sub> n $p .$ 

```txt
DÉFINITION 11.10× On dit que deux systèmes linéaires sont équivalents s'ils ont le même ensemble de solutions.
× Un système linéaire est dit déterminé (respectivement indéterminé) lorsqu'il possède une unique solution (resp. une infinité de solutions). 
```

## 11.2.2 Interprétation matricielle

Il est commode d’écrire un système linéaire de type $( n , p )$ sous la forme d’une équation matricielle. Pour cela, considérons la matrice rectangulaire $\mathbf { A } \in \mathbf { M } _ { n , p } ( \mathbb { K } )$ et les matrices-colonnes $\mathbf { X } \in \mathrm { M } _ { p , 1 } ( \mathbb { K } )$ et $\mathbf { B } \in \mathrm { M } _ { n , 1 } ( \mathbb { K } )$ définies par 

$$
\mathrm{A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right), \quad \mathrm{X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {p} \end{array} \right) \quad \text {et} \quad \mathrm{B} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {n} \end{array} \right).
$$

Le système linéaire (S) s’écrit sous la forme d’une équation matricielle (équivalente au système) : 

$$
(\mathrm{EM}) \quad \mathrm{AX} = \mathrm{B}
$$

où les données sont la matrice rectangulaire $\mathbf { A } \in \mathrm { M } _ { n , p } ( \mathbb { K } )$ et la matrice-colonne $\mathbf { B } \in \mathrm { M } _ { n , 1 } ( \mathbb { K } )$ , et où l’inconnue est la matrice-colonne $\mathbf { X } \in \mathrm { M } _ { p , 1 } ( \mathbb { K } )$ . Par consé- quent, il est équivalent de résoudre le système linéaire (S) ou de résoudre l’équation matricielle (EM). Dans ce cas, il s'agit de déterminer toutes les matricescolonnes X de $\mathrm { M } _ { p , 1 } ( \mathbb { K } )$ ( EM ) . 

Remarque $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { p }$ les colonnes de la matrice A (ce sont des éléments de $\mathrm { M } _ { n , 1 } ( \mathbb { K } ) )$ ), le système linéaire (S) peut aussi s’écrire sous la forme : 

$$
\left(\mathrm{EM} ^ {\prime}\right) x _ {1} \mathrm{C} _ {1} + x _ {2} \mathrm{C} _ {2} + \dots + x _ {p} \mathrm{C} _ {p} = \mathrm{B}.
$$

Nous utiliserons parfois cette écriture. 

<table><tr><td>DÉFINITION 11.11 Un système d’équation matricielle AX = B avec A ∈ Mn,p(K), X ∈ Mp,1(K) et B ∈ Mn,1(K) est dit rectangulaire. En particulier, il est dit- échelonné si la matrice A est échelonnée,- carré si la matrice A est carrée,- triangulaire si la matrice A est triangulaire,- diagonal si la matrice A est diagonale.</td></tr></table>

## 11.2.3 Interprétation vectorielle

Pour discuter de l’existence de solutions à l’équation matricielle (EM), nous allons réécrire cette dernière sous la forme d’une équation vectorielle 

## <sup>É</sup>quation vectorielle équivalente

On sait qu’il existe une unique application linéaire f de $\mathbb { K } ^ { p }$ dans $\mathbb { K } ^ { n }$ admettant $\mathbb { A } \in \mathrm { M } _ { n , p } ( \mathbb { K } )$ pour matrice associée relativement aux bases canoniques de $\mathbb { K } ^ { p }$ et de $\mathbb { K } ^ { n }$ . Nous l’avons appelée application canoniquement associée à A. Soient $\pmb { x } = ( x _ { 1 } , x _ { 2 } , \ldots , x _ { p } ) \in \mathbb { K } ^ { p }$ et $\pmb { b } = ( b _ { 1 } , b _ { 2 } , \dots , b _ { n } ) \in \mathbb { K } ^ { n }$ . Le système linéaire (S) et l’équation matricielle (EM) sont alors équivalents à l’équation vectorielle suivante : 

$$
(\mathrm{EV}) \quad f (\boldsymbol {x}) = \boldsymbol {b}
$$

où l'application linéaire $f \in \mathcal { L } _ { \mathbb { K } } ( \mathbb { K } ^ { p } , \mathbb { K } ^ { n } )$ et le vecteur $\pmb { b } \in \mathbb { K } ^ { n }$ sont les données du problème, et le vecteur $\pmb { x } \in \mathbb { K } ^ { p }$ l’inconnue du problème. Ainsi, il est équivalent de résoudre le système linéaire (S) ou de résoudre l’équation vectorielle (EV). Il s’agit par conséquent de trouver tous les vecteurs x de $\mathbb { K } ^ { p }$ qui vérifient (EV). L’ensemble des solutions s'écrit 

$$
\mathcal {S} = \{\boldsymbol {x} \in \mathbb {K} ^ {p} \mid f (\boldsymbol {x}) = \boldsymbol {b} \}.
$$

Remarque $e _ { 1 } , e _ { 2 } , \ldots , e _ { p }$ les vecteurs de la base canonique de $\mathbb { K } ^ { p }$ , l’équation vectorielle (EV) s’écrit : 

$$
\left(\mathrm{EV} ^ {\prime}\right) x _ {1} \pmb {c} _ {1} + x _ {2} \pmb {c} _ {2} + \dots + x _ {p} \pmb {c} _ {p} = \pmb {b}
$$

où $\mathbf { c } _ { 1 } = f ( e _ { 1 } ) , c _ { 2 } = f ( e _ { 2 } ) , \ldots , \mathbf { c } _ { p } = f ( e _ { p } )$ . Les vecteurs $c _ { 1 } , c _ { 2 } , \ldots , c _ { p }$ sont les vecteurs dont les matrices de coordonnées dans la base canonique de $\mathbb { K } ^ { n }$ sont $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { p }$ . Ainsi, (EV') est la version vectorielle de l'égalité matricielle (EM' ) . <sub>( EV ) ,</sub> $\left( \mathrm { E V ^ { \prime } } \right)$ ), revient donc à chercher si le vecteur b est combinaison linéaire des vecteurs $c _ { 1 } , c _ { 2 } , \ldots , c _ { p } ,$ et, le cas échéant, à trouver toutes les combinaisons linéaires possibles auquelles b est égal. 

## Discussion sur l'ensemble des solutions

Nous allons maintenant chercher à caractériser l’ensemble S. Est-il vide? S’il ne l’est pas, possède-t-il un ou plusieurs éléments ? 

b <sup>(EV)</sup>est dite homogène) alors est dite homogène) alors 

$$
\mathcal {S} = \left\{\boldsymbol {x} \in \mathbb {K} ^ {p} \mid f (\boldsymbol {x}) = \mathbf {0} _ {\mathbb {K} ^ {n}} \right\} = \operatorname{Ker} f.
$$

Le noyau d’une application linéaire n’étant jamais vide (il contient toujours le vecteur nul de l’ensemble de dépar $\cdot _ { \mathbf { t } , \mathbf { \Omega } }$ ici de $\mathbb { K } ^ { p } )$ , une équation linéaire homogène n’est jamais impossible. Elle admet toujours $\mathbf { 0 } _ { \mathbb { K } ^ { p } }$ pour solution 

Remarquons aussi que lorsque b est nul, l’ensemble $s$ constitue un sous-espace vectoriel de $\mathbb { K } ^ { p }$ (puisque $s$ est le noyau de $f )$ . En revanche, $s$ ne possède pas de structure de sous-espace vectoriel lorsque b est non nul. Pour ${ \mathsf { s } } ^ { \prime } { \mathsf { e n } }$ convaincre. considérons deux vecteurs $\pmb { w } _ { 1 }$ et ${ \pmb w } _ { 2 }$ de $s$ et vérifions que leur somme n’appartient pas à S. Puisque $\pmb { w } _ { 1 } \in \mathcal { S }$ et $w _ { 2 } \in { \mathcal { S } } ,$ on $\mathbf { a } : f ( \pmb { w } _ { 1 } ) = f ( \pmb { w } _ { 2 } ) = \pmb { b } . \ \mathrm { D } ^ { \prime } \mathrm { o } \dot { \mathbf { u } }$ utilisant aussi la linéarité de $f ,$ 

$$
f (\boldsymbol {w} _ {1} + \boldsymbol {w} _ {2}) = \underbrace {f (\boldsymbol {w} _ {1})} _ {= \boldsymbol {b}} + \underbrace {f (\boldsymbol {w} _ {2})} _ {= \boldsymbol {b}} = 2 \boldsymbol {b} \neq \boldsymbol {b}
$$

lorsque b est non nul. 

On a le résultat suivant 

PROPOSITION 11.7 Soient $f$ une application linéaire de $\mathbb{K}^p$ dans $\mathbb{K}^n$ , $b$ un vecteur de $\mathbb{K}^n$ et $S = \{x \in \mathbb{K}^p \mid f(x) = b\}$ .  
- Si $b \notin \operatorname{Im} f$ alors $S = \emptyset$ ;  
- Si $b \in \operatorname{Im} f$ alors $S = \{\widetilde{x} + v \mid v \in \operatorname{Ker} f\}$ où $\widetilde{x}$ désigne une solution particulière de (EV), c'est-à-dire $\widetilde{x} \in \mathbb{K}^p$ tel que $f(\widetilde{x}) = b$ . 

Démonstration $\boldsymbol { b } \not \in$ Im f alors $\mathcal { S } = \emptyset \cot \left( \mathrm { E V } \right)$ est impossible (voir page 39). Supposons à présent b dans Im $f .$ . Cela signifie qu’il existe au moins un vecteur appartenant à $\mathbb { K } ^ { p }$ , notons-le $\widetilde { \pmb x } ,$ tel que $f ( \widetilde { \pmb x } ) = \pmb b .$ . On a alors : $ { \boldsymbol { S } } \neq \emptyset$ (puisque $\widetilde { \pmb { x } } \in \mathcal { S } )$ . (EV) est possible. Montrons maintenant que les deux ensembles $s$ et $\{ { \widetilde { x } } + v \ | \ v \in \operatorname { K e r } f \}$ sont égaux. Soit $\pmb { x } \in \mathcal { S }$ . Raisonnons par équivalence. On a : 

$$
f (\boldsymbol {x}) = \boldsymbol {b} \iff f (\boldsymbol {x}) = f (\widetilde {\boldsymbol {x}}) \iff f (\boldsymbol {x} - \widetilde {\boldsymbol {x}}) = \mathbf {0} _ {\mathbb {K} ^ {n}}.
$$

Ainsi, l’appartenance de x $\textsf { \textsf { a } } S$ est équivalente à l’existence d’un vecteur v de Ker $f$ tel que $\begin{array} { r } { \pmb { x } - \pmb { \widetilde { x } } = \pmb { v } , \mathtt { c } ^ { \prime } \mathtt { e s t - a - d i r e } } \end{array}$ tel que ${ \pmb x } = \widetilde { \pmb x } + \pmb v _ { \mathrm { ; } }$ , ce qui termine la D démonstration. 

Précisons ce résultat. Dans le cas où b appartient à l’image de $f ,$ , la connaissance d’une solution particulière (le vecteur $\widetilde { \pmb x } )$ de (EV) d’une part, et du noyau de f d’autre part, permet de reconstruire toutes les solutions de (EV). La dimension de Ker f s'obtient grâce au théorème du rang appliqué à $f$ : 

$$
\dim_ {\mathbb {K}} \left(\mathbb {K} ^ {p}\right) = \operatorname{rg} f + \dim_ {\mathbb {K}} \left(\operatorname{Ker} f\right).
$$

D'où, en notant $r \ { \stackrel { n o t . } { = } } \ \mathrm { r g } \ f ;$ 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) = p - r.
$$

Supposons qu’il existe une solution $\widetilde { \pmb x }$ à (EV). 

- Si dimK $( \operatorname { K e r } f ) = 0 ,$ autrement dit si le noyau de $f$ est réduit au vecteur nul, alors le vecteur x est l’unique solution de (EV). En effet, si Ker $f = \left\{ \mathbf { 0 } _ { \mathbb { K } ^ { p } } \right\}$ 1 1 . 7, 

$$
\mathcal {S} = \left\{\widetilde {\boldsymbol {x}} + \boldsymbol {v} \mid \boldsymbol {v} \in \left\{\mathbf {0} _ {\mathbb {K} ^ {p}} \right\} \right\} = \left\{\widetilde {\boldsymbol {x}} + \mathbf {0} _ {\mathbb {K} ^ {p}} \right\} = \left\{\widetilde {\boldsymbol {x}} \right\}.
$$

Le système linéaire (S), équivalent à (EV), est donc déterminé. 

- Si maintenant dimk $( \operatorname { K e r } f ) \geqslant 1$ alors (EV) possède une infinité de solutions En effet, si $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { p - r }$ désignent les vecteurs d’une base de Ker $f ,$ , alors, 1 1 . 7, w $s ,$ il existe un unique (p r $( \alpha _ { 1 } , \dots , \alpha _ { p - r } )$ de $\mathbb { K } ^ { p - r }$ tel que 

$$
\boldsymbol {w} = \widetilde {\boldsymbol {x}} + \underbrace {\alpha_ {1} \boldsymbol {v} _ {1} + \ldots + \alpha_ {p - r} \boldsymbol {v} _ {p - r}} _ {= \boldsymbol {v} \in \operatorname{Ker} f}.
$$

La forme générale d’une solution dépend donc de $p - r$ scalaire(s) qui sont les coordonnées $\alpha _ { 1 } , \ldots , \alpha _ { p - r }$ d’un vecteur v de Ker f dans une base du même sous-espace Ker f. Dans ce cas, le système linéaire (S), équivalent à (EV), est indéterminé. 

En résumé, $f ( { \pmb x } ) = { \pmb b }$ peut ne posséder aucune solution (c’est le cas si b  Im f), posséder une solution unique (c’est le cas si $b \in \operatorname { I m } f$ et dimk (Ker $f ) = 0 )$ ), posséder une infinité de solutions (c’est le cas si $\pmb { b } \in \operatorname { I m }$ f et <sub>f)</sub> <sub>;?:</sub> <sub>1)</sub> 

Il est à noter l’importance dans notre discussion des deux sous-espaces Im $f$ et Ker f. En pratique, ce n’est pas tant ces deux espaces qui nous intéressent mais plutôt leurs dimensions. Définissons à présent le rang d’un système linéaire. 

DÉFINITION 1 1 . 1 2 On appelle rang d'un système linéaire le rang de toute matrice qui lui est associée (ou de manière équivalente celui de toute application linéaire associée) . 

## Comment savoir si $b \in \operatorname { I m } f$ sans expliciter complètement lm f ?

Considérons la base canonique $\scriptstyle B _ { \mathrm { c } }$ de l’espace de départ $\mathbb { K } ^ { p } .$ <sub>.</sub> e le sous-espace vectoriel Im $f$ est engendré par $f ( B _ { \mathrm { c } } )$ ). Ainsi, l'appartenance de b à Im $f$ signifie que la sur-famille $( f ( B _ { \mathrm { c } } ) , b )$ est liée. En pratique, cela revient à vérifier que le rang de la sur-famille $( f ( \boldsymbol { B _ { \mathrm { c } } } ) , \boldsymbol { b } )$ est égal à celui de la famille $f ( B _ { \mathrm { c } } )$ . Par conséquent, si $\boldsymbol { B _ { \mathrm { c } } } = ( e _ { 1 } , \ldots , e _ { p } )$ alors une condition nécessaire et suffisante pour que b appartienne à Im f est que 

$$
\operatorname{rg} \big (f (\boldsymbol {e} _ {1}), \dots , f (\boldsymbol {e} _ {p}), \boldsymbol {b} \big) = \operatorname{rg} \big (f (\boldsymbol {e} _ {1}), \dots , f (\boldsymbol {e} _ {p}) \big).
$$

Exemple $m \in \mathbb { R }$ . On a équivalence entre le système réel $3 \times 3$ 

$$
\left\{ \begin{array}{c c c c c c c} x _ {1} & + & x _ {2} & & & = & m \\ & & x _ {2} & + & x _ {3} & = & 2 \\ x _ {1} & + & 2 x _ {2} & + & x _ {3} & = & 3 \end{array} \right.
$$

et l’équation matricielle 

$$
\left( \begin{array}{c c c} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 2 & 1 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} m \\ 2 \\ 3 \end{array} \right).
$$

L’équation vectorielle associée s'écrit $f ( { \pmb x } ) = { \pmb b }$ où ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ et $b =$ $( m , 2 , 3 )$ sont deux vecteurs de ${ \mathbb R } ^ { 3 }$ et où f est l’application linéaire qui au vecteur ${ \pmb x } = ( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ de $\mathbb { R } ^ { 3 }$ associe le vecteur 

$$
\boldsymbol {y} = \left(x _ {1} + x _ {2}, x _ {2} + x _ {3}, x _ {1} + 2 x _ {2} + x _ {3}\right).
$$

C’est un endomorphisme de ${ \mathbb R } ^ { 3 }$ . Nous l’avons déjà étudié au chapitre 9 (voir page 386). Son image est engendrée par les trois vecteurs $\boldsymbol { c } _ { 1 } = f ( ( 1 , 0 , 0 ) ) =$ $( 1 , 0 , 1 ) , c _ { 2 } = f ( ( 0 , 1 , 0 ) ) = ( 1 , 1 , 2 )$ et $\pmb { c } _ { 3 } = f ( ( 0 , 0 , 1 ) ) = ( 0 , 1 , 1 )$ ). Ces trois vecteurs forment une famille liée puisque ${ \pmb { c } } _ { 2 } = { \pmb { c } } _ { 1 } + { \pmb { c } } _ { 3 }$ . On vérifie sans peine que deux des trois vecteurs, par exemple $\mathbf { c } _ { 1 }$ et $c _ { 3 }$ , forment une famille libre. On a donc $\operatorname { r g } \left( { \pmb { c } } _ { 1 } , { \pmb { c } } _ { 2 } , { \pmb { c } } _ { 3 } \right) = 2 .$ . De plus, il est aisé de vérifier (en utilisant par exemple la méthode des zéros échelonnés) que $\arg \left( { { c } _ { 1 } } , { { c } _ { 2 } } , { { c } _ { 3 } } , b \right) = 3 \mathrm { ~ s i ~ } m \neq 1$ et rg $( c _ { 1 } , c _ { 2 } , c _ { 3 } , b ) = 2$ si $m = 1$ . Par conséquent, 

m =1- 1 $\arg \left( c _ { 1 } , c _ { 2 } , c _ { 3 } , b \right) \neq \arg \left( c _ { 1 } , c _ { 2 } , c _ { 3 } \right)$ tf. $f$ ; 

$- \ \mathrm { s i } \ m = 1$ alors $\arg \left( c _ { 1 } , c _ { 2 } , c _ { 3 } , b \right) = \arg \left( c _ { 1 } , c _ { 2 } , c _ { 3 } \right) , \mathrm { d } ^ { \prime } { \mathrm { o u } } b \in \operatorname { I m } f .$ 

Vérifions ces résultats. L’image de f est nécessairement un plan vectoriel puisque c’est un sous-espace de dimension 2. Nous avons déjà établi (voir page 386) que 

$$
\operatorname{Im} f = \left\{\left(y _ {1}, y _ {2}, y _ {3}\right) \in \mathbb {R} ^ {3} \mid y _ {3} - y _ {1} - y _ {2} = 0 \right\}.
$$

Il est alors très facile de savoir si le vecteur b appartient à Im $f .$ . En effet. $( b _ { 1 } , b _ { 2 } , b _ { 3 } ) \in$ Im $f$ si et seulement si, $b _ { 3 } - b _ { 1 } - b _ { 2 } = 0$ . On retrouve alors que l’unique valeur de m pour laquelle $( m , 2 , 3 )$ appartient à Im $f$ est $m = 1$ . La figure 3 résume la situation. $\bar { \mathrm { \sf A } }$ gauche est représenté le cas m $\neq 1$ et à droite le cas $m = 1$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/b14f308788bd1e7308d7676d134085d4c6a6b183445e5c46990536a1af29991a.jpg)



Illustration de « rfc lmb E $f \gg$ (dessin de gauche) et de « $b \in$ Im $f \gg$ (dessin de droite).


## 11.3 Résolution d'un système de Cramer

En préambule à l’étude générale des systèmes linéaires que nous effectuerons au paragraphe 11.4, nous nous intéressons ici à l’étude de systèmes linéaires particuliers, les systèmes de Cramer. Comme nous nous en rendrons compte au paragraphe 11.4.3, l’étude de tels systèmes linéaires est primordiale puisque. dans le cas général, nous essaierons de nous y ramener (ce qui constituera une étape essentielle de la méthode d’élimination de Gauss). 

## 1 1.3. 1 Définition

DÉFINITION 1 1 . 1 3 Un système linéaire de n équations à p inconnues est dit de Cramer s 'il possède autant d 'équations que d 'inconnues (c 'est-à- dire si $n = p )$ et si le rang r du système vérifie $: r = n = p$ . Un système de Cramer est aussi appelé système régulier. 

Un système de Cramer est donc un système carré dont la matrice associée est inversible. Avec les notations utilisées, un système de Cramer s'écrit 

$$
\left\{ \begin{array}{r c l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 n} x _ {n} & = & b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \ldots + a _ {2 n} x _ {n} & = & b _ {2} \\ & \vdots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + a _ {n n} x _ {n} & = & b _ {n} \end{array} \right.\tag{S}
$$

et il vérifie : 

$$
\left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n n} \end{array} \right| \neq 0.
$$

Interprétations vectorielle et matricielle : 

- D 'un point de vue vectoriel , un système linéaire est de Cramer si et seulement si, l ' application $f$ canoniquement associée à ce système est bijective. Par conséquent, pour tout vecteur b appartenant à $\mathbb { K } ^ { n }$ , il existe une unique solution à l 'équation vectorielle (EV) . $\mathrm { C } '$ 'est le vecteur de $\mathbb { K } ^ { n }$ que nous avons noté $\widetilde { \pmb x }$ dans la proposition 1 1 . 7. La surj ectivité de $f$ nous assure l'existenc<sub>e</sub> de ce vecteur et l'injectivité de $f$ nous assure son unicité puisque le noya<sub>u</sub> de $f$ est réduit au vecteur nul de $\mathbb { K } ^ { n }$ . Le vecteur $\widetilde { \pmb x }$ de $\mathbb { K } ^ { n }$ s'obtient en appliquant l'application (linéaire) réciproque $f ^ { - 1 }$ <sub>à</sub> <sub>l'égalité</sub> <sub>vectorielle</sub> (EV) . On a : 

$$
f (\widetilde {\boldsymbol {x}}) = \boldsymbol {b} \quad \Longleftrightarrow \quad f ^ {- 1} (f (\widetilde {\boldsymbol {x}})) = f ^ {- 1} (\boldsymbol {b}) \quad \Longleftrightarrow \quad \widetilde {\boldsymbol {x}} = f ^ {- 1} (\boldsymbol {b}).
$$

- D 'un point de vue matriciel, dire $\tt q u ' u n$ système linéaire est de Cramer signifie que sa matrice associée est une matrice carrée inversible. L'équation matricielle (EM) possède une unique solution. Nous la notons $\widetilde { { \mathrm X } } .$ . C'est la matrice-colonne composée des coordonnées du vecteur $\widetilde { \pmb x }$ dans la base canonique de $\mathbb { K } ^ { n }$ . Elle s'obtient en multipliant à gauche les deux membres de (EM) par la matrice $\mathrm { A } ^ { - 1 }$ (qui existe puisque A est inversible) . On a : 

$$
\mathrm{A} \widetilde {\mathrm{X}} = \mathrm{B} \quad \Longleftrightarrow \quad \mathrm{A} ^ {- 1} \mathrm{A} \widetilde {\mathrm{X}} = \mathrm{A} ^ {- 1} \mathrm{B} \quad \Longleftrightarrow \quad \widetilde {\mathrm{X}} = \mathrm{A} ^ {- 1} \mathrm{B}.
$$

$\mathrm { O n }$ a ainsi démontré de deux manières diférentes le résultat d'existence et d 'unicité suivant . 

PROPOSITION 1 1 . 8 Un système de Cramer possède une solution et une seule. 

## 11.3.2 Les formules de Cramer

Il existe des formules donnant chacune des coordonnées de l'unique solution d'un système de Cramer en fonction des coeficients de ce système. Elles sont données ci-dessous. 

Les coordonnées $\widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } , \ldots , \widetilde { x } _ { n }$ de l 'unique solution d 'un système de Cramer d 'équation matricielle $\begin{array} { r } { \mathtt { A } \breve { \Chi } = \mathtt { B } , } \end{array}$ , sont données par 

$$
\forall j \in \{1, 2, \dots , n \} \quad \widetilde {x} _ {j} = \frac {\det \left(\mathrm{C} _ {1} , \mathrm{C} _ {2} , \dots , \mathrm{C} _ {j - 1} , \mathrm{B} , \mathrm{C} _ {j + 1} , \dots , \mathrm{C} _ {n}\right)}{\det (\mathrm{A})}
$$

où $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { n }$ représentent les n colonnes de la matrice A et où le numérateur est le déterminant de la matrice déduite de A en remplaçant la j -ième colonne $\mathrm { C } _ { j }$ par la matrice- colonne B . 

Démonstration O n commence par écrire l'équation matricielle $\begin{array} { r } { \mathtt { A } \widetilde { \mathtt { X } } = \mathtt { B } } \end{array}$ sous la forme matricielle équivalente : 

$$
\sum_ {k = 1} ^ {n} \widetilde {x} _ {k} \mathrm{C} _ {k} = \mathrm{B}
$$

où les matrices-colonnes $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { n }$ , appartenant toutes à $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ , dési-<sub>g</sub>nent les n colonnes de la matrice A. Soit $j \in \{ 1 , 2 , \ldots , n \}$ . On a : 

$$
\begin{array}{l} \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, B, C _ {j + 1}, \ldots , C _ {n}) \\ = \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, \sum_ {k = 1} ^ {n} \widetilde {x} _ {k} C _ {k}, C _ {j + 1}, \ldots , C _ {n}). \end{array}
$$

En utilisant alors la propriété de linéarité du déterminant par rapport à sa j-ième colonne, on obtient : 

$$
\begin{array}{l} \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, B, C _ {j + 1}, \ldots , C _ {n}) \\ = \sum_ {k = 1} ^ {n} \widetilde {x} _ {k} \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, C _ {k}, C _ {j + 1}, \ldots , C _ {n}). \end{array}\tag{24}
$$

Il apparaît ainsi une somme de n déterminants à droite de l'égalité. Remarquons que dans $n - 1$ déterminants, la matrice-colonne $\mathrm { C } _ { k } , \textit { k } \neq \textit { j } , \mathrm { \Delta } \mathrm { y }$ est répétée deux fois. Le déterminant étant une forme alternée, il ne reste dans la somme que le terme $\widetilde { \boldsymbol { x } } _ { j } \operatorname* { d e t } ( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { j - 1 } , \mathrm { C } _ { j } , \mathrm { C } _ { j + 1 } , \ldots , \mathrm { C } _ { n } )$ correspondant à l 'indice $k = j ,$ , les autres étant nuls . Ainsi, (24) se simplifie comme suit : 

$$
\begin{array}{l} \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, B, C _ {j + 1}, \ldots , C _ {n}) \\ = \widetilde {x} _ {j} \det (C _ {1}, C _ {2}, \ldots , C _ {j - 1}, C _ {j}, C _ {j + 1}, \ldots , C _ {n}). \end{array}\tag{25}
$$

On remarque que det $( \mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { j - 1 } , \mathrm { C } _ { j } , \mathrm { C } _ { j + 1 } , \ldots , \mathrm { C } _ { n } )$ est le déterminant de la matrice A. Il est bien évidemment non nul puisque, f étant bijective, la matrice A est inversible. On déduit alors de (25) la relation suivante : 

$$
\widetilde {x} _ {j} = \frac {\det \left(\mathrm{C} _ {1} , \mathrm{C} _ {2} , \dots , \mathrm{C} _ {j - 1} , \mathrm{B} , \mathrm{C} _ {j + 1} , \dots , \mathrm{C} _ {n}\right)}{\det (\mathrm{A})},
$$

ce qui termine la démonstration. 

CRAMER, Gabriel ( 1 704, Genève (Suisse) - 1 752, Bagnols-sur-Cèze (France) ) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/88a57e4687047dc6e403616e6b20fa606363e3d546a7fe9c785cc4ecb546592a.jpg)


Il a été Professeur de mathématiques et de philosophie Genève. Dans son article Introduction to the analysis of alà gebraic curves publié en 1750, Cramer a été le premier énoncer une règle générale permettant le calcul des solu-à tions d'un système linéaire $n \times n ,$ règle qui est l'origine des formules qui portent son nom. S 'il l'illustre avec soin dans plusieurs cas simples (n 1, n 2 et $n = 3 )$ , il n ' en donne en revanche aucune démonstration dans le cas géné- ral . 

Les formules données dans la proposition 1 1 .9 sont connues sous le nom de formules de Cramer, du nom du mathématicien suisse Gabriel Cramer. L'uti-<sup>lis</sup>ation de telles formules nécessite le calcul de $n + 1$ déterminants. Par consé- <sup>qu</sup>ent, elles deviennent vite lourdes à manipuler lorsque la taille du système croît . En pratique, les formules de Cramer sont attractives pour un système d 'ordre $n = 2$ ou $n = 3$ , elles le sont un peu moins pour $n = 4 .$ Elles sont rédhibitoires pour $n \geqslant 5$ 

Une méthode beaucoup plus utilisée que les formules de Cramer pour la réso lution d 'un système linéaire est la méthode d'élimination de Gauss . Elle sera <sub>présentée</sub> <sub>plus</sub> <sub>loin</sub> (<sub>voir</sub> <sub>page</sub> <sub>527) .</sub> 

## Exemples

1. <sub>Considérons</sub> <sub>dans</sub> lR <sub>le</sub> <sub>système</sub> $3 \times 3$ suivant : 

$$
\left\{ \begin{array}{c c c c c c c} x _ {1} & & & - & x _ {3} & = & 1 \\ & - & x _ {2} & + & x _ {3} & = & 1 \\ - x _ {1} & + & 2 x _ {2} & & & = & 1 \end{array} \right. \quad \text {où} \quad \left| \begin{array}{c c c} 1 & 0 & - 1 \\ 0 & - 1 & 1 \\ - 1 & 2 & 0 \end{array} \right| = - 1.
$$

C 'est u n système de Cramer. Les coordonnées $\widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } , \widetilde { x } _ { 3 }$ de son unique solution sont données par 

$$
\widetilde {x} _ {1} = \frac {1}{- 1} \left| \begin{array}{c c c} 1 & 0 & - 1 \\ 1 & - 1 & 1 \\ 1 & 2 & 0 \end{array} \right| = 5, \quad \widetilde {x} _ {2} = \frac {1}{- 1} \left| \begin{array}{c c c} 1 & 1 & - 1 \\ 0 & 1 & 1 \\ - 1 & 1 & 0 \end{array} \right| = 3,
$$

$$
\widetilde {x} _ {3} = \frac {1}{- 1} \left| \begin{array}{r r r} 1 & 0 & 1 \\ 0 & - 1 & 1 \\ - 1 & 2 & 1 \end{array} \right| = 4.
$$

On a donc $\mathcal { S } = \left\{ ( 5 , 3 , 4 ) \right\}$ 

2 . Soit $\mathrm { j } = \mathrm { e } ^ { 2 \mathrm { i } \pi / 3 }$ • Considérons dans (['. le système $3 \times 3$ suivant : 

$$
\left\{ \begin{array}{c c c c c c c} x _ {1} & + & x _ {2} & + & x _ {3} & = & j \\ x _ {1} & + & j   x _ {2} & + & j ^ {2} x _ {3} & = & j \\ x _ {1} & + & j ^ {2} x _ {2} & + & j   x _ {3} & = & j \end{array} \right. \quad \text {ou} \quad \left| \begin{array}{c c c} 1 & 1 & 1 \\ 1 & j & j ^ {2} \\ 1 & j ^ {2} & j \end{array} \right| = 3 j (j - 1) \neq 0.
$$

C 'est aussi un système de Cramer. Son unique solution $( \widetilde { x } _ { 1 } , \widetilde { x } _ { 2 } , \widetilde { x } _ { 3 } )$ appartient à $\mathbb { C } ^ { 3 }$ . On obtient : 

$$
\widetilde {x} _ {1} = \frac {1}{3 \mathrm{j} (\mathrm{j} - 1)} \left| \begin{array}{c c c} \mathrm{j} & 1 & 1 \\ \mathrm{j} & \mathrm{j} & \mathrm{j} ^ {2} \\ \mathrm{j} & \mathrm{j} ^ {2} & \mathrm{j} \end{array} \right| = \frac {1}{3 \mathrm{j} (\mathrm{j} - 1)} \big (3 \mathrm{j} ^ {2} (\mathrm{j} - 1) \big) = \mathrm{j}.
$$

Les valeurs de $\widetilde { x } _ { 2 }$ et $\widetilde { x } _ { 3 }$ s 'obtiennent plus facilement. En efet , 

$$
\widetilde {x} _ {2} = \frac {1}{3 \mathrm{j} (\mathrm{j} - 1)} \left| \begin{array}{l l l} 1 & \mathrm{j} & 1 \\ 1 & \mathrm{j} & \mathrm{j} ^ {2} \\ 1 & \mathrm{j} & \mathrm{j} \end{array} \right| = 0 \quad \text {et} \quad \widetilde {x} _ {3} = \frac {1}{3 \mathrm{j} (\mathrm{j} - 1)} \left| \begin{array}{l l l} 1 & 1 & \mathrm{j} \\ 1 & \mathrm{j} & \mathrm{j} \\ 1 & \mathrm{j} ^ {2} & \mathrm{j} \end{array} \right| = 0
$$

puisque dans l'expression du déterminant donnant $\widetilde { x } _ { 2 }$ (respectivement donnant $\widetilde { x } _ { 3 } )$ , la deuxième colonne (resp . la troisième colonne) est un multiple de la première colonne. On a donc $\mathcal { S } = \left\{ ( \mathrm { j } , 0 , 0 ) \right\}$ 

## 11.4 Résolution d'un système linéaire

Nous reprenons ici l'étude générale d'un système linéaire de n équations à $p$ nconnues et à coeficients dans OC, d'équation matricielle 

$$
(\mathrm{EM}) \quad \mathrm{AX} = \mathrm{B}.
$$

Nous insistons sur le fait que les deux entiers n et p ne sont pas nécessairement< égaux. Ainsi, le système considéré pourra être sousabondant (cas où> $n < p )$ ou surabondant (cas où $n > p )$ et, pour ces deux cas, la matrice A sera rectangulaire et les deux matrices-colonnes $\mathbf { X } ,$ B ne possèderont pas le même nombre de lignes . Le système considéré pourra aussi être carré. Dans ce cas , la matrice A sera elle-même carrée et les deux matrices-colonnes $\mathrm { X , }$ B possèderont le même nombre de lignes. Attention, rappelons qu'un système carré n'est pas nécessai rement de Cramer. Pour qu'il le soit , il lui reste à vérifier une condition sur son rang (voir la définition 1 1 . 1 3 , page 52 1 ) . 

Conformément à ce qui a été fait dans les paragraphes précédents, nous utiliserons souvent l'équivalence entre l 'équation matricielle (EM) et l 'équation vectorielle 

$$
\text {(EV)} \quad f (\boldsymbol {x}) = \boldsymbol {b}.
$$

## 11.4.1 Compatibilité d'un système linéaire

DÉFINITION l l . l 4 Soient $\mathrm { A } \in \mathrm { M } _ { n , p } ( \mathbb { K } ) , \mathrm { X } \in \mathrm { M } _ { p , 1 } ( \mathbb { K } )$ et $\mathbf { B } \in \mathrm { M } _ { n , 1 } ( \mathbb { K } )$ . On note $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { p }$ les colonnes de la matrice rectangulaire A . Le système linéaire d 'équation matricielle $ { \mathrm { A X } } =  { \mathrm { B } }$ est dit compatible si 

$$
\operatorname{rg} \bigl (\mathrm{C} _ {1}, \mathrm{C} _ {2}, \dots , \mathrm{C} _ {p}, \mathrm{B} \bigr) = \operatorname{rg} \bigl (\mathrm{C} _ {1}, \mathrm{C} _ {2}, \dots , \mathrm{C} _ {p} \bigr).
$$

D'après ce que nous avons déjà vu à la fin du paragraphe 1 1 .2 . 3 , l 'interprétation vectorielle que l'on peut donner $\grave { \mathbf { a } }$ un système linéaire compatible est évidente. Si on note $e _ { 1 } , e _ { 2 } , \ldots , e _ { p }$ les vecteurs de la base canonique de l'espace de départp, $\mathbb { K } ^ { p }$ alors, pour $j$ variant de 1 ${ \dot { \mathsf { a } } } \ p ,$ la colonne $\mathrm { C } _ { j }$ est constituée des coordonnées du vecteur $f ( e _ { j } )$ dans la base canonique de l'espace d'arrivée $\mathbb { K } ^ { n }$ . Dire que le système linéaire d'équation matricielle $\mathrm { A X } = \mathrm { B }$ est compatible revient donc $\grave { \mathbf { a } }$ écrire que 

$$
\operatorname{rg} \bigl (f (\boldsymbol {e} _ {1}), f (\boldsymbol {e} _ {2}), \dots , f (\boldsymbol {e} _ {p}), \boldsymbol {b} \bigr) = \operatorname{rg} \bigl (f (\boldsymbol {e} _ {1}), f (\boldsymbol {e} _ {2}), \dots , f (\boldsymbol {e} _ {p}) \bigr),
$$

<sup>o</sup>u, de manière équivalente, que $\pmb { b } \in$ lm $f$ . La propriété de compatibilité du <sup>s</sup>ystème d'équation matricielle $ { \mathrm { A X } } =  { \mathrm { B } }$ signifie donc que $b \in$ lm $f$ , autrement <sup>di</sup>t que (EV) est possible. Elle nous assure ainsi l'existence d'au moins une solution. 

## 11.4.2 Le théorème de Rouché-Fontené

Le point de départ à l'étude d 'un système linéaire de type $( n , p )$ est le calcul de son rang. Notons-le r. Rappelons que $r \leqslant n$ et $r \leqslant p .$ Nous allons considérer< successivement les trois cas suivants :< $\textstyle r = n = p$ (cas 1 ) , $\textstyle r = n < p$ (cas 2) et $r < n$ (cas 3) . Rappelons que, d'après le théorème du rang, 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) = p - r.
$$

Procédons à l 'étude des cas. 

- Cas 1 : $r = n = p .$ 

Lorsque $r = n = p ,$ , <sub>le</sub> <sub>système</sub> <sub>linéaire</sub> <sub>est</sub> <sub>de</sub> <sub>Cramer.</sub> <sub>Ce</sub> <sub>premier</sub> <sub>cas</sub> <sub>a</sub> fait l 'objet du paragraphe 1 1 .3 dans son intégralité. Quel que soit le vecteur b de $\mathbb { K } ^ { n }$ , l'équation vectorielle admet une unique solution (voir la proposi tion 1 1 . 8) . 

<sub>-</sub> <sub>Cas</sub> <sub>2</sub> : <sub>r</sub> <sub>=</sub> n p. 

Nous considérons maintenant le cas où le rang est égal au nombre des équa-< tions $( r = n )$ et où le système est sousabondant $( n < p )$ . <sub>Remarquons</sub> <sub>que</sub> le cas où $n = p ,$ que nous excluons ici, correspond au cas 1 précédent. Du point de vue vectoriel, la condition $r = n$ signifie que 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) = \dim_ {\mathbb {K}} (\mathbb {K} ^ {n})
$$

ou, de manière équivalente, que lm $f = \mathbb { K } ^ { n }$ ou encore que f est surjective. Ainsi, quel que soit le vecteur b de $\mathbb { K } ^ { n }$ , l'équation vectorielle admet non <sub>seulement</sub> <sub>toujours</sub> <sub>une</sub> <sub>solution</sub> <sub>(le</sub> <sub>système</sub> <sub>est</sub> <sub>compatible</sub> : ${ \mathcal { S } } \neq \emptyset )$ mais, en plus, il y en a une infinité puisque 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) = p - n > 0.
$$

Une solution est donc un vecteur de $\mathbb { K } ^ { p }$ dépendant de $p - n$ paramètre(s) . 

- Cas 3 : $r < n$ 

Considérons à présent le cas où le rang est strictement inférieur au nombre< des équations $( r < n )$ . Remarquons que pour ce troisième cas, le système peut être surabondant, sousabondant ou même carré. En revenant au point< de vue vectoriel, la condition $r < n$ signifie que 

$$
\dim_ {\mathbb {K}} (\operatorname{Im} f) <   \dim_ {\mathbb {K}} (\mathbb {K} ^ {n})
$$

ou, de manière équivalente, que lm $f \subset \mathbb { K } ^ { n }$ avec lm $f \neq \mathbb { K } ^ { n }$ , ou encore que f n 'est pas surjective. On ne peut résoudre l 'équation vectorielle que si b appartient à lm f . Il faut par conséquent envisager les deux cas suivants. 

· Si b rf- lm f (c'est-à-dire si le système est incompatible) alors il n'y a pas de solution $( S = \emptyset )$ 

· Si b E lm / (c'est-à-dire si le système est compatible) alors il y <sup>a</sup> <sup>au</sup> moins une solution et elle dépend de $p - r$ paramètre(s) puisque 

$$
\dim_ {\mathbb {K}} (\operatorname{Ker} f) = p - r.
$$

Cette solution est peut-être l 'unique solution (c 'est le cas si $p = r$ , ce qu signifie que f est injective puisque dimoc (Ker> $f ) = 0 )$ . Il y en a peut-être une infinité (c 'est le cas si $p > r )$ . Tout dépend donc de la valeur de $p - r$ 

On résume ces trois situations dans le théorème suivant . 

THÉORÈME 11.1 (de Rouché-Fontené $^{(12)}$ )

Considérons un système linéaire (S) de n équations à p inconnues, à coefficients dans K et de rang r. Trois cas sont possibles.

- Si r = n = p alors (S) est de Cramer. Il admet une unique solution.

- Si r = n < p alors (S) admet une infinité de solutions et ce quels que soient les seconds membres.

- Si r < n alors (S) admet au moins une solution si et seulement si, le système est compatible. Dans le cas où (S) est compatible, il possède une unique solution lorsque r = p ; il en possède une infinité lorsque r < p. 

Il ressort de ce théorème que le point de départ à l'étude de n'importe que système linéaire, qu 'il soit sousabondant, surabondant ou carré, est le calcul de son rang. Il est à noter que si le théorème de Rouché-Fontené ofre l'avantage de donner une vue synthétique pour la résolution d 'un système linéaire, il ne nous donne en revanche aucune stratégie pour savoir si un système est compatible ou non, et , le cas échéant, aucune technique pour résoudre ce système. La méthode d'élimination de Gauss, présentée au paragraphe suivant , va remédier à ce manque. 

## 11.4.3 Méthode d'élimination de Gauss

La méthode d'élimination de Gauss (appelée aussi méthode du pivot de Gauss) est une méthode de résolution systématique d 'un système linéaire de type $( n , p )$ de la forme 

$$
\left\{ \begin{array}{r c l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 p} x _ {p} & = & b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \ldots + a _ {2 p} x _ {p} & = & b _ {2} \\ & \vdots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + a _ {n p} x _ {p} & = & b _ {n} \end{array} \right.\tag{S}
$$

d'inconnues les scalaires $x _ { 1 } , x _ { 2 } , \ldots , x _ { p }$ de OC. Elle permet une discussion sur l'existence éventuelle d'une solution, suivie, dans le cas où l'existence est établie, d'un calcul de sa forme générale. La méthode se décompose en deux étapes : une première étape dite d'élimination, suivie (éventuellement) d'une seconde étape dite de remontée. 

G AUSS, Karl Friedrich ( 1 777, Brunswick - 1855, Gottingen) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/070cc2ec7c473c5ae9913808a1061dc904575524454ac713a11cf69a7850608f.jpg)


Illustre mathématicien et physicien , il était surnommé par ses pairs Prince des mathématiciens. Son œuvre est considérable. La paternité de la méthode qui porte son nom, revient ini tialement au mathématicien chinois Liu Hui (200 ans av<sub>ant</sub> notre ère) qui en exposa en quelques phrases les princi<sub>pes</sub> dans son livre Neuf chapitres sur la science du calcul. Gaus<sub>s</sub> s'en inspira lorsqu 'il étudia l 'orbite de l'astéroïde Pallas, la-à quelle étude le conduisit la résolution d'un système de sixà équations six inconnues. 

## <sup>É</sup>tape d'élimination

Cette première étape vise à écrire le système linéaire (S) , que nous qualifions de système initial, sous une forme échelonnée. Pour y arriver, la manière de procéder est identique à celle de la méthode des zéros échelonnés, à l'exception du fait que nous opérons cette fois-ci directement sur les équations du système. La méthode des zéros échelonnés a été détaillée au chapitre 8. Nous ne la rappelons pas . On désigne par $\operatorname { E } _ { 1 } , \operatorname { E } _ { 2 } , \ldots , \operatorname { E } _ { n }$ les équations du système initial, et par $\mathrm { C } _ { 1 } , \mathrm { C } _ { 2 } , \ldots , \mathrm { C } _ { p }$ les colonnes de la matrice associée à ce système. Le passage du système initial au système échelonné s 'efectue en utilisant les opérations élémentaires suivantes : 

- multiplication d'une équation $\mathrm { E } _ { k }$ par un scalaire non nul, ce que nous notons $\mathrm { E } _ { k } \gets \alpha \mathrm { E } _ { k }$ avec $\alpha \in \mathbb { K } ^ { \ast }$ , 

<sub>- addition</sub> <sub>d'un</sub> <sub>multiple</sub> <sub>d'une</sub> <sub>équation</sub> Ek' <sub>à</sub> <sub>une</sub> <sub>autre</sub> <sub>équation</sub> $\mathrm { E } _ { k }$ , <sub>ce</sub> <sub>que</sub> nous notons $\operatorname { E } _ { k } \longleftarrow \operatorname { E } _ { k } + \alpha \operatorname { E } _ { k ^ { \prime } }$ avec $\alpha \in \mathbb { K }$ , 

- échange des équations $\mathrm { E } _ { k }$ et $\operatorname { E } _ { k ^ { \prime } }$ , <sub>ce</sub> <sub>que</sub> <sub>nous</sub> <sub>notons</sub> $\mathbf { E } _ { k } \longleftrightarrow \mathbf { E } _ { k ^ { \prime } }$ , <sub>et/ou</sub> <sub>des</sub> colonnes $\mathrm { C } _ { k }$ et $\mathrm { C } _ { k ^ { \prime } }$ , <sub>ce</sub> <sub>que</sub> <sub>nous</sub> <sub>notons</sub> $\mathrm { C } _ { k } \longleftrightarrow \mathrm { C } _ { k ^ { \prime } }$ 

Il est facile de vérifier que le système échelonné est équivalent au système initial Supposons par exemple que le rang r du système initial soit strictement inférieur au nombre de lignes et au nombre de colonnes. A l 'issue de l'étape d 'élimination, on aura le système échelonné de type $( n , p )$ suivant : 

$$
\left\{ \begin{array}{r c l} a _ {1 1} ^ {\prime} x _ {1} ^ {\prime} + a _ {1 2} ^ {\prime} x _ {2} ^ {\prime} + \ldots + a _ {1 r} ^ {\prime} x _ {r} ^ {\prime} + \ldots + a _ {1 p} ^ {\prime} x _ {p} ^ {\prime} & = & b _ {1} ^ {\prime} \\ a _ {2 2} ^ {\prime} x _ {2} ^ {\prime} + \ldots + a _ {2 r} ^ {\prime} x _ {r} ^ {\prime} + \ldots + a _ {2 p} ^ {\prime} x _ {p} ^ {\prime} & = & b _ {2} ^ {\prime} \\ \ddots & \vdots \\ a _ {r r} ^ {\prime} x _ {r} ^ {\prime} + \ldots + a _ {r p} ^ {\prime} x _ {p} ^ {\prime} & = & b _ {r} ^ {\prime} \\ 0 & = & b _ {r + 1} ^ {\prime} \\ & \vdots \\ 0 & = & b _ {n} ^ {\prime} \end{array} \right.\tag{S'}
$$

où les scalaires $a _ { 1 1 } ^ { \prime } , a _ { 2 2 } ^ { \prime } , . . . , a _ { r r } ^ { \prime }$ sont tous non nuls et où $x _ { 1 } ^ { \prime } , x _ { 2 } ^ { \prime } , \ldots , x _ { p } ^ { \prime }$ correspondent à une permutation éventuelle des inconnues. Bien sûr, en l'absence de permutation des colonnes, $x _ { 1 } ^ { \prime } = x _ { 1 } , x _ { 2 } ^ { \prime } = x _ { 2 } , . . . , x _ { p } ^ { \prime } = x _ { p }$ · On désigne par $\operatorname { E } _ { 1 } ^ { \prime } , \ \operatorname { E } _ { 2 } ^ { \prime } , \ \ldots , \ \operatorname { E } _ { n } ^ { \prime }$ les équations du nouveau système. Les équations $\mathrm { E } _ { r + 1 } ^ { \prime } , \ \cdot \cdot ,$ $\mathbb { E } _ { n } ^ { \prime }$ ne contiennent pas d'inconnue : $0 = b _ { r + 1 } ^ { \prime } , . . . , 0 = b _ { n } ^ { \prime }$ . Elles traduisent la compatibilité ou l'incompatibilité du système. 

- Si pour au moins l 'une d 'entre elles , disons la R-ième où $\ell \in \{ r + 1 , \ldots , n \}$ le scalaire $b _ { \ell } ^ { \prime }$ est non nul alors l'égalité $0 = b _ { \ell } ^ { \prime }$ est absurde, ce qui signifie que le système n'est pas compatible. On vérifie en efet que l 'on a : 

$$
\operatorname{rg} \left(\mathrm{C} _ {1} ^ {\prime}, \mathrm{C} _ {2} ^ {\prime}, \dots , \mathrm{C} _ {p} ^ {\prime}\right) = r \quad \text {et} \quad \operatorname{rg} \left(\mathrm{C} _ {1} ^ {\prime}, \mathrm{C} _ {2} ^ {\prime}, \dots , \mathrm{C} _ {p} ^ {\prime}, \mathrm{B} ^ {\prime}\right) \geqslant r + 1
$$

où $\mathrm { C } _ { 1 } ^ { \prime } , \mathrm { C } _ { 2 } ^ { \prime } , \ldots , \mathrm { C } _ { p } ^ { \prime }$ désignent les colonnes de la matrice associée au système échelonné et où $\dot { \mathrm { B ^ { \prime } } }$ désigne le second membre. Il n'y a donc pas de solution : $s = \emptyset$ 

- Si $b _ { i } ^ { \prime } = 0$ pour tout $i \in \{ r + 1 , \ldots , n \}$ alors les équations $\mathbf { E } _ { r + 1 } ^ { \prime } , \ldots , \mathbf { E } _ { n } ^ { \prime }$ sont toutes triviales (de la forme $0 = 0 )$ , ce qui signifie que le système est compatible puisque l'on a, cette fois-ci : 

$$
\operatorname{rg} \bigl (\mathrm{C} _ {1} ^ {\prime}, \mathrm{C} _ {2} ^ {\prime}, \ldots , \mathrm{C} _ {p} ^ {\prime} \bigr) = r = \operatorname{rg} \bigl (\mathrm{C} _ {1} ^ {\prime}, \mathrm{C} _ {2} ^ {\prime}, \ldots , \mathrm{C} _ {p} ^ {\prime}, \mathrm{B} ^ {\prime} \bigr).
$$

Il possède au moins une solution. On sait que la forme générale d'une solu-p - tion est un vecteur de $\mathbb { K } ^ { p }$ , dépendant de $p - r$ para.mètre(s) . Pour l'obtenir, on commence par résoudre le système $( \mathbf { S } ^ { \prime \prime } )$ de type $( r , r )$ donné ci après, obtenu à partir de $( \mathbf { S } ^ { \prime } )$ en supprimant les équations triviales $\mathbf { E } _ { r + 1 } ^ { \prime } , \ldots , \mathbf { E } _ { n } ^ { \prime }$ (qualifiées de non principales ou de secondaires) et en faisant passer aux seconds membres dans les équations $\mathbf { E } _ { 1 } ^ { \prime } , \mathbf { E } _ { 2 } ^ { \prime } , \ldots , \mathbf { E } _ { r } ^ { \prime }$ (qualifiées de principales) les termes comportant les scalaires $x _ { r + 1 } ^ { \prime } , \ldots , x _ { p } ^ { \prime }$ . Le système $( \mathbf { S } ^ { \prime \prime } )$ s 'écrit alors : 

$$
(\mathrm{S} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l} a _ {1 1} ^ {\prime} x _ {1} ^ {\prime} + a _ {1 2} ^ {\prime} x _ {2} ^ {\prime} + \ldots + a _ {1 r} ^ {\prime} x _ {r} ^ {\prime} & = & b _ {1} ^ {\prime \prime} \\ a _ {2 2} ^ {\prime} x _ {2} ^ {\prime} + \ldots + a _ {2 r} ^ {\prime} x _ {r} ^ {\prime} & = & b _ {2} ^ {\prime \prime} \\ \ddots & \vdots \\ a _ {r r} ^ {\prime} x _ {r} ^ {\prime} & = & b _ {r} ^ {\prime \prime} \end{array} \right.
$$

où les scalaires $x _ { 1 } ^ { \prime } , x _ { 2 } ^ { \prime } , \ldots , x _ { r } ^ { \prime }$ sont les inconnues (dites principales) et où les seconds membres $b _ { 1 } ^ { \prime \prime } , b _ { 2 } ^ { \prime \prime } , \ldots , b _ { r } ^ { \prime \prime }$ sont définis comme suit : 

$$
\begin{array}{r c l} b _ {1} ^ {\prime \prime} & = & b _ {1} ^ {\prime} - (a _ {1, r + 1} ^ {\prime} x _ {r + 1} ^ {\prime} + \ldots + a _ {1 p} ^ {\prime} x _ {p} ^ {\prime}), \\ b _ {2} ^ {\prime \prime} & = & b _ {2} ^ {\prime} - (a _ {2, r + 1} ^ {\prime} x _ {r + 1} ^ {\prime} + \ldots + a _ {2 p} ^ {\prime} x _ {p} ^ {\prime}), \\ & \vdots & \\ b _ {r} ^ {\prime \prime} & = & b _ {r} ^ {\prime} - (a _ {r, r + 1} ^ {\prime} x _ {r + 1} ^ {\prime} + \ldots + a _ {r p} ^ {\prime} x _ {p} ^ {\prime}). \end{array}
$$

Les $p - r$ scalaires $x _ { r + 1 } ^ { \prime } , \ldots , x _ { p } ^ { \prime }$ apparaissent uniquement dans les seconds membres $b _ { 1 } ^ { \prime \prime } , b _ { 2 } ^ { \prime \prime } , \ldots , b _ { r } ^ { \prime \prime }$ et sont maintenant traités comme des paramètres (ils sont qualifiés d'inconnues non principales) . Le système $( \mathbf { S } ^ { \prime \prime } )$ est de Cramer car 

$$
\left| \begin{array}{c c c c} a _ {1 1} ^ {\prime} & a _ {1 2} ^ {\prime} & & a _ {1 r} ^ {\prime} \\ 0 & a _ {2 2} ^ {\prime} & & a _ {2 r} ^ {\prime} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & a _ {r r} ^ {\prime} \end{array} \right| = \prod_ {i = 1} ^ {r} a _ {i i} ^ {\prime} \neq 0
$$

car $a _ { 1 1 } ^ { \prime } \neq 0 , \ldots , a _ { r r } ^ { \prime } \neq 0$ . Il possède donc une unique solution. C 'est un vec-p teur de $\mathbb { K } ^ { r }$ dont chacune des coordonnées va dépendre des $p - r$ paramètre<sub>s</sub> $x _ { r + 1 } ^ { \prime } , \ldots , x _ { p } ^ { \prime }$ 

## Étape de remontée

Le système $( \mathbf { S } ^ { \prime \prime } )$ obtenu à l 'issue de l'étape d'élimination est un système triangulaire supérieur dont la résolution s'efectue en partant de la dernière équation, puis en remontant jusqu'à la première équation. En efet, de la dernièr<sub>e</sub> équation $a _ { r r } ^ { \prime } x _ { r } ^ { \prime } = b _ { r } ^ { \prime \prime }$ , il vient immédiatement : 

$$
x _ {r} ^ {\prime} = \frac {b _ {r} ^ {\prime \prime}}{a _ {r r} ^ {\prime}}
$$

puisque $a _ { r r } ^ { \prime } \neq 0$ . On injecte alors ce résultat dans l'avant-dernière équation 

$$
a _ {r - 1, r - 1} ^ {\prime} x _ {r - 1} ^ {\prime} + a _ {r - 1, r} ^ {\prime} x _ {r} ^ {\prime} = b _ {r - 1} ^ {\prime \prime},
$$

dont on déduit, puisque $a _ { r - 1 , r - 1 } ^ { \prime } \neq 0$ 

$$
x _ {r - 1} ^ {\prime} = \frac {b _ {r - 1} ^ {\prime \prime} - a _ {r - 1 , r} ^ {\prime} x _ {r} ^ {\prime}}{a _ {r - 1 , r - 1} ^ {\prime}}.
$$

En procédant comme cela en remontant jusqu'à la première équation 

$$
a _ {1 1} ^ {\prime} x _ {1} ^ {\prime} + a _ {1 2} ^ {\prime} x _ {2} ^ {\prime} + a _ {1 3} ^ {\prime} x _ {3} ^ {\prime} + \ldots + a _ {1 r} ^ {\prime} x _ {r} ^ {\prime} = b _ {1} ^ {\prime \prime},
$$

on obtient finalement, puisque $a _ { 1 1 } ^ { \prime } \neq 0$ 

$$
x _ {1} ^ {\prime} = \frac {b _ {1} ^ {\prime \prime} - \left(a _ {1 2} ^ {\prime} x _ {2} ^ {\prime} + a _ {1 3} ^ {\prime} x _ {3} ^ {\prime} + \ldots + a _ {1 r} ^ {\prime} x _ {r} ^ {\prime}\right)}{a _ {1 1} ^ {\prime}}.
$$

A l 'issue de cette étape de remontée, les inconnuesp $x _ { 1 } ^ { \prime } , \ \ldots , \ x _ { r } ^ { \prime }$ s 'expriment en fonction des $p - r .$ inconnues $x _ { r + 1 } ^ { \prime } , \ldots , x _ { p } ^ { \prime }$ que l 'on a traitées comme des paramètres . 

## 11.4.4 Illustration avec des exemples

## Étude d'un système sousabondant

Considérons dans IR le système linéaire $3 \times 5$ suivant : 

$$
\begin{array}{r l} \left(\mathrm{S} _ {1}\right) & \left\{ \begin{array}{c c c c c c c c c c c} 2 x _ {1} & - & 3 x _ {2} & + & x _ {3} & + & 6 x _ {4} & - & 6 x _ {5} & = & 3 \\ 2 x _ {1} & - & 2 x _ {2} & + & 2 x _ {3} & + & 4 x _ {4} & - & 6 x _ {5} & = & 4 \\ - 2 x _ {1} & + & 4 x _ {2} & + & x _ {3} & - & 8 x _ {4} & + & 3 x _ {5} & = & 0 \end{array} \right. \end{array}
$$

où les inconnues sont les réelsp $x _ { 1 } , x _ { 2 } , x _ { 3 } , x _ { 4 }$ et $\scriptstyle { \boldsymbol { \mathscr { x } } } _ { 5 }$ . Dans cet exemple , $n = 3$ et $p = ~ 5$ <sub>.</sub> <sub>C 'est</sub> <sub>un</sub> <sub>système</sub> <sub>sousabondant</sub> (<sub>il</sub> <sub>possède</sub> <sub>plus</sub> <sub>d'inconn</sub>ues que d 'équations) . Utilisons la méthode d'élimination de Gauss. Remarquons q<sup>ue</sup> nous ne nous soucions pas de savoir, a priori, dans quel cas du théorème <sup>de</sup> 

Rouché-Fontené nous sommes puisque l'on sait que cela va nous être donné par <sub>la</sub> méthode d'élimination de Gauss. Néanmoins, nous pouvons remarquer que <sub>le</sub> système n'étant pas carré, le cas 1 du théorème de Rouché-Fontené est à <sub>ex</sub>clure. En revanche, les cas 2 et 3 sont à envisager. 

En efectuant à partir du système linéaire $\left( \mathbf { S } _ { 1 } \right)$ les deux opérations élémentaires $\mathrm { E } _ { 2 } \longleftarrow \mathrm { E } _ { 2 } - \mathrm { E } _ { 1 } , \mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } + \mathrm { E } _ { 1 }$ , puis l 'opération élémentaire $\mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - \mathbf { E } _ { 2 }$ <sub>o</sub>n obtient le système échelonné : 

$$
(\mathrm{S} _ {1} ^ {\prime}) \quad \left\{ \begin{array}{r r r r r r r r r r r} 2 x _ {1} & - & 3 x _ {2} & + & x _ {3} & + & 6 x _ {4} & - & 6 x _ {5} & = & 3 \\ & & x _ {2} & + & x _ {3} & - & 2 x _ {4} & & & = & 1 \\ & & & & x _ {3} & & & - & 3 x _ {5} & = & 2 \end{array} \right..
$$

Son rang est égal à $\textbf { 3 } ( r = 3 )$ . Nous nous situons donc dans le deuxième cas du théorème de Rouché-Fontené : le système linéaire $\left( \mathbf { S } _ { 1 } \right)$ possède une infinité de solutions. La forme générale d'une solution est un vecteur dep $\mathbb { R } ^ { 5 }$ , dépendant de $p - r = 5 - 3 = 2$ paramètres . Elle s'obtient facilement à partir du système échelonné $( \mathbf { S } _ { 1 } ^ { \prime } )$ en conservant toutes les équations (elles sont toutes principales) , en prenant $x _ { 1 } , \ x _ { 2 }$ , X3 comme inconnues principales et en faisant passer aux seconds membres les termes comportant les deux inconnues non principales $x _ { 4 }$ et $\boldsymbol { x } _ { 5 }$ , autrement dit en résolvant le système linéaire $3 \times 3$ suivant : 

$$
(\mathrm{S} _ {1} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l r c l r c l} 2 x _ {1} & - & 3 x _ {2} & + & x _ {3} & = & 3 - 6 x _ {4} + 6 x _ {5} \\ & & x _ {2} & + & x _ {3} & = & 1 + 2 x _ {4} \\ & & & & x _ {3} & = & 2 + 3 x _ {5} \end{array} \right.
$$

où <sub>les</sub> <sub>inconnues</sub> <sub>sont</sub> <sub>maintenant</sub> $x _ { 1 } , x _ { 2 }$ et $x _ { 3 }$ et où $x _ { 4 }$ et $\scriptstyle { \boldsymbol { \mathscr { X } } } 5$ sont traités comme des paramètres. C 'est un système de Cramer. Il possède une unique solution. De $( \mathbf { S } _ { 1 } ^ { \prime \prime } )$ on $\mathbf { a } : x _ { 3 } = 2 + 3 x _ { 5 }$ , puis $x _ { 2 } = - 1 + 2 x _ { 4 } - 3 x _ { 5 }$ et enfin $x _ { 1 } = - 1 - 3 x _ { 5 }$ Il convient maintenant de revenir à l a solution d u système $\left( \mathbf { S } _ { 1 } \right)$ initial . C 'est un vecteur de $\mathbb { R } ^ { 5 }$ de la forme 

$$
\left(x _ {1}, x _ {2}, x _ {3}, x _ {4}, x _ {5}\right) = \left(- 1 - 3 x _ {5}, - 1 + 2 x _ {4} - 3 x _ {5}, 2 + 3 x _ {5}, x _ {4}, x _ {5}\right)
$$

où <sub>chacun</sub> <sub>des</sub> <sub>deux</sub> <sub>paramètres</sub> $x _ { 4 }$ et $x _ { 5 }$ parcourt l'ensemble R On a : 

$$
\mathcal {S} = \left\{\left(- 1 - 3 x _ {5}, - 1 + 2 x _ {4} - 3 x _ {5}, 2 + 3 x _ {5}, x _ {4}, x _ {5}\right) \text {avec} x _ {4} \in \mathbb {R} \text {et} x _ {5} \in \mathbb {R} \right\}
$$

Il a une infinité de solutions . 

Remarque On peut aussi développer l'expression générale d'une solution du système linéaire $\left( \mathbf { S } _ { 1 } \right)$ comme suit : 

$$
\begin{array}{l} (- 1 - 3 x _ {5}, - 1 + 2 x _ {4} - 3 x _ {5}, 2 + 3 x _ {5}, x _ {4}, x _ {5}) \\ = (- 1, - 1, 2, 0, 0) + x _ {4} (0, 2, 0, 1, 0) + x _ {5} (- 3, - 3, 3, 0, 1), \end{array}
$$

ce qui permet de réécrire l'ensemble $s$ sous la forme 

$$
\mathcal {S} = \left\{\widetilde {\boldsymbol {x}} + \boldsymbol {v} \mid \boldsymbol {v} \in \operatorname{Ker} f \right\}
$$

avec $\pmb { \tilde { x } } = ( - 1 , - 1 , 2 , 0 , 0 )$ et Ker $f = \mathrm { V e c t } \left( ( 0 , 2 , 0 , 1 , 0 ) , ( - 3 , - 3 , 3 , 0 , 1 ) \right)$ <sub>.</sub> A titre de vérification, on s'assurera que $( - 1 , - 1 , 2 , 0 , 0 )$ est bien une soluti<sub>on</sub> particulière du système linéaire $\left( \mathbf { S } _ { 1 } \right)$ et que $( 0 , 2 , 0 , 1 , 0 )$ et $( - 3 , - 3 , 3 , 0 , 1 )$ sont bien deux solutions (linéairement indépendantes) du système linéaire homogèn<sub>e</sub> associé à (8 1 ) . 

## Étude d'un système carré

Reprenons l'exemple du système linéaire réel $3 \times 3$ dont nous avions étudi<sub>é</sub> l'équation vectorielle au paragraphe 1 1 .2.3 en page 520. Il $\mathbf { s } { \ ' } \mathrm { e c r i t }$ 

$$
\left(\mathrm{S} _ {2}\right) \quad \left\{ \begin{array}{c c c c c c c} x _ {1} & + & x _ {2} & & & = & m \\ & & x _ {2} & + & x _ {3} & = & 2 \\ x _ {1} & + & 2 x _ {2} & + & x _ {3} & = & 3 \end{array} \right.
$$

où les réels $x _ { 1 } , \ x _ { 2 }$ et X3 sont les inconnues et où m est un paramètre réelp Dans cet exemple, $n = p = 3 .$ . Le système linéaire $\left( \mathbf { S } _ { 2 } \right)$ est un système carré (i possède autant d'équations que d'inconnues) , ce qui exclut le cas 2 du théorème de Rouché-Fontené. Nous remarquons que son rang r est au moins égal à deux puisque l 'on peut extraire une sous-matrice $2 \times 2$ de déterminant non nul (c'est immédiat) et il est facile de vérifier que le rang n 'est pas égal à 3 car 

$$
\left| \begin{array}{c c c} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 2 & 1 \end{array} \right| = 0.
$$

La méthode d'élimination de Gauss va nous confirmer ce résultat. Écrivons $( \mathsf { S } _ { 2 } )$ sous une forme échelonnée. En efectuant à partir du système $\left( \mathbf { S } _ { 2 } \right)$ l'opération élémentaire $\mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - \mathbf { E } _ { 1 }$ , puis $\mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - \mathbf { E } _ { 2 }$ , on obtient le système échelonné : 

$$
(\mathrm{S} _ {2} ^ {\prime}) \quad \left\{ \begin{array}{r c c c c c c c} x _ {1} & + & x _ {2} & & & = & m \\ & & x _ {2} & + & x _ {3} & = & 2 \\ & & & & 0 & = & 1 - m \end{array} \right..
$$

Nous retrouvons que le rang est égal à $ { 2 } ( r = 2 )$ . Nous sommes donc dans le troisième cas du théorème de Rouché-Fontené (le rang est strictement inférieur au nombre d 'équations) . Une condition nécessaire et sufisante pour que le système linéaire $\left( \mathbf { S } _ { 2 } \right)$ admette au moins une solution est qu'il soit compatible. La discussion porte alors sur les valeurs du réel $m _ { * }$ 

<sub>- Si m</sub> -j. <sub>1</sub> <sub>alors</sub> <sub>la</sub> <sub>dernière</sub> <sub>égalité</sub> <sub>du</sub> <sub>système</sub> $\left( \mathbf { S } _ { 2 } ^ { \prime } \right)$ est absurde, ce qui traduit l 'incompatibilité du système. Il $\mathbf { n } ^ { \prime } \mathbf { y }$ a donc pas de solution : ${ \mathcal { S } } = \emptyset$ 

- Si m 1 alors la dernière égalité est triviale $( 0 = 0 )$ e t l e système est compatible. Il admet au moins une solution. La forme générale d'une solutionp dépendant de $p - r = 3 - 2 = 1$ paramètre, il en existe en fait une infinité. Éliminons la troisième équation de $\left( \mathbf { S } _ { 2 } ^ { \prime } \right)$ et faisons passer aux seconds membres les termes comportant l'unique inconnue non principale $x _ { 3 }$ dans les deux premières équations. $\mathrm { O n }$ obtient le système linéaire $2 \times 2$ (c'est un système de Cramer) suivant : 

$$
\begin{array}{r l} \left(\mathrm{S} _ {2} ^ {\prime \prime}\right) & \left\{ \begin{array}{l c r c l} x _ {1} & + & x _ {2} & = & 1 \\ & & x _ {2} & = & 2 - x _ {3} \end{array} \right. \end{array}
$$

où $x _ { 1 }$ et $x _ { 2 }$ sont les inconnues et où X3 est traité comme un paramètre. De $( \mathbf { S } _ { 2 } ^ { \prime \prime } )$ on a $\mathbf { : } ~ x _ { 2 } ~ = ~ 2 - x _ { 3 }$ , puis $x _ { 1 } ~ = ~ - 1 + x _ { 3 }$ . La solution générale du système linéaire $\left( \mathbf { S } _ { 2 } \right)$ est le vecteur de IR d 'expression $( x _ { 1 } , x _ { 2 } , x _ { 3 } ) =$ $( - 1 + x _ { 3 } , 2 - x _ { 3 } , x _ { 3 } )$ où X3 parcourt tout R L'ensemble des solutions est infini. Il s 'écrit : 

$$
\mathcal {S} = \left\{\left(- 1 + x _ {3}, 2 - x _ {3}, x _ {3}\right) \text {   avec   } x _ {3} \in \mathbb {R} \right\}.
$$

Remarque Lorsque $m = 1$ , l'ensemble des solutions s 'écrit aussi : 

$$
\mathcal {S} = \left\{\widetilde {\boldsymbol {x}} + \boldsymbol {v} \mid \boldsymbol {v} \in \operatorname{Ker} f \right\}
$$

avec $\widetilde { \pmb { x } } = ( - 1 , 2 , 0 )$ et Ker $f = \mathbb { R } ( 1 , - 1 , 1 )$ car 

$$
(- 1 + x _ {3}, 2 - x _ {3}, x _ {3}) = (- 1, 2, 0) + x _ {3} (1, - 1, 1).
$$

Comme pour l'étude du système $\left( \mathbf { S } _ { 1 } \right)$ , il est , à ce stade-là, fortement conseillé de vérifier que $( - 1 , 2 , 0 )$ est bien une solution particulière du système linéaire $\left( \mathbf { S } _ { 2 } \right)$ et que $( 1 , - 1 , 1 )$ est bien une solution du système homogène associé à $\left( \mathbf { S } _ { 2 } \right)$ 

## Étude d'un système surabondant

Considérons dans IR le système linéaire $4 \times 3$ suivant : 

$$
\left\{ \begin{array}{c c c c c c c} - x _ {1} & + & x _ {2} & - & 5 x _ {3} & = & - 7 \\ 2 x _ {1} & - & x _ {2} & - & x _ {3} & = & 4 \\ 3 x _ {1} & - & 2 x _ {2} & + & 4 x _ {3} & = & 1 1 \\ 3 x _ {1} & + & 4 x _ {2} & - & 2 x _ {3} & = & 1 1 \end{array} \right.\tag{\((S_{3})\}
$$

d'inconnues les réels $x _ { 1 } , \ x _ { 2 }$ et $x _ { 3 }$ . Dans cet exemple, $n = 4$ et $p = 3$ . Le système $\left( \mathbf { S } _ { 3 } \right)$ <sub>est</sub> <sub>surabondant</sub> (<sub>il</sub> <sub>possède</sub> <sub>plus</sub> <sub>d 'équations</sub> <sub>que</sub> <sub>d 'inconnues</sub>) <sub>.</sub> Nous sommes assurément dans le cas 3 du théorème de Rouché-Fontené. Il convient donc d 'étudier la compatibilité du système pour savoir s'il possède au moins une solution. C'est ce que va nous donner, en autres, la méthode d'élimination de Gauss. Écrivons donc le système linéaire $\left( \mathbf { S } _ { 3 } \right)$ sous une forme échelonnée. En efectuant à partir de $\left( \mathbf { S } _ { 3 } \right)$ les trois opérations élémentaires $\mathrm { E _ { 2 } \longleftarrow E _ { 2 } + 2 E _ { 1 } , E _ { 3 } \longleftarrow E _ { 3 } + 3 E _ { 1 } \ e t \ E _ { 4 } \longleftarrow \ E _ { 4 } + 3 E _ { 1 } }$ , puis les deux opérations $\mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } - \mathrm { E } _ { 2 }$ et $\mathrm { E } _ { 4 } \longleftarrow \mathrm { E } _ { 4 } - 7 \mathrm { E } _ { 2 }$ , et enfin $\mathbf { E } _ { 4 } \longleftrightarrow \mathbf { E } _ { 3 }$ , on obtient le système échelonné : 

$$
\left\{ \begin{array}{c c c c c c c} - x _ {1} & + & x _ {2} & - & 5 x _ {3} & = & - 7 \\ & & x _ {2} & - & 1 1 x _ {3} & = & - 1 0 \\ & & & & 6 0 x _ {3} & = & 6 0 \\ & & & & 0 & = & 0 \end{array} \right..\tag{\((S_3^{\prime})\}
$$

Son rang est $\textbf { 3 } ( r = 3 )$ <sub>.</sub> <sub>Le</sub> <sub>système</sub> <sub>est</sub> <sub>compatible</sub> (<sub>puisque</sub> <sub>la</sub> <sub>dernière</sub> <sub>équation</sub> <sup>e</sup>st de la forme $0 = 0 )$ . Il existe donc au moins une solution et il ne peut en <sup>ex</sup>ister d'autres puisque le rang du système est ici égal au nombre des inconnues. <sup>D</sup>éterminons cette unique solution . On l'obtient en résolvant les trois premières équations du système $( \mathbf { S } _ { 3 } ^ { \prime } )$ , autrement dit en résolvant le système $3 \times 3$ e Cramer suivant : 

$$
\left(\mathrm{S} _ {3} ^ {\prime \prime}\right) \quad \left\{ \begin{array}{r c r c r c l} - x _ {1} & + & x _ {2} & - & 5 x _ {3} & = & - 7 \\ & & x _ {2} & - & 1 1 x _ {3} & = & - 1 0 \\ & & & & 6 0 x _ {3} & = & 6 0 \end{array} \right..
$$

On obtient facilement (méthode de remontée) $x _ { 3 } = 1 { \mathrm { ~ } }$ , puis $x _ { 2 } = 1$ et enfin $x _ { 1 } = 3$ . L'ensemble des solutions de $\left( \mathbf { S } _ { 3 } \right)$ est donc un singleton . Il s 'écrit $\boldsymbol { s } =$ $\left\{ ( 3 , 1 , 1 ) \right\}$ . A titre de vérification , on $\mathbf { s } ^ { \prime }$ assurera que (3 , 1 , 1 ) est bien solutio de (83 ) . 

## 11.5 Exercices de synthèse

EXERCICE 2 Résoudre les systèmes linéaires suivants : 

$$
\left\{ \begin{array}{c c c c c c} x & & & & = & 2 \\ - 2 x & + & y & & = & 1 \\ x & - & 3 y & + & z & = & 3 \end{array} \right. \quad \left\{ \begin{array}{c c c c c c} x & - & 3 y & + & z & = & 1 \\ 2 x & + & y & - & z & = & - 1 \\ x & + & 1 1 y & - & 5 z & = & 5 \end{array} \right.
$$

$$
\left\{ \begin{array}{ccccccccc} x & - & 3 y & + & z & = & 0 \\ 2 x & + & y & - & z & = & 0 \\ x & + & 1 1 y & - & 5 z & = & 0 \\ \end{array} \right. \quad \left\{ \begin{array}{ccccccccc} x & + & y & + & z & = & 3 \\ x & + & 2 y & - & z & = & 2 \\ x &  &  & + & 3 z & = & 4 \\ 2 x & + & y & + & 4 z & = & 7 \\ \end{array} \right.
$$

EXERCICE 3 Soient $( a _ { 1 } , a _ { 2 } , \ldots , a _ { n } ) \in \mathbb { C } ^ { n }$ et $V _ { n }$ le déterminant de Vandermonde {d 'ordre $n \geqslant 2 )$ défini par 

$$
V _ {n} = \left| \begin{array}{c c c c c} 1 & 1 & 1 & & 1 \\ a _ {1} & a _ {2} & a _ {3} & & a _ {n} \\ a _ {1} ^ {2} & a _ {2} ^ {2} & a _ {3} ^ {2} & & a _ {n} ^ {2} \\ \vdots & \vdots & \vdots & & \vdots \\ a _ {1} ^ {n - 1} & a _ {2} ^ {n - 1} & a _ {3} ^ {n - 1} & & a _ {n} ^ {n - 1} \end{array} \right|.
$$

Vérifier que, pour tout $n \geqslant 3$ 

$$
V _ {n} = \prod_ {j = 2} ^ {n} (a _ {j} - a _ {1}) \left| \begin{array}{c c c c} 1 & 1 & & 1 \\ a _ {2} & a _ {3} & & a _ {n} \\ \vdots & \vdots & & \vdots \\ a _ {2} ^ {n - 2} & a _ {3} ^ {n - 2} & & a _ {n} ^ {n - 2} \end{array} \right|.
$$

$\textit { 2 - E n }$ déduire que $V _ { n } = \prod _ { 1 \leqslant i < j \leqslant n } ( a _ { j } - a _ { i } )$ 

EXERCICE 4 Soit $n \in \mathbb { N } ^ { * }$ . On considère le déterminant d 'ordre n suivant : 

$$
\Delta_ {n} = \left| \begin{array}{c c c c c} 1 + x ^ {2} & x & 0 & & 0 \\ x & 1 + x ^ {2} & x & & \vdots \\ 0 & \ddots & & & 0 \\ \vdots & & x & 1 + x ^ {2} & x \\ 0 & & 0 & x & 1 + x ^ {2} \end{array} \right|.
$$

- Montrer que $\Delta _ { n } - \Delta _ { n - 1 } = x ^ { 2 } \big ( \Delta _ { n - 1 } - \Delta _ { n - 2 } \big )$ pour tout $n \geqslant 3$ 

2 - En déduire que $\Delta _ { n } = \Delta _ { n - 1 } + x ^ { 2 n }$ pour tout entier $n \geqslant 2$ . Calculer $\Delta _ { n }$ pour $\boldsymbol { n } \in \mathbb { N } ^ { * }$ 

EXERCICE 5 Discuter suivant les valeurs du paramètre réel m et résoudre les systèmes linéaires réels suivants : 

(S1) 

$$
\left\{ \begin{array}{r c c c c c c} x & + & 2 y & + & 3 z & = & 0 \\ 2 x & - & y & + & m z & = & 1 \\ 3 x & + & 2 y & + & z & = & 2 \end{array} \right.,\tag{\((S_{2})\}
$$

$$
\left\{ \begin{array}{r c c c c c c} 2 x & + & 5 y & - & 8 z & = & 8 \\ 4 x & + & 3 y & - & 9 z & = & 9 \\ 2 x & + & 3 y & + & m z & = & 7 \\ m x & + & 8 y & - & 7 z & = & m \end{array} \right.
$$

## 11.6 Solution des exercices

## Solution de l'exercice 1

1 - <sub>Soit</sub> $n \in \mathbb { N } , n \geqslant 2$ . Retranchons à la première colonne la somme de toutes les autres colonnes. De cette manière, la première colonne contiendra $n - 1$ zéros en dessous de son premier terme : 

$$
\Delta_ {n} = \left| \begin{array}{c c c c c} 1 & 1 & 1 & & 1 \\ 1 & 1 & 0 & & 0 \\ 1 & 0 & 1 & & \vdots \\ \vdots & \vdots & & \ddots & 0 \\ 1 & 0 & & 0 & 1 \end{array} \right| = \left| \begin{array}{c c c c c} 2 - n & 1 & 1 & & 1 \\ 0 & 1 & 0 & & 0 \\ 0 & 0 & 1 & & \vdots \\ \vdots & \vdots & & \ddots & 0 \\ 0 & 0 & & 0 & 1 \end{array} \right|.
$$

<sup>Le</sup> déterminant d'une matrice triangulaire (supérieure ou inférieure) étant égal au produit de ses coeficients diagonaux, on obtient :n = $\Delta _ { n } = 2 - n .$ . Lorsque $n = 1 , \Delta _ { 1 } = | ( 1 ) | = 1$ 

2 - Soit $n \in \mathbb { N } , n \geqslant 2 .$ . En retranchant la dernière colonne aux $n - 1$ premières colonnes, on obtient : 

$$
D _ {n} = \left| \begin{array}{c c c c c} 1 & n & n & & n \\ n & 2 & n & & n \\ n & n & 3 & & \vdots \\ \vdots & \vdots & & \ddots & n \\ n & n & & n & n \end{array} \right| = \left| \begin{array}{c c c c c} 1 - n & 0 & 0 & & n \\ 0 & 2 - n & 0 & & n \\ 0 & 0 & 3 - n & & \vdots \\ \vdots & \vdots & & \ddots & n \\ 0 & 0 & & 0 & n \end{array} \right|.
$$

On en déduit $D _ { n } = ( 1 - n ) \times ( 2 - n ) \times \cdot \cdot \cdot \times ( - 1 ) \times n$ pour tout $n \in \mathbb { N } ^ { * } . ~ 0 \mathrm { n }$ peut montrer que $D _ { n } = ( - 1 ) ^ { n - 1 } n !$ . Lorsque $n = 1 , D _ { 1 } = | ( 1 ) | = 1$ 

## <sub>Solution</sub> <sub>de</sub> <sub>l'exercice</sub> 2

$1 \mathrm { - } \mathrm { L a }$ résolution est ici facilitée par la forme triangulaire inférieure du système 

$$
\left(\mathrm{S} _ {1}\right) \quad \left\{ \begin{array}{r r r r r r r} x & & & & = & 2 \\ - 2 x & + & y & & = & 1 \\ x & - & 3 y & + & z & = & 3 \end{array} \right..
$$

Le système est carré et son rang est 3 (puisque son déterminant est non nul) . Le système est donc de Cramer (on est dans le cas 1 du théorème de Rouché-x Fontené) : il y a existence et unicité d'une solution. En injectantx $x = 2$ dans la5 deuxième équation, on obtient : $y = 5$ ; puis , en inj ectant $x = 2$ et $y = 5$ dans la troisième, on obtient $z = 1 6$ . Ainsi , $\mathcal { S } = \{ ( 2 , 5 , 1 6 ) \}$ 

2 - Considérons à présent le système linéaire carré : 

$$
\left(\mathrm{S} _ {2}\right) \quad \left\{ \begin{array}{r c c c c c c c} x & - & 3 y & + & z & = & 1 \\ 2 x & + & y & - & z & = & - 1 \\ x & + & 1 1 y & - & 5 z & = & 5 \end{array} \right..
$$

Remarquons que son rang est au moins égal à 2 puisque l'on peut extraire au3 moins une sous-matrice $2 \times 2$ de déterminant non nul , et il n 'est pas égal à car 

$$
\left| \begin{array}{c c c} 1 & - 3 & 1 \\ 2 & 1 & - 1 \\ 1 & 1 1 & - 5 \end{array} \right| = 0.
$$

Ce n 'est donc pas u n système d e Cramer. Écrivons l e système linéaire $\left( \mathrm { S } _ { 2 } \right)$ sous une forme échelonnée. En efectuant à partir de $\left( \mathbf { S } _ { 2 } \right)$ les opérations élémentaires $\mathbf { E } _ { 2 } \longleftarrow \mathbf { E } _ { 2 } - 2 \mathbf { E } _ { 1 } , \mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - \mathbf { E } _ { 1 }$ , puis $\mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } - 2 \mathrm { E } _ { 2 }$ , on obtient le système échelonné : 

$$
(\mathrm{S} _ {2} ^ {\prime}) \quad \left\{ \begin{array}{r r r r r r r} x & - & 3 y & + & z & = & 1 \\ & & 7 y & - & 3 z & = & - 3 \\ & & & & 0 & = & 1 0 \end{array} \right..
$$

Nous retrouvons que le rang est égal à 2 (nous sommes donc dans le troisièm<sup>e</sup> cas du théorème de Rouché-Fontené) . La dernière égalité est absurde. Elle t= duit l 'incompatibilité du système . Il n 'y a donc pas de solution $s = \emptyset$ 

3 Nous nous intéressons au système linéaire carré et homogène suivant : 

$$
\left(\mathrm{S} _ {3}\right) \quad \left\{ \begin{array}{r c c c c c c c} x & - & 3 y & + & z & = & 0 \\ 2 x & + & y & - & z & = & 0 \\ x & + & 1 1 y & - & 5 z & = & 0 \end{array} \right..
$$

La matrice de ce système est identique à celle du système $\left( \mathbf { S } _ { 2 } \right)$ étudié à la question précédente. On est donc encore dans le cas 3 du théorème de Rouché- Fontené. Observons que, cette fois-ci, le système est nécessairement compatible puisque tous les seconds membres sont nuls. Nous sommes donc assurés de l'existence d'au moins une solution. Puisque le rang du système vaut 2, la forme= générale d'une solution dépend de $3 - 2 = 1$ paramètre. L'étape d'élimination s'efectue comme dans l'exemple précédent et conduit au système échelonné <sub>(homogène</sub>) <sub>suivant</sub> <sub>:</sub> 

$$
(\mathrm{S} _ {3} ^ {\prime}) \quad \left\{ \begin{array}{r r r r r r r} x & - & 3 y & + & z & = & 0 \\ & & 7 y & - & 3 z & = & 0 \\ & & & & 0 & = & 0 \end{array} \right..
$$

En éliminant la dernière équation et en faisant passer aux seconds membres les termes comportant l'inconnue non principale z dans les deux premières équations, on obtient le système de Cramer : 

$$
(\mathrm{S} _ {3} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l r c l} x & - & 3 y & = & - z \\ & & 7 y & = & 3 z \end{array} \right..
$$

Il vient $y \ = \ 3 z / 7 _ { \mathrm { ~ ; ~ } }$ , puis= $x \ = \ 2 z / 7 .$ . Les solutions de $\left( \mathbf { S } _ { 3 } \right)$ s 'écrivent sous la forme générale $( x , y , z ) = ( 2 z / 7 , 3 z / 7 , z )$ où z parcourt tout R L'ensemble des= = solutions delR $\left( \mathbf { S } _ { 3 } \right)$ est infini . Il s 'écrit : $\mathcal { S } = \left\{ ( 2 z / 7 , 3 z / 7 , z ) \right.$ avec $z \in \mathbb { R } \} =$ (2, 3, 7) . 

4 <sub>Nous</sub> <sub>considérons</sub> <sub>maintenant</sub> <sub>le</sub> <sub>système</sub> <sub>surabondant</sub> (<sub>ce</sub> <sub>qui</sub> <sub>exclut</sub> <sub>de</sub> <sub>prime</sub> <sub>abord</sub> <sub>les</sub> <sub>cas</sub> <sub>1</sub> <sub>et</sub> <sub>2</sub> <sub>du</sub> <sub>théorème</sub> <sub>de</sub> <sub>Rouché-Fontené</sub>) <sub>:</sub> 

$$
\left\{ \begin{array}{c c c c c c c} x & + & y & + & z & = & 3 \\ x & + & 2 y & - & z & = & 2 \\ x & & & + & 3 z & = & 4 \\ 2 x & + & y & + & 4 z & = & 7 \end{array} \right..\tag{\((S_4)\}
$$

É<sub>crivons</sub> $\left( \mathbf { S } _ { 4 } \right)$ sous une forme échelonnée. En efectuant à partir de $\left( \mathbf { S } _ { 4 } \right)$ les trois opérations élémentaires $\mathbf { E } _ { 2 } \longleftarrow \mathbf { E } _ { 2 } - \mathbf { E } _ { 1 } , \mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - \mathbf { E } _ { 1 }$ et $\mathbf { E } _ { 4 } \longleftarrow \mathbf { E } _ { 4 } - 2 \mathbf { E } _ { 1 }$ , puis $\mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } + \mathrm { E } _ { 2 }$ et $\mathrm { E } _ { 4 } \longleftarrow \mathrm { E } _ { 4 } + \mathrm { E } _ { 2 }$ , on obtient le système échelonné 

$$
(\mathrm{S} _ {4} ^ {\prime}) \quad \left\{ \begin{array}{c c c c c c c} x & + & y & + & z & = & 3 \\ & & y & - & 2 z & = & - 1 \\ & & & & 0 & = & 0 \\ & & & & 0 & = & 0 \end{array} \right.
$$

Son rang est égal à 2. Le système est compatible puisque les deux dernières= équations sont de la forme3 - = $0 = 0$ . La forme générale d'une solution dépend de $3 - 2 = 1$ paramètre. Pour l 'obtenir, il sufit de résoudre le système de Cramer : 

$$
(\mathrm{S} _ {4} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l r c l} x & + & y & = & 3 - z \\ & & y & = & - 1 + 2 z \end{array} \right..
$$

Il vient $y = - 1 + 2 z$ , puis= $x = 4 - 3 z$ . Les solutions de $\left( \mathbf { S } _ { 4 } \right)$ s 'écrivent sous <sub>l</sub>a forme générale $( x , y , z ) = ( 4 - 3 z , - 1 + 2 z , z )$ où z parcourt tout IR.. L 'ensemb<sub>le</sub> des solutions de (84 ) s 'écrit ainsi :E $\pmb { S } = \left\{ ( 4 - 3 z , - 1 + 2 z , z ) \right.$ avec $z \in \mathbb { R } \big \} \simeq$ $\left\{ ( 4 , - 1 , 0 ) + z ( - 3 , 2 , 1 ) \right.$ avec $z \in \mathbb { R } \}$ . Il est infini. 

## Solution de l'exercice 3

1 - <sub>Soit</sub> $n \geqslant 3 .$ . Le déterminant de Vandermonde $V _ { n }$ est un déterminant d'ordr<sub>e</sub> n. Nous cherchons à faire apparaître des zéros dans la première colonne e<sub>n</sub> dessous du premier terme présent sur la diagonale. C'est ce qu'on obtient en transformant les lignes $\mathbf { L } _ { 2 } , \ldots , \mathbf { L } _ { n }$ de la manière suivante : $\mathrm { L } _ { i } \gets \mathrm { L } _ { i } - a _ { 1 } \mathrm { L } _ { i - 1 }$ $2 \leqslant i \leqslant n .$ . En efet, en procédant ainsi, on obtient : 

$$
V _ {n} = \left| \begin{array}{c c c c c} 1 & 1 & 1 & & 1 \\ 0 & a _ {2} - a _ {1} & a _ {3} - a _ {1} & & a _ {n} - a _ {1} \\ 0 & a _ {2} (a _ {2} - a _ {1}) & a _ {3} (a _ {3} - a _ {1}) & & a _ {n} (a _ {n} - a _ {1}) \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ 0 & a _ {2} ^ {n - 2} (a _ {2} - a _ {1}) & a _ {3} ^ {n - 2} (a _ {3} - a _ {1}) & \dots & a _ {n} ^ {n - 2} (a _ {n} - a _ {1}) \end{array} \right|.
$$

Développons alors par rapport à la première colonne : 

$$
V _ {n} = \left| \begin{array}{c c c c} a _ {2} - a _ {1} & a _ {3} - a _ {1} & & a _ {n} - a _ {1} \\ a _ {2} (a _ {2} - a _ {1}) & a _ {3} (a _ {3} - a _ {1}) & & a _ {n} (a _ {n} - a _ {1}) \\ \vdots & \vdots & \ddots & \vdots \\ a _ {2} ^ {n - 2} (a _ {2} - a _ {1}) & a _ {3} ^ {n - 2} (a _ {3} - a _ {1}) & \dots & a _ {n} ^ {n - 2} (a _ {n} - a _ {1}) \end{array} \right|.
$$

Enfin, factorisons par $a _ { 2 } - a _ { 1 }$ dans la première colonne, par $a _ { 3 } - a _ { 1 }$ dans la deuxième colonne, . . . et par $a _ { n } - a _ { 1 }$ dans la dernière colonne. On obtient finalement : 

$$
V _ {n} = \prod_ {j = 2} ^ {n} (a _ {j} - a _ {1}) \left| \begin{array}{c c c c} 1 & 1 & & 1 \\ a _ {2} & a _ {3} & & a _ {n} \\ \vdots & \vdots & & \vdots \\ a _ {2} ^ {n - 2} & a _ {3} ^ {n - 2} & & a _ {n} ^ {n - 2} \end{array} \right|.
$$

2 - <sub>Notons</sub> $V _ { n } ^ { ( 1 ) } = V _ { n }$ . Ainsi , $V _ { n } ^ { ( 1 ) }$ est le déterminant de Vandermonde d'ordre n associé aux n coeficients $a _ { 1 } , a _ { 2 } , a _ { 3 } , . . . , a _ { n }$ . D 'après la question précédente, 

$$
V _ {n} ^ {(1)} = \left(\prod_ {j = 2} ^ {n} (a _ {j} - a _ {1})\right) V _ {n - 1} ^ {(2)}
$$

où $V _ { n - 1 } ^ { ( 2 ) }$ est le déterminant de Vandermonde d'ordre $n - 1$ associé aux $n - 1$ coeficients $a _ { 2 } , a _ { 3 } , . . . , a _ { n }$ . Il sufit alors de réitérer le processus pour obtenir : 

$$
V _ {n - 1} ^ {(2)} = \left(\prod_ {j = 3} ^ {n} (a _ {j} - a _ {2})\right) V _ {n - 2} ^ {(3)}
$$

où $V _ { n - 2 } ^ { ( 3 ) }$ désigne le déterminant de Vandermonde d'ordre $n - 2$ associé aux $n - 2$ oeficients $a _ { 3 } , a _ { 4 } , \ldots , a _ { n }$ . On obtient aussi : 

$$
V _ {n - 2} ^ {(3)} = \left(\prod_ {j = 4} ^ {n} (a _ {j} - a _ {3})\right) V _ {n - 3} ^ {(4)}
$$

où $V _ { n - 3 } ^ { ( 4 ) }$ désigne le déterminant de Vandermonde d'ordre $n - 3$ associé aux $n - 3$ coeficients $a _ { 4 } , a _ { 5 } , \ldots , a _ { n }$ , et ainsi de suite, j usqu'à : 

$$
V _ {3} ^ {(n - 2)} = (a _ {n - 1} - a _ {n - 2}) (a _ {n} - a _ {n - 2}) V _ {2} ^ {(n - 1)}
$$

où $V _ { 2 } ^ { ( n - 1 ) }$ désigne le déterminant de Vandermonde d'ordre 2 associé aux deux coeficients $a _ { n - 1 }$ et $a _ { n } . \mathrm { O r }$ , 

$$
V _ {2} ^ {(n - 1)} = \left| \begin{array}{c c} 1 & 1 \\ a _ {n - 1} & a _ {n} \end{array} \right| = a _ {n} - a _ {n - 1}.
$$

$_ { 0 \mathrm { n } }$ obtient finalement : 

$$
V _ {n} = \prod_ {i = 1} ^ {n - 1} \Big (\prod_ {j = i + 1} ^ {n} (a _ {j} - a _ {i}) \Big),
$$

ce qui s'écrit encore : 

$$
V _ {n} = \prod_ {1 \leqslant i <   j \leqslant n} (a _ {j} - a _ {i}).
$$

Solution de l'exercice 4 

1 - Soit $n \geqslant 3$ . Développons $\Delta _ { n }$ par rapport à la première colonne : 

$$
\Delta_ {n} = (1 + x ^ {2}) \Delta_ {n - 1} - x \left| \begin{array}{c c c c c} x & 0 & 0 & & 0 \\ x & 1 + x ^ {2} & x & & \vdots \\ 0 & \ddots & \ddots & & 0 \\ \vdots & & x & 1 + x ^ {2} & x \\ 0 & & 0 & x & 1 + x ^ {2} \end{array} \right|
$$

encore, en développant le dernier déterminant (qui est d'ordre $n - 1 )$ par rapport à la première ligne, 

$$
\Delta_ {n} = (1 + x ^ {2}) \Delta_ {n - 1} - x ^ {2} \Delta_ {n - 2}.
$$

En <sub>réarrangeant</sub> <sub>les</sub> <sub>termes,</sub> <sub>on</sub> <sub>obtient</sub> <sub>:</sub> 

$$
\Delta_ {n} - \Delta_ {n - 1} = x ^ {2} \left(\Delta_ {n - 1} - \Delta_ {n - 2}\right).
$$

- Utilisant le résultat obtenu ci-dessus , on obtient , pour tout $n \geqslant 3$ 

$$
\begin{array}{l} \Delta_ {n} - \Delta_ {n - 1} = x ^ {2} (\Delta_ {n - 1} - \Delta_ {n - 2}) = x ^ {2} \times x ^ {2} (\Delta_ {n - 2} - \Delta_ {n - 3}) \\ \qquad = \ldots = \underbrace {x ^ {2} \times x ^ {2} \times \ldots \times x ^ {2}} _ {(n - 2) \text {   fois }} (\Delta_ {2} - \Delta_ {1}) = x ^ {2 (n - 2)} (\Delta_ {2} - \Delta_ {1}). \end{array}
$$

$$
\mathrm{Or}, \Delta_ {2} - \Delta_ {1} = ((1 + x ^ {2}) ^ {2} - x ^ {2}) - (1 + x ^ {2}) = x ^ {4}. \mathrm {D^ {\prime} o\dot {u} , pour tout n\geqslant 2},
$$

$$
\Delta_ {n} = \Delta_ {n - 1} + x ^ {2 n}.
$$

On en déduit alors, pour tout $n \geqslant 2$ 

$$
\begin{array}{r l} & {\Delta_ {n} = \Delta_ {n - 1} + x ^ {2 n} = \Delta_ {n - 2} + x ^ {2 (n - 1)} + x ^ {2 n} = \Delta_ {n - 3} + x ^ {2 (n - 2)} + x ^ {2 (n - 1)} + x ^ {2 n}} \\ & {\quad = \ldots = \Delta_ {1} + x ^ {2 \times 2} + x ^ {2 \times 3} + \ldots + x ^ {2 (n - 2)} + x ^ {2 (n - 1)} + x ^ {2 n}.} \end{array}
$$

Or, $\Delta _ { 1 } = 1 + x ^ { 2 }$ . Par conséquent, pour tout entier n non nul, 

$$
\Delta_ {n} = 1 + x ^ {2} + x ^ {4} + x ^ {6} + \dots + x ^ {2 (n - 2)} + x ^ {2 (n - 1)} + x ^ {2 n} = \sum_ {k = 0} ^ {n} x ^ {2 k}.
$$

Ainsi , pour tout n non nul , le déterminant $\Delta _ { n }$ s'exprime comme la somme des $n + 1$ premiers termes d'une suite géométrique de raison $x ^ { 2 }$ et de premier terme 1 . D 'où : 

$$
\forall n \in \mathbb {N} ^ {*} \quad \Delta_ {n} = \left\{ \begin{array}{l l} \frac {1 - x ^ {2 n + 2}}{1 - x ^ {2}} & \text {si} x ^ {2} \neq 1 \\ n + 1 & \text {sinon} \end{array} \right.
$$

## Solution de l'exercice 5

1 Remarquons que $\left( \mathbf { S } _ { 1 } \right)$ étant carré, cela exclut le cas 2 du théorème de Rouché Fontené. En efectuant à partir du système3 $\left( \mathbf { S } _ { 1 } \right)$ les opérations $\mathrm { E } _ { 2 } \longleftarrow \mathrm { E } _ { 2 } - 2 \mathrm { E } _ { 1 }$ $\mathbf { E } _ { 3 } \longleftarrow \mathbf { E } _ { 3 } - 3 \mathbf { E } _ { 1 }$ , puis $\mathrm { E } _ { 3 } \longleftarrow 5 \mathrm { E } _ { 3 } - 4 \mathrm { E } _ { 2 }$ , on obtient le système échelonné : 

$$
\left\{ \begin{array}{c c c c c c c} x & + & 2 y & + & 3 z & = & 0 \\ & - & 5 y & + & (m - 6) z & = & 1 \\ & & & & (- 4 m - 1 6) z & = & 6 \end{array} \right.\tag{\((S_1^{\prime})\}
$$

dont le rang dépend de la valeur du paramètre réel m 

$- \ \mathrm { S i } \ m = - 4$ alors le rang est 2 et la dernière équation est absurde puisqu'elle devient $0 = 6 .$ Nous sommes dans le cas 3 du théorème de Rouché-Fontené : le rang du système est strictement inférieur au nombre d'équations et le système n 'est pas compatible. Il n'y a pas de solution . 

- Si $m \neq - 4$ <sub>alors</sub> <sub>le</sub> <sub>rang</sub> <sub>est</sub> <sub>3.</sub> <sub>Nous</sub> <sub>sommes</sub> <sub>maintenant</sub> <sub>dans</sub> <sub>le</sub> <sub>cas</sub> 1 <sub>du</sub> théorème de Rouché-Fontené : le rang du système est égal au nombre d'équa tions et le système est carré. Le système est donc de Cramer. Il possède une unique solution $( \widetilde { x } , \widetilde { y } , \widetilde { z } ) \in \mathbb { R } ^ { 3 }$ . On obtient , par remontée : 

$$
\widetilde {z} = \frac {- 3}{2 m + 8}, \quad \mathrm{puis} \quad \widetilde {y} = \frac {- m + 2}{2 m + 8} \quad \mathrm{etenfin} \quad \widetilde {x} = \frac {2 m + 5}{2 m + 8}.
$$

En résumé, l 'ensemble des solutions s'écrit : 

$$
\mathcal {S} = \left\{ \begin{array}{l l} \left\{\left(\frac {2 m + 5}{2 m + 8}, \frac {- m + 2}{2 m + 8}, \frac {- 3}{2 m + 8}\right) \right\} & \text { si } m \neq - 4 \\ \emptyset \quad \text { si } m = - 4 \end{array} \right.
$$

<sub>_</sub> Remarquons que $( \mathbf { S } _ { 2 } )$ étant surabondant , cela exclut les cas 1 et 2 du <sub>éo</sub>rème de Rouché-Fontené. En efectuant à partir du système $\left( \mathbf { S } _ { 2 } \right)$ les trois <sub>op</sub>érations élémentaires $\mathrm { E } _ { 2 } \longleftarrow \mathrm { E } _ { 2 } - 2 \mathrm { E } _ { 1 } , \mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } - \mathrm { E } _ { 1 } \mathrm { e t } \mathrm { E } _ { 4 } \longleftarrow 2 \mathrm { E } _ { 4 } - m \mathrm { E } _ { 1 }$ puis $\mathbf { E } _ { 2 } \longleftarrow - \frac { 1 } { 7 } \mathbf { E } _ { 2 }$ , et enfin $\mathrm { E } _ { 3 } \longleftarrow \mathrm { E } _ { 3 } + 2 \mathrm { E } _ { 2 } \mathrm { \ e t \ E } _ { 4 } \longleftarrow \mathrm { E } _ { 4 } - ( 1 6 - 5 m ) \mathrm { E } _ { 2 }$ , on obtient le système suivant : 

$$
(\mathrm{S} _ {2} ^ {\prime}) \quad \left\{ \begin{array}{r c c c c c c c} 2 x & + & 5 y & - & 8 z & = & 8 \\ & & y & - & z & = & 1 \\ & & & & (m + 6) z & = & 1 \\ & & & & (2 + 3 m) z & = & - m - 1 6 \end{array} \right.
$$

Interrompons l'étape d'élimination pour discuter de la valeur du pivot= $m + 6 .$ 

Supposons $m = - 6$ . I l est facile de voir que le rang du système vaut 3 (il est strictement inférieur au nombre d 'équations) et le système $\mathrm { n ^ { \prime } e s t }$ pas compatible (la troisième équation est absurde) : le système ne possède pas de solution. 

- Supposons à présent $m \neq - 6$ . Le pivot $m + 6$ est alors non nul , ce qu nous autorise à poursuivre l 'étape d 'élimination. En efectuant à partir du système $\left( \mathbf { S } _ { 2 } ^ { \prime } \right)$ l'opération élémentaire $\begin{array} { r } { \begin{array} { r l } { \mathbf { E } _ { 4 } } & { { } \longleftarrow ~ ( m + 6 ) \mathbf { E } _ { 4 } - ( 2 + 3 m ) \mathbf { E } _ { 3 } } \end{array} } \end{array}$ , on obtient le système échelonné : 

$$
(\mathrm{S} _ {2} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l r c l r c l} 2 x & + & 5 y & - & 8 z & = & 8 \\ & & y & - & z & = & 1 \\ & & & & (m + 6) z & = & 1 \\ & & & & 0 & = & - m ^ {2} - 2 5 m - 9 8 \end{array} \right.
$$

De toute évidence, son rang est 3 (il est strictement inférieur au nombre d'équations) : nous sommes dans le cas 3 du théorème de Rouché-Fontené. Est-il compatible ? Le trinôme $m ^ { 2 } + 2 5 m + 9 8$ possède deux racines réelles distinctes : 

$$
m _ {1} = \frac {- 2 5 + \sqrt {2 3 3}}{2} \quad \text { et } \quad m _ {2} = \frac {- 2 5 - \sqrt {2 3 3}}{2}
$$

qui sont distinctes de - 6 . Par conséquent , si m $\not \in \{ m _ { 1 } , m _ { 2 } \}$ alors le système est incompatible puisque la dernière équation est absurde : il n'y a donc pas de solution ; si $m \in \{ m _ { 1 } , m _ { 2 } \}$ alors la dernière équation est triviale $( 0 = 0 )$ ce qui traduit , cette fois-ci, la compatibilité du système : il existe ainsi au moins une solution et cette dernière est unique (puisque la dimension du noyau est nulle) . On l'obtient en résolvant les trois premières équations du système (S� ) . On obtient , par remontée : 

$$
\widetilde {z} = \frac {1}{m + 6}, \quad \mathrm{puis} \quad \widetilde {y} = \frac {m + 7}{m + 6} \quad \mathrm{etenfin} \quad \widetilde {x} = \frac {3 (m + 7)}{2 (m + 6)}.
$$

En résumé, l'ensemble des solutions s'écrit : 

$$
\mathcal {S} = \left\{ \begin{array}{l l} \Big \{\Big (\frac {3 (m + 7)}{2 (m + 6)}, \frac {m + 7}{m + 6}, \frac {1}{m + 6} \Big) \Big \} & \text { si } m \in \{m _ {1}, m _ {2} \} \\ \emptyset \quad \text { si } m \not \in \{m _ {1}, m _ {2} \} \end{array} \right.
$$

# Réduction des endomorphismes

## 12.1 Éléments propres d'un endomorphisme

## 12.1 .l Valeurs propres et vecteurs propres

DÉFINITION 1 2 . 1 Soit f un endomorphisme d 'un OC-espace vectoriel E. On appelle valeur propre de f tout scalaire $\lambda \in \mathbb { K }$ pour lequel il existe un vecteur u non nul de E tel que 

$$
f (\boldsymbol {u}) = \lambda \boldsymbol {u}.
$$

Ce vecteur u non nul de E se nomme vecteur propre de f associé à la valeur propre À et le couple $( \lambda , \pmb { u } )$ de $\mathbb { K } \times \left( E \backslash \left\{ \mathbf { 0 } _ { E } \right\} \right)$ se nomme élément propre de $f .$ 

## Remarques

1. Dans la définition 1 2 . 1 , la condition qu'un vecteur vérifiant $f ( \pmb { u } ) ~ = ~ \lambda \pmb { u }$ soit non nul est impérative, car si on autorisait le vecteur nul, n'importe quel scalaire À de OC conviendrait et la définition d'une valeur propre serait alors dépourvue d'intérêt. 

2. <sub>Bien</sub> <sub>évidemment,</sub> <sub>les</sub> <sub>notions</sub> <sub>de</sub> <sub>valeur</sub> <sub>propre</sub> <sub>et</sub> <sub>de</sub> <sub>vecteur</sub> <sub>propre</sub> <sub>n'ont</sub> de sens que pour des endomorphismes puisqu'un vecteur propre et son image appartiennent nécessairement au même espace vectoriel. 

## Un vecteur propre associé à une valeur propre est-il unique ?

La réponse est « non Pour s'en convaincre, considérons un vecteur propre u appartenant à E, associé à la valeur propre À. Soit x un vecteur non nul appartenant à !Ku, c'est-à-dire x = au avec a $\neq 0$ (<sub>car</sub> <sub>x</sub> $\neq \mathbf { 0 } _ { E } )$ . Calculons f (x) . Puisque $f$ est linéaire , on a : 

$$
f (\boldsymbol {x}) = f (\alpha \boldsymbol {u}) = \alpha f (\boldsymbol {u}) = \alpha \lambda \boldsymbol {u} = \lambda \alpha \boldsymbol {u} = \lambda \boldsymbol {x}.
$$

Ainsi, tout vecteur non nul colinéaire à u est aussi vecteur propre associé à À. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bd2023ad-8c9b-4030-8301-e74bee27b809/321d49fd2c243ea8e3c629495371074fa2f4199c2f5579bff08b2fa6fd7c89e9.jpg)



Représentation dans $\mathbb { R } ^ { 2 }$ du cas où $f ( u ) \neq \lambda u$ (figure de gauche, le vecteur u et son image par $f$ ne sont pas colinéaires) et du cas où $f ( { \pmb u } ) = \lambda { \pmb u }$ (figure de droite, le vecteur u et son image par $f$ sont colinéaires) .


## Exemples

1 . <sub>Soit</sub> <sub>E</sub> <sub>un</sub> <sub>IR-espace</sub> <sub>vectoriel</sub> <sub>de</sub> <sub>dimension</sub> 3 <sub>muni</sub> <sub>d'une</sub> <sub>base</sub> $\pmb { { \cal B } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ On considère l'endomorphisme f de E défini par 

$$
f (e _ {1}) = e _ {1} - e _ {2} - e _ {3}, \quad f (e _ {2}) = - e _ {1} + e _ {2} - e _ {3}, \quad f (e _ {3}) = - e _ {1} - e _ {2} + e _ {3}.
$$

Le vecteur ${ \pmb u } _ { 1 } = e _ { 1 } + e _ { 2 } + e _ { 3 }$ est un vecteur propre de f associé à la valeur propre $\lambda _ { 1 } = - 1$ car 

$$
f (\boldsymbol {u} _ {1}) = f (\boldsymbol {e} _ {1}) + f (\boldsymbol {e} _ {2}) + f (\boldsymbol {e} _ {3}) = - \left(\boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + \boldsymbol {e} _ {3}\right) = - \boldsymbol {u} _ {1}.
$$

Comme nous l'avons remarqué plus haut, tout vecteur non nul colinéaire à= = $\pmb { u } _ { 1 }$ est aussi vecteur propre associé à= $\lambda _ { 1 } = - 1$ . <sub>Les</sub> <sub>deux</sub> <sub>vecteurs</sub> ${ \pmb u } _ { 2 } = { \pmb e } _ { 1 } - { \pmb e } _ { 3 }$ et2 $\pmb { u } _ { 3 } = \pmb { e } _ { 2 } - \pmb { e } _ { 3 }$ sont deux vecteurs propres de $f$ associés à la valeur propre $\lambda _ { 2 } = 2$ puisque 

$$
f (\boldsymbol {u} _ {2}) = f (\boldsymbol {e} _ {1}) - f (\boldsymbol {e} _ {3}) = 2 (\boldsymbol {e} _ {1} - \boldsymbol {e} _ {3}) = 2 \boldsymbol {u} _ {2},
$$

$$
f (\boldsymbol {u} _ {3}) = f (\boldsymbol {e} _ {2}) - f (\boldsymbol {e} _ {3}) = 2 (\boldsymbol {e} _ {2} - \boldsymbol {e} _ {3}) = 2 \boldsymbol {u} _ {3}.
$$

Tout vecteur non nul colinéaire à= $\mathbf { \delta } \mathbf { u } _ { 2 }$ ou $\dot { \textbf { a } } \pmb { u } _ { 3 }$ est aussi vecteur propre associé à $\lambda _ { 2 } = 2 .$ . Remarquons que les deux vecteurs $\mathbf { \delta } \mathbf { u } _ { 2 }$ et ${ \bf { u } } _ { 3 }$ sont linéairement indé- pendants. Toute combinaison linéaire non nulle de= $\mathbf { \delta } \mathbf { u } _ { 2 }$ et $\mathbf { \delta } \mathbf { u } _ { 3 }$ est aussi vecteur propre associé à $\lambda _ { 2 } = 2 .$ Vérifions-le. Soit $\pmb { x } = \alpha \pmb { u } _ { 2 } + \beta \pmb { u } _ { 3 }$ avec $( \alpha , \beta ) \neq ( 0 , 0 )$ $\mathrm { L e }$ vecteur x ainsi défini est alors nécessairement non nul (puisque= $\mathbf { \delta } \mathbf { u } _ { 2 }$ et u3 forment une famille libre) et $f ( \pmb { x } ) = 2 \pmb { x }$ . En efet, puisque $f$ est linéaire, 

$$
\begin{array}{l} f (\boldsymbol {x}) = f (\alpha \boldsymbol {u} _ {2} + \beta \boldsymbol {u} _ {3}) = \alpha f (\boldsymbol {u} _ {2}) + \beta f (\boldsymbol {u} _ {3}) \\ = \alpha 2 \boldsymbol {u} _ {2} + \beta 2 \boldsymbol {u} _ {3} = 2 (\alpha \boldsymbol {u} _ {2} + \beta \boldsymbol {u} _ {3}) = 2 \boldsymbol {x}. \end{array}
$$

Comme nous le verrons par la suite $\lambda _ { 1 } = - 1 \mathrm { e t } \lambda _ { 2 } = 2$ sont les deux seul<sup>es</sup> valeurs propres de $f$ 

2 . Considérons à présent le IR-espace vectoriel ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ des applications dé<sup>finies</sup> sur IR à valeurs dans IR et indéfiniment dérivables sur IR. Cet espace est d<sup>e</sup> dimension infinie. Considérons l'application linéaire f qui à un élément $\varphi$ de ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ lui associe son application dérivée : 

$$
\begin{array}{c c c} f: \mathcal {C} ^ {\infty} (\mathbb {R}) & \longrightarrow & \mathcal {C} ^ {\infty} (\mathbb {R}) \\ \varphi & \longmapsto & \varphi^ {\prime} \end{array} .
$$

L'application f est un endomorphisme dex f- E ${ \mathcal { C } } ^ { \infty } ( \mathbb { R } )$ et toute application de la forme E $\mapsto \mathbf { e } ^ { \lambda x }$ avec $\lambda \in \mathbb { R }$ est vecteur propre de f associé à la valeur propre $\lambda \in \mathbb { R }$ car, pour tout $x \in \mathbb { R }$ 

$$
\left(\mathrm{e} ^ {\lambda x}\right) ^ {\prime} = \lambda \mathrm{e} ^ {\lambda x}.
$$

L'ensemble des valeurs propres de $f$ est donc l'ensemble R Remarquons que cet ensemble est infini. 

## 12.1 .2 Caractérisation des valeurs propres

On note id $\mathbf { \Sigma } _ { E } : \mathbf { 1 } : \mathbf { 1 } \mathbf { 1 } \in E \longmapsto \mathbf { x } \in E$ l'application identité de E. Soient $\lambda \in \mathbb { K }$ une valeur propre de l'endomorphisme f de $E$ et u un vecteur propre associé à À . On a les équivalences suivantes : 

$$
f (\boldsymbol {u}) = \lambda \boldsymbol {u} \quad \Longleftrightarrow \quad (f - \lambda \operatorname{id} _ {E}) (\boldsymbol {u}) = \mathbf {0} _ {E} \quad \Longleftrightarrow \quad \boldsymbol {u} \in \operatorname{Ker} (f - \lambda \operatorname{id} _ {E}).
$$

L'existence d'un vecteur propre u, qui est nécessairement non nul, signifie que le noyau de l'endomorphisme $f - \lambda { \mathrm { i d } } _ { E }$ n 'est pas réduit au vecteur nul ou, de manière équivalente, que l'endomorphisme $f - \lambda { \operatorname { i d } } _ { E }$ n 'est pas injectif. 

On peut par conséquent énoncer la caractérisation suivante. 

PROPOSITION 1 2.1 Soient E un OC-espace vectoriel et f un endomorphismeE de E. Une condition nécessaire et sufisante pour que $\lambda \in \mathbb { K }$ soit valeur propre de f est que l 'endomorphisme $f - \lambda { \mathrm { i d } } _ { E }$ ne soit pas injectif. 

## Une valeur propre peut-elle être nulle ?

Bien évidemment, la réponse est « oui ${ \boldsymbol { \gg } } . ^ { ( 1 ) }$ En efet, 0 est valeur propre d'un endomorphisme f de $E$ signifie qu'il existe un vecteur non nul u de $E$ tel que ${ f ( { \pmb u } ) = 0 \pmb u = 0 } _ { E }$ . Autrement dit, 0 est valeur propre de f signifie que 

$$
\operatorname{Ker} f \neq \{\mathbf {0} _ {E} \},
$$

c'est-à-dire que f n 'est pas injectif. Ainsi, une condition nécessaire et sufisante pour que 0 soit valeur propre de f est que $f$ ne soit pas injectif 

PROPOSITION 1 2 . 2 Soient E un IK.-espace vectoriel, E $f$ un endomorphisme de E et $( \lambda , \pmb { u } ) \in \mathbb { K } \times \left( E \setminus \{ \mathbf { 0 } _ { E } \} \right)$ un élément propre de $f .$ . Alors, pour tou $k \in \mathbb { N } ^ { * } , ~ ( \lambda ^ { k } , \pmb { u } )$ est un élément propre de $f ^ { k }$ où 

$$
f ^ {k} \stackrel {{n o t.}} {{=}} \underbrace {f \circ f \circ \ldots \circ f} _ {k   f o i s}.
$$

De plus, si l est bijectif alors $\lambda \neq 0$ et $( \lambda ^ { - 1 } , \pmb { u } )$ est un élément propre de $f ^ { - 1 }$ 

Démonstration Soit $( \lambda , \pmb { u } ) \in \mathbb { K } \times \left( E \setminus \{ \mathbf { 0 } _ { E } \} \right)$ un élément propre de $f .$ . Montrons que $( \lambda ^ { k } , \pmb { u } )$ est un élément propre de $f ^ { k }$ pour tout $k \in \mathbb { N } ^ { * }$ . Efectuons une récurrence sur l'entier $k .$ La propriété est immédiate pour $k = 1$ . <sub>Supposons</sub> que $( \lambda ^ { k - 1 } , \pmb { u } )$ soit un élément propre de $f ^ { k - 1 }$ avec $k \geqslant 2$ (c 'est notre hypothèse de récurrence) et déduisons-en que $( \lambda ^ { k } , \pmb { u } )$ est un élément propre deà $f ^ { k }$ $\mathrm { P a r }$ hypothèse, $f ^ { k - 1 } ( u ) = \lambda ^ { k - 1 } u$ . En appliquant $f$ cette égalité et en utilisant la propriété de linéarité de $f ,$ on obtient : 

$$
f ^ {k} (\boldsymbol {u}) = f \left(\lambda^ {k - 1} \boldsymbol {u}\right) = \lambda^ {k - 1} f (\boldsymbol {u}) = \left(\lambda^ {k - 1} \times \lambda\right) \boldsymbol {u}
$$

où il a été tenu compte que $( \lambda , \pmb { u } )$ était un élément propre de $f .$ . On a ainsi obtenu l'égalité : $f ^ { k } ( u ) = \lambda ^ { k } u$ , ce qui montre que $( \lambda ^ { k } , \pmb { u } )$ est élément propre de $f ^ { k }$ . Supposons à présent l bijectif. Ainsi, $f$ est inj ectif et $\lambda \neq 0$ (nous utilisons ici la caractérisation suivante : 0 est valeur propre $\mathrm { \dot { d } }  ' \mathrm { u n }$ endomorphisme $f$ si et seulement si, l n'est pas injectif) . Par hypothèse,à $f ( \pmb { u } ) = \lambda \pmb { u } .$ . Appliquons $f ^ { - 1 }$ (qui existe car $f$ est bijective) cette égalité . On obtient : 

$$
f ^ {- 1} (f (\boldsymbol {u})) = f ^ {- 1} (\lambda \boldsymbol {u}).
$$

Or, $f ^ { - 1 } ( f ( \pmb { u } ) ) = \pmb { u }$ (par définition de $f ^ { - 1 } )$ et $f ^ { - 1 } ( \lambda \pmb { u } ) = \lambda f ^ { - 1 } ( \pmb { u } )$ puisque $f ^ { - 1 }$ est linéaire. On en déduit l 'égalité : 

$$
\frac {1}{\lambda} \boldsymbol {u} = f ^ {- 1} (\boldsymbol {u}),
$$

ce qui montre que $( \lambda ^ { - 1 } , \pmb { u } )$ est élément propre de $f ^ { - 1 }$ 

## 12.2 Sous-espaces propres

## 12.2.1 Définition

Soit $f$ un endomorphisme d 'un IK.-espace vectoriel E. Considérons deux vecteursà propres u et v associés la même valeur propre À deE $f .$ . <sub>On</sub> <sub>vérifie</sub> <sub>que</sub> <sub>tout</sub> vecteur non nul de la forme $\alpha \pm \beta \pmb { v }$ avec $( \alpha , \beta ) \in \mathbb { K } ^ { 2 }$ est aussi vecteur propre associé à À. En efet, 

$$
f (\alpha \boldsymbol {u} + \beta \boldsymbol {v}) = \alpha f (\boldsymbol {u}) + \beta f (\boldsymbol {v}) = \alpha \lambda \boldsymbol {u} + \beta \lambda \boldsymbol {v} = \lambda (\alpha \boldsymbol {u} + \beta \boldsymbol {v}).
$$

Rappelons qu'un vecteur propre est (par définition) non nul. Aussi, pour que <sub>l'</sub>ensemble formé de tous les vecteurs propres associés à la valeur propre À <sub>d</sub>éfinisse un sous-espace vectoriel, il faut lui adjoindre le vecteur nul. 

DÉFINITION 1 2 . 2 Soient f un endormorphisme d 'un OC- espace vectoriel Eà et $\lambda \in \mathbb { K }$ une valeur propre de f . On appelle sous-espace propre associé À, et on note $E _ { \lambda }$ , le sous-espace vectoriel de E constitué des vecteurs propres associés à À et du vecteur nul. A utrement dit, 

$$
E _ {\lambda} \stackrel {{d e f.}} {{=}} \left\{\boldsymbol {x} \in E \mid f (\boldsymbol {x}) = \lambda \boldsymbol {x} \right\} = \operatorname{Ker} \left(f - \lambda \mathrm{id} _ {E}\right).
$$

## Remarques

1 . Tous les vecteurs de l 'espace propre $E _ { \lambda }$ sont des vecteurs propres de f (associés à la valeur propre À) , à l'exception du vecteur nul . 

2 . Si $\pmb { u } \in E$ est u n vecteur propre associé à $\lambda \in \mathbb { K }$ alors $\mathbb { K } \pmb { u } \subset E _ { \lambda }$ 

3. Si 0 est valeur propre de f alors $E _ { 0 } = \mathrm { K e r } f .$ . En d'autres termes, si 0 est valeur propre de f alors le sous-espace propre de f associé à 0 est le noyau de f. 

## 12.2.2 Some de sous-espaces propres

Soient $E _ { \lambda _ { 1 } }$ et $E _ { \lambda _ { 2 } }$ deux sous-espaces propres de f associés aux valeurs propres distinctes $\lambda _ { 1 }$ et $\lambda _ { 2 }$ . Nous allons montrer que les deux sous-espaces $E _ { \lambda _ { 1 } }$ et $E _ { \lambda _ { 2 } }$ sont en somme directe dans E. Rappelons qu'une condition nécessaire et suffisante pour que deux sous-espaces soient en somme directe est que leur intersection soit réduite au vecteur nul (voir la proposition 8 . 1 6 , page 354) . Pour le cas présent , on doit vérifier que 

$$
E _ {\lambda_ {1}} \cap E _ {\lambda_ {2}} = \{\mathbf {0} _ {E} \}.
$$

C'est immédiat . En efet , si $\pmb { u } \in E _ { \lambda _ { 1 } } \cap E _ { \lambda _ { 2 } }$ , alors $f ( { \pmb u } ) = \lambda _ { 1 } { \pmb u }$ et $f ( \pmb { u } ) = \lambda _ { 2 } \pmb { u }$ On obtient : 

$$
(\lambda_ {1} - \lambda_ {2}) \boldsymbol {u} = \mathbf {0} _ {E}
$$

t <sub>on</sub> <sub>en</sub> <sub>déduit</sub> $\pmb { u } = \mathbf { 0 } _ { E }$ puisque $\lambda _ { 1 } \neq \lambda _ { 2 }$ . La somme des deux sous-espaces propres $E _ { \lambda _ { 1 } }$ et $E _ { \lambda _ { 2 } }$ se note alors $E _ { \lambda _ { 1 } } \oplus E _ { \lambda _ { 2 } }$ • Bien entendu, un endomorphisme <sup>p</sup>eut posséder plus de deux sous-espaces propres . La somme de sous-espaces n'ayant été définie au chapitre 8 que dans le cas de deux sous-espaces vectoriels , <sup>no</sup>us allons généraliser les définitions de somme, somme directe et sous-espaces <sup>s</sup>upplémentaires au cas de plus de deux sous-espaces. 

DÉFINITION 1 2 . 3 Soient E un IK-espace vectoriel et $F _ { 1 } , \ldots , F _ { m }$ des sousespaces de E . 

X L a somme d e $F _ { 1 } , \ldots , F _ { m }$ est le sous-espace d e E , noté $F _ { 1 } + \ldots + F _ { m }$ , défini par 

$$
F _ {1} + \dots + F _ {m} \stackrel {{d e f.}} {{=}} \left\{\boldsymbol {x} _ {F _ {1}} + \dots + \boldsymbol {x} _ {F _ {m}} \mid \boldsymbol {x} _ {F _ {1}} \in F _ {1}, \dots , \boldsymbol {x} _ {F _ {m}} \in F _ {m} \right\}.
$$

X En particulier, la somme de $F _ { 1 } , \ldots , F _ { m }$ est dite directe si pour tout vecteur x appartenant au sous-espace $F _ { 1 } + \ldots + F _ { m }$ 

$$
\exists ! \left(\boldsymbol {x} _ {F _ {1}}, \dots , \boldsymbol {x} _ {F _ {m}}\right) \in F _ {1} \times \dots \times F _ {m} \quad \boldsymbol {x} = \boldsymbol {x} _ {F _ {1}} + \dots + \boldsymbol {x} _ {F _ {m}}.
$$

Les vecteurs $\pmb { x } _ { F _ { 1 } } , \ldots , \pmb { x } _ { F _ { m } }$ sont appelés les composants du vecteur x respectivement dans $F _ { 1 } , \ldots , F _ { m }$ . Le sous-espace vectoriel $F _ { 1 } + \ldots + F _ { m }$ se note alors $F _ { 1 } \oplus . . . \oplus F _ { m }$ 

X Enfin, les sous-espaces vectoriels $F _ { 1 } , \ldots , F _ { m }$ sont dits supplémentaires dans E si $E = F _ { 1 } \oplus . . . \oplus F _ { m }$ 

Exemple Considérons un IK-espace vectoriel E de dimension finie muni d 'une base $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ . Les droites vectorielles $\mathbb { K } e _ { 1 } , \ \mathbb { K } e _ { 2 } , \ . . . , \ \mathbb { K } e _ { n }$ sont supplémentaires dans E. On écrit alors $E = \mathbb { K } e _ { 1 }$ EB IKe2 EB . . . EB IKen . Vérifions-le. Soit x un vecteur de E. Puisque B est une base de E, 

$$
\exists ! (\alpha_ {1}, \alpha_ {2}, \dots , \alpha_ {n}) \in \mathbb {K} ^ {n} \quad x = \alpha_ {1} e _ {1} + \alpha_ {2} e _ {2} + \dots + \alpha_ {n} e _ {n}.
$$

Posant alors ${ \pmb x } _ { i } = \alpha _ { i } { \pmb e } _ { i }$ pour tout $i \in \{ 1 , \ldots , n \}$ 

$$
\exists ! \left(\boldsymbol {x} _ {1}, \boldsymbol {x} _ {2}, \dots , \boldsymbol {x} _ {n}\right) \in \mathbb {K} \boldsymbol {e} _ {1} \times \mathbb {K} \boldsymbol {e} _ {2} \times \dots \times \mathbb {K} \boldsymbol {e} _ {n} \quad \boldsymbol {x} = \boldsymbol {x} _ {1} + \boldsymbol {x} _ {2} + \dots + \boldsymbol {x} _ {n}.
$$

Les vecteurs $\pmb { x } _ { 1 } , \pmb { x } _ { 2 } , \ldots , \pmb { x } _ { n }$ sont les composants du vecteur x respectivement dans $\mathbb { K } e _ { 1 } , \mathbb { K } e _ { 2 } , \ldots , \mathbb { K } e _ { n }$ 

Revenons à présent à l'étude des sous-espaces propres . 

PROPOSITION 1 2 . 3 Soient E un IK-espace et f une application linéaire deà E dans F. Si $\lambda _ { 1 } , \ldots , \lambda _ { m }$ sont des valeurs propres de f distinctes deux deux alors la somme des sous-espaces propres correspondants $E _ { \lambda _ { 1 } } , \ldots , E _ { \lambda _ { m } }$ est directe. On la note dans ce cas $E _ { \lambda _ { 1 } } \oplus . . . \oplus E _ { \lambda _ { m } }$ 

Démonstration Soit x un vecteur appartenant au sous-espace vectoriel $E _ { \lambda _ { 1 } } + E _ { \lambda _ { 2 } } + \ldots + E _ { \lambda _ { m } }$ . Par définition de la somme de sous-espaces vectoriels il existe $( { \pmb x } _ { 1 } , { \pmb x } _ { 2 } , \ldots , { \pmb x } _ { m } ) \in E _ { \lambda _ { 1 } } \times E _ { \lambda _ { 2 } } \times \ldots \times E _ { \lambda _ { m } }$ tel que 

$$
\boldsymbol {x} = \boldsymbol {x} _ {1} + \boldsymbol {x} _ {2} + \dots + \boldsymbol {x} _ {m}.\tag{1}
$$

Montrons que cette décomposition est unique. Appliquons successivement $f ,$ $f ^ { 2 } , \ldots , f ^ { m - 1 }$ à l'égalité ( 1 ) . On obtient le système suivant : 

$$
\left\{ \begin{array}{r c l c r c l} \boldsymbol {x} & = & \boldsymbol {x} _ {1} & + & \boldsymbol {x} _ {2} & + \dots + & \boldsymbol {x} _ {m} \\ f (\boldsymbol {x}) & = & \lambda_ {1} \boldsymbol {x} _ {1} & + & \lambda_ {2} \boldsymbol {x} _ {2} & + \dots + & \lambda_ {m} \boldsymbol {x} _ {m} \\ f ^ {2} (\boldsymbol {x}) & = & \lambda_ {1} ^ {2} \boldsymbol {x} _ {1} & + & \lambda_ {2} ^ {2} \boldsymbol {x} _ {2} & + \dots + & \lambda_ {m} ^ {2} \boldsymbol {x} _ {m} \\ f ^ {m - 1} (\boldsymbol {x}) & = & \lambda_ {1} ^ {m - 1} \boldsymbol {x} _ {1} & + & \lambda_ {2} ^ {m - 1} \boldsymbol {x} _ {2} & + \dots + & \lambda_ {m} ^ {m - 1} \boldsymbol {x} _ {m} \end{array} \right.\tag{S}
$$

où il a été tenu compte, pour tout $k \in \{ 1 , 2 , \ldots , m \}$ , que 

$$
f (\boldsymbol {x} _ {k}) = \lambda_ {k} \boldsymbol {x} _ {k}, \quad f ^ {2} (\boldsymbol {x} _ {k}) = \lambda_ {k} ^ {2} \boldsymbol {x} _ {k}, \quad \dots , \quad f ^ {m - 1} (\boldsymbol {x} _ {k}) = \lambda_ {k} ^ {m - 1} \boldsymbol {x} _ {k}
$$

car $\pmb { x } _ { k } \in E _ { \lambda _ { k } }$ (voir la proposition 1 2 . 2 , page 546) . Le système linéaire (S) est un système carré, d'inconnue le m-uplet $\left( \pmb { x } _ { 1 } , \pmb { x } _ { 2 } , \ldots , \pmb { x } _ { m } \right)$ de $E _ { \lambda _ { 1 } } \times E _ { \lambda _ { 2 } } \times . . . \times E _ { \lambda _ { m } }$ Son déterminant est connu. C 'est le déterminant de Vandermonde d'ordre m associé aux coeficients $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { m }$ · Il a fait l 'objet d 'un exercice de synthèse au chapitre 1 1 (voir page 534) . Il est donné par 

$$
\left| \begin{array}{c c c c} 1 & 1 & & 1 \\ \lambda_ {1} & \lambda_ {2} & & \lambda_ {m} \\ \vdots & \vdots & & \vdots \\ \lambda_ {1} ^ {m - 1} & \lambda_ {2} ^ {m - 1} & & \lambda_ {m} ^ {m - 1} \end{array} \right| = \prod_ {1 \leqslant i <   j \leqslant m} (\lambda_ {j} - \lambda_ {i}).
$$

Il est non nul puisque les valeurs propres $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { m }$ sont supposées distinctes deux à deux. Le système linéaire (S) est donc de Cramer : il existe un unique m-uplet $( \pmb { x } _ { 1 } , \pmb { x } _ { 2 } , \dots , \pmb { x } _ { m } )$ de $E _ { \lambda _ { 1 } } \times E _ { \lambda _ { 2 } } \times . . . \times E _ { \lambda _ { m } }$ ' solution du système (S) ; ceci montre l'unicité de la décomposition ( 1 ) D 

## Conséquence

Une conséquence immédiate de la proposition 1 2 . 3 est que m vecteurs propres associés à m valeurs propres distinctes deux à deux forment une famille libre dans E. Mieux encore, si $\mathcal { L } _ { 1 } , \ldots , \mathcal { L } _ { m }$ désignent des familles libres constituées de vecteurs propres appartenant respectivement à= $E _ { \lambda _ { 1 } } , \ldots , E _ { \lambda _ { m } }$ , alors la famille $\mathcal { L } = \left( \mathcal { L } _ { 1 } , \ldots , \mathcal { L } _ { m } \right)$ , obtenue par la réunion de ces m familles, est aussi une famille libre dans E. En efet , si on note $\mathcal { L } _ { 1 } = \big ( \pmb { u } _ { 1 } ^ { ( 1 ) } , \pmb { u } _ { 2 } ^ { ( 1 ) } , \dots , \pmb { u } _ { n _ { 1 } } ^ { ( 1 ) } \big ) , \dots , \mathcal { L } _ { m } =$ $( \pmb { u } _ { 1 } ^ { ( m ) } , \pmb { u } _ { 2 } ^ { ( m ) } , \dots , \pmb { u } _ { n _ { m } } ^ { ( m ) } )$ et $\mathcal { L }$ la famille obtenue par la réunion de ces familles , 

$$
\mathcal {L} = \bigl (\underbrace {\boldsymbol {u} _ {1} ^ {(1)} , \boldsymbol {u} _ {2} ^ {(1)} , \ldots , \boldsymbol {u} _ {n _ {1}} ^ {(1)}} _ {\in E _ {\lambda_ {1}}}, \ldots , \underbrace {\boldsymbol {u} _ {1} ^ {(m)} , \boldsymbol {u} _ {2} ^ {(m)} , \ldots , \boldsymbol {u} _ {n _ {m}} ^ {(m)}} _ {\in E _ {\lambda_ {m}}} \bigr),
$$

alors, d e l a relation d e liaison 

$$
\underbrace {\alpha_ {1} ^ {(1)} \boldsymbol {u} _ {1} ^ {(1)} + \ldots + \alpha_ {n _ {1}} ^ {(1)} \boldsymbol {u} _ {n _ {1}} ^ {(1)}} _ {\in E _ {\lambda_ {1}}} + \ldots + \underbrace {\alpha_ {1} ^ {(m)} \boldsymbol {u} _ {1} ^ {(m)} + \ldots + \alpha_ {n _ {m}} ^ {(m)} \boldsymbol {u} _ {n _ {m}} ^ {(m)}} _ {\in E _ {\lambda_ {m}}} = \mathbf {0} _ {E},
$$

on déduit , puisque la somme des sous-espaces $E _ { \lambda _ { 1 } } , \ldots , E _ { \lambda _ { m } }$ est directe, qu<sub>e</sub> 

$$
\left\{ \begin{array}{r c l} \alpha_ {1} ^ {(1)} \pmb {u} _ {1} ^ {(1)} + \dots + \alpha_ {n _ {1}} ^ {(1)} \pmb {u} _ {n _ {1}} ^ {(1)} & = & \mathbf {0} _ {E} \\ \alpha_ {1} ^ {(m)} \pmb {u} _ {1} ^ {(m)} + \dots + \alpha_ {n _ {m}} ^ {(m)} \pmb {u} _ {n _ {m}} ^ {(m)} & = & \mathbf {0} _ {E} \end{array} \right.
$$

$\mathbf { D } _ { } ^ { \prime } \mathrm { o } \dot { \mathbf { u } }$ , puisque chacune des familles $\mathcal { L } _ { 1 } , \ldots , \mathcal { L } _ { m }$ est libre, 

$$
\left\{ \begin{array}{l l} \alpha_ {1} ^ {(1)} = \ldots = \alpha_ {n _ {1}} ^ {(1)} = 0 \\ \alpha_ {1} ^ {(m)} = \ldots = \alpha_ {n _ {m}} ^ {(m)} = 0 \end{array} \right.
$$

On a donc montré que la famille $\mathcal { L } = \left( \mathcal { L } _ { 1 } , \ldots , \mathcal { L } _ { m } \right)$ était libre. 

Le sous-espace $E _ { \lambda _ { 1 } } \oplus E _ { \lambda _ { 2 } } \oplus . . . \oplus E _ { \lambda _ { m } }$ n'ayant aucune raison d'être l'espace $E$ tout entier, les sous-espaces propres $E _ { \lambda _ { 1 } } , E _ { \lambda _ { 2 } } , . . . , E _ { \lambda _ { m } }$ ne sont pas nécessairement supplémentaires dans E. Mais rien ne s'oppose à ce qu 'ils le soient , et dans ce cas particulier, on dira que l'endomorphisme $f$ est diagonalisable. Nous reviendrons plus en détail sur ce point dans la suite du chapitre. 

EXERCICE 1 Soient E un <C-espace et $f \in { \mathcal { L } } _ { \mathbb { C } } ( E )$ vérifiant $f \circ f \circ f = \operatorname { i d } _ { E }$ Soit $\mathbf { j } = - 1 / 2 + \mathbf { i } \sqrt { 3 } / 2$ . Montrer que 

$$
E = \operatorname{Ker} \left(f - \mathrm{id} _ {E}\right) \oplus \operatorname{Ker} \left(f - \mathrm{jid} _ {E}\right) \oplus \operatorname{Ker} \left(f - \mathrm{j} ^ {2} \mathrm{id} _ {E}\right).
$$

## 12.3 Cas d'un espace de dimension finie

On se restreint maintenant au cas où $E$ est un OC-espace vectoriel de dimension finie et on note $\dim _ { \mathbb { K } } ( E ) = n$ 

## 12.3.1 Écriture sous forme matricielle

On munit l'espace E d'une base $B = ( e _ { 1 } , e _ { 2 } , \ldots , e _ { n } )$ · Soient $f$ un endomorphisme de E, ,\ une valeur propre de $f ~ ( \lambda \in \mathbb { K } )$ et x un vecteur propre deaij �J,j,; $f$ associé à $\lambda \ ( { \pmb x } \in E$ et ${ \pmb x } \neq { \bf 0 } _ { E } )$ . En notant $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ la matrice (carrée d'ordre $^ { n ) }$ associée à f relativement à B et X la matrice-colonne formée des coordonnées $x _ { 1 } , x _ { 2 } , \ldots , x _ { n }$ du vecteur propre x dans la même base $B ,$ l'égalité vectorielle 

$$
f (\boldsymbol {x}) = \lambda \boldsymbol {x}
$$

s'écrit dans la base B sous la forme matricielle 

$$
\mathrm{AX} = \lambda \mathrm{X},
$$

<sub>c</sub>'est-à-dire, 

$$
\left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n n} \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right) = \lambda \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right).
$$

<sub>On</sub> <sub>étend</sub> <sub>aux</sub> <sub>matrices</sub> <sub>carrées</sub> <2l <sub>les</sub> <sub>notions</sub> <sub>définies</sub> <sub>sur</sub> <sub>les</sub> <sub>endomorphismes.</sub> 

DÉFINITION 1 2 .4 Soit A une matrice carrée d 'ordre n à coeficients dans OC. ;< On appelle valeur propre de A tout scalaire $\lambda \in \mathbb { K }$ pour lequel il existe une matrice-colonne $\mathbf { X } \in \mathrm { M } _ { n , 1 } ( \mathbb { K } )$ non nulle telle que 

$$
\mathrm{AX} = \lambda \mathrm{X}.
$$

La matrice-colonne $\mathbf { X } \in \mathbf { M } _ { n , 1 } ( \mathbb { K } )$ est appelée vecteur propre de A associé à À et le couple $( \lambda , \mathrm { X } )$ se nomme élément propre de A . 

;< On appelle espace propre de A associé à À, et on note $E _ { \lambda }$ , l e sous- espace de $\mathrm { M } _ { n , 1 } ( \mathbb { K } )$ défini par 

$$
E _ {\lambda} \stackrel {d e f.} {=} \left\{\mathrm{X} \in \mathrm{M} _ {n, 1} (\mathbb {K}) \Big | \mathrm{AX} = \lambda \mathrm{X} \right\}.
$$

)< On appelle spectre de A le sous-ensemble de lK constitué de toutes les valeurs propres de A. On le note $\operatorname { S p } ( \mathbf { A } )$ 

## 12.3.2 Calcul des valeurs propres

Commençons par donner une caractérisation des valeurs propres, plus pratique que celle de la proposition 1 2 . 1 . On note $\mathrm { I } _ { n }$ la matrice unité d'ordre n. O n rappelle que $\mathrm { I } _ { n }$ est inversible e t que c 'est la matrice associée à l'application identité relativement à n'importe quelle base de E. Puisque $\mathbf { A } = \mathbf { M a t } _ { B } ( f )$ , la matrice associée à l'endomorphisme $f - \lambda \operatorname { i d } _ { E }$ relativement à B est $\mathbf { A } - \lambda \mathbf { I } _ { n }$ D'après l a proposition 1 2 . 1 , 

$$
\lambda \text {   valeur   propre   de   } f \quad \iff \quad f - \lambda \operatorname{id} _ {E} \text {   non   injectif. }\tag{2}
$$

D'après le corollaire 9.5 (voir page 398) , puisque l 'espace E est de dimension finie, on a équivalence entre les propriétés d'injectivité et de bijectivité de l 'endomorphisme $f - \lambda { \operatorname { i d } } _ { E }$ . Autrement dit , 

$$
f - \lambda \operatorname{id} _ {E} \text {   non   injectif   } \quad \Longleftrightarrow \quad f - \lambda \operatorname{id} _ {E} \text {   non   bijectif.   }\tag{3}
$$

Rappelons qu'une condition nécessaire et sufisante pour qu'un endomorphism<sub>e</sub> soit bijectif est que sa matrice représentative dans n'importe quelle base so<sub>i</sub> inversible (voir la proposition 1 0 . 1 2 , page 454) . On a ainsi l'équivalence : 

$$
f - \lambda \operatorname{id} _ {E} \text {   non   bijectif   } \quad \Longleftrightarrow \quad A - \lambda I _ {n} \text {   non   invertible. }\tag{4}
$$

Enfin, la matrice $\mathbf { A } - \lambda \mathbf { I } _ { n }$ est non inversible si et seulement si, son déterminan<sub>t</sub> est nul. En regroupant ce dernier résultat avec les trois équivalences (2) , (3) et (4) , on obtient finalement l 'équivalence suivante : 

$$
\lambda \text {   valeur   propre   de   } f \quad \iff \quad \det (A - \lambda I _ {n}) = 0.
$$

On a ainsi établi la proposition suivante. 

PROPOSITION 1 2 . 4 Soient E un OC- espace vectoriel de dimension n muni d 'une base $B , f$ un endomorphisme de E et A sa matrice associée relativement à B. Une condition nécessaire et sufisante pour que $\lambda \in \mathbb { K }$ soit valeur propre de f est que 

$$
\det \left(\mathrm{A} - \lambda \mathrm{I} _ {n}\right) = 0.
$$

On en déduit que, pour que 0 soit valeur propre de A, il faut et il sufit que <let $( \mathrm { A } ) = 0 , \mathrm { c } ^ { \mathrm { * } } \mathrm { e s t - \mathsf { \bar { a } - d i r e } }$ que A ne soit pas inversible (d'après la proposition 1 1 . 2 , page 505) . On a ainsi montré la caractérisation suivante. 

COROLLAIRE 1 2 . 1 Une condition nécessaire et sufisante pour qu 'une ma trice carrée A soit inversible est que 0 ne soit pas valeur propre de A. En d 'autres termes, pour toute matrice A carrée d 'ordre n sur OC, on a l 'équiva lence : 

$$
\mathrm{A} \in \operatorname{GL} _ {n} (\mathbb {K}) \quad \Longleftrightarrow \quad 0 \not \in \operatorname{Sp} (\mathrm{A}).
$$

Étant donnée la matrice $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ , l ' application $\lambda \in \mathbb { K } \longmapsto \operatorname* { d e t } \left( \mathrm { A } - \lambda \mathrm { I } _ { n } \right) \in \mathbb { K }$ est une application polynomiale de degré n. Cela conduit naturellement à la définition suivante. 

## DÉFINITION 1 2 . 5 Soit A une matrice carrée d 'ordre n sur K

)( On appelle polynôme caractéristique de A le polynôme à coeficients dans OC, de degré n , noté $P _ { \mathbf { A } }$ , défini par 

$$
\forall \lambda \in \mathbb {K} \quad P _ {\mathrm{A}} (\lambda) \stackrel {{d e f.}} {{=}} \det \left(\mathrm{A} - \lambda \mathrm{I} _ {n}\right).
$$

)( L 'équation algébrique $P _ { \bf A } ( \lambda ) = 0 ,$ d 'inconnue le scalaire À de $\mathbb { K } ,$ s 'appelle équation caractéristique associée à la matrice A . 

La détermination des valeurs propres d e f dans OC équivaut a u calcul des <sup>zé</sup>r<sup>os</sup> du polynôme caractéristique $P _ { \mathbf { A } } \in \mathbb { K } [ X ]$ de degré n. En efet, $\lambda \in \mathbb { K }$ est valeur propre de f équivaut à $P _ { \mathrm { { A } } } ( \lambda ) = 0$ , c’est-à-dire à 

$$
\left| \begin{array}{c c c} a _ {1 1} - \lambda & a _ {1 2} & a _ {1 n} \\ a _ {2 1} & a _ {2 2} - \lambda & a _ {2 n} \\ \vdots & \vdots & \vdots \\ a _ {n 1} & a _ {n 2} & a _ {n n} - \lambda \end{array} \right| = 0.
$$

Exemple Soit E un R-espace vectoriel de dimension 3 muni d’une base $\boldsymbol { B } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ . Reprenons l’exemple de l’endomorphisme $f$ qui au vecteur ${ \pmb x } ,$ de coordonnées x1, x2, x3 dans $B ,$ , associe le vecteur ${ \pmb y } ,$ de coordonnées $y _ { 1 } , y _ { 2 }$ $y _ { 3 }$ dans B telles que 

$$
y _ {1} = x _ {1} - x _ {2} - x _ {3}, \quad y _ {2} = - x _ {1} + x _ {2} - x _ {3}, \quad y _ {3} = - x _ {1} - x _ {2} + x _ {3}.
$$

Relativement à la base $B ,$ la matrice associée à $f$ est 

$$
\mathrm{A} = \left( \begin{array}{r r r} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right).
$$

Le polynôme caractéristique de A est donné par 

$$
\forall \lambda \in \mathbb {K} P _ {\mathrm{A}} (\lambda) = - (\lambda + 1) (\lambda - 2) ^ {2}.
$$

Détaillons les calculs. Soit $\lambda \in \mathbb { K }$ . Commençons par retrancher la troisième colonne à la première $( \mathrm { C } _ { 1 } \longleftarrow \mathrm { C } _ { 1 } - \mathrm { C } _ { 3 } )$ : 

$$
\left| \begin{array}{c c c} 1 - \lambda & - 1 & - 1 \\ - 1 & 1 - \lambda & - 1 \\ - 1 & - 1 & 1 - \lambda \end{array} \right| = \left| \begin{array}{c c c} 2 - \lambda & - 1 & - 1 \\ 0 & 1 - \lambda & - 1 \\ \lambda - 2 & - 1 & 1 - \lambda \end{array} \right|.
$$

Puis développons par rapport à la première colonne : 

$$
\left| \begin{array}{c c c} 2 - \lambda & - 1 & - 1 \\ 0 & 1 - \lambda & - 1 \\ \lambda - 2 & - 1 & 1 - \lambda \end{array} \right| = (2 - \lambda) \underbrace {\left| \begin{array}{c c} 1 - \lambda & - 1 \\ - 1 & 1 - \lambda \end{array} \right|} _ {= \lambda (\lambda - 2)} + (\lambda - 2) \underbrace {\left| \begin{array}{c c} - 1 & - 1 \\ 1 - \lambda & - 1 \end{array} \right|} _ {= 2 - \lambda}.
$$

On obtient ainsi : 

$$
\left| \begin{array}{c c c} 2 - \lambda & - 1 & - 1 \\ 0 & 1 - \lambda & - 1 \\ \lambda - 2 & - 1 & 1 - \lambda \end{array} \right| = - (\lambda + 1) (\lambda - 2) ^ {2}.
$$

Les valeurs propres de $\mathbf { A } ,$ et donc de $f ,$ , sont les deux réels -1 et 2. On écrit : $\mathrm { S p } ( \mathrm { A } ) = \{ - \bar { 1 } , 2 \}$ 

## Remarques

1 . Soit $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant 2 }$ une matrice carrée d'ordre 2. Pour tout $\lambda \in \mathbb { K } ,$ 

$$
\begin{array}{r l r} {\left| \begin{array}{c c} a _ {1 1} - \lambda & a _ {1 2} \\ a _ {2 1} & a _ {2 2} - \lambda \end{array} \right|} & = & {(a _ {1 1} - \lambda) (a _ {2 2} - \lambda) - a _ {1 2} a _ {2 1}} \\ & = & {\lambda^ {2} - (\underbrace {a _ {1 1} + a _ {2 2}} _ {= \operatorname{Tr} (\mathrm{A})} \lambda + \underbrace {a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}} _ {= \det (\mathrm{A})}} \end{array}
$$

et , comme indiqué sous les accolades, on remarque que les scalaires $a _ { 1 1 } + a _ { 2 2 }$ et $a _ { 1 1 } a _ { 2 2 } - a _ { 1 2 } a _ { 2 1 }$ sont respectivement la trace et le déterminant de A. Par conséquent, 

$$
\forall \lambda \in \mathbb {K} P _ {\mathrm{A}} (\lambda) = \lambda^ {2} - \operatorname{Tr} (\mathrm{A}) \lambda + \det (\mathrm{A}).
$$

Plus généralement, si $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ est une matrice carrée d'ordre n alors 

$$
\forall \lambda \in \mathbb {K} \quad P _ {\mathrm{A}} (\lambda) = (- 1) ^ {n} \lambda^ {n} + (- 1) ^ {n - 1} \operatorname{Tr} (\mathrm{A}) \lambda^ {n - 1} + \dots + \det (\mathrm{A}).
$$

2 . Si une matrice $\mathbf { A } = ( a _ { i j } ) _ { 1 \leqslant i , j \leqslant n }$ de $\mathrm { M } _ { n } ( \mathbb { K } )$ est triangulaire supérieure ou inférieure, alors ses valeurs propres sont les éléments de sa diagonale puisque 

$$
\forall \lambda \in \mathbb {K} P _ {\mathrm{A}} (\lambda) = \prod_ {i = 1} ^ {n} (a _ {i i} - \lambda).
$$

C 'est en particulier aussi le cas lorsque A est diagonale. 

Remarquons que le calcul des valeurs propres de l'endomorphisme f de E s'efca fectue en résolvant l 'équation caractéristiqueà $P _ { \mathbf { A } } ( \lambda ) = 0$ où le polynôme ractéristique $P _ { \mathbf { A } }$ est défini partir de la matrice A, elle-même définie à partir d'une base B de E. La question suivante est alors légitime. 

## Le calcul des valeurs propres dépend-il de la base choisie ?

La réponse cette question est non Pour le vérifier, considérons une deuxième base C de l'espace E et désignons par B la matrice représentative de f dans C . Le polynôme caractéristique de B est défini par : 

$$
\forall \lambda \in \mathbb {K} P _ {\mathrm{B}} (\lambda) = \det (\mathrm{B} - \lambda \mathrm{I} _ {n}).
$$

Les deux matrices A et B sont semblables car elles représentent l e même endo morphisme dans des bases diférentes. Elles vérifient ainsi : 

$$
\mathbf {B} = \mathbf {P} ^ {- 1} \mathbf {A P}
$$

où P désigne la matrice de passage de B C. Vérifions que $P _ { \mathrm { B } } ( \lambda ) = P _ { \mathrm { A } } ( \lambda )$ pour tout $\lambda \in \mathbb { K }$ Soit $\lambda \in \mathbb { K }$ En utilisant det $\left( \mathrm { P } ^ { - 1 } \right) \ = \ 1 / \operatorname* { d e t } ( \mathrm { \vec { P } } )$ <sub>(</sub>voir la proposition 1 1 .3, page 505) , on vérifie : 

$$
\begin{array}{r c l} P _ {\mathrm{B}} (\lambda) & = & \det \bigl (\mathrm{P} ^ {- 1} \mathrm{AP} - \lambda \mathrm{P} ^ {- 1} \mathrm{P} \bigr) \\ & = & \det \bigl (\mathrm{P} ^ {- 1} (\mathrm{AP} - \lambda \mathrm{P}) \bigr) = \det \bigl (\mathrm{P} ^ {- 1} (\mathrm{A} - \lambda \mathrm{I} _ {n}) \mathrm{P} \bigr) \\ & = & \det \bigl (\mathrm{P} ^ {- 1} \bigr) \times \det \bigl (\mathrm{A} - \lambda \mathrm{I} _ {n} \bigr) \times \det \bigl (\mathrm{P} \bigr) \\ & = & \det \bigl (\mathrm{A} - \lambda \mathrm{I} _ {n} \bigr) \\ & = & P _ {\mathrm{A}} (\lambda). \end{array}
$$

Le polynôme caractéristique $P _ { \mathbf { A } }$ est par conséquent invariant lorsqu 'on remplace A par une matrice semblable ou, de manière équivalente, lorsqu'on représente f dans des bases diférentes. On le note ainsi $P _ { f }$ et on dit que $P _ { f }$ est le polynôme aractéristique de l'endomorphisme $f .$ On a : 

$$
\forall \lambda \in \mathbb {K} \quad P _ {f} (\lambda) = \det \left(\operatorname{Mat} _ {\mathcal {B}} (f) - \lambda \mathrm{I} _ {n}\right) = \det \left(\operatorname{Mat} _ {\mathcal {B}} (f - \lambda \mathrm{id} _ {E})\right)
$$

pour toute base B de E. Le calcul des valeurs propres étant invariant par changement de base, nous pouvons ainsi nous placer dans n'importe quelle base de E pour calculer les valeurs propres d 'un endomorphisme f de E. 

```txt
DÉFINITION 12.6 Soient E un K-espace vectoriel de dimension finie et f un endomorphisme de E.

✗ Si λ ∈ K est une racine de multiplicité h du polynôme caractéristique de f alors on dit que λ est une valeur propre de multiplicité h (ou d'ordre h) de f.

✗ En particulier, si h = 1 alors la valeur propre est dite simple. Si h > 1 alors la valeur propre est dite multiple. Elle est dite double lorsque h = 2 et triple lorsque h = 3. 
```

## Existe-t-il toujours des valeurs propres ?

La réponse est oui à la condition que le corps ][( considéré soit algébri quement clos. C'est le cas du corps C. Rappelons que tout polynôme de <C [X] de degré n admet n racines (comptées avec leurs multiplicités) dans C (voir le théorème de d'Alembert-Gauss, page 2 5 1 ) . Le polynôme caractéristique d'un endomorphisme f d'un C-espace E se factorise ainsi dans C comme suit : 

$$
\forall \lambda \in \mathbb {K} P _ {f} (\lambda) = (- 1) ^ {n} \prod_ {i = 1} ^ {m} \left(\lambda - \lambda_ {i}\right) ^ {h _ {i}}
$$

où $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { m }$ désignent les valeurs propres distinctes de $f ,$ de multiplicités= respectives $h _ { 1 } , h _ { 2 } , . . . , h _ { m }$ et où $m \leqslant n$ et $h _ { 1 } + h _ { 2 } + \ldots + h _ { m } = n$ . Ainsi , un endomorphisme d'un C-espace vectoriel E de dimension $n ,$ admet toujours (au moins) une valeur propre (sous-entendu dans C) et le nombre de valeurs propres distinctes est inférieur ou égal à n, ce que l 'on résume par 

$$
\forall \mathrm{A} \in \mathrm{M} _ {n} (\mathbb {C}) \quad \left(\operatorname{Sp} (\mathrm{A}) \neq \emptyset \quad \text { et } \quad \operatorname{card} (\operatorname{Sp} (\mathrm{A})) \leqslant n\right).
$$

La situation est diférente lorsque l'on travaille sur le corps des nombres réels car, contrairement à C, lR n'est pas algébriquement clos. Un endomorphisme d'un IR-espace vectoriel peut ne pas avoir de valeur propre. $\mathrm { C } '$ est par exemple le cas de la matrice réelle suivante : 

$$
\mathrm{A} _ {\theta} = \left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right) \in \mathrm{M} _ {2} (\mathbb {R})
$$

où $\theta \in [ 0 , 2 \pi [$ . En efet , 

$$
\forall \lambda \in \mathbb {K} P _ {\mathrm{A} _ {\theta}} (\lambda) = \lambda^ {2} - \operatorname{Tr} (\mathrm{A} _ {\theta}) \lambda + \det (\mathrm{A} _ {\theta}) = \lambda^ {2} - 2 \lambda \cos \theta + 1.
$$

Les valeurs propres sur <C sont $\lambda _ { 1 } = \operatorname { e } ^ { \mathrm { i } \theta }$ et $\lambda _ { 2 } = \mathbf { e } ^ { - \mathrm { i } \theta }$ car 

$$
P _ {\mathrm{A} _ {\theta}} \left(\mathrm{e} ^ {\mathrm{i} \theta}\right) = P _ {\mathrm{A} _ {\theta}} \left(\mathrm{e} ^ {\mathrm{i} \theta}\right) = 0.
$$

Si $\theta \neq 0$ e t $\theta \neq \pi$ alors $\mathbf { A } _ { \theta }$ ne possède aucune valeur propre dans $\mathbb { R }$ ; son spectre est vide. En revanche, si $\theta = 0$ ou si $\theta = \pi$ alors le spectre est non vide puisque 

$$
\operatorname{Sp} \left(\mathrm{A} _ {0}\right) = \operatorname{Sp} \left(\mathrm{I} _ {2}\right) = \{1 \} \quad \text {et} \quad \operatorname{Sp} \left(\mathrm{A} _ {\pi}\right) = \operatorname{Sp} \left(- \mathrm{I} _ {2}\right) = \{- 1 \}.
$$

EXERCICE 2 Soit A une matrice carrée d'ordre n à coeficients dans !K. 1 - Soit $m \in \mathbb { N } ^ { * }$ . Montrer que si À est valeur propre de A associée au vecteur propre X alors $\lambda ^ { m }$ est valeur propre de $\mathsf { A } ^ { m }$ associée à X. 

2 - Déterminer les valeurs propres de A lorsque ${ \mathbb { A } } ^ { 2 } = { \mathbb { A } }$ (on dit que A est idempotente) ; même question lorsque $\mathbf { A } ^ { n } = \mathbf { I } _ { n }$ 

3 Supposons A inversible. Montrer que si $( \lambda , \mathrm { X } )$ est élément propre de A alors $( \lambda ^ { - 1 } , \mathbf { X } )$ est élément propre de $\mathsf { A } ^ { - 1 }$ 

## 12.3.3 Calcul des vecteurs propres

Intéressons-nous maintenant au calcul des vecteurs propres correspondant à chacune des valeurs propres . Soit ${ \pmb x } = x _ { 1 } { \pmb e } _ { 1 } + x _ { 2 } { \pmb e } _ { 2 } + . . . + x _ { n } { \pmb e } _ { n }$ un vecteu propre de f associé à la valeur propre À. Calculer x , c'est résoudre l'équation vectorielle suivante : 

$$
\big (f - \lambda \operatorname{id} _ {E} \big) (\boldsymbol {x}) = \mathbf {0} _ {E}.
$$

Les solutions sont les vecteurs d u sous-espace propre $E _ { \lambda } = \operatorname { K e r } \left( f - \lambda \operatorname { i d } _ { E } \right)$ Puisque $f - \lambda \mathrm { i d } _ { E } \ \mathrm { n } ^ { } \mathrm { e s t }$ pas injective, il existe des solutions autres que le vecteur nul. Se pose alors la question de la dimension du sous-espace propre $E _ { \lambda }$ On sait déj à que $E _ { \lambda }$ est de dimension finie et que sa dimension ne peut excéder n puisque $E _ { \lambda }$ est inclus dans E et $\dim _ { \mathbb { K } } ( E ) = n$ . Remarquons que si $\pmb { u } \neq \mathbf { 0 } _ { E }$ désigne un vecteur propre de f associé à la valeur proprec $\lambda \in \mathbb { K }$ alors, nécessairement, $\mathbb { K } \pmb { u } \subset E _ { \lambda }$ d'où 

$$
\dim_ {\mathbb {K}} (E _ {\lambda}) \geqslant 1
$$

car dimoc $( \mathbb { K } \pmb { u } ) = 1$ . Le sous-espace propre $E _ { \lambda }$ est donc de dimension supérieure ou égale à 1 . La proposition suivante complète ce résultat . 

PROPOSITION 1 2 . 5 Soit f un endomorphisme d 'un OC-espace vectoriel E de dimension finie. Si À est une valeur propre de multiplicité h de f alors 

$$
1 \leqslant \dim_ {\mathbb {K}} (E _ {\lambda}) \leqslant h.
$$

En particulier, si À est une valeur propre simple de f alors dimoc $( E _ { \lambda } ) = 1$ 

Démonstration Soit $n = \dim _ { \mathbb { K } } ( E )$ . Pour qu'il n'y ait pas d'ambiguïté, nous notons provisoirement $\widetilde { \lambda }$ une valeur propre_de multiplicité $h$ de $f$ et À la variable du polynôme caractéristique $P _ { f }$ . Puisque $\widetilde { \lambda }$ est valeur propre de multiplicité $h _ { ; }$ , il existe un polynôme $Q \in \mathbb { K } [ { \dot { X } } ]$ de degré $n - h$ tel que 

$$
P _ {f} (\lambda) = \left(\lambda - \widetilde {\lambda}\right) ^ {h} Q (\lambda)
$$

avec $Q ( { \widetilde { \lambda } } ) \neq 0 .$ Désignons par $p \geqslant 1$ la dimension du sous-espace propre $E _ { \widetilde { \lambda } }$ associé à la valeur propre $\widetilde { \lambda } .$ Montrons que $( \lambda - { \widetilde { \lambda } } ) ^ { p }$ divise le polynôme caractéristique $P _ { f }$ . Pour cela, nous munissons le sous-espace propre $E _ { \widetilde { \lambda } }$ d'une base $( { \pmb u } _ { 1 } , { \pmb u } _ { 2 } , \ldots , { \pmb u } _ { p } )$ · D 'après le théorème de la base incomplète, on peut compléter cette famille (libre) par $n - p$ vecteurs $\pmb { v } _ { 1 } , \ldots , \pmb { v } _ { n - p }$ de $E ,$ , pour obtenir une base de E. Notons $\mathcal { C }$ cette nouvelle base : $\mathcal { C } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \ldots , \pmb { u } _ { p } , \pmb { v } _ { 1 } , \ldots , \pmb { v } _ { n - p } )$ Pour chaque entier $j$ <sub>compris</sub> <sub>entre</sub> 1 <sub>et</sub> ${ \boldsymbol { p } } ,$ le vecteur $\mathbf { \Delta } \pmb { u } _ { j }$ est un vecteur propre correspondant $\grave { \mathbf { a } }$ la valeur propre ${ \widetilde { \lambda } } .$ On a donc $f ( { \pmb u } _ { j } ) = \widetilde { \lambda } { \pmb u } _ { j }$ pour tout $j \in$ $\{ 1 , \ldots , p \}$ . <sub>Écrivons</sub> <sub>alors</sub> <sub>la</sub> <sub>matrice</sub> $\operatorname { M a t } c ( f )$ associée à $f$ dans la nouvelle base C. Concentrons-nous sur sesp, $p$ premières colonnes. Pour $j$ <sub>variant</sub> <sub>de</sub> 1 <sub>à</sub> ${ p , }$ son j-ième vecteur-colonne est , par définition, constitué des coordonnées du vecteur $f ( { \pmb u } _ { j } )$ dans la base $c .$ . On a alors : 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) = \left( \begin{array}{c c c c c} \hline \widetilde {\lambda} & 0 & & 0 \\ 0 & \widetilde {\lambda} & & \vdots \\ \vdots & & \ddots & 0 \\ 0 & \dots & 0 & \widetilde {\lambda} \\ \hline \hline 0 & \dots & \dots & 0 \\ \vdots & & & \vdots \\ 0 & \dots & \dots & 0 \\ \hline \end{array} \right) \begin{array}{c} \text {R} \\ \text {S} \\ \hline \end{array} \left( \begin{array}{c} u _ {1} \\ u _ {2} \\ \vdots \\ u _ {p} \\ v _ {1} \\ \vdots \\ v _ {n - p} \end{array} \right)
$$

où <sub>R</sub> <sub>est</sub> <sub>une</sub> <sub>matrice</sub> <sub>rectangulaire</sub> <sub>de</sub> <sub>type</sub> $( p , n - p )$ et S une matrice carrée d 'ordre $n - p .$ . <sub>L'expression</sub> <sub>du</sub> <sub>polynôme</sub> <sub>caractéristique</sub> <sub>associé</sub> <sub>à</sub> $f$ étant indépendante de la base choisie, on a : 

$$
P _ {f} (\lambda) = \det \left(\operatorname{Mat} _ {\mathcal {C}} (f) - \lambda \operatorname{I} _ {n}\right).
$$

En <sub>développant</sub> <sub>par</sub> <sub>rapport</sub> <sub>aux</sub> $p$ premières colonnes, on obtient : 

$$
\begin{array}{r c l} P _ {f} (\lambda) & = & (\widetilde {\lambda} - \lambda) ^ {p} \mathrm{det} (S - \lambda I _ {n - p}) \\ & = & (- 1) ^ {p} (\lambda - \widetilde {\lambda}) ^ {p} \mathrm{det} (S - \lambda I _ {n - p}). \end{array}
$$

Ainsi , $( \lambda - { \widetilde { \lambda } } ) ^ { p }$ divise le polynôme $P _ { f }$ , ce qui termine la démonstration puisque $( \lambda - { \widetilde { \lambda } } ) ^ { p }$ ne divisant pas $Q ,$ cela signifie qu'il divise nécessairement $( \lambda - { \widetilde { \lambda } } ) ^ { h }$ ， d'où $p \leqslant h .$ En particulier, si la multiplicité de $\widetilde { \lambda }$ <sub>est</sub> <sub>égale</sub> <sub>à</sub> 1 , <sub>on</sub> <sub>en</sub> <sub>déduit</sub> <sup>i</sup>mmédiatement que $p = 1$ D 

## Comment déterminer la dimension d'un sous-espace propre ?

Dans le cas d 'une valeur propre simple, c 'est immédiat car le sous-espace prop<sub>re</sub> associé est de dimension égale à 1 . En revanche, dans le cas d'une valeur prop<sub>re</sub> de multiplicité $h \geqslant 2$ , cela l 'est moins car la dimension du sous-espace propr<sub>e</sub> associé n'est a priori pas égale à h. Pour déterminer dimoc $\left( E _ { \lambda } \right)$ , il sufit cepen dant d'appliquer le théorème du rang à l'endomorphisme $f - \lambda \operatorname { i d } _ { E }$ . On obtient alors la relation : 

$$
\dim_ {\mathbb {K}} (E) = \operatorname{rg} \left(f - \lambda \operatorname{id} _ {E}\right) + \dim_ {\mathbb {K}} \left(\operatorname{Ker} \left(f - \lambda \operatorname{id} _ {E}\right)\right),
$$

d'où, puisque $E _ { \lambda } = \operatorname { K e r } \left( f - \lambda \operatorname { i d } _ { E } \right)$ , 

$$
\boxed {\dim_ {\mathbb {K}} \left(E _ {\lambda}\right) = \dim_ {\mathbb {K}} (E) - \operatorname{rg} \bigl (f - \lambda \operatorname{id} _ {E} \bigr).}
$$

Le calcul du rang de $f - \lambda \operatorname { i d } _ { E }$ nous permet donc de trouver dimoc $\left( E _ { \lambda } \right)$ 

## Détermination d'une base d'un sous-espace propre

Après avoir calculé la dimension du sous-espace proprep p $E _ { \lambda }$ , on en cherche une base. Si $p = \dim _ { \mathbb { R } } ( E _ { \lambda } )$ alors cela revient à chercher vecteurs linéairement indépendants vérifiant l'équation vectorielle suivante : 

$$
\left(f - \lambda \operatorname{id} _ {E}\right) (\boldsymbol {x}) = \mathbf {0} _ {E}
$$

<sub>ou,</sub> <sub>de</sub> <sub>manière</sub> <sub>équivalente</sub> <sub>(en</sub> <sub>se</sub> <sub>plaçant</sub> <sub>dans</sub> <sub>la</sub> <sub>base</sub> !3) , <sub>vérifiant</sub> <sub>l'équation</sub> matricielle suivante : 

$$
\left( \begin{array}{c c c c} a _ {1 1} - \lambda & a _ {1 2} & & a _ {1 n} \\ a _ {2 1} & a _ {2 2} - \lambda & & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n n} - \lambda \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ \vdots \\ 0 \end{array} \right)
$$

où $x _ { 1 } , x _ { 2 } , \ldots , x _ { n }$ désignent les coordonnées du vecteur x dans la base B. Ainsi la détermination d'une base du sous-espace propre $E _ { \lambda }$ se ramène à la résolution du système linéaire $n \times n$ homogène : 

$$
\left\{ \begin{array}{r c l} (a _ {1 1} - \lambda) x _ {1} + a _ {1 2} x _ {2} + \ldots + a _ {1 n} x _ {n} & = & 0 \\ a _ {2 1} x _ {1} + (a _ {2 2} - \lambda) x _ {2} + \ldots + a _ {2 n} x _ {n} & = & 0 \\ & \vdots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \ldots + (a _ {n n} - \lambda) x _ {n} & = & 0 \end{array} \right.\tag{S}
$$

où les inconnues sont les scalaires $x _ { 1 } , x _ { 2 } , . . . , x _ { n }$ et où les données sont les coeficients aij , $1 \leqslant i , j \leqslant n ,$ de la matrice A ainsi que la valeur propre À que l 'on a calculée au préalable. Bien évidemment, un tel système n'est pas <sup>de</sup> Cramer puisque son déterminant est nul (son rang est ainsi strictement inférie<sup>ur</sup> au nombre d'équations) . Il est en revanche compatible (car homogène) , ce <sup>qui</sup> signifie qu'il possède des solutions autres que la solution banale. 

## <sub>1</sub> 2.3.4 Illustration avec un exemple

Reprenons l 'exemple de l'endomorphisme f de $E ,$ , avec E un JR.-espace vectoriel de dimension 3 muni d'une base $\boldsymbol { \mathsf { B } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ , dont la matrice associée relativement à B est 

$$
A = \left( \begin{array}{r r r} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right).
$$

Nous avons déjà vérifié que $\mathrm { S p } ( \mathrm { A } ) = \{ - 1 , 2 \}$ et que - 1 est valeur propre simple et 2 valeur propre double (voir page 553) . 

## Détermination du sous-espace propre associé à $\lambda _ { 1 } = - 1$

Puisque la valeur propre $\lambda _ { 1 } = - 1$ est simple, son sous-espace propre $E _ { \lambda _ { 1 } }$ , est nécessairement de dimension égale à 1 . Soient ${ \pmb x } = x _ { 1 } { \pmb e } _ { 1 } + x _ { 2 } { \pmb e } _ { 2 } + x _ { 3 } { \pmb e } _ { 3 }$ un vecteur de $E _ { \lambda _ { 1 } }$ , rapporté à la base $B ,$ et X la matrice-colonne formée des coordonnées $x _ { 1 } , x _ { 2 } , x _ { 3 }$ . On doit résoudre $\left( \mathrm { A } - ( - 1 ) \mathrm { I } _ { 3 } \right) \mathrm { X } = 0 ,$ c 'est-à-dire : 

$$
\left( \begin{array}{r r r} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ - 1 & - 1 & 2 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ 0 \end{array} \right).
$$

Les scalaires $x _ { 1 }$ , x2 et x3 vérifient le système linéaire $3 \times 3$ homogène suivant : 

$$
\left\{ \begin{array}{r c c c c c c} 2 x _ {1} & - & x _ {2} & - & x _ {3} & = & 0 \\ - x _ {1} & + & 2 x _ {2} & - & x _ {3} & = & 0 \\ - x _ {1} & - & x _ {2} & + & 2 x _ {3} & = & 0 \end{array} \right..\tag{S}
$$

En utilisant la méthode du pivot de Gauss, ce système est équivalent au système échelonné suivant : 

$$
(\mathrm{S} ^ {\prime}) \quad \left\{ \begin{array}{r c l r c l r c l} 2 x _ {1} & - & x _ {2} & - & x _ {3} & = & 0 \\ & & 3 x _ {2} & - & 3 x _ {3} & = & 0 \\ & & & & 0 & = & 0 \end{array} \right..
$$

Son rang est égal à 2 . Ainsi, rg $( \mathrm { A } - ( - 1 ) \mathrm { I } _ { 3 } ) = 2$ , d'où dimJR $( E _ { \lambda _ { 1 } } ) = 3 - 2 = 1$ On retrouve bien que le sous-espace propre $E _ { \lambda _ { 1 } }$ est de dimension égale à 1 En éliminant dans le système (S') l a dernière équation et en faisant passer aux seconds membres les termes comportant l'unique inconnue non principale $x _ { 3 }$ on se ramène au système suivant (contrairement au système (S) , le système $( \mathsf { S } ^ { \prime \prime } )$ est de Cramer) : 

$$
(\mathrm{S} ^ {\prime \prime}) \quad \left\{ \begin{array}{r c l r c l} 2 x _ {1} & - & x _ {2} & = & x _ {3} \\ & & 3 x _ {2} & = & 3 x _ {3} \end{array} \right.
$$

On obtient $x _ { 1 } = x _ { 3 }$ et $x _ { 2 } = x _ { 3 }$ . Ainsi, un vecteur propre $\mathbf { X } \in \mathrm { M } _ { 3 , 1 } ( \mathbb { R } )$ de A associé à $\lambda _ { 1 }$ s'écrit : 

$$
X = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} x _ {3} \\ x _ {3} \\ x _ {3} \end{array} \right) \quad \text { avec } x _ {3} \in \mathbb {R}.
$$

Finalement , un vecteur propre x de f associé à $\lambda _ { 1 }$ s 'écrit sous la forme 

$$
\pmb {x} = x _ {3} \pmb {e} _ {1} + x _ {3} \pmb {e} _ {2} + x _ {3} \pmb {e} _ {3} \mathrm{avec} x _ {3} \in \mathbb {R}.
$$

On obtient le vecteur propre $\pmb { u } _ { 1 } = \pmb { e } _ { 1 } + \pmb { e } _ { 2 } + \pmb { e } _ { 3 }$ en choisissant $x _ { 3 } = 1$ . Le sousespace propre associé est une droite vectorielle. Il est donné par $E _ { \lambda _ { 1 } } = \mathbb { R } u _ { 1 }$ 

## Détermination du sous-espace propre associé à $\lambda _ { 2 } = 2$

La valeur propre $\lambda _ { 2 } = 2$ est une valeur propre multiple d'ordre 2 . On sait donc= o que $\dim _ { \mathbb { R } } ( E _ { \lambda _ { 2 } } ) \ : = \ : 1$ ou 2. Un vecteur propre de A vérifie $( \mathrm { A } - 2 \mathrm { I } _ { 3 } ) \mathrm { X } = 0 .$ $\mathrm { c } ^ { \mathrm { \prime } } \mathrm { e s t - a - d i r e }$ 

$$
\left( \begin{array}{c c c c} & - 1 & - 1 & - 1 \\ & - 1 & - 1 & - 1 \\ & - 1 & - 1 & - 1 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ 0 \end{array} \right).
$$

D e manière évidente, $\mathrm { r g } ( \mathrm { A } - 2 \mathrm { I } _ { 3 } ) = 1$ , d'où $\dim _ { \mathbb { R } } \left( E _ { \lambda _ { 2 } } \right) = 3 - 1 = 2$ . Les troisà équations du système sont identiques. On se ramène à une seule équation trois inconnues, qui se résout en fixant deux des trois variables et en résolvant par rapport à la variable restante. En fixant $x _ { 2 }$ et $x _ { 3 }$ on voit que la solution de l'équation 

$$
- x _ {1} - x _ {2} - x _ {3} = 0
$$

est $x _ { 1 } = - ( x _ { 2 } + x _ { 3 } )$ . Ainsi, un vecteur propre X de A associé à $\lambda _ { 2 }$ s'écrit : 

$$
X - \left( \begin{array}{c} x _ {1} \\ \mathfrak {g} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} - (x _ {2} + x _ {3}) \\ x _ {2} \\ x _ {3} \end{array} \right) \text {   avec   } x _ {2} \in \mathbb {R} \text {   et   } x _ {3} \in \mathbb {R}.
$$

Un vecteur propre x de f associé à $\lambda _ { 2 }$ s'écrit donc sous la forme suivante : 

$$
\begin{array}{r c l} \boldsymbol {x} & = & - (x _ {2} + x _ {3}) \boldsymbol {e} _ {1} + x _ {2} \boldsymbol {e} _ {2} + x _ {3} \boldsymbol {e} _ {3} \\ & = & x _ {2} (- \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2}) + x _ {3} (- \boldsymbol {e} _ {1} + \boldsymbol {e} _ {3}) \text {avec} x _ {2} \in \mathbb {R} \text {et} x _ {3} \in \mathbb {R}, \end{array}
$$

ce qui montre que les deux vecteurs $- e _ { 1 } + e _ { 2 }$ (correspondant à= $x _ { 2 } = 1$ et $x _ { 3 } = 0 )$ et $- e _ { 1 } + e _ { 3 }$ (correspondant à $x _ { 2 } = 0$ et $x _ { 3 } = 1 )$ engendrent $E _ { \lambda _ { 2 } }$ • Ces deux2. vecteurs forment une base de $E _ { \lambda _ { 2 } }$ car le sous-espace $E _ { \lambda _ { 2 } }$ est de dimension = En choisissant $x _ { 2 } = 0$ et $x _ { 3 } = - 1$ d 'une part, et= $x _ { 2 } = 1$ et $x _ { 3 } = - 1$ d'autre part , on obtient les deux vecteurs propres ${ \pmb u } _ { 2 } = { \pmb e } _ { 1 } - { \pmb e } _ { 3 }$ et $\pmb { u } _ { 3 } = \pmb { e } _ { 2 } - \pmb { e } _ { 3 }$ . Cesà deux vecteurs forment aussi une base de $E _ { \lambda _ { 2 } }$ • Le sous-espace propre associé la valeur propre $\lambda _ { 2 } = 2$ est donc un plan vectoriel. Il est donné par 

$$
E _ {\lambda_ {2}} = \operatorname{Vect} (\boldsymbol {u} _ {2}, \boldsymbol {u} _ {3}).
$$

Pour faire la transition avec le paragraphe suivant, on remarque que 

$$
\underbrace {\dim_ {\mathbb {R}} (E _ {\lambda_ {1}})} _ {= 1} + \underbrace {\dim_ {\mathbb {R}} (E _ {\lambda_ {2}})} _ {= 2} = \underbrace {\dim_ {\mathbb {R}} (E)} _ {= 3}.
$$

Puisque $E _ { \lambda _ { 1 } } \cap E _ { \lambda _ { 2 } } = \left\{ \mathbf { 0 } _ { \mathbb { R } ^ { 3 } } \right\}$ , on en déduit que les deux sous-espaces sont sup-EB plémentaires dans $E _ { \mathrm { { i } } }$ , ce qu'on écrit $E = E _ { \lambda _ { 1 } } \oplus E _ { \lambda _ { 2 } }$ 

## 12.4 Diagonalisation et trigonalisation

## <sub>12</sub>.4.l Diagonalisation d'un endomorphisme

Comme nous l'avons vu au paragraphe 1 2 .3 . 2 , tous les endomorphismes d'un JKespace vectoriel E n'admettent pas nécessairement de valeurs propres (et donc de vecteurs propres) . Cependant , s 'ils existent , les vecteurs propres d 'un endomorphisme $f$ associés à des valeurs propres distinctes forment une famille libre dans l'espace E (voir les commentaires à la suite de la proposition 1 2 . 3) . Cela« » fait d'une famille de vecteurs propres un bon candidat pour constituer une base de $E$ puisque, pour être une base, il ne lui reste plus qu 'à être génératrice de l'espace E tout entier . Et si c 'est le cas , on dira que f est diagonalisable. 

DÉFINITION 1 2 . 7 Soit E un OC-espace de dimension finie ou infinie. Un endomorphisme f de E est dit diagonalisable sur lK s 'il existe une base de E formée de vecteurs propres de f . Diagonaliser f, c 'est trouver une telle base. 

## Quel intérêt avons-nous à diagonaliser un endomorphisme ?

Plaçons-nous maintenant dans le cas d 'un espace vectoriel E de dimension n et considérons un endomorphisme $f$ de E. Supposons $f$ diagonalisable. D 'après la définition 1 2. 7, cela signifie qu'il existe une base notée $\mathcal { C } = ( \boldsymbol { u } _ { 1 } , \boldsymbol { u } _ { 2 } , \ldots , \boldsymbol { u } _ { n } )$ constituée de vecteurs propres de $f .$ Écrivons la matrice associée à $f$ relativement à la base C. Par définition, son j-ième vecteur-colonne est constitué des coordonnées de $f ( { \pmb u } _ { j } )$ dans $\mathcal { C } . \ \mathrm { O r } , \ u _ { 1 } , \ u _ { 2 } , \ \dots , \ u _ { n }$ sont des vecteurs propres de $f .$ Il existe donc n valeurs propres , comptées avec leurs multiplicités et notées $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { n }$ (elles appartiennent toutes à JK) telles que 

$$
f (\boldsymbol {u} _ {1}) = \lambda_ {1} \boldsymbol {u} _ {1}, \quad f (\boldsymbol {u} _ {2}) = \lambda_ {2} \boldsymbol {u} _ {2}, \quad \dots , \quad f (\boldsymbol {u} _ {n}) = \lambda_ {n} \boldsymbol {u} _ {n}.
$$

On en déduit alors : 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) = \left( \begin{array}{c c c c} f (\boldsymbol {u} _ {1}) & f (\boldsymbol {u} _ {2}) & & f (\boldsymbol {u} _ {n}) \\ \lambda_ {1} & 0 & & 0 \\ 0 & \lambda_ {2} & & \vdots \\ \vdots & \ddots & \ddots & 0 \\ 0 & & 0 & \lambda_ {n} \end{array} \right) \begin{array}{c} \boldsymbol {u} _ {1} \\ \boldsymbol {u} _ {2} \\ \vdots \\ \boldsymbol {u} _ {n} \end{array} .
$$

C'est une matrice diagonale dont les éléments diagonaux sont les valeurs propres (distinctes ou confondues) $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { n }$ de f. On la note aussi : 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) \stackrel {{n o t.}} {{=}} \operatorname{diag} \left(\lambda_ {1}, \lambda_ {2}, \dots , \lambda_ {n}\right).
$$

En notantà $\mathrm { P } \in \operatorname { G L } _ { n } ( \mathbb { K } )$ la matrice de passage d'une base (quelconque) B de E <sup>la</sup> base des vecteurs propres C , on a la relation : ${ \mathcal { C } } ,$ 

$$
\operatorname{diag} \left(\lambda_ {1}, \lambda_ {2}, \dots , \lambda_ {n}\right) = \mathrm{P} ^ {- 1} \operatorname{Mat} _ {\mathcal {B}} (f) \mathrm{P}.
$$

Pour toute base $_ B$ de $E ,$ la matrice associée à f dans B est ainsi semblable $\grave { \mathbf { a } }$ une matrice diagonale. 

En résumé, si un endomorphisme f d'un OC-espace vectoriel E est diagonalisab<sub>le</sub> sur OC alors sa matrice associée dans la base formée de ses vecteurs propres e<sub>st</sub> diagonale et toute matrice associée $\textsf { \textsf { a } } f$ relativement à une base (quelconqu<sub>e)</sub> de E est semblable à une matrice diagonale. 

On a la définition suivante. 

DÉFINITION 1 2 . 8 Soit A une matrice de $\mathrm { M } _ { n } ( \mathbb { K } )$ . On dit que A est diagonalisable si elle est semblable à une matrice diagonale, c 'est- à- dire s 'il exist<sub>e</sub> une matrice inversible P d 'ordre n sur $\mathbb { K } ,$ , et s 'il existe une matrice diagonale D d 'ordre n sur OC, telles que 

$$
\mathrm{D} = \mathrm{P} ^ {- 1} \mathrm{AP}.
$$

Diagonaliser A, c 'est trouver D . 

Dire qu'une matrice rectangulaire est diagonalisable $\mathbf { n ^ { \prime } a }$ pas de sens ! Il faut qu'elle soit carrée. Comme le montre l'exemple qui suit, la manière de diago naliser une matrice (qui est diagonalisable) n 'est pas unique. 

Exemple Soient la matrice carrée A appartenant à $\mathrm { M } _ { 3 } ( \mathbb { R } )$ et les trois vecteurs colonnes $\mathrm { U } _ { 1 } , \mathrm { U } _ { 2 }$ et $\mathrm { { U } } _ { 3 }$ appartenant à $\mathrm { M } _ { 3 , 1 } ( \mathbb { R } )$ suivants : 

$$
A = \left( \begin{array}{r r r} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right), \quad U _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \quad U _ {2} = \left( \begin{array}{l} 1 \\ 0 \\ - 1 \end{array} \right) \text {et} U _ {3} = \left( \begin{array}{l} 0 \\ 1 \\ - 1 \end{array} \right).
$$

On a déjà vérifié que $\mathrm { { U } } _ { 1 }$ est un vecteur propre de A associé à= $\lambda _ { 1 } = - 1$ et que $\mathrm { U } _ { 2 } , \mathrm { ~ U } _ { 3 }$ sont deux vecteurs propres de A associés à $\lambda _ { 2 } = 2$ (voir page 559) . Considérons les trois matrices $\mathrm { P } , \mathrm { Q }$ e t R d e $\mathrm { G L } _ { 3 } ( \mathbb { R } )$ suivantes : 

$$
P = \left( \begin{array}{c c c} | & | & | \\ U _ {1} & U _ {2} & U _ {3} \\ | & | & | \end{array} \right) = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & - 1 & - 1 \end{array} \right),
$$

$$
Q = \left( \begin{array}{c c c} | & | & | \\ U _ {2} & U _ {1} & U _ {3} \\ | & | & | \end{array} \right) = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 0 & 1 & 1 \\ - 1 & 1 & - 1 \end{array} \right),
$$

$$
R = \left( \begin{array}{c c c} | & | & | \\ U _ {2} & U _ {3} & U _ {1} \\ | & | & | \end{array} \right) = \left( \begin{array}{c c c} 1 & 0 & 1 \\ 0 & 1 & 1 \\ - 1 & - 1 & 1 \end{array} \right).
$$

O n vérifie alors les trois égalités matricielles suivantes : 

$$
\underbrace {\left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{array} \right)} _ {= \operatorname{diag} (- 1, 2, 2)} = \underbrace {\frac {1}{3} \left( \begin{array}{c c c} 1 & 1 & 1 \\ 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \end{array} \right)} _ {= \mathrm{P} ^ {- 1}} \underbrace {\left( \begin{array}{c c c} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right)} _ {= \mathrm{A}} \underbrace {\left( \begin{array}{c c c} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & - 1 & - 1 \end{array} \right)} _ {= \mathrm{P}},
$$

$$
\begin{array}{r l} & {\underbrace {\left( \begin{array}{l l l} 2 & 0 & 0 \\ 0 & - 1 & 0 \\ 0 & 0 & 2 \end{array} \right)} _ {= \mathrm{diag} (2, - 1, 2)} = \underbrace {\frac {1}{3} \left( \begin{array}{l l l} 2 & - 1 & - 1 \\ 1 & 1 & 1 \\ - 1 & 2 & - 1 \end{array} \right)} _ {= Q ^ {- 1}} \underbrace {\left( \begin{array}{l l l} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right)} _ {= A} \underbrace {\left( \begin{array}{l l l} 1 & 1 & 0 \\ 0 & 1 & 1 \\ - 1 & 1 & - 1 \end{array} \right)} _ {= Q},} \\ & {\underbrace {\left( \begin{array}{l l l} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & - 1 \end{array} \right)} _ {= \mathrm{diag} (2, 2, - 1)} = \underbrace {\frac {1}{3} \left( \begin{array}{l l l} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ 1 & 1 & 1 \end{array} \right)} _ {= R ^ {- 1}} \underbrace {\left( \begin{array}{l l l} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right)} _ {= A} \underbrace {\left( \begin{array}{l l l} 1 & 0 & 1 \\ 0 & 1 & 1 \\ - 1 & - 1 & 1 \end{array} \right)} _ {= R}.} \end{array}
$$

Remarque Soit A une matrice d'ordre n sur !K. Supposons A diagonalisable. $\mathrm { S i } \lambda _ { 1 } , \dots , \lambda _ { m }$ désignent les valeurs propres de A, distinctes deux à deux et de multiplicités respectives $h _ { 1 } , \ldots , h _ { m }$ , alors, pour tout $i \in \{ 1 , \ldots , m \}$ , la valeur propre $\lambda _ { i }$ est présente $h _ { i }$ fois sur la diagonale principale de la matrice D. Le rang de A est alors égal au nombre de valeurs propres non nulles (comptées avec leurs multiplicités) . De plus , puisque A et D sont semblables , det $\mathrm { ( D ) = d e t ( A ) }$ Par conséquent, 

$$
\det (\mathrm{A}) = \prod_ {i = 1} ^ {m} \lambda_ {i} ^ {h _ {i}} = (\underbrace {\lambda_ {1} \times \ldots \times \lambda_ {1}} _ {h _ {1} \text {   fois }}) \times \ldots \times (\underbrace {\lambda_ {m} \times \ldots \times \lambda_ {m}} _ {h _ {m} \text {   fois }}).
$$

Puisque A et D sont semblables, $\mathrm { { T r } ( D ) = \mathrm { { T r } ( A ) } }$ (voir en page 473) . Ainsi, 

$$
\operatorname{Tr} (\mathrm{A}) = \sum_ {i = 1} ^ {m} h _ {i} \lambda_ {i} = (\underbrace {\lambda_ {1} + \ldots + \lambda_ {1}} _ {h _ {1} \text {fois}}) + \ldots + (\underbrace {\lambda_ {m} + \ldots + \lambda_ {m}} _ {h _ {m} \text { fois }}).
$$

## 12.4.2 Caractérisation de la diagonalisation en dimension finie

PROPOSITION 1 2 . 6 Soient E un OC- espace de dimension finie et f un endomorphisme de E. Soient $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { m }$ les valeurs propres distinctes de f e $E _ { \lambda _ { 1 } } , \ E _ { \lambda _ { 2 } } , \ . . . , \ E _ { \lambda _ { m } }$ les sous- espaces propres correspondants. Une condition nécessaire et sufisante pour que f soit diagonalisable est que 

$$
\dim_ {\mathbb {K}} \left(E _ {\lambda_ {1}}\right) + \dim_ {\mathbb {K}} \left(E _ {\lambda_ {2}}\right) + \dots + \dim_ {\mathbb {K}} \left(E _ {\lambda_ {m}}\right) = \dim_ {\mathbb {K}} (E).
$$

Démonstration Ç'.: Soient $n _ { i } = \dim _ { \mathbb { K } } ( E _ { \lambda _ { i } } )$ pour tout $i \in \{ 1 , 2 , \dots , m \}$ et $n =$ dimoc (E) . Supposons f diagonalisable et montrons que $n _ { 1 } + n _ { 2 } + . . . + n _ { m } = n$ Puisque $f$ est diagonalisable, il existe une base $\mathcal { C }$ de vecteurs propres de $f .$ . La matrice associée à $f$ dans cette base est diagonale. On s'en sert pour calculer le <sub>polynôme</sub> <sub>caractéristique</sub> $P _ { f }$ . En notant $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { m }$ les valeurs propres distinctes , de multiplicités respectives $h _ { 1 } , h _ { 2 } , \ldots , h _ { m }$ , on a : 

$$
\forall \lambda \in \mathbb {K} P _ {f} (\lambda) = \det \left(\operatorname{Mat} _ {\mathcal {C}} (f) - \lambda \mathrm{I} _ {n}\right) = \prod_ {i = 1} ^ {m} \left(\lambda_ {i} - \lambda\right) ^ {h _ {i}},
$$

d'où $h _ { 1 } + h _ { 2 } + . . . + h _ { m } = n$ puisque $P _ { f }$ est un polynôme de degré n. Il est alors sufisant de montrer que $n _ { i } = h _ { i }$ pour tout $i \in \{ 1 , 2 , \ldots , m \}$ car de l 'égalité $h _ { 1 } + h _ { 2 } + \ldots + h _ { m } = n ,$ on pourra en déduire l 'égalité recherchée : 

$$
n _ {1} + n _ {2} + \ldots + n _ {m} = n.
$$

- Pour tout i appartenant à $\{ 1 , 2 , \ldots , m \}$ , les vecteurs propres de $\mathcal { C }$ corresa pondant à la valeur propre $\lambda _ { i }$ (il y en a $h _ { i } )$ <sub>forment</sub> <sub>une</sub> <sub>famille</sub> <sub>libre.</sub> On donc nécessairement : 

$$
\forall i \in \{1, 2, \dots , m \} \quad n _ {i} \geqslant h _ {i}.\tag{5}
$$

- D ' après la proposition 1 2 . 5 , la dimension d 'un sous-espace propre est infé- rieure ou égale à la multiplicité de la valeur propre à laquelle il est associé On a donc aussi : 

$$
\forall i \in \{1, 2, \dots , m \} \quad n _ {i} \leqslant h _ {i}.\tag{6}
$$

De (5) et (6) on déduit que $n _ { i } = h _ { i }$ pour tout $i \in \{ 1 , 2 , \dots , m \}$ 

[: Montrons à présent la réciproque. Supposons que $n _ { 1 } + n _ { 2 } + . . . + n _ { m } = n$ et montrons que f est diagonalisable. On extrait une base de chacun des sousespaces propres $E _ { \lambda _ { 1 } } , E _ { \lambda _ { 2 } } , . . . , E _ { \lambda _ { m } }$ . Soient 

$$
\mathcal {C} _ {1} = \left(\boldsymbol {u} _ {i} ^ {(1)}\right) _ {1 \leqslant i \leqslant n _ {1}}, \quad \mathcal {C} _ {2} = \left(\boldsymbol {u} _ {i} ^ {(2)}\right) _ {1 \leqslant i \leqslant n _ {2}}, \quad \dots , \quad \mathcal {C} _ {m} = \left(\boldsymbol {u} _ {i} ^ {(m)}\right) _ {1 \leqslant i \leqslant n _ {m}}
$$

des bases respectives des sous-espaces $E _ { \lambda _ { 1 } } , \mathrm { ~ } E _ { \lambda _ { 2 } } , \dots , \mathrm { ~ } E _ { \lambda _ { m } }$ . Tous les vecteurs appartenant à ces bases sont des vecteurs propres. On considère la famille C que l 'on obtient en réunissant l 'ensemble des m bases $\mathcal { C } _ { 1 } , \mathcal { C } _ { 2 } , \ldots , \mathcal { C } _ { m }$ 

$$
\mathcal {C} = \Bigl (\underbrace {\boldsymbol {u} _ {1} ^ {(1)} , \boldsymbol {u} _ {2} ^ {(1)} , \ldots , \boldsymbol {u} _ {n _ {1}} ^ {(1)}} _ {\in E _ {\lambda_ {1}}}, \underbrace {\boldsymbol {u} _ {1} ^ {(2)} , \boldsymbol {u} _ {2} ^ {(2)} , \ldots , \boldsymbol {u} _ {n _ {2}} ^ {(2)}} _ {\in E _ {\lambda_ {2}}}, \ldots , \underbrace {\boldsymbol {u} _ {1} ^ {(m)} , \boldsymbol {u} _ {2} ^ {(m)} , \ldots , \boldsymbol {u} _ {n _ {m}} ^ {(m)}} _ {\in E _ {\lambda_ {m}}} \Bigr).
$$

C 'est une famille libre dans E. Nous avons déjà vérifié ce point au paragraphe 1 2 . 2 . 2 (c'est une conséquence de la proposition 12.3) . Or, $\operatorname { c a r d } ( { \mathcal { C } } ) =$ card $( { \mathcal { C } } _ { 1 } ) + \operatorname { c a r d } ( { \mathcal { C } } _ { 2 } ) + \ldots + \operatorname { c a r d } ( { \mathcal { C } } _ { m } ) = n _ { 1 } + n _ { 2 } + \ldots + n _ { m }$ . En tenant compte de notre hypothèse $( n _ { 1 } + n _ { 2 } + \ldots + n _ { m } = n )$ , on obtient card $( { \mathcal { C } } ) = n$ . Puisque toute famille libre de n vecteurs dans un espace de dimension n est une base, la famille (de vecteurs propres) C ainsi construite est efectivement une base de $E$ ; cela termine la démonstration. D 

Remarque Une condition nécessaire et sufisante pour qu'un endomorphisme f d 'un OC-espace vectoriel E soit diagonalisable est que l'espace E soit somme directe des sous-espaces propres $E _ { \lambda _ { 1 } } , E _ { \lambda _ { 2 } } , . . . , E _ { \lambda _ { m } }$ 

$$
E = E _ {\lambda_ {1}} \oplus E _ {\lambda_ {2}} \oplus \dots \oplus E _ {\lambda_ {m}}.
$$

On déduit immédiatement de la proposition 12.6 une condition sufisante (m<sup>ais</sup> non nécessaire) pour qu'un endomorphisme soit diagonalisable. 

COROLLAIRE 1 2 . 2 Soit E un OC- espace vectoriel de dimension n. $\mathit { S i }$ un endomorphisme f de E possède exactement n valeurs propres distinctes deux à deux, alors f est diagonalisable 

Démonstration Soit f un endomorphisme d'un OC-espace vectoriel E de dimension n. Supposons les valeurs propres $\lambda _ { 1 } , \ \lambda _ { 2 } , \ldots , \ \lambda _ { n }$ distinctes deux à deux. Ce sont donc nécessairement des valeurs propres simples de $f$ et , d'après la proposition 1 2 . 5 , la dimension de chaque sous-espace propre est égale à 1 . On a ainsi : 

$$
\underbrace {\dim_ {\mathbb {K}} \left(E _ {\lambda_ {1}}\right)} _ {= 1} + \underbrace {\dim_ {\mathbb {K}} \left(E _ {\lambda_ {2}}\right)} _ {= 1} + \ldots + \underbrace {\dim_ {\mathbb {K}} \left(E _ {\lambda_ {n}}\right)} _ {= 1} = \underbrace {\dim_ {\mathbb {K}} (E)} _ {= n},
$$

et, d'après la proposition 1 2 . 6 , cela nous permet de conclure que $f$ est diagonalisable. D 

Comme l'illustre le deuxième exemple ci-après, la condition donnée dans le corollaire 1 2 . 2 est sufisante mais non nécessaire. 

Exemples 

1. Soit $\begin{array} { r } { \mathsf { A } = \left( \begin{array} { c c c } { 2 } & { 1 } & { 0 } \\ { 0 } & { 1 } & { - 1 } \\ { 0 } & { 2 } & { 4 } \end{array} \right) \in \mathrm { M } _ { 3 } ( \mathbb { R } ) . \mathsf { S o i t } \lambda \in \mathbb { R } . \mathsf { O n } \mathrm { ~ a ~ } ; } \end{array}$ 

$$
\left| \begin{array}{c c c} 2 - \lambda & 1 & 0 \\ 0 & 1 - \lambda & - 1 \\ 0 & 2 & 4 - \lambda \end{array} \right| = (2 - \lambda) (\lambda^ {2} - 5 \lambda + 6) = - (\lambda - 2) ^ {2} (\lambda - 3).
$$

La matrice A possède ainsi une valeur propre simple $( \lambda _ { 1 } ~ = ~ 3 ;$ on a donc dimIR $( E _ { \lambda _ { 1 } } ) = 1 )$ et une valeur propre double $\left( \lambda _ { 2 } = 2 \right)$ . On vérifie facilement que $E _ { \lambda _ { 1 } } \ = \ \mathrm { V e c t } \big ( ( 1 , 1 , - 2 ) \big )$ et ${ E } _ { \lambda _ { 2 } } \ = \ \mathrm { V e c t } \big ( ( 1 , 0 , 0 ) \big )$ où nous nous sommes placés dans l'espace IR<sup>3</sup> . On a donc dim $\phantom { } _ { \mathbb { R } } ( E _ { \lambda _ { 2 } } ) = 1$ . La matrice A n 'est pas diagonalisable car 

$$
\dim_ {\mathbb {R}} (E _ {\lambda_ {1}}) + \dim_ {\mathbb {R}} (E _ {\lambda_ {2}}) = 2 \neq \dim_ {\mathbb {R}} (\mathbb {R} ^ {3}).
$$

. <sub>Reprenons</sub> <sub>l'exemple</sub> <sub>de</sub> <sub>la</sub> <sub>matrice</sub> <sub>A</sub> <sub>de</sub> $\mathrm { M } _ { 3 } ( \mathbb { R } )$ définie par 

$$
\mathrm{A} = \left( \begin{array}{c c c} 1 & - 1 & - 1 \\ - 1 & 1 & - 1 \\ - 1 & - 1 & 1 \end{array} \right).
$$

Les valeurs propres de A sont $\lambda _ { 1 } = - 1$ (valeur propre simple) et $\lambda _ { 2 } = 2$ (valeur propre double) et $E _ { \lambda _ { 1 } } = { \mathrm { V e c t } } { \big ( } ( 1 , 1 , 1 ) { \big ) }$ et $\begin{array} { r } { E _ { \lambda _ { 2 } } = \mathrm { V e c t } \big ( ( 1 , 0 , - 1 ) , ( 0 , 1 , - 1 ) \big ) } \end{array}$ Nous nous sommes encore placés dans l'espace $\mathbb { R } ^ { 3 }$ . Cette matrice est diago nalisable (nous l'avons d'ailleurs diagonalisée suivant trois manières diférentes dans un exemple précédent) car 

$$
\dim_ {\mathbb {R}} (E _ {\lambda_ {1}}) + \dim_ {\mathbb {R}} (E _ {\lambda_ {2}}) = 1 + 2 = \dim_ {\mathbb {R}} (\mathbb {R} ^ {3}).
$$

On utilise aussi souvent la caractérisation suivante 

COROLLAIRE 1 2 . 3 Soient E un OC-espace de dimension n et f un endomorphisme de E . Soient $\lambda _ { 1 } , \ \lambda _ { 2 } , \ldots , \lambda _ { m }$ les valeurs propres distinctes de f d<sub>e</sub> multiplicités respectives $h _ { 1 } , h _ { 2 } , \ldots , h _ { m }$ et $E _ { \lambda _ { 1 } } , E _ { \lambda _ { 2 } } , . . . , E _ { \lambda _ { m } }$ les sous- espaces propres correspondants. Une condition nécessaire et sufisante pour que f so<sub>it</sub> diagonalisable est que 

$$
\left\{ \begin{array}{l} h _ {1} + h _ {2} + \ldots + h _ {m} = n \\ \forall i \in \{1, \ldots , m \} \quad \dim_ {\mathbb {K}} (E _ {\lambda_ {i}}) = h _ {i} \end{array} \right.
$$

EXERCICE 3 On considère dans $\mathrm { M } _ { 3 } ( \mathbb { R } )$ les deux matrices suivantes : 

$$
\mathrm{A} = \left( \begin{array}{c c c} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{array} \right) \text {et} \mathrm{B} = \left( \begin{array}{c c c} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{array} \right).
$$

1 - Déterminer les valeurs propres et les sous-espaces propres associés des matrices A et B . Les matrices A et B sont-elles diagonalisables ? 

2 - Mêmes questions si on considère A et B dans $\mathrm { M } _ { 3 } ( \mathbb { C } )$ 

## Tout endomorphisme est-il diagonalisable ?

On se convainc facilement que la réponse à cette question est « non ». En efet,E d'après le corollaire 1 2 . 3 , pour qu'un endomorphisme d'un OC-espace vectoriel soit diagonalisable, il faut et il sufit que les deux conditions suivantes soient satisfaites : 

1 . le nombre de ses valeurs propres (comptées avec leurs multiplicités) est éga à la dimension de E ; 

2 . la dimension de chacun des sous-espaces propres est égale à l'ordre de mul tiplicité de la valeur propre correspondante. 

Il existe des endomorphismes pour lesquels l 'une ou l'autre de ces deux conditions (ou les deux à la fois) n 'est pas vérifiée (voir l'exemple précédent et l'exercice 3) . Néanmoins, nous pouvons remarquer que si $\mathbb { K } = \mathbb { C }$ alors la première condition (celle portant sur le nombre de valeurs propres) est automatiquement vérifiée puisque tout polynôme de $\mathbb { C } [ X ]$ est scindé sur C . L'obstruction à la diagonalisation d 'un endomorphisme d 'un C-espace vectoriel ne pourra apparaît<sup>re</sup> que si la deuxième condition (celle portant sur la dimension des sous-espace<sup>s</sup> propres) n 'est pas vérifiée. 

Il est intéressant de noter que certaines catégories d'endomorphismes ne sont j<sup>a</sup> mais diagonalisables. C 'est le cas des endomorphismes nilpotents, à l'excep<sup>tion</sup> de l'application nulle. Ce point est développé ci-après. 

## Endomorphisme nilpotent

PROPOSITION 1 2 . 7 Soit f un endomorphisme d 'un OC-espace vectoriel E de dimension finie. Supposons f non identiquement nul. Si f est nilpotent alors J <sub>n'est</sub> <sub>pas</sub> <sub>diagonalisable.</sub> 

Démonstration Utilisons un raisonnement par contraposée. Supposons f à <sub>l</sub>a fois nilpotent et diagonalisable et déduisons-en que f est identiquement nul. Soient $n = \dim _ { \mathbb { K } } ( E )$ et B une base de E. Notons $\mathbb { N } \in \mathrm { M } _ { n } ( \mathbb { K } )$ la matrice associée <sub>à</sub> f <sub>dans</sub> <sub>B.</sub> <sub>D'après</sub> <sub>notre</sub> <sub>hypothèse,</sub> <sub>N</sub> <sub>est</sub> <sub>à</sub> <sub>la</sub> <sub>fois</sub> <sub>nilpotente</sub> <sub>et</sub> <sub>diagonalisable.</sub> Puisqu 'elle est diagonalisable, il existe une matrice inversible P d'ordre n sur OC telle que 

$$
\mathbf {D} = \mathbf {P} ^ {- 1} \mathbf {N P}
$$

avec $\mathbf { D } = \mathrm { d i a g } ( \lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { n } )$ · Les scalaires $\lambda _ { 1 } , \ \lambda _ { 2 } , \ldots , \ \lambda _ { n }$ sont les valeurs <sub>pro</sub>pres (distinctes ou confondues) de N. En multipliant à gauche par P et à droite par $\mathrm { P } ^ { - 1 }$ , on obtient : 

$$
\mathrm{N} = \mathrm{PDP} ^ {- 1}
$$

et on montre (par récurrence sur l 'entier k) que= $\mathrm { N } ^ { k } = \mathrm { P D } ^ { k } \mathrm { P } ^ { - 1 }$ ou encore $\mathrm { D } ^ { k } = \mathrm { P } ^ { - 1 } \mathrm { N } ^ { k } \mathrm { P }$ pour tout $k \in \mathbb N$ . Puisque N est nilpotente, ${ \mathrm { N } } ^ { p } = 0$ pour un certain entier non nul. Il vient alors que $\mathrm { D } ^ { p } = 0$ , autrement dit que 

$$
\left( \begin{array}{c c c c} \lambda_ {1} ^ {p} & 0 & & 0 \\ 0 & \lambda_ {2} ^ {p} & & \vdots \\ \vdots & \ddots & \ddots & 0 \\ 0 & \dots & 0 & \lambda_ {n} ^ {p} \end{array} \right) = \left( \begin{array}{c c c c} 0 & 0 & & 0 \\ 0 & 0 & & \vdots \\ \vdots & & \ddots & 0 \\ 0 & & 0 & 0 \end{array} \right).
$$

Il en résulte que $\lambda _ { 1 } = \lambda _ { 2 } = . . . = \lambda _ { n } = 0 .$ . La matrice diagonale D est donc nulle. On en déduit que la matrice N est nulle, ou, de manière équivalente, que l'endomorphisme f est identiquement nul. D 

## Décomposition de Dunford

L'importance de l 'étude des endomorphismes nilpotents apparaît clairement dans la proposition suivante que nous admettons 

PROPOSITION 12.8 (Décomposition de Dunford) Soit f un endomorphisme d 'un OC- espace vectoriel E de dimension finie, dont le polynôme caractéristique est scindé sur OC (ce qui est toujours le cas lorsque $\mathbb { K } = \mathbb { C } )$ . Alors il existe un unique couple (g , h) d 'endomorphismes de E tel que 

$$
f = g + h \qquad e t \qquad g \circ h = h \circ g
$$

avec g diagonalisable et h nilpotent. Cette décomposition est connue sous le nom de décomposition de Dunford. 

Les deux endomorphismes et h sont définis à partir de f. L'endomorphismeg (respectivement h) est appelé partie diagonalisable (resp. partie nilpotent<sub>e)</sub> de f . Il est à noter que lorsque le corps de référence est <C, une condition nécessaire et sufisante pour qu'un endomorphisme soit diagonalisable est que sa partie nilpotente soit l'endomorphisme nul. 

Exemple Soit f l'endomorphisme de ${ \mathbb R } ^ { 3 }$ dont la matrice dans la base canonique est la matrice A définie par 

$$
\mathrm{A} = \left( \begin{array}{r r r} 7 & 3 & - 4 \\ - 6 & - 2 & 5 \\ 4 & 2 & - 1 \end{array} \right).
$$

La partie diagonalisable et la partie nilpotente h de f sont les endomorphismes dont les matrices respectives dans la base canonique sont G et H avec 

$$
\mathrm{G} = \left( \begin{array}{c c c} 3 & 1 & - 1 \\ 2 & 2 & - 1 \\ 4 & 2 & - 1 \end{array} \right) \qquad \text {et} \qquad \mathrm{H} = \left( \begin{array}{c c c} 4 & 2 & - 3 \\ - 8 & - 4 & 6 \\ 0 & 0 & 0 \end{array} \right).
$$

Nous verrons ultérieurement (voir page 576) suivant quelle méthode nous avons obtenu les expressions des deux matrices G et H. Nous pouvons néanmoins vérifier les points suivants. 

- La matrice A se décompose comme la somme des deux matrices G et H, ${ \mathrm { c } } ^ { \prime } { \mathrm { e s t - } } { \dot { \mathbf { a } } } { \mathrm { - d i r e } } : { \mathrm { A } } = \mathbf { G } + \mathbf { H } .$ 

- Déterminons le polynôme caractéristique de G. Soit $\lambda \in \mathbb { R }$ En développant par rapport à la première ligne, 

$$
\begin{array}{l} \left| \begin{array}{c c c} 3 - \lambda & 1 & - 1 \\ 2 & 2 - \lambda & - 1 \\ 4 & 2 & - 1 - \lambda \end{array} \right| = \\ (3 - \lambda) \underbrace {\left| \begin{array}{c c} 2 - \lambda & - 1 \\ 2 & - 1 - \lambda \end{array} \right|} _ {= \lambda (\lambda - 1)} - \underbrace {\left| \begin{array}{c c} 2 & - 1 \\ 4 & - 1 - \lambda \end{array} \right|} _ {= - 2 (\lambda - 1)} - \underbrace {\left| \begin{array}{c c} 2 & 2 - \lambda \\ 4 & 2 \end{array} \right|} _ {= 4 (\lambda - 1)}. \end{array}
$$

Ainsi, le polynôme caractéristique de G s'écrit , pour tout $\lambda \in \mathbb { R }$ 

$$
P _ {\mathrm{G}} (\lambda) = - (\lambda - 1) (\lambda^ {2} - 3 \lambda + 2) = - (\lambda - 1) ^ {2} (\lambda - 2).
$$

L a matrice G possède une valeur propre double $\left( \lambda _ { 1 } \ = \ 1 \right)$ e t une valeur propre simple= $\left( \lambda _ { 2 } = 2 \right)$ . Elle est diagonalisable puisque dimIR $\left( E _ { \lambda _ { 1 } } \right) = 2$ et $\dim _ { \mathbb { R } } ( E _ { \lambda _ { 2 } } ) = 1$ 

- L a matrice H est nilpotente puisque $\mathrm { H } ^ { 2 } = 0$ 

L e produit des deux matrices G et H est commutif : $\mathrm { G } \times \mathrm { H } = \mathrm { H } \times \mathrm { G }$ 

## <sub>12.</sub>4.3 Trigonalisation d'un endomorphisme

DÉFINITION 1 2 . 9 Soit E un OC- espace de dimension finie. Un endomorphismt de E est dit trigonalisable (on dit aussi triangularisable) s 'il existe une base de E relativement à laquelle la matrice de f est triangulaire. Trigonaliser f, c 'est trouver une telle base. 

Remarquons que cette définition ne précise pas si la matrice triangulaire doit être supérieure ou inférieure. A ce propos, rappelons que si B désigne une base de E et si $\operatorname { M a t } _ { B } ( f )$ est triangulaire supérieure alors , en désignant par C la base obtenue à partir de B en inversant l 'ordre des vecteurs , $\operatorname { M a t } _ { C } ( f )$ est triangulaire inférieure. On peut donc toujours supposer, sans restriction aucune, que la matrice triangulaire dont il est question dans la définition 1 2 . 9 , est supérieure. 

DÉFINITION 1 2 . 1 0 Une matrice A de $\mathrm { M } _ { n } ( \mathbb { K } )$ est dite trigonalisable si elle est semblable à une matrice triangulaire, c 'est- à-dire s 'il existe une matriceE $\mathsf { P } \in \mathrm { G L } _ { n } ( \mathbb { K } )$ et $s \romannumeral 4$ existe une matrice triangulaire $\mathbf { T } \in \mathrm { M } _ { n } ( \mathbb { K } )$ telle que 

$$
\mathbf {T} = \mathbf {P} ^ {- 1} \mathbf {A P}.
$$

Trigonaliser A, c 'est trouver T 

Donnons à présent une caractérisation d 'un endomorphisme trigonalisable en dimension finie. 

PROPOSITION 1 2 . 9 Soit E un OC-espace de dimension finie. Une condition nécessaire et sufisante pour qu 'un endomorphisme f de E soit trigonalisable est que son polynôme caractéristique soit scindé sur K 

Démonstration Désignons par n la dimension de l'espace E. Montrons dans un premier temps que la condition est nécessaire. Supposons J trigonalisable et déduisons-en que son polynôme caractéristique est scindé sur OC. Puisque, par hypothèse, l'endomorhisme $f$ est trigonalisable, il existe une base C de E telle que 

$$
\operatorname{Mat} _ {\mathcal {C}} (f) = \left( \begin{array}{c c c c} t _ {1 1} & t _ {1 2} & & t _ {1 n} \\ 0 & t _ {2 2} & & t _ {2 n} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n n} \end{array} \right).
$$

Utilisons $\operatorname { M a t } _ { C } ( f )$ pour calculer le polynôme caractéristique de f. On a : 

$$
\forall \lambda \in \mathbb {K} P _ {f} (\lambda) = \det \left(\operatorname{Mat} _ {\mathcal {C}} (f) - \lambda \mathrm{I} _ {n}\right) = \prod_ {i = 1} ^ {n} \left(t _ {i i} - \lambda\right)
$$

puisque $\operatorname { M a t } _ { C } ( f )$ est triangulaire, ce qui montre que $P _ { f }$ est scindé sur JK. 

Montrons à présent que la condition est sufisante. Supposons le polynôme c<sub>a</sub>- ractéristique de $f$ scindé sur lK et montrons qu 'il existe alors une base de $\boldsymbol { E }$ relativement à laquelle la matrice associée à $f$ est triangulaire. Utilisons pou<sub>r</sub> cela un raisonnement par récurrence sur la dimension n de l'espace= $E .$ Le résultat est immédiat pour $n = 1$ . Supposons-le vérifié pour les espaces de dimensio<sub>n</sub> $n - 1$ avec $n \geqslant 2$ . Soient E un espace de dimension n et $f$ un endomorphism<sub>e</sub> de E. Le fait que $P _ { f }$ soit scindé sur lK nous assure que $f$ possède au moin<sub>s</sub> une valeur propre $\lambda _ { 1 } \in \mathbb { K }$ . Désignons par $\pmb { u } _ { 1 }$ un vecteur propre de $f$ associéw2 , $\dot { \mathrm { ~ a ~ } } \lambda _ { 1 } . \mathrm { ~ D } ^ { \prime }$ après le théorème de la base incomplète, il existe= $n - 1$ vecteurs ${ \pmb w } _ { 2 }$ $w _ { 3 } , \ldots , w _ { n }$ de $E$ tels que la famille $B _ { E } = \left( { \pmb u } _ { 1 } , { \pmb w } _ { 2 } , { \pmb w } _ { 3 } , \ldots , { \pmb w } _ { n } \right)$ est une base de $E .$ . Écrivons la matrice associée à f relativement à cette base. Pour tout $j \in \{ 2 , 3 , \ldots , n \}$ , notons $\alpha _ { j } , m _ { 2 j } , m _ { 3 j } , . . . , m _ { n j }$ les coordonnées du vecteur $f ( { \pmb w } _ { j } )$ dans $\boldsymbol { B } _ { E }$ 

$$
\left\{ \begin{array}{r c l} f (\boldsymbol {w} _ {2}) & = & \alpha_ {2} \boldsymbol {u} _ {1} + m _ {2 2} \boldsymbol {w} _ {2} + m _ {3 2} \boldsymbol {w} _ {3} + \ldots + m _ {n 2} \boldsymbol {w} _ {n} \\ f (\boldsymbol {w} _ {3}) & = & \alpha_ {3} \boldsymbol {u} _ {1} + m _ {2 3} \boldsymbol {w} _ {2} + m _ {3 3} \boldsymbol {w} _ {3} + \ldots + m _ {n 3} \boldsymbol {w} _ {n} \\ & & \\ f (\boldsymbol {w} _ {n}) & = & \alpha_ {n} \boldsymbol {u} _ {1} + m _ {2 n} \boldsymbol {w} _ {2} + m _ {3 n} \boldsymbol {w} _ {3} + \ldots + m _ {n n} \boldsymbol {w} _ {n} \end{array} \right.
$$

On a aussi $f ( { \pmb u } _ { 1 } ) = \lambda _ { 1 } { \pmb u } _ { 1 }$ . On en déduit : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {E}} (f) = \left( \begin{array}{c c c c c} \lambda_ {1} & \alpha_ {2} & \alpha_ {3} & \dots & \alpha_ {n} \\ \hline 0 & m _ {2 2} & m _ {2 3} & \dots & m _ {2 n} \\ 0 & m _ {3 2} & m _ {3 3} & & m _ {3 n} \\ \vdots & \vdots & \vdots & & \vdots \\ 0 & m _ {n 2} & m _ {n 3} & & m _ {n n} \end{array} \right).
$$

Soit $F$ le sous-espace de $E$ engendré par les $n - 1$ vecteurs $\mathbf { } w _ { 2 } , \mathbf { } w _ { 3 } , \ldots , \mathbf { } w _ { n } .$ Ces derniers étant linéairement indépendants, la dimension de $F$ est égale $n - 1$ et une base de $F$ est la famille ${ \pmb { \mathcal { B } } } _ { F } = ( { \pmb w } _ { 2 } , { \pmb w } _ { 3 } , \ldots , { \pmb w } _ { n } )$ · A l'évidence, lesà deux sous-espaces ${ \mathbb K } \mathbf { \pmb { u } } _ { 1 }$ et $F$ sont supplémentaires dansg, $E .$ . Intéressons-nous l'endomorphisme de $F ,$ , noté ${ \mathit { g } } ,$ dont la matrice représentative dans la base $\boldsymbol { B } _ { F }$ est donnée par 

$$
\operatorname{Mat} _ {\mathcal {B} _ {F}} (g) = \left( \begin{array}{c c c c} m _ {2 2} & m _ {2 3} & & m _ {2 n} \\ m _ {3 2} & m _ {3 3} & & m _ {3 n} \\ \vdots & \vdots & & \vdots \\ m _ {n 2} & m _ {n 3} & & m _ {n n} \end{array} \right).
$$

C 'est une matrice carrée d'ordreg = p $n - 1$ . On se convainc facilement que $g$ peut s'écrire comme suit : $\mathrm { ~ : ~ } g = p \circ f | _ { F }$ où $f | _ { F } : F \longrightarrow E$ est l a restriction d e $f$ au sous-espace $F ,$ et où $p : E \longrightarrow F$ est l'application (linéaire) qui à u n vecteurg de $E$ associe son composant dans $F .$ . Le polynôme caractéristique de $g$ est scindé puisque celui de $f$ l 'est . Utilisons notre hypothèse de récurrence : il existe une base de $F ,$ notée $\mathcal C _ { F } = ( \boldsymbol u _ { 2 } , \boldsymbol u _ { 3 } , \dots , \boldsymbol u _ { n } )$ telle que 

$$
\operatorname{Mat} _ {\mathcal {C} _ {F}} (g) = \left( \begin{array}{c c c c} t _ {2 2} & t _ {2 3} & & t _ {2 n} \\ 0 & t _ {3 3} & & t _ {3 n} \\ \vdots & \ddots & \ddots & \vdots \\ 0 & \dots & 0 & t _ {n n} \end{array} \right).
$$

C'est une matrice d'ordre $n - 1$ triangulaire supérieure. Revenons à présent à l'espace E. Considérons la nouvelle base- $\mathcal { C } _ { E }$ que nous obtenons en complétant le vecteur $\mathbf { \Delta } \mathbf { u } _ { 1 }$ des $n - 1$ vecteurs ${ \mathbf { } } u _ { 2 } , u _ { 3 } , \ldots , u _ { n } , { \mathrm { { c } } } ^ { \prime } { \mathrm { { e s t } } } { \mathrm { { - } } } { \dot { \mathbf { a } } }$ -dire considérons la base : $\mathcal { C } _ { E } = ( \pmb { u } _ { 1 } , \pmb { u } _ { 2 } , \pmb { u } _ { 3 } , \dots , \pmb { u } _ { n } )$ · Écrivons enfin la matrice associée à f relativement à cette nouvelle base. Puisque ${ \mathbb K } { \mathbf { } } _ { 1 }$ et $F$ sont supplémentaires dans $E ,$ pour tout $j \in \{ 2 , 3 , \ldots , n \}$ , il existe un unique $\beta _ { j } \in \mathbb { K }$ tel que 

$$
f (\boldsymbol {u} _ {j}) = \underbrace {\beta_ {j} \boldsymbol {u} _ {1}} _ {\in \mathbb {K} \boldsymbol {u} _ {1}} + \underbrace {p (f (\boldsymbol {u} _ {j}))} _ {\in F}.
$$

Or, $p ( f ( \pmb { u } _ { j } ) ) = g ( \pmb { u } _ { j } )$ pour $j \in \{ 2 , 3 , \ldots , n \}$ . Ainsi , en tenant compte de l'expression de $\mathrm { M a t } _ { C _ { F } } ( g )$ , on obtient : 

$$
\left\{ \begin{array}{l l} f (\boldsymbol {u} _ {2}) & = \beta_ {2} \boldsymbol {u} _ {1} + t _ {2 2} \boldsymbol {u} _ {2} \\ f (\boldsymbol {u} _ {3}) & = \beta_ {3} \boldsymbol {u} _ {1} + t _ {2 3} \boldsymbol {u} _ {2} + t _ {3 3} \boldsymbol {u} _ {3} \\ f (\boldsymbol {u} _ {n}) & = \beta_ {n} \boldsymbol {u} _ {1} + t _ {2 n} \boldsymbol {u} _ {2} + t _ {3 n} \boldsymbol {u} _ {3} + \ldots + t _ {n n} \boldsymbol {u} _ {n} \end{array} \right.
$$

On en déduit finalement l'expression de la matrice $\operatorname { M a t } _ { C _ { E } } ( f )$ 

$$
\operatorname{Mat} _ {\mathcal {C} _ {E}} (f) = \left( \begin{array}{c c c c c} \lambda_ {1} & \beta_ {2} & \beta_ {3} & \dots & \beta_ {n} \\ \hline 0 & t _ {2 2} & t _ {2 3} & \dots & t _ {2 n} \\ 0 & 0 & t _ {3 3} & & t _ {3 n} \\ \vdots & \vdots & \ddots & \ddots & \vdots \\ 0 & 0 & & 0 & t _ {n n} \end{array} \right).
$$

C'est une matrice triangulaire (supérieure) , ce qui termine la récurrence. D 

Remarque Si un endomorphisme f d'un OC-espace vectoriel est trigonalisable, alors les éléments se trouvant sur la diagonale principale de T sont nécessairement les valeurs propres de f, et , en notant $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { m }$ ses valeurs propres distinctes deux à deux, de multiplicités respectives $h _ { 1 } , \ h _ { 2 } , \ \ldots , \ h _ { m }$ , chaque valeur propre $\lambda _ { i }$ avec $i \in \{ 1 , 2 , . . . , m \}$ , y figure $h _ { i }$ fois . 

## Tout endomorphisme est-il trigonalisable ?

La réponse à cette question est non si OC = lR et oui si $\mathbb { K } = \mathbb { C }$ < En efet , d'après la proposition 1 2 . 9 , pour $\tt q u ' u n$ endomorphisme d'un OC-espace vectoriel E soit trigonalisable, il faut et il sufit que son polynôme caractéristique soit scindé sur IK, autrement dit , que le nombre de ses valeurs propres ( comp tées avec leurs multiplicités) soit égal à la dimension de E. Il est clair que cet<sub>te</sub> condition n 'est pas toujours vérifiée si le corps de référence est lR (par exemple,E c'est le cas de la matrice $\mathrm { B } \in \mathrm { M } _ { 3 } ( \mathbb { R } )$ de l'exercice 3) . En revanche, elle e<sub>st</sub> automatiquement vérifiée lorsque l'on travaille dans C puisque tout polynôm<sub>e</sub> de C [X] est scindé sur C . Ainsi , tout endomorphisme d'un C-espace vector<sub>ie</sub> <sub>(ou</sub> <sub>toute</sub> <sub>matrice</sub> <sub>à</sub> <sub>coeficients</sub> <sub>dans</sub> q <sub>est</sub> <sub>trigonalisable.</sub> 

En pratique, pour trigonaliser un endomorphisme ou une matrice, on procèdera en suivant pas à pas les étapes de la démonstration de la proposition 12.9. L'exemple traité au paragraphe suivant illustre cette remarque. 

## 12.4.4 Illustration avec un exemple

Considérons l'endomorphisme f de ${ \mathbb R } ^ { 3 }$ qui à $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe 

$$
\left(- 2 x _ {1} - x _ {2} + 2 x _ {3}, - 1 5 x _ {1} - 6 x _ {2} + 1 1 x _ {3}, - 1 4 x _ {1} - 6 x _ {2} + 1 1 x _ {3}\right).
$$

Cet endomorphisme est-il trigonalisable ? Pour répondre à cette question , nous choisissons de munir l'espace $\mathbb { R } ^ { 3 }$ de sa base canonique $\boldsymbol { \mathcal { B } } _ { \mathrm { c } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ où $\mathbf { \sigma } _ { e _ { 1 } } = ( 1 , 0 , 0 ) , \mathbf { \sigma } _ { e _ { 2 } } = ( 0 , 1 , 0 ) , \mathbf { \sigma } _ { e _ { 3 } } = ( 0 , 0 , 1 )$ , et d 'efectuer la recherche des valeurs propres dans cette base. Il est à noter que le fait d'avoir choisi la base canonique est tout à fait arbitraire, toute autre base de l'espace ${ \mathbb { R } } ^ { 3 }$ conviendrait. Notons A la matrice représentative de f dans $\scriptstyle B _ { \mathrm { c } }$ . Elle s 'écrit : 

$$
\mathrm{A} = \left( \begin{array}{c c c} f (\boldsymbol {e} _ {1}) & f (\boldsymbol {e} _ {2}) & f (\boldsymbol {e} _ {3}) \\ - 2 & - 1 & 2 \\ - 1 5 & - 6 & 1 1 \\ - 1 4 & - 6 & 1 1 \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} \\ \boldsymbol {e} _ {2} \\ \boldsymbol {e} _ {3} \end{array} .
$$

Soit $\lambda \in \mathbb { R }$ En développant par rapport à l a première ligne, 

$$
\begin{array}{l} \left| \begin{array}{c c c} - 2 - \lambda & - 1 & 2 \\ - 1 5 & - 6 - \lambda & 1 1 \\ - 1 4 & - 6 & 1 1 - \lambda \end{array} \right| = \\ (- 2 - \lambda) \underbrace {\left| \begin{array}{c c} - 6 - \lambda & 1 1 \\ - 6 & 1 1 - \lambda \end{array} \right|} _ {= \lambda (\lambda - 5)} + \underbrace {\left| \begin{array}{c c} - 1 5 & 1 1 \\ - 1 4 & 1 1 - \lambda \end{array} \right|} _ {= 1 5 \lambda - 1 1} + 2 \underbrace {\left| \begin{array}{c c} - 1 5 & - 6 - \lambda \\ - 1 4 & - 6 \end{array} \right|} _ {= 6 - 1 4 \lambda}. \end{array}
$$

Ainsi, pour tout $\lambda \in \mathbb { R }$ 

$$
P _ {f} (\lambda) = \det \left(\mathrm{A} - \lambda \mathrm{I} _ {3}\right) = - \lambda^ {3} + 3 \lambda^ {2} - 3 \lambda + 1 = - (\lambda - 1) ^ {3}.
$$

L'endomorphisme $f$ est trigonalisable (puisque son polynôme caractéristique est scindé) et $\mathrm { S p } ( \mathrm { A } ) = \{ 1 \}$ . Remarquons que la matrice A n 'est certainement pas diagonalisable, car si elle l 'était , elle serait semblable à la matrice identité d'ordre 3 , et donc nécessairement égale à 13 , ce qui , de toute évidence, n'est pas le cas. Cherchons à présent les vecteurs propres de f associés à la valeur <sub>p</sub>ropre triple $\lambda = 1$ . Efectuons les calculs dans la base canonique $\textstyle B _ { \mathrm { c } }$ · Soit $x _ { 1 } e _ { 1 } + x _ { 2 } e _ { 2 } + x _ { 3 } e _ { 3 }$ un vecteur propre rapporté à $\textstyle B _ { \mathrm { c } }$ · On doit résoudre : 

$$
\left( \begin{array}{c c c} - 3 & - 1 & 2 \\ - 1 5 & - 7 & 1 1 \\ - 1 4 & - 6 & 1 0 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ 0 \end{array} \right).
$$

I l vient $x _ { 1 } = x _ { 3 } / 2$ e t $x _ { 2 } = x _ { 3 } / 2$ avec $x _ { 3 } \in \mathbb { R }$ E n choisissant $x _ { 3 } = 2$ , on obtient le vecteur propre ${ \pmb u } _ { 1 } = ( 1 , 1 , 2 )$ , c'est-à-dire : 

$$
\boldsymbol {u} _ {1} = \boldsymbol {e} _ {1} + \boldsymbol {e} _ {2} + 2 \boldsymbol {e} _ {3}.\tag{7}
$$

Il s'agit à présent de compléter le vecteur $\pmb { u } _ { 1 }$ par deux vecteurs de telle sorte que l'on obtienne une base de $\mathbb { R } ^ { 3 }$ . Il y a une infinité de manières d'y arriver. Par souci de simplicité, nous choisissons de compléter $\mathbf { \Delta } \pmb { u } _ { 1 }$ par les deux vecteurs $e _ { 2 } = ( 0 , 1 , 0 )$ et $\boldsymbol { e } _ { 3 } = ( 0 , 0 , 1 )$ de la base canonique de ${ \mathbb R } ^ { 3 }$ . Nous obtenons la nouvelle base $\mathcal { B } _ { \mathbb { R } ^ { 3 } } = ( u _ { 1 } , e _ { 2 } , e _ { 3 } )$ de ${ \mathbb R } ^ { 3 }$ . Écrivons la matrice représentative de $f$ dans cette nouvelle base. En utilisant l 'égalité $e _ { 1 } = u _ { 1 } - e _ { 2 } - 2 e _ { 3 }$ (qui se déduit de (7) ) , on obtient d'une part : 

$$
f (e _ {2}) = - e _ {1} - 6 e _ {2} - 6 e _ {3} = - u _ {1} - 5 e _ {2} - 4 e _ {3}
$$

et $\mathrm { d } '$ autre part : 

$$
f (e _ {3}) = 2 e _ {1} + 1 1 e _ {2} + 1 1 e _ {3} = 2 u _ {1} + 9 e _ {2} + 7 e _ {3}.
$$

D'où, puisque $f ( \pmb { u } _ { 1 } ) = \pmb { u } _ { 1 }$ 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\mathfrak {R} ^ {3}}} (f) = \left( \begin{array}{c c c} f (\boldsymbol {u} _ {1}) & f (\boldsymbol {e} _ {2}) & f (\boldsymbol {e} _ {3}) \\ 1 & - 1 & 2 \\ 0 & - 5 & 9 \\ 0 & - 4 & 7 \end{array} \right) \left( \begin{array}{c} \boldsymbol {u} _ {1} \\ \boldsymbol {e} _ {2} \\ \boldsymbol {e} _ {3} \end{array} \right).
$$

Soit $F$ le sous-espace de ${ \mathbb R } ^ { 3 }$ engendré par les deux vecteurs linéairement in-F. dépendants $e _ { 2 }$ et $e _ { 3 }$ . La famille $\boldsymbol { B } _ { F } = ( e _ { 2 } , e _ { 3 } )$ constitue une base de On s'intéresse maintenant à l'endomorphisme de $F$ tel que 

$$
\operatorname{Mat} _ {\mathcal {B} _ {F}} (g) = \left( \begin{array}{c c} g (e _ {2}) & g (e _ {3}) \\ - 5 & 9 \\ - 4 & 7 \end{array} \right) e _ {2} .
$$

Le <sub>but</sub> <sub>est</sub> <sub>maintenant</sub> <sub>de</sub> <sub>trigonaliser</sub> <sub>Pour</sub> <sub>tout</sub> $\lambda \in \mathbb { R }$ 

$$
P _ {g} (\lambda) = \det \bigl (\mathrm{Mat} _ {\mathcal {B} _ {F}} (g) - \lambda \mathrm{I} _ {2} \bigr) = \lambda^ {2} - 2 \lambda + 1 = (\lambda - 1) ^ {2}.
$$

Cherchons les vecteurs propres de associés à la valeur propre double $\lambda = 1$ Nous efectuons les calculs dans la baseg $B _ { F }$ . Soit $x _ { 2 } e _ { 2 } + x _ { 3 } e _ { 3 }$ un vecteur propre de <sub>associé</sub> <sub>à</sub> <sub>la</sub> <sub>valeur</sub> <sub>propre</sub> $\lambda = 1$ , rapporté à la base $B _ { F }$ . Trouver $x _ { 2 }$ et $_ { x _ { 3 } }$ <sup>re</sup>vient à résoudre : 

$$
\left( \begin{array}{l l} - 6 & 9 \\ - 4 & 6 \end{array} \right) \left( \begin{array}{l} x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{l} 0 \\ 0 \end{array} \right).
$$

Il vient facilement $x _ { 2 } = 3 x _ { 3 } / 2$ avec $x _ { 3 } \in \mathbb { R }$ Ainsi, en choisissant $x _ { 3 } = 2$ 2 , obtient le vecteur propre 

$$
\boldsymbol {u} _ {2} = 3 \boldsymbol {e} _ {2} + 2 \boldsymbol {e} _ {3},\tag{8}
$$

c 'est-à-dire ${ \pmb u } _ { 2 } = ( 0 , 3 , 2 )$ puisque $\boldsymbol { e } _ { 2 } = ( 0 , 1 , 0 )$ et $\boldsymbol { e } _ { 3 } = ( 0 , 0 , 1 )$ . Écrivons présent la matrice représentative de g dans la nouvelle base= $\mathcal { C } _ { F } = ( u _ { 2 } , e _ { 3 } )$ ug sous-espace F. D 'une part, $g ( \pmb { u } _ { 2 } ) = \pmb { u } _ { 2 }$ puisque $\mathbf { \delta } \mathbf { u } _ { 2 }$ est un vecteur propre de $g$ associé à la valeur propre $\lambda = 1$ . D 'autre part , on déduit de $\mathrm { M a t } _ { B _ { F } } ( g )$ que 

$$
g (e _ {3}) = 9 e _ {2} + 7 e _ {3}
$$

Or, $\boldsymbol { e } _ { 2 } = \frac { 1 } { 3 } \boldsymbol { u } _ { 2 } - \frac { 2 } { 3 } \boldsymbol { e } _ { 3 }$ (cela se déduit de (8) ) . Ainsi , 

$$
g (e _ {3}) = 9 \left(\frac {1}{3} u _ {2} - \frac {2}{3} e _ {3}\right) + 7 e _ {3} = 3 u _ {2} + e _ {3}.
$$

On obtient ainsi : 

$$
\operatorname{Mat} _ {\mathcal {C} _ {F}} (g) = \begin{array}{l l} g (\boldsymbol {u} _ {2}) & g (\boldsymbol {e} _ {3}) \\ \left( \begin{array}{c c} 1 & 3 \\ 0 & 1 \end{array} \right) \boldsymbol {u} _ {2} & . \end{array}
$$

Revenons maintenant à l'endomorphisme f de= $\mathbb { R } ^ { 3 }$ et écrivons sa matrice repré sentative dans la nouvelle base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = \left( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { e } _ { 3 } \right)$ . On vérifie que l'on a : 

$$
\begin{array}{r c l} f (\boldsymbol {u} _ {2}) & = & f (3 \boldsymbol {e} _ {2} + 2 \boldsymbol {e} _ {3}) = 3 f (\boldsymbol {e} _ {2}) + 2 f (\boldsymbol {e} _ {3}) \\ & = & 3 (- \boldsymbol {u} _ {1} - 5 \boldsymbol {e} _ {2} - 4 \boldsymbol {e} _ {3}) + 2 (2 \boldsymbol {u} _ {1} + 9 \boldsymbol {e} _ {2} + 7 \boldsymbol {e} _ {3}) \\ & = & \boldsymbol {u} _ {1} + \underbrace {3 \boldsymbol {e} _ {2} + 2 \boldsymbol {e} _ {3}} _ {= \boldsymbol {u} _ {2}} = \boldsymbol {u} _ {1} + \boldsymbol {u} _ {2}, \end{array}
$$

$$
f (e _ {3}) = 2 u _ {1} + \underbrace {9 e _ {2} + 7 e _ {3}} _ {= 3 u _ {2} + e _ {3}} = 2 u _ {1} + 3 u _ {2} + e _ {3}.
$$

$\mathbf { D } _ { } ^ { } \mathrm { { o u } }$ , puisque $f ( \pmb { u } _ { 1 } ) = \pmb { u } _ { 1 }$ 

$$
\operatorname{Mat} _ {\mathcal {C} _ {\mathbb {R} ^ {3}}} (f) = \left( \begin{array}{c c c} f (\boldsymbol {u} _ {1}) & f (\boldsymbol {u} _ {2}) & f (\boldsymbol {e} _ {3}) \\ 1 & 1 & 2 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{array} \right) \begin{array}{c} \boldsymbol {u} _ {1} \\ \boldsymbol {u} _ {2} \\ \boldsymbol {e} _ {3} \end{array} .
$$

C 'est une matrice triangulaire supérieure. Notons-la T. On a alors la relation= matricielle := $\mathrm { T } = \mathrm { P } ^ { - 1 } \mathrm { A P }$ où P désigne la matrice de passage de la base cano-= nique $\boldsymbol { B _ { \mathrm { c } } } = \left( \boldsymbol { e _ { 1 } } , \boldsymbol { e _ { 2 } } , \boldsymbol { e _ { 3 } } \right)$ à la base $\mathcal { C } _ { \mathbb { R } ^ { 3 } } = \left( \mathbf { u } _ { 1 } , \mathbf { u } _ { 2 } , \mathbf { e } _ { 3 } \right)$ : 

$$
\underbrace {\left( \begin{array}{c c c} 1 & 1 & 2 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{array} \right)} _ {= \mathrm{T}} = \underbrace {\left( \begin{array}{c c c} 1 & 0 & 0 \\ - 1 / 3 & 1 / 3 & 0 \\ - 4 / 3 & - 2 / 3 & 1 \end{array} \right)} _ {= \mathrm{P} ^ {- 1}} \underbrace {\left( \begin{array}{c c c} - 2 & - 1 & 2 \\ - 1 5 & - 6 & 1 1 \\ - 1 4 & - 6 & 1 1 \end{array} \right)} _ {= \mathrm{A}} \underbrace {\left( \begin{array}{c c c} 1 & 0 & 0 \\ 1 & 3 & 0 \\ 2 & 2 & 1 \end{array} \right)} _ {= \mathrm{P}}.
$$

EXERCICE 4 Soit A la matrice de $\mathrm { M } _ { 3 } ( \mathbb { R } )$ définie par 

$$
\mathrm{A} = \left( \begin{array}{c c c} 1 3 & 1 6 & 1 6 \\ - 5 & - 7 & - 6 \\ - 6 & - 8 & - 7 \end{array} \right).
$$

1 - Calculer les valeurs propres de A. La matrice A est-elle diagonalisable ?= 2 - Vérifier que ${ \pmb u } _ { 1 } = ( - 4 , 1 , 2 )$ et ${ \pmb u } _ { 2 } = ( - 2 , 1 , 1 )$ sont deux vecteurs propres de l'application linéaire canoniquement associée à A. 

<sub>3</sub> - <sub>Soit</sub> $\pmb { v } = ( - 1 , \frac { 1 } { 2 } , 1 )$ . Montrer que $\mathcal { C } = ( \boldsymbol { \mathsf { u } } _ { 1 } , \boldsymbol { \mathsf { u } } _ { 2 } , \boldsymbol { \mathsf { v } } )$ est une base de ${ \mathbb R } ^ { 3 }$ 

<sub>4</sub> - <sub>Vérifier</sub> <sub>que</sub> <sub>A</sub> <sub>est</sub> <sub>semblable</sub> <sub>à</sub> <sub>la</sub> <sub>matrice</sub> <sub>triangulaire</sub> <sub>supérieure</sub> <sub>:</sub> 

$$
\mathrm{T} = \left( \begin{array}{c c c} 1 & 0 & - 1 \\ 0 & - 3 & - 4 \\ 0 & 0 & 1 \end{array} \right).
$$

## 12.4.5 Complément : réduction de Jordan

Soit f un endomorphisme d 'un OC-espace vectoriel E de dimension n. Notons $\lambda _ { 1 } , \ \lambda _ { 2 } , \ldots , \lambda _ { m }$ ses valeurs propres distinctes deux à deux, de multiplicités respectives $h _ { 1 } , h _ { 2 } , \ldots , h _ { m }$ . On peut afiner le résultat de la proposition 1 2 . 9 et montrer que sous l a même condition, à savoir s i l e polynôme caractéristique= de f est scindé, autrement dit si $h _ { 1 } + h _ { 2 } + \ldots + h _ { m } = n$ , alors il existe une base C de E relativement à laquelle la matrice associée à f s'écrit sous la forme suivante : 

$$
\mathrm{J} = \left( \begin{array}{c c c c} \mathrm{J} _ {1} & 0 & \dots & 0 \\ \hline 0 & \mathrm{J} _ {2} & \ddots & \vdots \\ \hline \vdots & \ddots & \ddots & 0 \\ \hline 0 & \dots & 0 & \mathrm{J} _ {m} \end{array} \right)
$$

où, pour tout $i \in \{ 1 , 2 , \ldots , m \}$ , la sous-matrice $\mathbf { J } _ { i }$ est carrée, d'ordre $h _ { i }$ , à coeficients dans lK et est définie par 

$$
\mathrm{J} _ {i} = \lambda_ {i} \mathrm{I} _ {h _ {i}} + \mathrm{N} _ {i}
$$

où $\mathrm { I } _ { h _ { 1 } }$ i désigne la matrice identité d'ordre $h _ { i }$ et où la matrice $\mathrm { N } _ { i }$ est définie par 

$$
N _ {i} = \left( \begin{array}{c c c c c} 0 & \epsilon_ {1} ^ {(i)} & 0 & & 0 \\ 0 & 0 & \epsilon_ {2} ^ {(i)} & & \vdots \\ \vdots & & \ddots & \ddots & 0 \\ 0 & & 0 & 0 & \epsilon_ {h _ {i} - 1} ^ {(i)} \\ 0 & & 0 & 0 & 0 \end{array} \right)
$$

OÙ 1 1 <sup>.</sup> es sca aires $\epsilon _ { 1 } ^ { ( i ) } , \epsilon _ { 2 } ^ { ( i ) } , \ldots , \epsilon _ { h _ { i } - 1 } ^ { ( i ) }$ 1 t Ü 1 p t tva en ou . our ou $i \in \{ 1 , 2 , \ldots , m \}$ , la <sub>matrice</sub> $\mathrm { N } _ { i }$ est nilpotente puisqu'elle est triangulaire supérieure stricte (on utilise ici le résultat établi au chapitre 10 dans l'exercice $^ { 3 , }$ page 443) . La matrice J est une matrice carrée, d'ordre n, triangulaire supérieure. Elle a une forme remarquable, dite diagonale par blocs. Les blocs diagonaux sont les sou<sub>s</sub> matrices $\mathbf { J } _ { 1 } , \ldots , \mathbf { J } _ { m }$ d 'ordres respectifs $h _ { 1 } , \ldots , h _ { m }$ (non nécessairement égaux<sub>)</sub> et les blocs hors-diagonaux sont des sous-matrices (non nécessairement carrée<sub>s)</sub> à coeficients nuls. On convient de noter J comme suit : 

$$
\mathrm{J} = \operatorname{diag} \left(\mathrm{J} _ {1}, \mathrm{J} _ {2}, \dots , \mathrm{J} _ {m}\right).
$$

La matrice J est appelée forme réduite de Jordan associée à $f ,$ <sub>,</sub> du no<sub>m</sub> du mathématicien français Camille JORDAN ( 1838 - 1922) . La démonstration de ce résultat est admise . 

Il est à noter que la réduction de Jordan fournit une version matricielle (repré- sentation dans la base C) de la décomposition de Dunford (voir la proposition 1 2 .8, page 567) . En efet, on remarque que l'on peut décomposer la matrice J comme la somme d'une matrice diagonale D et d'une matrice triangulaire supérieure stricte N : 

$$
\mathbf {J} = \mathbf {D} + \mathbf {N}
$$

où les deux matrices carrées D et N sont diagonales par blocs : 

$$
\mathrm{D} = \operatorname{diag} \left(\lambda_ {1} \mathrm{I} _ {h _ {1}}, \lambda_ {2} \mathrm{I} _ {h _ {2}}, \dots , \lambda_ {m} \mathrm{I} _ {h _ {m}}\right) \quad \text {et} \quad \mathrm{N} = \operatorname{diag} \left(\mathrm{N} _ {1}, \mathrm{N} _ {2}, \dots , \mathrm{N} _ {m}\right).
$$

Pour chaque entier i compris entre 1 et $m ,$ les blocs $\lambda _ { i }  { \mathrm { I } _ { h _ { i } } }$ et $\Nu _ { i }$ étant de même taille, leur produit matriciel est bien défini. On vérifie : 

$$
\forall i \in \{1, 2, \dots , m \} \quad \left(\left(\lambda_ {i} \mathrm{I} _ {h _ {i}}\right) \times \mathrm{N} _ {i} = \mathrm{N} _ {i} \times \left(\lambda_ {i} \mathrm{I} _ {h _ {i}}\right) \quad \text {et} \quad \mathrm{N} _ {i} ^ {h _ {i}} = 0 _ {h _ {i}}\right).
$$

On en déduit que le produit des deux matrices D et N est commutatif,p $\mathbf { D } \times \mathbf { N } =$ $\mathrm { N } \times \mathrm { D }$ , et que la matrice N est nilpotente, $\mathrm { N } ^ { p } = 0$ avec $p = \operatorname* { m a x } \{ h _ { 1 } , h _ { 2 } , \ldots , h _ { m } \}$ Ainsi , la matrice D (respectivement la matrice N ) est la représentation matrig cielle dans $\mathcal { C }$ de la partie diagonalisable $g$ (resp . de la partie nilpotente $h )$ de l'endomorphisme $f$ 

Exemple Nous reprenons ici l'exemple d e l'endomorphisme f d e $\mathbb { R } ^ { 3 }$ (voir page 568) dont la matrice dans la base canonique $\boldsymbol { B } _ { \mathrm { c } } = ( e _ { 1 } , e _ { 2 } , e _ { 3 } )$ est 

$$
A = \left( \begin{array}{r r r} 7 & 3 & - 4 \\ - 6 & - 2 & 5 \\ 4 & 2 & - 1 \end{array} \right).
$$

Considérons l a nouvelle base= $\mathcal { C } = ( \mathbf { { u } } _ { 1 } , \mathbf { { u } } _ { 2 } , \mathbf { { u } } _ { 3 } )$ où $\pmb { u } _ { 1 } = ( 1 , 1 , 2 ) , \pmb { u } _ { 2 } = ( - 1 , 2 , 0 )$ et $\pmb { u } _ { 3 } = ( 0 , 1 , 1 )$ . On vérifie : 

$$
f (\boldsymbol {u} _ {1}) = 2 \boldsymbol {u} _ {1}, \quad f (\boldsymbol {u} _ {2}) = \boldsymbol {u} _ {2} \quad \text { et } \quad f (\boldsymbol {u} _ {3}) = \boldsymbol {u} _ {2} + \boldsymbol {u} _ {3}.
$$

La matrice représentative de f relativement à la base C s'écrit ainsi : 

$$
J = \left( \begin{array}{c c c} 2 & 0 & 0 \\ \hline 0 & 1 & 1 \\ 0 & 0 & 1 \end{array} \right) = \operatorname{diag} \left((2), \left( \begin{array}{c c} 1 & 1 \\ 0 & 1 \end{array} \right)\right).
$$
C'est la forme réduite de Jordan associée f. Elle se décompose comme suit 

$$
\underbrace {\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{array} \right)} _ {= J} = \underbrace {\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right)} _ {= D} + \underbrace {\left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{array} \right)} _ {= N}.
$$

Soit P la matrice de passage de $B _ { \mathrm { c } } \ \hat { \mathsf { a } } \ \mathcal { C }$ . <sub>On</sub> <sub>a</sub> $\mathbf { J } = \mathbf { P } ^ { - 1 } \mathbf { A } \mathbf { P }$ , d'où 

$$
\mathrm{A} = \mathrm{PJP} ^ {- 1} = \mathrm{P} (\mathrm{D} + \mathrm{N}) \mathrm{P} ^ {- 1} = \mathrm{PDP} ^ {- 1} + \mathrm{PNP} ^ {- 1}.
$$

Posons $\mathrm { G } = \mathrm { P D P } ^ { - 1 }$ et $\mathrm { H } = \mathrm { P N P } ^ { - 1 }$ . On vérifie : 

$$
\begin{array}{r l} & \underbrace {\left( \begin{array}{c c c} 3 & 1 & - 1 \\ 2 & 2 & - 1 \\ 4 & 2 & - 1 \end{array} \right)} _ {= G} = \underbrace {\left( \begin{array}{c c c} 1 & - 1 & 0 \\ 1 & 2 & 1 \\ 2 & 0 & 1 \end{array} \right)} _ {= P} \underbrace {\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right)} _ {= D} \underbrace {\left( \begin{array}{c c c} 2 & 1 & - 1 \\ 1 & 1 & - 1 \\ - 4 & - 2 & 3 \end{array} \right)} _ {= P ^ {- 1}}, \\ & \underbrace {\left( \begin{array}{c c c} 4 & 2 & - 3 \\ - 8 & - 4 & 6 \\ 0 & 0 & 0 \end{array} \right)} _ {= H} = \underbrace {\left( \begin{array}{c c c} 1 & - 1 & 0 \\ 1 & 2 & 1 \\ 2 & 0 & 1 \end{array} \right)} _ {= P} \underbrace {\left( \begin{array}{c c c} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{array} \right)} _ {= N} \underbrace {\left( \begin{array}{c c c} 2 & 1 & - 1 \\ 1 & 1 & - 1 \\ - 4 & - 2 & 3 \end{array} \right)} _ {= P ^ {- 1}}. \end{array}
$$

On retrouve les expressions de G et H données en page 567. La matrice A se décompose de la façon suivante : 

$$
\underbrace {\left( \begin{array}{r r r} 7 & 3 & - 4 \\ - 6 & - 2 & 5 \\ 4 & 2 & - 1 \end{array} \right)} _ {= \mathrm{A}} = \underbrace {\left( \begin{array}{r r r} 3 & 1 & - 1 \\ 2 & 2 & - 1 \\ 4 & 2 & - 1 \end{array} \right)} _ {= \mathrm{G}} + \underbrace {\left( \begin{array}{r r r} 4 & 2 & - 3 \\ - 8 & - 4 & 6 \\ 0 & 0 & 0 \end{array} \right)} _ {= \mathrm{H}}.
$$

La matrice G (respectivement la matrice H) est la représentation matricielle dans la base $\scriptstyle B _ { \mathrm { c } }$ de la partie diagonalisable $g$ (resp . de la partie nilpotente h) de l'endomorphisme $f .$ 

## 12.5 <sub>Exercices</sub> <sub>de</sub> <sub>synthèse</sub>

EXERCICE 5 On considère l 'endomorphisme f de ${ \mathbb { R } } ^ { 3 }$ qui au vecteur $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ associe le vecteur $( 4 x _ { 3 } , x _ { 1 } + 2 x _ { 2 } + x _ { 3 } , 2 x _ { 1 } + 4 x _ { 2 } - 2 x _ { 3 } )$ 

<sub>1</sub> <sub>- On</sub> <sub>note</sub> B <sub>la</sub> <sub>base</sub> <sub>canonique</sub> <sub>de</sub> ${ \mathbb R } ^ { 3 }$ . <sup>É</sup>crire la matrice associée à f dans $_ B$ . 

2 <sub>Calculer</sub> <sub>les</sub> <sub>valeurs</sub> <sub>propres</sub> <sub>de</sub> <sub>f .</sub> <sub>Vérifier</sub> <sub>que</sub> <sub>f</sub> <sub>est</sub> <sub>diagonalisable.</sub> <sub>L 'en-</sub> domorphisme f est-il bijectif 

3 <sub>- Calculer</sub> <sub>les</sub> <sub>vecteurs</sub> <sub>propres</sub> <sub>de</sub> $f .$ 

4 <sub>Soit</sub> C <sub>une</sub> <sub>base</sub> <sub>d e</sub> ${ \mathbb R } ^ { 3 }$ constituée d e vecteurs propres d e $f .$ . <sup>É</sup>crire $\textrm { D } =$ $\operatorname { M a t } _ { C } ( f )$ 

$5 \cdot O n$ considère l 'endomorphisme $g = f ^ { 3 } - 9 f + \mathrm { i d } _ { \mathbb { R } ^ { 3 } }$ où $f ^ { 3 } \ { \overset { n o t . } { = } } \ f \circ f \circ f$ <sup>C</sup>alculer $\operatorname { M a t } _ { C } ( g )$ et en déduire Mata(g) . 

EXERCICE 6 Soient $( u _ { n } ) _ { n \in \mathbb { N } } , ( v _ { n } ) _ { n \in \mathbb { N } }$ et $( w _ { n } ) _ { n \in \mathbb { N } }$ trois suites réelles défin<sub>ies</sub> sous forme récurrente par $u _ { 0 } = 1 , v _ { 0 } = 1 , w _ { 0 } = - 1$ et, pour tout $n \in \mathbb { N }$ , par le système suivant : 

$$
\left\{ \begin{array}{l c l} u _ {n + 1} & = & 2 u _ {n} + 3 v _ {n} - 3 w _ {n} \\ v _ {n + 1} & = & - u _ {n} + w _ {n} \\ w _ {n + 1} & = & - u _ {n} + v _ {n} \end{array} \right.\tag{S}
$$

1 <sub>-</sub> É<sub>crire</sub> <sub>le</sub> <sub>système</sub> <sub>(S)</sub> <sub>sous</sub> <sub>la</sub> <sub>forme</sub> <sub>matricielle</sub> 

$$
\mathrm{X} _ {n + 1} = \mathrm{AX} _ {n} \qquad a v e c \qquad \mathrm{X} _ {n} - \left( \begin{array}{c} u _ {n} \\ v _ {n} \\ w _ {n} \end{array} \right) p o u r t o u t n \in \mathbb {N}.
$$

2 <sub>- Calculer</sub> <sub>les</sub> <sub>valeurs</sub> <sub>propres</sub> <sub>de</sub> <sub>A.</sub> <sub>En</sub> <sub>déduire</sub> <sub>que</sub> <sub>A</sub> <sub>est</sub> <sub>diagonalisable.</sub> Proposer une base C de vecteurs propres de A. 

$ { \beta } - S o i t  { \mathrm { ~ P ~ } }$ la matrice de passage de la base canonique de $\mathbb { R } ^ { 3 }$ à C. Calculer et $\mathrm { P } ^ { - 1 }$ , puis expliciter la matrice B définie par $\mathrm { B } = \mathrm { P } ^ { - 1 } \mathrm { A P }$ 

4 - Calculer An pour tout $n \in \mathbb { N }$ 

5 - En déduire les expressions de $u _ { n } , v _ { n }$ et $w _ { n }$ en fonction de n. 

## 12.6 <sub>Solution</sub> <sub>des</sub> <sub>exercices</sub>

## Solution de l'exercice 1

La méthode utilisée consiste montrer que tout vecteur x de E peut s'écrire de manière unique sous la forme : ${ \pmb x } = { \pmb x } _ { 1 } + { \pmb x } _ { 2 } + { \pmb x } _ { 3 }$ avec ${ \pmb x } _ { 1 } \in \mathrm { K e r } \left( f - \mathrm { i d } _ { E } \right)$ , $\pmb { x } _ { 2 } \in \mathrm { K e r } \left( f - \mathrm { j } \mathrm { i d } _ { E } \right)$ et $\pmb { x } _ { 3 } \in \mathrm { K e r } \left( f - \mathbf { j } ^ { 2 } \mathbf { i } \mathrm { d } _ { E } \right)$ . Supposons dans un premier temps que ces trois vecteurs ${ \mathbf { \mathit { x } } } _ { 1 } , { \mathbf { \mathit { x } } } _ { 2 }$ , X3 existent . On a alors : 

$$
f (\pmb {x} _ {1}) = \pmb {x} _ {1}, \quad f (\pmb {x} _ {2}) = \mathrm{j} \pmb {x} _ {2} \quad \mathrm{et} \quad f (\pmb {x} _ {3}) = \mathrm{j} ^ {2} \pmb {x} _ {3}.
$$

Les vecteurs ${ \pmb x } _ { 1 } , { \pmb x } _ { 2 } , { \pmb x } _ { 3 }$ vérifient nécessairement : 

$$
\left\{ \begin{array}{l l} \boldsymbol {x} _ {1} + \boldsymbol {x} _ {2} + \boldsymbol {x} _ {3} = \boldsymbol {x} \\ \boldsymbol {x} _ {1} + \mathrm{j} \boldsymbol {x} _ {2} + \mathrm{j} ^ {2} \boldsymbol {x} _ {3} = f (\boldsymbol {x}) \\ \boldsymbol {x} _ {1} + \mathrm{j} ^ {2} \boldsymbol {x} _ {2} + \mathrm{j} \boldsymbol {x} _ {3} = f ^ {2} (\boldsymbol {x}) \end{array} \right.
$$

où la deuxième (respectivement la troisième) égalité a été obtenue en composant la première égalité par $f$ (respectivement par $f ^ { 2 } )$ et en tenant compte que $\mathbf { j } ^ { 3 } = 1$ . En additionnant les trois égalités et en tenant compte du fait que $1 + \mathrm { j } + \mathrm { j } ^ { 2 } = 0 ,$ , on obtient : 

$$
\pmb {x} _ {1} = \frac {1}{3} (\pmb {x} + f (\pmb {x}) + f ^ {2} (\pmb {x})).
$$

En multipliant la première égalité par $\mathrm { j } ^ { 2 }$ , la deuxième par j, en laissant in-<sub>ch</sub>angée la troisième, en additionnant le tout, et en tenant compte du fait que $\dot { 1 } + \dot { \mathrm { j } } + \dot { \mathrm { j } } ^ { 2 } = 0$ et $\mathbf { j } ^ { 3 } = 1$ , on obtient : $3 \mathrm { j } ^ { 2 } x _ { 2 } = \mathrm { j } ^ { 2 } x + \mathrm { j } f ( x ) + f ^ { 2 } ( x )$ , d 'où , en mu ltipliant par $\mathrm { j } / 3$ : 

$$
\boldsymbol {x} _ {2} = \frac {1}{3} (\boldsymbol {x} + \mathrm{j} ^ {2} f (\boldsymbol {x}) + \mathrm{j} f ^ {2} (\boldsymbol {x})).
$$

De même, en multipliant la première égalité par $\mathrm { j } ^ { 2 }$ , la troisième par j, en laissant <sub>i</sub>nchangée la deuxième, en additionnant le tout , et en tenant compte du fait que $1 + \mathrm { j } + \mathrm { j } ^ { 2 } = 0$ et $\mathbf { j } ^ { 3 } = 1$ , on obtient : $3 \mathrm { j } ^ { 2 } x _ { 3 } = \mathrm { j } ^ { 2 } x + f ( x ) + \mathrm { j } f ^ { 2 } ( x )$ , d 'où , en multipliant par $\mathrm { j } / 3$ 

$$
\boldsymbol {x} _ {3} = \frac {1}{3} (\boldsymbol {x} + \mathrm{j} f (\boldsymbol {x}) + \mathrm{j} ^ {2} f ^ {2} (\boldsymbol {x})).
$$

Les trois vecteurs ${ \pmb x } _ { 1 } , { \pmb x } _ { 2 } , { \pmb x } _ { 3 }$ ainsi calculés sont les seules solutions (si elles existent!) possibles (l'unicité de l 'écriture implique l 'unicité de ces solutions) . Pour que notre raisonnement soit complet, il reste vérifier que ${ \pmb x } _ { 1 }$ appartient Ker $( f - \operatorname { i d } _ { E } )$ , que $\pmb { x } _ { 2 }$ appartient Ker $( f - \mathrm { j i d } _ { E } )$ , que X3 appartient à <sub>Ker</sub> $\left( f - \mathrm { j } ^ { 2 } \operatorname { i d } _ { E } \right)$ et que ${ \pmb x } = { \pmb x } _ { 1 } + { \pmb x } _ { 2 } + { \pmb x } _ { 3 }$ . Cette dernière égalité est bien évidemment vérifiée puisque ${ \mathfrak { c } } ^ { * }$ est une des trois équations du système. De plus, on vérifie que 

$$
f (\pmb {x} _ {1}) = \frac {1}{3} (f (\pmb {x}) + f ^ {2} (\pmb {x}) + f ^ {3} (\pmb {x})) = \frac {1}{3} (f (\pmb {x}) + f ^ {2} (\pmb {x}) + \pmb {x}) = \pmb {x} _ {1}
$$

où on a utilisé $f ^ { 3 } ( { \pmb x } ) = { \pmb x }$ puisque $f ^ { 3 } = \operatorname { i d } _ { E }$ , ce qui montre que le vecteur $\pmb { x } _ { 1 }$ appartient Ker $( f - \operatorname { i d } _ { E } )$ · On vérifie de même que le vecteur x2 appartient Ker $( f - \mathrm { j } \operatorname { i d } _ { E } )$ puisque 

$$
f (\boldsymbol {x} _ {2}) = \frac {1}{3} (f (\boldsymbol {x}) + \mathrm{j} ^ {2} f ^ {2} (\boldsymbol {x}) + \mathrm{j} f ^ {3} (\boldsymbol {x})) = \frac {1}{3} (f (\boldsymbol {x}) + \mathrm{j} ^ {2} f ^ {2} (\boldsymbol {x}) + \mathrm{j} \boldsymbol {x}) = \mathrm{j} \boldsymbol {x} _ {2}
$$

et enfin que le vecteur $\pmb { x } _ { 3 }$ <sub>appartient</sub> à <sub>Ker</sub> $\left( f - \mathbf { j } ^ { 2 } \operatorname { i d } _ { E } \right)$ puisque 

$$
f (\boldsymbol {x} _ {3}) = \frac {1}{3} (f (\boldsymbol {x}) + \mathrm{j} f ^ {2} (\boldsymbol {x}) + \mathrm{j} ^ {2} f ^ {3} (\boldsymbol {x})) = \frac {1}{3} (f (\boldsymbol {x}) + \mathrm{j} f ^ {2} (\boldsymbol {x}) + \mathrm{j} ^ {2} \boldsymbol {x}) = \mathrm{j} ^ {2} \boldsymbol {x} _ {3}.
$$

## Solution de l'exercice 2

Soit $( \lambda , \mathrm { X } )$ un élément propre de $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ 

<sub>1</sub> - <sub>En</sub> <sub>multipliant</sub> à <sub>gauche</sub> <sub>l'égalité</sub> <sub>matricielle</sub> $\mathbf { A } \mathbf { X } = \lambda \mathbf { X }$ par $\mathbf { A } ,$ on obtient que $\mathrm { A } ^ { 2 } \mathrm { X } = \lambda ^ { 2 } \mathrm { X }$ , ce qui montre que $( \lambda , \mathrm { X } )$ est un élément propre de A. Plus généralement, en utilisant une récurrence sur l'entier $m ,$ on obtient que $\begin{array} { r } { \mathsf { A } ^ { m } \mathbf { X } = } \end{array}$ $\lambda ^ { m } X$ pour tout $m \in \mathbb { N } ^ { * }$ , ce qui montre que $( \lambda ^ { m } , \mathrm { X } )$ est un élément propre de la matrice $\mathsf { A } ^ { m }$ 

2 - D 'après ce qui précède, $( \lambda ^ { 2 } , \mathrm { X } )$ est élément propre de $\mathsf { A } ^ { 2 }$ . Si $\mathbf { A } ^ { 2 } = \mathbf { A }$ alors $( \lambda ^ { 2 } - \overset { \cdot } { \lambda } ) \overset { \cdot } { \Chi } = 0 .$ , d'où $\lambda ^ { 2 } = \lambda$ puisque $\mathrm { \boldsymbol { X } } \neq \mathbf { \boldsymbol { 0 } }$ . Ainsi , $\operatorname { S p } ( \mathbf { A } ) \subset \{ 0 , 1 \}$ . De la même manière, si $\mathbb { A } ^ { n } = \mathbb { I }$ alors $( \lambda ^ { n } - 1 ) \mathrm { X } = 0 ,$ , d 'où $\lambda ^ { n } = 1$ puisque $\mathrm {  ~ X \ne 0 ~ }$ . Ainsi , le <sup>spec</sup>tre de A est inclus dans l'ensemble des racines n-ièmes de l 'unité. 

3 - Supposons présent A inversible (la matrice $\mathsf { A } ^ { - 1 }$ existe) . On a nécessair<sub>e</sub> ment $\lambda \neq 0$ puisque A est inversible. De $\mathbf { A } \mathbf { X } = \lambda \mathbf { X }$ il vient : $\mathbf { A } ^ { - 1 } \mathbf { X } = \lambda ^ { - 1 } \mathbf { X } .$ , ce qui montre que $( \lambda ^ { - 1 } , \mathbf { X } )$ est un élément propre de $\mathsf { A } ^ { - 1 }$ 

Solution de l'exercice 3 

$1 - { \mathfrak { a } } )$ Considérons A dans $\mathrm { M } _ { 3 } ( \mathbb { R } )$ . Pour tout $\lambda \in \mathbb { R }$ 

$$
P _ {\mathrm{A}} (\lambda) = - (\lambda - 1) ^ {2} (\lambda + 1).
$$

Ainsi , A possède deux valeurs propres sur $\mathbb { R } : \lambda _ { 1 } = 1$ (valeur propre double) et $\lambda _ { 2 } ~ = ~ - 1$ (valeur propre simple ; on a donc dimIR $( E _ { \lambda _ { 2 } } ) = 1 )$ . On obtient facilement que $E _ { \lambda _ { 1 } } = \mathrm { V e c t } \big ( ( 1 , 0 , 1 ) , ( 0 , 1 , 0 ) \big )$ avec $( 1 , 0 , 1 )$ et ( 0 , 1 , 0) libres entre eux, d'où dimIR $( E _ { \lambda _ { 1 } } ) = 2 ,$ et $E _ { \lambda _ { 2 } } = { \mathrm { V e c t } } { \big ( } ( 1 , 0 , - 1 ) { \big ) }$ . La matrice $\mathbf { A } \in \mathbf { M } _ { 3 } ( \mathbb { R } )$ est diagonalisable sur car 

$$
\dim_ {\mathbb {R}} (E _ {\lambda_ {1}}) + \dim_ {\mathbb {R}} (E _ {\lambda_ {2}}) = 2 + 1 = 3 = \dim_ {\mathbb {R}} (\mathbb {R} ^ {3}).
$$

b) Considérons B dans $\mathrm { M } _ { 3 } ( \mathbb { R } )$ . Pour tout $\lambda \in \mathbb { R }$ , 

$$
P _ {\mathrm{B}} (\lambda) = - (\lambda - 1) \left(\lambda^ {2} + \lambda + 1\right).
$$

Ainsi, B possède une unique valeur propre sur $\mathbb { R } : \lambda = 1 . { \mathrm { ~ C ~ } }$ 'est une valeur propre simple. On obtient facilement que $E _ { \lambda = 1 } = \mathrm { V e c t } \big ( ( 1 , 1 , 1 ) \big )$ . La matrice $\mathbf { B } \in \mathrm { M } _ { 3 } ( \mathbb { R } ) \ \mathbf { n } ^ { \prime } \mathrm { e s t }$ pas diagonalisable sur IR car 

$$
\dim_ {\mathbb {R}} (E _ {\lambda = 1}) = 1 \neq \dim_ {\mathbb {R}} (\mathbb {R} ^ {3}).
$$

$2 - \mathsf { a } )$ La matrice A considérée comme une matrice complexe est diagonalisable sur <C puisqu'elle l 'est sur R 

b) Si $\mathrm { B } \in \mathrm { M } _ { 3 } ( \mathbb { C } )$ alors , pour tout $\lambda \in \mathbb { C } ,$ 

$$
P _ {\mathrm{B}} (\lambda) = - (\lambda - 1) (\lambda - \mathrm{j}) (\lambda - \bar {\mathrm{j}}).
$$

Ainsi, la matrice B considérée maintenant comme une matrice complexe sède trois valeurs propres simples sur $\mathbb { C } : \lambda _ { 1 } = 1 , \lambda _ { 2 } = { \mathrm { j } } \operatorname { e t } \lambda _ { 3 } = { \bar { \mathbf { j } } } = { \bar { \mathbf { j } } } ^ { 2 }$ <sub>.</sub> <sub>On</sub> obtient que $E _ { \lambda _ { 1 } } = { \mathrm { V e c t } } { \big ( } ( 1 , 1 , 1 ) { \big ) } , E _ { \lambda _ { 2 } } = { \mathrm { V e c t } } { \big ( } ( { \mathrm { j } } , { \mathrm { j } } ^ { 2 } , 1 ) { \big ) }$ et $E _ { \lambda _ { 3 } } = \dot { \mathrm { V e c t } } \big ( ( \mathrm { j } ^ { 2 } , \mathrm { j } , 1 ) \big )$ À <sub>titre</sub> <sub>de</sub> <sub>vérification ,</sub> <sub>il</sub> <sub>est</sub> <sub>conseillé</sub> <sub>de</sub> <sub>s'assurer</sub> <sub>que</sub> <sub>l 'on</sub> <sub>a</sub> <sub>:</sub> 

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{array} \right) \left( \begin{array}{c} j \\ j ^ {2} \\ 1 \end{array} \right) = \left( \begin{array}{c} j ^ {2} \\ 1 \\ j \end{array} \right) = j \left( \begin{array}{c} j \\ j ^ {2} \\ 1 \end{array} \right),
$$

ce qui montre que $( \mathrm { j } , \mathrm { j } ^ { 2 } , 1 )$ <sub>est</sub> <sub>bien</sub> <sub>un</sub> <sub>vecteur</sub> <sub>propre</sub> <sub>de</sub> <sub>B</sub> <sub>associé</sub> à la <sub>val</sub>eur propre $\lambda _ { 2 } = \mathrm { j }$ . De même, 

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{array} \right) \left( \begin{array}{c} j ^ {2} \\ j \\ 1 \end{array} \right) = \left( \begin{array}{c} j \\ 1 \\ j ^ {2} \end{array} \right) = j ^ {2} \left( \begin{array}{c} j ^ {2} \\ j \\ 1 \end{array} \right),
$$

vérifiant ainsi que $( \mathrm { j } ^ { 2 } , \mathrm { j } , 1 )$ est bien un vecteur propre de B associé à la valeur propre $\lambda _ { 3 } = \mathrm { j } ^ { 2 }$ La matrice B est diagonalisable sur C car 

$$
\sum_ {i = 1} ^ {3} \dim_ {\mathbb {C}} (E _ {\lambda_ {i}}) = \dim_ {\mathbb {C}} (\mathbb {C} ^ {3}).
$$

Solution de l'exercice 4 

On note f l'application linéaire canoniquement associée à A. 

1 - Soit $\lambda \in \mathbb { R }$ En développant par rapport à la première ligne, on obtient : 

$$
\begin{array}{l} \left| \begin{array}{c c c} 1 3 - \lambda & 1 6 & 1 6 \\ - 5 & - 7 - \lambda & - 6 \\ - 6 & - 8 & - 7 - \lambda \end{array} \right| \\ = (1 3 - \lambda) \underbrace {\left| \begin{array}{c c} - 7 - \lambda & - 6 \\ - 8 & - 7 - \lambda \end{array} \right|} _ {= \lambda^ {2} + 1 4 \lambda + 1} - 1 6 \underbrace {\left| \begin{array}{c c} - 5 & - 6 \\ - 6 & - 7 - \lambda \end{array} \right|} _ {= 5 \lambda - 1} + 1 6 \underbrace {\left| \begin{array}{c c} - 5 & - 7 - \lambda \\ - 6 & - 8 \end{array} \right|} _ {= - 6 \lambda - 2}. \end{array}
$$

Ainsi , le polynôme caractéristique de A s 'écrit : 

$$
\forall \lambda \in \mathbb {R} P _ {\mathrm{A}} (\lambda) = - \lambda^ {3} - \lambda^ {2} + 5 \lambda - 3 = - (\lambda - 1) ^ {2} (\lambda + 3).
$$

La matrice A possède deux valeurs propres distinctes sur $\mathbb { R } : \lambda _ { 1 } = 1$ (c 'est une valeur propre double) et $\lambda _ { 2 } = - 3$ (c'est une valeur propre simple ; on a donc $\dim _ { \mathbb { R } } ( E _ { \lambda _ { 2 } } ) = 1 )$ . <sub>On</sub> <sub>vérifie</sub> <sub>que</sub> $\mathrm { r g } ( \mathrm { A } - \lambda _ { 1 } \mathrm { I } _ { 3 } ) = 2$ . On en déduit la dimension du sous-espace propre associé : $\dim _ { \mathbb { R } } ( E _ { \lambda _ { 1 } } ) = 3 - 2 = 1$ . <sub>La</sub> <sub>matrice</sub> <sub>A</sub> <sub>n 'est</sub> pas diagonalisable puisque la dimension de $E _ { \lambda _ { 1 } }$ est diférente de l 'ordre de multiplicité de $\lambda _ { 1 }$ (en tant que racine du polynôme caractéristique) . 

2 - Les vecteurs ${ \pmb u } _ { 1 } = ( - 4 , 1 , 2 )$ et $\pmb { u } _ { 2 } = ( - 2 , 1 , 1 )$ sont des vecteurs propres de $f$ associés respectivement à $\lambda _ { 1 } = 1$ et $\lambda _ { 2 } = - 3$ . Pour vérifier que $f ( \pmb { u } _ { 1 } ) = \pmb { u } _ { 1 }$ et $f ( u _ { 2 } ) = - 3 u _ { 2 }$ , il sufit d'efectuer les calculs en se plaçant dans $_ B$ 

$$
\left( \begin{array}{r r r} 1 3 & 1 6 & 1 6 \\ - 5 & - 7 & - 6 \\ - 6 & - 8 & - 7 \end{array} \right) \left( \begin{array}{c} - 4 \\ 1 \\ 2 \end{array} \right) = \left( \begin{array}{c} - 4 \\ 1 \\ 2 \end{array} \right),
$$

$$
\left( \begin{array}{r r r} 1 3 & 1 6 & 1 6 \\ - 5 & - 7 & - 6 \\ - 6 & - 8 & - 7 \end{array} \right) \left( \begin{array}{c} - 2 \\ 1 \\ 1 \end{array} \right) = \left( \begin{array}{c} 6 \\ - 3 \\ - 3 \end{array} \right) = - 3 \left( \begin{array}{c} - 2 \\ 1 \\ 1 \end{array} \right).
$$

3 - La famille est une base de ${ \mathbb R } ^ { 3 }$ car son rang est égal à 3. 

4 - Dire que A est semblable à T signifie que A et T représentent la même <sup>a</sup>pplication linéaire (ici f) dans des bases diférentes. On rappelle que l'on a <sup>d</sup>éjà supposé que $\mathbf { A } = \mathrm { M a t } _ { B } ( f )$ et il y a fort à parier que $\mathrm { T } = \mathrm { M a t } c ( f )$ . Suivant l'expression de T, écrire que $\mathrm { T } = \mathrm { M a t } c ( f )$ signifie que 

$$
f (\boldsymbol {u} _ {1}) = \boldsymbol {u} _ {1}, \quad f (\boldsymbol {u} _ {2}) = - 3 \boldsymbol {u} _ {2} \text {et} f (\boldsymbol {v}) = - \boldsymbol {u} _ {1} - 4 \boldsymbol {u} _ {2} + \boldsymbol {v}.
$$

Les deux premières relations sont vérifiées car ${ \pmb u } _ { 1 }$ et $\mathbf { \Delta } \mathbf { u } _ { 2 }$ sont deux vecteurs propres de $f$ . Il reste alors vérifier la troisième. Plaçons-nous pour cela encore dans la base canonique On vérifie : 

$$
\begin{array}{c} \left( \begin{array}{r r r} 1 3 & 1 6 & 1 6 \\ - 5 & - 7 & - 6 \\ - 6 & - 8 & - 7 \end{array} \right) \left( \begin{array}{c} - 1 \\ 1 / 2 \\ 1 \end{array} \right) = \left( \begin{array}{c} 1 1 \\ - 9 / 2 \\ - 5 \end{array} \right), \\ - \left( \begin{array}{c} - 4 \\ 1 \\ 2 \end{array} \right) - 4 \left( \begin{array}{c} - 2 \\ 1 \\ 1 \end{array} \right) + \left( \begin{array}{c} - 1 \\ 1 / 2 \\ 1 \end{array} \right) = \left( \begin{array}{c} 1 1 \\ - 9 / 2 \\ - 5 \end{array} \right). \end{array}
$$

E n notant respectivement $\mathrm { U } _ { 1 } , \mathrm { U } _ { 2 }$ et V les matrices-colonnes constituées des coordonnées dans des vecteurs ${ \mathbf { } } { \mathbf { } } { \mathbf { } } u _ { 1 } , { \mathbf { } } u _ { 2 }$ et ${ \pmb v } ,$ on a ainsi vérifié l 'égalité matri cielle $\mathrm { A V } = - \mathrm { U } _ { 1 } - 4 \mathrm { U } _ { 2 } + \mathrm { V }$ et, par conséquent , montré l'égalité (vectorielle) $f ( \pmb { v } ) = - \pmb { u } _ { 1 } - 4 \pmb { u } _ { 2 } + \pmb { v } .$ 

## Solution de l'exercice 5

- Notons A la matrice associée f dans Elle s 'écrit : 

$$
\mathrm{A} = \left( \begin{array}{c c c} 0 & 0 & 4 \\ 1 & 2 & 1 \\ 2 & 4 & - 2 \end{array} \right).
$$

2 <sub>- Le</sub> <sub>polynôme</sub> <sub>caractéristique</sub> <sub>de</sub> $f { \mathrm { ~ } } { \mathrm { \mathbf { s } } } ^ { \mathrm { \prime } } { \mathrm { \mathbf { o b t i e n t } } }$ en calculant celui de la matrice A. Soit $\lambda \in \mathbb { R }$ . En développant par rapport la première ligne, on obtient : 

$$
\left| \begin{array}{c c c} - \lambda & 0 & 4 \\ 1 & 2 - \lambda & 1 \\ 2 & 4 & - 2 - \lambda \end{array} \right| = - \lambda \underbrace {\left| \begin{array}{c c} 2 - \lambda & 1 \\ 4 & - 2 - \lambda \end{array} \right|} _ {= \lambda^ {2} - 8} + 4 \underbrace {\left| \begin{array}{c c} 1 & 2 - \lambda \\ 2 & 4 \end{array} \right|} _ {= 2 \lambda}
$$

D 'où $P _ { f } ( \lambda ) = - \lambda ( \lambda ^ { 2 } - 1 6 ) = - \lambda ( \lambda + 4 ) ( \lambda - 4 )$ pour tout $\lambda \in \mathbb { R }$ Ainsi, f possède trois valeurs propres simples sur $\mathbb { R } : \lambda _ { 1 } = - 4 , \lambda _ { 2 } = 0$ et $\lambda _ { 3 } = 4$ <sub>.</sub> <sub>Il</sub> est diagonalisable car $\begin{array} { r } { \sum _ { k = 1 } ^ { 3 } \mathrm { \bar { d } i m } _ { \mathbb { R } } ( E _ { \lambda _ { k } } ^ { - } ) = \mathrm { d i m } _ { \mathbb { R } } ( \mathbb { R } ^ { 3 } ) } \end{array}$ <sub>.</sub> <sub>Il</sub> <sub>n 'est</sub> <sub>pas</sub> <sub>bijectif</sub> <sub>car</sub> 0 valeur propre. 

3 - On obtient : $\begin{array} { r } { E _ { \lambda _ { 1 } } = \mathbb { R } ( 1 , 0 , - 1 ) , E _ { \lambda _ { 2 } } = \mathbb { R } ( 2 , - 1 , 0 ) \big ) \mathrm { ~ e t ~ } E _ { \lambda _ { 3 } } = \mathbb { R } ( 1 , 1 , 1 ) . } \end{array}$ 

4 - Soit $\mathcal { C } = ( u _ { 1 } , u _ { 2 } , u _ { 3 } )$ où ${ \pmb u } _ { 1 } = ( 1 , 0 , - 1 ) , { \pmb u } _ { 2 } = ( 2 , - 1 , 0 )$ et ${ \pmb u } _ { 3 } = ( 1 , 1 , 1 )$ D'après la question précédente, u1 est un vecteur propre associé $\dot { \mathrm { ~ a ~ } } \lambda _ { 1 } = - 4 ,$ $\mathbf { \Delta } \mathbf { u } _ { 2 }$ est un vecteur propre associé $\lambda _ { 2 } = 0$ et ${ \pmb u } _ { 3 }$ est un vecteur propre associé à $\lambda _ { 3 } = 4$ . On obtient $\mathbf { \nabla } : \mathrm { D } = \mathrm { d i a g } \left( - 4 , 0 , 4 \right)$ 

<sub>5</sub> <sub>- Relativement</sub> à <sub>f</sub>3 - 9f <sub>+</sub> <sub>id1ta</sub> <sub>s 'écrit</sub> $\mathrm { D } ^ { 3 } - 9 \mathrm { D } + \mathrm { I } _ { 3 } . \mathrm { D } ^ { \prime } \mathrm { o } \dot { \mathrm { u } } : \mathrm { M a t } c ( g ) =$ diag $( - 2 7 , 1 , 2 9 )$ . <sub>La</sub> <sub>matrice</sub> <sub>de</sub> <sub>passage</sub> <sub>de</sub> <sub>la</sub> <sub>base</sub> B à <sub>la</sub> <sub>base</sub> $\mathcal { C }$ est : 

$$
P = \left( \begin{array}{r r r} 1 & 2 & 1 \\ 0 & - 1 & 1 \\ - 1 & 0 & 1 \end{array} \right), \quad d ^ {\prime} o u \quad P ^ {- 1} = \frac {1}{4} \left( \begin{array}{r r r} 1 & 2 & - 3 \\ 1 & - 2 & 1 \\ 1 & 2 & 1 \end{array} \right).
$$

On $\mathbf { a } : \mathrm { M a t } _ { \mathcal { C } } ( g ) = \mathrm { P } ^ { - 1 } \mathrm { M a t } _ { \mathcal { B } } ( g ) \mathrm { P } . \mathrm { D } ^ { \mathrm { 7 } } \mathrm { o } \dot { \mathrm { u } } \mathrm { M a t } _ { \mathcal { B } } ( g ) = \mathrm { P } \mathrm { M a t } _ { \mathcal { C } } ( g ) \mathrm { P } ^ { - 1 }$ On obtient : 

$$
\operatorname{Mat} _ {\mathcal {B}} (g) = \left( \begin{array}{c c c} 1 & 0 & 2 8 \\ 7 & 1 5 & 7 \\ 1 4 & 2 8 & - 1 3 \end{array} \right).
$$

Remarque : on a bien sûr aussi $\mathrm { M a t } _ { B } ( g ) = \mathrm { A } ^ { 3 } - 9 \mathrm { A } + \mathrm { I } _ { 3 }$ 

## Solution de l'exercice 6

1 - Pour tout $n \in \mathbb { N } ,$ le système (S) s 'écrit comme suit : 

$$
\left( \begin{array}{c} u _ {n + 1} \\ v _ {n + 1} \\ w _ {n + 1} \end{array} \right) = \left( \begin{array}{c c c} 2 & 3 & - 3 \\ - 1 & 0 & 1 \\ - 1 & 1 & 0 \end{array} \right) \left( \begin{array}{c} u _ {n} \\ v _ {n} \\ w _ {n} \end{array} \right).
$$

2 - Calculons les valeurs propres de A. Soit $\lambda \in \mathbb { R }$ En ajoutant la troisième colonne à la deuxième colonne, puis en factorisant par 1 -,\ dans la deuxième colonne, on obtient : 

$$
\left| \begin{array}{c c c} 2 - \lambda & 3 & - 3 \\ - 1 & - \lambda & 1 \\ - 1 & 1 & - \lambda \end{array} \right| = \left| \begin{array}{c c c} 2 - \lambda & 0 & - 3 \\ - 1 & 1 - \lambda & 1 \\ - 1 & 1 - \lambda & - \lambda \end{array} \right| = (1 - \lambda) \left| \begin{array}{c c c} 2 - \lambda & 0 & - 3 \\ - 1 & 1 & 1 \\ - 1 & 1 & - \lambda \end{array} \right|.
$$

Il sufit alors de développer par rapport à la première ligne : 

$$
\left| \begin{array}{c c c} 2 - \lambda & 0 & - 3 \\ - 1 & 1 & 1 \\ - 1 & 1 & - \lambda \end{array} \right| = (2 - \lambda) \underbrace {\left| \begin{array}{c c} 1 & 1 \\ 1 & - \lambda \end{array} \right|} _ {= - \lambda - 1} - 3 \underbrace {\left| \begin{array}{c c} - 1 & 1 \\ - 1 & 1 \end{array} \right|} _ {= 0}.
$$

D'où det $( \mathrm { A } - \lambda \mathrm { I } _ { 3 } ) = - ( \lambda + 1 ) ( \lambda - 1 ) ( \lambda - 2 )$ pour tout $\lambda \in \mathbb { R }$ Ainsi , $\operatorname { S p } ( \mathbf { A } ) =$ $\{ - 1 , 1 , 2 \}$ . <sub>Pour</sub> <sub>chaque</sub> <sub>valeur</sub> <sub>propre,</sub> <sub>la</sub> <sub>dimension</sub> <sub>du</sub> <sub>sous-espace</sub> <sub>propre</sub> <sub>asso-</sub> cié est égale à 1 . La matrice A est ainsi diagonalisable. Une base de vecteurs propres de A est 

$$
\mathcal {C} \dot {=} \left(\left( \begin{array}{c} 1 \\ 0 \\ 1 \end{array} \right), \left( \begin{array}{c} 0 \\ 1 \\ 1 \end{array} \right), \left( \begin{array}{c} - 1 \\ 1 \\ 1 \end{array} \right)\right).
$$

$$
3 - P = \left( \begin{array}{c c c} 1 & 0 & - 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1 \end{array} \right), P ^ {- 1} = \left( \begin{array}{c c c} 0 & - 1 & 1 \\ 1 & 2 & - 1 \\ - 1 & - 1 & 1 \end{array} \right) \text {et} B = \operatorname{diag} (- 1, 1, 2).
$$

4 - Pour <sub>tout</sub> $n \in \mathbb { N } , \mathrm { A } ^ { n } = \mathrm { P } \times \mathrm { d i a g } \left( ( - 1 ) ^ { n } , 1 , 2 ^ { n } \right) \times \mathrm { P } ^ { - 1 }$ . <sub>D 'où</sub> 

$$
\mathrm{A} ^ {n} = \left( \begin{array}{c c c} 2 ^ {n} & 2 ^ {n} + (- 1) ^ {n + 1} & (- 1) ^ {n} - 2 ^ {n} \\ 1 - 2 ^ {n} & 2 - 2 ^ {n} & 2 ^ {n} - 1 \\ 1 - 2 ^ {n} & (- 1) ^ {n + 1} - 2 ^ {n} + 2 & (- 1) ^ {n} + 2 ^ {n} - 1 \end{array} \right).
$$

5 - De $\mathrm { X } _ { n + 1 } = \mathrm { A X } _ { n }$ pour tout $n \in \mathbb N ,$ il vient $\mathrm { X } _ { n } = \mathrm { A } ^ { n } \mathrm { X } _ { 0 }$ pour tout $n \in \mathbb { N } .$ On obtient finalement, pour tout $n \in \mathbb { N }$ : 

$$
u _ {n} = 2 \times (- 1) ^ {n + 1} + 3 \times 2 ^ {n}, v _ {n} = 4 - 3 \times 2 ^ {n}, w _ {n} = 4 - 3 \times 2 ^ {n} + 2 \times (- 1) ^ {n + 1}.
$$

CINQUIÈME PARTIE 

