# POLYNÔMES ET FRACTIONS RATIONNELLES

# L'anneau des polynômes

Dans ce chapitre, OC désigne un corps commutatif muni des opérations usuelle (c'est-à-dire muni de l'addition +K et de la multiplication x [{ $\times _ { \mathbb { x } }$ que nous noterons aussi plus simplement + et x ) qui peut être 

- soit le corps Ql des nombres rationnels , 

- soit le corps lR des nombres réels , 

- soit le corps <C des nombres complexes. 

On note 0 et 1 les éléments neutres pour l'addition et pour la multiplication. Il nous arrivera parfois de les noter $0 _ { \mathbb { K } }$ et loc pour marquer leur appartenance au corps OC. 

## 6.1 Définition de l'ensemble des polynômes

## 6.1.1 Polynôme formel

DÉFINITION 6 . 1 On appelle polynôme formel à coeficients dans OC (ou plus simplement polynôme sur OC} une suite $\left( a _ { n } \right) _ { n \in \mathbb { N } }$ sur OC dont tous les termes à partir d 'un certain rang sont égaux à O . On note OC[X] l 'ensemble des polynômes à coeficients dans OC . 

E n d'autres termes , $P = \left( a _ { n } \right) _ { n \in \mathbb { N } } \in \mathbb { K } [ X ]$ signifie qu'il existe $N \in \mathbb { N }$ tel que 

$$
\forall n \in \mathbb {N} \quad (n > N \implies a _ {n} = 0).
$$

Le polynôme P s 'écrit ainsi : $P = ( a _ { 0 } , a _ { 1 } , a _ { 2 } , \ldots , a _ { N } , 0 , 0 , \ldots )$ et les termes $a _ { 0 } , \ : a _ { 1 } , \ : a _ { 2 } , \ : \ldots ,$ aN se nomment les coeficients du polynôme P. On appelle polynôme nul le polynôme noté $0 _ { \mathbb { K } [ X ] }$ dont tous les coeficients sont nuls : $0 _ { \mathbb { K } [ X ] } = ( 0 , 0 , \ldots , 0 , \ldots )$ . On le note plus simplement 0 s 'il n'y a pas d'ambiguïté avec l'élément nul du corps K On appelle polynôme constant un polynôme de OC[X] de la forme $P = ( a _ { 0 } , 0 , 0 , \ldots , 0 , 0 , \ldots )$ 

DÉFINITION 6 . 2 On dit que deux polynômes $P = ( a _ { n } ) _ { n \in \mathbb { N } }$ et $Q = ( b _ { n } ) _ { n \in \mathbb { N } }$ de $\mathbb { K } [ X ]$ sont égaux, et on note $P = Q ,$ si $a _ { n } = b _ { n }$ pour tout $n \in \mathbb { N } .$ 

## 6.1.2 Valuation et degré d'un polynôme

DÉFINITION 6.3 Soit $P = (a_n)_{n \in \mathbb{N}}$ un polynôme non nul de $\mathbb{K}[X]$ .  
✗ On appelle degré de $P$ , et on note deg $(P)$ , le plus grand entier naturel n tel que $a_n \neq 0$ . Autrement dit, deg $(P) = \max\{n \in \mathbb{N} \mid a_n \neq 0\}$ .  
✗ Le coefficient $a_{\text{deg}(P)}$ se nomme coefficient de plus haut degré de $P$ et le polynôme $P$ est dit normalisé (ou unitaire) si $a_{\text{deg}(P)} = 1$ .  
✗ On appelle valuation de $P$ , et on note val $(P)$ , le plus petit entier naturel n tel que $a_n \neq 0$ . Autrement dit, val $(P) = \min\{n \in \mathbb{N} \mid a_n \neq 0\}$ . 

## Exemples

1. Soit $P = ( 1 , 0 , 0 , 5 + \mathrm { i } , 0 , \ldots ) \in \mathbb { C } [ X ] . \operatorname { O n } \mathrm { \bf ~ a } : \operatorname { v a l } ( P ) = 0 \operatorname { e t } \deg \left( P \right) = 3 .$ 

2 . Soit $P = ( 0 , 0 , 1 2 \mathrm { i } , 2 0 , 1 , 0 , . . . ) \in \mathbb { C } [ X ]$ . On a : val (P) = 2 e t deg (P) = 4 . Ce polynôme est normalisé. 

## Remarques

1 . Par convention, on pose deg $( 0 _ { \mathbb { K } [ X ] } ) = - \infty$ et val $\left( 0 _ { \mathbb { K } [ X ] } \right) = + \infty .$ 

2. Pour tout polynôme $P \in \mathbb { K } [ X ]$ non nul, val $( P ) \leqslant \deg \left( P \right)$ 

DÉFINITION 6.4 Un polynôme $P$ appartenant à $\mathbb{K}[X]$ est appelé monôme si val $(P) = \deg(P)$ . 

Par exemple, le polynôme $P = ( 0 , 0 , 5 , 0 , . . . )$ est un monôme car va $( P ) =$ deg $( P ) = 2 .$ 

Remarque Si deux polynômes P et Q de OC[X] sont égaux alors val $( P ) =$ val (Q) et deg $( P ) = \deg \left( Q \right)$ La réciproque est fausse car, par exemple, les polynômes $P = ( 0 , 1 , 1 , 2 , 0 , . . . )$ et $Q = ( 0 , 3 , 0 , 1 2 , 0 , . . . )$ sont diférents . Ils ont pourtant même valuation $\left( \operatorname { v a l } \left( P \right) = \operatorname { v a l } \left( Q \right) = 1 \right)$ et même degré (deg (P) = deg $\left( Q \right) = 3 )$ 

## 6.2 Structures algébriques sur les polynômes

## 6.2.1 Addition de polynômes

DÉFINITION 6.5 Soient $P = \left( a _ { n } \right) _ { n \in \mathbb { N } } e t Q = \left( b _ { n } \right) _ { n \in \mathbb { N } }$ deux polynômes $d e$ OC [X] . On appelle somme des polynômes P et $Q$ (ou addition de $P$ et $Q )$ le polynôme de OC[X] , noté $P + Q$ et défini par 

$$
P + Q \stackrel {d e f.} {=} (a _ {n} + _ {\mathbb {K}} b _ {n}) _ {n \in \mathbb {N}}.
$$

On a ainsi défini une première loi (de composition) interne sur $\mathbb { K } [ X ]$ notée +. 

Exemple Si $P = ( 1 , 1 , 1 , 0 , . . . ) \operatorname { e t } Q = ( 0 , 2 , 3 , - 1 , 0 , . . . )$ alors 

$$
P + Q = (1, 1, 1, 0, 0, \dots) + (0, 2, 3, - 1, 0, 0, \dots) = (1, 3, 4, - 1, 0, 0, \dots).
$$

<table><tr><td>PROPOSITION 6.1 Soient P et Q deux polynômes non nuls de K[X]. On a :</td></tr><tr><td>✗ deg (P+Q) ≤max{deg(P), deg(Q)},</td></tr><tr><td>✗ val (P+Q) ≥min{val(P), val(Q)}.</td></tr></table>

Démonstration Commençons par montrer la première propriété. Considérons deux polynômes $P = ( a _ { n } ) _ { n \in \mathbb { N } }$ et $Q = ( b _ { n } ) _ { n \in \mathbb { N } }$ de $\mathbb { K } [ X ]$ tels que $\deg ( P ) = p$ et $\deg ( Q ) = q .$ . Les coeficients $a _ { p }$ et $b _ { q }$ sont nécessairement non nuls . Supposons (sans perte de généralité) que $p \geqslant q$ et considérons les cas $p > q$ et $p = q .$ 

- Si $p \ > \ q$ alors $P + Q = ( a _ { 0 } + b _ { 0 } , \ldots , a _ { q } + b _ { q } , a _ { q + 1 } , \ldots , a _ { p } , 0 , 0 , \ldots )$ . Par hypothèse, $a _ { p } \neq 0 .$ . On en déduit alors que deg $( P + Q ) = p ,$ , c 'est-à-dire que $\deg ( P + Q ) = \deg ( P ) = \operatorname* { m a x } \big \{ \deg \left( P \right) , \deg \left( Q \right) \big \}$ 

- Si p = q alors $P + Q = ( a _ { 0 } + b _ { 0 } , \ldots , a _ { p } + b _ { p } , 0 , 0 , \ldots )$ . Ainsi , deg $( P + Q ) = p$ à la condition que $a _ { p } + b _ { p } \neq 0$ , sinon $\deg ( P + Q ) < \deg ( P )$ 

Utilisant un raisonnement analogue, on montre la deuxième propriété. La ré- daction est laissée en exercice. D 

Remarque La démonstration de la première propriété de la proposition pré- cédente fait apparaître que si deg $( P ) \neq$ deg (Q) alors 

$$
\deg (P + Q) = \max \left\{\deg (P), \deg (Q) \right\}.
$$

De même, on vérifie (à partir de la démonstration de la deuxième propriété) que si val $( P ) \neq { \mathrm { v a l } } ( Q )$ alors 

$$
\operatorname{val} (P + Q) = \min \left\{\operatorname{val} (P), \operatorname{val} (Q) \right\}.
$$

## Structure de groupe comutatif sur IK[X]

L'ensemble IK[X] muni de la loi + possède une structure de groupe commutatif. En efet , l'addition définie sur l'ensemble des polynômes de $\mathbb { K } [ X ]$ est une loi de composition interne sur $\mathbb { K } [ X ]$ puisque l'addition +[{ définie sur le corps IK est elle-même une loi de composition interne sur K De plus, l'addition des polynômes possède les propriétés suivantes (qui se déduisent des propriétés de l'addition sur IK) . 

- Elle est associative : pour tous $P , Q , R \in \mathbb { K } [ X ]$ , on a : 

$$
(P + Q) + R = P + (Q + R).
$$

- Elle admet un élément neutre dans IK[X] . C 'est le polynôme $0 _ { \mathbb { K } [ X ] }$ car 

$$
\forall P \in \mathbb {K} [ X ] P + 0 _ {\mathbb {K} [ X ]} = 0 _ {\mathbb {K} [ X ]} + P = P.
$$

- Tout polynôme $P = ( a _ { n } ) _ { n \in \mathbb { N } } \in \mathbb { K } [ X ]$ admet un symétrique dans $\mathbb { K } [ X ]$ qui est le polynôme $- P = ( - a _ { n } ) _ { n \in \mathbb { N } }$ · En efet , 

$$
\forall P \in \mathbb {K} [ X ] P + (- P) = (- P) + P = 0 _ {\mathbb {K} [ X ]}.
$$

- Elle est commutative : $P + Q = Q + P$ pour tous $P , Q$ dans $\mathbb { K } [ X ]$ 

## 6.2.2 Multiplication d'un polynôme par un élément de lK

DÉFINITION 6.6 Étant donnés $P = (a_n)_{n \in \mathbb{N}}$ un polynôme de $\mathbb{K}[X]$ et $\alpha$ un scalaire de $\mathbb{K}$ , on définit le polynôme noté $\alpha \cdot P$ (ou plus simplement $\alpha P$ ) de $\mathbb{K}[X]$ par $\alpha \cdot P \stackrel{\text{déf.}}{=} (\alpha \times_{\mathbb{K}} a_n)_{n \in \mathbb{N}}$ . 

$\mathrm { L a }$ multiplication d'un polynôme de $\mathbb { K } [ X ]$ par un élément de lK ne définit pas une loi (de composition) interne sur $\mathbb { K } [ X ]$ mais une loi (de composition) externe sur $\mathbb { K } [ X ]$ . On l'appelle loi produit externe. Si $P$ appartient à $\mathbb { K } [ X ]$ alors , pour tout et non nul de JK, 

$$
\deg (\alpha \cdot P) = \deg (P) \quad \text { et } \quad \operatorname{val} (\alpha \cdot P) = \operatorname{val} (P).
$$

Cette loi possède les propriétés suivantes . 

PROPOSITION 6.2 La multiplication d'un polynôme de $\mathbb{K}[X]$ par un élément de $\mathbb{K}$ vérifie : $\forall \alpha \in \mathbb{K} \quad \forall (P, Q) \in \mathbb{K}[X] \times \mathbb{K}[X] \quad \alpha \cdot (P + Q) = \alpha \cdot P + \alpha \cdot Q,$ $\forall (\alpha, \beta) \in \mathbb{K}^2 \quad \forall P \in \mathbb{K}[X] \quad (\alpha +_{\mathbb{K}} \beta) \cdot P = \alpha \cdot P + \beta \cdot P,$ $\forall (\alpha, \beta) \in \mathbb{K}^2 \quad \forall P \in \mathbb{K}[X] \quad \alpha \cdot (\beta \cdot P) = (\alpha \times_{\mathbb{K}} \beta) \cdot P,$ $\forall P \in \mathbb{K}[X] \quad 1_{\mathbb{K}} \cdot P = P.$ 

Démonstration Il sufit de revenir à la définition de la loi produit externe. La rédaction est laissée en exercice. D 

## 6.2.3 Multiplication de polynômes

DÉFINITION 6.7 Soient $P = \left( a _ { n } \right) _ { n \in \mathbb { N } } e t \ Q = \left( b _ { n } \right) _ { n \in \mathbb { N } }$ deux polynômes $d e$ JK [X] . On appelle produit de P et $Q$ le polynôme de ${ \bar { \mathbb { K } } } [ X ]$ , noté $P \times Q$ (ou plus simplement $P Q )$ , défini par $P \times Q = ( c _ { n } ) _ { n \in \mathbb { N } }$ avec 

$$
\forall n \in \mathbb {N} \quad c _ {n} \stackrel {{d e f.}} {{=}} a _ {0} b _ {n} + a _ {1} b _ {n - 1} + \dots + a _ {n - 1} b _ {1} + a _ {n} b _ {0} \stackrel {{n o t.}} {{=}} \sum_ {k = 0} ^ {n} a _ {k} b _ {n - k}.
$$

Exemple Soient $P = ( 1 , 2 \mathrm { i } , 2 , 0 , 0 , \ldots )$ et $Q = ( 1 , 2 , 0 , 0 , . . . )$ deux polynômes de $\mathbb { C } [ X ]$ . Les coeficients du polynôme $P \times Q = ( c _ { n } ) _ { n \in \mathbb { N } } \in \mathbb { C } [ X ]$ vérifient : 

$$
\left\{ \begin{array}{r c l} {c _ {0}} & = & {a _ {0} b _ {0} = 1} \\ {c _ {1}} & = & {a _ {0} b _ {1} + a _ {1} b _ {0} = 2 + 2 \mathrm{i}} \\ {c _ {2}} & = & {\underbrace {a _ {0} b _ {2}} _ {= 0} + a _ {1} b _ {1} + a _ {2} b _ {0} = 2 + 4 \mathrm{i}} \\ {c _ {3}} & = & {\underbrace {a _ {0} b _ {3}} _ {= 0} + \underbrace {a _ {1} b _ {2}} _ {= 0} + a _ {2} b _ {1} + \underbrace {a _ {3} b _ {0}} _ {= 0} = 4} \\ {c _ {4}} & = & {\underbrace {a _ {0} b _ {4}} _ {= 0} + \underbrace {a _ {1} b _ {3}} _ {= 0} + \underbrace {a _ {2} b _ {2}} _ {= 0} + \underbrace {a _ {3} b _ {1}} _ {= 0} + \underbrace {a _ {4} b _ {0}} _ {= 0} = 0} \\ {\vdots} & & \\ {c _ {n}} & = & {{0 \quad \mathrm{pour~tout} n \geqslant 4}} \end{array} \right.
$$

On a ainsi obtenu : $P \times Q = ( 1 , 2 + 2 \mathrm { i } , 2 + 4 \mathrm { i } , 4 , 0 , 0 , . . . )$ 

PROPOSITION 6.3 Soient $P$ et $Q$ deux polynômes non nuls de $\mathbb{K}[X]$ . On $a$ : $\times$ $\deg (P\times Q) = \deg (P) + \deg (Q)$ , $\times$ $\operatorname {val}(P\times Q) = \operatorname {val}(P) + \operatorname {val}(Q)$ . 

Démonstration Démontrons la première propriété (la deuxième propriété se démontre sur le même modèle ; elle est laissée en exercice) . Soient $P = ( a _ { n } ) _ { n \in \mathbb { N } }$ et $Q \ = \ ( b _ { n } ) _ { n \in \mathbb { N } }$ deux polynômes non nuls de $\mathbb { K } [ X ]$ tels que $\deg ( P ) = p$ et $\deg ( Q ) = q .$ On a donc $a _ { n } = 0$ pour tout entier $n > p ,$ et $b _ { n } = 0$ pour tout entier $n > q$ . Soit $P \times Q = ( c _ { n } ) _ { n \in \mathbb { N } } \in \mathbb { K } [ X ]$ . Pour montrer que deg $( P \times Q ) =$ $\deg ( P ) + \deg ( Q )$ , on doit vérifier d'une part que $c _ { p + q } \neq 0 ;$ , et d'autre part que $c _ { p + q + \ell } = 0$ pour tout $\ell \geqslant 1$ . Commençons par calculer $c _ { p + q }$ · On vérifie : 

$$
\begin{array}{r l} c _ {p + q} = \sum_ {k = 0} ^ {p + q} a _ {k} b _ {p + q - k} & = a _ {0} \overbrace {b _ {p + q}} ^ {= 0} + a _ {1} \overbrace {b _ {p + q - 1}} ^ {= 0} + \ldots + a _ {p - 1} \overbrace {b _ {q + 1}} ^ {= 0} \\ & \quad + \underbrace {a _ {p} b _ {q}} _ {\neq 0} + \underbrace {a _ {p + 1}} _ {= 0} b _ {q - 1} + \ldots + \underbrace {a _ {p + q}} _ {= 0} b _ {0} = a _ {p} b _ {q} \neq 0. \end{array}
$$

De même, on vérifie : 

$$
\begin{array}{r} c _ {p + q + 1} = \sum_ {k = 0} ^ {p + q + 1} a _ {k} b _ {p + q + 1 - k} = a _ {0} \overbrace {b _ {p + q + 1}} ^ {= 0} + a _ {1} \overbrace {b _ {p + q}} ^ {= 0} + \ldots + a _ {p - 1} \overbrace {b _ {q + 2}} ^ {= 0} \\ + a _ {p} \underbrace {b _ {q + 1}} _ {= 0} + \underbrace {a _ {p + 1}} _ {= 0} b _ {q} + \ldots + \underbrace {a _ {p + q + 1}} _ {= 0} b _ {0} = 0. \end{array}
$$

Plus généralement, on peut vérifier que $c _ { p + q + \ell } = 0$ pour tout $\ell \geqslant 1$ 

## Structure d'aneau comutatif et intègre sur OC[X]

L'ensemble OC[X] muni des lois + et x possède une structure d'anneau commutatif. Nous avons déjà vérifié que l'ensemble OC[X] muni de la loi + possède une structure de groupe commutatif (voir page 223) et il est facile de vérifier, d'après le proposition 6.3, que la multiplication de deux polynômes de OC[X] est une loi (de composition) interne sur OC[X] . Il reste alors à établir que la l ) multiplication des polynômes possède les propriétés suivantes. 

- Elle est associative : pour tous $P , Q , R \in \mathbb { K } [ X ]$ 

$$
(P \times Q) \times R = P \times (Q \times R).
$$

- Elle est distributive par rapport à l'addition : pour tous $P , Q , R$ dans OC [X] , 

$$
P \times (Q + R) = (P \times Q) + (P \times R) \text {et} (Q + R) \times P = (Q \times P) + (R \times P).
$$

- Elle admet un élément neutre dans $\mathbb { K } [ X ]$ pour la multiplication. C 'est le polynôme $1 _ { \mathbb { K } [ X ] } = ( 1 , 0 , 0 , \dots , 0 , \dots )$ que l'on note plus simplement 1 si aucune confusion n 'est à craindre avec l'élément unité du corps OC. En efet, 

$$
\forall P \in \mathbb {K} [ X ] \quad P \times 1 _ {\mathbb {K} [ X ]} = 1 _ {\mathbb {K} [ X ]} \times P = P.
$$

- Elle est commutative : $P \times Q = Q \times P$ pour tous $P , Q$ dans $\mathbb { K } [ X ]$ 

Il est à noter que si $P = ( a _ { n } ) _ { n \in \mathbb { N } } \mathrm { e t } Q = ( b _ { n } ) _ { n \in \mathbb { N } }$ sont deux polynômes non nuls de OC[X] de degrés respectifs p et q, alors le polynôme $P \times Q = ( c _ { n } ) _ { n \in \mathbb { N } }$ est non nul. En efet, son (p + q)-ième coeficient $c _ { p + q }$ est non nul puisque $c _ { p + q } = a _ { p } \times b _ { q }$ avec $a _ { p } \neq 0$ et $b _ { q } \neq 0$ . On a ainsi établi que, pour tous $P , Q$ de $\mathbb { K } [ X ]$ 

$$
\left(P \neq 0 _ {\mathbb {K} [ X ]} \text {et} Q \neq 0 _ {\mathbb {K} [ X ]}\right) \Longrightarrow P \times Q \neq 0 _ {\mathbb {K} [ X ]},
$$

autrement dit que l'anneau $\bigl ( \mathbb { K } [ X ] , + , \times \bigr )$ est intègre. Remarquons qu'à l'excep tion des polynômes constants et non nuls, les éléments de $\mathbb { K } [ X ]$ ne possèdent pas de symétrique pour la loi x . L'anneau $\bigl ( \mathbb { K } [ X ] , + , \times \bigr )$ n'est donc pas un corps. 

## 6.2.4 Notion d'indéterminée

$$
\mathbb {K} [ X ]
$$

$$
X \stackrel {{d e f.}} {{=}} (0, 1, 0, 0, 0, \dots).
$$

On vérifie alors que 

$$
X ^ {2} = X \times X = (0, 0, 1, 0, 0, 0, 0, \dots),
$$

$$
X ^ {3} = X ^ {2} \times X = (0, 0, 0, 1, 0, 0, 0, \dots),
$$

$$
X ^ {4} = X ^ {3} \times X = (0, 0, 0, 0, 1, 0, 0, \ldots),
$$

et, par récurrence sur n, que 

$$
\begin{array}{c} (n + 1) \text {-ième position} \\ \forall n \in \mathbb {N} ^ {*} \quad X ^ {n} = (0, 0, 0, \ldots , 0, \stackrel {{\downarrow}} {{1}}, 0, 0, \ldots) \end{array}
$$

où le coeficient 1 est placé en $( n + 1 )$ -ième position. On convient que 

$$
X ^ {0} = 1 _ {\mathbb {K} [ X ]}.
$$

Ainsi, le polynôme formel $P = ( a _ { 0 } , a _ { 1 } , \ldots , a _ { N } , 0 , 0 , \ldots )$ de $\mathbb { K } [ X ]$ vérifie : 

$$
\begin{array}{r c l} P & = & (a _ {0}, a _ {1}, \ldots , a _ {N}, 0, 0, \ldots) \\ & = & (a _ {0}, 0, 0, \ldots) + (0, a _ {1}, 0, \ldots) + \ldots + (0, \ldots , 0, a _ {N}, 0, \ldots) \\ & = & a _ {0} \cdot \underbrace {(1 , 0 , 0 , \ldots)} _ {= X ^ {0}} + a _ {1} \cdot \underbrace {(0 , 1 , 0 , \ldots)} _ {= X} + \ldots + a _ {N} \cdot \underbrace {(0 , \ldots , 0 , 1 , 0 , \ldots)} _ {= X ^ {N}}. \end{array}
$$

On a donc : 

$$
P = a _ {0} \cdot X ^ {0} + a _ {1} \cdot X ^ {1} + a _ {2} \cdot X ^ {2} + \ldots + a _ {N} \cdot X ^ {N}
$$

et on dit que le polynôme indéterminée X est générateur de IK[X] . Puisqu'il a été convenu que $X ^ { 0 } = 1 _ { \mathbb { K } [ X ] }$ , on peut alors écrire le polynôme formel 

$$
P = (a _ {0}, a _ {1}, \dots , a _ {N}, 0, 0, \dots)\tag{1}
$$

comme suit : 

$$
P = a _ {0} 1 _ {\mathbb {K} [ X ]} + a _ {1} X + a _ {2} X ^ {2} + \ldots + a _ {N} X ^ {N},\tag{2}
$$

$$
P = a _ {N} X ^ {N} + \ldots + a _ {2} X ^ {2} + a _ {1} X + a _ {0} 1 _ {\mathbb {K} [ X ]}\tag{3}
$$

et on dit que l 'on a écrit P dans le sens des puissances croissantes (expression (2)) ou dans le sens des puissances décroissantes (expression (3) ) . Nous utiliserons désormais l 'une ou l'autre des deux dernières écritures , délaissant ainsi la première écriture ( 1 ) . On écrit encore : 

$$
P \stackrel {{\text { not. }}} {{=}} \sum_ {k = 0} ^ {N} a _ {k} X ^ {k}.
$$

Remarque Nous convenons de l'abus d'écriture suivant : pour $\alpha \in \mathbb { K } ,$ on note $X - \alpha$ le polynôme $X - \alpha \cdot 1 _ { \mathbb { K } \mid X \mid }$ de IK[X] . Ainsi, un polynôme constant $P = ( a _ { 0 } , 0 , 0 , \ldots , 0 , 0 , \ldots )$ s 'écrit $P = a _ { 0 } 1 _ { \mathbb { K } [ X ] } = a _ { 0 }$ 

## 6.2.5 Fonction polynomiale

DÉFINITION 6.9 À tou<sub>t;_</sub>polynôme $P = ( a _ { 0 } , a _ { 1 } , a _ { 2 } , \dotsc , a _ { N } , 0 , 0 , \dotsc ) \in \mathbb { K } [ X ]$ on associe l 'application $\widetilde { P } : \mathbb { K } \longrightarrow \mathbb { K }$ définie pour tout $x \in \mathbb { K }$ par 

$$
\widetilde {P} (x) = a _ {0} + a _ {1} x + a _ {2} x ^ {2} + \ldots + a _ {N} x ^ {N}.
$$

Cette application est appelée fonction polynomiale associée à ${ P . } ^ { ( 2 ) } E n$ particulier, la fonction polynomiale associée à un monôme est appelée fonction monôme. 

## Exemples

1 . Si $P = ( 1 , 0 , 0 , 5 + \mathrm { i } , 0 , . . . ) \in \mathbb { C } [ X ]$ alors $\forall x \in \mathbb { C } \ \widetilde { P } ( x ) = 1 + ( 5 + \mathrm { i } ) x ^ { 3 } .$ 

2 . Si $P = ( 0 , 0 , 1 2 \mathrm { i } , 2 0 , 1 , 0 , . . . ) \in \mathbb { C } [ X ]$ alors $\forall x \in \mathbb { C } { \begin{array} { l } { \widetilde { P } ( x ) = 1 2 \mathrm { i } x ^ { 2 } + 2 0 x ^ { 3 } + x ^ { 4 } } \end{array} }$ 

3. La fonction monôme associée à $P = ( 0 , 0 , 5 , 0 , \ldots )$ est ${ \widetilde { P } } : x \longmapsto 5 x ^ { 2 }$ 

## 6.3 Arithmétique dans IK[X]

## 6.3.1 Division euclidienne

```txt
THÉORÈME 6.1 (Division euclidienne)
Étant donnés deux polynômes A et B de K[X] avec B ≠ 0, il existe un unique couple (Q, R) de polynômes de K[X] tels que
A = BQ + R et deg(R) < deg(B).
Déterminer le couple (Q, R) c'est effectuer la division euclidienne de A par B. Les polynômes A et B se nomment respectivement dividende et diviseur. Les polynômes Q et R se nomment respectivement quotient et reste. 
```

Démonstration La démonstration se décompose en deux parties : existence des polynômes $Q ,$ R et unicité du couple $( Q , R )$ 

!: Commençons par la démonstration de l'existence. Elle est constructive en ce sens qu'elle fournit explicitement l'algorithme permettant d'efectuer une division euclidienne. Soient $A = ( a _ { k } ) _ { k \in \mathbb { N } }$ et $B = ( b _ { k } ) _ { k \in \mathbb { N } }$ deux polynômes de IK [X] tels que $\deg ( A ) = n$ et $\deg ( B ) = m$ . On a alors $a _ { n } \neq 0$ et $\boldsymbol { b } _ { m } \neq 0$ Considérons les deux cas suivants : $\deg ( A ) < \deg ( B )$ et deg $( A ) \ \geqslant \ \deg ( B )$ Supposons dans un premier temps que $\deg ( A ) \ < \ \deg ( B )$ . L'existence $\mathrm { \Delta } \mathrm { d } ^ { \prime } \mathrm { u n }$ couple $( Q , R ) \in \mathbb { K } [ X ] ^ { 2 }$ tel que $A = B Q + R$ et $\deg ( R ) < \deg ( B )$ est alors évidente. Il sufit en efet de prendre $Q = 0 _ { \mathbb { K } [ X ] }$ et R = A puisque 

$$
A = 0 _ {\mathbb {K} [ X ]} B + A \quad \text {   et   } \quad \deg (R) = \deg (A) <   \deg (B).
$$

Supposons maintenant que deg $( A ) \geqslant \deg ( B )$ , c'est-à-dire que $n \geqslant m$ , et considérons les deux polynômes $Q _ { 1 }$ et $R _ { 1 }$ de IK[X] définis par 

$$
Q _ {1} = \alpha_ {1} X ^ {n - m} \quad \text { et } \quad R _ {1} = A - Q _ {1} B
$$

où le coeficient $\alpha _ { 1 }$ est défini comme le quotient des coeficients de plus haut degré de A et de B, $\alpha _ { 1 } = \alpha _ { n } / b _ { m }$ . La définition du monôme $Q _ { 1 }$ a bien un sens puisque, par hypothèse, nous avons $b _ { m } \neq 0$ et $n \geqslant m$ . Le coeficient $\alpha _ { 1 }$ est non nul car $a _ { n } \neq 0 .$ Calculons le degré du polynôme $R _ { 1 }$ . Puisque $R _ { 1 } = A - Q _ { 1 } B _ { \cdot }$ d'après la proposition 6 . 1 , 

$$
\deg (R _ {1}) \leqslant \max \left\{\deg (A), \deg (Q _ {1} B) \right\}.
$$

D 'après la proposition 6 . 3 , d $\deg ( Q _ { 1 } B ) = \deg ( Q _ { 1 } ) + \deg ( B )$ . On obtient donc : 

$$
\deg (R _ {1}) \leqslant \max \left\{\deg (A), \deg (Q _ {1}) + \deg (B) \right\}.
$$

$\operatorname { O r } , \deg ( Q _ { 1 } ) + \deg ( B ) = ( n - m ) + m = n . \operatorname { D o n c } , \deg ( R _ { 1 } ) \leqslant \operatorname* { m a x } \{ n , n \} = n .$ On vérifie par ailleurs que le coeficient d'indice n du polynôme $R _ { 1 }$ est 

$$
a _ {n} - b _ {m} \alpha_ {1} = a _ {n} - b _ {m} \frac {a _ {n}}{b _ {m}} = 0.
$$

Par conséquent, le polynôme $R _ { 1 }$ est de degré strictement inférieur à celui de A, soit deg $( R _ { 1 } ) < \deg ( A )$ . Avons-nous $\deg ( R _ { 1 } ) < \deg ( B ) \ ?$ Si la réponse est positive alors la démonstration est terminée puisqu'on peut prendre $Q = Q _ { 1 }$ et $R = R _ { 1 }$ . Sinon, on réitère avec le couple $( R _ { 1 } , B )$ ce que l'on vient de faire avec le couple $( A , B )$ . Soit $k _ { 1 } = \deg ( R _ { 1 } )$ . On définit les deux polynômes $Q _ { 2 }$ et $R _ { 2 }$ de OC [X] comme suit : 

$$
Q _ {2} = \alpha_ {2} X ^ {k _ {1} - m} \quad \mathrm{et} \quad R _ {2} = R _ {1} - Q _ {2} B
$$

où le coeficient $\alpha _ { 2 }$ est défini comme le quotient des coeficients de plus haut degré de $R _ { 1 }$ et B. Le scalaire a est nécessairement non nul. On peut alors vérifier que $\deg ( R _ { 2 } ) < \deg ( R _ { 1 } )$ . Avons-nous de ${ \mathrm { ; } } ( R _ { 2 } ) < \deg ( B ) \ ?$ Si la réponse est positive alors la démonstration est terminée. En efet , puisque 

$$
R _ {2} = R _ {1} - Q _ {2} B = (A - Q _ {1} B) - Q _ {2} B = A - (Q _ {1} + Q _ {2}) B,
$$

il sufit de prendre $Q = Q _ { 1 } + Q _ { 2 }$ et $R = R _ { 2 }$ . Sinon, on réitère avec le couple $( R _ { 2 } , B )$ ce que l'on vient de faire avec le couple $( R _ { 1 } , B )$ . En procédant ainsi, on construit une suite d 'entiers $( \deg ( R _ { k } ) ) _ { k \in \mathbb { N } }$ , strictement décroissante, ce qui nous assure l'existence d'un rang $N \in \mathbb { N }$ tel que $\deg ( R _ { N } ) < \deg ( B )$ . On peut alors arrêter le processus car 

$$
\begin{array}{r c l} R _ {N} & = & R _ {N - 1} - Q _ {N} B \\ & = & R _ {N - 2} - (Q _ {N - 1} + Q _ {N}) B \\ & = & R _ {N - 3} - (Q _ {N - 2} + Q _ {N - 1} + Q _ {N}) B \\ & = & \ldots \\ & = & A - (Q _ {1} + Q _ {2} + \ldots + Q _ {N}) B. \end{array}
$$

I l sufit alors d e prendre $Q = Q _ { 1 } + Q _ { 2 } + \ldots + Q _ { N } \mathrm { e t } \ : R = R _ { N }$ 

12': Montrons maintenant l'unicité. Elle s 'efectue en utilisant un mode de raisonnement par l'absurde. On suppose qu'il existe deux couples distincts de solutions . Soit $( Q _ { 1 } , R _ { 1 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {1} + R _ {1}\tag{4}
$$

avec deg $\left( R _ { 1 } \right) < \deg { \left( B \right) }$ . Soit $( Q _ { 2 } , R _ { 2 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {2} + R _ {2}\tag{5}
$$

avec deg $\left( R _ { 2 } \right) < \deg { \left( B \right) }$ . On suppose que $( Q _ { 1 } , R _ { 1 } ) \neq ( Q _ { 2 } , R _ { 2 } )$ . Seul le cas où $Q _ { 1 } \neq Q _ { 2 }$ et $R _ { 1 } \neq R _ { 2 }$ est à considérer, les deux autres cas $Q _ { 1 } = Q _ { 2 } , R _ { 1 } \neq R _ { 2 }$ et $Q _ { 1 } \neq Q _ { 2 } , R _ { 1 } = R _ { 2 }$ permettant tout de suite de conclure à la contradiction. Supposons donc $Q _ { 1 } \neq Q _ { 2 }$ et $R _ { 1 } \neq R _ { 2 }$ . Par diférence des équations (4) et (5) , OO ��� : 

$$
B \left(Q _ {1} - Q _ {2}\right) = R _ {2} - R _ {1}.
$$

En raisonnant sur les degrés , on en déduit : 

$$
\deg (B) + \deg (Q _ {1} - Q _ {2}) = \deg (R _ {2} - R _ {1}).
$$

Or, deg $\left( Q _ { 1 } - Q _ { 2 } \right) \geqslant 0$ puisque, par hypothèse, $Q _ { 1 } \neq Q _ { 2 }$ . On a donc : 

$$
\deg (B) \leqslant \deg \left(R _ {2} - R _ {1}\right).
$$

Par ailleurs , deg $( R _ { 2 } - R _ { 1 } ) \leqslant \operatorname* { m a x } \big \{ \deg \left( R _ { 2 } \right) , \deg \left( R _ { 1 } \right) \big \}$ , d'où, puisque $R _ { 1 }$ et $R _ { 2 }$ ont des degrés inférieurs strictement à celui de B , 

$$
\deg \left(R _ {2} - R _ {1}\right) <   \deg (B).
$$

Cette dernière inégalité (stricte) est en contradiction avec l'inégalité (large) $\deg ( B ) \leqslant \deg \left( R _ { 2 } - R _ { 1 } \right)$ , ce qui termine la démonstration. D 

## Remarques

1 . Comme cela a été dit dans la démonstration, si $\deg ( A ) < \deg ( B )$ alors, dans la division euclidienne de A par B, le quotient Q est le polynôme nul et le reste R le polynôme A, c'est-à-dire $Q = 0 _ { \mathbb { K } [ X ] }$ et R = A, puisque 

$$
A = 0 _ {\mathbb {K} [ X ]} B + A \quad \text { et } \quad \deg (R) = \deg (A) <   \deg (B).
$$

2. Supposons deg $( \cdot A ) \geqslant \deg ( B )$ . Puisque 

$$
\deg (R) <   \deg (B) \leqslant \deg (B) + \deg (Q) = \deg (B Q),
$$

on déduit de l'égalité $A = B Q + R$ et de la remarque faite en page 223 que $\deg ( A ) = \operatorname* { m a x } \left\{ \deg ( B Q ) , \deg ( R ) \right\} = \deg ( B Q )$ . On a donc : 

$$
\deg (A) = \deg (B) + \deg (Q).
$$

## Exemples

1. Considérons dans C [X] les polynômes $A = X ^ { 2 } + \mathrm { i } \operatorname { e t } B = X ^ { 3 } - \mathrm { i } X ^ { 2 } + \mathrm { i } X + 1$ Remarquons que deg $( A ) = 2 < \deg ( B ) = 3$ . Par conséquent, l e quotient $Q$ et le reste R dans la division euclidienne de A par B sont $Q = 0$ et $R = X ^ { 2 } + \mathbf { i }$ Remarquons qu'aucun calcul n'a été nécessaire pour trouver $Q$ et R . 

2 . Considérons maintenant les deux polynômes de $\mathbb { R } [ X ]$ suivants 

$$
A = X ^ {4} + 2 X ^ {3} - X + 6 \quad \text { et } \quad B = X ^ {3} - 6 X ^ {2} + X + 4.
$$

Efectuons la division euclidienne de A par B dans JR [X] . Remarquons que $\deg ( A ) \geqslant \deg ( B )$ . Par conséquent, le calcul des deux polynômes $Q$ et R n 'est pas aussi immédiat qu'il l'a été dans l'exemple précédent. Pour déterminer $Q$ et R, nous procédons en suivant pas à pas chacune des étapes explicitées dans la démonstration. En pratique, il est conseillé de disposer les deux polynômes A et B comme suit : 

$$
\begin{array}{c} \overbrace {A = X ^ {4} + 2 X ^ {3} - X + 6} ^ {\text {Dividende}} \\ \frac {- Q _ {1} \times B = - (X ^ {4} - 6 X ^ {3} + X ^ {2} + 4 X)}{R _ {1} = 8 X ^ {3} - X ^ {2} - 5 X + 6} \\ \frac {- Q _ {2} \times B = - (8 X ^ {3} - 4 8 X ^ {2} + 8 X + 3 2)}{R _ {2} = \underbrace {4 7 X ^ {2} - 1 3 X - 2 6} _ {\text {Reste}}} \end{array} \left| \begin{array}{c} \overbrace {X ^ {3} - 6 X ^ {2} + X + 4} ^ {\text {Diviseur}} = B \\ \hline \underbrace {X + 8} _ {\text {Quotient}} = \underbrace {Q _ {1} + Q _ {2}} _ {= Q} \\ \hline \end{array} \right.
$$

Nous avons arrété le processus car le degré du reste $R _ { 2 } = 4 7 X ^ { 2 } - 1 3 X - 2 6$ est strictement inférieur au degré du diviseur $B = X ^ { 3 } - 6 X ^ { 2 } + X + 4 . \mathrm { { \ O n } }$ a ainsi obtenu que $A = B Q + R$ avec $Q = X + 8 , R = 4 7 X ^ { 2 } - 1 3 X - 2 6$ et deg $\left( R \right) < \deg \left( B \right)$ . On a donc l'égalité : 

$$
X ^ {4} + 2 X ^ {3} - X + 6 = (X ^ {3} - 6 X ^ {2} + X + 4) (X + 8) + 4 7 X ^ {2} - 1 3 X - 2 6
$$

que l'on peut justifier indépendamment du calcul précédent en développant le terme de droite. 

Pour efectuer la division euclidienne de A par B lorsque deg $( A ) \geqslant \deg ( B )$ i l a été impératif d'écrire les deux polynômes A e t B dans l e sens des puis sances décroissantes. La division euclidienne est d'ailleurs aussi appelée di vision suivant les puissances décroissantes. 

EXERCICE 1 Soient $n \in \mathbb { N }$ tel que $n \geqslant 2$ et $\phi \in \mathbb { R }$ On considère les polynômes $A _ { n }$ et B de $\mathbb { C } [ X ]$ définis par 

$$
A _ {n} = X ^ {n} \sin \phi - X \sin n \phi + \sin (n - 1) \phi \quad \text {et} \quad B = X ^ {2} - 2 X \cos \phi + 1.
$$

On désigne par $Q _ { n }$ et $R _ { n }$ respectivement le quotient et le reste dans la division euclidienne de $A _ { n }$ par B . 

1 - En efectuant l a division euclidienne, vérifier que 

$$
(a) Q _ {2} = \sin \phi , \quad (b) Q _ {3} = X \sin \phi + \sin 2 \phi ,
$$

$$
(c) Q _ {4} = X ^ {2} \sin \phi + X \sin 2 \phi + \sin 3 \phi .
$$

2 - Sans efectuer de division, montrer que, pour tout $n \in \mathbb { N }$ tel que $n \geqslant 2 ,$ 

$$
R _ {n} = 0 \quad \mathrm{et} \quad Q _ {n} = \sum_ {k = 2} ^ {n} X ^ {n - k} \sin (k - 1) \phi .
$$

## 6.3.2 Divisibilité dans JK [X]

DÉFINITION 6 . 10 Soient A et B deux polynômes $d e \ \mathbb { K } [ X ]$ . On dit que B divise A (ou que A est divisible par B) s 'il existe $Q \in \mathbb { K } [ \dot { X } ]$ tel que 

$$
A = B Q.
$$

En d 'autres termes, B divise A s i l e reste d e l a division euclidienne d e A par B est nul. On dit aussi que A est un multiple de B ou que B est un diviseur de A . 

## Remarques

1 . Si A et B désignent deux polynômes non nuls et si B divise A alors 

$$
\deg (B) \leqslant \deg (A).
$$

2. Tout polynôme $A \in \mathbb { K } [ X ]$ est divisible par lui-même puisque $A = A \times 1 _ { \mathbb { K } [ X ] }$ 

3 . Le polynôme nul est divisible par n'importe quel polynôme P de $\mathbb { K } [ X ]$ puisque $0 _ { \mathbb { K } [ X ] }$ est absorbant pour la loi $\times ~ ( 0 _ { \mathbb { K } \mid X \mid } \ x \ x \ 0 _ { \mathbb { K } \mid X \mid }$ pour tout $P \in \mathbb { K } [ X ] )$ . 

4 . Soient A , B , C , D dans JK [X] . O n vérifie aisément les points suivants : 

- si A divise B et B divise C alors A divise C, 

- si A divise B alors A divise BC, 

- si A divise B et A divise C alors A divise $B + C ,$ 

- si A divise B et C divise D alors AC divise BD. 

5 . Soient A et B deux polynômes de $\mathbb { K } [ X ]$ . Si B divise A alors , pour tout $\alpha \in \mathbb { K } ^ { * } , \alpha \cdot B$ divise A. En efet, puisque B divise A, il existe un polynôme Q de $\mathbb { K } [ X ]$ tel que $A = B Q . \mathrm { D ^ { \prime } o \dot { u } }$ , pour tout $\alpha \in \mathbb { K } ^ { \ast }$ ， 

$$
A = (\alpha \cdot B) (\frac {1}{\alpha} \cdot Q).
$$

En particulier, puisque A divise A, tout polynôme de la forme $\alpha \cdot A$ avec a appartenant à JK* divise A. En ce sens , on dit que la divisibilité est définie à un facteur multiplicatif près . 

DÉFINITION 6 . 1 1 Soit P un polynôme de $\mathbb { K } [ X ]$ tel que deg $( P ) \geqslant 1$ 

)< Le polynôme P est dit irréductible (ou premier) dans JK[X] s 'il n'admet pour diviseur que les polynômes $\alpha \cdot 1 _ { \mathbb { K } [ X ] }$ et $\alpha \cdot P$ où $\alpha \in \mathbb { K } ^ { \ast }$ . Autrement dit, le polynôme P de $\mathbb { K } [ X ]$ est irréductible lorsque les seuls polynômes qui le divisent sont, à un facteur multiplicatif près, loc[x] et lui-même. 

)< Dans le cas contraire, on dit qu 'il est réductible. 

Par exemple, le polynôme $P = X ^ { 2 } + 1$ est irréductible dans $\mathbb { R } [ X ]$ . En revanche, il est divisible dans $\mathbb { C } [ X ]$ par les deux polynômes $X - \mathrm { i }$ et $X + \mathrm { i } .$ . Le polynôme $P = X ^ { 2 } + 1$ est donc réductible dans $\mathbb { C } [ X ]$ 

## Remarques

1 . Un polynôme irréductible est touj ours non nul. 

2. Si $P = a _ { 1 } X + a _ { 0 } \in \mathbb { K } [ X ]$ avec $a _ { 1 } \neq 0$ alors P est un polynôme irréductible dans $\mathbb { K } [ X ]$ 

EXERCICE 2 Soient $( m , p ) \in \mathbb { N } ^ { 2 }$ vérifiant $m \geqslant p$ et $a > 0$ 

1 - Donner une condition nécessaire et sufisante pour que $A _ { m } = X ^ { m } - a ^ { m }$ soit divisible par $B _ { p } = X ^ { p } - a ^ { p }$ 

2 - Expliciter l e quotient e t l e reste d e l a division euclidienne d e $A _ { m }$ par $B _ { p }$ dans le cas où $k p \leqslant m < ( k + 1 ) p$ avec $k \in \mathbb N$ 

## 6.3.3 Division selon les puissances croissantes

```txt
THÉORÈME 6.2 (Division selon les puissances croissantes)
Étant donnés un entier k et deux polynômes A et B de K[X] avec val(B) = 0, il existe un unique couple (Qk, Rk) de polynômes de K[X] tels que
A = BQk + X^{k+1}Rk    et    deg(Qk) ≤ k.
Pour k ∈ N donné, trouver Qk et Rk, c'est effectuer la division de A par B selon les puissances croissantes à l'ordre k. Les polynômes A et B se nomment respectivement dividende et diviseur. Les polynômes Qk et X^{k+1}Rk se nomment respectivement quotient et reste à l'ordre k. 
```

Démonstration Elle se décompose en deux parties : existence (à l'ordre k) des polynômes $Q _ { k } , R _ { k }$ et unicité (à l'ordre k) du couple $( Q _ { k } , R _ { k } )$ 

!'.: Montrons l'existence en efectuant une récurrence sur l'ordre k. On note respectivement $( a _ { p } ) _ { p \in \mathbb { N } }$ et $( b _ { p } ) _ { p \in \mathbb { N } }$ les polynômes A et B de JK [X] . Commençons par montrer le résultat pour $k = 0 ,$ . L'hypothèse val $( B ) = 0$ nous assure que $b _ { 0 } \neq 0 .$ . Soit $Q _ { 0 }$ le polynôme constant de JK [X] défini par $Q _ { 0 } = a _ { 0 } / b _ { 0 }$ . Il est nul si $a _ { 0 } = 0$ . Intéressons-nous au polynôme $A - B Q _ { 0 }$ . Sa valuation est supérieure ou égale à 1 puisque son coeficient de rang 0 est 

$$
a _ {0} - \frac {a _ {0}}{b _ {0}} b _ {0} = 0.
$$

On peut par conséquent factoriser le polynôme $A - B Q _ { 0 }$ par X , ce qui signifie qu'il existe $R _ { 0 } \in \mathbb { K } [ X ]$ tel que $A - B Q _ { 0 } = X R _ { 0 }$ . Si $a _ { 0 } = 0$ alors $Q _ { 0 } = 0 _ { \mathbb { K } [ X ] }$ et deg $( Q _ { 0 } ) = - \infty$ <sub>.</sub> S i $a _ { 0 } \neq 0$ alors $Q _ { 0 }$ est un polynôme constant non nul ; il vérifie deg $( Q _ { 0 } ) \ = \ 0 .$ Dans les deux cas, deg $( Q _ { 0 } ) ~ < ~ 1$ . Cela termine la démonstration de la propriété pour $k = 0$ puisqu'on a montré qu 'il existait $( Q _ { 0 } , R _ { 0 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que $A = B Q _ { 0 } + X R _ { 0 }$ et deg $( Q _ { 0 } ) < 1$ . Supposons maintenant (c'est notre hypothèse de récurrence) la propriété vraie à l'ordre k, c'est-à-dire supposons qu'il existe un couple $( Q _ { k } , R _ { k } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {k} + X ^ {k + 1} R _ {k}\tag{6}
$$

avec deg $( Q _ { k } ) \leqslant k ,$ et montrons qu'elle est vraie à l'ordre $k + 1 , \mathtt { c ^ { \prime } e s t - a - d i r e }$ montrons qu'il existe un couple $( Q _ { k + 1 } , R _ { k + 1 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {k + 1} + X ^ {k + 2} R _ {k + 1}
$$

avec deg $( Q _ { k + 1 } ) \leqslant k + 1$ . Appliquons sur le polynôme $R _ { k }$ un raisonnement identique à celui que nous avons utilisé pour $k = 0 .$ . Soit $R _ { k } = ( r _ { p } ) _ { p \in \mathbb { N } }$ · On définit le polynôme $\widehat { Q } = r _ { 0 } / b _ { 0 }$ . C 'est un polynôme constant qui est nul si $r _ { 0 } = 0 .$ . La valuation de $R _ { k } - B \hat { Q }$ est alors supérieure ou égale à 1 , ce qui montre l'existence d'un polynôme ${ \widehat { R } } \in \mathbb { K } [ X ]$ tel que $R _ { k } - B \widehat { Q } = X \widehat { R } _ { \ast }$ , autrement di tel que 

$$
R _ {k} = B \widehat {Q} + X \widehat {R}.
$$

En injectant cette égalité dans (6) (qui est l 'hypothèse de récurrence) , il vient : 

$$
A = B \left(Q _ {k} + X ^ {k + 1} \widehat {Q}\right) + X ^ {k + 2} \widehat {R}
$$

et on vérifie facilement la majoration suivante : 

$$
\deg \bigl (Q _ {k} + X ^ {k + 1} \widehat {Q} \bigr) \leqslant \max \Bigl \{\underbrace {\deg (Q _ {k})} _ {\leqslant k}, \underbrace {\deg (X ^ {k + 1})} _ {= k + 1} + \underbrace {\deg (\widehat {Q})} _ {= 0} \Bigr \} = k + 1
$$

où on a considéré uniquement le cas où le polynôme constant $\widehat { Q } = r _ { 0 } / b _ { 0 }$ était non nul (ce qui correspond à $r _ { 0 } \neq 0 )$ . Si $r _ { 0 } = 0$ alors on a deg $\left( Q _ { k } + X ^ { k + 1 } { \widehat { Q } } \right) =$ $\deg ( Q _ { k } ) \leqslant k < k + 1$ . On a donc, dans les deux cas , 

$$
\deg \left(Q _ {k} + X ^ {k + 1} \widehat {Q}\right) \leqslant k + 1.
$$

L a démonstration d e l a propriété à l'ordre $k + 1$ est alors terminée e n prenant $Q _ { k + 1 } = Q _ { k } + X ^ { k + 1 } { \widehat { Q } }$ et $\overset { \mathcal { \bar { \mathbf { \rho } } } } { R } _ { k + 1 } = \widehat { R }$ 

!: Pour montrer que le couple $( Q _ { k } , R _ { k } )$ est unique, on utilise un raisonnement par l'absurde. On suppose qu'il existe deux couples distincts de solutions, c'est-à-dire on suppose qu'il existe $( Q _ { k , 1 } , R _ { k , 1 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {k, 1} + X ^ {k + 1} R _ {k, 1}\tag{7}
$$

avec deg $( Q _ { k , 1 } ) \leqslant k ,$ , et qu'il existe $( Q _ { k , 2 } , R _ { k , 2 } ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
A = B Q _ {k, 2} + X ^ {k + 1} R _ {k, 2}\tag{8}
$$

avec deg $( Q _ { k , 2 } ) \leqslant k _ { \mathrm { : } }$ , et que $\left( Q _ { k , 1 } , R _ { k , 1 } \right) \neq \left( Q _ { k , 2 } , R _ { k , 2 } \right)$ . On considère seulement le cas où $Q _ { k , 1 } \neq Q _ { k , 2 }$ et $R _ { k , 1 } \neq R _ { k , 2 }$ · Les deux autres cas $Q _ { k , 1 } \ = \ Q _ { k , 2 }$ $R _ { k , 1 } \neq R _ { k , 2 }$ et $Q _ { k , 1 } \neq Q _ { k , 2 } , R _ { k , 1 } = R _ { k , 2 }$ sont immédiats. On considère donc que $Q _ { k , 1 } \neq Q _ { k , 2 }$ et $R _ { k , 1 } \neq R _ { k , 2 }$ · Par diférence de (7) et (8) , on obtient : 

$$
B (Q _ {k, 1} - Q _ {k, 2}) = X ^ {k + 1} (R _ {k, 2} - R _ {k, 1})
$$

$\mathbf { e t , \bar { \kappa } }$ compte tenu que val $( B ) = 0$ , cela implique que 

$$
\operatorname{val} \left(Q _ {k, 1} - Q _ {k, 2}\right) = k + 1 + \operatorname{val} \left(R _ {k, 2} - R _ {k, 1}\right).
$$

L'hypothèse $R _ { k , 2 } \neq R _ { k , 1 }$ impose alors que 

$$
\operatorname{val} \left(Q _ {k, 1} - Q _ {k, 2}\right) \geqslant k + 1.
$$

Par ailleurs , deg $( Q _ { k , 1 } ) \leqslant k < k + 1$ et deg $( Q _ { k , 2 } ) \leqslant k < k + 1$ . Par conséquent, deg $( Q _ { k , 1 } - Q _ { k , 2 } ) < k + 1$ , et donc (on utilise ici le fait que la valuation d 'un polynôme non nul est inférieure, au sens large, à son degré) : 

$$
\operatorname{val} \left(Q _ {k, 1} - Q _ {k, 2}\right) <   k + 1.
$$

Cette inégalité (stricte) est en parfaite contradiction avec l 'inégalité (large) val $( Q _ { k , 1 } - Q _ { k , 2 } ) \geqslant k + 1$ . La démonstration est terminée. D 

## Exemples

1. Soient $A = 4 + X ^ { 2 }$ et $B = 1 + X + X ^ { 2 }$ deux polynômes de JR [X] . Efectuons la division de A par B selon les puissances croissantes à l 'ordre 2. Nous utilisons la disposition suivante : 

$$
\begin{array}{c c} \overbrace {A = 4 + X ^ {2}} ^ {\text {Dividende}} & \left| \begin{array}{c} \overbrace {1 + X + X ^ {2}} ^ {\text {Diviseur}} = B \\ \hline \underbrace {4 - 4 X + X ^ {2}} _ {\text {Quotient à l'ordre 2}} = Q _ {2} \\ \hline \end{array} \right. \\ \hline - (4 + 4 X + 4 X ^ {2}) \\ \hline - 4 X - 3 X ^ {2} \\ - (- 4 X - 4 X ^ {2} - 4 X ^ {3}) \\ \hline X ^ {2} + 4 X ^ {3} \\ - (X ^ {2} + X ^ {3} + X ^ {4}) \\ \hline X ^ {3} R _ {2} = \underbrace {3 X ^ {3} - X ^ {4}} _ {\text {Reste}} \\ \end{array}
$$

Nous avons arrêté le processus car la valuation du reste $3 X ^ { 3 } { - } X ^ { 4 }$ est strictement supérieure à 2 et le degré du quotient est inférieur ou égal à 2 (rappelons qu'ici, 2 est l 'ordre de la division) . Ainsi, $A = B Q _ { 2 } + X ^ { 3 } R _ { 2 }$ avec $Q _ { 2 } = 4 - 4 X + X ^ { 2 }$ 2 $R _ { 2 } = 3 - X$ et deg $( Q _ { 2 } ) = 2 \quad$ . On a donc l'égalité : 

$$
4 + X ^ {2} = (1 + X + X ^ {2}) (4 - 4 X + X ^ {2}) + 3 X ^ {3} - X ^ {4}
$$

que l 'on peut vérifier en développant le terme de droite (ce qui est d'ailleurs recommandé) . 

2. Soient $A = X + X ^ { 4 }$ et $B = 1 + X$ deux polynômes de JR[X] . Efectuons la division de A par B selon les puissances croissantes aux ordres 1 , 2 , 3, 4, 5 . 

- À l'ordre $0 , Q _ { 0 } = 0 \operatorname { e t } X R _ { 0 } = X + X ^ { 4 }$ 

- Pour l'ordre $k \geqslant { \mathrm { v a l } } ( A )$ , on utilise la disposition suivante : 

$$
\begin{array}{c c} \frac {X + X ^ {4}}{- (X + X ^ {2})} & \left| \begin{array}{c} 1 + X \\ \hline X - X ^ {2} + X ^ {3} \end{array} \right. \\ \hline - X ^ {2} + X ^ {4} & \\ - (- X ^ {2} - X ^ {3}) & \\ \hline X ^ {3} + X ^ {4} & \\ - (X ^ {3} + X ^ {4}) & \\ \hline 0 & \end{array}
$$

On obtient ainsi : 

à l 'ordre 1 : $Q _ { 1 } = X$ et $X ^ { 2 } R _ { 1 } = - X ^ { 2 } + X ^ { 4 }$ 

· à l'ordre 2 : $Q _ { 2 } = X - X ^ { 2 }$ et $X ^ { 3 } R _ { 2 } = X ^ { 3 } + X ^ { 4 } ,$ 

· à l 'ordre 3 : Q = X - X2 + X3 et $X ^ { 4 } R _ { 3 } = 0$ 

On déduit : $Q _ { k } = X - X ^ { 2 } + X ^ { 3 }$ et $X ^ { k + 1 } R _ { k } = 0$ pour tout $k \geqslant 3$ 

Remarque Soient A, B deux polynômes de JK[X] . Soient $Q _ { k }$ l e quotient et $X ^ { k + 1 } R _ { k }$ le reste dans la division selon les puissances croissantes à l'ordre k de A par B . Si $k < \operatorname { v a l } ( A )$ alors $Q _ { k } = 0 _ { \mathbb { K } [ X ] }$ et $X ^ { k + 1 } R _ { k } = A$ . Par exemple, dans IR [X] , la division selon les puissances croissantes de $X ^ { 2 } + X ^ { 3 }$ par $1 + X - 2 X ^ { 2 }$ donne 

- à l'ordre $0 : Q _ { 0 } = 0$ et $X R _ { 0 } = X ^ { 2 } + X ^ { 3 }$ : 

$$
(X ^ {2} + X ^ {3}) = (1 + X - 2 X ^ {2}) \times 0 + X (X + X ^ {2}),
$$

- à l'ordre $1 : Q _ { 1 } = 0$ et $X ^ { 2 } R _ { 1 } = X ^ { 2 } + X ^ { 3 }$ 

$$
(X ^ {2} + X ^ {3}) = (1 + X - 2 X ^ {2}) \times 0 + X ^ {2} (1 + X),
$$

- à l 'ordre 2 : $Q _ { 2 } = X ^ { 2 }$ et $X ^ { 3 } R _ { 2 } = 2 X ^ { 4 }$ 

$$
(X ^ {2} + X ^ {3}) = (1 + X - 2 X ^ {2}) X ^ {2} + X ^ {3} 2 X
$$

car 

$$
\frac {\frac {X ^ {2} + X ^ {3}}{- (X ^ {2} + X ^ {3} - 2 X ^ {4})}}{2 X ^ {4}} \left\| \frac {1 + X - 2 X ^ {2}}{X ^ {2}} \right.
$$

Comme l'ont montré les exemples précédents, pour efectuer une division suivant les puissances croissantes de A par B à l 'ordre k avec $k \geqslant { \mathrm { v a l } } ( A )$ , il est impératif d 'écrire les deux polynômes A et B dans le sens des puissances croissantes ! 

## 6.4 Dérivation des polynômes

## 6.4.1 Définition d'un polynôme dérivé

DÉFINITION 6 . 1 2 Soit $P = a _ { 0 } + a _ { 1 } X + a _ { 2 } X ^ { 2 } + . . . + a _ { n } X ^ { n }$ un polynôme de JK [X] tel que deg $( P ) = n \geqslant 1$ . On appelle polynôme dérivé de P le polynôme de JK [X] , noté $P ^ { \prime }$ , défini par 

$$
P ^ {\prime} \stackrel {d é f.} {=} a _ {1} + 2 a _ {2} X + 3 a _ {3} X ^ {2} + \ldots + n a _ {n} X ^ {n - 1}.
$$

Si le polynôme P est de degré 0 alors le polynôme dérivée $P ^ { \prime }$ est $0 _ { \mathbb { K } [ X ] }$ 

Autrement dit , si $n \geqslant 1$ et $P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ alors 

$$
P ^ {\prime} \stackrel {d e f.} {=} \sum_ {k = 1} ^ {n} k a _ {k} X ^ {k - 1}.
$$

Ainsi , si deg $( P ) = n$ avec $n \geqslant 1$ alors deg $( P ^ { \prime } ) = n - 1$ . Par exemple, si $P = 3 + 2 X ^ { 3 } + 4 X ^ { 5 }$ alors $P ^ { \prime } = 6 X ^ { 2 } + 2 0 X ^ { 4 }$ 

## Lien avec la notion de dérivation en analyse

Plaçons-nous dans le cas particulier où $\mathbb { K } = \mathbb { R }$ Soient $P$ un polynôme de $\mathbb { R } [ X ]$ et $P ^ { \prime }$ son polynôme dérivé. Considérons maintenant les fonctions polynomiales $\widetilde P$ et ${ \widetilde { P ^ { \prime } } }$ associées , respectivement, à $P$ et à $P ^ { \prime }$ . On constate que $\widetilde { P ^ { \prime } } ( x )$ correspond à la dérivée de la fonction polynomiale $\widetilde P ( \boldsymbol { x } )$ , autrement dit , pour tout $x \in \mathbb { R }$ 

$$
\widetilde {P ^ {\prime}} (x) = \frac {\mathrm{d} \widetilde {P}}{\mathrm{d} x} (x).
$$

En efet, la dérivée de $x \longmapsto a _ { k } x ^ { k }$ étant $x \longmapsto k a _ { k } x ^ { k - 1 }$ , si ${ \widetilde P } ( x ) = \sum _ { k = 0 } ^ { n } a _ { k } x ^ { k } ,$ 

$$
\frac {\mathrm{d} \widetilde {P}}{\mathrm{d} x} (x) = \sum_ {k = 0} ^ {n} \frac {\mathrm{d}}{\mathrm{d} x} \left(a _ {k} x ^ {k}\right) = \sum_ {k = 1} ^ {n} k a _ {k} x ^ {k - 1} = \widetilde {P ^ {\prime}} (x).
$$

On a les propriétés suivantes . 

PROPOSITION 6.4 Soient $P , \ Q$ deux pôlyn{)mes de $\mathbb { K } [ X ]$ $\lambda \in \mathbb { K }$ On $a :$ (P + Q) ' = P' + Q' , (.> · P) ' = .> <sub>·</sub> P' , (PQ) ' = P' Q + PQ' . 

Démonstration Les deux premières propriétés sont aisées à démontrer. La démonstration de la troisième propriété s'efectue en deux temps. Commençons par montrer que la propriété est vraie pour les monômes. Soient $X ^ { h }$ et $X ^ { k }$ avec $\bar { ( \boldsymbol { h } , \boldsymbol { k } ) } \in \mathbb { N } ^ { 2 }$ . On a : $X ^ { \bar { h } } X ^ { k } = X ^ { h + k }$ , d'où $( X ^ { h } X ^ { k } ) ^ { \prime } = ( h + k ) X ^ { h + k - 1 }$ . D ' autre part, $( X ^ { h } ) ^ { \prime } = h X ^ { h - 1 }$ et $( X ^ { k } ) ^ { \prime } = k \dot { X } ^ { k - 1 }$ , d'où 

$$
(X ^ {h}) ^ {\prime} X ^ {k} + X ^ {h} (X ^ {k}) ^ {\prime} = (h X ^ {h - 1}) X ^ {k} + X ^ {h} (k X ^ {k - 1}) = (h + k) X ^ {h + k - 1}.
$$

Ainsi , $( X ^ { h } ) ^ { \prime } X ^ { k } + X ^ { h } ( X ^ { k } ) ^ { \prime } = ( X ^ { h } X ^ { k } ) ^ { \prime }$ . La troisième propriété est donc démon trée lorsque $P$ et $Q$ sont deux monômes. Considérons à présent $\textstyle P = \sum _ { h = 0 } ^ { n } a _ { h } X ^ { h }$ et $\begin{array} { r } { Q = \sum _ { k = 0 } ^ { m } b _ { k } X ^ { k } } \end{array}$ . On a : 

$$
\begin{array}{r c l} \left(\sum_ {h = 0} ^ {n} a _ {h} X ^ {h}\right) \left(\sum_ {k = 0} ^ {m} b _ {k} X ^ {k}\right) & = & \sum_ {h = 0} ^ {n} \Big [ a _ {h} X ^ {h} \Big (\sum_ {k = 0} ^ {m} b _ {k} X ^ {k} \Big) \Big ] \\ & = & \sum_ {h = 0} ^ {n} \Big [ \sum_ {k = 0} ^ {m} \Big (a _ {h} b _ {k} \big (X ^ {h} X ^ {k} \big) \Big) \Big ]. \end{array}
$$

Utilisant alors les deux premières propriétés, on en déduit : 

$$
(P Q) ^ {\prime} = \sum_ {h = 0} ^ {n} \left[ \sum_ {k = 0} ^ {m} \left(a _ {h} b _ {k} \left(X ^ {h} X ^ {k}\right) ^ {\prime}\right) \right].
$$

${ \mathrm { O r } } ,$ , on vient de montrer que $( X ^ { h } X ^ { k } ) ^ { \prime } = ( X ^ { h } ) ^ { \prime } X ^ { k } + X ^ { h } ( X ^ { k } ) ^ { \prime }$ . Ainsi, 

$$
\begin{array}{r l} (P Q) ^ {\prime} & = \sum_ {h = 0} ^ {n} \Bigl [ \sum_ {k = 0} ^ {m} \Bigl (a _ {h} b _ {k} \bigl ((X ^ {h}) ^ {\prime} X ^ {k} + X ^ {h} (X ^ {k}) ^ {\prime} \bigr) \Bigr) \Bigr ] \\ & = \sum_ {h = 0} ^ {n} \Bigl [ \sum_ {k = 0} ^ {m} \Bigl (a _ {h} b _ {k} \bigl ((X ^ {h}) ^ {\prime} X ^ {k} \bigr) \Bigr) \Bigr ] + \sum_ {h = 0} ^ {n} \Bigl [ \sum_ {k = 0} ^ {m} \Bigl (a _ {h} b _ {k} \bigl (X ^ {h} (X ^ {k}) ^ {\prime} \bigr) \Bigr) \Bigr ]. \end{array}
$$

On obtient ainsi : 

$$
(P Q) ^ {\prime} = \underbrace {\left(\sum_ {h = 0} ^ {n} a _ {h} (X ^ {h}) ^ {\prime}\right)} _ {= P ^ {\prime}} \underbrace {\left(\sum_ {k = 0} ^ {m} b _ {k} X ^ {k}\right)} _ {= Q} + \underbrace {\left(\sum_ {h = 0} ^ {n} a _ {h} X ^ {h}\right)} _ {= P} \underbrace {\left(\sum_ {k = 0} ^ {m} b _ {k} (X ^ {k}) ^ {\prime}\right)} _ {= Q ^ {\prime}},
$$

c'est-à-dire : $( P Q ) ^ { \prime } = P ^ { \prime } Q + P Q ^ { \prime }$ , <sub>ce</sub> <sub>qui</sub> <sub>termine</sub> <sub>la</sub> <sub>démonstration.</sub> 

Les deux premières propriétés de la proposition 6.4 s'énoncent comme suit : la dérivée de la somme de deux polynômes est égale à la somme de leurs dérivées et la dérivée du produit d'un polynôme par un scalaire est égale au produit de la dérivée de ce polynôme par ce même scalaire. En ce sens , on dit que l'opération de dérivation sur $\mathbb { K } [ X ]$ est linéaire ou encore que la dérivation est une application linéaire de $\mathbb { K } [ X ]$ dans $\mathbb { K } [ X ]$ 

## 6.4.2 Dérivées successives - formule de Taylor

DÉFINITION 6 . 1 3 Soit $P \in \mathbb { K } [ X ]$ . On définit par récurrence le <sub>polynôme</sub> <sub>dérivé</sub> <sub>d'ordre</sub> n <sub>du</sub> <sub>polynôme</sub> P, <sub>que</sub> <sub>l 'on</sub> <sub>note</sub> $P ^ { ( n ) }$ , <sub>comme</sub> <sub>suit :</sub> 

$$
\left\{ \begin{array}{l l} P ^ {(0)} = P \\ \forall k \in \{1, \ldots , n \} & P ^ {(k)} = \left(P ^ {(k - 1)}\right) ^ {\prime}. \end{array} \right.
$$

On a donc successivement $P ^ { ( 0 ) } = P , P ^ { ( 1 ) } = P ^ { \prime } , P ^ { ( 2 ) } = ( P ^ { \prime } ) ^ { \prime } , P ^ { ( 3 ) } = ( P ^ { \prime \prime } ) ^ { \prime }$ etc, et on note parfois $P ^ { ( 2 ) } = P ^ { \prime \prime } \mathrm { e t } P ^ { ( 3 ) } = P ^ { \prime \prime \prime }$ . <sub>On</sub> <sub>montre</sub> <sub>par</sub> <sub>récurrence</sub> <sub>sur</sub> l 'ordre de k (la rédaction est laissée en exercice) que, pour tout $k \in \mathbb { N } ,$ , pour tous $P , Q \in \mathbb { K } [ X ]$ et $\lambda \in \mathbb { K }$ 

$$
(P + Q) ^ {(k)} = P ^ {(k)} + Q ^ {(k)} \quad \text { et } \quad (\lambda \cdot P) ^ {(k)} = \lambda \cdot P ^ {(k)}
$$

et on dit que l'opération de dérivation à l'ordre k sur $\mathbb { K } [ X ]$ est linéaire. 

Étudions les dérivées successives du monôme $X ^ { k }$ . <sub>Soit</sub> $k \in \mathbb { N }$ . On vérifie : 

$$
\begin{array}{r c l} (X ^ {k}) ^ {(1)} & = & k X ^ {k - 1}, \\ (X ^ {k}) ^ {(2)} & = & k (k - 1) X ^ {k - 2}, \\ (X ^ {k}) ^ {(3)} & = & k (k - 1) (k - 2) X ^ {k - 3}, \\ & \vdots \\ (X ^ {k}) ^ {(h)} & = & k (k - 1) (k - 2) \ldots (k - h + 1) X ^ {k - h} \quad \mathrm{si} h \leqslant k. \end{array}
$$

On a donc, lorsque $h \leqslant k$ 

$$
(X ^ {k}) ^ {(h)} = \frac {k !}{(k - h) !} X ^ {k - h}.\tag{9}
$$

En particulier, en prenant $h = k$ 

$$
(X ^ {k}) ^ {(k)} = \underbrace {\left(k \times (k - 1) \times (k - 2) \times \ldots \times 2 \times 1\right)} _ {= k!} X ^ {0} = k!
$$

puisque $X ^ { 0 } = \mathbb { 1 } _ { \mathbb { K } [ X ] }$ · C'est un polynôme constant . Ses dérivées d'ordre supérieur strictement à sont donc nulles : $( X ^ { k } ) ^ { ( h ) } = 0$ pour tout entier h strictement supérieur à Considérons maintenant le polynôme $\textstyle P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ de degré n et déterminons ses dérivées successives. En dérivant terme à terme et en appliquant les résultats concernant les monômes, on obtient, pour $h \leqslant n$ 

$$
P ^ {(h)} = \sum_ {k = h} ^ {n} \left(k (k - 1) (k - 2) \dots (k - h + 1) a _ {k} X ^ {k - h}\right)\tag{10}
$$

et en particulier, en prenant $h = n$ 

$$
P ^ {(n)} = \underbrace {\left(n \times (n - 1) \times (n - 2) \times \ldots \times 2 \times 1\right)} _ {= n!} a _ {n} X ^ {0} = n! \times a _ {n}.
$$

C'est un polynôme constant. Ainsi, $P ^ { ( h ) } = 0$ pour tout entier h strictement supérieur à n. On en déduit le résultat suivant : 

PROPOSITION 6.5 (Formule de MacLaurin pour les polynômes) Soit $P = ( a _ { k } ) _ { k \in \mathbb { N } }$ <sub>un</sub> <sub>polynôme</sub> <sub>de</sub> JK[X] . <sub>Alors,</sub> <sub>pour</sub> <sub>tout</sub> $k \in \{ 0 , 1 , \ldots , n \}$ 

$$
a _ {k} = \frac {\widetilde {P ^ {(k)}} (0)}{k !}
$$

où $\widetilde { P ( k ) }$ désigne la fonction polynomiale associée à $P ^ { ( k ) }$ . <sub>En</sub> <sub>d 'autres</sub> <sub>termes,</sub> si P est un polynôme de degré n alors 

$$
P = \widetilde {P} (0) + \frac {\widetilde {P ^ {\prime}} (0)}{1 !} X + \frac {\widetilde {P ^ {\prime \prime}} (0)}{2 !} X ^ {2} + \ldots + \frac {\widetilde {P ^ {(n)}} (0)}{n !} X ^ {n}.
$$

Démonstration Soit $h \leqslant n$ . De ( 1 0) il vient , pour tout $x \in \mathbb { K } ,$ 

$$
\widetilde {P ^ {(h)}} (x) = \sum_ {k = h} ^ {n} \Bigl (k (k - 1) (k - 2) \dots (k - h + 1) a _ {k} x ^ {k - h} \Bigr).
$$

Isolons alors dans la somme le terme d'indice $k = h$ 

$$
\widetilde {P ^ {(h)}} (x) = h! \times a _ {h} + \sum_ {k = h + 1} ^ {n} \left(k (k - 1) (k - 2) \dots (k - h + 1) a _ {k} x ^ {k - h}\right).
$$

Ainsi, en choisissant $x = 0$ , on obtient : $\widetilde { P ^ { ( h ) } } ( 0 ) = h ! \times a _ { h }$ On vérifie de plus que $\widetilde P ( 0 ) = a _ { 0 }$ ce qui termine la démonstration. 0 

Plus généralement , on a la formule de Taylor pour les polynômes (on remarque qu'en prenant $c = 0 ,$ , on retrouve la formule de MacLaurin pour les polynômes) . 

THÉORÈME 6.3 (Formule de Taylor pour les polynômes)
Soient $c \in \mathbb{K}$ et $P$ un polynôme de $\mathbb{K}[X]$ tel que $\deg(P) = n$ . Alors, $P = \widetilde{P}(c) + \frac{\widetilde{P'}(c)}{1!}(X - c) + \frac{\widetilde{P''}(c)}{2!}(X - c)^2 + \ldots + \frac{\widetilde{P^{(n)}}(c)}{n!}(X - c)^n$ où, pour tout entier $k$ compris entre 0 et $n$ , $\widetilde{P^{(k)}}$ désigne la fonction polynomialie associée au polynôme $P^{(k)}$ . 

Démonstration Comme nous l'avons fait pour la démonstration de la troisième propriété de la proposition 6.4, nous commençons par montrer le résultat pour les monômes. Soit $X ^ { k }$ avec $k \in \mathbb { N } .$ Soit $c \in \mathbb { K }$ . On a : $X ^ { k } = ( X - c + c ) ^ { k }$ Ainsi, en utilisant la formule du binôme de Newton, on obtient : 

$$
X ^ {k} = \sum_ {\ell = 0} ^ {k} \frac {k !}{(k - \ell) ! \ell !} c ^ {k - \ell} (X - c) ^ {\ell} = \sum_ {\ell = 0} ^ {k} \frac {\widetilde {(X ^ {k}) ^ {(\ell)}} (c)}{\ell !} (X - c) ^ {\ell}
$$

car , pour tout $\ell \in \{ 0 , 1 , \ldots , k \}$ , on a (voir l 'équation (9) ) : 

$$
\widetilde {\left(X ^ {k}\right) ^ {(\ell)}} (c) = \frac {k !}{(k - \ell) !} c ^ {k - \ell}.
$$

Nous considérons à présent le polynôme $\textstyle P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ et nous notons $\widetilde { P }$ sa fonction polynomiale associée. D 'après ce qui précède, 

$$
P = \sum_ {k = 0} ^ {n} \left[ a _ {k} \sum_ {\ell = 0} ^ {k} \frac {\widetilde {(X ^ {k}) ^ {(\ell)}} (c)}{\ell !} (X - c) ^ {\ell} \right] = \sum_ {k = 0} ^ {n} \left[ a _ {k} \sum_ {\ell = 0} ^ {n} \frac {\widetilde {(X ^ {k}) ^ {(\ell)}} (c)}{\ell !} (X - c) ^ {\ell} \right]
$$

puisque $\widetilde { \left( X ^ { k } \right) ^ { \left( \ell \right) } } ( c ) = 0$ pour tout entier R strictement supérieur à k. Or 

$$
\begin{array}{r l} & {\sum_ {k = 0} ^ {n} \Big [ a _ {k} \sum_ {\ell = 0} ^ {n} \widetilde {\frac {(X ^ {k}) ^ {(\ell)}}{\ell !}} (c) (X - c) ^ {\ell} \Big ] = \sum_ {k = 0} ^ {n} \Big [ \sum_ {\ell = 0} ^ {n} a _ {k} \widetilde {\frac {(X ^ {k}) ^ {(\ell)}}{\ell !}} (c) (X - c) ^ {\ell} \Big ]} \\ & {= \sum_ {\ell = 0} ^ {n} \Big [ \sum_ {k = 0} ^ {n} a _ {k} \widetilde {\frac {(X ^ {k}) ^ {(\ell)}}{\ell !}} (c) (X - c) ^ {\ell} \Big ] = \sum_ {\ell = 0} ^ {n} \Big [ \Big (\sum_ {k = 0} ^ {n} a _ {k} \widetilde {(X ^ {k}) ^ {(\ell)}} (c) \Big) \frac {1}{\ell !} (X - c) ^ {\ell} \Big ]} \end{array}
$$

où on ${ \mathbf { a } } ,$ dans un premier temps, fait entrer le coeficient $a _ { k }$ dans la somme indicée par $\ell ,$ puis interverti les deux sommes , et enfin factorisé par $\begin{array} { r } { { \frac { 1 } { \ell ! } } ( X - c ) ^ { \ell } } \end{array}$ dans la deuxième somme (celle indicée par $k )$ . De plus , d'après la propriété de linéarité de la dérivation d 'ordre $\ell ,$ 

$$
\sum_ {k = 0} ^ {n} a _ {k} \big (X ^ {k} \big) ^ {(\ell)} = \Big (\sum_ {k = 0} ^ {n} a _ {k} X ^ {k} \Big) ^ {(\ell)} = P ^ {(\ell)}, \quad \mathrm {d^ {\prime} o\grave {u}}: \quad \sum_ {k = 0} ^ {n} a _ {k} \widetilde {\big (X ^ {k} \big) ^ {(\ell)}} (c) = \widetilde {P ^ {(\ell)}} (c).
$$

Finalement , on obtient : 

$$
P = \sum_ {\ell = 0} ^ {n} \Big [ \underbrace {\Big (\sum_ {k = 0} ^ {n} a _ {k} \widetilde {(X ^ {k}) ^ {(\ell)}} (c) \Big)} _ {= \widetilde {P ^ {(\ell)}} (c)} \frac {1}{\ell !} (X - c) ^ {\ell} \Big ] = \sum_ {\ell = 0} ^ {n} \frac {\widetilde {P ^ {(\ell)}} (c)}{\ell !} (X - c) ^ {\ell},
$$

ce qui termine la démonstration 

EXERCICE 3 Trouver un polynôme $P$ appartenant à $\mathbb { R } [ X ]$ tel que 

$$
\widetilde {P} (1) = 3, \quad \widetilde {P ^ {\prime}} (1) = 4, \quad \widetilde {P ^ {\prime \prime}} (1) = 5 \text {et} \widetilde {P ^ {(n)}} (1) = 0 \forall n \geqslant 3.
$$

## 6.5 Racines d'un polynôme

## 6.5.1 Définition d'une racine

DÉFINITION 6 . 14 Soit $P$ un polynôme de IK[X] . On dit que le scalaire a: de IK est une racine de $P$ si $\widetilde { P } ( \alpha ) = 0$ où $\widetilde { P }$ désigne la fonction polynomiale associée à P . 

Il est important de noter que les racines d'un polynôme appartiennent, par définition, au corps sur lequel le polynôme est défini. Ainsi, les racines d'un polynôme $P$ de IR[X] appartiennent nécessairement toutes à IR. Cependant , il arrive fréquemment que l'équation $\widetilde P ( \alpha ) = 0$ admette des solutions a: complexes. Dans ce cas-là, on dira encore que a: est une racine de $P$ mais en prenant garde de préciser clairement que cette racine appartient non pas à IR mais à C Par exemple, le polynôme $P = X ^ { 2 } + 1$ appartient à IR [X] et il n'admet aucune racine (sous-entendu dans IR) . On vérifie cependant que 

$$
\widetilde {P} (\mathrm{i}) = 0 \text {   avec   } \mathrm{i} \in \mathbb {C} \setminus \mathbb {R}.
$$

On dit alors que i est une racine de P dans C. Cette situation arrive aussi lorsque l'on manipule des polynômes à coeficients dans Q. Par exemple, le polynôme $P = X ^ { 2 } - 2$ appartient à $\mathbb { Q } [ X ]$ et il n'admet aucune racine (sousentendu dans Q) . En revanche, on vérifie que 

$$
\widetilde {P} (\sqrt {2}) = 0 \text {   avec   } \sqrt {2} \in \mathbb {R} \setminus \mathbb {Q}.
$$

On dit alors que $\sqrt { 2 }$ est une racine de P dans IR pour lever toute ambiguïté 

On appelle équation algébrique d'inconnue x sur OC une équation de la forme : 

$$
\widetilde {P} (x) = 0
$$

où $\widetilde P$ est la fonction polynomiale associée à un polynôme P de $\mathbb { K } [ X ]$ . D 'une manière générale, résoudre une équation sur OC, c'est trouver tous les éléments de OC qui vérifient cette équation. En particulier, résoudre l'équation algébrique $\tilde { P } ( x ) \overset { = } 0$ sur $\mathbb { K } ,$ c 'est trouver (toutes) les racines de P appartenant à K 

La proposition suivante donne une condition nécessaire et sufisante pour qu'un scalaire soit racine d'un polynôme. 

PROPOSITION 6 . 6 Soit P un polynôme de OC[X] . L 'élément a de OC est une racine de P si et seulement si, $X - \alpha$ divise P . 

Démonstration $\mathtt { E n }$ efectuant l a division euclidienne d e P par $X - \alpha ,$ on obtient l'existence et l'unicité de deux polynômes $Q$ et R de OC [X] tels que $P = ( X - \alpha ) Q + R$ avec deg $( R ) < 1$ . Le polynôme R est donc un polynôme constant ; il est donné par $R = \widetilde { P } ( \alpha )$ puisque $\widetilde { P } ( \alpha ) = \widetilde { R } ( \alpha )$ . Cela s 'obtient simplement en prenant $x = \alpha$ dans l'égalité $\widetilde { P } ( x ) = ( x - \alpha ) \widetilde { Q } ( x ) + \widetilde { R } ( x )$ valable pour tout x appartenant à OC. Il y a donc équivalence entre le fait que a soit une racine de P et le fait que $X - \alpha$ divise P. En efet , 

$$
\widetilde {P} (\alpha) = 0 \iff R = 0 \iff P = (X - \alpha) Q.
$$

L a démonstration est terminée. 

Exemple Le polynôme $P = 5 X ^ { 2 } - 2 5 X + 3 0$ de $\mathbb { R } [ X ]$ admet pour racine les deux réels 2 et 3 puisque $\widetilde P ( 2 ) = \widetilde P ( 3 ) = 0 .$ . Il est donc divisible à la fois par $X - 2$ et par $X - 3$ . On obtient alors la factorisation suivante : 

$$
P = 5 (X - 2) (X - 3).
$$

EXERCICE 4 Pour quelles valeurs de $n \in \mathbb { N }$ le polynôme $( X + 1 ) ^ { n } - X ^ { n } - 1$ est-il divisible par $X ^ { 2 } + X + 1 ?$ 

Il n'existe pas de méthode systématique pour déterminer les racines $\mathrm { \vec { d } } \mathrm { \tilde { u n } }$ polynôme de degré supérieur à 4. En revanche, il existe des types particuliers de polynômes dont on peut déterminer certaines racines (voire toutes) de manière algorithmique. C'est le cas des polynômes à coeficients entiers dont on peut déterminer toutes les racines rationnelles. 

## Racines rationnelles d'un polynôme à coeficients entiers

Soient $\textstyle P = \sum _ { k = 0 } ^ { n } a _ { k } X ^ { k }$ un polynôme à coeficients entiers $( a _ { k } \in \mathbb { Z }$ pour tout $k \in \{ 0 , 1 , \ldots , n \} )$ et $p , \ q$ deux entiers relatifs non nuls sans diviseur commun <sub>autre</sub> <sub>que</sub> 1 <sub>et</sub> - 1 <sub>dans</sub> <sub>Z.</sub> <sub>Nous</sub> <sub>allons</sub> <sub>démontrer</sub> <sub>le</sub> <sub>résultat</sub> <sub>suivant</sub> <sub>:</sub> <sub>une</sub> condition nécessaire (mais non sufisante) pour que le nombre rationnel $p / q$ soit racine de $P$ est que $p \ { \mathrm { d i v i s e } } ^ { ( 3 ) } \ a _ { 0 }$ et que $q$ divise $a _ { n }$ 

D 'après la définition, $p / q$ est racine de P si $\widetilde P ( p / q ) = 0 ,$ autrement dit si 

$$
a _ {0} + a _ {1} \frac {p}{q} + a _ {2} \frac {p ^ {2}}{q ^ {2}} + \ldots + a _ {n - 1} \frac {p ^ {n - 1}}{q ^ {n - 1}} + a _ {n} \frac {p ^ {n}}{q ^ {n}} = 0.
$$

En multipliant les deux membres de l'égalité par $q ^ { n }$ on obtient que si $p / q$ est racine de $P$ alors 

$$
a _ {0} q ^ {n} + a _ {1} p q ^ {n - 1} + a _ {2} p ^ {2} q ^ {n - 2} + \ldots + a _ {n - 1} p ^ {n - 1} q = - a _ {n} p ^ {n},\tag{11}
$$

c'est-à-dire : 

$$
\left(a _ {0} q ^ {n - 1} + a _ {1} p q ^ {n - 2} + a _ {2} p ^ {2} q ^ {n - 3} + \dots + a _ {n - 1} p ^ {n - 1}\right) q = - a _ {n} p ^ {n}.
$$

- Remarquons que $q$ divise le terme de gauche de l'égalité ; il divise donc nécessairement le terme de droite $- a _ { n } p ^ { n }$ . Comme $p$ et $q$ sont sans diviseur commun, il en va de même de $p ^ { n }$ <sub>et</sub> <sub>de</sub> q. Ainsi , puisque $q$ divise $- a _ { n } p ^ { n }$ , <sub>il</sub> divise obligatoirement $a _ { n }$ • <sub>On</sub> <sub>a</sub> <sub>donc</sub> <sub>établi</sub> <sub>que</sub> <sub>si</sub> $p / q$ est racine de $P$ alors q <sub>divise</sub> $a _ { n }$ dans $\mathbb { Z } .$ 

- Pour établir la seconde condition, il sufit de remarquer que l'égalité ( 1 1 ) peut $\mathbf { s } ^ { \prime }$ écrire : 

$$
- a _ {0} q ^ {n} = p \left(a _ {1} q ^ {n - 1} + a _ {2} p q ^ {n - 3} + \dots + a _ {n - 1} p ^ {n - 2} q + a _ {n} p ^ {n - 1}\right)
$$

et d'utiliser un raisonnement analogue à celui qui vient d'être fait. Puisque $p$ divise le terme de droite de l'égalité , il divise nécessairement le terme de gauche $- a _ { 0 } q ^ { n }$ • <sub>Comme</sub> $p$ <sub>et</sub> q <sub>sont</sub> <sub>sans</sub> <sub>diviseur</sub> <sub>commun,</sub> <sub>il</sub> <sub>en</sub> <sub>va</sub> <sub>de</sub> <sub>même</sub> de $p$ et de $q ^ { n }$ . Ainsi, puisque $p$ divise $- a _ { 0 } q ^ { n }$ , <sub>il</sub> <sub>divise</sub> <sub>obligatoirement</sub> $a _ { 0 }$ On a donc établi que si $p / q$ est racine de $P$ alors $p$ divise $a _ { 0 }$ dans $\mathbb { Z } .$ 

Voyons maintenant comment utiliser ce résultat pour déterminer les racines rationnelles du polynôme 

$$
P = 2 X ^ {3} - X ^ {2} - X - 3.
$$

Si P admet une racine $p / q$ appartenant à Q alors p devra nécessairement diviser (dans Z) $a _ { 0 } ~ = ~ - 3$ et q devra nécessairement diviser (dans Z) $a _ { 3 } \ = \ 2 .$ Les valeurs possibles pour p sont donc - 3 , - 1 , 1 , 3 et les valeurs possibles pour q sont - 2 , - 1 , 1 , 2 . Si P possède des racines dans Q, cela ne peut être que les nombres rationnels suivants : 

$$
- 3, - \frac {3}{2}, - 1, - \frac {1}{2}, \frac {1}{2}, 1, \frac {3}{2} \text {et} 3.
$$

On trouve : 

$$
P (- 3) = - 6 3, \quad P (- 3 / 2) = - 2 1 / 2, \quad P (- 1) = - 5, \quad P (- 1 / 2) = - 3,
$$

$$
P (3) = - 3 9, \quad P (3 / 2) = 0, \quad P (1) = - 3, \quad P (1 / 2) = - 7 / 2.
$$

On en déduit que le polynôme $P = 2 X ^ { 3 } - X ^ { 2 } - X - 3$ possède une unique racine dans Q qui est $3 / 2 .$ 

On prendra garde qu'un polynôme à coeficients entiers n'a pas nécessairement de racine dans Q (c'est le cas par exemple de $X ^ { 3 } + 2 )$ 

## 6.5.2 Multiplicité d'une racine

```txt
DÉFINITION 6.15 Soient P un polynôme de K[X] et α ∈ K.
✗ On dit que α est une racine de multiplicité h de P s'il existe un polynôme Q de K[X] tel que
P = (X - α)hQ et Q(α) ≠ 0.
L'entier naturel h s'appelle alors l'ordre de multiplicité (ou la multiplicité) de la racine α.
✗ Dans le cas particulier où h = 1, la racine est appelée racine simple de P et dans le cas où h > 1, la racine est appelée racine multiple de P. Si h = 2 alors α est une racine double, si h = 3 alors α est une racine triple. 
```

Exemple Le polynôme $P = X ^ { 5 } - X ^ { 3 } - X ^ { 2 } + 1$ de JR.[X] admet - 1 pour racine. On a en efet : 

$$
P = (X + 1) (\underbrace {X ^ {4} - X ^ {3} - X + 1} _ {= Q _ {1}}).
$$

Cette racine est simple car $\widetilde Q _ { 1 } ( - 1 ) \neq 0 .$ Il admet aussi 1 pour racine puisque 

$$
P = (X - 1) (\underbrace {X ^ {4} + X ^ {3} - X - 1} _ {= Q _ {2}}).
$$

Cette racine n'est pas simple car $\widetilde { Q } _ { 2 } ( 1 ) = 0$ . Elle est en revanche double car 

$$
P = (X - 1) ^ {2} (\underbrace {X ^ {3} + 2 X ^ {2} + 2 X + 1} _ {= Q _ {3}} \text {avec} \widetilde {Q} _ {3} (1) \neq 0.
$$

PROPOSITION 6.7 Soit $P \in \mathbb { K } [ X ]$ . Si les scalaires $\alpha _ { 1 } , \ldots , \alpha _ { m }$ de IK sont des racines distinctes de $P ,$ de multiplicités respectives $h _ { 1 } , \ldots , h _ { m }$ , alors il existe un polynôme $Q$ de $\mathbb { K } [ X ]$ tel que 

$$
P = \left[ \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}} \right] Q
$$

avec $\widetilde Q ( \alpha _ { i } ) \neq 0$ pour tout $i \in \{ 1 , \ldots , m \}$ 

Démonstration Elle s'efectue par récurrence sur le nombre m de racines distinctes considérées. La propriété est évidente pour $m = 1$ . Supposons la propriété vraie pour un entier $m \geqslant 1$ et montrons qu 'elle est alors vraie pour l'entier $m + 1$ . L'hypothèse de récurrence est la suivante : si $P$ est un polynôme admettant pour racines distinctes sur IK les éléments $\alpha _ { 1 } , \ldots , \alpha _ { m }$ de multiplicités respectives $h _ { 1 } , \ldots , h _ { m }$ , alors il existe un polynôme $\boldsymbol { T } \in \mathbb { K } [ \boldsymbol { X } ]$ tel que 

$$
P = \Big [ \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}} \Big ] T
$$

avec $\widetilde T ( \alpha _ { i } ) \neq 0$ pour tout $i \in \{ 1 , \ldots , m \}$ . Supposons que ce polynôme P admette aussi pour racine sur IK le scalaire $\alpha _ { m + 1 }$ de multiplicité $h _ { m + 1 }$ · Cela signifie qu'il existe un polynôme $P _ { m + 1 }$ de $\mathbb { K } [ X ]$ tel que 

$$
P = \left(X - \alpha_ {m + 1}\right) ^ {h _ {m + 1}} P _ {m + 1}
$$

avec $\widetilde { P } _ { m + 1 } \big ( \alpha _ { m + 1 } \big ) \ \ne \ 0 .$ . Ainsi , $( X \mathrm { ~ - ~ } \alpha _ { m + 1 } ) ^ { h _ { m + 1 } }$ divise P. D 'après la factorisation de P explicitée dans l'hypothèse de récurrence, on en déduit que $( X - \alpha _ { m + 1 } ) ^ { h _ { m + 1 } }$ divise $_ T$ puisqu'il ne divise aucun des polynômes $( X - \alpha _ { 1 } ) ^ { h _ { 1 } }$ $\ldots , ( X - \alpha _ { m } ) ^ { h _ { m } }$ . Par conséquent , il existe un polynôme $Q$ de $\mathbb { K } [ X ]$ tel que 

$$
T = \left(X - \alpha_ {m + 1}\right) ^ {h _ {m + 1}} Q.
$$

En combinant ce dernier résultat avec l'hypothèse d e récurrence, o n aboutit à la nouvelle factorisation de P : 

$$
P = \left[ \prod_ {k = 1} ^ {m + 1} (X - \alpha_ {k}) ^ {h _ {k}} \right] Q.
$$

Il reste maintenant à vérifier que $\widetilde Q ( \boldsymbol { \alpha } _ { i } ) \neq 0$ pour tout $i \in \{ 1 , \ldots , m + 1 \}$ Commençons par considérer les scalaires $\alpha _ { 1 } , \ldots , \alpha _ { m }$ . Pour tout entier i compris entre 1 et m, $\mathcal { \tilde { T } } ( \alpha _ { i } ) \neq 0$ (d'après notre hypothèse de récurrence) et 

$$
\widetilde {T} (\alpha_ {i}) = \left(\alpha_ {i} - \alpha_ {m + 1}\right) ^ {h _ {m + 1}} \widetilde {Q} (\alpha_ {i}).
$$

On en déduit alors que $\widetilde Q ( \boldsymbol { \alpha } _ { i } ) \neq 0$ pour tout $i \in \{ 1 , 2 , . . . , m \}$ puisque les scalaires $\alpha _ { 1 } , \ldots , \alpha _ { m } , \alpha _ { m + 1 }$ sont tous distincts . Intéressons-nous maintenant à $\alpha _ { m + 1 }$ <sub>·</sub> Remarquons que $P _ { m + 1 }$ se factorise sous la forme 

$$
P _ {m + 1} = \left[ \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}} \right] Q.
$$

$\mathrm { O r } , \ \widetilde { P } _ { m + 1 } ( \alpha _ { m + 1 } ) \ \ne \ 0 .$ On en déduit que $\widetilde Q ( \alpha _ { m + 1 } ) \neq 0 .$ , ce qui termine la démonstration. D 

Exemple Reprenons l'exemple du polynôme $P = X ^ { 5 } - X ^ { 3 } - X ^ { 2 } + 1$ de IR [X] . Ce polynôme admet - 1 pour racine simple et 1 pour racine double. On a : 

$$
P = (X + 1) (X - 1) ^ {2} (\underbrace {X ^ {2} + X + 1} _ {= Q}) \quad \text { avec } \quad \widetilde {Q} (- 1) \neq 0 \quad \text { et } \quad \widetilde {Q} (1) \neq 0.
$$

Remarque Si $P = \Big [ \prod _ { k = 1 } ^ { m } ( X - \alpha _ { k } ) ^ { h _ { k } } \Big ] Q$ alors, en passant aux degrés, 

$$
\deg (P) = h _ {1} + h _ {2} + \dots + h _ {m} + \deg (Q).
$$

Ainsi, la somme des multiplicités des racines distinctes d 'un polynôme est inférieure ou égale au degré de ce dernier : $h _ { 1 } + h _ { 2 } + \ldots + h _ { m } \leqslant \deg \left( P \right)$ . Par conséquent : 

- tout polynôme P de OC[X] de degré $n \geqslant 1$ possède au plus n racines distinctes ; 

- tout polynôme P de OC[X] de çlegré n possédant $n + 1$ racines distinctes est nécessairement nul. 

## 6.5.3 Multiplicité d'une racine et polynômes dérivés

Commençons par le lemme suivant. 

LEMME 6 . 1 Soit $P$ un polynôme de OC[X] . Si a est une racine de multiplicité $h > 1$ de P alors a est une racine de multiplicité $h - 1$ de $P ^ { \prime }$ 

Démonstration Par définition, le scalaire a de ][( est une racine de multiplicité $h > 1$ du polynôme P s'il existe un polynôme $Q _ { 1 }$ de $\mathbb { K } [ X ]$ tel que $P = ( X - \alpha ) ^ { h } Q _ { 1 }$ et $\widetilde { Q _ { 1 } } ( \alpha ) \neq 0 .$ En dérivant, on obtient : 

$$
P ^ {\prime} = h (X - \alpha) ^ {h - 1} Q _ {1} + (X - \alpha) ^ {h} Q _ {1} ^ {\prime}.
$$

Posons $Q _ { 2 } = h Q _ { 1 } + ( X - \alpha ) Q _ { 1 } ^ { \prime }$ . On a ainsi : $P ^ { \prime } = ( X - \alpha ) ^ { h - 1 } Q _ { 2 }$ et on vérifie que $\widetilde { Q _ { 2 } } ( \alpha ) = h \widetilde { Q _ { 1 } } ( \alpha ) \neq 0$ car $\widetilde { Q _ { 1 } } ( \alpha ) \neq 0 .$ . On a ainsi exhibé un polynôme de $\mathbb { K } [ X ]$ , à savoir $Q _ { 2 }$ , tel que $P ^ { \prime } = ( X - \alpha ) ^ { h - 1 } Q _ { 2 }$ avec $\widetilde { Q _ { 2 } } ( \alpha ) \neq 0$ , montrant ainsi que a est une racine de $P ^ { \prime }$ de multiplicité $h - 1$ D 

La proposition suivante donne une condition nécessaire et sufisante pour qu 'un scalaire soit une racine de multiplicité h d 'un polynôme. 

PROPOSITION 6.8 Soit P un polynôme de $\mathbb { K } [ X ]$ . Le scalaire a de ][( est une racine de multiplicité h de P si et seulement si, 

$$
\left\{ \begin{array}{l l} \forall k \in \{0, \ldots , h - 1 \} & \widetilde {P ^ {(k)}} (\alpha) = 0 \\ \widetilde {P ^ {(h)}} (\alpha) \neq 0 \end{array} \right.
$$

Démonstration Elle s'efectue en deux étapes (implication et réciproque) . 

('." Commençons par montrer l 'implication. Soit a une racine de P de multiplicité h. Supposons dans un premier temps $h > 1$ . D 'après le lemme 6 . 1 , a est alors une racine de $P ^ { \prime }$ de multiplicité $h - 1$ . En réitérant le raisonnement , on obtient que a est une racine de $P ^ { \prime \prime }$ de multiplicité $h - 2 ,$ puis que a est une racine de $P ^ { ( 3 ) }$ de multiplicité $h - 3 ,$ , et ainsi de suite. On obtient finalement que a est une racine simple de $P ^ { ( h - 1 ) }$ , ce qui signifie qu'il existe un polynôme $Q$ de OC[X] tel que $P ^ { ( h - 1 ) } = ( X - \alpha ) \bar { Q }$ avec $\tilde { Q } ( \alpha ) \neq 0 . \ \mathrm { { D ^ { \prime } o \bar { u } } }$ , en dérivant , 

$$
P ^ {(h)} = (X - \alpha) Q ^ {\prime} + Q
$$

et on a $\widetilde { P ^ { ( h ) } } ( \alpha ) = \widetilde { Q } ( \alpha ) \neq 0$ . Supposons à présent $h = 1$ . Le scalaire $\alpha \in \mathbb { K }$ est une racine simple de P. Cela signifie qu'il existe $Q \in \mathbb { K } [ X ]$ tel que $P = ( X { - } \alpha ) Q$ et $\widetilde { Q } ( \alpha ) \neq 0 . \ \mathrm { { D ^ { \prime } o \dot { u } } }$ , e n dérivant , $P ^ { \prime } = ( X - \alpha ) Q ^ { \prime } + Q$ e t $\widetilde { P ^ { \prime } } ( \alpha ) = \widetilde { Q } ( \alpha ) \neq 0$ . On a donc $\widetilde P ( \alpha ) = 0$ e t $\widetilde { P ^ { \prime } } ( \alpha ) \neq 0$ . Finalement, on a vérifié que si a est une racine de multiplicité $h \geqslant 1$ de P alors $\widetilde { P ^ { ( k ) } } ( \alpha ) = 0$ pour tout $k \in \{ 0 , \ldots , h - 1 \}$ et $\widetilde { P ^ { ( h ) } } ( \alpha ) = \widetilde { Q } ( \alpha ) \neq 0$ 

['." Pour montrer la réciproque, on utilise la formule de Taylor pour les polynômes . Soit P un polynôme de OC [X] de degré n. Soit $1 \leqslant h \leqslant n$ . On suppose d'une part que a est racine de $P , \ldots , P ^ { ( h - 1 ) }$ , et d'autre part que $\overset { \cdot } { P ^ { ( h ) } } ( \alpha ) \neq 0$ O n a alors : 

$$
P = \frac {\widetilde {P ^ {(h)}} (\alpha)}{h !} (X - \alpha) ^ {h} + \frac {\widetilde {P ^ {(h + 1)}} (\alpha)}{(h + 1) !} (X - \alpha) ^ {h + 1} + \dots + \frac {\widetilde {P ^ {(n)}} (\alpha)}{n !} (X - \alpha) ^ {n}.
$$

Factorisons par $( X - \alpha ) ^ { h }$ . On obtient : 

$$
P = (X - \alpha) ^ {h} \left[ \frac {\widetilde {P ^ {(h)}} (\alpha)}{h !} + \frac {\widetilde {P ^ {(h + 1)}} (\alpha)}{(h + 1) !} (X - \alpha) + \dots + \frac {\widetilde {P ^ {(n)}} (\alpha)}{n !} (X - \alpha) ^ {n - h} \right].
$$

En notant $Q$ le polynôme entre crochets, on a obtenu que $P = ( X - \alpha ) ^ { h } Q$ avec ${ \widetilde { Q } } ( \alpha ) = { \widetilde { P ^ { ( h ) } } } ( \alpha ) / h !$ , et le scalaire $\widetilde Q ( \alpha )$ est non nul puisque, par hypothèse, ${ \cal P } ^ { ( \bar { h } ) } ( \alpha ) \neq 0 .$ . On a ainsi montré que a était une racine de multiplicité h de P. D 

Exemple Considérons le polynôme $P = X ^ { 3 } - 3 X + 2 \in \mathbb { R } [ X ]$ . On a : 

$$
P ^ {\prime} = 3 X ^ {2} - 3 \quad \mathrm{et} \quad P ^ {\prime \prime} = 6 X.
$$

Ainsi, $P$ admet 1 pour racine double car $\widetilde P ( 1 ) = \widetilde P ^ { \prime } ( 1 ) = 0 \mathrm { ~ e t ~ } \widetilde P ^ { \prime \prime } ( 1 ) = 6 \neq 0 .$ 

## 6.5.4 Relations entre coeficients et racines d'un polynôme

Considérons un polynôme P de degré 2 à coeficients réels, $P = a _ { 2 } X ^ { 2 } + a _ { 1 } X + a _ { 0 }$ avec $a _ { 0 } , a _ { 1 } , a _ { 2 }$ dans IR et $a _ { 2 }$ non nul . Un résultat fait cas de relations entre la somme, le produit des deux racines (si elles existent) $\alpha _ { 1 }$ et $\alpha _ { 2 }$ de $P$ dans IR, avec ses coeficients $a _ { 2 } , a _ { 1 } , a _ { 0 }$ . Quelles sont-elles ? Pour les retrouver, il sufi de développer le terme de droite dans l'égalité 

$$
a _ {2} X ^ {2} + a _ {1} X + a _ {0} = a _ {2} \left(X - \alpha_ {1}\right) \left(X - \alpha_ {2}\right).
$$

Après identification, on obtient les deux formules classiques (dites formules de Viète, du nom du mathématicien français François Viète) 

$$
\alpha_ {1} + \alpha_ {2} = - \frac {a _ {1}}{a _ {2}} \quad \text { et } \quad \alpha_ {1} \alpha_ {2} = \frac {a _ {0}}{a _ {2}}.
$$

Remarquons que les deux racines $\alpha _ { 1 }$ et $\alpha _ { 2 }$ ne sont pas nécessairement distinctes . Par exemple, le trinôme $P = 2 X ^ { 2 } - 1 2 X + 1 8 \mathrm { d e } \mathbb { R } [ X ]$ admet pour unique racine le réel 3. Cette racine est double. Les deux racines $\alpha _ { 1 }$ et $\alpha _ { 2 }$ sont confondues $( \alpha _ { 1 } = \alpha _ { 2 } = 3 )$ et elles vérifient les deux formules de Viète : 

$$
\alpha_ {1} + \alpha_ {2} = 3 + 3 = - \frac {(- 1 2)}{2} \quad \text { et } \quad \alpha_ {1} \alpha_ {2} = 3 \times 3 = \frac {1 8}{2}.
$$

VIÈTE, François ( 1 540, Fontenay-le-Comte - 1603, Paris) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/370050c12ea7d8df199d03441a3fe570d51aa512868dc617f04917e64051bed7.jpg)


Juriste et conseiller auprès du Parlement de Bretagne (à Rennes) puis de Tours, Viète introduit les notations littérales utilisant des voyelles pour les inconnues et des consonnes pour les quantités connues. On lui doit aussi des travaux en trigonométrie, entre autres les expressions de cos(nx) et sin(nx) comme fonctions polynomiales de cos(x) et sin (x) obtenues par des constructions géométriques. 

Durant la guerre contre l'Espagne, il ofrit ses services à Henri IV, Roi de France et de Navarre, en décodant les messages (en écriture chifrée) qui étaient interceptés. 

Il est possible de généraliser les formules de Viète au cas de polynômes appartenant à JK [X] avec lK non nécessairement égal à IR, et de degré $n \geqslant 1$ . Pour cela, commençons par la définition d'un polynôme scindé. 

DÉFINITION 6 . 1 6 Un polynôme P de $\mathbb { K } [ X ]$ et de degré n est dit scindé sur JK (ou scindable sur JK) s 'il existe un scalaire /3 de JK, /3 non nul, et n scalaires $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { n }$ non nécessairement distincts deux à deux appartenant à lK tels que 

$$
P = \beta \prod_ {k = 1} ^ {n} \left(X - \alpha_ {k}\right).
$$

Il est évident que la notion de polynôme scindé dépend étroitement du corps lK considéré, comme on peut le vérifier avec les deux exemples suivants. Le polynôme $P = X ^ { 2 } - 2 ,$ , qui peut être considéré comme un polynôme de $\mathbb { Q } [ X ]$ , IR [X] ou C [X] , n 'est pas scindé sur $\mathbb { Q } .$ Il l 'est en revanche sur IR et sur $\mathbb { C }$ car 

$$
P = (X - \sqrt {2}) (X + \sqrt {2}).
$$

Le polynôme $P = 2 X ^ { 2 } + 2$ , qui appartient aussi à $\mathbb { Q } [ X ] , \mathbb { R } [ X ]$ ou $\mathbb { C } [ X ]$ , n 'est scindé ni sur $\mathbb { Q } ,$ ni sur R Il est en revanche scindé sur (['. car 

$$
P = 2 (X - \mathrm{i}) (X + \mathrm{i})
$$

avec $\mathbf { i } ^ { 2 } = - 1 \in \mathbb { C } \setminus \mathbb { R }$ 

Lorsqu 'un polynôme de degré n est scindé, il existe des relations entre ses coefficients et ses n racines distinctes ou confondues. $\textup { \ r { A } }$ titre d'exemple, intéressonsnous au cas $n = 3 .$ . Soient $P = a _ { 3 } X ^ { 3 } + a _ { 2 } X ^ { 2 } + a _ { 1 } X + a _ { 0 }$ un polynôme scindé de JK[X] avec $a _ { 3 } \neq 0$ . Notons $\alpha _ { 1 } , \alpha _ { 2 }$ , a3 ses racines (distinctes ou confondues) dans JK. Alors, en développant le terme de droite dans l'égalité 

$$
a _ {3} X ^ {3} + a _ {2} X ^ {2} + a _ {1} X + a _ {0} = a _ {3} \left(X - \alpha_ {1}\right) \left(X - \alpha_ {2}\right) \left(X - \alpha_ {3}\right),
$$

et après identification , on obtient facilement les trois relations suivantes 

$$
\left\{ \begin{array}{l} \alpha_ {1} + \alpha_ {2} + \alpha_ {3} = - \frac {a _ {2}}{a _ {3}}, \\ \alpha_ {1} \alpha_ {2} + \alpha_ {1} \alpha_ {3} + \alpha_ {2} \alpha_ {3} = \frac {a _ {1}}{a _ {3}}, \\ \alpha_ {1} \alpha_ {2} \alpha_ {3} = - \frac {a _ {0}}{a _ {3}}. \end{array} \right.
$$

Considérons par exemple le polynôme $P = 2 X ^ { 3 } - 1 0 X ^ { 2 } + 1 6 X - 8$ de IR [X] . Il admet pour racines les scalaires 2 (racine double) et 1 (racine simple) puisque $\widetilde P ( 1 ) = \widetilde P ( 2 ) = \widetilde P ^ { \prime } ( 2 ) = 0 , \widetilde P ^ { \prime } ( 1 ) \neq 0$ et $\widetilde { P } ^ { \prime \prime } ( 2 ) \neq 0 .$ Parmi les trois racines $\alpha _ { 1 }$ $\alpha _ { 2 }$ et $\alpha _ { 3 }$ , deux sont confondues $( \alpha _ { 1 } = \alpha _ { 2 } = 2 \cot \alpha _ { 3 } = 1 )$ et on a : 

$$
\left\{ \begin{array}{l} \alpha_ {1} + \alpha_ {2} + \alpha_ {3} = 2 + 2 + 1 = - \frac {(- 1 0)}{2}, \\ \alpha_ {1} \alpha_ {2} + \alpha_ {1} \alpha_ {3} + \alpha_ {2} \alpha_ {3} = (2 \times 2) + (2 \times 1) + (2 \times 1) = \frac {1 6}{2}, \\ \alpha_ {1} \alpha_ {2} \alpha_ {3} = 2 \times 2 \times 1 = - \frac {(- 8)}{2}. \end{array} \right.
$$

Plus généralement, considérons maintenant un polynôme P de $\mathbb { K } [ X ]$ , non nul, de degré n et scindé sur JK, $P = a _ { 0 } + a _ { 1 } X + \ldots + a _ { n } X ^ { n }$ avec $a _ { 0 } , a _ { 1 } , \ldots , a _ { n }$ dans lK et $a _ { n } \neq 0 .$ . Désignons par $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { n }$ ses racines (distinctes ou confondues) sur JK. Il y a n formules reliant les coeficients et les racines de P Elles s'obtiennent en développant $P = a _ { n } ( X - \alpha _ { 1 } ) ( X - \alpha _ { 2 } ) \dots ( X - \alpha _ { n } )$ e t en identifiant les coeficients de même degré. Elles s'écrivent : 

$$
\forall k \in \{1, 2, \dots , n \} \sum_ {1 \leqslant i _ {1} <   i _ {2} <   \dots <   i _ {k} \leqslant n} \alpha_ {i _ {1}} \alpha_ {i _ {2}} \dots \alpha_ {i _ {k}} = (- 1) ^ {k} \frac {a _ {n - k}}{a _ {n}}.
$$

Chacune d'elles fait apparaître une somme à indice multiple correspondant à la somme des produits de k racines parmi les n racines de P. Cette somme contient donc autant de termes que de parties à k éléments que l'on peut constituer (sans ordre ni remise) à partir d'un ensemble à n éléments . Elle comporte ainsi $\binom { n } { k }$ termes et chacun des termes est constitué d'un produit de k racines . En particulier , la première relation (celle correspondant ${ \dot { \mathsf { a } } } \ k = 1 )$ donne l'expression de la somme des racines , et la dernière relation (celle correspondant à $k = n )$ donne l'expression du produit des racines . Elles s 'écrivent : 

$$
\sum_ {i = 1} ^ {n} \alpha_ {i} = - \frac {a _ {n - 1}}{a _ {n}} \quad \text { et } \quad \prod_ {i = 1} ^ {n} \alpha_ {i} = (- 1) ^ {n} \frac {a _ {0}}{a _ {n}}.
$$

Considérons par exemple le polynôme $P = a _ { 0 } + a _ { 1 } X + a _ { 2 } X ^ { 2 } + a _ { 3 } X ^ { 3 } + a _ { 4 } X ^ { 4 }$ de $\mathbb { K } [ X ]$ avec $a _ { 4 } \neq 0 .$ Supposons P scindé sur lK. Alors, si a:1 , a:2 , a:3 , a: désignent les racines (distinctes ou confondues) de P sur $\mathbb { K } ,$ on a les quatre relations suivantes : 

$$
\left\{ \begin{array}{l} \sum_ {1 \leqslant i _ {1} \leqslant 4} \alpha_ {i _ {1}} = \alpha_ {1} + \alpha_ {2} + \alpha_ {3} + \alpha_ {4} = - \frac {a _ {3}}{a _ {4}}, \\ \sum_ {1 \leqslant i _ {1} <   i _ {2} \leqslant 4} \alpha_ {i _ {1}} \alpha_ {i _ {2}} = \alpha_ {1} \alpha_ {2} + \alpha_ {1} \alpha_ {3} + \alpha_ {1} \alpha_ {4} + \alpha_ {2} \alpha_ {3} + \alpha_ {2} \alpha_ {4} + \alpha_ {3} \alpha_ {4} = \frac {a _ {2}}{a _ {4}}, \\ \sum_ {1 \leqslant i _ {1} <   i _ {2} <   i _ {3} \leqslant 4} \alpha_ {i _ {1}} \alpha_ {i _ {2}} \alpha_ {i _ {3}} = \alpha_ {1} \alpha_ {2} \alpha_ {3} + \alpha_ {1} \alpha_ {2} \alpha_ {4} + \alpha_ {1} \alpha_ {3} \alpha_ {4} + \alpha_ {2} \alpha_ {3} \alpha_ {4} = - \frac {a _ {1}}{a _ {4}}, \\ \sum_ {1 \leqslant i _ {1} <   i _ {2} <   i _ {3} <   i _ {4} \leqslant 4} \alpha_ {i _ {1}} \alpha_ {i _ {2}} \alpha_ {i _ {3}} \alpha_ {i _ {4}} = \alpha_ {1} \alpha_ {2} \alpha_ {3} \alpha_ {4} = \frac {a _ {0}}{a _ {4}}. \end{array} \right.
$$

EXERCICE 5 Déterminer le nombre complexe À pour que l'équation al gébrique 

$$
x ^ {3} + 2 x ^ {2} + 3 x + \lambda = 0
$$

ait deux de ses racines dont le produit vaut 2 . 

## 6.6 Étude des polynômes de $\mathbb { C } [ X ]$ et de JR.[X]

Dans la pratique, les calculs s'efectuent généralement en considérant comme corps de référence le corps des nombres complexes ou celui des nombres réels 

Nous portons ainsi une attention particulière aux polynômes à coeficients complexes dans un premier temps, et aux polynômes à coeficients réels dans un second temps . 

## 6.6.l Polynômes de C [X]

Le théorème suivant que les anglo-saxons appellent théorème fondamental de l'algèbre est aussi appelé théorème de d'Alembert-Gauss , du nom du mathématicien français Jean Le Rond d'Alembert (il fut le premier à l'avoir énoncé sous une forme complète ; il en donna une démonstration peu convaincante) et du mathématicien allemand Karl Friedrich Gauss (il le démontra en 1 799) . Citons aussi l 'ingénieur français Albert Girard ( 1 595- 1632) qui avait déjà énoncé ce théorème dès 1629, sans pourtant réussir à le démontrer . 

THÉORÈME 6.4 (de d'Alembert-Gauss) 

Tout polynôme de C [X] de degré $n \geqslant 1$ admet au moins une racine dans <C . 

## Démonstration Admise.

## D 'ALEMBERT, Jean Le Rond ( 1 717, Paris - 1 783, Paris) .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/793a89394fbbbffcb7338c510669fc826182de6cc42c2c79c67ffcd535e1c665.jpg)


Philosophe, ami de Diderot (avec qui il co-dirigea !'Encyclo pédie) et de Voltaire, d'Alembert fut l'un des mathématiciens et physiciens les plus renommés du xvrn• siècle. Il entra à 24 ans à l'Académie des Sciences comme adjoint astronome, puis, 13 ans plus tard, à l'Académie française. Son œuvre est considérable. Nous lui devons une théorie mathématique des cordes vibrantes. Son existence avait pourtant mal commen cée puisque, nouveau-né, il avait été recueilli sur les marches de la chapelle Saint-Jean-Le-Rond, attenant à la tour nord de Notre-Dame, d'où le nom qui lui fut donné 

Il résulte du théorème de d'Alembert-Gauss que 

- tout polynôme de C [X] de degré $n \geqslant 1$ possède n racines (comptées avec leurs multiplicités) dans <C. Un polynôme de C [X] de degré n possède ainsi n racines distinctes ou confondues dans <C ; 

- les seuls polynômes irréductibles dans C [X] sont les polynômes de degré 1 ; 

- tout polynôme non nul de $\mathbb { C } [ X ]$ est scindé sur $\mathbb { C }$ ; 

On dit que le corps <C des nombres complexes est a.Jgébriquement clos 

Si on note $\alpha _ { 1 } , \ldots , \alpha _ { m }$ les m racines distinctes de multiplicités respectives $h _ { 1 } , \ldots , h _ { m }$ , du polynôme $P = a _ { 0 } + a _ { 1 } X + \ldots + a _ { n } X ^ { n }$ avec $a _ { n } \neq 0 ;$ , alors 

$$
m \leqslant n \quad \text { et } \quad h _ {1} + \ldots + h _ {m} = n.
$$

Le polynôme P se factorise alors sous la forme suivante : 

$$
P = a _ {n} \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}}.
$$

Il est à noter la présence du coeficient $a _ { n }$ (nécessairement non nul puisque $\deg ( P ) = n )$ dans cette factorisation. On dit que l'on a efectué la décomposition de P en produit de polynômes irréductibles dans C [X] . 

Exemple Les racines du polynôme unitaire $P = X ^ { 5 } - X ^ { 3 } - X ^ { 2 } + 1$ de $\mathbb { C } [ X ]$ (qui est de degré 5) sont - 1 (racine simple) , j (racine simple) , J (racine simple) et 1 (racine double) . Sa factorisation en produit de polynômes irréductibles dans C [X] s 'écrit : 

$$
P = (X + 1) (X - 1) ^ {2} (X - \mathrm{j}) (X - \bar {\mathrm{j}}).
$$

## EXERCICE 6

1 - Déterminer les racines deuxièmes de $8 + 6 \mathrm { i }$ , puis résoudre dans C 

$$
(\mathbf {E} _ {1}) \quad \mathrm{i} z ^ {2} - (1 + \mathrm{i}) z + 2 \mathrm{i} - 1 = 0.
$$

2 - On considère dans C l'équation 

$$
(\mathrm{E} _ {2}) \quad \mathrm{i} z ^ {3} + (2 \mathrm{i} - 1) z ^ {2} - (\mathrm{i} + 4) z + 3 (2 \mathrm{i} - 1) = 0.
$$

a) Montrer que si cette équation admet une solution réelle r alors cette solution vérifie le système suivant : 

$$
\left\{ \begin{array}{l} r ^ {2} + 4 r + 3 = 0 \\ r ^ {3} + 2 r ^ {2} - r + 6 = 0 \end{array} \right..\tag{S}
$$

b) Indiquer si l 'équation (E ) admet des solutions réelles 

c) Combien l'équation $\left( \mathbf { E } _ { 2 } \right)$ admet-elle de solutions ? Trouver toutes les solutions de l 'équation $\left( \mathbf { E } _ { 2 } \right)$ 

## 6.6.2 Polynômes de JR([X]

Puisque JR( est inclus, via l 'injection canonique, dans C (voir page 23) , tout polynôme de JR([X] peut s'interpréter comme un polynôme de $\mathbb { C } [ X ]$ et on peut lui appliquer le théorème de d'Alembert-Gauss. Ainsi, tout polynôme de JR([X] de degré n possède n racines (distinctes ou confondues) dans C. 

Remarquons que si $P \in \mathbb { R } [ X ]$ e t s i $\alpha \in \mathbb { C }$ alors $\widetilde { P } ( \overline { { \alpha } } ) = \overline { { \widetilde { P } ( \alpha ) } }$ . On a alors le résultat suivant . 

PROPOSITION 6.9 Soit P un polynôme de $\mathbb { R } [ X ]$ . Le scalaire $\alpha \in \mathbb { C }$ est une racine de multiplicité h de P dans C si et seulement si, Ci est une racine de multiplicité h de P dans C . 

<sub>D</sub>émonstration D 'après la propo':ition 6.8, le scalaire a: est une racine de multiplicité h de P dans <C si et seulement si, 

$$
\forall k \in \{0, \dots , h - 1 \} \quad \widetilde {P ^ {(k)}} (\alpha) = 0 \quad \text { et } \quad \widetilde {P ^ {(h)}} (\alpha) \neq 0.
$$

En procédant par équivalence, on vérifie que, pour tout $k \in \{ 0 , \ldots , h - 1 \}$ 

$$
\widetilde {P ^ {(k)}} (\alpha) = 0 \quad \Longleftrightarrow \quad \overline {{\widetilde {P ^ {(k)}} (\alpha)}} = 0 \quad \Longleftrightarrow \quad \widetilde {P ^ {(k)}} (\overline {{\alpha}}) = 0.
$$

On a aussi : $\widetilde { P ^ { ( h ) } } ( \alpha ) \neq 0 \iff \widetilde { P ^ { ( h ) } } ( \alpha ) \neq 0 \iff \widetilde { P ^ { ( h ) } } ( \overline { { \alpha } } ) \neq 0 ,$ , ce qui termine la démonstration. 0 

Les racines d'un polynôme de IR [X] ne sont pas toujours toutes réelles. Par exemple, le trinôme $P = a X ^ { 2 } + \bar { b } X + c$ avec $a , b ,$ c dans IR et $a \neq 0$ , possède des racines réelles seulement dans le cas où $b ^ { 2 } - 4 a c \geqslant 0$ . Dans le cas où $b ^ { 2 } - 4 a c < 0 ,$ , les racines appartiennent à <C \ IR. Contrairement au corps <C, le corps IR des nombres réels n'est pas algébriquement clos. Un polynôme P de IR[X] de degré n n'est donc pas nécessairement scindé. Il l'est à la condition qu 'il possède n racines réelles comptées avec leurs multiplicités (c'est-à-dire n racines distinctes ou confondues) 

## Polynômes de IR[X] de degré impair

Montrons $\mathrm { \tt q u ' u n }$ polynôme P de degré 3 à coeficients réels possède au moins une racine réelle. 

- Considérons dans un premier temps le cas où P admet trois racines distinctes $\alpha _ { 1 } , \alpha _ { 2 } , \alpha _ { 3 }$ . Supposons que l'une d'entre elles, disons $\alpha _ { 1 } ,$ ne soit pas réelle (la démonstration est terminée dans le cas où $\alpha _ { 1 } \in \mathbb { R } )$ . Puisque, par hypothèse, P a tous ses coeficients dans IR, on a l'équivalence suivante : 

$$
\widetilde {P} (\alpha_ {1}) = 0 \iff \widetilde {P} (\overline {{\alpha_ {1}}}) = 0,
$$

ce qui signifie que $\overline { { \alpha _ { 1 } } }$ est une racine de P. Elle appartient $\dot { \mathrm { \ a } } \ \mathbb { C } \setminus \mathbb { R }$ car $\alpha _ { 1 }$ appartient à <C \ IR, e t elle est distincte d e $\alpha _ { 1 }$ puisque $\mathcal { T } \mathbf { m } ( \alpha _ { 1 } ) \neq 0$ . La racine $\overline { { \alpha _ { 1 } } }$ est nécessairement une des deux autres racines de P. On a donc : $\alpha _ { 2 } = \overline { { \alpha _ { 1 } } }$ ou $\alpha _ { 3 } = \overline { { \alpha _ { 1 } } }$ . Sans perte de généralité, on suppose que $\alpha _ { 2 } = \overline { { \alpha _ { 1 } } }$ . Il reste alors la racine $\alpha _ { 3 }$ . Procédons comme pour la racine $\alpha _ { 1 }$ . Puisque P est à coeficients réels , on a l'équivalence suivante : 

$$
\widetilde {P} (\alpha_ {3}) = 0 \iff \widetilde {P} (\overline {{\alpha_ {3}}}) = 0.
$$

Ainsi, $\overline { { \alpha _ { 3 } } }$ est aussi une racine de P. Puisque, par hypothèse, $\overline { { \alpha _ { 3 } } }$ est diférente des deux autres racines, à savoir de $\alpha _ { 1 }$ et $\overline { { \alpha _ { 1 } } }$ , la seule possibilité est que 0:<sub>3</sub> soit égale à $\alpha _ { 3 }$ , autrement dit que $\alpha _ { 3 }$ soit réelle, ce qui montre que le polynôme P possède une racine réelle. 

- Considérons maintenant le cas où P admet dans <C une seule racine de multiplicité 3. Notons a: cette racine. Puisque $P$ est à coeficients réels , on a l'équivalence : 

$$
\widetilde {P} (\alpha) = 0 \iff \widetilde {P} (\overline {{\alpha}}) = 0.
$$

Ainsi, a est aussi racine de P. On a alors nécessairement $\overline { { \alpha } } = \alpha ,$ , ce qui montre que a appartient à R 

- Considérons enfin le cas où P admet dans C deux racines distinctes, $\alpha _ { 1 }$ et $\alpha _ { 2 }$ , avec $\alpha _ { 1 }$ une racine simple et $\alpha _ { 2 }$ une racine double. Alors, $P$ appartenant à $\mathbb { R } [ X ]$ , $\overline { { \alpha _ { 2 } } }$ est racine de $P ,$ , de même multiplicité que $\alpha _ { 2 }$ . On a donc nécessairement $\overline { { \alpha _ { 2 } } } = \alpha _ { 2 }$ , ce qui montre que $\alpha _ { 2 }$ appartient à R 

Plus généralement, on a le résultat suivant que nous admettrons<sup><4></sup> 

PROPOSITION 6 . 1 0 Tout polynôme de IR[X] de degré impair admet au moins une racine réelle. 

## Polynômes irréductibles dans IR [X]

Les polynômes irréductibles dans IR[X] sont 

- les polynômes de degré 1 , c'est-à-dire les polynômes de la forme $a X + b$ avec $a \in \mathbb { R } ^ { \ast }$ et $b \in \mathbb { R }$ , 

- les polynômes de degré 2 ne possédant aucune racine réelle, c'est-à-dire les polynômes de la forme $a X ^ { 2 } + b X + c$ avec a E IR* , b E IR, c E lR et $b ^ { 2 } - 4 a c < 0$ 

On montre facilement que tout polynôme de IR[X] de degré supérieur ou égal à 3 est nécessairement réductible dans IR[X] . 

Factorisation irréductible dans IR[X] 

Considérons un polynôme P de IR[X] de degré n : 

$$
P = a _ {0} + a _ {1} X + a _ {2} X ^ {2} + \ldots + a _ {n} X ^ {n}
$$

avec $a _ { 0 } , a _ { 1 } , a _ { 2 } , . . . , a _ { n }$ dans IR, $a _ { n } \neq 0 .$ . D 'après le théorème de d'Alembert-Gauss, P possède n racines (distinctes ou confondues) dans C. Nous ne nous intéressons ici qu'aux racines distinctes . Supposons que certaines de ces racines soient réelles. Notons-les $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { m }$ et notons $h _ { 1 } , h _ { 2 } , \ldots , h _ { m }$ leurs multiplicités respectives . Les autres racines ont nécessairement des parties imaginaires non nulles. Elles appartiennent à C\R D 'après la proposition 6.9, nous pouvons les classer par couples de racines complexes conjuguées $( \beta _ { 1 } , \overline { { { \beta _ { 1 } } } } ) , ( \beta _ { 2 } , \overline { { { \beta _ { 2 } } } } ) , \ldots ,$ $( \beta _ { m ^ { \prime } } , \overline { { \beta _ { m ^ { \prime } } } } )$ , de multiplicités respectives $s _ { 1 } , s _ { 2 } , \ldots , s _ { m ^ { \prime } }$ . On a nécessairement : 

$$
h _ {1} + h _ {2} + \dots + h _ {m} + 2 (s _ {1} + s _ {2} + \dots + s _ {m ^ {\prime}}) = n
$$

et le polynôme P se factorise sur C de la manière suivante : 

$$
P = a _ {n} \underbrace {\left[ \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}} \right]} _ {\text { racines   dans } \mathbb {R}} \underbrace {\left[ \prod_ {k = 1} ^ {m ^ {\prime}} (X - \beta_ {k}) ^ {s _ {k}} (X - \overline {{\beta_ {k}}}) ^ {s _ {k}} \right]} _ {\text { racines   dans } \mathbb {C} \setminus \mathbb {R}}.
$$

Soit k un entier compris entre 1 et $m ^ { \prime }$ . On a : 

$$
(X - \beta_ {k}) (X - \overline {{\beta_ {k}}}) = X ^ {2} - (\beta_ {k} + \overline {{\beta_ {k}}}) X + \beta_ {k} \overline {{\beta_ {k}}}.
$$

Or, $\mathcal { R } \mathrm { e } ( \beta _ { k } ) = \frac { \beta _ { k } + \overline { { \beta _ { k } } } } { 2 } \operatorname { e t } | \beta _ { k } | = \sqrt { \beta _ { k } \overline { { \beta _ { k } } } } .$ . On en déduit : 

$$
(X - \beta_ {k}) (X - \overline {{\beta_ {k}}}) = X ^ {2} - 2 \mathcal {R e} (\beta_ {k}) X + | \beta_ {k} | ^ {2}.
$$

Ainsi, $( X - \beta _ { k } ) ( X - { \overline { { \beta _ { k } } } } ) \in \mathbb { R } [ X ]$ puisque $\mathcal { R } \mathrm { e } ( \beta _ { k } )$ et $| \beta _ { k } | ^ { 2 }$ appartiennent à R Posons $p _ { k } = - 2 \mathcal { R } \mathsf { e } ( \beta _ { k } )$ et $q _ { k } = | \beta _ { k } | ^ { 2 }$ . La décomposition de P en produit de polynômes irréductibles dans JR [X] s'écrit : 

$$
P = a _ {n} \Big [ \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}} \Big ] \Big [ \prod_ {k = 1} ^ {m ^ {\prime}} (X ^ {2} + p _ {k} X + q _ {k}) ^ {s _ {k}} \Big ]
$$

où, pour tout entier k variant de 1 à m , le polynôme $X ^ { 2 } + p _ { k } X + q _ { k }$ de JR[XJ vérifie : $p _ { k } ^ { 2 } - 4 q _ { k } < 0$ et admet $\beta _ { k }$ et $\overline { { \beta } } _ { k }$ pour racines dans <C. 

Exemple Reprenons le polynôme $P = X ^ { 5 } - X ^ { 3 } - X ^ { 2 } + 1$ . C 'est un polynôme de JR[X] . Ses racines dans lR sont - 1 (racine simple) et 1 (racine double) . Dans $\mathbb { C } ,$ ses racines sont - 1 , j et .J (racines simples) et 1 (racine double) . La factorisation de $P$ en produit de polynômes irréductibles dans <C [X] s'écrit : 

$$
P = (X + 1) (X - 1) ^ {2} (X - \mathrm{j}) (X - \bar {\mathrm{j}}).
$$

Développons le produit $( X - \mathrm { j } ) ( X - \overline { { \mathrm { j } } } )$ . On a : 

$$
(X - \mathrm{j}) (X - \bar {\mathrm{j}}) = X ^ {2} - (\mathrm{j} + \bar {\mathrm{j}}) X + \mathrm{j} \bar {\mathrm{j}} = X ^ {2} - 2 \mathcal {R e} (\mathrm{j}) X + | \mathrm{j} | ^ {2}.
$$

Rappelons que $\mathrm { j } = - 1 / 2 + \mathrm { i } \sqrt { 3 } / 2$ . On a donc $\mathcal { R } \mathrm { { e } ( j ) = - 1 / 2 }$ et $| \mathbf { j } | ^ { 2 } = 1$ . D 'où 

$$
(X - \mathrm{j}) (X - \bar {\mathrm{j}}) = X ^ {2} + X + 1.
$$

La factorisation irréductible de P dans JR [X] s 'écrit ainsi : 

$$
P = (X + 1) (X - 1) ^ {2} (X ^ {2} + X + 1).
$$

Remarque Certains polynômes P de JR [X] ne possèdent aucune racine réelle. C'est le cas par exemple de $P = X ^ { 4 } + \bar { 1 }$ . Les racines sont toutes de partie imaginaire non nulle. Elles peuvent toutes être classées par couples de racines complexes conjuguées $( \beta _ { 1 } , \bar { \beta _ { 1 } } ) , ( \beta _ { 2 } , \overline { { { \beta _ { 2 } } } } ) , \ldots , ( \beta _ { m ^ { \prime } } , \overline { { { \beta _ { m ^ { \prime } } } } } )$ . En notant $s _ { 1 } , s _ { 2 } , . . . ,$ $s _ { m ^ { \prime } }$ leurs multiplicités respectives et n le degré de $P = a _ { 0 } + . . . + a _ { n } X ^ { n } \left( a _ { n } \neq 0 \right)$ on a alors : 

$$
2 (s _ {1} + s _ {2} + \ldots + s _ {m ^ {\prime}}) = n
$$

et la factorisation irréductible de P dans JR [X] s'écrit : 

$$
P = a _ {n} \prod_ {k = 1} ^ {m ^ {\prime}} (X ^ {2} + p _ {k} X + q _ {k}) ^ {s _ {k}} \quad \text { avec } \quad \forall k \in \{1, \dots , m ^ {\prime} \} \quad p _ {k} ^ {2} - 4 q _ {k} <   0
$$

où, pour tout $k \in \{ 1 , \ldots , m ^ { \prime } \}$ , le polynôme $X ^ { 2 } + p _ { k } X + q _ { k }$ de $\mathbb { R } [ X ]$ admet $\beta _ { k }$ et $\overline { { \beta _ { k } } }$ pour racines dans C. Par exemple, la factorisation irréductible de $X ^ { 4 } + 1$ dans C [X] s 'écrit : 

$$
X ^ {4} + 1 = (X - \mathrm{e} ^ {\mathrm{i} \pi / 4}) (X - \mathrm{e} ^ {\mathrm{i} 3 \pi / 4}) (X - \mathrm{e} ^ {- \mathrm{i} 3 \pi / 4}) (X - \mathrm{e} ^ {- \mathrm{i} \pi / 4}).
$$

On a les égalités suivantes : 

$$
(X - \mathrm{e} ^ {\mathrm{i} \pi / 4}) (X - \mathrm{e} ^ {- \mathrm{i} \pi / 4}) = X ^ {2} - \sqrt {2} X + 1,
$$

$$
(X - \mathrm{e} ^ {\mathrm{i} 3 \pi / 4}) (X - \mathrm{e} ^ {- \mathrm{i} 3 \pi / 4}) = X ^ {2} + \sqrt {2} X + 1.
$$

On en déduit la factorisation irréductible de $X ^ { 4 } + 1$ dans � [X] : 

$$
X ^ {4} + 1 = (X ^ {2} - \sqrt {2} X + 1) (X ^ {2} + \sqrt {2} X + 1).
$$

EXERCICE 7 Donner une factorisation irréductible dans $\mathbb { R } [ X ]$ des polynômes 

$$
1 - P = X ^ {6} + 1,
$$

$$
2 - Q = X ^ {8} + X ^ {4} + 1,
$$

$$
\varphi \in [ 0, \pi [
$$

## 6. 7 Exercices de synthèse

EXERCICE 8 Soit n un entier naturel non nul. 

1 - Résoudre $z ^ { 4 n } - 1 = 0$ dans C . On notera $z _ { 0 } , z _ { 1 } , z _ { 2 } , . . . , z _ { 4 n - 1 }$ les racines. En particulier, préciser les valeurs des quatre racines $z _ { 0 } , z _ { n } , z _ { 2 n }$ et $z _ { 3 n }$ 

2 - Vérifier que $X ^ { 4 n } - 1 = \left( X ^ { 4 } - 1 \right) \sum _ { k = 0 } ^ { n - 1 } X ^ { 4 k } .$ 

3 - En efectuant les changements d 'indices appropriés, montrer que 

$$
\prod_ {k = 2 n + 1} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = \prod_ {k = 1} ^ {2 n - 1} (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}),
$$

$$
\prod_ {k = n + 1} ^ {2 n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ] = \prod_ {k = 1} ^ {n - 1} \Big [ (X + \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) (X + \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) \Big ].
$$

En déduire que 

$$
\prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = (X ^ {4} - 1) \prod_ {k = 1} ^ {n - 1} (X ^ {2} - 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1) (X ^ {2} + 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1).
$$

4 - Déduire des questions précédentes que pour tout $z \in \mathbb { C }$ 

$$
\sum_ {k = 0} ^ {n - 1} z ^ {4 k} = \prod_ {k = 1} ^ {n - 1} (z ^ {2} - 2 \mathrm{i} z \sin {\frac {k \pi}{2 n}} - 1) (z ^ {2} + 2 \mathrm{i} z \sin {\frac {k \pi}{2 n}} - 1).
$$

$5 \textrm { - } E n$ déduire que $\prod _ { k = 1 } ^ { n - 1 } \sin { \frac { k \pi } { 2 n } } = { \frac { \sqrt { n } } { 2 ^ { n - 1 } } }$ 

EXERCICE $\qquad { \textbf { 9 } } \quad O n$ considère les polynômes $( B _ { n } ) _ { n \in \mathbb { N } }$ (appelés polynômes de Bernoulli) définis, par récurrence sur n, par $B _ { 0 } = 1 \ e t$ , pour tout $n \geqslant 1$ , par 

$$
B _ {n} ^ {\prime} = n B _ {n - 1} \quad e t \quad \int_ {0} ^ {1} \widetilde {B} _ {n} (x) \mathrm{d} x = 0
$$

où ${ \widetilde { B } } _ { n }$ désigne la fonction polynomiale associée à $B _ { n }$ . On admettra que, pour tout $n \in  { \mathbb { N } } , B _ { n }$ est un polynôme normalisé, de degré n, à coeficients dans $\mathbb { Q }$ 

1 - Calculer $B _ { 1 } , B _ { 2 } , B _ { 3 }$ $B _ { 4 }$ 

2 - Montrer que $\widetilde { B } _ { n } ( 0 ) = \widetilde { B } _ { n } ( 1 )$ pour tout entier $n \geqslant 2$ 

3 - Pour $n \geqslant 1$ e t $x \in \mathbb { R } .$ , o n pose $: \widetilde Q _ { n } ( x ) = \widetilde B _ { n } ( x + 1 ) - \widetilde B _ { n } ( x )$ . Montrer par récurrence que $Q _ { n } = n X ^ { n - 1 }$ pour tout $n \geqslant 1$ 

4 - Pour $n \geqslant 1$ et $k \geqslant 1$ , on pose $S _ { k } ^ { ( n ) } = 1 + 2 ^ { n } + 3 ^ { n } + . . . + k ^ { n }$ . Déduire de la question précédente que 

$$
S _ {k} ^ {(n)} = \frac {1}{n + 1} \left(\widetilde {B} _ {n + 1} (k + 1) - \widetilde {B} _ {n + 1} (1)\right).
$$

5 - Calculer $S _ { k } ^ { ( 1 ) } , S _ { k } ^ { ( 2 ) }$ et $S _ { k } ^ { ( 3 ) }$ pour tout entier $k \geqslant 1$ 

6 - Montrer par récurrence que, pour tout $n \in \mathbb N$ 

$$
\forall x \in \mathbb {R} \quad \widetilde {B} _ {n} (1 - x) = (- 1) ^ {n} \widetilde {B} _ {n} (x).
$$

Pour tout $n \in \mathbb { N }$ , on pose $b _ { n } = \widetilde { B } _ { n } ( 0 )$ . Ces nombres sont appelés nombres de Bernoulli . Déduire de ce qui précède que $b _ { 2 p + 1 } = 0$ pour tout $p \geqslant 1$ 

7 - Soit $n \in \mathbb { N }$ . Montrer que pour tous x , y dans JR, 

$$
\widetilde {B} _ {n} (x + y) = \sum_ {k = 0} ^ {n} {\binom {n} {k}} \widetilde {B} _ {n - k} (x) y ^ {k}.
$$

8 - Soit $n \in \mathbb { N }$ . Vérifier que, pour tout $x \in \mathbb { R }$ 

$$
\widetilde {B} _ {n} (x) = \sum_ {k = 0} ^ {n} {\binom {n} {k}} b _ {n - k} x ^ {k} = \sum_ {k = 0} ^ {n} {\binom {n} {k}} b _ {k} x ^ {n - k}.
$$

En déduire que $\sum _ { k = 0 } ^ { n - 1 } { \binom { n } { k } } b _ { k } = 0$ pour tout $n \geqslant 2$ 

EXERCICE 10 $O n$ considère $n + 1$ points ${ \mathcal { M } } _ { j }$ de coordonnées $( x _ { j } , y _ { j } ) , 0 \leqslant$ $j \leqslant n _ { : }$ , où les $x _ { j }$ sont tous distincts. On cherche à interpoler les points $\mathcal { M } _ { 0 }$ $\mathcal { M } _ { 1 } , ~ . . . , ~ \mathcal { M } _ { n }$ par une fonction polynomiale. $O n$ v a pour cela chercher une fonction polynomiale ${ \widetilde { P } } ,$ à coeficients réels, dont la courbe représentative passe exactement par les $n + 1$ points $\mathcal { M } _ { 0 } , \mathcal { M } _ { 1 } , \ldots , \mathcal { M } _ { n }$ , ce qui revient à écrire : 

$$
\forall j \in \{0, 1, \ldots , n \} \quad \widetilde {P} (x _ {j}) = y _ {j}.
$$

1 - Montrer que $s \romannumeral 4$ existe un polynôme $P \in \mathbb { R } [ X ]$ de degré inférieur ou égal à n tel que $\widetilde { P } ( x _ { j } ) = y _ { j }$ pour tout $j \in \{ 0 , 1 , \ldots , n \}$ , alors il est unique. 

2 - Soit $i \in \{ 0 , 1 , \ldots , n \}$ . Déterminer l 'unique polynôme $L _ { i }$ de $\mathbb { R } [ X ]$ , de degré inférieur ou égal à n qui vérifie : 

$$
\left\{ \begin{array}{l} \widetilde {L} _ {i} (x _ {i}) = 1, \\ \forall j \in \{0, 1, \ldots , n \} \quad (j \neq i \implies \widetilde {L} _ {i} (x _ {j}) = 0). \end{array} \right.
$$

3 - En déduire l 'expression du polynôme $P \in \mathbb { R } [ X ]$ de degré inférieur ou éga à n, solution du problème d 'interpolation. Le polynôme P est appelé polynôme d'interpolation de Lagrange des $n + 1$ points $\mathcal { M } _ { 0 } , \mathcal { M } _ { 1 } , \ldots , \mathcal { M } _ { n }$ 

4 - Application : déterminer le polynôme d 'interpolation de Lagrange des quatre points $\mathcal { M } _ { 0 } ( - 1 , - 1 ) , \mathcal { M } _ { 1 } ( 0 , 0 ) , \mathcal { M } _ { 2 } ( 1 , 1 )$ et $\mathcal { M } _ { 3 } ( 2 , 0 )$ 

## 6.8 Solution des exercices

Solution de l'exercice 1 

1 <sub>-</sub> Soit $\phi \in \mathbb { R }$ Puisque sin $2 \phi = 2$ sin c/; cos $\phi ,$ on a : 

$$
A _ {2} = X ^ {2} \sin \phi - X \sin 2 \phi + \sin \phi = (X ^ {2} - 2 X \cos \phi + 1) \sin \phi = B \sin \phi .
$$

D 'où $Q _ { 2 } = \sin { \phi }$ et $R _ { 2 } = 0$ . Posons la division euclidienne de $A _ { 3 }$ par B . On a : 

$$
\begin{array}{c c} A _ {3} = X ^ {3} \sin \phi - X \sin 3 \phi + \sin 2 \phi & \frac {X ^ {2} - 2 X \cos \phi + 1}{X \sin \phi + \sin 2 \phi = Q _ {3}} \\ - (X ^ {3} \sin \phi - 2 X ^ {2} \sin \phi \cos \phi + X \sin \phi) \\ \hline 2 X ^ {2} \sin \phi \cos \phi - X (\sin 3 \phi + \sin \phi) + \sin 2 \phi \\ = X ^ {2} \sin 2 \phi - 2 X \sin 2 \phi \cos \phi + \sin 2 \phi \\ - (X ^ {2} \sin 2 \phi - 2 X \sin 2 \phi \cos \phi + \sin 2 \phi) \\ \hline R _ {3} = 0 & \end{array}
$$

D'où $Q _ { 3 } = X$ sin $\phi + \sin 2 \phi$ et $R _ { 3 } = 0$ . Posons maintenant la division euclidienne de $A _ { 4 }$ par B. On a : 

$$
\begin{array}{c c} A _ {4} = X ^ {4} \sin \phi - X \sin 4 \phi + \sin 3 \phi & \frac {X ^ {2} - 2 X \cos \phi + 1}{X ^ {2} \sin \phi + X \sin 2 \phi} \\ - (X ^ {4} \sin \phi - 2 X ^ {3} \sin \phi \cos \phi + X ^ {2} \sin \phi) \\ \hline 2 X ^ {3} \sin \phi \cos \phi - X ^ {2} \sin \phi - X \sin 4 \phi + \sin 3 \phi & + \sin 3 \phi = Q _ {4} \\ = X ^ {3} \sin 2 \phi - X ^ {2} \sin \phi - X \sin 4 \phi + \sin 3 \phi \\ - (X ^ {3} \sin 2 \phi - 2 X ^ {2} \sin 2 \phi \cos \phi + X \sin 2 \phi) \\ \hline X ^ {2} (2 \sin 2 \phi \cos \phi - \sin \phi) - X (\sin 2 \phi + \sin 4 \phi) + \sin 3 \phi \\ = X ^ {2} \sin 3 \phi - 2 X \sin 3 \phi \cos \phi + \sin 3 \phi \\ - (X ^ {2} \sin 3 \phi - 2 X \sin 3 \phi \cos \phi + \sin 3 \phi) \\ \hline R _ {4} = 0 & \end{array}
$$

$$
\mathrm {D^ {\prime} o \dot {u}} Q _ {4} = X ^ {2} \sin \phi + X \sin 2 \phi + \sin 3 \phi \text {et} R _ {4} = 0.
$$

2 - D 'après la question précédente, la propriété est vraie au rang 2 (nous l'avons même vérifiée aux rangs 3 et 4) . Soit $n \in \mathbb { N }$ tel que $n \geqslant 2 .$ . Supposons $A _ { n } =$ $B Q _ { n }$ (c'est l'hypothèse de récurrence) et déduisons-en que $A _ { n + 1 } = B Q _ { n + 1 }$ Commençons par faire apparaître $Q _ { n }$ dans l 'expression de $Q _ { n + 1 }$ · Il sufit d 'isoler le terme d'indice $k = n + 1$ et de factoriser par X dans la somme restante : 

$$
\sum_ {k = 2} ^ {n + 1} \left[ X ^ {n + 1 - k} \sin (k - 1) \phi \right] = X \sum_ {k = 2} ^ {n} \left[ X ^ {n - k} \sin (k - 1) \phi \right] + \sin n \phi .
$$

On a donc : $Q _ { n + 1 } = X Q _ { n } + \sin n \phi$ . Calculons maintenant $B Q _ { n + 1 }$ · On vérifie : 

$$
B Q _ {n + 1} = B \left(X Q _ {n} + \sin n \phi\right) = X B Q _ {n} + B \sin n \phi = X A _ {n} + B \sin n \phi
$$

car, par hypothèse, $B Q _ { n } = A _ { n }$ . Remplaçons $A _ { n }$ et B par leurs expressions : 

$$
\begin{array}{l} B Q _ {n + 1} \\ = X \left(X ^ {n} \sin \phi - X \sin n \phi + \sin (n - 1) \phi\right) + \left(X ^ {2} - 2 X \cos \phi + 1\right) \sin n \phi \\ = X ^ {n + 1} \sin \phi - X \left(2 \cos \phi \sin n \phi - \sin (n - 1) \phi\right) + \sin n \phi . \end{array}
$$

Or, 2 cos ef> sin $n \phi = \sin ( n + 1 ) \phi + \sin ( n - 1 ) \phi ,$ . Ains i , 

$$
B Q _ {n + 1} = X ^ {n + 1} \sin \phi - X \sin (n + 1) \phi + \sin n \phi = A _ {n + 1},
$$

ce qui termine la démonstration 

## Solution de l'exercice 2

1 <sub>-</sub> Puisque $a > 0 ,$ les racines complexes du polynôme $X ^ { p } - a ^ { p }$ sont les nombres complexes $\alpha _ { \ell } = a \mathrm { e } ^ { \mathrm { i } 2 \ell \pi / p } , 0 \leqslant \ell \leqslant p - 1$ . Elles sont toutes simples . Une condition nécessaire et sufisante pour que $X ^ { p } - a ^ { p }$ divise $X ^ { m } - a ^ { m }$ est donc que les complexes $\alpha _ { 0 } , \alpha _ { 1 } , \ldots , \alpha _ { p - 1 }$ soient aussi racines de $X ^ { m } - a ^ { m }$ . On a les équivalences : 

$$
\left(a \mathrm{e} ^ {\mathrm{i} 2 \ell \pi / p}\right) ^ {m} - a ^ {m} = 0 \iff a ^ {m} \left(\mathrm{e} ^ {\mathrm{i} 2 \ell \pi m / p} - 1\right) = 0 \iff m = k p \text {avec} k \in \mathbb {N}.
$$

Ainsi, une condition nécessaire et sufisante pour que $X ^ { m } - a ^ { m }$ soit divisible par $X ^ { p } - a ^ { p }$ est que $m = k p$ avec $k \in \mathbb { N }$ 

2 <sub>-</sub> Étape 1 : par hypothèse, on a supposé $m \geqslant p .$ Efectuons la division euclidienne de $A _ { m }$ par $B _ { p }$ . On obtient : 

$$
A _ {m} = B _ {p} X ^ {m - p} + R _ {1} \text {avec} R _ {1} = a ^ {p} X ^ {m - p} - a ^ {m}.
$$

- Si $m = p$ alors le reste $R _ { 1 }$ est nul. On retrouve que $A _ { p }$ est divisible par $B _ { p }$ - Supposons maintenant $m > p . \mathrm { \ S i }$ , de plus , $m - p < p ,$ c'est-à-dire si $p <$ $m < 2 p ,$ , alors la division est terminée et le reste $R _ { 1 }$ est non nul $( A _ { m }$ n 'est pas divisible par $B _ { p } )$ · En revanche, si $m - p \geqslant p , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } - { \dot { \mathsf { a } } } \mathbf { - d i r e }$ si $m \geqslant 2 p ;$ alors on doit poursuivre la division . 

Étape 2 : supposons donc $m \geqslant 2 p$ et poursuivons la division. On obtient : 

$$
A _ {m} = B _ {p} (X ^ {m - p} + a ^ {p} X ^ {m - 2 p}) + R _ {2} \text {avec} R _ {2} = a ^ {2 p} X ^ {m - 2 p} - a ^ {m}.
$$

$- \mathrm { \Delta } \mathrm { S i } \mathrm { \Delta } m = 2 p$ alors $R _ { 2 } = 0$ . On retrouve que $A _ { 2 p }$ est divisible par $B _ { p }$ 

- On suppose maintenant $m > 2 p , { \mathrm { ~ S i } }$ , de plus, $m - 2 p < p ,$ c'est-à-dire si $2 p < m < 3 p$ , alors la division est terminée et $R _ { 2 } \neq 0 .$ En revanche, si $m - 2 p \geqslant p ,$ c'est-à-dire si $m \geqslant 3 p ,$ , alors on doit encore poursuivre la division. 

Étape 3 : supposons donc $m \geqslant 3 p$ et poursuivons la division. On obtient : 

$$
A _ {m} = B _ {p} (X ^ {m - p} + a ^ {p} X ^ {m - 2 p} + a ^ {2 p} X ^ {m - 3 p}) + R _ {3} \text {   avec   } R _ {3} = a ^ {3 p} X ^ {m - 3 p} - a ^ {m}.
$$

$- \mathrm { \Delta } \mathrm { S i } \mathrm { \Delta } m = 3 p$ alors $R _ { 3 } = 0$ . On retrouve que $A _ { 3 p }$ est divisible par $B _ { p }$ 

- On suppose maintenant $m > 3 p . \mathrm { \ S i }$ , de plus, $m - 3 p < p ,$ c'est-à-dire si $3 p < m < 4 p ,$ , alors la division est terminée et $R _ { 3 } \neq 0 $ . En revanche, si m - 3p ? p, c'est-à-dire si $m \geqslant 4 p ,$ alors on doit encore poursuivre la division . 

Par conséquent, à l'étape $k \geqslant 1$ , c'est-à-dire lorsque $k p \leqslant m < ( k + 1 ) p ,$ , on a : $A _ { m } = B _ { p } Q _ { k } + R _ { k }$ avec $Q _ { k }$ et $R _ { k }$ définis par : 

$$
Q _ {k} = \sum_ {\ell = 1} ^ {k} a ^ {(\ell - 1) p} X ^ {m - \ell p} \quad \text { et } \quad R _ {k} = a ^ {k p} X ^ {m - k p} - a ^ {m}.
$$

Montrons ce résultat . On a : 

$$
\begin{array}{r c l} (X ^ {p} - a ^ {p}) Q _ {k} & = & (X ^ {p} - a ^ {p}) \sum_ {\ell = 1} ^ {k} a ^ {(\ell - 1) p} X ^ {m - \ell p} \\ & = & \sum_ {\ell = 1} ^ {k} a ^ {(\ell - 1) p} X ^ {m - (\ell - 1) p} - \sum_ {\ell = 1} ^ {k} a ^ {\ell p} X ^ {m - \ell p}. \end{array}
$$

Efectuons le changement d'indice $\ell ^ { \prime } = \ell + 1$ dans la dernière somme : 

$$
(X ^ {p} - a ^ {p}) Q _ {k} = \sum_ {\ell = 1} ^ {k} a ^ {(\ell - 1) p} X ^ {m - (\ell - 1) p} - \sum_ {\ell^ {\prime} = 2} ^ {k + 1} a ^ {(\ell^ {\prime} - 1) p} X ^ {m - (\ell^ {\prime} - 1) p}.
$$

Remplaçons à présent $\ell ^ { \prime }$ par f (l 'indice de sommation est muet) dans la dernière somme. Isolons le terme d 'indice $\ell = 1$ dans la première somme et celui d 'indice $\ell = k + 1$ dans la dernière somme. Les deux sommes restantes s'annulent et on obtient : 

$$
(X ^ {p} - a ^ {p}) Q _ {k} = X ^ {m} - a ^ {k p} X ^ {m - k p}.
$$

On a donc : 

$$
(X ^ {p} - a ^ {p}) Q _ {k} + R _ {k} = (X ^ {m} - a ^ {k p} X ^ {m - k p}) + (a ^ {k p} X ^ {m - k p} - a ^ {m}) = X ^ {m} - a ^ {m},
$$

ce qui termine la démonstration. 

## Solution de l'exercice 3

Soit P un polynôme de degré m . Appliquons la formule de Taylor. On a : 

$$
P = \widetilde {P} (1) + \widetilde {P ^ {\prime}} (1) (X - 1) + \frac {\widetilde {P ^ {\prime \prime}} (1)}{2} (X - 1) ^ {2} + \ldots + \frac {\widetilde {P ^ {(m)}} (1)}{m !} (X - 1) ^ {m}.
$$

${ \mathrm { O r } } , \widetilde { P } ( 1 ) = 3 , \widetilde { P ^ { \prime } } ( 1 ) = 4 , \widetilde { P ^ { \prime \prime } } ( 1 ) = 5 { \mathrm { ~ e t ~ } } \widetilde { P ^ { ( n ) } } ( 1 ) = 0$ pour tout entier $n \geqslant 3$ . On en déduit alors que 

$$
P = 3 + 4 (X - 1) + \frac {5}{2} (X - 1) ^ {2} = \frac {5}{2} X ^ {2} - X + \frac {3}{2}.
$$

## Solution de l'exercice 4

Considérons dans un premier temps le cas où $n = 0 ,$ , puis le cas où $n = 1$ 

- Si n = 0 alors $( X + 1 ) ^ { 0 } - X ^ { 0 } - 1 = - 1$ . Son degré est inférieur strictement à celui de $X ^ { 2 } + X + 1$ ; il n 'est donc pas divisible par $X ^ { 2 } + X + 1$ 

- Si n = 1 alors $( X + 1 ) ^ { 1 } - X ^ { 1 } - 1 = 0$ . Le polynôme nul étant divisible par n'importe quel polynôme, il est donc divisible par $X ^ { 2 } + X + 1$ 

Supposons à présent $n \geqslant 2$ . Les racines du polynôme $X ^ { 2 } + X + 1$ sont j et I avec $\mathrm { j } = \mathrm { e } ^ { 2 \mathrm { i } \pi / \bar { 3 } }$ . Que savons-nous sur j ? On sait (voir l'exercice 1 du chapitre 4) que $\mathrm { j } ^ { 2 } = \bar { \mathrm { j } } = \mathrm { j } ^ { - 1 }$ et $1 + \mathrm { j } + \mathrm { j } ^ { 2 } = 0$ . De plus , $\mathbf { j } ^ { 3 } = 1$ ou, plus généralement, pour tout k E N, j <sup>3k</sup> = 1 , j <sup>3k</sup>+ <sup>l</sup> = j et $\mathbf { j } ^ { 3 k + 2 } = \mathbf { j } ^ { 2 } = \overline { { \mathbf { j } } }$ . Dire que le polynôme $P = ( X + 1 ) ^ { n } - X ^ { n } - 1$ est divisible par $X ^ { 2 } + X + 1$ équivaut à dire que j est racine de P ou que I est racine de P puisque $P \in \mathbb { R } [ X ]$ . Calculons $\widetilde { P } ( \mathrm { j } )$ . On a : 

$$
\widetilde {P} (\mathrm{j}) = (\mathrm{j} + 1) ^ {n} - \mathrm{j} ^ {n} - 1 = (- 1) ^ {n} \mathrm{j} ^ {2 n} - \mathrm{j} ^ {n} - 1
$$

où on a utilisé que $\mathrm { j } + 1 = - \mathrm { j } ^ { 2 }$ . Posons $n = 3 k + r$ avec $k \in \mathbb N$ et $r \in \{ 0 , 1 , 2 \}$ On $\mathbf { a } : \mathbf { j } ^ { n } = \mathbf { j } ^ { 3 k + r } = \mathbf { j } ^ { r } , \mathbf { j } ^ { 2 n } = \mathbf { \dot { j } } ^ { 6 k + 2 r } = \mathbf { j } ^ { 2 r }$ . D 'où 

$$
\widetilde {P} (\mathrm{j}) = (- 1) ^ {3 k + r} \mathrm{j} ^ {2 r} - \mathrm{j} ^ {r} - 1.
$$

Pour quelle (s) valeur (s) de k et r avons-nous $\widetilde { P } ( \mathfrak { j } ) = 0 ?$ Pour répondre à cette question, nous procédons maintenant à une discussion sur r : 

- Le premier cas $r = 0$ est impossible car $\widetilde P ( \mathfrak { j } ) = ( - 1 ) ^ { 3 k } - 2 \neq 0$ . Le polynôme $( X + 1 ) ^ { n } - X ^ { n } - 1$ n 'est donc pas divisible par $X ^ { 2 } + X + 1$ lorsque $n = 3 k$ avec $k \in \mathbb N .$ 

- Le deuxième cas $r = 1$ conduit à $\widetilde P ( \mathrm { j } ) = ( - 1 ) ^ { 3 k + 1 } \mathrm { j } ^ { 2 } - \mathrm { j } - 1$ . Une condition nécessaire et sufisante pour que $\widetilde { P } ( \mathrm { j } )$ soit nul est que $( - 1 ) ^ { 3 k + 1 } = - 1$ , autrement dit que 3k soit pair , c'est-à-dire : $k = 2 p$ avec $p \in \mathbb { N } .$ . On en déduit alors que le polynôme $( X + 1 ) ^ { n } - X ^ { n } - 1$ est divisible par $X ^ { 2 } + X + 1$ lorsque $n = 3 ( 2 p ) + 1 = 6 p + 1$ avec $p \in \mathbb { N } .$ 

- Le troisième cas $r = 2$ conduit à $\widetilde P ( \mathrm { j } ) = ( - 1 ) ^ { 3 k + 2 } \mathrm { j } - \mathrm { j } ^ { 2 } - 1$ . Une condition nécessaire et sufisante pour que $\widetilde { P } ( \mathrm { j } )$ soit nul est que $( - 1 ) ^ { 3 k + 2 } = - 1$ , autrement dit que 3k soit impair, c'est-à-dire : $k = 2 p + 1$ avec $p \in \mathbb { N } .$ . On en déduit alors que le polynôme $( X + 1 ) ^ { n } - X ^ { n } - 1$ est divisible par $X ^ { 2 } + X + 1$ lorsque $n = 3 { \mathrm { ( } } 2 p + 1 { \mathrm { ) } } + 2 = 6 p + 5 { \mathrm { ~ a v } }$ vec $p \in \mathbb N$ 

## Solution de l'exercice 5

Soit $P = X ^ { 3 } + 2 X ^ { 2 } + 3 X + \lambda \in \mathbb { C } [ X ]$ . On note $\alpha _ { 1 } , \alpha _ { 2 }$ et $\alpha _ { 3 }$ les trois racines complexes (distinctes ou confondues) de P. Commençons par écrire les (trois) relations existantes entre les coeficients et les racines du polynôme P. Elle sont regroupées dans le système suivant : 

$$
\left\{ \begin{array}{r c l} \alpha_ {1} + \alpha_ {2} + \alpha_ {3} & = & - 2 \\ \alpha_ {1} \alpha_ {2} + \alpha_ {1} \alpha_ {3} + \alpha_ {2} \alpha_ {3} & = & 3 \\ \alpha_ {1} \alpha_ {2} \alpha_ {3} & = & - \lambda \end{array} \right..\tag{S}
$$

O r , par hypothèse, l e produit d e deux des racines d e $P$ (disons, par exemple, $\alpha _ { 1 }$ et $\alpha _ { 2 } )$ vaut 2, c 'est-à-dire : $\alpha _ { 1 } \alpha _ { 2 } = 2 .$ . On obtient donc le système suivant : 

$$
(\mathrm{S} ^ {\prime}) \quad \left\{ \begin{array}{r c l} \alpha_ {1} + \alpha_ {2} + \alpha_ {3} & = & - 2 \\ \alpha_ {3} (\alpha_ {1} + \alpha_ {2}) & = & 1 \\ - 2 \alpha_ {3} & = & \lambda \end{array} \right..
$$

Déterminons $\alpha _ { 3 }$ (ce qui nous donnera alors directement ,\) . Pour cela, réécrivons la première équation de $( \mathbf { S } ^ { \prime } )$ sous la forme $: \alpha _ { 1 } + \alpha _ { 2 } = - ( 2 + \alpha _ { 3 } )$ , et inj ectons-la dans la deuxième équation de $\left( \mathbf { S } ^ { \prime } \right)$ . On obtient : 

$$
\alpha_ {3} ^ {2} + 2 \alpha_ {3} + 1 = 0,
$$

c'est-à-dire $( \alpha _ { 3 } + 1 ) ^ { 2 } = 0$ , soit $\alpha _ { 3 } = - 1$ , d'où $\lambda = - 2 \times ( - 1 ) = 2$ . Bien que cela ne soit pas demandé dans l 'énoncé, on peut déterminer assez facilement les deux autres racines , $\alpha _ { 1 }$ et $\alpha _ { 2 }$ , du polynôme P. En efet , on sait d'une part que $\alpha _ { 1 } \alpha _ { 2 } = 2$ (par hypothèse) et d'autre part que $\alpha _ { 1 } + \alpha _ { 2 } = - 1$ (cette égalité se déduit de la deuxième équation de $\left( \mathbf { S } ^ { \prime } \right) )$ . Ainsi, connaissant leur somme $( s = - 1 )$ et leur produit $\left( p = 2 \right)$ , les deux nombres $\alpha _ { 1 }$ et $\alpha _ { 2 }$ sont aussi les racines du polynôme $X ^ { 2 } - \stackrel { \cdot } { s } X + \stackrel { \cdot } { p } = X ^ { 2 } + X + 2$ de discriminant égal $\grave { \mathbf { a } } - 7$ On obtient alors $\alpha _ { 1 } = ( - 1 + \mathrm { i } \sqrt { 7 } ) / 2 \mathrm { e t } \alpha _ { 2 } = ( - 1 - \mathrm { i } \sqrt { 7 } ) / 2 .$ 

## Solution de l'exercice 6

1 - Les racines deuxièmes de $8 + 6 \mathrm { i }$ sont les complexes de la forme $a + i b$ avec a et b deux réels tels que 

$$
\left\{ \begin{array}{l c l} a ^ {2} - b ^ {2} & = & 8 \\ 2 a b & = & 6 \\ a ^ {2} + b ^ {2} & = & \sqrt {8 ^ {2} + 6 ^ {2}} = \sqrt {1 0 0} = 1 0 \end{array} \right.
$$

Ce système admet pour solutions les couples $( a , b )$ suivants : $( 3 , 1 )$ e t $( - 3 , - 1 )$ Les deux racines deuxièmes d e $8 + 6 \mathrm { i }$ sont donc $\delta = 3 + \mathrm { i }$ et $\delta ^ { \prime } = - 3 - \mathbf { i }$ . Le discriminant de l'équation $\left( \operatorname { E } _ { 1 } \right)$ vaut $8 + 6 \mathrm { i }$ . Les solutions de $\left( \mathbf { E } _ { 1 } \right)$ sont donc : 

$$
s _ {1} = \frac {(1 + \mathrm{i}) + \delta}{2 \mathrm{i}} = 1 - 2 \mathrm{i} \quad \text { et } \quad s _ {2} = \frac {(1 + \mathrm{i}) + \delta^ {\prime}}{2 \mathrm{i}} = \mathrm{i}.
$$

$2 \texttt { - a } )$ Supposons que le réel r soit solution de (E<sub>2</sub> ) . On a alors : 

$$
\mathrm{i} r ^ {3} + (2 \mathrm{i} - 1) r ^ {2} - (4 + \mathrm{i}) r + 3 (2 \mathrm{i} - 1) = 0,
$$

c'est-à-dire : 

$$
- (r ^ {2} + 4 r + 3) + \mathrm{i} (r ^ {3} + 2 r ^ {2} - r + 6) = 0.
$$

Rappelons que deux nombres complexes sont égaux si et seulement si, ils ont même partie réelle et même partie imaginaire. Ainsi, r est solution de $\left( \mathbf { E } _ { 2 } \right)$ si et seulement si , il est solution du système suivant : 

$$
\left\{ \begin{array}{l l} r ^ {2} + 4 r + 3 & = 0 \\ r ^ {3} + 2 r ^ {2} - r + 6 & = 0 \end{array} \right.\tag{S}
$$

b) Une condition nécessaire et sufisante pour que $\left( \mathbf { E } _ { 2 } \right)$ admette une solution réelle est que le système (S) admette une solution (réelle) . Considérons la première équation de ce système. Elle admet deux solutions réelles qui sont $r _ { 1 } = - 1$ et $r _ { 2 } = - 3$ . On a : 

$$
r _ {1} ^ {3} + 2 r _ {1} ^ {2} - r _ {1} + 6 = 8 \neq 0 \quad \mathrm{et} \quad r _ {2} ^ {3} + 2 r _ {2} ^ {2} - r _ {2} + 6 = 0.
$$

On en déduit que le système (S) , et par conséquent que l'équation $\left( \mathbf { E } _ { 2 } \right)$ , admet une unique solution réelle $r _ { 2 } = - 3$ 

c) Les solutions d e l'équation $\left( \mathbf { E } _ { 2 } \right)$ sont les racines d u polynôme $P \in \mathbb { C } [ X ]$ défini par 

$$
P = \mathrm{i} X ^ {3} + (2 \mathrm{i} - 1) X ^ {2} - (\mathrm{i} + 4) X + 3 (2 \mathrm{i} - 1).
$$

Ce polynôme est de degré 3 . D 'après le théorème d e D 'Alembert , i l admet trois racines, comptées avec leurs multiplicités, dans <C. Puisque -3 est racine de P (d'après la question b) , il existe un unique $Q \in \mathbb { C } [ X ]$ tel que $P = ( X + 3 ) Q$ On obtient l'expression de $Q _ { i }$ , par exemple, en efectuant la division euclidienne de P par $X + 3$ (on peut également procéder par identification) . On obtient : 

$$
Q = \mathrm{i} X ^ {2} - (\mathrm{i} + 1) X + (2 \mathrm{i} - 1).
$$

D 'après l a question 1 , Q admet pour racines $s _ { 1 } = 1 - 2 \mathrm { i }$ et $s _ { 2 } = \mathrm { i }$ . O n a donc la décomposition en produit de facteurs irréductibles suivante pour $P \in \mathbb { C } [ X ]$ 

$$
P = \mathrm{i} (X + 3) (X - \mathrm{i}) (X - (1 - 2 \mathrm{i})).
$$

On peut finalement conclure que les racines de $\left( \operatorname { E } _ { 2 } \right)$ sont - 3 , i et 1 - 2i. 

## Solution de l'exercice 7

1 - Les racines dans <C de $X ^ { 6 } + 1$ sont $\alpha _ { k } = \mathrm { e } ^ { \mathrm { i } ( 2 k + 1 ) \pi / 6 }$ avec $k \in \{ 0 , 1 , \ldots , 5 \}$ Ce sont donc les nombres complexes $\alpha _ { 0 } = \mathrm { e } ^ { \mathrm { i } \pi / 6 } , \alpha _ { 1 } = \mathrm { e } ^ { \mathrm { i } \pi / 2 } = \mathrm { i } , \alpha _ { 2 } = \mathrm { e } ^ { \mathrm { i } 5 \pi / 6 }$ $\alpha _ { 3 } = \mathrm { e } ^ { \mathrm { i } 7 \pi / 6 } = \mathrm { e } ^ { - \mathrm { i } 5 \pi / 6 } , \alpha _ { 4 } = \mathrm { e } ^ { \mathrm { i } 3 \bar { \pi } / 2 } = - \mathrm { i }$ et $\alpha _ { 5 } = \dot { \mathrm { e } } ^ { \mathrm { i } 1 1 \pi / 6 } = \mathrm { e } ^ { - \mathrm { i } \pi / 6 }$ . Le polynôme P se factorise alors dans $\mathbb { C } [ X ]$ sous la forme irréductible : 

$$
P = (X - \mathrm{e} ^ {\mathrm{i} \pi / 6}) (X - \mathrm{e} ^ {- \mathrm{i} \pi / 6}) (X - \mathrm{i}) (X + \mathrm{i}) (X - \mathrm{e} ^ {\mathrm{i} 5 \pi / 6}) (X - \mathrm{e} ^ {- \mathrm{i} 5 \pi / 6})
$$

dont on déduit la factorisation irréductible dans JR [X] suivante 

$$
P = (X ^ {2} - X \sqrt {3} + 1) (X ^ {2} + 1) (X ^ {2} + X \sqrt {3} + 1).
$$

Voici une autre manière de procéder dont l 'idée est de faire apparaître des identités remarquables : 

$$
\begin{array}{r c l} P & = & X ^ {6} - X ^ {4} + X ^ {4} + X ^ {2} - X ^ {2} + 1 \\ & = & X ^ {2} (X ^ {4} - X ^ {2} + 1) + X ^ {4} - X ^ {2} + 1 \\ & = & (X ^ {2} + 1) (X ^ {4} - X ^ {2} + 1) \\ & = & (X ^ {2} + 1) (X ^ {4} + 2 X ^ {2} + 1 - 3 X ^ {2}) \\ & = & (X ^ {2} + 1) \left((X ^ {2} + 1) ^ {2} - 3 X ^ {2}\right) \\ & = & (X ^ {2} + 1) (X ^ {2} - \sqrt {3} X + 1) (X ^ {2} + \sqrt {3} X + 1). \end{array}
$$

2 - Efectuons l e changement d'indéterminée $\begin{array} { r l r } { Y } & { { } = } & { X ^ { 4 } } \end{array}$ . L e polynôme $Q = X ^ { 8 } + X ^ { 4 } + 1$ s'écrit $Y ^ { 2 } + Y + 1$ dont les deux racines (complexes) sont j et ]. Il convient alors de calculer les racines quatrièmes de j et celles de ]. Les racines quatrièmes de j sont les nombres complexes $\alpha _ { k } \ = \ \mathrm { e } ^ { \mathrm { i } ( \pi / 6 + k \pi / 2 ) }$ avec $k \in \{ 0 , 1 , 2 , 3 \}$ , c'est-à-dire les quatre complexes : 

$$
\alpha_ {0} = \mathrm{e} ^ {\mathrm{i} \pi / 6}, \quad \alpha_ {1} = \mathrm{e} ^ {\mathrm{i} 2 \pi / 3} = \mathrm{j}, \quad \alpha_ {2} = \mathrm{e} ^ {- \mathrm{i} 5 \pi / 6} = - \mathrm{e} ^ {\mathrm{i} \pi / 6}, \quad \alpha_ {3} = \mathrm{e} ^ {- \mathrm{i} \pi / 3} = - \mathrm{j}.
$$

Leurs images sont représentées sur la figure ci-dessous par des disques noirs 

Les racines quatrièmes de I sont les conj ugués des racines quatrièmes de j . Autrement dit , les racines quatrièmes de I sont les complexes $\overline { { \alpha _ { 0 } } } = \mathrm { e } ^ { - \mathrm { i } \pi / 6 } , \overline { { \alpha _ { 1 } } } = \bar { \mathbf { j } }$ $\overline { { \alpha _ { 2 } } } = - \mathrm { e } ^ { - \mathrm { i } \pi / 6 }$ et $\overline { { \alpha _ { 3 } } } ~ = ~ - \bar { \mathrm { j } }$ . Leurs images sont représentées sur la figure ci-contre par des disques blancs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/410f23b43df762057ab848c07b2a9e2b96bb73b15f00342199845ad04a915014.jpg)


Il sufit alors de factoriser, puis de regrouper les complexes conjugés deux à deux. 

On obtient la factorisation irréductible de Q dans JR [X] suivante : 

$$
\begin{array}{r c l} Q & = & (X - \mathrm{e} ^ {\mathrm{i} \pi / 6}) (X - \mathrm{e} ^ {- \mathrm{i} \pi / 6}) (X - \mathrm{j}) (X - \bar {\mathrm{j}}) (X + \mathrm{e} ^ {\mathrm{i} \pi / 6}) (X + \mathrm{e} ^ {- \mathrm{i} \pi / 6}) \\ & & \times (X + \mathrm{j}) (X + \bar {\mathrm{j}}) \\ & = & (X ^ {2} - \sqrt {3} X + 1) (X ^ {2} + X + 1) (X ^ {2} + \sqrt {3} X + 1) (X ^ {2} - X + 1). \end{array}
$$

Voici une autre manière d e procéder : 

$$
\begin{array}{r c l} Q & = & X ^ {8} + 2 X ^ {4} + 1 - X ^ {4} \\ & = & (X ^ {4} + 1) ^ {2} - X ^ {4} \\ & = & (X ^ {4} + X ^ {2} + 1) (X ^ {4} - X ^ {2} + 1) \\ & = & (X ^ {4} + 2 X ^ {2} + 1 - X ^ {2}) (X ^ {4} + 2 X ^ {2} + 1 - 3 X ^ {2}) \\ & = & \left((X ^ {2} + 1) ^ {2} - X ^ {2}\right) \left((X ^ {2} + 1) ^ {2} - 3 X ^ {2}\right) \\ & = & (X ^ {2} - X + 1) (X ^ {2} + X + 1) (X ^ {2} - \sqrt {3} X + 1) (X ^ {2} + \sqrt {3} X + 1). \end{array}
$$

3 <sub>-</sub> Soit $\varphi \in [ 0 , \pi ]$ . Posons $Y = X ^ { 3 }$ . Le discriminant du polynôme $Y ^ { 2 } { - } 2 Y$ cos $\varphi +$ 1 est donné par : $\Delta = 4 ( \cos ^ { 2 } \varphi - 1 ) = - 4 \sin ^ { 2 } \varphi = ( 2 \mathrm { i } \sin \varphi ) ^ { 2 }$ . Une racine carrée de $\Delta$ est le nombre complexe 2i sin cp. S 'en déduit alors les racines de $Y ^ { 2 } - 2 Y \cos \varphi + 1$ : 

$$
\frac {2 \cos \varphi + 2 \mathrm{i} \sin \varphi}{2} = \mathrm{e} ^ {\mathrm{i} \varphi} \quad \text {et} \quad \frac {2 \cos \varphi - 2 \mathrm{i} \sin \varphi}{2} = \mathrm{e} ^ {- \mathrm{i} \varphi}.
$$

Pour obtenir les racines dans C du polynôme $R _ { \varphi }$ , il sufit alors de résoudre les deux équations $X ^ { 3 } = \mathrm { e } ^ { \mathrm { i } \varphi }$ et $X ^ { 3 } = \mathrm { e } ^ { - \mathrm { i } \varphi }$ < . Les solutions de la première équation sont les complexes $\mathrm { e } ^ { \mathrm { i } \varphi / 3 } , \mathrm { e } ^ { \mathrm { i } ( \varphi + 2 \pi ) / 3 } \mathrm { e t } \mathrm { e } ^ { \mathrm { i } ( \varphi + 4 \pi ) / 3 } = \mathrm { e } ^ { \mathrm { i } ( \varphi - 2 \pi ) / 3 }$ , Les solutions de la seconde équation sont les complexes conjugués des solutions de la première équation. Elles s 'écrivent ainsi : $\mathrm { e } ^ { - \mathrm { i } \varphi / 3 } , \mathrm { e } ^ { - \mathrm { i } ( \breve { \varphi } + \breve { 2 } \pi ) / 3 } \mathrm { e t } \mathrm { e } ^ { - \mathrm { i } ( \varphi - 2 \pi ) / 3 }$ , On en déduit alors la factorisation de $R _ { \varphi }$ dans $\mathbb { R } [ X ]$ suivante : 

$$
R _ {\varphi} = \left(X ^ {2} - 2 X \cos \frac {\varphi}{3} + 1\right) \left(X ^ {2} - 2 X \cos \frac {\varphi + 2 \pi}{3} + 1\right) \left(X ^ {2} - 2 X \cos \frac {\varphi - 2 \pi}{3} + 1\right).
$$

Cette factorisation est irréductible dans $\mathbb { R } [ X ]$ lorsque $\varphi \in ] 0 , \pi [$ . Dans le cas particulier où $\varphi = 0 ,$ on a : 

$$
R _ {\varphi = 0} = (X ^ {2} - 2 X + 1) (X ^ {2} + X + 1) ^ {2} = (X - 1) ^ {2} (X ^ {2} + X + 1) ^ {2}.
$$

Cette dernière factorisation est irréductible dans JR. [X] . 

## Solution de l'exercice 8

Dans cet exercice, n est un entier naturel non nul. 1 - Les racines dans C de l'équation $z ^ { 4 n } - 1 = 0$ sont les nombres complexes $z _ { k } = \mathrm { e } ^ { \mathrm { i } k \pi / 2 n }$ avec k un entier variant de 0 à $4 n - 1$ . Il y en a $_ { 4 n }$ . Ce sont les racines 4n-ièmes de l 'unité. En particulier , 

$$
- \mathrm{pour} k = n: z _ {n} = \mathrm{e} ^ {\mathrm{i} \pi / 2} = \mathrm{i},
$$

$$
- \mathrm{pour} k = 2 n: z _ {2 n} = \mathrm{e} ^ {\mathrm{i} \pi} = - 1,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/06742b74b5609d21874635b0556e90b82d016b591464b1ca4f627cfb7605cfdf.jpg)


$$
- \text {   pour   } k = 3 n: z _ {3 n} = \mathrm{e} ^ {\mathrm{i} 3 \pi / 2} = \mathrm{e} ^ {- \mathrm{i} \pi / 2} = - \mathrm{i}.
$$

On remarque que $z _ { 0 } ^ { 4 } = z _ { n } ^ { 4 } = z _ { 2 n } ^ { 4 } = z _ { 3 n } ^ { 4 } = 1$ . Ainsi, les quatre complexes $z _ { 0 } , z _ { n }$ 6 $z _ { 2 n } , z _ { 3 n }$ sont les racines quatrièmes de l 'unité. 

2 - Pour vérifier l'égalité $\begin{array} { r } { X ^ { 4 n } - 1 = ( X ^ { 4 } - 1 ) \sum _ { k = 0 } ^ { n - 1 } X ^ { 4 k } } \end{array}$ , il sufit de développer le terme de droite (voir par exemple la correction de l'exercice 5 donnée en page 87) . 

3 - En efectuant le changement d'indice $k ^ { \prime } = 4 n - k ,$ on obtient : 

$$
\prod_ {k = 2 n + 1} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = \prod_ {k ^ {\prime} = 2 n - 1} ^ {1} (X - \mathrm{e} ^ {\mathrm{i} (4 n - k ^ {\prime}) \pi / 2 n}) = \prod_ {k ^ {\prime} = 1} ^ {2 n - 1} (X - \mathrm{e} ^ {- \mathrm{i} k ^ {\prime} \pi / 2 n}).
$$

Puisque l'indice $k ^ { \prime }$ est muet , il peut être finalement remplacé par k. On a donc : 

$$
\prod_ {k = 2 n + 1} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = \prod_ {k = 1} ^ {2 n - 1} (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}).\tag{12}
$$

De même, en efectuant le changement d'indice $k ^ { \prime } = 2 n - k ,$ , on obtient : 

$$
\begin{array}{l} \prod_ {k = n + 1} ^ {2 n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ] \\ = \prod_ {k ^ {\prime} = n - 1} ^ {1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} (2 n - k ^ {\prime}) \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} (2 n - k ^ {\prime}) \pi / 2 n}) \Big ] \\ = \prod_ {k ^ {\prime} = 1} ^ {n - 1} \Big [ (X + \mathrm{e} ^ {- \mathrm{i} k ^ {\prime} \pi / 2 n}) (X + \mathrm{e} ^ {\mathrm{i} k ^ {\prime} \pi / 2 n}) \Big ]. \end{array}
$$

Comme précédemment , on remplace finalement l'indice $k ^ { \prime }$ par k. On a donc : 

$$
\prod_ {k = n + 1} ^ {2 n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ] = \prod_ {k = 1} ^ {n - 1} \Big [ (X + \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) (X + \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) \Big ].\tag{13}
$$

Procédons en deux étapes . Commençons par isoler dans $\begin{array} { r } { \prod _ { k = 0 } ^ { 4 n - 1 } ( X - \mathrm { e } ^ { \mathrm { i } k \pi / 2 n } ) } \end{array}$ les indices $k = 0$ et $k = 2 n$ (on retrouve alors les deux racines réelles $z _ { 0 } = 1$ et $z _ { 2 n } = \mathrm { e } ^ { \mathrm { i } \pi } = - 1 )$ . En remarquant que $( X - 1 ) ( X + 1 ) = X ^ { 2 } - 1$ , on a : 

$$
\prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = (X ^ {2} - 1) \prod_ {k = 1} ^ {2 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) \prod_ {k = 2 n + 1} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}).
$$

D 'où, en utilisant ( 1 2) puis en regroupant les deux produits : 

$$
\prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = (X ^ {2} - 1) \prod_ {k = 1} ^ {2 n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ].
$$

Isolons à présent dans le dernier produit l 'indice $k = n$ (on retrouve cette fois-ci les deux racines imaginaires pures $z _ { n } = \mathrm { e } ^ { \mathrm { i } \pi / 2 } = \mathrm { i }$ et $z _ { 3 n } = \mathrm { e } ^ { - \mathrm { i } \pi / 2 } = - \mathrm { i } )$ . En remarquant que $( X - \mathrm { i } ) ( X + \mathrm { i } ) = X ^ { 2 } + 1$ , on obtient : 

$$
\begin{array}{r l} \prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = & \underbrace {(X ^ {2} - 1) (X ^ {2} + 1)} _ {= X ^ {4} - 1} \prod_ {k = 1} ^ {n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ] \\ & \times \prod_ {k = n + 1} ^ {2 n - 1} \Big [ (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) \Big ]. \end{array}
$$

D 'où, en utilisant ( 13) puis en regroupant les deux produits et enfin en réordonnant les facteurs apparaissant dans le produit : 

$$
\begin{array}{l} \prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = \\ (X ^ {4} - 1) \prod_ {k = 1} ^ {n - 1} \Big [ \underbrace {(X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) (X + \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n})} _ {= X ^ {2} - 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1} \underbrace {(X - \mathrm{e} ^ {- \mathrm{i} k \pi / 2 n}) (X + \mathrm{e} ^ {\mathrm{i} k \pi / 2 n})} _ {= X ^ {2} + 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1} \Big ], \end{array}
$$

ce qui nous donne : 

$$
\prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}) = (X ^ {4} - 1) \prod_ {k = 1} ^ {n - 1} (X ^ {2} - 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1) (X ^ {2} + 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1).
$$

4 - Considérons le polynôme $P \in \mathbb { C } [ X ]$ défini par $P = X ^ { 4 n } - 1$ . Ce polynôme admet 4n racines distinctes sur <C. Elles ont été calculées à la première question . Son terme de plus haut degré ayant pour coeficient 1 , la décomposition de P en facteurs irréductibles dans <C s 'écrit : 

$$
X ^ {4 n} - 1 = \prod_ {k = 0} ^ {4 n - 1} (X - \mathrm{e} ^ {\mathrm{i} k \pi / 2 n}).
$$

Enfin, utilisant les égalités établies à la première question et à la deuxième question, on en déduit : 

$$
\sum_ {k = 0} ^ {n - 1} X ^ {4 k} = \prod_ {k = 1} ^ {n - 1} (X ^ {2} - 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1) (X ^ {2} + 2 \mathrm{i} X \sin \frac {k \pi}{2 n} - 1)
$$

et donc, pour tout $z \in \mathbb { C }$ 4 

$$
\sum_ {k = 0} ^ {n - 1} z ^ {4 k} = \prod_ {k = 1} ^ {n - 1} (z ^ {2} - 2 \mathrm{i} z \sin {\frac {k \pi}{2 n}} - 1) (z ^ {2} + 2 \mathrm{i} z \sin {\frac {k \pi}{2 n}} - 1).
$$

5 - En choisissant $z = 1$ dans cette dernière égalité, on obtient : 

$$
n = \prod_ {k = 1} ^ {n - 1} \left[ (- 2 \mathrm{i} \sin \frac {k \pi}{2 n}) (2 \mathrm{i} \sin \frac {k \pi}{2 n}) \right] = 2 ^ {2 (n - 1)} \prod_ {k = 1} ^ {n - 1} \sin^ {2} \frac {k \pi}{2 n}
$$

dont on déduit : 

$$
\prod_ {k = 1} ^ {n - 1} \sin {\frac {k \pi}{2 n}} = \frac {\sqrt {n}}{2 ^ {n - 1}}.
$$

## Solution de l'exercice 9

En préambule à cet exercice, bien que cela ne soit pas demandé, on vérifie que, pour tout $n \in \mathbb { N } , B _ { n }$ est un polynôme de degré $n ,$ à coeficients dans Ql et normalisé (son coeficient de plus haut degré vaut 1 ) . Le cas $n = 0$ est immédiat car $B _ { 0 } = 1$ . Supposons (c'est notre hypothèse de récurrence) que $\begin{array} { r } { B _ { n } = \sum _ { k = 0 } ^ { n } b _ { k } X ^ { k } } \end{array}$ avec $b _ { 0 } , b _ { 1 } , \ldots , b _ { n }$ dans Ql et $b _ { n } = 1$ . Clairement , le polynôme $B _ { n + 1 } ^ { \prime }$ est de degré n puisqu 'il est égal à $( n + 1 ) B _ { n }$ . Le polynôme $B _ { n + 1 }$ est donc de degré $n + 1$ Écrivons-le comme suit : 

$$
B _ {n + 1} = \sum_ {k = 0} ^ {n + 1} a _ {k} X ^ {k}.
$$

On a alors : 

$$
B _ {n + 1} ^ {\prime} = \sum_ {k = 1} ^ {n + 1} a _ {k} k X ^ {k - 1} = \sum_ {\ell = 0} ^ {n} a _ {\ell + 1} (\ell + 1) X ^ {\ell}
$$

où on a efectué le changement d 'indice $\ell = k - 1$ . L'indice étant muet , on peut à présent le remplacer par k. La relation $B _ { n + 1 } ^ { \prime } = ( n + 1 ) B _ { n }$ s'écrit ainsi : 

$$
\sum_ {k = 0} ^ {n} a _ {k + 1} (k + 1) X ^ {k} = \sum_ {k = 0} ^ {n} (n + 1) b _ {k} X ^ {k}.
$$

D 'où, par identification des coeficients, 

$$
\forall k \in \{0, 1, \dots , n \} a _ {k + 1} = \frac {n + 1}{k + 1} b _ {k},
$$

ce qui montre, d'une part , que les coeficients $a _ { 1 } , a _ { 2 } , \ldots , a _ { n } , a _ { n + 1 }$ sont dans Q puisque, par hypothèse, $b _ { 0 } , b _ { 1 } , \ldots , b _ { n }$ appartiennent à Q, et, d'autre part , que $a _ { n + 1 } = 1$ car, par hypothèse, $b _ { n } = 1$ . Il reste à vérifier que $a _ { 0 } \in \mathbb { Q } .$ . On a : 

$$
\int_ {0} ^ {1} \widetilde {B} _ {n + 1} (x) \mathrm{d} x = \int_ {0} ^ {1} \left[ \sum_ {k = 0} ^ {n + 1} a _ {k} x ^ {k} \right] \mathrm{d} x = \sum_ {k = 0} ^ {n + 1} \left[ a _ {k} \int_ {0} ^ {1} x ^ {k} \mathrm{d} x \right] = a _ {0} + \sum_ {k = 1} ^ {n + 1} \frac {a _ {k}}{k + 1}.
$$

Or, $\int _ { 0 } ^ { 1 } \widetilde { B } _ { n + 1 } ( x ) \mathrm { d } x = 0 .$ . Ainsi, $a _ { 0 } = - \sum _ { k = 1 } ^ { n + 1 } { \frac { a _ { k } } { k + 1 } } ,$ ce qui montre que $a _ { 0 } \in \mathbb { Q }$ 

1 - On trouve : 

$$
B _ {1} = X - \frac {1}{2}, \quad B _ {2} = X ^ {2} - X + \frac {1}{6},
$$

$$
B _ {3} = X ^ {3} - \frac {3}{2} X ^ {2} + \frac {1}{2} X, \quad B _ {4} = X ^ {4} - 2 X ^ {3} + X ^ {2} - \frac {1}{3 0}.
$$

2 - Soit $n \in \mathbb { N }$ tel que $n \geqslant 2$ . De l'égalité $B _ { n } ^ { \prime } = n B _ { n - 1 }$ on ${ \mathrm { d e d u i t } } ^ { ( 5 ) }$ 

$$
\widetilde {B} _ {n} (1) - \widetilde {B} _ {n} (0) = \int_ {0} ^ {1} \widetilde {B} _ {n} ^ {\prime} (x) \mathrm{d} x = n \int_ {0} ^ {1} \widetilde {B} _ {n - 1} (x) \mathrm{d} x.
$$

O r , $\int _ { 0 } ^ { 1 } \widetilde { B } _ { n - 1 } ( x ) \mathrm { d } x = 0 .$ . Donc, Bn ( l ) = Bn (O) . 

3 - Le cas $n = 1$ est immédiat car $Q _ { 1 } = ( ( X + 1 ) - 1 / 2 ) - ( X - 1 / 2 ) = 1$ . Soit $n \geqslant 1$ . Supposons que $Q _ { n } = n X ^ { n - 1 }$ (c'est notre hypothèse de récurrence) et déduisons-en que $Q _ { n + 1 } = ( n + 1 ) X ^ { n }$ . On a : 

$$
\forall x \in \mathbb {R} \quad \widetilde {Q} _ {n + 1} (x) = \widetilde {B} _ {n + 1} (x + 1) - \widetilde {B} _ {n + 1} (x).
$$

D 'où, par dérivation : 

$$
\begin{array}{r c l} \forall x \in \mathbb {R} & \widetilde {Q} _ {n + 1} ^ {\prime} (x) & = \widetilde {B} _ {n + 1} ^ {\prime} (x + 1) - \widetilde {B} _ {n + 1} ^ {\prime} (x) \\ & = & (n + 1) \widetilde {B} _ {n} (x + 1) - (n + 1) \widetilde {B} _ {n} (x) \\ & = & (n + 1) \widetilde {Q} _ {n} (x), \end{array}
$$

c'est-à-dire $: Q _ { n + 1 } ^ { \prime } = ( n + 1 ) Q _ { n }$ . <sub>Utilisant</sub> <sub>alors</sub> <sub>l'hypothèse</sub> <sub>de</sub> <sub>récurrence,</sub> <sub>on</sub> obtient : $Q _ { n + 1 } ^ { \prime } = ( n + 1 ) n X ^ { n - 1 }$ ce qui implique : 

$$
Q _ {n + 1} = (n + 1) X ^ {n} + \beta
$$

où $\beta$ est une constante que l'on détermine facilement en évaluant $\widetilde { Q } _ { n + 1 }$ en O. On a en efet $\widetilde { Q } _ { n + 1 } ( 0 ) = \beta$ e t $\widetilde Q _ { n + 1 } ( 0 ) = \widetilde B _ { n + 1 } ( 1 ) - \widetilde B _ { n + 1 } ( 0 )$ . <sub>Or,</sub> <sub>d'après</sub> <sub>la</sub> question précédente, $\widetilde { B } _ { n + 1 } ( 1 ) = \widetilde { B } _ { n + 1 } ( 0 ) . \mathrm { O n }$ obtient ainsi $\beta = 0$ ce qui montre que $Q _ { n + 1 } = ( n + 1 ) X ^ { n }$ et termine la récurrence. 

<sub>4</sub> <sub>- Soient</sub> k <sub>et</sub> n <sub>deux</sub> <sub>entiers</sub> <sub>naturels</sub> <sub>tels</sub> <sub>que</sub> $k \geqslant 1$ et $n \geqslant 1$ . <sub>D 'après</sub> <sub>la</sub> question précédente, ${ \widetilde { Q } } _ { n + 1 } ( \ell ) = ( n + 1 ) \ell ^ { n }$ pour tout $\ell \in \{ 1 , \ldots , k \}$ . <sub>D 'où</sub> <sub>:</sub> 

$$
\underbrace {1 + 2 ^ {n} + \ldots + k ^ {n}} _ {= S _ {k} ^ {(n)}} = \frac {1}{n + 1} \left(\widetilde {Q} _ {n + 1} (1) + \widetilde {Q} _ {n + 1} (2) + \ldots + \widetilde {Q} _ {n + 1} (k)\right).
$$

Or, $\widetilde Q _ { n + 1 } ( \ell ) = \widetilde B _ { n + 1 } ( \ell + 1 ) - \widetilde B _ { n + 1 } ( \ell )$ pour tout $\ell \in \{ 1 , \ldots , k \}$ . <sub>Ainsi ,</sub> 

$$
\begin{array}{r c l} S _ {k} ^ {(n)} & = & \frac {1}{n + 1} \sum_ {\ell = 1} ^ {k} \widetilde {Q} _ {n + 1} (\ell) = \frac {1}{n + 1} \sum_ {\ell = 1} ^ {k} \Bigl (\widetilde {B} _ {n + 1} (\ell + 1) - \widetilde {B} _ {n + 1} (\ell) \Bigr) \\ & = & \frac {1}{n + 1} \left[ \sum_ {\ell = 1} ^ {k} \widetilde {B} _ {n + 1} (\ell + 1) - \sum_ {\ell = 1} ^ {k} \widetilde {B} _ {n + 1} (\ell) \right] \\ & = & \frac {1}{n + 1} \left[ \sum_ {\ell^ {\prime} = 2} ^ {k + 1} \widetilde {B} _ {n + 1} (\ell^ {\prime}) - \sum_ {\ell = 1} ^ {k} \widetilde {B} _ {n + 1} (\ell) \right]. \end{array}
$$

où on a efectué le changement d'indice $\ell ^ { \prime } = \ell + 1$ . <sub>L'indice</sub> <sub>est</sub> <sub>muet .</sub> <sub>On</sub> <sub>peut</sub> <sub>finalement</sub> <sub>le</sub> <sub>remplacer</sub> <sub>par</sub> e. <sub>On</sub> <sub>obtient</sub> <sub>alors</sub> <sub>:</sub> 

$$
S _ {k} ^ {(n)} = \frac {1}{n + 1} \left[ \sum_ {\ell = 2} ^ {k + 1} \widetilde {B} _ {n + 1} (\ell) - \sum_ {\ell = 1} ^ {k} \widetilde {B} _ {n + 1} (\ell) \right].
$$

En isolant le terme d'indice $\ell = k + 1$ dans le première somme et celui d'indice $\ell = 1$ dans la seconde, les deux sommes restantes $\mathbf { s } ^ { \prime }$ annulant alors, on obtient : 

$$
S _ {k} ^ {(n)} = \frac {1}{n + 1} \left(\widetilde {B} _ {n + 1} (k + 1) - \widetilde {B} _ {n + 1} (1)\right).
$$

5 Soit $k \in \mathbb N$ tel que $k \geqslant 1$ . <sub>En</sub> <sub>utilisant</sub> <sub>les</sub> <sub>expressions</sub> <sub>des</sub> <sub>polynômes</sub> $B _ { 2 } , B _ { 3 }$ et $B _ { 4 }$ (voir question 1 ) , on trouve : 

$$
S _ {k} ^ {(1)} = \frac {(k + 1) k}{2}, \quad S _ {k} ^ {(2)} = \frac {k (k + 1) (2 k + 1)}{6} \quad \text {et} \quad S _ {k} ^ {(3)} = \frac {k ^ {2} (k + 1) ^ {2}}{4}.
$$

6 - Le résultat s 'obtient par récurrence sur n. Le cas $n = 0$ est immédiat puisque $B _ { 0 } = 1$ et $( - 1 ) ^ { 0 } = 1$ . Soit $n \in \mathbb { N }$ . Supposons que $\widetilde { B } _ { n } ( 1 - x ) = ( - 1 ) ^ { n } \widetilde { B } _ { n } ( x )$ pour tout x appartenant à IR (c'est notre hypothèse de récurrence) et montrons que $\widetilde { B } _ { n + 1 } ( 1 - x ) = ( - 1 ) ^ { n + 1 } \widetilde { B } _ { n + 1 } ( x )$ pour tout $x \in \mathbb { R }$ Soit $x \in \mathbb { R }$ Dérivons l'application $x \in \mathbb { R } \longmapsto { \ddot { B } } _ { n + 1 } ( 1 - x )$ par la formule de dérivation des fonctions composées : 

$$
\left(\widetilde {B} _ {n + 1} (1 - x)\right) ^ {\prime} = - \widetilde {B} _ {n + 1} ^ {\prime} (1 - x) = - (n + 1) \widetilde {B} _ {n} (1 - x)
$$

où on a utilisé que $B _ { n + 1 } ^ { \prime } = ( n + 1 ) B _ { n }$ (par définition d'un polynôme de Ber noulli) . Utilisons à présent l 'hypothèse de récurrence. O n obtient : 

$$
\left(\widetilde {B} _ {n + 1} (1 - x)\right) ^ {\prime} = (- 1) ^ {n + 1} (n + 1) \widetilde {B} _ {n} (x) = (- 1) ^ {n + 1} \left(\widetilde {B} _ {n + 1} (x)\right) ^ {\prime}
$$

où on a encore utilisé que $B _ { n + 1 } ^ { \prime } = ( n + 1 ) B _ { n }$ . On en déduit alors , par un simple calcul de primitive, que 

$$
\widetilde {B} _ {n + 1} (1 - x) = (- 1) ^ {n + 1} \widetilde {B} _ {n + 1} (x) + \alpha
$$

où a est une constante que l 'on détermine en intégrant entre 0 et 1 : 

$$
\int_ {0} ^ {1} \widetilde {B} _ {n + 1} (1 - x) \mathrm{d} x = (- 1) ^ {n + 1} \int_ {0} ^ {1} \widetilde {B} _ {n + 1} (x) \mathrm{d} x + \alpha .
$$

L 'intégrale du membre de droite est nulle $( { \mathrm { c } } { \mathrm { e s t } }$ une des propriétés des polynômes de Bernoulli) . Celle du membre de gauche est nulle aussi puisqu'en efectuant le changement de variable $y = 1 - x ,$ , on obtient : 

$$
\int_ {0} ^ {1} \widetilde {B} _ {n + 1} (1 - x) \mathrm{d} x = \int_ {0} ^ {1} \widetilde {B} _ {n + 1} (y) \mathrm{d} y = 0.
$$

On peut alors conclure que $\alpha = 0$ , ce qui termine la récurrence. On vient donc de démontrer que, pour tout entier naturel $n , \widetilde { B } _ { n } ( 1 - x ) = ( - 1 ) ^ { n } \widetilde { B } _ { n } ( x )$ et ce pour tout $x \in \mathbb { R }$ En particulier, en prenant $x = 0 _ { ; }$ , on a : 

$$
\widetilde {B} _ {n} (1) = (- 1) ^ {n} \widetilde {B} _ {n} (0).
$$

On a donc $\widetilde { B } _ { n } ( 1 ) = \widetilde { B } _ { n } ( 0 )$ si n est pair $( \mathrm { c } ^ { \mathrm { { \prime } } } \mathrm { e s t - \mathrm { a - d i r e } }$ si $n = 2 p$ avec $p \in \mathbb { N } )$ et $\widetilde { B } _ { n } ( 1 ) = - \widetilde { B } _ { n } ( 0 )$ si n est impair $( \mathbf { c } ^ { \prime } \mathbf { e s t - \dot { a } - d i r e }$ si $n = 2 p + 1$ avec $p \in \mathbb { N } )$ . En combinant ce résultat avec $\widetilde { B } _ { n } ( 0 ) = \widetilde { B } _ { n } ( 1 )$ pour tout $n \geqslant 2$ (résultat démontré à la deuxième question) , on en déduit que $b _ { 2 p + 1 } = 0$ pour tout $p \geqslant 1$ . Attention, $b _ { 1 } = \widetilde { B } _ { 1 } ( 0 ) = - 1 / 2 \neq 0$ 

7 <sub>-</sub> Soient x , y dans R Soit $n \in \mathbb { N }$ . D 'après la formule de Taylor, on a : 

$$
\widetilde {B} _ {n} (x + y) = \sum_ {k = 0} ^ {n} \frac {\widetilde {B _ {n} ^ {(k)}} (x)}{k !} y ^ {k}.
$$

Il sufit alors de vérifier que $\widetilde { B _ { n } ^ { ( k ) } } ( x ) = \frac { n ! } { ( n - k ) ! } \widetilde { B } _ { n - k } ( x )$ , <sub>c'est-à-dire</sub> 

$$
\widetilde {B _ {n} ^ {(k)}} (x) = n (n - 1) (n - 2) \dots (n - k + 1) \widetilde {B} _ {n - k} (x).
$$

Partant de la relation $B _ { n } ^ { \prime } = n B _ { n - 1 }$ définissant les polynômes de Bernoulli, on obtient, par dérivation successive : 

$$
\begin{array}{r l r} {B _ {n} ^ {\prime \prime}} & = & {n (n - 1) B _ {n - 2},} \\ {B _ {n} ^ {\prime \prime \prime}} & = & {n (n - 1) (n - 2) B _ {n - 3},} \end{array}
$$

$$
{B _ {n} ^ {(k)}} = {n (n - 1) (n - 2) \ldots (n - k + 1) B _ {n - k},}
$$

ce qui termine la démonstration (il sufit de revenir aux applications polynomiales associées) . 

8 La première égalité s 'obtient en prenant $x = 0$ dans l'égalité démontrée à la question précédente. La deuxième s'obtient en efectuant un changement d'indice dans la sommation . Par ailleurs , 

$$
\widetilde {B} _ {n} (1) = \sum_ {k = 0} ^ {n} \binom {n} {k} b _ {k} = \sum_ {k = 0} ^ {n - 1} \binom {n} {k} b _ {k} + b _ {n} = \sum_ {k = 0} ^ {n - 1} \binom {n} {k} b _ {k} + \widetilde {B} _ {n} (0).
$$

$\mathrm { O r } , \widetilde { B } _ { n } ( 1 ) = \widetilde { B } _ { n } ( 0 )$ dès que $n \geqslant 2$ . <sub>Ainsi ,</sub> $\sum _ { k = 0 } ^ { n - 1 } { \binom { n } { k } } b _ { k } = 0$ pour tout $n \geqslant 2$ 

## Solution de l'exercice 1 0

1 Raisonnons par l'absurde. Considérons dans IR [X] deux polynômes distincts $P$ et $Q ,$ , <sub>de</sub> <sub>degrés</sub> <sub>inférieurs</sub> <sub>ou</sub> <sub>égaux</sub> <sub>à</sub> $n ,$ tels que $\tilde { P } ( x _ { j } ) = y _ { j } = \tilde { Q } ( x _ { j } )$ pour tout $j \in \{ 0 , \ldots , n \}$ . <sub>On</sub> <sub>en</sub> <sub>déduit</sub> <sub>que</sub> $\widetilde P ( x _ { j } ) - \widetilde Q ( x _ { j } ) = 0$ pour tout $j \in \{ 0 , \ldots , n \}$ ou encore, de manière équivalente, que 

$$
\forall j \in \{0, \dots , n \} \quad (\widetilde {P - Q}) (x _ {j}) = 0,
$$

ce qui signifie que le polynôme $P - Q$ qui est non nul (puisque, par hypothèse, $P \neq Q )$ et de degré inférieur ou égal à $n ,$ possède $n + 1$ racines , ce qui est impossible. L'unicité est démontrée. 

2 Soit $i \in \{ 0 , 1 , \ldots , n \}$ . <sub>Le</sub> <sub>polynôme</sub> $L _ { i } \in \mathbb { R } [ X ]$ , de degré inférieur ou égal à $n ,$ est défini par $\widetilde { L } _ { i } ( x _ { i } ) = 1$ et par $\widetilde { L } _ { i } ( x _ { j } ) = 0$ pour tout $j \neq i$ . <sub>Il</sub> <sub>admet</sub> <sub>ainsi</sub> pour racines tous les réels $x _ { j }$ avec $j \in \{ 0 , 1 , . . . , n \} \setminus \{ i \}$ . <sub>On</sub> <sub>en</sub> <sub>dénombre</sub> n Le polynôme $L _ { i }$ se factorise donc sous la forme suivante : 

$$
L_{i} = \alpha_{i}\prod_{\substack{j = 0\\ j\neq i}}^{n}(X - x_{j})
$$

avec $\alpha _ { i }$ une constante réelle. Déterminons-la. On sait que $\widetilde { L } _ { i } ( x _ { i } ) = 1$ . Ainsi , 

$$
\alpha_{i}\prod_{\substack{j = 0\\ j\neq i}}^{n}(x_{i} - x_{j}) = 1 \quad \text{d'où} \quad \alpha_{i} = 1 / \prod_{\substack{j = 0\\ j\neq i}}^{n}(x_{i} - x_{j})
$$

puisque les $x _ { j } , 0 \leqslant j \leqslant n ,$ sont distincts deux à deux. On en déduit : 

$$
\forall x\in \mathbb{R}\quad \widetilde{L}_{i}(x) = \prod_{\substack{j = 0\\ j\neq i}}^{n}\frac{x - x_{j}}{x_{i} - x_{j}}.
$$

3 - Le polynôme d'interpolation de Lagrange des points $\mathcal { M } _ { 0 } , \ldots , \mathcal { M } _ { n }$ s 'écrit : 

$$
P = \sum_ {i = 0} ^ {n} y _ {i} L _ {i}.
$$

C 'est en efet un polynôme de IR [X] . De plus, son degré est bien inférieur ou égal à n. Enfin, il interpole bien les $n + 1$ points $\mathcal { M } _ { 0 } , \ldots , \mathcal { M } _ { n }$ puisqu'il vérifie 

$$
\forall j \in \{0, \dots , n \} \quad \widetilde {P} (x _ {j}) = \sum_ {i = 0} ^ {n} y _ {i} \widetilde {L} _ {i} (x _ {j}) = y _ {j}.
$$

4 - On vérifie que 

$$
\begin{array}{l l} L _ {0} = - \frac {X (X - 1) (X - 2)}{6}, & L _ {1} = \frac {(X + 1) (X - 1) (X - 2)}{2}, \\ L _ {2} = - \frac {X (X + 1) (X - 2)}{2}, & L _ {3} = \frac {X (X - 1) (X + 1)}{6}. \end{array}
$$

On en déduit : 

$$
P = \frac {X (X - 1) (X - 2)}{6} - \frac {X (X + 1) (X - 2)}{2} = - \frac {X (X ^ {2} - 4)}{3}.
$$

# Le corps des fractions rationnelles

Dans ce chapitre, IK désigne un corps commutatif qui peut être lR ou C. Nous avons vu que l'ensemble IK[X] des polynômes à coeficients dans IK possède une structure d'anneau commutatif. De plus, si le produit de deux polynômes de IK[X] est nul alors l'un ou l'autre de ces deux polynômes est nécessairement nul (l'anneau des polynômes est un anneau intègre) . Malheureusement , IK[X] ne possède pas une structure de corps car seuls les polynômes constants et non nuls sont inversibles (c'est-à-dire symétrisable pour la multiplication) . Nous allons définir dans ce chapitre un nouvel ensemble, que nous noterons IK(X) (remarquer la présence de parenthèses à la place des crochets) , qui « englobe » IK[X] et qui possède, lui , une structure de corps (commutatif) . 

Afin d'alléger les notations, on note par la même lettre un polynôme et sa fonction polynomiale associée. 

## 7.1 Les fractions rationnelles

## 7.1.1 Définition d'une fraction rationnelle

On note $\mathbb { K } [ X ] ^ { * }$ l 'ensemble des polynômes à coeficients dans IK privé du polynôme nul. Autrement dit, 

$$
\mathbb {K} [ X ] ^ {*} \stackrel {{n o t.}} {{=}} \mathbb {K} [ X ] \setminus \{0 _ {\mathbb {K} [ X ]} \}.
$$

On considère sur l'ensemble $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ la relation $\mathcal { R }$ définie comme suit : deux couples $( A _ { 1 } , B _ { 1 } )$ et $( A _ { 2 } , B _ { 2 } )$ de $\bar { \mathbb { K } } [ \bar { X } ] \times \mathbb { K } [ X ] ^ { * }$ sont en relation par $\mathcal { R } ,$ et on note $( A _ { 1 } , B _ { 1 } ) \mathcal { R } ( A _ { 2 } , B _ { 2 } )$ , si 

$$
A _ {1} \times B _ {2} = A _ {2} \times B _ {1}.
$$

La relation n vérifie les trois propriétés suivantes . 

- Elle est réflexive : pour tout $( A , B ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * } , ( A , B ) \mathcal { R } ( A , B )$ . C 'est immédiat. 

- De plus, elle est symétrique : pour tous $( A _ { 1 } , B _ { 1 } ) , ( A _ { 2 } , B _ { 2 } )$ appartenant à $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ 

$$
(A _ {1}, B _ {1}) \mathcal {R} (A _ {2}, B _ {2}) \quad \Longrightarrow \quad (A _ {2}, B _ {2}) \mathcal {R} (A _ {1}, B _ {1}).
$$

Cela se déduit de la propriété de symétrie de l'égalité. 

- Enfin, elle est transitive. Pour $\mathbf { s } ^ { \prime } \mathbf { e n }$ convaincre, prenons $( A _ { 1 } , B _ { 1 } ) , ( A _ { 2 } , B _ { 2 } )$ $( A _ { 3 } , B _ { 3 } )$ trois couples de $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ tels que 

$$
(A _ {1}, B _ {1}) \mathcal {R} (A _ {2}, B _ {2}) \quad \text { et } \quad (A _ {2}, B _ {2}) \mathcal {R} (A _ {3}, B _ {3}),
$$

c'est-à-dire tels que 

$$
A _ {1} \times B _ {2} = A _ {2} \times B _ {1},\tag{1}
$$

$$
A _ {2} \times B _ {3} = A _ {3} \times B _ {2}.\tag{2}
$$

On vérifie les égalités suivantes : 

$$
\begin{array}{r c l r c l} (A _ {1} \times B _ {3}) \times B _ {2} & = & (A _ {1} \times B _ {2}) \times B _ {3} & = & (A _ {2} \times B _ {1}) \times B _ {3} & \text { d'après(1) } \\ & = & (A _ {2} \times B _ {3}) \times B _ {1} & = & (A _ {3} \times B _ {2}) \times B _ {1} & \text { d'après(2) } \\ & = & (A _ {3} \times B _ {1}) \times B _ {2}. \end{array}
$$

On a donc obtenu l'égalité : 

$$
\left(\left(A _ {1} \times B _ {3}\right) - \left(A _ {3} \times B _ {1}\right)\right) \times B _ {2} = 0 _ {\mathbb {K} [ X ]}.
$$

Puisque $B _ { 2 } \neq 0 _ { \mathbb { K } [ X ] }$ et puisqu'il n'existe pas de diviseur de zéro dans OC [X] , on en déduit : 

$$
A _ {1} \times B _ {3} = A _ {3} \times B _ {1},
$$

c'est-à-dire : 

$$
(A _ {1}, B _ {1}) \mathcal {R} (A _ {3}, B _ {3}).
$$

La relation n définit ainsi une relation d 'équivalence (voir la définition 2.28, page 57) sur $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ 

Cela donne u n sens à la définition suivante. 

DÉFINITION 7. 1 X Pour tout $( A , B ) \in \mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ , on appelle fraction rationnelle sur OC, et on note $A / B _ { \mathrm { { i } } }$ , la classe d 'équivalence du couple $( A , B )$ modulo n. En d 'autres termes, 

$$
\frac {A}{B} \stackrel {d e f.} {=} \Big \{(C, D) \in \mathbb {K} [ X ] \times \mathbb {K} [ X ] ^ {*} \Big | A \times D = C \times B \Big \}.
$$

Le couple $( A , B )$ de $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ est alors un représentant de la fraction rationnelle $A / B$ . Le polynôme A se nomme le numérateur et B le dénomina teur. 

X On note OC(X) l 'ensemble quotient de $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ par la relation d 'équi valence n. En d 'autres termes, 

$$
\mathbb {K} (X) \stackrel {{d e f.}} {{=}} \left\{\frac {A}{B} \Big | (A, B) \in \mathbb {K} [ X ] \times \mathbb {K} [ X ] ^ {*} \right\}.
$$

On déduit des propriétés de réflexivité, de symétrie et de transitivité de n (voir la remarque page 57) , qu'une condition nécessaire et sufisante pour que deux fractions rationnelles $A / B$ et $C / D$ soient égales est que l'on ait $A \times D = C \times B$ Autrement dit, pour tous $( A , B ) , ( C , D )$ appartenant à $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ 

$$
{\frac {A}{B}} = {\frac {C}{D}} \iff A \times D = C \times B.
$$

O n rappelle que tous les éléments d 'une même classe d 'équivalence sont représentants de la classe à laquelle ils appartiennent. Tout couple $( C , D )$ de $\mathbb { K } [ X ] \times \mathbb { K } [ X ] ^ { * }$ vérifiant $A \times D \ = \ C \times B$ peut donc être considéré comme représentant de la fraction rationnelle $A / B$ . Un représentant de la fraction rationnelle $A / B$ s'écrit sous la forme 

$$
(P \times A, P \times B)
$$

avec $P$ un polynôme de $\mathbb { K } [ X ]$ . Par exemple, les deux fractions 

$$
F _ {1} = \frac {X ^ {5} - 3 X ^ {4} - X ^ {3} + 3 X ^ {2}}{X ^ {3} - 6 X ^ {2} + 1 1 X - 6} \quad \text {et} \quad F _ {2} = \frac {X ^ {4} - X ^ {2}}{X ^ {2} - 3 X + 2}
$$

sont égales car 

$$
X ^ {5} - 3 X ^ {4} - X ^ {3} + 3 X ^ {2} = (X - 3) (X ^ {4} - X ^ {2}),
$$

$$
X ^ {3} - 6 X ^ {2} + 1 1 X - 6 = (X - 3) (X ^ {2} - 3 X + 2).
$$

DÉFINITION 7.2 On appelle représentant irréductible (ou forme irréductible) d 'une fraction rationnelle non nulle F de $\mathbb { K } ( X )$ tout couple $( A , B )$ de $\mathbb { K } [ X ] \times \mathbb { K } [ X ]$ avec $A \neq 0 , B \neq 0$ et tel que A et $B$ ne possèdent pas $d e$ diviseurs communs 

Toute fraction rationnelle $F$ non nulle possède un représentant irréductible (ce résultat est admis) . Si le couple $( A , B )$ désigne ce représentant alors tout couple de la forme $( \lambda A , \lambda B )$ avec $\lambda \in \mathbb { K } ^ { \ast }$ est aussi un représentant irréductible de $F .$ On dit que $F$ admet pour forme irréductible la fraction rationnelle $A / B$ 

Exemple La fraction rationnelle $F = A / B$ de $\mathbb { R } ( X )$ avec 

$$
A = X ^ {4} - X ^ {2} \quad \mathrm{et} \quad B = X ^ {2} - 3 X + 2
$$

admet pour forme irréductible le couple $\left( X ^ { 2 } ( X + 1 ) , X - 2 \right)$ car 

$$
\frac {X ^ {4} - X ^ {2}}{X ^ {2} - 3 X + 2} = \frac {X ^ {2} (X - 1) (X + 1)}{(X - 1) (X - 2)} = \frac {X ^ {2} (X + 1)}{X - 2}
$$

et les polynômes $X ^ { 2 } ( X + 1 )$ et $X - 2$ , tous les deux non nuls, ne possèdent pas de diviseurs communs. 

## Opérations Sil $\mathbb { K } ( X )$

On munit l'ensemble OC(X) de deux lois de composition interne, l'addition et la multiplication, notées respectivement + et x , et définies pour tous $A _ { 1 } / B _ { 1 }$ $A _ { 2 } / B _ { 2 }$ appartenant à OC(X) par : 

$$
\frac {A _ {1}}{B _ {1}} + \frac {A _ {2}}{B _ {2}} \stackrel {{d e f.}} {{=}} \frac {A _ {1} \times B _ {2} + B _ {1} \times A _ {2}}{B _ {1} \times B _ {2}} \quad \text {et} \quad \frac {A _ {1}}{B _ {1}} \times \frac {A _ {2}}{B _ {2}} \stackrel {{d e f.}} {{=}} \frac {A _ {1} \times A _ {2}}{B _ {1} \times B _ {2}}.
$$

Ces deux lois sont légitimes car elles ne dépendent pas des représentants choisi pour chacune des fractions . Elles vérifient de plus les propriétés suivantes . 

La loi + est associative et commutative sur $\mathbb { K } ( X )$ . Elle admet pour élément neutre l'élément $0 _ { \mathbb { K } [ X ] } / 1 _ { \mathbb { K } [ X ] }$ car, pour tout $A / B \in \mathbb { K } ( X )$ , 

$$
\frac {A}{B} + \frac {0 _ {\mathbb {K} [ X ]}}{1 _ {\mathbb {K} [ X ]}} = \frac {A \times 1 _ {\mathbb {K} [ X ]} + 0 _ {\mathbb {K} [ X ]} \times B}{B \times 1 _ {\mathbb {K} [ X ]}} = \frac {A \times 1 _ {\mathbb {K} [ X ]}}{B \times 1 _ {\mathbb {K} [ X ]}} = \frac {A}{B}.
$$

Tout élément $A / B$ de $\mathbb { K } ( X )$ admet pour opposé la fraction rationnelle $\left( - A \right) / B$ que l'on note $- ( A / B )$ . 

- La loi x est distributive par rapport à la loi + . 

- L a loi x est associative et commutative sur $\mathbb { K } ( X )$ . L a fraction rationnelle $1 _ { \mathbb { K } [ X ] } / 1 _ { \mathbb { K } [ X ] }$ est l 'élément neutre pour la loi x car, pour tout $A / B \in \mathbb { K } ( X )$ , 

$$
\frac {A}{B} \times \frac {1 _ {\mathbb {K} [ X ]}}{1 _ {\mathbb {K} [ X ]}} = \frac {A \times 1 _ {\mathbb {K} [ X ]}}{B \times 1 _ {\mathbb {K} [ X ]}} = \frac {A}{B}.
$$

Toute fraction rationnelle $A / B$ non nulle admet un inverse. $\mathrm { C } '$ est la fraction rationnelle $B / A$ 

Muni de ces deux lois, l'ensemble $\mathbb { K } ( X )$ possède une structure de corps com mutatif. 

## Injection canonique de $\mathbb { K } [ X ]$ dans $\mathbb { K } ( X )$

Considérons l 'application $\Phi$ définie de l'ensemble $\mathbb { K } [ X ]$ des polynômes sur OC dans l'ensemble $\mathbb { K } ( X )$ des fractions rationnnelles sur OC par 

$$
\forall P \in \mathbb {K} [ X ] \quad \Phi (P) = \frac {P}{1 _ {\mathbb {K} [ X ]}}.
$$

Cette application est injective puisque, étant donnés deux polynômes $P$ et $Q$ de $\mathbb { K } [ X ] .$ , si $\Phi ( P ) = \Phi ( Q )$ alors, par définition de l'application $\Phi ,$ , on a $P / 1 _ { \mathbb { K } [ X ] } = Q / 1 _ { \mathbb { K } [ X ] }$ , ou, de manière équivalente, 

$$
P \times 1 _ {\mathbb {K} [ X ]} = Q \times 1 _ {\mathbb {K} [ X ]},
$$

c'est-à-dire : $P = Q$ . On l'appelle l'injection canonique de $\mathbb { K } [ X ]$ dans $\mathbb { K } ( X )$ Par l'intermédiaire d e cette injection, on identifie tout polynôme $P$ d e OC[X] à la fraction rationnelle $P / 1 _ { \mathbb { K } [ X ] }$ de $\mathbb { K } ( X )$ et on note : 

$$
\frac {P}{1 _ {\mathbb {K} [ X ]}} \stackrel {n o t.} {=} P
$$

où <I> est sous-entendue, l'écriture correcte étant $\ast P / 1 _ { \mathbb { K } [ X ] } = \Phi ( P ) \ \ast$ . On dit que l'on immerge l'ensemble des polynômes dans l'ensemble des fractions rationnelles et on note : 

$$
\mathbb {K} [ X ] \subset \mathbb {K} (X).
$$

Là encore, nous commettons un abus de notation puisque nous devrions plutôt écrire $\ast \ \Phi ( \mathbb { K } [ X ] ) \subset \mathbb { K } ( X ) \ \ast .$ . Ce faisant, on procède d'une manière analogue à celle utilisée lors de la construction du corps commutatif Q à partir de l'anneau commutatif intègre Z. 

## 7.1.2 Racines et pôles d'une fraction rationnelle

Commençons par définir les racines d 'une fraction rationnelle. 

DÉFINITION 7.3 Soit $F = A/B \in \mathbb{K}(X)$ une fraction rationnelle irréductible et non nulle. $\times$ On appelle racine de la fraction $F$ toute racine du polynôme $A$ dans $\mathbb{K}[X]$ . $\times$ On appelle ordre de multiplicité de la racine $\alpha$ de $F$ l'ordre de multiplicité de $\alpha$ en tant que racine de $A$ dans $\mathbb{K}[X]$ . 

Définissons maintenant les pôles d 'une fraction rationnelle. 

DÉFINITION 7.4 Soit $F = A/B \in \mathbb{K}(X)$ une fraction rationnelle irréductible et non nulle. $\times$ Le scalaire $\beta$ de $\mathbb{K}$ est appelé pôle de $F$ s'il est une racine du polynôme $B$ dans $\mathbb{K}[X]$ . $\times$ On appelle ordre de multiplicité du pôle $\beta$ de $F$ l'ordre de multiplicité de $\beta$ en tant que racine de $B$ dans $\mathbb{K}[X]$ . 

## Exemples

1 . La fraction $X ^ { 2 } ( X + 1 ) / ( X - 2 )$ de JR(X) admet pour racine - 1 (racine simple) et 0 (racine double) , et pour pôle 2 (pôle simple) . 

2. La fraction $( X - 4 ) ^ { 3 } / ( X ^ { 2 } + X + 1 )$ de JR(X) admet pour racine 4 (racine triple) . Elle n'admet aucun pôle (sous-entendu sur IR) . 

Remarque Comme c'était le cas pour les polynômes , les notions de racine et de pôle d'une fraction rationnelle dépendent du corps lK considéré. Considérons par exemple la fraction rationnelle irréductible suivante : 

$$
F = \frac {X ^ {2} + 1}{X ^ {2} + X + 1}.
$$

- Cette fraction rationnelle appartient à IR(X) . Elle ne possède aucune racine et aucun pôle sur R 

- Elle peut aussi s'interpréter comme un élément de <C (X) . Dans ce cas-là, elle admet pour racine (sur q les complexes i et -i (racines simples) et pour pôle (sur q les complexes j et $\bar { \bf j }$ (pôles simples). 

DÉFINITION 7.5 À toute fraction rationnelle $F = A/B$ de $\mathbb{K}(X)$ on associe la fonction $\widetilde{F}:\mathbb{K}\longrightarrow\mathbb{K}$ définie pour tout $x$ appartenant à $\mathbb{K}$ et distinct des pôles de $F$ par $\widetilde{F}(x)=\frac{\widetilde{A}(x)}{\widetilde{B}(x)}$ .
Cette fonction est appelée fonction rationnelle associée à $F$ . 

Remarque Contrairement à la fonction polynomiale $\widetilde { P } : \mathbb { K } \longrightarrow \mathbb { K }$ associée à un polynôme P de JK[X], qui est définie pour tout $x \in \mathbb { K }$ (on pourrait dans ce cas parler d'application plutôt que de fonction), la fonction rationnelle $\widetilde { F } : \mathbb { K } \longrightarrow \mathbb { K }$ associée à une fraction rationnelle $F$ de JK(X) n'est définie que sur l'ensemble lK privé des pôles de F. Si la fraction rationnelle possède au moins un pôle, alors son ensemble de définition est strictement inclus dans son ensemble de départ. 

Comme nous l'avons fait pour les polynômes, et ce afin d'alléger les notations, nous convenons de noter par la mêr�e lettre $F$ la fraction rationnelle F de JK[X] et sa fonction rationnelle associée $\widetilde { F } : \mathbb { K } \longrightarrow \mathbb { K }$ 

## 7.2 Décomposition d'une fraction rationnelle

## 7.2.l Partie entière d'une fraction rationnelle

Considérons une fraction rationnelle irréductible $A / B$ de JK(X) . Le degré de son numérateur n'est a priori pas inférieur strictement à celui de son dénomi nateur. Il est cependant toujours possible de se ramener à une fraction pour laquelle le degré du numérateur est inférieur strictement à celui du dénomina teur. Comment procéder ? La division euclidienne de A par B dans l'anneau des polynômes JK[X] nous assure l'existence et l'unicité de deux polynômes $Q$ et R de JK[X] tels que 

$$
A = B Q + R \quad \text { et } \quad \deg (R) <   \deg (B).
$$

On obtient alors , dans le corps des fractions rationnelles $\mathbb { K } ( X )$ 1, 

$$
{\frac {A}{B}} = Q + {\frac {R}{B}}
$$

puisque l'on a : 

$$
Q + \frac {R}{B} = \frac {Q}{1 _ {\mathbb {K} [ X ]}} + \frac {R}{B} = \frac {Q \times B + R \times 1 _ {\mathbb {K} [ X ]}}{1 _ {\mathbb {K} [ X ]} \times B} = \frac {Q B + R}{B} = \frac {A}{B}.
$$

La fraction rationnelle $A / B$ étant irréductible, la fraction rationnelle $R / B$ est elle-même irréductible et le degré de son numérateur est maintenant strictement inférieur à celui de son dénominateur. Le polynôme $Q$ se nomme partie entière de fa fraction rationnelle $A / B$ . Il est nul si $\deg ( A ) < \deg ( B )$ 

Exemple Considérons dans $\mathbb { R } ( X )$ la fraction rationnelle : 

$$
{\frac {A}{B}} = {\frac {X ^ {7} - X ^ {6} + X ^ {5} - X ^ {4} - X ^ {3} + X ^ {2} + 3 X + 1}{X ^ {6} - 2 X ^ {5} + 3 X ^ {4} - 4 X ^ {3} + 3 X ^ {2} - 2 X + 1}}.
$$

Quelle est sa partie entière ? On sait qu 'elle est non nulle car le degré de A est supérieur à celui de B. On l'obtient en efectuant la division euclidienne de A par $B$ : 

$$
A = B \times (X + 1) + 4 X.
$$

On en déduit : 

$$
{\frac {A}{B}} = X + 1 + {\frac {4 X}{X ^ {6} - 2 X ^ {5} + 3 X ^ {4} - 4 X ^ {3} + 3 X ^ {2} - 2 X + 1}}.\tag{3}
$$

Le polynôme $X + 1$ est la partie entière de la fraction rationnelle $A / B$ 

## 7.2.2 Décomposition en éléments simples sur IK

Commençons par deux résultats préliminaires. 

Le premier résultat, qui fait l'objet du lemme 7. 1 , nous permet de décomposer une fraction rationnelle irréductible $R / B$ telle que de ${ \mathrm { \Omega } } _ { \mathrm { { \ell } } } ( R ) < \deg ( B )$ , en une somme de fractions rationnelles irréductibles de la forme $L / P ^ { n }$ avec $n \in \mathbb { N } ^ { * }$ et deg $( L ) < \deg ( P ^ { n } )$ 

LEMME 7. 1 Soit $R / B$ une fraction rationnelle de $\mathbb { K } ( X )$ , irréductible, telle que deg(R) < deg (B). Si B admet une décomposition en facteurs premiers de IK[X] de la forme $B = P _ { 1 } ^ { n _ { 1 } } \times P _ { 2 } ^ { n _ { 2 } } \times . . . \times P _ { m } ^ { n _ { m } }$ avec $n _ { 1 } , n _ { 2 } , \ldots , n _ { m }$ des entiers naturels non nuls, alors il existe m polynômes $L _ { 1 } , L _ { 2 } , \ldots , L _ { m }$ appartenant à IK[X] tels que 

$$
{\frac {R}{B}} = {\frac {L _ {1}}{P _ {1} ^ {n _ {1}}}} + {\frac {L _ {2}}{P _ {2} ^ {n _ {2}}}} + \ldots + {\frac {L _ {m}}{P _ {m} ^ {n _ {m}}}}
$$

avec $\deg ( L _ { k } ) < \deg \left( P _ { k } ^ { n _ { k } } \right)$ pour tout entier k compris entre 1 et $_ m$ . Cette décomposition est unique. 

La démonstration de ce lemme s 'efectue en utilisant une récurrence sur m. Elle utilise un résultat puissant d'arithmétique sur $\mathbb { K } [ X ]$ , le théorème de Bézout , dont l'énoncé et la démonstration dépassent le cadre de cet ouvrage. Le résultat du lemme 7 . 1 est donc à admettre. Nous l 'illustrons toutefois dans l'exemple suivant. 

Exemple Considérons dans $\mathbb { R } ( X )$ la fraction rationnelle suivante : 

$$
{\frac {R}{B}} = {\frac {4 X}{X ^ {6} - 2 X ^ {5} + 3 X ^ {4} - 4 X ^ {3} + 3 X ^ {2} - 2 X + 1}}.
$$

Décomposons B en produit de facteurs premiers de $\mathbb { R } [ X ]$ . Commençons par chercher des racines évidentes de B. On remarque que B est un polynôme unitaire à coeficients dans Si o: est une racine rationnelle de B alors o: est nécessairement un entier relatif à choisir parmi les diviseurs (dans Z) de 1 soit parmi - 1 et 1 (voir la méthode en page 243). On a : $B ( - 1 ) = 1 6 \neq 0$ et $B ( 1 ) = 0$ . Ainsi , - 1 n 'est pas racine de B . En revanche, 1 l 'est . Quelle est sa multiplicité ? On a : 

$$
B ^ {\prime} = 6 X ^ {5} - 1 0 X ^ {4} + 1 2 X ^ {3} - 1 2 X ^ {2} + 6 X - 2,
$$

d'où $B ^ { \prime } ( 1 ) = 0$ , et $B ^ { \prime \prime } = 3 0 X ^ { 4 } - 4 0 X ^ { 3 } + 3 6 X ^ { 2 } - 2 4 X + 6$ , d'où $B ^ { \prime \prime } ( 1 ) = 8 \neq 0$ Par conséquent , 1 est une racine double et le polynôme B est divisible par $( X - 1 ) ^ { 2 }$ . La division euclidienne de B par $( X - 1 ) ^ { 2 }$ donne : 

$$
B = (X - 1) ^ {2} (X ^ {4} + 2 X ^ {2} + 1).
$$

$\operatorname { O r } , X ^ { 4 } + 2 X ^ { 2 } + 1 = ( X ^ { 2 } + 1 ) ^ { 2 }$ . On obtient ainsi la factorisation suivante : 

$$
B = (X - 1) ^ {2} (X ^ {2} + 1) ^ {2}.
$$

Cette factorisation est irréductible sur lR car $X ^ { 2 } + 1$ est irréductible sur lR (ses deux racines complexes, i et -i, n'appartiennent pas à JR) . On a ainsi : 

$$
B = P _ {1} ^ {2} \times P _ {2} ^ {2} \quad \mathrm{avec} \quad P _ {1} = X - 1 \quad \mathrm{et} \quad P _ {2} = X ^ {2} + 1.
$$

Dans l a fraction $R / B$ , qui est irréductible, le degré du numérateur est strictement inférieur à celui du dénominateur. Le lemme 7. 1 nous assure l'existence de deux polynômes $L _ { 1 }$ et $L _ { 2 }$ de JR[X] vérifiant deg $( L _ { 1 } ) < \deg ( P _ { 1 } ^ { 2 } ) = 2$ et $\deg ( L _ { 2 } ) < \deg ( P _ { 2 } ^ { 2 } ) = 4$ et tels que 

$$
{\frac {R}{B}} = {\frac {L _ {1}}{P _ {1} ^ {2}}} + {\frac {L _ {2}}{P _ {2} ^ {2}}}.
$$

Ces deux polynômes s'écrivent $L _ { 1 } = - X + 2$ et $L _ { 2 } = X ^ { 3 } + X - 2$ puisqu'on peut vérifier (en réduisant au même dénominateur) que l'on a : 

$$
\frac {- X + 2}{(X - 1) ^ {2}} + \frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}} = \frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}}.\tag{4}
$$

Il est à noter que, volontairement, nous n'expliquons pas ici par quels moyens nous avons obtenu les expressions des deux polynômes $L _ { 1 }$ et $L _ { 2 } . \mathrm { { C } } ^ { \prime }$ est inutile. En efet , comme nous le verrons , le lemme 7 . 1 n 'est qu 'un résultat intermé- diaire qui va être utilisé pour établir le théorème 7 . 1 qui est , lui , d 'une portée plus générale et dont le résultat sera utilisé dans les cas pratiques. Ainsi , nous n 'utiliserons plus par la suite le lemme 7. 1 . Aussi, nous nous contentons dans le lemme 7. 1 d'énoncer juste l'existence des polynômes $L _ { 1 } , L _ { 2 } , \ldots , L _ { m }$ et, dans l'exemple que nous traitons ici, de « parachuter » les expressions de $L _ { 1 }$ et $L _ { 2 } .$ 

Le deuxième résultat qui fait l 'objet du lemme 7.2 , va nous permettre de poursuivre la décomposition. 

LEMME 7.2 Soit $L/P^{n}$ avec $n \in \mathbb{N}^{*}$ , une fraction rationnelle irréductible de $\mathbb{K}(X)$ telle que $\deg(L) < \deg(P^{n})$ . Il existe $n$ polynômes $S_{1}, S_{2}, \ldots, S_{n}$ appartenant à $\mathbb{K}[X]$ tels que $\frac{L}{P^{n}} = \frac{S_{1}}{P} + \frac{S_{2}}{P^{2}} + \ldots + \frac{S_{n}}{P^{n}}$ avec $\deg(S_{k}) < \deg(P)$ pour tout entier $k$ compris entre 1 et $n$ . Cette décomposition est unique. 

Démonstration Utilisons une récurrence sur l'entier naturel n non nul. Le cas $n = 1$ est immédiat $( S _ { 1 } = L )$ . Supposons le résultat vrai pour un entier $n \geqslant 1$ (c'est notre hypothèse de récurrence) et montrons-le pour l'entier $n + 1$ . Soit $\dot { L } / P ^ { n + 1 } \in \mathbb { K } ( X )$ une fraction irréductible telle que deg $( L ) < \deg ( P ^ { n + 1 } )$ . Efectuons la division euclidienne de L par P. Il existe un unique couple $( L _ { n } , S _ { n + 1 } )$ de $\mathbb { K } [ X ] \times \mathbb { K } [ X ]$ tel que 

$$
L = P L _ {n} + S _ {n + 1} \quad \text { et } \quad \deg (S _ {n + 1}) <   \deg (P).
$$

On en déduit l'égalité : 

$$
{\frac {L}{P ^ {n + 1}}} = {\frac {L _ {n}}{P ^ {n}}} + {\frac {S _ {n + 1}}{P ^ {n + 1}}}.
$$

Remarquons que deg $( L ) = \deg ( P ) + \deg ( L _ { n } )$ · Cette égalité sur les degrés est une conséquence de la division euclidienne de L par P. Par conséquent, puisque $\deg ( L ) < \deg ( P ^ { n + 1 } ) , \ : \mathrm { o n } \ : \mathsf { a } : \deg ( P ) + \deg ( L _ { n } ) < \deg ( P ^ { n + 1 } ) , \ : \mathrm { c } ^ { \prime } \mathrm { e s t - \hat { a } - d i r e }$ 

$$
\deg (P) + \deg (L _ {n}) <   \deg (P ^ {n}) + \deg (P).
$$

En simplifiant à gauche et à droite de l 'inégalité par $\deg ( P )$ , on obtient : 

$$
\deg (L _ {n}) <   \deg (P ^ {n}).
$$

Cela nous autorise à utiliser pour la fraction $L _ { n } / P ^ { n }$ notre hypothèse de récurrence : il existe n polynômes $S _ { 1 } , S _ { 2 } , \ldots , S _ { n }$ de $\mathbb { K } [ X ]$ tels que 

$$
\frac {L _ {n}}{P ^ {n}} = \frac {S _ {1}}{P} + \frac {S _ {2}}{P ^ {2}} + \dots + \frac {S _ {n}}{P ^ {n}}
$$

avec $\deg ( S _ { k } ) < \deg ( P )$ pour tout entier k compris entre 1 et n, et cette décomposition est unique. On a ainsi obtenu l'existence de $n + 1$ polynômes de $\mathbb { K } [ X ]$ , qui sont $S _ { 1 } , S _ { 2 } , \ldots , S _ { n }$ et $S _ { n + 1 }$ , tels que 

$$
{\frac {L}{P ^ {n + 1}}} = {\frac {S _ {1}}{P}} + {\frac {S _ {2}}{P ^ {2}}} + \ldots + {\frac {S _ {n}}{P ^ {n}}} + {\frac {S _ {n + 1}}{P ^ {n + 1}}}
$$

avec $\deg ( S _ { k } ) < \deg ( P )$ pour tout entier k compris entre 1 et $_ { n + 1 }$ . La propriété est donc vérifiée pour $n + 1$ , ce qui achève la récurrence. D 

Exemple Reprenons l'exemple précédent et appliquons le résultat du lemme 7<sub>.</sub>2 sur chacune des fractions rationnelles présentes dans le terme de gauche de l'égalité (4) . Considérons dans un premier temps la fraction rationnelle : 

$$
\frac {L _ {1}}{P _ {1} ^ {2}} = \frac {- X + 2}{(X - 1) ^ {2}}.
$$

D 'après le lemme 7.2, il existe deux polynômes $S _ { 1 , 1 }$ et $S _ { 1 , 2 }$ de $\mathbb { R } [ X ]$ tels que 

$$
\frac {L _ {1}}{P _ {1} ^ {2}} = \frac {S _ {1 , 1}}{P _ {1}} + \frac {S _ {1 , 2}}{P _ {1} ^ {2}}
$$

avec $\deg ( S _ { 1 , k } ) < \deg ( P _ { 1 } ) = 1$ pour $k \in \{ 1 , 2 \}$ . Remarquons que le degré des deux polynômes $S _ { 1 , 1 }$ et $S _ { 1 , 2 }$ est nécessairement nul. Ce sont donc des polynômes constants . Efectuant la division euclidienne de $- X + 2$ par $X - 1$ , on obtient : $- X + 2 = ( X - 1 ) \times ( - 1 ) + 1$ , d'où: 

$$
\frac {- X + 2}{(X - 1) ^ {2}} = \frac {(X - 1) \times (- 1) + 1}{(X - 1) ^ {2}},
$$

c'est-à-dire : 

$$
\frac {- X + 2}{(X - 1) ^ {2}} = \frac {- 1}{X - 1} + \frac {1}{(X - 1) ^ {2}}.\tag{5}
$$

On a ainsi obtenu que $S _ { 1 , 1 } = - 1$ et $S _ { 1 , 2 } = 1$ . Nous nous intéressons dans un second temps à la fraction rationnelle : 

$$
\frac {L _ {2}}{P _ {2} ^ {2}} = \frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}}.
$$

D 'après le lemme 7.2 , il existe deux polynômes $S _ { 2 , 1 }$ et $S _ { 2 , 2 }$ de $\mathbb { R } [ X ]$ tels que 

$$
\frac {L _ {2}}{P _ {2} ^ {2}} = \frac {S _ {2 , 1}}{P _ {2}} + \frac {S _ {2 , 2}}{P _ {2} ^ {2}}
$$

avec $\deg ( S _ { 2 , k } ) < \deg ( P _ { 2 } ) = 2$ pour $k \in \{ 1 , 2 \}$ . Les deux polynômes $S _ { 2 , 1 }$ et $S _ { 2 , 2 }$ sont donc des polynômes constants ou de degré 1 . Efectuant la division euclidienne de $X ^ { 3 } + X - 2$ par $X ^ { 2 } + 1$ , on obtient: $\bar { X } ^ { 3 } + X - 2 = ( X ^ { 2 } + 1 ) X - 2 ,$ d'où : 

$$
\frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}} = \frac {(X ^ {2} + 1) X - 2}{(X ^ {2} + 1) ^ {2}},
$$

c'est-à-dire : 

$$
\frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}} = \frac {X}{X ^ {2} + 1} + \frac {- 2}{(X ^ {2} + 1) ^ {2}}.\tag{6}
$$

On a ainsi obtenu que $S _ { 2 , 1 } = X$ et $S _ { 2 , 2 } = - 2 \ O $ 

Il est à noter que, contrairement à l'exemple du lemme 7.1 , nous avons explicité ici la méthode qui nous a permis de calculer les quatre polynômes $S _ { 1 , 1 } , S _ { 1 , 2 } ,$ $S _ { 2 , 1 }$ et $S _ { 2 , 2 }$ - En efet , cette méthode pourra être utilisée, et elle le sera, pour déterminer la décomposition en éléments simples dans le cas d'une fraction rationnelle irréductible de la forme $L / P ^ { n }$ avec $\deg ( L ) < \deg ( P ^ { n } )$ et $n \in \mathbb { N } ^ { * }$ (voir à ce sujet en page 296 ) . 

En regroupant chacune des deux décompositions (5) e t ( 6 ) dans l'égalité (4) , on obtient : 

$$
{\frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}}} = {\frac {- 1}{X - 1}} + {\frac {1}{(X - 1) ^ {2}}} + {\frac {X}{X ^ {2} + 1}} + {\frac {- 2}{(X ^ {2} + 1) ^ {2}}}.
$$

Finalement, en injectant ce résultat dans (3) , on a : 

$$
\begin{array}{l} \frac {X ^ {7} - X ^ {6} + X ^ {5} - X ^ {4} - X ^ {3} + X ^ {2} + 3 X + 1}{X ^ {6} - 2 X ^ {5} + 3 X ^ {4} - 4 X ^ {3} + 3 X ^ {2} - 2 X + 1} \\ = X + 1 + \frac {- 1}{X - 1} + \frac {1}{(X - 1) ^ {2}} + \frac {X}{X ^ {2} + 1} + \frac {- 2}{(X ^ {2} + 1) ^ {2}}. \end{array}
$$

D 'une manière plus générale, on a le résultat suivant. 

THÉORÈME 7.1 Soit $A / B \in \mathbb { K } ( X )$ une fraction rationnelle irréductible. Si B admet une décomposition dans $\mathbb { K } [ X ]$ en produit de polynômes irréductibles de la forme : $B = P _ { 1 } ^ { n _ { 1 } } \times \ldots \times P _ { m } ^ { n _ { m } }$ avec $n _ { 1 } , \ldots , n _ { m }$ des entiers naturels non nuls, alors $A / B$ se décompose de manière unique sous la forme : 

$$
\frac {A}{B} = Q + \underbrace {\frac {S _ {1 , 1}}{P _ {1}} + \frac {S _ {1 , 2}}{P _ {1} ^ {2}} + \ldots + \frac {S _ {1 , n _ {1}}}{P _ {1} ^ {n _ {1}}}} _ {\text {somme   partielle   relative   à   } P _ {1}} + \ldots + \underbrace {\frac {S _ {m , 1}}{P _ {m}} + \frac {S _ {m , 2}}{P _ {m} ^ {2}} + \ldots + \frac {S _ {m , n _ {m}}}{P _ {m} ^ {n _ {m}}}} _ {\text {somme   partielle   relative   à   } P _ {m}}
$$

où le polynôme Q de $\mathbb { K } [ X ]$ est la partie entière et, pour tout k variant de 1 à m, les polynômes $S _ { k , 1 } , S _ { k , 2 } , \ldots , S _ { k , n _ { k } }$ appartiennent ${ \dot { a } } \operatorname { \mathbb { K } } [ X ]$ et vérifient : 

$$
\forall k \in \{1, \ldots , m \} \quad \left\{ \begin{array}{r c l} \deg \left(S _ {k, 1}\right) & <   & \deg \left(P _ {k}\right) \\ \deg \left(S _ {k, 2}\right) & <   & \deg \left(P _ {k}\right) \\ & \vdots \\ \deg \left(S _ {k, n _ {k}}\right) & <   & \deg \left(P _ {k}\right) \end{array} \right.
$$

Lorsque l 'on a déterminé cette somme, on dit que l 'on a efectué la décomposition en éléments simples sur OC de la fraction $A / B$ 

Démonstration La division euclidienne de A par B permet d 'écrire de manière unique la fraction irréductible $A / B$ de $\mathbb { K } ( X )$ sous la forme : 

$$
{\frac {A}{B}} = Q + {\frac {R}{B}}\tag{7}
$$

où $Q$ et R sont deux polynômes de $\mathbb { K } [ X ]$ tels que $\deg ( R ) \ < \ \deg ( B )$ (voir page $2 7 8 )$ et où la fraction $R / B$ est irréductible. D 'après le lemme 7. 1 , puisque $B \bar { = } P _ { 1 } ^ { n _ { 1 } } \times \ldots \times P _ { m } ^ { n _ { m } }$ , il existe m polynômes $L _ { 1 } , \ldots , L _ { m }$ de $\mathbb { K } [ X ]$ tels que 

$$
{\frac {R}{B}} = {\frac {L _ {1}}{P _ {1} ^ {n _ {1}}}} + \ldots + {\frac {L _ {m}}{P _ {m} ^ {n _ {m}}}}\tag{8}
$$

avec $\deg ( L _ { k } ) < \deg \left( P _ { k } ^ { n _ { k } } \right)$ pour tout entier k compris entre 1 et m et cette décomposition est unique. En injectant (8) dans (7) , on obtient : 

$$
\frac {A}{B} = Q + \frac {L _ {1}}{P _ {1} ^ {n _ {1}}} + \dots + \frac {L _ {m}}{P _ {m} ^ {n _ {m}}}.\tag{9}
$$

En appliquant alors le lemme 7.2 sur chacune des m fractions rationnelles $L _ { 1 } / P _ { 1 } ^ { n _ { 1 } } , . . . , L _ { m } / P _ { m } ^ { n _ { m } }$ présentes dans le terme de droite de l'égalité (9) , on obtient , pour tout entier k compris entre 1 et $m ,$ l'existence de $n _ { k }$ polynômes $S _ { k , 1 } , S _ { k , 2 } , \ldots , S _ { k , n _ { k } }$ de $\mathbb { K } [ X ]$ tels que 

$$
\frac {L _ {k}}{P _ {k} ^ {n _ {k}}} = \frac {S _ {k , 1}}{P _ {k}} + \frac {S _ {k , 2}}{P _ {k} ^ {2}} + \dots + \frac {S _ {k , n _ {k}}}{P _ {k} ^ {n _ {k}}}\tag{10}
$$

avec $\deg ( S _ { k , \ell } ) < \deg ( P _ { k } )$ pour tout $\ell \in \{ 1 , 2 , \ldots , n _ { k } \}$ , et cette décomposition est unique. En injectant, pour tout $k \in \{ 1 , \ldots , m \}$ , l'expression ( 10) dans (9) , on obtient : 

$$
\frac {A}{B} = Q + \left(\frac {S _ {1 , 1}}{P _ {1}} + \frac {S _ {1 , 2}}{P _ {1} ^ {2}} + \ldots + \frac {S _ {1 , n _ {1}}}{P _ {1} ^ {n _ {1}}}\right) + \ldots + \left(\frac {S _ {m , 1}}{P _ {m}} + \frac {S _ {m , 2}}{P _ {m} ^ {2}} + \ldots + \frac {S _ {m , n _ {m}}}{P _ {m} ^ {n _ {m}}}\right).
$$

Cette dernière décomposition correspond à la décomposition en éléments simples de la fraction $A / B$ sur IK, ce qui termine la démonstration . D 

## Remarques

1 . La somme partielle relative au polynôme irréductible $P _ { k }$ est aussi appelée partie relative au polynôme $P _ { k }$ . En particulier, lorsque $P _ { k } = X - \alpha , { \mathrm { c } } ^ { \prime } { \mathrm { e s t } } { \mathrm { - } } { \mathrm { a } } { \mathrm { - d i r e } }$ lorsque $\alpha \in \mathbb { K }$ est un pôle, alors la somme partielle est appelée partie polaire relative à a ou partie relative au pôle a. 

<sub>2.</sub> <sub>Le</sub> <sub>polynôme</sub> Q <sub>correspond</sub> <sub>à</sub> <sub>la</sub> <sub>partie</sub> <sub>entière</sub> <sub>de</sub> $A / B$ . Ce polynôme est nul si deg $\left( A \right) < \deg \left( B \right)$ . Dans le cas contraire, il s ' obtient en efectuant la division euclidienne de A par B. 

## 7.2.3 Décomposition sur <C

Le corps des nombres complexes <C étant algébriquement clos, les polynômes irréductibles de $\mathbb { C } [ X ]$ sont les polynômes de degré 1. Ainsi, tout polynôme 

$$
B = b _ {n} X ^ {n} + \ldots + b _ {2} X ^ {2} + b _ {1} X + b _ {0} \in \mathbb {C} [ X ], \quad b _ {n} \neq 0,
$$

admet une décomposition en produit de polynômes irréductibles dans $\mathbb { C } [ X ]$ de la forme : m 

$$
B = b _ {n} \prod_ {k = 1} ^ {m} (X - \alpha_ {k}) ^ {h _ {k}}
$$

où $\alpha _ { 1 } , \alpha _ { 2 } , \ldots , \alpha _ { m }$ sont les racines distinctes (dans <C) de $B ,$ , de multiplicités respectives $h _ { 1 } , h _ { 2 } , \ldots , h _ { m }$ · Par conséquent, tout élément simple de $\mathbb { C } ( X )$ est du type : 

$$
\frac {\lambda}{(X - \alpha) ^ {\ell}} \quad \text { avec } \quad (\lambda , \alpha) \in \mathbb {C} ^ {2} \quad \text { et } \quad \ell \in \mathbb {N} ^ {*}.
$$

La décomposition en éléments simples sur tC d'une fraction rationnelle irréduc tible $A / B$ de C (X) s'écrit : 

$$
\frac {A}{B} = Q + \underbrace {\frac {\lambda_ {1 , 1}}{X - \alpha_ {1}} + \ldots + \frac {\lambda_ {1 , h _ {1}}}{(X - \alpha_ {1}) ^ {h _ {1}}}} _ {\text { partie   relative   au   pôle   } \alpha_ {1}} + \ldots + \underbrace {\frac {\lambda_ {m , 1}}{X - \alpha_ {m}} + \ldots + \frac {\lambda_ {m , h _ {m}}}{(X - \alpha_ {m}) ^ {h _ {m}}}} _ {\text { partie   relative   au   pôle   } \alpha_ {m}}
$$

où, pour tout entier k compris entre 1 et m, les coeficients $\lambda _ { k , 1 } , \ldots , \lambda _ { k , h _ { k } }$ appartiennent à tC. Dans la partie relative à chaque pôle, le coeficient correspondant à l'élément simple de plus haut degré est nécessairement non nul. En d'autres termes , $\lambda _ { 1 , h _ { 1 } } \neq 0 \ldots , \lambda _ { m , h _ { m } } \neq 0$ 

## Exemples

1. Considérons la fraction rationnelle $3 / ( X ^ { 3 } - 1 )$ . Elle appartient à IR (X). Elle appartient donc aussi ${ \dot { \mathbb { a } } } \mathbb { C } ( X )$ . Cherchons sa décomposition en éléments simples sur tC. Le degré du numérateur étant strictement inférieur à celui du dénominateur, la partie entière de la décomposition en éléments simples est nulle. La factorisation irréductible du dénominateur dans C[X] s'écrit : 

$$
X ^ {3} - 1 = (X - 1) (X - \mathrm{j}) (X - \bar {\mathrm{j}}) \quad \text {   avec   } \quad \mathrm{j} = \mathrm{e} ^ {\mathrm{i} 2 \pi / 3}.
$$

Les pôles 1 , j et $\bar { \bf j }$ étant tous les trois de multiplicité 1 , la partie relative à chacun des trois pôles ne contient qu'un seul élément simple. La décomposition de $3 / ( X ^ { 3 } - 1 )$ en éléments simples sur tC s'écrit : 

$$
\frac {3}{X ^ {3} - 1} = \underbrace {\frac {1}{X - 1}} _ {\text {partie rel. à 1}} + \overbrace {\frac {\mathrm{j}}{X - \mathrm{j}}} ^ {\text {partie rel. à j}} + \underbrace {\frac {\bar {\mathrm{j}}}{X - \bar {\mathrm{j}}}} _ {\text {partie rel. à \bar {\mathrm{j}}}}.
$$

Cette égalité se vérifie en réduisant au même dénominateur les trois dernières fractions rationnelles. Nous verrons au paragraphe 7.3. 1 comment déterminer les éléments simples associés à des pôles simples . 

2. Considérons à présent la fraction $( X ^ { 6 } + 2 X ^ { 4 } + X ^ { 2 } + 4 ) / ( X ^ { 2 } + 1 ) ^ { 2 }$ . Comme dans l'exemple précédent , bien que cette fraction appartienne à IR(X), nous la considérons comme une fraction de C:(X) et nous cherchons sa décomposition en éléments simples sur tC. Le degré du numérateur est ici supérieur à celui du dénominateur. La partie entière de la décomposition en éléments simples n 'est donc pas nulle. On a : 

$$
\frac {X ^ {6} + 2 X ^ {4} + X ^ {2} + 4}{(X ^ {2} + 1) ^ {2}} = \frac {X ^ {2} (X ^ {2} + 1) ^ {2} + 4}{(X ^ {2} + 1) ^ {2}} = X ^ {2} + \frac {4}{(X ^ {2} + 1) ^ {2}}.
$$

La décomposition du dénominateur en produit de polynômes irréductibles dans $\mathbb { C } [ X ]$ s 'écrit : 

$$
(X ^ {2} + 1) ^ {2} = (X + \mathrm{i}) ^ {2} (X - \mathrm{i}) ^ {2}.
$$

Les pôles i et -i sont tous les deux d 'ordre 2. La partie relative à chacun des deux pôles contient donc ( a priori) deux éléments simples. La décomposition de la fraction $( X ^ { 6 } + 2 X ^ { 4 } + \dot { X } ^ { 2 } + 4 ) / ( X ^ { 2 } + 1 ) ^ { 2 }$ en éléments simples sur C s'écrit 

$$
\frac {X ^ {6} + 2 X ^ {4} + X ^ {2} + 4}{(X ^ {2} + 1) ^ {2}} = X ^ {2} + \underbrace {\frac {- \mathrm{i}}{X - \mathrm{i}} + \frac {- 1}{(X - \mathrm{i}) ^ {2}}} _ {\text {partie relative à i}} + \underbrace {\frac {\mathrm{i}}{X + \mathrm{i}} + \frac {- 1}{(X + \mathrm{i}) ^ {2}}} _ {\text {partie relative à -i}}.
$$

Nous verrons au paragraphe 7.3 2 une méthode permettant de déterminer sé- parément les parties relatives à des pôles multiples. 

## 7.2.4 Décomposition sur lR

Contrairement à C, le corps lR n'est pas algébriquement clos. Les polynômes irréductibles de IR[X] sont les polynômes de degré 1 et les polynômes de degré 2 ne possédant aucune racine réelle, c'est-à-dire les polynômes de la forme : $a X ^ { 2 } + b X + c$ avec $( a , b , c ) \in \mathbb { R } ^ { 3 } , a \neq 0$ et $b ^ { 2 } - 4 a c < 0$ . Dans IR(X) , il y a donc deux types d'éléments simples : 

- les éléments simples dits de première espèce qui sont de la forme : 

$$
\frac {\lambda}{(X - \alpha) ^ {\ell}} \text {   avec   } (\lambda , \alpha) \in \mathbb {R} ^ {2} \text {   et   } \ell \in \mathbb {N} ^ {*};
$$

- les éléments simples dits de seconde espèce qui sont de la forme : 

$$
\frac {\lambda X + \mu}{(a X ^ {2} + b X + c) ^ {\ell}} \text {   avec   } (\lambda , \mu) \in \mathbb {R} ^ {2}, \ell \in \mathbb {N} ^ {*}
$$

et $( a , b , c ) \in \mathbb { R } ^ { 3 } , a \neq 0 \mathrm { ~ e t ~ } b ^ { 2 } - 4 a c < 0 .$ 

Ainsi, dans la décomposition en éléments simples sur lR d'une fraction irréductible A/ B de IR(X) , on pourra trouver deux sortes de sommes partielles 

- Dans le cas où la fraction $A / B \in \mathbb { R } ( X )$ admet pour pôle de multiplicité h le réel a, on trouvera une somme partielle de la forme : 

$$
\frac {\lambda_ {1}}{X - \alpha} + \frac {\lambda_ {2}}{(X - \alpha) ^ {2}} + \dots + \frac {\lambda_ {h}}{(X - \alpha) ^ {h}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { h }$ appartenant à R 

- Dans le cas où la décomposition de B en produit de polynômes irréductibles dans IR[X] fait apparaître le facteur $ ( a X ^ { 2 } + b X + c ) ^ { n }$ avec $a X ^ { 2 } + b X + c$ un polynôme irréductible de $\mathbb { R } [ X ] \ ( { \mathrm { c } } ^ { \mathrm { 3 } } { \mathrm { e s t - } } { \mathrm { \dot { a } } } { \mathrm { - d i r e } }$ tel que $( a , b , c ) \in \mathbb { R } ^ { 3 } , a \neq 0$ et $b ^ { 2 } - 4 a c < 0 )$ on trouvera une somme partielle de la forme : 

$$
\frac {\lambda_ {1} X + \mu_ {1}}{a X ^ {2} + b X + c} + \frac {\lambda_ {2} X + \mu_ {2}}{(a X ^ {2} + b X + c) ^ {2}} + \dots + \frac {\lambda_ {n} X + \mu_ {n}}{(a X ^ {2} + b X + c) ^ {n}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { n }$ et $\mu _ { 1 } , \mu _ { 2 } , \ldots , \mu _ { n }$ appartenant à R. 

Exemple Reprenons la fraction rationnelle $4 X / { \big ( } ( X - 1 ) ^ { 2 } ( X ^ { 2 } + 1 ) ^ { 2 } { \big ) }$ de $\mathbb { R } ( X )$ qui nous a servi d'exemple pour illustrer les lemmes 7. 1 et 7.2. Cette fraction est irréductible dans IR(X) et elle n'admet pour pôle (sous-entendu sur IR) que le réel 1. Sa décomposition en éléments simples sur IR s'écrit : 

$$
\frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}} = \underbrace {\frac {\lambda}{X - 1} + \frac {\mu}{(X - 1) ^ {2}}} _ {\text {partie relative au pôle}} + \underbrace {\frac {\alpha X + \beta}{X ^ {2} + 1} + \frac {\gamma X + \delta}{(X ^ {2} + 1) ^ {2}}} _ {\text {partie relative à} X ^ {2} + 1}
$$

où la partie entière est nulle et où $\lambda , \mu , \alpha , \beta , \gamma$ et $\delta$ appartiennent à IR. Nous avons appliqué ici directement le théorème 7. 1 . Il est en efet inutile d'appliquer successivement les deux lemmes 7. 1 et 7. 2 comme nous l'avons fait au § 7.2.2 puisque le théorème 7 . 1 en est une synthèse. On vérifie que $\lambda = - 1 , \mu = 1$ a = 1, (3 = 0, 'Y = 0 et $\delta = - 2$ conviennent . Les calculs permettant de trouver ces valeurs sont détaillés dans l'exemple traité au paragraphe 7.3.2 (voir en page 291) . Ainsi, 

$$
{\frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}}} = {\frac {- 1}{X - 1}} + {\frac {1}{(X - 1) ^ {2}}} + {\frac {X}{X ^ {2} + 1}} + {\frac {- 2}{(X ^ {2} + 1) ^ {2}}}.
$$

## 7.3 Techniques de décomposition

Étant donnée une fraction rationnelle, irréductible, $F$ de JK(X) avec $\mathbb { K } = \mathbb { R }$ ou C, la forme de la décomposition en éléments simples de $F$ est donnée explicitement par le théorème 7. 1 . Ainsi, lorsque l 'on cherche à déterminer la décomposition en éléments simples de $F _ { ; }$ , que ce soit sur IR ou sur $\mathbb { C } ,$ , l'étape préliminaire consiste à écrire, de manière formelle, cette décomposition en appliquant directement le théorème 7. 1. Il s'agit alors de calculer chacun des coeficients apparaissant dans cette décomposition. Comment $\mathbf { s } ^ { \prime } \mathbf { y }$ prendre ? 

La première idée qui vient naturellement à l'esprit est de réduire au même dé- nominateur tous les éléments simples (qu'ils soient de première ou de seconde espèce) présents dans la décomposition et d 'identifier les coeficients de même degré apparaissant aux numérateurs . Dans la mesure du possible, nous déconseillons fortement d'utiliser à brûle-pourpoint cette méthode car elle conduit inévitablement à la résolution d 'un système d'équations dont le nombre d 'équations est égal au nombre de coeficients à déterminer. Cette résolution peut, très rapidement , s'avérer être longue, dificile à mener et donc source de multiples erreurs de calcul ! 

La deuxième idée qui peut aussi venir naturellement à l'esprit est de remplacer X par autant de valeurs autorisées (ce qui exclut évidemment les pôles !) qu'il y a de coeficients à calculer. Cette deuxième manière de procéder conduit encore une fois, à la résolution d'un système d'équations. Pour les mêmes raisons que celles invoquées précédemment , nous déconseillons encore de procéder ainsi. 

Nous présentons dans cette partie plusieurs techniques qui permettent de calculer les parties relatives à des pôles simples , à des pôles multiples , à des polynômes irréductibles de degré 2 (lorsque $\mathbb { K } = \mathbb { R } )$ ou de réduire le nombre des coeficients à déterminer lorsque la fraction rationnelle est paire, impaire ou encore lorsqu 'elle est à coeficients réels . Bien sûr , lorsque, après avoir appliqué (avec succès) une ou plusieurs des méthodes que nous venons de citer, il ne reste plus $\mathsf { q u ' u n }$ ou deux coeficients à calculer, la méthode qui consiste à remplacer $X$ par une ou deux valeurs particulières devient raisonnable et peut donc être utilisée. 

## 7.3.1 Cas d'un pôle simple

Soit $A / B$ une fraction rationnelle de $\mathbb { K } ( X )$ , irréductible, possédant (au moins) un pôle simple $\alpha \in \mathbb { K }$ . Le dénominateur B se factorise alors sous la forme : 

$$
B = (X - \alpha) C \quad \text { avec } \quad C (\alpha) \neq 0.
$$

La partie relative au pôle Œ ne contient qu'un seul élément simple ; elle s'écrit sous la forme $\lambda / ( X - \alpha )$ où $\lambda \in \mathbb { K }$ et $\lambda \neq 0$ . Calculons À. La méthode que nous exposons maintenant est qualifiée de méthode de multiplication et de remplacement. On a la décomposition suivante : 

$$
\frac {A}{(X - \alpha) C} = \frac {\lambda}{X - \alpha} + \frac {T}{C}
$$

où $T$ désigne un polynôme de $\mathbb { K } [ X ]$ . Multiplions cette égalité par $X - \alpha$ 

$$
{\frac {A}{C}} = \lambda + {\frac {(X - \alpha) T}{C}}.
$$

En évaluant la fonction rationnelle en $\alpha ,$ on obtient alors : 

$$
\lambda = \frac {A (\alpha)}{C (\alpha)}
$$

car $C ( \alpha ) \neq 0$ . Illustrons cette méthode 

Exemple Soit $X / ( ( X - 1 ) ( X - 2 ) ) \in \mathbb { R } ( X )$ . Sa décomposition en élément simples sur lR?. s 'écrit : 

$$
\frac {X}{(X - 1) (X - 2)} = \frac {\lambda}{X - 1} + \frac {\mu}{X - 2}
$$

avec $\lambda , \mu$ dans R Calculons À. Multiplions pour cela la décomposition en élé ments simples par X - 1 On obtient : 

$$
{\frac {X}{X - 2}} = \lambda + {\frac {\mu (X - 1)}{X - 2}}.
$$

Remplaçons alors X par 1. On obtient : $\lambda = - 1$ . Calculons à présent $\mu .$ Multiplions cette fois-ci la décomposition en éléments simples par $X - 2 .$ . On obtient : 

$$
{\frac {X}{X - 1}} = {\frac {\lambda (X - 2)}{X - 1}} + \mu .
$$

Remplaçons cette fois-ci X par 2 . On obtient : $\mu = 2 .$ Finalement, 

$$
\frac {X}{(X - 1) (X - 2)} = \frac {- 1}{X - 1} + \frac {2}{X - 2}.
$$

## Formule de dérivation

Dérivons chacun des termes présents dans l'égalité $B = ( X - \alpha ) C$ . On a : 

$$
B ^ {\prime} = C + (X - \alpha) C ^ {\prime}, \quad \mathrm {d^ {\prime} o\dot {u}} \quad B ^ {\prime} (\alpha) = C (\alpha)
$$

avec $B ^ { \prime } ( \alpha ) \neq 0$ car $C ( \alpha ) \neq 0$ . Ainsi, en remplaçant $C ( \alpha )$ par $B ^ { \prime } ( \alpha )$ dans $\lambda = A ( \alpha ) / C ( \alpha )$ on obtient la formule de dérivation : 

$$
\lambda = \frac {A (\alpha)}{B ^ {\prime} (\alpha)}.
$$

Cette formule s'avère très pratique lorsque le dénominateur B est donné sous une forme non factorisée, ce qui est le cas de la fraction $X ^ { 4 } / ( X ^ { 4 } - 1 )$ de l 'exercice 1 donné ci-après, mais n 'est pas le cas de la fraction $X / ( ( X - 1 ) ( X - 2 ) )$ de l'exemple précédent. Néanmoins , rien n'interdit de l'appliquer. Alors, faisonsle. Dans l'exemple précédent, $A = X$ et $B = ( X - 1 ) ( X - 2 )$ . En développant, on a : $B = X ^ { 2 } - 3 X + 2$ , ce qui donne : $B ^ { \prime } = 2 X - 3$ . Ainsi , 

$$
\lambda = \frac {A (1)}{B ^ {\prime} (1)} = \left. \frac {X}{2 X - 3} \right| _ {X = 1} = - 1 \quad \text { et } \quad \mu = \frac {A (2)}{B ^ {\prime} (2)} = \left. \frac {X}{2 X - 3} \right| _ {X = 2} = 2.
$$

EXERCICE 1 Décomposer la fraction rationnelle $X ^ { 4 } / ( X ^ { 4 } - 1 )$ en éléments simples dans $\mathbb { C } ( X )$ , puis IR(X) . 

## 7.3.2 Cas d'un pôle multiple

Nous nous intéressons ici au cas d'une fraction $A _ { 1 } / B _ { 1 }$ de $\mathbb { K } ( X )$ , irréductible, possédant (au moins) un pôle $\alpha \in \mathbb { K }$ d 'ordre $h \geqslant 2$ . Le dénominateur $B _ { 1 }$ se factorise alors sous la forme suivante : 

$$
B _ {1} = (X - \alpha) ^ {h} C _ {1} \quad \mathrm{avec} \quad C _ {1} (\alpha) \neq 0
$$

où $C _ { 1 }$ est un polynôme de $\mathbb { K } [ X ]$ . Dans la décomposition de $A _ { 1 } / B _ { 1 }$ en éléments simples sur $\mathbb { K } ,$ , la partie relative au pôle o: s'écrit : 

$$
\frac {\lambda_ {1}}{X - \alpha} + \frac {\lambda_ {2}}{(X - \alpha) ^ {2}} + \dots + \frac {\lambda_ {h}}{(X - \alpha) ^ {h}}
$$

où, parmi les scalaires $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { h }$ de OC, seul $\lambda _ { h }$ est nécessairement non nul. Il est à noter que le coeficient $\lambda _ { 1 }$ est appelé résidu au pôle o:. 

## Calcul du coeficient $\lambda _ { h }$

Le calcul du coeficient $\lambda _ { h }$ présent dans l'élément simple $\lambda _ { h } / ( X - \alpha ) ^ { h }$ peut être mené indépendamment de celui des autres coeficients $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { h - 1 }$ La méthode consiste en une adaptation de la méthode de multiplication et de remplacement présentée dans le cas d'un pôle simple (voir § 7.3.1). Détaillons-la On a la décomposition suivante : 

$$
\frac {A _ {1}}{(X - \alpha) ^ {h} C _ {1}} = \frac {\lambda_ {1}}{X - \alpha} + \dots + \frac {\lambda_ {h - 1}}{(X - \alpha) ^ {h - 1}} + \frac {\lambda_ {h}}{(X - \alpha) ^ {h}} + \frac {T}{C _ {1}}
$$

où $T$ désigne un polynôme de JK[X]. Multiplions par $( X - \alpha ) ^ { h }$ cette égalité : 

$$
\frac {A _ {1}}{C _ {1}} = \lambda_ {1} (X - \alpha) ^ {h - 1} + \dots + \lambda_ {h - 1} (X - \alpha) + \lambda_ {h} + \frac {(X - \alpha) ^ {h} T}{C _ {1}}.
$$

Évaluons alors la fonction fraction rationnelle en a. On obtient : 

$$
\lambda_ {h} = \frac {A _ {1} (\alpha)}{C _ {1} (\alpha)}
$$

car $C _ { 1 } ( \alpha ) \neq 0$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/e60263a7-0ee4-4b1c-8e12-c311ef5fb68e/c5bb3c96d350b6248973b5b4b95b722ed4ff5a6c394ef0791d2460a82cc7c602.jpg)


On prendra garde de ne pas appliquer dans le cas d'un pôle multiple la formule de dérivation obtenue en page 289. Elle est en efet réservée au cas d 'un pôle simple. 

## Calcul simultané des coeficients $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { h }$

Il est possible de calculer les h coeficients $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { h }$ simultanément (il est néanmoins fortement recommandé de procéder au préalable au calcul du coeficient $\lambda _ { h }$ par la méthode que nous venons d'expliciter) . La méthode se décompose en trois étapes. 

• Étape 1 : elle consiste en un changement d'indéterminée : $Y = X - \alpha$ . On désigne par $A _ { 2 }$ (respectivement par $C _ { 2 } )$ le polynôme de JK[Y] obtenu à partir du polynôme $A _ { 1 }$ (resp. du polynôme $C _ { 1 } )$ de $\mathbb { K } [ X ]$ en efectuant le changement d'indéterminée ci-dessus, c'est-à-dire en remplaçant X par $Y + \alpha$ . On a : 

$$
\frac {A _ {1}}{(X - \alpha) ^ {h} C _ {1}} = \frac {A _ {2}}{Y ^ {h} C _ {2}}.
$$

• Étape 2 : en efectuant la division selon les puissances croissantes à l'ordre $h - 1$ du polynôme $A _ { 2 }$ de $\mathbb { K } [ Y ]$ par le polynôme $C _ { 2 }$ de $\mathbb { K } [ Y ]$ (ce qui est possible car $C _ { 2 } ( 0 ) = C _ { 1 } ( \alpha ) \neq 0 )$ , on obtient: 

$$
A _ {2} = C _ {2} \left(q _ {0} + q _ {1} Y + q _ {2} Y ^ {2} + \dots + q _ {h - 1} Y ^ {h - 1}\right) + Y ^ {h} R _ {2}
$$

où $q _ { 0 } , q _ { 1 } , . . . , q _ { h - 1 }$ appartiennent à lK et où $R _ { 2 }$ désigne un polynôme de $\mathbb { K } [ Y ]$ • Étape 3 : on déduit de l'égalité précédente : 

$$
\begin{array}{r c l} \frac {A _ {2}}{Y ^ {h} C _ {2}} & = & \frac {C _ {2} \left(q _ {0} + q _ {1} Y + q _ {2} Y ^ {2} + \ldots + q _ {h - 1} Y ^ {h - 1}\right) + Y ^ {h} R _ {2}}{Y ^ {h} C _ {2}} \\ & = & \frac {q _ {0} + q _ {1} Y + q _ {2} Y ^ {2} + \ldots + q _ {h - 1} Y ^ {h - 1}}{Y ^ {h}} + \frac {R _ {2}}{C _ {2}} \\ & = & \frac {q _ {0}}{Y ^ {h}} + \frac {q _ {1}}{Y ^ {h - 1}} + \ldots + \frac {q _ {h - 1}}{Y} + \frac {R _ {2}}{C _ {2}}. \end{array}
$$

On revient finalement à l'indéterminée X. En notant $R _ { 1 }$ le polynôme de $\mathbb { K } [ X ]$ obtenu à partir du polynôme $R _ { 2 }$ de $\mathbb { K } [ Y ]$ en remplaçant Y par $X - \alpha ,$ on obtient : 

$$
\frac {A _ {1}}{(X - \alpha) ^ {h} C _ {1}} = \underbrace {\frac {q _ {0}}{(X - \alpha) ^ {h}} + \frac {q _ {1}}{(X - \alpha) ^ {h - 1}} + \ldots + \frac {q _ {h - 1}}{X - \alpha}} _ {} + \frac {R _ {1}}{C _ {1}}.
$$

partie relative au pôle a 

Par conséquent, les scalaires $q _ { 0 } ^ { \cdot } , q _ { 1 } , \ldots , q _ { h - 1 }$ de IK ainsi déterminés lors de la division selon les puissances croissantes s 'avèrent être les coeficients apparaissant dans la somme partielle relative au pôle a de la fraction $A _ { 1 } / B _ { 1 } \in \mathbb { K } ( X )$ 

On a donc : $\lambda _ { h } = q _ { 0 } , \lambda _ { h - 1 } = q _ { 1 } , . . . , \lambda _ { 1 } = q _ { h - 1 } .$ 

L'ordre dans lequel apparaissent les coeficients dans la division selon les puissances croissantes est inversé par rapport à l 'ordre usuel des coeficients $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { h }$ dans l 'écriture de la partie relative au pôle a. En efet , le premier coeficient que l'on obtient en efectuant la division est le coeficient $\lambda _ { h }$ et non pas le coeficient $\lambda _ { 1 }$ , le deuxième est le coeficient $\lambda _ { h - 1 }$ et non pas le coeficient $\lambda _ { 2 }$ , etc. 

Exemple Appliquons cette méthode pour déterminer la somme partielle relative au pôle $\alpha = 1$ de la fraction irréductible suivante : 

$$
F = \frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}}.
$$

Ici , $A _ { 1 } = 4 X$ et $B _ { 1 } = ( X - 1 ) ^ { 2 } ( X ^ { 2 } + 1 ) ^ { 2 }$ . On a donc : 

$$
B _ {1} = (X - 1) ^ {2} C _ {1} \quad \text {   avec   } \quad C _ {1} = (X ^ {2} + 1) ^ {2}
$$

et $C _ { 1 } ( 1 ) \neq 0$ . Efectuons le changement d'indéterminée $Y = X - 1$ . Autrement dit, remplaçons X par $Y + 1$ . On obtient : 

$$
A _ {2} = 4 (Y + 1) = 4 Y + 4,
$$

$$
C _ {2} = ((Y + 1) ^ {2} + 1) ^ {2} = 4 + 8 Y + 8 Y ^ {2} + 4 Y ^ {3} + Y ^ {4}.
$$

Procédons à présent au calcul de la division selon les puissances croissantes à l'ordre 1 de $A _ { 2 }$ par $C _ { 2 }$ . Posons la division : 

$$
\begin{array}{c c} A _ {2} = 4 + 4 Y & \frac {4 + 8 Y + 8 Y ^ {2} + 4 Y ^ {3} + Y ^ {4} = C _ {2}}{1 - Y} \\ \hline - (4 + 8 Y + 8 Y ^ {2} + 4 Y ^ {3} + Y ^ {4}) \\ \hline = - 4 Y - 8 Y ^ {2} - 4 Y ^ {3} - Y ^ {4} \\ \hline - (- 4 Y - 8 Y ^ {2} - 8 Y ^ {3} - 4 Y ^ {4} - Y ^ {5}) \\ \hline Y ^ {2} R _ {2} = 4 Y ^ {3} + 3 Y ^ {4} + Y ^ {5} \end{array}
$$

On peut ainsi écrire : $A _ { 2 } = C _ { 2 } ( 1 - Y ) + Y ^ { 2 } ( 4 Y + 3 Y ^ { 2 } + Y ^ { 3 } ) . { \mathrm { ~ D } } ^ { \prime } { \mathrm { o u } }$ 

$$
\frac {A _ {2}}{Y ^ {2} C _ {2}} = \frac {1}{Y ^ {2}} - \frac {1}{Y} + \frac {4 Y + 3 Y ^ {2} + Y ^ {3}}{C _ {2}}.
$$

Revenons enfin à 1 'indéterminée X. Remplaçons pour cela Y par X - 1 . On obtient : 

$$
\frac {A _ {1}}{(X - 1) ^ {2} C _ {1}} = \frac {1}{(X - 1) ^ {2}} - \frac {1}{X - 1} + \frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}}
$$

$$
4 (X - 1) + 3 (X - 1) ^ {2} + (X - 1) ^ {3} = X ^ {3} + X - 2.
$$

Remarquons que la partie relative au polynôme $X ^ { 2 } + 1$ s'obtient alors très facilement à partir de la dernière fraction rationnelle de l'égalité ci-dessus. On a en efet (c 'est immédiat) : 

$$
X ^ {3} + X - 2 = X (X ^ {2} + 1) - 2.
$$

On en déduit alors : 

$$
{\frac {X ^ {3} + X - 2}{(X ^ {2} + 1) ^ {2}}} = {\frac {X (X ^ {2} + 1) - 2}{(X ^ {2} + 1) ^ {2}}} = {\frac {- 2}{(X ^ {2} + 1) ^ {2}}} + {\frac {X}{X ^ {2} + 1}}.
$$

On en déduit alors la décomposition de $A _ { 1 } / B _ { 1 }$ en éléments simples sur IR : 

$$
{\frac {4 X}{(X - 1) ^ {2} (X ^ {2} + 1) ^ {2}}} = {\frac {1}{(X - 1) ^ {2}}} - {\frac {1}{X - 1}} + {\frac {- 2}{(X ^ {2} + 1) ^ {2}}} + {\frac {X}{X ^ {2} + 1}}.
$$

## 7.3.3 Cas d'un facteur irréductible du second degré

Considérons une fraction rationnelle $F _ { 1 } = A _ { 1 } / B _ { 1 }$ de IR(X) , irréductible, pour laquelle la décomposition de $B _ { 1 }$ en produit de polynômes irréductibles sur IR fait apparaître le facteur $( a X ^ { 2 } + b X + c ) ^ { n }$ avec $a X ^ { 2 } + b X + c$ un polynôme irréductible de IR[X]. 

Notons a et a les deux racines complexes (nécessairement conjuguées) du polynôme $a X ^ { 2 } + b X + c$ . Le dénominateur $B _ { 1 }$ se factorise alors sous la forme : 

$$
B _ {1} = (a X ^ {2} + b X + c) ^ {n} C
$$

où $C$ désigne un polynôme de IR[X] vérifiant $C ( \alpha ) \neq 0$ et donc, nécessairement $C ( \overline { { \alpha } } ) \neq 0$ . On a alors la décomposition suivante : 

$$
F _ {1} = \underbrace {\frac {\lambda_ {1} X + \mu_ {1}}{a X ^ {2} + b X + c} + \ldots + \frac {\lambda_ {n - 1} X + \mu_ {n - 1}}{(a X ^ {2} + b X + c) ^ {n - 1}} + \frac {\lambda_ {n} X + \mu_ {n}}{(a X ^ {2} + b X + c) ^ {n}}} _ {} + \frac {T}{C}
$$

partie relative au polynôme irréductible $a X ^ { 2 } + b X + c$ 

( 1 1 ) 

où $T \in \mathbb { R } [ X ]$ . Ici , les coeficients $\lambda _ { 1 } , . . . , \lambda _ { n - 1 } , \lambda _ { n }$ e t $\mu _ { 1 } , \ldots , \mu _ { n - 1 } , \mu _ { n }$ appartiennent tous à R Il y en a 2n. Ils s 'obtiennent en n étapes successives $\operatorname { e t , }$ à chaque étape, la méthode utilisée est similaire à la méthode de multiplication et de remplacement que nous avons utilisée à plusieurs reprises. 

Détaillons la méthode. 

On commence par calculer $( \mathrm { c } ^ { \prime } \mathrm { e s t } \ \mathrm { l } ^ { \prime } \mathrm { e t a p e } \ 1 )$ les deux coeficients $\lambda _ { n }$ et $\mu _ { n }$ . Pour cela, on multiplie ( 1 1 ) par $ ( a X ^ { 2 } + b X + c ) ^ { n }$ , puis on remplace X par Œ : 

$$
\lambda_ {n} \alpha + \mu_ {n} = \frac {A _ {1} (\alpha)}{C (\alpha)}.
$$

Les coeficients $\lambda _ { n }$ et $\mu _ { n }$ étant réels , ils s 'obtiennent alors en identifiant les <sub>p</sub>arties réelles entre elles et les parties imaginaires entre elles . 

$\mathrm { L a }$ deuxième étape vise à calculer les deux coeficients $\lambda _ { n - 1 }$ et $\mu _ { n - 1 }$ Pour cela, on commence par faire passer l'élément simple de seconde espèce $( \lambda _ { n } X + \mu _ { n } ) / ( a X ^ { 2 } + b X + c ) ^ { n }$ à gauche de l 'égalité dans ( 1 1 ) . On obtient : 

$$
F _ {2} = \frac {\lambda_ {1} X + \mu_ {1}}{a X ^ {2} + b X + c} + \dots + \frac {\lambda_ {n - 1} X + \mu_ {n - 1}}{(a X ^ {2} + b X + c) ^ {n - 1}} + \frac {T}{C}\tag{12}
$$

où $F _ { 2 }$ désigne la fraction rationnelle de IR(X) définie par 

$$
F _ {2} = \frac {A _ {1}}{(a X ^ {2} + b X + c) ^ {n} C} - \frac {\lambda_ {n} X + \mu_ {n}}{(a X ^ {2} + b X + c) ^ {n}}.
$$

Simplifions l'écriture de $F _ { 2 }$ . En réduisant dans un premier temps au même dénominateur, puis en simplifiant par $a X ^ { 2 } + b X + c ,$ on obtient : 

$$
\frac {A _ {1}}{(a X ^ {2} + b X + c) ^ {n} C} - \frac {\lambda_ {n} X + \mu_ {n}}{(a X ^ {2} + b X + c) ^ {n}} = \frac {A _ {2}}{(a X ^ {2} + b X + c) ^ {n - 1} C}
$$

où $A _ { 2 }$ désigne un polynôme de $\mathbb { R } [ X ]$ . On remarquera, et c'est là tout l 'intérêt de la méthode, la présence du facteur $( a X ^ { 2 } + b X + c ) ^ { n - 1 }$ au dénominateur de la nouvelle fraction $F _ { 2 }$ que l'on vient d 'obtenir. On dit que l'on a diminué le degré . La décomposition ( 1 2) s'écrit alors : 

$$
\frac {A _ {2}}{(a X ^ {2} + b X + c) ^ {n - 1} C} = \frac {\lambda_ {1} X + \mu_ {1}}{a X ^ {2} + b X + c} + \dots + \frac {\lambda_ {n - 1} X + \mu_ {n - 1}}{(a X ^ {2} + b X + c) ^ {n - 1}} + \frac {T}{C}.\tag{13}
$$

On multiplie alors ( 1 3 ) par $( a X ^ { 2 } + b X + c ) ^ { n - 1 }$ , puis on remplace $X$ par $\alpha :$ 

$$
\lambda_ {n - 1} \alpha + \mu_ {n - 1} = \frac {A _ {2} (\alpha)}{C (\alpha)}
$$

et, comme précédemment, les deux coeficients réels $\lambda _ { n - 1 }$ et $\mu _ { n - 1 }$ s 'obtiennent en identifiant les parties réelles entre elles et les parties imaginaires entre elles . 

Il sufit alors de procéder de la même manière pour calculer successivement les coeficients $\lambda _ { n - 2 } , \mu _ { n - 2 }$ , puis les coeficients $\lambda _ { n - 3 } , ~ \mu _ { n - 3 }$ , et ainsi de suite jusqu 'aux coeficients $\lambda _ { 1 } , \mu _ { 1 }$ 

Si cette méthode possède l'inconvénient d'être lourde en calcul et donc . . . pénible, elle ofre cependant l'avantage non négligeable d e pouvoir vérifier, $\grave { \mathbf { a } } ,$ chaque étape, que l'on ne s 'est pas trompé. En efet, on doit pouvoir simplifier par $a X ^ { 2 } + b X + c$ au début de chacune des étapes. Par exemple, après simplication , la fraction $F _ { 2 }$ doit comporter $( a X ^ { 2 } + b X + c ) ^ { n - 1 }$ au dénominateur au lieu de $( a X ^ { 2 } + b X + c ) ^ { n }$ , la fraction $F _ { 3 }$ doit comporter $( a X ^ { 2 } + b X + c ) ^ { n - 2 }$ au dénominateur au lieu de $( a X ^ { 2 } + b X + c ) ^ { n - 1 }$ , etc. 

Exemple Considérons la fraction $F = ( X + 1 ) / ( ( X ^ { 2 } + 1 ) ^ { 2 } ( X - 1 ) )$ ) . Nous cherchons à déterminer sa décomposition en éléments simples sur R Cette fraction possède un seul pôle sur lR. (c 'est le réel 1) car $X ^ { 2 } + 1$ est irréductible sur R Sa décomposition en éléments simples sur lR. s'écrit formellement : 

$$
\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)} = Q + \frac {\gamma}{X - 1} + \underbrace {\frac {\lambda_ {1} X + \mu_ {1}}{X ^ {2} + 1} + \frac {\lambda_ {2} X + \mu_ {2}}{(X ^ {2} + 1) ^ {2}}} _ {\text {partie relative à} X ^ {2} + 1}\tag{14}
$$

où $Q \in \mathbb { R } [ X ]$ et $\gamma , \lambda _ { 1 } , \lambda _ { 2 } , \mu _ { 1 }$ et $\mu _ { 2 }$ désignent des réels . La partie entière $Q$ est nulle car le degré du numérateur est inférieur strictement à celui du dé nominateur. Nous laissons volontairement de côté pour l 'instant le calcul de 1 (calcul qui ne posera d'ailleurs aucune dificulté puisque 1 est un pôle simple) pour nous concentrer uniquement sur celui des coeficients $\lambda _ { 1 } , \mu _ { 1 } , \lambda _ { 2 }$ et µ . Les racines complexes du polynôme $X ^ { 2 } + 1$ sont i et -i. Ainsi, pour déterminer $\lambda _ { 2 }$ et $\mu _ { 2 }$ , nous multiplions dans un premier temps ( 14) par $( \hat { X } ^ { 2 } + 1 ) ^ { 2 }$ , puis nous remplaçons X par i : 

$$
\lambda_ {2} \mathrm{i} + \mu_ {2} = \left. \frac {X + 1}{X - 1} \right| _ {X = \mathrm{i}} = \frac {\mathrm{i} + 1}{\mathrm{i} - 1} = - \mathrm{i},
$$

d'où, par identification $( \lambda _ { 2 }$ et $\mu _ { 2 }$ sont réels) , $\lambda _ { 2 } = - 1$ et $\mu _ { 2 } = 0$ . Ainsi , 

$$
{\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)}} = {\frac {\gamma}{X - 1}} + {\frac {\lambda_ {1} X + \mu_ {1}}{X ^ {2} + 1}} + {\frac {- X}{(X ^ {2} + 1) ^ {2}}}.
$$

Pour déterminer les coeficients $\lambda _ { 1 }$ et $\mu _ { 1 }$ , il nous sufit de faire passer à gauche de l'égalité l'élément simple de seconde espèce que nous venons de déterminer : 

$$
\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)} + \frac {X}{(X ^ {2} + 1) ^ {2}} = \frac {\gamma}{X - 1} + \frac {\lambda_ {1} X + \mu_ {1}}{X ^ {2} + 1}.\tag{15}
$$

$_ { \mathrm { O r } , }$ en réduisant dans un premier temps au même dénominateur, puis en sim plifiant par $X ^ { 2 } + 1$ , on obtient : 

$$
\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)} + \frac {X}{(X ^ {2} + 1) ^ {2}} = \frac {X ^ {2} + 1}{(X ^ {2} + 1) ^ {2} (X - 1)} = \frac {1}{(X ^ {2} + 1) (X - 1)}.
$$

L 'égalité (15) s'écrit ainsi : 

$$
\frac {1}{(X ^ {2} + 1) (X - 1)} = \frac {\gamma}{X - 1} + \frac {\lambda_ {1} X + \mu_ {1}}{X ^ {2} + 1}.\tag{16}
$$

Les coeficients $\lambda _ { 1 }$ et $\mu _ { 1 }$ s 'obtiennent alors facilement en multipliant par $X ^ { 2 } { + } 1$ puis e n remplaçant X par i : 

$$
\lambda_ {1} \mathrm{i} + \mu_ {1} = \left. \frac {1}{X - 1} \right| _ {X = \mathrm{i}} = \frac {1}{\mathrm{i} - 1} = - \frac {\mathrm{i}}{2} - \frac {1}{2},
$$

$\vec { \mathbf { d } } ^ { \prime } \mathsf { o } \dot { \mathbf { u } } .$ , par identification $( \lambda _ { 1 } \in \mathbb { R }$ et $\mu _ { 1 } \in \mathbb { R } )$ $\begin{array} { r } { \lambda _ { 1 } = - \frac { 1 } { 2 } } \end{array}$ et $\mu _ { 1 } = - \frac { 1 } { 2 }$ . Enfin, le coeficient $\gamma$ s'obtient en multipliant , au choix, ( 14) ou (16) par $X - 1$ , puis en remplaçant X par 1 . Par exemple, en choisissant de multiplier ( 14) par $X - 1$ on obtient : 

$$
\gamma = \left. \frac {X + 1}{(X ^ {2} + 1) ^ {2}} \right| _ {X = 1} = \frac {1}{2}.
$$

Finalement, la décomposition de $F$ en éléments simples sur IR s'écrit : 

$$
{\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)}} = {\frac {{\frac {1}{2}}}{{X - 1}}} - {\frac {{\frac {1}{2}} X + {\frac {1}{2}}}{{X ^ {2} + 1}}} - {\frac {X}{(X ^ {2} + 1) ^ {2}}}.
$$

Remarque Une alternative à la méthode que nous venons d'exposer est de décomposer la fraction rationnelle non pas sur IR mais sur $\mathbb { C } ,$ et de regrouper deux à deux les éléments simples (de première espèce) correspondant à un pôle complexe $\alpha$ et à son conjugué a, ceci dans le but de reconstituer les éléments simples de seconde espèce correspondant au polynôme irréductible du second degré de racines complexes o: et a. Considérons, par exemple, la fraction $F = ( X + 1 ) / ( ( X ^ { 2 } + 1 ) ^ { 2 } ( X - 1 ) )$ . Sur C, 

$$
(X ^ {2} + 1) ^ {2} = (X - \mathrm{i}) ^ {2} (X + \mathrm{i}) ^ {2}.
$$

La fraction rationnelle F possède ainsi trois pôles sur C : un pôle simple (le réel 1) et deux pôles doubles (les imaginaires purs i et -i) . Sa décomposition en éléments simples sur C s 'écrit formellement : 

$$
\frac {X + 1}{(X ^ {2} + 1) ^ {2} (X - 1)} = \frac {\gamma}{X - 1} + \underbrace {\frac {\gamma_ {1}}{X - \mathrm{i}} + \frac {\gamma_ {2}}{(X - \mathrm{i}) ^ {2}}} _ {\text {partie relative à i}} + \underbrace {\frac {\gamma_ {1} ^ {\prime}}{X + \mathrm{i}} + \frac {\gamma_ {2} ^ {\prime}}{(X + \mathrm{i}) ^ {2}}} _ {\text {partie relative à -i}}
$$

où $\gamma ,$ Îl, Î , $\gamma _ { 1 } ^ { \prime }$ e t $\gamma _ { 2 } ^ { \prime }$ désignent des complexes. En appliquant la technique présentée au paragraphe 7.3.2, le coeficient $\gamma _ { 2 }$ s 'obtient en multipliant par $( X - \mathrm { i } ) ^ { 2 }$ , puis en remplaçant X par i : 

$$
\gamma_ {2} = \left. \frac {X + 1}{(X + \mathrm{i}) ^ {2} (X - 1)} \right| _ {X = \mathrm{i}} = \frac {\mathrm{i}}{4}.
$$

De même, le coeficient $\gamma _ { 2 } ^ { \prime }$ s 'obtient en multipliant par $( X + \mathrm { i } ) ^ { 2 }$ , puis en remplaçant X par -i : 

$$
\gamma_ {2} ^ {\prime} = \left. \frac {X + 1}{(X - \mathrm{i}) ^ {2} (X - 1)} \right| _ {X = - \mathrm{i}} = - \frac {\mathrm{i}}{4}.
$$

En fait, comme on le verra au paragraphe 7.3.4 (voir plus particulièrement en page 298), il est ici inutile de procéder au calcul de $\gamma _ { 2 } ^ { \prime }$ puisqu 'il est égal au conjugué de $\gamma _ { 2 }$ (cela vient du fait que la fraction $F$ est à coeficients réels) . 

Rassemblons maintenant les deux éléments simples ${ \frac { \mathrm { i } / 4 } { ( X - \mathrm { i } ) ^ { 2 } } } \operatorname { e t } { \frac { - \mathrm { i } / 4 } { ( X + \mathrm { i } ) ^ { 2 } } }$ 

$$
\frac {\mathrm{i} / 4}{(X - \mathrm{i}) ^ {2}} + \frac {- \mathrm{i} / 4}{(X + \mathrm{i}) ^ {2}} = \frac {1}{4} \left(\frac {\mathrm{i} (X + \mathrm{i}) ^ {2} - \mathrm{i} (X - \mathrm{i}) ^ {2}}{(X ^ {2} + 1) ^ {2}}\right) = \frac {- X}{(X ^ {2} + 1) ^ {2}}
$$

et on récupère (fort heureusement !) un des éléments simples de seconde espèce présents dans la partie relative à $X ^ { 2 } + 1$ lorsque nous avions décomposé en éléments simples sur R 

## Cas particulier

Si une fraction rationnelle F de R(X) , irréductible, est de la forme : 

$$
F = \frac {L}{(a X ^ {2} + b X + c) ^ {n}}
$$

avec $n \in \mathbb { N } , n \geqslant 2 , \deg ( L ) < \deg ( ( a X ^ { 2 } + b X + c ) ^ { n } )$ et $a X ^ { 2 } + b X + c$ un polynôme irréductible sur R (remarquer que l'on est ici dans les hypothèses du lemme 7 . 2) alors sa décomposition en éléments simples sur R s'obtient simple ment en efectuant une succession de divisions euclidiennes par $a X ^ { 2 } + b X + c$ (voir la démonstration du lemme 7 2) C 'est le cas par exemple de la fraction 

$$
F = \frac {X ^ {5} + 2}{(X ^ {2} + X + 1) ^ {3}}.
$$

Efectuons la division euclidienne de $X ^ { 5 } + 2$ par $X ^ { 2 } + X + 1$ . On obtient : 

$$
X ^ {5} + 2 = (X ^ {2} + X + 1) (X ^ {3} - X ^ {2} + 1) + (- X + 1).
$$

O n en déduit : 

$$
{\frac {X ^ {5} + 2}{(X ^ {2} + X + 1) ^ {3}}} = {\frac {X ^ {3} - X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}}} + {\frac {- X + 1}{(X ^ {2} + X + 1) ^ {3}}}.\tag{17}
$$

Efectuons à présent la division euclidienne de $X ^ { 3 } - X ^ { 2 } + 1 { \mathrm { ~ p a r ~ } } X ^ { 2 } + X + 1$ On obtient : 

$$
X ^ {3} - X ^ {2} + 1 = (X ^ {2} + X + 1) (X - 2) + (X + 3).
$$

On en déduit : 

$$
{\frac {X ^ {3} - X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}}} = {\frac {X - 2}{X ^ {2} + X + 1}} + {\frac {X + 3}{(X ^ {2} + X + 1) ^ {2}}}.\tag{18}
$$

Finalement , en regroupant (17) et ( 18) , on obtient la décomposition de $F$ en éléments simples sur R : 

$$
{\frac {X ^ {5} + 2}{(X ^ {2} + X + 1) ^ {3}}} = {\frac {X - 2}{X ^ {2} + X + 1}} + {\frac {X + 3}{(X ^ {2} + X + 1) ^ {2}}} + {\frac {- X + 1}{(X ^ {2} + X + 1) ^ {3}}}.
$$

## 7.3.4 Techniques de réduction du nombre des coeficients

## Utilisation de la parité

Soit F une fraction rationnelle irréductible de $\mathbb { K } ( X )$ avec $\mathbb { K } = \mathbb { R }$ ou $\mathbb { C } ,$ possédant un pôle $\alpha \in \mathbb { K }$ de multiplicité $h \geqslant 1$ . Dans la décomposition de $F$ en éléments simples sur IK, la partie relative au pôle a s 'écrit : 

$$
\frac {\lambda_ {1}}{X - \alpha} + \frac {\lambda_ {2}}{(X - \alpha) ^ {2}} + \dots + \frac {\lambda_ {h}}{(X - \alpha) ^ {h}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , . . . , \lambda _ { h }$ dans :OC.. Si, de pl us , la fonction rationnelle associée à $F ,$ que l 'on note encore $F _ { ; }$ , est paire ou impaire alors -a est également un pôle de $F ,$ , de même multiplicité que $\alpha ,$ la partie relative à -a s'écrivant : 

$$
\frac {\lambda_ {1} ^ {\prime}}{X + \alpha} + \frac {\lambda_ {2} ^ {\prime}}{(X + \alpha) ^ {2}} + \dots + \frac {\lambda_ {h} ^ {\prime}}{(X + \alpha) ^ {h}}
$$

avec $\lambda _ { 1 } ^ { \prime } , \lambda _ { 2 } ^ { \prime } , \ldots , \lambda _ { h } ^ { \prime }$ dans $\mathbb { K } .$ 

- Supposons $F$ paire. En remplaçant alors X par -X dans la partie relative au pôle $\alpha ,$ on a : 

$$
\begin{array}{l} \frac {\lambda_ {1}}{- X - \alpha} + \frac {\lambda_ {2}}{(- X - \alpha) ^ {2}} + \dots + \frac {\lambda_ {h}}{(- X - \alpha) ^ {h}} \\ = \frac {- \lambda_ {1}}{X + \alpha} + \frac {\lambda_ {2}}{(X + \alpha) ^ {2}} + \dots + \frac {(- 1) ^ {h} \lambda_ {h}}{(X + \alpha) ^ {h}} \end{array}
$$

car $1 / ( - 1 ) ^ { h } = ( - 1 ) ^ { h }$ . D 'où, puisque $F ( X ) = F ( - X )$ et par unicité de la décomposition : 

$$
\forall k \in \{1, 2, \dots , h \} \quad \lambda_ {k} ^ {\prime} = (- 1) ^ {k} \lambda_ {k}.
$$

- En procédant de manière analogue, on vérifie que si F est impaire alors 

$$
\forall k \in \{1, 2, \ldots , h \} \quad \lambda_ {k} ^ {\prime} = (- 1) ^ {k - 1} \lambda_ {k}.
$$

Exemple Considérons la fraction rationnelle $F = ( 2 X ^ { 2 } + 5 ) / ( X ^ { 2 } - 1 ) ^ { 3 }$ de JR(X) . La factorisation irréductible sur lR du dénominateur s 'écrit : 

$$
(X ^ {2} - 1) ^ {3} = (X - 1) ^ {3} (X + 1) ^ {3}.
$$

La fraction F possède sur lR deux pôles triples les réels 1 et - 1 ) . Sa décomposition en éléments simples sur lR s 'écrit ainsi (la partie entière est nulle) : 

$$
\frac {2 X ^ {2} + 5}{(X ^ {2} - 1) ^ {3}} = \frac {\lambda_ {1}}{X - 1} + \frac {\lambda_ {2}}{(X - 1) ^ {2}} + \frac {\lambda_ {3}}{(X - 1) ^ {3}} + \frac {\lambda_ {1} ^ {\prime}}{X + 1} + \frac {\lambda_ {2} ^ {\prime}}{(X + 1) ^ {2}} + \frac {\lambda_ {3} ^ {\prime}}{(X + 1) ^ {3}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , \lambda _ { 3 } , \lambda _ { 1 } ^ { \prime } , \lambda _ { 2 } ^ { \prime } , \lambda _ { 3 } ^ { \prime }$ dans lR. La propriété de parité de la fraction impose $\lambda _ { 1 } ^ { \prime } = - \lambda _ { 1 } , \lambda _ { 2 } ^ { \prime } = \lambda _ { 2 }$ et ${ \lambda } _ { 3 } ^ { \prime } = - { \lambda } _ { 3 }$ . On a donc : 

$$
\frac {2 X ^ {2} + 5}{(X ^ {2} - 1) ^ {3}} = \frac {\lambda_ {1}}{X - 1} + \frac {\lambda_ {2}}{(X - 1) ^ {2}} + \frac {\lambda_ {3}}{(X - 1) ^ {3}} + \frac {- \lambda_ {1}}{X + 1} + \frac {\lambda_ {2}}{(X + 1) ^ {2}} + \frac {- \lambda_ {3}}{(X + 1) ^ {3}}
$$

et il faut calculer seulement trois coeficients $( \lambda _ { 1 } , \lambda _ { 2 }$ et $\lambda _ { 3 } )$ au lieu des six coeficients initiaux. Le coeficient, $\lambda _ { 3 }$ s'obtient en multipliant par $( X - 1 ) ^ { 3 }$ puis en remplaçant X par 1 : 

$$
\lambda_ {3} = \left. \frac {2 X ^ {2} + 5}{(X + 1) ^ {3}} \right| _ {X = 1} = \frac {7}{8}.
$$

Pour obtenir les coeficients $\lambda _ { 1 }$ et $\lambda _ { 2 }$ , <sub>on</sub> <sub>peut</sub> <sub>remplacer</sub> $X$ par deux valeurs particulières. Par exemple, en prenant $X = 0$ , on obtient assez facilement : 

$$
- \frac {1 3}{8} = - \lambda_ {1} + \lambda_ {2}.
$$

En prenant $X = 2 ,$ , on obtient (cette fois-ci avec un peu plus de dificulté) 

$$
- \frac {1 3}{4} = 6 \lambda_ {1} + 1 0 \lambda_ {2}.
$$

On en déduit alors $\lambda _ { 1 } = 1 3 / 1 6$ et $\lambda _ { 2 } = - 1 3 / 1 6 . \mathrm { ~ D } ^ { \prime }$ où 

$$
\frac {2 X ^ {2} + 5}{(X ^ {2} - 1) ^ {3}} = \frac {\frac {1 3}{1 6}}{X - 1} + \frac {- \frac {1 3}{1 6}}{(X - 1) ^ {2}} + \frac {\frac {7}{8}}{(X - 1) ^ {3}} + \frac {- \frac {1 3}{1 6}}{X + 1} + \frac {- \frac {1 3}{1 6}}{(X + 1) ^ {2}} + \frac {- \frac {7}{8}}{(X + 1) ^ {3}}.
$$

Remarquons que pour obtenir les coeficients $\lambda _ { 1 } , \lambda _ { 2 }$ et $\lambda _ { 3 }$ simultanément, nous aurions pu utiliser la technique basée sur la division selon les puissances crois-<sub>sante</sub> <sub>ici</sub> <sub>à</sub> <sub>l'ordre</sub> <sub>2</sub> <sub>(voir</sub> <sub>au</sub> <sub>paragraphe</sub> 7.3.2). <sub>Dans</sub> <sub>le</sub> <sub>cas</sub> <sub>présent,</sub> <sub>efectuer</sub> <sub>une</sub> telle division conduirait à des calculs pénibles , longs et donc sources d'erreurs . 

En fait , il $\boldsymbol { \mathrm { n ^ { \prime } } }$ est pas nécessaire d'efectuer cette division jusqu'à l 'ordre 2 . Une <sub>division</sub> <sub>à</sub> <sub>l'ordre</sub> 1 <sub>est</sub> <sub>en</sub> <sub>efet</sub> <sub>sufisante</sub> <sub>pour</sub> <sub>déterminer,</sub> <sub>dans</sub> <sub>l'ordre</sub> <sub>d'ap-</sub> parition, les coeficients $\lambda _ { 3 }$ et $\lambda _ { 2 }$ (ce qui nous permettra de vérifier au passage <sub>que</sub> <sub>l'on</sub> <sub>ne</sub> <sub>s 'est</sub> <sub>pas</sub> <sub>trompé</sub> <sub>dans</sub> <sub>le</sub> <sub>calcul</sub> <sub>de</sub> À3), <sub>le</sub> <sub>calcul</sub> <sub>de</sub> $\lambda _ { 1 }$ s 'efectuant alors par une autre technique (par exemple, en prenant $X = 0$ comme nous l'avons fait) . 

## Utilisation de la conjugaison

Supposons qu'une fraction rationnelle irréductible $F$ possède pour pôles les complexes conjugués a et $\overline { { \alpha } }$ et que cette fraction rationnelle soit à coeficients réels . Dans la décomposition de $F$ en éléments simples sur $\mathbb { C } _ { : }$ , la partie relative au pôle $\alpha \in \mathbb { C } \backslash$ IR s 'écrit : 

$$
\frac {\lambda_ {1}}{X - \alpha} + \frac {\lambda_ {2}}{(X - \alpha) ^ {2}} + \dots + \frac {\lambda_ {h}}{(X - \alpha) ^ {h}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , \ldots , \lambda _ { h }$ dans C, et celle relative au pôle conjugué $\overline { { \alpha } }$ s 'écrit : 

$$
\frac {\beta_ {1}}{X - \overline {{{{\alpha}}}}} + \frac {\beta_ {2}}{(X - \overline {{{{\alpha}}}}) ^ {2}} + \dots + \frac {\beta_ {h}}{(X - \overline {{{{\alpha}}}}) ^ {h}}
$$

avec $\beta _ { 1 } , \beta _ { 2 } , \ldots , \beta _ { h }$ dans C. Puisque $F$ est à coeficients réels, ${ \overline { { F } } } = F$ . Ainsi, en conjuguant la partie relative au pôle a et par unicité de la décomposition, on obtient : 

$$
\forall k \in \{1, 2, \dots , h \} \quad \beta_ {k} = \overline {{{{\lambda_ {k}}}}}.
$$

Exemple Considérons la fraction rationnelle suivante 

$$
F = (X ^ {2} + 1) / (X ^ {2} + X + 1) ^ {2}.
$$

C 'est une fraction de C (X ) . Cherchons sa décomposition en éléments simples sur C. Ses pôles sur C sont les deux complexes conjugués j et $\bar { \bf j }$ (leur ordre de multiplicité est 2) car 

$$
(X ^ {2} + X + 1) ^ {2} = (X - \mathrm{j}) ^ {2} (X - \bar {\mathrm{j}}) ^ {2}.
$$

Sa décomposition en éléments simples sur C s'écrit ainsi formellement : 

$$
\frac {X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}} = \frac {\lambda_ {1}}{X - \mathrm{j}} + \frac {\lambda_ {2}}{(X - \mathrm{j}) ^ {2}} + \frac {\beta_ {1}}{X - \bar {\mathrm{j}}} + \frac {\beta_ {2}}{(X - \bar {\mathrm{j}}) ^ {2}}
$$

où les quatre scalaires $\lambda _ { 1 } , \lambda _ { 2 } , \beta _ { 1 }$ et $\beta _ { 2 }$ appartiennent à C (la partie entière est nulle) . En conjuguant les deux membres de cette égalité, en prenant en compte que la fraction rationnelle est à coeficients réels, et par unicité de la décomposition, on obtient : $\beta _ { 1 } = \overline { { \lambda _ { 1 } } }$ et $\beta _ { 2 } = \overline { { \lambda _ { 2 } } }$ . Ainsi , 

$$
\frac {X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}} = \frac {\lambda_ {1}}{X - \mathrm{j}} + \frac {\lambda_ {2}}{(X - \mathrm{j}) ^ {2}} + \frac {\overline {{\lambda_ {1}}}}{X - \bar {\mathrm{j}}} + \frac {\overline {{\lambda_ {2}}}}{(X - \bar {\mathrm{j}}) ^ {2}}.\tag{19}
$$

Utilisant la technique présentée au paragraphe 7.3.2, le coeficient $\lambda _ { 2 }$ s 'obtient facilement en multipliant par $( X - \mathrm { j } ) ^ { 2 }$ puis en remplaçant X par j : 

$$
\lambda_ {2} = \left. \frac {X ^ {2} + 1}{(X - \bar {\mathrm{j}}) ^ {2}} \right| _ {X = \mathrm{j}} = \frac {\mathrm{j} ^ {2} + 1}{(\mathrm{j} - \bar {\mathrm{j}}) ^ {2}} = \frac {- \mathrm{j}}{(\mathrm{i} \sqrt {3}) ^ {2}} = \frac {\mathrm{j}}{3}
$$

où on a utilisé que $1 + \mathbf { j } + \mathbf { j } ^ { 2 } = 0 \operatorname { e t } { \mathbf { j } } - \mathbf { \bar { j } } = 2 \mathrm { i } \times \mathcal { T } \mathrm { m ( \mathbf { j } ) } = \mathrm { i } \sqrt { 3 } .$ . Calculons à présent le coeficient $\lambda _ { 1 }$ . Réduisons pour cela au même dénominateur les éléments simples contenant $\lambda _ { 2 } = \mathrm { j } / 3$ et $\overline { { \lambda _ { 2 } } } = \bar { \bf j } / 3$ : 

$$
\begin{array}{r c l} \frac {\mathrm{j} / 3}{(X - \mathrm{j}) ^ {2}} + \frac {\bar {\mathrm{j}} / 3}{(X - \bar {\mathrm{j}}) ^ {2}} & = & \frac {\mathrm{j} (X ^ {2} - 2 \bar {\mathrm{j}} X + \bar {\mathrm{j}} ^ {2}) + \bar {\mathrm{j}} (X ^ {2} - 2 \mathrm{j} X + \mathrm{j} ^ {2})}{3 (X ^ {2} + X + 1) ^ {2}} \\ & = & - \frac {X ^ {2} + 4 X + 1}{3 (X ^ {2} + X + 1) ^ {2}} \end{array}
$$

où on a utilisé que ${ \mathfrak { j } } \times { \bar { \mathfrak { j } } } = 1 , { \mathfrak { j } } \times { \bar { \mathfrak { j } } } ^ { 2 } = { \bar { \mathfrak { j } } } , { \bar { \mathfrak { j } } } \times { \mathfrak { j } } ^ { 2 } = { \mathfrak { j } } { \mathrm { ~ e t ~ } } { \mathfrak { j } } + { \bar { \mathfrak { j } } } = 2 { \mathcal { R } } { \mathrm { e } } ( { \mathfrak { j } } ) = - 1$ L'égalité ( 19) s'écrit alors : 

$$
\underbrace {\frac {X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}} + \frac {X ^ {2} + 4 X + 1}{3 (X ^ {2} + X + 1) ^ {2}}} _ {= \frac {4 / 3}{X ^ {2} + X + 1}} = \frac {\lambda_ {1}}{X - \mathrm{j}} + \frac {\overline {{\lambda_ {1}}}}{X - \overline {{\mathrm{j}}}}.
$$

Noter la diminution du degré au dénominateur. Il sufit alors de multiplier cette égalité par $X - \mathrm { j }$ , puis de remplacer X par j : 

$$
\lambda_ {1} = \left. \frac {4 / 3}{X - \bar {\mathrm{j}}} \right| _ {X = \mathrm{j}} = \frac {4 / 3}{\mathrm{j} - \bar {\mathrm{j}}} = \frac {4 / 3}{\mathrm{i} \sqrt {3}} = - \frac {4 \sqrt {3} \mathrm{i}}{9}.
$$

D 'où $\overline { { \lambda _ { 1 } } } = 4 \sqrt { 3 } \mathrm { i } / 9$ . On obtient finalement : 

$$
\frac {X ^ {2} + 1}{(X ^ {2} + X + 1) ^ {2}} = \frac {- 4 \sqrt {3} \mathrm{i} / 9}{X - \mathrm{j}} + \frac {\mathrm{j} / 3}{(X - \mathrm{j}) ^ {2}} + \frac {4 \sqrt {3} \mathrm{i} / 9}{X - \bar {\mathrm{j}}} + \frac {\bar {\mathrm{j}} / 3}{(X - \bar {\mathrm{j}}) ^ {2}}.
$$

Bien sûr, pour déterminer les coeficients $\lambda _ { 1 }$ et $\lambda _ { 2 }$ , nous aurions pu utiliser la méthode utilisant une division selon les puissances croissantes (cette méthode a été exposée au paragraphe 7.3.2) . 

EXERCICE 2 Décomposer en éléments simples sur lR les fractions : 

$$
F _ {1} = \frac {X}{(X - 1) ^ {2} (X - 2)} \quad \mathrm{et} \quad F _ {2} = \frac {4}{(X ^ {2} - 1) ^ {2}}.
$$

## 7.4 Exercices de synthèse

EXERCICE 3 On considère dans IR[X] le polynôme 

$$
P = X ^ {5} - 3 X ^ {4} + 5 X ^ {3} - 7 X ^ {2} + 6 X - 2.
$$

1 - Vérifier que 1 est une racine multiple de P, donner sa multiplicité et factoriser P sous forme d 'un produit de polynômes irréductibles dans IR[X] et dans C[X]. 

2 - Décomposer en éléments simples dans IR(X) la fraction rationnelle : 

$$
F = \frac {X ^ {2} + 3}{X ^ {5} - 3 X ^ {4} + 5 X ^ {3} - 7 X ^ {2} + 6 X - 2}.
$$

EXERCICE 4 

1 Décomposer en éléments simples sur lR la fraction rationnelle suivante : 

$$
\frac {X ^ {3} - X ^ {2} + 2 X - 3}{(X ^ {2} + X + 1) ^ {2}}.
$$

2 - Soit P le polynôme de IR[X] défini par 

$$
P = X ^ {6} + 4 X ^ {5} + 8 X ^ {4} + 1 0 X ^ {3} + 8 X ^ {2} + 4 X + 1.
$$

Sans utiliser la factorisation de P donnée ci- dessous, vérifier que - 1 est une racine double (dans IR) de P et que j et I sont deux racines doubles (dans C) de P . En déduire que $P = ( X + 1 ) ^ { 2 } ( X ^ { 2 } + X + 1 ) ^ { 2 }$ 

3 - On considère la fraction rationnelle de IR (X) suivante : 

$$
F = \frac {X ^ {2} - 3 X - 2}{X ^ {6} + 4 X ^ {5} + 8 X ^ {4} + 1 0 X ^ {3} + 8 X ^ {2} + 4 X + 1}.
$$

Vérifier que $F = ( X ^ { 2 } - 3 X - 2 ) / ( ( X - \alpha ) ^ { 2 } C ^ { 2 } )$ avec a $\in \mathbb { R }$ et $C \in \mathbb { R } [ X ]$ . En utilisant une division selon les puissances croissantes, calculer $\lambda _ { 1 } \in \mathbb { R } , \lambda _ { 2 } \in \mathbb { R }$ et $R \in \mathbb { R } [ X ]$ tels que 

$$
F = \frac {\lambda_ {1}}{X - \alpha} + \frac {\lambda_ {2}}{(X - \alpha) ^ {2}} + \frac {R}{C ^ {2}}.
$$

Terminer la décomposition en éléments simples de F sur lR. 

## EXERCICE 5

1 <sub>-</sub> Soit n un entier non nul. Montrer que 

$$
\sum_ {k = 1} ^ {n} \frac {1}{k (k + 1) (k + 2)} = \frac {1}{4} - \frac {1}{2 (n + 1) (n + 2)}.
$$

2 - Soient n et p deux entiers non nuls. Montrer que 

$$
\sum_ {k = 1} ^ {p} \frac {1}{(n + k - 1) (n + k)} = \frac {1}{n} - \frac {1}{n + p}.
$$

En déduire l 'inégalité : 

$$
\sum_ {k = 1} ^ {p} \frac {1}{(n + k) ^ {2}} <   \frac {1}{n} - \frac {1}{n + p}.
$$

## 7.5 Solution des exercices

## Solution de l'exercice 1

Dans $X ^ { 4 } / ( X ^ { 4 } - 1 )$ , le degré du numérateur est égal à celui du dénominateur. Dans la décomposition de $X ^ { 4 } / ( X ^ { 4 } - 1 )$ en éléments simples (sur lR ou sur q , la partie entière n 'est donc pas nulle. C 'est le polynôme constant 1 puisque $X ^ { 4 } = ( X ^ { 4 } - 1 ) \times 1 + 1$ , d'où 

$$
\frac {X ^ {4}}{X ^ {4} - 1} = 1 + \frac {1}{X ^ {4} - 1}.
$$

Les racines (complexes) du polynôme $X ^ { 4 } - 1$ sont les nombres 1 , i, - 1 et - i . C e sont des racines simples. Ainsi , $X ^ { 4 } - 1 = ( X - 1 ) ( X - \mathrm { i } ) ( X + 1 ) ( X + \mathrm { i } )$ $\mathbf { D } _ { } ^ { } \mathrm { { o } \dot { \mathbf { u } } }$ la décompositon (formelle) de $X ^ { 4 } / ( X ^ { 4 } - 1 )$ en éléments simples sur C : 

$$
{\frac {X ^ {4}}{X ^ {4} - 1}} = 1 + {\frac {\lambda_ {1}}{X - 1}} + {\frac {\lambda_ {2}}{X - \mathrm{i}}} + {\frac {\lambda_ {3}}{X + 1}} + {\frac {\lambda_ {4}}{X + \mathrm{i}}}
$$

avec $\lambda _ { 1 } , \lambda _ { 2 } , \lambda _ { 3 } , \lambda _ { 4 }$ dans C. Les résidus aux quatre pôles s'obtiennent facile ment en utilisant la formule de dérivation (à utiliser de préférence lorsque le dénominateur est donné sous une forme non factorisée, ce qui est le cas ici) . On a : $( X ^ { 4 } - 1 ) ^ { \prime } = 4 X ^ { 3 }$ , d'où 

$$
\lambda_ {1} = \left. \frac {1}{4 X ^ {3}} \right| _ {X = 1} = \frac {1}{4}, \qquad \lambda_ {2} = \left. \frac {1}{4 X ^ {3}} \right| _ {X = \mathrm{i}} = \frac {1}{4 \mathrm{i} ^ {3}} = - \frac {1}{4 \mathrm{i}} = - \frac {\mathrm{i}}{4 \mathrm{i} ^ {2}} = \frac {\mathrm{i}}{4},
$$

$$
\lambda_ {3} = \left. \frac {1}{4 X ^ {3}} \right| _ {X = - 1} = - \frac {1}{4}, \quad \lambda_ {4} = \left. \frac {1}{4 X ^ {3}} \right| _ {X = - \mathrm{i}} = - \frac {\mathrm{i}}{4}.
$$

Finalement, la décompositon de $X ^ { 4 } / ( X ^ { 4 } - 1 )$ en éléments simples sur C s'écrit : 

$$
\frac {X ^ {4}}{X ^ {4} - 1} = 1 + \frac {1}{4} \left(\frac {1}{X - 1} + \frac {\mathrm{i}}{X - \mathrm{i}} - \frac {1}{X + 1} - \frac {\mathrm{i}}{X + \mathrm{i}}\right).
$$

Remarquons que la fraction $1 / ( X ^ { 4 } - 1 )$ est paire. Les deux coeficients $\lambda _ { 1 }$ et $\lambda _ { 3 }$ relatifs respectivement au pôle 1 et à son opposé, le pôle - 1 , sont donc opposés l'un de l'autre $( \lambda _ { 3 } ~ = ~ - \lambda _ { 1 } )$ . Pour la même raison, $\lambda _ { 4 } ~ = ~ - \lambda _ { 2 }$ . De plus, la fraction $1 / ( X ^ { 4 } - 1 )$ est à coeficients réels. Les deux coeficients $\lambda _ { 2 }$ et $\lambda _ { 4 }$ relatifs respectivement au pôle i et à son conjugué, le pôle -i, sont donc conjugués l 'un de l'autre $( \lambda _ { 4 } = { \overline { { \lambda _ { 2 } } } } )$ . Ainsi , on a à la fois $\lambda _ { 4 } = - \lambda _ { 2 }$ et $\lambda _ { 4 } = \overline { { \lambda _ { 2 } } }$ 4 ce qui donne : $\lambda _ { 2 } + \overline { { \lambda _ { 2 } } } = 0$ . Le coeficient $\lambda _ { 2 }$ est donc imaginaire pur. Il en va de même pour $\lambda _ { 4 }$ 

Pour obtenir la décomposition en éléments simples sur IR, il sufit alors de regrouper les deux éléments simples $\mathrm { i } / ( X - \mathrm { i } )$ et $- \mathrm { i } / ( X + \mathrm { i } )$ : 

$$
\frac {\mathrm{i}}{X - \mathrm{i}} - \frac {\mathrm{i}}{X + \mathrm{i}} = - \frac {2}{X ^ {2} + 1}.
$$

D'où la décomposition de $X ^ { 4 } / ( X ^ { 4 } - 1 )$ en éléments simples sur $\mathbb { R }$ : 

$$
\frac {X ^ {4}}{X ^ {4} - 1} = 1 + \frac {1}{4} \left(\frac {1}{X - 1} - \frac {1}{X + 1} - \frac {2}{X ^ {2} + 1}\right).
$$

## Solution de l'exercice 2

1 - La fraction rationnelle $F _ { 1 } = X / ( ( X - 1 ) ^ { 2 } ( X - 2 ) )$ possède un pôle simple (le réel 2) et un pôle double (le réel 1 ) . Sa décomposition en éléments simple sur IR s'écrit ainsi sous la forme : 

$$
{\frac {X}{(X - 1) ^ {2} (X - 2)}} = Q + {\frac {a}{(X - 1) ^ {2}}} + {\frac {b}{X - 1}} + {\frac {\lambda}{X - 2}}
$$

avec $Q = 0$ et $a , b$ et À dans R Le coeficient À s 'obtient en multipliant par $X - 2$ puis en remplaçant X par 2 . On obtient : $\lambda = 2$ . Le coeficient a s 'obtient en multipliant par $( X - 1 ) ^ { 2 }$ puis en remplaçant X par 1 . On obtient : $a = - 1$ On a donc : 

$$
\frac {X}{(X - 1) ^ {2} (X - 2)} = - \frac {1}{(X - 1) ^ {2}} + \frac {b}{X - 1} + \frac {2}{X - 2}.
$$

Enfin, le coeficient b peut être obtenu en donnant une valeur particulière à X (en prenant soin, néanmoins, d'éviter les valeurs des deux pôles) . En prenant par exemple $X = 0$ , on obtient facilement $b ~ = ~ - 2$ . Alternativement, pour calculer le coeficient restant , b, nous aurions pu multiplier par X et travailler sur l 'égalité obtenue par passage à la limite $( X \to + \infty )$ 

$$
\overbrace {\lim _ {X \to + \infty} \frac {X ^ {2}}{(X - 1) ^ {2} (X - 2)}} ^ {= 0} = \overbrace {\lim _ {X \to + \infty} \left(- \frac {X}{(X - 1) ^ {2}} + \frac {b X}{X - 1} + \frac {2 X}{X - 2}\right)} ^ {= b + 2},
$$

d'où $b = - 2$ . Ainsi, 

$$
\frac {X}{(X - 1) ^ {2} (X - 2)} = - \frac {1}{(X - 1) ^ {2}} - \frac {2}{X - 1} + \frac {2}{X - 2}.
$$

La fraction rationnelle $F _ { 2 } = 4 / ( X ^ { 2 } - 1 ) ^ { 2 }$ possède deux pôles doubles (les réels 1 et - 1 ) . En utilisant la parité de $F _ { 2 }$ , sa décomposition en éléments simples sur lR s'écrit sous la forme : 

$$
{\frac {4}{(X ^ {2} - 1) ^ {2}}} = Q + {\frac {a}{(X - 1) ^ {2}}} + {\frac {b}{X - 1}} + {\frac {a}{(X + 1) ^ {2}}} + {\frac {- b}{X + 1}}
$$

avec $Q = 0$ et $a , b$ dans lR. Le coeficient a s 'obtient en multipliant par $( \dot { X _ { { - } 1 } } ) ^ { 2 }$ puis en remplaçant X par 1 . On trouve $a = 1$ . On a donc : 

$$
{\frac {4}{(X ^ {2} - 1) ^ {2}}} = {\frac {1}{(X - 1) ^ {2}}} + {\frac {b}{X - 1}} + {\frac {1}{(X + 1) ^ {2}}} + {\frac {- b}{X + 1}}.
$$

Le coeficient b s'obtient alors facilement en remplaçant X par O. On trouve $b = - 1$ . Ainsi, 

$$
\frac {4}{(X ^ {2} - 1) ^ {2}} = \frac {1}{(X - 1) ^ {2}} - \frac {1}{X - 1} + \frac {1}{(X + 1) ^ {2}} + \frac {1}{X + 1}.
$$

## Solution de l'exercice 3

1 - On vérifie que $P ( 1 ) = P ^ { \prime } ( 1 ) = P ^ { \prime \prime } ( 1 ) = 0$ et $P ^ { ( 3 ) } ( 1 ) \neq 0$ . Ainsi , 1 est une racine de P de multiplicité 3 et P est divisible par $( X - 1 ) ^ { 3 }$ . Efectuons la division euclidienne de P par $( X - 1 ) ^ { 3 }$ (le reste est nul) . On obtient : 

$$
P = (X - 1) ^ {3} (X ^ {2} + 2)
$$

et il n'est alors pas utile de poursuivre car $X ^ { 2 } + 2$ est irréductible dans IR [X] . Remarquons que nous aurions pu faire apparaître le polynôme $( X - 1 ) ^ { 3 }$ , soit l'expression $X ^ { 3 } - 3 X ^ { 2 } + 3 X - 1$ , directement dans celle de P en procédant comme suit : 

$$
\begin{array}{r l} & X ^ {5} - 3 X ^ {4} + 5 X ^ {3} - 7 X ^ {2} + 6 X - 2 \\ & = X ^ {5} - 3 X ^ {4} + 3 X ^ {3} + 2 X ^ {3} - X ^ {2} - 6 X ^ {2} + 6 X - 2 \\ & = X ^ {2} (X ^ {3} - 3 X ^ {2} + 3 X - 1) + 2 (X ^ {3} - 3 X ^ {2} + 3 X - 1) \\ & = (X ^ {2} + 2) (X ^ {3} - 3 X ^ {2} + 3 X - 1) = (X ^ {2} + 2) (X - 1) ^ {3}. \end{array}
$$

La factorisation irréductible de P sur IR s 'écrit ainsi $P = ( X - 1 ) ^ { 3 } ( X ^ { 2 } + 2 )$ S 'en déduit la factorisation irréductible de $P$ sur C : 

$$
P = (X - 1) ^ {3} (X - \mathrm{i} \sqrt {2}) (X + \mathrm{i} \sqrt {2}).
$$

2 - Pour décomposer en éléments simples sur IR la fraction F, on se propose de calculer d'abord la somme partielle relative au pôle triple 1 . Pour cela, on pose : $Y = X - 1$ . On remplace donc X par $Y + 1$ . On a ainsi : 

$$
{\frac {X ^ {2} + 3}{(X - 1) ^ {3} (X ^ {2} + 2)}} = {\frac {Y ^ {2} + 2 Y + 4}{Y ^ {3} (Y ^ {2} + 2 Y + 3)}}.
$$

On efectue ensuite la division suivant les puissances croissantes à l 'ordre 2 du polynôme $4 + 2 Y + Y ^ { 2 }$ par le polynôme $3 + 2 Y + Y ^ { 2 }$ . On obtient : 

$$
4 + 2 Y + Y ^ {2} = (3 + 2 Y + Y ^ {2}) (\frac {4}{3} - \frac {2}{9} Y + \frac {1}{2 7} Y ^ {2}) + \frac {1}{2 7} Y ^ {3} (4 - Y).
$$

Ainsi , 

$$
{\frac {Y ^ {2} + 2 Y + 4}{Y ^ {3} (Y ^ {2} + 2 Y + 3)}} = {\frac {\frac {4}{3}}{Y ^ {3}}} - \frac {\frac {2}{9}}{Y ^ {2}} + \frac {\frac {1}{2 7}}{Y} + \frac {\frac {1}{2 7} (4 - Y)}{3 + 2 Y + Y ^ {2}}.
$$

On revient alors à l'indéterminée X en remplaçant Y par X - 1 . Finalement, 

$$
{\frac {X ^ {2} + 3}{(X - 1) ^ {3} (X ^ {2} + 2)}} = {\frac {\frac {4}{3}}{(X - 1) ^ {3}}} - {\frac {\frac {2}{9}}{(X - 1) ^ {2}}} + {\frac {\frac {1}{2 7}}{X - 1}} + {\frac {\frac {1}{2 7} (- X + 5)}{X ^ {2} + 2}}.
$$

Solution de l'exercice 4 

1 La division euclidienne de $X ^ { 3 } - X ^ { 2 } + 2 X - 3 \operatorname { p a r } X ^ { 2 } + X + 1$ permet d 'écrire 

$$
X ^ {3} - X ^ {2} + 2 X - 3 = (X ^ {2} + X + 1) (X - 2) + (3 X - 1).
$$

O n en déduit : 

$$
\frac {X ^ {3} - X ^ {2} + 2 X - 3}{(X ^ {2} + X + 1) ^ {2}} = \frac {X - 2}{X ^ {2} + X + 1} + \frac {3 X - 1}{(X ^ {2} + X + 1) ^ {2}}.
$$

$2 \mathrm { ~ - ~ } \mathrm { O n ~ } \mathrm { ~ a ~ } : P ( - 1 ) = 0 : - 1$ est donc une racine de P. De plus, $P ^ { \prime } = 6 X ^ { 5 } +$ $2 0 X ^ { 4 } + 3 2 X ^ { 3 } + 3 0 X ^ { 2 } + 1 6 X + 4$ et $P ^ { \prime } ( - 1 ) = 0 : - 1$ est donc une racine de multiplicité au moins 2. Enfin, $P ^ { \prime \prime } = 3 0 X ^ { 4 } + 8 0 X ^ { 3 } + 9 6 X ^ { 2 } + 6 0 X + 1 6$ et on vérifie que $P ^ { \prime \prime } ( - 1 ) \neq 0$ . Finalement, on peut dire que - 1 est une racine double. De même, on vérifie que $P ( \mathfrak { j } ) = P ^ { \prime } ( \mathfrak { j } ) = 0$ et $P ^ { \prime \prime } ( \mathrm { j } ) \neq 0$ Il est inutile de faire de même pour $\bar { \bf j }$ puisque le polynôme $P$ est à coeficients réels. On remarque que 

$$
(X - \mathrm{j}) ^ {2} (X - \bar {\mathrm{j}}) ^ {2} = (X ^ {2} + X + 1) ^ {2}.
$$

Bilan, le polynôme P est factorisable par $( X + 1 ) ^ { 2 }$ (polynôme de degré 2) et par $( X ^ { 2 } + X + 1 ) ^ { 2 }$ polynôme de degré 4) . Puisque P est de degré 6 et puisque $( X + 1 ) ^ { 2 }$ et $( X ^ { 2 } + X + 1 ) ^ { 2 }$ sont premiers entre eux, on obtient : 

$$
P = \lambda (X + 1) ^ {2} (X ^ {2} + X + 1) ^ {2}
$$

avec $\lambda \in \mathbb { R }$ Puisque $P$ est unitaire, $\lambda = 1$ . Ce résultat se vérifie en développant le terme de droite. 

3 - D'après ce qui précède, 

$$
F = \frac {X ^ {2} - 3 X - 2}{(X - \alpha) ^ {2} C ^ {2}} \quad \mathrm{avec} \quad \alpha = - 1 \mathrm{et} C = X ^ {2} + X + 1.
$$

On efectue le changement d'indéterminée suivant : $Y = X + 1$ . En remplaçant X par $Y - 1$ , le polynôme $X ^ { 2 } - 3 X - 2$ devient $2 - 5 Y + Y ^ { 2 }$ et le polynôme $( X ^ { 2 } + X + 1 ) ^ { 2 }$ devient $1 - 2 Y + 3 Y ^ { 2 } - 2 Y ^ { 3 } + Y ^ { 4 }$ . En efectuant une division selon les puissances croissances à l 'ordre 1 , on obtient : 

$$
2 - 5 Y + Y ^ {2} = (1 - 2 Y + 3 Y ^ {2} - 2 Y ^ {3} + Y ^ {4}) (2 - Y) - 7 Y ^ {2} + 7 Y ^ {3} - 4 Y ^ {4} + Y ^ {5}.
$$

On en déduit : 

$$
\frac {2 - 5 Y + Y ^ {2}}{Y ^ {2} (1 - 2 Y + 3 Y ^ {2} - 2 Y ^ {3} + Y ^ {4})} = \frac {- 1}{Y} + \frac {2}{Y ^ {2}} + \frac {- 7 + 7 Y - 4 Y ^ {2} + Y ^ {3}}{1 - 2 Y + 3 Y ^ {2} - 2 Y ^ {3} + Y ^ {4}}.
$$

Revenons à l'indéterminée X . En remplaçant Y par $X + 1$ , on obtient : 

$$
{\frac {X ^ {2} - 3 X - 2}{(X + 1) ^ {2} (X ^ {2} + X + 1) ^ {2}}} = {\frac {- 1}{X + 1}} + {\frac {2}{(X + 1) ^ {2}}} + {\frac {X ^ {3} - X ^ {2} + 2 X - 3}{(X ^ {2} + X + 1) ^ {2}}}.
$$

En regroupant ce dernier résultat avec celui de la première question, on obtient finalement : 

$$
{\frac {X ^ {2} - 3 X - 2}{(X + 1) ^ {2} (X ^ {2} + X + 1) ^ {2}}} = {\frac {- 1}{X + 1}} + {\frac {2}{(X + 1) ^ {2}}} + {\frac {X - 2}{X ^ {2} + X + 1}} + {\frac {3 X - 1}{(X ^ {2} + X + 1) ^ {2}}}.
$$

## Solution de l'exercice 5

1 - La décomposition en éléments simples de $1 / \left( X ( X + 1 ) ( X + 2 ) \right) { \mathrm { s } } ^ { \prime } { \mathrm { e c r i t } }$ 

$$
\frac {1}{X (X + 1) (X + 2)} = \frac {1}{2 X} - \frac {1}{X + 1} + \frac {1}{2 (X + 2)}.
$$

Soit $n \in \mathbb { N } ^ { * }$ . On en déduit l'égalité : 

$$
\sum_ {k = 1} ^ {n} \frac {1}{k (k + 1) (k + 2)} = \frac {1}{2} \sum_ {k = 1} ^ {n} \frac {1}{k} - \underbrace {\sum_ {k = 1} ^ {n} \frac {1}{k + 1}} _ {(\star)} + \frac {1}{2} \underbrace {\sum_ {k = 1} ^ {n} \frac {1}{k + 2}} _ {(\star \star)}.
$$

Efectuons les changements d'indice $k ^ { \prime } = k + 1$ dans la somme ( *) et $k ^ { \prime \prime } = k + 2$ dans la somme ( **) : 

$$
\sum_ {k = 1} ^ {n} \frac {1}{k + 1} = \sum_ {k ^ {\prime} = 2} ^ {n + 1} \frac {1}{k ^ {\prime}}, \quad \sum_ {k = 1} ^ {n} \frac {1}{k + 2} = \sum_ {k ^ {\prime \prime} = 3} ^ {n + 2} \frac {1}{k ^ {\prime \prime}}.
$$

Compte tenu que les indices sont muets, on remplace alors $k ^ { \prime }$ et $k ^ { \prime \prime }$ par k. On obtient ainsi : 

$$
\begin{array}{l} \sum_ {k = 1} ^ {n} \frac {1}{k (k + 1) (k + 2)} = \frac {1}{2} \sum_ {k = 1} ^ {n} \frac {1}{k} - \sum_ {k = 2} ^ {n + 1} \frac {1}{k} + \frac {1}{2} \sum_ {k = 3} ^ {n + 2} \frac {1}{k} \\ = \frac {1}{2} \left(1 + \frac {1}{2} + \sum_ {k = 3} ^ {n} \frac {1}{k}\right) - \left(\frac {1}{2} + \sum_ {k = 3} ^ {n} \frac {1}{k} + \frac {1}{n + 1}\right) + \frac {1}{2} \left(\sum_ {k = 3} ^ {n} \frac {1}{k} + \frac {1}{n + 1} + \frac {1}{n + 2}\right) \\ = \frac {1}{2} \left(1 + \frac {1}{2}\right) - \left(\frac {1}{2} + \frac {1}{n + 1}\right) + \frac {1}{2} \left(\frac {1}{n + 1} + \frac {1}{n + 2}\right). \end{array}
$$

Finalement, 

$$
\sum_ {k = 1} ^ {n} \frac {1}{k (k + 1) (k + 2)} = \frac {1}{4} - \frac {1}{2 (n + 1) (n + 2)}.
$$

2 - On vérifie facilement que l'on a : 

$$
\frac {1}{(X - 1) X} = - \frac {1}{X} + \frac {1}{X - 1}.
$$

Soient n et $p$ deux entiers non nuls . On en déduit : 

$$
\begin{array}{r c l} \sum_ {k = 1} ^ {p} \frac {1}{(n + k - 1) (n + k)} & = & \sum_ {k = 1} ^ {p} \left(- \frac {1}{n + k} + \frac {1}{n + k - 1}\right) \\ & = & - \sum_ {k = 1} ^ {p} \frac {1}{n + k} + \sum_ {k = 1} ^ {p} \frac {1}{n + k - 1}. \end{array}
$$

E n efectuant l e changement d'indice $k ^ { \prime } = k - 1$ dans l a dernière somme, puis en remplaçant l'indice muet $k ^ { \prime }$ par $k ,$ on obtient 

$$
\begin{array}{l} \sum_ {k = 1} ^ {p} \frac {1}{(n + k - 1) (n + k)} = - \sum_ {k = 1} ^ {p} \frac {1}{n + k} + \sum_ {k = 0} ^ {p - 1} \frac {1}{n + k} \\ = - \left(\sum_ {k = 1} ^ {p - 1} \frac {1}{n + k} + \frac {1}{n + p}\right) + \left(\frac {1}{n} + \sum_ {k = 1} ^ {p - 1} \frac {1}{n + k}\right) = \frac {1}{n} - \frac {1}{n + p}. \end{array}
$$

Soit k u n entier compris entre 1 e t p . On a $: n + k - 1 < n + k$ et donc $( n + k - 1 ) ( n + k ) < ( n + k ) ^ { 2 }$ car $n + k > 0$ . Ainsi , 

$$
\sum_ {k = 1} ^ {p} \frac {1}{(n + k) ^ {2}} <   \sum_ {k = 1} ^ {p} \frac {1}{(n + k - 1) (n + k)} = \frac {1}{n} - \frac {1}{n + p}.
$$

QUATRIÈME PARTIE 

