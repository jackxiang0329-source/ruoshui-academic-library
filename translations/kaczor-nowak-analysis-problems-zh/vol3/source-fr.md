## L3M1

## P roblèmes d'analyse III

EXERCICES CORRIGÉS 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/973b0767-346c-45e1-a02b-6be57fa137e1/f99eb6f039104e38f7a2d7bc87f486ec45107c11a322b2f2ed58e9b6056966fb.jpg)


Wieslawa J. Kaczor et Maria T. Nowak Traduction : Eric Kouris 

# PROBLÈMES D’ANALYSE III Intégration

Wieslawa J. Kaczor, Maria T. Nowak Traduction : Eric Kouris 

Collection dirigée par Daniel Guin 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/973b0767-346c-45e1-a02b-6be57fa137e1/b3eb32e8283b3ce2c66baedf5c79b8b97fdf89a8376441407cc1c47330099109.jpg)


17, avenue du Hoggar Parc d’activités de Courtabœuf, BP 112 91944 Les Ulis Cedex A, France 

This work was originally published in English by the American Mathematical Society under the title “Problems in Mathematical Analysis III: Integration”, c 2003 American Mathematical Society. The present translation was created for EDP Sciences under authority of the American Mathematical Society and is published by permission. 

Imprimé en France 

ISBN : 978-2-7598-0087-2 

Tous droits de traduction, d’adaptation et de reproduction par tous procédés réservés pour tous pays. Toute reproduction ou représentation intégrale ou partielle, par quelque procédé que ce soit, des pages publiées dans le présent ouvrage, faite sans l’autorisation de l’éditeur est illicite et constitue une contrefaçon. Seules sont autorisées, d’une part, les reproductions strictement réservées à l’usage privé du copiste et non destinées à une utilisation collective, et d’autre part, les courtes citations justifiées par le caractère scientifique ou d’information de l’œuvre dans laquelle elles sont incorporées (art. L. 122-4, L. 122-5 et L. 335-2 du Code de la propriété intellectuelle). Des photocopies payantes peuvent être réalisées avec l’accord de l’éditeur. S’adresser au : Centre français d’exploitation du droit de copie, 3, rue Hautefeuille, 75006 Paris. Tél. : 01 43 26 95 35. 

c 2008, EDP Sciences, 17, avenue du Hoggar, BP 112, Parc d’activités de Courtabœuf, 91944 Les Ulis Cedex A 

## TABLE DES MATIÈRES

Préface du traducteur
Préface à l'édition anglaise
Notations et terminologie
I L'intégrale de Riemann-Stieltjes 1
Énoncés 1
I.1 Propriétés de l'intégrale de Riemann-Stieltjes 1
I.2 Fonctions à variation bornée 8
I.3 D'autres propriétés de l'intégrale de Riemann-Stieltjes 13
I.4 Intégrales définies 19
I.5 Intégrales impropres 28
I.6 Inégalités portant sur les intégrales 43
I.7 Mesure de Jordan 53
Solutions 59
I.1 Propriétés de l'intégrale de Riemann-Stieltjes 59
I.2 Fonctions à variation bornée 75
I.3 D'autres propriétés de l'intégrale de Riemann-Stieltjes 87
I.4 Intégrales définies 103
I.5 Intégrales impropres 125
I.6 Inégalités portant sur les intégrales 169
I.7 Mesure de Jordan 189
II L'intégrale de Lebesgue 209
Énoncés 209
II.1 Mesure de Lebesgue sur la droite réelle 209
II.2 Fonctions mesurables au sens de Lebesgue 217 

II.3 Intégrale de Lebesgue . 223
II.4 Continuité absolue, dérivation et intégration . 231
II.5 Séries de Fourier . 236
Solutions . 247
II.1 Mesure de Lebesgue sur la droite réelle . 247
II.2 Fonctions mesurables au sens de Lebesgue . 269
II.3 Intégrale de Lebesgue . 282
II.4 Continuité absolue, dérivation et intégration . 297
II.5 Séries de Fourier . 317

Bibliographie 353

Table des renvois 355

Index 359 

# PRÉFACE DU TRADUCTEUR

Ce livre est le troisième et dernier d’une série de trois recueils d’exercices corrigés traitant des bases de l’analyse réelle. Il s’adresse d’abord aux étudiants, principalement ceux des niveaux L3 et M1, mais les étudiants des niveaux L1 et L2 tireront un grand profit de l’étude du premier chapitre et de la dernière section du second chapitre. Il intéressera aussi les candidats aux concours du CAPES et de l’agrégation de mathématiques qui y trouveront autant les théorèmes qu’ils doivent connaître que des exercices pour les illustrer. 

Ce troisième volume traite de l’intégration des fonctions réelles. Le premier chapitre aborde l’intégrale de Riemann et de Riemann-Stieltjes (la dernière section applique ce qui précède aux calculs de volumes, d’aires et de longueurs), le second chapitre s’intéresse à l’intégrale de Lebesgue (la quatrième section porte sur la continuité absolue et la continuité approximative et la dernière section sur les séries Fourier). Chaque section, centrée sur un thème, commence par des exercices relativement simples et se poursuit par des problèmes plus dificiles, certains étant des théorèmes classiques. 

Tous les exercices sont corrigés, le plus souvent en détail, ce qui permettra aux étudiants de ne pas « sécher » sur un exercice dificile. Nous les invitons cependant à chercher par eux-mêmes les exercices avant de regarder les solutions et nous insistons aussi sur le fait que les auteurs ne donnent pas nécessairement toutes les étapes d’un calcul lorsqu’ils considèrent que celui-ci ne pose pas de problèmes techniques. C’est bien sur aux étudiants de prendre le temps de rédiger entièrement leurs solutions. 

Nous avons ajouter en note les noms de certaines propriétés et relations pour inviter les étudiants à engager des recherches par eux-mêmes. L’index à la fin de l’ouvrage permet de facilement retrouver une définition et la table des renvois permet de voir les liens entre les diférents problèmes dans ce volume et dans les deux autres. 

Je tiens à remercier Daniel Guin et Xavier Cottrell pour avoir pris le temps de relire cette traduction et pour les remarques qu’ils m’ont faites afin d’améliorer le style et de corriger les erreurs. Je reste responsable de celles qui subsisteraient. Je souhaite aussi remercier pour sa disponibilité Patrick Fradin, l’auteur du logiciel TeXgraph avec lequel toutes les figures de cet ouvrage et l’illustration de la couverture ont été réalisées. 

É. Kouris 

# PRÉFACE À L’ÉDITION ANGLAISE

Cet ouvrage fait suite aux Problèmes d’Analyse I et II. Il s’intéresse à l’intégrale de Riemann-Stieltjes et à l’intégrale de Lebesgue des fonctions réelles d’une variable réelle. Ce volume est organisé de façon semblable aux deux premiers. Chaque chapitre est divisé en deux parties : les problèmes et leurs solutions. Chaque section commence par un certain nombre de problèmes de dificulté modé- rée, certains étant en fait des théorèmes. Il ne s’agit donc pas d’un recueil typique d’exercices mais plutôt d’un complément à des ouvrages d’analyse pour la licence. Nous espérons que ce livre intéressera les étudiants de licence, les enseignants et les chercheurs en analyse et ses applications. Nous espérons aussi qu’il sera utile aux personnes travaillant seules. 

Le premier chapitre est consacré aux intégrales de Riemann et de Riemann-Stieltjes. La section I.1 traite de l’intégrale de Riemann-Stieltjes par rapport à des fonctions monotones ; la section I.3 étudie l’intégration par rapport à des fonctions à variation bornée. Nous rassemblons à la section I.6 des inégalités plus ou moins connues portant sur les intégrales. On y trouvera entre autres l’inégalité d’Opial et l’inégalité de Stefensen. Ce chapitre se termine par une section intitulée « Mesure de Jordan ». La mesure de Jordan, appelée aussi « contenu » par certains auteurs, n’est pas une mesure dans le sens usuel car elle n’est pas dénombrablement additive. Elle est cependant très liée à l’intégrale de Riemann et nous espérons que cette section donnera à l’étudiant une compréhension plus profonde des idées sous-tendant les calculs. 

Le chapitre II traite de la mesure et de l’intégration de Lebesgue. La section II.3 présente de nombreux problèmes liés aux théorèmes de convergence qui permettent de permuter limite et intégrale. On y considère aussi les espaces $L ^ { p }$ sur des intervalles bornés. $\mathrm { O n }$ discute à la section suivante de la continuité absolue et des relations entre intégration et dérivation. On donne une démonstration du théorème de Banach et Zarecki afirmant qu’une fonction f est absolument continue sur un intervalle borné [a, b] si et seulement si elle est continue, à variation bornée sur [a, b] et transforme les ensembles de mesure nulle en des ensembles de mesure nulle. De plus, on introduit le concept de continuité approximative. On notera ici qu’il existe une analogie entre deux relations : d’une part la relation entre intégrabilité au sens de Riemann et continuité, d’autre part la relation entre intégrabilité au sens de Lebesgue et continuité approximative. Précisément, une fonction bornée sur [a, b] est Riemann-intégrable si et seulement si elle est presque partout continue ; de même, une fonction bornée sur [a, b] est mesurable et donc Lebesgue-intégrable si et seulement si elle est presque partout approximativement continue. La dernière section est consacrée aux séries de Fourier. Étant donné l’existence d’une abondante littérature sur ce sujet, par exemple le livre de A. Zygmund, Trigonometric Series, celui de N.K. Bari, A Treatise on Trigonometric Series et celui de R.E. Edwards, Fourier Series, il a été dificile de choisir quel matériel inclure dans un livre s’adressant principalement à des étudiants de licence. En conséquence, nous nous sommes concentrés sur les coeficients de Fourier de fonctions de diférentes classes et sur les théorèmes élémentaires portant sur la convergence des séries de Fourier. 

Toutes les notations et définitions utilisées dans ce volume sont standards. On peut les trouver dans les ouvrages [28] et [29] qui donnent aussi aux lecteurs les connaissances théoriques sufisantes. Cependant, pour éviter toute ambiguïté et pour que l’ouvrage ne nécessite pas le recours à des références extérieures, nous démarrons presque chaque section par un paragraphe d’introduction présentant les premières définitions et les théorèmes utilisés dans cette section. Nos conventions pour les renvois s’expliquent le mieux par des exemples : I.2.13, I.2.13 (vol. I) et I.2.13 (vol. II) représentent respectivement le numéro du problème dans ce volume, dans le volume I et dans le volume II. On utilise aussi les notations et la terminologie données dans les deux premiers volumes. 

Nous avons emprunté de nombreux problèmes aux sections de problèmes de journaux tels que l’American Mathematical Monthly ou le Mathematics Today (en russe) et de diférents livres de cours et recueils d’exercices ; de tout ceci, seuls les livres sont cités dans la bibliographie. On aimerait ajouter que de nombreux problèmes de la section I.5 proviennent du livre de Fikhtengol’ts ([11]) et que la section I.7 a été influencée par le livre de Rogosinski ([27]). Il allait malheureusement au-delà de nos objectifs de repérer les sources originales et nous présentons nos sincères excuses si nous sommes passés à côté de certaines contributions. 

Nous voudrions, pour finir, remercier plusieurs personnes du département de mathématiques de l’université Maria Curie-Skłodowska auprès desquelles nous sommes redevables. Une mention toute particulière va à Tadeusz Kuczumow et à Witold Rzymowski pour leurs suggestions sur de nombreux problèmes et solutions et à Stanisław Prus pour ses conseils et son soutien sur T X. Notre gratitude va à Richard J. Libera de l’université du Delaware, pour son aide généreuse en anglais et sur la présentation du matériel. Nous sommes très reconnaissants envers Jadwiga Zygmunt de l’université Catholique de Lublin qui a tracé toutes les figures et nous a aidé à les incorporer dans le texte. Nous remercions nos étudiants qui nous ont aidés dans le long et ennuyeux travail de relecture. Des remerciements particuliers vont à Paweł Sobolewski et Przemysław Widelski qui ont lu le manuscrit avec beaucoup de soin et d’attention et ont apporté nombre de suggestions utiles. Sans leur aide, des erreurs, et pas seulement typographiques, seraient passées inaperçues. Nous acceptons cependant l’entière responsabilité pour les erreurs qui subsistent. Nous aimerions aussi saisir cette opportunité pour remercier l’équipe de l’AMS pour sa longue coopération, sa patience et ses encouragements. 

W. J. Kaczor, M. T. Nowak 

# NOTATIONS ET TERMINOLOGIE

R est l’ensemble des nombres réels. 

$\mathbb { R } _ { + }$ est l’ensemble des nombres réels positifs. 

$\overline { { \mathbb { R } } }$ est la droite réelle achevée, autrement dit, $\overline { { \mathbb { R } } } = \mathbb { R } \cup \{ - \infty , + \infty \}$ 

$\mathbb { Q }$ est l’ensemble des nombres rationnels. 

Z est l’ensemble des entiers relatifs. 

N est l’ensemble des entiers naturels. 

$\mathbb { N } ^ { * } = \mathbb { N } \setminus \{ 0 \}$ 

$[ a , b ]$ est l’intervalle fermé d’extrémités a et $b .$ 

$] a , b [$ est l’intervalle ouvert d’extrémités a et b. 

[x] est la partie entière du nombre réel x (on a conservé la notation anglophone). 

Pour $x \in \mathbb { R }$ 

$$
\operatorname{sgn} x = \left\{ \begin{array}{l l} 1 & \text {pour} x > 0, \\ - 1 & \text {pour} x <   0, \\ 0 & \text {pour} x = 0. \end{array} \right.
$$

Pour $n \in \mathbb { N } ^ { * }$ ， 

$n ! = 1 \times 2 \times 3 \times \cdots \times n$ , on pose aussi 0! = 1, 

$$
(2 n)!! = 2 \times 4 \times 6 \times \dots \times (2 n - 2) \times 2 n,
$$

$$
(2 n - 1)!! = 1 \times 3 \times 5 \times \dots \times (2 n - 3) \times (2 n - 1).
$$

Si $\mathbf { A } \subset \mathbb { R }$ est non vide et majoré, sup A est alors le plus petit majorant de A. Si l’ensemble non vide A n’est pas majoré, on pose alors sup $\mathbf { A } = + \infty$ 

Si $\mathbf { A } \subset \mathbb { R }$ est non vide et minoré, inf A est alors le plus grand minorant de A. Si l’ensemble non vide A n’est pas minoré, on pose alors inf $\mathbf { A } = - \infty$ 

Une suite $\{ a _ { n } \}$ est dite croissante (resp. décroissante) si $a _ { n + 1 } \geqslant a _ { n }$ pour tout $n \in \mathbb N$ (resp. $a _ { n + 1 } \leqslant a _ { n }$ pour tout $n \in \mathbb { N } )$ . La classe des suites monotones est formée des suites croissantes et des suites décroissantes. 

Soit $\{ a _ { n } \}$ et $\left\{ b _ { n } \right\}$ deux suites réelles $( b _ { n } \neq 0$ pour tout n). Si le quotient $a _ { n } / b _ { n }$ tend vers 0 (resp. reste borné) lorsque n tend vers + , on écrit alors $a _ { n } = o ( b _ { n } ) { \mathrm { ~ ( r e s p . ~ } } a _ { n } = O ( b _ { n } ) { \mathrm { ) } }$ 

Un réel c est une valeur d’adhérence de la suite $\{ a _ { n } \}$ s’il existe une sous-suite $\{ a _ { n _ { k } } \} \ \mathrm { d e } \ \{ a _ { n } \}$ qui converge vers c. 

Soit S l’ensemble de toutes les valeurs d’adhérence de $\{ a _ { n } \}$ . La limite inférieure, $\operatorname* { l i m } _ { n \to + \infty } { a _ { n } }$ , et la limite supérieure, $\varlimsup _ { n \to + \infty } a _ { n } .$ , sont définies comme suit : 

$$
\varlimsup_ {n \to + \infty} a _ {n} = \left\{ \begin{array}{l l} + \infty & \text {si} \{a _ {n} \} \text {n'est pas majorée}, \\ - \infty & \text {si} \{a _ {n} \} \text {est majorée et S = \varnothing}, \\ \sup \mathbf {S} & \text {si} \{a _ {n} \} \text {est majorée et S\neq\varnothing}, \end{array} \right.
$$

$$
\varliminf_ {n \to + \infty} a _ {n} = \left\{ \begin{array}{l l} - \infty & \text {si} \{a _ {n} \} \text {n'est pas minorée}, \\ + \infty & \text {si} \{a _ {n} \} \text {est minorée et S = \varnothing}, \\ \inf \mathbf {S} & \text {si} \{a _ {n} \} \text {est minorée et S\neq\varnothing}. \end{array} \right.
$$

+8 Un produit infini $\prod _ { n = 0 } ^ { \infty } a _ { n }$ est dit convergent s’il existe un entier $n _ { 0 } \in \mathbb { N }$ tel que $a _ { n } \neq 0$ pour $n \geqslant n _ { 0 }$ et la suite $\left\{ a _ { n _ { 0 } } a _ { n _ { 0 } + 1 } . . . . . a _ { { n _ { 0 } + n } } \right\}$ converge, lorsque n tend vers + , vers une limite $P _ { 0 }$ non nulle. Le nombre $P = a _ { 1 } a _ { 2 } \cdot \cdot \cdot \cdot \cdot a _ { n _ { 0 } - 1 } \cdot P _ { 0 }$ est appelée la valeur du produit infini. 

Si $\mathbf { A } \subset \mathbf { X }$ et si f est une fonction définie sur $\mathbf { X } , f _ { | \mathbf { A } }$ est la restriction de f à A. 

$$
\chi_ {\mathbf {A}} (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in \mathbf {A}, \\ 0 & \text { si } x \in \mathbf {X} \setminus \mathbf {A} \end{array} \right.
$$

est la fonction caractéristique de A. 

$\mathrm { O n }$ note $f _ { n } \underset { \mathbf { A } } { \longrightarrow } f$ pour $\left\{ f _ { n } \right\}$ converge uniformément vers f sur A. 

Si $( \mathbf { X } , d )$ est un espace métrique, $x \in \mathbf { X }$ et A un sous-ensemble non vide de X, alors 

$\mathbf { A } ^ { c } = \mathbf { X } \setminus \mathbf { A }$ est le complémentaire de A dans X, 

$\mathbf { B } _ { \mathbf { X } } ( x , r ) , \overline { { \mathbf { B } } } _ { \mathbf { X } } ( x , r )$ représentent respectivement la boule ouverte et la boule fermée de centre x et de rayon $r ;$ si X est fixé, on omet l’indice et on écrit simplement $\mathbf { B } ( x , r ) , \mathbf { \overline { { B } } } ( x , r )$ 2 

$\overset { \circ } { \mathbf { A } }$ est l’intérieur de A dans l’espace métrique $( \mathbf { X } , d )$ 2 

$\overline { { \mathbf { A } } }$ est l’adhérence de A dans l’espace métrique, 

$\partial \mathbf { A } = \overline { { \mathbf { A } } } \cap \overline { { \mathbf { X } \setminus \mathbf { A } } }$ est la frontière de A, 

$\operatorname { d i a m } ( \mathbf { A } ) = \operatorname* { s u p } { \big \{ } d ( x , y ) : x , y \in \mathbf { A } { \big \} }$ est le diamètre de l’ensemble A, 

$\operatorname { d i s t } ( x , \mathbf { A } ) = \operatorname* { i n f } \left\{ d ( x , y ) : y \in \mathbf { A } \right\}$ est la distance de x à l’ensemble A, 

A est un ensemble de type ${ \mathcal { F } } _ { \sigma }$ si c’est une union dénombrable d’ensembles fermés dans $( \mathbf { X } , d )$ , 

A est un ensemble de type $\mathcal { G } _ { \delta }$ si c’est une intersection dénombrable d’ensembles ouverts dans $( \mathbf { X } , d )$ , 

X est connexe s’il n’existe pas de sous-ensembles ouverts disjoints B et C de X tels que $\mathbf { X } = \mathbf { B } \cup \mathbf { C }$ 

Continuité, dérivabilité. 

7 $\mathcal { C } _ { \mathbf { A } }$ est l’ensemble des fonctions continues sur A. 

$\mathcal { C } _ { ] a , b [ } ^ { n }$ est l’ensemble des fonctions n fois continûment dérivables sur $] a , b [$ 

$\mathcal { C } _ { [ a , b ] } ^ { 1 }$ est l’ensemble des fonctions continûment dérivables sur $[ a , b ]$ , en considérant aux extrémités respectivement la dérivée à droite et la dérivée à gauche. L’ensemble $\mathcal { C } _ { [ a , b ] } ^ { n }$ des fonctions n fois continûment dérivables sur $[ a , b ]$ est défini récursivement. 

$\mathcal { C } _ { | a , b [ } ^ { \infty } \left( \mathrm { r e s p . } \mathcal { C } _ { [ a , b ] } ^ { \infty } \right)$ est l’ensemble des fonctions infiniment dérivables sur $] a , b [$ (resp. [a, b]). 

Si f et g sont des fonctions réelles d’une variable réelle, alors $f ( a ^ { + } )$ et $f ( a ^ { - } )$ représentent respectivement la limite à droite et la limite à gauche de f en a, 

si le quotient $f ( x ) / g ( x )$ tend vers 0 (resp. reste borné) lorsque x tend vers $x _ { 0 }$ on écrit alors $f ( x ) = o \left( g ( x ) \right) { \mathrm { ~ } } ( \mathrm { r e s p . ~ } f ( x ) = O \left( g ( x ) \right) )$ ， 

$f ^ { ( n ) }$ est la dérivée n-ième de $f _ { i }$ 

C $f _ { + } ^ { \prime } ( a )$ et $f _ { - } ^ { \prime } ( a )$ représentent respectivement la dérivée à droite et la dérivée à gauche de $f$ en a. 

# L’INTÉGRALE DE RIEMANN-STIELTJES

Énoncés 

## I.1. Propriétés de l’intégrale de Riemann-Stieltjes

Nous commençons par quelques notations, définitions et théorèmes. Nous entendons par une partition $P$ d’un intervalle fermé $[ a , b ]$ un ensemble fini de points $x _ { 0 } , x _ { 1 } , \ldots , x _ { n }$ tels que 

$$
a = x _ {0} <   x _ {1} <   \dots <   x _ {n} = b.
$$

Le réel $\mu ( P ) = \operatorname* { m a x } \left\{ x _ { i } - x _ { i - 1 } : i = 1 , 2 , \ldots , n \right\}$ est appelé le pas de $P .$ 

Pour une fonction α croissante sur $[ a , b ]$ , on pose 

$$
\Delta \alpha_ {i} = \alpha (x _ {i}) - \alpha (x _ {i - 1}).
$$

Si $f$ est une fonction réelle bornée sur $[ a , b ]$ , on définit les sommes de Darboux supérieure et inférieure par rapport à α et relativement à $P$ respectivement par 

$$
U (P, f, \alpha) = \sum_ {i = 1} ^ {n} M _ {i} \Delta \alpha_ {i}, \qquad L (P, f, \alpha) = \sum_ {i = 1} ^ {n} m _ {i} \Delta \alpha_ {i},
$$

où 

$$
M _ {i} = \sup _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x), \quad m _ {i} = \inf _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x).
$$

On pose aussi 

$$
\overline {{\int_ {a} ^ {b}}} f d \alpha = \inf U (P, f, \alpha), \quad \overline {{\int_ {a} ^ {b}}} f d \alpha = \sup L (P, f, \alpha),
$$

les bornes inférieures et supérieures étant prises sur l’ensemble des partitions P de $[ a , b ]$ et on appelle ces quantités les intégrales de Riemann-Stieltjes respectivement supérieure et inférieure. Si les intégrales de Riemann-Stieltjes supérieure et inférieure sont égales, on note leur valeur commune $\textstyle \int _ { a } ^ { b } f$ dα que l’on appelle l’intégrale de Riemann-Stieltjes par rapport à α sur $[ a , b ]$ . On dit dans ce cas que f est intégrable par rapport à α au sens de Riemann (ou Riemann-intégrable par rapport $\grave { \textmd a } \alpha )$ et on écrit $f \in \mathcal { R } ( \alpha )$ . Dans le cas particulier où $\alpha ( x ) = x$ , on obtient l’intégrale de Riemann. Dans ce cas, la somme de Darboux supérieure (resp. inférieure) correspondant à une partition $P$ et l’intégrale de Riemann supérieure (resp. inférieure) sont notées respectivement $U ( P , f )$ (resp. $L ( P , f ) )$ et ${ \overline { { \int _ { a } ^ { b } } } } f d x \ ( { \mathrm { r e s p . } } \ \underline { { \int _ { a } ^ { b } } } f d x )$ . L’intégrale de Riemann de f sur $[ a , b ]$ est notée $\textstyle \int _ { a } ^ { b } f d x$ 

De plus, on choisit, pour chaque partition P de $[ a , b ]$ , des points $t _ { 1 } , t _ { 2 } , \ldots , t _ { n }$ tels que ${ x } _ { i - 1 } \leqslant t _ { i } \leqslant x _ { i } \ ( i = 1 , 2 , \ldots , n )$ et on considère la somme 

$$
S (P, f, \alpha) = \sum_ {i = 1} ^ {n} f (t _ {i}) \Delta \alpha_ {i}.
$$

On écrit 

$$
\lim _ {\mu (P) \to 0} S (P, f, \alpha) = A
$$

si, pour tout $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\mu ( P ) < \delta$ implique $| S ( P , f , \alpha ) - A | <$ $\varepsilon$ pour tous les choix admissibles de $t _ { i }$ . Dans le cas où $\alpha ( x ) = x$ , on pose 

$$
S (P, f) = \sum_ {i = 1} ^ {n} f (t _ {i}) (x _ {i} - x _ {i - 1}).
$$

Dans toute cette section, on supposera toujours f bornée et α croissante sur $[ a , b ]$ . On utilisera souvent les théorèmes suivants (voir, par exemple, [29]) dans les solutions des problèmes. 

Théorème 1. $f \in \mathcal { R } ( \alpha )$ sur $[ a , b ]$ si et seulement si, pour tout $\varepsilon > 0$ , il existe une partition P telle que 

$$
U (P, f, \alpha) - L (P, f, \alpha) <   \varepsilon .
$$

Si f est continue sur $[ a , b ]$ , alors $f \in \mathcal { R } ( \alpha )$ sur $[ a , b ]$ . 

I.1.1. On suppose que α est croissante sur $[ a , b ] , a \leqslant c \leqslant b .$ , α est continue en $^ { c , }$ $f ( c ) = 1$ et $f ( x ) = 0$ pour $x \neq c$ . Prouver que $f \in { \mathcal { R } } ( \alpha )$ et $\textstyle \int _ { a } ^ { b } f d \alpha = 0$ 

I.1.2. On suppose que f est continue sur $[ a , b ] , a < c < b , \alpha ( x ) = 0$ si $x \in [ a , c [$ et $\alpha ( x ) = 1 \mathrm { s i } x \in [ c , b ]$ . Prouver que $\textstyle \int _ { a } ^ { b } f d \alpha = f ( c )$ 

I.1.3. Soit $0 < a < b$ et 

$$
f (x) = \left\{ \begin{array}{l l} x & \text { si } x \in [ a, b ] \cap \mathbb {Q}, \\ 0 & \text { si } x \in [ a, b ] \setminus \mathbb {Q}. \end{array} \right.
$$

Trouver les intégrales de Riemann supérieure et inférieure de f sur $[ a , b ]$ 

I.1.4. Soit $a > 0$ et 

$$
f (x) = \left\{ \begin{array}{l l} x & \text { si } x \in [ - a, a ] \cap \mathbb {Q}, \\ 0 & \text { si } x \in [ - a, a ] \setminus \mathbb {Q}. \end{array} \right.
$$

Trouver les intégrales de Riemann supérieure et inférieure de f sur $[ - a , a ]$ 

I.1.5. Prouver que la fonction dite de Riemann, 

$$
f (x) = \left\{ \begin{array}{l l} 0 & \text { si   } x \text {   est   irrationnel   ou   } x = 0, \\ \frac {1}{q} & \text { si   } x = \frac {p}{q},   p \in \mathbb {Z},   q \in \mathbb {N} ^ {*} \text {   et   } \\ & p \text {   et   } q \text {   premiers   entre   eux }, \end{array} \right.
$$

est Riemann-intégrable sur tout intervalle $[ a , b ]$ 

I.1.6. On note $f \colon [ 0 , 1 ] \longrightarrow \mathbb { R }$ la fonction définie par 

$$
f (x) = \left\{ \begin{array}{l l} 1 & \text { si } x = \frac {1}{n}, n \in \mathbb {N} ^ {*}, \\ 0 & \text { sinon }. \end{array} \right.
$$

Prouver que $\begin{array} { r } { \int _ { 0 } ^ { 1 } f ( x ) d x = 0 . } \end{array}$ 

I.1.7. Prouver que f : [0 , 1]  R définie par 

$$
f (x) = \left\{ \begin{array}{l l} 0 & \text { si } x = 0, \\ \frac {1}{x} - \left[ \frac {1}{x} \right] & \text { sinon } \end{array} \right.
$$

est Riemann-intégrable sur [0, 1]. 

I.1.8. On définit 

$$
f (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in [ - 1, 0 ], \\ 1 & \text {si} x \in ] 0, 1 ] \end{array} \right. \quad \text {et} \quad \alpha (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in [ - 1, 0 [, \\ 1 & \text {si} x \in [ 0, 1 ]. \end{array} \right.
$$

Prouver que $f \in \mathcal { R } ( \alpha )$ bien que lim $S ( P , f , \alpha )$ n’existe pas. μ(P) 0 

I.1.9. Prouver que si f et α ont un point commun de discontinuité dans $[ a , b ]$ 2 alors $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha )$ n’existe pas. 

I.1.10. Prouver que si $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha )$ existe, alors $f \in { \mathcal { R } } ( \alpha )$ sur $[ a , b ]$ et 

$$
\lim _ {\mu (P) \to 0} S (P, f, \alpha) = \int_ {a} ^ {b} f d \alpha .
$$

Prouver aussi que cette égalité est vérifiée pour toute fonction f continue sur $[ a , b ]$ 

I.1.11. Prouver que si f est bornée et α est continue sur $[ a , b ]$ , alors $f \in \mathcal { R } ( \alpha )$ si et seulement si $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha )$ existe. 

I.1.12. Soit 

$$
\alpha (x) = \left\{ \begin{array}{l l} c & \text { si } a \leqslant x <   x ^ {*}, \\ d & \text { si } x ^ {*} <   x \leqslant b, \end{array} \right.
$$

où $c < d$ et $c \leqslant \alpha ( x ^ { * } ) \leqslant d .$ . Montrer que si la fonction $f ,$ bornée sur $[ a , b ]$ , est telle qu’au moins une des fonctions $f$ ou α est continue à gauche en $x ^ { * }$ et l’autre continue à droite en $x ^ { * }$ , alors $f \in { \mathcal { R } } ( \alpha )$ et 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (x ^ {*}) (d - c).
$$

I.1.13. On suppose que f est continue sur $[ a , b ]$ et que α est une fonction en escalier , autrement dit qu’elle est constante sur les sous-intervalles $] a , c _ { 1 } [ , \exists c _ { 1 } , c _ { 2 } [ ,$ $\ldots , \rfloor c _ { m } , b [ $ , où $a < c _ { 1 } < c _ { 2 } < \dots < c _ { m } < b$ . Prouver que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (a) (\alpha (a ^ {+}) - \alpha (a)) + \sum_ {k = 1} ^ {m} f (c _ {k}) (\alpha (c _ {k} ^ {+}) - \alpha (c _ {k} ^ {-})) + f (b) (\alpha (b) - \alpha (b ^ {-})).
$$

I.1.14. En utilisant les intégrales de Riemann de fonctions choisies de façon appropriée, trouver les limites suivantes : 

$$
\text {(a)} \lim _ {n \rightarrow + \infty} \left(\frac {1}{n + 1} + \frac {1}{n + 2} + \dots + \frac {1}{3 n}\right),
$$

$$
\text {(b)} \lim _ {n \rightarrow + \infty} n ^ {2} \left(\frac {1}{n ^ {3} + 1 ^ {3}} + \frac {1}{n ^ {3} + 2 ^ {3}} + \dots + \frac {1}{n ^ {3} + n ^ {3}}\right),
$$

$$
\text {(c)} \lim _ {n \rightarrow + \infty} \left(\frac {1 ^ {k} + 2 ^ {k} + \cdots + n ^ {k}}{n ^ {k + 1}}\right), \quad k \geqslant 0,
$$

$$
\text {(d)} \lim _ {n \rightarrow + \infty} \frac {1}{n} \sqrt [ n ]{(n + 1) (n + 2) \dots (n + n)},
$$

$$
\text {(e)} \lim _ {n \rightarrow + \infty} \left(\sin \frac {n}{n ^ {2} + 1 ^ {2}} + \sin \frac {n}{n ^ {2} + 2 ^ {2}} + \dots + \sin \frac {n}{n ^ {2} + n ^ {2}}\right),
$$

$$
\text {(f)} \lim _ {n \rightarrow + \infty} \left(\frac {2 ^ {1 / n}}{n + 1} + \frac {2 ^ {2 / n}}{n + \frac {1}{2}} + \dots + \frac {2 ^ {n / n}}{n + \frac {1}{n}}\right),
$$

(g) $\operatorname* { l i m } _ { n  + \infty } \sqrt [ n ] { f ( { \textstyle { \frac { 1 } { n } } } ) f ( { \frac { 2 } { n } } ) \ldots f ( { \frac { n } { n } } ) }$ , où f est une fonction continue strictement positive sur [0 , 1]. 

## I.1.15. Prouver que la limite

$$
\lim _ {n \to + \infty} \left(\frac {\sin \frac {\pi}{n + 1}}{1} + \frac {\sin \frac {2 \pi}{n + 1}}{2} + \dots + \frac {\sin \frac {n \pi}{n + 1}}{n}\right)
$$

est strictement positive. 

I.1.16. Prouver que si f est continûment dérivable sur $[ 0 , 1 ]$ , alors 

$$
\lim _ {n \rightarrow + \infty} n \left(\frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {i}{n}\right) - \int_ {0} ^ {1} f (x) d x\right) = \frac {f (1) - f (0)}{2}.
$$

En utilisant ce résultat, calculer 

$$
\lim _ {n \rightarrow + \infty} n \left(\frac {1 ^ {k} + 2 ^ {k} + \cdots + n ^ {k}}{n ^ {k + 1}} - \frac {1}{k + 1}\right), \quad k \geqslant 0.
$$

I.1.17. Pour $k \geqslant 0$ , calculer 

$$
\lim _ {n \rightarrow + \infty} \left(\frac {1 ^ {k} + 3 ^ {k} + \cdots + (2 n - 1) ^ {k}}{n ^ {k + 1}}\right).
$$

I.1.18. Soit $f$ une fonction deux fois dérivable sur [0 , 1] telle que $f ^ { \prime \prime }$ soit bornée et Riemann-intégrable. Prouver que 

$$
\lim _ {n \rightarrow + \infty} n ^ {2} \left(\int_ {0} ^ {1} f (x) d x - \frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {2 i - 1}{2 n}\right)\right) = \frac {f ^ {\prime} (1) - f ^ {\prime} (0)}{2 4}.
$$

I.1.19. Pour $n \in \mathbb { N } ^ { * }$ , on définit 

$$
U _ {n} = \frac {1}{n + 1} + \frac {1}{n + 2} + \dots + \frac {1}{2 n}
$$

et 

$$
V _ {n} = \frac {2}{2 n + 1} + \frac {2}{2 n + 3} + \dots + \frac {2}{4 n - 1}.
$$

Démontrer que 

$$
\lim _ {n \to + \infty} U _ {n} = \lim _ {n \to + \infty} V _ {n} = \ln 2.
$$

De plus, en utilisant les résultats énoncés en I.1.16 et I.1.18, prouver que 

$$
\lim _ {n \to + \infty} n (\ln 2 - U _ {n}) = \frac {1}{4} \quad \text { et } \quad \lim _ {n \to + \infty} n ^ {2} (V _ {n} - \ln 2) = \frac {1}{3 2}.
$$

I.1.20. Prouver que si $f$ est Riemann-intégrable sur $[ a , b ]$ , on peut alors changer la valeur prise par $f$ en un nombre fini de points sans afecter ni l’intégrabilité de $f _ { i }$ ni la valeur de son intégrale. 

I.1.21. Prouver que $f \in \mathcal { R } ( \alpha )$ si f est monotone et si α est continue sur $[ a , b ]$ 

I.1.22. Prouver que si $f \in \mathcal { R } ( \alpha )$ et si α n’est continue ni à gauche ni à droite en un point de $[ a , b ]$ , alors $f$ est continue en ce point. 

I.1.23. Soit $f$ une fonction Riemann-intégrable et α une fonction continue sur $[ a , b ]$ . Si α est dérivable sur $[ a , b ]$ excepté en un nombre fini de points et si $\alpha ^ { \prime }$ est Riemann-intégrable, alors $f \in { \mathcal { R } } ( \alpha )$ et 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = \int_ {a} ^ {b} f (x) \alpha^ {\prime} (x) d x.
$$

I.1.24. Soit $f$ une fonction Riemann-intégrable et α une fonction continue sur $[ a , b ]$ , excepté en un nombre fini de points. Si α est dérivable excepté en un nombre fini de points et si $\alpha ^ { \prime }$ est Riemann-intégrable, alors $f \in { \mathcal { R } } ( \alpha )$ et 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x)   d \alpha (x) = \int_ {a} ^ {b} f (x) \alpha^ {\prime} (x)   d x + f (a) \left(\alpha (a ^ {+}) - \alpha (a)\right) \\ \qquad + \sum_ {k = 1} ^ {m} f (c _ {k}) \left(\alpha (c _ {k} ^ {+}) - \alpha (c _ {k} ^ {-})\right) + f (b) \left(\alpha (b) - \alpha (b ^ {-})\right), \end{array}
$$

où les ${ c _ { k } } \left( { k = 1 , 2 , \dots , m } \right)$ sont les points de discontinuité de α dans $] a , b [$ 

I.1.25. Calculer $\textstyle \int _ { - 2 } ^ { 2 } x ^ { 2 } d \alpha ( x ) d x$ , où 

$$
\alpha (x) = \left\{ \begin{array}{l l} x + 2 & \text { si } - 2 \leqslant x \leqslant - 1, \\ 2 & \text { si } - 1 <   x <   0, \\ x ^ {2} + 3 & \text { si } 0 \leqslant x \leqslant 2. \end{array} \right.
$$

I.1.26. Démontrer la première formule de la moyenne. Si $f$ est une fonction continue et si α est une fonction croissante sur $[ a , b ]$ , il existe alors $c \in [ a , b ]$ tel que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (c) (\alpha (b) - \alpha (a)).
$$

I.1.27. Montrer que si $f$ est une fonction continue et α une fonction strictement croissante sur $[ a , b ]$ , on peut alors choisir $c \in ] a , b [$ de sorte que l’égalité dans la première formule de la moyenne (énoncée précédemment) soit vérifiée. 

I.1.28. 

(a) Soit $f$ une fonction continue sur $[ 0 , 1 ]$ . Pour a et $b$ strictement positifs, déterminer la limite 

$$
\lim _ {\varepsilon \to 0 ^ {+}} \int_ {a \varepsilon} ^ {b \varepsilon} \frac {f (x)}{x} d x.
$$

(b) Calculer 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} \frac {x ^ {n}}{1 + x} d x.
$$

I.1.29. Soit $f$ une fonction continue et α une fonction strictement croissante sur $[ a , b ]$ , on pose 

$$
F (x) = \int_ {a} ^ {x} f (t) d \alpha (t).
$$

Prouver que, pour $x \in [ a , b ]$ , on a 

$$
\lim _ {h \to 0} \frac {F (x + h) - F (x)}{\alpha (x + h) - \alpha (x)} = f (x).
$$

I.1.30. On suppose que $f$ est continue sur $[ a , b ]$ , que α est continue et strictement croissante sur cet intervalle et que la limite 

$$
\lim _ {h \rightarrow 0} \frac {f (x + h) - f (x)}{\alpha (x + h) - \alpha (x)} = \frac {d f}{d \alpha} (x)
$$

existe et est continue sur $[ a , b ]$ . Prouver que 

$$
\int_ {a} ^ {b} \frac {d f}{d \alpha} (x) d \alpha (x) = f (b) - f (a).
$$

## I.2. Fonctions à variation bornée

On rappelle que la variation totale $V ( f ; a , b )$ de la fonction f sur $[ a , b ]$ est 

$$
V (f; a, b) = \sup \left\{\sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) | \right\},
$$

la borne supérieure étant prise sur toutes les partitions $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ de $[ a , b ]$ . Si $V ( f ; a , b ) < + \infty$ , f est dite à variation bornée sur $[ a , b ]$ . On définit aussi 

$$
v _ {f} (x) = V (f; a, x), \quad a \leqslant x \leqslant b.
$$

Clairement, $v _ { f } ( a ) = 0$ et $v _ { f }$ est croissante sur $[ a , b ]$ . Le théorème suivant dit qu’une fonction à variation bornée peut être vue comme la diférence de deux fonctions monotones. 

Si f est à variation bornée sur $[ a , b ]$ , alors 

$$
f (x) - f (a) = p (x) - q (x),
$$

où 

$$
p (x) = \frac {1}{2} \left(v _ {f} (x) + f (x) - f (a)\right) e t q (x) = \frac {1}{2} \left(v _ {f} (x) - f (x) + f (a)\right)
$$

sont des fonctions croissantes sur $[ a , b ]$ 

Les fonctions $p$ et $q$ sont appelées respectivement les fonctions de variation positive et négative de $f$ 

I.2.1. Montrer que la fonction définie par 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \cos \frac {\pi}{x ^ {2}} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est dérivable sur [0 , 1] mais n’est pas à variation bornée. 

I.2.2. Prouver que si f est à dérivée bornée sur $[ a , b ]$ , alors f est à variation bornée. 

## I.2.3. Prouver que la fonction

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \cos \frac {\pi}{x} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est à variation bornée sur [0 , 1]. 

## I.2.4. Démontrer que

$$
V (f; a, b) = f (b) - f (a)
$$

si et seulement si f est croissante sur $[ a , b ]$ 

I.2.5. Pour $\alpha \in \mathbb { R }$ et $\beta > 0$ , on définit 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {\alpha} \cos \frac {\pi}{x ^ {\beta}} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0. \end{array} \right.
$$

Prouver que f est à variation bornée si et seulement si $\alpha > \beta$ 

I.2.6. Prouver que f est bornée sur $[ a , b ]$ si f est à variation bornée sur $[ a , b ]$ 

I.2.7. Si f et g sont à variation bornée sur $[ a , b ]$ , il en est alors de même de leur produit fg. De plus, si $\operatorname* { i n f } _ { x \in [ a , b ] } \left| f ( x ) \right| > 0$ , alors $\textstyle { \frac { g } { f } }$ est aussi à variation bornée. 

I.2.8. La composée de deux fonctions à variation bornée est-elle aussi à variation bornée ? 

I.2.9. Si f vérifie une condition de Lipschitz et si g est à variation bornée, alors la composée f  g est à variation bornée. 

I.2.10. Prouver que si f est à variation bornée sur $[ a , b ]$ , il en est de même de $| f | ^ { p } , 1 \leqslant p < + \infty$ 

I.2.11. Prouver que si f est continue sur $[ a , b ]$ et si $| f |$ est à variation bornée sur $[ a , b ]$ alors f l’est aussi. Justifier aussi que la continuité est une hypothèse essentielle. 

I.2.12. Si f et g sont à variation bornée sur $[ a , b ]$ , il en est alors de même de $h ( x ) = \operatorname* { m a x } \left\{ f ( x ) , g ( x ) \right\}$ 

I.2.13. On dit que $f \colon \mathbf { A } \longrightarrow \mathbb { R } , \mathbf { A } \subset \mathbb { R }$ , vérifie une condition de Hölder (aussi appelée condition de Lipschitz d’ordre α) sur A s’il existe des constantes strictement positives M et α telles que 

$$
\left| f (x) - f \left(x ^ {\prime}\right) \right| \leqslant M \left| x - x ^ {\prime} \right| ^ {\alpha} \quad \text { pour } \quad x, x ^ {\prime} \in \mathbf {A}.
$$

(a) Prouver que la fonction 

$$
f (x) = \left\{ \begin{array}{l l} \frac {1}{\ln (1 / x)} & \text { si } x \in ] 0, \frac {1}{2} ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est à variation bornée sur $[ 0 , \textstyle { \frac { 1 } { 2 } } ]$ mais ne vérifie pas de condition de Hölder. 

(b) On pose $x _ { n } = \sum _ { k = n } ^ { + \infty } { \frac { 1 } { k \ln ^ { 2 } k } } , n = 2 , 3 , . .$ . Soit f la fonction continue sur $[ 0 , x _ { 2 } ]$ définie par 

$$
f (0) = f (x _ {n}) = 0, \quad f \left(\frac {x _ {n} + x _ {n + 1}}{2}\right) = \frac {1}{n}, \quad n = 2, 3, \dots
$$

et f est afine sur $\textstyle \left\lceil x _ { n + 1 } , { \frac { x _ { n } + x _ { n + 1 } } { 2 } } \right\rceil$ et $\left\lceil { \frac { x _ { n } + x _ { n + 1 } } { 2 } } , x _ { n } \right\rceil$ . Prouver que f vérifie une condition de Hölder pour tout $0 < \bar { \alpha } < 1$ et que f n’est pas à variation bornée sur $[ 0 , x _ { 2 } ]$ 

I.2.14. Soit $f \colon [ a , + \infty [ \longrightarrow { \mathbb R }$ une fonction à variation bornée sur tout intervalle $[ a , b ] , b > a$ . On pose 

$$
V (f; a, + \infty) = \lim _ {b \to + \infty} V (f; a, b).
$$

Prouver que si $V ( f ; a , + \infty ) < + \infty$ , alors la limite $\operatorname* { l i m } _ { x \to + \infty } { f ( x ) }$ existe et est finie. L’implication réciproque est-elle vérifiée ? 

## I.2.15. On considère la somme

$$
V (f, P) = \sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) |
$$

pour une fonction f définie sur $[ a , b ]$ et une partition $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ de $[ a , b ]$ . Prouver que si f est continue sur $[ a , b ]$ , alors 

$$
\lim _ {\mu (P) \to 0} V (f, P) = V (f; a, b),
$$

autrement dit, pour tout $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\mu ( P ) < \delta$ implique 

$$
V (f; a, b) - V (f, P) <   \varepsilon .
$$

## I.2.16. On considère la somme

$$
W (f, P) = \sum_ {i = 1} ^ {n} (M _ {i} - m _ {i})
$$

pour une fonction f définie sur $[ a , b ]$ et une partition $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ de $[ a , b ]$ , où on pose 

$$
M _ {i} = \sup _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x), \quad m _ {i} = \inf _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x).
$$

En utilisant le résultat du problème précédent, prouver que si f est continue sur $[ a , b ]$ , alors 

$$
\lim _ {\mu (P) \to 0} W (f, P) = V (f; a, b).
$$

I.2.17. Soit f une fonction à variation bornée sur $[ a , b ] , p$ et q respectivement les fonctions de variation positive et négative comme définies au théorème 1. Soit $p _ { 1 }$ et $q _ { 1 }$ des fonctions croissantes sur $[ a , b ]$ telles que $f = p _ { 1 } - q _ { 1 }$ . Prouver que si $a \leqslant x \leqslant y \leqslant b$ , alors 

$$
p (x) - p (y) \leqslant p _ {1} (x) - p _ {1} (y) \quad \text { et } \quad q (x) - q (y) \leqslant q _ {1} (x) - q _ {1} (y).
$$

En conclure que $V ( p ; a , b ) \leqslant V ( p _ { 1 } ; a , b ) \mathrm { ~ e t ~ } V ( q ; a , b ) \leqslant V ( q _ { 1 } ; a , b ) .$ 

I.2.18. Soit f une fonction à variation bornée sur $[ a , b ]$ telle que $f ( x ) \geqslant m > 0$ pour tout $x \in [ a , b ]$ . Prouver qu’il existe deux fonctions croissantes g et h telles que 

$$
f (x) = \frac {g (x)}{h (x)} \quad \text { pour } \quad x \in [ a, b ].
$$

I.2.19. Calculer les fonctions de variation positive et négative de 

(a) $f ( x ) = x ^ { 3 } - | x | , x \in [ - 1 , 1 ] ,$ 

(b) $f ( x ) = \cos x , \quad x \in [ 0 , 2 \pi ] ,$ 

(c) $f ( x ) = x - [ x ] , x \in [ 0 , 3 ] .$ 

I.2.20. Soit f une fonction à variation bornée sur $[ a , b ]$ . Montrer que si $f$ est continue à droite (resp. gauche) en $x _ { 0 }$ , alors $v _ { f }$ est aussi continue à droite (resp. gauche) en $x _ { 0 }$ 

I.2.21. Prouver que l’ensemble des points de discontinuité d’une fonction $f { \mathrm { ~ \textdot ~ { ~ a ~ } ~ } }$ variation bornée sur $[ a , b ]$ est au plus dénombrable. De plus, si $\{ x _ { n } \}$ est la suite des points de discontinuité de $f _ { i }$ , alors la fonction $g ( x ) = f ( x ) - s ( x )$ , où $s ( a ) = 0$ et 

$$
s (x) = f \left(a ^ {+}\right) - f (a) + \sum_ {x _ {n} <   x} \left(f \left(x _ {n} ^ {+}\right) - f \left(x _ {n} ^ {-}\right)\right) + f (x) - f \left(x ^ {-}\right)
$$

pour $a < x \leqslant b$ , est continue sur $[ a , b ]$ . (La fonction s est appelée la fonction de saut de $f . )$ 

I.2.22. Soit f une fonction à variation bornée sur $[ a , b ]$ . On pose 

$$
g (a) = 0 \quad \text { et } \quad g (x) = \frac {1}{x - a} \int_ {a} ^ {x} f (t)   d t \quad \text { pour   tout   } x \in ] a, b ].
$$

Prouver que g est à variation bornée sur $[ a , b ]$ 

I.2.23. Montrer que si f vérifie une condition de Lipschitz sur $[ a , b ]$ , alors $v _ { f }$ vérifie aussi une condition de Lipschitz, avec la même constante de Lipschitz. 

I.2.24. Démontrer que si f est à variation bornée sur $[ a , b ]$ et vérifie la propriété des valeurs intermédiaires, elle est alors continue. En déduire que si $f ^ { \prime }$ est $\mathrm { \AA }$ variation bornée sur $[ a , b ]$ , elle est alors continue sur $[ a , b ]$ 

I.2.25. Montrer que si f est continûment dérivable sur $[ a , b ]$ , alors 

$$
v _ {f} (x) = \int_ {a} ^ {x} | f ^ {\prime} (t) | d t.
$$

I.2.26. Prouver que si f est continue et α est croissante sur $[ a , b ]$ , alors la fonction 

$$
F (x) = \int_ {a} ^ {x} f (t) d \alpha (t), \quad x \in [ a, b ],
$$

est à variation bornée sur $[ a , b ]$ 

I.2.27. Si $f ( x ) = \operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x )$ pour tout $x \in [ a , b ]$ , alors 

$$
V (f; a, b) \leqslant \varliminf_ {n \to + \infty} V (f _ {n}; a, b).
$$

I.2.28. Soit $\sum _ { n = 1 } ^ { + \infty } a _ { n } \operatorname { e t } \sum _ { n = 1 } ^ { + \infty } b _ { n }$ des séries absolument convergentes et $\{ x _ { n } \} _ { n \in \mathbb { N } ^ { * } }$ une suite de points distincts de ]0 , 1[. Démontrer que la fonction f définie par 

$$
f (0) = 0, \quad f (x) = \sum_ {x _ {n} \leqslant x} a _ {n} + \sum_ {x _ {n} <   x} b _ {n} \quad \text { pour   tout } x \in ] 0, 1 ]
$$

est continue pour tout $x \neq x _ { n } \ ( n \in \mathbb { N } ^ { * } )$ et 

$$
f (x _ {n}) - f (x _ {n} ^ {-}) = a _ {n}, \quad f (x _ {n} ^ {+}) - f (x _ {n}) = b _ {n}.
$$

Montrer aussi que 

$$
V (f; 0, 1) = \sum_ {n = 1} ^ {+ \infty} \left(| a _ {n} | + | b _ {n} |\right).
$$

## I.3. D’autres propriétés de l’intégrale de Riemann-Stieltjes

On considère dans cette section des intégrales de Riemann-Stieltjes par rapport à des fonctions à variation bornée. Si α est une fonction à variation bornée sur $[ a , b ]$ et si $\alpha = p - q$ , où p et q sont des fonctions croissantes, alors 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = \int_ {a} ^ {b} f (x) d p (x) - \int_ {a} ^ {b} f (x) d q (x),
$$

pour autant que $f \in \mathcal { R } ( p )$ et $f \in \mathcal { R } ( q )$ (voir la définition à la section I.1). Cette définition est indépendante de la décomposition de la fonction α en la diférence de deux fonctions croissantes. 

Si les fonctions f et α sont à variation bornée sur $[ a , b ]$ et si l’une d’elles est continue, alors 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (b) \alpha (b) - f (a) \alpha (a) - \int_ {a} ^ {b} \alpha (x) d f (x).
$$

La formule précédente est appelée la formule d’intégration par parties. 

On suppose que les fonctions f et $\varphi$ sont continues sur $[ a , b ]$ et que $\varphi$ est strictement croissante sur $[ a , b ]$ Si ψ est la fonction réciproque de $\varphi _ { \cdot }$ , alors 4 (1) 

$$
\int_ {a} ^ {b} f (x) d x = \int_ {\varphi (a)} ^ {\varphi (b)} f (\psi (y)) d \psi (y).
$$

La formule du théorème 2 est appelée la formule de changement de variable. 

On suppose soit que f est continue et α est à variation bornée sur $[ a , b ]$ , soit que f et α sont à variation bornée sur $[ a , b ]$ et $\alpha$ est continue. On a alors ab ab 

$$
\left| \int_ {a} ^ {b} f (x) d \alpha (x) \right| \leqslant \int_ {a} ^ {b} | f (x) | d v _ {\alpha} (x),
$$

où $v _ { \alpha } ( x )$  représente la variation de α sur $[ a , x ] , a \leqslant x \leqslant b$ 

I.3.1. Calculer $\textstyle \int _ { - 1 } ^ { 2 } x d \alpha ( x )$ , où 

$$
\alpha (x) = \left\{ \begin{array}{l l} 0 & \text {si x = -1}, \\ 1 & \text {si -1 <   x <   2}, \\ - 1 & \text {si 2\leqslant x\leqslant 3}. \end{array} \right.
$$

I.3.2. Soit $f$ une fonction à variation bornée sur $[ 0 , 2 \pi ]$ telle que $f ( 0 ) = f ( 2 \pi )$ Prouver que chacune des intégrales 

$$
\int_ {0} ^ {2 \pi} f (x) \cos n x d x \quad \text { et } \quad \int_ {0} ^ {2 \pi} f (x) \sin n x d x
$$

est inférieure en valeur absolue à $\textstyle { \frac { V ( f ; 0 , 2 \pi ) } { n } }$ 

I.3.3. Soit f et g des fonctions continues sur $[ a , b ]$ et α une fonction à variation bornée. On pose 

$$
\beta (x) = \int_ {a} ^ {x} f (x) d \alpha (x), \quad a \leqslant x \leqslant b.
$$

Prouver que 

$$
\int_ {a} ^ {b} g (x) d \beta (x) = \int_ {a} ^ {b} g (x) f (x) d \alpha (x).
$$

I.3.4. Soit $\{ x _ { n } \}$ une suite de points distincts de ]0 , 1[ et $\left\{ c _ { n } \right\}$ une suite telle que $c _ { n } > 0$ et $\sum _ { n = 1 } ^ { + \infty } c _ { n } < + \infty$ . On définit 

$$
\alpha (x) = \sum_ {n = 1} ^ {+ \infty} c _ {n} \rho (x - x _ {n}),
$$

où la fonction $\rho$ est donnée par 

$$
\rho (x) = \left\{ \begin{array}{l l} 0 & \text { si } x <   0, \\ 1 & \text { si } x \geqslant 0. \end{array} \right.
$$

Prouver que si f est continue sur [0 , 1], alors 

$$
\int_ {0} ^ {1} f d \alpha = \sum_ {n = 1} ^ {+ \infty} c _ {n} f (x _ {n}).
$$

I.3.5. Soit α une fonction continue à variation bornée sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = 0
$$

pour toute fonction $f$ continue sur $[ a , b ]$ . Prouver que α est constante sur $[ a , b ]$ 

I.3.6. Soit α une fonction croissante sur $[ 0 , \pi ]$ telle que 

$$
\int_ {0} ^ {\pi} \sin x d \alpha (x) = \alpha (\pi) - \alpha (0).
$$

Prouver que 

$$
\alpha (x) = \left\{ \begin{array}{l l} \alpha (0) & \text { si } x \in \left[ 0, \frac {\pi}{2} \right[, \\ \alpha (\pi) & \text { si } x \in \left] \frac {\pi}{2}, \pi \right]. \end{array} \right.
$$

I.3.7. Trouver une fonction α croissante sur $[ 0 , 1 ]$ telle que 

$$
\int_ {0} ^ {1} f (x) d \alpha (x) = \frac {f (0) + f (1)}{2}
$$

pour toute fonction f continue sur [0 , 1]. 

I.3.8. Trouver une fonction f continue sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = \alpha (b) - \alpha (a)
$$

pour toute fonction α croissante sur $[ a , b ]$ 

I.3.9. Soit α une fonction à variation bornée sur $[ a , b ]$ et $\{ f _ { n } \}$ une suite de fonctions Riemann-Stieltjes-intégrables par rapport à α sur $[ a , b ]$ . Montrer que si $\left\{ f _ { n } \right\}$ converge uniformément sur $[ a , b ]$ vers $f ,$ alors $f$ est Riemann-Stieltjesintégrable et 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = \lim _ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x) d \alpha (x).
$$

I.3.10. Calculer 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} n x \left(1 - x ^ {2}\right) ^ {n} d x.
$$

I.3.11. Soit α une fonction à variation bornée sur $[ 0 , 1 ]$ . Déterminer 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} x ^ {n} d \alpha (x).
$$

I.3.12. Soit $\left\{ \alpha _ { n } \right\}$ une suite de fonctions dont les variations totales sont uniformément bornées sur $[ a , b ]$ , autrement dit, il existe $M > 0$ tel que $V ( \alpha _ { n } ; a , b ) \leqslant M$ pour tout n. Montrer que si $\left\{ \alpha _ { n } \right\}$ converge simplement vers α sur $[ a , b ]$ , on a alors, pour toute fonction $f$ continue sur $[ a , b ]$ , 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) d \alpha_ {n} (x) = \int_ {a} ^ {b} f (x) d \alpha (x).
$$

I.3.13. Soit $\left\{ \alpha _ { n } \right\}$ une suite de fonctions dont les variations totales sont uniformément bornées sur $[ a , b ]$ et telle que $\left\{ \alpha _ { n } \right\}$ converge simplement vers α sur $[ a , b ]$ Soit $\left\{ f _ { n } \right\}$ une suite de fonctions continues uniformément convergente vers $f$ sur $[ a , b ]$ . Prouver que 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x) d \alpha_ {n} (x) = \int_ {a} ^ {b} f (x) d \alpha (x).
$$
I.3.14. Démontrer le théorème de sélection de Helly. Soit $\left\{ \alpha _ { n } \right\}$ une suite de fonctions définies sur $[ a , b ]$ telles que $| \alpha _ { n } ( a ) | \leqslant M$ et $V ( \alpha _ { n } ; a , b ) \leqslant M$ pour tout $n \in \mathbb N$ . La suite $\left\{ \alpha _ { n } \right\}$ contient alors une sous-suite $\left\{ \alpha _ { n _ { k } } \right\}$ convergente vers une fonction α à variation bornée sur $[ a , b ]$ et on a, pour toute fonction f continue sur $[ a , b ]$ 2 

$$
\lim _ {k \to + \infty} \int_ {a} ^ {b} f (x) d \alpha_ {n _ {k}} (x) = \int_ {a} ^ {b} f (x) d \alpha (x).
$$

I.3.15. Prouver le théorème suivant dû à Helly qui généralise le résultat de I.3.12. Soit f une fonction continue et α une fonction à variation bornée sur $[ a , b ]$ . Si la suite $\left\{ \alpha _ { n } \right\}$ de fonctions à variation uniformément bornée converge vers α sur un ensemble A dense dans $[ a , b ]$ tel que a, $b \in { \mathbf { A } }$ , alors 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) d \alpha_ {n} (x) = \int_ {a} ^ {b} f (x) d \alpha (x).
$$

I.3.16. Démontrer la seconde formule de la moyenne. Si f est une fonction monotone et si α une fonction continue et à variation bornée sur $[ a , b ]$ , il existe alors un point $c \in [ a , b ]$ tel que 

$$
\begin{array}{c} \int_ {a} ^ {b} f (x)   d \alpha (x) = f (a) \int_ {a} ^ {c} d \alpha (x) + f (b) \int_ {c} ^ {b} d \alpha (x) \\ = f (a)   (\alpha (c) - \alpha (a)) + f (b)   (\alpha (b) - \alpha (c))  . \end{array}
$$

I.3.17. Montrer les formes de Bonnet suivantes de la seconde formule de la moyenne. 

(a) Si f est une fonction croissante strictement positive sur $[ a , b ]$ et si α est une fonction continue à variation bornée sur $[ a , b ]$ , il existe alors un point $c \in [ a , b ]$ tel que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (b) \int_ {c} ^ {b} d \alpha (x) = f (b) (\alpha (b) - \alpha (c)).
$$

(b) Si f est une fonction décroissante strictement positive sur $[ a , b ]$ et si α est une fonction continue à variation bornée sur $[ a , b ]$ , il existe alors un point $c \in [ a , b ]$ tel que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (a) \int_ {a} ^ {c} d \alpha (x) = f (a) (\alpha (c) - \alpha (a)).
$$

I.3.18. Déterminer, pour $0 < a < b$ 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} \frac {\sin (n x)}{x} d x.
$$

I.3.19. Pour $x > 0$ , montrer que 

(a) si $\textstyle F ( x ) = \int _ { x } ^ { x + 1 }$ sin t<sup>2</sup> dt, alors $\begin{array} { r } { | F ( x ) | \leqslant \frac { 1 } { x } } \end{array}$ 2 

(b) si $\textstyle F ( x ) = \int _ { x } ^ { x + 1 }$ sin e<sup>t</sup> dt, alors $\textstyle | F ( x ) | \leqslant { \frac { 2 } { e ^ { x } } }$ 

I.3.20. Prouver que si les fonctions $f , \alpha _ { 1 } , \alpha _ { 2 }$ sont continues et $\mathrm { { \dot { a } } }$ variation bornée sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (x) d (\alpha_ {1} (x) \alpha_ {2} (x)) = \int_ {a} ^ {b} f (x) \alpha_ {1} (x) d \alpha_ {2} (x) + \int_ {a} ^ {b} f (x) \alpha_ {2} (x) d \alpha_ {1} (x).
$$

I.3.21. Montrer que si $f$ est continue et à variation bornée sur $[ a , b ]$ , on a alors, pour tout entier $n$ strictement positif, 

$$
\begin{array}{c} \int_ {a} ^ {b} f (x) d \left((f (x)) ^ {n}\right) = n \int_ {a} ^ {b} (f (x)) ^ {n} d f (x) \\ = \frac {n}{n + 1} \left((f (b)) ^ {n + 1} - (f (a)) ^ {n + 1}\right). \end{array}
$$

I.3.22. Soit $f$ une fonction continue sur $[ 0 , 1 ]$ . Déterminer les limites suivantes 

(a) 

$$
\lim _ {n \to + \infty} \left(n \int_ {0} ^ {1} x ^ {n} f (x) d x\right),\tag{b}
$$

$$
\lim _ {n \to + \infty} \left(n \int_ {0} ^ {1} e ^ {- n x} f (x) d x\right),\tag{c}
$$

$$
\lim _ {n \to + \infty} \frac {\int_ {0} ^ {1} x ^ {n} f (x) d x}{\int_ {0} ^ {1} x ^ {n} e ^ {x ^ {2}} d x},\tag{d}
$$

$$
\lim _ {n \to + \infty} \left(\sqrt {n} \int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x) d x\right),\tag{e}
$$

$$
\lim _ {n \to + \infty} \frac {\int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x) d x}{\int_ {0} ^ {1} e ^ {x ^ {2}} \sin^ {2 n} (2 \pi x) d x}.
$$

(d) 

I.3.23. Démontrer le théorème de convergence monotone pour l’intégrale de $R i e \mathrm { - }$ mann. Si $\left\{ f _ { n } \right\}$ est une suite décroissante de fonctions Riemann-intégrables sur $[ a , b ]$ convergente sur $[ a , b ]$ vers une fonction Riemann-intégrable $f _ { i }$ , alors 

$$
\lim _ {n \rightarrow + \infty} \int_ {a} ^ {b} f _ {n} (x) d x = \int_ {a} ^ {b} f (x) d x.
$$

I.3.24. Prouver le théorème de convergence monotone pour l’intégrale inférieure de Riemann. Si $\left\{ f _ { n } \right\}$ est une suite décroissante de fonctions à variation bornée sur $[ a , b ]$ et si $\operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x ) = 0$ pour tout $x \in [ a , b ]$ , alors 

$$
\lim _ {n \to + \infty} \underline {{\int_ {a} ^ {b}}} f _ {n} (x)   d x = 0.
$$

I.3.25. Prouver le théorème d’Arzelà. Si $\left\{ f _ { n } \right\}$ est une suite de fonctions Riemann-intégrables sur $[ a , b ]$ convergente sur $[ a , b ]$ vers une fonction Riemannintégrable $f$ et $\mathrm { s } \mathrm { i } 1$ existe une constante $M > 0$ telle que $| f _ { n } ( x ) | \leqslant M$ pour tout $x \in [ a , b ]$ et pour tout $n \in \mathbb { N }$ , alors 

$$
\lim _ {n \rightarrow + \infty} \int_ {a} ^ {b} f _ {n} (x) d x = \int_ {a} ^ {b} f (x) d x.
$$

I.3.26. Prouver le lemme de Fatou pour l’intégrale de Riemann. Si $\{ f _ { n } \}$ est une suite de fonctions positives Riemann-intégrables sur $[ a , b ]$ convergente sur [a , b] vers une fonction Riemann-intégrable $f ,$ , alors 

$$
\int_ {a} ^ {b} f (x) d x \leqslant \varliminf_ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x) d x.
$$

## I.4. Intégrales définies

I.4.1. Calculer, pour $n \in \mathbb { N } ^ { * }$ , 

$$
\int_ {0} ^ {4} \frac {| x - 1 |}{| x - 2 | + | x - 3 |} d x,
$$

$$
\int_ {0} ^ {\frac {\pi}{2}} \sin^ {n} x d x, \quad \int_ {0} ^ {\frac {\pi}{2}} \cos^ {n} x d x,
$$

$$
\int_ {\frac {1}{e}} ^ {e} | \ln x | d x,
$$

$$
\int_ {0} ^ {\pi} \frac {x \sin x}{1 + \cos^ {2} x} d x,
$$

(e) 

$$
\int_ {0} ^ {\frac {\pi}{4}} \tan^ {2 n} x d x,\tag{f}
$$

$$
\int_ {0} ^ {\frac {\pi}{4}} \frac {\sin x}{\sin x + \cos x} d x,\tag{g}
$$

$$
\int_ {0} ^ {\frac {\pi}{2}} \frac {\sin^ {n} x}{\sin^ {n} x + \cos^ {n} x} d x.
$$

## I.4.2. Pour $n \in \mathbb { N } ^ { * }$ , utiliser l’intégrale $\textstyle { \int _ { 0 } ^ { 1 } { \bigl ( } 1 - x ^ { 2 } { \bigr ) } ^ { n } }$ dx pour calculer

$$
\frac {1}{1} \binom {n} {0} - \frac {1}{3} \binom {n} {1} + \frac {1}{5} \binom {n} {2} - \dots + (- 1) ^ {n} \frac {1}{2 n + 1} \binom {n} {n}.
$$

I.4.3. Soit une fonction $f$ admettant une primitive sur un intervalle I, autrement dit, il existe une fonction dérivable F telle que $F ^ { \prime } ( x ) = f ( x )$ pour tout $x \in \mathbf { I }$ Prouver que si $f$ admet une limite à gauche ou à droite en $x _ { 0 } \in \mathbf { I }$ et que cette limite est égale ${ \dot { \mathrm { ~ a ~ } } } a ,$ alors $f ( x _ { 0 } ) = a$ 

## I.4.4. On note f la fonction définie par

$$
f (x) = \left\{ \begin{array}{l l} \sin \frac {1}{x} & \text {si} x \neq 0, \\ c & \text {si} x = 0, \end{array} \right.
$$

où $c \in [ - 1 , 1 ]$ . Pour quelles valeurs de c la fonction $f$ admet-elle une primitive ? 

I.4.5. On pose $\textstyle x _ { n } = { \frac { 1 } { \sqrt { n } } }$ pour $n \in \mathbb { N } ^ { * }$ . Construire une fonction f continue sur ]0 , 1] telle que $f \geqslant 0$ sur $[ x _ { 2 k } , x _ { 2 k - 1 } ] , f \leqslant 0$ sur $[ x _ { 2 k + 1 } , x _ { 2 k } ]$ et 

$$
F (x _ {2 k - 1}) - F (x _ {2 k}) = F (x _ {2 k + 1}) - F (x _ {2 k}) = \frac {1}{k},
$$

où $F$ est une primitive de f. On prolonge la fonction $f \mathrm { ~ \ i ~ } [ 0 \mathrm { , 1 } ]$ en posant $f ( 0 ) = 0$ Montrer que f admet une primitive sur [0 , 1] alors que $| f |$ n’en admet pas. 

## I.4.6. Soit f une fonction continue sur [0 , 1]. Prouver que

$$
\int_ {0} ^ {\pi} x f (\sin x) d x = \frac {\pi}{2} \int_ {0} ^ {\pi} f (\sin x) d x.
$$

En utilisant cette égalité, calculer 

$$
\int_ {0} ^ {\pi} \frac {x \sin^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x, \quad n \in \mathbb {N} ^ {*}.
$$

I.4.7. Soit f une fonction continue sur $[ - a , a ] , a > 0$ . Démontrer que 

(a) 

$$
\int_ {- a} ^ {a} f (x) d x = 2 \int_ {0} ^ {a} f (x) d x \mathrm{si} f \mathrm{estpaire},
$$

(b) 

$$
\int_ {- a} ^ {a} f (x) d x = 0 \mathrm{si} f \mathrm{estimpaire}.
$$

I.4.8. Soit $f \colon  { \mathbb { R } } \longrightarrow  { \mathbb { R } }$ une fonction continue et périodique de période $T > 0$ Prouver que, pour tout réel a, 

$$
\int_ {a} ^ {a + T} f (x) d x = \int_ {0} ^ {T} f (x) d x.
$$

I.4.9. Soit $f \colon  { \mathbb { R } } \longrightarrow  { \mathbb { R } }$ une fonction continue et périodique de période $T > 0$ Prouver que, pour tout $a < b$ 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f (n x) d x = \frac {b - a}{T} \int_ {0} ^ {T} f (x) d x.
$$

I.4.10. Soit $f \in \mathcal { C } _ { [ - 1 , 1 ] }$ . Déterminer les limites suivantes : 

(a) $\begin{array} { r } { \underset { n  + \infty } { \operatorname* { l i m } } \frac { 1 } { n } \int _ { 0 } ^ { n } f ( \sin x ) d x , } \end{array}$ 

(b) $\operatorname* { l i m } _ { n \to + \infty } { \frac { 1 } { n } } \int _ { 0 } ^ { n } f \left( \left| \sin x \right| \right) d x ,$ 

(c) $\begin{array} { r } { \underset { n  + \infty } { \operatorname* { l i m } } \int _ { 0 } ^ { 1 } x f ( \sin ( 2 \pi n x ) ) d x . } \end{array}$ 

I.4.11. Pour $f \in \mathcal { C } _ { [ a , b ] }$ , déterminer les limites suivantes : 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) \cos (n x) d x, \lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) \sin (n x) d x,
$$

(b) $\operatorname* { l i m } _ { n \to + \infty } \int _ { a } ^ { b } f ( x ) \sin ^ { 2 } ( n x ) d x .$ 

I.4.12. Soit $f \in \mathcal { C } _ { [ 0 , + \infty [ } ,$ . On pose 

$$
a _ {n} = \int_ {0} ^ {1} f (n + x) d x \quad \text {   pour   } \quad n \in \mathbb {N}.
$$

On suppose aussi que $\operatorname* { l i m } _ { n \to + \infty } a _ { n } = a$ . Déterminer la limite $\operatorname* { l i m } _ { n \to + \infty } \int _ { 0 } ^ { 1 } f ( n x ) d x$ 

I.4.13. Calculer, pour une fonction f strictement positive et continue sur $[ 0 , 1 ]$ 2 

$$
\int_ {0} ^ {1} \frac {f (x)}{f (x) + f (1 - x)} d x.
$$

I.4.14. Prouver que si $f$ est continue et paire sur $[ - a , a ] , a > 0$ , alors 

$$
\int_ {- a} ^ {a} \frac {f (x)}{1 + e ^ {x}} d x = \int_ {0} ^ {a} f (x) d x.
$$

I.4.15. Prouver que si $f$ est positive et continue sur $[ a , b ]$ et que 

$$
\int_ {a} ^ {b} f (x) d x = 0,
$$

alors $f$ est identiquement nulle sur $[ a , b ]$ 

I.4.16. Prouver que si $f$ est continue sur $[ a , b ]$ et que 

$$
\int_ {\alpha} ^ {\beta} f (x) d x = 0
$$

pour tout $\alpha , \beta , a \leqslant \alpha < \beta \leqslant b$ , alors $f$ est identiquement nulle sur $[ a , b ]$ 

I.4.17. Soit f une fonction continue sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} f (x) g (x) d x = 0
$$

pour toute fonction $g$ continue sur $[ a , b ]$ . Prouver que $f$ est identiquement nulle sur $[ a , b ]$ 

I.4.18. Soit $f$ une fonction continue sur $[ a , b ]$ . On suppose que 

$$
\int_ {a} ^ {b} f (x) g (x) d x = 0
$$

pour toute fonction g continue sur $[ a , b ]$ telle que $\begin{array} { r } { g ( a ) = g ( b ) = 0 } \end{array}$ . Prouver que $f$ est identiquement nulle sur $[ a , b ]$ 

I.4.19. Soit f une fonction continue sur R. Démontrer que 

(a) si $\textstyle \int _ { - x } ^ { x } f ( t ) d t = 0$ pour tout $x \in \mathbb { R }$ , f est alors une fonction impaire, 

(b) si $\textstyle \int _ { - x } ^ { x } f ( t ) d t = 2 \int _ { 0 } ^ { x } f ( t )$ dt pour tout $x \in \mathbb { R }$ , f est alors une fonction paire, 

(c) étant donné $T > 0$ , si $\textstyle \int _ { x } ^ { x + T } f ( t ) d t = \int _ { 0 } ^ { T } f ( t )$ dt pour tout $x \in \mathbb { R }$ , f est alors périodique de période $T > 0$ 

I.4.20. Calculer 

(a) 

$$
\lim _ {n \to + \infty} \left(n ^ {4} \int_ {n} ^ {n + 1} \frac {x d x}{x ^ {5} + 1}\right),\tag{b}
$$

$$
\lim _ {n \to + \infty} \left(n ^ {3} \int_ {n} ^ {2 n} \frac {x d x}{x ^ {5} + 1}\right),\tag{c}
$$

$$
\lim _ {n \to + \infty} \int_ {1} ^ {2} \ln \left(x + \frac {x ^ {5}}{n}\right) d x,\tag{d}
$$

$$
\lim _ {n \to + \infty} \left(\frac {1}{3 \pi} \int_ {\pi} ^ {2 \pi} \frac {x d x}{\mathrm{Arctan} (n x)}\right) ^ {n}.
$$

I.4.21. Déterminer les limites suivantes : 

(a) 

$$
\lim _ {R \to + \infty} \int_ {0} ^ {\pi / 2} e ^ {- R \sin t} d t,\tag{b}
$$

$$
\lim _ {n \to + \infty} \int_ {0} ^ {\pi} \sqrt [ n ]{x} \sin x d x,\tag{c}
$$

$$
\lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x.
$$

I.4.22. Déterminer, pour une fonction f continue sur [0 , 1], 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} f (x ^ {n}) d x.
$$

I.4.23. Prouver que si f est Riemann-intégrable sur $[ a , b ]$ , il existe $\theta \in [ a , b ]$ tel que 

$$
\int_ {a} ^ {\theta} f (t) d t = \int_ {\theta} ^ {b} f (t) d t.
$$

I.4.24. Soit f une fonction continue sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} f (x) d x = 0.
$$

Prouver qu’il existe $\theta \in ] a , b [$ tel que 

$$
\int_ {a} ^ {\theta} f (x) d x = f (\theta).
$$

I.4.25. Soit $f \in \mathcal { C } _ { [ a , b ] } , a > 0$ , telle que 

$$
\int_ {a} ^ {b} f (x) d x = 0.
$$

Prouver qu’il existe $\theta \in ] a , b [$ tel que 

$$
\int_ {a} ^ {\theta} f (x) d x = \theta f (\theta).
$$

I.4.26. Soit $f , g \in \mathcal { C } _ { [ a , b ] }$ . Prouver qu’il existe $\theta \in ] a , b [$ tel que 

$$
g (\theta) \int_ {a} ^ {b} f (x) d x = f (\theta) \int_ {a} ^ {b} g (x) d x.
$$

I.4.27. Soit $f , g \in \mathcal { C } _ { [ a , b ] }$ . Prouver qu’il existe $\theta \in ] a , b [$ tel que 

$$
g (\theta) \int_ {a} ^ {\theta} f (x) d x = f (\theta) \int_ {\theta} ^ {b} g (x) d x.
$$

I.4.28. Soit f et g des fonctions strictement positives et continues sur $[ a , b ]$ Prouver qu’il existe $\theta \in ] a , b [$ tel que 

$$
\frac {f (\theta)}{\int_ {a} ^ {\theta} f (x) d x} - \frac {g (\theta)}{\int_ {\theta} ^ {b} g (x) d x} = 1.
$$

I.4.29. Soit f une fonction strictement positive et continue sur $[ 0 , 1 ]$ . Prouver que, pour tout $n \in \mathbb { N } ^ { * }$ , il existe $\theta ( n )$ tel que 

$$
\frac {1}{n} \int_ {0} ^ {1} f (x) d x = \int_ {0} ^ {\theta (n)} f (x) d x + \int_ {1 - \theta (n)} ^ {1} f (x) d x.
$$

Déterminer la limite $\operatorname* { l i m } _ { n \to + \infty } ( n \theta ( n ) )$ 

I.4.30. Soit $f \in \mathcal { C } _ { [ 0 , 1 ] } ^ { 1 }$ . Prouver qu’il existe $\theta \in ] 0 , 1 [$ tel que 

$$
\int_ {0} ^ {1} f (x) d x = f (0) + \frac {1}{2} f ^ {\prime} (\theta).
$$

I.4.31. Soit $f \in \mathcal { C } _ { [ 0 , 1 ] } ^ { 2 }$ . Prouver qu’il existe $\theta \in ] 0 , 1 [$ tel que 

$$
\int_ {0} ^ {1} f (x) d x = f (0) + \frac {1}{2} f ^ {\prime} (\theta) + \frac {1}{6} f ^ {\prime \prime} (\theta).
$$

I.4.32. Soit $f \in \mathcal { C } _ { [ 0 , 1 ] } ^ { 1 }$ telle que $f ^ { \prime } ( 0 ) \neq 0$ . Pour $x \in ] 0 , 1 ]$ , soit $\theta ( x )$ tel que 

$$
\int_ {0} ^ {x} f (t) d t = f (\theta (x)) x.
$$

Déterminer la limite 

$$
\lim _ {x \to 0 ^ {+}} \frac {\theta (x)}{x}.
$$

I.4.33. Soit $f$ une fonction continue, positive et strictement croissante sur $[ a , b ]$ Pour $p > 0$ , on note $\theta ( p )$ l’unique réel tel que 

$$
(f (\theta (p))) ^ {p} = \frac {1}{b - a} \int_ {a} ^ {b} (f (x)) ^ {p} d x.
$$

Déterminer $\operatorname* { l i m } _ { p \to + \infty } \theta ( p )$ 

I.4.34. Soit f une fonction continue sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} x ^ {n} f (x) d x = 0
$$

pour tout $n \in \mathbb { N }$ . Prouver que f est identiquement nulle sur $[ a , b ]$ 

I.4.35. Soit $f$ une fonction continue sur $[ a , b ]$ telle que 

$$
\int_ {a} ^ {b} x ^ {n} f (x) d x = 0
$$

pour $n = 0 , 1 , \ldots , N$ . Prouver que f possède au moins $N + 1$ zéros dans $[ a , b ]$ 

I.4.36. Soit $f \in \mathcal { C } _ { [ - a , a ] } , a > 0$ . Montrer que 

(a) si 

$$
\int_ {- a} ^ {a} x ^ {2 n} f (x) d x = 0 \quad \text { pour   tout } n \in \mathbb {N},
$$

$f$ est alors impaire sur $[ - a , a ]$ 2 

(b) si 

$$
\int_ {- a} ^ {a} x ^ {2 n + 1} f (x) d x = 0 \quad \text { pour   tout } n \in \mathbb {N},
$$

f est alors paire sur $[ - a , a ]$ 

I.4.37. Soit f une fonction continue sur R. Déterminer 

$$
\lim _ {h \to 0} \frac {1}{h} \int_ {a} ^ {b} \left(f (x + h) - f (x)\right) d x.
$$

I.4.38. Soit $f$ une fonction continue sur $\mathbb { R }$ et a < $a < b$ , on pose 

$$
g (x) = \int_ {a} ^ {b} f (x + t) d t.
$$

Déterminer la dérivée de $g .$ 

I.4.39. Déterminer les limites suivantes : 

(a) 

$$
\lim _ {x \rightarrow + \infty} \frac {1}{\sqrt {x}} \int_ {1} ^ {x} \ln \left(1 + \frac {1}{\sqrt {t}}\right) d t,\tag{b}
$$

$$
\lim _ {x \to 0} x \int_ {x} ^ {1} \frac {\cos t}{t ^ {2}} d t,\tag{c}
$$

$$
\lim _ {x \to 0 ^ {+}} \frac {\int_ {0} ^ {x ^ {2}} \sin \sqrt {t} d t}{x ^ {3}},\tag{d}
$$

$$
\lim _ {x \to + \infty} \left(\frac {1}{x ^ {a}} \int_ {0} ^ {x} \ln \frac {P (t)}{Q (t)} d t\right),
$$

où $a > 1$ et $P$ et $Q$ sont des polynômes strictement positifs sur $\mathbb { R } _ { + }$ 

I.4.40. Déterminer les limites suivantes : 

(a) 

$$
\lim _ {x \to + \infty} \left(\frac {1}{\ln x} \int_ {0} ^ {x} \frac {1}{\sqrt [ 5 ]{1 + t ^ {5}}} d t\right),\tag{b}
$$

$$
\lim _ {x \to 0} \left(\frac {1}{x} \int_ {0} ^ {x} (1 + \sin t) ^ {\frac {1}{t}} d t\right),\tag{c}
$$

$$
\lim _ {x \to 0 ^ {+}} \left(\frac {1}{x ^ {2}} \int_ {0} ^ {x} t ^ {1 + t} d t\right),\tag{d}
$$

$$
\lim _ {x \to + \infty} \left(\int_ {0} ^ {x} e ^ {t ^ {2}} d t\right) ^ {1 / x ^ {2}}.
$$

I.4.41. Prouver que si f est continue sur $[ 0 , 1 ]$ , alors 

$$
\lim _ {p \rightarrow + \infty} \left(\int_ {0} ^ {1} | f (x) | ^ {p} d x\right) ^ {1 / p} = \max _ {x \in [ 0, 1 ]} | f (x) |.
$$

I.4.42. On suppose que la fonction à valeurs réelles $f ( x , y )$ est continue sur le rectangle $\mathbf { R } = [ a , b ] \times [ c , d ]$ . Prouver que 

$$
I (y) = \int_ {a} ^ {b} f (x, y) d x
$$

est continue sur $[ c , d ]$ 

I.4.43. On suppose que la fonction à valeurs réelles $f ( x , y )$ définie sur le rectangle $\mathbf { R } = [ a , b ] \times [ c , d ]$ est Riemann-intégrable sur $[ a , b ]$ pour tout $y \in [ c , d ]$ et que la dérivée partielle $\frac { \partial f } { \partial y }$ est continue sur R. Démontrer que 

$$
{\frac {d}{d y}} \int_ {a} ^ {b} f (x, y) d x = \int_ {a} ^ {b} {\frac {\partial f}{\partial y}} (x, y) d x.
$$

I.4.44. Soit $f$ une fonction continue et strictement positive sur $[ 0 , 1 ]$ . Déterminer 

$$
\lim _ {p \to 0} \left(\int_ {0} ^ {1} (f (x)) ^ {p} d x\right) ^ {1 / p}.
$$

I.4.45. Soit $f$ une fonction continue et strictement positive sur $[ 0 , 1 ]$ . Déterminer 

$$
\lim _ {p \rightarrow - \infty} \left(\int_ {0} ^ {1} (f (x)) ^ {p} d x\right) ^ {1 / p}.
$$

## I.4.46. Démontrer que pour tout entier N strictement positif, l’équation

$$
\int_ {0} ^ {x} e ^ {- t} \left(1 + \frac {t}{1 !} + \frac {t ^ {2}}{2 !} + \dots + \frac {t ^ {2 N}}{(2 N) !}\right) d t = N
$$

admet une solution dans l’intervalle ]N , 2N[. 

I.4.47. Soit P un polynôme de degré n tel que 

$$
\int_ {0} ^ {1} x ^ {k} P (x) d x = 0 \quad \mathrm{pour} \quad k = 1, 2, \ldots , n.
$$

Montrer que 

$$
\int_ {0} ^ {1} (P (x)) ^ {2} d x = (n + 1) ^ {2} \left(\int_ {0} ^ {1} P (x) d x\right) ^ {2}.
$$

I.4.48. Prouver que si f est continue sur $\mathbf { R } = [ a , b ] \times [ c , d ]$ , alors 

$$
\int_ {c} ^ {d} \left(\int_ {a} ^ {b} f (x, y) d x\right) d y = \int_ {a} ^ {b} \left(\int_ {c} ^ {d} f (x, y) d y\right) d x.
$$

I.4.49. Prouver que, pour $0 < a < b$ 

$$
\int_ {0} ^ {1} \frac {x ^ {b} - x ^ {a}}{\ln x} d x = \ln \frac {1 + b}{1 + a}.
$$

## I.5. Intégrales impropres

On suppose que la fonction f est définie sur $[ a , + \infty [$ et qu’elle est Riemannintégrable sur tout intervalle borné $[ a , b ] , b > a$ . On définit 

$$
\int_ {a} ^ {+ \infty} f (x) d x = \lim _ {b \to + \infty} \int_ {a} ^ {b} f (x) d x,
$$

pour autant que cette limite existe et est finie. On dit, dans ce cas, que l’inté- grale impropre (celle se trouvant dans le premier membre de l’égalité) converge et sinon, on dit qu’elle diverge. On définit l’intégrale impropre $\textstyle \int _ { - \infty } ^ { a } f ( x )$ dx de la même façon et on définit l’intégrale $\textstyle \int _ { - \infty } ^ { + \infty } f ( x )$ dx par 

$$
\int_ {- \infty} ^ {+ \infty} f (x) d x = \int_ {- \infty} ^ {a} f (x) d x + \int_ {a} ^ {+ \infty} f (x) d x,
$$

pour autant que les deux intégrales impropres dans le second membre convergent. Cette définition ne dépend pas du choix de a. 

Pour une fonction f définie sur $[ a , b [$ et Riemann-intégrable sur tout sousintervalle fermé de $[ a , b [$ , on définit l’intégrale impropre $\textstyle \int _ { a } ^ { b } f ( x )$ dx par 

$$
\int_ {a} ^ {b} f (x) d x = \lim _ {\eta \rightarrow 0 ^ {+}} \int_ {a} ^ {b - \eta} f (x) d x,
$$

pour autant que la limite est finie. Si $f$ est définie sur $] a , b ]$ et Riemannintégrable sur tout sous-intervalle fermé de $] a , b ]$ l’intégrale impropre $\textstyle \int _ { a } ^ { b } f ( x )$ dx est définie de la même façon. 

## I.5.1. Pour $n \in \mathbb { N } ^ { * }$ et a strictement positif, calculer

(a) $\int _ { 0 } ^ { 2 \pi } { \frac { d x } { \sin ^ { 4 } x + \cos ^ { 4 } x } } ,$ 

(c) $\int _ { 0 } ^ { 1 } x ^ { n } \left( 1 - x \right) ^ { \alpha } d x , \alpha > - 1 ,$ 

(b) $\int _ { 0 } ^ { \pi / 2 } \ln ( \sin x ) d x ,$ 

(d) $\int _ { 0 } ^ { 1 } { ( - \ln x ) ^ { n } d x } ,$ 

(e) $\int _ { 0 } ^ { n } { \frac { 1 - \left( 1 - { \frac { x } { n } } \right) ^ { n } } { x } } d x ,$ 

(f) $\int _ { 0 } ^ { 1 } x ^ { n } \ln ^ { n } x d x ,$ 

(g) $\int _ { 0 } ^ { + \infty } { \frac { d x } { ( 1 + x ^ { 2 } ) ^ { n } } } ,$ 

(h) $\int _ { 1 } ^ { + \infty } { \frac { d x } { x ^ { 2 } { \sqrt { x ^ { 2 } - 1 } } } } ,$ 

(i) $\int _ { 0 } ^ { + \infty } { \frac { \ln x } { x ^ { 2 } + a ^ { 2 } } } d x ,$ 

(j) $\int _ { 0 } ^ { + \infty } { \frac { \ln x } { \left( x ^ { 2 } + a ^ { 2 } \right) ^ { 2 } } } d x ,$ 

(k) $\int _ { 0 } ^ { \pi } \ln ( 1 + \cos x ) d x ,$ 

(l) $\int _ { 0 } ^ { + \infty } \ln \left( x + { \frac { 1 } { x } } \right) { \frac { d x } { 1 + x ^ { 2 } } } .$ 

## I.5.2. Pour $0 < \alpha < 1$ , on définit

$$
f _ {\alpha} (x) = \left[ \frac {\alpha}{x} \right] - \alpha \left[ \frac {1}{x} \right], \quad 0 <   x <   1.
$$

Prouver que 

$$
\int_ {0} ^ {1} f _ {\alpha} (x) d x = \alpha \ln \alpha .
$$

(a) 

I.5.3. Soit f une fonction monotone sur l’intervalle ]0 , 1[ telle que l’intégrale impropre $\textstyle \int _ { 0 } ^ { 1 } f ( x )$ dx existe. Prouver que 

$$
\lim _ {n \to + \infty} \frac {f \left(\frac {1}{n}\right) + f \left(\frac {2}{n}\right) + \cdots + f \left(\frac {n - 1}{n}\right)}{n} = \int_ {0} ^ {1} f (x) d x.
$$

I.5.4. Soit f une fonction monotone sur l’intervalle ]0 , 1[ telle qu’une des limites $\operatorname* { l i m } _ { x \to 0 ^ { + } } f ( x ) { \mathrm { ~ o u ~ } } \operatorname* { l i m } _ { x \to 1 ^ { - } } f ( x )$ existe. Prouver que l’intégrale impropre $\textstyle \int _ { 0 } ^ { 1 } f ( x )$ dx existe 

$$
\lim _ {n \to + \infty} \frac {f \left(\frac {1}{n}\right) + f \left(\frac {2}{n}\right) + \cdots + f \left(\frac {n - 1}{n}\right)}{n}
$$

existe et est finie. 

I.5.5. Montrer sur un exemple qu’on ne peut omettre l’hypothèse qu’une des limites en $0 ^ { + }$ ou en 1− est finie dans le problème précédent. 

## I.5.6. En utilisant le résultat de I.5.3, déterminer

(a) $\operatorname* { l i m } _ { n \to + \infty } { \frac { \sqrt [ n ] { n ! } } { n } } ,$ 

$$
\mathrm{(b)} \lim _ {n \to + \infty} \sqrt [ n ]{\sin {\frac {\pi}{2 n}} \sin {\frac {2 \pi}{2 n}} \dots \sin {\frac {(n - 1) \pi}{2 n}}},
$$

$$
\text {(c)} \lim _ {n \rightarrow + \infty} \left(\frac {1}{n} \sum_ {k = 1} ^ {n} (\ln k) ^ {2} - \left(\frac {1}{n} \sum_ {k = 1} ^ {n} \ln k\right) ^ {2}\right).
$$

I.5.7. Soit $f \colon \left] 0 , 1 \right] \ \longrightarrow \ \mathbb { R }$ une fonction monotone telle que pour un certain $\alpha \in \mathbb { R }$ , l’intégrale impropre $\textstyle \int _ { 0 } ^ { 1 } x ^ { \alpha } f ( x )$ dx existe. Prouver que $\operatorname* { l i m } _ { x \to 0 ^ { + } } { x ^ { \alpha + 1 } f ( x ) } = 0$ 

I.5.8. Vérifier lesquelles des intégrales impropres suivantes convergent ou divergent : 

$$
\int_ {2} ^ {+ \infty} \frac {d x}{x \ln x},\tag{b}
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin^ {2} x}{1 + x ^ {2}} d x,
$$

$$
\int_ {0} ^ {1} (- \ln x) ^ {a} d x, \quad a \in \mathbb {R}, \tag {c}\tag{d}
$$

$$
\int_ {0} ^ {1} \frac {d x}{x ^ {a} (- \ln x) ^ {b}}, \quad a, b \in \mathbb {R},
$$

(e) $\int _ { 0 } ^ { + \infty } { \frac { x d x } { 1 + x ^ { 2 } \sin ^ { 2 } x } }$ 

I.5.9. On suppose que f et g sont des fonctions strictement positives sur $[ a , + \infty [$ et que $\textstyle \int _ { a } ^ { + \infty } g ( x )$ dx diverge. Montrer qu’au moins une des deux intégrales 

$$
\int_ {a} ^ {+ \infty} f (x) g (x) d x \quad \mathrm{et} \qquad \int_ {a} ^ {+ \infty} \frac {g (x)}{f (x)} d x
$$

diverge. 

I.5.10. Prouver le théorème de Cauchy suivant. Pour que l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge, il faut et il sufit que, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que pour tout $a _ { 2 } > a _ { 1 } > a _ { 0 }$ 2 

$$
\left| \int_ {a _ {1}} ^ {a _ {2}} f (x) d x \right| <   \varepsilon .
$$

I.5.11. Prouver que l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge si et seulement si, pour toute suite croissante $\{ a _ { n } \} _ { n \in \mathbb { N } }$ qui diverge vers + et telle que $a _ { 0 } = a$ et $a _ { n } > a$ pour $n \geqslant 1$ , la série 

$$
\sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} f (x) d x\tag{1}
$$

converge. De plus, en cas de convergence, 

$$
\int_ {a} ^ {+ \infty} f (x) d x = \sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} f (x) d x.
$$

Prouver aussi que si f est positive, il sufit qu’il existe une suite croissante {<sup>a</sup>n}n N<sup>,</sup> $a _ { 0 } = a$ et $a _ { n } \ > \ a$ pour $n \geqslant 1$ , divergente vers + et pour laquelle la série (1) converge pour que l’intégrale impropre converge. 

I.5.12. Pour a strictement positif, étudier la convergence de l’intégrale 

$$
\int_ {0} ^ {+ \infty} \frac {d x}{1 + x ^ {a} \sin^ {2} x}.
$$

I.5.13. Soit f une fonction strictement positive sur $\mathbb { R } _ { + }$ telle que $\textstyle \int _ { 0 } ^ { + \infty } f ( x )$ dx existe. La fonction $f ( x )$ doit-elle tendre vers 0 lorsque x tend vers $+ \infty ?$ 

I.5.14. Soit f une fonction strictement positive et dérivable sur $[ a , + \infty [$ telle que $\vert f ^ { \prime } ( x ) \vert \leqslant 2$ pour $x \geqslant a$ . La convergence de $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx implique-t-elle que $f ( x )$ tend vers 0 lorsque x tend vers + ? 

I.5.15. Montrer que si f est uniformément continue sur $[ a , + \infty [$ et que l’inté- grale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge, alors $\operatorname* { l i m } _ { x  + \infty } f ( x ) = 0$ 

I.5.16. Soit $f \colon \mathbb { R } _ { + } \longrightarrow \mathbb { R } _ { + }$ une fonction décroissante. Prouver que si 

$$
\int_ {0} ^ {+ \infty} f (x) d x <   + \infty ,
$$

alors $\operatorname* { l i m } _ { x  + \infty } { x f ( x ) } = 0$ . Montrer sur un exemple que la réciproque est fausse, autrement dit, la condition $\operatorname* { l i m } _ { x  + \infty } x f ( x ) = 0$ n’implique pas la convergence de $\textstyle \int _ { 0 } ^ { + \infty } f ( x ) d x$ 

I.5.17. Soit $f \colon [ 1 , + \infty [ \longrightarrow ] e , + \infty [$ une fonction croissante telle que $\begin{array} { r } { \int _ { 1 } ^ { + \infty } { \frac { d x } { f ( x ) } } = } \end{array}$ $+ \infty$ 

(a) Prouver que l’on a aussi $\textstyle \int _ { 1 } ^ { + \infty } { \frac { d x } { x \ln f ( x ) } } = + \infty$ 

(b) Donner un exemple de fonction f vérifiant la condition ci-dessus et pour laquelle $\begin{array} { r } { \int _ { 1 } ^ { + \infty } \frac { d x } { x \ln f ( x ) \ln ( \ln f ( x ) ) } } \end{array}$ converge. 

I.5.18. Soit f une fonction continue sur $\mathbb { R } _ { + }$ telle que 

$$
\lim _ {x \rightarrow + \infty} \left(f (x) + \int_ {0} ^ {x} f (t) d t\right)
$$

existe et est finie. Prouver que $\operatorname* { l i m } _ { x \to + \infty } f ( x ) = 0 .$ 

I.5.19. Soit f une fonction positive et continue sur $\mathbb { R } _ { + }$ telle que 

$$
\int_ {0} ^ {+ \infty} f (x) d x <   + \infty .
$$

Démontrer que 

$$
\lim _ {n \to + \infty} \frac {1}{n} \int_ {0} ^ {n} x f (x) d x = 0.
$$

I.5.20. Soit f une fonction uniformément continue sur $[ a , + \infty [$ telle que les intégrales $\textstyle \int _ { a } ^ { x } f ( t )$ dt soient uniformément bornées, autrement dit, il existe $M > 0$ tel que 

$$
\left| \int_ {a} ^ {x} f (t) d t \right| \leqslant M \quad \text { pour   tout } x \in [ a, + \infty [.
$$

Prouver que f est bornée sur $[ a , + \infty [ .$ 

I.5.21. Prouver que si les intégrales $\textstyle { \int _ { a } ^ { + \infty } ( f ( x ) ) ^ { 2 } d x }$ et $\textstyle \int _ { a } ^ { + \infty } ( f ^ { \prime \prime } ( x ) ) ^ { 2 }$ dx convergent, alors $\textstyle { \int _ { a } ^ { + \infty } ( f ^ { \prime } ( x ) ) ^ { 2 } }$ dx converge aussi. 

I.5.22. Prouver le test d’Abel pour la convergence des intégrales impropres. Soit $f$ et g des fonctions définies sur $[ a , + \infty [$ vérifiant les conditions suivantes : 

(1) l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx existe, 

(2) g est monotone et bornée sur $[ a , + \infty [$ 

Alors, l’intégrale impropre 

$$
\int_ {a} ^ {+ \infty} f (x) g (x) d x
$$

converge. 

I.5.23. Prouver le test de Dirichlet pour la convergence des intégrales impropres. Soit f et g des fonctions définies sur $[ a , + \infty [$ vérifiant les conditions suivantes : 

(1) f est (proprement) intégrable sur chaque intervalle $[ a , b ] ( b > a )$ et les intégrales $\textstyle \int _ { a } ^ { b } f ( x )$ dx sont uniformément bornées, autrement dit, il existe $C > 0$ tel que 

$$
\left| \int_ {a} ^ {b} f (x) d x \right| \leqslant C \quad \text { pour   tout } b > a,
$$

(2) g est monotone et $\operatorname* { l i m } _ { x  + \infty } g ( x ) = 0$ 

Alors, l’intégrale impropre 

$$
\int_ {a} ^ {+ \infty} f (x) g (x) d x
$$

converge. 

I.5.24. Pour $\alpha > 0$ , étudier la convergence des intégrales suivantes : 

(a) $\int _ { 1 } ^ { + \infty } { \frac { \sin { x } } { x ^ { \alpha } } } d x ,$ 

$$
\int_ {1} ^ {+ \infty} \frac {| \sin x |}{x} d x,
$$

(c) $\int _ { 1 } ^ { + \infty } \sin \left( x ^ { 2 } \right) d x ,$ 

(d) $\int _ { 1 } ^ { + \infty } e ^ { \sin x } { \frac { \sin ( 2 x ) } { x ^ { \alpha } } } d x ,$ 

(e) $\int _ { 1 } ^ { + \infty } \ln ^ { \alpha } x { \frac { \sin x } { x } } d x .$ 

I.5.25. Soit $f \colon [ a , + \infty [ \longrightarrow { \mathbb R }$ une fonction continue et périodique de période $T > 0$ et $g \colon [ a , + \infty [ \longrightarrow \mathbb { R }$ une fonction monotone telle que $\operatorname* { l i m } _ { x  + \infty } { g ( x ) } \ = \ 0$ Prouver que si $\begin{array} { r } { \int _ { a } ^ { a + T } f ( x ) d x \ = \ 0 } \end{array}$ , alors l’intégrale $\textstyle \int _ { a } ^ { + \infty } f ( x ) g ( x )$ dx converge. Prouver de plus que si $\textstyle \int _ { a } ^ { a + T } f ( x ) d x \neq 0$ , l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x ) g ( x )$ dx converge si et seulement si $\textstyle \int _ { a } ^ { + \infty } g ( x )$ dx converge. 

I.5.26. Utiliser le résultat du problème précédent pour étudier la convergence des intégrales suivantes : 

(a) 

$$
\int_ {0} ^ {+ \infty} \frac {\sin (\sin x)}{x} e ^ {\cos x} d x,\tag{b}
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin (\sin x)}{x} e ^ {\sin x} d x.
$$

I.5.27. Pour $\alpha > 0$ , étudier la convergence de l’intégrale 

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x ^ {\alpha} + \sin x} d x.
$$

I.5.28. Prouver que si $\begin{array} { r } { \int _ { a } ^ { + \infty } x f ( x ) d x \ ( a > 0 ) } \end{array}$ existe, alors $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx existe aussi. 

I.5.29. Soit $f$ une fonction monotone sur $\mathbb { R } _ { + }$ telle que l’intégrale impropre $\textstyle \int _ { 0 } ^ { + \infty } f ( x )$ dx existe. Prouver que 

$$
\lim _ {h \to 0 ^ {+}} h \sum_ {n = 1} ^ {+ \infty} f (n h) = \int_ {0} ^ {+ \infty} f (x) d x.
$$

Utiliser ce résultat pour déterminer 

$$
\lim _ {h \to 0 ^ {+}} \sum_ {n = 1} ^ {+ \infty} \frac {h}{1 + h ^ {2} n ^ {2}}.
$$

I.5.30. Pour $\alpha > 0$ , on pose 

$$
\Gamma (\alpha) = \int_ {0} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x.
$$

Montrer que $\Gamma ( \alpha )$ est finie pour tout α strictement positif. $\Gamma ( \alpha )$ est appelée la fonction gamma d’Euler. 

I.5.31. Utiliser le résultat de I.5.29 pour montrer que 

$$
\Gamma (\alpha) = \lim _ {n \to + \infty} \frac {n ^ {\alpha - 1} n !}{\alpha (\alpha + 1) \dots (\alpha + n - 1)}
$$

pour $\alpha > 0$ 

I.5.32. Utiliser la formule donnée dans le problème précédent pour prouver que, pour $\alpha > 0$ 

$$
\Gamma (\alpha) = \frac {e ^ {- \gamma \alpha}}{\alpha} \prod_ {k = 1} ^ {+ \infty} e ^ {\alpha / k} \left(1 + \frac {\alpha}{k}\right) ^ {- 1},
$$

où $\gamma$ est la constante d’Euler (voir, par exemple, II.1.41 (vol. I)). 

I.5.33. Prouver que 

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} d x = \frac {\pi}{2}.
$$

I.5.34. Prouver que 

$$
\int_ {0} ^ {+ \infty} e ^ {- x ^ {2}} d x = \frac {\sqrt {\pi}}{2}.
$$

I.5.35. Soit $f ( x , y )$ une fonction définie sur $[ a , + \infty [ \times \mathbf { A }$ où $\mathbf { A } \subset \mathbb { R }$ . On dit que l’intégrale $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur A si, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que 

$$
\left| \int_ {a} ^ {+ \infty} f (x, y) d x - \int_ {a} ^ {b} f (x, y) d x \right| <   \varepsilon
$$

pour tout $b > a _ { 0 }$ et tout $y \in \mathbf { A }$ . Montrer que s’il existe une fonction $\varphi ( x )$ telle que 

$$
| f (x, y) | \leqslant \varphi (x) \quad \text { pour   tout } \quad x \in [ a  , + \infty [, y \in \mathbf {A}
$$

et $\displaystyle \int _ { a } ^ { + \infty } \varphi ( x )$ dx converge, alors l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur A. 

I.5.36. Montrer le critère suivant de convergence uniforme d’une intégrale impropre. On suppose que $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur A et $g ( x , y )$ est monotone par rapport à x et est bornée sur $[ a , + \infty [ \times \mathbf { A }$ . Alors 

$$
\int_ {a} ^ {+ \infty} f (x, y) g (x, y) d x
$$

converge uniformément sur A. 

I.5.37. Déduire le critère suivant du problème précédent. Si l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge et si $g ( x , y )$ est monotone par rapport à x et est bornée sur $[ a , + \infty [ \times \mathbf { A }$ , alors 

$$
\int_ {a} ^ {+ \infty} f (x) g (x, y) d x
$$

converge uniformément sur A. 

I.5.38. On suppose qu’il existe C strictement positif tel que 

$$
\left| \int_ {a} ^ {b} f (x, y) d x \right| \leqslant C \quad \text { pour   tout } b > a, y \in \mathbf {A}.
$$

La fonction $g ( x , y )$ est monotone par rapport à x et $g ( x , y )$ tend vers 0 lorsque x tend vers $+ \infty$ uniformément sur A. Alors, 

$$
\int_ {a} ^ {+ \infty} f (x, y) g (x, y) d x
$$

converge uniformément sur A. 

I.5.39. Étudier la convergence uniforme des intégrales impropres suivantes : 

$$
\mathrm{(a)} \int_ {0} ^ {+ \infty} \frac {\sin a x}{x} d x, \quad a \in [ a _ {0}, + \infty [, \quad a _ {0} > 0,
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin a x}{x} d x, \quad a \in \mathbb {R} _ {+}, \tag {b}
$$

$$
\mathrm{(c)} \int_ {0} ^ {+ \infty} \frac {\cos a (x ^ {2} + 1)}{x ^ {2} + 1} d x, \quad a \in \mathbb {R},
$$

$$
\text {(d)} \int_ {0} ^ {+ \infty} e ^ {- a x} \cos x ^ {2} d x, \quad a \in \mathbb {R} _ {+} ^ {*}.
$$

I.5.40. On suppose que l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformé ment sur A. Prouver que si $f ( x , y )$ converge vers $\varphi ( x )$ lorsque y tend vers y0 uniformément sur chaque intervalle $[ a , b ]$ , alors l’intégrale $\displaystyle \int _ { a } ^ { + \infty } \varphi ( x )$ dx converge et 

$$
\lim _ {y \to y _ {0}} \int_ {a} ^ {+ \infty} f (x, y) d x = \int_ {a} ^ {+ \infty} \varphi (x) d x.
$$

## I.5.41. Considérer l’exemple

$$
f _ {n} (x) = \left\{ \begin{array}{l l} \frac {n}{x ^ {3}} e ^ {- \frac {n}{2 x ^ {2}}} & \text { pour } x > 0, \\ 0 & \text { pour } x = 0, \end{array} \right.
$$

pour montrer $\mathrm { \ q u ^ { \prime } o n }$ ne peut pas omettre l’hypothèse sur la convergence uniforme de l’intégrale impropre ${ \bar { \int _ { a } ^ { + \infty } } } { \bar { f } } ( x , y )$ dx dans l’énoncé du théorème I.5.40. 

## I.5.42. Montrer que

(a) 

$$
\lim _ {y \to 0 ^ {+}} \int_ {0} ^ {+ \infty} \frac {\sin x}{x} e ^ {- y x} d x = \frac {\pi}{2},\tag{b}
$$

$$
\lim _ {y \to + \infty} \int_ {0} ^ {+ \infty} \sin x ^ {2} \operatorname{Arctan} (y x) d x = \frac {\pi}{2} \int_ {0} ^ {+ \infty} \sin x ^ {2} d x,\tag{c}
$$

$$
\lim _ {n \to + \infty} \int_ {0} ^ {+ \infty} \frac {\sin x}{x} \left(1 + \frac {x}{n}\right) ^ {- n} d x = \int_ {0} ^ {+ \infty} \frac {\sin x}{x} e ^ {- x} d x,\tag{d}
$$

$$
\lim _ {y \to + \infty} \int_ {1} ^ {+ \infty} \frac {\mathrm{Arctan} (y x)}{x ^ {2} \sqrt {x ^ {2} - 1}} d x = \frac {\pi}{2},\tag{e}
$$

$$
\lim _ {y \to 0 ^ {+}} \int_ {0} ^ {+ \infty} y ^ {2} \sin x e ^ {- y ^ {2} x ^ {2}} d x = 0.
$$

I.5.43. Soit $f \colon \mathbf { R } \ = \ [ a , + \infty [ \times [ c , d ] \ \longrightarrow \ \mathbb { R }$ une fonction continue telle que $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur $[ c , d ]$ . La fonction 

$$
I (y) = \int_ {a} ^ {+ \infty} f (x, y) d x
$$

est alors continue sur $[ c , d ]$ 

I.5.44. Soit $f \colon \mathbf { R } \ = \ [ a , + \infty [ \times [ c , d ] \ \longrightarrow \ \mathbb { R }$ une fonction continue telle que $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge pour tout $y \in [ c , d ]$ et que $\frac { \partial f } { \partial y }$ soit continue sur R. On suppose que l’intégrale $\textstyle \int _ { a } ^ { + \infty } { \frac { \partial f } { \partial y } } ( x , y )$ dx converge uniformément sur $[ c , d ]$ . Montrer que 

$$
{\frac {d}{d y}} \int_ {a} ^ {+ \infty} f (x, y) d x = \int_ {a} ^ {+ \infty} {\frac {\partial f}{\partial y}} (x, y) d x.
$$

I.5.45. Utiliser le résultat de I.5.44 pour calculer 

$$
\int_ {0} ^ {+ \infty} e ^ {- a x ^ {2}} x ^ {2 n} d x, \quad a > 0,   n \in \mathbb {N} ^ {*}, \tag {a}
$$

$$
\text {(b)} \int_ {0} ^ {+ \infty} \frac {d x}{(a + x ^ {2}) ^ {n + 1}}, a > 0, n \in \mathbb {N} ^ {*},
$$

$$
\mathrm{(c)} \int_ {0} ^ {+ \infty} \frac {\sin (a x)}{x} e ^ {- x} d x, a \in \mathbb {R},
$$

$$
\mathrm{(d)} \int_ {0} ^ {+ \infty} \frac {1 - \cos (a x)}{x} e ^ {- x} d x, a \in \mathbb {R}.
$$

I.5.46. Prouver que 

$$
\mathrm{(a)} \int_ {- \infty} ^ {+ \infty} e ^ {- x ^ {2} / 2} \cos (y x) d x = \sqrt {2 \pi} e ^ {- y ^ {2} / 2}, \quad y \in \mathbb {R},
$$

$$
\mathrm{(b)} \int_ {0} ^ {+ \infty} e ^ {- x - y / x} \frac {d x}{\sqrt {x}} = \sqrt {\pi} e ^ {- 2 \sqrt {y}}, \quad y > 0.
$$

I.5.47. Prouver que si une fonction à valeurs réelles $f ( x , y )$ est continue sur $[ a , + \infty [ \times [ c , d ]$ et que l’intégrale impropre 

$$
\int_ {a} ^ {+ \infty} f (x, y) d x
$$

converge uniformément sur $[ c , d ]$ , alors 

$$
\int_ {c} ^ {d} \left(\int_ {a} ^ {+ \infty} f (x, y) d x\right) d y = \int_ {a} ^ {+ \infty} \left(\int_ {c} ^ {d} f (x, y) d y\right) d x.
$$

## I.5.48. Utiliser le théorème précédent pour trouver

$$
\int_ {0} ^ {+ \infty} \frac {e ^ {- b x} - e ^ {- a x}}{x} d x, \quad a, b > 0, \tag {a}
$$

$$
\int_ {0} ^ {+ \infty} \frac {\cos (b x) - \cos (a x)}{x ^ {2}} d x, \quad 0 <   a <   b. \tag {b}
$$

I.5.49. Soit que $f \in \mathcal { C } _ { \mathbb { R } _ { + } } ^ { 1 }$ telle que $f ^ { \prime }$ soit monotone sur $\mathbb { R } _ { + } \operatorname { e t } \operatorname* { l i m } _ { x \to + \infty } f ( x ) = l$ existe et soit finie. Prouver<sup>(1)</sup> que, pour $a , b > 0$ 

$$
\int_ {0} ^ {+ \infty} \frac {f (b x) - f (a x)}{x} d x = (l - f (0)) \ln \frac {b}{a}.
$$

I.5.50. Soit $f ( x , y )$ une fonction continue sur $[ a , + \infty [ \times [ c , + \infty [ \cdot$ . On suppose que 

(1) l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur chaque intervalle $[ c , d ]$ 2 

(2) l’intégrale impropre $\int _ { c } ^ { + \infty } f ( x , y )$ dy converge uniformément sur chaque intervalle $[ a , b ]$ 2 

(3) les intégrales impropres $\textstyle { \int _ { a } ^ { + \infty } | f ( x , y ) | }$ dx et $\textstyle \int _ { c } ^ { + \infty } | f ( x , y ) | d y$ convergent respectivement pour $y \geqslant c$ et $x \geqslant a$ 2 

(4) au moins une des intégrales impropres 

$$
\int_ {a} ^ {+ \infty} \left(\int_ {c} ^ {+ \infty} | f (x, y) | d y\right) d x, \quad \int_ {c} ^ {+ \infty} \left(\int_ {a} ^ {+ \infty} | f (x, y) | d x\right) d y
$$

converge. 

Alors, 

$$
\int_ {a} ^ {+ \infty} \left(\int_ {c} ^ {+ \infty} f (x, y) d y\right) d x = \int_ {c} ^ {+ \infty} \left(\int_ {a} ^ {+ \infty} f (x, y) d x\right) d y
$$

et chacune des intégrales converge<sup>(2)</sup>. 

## I.5.51. Montrer que

$$
\int_ {0} ^ {+ \infty} \cos x ^ {2} d x = \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {\cos x}{\sqrt {x}} d x = \frac {1}{2} \sqrt {\frac {\pi}{2}}
$$

et 

$$
\int_ {0} ^ {+ \infty} \sin x ^ {2} d x = \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {\sin x}{\sqrt {x}} d x = \frac {1}{2} \sqrt {\frac {\pi}{2}}.
$$

(Les intégrales impropres $\displaystyle { \int _ { 0 } ^ { + \infty } }$ cos $x ^ { 2 }$ dx et $\int _ { 0 } ^ { + \infty }$ sin $x ^ { 2 }$ dx sont appelées des inté- grales de Fresnel.) 

I.5.52. Soit $f ( x , y )$ une fonction définie sur $[ a , b [ \times \mathbf { A }$ telle que pour tout $y \in \mathbf { A }$ $f$ est Riemann-intégrable sur tout intervalle $[ a , b - \eta ]$ où $0 < \eta < b - a$ . On suppose aussi que $f ( x , y )$ tend vers $\varphi ( x )$ lorsque y tend vers $y _ { 0 }$ uniformément sur chacun de ces intervalles. Si l’intégrale impropre $\textstyle \int _ { a } ^ { b } f ( x , y )$ dx converge uniformément sur A (autrement dit, étant donné $\varepsilon > 0$ , il existe $\eta _ { 0 }$ tel que 

$$
\left| \int_ {b - \eta} ^ {b} f (x, y) d x \right| <   \varepsilon
$$

pour tout $0 < \eta < \eta _ { 0 } < b - a$ et $y \in \mathbf { A } )$ , alors 

$$
\lim _ {y \to y _ {0}} \int_ {a} ^ {b} f (x, y) d x = \int_ {a} ^ {b} \varphi (x) d x.
$$

I.5.53. Soit $f _ { n } \colon [ a , b [ \longrightarrow \mathbb { R } \ ( n \in \mathbb { N } ^ { * } )$ des fonctions Riemann-intégrables sur tout intervalle $[ a , b - \eta ]$ où $0 < \eta < b - a .$ , telles que la suite $f _ { n } ( x )$ converge uniformément sur chacun de ces intervalles vers $\varphi ( x )$ lorsque n tend vers $+ \infty$ On suppose aussi qu’il existe une fonction strictement positive $f ( x )$ telle que $| f _ { n } ( x ) | \leqslant f ( x )$ pour tout $x \in [ a , b [$ et $n \in \mathbb { N } ^ { * }$ et telle que l’intégrale $\textstyle \int _ { a } ^ { b } f ( x )$ dx existe. Alors<sup>(3)</sup>, 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x) d x = \int_ {a} ^ {b} \varphi (x) d x.
$$

I.5.54. Montrer que 

$$
\lim _ {y \to + \infty} \int_ {0} ^ {+ \infty} e ^ {- x ^ {y}} d x = 1.
$$

I.5.55. Montrer que 

$$
\Gamma (x) = \lim _ {n \rightarrow + \infty} \int_ {0} ^ {n} \left(1 - \frac {t}{n}\right) ^ {n} t ^ {x - 1} d t, \quad \text { pour } x > 0.
$$

I.5.56. Montrer que 

$$
\int_ {0} ^ {+ \infty} \left(\frac {\sin x}{x}\right) ^ {2} d x = \frac {\pi}{2}.
$$

I.5.57. Montrer que, pour $0 < a < 1$ 2 

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {a - 1}}{1 + x} d x = \frac {1}{a} + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \left(\frac {1}{a + k} + \frac {1}{a - k}\right) = \frac {\pi}{\sin \pi a}.
$$

I.5.58. Montrer que pour $a , b \in ] 0 , 1 [$ ， 

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {a - 1} - x ^ {b - 1}}{1 - x} d x = \pi (\cot \pi a - \cot \pi b).
$$

I.5.59. Exprimer les intégrandes sous forme de série entière pour calculer (a) $\int _ { 0 } ^ { 1 } { \frac { \ln ( 1 - x ) } { x } } d x ,$ (b) $\int _ { 0 } ^ { 1 } { \frac { \ln ( 1 + x ) } { x } } d x ,$ (c) $\int _ { 0 } ^ { 1 } { \frac { \ln \left( 1 + x ^ { 2 } \right) } { x } } d x ,$ (d) $\int _ { 0 } ^ { 1 } { \frac { \ln x \ln ^ { 2 } ( 1 - x ) } { x } } d x .$ 

## I.5.60. Utiliser l’identité

$$
{\frac {1}{2 n + 1}} = \int_ {0} ^ {1} x ^ {2 n} d x (n \in \mathbb {N})
$$

pour trouver la somme des séries 

(a) 

$$
\sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \left(\frac {1}{4 n + 1} + \frac {1}{4 n + 3}\right),\tag{b}
$$

$$
1 + \sum_ {n = 1} ^ {+ \infty} \left(\frac {1}{8 n + 1} - \frac {1}{8 n - 1}\right).
$$

I.5.61. Utiliser le résultat de I.5.1(c) pour déterminer la somme des séries 

(a) 

$$
\sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) (2 n + 2) (2 n + 3)},\tag{b}
$$

$$
\sum_ {n = 1} ^ {+ \infty} \frac {1}{2 n (2 n + 1) (2 n + 2)}.
$$

I.5.62. Démontrer que 

$$
\int_ {0} ^ {1} x ^ {- x} d x = \sum_ {n = 1} ^ {+ \infty} n ^ {- n}.
$$

I.5.63. Déterminer la valeur de l’intégrale $\int _ { 0 } ^ { + \infty } { \frac { x e ^ { - x } } { 1 + e ^ { - x } } } d x .$ 

I.5.64. Pour a et b strictement positifs, on pose 

$$
B (a, b) = \int_ {0} ^ {1} x ^ {a - 1} (1 - x) ^ {b - 1} d x.
$$

$( B ( a , b )$ est appelée la fonction bêta d’Euler .) Montrer que, pour $0 < a < 1$ 

$$
B (a, 1 - a) = \int_ {0} ^ {+ \infty} \frac {y ^ {a - 1}}{1 + y} d y = \frac {\pi}{\sin a \pi}.
$$

I.5.65. Montrer que, pour $a , b > 0$ 2 

$$
B (a, b) = \frac {\Gamma (a) \Gamma (b)}{\Gamma (a + b)}
$$

et en conclure que 

$$
\Gamma (a) \Gamma (1 - a) = \frac {\pi}{\sin a \pi}
$$

pour $0 < a < 1$ 

I.5.66. Déterminer $\operatorname* { l i m } _ { a \to 0 ^ { + } } a \Gamma ( a )$ 

I.5.67. Calculer $\textstyle \int _ { 0 } ^ { 1 }$ ln $\Gamma ( a )$ da. 

I.5.68. Pour $a > 0$ , prouver la formule de duplication suivante : 

$$
2 ^ {2 a} \frac {\Gamma (a) \Gamma \left(a + \frac {1}{2}\right)}{\Gamma (2 a)} = 2 \sqrt {\pi}.
$$

I.5.69. Vérifier les égalités suivantes : 

(a) 

$$
\int_ {0} ^ {\pi / 2} \tan^ {a} x d x = \frac {\pi}{2 \cos \frac {\pi a}{2}}, \quad | a | <   1,\tag{b}
$$

$$
\int_ {0} ^ {\pi} \frac {d x}{\sqrt {3 - \cos x}} = \frac {1}{4 \sqrt {\pi}} \left(\Gamma \left(\frac {1}{4}\right)\right) ^ {2},\tag{c}
$$

$$
\int_ {0} ^ {\pi / 2} \sin^ {a - 1} x d x = 2 ^ {a - 2} B \left(\frac {a}{2}, \frac {a}{2}\right), \quad a > 0.
$$

I.5.70. Prouver la formule de Stirling : 

$$
\lim _ {n \to + \infty} \frac {n !}{\sqrt {2 \pi} n ^ {n + \frac {1}{2}} e ^ {- n}} = 1.
$$

## I.5.71. Montrer que

$$
\frac {\Gamma^ {\prime} (a)}{\Gamma (a)} = \int_ {0} ^ {+ \infty} \left(e ^ {- x} - \frac {1}{(1 + x) ^ {a}}\right) \frac {d x}{x}
$$

pour $a > 0$ 

## I.5.72. Déterminer les limites suivantes :

(a) 

$$
\lim _ {x \to + \infty} \frac {\sqrt {x} \Gamma \left(x + \frac {1}{2}\right)}{\Gamma (x + 1)},\tag{b}
$$

$$
\lim _ {x \to + \infty} x ^ {a} B (a, x), \quad a > 0.
$$

## I.6. Inégalités portant sur les intégrales

I.6.1. Prouver l’inégalité de Cauchy-Schwarz. Si f et $g$ sont des fonctions Riemann-intégrables sur $[ a , b ]$ , alors 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {2} \leqslant \int_ {a} ^ {b} f ^ {2} (x) d x \int_ {a} ^ {b} g ^ {2} (x) d x.
$$

De plus, si $f$ et $g$ sont continues sur [a , b], l’égalité est vérifiée si et seulement $\mathrm { s } \mathrm { i } 1$ existe $\lambda _ { 1 }$ et $\lambda _ { 2 }$ tels que $| \lambda _ { 1 } | + | \lambda _ { 2 } | > 0$ et $\lambda _ { 1 } f ( x ) = \lambda _ { 2 } g ( x )$ pour tout $x \in [ a , b ]$ 

## I.6.2. Prouver que si f est Riemann-intégrable sur $[ a , b ]$ , alors

$$
\left(\int_ {a} ^ {b} f (x) \sin x d x\right) ^ {2} + \left(\int_ {a} ^ {b} f (x) \cos x d x\right) ^ {2} \leqslant (b - a) \int_ {a} ^ {b} f ^ {2} (x) d x.
$$

I.6.3. Prouver que si f est strictement positive et Riemann-intégrable sur $[ a , b ]$ alors 

$$
(b - a) ^ {2} \leqslant \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} \frac {d x}{f (x)}.
$$

De plus, si $0 < m \leqslant f ( x ) \leqslant M$ , alors 

$$
\int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} \frac {d x}{f (x)} \leqslant \frac {(m + M) ^ {2}}{4 m M} (b - a) ^ {2}.
$$

I.6.4. Soit f et g des fonctions Riemann-intégrables sur $[ a , b ]$ telles que 

$$
m _ {1} \leqslant f (x) \leqslant M _ {1} \quad \text { et } \quad m _ {2} \leqslant g (x) \leqslant M _ {2} \quad \text { pour   tout } \quad x \in [ a, b ].
$$

Prouver que<sup>(4)</sup> 

$$
\begin{array}{c} \left| \frac {1}{b - a} \int_ {a} ^ {b} f (x) g (x) d x - \frac {1}{(b - a) ^ {2}} \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} g (x) d x \right| \\ \leqslant \frac {1}{4} \left(M _ {1} - m _ {1}\right) \left(M _ {2} - m _ {2}\right). \end{array}
$$

I.6.5. Soit $f \in \mathcal { C } _ { [ a , b ] } ^ { 1 }$ telle que $f ( a ) = f ( b ) = 0$ et $\textstyle \int _ { a } ^ { b } f ^ { 2 } ( x ) d x = 1$ . Montrer que 

$$
\int_ {a} ^ {b} x f (x) f ^ {\prime} (x) d x = - \frac {1}{2}
$$

et 

$$
\frac {1}{4} \leqslant \int_ {a} ^ {b} \left(f ^ {\prime} (x)\right) ^ {2} d x \int_ {a} ^ {b} x ^ {2} f ^ {2} (x) d x.
$$

I.6.6. Déterminer 

$$
\min _ {f \in \mathcal {A}} \int_ {0} ^ {1} (1 + x ^ {2}) f ^ {2} (x) d x
$$

où 

$$
\mathcal {A} = \left\{f \in \mathscr {C} _ {[ 0, 1 ]}: \int_ {0} ^ {1} f (x) d x = 1 \right\}
$$

et trouver une fonction pour laquelle le minimum est atteint. 

I.6.7. Soit $f \colon [ a , b ] \longrightarrow [ m , M ]$ une fonction telle que $\textstyle \int _ { a } ^ { b } f ( x ) d x = 0$ . Prouver que 

$$
\int_ {a} ^ {b} f ^ {2} (x) d x \leqslant - m M (b - a).
$$

I.6.8. Prouver que si $f$ est une fonction continue sur $[ 0 , 1 ]$ et dérivable sur ]0 , 1[ telle que $f ( 0 ) = 0$ et $0 < f ^ { \prime } ( x ) \leqslant 1$ sur ]0 , 1[, alors 

$$
\left(\int_ {0} ^ {1} f (x) d x\right) ^ {2} \geqslant \int_ {0} ^ {1} \left(f (x)\right) ^ {3} d x.
$$

Montrer aussi que l’égalité est atteinte si et seulement si $f ( x ) = x$ 

I.6.9. Soit $f \in \mathcal { C } _ { [ a , b ] }$ une fonction croissante sur $[ a , b ]$ . Prouver que l’on a, pour $x \in ] a , b [$ 2 

$$
{\frac {1}{x - a}} \int_ {a} ^ {x} f (t) d t \leqslant {\frac {1}{b - a}} \int_ {a} ^ {b} f (t) d t \leqslant {\frac {1}{b - x}} \int_ {x} ^ {b} f (t) d t.
$$

I.6.10. Prouver l’inégalité de Tchebychev. Si les fonctions $f$ et $g$ sont toutes deux croissantes ou toutes deux décroissantes sur $[ a , b ]$ , alors 

$$
{\frac {1}{b - a}} \int_ {a} ^ {b} f (x) d x {\frac {1}{b - a}} \int_ {a} ^ {b} g (x) d x \leqslant {\frac {1}{b - a}} \int_ {a} ^ {b} f (x) g (x) d x.
$$

Si une des fonctions est croissante et l’autre décroissante, l’inégalité est alors inversée. 

I.6.11. Prouver la généralisation suivante de l’inégalité de Tchebychev. Soit $p$ une fonction strictement positive et Riemann-intégrable sur $[ a , b ]$ . Si les fonctions $f$ et g sont toutes deux croissantes ou toutes deux décroissantes sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} p (x) f (x) d x \int_ {a} ^ {b} p (x) g (x) d x \leqslant \int_ {a} ^ {b} p (x) d x \int_ {a} ^ {b} p (x) f (x) g (x) d x.
$$

Si une des fonctions est croissante et l’autre décroissante, l’inégalité est alors inversée. 

I.6.12. Soit f et g des fonctions croissantes sur $[ 0 , a ]$ . Prouver que 

$$
\int_ {0} ^ {a} f (x) g (x) d x \geqslant \int_ {0} ^ {a} f (a - x) g (x) d x.
$$

I.6.13. Soit $q$ une fonction strictement positive et décroissante sur $[ a , b ] , a > 0$ Montrer que 

$$
\frac {\int_ {a} ^ {b} x q ^ {2} (x) d x}{\int_ {a} ^ {b} x q (x) d x} \leqslant \frac {\int_ {a} ^ {b} q ^ {2} (x) d x}{\int_ {a} ^ {b} q (x) d x}.
$$

I.6.14. Montrer que si f est une fonction convexe sur $[ a , b ]$ ], alors<sup>(5)</sup> 

$$
f \left(\frac {a + b}{2}\right) (b - a) \leqslant \int_ {a} ^ {b} f (x) d x \leqslant \frac {f (a) + f (b)}{2} (b - a).
$$

I.6.15. Étant donné x et y des réels strictement positifs, on note $A , G$ et $L$ respectivement leur moyenne arithmétique, géométrique et logarithmique (voir, par exemple, II.5.41 (vol. II) pour la définition de la moyenne logarithmique). Utiliser le résultat précédent pour prouver que pour $x \neq y , A ^ { L } < G ^ { A }$ si x et y sont tous les deux supérieurs à $e ^ { 3 / 2 }$ et $A ^ { L } > G ^ { A }$ si x et y sont tous les deux inférieurs $\dot { \mathrm { ~ a ~ } } e ^ { 3 / 2 }$ 

I.6.16. Montrer que si $f \in \mathcal { C } _ { [ a , b ] }$ est strictement positive et strictement concave sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (x) d x > \frac {1}{2} (b - a) \max _ {x \in [ a, b ]} f (x).
$$

I.6.17. Soit f et g des fonctions continûment dérivables sur $[ 0 , b ]$ telles que $f ^ { \prime }$ et $g ^ { \prime }$ soient positives sur $[ 0 , b ]$ , f n’étant pas constante et $f ( 0 ) = 0$ . Alors, pour $0 < a \leqslant b$ 2 

$$
f (a) g (b) \leqslant \int_ {0} ^ {a} g (x) f ^ {\prime} (x) d x + \int_ {0} ^ {b} g ^ {\prime} (x) f (x) d x.
$$

L’égalité est atteinte si et seulement si $a = b$ ou si g est une fonction constante. 

I.6.18. Soit $f \in \mathcal { C } _ { [ 0 , c ] } ^ { 1 } , c > 0$ , une fonction strictement croissante sur $[ 0 , c ]$ telle que $f ( 0 ) = 0$ . Prouver que, pour $x \in [ 0 , c ]$ 

$$
\int_ {0} ^ {x} f (t) d t + \int_ {0} ^ {f (x)} f ^ {- 1} (t) d t = x f (x),
$$

où $f ^ { - 1 }$ représente la bijection réciproque de $f$ . 

I.6.19. Utiliser le résultat du problème précédent pour prouver l’inégalité de Young. Sous les hypothèses de I.6.18, 

$$
\int_ {0} ^ {a} f (t) d t + \int_ {0} ^ {b} f ^ {- 1} (t) d t \geqslant a b
$$

pour tout $a \in \left[ 0 , c \right]$ et tout $b \in [ 0 , f ( c ) ]$ . De plus, l’égalité est atteinte si et seulement si $b = f ( a )$ 

I.6.20. Montrer que pour $a , b \geqslant 0$ 2 

$$
(1 + a) \ln (1 + a) - (1 + a) + (e ^ {b} - b) \geqslant a b.
$$

I.6.21. Prouver la réciproque de l’inégalité de Young. On suppose que $f$ et g sont continûment dérivables et strictement croissantes sur $\mathbb { R } _ { + }$ et que $f ( 0 ) = g ( 0 ) = 0$ 2 $g ^ { - 1 } ( x ) \geqslant f ( x )$ pour tout $x \geqslant 0$ . Si, pour a et b strictement positifs, 

$$
a b \leqslant \int_ {0} ^ {a} f (x) d x + \int_ {0} ^ {b} g (x) d x,
$$

alors f et g sont inverses l’une de l’autre. 

I.6.22. Soit 

$$
\mathcal {A} = \left\{f \in \mathcal {R} ([ 0, 1 ]): \int_ {0} ^ {1} f (x) d x = 3, \int_ {0} ^ {1} x f (x) d x = 2 \right\}.
$$

Déterminer 

$$
\min _ {f \in \mathcal {A}} \int_ {0} ^ {1} f ^ {2} (x) d x
$$

et une fonction pour laquelle le minimum est atteint. 

I.6.23. Soit 

$$
\mathcal {A} = \left\{f \in \mathscr {C} _ {[ 0, 1 ]} ^ {2}: f (0) = f (1) = 0, f ^ {\prime} (0) = a \right\}.
$$

Déterminer 

$$
\min _ {f \in \mathcal {A}} \int_ {0} ^ {1} \left(f ^ {\prime \prime} (x)\right) ^ {2} d x
$$

et une fonction pour laquelle le minimum est atteint. 

I.6.24. Existe-t-il une fonction f continûment dérivable sur $[ 0 , 2 ]$ telle que $f ( 0 ) = f ( 2 ) = 1 , | f ^ { \prime } ( x ) | \leqslant 1$ pour $x \in [ 0 , 2 ]$ et $\begin{array} { r } { \left| \int _ { 0 } ^ { 2 } f ( x ) d x \right| \leqslant 1 ? } \end{array}$ 

I.6.25. Soit $f \in \mathcal { C } _ { [ a , b ] } ^ { 1 }$ telle que $f ( a ) = f ( b ) = 0$ . Montrer que 

$$
\max _ {x \in [ a, b ]} \left| f ^ {\prime} (x) \right| \geqslant \frac {4}{(b - a) ^ {2}} \int_ {a} ^ {b} | f (x) | d x.
$$

I.6.26. Démontrer l’inégalité de Hölder. Si les fonctions $f _ { 1 } , f _ { 2 } , \ldots , f _ { n }$ sont positives et Riemann-intégrables sur $[ a , b ]$ et si les réels strictement positifs $\alpha _ { 1 } , \alpha _ { 2 } , \ldots ,$ $\alpha _ { n }$ vérifient $\sum _ { i = 1 } ^ { n } \alpha _ { i } = 1$ , alors 

$$
\int_ {a} ^ {b} \prod_ {i = 1} ^ {n} f _ {i} ^ {\alpha_ {i}} (x) d x \leqslant \prod_ {i = 1} ^ {n} \left(\int_ {a} ^ {b} f _ {i} (x) d x\right) ^ {\alpha_ {i}}.
$$

I.6.27. Soit f et g deux fonctions positives et Riemann-intégrables sur $[ a , b ]$ Pour $p \neq 0$ , on note $q$ son conjugué (q est tel que $\begin{array} { r } { \frac { 1 } { p } + \frac { 1 } { q } = 1 ) } \end{array}$ . En utilisant le résultat du problème précédent, prouver que 

(a) si $p > 1$ , alors 

$$
\int_ {a} ^ {b} f (x) g (x) d x \leqslant \left(\int_ {a} ^ {b} f ^ {p} (x) d x\right) ^ {1 / p} \left(\int_ {a} ^ {b} g ^ {q} (x) d x\right) ^ {1 / q};
$$

(b) si $p < 0$ ou si $0 < p < 1$ et si f et g sont strictement positives, alors 

$$
\int_ {a} ^ {b} f (x) g (x) d x \geqslant \left(\int_ {a} ^ {b} f ^ {p} (x) d x\right) ^ {1 / p} \left(\int_ {a} ^ {b} g ^ {q} (x) d x\right) ^ {1 / q}.
$$

I.6.28. Soit f une fonction continue sur $[ 0 , 1 ]$ telle qu’il existe $a > 0$ pour lequel $0 \leqslant f ( x ) \leqslant a ^ { 2 / 3 }$ pour tout $x \in [ 0 , 1 ]$ . Prouver que 

$$
\int_ {0} ^ {1} \sqrt {f (x)} d x \geqslant a ^ {2 / 3} \quad \mathrm{si} \quad \int_ {0} ^ {1} f (x) d x = a.
$$

I.6.29. Soit f une fonction Riemann-intégrable sur $[ a , b ]$ telle que $m \leqslant f ( x ) \leqslant M$ . Démontrer que si $\varphi$ est continue et convexe sur $[ m , M ]$ , alors 

$$
\varphi \left(\frac {1}{b - a} \int_ {a} ^ {b} f (x) d x\right) \leqslant \frac {1}{b - a} \int_ {a} ^ {b} \varphi (f (x)) d x.
$$

Cette inégalité est appelée l’inégalité de Jensen. 

I.6.30. Prouver la généralisation suivante de l’inégalité de Jensen énoncée au problème précédent. Soit f et p des fonctions Riemann-intégrables sur $[ a , b ]$ telles que m $\leqslant f ( x ) \leqslant M , p ( x ) \geqslant 0$ et $\textstyle \int _ { a } ^ { b } p ( x )$ dx $> 0$ . Si $\varphi$ est continue et convexe sur $[ m , M ]$ , alors 

$$
\varphi \left(\frac {1}{\int_ {a} ^ {b} p (x) d x} \int_ {a} ^ {b} p (x) f (x) d x\right) \leqslant \frac {1}{\int_ {a} ^ {b} p (x) d x} \int_ {a} ^ {b} p (x) \varphi (f (x)) d x.
$$

I.6.31. Soit f une fonction Riemann-intégrable sur [0 , 1] telle que $| f ( x ) | \leqslant 1$ pour tout $x \in [ 0 , 1 ]$ . Montrer que 

$$
\int_ {0} ^ {1} \sqrt {1 - f ^ {2} (x)} d x \leqslant \sqrt {1 - \left(\int_ {0} ^ {1} f (x) d x\right) ^ {2}}.
$$

I.6.32. Soit f une fonction positive et décroissante sur [0 , 1]. Montrer que, pour a et b positifs, 

$$
\left(1 - \left(\frac {a - b}{a + b + 1}\right) ^ {2}\right) \int_ {0} ^ {1} x ^ {2 a} f (x) d x \int_ {0} ^ {1} x ^ {2 b} f (x) d x \geqslant \left(\int_ {0} ^ {1} x ^ {a + b} f (x) d x\right) ^ {2}.
$$

I.6.33. Soit f une fonction positive et croissante sur $[ 0 , 1 ]$ . Montrer que, pour a et b positifs, 

$$
\left(1 - \left(\frac {a - b}{a + b + 1}\right) ^ {2}\right) \int_ {0} ^ {1} x ^ {2 a} f (x) d x \int_ {0} ^ {1} x ^ {2 b} f (x) d x \leqslant \left(\int_ {0} ^ {1} x ^ {a + b} f (x) d x\right) ^ {2}.
$$

I.6.34. Soit f une fonction continue sur $[ a , b ]$ qu’on prolonge en posant $f ( x ) = 0$ pour $x \notin [ a , b ]$ . Pour $h > 0$ , on définit $f _ { h }$ en posant 

$$
f _ {h} (x) = \frac {1}{2 h} \int_ {x - h} ^ {x + h} f (t) d t.
$$

Prouver que 

$$
\int_ {a} ^ {b} | f _ {h} (x) | d x \leqslant \int_ {a} ^ {b} | f (x) | d x.
$$

I.6.35. Prouver l’inégalité de Minkowski pour les intégrales. Soit $f _ { 1 } , f _ { 2 } , \ldots , f _ { n }$ des fonctions positives et Riemann-intégrables sur $[ a , b ]$ 

(a) Si $k > 1$ , alors 

$$
\left(\int_ {a} ^ {b} \left(f _ {1} (x) + \dots + f _ {n} (x)\right) ^ {k} d x\right) ^ {\frac {1}{k}} \leqslant \left(\int_ {a} ^ {b} f _ {1} ^ {k} (x) d x\right) ^ {\frac {1}{k}} + \dots + \left(\int_ {a} ^ {b} f _ {n} ^ {k} (x) d x\right) ^ {\frac {1}{k}}.
$$

(b) Si $0 < k < 1$ , alors 

$$
\left(\int_ {a} ^ {b} \left(f _ {1} (x) + \dots + f _ {n} (x)\right) ^ {k} d x\right) ^ {\frac {1}{k}} \geqslant \left(\int_ {a} ^ {b} f _ {1} ^ {k} (x) d x\right) ^ {\frac {1}{k}} + \dots + \left(\int_ {a} ^ {b} f _ {n} ^ {k} (x) d x\right) ^ {\frac {1}{k}}.
$$

I.6.36. Soit $f _ { 1 } , \ldots , f _ { n }$ des fonctions positives et Riemann-intégrables sur $[ a , b ]$ 

(a) Si $k > 1$ , alors 

$$
\int_ {a} ^ {b} \left(f _ {1} (x) + \dots + f _ {n} (x)\right) ^ {k} d x \geqslant \int_ {a} ^ {b} f _ {1} ^ {k} (x) d x + \dots + \int_ {a} ^ {b} f _ {n} ^ {k} (x) d x.
$$

(b) Si $0 < k < 1$ , alors 

$$
\int_ {a} ^ {b} \left(f _ {1} (x) + \dots + f _ {n} (x)\right) ^ {k} d x \leqslant \int_ {a} ^ {b} f _ {1} ^ {k} (x) d x + \dots + \int_ {a} ^ {b} f _ {n} ^ {k} (x) d x.
$$

I.6.37. Prouver l’inégalité de Stefensen. Si g est Riemann-intégrable sur $[ a , b ]$ telle que $0 \leqslant g ( x ) \leqslant 1$ pour tout $x \in [ a , b ]$ et si f est décroissante sur cet intervalle, alors 

$$
\int_ {b - \lambda} ^ {b} f (x) d x \leqslant \int_ {a} ^ {b} f (x) g (x) d x \leqslant \int_ {a} ^ {a + \lambda} f (x) d x,
$$

où 

$$
\lambda = \int_ {a} ^ {b} g (x) d x.
$$

I.6.38. Prouver la généralisation de Bellman de l’inégalité de Stefensen. Si g est Riemann-intégrable sur $[ 0 , 1 ]$ telle que $0 \leqslant g ( x ) \leqslant 1$ pour tout $x \in [ 0 , 1 ]$ et si f est positive et décroissante sur cet intervalle, on a alors, pour $p \geqslant 1$ 

$$
\left(\int_ {0} ^ {1} f (x) g (x) d x\right) ^ {p} \leqslant \int_ {0} ^ {\lambda} (f (x)) ^ {p} d x,
$$

où 

$$
\lambda = \left(\int_ {0} ^ {1} g (x) d x\right) ^ {p}.
$$

I.6.39. En utilisant I.6.38, prouver que si g est Riemann-intégrable sur $[ a , b ]$ telle que $0 \leqslant g ( x ) \leqslant 1$ pour tout $x \in [ a , b ]$ et si f est positive et décroissante sur cet intervalle, on a alors, pour $p > 1$ 

$$
\frac {1}{(b - a) ^ {p - 1}} \left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \leqslant \int_ {a} ^ {a + \lambda} (f (x)) ^ {p} d x,
$$

où 

$$
\lambda = \frac {1}{(b - a) ^ {p - 1}} \left(\int_ {a} ^ {b} g (x) d x\right) ^ {p}.
$$

I.6.40. Démontrer la variante suivante de l’inégalité de Stefensen due à R. Apéry. Soit f une fonction positive et décroissante sur $\mathbb { R } _ { + }$ et g une fonction définie sur $\mathbb { R } _ { + }$ telle que $0 \leqslant g ( x ) \leqslant A \left( A > 0 \right)$ et $\begin{array} { r } { \int _ { 0 } ^ { + \infty } g ( x ) \dot { d x } < + \infty } \end{array}$ . On a alors 

$$
\int_ {0} ^ {+ \infty} f (x) g (x) d x \leqslant A \int_ {0} ^ {\lambda} f (x) d x,
$$

où 

$$
\lambda = \frac {1}{A} \int_ {0} ^ {+ \infty} g (x) d x.
$$

I.6.41. Prouver la généralisation suivante de Bellman de l’inégalité de Stefensen. Soit $f \colon [ a , b ] \ \longrightarrow \ \mathbb { R }$ une fonction positive et décroissante et soit $g \colon \left[ a , b \right] \longrightarrow \mathbb { R }$ une fonction positive et Riemann-intégrable telle que 

$$
0 \leqslant g (x) \left(\int_ {a} ^ {b} g (t) d t\right) ^ {p - 1} \leqslant 1, \quad x \in [ a, b ].
$$

Si $p \geqslant 1$ , alors 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \leqslant \int_ {a} ^ {a + \lambda} (f (x)) ^ {p} d x,
$$

où 

$$
\lambda = \left(\int_ {a} ^ {b} g (x) d x\right) ^ {p}.
$$

Prouver de plus que si $0 < p \leqslant 1$ , alors 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \geqslant \int_ {b - \lambda} ^ {b} (f (x)) ^ {p} d x,
$$

où λ est défini comme précédemment. 

I.6.42. Soit $g _ { 1 }$ et $g _ { 2 }$ des fonctions intégrables sur $[ a , b ]$ telles que 

$$
\int_ {a} ^ {x} g _ {1} (t) d t \geqslant \int_ {a} ^ {x} g _ {2} (t) d t
$$

pour tout $x \in [ a , b ]$ et 

$$
\int_ {a} ^ {b} g _ {1} (t) d t = \int_ {a} ^ {b} g _ {2} (t) d t.
$$

Prouver que si f est croissante sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (t) g _ {1} (t) d t \leqslant \int_ {a} ^ {b} f (t) g _ {2} (t) d t
$$

et si f est décroissante sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (t) g _ {1} (t) d t \geqslant \int_ {a} ^ {b} f (t) g _ {2} (t) d t.
$$

I.6.43. Utiliser l’inégalité de Stefensen (voir I.6.37) pour prouver que si f est continûment dérivable sur $[ a , b ]$ et $m \leqslant f ^ { \prime } ( x ) \leqslant M \left( m < M \right)$ pour tout $x \in [ a , b ]$ alors 

$$
m + \frac {(M - m) \lambda^ {2}}{(b - a) ^ {2}} \leqslant \frac {f (b) - f (a)}{b - a} \leqslant M - \frac {(M - m) (b - a - \lambda) ^ {2}}{(b - a) ^ {2}},
$$

où 

$$
\lambda = \frac {f (b) - f (a) - m (b - a)}{M - m}.
$$

I.6.44. Montrer que si f est continûment dérivable sur $[ a , b ]$ et $m \leqslant f ^ { \prime } ( x ) \leqslant M$ $( m < M )$ pour tout $x \in [ a , b ]$ , alors 

$$
\begin{array}{c} \left| \int_ {a} ^ {b} f (x) d x - \frac {f (a) + f (b)}{2} (b - a) \right| \\ \leqslant \frac {(f (b) - f (a) - m (b - a)) (M (b - a) - f (b) + f (a))}{2 (M - m)}. \end{array}
$$

I.6.45. Prouver l’inégalité d’Opial. Si f est continûment dérivable sur $[ 0 , a ]$ et $f ( 0 ) = 0$ , alors 

$$
\int_ {0} ^ {a} \left| f (x) f ^ {\prime} (x) \right| d x \leqslant \frac {a}{2} \int_ {0} ^ {a} \left(f ^ {\prime} (x)\right) ^ {2} d x.
$$

I.6.46. Prouver la généralisation suivante de l’inégalité d’Opial. Si $f \in \mathcal { C } _ { [ 0 , a ] } ^ { n }$ est telle que $f ( 0 ) = f ^ { \prime } ( 0 ) = \cdots = f ^ { ( n - 1 ) } ( 0 ) = 0 , n \geqslant 1$ , alors 

$$
\int_ {0} ^ {a} \left| f (x) f ^ {(n - 1)} (x) \right| d x \leqslant \frac {a ^ {n}}{2} \int_ {0} ^ {a} \left(f ^ {(n)} (x)\right) ^ {2} d x.
$$

I.6.47. Prouver la généralisation suivante de l’inégalité d’Opial. Si f est continûment dérivable sur $[ 0 , a ] , f ( 0 ) = 0$ et $p \geqslant 0 , q \geqslant 1$ , alors 

$$
\int_ {0} ^ {a} | f (x) | ^ {p} \left| f ^ {\prime} (x) \right| ^ {q} d x \leqslant \frac {q a ^ {p}}{p + q} \int_ {0} ^ {a} \left(f ^ {\prime} (x)\right) ^ {p + q} d x.
$$

I.6.48. Soit $f \in \mathcal { C } _ { [ a , b ] } ^ { 2 n }$ une fonction telle que $f ^ { ( k ) } ( a ) = f ^ { ( k ) } ( b ) = 0$ pour $k =$ $0 , 1 , \ldots , n - 1$ . Prouver que si $M = \operatorname* { m a x } _ { x \in [ a , b ] } | f ^ { ( 2 n ) } ( x ) |$ , alors 

$$
\left| \int_ {a} ^ {b} f (x) d x \right| \leqslant \frac {(n !) ^ {2} (b - a) ^ {2 n + 1}}{(2 n) ! (2 n + 1) !} M.
$$

## I.7. Mesure de Jordan

Pour $a _ { i } \leqslant b _ { i } ( i = 1 , 2 , . . . , p )$ , le volume du pavé ${ \bf R } = [ a _ { 1 } , b _ { 1 } ] \times \ldots \times [ a _ { p } , b _ { p } ]$ est le réel $| \mathbf { R } | = ( b _ { 1 } - a _ { 1 } ) ( b _ { 2 } - a _ { 2 } ) \ldots ( b _ { p } - a _ { p } )$ . Dans le cas $p = 1$ ou $p = 2 ,$ $| \mathbf { R } |$ est appelé respectivement la longueur ou la surface de R. On dit que deux pavés sont séparés s’ils ont au plus en commun des points de leur frontière. Une union d’un nombre fini de pavés est appelée un ensemble élémentaire. Tout ensemble élémentaire peut s’exprimer (d’une infinité de façon) comme une union de pavés deux à deux séparés $\mathbf { R } _ { 1 } , \ldots , \mathbf { R } _ { n }$ . Le volume de l’ensemble élémentaire E est le réel $| \mathbf { E } | = | \mathbf { R } _ { 1 } | + \cdot \cdot \cdot + | \mathbf { R } _ { n } |$ . Le volume E ne dépend pas du choix des $\mathbf { R } _ { i }$ . Pour un ensemble non vide $\mathbf { A } \subset \mathbb { R } ^ { p }$ , on pose $| \mathbf { A } | _ { * } = \operatorname* { s u p } | \mathbf { E } |$ , où la borne supérieure est prise sur tous les ensembles élémentaires E inclus dans A. Le réel $| \mathbf { A } | _ { * }$ est appelée le volume intérieur (ou mesure intérieure de Jordan) de A. Si A n’est pas borné, sa mesure intérieure de Jordan peut être infinie. Si A est borné, son volume extérieur (ou mesure extérieure de Jordan) est le réel $\left| \mathbf { A } \right| ^ { * } = \operatorname { i n f } \left| \mathbf { E } \right|$ où la borne inférieure est prise sur tous les ensembles élémentaires E contenant A. Si A n’est pas borné, alors $| \mathbf { A } | ^ { * } = \operatorname* { l i m } _ { k  + \infty } | \mathbf { A } \cap \mathbf { R } _ { k } | ^ { * }$ , où $\mathbf { R } _ { k } = [ - k , k ] \times \ldots \times [ - k , k ] \subset \mathbb { R } ^ { p } . \mathrm { S i } \ | \mathbf { A } | _ { * } = | \mathbf { A } | ^ { * } = | \mathbf { A } |$ on dit que A a pour volume $| \mathbf { A } |$ (ou qu’il est Jordan-mesurable et que sa mesure de Jordan est $| \mathbf { A } | )$ Dans le cas où $| \mathbf { A } | = + \infty$ on suppose de plus que A R est Jordan-mesurable pour tout pavé R. On suppose aussi que $| \boldsymbol { \mathcal { O } } | = 0$ 

I.7.1. Montrer qu’un ensemble borné A est Jordan-mesurable si et seulement si, pour tout $\varepsilon > 0$ , il existe deux ensembles élémentaires ${ \bf E } _ { 1 }$ et $\mathbf { E } _ { 2 }$ tels que $\mathbf { E } _ { 1 } \subset \mathbf { A } \subset \mathbf { E } _ { 2 } { \mathrm { ~ e t ~ } } | \mathbf { E } _ { 2 } | - | \mathbf { E } _ { 1 } | < \varepsilon$ 

I.7.2. Montrer que si $\mathbf { A } _ { 1 } , \ldots , \mathbf { A } _ { n }$ sont bornés, Jordan-mesurables et deux à deux O o séparés, autrement dit, $\bar { \mathbf { A } } _ { i } \cap \bar { \mathbf { A } } _ { j } = \varnothing$ pour $i \neq j$ , alors 

$$
\left| \mathbf {A} _ {1} \cup \dots \cup \mathbf {A} _ {n} \right| = \left| \mathbf {A} _ {1} \right| + \dots + \left| \mathbf {A} _ {n} \right|.
$$

I.7.3. Prouver que si ${ \bf A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ sont Jordan-mesurables, il en est de même de $\mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 }$ et $\mathbf { A } _ { 1 } \cap \mathbf { A } _ { 2 }$ et on a 

$$
\left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| + \left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| = \left| \mathbf {A} _ {1} \right| + \left| \mathbf {A} _ {2} \right|.
$$

I.7.4. Prouver que si ${ \bf A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ sont Jordan-mesurables, $\mathbf { A } _ { 1 } \subset \mathbf { A } _ { 2 }$ et $| \mathbf { A } _ { 1 } | < + \infty$ ， alors $\mathbf { A } _ { 2 } \setminus \mathbf { A } _ { 1 }$ est Jordan-mesurable et $| \mathbf { A } _ { 2 } \ \backslash \ \mathbf { A } _ { 1 } | = | \mathbf { A } _ { 2 } | - | \mathbf { A } _ { 1 } |$ 

## I.7.5. Prouver que l’ensemble

$$
\mathbf {A} = \left\{(x, y) \in \mathbb {R} ^ {2}: x \in [ 0, 1 ], y \in [ 0, 1 ] \setminus \mathbb {Q} \right\}
$$

n’est pas Jordan-mesurable. 

## I.7.6. Prouver que l’ensemble

$$
\mathbf {B} = \left\{(x, y) \in \mathbb {R} ^ {2}: x \in [ 0, 1 ],   y \in [ 0, 1 ] \setminus \left\{\frac {1}{n}: n \in \mathbb {N} ^ {*} \right\} \right\}
$$

est Jordan-mesurable. 

I.7.7. Prouver que si $| \mathbf { B } | ^ { * } = 0$ , on a alors, pour tout A borné, 

$$
\left| \mathbf {A} \cup \mathbf {B} \right| _ {*} = \left| \mathbf {A} \right| _ {*}.
$$

Donner un exemple pour montrer que $| \mathbf { B } | _ { * } = 0$ n’est pas une condition sufisante pour que cette égalité soit vérifiée. 

I.7.8. Prouver que si A est Jordan-mesurable, son intérieur et son adhérence sont Jordan-mesurables et 

$$
| \mathbf {A} | = | \overset {\circ} {\mathbf {A}} | = | \overline {{\mathbf {A}}} |.
$$

I.7.9. Prouver que A est Jordan-mesurable si et seulement si la mesure de Jordan de sa frontière ∂A est nulle. 

I.7.10. Prouver que l’hypothèse, selon laquelle $\mathbf { A } _ { 1 } , \ldots , \mathbf { A } _ { n }$ sont bornés, peut être ignorée dans la propriété énoncée en I.7.2. 

I.7.11. On note $\mathbf { C } \subset [ 0 , 1 ]$ l’ensemble de Cantor (pour la définition de l’ensemble de Cantor voir, par exemple, la solution de I.3.1 (vol. II)). Prouver que $| \mathbf { C } | = 0$ 

I.7.12. Soit A un ensemble de Cantor généralisé défini comme suit. Étant donné $\alpha \in ] 0 , 1 [ ,$ on enlève de $[ 0 , 1 ]$ un intervalle ouvert $] \textstyle { \frac { 1 } { 2 } } - { \frac { \alpha } { 4 } } , { \frac { 1 } { 2 } } + { \frac { \alpha } { 4 } } [$ et on note $\mathbf { E } _ { 1 }$ l’union des deux intervalles fermés restants. On enlève alors les intervalles ouverts de longueur $\textstyle { \frac { \alpha } { 2 ^ { 3 } } }$ situés au milieu des deux intervalles formant $\mathbf { E } _ { 1 }$ et on note $\mathbf { E } _ { 2 }$ l’union des quatre intervalles fermés restants. On répète le procédé sur chacun des quatre intervalles en retirant les intervalles ouverts de longueur $\textstyle { \frac { \alpha } { 2 ^ { 5 } } }$ situés au milieu. En continuant le procédé, on obtient une suite $\{ { \bf E } _ { n } \}$ d’ensembles, $\mathbf { E } _ { n }$ étant + l’union de $2 ^ { n }$ intervalles fermés, et on pose $\mathbf { A } = \bigcap _ { n = 1 } ^ { \infty } \mathbf { E } _ { n }$ . Prouver que A n’est pas Jordan-mesurable. 

I.7.13. ${ \bf A } = \left\{ 1 + { \frac { 1 } { n + 1 } } , 2 + { \frac { 1 } { n + 1 } } , \ldots : n \in \mathbb { N } \right\}$ est-il un sous-ensemble Jordanmesurable de R ? 

I.7.14. Soit $\{ r _ { k } \}$ une suite de tous les rationnels de $[ 0 , 1 ]$ et soit ${ \mathbf I } _ { k }$ l’intervalle ouvert centré en $r _ { k }$ de longueur $\frac { 1 } { 2 ^ { k + 1 } }$ . Démontrer que l’ensemble $\mathbf { A } = \bigcup _ { k = 1 } ^ { + \infty } \mathbf { I } _ { k }$ n’est pas Jordan-mesurable. 

I.7.15. Donner des exemples d’ensembles ouverts non mesurables et d’ensembles fermés non mesurables. 

I.7.16. Soit $\mathbf { A } \subset [ a , b ] . \operatorname { S i } \chi _ { \mathbf { A } }$ est la fonction caractéristique de A, alors 

$$
\left| \mathbf {A} \right| _ {*} = \overline {{\int_ {a} ^ {b}}} \chi_ {\mathbf {A}} (x) d x \quad \text { et } \quad \left| \mathbf {A} \right| ^ {*} = \overline {{\int_ {a} ^ {b}}} \chi_ {\mathbf {A}} (x) d x.
$$

I.7.17. Soit f une fonction positive et bornée sur un intervalle $[ a , b ]$ , on pose $\mathbf { A } _ { f } = \left\{ ( x , y ) \in \mathbb { R } ^ { 2 } : a \leqslant x \leqslant b , 0 \leqslant y \leqslant f ( x ) \right\}$ . Prouver que 

$$
\left| \mathbf {A} _ {f} \right| _ {*} = \int_ {\underline {{a}}} ^ {b} f (x) d x \quad \text { et } \quad \left| \mathbf {A} _ {f} \right| ^ {*} = \overline {{\int_ {a} ^ {b}}} f (x) d x.
$$

I.7.18. Soit f une fonction bornée sur $[ a , b ]$ . Pour $\varepsilon > 0$ , on définit 

$$
\mathbf {J} _ {\varepsilon} = \{x \in [ a, b ], o _ {f} (x) \geqslant \varepsilon \},
$$

$o _ { f } ( x )$ représentant l’oscillation de f en x (voir, par exemple, I.7.12 (vol. II)). Prouver que f est Riemann-intégrable sur $[ a , b ]$ si et seulement si $| \mathbf { J } _ { \varepsilon } | = 0$ pour tout $\varepsilon > 0$ 

I.7.19. Prouver qu’un ensemble borné A est Jordan-mesurable si et seulement s’il existe deux suites $\{ \mathbf { B } _ { n } \}$ et $\left\{ \mathbf { C } _ { n } \right\}$ d’ensembles Jordan-mesurables tels que 

$$
\mathbf {B} _ {n} \subset \mathbf {A} \subset \mathbf {C} _ {n} \quad \text { et } \quad \lim _ {n \to + \infty} | \mathbf {B} _ {n} | = \lim _ {n \to + \infty} | \mathbf {C} _ {n} | = | \mathbf {A} |.
$$

## I.7.20. Montrer que l’ensemble

$$
\mathbf {A} = \left\{(x, y) \in \mathbb {R} ^ {2}: 0 <   x \leqslant 1,   0 \leqslant y \leqslant \left| \sin \frac {1}{x} \right| \right\}
$$

est Jordan-mesurable. 

I.7.21. On note $\mathbf { A } = \left\{ ( x , y ) \in \mathbb { R } ^ { 2 } : ( x - 1 ) ^ { 2 } + y ^ { 2 } \leqslant 1 \right\}$ et 

$$
\mathbf {K} _ {n} = \left\{(x, y) \in \mathbb {R} ^ {2}: \left(x - \frac {1}{n}\right) ^ {2} + y ^ {2} \leqslant \frac {1}{4 ^ {2 n}} \right\}.
$$

Montrer que l’ensemble $\mathbf { A } \setminus \bigcup _ { n = 1 } ^ { + \infty } \mathbf { K } _ { n }$ est Jordan-mesurable. 

I.7.22. Démontrer la formule suivante sur la mesure de Jordan d’ensembles dé- finis par des inégalités sur les coordonnées polaires $( r , \theta )$ . Si $f$ est une fonction positive et continue sur $[ \alpha , \beta ] , \beta - \alpha < 2 \pi$ , alors l’ensemble 

$$
\mathbf {A} = \{(r, \theta): \alpha \leqslant \theta \leqslant \beta , 0 \leqslant r \leqslant f (\theta) \}
$$

est Jordan-mesurable et son aire est égale à 

$$
| \mathbf {A} | = \frac {1}{2} \int_ {\alpha} ^ {\beta} f ^ {2} (\theta) d \theta .
$$

I.7.23. Déterminer l’aire d’une des boucles du lemniscate $r ^ { 2 } = a ^ { 2 } \cos ( 2 \theta )$ où $a > 0$ est fixé. 

I.7.24. La courbe $r = a ( 1 + \cos ( 3 \theta ) ) , a > 0$ , est formée de trois feuilles superposables, tangentes les unes aux autres à l’origine. Déterminer l’aire d’une de ces feuilles. 

I.7.25. Déterminer l’aire du limaçon $r = a + { }$ b cos θ, où les réels strictement positifs a et b sont donnés, en distinguant les cas $a > b , a = b$ et $a < b$ 

I.7.26. Déterminer l’aire de la boucle de la courbe $x ^ { 5 } + y ^ { 5 } = 5 a x ^ { 2 } y ^ { 2 }$ , où $a > 0$ est donné. 

I.7.27. Déterminer l’aire de la région se trouvant à l’extérieur du cercle $r = 2$ et à l’intérieur du limaçon $r = 1 + 2 \cos \theta$ 

I.7.28. Soit f une fonction positive et continue sur $[ a , b ]$ . Une région plane $\mathbf { A } _ { f } = \left\{ ( x , y ) \in \mathbb { R } ^ { 2 } : a \leqslant x \leqslant b , 0 \leqslant y \leqslant f ( x ) \right\}$ tourne autour de l’axe des abscisses ) *pour former un solide de révolution V de volume $| \mathbf { V } |$ . Montrer que 

$$
| \mathbf {V} | = \pi \int_ {a} ^ {b} f ^ {2} (x) d x.
$$

I.7.29. Soit f une fonction positive et continue sur $[ a , b ] , 0 < a$ . Prouver que le volume du solide V engendré par la rotation autour de l’axe des ordonnées de la région plane $\mathbf { A } _ { f } = \left\{ ( x , y ) \in \mathbb { R } ^ { 2 } : a \leqslant x \leqslant b , 0 \leqslant y \leqslant f ( x ) \right\}$ 

$$
| \mathbf {V} | = 2 \pi \int_ {a} ^ {b} x f (x) d x.
$$

I.7.30. Déterminer le volume du tore obtenu en faisant tourner le disque $\{ ( x , y ) \in \mathbb { R } ^ { 2 } : ( x - a ) ^ { 2 } + y ^ { 2 } \leqslant r ^ { 2 } \} \ ( 0 < a < r )$ autour de l’axe des ordonnées. 

I.7.31. Déterminer le volume du tore obtenu en faisant tourner autour de l’axe des abscisses la région non bornée située sous le graphe de $f ( x ) = e ^ { - x } \sqrt { \sin x }$ définie sur l’ensemble $\bigcup _ { k = 0 } ^ { + \infty } [ 2 k \pi , ( 2 k + 1 ) \pi ]$ 

I.7.32. Montrer que la longueur L de l’ellipse 

$$
\left(\frac {x}{a}\right) ^ {2} + \left(\frac {y}{b}\right) ^ {2} = 1
$$

vérifie 

$$
\pi (a + b) <   L <   \pi \sqrt {2 (a ^ {2} + b ^ {2})}.
$$

I.7.33. Prouver que la longueur L de l’ellipse 

$$
\left(\frac {x}{a}\right) ^ {2} + \left(\frac {y}{b}\right) ^ {2} = 1, \quad a > b > 0,
$$

est donnée par 

$$
L = 2 \pi a \left(1 - \sum_ {n = 1} ^ {+ \infty} \left(\frac {(2 n - 1) ! !}{(2 n) ! !}\right) ^ {2} \frac {e ^ {2 n}}{2 n - 1}\right),
$$

où $\begin{array} { r } { e = \frac { \sqrt { a ^ { 2 } - b ^ { 2 } } } { a } } \end{array}$ est l’excentricité de l’ellipse. 

I.7.34. Prouver la formule suivante donnant la longueur d’une courbe en coordonnées polaires $( r , \theta )$ . Si f est continûment dérivable sur $[ \alpha , \beta ]$ , la longueur $L$ de la courbe $r = f ( \theta ) , \alpha \leqslant \theta \leqslant \beta$ , est alors donnée par 

$$
L = \int_ {\alpha} ^ {\beta} \sqrt {(f (\theta)) ^ {2} + (f ^ {\prime} (\theta)) ^ {2}} d \theta .
$$

I.7.35. Déterminer la longueur de la courbe d’équation polaire 

(a) 

$$
r = a \sin^ {3} {\frac {\theta}{3}}, \quad 0 \leqslant \theta \leqslant 3 \pi ,\tag{b}
$$

$$
r = \frac {1}{1 + \cos \theta}, - \frac {\pi}{2} \leqslant \theta \leqslant \frac {\pi}{2}.
$$

I.7.36. Déterminer la longueur de la courbe d’équation polaire 

$$
\theta = \frac {1}{2} \left(r + \frac {1}{r}\right), \quad 1 \leqslant r \leqslant 3.
$$

I.7.37. Déterminer la longueur de la courbe 

$$
r = 1 + \cos t, \quad \theta = t - \tan {\frac {t}{2}}, \quad 0 \leqslant t \leqslant \beta ,
$$

où $( r , \theta )$ sont les coordonnées polaires et $0 < \beta < \pi$ 

## I.1. Propriétés de l’intégrale de Riemann-Stieltjes

I.1.1. Soit $\varepsilon > 0$ . D’après le théorème 1, il sufit de trouver une partition $P$ telle que 

$$
U (P, f, \alpha) - L (P, f, \alpha) <   \varepsilon
$$

pour prouver que $f \in \mathcal { R } ( \alpha )$ . Supposons d’abord que $c \in ] a , b [$ . Puisque α est continue en $c ,$ il existe $\delta > 0$ tel que $\begin{array} { r } { | \alpha ( x ) - \alpha ( c ) | < \frac { \varepsilon } { 2 } \mathrm { ~ s i ~ } | x - c | < \delta . } \end{array}$ Si on choisit une partition $P$ dont le pas est inférieur $ { \textbf { \^ { d } } } \delta$ telle que $x _ { i - 1 } < c < x _ { i }$ pour un certain $i ,$ alors 

$$
U (P, f, \alpha) - L (P, f, \alpha) = \alpha (x _ {i}) - \alpha (x _ {i - 1}) <   \varepsilon .
$$

On peut appliquer le même raisonnement aux cas $c = a$ et $c = b$ . Clairement, $\textstyle \int _ { a } ^ { b } f d \alpha = \operatorname* { s u p } L ( P , f , \alpha ) = 0$ 

I.1.2. Soit $a = x _ { 0 } < x _ { 1 } < \cdots < x _ { n } = b$ une partition de $[ a , b ]$ on note $i$ l’entier tel que $x _ { i - 1 } < c \leqslant x _ { i }$ . On a 

$$
U (P, f, \alpha) = \sup _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x) = M _ {i}
$$

et 

$$
L (P, f, \alpha) = \inf _ {x \in [ x _ {i - 1}, x _ {i} ]} f (x) = m _ {i}.
$$

Puisque $f$ est continue sur $[ a , b ]$ en considérant des partitions dont le pas tend vers $0 ,$ , on voit que 

$$
\inf U (P, f, \alpha) = \sup L (P, f, \alpha) = f (c).
$$

I.1.3. Puisque les ensembles $\mathbb { Q }$ et $\mathbb { R } \setminus \mathbb { Q }$ sont denses dans $\mathbb { R } .$ , on a $L ( P , f ) = 0$ pour toute partition $P$ de $[ a , b ]$ . En conséquence, 

$$
\underline {{\int_ {a} ^ {b}}} f d x = 0.
$$

D’autre part, 

$$
U (P, f) = \sum_ {i = 1} ^ {n} x _ {i} (x _ {i} - x _ {i - 1}) = \sum_ {i = 1} ^ {n} x _ {i} ^ {2} - \sum_ {i = 1} ^ {n} x _ {i} x _ {i - 1} \geqslant \frac {1}{2} \left(b ^ {2} - a ^ {2}\right)
$$

car $2 x _ { i } x _ { i - 1 } \leqslant x _ { i } ^ { 2 } + x _ { i - 1 } ^ { 2 }$ . On remarquera ici que 

$$
\overline {{\int_ {a} ^ {b}}} f d x = \frac {1}{2} \left(b ^ {2} - a ^ {2}\right).
$$

En efet, en considérant la suite de partition $P _ { n }$ avec $\begin{array} { r } { x _ { i } ~ = ~ a + \frac { ( b - a ) i } { n } } \end{array}$ $i = 0 , 1 , \ldots , n$ , on voit que $\operatorname* { l i m } _ { n  + \infty } U ( P _ { n } , f ) = \textstyle { \frac { 1 } { 2 } } ( b ^ { 2 } - a ^ { 2 } )$ 

I.1.4. Choisissons une partition P de $[ - a , a ]$ telle que 

$$
- a = x _ {0} <   \dots <   x _ {j - 1} = 0 <   x _ {j} <   \dots <   x _ {n} = a.
$$

Comme dans le problème précédent, on a 

$$
U (P, f) = \sum_ {k = j - 1} ^ {n - 1} x _ {k + 1} \left(x _ {k + 1} - x _ {k}\right) \geqslant \frac {a ^ {2}}{2}
$$

et 

$$
L (P, f) = \sum_ {k = 0} ^ {j - 2} x _ {k} (x _ {k + 1} - x _ {k}) \leqslant - \frac {a ^ {2}}{2}.
$$

En prenant une suite appropriée de partitions (comparez avec la solution du problème précédent), on montre que 

$$
\overline {{\int_ {- a} ^ {a}}} f (x) d x = \frac {a ^ {2}}{2} \quad \text { et } \quad \underline {{\int_ {- a} ^ {a}}} f (x) d x = - \frac {a ^ {2}}{2}.
$$

Finalement, on remarque que si 

$$
f (x) = \left\{ \begin{array}{l l} x & \text { si } x \in \mathbb {Q}, \\ 0 & \text { si } x \in \mathbb {R} \setminus \mathbb {Q}, \end{array} \right.
$$

alors f n’est Riemann-intégrable sur aucun intervalle $[ a , b ]$ 

I.1.5. On fixe arbitrairement $[ a , b ]$ . Étant donné un entier N strictement positif, on remarque qu’il n’y a qu’un nombre fini de rationnels ${ \frac { p } { q } } \ ( p$ et $q$ premiers entre eux) tels que $q \leqslant N$ . Soit $k _ { N }$ ce nombre. On considère une partition de $[ a , b ]$ de pas $\delta > 0$ . Il y a alors au plus $2 k _ { N }$ sous-intervalles $[ x _ { i - 1 } , x _ { i } ]$ contenant au moins un des rationnels mentionnés ci-dessus. Sur les autres sous-intervalles $[ x _ { j - 1 } , x _ { j } ]$ , on a $\begin{array} { r } { M _ { j } - m _ { j } < \frac { 1 } { N } } \end{array}$ . Il s’ensuit que 

$$
U (P, f) - L (P, f) <   2 k _ {N} \delta + \frac {b - a}{N}.
$$

Étant donné $\varepsilon > 0$ on prend $\begin{array} { r } { N > \frac { 2 ( b - a ) } { \varepsilon } } \end{array}$ . On a alors, de ce qui précède, pour toute partition de pas $\begin{array} { r } { \delta < \frac { \varepsilon } { 4 k _ { N } } } \end{array}$ 

$$
U (P, f) - L (P, f) <   \varepsilon .
$$

I.1.6. Étant donné $\varepsilon > 0$ , il existe un entier $n _ { 0 } \in \mathbb { N } ^ { * }$ tel que $\textstyle { \frac { 1 } { n } } < { \frac { \varepsilon } { 2 } }$ pour $n > n _ { 0 }$ . On choisit une partition P déterminée par 

$$
0 = x _ {0} <   x _ {1} = \frac {1}{n _ {0} + 1} <   x _ {2} <   \dots <   x _ {k} = 1
$$

telle que $\begin{array} { r } { x _ { i } - x _ { i - 1 } < \frac { \varepsilon } { 4 n _ { 0 } } } \end{array}$ pour $i = 2 , 3 , \ldots , k$ . On a alors 

$$
U (P, f) - L (P, f) = U (P, f) <   \frac {\varepsilon}{2} + 2 n _ {0} \frac {\varepsilon}{4 n _ {0}} = \varepsilon .
$$

I.1.7. Étant donné $\varepsilon > 0$ , il existe un entier $n _ { 0 } \in \mathbb { N } ^ { * }$ tel que $\textstyle { \frac { 1 } { n } } < { \frac { \varepsilon } { 2 } }$ pour $n > n _ { 0 }$ . On choisit une partition P déterminée par 

$$
\begin{array}{c} 0 = x _ {0} <   x _ {1} = \frac {1}{n _ {0} + 1} <   x _ {2} <   \dots <   x _ {n _ {0} ^ {\prime}} = \frac {1}{n _ {0}} \\ <   x _ {n _ {0} ^ {\prime} + 1} <   \dots <   x _ {n _ {1} ^ {\prime}} = \frac {1}{n _ {0} - 1} <   \dots <   x _ {n _ {n _ {0} - 1} ^ {\prime}} = 1 \end{array}
$$

telle que $\begin{array} { r } { x _ { i } - x _ { i - 1 } < \frac { \varepsilon } { 4 n _ { 0 } } \ ( i \geqslant 2 ) } \end{array}$ . On a alors 

$$
\begin{array}{l} U (P, f) - L (P, f) = \frac {1}{n _ {0} + 1} + \sum_ {i = 2} ^ {n _ {0} ^ {\prime}} (M _ {i} - m _ {i}) (x _ {i} - x _ {i - 1}) \\ \qquad + \sum_ {k = 0} ^ {n _ {0} - 2} \sum_ {i = n _ {k} ^ {\prime} + 1} ^ {n _ {k + 1} ^ {\prime}} (M _ {i} - m _ {i}) (x _ {i} - x _ {i - 1}) \\ <   \frac {\varepsilon}{2} + 2 n _ {0} \frac {\varepsilon}{4 n _ {0}} = \varepsilon . \end{array}
$$

On a donc prouvé que f est Riemann-intégrable sur [0, 1]. 

I.1.8. Puisque, pour chaque partition P telle que $x _ { k } = 0$ pour un certain k, on a $U ( P , f , \alpha ) = L ( P , f , \alpha ) = 0$ on voit que $\textstyle \int _ { a } ^ { b } f d \alpha = 0$ Pour maintenant prouver que $\operatorname * { l i m } _ { \mu ( P ) \to 0 } S ( P , f )$ n’existe pas, on considère des partitions où $\mu ( P )$ tend vers 0 telles que $x _ { k - 1 } < 0 < x _ { k }$ pour un certain k. Si on choisit $t _ { k } = 0$ et $t _ { k } ^ { \prime } \in ] 0 , x _ { k } ]$ , on obtient respectivement $S ( P , f ) = 0 \mathrm { ~ e t ~ } S ( P , f ) = 1$ 

I.1.9. Soit $c \left( a < c < b \right)$ un point de discontinuité commun à $f$ et α. Il existe donc $\varepsilon > 0$ tel que, pour tout $\delta > 0$ il existe $x ^ { \prime }$ et $x ^ { \prime \prime }$ vérifiant $| x ^ { \prime } - c | < \delta$ $| x ^ { \prime \prime } - c | < \delta$ et 

$$
\left| f (x ^ {\prime}) - f (c) \right| > \varepsilon , \quad \left| \alpha (x ^ {\prime \prime}) - \alpha (c) \right| > \varepsilon .\tag{1}
$$

  <sub>Supposons,</sub> <sub>contrairement</sub> <sub>à</sub> <sub>l’énoncé,</sub> <sub>que</sub> $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha )$ existe. On en dé- duit alors qu’il existe $\delta ^ { \prime } > 0$ tel que $\mu ( P ) < \delta ^ { \prime }$ implique 

$$
\left| S (P, f, \alpha) - S ^ {\prime} (P, f, \alpha) \right| <   \varepsilon^ {2},\tag{2}
$$

où 

$$
S (P, f, \alpha) = \sum_ {i = 1} ^ {n} f (t _ {i}) \Delta \alpha_ {i} \quad \text { et } \quad S ^ {\prime} (P, f, \alpha) = \sum_ {i = 1} ^ {n} f (t _ {i} ^ {\prime}) \Delta \alpha_ {i}
$$

pour tous les choix admissibles de $t _ { i }$ et $t _ { i } ^ { \prime }$ . Notre but est maintenant de trouver une partition P avec des points $t _ { i }$ et $t _ { i } ^ { \prime }$ pour laquelle l’inégalité (2) n’est pas vérifiée. Pour cela, on commence avec une partition $P _ { 1 }$ de pas inférieur à $\delta ^ { \prime }$ telle que $x _ { k - 1 } < c < x _ { k }$ . Il existe alors $x ^ { \prime } , x ^ { \prime \prime } \in \left] x _ { k - 1 } , x _ { k } \right[$ [ vérifiant (1). On suppose d’abord que $x ^ { \prime } < c < x ^ { \prime \prime }$ et on construit la partition $P$ en ajoutant les points $x ^ { \prime }$ et $x ^ { \prime \prime } \overset { } { \mathrm { a } } P _ { 1 }$ . On choisit ensuite $t _ { i } = t _ { i } ^ { \prime }$ dans chaque sous-intervalle, excepté pour $[ x ^ { \prime } , x ^ { \prime \prime } ]$ Si maintenant on prend $t = x ^ { \prime }$ et $t ^ { \prime } = c$ dans $[ x ^ { \prime } , x ^ { \prime \prime } ]$ on a 

$$
\begin{array}{c} \big | S (P, f, \alpha) - S ^ {\prime} (P, f, \alpha) \big | = \big | f (c) - f (x ^ {\prime}) \big | (\alpha (x ^ {\prime \prime}) - \alpha (x ^ {\prime})) \\ \geqslant \big | f (c) - f (x ^ {\prime}) \big | (\alpha (x ^ {\prime \prime}) - \alpha (c)) > \varepsilon^ {2}. \end{array}
$$

On peut appliquer un raisonnement semblable dans le cas $x ^ { \prime \prime } < c < x ^ { \prime }$ . Si $x _ { k - 1 } < x ^ { \prime \prime } < x ^ { \prime } < c < x _ { k }$ on ajoute alors à la partition $P _ { 1 }$ les points $x ^ { \prime \prime }$ et $c .$ Comme précédemment, on choisit $t _ { i } = t _ { i } ^ { \prime }$ dans chaque sous-intervalle, excepté dans l’intervalle $[ x ^ { \prime \prime } , c ]$ . Dans $[ x ^ { \prime \prime } , c ]$ , on choisit $t = x ^ { \prime }$ et $t ^ { \prime } = c$ et on obtient 

$$
\left| S (P, f, \alpha) - S ^ {\prime} (P, f, \alpha) \right| = \left| f (c) - f \left(x ^ {\prime}\right) \right| (\alpha (c) - \alpha \left(x ^ {\prime \prime}\right)) > \varepsilon^ {2}.
$$

Si $x _ { k - 1 } < x ^ { \prime } \leqslant x ^ { \prime \prime } < c < x _ { k }$   <sub>, on afine la partition</sub> $P _ { 1 }$ en ajoutant les points $x ^ { \prime }$ et c. En choisissant $t _ { i } = t _ { i } ^ { \prime }$ dans chaque sous-intervalle, excepté dans l’intervalle $[ x ^ { \prime } , c ]$ dans lequel on choisit $t = x ^ { \prime }$ et $t ^ { \prime } = c .$ on obtient 

$$
\begin{array}{c} \big | S (P, f, \alpha) - S ^ {\prime} (P, f, \alpha) \big | = \big | f (c) - f (x ^ {\prime}) \big | (\alpha (c) - \alpha (x ^ {\prime})) \\ \geqslant \big | f (c) - f (x ^ {\prime}) \big | (\alpha (c) - \alpha (x ^ {\prime \prime})) > \varepsilon^ {2}. \end{array}
$$

<sub>Des argument semblables s’appliquent au cas</sub> $x ^ { \prime } , x ^ { \prime \prime } \in \left] c , x _ { k } [ \right.$ Finalement, la démonstration se mène comme précédemment si le point commun de discontinuité est a ou b. 

I.1.10. On montre d’abord qu’étant donné une partition $P _ { \mathrm { : } }$ 

$$
U (P, f, \alpha) = \sup S (P, f, \alpha) \quad \text { et } \quad L (P, f, \alpha) = \inf S (P, f, \alpha),
$$

les bornes supérieures et inférieures étant prises sur tous les choix admissibles de $t _ { i } , i = 1 , 2 , \ldots , n$ . En efet, pour $\varepsilon > 0$ , il existe $t _ { i } ^ { \prime }$ et $t _ { i } ^ { \prime \prime }$ dans l’intervalle $[ x _ { i - 1 } , x _ { i } ]$ tels que $\begin{array} { r } { f ( t _ { i } ^ { \prime } ) < m _ { i } + \frac { \varepsilon } { b - a } } \end{array}$ et $\begin{array} { r } { f ( t _ { i } ^ { \prime \prime } ) > M _ { i } - \frac { \varepsilon } { b - a } } \end{array}$ . En conséquence, si $S ^ { \prime } ( P , f , \alpha )$ et $S ^ { \prime \prime } ( P , f , \alpha )$ sont les sommes correspondantes, alors 

$$
L (P, f, \alpha) \leqslant S ^ {\prime} (P, f, \alpha) <   \varepsilon + L (P, f, \alpha)
$$

et 

$$
U (P, f, \alpha) \geqslant S ^ {\prime \prime} (P, f, \alpha) > U (P, f, \alpha) - \varepsilon .
$$

Maintenant, si $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha ) = A$ alors, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\mu ( P ) < \delta$ implique $| S ( P , f , \alpha ) - A | < \varepsilon$ pour tous les choix admissibles de $t _ { i }$ . On déduit de ce qui précède que 

$$
S ^ {\prime} (P, f, \alpha) - \varepsilon <   L (P, f, \alpha) \leqslant U (P, f, \alpha) <   S ^ {\prime \prime} (P, f, \alpha) + \varepsilon
$$

et 

$$
A - 2 \varepsilon <   L (P, f, \alpha) \leqslant U (P, f, \alpha) <   A + 2 \varepsilon ,
$$

ce qui donne le résultat voulu. 

On suppose maintenant que $f$ est continue sur $[ a , b ]$ ; elle est donc uniformément continue sur cet intervalle. Ainsi, étant donné $\varepsilon \ > \ 0$ il existe $\delta \ > \ 0$ tel que $\begin{array} { r } { | f ( x ) - f ( x ^ { \prime } ) | < \frac { \varepsilon } { \alpha ( b ) - \alpha ( a ) } } \end{array}$ si $| x - x ^ { \prime } | < \delta$ En conséquence, pour chaque partition de pas inférieur à $\delta ,$ on a $U ( P , f , \alpha ) - L ( P , f , \alpha ) < \varepsilon$ (ce qui prouve clairement que $f \in \mathcal { R } ( \alpha ) )$ . Maintenant, puisque $S ( P , f , \alpha )$ et $\textstyle \int _ { a } ^ { b }$ f dα se trouvent entre $U ( P , f , \alpha )$ et $L ( P , f , \alpha )$ , la propriété énoncée suit. 

I.1.11. D’après le problème précédent, si $\operatorname* { l i m } _ { \mu ( P ) \to 0 } S ( P , f , \alpha )$ existe, $f \in \mathcal { R } ( \alpha )$ sur $[ a , b ]$ . Pour démontrer l’autre implication, on suppose que $f \in { \mathcal { R } } ( \alpha )$ . Alors, étant donné $\varepsilon > 0$ , il existe une partition $P ^ { \prime }$ telle que 

$$
U (P ^ {\prime}, f, \alpha) - \frac {\varepsilon}{2} <   \int_ {a} ^ {b} f (x) d \alpha (x) <   L (P ^ {\prime}, f, \alpha) + \frac {\varepsilon}{2}.\tag{1}
$$

Supposons que la partition $P ^ { \prime }$ soit un ensemble de n points. On pose 

$$
M = \sup \left\{\left| f (x) \right|: x \in [ a, b ] \right\}.
$$

D’après la définition de la continuité uniforme de $\alpha ,$ il existe $\delta > 0$ tel que $\begin{array} { r } { | \alpha ( x ) - \alpha ( x ^ { \prime } ) | < \frac { \varepsilon } { 4 M n } } \end{array}$ pour $| x - x ^ { \prime } | < \delta$ . Si $P$ est une partition de pas inférieur à $\delta ,$ , alors la partition $P \cup P ^ { \prime }$ contient au plus $n - 2$ points de plus que $P$ et, en conséquence, 

$$
U (P, f, \alpha) - U (P \cup P ^ {\prime}, f, \alpha) <   (n - 2) \frac {\varepsilon}{4 M n} 2 M <   \frac {\varepsilon}{2}.
$$

Puisque (1) reste vérifiée si on remplace $P ^ { \prime }$ par $P ^ { \prime } \cup P$ , il s’ensuit que 

$$
U (P, f, \alpha) - \varepsilon <   \int_ {a} ^ {b} f (x) d \alpha (x).
$$

De même, 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) <   L (P, f, \alpha) + \varepsilon .
$$

la propriété énoncée suit car $S ( P , f , \alpha )$ se trouve entre $L ( P , f , \alpha )$ et $U ( P , f , \alpha )$ 

I.1.12. Supposons que α soit continue à gauche en $x ^ { * }$ . On a alors, pour une partition P telle que $a = x _ { 0 } < x _ { 1 } < \dots < x _ { i - 1 } = x ^ { * } < x _ { i } < \dots < x _ { n } = b$ 

$$
U (P, f, \alpha) = M _ {i} (d - c) \quad \text { et } \quad L (P, f, \alpha) = m _ {i} (d - c).
$$

Puisque, dans le cas considéré, f est continue à droite en $x ^ { * }$ , le résultat suit. On peut appliquer un raisonnement semblable à l’autre cas. 

I.1.13. En prenant $c _ { 0 } = a$ et $c _ { m + 1 } = b$ , on obtient 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = \sum_ {k = 0} ^ {m} \int_ {c _ {k}} ^ {c _ {k + 1}} f (x) d \alpha (x).
$$

De plus, puisque f est continue, on voit, d’après le résultat de I.1.10, que 

$$
\int_ {c _ {k}} ^ {c _ {k + 1}} f (x) d \alpha (x) = f (c _ {k}) \left(\alpha (c _ {k} ^ {+}) - \alpha (c _ {k})\right) + f (c _ {k + 1}) \left(\alpha (c _ {k + 1}) - \alpha (c _ {k + 1} ^ {-})\right).
$$

I.1.14. 

(a) On a 

$$
\frac {1}{n + 1} + \frac {1}{n + 2} + \dots + \frac {1}{3 n} = \frac {1}{2 n} \left(\frac {1}{\frac {1}{2} + \frac {1}{2 n}} + \frac {1}{\frac {1}{2} + \frac {2}{2 n}} + \dots + \frac {1}{\frac {1}{2} + \frac {2 n}{2 n}}\right)
$$

Puisque $\textstyle f ( x ) = { \frac { 1 } { x + { \frac { 1 } { 2 } } } }$ est continue sur $[ 0 , 1 ]$ on obtient, à l’aide du résultat de I.1.10, 

$$
\lim _ {n \to + \infty} \left(\frac {1}{n + 1} + \frac {1}{n + 2} + \dots + \frac {1}{3 n}\right) = \int_ {0} ^ {1} \frac {2}{1 + 2 x} = \ln 3.
$$

(b) Puisque 

$$
\begin{array}{r l} n ^ {2} \left(\frac {1}{n ^ {3} + 1 ^ {3}} + \frac {1}{n ^ {3} + 2 ^ {3}} + \dots + \frac {1}{n ^ {3} + n ^ {3}}\right) & \\ = \frac {1}{n} \left(\frac {1}{1 + \frac {1 ^ {3}}{n ^ {3}}} + \frac {1}{1 + \frac {2 ^ {3}}{n ^ {3}}} + \dots + \frac {1}{1 + \frac {n ^ {3}}{n ^ {3}}}\right), \end{array}
$$

on voit que 

$$
\begin{array}{c} \lim _ {n \to + \infty} n ^ {2} \left(\frac {1}{n ^ {3} + 1 ^ {3}} + \frac {1}{n ^ {3} + 2 ^ {3}} + \dots + \frac {1}{n ^ {3} + n ^ {3}}\right) = \int_ {0} ^ {1} \frac {1}{1 + x ^ {3}} d x \\ = \frac {1}{3} \ln 2 + \frac {1}{9} \sqrt {3} \pi . \end{array}
$$

(c) Comme en (a) et (b), on obtient 

$$
\lim _ {n \rightarrow + \infty} \left(\frac {1 ^ {k} + 2 ^ {k} + \cdots + n ^ {k}}{n ^ {k + 1}}\right) = \int_ {0} ^ {1} x ^ {k} d x = \frac {1}{k + 1}.
$$

(d) On note que 

$$
\begin{array}{c} a _ {n} = \frac {1}{n} \sqrt [ n ]{(n + 1) (n + 2) \ldots (n + n)} \\ = \sqrt [ n ]{\left(1 + \frac {1}{n}\right) \left(1 + \frac {2}{n}\right) \ldots \left(1 + \frac {n}{n}\right)}. \end{array}
$$

Donc, 

$$
\ln a _ {n} = \frac {1}{n} \left(\ln \left(1 + \frac {1}{n}\right) + \ln \left(1 + \frac {2}{n}\right) + \dots + \ln \left(1 + \frac {n}{n}\right)\right).
$$

On en déduit que 

$$
\lim _ {n \rightarrow + \infty} \ln a _ {n} = \int_ {0} ^ {1} \ln (1 + x) d x = 2 \ln 2 - 1
$$

et 

$$
\lim _ {n \to + \infty} a _ {n} = \frac {4}{e}.
$$

(e) On sait que 

$$
x - \frac {x ^ {3}}{3 !} <   \sin x <   x
$$

pour $x > 0$ . Donc, 

$$
\sum_ {i = 1} ^ {n} \frac {n}{i ^ {2} + n ^ {2}} - \frac {1}{3 !} \sum_ {i = 1} ^ {n} \left(\frac {n}{i ^ {2} + n ^ {2}}\right) ^ {3} <   \sum_ {i = 1} ^ {n} \sin \frac {n}{i ^ {2} + n ^ {2}} <   \sum_ {i = 1} ^ {n} \frac {n}{i ^ {2} + n ^ {2}}.
$$

Comme en (b), on peut montrer que 

$$
\lim _ {n \to + \infty} \sum_ {i = 1} ^ {n} \frac {n}{i ^ {2} + n ^ {2}} = \int_ {0} ^ {1} \frac {1}{1 + x ^ {2}} d x = \frac {\pi}{4}.
$$

Clairement, 

$$
0 \leqslant \sum_ {i = 1} ^ {n} \left(\frac {n}{i ^ {2} + n ^ {2}}\right) ^ {3} <   \sum_ {i = 1} ^ {n} \frac {n ^ {3}}{n ^ {6}} = \frac {1}{n ^ {2}}.
$$

On en déduit que la limite cherchée est égale à $\frac { \pi } { 4 }$ 

(f) On a 

$$
\sum_ {i = 1} ^ {n} \frac {2 ^ {i / n}}{n + \frac {1}{i}} = \frac {1}{n} \sum_ {i = 1} ^ {n} \frac {2 ^ {i / n}}{1 + \frac {1}{i n}}.
$$

De plus, l’inégalité $e ^ { x } > 1 + x$ pour $x > 0$ implique 

$$
2 ^ {i / n} > \frac {2 ^ {i / n}}{1 + \frac {1}{i n}} = 2 ^ {(i - 1) / n} \frac {2 ^ {1 / n}}{1 + \frac {1}{i n}} > 2 ^ {(i - 1) / n} \frac {1 + \frac {\ln 2}{n}}{1 + \frac {1}{i n}}.
$$

Donc, pour $i \geqslant 2$ , 

$$
2 ^ {i / n} > \frac {2 ^ {i / n}}{1 + \frac {1}{i n}} > 2 ^ {(i - 1) / n}.
$$

Par le théorème des valeurs intermédiaires, il existe $\begin{array} { r } { \zeta _ { i } \in \left[ \frac { i - 1 } { n } , \frac { i } { n } \right] , i \geqslant 2 . } \end{array}$ tel que 

$$
\frac {2 ^ {i / n}}{1 + \frac {1}{i n}} = 2 ^ {\zeta_ {i}}.
$$

On en déduit que la limite est égale à 

$$
\int_ {0} ^ {1} 2 ^ {x} d x = \frac {1}{\ln 2}.
$$

(g) Si $\begin{array} { r } { a _ { n } = \sqrt [ n ] { f \left( \frac { 1 } { n } \right) f \left( \frac { 2 } { n } \right) \ldots f \left( \frac { n } { n } \right) } } \end{array}$ , alors 

$$
\ln a _ {n} = \frac {1}{n} \left(\ln f \left(\frac {1}{n}\right) + \ln f \left(\frac {2}{n}\right) + \dots + \ln f \left(\frac {n}{n}\right)\right)
$$

et 

$$
\lim _ {n \rightarrow + \infty} a _ {n} = \exp \left(\int_ {0} ^ {1} \ln f (x) d x\right).
$$

I.1.15. La fonction 

$$
f (x) = \left\{ \begin{array}{l l} \frac {\sin x}{x} & \text { si } x \in ] 0, \pi ], \\ 1 & \text { si } x = 0 \end{array} \right.
$$

est continue sur $[ 0 , \pi ]$ et strictement positive sur $[ 0 , \pi [ .$ Elle est donc Riemannintégrable et $\textstyle \int _ { 0 } ^ { \pi } f ( x ) d x > 0$ . De plus, puisque 

$$
\begin{array}{c} S _ {n} = \frac {\sin \frac {\pi}{n + 1}}{1} + \frac {\sin \frac {2 \pi}{n + 1}}{2} + \dots + \frac {\sin \frac {n \pi}{n + 1}}{n} \\ = \frac {\pi}{n + 1} \left(\frac {\sin \frac {\pi}{n + 1}}{\frac {\pi}{n + 1}} + \frac {\sin \frac {2 \pi}{n + 1}}{\frac {2 \pi}{n + 1}} + \dots + \frac {\sin \frac {n \pi}{n + 1}}{\frac {n \pi}{n + 1}}\right), \end{array}
$$

on voit que 

$$
\lim _ {n \rightarrow + \infty} S _ {n} = \int_ {0} ^ {\pi} f (x) d x > 0.
$$

I.1.16. Observons d’abord que 

$$
\begin{array}{l} n \left(\frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {i}{n}\right) - \int_ {0} ^ {1} f (x) d x\right) = n \left(\frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {i}{n}\right) - \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f (x) d x\right) \\ \qquad = n \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} \left(f \left(\frac {i}{n}\right) - f (x)\right) d x \\ \qquad = n \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime} (\xi_ {i} (x)) \left(\frac {i}{n} - x\right) d x, \end{array}
$$

la dernière égalité provenant du théorème des accroissement finis. Si on pose 

$$
m _ {i} = \inf \left\{f ^ {\prime} (x): x \in \left[ \frac {i - 1}{n}, \frac {i}{n} \right] \right\}
$$

et 

$$
M _ {i} = \sup \left\{f ^ {\prime} (x): x \in \left[ \frac {i - 1}{n}, \frac {i}{n} \right] \right\},
$$

on obtient 

$$
m _ {i} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} \left(\frac {i}{n} - x\right) d x \leqslant \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime} (\xi_ {i} (x)) \left(\frac {i}{n} - x\right) d x \leqslant M _ {i} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} \left(\frac {i}{n} - x\right) d x
$$

et, en conséquence, 

$$
\frac {1}{2 n} \sum_ {i = 1} ^ {n} m _ {i} \leqslant n \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime} (\xi_ {i} (x)) \left(\frac {i}{n} - x\right) d x \leqslant \frac {1}{2 n} \sum_ {i = 1} ^ {n} M _ {i}.
$$

Enfin, puisque $f ^ { \prime }$ est continue sur $[ 0 , 1 ]$ , on obtient 

$$
\begin{array}{c} \lim _ {n \to + \infty} n \left(\frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {i}{n}\right) - \int_ {0} ^ {1} f (x) d x\right) = \frac {1}{2} \int_ {0} ^ {1} f ^ {\prime} (x) d x \\ = \frac {f (1) - f (0)}{2}. \end{array}
$$

En appliquant alors le résultat obtenu ${ \\\\dot { \mathrm { ~ a ~ } } } f ( x ) = x ^ { k }$ , on obtient 

$$
\lim _ {n \to + \infty} n \left(\frac {1 ^ {k} + 2 ^ {k} + \cdots + n ^ {k}}{n ^ {k + 1}} - \frac {1}{k + 1}\right) = \frac {1}{2}.
$$

I.1.17. On écrit 

$$
\begin{array}{c} \frac {1 ^ {k} + 3 ^ {k} + \cdots + (2 n - 1) ^ {k}}{n ^ {k + 1}} = \frac {1}{n} \left(\frac {1 ^ {k} + 3 ^ {k} + \cdots + (2 n - 1) ^ {k}}{n ^ {k}}\right) \\ = \frac {2 ^ {k}}{n} \left(\left(\frac {1}{2 n}\right) ^ {k} + \left(\frac {3}{2 n}\right) ^ {k} + \dots + \left(\frac {2 n - 1}{2 n}\right) ^ {k}\right) \end{array}
$$

et on note que 

$$
\frac {2 i - 1}{2 n} = \frac {1}{2} \left(\frac {i - 1}{n} + \frac {i}{n}\right)
$$

est le milieu de $\textstyle \left[ { \frac { i - 1 } { n } } , { \frac { i } { n } } \right] , i = 1 , 2 , \dotsc , n$ . La dernière somme est donc égale à un $S ( P , f )$ pour $f ( x ) = 2 ^ { k } x ^ { k }$ et la limite est égale à $\frac { 2 ^ { k } } { k + 1 }$ 

## I.1.18. D’après la formule de Taylor, on a

$$
f (x) - f \left(\frac {2 i - 1}{2 n}\right) = f ^ {\prime} \left(\frac {2 i - 1}{2 n}\right) \left(x - \frac {2 i - 1}{2 n}\right) + \frac {1}{2} f ^ {\prime \prime} (\xi_ {i} (x)) \left(x - \frac {2 i - 1}{2 n}\right) ^ {2}.
$$

En conséquence, 

$$
\begin{array}{l} n ^ {2} \left(\int_ {0} ^ {1} f (x) d x - \frac {1}{n} \sum_ {i = 1} ^ {n} f \left(\frac {2 i - 1}{2 n}\right)\right) \\ = n ^ {2} \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} \left(f (x) - f \left(\frac {2 i - 1}{2 n}\right)\right) d x \\ = n ^ {2} \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime} \left(\frac {2 i - 1}{2 n}\right) \left(x - \frac {2 i - 1}{2 n}\right) d x \\ + \frac {n ^ {2}}{2} \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime \prime} (\xi_ {i} (x)) \left(x - \frac {2 i - 1}{2 n}\right) ^ {2} d x. \end{array}
$$

On remarque alors que chacune des intégrales 

$$
\int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime} \left(\frac {2 i - 1}{2 n}\right) \left(x - \frac {2 i - 1}{2 n}\right) d x
$$

s’annule et 

$$
\frac {1}{2 4 n} \sum_ {i = 1} ^ {n} m _ {i} \leqslant \frac {n ^ {2}}{2} \sum_ {i = 1} ^ {n} \int_ {\frac {i - 1}{n}} ^ {\frac {i}{n}} f ^ {\prime \prime} (\xi_ {i} (x)) \left(x - \frac {2 i - 1}{2 n}\right) ^ {2} d x \leqslant \frac {1}{2 4 n} \sum_ {i = 1} ^ {n} M _ {i},
$$

où $m _ { i }$ et $M _ { i }$ sont les bornes inférieures et supérieures de $f ^ { \prime \prime }$ dans le i-ième intervalle. Puisque $f ^ { \prime \prime }$ est Riemann-intégrable sur $[ 0 , 1 ]$ le résultat cherché suit. 

I.1.19. Appliquez les résultats prouvés en I.1.16 et I.1.18 à $\textstyle f ( x ) = { \frac { 1 } { 1 + x } }$ $x \in [ 0 , 1 ]$ 

I.1.20. Il sufit de prouver que changer $f$ en un point $x ^ { \prime } \in [ a , b ]$ ne change pas l’intégrabilité et la valeur de l’intégrale. Notons $\tilde { f }$ la fonction modifiée et m et M respectivement son minimum et son maximum sur $[ a , b ]$ . Supposons, par exemple, que $x ^ { \prime } \in \left] a , b \right[$ . Puisque $\tilde { f } = f$ est intégrable sur $[ a , x ^ { \prime } - \varepsilon ]$ et sur $[ x ^ { \prime } + \varepsilon , b ]$ étant donné $\varepsilon > 0$ , il existe des partitions $P _ { 1 }$ de $[ a , x ^ { \prime } - \varepsilon ]$ et $P _ { 2 }$ de $[ x ^ { \prime } + \varepsilon , b ]$ telles que 

$$
U (P _ {i}, \tilde {f}) - L (P _ {i}, \tilde {f}) <   \varepsilon , i = 1, 2.
$$

Donc, si $P = P _ { 1 } \cup P _ { 2 }$ , alors 

$$
U (P, \tilde {f}) - L (P, \tilde {f}) <   2 \varepsilon + 2 (M - m) \varepsilon ,
$$

ce qui prouve que $\tilde { f }$ est Riemann-intégrable sur $[ a , b ]$ . De plus, 

$$
\left| \int_ {a} ^ {b} \tilde {f} (x) d x - \int_ {a} ^ {b} f (x) d x \right| = \left| \int_ {x ^ {\prime} - \varepsilon} ^ {x ^ {\prime} + \varepsilon} (\tilde {f} (x) - f (x)) d x \right| \leqslant 2 M ^ {*} \varepsilon ,
$$

où $M ^ { * }$ est le sup de $\left| \tilde { f } - f \right| \operatorname { s u r } \left[ a , b \right]$ 

I.1.21. Supposons, par exemple, que $f$ est croissante sur $[ a , b ]$ . D’après le théorème 1, il sufit de prouver que, étant donné $\varepsilon \ > \ 0$ il existe une partition P telle que $U ( P , f , \alpha ) - L ( P , f , \alpha ) < \varepsilon$ Considérons la partition $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b$ avec 

$$
x _ {i} - x _ {i - 1} = \frac {\alpha (b) - \alpha (a)}{n}.
$$

On a alors 

$$
\begin{array}{c} U (P, f, \alpha) - L (P, f, \alpha) = \frac {\alpha (b) - \alpha (a)}{n} \sum_ {i = 1} ^ {n} (f (x _ {i}) - f (x _ {i - 1})) \\ = \frac {(\alpha (b) - \alpha (a)) (f (b) - f (a))}{n} <   \varepsilon \end{array}
$$

pour n sufisamment grand. 

Le corollaire suivant vaut la peine d’être noté ici : 

Toute fonction monotone sur $[ a , b ]$ est Riemann-intégrable sur cet intervalle. 

I.1.22. On suppose que $c \in ] a , b [ , \alpha ( c ^ { - } ) \neq \alpha ( c ) , \alpha ( c ) \neq \alpha ( c ^ { + } )$ et on se donne $\varepsilon > 0$ . Puisque $f \in \mathcal { R } ( \alpha )$ , il existe une partition $P ^ { \prime }$ telle que 

$$
U (P ^ {\prime}, f, \alpha) - L (P ^ {\prime}, f, \alpha) <   \varepsilon .\tag{1}
$$

Soit $P : a = x _ { 0 } < x _ { 1 } < \cdots < x _ { k - 1 } < x _ { k } = c < x _ { k + 1 } < \cdots < x _ { n } = b$ l’afinement de $P ^ { \prime }$ obtenu en ajoutant le point c. L’inégalité (1) est encore vérifiée si on remplace $P ^ { \prime }$ par P. En conséquence, 

$$
(M _ {k - 1} - m _ {k - 1}) (\alpha (c) - \alpha (x _ {k - 1})) <   \varepsilon \quad \text { et } \quad (M _ {k} - m _ {k}) (\alpha (x _ {k}) - \alpha (c)) <   \varepsilon .
$$

Puisque α est monotone, 

$$
(M _ {k - 1} - m _ {k - 1}) (\alpha (c) - \alpha (c ^ {-})) \leqslant (M _ {k - 1} - m _ {k - 1}) (\alpha (c) - \alpha (x _ {k - 1})) <   \varepsilon .
$$

Donc, pour $x \in [ x _ { k - 1 } , c ]$ , 

$$
| f (x) - f (c) | \leqslant M _ {k - 1} - m _ {k - 1} <   \frac {\varepsilon}{\alpha (c) - \alpha \left(c ^ {-}\right)}.
$$

Ceci prouve que lim $f ( x ) ~ = ~ f ( c )$ . On montre de la même façon que x $\operatorname* { l i m } _ { x \to c ^ { + } } f ( x ) = f ( c )$ Un raisonnement semblable s’applique aussi dans les cas $c = a { \mathrm { ~ o u ~ } } c = b$ 

I.1.23. Si les points où $\alpha ^ { \prime }$ n’existe pas sont inclus dans une partition $\{ x _ { 0 } , x _ { 1 } , \ldots , x _ { n } \}$ de $[ a , b ]$ on a alors, d’après le théorème des accroissements finis, 

$$
S (P, f, \alpha) = \sum_ {k = 1} ^ {n} f (t _ {k}) (\alpha (x _ {k}) - \alpha (x _ {k - 1})) = \sum_ {k = 1} ^ {n} f (t _ {k}) \alpha^ {\prime} (\tau_ {k}) (x _ {k} - x _ {k - 1}),
$$

où $\tau _ { k } \in \left] x _ { k - 1 } , x _ { k } [ \right.$ . Vu le résultat de I.1.20, on peut prolonger arbitrairement la fonction $\alpha ^ { \prime }$ à tout l’intervalle $[ a , b ]$ . Puisque $f \alpha ^ { \prime }$ et $\alpha ^ { \prime }$ sont Riemann-intégrables, d’après I.1.11, on sait que, étant donné $\varepsilon > 0$ , il existe $\delta _ { 1 } > 0$ et ${ \delta } _ { 2 } > 0$ tels que 

$$
\left| S (P, f \alpha^ {\prime}) - \int_ {a} ^ {b} f \alpha^ {\prime} d x \right| <   \varepsilon
$$

si $\mu ( P ) < \delta _ { 1 }$ et 

$$
\left| S (P, \alpha^ {\prime}) - \int_ {a} ^ {b} \alpha^ {\prime} d x \right| <   \varepsilon
$$

si $\mu ( P ) < \delta _ { 2 }$  . Puisque l’on peut choisir arbitrairement les points intermédiaires $t _ { k }$ dans $[ x _ { k - 1 } , x _ { k } ]$ , on voit que 

$$
\sum_ {k = 1} ^ {n} \left| \alpha^ {\prime} (t _ {k}) - \alpha^ {\prime} (\tau_ {k}) \right| (x _ {k} - x _ {k - 1}) <   2 \varepsilon
$$

si $\mu ( P ) < \delta _ { 2 }$ et $t _ { k } , \tau _ { k } \in [ x _ { k - 1 } , x _ { k } ]$ . En conséquence, si $P$ est une partition de pas inférieur à min $\{ \delta _ { 1 } , \delta _ { 2 } \}$ contenant les points où $\alpha ^ { \prime }$ n’existe pas, alors 

$$
\begin{array}{l} \left| S (P, f, \alpha) - \int_ {a} ^ {b} f \alpha^ {\prime} d x \right| = \left| \sum_ {k = 1} ^ {n} f (t _ {k}) \alpha^ {\prime} (\tau_ {k}) (x _ {k} - x _ {k - 1}) - \int_ {a} ^ {b} f \alpha^ {\prime} d x \right| \\ \leqslant \left| \sum_ {k = 1} ^ {n} f (t _ {k}) \alpha^ {\prime} (t _ {k}) (x _ {k} - x _ {k - 1}) - \int_ {a} ^ {b} f \alpha^ {\prime} d x \right| \\ + \left| \sum_ {k = 1} ^ {n} f (t _ {k}) (\alpha^ {\prime} (t _ {k}) - \alpha^ {\prime} (\tau_ {k})) (x _ {k} - x _ {k - 1}) \right| \\ \leqslant \varepsilon + 2 M \varepsilon , \end{array}
$$

où M est un majorant de $| f |$ sur $[ a , b ]$ . Puisque α est continue, on peut montrer que si $P _ { 1 }$ est une partition (de pas sufisamment petit) ne contenant pas de points où $\alpha ^ { \prime }$ n’existe pas, alors $| S ( P , f , \alpha ) - S ( P _ { 1 } , f , \alpha ) | < \varepsilon$ 

I.1.24. On pose 

$$
\rho (x) = \left\{ \begin{array}{l l} 0 & \text { si } x \leqslant 0, \\ 1 & \text { si } x > 0. \end{array} \right.
$$

Pour $a = c _ { 0 } < c _ { 1 } < \cdot \cdot \cdot < c _ { m } < c _ { m + 1 } = b$ , on définit 

$$
\begin{array}{l} \alpha_ {1} (x) = \sum_ {k = 0} ^ {m} \left(\alpha (c _ {k} ^ {+}) - \alpha (c _ {k})\right) \rho (x - c _ {k}) \\ \qquad - \sum_ {k = 1} ^ {m + 1} \left(\alpha (c _ {k}) - \alpha (c _ {k} ^ {-})\right) \rho (c _ {k} - x). \end{array}
$$

Alors, $\alpha = ( \alpha - \alpha _ { 1 } ) + \alpha _ { 1 }$ et $\alpha - \alpha _ { 1 } = \alpha _ { 2 }$ est continue sur $[ a , b ]$ . De plus, excepté pour un nombre fini de points, $\alpha _ { 2 } ^ { \prime } = \alpha ^ { \prime }$ . On obtient donc, d’après I.1.20, 

$$
\int_ {a} ^ {b} f (x) \alpha_ {2} ^ {\prime} (x) d x = \int_ {a} ^ {b} f (x) \alpha^ {\prime} (x) d x.
$$

En conséquence, en utilisant les résultats du problème précédent et de I.1.13, on a 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d \alpha (x) = \int_ {a} ^ {b} f (x) d \alpha_ {1} (x) + \int_ {a} ^ {b} f (x) d \alpha_ {2} (x) \\ \qquad = \int_ {a} ^ {b} f (x) d \alpha_ {1} (x) + \int_ {a} ^ {b} f (x) \alpha^ {\prime} (x) d x \\ \qquad = f (a) \left(\alpha (a ^ {+}) - \alpha (a)\right) + \sum_ {k = 1} ^ {m} f (c _ {k}) \left(\alpha (c _ {k} ^ {+}) - \alpha (c _ {k} ^ {-})\right) \\ \qquad + f (b) \left(\alpha (b) - \alpha (b ^ {-})\right) + \int_ {a} ^ {b} f (x) \alpha^ {\prime} (x) d x. \end{array}
$$

I.1.25. On obtient, à l’aide du résultat du problème précédent, 

$$
\int_ {- 2} ^ {2} x ^ {2} d \alpha (x) = \int_ {- 2} ^ {- 1} x ^ {2} d x + \int_ {0} ^ {2} 2 x ^ {3} d x + (- 1) ^ {2} \times 1 + 0 \times 1 = \frac {3 4}{3}.
$$

I.1.26. Clairement, 

$$
m (\alpha (b) - \alpha (a)) \leqslant \int_ {a} ^ {b} f (x) d \alpha (x) \leqslant M (\alpha (b) - \alpha (a)),
$$

où $m = \operatorname* { i n f } \left\{ f ( x ) : x \in [ a , b ] \right\}$ et $M = \operatorname* { s u p } \left\{ f ( x ) : x \in [ a , b ] \right\}$ . On a donc 

$$
m \leqslant \frac {\int_ {a} ^ {b} f (x) d \alpha (x)}{\alpha (b) - \alpha (a)} \leqslant M.
$$

Puisque $f$ est continue sur $[ a , b ]$ , les valeurs m et M sont atteintes dans $[ a , b ]$ et d’après le théorème des valeurs intermédiaires, 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (c) (\alpha (b) - \alpha (a))
$$

pour un certain $c \in [ a , b ]$ 

I.1.27. Si f est constante sur $[ a , b ]$ , la proposition est évidente. Si $f$ $\mathrm { n ^ { \prime } e s t }$ pas constante, on pose alors $m \ = \ \operatorname* { i n f } \ \{ f ( x ) : x \in [ a , b ] \} \ = \ f ( x _ { 1 } )$ et $M = \operatorname* { s u p } \left\{ f ( x ) : x \in [ a , b ] \right\} = f ( x _ { 2 } )$ . On a $m < M$ et la continuité de f implique l’existence de sous-intervalles $[ c _ { 1 } , d _ { 1 } ]$ et $[ c _ { 2 } , d _ { 2 } ]$ tels que $f ( x ) > m$ pour $x \in [ c _ { 1 } , d _ { 1 } ]$ et $f ( x ) < M$ pour $x \in [ c _ { 2 } \ : , d _ { 2 } ]$ . Puisque $\alpha$ est strictement croissante, on voit que 

$$
m <   \frac {\int_ {a} ^ {b} f (x) d \alpha (x)}{\alpha (b) - \alpha (a)} <   M.
$$

D’après le théorème des valeurs intermédiaires, il existe $c$ dans l’intervalle ouvert d’extrémités $x _ { 1 }$ et $x _ { 2 }$ pour lequel l’égalité cherchée est vérifiée. 

On remarque que l’hypothèse de stricte monotonie de α est essentielle. En efet, si 

$$
\alpha (x) = \left\{ \begin{array}{l l} 0 & \text {si} x = a, \\ 1 & \text {si} x \in ] a, b ] \end{array} \right.
$$

et si $f$ est continue sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (a).
$$

I.1.28. 

(a) Il est clair (voir, par exemple, I.1.23) que 

$$
\int_ {a \varepsilon} ^ {b \varepsilon} \frac {f (x)}{x} d x = \int_ {a \varepsilon} ^ {b \varepsilon} f (x) d (\ln x).
$$

On a alors, en utilisant la première formule de la moyenne (voir I.1.26), 

$$
\int_ {a \varepsilon} ^ {b \varepsilon} f (x) d (\ln x) = f (c (\varepsilon)) (\ln (b \varepsilon) - \ln (a \varepsilon)) = f (c (\varepsilon)) \ln {\frac {b}{a}}.
$$

La limite est donc égale à $\begin{array} { r } { f ( 0 ) \ln { \frac { b } { a } } } \end{array}$ . 

(b) Comme en (a), on a 

$$
\begin{array}{c} \lim _ {n \to + \infty} \int_ {0} ^ {1} \frac {x ^ {n}}{1 + x}   d x = \lim _ {n \to + \infty} \int_ {0} ^ {1} \frac {1}{1 + x}   d \left(\frac {x ^ {n + 1}}{n + 1}\right) \\ = \lim _ {n \to + \infty} \frac {1}{(1 + c _ {n}) (n + 1)} = 0. \end{array}
$$

I.1.29. D’après la première formule de la moyenne (voir I.1.26), 

$$
\lim _ {h \to 0} \frac {F (x + h) - F (x)}{\alpha (x + h) - \alpha (x)} = \lim _ {h \to 0} \frac {f (c (h)) (\alpha (x + h) - \alpha (x))}{\alpha (x + h) - \alpha (x)} = f (x),
$$

la dernière égalité découlant de la continuité de $f .$ 

I.1.30. On peut faire ici une analyse semblable à celle utilisée dans la dé- monstration de la première formule de la moyenne (voir I.1.26). On remarque d’abord que si $c \in ] a , b [$ est un point où $f$ atteint un extremum local, alors $\begin{array} { r } { \frac { d f } { d \alpha } \left( c \right) = { \bar { 0 } } } \end{array}$ En efet, si par exemple f atteint un maximum local en $c ,$ on a alors, pour h sufisamment petit, $\begin{array} { r } { \frac { f ( c + h ) - f ( c ) } { \alpha ( c + h ) - \alpha ( c ) } \leqslant 0 } \end{array}$ si $h > 0$ et $\begin{array} { r } { \frac { f ( c + h ) - f ( c ) } { \alpha ( c + h ) - \alpha ( c ) } \geqslant 0 } \end{array}$ si $h < 0$ 

Fixons x et $h$ et supposons, par exemple, que h est strictement positif. $\mathrm { O n }$ pose 

$$
g (t) = \left(f (x + h) - f (x)\right) \alpha (t) - \left(\alpha (x + h) - \alpha (x)\right) f (t).
$$

La fonction g est continue sur $[ a , b ]$ et $g ( x ) = g ( x + h )$ . Si g est constante sur $[ x , x + h ]$ , alors $\begin{array} { r } { \frac { d g } { d \alpha } \left( t \right) = 0 } \end{array}$ pour tout $t \in ] x , x + h [ .  \mathrm { S i }$ , par exemple, $g ( t ) > g ( x )$ pour un certain $t \in ] x , x + h [ .$ alors g atteint son maximum en un certain c et $c \in ] x , x + h [$ . Donc, $\begin{array} { r } { \frac { d g } { d \alpha } \left( c \right) = 0 } \end{array}$ . D’autre part, 

$$
\frac {d g}{d \alpha} (c) = (f (x + h) - f (x)) - (\alpha (x + h) - \alpha (x)) \frac {d f}{d \alpha} (c).
$$

On en déduit que 

$$
\frac {f (x + h) - f (x)}{\alpha (x + h) - \alpha (x)} = \frac {d f}{d \alpha} (c)
$$

pour un certain c situé entre x et $x + h$ 

Donc, pour toute partition $\{ x _ { 0 } , x _ { 1 } , \ldots , x _ { n } \}$ de $[ a , b ]$ , on a 

$$
\begin{array}{c} f (b) - f (a) = \sum_ {k = 1} ^ {n} \frac {f (x _ {k}) - f (x _ {k - 1})}{\alpha (x _ {k}) - \alpha (x _ {k - 1})} (\alpha (x _ {k}) - \alpha (x _ {k - 1})) \\ = \sum_ {k = 1} ^ {n} \frac {d f}{d \alpha} (t _ {k}) (\alpha (x _ {k}) - \alpha (x _ {k - 1})) \end{array}
$$

pour certains $t _ { k } \in \left] x _ { k - 1 } , x _ { k } \right[ .$ On a d’autre part, d’après la première formule de la moyenne, 

$$
\begin{array}{c} \int_ {a} ^ {b} \frac {d f}{d \alpha} (x) d \alpha (x) = \sum_ {k = 1} ^ {n} \int_ {x _ {k - 1}} ^ {x _ {k}} \frac {d f}{d \alpha} (x) d \alpha (x) \\ = \sum_ {k = 1} ^ {n} \frac {d f}{d \alpha} (\tau_ {k}) (\alpha (x _ {k}) - \alpha (x _ {k - 1})) \end{array}
$$

pour certains $\tau _ { k } \in [ x _ { k - 1 } , x _ { k } ]$ . La continuité uniforme de $\textstyle { \frac { d f } { d \alpha } }$ implique alors que, étant donné $\varepsilon > 0$ 

$$
\left| \frac {d f}{d \alpha} (\tau_ {k}) - \frac {d f}{d \alpha} (t _ {k}) \right| <   \frac {\varepsilon}{\alpha (b) - \alpha (a)}
$$

si le pas de la partition est sufisamment petit. Il s’ensuit que 

$$
\left| \int_ {a} ^ {b} \frac {d f}{d \alpha} (x) d \alpha (x) - (f (b) - f (a)) \right| <   \varepsilon .
$$

## I.2. Fonctions à variation bornée

I.2.1. Il est clair que f est dérivable sur $[ 0 , 1 ]$ . Pour prouver qu’elle n’est pas à variation bornée, on considère la partition 

$$
0 <   \sqrt {\frac {1}{n}} <   \sqrt {\frac {1}{n - \frac {1}{2}}} <   \sqrt {\frac {1}{n - 1}} <   \dots <   \sqrt {\frac {1}{2}} <   \sqrt {\frac {1}{2 - \frac {1}{2}}} <   1.
$$

La fonction étant monotone sur chacun des intervalles $\begin{array} { r } { \left[ \frac { 1 } { \sqrt { i } } , \frac { 1 } { \sqrt { i - 1 / 2 } } \right] } \end{array}$ pour $i = 2 , 3 , \ldots , n$ et $\textstyle \left[ { \frac { 1 } { \sqrt { i + 1 / 2 } } } , { \frac { 1 } { \sqrt { i } } } \right]$ pour $i = 1 , 2 , \dots , n - 1$ on voit que 

$$
V (f; 0, 1) \geqslant 1 + \sum_ {i = 2} ^ {n} \frac {2}{i} \xrightarrow [ n \to + \infty ]{} + \infty .
$$

I.2.2. D’après le théorème des accroissements finis, pour toute partition $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b$ 

$$
\sum_ {i = 1} ^ {n} \left| f (x _ {i}) - f (x _ {i - 1}) \right| = \sum_ {i = 1} ^ {n} \left| f ^ {\prime} (\xi_ {i}) \right| (x _ {i} - x _ {i - 1}) \leqslant M (b - a)
$$

où $M = \operatorname* { s u p } _ { x \in [ a , b ] } | f ^ { \prime } ( x ) |$ . 

I.2.3. Puisque $f ^ { \prime }$ est bornée sur [0, 1], d’après le résultat du problème précé- dent, f est à variation bornée sur [0 , 1]. 

I.2.4. Clairement, si f est croissante sur $[ a , b ]$ , alors 

$$
V (f; a, b) = f (b) - f (a).
$$

Pour prouver l’implication réciproque, on suppose que $V ( f ; a , b ) = f ( b ) - f ( a )$ et on prend $a \leqslant x _ { 1 } \leqslant x _ { 2 } \leqslant b$ . On a alors 

$$
f (b) - f (a) \leqslant | f (x _ {i}) - f (a) | + | f (b) - f (x _ {i}) | \leqslant V (f; a, b) = f (b) - f (a).
$$

Donc, $f ( a ) \leqslant f ( x _ { i } ) \leqslant f ( b ) , i = 1 , 2$ . En conséquence, 

$$
\begin{array}{c} f (b) - f (a) \leqslant f (x _ {1}) - f (a) + | f (x _ {2}) - f (x _ {1}) | + f (b) - f (x _ {2}) \\ \leqslant V (f; a, b) = f (b) - f (a), \end{array}
$$

ce qui donne $f ( x _ { 2 } ) - f ( x _ { 1 } ) = | f ( x _ { 2 } ) - f ( x _ { 1 } ) | \geqslant 0 .$ 

I.2.5. On prouve d’abord que $V ( f ; 0 , 1 ) = + \infty \operatorname { s i } \alpha \leqslant \beta .$ . En efet, en prenant 

$$
0 <   \frac {1}{n ^ {1 / \beta}} <   \frac {1}{\left(n - \frac {1}{2}\right) ^ {1 / \beta}} <   \frac {1}{(n - 1) ^ {1 / \beta}} <   \dots <   \frac {1}{\left(2 - \frac {1}{2}\right) ^ {1 / \beta}} <   1,
$$

on voit que 

$$
V (f; 0, 1) > 1 + \sum_ {i = 2} ^ {n} \frac {2}{i ^ {\alpha / \beta}} \xrightarrow [ n \to + \infty ]{} + \infty .
$$

Notre tâche est maintenant de démontrer que $V ( f ; 0 , 1 ) < + \infty$ si $\alpha > \beta$ . Soit $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ une partition de $[ 0 , 1 ]$ . On prend n sufisamment grand pour que $n ^ { - 1 / \beta } < x _ { 1 }$ et on ajoute à la partition P les points 

$$
\frac {1}{n ^ {1 / \beta}}, \frac {1}{(n - \frac {1}{2}) ^ {1 / \beta}}, \frac {1}{(n - 1) ^ {1 / \beta}}, \dots , \frac {1}{2 ^ {1 / \beta}}, \frac {1}{(2 - \frac {1}{2}) ^ {1 / \beta}}.
$$

On remarque que $f$ est monotone sur chacun des intervalles $\left\lceil i ^ { - 1 / \beta } , \left( i - \frac { \hat { 1 } } { 2 } \right) ^ { - 1 / \beta } \right\rceil$ pour $i ~ = ~ 2 , ~ 3 , ~ . . . , ~ n$ et $\left[ \left( i + \frac { 1 } { 2 } \right) ^ { - 1 / \beta } , i ^ { - 1 / \beta } \right]$ pour $\bar { i } = 1 , 2 , . . . , n - 1$ . Donc, 

$$
\sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) | \leqslant \sum_ {i = 1} ^ {n} \frac {2}{i ^ {\alpha / \beta}} \leqslant 2 \sum_ {i = 1} ^ {+ \infty} \frac {1}{i ^ {\alpha / \beta}} <   + \infty .
$$

I.2.6. On déduit immédiatement de la définition de $V ( f ; a , b )$ que, pour $x \in [ a , b ]$ 

$$
| f (x) | \leqslant | f (a) | + V (f; a, b).
$$

I.2.7. On déduit du problème précédent que les fonctions f et g sont bornées sur $[ a , b ]$ autrement dit, qu’il existe des constantes strictement positives $C$ et D telles que $| f ( x ) | < C$ et $| g ( x ) | < D$ sur $[ a , b ]$ . Si $h = f g$ alors pour toute partition de $[ a , b ]$ , on a 

$$
\begin{array}{c} \sum_ {i = 1} ^ {n} | h (x _ {i}) - h (x _ {i - 1}) | \leqslant C \sum_ {i = 1} ^ {n} | g (x _ {i}) - g (x _ {i - 1}) | + D \sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) | \\ \leqslant C V (g; a, b) + D V (f; a, b). \end{array}
$$

Pour prouver la seconde partie de l’énoncé, il sufit de montrer que si $f$ est à variation bornée sur $[ a , b ]$ et $\operatorname* { i n f } _ { x \in [ a , b ] } | f ( x ) | = c > 0$ , alors $\textstyle { \frac { 1 } { f } }$ est aussi à variation bornée sur $[ a , b ]$ . Pour toute partition de $[ a , b ]$ , on a 

$$
\sum_ {i = 1} ^ {n} \left| \frac {1}{f (x _ {i})} - \frac {1}{f (x _ {i - 1})} \right| = \sum_ {i = 1} ^ {n} \left| \frac {f (x _ {i}) - f (x _ {i - 1})}{f (x _ {i}) f (x _ {i - 1})} \right| \leqslant \frac {1}{c ^ {2}} V (f; a, b).
$$

I.2.8. Non. Considérez les fonctions 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \cos^ {2} \frac {\pi}{x} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

et $g ( y ) = \sqrt { y } , y \in [ 0 , 1 ]$ . Toutes deux sont à variation bornée sur $[ 0 , 1 ]$ (la dé- rivée $f ^ { \prime }$ est bornée sur [0 , 1] et g est croissante) et la composée $h ( x ) = g ( f ( x ) )$ est donnée par 

$$
h (x) = \left\{ \begin{array}{l l} x \left| \cos \frac {\pi}{x} \right| & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0. \end{array} \right.
$$

Pour voir que h n’est pas à variation bornée, on considère la partition 

$$
0 <   \frac {1}{n} <   \frac {1}{n - \frac {1}{2}} <   \frac {1}{n - 1} <   \dots <   \frac {1}{2} <   \frac {1}{2 - \frac {1}{2}} <   1
$$

et on remarque que 

$$
V (f; 0, 1) \geqslant \frac {2}{n} + \frac {2}{n - 1} + \dots + \frac {2}{2} + 1.
$$

I.2.9. Soit $g \colon [ a , b ] \longrightarrow [ c , d ]$ et $f \colon [ c , d ] \longrightarrow \mathbb { R }$ . Si f vérifie une condition de Lipschitz , il existe alors $L \ge 0$ (appelé constante de Lipschitz ) tel que $| f ( x ) - f ( y ) | \leqslant L | x - y |$ pour tout $x , y \in [ c , d ]$ . Donc, pour toute partition de [a , b], 

$$
\sum_ {i = 1} ^ {n} \left| f \left(g (x _ {i})\right) - f \left(g (x _ {i - 1})\right) \right| \leqslant L \sum_ {i = 1} ^ {n} \left| g (x _ {i}) - g (x _ {i - 1}) \right| \leqslant L V (g; a, b).
$$

I.2.10. Clairement, si $f$ est à variation bornée sur $[ a , b ]$ , il en est de même de $| f |$ et, d’après I.2.6, f est bornée. Puisque $x \mapsto x ^ { p }$ vérifie une condition de Lipschitz sur tout intervalle borné dans le domaine, la proposition découle du résultat du problème précédent. 

I.2.11. On observe d’abord que si $a = x _ { 0 } < x _ { 1 } < \cdots < x _ { n } = b $ alors $| f ( x _ { i } ) - f ( x _ { i - 1 } ) | = | | f ( x _ { i } ) | - | f ( x _ { i - 1 } ) | |$ dans le cas où $f ( x _ { i } )$ et $f ( x _ { i - 1 } )$ sont de même signe. Si ce n’est pas le cas, la continuité de f implique qu’il existe $\xi _ { i } \in \left] x _ { i - 1 } , x _ { i } \right[$ tel que $f ( \xi _ { i } ) = 0$ . On a alors 

$$
\begin{array}{l} | f (x _ {i}) - f (x _ {i - 1}) | = | f (x _ {i}) - f (\xi_ {i}) + f (\xi_ {i}) - f (x _ {i - 1}) | \\ \leqslant | f (x _ {i}) - f (\xi_ {i}) | + | f (\xi_ {i}) - f (x _ {i - 1}) | \\ = | | f (x _ {i}) | - | f (\xi_ {i}) | | + | | f (\xi_ {i}) | - | f (x _ {i - 1}) | |. \end{array}
$$

En conséquence, 

$$
\sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) | \leqslant 2 V (| f |; a, b).
$$

L’exemple suivant montre que la continuité est une hypothèse essentielle : 

$$
f (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in [ a, b ] \cap \mathbb {Q}, \\ - 1 & \text { si } x \in [ a, b ] \setminus \mathbb {Q}. \end{array} \right.
$$

## I.2.12. Puisque

$$
h (x) = \max \left\{f (x), g (x) \right\} = \frac {| f (x) - g (x) | + f (x) + g (x)}{2},
$$

le résultat découle du fait que la combinaison linéaire de deux fonctions à variation bornée est aussi à variation bornée et du fait que la valeur absolue d’une fonction à variation bornée est à variation bornée (voir I.2.10). 

I.2.13. 

(a) Puisque 

$$
\lim _ {x \to 0 ^ {+}} \frac {f (x) - f (0)}{x ^ {\alpha}} = \lim _ {x \to 0 ^ {+}} \frac {x ^ {- \alpha}}{- \ln x} = + \infty
$$

pour $\alpha > 0$ , on voit que f ne vérifie pas de condition de Hölder. Clairement, f est croissante sur $[ 0 , \frac { 1 } { 2 } ]$ et $\begin{array} { r } { V \left( f ; 0 , \frac { 1 } { 2 } \right) = \frac { 1 } { \ln { 2 } } } \end{array}$ 

(b) On prouve que f vérifie une condition de Hölder pour tout $0 < \alpha < 1$ Pour cela, on suppose d’abord que $x , x ^ { \prime } \in [ x _ { n + 1 } , x _ { n } ] \ ( x \neq x ^ { \prime } )$ et on pose $g ( x ) = 2 \left( \ln ^ { 2 } n \right) \left( x - x _ { n + 1 } \right)$ sur $[ x _ { n + 1 } , x _ { n } ]$ . On a alors 

$$
\frac {| f (x) - f (x ^ {\prime}) |}{| x - x ^ {\prime} | ^ {\alpha}} \leqslant \frac {| g (x) - g (x ^ {\prime}) |}{| x - x ^ {\prime} | ^ {\alpha}} = \frac {2 (\ln^ {2} n) | x - x ^ {\prime} |}{| x - x ^ {\prime} | ^ {\alpha}}
$$

$$
\leqslant \frac {2 \ln^ {2} n}{n ^ {1 - \alpha} \ln^ {2 (1 - \alpha)} n} \xrightarrow [ n \to + \infty ]{} 0.
$$

On en déduit qu’il existe un $C > 0$ tel que 

$$
\frac {| f (x) - f (x ^ {\prime}) |}{| x - x ^ {\prime} | ^ {\alpha}} \leqslant C.
$$

On suppose maintenant que $x < x ^ { \prime } , x \in \left[ x _ { n + 1 } , x _ { n } \right]$ et $x ^ { \prime } \in [ x _ { k + 1 } , x _ { k } ]$ où $n > k$ . On a alors 

$$
\begin{array}{l} \big | f (x) - f (x ^ {\prime}) \big | \leqslant | f (x) - f (x _ {n}) | + \big | f (x _ {k + 1}) - f (x ^ {\prime}) \big | \\ \quad \leqslant C   | x - x _ {n} | ^ {\alpha} + C   \big | x _ {k + 1} - x ^ {\prime} \big | ^ {\alpha} \\ \quad \leqslant 2 C   \max \big \{| x - x _ {n} | ^ {\alpha}, \big | x _ {k + 1} - x ^ {\prime} \big | ^ {\alpha} \big \} \\ \quad \leqslant 2 C   \big | x - x ^ {\prime} \big | ^ {\alpha}. \end{array}
$$

 <sub>Pour</sub> <sub>voir</sub> <sub>que</sub> <sub>f</sub> <sub>n’est</sub> <sub>pas</sub> <sub>à</sub> <sub>variation</sub> <sub>bornée,</sub> <sub>on</sub> <sub>prend</sub> <sub>la</sub> <sub>partition</sub> 

$$
0 <   x _ {n} <   \frac {x _ {n} + x _ {n - 1}}{2} <   x _ {n - 1} <   \dots <   x _ {3} <   \frac {x _ {3} + x _ {2}}{2} <   x _ {2}
$$

et on remarque que 

$$
V (f; 0, x _ {2}) \geqslant \frac {2}{n} + \frac {2}{n - 1} + \dots + \frac {2}{2} \xrightarrow [ n \to + \infty ]{} + \infty .
$$

I.2.14. Puisque $V ( f ; a , + \infty ) = \operatorname* { l i m } _ { b \to + \infty } V ( f ; a , b ) < + \infty$ , le théorème de Cauchy (voir, par exemple, I.1.37 (vol. II)) implique que, étant donné $\varepsilon > 0$ , il existe $M > a$ tel que 

$$
V (f; a, x) - V (f; a, x ^ {\prime}) = V (f; x, x ^ {\prime}) <   \varepsilon
$$

pour tous $x > x ^ { \prime } > M$ . Donc, 

$$
\left| f (x) - f \left(x ^ {\prime}\right) \right| \leqslant V (f; x, x ^ {\prime}) <   \varepsilon ,
$$

 <sub>ce</sub> <sub>qui,</sub> <sub>combiné</sub> <sub>avec</sub> <sub>le</sub> <sub>théorème</sub> <sub>de</sub> <sub>Cauchy,</sub> <sub>montre</sub> <sub>que</sub> $\operatorname* { l i m } _ { x \to + \infty } { f ( x ) }$ existe et est finie. 

Pour voir que l’implication réciproque est fausse, on considère la fonction $\begin{array} { r } { f ( x ) = \frac { | \sin x | } { x } , \bar { x } \geqslant 1 } \end{array}$ . Clairement, $\operatorname* { l i m } _ { x  + \infty } f ( x ) = 0$ et 

$$
V (f; 1, n \pi) \geqslant \sin 1 + \frac {4}{\pi} \left(\frac {1}{3} + \frac {1}{5} + \dots + \frac {1}{2 n - 1}\right) \xrightarrow [ n \to + \infty ]{} + \infty .
$$

I.2.15. Soit $\varepsilon > 0$ . On déduit de la définition de la variation totale $V ( f ; a , b )$ qu’il existe une partition, notons-la $P ^ { * } = \{ x _ { 0 } ^ { * } , x _ { 1 } ^ { * } , \ldots , x _ { n } ^ { * } \}$ , telle que 

$$
V (f, P ^ {*}) > V (f; a, b) - \frac {\varepsilon}{2}.
$$

Puisque $f$ est uniformément continue sur $[ a , b ]$ on choisit $\delta > 0$ assez petit pour que $| x - x ^ { \prime } | < \delta$ et on a alors 

$$
\left| f (x) - f (x ^ {\prime}) \right| <   \frac {\varepsilon}{4 m}.
$$

À partir d’une partition P de pas inférieur à $\delta ,$ on forme une partition $P _ { 1 }$ en adjoignant tous les points de $P ^ { * }$ . On a 

$$
V (f, P) \leqslant V (f, P _ {1}) \quad \text { et } \quad V (f, P ^ {*}) \leqslant V (f, P _ {1}).
$$

De plus, 

$$
V (f, P _ {1}) \leqslant V (f, P) + \frac {\varepsilon}{2}
$$

car $P _ { 1 }$ est obtenue à partir de $P$ en ajoutant au plus m nouveaux points et $V ( f , P )$ augmente donc au plus de $2 m \textstyle { \frac { \varepsilon } { 4 m } }$ . En conséquence, 

$$
V (f, P) \geqslant V (f, P _ {1}) - \frac {\varepsilon}{2} \geqslant V (f, P ^ {*}) - \frac {\varepsilon}{2} > V (f; a, b) - \varepsilon .
$$

I.2.16. Puisque $f$ est continue, il existe des points de $[ x _ { i - 1 } , x _ { i } ]$ où $f$ prend les valeurs $M _ { i }$ et $m _ { i }$ . Il est aussi clair que $| f ( x _ { i } ) - f ( x _ { i - 1 } ) | \leqslant M _ { i } - m _ { i }$ . Donc, pour toute partition $P$ 

$$
V (f; a, b) \geqslant W (f, P) \geqslant V (f, P).
$$

Le problème précédent implique que, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $V ( f ; a , b ) - V ( f , P ) < \varepsilon \mathrm { ~ s i ~ } \mu ( P ) < \delta$ . On en déduit que 

$$
0 \leqslant V (f; a, b) - W (f, P) \leqslant V (f; a, b) - V (f, P) <   \varepsilon .
$$

I.2.17. Il est clair que si $f = \alpha g _ { 1 } + \beta g _ { 2 }$ où $g _ { 1 } , \ g _ { 2 }$ sont à variation bornée, alors $V ( f ; a , b ) \leqslant \left| \alpha \right| V ( g _ { 1 } ; a , b ) + \left| \beta \right| V ( g _ { 2 } ; a , b )$ . Donc, pour $a \leqslant x < y \leqslant b .$ 

$$
\begin{array}{c} V (f; x, y) \leqslant V (p _ {1}; x, y) + V (q _ {1}; x, y) \\ = p _ {1} (y) - p _ {1} (x) + q _ {1} (y) - q _ {1} (x). \end{array}
$$

Par définition, 

$$
\begin{array}{c} p (y) - p (x) = \frac {1}{2} (v _ {f} (y) + f (y) - v _ {f} (x) - f (x)) \\ = \frac {1}{2} (V (f; x, y) + f (y) - f (x)). \end{array}
$$

On en déduit que 

$$
\begin{array}{l} p (y) - p (x) \leqslant \frac {1}{2} \left(p _ {1} (y) - p _ {1} (x) + q _ {1} (y) - q _ {1} (x) + p _ {1} (y) - q _ {1} (y) - p _ {1} (x) + q _ {1} (x)\right) \\ = p _ {1} (y) - p _ {1} (x). \end{array}
$$

Ceci implique immédiatement $V ( p ; a , b ) \leqslant V ( p _ { 1 } ; a , b )$ . On tire une conclusion analogue pour q et $q _ { 1 }$ 

I.2.18. Puisque f est à variation bornée, elle est majorée, par exemple par $M > 0$ . Soit $F ( x ) = \ln x , x \in [ m , M ]$ . F vérifie une condition de Lipschitz car $F ^ { \prime }$ est bornée sur $[ m , M ]$ . Il découle du résultat de I.2.9 que $F \circ f = \ln f$ est à variation bornée sur $[ a , b ]$ . D’après le théorème 1, 

$$
\ln f = p - q,
$$

où $p$ et $q$ sont croissantes sur $[ a , b ]$ . On peut donc prendre $g = e ^ { p } \operatorname { e t } h = e ^ { q }$ 

I.2.19. 

(a) On a 

$$
v _ {f} (x) = \left\{ \begin{array}{l l} f (x) + 2 & \text {si} x \in [ - 1, 0 ], \\ 2 - f (x) & \text {si} x \in \left[ 0, \frac {\sqrt {3}}{3} \right], \\ f (x) + 2 + \frac {4 \sqrt {3}}{9} & \text {si} x \in \left[ \frac {\sqrt {3}}{3}, 1 \right]. \end{array} \right.
$$

Donc, 

$$
p (x) = \left\{ \begin{array}{l l} f (x) + 2 & \text {si} x \in [ - 1, 0 ], \\ 2 & \text {si} x \in \left[ 0, \frac {\sqrt {3}}{3} \right], \\ f (x) + 2 + \frac {2 \sqrt {3}}{9} & \text {si} x \in \left[ \frac {\sqrt {3}}{3}, 1 \right] \end{array} \right.
$$

et 

$$
q (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in [ - 1, 0 ], \\ - f (x) & \text {si} x \in \left[ 0, \frac {\sqrt {3}}{3} \right], \\ \frac {2 \sqrt {3}}{9} & \text {si} x \in \left[ \frac {\sqrt {3}}{3}, 1 \right]. \end{array} \right.
$$

(b) On vérifie facilement que 

$$
v _ {f} (x) = \left\{ \begin{array}{l l} 1 - \cos x & \text {si} x \in [ 0, \pi ], \\ \cos x + 3 & \text {si} x \in [ \pi , 2 \pi ], \end{array} \right.
$$

$$
p (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in [ 0, \pi ], \\ \cos x + 1 & \text {si} x \in [ \pi , 2 \pi ], \end{array} \right.
$$

et 

$$
q (x) = \left\{ \begin{array}{l l} 1 - \cos x & \text { si } x \in [ 0, \pi ], \\ 2 & \text { si } x \in [ \pi , 2 \pi ]. \end{array} \right.
$$

(c) On a 

$$
v _ {f} (x) = \left\{ \begin{array}{l l} x & \text {si} x \in [ 0, 1 [, \\ 1 + x & \text {si} x \in [ 1, 2 [, \\ 2 + x & \text {si} x \in [ 2, 3 [, \\ 6 & \text {si} x = 3, \end{array} \right.
$$

et 

$$
p (x) = x \quad \mathrm{et} \quad q (x) = [ x ].
$$

I.2.20. Soit $x _ { 0 } ~ \in ~ [ a , b [$ et $\operatorname* { l i m } _ { x \to x _ { 0 } ^ { + } } f ( x ) = f ( x _ { 0 } ^ { + } ) = f ( x _ { 0 } )$ . Il sufit de prouver que lim $V ( f ; x _ { 0 } , x ) = 0$ Étant donné $\varepsilon > 0$ , il existe $\zeta > x _ { 0 }$ tel que $x {  } x _ { 0 } ^ { + }$ $| f ( x ) - f ( x _ { 0 } ) | < { \frac { \varepsilon } { 2 } }$ si $x _ { 0 } < x < \zeta$ . La définition de la variation totale implique $\mathrm { { q u } \mathrm { { i l } } }$ existe une partition $x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b$ telle que 

$$
V (f; x _ {0}, b) \leqslant | f (x _ {1}) - f (x _ {0}) | + \dots + | f (x _ {n}) - f (x _ {n - 1}) | + \frac {\varepsilon}{2}.
$$

Donc, pour $x _ { 0 } < x <$ min $\{ x _ { 1 } , \zeta \}$ , on a 

$$
\begin{array}{c} V (f; x _ {0}, b) \leqslant | f (x) - f (x _ {0}) | + | f (x _ {1}) - f (x) | \\ + \dots + | f (x _ {n}) - f (x _ {n - 1}) | + \frac {\varepsilon}{2} \leqslant \varepsilon + V (f; x, b), \end{array}
$$

ce qui implique $\operatorname* { l i m } _ { x \to x _ { 0 } ^ { + } } V ( f ; x _ { 0 } , x ) = 0$ . La seconde partie de l’énoncé se démontre de façon semblable. 

On remarquera ici qu’une fonction f à variation bornée est continue en $x _ { 0 }$ si et seulement si $v _ { f }$ est continue en $x _ { 0 }$ . Par rapport à ce que nous avons prouvé, il sufit de montrer que si $v _ { f }$ est continue en $x _ { 0 }$ , il en est de même de f. Ceci se déduit immédiatement de $| f ( x ) - f ( x _ { 0 } ) | \leqslant | v _ { f } ( x ) - v _ { f } ( x _ { 0 } ) |$ 

I.2.21. D’après le théorème 1, la fonction f peut s’écrire comme la différence de deux fonctions croissantes, soit $f = p - q$ . Puisque l’ensemble des points de discontinuité d’une fonction croissante est au plus dénombrable (voir, par exemple, I.2.29 (vol. II)), il en est de même pour une fonction à variation bornée. On remarque aussi $\mathrm { \ q u ' e n }$ tout point $x _ { n }$ de discontinuité de $f _ { i }$ les limites à gauche et à droite existent (voir, par exemple, I.1.35 (vol. II)) et la fonction s est donc bien définie. Le résultat de I.2.20 implique qu’en tout point où f est continue, les fonctions p et q le sont aussi. En conséquence, tous les points de discontinuité de p et q sont contenus dans $\{ x _ { n } \}$ . Il sufit de montrer que les fonctions $g _ { p } = p - s _ { p }$ et $g _ { q } = q - s _ { q } ,$ où $s _ { p }$ et $s _ { q }$ sont respectivement les fonctions de saut de p et q sont continues. Pour $a \leqslant x < b .$ , on a 

$$
s _ {p} \left(x ^ {+}\right) = p \left(a ^ {+}\right) - p (a) + \sum_ {x _ {n} \leqslant x} \left(p \left(x _ {n} ^ {+}\right) - p \left(x _ {n} ^ {-}\right)\right)
$$

car lim $p \left( x ^ { - } \right) = p \left( x ^ { + } \right)$ (voir, par exemple, I.1.36(a) (vol. II)). Il s’ensuit t x<sup>+</sup> que $p \left( x ^ { + } \right) - p ( x ) = s _ { p } ( x ^ { + } ) - s _ { p } ( x )$ prouvant ainsi que $g _ { p } ( x ^ { + } ) = g _ { p } ( x )$ . De plus, pour $a < x \leqslant b _ { \cdot }$ 

$$
s _ {p} \left(x ^ {-}\right) = p \left(a ^ {+}\right) - p (a) + \sum_ {x _ {n} <   x} \left(p \left(x _ {n} ^ {+}\right) - p \left(x _ {n} ^ {-}\right)\right),
$$

ce qui donne $g _ { p } ( x ^ { - } ) = g _ { p } ( x )$ . 

On a prouvé de cette façon que toute fonction à variation bornée peut s’écrire comme la somme de sa fonction de saut et d’une fonction continue. 

I.2.22. D’après le théorème 1, $f ( x ) - f ( a ) = p ( x ) - q ( x )$ , où p et q sont les fonctions de variation positive et négative de f. Les fonctions p et q sont Riemann-intégrables (voir I.1.21) sur [a , b] et 

$$
\int_ {a} ^ {b} f (x) d x = f (a) (b - a) + \int_ {a} ^ {b} p (x) d x - \int_ {a} ^ {b} q (x) d x.
$$

Pour prouver la proposition, il sufit de démontrer que si p est croissante sur [a , b], il en est de même de g définie par 

$$
g (a) = 0 \quad \text { et } \quad g (x) = \frac {1}{x - a} \int_ {a} ^ {x} p (t)   d t, \quad x \in ] a  , b ].
$$

En efet, si $a < x < y \leqslant b$ , alors 

$$
\begin{array}{l} g (y) - g (x) = \frac {1}{y - a} \int_ {a} ^ {y} p (t) d t - \frac {1}{x - a} \int_ {a} ^ {x} p (t) d t \\ \qquad = \frac {x - y}{(x - a) (y - a)} \int_ {a} ^ {x} p (t) d t + \frac {1}{y - a} \int_ {x} ^ {y} p (t) d t \\ \qquad \geqslant \frac {x - y}{(x - a) (y - a)} \int_ {a} ^ {x} p (t) d t + \frac {1}{y - a} \int_ {x} ^ {y} p (x) d t \\ \qquad = \frac {x - y}{(x - a) (y - a)} \int_ {a} ^ {x} (p (x) - p (t)) d t \geqslant 0. \end{array}
$$

I.2.23. Supposons que $| f ( x ^ { \prime } ) - f ( x ^ { \prime \prime } ) | \leqslant L | x ^ { \prime } - x ^ { \prime \prime } |$ pour $x ^ { \prime } , x ^ { \prime \prime } \in [ a , b ]$ . Si $x ^ { \prime } = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = x ^ { \prime \prime }$ , alors 

$$
\sum_ {i = 1} ^ {n} | f (x _ {i}) - f (x _ {i - 1}) | \leqslant \sum_ {i = 1} ^ {n} L (x _ {i} - x _ {i - 1}) = L (x ^ {\prime \prime} - x ^ {\prime}).
$$

En prenant la borne supérieure sur l’ensemble des partitions de $[ x ^ { \prime } , x ^ { \prime \prime } ]$ on obtient 

$$
v _ {f} (x ^ {\prime \prime}) - v _ {f} (x ^ {\prime}) = V (f; x ^ {\prime}, x ^ {\prime \prime}) \leqslant L (x ^ {\prime \prime} - x ^ {\prime}).
$$

I.2.24. D’après le théorème 1, $f = p - q ,$ où p et q sont monotones sur $[ a , b ]$ . Les limites à gauche et à droite de f existent donc en tout point de $[ a , b ]$ (voir, par exemple, I.1.35 (vol. II)). Supposons, contrairement à ce qu’afirme l’énoncé, que $x _ { 0 }$ est un point de discontinuité de f. Si $f ( x _ { 0 } ^ { + } ) - f ( x _ { 0 } ^ { - } ) = d > 0$ alors par définition d’une limite à gauche ou à droite, il existe $\delta > 0$ tel que 

$$
f (x) <   f (x _ {0} ^ {-}) + \frac {d}{3} \quad \text { pour } \quad x \in ] x _ {0} - \delta , x _ {0} [
$$

et 

$$
f (x) > f \left(x _ {0} ^ {+}\right) - \frac {d}{3} \quad \text { pour } \quad x \in ] x _ {0}, x _ {0} + \delta [.
$$

Si $\begin{array} { r l r } { y } & { \in } & { \left[ f ( x _ { 0 } ^ { - } ) + \frac { d } { 3 } , f ( x _ { 0 } ^ { + } ) - \frac { d } { 3 } \right] \setminus \{ f ( x _ { 0 } ) \} \subset [ f ( x _ { 1 } ) , f ( x _ { 2 } ) ] \setminus \{ f ( x _ { 0 } ) \} } \end{array}$ , avec $x _ { 1 } \ \in \ ] x _ { 0 } - \delta , x _ { 0 } [$ et $x _ { 2 } \in ] x _ { 0 } , x _ { 0 } + \delta [ ,$ il n’existe alors pas de $x \ \in \ \left] x _ { 1 } , x _ { 2 } \right[$ tel que $f ( x ) \ = \ y$ , contradiction. Un raisonnement semblable s’applique si $f ( x _ { 0 } ^ { + } ) = f ( x _ { 0 } ^ { - } ) \neq f ( x _ { 0 } )$ 

La dérivée $f ^ { \prime }$ vérifiant la propriété des valeurs intermédiaires (voir, par exemple, II.2.31 (vol. II)), la seconde partie de l’énoncé suit immédiatement. 

I.2.25. Pour $x \in [ a , b ]$ , soit $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ une partition de $[ a , x ]$ Puisque $f ^ { \prime }$ est continue sur $[ a , b ]$ , les résultats de I.2.15 et I.1.26 impliquent 

$$
\begin{array}{l} v _ {f} (x) = \lim _ {\mu (P) \to 0} \sum_ {k = 1} ^ {n} | f (x _ {k}) - f (x _ {k - 1}) | \\ \qquad = \lim _ {\mu (P) \to 0} \sum_ {k = 1} ^ {n} \left| \int_ {x _ {k - 1}} ^ {x _ {k}} f ^ {\prime} (t)   d t \right| \\ \qquad = \lim _ {\mu (P) \to 0} \sum_ {k = 1} ^ {n} \left| f ^ {\prime} (t _ {k}) \right| (x _ {k} - x _ {k - 1}) = \int_ {a} ^ {x} \left| f ^ {\prime} (t) \right| d t. \end{array}
$$

I.2.26. Clairement, il existe $M > 0$ tel que $| f ( x ) | \leqslant M$ pour $x \in [ a , b ]$ . De plus, pour $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b$ en utilisant la première formule de la moyenne (voir I.1.26), on obtient 

$$
\begin{array}{l} \sum_ {i = 1} ^ {n} | F (x _ {i}) - F (x _ {i - 1}) | = \sum_ {i = 1} ^ {n} \left| \int_ {a} ^ {x _ {i}} f (t) d \alpha (t) - \int_ {a} ^ {x _ {i - 1}} f (t) d \alpha (t) \right| \\ \qquad = \sum_ {i = 1} ^ {n} \left| \int_ {x _ {i - 1}} ^ {x _ {i}} f (t) d \alpha (t) \right| \\ \qquad = \sum_ {i = 1} ^ {n} | f (\xi_ {i}) (\alpha (x _ {i}) - \alpha (x _ {i - 1})) | \\ \qquad \leqslant M (\alpha (b) - \alpha (a)). \end{array}
$$

Il s’ensuit que $V ( f ; a , b ) \leqslant M ( \alpha ( b ) - \alpha ( a ) )$ . 

I.2.27. Si lim $V ( f _ { n } ; a , b ) = + \infty$ , l’inégalité est évidente. On suppose donc n + que lim $V ( f _ { n } ; a , b ) = l < + \infty$ . Étant donné $\varepsilon > 0$ , il existe alors une sousn + suite $\{ n _ { k } \}$ telle que $V ( f _ { n _ { k } } ; a , b ) ~ < ~ l + \varepsilon$ On a donc, pour toute partition $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b ,$ 

$$
\sum_ {i = 1} ^ {n} \left| f _ {n _ {k}} (x _ {i}) - f _ {n _ {k}} (x _ {i - 1}) \right| <   l + \varepsilon .
$$

En faisant tendre k vers + , on obtient 

$$
\sum_ {i = 1} ^ {n} \left| f (x _ {i}) - f (x _ {i - 1}) \right| \leqslant l + \varepsilon
$$

et l’inégalité voulue suit. 

I.2.28. Puisque les séries $\sum _ { n = 1 } ^ { + \infty } a _ { n }$ et $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sont absolument convergentes, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que 

$$
\sum_ {n = n _ {0}} ^ {+ \infty} | a _ {n} | <   \varepsilon \quad \text {et} \quad \sum_ {n = n _ {0}} ^ {+ \infty} | b _ {n} | <   \varepsilon .
$$

Si $\textit { x } \neq \textit { x } _ { k }$ pour $k ~ \in ~ \mathbb { N } ^ { * }$ , il existe alors $\delta \ > \ 0$ tel $\mathrm { \ q u ^ { \prime } i l }$ n’existe pas de $x _ { n } \in ] x - \delta , x + \delta [$ pour $n < n _ { 0 }$ . Il s’ensuit que, pour $x - \delta < y < x .$ 

$$
| f (y) - f (x) | \leqslant \sum_ {y <   x _ {n} \leqslant x} | a _ {n} | + \sum_ {y \leqslant x _ {n} <   x} | b _ {n} | <   2 \varepsilon .
$$

De même, $| f ( y ) - f ( x ) | < 2 \varepsilon$ pour $x < y < x + \delta$ Donc f est continue en tout point $x \neq x _ { k }$ 

On remarque maintenant que 

$$
f (x _ {k}) = \sum_ {x _ {n} \leqslant x _ {k}} a _ {n} + \sum_ {x _ {n} <   x _ {k}} b _ {n} \quad \text {et} \quad f (x _ {k} ^ {-}) = \sum_ {x _ {n} <   x _ {k}} a _ {n} + \sum_ {x _ {n} <   x _ {k}} b _ {n}.
$$

En efet, si $\delta \ = \ \operatorname* { m i n } \left\{ \left| x _ { n } - x _ { k } \right| : n \leqslant n _ { 0 } , n \neq k \right\}$ , il n’existe alors pas de $x _ { n } \in \left] x _ { k } - \delta , x _ { k } \right[$ pour $n \leqslant n _ { 0 }$ et on a donc, pour $x _ { k } - \delta < x < x _ { k }$ 

$$
\left| f (x) - \left(\sum_ {x _ {n} <   x _ {k}} a _ {n} + \sum_ {x _ {n} <   x _ {k}} b _ {n}\right) \right| = \left| \sum_ {x <   x _ {n} <   x _ {k}} a _ {n} + \sum_ {x \leqslant x _ {n} <   x _ {k}} b _ {n} \right| <   2 \varepsilon .
$$

Donc, $f ( x _ { k } ) - f ( x _ { k } ^ { - } ) = a _ { k }$  <sub>.</sub> <sub>On</sub> <sub>prouve</sub> <sub>de</sub> <sub>façon</sub> <sub>complètement</sub> <sub>semblable</sub> <sub>que</sub> $f ( x _ { k } ^ { + } ) - f ( x _ { k } ) = b _ { k }$ 

On montre pour finir que 

$$
V (f; 0, 1) = \sum_ {n = 1} ^ {+ \infty} \left(| a _ {n} | + | b _ {n} |\right).
$$

Pour cela, on prend une partition $0 = t _ { 0 } < t _ { 1 } < \cdot \cdot \cdot < t _ { n } = 1$ . On a alors 

$$
\begin{array}{c} \sum_ {k = 1} ^ {n} | f (t _ {k}) - f (t _ {k - 1}) | = \sum_ {k = 1} ^ {n} \left| \sum_ {t _ {k - 1} <   x _ {n} \leqslant t _ {k}} a _ {n} + \sum_ {t _ {k - 1} \leqslant x _ {n} <   t _ {k}} b _ {n} \right| \\ \leqslant \sum_ {n = 1} ^ {+ \infty} | a _ {n} | + \sum_ {n = 1} ^ {+ \infty} | b _ {n} |. \end{array}
$$

On en déduit que 

$$
V (f; 0, 1) \leqslant \sum_ {n = 1} ^ {+ \infty} \left(| a _ {n} | + | b _ {n} |\right).
$$

Pour montrer l’inégalité opposée, on fixe arbitrairement N et on suppose, sans perte de généralité, que $x _ { 1 } < x _ { 2 } < \dots < x _ { N }$ . Puisque $f ( x _ { k } ) - f ( x _ { k } ^ { - } ) = a _ { k }$ et $f ( x _ { k } ^ { + } ) - f ( x _ { k } ) = b _ { k }$ , étant donné $\varepsilon > 0$ , il existe $x _ { k } ^ { \prime } , x _ { k } ^ { \prime \prime }$ tels que 

$$
x _ {k - 1} <   x _ {k} ^ {\prime} <   x _ {k} <   x _ {k} ^ {\prime \prime} <   x _ {k + 1} ^ {\prime} <   x _ {k + 1},
$$

$k = 1 , \ldots , N - 1$ (où l’on suppose que $x _ { 0 } = 0 )$ et 

$$
\left| f (x _ {k}) - f (x _ {k} ^ {\prime}) \right| > | a _ {k} | - \frac {\varepsilon}{2 N}, \quad \left| f (x _ {k} ^ {\prime \prime}) - f (x _ {k}) \right| > | b _ {k} | - \frac {\varepsilon}{2 N}.
$$

En prenant la partition 

$$
t _ {0} = 0 <   t _ {1} = x _ {1} ^ {\prime} <   t _ {2} = x _ {1} <   t _ {3} = x _ {1} ^ {\prime \prime} <   t _ {4} = x _ {2} ^ {\prime} <   \dots <   t _ {3 N + 2} = 1,
$$

on obtient 

$$
\begin{array}{l} \sum_ {k = 1} ^ {3 N + 2} | f (t _ {k}) - f (t _ {k - 1}) | \geqslant \sum_ {k = 1} ^ {N} \left| f (x _ {k}) - f (x _ {k} ^ {\prime}) \right| + \sum_ {k = 1} ^ {N} \left| f (x _ {k} ^ {\prime \prime}) - f (x _ {k}) \right| \\ > \sum_ {k = 1} ^ {N} \big (| a _ {k} | + | b _ {k} | \big) - \varepsilon ; \end{array}
$$

$\varepsilon > 0$ étant pris arbitrairement, on a 

$$
V (f; 0, 1) \geqslant \sum_ {k = 1} ^ {N} \left(| a _ {k} | + | b _ {k} |\right).
$$

On obtient l’inégalité cherchée en faisant tendre N vers $+ \infty$ . 

## I.3. D’autres propriétés de l’intégrale de Riemann-Stieltjes

I.3.1. On a $\alpha ( x ) = \alpha _ { 1 } ( x ) - \alpha _ { 2 } ( x )$ , où 

$$
\alpha_ {1} (x) = \left\{ \begin{array}{l l} 0 & \text {si} x = - 1, \\ 1 & \text {si} x \in ] - 1, 3 ], \end{array} \right. \quad \text {et} \quad \alpha_ {2} (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in [ - 1, 2 [, \\ 2 & \text {si} x \in [ 2, 3 ]. \end{array} \right.
$$

On obtient donc, d’après le résultat de I.1.24, 

$$
\int_ {- 1} ^ {3} x d \alpha (x) = \int_ {- 1} ^ {3} x d \alpha_ {1} (x) - \int_ {- 1} ^ {3} x d \alpha_ {2} (x) = - 1 \times 1 - 2 \times 2 = - 5.
$$

I.3.2. Une intégration par parties et le théorème 3 donnent 

$$
\begin{array}{l} \left| \int_ {0} ^ {2 \pi} f (x) \cos n x d x \right| = \left| \int_ {0} ^ {2 \pi} f (x) d \left(\frac {\sin n x}{n}\right) \right| \\ = \left| \frac {- 1}{n} \int_ {0} ^ {2 \pi} \sin n x d f (x) \right| \\ \leqslant \frac {1}{n} \int_ {0} ^ {2 \pi} | \sin n x | d v _ {f} (x) \leqslant \frac {V (f ; 0 , 2 \pi)}{n}. \end{array}
$$

I.3.3. Puisque $f$ est continue sur $[ a , b ]$ , il existe $M > 0$ tel que $| f ( x ) | \leqslant M$ $x \in [ a , b ]$ . On suppose d’abord que α est croissante sur $[ a , b ]$ . Pour une partition $P : a = x _ { 0 } < x _ { 1 } < \cdots < x _ { n } = b .$ soit $\xi _ { i }$ un réel défini par la première formule de la moyenne : 

$$
\int_ {x _ {i - 1}} ^ {x _ {i}} f (x) d \alpha (x) = f (\xi_ {i}) \left(\alpha (x _ {i}) - \alpha (x _ {i - 1})\right).\tag{1}
$$

On déduit de I.2.26 que $\beta$ est à variation bornée sur $[ a , b ]$ . Soit $\beta = \beta _ { 1 } - \beta _ { 2 }$ une décomposition de $\beta$ en la diférence de deux fonctions croissantes. Puisque $f$ et $g$ sont continues, on peut appliquer le résultat de I.1.10. Il s’ensuit que 

$$
\int_ {a} ^ {b} f (x) g (x) d \alpha (x) = \lim _ {\mu (P) \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}) g (\xi_ {i}) \left(\alpha (x _ {i}) - \alpha (x _ {i - 1})\right),
$$

les $\xi _ { i }$ étant définis comme en (1). En conséquence, 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) g (x)   d \alpha (x) = \lim _ {\mu (P) \to 0} \sum_ {i = 1} ^ {n} g (\xi_ {i}) \int_ {x _ {i - 1}} ^ {x _ {i}} f (x)   d \alpha (x) \\ \qquad = \lim _ {\mu (P) \to 0} \sum_ {i = 1} ^ {n} g (\xi_ {i})   (\beta (x _ {i}) - \beta (x _ {i - 1})) \\ \qquad = \lim _ {\mu (P) \to 0} \sum_ {i = 1} ^ {n} g (\xi_ {i})   (\beta_ {1} (x _ {i}) - \beta_ {1} (x _ {i - 1})) \\ \qquad - \lim _ {\mu (P) \to 0} \sum_ {i = 1} ^ {n} g (\xi_ {i})   (\beta_ {2} (x _ {i}) - \beta_ {2} (x _ {i - 1})) \\ \qquad = \int_ {a} ^ {b} g (x)   d \beta_ {1} (x) - \int_ {a} ^ {b} g (x)   d \beta_ {2} (x) \\ \qquad = \int_ {a} ^ {b} g (x)   d \beta (x). \end{array}
$$

I.3.4. Puisque $\sum _ { n = 1 } ^ { + \infty } c _ { n }$ converge, étant donné $\varepsilon > 0$ , il existe N tel que 

$$
\sum_ {n = N + 1} ^ {+ \infty} c _ {n} <   \varepsilon .
$$

Si on pose 

$$
\alpha_ {1} (x) = \sum_ {n = 1} ^ {N} c _ {n} \rho (x - x _ {n}) \quad \text { et } \quad \alpha_ {2} (x) = \alpha (x) - \alpha_ {1} (x),
$$

on a alors, d’après le résultat de I.1.2, 

$$
\int_ {0} ^ {1} f d \alpha_ {1} = \sum_ {n = 1} ^ {N} c _ {n} f (x _ {n}).
$$

De plus, 

$$
V (\alpha_ {2}; 0, 1) = \sum_ {n = N + 1} ^ {+ \infty} c _ {n} <   \varepsilon
$$

et, en conséquence, d’après le théorème 3, 

$$
\left| \int_ {0} ^ {1} f d \alpha - \int_ {0} ^ {1} f d \alpha_ {1} \right| = \left| \int_ {0} ^ {1} f d \alpha_ {2} \right| \leqslant M V (\alpha_ {2}; 0, 1) <   M \varepsilon
$$

où $M = \operatorname* { s u p } _ { x \in [ 0 , 1 ] } | f ( x ) |$ . 

I.3.5. En prenant $f ( x ) \equiv 1$ , on voit que $\alpha ( b ) = \alpha ( a )$ . On définit maintenant $f$ pour $a < u < v < b$ en posant 

$$
f (x) = \left\{ \begin{array}{l l} 1 & \text {si} x \in [ a, u [, \\ - 1 & \text {si} x \in [ v, b ], \\ l (x) & \text {si} x \in [ u, v ], \end{array} \right.
$$

où $l ( x )$ est une fonction afine telle que $l ( u ) = 1 \mathrm { e t } l ( v ) = - 1$ . On a alors 

$$
0 = \int_ {a} ^ {b} f (x) d \alpha (x) = \alpha (u) - \alpha (a) + \int_ {u} ^ {v} l (x) d \alpha (x) - \alpha (b) + \alpha (v),
$$

ou, de façon équivalente, 

$$
\alpha (u) + \alpha (v) - 2 \alpha (a) = - \int_ {u} ^ {v} l (x) d \alpha (x).\tag{1}
$$

De plus, 

$$
\int_ {u} ^ {v} l (x) d \alpha (x) = \int_ {u} ^ {v} l (x) d p (x) - \int_ {u} ^ {v} l (x) d q (x),
$$

où $p$ et $q$ sont croissantes et continues sur $[ a , b ]$ (voir I.2.20). En utilisant la première formule de la moyenne, on obtient, par la continuité de $p _ { \mathrm { { i } } }$ 

$$
\lim _ {v \to u ^ {+}} \int_ {u} ^ {v} l (x) d p (x) = \lim _ {v \to u ^ {+}} l (c) (p (v) - p (u)) = 0.
$$

Il s’ensuit que 

$$
\lim _ {v \to u ^ {+}} \int_ {u} ^ {v} l (x) d \alpha (x) = 0.
$$

Ceci, combiné avec (1), montre que $2 \alpha ( u ) = 2 \alpha ( a )$ 

I.3.6. Pour $\textstyle 0 < u < { \frac { \pi } { 2 } } < v < \pi$ , on a 

$$
\begin{array}{l} 0 = \int_ {0} ^ {\pi} (1 - \sin x) d \alpha (x) \\ = \int_ {0} ^ {u} (1 - \sin x) d \alpha (x) + \int_ {u} ^ {v} (1 - \sin x) d \alpha (x) \\ \quad + \int_ {v} ^ {\pi} (1 - \sin x) d \alpha (x). \end{array}
$$

Puisque α est croissante, chacun des termes de l’égalité précédente est positif, ce qui implique 

$$
\int_ {0} ^ {u} (1 - \sin x) d \alpha (x) = 0 \quad \text { et } \quad \int_ {v} ^ {\pi} (1 - \sin x) d \alpha (x) = 0.
$$

Il découle alors de la première formule de la moyenne (voir I.1.26) que $\alpha ( u ) = \alpha ( 0 )$ et $\alpha ( v ) = \alpha ( \pi )$ 

I.3.7. En prenant $f ( x ) \equiv 1$ , on voit que $\alpha ( 1 ) - \alpha ( 0 ) = 1$ . Pour $0 < u < v < 1$ on définit 

$$
f _ {1} (x) = \left\{ \begin{array}{l l} \frac {1}{u}   x & \text {si} x \in [ 0, u ], \\ 1 & \text {si} x \in [ u, v ], \\ \frac {- 1}{1 - v}   (x - 1) & \text {si} x \in [ v, 1 ]. \end{array} \right.
$$

On a alors 

$$
\begin{array}{c} \int_ {0} ^ {1} f _ {1} (x) d \alpha (x) = \int_ {0} ^ {u} \frac {1}{u} x d \alpha (x) + (\alpha (v) - \alpha (u)) \\ + \int_ {v} ^ {1} \frac {- 1}{1 - v} (x - 1) d \alpha (x) = 0. \end{array}
$$

Chacun des termes dans l’égalité précédente s’annule donc. Ceci donne alors $\alpha ( u ) = \alpha ( v )$ pour $u , v \in ] 0 , 1 [$ Considérons maintenant, pour $0 < v < 1$ , la fonction $f _ { 2 }$ donnée par 

$$
f _ {2} (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in [ 0, v ], \\ \frac {- 1}{1 - v} (x - 1) & \text { si } x \in [ v, 1 ]. \end{array} \right.
$$

D’après les hypothèses, 

$$
\alpha (v) - \alpha (0) + \int_ {v} ^ {1} f _ {2} (x) d \alpha (x) = \frac {1}{2}.
$$

Puisque $\alpha ( u ) = \alpha ( v )$ pour $u , v \in ] 0 , 1 [ ,$ , on obtient 

$$
\int_ {v} ^ {1} f _ {2} (x) d \alpha (x) = f _ {2} (1) \left(\alpha (1) - \alpha (1 ^ {-})\right) = 0.
$$

Il s’ensuit que $\begin{array} { r } { \alpha ( v ) = \alpha ( 0 ) + \frac { 1 } { 2 } } \end{array}$ pour $0 < v < 1$ . En conclusion, 

$$
\alpha (x) = \left\{ \begin{array}{l l} \alpha (0) & \text { si } x = 0, \\ \alpha (0) + \frac {1}{2} & \text { si } x \in ] 0, 1 [, \\ \alpha (0) + 1 & \text { si } x = 1. \end{array} \right.
$$

I.3.8. On considère la fonction 

$$
\alpha (x) = \left\{ \begin{array}{l l} \alpha (a) & \text { si } x \in [ a, u [, \\ \alpha (b) & \text { si } x \in ] u, b ], \end{array} \right.
$$

où $\alpha ( a ) < \alpha ( b )$ . On a alors 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (u) (\alpha (b) - \alpha (a)),
$$

ce qui, combiné avec l’hypothèse, donne $f ( u ) = 1$ pour $u \in ] a , b [$ . On voit que $f ( a ) = f ( b ) = 1$ car f est continue sur $[ a , b ]$ 

I.3.9. Puisque $\alpha = p - q$ , où $p$ et $q$ sont croissantes, il sufit de prouver que $f \in \mathcal { R } ( { \boldsymbol { p } } )$ si $f _ { n } \in \mathcal { R } ( p ) , n \in \mathbb { N } ^ { * }$ , et 

$$
\int_ {a} ^ {b} f (x) d p (x) = \lim _ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x) d p (x).
$$

$\mathrm { L a }$ convergence uniforme de $\{ f _ { n } \}$ signifie que 

$$
\sup _ {x \in [ a, b ]} | f _ {n} (x) - f (x) | = d _ {n} \xrightarrow [ n \to + \infty ]{} 0.
$$

Donc, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que 

$$
d _ {n} (p (b) - p (a)) <   \frac {\varepsilon}{3} \quad \text { pour } \quad n \geqslant n _ {0}.
$$

D’après le théorème 1 de la section I.1, il existe une partition $P$ telle que 

$$
U (P, f _ {n _ {0}}, p) - L (P, f _ {n _ {0}}, p) <   \frac {\varepsilon}{3}.
$$

De plus, on a 

$$
U (P, f, p) \leqslant U (P, f _ {n _ {0}}, p) + \frac {\varepsilon}{3}
$$

et 

$$
L (P, f, p) \geqslant L (P, f _ {n _ {0}}, p) - \frac {\varepsilon}{3}.
$$

On voit donc que $f \in \mathcal { R } ( { \boldsymbol { p } } )$ . On remarque alors que, pour $n \geqslant n _ { 0 }$ 

$$
\begin{array}{c} \left| \int_ {a} ^ {b} f _ {n} (x)   d p (x) - \int_ {a} ^ {b} f (x)   d p (x) \right| \leqslant \int_ {a} ^ {b} | f _ {n} (x) - f (x) |   d p (x) \\ \leqslant \int_ {a} ^ {b} d _ {n}   d p (x) <   \frac {\varepsilon}{3}. \end{array}
$$

I.3.10. On remarque que $\operatorname* { l i m } _ { n  + \infty } n x ( 1 - x ^ { 2 } ) ^ { n } = 0$ pour $x \in [ 0 , 1 ]$ mais la convergence n’est pas uniforme sur [0, 1] et le résultat du problème précédent ne peut pas s’appliquer. On a 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} n x (1 - x ^ {2}) ^ {n} = \lim _ {n \to + \infty} \frac {n}{2 (n + 1)} = \frac {1}{2}.
$$

I.3.11. Comme dans le problème précédent, on ne peut pas appliquer le ré- sultat de I.3.9 car $\{ x ^ { n } \}$ ne converge pas uniformément sur [0 , 1]. Soit $\alpha = p { - } q$ $p$ et $q$ étant croissantes sur [0 , 1]. Pour $\varepsilon \in ] 0 , 1 [$ , on a 

$$
0 \leqslant \int_ {0} ^ {\varepsilon} x ^ {n} d p (x) \leqslant \varepsilon^ {n} (p (\varepsilon) - p (0)) \xrightarrow [ n \to + \infty ]{} 0
$$

et 

$$
\int_ {1 - \varepsilon} ^ {1} x ^ {n} d p (x) \leqslant p (1) - p (1 - \varepsilon).
$$

De plus, si $\textstyle { \frac { 1 } { n ^ { 2 } } } < \varepsilon$ , on a alors 

$$
\begin{array}{c} \int_ {1 - \varepsilon} ^ {1} x ^ {n} d p (x) \geqslant \int_ {1 - \frac {1}{n ^ {2}}} ^ {1} x ^ {n} d p (x) \\ \geqslant \left(1 - \frac {1}{n ^ {2}}\right) ^ {n} \left(p (1) - p \left(1 - \frac {1}{n ^ {2}}\right)\right). \end{array}
$$

On obtient alors, en faisant tendre n vers + , 

$$
p (1) - p \left(1 ^ {-}\right) \leqslant \varliminf_ {n \rightarrow + \infty} \int_ {0} ^ {1} x ^ {n} d p (x) \leqslant \varlimsup_ {n \rightarrow + \infty} \int_ {0} ^ {1} x ^ {n} d p (x) \leqslant p (1) - p (1 - \varepsilon).
$$

Puisque l’on peut choisir $\varepsilon \in ] 0 , 1 [$ arbitrairement petit, 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} x ^ {n} d p (x) = p (1) - p \left(1 ^ {-}\right).
$$

Le même raisonnement s’applique à q et 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} x ^ {n} d \alpha (x) = \alpha (1) - \alpha (1 ^ {-}).
$$

I.3.12. D’après les hypothèses, on a 

$$
\sum_ {k = 1} ^ {m} \left| \alpha_ {n} (x _ {k}) - \alpha_ {n} (x _ {k - 1}) \right| \leqslant M.
$$

pour toute partition $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { m } = b$ En faisant tendre n vers $+ \infty$ , on voit que 

$$
\sum_ {k = 1} ^ {m} | \alpha (x _ {k}) - \alpha (x _ {k - 1}) | \leqslant M,
$$

ce qui signifie que α est à variation bornée sur $[ a , b ]$ . De plus, on a 

$$
\begin{array}{l} \left| \int_ {a} ^ {b} f (x)   d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x)   d \alpha (x) \right| \leqslant \sum_ {k = 1} ^ {m} \left| \int_ {x _ {k - 1}} ^ {x _ {k}} (f (x) - f (x _ {k}))   d \alpha (x) \right| \\ \quad + \sum_ {k = 1} ^ {m} | f (x _ {k}) |   | \alpha (x _ {k}) - \alpha (x _ {k - 1}) - \alpha_ {n} (x _ {k}) + \alpha_ {n} (x _ {k - 1}) | \\ \quad + \sum_ {k = 1} ^ {m} \left| \int_ {x _ {k - 1}} ^ {x _ {k}} (f (x _ {k}) - f (x))   d \alpha_ {n} (x) \right|. \end{array}
$$

Maintenant, par continuité de $f ,$ étant donné $\varepsilon > 0$ <sub>,</sub> <sub>il</sub> <sub>existe</sub> $\delta > 0$ tel que si le pas de la partition est inférieur à $\delta ,$ alors $| f ( x ) - f ( x _ { k } ) | ~ < ~ \frac { \varepsilon } { 3 M }$ pour $x \in [ x _ { k - 1 } , x _ { k } ]$ . Donc, d’après le théorème 3, 

$$
\sum_ {k = 1} ^ {m} \left| \int_ {x _ {k - 1}} ^ {x _ {k}} (f (x) - f (x _ {k})) d \alpha (x) \right| <   \frac {\varepsilon}{3}
$$

et 

$$
\sum_ {k = 1} ^ {m} \left| \int_ {x _ {k - 1}} ^ {x _ {k}} \left(f (x _ {k}) - f (x)\right) d \alpha_ {n} (x) \right| <   \frac {\varepsilon}{3}.
$$

 De plus, si n est sufisamment grand et la partition fixée, on voit que 

$$
\sum_ {k = 1} ^ {m} | f (x _ {k}) | | \alpha (x _ {k}) - \alpha (x _ {k - 1}) - \alpha_ {n} (x _ {k}) + \alpha_ {n} (x _ {k - 1}) | <   \frac {\varepsilon}{3}.
$$

I.3.13. On a 

$$
\begin{array}{c} \left| \int_ {a} ^ {b} f _ {n} (x)   d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x)   d \alpha (x) \right| \leqslant \left| \int_ {a} ^ {b} f _ {n} (x)   d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x)   d \alpha_ {n} (x) \right| \\ + \left| \int_ {a} ^ {b} f (x)   d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x)   d \alpha (x) \right|. \end{array}
$$

D’après le résultat du problème précédent, étant donné $\varepsilon > 0$ il existe $n _ { 0 }$ tel que 

$$
\left| \int_ {a} ^ {b} f (x) d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x) d \alpha (x) \right| <   \frac {\varepsilon}{2}
$$

pour $n \geqslant n _ { 0 }$  . De plus, d’après les hypothèses, il existe M strictement positif tel que $V ( \alpha _ { n } ; a , b ) \leqslant M$ pour tout n. La convergence uniforme de $\left\{ f _ { n } \right\}$ implique donc que, pour n sufisamment grand, 

$$
\begin{array}{l} \left| \int_ {a} ^ {b} f _ {n} (x)   d \alpha_ {n} (x) - \int_ {a} ^ {b} f (x)   d \alpha_ {n} (x) \right| \leqslant \int_ {a} ^ {b} | f _ {n} (x) - f (x) |   d v _ {\alpha_ {n}} (x) \\ \leqslant \sup _ {x \in [ a, b ]} | f _ {n} (x) - f (x) |   V (\alpha_ {n}; a, b) \\ <   \frac {\varepsilon}{2 M}   M. \end{array}
$$

I.3.14. On observe d’abord que la suite $\left\{ \alpha _ { n } \right\}$ est uniformément bornée sur $[ a , b ]$ . En efet, pour $x \in [ a , b ]$ et $n \in \mathbb { N }$ , on a 

$$
\left| \alpha_ {n} (x) \right| \leqslant \left| \alpha_ {n} (x) - \alpha_ {n} (a) \right| + \left| \alpha_ {n} (a) \right| \leqslant V (\alpha_ {n}; a, b) + M \leqslant 2 M.
$$

D’après le théorème 1 de la section I.2, on peut écrire 

$$
\alpha_ {n} (x) - \alpha_ {n} (a) = p _ {n} (x) - q _ {n} (x),
$$

où 

$$
p _ {n} (x) = \frac {1}{2} \left(v _ {\alpha_ {n}} (x) + \alpha_ {n} (x) - \alpha_ {n} (a)\right)
$$

et 

$$
q _ {n} (x) = \frac {1}{2} \left(v _ {\alpha_ {n}} (x) - \alpha_ {n} (x) + \alpha_ {n} (a)\right)
$$

sont croissantes sur $[ a , b ]$ On vérifie facilement que $\{ p _ { n } \}$ et $\left\{ q _ { n } \right\}$ sont uniformément bornées. La suite $\{ p _ { n } \}$ contient donc une sous-suite $\{ p _ { n _ { \nu } } \}$ simplement convergente sur $[ a , b ]$ (voir, par exemple, III.1.23 (vol. II)) et la suite $\left\{ q _ { n _ { \nu } } \right\}$ contient donc à son tour une sous-suite $\left\{ q _ { n _ { k } } \right\}$ simplement convergente sur $[ a , b ]$ Il s’ensuit que la suite $\{ \alpha _ { n _ { k } } \}$ converge sur $[ a , b ]$ vers une limite α. Clairement, α est à variation bornée. Il sufit d’appliquer le résultat de I.3.12 pour obtenir 

$$
\lim _ {k \to + \infty} \int_ {a} ^ {b} f (x) d \alpha_ {n _ {k}} (x) = \int_ {a} ^ {b} f (x) d \alpha (x).
$$

I.3.15. Notre but est de prouver que 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) d \beta_ {n} (x) = 0, \quad \text { o   u } \quad \beta_ {n} = \alpha_ {n} - \alpha .
$$

Clairement, $V ( \beta _ { n } ; a , b ) \leqslant V ( \alpha _ { n } ; a , b ) + V ( \alpha ; a , b )$ . Donc, par hypothèse, il existe M strictement positif tel que $V ( \beta _ { n } ; a , b ) \ \leqslant \ M$ pour tout n. Étant donné $\varepsilon > 0$ , l’uniforme continuité de f implique que l’on peut choisir une partition $a = x _ { 0 } < x _ { 1 } < \cdots < x _ { m } = b , x _ { 0 } , x _ { 1 } , \ldots , x _ { m } \in \mathbf { A }$ , telle que $\begin{array} { r } { | f ( t ) - f ( s ) | < \frac { \varepsilon } { 2 M } } \end{array}$ si t, $s \in [ x _ { k - 1 } , x _ { k } ] , k = 1 , 2 , \ldots , m$ . Donc, 

$$
\left| \int_ {a} ^ {b} f (x) d \beta_ {n} (x) - \sum_ {k = 1} ^ {m} f (t _ {k}) \left(\beta_ {n} (x _ {k}) - \beta_ {n} (x _ {k - 1})\right) \right| \leqslant \frac {\varepsilon}{2 M} V (\beta_ {n}; a, b) \leqslant \frac {\varepsilon}{2}.
$$

Puisque $\operatorname* { l i m } _ { n  + \infty } \beta _ { n } ( x _ { k } ) = 0 ( k = 0 , 1 , \ldots , m )$ on a, à partir d’une certaine valeur de l’indice n, 

$$
\left| \sum_ {k = 1} ^ {m} f (t _ {k}) \left(\beta_ {n} (x _ {k}) - \beta_ {n} (x _ {k - 1})\right) \right| \leqslant \frac {\varepsilon}{2}.
$$

Ceci donne 

$$
\left| \int_ {a} ^ {b} f (x) d \beta_ {n} (x) \right| \leqslant \varepsilon .
$$

I.3.16. La formule d’intégration par parties (théorème 1) et la première formule de la moyenne (voir I.1.26) impliquent 

$$
\begin{array}{c} \int_ {a} ^ {b} f (x) d \alpha (x) = f (b) \alpha (b) - f (a) \alpha (a) - \int_ {a} ^ {b} \alpha (x) d f (x) \\ = f (b) \alpha (b) - f (a) \alpha (a) - \alpha (c) (f (b) - f (a)). \end{array}
$$

I.3.17. 

(a) On pose $m = \operatorname* { m i n } { \{ \alpha ( x ) : x \in [ a , b ] \} }$ et $M = \operatorname* { m a x } { \{ \alpha ( x ) : x \in [ a , b ] \} }$ . En utilisant la formule d’intégration par parties, on obtient 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d \alpha (x) = f (b) \alpha (b) - f (a) \alpha (a) - \int_ {a} ^ {b} \alpha (x) d f (x) \\ \qquad \leqslant f (b) \alpha (b) - f (a) \alpha (a) - m (f (b) - f (a)) \\ \qquad = (f (b) - f (a)) (\alpha (b) - m) + f (a) (\alpha (b) - \alpha (a)) \\ \qquad \leqslant (f (b) - f (a)) (\alpha (b) - m) + f (a) (\alpha (b) - m) \\ \qquad = f (b) (\alpha (b) - m). \end{array}
$$

De même, 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) \geqslant f (b) (\alpha (b) - M).
$$

Il s’ensuit que 

$$
\int_ {a} ^ {b} f (x) d \alpha (x) = f (b) (\alpha (b) - k), \quad \text { o   u } \quad m \leqslant k \leqslant M.
$$

Puisque α est continue, il existe $c \in [ a , b ]$ tel que $\alpha ( c ) = k .$ 

(b) La démonstration se conduit comme en (a). 

I.3.18. D’après la forme de Bonnet de la seconde formule de la moyenne, 

$$
\begin{array}{r} \int_ {a} ^ {b} \frac {\sin (n x)}{x} d x = \int_ {a} ^ {b} \frac {- 1}{n x} d \cos (n x) \\ = \frac {- 1}{n a} \left(\cos (n c) - \cos (n a)\right). \end{array}
$$

Donc, 

$$
\lim _ {n \to + \infty} \int_ {a} ^ {b} \frac {\sin (n x)}{x} d x = 0.
$$

I.3.19. 

(a) Si on pose $t ^ { 2 } = u$ et si on utilise la forme de Bonnet de la seconde formule de la moyenne, on obtient 

$$
\begin{array}{c} \int_ {x} ^ {x + 1} \sin (t ^ {2}) d t = \int_ {x ^ {2}} ^ {(x + 1) ^ {2}} (\sin u) \frac {1}{2 \sqrt {u}} d u = - \int_ {x ^ {2}} ^ {(x + 1) ^ {2}} \frac {1}{2 \sqrt {u}} d \cos u \\ = - \frac {1}{2 x} (\cos c - \cos (x ^ {2})). \end{array}
$$

Ceci implique l’inégalité cherchée. 

(b) De même, 

$$
\begin{array}{c} \int_ {x} ^ {x + 1} \sin (e ^ {t}) d t = \int_ {e ^ {x}} ^ {e ^ {x + 1}} (\sin u) \frac {1}{u} d u = \frac {1}{e ^ {x}} \int_ {e ^ {x}} ^ {c} \sin u d u \\ = \frac {\cos (e ^ {x}) - \cos c}{e ^ {x}}. \end{array}
$$

I.3.20. Par hypothèse, les trois intégrales existent et sont les limites des sommes partielles correspondantes (voir I.1.11). En particulier, $\varepsilon > 0$ étant donné, il existe $\delta > 0$ tel que si $P = \{ a = x _ { 0 } < x _ { 1 } < \ldots , x _ { n } = b \}$ est une partition dont le pas est inférieur à δ, alors 

$$
\left| \int_ {a} ^ {b} f (x) d (\alpha_ {1} (x) \alpha_ {2} (x)) - S (P, f, \alpha_ {1} \alpha_ {2}) \right| <   \varepsilon ,\tag{1}
$$

où 

$$
S (P, f, \alpha_ {1} \alpha_ {2}) = \sum_ {k = 1} ^ {n} f (x _ {k}) \left(\alpha_ {1} (x _ {k}) \alpha_ {2} (x _ {k}) - \alpha_ {1} (x _ {k - 1}) \alpha_ {2} (x _ {k - 1})\right).
$$

On pose $M = \operatorname* { m a x } \left\{ | f ( x ) | : x \in [ a , b ] \right\}$ . La continuité uniforme de $\alpha _ { 2 }$ implique $| \alpha _ { 2 } ( x _ { k } ) - \alpha _ { 2 } ( x _ { k - 1 } ) | < \frac { \varepsilon } { M V ( \alpha _ { 1 } ; a , b ) }$ pour $k = 1 , 2 , \ldots , n$ , si le pas de $P$ est sufisamment petit. Donc, 

$$
\left| \sum_ {k = 1} ^ {n} f (x _ {k}) \left(\alpha_ {2} (x _ {k - 1}) - \alpha_ {2} (x _ {k})\right) (\alpha_ {1} (x _ {k}) - \alpha_ {1} (x _ {k - 1})) \right| <   \varepsilon .
$$

De plus, 

$$
\begin{array}{l} S (P, f, \alpha_ {1} \alpha_ {2}) = \sum_ {k = 1} ^ {n} f (x _ {k}) \alpha_ {1} (x _ {k}) (\alpha_ {2} (x _ {k}) - \alpha_ {2} (x _ {k - 1})) \\ \qquad + \sum_ {k = 1} ^ {n} f (x _ {k}) \alpha_ {2} (x _ {k}) (\alpha_ {1} (x _ {k}) - \alpha_ {1} (x _ {k - 1})) \\ \qquad + \sum_ {k = 1} ^ {n} f (x _ {k}) (\alpha_ {2} (x _ {k - 1}) - \alpha_ {2} (x _ {k})) (\alpha_ {1} (x _ {k}) - \alpha_ {1} (x _ {k - 1})). \end{array}
$$

D’autre part, 

$$
\left| \sum_ {k = 1} ^ {n} f (x _ {k}) \alpha_ {1} (x _ {k}) (\alpha_ {2} (x _ {k}) - \alpha_ {2} (x _ {k - 1})) - \int_ {a} ^ {b} f (x) \alpha_ {1} (x) d \alpha_ {2} (x) \right| <   \varepsilon
$$

et 

$$
\left| \sum_ {k = 1} ^ {n} f (x _ {k}) \alpha_ {2} (x _ {k}) (\alpha_ {1} (x _ {k}) - \alpha_ {1} (x _ {k - 1})) - \int_ {a} ^ {b} f (x) \alpha_ {2} (x) d \alpha_ {1} (x) \right| <   \varepsilon
$$

si le pas de $P$ est sufisamment petit. D’où 

$$
\left| S (P, f, \alpha_ {1} \alpha_ {2}) - \int_ {a} ^ {b} f (x) \alpha_ {1} (x) d \alpha_ {2} (x) - \int_ {a} ^ {b} f (x) \alpha_ {2} (x) d \alpha_ {1} (x) \right| <   3 \varepsilon ,
$$

ce qui, combiné avec (1), donne le résultat désiré. 

## I.3.21. On montre d’abord que

$$
\int_ {a} ^ {b} f (x) d \left((f (x)) ^ {n}\right) = n \int_ {a} ^ {b} (f (x)) ^ {n} d f (x).
$$

L’égalité est évidente pour $n = 1 . \mathrm { S i } n > 1$ , en utilisant le résultat du problème précédent, on obtient 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d ((f (x)) ^ {n}) = \int_ {a} ^ {b} (f (x)) ^ {2} d ((f (x)) ^ {n - 1}) + \int_ {a} ^ {b} (f (x)) ^ {n} d f (x) \\ \qquad = \int_ {a} ^ {b} (f (x)) ^ {3} d ((f (x)) ^ {n - 2}) + 2 \int_ {a} ^ {b} (f (x)) ^ {n} d f (x) \\ \qquad = \dots = n \int_ {a} ^ {b} (f (x)) ^ {n} d f (x). \end{array}
$$

La formule d’intégration par parties (théorème 1) et l’égalité prouvée précé- demment donnent alors 

$$
\begin{array}{c} \int_ {a} ^ {b} (f (x)) ^ {n} d f (x) = (f (b)) ^ {n + 1} - (f (a)) ^ {n + 1} - \int_ {a} ^ {b} f (x) d ((f (x)) ^ {n}) \\ = (f (b)) ^ {n + 1} - (f (a)) ^ {n + 1} - n \int_ {a} ^ {b} (f (x)) ^ {n} d f (x), \end{array}
$$

ce qui donne la seconde égalité. 

I.3.22. 

(a) On a 

$$
n \int_ {0} ^ {1} x ^ {n} f (x) d x = \frac {n}{n + 1} \int_ {0} ^ {1} f (x) d (x ^ {n + 1}).
$$

Clairement, 

$$
\lim _ {n \to + \infty} x ^ {n + 1} = \alpha (x) = \left\{ \begin{array}{l l} 0 & \text { si } x \in [ 0, 1 [, \\ 1 & \text { si } x = 1. \end{array} \right.
$$

On obtient donc, en utilisant les résultats de I.3.12 et I.3.13, 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} x ^ {n} f (x) d x = \int_ {0} ^ {1} f (x) d (\alpha (x)) = f (1).
$$

(b) Comme en (a), on obtient 

$$
\lim _ {n \to + \infty} \left(n \int_ {0} ^ {1} e ^ {- n x} f (x) d x\right) = - \lim _ {n \to + \infty} \int_ {0} ^ {1} f (x) d \left(e ^ {- n x}\right) = f (0).
$$

(c) En utilisant (a), on obtient 

$$
\lim _ {n \to + \infty} \frac {\int_ {0} ^ {1} x ^ {n} f (x) d x}{\int_ {0} ^ {1} x ^ {n} e ^ {x ^ {2}} d x} = \lim _ {n \to + \infty} \frac {n \int_ {0} ^ {1} x ^ {n} f (x) d x}{n \int_ {0} ^ {1} x ^ {n} e ^ {x ^ {2}} d x} = \frac {f (1)}{e}.
$$

(d) On pose 

$$
F _ {n} (x) = 2 \pi \int_ {0} ^ {x} \sqrt {n} \sin^ {2 n} (2 \pi t) d t.
$$

Puisque $\sqrt { n } \sin ^ { 2 n } ( 2 \pi t )$ tend vers 0 uniformément sur $\textstyle [ 0 , x ] , 0 < x < { \frac { 1 } { 4 } }$ on voit que $\operatorname* { l i m } _ { n \to + \infty } F _ { n } ( x ) = 0$ pour $\textstyle 0 \leqslant x < { \frac { 1 } { 4 } }$ . On remarque aussi que 

$$
F _ {n} \left(\frac {1}{4}\right) = \int_ {0} ^ {\pi / 2} \sqrt {n} \sin^ {2 n} (t) d t = \sqrt {n} \frac {(2 n - 1) ! !}{(2 n) ! !}.
$$

On déduit de la formule de Wallis (voir, par exemple, III.8.38 (vol. I)) que 

$$
\lim _ {n \to + \infty} F _ {n} \left(\frac {1}{4}\right) = \frac {1}{\sqrt {\pi}}.
$$

Si maintenant $\textstyle { \frac { 1 } { 4 } } < x < { \frac { 1 } { 2 } }$ , alors 

$$
\begin{array}{c} F _ {n} (x) = \int_ {0} ^ {2 \pi x} \sqrt {n} \sin^ {2 n} t d t = \int_ {0} ^ {\pi} \sqrt {n} \sin^ {2 n} t d t - \int_ {2 \pi x} ^ {\pi} \sqrt {n} \sin^ {2 n} t d t \\ = 2 F _ {n} \left(\frac {1}{4}\right) - \int_ {2 \pi x} ^ {\pi} \sqrt {n} \sin^ {2 n} t d t. \end{array}
$$

Comme précédemment, 

$$
\lim _ {n \to + \infty} \int_ {2 \pi x} ^ {\pi} \sqrt {n} \sin^ {2 n} t d t = 0.
$$

Donc, 

$$
\lim _ {n \to + \infty} F _ {n} (x) = \frac {2}{\sqrt {\pi}} \quad \text { si } \quad x \in \left] \frac {1}{4}, \frac {3}{4} \right[.
$$

Une analyse semblable donne 

$$
\lim _ {n \to + \infty} F _ {n} (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in \left[ 0, \frac {1}{4} \right[, \\ \frac {1}{\sqrt {\pi}} & \text {si} x = \frac {1}{4}, \\ \frac {2}{\sqrt {\pi}} & \text {si} x \in \left] \frac {1}{4}, \frac {3}{4} \right[, \\ \frac {3}{\sqrt {\pi}} & \text {si} x = \frac {3}{4}, \\ \frac {4}{\sqrt {\pi}} & \text {si} x \in \left] \frac {3}{4}, 1 \right]. \end{array} \right.
$$

Comme en (a), on écrit 

$$
2 \pi \sqrt {n} \int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x) d x = \int_ {0} ^ {1} f (x) d (F _ {n} (x))
$$

et on obtient 

$$
\lim _ {n \rightarrow + \infty} \left(\sqrt {n} \int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x) d x\right) = \frac {1}{\pi \sqrt {\pi}} \left(f \left(\frac {1}{4}\right) + f \left(\frac {3}{4}\right)\right).
$$

(e) En utilisant (d), on obtient 

$$
\begin{array}{c} \lim _ {n \to + \infty} \frac {\int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x)   d x}{\int_ {0} ^ {1} e ^ {x ^ {2}} \sin^ {2 n} (2 \pi x)   d x} = \lim _ {n \to + \infty} \frac {\sqrt {n} \int_ {0} ^ {1} f (x) \sin^ {2 n} (2 \pi x)   d x}{\sqrt {n} \int_ {0} ^ {1} e ^ {x ^ {2}} \sin^ {2 n} (2 \pi x)   d x} \\ = \frac {f \left(\frac {1}{4}\right) + f \left(\frac {3}{4}\right)}{e ^ {1 / 1 6} + e ^ {9 / 1 6}}. \end{array}
$$

I.3.23. [W.A.J. Luxembourg, Amer. Math. Monthly, 78(1971), 970-979]. On peut supposer, sans perte de généralité, que $\operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x ) = 0$ pour $x \in [ a , b ]$ . On montre d’abord que si f est positive et Riemann-intégrable sur $[ a , b ]$ , étant donné $\varepsilon > 0$ il existe alors une fonction continue g telle que $0 \leqslant g ( x ) \leqslant f ( x )$ et 

$$
\int_ {a} ^ {b} f (x) d x \leqslant \int_ {a} ^ {b} g (x) d x + \varepsilon .
$$

Il existe une partition $a = x _ { 0 } < x _ { 1 } < . . . , x _ { n } = b$ telle que 

$$
\int_ {a} ^ {b} f (x) d x <   \sum_ {i = 1} ^ {n} m _ {i} (x _ {i} - x _ {i - 1}) + \frac {\varepsilon}{2},
$$

où $m _ { i } = \operatorname* { i n f } _ { x _ { i } \in [ x _ { i - 1 } , x _ { i } ] } f ( x )$ Ceci signifie qu’il existe une fonction en escalier s telle que 

$$
\int_ {a} ^ {b} f (x) d x <   \int_ {a} ^ {b} s (x) d x + \frac {\varepsilon}{2}.
$$

On voit facilement que l’on peut transformer s en une fonction g afine par morceaux telle que $0 \leqslant g \leqslant s$ et $\begin{array} { r } { \int _ { a } ^ { b } s ( x ) d x < \int _ { a } ^ { b } g ( x ) d x + \frac { \varepsilon } { 2 } } \end{array}$ , ce qui démontre notre proposition. On se tourne maintenant vers la démonstration du théorème de convergence monotone. Soit $\varepsilon > 0$ . Pour tout $n _ { \mathrm { : } }$ il existe une fonction continue $g _ { n }$ telle que $0 \leqslant g _ { n } \leqslant f _ { n }$ et 

$$
\int_ {a} ^ {b} f _ {n} (x) d x \leqslant \int_ {a} ^ {b} g _ {n} (x) d x + \frac {\varepsilon}{2 ^ {n}}.\tag{1}
$$

Si on pose $h _ { n } =$ min $\left\{ g _ { 1 } , g _ { 2 } , \ldots , g _ { n } \right\}$ , alors $0 \leqslant h _ { n } \leqslant g _ { n } \leqslant f _ { n }$ et les fonctions $h _ { n }$ sont continues sur $[ a , b ]$ . Puisque la suite $\{ f _ { n } \}$ est décroissante, 

$$
0 \leqslant f _ {n} - h _ {n} = \min \left\{f _ {1}, f _ {2}, \dots , f _ {n} \right\} - \min \left\{g _ {1}, g _ {2}, \dots , g _ {n} \right\} \leqslant \sum_ {i = 1} ^ {n} (f _ {i} - g _ {i}).
$$

D’où, 

$$
\begin{array}{c} 0 \leqslant \int_ {a} ^ {b} f _ {n} (x) d x - \int_ {a} ^ {b} h _ {n} (x) d x \leqslant \sum_ {i = 1} ^ {n} \int_ {a} ^ {b} \left(f _ {i} (x) - g _ {i} (x)\right) d x \\ \leqslant \sum_ {i = 1} ^ {n} \frac {\varepsilon}{2 ^ {i}} = \varepsilon \left(1 - \frac {1}{2 ^ {n}}\right). \end{array}\tag{2}
$$

Puisque $\left\{ h _ { n } \right\}$ est une suite de fonctions continues sur [a , b] décroissant vers 0, d’après le théorème de Dini (voir, par exemple, III.1.16 (vol. II)), elle converge uniformément vers 0 sur $[ a , b ]$ . Ceci, combiné avec (2), implique le résultat cherché. 

I.3.24. [W.A.J. Luxembourg, Amer. Math. Monthly, 78(1971), 970-979]. La dé- monstration se mène comme dans le problème précédent, les intégrales $\textstyle \int _ { a } ^ { b } f d x$ et $\textstyle \int _ { a } ^ { b } f _ { n }$ dx devant être remplacées respectivement par ${ \textstyle \int _ { a } ^ { b } } f d x$ et ${ \underline { { \int _ { a } ^ { b } } } } f _ { n }$ dx, excepté le fait que l’intégrale de Riemann inférieure n’est pas sous-additive (comme observé dans la publication citée). L’inégalité 

$$
0 \leqslant \int_ {a} ^ {b} f _ {n} (x) d x \leqslant \int_ {a} ^ {b} h _ {n} (x) d x + \varepsilon \left(1 - \frac {1}{2 ^ {n}}\right)
$$

doit donc être prouvée autrement. Pour cela, on remarque que pour chaque $i = 1 , 2 , \dots , n$ 

$$
\begin{array}{l} 0 \leqslant g _ {n} = g _ {i} + (g _ {n} - g _ {i}) \leqslant g _ {i} + (\max \{g _ {i}, \ldots , g _ {n} \} - g _ {i}) \\ \leqslant g _ {i} + \sum_ {i = 1} ^ {n - 1} (\max \{g _ {i}, \ldots , g _ {n} \} - g _ {i}). \end{array}
$$

D’où 

$$
0 \leqslant g _ {n} \leqslant h _ {n} + \sum_ {i = 1} ^ {n - 1} (\max \left\{g _ {i}, \dots , g _ {n} \right\} - g _ {i}).
$$

De plus, en utilisant 

$$
\max \left\{g _ {i}, \dots , g _ {n} \right\} \leqslant \max \left\{f _ {i}, \dots , f _ {n} \right\} = f _ {i}
$$

on obtient 

$$
\underline {{\int_ {a} ^ {b}}} f _ {i} (x) d x \geqslant \int_ {a} ^ {b} \left(\max \left\{g _ {i}, \dots , g _ {n} \right\} - g _ {i} (x)\right) d x + \int_ {a} ^ {b} g _ {i} (x) d x
$$

et 

$$
\begin{array}{c} \int_ {a} ^ {b} (\max \left\{g _ {i}, \ldots , g _ {n} \right\} - g _ {i} (x))   d x \leqslant \int_ {\underline {{a}}} ^ {b} f _ {i} (x) d x - \int_ {a} ^ {b} g _ {i} (x)   d x \\ \leqslant \frac {\varepsilon}{2 ^ {i}}, \end{array}
$$

la dernière inégalité découlant de (1) dans la solution du problème précédent. Il s’ensuit que 

$$
\int_ {a} ^ {b} g _ {n} (x) d x \leqslant \int_ {a} ^ {b} h _ {n} (x) d x + \sum_ {i = 1} ^ {n} \frac {\varepsilon}{2 ^ {i}},
$$

ce qui donne l’inégalité voulue. 

I.3.25. [W.A.J. Luxembourg, Amer. Math. Monthly, 78(1971), 970-979]. On peut supposer, sans perte de généralité, que $0 \leqslant f _ { n } ( x ) \leqslant M$ et lim $f _ { n } ( x ) = 0$ n + pour $x \in [ a , b ]$ . Si on pose $p _ { n } ( x ) = \operatorname* { s u p } _ { k \geq 0 } f _ { n + k } ( x )$ on a alors $0 \leqslant f _ { n } ( x ) \leqslant p _ { n } ( x )$ d’où 

$$
0 = \lim _ {n \to + \infty} f _ {n} (x) = \varlimsup_ {n \to + \infty} f _ {n} (x) = \lim _ {n \to + \infty} p _ {n} (x),
$$

ce qui prouve que la suite $\{ p _ { n } \}$ décroît vers 0 sur $[ a , b ]$ . D’après le théorème de convergence monotone pour l’intégrale de Riemann inférieure énoncé dans le problème précédent, 

$$
0 \leqslant \lim _ {n \rightarrow + \infty} \int_ {a} ^ {b} f _ {n} (x) d x \leqslant \lim _ {n \rightarrow + \infty} \int_ {\underline {{a}}} ^ {b} p _ {n} (x) d x = 0.
$$

I.3.26. [W.A.J. Luxembourg, Amer. Math. Monthly, 78(1971), 970-979]. Les fonctions $f _ { n }$ et f étant positives, et, en posant $( f \mathrm { ~ - ~ } f _ { n } ) ^ { + } =$ max $\{ f - f _ { n } , 0 \}$ on obtient $f \ - \ f _ { n } \ \leqslant \ f$ et $( f ^ { \mathrm { ~ - ~ } } f _ { n } ) ^ { + } \leqslant f$ Ceci prouve que la suite $\{ ( f - f _ { n } ) ^ { + } \}$ est uniformément bornée sur $[ a , b ]$ . D’après le théorème d’Arzelà, $\begin{array} { r } { \underset { n \longrightarrow + \infty } { \operatorname* { l i m } } \int _ { a } ^ { b } \left( f ( x ) - f _ { n } ( x ) \right) ^ { + } d x = 0 } \end{array}$ On remarque aussi que $f = ( f - f _ { n } ) + f _ { n } \leqslant$ $( f - f _ { n } ) ^ { + } + f _ { n }$ . Donc, 

$$
\begin{array}{c} \int_ {a} ^ {b} f (x)   d x \leqslant \varliminf_ {n \to + \infty} \left(\int_ {a} ^ {b} (f (x) - f _ {n} (x)) ^ {+}   d x + \int_ {a} ^ {b} f _ {n} (x)   d x\right) \\ = \varliminf_ {n \to + \infty} \int_ {a} ^ {b} f _ {n} (x)   d x, \end{array}
$$

la dernière égalité provenant de II.4.19 (vol. I). 

## I.4. Intégrales définies

I.4.1. 

(a) On a 

$$
\begin{array}{c} \int_ {0} ^ {4} \frac {| x - 1 |}{| x - 2 | + | x - 3 |} d x = \int_ {0} ^ {1} \frac {x - 1}{2 x - 5} d x + \int_ {1} ^ {2} \frac {x - 1}{- 2 x + 5} d x \\ + \int_ {2} ^ {3} (x - 1) d x + \int_ {3} ^ {4} \frac {x - 1}{2 x - 5} d x \\ = 2 + \frac {9}{4} \ln 3 - \frac {3}{4} \ln 5. \end{array}
$$

(b) En utilisant le changement de variable $\begin{array} { r } { t = \frac { \pi } { 2 } - x . } \end{array}$ on voit que 

$$
\int_ {0} ^ {\pi / 2} \sin^ {n} x d x = \int_ {0} ^ {\pi / 2} \cos^ {n} x d x.
$$

On montre alors par récurrence que 

$$
\int_ {0} ^ {\pi / 2} \sin^ {2 n} x d x = \frac {1 \times 3 \times \cdots \times (2 n - 1)}{2 \times 4 \times \cdots \times (2 n)} \times \frac {\pi}{2} = \frac {(2 n - 1) ! !}{(2 n) ! !} \times \frac {\pi}{2}\tag{1}
$$

et 

$$
\int_ {0} ^ {\pi / 2} \sin^ {2 n + 1} x d x = \frac {2 \times 4 \times \cdots \times (2 n)}{1 \times 3 \times \cdots \times (2 n + 1)} = \frac {(2 n) ! !}{(2 n + 1) ! !}.\tag{2}
$$

On vérifie facilement que chacune des deux égalités est vraie pour $n = 1$ Pour $n > 1$ , l’intégration par parties donne 

$$
\begin{array}{l} I _ {n} = \int_ {0} ^ {\pi / 2} \sin^ {n} x d x = - \int_ {0} ^ {\pi / 2} \sin^ {n - 1} x d \cos x \\ = \int_ {0} ^ {\pi / 2} \cos x d \sin^ {n - 1} x = (n - 1) \int_ {0} ^ {\pi / 2} \cos^ {2} x \sin^ {n - 2} x d x \\ = (n - 1) I _ {n - 2} - (n - 1) I _ {n}, \end{array}
$$

d’où, 

$$
I _ {n} = \frac {n - 1}{n} I _ {n - 2}.\tag{3}
$$

Donc si 

$$
I _ {2 n} = \frac {(2 n - 1) ! !}{(2 n) ! !} \times \frac {\pi}{2},
$$

on obtient alors, avec (3), 

$$
I _ {2 n + 2} = \frac {2 n + 1}{2 n + 2} \times \frac {(2 n - 1) ! !}{(2 n) ! !} \times \frac {\pi}{2} = \frac {(2 n + 1) ! !}{(2 n + 2) ! !} \times \frac {\pi}{2}.
$$

Ceci complète la démonstration de (1). L’égalité (2) se démontre de la même façon. 

(c) On a 

$$
\int_ {\frac {1}{e}} ^ {e} | \ln x | d x = - \int_ {\frac {1}{e}} ^ {1} \ln x d x + \int_ {1} ^ {e} \ln x d x.
$$

En utilisant une intégration par parties, on obtient 

$$
\int_ {\frac {1}{e}} ^ {e} | \ln x | d x = 2 - \frac {2}{e}.
$$

(d) Le changement de variable $t = \pi - x$ donne 

$$
\begin{array}{r} I = \int_ {0} ^ {\pi} \frac {x \sin x}{1 + \cos^ {2} x} d x = \int_ {0} ^ {\pi} \frac {(\pi - x) \sin x}{1 + \cos^ {2} x} d x \\ = \int_ {0} ^ {\pi} \frac {\pi \sin x}{1 + \cos^ {2} x} d x - \int_ {0} ^ {\pi} \frac {x \sin x}{1 + \cos^ {2} x} d x. \end{array}
$$

Donc, 

$$
I = \frac {1}{2} \int_ {0} ^ {\pi} \frac {\pi \sin x}{1 + \cos^ {2} x} d x = \frac {\pi^ {2}}{4}.
$$

(e) On a 

$$
\begin{array}{l} I _ {2 n} = \int_ {0} ^ {\frac {\pi}{4}} \tan^ {2 n} x d x = \int_ {0} ^ {\frac {\pi}{4}} \left(\frac {1}{\cos^ {2} x} - 1\right) \tan^ {2 n - 2} x d x \\ = \int_ {0} ^ {\frac {\pi}{4}} \tan^ {2 n - 2} x d (\tan x) - I _ {2 n - 2} = \frac {1}{2 n - 1} - I _ {2 n - 2}. \end{array}
$$

On obtient alors par récurrence 

$$
I _ {2 n} = (- 1) ^ {n} \left(\frac {\pi}{4} - \left(1 - \frac {1}{3} + \frac {1}{5} - \dots + (- 1) ^ {n - 1} \frac {1}{2 n - 1}\right)\right).
$$

(f) On a 

$$
\begin{array}{r} \int_ {0} ^ {\frac {\pi}{4}} \frac {\sin x}{\sin x + \cos x} d x = \int_ {0} ^ {\frac {\pi}{4}} \frac {\sin \left(\frac {\pi}{4} - x\right)}{\sin \left(\frac {\pi}{4} - x\right) + \cos \left(\frac {\pi}{4} - x\right)} d x \\ = \int_ {0} ^ {\frac {\pi}{4}} \frac {\cos x - \sin x}{2 \cos x} d x = \frac {\pi}{8} + \frac {1}{2} \ln \frac {\sqrt {2}}{2}. \end{array}
$$

(g) On remarque que 

$$
I = \int_ {0} ^ {\frac {\pi}{2}} \frac {\sin^ {n} x}{\sin^ {n} x + \cos^ {n} x} d x = \int_ {0} ^ {\frac {\pi}{2}} \frac {\cos^ {n} x}{\sin^ {n} x + \cos^ {n} x} d x.
$$

Il s’ensuit que 

$$
2 I = \int_ {0} ^ {\frac {\pi}{2}} d x = \frac {\pi}{2}.
$$

I.4.2. En utilisant le changement de variable $x = \cos t$ et I.4.1(b), on obtient 

$$
\int_ {0} ^ {1} \left(1 - x ^ {2}\right) ^ {n} d x = \int_ {0} ^ {\pi / 2} \sin^ {2 n + 1} t d t = \frac {(2 n) ! !}{(2 n + 1) ! !}.
$$

D’autre part, 

$$
\int_ {0} ^ {1} \left(1 - x ^ {2}\right) ^ {n} d x = \sum_ {k = 0} ^ {n} \binom {n} {k} (- 1) ^ {k} \int_ {0} ^ {1} x ^ {2 k} d x = \sum_ {k = 0} ^ {n} \binom {n} {k} (- 1) ^ {k} \frac {1}{2 k + 1}.
$$

I.4.3. On suppose, par exemple, que $f ( x _ { 0 } ^ { + } ) = a$ . On a 

$$
f (x _ {0}) = F ^ {\prime} (x _ {0}) = \lim _ {x \to x _ {0}} \frac {F (x) - F (x _ {0})}{x - x _ {0}}.
$$

On obtient d’autre part, en utilisant la règle de l’Hospital, 

$$
\lim _ {x \to x _ {0} ^ {+}} \frac {F (x) - F (x _ {0})}{x - x _ {0}} = \lim _ {x \to x _ {0} ^ {+}} \frac {F ^ {\prime} (x)}{1} = \lim _ {x \to x _ {0} ^ {+}} f (x) = a.
$$

I.4.4. On pose $\begin{array} { r } { F ( x ) = x ^ { 2 } \cos \frac { 1 } { x } - 2 \int _ { 0 } ^ { x } } \end{array}$ t cos $\textstyle { \frac { 1 } { t } } d t$ pour $x \neq 0$ et $F ( 0 ) = 0$ . On a alors $F ^ { \prime } ( x ) = f ( x )$ pour $x \in \mathbb { R }$ . Donc $F$ est une primitive de $f$ dans le cas où $c = 0 . { \mathrm { ~ S i ~ } } c \neq 0$ , alors une primitive G de $f$ serait égale à $F ( x ) + c _ { 1 }$ pour $x > 0$ et $F ( x ) + c _ { 2 }$ pour $x < 0 , c _ { 1 }$ <sup>et</sup> <sub>et</sub> $c _ { 2 }$ étant des constantes. De plus, puisque $G$ doit être continue en $0 , c _ { 1 } = c _ { 2 }$ $G ^ { \prime } ( 0 ) = 0$ . Ceci montre que $f$ admet une primitive si et seulement si $c = 0$ 

## I.4.5. On va prouver que

$$
f (x) = \left\{ \begin{array}{l l} - \frac {\pi}{k x ^ {3}} \sin \frac {\pi}{x ^ {2}} & \text { si } x \in [ x _ {2 k + 1}, x _ {2 k - 1} ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

a les propriétés requises. En efet, $f$ étant continue sur $] 0 , 1 ]$ , on a 

$$
\begin{array}{c} F (x _ {2 k - 1}) - F (x _ {2 k}) = - \frac {\pi}{k} \int_ {x _ {2 k}} ^ {x _ {2 k - 1}} \frac {1}{x ^ {3}} \sin \frac {\pi}{x ^ {2}} d x \\ = \frac {1}{2 k} \int_ {2 k \pi} ^ {(2 k - 1) \pi} \sin t d t = \frac {1}{k}. \end{array}
$$

De même, 

$$
F (x _ {2 k + 1}) - F (x _ {2 k}) = \frac {1}{k}.
$$

On pose maintenant 

$$
F (x) = \left\{ \begin{array}{l l} \int_ {1} ^ {x} f (t)   d t & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0. \end{array} \right.
$$

Un calcul montre que 

$$
F (x) = \left\{ \begin{array}{l l} - \frac {1}{2 k} \left(\cos \frac {\pi}{x ^ {2}} + 1\right) & \text { si } x \in [ x _ {2 k + 1}, x _ {2 k - 1} ], \\ 0 & \text { si } x = 0. \end{array} \right.
$$

On a alors $F ^ { \prime } ( x ) = f ( x )$ pour $x \in ] 0 , 1 ]$ . De plus, pour $x \in [ x _ { 2 k + 1 } , x _ { 2 k - 1 } ]$ , 

$$
- \frac {\sqrt {2 k - 1}}{k} \leqslant \frac {F (x)}{x} \leqslant 0,
$$

ce qui implique 

$$
F ^ {\prime} (0) = \lim _ {x \to 0 ^ {+}} \frac {F (x)}{x} = f (0).
$$

Ayant établi que $f$ admet une primitive sur [0 , 1], on se tourne maintenant vers la démonstration de la seconde partie de l’énoncé. Pour cela, on pose 

$$
G (x) = \int_ {1} ^ {x} | f (t) | d t \quad (x \in ] 0, 1 ])
$$

et on obtient 

$$
G (x) = - 2 \left(1 + \dots + \frac {1}{k - 1}\right) - \frac {1}{2 k} \left(\cos \frac {\pi}{x ^ {2}} + 1\right)
$$

si $x \in [ x _ { 2 k } , x _ { 2 k - 1 } ] \ ( k > 1 )$ et 

$$
G (x) = - 2 \left(1 + \dots + \frac {1}{k - 1}\right) - \frac {1}{k} + \frac {1}{2 k} \left(\cos \frac {\pi}{x ^ {2}} - 1\right)
$$

si $x \in [ x _ { 2 k + 1 } , x _ { 2 k } ]$ . Puisque $\operatorname* { l i m } _ { x  0 ^ { + } } G ( x ) = - \infty .$ il n’existe pas de fonction $G$ telle que $G ^ { \prime } ( x ) = | f ( x ) |$ sur l’intervalle fermé [0 , 1]. 

I.4.6. Le changement de variable $t = \pi - x$ donne 

$$
I = \int_ {0} ^ {\pi} x f (\sin x) d x = \int_ {0} ^ {\pi} (\pi - t) f (\sin t) d t = \pi \int_ {0} ^ {\pi} f (\sin t) d t - I.
$$

Donc, 

$$
\begin{array}{r l} & {\int_ {0} ^ {\pi} \frac {x \sin^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x = \frac {\pi}{2} \int_ {0} ^ {\pi} \frac {\sin^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x} \\ & {\qquad = \frac {\pi}{2} \int_ {0} ^ {\pi / 2} \frac {\sin^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x} \\ & {\qquad + \frac {\pi}{2} \int_ {\pi / 2} ^ {\pi} \frac {\sin^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x} \\ & {\qquad = \frac {\pi}{2} \int_ {0} ^ {\pi / 2} \frac {\sin^ {2 n} x + \cos^ {2 n} x}{\sin^ {2 n} x + \cos^ {2 n} x} d x = \frac {\pi^ {2}}{4}.} \end{array}
$$

I.4.7. 

(a) On a 

$$
\int_ {- a} ^ {a} f (x) d x = \int_ {- a} ^ {0} f (- x) d x + \int_ {0} ^ {a} f (x) d x = 2 \int_ {0} ^ {a} f (x) d x.
$$

(b) On a 

$$
\int_ {- a} ^ {a} f (x) d x = \int_ {- a} ^ {0} - f (- x) d x + \int_ {0} ^ {a} f (x) d x = 0.
$$

I.4.8. La fonction f étant périodique, on obtient 

$$
\begin{array}{c} \int_ {a} ^ {a + T} f (x) d x = \int_ {a} ^ {0} f (x) d x + \int_ {0} ^ {T} f (x) d x + \int_ {T} ^ {a + T} f (x - T) d x \\ = \int_ {a} ^ {0} f (x) d x + \int_ {0} ^ {T} f (x) d x - \int_ {a} ^ {0} f (x) d x. \end{array}
$$

I.4.9. On a 

$$
\begin{array}{l} \int_ {a} ^ {b} f (n x) d x = \frac {1}{n} \int_ {n a} ^ {n b} f (x) d x \\ \qquad = \frac {1}{n} \left(\int_ {n a} ^ {n a + T} f (x) d x + \dots + \int_ {n a + k (n) T} ^ {n b} f (x) d x\right), \end{array}
$$

où $\begin{array} { r } { k ( n ) = \left[ \frac { n ( b - a ) } { T } \right] } \end{array}$ D’après le résultat du problème précédent, 

$$
\int_ {a} ^ {b} f (n x) d x = \frac {1}{n} k (n) \int_ {0} ^ {T} f (x) d x + \frac {1}{n} \int_ {n a + k (n) T} ^ {n b} f (x) d x.
$$

Il est clair que $\operatorname* { l i m } _ { n \to + \infty } { \frac { k ( n ) } { n } } = { \frac { b - a } { T } }$ et 

$$
\left| \frac {1}{n} \int_ {n a + k (n) T} ^ {n b} f (x) d x \right| \leqslant \frac {T}{n} \sup _ {x \in [ 0, T ]} | f (x) | \xrightarrow [ n \to + \infty ]{} 0.
$$

I.4.10. 

(a) On a 

$$
\lim _ {n \to + \infty} \frac {1}{n} \int_ {0} ^ {n} f (\sin x) d x = \lim _ {n \to + \infty} \int_ {0} ^ {1} f (\sin (n x)) d x = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\sin x) d x,
$$

la dernière égalité découlant de I.4.9. 

(b) Comme en $\mathrm { ( a ) }$ , on a 

$$
\lim _ {n \rightarrow + \infty} \frac {1}{n} \int_ {0} ^ {n} f (| \sin x |) d x = \frac {1}{\pi} \int_ {0} ^ {\pi} f (\sin x) d x.
$$

(c) On remarque que 

$$
\int_ {0} ^ {1} x f (\sin (2 \pi n x)) d x = \frac {1}{4 \pi^ {2} n ^ {2}} \int_ {0} ^ {2 \pi n} x f (\sin x) d x
$$

et 

$$
\int_ {0} ^ {2 n \pi} x f (\sin x) d x = \int_ {0} ^ {2 \pi} x f (\sin x) d x + \dots + \int_ {2 (n - 1) \pi} ^ {2 n \pi} x f (\sin x) d x.
$$

Puisque 

$$
\int_ {2 k \pi} ^ {2 (k + 1) \pi} x f (\sin x) d x = 2 k \pi \int_ {0} ^ {2 \pi} f (\sin x) d x + \int_ {0} ^ {2 \pi} x f (\sin x) d x,
$$

on voit que 

$$
\begin{array}{l} \int_ {0} ^ {2 n \pi} x f (\sin x) d x \\ \qquad = 2 \pi (1 + 2 + \dots + (n - 1)) \int_ {0} ^ {2 \pi} f (\sin x) d x + n \int_ {0} ^ {2 \pi} x f (\sin x) d x, \end{array}
$$

d’où 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1} x f (\sin (2 \pi n x)) d x = \frac {1}{4 \pi} \int_ {0} ^ {2 \pi} f (\sin x) d x.
$$

I.4.11. 

(a) On va prouver que 

$$
\lim _ {n \rightarrow + \infty} \int_ {a} ^ {b} f (x) \cos (n x) d x = \lim _ {n \rightarrow + \infty} \int_ {a} ^ {b} f (x) \sin (n x) d x = 0.
$$

La fonction f étant uniformément continue sur $[ a , b ]$ , pour $\varepsilon > 0$ donné, il existe $\delta > 0$ tel que $| f ( t ) - f ( s ) | < \varepsilon \mathrm { \ s i } | t - s | < \delta$ En prenant une partition $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { m } = b$ de pas inférieur à $\delta ,$ on obtient 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) \cos (n x) d x = \sum_ {k = 1} ^ {m} \int_ {x _ {k - 1}} ^ {x _ {k}} f (x) \cos (n x) d x \\ = \sum_ {k = 1} ^ {m} \left(f (x _ {k}) \int_ {x _ {k - 1}} ^ {x _ {k}} \cos (n x) d x + \int_ {x _ {k - 1}} ^ {x _ {k}} \left(f (x) - f (x _ {k})\right) \cos (n x) d x\right) \end{array}
$$

et 

$$
\begin{array}{c} \left| \int_ {a} ^ {b} f (x) \cos (n x)   d x \right| \leqslant \sum_ {k = 1} ^ {m} | f (x _ {k}) | \left| \int_ {x _ {k - 1}} ^ {x _ {k}} \cos (n x)   d x \right| + \varepsilon (b - a) \\ \leqslant \frac {2}{n} M m + \varepsilon (b - a), \end{array}
$$

où $M = \operatorname* { m a x } \left\{ | f ( x ) | : x \in [ a , b ] \right\}$ . Donc, $\operatorname* { l i m } _ { n \to + \infty } \int _ { a } ^ { b } f ( x ) \cos ( n x ) d x = 0 ,$ La démonstration de l’autre égalité se conduit de façon semblable. 

(b) D’après (a), on a 

$$
\begin{array}{c} \lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) \sin^ {2} (n x) d x = \lim _ {n \to + \infty} \int_ {a} ^ {b} f (x) \frac {1 - \cos (2 n x)}{2} d x \\ = \frac {1}{2} \int_ {a} ^ {b} f (x) d x. \end{array}
$$

I.4.12. On a 

$$
\begin{array}{c} \int_ {0} ^ {1} f (n x) d x = \frac {1}{n} \int_ {0} ^ {n} f (x) d x = \frac {1}{n} \sum_ {k = 0} ^ {n - 1} \int_ {k} ^ {k + 1} f (x) d x \\ = \frac {1}{n} \sum_ {k = 0} ^ {n - 1} \int_ {0} ^ {1} f (x + k) d x \\ = \frac {a _ {0} + a _ {1} + \cdots + a _ {n - 1}}{n}. \end{array}
$$

Donc, 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} f (n x) d x = a
$$

(voir, par exemple, II.3.2 (vol. I)). 

I.4.13. On a 

$$
\begin{array}{c} \int_ {0} ^ {1} \frac {f (x)}{f (x) + f (1 - x)} d x = \int_ {0} ^ {1 / 2} \frac {f (x)}{f (x) + f (1 - x)} d x + \int_ {1 / 2} ^ {1} \frac {f (x)}{f (x) + f (1 - x)} d x \\ = \int_ {0} ^ {1 / 2} \frac {f (x)}{f (x) + f (1 - x)} d x + \int_ {0} ^ {1 / 2} \frac {f (1 - x)}{f (x) + f (1 - x)} d x = \frac {1}{2}. \end{array}
$$

I.4.14. On a 

$$
\begin{array}{l} \int_ {- a} ^ {a} \frac {f (x)}{1 + e ^ {x}} d x = \int_ {- a} ^ {0} \frac {f (x)}{1 + e ^ {x}} d x + \int_ {0} ^ {a} \frac {f (x)}{1 + e ^ {x}} d x \\ \qquad = \int_ {0} ^ {a} \frac {e ^ {t} f (t)}{1 + e ^ {t}} d t + \int_ {0} ^ {a} \frac {f (x)}{1 + e ^ {x}} d x \\ \qquad = \int_ {0} ^ {a} f (x) d x. \end{array}
$$

I.4.15. S’il existe $x _ { 0 } \in [ a , b ]$ tel que $f ( x _ { 0 } ) > 0$ alors par continuité de $f ,$ $f ( x ) > 0$ sur un intervalle $[ \alpha , \beta ] \subset [ a , b ]$ . Donc 

$$
\int_ {a} ^ {b} f (x) d x \geqslant \int_ {\alpha} ^ {\beta} f (x) d x > 0,
$$

contradiction. 

I.4.16. Soit $a \leqslant x _ { 0 } < x _ { 0 } + h \leqslant b$ Par hypothèse et d’après la première formule de la moyenne (voir I.1.26), 

$$
0 = \int_ {x _ {0}} ^ {x _ {0} + h} f (x) d x = f (x _ {0} + \theta h) h
$$

où $\theta \in [ 0 , 1 ]$ . Donc $f ( x _ { 0 } + \theta h ) = 0$ . Puisque l’on peut choisir arbitrairement $h > 0$ , on voit que $f ( x _ { 0 } ) = 0$ 

I.4.17. En prenant $g = f$ , on obtient $\begin{array} { r } { \int _ { a } ^ { b } \left( f ( x ) \right) ^ { 2 } d x = 0 } \end{array}$ et, d’après le résultat de $\mathrm { I } . 4 . 1 5 , f ( x ) \equiv 0$ 

I.4.18. On observe d’abord que si $f$ est Riemann-intégrable sur $[ a , b ]$ , alors 

$$
\lim _ {n \to + \infty} \int_ {a + \frac {1}{n}} ^ {b} f (x) d x = \int_ {a} ^ {b} f (x) d x.
$$

En efet, 

$$
\left| \int_ {a} ^ {b} f (x) d x - \int_ {a + \frac {1}{n}} ^ {b} f (x) d x \right| \leqslant \frac {M}{n}
$$

où $M \ : = \ : \operatorname* { s u p } \left\{ | f ( x ) | : x \in [ a , b ] \right\}$ . On pose, pour un entier n sufisamment grand, 

$$
g (x) = \left\{ \begin{array}{l l} n f \left(a + \frac {1}{n}\right) (x - a) & \text {si} x \in \left[ a, a + \frac {1}{n} \right], \\ f (x) & \text {si} x \in \left[ a + \frac {1}{n}, b - \frac {1}{n} \right], \\ - n f \left(b - \frac {1}{n}\right) (x - b) & \text {si} x \in \left[ b - \frac {1}{n}, b \right]. \end{array} \right.
$$

On a alors, par hypothèse, 

$$
\begin{array}{l} 0 = \int_ {a} ^ {b} f (x) g (x) d x \\ = \int_ {a} ^ {a + \frac {1}{n}} n f \left(a + \frac {1}{n}\right) (x - a) f (x) d x + \int_ {a + \frac {1}{n}} ^ {b - \frac {1}{n}} (f (x)) ^ {2} d x \\ - \int_ {b - \frac {1}{n}} ^ {b} n f \left(b - \frac {1}{n}\right) (x - b) f (x) d x. \end{array}
$$

On note maintenant que 

$$
\left| \int_ {a} ^ {a + \frac {1}{n}} n f \left(a + \frac {1}{n}\right) (x - a) f (x) d x \right| \leqslant M ^ {2} \frac {1}{2 n},
$$

ce qui montre que 

$$
\lim _ {n \rightarrow + \infty} \int_ {a} ^ {a + \frac {1}{n}} n f \left(a + \frac {1}{n}\right) (x - a) f (x) d x = 0.
$$

En conclusion, on obtient 

$$
\lim _ {n \to + \infty} \int_ {a + \frac {1}{n}} ^ {b - \frac {1}{n}} (f (x)) ^ {2} d x = \int_ {a} ^ {b} (f (x)) ^ {2} d x = 0,
$$

ce qui, combiné avec le résultat de I.4.15, donne $f ( x ) \equiv 0$ 

I.4.19. On va utiliser le résultat de I.4.16. 

(a) On remarque que, pour tout $x ,$ 

$$
\int_ {- x} ^ {x} f (t) d t = \int_ {0} ^ {x} \left(f (- t) + f (t)\right) d t = 0.
$$

Ceci implique clairement que 

$$
\int_ {x} ^ {y} \left(f (- t) + f (t)\right) d t = 0
$$

pour tous x et y, ce qui, combiné avec le résultat de I.4.16, donne $f ( - t ) + f ( t ) = 0$ 

(b) La démonstration est semblable. 

(c) On a 

$$
\int_ {x} ^ {x + T} f (t) d t = \int_ {x} ^ {0} f (t) d t + \int_ {0} ^ {T} f (t) d t + \int_ {0} ^ {x} f (t + T) d t,
$$

ce qui, combiné avec l’hypothèse, montre que 

$$
\int_ {0} ^ {x} \left(f (t + T) - f (t)\right) d t = 0 \quad \text { pour   tout } x \in \mathbb {R}.
$$

Comme en (a), on obtient donc $f ( t + T ) - f ( t ) = 0 .$ 

I.4.20. 

(a) D’après la première formule de la moyenne (voir I.1.26), il existe $x _ { n } \in [ n , n + 1 ]$ tels que 

$$
n ^ {4} \int_ {n} ^ {n + 1} \frac {x d x}{x ^ {5} + 1} = \frac {n ^ {4} x _ {n}}{x _ {n} ^ {5} + 1} \xrightarrow [ n \to + \infty ]{} 1.
$$

(b) On a 

$$
n ^ {3} \int_ {n} ^ {2 n} {\frac {d x}{(x + 1) ^ {4}}} <   n ^ {3} \int_ {n} ^ {2 n} {\frac {x d x}{x ^ {5} + 1}} <   n ^ {3} \int_ {n} ^ {2 n} {\frac {d x}{x ^ {4}}}.
$$

Donc, 

$$
\lim _ {n \to + \infty} n ^ {3} \int_ {n} ^ {2 n} \frac {x d x}{x ^ {5} + 1} = \frac {7}{2 4}.
$$

(c) Puisque ln $\left( x + { \frac { x ^ { 5 } } { n } } \right) { \xrightarrow { } } \qquad \quad$ ln x uniformément sur [1 , 2], on a, d’après le résultat de I.3.9, 

$$
\lim _ {n \to + \infty} \int_ {1} ^ {2} \ln \left(x + \frac {x ^ {5}}{n}\right) d x = \int_ {1} ^ {2} \ln x d x = 2 \ln 2 - 1.
$$

(d) On a 

$$
\int_ {\pi} ^ {2 \pi} \frac {x d x}{\mathrm{Arctan} (n x)} = \frac {1}{n ^ {2}} \int_ {n \pi} ^ {2 n \pi} \frac {x d x}{\mathrm{Arctan} x}.
$$

Puisque 

$$
\lim _ {n \to + \infty} \left(\frac {x}{\mathrm{Arctan} x} - \frac {x}{\pi / 2}\right) = \frac {4}{\pi^ {2}},
$$

étant donné $\varepsilon > 0$ , il existe $x _ { 0 }$ tel que 

$$
\frac {4}{\pi^ {2}} + \frac {2 x}{\pi} - \varepsilon <   \frac {x}{\mathrm{Arctan} x} <   \frac {4}{\pi^ {2}} + \frac {2 x}{\pi} + \varepsilon
$$

si $x > x _ { 0 }$ . Donc, pour x sufisamment grand, 

$$
3 \pi \left(1 + \frac {\frac {4}{\pi^ {2}} - \varepsilon}{3 n}\right) <   \frac {1}{n ^ {2}} \int_ {n \pi} ^ {2 n \pi} \frac {x d x}{\operatorname{Arctan} x} <   3 \pi \left(1 + \frac {\frac {4}{\pi^ {2}} + \varepsilon}{3 n}\right).
$$

Il s’ensuit que 

$$
\begin{array}{l} e ^ {\frac {1}{3} \left(\frac {4}{\pi^ {2}} - \varepsilon\right)} \leqslant \varliminf_ {n \to + \infty} \left(\frac {1}{3 \pi} \int_ {\pi} ^ {2 \pi} \frac {x   d x}{\mathrm{Arctan} (n x)}\right) ^ {n} \\ \leqslant \varlimsup_ {n \to + \infty} \left(\frac {1}{3 \pi} \int_ {\pi} ^ {2 \pi} \frac {x   d x}{\mathrm{Arctan} (n x)}\right) ^ {n} \leqslant e ^ {\frac {1}{3} \left(\frac {4}{\pi^ {2}} + \varepsilon\right)}. \end{array}
$$

En faisant tendre ε vers 0, on obtient 

$$
\lim _ {n \to + \infty} \left(\frac {1}{3 \pi} \int_ {\pi} ^ {2 \pi} \frac {x d x}{\mathrm{Arctan} (n x)}\right) ^ {n} = \exp \left(\frac {4}{3 \pi^ {2}}\right).
$$

I.4.21. 

(a) On sait que sin $\textstyle t \geqslant { \frac { 2 } { \pi } } t$ pour $t \in [ 0 , { \frac { \pi } { 2 } } ]$ . Donc, 

$$
0 \leqslant \int_ {0} ^ {\pi / 2} e ^ {- R \sin t} d t \leqslant \int_ {0} ^ {\pi / 2} e ^ {- \frac {2}{\pi} R t} d t = \frac {\pi}{2 R} (1 - e ^ {- R}),
$$

d’où 

$$
\lim _ {R \to + \infty} \int_ {0} ^ {\pi / 2} e ^ {- R \sin t} d t = 0.
$$

(b) On se donne $\varepsilon > 0$ sufisamment petit. La suite $\{ \sqrt [ n ] { x } \}$ est alors uniformément convergente vers 1 sur $[ \varepsilon , \pi ]$ . Donc, d’après le résultat de I.3.9, 

$$
\lim _ {n \to + \infty} \int_ {\varepsilon} ^ {\pi} \sqrt [ n ]{x} \sin x d x = \int_ {\varepsilon} ^ {\pi} \sin x d x = 1 + \cos \varepsilon .
$$

De plus, 

$$
\int_ {0} ^ {\varepsilon} \sqrt [ n ]{x} \sin x d x <   \varepsilon \sqrt [ n ]{\varepsilon} <   \varepsilon
$$

pour $0 < \varepsilon < 1$ . On voit, en faisant tendre $\varepsilon$ vers $0 ^ { + }$ , que 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {\pi} \sqrt [ n ]{x} \sin x d x = 2.
$$

(c) On se donne $\varepsilon > 0$ sufisamment petit et on écrit 

$$
\int_ {0} ^ {\pi / 2} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x = \int_ {0} ^ {\pi / 2 - \varepsilon} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x + \int_ {\pi / 2 - \varepsilon} ^ {\pi / 2} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x.
$$

Puisque $\{ \sin ^ { n } x \}$ converge vers 0 uniformément sur $[ 0 , \frac { \pi } { 2 } - \varepsilon ]$ , on obtient 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2 - \varepsilon} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x = 0.
$$

De plus, pour $n \in \mathbb { N } ^ { * }$ , 

$$
0 <   \int_ {\pi / 2 - \varepsilon} ^ {\pi / 2} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x <   \frac {\varepsilon}{\sqrt {1 + \frac {\pi}{2} - \varepsilon}}.
$$

Le passage à la limite lorsque $\varepsilon$ tend vers 0 donne 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2} \frac {\sin^ {n} x}{\sqrt {1 + x}} d x = 0.
$$

## I.4.22. Soit $0 < \varepsilon < 1$ . On a

$$
\int_ {0} ^ {1} f (x ^ {n}) d x = \int_ {0} ^ {1 - \varepsilon} f (x ^ {n}) d x + \int_ {1 - \varepsilon} ^ {1} f (x ^ {n}) d x
$$

et, d’après la première formule de la moyenne (voir I.1.26), 

$$
\int_ {0} ^ {1 - \varepsilon} f (x ^ {n}) d x = f (\xi^ {n}) (1 - \varepsilon) \quad \text { o   u } \quad 0 \leqslant \xi \leqslant 1 - \varepsilon .
$$

Donc, 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {1 - \varepsilon} f (x ^ {n}) d x = f (0) (1 - \varepsilon).
$$

De plus, 

$$
\left| \int_ {1 - \varepsilon} ^ {1} f (x ^ {n}) d x \right| \leqslant M \varepsilon \quad \text { o   u } \quad M = \sup \left\{\left| f (x) \right|: x \in [ 0, 1 ] \right\}.
$$

On en déduit que 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} f (x ^ {n}) d x = f (0).
$$

I.4.23. Les problèmes I.4.23–I.4.30 sont empruntés à [8]. Puisque 

$$
F (x) = \int_ {a} ^ {x} f (t) d t - \int_ {x} ^ {b} f (t) d t
$$

est continue sur $[ a , b ]$ et $F ( a ) = - F ( b )$ , d’après la propriété des valeurs intermédiaires, il existe $\theta \in [ a , b ]$ tel que $F ( \theta ) = 0$ 

## I.4.24. Posons

$$
F (x) = e ^ {- x} \int_ {a} ^ {x} f (t) d t.
$$

Par hypothèse, $F ( a ) = F ( b ) = 0 . \mathrm { D } ^ { \prime }$ après le théorème des accroissements finis, il existe $\theta \in ] a , b [$ tel que 

$$
F ^ {\prime} (\theta) = e ^ {- \theta} f (\theta) - e ^ {- \theta} \int_ {a} ^ {\theta} f (t) d t = 0.
$$

## I.4.25. On considère

$$
F (x) = \frac {1}{x} \int_ {a} ^ {x} f (t) d t.
$$

Par hypothèse, $F ( a ) = F ( b ) = 0$ . D’après le théorème des accroissements finis, il existe $\theta \in ] a , b [$ tel que 

$$
F ^ {\prime} (\theta) = - \frac {1}{\theta^ {2}} \int_ {a} ^ {\theta} f (t) d t + \frac {1}{\theta} f (\theta) = 0.
$$

I.4.26. Il sufit d’appliquer le théorème des accroissements finis généralisé aux fonctions 

$$
F (x) = \int_ {a} ^ {x} f (t) d t \quad \mathrm{et} \quad G (x) = \int_ {a} ^ {x} g (t) d t.
$$

## I.4.27. On pose

$$
F (x) = \int_ {a} ^ {x} f (t) d t \int_ {x} ^ {b} g (t) d t.
$$

Puisque $F ( a ) = F ( b ) = 0$ , il existe $\theta \in ] a , b [$ tel que $F ^ { \prime } ( \theta ) = 0$ . 

## I.4.28. On considère

$$
F (x) = e ^ {- x} \int_ {a} ^ {x} f (t) d t \int_ {x} ^ {b} g (t) d t
$$

et on applique le théorème des accroissements finis. 

I.4.29. On pose 

$$
F (x) = \int_ {0} ^ {x} f (t) d t + \int_ {1 - x} ^ {1} f (t) d t
$$

et on remarque que 

$$
F (0) = 0 \quad \mathrm{et} \quad F (1) = 2 \int_ {0} ^ {1} f (t) d t.
$$

Puisque F est continue sur [0 , 1], il existe $\theta ( n )$ tel que 

$$
\frac {1}{n} \int_ {0} ^ {1} f (x) d x = \int_ {0} ^ {\theta (n)} f (x) d x + \int_ {1 - \theta (n)} ^ {1} f (x) d x.
$$

De plus, d’après le théorème des accroissements finis, 

$$
\frac {1}{n} \int_ {0} ^ {1} f (x) d x = \theta (n) \bigl (f (\xi_ {1} (n)) + f (\xi_ {2} (n)) \bigr),
$$

où $0 \leqslant \xi _ { 1 } ( n ) \leqslant \theta ( n )$ et $1 - \theta ( n ) \leqslant \xi _ { 2 } ( n ) \leqslant 1$ . Finalement, 

$$
n \theta (n) = \frac {\int_ {0} ^ {1} f (x) d x}{f (\xi_ {1} (n)) + f (\xi_ {2} (n))} \xrightarrow [ n \to + \infty ]{} \frac {\int_ {0} ^ {1} f (x) d x}{f (0) + f (1)}.
$$

I.4.30. On a 

$$
\int_ {0} ^ {1} f (x) d x = \left[ (x - 1) f (x) \right] _ {0} ^ {1} - \int_ {0} ^ {1} (x - 1) f ^ {\prime} (x) d x.
$$

On a donc, d’après le théorème des accroissements finis, 

$$
\int_ {0} ^ {1} f (x) d x = f (0) - f ^ {\prime} (\theta) \int_ {0} ^ {1} (x - 1) d x.
$$

I.4.31. Comme dans la démonstration du problème précédent, on a 

$$
\begin{array}{c} \int_ {0} ^ {1} f (x)   d x = f (0) - \int_ {0} ^ {1} (x - 1) f ^ {\prime} (x)   d x \\ = f (0) - \left[ \frac {(x - 1) ^ {2}}{2}   f ^ {\prime} (x) \right] _ {0} ^ {1} + \int_ {0} ^ {1} \frac {(x - 1) ^ {2}}{2}   f ^ {\prime \prime} (x)   d x, \end{array}
$$

ce qui, combiné avec le théorème des accroissements finis, donne le résultat voulu. 

I.4.32. On pose 

$$
F (x) = \int_ {0} ^ {x} f (t) d t,
$$

on obtient $F ^ { \prime \prime } ( 0 ) = f ^ { \prime } ( 0 ) \neq 0$ et, d’après la formule de Taylor avec reste sous la forme de Peano (voir, par exemple, II.3.1 (vol. II)), 

$$
F (x) = F (0) + F ^ {\prime} (0) x + \frac {1}{2} F ^ {\prime \prime} (0) x ^ {2} + o \left(x ^ {2}\right).
$$

De même, 

$$
f (\theta) x = F ^ {\prime} (\theta) x = x (F ^ {\prime} (0) + F ^ {\prime \prime} (0) \theta + o (\theta)).
$$

Par hypothèse, 

$$
F ^ {\prime} (0) x + \frac {1}{2} F ^ {\prime \prime} (0) x ^ {2} + o \left(x ^ {2}\right) = x \left(F ^ {\prime} (0) + F ^ {\prime \prime} (0) \theta + o (\theta)\right),
$$

ce qui donne 

$$
\lim _ {x \to 0 ^ {+}} \frac {\theta (x)}{x} = \frac {1}{2}.
$$

I.4.33. Soit $\varepsilon$ un réel donné tel que $\begin{array} { r } { 0 < \varepsilon < \frac { b - a } { 2 } } \end{array}$ . Puisque $f$ est strictement croissante, $\begin{array} { r } { \frac { f ( b - \varepsilon ) } { f ( b - 2 \varepsilon ) } > 1 } \end{array}$ . Il existe donc un entier strictement positif $p _ { 0 }$ tel que 

$$
\left(\frac {f (b - \varepsilon)}{f (b - 2 \varepsilon)}\right) ^ {p} > \frac {b - a}{\varepsilon}
$$

pour $p > p _ { 0 }$ ou, de façon équivalente, 

$$
(f (b - \varepsilon)) ^ {p} > \frac {b - a}{\varepsilon} (f (b - 2 \varepsilon)) ^ {p}.
$$

Puisque 

$$
\int_ {a} ^ {b} (f (x)) ^ {p} d x > \int_ {b - \varepsilon} ^ {b} (f (b - \varepsilon)) ^ {p} d x,
$$

on voit que 

$$
\begin{array}{c} \frac {1}{b - a} \int_ {a} ^ {b} (f (x)) ^ {p} d x > \frac {1}{b - a} \int_ {b - \varepsilon} ^ {b} (f (b - \varepsilon)) ^ {p} d x \\ = \frac {\varepsilon (f (b - \varepsilon)) ^ {p}}{b - a} > (f (b - 2 \varepsilon)) ^ {p}. \end{array}
$$

On en déduit que $\theta ( p )$ doit vérifier $\theta ( p ) > b - 2 \varepsilon$ pour $p > p _ { 0 }$ ce qui signifie que $\operatorname* { l i m } _ { p  + \infty } \theta ( p ) = b$ 

## I.4.34. Clairement,

$$
\int_ {a} ^ {b} P (x) f (x) d x = 0
$$

pour tout polynôme P. D’après le théorème d’approximation de Weierstrass (voir, par exemple, III.1.33 (vol. II)), il existe une suite de polynômes $\{ P _ { n } \}$ uniformément convergente sur [a, b] vers f. Donc, d’après le résultat de I.3.9, 

$$
\int_ {a} ^ {b} f ^ {2} (x) d x = \lim _ {n \to + \infty} \int_ {a} ^ {b} P _ {n} (x) f (x) d x = 0,
$$

ce qui donne $f ( x ) \equiv 0$ sur $[ a , b ]$ . 

## I.4.35. Par hypothèse,

$$
\int_ {a} ^ {b} P (x) f (x) d x = 0
$$

pour tout polynôme P de degré inférieur ou égal à N. On suppose, contrairement à la proposition, que $a \leqslant x _ { 1 } < x _ { 2 } < \cdots < x _ { m } \leqslant b , m \leqslant N$ , sont les zéros de $f . \mathrm { O n }$ choisit alors les points $x _ { i _ { 1 } } , \ldots , x _ { i _ { r } }$ où f change de signe. On peut, sans perte de généralité, supposer que $f ( x ) \geqslant 0$ dans $[ a , x _ { i _ { 1 } } ] , f ( x ) \leqslant 0$ dans $[ x _ { i _ { 1 } } , x _ { i _ { 2 } } ]$ , et ainsi de suite. On pose 

$$
P (x) = \prod_ {k = 1} ^ {r} (x _ {i _ {k}} - x).
$$

On a alors $P ( x ) f ( x ) \geqslant 0$ sur $[ a , b ]$ et $P ( x ) f ( x ) > 0$ sur chacun des intervalles $] a , x _ { i _ { 1 } } [ , ] x _ { i _ { 1 } } , x _ { i _ { 2 } } [ , . . . , ] x _ { i _ { m } } , b [$ . On en déduit que 

$$
\int_ {a} ^ {b} P (x) f (x) d x > 0,
$$

bien que P soit un polynôme de degré inférieur ou égal à N. Contradiction. 

## I.4.36. Soit $f \in \mathcal { C } _ { [ - a , a ] }$

(a) On remarque d’abord que, par hypothèse, 

$$
\begin{array}{c} \int_ {- a} ^ {a} (f (x) + f (- x))   x ^ {2 n}   d x = \int_ {- a} ^ {a} f (x) x ^ {2 n}   d x + \int_ {- a} ^ {a} f (- x)   (- x) ^ {2 n}   d x \\ = 2 \int_ {- a} ^ {a} f (x) x ^ {2 n}   d x = 0. \end{array}
$$

De plus, 

$$
\int_ {- a} ^ {a} (f (x) + f (- x)) x ^ {2 n + 1} d x = \int_ {- a} ^ {a} f (x) x ^ {2 n + 1} d x - \int_ {- a} ^ {a} f (- x) (- x) ^ {2 n + 1} d x.
$$

On voit donc que 

$$
\int_ {- a} ^ {a} \left(f (x) + f (- x)\right) x ^ {n} d x = 0 \quad \text { pour } \quad n \in \mathbb {N}
$$

et le résultat cherché découle de I.4.34. 

(b) La démonstration se mène comme en (a). 

I.4.37. La première formule de la moyenne (voir I.1.26) donne 

$$
\begin{array}{c} \int_ {a} ^ {b} (f (x + h) - f (x)) d x = \int_ {a + h} ^ {b + h} f (x) d x - \int_ {a} ^ {b} f (x) d x \\ = \int_ {a + h} ^ {a} f (x) d x + \int_ {b} ^ {b + h} f (x) d x \\ = - h f (a + \theta h) + h f (b + \theta^ {\prime} h), \end{array}
$$

où $\theta , \theta ^ { \prime } \in [ 0 , 1 ]$ . La continuité de f donne alors 

$$
\lim _ {h \to 0} \frac {1}{h} \int_ {a} ^ {b} (f (x + h) - f (x)) d x = f (b) - f (a).
$$

I.4.38. On a 

$$
g (x) = \int_ {a + x} ^ {b + x} f (u) d u.
$$

Donc, 

$$
g ^ {\prime} (x) = f (b + x) - f (a + x).
$$

I.4.39. On obtient, en utilisant la règle de L’Hospital : 

(a) 

$$
\lim _ {x \to + \infty} \frac {\int_ {1} ^ {x} \ln \left(1 + \frac {1}{\sqrt {t}}\right) d t}{\sqrt {x}} = \lim _ {x \to + \infty} \frac {\ln \left(1 + \frac {1}{\sqrt {x}}\right)}{\frac {1}{2 \sqrt {x}}} = 2.
$$

(b) 

$$
\lim _ {x \to 0} \frac {\int_ {x} ^ {1} \frac {\cos t}{t ^ {2}} d t}{\frac {1}{x}} = \lim _ {x \to 0} \cos x = 1.
$$

(c) 

$$
\lim _ {x \to 0 ^ {+}} \frac {\int_ {0} ^ {x ^ {2}} \sin {\sqrt {t}} d t}{x ^ {3}} = \lim _ {x \to 0 ^ {+}} \frac {2 x \sin x}{3 x ^ {2}} = \frac {2}{3}.
$$

(d) 

$$
\lim _ {x \to + \infty} \left(\frac {1}{x ^ {a}} \int_ {0} ^ {x} \ln \frac {P (t)}{Q (t)} d t\right) = \lim _ {x \to + \infty} \frac {\ln P (x) - \ln Q (x)}{a x ^ {a - 1}} = 0.
$$

I.4.40. On obtient, en utilisant la règle de L’Hospital : 

$$
\lim _ {x \to + \infty} \left(\frac {1}{\ln x} \int_ {0} ^ {x} \frac {d t}{\sqrt [ 5 ]{1 + t ^ {5}}}\right) = \lim _ {x \to + \infty} \frac {x}{\sqrt [ 5 ]{1 + x ^ {5}}} = 1.\tag{a}
$$

(b) 

$$
\lim _ {x \to 0} \left(\frac {1}{x} \int_ {0} ^ {x} (1 + \sin t) ^ {\frac {1}{t}} d t\right) = \lim _ {x \to 0} (1 + \sin x) ^ {\frac {1}{x}} = e,
$$

car 

$$
\lim _ {x \to 0} \frac {\ln (1 + \sin x)}{x} = \lim _ {x \to 0} \frac {\cos x}{1 + \sin x} = 1.\tag{c}
$$

$$
\lim _ {x \to 0 ^ {+}} \left(\frac {1}{x ^ {2}} \int_ {0} ^ {x} t ^ {1 + t} d t\right) = \lim _ {x \to 0 ^ {+}} \frac {x ^ {x}}{2} = \frac {1}{2}.\tag{d}
$$

$$
\begin{array}{r l} \lim _ {x \to + \infty} \frac {1}{x ^ {2}} \ln \int_ {0} ^ {x} e ^ {t ^ {2}} d t & = \lim _ {x \to + \infty} \frac {e ^ {x ^ {2}}}{2 x \int_ {0} ^ {x} e ^ {t ^ {2}} d t} \\ & = \lim _ {x \to + \infty} \frac {2 x e ^ {x ^ {2}}}{2 \int_ {0} ^ {x} e ^ {t ^ {2}} d t + 2 x e ^ {x ^ {2}}} \\ & = \lim _ {x \to + \infty} \frac {e ^ {x ^ {2}} + 2 x ^ {2} e ^ {x ^ {2}}}{2 e ^ {x ^ {2}} + 2 x ^ {2} e ^ {x ^ {2}}} = 1. \end{array}
$$

Donc, $\begin{array} { r } { \underset { x \to + \infty } { \operatorname* { l i m } } \left( \int _ { 0 } ^ { x } e ^ { t ^ { 2 } } d t \right) ^ { 1 / x ^ { 2 } } = e . } \end{array}$ 

I.4.41. Si $A = | f ( x _ { 0 } ) | = \operatorname* { m a x } \left\{ | f ( x ) | : x \in [ 0 , 1 ] \right\}$ , on a alors, pour $p > 0$ 

$$
\left(\int_ {0} ^ {1} | f (x) | ^ {p} d x\right) ^ {1 / p} \leqslant \left(\int_ {0} ^ {1} A ^ {p}\right) ^ {1 / p} = A.
$$

D’autre part, par continuité de la fonction f, étant donné $\varepsilon > 0$ , il existe un intervalle $[ \alpha , \beta ] \subset [ 0 , 1 ]$ tel que $| f ( x ) | \geqslant A - { \frac { \varepsilon } { 2 } }$ pour $x \in [ \alpha , \beta ]$ . En conséquence, 

$$
\begin{array}{c} \left(\int_ {0} ^ {1} | f (x) | ^ {p} d x\right) ^ {1 / p} \geqslant \left(\int_ {\alpha} ^ {\beta} | f (x) | ^ {p} d x\right) ^ {1 / p} \geqslant \left(\int_ {\alpha} ^ {\beta} \left(A - \frac {\varepsilon}{2}\right) ^ {p}\right) ^ {1 / p} \\ = \left(A - \frac {\varepsilon}{2}\right) (\beta - \alpha) ^ {1 / p} \geqslant A - \varepsilon \end{array}
$$

pour p sufisamment grand. 

I.4.42. Soit $y _ { 0 } \in [ c , d ]$ et $\varepsilon > 0$ choisis arbitrairement. Puisque $f$ est uniformément continue sur R, il existe $\delta > 0$ tel que 

$$
\left| f (x _ {1}, y _ {1}) - f (x _ {2}, y _ {2}) \right| <   \frac {\varepsilon}{b - a}
$$

si $( x _ { 1 } , y _ { 1 } ) , ( x _ { 2 } , y _ { 2 } ) \in \mathbf { R }$ et $\sqrt { ( x _ { 1 } - x _ { 2 } ) ^ { 2 } + ( y _ { 1 } - y _ { 2 } ) ^ { 2 } } < \delta$ et pour $| y - y _ { 0 } | < \delta$ 

$$
\left| I (y) - I \left(y _ {0}\right) \right| \leqslant \int_ {a} ^ {b} \left| f (x, y) - f (x, y _ {0}) \right| <   \varepsilon .
$$

I.4.43. Par définition, 

$$
{\frac {d}{d y}} \int_ {a} ^ {b} f (x, y) d x = \lim _ {h \to 0} \int_ {a} ^ {b} {\frac {f (x , y + h) - f (x , y)}{h}} d x.
$$

La dérivée partielle $\frac { \partial f } { \partial y }$ étant continue sur R, elle y est aussi uniformément continue. Donc, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que pour $x \in [ a , b ]$ et $| h | < \delta$ 

$$
\left| \frac {\partial f}{\partial y} (x, y + h) - \frac {\partial f}{\partial y} (x, y) \right| <   \frac {\varepsilon}{b - a}.
$$

 D’où, par le théorème des accroissements finis, 

$$
\begin{array}{r l} & {\left| \int_ {a} ^ {b} \frac {f (x , y + h) - f (x , y)}{h} d x - \int_ {a} ^ {b} \frac {\partial f}{\partial y} (x, y) d x \right|} \\ & {\qquad \leqslant \int_ {a} ^ {b} \left| \frac {\partial f}{\partial y} (x, y + \theta h) - \frac {\partial f}{\partial y} (x, y) \right| d x <   \varepsilon ,} \end{array}
$$

ce qui prouve que 

$$
{\frac {d}{d y}} \int_ {a} ^ {b} f (x, y) d x = \int_ {a} ^ {b} {\frac {\partial f}{\partial y}} (x, y) d x.
$$

I.4.44. On obtient, en appliquant la règle de L’Hospital et le résultat du problème précédent, 

$$
\begin{array}{r l} \lim _ {p \to 0} \ln \left(\int_ {0} ^ {1} (f (x)) ^ {p}   d x\right) ^ {1 / p} & = \lim _ {p \to 0} \frac {\ln \int_ {0} ^ {1} (f (x)) ^ {p}   d x}{p} \\ & = \lim _ {p \to 0} \frac {\int_ {0} ^ {1} (f (x)) ^ {p} \ln (f (x))   d x}{\int_ {0} ^ {1} (f (x)) ^ {p}   d x} \\ & = \int_ {0} ^ {1} \ln f (x)   d x, \end{array}
$$

car 

$$
(f (x)) ^ {p} \ln (f (x)) \xrightarrow [ p \to 0 ]{} \ln f (x) \quad \text { et } \quad (f (x)) ^ {p} \xrightarrow [ p \to 0 ]{} 1
$$

uniformément sur [0 , 1]. 

## I.4.45. On obtient, en utilisant le résultat de I.4.41,

$$
\begin{array}{r l} & {\underset {p \to - \infty} {\lim} \left(\int_ {0} ^ {1} (f (x)) ^ {p} d x\right) ^ {1 / p} = \underset {p \to \infty} {\lim} \left(\int_ {0} ^ {1} (f (x)) ^ {- p} d x\right) ^ {- 1 / p}} \\ & {\qquad = \underset {p \to \infty} {\lim} \frac {1}{\left(\int_ {0} ^ {1} \frac {d x}{(f (x)) ^ {p}}\right) ^ {1 / p}}} \\ & {\qquad = \frac {1}{\max \left\{\frac {1}{f (x)} : x \in [ 0 , 1 ] \right\}}} \\ & {\qquad = \min \left\{f (x): x \in [ 0, 1 ] \right\}.} \end{array}
$$

I.4.46. On va utiliser l’inégalité suivante (voir, par exemple, II.5.30 (vol. II)) : 

$$
\sum_ {k = 0} ^ {N} \frac {x ^ {k}}{k !} > e ^ {x} - \frac {x}{N} e ^ {x} + \frac {x}{N} \quad \text { pour } \quad x > 0.
$$

Si on pose 

$$
F (x) = \int_ {0} ^ {x} e ^ {- t} \left(1 + \frac {t}{1 !} + \frac {t ^ {2}}{2 !} + \dots + \frac {t ^ {2 N}}{(2 N) !}\right) d t,
$$

on obtient alors, avec l’inégalité précédente, 

$$
F (2 N) = \int_ {0} ^ {2 N} e ^ {- t} \left(1 + \frac {t}{1 !} + \frac {t ^ {2}}{2 !} + \dots + \frac {t ^ {2 N}}{(2 N) !}\right) d t
$$

$$
> \int_ {0} ^ {2 N} \left(1 - \frac {t}{2 N} + e ^ {- t} \frac {t}{2 N}\right) d t > N.
$$

D’autre part, 

$$
F (N) = \int_ {0} ^ {N} e ^ {- t} \left(1 + \frac {t}{1 !} + \frac {t ^ {2}}{2 !} + \dots + \frac {t ^ {2 N}}{(2 N) !}\right) d t <   \int_ {0} ^ {N} 1 d t = N.
$$

La fonction $F$ étant continue, le résultat cherché découle de la propriété des valeurs intermédiaires. 

## I.4.47. On pose

$$
P (x) = a _ {n} x ^ {n} + a _ {n - 1} x ^ {n - 1} + \dots + a _ {0}.
$$

Par hypothèse, 

$$
\int_ {0} ^ {1} (P (x)) ^ {2} d x = a _ {0} \int_ {0} ^ {1} P (x) d x.
$$

D’autre part, 

$$
\int_ {0} ^ {1} x ^ {k} P (x) d x = \frac {a _ {n}}{n + k + 1} + \frac {a _ {n - 1}}{n + k} + \dots + \frac {a _ {0}}{k + 1} \quad (k \in \mathbb {N})
$$

et, par hypothèse, 

$$
{\frac {a _ {n}}{n + k + 1}} + {\frac {a _ {n - 1}}{n + k}} + \dots + {\frac {a _ {0}}{k + 1}} = 0 \quad \mathrm{pour} \quad k = 1, \ldots , n.
$$

On observe maintenant que 

$$
\frac {a _ {n}}{n + k + 1} + \frac {a _ {n - 1}}{n + k} + \dots + \frac {a _ {0}}{k + 1} = \frac {Q (k)}{(k + 1) \ldots (n + k + 1)},\tag{1}
$$

où $Q$ est un polynôme de degré au plus n. Puisque que $Q ( k ) ~ = ~ 0$ pour $k = 1 , 2 , \ldots , n$ , il existe une constante C telle que 

$$
Q (k) = C (k - 1) (k - 2) \dots (k - n).
$$

En prenant $k = 0$ dans (1), on voit que 

$$
\int_ {0} ^ {1} P (x) d x = \frac {a _ {n}}{n + 1} + \frac {a _ {n - 1}}{n} + \dots + \frac {a _ {0}}{1} = (- 1) ^ {n} \frac {C}{n + 1}.
$$

En multipliant maintenant (1) par $k + 1$ , puis en prenant $k = - 1$ , on obtient $a _ { 0 } = ( - 1 ) ^ { n } ( n + 1 ) C$ . Donc, 

$$
a _ {0} = (n + 1) ^ {2} \int_ {0} ^ {1} P (x) d x,
$$

ce qui implique le résultat cherché. 

I.4.48. Si $\textstyle I ( y ) = \int _ { a } ^ { b } f ( x , y )$ dx, d’après I.4.42, $I ( y )$ est alors continue sur $[ c , d ]$ . L’intégrale dans le premier membre de l’égalité à prouver existe donc. De plus, si 

$$
g (z) = \int_ {c} ^ {z} I (y) d y \quad \text { et } \quad h (z) = \int_ {a} ^ {b} \left(\int_ {c} ^ {z} f (x, y) d y\right) d x,
$$

alors $g ^ { \prime } ( z ) = I ( z )$ pour $z \in [ c , d ]$ et, d’après I.4.42, la fonction 

$$
F (x, z) = \int_ {c} ^ {z} f (x, y) d y
$$

est continue par rapport à x. Il est clair que $\begin{array} { r } { \frac { \partial F } { \partial z } \left( x , z \right) = f ( x , z ) } \end{array}$ est continue sur R. Donc, d’après I.4.43, $h ^ { \prime } ( z ) = I ( z )$ , d’où $h ^ { \prime } ( z ) = g ^ { \prime } ( z ) = f ( z )$ pour $z \in [ c , d ]$ et $h ( z ) = g ( z ) + C$ . Puisque $h ( c ) = g ( c ) = 0$ on voit que $C = 0$ , ce qui conclut la démonstration. 

I.4.49. Puisque $\operatorname* { l i m } _ { x \to 0 ^ { + } } { \frac { x ^ { b } - x ^ { a } } { \ln x } } = 0 { \mathrm { ~ e t ~ } } \operatorname* { l i m } _ { x \to 1 ^ { - } } { \frac { x ^ { b } - x ^ { a } } { \ln x } } = b - a$ l’intégrale est bien définie. D’après I.4.48, on a 

$$
\begin{array}{c} \int_ {0} ^ {1} \frac {x ^ {b} - x ^ {a}}{\ln x} d x = \int_ {0} ^ {1} \left(\int_ {a} ^ {b} x ^ {y} d y\right) d x = \int_ {a} ^ {b} \left(\int_ {0} ^ {1} x ^ {y} d x\right) d y \\ = \int_ {a} ^ {b} \left[ \frac {x ^ {y + 1}}{y + 1} \right] _ {x = 0} ^ {x = 1} d y = \ln \frac {1 + b}{1 + a}. \end{array}
$$

## I.5. Intégrales impropres

I.5.1. 

(a) On a 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} \frac {d x}{\sin^ {4} x + \cos^ {4} x} = 8 \int_ {0} ^ {\pi / 4} \frac {d x}{\sin^ {4} x + \cos^ {4} x}} \\ & {\qquad = 8 \int_ {0} ^ {\pi / 4} \frac {d x}{\cos^ {2} (2 x) + \frac {1}{2} \sin^ {2} (2 x)}} \\ & {\qquad = 8 \int_ {0} ^ {\pi / 4} \frac {1}{\cos^ {2} (2 x)} \left(\frac {d x}{1 + \frac {1}{2} \tan^ {2} (2 x)}\right)} \\ & {\qquad = 4 \int_ {0} ^ {\pi / 4} \frac {d x}{1 + \frac {1}{2} \tan^ {2} (2 x)} d (\tan (2 x))} \\ & {\qquad = 4 \int_ {0} ^ {+ \infty} \frac {d t}{1 + \frac {1}{2} t ^ {2}}} \\ & {\qquad = 2 \pi \sqrt {2}.} \end{array}
$$

(b) On a 

$$
\int_ {0} ^ {\pi / 2} \ln (\sin x) d x = \int_ {0} ^ {\pi / 2} \ln \left(\cos \left(\frac {\pi}{2} - x\right)\right) d x = \int_ {0} ^ {\pi / 2} \ln (\cos x) d x.
$$

Donc, 

$$
\begin{array}{c} \int_ {0} ^ {\pi / 2} \ln (\sin x) d x = \frac {1}{2} \int_ {0} ^ {\pi / 2} \ln \frac {\sin 2 x}{2} d x = \frac {1}{4} \int_ {0} ^ {\pi} \ln \frac {\sin x}{2} d x \\ = \frac {1}{2} \int_ {0} ^ {\pi / 2} (\ln (\sin x) - \ln 2) d x. \end{array}
$$

En conséquence, 

$$
\int_ {0} ^ {\pi / 2} \ln (\sin x) d x = - \frac {\pi}{2} \ln 2.
$$

(c) On montre par récurrence que 

$$
\int_ {0} ^ {1} x ^ {n} (1 - x) ^ {\alpha} d x = \frac {n !}{(\alpha + 1) (\alpha + 2) \dots (\alpha + n + 1)}.
$$

Pour $n = 0$ et $\alpha > - 1$ , on a 

$$
\int_ {0} ^ {1} (1 - x) ^ {\alpha} d x = \frac {1}{\alpha + 1} = \frac {0 !}{\alpha + 1}.
$$

On suppose que l’égalité est vérifiée au rang n et on intègre par parties pour obtenir 

$$
\begin{array}{l} \int_ {0} ^ {1} x ^ {n + 1} (1 - x) ^ {\alpha} d x = \int_ {0} ^ {1} x ^ {n + 1} \left(\frac {- (1 - x) ^ {\alpha + 1}}{\alpha + 1}\right) ^ {\prime} d x \\ \qquad = \frac {n + 1}{\alpha + 1} \int_ {0} ^ {1} x ^ {n} (1 - x) ^ {\alpha + 1} d x \\ \qquad = \frac {(n + 1) !}{(\alpha + 1) (\alpha + 2) \ldots (\alpha + n + 1) (\alpha + n + 2)}. \end{array}
$$

(d) Une intégration par parties donne 

$$
I _ {n} = \int_ {0} ^ {1} (- \ln x) ^ {n} d x = n \int_ {0} ^ {1} (- \ln x) ^ {n - 1} d x = n I _ {n - 1}.
$$

Puisque que $I _ { 1 } = 1$ , on en déduit que $I _ { n } = n !$ 

(e) Le changement de variable $\textstyle t = 1 - { \frac { x } { n } }$ donne 

$$
\begin{array}{r l} \int_ {0} ^ {n} \frac {1 - \left(1 - \frac {x}{n}\right) ^ {n}}{x} d x & = \int_ {0} ^ {1} \frac {1 - t ^ {n}}{1 - t} d t \\ & = \int_ {0} ^ {1} \left(1 + t + t ^ {2} + \dots + t ^ {n - 1}\right) d t \\ & = 1 + \frac {1}{2} + \frac {1}{3} + \dots + \frac {1}{n}. \end{array}
$$

(f) On obtient, en intégrant n fois par parties, 

$$
\begin{array}{l} \int_ {0} ^ {1} x ^ {n} \ln^ {n} x d x = - \frac {n}{n + 1} \int_ {0} ^ {1} x ^ {n} \ln^ {n - 1} x d x \\ \qquad = \frac {n (n - 1)}{(n + 1) ^ {2}} \int_ {0} ^ {1} x ^ {n} \ln^ {n - 2} x d x \\ \qquad = \dots = (- 1) ^ {n} \frac {n !}{(n + 1) ^ {n + 1}}. \end{array}
$$

(g) Si $n = 1$ , alors $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \frac { d x } { ( 1 + x ^ { 2 } ) ^ { n } } = \frac { \pi } { 2 } . \mathrm { ~ S i ~ } n > 1 } \end{array}$ , le changement de variable x = tan t donne 

$$
\begin{array}{c} \int_ {0} ^ {+ \infty} \frac {d x}{(1 + x ^ {2}) ^ {n}} = \int_ {0} ^ {\pi / 2} \cos^ {2 n} t \cos^ {- 2} t d t = \int_ {0} ^ {\pi / 2} \cos^ {2 n - 2} t d t \\ = \frac {1 \times 3 \times \ldots \times (2 n - 3)}{2 \times 4 \times \ldots \times (2 n - 2)} \times \frac {\pi}{2}, \end{array}
$$

la dernière égalité provenant de I.4.1(b). 

(h) Le changement de variable $t = x - \sqrt { x ^ { 2 } - 1 }$ donne 

$$
\int_ {1} ^ {+ \infty} \frac {d x}{x ^ {2} \sqrt {x ^ {2} - 1}} = \int_ {0} ^ {1} \frac {4 t}{(1 + t ^ {2}) ^ {2}} d t = 1.
$$

(i) On remarque d’abord que 

$$
\int_ {0} ^ {+ \infty} {\frac {\ln x}{x ^ {2} + a ^ {2}}} d x = \int_ {0} ^ {1} {\frac {\ln x}{x ^ {2} + a ^ {2}}} d x + \int_ {1} ^ {+ \infty} {\frac {\ln x}{x ^ {2} + a ^ {2}}} d x
$$

et chacune des intégrales du second membre converge. De plus, 

$$
\begin{array}{r l} & {\int_ {0} ^ {+ \infty} \frac {\ln x}{x ^ {2} + a ^ {2}} d x = \int_ {0} ^ {a} \frac {\ln x}{x ^ {2} + a ^ {2}} d x + \int_ {a} ^ {+ \infty} \frac {\ln x}{x ^ {2} + a ^ {2}} d x} \\ & {\qquad = \int_ {0} ^ {a} \frac {\ln x}{x ^ {2} + a ^ {2}} d x + \int_ {a} ^ {0} \frac {\ln (a ^ {2} / t)}{(a ^ {2} / t) ^ {2} + a ^ {2}} (- \frac {a ^ {2}}{t ^ {2}}) d t} \\ & {\qquad = \int_ {0} ^ {a} \frac {\ln x}{x ^ {2} + a ^ {2}} d x + \int_ {0} ^ {a} \frac {2 \ln a - \ln t}{t ^ {2} + a ^ {2}} d t} \\ & {\qquad = \int_ {0} ^ {a} \frac {2 \ln a}{t ^ {2} + a ^ {2}} d t = \frac {\pi \ln a}{2 a}.} \end{array}
$$

(j) On a 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\ln x}{(x ^ {2} + a ^ {2}) ^ {2}} d x & = \frac {1}{a ^ {3}} \int_ {0} ^ {+ \infty} \frac {\ln a + \ln t}{(1 + t ^ {2}) ^ {2}} d t \\ & = \frac {1}{a ^ {3}} \int_ {0} ^ {+ \infty} \frac {\ln a}{(1 + t ^ {2}) ^ {2}} d t + \frac {1}{a ^ {3}} \int_ {0} ^ {+ \infty} \frac {\ln t}{(1 + t ^ {2}) ^ {2}} d t \\ & = \frac {\pi \ln a}{4 a ^ {3}} + \frac {1}{a ^ {3}} \int_ {0} ^ {+ \infty} \frac {\ln t}{(1 + t ^ {2}) ^ {2}} d t, \end{array}
$$

la dernière égalité venant de (g). Le changement de variable $t = \tan x$ donne alors 

$$
\begin{array}{r l} & {\int_ {0} ^ {+ \infty} \frac {\ln t}{(1 + t ^ {2}) ^ {2}} d t = \int_ {0} ^ {\frac {\pi}{2}} \cos^ {2} x \ln (\tan x) d x} \\ & {\qquad = \int_ {0} ^ {\frac {\pi}{2}} \frac {1 + \cos 2 x}{2} \ln (\tan x) d x} \\ & {\qquad = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} \cos 2 x \ln (\tan x) d x,} \end{array}
$$

car $\textstyle \int _ { 0 } ^ { \frac { \pi } { 2 } }$ ln $( \tan x ) d x = 0$ (voir la solution de (b)). Finalement, une inté- gration par parties donne 

$$
\int_ {0} ^ {\frac {\pi}{2}} \cos 2 x \ln (\tan x) d x = 0 - \int_ {0} ^ {\frac {\pi}{2}} \frac {\sin 2 x}{2} \times \frac {1}{\tan x} \times \frac {1}{\cos^ {2} x} d x = - \frac {\pi}{2}.
$$

(k) On voit, en utilisant le changement de variable $t = \pi - x$ , que 

$$
I = \int_ {0} ^ {\pi} \ln (1 + \cos x) d x = \int_ {0} ^ {\pi} \ln (1 - \cos t) d t.
$$

On a donc, par symétrie de sin x et d’après (b), 

$$
\begin{array}{c} 2 I = \int_ {0} ^ {\pi} \ln \left(1 + \cos^ {2} x\right) d x = 2 \int_ {0} ^ {\pi} \ln (\sin x) d x \\ = 4 \int_ {0} ^ {\pi / 2} \ln (\sin x) d x = - 2 \pi \ln 2. \end{array}
$$

(l) Le changement de variable $x = \tan t$ et (b) donnent 

$$
\int_ {0} ^ {+ \infty} \ln \left(x + \frac {1}{x}\right) \frac {d x}{1 + x ^ {2}} = \int_ {0} ^ {\pi / 2} \ln \left(\frac {1}{\sin t \cos t}\right) d t = \pi \ln 2.
$$

## I.5.2. On observe que

$$
f _ {\alpha} (x) = - \left(\frac {\alpha}{x} - \left[ \frac {\alpha}{x} \right]\right) + \alpha \left(\frac {1}{x} - \left[ \frac {1}{x} \right]\right).
$$

Puisque 

$$
\int_ {\alpha / (j + 1)} ^ {\alpha / j} \left(\frac {\alpha}{x} - \left[ \frac {\alpha}{x} \right]\right) d x = \alpha \int_ {1 / (j + 1)} ^ {1 / j} \left(\frac {1}{x} - \left[ \frac {1}{x} \right]\right) d x
$$

pour $j \in \mathbb { N } ^ { * }$ , on a 

$$
\begin{array}{c} \int_ {0} ^ {1} f _ {\alpha} (x) = - \int_ {0} ^ {\alpha} \left(\frac {\alpha}{x} - \left[ \frac {\alpha}{x} \right]\right) d x - \int_ {\alpha} ^ {1} \left(\frac {\alpha}{x} - \left[ \frac {\alpha}{x} \right]\right) d x + \alpha \int_ {0} ^ {1} \left(\frac {1}{x} - \left[ \frac {1}{x} \right]\right) d x \\ = - \int_ {\alpha} ^ {1} \left(\frac {\alpha}{x} - \left[ \frac {\alpha}{x} \right]\right) d x = \alpha \ln \alpha . \end{array}
$$

I.5.3. On suppose, par exemple, que f est croissante sur ]0 , 1[. On a alors 

$$
\int_ {0} ^ {1 - \frac {1}{n}} f (x) d x \leqslant \frac {f \left(\frac {1}{n}\right) + f \left(\frac {2}{n}\right) + \cdots + f \left(\frac {n - 1}{n}\right)}{n} \leqslant \int_ {\frac {1}{n}} ^ {1} f (x) d x,
$$

ce qui implique le résultat cherché. 

I.5.4. On peut supposer, sans perte de généralité, que $f$ est décroissante et $\operatorname* { l i m } _ { x \to 1 ^ { - } } f ( x )$ est finie. On a alors 

$$
\int_ {\frac {1}{n}} ^ {1} f (x) d x \leqslant \frac {f \left(\frac {1}{n}\right) + f \left(\frac {2}{n}\right) + \cdots + f \left(\frac {n - 1}{n}\right)}{n}.
$$

Donc, $\begin{array} { r } { \operatorname* { l i m } _ { \varepsilon \to 0 ^ { + } } \int _ { \varepsilon } ^ { 1 } f ( x ) } \end{array}$ dx existe et est finie. 

## I.5.5. On considère

$$
f (x) = \frac {1}{x} - \frac {1}{1 - x}.
$$

La fonction $f$ est décroissante sur $| 0 , 1 [ ,$ on a 

$$
\lim _ {n \to + \infty} \frac {f \left(\frac {1}{n}\right) + f \left(\frac {2}{n}\right) + \cdots + f \left(\frac {n - 1}{n}\right)}{n} = 0,
$$

mais l’intégrale impropre $\textstyle \int _ { 0 } ^ { 1 } f ( x )$ dx n’existe pas. 

I.5.6. 

(a) On voit, en prenant $f ( x ) = \ln x ,$ , que 

$$
\lim _ {n \to + \infty} \frac {\ln {\frac {1}{n}} + \ln {\frac {2}{n}} + \cdots + \ln {\frac {n - 1}{n}}}{n} = - 1.
$$

Donc, 

$$
\lim _ {n \to + \infty} \frac {\sqrt [ n ]{n !}}{n} = \frac {1}{e}.
$$

(b) On obtient, en prenant $\begin{array} { r } { f ( x ) = \ln \sin ( \frac { \pi x } { 2 } ) } \end{array}$ pour $x \in ] 0 , 1 ]$ et en utilisant I.5.1(b), 

$$
\lim _ {n \to + \infty} \sqrt [ n ]{\sin {\frac {\pi}{2 n}} \sin {\frac {2 \pi}{2 n}} \dots \sin {\frac {(n - 1) \pi}{2 n}}} = \frac {1}{2}.
$$

(c) On pose 

$$
a _ {n} = \frac {1}{n} \sum_ {k = 1} ^ {n} (\ln k) ^ {2} - \left(\frac {1}{n} \sum_ {k = 1} ^ {n} \ln k\right) ^ {2}.
$$

On a alors 

$$
\begin{array}{c} a _ {n} = \frac {1}{n} \sum_ {k = 1} ^ {n} \left(\ln \frac {k}{n} + \ln n\right) ^ {2} - \left(\frac {1}{n} \sum_ {k = 1} ^ {n} \left(\ln \frac {k}{n} + \ln n\right)\right) ^ {2} \\ = \frac {1}{n} \sum_ {k = 1} ^ {n - 1} \left(\ln \frac {k}{n}\right) ^ {2} - \left(\frac {1}{n} \sum_ {k = 1} ^ {n - 1} \ln \frac {k}{n}\right) ^ {2}. \end{array}
$$

Donc, d’après I.5.3 et I.5.1(d), 

$$
\lim _ {n \to + \infty} a _ {n} = \int_ {0} ^ {1} (\ln x) ^ {2} d x - \left(\int_ {0} ^ {1} \ln x d x\right) ^ {2} = 2 - 1 = 1.
$$

I.5.7. $\mathrm { O n }$ remarque d’abord que le théorème de Cauchy (voir, par exemple, I.1.37 (vol. II)) implique le critère suivant pour la convergence des intégrales impropres : pour $g \colon \left] a , b \right] \longrightarrow \mathbb { R }$ , l’intégrale impropre $\textstyle \int _ { a } ^ { b } g ( x )$ dx converge si et seulement si, étant donné $\varepsilon \ > \ 0$ , il existe $\delta \ > \ 0$ tel que $\begin{array} { r } { \left| \int _ { a _ { 1 } } ^ { a _ { 2 } } g ( x ) d x \right| < \varepsilon } \end{array}$ pour tous $a _ { 1 }$ et $a _ { 2 }$ tels que $a < a _ { 1 } < a + \delta$ et $a < a _ { 2 } < a + \delta$ Il s’ensuit, par hypothèse, que 

$$
\lim _ {x \to 0 ^ {+}} \int_ {x} ^ {2 x} t ^ {\alpha} f (t) d t = 0.
$$

Clairement, on peut supposer qu’il existe $x _ { 0 } > 0$ tel que f est soit strictement positive, soit strictement négative sur $] 0 , x _ { 0 } [$ . Si f est strictement positive sur $] 0 , x _ { 0 } [$ et décroissante, alors 

$$
\int_ {x} ^ {2 x} t ^ {\alpha} f (t)   d t > \left\{ \begin{array}{l l} f (2 x) x ^ {\alpha} x & \text { si } \alpha \geqslant 0, \\ f (2 x) (2 x) ^ {\alpha} x & \text { si } \alpha <   0. \end{array} \right.
$$

De même, si $f$ est strictement positive sur $] 0 , x _ { 0 } [$ et croissante, alors 

$$
\int_ {x} ^ {2 x} t ^ {\alpha} f (t)   d t > \left\{ \begin{array}{l l} f (x) x ^ {\alpha} x & \text { si } \alpha \geqslant 0, \\ f (x) (2 x) ^ {\alpha} x & \text { si } \alpha <   0. \end{array} \right.
$$

Les inégalités précédentes impliquent $\operatorname* { l i m } _ { x \to 0 ^ { + } } f ( x ) x ^ { \alpha + 1 } = 0$ Un raisonnement analogue s’applique au cas où f est strictement négative sur $] 0 , x _ { 0 } [$ 

I.5.8. 

(a) On a 

$$
\int_ {2} ^ {+ \infty} \frac {d x}{x \ln x} = \lim _ {x \to + \infty} \ln \ln x - \ln \ln 2 = + \infty .
$$

(b) Puisque 

$$
\frac {\sin^ {2} x}{1 + x ^ {2}} \leqslant \frac {1}{1 + x ^ {2}},
$$

l’intégrale converge. 

(c) Le changement de variable  ln $x = t$ donne 

$$
\int_ {0} ^ {1} (- \ln x) ^ {a} d x = \int_ {0} ^ {+ \infty} t ^ {a} e ^ {- t} d t = \int_ {0} ^ {1} t ^ {a} e ^ {- t} d t + \int_ {1} ^ {+ \infty} t ^ {a} e ^ {- t} d t.
$$

Puisque 

$$
\lim _ {t \to + \infty} \frac {t ^ {a} e ^ {- t}}{t ^ {- 2}} = 0,
$$

la dernière intégrale converge pour tout réel a. De plus, puisque 

$$
\lim _ {t \to 0 ^ {+}} \frac {t ^ {a} e ^ {- t}}{t ^ {a}} = 1,
$$

l’intégrale $\textstyle \int _ { 0 } ^ { 1 } t ^ { a } e ^ { - t } d t$ converge si et seulement si l’intégrale $\textstyle \int _ { 0 } ^ { 1 } t ^ { a } d t$ converge, autrement dit, si et seulement si $a > - 1$ 

(d) Comme en (c), 

$$
\int_ {0} ^ {1} \frac {d x}{x ^ {a} (- \ln x) ^ {b}} = \int_ {0} ^ {+ \infty} t ^ {- b} e ^ {- (1 - a) t} d t.
$$

On vérifie facilement que cette dernière intégrale diverge vers $+ \infty$ pour tout b si $a \geqslant 1$ . Puisque, pour $a < 1$ 

$$
\int_ {0} ^ {+ \infty} t ^ {- b} e ^ {- (1 - a) t} d t = (1 - a) ^ {b - 1} \int_ {0} ^ {+ \infty} t ^ {- b} e ^ {- t} d t,
$$

on déduit de la solution de (c) que notre intégrale converge si et seulement si $a < 1$ et $b < 1$ 

(e) La divergence de l’intégrale se déduit de l’inégalité 

$$
\int_ {0} ^ {+ \infty} {\frac {x}{1 + x ^ {2} \sin^ {2} x}} d x \geqslant \int_ {0} ^ {+ \infty} {\frac {x}{1 + x ^ {2}}} d x.
$$

I.5.9. Puisque $\begin{array} { r } { f ( t ) + \frac { 1 } { f ( t ) } \geqslant 2 } \end{array}$ on voit que 

$$
\int_ {a} ^ {x} f (t) g (t) d t + \int_ {a} ^ {x} \frac {g (t)}{f (t)} d t \geqslant 2 \int_ {a} ^ {x} g (t) d t.
$$

On obtient le résultat voulu en faisant tendre x $\mathrm { v e r s } + \infty .$ 

I.5.10. L’énoncé découle immédiatement de la définition de l’intégrale impropre et du théorème de Cauchy donné, par exemple, en I.1.37 (vol. II). 

I.5.11. Supposons que l’intégrale $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge et que $\{ a _ { n } \} , a _ { n } > a$ est une suite croissante divergente vers + . On a alors 

$$
\begin{array}{c} \int_ {a} ^ {+ \infty} f (x) d x = \lim _ {n \to + \infty} \int_ {a} ^ {a _ {n}} f (x) d x = \lim _ {n \to + \infty} \sum_ {k = 1} ^ {n} \int_ {a _ {k - 1}} ^ {a _ {k}} f (x) d x \\ = \sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} f (x) d x. \end{array}
$$

D’autre part, si la série précédente converge pour toute suite croissante $\{ a _ { n } \}$ divergente vers + , alors la limite $\operatorname* { l i m } _ { x \to + \infty } \int _ { a } ^ { x } f ( t )$ dt existe et est égale à la somme de la série. 

Si f est positive, la fonction $\textstyle F ( x ) = \int _ { a } ^ { x } f ( t )$ dt est alors croissante. De plus, s’il existe une suite croissante $\{ a _ { n } \} , a _ { n } > a$ divergente vers + pour laquelle la série (1) converge, alors F est majorée par la somme de cette série. Donc la limite $\operatorname* { l i m } _ { x \to + \infty } F ( x )$ existe. 

I.5.12. D’après le résultat du problème précédent, l’intégrale converge si et seulement si 

$$
\sum_ {n = 0} ^ {+ \infty} \int_ {n \pi} ^ {(n + 1) \pi} \frac {d x}{1 + x ^ {a} \sin^ {2} x} = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {\pi} \frac {d x}{1 + (x + n \pi) ^ {a} \sin^ {2} x} <   + \infty .
$$

On remarque alors que 

$$
\begin{array}{c} \int_ {0} ^ {\pi} \frac {d x}{1 + ((n + 1) \pi) ^ {a} \sin^ {2} x} \leqslant \int_ {0} ^ {\pi} \frac {d x}{1 + (x + n \pi) ^ {a} \sin^ {2} x} \\ \leqslant \int_ {0} ^ {\pi} \frac {d x}{1 + (n \pi) ^ {a} \sin^ {2} x}. \end{array}
$$

De plus, on a 

$$
\int_ {0} ^ {\pi} \frac {d x}{1 + b ^ {2} \sin^ {2} x} = 2 \int_ {0} ^ {\pi / 2} \frac {d x}{1 + b ^ {2} \sin^ {2} x}.
$$

On voit alors, en faisant le changement de variable $y = \tan x ,$ , que 

$$
\int_ {0} ^ {\pi / 2} \frac {d x}{1 + b ^ {2} \sin^ {2} x} = \int_ {0} ^ {+ \infty} \frac {d y}{1 + (b ^ {2} + 1) y ^ {2}} = \frac {\pi}{2 \sqrt {b ^ {2} + 1}}.
$$

On en déduit alors que l’intégrale converge pour $a \ > \ 2$ et diverge pour $0 < a \leqslant 2$ 

I.5.13. Non. Prenez $f ( x ) = e ^ { - x } + g ( x ) , x \in \mathbb { R } _ { + }$ , où 

$$
g (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in \left[ 0, \frac {7}{4} \right], \\ 1 & \text {si} x = 2, 3, \ldots \\ n ^ {2} (x - n) + 1 & \text {si} x \in \left[ n - n ^ {- 2}, n \right], n = 2, 3, \ldots \\ - n ^ {2} (x - n) + 1 & \text {si} x \in \left[ n, n + n ^ {- 2} \right], n = 2, 3, \ldots \\ 0 & \text {sinon}. \end{array} \right.
$$

I.5.14. Oui, elle l’implique. En efet, si on $\mathrm { n } \mathrm { { } a }$ pas $\operatorname* { l i m } _ { x \to + \infty } f ( x ) = 0$ il existe alors $\varepsilon > 0$ et une suite $\{ x _ { n } \}$ tendant vers + telle que $x _ { n + 1 } - x _ { n } > 2 \varepsilon$ et telle que $f ( x _ { n } ) \geqslant \varepsilon . \mathrm { ~ D ~ }$ ’après le théorème des accroissements finis, 

$$
f (x) = f (x _ {n}) + f ^ {\prime} (\xi_ {n}) (x - x _ {n}), \quad x _ {n} <   \xi_ {n} <   x <   x _ {n} + \frac {\varepsilon}{4}.
$$

En conséquence, 

$$
f (x) > \varepsilon - 2 \frac {\varepsilon}{4} = \frac {\varepsilon}{2} \quad \mathrm{pour} x \in \left[ x _ {n}, x _ {x} + \frac {\varepsilon}{4} \right]
$$

et 

$$
\begin{array}{c} \int_ {a} ^ {+ \infty} f (x) d x \geqslant \sum_ {n = 1} ^ {+ \infty} \int_ {x _ {n}} ^ {x _ {n + 1}} f (x) d x > \sum_ {n = 1} ^ {+ \infty} \int_ {x _ {n}} ^ {x _ {n} + \varepsilon / 4} f (x) d x \\ \geqslant \sum_ {n = 1} ^ {+ \infty} \frac {\varepsilon^ {2}}{8} = + \infty . \end{array}
$$

Contradiction. 

I.5.15. On suppose, contrairement à l’énoncé, que l’on n’a pas lim $f ( x ) = 0$ Il existe alors un réel $\varepsilon \quad > \quad 0$ et une suite croissante x + $\{ x _ { n } \}$ tendant vers + telle que soit $f ( x _ { n } ) \geqslant \varepsilon$ pour tout n, soit $f ( x _ { n } ) \leqslant - \varepsilon$ pour tout n. Supposons, par exemple, que $f ( x _ { n } ) \ \geqslant \ \varepsilon$ pour tout n. Par continuité uniforme de f, il existe $\delta > 0$ tel que $\begin{array} { r } { | f ( t ) - f ( s ) | < \frac { \varepsilon } { 2 } \mathrm { s i } | t - s | < \delta } \end{array}$ Donc, pour $t \in [ x _ { n } - \delta , x _ { n } + \delta ]$ , on obtient $\begin{array} { r } { f ( t ) > \frac { \varepsilon } { 2 } } \end{array}$ , d’où 

$$
\int_ {x _ {n} - \delta} ^ {x _ {n} + \delta} f (x) d x > \varepsilon \delta .\tag{1}
$$

D’autre part, puisque l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx converge, d’après le théorème de Cauchy (voir I.5.10), il existe $a _ { 0 } > a$ tel que pour $a _ { 2 } > a _ { 1 } > a _ { 0 }$ 

$$
\left| \int_ {a _ {1}} ^ {a _ {2}} f (x) d x \right| <   \varepsilon \delta ,
$$

ce qui contredit (1). 

De plus, on peut remarquer que si $f$ est continue sur $[ a , + \infty [$ et lim $f ( x ) = 0$ , f est alors uniformément continue sur $[ a , + \infty [$ (voir, par x + exemple, I.5.7(b) (vol. II)). 

On notera aussi que le résultat de I.5.14 est un cas particulier de ce problème. 

I.5.16. Soit $\{ x _ { n } \}$ une suite croissante tendant vers $+ \infty$ Étant donné $\varepsilon > 0$ il existe alors $n _ { 0 }$ tel que 

$$
\int_ {x _ {n _ {0}}} ^ {+ \infty} f (x) d x <   \varepsilon .
$$

Donc, par monotonie de $f ,$ pour $n > n _ { 0 }$ 

$$
(x _ {n} - x _ {n _ {0}}) f (x _ {n}) \leqslant \int_ {x _ {n _ {0}}} ^ {x _ {n}} f (x) d x \leqslant \int_ {x _ {n _ {0}}} ^ {+ \infty} f (x) d x <   \varepsilon
$$

et 

$$
0 \leqslant x _ {n} f (x _ {n}) \leqslant \frac {x _ {n}}{x _ {n} - x _ {n _ {0}}} \varepsilon .
$$

En faisant tendre n vers $+ \infty$ on obtient $0 \leqslant \varlimsup _ { n  + \infty } x _ { n } f ( x _ { n } ) \leqslant \varepsilon$ . Puisque l’on peut choisir ε arbitrairement, on voit que $\operatorname* { l i m } _ { n \to + \infty } x _ { n } f ( x _ { n } ) = 0$ 

Pour voir que la réciproque est fausse, considérez, par exemple, $\textstyle f ( x ) = { \frac { 1 } { x \ln x } }$ $( x \geqslant 2 )$ 

I.5.17. 

(a) On suppose, contrairement à l’énoncé, que $\textstyle \int _ { 1 } ^ { + \infty } { \frac { d x } { x \ln f ( x ) } } < + \infty$ . On voit, en utilisant le changement de variable $x = e ^ { t }$ , que $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \frac { d t } { \ln f ( e ^ { t } ) } < + \infty } \end{array}$ Le résultat du problème précédent implique $\operatorname* { l i m } _ { x \to + \infty } { \frac { x } { \ln f ( e ^ { x } ) } } { \dot { = } } 0$ Donc, pour x sufisamment grand, $\begin{array} { r } { \frac { x } { \ln f ( e ^ { x } ) } < \frac { 1 } { 2 } , \mathrm { e t } \frac { e ^ { x } } { f ( e ^ { x } ) } < e ^ { - x } } \end{array}$ . En conséquence, $\textstyle \int _ { 1 } ^ { + \infty } { \frac { d x } { f ( x ) } }$ converge. Contradiction. 

(b) On pose 

$$
a _ {n} = e ^ {e ^ {e ^ {n}}} \quad (n \in \mathbb {N}).
$$

On définit f en posant $f ( x ) = a _ { n }$ pour $a _ { n - 1 } \leqslant x < a _ { n } , n \in \mathbb { N } ^ { * }$ . D’après I.5.11, on a 

$$
\int_ {e ^ {e}} ^ {+ \infty} \frac {d x}{f (x)} = \sum_ {n = 1} ^ {+ \infty} \frac {a _ {n} - a _ {n - 1}}{a _ {n}} = + \infty
$$

car $\operatorname* { l i m } _ { n \to + \infty } { \frac { a _ { n - 1 } } { a _ { n } } } = 0$ . D’autre part, 

$$
\begin{array}{c} \int_ {e ^ {e}} ^ {+ \infty} \frac {d x}{x \ln f (x) \ln (\ln f (x))} = \sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} \frac {d x}{x e ^ {e ^ {n}} e ^ {n}} \\ = \sum_ {n = 1} ^ {+ \infty} \frac {e ^ {e ^ {n}} - e ^ {e ^ {n - 1}}}{e ^ {e ^ {n}} e ^ {n}} <   \sum_ {n = 1} ^ {+ \infty} \frac {1}{e ^ {n}}. \end{array}
$$

I.5.18. Soit $\textstyle F ( x ) = \int _ { 0 } ^ { x } f ( t ) d t$ . On a $F ^ { \prime } x ) = f ( x )$ et, par hypothèse, 

$$
\lim _ {x \to + \infty} (F ^ {\prime} (x) + F (x)) = l, \quad l \in \mathbb {R}.
$$

$\mathrm { O n }$ déduit de II.2.32 (vol. II) que $\operatorname* { l i m } _ { x  + \infty } F ( x ) = l .$ , d’où 

$$
\lim _ {x \to + \infty} f (x) = \lim _ {x \to + \infty} F ^ {\prime} (x) = 0.
$$

I.5.19. Posons $\textstyle F ( x ) = \int _ { 0 } ^ { x } f ( t ) d t$ . Par hypothèse, $F$ est croissante et une intégration par parties donne 

$$
\frac {1}{n} \int_ {0} ^ {n} x f (x) d x = \frac {1}{n} \int_ {0} ^ {n} x d F (x) = F (n) - \frac {1}{n} \int_ {0} ^ {n} F (x) d x.
$$

On sait que $\operatorname* { l i m } _ { n \to + \infty } F ( n ) = \int _ { 0 } ^ { + \infty } f ( x ) d x < + \infty$ On montre alors que $\operatorname* { l i m } _ { n \to + \infty } { \frac { 1 } { n } } \int _ { 0 } ^ { n } F ( x ) d x = \operatorname* { l i m } _ { n \to + \infty } F ( n )$ . Par monotonie de F, on a 

$$
\frac {F (0) + \cdots + F (n - 1)}{n} \leqslant \frac {1}{n} \int_ {0} ^ {n} F (x) d x \leqslant \frac {F (1) + \cdots + F (n)}{n}
$$

et notre proposition se déduit de II.3.2 (vol. I). 

I.5.20. Puisque f est uniformément continue sur $[ a , + \infty [ ,$ il existe $\delta > 0$ tel que $| f ( s ) - f ( t ) | < 1 \mathrm { \ s i } | t - s | < \delta$ Supposons que $f$ ne soit pas bornée. Il existe alors une suite $\{ a _ { n } \}$ telle que $a _ { n + 1 } > a _ { n } + \delta { \mathrm { ~ e t ~ } } | f ( a _ { n } ) | \geqslant n$ Par hypothèse, 

$$
\begin{array}{c} \left| \int_ {a} ^ {a _ {n}} f (t) d t \right| \geqslant \left| \int_ {a _ {n} - \frac {\delta}{2}} ^ {a _ {n}} f (t) d t \right| - \left| \int_ {a} ^ {a _ {n} - \frac {\delta}{2}} f (t) d t \right| \\ \geqslant \left| \int_ {a _ {n} - \frac {\delta}{2}} ^ {a _ {n}} f (t) d t \right| - M. \end{array}
$$

De plus, on a $| f ( t ) - f ( a _ { n } ) | < 1$ pour $\textstyle t \in \left[ a _ { n } - { \frac { \delta } { 2 } } , a _ { n } \right]$ . Donc, 

$$
\left| \int_ {a _ {n} - \frac {\delta}{2}} ^ {a _ {n}} f (t) d t \right| \geqslant \left(| f (a _ {n}) | - 1\right) \frac {\delta}{2} \geqslant (n - 1) \frac {\delta}{2}
$$

et 

$$
\left| \int_ {a} ^ {a _ {n}} f (t) d t \right| \geqslant (n - 1) \frac {\delta}{2} - M.
$$

Contradiction. 

## I.5.21. Une intégration par parties donne

$$
\int_ {a} ^ {x} f (t) f ^ {\prime \prime} (t) d t = f (x) f ^ {\prime} (x) - f (a) f ^ {\prime} (a) - \int_ {a} ^ {x} \left(f ^ {\prime} (t)\right) ^ {2} d t.\tag{1}
$$

D’après l’inégalité $( f ( x ) ) ^ { 2 } + ( f ^ { \prime \prime } ( x ) ) ^ { 2 } \geqslant 2 | f ( x ) f ^ { \prime \prime } ( x ) |$ et les hypothèses, l’intégrale $\textstyle \int _ { a } ^ { + \infty } f ( t ) f ^ { \prime \prime } ( t )$ <sup>dt</sup> <sup>converge.</sup> <sup>Clairement,</sup> <sup>lorsque</sup> <sup>x</sup> <sup>tend</sup> <sup>vers</sup> <sup>+</sup>∞<sup>,</sup> $\textstyle \int _ { a } ^ { x } { ( f ^ { \prime } ( t ) ) ^ { 2 } } d { \dot { t } }$ <sup>soit</sup> <sup>converge,</sup> <sup>soit</sup> <sup>diverge</sup> <sup>vers</sup> <sup>+</sup>∞<sup>.</sup> <sup>Dans</sup> <sup>le</sup> <sup>second</sup> <sup>cas,</sup> d’après (1), $\operatorname* { l i m } _ { x \to + \infty } f ( x ) f ^ { \prime } ( x ) = + \infty$ et, puisque 

$$
f ^ {2} (x) - f ^ {2} (a) = \frac {1}{2} \int_ {a} ^ {x} f (t) f ^ {\prime} (t) d t,
$$

on voit que lim $f ^ { 2 } ( x ) = + \infty$ ce qui contredit la convergence de x $\textstyle \int _ { a } ^ { + \infty } f ^ { 2 } ( x ) d x$ . On a donc prouvé la convergence de $\textstyle \int _ { a } ^ { + \infty } ( f ^ { \prime } ( x ) ) ^ { 2 } d x$ 

I.5.22. On déduit du théorème de Cauchy (voir I.5.10) que l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x ) g ( x )$ dx converge si et seulement si, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que pour $a _ { 2 } > a _ { 1 } > a _ { 0 }$ 

$$
\left| \int_ {a _ {1}} ^ {a _ {2}} f (x) g (x) d x \right| <   \varepsilon .
$$

D’après la seconde formule de la moyenne (voir I.3.16), 

$$
\int_ {a _ {1}} ^ {a _ {2}} f (x) g (x) d x = g \left(a _ {1}\right) \int_ {a _ {1}} ^ {c} f (x) d x + g \left(a _ {2}\right) \int_ {c} ^ {a _ {2}} f (x) d x
$$

pour un certain $c \in [ a _ { 1 } , a _ { 2 } ]$ . Puisque g est bornée, il existe $C > 0$ tel que $| g ( x ) | \leqslant C$ pour $x \in [ a , + \infty [$ . D’après (1), l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x )$ dx existe et le théorème de Cauchy implique qu’il existe $a _ { 0 } > a$ tel que 

$$
\left| \int_ {a _ {1}} ^ {c} f (x) d x \right| <   \frac {\varepsilon}{2 C} \quad \mathrm{et} \quad \left| \int_ {c} ^ {a _ {2}} f (x) d x \right| <   \frac {\varepsilon}{2 C}
$$

pour $a _ { 1 } > a _ { 0 }$ . Donc, 

$$
\begin{array}{c} \left| \int_ {a _ {1}} ^ {a _ {2}} f (x) g (x) d x \right| \leqslant | g (a _ {1}) | \left| \int_ {a _ {1}} ^ {c} f (x) d x \right| + | g (a _ {2}) | \left| \int_ {c} ^ {a _ {2}} f (x) d x \right| \\ <   C \frac {\varepsilon}{2 C} + C \frac {\varepsilon}{2 C} = \varepsilon . \end{array}
$$

I.5.23. Comme dans la démonstration du test d’Abel, on montre que, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que 

$$
\left| \int_ {a _ {1}} ^ {a _ {2}} f (x) g (x) d x \right| <   \varepsilon
$$

pour $a _ { 2 } > a _ { 1 } > a _ { 0 }$ . Puisque $\operatorname* { l i m } _ { x  + \infty } { g ( x ) } = 0 \quad$ , il existe $a _ { 0 } > a$ tel que $\textstyle | g ( x ) | < { \frac { \varepsilon } { 4 C } }$ pour $x > a _ { 0 }$ . D’après la seconde formule de la moyenne et d’après (1), 

$$
\begin{array}{c} \left| \int_ {a _ {1}} ^ {a _ {2}} f (x) g (x) d x \right| \leqslant | g (a _ {1}) | \left| \int_ {a _ {1}} ^ {c} f (x) d x \right| + | g (a _ {2}) | \left| \int_ {c} ^ {a _ {2}} f (x) d x \right| \\ <   2 C \frac {\varepsilon}{4 C} + 2 C \frac {\varepsilon}{4 C} = \varepsilon . \end{array}
$$

I.5.24. 

(a) Puisque 

$$
\left| \int_ {1} ^ {b} \sin x d x \right| \leqslant 2 \quad \text { pour   tout } b > 1
$$

et puisque la fonction $x \mapsto { \frac { 1 } { x ^ { \alpha } } }$ tend de façon monotone vers 0 lorsque x tend vers + , la convergence de $\int _ { 1 } ^ { + \infty } { \frac { \sin x } { x ^ { \alpha } } }$ dx découle du test de Dirichlet. 

(b) Si l’intégrale impropre $\int _ { \frac { 1 } { x } } ^ { + \infty } { \frac { | \sin x | } { x } } d x$ convergeait, alors $\textstyle \int _ { 1 } ^ { + \infty } { \frac { \sin ^ { 2 } x } { x } }$ dx convergerait aussi (car si $\mathrm { n } ^ { 2 } x \leqslant | \sin x | )$ . Ceci donnerait 

$$
\frac {1}{2} \int_ {1} ^ {+ \infty} \frac {1 - \cos 2 x}{x} d x <   + \infty .\tag{1}
$$

Comme en (a), on peut prouver que $\displaystyle \int _ { 1 } ^ { + \infty } \frac { \cos { 2 x } } { x }$ dx converge. Ceci, combiné avec (1), impliquerait la convergence de $\textstyle \int _ { 1 } ^ { + \infty } { \frac { 1 } { x } }$ dx. Contradiction. 

(c) Le changement de variable $x = { \sqrt { t } }$ donne 

$$
\int_ {1} ^ {+ \infty} \sin (x ^ {2}) d x = \int_ {1} ^ {+ \infty} \frac {\sin t}{2 \sqrt {t}} d t.
$$

Donc, comme en (a), l’intégrale converge. 

(d) On applique le test de Dirichlet avec $\begin{array} { r } { g ( x ) = \frac { 1 } { x ^ { \alpha } } \operatorname { e t } f ( x ) = e ^ { \sin x } } \end{array}$ sin 2x car 

$$
\left| \int_ {1} ^ {b} e ^ {\sin x} \sin 2 x d x \right| = \left| \left[ 2 e ^ {\sin x} (\sin x - 1) \right] _ {1} ^ {b} \right| \leqslant 8 e
$$

pour tout $b > 1$ . 

(e) On pose 

$$
g (x) = \frac {\ln^ {\alpha} x}{x} \quad \mathrm{et} \quad f (x) = \sin x.
$$

On a alors 

$$
g ^ {\prime} (x) = \frac {\ln^ {\alpha - 1} x}{x ^ {2}} (\alpha - \ln x) <   0
$$

pour x sufisamment grand. Donc g décroît vers 0 et le test de convergence de Dirichlet s’applique. 

I.5.25. Si $\begin{array} { r } { \int _ { a } ^ { a + T } f ( x ) d x = 0 } \end{array}$ alors de même $\begin{array} { r } { \int _ { a } ^ { a + k T } f ( x ) d x = 0 } \end{array}$ pour $k \in \mathbb { N } ^ { * }$ Pour $b > a$ , on pose $\begin{array} { r } { k = \left[ \frac { b - a } { T } \right] } \end{array}$ . D’après le résultat de I.4.8, on a 

$$
\begin{array}{c} \left| \int_ {a} ^ {b} f (x) d x \right| = \left| \int_ {a + k T} ^ {b} f (x) d x \right| = \left| \int_ {a} ^ {b - k T} f (x) d x \right| \\ \leqslant \int_ {a} ^ {b - k T} | f (x) | d x \leqslant \int_ {a} ^ {a + T} | f (x) | d x = C. \end{array}
$$

Le premier énoncé est alors une conséquence immédiate du test de Dirichlet (voir I.5.23). 

Pour démontrer le second énoncé, on pose $\textstyle \int _ { a } ^ { a + T } f ( x ) d x = I \neq 0$ et on considère l’intégrale 

$$
\int_ {a} ^ {+ \infty} \left(f (x) - \frac {I}{T}\right) g (x) d x.
$$

Ce que l’on a déjà prouvé implique que cette intégrale converge. En consé- quence, $\textstyle \int _ { a } ^ { + \infty } f ( x ) g ( x )$ dx converge si et seulement si l’intégrale $\textstyle \int _ { a } ^ { + \infty } g ( x )$ dx converge. 

I.5.26. 

(a) Puisque 

$$
\int_ {0} ^ {2 \pi} \sin (\sin x) e ^ {\cos x} d x = \int_ {0} ^ {\pi} \sin (\sin x) e ^ {\cos x} d x + \int_ {\pi} ^ {2 \pi} \sin (\sin x) e ^ {\cos x} d x = 0,
$$

l’intégrale considérée converge. 

(b) On a 

$$
\begin{array}{c} \int_ {0} ^ {2 \pi} \sin (\sin x) e ^ {\sin x} d x = \int_ {0} ^ {\pi} \sin (\sin x) e ^ {\sin x} d x + \int_ {\pi} ^ {2 \pi} \sin (\sin x) e ^ {\sin x} d x \\ = \int_ {0} ^ {\pi} \left(e ^ {\sin x} - e ^ {- \sin x}\right) \sin (\sin x) d x > 0. \end{array}
$$

Donc l’intégrale diverge. 

I.5.27. On observe d’abord que lim $\frac { \sin x } { x ^ { \alpha } + \sin x }$ existe et est finie pour tout α x 0<sup>+</sup> strictement positif. On peut donc se limiter à étudier la convergence de 

$$
\int_ {2} ^ {+ \infty} \frac {\sin x}{x ^ {\alpha} + \sin x} d x.
$$

On a 

$$
{\frac {\sin x}{x ^ {\alpha} + \sin x}} = {\frac {\sin x}{x ^ {\alpha}}} - {\frac {\sin^ {2} x}{x ^ {\alpha} (x ^ {\alpha} + \sin x)}}.
$$

On sait (voir I.5.24(a)) que l’intégrale $\int _ { 2 } ^ { + \infty } { \frac { \sin { x } } { x ^ { \alpha } } }$ converge pour $\alpha > 0$ . Il sufit donc d’étudier l’intégrale 

$$
\int_ {2} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {\alpha} (x ^ {\alpha} + \sin x)} d x.\tag{1}
$$

Puisque 

$$
\frac {\sin^ {2} x}{x ^ {\alpha} (x ^ {\alpha} + 1)} \leqslant \frac {\sin^ {2} x}{x ^ {\alpha} (x ^ {\alpha} + \sin x)} \leqslant \frac {\sin^ {2} x}{x ^ {\alpha} (x ^ {\alpha} - 1)},\tag{2}
$$

on voit que l’intégrale (1) converge pour $\alpha > \frac { 1 } { 2 }$ En appliquant le résultat de I.5.25, on trouve que l’intégrale $\begin{array} { r } { \int _ { 2 } ^ { + \infty } \frac { \sin ^ { 2 } \overline { { x } } } { x ^ { \alpha } ( x ^ { \alpha } + \sin x ) } } \end{array}$ dx diverge pour $\alpha \leqslant \frac { 1 } { 2 }$ $\mathrm { O n }$ déduit donc de (2) que l’intégrale (1) diverge aussi si $\alpha \leqslant \frac { 1 } { 2 }$ . L’intégrale étudiée converge pour $\alpha > \frac { 1 } { 2 }$ 

## I.5.28. Puisque

$$
\int_ {a} ^ {+ \infty} f (x) d x = \int_ {a} ^ {+ \infty} (x f (x)) \frac {1}{x} d x,
$$

l’énoncé découle du test de convergence d’Abel pour les intégrales impropres (voir I.5.22). 

I.5.29. Supposons, par exemple, que $f$ est décroissante sur $\mathbb { R } _ { + }$ . On voit alors, puisque $\textstyle \int _ { 0 } ^ { + \infty } f ( x )$ dx existe, que $\operatorname* { l i m } _ { x  + \infty } f ( x ) = 0$ . Donc, d’après I.5.11, 

$$
\int_ {0} ^ {+ \infty} f (x) d x = \sum_ {n = 0} ^ {+ \infty} \int_ {n h} ^ {(n + 1) h} f (x) d x \leqslant h \sum_ {n = 0} ^ {+ \infty} f (n h).
$$

De même, 

$$
\int_ {0} ^ {+ \infty} f (x) d x \geqslant h \sum_ {n = 1} ^ {+ \infty} f (n h) = h \sum_ {n = 0} ^ {+ \infty} f (n h) - h f (0).
$$

Donc, 

$$
0 \leqslant h \sum_ {n = 0} ^ {+ \infty} f (n h) - \int_ {0} ^ {+ \infty} f (x) d x \leqslant h f (0),
$$

ce qui donne l’égalité désirée. 

En prenant $\textstyle f ( x ) = { \frac { 1 } { 1 + x ^ { 2 } } }$ , on obtient 

$$
\lim _ {h \to 0 ^ {+}} \sum_ {n = 1} ^ {+ \infty} \frac {h}{1 + h ^ {2} n ^ {2}} = \int_ {0} ^ {+ \infty} \frac {d x}{1 + x ^ {2}} = \frac {\pi}{2}.
$$

## I.5.30. Il est clair que

$$
\Gamma (1) = \int_ {0} ^ {+ \infty} e ^ {- x} d x = 1.
$$

On suppose d’abord que $0 < \alpha < 1$ et on écrit 

$$
\int_ {0} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x = \int_ {0} ^ {1} e ^ {- x} x ^ {\alpha - 1} d x + \int_ {1} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x = I _ {1} + I _ {2}.
$$

On a 

$$
I _ {1} = \int_ {0} ^ {1} e ^ {- x} x ^ {\alpha - 1} d x \leqslant \int_ {0} ^ {1} x ^ {\alpha - 1} d x = \frac {1}{\alpha}.
$$

De plus, 

$$
I _ {2} = \int_ {1} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x \leqslant \int_ {1} ^ {+ \infty} e ^ {- x} d x = e ^ {- 1}.
$$

Si $\alpha > 1$ , alors $\operatorname* { l i m } _ { x \to 0 ^ { + } } e ^ { - x } x ^ { \alpha - 1 } = 0$ et il sufit de prouver la convergence de 

$$
\int_ {x _ {0}} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x
$$

pour un certain $x _ { 0 } > 0$ Puisque lim $e ^ { - x / 2 } x ^ { \alpha - 1 } = 0$ , il existe $x _ { 0 }$ tel que x + $e ^ { - x / 2 } x ^ { \alpha - 1 } < 1$ pour $x > x _ { 0 }$ . Donc, 

$$
\int_ {x _ {0}} ^ {+ \infty} e ^ {- x} x ^ {\alpha - 1} d x \leqslant \int_ {x _ {0}} ^ {+ \infty} e ^ {- x / 2} d x = 2 e ^ {\frac {- x _ {0}}{2}}.
$$

I.5.31. On pose $f ( x ) = e ^ { - x } x ^ { \alpha - 1 }$ et on prend $h = - \ln { t }$ . On a alors 

$$
\Gamma (\alpha) = \lim _ {t \to 1 ^ {-}} (- \ln t) \sum_ {n = 1} ^ {+ \infty} t ^ {n} (- n \ln t) ^ {\alpha - 1} = \lim _ {t \to 1 ^ {-}} (- \ln t) ^ {\alpha} \sum_ {n = 1} ^ {+ \infty} n ^ {\alpha - 1} t ^ {n}.
$$

Puisque $\operatorname* { l i m } _ { t \to 1 ^ { - } } { \frac { - \ln t } { 1 - t } } = 1$ on obtient 

$$
\Gamma (\alpha) = \lim _ {t \to 1 ^ {-}} (1 - t) ^ {\alpha} \sum_ {n = 1} ^ {+ \infty} n ^ {\alpha - 1} t ^ {n}.
$$

On note maintenant que, pour $0 < t < 1$ 2 

$$
\frac {1}{(1 - t) ^ {\alpha}} = 1 + \sum_ {n = 1} ^ {+ \infty} \frac {\alpha (\alpha + 1) \dots (\alpha + n - 1)}{n !} t ^ {n}
$$

et on remarque que la suite 

$$
c _ {n} = \frac {n ^ {\alpha - 1} n !}{\alpha (\alpha + 1) \ldots (\alpha + n - 1)}
$$

est monotone. En efet, si $\alpha \geqslant 1$ , alors 

$$
\frac {c _ {n + 1}}{c _ {n}} = \frac {n}{\alpha + n} \left(1 + \frac {1}{n}\right) ^ {\alpha} \geqslant 1,
$$

car $\begin{array} { r } { \left( 1 + \frac { 1 } { n } \right) ^ { \alpha } \geqslant 1 + \frac { \alpha } { n } } \end{array}$ (voir, par exemple, II.3.7(a) (vol. II)). Dans ce cas  donc, la suite $\left\{ c _ { n } \right\}$ soit converge, soit diverge vers + . Si $0 \textless \alpha \textless 1$ , alors $\begin{array} { r } { \left( 1 + \frac { 1 } { n } \right) ^ { \alpha } < 1 + \frac { \alpha } { n } } \end{array}$ (voir, par exemple, II.3.7(b) (vol. II)) et la suite $\left\{ c _ { n } \right\}$ est  décroissante. Il sufit pour conclure la démonstration d’appliquer le résultat donné, par exemple, en III.3.21 (vol. II) (qui peut aussi être étendu au cas où $A = + \infty )$ 

I.5.32. On a 

$$
\begin{array}{l} \Gamma (\alpha) = \lim _ {n \to + \infty} \frac {n ^ {\alpha - 1} n !}{\alpha (\alpha + 1) \ldots (\alpha + n - 1)} \\ \quad = \lim _ {n \to + \infty} \frac {n ^ {\alpha - 1} n}{\alpha (\alpha + 1) \left(\frac {\alpha}{2} + 1\right) \ldots \left(\frac {\alpha}{n - 1} + 1\right)} \\ \quad = \lim _ {n \to + \infty} n ^ {\alpha} \frac {1}{\alpha} \exp \left(- \sum_ {k = 1} ^ {n - 1} \frac {\alpha}{k}\right) \prod_ {k = 1} ^ {n - 1} \frac {e ^ {\alpha / k}}{1 + \frac {\alpha}{k}} \\ \quad = \lim _ {n \to + \infty} e ^ {\alpha \left(\ln n - \left(1 + \frac {1}{2} + \dots + \frac {1}{n - 1}\right)\right)} \frac {1}{\alpha} \prod_ {k = 1} ^ {n - 1} \frac {e ^ {\alpha / k}}{1 + \frac {\alpha}{k}} \\ \quad = \frac {e ^ {- \gamma \alpha}}{\alpha} \prod_ {k = 1} ^ {+ \infty} e ^ {\alpha / k} \left(1 + \frac {\alpha}{k}\right) ^ {- 1}. \end{array}
$$

I.5.33. D’après I.5.24(a), on sait que l’intégrale $\textstyle \int _ { 0 } ^ { + \infty } { \frac { \sin x } { x } }$ dx converge. Donc, 

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} d x = \lim _ {n \to + \infty} \int_ {0} ^ {n \pi / 2} \frac {\sin x}{x} d x = \lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2} \frac {\sin n x}{x} d x.
$$

D’où 

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} d x = \lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{x} d x.
$$

On va prouver que 

$$
\int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{\sin x} d x = \frac {\pi}{2} \quad (n \in \mathbb {N} ^ {*})\tag{1}
$$

et 

$$
\lim _ {n \rightarrow + \infty} \left(\int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{x} d x - \int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{\sin x} d x\right) = 0.\tag{2}
$$

Pour prouver (1), on se rappelle que 

$$
\frac {1}{2} + \cos x + \cos 2 x + \dots + \cos n x = \frac {\sin \left(\frac {2 n + 1}{2} x\right)}{2 \sin \frac {x}{2}}
$$

pour $x \in ] 0 , 2 \pi [$ . Donc, 

$$
\frac {\sin (2 n + 1) x}{\sin x} = 1 + 2 \cos 2 x + 2 \cos 4 x + \dots + 2 \cos 2 n x, \quad x \in ] 0, \pi [.
$$

Ceci donne 

$$
\int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{\sin x} d x = \frac {\pi}{2}.
$$

Pour prouver (2), on remarque que, d’après I.4.11(a), 

$$
\begin{array}{c} \lim _ {n \to + \infty} \left(\int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{x} d x - \int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{\sin x} d x\right) \\ = \lim _ {n \to + \infty} \int_ {0} ^ {\pi / 2} \frac {\sin x - x}{x \sin x} \sin (2 n + 1) x d x = 0. \end{array}
$$

I.5.34. L’inégalité 

$$
1 - x ^ {2} \leqslant e ^ {- x ^ {2}} \leqslant \frac {1}{1 + x ^ {2}}
$$

implique 

$$
\left(1 - x ^ {2}\right) ^ {n} \leqslant e ^ {- n x ^ {2}} \quad \text { pour } | x | \leqslant 1,   n \in \mathbb {N} ^ {*}
$$

et 

$$
e ^ {- n x ^ {2}} \leqslant \frac {1}{(1 + x ^ {2}) ^ {n}} \quad \text { pour } x \in \mathbb {R}, n \in \mathbb {N} ^ {*}.
$$

Donc, 

$$
\int_ {0} ^ {1} \left(1 - x ^ {2}\right) ^ {n} d x \leqslant \int_ {0} ^ {1} e ^ {- n x ^ {2}} d x \leqslant \int_ {0} ^ {+ \infty} e ^ {- n x ^ {2}} d x \leqslant \int_ {0} ^ {+ \infty} \frac {1}{(1 + x ^ {2}) ^ {n}} d x.
$$

On obtient alors, d’après la solution de I.4.2 et d’après I.5.1(g), 

$$
\frac {2 \times 4 \times \cdots \times (2 n)}{3 \times 5 \times \cdots \times (2 n + 1)} \leqslant \int_ {0} ^ {+ \infty} e ^ {- n x ^ {2}} d x \leqslant \frac {3 \times 5 \times \cdots \times (2 n - 3)}{2 \times 4 \times \cdots \times (2 n - 2)} \times \frac {\pi}{2}.
$$

De plus, le changement de variable $t = x \sqrt { n }$ donne 

$$
\sqrt {n} \frac {2 \times 4 \times \cdots \times (2 n)}{3 \times 5 \times \cdots \times (2 n + 1)} \leqslant \int_ {0} ^ {+ \infty} e ^ {- t ^ {2}} d t \leqslant \frac {3 \times 5 \times \cdots \times (2 n - 3)}{2 \times 4 \times \cdots \times (2 n - 2)} \times \frac {\pi}{2} \sqrt {n},
$$

ce qui, combiné avec la formule de Wallis (voir, par exemple, III.8.38 (vol. I)), donne l’égalité désirée. 

I.5.35. D’après le théorème de Cauchy (voir I.5.10), étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que pour $b > a _ { 0 }$ et $y \in \mathbf { A }$ , on a 

$$
\left| \int_ {a} ^ {b} f (x, y) d x - \int_ {a} ^ {a _ {0}} f (x, y) d x \right| \leqslant \int_ {a _ {0}} ^ {b} | f (x, y) | d x \leqslant \int_ {a _ {0}} ^ {b} \varphi (x) d x <   \varepsilon .
$$

Ceci implique le résultat voulu. 

I.5.36. Il sufit de prouver que, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que 

$$
\left| \int_ {a _ {1}} ^ {a _ {2}} f (x, y) g (x, y) d x \right| <   \varepsilon
$$

pour $a _ { 2 } > a _ { 1 } > a _ { 0 }$ et pour $y \in \mathbf { A }$ . D’après la seconde formule de la moyenne (voir I.3.16), 

$$
\int_ {a _ {1}} ^ {a _ {2}} f (x, y) g (x, y) d x = g (a _ {1}, y) \int_ {a _ {1}} ^ {c} f (x, y) d x + g (a _ {2}, y) \int_ {c} ^ {a _ {2}} f (x, y) d x
$$

pour un certain c de $[ a _ { 1 } , a _ { 2 } ]$ . Puisque $g$ est bornée, il existe $C > 0$ tel que $| g ( x , y ) | \ \leqslant \ C$ pour $x \ \in \ [ a \ , + \infty [$ et $y \in \mathbf { A }$ La convergence uniforme de $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx implique qu’il existe $a _ { 0 } > a$ tel que 

$$
\left| \int_ {a _ {1}} ^ {c} f (x, y) d x \right| <   \frac {\varepsilon}{2 C} \quad \mathrm{et} \quad \left| \int_ {c} ^ {a _ {2}} f (x, y) d x \right| <   \frac {\varepsilon}{2 C}
$$

pour $a _ { 1 } > a _ { 0 }$ et $y \in \mathbf { A }$ . Donc, pour $y \in \mathbf { A }$ 

$$
\begin{array}{l} \left| \int_ {a _ {1}} ^ {a _ {2}} f (x, y) g (x, y) d x \right| \leqslant | g (a _ {1}, y) | \left| \int_ {a _ {1}} ^ {c} f (x, y) d x \right| + | g (a _ {2}, y) | \left| \int_ {c} ^ {a _ {2}} f (x, y) d x \right| \\ <   C \frac {\varepsilon}{2 C} + C \frac {\varepsilon}{2 C} = \varepsilon . \end{array}
$$

I.5.37. Appliquez les tests précédents avec $f ( x , y ) = f ( x )$ pour tout $y \in \mathbf { A }$ 

I.5.38. La démonstration est semblable à celle de I.5.36. 

I.5.39. 

(a) La convergence uniforme de $\displaystyle \int _ { a } ^ { + \infty } \frac { \sin a x } { x }$ dx sur $[ a _ { 0 } , + \infty [$ se déduit du test donné au problème précédent. 

(b) L’intégrale $\displaystyle \int _ { a } ^ { + \infty } \frac { \sin a x } { x }$ dx n’est pas uniformément convergente sur $\mathbb { R } _ { + }$ . En efet pour tout $b > 0$ 

$$
\int_ {b} ^ {+ \infty} \frac {\sin a x}{x} d x = \int_ {b a} ^ {+ \infty} \frac {\sin x}{x} d x,
$$

d’où 

$$
\lim _ {a \to 0 ^ {+}} \int_ {b} ^ {+ \infty} \frac {\sin a x}{x} d x = \int_ {0} ^ {+ \infty} \frac {\sin x}{x} d x = \frac {\pi}{2},
$$

cette dernière égalité provenant de I.5.33. 

(c) Puisque 

$$
\left| \frac {\cos a (x ^ {2} + 1)}{x ^ {2} + 1} \right| \leqslant \frac {1}{x ^ {2} + 1}, \quad a \in \mathbb {R},
$$

 la convergence uniforme de l’intégrale se déduit de I.5.35. 

(d) On sait (comparez avec I.5.24(c)) que $\textstyle \int _ { 0 } ^ { + \infty } \cos ^ { 2 }$ x dx converge. La convergence uniforme de l’intégrale se déduit donc de I.5.37. 

I.5.40. Puisque $f ( x , y )$ converge vers $\varphi ( x )$ lorsque $y$ tend vers $y _ { 0 }$ uniformé- ment sur un intervalle $[ a , b ]$ e 

$$
\lim _ {y \to y _ {0}} \int_ {a} ^ {b} f (x, y) d x = \int_ {a} ^ {b} \varphi (x) d x \quad (\text { voir   I.3.9 }).\tag{1}
$$

De plus, la convergence uniforme de $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx implique que, étant donné $\varepsilon > 0$ , il existe $a _ { 0 } > a$ tel que pour $b , b ^ { \prime } > a _ { 0 }$ 

$$
\left| \int_ {a} ^ {b} f (x, y) d x - \int_ {a} ^ {b ^ {\prime}} f (x, y) d x \right| <   \varepsilon
$$

pour tout $y \in \mathbf { A }$ . En faisant tendre y vers $y _ { 0 }$ , on obtient, d’après (1), 

$$
\left| \int_ {a} ^ {b} \varphi (x) d x - \int_ {a} ^ {b ^ {\prime}} \varphi (x) d x \right| <   \varepsilon .
$$

Ceci signifie que l’intégrale $\displaystyle \int _ { a } ^ { + \infty } \varphi ( x )$ dx converge. On montre maintenant que l’égalité cherchée est bien vérifiée. Soit $\varepsilon > 0$ . Il existe $a _ { 0 } \ > \ a$ tel que pour $b > a _ { 0 }$ 

$$
\left| \int_ {b} ^ {+ \infty} f (x, y) d x \right| <   \varepsilon \quad \text { pour   tout } y \in \mathbf {A}
$$

et 

$$
\left| \int_ {b} ^ {+ \infty} \varphi (x) d x \right| <   \varepsilon .
$$

De plus, d’après (1), il existe $\delta = \delta ( b , \varepsilon )$ tel que 

$$
\left| \int_ {a} ^ {b} f (x, y) d x - \int_ {a} ^ {b} \varphi (x) d x \right| <   \varepsilon
$$

si $| y - y _ { 0 } | < \delta$ . En conséquence, 

$$
\left| \int_ {a} ^ {+ \infty} f (x, y) d x - \int_ {a} ^ {+ \infty} \varphi (x) d x \right| <   3 \varepsilon
$$

dès que $| y - y _ { 0 } | < \delta$ 

Il est clair que l’on suppose que $y _ { 0 }$ est un point de l’adhérence de A. De plus, le raisonnement précédent s’applique encore lorsque $y$ tend vers $+ \infty$ . En particulier, le théorème s’applique à des suites de fonctions. 

I.5.41. Ici $\mathbf A = \mathbb { N } ^ { * }$ et pour tout $n \in \mathbb { N } ^ { * }$ , 

$$
\int_ {0} ^ {+ \infty} f _ {n} (x) d x = \left[ e ^ {- \frac {n}{2 x ^ {2}}} \right] _ {0} ^ {+ \infty} = 1.
$$

De plus, puisque 

$$
\sup _ {x \geqslant 0} f _ {n} (x) = f _ {n} \left(\sqrt {\frac {n}{3}}\right) = \frac {3 \sqrt {3}}{n} e ^ {- 3 / 2},
$$

$f _ { n }$ converge uniformément vers 0 sur $\mathbb { R } _ { + }$ , mais 

$$
1 = \lim _ {n \rightarrow + \infty} \int_ {0} ^ {+ \infty} f _ {n} (x) d x \neq \int_ {0} ^ {+ \infty} 0 d x = 0.
$$

On remarque que l’intégrale $\scriptstyle \int _ { 0 } ^ { + \infty } f _ { n } ( x )$ dx ne converge pas uniformément sur $\mathbb { N } ^ { * }$ car 

$$
\int_ {a} ^ {+ \infty} f _ {n} (x) d x = 1 - e ^ {- \frac {n}{2 a ^ {2}}} > 1 - e ^ {- 1} \quad \mathrm{pour} \quad n > 2 a ^ {2}.
$$

I.5.42. 

(a) D’après I.5.37, $\textstyle \int _ { 0 } ^ { + \infty } { \frac { \sin { x } } { x } } e ^ { - y x }$ dx converge uniformément sur $\mathbb { R } _ { + } ^ { * }$ . De plus, 

$$
\sup _ {x \in [ 0, b ]} \left| \frac {\sin x}{x} e ^ {- y x} - \frac {\sin x}{x} \right| \leqslant 1 - e ^ {- y b}.
$$

 Le résultat se déduit donc de I.5.33 et I.5.40. 

(b) On prouve d’abord que 

$$
\sin x ^ {2} \operatorname{Arctan} (y x) \xrightarrow [ y \to + \infty ]{} \frac {\pi}{2} \sin x ^ {2}
$$

uniformément sur $\mathbb { R } _ { + }$ . En efet, étant donné $\varepsilon > 0$ 

$$
\sup _ {x \in \mathbb {R} _ {+}} \left| \sin x ^ {2} \left(\frac {\pi}{2} - \operatorname{Arctan} (y x)\right) \right|
$$

$$
\begin{array}{l} \leqslant \sup _ {x \in \left[ 0, \sqrt {\varepsilon / \pi} \right]} \left| \sin x ^ {2} \left(\frac {\pi}{2} - \operatorname{Arctan} (y x)\right) \right| \\ + \sup _ {x \in \left[ \sqrt {\varepsilon / \pi}, + \infty \right]} \left| \sin x ^ {2} \left(\frac {\pi}{2} - \operatorname{Arctan} (y x)\right) \right| \end{array}
$$

$$
\leqslant \frac {\varepsilon}{2} + \frac {\pi}{2} - \mathrm{Arctan} \left(y \sqrt {\frac {\varepsilon}{\pi}}\right) <   \varepsilon
$$

pour y sufisamment grand. De plus, la convergence uniforme de l’intégrale $\int _ { 0 } ^ { + \infty }$ sin $x ^ { 2 }$ Arctan $( y x )$ dx se déduit de I.5.24(c) et I.5.37. On peut donc appliquer I.5.40. 

(c) Pour montrer que $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \frac { \sin x } { x } \left( 1 + \frac { x } { n } \right) ^ { - n } } \end{array}$ dx converge uniformément sur $\mathbb { N } ^ { * }$ on applique I.5.37 en prenant $\begin{array} { r } { g ( x , n ) = \left( 1 + \frac { x } { n } \right) ^ { - n } \mathrm { e t } \ f ( x ) = \frac { \sin { x } } { x } } \end{array}$ . Le résultat souhaité se déduit donc de I.5.40. 

(d) Comme précédemment, on applique I.5.37, I.5.1(h) et I.5.40. 

(e) Le changement de variable $u = y x$ donne 

$$
\int_ {0} ^ {+ \infty} y ^ {2} \sin x e ^ {- y ^ {2} x ^ {2}} d x = \int_ {0} ^ {+ \infty} y \sin \frac {u}{y} e ^ {- u ^ {2}} d u.
$$

La convergence uniforme de cette dernière intégrale sur $\mathbb { R } _ { + } ^ { * }$ découle de I.5.35. Il est aussi clair que y sin $\begin{array} { r } { { \frac { u } { y } } e ^ { - u ^ { 2 } } \xrightarrow [ y  0 ^ { + } ] { } 0 } \end{array}$ uniformément sur $\mathbb { R } _ { + }$ . On peut donc appliquer I.5.40. 

I.5.43. Puisque l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge uniformément sur $[ c , d ]$ étant donné $\varepsilon > 0$ , il existe $b > a$ tel que 

$$
\left| \int_ {b} ^ {+ \infty} f (x, y) d x \right| <   \frac {\varepsilon}{3}
$$

pour tout $y \in [ c , d ]$  . De plus, la convergence uniforme de f sur $[ a , b ] \times [ c , d ]$ implique qu’il existe $\delta > 0$ tel que 

$$
| f (x, y _ {1}) - f (x, y _ {2}) | <   \frac {\varepsilon}{3 (b - a)}
$$

pour $( x , y _ { 1 } ) , ( x , y _ { 2 } ) \in [ a , b ] \times [ c , d ]$ si $| y _ { 1 } - y _ { 2 } | < \delta$ . En conséquence, 

$$
\begin{array}{l} | I (y _ {1}) - I (y _ {2}) | \\ = \left| \int_ {a} ^ {b} f (x, y _ {1}) d x - \int_ {a} ^ {b} f (x, y _ {2}) d x + \int_ {b} ^ {+ \infty} f (x, y _ {1}) d x - \int_ {b} ^ {+ \infty} f (x, y _ {2}) d x \right| \\ \leqslant \int_ {a} ^ {b} | f (x, y _ {1}) - f (x, y _ {2}) | d x + \left| \int_ {b} ^ {+ \infty} f (x, y _ {1}) d x \right| + \left| \int_ {b} ^ {+ \infty} f (x, y _ {2}) d x \right| \\ <   \frac {\varepsilon}{3} + \frac {\varepsilon}{3} + \frac {\varepsilon}{3} = \varepsilon . \end{array}
$$

I.5.44. Puisque $\textstyle \int _ { a } ^ { + \infty } f ( x , y )$ dx converge pour tout $y \in [ c , d ]$ , on peut écrire 

$$
I (y) = \int_ {a} ^ {+ \infty} f (x, y) d x = \sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} f (x, y) d x,
$$

où $a _ { 0 } = a$ et $\left\{ a _ { n } \right\}$ est une suite croissante tendant vers $+ \infty$ (voir I.5.11). D’après I.4.43, 

$$
{\frac {d}{d y}} \int_ {a _ {n - 1}} ^ {a _ {n}} f (x, y) d x = \int_ {a _ {n - 1}} ^ {a _ {n}} {\frac {\partial f}{\partial y}} (x, y) d x.
$$

De plus, la convergence uniforme de l’intégrale $\textstyle \int _ { a } ^ { + \infty } { \frac { \partial f } { \partial y } } ( x , y )$ dx implique la convergence uniforme sur $[ c , d ]$ de la série 

$$
\sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} \frac {\partial f}{\partial y} (x, y) d x.
$$

On voit en utilisant, par exemple, le résultat de III.2.28 (vol. II) que 

$$
\frac {d}{d y} I (y) = \sum_ {n = 1} ^ {+ \infty} \int_ {a _ {n - 1}} ^ {a _ {n}} \frac {\partial f}{\partial y} (x, y) d x = \int_ {a} ^ {+ \infty} \frac {\partial f}{\partial y} (x, y) d x.
$$

I.5.45. 

(a) On déduit de I.5.34 que 

$$
\int_ {0} ^ {+ \infty} e ^ {- a x ^ {2}} d x = \frac {1}{2} \sqrt {\frac {\pi}{a}}, \quad a > 0.\tag{1}
$$

On remarque aussi que chacune des intégrales impropres 

$$
\int_ {0} ^ {+ \infty} e ^ {- a x ^ {2}} x ^ {2 n} d x, \quad n \in \mathbb {N} ^ {*},
$$

converge uniformément sur $[ c , d ] , 0 < c < d$ Donc, en dérivant (1) sous l’intégrale, on obtient 

$$
\int_ {0} ^ {+ \infty} e ^ {- a x ^ {2}} x ^ {2 n} d x = \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 ^ {n + 1} a ^ {n}} \sqrt {\frac {\pi}{a}}.
$$

(b) Puisque 

$$
\int_ {0} ^ {+ \infty} \frac {d x}{a + x ^ {2}} = \frac {\pi}{2 \sqrt {a}},
$$

comme précédemment, on obtient 

$$
\int_ {0} ^ {+ \infty} \frac {d x}{(a + x ^ {2}) ^ {n + 1}} = \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 \times 4 \times \cdots \times (2 n)} \times \frac {1}{a ^ {n}} \times \frac {\pi}{2 \sqrt {a}}.
$$

(c) On pose 

$$
I (a) = \int_ {0} ^ {+ \infty} \frac {\sin (a x)}{x} e ^ {- x} d x.
$$

En dérivant sous l’intégrale, on obtient 

$$
I ^ {\prime} (a) = \int_ {0} ^ {+ \infty} \cos (a x) e ^ {- x} d x.
$$

Une intégration par parties donne alors 

$$
I ^ {\prime} (a) = 1 - a ^ {2} I ^ {\prime} (a).
$$

Donc $\begin{array} { r } { I ^ { \prime } ( a ) = \frac { 1 } { 1 + a ^ { 2 } } } \end{array}$ dont on déduit que $I ( a ) = \mathrm { A r c t a n } a + C$ . Puisque $I ( 0 ) = 0$ , on a $I ( a ) = \mathrm { A r c t a n } a$ 

(d) On pose 

$$
I (a) = \int_ {0} ^ {+ \infty} \frac {1 - \cos (a x)}{x} e ^ {- x} d x.
$$

En dérivant sous l’intégrale et en intégrant par parties, on obtient 

$$
I ^ {\prime} (a) = \int_ {0} ^ {+ \infty} \sin (a x) e ^ {- x} d x = a \int_ {0} ^ {+ \infty} \cos (a x) e ^ {- x} d x = \frac {a}{1 + a ^ {2}},
$$

la dernière égalité se déduisant de (c). Puisque $I ( 0 ) = 0$ , il s’ensuit que $\begin{array} { r } { I ( a ) = \frac { 1 } { 2 } \ln \left( 1 + a ^ { 2 } \right) } \end{array}$ 

I.5.46. 

(a) On pose 

$$
I (y) = \int_ {- \infty} ^ {+ \infty} e ^ {- x ^ {2} / 2} \cos (y x) d x = 2 \int_ {0} ^ {+ \infty} e ^ {- x ^ {2} / 2} \cos (y x) d x.
$$

D’après le résultat de I.5.44, 

$$
I ^ {\prime} (y) = - 2 \int_ {0} ^ {+ \infty} e ^ {- x ^ {2} / 2} x \sin (y x) d x.
$$

Une intégration par parties donne 

$$
I ^ {\prime} (y) = - 2 y \int_ {0} ^ {+ \infty} e ^ {- x ^ {2} / 2} \cos (y x) d x = - y I (y).
$$

Donc, 

$$
I (y) = C e ^ {- y ^ {2} / 2}
$$

et, puisque $I ( 0 ) = \sqrt { 2 \pi }$ (voir I.5.34), le résultat cherché suit. 

(b) On pose 

$$
I (y) = \int_ {0} ^ {+ \infty} e ^ {- x - y / x} \frac {d x}{\sqrt {x}}.
$$

Une dérivation sous l’intégrale (voir I.5.44) donne 

$$
I ^ {\prime} (y) = - \int_ {0} ^ {+ \infty} e ^ {- x - y / x} \frac {d x}{x \sqrt {x}}.
$$

On obtient alors, avec le changement de variable $\begin{array} { r } { t = \frac { y } { x } } \end{array}$ , 

$$
I ^ {\prime} (y) = - \frac {1}{\sqrt {y}} I (y).
$$

Donc, 

$$
I (y) = C e ^ {- 2 \sqrt {y}}
$$

et l’égalité cherchée se déduit de 

$$
I (0) = \int_ {0} ^ {+ \infty} e ^ {- x} \frac {d x}{\sqrt {x}} = 2 \int_ {0} ^ {+ \infty} e ^ {- x ^ {2}} d x = \sqrt {\pi}.
$$

I.5.47. D’après I.5.43, $\begin{array} { r } { I ( y ) = \int _ { a } ^ { + \infty } f ( x , y ) } \end{array}$ dx est continue sur $[ c , d ]$ donc Riemann-intégrable sur cet intervalle. On a 

$$
\int_ {c} ^ {d} I (y) d y = \int_ {c} ^ {d} \left(\int_ {a} ^ {b} f (x, y) d x\right) d y + \int_ {c} ^ {d} \left(\int_ {b} ^ {+ \infty} f (x, y) d x\right) d y.
$$

Par uniforme convergence de $\begin{array} { r } { I ( y ) = \int _ { a } ^ { + \infty } f ( x , y ) } \end{array}$ dx sur $[ c , d ]$ , on a 

$$
\left| \int_ {c} ^ {d} \left(\int_ {b} ^ {+ \infty} f (x, y) d x\right) d y \right| \xrightarrow [ b \to + \infty ]{} 0.
$$

Donc, d’après I.4.48, 

$$
\int_ {c} ^ {d} I (y) d y = \int_ {a} ^ {b} \left(\int_ {c} ^ {d} f (x, y) d y\right) d x + o (1) \quad \text { lorsque } b \text { tend   vers } + \infty .
$$

On obtient l’égalité cherchée en faisant tendre b vers $+ \infty$ . 

I.5.48. 

(a) On a 

$$
\int_ {0} ^ {+ \infty} \frac {e ^ {- b x} - e ^ {- a x}}{x} d x = \int_ {0} ^ {+ \infty} \left(\int_ {b} ^ {a} e ^ {- y x} d y\right) d x.
$$

Puisque $\int _ { 0 } ^ { + \infty } e ^ { - y x }$ dx converge uniformément sur l’intervalle fermé $[ a , b ]$ 

$$
\int_ {0} ^ {+ \infty} \frac {e ^ {- b x} - e ^ {- a x}}{x} d x = \int_ {b} ^ {a} \left(\int_ {0} ^ {+ \infty} e ^ {- y x} d x\right) d y = \int_ {b} ^ {a} \frac {1}{y} d y = \ln \frac {a}{b}.
$$

(b) Comme en (a), 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\cos (b x) - \cos (a x)}{x ^ {2}} d x & = \int_ {0} ^ {+ \infty} \left(\int_ {a} ^ {b} - \frac {\sin (y x)}{x} d y\right) d x \\ & = \int_ {a} ^ {b} \left(\int_ {0} ^ {+ \infty} - \frac {\sin (y x)}{x} d x\right) d y \\ & = - \frac {\pi}{2} (b - a), \end{array}
$$

la dernière égalité se déduisant de I.5.39(a). 

I.5.49. On a 

$$
\int_ {0} ^ {+ \infty} \frac {f (b x) - f (a x)}{x} d x = \int_ {0} ^ {+ \infty} \left(\int_ {a} ^ {b} f ^ {\prime} (y x) d y\right) d x.
$$

Il est clair que 

$$
\int_ {0} ^ {+ \infty} f ^ {\prime} (y x) d x = \frac {l - f (0)}{y}.
$$

Étant donné que $f ^ { \prime }$ est monotone, lim $f ^ { \prime } ( x ) = 0$ et $f ^ { \prime }$ est soit positive et x décroissante, soit négative et croissante. On suppose, par exemple, que $f ^ { \prime }$ est<sub>dx</sub> positive et décroissante pour démontrer que l’intégrale impropre $\bar { \int _ { 0 } ^ { + \infty } { f ^ { \prime } ( y x ) } }$ converge uniformément sur $[ a , b ]$ . On a 

$$
f ^ {\prime} (y x) \leqslant f ^ {\prime} (a x) \quad (x \geqslant 0, y \in [ a, b ])
$$

et la convergence uniforme se déduit de I.5.35. D’après le résultat de I.5.47, 

$$
\int_ {0} ^ {+ \infty} \frac {f (b x) - f (a x)}{x} d x = \int_ {a} ^ {b} \left(\int_ {0} ^ {+ \infty} f ^ {\prime} (y x) d x\right) d y = (l - f (0)) \ln \frac {b}{a}.
$$

I.5.50. On suppose, par exemple, que la première intégrale de (d) converge et on pose 

$$
F (x, d) = \int_ {c} ^ {d} f (x, y) d y, \quad x \geqslant a.
$$

D’après I.5.47, on a alors 

$$
\int_ {c} ^ {d} \left(\int_ {a} ^ {+ \infty} f (x, y) d x\right) d y = \int_ {a} ^ {+ \infty} F (x, d) d x.
$$

Puisque 

$$
| F (x, d) | \leqslant \varphi (x) = \int_ {c} ^ {+ \infty} | f (x, y) | d y
$$

et puisque l’intégrale $\textstyle \int _ { a } ^ { + \infty } \varphi ( x ) d x$ converge, l’intégrale impropre $\textstyle \int _ { a } ^ { + \infty } F ( x , d )$ dx converge uniformément sur $[ c , + \infty [$ d’après le résultat de I.5.35. On montre alors que $F ( x , d )$ converge vers $\int _ { c } ^ { + \infty } f ( x , y )$ dy uniformément sur chaque intervalle $[ a , b ]$ lorsque d tend vers + . En efet, d’après (b), étant donné $\varepsilon > 0$ , il existe $d _ { 0 }$ tel que 

$$
\sup _ {x \in [ a, b ]} \left| F (x, d) - \int_ {c} ^ {+ \infty} f (x, y) d y \right| = \sup _ {x \in [ a, b ]} \left| \int_ {d} ^ {+ \infty} f (x, y) d y \right| <   \varepsilon
$$

pour $d > d _ { 0 }$ . On obtient, en utilisant le résultat de I.5.40, 

$$
\begin{array}{c} \lim _ {d \to + \infty} \int_ {a} ^ {+ \infty} F (x, d)   d x = \int_ {a} ^ {+ \infty} \left(\lim _ {d \to + \infty} F (x, d)\right) d x \\ = \int_ {a} ^ {+ \infty} \left(\int_ {c} ^ {+ \infty} f (x, y)   d y\right) d x. \end{array}
$$

I.5.51. On obtient, avec le changement de variable $x = { \sqrt { u } }$ 

$$
\int_ {0} ^ {+ \infty} \cos x ^ {2} d x = \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {\cos u}{\sqrt {u}} d u
$$

et 

$$
\int_ {0} ^ {+ \infty} \sin x ^ {2} d x = \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} d u.
$$

On calcule la seconde intégrale, la première se calculant pareillement. D’après le résultat de I.5.34, on a 

$$
\frac {1}{\sqrt {u}} = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} e ^ {- u y ^ {2}} d y.
$$

Pour $k > 0$ , on considère 

$$
\int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} e ^ {- k u} d u.
$$

On déduit de ce qui précède que 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} e ^ {- k u} d u & = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} \sin u e ^ {- k u} \left(\int_ {0} ^ {+ \infty} e ^ {- u y ^ {2}} d y\right) d u \\ & = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} \left(\int_ {0} ^ {+ \infty} \sin u e ^ {- (k + y ^ {2}) u} d y\right) d u \\ & = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} \left(\int_ {0} ^ {+ \infty} \sin u e ^ {- (k + y ^ {2}) u} d u\right) d y, \end{array}
$$

la dernière égalité découlant de I.5.50. Un calcul facile montre que 

$$
\int_ {0} ^ {+ \infty} \sin u e ^ {- (k + y ^ {2}) u} d u = \frac {1}{1 + (k + y ^ {2}) ^ {2}}.
$$

En conséquence, 

$$
\int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} e ^ {- k u} d u = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} \frac {1}{1 + (k + y ^ {2}) ^ {2}} d y.
$$

Finalement, en utilisant le résultat de I.5.40, on peut permuter la limite et l’intégrale pour obtenir 

$$
\begin{array}{c} \int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} d u = \lim _ {k \to 0 ^ {+}} \int_ {0} ^ {+ \infty} \frac {\sin u}{\sqrt {u}} e ^ {- k u} d u \\ = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {+ \infty} \frac {1}{1 + y ^ {4}} d y \\ = \frac {2}{\sqrt {\pi}} \times \frac {\pi \sqrt {2}}{4} = \sqrt {\frac {\pi}{2}}. \end{array}
$$

I.5.52. Puisque $f ( x , y )$ converge uniformément vers $\varphi ( x )$ sur $[ a , b - \eta ]$ lorsque y tend vers y0, 

$$
\lim _ {y \to y _ {0}} \int_ {a} ^ {b - \eta} f (x, y) d x = \int_ {a} ^ {b - \eta} \varphi (x) d x \quad (\text { voir   I.3.9 }).\tag{1}
$$

De plus, par hypothèse, étant donné $\varepsilon > 0$ il existe $\eta _ { 0 } ~ > ~ 0$ tel que, pour $0 < \eta , \eta ^ { \prime } < \eta _ { 0 }$ 

$$
\left| \int_ {a} ^ {b - \eta} f (x, y) d x - \int_ {a} ^ {b - \eta^ {\prime}} f (x, y) d x \right| <   \varepsilon
$$

pour tout $y \in \mathbf { A }$ . En faisant tendre y vers $y _ { 0 }$ , on obtient, avec (1), 

$$
\left| \int_ {a} ^ {b - \eta} \varphi (x) d x - \int_ {a} ^ {b - \eta^ {\prime}} \varphi (x) d x \right| \leqslant \varepsilon .
$$

Ceci signifie que l’intégrale $\textstyle \int _ { a } ^ { b } \varphi ( x )$ dx converge (comme une intégrale impropre entre des bornes finies). On prouve maintenant que l’égalité cherchée est bien vérifiée. Soit $\varepsilon > 0$ . Il existe alors $\eta _ { 0 } > 0$ tel que, pour $0 < \eta < \eta _ { 0 }$ 

$$
\left| \int_ {b - \eta} ^ {b} f (x, y) d x \right| <   \varepsilon \quad (y \in \mathbf {A})
$$

et 

$$
\left| \int_ {b - \eta} ^ {b} \varphi (x) d x \right| <   \varepsilon .
$$

De plus, il existe $\delta = \delta ( \eta , \varepsilon )$ tel que 

$$
\left| \int_ {a} ^ {b - \eta} f (x, y) d x - \int_ {a} ^ {b - \eta} \varphi (x) d x \right| <   \varepsilon
$$

si $| y - y _ { 0 } | < \delta$ <sub>.</sub> <sub>En</sub> <sub>conséquence,</sub> 

$$
\left| \int_ {a} ^ {b} f (x, y) d x - \int_ {a} ^ {b} \varphi (x) d x \right| <   3 \varepsilon
$$

dès que $| y - y _ { 0 } | < \delta$ 

Clairement, on suppose que y0 est une valeur d’adhérence de A. De plus, le raisonnement précédent s’applique au cas où $f ( x , y )$ est Riemann-intégrable sur $[ a + \eta , b ]$ avec $0 < \eta < b - a$ 

I.5.53. Pour appliquer le résultat du problème précédent avec $\mathbf A = \mathbb { N } ^ { * }$ on remarque que, étant donné $\varepsilon > 0$ , il existe $0 < \eta _ { 0 } < b - a$ tel que 

$$
\left| \int_ {b - \eta} ^ {b} f _ {n} (x) d x \right| \leqslant \int_ {b - \eta} ^ {b} | f _ {n} (x) | d x \leqslant \int_ {b - \eta} ^ {b} f (x) d x <   \varepsilon
$$

pour $0 < \eta < \eta _ { 0 }$ . 

## I.5.54. Puisque

$$
\lim _ {y \to + \infty} e ^ {- x ^ {y}} = \varphi (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in [ 0, 1 [, \\ \frac {1}{e} & \text { si } x = 1, \\ 0 & \text { si } x > 1, \end{array} \right.
$$

on voit que la convergence n’est pas uniforme sur $[ 0 , b ] \ ( b > 1 )$ et le résultat de I.5.40 ne peut s’appliquer. On peut cependant écrire 

$$
\int_ {0} ^ {+ \infty} e ^ {- x ^ {y}} d x = \int_ {0} ^ {1} e ^ {- x ^ {y}} d x + \int_ {1} ^ {2} e ^ {- x ^ {y}} d x + \int_ {2} ^ {+ \infty} e ^ {- x ^ {y}} d x.
$$

D’après le résultat de I.5.52, 

$$
\lim _ {y \to + \infty} \int_ {0} ^ {1} e ^ {- x ^ {y}} d x = \int_ {0} ^ {1} \varphi (x) d x = 1
$$

et 

$$
\lim _ {y \to + \infty} \int_ {1} ^ {2} e ^ {- x y} d x = \int_ {1} ^ {2} \varphi (x) d x = 0.
$$

La démonstration est complète puisqu’on peut appliquer le résultat de I.5.40 à l’intégrale $\int _ { 2 } ^ { + \infty } e ^ { - x ^ { y } } d x$ 

I.5.55. On pose 

$$
f _ {n} (t) = \left\{ \begin{array}{l l} \left(1 - \frac {t}{n}\right) ^ {n} t ^ {x - 1} & \text { si } 0 \leqslant t \leqslant n, \\ 0 & \text { si } t > n. \end{array} \right.
$$

D’après II.1.39 (vol. I), la suite est strictement croissante sur tout intervalle [0 , a] à partir d’une certaine valeur de l’indice n. De plus, $f _ { n } ( t )$ et la fonction $f ( t ) = e ^ { - t } t ^ { x - 1 } = \operatorname* { l i m } _ { n \to + \infty } f _ { n } ( t )$ sont continues. D’après le théorème de Dini (voir, par exemple, III.1.16 (vol. II)), f<sub>n</sub> converge vers f uniformément sur [0 , a]. Puisque $\textstyle \int _ { 0 } ^ { + \infty } f ( t ) d t = \Gamma ( x ) < + \infty$ (voir I.5.30), étant donné $\varepsilon > 0$ on a 

$$
\int_ {a} ^ {+ \infty} f _ {n} (t) d t \leqslant \int_ {a} ^ {+ \infty} f (t) d t <   \varepsilon
$$

pour a sufisamment grand. Le résultat de I.5.40 s’applique donc. 

I.5.56. On montre d’abord que 

$$
\frac {1}{n} \int_ {0} ^ {\pi / 2} \left(\frac {\sin n x}{\sin x}\right) ^ {2} d x = \frac {\pi}{2}.\tag{1}
$$

On sait (voir (1) dans la solution de I.5.33) que 

$$
\int_ {0} ^ {\pi / 2} \frac {\sin (2 n + 1) x}{\sin x} = \frac {\pi}{2}.
$$

De plus, puisque 

$$
\sum_ {k = 0} ^ {n - 1} \sin (2 k + 1) x = \frac {1 - \cos 2 n x}{2 \sin x} = \frac {\sin^ {2} n x}{\sin x}, \quad x \neq 0, \pm \pi , \pm 2 \pi , \ldots ,
$$

l’égalité (1) s’en déduit. Le changement de variable $y = n x$ dans (1) donne 

$$
\int_ {0} ^ {n \pi / 2} \left(\frac {\sin y}{y}\right) ^ {2} \left(\frac {y / n}{\sin (y / n)}\right) ^ {2} d y = \frac {\pi}{2}.
$$

On définit alors 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} 1 & \text {si} x = 0, \\ \left(\frac {\sin x}{x}\right) ^ {2} \left(\frac {x / n}{\sin (x / n)}\right) ^ {2} & \text {si} 0 <   x \leqslant \frac {n \pi}{2}, \\ 0 & \text {si} x > \frac {n \pi}{2}. \end{array} \right.
$$

On a 

$$
\lim _ {n \to + \infty} f _ {n} (x) = \left\{ \begin{array}{l l} 1 & \text {si x = 0 ,} \\ \left(\frac {\sin x}{x}\right) ^ {2} & \text {si x > 0} \end{array} \right.
$$

et la convergence est uniforme sur chaque intervalle $[ 0 , a ]$ . On se rappelle (voir, par exemple, II.5.28(a) (vol. II)) que 

$$
\frac {\sin x}{x} > \frac {2}{\pi}
$$

pour $\begin{array} { r } { 0 < x < \frac { \pi } { 2 } } \end{array}$ . Donc, 

$$
f _ {n} (x) <   \left(\frac {\sin x}{x}\right) ^ {2} \frac {\pi^ {2}}{4} \quad (x > 0)
$$

et, puisque $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \left( \frac { \sin x } { x } \right) ^ { 2 } d x < + \infty } \end{array}$ , la convergence uniforme de $\int _ { 0 } ^ { + \infty } f _ { n } ( x )$ dx  se déduit de I.5.35. Donc, d’après I.5.40, 

$$
\begin{array}{l} \frac {\pi}{2} = \lim _ {n \to + \infty} \int_ {0} ^ {+ \infty} f _ {n} (x)   d x = \int_ {0} ^ {+ \infty} \lim _ {n \to + \infty} f _ {n} (x)   d x \\ = \int_ {0} ^ {+ \infty} \left(\frac {\sin x}{x}\right) ^ {2} d x. \end{array}
$$

I.5.57. On a 

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {a - 1}}{1 + x} d x = \int_ {0} ^ {1} \frac {x ^ {a - 1}}{1 + x} d x + \int_ {1} ^ {+ \infty} \frac {x ^ {a - 1}}{1 + x} d x = I _ {1} + I _ {2}.
$$

Pour $0 < x < 1$ , 

$$
{\frac {x ^ {a - 1}}{1 + x}} = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} x ^ {a + n - 1}
$$

et la série converge uniformément sur $[ \eta , 1 - \eta ^ { \prime } ]$ où $0 < \eta < 1 - \eta ^ { \prime } < 1$ . De plus, 

$$
0 \leqslant S _ {n} (x) = \sum_ {k = 0} ^ {n - 1} (- 1) ^ {k} x ^ {a + k - 1} = \frac {x ^ {a - 1} \left(1 - (- x) ^ {n}\right)}{1 + x} \leqslant x ^ {a - 1}.
$$

Puisque $\textstyle \int _ { 0 } ^ { 1 } x ^ { a - 1 } d x = { \frac { 1 } { a } }$ , on voit que les hypothèses de I.5.53 sont vérifiées et 

$$
I _ {1} = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \int_ {0} ^ {1} x ^ {a + n - 1} d x = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {1}{a + n}.
$$

De plus, le changement de variable $\textstyle x = { \frac { 1 } { y } }$ donne 

$$
I _ {2} = \int_ {0} ^ {1} \frac {y ^ {- a}}{1 + y} d y = \int_ {0} ^ {1} \frac {y ^ {(1 - a) - 1}}{1 + y} d y = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {1}{1 - a + n},
$$

la dernière égalité découlant de celle obtenue plus haut. On a donc 

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {a - 1}}{1 + x} d x = \frac {1}{a} + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \left(\frac {1}{a + k} + \frac {1}{a - k}\right),
$$

ce qui est la première égalité à prouver. Pour démontrer l’autre, on part de l’identité (voir, par exemple, III.8.37 (vol. I)) 

$$
\sin x = x \prod_ {n = 1} ^ {+ \infty} \left(1 - \frac {x ^ {2}}{n ^ {2} \pi^ {2}}\right).
$$

On a donc, si $x \neq$ kπ $( k \in \mathbb { Z } )$ 

$$
\ln | \sin x | = \ln | x | + \sum_ {n = 1} ^ {+ \infty} \ln \left| 1 - \frac {x ^ {2}}{n ^ {2} \pi^ {2}} \right|.
$$

On remarque que la série dérivée 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {2 x}{x ^ {2} - n ^ {2} \pi^ {2}}
$$

converge uniformément sur tout intervalle compact disjoint de l’ensemble $\{ k \pi : k \in \mathbb { Z } \}$ . On obtient donc 

$$
\begin{array}{c} \cot \mathrm{x} = \frac {\cos x}{\sin x} = \frac {1}{x} + \sum_ {n = 1} ^ {+ \infty} \frac {2 x}{x ^ {2} - n ^ {2} \pi^ {2}} \\ = \frac {1}{x} + \sum_ {n = 1} ^ {+ \infty} \left(\frac {1}{x - n \pi} + \frac {1}{x + n \pi}\right). \end{array}
$$

Il s’ensuit que 

$$
\begin{array}{r l} & {\tan x = - \cot \left(x - \frac {\pi}{2}\right)} \\ & {\qquad = - \sum_ {n = 1} ^ {+ \infty} \left(\frac {1}{x - (2 n - 1) \frac {\pi}{2}} + \frac {1}{x + (2 n - 1) \frac {\pi}{2}}\right).} \end{array}
$$

Finalement, en utilisant l’identité 

$$
{\frac {1}{\sin x}} = {\frac {1}{2}} \left(\cot {\frac {x}{2}} + \tan {\frac {x}{2}}\right),
$$

on obtient 

$$
{\frac {1}{\sin x}} = {\frac {1}{x}} + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \left({\frac {1}{x - n \pi}} + {\frac {1}{x + n \pi}}\right),
$$

ce qui implique l’égalité cherchée. 

## I.5.58. On a

$$
\begin{array}{r l} & {\int_ {0} ^ {+ \infty} \frac {x ^ {a - 1} - x ^ {b - 1}}{1 - x} d x = \int_ {0} ^ {1} \frac {x ^ {a - 1} - x ^ {b - 1}}{1 - x} d x + \int_ {1} ^ {+ \infty} \frac {x ^ {a - 1} - x ^ {b - 1}}{1 - x} d x} \\ & {\qquad = \int_ {0} ^ {1} \frac {x ^ {a - 1} - x ^ {b - 1}}{1 - x} d x + \int_ {0} ^ {1} \frac {(1 / x) ^ {a - 1} - (1 / x) ^ {b - 1}}{(1 - \frac {1}{x}) x ^ {2}} d x} \\ & {\qquad = \int_ {0} ^ {1} \frac {x ^ {a - 1} - x ^ {- a}}{1 - x} d x - \int_ {0} ^ {1} \frac {x ^ {b - 1} - x ^ {- b}}{1 - x} d x} \\ & {\qquad = I _ {1} - I _ {2}.} \end{array}
$$

Comme dans la solution du problème précédent, on obtient 

$$
I _ {1} = \frac {1}{a} + \sum_ {n = 1} ^ {+ \infty} \left(\frac {1}{a + n} - \frac {1}{a - n}\right) = \pi \cot \pi a.
$$

I.5.59. 

(a) On peut prolonger la fonction 

$$
\frac {\ln (1 - x)}{x} = - \sum_ {n = 1} ^ {+ \infty} \frac {x ^ {n - 1}}{n} \quad (x \in ] 0, 1 [)
$$

par continuité à l’intervalle [0 , 1[ et la série entière converge uniformé- ment sur tout intervalle $[ 0 , b ] , 0 < b < 1$ De plus, si $S _ { n } ( x )$ désigne la n-ième somme partielle de la série, alors 

$$
| S _ {n} (x) | = - S _ {n} (x) \leqslant - \frac {\ln (1 - x)}{x}.
$$

On vérifie facilement que l’intégrale $\textstyle \int _ { 0 } ^ { 1 } { \frac { \ln ( 1 - x ) } { x } } d x$ converge. Les hypothèses de I.5.53 sont donc vérifiées. En conséquence, 

$$
\int_ {0} ^ {1} \frac {\ln (1 - x)}{x} d x = - \sum_ {n = 1} ^ {+ \infty} \int_ {0} ^ {1} \frac {x ^ {n - 1}}{n} d x = - \sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} = - \frac {\pi^ {2}}{6}.
$$

(Pour une démonstration élémentaire de la dernière égalité, voir, par exemple, III.1.28(a) (vol. I).) 

(b) Comme en (a), on obtient 

$$
\int_ {0} ^ {1} \frac {\ln (1 + x)}{x} d x = \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n - 1} \int_ {0} ^ {1} \frac {x ^ {n - 1}}{n} d x = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n - 1}}{n ^ {2}} = \frac {\pi^ {2}}{1 2}.
$$

(c) On a 

$$
\int_ {0} ^ {1} \frac {\ln (1 + x ^ {2})}{x} d x = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n - 1}}{2 n ^ {2}} = \frac {\pi^ {2}}{2 4}.
$$

(d) On pose 

$$
f (x) = \int_ {0} ^ {x} \frac {\ln (1 - t)}{t} d t, \quad 0 \leqslant x \leqslant 1.
$$

Une intégration par parties donne 

$$
\begin{array}{r l} \int_ {0} ^ {1} \frac {\ln x \ln^ {2} (1 - x)}{x} d x & = - \int_ {0} ^ {1} f (x) \left(\frac {\ln (1 - x)}{x} - \frac {\ln x}{1 - x}\right) d x \\ & = - \int_ {0} ^ {1} f (x) f ^ {\prime} (x) d x + \int_ {0} ^ {1} f (x) \frac {\ln x}{1 - x} d x \\ & = - \frac {1}{2} f ^ {2} (1) + \int_ {0} ^ {1} f (x) \frac {\ln x}{1 - x} d x. \end{array}
$$

Puisque $f ( x ) = - \sum _ { n = 1 } ^ { + \infty } { \frac { x ^ { n } } { x ^ { 2 } } }$ en utilisant (a) et I.5.53, on obtient 

$$
\begin{array}{r l} & {\int_ {0} ^ {1} \frac {\ln x \ln^ {2} (1 - x)}{x} d x = - \frac {1}{2} f ^ {2} (1) - \int_ {0} ^ {1} \left(\sum_ {n = 1} ^ {+ \infty} \frac {x ^ {n}}{n ^ {2}}\right) \left(\sum_ {n = 0} ^ {+ \infty} x ^ {n}\right) \ln x d x} \\ & {\qquad = - \frac {1}{2} \zeta^ {2} (2) - \int_ {0} ^ {1} \sum_ {n = 1} ^ {+ \infty} \left(1 + \dots + \frac {1}{n ^ {2}}\right) x ^ {n} \ln x d x} \\ & {\qquad = - \frac {1}{2} \zeta^ {2} (2) - \sum_ {n = 1} ^ {+ \infty} \left(1 + \dots + \frac {1}{n ^ {2}}\right) \int_ {0} ^ {1} x ^ {n} \ln x d x} \\ & {\qquad = - \frac {1}{2} \zeta^ {2} (2) + \sum_ {n = 1} ^ {+ \infty} \left(1 + \frac {1}{2 ^ {2}} \dots + \frac {1}{n ^ {2}}\right) \frac {1}{(n + 1) ^ {2}}.} \end{array}
$$

On observe alors que 

$$
\sum_ {n = 1} ^ {+ \infty} \left(1 + \frac {1}{2 ^ {2}} \dots + \frac {1}{n ^ {2}}\right) \frac {1}{(n + 1) ^ {2}} = \sum_ {1 \leqslant m <   n} ^ {+ \infty} \frac {1}{m ^ {2} n ^ {2}} = \frac {1}{2} \left(\zeta^ {2} (2) - \zeta (4)\right).
$$

Puisque $\begin{array} { r } { \zeta ( 4 ) = \frac { \pi ^ { 4 } } { 9 0 } } \end{array}$ (pour une démonstration élémentaire de cette égalité, voir, par exemple, III.1.28(b) (vol. I)), on obtient 

$$
\int_ {0} ^ {1} \frac {\ln x \ln^ {2} (1 - x)}{x} d x = - \frac {\pi^ {4}}{1 8 0}.
$$

I.5.60. 

(a) On obtient, en utilisant le résultat de I.5.53, 

$$
\begin{array}{l} \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \left(\frac {1}{4 n + 1} + \frac {1}{4 n + 3}\right) = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \int_ {0} ^ {1} \left(x ^ {4 n} + x ^ {4 n + 2}\right) d x \\ \qquad = \int_ {0} ^ {1} \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} x ^ {4 n} \left(1 + x ^ {2}\right) d x \\ \qquad = \int_ {0} ^ {1} \frac {1 + x ^ {2}}{1 + x ^ {4}} d x = \frac {\pi \sqrt {2}}{4}. \end{array}
$$

(b) Comme en (a), on a 

$$
\begin{array}{r l} & 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \left(\frac {1}{8 n + 1} - \frac {1}{8 n - 1}\right) = 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \int_ {0} ^ {1} \left(x ^ {8 n} - x ^ {8 n - 2}\right) d x \\ & \qquad = 1 + \int_ {0} ^ {1} \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \left(x ^ {8 n} - x ^ {8 n - 2}\right) d x \\ & \qquad = 1 - \int_ {0} ^ {1} \frac {x ^ {6}}{\left(1 + x ^ {2}\right) \left(1 + x ^ {4}\right)} d x \\ & \qquad = \frac {\pi}{4} \times \frac {1 + \sqrt {2}}{2}. \end{array}
$$

I.5.61. 

(a) D’après le résultat de I.5.1(c) en prenant $\alpha = 2 k$ et $n = 2$ , on obtient 

$$
\begin{array}{r l} \sum_ {k = 0} ^ {+ \infty} \frac {1}{(2 k + 1) (2 k + 2) (2 k + 3)} & = \frac {1}{2 !} \sum_ {k = 0} ^ {+ \infty} \int_ {0} ^ {1} x ^ {2} (1 - x) ^ {2 k} d x \\ & = \frac {1}{2} \int_ {0} ^ {1} x ^ {2} \sum_ {k = 0} ^ {+ \infty} (1 - x) ^ {2 k} d x \\ & = \frac {1}{2} \int_ {0} ^ {1} \frac {x}{2 - x} d x = \ln 2 - \frac {1}{2}. \end{array}
$$

(b) De même, 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {1}{2 n (2 n + 1) (2 n + 2)} = \frac {3}{4} - \ln 2.
$$

I.5.62. Pour $x \in ] 0 , 1 ]$ , 

$$
x ^ {- x} = e ^ {- x \ln x} = 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {x ^ {n} \ln^ {n} x}{n !}.
$$

La série converge uniformément sur $] 0 , 1 ]$ car $\operatorname* { s u p } \{ | x \ln x | : x \in ] 0 , 1 \} \} = { \textstyle { \frac { 1 } { e } } } \ \mathrm { e t }$ la série $\sum _ { n = 1 } ^ { + \infty } \frac { ( 1 / e ) ^ { n } } { n ! }$ converge. Donc, 

$$
\int_ {0} ^ {1} x ^ {- x} d x = 1 + \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n}}{n !} \int_ {0} ^ {1} x ^ {n} \ln^ {n} x d x = 1 + \sum_ {n = 1} ^ {+ \infty} \frac {1}{(n + 1) ^ {n + 1}},
$$

la dernière égalité provenant de I.5.1(f ). 

I.5.63. Pour $x \geqslant 0$ 

$$
{\frac {x e ^ {- x}}{1 + e ^ {- x}}} = \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n - 1} x e ^ {- n x}
$$

et, d’après le test donné en III.2.9 (vol. II), la série converge uniformément sur $\mathbb { R } _ { + }$ . De plus, si $S _ { n } ( x )$ désigne la n-ième somme partielle de la série, on a 

$$
| S _ {n} (x) | \leqslant \sum_ {n = 1} ^ {+ \infty} x e ^ {- n x} = \frac {x e ^ {- x}}{1 - e ^ {- x}}
$$

et $\textstyle \int _ { 0 } ^ { + \infty } { \frac { x e ^ { - x } } { 1 - e ^ { - x } } } d x < + \infty$ En conséquence, $ { \boldsymbol { \int } } _ { 0 } ^ { + \infty }  { \boldsymbol { S } } _ { n } (  { \boldsymbol { { x } } } )$ dx converge uniformé- ment sur $\mathbb { N } ^ { * }$ (voir I.5.35). L’intégration terme à terme donne donc 

$$
\begin{array}{c} \int_ {0} ^ {+ \infty} \frac {x e ^ {- x}}{1 - e ^ {- x}} d x = \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n - 1} \int_ {0} ^ {+ \infty} x e ^ {- n x} d x \\ = \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n - 1} \frac {1}{n ^ {2}} = \frac {\pi^ {2}}{1 2}, \end{array}
$$

la dernière égalité provenant de III.1.27 (vol. I) et III.1.28(a) (vol. I). 

I.5.64. Il est clair que $B ( a , b )$ est finie pour tous a et b strictement positifs. Pour montrer la première égalité, on applique le changement de variable $\textstyle x = { \frac { y } { 1 + y } }$ et on obtient 

$$
B (a, b) = \int_ {0} ^ {1} x ^ {a - 1} (1 - x) ^ {b - 1} d x = \int_ {0} ^ {+ \infty} \frac {y ^ {a - 1}}{(1 + y) ^ {a + b}} d y.
$$

D’où 

$$
B (a, 1 - a) = \int_ {0} ^ {+ \infty} \frac {y ^ {a - 1}}{1 + y} d y.
$$

La seconde égalité provient de I.5.57. 

I.5.65. On efectue le changement de variable $x = t y \ ( t > 0 )$ dans 

$$
\Gamma (a) = \int_ {0} ^ {+ \infty} x ^ {a - 1} e ^ {- x} d x
$$

pour obtenir 

$$
\frac {\Gamma (a)}{t ^ {a}} = \int_ {0} ^ {+ \infty} y ^ {a - 1} e ^ {- t y} d y,
$$

d’où, 

$$
\frac {\Gamma (a + b)}{(1 + t) ^ {a + b}} = \int_ {0} ^ {+ \infty} y ^ {a + b - 1} e ^ {- (1 + t) y} d y.
$$

En multipliant chaque membre de cette égalité par $t ^ { a - 1 }$ et en intégrant pas rapport à t, on obtient 

$$
\Gamma (a + b) \int_ {0} ^ {+ \infty} \frac {t ^ {a - 1}}{(1 + t) ^ {a + b}} d t = \int_ {0} ^ {+ \infty} t ^ {a - 1} \left(\int_ {0} ^ {+ \infty} y ^ {a + b - 1} e ^ {- (1 + t) y} d y\right) d t.
$$

On voit facilement que les hypothèses de I.5.50 sont vérifiées, d’où 

$$
\begin{array}{l} \Gamma (a + b) \int_ {0} ^ {+ \infty} \frac {t ^ {a - 1}}{(1 + t) ^ {a + b}} d t = \int_ {0} ^ {+ \infty} y ^ {a + b - 1} e ^ {- y} \left(\int_ {0} ^ {+ \infty} t ^ {a - 1} e ^ {- t y} d t\right) d y \\ \qquad = \int_ {0} ^ {+ \infty} y ^ {a + b - 1} e ^ {- y} \frac {\Gamma (a)}{y ^ {a}} d y \\ \qquad = \Gamma (a) \int_ {0} ^ {+ \infty} y ^ {b - 1} e ^ {- y} d y \\ \qquad = \Gamma (a) \Gamma (b). \end{array}
$$

Si l’on prend $b = 1 - a , 0 < a < 1$ , on obtient 

$$
\Gamma (a) \Gamma (1 - a) = B (a, 1 - a) = \frac {\pi}{\sin a \pi},
$$

la dernière égalité provenant du problème précédent. 

## I.5.66. On montre d’abord que

$$
\Gamma (a + 1) = a \Gamma (a)
$$

pour $a > 0$ . En efet, une intégration par parties donne 

$$
\Gamma (a + 1) = \int_ {0} ^ {+ \infty} x ^ {a} e ^ {- x} d x = \left[ - x ^ {a} e ^ {- x} \right] _ {0} ^ {+ \infty} + a \int_ {0} ^ {+ \infty} x ^ {a - 1} e ^ {- x} d x = a \Gamma (a).
$$

Donc, puisque Γ est continue sur $\mathbb { R } _ { + } ^ { * }$ , 

$$
\lim _ {a \to 0 ^ {+}} a \Gamma (a) = \lim _ {a \to 0 ^ {+}} \Gamma (a + 1) = \Gamma (1) = 1.
$$

I.5.67. On déduit du problème précédent que l’intégrale $\begin{array} { r } { \int _ { 0 } ^ { 1 } \ln \Gamma ( a ) d a = I } \end{array}$ converge. De plus, 

$$
\int_ {0} ^ {1} \ln \Gamma (a) d a = \int_ {0} ^ {1} \ln \Gamma (1 - a) d a.
$$

Donc, 

$$
\begin{array}{l} 2 I = \int_ {0} ^ {1} \ln (\Gamma (a) \Gamma (1 - a)) d a = \int_ {0} ^ {1} \ln \frac {\pi}{\sin a \pi} d a \\ \quad = \ln \pi - \int_ {0} ^ {1} \ln (\sin \pi a) d a = \ln \pi - \frac {1}{\pi} \int_ {0} ^ {\pi} \ln (\sin x) d x \\ \quad = \ln \pi - \frac {2}{\pi} \int_ {0} ^ {\pi / 2} \ln (\sin x) d x = \ln 2 \pi , \end{array}
$$

la dernière égalité provenant de I.5.1(b). 

## I.5.68. On montre d’abord que

$$
B (a, a) = \frac {1}{2 ^ {2 a - 1}} B \left(\frac {1}{2}, a\right).
$$

En efet, 

$$
\begin{array}{l} B (a, a) = \int_ {0} ^ {1} x ^ {a - 1}   (1 - x) ^ {a - 1}   d x = \int_ {0} ^ {1} \left(\frac {1}{4} - \left(\frac {1}{2} - x\right) ^ {2}\right) ^ {a - 1}   d x \\ = 2 \int_ {0} ^ {1 / 2} \left(\frac {1}{4} - \left(\frac {1}{2} - x\right) ^ {2}\right) ^ {a - 1}   d x. \end{array}
$$

Le changement de variable $\begin{array} { r } { t = 4 \left( \frac { 1 } { 2 } - x \right) ^ { 2 } } \end{array}$ donne 

$$
B (a, a) = \frac {1}{2 ^ {2 a - 1}} \int_ {0} ^ {1} t ^ {- 1 / 2} (1 - t) ^ {a - 1} d t = \frac {1}{2 ^ {2 a - 1}} B \left(\frac {1}{2}, a\right).
$$

Ceci, combiné avec le résultat de I.5.65, implique 

$$
\frac {\Gamma (a)}{\Gamma (2 a)} = \frac {1}{2 ^ {2 a - 1}} \frac {\Gamma \left(\frac {1}{2}\right)}{\Gamma \left(a + \frac {1}{2}\right)} = \frac {\sqrt {\pi}}{2 ^ {2 a - 1} \Gamma \left(a + \frac {1}{2}\right)}.
$$

I.5.69. 

(a) Le changement de variable y = sin x donne 

$$
\begin{array}{c} \int_ {0} ^ {\pi / 2} \tan^ {a} x d x = \int_ {0} ^ {1} y ^ {a} (1 - y ^ {2}) ^ {- \frac {a}{2} - \frac {1}{2}} d y = \frac {1}{2} \int_ {0} ^ {1} t ^ {\frac {a}{2} - \frac {1}{2}} (1 - t) ^ {- \frac {a}{2} - \frac {1}{2}} d t \\ = \frac {1}{2} B (\frac {a}{2} + \frac {1}{2}, - \frac {a}{2} + \frac {1}{2}) = \frac {\pi}{2 \cos \frac {\pi a}{2}}, \end{array}
$$

la dernière égalité se déduisant de I.5.64. 

(b) Puisque 

$$
\int_ {0} ^ {\pi} \frac {d x}{\sqrt {3 - \cos x}} = \frac {1}{\sqrt {2}} \int_ {0} ^ {\pi} \frac {d x}{\sqrt {1 + \sin^ {2} \frac {x}{2}}},
$$

le changement de variable $\begin{array} { r } { y = \sin { \frac { x } { 2 } } } \end{array}$ donne 

$$
\begin{array}{c} \int_ {0} ^ {\pi} \frac {d x}{\sqrt {3 - \cos x}} = \sqrt {2} \int_ {0} ^ {1} \frac {d y}{\sqrt {1 - y ^ {4}}} = \frac {\sqrt {2}}{4} \int_ {0} ^ {1} t ^ {- 3 / 4} (1 - t) ^ {- 1 / 2} d t \\ = \frac {\sqrt {2}}{4} B \left(\frac {1}{4}, \frac {1}{2}\right) = \frac {\sqrt {2}}{4} \frac {\Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)}{\Gamma \left(\frac {3}{4}\right)}. \end{array}
$$

En utilisant maintenant l’identité $\begin{array} { r } { \Gamma ( a ) \Gamma ( 1 - a ) = \frac { \pi } { \sin \pi a } , 0 < a < 1 } \end{array}$ on voit que $\begin{array} { r } { \Gamma \left( \frac { 1 } { 2 } \right) = \sqrt { \pi } \cot \Gamma \left( \frac { 3 } { 4 } \right) = \frac { \sqrt { 2 } \pi } { \Gamma \left( \frac { 1 } { 4 } \right) } } \end{array}$ , ce qui donne l’égalité désirée. 

(c) Comme en (a), on obtient 

$$
\begin{array}{c} \int_ {0} ^ {\pi / 2} \sin^ {a - 1} x d x = \frac {1}{2} \int_ {0} ^ {1} t ^ {a / 2 - 1} (1 - t) ^ {- 1 / 2} d t \\ = \frac {1}{2} B \left(\frac {a}{2}, \frac {1}{2}\right) = 2 ^ {a - 2} B \left(\frac {a}{2}, \frac {a}{2}\right), \end{array}
$$

la dernière égalité se déduisant de la formule de duplication (voir I.5.68). 

I.5.70. Il existe de nombreuses preuves de cette formule. On présente ici une preuve due à W. Feller [Amer. Math. Monthly, 74(1967), 1223-1225]. On pose 

$$
A _ {n} = \ln n! - \left(n + \frac {1}{2}\right) \ln n + n.\tag{1}
$$

Notre but est de prouver que 

$$
\lim _ {n \to + \infty} A _ {n} = \ln {\sqrt {2 \pi}}.
$$

On pose 

$$
a _ {k} = \frac {1}{2} \ln k - \int_ {k - 1 / 2} ^ {k} \ln x d x = \int_ {k - 1 / 2} ^ {k} \ln \left(\frac {k}{x}\right) d x,
$$

$$
b _ {k} = \int_ {k} ^ {k + 1 / 2} \ln x d x - \frac {1}{2} \ln k = \int_ {k} ^ {k + 1 / 2} \ln \left(\frac {x}{k}\right) d x.
$$

On a alors 

$$
a _ {k} - b _ {k} = 1 + \ln k + \left(k - \frac {1}{2}\right) \ln \left(k - \frac {1}{2}\right) - \left(k + \frac {1}{2}\right) \ln \left(k + \frac {1}{2}\right).
$$

En conséquence, 

$$
\sum_ {k = 1} ^ {n} (a _ {k} - b _ {k}) = n + \ln n! + \frac {1}{2} \ln \frac {1}{2} - \left(n + \frac {1}{2}\right) \ln \left(n + \frac {1}{2}\right) = B _ {n}.\tag{2}
$$

On montre alors que la série $\sum _ { k = 1 } ^ { + \infty } ( a _ { k } - b _ { k } )$ converge. Puisque 

$$
a _ {k} = \int_ {0} ^ {1 / 2} \ln \frac {1}{1 - \frac {t}{k}} d t \quad \mathrm{et} \quad b _ {k} = \int_ {0} ^ {1 / 2} \ln \left(1 + \frac {t}{k}\right) d t,\tag{3}
$$

on voit que $a _ { k } > b _ { k } > a _ { k + 1 } > 0$ . De plus, lim $a _ { k } = \operatorname* { l i m } _ { k \to + \infty } b _ { k } = 0$ . Donc la k + série 

$$
a _ {1} - b _ {1} + a _ {2} - b _ {2} + \dots + a _ {n} - b _ {n} + \dots
$$

converge d’après la règle de Leibniz. Ceci signifie que $\operatorname* { l i m } _ { n \to + \infty } B _ { n }$ existe et est égale à la somme de la série $\sum _ { k = 1 } ^ { + \infty } ( a _ { k } - b _ { k } )$ . Il découle de (3) que 

$$
a _ {k} - b _ {k} = - \int_ {0} ^ {1 / 2} \ln \left(1 - \frac {t ^ {2}}{k ^ {2}}\right) d t.
$$

D’où, 

$$
\sum_ {k = 1} ^ {+ \infty} (a _ {k} - b _ {k}) = - \int_ {0} ^ {1 / 2} \sum_ {k = 1} ^ {+ \infty} \ln \left(1 - \frac {t ^ {2}}{k ^ {2}}\right) d t,
$$

car la série dans le second membre converge uniformément sur $[ 0 , \frac { 1 } { 2 } ]$ . Donc, 

$$
\begin{array}{c} \sum_ {k = 1} ^ {+ \infty} (a _ {k} - b _ {k}) = - \int_ {0} ^ {1 / 2} \ln \prod_ {k = 1} ^ {+ \infty} \left(1 - \frac {t ^ {2}}{k ^ {2}}\right) d t \\ = - \int_ {0} ^ {1 / 2} \ln \frac {\sin \pi t}{\pi t} d t, \end{array}
$$

la dernière égalité se déduisant, par exemple, de III.8.37 (vol. I). En utilisant le résultat de I.5.1(b), on obtient 

$$
- \int_ {0} ^ {1 / 2} \ln {\frac {\sin \pi t}{\pi t}} d t = \frac {1}{2} (\ln \pi - 1).
$$

D’après (1) et (2), 

$$
\lim _ {n \rightarrow + \infty} (A _ {n} - B _ {n}) = \lim _ {n \rightarrow + \infty} \left(n + \frac {1}{2}\right) \ln \left(1 + \frac {1}{2 n}\right) + \frac {1}{2} \ln 2 = \frac {1}{2} (1 + \ln 2).
$$

Finalement, on arrive à 

$$
\lim _ {n \to + \infty} A _ {n} = \lim _ {n \to + \infty} B _ {n} + \frac {1}{2} (1 + \ln 2) = \ln {\sqrt {2 \pi}}.
$$

I.5.71. On note d’abord que Γ est infiniment dérivable sur $\mathbb { R } _ { + } ^ { * }$ . Efectivement, l’intégrale impropre $\textstyle \int _ { 0 } ^ { + \infty } x ^ { a - 1 }$ ln $x e ^ { - x }$ dx converge uniformément sur tout intervalle $[ c , d ] , 0 < c < d \mathrm { . }$ , car chacune des intégrales 

$$
\int_ {0} ^ {1} x ^ {a - 1} \ln x e ^ {- x} d x \quad \mathrm{et} \quad \int_ {1} ^ {+ \infty} x ^ {a - 1} \ln x e ^ {- x} d x
$$

converge uniformément sur $[ c , d ]$ . On voit donc, en appliquant I.5.44, que 

$$
\Gamma^ {\prime} (a) = \int_ {0} ^ {+ \infty} x ^ {a - 1} \ln x e ^ {- x} d x.
$$

La formule 

$$
\Gamma^ {(n)} (a) = \int_ {0} ^ {+ \infty} x ^ {a - 1} \ln^ {n} x e ^ {- x} d x
$$

peut s’obtenir par récurrence. Maintenant, d’après I.5.65, 

$$
\begin{array}{c} \Gamma (b) - B (a, b) = \Gamma (b) - \frac {\Gamma (a) \Gamma (b)}{\Gamma (a + b)} = \frac {\Gamma (b) b}{\Gamma (a + b)} \cdot \frac {\Gamma (a + b) - \Gamma (a)}{b} \\ = \frac {\Gamma (b + 1)}{\Gamma (a + b)} \cdot \frac {\Gamma (a + b) - \Gamma (a)}{b}. \end{array}
$$

On obtient, par passage à la limite, 

$$
\lim _ {b \to 0 ^ {+}} (\Gamma (b) - B (a, b)) = \frac {\Gamma^ {\prime} (a)}{\Gamma (a)}.
$$

Puisque (voir la solution de I.5.65) 

$$
B (a, b) = \int_ {0} ^ {+ \infty} \frac {x ^ {b - 1}}{(1 + x) ^ {a + b}} d x,
$$

on a 

$$
\frac {\Gamma^ {\prime} (a)}{\Gamma (a)} = \lim _ {b \rightarrow 0 ^ {+}} \int_ {0} ^ {+ \infty} x ^ {b - 1} \left(e ^ {- x} - \frac {1}{(1 + x) ^ {a + b}}\right) d x.\tag{1}
$$

De plus, les intégrales impropres 

$$
\int_ {0} ^ {1} x ^ {b - 1} \left(e ^ {- x} - \frac {1}{(1 + x) ^ {a + b}}\right) d x, \quad \int_ {1} ^ {+ \infty} x ^ {b - 1} \left(e ^ {- x} - \frac {1}{(1 + x) ^ {a + b}}\right) d x
$$

convergent uniformément sur $[ 0 , b _ { 0 } ]$ . Le résultat de I.5.43 s’applique donc et on peut permuter la limite et l’intégrale dans (1). Ceci complète la démonstration. 

I.5.72. 

(a) On montre d’abord que la fonction 

$$
F (x) = \frac {\sqrt {x} \Gamma \left(x + \frac {1}{2}\right)}{\Gamma (x + 1)}
$$

est croissante pour $x > 1$ . Pour ce faire, on observe que 

$$
(\ln F (x)) ^ {\prime} = \frac {1}{2 x} + \frac {\Gamma^ {\prime} \left(x + \frac {1}{2}\right)}{\Gamma \left(x + \frac {1}{2}\right)} - \frac {\Gamma^ {\prime} (x + 1)}{\Gamma (x + 1)}.
$$

D’après le problème précédent, 

$$
\begin{array}{l} \frac {\Gamma^ {\prime} (x + 1)}{\Gamma (x + 1)} - \frac {\Gamma^ {\prime} \left(x + \frac {1}{2}\right)}{\Gamma \left(x + \frac {1}{2}\right)} = \int_ {0} ^ {+ \infty} \frac {1}{(1 + t) ^ {x + 1}} \frac {\sqrt {1 + t} - 1}{t} d t \\ \qquad = \int_ {0} ^ {+ \infty} \frac {1}{(1 + t) ^ {x + 1}} \frac {1}{\sqrt {1 + t} + 1} d t \\ \qquad <   \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {1}{(1 + t) ^ {x + 1}} d t \\ \qquad = \frac {1}{2 x}, \end{array}
$$

ce qui montre que (ln $F ( x ) ) ^ { \prime } > 0$ . En conséquence, $F$ est croissante sur $] 1 , + \infty [ .$ Donc, $\operatorname* { l i m } _ { x \to + \infty } F ( x ) = \operatorname* { l i m } _ { n \to + \infty } F ( n )$ . On va utiliser la formule de duplication et la formule de Stirling données respectivement en I.5.68 et I.5.70 pour trouver cette limite. On a 

$$
\begin{array}{l} \lim _ {n \to + \infty} F (n) = \lim _ {n \to + \infty} \frac {\sqrt {n} \Gamma \left(n + \frac {1}{2}\right)}{\Gamma (n + 1)} \\ \qquad = \lim _ {n \to + \infty} \frac {\sqrt {n} \Gamma (2 n) \sqrt {\pi}}{\Gamma (n) \Gamma (n + 1) 2 ^ {2 n - 1}} \\ \qquad = \lim _ {n \to + \infty} \frac {\sqrt {n \pi} (2 n - 1) !}{(n - 1) ! n ! 2 ^ {2 n - 1}} \\ \qquad = \lim _ {n \to + \infty} \beta_ {n} \frac {\sqrt {n} (2 n - 1) ^ {2 n - 1 / 2} e ^ {- (2 n - 1)}}{\sqrt {2} n (2 n - 2) ^ {2 n - 1} e ^ {- (2 n - 2)}} = 1, \end{array}
$$

où $\{ \beta _ { n } \}$ est une suite qui converge vers 1. 

(b) Observons d’abord que si $a = 1$ , d’après I.5.65, 

$$
x ^ {a} B (a, x) = x B (1, x) = \frac {x \Gamma (1) \Gamma (x)}{\Gamma (1 + x)} = 1
$$

pour tout $x > 0$ . Donc, dans ce cas, la limite à trouver est égale à 1. On va prouver que la fonction $F _ { a } ( x ) = x ^ { a } B ( a , x )$ $x > 0$ , est croissante si $a > 1$ et décroissante si $0 < a < 1$ . On a 

$$
\begin{array}{c} (\ln F _ {a} (x)) ^ {\prime} = \frac {a}{x} + \frac {\Gamma^ {\prime} (x)}{\Gamma (x)} - \frac {\Gamma^ {\prime} (x + a)}{\Gamma (x + a)} \\ = \frac {a}{x} - \int_ {0} ^ {+ \infty} \left(\frac {1}{(1 + t) ^ {x}} - \frac {1}{(1 + t) ^ {a + x}}\right) \frac {d t}{t}. \end{array}
$$

Si $a > 1$ , alors 

$$
\begin{array}{c} \int_ {0} ^ {+ \infty} \left(\frac {1}{(1 + t) ^ {x}} - \frac {1}{(1 + t) ^ {a + x}}\right) \frac {d t}{t} = \int_ {0} ^ {+ \infty} \frac {1 + t - (1 + t) ^ {1 - a}}{(1 + t) ^ {x + 1}} \frac {d t}{t} \\ <   a \int_ {0} ^ {+ \infty} \frac {1}{(1 + t) ^ {x + 1}} d t = \frac {a}{x}, \end{array}
$$

l’inégalité précédente se déduisant de l’inégalité $( 1 + t ) ^ { 1 - a } > 1 + ( 1 - a ) t$ (voir II.3.7(a) (vol. II)). Ceci montre que (ln $F _ { a } ( x ) ) ^ { \prime } > 0$ , ce qui signifie que $F _ { a }$ est croissante. De même, si $0 \textless a \textless 1$ , alors l’inégalité $( 1 + t ) ^ { 1 - a } < 1 + ( 1 - a ) t$ (voir II.3.7(b) (vol. II)) implique que $F _ { a }$ est décroissante. Il sufit donc, pour trouver la limite cherchée, de calculer lim $F _ { a } ( n )$ . On obtient n + 

$$
\begin{array}{l} \lim _ {n \to + \infty} n ^ {a} B (a, n) = \lim _ {n \to + \infty} \frac {n ^ {a} \Gamma (a) \Gamma (n)}{\Gamma (a + n)} \\ \qquad = \lim _ {n \to + \infty} \frac {n ^ {a} \Gamma (a) (n - 1) !}{(a + n - 1) (a + n - 2) \ldots (a + 1) a \Gamma (a)}, \\ \qquad = \lim _ {n \to + \infty} \frac {n ^ {a - 1} n !}{(a + n - 1) (a + n - 2) \ldots (a + 1) a} = \Gamma (a), \end{array}
$$

la dernière égalité se déduisant de I.5.31. 

## I.6. Inégalités portant sur les intégrales

## I.6.1. Il est clair que

$$
\int_ {a} ^ {b} \left(\int_ {a} ^ {b} (f (x) g (y) - f (y) g (x)) ^ {2} d x\right) d y \geqslant 0.
$$

Donc, 

$$
2 \int_ {a} ^ {b} f ^ {2} (x) d x \int_ {a} ^ {b} g ^ {2} (x) d x - 2 \left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {2} \geqslant 0,
$$

ce qui donne l’inégalité désirée. Si maintenant $f$ et $g$ sont continues sur $[ a , b ]$ et que l’égalité est vérifiée, alors 

$$
\int_ {a} ^ {b} \left(f (x) g (y) - f (y) g (x)\right) ^ {2} d x = 0
$$

pour tout $y \in [ a , b ]$ . En conséquence, $f ( x ) g ( y ) - f ( y ) g ( x ) = 0$ pour tout $x \in [ a , b ]$ et $y \in [ a , b ]$ . Donc, s’il existe $y _ { 0 } \in [ a , b ]$ tel que $g ( y _ { 0 } ) \neq 0$ alors $\begin{array} { r } { f ( x ) = \frac { f ( y _ { 0 } ) } { g ( y _ { 0 } ) } g ( x ) } \end{array}$ . Si $g$ est identiquement nulle sur $[ a , b ]$ on peut alors prendre $\lambda _ { 1 } = 0 \mathrm { ~ e t ~ } \lambda _ { 2 } = 1$ 

I.6.2. Il s’agit d’une conséquence immédiate de l’inégalité de Cauchy-Schwarz. 

I.6.3. D’après l’inégalité de Cauchy-Schwarz (voir I.6.1), 

$$
(b - a) ^ {2} = \left(\int_ {a} ^ {b} \sqrt {f (x)} \sqrt {\frac {1}{f (x)}} d x\right) ^ {2} \leqslant \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} \frac {d x}{f (x)}.
$$

De plus, puisque 

$$
\frac {(f (x) - m) (f (x) - M)}{f (x)} \leqslant 0 \quad \text { pour } \quad a \leqslant x \leqslant b,
$$

on a 

$$
\int_ {a} ^ {b} \frac {(f (x) - m) (f (x) - M)}{f (x)} d x \leqslant 0,
$$

ce qui donne 

$$
\int_ {a} ^ {b} f (x) d x + m M \int_ {a} ^ {b} \frac {d x}{f (x)} \leqslant (m + M) (b - a).
$$

Donc, 

$$
\begin{array}{c} m M \int_ {a} ^ {b} \frac {d x}{f (x)} \int_ {a} ^ {b} f (x)   d x \leqslant (m + M) (b - a) \int_ {a} ^ {b} f (x)   d x - \left(\int_ {a} ^ {b} f (x)   d x\right) ^ {2} \\ \leqslant \frac {(m + M) ^ {2}   (b - a) ^ {2}}{4}. \end{array}
$$

La dernière inégalité se déduit du fait que la fonction $x \mapsto - x ^ { 2 } + \alpha x$ atteint son maximum en $\begin{array} { r } { x = \frac { \alpha } { 2 } } \end{array}$ 

I.6.4. Le changement de variable $\begin{array} { r } { t = \frac { x - a } { b - a } } \end{array}$ montre qu’il sufit de considérer le cas $a = 0 , b = 1$ . Posons, par commodité, 

$$
F = \int_ {0} ^ {1} f (x) d x, \quad G = \int_ {0} ^ {1} g (x) d x
$$

et 

$$
D (f, g) = \int_ {0} ^ {1} f (x) g (x) d x - F G.
$$

D’après l’inégalité de Cauchy-Schwarz (voir I.6.1), 

$$
D (f, f) = \int_ {0} ^ {1} f ^ {2} (x) d x - \left(\int_ {0} ^ {1} f (x) d x\right) ^ {2} \geqslant 0.
$$

D’autre part, on a 

$$
D (f, f) = \left(M _ {1} - F\right) \left(F - m _ {1}\right) - \int_ {0} ^ {1} \left(M _ {1} - f (x)\right) \left(f (x) - m _ {1}\right) d x,
$$

ce qui implique 

$$
D (f, f) \leqslant (M _ {1} - F) (F - m _ {1}).
$$

Clairement, 

$$
D (f, g) = \int_ {0} ^ {1} (f (x) - F) (g (x) - G) d x,
$$

et, par l’inégalité de Cauchy-Schwarz, 

$$
(D (f, g)) ^ {2} \leqslant \int_ {0} ^ {1} (f (x) - F) ^ {2} d x \int_ {0} ^ {1} (g (x) - G) ^ {2} d x = D (f, f) D (g, g).
$$

Il s’ensuit que 

$$
\begin{array}{r l} & {(D (f, g)) ^ {2} \leqslant (M _ {1} - F) (F - m _ {1}) (M _ {2} - G) (G - m _ {2})} \\ & {\quad \leqslant \frac {(M _ {1} - m _ {1}) ^ {2}}{4} \times \frac {(M _ {2} - m _ {2}) ^ {2}}{4}.} \end{array}
$$

I.6.5. On a 

$$
\begin{array}{c} \int_ {a} ^ {b} x f (x) f ^ {\prime} (x) d x = \frac {1}{2} \int_ {a} ^ {b} x \left(f ^ {2} (x)\right) ^ {\prime} d x \\ = \frac {1}{2} \left(\left[ x f ^ {2} (x) \right] _ {a} ^ {b} - \int_ {a} ^ {b} f ^ {2} (x) d x\right) = - \frac {1}{2} \end{array}
$$

et, d’après l’inégalité de Cauchy-Schwarz (voir I.6.1), 

$$
\frac {1}{4} \leqslant \int_ {a} ^ {b} \left(f ^ {2} (x)\right) ^ {\prime} d x \int_ {a} ^ {b} x ^ {2} f ^ {2} (x) d x.
$$

I.6.6. D’après l’inégalité de Cauchy-Schwarz (voir I.6.1), 

$$
\begin{array}{l} 1 = \left| \int_ {0} ^ {1} f (x) d x \right| = \left| \int_ {0} ^ {1} f (x) \frac {\sqrt {1 + x ^ {2}}}{\sqrt {1 + x ^ {2}}} d x \right| \\ \leqslant \left(\int_ {0} ^ {1} (1 + x ^ {2}) f ^ {2} (x) d x\right) ^ {1 / 2} \left(\int_ {0} ^ {1} \frac {1}{1 + x ^ {2}} d x\right) ^ {1 / 2} \\ = \left(\int_ {0} ^ {1} (1 + x ^ {2}) f ^ {2} (x) d x\right) ^ {1 / 2} \frac {\sqrt {\pi}}{2}. \end{array}
$$

Donc, 

$$
\inf _ {f \in \mathcal {A}} \int_ {0} ^ {1} (1 + x ^ {2}) f ^ {2} (x) d x \geqslant \frac {4}{\pi}.
$$

$\mathrm { L a }$ borne inférieure est égale $\begin{array} { r } { \dot { \mathrm { ~ a ~ } } \frac { 4 } { \pi } } \end{array}$ et elle est atteinte pour $\begin{array} { r } { f ( x ) = \frac { 4 } { \pi ( 1 + x ^ { 2 } ) } } \end{array}$ 

## I.6.7. L’inégalité se déduit de

$$
\int_ {a} ^ {b} (M - f (x)) (f (x) - m) d x \geqslant 0.
$$

I.6.8. On pose 

$$
F (t) = \left(\int_ {0} ^ {t} f (x) d x\right) ^ {2} - \int_ {0} ^ {t} (f (x)) ^ {3} d x, \quad t \in [ 0, 1 ].
$$

On a alors 

$$
F ^ {\prime} (t) = f (t) \left(2 \int_ {0} ^ {t} f (x) d x - (f (t)) ^ {2}\right)
$$

et si $\begin{array} { r } { G ( t ) = 2 \int _ { 0 } ^ { t } f ( x ) d x - ( f ( t ) ) ^ { 2 } } \end{array}$ , alors $G ^ { \prime } ( t ) = 2 f ( t ) ( 1 - f ^ { \prime } ( t ) ) \geqslant 0$ . En conséquence, $G ( t ) \geqslant G ( 0 ) = 0$ ce qui donne $F ^ { \prime } ( t ) \geqslant 0$ . Donc, $F ( t ) \geqslant 0 \mathrm { ~ e t ~ }$ , en particulier, $F ( 1 ) \geqslant 0$ 

De plus, si $F ( 1 ) = 0$ , alors $F ( t ) = 0$ pour $t \in [ 0 , 1 ]$ et $F ^ { \prime } ( t ) = f ( t ) G ( t ) = 0$ Ceci implique $G ^ { \prime } ( t ) = 2 f ( t ) ( 1 - f ^ { \prime } ( t ) ) = 0 { \mathrm { ~ e t ~ } } 1 - f ^ { \prime } ( t ) = 0 { \mathrm { ~ p o u r ~ } } t \in ] 0 , 1 [$ 

## I.6.9. La solution de I.2.22 implique que la fonction

$$
g (x) = \frac {1}{x - a} \int_ {a} ^ {x} f (t) d t
$$

est croissante sur $] a , b ]$ . Donc $g ( x ) \leqslant g ( b )$ . On peut prouve, comme dans la solution de I.2.22, que la fonction 

$$
h (x) = \frac {1}{b - x} \int_ {x} ^ {b} f (t) d t
$$

est croissante sur $[ a , b [$ et que $h ( a ) \leqslant h ( x )$ 

I.6.10. On suppose ici que les deux fonctions ont le même sens de variation. On a 

$$
\begin{array}{c} \int_ {a} ^ {b} \left(\int_ {a} ^ {b} (f (x) g (x) - f (x) g (y)) d x\right) d y \\ = (b - a) \int_ {a} ^ {b} f (x) g (x) d x - \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} g (x) d x \end{array}
$$

et 

$$
\begin{array}{r l} & {\int_ {a} ^ {b} \left(\int_ {a} ^ {b} (f (y) g (y) - f (y) g (x)) d x\right) d y} \\ & {\qquad = (b - a) \int_ {a} ^ {b} f (x) g (x) d x - \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} g (x) d x.} \end{array}
$$

Il s’ensuit que 

$$
\begin{array}{l} (b - a) \int_ {a} ^ {b} f (x) g (x) d x - \int_ {a} ^ {b} f (x) d x \int_ {a} ^ {b} g (x) d x \\ = \frac {1}{2} \int_ {a} ^ {b} \left(\int_ {a} ^ {b} (f (x) - f (y)) (g (x) - g (y)) d x\right) d y \geqslant 0 \end{array}
$$

car, par hypothèse, $( f ( x ) - f ( y ) ) ( g ( x ) - g ( y ) ) \geqslant 0$ pour tous x et y dans $[ a , b ]$ 

I.6.11. La démonstration est identique à celle de I.6.10. 

I.6.12. D’après l’inégalité de Tchebychev (voir I.6.10), 

$$
\begin{array}{l} \int_ {0} ^ {a} f (a - x) g (x) d x \leqslant \frac {1}{a} \int_ {0} ^ {a} f (a - x) d x \int_ {0} ^ {a} g (x) d x \\ \qquad = \frac {1}{a} \int_ {0} ^ {a} f (x) d x \int_ {0} ^ {a} g (x) d x \\ \qquad \leqslant \int_ {0} ^ {a} f (x) g (x) d x. \end{array}
$$

I.6.13. Il sufit d’appliquer l’inégalité de Tchebychev généralisée (voir I.6.11) en prenant $\begin{array} { r } { p ( x ) = q ^ { 2 } ( x ) , f ( x ) = x \mathrm { ~ e t ~ } g ( x ) = \frac { 1 } { q ( x ) } } \end{array}$ 

I.6.14. On obtient, en utilisant la convexité de $f ,$ 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d x = (b - a) \int_ {0} ^ {1} f ((1 - x) a + x b) d x \\ \qquad \leqslant (b - a) \int_ {0} ^ {1} ((1 - x) f (a) + x f (b)) d x \\ \qquad = \frac {f (a) + f (b)}{2} (b - a). \end{array}
$$

On utilise pour prouver l’autre inégalité le changement de variable $\textstyle x = { \frac { a + b } { 2 } } + t $ et on obtient 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d x = \int_ {- (b - a) / 2} ^ {(b - a) / 2} f \left(\frac {a + b}{2} + t\right) d t \\ \qquad = \int_ {0} ^ {(b - a) / 2} \left(f \left(\frac {a + b}{2} + t\right) + f \left(\frac {a + b}{2} - t\right)\right) d t \\ \qquad \geqslant \int_ {0} ^ {(b - a) / 2} 2 f \left(\frac {a + b}{2}\right) d t = (b - a) f \left(\frac {a + b}{2}\right). \end{array}
$$

I.6.15. On pose $\begin{array} { r } { f ( x ) = \frac { \ln x } { x } , x > 0 } \end{array}$ . Puisque $\textstyle f ^ { \prime \prime } ( x ) = { \frac { 2 \ln x - 3 } { x ^ { 3 } } }$ on voit que $f$ est strictement convexe sur $] e ^ { 3 / 2 } , + \infty [$ et strictement concave sur $\displaystyle | 0 , e ^ { 3 / 2 } [$ Donc, si $y > x \geqslant e ^ { 3 / 2 }$ , on a 

$$
{\frac {\ln A}{A}} = f \left({\frac {x + y}{2}}\right) <   {\frac {1}{y - x}} \int_ {x} ^ {y} {\frac {\ln t}{t}} d t = {\frac {\ln^ {2} y - \ln^ {2} x}{2 (y - x)}} = {\frac {\ln G}{L}},
$$

ce qui donne $A ^ { L } < G ^ { A }$ . On peut utiliser un raisonnement semblable pour prouver que $A ^ { L } > G ^ { A } \mathrm { ~ s i ~ } 0 < x < y \leqslant e ^ { 3 / 2 }$ 

I.6.16. Soit $c \in [ a , b ]$ tel que $f ( c ) = \operatorname* { m a x } _ { x \in [ a , b ] } f ( x )$ . On a alors, par hypothèse, 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) d x = \int_ {a} ^ {c} f (x) d x + \int_ {c} ^ {b} f (x) d x \\ \qquad = (c - a) \int_ {0} ^ {1} f ((1 - x) a + x c) d x \\ \qquad + (b - c) \int_ {0} ^ {1} f ((1 - x) c + x b) d x \\ \qquad > (c - a) \int_ {0} ^ {1} ((1 - x) f (a) + x f (c)) d x \\ \qquad + (b - c) \int_ {0} ^ {1} ((1 - x) f (c) + x f (b)) d x \\ \qquad = (c - a) \frac {f (a) + f (c)}{2} + (b - a) \frac {f (b) + f (c)}{2} \\ \qquad > \frac {1}{2} (b - a) f (c). \end{array}
$$

I.6.17. Une intégration par parties donne 

$$
\begin{array}{l} \int_ {0} ^ {a} g (x) f ^ {\prime} (x) d x + \int_ {0} ^ {b} g ^ {\prime} (x) f (x) d x \\ \qquad = \big [ g (x) f (x) \big ] _ {a} ^ {b} - \int_ {0} ^ {a} g ^ {\prime} (x) f (x) d x + \int_ {0} ^ {b} g ^ {\prime} (x) f (x) d x \\ \qquad = f (a) g (a) + \int_ {a} ^ {b} g ^ {\prime} (x) f (x) d x \\ \qquad \geqslant f (a) g (a) + \int_ {a} ^ {b} g ^ {\prime} (x) f (a) d x = f (a) g (b). \end{array}
$$

Le cas d’égalité se déduit immédiatement de ce qui précède. 

I.6.18. Le changement de variable $u = f ^ { - 1 } ( t )$ et une intégration par parties donnent 

$$
\begin{array}{c} \int_ {0} ^ {x} f (t) d t + \int_ {0} ^ {f (x)} f ^ {- 1} (t) d t = \int_ {0} ^ {x} f (t) d t + \int_ {0} ^ {x} u f ^ {\prime} (u) d u \\ = x f (x). \end{array}
$$

I.6.19. On suppose d’abord que $f ( a ) < b = f ( x )$ . D’après I.6.18, 

$$
\begin{array}{l} \int_ {0} ^ {a} f (t) d t + \int_ {0} ^ {b} f ^ {- 1} (t) d t = \int_ {0} ^ {a} f (t) d t + \int_ {0} ^ {f (a)} f ^ {- 1} (t) d t + \int_ {f (a)} ^ {b} f ^ {- 1} (t) d t \\ \qquad = a f (a) + \int_ {a} ^ {x} u f ^ {\prime} (u) d u = x f (x) - \int_ {a} ^ {x} f (u) d u \\ \qquad \geqslant x f (x) - (x - a) f (x) = a f (x) = a b. \end{array}
$$

De même, si $b \leqslant f ( a ) = y$ , 

$$
\begin{array}{l} \int_ {0} ^ {a} f (t)   d t + \int_ {0} ^ {b} f ^ {- 1} (t)   d t = \int_ {0} ^ {f ^ {- 1} (b)} f (t)   d t + \int_ {f ^ {- 1} (b)} ^ {a} f (t)   d t + \int_ {0} ^ {b} f ^ {- 1} (t)   d t \\ \qquad = f ^ {- 1} (b) b + \int_ {f ^ {- 1} (b)} ^ {f ^ {- 1} (y)} f (t)   d t \\ \qquad = f ^ {- 1} (b) b + \int_ {b} ^ {y} u \left(f ^ {- 1} (u)\right) ^ {\prime} d u \\ \qquad = y f ^ {- 1} (y) - \int_ {b} ^ {y} f ^ {- 1} (u)   d u \\ \qquad \geqslant y f ^ {- 1} (y) - (y - b) f ^ {- 1} (y) = b f ^ {- 1} (y) = b a. \end{array}
$$

I.6.20. En appliquant l’inégalité de Young à $f ( x ) = \ln ( 1 + x )$ , on obtient 

$$
\int_ {0} ^ {a} \ln (1 + x) d x + \int_ {0} ^ {b} \left(e ^ {x} - 1\right) d x \geqslant a b,
$$

ce qui donne l’inégalité souhaitée. 

I.6.21. S’il existe $x _ { 0 }$ tel que $g ^ { - 1 } ( x _ { 0 } ) > f ( x _ { 0 } )$ , par hypothèse, 

$$
\begin{array}{l} x _ {0} g ^ {- 1} (x _ {0}) \leqslant \int_ {0} ^ {x _ {0}} f (x)   d x + \int_ {0} ^ {g ^ {- 1} (x _ {0})} g (x)   d x \\ <   \int_ {0} ^ {x _ {0}} g ^ {- 1} (x)   d x + \int_ {0} ^ {g ^ {- 1} (x _ {0})} g (x)   d x \\ = x _ {0} g ^ {- 1} (x _ {0}), \end{array}
$$

la dernière égalité se déduisant de I.6.18. Contradiction. 

I.6.22. On déduit de l’inégalité de Cauchy-Schwarz (voir I.6.1) que 

$$
(2 + 3 b) ^ {2} = \left(\int_ {0} ^ {1} f (x) (x + b) d x\right) ^ {2} \leqslant \int_ {0} ^ {1} f ^ {2} (x) d x \int_ {0} ^ {1} (x + b) ^ {2} d x
$$

si $f \in { \mathcal { A } } .$ . Donc, 

$$
\int_ {0} ^ {1} f ^ {2} (x) d x \geqslant \frac {3 (2 + 3 b) ^ {2}}{3 b ^ {2} + 3 b + 1}.
$$

La dernière inégalité étant vérifiée pour tout b, 

$$
\int_ {0} ^ {1} f ^ {2} (x) d x \geqslant \max _ {b \in \mathbb {R}} \frac {3 (2 + 3 b) ^ {2}}{3 b ^ {2} + 3 b + 1} = 1 2.
$$

L’égalité est atteinte pour $f ( x ) = 6 x$ 

I.6.23. Soit $f \in { \mathcal { A } }$ . D’après l’inégalité de Cauchy-Schwarz (voir I.6.1), 

$$
\left(\int_ {0} ^ {1} (1 - x) f ^ {\prime \prime} (x) d x\right) ^ {2} \leqslant \int_ {0} ^ {1} (1 - x) ^ {2} d x \int_ {0} ^ {1} \left(f ^ {\prime \prime} (x)\right) ^ {2} d x.\tag{1}
$$

De plus, 

$$
\int_ {0} ^ {1} (1 - x) f ^ {\prime \prime} (x) d x = \left[ (1 - x) f ^ {\prime} (x) \right] _ {0} ^ {1} + \int_ {0} ^ {1} f ^ {\prime} (x) d x = - a
$$

et, en conséquence, 

$$
\int_ {0} ^ {1} \left(f ^ {\prime \prime} (x)\right) ^ {2} d x \geqslant 3 a ^ {2}.
$$

L’égalité dans (1) est vérifiée si $f ^ { \prime \prime } ( x ) = \lambda ( 1 { - } x )$ pour un certain réel λ. Puisque $f \in { \mathcal { A } } .$ on trouve $\begin{array} { r } { f ( x ) = \frac { a } { 2 } \left( x ^ { 3 } - 3 x ^ { 2 } + 2 x \right) } \end{array}$ 

I.6.24. D’après le théorème des accroissements finis, pour $x \in ] 0 , 2 [$ , 

$$
{\frac {f (x) - f (0)}{x}} = {\frac {f (x) - 1}{x}} = f ^ {\prime} (\theta_ {1}) \geqslant - 1,
$$

ce qui implique $f ( x ) \geqslant 1 - x$ . Donc, $f ( x ) \geqslant | x - 1 |$ . Il s’ensuit que 

$$
\int_ {0} ^ {2} f (x) d x \geqslant \int_ {0} ^ {2} | x - 1 | d x = 1.
$$

Puisque f est continue, l’égalité est vérifiée si et seulement si $f ( x ) = | x - 1 |$ $x \in [ 0 , 2 ]$ . Mais cette fonction n’est pas dérivable en $x = 1$ . La réponse à notre question est donc non. 

I.6.25. D’après le théorème des accroissements finis, 

$$
f (x) = f ^ {\prime} (\theta_ {1}) (x - a) \quad \mathrm{et} \quad f (x) = f ^ {\prime} (\theta_ {2}) (x - b).
$$

Si $M = \operatorname* { m a x } _ { x \in [ a , b ] } | f ^ { \prime } ( x ) |$ , alors 

$$
| f (x) | \leqslant M (x - a) \quad \text { et } \quad | f (x) | \leqslant M (b - x).
$$

Donc, 

$$
\begin{array}{l} \frac {4}{(b - a) ^ {2}} \int_ {a} ^ {b} | f (x) | d x \\ \leqslant \frac {4}{(b - a) ^ {2}} \int_ {a} ^ {(a + b) / 2} M (x - a) d x + \frac {4}{(b - a) ^ {2}} \int_ {(a + b) / 2} ^ {b} M (b - x) d x \\ = \frac {4}{(b - a) ^ {2}} \left(\frac {(b - a) ^ {2}}{8} M + \frac {(b - a) ^ {2}}{8} M\right) = M. \end{array}
$$

I.6.26. Nous allons appliquer l’inégalité 

$$
x _ {1} ^ {\alpha_ {1}} x _ {2} ^ {\alpha_ {2}} \dots x _ {n} ^ {\alpha_ {n}} \leqslant \alpha_ {1} x _ {1} + \alpha_ {2} x _ {2} + \dots + \alpha_ {n} x _ {n}
$$

pour $x _ { i } , \alpha _ { i } \quad > \quad 0 \quad ( i \quad = \quad 1 , 2 , \ldots , n )$ tels que $\sum _ { i = 1 } ^ { n } \alpha _ { i } \quad = \quad 1 \quad$ (voir, par exemple, II.4.13(b) (vol. II)). En supposant qu’aucune des fonctions ne s’annule, on pose 

$$
x _ {i} = \frac {f _ {i} (x)}{\int_ {a} ^ {b} f _ {i} (x) d x} \quad (i = 1, 2, \dots , n)
$$

et on obtient 

$$
\begin{array}{l} \frac {\int_ {a} ^ {b} \prod_ {i = 1} ^ {n} f _ {i} ^ {\alpha_ {i}} (x)   d x}{\prod_ {i = 1} ^ {n} \left(\int_ {a} ^ {b} f _ {i} (x)   d x\right) ^ {\alpha_ {i}}} = \int_ {a} ^ {b} \prod_ {i = 1} ^ {n} \left(\frac {f _ {i} (x)}{\int_ {a} ^ {b} f _ {i} (x)   d x}\right) ^ {\alpha_ {i}} d x \\ \leqslant \int_ {a} ^ {b} \left(\sum_ {i = 1} ^ {n} \frac {\alpha_ {i} f _ {i} (x)}{\int_ {a} ^ {b} f _ {i} (x)   d x}\right) d x = 1. \end{array}
$$

On remarque que la fonction $x \mapsto \prod _ { i = 1 } ^ { n } f _ { i } ^ { \alpha _ { i } } ( x )$ est Riemann-intégrable sur [a , b] car chacune des fonctions $f _ { i } ^ { \alpha _ { i } } ~ ( i = \bar { 1 } , 2 , \ldots , n )$ est Riemann-intégrable (voir, par exemple, le théorème 6.11 dans [29]). 

I.6.27. 

(a) Il sufit d’appliquer l’inégalité de Hölder en prenant $f _ { 1 } = f ^ { p }$ et $f _ { 2 } = g ^ { q }$ 

(b) On suppose d’abord que $0 < p < 1$ et on pose $\begin{array} { r } { r = { \frac { 1 } { p } } > 1 , { \frac { 1 } { r } } + { \frac { 1 } { s } } = 1 } \end{array}$ et 

$$
v = \frac {1}{g ^ {p}}, \qquad u = \frac {f ^ {p}}{v}.
$$

On a alors $f g = u ^ { r } , f ^ { p } = u v , g ^ { p } = v ^ { s }$ et, d’après (a), 

$$
\begin{array}{l} \int_ {a} ^ {b} f ^ {p} (x) d x = \int_ {a} ^ {b} u (x) v (x) d x \\ \qquad \leqslant \left(\int_ {a} ^ {b} u ^ {r} (x) d x\right) ^ {1 / r} \left(\int_ {a} ^ {b} v ^ {s} (x) d x\right) ^ {1 / s} \\ \qquad = \left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {1 / r} \left(\int_ {a} ^ {b} g ^ {q} (x) d x\right) ^ {1 / s} \\ \qquad = \left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \left(\int_ {a} ^ {b} g ^ {q} (x) d x\right) ^ {1 - p}. \end{array}
$$

Si $p < 0$ , alors $0 < q < 1$ et le raisonnement précédent s’applique encore. 

I.6.28. D’après l’inégalité de Hölder (voir I.6.26), pour $p > 1$ 

$$
a = \int_ {0} ^ {1} f (x) ^ {\frac {1}{2 p} + 1 - \frac {1}{2 p}} d x \leqslant \left(\int_ {0} ^ {1} \sqrt {f (x)} d x\right) ^ {\frac {1}{p}} a ^ {\frac {2 p - 1}{3 p}},
$$

ce qui donne 

$$
a ^ {\frac {p + 1}{3}} \leqslant \int_ {0} ^ {1} \sqrt {f (x)} d x.
$$

Puisque l’on peut choisir $p > 1$ arbitrairement, l’inégalité à prouver suit. 

I.6.29. D’après l’inégalité de Jensen (voir, par exemple, II.4.3 (vol. II)), 

$$
\varphi \left(\sum_ {k = 1} ^ {n} \frac {1}{n} f \left(a + \frac {k (b - a)}{n}\right)\right) \leqslant \sum_ {k = 1} ^ {n} \frac {1}{n} \varphi \left(f \left(a + \frac {k (b - a)}{n}\right)\right).
$$

On obtient l’inégalité cherchée en faisant tendre n vers + . 

I.6.30. On applique, comme dans le problème précédent, l’inégalité de Jensen pour obtenir 

$$
\begin{array}{l} \varphi \left(\frac {\sum_ {k = 1} ^ {n} p \left(a + \frac {k (b - a)}{n}\right) f \left(a + \frac {k (b - a)}{n}\right)}{\sum_ {k = 1} ^ {n} p \left(a + \frac {k (b - a)}{n}\right)}\right) \\ \leqslant \frac {\sum_ {k = 1} ^ {n} p \left(a + \frac {k (b - a)}{n}\right) \varphi \left(f \left(a + \frac {k (b - a)}{n}\right)\right)}{\sum_ {k = 1} ^ {n} p \left(a + \frac {k (b - a)}{n}\right)}. \end{array}
$$

Le passage à la limite lorsque n tend vers + donne le résultat voulu. 

I.6.31. La fonction $\varphi ( t ) = - \sqrt { 1 - t ^ { 2 } }$ est continue et convexe sur $[ - 1 , 1 ]$ . On peut donc appliquer l’inégalité donnée en I.6.29. 

I.6.32. On remarque d’abord que l’inégalité de Cauchy-Schwarz (voir I.6.1) reste vraie si on remplace les intégrales de Riemann par des intégrales de Riemann-Stieltjes par rapport à une fonction α monotone, autrement dit : 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d \alpha (x)\right) ^ {2} \leqslant \int_ {a} ^ {b} f ^ {2} (x) d \alpha (x) \int_ {a} ^ {b} g ^ {2} (x) d \alpha (x).
$$

On obtient, en intégrant par parties et en utilisant cette inégalité, 

$$
\begin{array}{l} \left((a + b + 1) \int_ {0} ^ {1} x ^ {a + b} f (x)   d x\right) ^ {2} = \left(f (1) - \int_ {0} ^ {1} x ^ {a + b + 1}   d f (x)\right) ^ {2} \\ \qquad = f ^ {2} (1) - 2 f (1) \int_ {0} ^ {1} x ^ {a + b + 1}   d f (x) \\ \qquad + \left(\int_ {0} ^ {1} x ^ {a + b + 1}   d f (x)\right) ^ {2} \\ \leqslant f ^ {2} (1) - 2 f (1) \int_ {0} ^ {1} x ^ {a + b + 1}   d f (x) \\ \qquad + \int_ {0} ^ {1} x ^ {2 a + 1}   d f (x) \int_ {0} ^ {1} x ^ {2 b + 1}   d f (x). \end{array}
$$

Puisque 

$$
\int_ {0} ^ {1} x ^ {k} d f (x) = f (1) - k \int_ {0} ^ {1} x ^ {k - 1} f (x) d x,
$$

on obtient 

$$
\begin{array}{l} \left((a + b + 1) \int_ {0} ^ {1} x ^ {a + b} f (x) d x\right) ^ {2} \\ \leqslant (2 a + 1) \int_ {0} ^ {1} x ^ {2 a} f (x) d x \times (2 b + 1) \int_ {0} ^ {1} x ^ {2 b} f (x) d x \\ \quad + f (1) \left(2 (a + b + 1) \int_ {0} ^ {1} x ^ {a + b} f (x) d x \right. \\ \quad \left. - (2 a + 1) \int_ {0} ^ {1} x ^ {2 a} f (x) d x - (2 b + 1) \int_ {0} ^ {1} x ^ {2 b} f (x) d x\right). \end{array}
$$

Pour voir que 

$$
\int_ {0} ^ {1} f (x) \left(2 (a + b + 1) x ^ {a + b} - (2 a + 1) x ^ {2 a} - (2 b + 1) x ^ {2 b}\right) d x \leqslant 0,
$$

on intègre par parties et on obtient 

$$
\begin{array}{c} \int_ {0} ^ {1} f (x) \left(2 (a + b + 1) x ^ {a + b} - (2 a + 1) x ^ {2 a} - (2 b + 1) x ^ {2 b}\right) d x \\ = - \int_ {0} ^ {1} \left(2 x ^ {a + b + 1} - x ^ {2 a + 1} - x ^ {2 b + 1}\right) d f (x) \\ = \int_ {0} ^ {1} \left(x ^ {a} - x ^ {b}\right) ^ {2} x   d f (x) \leqslant 0, \end{array}
$$

car f est décroissante. 

I.6.33. [26]. On peut réécrire l’inégalité à prouver sous la forme 

$$
\begin{array}{l} (2 a + 1) \int_ {0} ^ {1} x ^ {2 a} f (x) d x \times (2 b + 1) \int_ {0} ^ {1} x ^ {2 b} f (x) d x \\ \qquad \qquad \qquad \leqslant (a + b + 1) ^ {2} \left(\int_ {0} ^ {1} x ^ {a + b} f (x) d x\right) ^ {2}. \end{array}
$$

On voit facilement que si $f$ est constante sur $[ 0 , 1 ]$ ou si $a = b $ , l’égalité est alors vérifiée. On suppose donc que f n’est pas constante et que a $\neq b$ . Pour prouver cette inégalité, on considère la forme quadratique 

$$
Q (u, v) = A u ^ {2} + 2 B u v + C v ^ {2},
$$

où 

$$
\begin{array}{l} A = (2 a + 1) \int_ {0} ^ {1} x ^ {2 a} f (x) d x, \qquad B = (a + b + 1) \int_ {0} ^ {1} x ^ {a + b} f (x) d x, \\ C = (2 b + 1) \int_ {0} ^ {1} x ^ {2 b} f (x) d x \end{array}
$$

et on montre que cette forme n’est pas définie. Une intégration par parties donne 

$$
\int_ {0} ^ {1} x ^ {c} f (x) d x = \frac {f (1)}{c + 1} - \int_ {0} ^ {1} \frac {x ^ {c + 1}}{c + 1} d f (x)
$$

pour $c > 0$ . On en déduit que 

$$
Q (u, v) = f (1) (u + v) ^ {2} - \int_ {0} ^ {1} \left(x ^ {a} u + x ^ {b} v\right) ^ {2} x d f (x).
$$

Donc, $\begin{array} { r } { Q ( 1 , 1 ) = 4 f ( 1 ) - \int _ { 0 } ^ { 1 } \left( x ^ { a } + x ^ { b } \right) ^ { 2 } x d f ( x ) > 4 f ( 0 ) \geqslant 0 } \end{array}$ et il est clair que $Q ( 1 , - 1 ) < 0$  . Ceci montre que la forme quadratique n’est pas définie, ce qui implique $A C - B ^ { 2 } < 0$ 

## I.6.34. On a

$$
\int_ {a} ^ {b} \left(\int_ {- h} ^ {h} f (y + t) d y\right) d t = \int_ {- h} ^ {h} \left(\int_ {a} ^ {b} f (y + t) d t\right) d y.
$$

On remarque de plus que 

$$
\int_ {a} ^ {b} \left(\int_ {- h} ^ {h} f (y + t) d y\right) d t = \int_ {a} ^ {b} \left(\int_ {t - h} ^ {t + h} f (z) d z\right) d t = 2 h \int_ {a} ^ {b} f _ {h} (t) d t
$$

et 

$$
\int_ {- h} ^ {h} \left(\int_ {a} ^ {b} f (y + t) d t\right) d y = \int_ {- h} ^ {h} \left(\int_ {a + y} ^ {b + y} f (z) d z\right) d y.
$$

Supposons d’abord que $f \geqslant 0$ . Pour prouver l’inégalité dans ce cas, il sufit de montrer que $\begin{array} { r } { \int _ { a + y } ^ { b + y } \hat { f ( z ) } \overset { \cdot } { d z } \leqslant \int _ { a } ^ { b } \hat { f ( x ) } } \end{array}$ dx. Si $y \geqslant 0$ , alors 

$$
\int_ {a + y} ^ {b + y} f (z) d z = \int_ {a + y} ^ {b} f (z) d z \leqslant \int_ {a} ^ {b} f (x) d x.
$$

Un raisonnement semblable s’applique si $y < 0$ . On suppose maintenant que $f$ est une fonction continue quelconque et on pose $\begin{array} { r } { \tilde { f } _ { h } ( \tilde { x ) } = \frac { 1 } { 2 h } \int _ { x - h } ^ { x + h } | f ( t ) | \grave { d t } } \end{array}$ Il découle de ce que l’on a déjà prouvé que $\begin{array} { r } { \int _ { a } ^ { b } \tilde { f } _ { h } ( x ) d x \leqslant \int _ { a } ^ { b } f ( x ) } \end{array}$ dx. On a de plus 

$$
\left| f _ {h} (x) \right| = \left| \frac {1}{2 h} \int_ {x - h} ^ {x + h} f (t) d t \right| \leqslant \frac {1}{2 h} \int_ {x - h} ^ {x + h} | f (t) | d t = \tilde {f} _ {h} (x).
$$

L’inégalité est donc prouvée. 

I.6.35. 

(a) On pose 

$$
S _ {n} (x) = f _ {1} (x) + f _ {2} (x) + \dots + f _ {n} (x).
$$

On a alors, d’après l’inégalité de Hölder (voir I.6.27(a)), 

$$
\begin{array}{l} \int_ {a} ^ {b} S _ {n} ^ {k} (x) d x = \int_ {a} ^ {b} f _ {1} (x) S _ {n} ^ {k - 1} (x) d x + \dots + \int_ {a} ^ {b} f _ {n} (x) S _ {n} ^ {k - 1} (x) d x \\ \qquad \leqslant \left(\int_ {a} ^ {b} f _ {1} ^ {k} (x) d x\right) ^ {\frac {1}{k}} \left(\int_ {a} ^ {b} S _ {n} ^ {k} (x) d x\right) ^ {\frac {k - 1}{k}} \\ \qquad + \dots + \left(\int_ {a} ^ {b} f _ {n} ^ {k} (x) d x\right) ^ {\frac {1}{k}} \left(\int_ {a} ^ {b} S _ {n} ^ {k} (x) d x\right) ^ {\frac {k - 1}{k}}, \end{array}
$$

ce qui implique l’inégalité cherchée. 

(b) Il sufit d’appliquer l’inégalité donnée en I.6.27(b). 

I.6.36. Le résultat se déduit du fait que pour $x _ { 1 } , x _ { 2 } , \ldots , x _ { n } \geqslant 0$ , on a 

$$
(x _ {1} + x _ {2} + \dots + x _ {n}) ^ {k} \geqslant x _ {1} ^ {k} + x _ {2} ^ {k} + \dots + x _ {n} ^ {k}\tag{a}
$$

pour $k > 1$ et 

$$
(x _ {1} + x _ {2} + \dots + x _ {n}) ^ {k} \leqslant x _ {1} ^ {k} + x _ {2} ^ {k} + \dots + x _ {n} ^ {k}\tag{b}
$$

pour $0 < k < 1$ . (Comparez avec II.5.25 (vol. II).) 

I.6.37. Puisque $0 \leqslant \lambda \leqslant b - a$ , on voit que $a + \lambda , b - \lambda \in [ a , b ]$ . On va prouver la première inégalité. On a 

$$
\begin{array}{l} \int_ {a} ^ {b} f (x) g (x) d x - \int_ {b - \lambda} ^ {b} f (x) d x \\ \qquad = \int_ {a} ^ {b - \lambda} f (x) g (x) d x + \int_ {b - \lambda} ^ {b} f (x) (g (x) - 1) d x \\ \qquad \geqslant \int_ {a} ^ {b - \lambda} f (x) g (x) d x + f (b - \lambda) \left(\int_ {b - \lambda} ^ {b} g (x) d x - \lambda\right) \\ \qquad = \int_ {a} ^ {b - \lambda} f (x) g (x) d x + f (b - \lambda) \left(\int_ {b - \lambda} ^ {b} g (x) d x - \int_ {a} ^ {b} g (x) d x\right) \\ \qquad = \int_ {a} ^ {b - \lambda} f (x) g (x) d x - f (b - \lambda) \int_ {a} ^ {b - \lambda} g (x) d x \\ \qquad = \int_ {a} ^ {b - \lambda} g (x) (f (x) - f (b - \lambda)) d x \geqslant 0. \end{array}
$$

L’autre inégalité se démontre de la même façon. 

I.6.38. [J.E. Pe˘carić, J. Math. Anal. Appl. 88(1982), pp. 505-507]. Supposons d’abord que $\begin{array} { r } { \int _ { 0 } ^ { 1 } g ( x ) d x > 0 } \end{array}$ On obtient alors, en utilisant la version géné- ralisée de l’inégalité de Jensen énoncée en I.6.30 et en prenant $\varphi ( x ) = x ^ { p }$ $( p \geqslant 1 )$ 1 

$$
\left(\int_ {0} ^ {1} f (x) g (x) d x\right) ^ {p} \leqslant \left(\int_ {0} ^ {1} g (x) d x\right) ^ {p - 1} \int_ {0} ^ {1} (f (x)) ^ {p} g (x) d x.
$$

Il sufit maintenant de prouver que 

$$
\left(\int_ {0} ^ {1} g (x) d x\right) ^ {p - 1} \int_ {0} ^ {1} (f (x)) ^ {p} g (x) d x \leqslant \int_ {0} ^ {\lambda} (f (x)) ^ {p} d x.
$$

Pour obtenir cette inégalité, on pose 

$$
\mu = \left(\int_ {0} ^ {1} g (x) d x\right) ^ {p - 1}
$$

et on procède comme suit : 

$$
\begin{array}{l} \int_ {0} ^ {\lambda} (f (x)) ^ {p} d x - \mu \int_ {0} ^ {1} (f (x)) ^ {p} g (x) d x \\ = \int_ {0} ^ {\lambda} (f (x)) ^ {p} \left(1 - \mu g (x)\right) d x - \mu \int_ {\lambda} ^ {1} (f (x)) ^ {p} g (x) d x \\ \geqslant (f (\lambda)) ^ {p} \int_ {0} ^ {\lambda} \left(1 - \mu g (x)\right) d x - \mu \int_ {\lambda} ^ {1} (f (x)) ^ {p} g (x) d x \\ = (f (\lambda)) ^ {p} \left(\lambda - \mu \int_ {0} ^ {\lambda} g (x) d x\right) - \mu \int_ {\lambda} ^ {1} (f (x)) ^ {p} g (x) d x \\ = (f (\lambda)) ^ {p} \left(\left(\int_ {0} ^ {1} g (x) d x\right) ^ {p} - \mu \int_ {0} ^ {\lambda} g (x) d x\right) - \mu \int_ {\lambda} ^ {1} (f (x)) ^ {p} g (x) d x \\ = \mu \left((f (\lambda)) ^ {p} \int_ {\lambda} ^ {1} g (x) d x - \int_ {\lambda} ^ {1} (f (x)) ^ {p} g (x) d x\right) \\ = \mu \int_ {\lambda} ^ {1} g (x) ((f (\lambda)) ^ {p} - (f (x)) ^ {p}) d x \geqslant 0. \end{array}
$$

Le résultat énoncé est encore vérifié si $\begin{array} { r } { \int _ { 0 } ^ { 1 } g ( x ) d x = 0 } \end{array}$ . Dans ce cas, les deux membres de l’inégalité sont nuls, ce qui est une conséquence de II.3.6. 

I.6.39. Utilisez le changement de variable $x = ( b - a ) t + a , 0 \leqslant t \leqslant 1$ . 

I.6.40. On a 

$$
\begin{array}{l} \int_ {0} ^ {+ \infty} f (x) g (x) d x - A \int_ {0} ^ {\lambda} f (x) d x \\ = - \int_ {0} ^ {\lambda} \left(A - g (x)\right) \left(f (x) - f (\lambda)\right) d x - \int_ {\lambda} ^ {+ \infty} g (x) \left(f (\lambda) - f (x)\right) d x \leqslant 0. \end{array}
$$

I.6.41. On remarque qu’intégrer l’inégalité 

$$
0 \leqslant g (x) \left(\int_ {a} ^ {b} g (t) d t\right) ^ {p - 1} \leqslant 1
$$

sur $[ a , b ]$ donne $\lambda \in [ 0 , b - a ]$ . On suppose d’abord que $p \geqslant 1$ . On a alors, d’après l’inégalité généralisée de Jensen (voir la solution de I.6.38), 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \leqslant \mu \int_ {a} ^ {b} f ^ {p} (x) g (x) d x
$$

où 

$$
\mu = \left(\int_ {a} ^ {b} g (x) d x\right) ^ {p - 1}.
$$

On va utiliser l’idée d’Apéry, présentée dans la solution du problème précédent. Puisque $0 \leqslant \mu g ( x ) \leqslant 1$ , on note que 

$$
\begin{array}{l} \int_ {a} ^ {a + \lambda} f ^ {p} (x) d x - \int_ {a} ^ {b} \mu g (x) f ^ {p} (x) d x \\ \qquad = \int_ {a} ^ {a + \lambda} \left(f ^ {p} (x) - f ^ {p} (a + \lambda)\right) (1 - \mu g (x)) d x \\ \qquad + \int_ {a + \lambda} ^ {b} \left(f ^ {p} (a + \lambda) - f ^ {p} (x)\right) \mu g (x) d x \geqslant 0. \end{array}
$$

Si $0 < p \leqslant 1$ , on a alors, d’après l’inégalité généralisée de Jensen (I.6.30), 

$$
\left(\int_ {a} ^ {b} f (x) g (x) d x\right) ^ {p} \geqslant \mu \int_ {a} ^ {b} f ^ {p} (x) g (x) d x,
$$

où $\mu$ est défini comme précédemment. De plus, 

$$
\begin{array}{l} \int_ {a} ^ {b} \mu g (x) f ^ {p} (x) d x - \int_ {b - \lambda} ^ {b} f ^ {p} (x) d x \\ \qquad = \int_ {a} ^ {b - \lambda} \left(f ^ {p} (x) - f ^ {p} (b - \lambda)\right) \mu g (x) d x \\ \qquad + \int_ {b - \lambda} ^ {b} \left(f ^ {p} (b - \lambda) - f ^ {p} (x)\right) (1 - \mu g (x)) d x \geqslant 0. \end{array}
$$

I.6.42. On pose $g ( x ) = g _ { 1 } ( x ) - g _ { 2 } ( x )$ et $\begin{array} { r } { G ( x ) = \int _ { a } ^ { x } g ( t ) } \end{array}$ dt. Puisque $G ( x ) \geqslant 0$ pour $x \in [ a , b ]$ et $G ( a ) = G ( b ) = 0$ une intégration par parties donne 

$$
\begin{array}{c} \int_ {a} ^ {b} f (t) g (t) d t = \int_ {a} ^ {b} f (t) d G (t) = \left[ f (t) G (t) \right] _ {a} ^ {b} - \int_ {a} ^ {b} G (t) d f (t) \\ = - \int_ {a} ^ {b} G (t) d f (t), \end{array}
$$

ce qui implique le résultat cherché. 

I.6.43. [H. Gauchman, J. Inequal. Pure and Appl. Math. 3(2002) no. 2, article 26, pp. 9 (electronic)]. On applique l’inégalité de Stefensen donnée en I.6.37 en prenant $\begin{array} { r } { g ( x ) = \frac { f ^ { \prime } ( x ) - m } { M - m } } \end{array}$ pour obtenir 

$$
\frac {\lambda^ {2}}{2} \leqslant \int_ {a} ^ {b} \frac {f ^ {\prime} (x) - m}{M - m} (b - x) d x \leqslant \frac {(b - a) ^ {2} - (b - a - \lambda) ^ {2}}{2}
$$

et 

$$
- \frac {(b - a) ^ {2} - (b - a - \lambda) ^ {2}}{2} \leqslant \int_ {a} ^ {b} \frac {f ^ {\prime} (x) - m}{M - m} (a - x) d x \leqslant - \frac {\lambda^ {2}}{2},
$$

où $\begin{array} { r } { \lambda = \frac { f ( b ) - f ( a ) - m ( b - a ) } { M - m } } \end{array}$ En multipliant la dernière inégalité par 1 et en l’additionnant à la précédente, on obtient 

$$
\lambda^ {2} \leqslant \int_ {a} ^ {b} \frac {f ^ {\prime} (x) - m}{M - m} (b - a) d x \leqslant (b - a) ^ {2} - (b - a - \lambda) ^ {2}.
$$

Un calcul simple montre que cette inégalité est équivalente à celle demandée. 

On remarquera que ce résultat est une amélioration de l’inégalité triviale suivante : $\begin{array} { r } { { \mathrm { : ~ } } m \leq \frac { f ( b ) - { \hat { f } } ( a ) } { b - a } \leqslant M } \end{array}$ 

I.6.44. [H. Gauchman, J. Inequal. Pure and Appl. Math. 3(2002) no. 2, article 26, pp. 9 (electronic)]. Comme dans la solution du problème précédent, on applique l’inégalité de Stefensen donnée en I.6.37 en prenant $\begin{array} { r } { g ( x ) = \frac { f ^ { \prime } ( x ) - m } { M - m } } \end{array}$ On remarque d’abord qu’une intégration par parties donne 

$$
\int_ {a} ^ {b} \frac {f ^ {\prime} (x) - m}{M - m} (b - x) d x = \frac {\int_ {a} ^ {b} f (x) d x - f (a) (b - a) - \frac {m (b - a) ^ {2}}{2}}{M - m}
$$

et 

$$
\int_ {a} ^ {b} \frac {f ^ {\prime} (x) - m}{M - m} (a - x) d x = \frac {\int_ {a} ^ {b} f (x) d x - f (b) (b - a) - \frac {m (b - a) ^ {2}}{2}}{M - m}.
$$

D’après l’inégalité de Stefensen, 

$$
\frac {\lambda^ {2}}{2} \leqslant \frac {\int_ {a} ^ {b} f (x) d x - f (a) (b - a) - \frac {m (b - a) ^ {2}}{2}}{M - m} \leqslant \frac {(b - a) ^ {2}}{2} - \frac {(b - a - \lambda) ^ {2}}{2}
$$

et 

$$
\frac {(b - a - \lambda) ^ {2}}{2} - \frac {(b - a) ^ {2}}{2} \leqslant \frac {\int_ {a} ^ {b} f (x) d x - f (b) (b - a) + \frac {m (b - a) ^ {2}}{2}}{M - m} \leqslant - \frac {\lambda^ {2}}{2}.
$$

On voit maintenant en additionnant ces deux inégalités que 

$$
\begin{array}{l} \frac {2}{M - m} \left| \int_ {a} ^ {b} f (x) d x - \frac {f (a) + f (b)}{2} (b - a) \right| \\ \leqslant - \lambda^ {2} + \lambda (b - a) \\ = \frac {(f (b) - f (a) - m (b - a)) (M (b - a) - f (b) + f (a))}{(M - m) ^ {2}}. \end{array}
$$

On observe finalement que si $m = - M$ , on obtient en corollaire 

$$
\left| \int_ {a} ^ {b} f (x) d x - \frac {f (a) + f (b)}{2} (b - a) \right| \leqslant \frac {M (b - a) ^ {2}}{4} - \frac {(f (b) - f (a)) ^ {2}}{4 M}.
$$

I.6.45. Pour $0 \leqslant x \leqslant a$ , on pose 

$$
h (x) = \int_ {0} ^ {x} | f ^ {\prime} (t) | d t.
$$

On a alors 

$$
| f (x) | = \left| \int_ {0} ^ {x} f ^ {\prime} (t) d t \right| \leqslant \int_ {0} ^ {x} \left| f ^ {\prime} (t) \right| d t = h (x)
$$

et $h ^ { \prime } ( x ) = | f ^ { \prime } ( x ) |$ . En conséquence, 

$$
\begin{array}{l} \int_ {0} ^ {a} \left| f (x) f ^ {\prime} (x) \right| d x \leqslant \int_ {0} ^ {a} h (x) h ^ {\prime} (x) d x = \frac {1}{2} h ^ {2} (a) \\ \qquad = \frac {1}{2} \left(\int_ {0} ^ {a} \left| f ^ {\prime} (t) \right| d t\right) ^ {2} \\ \qquad \leqslant \frac {a}{2} \int_ {0} ^ {a} \left(f ^ {\prime} (x)\right) ^ {2} d x, \end{array}
$$

la dernière inégalité découlant de l’inégalité de Cauchy-Schwarz (voir I.6.1). 

On remarque que la constante $\frac { a } { 2 }$ est la meilleure possible. En efet, on obtient l’égalité en prenant $f ( x ) = c x$ 

I.6.46. Pour $0 \leqslant x \leqslant a$ , on pose 

$$
h (x) = \int_ {0} ^ {x} \left(\int_ {0} ^ {t _ {n - 1}} \left(\dots \left(\int_ {0} ^ {t _ {1}} | f ^ {(n)} (t) | d t\right) \dots\right) d t _ {n - 2}\right) d t _ {n - 1}.
$$

On a alors $h ^ { ( n ) } ( x ) = \left| f ^ { ( n ) } ( x ) \right|$ et 

$$
\begin{array}{l} | f (x) | = \left| \int_ {0} ^ {x} \left(\int_ {0} ^ {t _ {n - 1}} \left(\ldots \left(\int_ {0} ^ {t _ {1}} f ^ {(n)} (t)   d t\right) \ldots\right) d t _ {n - 2}\right) d t _ {n - 1} \right| \\ \leqslant \int_ {0} ^ {x} \left(\int_ {0} ^ {t _ {n - 1}} \left(\ldots \left(\int_ {0} ^ {t _ {1}} \left| f ^ {(n)} (t) \right| d t\right) \ldots\right) d t _ {n - 2}\right) d t _ {n - 1} \\ = h (x). \end{array}
$$

De plus, puisque les fonctions $h , h ^ { \prime } , \ldots$ . et $h ^ { ( n - 1 ) }$ sont croissantes, on voit que 

$$
\begin{array}{l} \int_ {0} ^ {a} \left| f (t) f ^ {(n)} (t) \right| d t \leqslant \int_ {0} ^ {a} h (t) h ^ {(n)} (t) d t \leqslant \int_ {0} ^ {a} t h ^ {\prime} (t) h ^ {(n)} (t) d t \\ \quad \leqslant \dots \leqslant \int_ {0} ^ {a} t ^ {n - 1} h ^ {n - 1} (t) h ^ {(n)} (t) d t \\ \quad \leqslant a ^ {n - 1} \frac {\left(h ^ {(n - 1)} (a)\right) ^ {2}}{2} \\ \quad = \frac {a ^ {n - 1}}{2} \left(\int_ {0} ^ {a} h ^ {(n)} (t) d t\right) ^ {2} \leqslant \frac {a ^ {n}}{2} \int_ {0} ^ {a} \left(h ^ {(n)} (t)\right) ^ {2} d t, \end{array}
$$

la dernière inégalité se déduisant de l’inégalité de Cauchy-Schwarz (voir I.6.1). 

I.6.47. On pose 

$$
z (x) = \int_ {0} ^ {x} | f ^ {\prime} (t) | ^ {q} d t.
$$

On a alors $z ^ { \prime } ( x ) = | f ^ { \prime } ( x ) | ^ { q }$ et 

$$
| f (x) | ^ {p} \leqslant \left(\int_ {0} ^ {x} \left| f ^ {\prime} (t) \right| d t\right) ^ {p}.
$$

On suppose que $q > 1$ et $q ^ { \prime }$ est tel que $\begin{array} { r } { \frac { 1 } { q } + \frac { 1 } { q ^ { \prime } } = 1 } \end{array}$ . D’après l’inégalité de Hölder (voir I.6.26), 

$$
| f (x) | ^ {p} \leqslant \left(\int_ {0} ^ {x} \left| f ^ {\prime} (t) \right| ^ {q} d t\right) ^ {p / q} a ^ {p / q ^ {\prime}}, \quad 0 \leqslant x \leqslant a.
$$

En conséquence, 

$$
\begin{array}{l} \int_ {0} ^ {a} | f (x) | ^ {p} \left| f ^ {\prime} (x) \right| ^ {q} d x \leqslant a ^ {p / q ^ {\prime}} \int_ {0} ^ {a} \left| f ^ {\prime} (x) \right| ^ {q} \left(\int_ {0} ^ {x} \left| f ^ {\prime} (t) \right| ^ {q} d t\right) ^ {p / q} d x \\ = a ^ {p / q ^ {\prime}} \int_ {0} ^ {a} z ^ {\prime} (x) (z (x)) ^ {p / q} d x \\ = a ^ {p / q ^ {\prime}} \frac {q}{p + q} z (a) ^ {\frac {p}{q} + 1} \\ = \frac {q}{p + q} a ^ {p / q ^ {\prime}} \left(\int_ {0} ^ {a} \left| f ^ {\prime} (x) \right| ^ {q} d x\right) ^ {\frac {p}{q} + 1} \\ \leqslant \frac {q}{p + q} a ^ {p} \int_ {0} ^ {a} \left| f ^ {\prime} (x) \right| ^ {p + q} d x, \end{array}
$$

la dernière inégalité se déduisant de celle de Jensen (voir I.6.29). Le cas $q = 1$ se traite de façon semblable. 

## I.6.48. On pose

$$
P _ {n} (x) = (x - a) ^ {n} (x - b) ^ {n}
$$

et on observe que $P _ { n } ^ { ( k ) } ( a ) = P _ { n } ^ { ( k ) } ( b ) = 0 { \mathrm { ~ p o u r ~ } } k = 0 , 1 , \dots , n - 1$ . Donc, par hypothèse, 

$$
P _ {n} ^ {(k)} (a) f ^ {(2 n - k - 1)} (a) = P _ {n} ^ {(k)} (b) f ^ {(2 n - k - 1)} (b) = 0
$$

pour $k = 0 , 1 , \ldots , 2 n - 1$ . On obtient donc, en intégrant $2 n$ fois par parties, 

$$
\int_ {a} ^ {b} P _ {n} (x) f ^ {(2 n)} (x) d x = \int_ {a} ^ {b} P _ {n} ^ {(2 n)} (x) f (x) d x = (2 n)! \int_ {a} ^ {b} f (x) d x.
$$

Il s’ensuit que 

$$
\left| \int_ {a} ^ {b} f (x) d x \right| \leqslant \frac {M}{(2 n) !} \int_ {a} ^ {b} | P _ {n} (x) | d x.
$$

Puisque sur $] a , b [ , P _ { n } ( x )$ est soit strictement positif, soit strictement négatif, il sufit de calculer $\textstyle \int _ { a } ^ { b } P _ { n } ( x )$ dx. Le changement de variable $x = a + t ( b - a )$ donne 

$$
\begin{array}{l} \int_ {a} ^ {b} P _ {n} (x) d x = \int_ {a} ^ {b} (x - a) ^ {n} (x - b) ^ {n} d x \\ \qquad = (- 1) ^ {n} (b - a) ^ {2 n + 1} \int_ {0} ^ {1} t ^ {n} (1 - t) ^ {n} d t \\ \qquad = (- 1) ^ {n} (b - a) ^ {2 n + 1} \frac {(n !) ^ {2}}{(2 n + 1) !}, \end{array}
$$

la dernière égalité provenant de I.5.1(c). 

## I.7. Mesure de Jordan

I.7.1. Si A est Jordan-mesurable, alors $| \mathbf { A } | = | \mathbf { A } | ^ { * } = | \mathbf { A } | _ { * } < + \infty$ . Par définition des bornes supérieures et inférieures, il s’ensuit que, étant donné $\varepsilon > 0$ il existe un ensemble élémentaire $\mathbf { E } _ { 1 }$ inclus dans A tel que 

$$
| \mathbf {A} | - | \mathbf {E} _ {1} | <   \frac {\varepsilon}{2}
$$

et un ensemble élémentaire $\mathbf { E } _ { 2 }$ contenant A tel que 

$$
| \mathbf {E} _ {2} | - | \mathbf {A} | <   \frac {\varepsilon}{2}.
$$

Ceci montre que la condition est nécessaire. On prouve maintenant que la condition est aussi sufisante pour la mesurabilité au sens de Jordan de A. En efet, étant donné $\varepsilon > 0$ , on a 

$$
\left| \mathbf {A} \right| ^ {*} - \left| \mathbf {A} \right| _ {*} \leqslant \left| \mathbf {E} _ {2} \right| - \left| \mathbf {E} _ {1} \right| <   \varepsilon ,
$$

ce qui implique $\left| \mathbf { A } \right| ^ { * } = \left| \mathbf { A } \right| _ { * }$ . 

I.7.2. Puisque les $\mathbf { A } _ { i } \ ( i \ = \ 1 , 2 , \ldots , n )$ sont Jordan-mesurables, d’après le résultat du problème précédent, étant donné $\varepsilon > 0$ il existe des ensembles élémentaires $\mathbf { E } _ { i }$ et $\mathbf { E } _ { i } ^ { \prime }$ tels que $\mathbf { E } _ { i } \subset \mathbf { A } _ { i } \subset \mathbf { E } _ { i } ^ { \prime }$ et $\begin{array} { r } { | \mathbf { E } _ { i } ^ { \prime } | - | \mathbf { E } _ { i } | < \frac { \varepsilon } { n } } \end{array}$ On a donc, pour $i = 1 , 2 , \dots , n$ 

$$
| \mathbf {A} _ {i} | - \frac {\varepsilon}{n} <   | \mathbf {E} _ {i} | \quad \mathrm{et} \quad \left| \mathbf {E} _ {i} ^ {\prime} \right| <   | \mathbf {A} _ {i} | + \frac {\varepsilon}{n}.
$$

On remarque alors que les $\mathbf { E } _ { i }$ sont deux à deux séparés, 

$$
\mathbf {E} _ {1} \cup \mathbf {E} _ {2} \cup \dots \cup \mathbf {E} _ {n} \subset \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n}
$$

et $\mathbf { E } _ { 1 } \cup \mathbf { E } _ { 2 } \cup \ldots \cup \mathbf { E } _ { n }$ est un ensemble élémentaire dont le volume est $| { \bf E } _ { 1 } | + | { \bf E } _ { 2 } | + \cdots + | { \bf E } _ { n } |$ . D’autre part, 

$$
\mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n} \subset \mathbf {E} _ {1} ^ {\prime} \cup \mathbf {E} _ {2} ^ {\prime} \cup \dots \cup \mathbf {E} _ {n} ^ {\prime}
$$

et $\mathbf { E } _ { 1 } ^ { \prime } \cup \mathbf { E } _ { 2 } ^ { \prime } \cup \mathbf { \Xi } \cdot \cdot \cdot \cup \mathbf { E } _ { n } ^ { \prime }$ est un ensemble élémentaire dont le volume est $| { \bf E } _ { 1 } ^ { \prime } | + | { \bf E } _ { 2 } ^ { \prime } | + \cdot \cdot \cdot + | { \bf E } _ { n } ^ { \prime } |$ . En conséquence, 

$$
\begin{array}{l} | \mathbf {A} _ {1} | + | \mathbf {A} _ {2} | + \dots + | \mathbf {A} _ {n} | - \varepsilon <   | \mathbf {E} _ {1} | + | \mathbf {E} _ {2} | + \dots + | \mathbf {E} _ {n} | \\ \qquad \leqslant | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n} | _ {*} \\ \qquad \leqslant | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n} | ^ {*} \\ \qquad \leqslant | \mathbf {E} _ {1} ^ {\prime} | + | \mathbf {E} _ {2} ^ {\prime} | + \dots + | \mathbf {E} _ {n} ^ {\prime} | \\ \qquad <   | \mathbf {A} _ {1} | + | \mathbf {A} _ {2} | + \dots + | \mathbf {A} _ {n} | + \varepsilon . \end{array}
$$

Puisque l’on peut choisir $\varepsilon > 0$ arbitrairement, le résultat cherché suit. 

I.7.3. Il est clair que l’énoncé est vrai pour les ensembles élémentaires. On démontre d’abord que 

$$
\left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| ^ {*} + \left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| ^ {*} \leqslant \left| \mathbf {A} _ {1} \right| ^ {*} + \left| \mathbf {A} _ {2} \right| ^ {*}.\tag{1}
$$

En efet, si ${ \bf A } _ { 1 }$ et ${ \bf A } _ { 2 }$ sont bornés et si $\mathbf { E } _ { 1 }$ et $\mathbf { E } _ { 2 }$ sont des ensembles élémentaires tels que $\mathbf { A } _ { 1 } \subset \mathbf { E } _ { 1 }$ et ${ \bf A } _ { 2 } \subset { \bf E } _ { 2 }$ , alors $\mathbf { E } _ { 1 } \cup \mathbf { E } _ { 2 }$ <sup>et</sup> <sub>et</sub> ${ \bf E } _ { 1 } \cap { \bf E } _ { 2 }$ sont tous les deux des ensembles élémentaires (ou $\mathbf { E } _ { 1 } \cap \mathbf { E } _ { 2 } = \emptyset )$ $\mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } \subset \mathbf { E } _ { 1 } \cup \mathbf { E } _ { 2 }$ $\mathbf { A } _ { 1 } \cap \mathbf { A } _ { 2 } \subset \mathbf { E } _ { 1 } \cap \mathbf { E } _ { 2 }$ . Donc, 

$$
\left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| ^ {*} + \left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| ^ {*} \leqslant \left| \mathbf {E} _ {1} \cup \mathbf {E} _ {2} \right| + \left| \mathbf {E} _ {1} \cap \mathbf {E} _ {2} \right| = \left| \mathbf {E} _ {1} \right| + \left| \mathbf {E} _ {2} \right|.
$$

En prenant la borne inférieure sur tous les ensembles élémentaires $\mathbf { E } _ { 1 } \supset \mathbf { A } _ { 1 }$ et $\mathbf { E } _ { 2 } \supset \mathbf { A } _ { 2 }$ , on obtient (1) pour les ensembles bornés. Si au moins un des ensembles n’est pas borné, l’inégalité (1) est alors vérifiée pour ${ \bf A } _ { 1 } \cap { \bf R } _ { k }$ et ${ \bf A } _ { 2 } \cap { \bf R } _ { k }$ avec $\mathbf { R } _ { k } = [ - k , k ] \times \cdots \times [ - k , k ]$ On obtient (1) en faisant tendre k vers + . De plus, la définition de la mesure intérieure de Jordan implique directement que (voir la démonstration de la première partie de (1)) 

$$
\left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| _ {*} + \left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| _ {*} \geqslant \left| \mathbf {A} _ {1} \right| _ {*} + \left| \mathbf {A} _ {2} \right| _ {*}.\tag{2}
$$

Puisque ${ \bf A } _ { 1 }$ et ${ \bf A } _ { 2 }$ sont tous les deux Jordan-mesurables, (1) et (2) impliquent 

$$
\begin{array}{c} | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} | _ {*} + | \mathbf {A} _ {1} \cap \mathbf {A} _ {2} | _ {*} \geqslant | \mathbf {A} _ {1} | + | \mathbf {A} _ {2} | \\ \geqslant | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} | ^ {*} + | \mathbf {A} _ {1} \cap \mathbf {A} _ {2} | ^ {*}. \end{array}
$$

En conséquence, si $| \mathbf { A } _ { 1 } |$ et $| \mathbf { A } _ { 2 } |$ sont finis, alors 

$$
\left(\left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| ^ {*} - \left| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \right| _ {*}\right) + \left(\left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| ^ {*} - \left| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} \right| _ {*}\right) \leqslant 0.
$$

Chacun des termes du premier membre étant positif, on conclut que $| \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } | ^ { * } = | \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } | _ { * }$ et $\left| \mathbf { A } _ { 1 } \cap \mathbf { A } _ { 2 } \right| ^ { * } = \left| \mathbf { A } _ { 1 } \cap \mathbf { A } _ { 2 } \right| _ { * } .$ . Si un des ensembles a une mesure de Jordan extérieure infinie, alors $| \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } | ^ { * } = | \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } | _ { * } = + \infty$ et la mesurabilité au sens de Jordan se déduit des considérations précédentes. 

I.7.4. On prouve d’abord que si A est contenu dans un pavé R, alors 

$$
\left| \mathbf {A} \right| _ {*} = \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*} \quad \text {et} \quad \left| \mathbf {A} \right| ^ {*} = \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| _ {*}.\tag{1}
$$

On considère pour ce faire un ensemble élémentaire $\mathbf { E } _ { 1 } \subset \mathbf { A }$ . L’ensemble élé- mentaire $\overline { { \mathbf { R } \setminus \mathbf { E } _ { 1 } } }$ contient alors $R \backslash A$ et 

$$
\left| \mathbf {R} \right| - \left| \mathbf {E} _ {1} \right| = \left| \mathbf {R} \setminus \mathbf {E} _ {1} \right| \geqslant \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*}.
$$

Donc $| \mathbf { E } _ { 1 } | \leqslant | \mathbf { R } | - | \mathbf { R } \setminus \mathbf { A } | ^ { * }$ et on obtient en passant à la borne supérieure sur l’ensemble de tous les $\mathbf { E } _ { 1 } \subset \mathbf { A }$ 

$$
\left| \mathbf {A} \right| _ {*} \leqslant \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*}.\tag{2}
$$

Soit maintenant $\mathbf { E } _ { 2 }$ un ensemble élémentaire tel que R $\mathbf { A } \subset \mathbf { E } _ { 2 } \subset \mathbf { R }$ On a alors R $\backslash \ \mathbf { E } _ { 2 } \ \subset \ \mathbf { A }$ et $| \mathbf { R } | - | \mathbf { E } _ { 2 } | = | \mathbf { R } \backslash \mathbf { E } _ { 2 } | \leqslant | \mathbf { A } | _ { * } ,$ ce qui donne $| \mathbf { R } | - | \mathbf { A } | _ { * } \leqslant | \mathbf { E } _ { 2 } |$ On voit, en prenant la borne inférieure sur tous les $\mathbf { E } _ { 2 } \supset \mathbf { R } \setminus \mathbf { A }$ , que 

$$
\left| \mathbf {R} \right| - \left| \mathbf {A} \right| _ {*} \leqslant \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*}.
$$

Ceci, combiné avec (2), donne 

$$
\left| \mathbf {A} \right| _ {*} = \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*}.
$$

L’autre égalité de (1) se prouve de façon semblable. On peut maintenant se tourner vers la démonstration du résultat énoncé. On suppose d’abord que ${ \bf A } _ { 2 }$ est borné. Soit R un pavé tel que $\mathbf { A } _ { 1 } \subset \mathbf { A } _ { 2 } \subset \mathbf { R }$ On pose $\mathbf { A } = \mathbf { A } _ { 2 } \setminus ( \mathbf { A } _ { 1 }$ . On a alors, en utilisant ce que l’on a prouvé précédemment, 

$$
\left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*} = \left| \left(\mathbf {R} \setminus \mathbf {A} _ {2}\right) \cup \mathbf {A} _ {1} \right| ^ {*} \leqslant \left| \mathbf {R} \setminus \mathbf {A} _ {2} \right| ^ {*} + \left| \mathbf {A} _ {1} \right| ^ {*} = \left| \mathbf {R} \right| - \left| \mathbf {A} _ {2} \right| _ {*} + \left| \mathbf {A} _ {1} \right| ^ {*},
$$

d’où 

$$
\left| \mathbf {A} \right| _ {*} = \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| ^ {*} \geqslant \left| \mathbf {A} _ {2} \right| _ {*} - \left| \mathbf {A} _ {1} \right| ^ {*}.\tag{3}
$$

Un raisonnement semblable donne 

$$
\left| \mathbf {A} \right| ^ {*} = \left| \mathbf {R} \right| - \left| \mathbf {R} \setminus \mathbf {A} \right| _ {*} \geqslant \left| \mathbf {A} _ {2} \right| ^ {*} - \left| \mathbf {A} _ {1} \right| _ {*}.\tag{4}
$$

Puisque ${ \bf A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ sont mesurables, on obtient 

$$
| \mathbf {A} | = | \mathbf {A} _ {2} \setminus \mathbf {A} _ {1} | = | \mathbf {A} _ {2} | - | \mathbf {A} _ {1} |.\tag{5}
$$

Si $\mathbf { A } _ { 2 }$ n’est pas borné, on considère les ensembles ${ \bf A } _ { 1 } \cap { \bf R } _ { k }$ et ${ \bf A } _ { 2 } \cap { \bf R } _ { k }$ . Leur diférence est $\mathbf { A } \cap \mathbf { R } _ { k }$ qui vérifie (5). On obtient le résultat cherché en faisant tendre k vers $+ \infty$ , du moment que $| \mathbf { A } _ { 1 } | < + \infty$ 

I.7.5. Les seuls rectangles contenus dans A sont $[ a , b ] \times [ c , c ]$ , où $[ a , b ] \subset [ 0 , 1 ]$ et $c \in [ 0 , 1 ] \backslash \mathbb { Q }$ . Donc, $| \mathbf { A } | _ { * } = 0 . \mathrm { D } ^ { \mathrm { { \prime } } } \mathrm { u n }$ autre côté, le plus petit rectangle contenant A est $[ 0 , 1 ] \times [ 0 , 1 ]$ ∗<sub>.</sub> <sub>Donc,</sub> $| \mathbf { A } | ^ { * } = 1$ 

I.7.6. On va utiliser le résultat de I.7.1. Étant donné $0 < \varepsilon < 1$ il existe $n _ { 0 } \in \mathbb { N } ^ { * }$ tel que 

$$
\frac {1}{n _ {0}} \leqslant \frac {\varepsilon}{2} <   \frac {1}{n _ {0} - 1}.
$$

Soit $\mathbf { E } _ { 1 }$ un ensemble élémentaire inscrit dans B, formé de rectangles dont un des côtés est [0 , 1] et dont l’autre est de longueur respectivement 

$$
\frac {1}{2} - \frac {\varepsilon}{2 n _ {0}}, \left(\frac {1}{2} - \frac {1}{3}\right) - \frac {\varepsilon}{2 n _ {0}}, \dots , \left(\frac {1}{n _ {0} - 1} - \frac {1}{n _ {0}}\right) - \frac {\varepsilon}{2 n _ {0}}.
$$

On a alors 

$$
| \mathbf {E} _ {1} | = 1 - \frac {1}{n _ {0}} - \frac {n _ {0} - 1}{n _ {0}} \times \frac {\varepsilon}{2} > 1 - \varepsilon .
$$

En prenant $\mathbf { E } _ { 2 } = [ 0 , 1 ] \times [ 0 , 1 ]$ , on a $| { \bf E } _ { 2 } | - | { \bf E } _ { 1 } | < \varepsilon$ . Il est clair que $| \mathbf { B } | = 1$ 

## I.7.7. D’après l’égalité (3) dans la solution de I.7.4,

$$
\left| \mathbf {A} \right| _ {*} = \left| (\mathbf {A} \cup \mathbf {B}) \setminus (\mathbf {B} \setminus \mathbf {A}) \right| _ {*} \geqslant \left| \mathbf {A} \cup \mathbf {B} \right| _ {*} - \left| \mathbf {B} \setminus \mathbf {A} \right| ^ {*} = \left| \mathbf {A} \cup \mathbf {B} \right| _ {*},
$$

la dernière égalité découlant de l’hypothèse $| \mathbf { B } | ^ { * } = 0$ . On a donc 

$$
\left| \mathbf {A} \right| _ {*} \geqslant \left| \mathbf {A} \cup \mathbf {B} \right| _ {*}.
$$

Puisque l’inégalité opposée est évidente, l’égalité est vérifiée. 

Si on prend maintenant A comme défini en I.7.5 et $\mathbf { B } = ( [ 0 , 1 ] \times [ 0 , 1 ] ) \backslash \mathbf { A }$ on voit que 

$$
1 = | \mathbf {A} \cup \mathbf {B} | _ {*} \neq 0 = | \mathbf {A} | _ {*},
$$

bien que $| \mathbf { B } | _ { * } = 0$ 

## I.7.8. On montre d’abord que

$$
| \mathbf {A} | = | \overset {\circ} {\mathbf {A}} |.\tag{1}
$$

Si un ensemble élémentaire $\mathbf { E ^ { \prime } }$ est contenu dans A, on a alors $\overset { \circ } \mathbf { E ^ { \prime } } \subset \overset { \circ } \mathbf { A }$ et $| \mathbf { E } ^ { \prime } | = | \mathbf { E } ^ { \prime } | _ { * } \leqslant | \mathbf { \Delta } ^ { \circ } | _ { * }$ . Donc, $| \mathbf { A } | \leqslant | \mathbf { \check { A } } | _ { * }$ L’inégalité opposée est évidente. Il est O O aussi clair que $| \bar { \mathbf { A } } | _ { * } \leqslant | \mathbf { A } | ^ { * } \leqslant | \mathbf { A } |$ Cela prouve (1) et la mesurabilité au sens de Jordan de $\overset { \circ } { \mathbf { A } }$ dans le cas où $| \mathbf { A } | < + \infty$ On doit prouver si $| \mathbf { A } | = + \infty$ que $\overset \circ { \mathbf { A } } \cap \mathbf { R }$ est Jordan-mesurable pour tout pavé R. Soit E un ensemble élémentaire contenu dans $\mathbf { A } \cap \mathbf { R }$ . On a 

$$
\overset {\circ} {\mathbf {E}} \subset \widehat {\mathbf {A} \cap \mathbf {R}} = \overset {\circ} {\mathbf {A}} \cap \overset {\circ} {\mathbf {R}} \subset \overset {\circ} {\mathbf {A}} \cap \mathbf {R}.
$$

Puisque $\mathbf { A } \cap \mathbf { R }$ est mesurable et $\mathbf { \left| E \right| } = \mathbf { \left| \bar { E } \right| }$ , on obtient 

$$
| \mathbf {A} \cap \mathbf {R} | \leqslant | \overset {\circ} {\mathbf {A}} \cap \mathbf {R} | _ {*}.
$$

Clairement, 

$$
\left| \stackrel {\circ} {\mathbf {A}} \cap \mathbf {R} \right| _ {*} \leqslant \left| \mathbf {A} \cap \mathbf {R} \right|,
$$

ce qui montre que $\stackrel { \circ } { | \mathbf { A } \cap \mathbf { R } | } _ { * } = | \mathbf { A } \cap \mathbf { R } |$ . De plus, 

$$
| \overset {\circ} {\mathbf {A}} \cap \mathbf {R} | ^ {*} \leqslant | \mathbf {A} \cap \mathbf {R} | = | \overset {\circ} {\mathbf {A}} \cap \mathbf {R} | _ {*},
$$

ce qui complète la preuve de la mesurabilité au sens de Jordan de $\overset { \circ } { \mathbf { A } }$ 

On se tourne maintenant vers la démonstration de la seconde partie de l’énoncé. Si A est borné, alors pour tout ensemble élémentaire E, $\mathbf { A } \subset \mathbf { E }$ si et seulement si ${ \bf \overline { { A } } } \subset { \bf E }$ car E est fermé. Ceci montre que $| \mathbf { A } | = | { \overline { { \mathbf { A } } } } | ^ { * }$ . Puisque $| \mathbf { A } | = | { \overline { { \mathbf { A } } } } | _ { * }$ , on a 

$$
| \mathbf {A} | = | \overline {{\mathbf {A}}} |.\tag{2}
$$

Supposons maintenant que A n’est pas borné. Puisque que $\overset { \circ } { \mathbf { R } }$ est ouvert, 

$$
\stackrel {\circ} {\mathbf {R}} \cap \overline {{\mathbf {A}}} \subset \overline {{\stackrel {\circ} {\mathbf {R}} \cap \mathbf {A}}}.
$$

De plus, les ensembles $\mathbf { R } \cap \mathbf { \overline { { A } } }$ et $\overset { \circ } { \mathbf { R } } \cap \overline { { \mathbf { A } } }$ difèrent par un ensemble de mesure extérieure de Jordan nulle. Il s’ensuit, d’après I.7.7, que 

$$
\left| \mathbf {R} \cap \overline {{\mathbf {A}}} \right| _ {*} = \left| \overset {\circ} {\mathbf {R}} \cap \overline {{\mathbf {A}}} \right| _ {*} \leqslant \left| \overline {{\mathbf {R} \cap \mathbf {A}}} \right| _ {*} \leqslant \left| \overline {{\mathbf {R} \cap \mathbf {A}}} \right| _ {*} = \left| \mathbf {R} \cap \mathbf {A} \right| \leqslant \left| \mathbf {R} \cap \overline {{\mathbf {A}}} \right| _ {*}.
$$

On peut facilement montrer que $| \mathbf { R } \cap { \overline { { \mathbf { A } } } } | ^ { * } \leqslant | \mathbf { R } \cap \mathbf { A } | \leqslant | \mathbf { R } \cap { \overline { { \mathbf { A } } } } | ^ { * }$ . Donc, pour tout pavé R, 

$$
\left| \mathbf {R} \cap \overline {{\mathbf {A}}} \right| = \left| \mathbf {R} \cap \mathbf {A} \right|.
$$

Finalement, en prenant ${ \bf R } = { \bf R } _ { k }$ et en faisant tendre k vers + , on obtient (2) pour des ensembles non bornés. 

I.7.9. On suppose d’abord que A est borné. Puisque $\partial \mathbf { A } = { \overline { { \mathbf { A } } } } \setminus { \overset { \circ } { \mathbf { A } } } =$ on voit, d’après les résultats de I.7.4 et I.7.8, que $| \partial \mathbf { A } | = 0$ si A est Jordanmesurable. Supposons maintenant que $| \partial \mathbf { A } | = 0$ et que A est contenu dans un pavé R. Alors, étant donné $\varepsilon > 0$ , il existe un ensemble élémentaire $\mathbf { E } \subset \mathbf { R }$ contenant la frontière de A et tel que $| \mathbf { E } | < \varepsilon$ Donc $\mathbf { R } \setminus \mathbf { E } \ = \ \mathbf { E } _ { 1 } \cup \mathbf { E } _ { 2 }$ où $\mathbf { E } _ { 1 } \subset \mathring { \mathbf { A } }$ et $\mathbf { A } \subset \mathbf { R } \setminus \mathbf { E } _ { 2 }$ . Puisque $\overline { { \mathbf { E } } } _ { 1 }$ est un ensemble élémentaire, on a $\left| \mathbf { E } _ { 1 } \right| = \left| \overline { { \mathbf { E } } } _ { 1 } \right| \leqslant \left| \mathbf { A } \right| _ { * }$ . Clairement, $\mathbf { E } _ { 1 } \cup \mathbf { E }$ est un ensemble élémentaire contenant A et $| \mathbf { A } | ^ { * } \leqslant | \mathbf { E } _ { 1 } \cup \mathbf { E } | = | \mathbf { E } _ { 1 } | + | \mathbf { E } |$ . Donc, $| \mathbf { A } | ^ { * } - | \mathbf { A } | _ { * } < \varepsilon$ 

Si maintenant A est Jordan-mesurable et non borné, alors soit $| \mathbf { A } | < + \infty$ soit $| \mathbf { A } | = + \infty$ Dans le premier cas, d’après les résultats de I.7.4 et I.7.8, $| \partial \mathbf { A } | = 0$ . Dans le second cas, pour tout pavé R, 

$$
\begin{array}{l} 0 \leqslant | \partial \mathbf {A} \cap \mathbf {R} | = | \overline {{\mathbf {A}}} \setminus \overset {\circ} {\mathbf {A}} \cap \mathbf {R} | = | \overline {{\mathbf {A}}} \cap \mathbf {R} | - | \overset {\circ} {\mathbf {A}} \cap \mathbf {R} | \\ = | \overline {{\mathbf {A}}} \cap \overset {\circ} {\mathbf {R}} | - | \overset {\circ} {\mathbf {A}} \cap \overset {\circ} {\mathbf {R}} |, \end{array}
$$

car $| \partial { \bf R } | = 0$ . De plus, puisque $\overset { \circ } { \mathbf { R } }$ est un ensemble ouvert, on a ${ \overline { { \mathbf { A } } } } \cap { \overset { \circ } { \mathbf { R } } } \subset \mathbf { A } \cap { \overset { \circ } { \mathbf { R } } }$ d’où 

$$
0 \leqslant | \partial \mathbf {A} \cap \mathbf {R} | \leqslant | \overline {{\mathbf {A} \cap \overset {\circ} {\mathbf {R}}}} | - | \widehat {\mathbf {A} \cap \mathbf {R}} | = | \mathbf {A} \cap \overset {\circ} {\mathbf {R}} | - | \mathbf {A} \cap \mathbf {R} | \leqslant 0,
$$

ce qui implique $| \partial \mathbf { A } | = 0$ 

Pour finir, on suppose que A n’est pas borné et $| \partial \mathbf { A } | = 0$ . On a alors, pour tout pavé R, $| \partial \mathbf { A } \cap \mathbf { R } | \ : = \ : 0$ et on peut montrer en répétant la considération utilisée au début de la démonstration que, étant donné $\varepsilon \ > \ 0 ,$ $| \mathbf { A } \cap \mathbf { R } | ^ { * } \leqslant | \mathbf { A } \cap \mathbf { R } | _ { * } + \varepsilon ,$ ce qui implique la mesurabilité au sens de Jordan de $\mathbf { A } \cap$ R pour tout pavé R. Il sufit, pour prouver que $| \mathbf { A } | ^ { * } = | \mathbf { A } | _ { * } ,$ de montrer que $| \mathbf { A } | _ { * } = \operatorname* { l i m } _ { \substack { l  \scriptscriptstyle \infty } } | \mathbf { A } \cap \mathbf { R } _ { k } | _ { * }$ . Pour cela, on pose $l = \operatorname* { l i m } _ { k  + \infty } | \mathbf { A } \cap \mathbf { R } _ { k } | _ { * }$ Clairement, $l \leqslant | \mathbf { A } | _ { * }$ . De plus, si E est un ensemble élémentaire contenu dans A, alors $\mathbf { E } \subset \mathbf { A } \cap \mathbf { R } _ { k }$ pour k sufisamment grand et $| \mathbf { A } | _ { * } \leqslant l$ 

## I.7.10. En utilisant I.7.9 et le fait que

$$
\partial \left(\mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n}\right) \subset \partial \left(\mathbf {A} _ {1}\right) \cup \partial \left(\mathbf {A} _ {2}\right) \cup \dots \cup \partial \left(\mathbf {A} _ {n}\right),
$$

on voit qu’une union finie d’ensembles mesurables est mesurable. Il découle de I.7.3 et I.7.8 que l’égalité annoncée est vérifiée pour $n = 2$ . En efet, si ${ \bf A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ sont séparés, alors $\frac { \circ } { \mathbf { A } _ { 1 } \cap \mathbf { A } _ { 2 } } = \overset { \circ } { \mathbf { A } } _ { 1 } \cap \overset { \circ } { \mathbf { A } } _ { 2 } = \varnothing$ , d’où 

$$
| \mathbf {A} _ {1} \cup \mathbf {A} _ {2} | = | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} | + \widehat {| \mathbf {A} _ {1} \cap \mathbf {A} _ {2} |} = | \mathbf {A} _ {1} | + | \mathbf {A} _ {2} |.
$$

On procède maintenant par récurrence. On suppose l’égalité vérifiée à l’ordre n et on prouve qu’elle l’est à l’ordre $n + 1$ . On a 

$$
\begin{array}{c} | (\mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n}) \cup \mathbf {A} _ {n + 1} | + | (\mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n}) \cap \mathbf {A} _ {n + 1} | \\ = | \mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n} | + | \mathbf {A} _ {n + 1} | = | \mathbf {A} _ {1} | + \dots + | \mathbf {A} _ {n} | + | \mathbf {A} _ {n + 1} |. \end{array}
$$

Il sufit pour conclure la démonstration de prouver que 

$$
\left| \left(\mathbf {A} _ {1} \cup \mathbf {A} _ {2} \cup \dots \cup \mathbf {A} _ {n}\right) \cap \mathbf {A} _ {n + 1} \right| = 0.
$$

Ceci provient du fait que $\mathbf { A } _ { i } \cap \mathbf { A } _ { n + 1 } \subset \partial ( \mathbf { A } _ { i } )$ . 

I.7.11. On rappelle que $\mathbf { C } \ = \ \bigcap _ { n = 1 } ^ { + \infty } \mathbf { E } _ { n }$ où on pose $\mathbf { E } _ { 1 } ~ = ~ \left[ 0 , { \frac { 1 } { 3 } } \right] \cup \left[ { \frac { 2 } { 3 } } , 1 \right]$ $\begin{array} { r } { \mathbf { E } _ { 2 } \ = \ \left[ 0 , \frac { 1 } { 9 } \right] \cup \ \left[ \frac { 2 } { 9 } , \frac { 3 } { 9 } \right] \cup \ \left[ \frac { 6 } { 9 } , \frac { 7 } { 9 } \right] \cup \ \left[ \frac { 8 } { 9 } , 1 \right] } \end{array}$ et on obtient $\mathbf { E } _ { n }$ à partir de ${ \bf E } _ { n - 1 }$ en enlevant l’ouvert représentant le second tiers de tous les $2 ^ { n - 1 }$ intervalles fermés formant $\mathbf { E } _ { n - 1 }$ . Par construction, C ne contient aucun intervalle $[ a , b ]$ $( a < b )$ d’où $| \mathbf { C } | _ { * } = 0$ . Il est aussi clair que C est contenu dans chacun des $\mathbf { E } _ { n }$ . Donc, $| \mathbf { C } | ^ { * } \leqslant | \mathbf { E } _ { n } | = \left( { \frac { 2 } { 3 } } \right) ^ { n } { \xrightarrow { } } 0$ 

I.7.12. La construction de A implique que cet ensemble ne contient aucun intervalle $[ a , b ] \ ( a < b )$ , d’où $| \mathbf { A } | _ { * } = 0$ . De plus, $\mathbf { A } ^ { c } = [ 0 , 1 ] \setminus \mathbf { A }$ est une union dénombrable d’intervalles ouverts disjoints. D’après le résultat de II.1.2, on a $| \mathbf { A } ^ { c } | _ { * } = \alpha$ . On voit donc en utilisant la relation (1) de la solution de I.7.4 que 

$$
\left| \mathbf {A} \right| ^ {*} = 1 - \left| \mathbf {A} ^ {c} \right| _ {*} = 1 - \alpha > \left| \mathbf {A} \right| _ {*}.
$$

I.7.13. L’ensemble A est mesurable et sa mesure de Jordan est nulle. Ceci se déduit du fait que $| \mathbf { A } \cap [ 0 , k ] | ^ { * } = 0$ pour tout entier k strictement positif. Soit $\varepsilon > 0$ . Il existe $n _ { 0 }$ tel que $\begin{array} { r } { \frac { 1 } { n + k } < \frac { \varepsilon } { k } } \end{array}$ pour $n > n _ { 0 }$ . L’union des intervalles $\left[ 1 , 1 + { \frac { \varepsilon } { k } } \right] , \ldots , \left[ k - 1 , k - 1 + { \frac { \varepsilon } { k } } \right]$ recouvre $\mathbf { A } \cap [ 0 , k ]$ excepté un nombre fini de points, d’où $\begin{array} { r } { | \mathbf { A } \cap [ 0 , k ] | ^ { * } \leqslant \frac { k - 1 } { k } \varepsilon < \varepsilon } \end{array}$ 

I.7.14. Il est clair que $\left| \mathbf { A } \right| ^ { * } \geqslant 1$ . D’autre part, si un ensemble élémentaire E est contenu dans A, alors $\stackrel { + \infty } { \bigcup } \mathbf I _ { k }$ est un recouvrement ouvert de l’ensemble ,k=1 compact E. D’après le théorème de Heine-Borel, il existe un sous-recouvrement fini. En conséquence, $| \mathbf { E } | \leqslant \sum _ { k = 1 } ^ { + \infty } { \frac { 1 } { 2 ^ { k + 1 } } } = { \frac { 1 } { 2 } } \operatorname { e t } | \mathbf { A } | _ { * } \leqslant { \frac { 1 } { 2 } }$ 

I.7.15. L’ensemble A défini au problème précédent est ouvert et $\mathrm { n ^ { \prime } e s t }$ pas Jordan-mesurable. Puisque cet ensemble est borné, il est inclus dans un intervalle fermé R et R  A est donc un ensemble fermé qui n’est pas mesurable au sens de Jordan. 

I.7.16. Soit $P = \{ x _ { 0 } , x _ { 1 } , \ldots , x _ { n } \}$ une partition de $[ a , b ]$ . On a alors 

$$
\underline {{\int_ {a} ^ {b}}} \chi_ {\mathbf {A}} (x) d x = \sup \sum_ {i = 1} ^ {n} m _ {i} (x _ {i} - x _ {i - 1}),
$$

où 

$$
m _ {i} = \left\{ \begin{array}{l l} 1 & \text { si } [ x _ {i - 1}, x _ {i} ] \subset \mathbf {A}, \\ 0 & \text { sinon } \end{array} \right.
$$

et la borne supérieure est prise sur l’ensemble de toutes les partitions P. Donc, 

$$
\underline {{\int_ {a} ^ {b}}} \chi_ {\mathbf {A}} (x) d x = \sup \sum_ {[ x _ {i - 1}, x _ {i} ] \subset \mathbf {A}} (x _ {i} - x _ {i - 1}) = \sup _ {\mathbf {E} \subset \mathbf {A}} | \mathbf {E} | = | \mathbf {A} | _ {*}.
$$

L’autre égalité se prouve de la même façon. 

I.7.17. On a 

$$
\underline {{\int_ {a} ^ {b}}} f (x) d x = \sup \sum_ {i = 1} ^ {n} m _ {i} (x _ {i} - x _ {i - 1}),
$$

<sup>où</sup> inf $a \ = \ x _ { 0 } \ < \ x _ { 1 } \ < \ \cdots < \ x _ { n } \ = \ b$ est une partition de $[ a , b ] , \ m _ { i } \ =$ $\{ f ( x ) : x _ { i - 1 } \leqslant x \leqslant x _ { i } \}$ et la borne supérieure est prise sur l’ensemble de toutes les partitions de [a , b]. Puisque les rectangles $[ x _ { i - 1 } , x _ { i } ] \ \times \ [ 0 , m _ { i } ]$ $i = 1 , 2 , \dots , n$ forment un ensemble élémentaire contenu dans $\mathbf { A } _ { f }$ on voit que 

$$
\left| \mathbf {A} _ {f} \right| _ {*} \geqslant \underline {{\int_ {a} ^ {b}}} f (x) d x.
$$

D’autre part, étant donné $\varepsilon > 0$ il existe un ensemble élémentaire $\mathbf { E } \subset \mathbf { A } _ { f }$ tel que $| \mathbf { E } | > | \mathbf { A } _ { f } | _ { * } - \varepsilon$ . Supposons que l’ensemble élémentaire E soit une union de rectangles $[ a _ { i } , b _ { i } ] \times [ c _ { i } , d _ { i } ] , i = 1 , 2 , \ldots , m$ . Si on ordonne toutes les extrémités $a _ { i } , b _ { i }$ on obtient une partition $P = \{ t _ { 0 } , t _ { 1 } , \dots , t _ { s } \}$ de $[ a , b ]$ . Il est clair que E est inclus dans l’ensemble élémentaire formé des rectangles $[ t _ { i - 1 } , t _ { i } ] \times [ 0 , m _ { i } ]$ $( i = 1 , 2 , \dots , s )$ où $m _ { i } = \operatorname* { i n f } \left\{ f ( x ) : t _ { i - 1 } \leqslant x \leqslant t _ { i } \right\}$ . Donc, 

$$
\underline {{\int_ {a} ^ {b}}} f (x) d x \geqslant | \mathbf {A} _ {f} | _ {*} - \varepsilon .
$$

L’autre égalité se prouve de façon semblable. 

I.7.18. On suppose que $f$ est Riemann-intégrable sur $[ a , b ]$ et que contrairement à l’énoncé du problème, $| \mathbf { J } _ { \varepsilon } | ^ { * } > 0$ pour un $\varepsilon > 0$ . Si $P = \{ x _ { 0 } , x _ { 1 } , . . . , x _ { n } \}$ est une partition de $[ a , b ]$ et si $\mathbf { J } _ { \varepsilon } \cap [ x _ { i - 1 } , x _ { i } ] \neq \varnothing$ alors $M _ { i } \mathrm { ~ - ~ } m _ { i } \mathrm { ~ \geqslant ~ } \varepsilon$ et la somme des longueurs de tels intervalles $[ x _ { i - 1 } , x _ { i } ]$ est supérieure ou égale $\dot { \mathrm { ~ a ~ } } | \mathbf { J } _ { \varepsilon } | ^ { * }$ . Donc, 

$$
U (P, f) - L (P, f) = \sum_ {n = 1} ^ {n} (M _ {i} - m _ {i}) (x _ {i} - x _ {i - 1}) \geqslant \varepsilon | \mathbf {J} _ {\varepsilon} | ^ {*},
$$

ce qui contredit l’intégrabilité de $f$ au sens de Riemann (voir le théorème 1 en I.1). On prouve maintenant que la condition est nécessaire. On se donne $\varepsilon \ > \ 0$ . Puisque $\left| \mathbf { J } _ { \varepsilon } \right| ^ { * } = 0$ il existe un nombre fini de sousintervalles disjoints recouvrant $\mathbf { J } _ { \varepsilon }$ dont la somme des longueurs est infé- rieure $\dot { \mathrm { ~ a ~ } } \varepsilon .$ . On considère la partition $P _ { 0 } ~ = ~ \{ x _ { 0 } , x _ { 1 } , . ~ . ~ . , x _ { n } \}$ formée des extrémités de ces sous-intervalles. Si l’intervalle $[ x _ { i - 1 } , x _ { i } ]$ ne contient pas de point de $\mathbf { J } _ { \varepsilon } .$ alors $o _ { f } ( x ) \ < \ \varepsilon$ pour $x \ \in \ [ x _ { i - 1 } , x _ { i } ]$ . Par définition, il existe $\delta _ { x }$ tel que diam $f \big ( \lfloor x - \delta _ { x } , x + \delta _ { x } \lceil \big ) < o _ { f } ( x ) + ( \varepsilon - o _ { f } ( x ) ) = \varepsilon$ . Les intervalles ouverts $] x - \delta _ { x } , x + \delta _ { x } [$ [ recouvrent $[ x _ { i - 1 } , x _ { i } ]$ et, d’après le théorème de Heine-Borel, il existe donc un sous-recouvrement fini. Ceci implique que $[ x _ { i - 1 } , x _ { i } ]$ peut être divisé en un nombre fini de sous-intervalles fermés sur lesquels l’oscillation de f est inférieure ${ \\mathrm { ~  ~ \hat { ~ } { ~ a ~ } ~ } } \varepsilon .$ On obtient de cette façon un afinement $P = \{ t _ { 0 } , t _ { 1 } , \dots , t _ { m } \}$ de $P _ { 0 }$ . De plus, 

$$
U (P, f) - L (P, f) = \sum_ {i = 1} ^ {m} (M _ {i} - m _ {i}) (t _ {i} - t _ {i - 1}) = S _ {1} + S _ {2},
$$

où $S _ { 1 }$ contient les termes provenant des sous-intervalles contenant des points de $\mathbf { J } _ { \varepsilon }$ et $S _ { 2 }$ contient les termes restants. Si $( M _ { i } - m _ { i } ) ( t _ { i } - t _ { i - 1 } )$ est un terme de $S _ { 2 }$ alors $M _ { i } - m _ { i } < \varepsilon \operatorname { e t } S _ { 2 } < \varepsilon ( b - a )$ . On a pour $S _ { 1 }$ la majoration $S _ { 1 } \leqslant ( M - m ) \varepsilon$ où M et m sont respectivement les bornes supérieure et inférieure de f sur $[ a , b ] . \mathrm { D } ^ { \prime } \mathrm { o } \dot { \mathrm { u } }$ 

$$
U (P, f) - L (P, f) <   \varepsilon (M - m + b - a),
$$

ce qui prouve, d’après le théorème 1 de I.1, l’intégrabilité de f au sens de Riemann. 

I.7.19. Si A est Jordan-mesurable, il existe alors, par définition, deux suites d’ensembles élémentaires vérifiant la condition. Supposons maintenant qu’il existe des suites $\{ \mathbf { B } _ { n } \}$ et $\left\{ \mathbf { C } _ { n } \right\}$ d’ensembles Jordan-mesurables telles que $\mathbf { B } _ { n } \subset \mathbf { A } \subset \mathbf { C } _ { n }$ et $\operatorname* { l i m } _ { n  + \infty } | \mathbf { B } _ { n } | = \operatorname* { l i m } _ { n  + \infty } | \mathbf { C } _ { n } | = L$ Étant donné $\varepsilon > 0$ il existe alors $n _ { 0 }$ tel que $\begin{array} { r } { | L - | \mathbf { B } _ { n } | | < \frac { \varepsilon } { 4 } } \end{array}$ et $| L - | \mathbf { C } _ { n } | | < \frac { \varepsilon } { 4 }$ pour $n \geqslant n _ { 0 }$ . De plus, puisque $\mathbf { B } _ { n }$ et $\mathbf { C } _ { n }$ sont Jordan-mesurables, il existe des ensembles élémentaires $\mathbf { E } _ { n } \subset \mathbf { B } _ { n }$ et $\mathbf { E } _ { n } ^ { \prime } \supset \mathbf { C } _ { n }$ tels que $\begin{array} { r } { | \mathbf { B } _ { n } | - | \mathbf { E } _ { n } | < \frac { \varepsilon } { 4 } } \end{array}$ et $\begin{array} { r } { | \mathbf { E } _ { n } ^ { \prime } | - | \mathbf { C } _ { n } | < \frac { \varepsilon } { 4 } } \end{array}$ . Il s’ensuit, d’après le résultat de I.7.1, que A est Jordan-mesurable et $| \mathbf { A } | = L$ 

## I.7.20. On utilise les résultats donnés en I.7.17 et I.7.19. On définit

$$
\mathbf {B} _ {0} = \left\{(x, y) \in \mathbb {R} ^ {2}: \frac {1}{\pi} \leqslant x \leqslant 1, 0 \leqslant y \leqslant \left| \sin \frac {1}{x} \right| \right\}
$$

et, pour $n \in \mathbb { N } ^ { * }$ , 

$$
\mathbf {B} _ {n} = \left\{(x, y) \in \mathbb {R} ^ {2}: \frac {1}{(n + 1) \pi} \leqslant x \leqslant \frac {1}{n \pi}, 0 \leqslant y \leqslant \left| \sin \frac {1}{x} \right| \right\}.
$$

Chaque ensemble $\mathbf { B } _ { n }$ est Jordan-mesurable et 

$$
| \mathbf {B} _ {0} | = \int_ {\frac {1}{\pi}} ^ {1} \left| \sin \frac {1}{x} \right| d x, \quad | \mathbf {B} _ {n} | = \int_ {\frac {1}{(n + 1) \pi}} ^ {\frac {1}{n \pi}} \left| \sin \frac {1}{x} \right| d x.
$$

De plus, 

$$
\mathbf {B} _ {0} \cup \mathbf {B} _ {1} \cup \dots \cup \mathbf {B} _ {n} \subset \mathbf {A} \subset \mathbf {B} _ {0} \cup \mathbf {B} _ {1} \cup \dots \cup \mathbf {B} _ {n} \cup \mathbf {D} _ {n},
$$

où ${ \bf D } _ { n } = \{ ( x , y ) \in \mathbb { R } ^ { 2 } : 0 \leqslant x \leqslant \frac { 1 } { n \pi } , 0 \leqslant y \leqslant 1 \}$ . Le résultat découle alors du fait que 

$$
\left| \mathbf {B} _ {0} \cup \mathbf {B} _ {1} \cup \dots \cup \mathbf {B} _ {n} \right| - \left| \mathbf {B} _ {0} \cup \mathbf {B} _ {1} \cup \dots \cup \mathbf {B} _ {n} \cup \mathbf {D} _ {n} \right| = \left| \mathbf {D} _ {n} \right| = \frac {1}{n \pi}.
$$

I.7.21. Il sufit de montrer la mesurabilité au sens de Jordan de $\mathbf { B } = \bigcup _ { k = 1 } ^ { + \infty } \mathbf { K } _ { n }$ $\mathrm { O n }$ note que les ${ \bf K } _ { n }$ sont deux à deux disjoints et 

$$
\mathbf {B} _ {n} = \bigcup_ {k = 1} ^ {n} \mathbf {K} _ {n} \subset \mathbf {B} \subset \mathbf {B} _ {n} \cup \mathbf {D} _ {n} = \mathbf {C} _ {n},
$$

où $\begin{array} { r } { \mathbf { D } _ { n } = \left\{ \left( x , y \right) \in \mathbb { R } ^ { 2 } : 0 \leqslant x \leqslant \frac { 1 } { n } , - \frac { 1 } { 4 ^ { n } } \leqslant y \leqslant \frac { 1 } { 4 ^ { n } } \right\} } \end{array}$ . Le résultat se déduit alors )de I.7.19 car $| \mathbf { D } _ { n } |$ *tend vers zéro lorsque n tend vers $+ \infty$ 

I.7.22. La mesurabilité au sens de Jordan de l’ensemble A découle du $\mathrm { r } \acute { \mathrm { e } } -$ sultat énoncé en I.7.19. Pour une partition $\alpha = \theta _ { 0 } < \theta _ { 1 } < \cdot \cdot \cdot < \theta _ { n } = \beta _ { : }$ on pose $\begin{array} { r l } { m _ { i } } & { { } = } \end{array}$ min $\{ f ( \theta ) : \theta _ { i - 1 } \leqslant \theta \leqslant \theta _ { i } \} , \ M _ { i } \ = \ \operatorname* { m a x } { \{ f ( \theta ) : \theta _ { i - 1 } \leqslant \theta \leqslant \theta _ { i } \} }$ $( i = 1 , \ldots , n )$ et on considère les secteurs angulaires 

$$
\begin{array}{l} \mathbf {S} _ {i} = \{(r, \theta): 0 \leqslant r \leqslant m _ {i}, \theta_ {i - 1} \leqslant \theta \leqslant \theta_ {i} \} \\ \mathbf {S} _ {i} ^ {\prime} = \{(r, \theta): 0 \leqslant r \leqslant M _ {i}, \theta_ {i - 1} \leqslant \theta \leqslant \theta_ {i} \}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/349c578aa3ccd2e3ccdf6b79027231ca63fd82658e5856a42fd635547c8c76ab.jpg)


Si $\mathbf { B } _ { n } = \bigcup _ { i = 1 } ^ { n } \mathbf { S } _ { i }$ et $\mathbf { C } _ { n } = \bigcup _ { i = 1 } ^ { n } \mathbf { S } _ { i } ^ { \prime } .$ alors $\mathbf { B } _ { n }$ et $\mathbf { C } _ { n }$ sont des ensembles Jordanmesurables tels que $\mathbf { B } _ { n } \subset \mathbf { A } \subset \mathbf { C } _ { n }$ . De plus, 

$$
| \mathbf {B} _ {n} | = \frac {1}{2} \sum_ {i = 1} ^ {n} m _ {i} ^ {2} (\theta_ {i} - \theta_ {i - 1}), \quad | \mathbf {C} _ {n} | = \frac {1}{2} \sum_ {i = 1} ^ {n} M _ {i} ^ {2} (\theta_ {i} - \theta_ {i - 1}).
$$

Puisque $f$ est continue, on conclut la démonstration en prenant une suite de partitions dont le pas tend vers zéro. 

I.7.23. On a 

$$
| \mathbf {A} | = \frac {1}{2} a ^ {2} \int_ {- \pi / 4} ^ {\pi / 4} \cos (2 \theta) d \theta = \frac {1}{2} a ^ {2}
$$

et la figure montre le cas $a = 1$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/4fae045387bc4d282fdae81ba1b4e9ecec04632d32f92b91507aa92b67def46c.jpg)


I.7.24. En utilisant le résultat de I.7.22, on obtient 

$$
| \mathbf {A} | = \frac {1}{2} a ^ {2} \int_ {- \pi / 3} ^ {\pi / 3} (1 + \cos (3 \theta)) ^ {2} d \theta = \frac {1}{2} \pi a ^ {2}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/6e56f4bd084c631ff1b0d6f73a31f1b6e0cd7fc5035a479250c51eda320765c7.jpg)


I.7.25. On considère d’abord le cas $a \geqslant b$ Les diférentes possibilités sont illustrées sur les figures suivantes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/b0c9fe574bb40039dd39b61fcfceee9b945baa8e317cb85511a682414e5d26d7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/48ed2c3a7f1f8846b96d038d5fb790f80180492a4b0a7c8c17b270c970533480.jpg)



Par symétrie, on a


$$
| \mathbf {A} | = \int_ {0} ^ {\pi} (a + b \cos \theta) ^ {2} d \theta = \frac {\pi}{2} (2 a ^ {2} + b ^ {2}).
$$

On rappelle que lorsqu’on utilise les coordonnées polaires, $r$ désigne la distance orientée d’un point à l’origine (ou pôle). Si $r < 0$ , les coordonnées $( r , \theta )$ et $( \left. \boldsymbol { r } \right. , \theta + \pi )$ représentent alors le même point. On considère maintenant le cas $a \ < \ b$ . L’équation $a + b \cos \theta = 0$ admet deux solutions dans $[ 0 , 2 \pi ] ~ ;$ $\theta _ { 1 } = \operatorname { A r c c o s } { \frac { - a } { b } }$ et $\begin{array} { r } { \theta _ { 2 } = 2 \pi - \operatorname { A r c c o s } { \frac { - a } { b } } } \end{array}$ Si $\theta \in [ 0 , \theta _ { 1 } ]$ , r est alors positif et on obtient la moitié supérieure de la boucle extérieure du limaçon. La boucle intérieure du limaçon correspond aux valeurs de $\theta$ comprises entre $\theta _ { 1 }$ et $\theta _ { 2 }$ où r est strictement négatif. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/0d4e4c0b349abf7b9b8383892794683bc94792f651d525ca0100ce3c6c066612.jpg)


L’aire délimitée par la boucle intérieure est donc 

$$
\begin{array}{l} | \mathbf {A} _ {1} | = \frac {1}{2} \int_ {\theta_ {1}} ^ {\theta_ {2}} (a + b \cos \theta) ^ {2} d \theta \\ = \frac {1}{2} \left(- 3 a \sqrt {b ^ {2} - a ^ {2}} + (b ^ {2} + 2 a ^ {2}) (\pi - \operatorname{Arccos} \frac {- a}{b})\right). \end{array}
$$

Par symétrie, l’aire délimitée par la boucle extérieure du limaçon est 

$$
\begin{array}{l} \left| \mathbf {A} _ {2} \right| = \int_ {0} ^ {\theta_ {1}} (a + b \cos \theta) ^ {2} d \theta \\ = \frac {1}{2} \left(\left(2 a ^ {2} + b ^ {2}\right) \operatorname{Arccos} \frac {- a}{b} + 3 a \sqrt {b ^ {2} - a ^ {2}}\right). \end{array}
$$

I.7.26. Une transformation en coordonnées polaires donne 

$$
r \left(\sin^ {5} \theta + \cos^ {5} \theta\right) = 5 a \sin^ {2} \theta \cos^ {2} \theta .
$$

La courbe a une boucle qui correspond aux valeurs de θ comprises entre 0 et $\frac { \pi } { 2 }$ Donc, 

$$
\begin{array}{l} | \mathbf {A} | = \frac {2 5}{2} a ^ {2} \int_ {0} ^ {\pi / 2} \frac {\sin^ {4} \theta \cos^ {4} \theta}{(\sin^ {5} \theta + \cos^ {5} \theta) ^ {2}} d \theta \\ = \frac {2 5}{2} a ^ {2} \int_ {0} ^ {\pi / 2} \frac {\tan^ {4} \theta}{(1 + \tan^ {5} \theta) ^ {2} \cos^ {2} \theta} d \theta \\ = \frac {5}{2} a ^ {2} \int_ {0} ^ {+ \infty} \frac {5 u ^ {4}}{(1 + u ^ {5}) ^ {2}} d u = \frac {5}{2} a ^ {2} \int_ {1} ^ {+ \infty} \frac {d v}{v ^ {2}} \\ = \frac {5}{2} a ^ {2}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/aad8b3f4c2c880f245a3802dfc347c87bbda2ca665841f39bb3dc7ca7c14f6eb.jpg)


I.7.27. Les points d’intersection du cercle et du limaçon sont donnés par cos $\begin{array} { r } { \theta = \frac { 1 } { 2 } } \end{array}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/1625272973b59d3ad5fbaac8916e41863d8a40f64cad3c799ce71aad52d23939.jpg)


Donc, par symétrie, 

$$
| \mathbf {A} | = \int_ {0} ^ {\pi / 3} \left((1 + 2 \cos \theta) ^ {2} - 2 ^ {2}\right) d \theta = \frac {5}{2} \sqrt {3} - \frac {\pi}{3}.
$$

I.7.28. $\mathrm { O n }$ considère une partition $a = x _ { 0 } < x _ { 1 } < \cdots < x _ { n } = b$ et on pose $m _ { i } ~ =$ min $\{ f ( x ) : x \in [ x _ { i - 1 } , x _ { i } ] \}$ , M<sub>i</sub> = max $\{ f ( x ) : x \in [ x _ { i - 1 } , x _ { i } ] \}$ . On note $\mathbf { B } _ { n }$ l’union des n cylindres obtenus en faisant tourner les rectangles $[ x _ { i - 1 } , x _ { i } ] \times [ 0 , m _ { i } ]$ autour de l’axe des abscisses et $\mathbf { C } _ { n }$ l’union des n cylindres obtenus en faisant tourner les rectangles $[ x _ { i - 1 } , x _ { i } ] \times [ 0 , M _ { i } ]$ autour du même axe. Puisque f est Riemann-intégrable sur $[ a , b ]$ , d’après I.7.19, on a 

$$
| \mathbf {V} | = \pi \int_ {a} ^ {b} f ^ {2} (x) d x.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/9581d5558b41b1443097b4e1e7a3fa63af15be732efc587390da815c5e7fa534.jpg)


I.7.29. Comme dans la solution du problème précédent, on démarre avec une partition $a = x _ { 0 } < x _ { 1 } < \cdots < x _ { n } = b$ et on considère les rectangles $[ x _ { i - 1 } , x _ { i } ] \times [ 0 , m _ { i } ]$ et $[ x _ { i - 1 } , x _ { i } ] \times [ 0 , M _ { i } ]$ , où $m _ { i } = \operatorname* { m i n } \left\{ f ( x ) : x \in [ x _ { i - 1 } , x _ { i } ] \right\}$ $M _ { i } = \operatorname* { m a x } \left\{ f ( x ) : x \in [ x _ { i - 1 } , x _ { i } ] \right\}$ . Lorsque l’on fait tourner ces rectangles autour de l’axe des ordonnées, ils balaient des enveloppes cylindriques dont les volumes sont respectivement πm<sub>i</sub> $\left( x _ { i } ^ { 2 } - x _ { i - 1 } ^ { 2 } \right)$ et $\pi M _ { i } \left( x _ { i } ^ { 2 } - x _ { i - 1 } ^ { 2 } \right)$ . Puisque l’intégrale de Riemann-Stieltjes π $\textstyle \int _ { a } ^ { b } f ( x ) d ( x ^ { 2 } )$ existe et est égale à 2π $\textstyle \int _ { a } ^ { b } x f ( x ) d x$ le résultat cherché s’en déduit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/9048a3e1eeb76a721367f48d47f040294cf451ea93e3c1df18c17571f6e01ef7.jpg)


I.7.30. On obtient par symétrie et en utilisant le résultat de I.7.29 

$$
\begin{array}{l} | \mathbf {V} | = 4 \pi \int_ {a - r} ^ {a + r} x \sqrt {r ^ {2} - (x - a) ^ {2}} d x \\ \qquad = 4 \pi \int_ {a - r} ^ {a + r} (x - a) \sqrt {r ^ {2} - (x - a) ^ {2}} d x + 4 \pi a \int_ {a - r} ^ {a + r} \sqrt {r ^ {2} - (x - a) ^ {2}} d x \\ \qquad = 4 \pi a \int_ {a - r} ^ {a + r} \sqrt {r ^ {2} - (x - a) ^ {2}} d x = 2 \pi^ {2} a r ^ {2}. \end{array}
$$

I.7.31. Le volume est égal à 

$$
\begin{array}{l} | \mathbf {V} | = \sum_ {k = 0} ^ {+ \infty} \pi \int_ {2 k \pi} ^ {(2 k + 1) \pi} e ^ {- 2 x} \sin x   d x \\ = \frac {\pi}{5} \sum_ {k = 0} ^ {+ \infty} e ^ {- 4 k \pi} \left(1 + e ^ {- 2 \pi}\right) \\ = \frac {\pi}{5 \left(1 - e ^ {- 2 \pi}\right)}. \end{array}
$$

I.7.32. L’équation paramétrique de l’ellipse est 

$$
x = a \cos t, \quad y = b \sin t, \quad 0 \leqslant t \leqslant 2 \pi .
$$

Donc, 

$$
\begin{array}{l} L = \int_ {0} ^ {2 \pi} \sqrt {(x ^ {\prime} (t)) ^ {2} + (y ^ {\prime} (t)) ^ {2}} d t = 4 \int_ {0} ^ {\pi / 2} \sqrt {a ^ {2} \sin^ {2} t + b ^ {2} \cos^ {2} t} d t \\ = 4 \int_ {0} ^ {\pi / 4} \sqrt {a ^ {2} \sin^ {2} t + b ^ {2} \cos^ {2} t} d t + 4 \int_ {\pi / 4} ^ {\pi / 2} \sqrt {a ^ {2} \sin^ {2} t + b ^ {2} \cos^ {2} t} d t. \end{array}
$$

On obtient, en faisant le changement de variable $\begin{array} { r } { t = \frac { \pi } { 2 } - s } \end{array}$ dans la dernière intégrale, 

$$
L = 4 \int_ {0} ^ {\pi / 4} \left(\sqrt {a ^ {2} \sin^ {2} t + b ^ {2} \cos^ {2} t} + \sqrt {a ^ {2} \cos^ {2} t + b ^ {2} \sin^ {2} t}\right) d t.
$$

Des calculs montrent que l’intégrande est une fonction croissante sur $[ 0 , \textstyle { \frac { \pi } { 4 } } ]$ $\mathrm { L } '$ encadrement cherché $\mathrm { s } ^ { \prime } \mathrm { e n }$ déduit. 

I.7.33. La longueur de l’ellipse est 

$$
\begin{array}{l} L = \int_ {0} ^ {2 \pi} \sqrt {(x ^ {\prime} (t)) ^ {2} + (y ^ {\prime} (t)) ^ {2}}   d t = 4 \int_ {0} ^ {\pi / 2} \sqrt {a ^ {2} - (a ^ {2} - b ^ {2}) \cos^ {2} t}   d t \\ = 4 a \int_ {0} ^ {\pi / 2} \sqrt {1 - e ^ {2} \cos^ {2} t}   d t. \end{array}
$$

D’après la formule du binôme de Newton (voir, par exemple, III.4.4 (vol. II)), si $| u | < 1$ , alors 

$$
\begin{array}{c} \sqrt {1 - u} = 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {\frac {1}{2} \left(\frac {1}{2} - 1\right) \ldots \left(\frac {1}{2} - n + 1\right)}{n !} u ^ {n} \\ = 1 - \sum_ {n = 1} ^ {+ \infty} \frac {(2 n - 3) ! !}{(2 n) ! !} u ^ {n}. \end{array}
$$

En posant $u = e \cos t ,$ , on obtient 

$$
L = 4 a \left(\frac {\pi}{2} - \sum_ {n = 1} ^ {+ \infty} \frac {(2 n - 3) ! !}{(2 n) ! !} e ^ {2 n} \int_ {0} ^ {\pi / 2} \cos^ {2 n} t d t\right)
$$

car la série converge uniformément sur $[ 0 , \textstyle { \frac { \pi } { 2 } } ]$ . D’après I.4.1(b), on a 

$$
\int_ {0} ^ {\pi / 2} \cos^ {2 n} t d t = \frac {(2 n - 1) ! !}{(2 n) ! !} \frac {\pi}{2}
$$

et le résultat cherché $\mathrm { s } ^ { \prime } \mathrm { e n }$ déduit. 

I.7.34. L’équation paramétrique de la courbe est 

$$
x = f (\theta) \cos \theta , \quad y = f (\theta) \sin \theta , \quad \alpha \leqslant \theta \leqslant \beta .
$$

Donc, 

$$
L = \int_ {\alpha} ^ {\beta} \sqrt {(f (\theta)) ^ {2} + (f ^ {\prime} (\theta)) ^ {2}} d \theta .
$$

I.7.35. 

(a) On applique la formule donnée au problème précédent. On a 

$$
L = a \int_ {0} ^ {3 \pi} \sin^ {2} {\frac {\theta}{3}} d \theta = \frac {3 \pi a}{2}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/432c04ad6231faf5c80fdba521f2e90cfdc469b36bccb8f2543ecd37a4eaaa51.jpg)


(b) L’équation paramétrique de la courbe est 

$$
x = \frac {1}{1 + \cos \theta} \cos \theta , y = \frac {1}{1 + \cos \theta} \sin \theta , \theta \in \left[ - \frac {\pi}{2}, \frac {\pi}{2} \right].
$$

On vérifie facilement que la courbe est l’arc de la parabole $y ^ { 2 } = 1 - 2 x$ $y \in \left[ - 1 , 1 \right]$ . Sa longueur est donc 

$$
L = \int_ {- 1} ^ {1} \sqrt {1 + y ^ {2}} d y = \ln (1 + \sqrt {2}) + \sqrt {2}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/73584c1a-c1ca-4a5f-aeab-bc55b3de44e5/3f65e241632946f1225b1d1f09cc804860912f1ae469d22cdff607549dce21b4.jpg)


I.7.36. On remarque que si une courbe a pour équation $\theta = g ( r ) ( a \leqslant r \leqslant b )$ et si g est continûment dérivable sur $[ a , b ]$ on peut alors, comme en I.7.34, en déduire la formule suivante pour sa longueur : 

$$
L = \int_ {a} ^ {b} \sqrt {1 + (r g ^ {\prime} (r)) ^ {2}} d r.
$$

La longueur de la courbe est donc donnée par 

$$
L = \int_ {1} ^ {3} \sqrt {1 + \left(\frac {1}{2} \left(r - \frac {1}{r}\right)\right) ^ {2}} d r = \frac {1}{2} \int_ {1} ^ {3} \left(r + \frac {1}{r}\right) d r = \frac {1}{2} (\ln 3 + 4).
$$

## I.7.37. L’équation paramétrique de la courbe est

$$
x = (1 + \cos t) \cos \left(t - \tan \frac {t}{2}\right), \quad y = (1 + \cos t) \sin \left(t - \tan \frac {t}{2}\right),
$$

où $t \in [ 0 , \beta ]$ . Donc, 

$$
\begin{array}{l} {L = \int_ {0} ^ {\beta} \sqrt {(x ^ {\prime} (t)) ^ {2} + (y ^ {\prime} (t)) ^ {2}} d t} \\ {= \int_ {0} ^ {\beta} \sqrt {\sin^ {2} (t) + (1 + \cos t) ^ {2} \left(1 - \frac {1}{2 \cos^ {2} \frac {t}{2}}\right) ^ {2}} d t} \\ {= \int_ {0} ^ {\beta} d t = \beta .} \end{array}
$$

# L’INTÉGRALE DE LEBESGUE

Énoncés 

## II.1. Mesure de Lebesgue sur la droite réelle

Pour $\mathbf { A } \subset \mathbb { R }$ , on considère une collection dénombrable d’intervalles fermés $\left\{ \mathbf { I } _ { n } \right\}$ recouvrant A, ${ \mathbf I _ { n } } = [ a _ { n } , b _ { n } ] , \ a _ { n } \leqslant b _ { n }$ autrement dit, $\mathbf { A } \subset \mathbf { \bigcup } _ { \bigcup _ { \cdot } } ^ { + \infty } \mathbf { I } _ { n }$ On ,n=1 définit la mesure extérieure de Lebesgue $m ^ { * } ( \mathbf { A } )$ de A par 

$$
m ^ {*} (\mathbf {A}) = \inf \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | = \inf \sum_ {n = 1} ^ {+ \infty} (b _ {n} - a _ {n}),
$$

où la borne inférieure est prise sur tous les recouvrements dénombrables de A par des intervalles fermés. Clairement, les intervalles fermés apparaissant dans la définition de la mesure extérieure de Lebesgue peuvent être remplacés par des intervalles ouverts $] a _ { n } , b _ { n } [ .$ La mesure extérieure de Lebesgue a les propriétés suivantes : 

(i) Si $\mathbf { A } \subset \mathbf { B }$ , alors $m ^ { * } ( \mathbf { A } ) \leqslant m ^ { * } ( \mathbf { B } )$ . 

(ii) $m ^ { * } \left( \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n } \right) \leqslant \sum _ { n = 1 } ^ { + \infty } m ^ { * } ( \mathbf { A } _ { n } ) .$ 

Un ensemble A est dit Lebesgue-mesurable (ou mesurable), si la condition de Carathéodory 

$$
m ^ {*} (\mathbf {E}) = m ^ {*} (\mathbf {E} \cap \mathbf {A}) + m ^ {*} (\mathbf {E} \setminus \mathbf {A})
$$

est vérifiée pour tout ensemble $\textbf { E } \subset \mathbb { R }$ La collection M de tous les sousensembles Lebesgue-mesurables de R est une $\sigma \mathrm { - } a l g \dot { e } b r e :$ le complémentaire d’un ensemble mesurable est mesurable et l’union d’une collection dénombrable d’ensembles mesurables est mesurable. On rappelle que la collection B des boréliens est la plus petite σ-algèbre contenant tous les ensembles ouverts de R. Tous les boréliens sont mesurables. Si A est un ensemble mesurable, on définit la mesure de Lebesgue m(A) comme étant la mesure extérieure de A. La mesure m est dénombrablement additive sur M, autrement dit, si les ensembles $\mathbf { A } _ { n } \subset \mathfrak { M }$ sont deux à deux disjoints, alors 

$$
m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = \sum_ {n = 1} ^ {+ \infty} m (\mathbf {A} _ {n}).
$$

II.1.1. Démontrer que A est mesurable si $m ^ { * } ( \mathbf { A } ) = 0$ 

II.1.2. Soit $\mathbf { S } = \mathbf { \bigcup } ^ { + \infty } \mathbf { I } _ { n }$ où les ${ \bf I } _ { n } \left( n \in \mathbb { N } ^ { * } \right)$ sont des intervalles fermés. Prouver ,n=1 que $m ( \mathbf { S } ) = | \mathbf { S } | _ { * }$ où $| \mathbf { S } | _ { * }$ représente la mesure intérieure de Jordan de S. 

II.1.3. Soit $\mathbf { S } _ { 1 } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n } \operatorname { e t } \mathbf { S } _ { 2 } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { K } _ { n }$ , où $\mathbf { I } _ { n } , \mathbf { K } _ { n } \left( n \in \mathbb { N } ^ { * } \right)$ sont des intervalles fermés. Prouver que 

$$
m (\mathbf {S} _ {1} \cup \mathbf {S} _ {2}) + m (\mathbf {S} _ {1} \cap \mathbf {S} _ {2}) = m (\mathbf {S} _ {1}) + m (\mathbf {S} _ {2}).
$$

II.1.4. Prouver que, quels que soient les ensembles A et B, 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) + m ^ {*} (\mathbf {A} \cap \mathbf {B}) \leqslant m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}).
$$

II.1.5. L’ensemble G étant un ouvert, soit A et B tels que $\mathbf { A } \subset \mathbf { G }$ et $\mathbf { B } \cap \mathbf { G } = \emptyset$ Prouver que 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) = m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}).
$$

II.1.6. Soit A et B des ensembles séparés par une distance strictement positive, autrement dit, 

$$
d (\mathbf {A}, \mathbf {B}) = \inf \left\{\left| x - y \right|: x \in \mathbf {A}, y \in \mathbf {B} \right\} > 0.
$$

On a alors 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) = m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}).
$$

II.1.7. Montrer que si $m ( \mathbf { A } ) = 0$ , on a alors, pour tout B, 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) = m ^ {*} (\mathbf {B} \setminus \mathbf {A}) = m ^ {*} (\mathbf {B}).
$$

II.1.8. Prouver que si A est un ensemble mesurable de mesure finie, on a alors, pour tout $\mathbf { B } \supset \mathbf { A }$ ， 

$$
m ^ {*} (\mathbf {B} \setminus \mathbf {A}) = m ^ {*} (\mathbf {B}) - m (\mathbf {A}).
$$

II.1.9. Prouver que si A et B sont mesurables, alors 

$$
m (\mathbf {A} \cup \mathbf {B}) + m (\mathbf {A} \cap \mathbf {B}) = m (\mathbf {A}) + m (\mathbf {B}).
$$

II.1.10. Prouver que si $m ^ { * } ( { \bf A } ) < + \infty$ et s’il existe ${ \bf A } _ { 1 }$ , sous-ensemble mesurable de A, tel que $m ( \mathbf { A } _ { 1 } ) = m ^ { * } ( \mathbf { A } )$ , alors A est mesurable. 

II.1.11. Soit A un sous-ensemble de R. Prouver que, pour tout $\varepsilon > 0$ , il existe un ensemble ouvert G tel que $\mathbf { A } \subset \mathbf { G }$ et $m ( \mathbf { G } ) < m ^ { * } ( \mathbf { A } ) + \varepsilon$ . Prouver aussi qu’il existe un $\mathcal { G } _ { \delta } \mathrm { - e n s e m b l }$ e $\mathbf { A } _ { 2 }$ tel que $\mathbf { A } \subset \mathbf { A } _ { 2 }$ et $m ( { \bf A } _ { 2 } ) = m ^ { * } ( { \bf A } )$ 

II.1.12. Montrer que pour tout $\mathbf { A } \subset \mathbb { R }$ , les énoncés suivants sont équivalents : 

(i) A est mesurable. 

(ii) Étant donné $\varepsilon > 0$ , il existe un ouvert $\mathbf { G } \supset \mathbf { A }$ tel que 

$$
m ^ {*} (\mathbf {G} \setminus \mathbf {A}) <   \varepsilon .
$$

(iii) Il existe un $\mathcal { G } _ { \delta ^ { - } } \mathrm { e n s e m b }$ le $\mathbf { U } \supset \mathbf { A }$ tel que $m ^ { * } ( \mathbf { U } \setminus \mathbf { A } ) = 0$ 

(iv) Étant donné $\varepsilon > 0$ , il existe un fermé $\mathbf { F } \subset \mathbf { A }$ tel que 

$$
m ^ {*} (\mathbf {A} \setminus \mathbf {F}) <   \varepsilon .
$$

(v) Il existe un $\mathcal { F } _ { \sigma } \mathrm { { - e n s e m b } }$ le $\mathbf { V } \subset \mathbf { A }$ tel que $m ^ { * } ( \mathbf { A } \setminus \mathbf { V } ) = 0$ 

II.1.13. Prouver que si $m ^ { * } ( { \bf A } ) < + \infty$ , alors A est mesurable si et seulement si pour tout $\varepsilon > 0 .$ , il existe une union finie W d’intervalles ouverts telle que $m ^ { * } ( \mathbf { W } \triangle \mathbf { A } ) < \varepsilon$ où $\mathbf { W } \triangle \mathbf { A }$ est la diférence symétrique de W et A, soit $\mathbf { W } \triangle \mathbf { A } =$ $( \mathbf { W } \setminus \mathbf { A } ) \cup ( \mathbf { A } \setminus \mathbf { W } )$ 

II.1.14. Pour $\mathbf { A } \subset \mathbb { R }$ , on définit la mesure intérieure de Lebesgue $m _ { * } ( \mathbf { A } )$ de A en posant 

$$
m _ {*} (\mathbf {A}) = \sup \left\{m (\mathbf {B}): \mathbf {B} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A} \right\},
$$

où M est la $\sigma { \mathrm { - a l g } } { \mathrm { \dot { e } b r e } }$ de tous les sous-ensembles mesurables de R. Démontrer : 

(a) Si A est mesurable, alors $m _ { * } ( { \bf A } ) = m ^ { * } ( { \bf A } )$ 

(b) Si A est un sous-ensemble d’un intervalle fermé borné I, alors 

$$
m _ {*} (\mathbf {A}) = | \mathbf {I} | - m ^ {*} (\mathbf {I} \setminus \mathbf {A}).
$$

(c) Si $m _ { * } ( { \bf A } ) = m ^ { * } ( { \bf A } ) < + \infty$ alors A est mesurable. 

(d) Pour tout ensemble A et tout ensemble C, 

$$
m _ {*} (\mathbf {A} \cup \mathbf {C}) + m _ {*} (\mathbf {A} \cap \mathbf {C}) \geqslant m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {C}).
$$

(e) Si les $\mathbf { A } _ { n } \ ( n \in \mathbb { N } ^ { * } )$ sont deux à deux disjoints, alors 

$$
m _ {*} \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) \geqslant \sum_ {n = 1} ^ {+ \infty} m _ {*} (\mathbf {A} _ {n}).
$$

(f) Si M est de mesure nulle, alors $m _ { * } ( { \bf A } \cup { \bf M } ) = m _ { * } ( { \bf A } )$ 

II.1.15. Prouver que $\mathbf A \subset \mathbf I$ , I étant un intervalle fermé borné, est mesurable si et seulement si 

$$
| \mathbf {I} | = m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {I} \setminus \mathbf {A}).
$$

II.1.16. Soit A et B deux ensembles donnés de mesure extérieure finie. Prouver que $m ^ { * } ( \mathbf { A } \cup \mathbf { B } ) = m ^ { * } ( \mathbf { A } ) + m ^ { * } ( \mathbf { B } )$ si et seulement s’il existe des ensembles mesurables ${ \bf A } _ { 1 }$ et $\mathbf { B } _ { 1 }$ tels que $\mathbf { A } \subset \mathbf { A } _ { 1 } , \mathbf { B } \subset \mathbf { B } _ { 1 }$ et $m ( { \bf A } _ { 1 } \cap { \bf B } _ { 1 } ) = 0$ 

II.1.17. Soit A et B deux ensembles de mesure extérieure finie. Prouver que si $m ^ { * } ( \mathbf { A } \cup \mathbf { B } ) = m ^ { * } ( \mathbf { A } ) + m ^ { * } ( \mathbf { B } )$ , alors $m _ { * } ( \mathbf { A } \cup \mathbf { B } ) = m _ { * } ( \mathbf { A } ) + m _ { * } ( \mathbf { B } )$ 

II.1.18. Démontrer que si $\left\{ \mathbf { A } _ { n } \right\}$ est une suite croissante d’ensembles mesurables, alors 

$$
m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = \lim _ {n \rightarrow + \infty} m (\mathbf {A} _ {n}).
$$

II.1.19. Démontrer que si $\left\{ \mathbf { A } _ { n } \right\}$ est une suite décroissante d’ensembles mesurables et si $m ( \mathbf { A } _ { k } )$ est finie pour au moins un $k ,$ , alors 

$$
m \left(\bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = \lim _ {n \to + \infty} m (\mathbf {A} _ {n}).
$$

Prouver aussi qu’on ne peut pas omettre l’hypothèse $m ( \mathbf { A } _ { k } ) < + \infty$ pour un certain k. 

II.1.20. On définit, pour une suite $\left\{ \mathbf { A } _ { n } \right\}$ de sous-ensembles de R, la limite supérieure et la limite inférieure de $\left\{ \mathbf { A } _ { n } \right\}$ en posant 

$$
\varlimsup_ {n \to + \infty} \mathbf {A} _ {n} = \bigcap_ {k = 1} ^ {+ \infty} \bigcup_ {n = k} ^ {+ \infty} \mathbf {A} _ {n} \quad \text { et } \quad \varliminf_ {n \to + \infty} \mathbf {A} _ {n} = \bigcup_ {k = 1} ^ {+ \infty} \bigcap_ {n = k} ^ {+ \infty} \mathbf {A} _ {n}.
$$

(a) Montrer que si ${ \bf A } _ { n }$ est mesurable pour tout $n \in \mathbb { N } ^ { * }$ , alors 

$$
m \left(\varliminf_ {n \to + \infty} \mathbf {A} _ {n}\right) \leqslant \varliminf_ {n \to + \infty} m (\mathbf {A} _ {n}).
$$

(b) Montrer que si, de plus, $m ( \mathbf { A } _ { n } \cup \mathbf { A } _ { n + 1 } \cup \dots ) < + \infty$ pour au moins un $n ,$ alors 

$$
m \left(\varlimsup_ {n \rightarrow + \infty} \mathbf {A} _ {n}\right) \geqslant \varlimsup_ {n \rightarrow + \infty} m (\mathbf {A} _ {n}).
$$

II.1.21. $\mathrm { O n }$ dit que la suite $\left\{ \mathbf { A } _ { n } \right\}$ de sous-ensembles de $\mathbb { R }$ converge si $\varlimsup _ { n  + \infty } \mathbf { A } _ { n } = \varliminf _ { n  + \infty } \mathbf { A } _ { n }$ et on note la limite commune $\operatorname* { l i m } _ { n \to + \infty } \mathbf { A } _ { n }$ 

(a) Prouver qu’une suite monotone d’ensembles converge. 

(b) Prouver que si une suite d’ensembles mesurables $\left\{ \mathbf { A } _ { n } \right\}$ telle que $\mathbf { A } _ { n } \subset \mathbf { B }$ et $m ^ { * } ( \mathbf { B } ) < + \infty$ converge, alors 

$$
m \left(\lim _ {n \rightarrow + \infty} \mathbf {A} _ {n}\right) = \lim _ {n \rightarrow + \infty} m (\mathbf {A} _ {n}).
$$

II.1.22. Prouver que la mesure de Lebesgue de l’ensemble défini en I.7.12 est égale à $1 - \alpha$ 

II.1.23. Soit A l’ensemble des points de [0 , 1] tels que $x \in \mathbf { A }$ si et seulement si l’écriture décimale de x ne nécessite pas l’utilisation du chifre 7. Montrer que A est de mesure de Lebesgue nulle. 

II.1.24. Soit $\mathbf { B } \subset \mathbb { R }$ l’ensemble des nombres dont l’écriture décimale ne nécessite pas l’utilisation du chifre 7 après la virgule. Montrer que B est de mesure de Lebesgue nulle. 

II.1.25. Soit A l’ensemble des points de [0 , 1] qui admettent une écriture binaire avec des 0 à chaque position paire. Montrer que A est un ensemble nulle part dense<sup>(1)</sup> de mesure de Lebesgue nulle. 

II.1.26. Trouver la mesure de Lebesgue de l’ensemble des points de [0 , 1] qui admettent une écriture décimale contenant tous les chifres 1, 2, . . . , 9. 

II.1.27. Quelle est la mesure de Lebesgue de l’ensemble des points de [0 , 1] qui admettent une écriture décimale $0 , d _ { 1 } d _ { 2 } d _ { 3 } \ldots$ . telle qu’aucune suite $d _ { 3 k + 1 } \ d _ { 3 k + 2 }$ $d _ { 3 k + 3 }$ ne soit formée de trois 2 consécutifs ? 

II.1.28. Soit A l’union des intervalles centrés aux points de l’ensemble de Cantor et de longueur 0,1. Trouver la mesure de Lebesgue de A. 

II.1.29. Prouver que si A est un ensemble borné et mesurable de mesure $m ( \mathbf { A } ) = p > 0$ , il existe alors un ensemble mesurable $\mathbf { B } \subset \mathbf { A }$ de mesure q pour tout $q \in ] 0 , p [$ 

II.1.30. Prouver que si $0 < m ( \mathbf { A } ) \leqslant + \infty$ , il existe alors un ensemble mesurable B  A de mesure q pour tout q strictement positif tel que $q < m ( \mathbf { A } )$ 

II.1.31. Montrer que si $0 < m ( \mathbf { A } ) \leqslant + \infty$ , il existe alors un ensemble parfait<sup>(2)</sup> $\mathbf { B } \subset \mathbf { A }$ de mesure q pour tout q strictement positif tel que $q < m ( \mathbf { A } )$ 

II.1.32. Démontrer que tout ensemble A de mesure de Lebesgue strictement positive a la puissance du continu. 

II.1.33. Prouver que tout ensemble fermé et non vide $\textbf { A } \subset \mathbb { R }$ de mesure de Lebesgue nulle est nulle part dense. 

II.1.34. Soit $\mathbf { A } \subset \mathbb { R }$ un ensemble nulle part dense de mesure de Lebesgue nulle. Son adhérence doit-elle être de mesure de Lebesgue nulle ? 

II.1.35. Prouver que si $\mathbf { A } \subset [ a , b ]$ et $m ( \mathbf { A } ) > 0$ , il existe x et y dans A tels que $| x - y |$ soit irrationnel. 

II.1.36. Existe-t-il une collection dénombrable de sous-ensembles de $[ 0 , 1 ]$ , nulle part denses et parfaits, dont l’union soit de mesure de Lebesgue égale à 1 ? 

II.1.37. Existe-t-il un sous-ensemble de $[ 0 , 1 ]$ nulle part dense et parfait de mesure de Lebesgue égale à 1 ? 

II.1.38. Donner un exemple d’ensemble mesurable $\mathbf { A } \subset \mathbb { R }$ ayant la propriété suivante : pour tout intervalle $] \alpha , \beta [$ 

$$
m \big (\mathbf {A} \cap ] \alpha , \beta [ \big) > 0 \quad \text { et } \quad m \big ((\mathbb {R} \setminus \mathbf {A}) \cap ] \alpha , \beta [ \big) > 0.
$$

II.1.39. Soit $\mathbf { A } \subset \mathbb { R }$ un ensemble mesurable vérifiant la propriété : pour tout $\delta > 0 , m \big ( { \bf A } \cap \big ] - \delta , \delta [ { \bf \alpha } ] > 0$ et $0 \in { \mathbf { A } }$ . Montrer qu’il existe un ensemble parfait $\mathbf { B } \subset \mathbf { A }$ tel que m $\left( \mathbf { B } \cap \right] - \delta , \delta [ { \mathbf \xi } ) > 0$ pour tout $\delta > 0$ 

II.1.40. Un ensemble mesurable $\mathbf { A } \subset \mathbb { R }$ est dit de densité d en x si la limite 

$$
\lim _ {h \to 0 ^ {+}} \frac {m (\mathbf {A} \cap [ x - h , x + h ])}{2 h}
$$

existe et est égale à d. Si $d = 1$ , x est appelé un point de densité de A et si $d = 0 .$ x est appelé un point de dispersion de A. Déterminer les points de densité et les points de dispersion de $\mathbf { A } = ] - 1 , 0 [ \cup ] 0 , 1 [ \cup \{ 2 \}$ 

II.1.41. Étant donné $\alpha \in ] 0 , 1 [ .$ construire un ensemble A dont la densité en $x _ { 0 } \in \mathbb { R }$ est égale α. 

II.1.42. Soit A un ensemble mesurable tel que $0 \in { \mathbf { A } }$ soit un point de densité de A. Prouver qu’il existe un ensemble parfait $\mathbf { B } \subset \mathbf { A }$ tel que 0 soit un point de densité de B. 

II.1.43. Si x et y appartiennent à [0 , 1[, on définit la somme $x + y$ (mod 1) comme étant $x + y$ si $x + y < 1$ et $x + y - 1$ si $x + y \geqslant 1$ . Pour $\mathbf { A } \subset [ 0 , 1 [$ et $a \in [ 0 , 1 [$ , on définit le translaté modulo 1 de A comme étant l’ensemble 

$$
\mathbf {A} + a (\mathrm{mod} 1) = \{x + a (\mathrm{mod} 1): x \in \mathbf {A} \}.
$$

Montrer que $m ^ { * } ( \mathbf { A } ) = m ^ { * } \left( \mathbf { A } + a \left( { \mathrm { m o d } } 1 \right) \right)$ 

II.1.44. Prouver que si $\mathbf { A } \subset [ 0 , 1 [ { \mathrm { ~ e t ~ } } a \in [ 0 , 1 [$ , alors l’ensemble $\mathbf { A } + a \left( { \mathrm { m o d } } 1 \right)$ est mesurable si et seulement si A est mesurable et 

$$
m (\mathbf {A}) = m \left(\mathbf {A} + a \left(\mathrm{mod} 1\right)\right).
$$

II.1.45. On dit que x et y sont équivalents et on note $x \sim y$ si et seulement si $x - y$ est rationnel. Cette relation d’équivalence divise [0 , 1[ en une famille non dé- nombrable de classes d’équivalence disjointes. D’après l’axiome du choix, il existe un ensemble V contenant exactement un élément de chaque classe d’équivalence. On appelle un tel ensemble un ensemble de Vitali. Prouver qu’un ensemble de Vitali n’est pas mesurable. 

II.1.46. Montrer que si A est un sous-ensemble mesurable d’un ensemble de Vitali V, alors $m ( \mathbf { A } ) = 0$ 

II.1.47. Montrer sur un exemple que la réciproque du résultat énoncé en II.1.17 est fausse. Autrement dit, il existe des ensembles A et B tels que 

$$
m _ {*} (\mathbf {A} \cup \mathbf {B}) = m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {B}) \quad \text { et } \quad m ^ {*} (\mathbf {A} \cup \mathbf {B}) <   m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}).
$$

II.1.48. Prouver que tout ensemble de mesure extérieure strictement positive contient un sous-ensemble non mesurable. 

II.1.49. Donner un exemple de suite $\left\{ \mathbf { A } _ { n } \right\}$ d’ensembles deux à deux disjoints telle que 

$$
m ^ {*} \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) <   \sum_ {n = 1} ^ {+ \infty} m ^ {*} (\mathbf {A} _ {n}).
$$

II.1.50. Donner un exemple de suite décroissante $\left\{ \mathbf { A } _ { n } \right\}$ d’ensembles telle que $m ^ { * } ( \mathbf { A } _ { 1 } ) < + \infty$ et 

$$
m ^ {*} \left(\bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) <   \lim _ {n \rightarrow + \infty} m ^ {*} (\mathbf {A} _ {n}).
$$
II.1.51. Prouver que si A est un ensemble mesurable de mesure strictement positive, il existe alors $\delta > 0$ tel que $\mathbf { A } \cap \left( \mathbf { A } + x \right)$ soit non vide dès que $| x | < \delta$ 

II.1.52. Soit $\mathbf { V } _ { k } \ \left( k \in \mathbb { N } \right)$ les ensembles définis dans la solution de II.1.45. Prouver qu’aucun des ensembles $\mathbf { A } _ { n } = \bigcup _ { k = 0 } ^ { n } \mathbf { V } _ { k }$ n’est mesurable. 

II.1.53. Soit $\mathbf { A } \subset \mathbb { R }$ un ensemble mesurable pour lequel il existe c strictement positif tel que $m ( \mathbf { A } \cap \mathbf { I } ) \geqslant c | \mathbf { I } |$ pour tout intervalle I. Prouver que le complémentaire de A est de mesure nulle. 

II.1.54. Montrer qu’il existe un ensemble $\textbf { A } \subset \mathbb { R }$ tel que chaque ensemble Lebesgue-mesurable inclus dans A ou dans $\mathbf { A } ^ { c }$ est de mesure de Lebesgue nulle. 

II.1.55. Démontrer le critère de Lebesgue d’intégrabilité au sens de Riemann. Une fonction bornée sur un intervalle fermé et borné est Riemann-intégrable si et seulement si l’ensemble des discontinuités de f est de mesure de Lebesgue nulle. 

II.1.56. Soit $f \colon [ a , b ] \longrightarrow \mathbb { R } .$ , on note D l’ensemble des discontinuités de f et L l’ensemble des points où f admet une limite à gauche. Prouver que $\mathbf { D } \cap \mathbf { L }$ est dénombrable. En déduire le critère intégrabilité au sens de Riemann suivant : une fonction bornée sur $[ a , b ]$ est Riemann-intégrable si et seulement si l’ensemble $[ a , b ] \backslash \mathbf { L }$ est de mesure de Lebesgue nulle. 

II.1.57. Soit $f \colon [ 0 , 1 ] \longrightarrow \mathbb { R }$ une fonction continue telle que $f ( 0 ) = f ( 1 ) = 0$ Montrer que la mesure de Lebesgue de 

$$
\mathbf {A} = \{h \in [ 0, 1 ]: f (x + h) = f (x) \text {   pour   un   certain   } x \in [ 0, 1 ] \}
$$

est au moins égale à $\begin{array} { l } { { \frac { 1 } { 2 } } } \end{array}$ 

## II.2. Fonctions mesurables au sens de Lebesgue

Une fonction $f \colon { \bf A } \quad \longrightarrow \quad \overline { { \mathbb { R } } }$ définie sur un ensemble mesurable $\mathbf { A } \subset \mathbb { R }$ est dite Lebesgue-mesurable (ou mesurable) sur A si $f ^ { - 1 } \left( \left| c , + \infty \right| \right) = \left\{ x \in \mathbf { A } : f ( x ) > c \right\}$ est un sous-ensemble Lebesgue-mesurable de A pour tout réel c. On a : 

Les énoncés suivants sont équivalents : 

(i) f est Lebesgue-mesurable sur A. 

(ii) $f ^ { - 1 } \left( [ c , + \infty ] \right) \ = \ \left\{ x \in \mathbf { A } : f ( x ) \geqslant c \right\}$ est un sous-ensemble Lebesguemesurable de A pour tout réel c. 

(iii) $f ^ { - 1 } \left( [ - \infty , c [ ) \ = \ \{ x \in \mathbf { A } : f ( x ) < c \} \right.$ est un sous-ensemble Lebesguemesurable de A pour tout réel c. 

(iv) $f ^ { - 1 } \left( [ - \infty , c ] \right) \ = \ \left\{ x \in \mathbf { A } : f ( x ) \leqslant c \right\}$ est un sous-ensemble Lebesguemesurable de A pour tout réel c. 

On utilisera aussi les théorèmes suivants : 

Soit f et g deux fonctions mesurables à valeurs réelles définies sur A, soit F une fonction à valeurs réelles continue sur $\mathbb { R } ^ { 2 }$ . Pour $x \in \mathbf { A }$ on pose $h ( x ) = F ( f ( x ) , g ( x ) )$ . La fonction h est alors mesurable sur A. En particulier, $f + g$ et fg sont mesurables. 

Soit $\left\{ f _ { n } \right\}$ une suite de fonctions mesurables sur A. Alors 

$$
h _ {1} (x) = \sup \left\{f _ {n} (x): n \in \mathbb {N} \right\} \quad \mathrm{et} \quad h _ {2} (x) = \varlimsup_ {n \to + \infty} f _ {n} (x)
$$

sont aussi mesurables sur A. En particulier, si f et g sont mesurables sur A, il en est de même de max $\{ f , g \}$ et min $\{ f , g \}$ 

Une propriété est dite vérifiée presque partout (en abrégé p.p.) sur un ensemble mesurable si l’ensemble des points où elle n’est pas vérifiée est de mesure nulle. En particulier, on dit que $f = g { \mathrm { ~ p . p ~ } }$ . si f et g sont définies sur le même ensemble A et m $( \{ x \in \mathbf { A } : f ( x ) \neq g ( x ) \} ) = 0$ 

Supposons que $\mathbf { A } = \bigcup _ { i = 1 } ^ { n } \mathbf { A } _ { i } .$ où les ensembles $\mathbf { A } _ { i }$ sont mesurables et deux à deux disjoints. Une fonction $\varphi$ définie sur A par 

$$
\varphi (x) = \sum_ {i = 1} ^ {n} c _ {i} \chi_ {\mathbf {A} _ {i}} (x),
$$

où $c _ { 1 } , c _ { 2 } , \ldots , c _ { n }$ sont des réels, est appelée une fonction simple. 

Le théorème suivant est appelé le théorème d’approximation des fonctions mesurables. 

Pour toute fonction mesurable f définie sur un ensemble mesurable A, il existe une suite $\left\{ \varphi _ { n } \right\}$ de fonctions simples qui converge simplement vers f. Dans le cas où f est positive, on peut construire la suite $\left\{ \varphi _ { n } \right\}$ de sorte qu’elle soit croissante. Dans le cas où f est bornée sur $\mathbf { A } ,$ on peut choisir la suite $\left\{ \varphi _ { n } \right\}$ de sorte que la convergence soit uniforme sur A. 

II.2.1. Montrer que si f est mesurable, il en est de même de $| f |$ . La mesurabilité de $| f |$ implique-t-elle celle de $f \ ?$ 

II.2.2. Donner des exemples de fonctions f et g non mesurables telles que 

(a) $f + g$ soit mesurable, 

(b) $f g$ soit mesurable. 

II.2.3. Soit f une fonction à valeurs réelles définie sur R. Prouver que la mesurabilité de l’ensemble $\{ x : f ( x ) = c \}$ pour tout réel $c \mathrm { n } \mathrm { \ ' } \mathrm { e s t }$ pas sufisante pour que $f$ soit mesurable. 

II.2.4. Soit C un sous-ensemble dense de R. Prouver qu’une fonction f définie sur un ensemble mesurable A est mesurable si et seulement si $\{ x \in \mathbf { A } : f ( x ) \geqslant c \}$ est mesurable pour tout $c \in \mathbf { C }$ 

II.2.5. Prouver qu’une fonction f à valeurs réelles définie sur un ensemble mesurable A est mesurable si et seulement si $f ^ { - 1 } ( \mathbf { G } )$ est mesurable pour tout ouvert ${ \mathbf G } \subset \mathbb { R }$ 

II.2.6. Prouver que si une fonction à valeurs réelles définie sur R est mesurable, alors $f ^ { - 1 } ( { \mathbf B } )$ est mesurable pour tout borélien $\mathbf { B } \subset \mathbb { R }$ 

II.2.7. Prouver qu’une fonction continue à valeurs réelles définie sur un ensemble mesurable est mesurable. 

II.2.8. Soit f et g des fonctions définies sur un ensemble mesurable A à valeurs dans R. Prouver que si f est une fonction mesurable et si $f = g _ { \mathrm { \scriptsize ~ p . p . } }$ ., alors g est mesurable. 

II.2.9. Montrer que toute fonction Riemann-intégrable définie sur $[ a , b ]$ est mesurable sur $[ a , b ]$ 

II.2.10. Montrer que toute fonction à variation bornée sur $[ a , b ]$ est mesurable. 

II.2.11. On définit la fonction de Cantor $\varphi \colon [ 0 , 1 ] \longrightarrow [ 0 , 1 ]$ comme suit : si x est un élément de l’ensemble de Cantor C et $x = \sum _ { n = 1 } ^ { + \infty } { \frac { a _ { n } } { 3 ^ { n } } }$ , avec $a _ { n } = 0 \mathrm { ~ o u ~ } a _ { n } = 2$ on pose 

$$
\varphi (x) = \varphi \left(\sum_ {n = 1} ^ {+ \infty} \frac {a _ {n}}{3 ^ {n}}\right) = \sum_ {n = 1} ^ {+ \infty} \frac {1}{2 ^ {n}} \cdot \frac {a _ {n}}{2},
$$

autrement dit, si $a _ { n }$ est le n-ième chifre de l’écriture ternaire de x, alors le n-ième chifre de l’écriture binaire de $\varphi ( x )$ est $\frac { a _ { n } } { 2 }$ . On prolonge $\varphi \ \mathrm { ~ \dot { ~ a ~ } ~ } [ 0 \ , 1 ]$ en posant 

$$
\varphi (x) = \sup \left\{\varphi (y): y \in \mathbf {C}, y <   x \right\}.
$$

Prouver que l’image de l’ensemble de Cantor C par $\varphi$ est [0 , 1]. Prouver aussi que $\varphi$ est croissante et continue sur $[ 0 , 1 ]$ et $\varphi ^ { \prime } ( x ) = 0 \ \mathrm { p . p }$ . sur $[ 0 , 1 ]$ 

II.2.12. Démontrer que si $f$ est une application continue et bijective de R sur R, alors l’image par f de tout borélien est un borélien. 

II.2.13. Donner un exemple pour chacun des cas suivants : 

(a) une fonction mesurable f et un ensemble mesurable A tels que $f ( \mathbf { A } )$ ne soit pas mesurable ; 

(b) une fonction mesurable g et un ensemble mesurable B tels que $g ^ { - 1 } ( \mathbf { B } )$ ne soit pas mesurable. 

II.2.14. Donner un exemple d’ensemble mesurable qui ne soit pas borélien. 

II.2.15. Soit f une fonction continue sur [a , b $[ a , b ]$ . Montrer que f vérifie la condition 

$$
\mathbf {E} \subset [ a, b ] \quad \text { et } \quad m (\mathbf {E}) = 0 \quad \text { implique } \quad m (f (\mathbf {E})) = 0
$$

si et seulement $\mathrm { s i }$ , pour tout ensemble mesurable $\mathbf { A } \subset [ a , b ]$ , son image $f ( \mathbf { A } )$ est mesurable. 

II.2.16. Soit g une fonction à valeurs réelles définie et mesurable sur A et $f$ une fonction continue sur $g ( \mathbf { A } )$ . Prouver que $f \circ g$ est mesurable. 

II.2.17. Soit g une fonction continue sur $[ a , b ]$ et h une fonction à valeurs réelles mesurable sur $g \left( \left[ a , b \right] \right)$ . La composée h g est-elle mesurable ? 

II.2.18. Soit g une fonction à valeurs réelles mesurable sur A et f une fonction définie sur R telle que, pour tout ensemble ouvert G, son image réciproque $f ^ { - 1 } ( \mathbf { G } )$ est un borélien. Prouver que $f \circ g$ est mesurable. 

II.2.19. Donner un exemple de fonction mesurable dont la fonction réciproque n’est pas mesurable. 

II.2.20. Soit f une fonction dérivable sur $[ a , b ]$ . Démontrer que $f ^ { \prime }$ est mesurable sur $[ a , b ]$ 

II.2.21. Soit $\mathbf { A } \subset \mathbb { R }$ un ensemble mesurable de mesure finie et f une fonction mesurable sur A à valeurs finies presque partout. Étant donné $\varepsilon > 0$ , il existe alors un ensemble mesurable $\mathbf { B } \subset \mathbf { A }$ tel que m $\iota ( \mathbf { A } \setminus \mathbf { B } ) < \varepsilon$ et la restriction de f à B est bornée. 

II.2.22. Démontrer le théorème d’Egorov. Soit $\mathbf { A } \subset \mathbb { R }$ un ensemble mesurable de mesure finie. Si $\{ f _ { n } \}$ est une suite de fonctions mesurables qui converge vers une fonction à valeurs réelles f presque partout sur A, étant donné $\varepsilon > 0$ , il existe alors un sous-ensemble mesurable B de A tel que $m ( \mathbf { A } \backslash \mathbf { B } ) < \varepsilon$ et la suite $\{ f _ { n } \}$ converge uniformément vers f sur B. 

II.2.23. Montrer sur un exemple que l’hypothèse $m ( \mathbf { A } ) < + \infty$ est essentielle dans le théorème d’Egorov. 

II.2.24. On suppose que A est mesurable et que $\{ f _ { n } \}$ est une suite de fonctions mesurables convergente vers $f$ presque partout sur A. Montrer qu’il existe un ensemble $\mathbf { B } \subset \mathbf { A }$ tel que $\mathbf { B } = \bigcup _ { i = 1 } ^ { + \infty } \mathbf { B } _ { i } , m ( \mathbf { A } \setminus \mathbf { B } ) = 0$ et la suite $\left\{ f _ { n } \right\}$ converge uniformément vers f sur chaque $\mathbf { B } _ { i }$ . 

II.2.25. Soit $\left\{ \mathbf { V } _ { n } \right\}$ la suite d’ensembles définie dans la solution de II.1.45 et soit $\left\{ f _ { n } \right\}$ la suite de fonctions définies sur [0 , 1[ par $f _ { n } = \boldsymbol { \chi } _ { + \infty } \mathrm { \Sigma } _ { \bigcup \ i = n } \mathbf { v } _ { i }$ . Démontrer que 

$f _ { n }$ tend vers 0 sur $[ 0 , 1 [$ mais que l’assertion du théorème d’Egorov (voir II.2.22) n’est pas vérifiée, autrement dit qu’il existe $\varepsilon > 0$ tel que la convergence n’est uniforme sur aucun sous-ensemble mesurable B de $[ 0 , 1 [$ vérifiant m $( [ 0 , 1 [ \backslash \mathbf { B } ) < \varepsilon$ 

II.2.26. Construire une suite $\{ f _ { n } \}$ de fonctions mesurables sur $[ 0 , 1 ]$ telle que la suite converge partout sur [0 , 1] et telle que, pour tout ensemble $\mathbf { B } \subset [ 0 , 1 ]$ de mesure 1, la convergence ne soit pas uniforme sur B. 

II.2.27. Démontrer le théorème de Lusin suivant. Pour qu’une fonction à valeurs réelles $f$ définie sur un ensemble mesurable A soit mesurable, il faut et il sufit que, pour tout $\varepsilon > 0$ , il existe un ensemble fermé $\mathbf { F } \subset \mathbf { A }$ tel que $m ( \mathbf { A } \backslash \mathbf { F } ) < \varepsilon$ et la restriction de f à F soit continue. 

II.2.28. En utilisant le résultat de II.1.38, construire une fonction $f$ mesurable sur R telle que $f$ soit discontinue en tout point de $\mathbb { R } \backslash \mathbf { E }$ pour tout ensemble E de mesure nulle. 

II.2.29. Soit $f \colon [ 0 , a ] \longrightarrow \mathbb { R }$ une fonction mesurable. Prouver qu’il existe une fonction g décroissante sur $[ 0 , a ]$ telle que, pour tout réel $y .$ 

$$
m \left(\{x \in [ 0, a ]: f (x) > y \}\right) = m \left(\{x \in [ 0, a ]: g (x) > y \}\right).
$$

II.2.30. Soit $\left\{ f _ { n } \right\}$ une suite de fonctions à valeurs réelles mesurables sur A. On dit que $\left\{ f _ { n } \right\}$ converge en mesure vers une fonction mesurable $f$ si, pour tout $\varepsilon > 0$ lim m $( \{ x \in \mathbf { A } : | f _ { n } ( x ) - f ( x ) | > \varepsilon \} ) = 0$ . Prouver que si une suite $\{ f _ { n } \}$ n + converge en mesure vers $f$ et si $\{ f _ { n } \}$ converge en mesure vers $g _ { ; }$ , alors $f = g { \mathrm { ~ p . p ~ } }$ sur A. 

II.2.31. Démontrer le théorème de Lebesgue suivant. Si $m ( \mathbf { A } ) < + \infty$ et $\{ f _ { n } \}$ converge vers $f _ { \mathrm { ~ p . p ~ } }$ . sur A, alors $\{ f _ { n } \}$ converge en mesure vers $f$ 

II.2.32. Montrer sur un exemple que l’hypothèse $m ( \mathbf { A } ) < + \infty$ est essentielle dans le théorème de Lebesgue énoncé précédemment. 

II.2.33. Donner un exemple d’une suite de fonctions mesurables sur l’intervalle $[ 0 , 1 ]$ convergente en mesure sur $[ 0 , 1 ]$ mais qui ne converge en aucun point de cet intervalle. 

II.2.34. Soit $\left\{ f _ { n } \right\}$ la suite de fonctions définie dans la solution du problème précédent. Donner une sous-suite de cette suite qui converge vers la fonction nulle p.p. sur [0 , 1]. 

II.2.35. Démontrer le théorème de Riesz suivant. Toute suite $\left\{ f _ { n } \right\}$ convergente en mesure vers f sur A contient une sous-suite convergente vers f p.p. sur A. 

II.2.36. Soit $\left\{ f _ { n } \right\}$ une suite croissante de fonctions définies sur $] a , b [$ . Prouver que si la suite converge en mesure vers $f ,$ , alors $\operatorname* { l i m } _ { n  + \infty } f _ { n } ( x ) = f ( x )$ en tout point x où f est continue. 

II.2.37. Démontrer le théorème de Fréchet suivant. Si f est une fonction mesurable à valeurs réelles définie sur A, il existe alors un $\mathcal { F } _ { \sigma } \mathrm { - e n s e m b l e }$ H tel que $m ( \mathbf { A } \setminus \mathbf { H } ) = 0$ et la restriction de f à H appartient à la première classe de Baire (f est la limite simple d’une suite de fonctions continues sur H). 

II.2.38. Démontrer le théorème de Vitali suivant. Si f est une fonction mesurable à valeurs réelles définie sur A, il existe alors une fonction g appartenant à la seconde classe de Baire (g est la limite simple d’une suite de fonctions appartenant à la première classe de Baire sur A) telle que $f = g { \mathrm { ~ p . p ~ } }$ 

## II.3. Intégrale de Lebesgue

L’intégrale de Lebesgue d’une fonction simple $\varphi ( x ) = \sum _ { i = 1 } ^ { n } c _ { i } \chi _ { \mathbf { A } _ { i } } ( x )$ sur A, où $\mathbf { A } = \bigcup _ { i = 1 } ^ { n } \mathbf { A } _ { i }$ et les $\mathbf { A } _ { i }$ sont des ensembles deux à deux disjoints et mesurables, est définie par 

$$
\int_ {\mathbf {A}} \varphi d m = \sum_ {i = 1} ^ {n} c _ {i} m (\mathbf {A} _ {i}).
$$

Si f est mesurable et positive sur A, on définit 

$$
\int_ {\mathbf {A}} f d m = \sup \int_ {\mathbf {A}} \varphi d m,
$$

où la borne supérieure est prise sur toutes les fonctions simples $\varphi$ pour lesquelles $0 \leqslant \varphi \leqslant f$ . La fonction f est dite intégrable (ou sommable) au sens de Lebesgue sur A si son intégrale sur A est finie. Si f est mesurable sur A, on définit 

$$
\int_ {\mathbf {A}} f d m = \int_ {\mathbf {A}} f ^ {+} d m - \int_ {\mathbf {A}} f ^ {-} d m,
$$

<sup>o</sup> si $f ^ { + } = \operatorname* { m a x } { \{ f , 0 \} }$ et $f ^ { - } = - \operatorname* { m i n } { \{ f , 0 \} }$ . On dit que f est intégrable sur A $f ^ { + }$ et $f ^ { - }$ le sont. 

Soit $p \in \mathbb { R } _ { + } ^ { * }$ . Une fonction mesurable f définie sur A appartient à l’espace $L ^ { p } ( \mathbf { A } )$ si $\textstyle \int _ { \mathbf { A } } | f | ^ { p } d m < + \infty$ . On écrit dans ce cas $\begin{array} { r } { \| f \| _ { p } = \left( \int _ { \mathbf { A } } | f | ^ { p } d m \right) ^ { 1 / p } } \end{array}$ . Dans le cas où $\mathbf { A } = \left[ a , b \right]$ , on écrit $f \in L ^ { p } [ a , b ]$ 

Une fonction mesurable f définie sur A est dite essentiellement bornée si $m \big ( \{ x \in \mathbf { A } : | f ( x ) | > r \} \big ) = 0$ pour un certain réel r. Dans ce cas, on définit la  borne supérieure essentielle de f par 

$$
\left\| f \right\| _ {\infty} = \inf \left\{r: m \left(\left\{x \in \mathbf {A}: | f (x) | > r \right\}\right) = 0 \right\}.
$$

L’ensemble $\mathbf { E } = \{ x \in \mathbf { A } : | f ( x ) | > \left\| f \right\| _ { \infty } \}$ est de mesure nulle et $| f ( x ) | \leqslant \| f \| _ { \infty }$ en dehors de E. Donc $| f ( x ) | \leqslant \left\| f \right\| _ { \infty } \mathrm { p . p }$ . sur A. 

On utilisera les théorèmes suivants : 

(Théorème de convergence monotone de Lebesgue) Soit $\{ f _ { n } \}$ une suite croissante de fonctions positives mesurables sur A. Si $f ( x ) = \operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x ) , x \in \mathbf { A }$ , alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} f d m.
$$

(Lemme de Fatou) Soit $\{ f _ { n } \}$ une suite de fonctions positives mesurables sur A. On a 

$$
\int_ {\mathbf {A}} \varliminf_ {n \to + \infty} f _ {n} d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m.
$$

(Théorème de convergence dominée de Lebesgue) Soit $\left\{ f _ { n } \right\}$ une suite de fonctions mesurables sur A et $f ( x ) = \operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x ) , x \in \mathbf { A }$ . S’il existe une fonction g intégrable sur A telle que $| f _ { n } ( x ) | \leqslant g ( x )$ pour tout n et pour tout $x \in \mathbf { A }$ , alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} f d m.
$$

Si f est Riemann-intégrable sur $[ a , b ]$ alors f est Lebesgueintégrable et 

$$
\int_ {a} ^ {b} f (x) d x = \int_ {[ a, b ]} f d m.
$$

II.3.1. Trouver l’intégrale de Lebesgue de la fonction définie par 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} & \text { si } x \in [ 0, 1 ] \setminus \mathbb {Q}, \\ 1 & \text { si } x \in [ 0, 1 ] \cap \mathbb {Q}. \end{array} \right.
$$

Cette fonction est-elle Riemann-intégrable sur $[ 0 , 1 ] ?$ 

II.3.2. Soit f la fonction définie sur $[ 0 , 1 ]$ comme suit : $f ( x ) = 0$ si x est un élément de l’ensemble de Cantor C et $f ( x ) = n$ sur chacun des intervalles enlevés de longueur $\textstyle { \frac { 1 } { 3 ^ { n } } }$ (voir, par exemple, la solution de I.3.1 (vol. II) pour la définition de C). Déterminer $\int _ { [ 0 , 1 ] } f d m$ 

II.3.3. Soit C l’ensemble de Cantor. Déterminer $\int _ { [ 0 , 1 ] } f d m$ , où 

$$
f (x) = \left\{ \begin{array}{l l} \sin (\pi x) & \text { si } x \in \left[ 0, \frac {1}{2} \right] \setminus \mathbf {C}, \\ \cos (\pi x) & \text { si } x \in \left[ \frac {1}{2}, 1 \right] \setminus \mathbf {C}, \\ x ^ {2} & \text { si } x \in \mathbf {C}. \end{array} \right.
$$

II.3.4. Prouver que si f est Lebesgue-intégrable sur A, étant donné $\varepsilon > 0$ 2 il existe alors $\delta > 0$ tel que $\textstyle \int _ { \mathbf { B } } | f | d m < \varepsilon$ pour tout $\textbf { B } \subset \textbf { A }$ et $m ( { \bf B } ) < \delta \mathrm { \bf { \Psi } }$ dit autrement, l’intégrale de Lebesgue est absolument continue par rapport à la mesure de Lebesgue. 

II.3.5. Montrer que si f est Lebesgue-intégrable sur A et si 

$$
\mathbf {A} _ {n} = \left\{x \in \mathbf {A}: | f (x) | \geqslant n \right\},
$$

alors $\operatorname* { l i m } _ { n  + \infty } n \cdot m ( \mathbf { A } _ { n } ) = 0 .$ 

II.3.6. Montrer que si $f \geqslant 0$ sur un ensemble A de mesure strictement positive et $\textstyle \int _ { \mathbf { A } } f d m = 0$ , alors $f = 0 \ \mathrm { p . p }$ . sur A. 

II.3.7. Prouver que si $\textstyle \int _ { \mathbf { B } } f d m = 0$ pour tout B, sous-ensemble mesurable de A tel que $m ( \mathbf { A } ) > 0$ , alors $f = 0 \ \mathrm { p . p }$ . sur A. 

II.3.8. Prouver que si f est Lebesgue-intégrable sur A et 

$$
\left| \int_ {\mathbf {A}} f d m \right| = \int_ {\mathbf {A}} | f | d m,
$$

alors soit $f \geqslant 0 \mathrm { \ p . p }$ . sur A, soit $f \leqslant 0 \ \mathrm { p . p }$ . sur A. 

II.3.9. Prouver que si $\left\{ f _ { n } \right\}$ est une suite de fonctions positives et mesurables sur A telle que $\operatorname* { l i m } _ { n  + \infty } \int _ { \mathbf { A } } f _ { n } d m = 0$ , alors $\{ f _ { n } \}$ converge vers 0 en mesure. Montrer sur un exemple qu’on ne peut pas remplacer la convergence en mesure par la convergence p.p. 

II.3.10. Pour une suite $\left\{ f _ { n } \right\}$ de fonctions mesurables sur un ensemble A de mesure finie, prouver que 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} \frac {| f _ {n} |}{1 + | f _ {n} |} = 0
$$

si et seulement si $\left\{ f _ { n } \right\}$ converge vers 0 en mesure. Montrer sur un exemple qu’on ne peut pas omettre l’hypothèse $m ( \mathbf { A } ) < + \infty$ 

II.3.11. Soit f une fonction positive et mesurable sur un ensemble A de mesure finie. Prouver que f est Lebesgue-intégrable sur A si et seulement si la série $\sum _ { k = 0 } ^ { + \infty } k m ( { \bf A } _ { k } )$ , où $\mathbf { A } _ { k } = \{ x \in \mathbf { A } : k \leqslant f ( x ) < k + 1 \}$ , converge. 

II.3.12. Soit f une fonction positive et mesurable sur un ensemble A de mesure finie. Prouver que f est Lebesgue-intégrable sur A si et seulement si la série $\sum _ { k = 0 } ^ { + \infty } m ( { \bf B } _ { k } )$ , où $\mathbf { B } _ { k } = \{ x \in \mathbf { A } : f ( x ) \geqslant k \}$ , converge. 

II.3.13. Soit f une fonction positive et intégrable sur un ensemble A de mesure finie. Pour $\varepsilon > 0$ , on définit 

$$
S (\varepsilon) = \sum_ {n = 0} ^ {+ \infty} n \varepsilon m (\mathbf {A} _ {n}) \quad \text { où } \quad \mathbf {A} _ {n} = \left\{x \in \mathbf {A}: n \varepsilon \leqslant f (x) <   (n + 1) \varepsilon \right\}.
$$

Montrer que 

$$
\lim _ {\varepsilon \to 0} S (\varepsilon) = \int_ {\mathbf {A}} f d m.
$$

II.3.14. Soit $\left\{ f _ { n } \right\}$ est une suite de fonctions positives, convergente vers $f$ sur R, telle que $\operatorname* { l i m } _ { n \to + \infty } \int _ { \mathbb { R } } f _ { n }$ dm $\begin{array} { r } { { } = \int _ { \mathbb { R } } f } \end{array}$ dm $< + \infty$ . Montrer que, pour tout ensemble mesurable $\mathbf { A }$ , 

$$
\lim _ {n \rightarrow + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} f d m.
$$

II.3.15. Soit $\left\{ f _ { n } \right\}$ une suite de fonctions à valeurs réelles intégrables sur un ensemble A de mesure finie. Prouver que si la suite est uniformément convergente sur A, alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} \lim _ {n \to + \infty} f _ {n} d m.
$$

II.3.16. Soit $\{ f _ { n } \}$ est une suite de fonctions convergente vers $f$ sur A telle que $\textstyle \int _ { \mathbf { A } } | f _ { n } | ^ { p } d m < + \infty$ et $\int _ { \mathbf { A } } | f | ^ { p }$ dm $< + \infty$ pour $1 \leqslant p < + \infty$ . Prouver que 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} | f _ {n} | ^ {p} d m = \int_ {\mathbf {A}} | f | ^ {p} d m
$$

si et seulement si 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} | f _ {n} - f | ^ {p} d m = 0.
$$

II.3.17. Soit $\{ f _ { n } \}$ une suite de fonctions mesurables sur A telles que $| f _ { n } | \leqslant g$ 2 où g est une fonction intégrable sur A. Prouver que 

$$
\int_ {\mathbf {A}} \varliminf_ {n \to + \infty} f _ {n}   d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n}   d m \leqslant \varlimsup_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n}   d m \leqslant \int_ {\mathbf {A}} \varlimsup_ {n \to + \infty} f _ {n}   d m.
$$

II.3.18. On pose $f _ { n } ( x ) = n x ^ { n - 1 } - ( n + 1 ) x ^ { n } , x \in ] 0 , 1 [$ . Prouver que 

$$
\int_ {] 0, 1 [} \sum_ {n = 1} ^ {+ \infty} f _ {n} d m \neq \sum_ {n = 1} ^ {+ \infty} \int_ {] 0, 1 [} f _ {n} d m
$$

et $\sum _ { n = 1 } ^ { + \infty } \int _ { \left] 0 , 1 \right[ } \left. f _ { n } \right. d m = + \infty .$ 

II.3.19. Soit $\left\{ f _ { n } \right\}$ une suite de fonctions mesurables sur A telle que $\sum _ { n = 1 } ^ { + \infty } \int _ { \mathbf { A } } \left| f _ { n } \right| d m < + \infty$ . Prouver que $\sum _ { n = 1 } ^ { + \infty } f _ { n }$ est intégrable sur A et 

$$
\int_ {\mathbf {A}} \sum_ {n = 1} ^ {+ \infty} f _ {n} d m = \sum_ {n = 1} ^ {+ \infty} \int_ {\mathbf {A}} f _ {n} d m.
$$

II.3.20. Les fonctions $f _ { n } \ ( n \in \mathbb { N } ^ { * } )$ , intégrables sur A, sont équi-intégrables si, pour tout $\varepsilon > 0$ , il existe $\delta > 0$ tel que pour tout B, sous-ensemble mesurable de A, $\int _ { \mathbf { B } } \left| f _ { n } \right| < \varepsilon$ pour $n \in \mathbb { N } ^ { * }$ si $m ( { \bf B } ) < \delta$ . Prouver que si $\{ f _ { n } \}$ est une suite convergente de fonctions équi-intégrables sur un ensemble A de mesure finie, alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} \lim _ {n \to + \infty} f _ {n} d m.
$$

II.3.21. Démontrer la version suivante du théorème de convergence dominée de Lebesgue (voir théorème 3). Soit $\left\{ f _ { n } \right\}$ une suite de fonctions mesurables convergente en mesure sur A vers $f$ . S’il existe une fonction $g$ intégrable sur A telle que $| f _ { n } ( x ) | \leqslant g ( x ) , n \in \mathbb { N } ^ { * } , x \in \mathbf { A }$ , alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m = \int_ {\mathbf {A}} f d m.
$$

II.3.22. Prouver que le théorème énoncé en II.3.20 reste vrai si la convergence est remplacée par la convergence en mesure. 

II.3.23. Soit $\left\{ f _ { n } \right\}$ une suite convergente en mesure vers $f$ sur un ensemble A de mesure finie telle que $| f _ { n } ( x ) | \leqslant C$ pour tout $x \in \mathbf { A } , n \in \mathbb { N } ^ { * }$ . Prouver que si g est continue sur $[ - C , C ]$ , alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} g (f _ {n}) d m = \int_ {\mathbf {A}} g (f) d m.
$$

II.3.24. Soit $\left\{ f _ { n } \right\}$ une suite de fonctions définies sur un ensemble A de mesure finie convergente en mesure sur A vers $f .$ . Prouver que 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} \sin (f _ {n}) d m = \int_ {\mathbf {A}} \sin (f) d m.
$$

II.3.25. Soit $f \in L ^ { p } [ a , b ] , 1 \leqslant p < + \infty$ . Prouver que, étant donné $\varepsilon > 0$ , il existe 

(i) une fonction simple $\varphi$ telle que $\begin{array} { r } { \int _ { [ a , b ] } | f - \varphi | ^ { p } d m < \varepsilon , } \end{array}$ 

(ii) une fonction en escalier ψ telle que $\begin{array} { r } { \int _ { [ a , b ] } | f - \psi | ^ { p } d m < \varepsilon . } \end{array}$ 

II.3.26. Trouver une fonction f mesurable et bornée sur $[ a , b ]$ telle que 

$$
\left\| f - \psi \right\| _ {\infty} = \sup \left\{\left| f (x) - \psi (x) \right|: x \in [ a, b ] \right\} \geqslant 1 / 2
$$

pour toute fonction en escalier $\psi$ 

II.3.27. Soit $f \in L ^ { p } [ a , b ] , 1 \leqslant p < + \infty$ . Montrer que, étant donné $\varepsilon > 0$ , il existe une fonction continue g telle que $\begin{array} { r } { \int _ { [ a , b ] } | f - g | ^ { p } d m < \varepsilon } \end{array}$ 

II.3.28. Montrer sur un exemple que le résultat précédent est faux si $p = + \infty$ 

II.3.29. Soit g une fonction vérifiant une condition de Lipschitz sur R. Prouver que si $\{ f _ { n } \}$ est une suite de fonctions mesurables sur $[ a , b ]$ convergente en mesure vers $f$ et s’il existe une fonction Lebesgue-intégrable G telle que $| f _ { n } ( x ) | \leqslant G ( x )$ alors 

$$
\lim _ {n \rightarrow + \infty} \int_ {[ a, b ]} g (f _ {n}) d m = \int_ {[ a, b ]} g (f) d m.
$$

II.3.30. On suppose que $1 \leqslant p < + \infty$ . Soit $f$ une fonction mesurable sur A telle que $| f | ^ { p }$ soit intégrable sur A. Montrer que, étant donné $\varepsilon > 0$ , il existe une fonction continue $g$ s’annulant en dehors d’un intervalle borné telle que 

$$
\int_ {\mathbf {A}} | f - g | ^ {p} d m <   \varepsilon .
$$

II.3.31. Soit $\{ f _ { n } \}$ une suite de fonctions de $L ^ { p } [ a , b ] , 1 < p < + \infty$ , convergente presque partout sur $[ a , b ]$ vers $f .$ . On suppose qu’il existe une constante C telle que $\| f _ { n } \| _ { p } \leqslant C$ pour tout $n \in \mathbb { N } ^ { * }$ . Prouver que, pour tout g dans $\begin{array} { r } { L ^ { q } [ a , b ] \mathrm { ~ e t ~ } \frac { 1 } { p } + \frac { 1 } { q } = 1 } \end{array}$ 

$$
\lim _ {n \to + \infty} \int_ {[ a, b ]} f _ {n} g d m = \int_ {[ a, b ]} f g d m.
$$

II.3.32. Soit $\{ f _ { n } \}$ une suite de fonctions de $L ^ { p } [ a , b ] , 1 \leqslant p < + \infty$ , convergente en norme vers $f \in L ^ { p } [ a , b ]$ et soit $\left\{ g _ { n } \right\}$ une suite de fonctions mesurables telles que $| g _ { n } | \leqslant C$ pour tout $n \in \mathbb { N } ^ { * }$ et telles que $g _ { n }$ tend vers $g _ { \mathrm { ~ p . p ~ } }$ . Prouver que $f _ { n } g _ { n }$ tend vers $f g$ dans $L ^ { p } [ a , b ]$ 

II.3.33. Prouver que si f est une fonction essentiellement bornée sur $[ a , b ]$ , alors 

$$
\lim _ {p \rightarrow + \infty} \left(\int_ {[ a, b ]} | f | ^ {p} d m\right) ^ {1 / p} = \| f \| _ {\infty}.
$$

(Comparer avec I.4.41.) 

II.3.34. Démontrer l’inégalité de Jensen pour l’intégrale de Lebesgue (voir aussi I.6.29). Soit f une fonction Lebesgue-intégrable sur $[ a , b ]$ . Si $\varphi$ est convexe sur R, alors 

$$
\varphi \left(\frac {1}{b - a} \int_ {[ a, b ]} f d m\right) \leqslant \frac {1}{b - a} \int_ {[ a, b ]} \varphi (f) d m.
$$

## II.3.35. Prouver que si $m ( \mathbf { A } ) < + \infty$ et $0 < p _ { 1 } < p _ { 2 } < + \infty$ , alors

$$
L ^ {p _ {2}} (\mathbf {A}) \subset L ^ {p _ {1}} (\mathbf {A})
$$

et l’inégalité 

$$
\left\| f \right\| _ {p _ {1}} \leqslant \left\| f \right\| _ {p _ {2}} \left(m (\mathbf {A})\right) ^ {\frac {1}{p _ {1}} - \frac {1}{p _ {2}}}
$$

est vérifiée pour tout $f \in L ^ { p _ { 2 } } ( \mathbf { A } )$ 

II.3.36. Prouver que si $f \ \in \ L ^ { p _ { 1 } } ( \mathbf { A } ) \cap L ^ { p _ { 2 } } ( \mathbf { A } ) \ ( 0 \ < \ p _ { 1 } \ < \ p _ { 2 } \ < \ + \infty )$ et si $p _ { 1 } < r < p _ { 2 }$ , alors $f \in L ^ { r } ( \mathbf { A } )$ et la fonction $\varphi$ définie par $\varphi ( r ) = \ln \| f \| _ { r } ^ { r }$ est convexe sur $[ p _ { 1 } , p _ { 2 } ]$ 

## II.3.37. Prouver que si $f \in L ^ { 1 } [ a , b ]$ et $f \neq 0 \ \mathrm { p . p }$ . sur $[ a , b ]$ , alors

$$
\lim _ {p \rightarrow 0 ^ {+}} \left(\frac {1}{b - a} \int_ {[ a, b ]} | f | ^ {p} d m\right) ^ {1 / p} = \exp \left(\frac {1}{b - a} \int_ {[ a, b ]} \ln | f | d m\right).
$$

II.3.38. Pour $t \in \mathbb { R }$ , le translaté de $f$ par t est défini par $f _ { t } ( x ) = f ( x + t )$ . Soit $f$ une fonction intégrable sur $\mathbb { R }$ . Prouver que : 

(a) $\textstyle \int _ { \mathbb { R } } f d m = \int _ { \mathbb { R } } f _ { t }$ dm. 

(b) Si $g$ est une fonction bornée mesurable, alors 

$$
\lim _ {t \to 0} \int_ {\mathbb {R}} | g (f - f _ {t}) | d m = 0.
$$

II.3.39. On suppose que $1 ~ \leqslant ~ p ~ < ~ + \infty$ et $f ~ \in ~ L ^ { p } \left( \mathbb { R } \right)$ , autrement dit, $\textstyle \int _ { \mathbb { R } } | f | ^ { p } d m < + \infty$ . Prouver que $\operatorname* { l i m } _ { t  0 } \int _ { \mathbb { R } } | f - f _ { t } | ^ { p } d m = 0$ , où $f _ { t }$ est le translaté de f par t défini au problème précédent. 

II.3.40. Soit f une fonction mesurable et positive sur un ensemble A tel que $0 < m ( \mathbf { A } ) < + \infty$ . On suppose qu’il existe des réels $\alpha$ et $\beta$ strictement positifs tels que 

$$
\frac {1}{m (\mathbf {A})} \int_ {\mathbf {A}} f d m \geqslant \alpha \quad \text { et } \quad \frac {1}{m (\mathbf {A})} \int_ {\mathbf {A}} f ^ {2} d m \leqslant \beta .
$$

Prouver que si $0 < \delta < 1$ et $\mathbf { A } _ { \delta } = \{ x \in \mathbf { A } : f ( x ) \geqslant \alpha \delta \}$ , alors 

$$
m (\mathbf {A} _ {\delta}) \geqslant m (\mathbf {A}) (1 - \delta) ^ {2} \frac {\alpha^ {2}}{\beta}.
$$

## II.4. Continuité absolue, dérivation et intégration

Une fonction à valeurs réelles définie sur $[ a , b ]$ est absolument continue sur $[ a , b ]$ si, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que 

$$
\sum_ {k = 1} ^ {n} \left| f (x _ {k} ^ {\prime}) - f (x _ {k}) \right| <   \varepsilon
$$

pour toute collection finie $\{ \} x _ { k } , x _ { k } ^ { \prime } [ \}$ d’intervalles ouverts deux à deux disjoints de $[ a , b ]$ vérifiant 

$$
\sum_ {k = 1} ^ {n} (x _ {k} ^ {\prime} - x _ {k}) <   \delta .
$$

On ne s’intéressera plus, à partir de maintenant, $\mathrm { { q u } \mathrm { { \dot { a } } } }$ des intégrales de Lebesgue et on écrira $\textstyle \int _ { a } ^ { b } f ( x )$ dx au lieu de $\textstyle \int _ { [ a , b ] } f$ dm. On utilisera les théorèmes suivants. 

Soit f une fonction à valeurs réelles croissante sur $[ a , b ]$ . La fonction f est dérivable presque partout sur $[ a , b ]$ , sa dérivée $f ^ { \prime }$ est mesurable et 

$$
\int_ {a} ^ {b} f ^ {\prime} (x) d x \leqslant f (b) - f (a).
$$

Une fonction f définie sur $[ a , b ]$ est de la forme 

$$
f (x) = f (a) + \int_ {a} ^ {x} g (t) d t
$$

pour une certaine fonction g définie sur $[ a , b ]$ si et seulement si f est absolument continue sur $[ a , b ]$ . On a dans ce cas $g ( x ) = f ^ { \prime } ( x ) \ p . p . \ s u r \ [ a , b ]$ 

II.4.1. Montrer que si f est absolument continue sur $[ a , b ]$ , elle est alors à variation bornée sur cet intervalle. 

II.4.2. Donner un exemple de fonction continue sur $[ a , b ]$ qui n’est pas absolument continue sur cet intervalle. 

II.4.3. Soit 

$$
f (x) = \left\{ \begin{array}{l l} x ^ {\alpha} \sin \frac {1}{x ^ {\beta}} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0. \end{array} \right.
$$

Montrer que f est absolument continue sur $[ 0 , 1 ]$ si $0 < \beta <$ α et qu’elle n’est pas absolument continue si $0 < \alpha \leqslant \beta$ 

## II.4.4. On pose

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2} \left| \sin \frac {1}{x} \right| & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0, \end{array} \right.
$$

et $g ( x ) = \sqrt { x }$ . Prouver que $f$ et g sont absolument continues sur $[ 0 , 1 ]$ , que la composée $f ( g )$ est absolument continue, mais que la composée $g ( f )$ ne l’est pas. 

II.4.5. Montrer que si f et g sont absolument continues et que g est monotone, alors $f ( g )$ est absolument continue. 

II.4.6. Prouver qu’une fonction absolument continue $f \colon [ a , b ] \longrightarrow \mathbb { R }$ transforme 

(a) les ensembles de mesure nulle en des ensembles de mesure nulle, 

(b) les ensembles mesurables en des ensembles mesurables. 

II.4.7. Une fonction à variation bornée sur $[ a , b ] , a < b$ , est-elle absolument continue sur $[ a , b ] ?$ 

II.4.8. Soit f une fonction à valeurs réelles continue sur $[ a , b ]$ . Pour tout $y \in \mathbb { R }$ on pose $\mathbf { A } _ { y } = \{ x \in [ a , b ] : f ( x ) = y \}$ . On définit l’indicatrice de Banach de f en posant 

$$
v (y) = \left\{ \begin{array}{l l} \text {card}   \mathbf {A} _ {y} & \text {si}   \mathbf {A} _ {y} \text {est fini}, \\ + \infty & \text {si}   \mathbf {A} _ {y} \text {est infini}, \end{array} \right.
$$

où card $\mathbf { A } _ { y }$ est le cardinal de l’ensemble $\mathbf { A } _ { y }$ . Prouver que v est mesurable et 

$$
\int_ {\mathbb {R}} v (y) d y = V (f; a, b).
$$

II.4.9. Démontrer le théorème de Banach et Zarecki suivant. Si $f$ est continue et à variation bornée sur $[ a , b ]$ et si f transforme les ensembles de mesure nulle en des ensembles de mesure nulle, alors $f$ est absolument continue sur $[ a , b ]$ 

II.4.10. Soit $f$ et g des fonctions absolument continues. Prouver que $f ( g )$ est absolument continue si et seulement si elle est à variation bornée. 

II.4.11. Soit f une fonction intégrable sur $[ a , b ]$ . On pose $\textstyle F ( x ) = \int _ { a } ^ { x } f ( t ) d t$ Prouver que 

$$
V (F; a, b) = \int_ {a} ^ {b} | f (t) | d t.
$$

(Comparer avec I.2.21.) 

II.4.12. Soit g une fonction strictement croissante et absolument continue sur $[ a , b ]$ telle que $g ( a ) = c \mathrm { e t } g ( b ) = d .$ 

(a) Prouver que pour tout ensemble mesurable ${ \bf E } \subset [ a , b ]$ 

$$
m (g (\mathbf {E})) = \int_ {\mathbf {E}} g ^ {\prime} d m.
$$

(b) Si $\mathbf { H } = \{ x \in [ a , b ] : g ^ { \prime } ( x ) \neq 0 \}$ et A est un sous-ensemble de $[ c , d ]$ tel que $m ( \mathbf { A } ) = 0 $ , alors $g ^ { - 1 } ( \mathbf { A } ) \cap \mathbf { H }$ est de mesure nulle. 

(c) Si B est un sous-ensemble mesurable de $[ c , d ]$ et H est comme en (b), alors $\mathbf { C } = g ^ { - 1 } ( \mathbf { B } \cap \mathbf { H } )$ est mesurable et 

$$
m (\mathbf {B}) = \int_ {\mathbf {C}} g ^ {\prime} d m = \int_ {a} ^ {b} \chi_ {\mathbf {B}} (g (x)) g ^ {\prime} (x) d x.
$$

II.4.13. En utilisant le résultat du problème précédent, prouver la formule de changement de variable pour l’intégrale de Lebesgue. On suppose que g est strictement croissante et absolument continue sur $[ a , b ]$ avec $g ( a ) = c \mathrm { e t } g ( b ) = d .$ Si $f$ est intégrable sur $[ c , d ]$ , alors 

$$
\int_ {c} ^ {d} f (t) d t = \int_ {a} ^ {b} f (g (x)) g ^ {\prime} (x) d x.
$$

II.4.14. Soit f et g deux fonctions intégrables sur $[ a , b ]$ . On pose 

$$
F (x) = \alpha + \int_ {a} ^ {x} f (t) d t \quad \mathrm{et} \quad G (x) = \beta + \int_ {a} ^ {x} g (t) d t.
$$

Montrer que 

$$
\int_ {a} ^ {b} f (t) G (t) d t + \int_ {a} ^ {b} F (t) g (t) d t = F (b) G (b) - F (a) G (a).
$$

II.4.15. Démontrer la formule d’intégration par parties pour l’intégrale de $L e \mathrm { . }$ besgue et des fonctions absolument continues. Si f et g sont des fonctions absolument continues sur $[ a , b ]$ , alors 

$$
\int_ {a} ^ {b} f (t) g ^ {\prime} (t) d t + \int_ {a} ^ {b} f ^ {\prime} (t) g (t) d t = f (b) g (b) - f (a) g (a).
$$

II.4.16. Une fonction monotone sur $[ a , b ]$ est dite singulière si $f ^ { \prime } = 0$ p.p. Démontrer que toute fonction croissante est la somme d’une fonction absolument continue et d’une fonction singulière. 

II.4.17. Construire une fonction f strictement croissante, continue et singulière sur [0 , 1]. 

II.4.18. Prouver qu’une fonction f définie sur R est de la forme 

$$
f (x) = \int_ {] - \infty , x ]} \varphi d m = \int_ {- \infty} ^ {x} \varphi (t) d t,
$$

pour une certaine fonction $\varphi$ intégrable sur R si et seulement si f est absolument continue sur $[ - K , K ]$ pour tout $K > 0$ 2 $\operatorname* { l i m } _ { x  - \infty } f ( x ) = 0$ et 

$$
V (f; - \infty , + \infty) = \lim _ {K \to + \infty} V (f; - K, K) <   + \infty .
$$

II.4.19. Prouver que si $f$ et g sont des fonctions définies sur R vérifiant les conditions du problème précédent, alors 

$$
\begin{array}{c} \int_ {\mathbb {R}} f (t) g ^ {\prime} (t)   d t + \int_ {\mathbb {R}} f ^ {\prime} (t) g (t)   d t = \int_ {\mathbb {R}} f ^ {\prime} (t)   d t \times \int_ {\mathbb {R}} g ^ {\prime} (t)   d t \\ = \lim _ {x \to + \infty} f (x) \times \lim _ {x \to + \infty} g (x). \end{array}
$$

II.4.20. Soit $f \in L ^ { p } [ a , b ] , 1 \leqslant p < + \infty$ . On pose $f ( x ) = 0$ pour x $\not \in [ a , b ]$ . Pour $h > 0$ , on définit $f _ { h }$ en posant 

$$
f _ {h} (x) = \frac {1}{2 h} \int_ {x - h} ^ {x + h} f (t) d t.
$$

Montrer que $f _ { h }$ est continue et $\left\| f _ { h } \right\| _ { p } \leqslant \left\| f \right\| _ { p }$ (comparer avec I.6.34). 

II.4.21. Démontrer qu’avec les notations et sous les hypothèses de II.4.20, $\operatorname* { l i m } _ { h \to 0 } \| f _ { h } - f \| _ { p } = 0$ 

II.4.22. Soit $f \in L ^ { 1 } \left[ a , b \right]$ et $x \in ] a , b [$ [ tel que $f ( x ) \neq \pm \infty$ . Le point x est appelé un point de Lebesgue de f si 

$$
\lim _ {h \to 0} \frac {1}{h} \int_ {x} ^ {x + h} | f (t) - f (x) | d t = 0.
$$

Prouver que si x est un point de Lebesgue de $f ,$ alors la fonction $\textstyle F ( x ) = \int _ { a } ^ { x } f ( t ) d t$ est dérivable en x et $F ^ { \prime } ( x ) = f ( x )$ 

II.4.23. Prouver que tout point de continuité de $f \in L ^ { 1 } \left[ a , b \right]$ est un point de Lebesgue de $f .$ 

II.4.24. Prouver que presque tous les points de $[ a , b ]$ sont des points de Lebesgue de $f \in L ^ { 1 } \left[ a , b \right]$ 

II.4.25. Prouver que presque tous les points d’un ensemble mesurable A sont des points de densité de A (voir II.1.40 pour la définition d’un point de densité). 

II.4.26. Un ensemble A a une densité extérieure d en x si la limite 

$$
\lim _ {h \to 0 ^ {+}} \frac {m ^ {*} (\mathbf {A} \cap [ x - h , x + h ])}{2 h}
$$

existe et est égale à d. Si $d = 1$ , x est appelé un point de densité extérieure de A et si $d = 0 ,$ , x est appelé un point de dispersion extérieure de A. Prouver la généralisation suivante du problème précédent. Si A est un ensemble (quelconque, mesurable ou non), alors presque tous les points de A sont des points de densité extérieure. L’ensemble A est mesurable si et seulement si presque tous les points de $\mathbf { A } ^ { c }$ sont des points de dispersion extérieure de A. 

II.4.27. Soit f une fonction à valeurs réelles (mesurable ou non) définie sur $[ a , b ]$ . Le point $x _ { 0 } \in [ a , b ]$ est un point de continuité approximative de f si, pour tout $\varepsilon > 0$ ， 

$$
\lim _ {h \to 0} \frac {m ^ {*} ([ x _ {0} - h , x _ {0} + h ] \cap \{x \in [ a , b ] : | f (x) - f (x _ {0}) | \geqslant \varepsilon \})}{2 h} = 0.
$$

Prouver qu’une fonction à valeurs réelles est mesurable sur $[ a , b ]$ si et seulement si presque tous les points de $[ a , b ]$ sont des points de continuité approximative de $f .$ 

II.4.28. Prouver qu’une fonction Lebesgue-intégrable sur $[ a , b ]$ est approximativement continue en chacun de ses points de Lebesgue. Montrer sur un exemple que la réciproque est fausse. 

II.4.29. Prouver que si f est mesurable et bornée sur $[ a , b ]$ , alors $x \in \left] a , b \right[$ est un point de Lebesgue de $f$ si et seulement si x est un point de continuité approximative de $f .$ 

II.4.30. Une définition alternative de la continuité approximative est que $f$ est approximativement continue en $x _ { 0 }$ s’il existe un ensemble mesurable A tel que $x _ { 0 }$ soit un point de densité de A et tel que la restriction de $f$ à A soit continue en $x _ { 0 }$ . Démontrer que cette définition est équivalente à celle donnée en II.4.27. 

II.4.31. Donner un exemple de fonction bornée $f \colon [ 0 , 1 ] \longrightarrow \mathbb { R }$ qui n’est pas Riemann-intégrable mais qui est la dérivée d’une certaine fonction $F$ sur [0 , 1]. 

II.4.32. Soit f une fonction intégrable sur $[ a , b ]$ . Pour $t \in \mathbb { R }$ , on définit 

$$
G (t) = m \left(\{x \in [ a, b ]: f (x) <   t \}\right).
$$

Prouver que 

$$
\int_ {a} ^ {b} f (x) d x = \int_ {- \infty} ^ {+ \infty} t d (G (t)),
$$

où 

$$
\begin{array}{r l} & {\int_ {- \infty} ^ {+ \infty} t d (G (t)) = \int_ {- \infty} ^ {0} t d (G (t)) + \int_ {0} ^ {+ \infty} t d (G (t))} \\ & {\qquad = \lim _ {A \to - \infty} \int_ {A} ^ {0} t d (G (t)) + \lim _ {B \to - \infty} \int_ {0} ^ {B} t d (G (t)).} \end{array}
$$

## II.5. Séries de Fourier

Les coeficients de Fourier de $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ sont donnés par 

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x d x, b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x d x.
$$

La série 

$$
\frac {1}{2} a _ {0} + \sum_ {n = 1} ^ {+ \infty} (a _ {n} \cos n x + b _ {n} \sin n x)
$$

est la série de Fourier de $f$ et on écrira 

$$
f (x) \sim \frac {1}{2} a _ {0} + \sum_ {n = 1} ^ {+ \infty} (a _ {n} \cos n x + b _ {n} \sin n x).
$$

On note $s _ { n } ( x )$ la $n { \mathrm { - i e m e } }$ somme partielle de la série de Fourier de $f ,$ , autrement dit, $s _ { n } ( x ) = { \textstyle { \frac { 1 } { 2 } } } a _ { 0 } + \sum _ { k = 1 } ^ { n } ( a _ { k } \cos k x + b _ { k } \sin k x ) .$ 

II.5.1. Prouver que si $\rho _ { n } = \sqrt { a _ { n } ^ { 2 } + b _ { n } ^ { 2 } }$ , alors 

$$
\sum_ {n = 1} ^ {+ \infty} (a _ {n} \cos n x + b _ {n} \sin n x) = \sum_ {n = 1} ^ {+ \infty} \rho_ {n} \sin (n x + \alpha_ {n}),
$$

pour des $\alpha _ { n }$ bien choisis. 

II.5.2. Prouver que si $a _ { n }$ et $b _ { n }$ sont les coeficients de Fourier de $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ 2 alors 

$$
\lim _ {n \to + \infty} a _ {n} = \lim _ {n \to + \infty} b _ {n} = 0.
$$

II.5.3. Soit $f$ une fonction 2π-périodique vérifiant une condition de Lipschitz d’ordre α $( 0 < \alpha \leqslant 1 )$ , autrement dit, $f ( x + h ) - f ( x ) = O \left( | h | ^ { \alpha } \right)$ lorsque h tend vers 0 uniformément par rapport à x. Prouver que si $a _ { n }$ et $b _ { n }$ sont les coeficients de Fourier de $f _ { i }$ alors 

$$
a _ {n} = O \left(n ^ {- \alpha}\right) \quad \text { et } \quad b _ {n} = O \left(n ^ {- \alpha}\right).
$$

II.5.4. Prouver que si f est à variation bornée sur $[ - \pi , \pi ]$ , alors 

$$
a _ {n} = O \left(n ^ {- 1}\right) \quad \text { et } \quad b _ {n} = O \left(n ^ {- 1}\right).
$$

II.5.5. Prouver que si f est une fonction 2π-périodique absolument continue sur $[ - \pi , \pi ]$ , alors 

$$
a _ {n} = o \left(n ^ {- 1}\right) \quad \text { et } \quad b _ {n} = o \left(n ^ {- 1}\right).
$$

II.5.6. Prouver que si f est une fonction 2π-périodique et $f \in \mathcal { C } _ { \mathbb { R } } ^ { k }$ , alors 

$$
a _ {n} = o \left(n ^ {- k}\right) \quad \text { et } \quad b _ {n} = o \left(n ^ {- k}\right).
$$

II.5.7. Montrer que pour $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ , la n-ième somme partielle de la série n de Fourier de $f ,$ soit $s _ { n } ( x ) = { \begin{array} { l } { { \frac { 1 } { 2 } } a _ { 0 } + \displaystyle \sum _ { k = 1 } ^ { \prime \prime } ( a _ { k } \cos k x + b _ { k } } \end{array} } $ sin kx), est donnée par 

$$
s _ {n} (x) = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (t) \frac {\sin \left(n + \frac {1}{2}\right) (t - x)}{2 \sin \frac {1}{2} (t - x)} d t.
$$

II.5.8. Soit f une fonction 2π-périodique sur R et intégrable sur $[ - \pi , \pi ]$ . Montrer que si $s _ { n }$ représente la n-ième somme partielle de la série de Fourier de $f ,$ alors 

$$
s _ {n} (x) = \frac {1}{\pi} \int_ {0} ^ {\pi} \left(f (x + t) + f (x - t)\right) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t.
$$

II.5.9. Prouver le test de Dini-Lipschitz pour la convergence des séries de $F o u \mathrm { - }$ rier . Soit $f$ une fonction 2π-périodique sur R, intégrable sur $[ - \pi , \pi ]$ . Si f vérifie la condition $| f ( x _ { 0 } + t ) - f ( x _ { 0 } ) | \leqslant L \left| t \right| ^ { \alpha }$ pour $| t | < \delta$ et L et δ strictement positifs, $0 < \alpha \leqslant 1$ , alors la série de Fourier de f converge en $x _ { 0 }$ vers $f ( x _ { 0 } )$ 

II.5.10. Prouver le test de Dirichlet-Jordan pour la convergence des séries de Fourier . Soit $f$ une fonction 2π-périodique sur $\mathbb { R } .$ , intégrable sur $[ - \pi , \pi ]$ et à variation bornée sur $[ x _ { 0 } - \delta , x _ { 0 } + \delta ]$ . Prouver que la série de Fourier de $f$ converge en $x _ { 0 }$ vers $\begin{array} { r } { \frac { 1 } { 2 } \left( f \left( x _ { 0 } ^ { + } \right) + f \left( x _ { 0 } ^ { - } \right) \right) } \end{array}$ 

II.5.11. Montrer sur un exemple que le test de Dirichlet-Jordan n’inclut pas le test de Dini-Lipschitz et que le test de Dini-Lipschitz n’inclut pas le test de Dirichlet-Jordan. 

## II.5.12. Montrer que

$$
\frac {\pi - x}{2} = \sum_ {n = 1} ^ {+ \infty} \frac {\sin n x}{n} \quad (0 <   x <   2 \pi)
$$

et en déduire 

$$
{\frac {\pi}{4}} = \sum_ {n = 1} ^ {+ \infty} {\frac {\sin (2 n - 1) x}{2 n - 1}}, \qquad 0 <   x <   \pi ,
$$

$$
{\frac {\pi}{4}} = 1 - {\frac {1}{3}} + {\frac {1}{5}} - {\frac {1}{7}} + \dots ,
$$

$$
{\frac {\pi}{2 \sqrt {3}}} = 1 - {\frac {1}{5}} + {\frac {1}{7}} - {\frac {1}{1 1}} + {\frac {1}{1 3}} - \dots
$$

II.5.13. Pour $x \in ] 0 , 2 \pi [ .$ , trouver la somme des séries suivantes : 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {\cos n x}{n ^ {2}} \qquad \mathrm{et} \qquad \sum_ {n = 1} ^ {+ \infty} \frac {\sin n x}{n ^ {3}}.
$$

II.5.14. Prouver qu’en II.5.4, les grands O ne peuvent pas être remplacés par des petits o. 

II.5.15. Soit f la fonction 2π-périodique telle que $\begin{array} { r } { f ( x ) = \frac { \pi - x } { 2 } } \end{array}$ pour $x \in [ 0 , 2 \pi [ ,$ On note $s _ { n } ( x )$ la n-ième somme partielle de sa série de Fourier (voir II.5.12). Prouver que si $x _ { n }$ est le plus petit nombre strictement positif où $s _ { n } ( x )$ atteint son maximum local, alors $\operatorname* { l i m } _ { n \to + \infty } s _ { n } ( x _ { n } ) = \textstyle \int _ { 0 } ^ { \pi } { \frac { \sin x } { x } } d x .$ 

II.5.16. Montrer que, pour $a \neq 0$ 2 

$$
e ^ {a x} = \frac {e ^ {2 a \pi} - 1}{\pi} \left(\frac {1}{2 a} + \sum_ {n = 1} ^ {+ \infty} \frac {a \cos n x - n \sin n x}{a ^ {2} + n ^ {2}}\right), \quad 0 <   x <   2 \pi ,
$$

$$
e ^ {a x} = \frac {e ^ {a \pi} - 1}{\pi} + \frac {2}{\pi} \sum_ {n = 1} ^ {+ \infty} ((- 1) ^ {n} e ^ {a \pi} - 1) \frac {a \cos n x}{a ^ {2} + n ^ {2}}, \quad 0 <   x <   \pi ,
$$

$$
e ^ {a x} = \frac {2}{\pi} \sum_ {n = 1} ^ {+ \infty} (1 - (- 1) ^ {n} e ^ {a \pi}) \frac {n \sin n x}{a ^ {2} + n ^ {2}}, \quad 0 <   x <   \pi .
$$

Trouver la somme des séries précédentes lorsque $x = 0$ 

II.5.17. Pour $0 < x < 2 \pi$ et $a \neq 0$ , déterminer la somme des séries suivantes : 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {a \cos n x}{a ^ {2} + n ^ {2}}, \qquad \sum_ {n = 1} ^ {+ \infty} \frac {n \sin n x}{a ^ {2} + n ^ {2}}.
$$

II.5.18. Montrer que 

$$
x ^ {2} = \frac {\pi^ {2}}{3} + 4 \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {\cos n x}{n ^ {2}}, \quad - \pi \leqslant x \leqslant \pi .
$$

En utilisant cette égalité, prouver que 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} = \frac {\pi^ {2}}{6} \quad \mathrm{et} \quad \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n + 1}}{n ^ {2}} = \frac {\pi^ {2}}{1 2}.
$$

II.5.19. Soit $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ et $a _ { n } , b _ { n }$ les coeficients de Fourier de $f .$ . Prouver que 

(a) si $f ( x + \pi ) = f ( x )$ pour $x \in [ - \pi , 0 ]$ , alors $a _ { 2 n - 1 } = b _ { 2 n - 1 } = 0$ 

(b) si $f ( x + \pi ) = - f ( x )$ pour $x \in [ - \pi , 0 ]$ , alors $a _ { 2 n } = b _ { 2 n } = 0$ 

## II.5.20. Montrer que, pour $0 < x < \pi$ 2

$$
\cos x = \frac {8}{\pi} \sum_ {n = 1} ^ {+ \infty} \frac {n \sin 2 n x}{4 n ^ {2} - 1} \quad \text {et} \quad \sin x = \frac {2}{\pi} - \frac {4}{\pi} \sum_ {n = 1} ^ {+ \infty} \frac {\cos 2 n x}{4 n ^ {2} - 1}.
$$

## II.5.21. Montrer que

$$
\ln \left| 2 \sin \frac {x}{2} \right| = - \sum_ {n = 1} ^ {+ \infty} \frac {\cos n x}{n} \quad \text { pour } \quad x \neq 2 k \pi \quad (k \in \mathbb {Z})
$$

et 

$$
\ln \left| 2 \cos \frac {x}{2} \right| = \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n + 1} \frac {\cos n x}{n} \quad \text { pour } \quad x \neq (2 k + 1) \pi \quad (k \in \mathbb {Z}).
$$

II.5.22. Soit $f$ une fonction 2π-périodique de $L ^ { 1 } \left[ - \pi , \pi \right]$ et $a _ { n } , b _ { n }$ ses coeficients de Fourier. Prouver que, pour $x \in [ 0 , 2 \pi ]$ ， 

$$
\int_ {0} ^ {x} \left(f (t) - \frac {1}{2} a _ {0}\right) d t = \sum_ {n = 1} ^ {+ \infty} \frac {a _ {n} \sin n x + b _ {n} (1 - \cos n x)}{n}.
$$

II.5.23. Prouver que, sous les hypothèses du problème précédent, la série $\sum _ { n = 1 } ^ { + \infty } { \frac { b _ { n } } { n } }$ converge. Utiliser ce résultat pour montrer que la série $\sum _ { n = 2 } ^ { + \infty } { \frac { \sin n x } { \ln n } }$ n’est la série de Fourier d’aucune fonction intégrable. 

II.5.24. Prouver que si $f \in L ^ { 2 } \left[ - \pi , \pi \right]$ , alors 

$$
\frac {1}{2} a _ {0} ^ {2} + \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leqslant \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f ^ {2} (x) d x.
$$

(Cette inégalité est connue sous le nom d’inégalité de Bessel.) 

II.5.25. Utiliser les résultats donnés en II.5.22 et II.5.24 pour prouver que si $f \in L ^ { 2 } \left[ - \pi , \pi \right]$ , on a alors, pour tout ensemble mesurable $\mathbf { A } \subset [ - \pi , \pi ]$ 2 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} \left(f (x) - s _ {n} (x)\right) d x = 0,
$$

où $s _ { n }$ est la n-ième somme partielle de la série de Fourier de $f .$ 

II.5.26. Prouver que si $f , g \in L ^ { 2 } \left[ - \pi , \pi \right]$ , alors 

$$
\lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} g (x) \left(f (x) - s _ {n} (x)\right) d x = 0,
$$

où $s _ { n }$ est la n-ième somme partielle de la série de Fourier de $f .$ 

II.5.27. Montrer que si $f , g \in L ^ { 2 } \left[ - \pi , \pi \right]$ et 

$$
f (x) \sim \frac {1}{2} a _ {0} + \sum_ {n = 1} ^ {+ \infty} (a _ {n} \cos n x + b _ {n} \sin n x),
$$

$$
g (x) \sim \frac {1}{2} \alpha_ {0} + \sum_ {n = 1} ^ {+ \infty} (\alpha_ {n} \cos n x + \beta_ {n} \sin n x),
$$

alors 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) g (x) d x = \frac {1}{2} a _ {0} \alpha_ {0} + \sum_ {n = 1} ^ {+ \infty} (a _ {n} \alpha_ {n} + b _ {n} \beta_ {n}).
$$

II.5.28. Montrer que si $f \in L ^ { 2 } \left[ 0 , 2 \pi \right]$ et que si $a _ { n }$ et $b _ { n }$ sont ses coeficients de Fourier, alors 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {b _ {n}}{n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} (\pi - x) f (x) d x.
$$

II.5.29. Démontrer que si $f , g \in L ^ { 1 } \left[ - \pi , \pi \right]$ ont la même série de Fourier, alors $f = g { \mathrm { ~ p . p ~ } }$ . sur $[ - \pi , \pi ]$ 

II.5.30. Utiliser l’égalité de Parseval (voir II.5.27) 

(a) pour sommer les séries 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {4}}, \qquad \sum_ {n = 1} ^ {+ \infty} \frac {1}{(a ^ {2} + n ^ {2}) ^ {2}}, \qquad \sum_ {n = 1} ^ {+ \infty} \frac {n ^ {2}}{(a ^ {2} + n ^ {2}) ^ {2}},
$$

(b) pour calculer 

$$
\int_ {- \pi} ^ {\pi} \cos^ {6} x d x \qquad \mathrm{et} \qquad \int_ {- \pi} ^ {\pi} \cos^ {8} x d x.
$$

II.5.31. Prouver que si $f \in L ^ { 2 } \left[ - \pi , \pi \right]$ et que si $a _ { n }$ et $b _ { n }$ sont ses coeficients de Fourier, alors la série $\sum _ { n = 1 } ^ { + \infty } { \frac { | a _ { n } | + | b _ { n } | } { n } }$ converge. 

II.5.32. Prouver que si f est une fonction 2π-périodique dérivable sur R, alors 

$$
\max _ {x \in \mathbb {R}} | f (x) - s _ {n} (x) | = o \left(n ^ {- 1 / 2}\right).
$$

II.5.33. Démontrer le théorème de Bernstein suivant. Si f est 2π-périodique et vérifie la condition $| f ( x + h ) - f ( x ) | \leqslant L | h | ^ { \alpha }$ pour un certain $L > 0$ et pour $\alpha > \frac { 1 } { 2 }$ , alors la série $\sum _ { n = 1 } ^ { + \infty } \sqrt { a _ { n } ^ { 2 } + b _ { n } ^ { 2 } }$ converge. 

II.5.34. Prouver que si f est 2π-périodique et vérifie la condition de Lipschitz $| f ( x + h ) - f ( x ) | \leqslant L | h | ^ { \alpha }$ pour un certain $L > 0$ et pour $0 < \alpha \leqslant 1$ , alors la série $\sum _ { n = 1 } ^ { + \infty } \left( | a _ { n } | ^ { \beta } + | b _ { n } | ^ { \beta } \right)$ converge pour $\textstyle { \beta > { \frac { 2 } { 2 \alpha + 1 } } }$ 

II.5.35. Soit f une fonction 2π-périodique vérifiant la condition de Lipschitz $| f ( x + h ) - f ( x ) | \leqslant L | h | ^ { \alpha }$ pour un L et un α strictement positifs. Prouver que si f est à variation bornée sur $[ 0 , 2 \pi ]$ , alors la série $\sum _ { n = 1 } ^ { + \infty } \sqrt { a _ { n } ^ { 2 } + b _ { n } ^ { 2 } }$ converge. 

II.5.36. Donner un exemple de fonction continue et 2π-périodique dont la série de Fourier ne converge pas sur R. 

II.5.37. Prouver que si la fonction 2π-périodique f est bornée sur $\mathbb { R }$ , alors $| s _ { n } ( x ) | = O ( \ln n )$ 

II.5.38. Soit $L _ { n }$ les constantes de Lebesgue définies par 

$$
L _ {n} = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \left| \frac {\sin \left(n + \frac {1}{2}\right) x}{\sin \frac {x}{2}} \right| d x, \quad n \in \mathbb {N} ^ {*}.
$$

Montrer que $\begin{array} { r } { L _ { n } = \frac { 4 } { \pi ^ { 2 } } \ln n + O ( 1 ) } \end{array}$ 

II.5.39. Prouver que si la fonction 2π-périodique f est continue sur R, alors $| s _ { n } ( x ) | = o ( \ln n )$ 

II.5.40. Soit $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ une fonction 2π-périodique sur R. Utiliser la formule donnée en II.5.8 pour prouver que si 

$$
\sigma_ {n} (x) = \frac {s _ {0} (x) + s _ {1} (x) + \cdots + s _ {n - 1} (x)}{n}
$$

(qui est appelée la n-ième moyenne de Cesàro de la série de Fourier de $f )$ , alors 

$$
\sigma_ {n} (x) = \frac {1}{2 \pi n} \int_ {0} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \left(f (x + t) + f (x - t)\right) d t.
$$

II.5.41. Prouver que si f est 2π-périodique et $m \leqslant f ( x ) \leqslant M$ pour tout x, alors $m \leqslant \sigma _ { n } ( x ) \leqslant M$ pour tout $x \in \mathbb { R }$ et tout $n \in \mathbb { N } ^ { * }$ . Prouver aussi que si on a $\sigma _ { n } ( x ) = M \ ( \mathrm { r e s p . } \ \sigma _ { n } ( x ) = m )$ pour un certain n et un certain $x ,$ alors $f ( x ) = M$ (resp. $f ( x ) = m )$ presque partout. 

II.5.42. Montrer que si f est 2π-périodique, $m \leqslant f ( x ) \leqslant M$ pour tout x et 

$$
n \left| a _ {n} \right| \leqslant A, \quad n \left| b _ {n} \right| \leqslant B \quad (n \in \mathbb {N} ^ {*}),
$$

alors 

$$
m - A - B \leqslant s _ {n} (x) \leqslant M + A + B
$$

pour toute valeur de n et de x. Utiliser le résultat de II.5.12 pour conclure que 

$$
\left| \frac {\sin x}{1} + \frac {\sin 2 x}{2} + \dots + \frac {\sin n x}{n} \right| \leqslant \frac {\pi}{2} + 1
$$

pour tout n et tout x. 

II.5.43. Soit $\left\{ c _ { n } \right\}$ une suite décroissante de réels positifs. On suppose $\mathrm { \ q u ^ { \prime } i l }$ existe A strictement positif tel que $n c _ { n } \leqslant A$ pour tout $n \in \mathbb { N } ^ { * }$ . Prouver que 

$$
\left| \sum_ {k = 1} ^ {n} c _ {k} \sin k x \right| \leqslant A (\pi + 1)
$$

pour tout n et tout x. 

II.5.44. Soit f une fonction impaire sur $[ - \pi , \pi ]$ telle que $| f ( x ) | \leqslant M$ pour $x \in [ - \pi , \pi ]$ et telle que ses coeficients de Fourier $b _ { n }$ soient positifs. Prouver que 

$$
\left| s _ {n} (x) \right| = \left| \sum_ {k = 1} ^ {n} b _ {k} \sin k x \right| \leqslant 5 M.
$$

II.5.45. Soit f une fonction paire sur $[ - \pi , \pi ]$ telle que $| f ( x ) | \leqslant M$ pour tout $x \in [ - \pi , \pi ]$ et telle que ses coeficients de Fourier $a _ { n }$ soient positifs. Prouver que $\sum _ { k = 1 } ^ { + \infty } a _ { k } < + \infty .$ 

## II.5.46. Utiliser le résultat de II.5.12 pour prouver que la fonction

$$
f (x) = \sum_ {n = 1} ^ {+ \infty} \frac {n ^ {3}}{n ^ {4} + 1} \sin n x
$$

appartient à $\mathcal { C } _ { ] 0 , 2 \pi [ } ^ { \infty } .$ 

II.5.47. Démontrer le théorème de Fejér suivant. Soit $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ une fonction 2π-périodique sur R telle que les limites $f ( x ^ { - } )$ et $f ( x ^ { + } )$ existent. On a 

$$
\lim _ {n \to + \infty} \sigma_ {n} (x) = \frac {f (x ^ {-}) + f (x ^ {+})}{2}.
$$

II.5.48. Démontrer le théorème de Fejér-Lebesgue suivant. Soit $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ une fonction 2π-périodique sur R et x un point de Lebesgue de f (voir II.4.22). On a 

$$
\lim _ {n \to + \infty} \sigma_ {n} (x) = f (x).
$$

II.5.49. Soit $f \in L ^ { 2 } \left[ - \pi , \pi \right]$ une fonction 2π-périodique sur R. Prouver que la fonction 

$$
g (x) = \int_ {- \pi} ^ {\pi} f (x + t) f (t) d t
$$

est continue sur $\mathbb { R }$ 

II.5.50. Soit f une fonction 2π-périodique et continue sur R. Prouver que la suite des moyennes de Cesàro de la série de Fourier (voir II.5.40) de f converge uniformément vers f sur R. 

II.5.51. Prouver que la série de fourier d’une fonction 2π-périodique et continue sur R ayant des coeficients de Fourier positifs converge uniformément sur R. 

II.5.52. Démontrer le théorème de Fatou suivant. Si f est une fonction inté- grable sur $[ - \pi , \pi ]$ et 2π-périodique telle que 

$$
\lim _ {n \to + \infty} \frac {1}{n} \sum_ {k = 1} ^ {n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} = 0,
$$

alors $\operatorname* { l i m } _ { n \to + \infty } s _ { n } ( x ) = f ( x ) { \mathrm { ~ p . p ~ } }$ . De plus, si f est continue, alors $\operatorname* { l i m } _ { n  + \infty } s _ { n } ( x ) = f ( x )$ uniformément sur R. 

II.5.53. Démontrer le théorème de Wiener suivant. Une fonction 2π-périodique à variation bornée sur [0 , 2π] est continue si et seulement si 

$$
\lim _ {n \to + \infty} \frac {1}{n} \sum_ {k = 1} ^ {n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} = 0.
$$

En conclure qu’une fonction 2π-périodique à variation bornée sur $[ 0 , 2 \pi ]$ telle que $a _ { n } = o \left( n ^ { - 1 } \right)$ est continue. 

II.5.54. Montrer que si la série de Fourier de $f \in L ^ { 1 } \left[ - \pi , \pi \right]$ est lacunaire, autrement dit, si 

$$
f (x) \sim \sum_ {k = 1} ^ {+ \infty} (a _ {n _ {k}} \cos n _ {k} x + b _ {n _ {k}} \sin n _ {k} x)
$$

où $\frac { n _ { k + 1 } } { n _ { k } } \geqslant q > 1$ pour $k \in \mathbb { N } ^ { * }$ , alors $\operatorname* { l i m } _ { n  + \infty } s _ { n } ( x ) = f ( x )$ presque partout. 

II.5.55. Soit f une fonction 2π-périodique sur R, $f \in L ^ { p } [ - \pi , \pi ] , 1 \leqslant p <$ + . Prouver que la suite des moyennes de Cesàro de la série de Fourier de f (voir II.5.40) converge pour la norme L<sup>p</sup>, autrement dit, que 

$$
\lim _ {n \to + \infty} \| \sigma_ {n} - f \| _ {p} = \lim _ {n \to + \infty} \left(\int_ {- \pi} ^ {\pi} | \sigma_ {n} (x) - f (x) | ^ {p} d x\right) ^ {1 / p} = 0.
$$

II.5.56. Soit $\left\{ b _ { n } \right\}$ une suite décroissante convergente vers zéro. Démontrer que $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est uniformément convergente sur [0 , 2π] si et seulement si $\operatorname* { l i m } _ { n \to + \infty } n b _ { n } = 0$ 

II.5.57. Soit $\{ b _ { n } \}$ une suite décroissante convergente vers zéro. Prouver que $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est la série de Fourier d’une fonction continue si et seulement si $\operatorname* { l i m } _ { n \to + \infty } n b _ { n } = 0$ 

II.5.58. Soit $\left\{ b _ { n } \right\}$ une suite décroissante convergente vers zéro. Démontrer que $\sum ^ { + \infty } b _ { n }$ sin nx est la série de Fourier d’une fonction bornée si et seulement si n=1 $n b _ { n } = O ( 1 )$ 

II.5.59. Soit $\{ a _ { n } \}$ une suite décroissante convergente vers zéro telle que 

$$
a _ {n + 1} \leqslant \frac {a _ {n} + a _ {n + 2}}{2}
$$

pour tout $n \in \mathbb { N } ^ { * }$ . Prouver que 

$$
\frac {a _ {0}}{2} + \sum_ {n = 1} ^ {+ \infty} a _ {n} \cos n x
$$

est la série de Fourier d’une fonction positive et intégrable sur $[ - \pi , \pi ]$ . En déduire que la série 

$$
\sum_ {n = 2} ^ {+ \infty} \frac {\cos n x}{\ln n}
$$

est la série de Fourier d’une telle fonction. (Comparer avec le résultat de II.5.23). 

## II.1. Mesure de Lebesgue sur la droite réelle

II.1.1. Pour tout ensemble ${ \textbf { E } } \subset \ \mathbb { R } .$ , on a $m ^ { * } ( \mathbf { E } \cap \mathbf { A } ) \ \leqslant \ m ^ { * } ( \mathbf { A } ) \ = \ 0$ et $m ^ { * } ( \mathbf { E } \setminus \mathbf { A } ) \leqslant m ^ { * } ( \mathbf { E } )$ . Donc, $m ^ { * } ( \mathbf { E } ) \geqslant m ^ { * } ( \mathbf { E } \cap \mathbf { A } ) + m ^ { * } ( \mathbf { E } \setminus \mathbf { A } )$ 

II.1.2. On sait que tout intervalle I est mesurable et que sa mesure de Lebesgue $m ( \mathbf { I } )$ est égale à sa longueur, qui est aussi sa mesure de Jordan I . L’ensemble $\mathbf { S } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n }$ est donc mesurable. On sait aussi que S peut s’écrire d’une infinité de façons sous la forme $\mathbf { S } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { J } _ { n } ,$ où les ${ \bf J } _ { n }$ sont des intervalles fermés deux à deux disjoints. De plus, si $\bigcup _ { n = 1 } ^ { + \infty } \mathbf { J } _ { n } \subset \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n }$ où les ${ \bf J } _ { n }$ sont deux à deux disjoints, alors $\sum _ { n = 1 } ^ { + \infty } | \mathbf { J } _ { n } | \leqslant \sum _ { n = 1 } ^ { + \infty } | \mathbf { I } _ { n } |$ Pour prouver ceci, soit $\varepsilon > 0$ et ${ \bf { I } } _ { n } ^ { \prime }$ un intervalle ouvert de même centre que ${ \mathbf I } _ { n }$ tel que $| \mathbf { I } _ { n } ^ { \prime } | = | \mathbf { I } _ { n } | + 2 ^ { - n } \varepsilon$ Si ${ \bf S } _ { N } = \bigcup _ { k = 1 } ^ { N } { \bf J } _ { k } , { \bf S } _ { N }$ A est alors recouvert par $\bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n } ^ { \prime }$ et, d’après le théorème de Heine-Borel, il existe un sous-recouvrement fini $\bigcup _ { k = 1 } ^ { n _ { N } } \mathbf { I } _ { k } ^ { \prime }$ Donc, pour tout entier strictement positif N, d’après I.7.2, 

$$
\left| \mathbf {S} _ {N} \right| = \sum_ {k = 1} ^ {N} \left| \mathbf {J} _ {k} \right| \leqslant \sum_ {k = 1} ^ {k _ {N}} \left| \mathbf {I} _ {k} ^ {\prime} \right| \leqslant \sum_ {k = 1} ^ {+ \infty} \left| \mathbf {I} _ {k} ^ {\prime} \right| = \sum_ {k = 1} ^ {+ \infty} \left| \mathbf {I} _ {k} \right| + \varepsilon .
$$

(On rappelle que $| \mathbf { A } |$ représente la mesure de Jordan de $\mathbf { A } \subset \mathbb { R } . )$ Ceci montre que $m ( \mathbf { S } ) = \sum _ { k = 1 } ^ { + \infty } \left| \mathbf { J } _ { k } \right|$ et que m(S) ne dépend pas du choix des $\mathbf { J } _ { k }$ . Si E est une union finie d’intervalles fermés disjoints et $\mathbf { E } \subset \mathbf { S }$ , alors $| { \bf E } | \leqslant m ( { \bf S } )$ , ce qui montre que $| \mathbf { S } | _ { * } \leqslant m ( \mathbf { S } )$ . D’autre part, ${ \mathbf { S } } _ { N } = \bigcup _ { k = 1 } ^ { N } { \mathbf { J } } _ { k } \subset { \mathbf { S } }$ et $\{ { \bf S } _ { N } \}$ est une suite d’ensembles élémentaires telle que $| \mathbf { S } _ { N } |$ tend vers $m ( \mathbf { S } )$ lorsque N tend vers $+ \infty$ , ce qui implique $| \mathbf { S } | _ { * } \geqslant m ( \mathbf { S } )$ 

II.1.3. On déduit du résultat du problème précédent et de (2) dans la solution de I.7.3 que 

$$
m \left(\mathbf {S} _ {1} \cup \mathbf {S} _ {2}\right) + m \left(\mathbf {S} _ {1} \cap \mathbf {S} _ {2}\right) \geqslant m \left(\mathbf {S} _ {1}\right) + m \left(\mathbf {S} _ {2}\right).
$$

L’inégalité opposée est visiblement vérifiée lorsque $m ( \mathbf { S } _ { 1 } )$ ou $m ( \mathbf { S } _ { 2 } )$ est infinie. Si les deux sont finies, on pose 

$$
\mathbf {S} _ {1} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {J} _ {n} \quad \text { et } \quad \mathbf {S} _ {2} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime},
$$

où $\left\{ \mathbf { J } _ { n } \right\}$ et $\left\{ \mathbf { J } _ { n } ^ { \prime } \right\}$ sont deux suites d’intervalles fermés deux à deux disjoints, de sorte que 

$$
m (\mathbf {S} _ {1}) = \sum_ {n = 1} ^ {+ \infty} | \mathbf {J} _ {n} | \quad \text { et } \quad m (\mathbf {S} _ {2}) = \sum_ {n = 1} ^ {+ \infty} \left| \mathbf {J} _ {n} ^ {\prime} \right|.
$$

Puisque 

$$
\mathbf {S} _ {1} \cup \mathbf {S} _ {2} = \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} \cup \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} ^ {\prime} \cup \bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} \cup \bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime}
$$

et 

$$
\mathbf {S} _ {1} \cap \mathbf {S} _ {2} \subset \left(\bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} \cap \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} ^ {\prime}\right) \cup \bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} \cup \bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime},
$$

on obtient 

$$
m (\mathbf {S} _ {1} \cup \mathbf {S} _ {2}) \leqslant \left| \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} \cup \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} ^ {\prime} \right| + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n}\right) + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime}\right)
$$

et 

$$
m \left(\mathbf {S} _ {1} \cap \mathbf {S} _ {2}\right) \leqslant \left| \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} \cap \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} ^ {\prime} \right| + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n}\right) + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime}\right).
$$

 En conséquence, d’après I.7.3 et la solution de II.1.2, 

$$
\begin{array}{l} m (\mathbf {S} _ {1} \cup \mathbf {S} _ {2}) + m (\mathbf {S} _ {1} \cap \mathbf {S} _ {2}) \\ \leqslant \left| \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} \right| + \left| \bigcup_ {n = 1} ^ {N} \mathbf {J} _ {n} ^ {\prime} \right| + 2 \left(m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n}\right) + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {J} _ {n} ^ {\prime}\right)\right) \\ = \sum_ {n = 1} ^ {N} | \mathbf {J} _ {n} | + \sum_ {n = 1} ^ {N} | \mathbf {J} _ {n} ^ {\prime} | + 2 \left(\sum_ {n = N + 1} ^ {+ \infty} | \mathbf {J} _ {n} | + \sum_ {n = N + 1} ^ {+ \infty} | \mathbf {J} _ {n} ^ {\prime} |\right). \end{array}
$$

Le dernier terme tendant vers zéro lorsque N tend vers $+ \infty$ on obtient donc l’inégalité opposée. 

II.1.4. Soit $\mathbf { S } _ { 1 } = \bigcup _ { \ldots 1 } ^ { + \infty } \mathbf { I } _ { n } \operatorname { e t } \mathbf { S } _ { 2 } = \bigcup _ { \ldots 1 } ^ { + \infty } \mathbf { I } _ { n } ^ { \prime }$ des recouvrements respectivement de A et B par des intervalles fermés. On a alors $\mathbf { A } \cup \mathbf { B } \subset \mathbf { S } _ { 1 } \cup \mathbf { S } _ { 2 }$ et $\mathbf { A } \cap \mathbf { B } \subset \mathbf { S } _ { 1 } \cap \mathbf { S } _ { 2 }$ Donc, d’après le résultat du problème précédent, 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) + m ^ {*} (\mathbf {A} \cap \mathbf {B}) \leqslant m (\mathbf {S} _ {1} \cup \mathbf {S} _ {2}) + m (\mathbf {S} _ {1} \cap \mathbf {S} _ {2}) = m (\mathbf {S} _ {1}) + m (\mathbf {S} _ {2}).
$$

L’inégalité cherchée s’obtient en prenant la borne inférieure sur tous les recouvrements $\mathbf { S } _ { 1 }$ de A puis la borne inférieure sur tous les recouvrements $\mathbf { S } _ { 2 }$ de B. 

II.1.5. Puisque G est mesurable, la condition de Carathéodory implique 

$$
m ^ {*} (\mathbf {A} \cup \mathbf {B}) = m ^ {*} ((\mathbf {A} \cup \mathbf {B}) \cap \mathbf {G}) + m ^ {*} ((\mathbf {A} \cup \mathbf {B}) \setminus \mathbf {G}) = m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}).
$$

On note que l’on peut remplacer G par tout ensemble mesurable. 

II.1.6. Supposons que $d ( \mathbf { A } , \mathbf { B } ) = \eta > 0$ . L’ensemble 

$$
\mathbf {G} = \bigcup_ {x \in \mathbf {A}} \Big ] x - \frac {\eta}{2}, x + \frac {\eta}{2} \Big [
$$

est alors un ouvert contenant A et disjoint de B. Le résultat cherché est donc une conséquence immédiate du problème précédent. 

II.1.7. On a 

$$
m ^ {*} (\mathbf {B}) \leqslant m ^ {*} (\mathbf {A} \cup \mathbf {B}) \leqslant m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}) = m ^ {*} (\mathbf {B}),
$$

ce qui donne $m ^ { * } ( { \bf A } \cup { \bf B } ) = m ^ { * } ( { \bf B } )$ . Puisque $\mathbf { B } \ = \ ( \mathbf { B } \setminus \mathbf { A } ) \cup ( \mathbf { A } \cap \mathbf { B } )$ et $m ^ { * } ( \mathbf { A } \cap \mathbf { B } ) = 0$ , il s’ensuit que $m ^ { * } ( \mathbf { B } \setminus \mathbf { A } ) = m ^ { * } ( \mathbf { B } )$ 

II.1.8. D’après la condition de Carathéodory, on a 

$$
m ^ {*} (\mathbf {B}) = m ^ {*} (\mathbf {A} \cap \mathbf {B}) + m ^ {*} (\mathbf {B} \setminus \mathbf {A}) = m (\mathbf {A}) + m ^ {*} (\mathbf {B} \setminus \mathbf {A}).
$$

II.1.9. Par additivité de la mesure de Lebesgue m, 

$$
\begin{array}{c} m (\mathbf {A} \cup \mathbf {B}) + m (\mathbf {A} \cap \mathbf {B}) = (m (\mathbf {A} \setminus \mathbf {B}) + m (\mathbf {A} \cap \mathbf {B})) \\ \qquad + (m (\mathbf {B} \setminus \mathbf {A}) + m (\mathbf {A} \cap \mathbf {B})) \\ \qquad = m (\mathbf {A}) + m (\mathbf {B}). \end{array}
$$

II.1.10. D’après la condition de Carathéodory et l’hypothèse du problème, 

$$
m (\mathbf {A} _ {1}) = m ^ {*} (\mathbf {A}) = m ^ {*} (\mathbf {A} \setminus \mathbf {A} _ {1}) + m ^ {*} (\mathbf {A} \cap \mathbf {A} _ {1}) = m ^ {*} (\mathbf {A} \setminus \mathbf {A} _ {1}) + m (\mathbf {A} _ {1}).
$$

Puisque $m ( \mathbf { A } _ { 1 } ) < \infty$ on voit que $m ^ { * } ( \mathbf { A } \setminus \left( \mathbf { A } _ { 1 } \right) = 0 . \mathrm { ~ D ^ { \prime } o { \hat { u } } }$ , d’après II.1.1 et II.1.7, pour tout ensemble B, 

$$
m ^ {*} (\mathbf {B}) = m ^ {*} (\mathbf {B} \setminus \mathbf {A} _ {1}) + m ^ {*} (\mathbf {B} \cap \mathbf {A} _ {1}) = m ^ {*} (\mathbf {B} \setminus \mathbf {A}) + m ^ {*} (\mathbf {B} \cap \mathbf {A}).
$$

La dernière égalité découle du fait que les ensembles $\mathbf { B } \setminus \mathbf { A } _ { 1 }$ et $\mathbf { B } \backslash \mathbf { A } ,$ , de même que les ensembles $\mathbf { B } \cap \mathbf { A } _ { 1 }$ et $\mathbf { B } \cap \mathbf { A }$ ne difèrent que par des ensembles de mesure extérieure nulle. 

II.1.11. Il sufit de considérer le cas $m ^ { * } ( { \bf A } ) < + \infty$ . La définition de la mesure extérieure implique que, étant donné $\varepsilon > 0$ il existe un recouvrement $\bigcup _ { k = 1 } ^ { + \infty } \mathbf { I } _ { k }$ de A tel que $\sum _ { k = 1 } ^ { + \infty } | \mathbf { I } _ { k } | \leqslant m ^ { * } ( \mathbf { A } ) + \frac { \varepsilon } { 2 }$ Si $\mathbf { I } _ { k } ^ { \prime }$ est un intervalle ouvert, de même centre que ${ \mathbf I } _ { k }$ , tel que $| \mathbf { I } _ { k } ^ { \prime } | = | \mathbf { I } _ { k } | + 2 ^ { - k - 1 } \varepsilon$ alors $\mathbf { G } = \bigcup _ { k = 1 } ^ { + \infty } \mathbf { I } _ { k } ^ { \prime }$ est un intervalle ouvert contenant A tel que $m ( \mathbf { G } ) \leqslant \sum _ { k = 1 } ^ { + \infty } | \mathbf { I } _ { k } ^ { \prime } | \leqslant m ^ { * } ( \mathbf { A } ) + \varepsilon$ . Pour démontrer la seconde partie de l’énoncé, on considère, pour $n \in \mathbb { N } ^ { * }$ , un ensemble ouvert ${ \bf G } _ { n }$ contenant A tel que $\begin{array} { r } { m ( \mathbf G _ { n } ) \leqslant m ^ { * } ( \mathbf A ) + \frac { 1 } { n } } \end{array}$ et on pose $\mathbf { A } _ { 2 } = \bigcap _ { n = 1 } \mathbf { G } _ { n }$ 

II.1.12. On montre d’abord que (i) implique (ii). Si $m ( \mathbf { A } ) < + \infty$ , l’implication se déduit alors de II.1.11 et II.1.8. Si $m ( \mathbf { A } ) = + \infty$ alors $\mathbf { A } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ où $\mathbf { A } _ { n } = \mathbf { A } \cap [ - n , n ]$ Puisque $m ( \mathbf { A } _ { n } ) < + \infty$ il existe un ouvert ${ \bf G } _ { n }$ tel que ${ \bf A } _ { n } ~ \subset ~ { \bf G } _ { n }$ et $m ( \mathbf { G } _ { n } \setminus \mathbf { A } _ { n } ) \ < \ \frac { \varepsilon } { 2 ^ { n } }$ Si $\mathbf { G } \ = \ \bigcup _ { n = 1 } ^ { + \infty } \mathbf { G } _ { n }$ alors $\textbf { A } \subset \textbf { G }$ et G $\mathbf { A } \subset \bigcup _ { n = 1 } ^ { + \infty } ( \mathbf { G } _ { n } \setminus \mathbf { A } _ { n } )$ En conséquence, $m ( \mathbf { G } \setminus \mathbf { A } ) \ \leqslant \ \sum _ { n = 1 } ^ { + \infty } { \frac { \varepsilon } { 2 ^ { n } } } \ = \ \varepsilon$ Pour voir que (iii) se déduit de (ii), il sufit de procéder comme dans la solution du second énoncé de II.1.11. Si (iii) est vérifié, l’ensemble $\mathbf { A } = \mathbf { U } \setminus ( \mathbf { U } \setminus \mathbf { A } )$ est alors mesurable comme diférence de deux ensembles mesurables (voir II.1.1). Les trois premières conditions sont donc équivalentes. 

Pour voir que (i) implique (iv), on note que si A est mesurable, il en est de même de $\mathbf { A } ^ { c }$ . D’après (ii), il existe un ouvert $\mathrm { ~ \bf ~ G ~ } \supset \mathrm { ~ \bf ~ A ~ } ^ { c }$ tel que $m ^ { * } ( \mathbf { G } \setminus \mathbf { A } ^ { c } ) \ < \ \varepsilon$ . Donc, $\mathbf { F } = \mathbb { R } \setminus \mathbf { G }$ est un sous-ensemble fermé de A et $m ^ { * } ( \mathbf { A } \setminus \mathbf { F } ) = m ^ { * } ( \mathbf { G } \setminus \mathbf { A } ^ { c } ) < \varepsilon$ Pour prouver que (iv) implique (v), on prend, pour $n \in \mathbb { N } ^ { * }$ , un fermé $\mathbf { F } _ { n } \subset \mathbf { A }$ tel que $\begin{array} { r } { m ^ { * } ( { \bf A } \backslash { \bf F } _ { n } ) < \frac { 1 } { n } } \end{array}$ et on pose $\mathbf { V } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { F } _ { n }$ V est alors un $\mathcal { F } _ { \sigma ^ { - } } \mathrm { s o u s - e n s e m b l e }$ de A et, puisque $\begin{array} { r } { m ^ { * } ( \mathbf { A } \setminus \mathbf { V } ) < \frac { 1 } { n } } \end{array}$ pour tout $n \in \mathbb { N } ^ { * }$ , on obtient $m ^ { * } ( \mathbf { A } \setminus \mathbf { V } ) = 0$ . Finalement, si (v) est vérifié, A est alors mesurable comme somme de deux ensembles mesurables. Les conditions (i), (iv) et (v) sont donc aussi équivalentes. 

II.1.13. On suppose d’abord que A est mesurable. Puisque $m ( \mathbf { A } ) < + \infty .$ étant donné $\varepsilon > 0 .$ il existe un recouvrement dénombrable de A par des intervalles ouverts ${ \mathbf I } _ { n }$ tel que $\sum _ { n = 1 } ^ { + \infty } \left| \mathbf { I } _ { n } \right| < m ( \mathbf { A } ) + { \frac { \varepsilon } { 2 } }$ et tel qu’il existe N pour lequel $\sum _ { n = N + 1 } ^ { + \infty } \left| \mathbf { I } _ { n } \right| < \frac { \varepsilon } { 2 }$ On voit, en prenant $\mathbf { W } = \bigcup _ { n = 1 } ^ { N } \mathbf { I } _ { n }$ , que 

$$
m (\mathbf {W} \triangle \mathbf {A}) \leqslant m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {I} _ {n} \setminus \mathbf {A}\right) + m \left(\bigcup_ {n = N + 1} ^ {+ \infty} \mathbf {I} _ {n}\right) <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon .
$$

On prouve maintenant que la condition est aussi sufisante. Étant donné $\varepsilon > 0$ , il existe une union finie W d’intervalles ouverts telle que 

$$
m ^ {*} (\mathbf {W} \triangle \mathbf {A}) <   \frac {\varepsilon}{3}.
$$

Par définition de la mesure extérieure de Lebesgue, il existe un recouvrement dénombrable de A  W par des intervalles ouverts ${ \bf J } _ { n }$ tels que 

$$
\sum_ {n = 1} ^ {+ \infty} | \mathbf {J} _ {n} | <   m ^ {*} (\mathbf {A} \setminus \mathbf {W}) + \frac {\varepsilon}{3} <   \frac {2 \varepsilon}{3}.
$$

L’ensemble $\mathbf { G } = \mathbf { W } \cup \bigcup _ { n = 1 } ^ { + \infty } \mathbf { J } _ { n }$ est un ouvert contenant A et 

$$
m ^ {*} (\mathbf {G} \setminus \mathbf {A}) \leqslant m ^ {*} (\mathbf {W} \setminus \mathbf {A}) + m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {J} _ {n}\right) <   \frac {\varepsilon}{3} + \frac {2 \varepsilon}{3} = \varepsilon .
$$

D’après la proposition (ii) du problème précédent, l’ensemble A est mesurable. 

II.1.14. 

(a) Si A est mesurable, alors clairement $m _ { * } ( \mathbf { A } ) \geqslant m ( \mathbf { A } ) = m ^ { * } ( \mathbf { A } )$ . Donc si $m ( \mathbf { A } ) = + \infty$ , le résultat est prouvé. Si $m ( \mathbf { A } ) < + \infty$ , étant donné $\varepsilon > 0$ il existe alors une collection dénombrable d’intervalles fermés ${ \mathbf I } _ { n }$ telle que 

$$
\mathbf {A} \subset \bigcup_ {n = 1} ^ {+ \infty} \mathbf {I} _ {n} \quad \text { et } \quad \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | <   m ^ {*} (\mathbf {A}) + \varepsilon .
$$

Donc, si $\mathbf { B } \subset \mathbf { A }$ et B est mesurable, alors $m ( \mathbf { B } ) \leqslant m ^ { * } ( \mathbf { A } ) + \varepsilon$ . Il s’ensuit que $m _ { * } ( \mathbf { A } ) \leqslant m ^ { * } ( \mathbf { A } )$ 

(b) D’après le résultat de II.1.11, il existe un ensemble mesurable ${ \bf A } _ { 2 }$ tel que $\mathbf { I } \setminus \mathbf { A } \subset \mathbf { A } _ { 2 }$ et $m ( \mathbf { A } _ { 2 } ) = m ^ { * } ( \mathbf { I } \setminus \mathbf { A } )$ . Donc, 

$$
| \mathbf {I} | = m (\mathbf {I} \setminus \mathbf {A} _ {2}) + m (\mathbf {A} _ {2}) = m (\mathbf {I} \setminus \mathbf {A} _ {2}) + m ^ {*} (\mathbf {I} \setminus \mathbf {A}).
$$

Puisque $\mathbf { I } \setminus \mathbf { A } _ { 2 }$ est un sous-ensemble mesurable de A, on obtient 

$$
| \mathbf {I} | \leqslant m _ {*} (\mathbf {A}) + m ^ {*} (\mathbf {I} \setminus \mathbf {A}).
$$

On prouve maintenant que l’inégalité opposée est aussi vérifiée. Si B est un sous-ensemble mesurable de A, alors $\mathbf { I } \backslash \mathbf { A } \subset \mathbf { I } \backslash \mathbf { B }$ et, en conséquence, $m ^ { * } ( \mathbf { I } \setminus \mathbf { A } ) \leqslant m ^ { * } ( \mathbf { I } \setminus \mathbf { B } ) = m ( \mathbf { I } ) - m ( \mathbf { B } )$ la dernière égalité provenant de II.1.8. En prenant la borne supérieure sur tous les ensembles mesurables $\mathbf { B } \subset \mathbf { A }$ , on obtient $| \mathbf { I } | \leqslant m _ { * } ( \mathbf { A } ) + m ^ { * } ( \mathbf { I } \setminus \mathbf { A } )$ 

(c) Par définition de la mesure intérieure de Lebesgue, pour $n \in \mathbb { N } ^ { * }$ , il existe un ensemble mesurable $\mathbf { B } _ { n } \subset \mathbf { A }$ tel que $\begin{array} { r } { m _ { * } ( { \bf A } ) - \frac { 1 } { n } < m ( { \bf B } _ { n } ) } \end{array}$ . Puisque $\bigcup _ { n = 1 } \mathbf { B } _ { n } \subset \mathbf { A }$ on a 

$$
m _ {*} (\mathbf {A}) - \frac {1}{n} <   m (\mathbf {B} _ {n}) \leqslant m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {B} _ {n}\right) \leqslant m _ {*} (\mathbf {A}).
$$

Il s’ensuit que 

$$
m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {B} _ {n}\right) = m _ {*} (\mathbf {A}) = m ^ {*} (\mathbf {A}),
$$

la dernière égalité étant notre hypothèse. La mesurabilité de A se déduit alors de II.1.10. 

(d) On a 

$$
\begin{array}{l} m _ {*} (\mathbf {A} \cup \mathbf {C}) + m _ {*} (\mathbf {A} \cap \mathbf {C}) \\ \quad \geqslant \sup \left\{m (\mathbf {B} \cup \mathbf {D}): \mathbf {B}, \mathbf {D} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A}, \mathbf {D} \subset \mathbf {C} \right\} \\ \quad + \sup \left\{m (\mathbf {B} \cap \mathbf {D}): \mathbf {B}, \mathbf {D} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A}, \mathbf {D} \subset \mathbf {C} \right\} \\ \quad \geqslant \sup \left\{m (\mathbf {B} \cup \mathbf {D}) + m (\mathbf {B} \cap \mathbf {D}): \mathbf {B}, \mathbf {D} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A}, \mathbf {D} \subset \mathbf {C} \right\} \\ = \sup \left\{m (\mathbf {B}) + m (\mathbf {D}): \mathbf {B}, \mathbf {D} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A}, \mathbf {D} \subset \mathbf {C} \right\} \\ = \sup \left\{m (\mathbf {B}): \mathbf {B} \in \mathfrak {M}, \mathbf {B} \subset \mathbf {A} \right\} + \sup \left\{m (\mathbf {D}): \mathbf {D} \in \mathfrak {M}, \mathbf {D} \subset \mathbf {C} \right\} \\ = m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {C}). \end{array}
$$

(e) La proposition (d) implique, par récurrence, que si les ensembles $\mathbf { A } _ { n }$ $( n = 1 , 2 , \ldots , N )$ sont deux à deux disjoints, alors 

$$
m _ {*} \left(\bigcup_ {n = 1} ^ {N} \mathbf {A} _ {n}\right) \geqslant \sum_ {n = 1} ^ {N} m _ {*} (\mathbf {A} _ {n}).
$$

En conséquence, 

$$
m _ {*} \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) \geqslant m _ {*} \left(\bigcup_ {n = 1} ^ {N} \mathbf {A} _ {n}\right) \geqslant \sum_ {n = 1} ^ {N} m _ {*} (\mathbf {A} _ {n})
$$

et on obtient le résultat cherché en faisant tendre N vers $+ \infty$ 

Par définition de la mesure intérieure de Lebesgue, étant donné $\varepsilon > 0 ,$ , il existe un ensemble mesurable $\mathbf { B } \subset \mathbf { A } \cup \mathbf { M }$ tel que $m _ { * } ( \mathbf { A } \cup \mathbf { M } ) - \varepsilon < m ( \mathbf { B } )$ Donc, 

$$
m _ {*} (\mathbf {A} \cup \mathbf {M}) - \varepsilon <   m (\mathbf {B}) = m (\mathbf {B} \setminus \mathbf {M}) \leqslant m _ {*} (\mathbf {A})
$$

car $\mathbf { B } \setminus \mathbf { M } \subset \mathbf { A } .$ 

II.1.15. Il est évident que la condition est nécessaire. Pour montrer qu’elle est aussi sufisante, il sufit d’appliquer le résultat du problème précédent. 

II.1.16. [M. Machover, Amer. Math. Monthly, 74(1967), 1080-1081]. Supposons d’abord qu’il existe des ensembles mesurables ${ \bf A } _ { 1 }$ et ${ \bf B } _ { 1 }$ tels que $\mathbf { A } \subset \mathbf { A } _ { 1 }$ $\mathbf { B } \subset \mathbf { B } _ { 1 }$ et $m ( { \bf A } _ { 1 } \cap { \bf B } _ { 1 } ) = 0$ Par définition de la mesure extérieure de Lebesgue, étant donné $\varepsilon > 0$ , il existe un ouvert G tel que $\mathbf { A } \cup \mathbf { B } \subset \mathbf { G }$ et 

$$
m (\mathbf {G}) <   m ^ {*} (\mathbf {A} \cup \mathbf {B}) + \varepsilon .
$$

Puisque $\mathbf { A } \subset \mathbf { G } \cap \mathbf { A } _ { 1 }$ et $\mathbf { B } \subset \mathbf { G } \cap \mathbf { B } _ { 1 }$ , on a 

$$
\begin{array}{c} m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}) \leqslant m (\mathbf {G} \cap \mathbf {A} _ {1}) + m (\mathbf {G} \cap \mathbf {B} _ {1}) = m (\mathbf {G} \cap (\mathbf {A} _ {1} \cup \mathbf {B} _ {1})) \\ \leqslant m (\mathbf {G}) <   m ^ {*} (\mathbf {A} \cup \mathbf {B}) + \varepsilon \leqslant m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}) + \varepsilon . \end{array}
$$

En faisant tendre ε vers 0, on voit que $m ^ { * } ( \mathbf { A } \cup \mathbf { B } ) = m ^ { * } ( \mathbf { A } ) + m ^ { * } ( \mathbf { B } )$ 

Supposons maintenant que $m ^ { * } ( \mathbf { A } \cup \mathbf { B } ) = m ^ { * } ( \mathbf { A } ) + m ^ { * } ( \mathbf { B } )$ . D’après le résultat de II.1.11, il existe des ${ \mathcal { G } } _ { \delta } .$ -ensembles ${ \bf A } _ { 1 }$ et $\mathbf { B } _ { 1 }$ tels que $\mathbf { A } \subset \mathbf { A } _ { 1 } , \mathbf { B } \subset \mathbf { B } _ { 1 }$ et $m ( \mathbf { A } _ { 1 } ) = m ^ { * } ( \mathbf { A } ) , m ( \mathbf { B } _ { 1 } ) = m ^ { * } ( \mathbf { B } )$ . Nous allons prouver que $m ( { \bf A } _ { 1 } \cap { \bf B } _ { 1 } ) = 0$ En efet, si $m ( { \bf A } _ { 1 } \cap { \bf B } _ { 1 } ) > 0$ , on obtient en utilisant II.1.9 

$$
\begin{array}{c} m ^ {*} (\mathbf {A} \cup \mathbf {B}) = m ^ {*} (\mathbf {A}) + m ^ {*} (\mathbf {B}) = m (\mathbf {A} _ {1}) + m (\mathbf {B} _ {1}) \\ = m (\mathbf {A} _ {1} \cup \mathbf {B} _ {1}) + m (\mathbf {A} _ {1} \cap \mathbf {B} _ {1}) \\ > m (\mathbf {A} _ {1} \cup \mathbf {B} _ {1}) \geqslant m ^ {*} (\mathbf {A} \cup \mathbf {B}), \end{array}
$$

contradiction. On remarquera que le théorème prouvé ici généralise les résultats de II.1.5 et II.1.6. 

II.1.17. [M. Machover, Amer. Math. Monthly, 74(1967), 1080-1081]. Par définition de la mesure intérieure de Lebesgue (voir II.1.14), étant donné $\varepsilon > 0$ , il existe un ensemble mesurable $\mathbf { C } \subset \mathbf { A } \cup \mathbf { B }$ tel que $m _ { * } ( { \mathbf { A } } \cup { \mathbf { B } } ) - \varepsilon < m ( { \mathbf { C } } )$ D’après le résultat du problème précédent, il existe des ensembles mesurables ${ \bf A } _ { 1 }$ et $\mathbf { B } _ { 1 }$ tels que $\mathbf { A } \subset \mathbf { A } _ { 1 } , \mathbf { B } \subset \mathbf { B } _ { 1 }$ et $m ( { \bf A } _ { 1 } \cap { \bf B } _ { 1 } ) = 0$ On obtient donc, en utilisant II.1.14(d), 

$$
\begin{array}{c} m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {B}) - \varepsilon \leqslant m _ {*} (\mathbf {A} \cup \mathbf {B}) - \varepsilon <   m (\mathbf {C}) \\ = m (\mathbf {C} \cap (\mathbf {A} _ {1} \cup \mathbf {B} _ {1})) \\ = m (\mathbf {C} \cap \mathbf {A} _ {1}) + m (\mathbf {C} \cap \mathbf {B} _ {1}). \end{array}
$$

Puisque $\mathbf { C } \cap \mathbf { A } _ { 1 } \subset ( \mathbf { A } \cup \mathbf { B } ) \cap \mathbf { A } _ { 1 } = \mathbf { A } \cup ( \mathbf { B } \cap \mathbf { A } _ { 1 } ) \subset \mathbf { A } \cup ( \mathbf { B } _ { 1 } \cap \mathbf { A } _ { 1 } )$ , on a $m ( \mathbf { C } \cap \mathbf { A } _ { 1 } ) \leqslant m _ { * } ( \mathbf { A } \cup ( \mathbf { B } _ { 1 } \cap \mathbf { A } _ { 1 } ) )$ . De même, $m ( \mathbf { C } \cap \mathbf { B } _ { 1 } ) \leqslant m _ { * } ( \mathbf { B } \cup ( \mathbf { B } _ { 1 } \cap \mathbf { A } _ { 1 } ) )$ Il s’ensuit alors que 

$$
\begin{array}{l} m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {B}) - \varepsilon \leqslant m _ {*} (\mathbf {A} \cup \mathbf {B}) - \varepsilon \\ \quad <   m _ {*} (\mathbf {A} \cup (\mathbf {B} _ {1} \cap \mathbf {A} _ {1})) + m _ {*} (\mathbf {B} \cup (\mathbf {B} _ {1} \cap \mathbf {A} _ {1})) \\ \quad = m _ {*} (\mathbf {A}) + m _ {*} (\mathbf {B}), \end{array}
$$

la dernière égalité se déduisant de II.1.14(f ). 

II.1.18. On pose $\mathbf { B } _ { 1 } = \mathbf { A } _ { 1 }$ et $\mathbf { B } _ { n } = \mathbf { A } _ { n } \setminus \mathbf { A } _ { n - 1 }$ pour $n \geqslant 2$ . Les ensembles $\mathbf { B } _ { n }$ sont alors mesurables et deux à deux disjoints et, pour tout $N \in \mathbb { N } ^ { * }$ , on a $\bigcup _ { n = 1 } ^ { N } \mathbf { A } _ { n } = \bigcup _ { n = 1 } ^ { N } \mathbf { B } _ { n } { \mathrm { ~ e t ~ } } \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { B } _ { n } . \mathrm { ~ D ^ { \prime } o i } ,$ 

$$
\begin{array}{c} m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {B} _ {n}\right) = \sum_ {n = 1} ^ {+ \infty} m (\mathbf {B} _ {n}) \\ = \lim _ {N \to + \infty} \sum_ {n = 1} ^ {N} m (\mathbf {B} _ {n}) = \lim _ {N \to + \infty} m (\mathbf {A} _ {N}). \end{array}
$$

II.1.19. On peut, sans perte de généralité, supposer que $m ( \mathbf { A } _ { 1 } )$ est finie. $\mathrm { O n }$ obtient, en utilisant la formule de De Morgan, les résultats de II.1.8 et du 

problème précédent 

$$
\begin{array}{c} m (\mathbf {A} _ {1}) - m \left(\bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = m \left(\mathbf {A} _ {1} \setminus \bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = m \left(\bigcup_ {n = 1} ^ {+ \infty} (\mathbf {A} _ {1} \setminus \mathbf {A} _ {n})\right) \\ = \lim _ {n \to + \infty} m (\mathbf {A} _ {1} \setminus \mathbf {A} _ {n}) = m (\mathbf {A} _ {1}) - \lim _ {n \to + \infty} m (\mathbf {A} _ {n}). \end{array}
$$

Pour montrer que l’hypothèse $m ( \mathbf { A } _ { k } ) < + \infty$ pour au moins un k est essentielle, on peut considérer $\mathbf { A } _ { n } = \ln , + \infty [ , n \in \mathbb { N } ^ { * }$ 

II.1.20. 

(a) Les ensembles $\mathbf { B } _ { k } = \bigcap _ { n = k } ^ { + \infty } \mathbf { A } _ { n }$ vérifient $\mathbf { B } _ { k } \subset \mathbf { B } _ { k + 1 }$ . Donc, d’après II.1.18, 

$$
m \left(\varliminf_ {n \to + \infty} \mathbf {A} _ {n}\right) = m \left(\bigcup_ {k = 1} ^ {+ \infty} \mathbf {B} _ {k}\right) = \lim _ {k \to + \infty} m (\mathbf {B} _ {k}) \leqslant \varliminf_ {k \to + \infty} m (\mathbf {A} _ {k}),
$$

la dernière inégalité provenant, par exemple, de II.4.14(a) (vol. I). 

(b) Ceci s’obtient en procédent comme en (a) et en utilisant II.1.19. 

II.1.21. 

(a) Si, par exemple, $\left\{ \mathbf { A } _ { n } \right\}$ est une suite croissante d’ensembles, alors pour tout k, $\bigcup _ { n = k } ^ { + \infty } \mathbf { A } _ { n } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ . Donc, $\operatorname* { l i m } _ { n  + \infty } \mathbf { A } _ { n } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ De plus, puisque $\bigcup _ { n = k } ^ { + \infty } \mathbf { A } _ { n } = \mathbf { A } _ { k }$ on voit que lim $\mathbf { A } _ { n } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ <sup>n</sup>→<sup>+</sup>∞ 

(b) Par monotonie de la mesure extérieure de Lebesgue, chacun des ${ \bf A } _ { n }$ est de mesure finie et les résultats de II.1.20(a) et (b) s’appliquent. Donc, 

$$
\varliminf_ {n \to + \infty} m (\mathbf {A} _ {n}) \geqslant m (\lim _ {n \to + \infty} \mathbf {A} _ {n}) \geqslant \varlimsup_ {n \to + \infty} m (\mathbf {A} _ {n}).
$$

II.1.22. On a 

$$
m (\mathbf {A}) = 1 - m \big ([ 0, 1 ] \setminus \mathbf {A} \big) = 1 - \left(\frac {\alpha}{2} + 2 \frac {\alpha}{2 ^ {3}} + 2 ^ {2} \frac {\alpha}{2 ^ {5}} + \dots\right) = 1 - \alpha .
$$

II.1.23. On divise [0 , 1] en dix intervalles de même longueur et on enlève l’intervalle ]0,7 ; 0,8[. À la seconde étape, on divise chacun des neuf intervalles restants $[ 0 , 1 ; 0 , 2 ] , . . . , [ 0 , 6 ; 0 , 7 ] , [ 0 , 8 ; 0 , 9 ] , [ 0 , 9 ; 1 ]$ en dix intervalles de même longueur et on enlève les intervalles ouverts $] 0 , 0 7 ; 0 , 0 8 [ , . . . , ] 0 , 6 7 ; 0 , 6 8 [ ,$ $] 0 , 8 7 ; 0 , 8 8 [ , \ ] 0 , 9 7 ; 0 , 9 8 [$ En poursuivant cette procédure, on retire à la $n \mathrm { - }$ ième étape $9 ^ { n - 1 }$ intervalles ouverts de longueur $\frac { 1 } { 1 0 ^ { n } }$ . On remarque que si $] a _ { i } , b _ { i } [$ $( i \in \mathbb { N } ^ { * } )$ est la suite d’intervalles enlevés, alors 

$$
\mathbf {A} = [ 0, 1 ] \setminus \bigcup_ {i = 1} ^ {+ \infty} ] a _ {i}, b _ {i} [.
$$

Donc, 

$$
m ([ 0, 1 ] \setminus \mathbf {A}) = \frac {1}{1 0} + 9 \frac {1}{1 0 ^ {2}} + 9 ^ {2} \frac {1}{1 0 ^ {3}} + \dots + 9 ^ {n - 1} \frac {1}{1 0 ^ {n}} + \dots = 1
$$

et $m ( \mathbf { A } ) = 0$ . On remarquera que l’ensemble A est parfait et nulle part dense. 

II.1.24. On a 

$$
\mathbf {B} = \bigcup_ {n \in \mathbb {Z}} \left(\mathbf {B} \cap [ n, n + 1 ]\right)
$$

et l’ensemble ${ \bf B } \cap [ n , n + 1 ]$ est obtenu par translation de l’ensemble A défini au problème précédent, autrement dit, $\mathbf { B } \cap [ n , n + 1 ] = \mathbf { A } + n = \{ x + n : x \in \mathbf { A } \}$ Puisque la mesure de Lebesgue est invariante par translation, on déduit du résultat du problème précédent que $m ( { \bf B } ) = 0$ 

II.1.25. On divise l’intervalle $[ 0 , 1 ]$ en quatre intervalles de même longueur, on enlève les deux intervalles ouverts $\begin{array} { r } { \ ] { \frac { 1 } { 4 } } , { \frac { \bar { 1 } } { 2 } } \Big [ \operatorname { e t } \Big ] { \frac { 3 } { 4 } } , 1 \Big [ } \end{array}$ et on note ${ \bf A } _ { 1 }$ la réunion des deux intervalles fermés restants. Clairement, l’ensemble ${ \bf A } _ { 1 }$ contient tous les éléments de [0 , 1] dont le développement binaire admet un 0 comme second chifre après la virgule. $\mathrm { \AA }$ la seconde étape, on divise chacun des deux intervalles fermés restants en quatre intervalles de même longueur, on enlève les quatre intervalles $] \textstyle { \frac { 1 } { 4 ^ { 2 } } } , \textstyle { \frac { 2 } { 4 ^ { 2 } } } \bigl [ , \hat { \mathrm { ~ ] ~ } } \frac { 3 } { 4 ^ { 2 } } , \frac { 4 } { 4 ^ { 2 } } \bigl [ , \hat { \mathrm { ~ ] ~ } } \frac { 9 } { 4 ^ { 2 } } , \frac { 1 0 } { 4 ^ { 2 } } \bigl [ , \hat { \mathrm { ~ ] ~ } } \frac { 1 1 } { 4 ^ { 2 } } , \frac { 1 2 } { 4 ^ { 2 } } \bigl [$ et on note $\mathbf { A } _ { 2 }$ la réunion des quatre intervalles fermés restants. L’ensemble ${ \bf A } _ { 2 }$ contient donc tous les éléments de [0 , 1] dont le développement binaire admet un 0 en seconde et quatrième position après la virgule. En poursuivant le procédé, on obtient à la n-ième étape l’ensemble ${ \bf A } _ { n }$ formé de $2 ^ { n }$ intervalles fermés, chacun de longueur $4 ^ { - n }$ . Il est évident que 

$$
\mathbf {A} _ {1} \supset \mathbf {A} _ {2} \supset \dots \supset \mathbf {A} _ {n} \supset \dots
$$

et 

$$
\mathbf {A} = \bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}.
$$

Puisque $m ( \mathbf { A } _ { n } ) = 2 ^ { n } \times 4 ^ { - n } = 2 ^ { - n }$ , l’ensemble A est de mesure de Lebesgue nulle. 

II.1.26. On note $\mathbf { A } _ { i }$ l’ensemble des points de $[ 0 , 1 ]$ admettant des développements décimaux contenant le chifre i, $i \in \{ 1 , 2 , \ldots , 9 \}$ . L’ensemble A des points de [0 , 1] admettant des développements décimaux contenant tous les chifres $1 , 2 , \ldots , 9$ est alors l’intersection $\bigcap _ { i = 1 } ^ { 9 } \mathbf { A } _ { i }$ . D’après le résultat de II.1.23, $m \big ( [ 0 , 1 ] \setminus \mathbf { A } _ { i } \big ) = 0$ et on obtient donc m $\left( [ 0 , 1 ] \setminus \bigcap _ { i = 1 } ^ { 9 } \mathbf { A } _ { i } \right) = 0 .$ , d’où $m ( \mathbf { A } ) = 1$ 

II.1.27. Soit A l’ensemble considéré. A est contenu dans chacun des ensembles ${ \bf A } _ { n }$ définis comme suit. On divise l’intervalle $[ 0 , 1 ]$ en mille intervalles de même longueur, on enlève l’intervalle ]0,222 ; 0,223[ et on note ${ \bf A } _ { 1 }$ la réunion des 999 intervalles fermés restants. On divise alors chacun des intervalles restants en mille intervalles de même longueur et on enlève les intervalles de la forme $] 0 , d _ { 1 } d _ { 2 } d _ { 3 } 2 2 2 ; 0 , d _ { 1 } d _ { 2 } d _ { 3 } 2 2 3 [ $ On obtient de cette façon l’ensemble ${ \bf A } _ { 2 }$ comme union des $9 9 9 ^ { 2 }$ intervalles fermés restants. En poursuivant le procédé, on obtient une suite d’ensembles $\left\{ \mathbf { A } _ { n } \right\}$ , où $\mathbf { A } _ { n }$ est l’union de $9 9 9 ^ { n }$ intervalles fermés, chacun de longueur $1 0 ^ { - 3 n }$ et 

$$
\mathbf {A} = \bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}.
$$

Puisque $\left\{ \mathbf { A } _ { n } \right\}$ est une suite décroissante, d’après II.1.17, on a 

$$
m (\mathbf {A}) = \lim _ {n \rightarrow + \infty} m (\mathbf {A} _ {n}) = \lim _ {n \rightarrow + \infty} \left(\frac {9 9 9}{1 0 0 0}\right) ^ {n} = 0.
$$

II.1.28. On a 

$$
\begin{array}{r} \mathbf {A} = \biggr ] - \frac {1}{2 0}, \frac {1}{9} + \frac {1}{2 0} \biggl [ \cup \biggr ] \frac {2}{9} - \frac {1}{2 0}, \frac {1}{3} + \frac {1}{2 0} \biggl [ \cup \biggr ] \frac {2}{3} - \frac {1}{2 0}, \frac {7}{9} + \frac {1}{2 0} \biggl [ \\ \cup \biggr ] \frac {8}{9} - \frac {1}{2 0}, 1 + \frac {1}{2 0} \biggl [ \end{array}
$$

et $m ( { \bf A } ) = { \frac { 3 8 } { 4 5 } } .$ 

II.1.29. Soit $\textbf { A } \subset [ a , b ]$ . La fonction $f ( x ) = m { \big ( } [ a , x ] \cap \mathbf { A } { \big ) }$ est croissante, continue et $f ( a ) = 0 , f ( b ) = p$  . Le résultat se déduit donc de la propriété des valeurs intermédiaires. 

II.1.30. Si A est un ensemble borné, le résultat est contenu dans le problème précédent. Si A n’est pas borné, on pose $\mathbf { A } _ { n } = \mathbf { A } \cap [ - n , n ] \ ( n \in \mathbb { N } ^ { * } )$ et on obtient $m ( \mathbf { A } ) = \operatorname* { l i m } _ { n  + \infty } m ( \mathbf { A } _ { n } )$ (voir II.1.18). Donc, pour $q < m ( \mathbf { A } )$ il existe N tel que $m ( { \bf A } _ { N } ) > q$ et on peut appliquer le résultat du problème précédent. 

II.1.31. Nous allons utiliser dans la démonstration le théorème de Cantor-Bendixson qui afirme que tout ensemble fermé $\mathbf { A } \subset \mathbb { R }$ est l’union d’un ensemble parfait P et d’un ensemble dénombrable C. Pour démontrer le théorème de Cantor-Bendixson, on définit 

$$
\mathbf {P} = \left\{x \in \mathbb {R}: x \text {   est   un   point   de   condensation   de   } \mathbf {A} \right\}.
$$

On se souvient que x est un point de condensation de A si tout voisinage de x contient une infinité non dénombrable de points de A. Il est clair que chaque point de condensation de A est un point d’accumulation de A. Donc, $\mathbf { P } \subset \mathbf { A }$ et $\mathbf { A } = \mathbf { P } \cup ( \mathbf { A } \setminus \mathbf { P } )$ . Si $x \in \mathbf { A } \setminus \mathbf { P }$ , il existe alors un intervalle ouvert U à extrémités rationnelles contenant x tel que $\mathbf { A } \cap \mathbf { U }$ soit dénombrable. En conséquence, $\mathbf { C } = \mathbf { A } \times \mathbf { P }$ est un ensemble dénombrable. On montre maintenant que P est parfait, autrement dit, que cet ensemble est égal à l’ensemble de ses points d’accumulation. Soit $x \in \mathbf { P }$ et soit U un voisinage de x. Alors U A est non dénombrable et U C est dénombrable. Donc $\mathbf { U } \cap \mathbf { P } = ( \mathbf { U } \cap \mathbf { A } ) \cap ( \mathbf { U } \cap \mathbf { C } ) ^ { c }$ n’est pas dénombrable et x est un point d’accumulation de P. Pour voir que P est fermé, on prend $z \in \mathbf { P } ^ { c }$ . Alors z admet un voisinage V tel que $\mathbf { V } \cap \mathbf { A }$ soit dénombrable. S’il existe $y \in \mathbf { V } \cap \mathbf { P }$ alors $\mathbf { V } \cap \mathbf { A }$ serait non dénombrable. Contradiction. Ceci montre que $\mathbf { P } ^ { c }$ est un ensemble ouvert. 

On se tourne maintenant vers la démonstration de notre énoncé. On dé- duit du problème précédent qu’il existe un ensemble mesurable $\mathbf { B } \subset \mathbf { A }$ tel que $m ( \mathbf { B } ) = q ^ { \prime } < q < m ( \mathbf { A } )$ . De plus, d’après II.1.12(iv), il existe un ensemble fermé $\mathbf { F } \subset \mathbf { B }$ tel que $m ( \mathbf { B } \setminus \mathbf { F } ) = q - q ^ { \prime }$ . Donc, $m ( \mathbf { F } ) = q$ et le résultat cherché découle du théorème de Cantor-Bendixson. 

II.1.32. Le résultat découlera du problème précédent si on prouve que tout ensemble parfait non vide a la puissance du continu. Soit P un tel ensemble, c’est-à-dire un ensemble fermé sans point isolé. Si on pose $\begin{array} { r } { \mathbf { G } _ { n } = \left\{ x \in \mathbb { R } : \mathrm { d i s t } ( x , \mathbf { P } ) < \frac { 1 } { n } \right\} , n \in \mathbb { N } ^ { * } } \end{array}$ , alors 

$$
\mathbf {P} = \bigcap_ {n = 1} ^ {+ \infty} \mathbf {G} _ {n}.
$$

P contient au moins deux points que l’on note $x _ { 0 }$ et $x _ { 1 }$ . On choisit à la première étape deux intervalles ouverts disjoints $\mathbf { I } _ { 0 }$ et ${ \bf I } _ { 1 }$ contenant respectivement $x _ { 0 }$ et $x _ { 1 }$ et des sous-intervalles fermés $\mathbf { J } _ { 0 } \subset \mathbf { I } _ { 0 }$ et $\mathbf { J } _ { 1 } \subset \mathbf { I } _ { 1 }$ , tous deux de longueur respective strictement inférieure à 1 et tels que ${ \bf J } _ { 0 } \subset { \bf G } _ { 1 } , { \bf J } _ { 1 } \subset { \bf G } _ { 1 }$ . On choisit à la deuxième étape des intervalles ouverts disjoints I00, $\mathbf { I } _ { 0 1 } \subset \mathbf { J } _ { 0 }$ et $\mathbf { I } _ { 1 0 } , \mathbf { I } _ { 1 1 } \subset \mathbf { J } _ { 1 }$ et des sous-intervalles fermés ${ \bf J } _ { 0 0 } , { \bf J } _ { 0 1 } , { \bf J } _ { 1 0 } , { \bf J } _ { 1 1 }$ tous de longueur respective strictement inférieure $\begin{array} { r } { \mathrm { ~ \dot { ~ a ~ } ~ } \frac { 1 } { 2 } } \end{array}$ et tels que 

$$
\mathbf {J} _ {0 0}, \mathbf {J} _ {0 1} \subset \mathbf {G} _ {2} \cap \mathbf {J} _ {0}, \quad \mathbf {J} _ {1 0}, \mathbf {J} _ {1 1} \subset \mathbf {G} _ {2} \cap \mathbf {J} _ {1}.
$$

On remarquera que la construction ci-dessus est possible puisque $x _ { 0 }$ et $x _ { 1 }$ sont des points d’accumulation de P. En poursuivant le procédé, on obtient à la n-ième étape $2 ^ { n }$ intervalles fermés deux à deux disjoints $\mathbf { J } _ { i _ { 1 } i _ { 2 } \dots i _ { n } } .$ où $i _ { k }$ prend les valeurs 0 ou 1, tous de longueur strictement inférieure $\begin{array} { l } { \displaystyle { \dot { \mathrm { ~ a ~ } } \frac { 1 } { n } } } \end{array}$ et tels que ${ \bf J } _ { i _ { 1 } i _ { 2 } \ldots i _ { n } } \subset { \bf G } _ { n } \cap { \bf J } _ { i _ { 1 } i _ { 2 } \ldots i _ { n - 1 } }$ . D’après le théorème des ensembles emboîtés de Cantor, il existe un unique point $x _ { i _ { 1 } i _ { 2 } . }$ dans l’intersection des intervalles fermés $\mathbf { J } _ { i _ { 1 } } , \mathbf { J } _ { i _ { 1 } i _ { 2 } } , \mathbf { J } _ { i _ { 1 } i _ { 2 } i _ { 3 } } , . . .$ Il découle aussi de ce qui précède que des suites $\{ i _ { n } \}$ et $\{ i _ { n } ^ { \prime } \}$ de 0 et de 1 distinctes gênèrent des points $x _ { i _ { 1 } i _ { 2 } . . }$ et $x _ { i _ { 1 } ^ { \prime } i _ { 2 } ^ { \prime } . }$ distincts. Puisque l’ensemble des suites de 0 et de 1 a la puissance du continu, l’ensemble de tous les points $\boldsymbol { x } _ { i _ { 1 } i _ { 2 } . . }$ a aussi la puissance du continu et puisque tous les $x _ { i _ { 1 } i _ { 2 } \dots }$ sont dans P, l’ensemble P a la puissance du continu. 

II.1.33. Pour prouver que A est nulle part dense, on va montrer que tout intervalle contient un sous-intervalle disjoint de A. Soit ${ \mathbf { I } } \subset \mathbb { R }$ un intervalle. Puisque $m ( \mathbf { A } ) = 0$ , I ne peut pas être un sous-ensemble de A. Donc $\mathbf { I } \cap \mathbf { A } ^ { c } \neq \emptyset$ Puisque que $\mathbf { A } ^ { c }$ est ouvert, il existe un intervalle $\mathbf { J } \subset \mathbf { I } \cap \mathbf { A } ^ { c }$ ce qui prouve que A est nulle part dense. 

II.1.34. Non. Pour s’en rendre compte, on considère l’ensemble A défini en I.7.12. C’est un sous-ensemble nulle part dense de [0 , 1] de mesure strictement positive. Soit B l’ensemble formé des extrémités des intervalles enlevés de [0 , 1] dans la construction de A, B est alors un ensemble nulle part dense dénombrable. En conséquence, $m ( { \bf B } ) = 0 \mathrm { ~ e t ~ } \overline { { { \bf B } } } = { \bf A }$ ce qui montre que $m ( \overline { { \mathbf { B } } } ) > 0$ 

II.1.35. Puisque $m ( \mathbf { A } ) \ > \ 0$ cet ensemble a la puissance du continu (voir II.1.32). Soit $x _ { 0 } \in \mathbf { A }$ . L’ensemble des réels $| x _ { 0 } - x | \ ( x \in \mathbf { A } )$ a la puissance du continu et tous ses éléments ne sont donc pas rationnels. 

II.1.36. Oui. Soit ${ \bf A } _ { n }$ un sous-ensemble nulle part dense et parfait de [0 , 1], de mesure de Lebesgue égale à $\textstyle { 1 - { \frac { 1 } { n } } }$ (on a construit et étudié de tels ensembles en I.7.12 et II.1.22). Si $\mathbf { A } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ alors $\begin{array} { r } { 1 - \frac { 1 } { n } \leqslant m ( \mathbf { A } _ { n } ) \leqslant m ( \mathbf { A } ) \leqslant 1 } \end{array}$ et $m ( \mathbf { A } ) = 1$ 

II.1.37. Non. Si A était un tel ensemble, $[ 0 , 1 ] \setminus \mathbf { A }$ serait alors un ensemble ouvert de mesure de Lebesgue nulle, donc vide. 

II.1.38. Soit $\left\{ \mathbf { U } _ { n } \right\}$ une suite de tous les intervalles ouverts à extrémités rationnelles. Notons ${ \bf A } _ { 1 }$ un sous-ensemble nulle part dense de $\mathbf { U } _ { 1 }$ de mesure de Lebesgue strictement positive (voir, par exemple, I.7.12 pour la construction d’un tel ensemble). Puisque ${ \bf A } _ { 1 }$ est nulle part dense, il existe un intervalle $] a , b [ { \textsf { C U } } _ { 1 }$ disjoint de ${ \bf A } _ { 1 }$ . On peut donc trouver un ensemble nulle part dense $\mathbf { A } _ { 2 } \subset \left] a , b \right[$ de mesure strictement positive. Nous avons donc deux ensembles disjoints et nulle part denses ${ \bf A } _ { 1 }$ et ${ \bf A } _ { 2 }$ tels que $\mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 } \subset \mathbf { U } _ { 1 }$ Puisque $\mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 }$ est un ensemble nulle part dense, il existe $] c , d [ \subset \mathbf { U } _ { 2 }$ disjoint de $\mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 }$ On prend alors un ensemble nulle part dense $\mathbf { A } _ { 3 } \subset \ln , d [$ de mesure strictement positive, un intervalle ouvert $] e , f [ \subset ] c , d [$ disjoint de ${ \bf A } _ { 3 }$ et un ensemble nulle part dense ${ \bf A } _ { 4 } ~ \subset ~ \ l e , f [$ de mesure strictement positive. En poursuivant le procédé, on obtient une suite $\left\{ \mathbf { A } _ { n } \right\}$ d’ensembles nulle part denses et deux à deux disjoints tels que ${ \bf A } _ { 2 n } \cup { \bf A } _ { 2 n - 1 } \subset { \bf U } _ { n }$ et $m ( \mathbf { A } _ { n } ) > 0$ Posons $\mathbf { A } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { 2 n }$ On montre alors que l’ensemble A a la propriété requise. En efet, étant donné un intervalle $] \alpha , \beta [ $ il existe un ensemble $\mathbf { U } _ { k } \subset \ ] { \boldsymbol { \alpha } } , { \boldsymbol { \beta } } [ .$ , d’où $m ( \mathbf { A } \cap \left] \alpha , \beta \right[ ) \geqslant m ( \mathbf { A } _ { 2 k } ) > { \bar { 0 } }$ . Il est aussi clair que $m \big ( ( \mathbb { R } \setminus \mathbf { A } ) \cap \left] \alpha , \beta \right[ \big ) \geqslant m ( \mathbf { A } _ { 2 k - 1 } ) > 0$ 

II.1.39. On définit, pour tout entier $n \in \mathbb { N } ^ { * }$ , 

$$
\mathbf {A} _ {n} = \mathbf {A} \cap \left(\left] - \frac {1}{n}, - \frac {1}{n + 1} \right] \cup \left[ \frac {1}{n + 1}, \frac {1}{n} \right]\right).
$$

Si $m ( { \bf A } _ { n } ) > 0$ , d’après le résultat de II.1.31, il existe alors un ensemble parfait $\mathbf { B } _ { n } \subset \mathbf { A } _ { n }$ tel que $\begin{array} { r } { m ( \mathbf { B } _ { n } ) \geqslant \frac { 1 } { 2 } m ( \mathbf { A } _ { n } ) } \end{array}$ Si $m ( { \bf A } _ { n } ) = 0$ on pose ${ \mathbf B } _ { n } = \boldsymbol { \mathcal D }$ . On va prouver que l’ensemble 

$$
\mathbf {B} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {B} _ {n} \cup \{0 \}
$$

a la propriété requise. On observe d’abord que B est un ensemble parfait. Il est clair que tout point de B est un point d’accumulation de B. Pour prouver que B est un ensemble fermé, on pose $x = \operatorname* { l i m } _ { k \to + \infty } x _ { k }$ où $x _ { k } \in { \bf B } . \ \mathrm { S i } \ x > 0$ il existe alors un entier strictement positif m tel que $\begin{array} { r } { x \in \left[ \frac { 1 } { m } , \frac { 1 } { m - 1 } \Big [ \right. } \end{array}$ Il existe donc $N \in \mathbb { N } ^ { * }$ tel que $\begin{array} { r } { x _ { k } \in \left\lceil \frac { 1 } { m + 1 } , \frac { 1 } { m - 1 } \right\rceil \mathrm { s i } \ k \geqslant N } \end{array}$ , d’où $x _ { k } \in { \bf B } _ { m } \cup { \bf B } _ { m - 1 }$ , ce qui donne $x \in { \mathbf { B } } _ { m } \cup { \mathbf { B } } _ { m - 1 }$ . Un raisonnement semblable s’applique si $x < 0$ Le cas $x = 0$ est évident. Maintenant, si $\delta > 0$ , il existe alors un entier $N > 0$ tel que $\begin{array} { r } { \frac { 1 } { N } < \delta } \end{array}$ . On a alors, par construction de B, 

$$
\left. \mathbf {B} \cap ] - \delta , \delta [ \supset \mathbf {B} \cap \right] - \frac {1}{N}, \frac {1}{N} \left[ = \bigcup_ {n = N} ^ {+ \infty} \mathbf {B} _ {n} \cup \{0 \}. \right.
$$

Donc, 

$$
\begin{array}{c}m \left( \right.\mathbf {B} \cap ] - \delta , \delta [) \geqslant m \left(\bigcup_ {n = N} ^ {+ \infty} \mathbf {B} _ {n}\right) = \sum_ {n = N} ^ {+ \infty} m (\mathbf {B} _ {n})\\\geqslant \frac {1}{2}   m \left(\mathbf {A} \cap \right] - \frac {1}{N}, \frac {1}{N} \Bigg [ \Bigg) > 0.\end{array}
$$

II.1.40. On a 

$$
\lim _ {h \to 0 ^ {+}} \frac {m \big (\mathbf {A} \cap [ x - h , x + h ] \big)}{2 h} = \left\{ \begin{array}{l l} 1 & \text { si } x \in ] - 1, 1 [, \\ \frac {1}{2} & \text { si } x \in \{- 1, 1 \}, \\ 0 & \text { sinon }. \end{array} \right.
$$

II.1.41. On suppose d’abord que $x _ { 0 } = 0$ . Pour $n \in \mathbb { N } ^ { * }$ , on pose 

$$
\mathbf {P} _ {n} = \left] - \frac {1}{n}, - \frac {1}{n + 1} \right] \cup \left[ \frac {1}{n + 1}, \frac {1}{n} \right]
$$

et on choisit un ensemble mesurable ${ \mathbf A } _ { n } \subset { \mathbf P } _ { n }$ tel que $m ( { \bf A } _ { n } ) = \alpha m ( { \bf P } _ { n } )$ En posant $\mathbf { A } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n }$ on voit que A a pour densité α en 0. Pour cela, on remarque que si $\begin{array} { r } { \frac { 1 } { n + 1 } \leqslant h < \frac { 1 } { n } } \end{array}$ , alors 

$$
\begin{array}{c} \frac {m (\mathbf {A} \cap [ - h , h ])}{2 h} \leqslant \frac {m (\mathbf {A} \cap [ - \frac {1}{n} , \frac {1}{n} ])}{\frac {2}{n + 1}} = \frac {\frac {2 \alpha}{n}}{\frac {2}{n + 1}} \\ = \alpha \left(1 + \frac {1}{n}\right) \leqslant \alpha (1 + 2 h). \end{array}
$$

D’autre part, 

$$
\begin{array}{c} \frac {m (\mathbf {A} \cap [ - h , h ])}{2 h} \geqslant \frac {m (\mathbf {A} \cap \left[ - \frac {1}{n + 1} , \frac {1}{n + 1} \right])}{\frac {2}{n}} = \frac {\frac {2 \alpha}{n + 1}}{\frac {2}{n}} \\ = \alpha \left(1 - \frac {1}{n + 1}\right) \geqslant \alpha (1 - h). \end{array}
$$

La mesure de Lebesgue étant invariante par translation, si $x _ { 0 } \neq 0$ , l’ensemble $\mathbf { A } + x _ { 0 }$ a la propriété requise. 

II.1.42. On définit, pour n entier strictement positif, 

$$
\mathbf {A} _ {n} = \mathbf {A} \cap \left(\left] - \frac {1}{n}, - \frac {1}{n + 1} \right] \cup \left[ \frac {1}{n + 1}, \frac {1}{n} \right]\right)
$$

et on choisit un ensemble parfait $\mathbf { B } _ { n } \subset \mathbf { A } _ { n }$ tel que $\begin{array} { r } { m ( \mathbf { B } _ { n } ) \geqslant \left( 1 - \frac { 1 } { n } \right) m ( \mathbf { A } _ { n } ) } \end{array}$ On va prouver que 

$$
\mathbf {B} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {B} _ {n} \cup \{0 \}
$$

a la propriété voulue. L’ensemble B est parfait (voir la solution de II.1.39). Pour $h > 0$ on note N la partie entière de $\textstyle { \frac { 1 } { h } }$ . On a alors, par construction de B, 

$$
\begin{array}{l} \frac {m (\mathbf {B} \cap [ - h , h ])}{2 h} \geqslant \frac {m (\mathbf {B} \cap \left[ - \frac {1}{N + 1} , \frac {1}{N + 1} \right])}{\frac {2}{N}} = \frac {N}{2} \sum_ {n = N + 1} ^ {+ \infty} m (\mathbf {B} _ {n}) \\ \quad \geqslant \frac {N}{2} \left(\sum_ {n = N + 1} ^ {+ \infty} m (\mathbf {A} _ {n}) - \frac {1}{N} \sum_ {n = N + 1} ^ {+ \infty} m (\mathbf {A} _ {n})\right) \\ \quad = \frac {N}{2}   m (\mathbf {A} \cap \left[ - \frac {1}{N + 1}, \frac {1}{N + 1} \right]) (1 - \frac {1}{N}) \\ \quad = \frac {m (\mathbf {A} \cap \left[ - \frac {1}{N + 1} , \frac {1}{N + 1} \right])}{\frac {2}{N}} \times \frac {N - 1}{N}. \end{array}
$$

II.1.43. On note $T _ { a } ( \mathbf { A } )$ le translaté de A, autrement dit, 

$$
T _ {a} (\mathbf {A}) = \mathbf {A} + a = \{x + a: x \in \mathbf {A} \}.
$$

On a alors 

$$
\mathbf {A} + a (\mathrm{mod} 1) = T _ {a} (\mathbf {A} \cap [ 0, 1 - a ]) \cup T _ {a - 1} (\mathbf {A} \cap [ 1 - a, 1 ]).
$$

En posant 

$$
\mathbf {A} _ {1} = \mathbf {A} \cap [ 0, 1 - a [, \mathbf {A} _ {2} = \mathbf {A} \cap [ 1 - a, 1 [,
$$

$$
\mathbf {B} _ {1} = T _ {a} (\mathbf {A} _ {1}), \mathbf {B} _ {2} = T _ {a - 1} (\mathbf {A} _ {2}) \quad \text { et } \quad \mathbf {B} = \mathbf {A} + a \pmod {1},
$$

on peut écrire $\mathbf { B } = \mathbf { B } _ { 1 } \cup \mathbf { B } _ { 2 }$ . Puisque $m ^ { * }$ est invariante par translation, on a 

$$
m ^ {*} (\mathbf {B} _ {1}) = m ^ {*} (\mathbf {A} _ {1}) \quad \text { et } \quad m ^ {*} (\mathbf {B} _ {2}) = m ^ {*} (\mathbf {A} _ {2}).
$$

Il découle de II.1.5 (voir la solution) que 

$$
\begin{array}{c} m ^ {*} (\mathbf {A}) = m ^ {*} \left(\mathbf {A} \cap ([ 0, 1 - a [ \cup [ 1 - a, 1 ])\right) \\ = m ^ {*} (\mathbf {A} _ {1}) + m ^ {*} (\mathbf {A} _ {2}). \end{array}
$$

En conséquence, 

$$
\begin{array}{c} m ^ {*} (\mathbf {B}) = m ^ {*} (\mathbf {B} _ {1} \cup \mathbf {B} _ {2}) = m ^ {*} \left((\mathbf {B} _ {1} \cap [ a, 1 [) \cup (\mathbf {B} _ {2} \cap [ 0, a [)) \right. \\ = m ^ {*} \left(\mathbf {B} _ {1} \cap [ a, 1 [) + m ^ {*} \left(\mathbf {B} _ {2} \cap [ 0, a [)\right), \right. \end{array}
$$

la dernière égalité se déduisant de II.1.5. Il s’ensuit que 

$$
m ^ {*} (\mathbf {B}) = m ^ {*} (\mathbf {A} _ {1}) + m ^ {*} (\mathbf {A} _ {2}) = m ^ {*} (\mathbf {A}).
$$

II.1.44. On adopte ici la notation introduite dans la solution du problème précédent. 

Si A est mesurable, il en est de même de ${ \bf A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ et, puisque m est invariante par translation, les ensembles $\mathbf { B } _ { 1 }$ et $\mathbf { B } _ { 2 }$ sont aussi mesurables. La mesurabilité de $\mathbf { A } + a$ (mod 1) découle donc de l’égalité 

$$
\mathbf {A} + a (\mathrm{mod} 1) = \mathbf {B} = \mathbf {B} _ {1} \cup \mathbf {B} _ {2}.
$$

D’autre part, si B est mesurable, alors ${ \bf B } _ { 1 } = { \bf B } \cap [ a , 1 [ , { \bf B } _ { 2 } = { \bf B } \cap [ 0 , a [$ et les ensembles $\mathbf { B } _ { 1 }$ et $\mathbf { B } _ { 2 }$ sont aussi mesurables. Puisque ${ \bf A } _ { 1 } = T _ { - a } ( { \bf B } _ { 1 } )$ ${ \bf A } _ { 2 } = T _ { 1 - a } ( { \bf B } _ { 2 } )$ et $\mathbf { A } = \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 }$ , la mesurabilité de A s’en déduit. 

II.1.45. Supposons, contrairement à la proposition à démontrer, que V est un ensemble mesurable. Soit $\{ r _ { n } \}$ une suite énumérant les rationnels de [0 , 1[ telle que $r _ { 0 } = 0$ . On définit $\mathbf { V } _ { n } = \mathbf { V } + r _ { n }$ (mod 1). D’après le résultat du problème précédent, chaque $\mathbf { V } _ { n }$ est aussi mesurable et $m ( \mathbf { V } _ { n } ) = m ( \mathbf { V } )$ . On prouve +∞ maintenant que les $\mathbf { V } _ { n }$ sont deux à deux disjoints et que $\bigcup _ { n = 0 } \mathbf { V } _ { n } = [ 0 , 1 [ \quad$ . En efet, si $x \in \mathbf { V } _ { i } \cap \mathbf { V } _ { j } .$ , alors $x = v _ { i } + r _ { i }$ (mod 1) et $x = v _ { j } + r _ { j }$ (mod 1), $v _ { i }$ et $v _ { j }$ appartenant à $\mathbf { V } = \mathbf { V } _ { 0 }$ . En conséquence, $v _ { i } - v _ { j } \in \mathbb { Q }$ ce qui implique que $v _ { i } \sim v _ { j }$ , donc que $i = j$ . Ceci montre que $\mathbf { V } _ { i } \cap \mathbf { V } _ { j } = \emptyset \mathrm { ~ s i ~ } i \neq j$ . Puisque chaque $x \in [ 0 , 1 [$ se trouve dans une classe d’équivalence, x difère modulo 1 d’un élément de V par un nombre rationnel, par exemple $r _ { k } \in [ 0 , 1 [$ . Donc $x \in \mathbf { V } _ { k }$ ce qui prouve que $ { [ 0 , 1 [ \subset \bigcup _ { n = 0 } ^ { + \infty } \mathbf { V } _ { n }  }$ . L’inclusion opposée est évidente. Il s’ensuit alors que 

$$
1 = m ([ 0, 1 [) = \sum_ {n = 0} ^ {+ \infty} m (\mathbf {V} _ {n}) = \sum_ {n = 0} ^ {+ \infty} m (\mathbf {V})
$$

et le dernier membre de cette égalité est soit nul, soit infini, selon que $m ( \mathbf { V } )$ est nul ou strictement positif, ce qui induit une contradiction. 

II.1.46. Soit $\{ r _ { n } \}$ une suite énumérant les rationnels de $[ 0 , 1 [$ telle que $r _ { 0 } = 0$ . On pose $\mathbf { A } _ { n } = \mathbf { A } + r _ { n }$ (mod 1). Chaque $\mathbf { A } _ { n }$ est alors mesurable et $m ( \mathbf { A } _ { n } ) = m ( \mathbf { A } )$ . Puisque $\mathbf { A } \subset \mathbf { V }$ , les ensembles ${ \bf A } _ { n }$ sont deux à deux disjoints (voir la solution du problème précédent). D’où 

$$
\sum_ {n = 0} ^ {+ \infty} m (\mathbf {A}) = \sum_ {n = 0} ^ {+ \infty} m (\mathbf {A} _ {n}) = m \left(\bigcup_ {n = 0} ^ {+ \infty} \mathbf {A} _ {n}\right) \leqslant m ([ 0, 1 ]) = 1,
$$

ce qui donne $m ( \mathbf { A } ) = 0$ 

II.1.47. [M. Machover, Amer. Math. Monthly, 74(1967), 1080-1081]. On pose $\textbf { A } = \ [ - 2 , - 1 ]$ et $\mathrm { ~ \bf ~ B ~ } = \mathrm { ~ \bf ~ [ 2 , 3 ] ~ }$ et on appelle V l’ensemble de Vitali défini en II.1.45. Le résultat précédent implique $m _ { * } ( \mathbf { V } ) = 0$ . Puisque V n’est pas mesurable, $m ^ { * } ( \mathbf { V } ) > 0$ . D’après II.1.6, 

$$
\begin{array}{c} m ^ {*} (\mathbf {A} \cup \mathbf {V}) = m (\mathbf {A}) + m ^ {*} (\mathbf {V}), \quad m ^ {*} (\mathbf {B} \cup \mathbf {V}) = m (\mathbf {B}) + m ^ {*} (\mathbf {V}), \\ m ^ {*} ((\mathbf {A} \cup \mathbf {V}) \cup (\mathbf {B} \cup \mathbf {V})) = m (\mathbf {A}) + m (\mathbf {B}) + m ^ {*} (\mathbf {V}). \end{array}
$$

D’autre part, on a 

$$
m _ {*} (\mathbf {A} \cup \mathbf {V}) + m _ {*} (\mathbf {B} \cup \mathbf {V}) = m _ {*} ((\mathbf {A} \cup \mathbf {V}) \cup (\mathbf {B} \cup \mathbf {V})).
$$

Cette égalité se déduit du fait que si A est un ensemble mesurable et $m _ { * } ( \mathbf { V } ) = 0$ , alors $m _ { * } ( \mathbf { A } \cup \mathbf { V } ) \ = \ m ( \mathbf { A } )$ En efet, si M est mesurable et $\mathbf { M } \subset \mathbf { A } \cup \mathbf { V }$ , alors $\mathbf { M } \backslash \mathbf { A }$ est un sous-ensemble mesurable de V et $m ( \mathbf { M } \backslash \mathbf { A } ) = 0$ Donc $m ( \mathbf { M } ) = m ( \mathbf { M } \cap \mathbf { A } ) \leqslant m ( \mathbf { A } )$ , ce qui montre que $m _ { * } ( \mathbf { A } \cup \mathbf { V } ) \leqslant m ( \mathbf { A } )$ 

II.1.48. Soit A un ensemble de mesure extérieure strictement positive. On suppose d’abord que $\mathbf { A } \subset [ 0 , 1 [$ [ et on pose alors $\mathbf { B } _ { n } = \mathbf { A } \cap \mathbf { V } _ { n }$ où les $\mathbf { V } _ { n }$ sont définis dans la solution de II.1.45. On note que si $\mathbf { B } _ { n }$ est mesurable, alors $m ( \mathbf { B } _ { n } ) = 0$ . En efet, $\mathbf { B } _ { n } = \mathbf { B } + r _ { n }$ (mod 1), où B est un sous-ensemble de V. D’après $\mathrm { I I . 1 . 4 3 , } m ^ { * } ( \mathbf { B } _ { n } ) = m ^ { * } ( \mathbf { B } )$ et, d’après $\mathbf { I I } . 1 . 4 4 , \mathbf { B } _ { n }$ est mesurable si et seulement si B est mesurable. D’autre part, d’après le résultat du problème précédent, si B est mesurable, alors $m ( { \bf B } ) = 0$ . Enfin, si tous les $\mathbf { B } _ { n }$ sont mesurables, alors $0 = m \left( \bigcup _ { n = 0 } ^ { + \infty } \mathbf { B } _ { n } \right) = m ^ { * } ( \mathbf { A } ) > 0$ contradiction. Ceci signifie qu’au moins un des $\mathbf { B } _ { n }$ n’est pas mesurable. Si maintenant A n’est pas inclus dans $[ 0 , 1 [ ,$ il existe alors un intervalle $[ - k , k [$ tel que $\mathbf { A } \cap [ - k , k [$ soit de mesure extérieure strictement positive. On peut appliquer une analyse semblable à celle utilisée dans la solution de II.1.45 pour construire un ensemble non mesurable inclus dans $[ - k , k [$ et on peut donc reproduire le raisonnement précédent. 

II.1.49. On pose $\mathbf { A } _ { n } = \mathbf { V } _ { n }$ , les ${ \bf V } _ { n }$ étant définis dans la solution de II.1.45. Puisque les ${ \bf A } _ { n }$ ne sont pas mesurables, $m ^ { * } ( { \bf A } _ { n } ) > 0$ (comparez avec II.1.1). De plus, tous les ${ \bf A } _ { n }$ ont la même mesure extérieure. Donc, 

$$
1 = m ([ 0, 1 ]) = m ^ {*} \left(\bigcup_ {n = 0} ^ {+ \infty} \mathbf {A} _ {n}\right) <   \sum_ {n = 0} ^ {+ \infty} m ^ {*} (\mathbf {A} _ {n}) = + \infty .
$$

II.1.50. On pose $\mathbf { A } _ { n } \ = \ \bigcup _ { k = n } ^ { + \infty } \mathbf { V } _ { k } .$ les $\mathbf { V } _ { k }$ étant définis dans la solution de II.1.45. Clairement, $\left\{ \mathbf { A } _ { n } \right\}$ est une suite décroissante. Les ensembles $\mathbf { V } _ { k }$ +∞ étant deux à deux disjoints, on voit que $\bigcap _ { n = 0 } ^ { \cdot } \mathbf { A } _ { n } = \varnothing$ . De plus, 

$$
m ^ {*} (\mathbf {A} _ {n}) \geqslant m ^ {*} (\mathbf {V} _ {n}) = m ^ {*} (\mathbf {V}) = a > 0.
$$

Donc, 

$$
0 = m ^ {*} \left(\bigcap_ {n = 0} ^ {+ \infty} \mathbf {A} _ {n}\right) <   \lim _ {n \rightarrow + \infty} m ^ {*} (\mathbf {A} _ {n}) \geqslant a > 0.
$$

II.1.51. On suppose d’abord que $m ( \mathbf { A } )$ est finie. D’après la définition de la mesure de Lebesgue, étant donné $\alpha \in ] 0 , 1 [ .$ il existe une suite $\left\{ \mathbf { I } _ { n } \right\}$ d’intervalles ouverts tels que $\mathbf { A } \subset \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n }$ et 

$$
\alpha \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | \leqslant m (\mathbf {A}),
$$

d’où 

$$
\alpha \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | \leqslant m \left(\mathbf {A} \cap \bigcup_ {n = 1} ^ {+ \infty} \mathbf {I} _ {n}\right) \leqslant \sum_ {n = 1} ^ {+ \infty} m (\mathbf {A} \cap \mathbf {I} _ {n}).
$$

Il existe donc $n _ { 0 }$ tel que α $| \mathbf { I } _ { n _ { 0 } } | \leqslant m ( \mathbf { A } \cap \mathbf { I } _ { n _ { 0 } } )$ . En prenant $\textstyle \alpha = { \frac { 3 } { 4 } }$ , on trouve un intervalle ouvert tel que $\begin{array} { r } { \frac { 3 } { 4 } \left| \mathbf { I } \right| \leqslant m ( \mathbf { A } \cap \mathbf { I } ) } \end{array}$ . On pose $\begin{array} { r } { \delta = \frac { 1 } { 2 } | \mathbf { I } | . \mathrm { S i } | x | < \delta } \end{array}$ , alors 

$$
(\mathbf {A} \cap \mathbf {I}) \cup ((\mathbf {A} \cap \mathbf {I}) + x) \subset \mathbf {I} \cup (\mathbf {I} + x)
$$

et $\mathbf { I } \cup ( \mathbf { I } + x )$ est un intervalle dont la longueur est inférieure à $\frac { 3 } { 2 } \left| \mathbf { I } \right|$ . On montre maintenant que $( \mathbf { A } \cap \mathbf { I } ) \cap ( ( \mathbf { A } \cap \mathbf { I } ) + x ) \neq \emptyset$ . En efet, si $( \mathbf { A } \cap \mathbf { I } ) \cap ( ( \mathbf { A } \cap \mathbf { I } ) + x ) = \emptyset$ alors 

$$
m ((\mathbf {A} \cap \mathbf {I}) \cup ((\mathbf {A} \cap \mathbf {I}) + x)) = 2 m (\mathbf {A} \cap \mathbf {I}) \geqslant \frac {3}{2} | \mathbf {I} |,
$$

contradiction. Si $m ( \mathbf { A } ) = + \infty .$ d’après ce que l’on a prouvé, la proposition est alors vérifiée pour $\mathbf { A } \cap [ - n , n ]$ et, en conséquence, aussi pour A. 

II.1.52. On sait que $m ^ { * } ( \mathbf { A } _ { n } ) > 0 . { \mathrm { S i } } \mathbf { A } _ { n }$ était mesurable, d’après le problème précédent, il existerait $\delta > 0$ tel que $\mathbf { A } _ { n } \cap ( \mathbf { A } _ { n } { + } x ) \neq \emptyset$ dès que $| x | < \delta .$ . On choisit un tel x rationnel, diférent de $r _ { i } - r _ { j } , r _ { i } - r _ { j } + 1 , r _ { i } - r _ { j } - 1 , i , j \in \{ 0 , 1 , \ldots , n \}$ (voir la solution du problème II.1.45). Il existe $y \in \mathbf { A } _ { n } \cap \left( \mathbf { A } _ { n } + x \right)$ , c’est à dire, $y = v _ { k } + r _ { k } { \mathrm { ~ } } ( { \mathrm { m o d ~ } } 1 ) = x + v _ { i } + r _ { i }$ (mod 1), où $v _ { k }$ et $v _ { i }$ appartiennent à l’ensemble de Vitali V défini en II.1.45. Puisque $v _ { k } - v _ { i }$ est irrationnel, il en est de même de x, contradiction. 

II.1.53. Supposons, contrairement à ce qui est annoncé, que m $( \mathbf { A } ^ { c } ) > 0$ . Par définition de la mesure de Lebesgue, étant donné $\alpha \in ] 0 , 1 [$ , il existe une suite $\left\{ \mathbf { I } _ { n } \right\}$ d’intervalles ouverts telle que $\mathbf { A } ^ { c } \subset \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n }$ et 

$$
\alpha \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | \leqslant m (\mathbf {A} ^ {c}),
$$

d’où 

$$
\alpha \sum_ {n = 1} ^ {+ \infty} | \mathbf {I} _ {n} | \leqslant m \left(\mathbf {A} ^ {c} \cap \bigcup_ {n = 1} ^ {+ \infty} \mathbf {I} _ {n}\right) \leqslant \sum_ {n = 1} ^ {+ \infty} m (\mathbf {A} ^ {c} \cap \mathbf {I} _ {n}).
$$

Il existe donc $n _ { 0 }$ tel que $\alpha \left| \mathbf { I } _ { n _ { 0 } } \right| \leqslant m ( \mathbf { A } ^ { c } \cap \mathbf { I } _ { n _ { 0 } } )$ . Ceci, combiné à la condition donnée, implique 

$$
\left| \mathbf {I} _ {n _ {0}} \right| = m \left(\mathbf {A} \cap \mathbf {I} _ {n _ {0}}\right) + m \left(\mathbf {A} ^ {c} \cap \mathbf {I} _ {n _ {0}}\right) \geqslant (c + \alpha) \left| \mathbf {I} _ {n _ {0}} \right|.\tag{\((*)\}
$$

Puisque $0 < c \leqslant 1$ , on peut choisir $\alpha \in ] 0 , 1 [$ tel que $c + \alpha > 1$ , ce qui montre que ( ) est impossible. 

II.1.54. On définit les ensembles $\mathbf { A } _ { 0 } , \mathbf { A } _ { 1 }$ et $\mathbf { A } _ { 2 }$ comme suit : 

$$
\mathbf {A} _ {0} = \left\{r + n \sqrt {2}: r \in \mathbb {Q}, n \in \mathbb {Z} \right\},
$$

$$
\mathbf {A} _ {1} = \left\{r + 2 n \sqrt {2}: r \in \mathbb {Q}, n \in \mathbb {Z} \right\},
$$

$$
\mathbf {A} _ {2} = \left\{r + (2 n + 1) \sqrt {2}: r \in \mathbb {Q}, n \in \mathbb {Z} \right\}.
$$

On a $\mathbf { A } _ { 2 } = \mathbf { A } _ { 1 } + \sqrt { 2 }$ et $\mathbf { A } _ { 0 } = \mathbf { A } _ { 1 } \cup \mathbf { A } _ { 2 }$ . On définit une relation d’équivalence sur R en posant $x \sim y$ si et seulement si $x - y \in \mathbf { A } _ { 0 }$ . D’après l’axiome de choix, il existe un ensemble B contenant exactement un élément de chaque classe d’équivalence de la relation . On pose 

$$
\mathbf {A} = \mathbf {B} + \mathbf {A} _ {1} = \left\{b + a _ {1}: b \in \mathbf {B}, a _ {1} \in \mathbf {A} _ {1} \right\}.
$$

Soit C un sous-ensemble mesurable de A, on suppose que $m ( \mathbf { C } ) > 0$ . D’après le résultat de II.1.51, il existe $\delta > 0$ tel que $\mathbf { C } \cap ( \mathbf { C } + x )$ ne soit pas vide dès que $| x | < \delta$ Ceci implique que $\mathbf { A } \cap \left( \mathbf { A } + x \right)$ n’est pas vide dès que $| x | < \delta .$ Puisque $\mathbf { A } _ { 2 }$ est dense dans R, il existe un $x \in { \mathbf { A } } _ { 2 }$ tel que $| x | < \delta$ Puisque $\mathbf { A } \cap \left( \mathbf { A } + x \right)$ n’est pas vide, il existe $y = x + b _ { 1 } + a _ { 1 } = b _ { 2 } + a _ { 1 } ^ { \prime }$ pour certains $b _ { 1 } , b _ { 2 } \in \mathbf { B }$ et $a _ { 1 } , a _ { 1 } ^ { \prime } \in \mathbf { A } _ { 1 } . \mathrm { { D } } ^ { \prime } \mathrm { { o } } \tilde { \mathbf { u } } , b _ { 2 } - b _ { 1 } \in \mathbf { A } _ { 0 }$ et donc $b _ { 2 } = b _ { 1 }$ . En conséquence, $x = a _ { 1 } ^ { \prime } - a _ { 1 }$ ne peut pas être un élément de $\mathbf { A } _ { 2 } .$ contradiction. Ceci prouve que chaque sous-ensemble mesurable de A est de mesure de Lebesgue nulle. $\mathrm { O n }$ vérifie facilement que $\mathbf { A } ^ { c } = \mathbf { B } + \mathbf { A } _ { 2 }$ . Donc, $\mathbf { A } ^ { c } = \mathbf { A } + \sqrt { 2 }$ , d’où il découle que chaque sous-ensemble mesurable de $\mathbf { A } ^ { c }$ est de la forme $\mathbf { C } + { \sqrt { 2 } } ,$ où C est un sous-ensemble Lebesgue-mesurable de A. Il s’ensuit que chaque sous-ensemble mesurable de $\mathbf { A } ^ { c }$ est de mesure de Lebesgue nulle. 

On remarquera ici que A et $\mathbf { A } ^ { c }$ sont des ensembles non mesurables. 

II.1.55. On suppose que f est Riemann-intégrable sur $[ a , b ]$ et, pour $\varepsilon > 0$ on pose $\mathbf { J } _ { \varepsilon } = \{ x : o _ { f } ( x ) \geqslant \varepsilon \}$ , où $o _ { f } ( x )$ représente l’oscillation de $f$ en x (voir, par exemple, I.7.12 (vol. II)). On déduit du résultat de I.7.18 que $| \mathbf { J } _ { \varepsilon } | = 0$ pour tout $\varepsilon > 0$ , où $| \mathbf { J } _ { \varepsilon } | = 0$ est la mesure de Jordan de $\mathbf { J } _ { \varepsilon } . \mathrm { \tiny ~ S i }$ x est un point de discontinuité de $f ,$ alors $o _ { f } ( x ) \neq 0$ (voir, par exemple, I.7.12 (vol. II)). Ceci implique qu’il existe un entier strictement positif n tel que $\begin{array} { r } { o _ { f } ( x ) \geqslant \frac { 1 } { n } } \end{array}$ . En conséquence, l’ensemble D des points de discontinuité de f vérifie 

$$
\mathbf {D} \subset \bigcup_ {n = 1} ^ {+ \infty} \mathbf {J} _ {1 / n}.
$$

Puisque $\left| \mathbf { J } _ { 1 / n } \right| ^ { * } = 0$ on a aussi $m ^ { * } ( \mathbf { J } _ { 1 / n } ) = 0$ et $m ^ { * } ( { \bf D } ) = m ( { \bf D } ) = 0$ . Pour  prouver que la condition est sufisante, on suppose que $m ^ { * } ( { \bf D } ) = m ( { \bf D } ) = 0$ D’après le résultat de I.7.18, il sufit de montrer que $| \mathbf { J } _ { \varepsilon } | = 0$ pour tout $\varepsilon > 0$ Puisque $\mathbf { J } _ { \varepsilon } \subset \mathbf { D }$ , on a $m ^ { * } ( \mathbf { J } _ { \varepsilon } ) = 0$ . Donc, étant donné $\delta > 0$ , il existe un recouvrement de $\mathbf { J } _ { \varepsilon }$ par des intervalles ouverts $\left\{ \mathbf { I } _ { n } \right\}$ tels que $\sum _ { n = 1 } ^ { + \infty } \left| \mathbf { I } _ { n } \right| < \delta$ Puisque $\mathbf { J } _ { \varepsilon }$ est un ensemble compact (voir, par exemple, I.7.13 (vol. II)), d’après le théorème de Heine-Borel, il existe un sous-recouvrement fini $\bigcup _ { k = 1 } ^ { N } \mathbf { I } _ { n _ { k } }$ . Ceci montre que $| \mathbf { J } _ { \varepsilon } | ^ { * } < \delta$ . On obtient $| \mathbf { J } _ { \varepsilon } | ^ { * } = 0$ en faisant tendre $\delta$ vers 0. 

II.1.56. [Leo M. Levine, Amer. Math. Monthly 84 (1977), 205]. On démontre d’abord que D L est dénombrable. Comme dans la solution du problème pré- cédent, on pose $\begin{array} { r } { \mathbf { J } _ { 1 / n } = \left\{ x \in [ a , b ] : o _ { f } ( x ) > \frac { 1 } { n } \right\} } \end{array}$ . Puisque $\mathbf { D } \cap \mathbf { L } = \bigcup _ { n = 1 } ^ { + \infty } ( \mathbf { J } _ { 1 / n } \cap \mathbf { L } )$ il sufit de prouver que chacun des ensembles ${ \bf J } _ { 1 / n } \cap$ L est dénombrable. Si $x _ { 0 } \in { \mathbf { J } } _ { 1 / n } \cap { \mathbf { L } }$ il existe alors $\delta > 0$ tel que 

$$
\left| f (x) - f (x _ {0} ^ {-}) \right| <   \frac {1}{2 n}
$$

pour $x \in ] x _ { 0 } - \delta , x _ { 0 } [ . \mathrm { { D } ^ { \prime } \mathrm { { o } \hat { u } } }$ , 

$$
| f (z) - f (u) | <   \frac {1}{n}
$$

pour $z , u \in ] x _ { 0 } - \delta , x _ { 0 } [ .$ . En conséquence, si $x \in ] x _ { 0 } - \delta , x _ { 0 } [ .$ , alors $\begin{array} { r } { o _ { f } ( x ) \leqslant \frac { 1 } { n } , } \end{array}$ de sorte que $x \not \in \mathbf { J } _ { 1 / n }$ . Tout point de $\mathbf { J } _ { 1 / n } \cap \mathbf { L }$ est donc l’extrémité droite d’un intervalle ouvert ne contenant aucun point de $\mathbf { J } _ { 1 / n } \cap \mathbf { I }$ . Puisque ces intervalles ouverts sont disjoints, les points considérés forment un ensemble dénombrable. $\mathbf { J } _ { 1 / n } \cap \mathbf { L }$ est donc dénombrable. 

Puisque $\mathbf { D } = ( \mathbf { D } \cap \mathbf { L } ) \cup ( \mathbf { D } \cap \mathbf { L } ^ { c } ) = ( \mathbf { D } \cap \mathbf { L } ) \cup ( [ a , b ] \setminus \mathbf { L } )$ et $m ( { \bf D } \cap { \bf L } ) = 0$ le critère d’intégrabilité au sens de Riemann énoncé dans ce problème est une conséquence du critère de Lebesgue énoncé au problème précédent. 

II.1.57. On remarque d’abord que l’ensemble A est fermé donc Lebesguemesurable car $f$ est continue. De plus, $\mathbf { A } ^ { \prime } = \left\{ h \in [ 0 , 1 ] : 1 - h \in \mathbf { A } \right\}$ a la même mesure de Lebesgue. Notre but est de prouver que $\mathbf { A } \cup \mathbf { A } ^ { \prime } = [ 0 , 1 ]$ . Pour $h \in [ 0 , 1 ]$ , on pose 

$$
g (x) = \left\{ \begin{array}{l l} f (x + h) - f (x) & \text { si } x + h \leqslant 1, \\ f (x + h - 1) - f (x) & \text { si } x + h > 1. \end{array} \right.
$$

Par hypothèse, $g$ est continue sur [0 , 1]. Si f atteint son minimum et son maximum respectivement en $x _ { 0 }$ et en $x _ { 1 }$ , alors $g ( x _ { 0 } ) \geqslant 0 { \mathrm { ~ e t ~ } } g ( x _ { 1 } ) \leqslant 0$ . D’après la propriété des valeurs intermédiaires, il existe $x _ { 2 }$ tel que $g ( x _ { 2 } ) = 0$ . Il s’ensuit que h est soit dans A, soit dans $\mathbf { A } ^ { \prime }$ 

## II.2. Fonctions mesurables au sens de Lebesgue

II.2.1. Si f est mesurable, les ensembles $\{ x : f ( x ) > c \}$ et $\{ x : f ( x ) < - c \}$ sont alors mesurables pour tout réel c et il en est de même de 

$$
\{x: | f (x) | > c \} = \{x: f (x) > c \} \cup \{x: f (x) <   - c \}.
$$

L’exemple suivant montre que l’implication réciproque est fausse. Soit A un ensemble mesurable et V un sous-ensemble non mesurable de A. La fonction f définie par 

$$
f (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in \mathbf {V}, \\ - 1 & \text { si } x \in \mathbf {A} \setminus \mathbf {V} \end{array} \right.
$$

est alors non mesurable bien que $| f |$ le soit. 

II.2.2. On prend pour f une fonction définie comme dans le problème pré- cédent et $g = - f$ 

II.2.3. Soit V un sous-ensemble non mesurable de $[ 0 , 1 ]$ . On considère la fonction f définie comme suit : 

$$
f (x) = \left\{ \begin{array}{l l} x & \text { si } x \in \mathbf {V}, \\ - x & \text { si } x \in [ 0, 1 ] \setminus \mathbf {V}. \end{array} \right.
$$

Les ensembles $f ^ { - 1 } ( c )$ sont alors soit vides, soit réduits à un élément et sont donc mesurables, alors que la fonction f n’est pas mesurable. 

II.2.4. Étant donné un réel a, il existe une suite croissante $\left\{ c _ { n } \right\}$ d’éléments de C telle que $a = \operatorname* { l i m } _ { n \to + \infty } c _ { n }$ . Donc, 

$$
\{x \in \mathbf {A}: f (x) \geqslant a \} = \bigcap_ {n = 1} ^ {+ \infty} \{x \in \mathbf {A}: f (x) \geqslant c _ {n} \}
$$

est un ensemble mesurable. 

II.2.5. On suppose d’abord que $f ^ { - 1 } ( \mathbf { G } )$ est mesurable pour tout ouvert ${ \textbf { G } } \subset \mathbb { R }$ Alors, en particulier, $f ^ { - 1 } ( | c , + \infty [ )$ est mesurable pour tout réel c. D’autre part, chaque ensemble ouvert G est une union dénombrable d’intervalles ouverts 

$$
\mathbf {G} = \bigcup_ {n = 1} ^ {+ \infty} ] a _ {n}, b _ {n} [, (a _ {n}, b _ {n} \in \mathbb {R}, a _ {n} <   b _ {n})
$$

et, puisque $f ^ { - 1 } \left( \left] a _ { n } , b _ { n } \right[ \right) = f ^ { - 1 } \left( \left] - \infty , b _ { n } \right[ \right) \cap f ^ { - 1 } ( \left] a _ { n } , + \infty [ \right)$ est un ensemble mesurable, il en est de même de $f ^ { - 1 } ( \mathbf { G } )$ 

II.2.6. L’ensemble $\mathfrak { A } = \left\{ \mathbf { A } \subset \mathbb { R } : f ^ { - 1 } ( \mathbf { A } ) \in \mathfrak { M } \right\}$ où M est la σ-algèbre de ) *tous les ensembles Lebesgue-mesurables de R, est une σ-algèbre. D’après le résultat du problème précédent, les ensembles ouverts appartiennent à A et, puisque la collection B des boréliens est la plus petite σ-algèbre contenant tous les ensembles ouverts de $\mathbb { R , B } \subset \mathfrak { A }$ 

II.2.7. Soit f une fonction continue sur l’ensemble mesurable A et c un nombre réel. On doit montrer que $\mathbf { B } \ = \ \{ x \in \mathbf { A } : f ( x ) > c \}$ est un sousensemble mesurable de A. Si B est vide, il est alors mesurable. Sinon, si $x \in { \textbf { B } }$ , par continuité, $f ( x ) ~ > ~ c$ dans un voisinage de x, par exemple $J x - \delta ( x ) , x + \delta ( x ) [ \cap \mathbf { A }$ . En conséquence, 

$$
\mathbf {B} = \bigcup_ {x \in \mathbf {B}} \left(\left. ] x - \delta (x), x + \delta (x) [ \cap \mathbf {A}\right) = \left(\bigcup_ {x \in \mathbf {B}} ] x - \delta (x), x + \delta (x) [\right) \cap \mathbf {A}. \right.
$$

Ceci montre que B, comme intersection d’un ensemble ouvert et de l’ensemble mesurable A, est lui aussi mesurable. 

II.2.8. On doit prouver que $\{ x \in \mathbf { A } : g ( x ) > c \}$ est un sous-ensemble mesurable de A pour tout réel c. On pose pour cela $\mathbf { B } = \{ x \in \mathbf { A } : f ( x ) \neq g ( x ) \}$ Puisque 

$$
\begin{array}{r l} \{x \in \mathbf {A}: g (x) > c \} & = \{x \in \mathbf {A} \setminus \mathbf {B}: g (x) > c \} \cup \{x \in \mathbf {B}: g (x) > c \} \\ & = \{x \in \mathbf {A} \setminus \mathbf {B}: f (x) > c \} \cup \{x \in \mathbf {B}: g (x) > c \} \\ & = (\{x \in \mathbf {A}: f (x) > c \} \cap (\mathbf {A} \setminus \mathbf {B})) \cup \{x \in \mathbf {B}: g (x) > c \}, \end{array}
$$

on voit que l’ensemble $\{ x \in \mathbf { A } : g ( x ) > c \}$ est mesurable. 

II.2.9. Il s’agit d’une conséquence immédiate de II.2.7, II.1.55 et II.2.8. 

II.2.10. On sait que toute fonction à variation bornée sur $[ a , b ]$ est la différence de deux fonctions monotones et, d’après le résultat de I.1.21, elle est Riemann-intégrable sur cet intervalle. Le résultat découle donc du problème précédent. 

II.2.11. On prouve d’abord que $\varphi$ envoie l’ensemble de Cantor sur [0 , 1]. En efet, tout élément de [0 , 1] peut s’écrire sous la forme $\sum _ { n = 1 } ^ { + \infty } { \frac { b _ { n } } { 2 ^ { n } } }$ où $b _ { n } = 0$ ou 1. Donc, 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {b _ {n}}{2 ^ {n}} = \varphi \left(\sum_ {n = 1} ^ {+ \infty} \frac {2 b _ {n}}{3 ^ {n}}\right).
$$

On note maintenant que la fonction de Cantor $\varphi$ est constante sur chaque intervalle ouvert qui est retiré dans la construction de l’ensemble de Cantor C (voir, par exemple, I.3.1 (vol. II) pour la construction de C). Puisque $\begin{array} { r } { \varphi \left( \frac { 1 } { 3 } \right) = \varphi \left( \frac { 2 } { 3 } \right) = \overline { { \frac { 1 } { 2 } } } } \end{array}$ , on a 

$$
\varphi (x) = \frac {1}{2} \quad \text { pour } \quad x \in \left] \frac {1}{3}, \frac {2}{3} \right[.
$$

De plus, puisque $\begin{array} { r } { \varphi \left( \frac { 1 } { 9 } \right) = \varphi \left( \frac { 2 } { 9 } \right) = \frac { 1 } { 4 } \operatorname { e t } \varphi \left( \frac { 7 } { 9 } \right) = \varphi \left( \frac { 8 } { 9 } \right) = \frac { 3 } { 4 } \mathrm { , } } \end{array}$ 

$$
\varphi (x) = \frac {1}{2 ^ {2}} \quad \text { pour } \quad x \in \left] \frac {1}{3 ^ {2}}, \frac {2}{3 ^ {2}} \right[, \quad \varphi (x) = \frac {3}{2 ^ {2}} \quad \text { pour } \quad x \in \left] \frac {7}{3 ^ {2}}, \frac {8}{3 ^ {2}} \right[.
$$

Par récurrence, la fonction $\varphi$ prend successivement les valeurs 

$$
\frac {1}{2 ^ {n}}, \frac {3}{2 ^ {n}}, \frac {5}{2 ^ {n}}, \dots , \frac {2 ^ {n} - 1}{2 ^ {n}}
$$

sur les intervalles retirés à la n-ième étape de la construction de C. Le graphe de $\varphi$ est esquissé ci-dessous. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/a722dd66b09143bcfc864c70ba53af879e5f712ce1d7239419657adcba230e6d.jpg)



Il s’ensuit que la fonction de Cantor $\varphi$ est croissante. On montre maintenant qu’elle est continue. Puisque $\varphi$ est croissante, pour tout $x _ { 0 } ~ \in ~ ] 0 , 1 [ ,$ on a $\varphi ( x _ { 0 } ^ { - } ) \leqslant \varphi ( x _ { 0 } ) \leqslant \varphi ( x _ { 0 } ^ { + } )$ (voir, par exemple, I.1.35 (vol. II)). Si, par exemple, $\varphi ( x _ { 0 } ^ { - } ) ~ < ~ \varphi ( x _ { 0 } )$ , alors $\varphi$ ne prend aucune valeur dans l’intervalle


$] \varphi ( x _ { 0 } ^ { - } ) , \varphi ( x _ { 0 } ) [$ . Mais par ailleurs, $\varphi ( \mathbf { C } ) = [ 0 , 1 ]$ , contradiction. On peut montrer de même que $\varphi$ est continue en 0 et en 1. Puisque $\varphi$ est une fonction constante sur chaque intervalle ouvert enlevé dans la construction de l’ensemble de Cantor et que celui-ci est de mesure de Lebesgue nulle, $\varphi ^ { \prime } ( x ) = 0$ presque partout sur [0 , 1]. 

II.2.12. On rappelle d’abord que si f est une application bijective de X sur Y, on a alors, pour A, $\mathbf { B } \subset \mathbf { X }$ 

$$
f (\mathbf {A} \cap \mathbf {B}) = f (\mathbf {A}) \cap f (\mathbf {B}) \quad \text { et } \quad f (\mathbf {A} \setminus \mathbf {B}) = f (\mathbf {A}) \setminus f (\mathbf {B}).
$$

On pose 

$$
\mathfrak {A} = \left\{\mathbf {A} \subset \mathbb {R}: f (\mathbf {A}) \in \mathfrak {B} \right\},
$$

où B représente la collection des ensembles boréliens. On prouve que A est une σ-algèbre si f est bijective de R dans R. En efet, si $\mathbf { A } \in { \mathfrak { A } }$ , alors $\mathbf A ^ { c } \in \mathfrak { A }$ car $f ( \mathbf { A } ^ { c } ) = f ( \mathbb { R } \setminus \mathbf { A } ) = \mathbb { R } \setminus f ( \mathbf { A } )$ . De plus, si $\left\{ \mathbf { A } _ { n } \right\}$ est une suite d’ensembles de A, alors $f \left( \bigcup _ { n = 1 } ^ { + \infty } \mathbf { A } _ { n } \right) = \bigcup _ { n = 1 } ^ { + \infty } f ( \mathbf { A } _ { n } )$ ce qui prouve que $\stackrel { + \infty } { \bigcup } \mathbf { A } _ { n } \in \mathfrak { A }$ Puisque f est strictement monotone (voir, par exemple, I.3.16 (vol. II)), on ${ \textrm { a } } f \left( \left[ a , b \right] \right) = \left[ f ( a ) , f ( b ) \right] { \mathrm { ~ o u ~ } } f \left( \left[ a , b \right] \right) = \left[ f ( b ) , f ( a ) \right]$ . A contient donc tous les intervalles fermés, donc tous les boréliens. 

II.2.13. 

(a) Soit $\varphi$ la fonction de Cantor définie en II.2.11. On prolonge cette fonction à R tout entier en posant $\varphi ( x ) = 0$ si $x < 0$ et $\varphi ( x ) = 1$ si $x > 1$ et on pose $f ( x ) = x + \varphi ( x )$ . L’application $f$ est alors continue et strictement croissante de R sur R. D’après le résultat du précédent problème, $f$ envoie les ensembles boréliens sur des ensembles boréliens. On pose ${ \bf C } = [ 0 , 1 ] \setminus \bigcup _ { n = 1 } ^ { + \infty } ] a _ { n } , b _ { n } [ ,$ où $\{ ] a _ { n } , b _ { n } [ \}$ est la suite des intervalles qui ont été enlevés durant la construction de l’ensemble de Cantor C. On montre que $m ( f ( \mathbf { C } ) ) = 1$ . Pour cela, on remarque que 

$$
\begin{array}{l} m (f ([ 0, 1 ] \setminus \mathbf {C})) = m \left(\bigcup_ {n = 1} ^ {+ \infty} f \big (] a _ {n}, b _ {n} [)\right) = \sum_ {n = 1} ^ {+ \infty} m \left(f \big (] a _ {n}, b _ {n} [)\right) \\ = \sum_ {n = 1} ^ {+ \infty} m \big (] a _ {n} + \varphi (a _ {n}), b _ {n} + \varphi (b _ {n}) [ \big) \\ = \sum_ {n = 1} ^ {+ \infty} m \big (] a _ {n}, b _ {n} [ \big) = 1. \end{array}
$$

Puisque l’image de $[ 0 , 1 ]$ par $f$ est $[ 0 , 2 ]$ , on obtient 

$$
2 = m ([ 0, 2 ]) = m (f (\mathbf {C})) + m (f ([ 0, 1 ] \setminus \mathbf {C})) = m (f (\mathbf {C})) + 1.
$$

Donc $m ( f ( \mathbf { C } ) ) = 1$ . D’après le résultat de II.1.48, il existe un ensemble non mesurable V contenu dans $f ( \mathbf { C } )$ . Mais alors $\mathbf { A } = f ^ { - 1 } ( \mathbf { V } ) \subset \mathbf { C }$ est mesurable alors que son image $f ( \mathbf { A } ) = f ( f ^ { - 1 } ( \mathbf { V } ) ) = \mathbf { V }$ ne l’est pas. 

(b) Il sufit de prendre $g = f ^ { - 1 }$ où f est une fonction définie comme précé- demment. 

II.2.14. $\mathrm { O n }$ remarque que l’ensemble $\mathbf { A } = f ^ { - 1 } ( \mathbf { V } )$ construit dans la solution du problème précédent est un exemple d’ensemble mesurable qui n’est pas un borélien. En efet, s’il s’agissait d’un borélien, alors d’après le résultat de II.2.12, $f ( \mathbf { A } ) = \mathbf { V }$ serait aussi un borélien, contradiction. 

II.2.15. On suppose d’abord que la fonction continue f vérifie la condition 

$$
\mathbf {E} \subset [ a, b ] \quad \text { et } \quad m (\mathbf {E}) = 0 \quad \text { implique } \quad m (f (\mathbf {E})) = 0.\tag{\( \left( *\right) \}
$$

Si $\mathbf { A } \subset [ a , b ]$ est mesurable, il existe alors un ${ \mathcal { F } } _ { \sigma }$ -ensemble $\mathbf { F } \subset \mathbf { A }$ et un ensemble ${ \bf E } \subset [ a , b ]$ de mesure nulle tels que $\mathbf { A } = \mathbf { F } \cup \mathbf { E }$ (voir II.1.12). Puisque $f ( \mathbf { A } ) = f ( \mathbf { F } ) \cup f ( \mathbf { E } )$ où $f ( \mathbf { F } )$ est un ${ \mathcal { F } } _ { \sigma }$ -ensemble et $m ( f ( \mathbf { E } ) ) = 0 , f ( \mathbf { A } )$ est mesurable. On suppose maintenant que l’image $f ( \mathbf { A } )$ de tout ensemble mesurable A est mesurable. Si la condition ( ) n’est pas vérifiée, il existe alors ${ \bf E } _ { 0 }$ de mesure nulle tel que m $\left( f ( \mathbf { E } _ { 0 } ) \right) > 0$ . D’après II.1.45, il existe un ensemble non mesurable $\mathbf { V } \subset f ( \mathbf { E } _ { 0 } )$ contradiction. 

## II.2.16. Pour tout réel $^ { c , }$ on a

$$
(f \circ g) ^ {- 1} (] - \infty , c [) = g ^ {- 1} \left(f ^ {- 1} (] - \infty , c [)\right).
$$

Par continuité de $f ,$ , l’ensemble $f ^ { - 1 } \left( \left] - \infty \right. , c [ \right)$ est ouvert dans $g ( \mathbf { A } )$ , autrement dit, $f ^ { - 1 } ( ] - \infty , c [ ) = g ( \mathbf { A } ) \cap \mathbf { G }$ , où G est un ouvert de R. En conséquence, 

$$
(f \circ g) ^ {- 1} (] - \infty , c [) = g ^ {- 1} (g (\mathbf {A}) \cap \mathbf {G}) = \mathbf {A} \cap g ^ {- 1} (\mathbf {G})
$$

est un ensemble mesurable. 

II.2.17. L’exemple suivant montre que la réponse est NON. Soit f la fonction définie dans la solution de II.2.13(a). cette fonction est strictement croissante et continue sur [0 , 1] et l’image de [0 , 1] par $f$ est [0 , 2]. De plus, puisque $m ( f ( \mathbf { C } ) ) = 1$ , C étant l’ensemble de Cantor, il existe un ensemble non mesurable $\mathbf { V } \subset f ( \mathbf { C } )$ (voir II.1.48). Il est aussi clair que $\mathbf { A } = f ^ { - 1 } ( \mathbf { V } ) \subset \mathbf { C }$ est mesurable. On pose maintenant $g ( x ) = f ^ { - 1 } ( x )$ pour $x \in [ 0 , 2 ]$ et on note $h = \chi _ { \mathbf { A } }$ la fonction caractéristique de A. Pour voir que h g n’est pas mesurable, on observe que 

$$
\{x \in [ 0, 2 ]: (h \circ g) (x) > 0 \} = \mathbf {V}.
$$

II.2.18. Il sufit d’utiliser les résultats de II.2.5 et II.2.6 et le fait que 

$$
\left(f \circ g\right) ^ {- 1} (\mathbf {G}) = g ^ {- 1} \left(f ^ {- 1} (\mathbf {G})\right).
$$

On notera ici que le résultat de II.2.16 est un cas particulier de II.2.18. 

II.2.19. Soit f la fonction définie dans la solution de II.2.13(a). L’image de [0 , 1] par f est [0 , 2] et $m ( f ( \mathbf { C } ) ) = 1$ C étant l’ensemble de Cantor. D’après le résultat de II.1.48, il existe un ensemble non mesurable $\mathbf { V } \subset f ( \mathbf { C } )$ . De plus, puisque $\mathbf { A } = f ^ { - 1 } ( \mathbf { V } ) \subset \mathbf { C }$ l’ensemble A est mesurable. On peut supposer, sans perte de généralité, que $0 , 1 \in \mathbf { A }$ . On définit 

$$
f _ {1} (x) = \left\{ \begin{array}{l l} f (x) & \text {si} x \in \mathbf {A}, \\ 2 + f (x) & \text {si} x \in [ 0, 1 ] \setminus \mathbf {A} \end{array} \right.
$$

et 

$$
g (x) = \left\{ \begin{array}{l l} f _ {1} (x) & \text { si } x \in [ 0, 1 ], \\ f _ {1} (x - 1) + 2 & \text { si } x \in (\mathbf {A} + 1) \setminus \{1 \}, \\ f _ {1} (x - 1) - 2 & \text { si } x \in ([ 0, 1 ] \setminus \mathbf {A}) + 1. \end{array} \right.
$$

L’application $g$ est alors bijective de $[ 0 , 2 ]$ sur $[ 0 , 4 ]$ . Puisque A est un ensemble mesurable et que $f$ est une fonction mesurable, g est aussi mesurable. Pour prouver que $g ^ { - 1 }$ n’est pas mesurable, on observe d’abord que 

$$
g \left([ 0, 1 ]\right) = g (\mathbf {A}) \cup g \left([ 0, 1 ] \setminus \mathbf {A}\right) = \mathbf {V} \cup \left(2 + ([ 0, 2 ] \setminus \mathbf {V})\right).
$$

Ceci signifie que 

$$
\left(g ^ {- 1}\right) ^ {- 1} \left([ 0, 1 ]\right) = \mathbf {V} \cup \left(2 + \left([ 0, 2 ] \setminus \mathbf {V}\right)\right).
$$

Si $( g ^ { - 1 } ) ^ { - 1 } ( [ 0 , 1 ] )$ est mesurable, alors l’ensemble 

$$
\left(g ^ {- 1}\right) ^ {- 1} \left([ 0, 1 ]\right) \setminus [ 2, 4 ] = \mathbf {V} \setminus \{2 \}
$$

l’est aussi, contradiction. 

II.2.20. On prolonge la fonction $f$ en posant $f ( x ) = f ^ { \prime } ( b ) ( x - b ) + f ( b )$ pour $x > b$ de sorte que la fonction prolongée soit dérivable sur $[ a , + \infty [$ . On observe alors que 

$$
f ^ {\prime} (x) = \lim _ {n \rightarrow + \infty} n \left(f \left(x + \frac {1}{n}\right) - f (x)\right)
$$

pour $x \in [ a , b ]$ . Le résultat découle du théorème 3 et de II.2.7. 

## II.2.21. On pose

$$
\mathbf {A} _ {n} = \left\{x \in \mathbf {A}: | f (x) | > n \right\}, \quad n \in \mathbb {N} ^ {*}.
$$

Si $\mathbf { C } = \{ x \in \mathbf { A } : | f ( x ) | = + \infty \}$ , par hypothèse, $m ( \mathbf { C } ) = 0$ . De plus, 

$$
\mathbf {A} _ {1} \supset \mathbf {A} _ {2} \supset \mathbf {A} _ {3} \supset \dots \quad \text { et } \quad \mathbf {C} = \bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}.
$$

D’après le résultat de II.1.17, lim n + $m ( \mathbf { A } _ { n } ) = \operatorname* { l i m } _ { n  + \infty } m ( \mathbf { C } ) = 0$ . D’où, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que $m ( { \bf A } _ { n _ { 0 } } ) < \varepsilon .$ . On pose donc $\mathbf { B } = \mathbf { A } \setminus \mathbf { A } _ { n _ { 0 } }$ 

II.2.22. Par hypothèse, il existe $\mathbf { A } _ { 0 } \subset \mathbf { A }$ tel que $m ( { \bf A } _ { 0 } ) = 0$ et, pour tout $x \in { \mathbf { A } } _ { 1 } = { \mathbf { A } } \setminus { \mathbf { A } } _ { 0 }$ 

$$
\lim _ {n \to + \infty} f _ {n} (x) = f (x), \quad | f _ {n} (x) | <   + \infty , n \in \mathbb {N} ^ {*}.
$$

Pour des entiers strictement positifs m et n, on définit 

$$
\begin{array}{l} A _ {m, n} = \left\{x \in \mathbf {A} _ {1}: | f _ {j} (x) - f (x) | <   \frac {1}{m} \quad \text { pour   tout } j \geqslant n \right\} \\ = \bigcap_ {j = n} ^ {+ \infty} \left\{x \in \mathbf {A} _ {1}: | f _ {j} (x) - f (x) | <   \frac {1}{m} \right\}. \end{array}
$$

On a 

$$
\mathbf {A} _ {m, 1} \subset \mathbf {A} _ {m, 2} \subset \dots \quad \text { pour } \quad m \in \mathbb {N} ^ {*}
$$

et 

$$
\mathbf {A} _ {1} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {m, n}
$$

car la suite $\{ f _ { n } \}$ converge vers f sur ${ \bf A } _ { 1 }$ . D’après le résultat de II.1.16, 

$$
m (\mathbf {A} _ {1}) = \lim _ {n \to + \infty} m (\mathbf {A} _ {m, n})
$$

et, étant donné $m \in \mathbb { N } ^ { * }$ et $\varepsilon > 0$ il existe un entier strictement positif $n _ { m }$ tel que 

$$
m \left(\mathbf {A} _ {1} \setminus \mathbf {A} _ {m, n _ {m}}\right) = m (\mathbf {A} _ {1}) - m \left(\mathbf {A} _ {m, n _ {m}}\right) <   \frac {\varepsilon}{2 ^ {m}}.
$$

Donc, si 

$$
\mathbf {A} _ {2} = \mathbf {A} _ {0} \cup \bigcup_ {m = 1} ^ {+ \infty} \left(\mathbf {A} _ {1} \setminus \mathbf {A} _ {m, n _ {m}}\right),
$$

alors 

$$
m (\mathbf {A} _ {2}) \leqslant \sum_ {m = 1} ^ {+ \infty} m (\mathbf {A} _ {1} \setminus \mathbf {A} _ {m, n _ {m}}) <   \sum_ {m = 1} ^ {+ \infty} \frac {\varepsilon}{2 ^ {m}} = \varepsilon .
$$

On pose $\mathbf { B } = \mathbf { A } \setminus \mathbf { A } _ { 2 }$ et on note que $\mathbf { B } = \bigcap _ { m = 1 } ^ { + \infty } \mathbf { A } _ { m , n _ { m } }$ Donc si $x \in \mathbf { B }$ alors $x \in \mathbf { A } _ { m , n _ { m } }$ pour $m \in \mathbb { N } ^ { * }$ , ce qui signifie que 

$$
| f _ {j} (x) - f (x) | <   \frac {1}{m} \quad \mathrm{pour} \quad j \geqslant n _ {m}.
$$

Ceci montre que la suite $\left\{ f _ { n } \right\}$ converge uniformément vers $f$ sur B. 

II.2.23. Si $\mathbf { A } = \left[ 0 , + \infty \right[$ et $f _ { n } = \chi _ { [ n , + \infty [ } ,$ alors $\left\{ f _ { n } \right\}$ converge vers $f = 0$ sur A. Supposons $\mathrm { { q u } \mathrm { { i l } } }$ existe B tel que $m ( \mathbf { \dot { A } } \setminus \mathbf { B } ) < \varepsilon \cot \left\{ f _ { n } \right\}$ converge uniformément vers la fonction nulle sur B. Alors $m ( { \bf B } ) = + \infty$ et B est donc un ensemble non borné. Pour tout $n \in \mathbb { N } ^ { * }$ , il existe alors $x _ { n } \in \mathbf { B } \cap [ n , + \infty ]$ et $f ( x _ { n } ) = 1$ , contradiction. 

II.2.24. Supposons d’abord que $m ( \mathbf { A } ) < + \infty$ . D’après le théorème d’Egorov (voir II.2.22), il existe $\mathbf { B } _ { 1 } \subset \mathbf { A }$ tel que $\begin{array} { r } { m ( \mathbf { A } \setminus \mathbf { B } _ { 1 } ) < \frac { 1 } { 2 } } \end{array}$ et $f _ { n }$ converge uniformément sur $\mathbf { B } _ { 1 }$ vers $f .$ En appliquant le théorème d’Egorov à l’ensemble $\mathbf { A } \setminus \mathbf { B } _ { 1 }$ on trouve $\mathbf { B } _ { 2 } ~ \subset ~ ( \mathbf { A } \setminus \mathbf { B } _ { 1 } )$ tel que $m \left( { \bf A } \backslash ( { \bf B } _ { 1 } \cup { \bf B } _ { 2 } ) \right) \ < \ { \frac { 1 } { 2 ^ { 2 } } }$ et $f _ { n }$ converge uniformément sur $\mathbf { B } _ { 2 }$ vers $f .$ On trouve par récurrence une suite d’ensembles mesurables $\{ \mathbf { B } _ { i } \}$ telle que $\mathbf { B } _ { i } \subset \mathbf { A } \backslash \bigcup _ { k = 1 } ^ { i - 1 } \mathbf { B } _ { k } , m \left( \mathbf { A } \backslash \bigcup _ { k = 1 } ^ { i } \mathbf { B } _ { k } \right) < \frac { 1 } { 2 ^ { i } }$ et $f _ { n }$ converge uniformément sur $\mathbf { B } _ { i }$ vers $f .$ On voit, en posant $\mathbf { B } = \bigcup _ { k = 1 } ^ { + \infty } \mathbf { B } _ { k }$ que 

$$
m (\mathbf {A} \setminus \mathbf {B}) = m \left(\mathbf {A} \setminus \bigcup_ {k = 1} ^ {+ \infty} \mathbf {B} _ {k}\right) \leqslant m \left(\mathbf {A} \setminus \bigcup_ {k = 1} ^ {i} \mathbf {B} _ {k}\right) <   \frac {1}{2 ^ {i}}
$$

pour tout $i \in \mathbb { N } ^ { * }$ , ce qui donne $m ( \mathbf { A } \setminus \mathbf { B } ) = 0$ Supposons maintenant que $m ( \mathbf { A } ) = + \infty$ Alors $\mathbf { A } = \bigcup _ { k = 1 } ^ { } \mathbf { A } _ { k }$ où $m ( \mathbf { A } _ { k } ) < + \infty$ et on peut appliquer le résultat prouvé précédemment sur chaque $\mathbf { A } _ { k }$ 

II.2.25. On a $ { \left[ 0 , 1 \right[ = \bigcup _ { n = 0 } ^ { + \infty } \mathbf { V } _ { n } }$ et $\mathbf { V } _ { i } \cap \mathbf { V } _ { j } = \emptyset$ pour $i \neq j$ . Donc si $x \in [ 0 , 1 [ ,$ il existe alors $n _ { 0 }$ tel que $x \in \mathbf { V } _ { n _ { 0 } }$ Mais alors, $x \notin \stackrel { + \infty } { \bigcup } { \mathbf { V } } _ { i }$ pour $n > n _ { 0 }$ ce qui implique $f _ { n } ( x ) = 0$ pour $n > n _ { 0 }$ . Donc, $\operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x ) = 0$ De la solution de II.1.45, on sait que la mesure extérieure $m ^ { * } ( \mathbf { V } _ { n } ) = m ^ { * } ( \mathbf { V } ) = \alpha$ est strictement positive pour tout n. On prend alors $\begin{array} { r } { \varepsilon = \frac { \alpha } { 2 } } \end{array}$ et on suppose, contrairement à l’énoncé, qu’il existe un ensemble mesurable B tel que m $( [ 0 , 1 [ \backslash \mathbf { B } ) < \varepsilon$ et $f _ { n }$ tend uniformément vers 0 sur B. On en déduit alors qu’il existe $n _ { 1 }$ tel que $f _ { n } ( x ) = 0$ pour $n > n _ { 1 }$ et pour tout $x \in \mathbf { B }$ . D’autre part, 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} 0 & \text {si} x \in \bigcup_ {i = 0} ^ {n - 1} \mathbf {V} _ {i}, \\ 1 & \text {si} x \in \bigcup_ {i = n} ^ {+ \infty} \mathbf {V} _ {i}, \end{array} \right.
$$

ce qui implique $\mathbf { B } \subset \bigcup _ { i = 0 } ^ { n - 1 } \mathbf { V } _ { i }$ pour $n > n _ { 1 }$ . Donc, 

$$
m \left([ 0, 1 [ \setminus \mathbf {B}) \geqslant m ^ {*} \left(\bigcup_ {i = n} ^ {+ \infty} \mathbf {V} _ {i}\right) \geqslant m ^ {*} (\mathbf {V} _ {n}) = \alpha , \right.
$$

contradiction. Enfin, on remarque sur cet exemple que l’hypothèse de mesurabilité de $f _ { n }$ est essentielle et ne peut être omise dans le théorème d’Egorov. 

## II.2.26. On définit $f _ { n } , n \in \mathbb { N } ^ { * }$ , par

$$
f _ {n} (x) = \left\{ \begin{array}{l l} 0 & \text {si} x = 0, \\ n & \text {si} 0 <   x \leqslant \frac {1}{n}, \\ \frac {1}{n} & \text {si} \frac {1}{n} <   x \leqslant 1. \end{array} \right.
$$

La limite simple de $\{ f _ { n } \}$ sur $[ 0 , 1 ]$ est la fonction nulle. Si $m ( { \bf B } ) = 1$ , alors max $\{ f _ { n } ( x ) : x \in \mathbf { B } \} = n$ et la convergence ne peut donc pas être uniforme sur B. On remarque sur cet exemple que l’hypothèse $m ( \mathbf { A } \backslash \mathbf { B } ) < \varepsilon$ ne peut pas être remplacée par l’hypothèse $m ( \mathbf { A } \setminus \mathbf { B } ) = 0$ dans le théorème d’Egorov (voir II.2.22). 

II.2.27. On prouve d’abord que la condition est sufisante pour la mesurabilité de f. Soit $c \in \mathbb { R }$ . On pose $\mathbf { A } _ { 0 } = \{ x \in \mathbf { A } : f ( x ) \geqslant c \}$ . Étant donné $\varepsilon > 0$ , il existe un ensemble fermé $\mathbf { F } \subset \mathbf { A }$ tel que $m ( \mathbf { A } \backslash \mathbf { F } ) < \varepsilon$ et la restriction de f à F est continue. Ceci implique que l’ensemble $\mathbf { F } _ { 0 } = \{ x \in \mathbf { F } : f ( x ) \geqslant c \} = \mathbf { A } _ { 0 } \cap \mathbf { F }$ est fermé. Puisque $\mathbf { A } _ { 0 } \backslash \mathbf { F } _ { 0 } \subset \mathbf { A } \backslash \mathbf { F }$ , on a $m ( { \bf A } _ { 0 } \backslash { \bf F } _ { 0 } ) < \varepsilon$ . La mesurabilité de ${ \bf A } _ { 0 }$ se déduit donc de II.1.12(iv) et f est mesurable. On prouve maintenant que la condition est nécessaire. On suppose d’abord que $f$ est une fonction bornée. D’après le théorème d’approximation des fonctions mesurables (théorème 4), il existe une suite $\left\{ \varphi _ { n } \right\}$ de fonctions simples uniformément convergente vers $f$ sur A. $\mathrm { O n }$ note que, pour chaque fonction simple $\varphi _ { n }$ il existe un ensemble fermé ${ \bf F } _ { n }$ tel que $\begin{array} { r } { m ( \mathbf { A } \backslash \mathbf { F } _ { n } ) < \frac { \varepsilon } { 2 ^ { n } } } \end{array}$ et la restriction de $\varphi _ { n }$ à ${ \bf F } _ { n }$ est continue. La restriction de ${ \underset { n = 1 } { \cdots } } \mathbf { F } = \bigcap _ { n = 1 } ^ { \infty } \mathbf { F } _ { n }$ est donc continue et 

$$
m (\mathbf {A} \setminus \mathbf {F}) = m \left(\bigcup_ {n = 1} ^ {+ \infty} (\mathbf {A} \setminus \mathbf {F} _ {n})\right) <   \sum_ {n = 1} ^ {+ \infty} \frac {\varepsilon}{2 ^ {n}} = \varepsilon .
$$

Dans le cas où f n’est pas bornée, on considère la fonction $g ( x ) = \arctan f ( x )$ (donc $f = \tan g )$ et on applique II.2.16. 

II.2.28. Soit A l’ensemble construit dans la solution de II.1.38 et soit $f$ la fonction caractéristique de A. La restriction de f ${ \dot { \hat { \mathbf { a } } } } \ { \mathbb { R } } \backslash { \mathbf { E } }$ est donnée par 

$$
f (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in \mathbf {A} \setminus \mathbf {E}, \\ 0 & \text { si } x \in (\mathbb {R} \setminus \mathbf {A}) \setminus \mathbf {E}. \end{array} \right.
$$

Il découle de la propriété de A que pour tout intervalle ouvert $] \alpha , \beta [$ 

$$
m \left(\left] \alpha , \beta [ \cap (\mathbf {A} \setminus \mathbf {E})\right) > 0 \quad \text { et } \quad m \left(\left] \alpha , \beta [ \cap ((\mathbb {R} \setminus \mathbf {A}) \setminus \mathbf {E})\right) > 0. \right. \right.
$$

Donc, si $x _ { 0 } \in \mathbf { A } \setminus \mathbf { E }$ , alors tout voisinage de $x _ { 0 }$ contient des points de A E et des points de $\left( \mathbb { R } \setminus \mathbf { A } \right) \setminus$ E et f n’est donc pas continue en $x _ { 0 }$ Le même raisonnement s’applique dans le cas où $x _ { 0 } \in ( \mathbb { R } \setminus \mathbf { A } ) \setminus \mathbf { E }$ 

II.2.29. On pose $m _ { f } ( y ) = m \left( \{ x \in [ 0 , a ] : f ( x ) > y \} \right)$ . La fonction $m _ { f }$ est décroissante sur $\mathbb { R } , \operatorname* { l i m } _ { y  + \infty } m _ { f } ( y ) = 0 \mathrm { ~ e t ~ } \operatorname* { l i m } _ { y  - \infty } m _ { f } ( y ) = a$ . De plus, la fonction est continue à droite. En efet, si $\left\{ y _ { n } \right\}$ est une suite décroissante convergente vers y, alors 

$$
\begin{array}{c} m _ {f} (y) = m \left(f ^ {- 1} ([ y, + \infty [)\right) = m \left(\bigcup_ {n = 1} ^ {+ \infty} f ^ {- 1} ([ y _ {n}, + \infty [)\right) \\ = \lim _ {n \to + \infty} m \left(f ^ {- 1} ([ y _ {n}, + \infty [)\right) = \lim _ {n \to + \infty} m _ {f} (y _ {n}). \end{array}
$$

Dans le cas où $y \mapsto m _ { f } ( y )$ est continue et strictement décroissante, sa fonction réciproque est la fonction g cherchée, car 

$$
\begin{array}{c}m _ {g} (y) = m \left( \right.g ^ {- 1} \left( \right.\left] \right. y, + \infty [)\left. \right) = m \left( \right.m _ {f} \left( \right.\left] \right. y, + \infty [)\left. \right)\left. \right.\left. \right.\left. \right.\\= m \left(\left] 0, m _ {f} (y) [) = m _ {f} (y). \right. \right.\end{array}
$$

Si $y _ { 0 }$ est un point de discontinuité de $m _ { f } ,$ on pose alors $g ( x ) \ = \ y _ { 0 }$ pour $x \ \in \ \left] m ( y _ { 0 } ) , m _ { f } ( y _ { 0 } ^ { - } ) \right[$ . Si $m _ { f } ( y ) ~ = ~ x _ { 0 }$ sur un intervalle, on pose alors $g ( x _ { 0 } ) = \operatorname* { i n f } \left\{ y : m _ { f } ( y ) = x _ { 0 } \right\}$ . En prenant en compte les discontinuités et les intervalles où $m _ { f } ( y )$ est constante, on peut vérifier que l’ensemble $\{ x : g ( x ) > y \}$ est un intervalle de longueur $m _ { f } ( y )$ . On remarque enfin qu’on peut définir la fonction g par $g ( x ) = \operatorname* { i n f } \left\{ y : m _ { f } ( y ) \leqslant x \right\}$ 

## II.2.30. Pour $\varepsilon > 0$ , on a

$$
\begin{array}{c} \{x \in \mathbf {A}: | f (x) - g (x) | > \varepsilon \} \subset \left\{x \in \mathbf {A}: | f (x) - f _ {n} (x) | > \frac {\varepsilon}{2} \right\} \\ \cup \left\{x \in \mathbf {A}: | f _ {n} (x) - g (x) | > \frac {\varepsilon}{2} \right\}. \end{array}
$$

D’où, m $( \{ x \in \mathbf { A } : | f ( x ) - g ( x ) | > \varepsilon \} ) = 0$ . De plus, puisque 

$$
\{x \in \mathbf {A}: f (x) \neq g (x) \} = \bigcup_ {k = 1} ^ {+ \infty} \left\{x \in \mathbf {A}: | f (x) - g (x) | > \frac {1}{k} \right\},
$$

la propriété en découle. 

## II.2.31. Soit $\varepsilon > 0$ . Pour $n \in \mathbb { N } ^ { * }$ , on pose

$$
\mathbf {B} _ {n} = \{x \in \mathbf {A}: | f _ {n} (x) - f (x) | > \varepsilon \} \quad \text { et } \quad \mathbf {A} _ {n} = \bigcup_ {k = n} ^ {+ \infty} \mathbf {B} _ {k}.
$$

La suite $\left\{ \mathbf { A } _ { n } \right\}$ est alors une suite décroissante d’ensembles mesurables et, d’après II.1.19 et II.1.21, 

$$
\lim _ {n \to + \infty} m (\mathbf {A} _ {n}) = m \left(\bigcap_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = m \left(\varlimsup_ {n \to + \infty} \mathbf {B} _ {n}\right).
$$

Puisque $\varlimsup _ { n  + \infty } \mathbf { B } _ { n } \subset \{ x \in \mathbf { A } : f _ { n } ( x )$ ne tend pas vers $f ( x ) \}$ et puisque la suite $\left\{ f _ { n } \right\}$ converge vers f p.p. sur A, on obtient $m \left( \frac { \overline { { { \operatorname * { l i m } } } } } { n \longrightarrow + \infty } { \bf B } _ { n } \right) = 0$ et, en consé- quence, $\operatorname* { l i m } _ { n  + \infty } m ( \mathbf { B } _ { n } ) = 0$ 

II.2.32. On choisit $\mathbf { A } = \mathbb { R } _ { + }$ et on pose 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in [ n, n + 1 ], \\ 0 & \text { si } x \in \mathbf {A} \setminus [ n, n + 1 ]. \end{array} \right.
$$

La suite $\{ f _ { n } \}$ converge alors vers la fonction nulle sur A mais, pour tout $n \in \mathbb { N } ^ { * } , m \left( \left\{ x \in \mathbf { A } : f _ { n } ( x ) > { \frac { 1 } { 2 } } \right\} \right) = 1$ 

II.2.33. Il est clair que tout entier n strictement positif peut s’écrire de façon unique comme $n = 2 ^ { k } + r .$ , où $k \in \mathbb N$ et $0 \leqslant r < 2 ^ { k }$ . Pour $n = 2 ^ { k } + r .$ , on définit 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} 1 & \text { si } x \in \big [ \frac {r}{2 ^ {k}}, \frac {r + 1}{2 ^ {k}} \big ], \\ 0 & \text { sinon. } \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/90ef807f40b69e92149bdc70c899c541466d33b1738ee54ea017b455b36daf37.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/3714f4fc1e23ef155fca8d8f227fc2186df8898d0820cc1343d2a5d28abc434f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/2a4f10057a438ef925162f384b5afb10a3bf9c918f9e5e3df981677975fadc79.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/4f99beceeb613471f8419b6c5b3d009f224518b451b75221bb0c14cc75b368ee.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/6d8ee48c1d485e50dacf6a0a63589c070349d7c352dd31c6bf2d26590df33b51.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/a695fe70666e4fa4ff3f4822717696cbbf9ba5c10c284adb068e18fab0c52007.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/de7c6597f5b6aa1bff6547a86f3013590288fd6ade970668e6a2e17d8f8d491c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/194a0a82-cf89-4c60-ae9a-3b744b88fd1a/a0c94e21f0f8ca6041b924df63199cbf0b8aeaca185a5323ee07153520861427.jpg)


Les huit premiers termes de la suite sont représentés ci-dessus. La suite $\{ f _ { n } \}$ converge en mesure vers la fonction nulle sur [0 , 1]. Cependant, elle ne converge vers zéro en aucun point de [0 , 1]. 

II.2.34. La sous-suite $\left\{ f _ { 2 ^ { n } } \right\}$ converge vers zéro sur ]0 , 1]. 

II.2.35. Puisque $\{ f _ { n } \}$ converge en mesure vers f sur A, pour tout entier strictement positif k, il existe $n _ { k }$ tel que 

$$
m \left(\left\{x \in \mathbf {A}: | f _ {n _ {k}} (x) - f (x) | > \frac {1}{k} \right\}\right) \leqslant \frac {1}{2 ^ {k}}.
$$

On peut supposer que la suite $\{ n _ { k } \}$ est strictement croissante. On pose 

$$
\mathbf {A} _ {m} = \mathbf {A} \setminus \bigcup_ {k = m} ^ {+ \infty} \left\{x \in \mathbf {A}: | f _ {n _ {k}} (x) - f (x) | > \frac {1}{k} \right\}.
$$

On a alors 

$$
m (\mathbf {A} \setminus \mathbf {A} _ {m}) \leqslant \sum_ {k = m} ^ {+ \infty} \frac {1}{2 ^ {k}} = \frac {1}{2 ^ {m - 1}}
$$

et, pour $x \in \mathbf { A } _ { m }$ , 

$$
\left| f _ {n _ {k}} (x) - f (x) \right| \leqslant \frac {1}{k} \quad \text { pour } \quad k \geqslant m.
$$

Donc $\left\{ { f _ { n _ { k } } } \right\}$ converge vers f sur $\bigcup _ { m = 1 } ^ { + \infty } \mathbf { A } _ { m } \operatorname { e t } m \left( \mathbf { A } \setminus \bigcup _ { m = 1 } ^ { + \infty } \mathbf { A } _ { m } \right) = 0 .$ 

II.2.36. Soit $x _ { 0 }$ un point de continuité de $f . \mathrm { O n }$ suppose, contrairement à l’énoncé, que $f _ { n } ( x _ { 0 } )$ ne tend pas vers $f ( x _ { 0 } )$ . Il existe alors $\varepsilon > 0$ et une soussuite $f _ { n _ { k } }$ telle que $| f _ { n _ { k } } ( x _ { 0 } ) - f ( x _ { 0 } ) | > \varepsilon \ \mathrm { o u }$ de façon équivalente, 

$$
f _ {n _ {k}} (x _ {0}) - f (x _ {0}) > \varepsilon \quad \text { ou } \quad f _ {n _ {k}} (x _ {0}) - f (x _ {0}) <   - \varepsilon .\tag{*}
$$

Puisque f est continue en $x _ { 0 } .$ , il existe $\delta > 0$ tel que 

$$
f (x _ {0}) - \frac {\varepsilon}{2} <   f (x) <   f (x _ {0}) + \frac {\varepsilon}{2}
$$

dès que $| x - x _ { 0 } | < \delta$ . Par monotonie de $f _ { n _ { k } } , f _ { n _ { k } } ( x ) \geqslant f _ { n _ { k } } ( x _ { 0 } )$ pour $x > x _ { 0 }$ En conséquence, si le premier cas de ( ) est vérifié, alors 

$$
f _ {n _ {k}} (x) - f (x) > f _ {n _ {k}} (x _ {0}) - f (x _ {0}) - \frac {\varepsilon}{2} > \frac {\varepsilon}{2}
$$

pour $x \in ] x _ { 0 } , x _ { 0 } + \delta [$ . D’où 

$$
m \left(\{x \in ] a, b [: | f _ {n _ {k}} (x) - f (x) | > \frac {\varepsilon}{2} \}\right) \geqslant \delta ,
$$

contradiction. 

II.2.37. D’après le théorème de Lusin (voir II.2.27), pour tout $n \in \mathbb { N } ^ { * }$ , il existe un ensemble fermé $\mathbf { F } _ { n } \subset \mathbf { A }$ tel que $\begin{array} { r } { m ( \mathbf { A } \setminus \mathbf { F } _ { n } ) < \frac { 1 } { n } } \end{array}$ et la restriction de $f \mathrm { ~ \hat { a } ~ } \mathbf { F } _ { n }$ est continue. Les ensembles $\mathbf { H } _ { n } = \bigcup _ { i = 1 } ^ { n } \mathbf { F } _ { i }$ sont fermés et la restriction de $f \mathrm { ~ \hat { a } ~ } { \bf H } _ { n }$ est continue. Posons $\mathbf { H } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { H } _ { n }$ H est alors un ${ \mathcal { F } } _ { \sigma }$ -ensemble et $m ( \mathbf { A } \setminus \mathbf { H } ) = 0 .$ D’après le théorème de prolongement de Tietze, il existe un prolongement continu $f _ { n }$ de $f _ { | \mathbf { H } _ { n } }$ défini sur R tel que $f _ { n } = f$ sur $\mathbf { H } _ { n }$ . Il est clair que $f _ { n }$ converge vers f sur H. 

II.2.38. Soit $\mathbf { H } _ { n }$ et H les ensembles définis dans la solution du problème précédent. On pose 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} f (x) & \text { si } x \in \mathbf {H} _ {n}, \\ 0 & \text { si } x \in \mathbf {A} \setminus \mathbf {H} _ {n}. \end{array} \right.
$$

On doit prouver que chaque fonction $f _ { n }$ appartient à la première classe de Baire sur A. Pour cela, on pose $f _ { n , m } ( x ) = f ( x )$ si $x \in \mathbf { H } _ { n }$ et $f _ { n , m } ( x ) = 0$ si dist $\begin{array} { r } { ( x , \mathbf { H } _ { n } ) \geqslant \frac { 1 } { m } } \end{array}$ et on prolonge cette fonction en une fonction continue sur R en utilisant le théorème de prolongement de Tietze (le prolongement est encore noté $f _ { n , m } )$ . On a alors $f _ { n } ( x ) = \operatorname* { l i m } _ { m \to + \infty } f _ { n , m } ( x )$ pour $x \in \mathbf { A }$ . Si maintenant 

$$
g (x) = \lim _ {n \to + \infty} f _ {n} (x) = \left\{ \begin{array}{l l} f (x) & \text { si } x \in \mathbf {H}, \\ 0 & \text { si } x \in \mathbf {A} \setminus \mathbf {H}, \end{array} \right.
$$

alors g est dans la seconde classe de Baire et $f = g { \mathrm { ~ p . p ~ } }$ . sur A. 

## II.3. Intégrale de Lebesgue

II.3.1. Puisque $m ( \mathbb { Q } ) = 0$ , on a $\begin{array} { r } { \int _ { [ 0 , 1 ] } f d m = \int _ { [ 0 , 1 ] } x ^ { 2 } d m = \int _ { 0 } ^ { 1 } x ^ { 2 } d x = \frac { 1 } { 3 } } \end{array}$ . La fonction n’est pas Riemann-intégrable sur $[ 0 , 1 ]$ car f est discontinue en tout point de [0 , 1[ (comparer avec II.1.55). 

## II.3.2. Puisque $m ( \mathbf { C } ) = 0 ,$ , on a

$$
\int_ {[ 0, 1 ]} f d m = \int_ {[ 0, 1 ] \backslash \mathbf {C}} f d m = \sum_ {n = 1} ^ {+ \infty} n 2 ^ {n - 1} \frac {1}{3 ^ {n}} = 3.
$$

II.3.3. Il découle des propriétés de l’intégrale de Lebesgue que 

$$
\int_ {[ 0, 1 ]} f d m = \int_ {0} ^ {1 / 2} \sin (\pi x) d x + \int_ {1 / 2} ^ {1} \cos (\pi x) d x = 0.
$$

II.3.4. Par définition de l’intégrale de Lebesgue, il existe une suite croissante $\left\{ \varphi _ { n } \right\}$ de fonctions simples positives convergente vers $| f |$ sur A telle que 

$$
\int_ {\mathbf {A}} | f | d m = \lim _ {n \to + \infty} \int_ {\mathbf {A}} \varphi_ {n} d m.
$$

Donc, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que 

$$
\int_ {\mathbf {A}} \left(| f | - \varphi_ {n _ {0}}\right) d m = \int_ {\mathbf {A}} | f | d m - \int_ {\mathbf {A}} \varphi_ {n _ {0}} d m <   \frac {\varepsilon}{2}.
$$

Clairement, $\lvert f \rvert - \varphi _ { n _ { 0 } } \geqslant 0$ et $\varphi _ { n _ { 0 } } \leqslant M$ pour un certain M strictement positif. On pose $\delta = \textstyle { \frac { \varepsilon } { 2 M } }$ . Si $\mathbf { B } \subset \mathbf { A }$ et $m ( { \bf B } ) < \delta$ , alors 

$$
\begin{array}{l} \int_ {\mathbf {B}} | f | d m = \int_ {\mathbf {B}} (| f | - \varphi_ {n _ {0}}) d m + \int_ {\mathbf {B}} \varphi_ {n _ {0}} d m \\ \qquad \leqslant \int_ {\mathbf {A}} (| f | - \varphi_ {n _ {0}}) d m + \int_ {\mathbf {B}} M d m <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2 M} M = \varepsilon . \end{array}
$$

II.3.5. On remarque d’abord que $m ( \mathbf { A } _ { n } )$ tend vers 0 lorsque n tend vers + . En efet, puisque 

$$
n \times m (\mathbf {A} _ {n}) \leqslant \int_ {\mathbf {A} _ {n}} | f | d m \leqslant \int_ {\mathbf {A}} | f | d m = M <   + \infty ,
$$

on a $\begin{array} { r l r } { m ( \mathbf { A } _ { n } ) } & { { } \leqslant } & { \frac { M } { n } } \end{array}$ . Le résultat du problème précédent implique alors $\begin{array} { r } { \underset { n  + \infty } { \operatorname* { l i m } } \int _ { \mathbf { A } _ { n } }  f  d m = 0 } \end{array}$ Donc, $\operatorname* { l i m } _ { n \to + \infty } n \ \times \ m ( \mathbf { A } _ { n } ) = 0$ parce que $\begin{array} { r } { n \times m ( \mathbf { A } _ { n } ) \leqslant \int _ { \mathbf { A } _ { n } } | f | } \end{array}$ dm. 

II.3.6. On pose $\mathbf { A } _ { n } = \left\{ x \in \mathbf { A } : f ( x ) > { \frac { 1 } { n } } \right\}$ . On a 

$$
0 = \int_ {\mathbf {A}} f d m \geqslant \int_ {\mathbf {A} _ {n}} f d m \geqslant \int_ {\mathbf {A} _ {n}} \frac {1}{n} d m = \frac {1}{n} m (\mathbf {A} _ {n}) \geqslant 0.
$$

Donc, $m ( { \bf A } _ { n } ) = 0$ et, d’après II.1.18, 

$$
m \left(\{x \in \mathbf {A}: f (x) \neq 0 \}\right) = m \left(\bigcup_ {n = 1} ^ {+ \infty} \mathbf {A} _ {n}\right) = \lim _ {n \rightarrow + \infty} m (\mathbf {A} _ {n}) = 0.
$$

II.3.7. On pose $\mathbf { B } = \{ x \in \mathbf { A } : f ( x ) \geqslant 0 \}$ . On a $\begin{array} { r } { 0 = \int _ { \mathbf { B } } f d m = \int _ { \mathbf { A } } f ^ { + } d m } \end{array}$ D’après le résultat du problème précédent, $f ^ { + } = 0 \mathrm { p . p . }$ sur A. De même, $f ^ { - } = 0 ~ \mathrm { p . p }$ . sur A. 

II.3.8. Supposons, par exemple, que $\begin{array} { l l l } { \int _ { \mathbf { A } } f d m } & { \geqslant } & { 0 } \end{array}$ . On obtient alors, $\textstyle \int _ { \mathbf { A } } | f | d m = \int _ { \mathbf { A } } f$ dm. D’après le résultat de II.3.6, $\textstyle \int _ { \mathbf { A } } \left( \left| f \right| - f \right) d m = 0$ si et seulement si $| f | - f = 0 \ \mathrm { p . p }$ sur A. Dans le cas où $\textstyle \int _ { \mathbf { A } } f d m \leqslant 0$ , on peut appliquer le même raisonnement $\dot { \mathrm { ~ a ~ } } - f$ 

II.3.9. On suppose que $\operatorname* { l i m } _ { n \to + \infty } \mathcal { \int } _ { \mathbf { A } }$ f<sub>n</sub> dm = 0 et on se donne $\varepsilon > 0$ . On pose $\mathbf { A } _ { n } = \left\{ x \in \mathbf { A } : f _ { n } ( x ) > \varepsilon \right\}$ . On a alors 

$$
m (\mathbf {A} _ {n}) = \frac {1}{\varepsilon} \int_ {\mathbf {A} _ {n}} \varepsilon d m \leqslant \frac {1}{\varepsilon} \int_ {\mathbf {A} _ {n}} f _ {n} d m \leqslant \frac {1}{\varepsilon} \int_ {\mathbf {A}} f _ {n} d m.
$$

Donc, $\operatorname* { l i m } _ { n  + \infty } m ( \mathbf { A } _ { n } ) = 0$ 

La suite $\left\{ f _ { n } \right\}$ définie dans la solution de II.2.33 vérifie la condition $\operatorname* { l i m } _ { n  + \infty } \int _ { [ 0 , 1 ] } f _ { n } d m = 0$ mais elle ne converge vers zéro en aucun point de [0 , 1]. 

## II.3.10. Étant donné $\varepsilon > 0$ , on pose $\mathbf { A } _ { n } = \{ x \in \mathbf { A } : | f _ { n } ( x ) | > \varepsilon \}$ . On a

$$
\frac {\varepsilon}{1 + \varepsilon} m (\mathbf {A} _ {n}) \leqslant \int_ {\mathbf {A}} \frac {| f _ {n} |}{1 + | f _ {n} |} d m \leqslant m (\mathbf {A} _ {n}) + \frac {\varepsilon}{1 + \varepsilon} m (\mathbf {A} \setminus \mathbf {A} _ {n}),
$$

ce qui implique le résultat cherché. 

Pour prouver que l’hypothèse $m ( { \bf A } ) < + \infty$ est essentielle, on considère $\textstyle f _ { n } ( x ) = { \frac { 1 } { n x } }$ pour $x \in \mathbb { R } _ { + } ^ { * }$ . On a alors m $\begin{array} { r } { \left( \left\{ x > 0 : \frac { 1 } { n x } > \varepsilon \right\} \right) = \frac { 1 } { \varepsilon n } } \end{array}$ mais pour tout $n \in \mathbb { N } ^ { * }$ 

$$
\int_ {] 0, + \infty [} \frac {1}{1 + n x} d m = + \infty .
$$

II.3.11. On suppose que la fonction f est Lebesgue-intégrable sur A et que la série $\sum _ { k = 0 } ^ { + \infty } k m ( { \bf A } _ { k } )$ diverge. En posant 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} f (x) & \text { si } f (x) <   n, \\ n & \text { si } f (x) \geqslant n, \end{array} \right.
$$

on obtient 

$$
\int_ {\mathbf {A}} f d m \geqslant \int_ {\mathbf {A}} f _ {n} d m \geqslant \sum_ {k = 0} ^ {n - 1} \int_ {\mathbf {A} _ {k}} f d m \geqslant \sum_ {k = 0} ^ {n - 1} k m (\mathbf {A} _ {k}).
$$

Puisque $\operatorname* { l i m } _ { n  + \infty } \sum _ { k = 0 } ^ { n - 1 } k m ( \mathbf { A } _ { k } ) \ = \ + \infty$ on voit que $\textstyle \int _ { \mathbf { A } } f d m \ = \ + \infty$ contradiction. On suppose maintenant que la série $\sum _ { k = 0 } ^ { + \infty } k m ( { \bf A } _ { k } )$ converge. La série $\sum _ { k = 0 } ^ { + \infty } ( k + 1 ) m ( \mathbf { A } _ { k } )$ converge alors aussi. De plus, si on pose $g ( x ) = k + 1$ pour $x \in \mathbf { A } _ { k }$ , alors $0 \leqslant f ( x ) \leqslant g ( x )$ pour $x \in \mathbf { A }$ , d’où 

$$
\int_ {\mathbf {A}} f d m \leqslant \int_ {\mathbf {A}} g d m = \sum_ {k = 0} ^ {+ \infty} (k + 1) m (\mathbf {A} _ {k}) <   + \infty .
$$

II.3.12. Si les $\mathbf { A } _ { k }$ sont les ensembles définis au problème précédent, alors le résultat sera démontré si on prouve que la série $\sum _ { k = 0 } ^ { + \infty } m ( { \bf B } _ { k } )$ converge si et seulement si $\sum _ { k = 0 } ^ { + \infty } k m ( { \bf A } _ { k } )$ converge. On a $\mathbf { B } _ { k } = \mathbf { A } _ { k } \cup \mathbf { A } _ { k + 1 } \cup \cdot \cdot \cdot \mathrm {  ~ e t }$ puisque $\mathbf { A } _ { i } \cap \mathbf { A } _ { j } = \emptyset$ pour $i \neq j$ on obtient $m ( \mathbf { B } _ { k } ) = m ( \mathbf { A } _ { k } ) + m ( \mathbf { A } _ { k + 1 } ) + \cdots . \mathrm { O n }$ pose $b _ { k } = m ( { \bf B } _ { k } )$ et $a _ { k } = m ( \mathbf { A } _ { k } )$ . On a 

$$
\sum_ {k = 1} ^ {n} b _ {k} = \sum_ {k = 0} ^ {n} k a _ {k} + \sum_ {k = n + 1} ^ {+ \infty} n a _ {k}.
$$

Si la série $\sum _ { k = 0 } ^ { + \infty } k a _ { k }$ converge, alors 

$$
\sum_ {k = n + 1} ^ {+ \infty} n a _ {k} \leqslant \sum_ {k = n + 1} ^ {+ \infty} k a _ {k} \xrightarrow [ n \to + \infty ]{} 0
$$

et $\sum _ { k = 0 } ^ { + \infty } b _ { k } < + \infty$ Dans l’autre sens, si $\sum _ { k = 0 } ^ { + \infty } b _ { k } < + \infty$ alors 

$$
\sum_ {k = 0} ^ {n} k a _ {k} = \sum_ {k = 1} ^ {n} b _ {k} - \sum_ {k = n + 1} ^ {+ \infty} n a _ {k} \leqslant \sum_ {k = 1} ^ {+ \infty} b _ {k} <   + \infty .
$$

II.3.13. Les ensembles $\mathbf { A } _ { n }$ sont mesurables et deux à deux disjoints et $\mathbf { A } = \bigcup _ { n = 0 } ^ { + \infty } \mathbf { A } _ { n } \cup \mathbf { B }$ , où $\mathbf { B } = \{ x \in \mathbf { A } : f ( x ) = + \infty \}$ est de mesure nulle. On a 

$$
S (\varepsilon) = \sum_ {n = 0} ^ {+ \infty} n \varepsilon m (\mathbf {A} _ {n}) = \sum_ {n = 0} ^ {+ \infty} \int_ {\mathbf {A} _ {n}} n \varepsilon d m \leqslant \sum_ {n = 0} ^ {+ \infty} \int_ {\mathbf {A} _ {n}} f d m = \int_ {\mathbf {A}} f d m,
$$

car l’intégrale de Lebesgue est dénombrablement additive. De même, 

$$
S (\varepsilon) + \varepsilon m (\mathbf {A}) = \sum_ {n = 0} ^ {+ \infty} (n + 1) \varepsilon m (\mathbf {A} _ {n}) \geqslant \int_ {\mathbf {A}} f d m.
$$

Il s’ensuit que 

$$
\int_ {\mathbf {A}} f d m - \varepsilon m (\mathbf {A}) \leqslant S (\varepsilon) \leqslant \int_ {\mathbf {A}} f d m
$$

et le passage à la limite lorsque $\varepsilon$ tend vers $0$ donne le résultat cherché car $m ( \mathbf { A } ) < + \infty$ 

## II.3.14. D’après le lemme de Fatou (théorème 2),

$$
\begin{array}{l} \int_ {\mathbf {A}} f   d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n}   d m \leqslant \varlimsup_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n}   d m \\ \quad \leqslant \varlimsup_ {n \to + \infty} \left(\int_ {\mathbb {R}} f _ {n}   d m - \int_ {\mathbb {R} \setminus \mathbf {A}} f _ {n}   d m\right) \\ = \lim _ {n \to + \infty} \int_ {\mathbb {R}} f _ {n}   d m - \varliminf_ {n \to + \infty} \int_ {\mathbb {R} \setminus \mathbf {A}} f _ {n}   d m \\ \leqslant \int_ {\mathbb {R}} f   d m - \int_ {\mathbb {R} \setminus \mathbf {A}} f   d m = \int_ {\mathbf {A}} f   d m. \end{array}
$$

Donc, $\operatorname* { l i m } _ { n \to + \infty } \int _ { \mathbf { A } }$ f<sub>n</sub> dm = <sub>A</sub> f dm. 

II.3.15. Puisque $\{ f _ { n } \}$ est uniformément convergente sur A, il existe $n _ { 0 }$ <sup>tel</sup><sub>et,</sub> que $| f _ { n } ( x ) - f _ { n _ { 0 } } ( x ) | \leqslant 1$ pour $n > n _ { 0 }$ et $x \in \mathbf { A }$ Donc, $| f _ { n } | \leqslant | f _ { n _ { 0 } } | + 1$ puisque A est de mesure finie, $\left| f _ { n _ { 0 } } \right| + 1$ est intégrable sur A. Il sufit donc d’appliquer le théorème de convergence dominée de Lebesgue (théorème 3). 

## II.3.16. Supposons d’abord que

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} | f _ {n} - f | ^ {p} d m = 0.
$$

On a alors, d’après l’inégalité de Minkowski (voir I.6.35), 

$$
\left\| f _ {n} \right\| _ {p} \leqslant \left\| f _ {n} - f \right\| _ {p} + \left\| f \right\| _ {p} \quad \text { et } \quad \left\| f \right\| _ {p} \leqslant \left\| f _ {n} - f \right\| _ {p} + \left\| f _ {n} \right\| _ {p},
$$

d’où $\left| \left\| f _ { n } \right\| _ { p } - \left\| f \right\| _ { p } \right| \leqslant \left\| f _ { n } - f \right\| _ { p } .$ ce qui montre que 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {A}} | f _ {n} | ^ {p} d m = \int_ {\mathbf {A}} | f | ^ {p} d m.
$$

Pour prouver l’implication réciproque, on suppose d’abord que A est de mesure finie. Il découle de la continuité absolue de l’intégrale de Lebesgue (voir, par exemple, II.3.4) que, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\textstyle \int _ { \mathbf { B } } | f | ^ { p } d m < \varepsilon$ si $m ( { \bf B } ) < \delta$ . D’après le théorème d’Egorov (voir II.2.22), il existe $\mathbf { C } \subset \mathbf { A }$ tel que $m ( \mathbf { C } ) < \delta$ et $f _ { n } \underset { \mathbf { A } \backslash \mathbf { C } } { \implies } f$ . D’après II.3.14, on a alors 

$$
\lim _ {n \to + \infty} \int_ {\mathbf {C}} | f _ {n} | ^ {p} d m = \int_ {\mathbf {C}} | f | ^ {p} d m.
$$

Donc, pour n sufisamment grand, 

$$
\begin{array}{l} \int_ {\mathbf {A}} | f _ {n} - f | ^ {p}   d m = \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | ^ {p}   d m + \int_ {\mathbf {C}} | f _ {n} - f | ^ {p}   d m \\ \qquad \leqslant \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | ^ {p}   d m + 2 ^ {p} \left(\int_ {\mathbf {C}} | f | ^ {p}   d m + \int_ {\mathbf {C}} | f _ {n} | ^ {p}   d m\right) \\ \qquad \leqslant \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | ^ {p}   d m + 2 ^ {p + 1} \int_ {\mathbf {C}} | f | ^ {p}   d m + \varepsilon \\ \qquad \leqslant \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | ^ {p}   d m + (2 ^ {p + 1} + 1)   \varepsilon . \end{array}
$$

Il sufit maintenant d’appliquer le résultat de II.3.15. 

Si $m ( \mathbf { A } ) = + \infty$ , étant donné $\varepsilon > 0$ , on trouve alors un sous-ensemble B de A de mesure finie tel que 

$$
\int_ {\mathbf {A}} | f | ^ {p} d m <   \int_ {\mathbf {B}} | f | ^ {p} d m + \varepsilon .
$$

En efet, en prenant 

$$
g _ {n} (x) = \left\{ \begin{array}{l l} | f (x) | ^ {p} & \text { si } x \in \mathbf {A} \cap [ - n, n ], \\ 0 & \text { si } x \in \mathbf {A} \setminus [ - n, n ], \end{array} \right.
$$

on obtient, par le théorème de convergence monotone de Lebesgue (théorème 1), 

$$
\lim _ {n \rightarrow + \infty} \int_ {\mathbf {A}} g _ {n} d m = \lim _ {n \rightarrow + \infty} \int_ {\mathbf {A} \cap [ - n, n ]} | f | ^ {p} d m = \int_ {\mathbf {A}} | f | ^ {p} d m.
$$

Il sufit donc de prendre $\mathbf { B } = \mathbf { A } \cap [ - n _ { 0 } , n _ { 0 } ]$ avec $n _ { 0 }$ sufisamment grand. Mais alors, pour n sufisamment grand, 

$$
\begin{array}{l} \int_ {\mathbf {A}} | f _ {n} - f | ^ {p} d m = \int_ {\mathbf {B}} | f _ {n} - f | ^ {p} d m + \int_ {\mathbf {A} \backslash \mathbf {B}} | f _ {n} - f | ^ {p} d m \\ \qquad \leqslant \int_ {\mathbf {B}} | f _ {n} - f | ^ {p} d m + 2 ^ {p + 1} \int_ {\mathbf {A} \backslash \mathbf {B}} | f | ^ {p} d m + \varepsilon \\ \qquad \leqslant \int_ {\mathbf {B}} | f _ {n} - f | ^ {p} d m + (2 ^ {p + 1} + 1) \varepsilon <   (2 ^ {p + 1} + 2) \varepsilon , \end{array}
$$

la dernière inégalité se déduisant de la première partie de la démonstration. 

II.3.17. On a $g - f _ { n } \geqslant 0$ et $g + f _ { n } \geqslant 0$ . D’après le lemme de Fatou (théorème 2), 

$$
\int_ {\mathbf {A}} \varliminf_ {n \to + \infty} (f _ {n} + g) d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} (f _ {n} + g) d m
$$

et 

$$
\int_ {\mathbf {A}} \varliminf_ {n \to + \infty} (g - f _ {n}) d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} (g - f _ {n}) d m.
$$

En utilisant donc les propriétés des limites inférieures et supérieures (voir, par exemple, II.4.19 (vol. I) et II.4.21 (vol. I)), on obtient 

$$
\int_ {\mathbf {A}} \varliminf_ {n \to + \infty} f _ {n} d m + \int_ {\mathbf {A}} g d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m + \int_ {\mathbf {A}} g d m
$$

et 

$$
\int_ {\mathbf {A}} g d m - \int_ {\mathbf {A}} \varlimsup_ {n \to + \infty} f _ {n} d m \leqslant \int_ {\mathbf {A}} g d m - \varlimsup_ {n \to + \infty} \int_ {\mathbf {A}} f _ {n} d m.
$$

Puisque g est intégrable, le résultat suit. 

II.3.18. On a $\sum _ { n = 1 } ^ { + \infty } f _ { n } ( x ) = 1$ et $\begin{array} { r c l } { { \int _ { } } } & { { \displaystyle \mathrm { { 1 } } \sum _ { n = 1 } ^ { + \infty } f _ { n } d m } } & { { = } } & { { 1 } } \end{array}$ Par ailleurs, $\int _ { \log , 1 [ } f _ { n }$ dm = 0 pour $n \in \mathbb { N } ^ { * }$ . De plus, puisque 

$$
\int_ {] 0, 1 [} | f _ {n} | d m = \int_ {0} ^ {\frac {n}{n + 1}} f _ {n} (x) d x + \int_ {\frac {n}{n + 1}} ^ {1} - f _ {n} (x) d x = \frac {2}{\left(1 + \frac {1}{n}\right) ^ {n}} \times \frac {1}{n + 1},
$$

on voit que $\sum _ { n = 1 } ^ { + \infty } \int _ { \left] 0 , 1 \right[ } \left. f _ { n } \right. d m = + \infty .$ 

II.3.19. Le théorème de convergence monotone de Lebesgue (théorème 1) implique 

$$
\sum_ {n = 1} ^ {+ \infty} \int_ {\mathbf {A}} | f _ {n} | d m = \int_ {\mathbf {A}} \sum_ {n = 1} ^ {+ \infty} | f _ {n} | d m <   + \infty
$$

et la série $\sum _ { n = 1 } ^ { + \infty } | f _ { n } |$ converge donc p.p. Ceci implique alors la convergence p.p. de $\sum _ { n = 1 } ^ { + \infty } f _ { n }$ . Il sufit maintenant d’appliquer le théorème de convergence dominée de Lebesgue (théorème 3). 

II.3.20. Soit $\varepsilon > 0$ . Par équi-intégrabilité de $f _ { n }$ il existe $\delta > 0$ tel que $\textstyle \int _ { \mathbf { B } } | f _ { n } | d m < { \frac { \varepsilon } { 2 } }$ pour $n \in \mathbb { N } ^ { * }$ dès que m $( { \bf B } ) < \delta$ . On note alors que si $m ( { \mathbf { B } } ) < \delta$ d’après le lemme de Fatou (théorème 2), 

$$
\int_ {\mathbf {B}} | f | d m \leqslant \varliminf_ {n \to + \infty} \int_ {\mathbf {B}} | f _ {n} | d m \leqslant \frac {\varepsilon}{2},
$$

où $f ( x ) = \operatorname* { l i m } _ { n \to + \infty } f _ { n } ( x )$ . D’après le théorème d’Egorov (voir II.2.22), il existe $\mathbf { C } \subset \mathbf { A }$ tel que m $( \mathbf { C } ) < \delta$ et $f _ { n } \underset { \mathbf { A } \backslash \mathbf { C } } { \implies } f$ . Donc, 

$$
\begin{array}{l} \int_ {\mathbf {A}} | f _ {n} - f | d m = \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | d m + \int_ {\mathbf {C}} | f _ {n} - f | d m \\ \leqslant \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | d m + \int_ {\mathbf {C}} | f _ {n} | d m + \int_ {\mathbf {C}} | f | d m \\ \leqslant \int_ {\mathbf {A} \backslash \mathbf {C}} | f _ {n} - f | d m + \varepsilon . \end{array}
$$

Il sufit maintenant d’appliquer le résultat de II.3.15. 

II.3.21. On suppose, contrairement à l’énoncé, que la suite $\left\{ a _ { n } \right\}$ définie par $a _ { n } = \textstyle \int _ { \mathbf { A } } f _ { n }$ dm ne converge pas vers $\begin{array} { r } { a = \int _ { \mathbf { A } } f d m } \end{array}$ . Il existe alors une soussuite $\{ a _ { m _ { n } } \}$ qui converge vers $b \neq a$ . Par ailleurs, d’après le théorème de Riesz (voir II.2.35), il existe une sous-suite $\{ f _ { m _ { k _ { n } } } \}$ convergente vers f p.p. sur A. Donc, d’après le théorème de convergence dominée de Lebesgue (théorème 3), $a _ { m _ { k _ { n } } }$ tend vers a lorsque n tend vers $+ \infty$ , contradiction. 

## II.3.22. La démonstration est semblable à celle du problème précédent.

II.3.23. On remarque d’abord que, d’après II.2.16, les fonctions $g ( f _ { n } )$ et $g ( f )$ sont mesurables sur A. Clairement, g est uniformément continue sur $[ - C , C ]$ et, étant donné $\varepsilon > 0$ , il existe donc $\delta > 0$ tel que 

$$
\left| g (f _ {n} (x)) - g (f (x)) \right| <   \varepsilon
$$

pour tout $x \in \mathbf { A }$ et tout $n \in \mathbb { N } ^ { * }$ pour lesquels $| f _ { n } ( x ) - f ( x ) | < \delta$ . Il s’ensuit que 

$$
\left\{x \in \mathbf {A}: | g (f _ {n} (x)) - g (f (x)) | \geqslant \varepsilon \right\} \subset \left\{x \in \mathbf {A}: | f _ {n} (x) - f (x) | \geqslant \delta \right\},
$$

ce qui prouve que $g ( f _ { n } )$ tend vers $g ( f )$ en mesure. De plus, $m ( \mathbf { A } ) < + \infty$ et $| g ( f _ { n } ( x ) ) | \leqslant M$ où $M = \operatorname* { m a x } { \big \{ } | g ( x ) | : x \in [ - C , C ] { \big \} }$ et on peut appliquer le résultat de II.3.21. 

II.3.24. On peut appliquer un raisonnement semblable à celui utilisé dans la solution du problème précédent. 

II.3.25. 

(i) On sait qu’il existe des suites croissantes de fonctions positives simples $\{ \varphi _ { 1 , n } \}$ et $\left\{ \varphi _ { 2 , n } \right\}$ définies sur $[ a , b ]$ telles que $\varphi _ { 1 , n }$ tend vers $f ^ { + }$ et $\varphi _ { 2 , n }$ tend vers $f ^ { - }$ . On voit, en posant $\varphi _ { n } = \varphi _ { 1 , n } - \varphi _ { 2 , n }$ , que $\left\{ \varphi _ { n } \right\}$ est une suite de fonctions simples convergente vers $f$ telle que $| \varphi _ { n } | \leqslant | f |$ . Puisque $| \varphi _ { n } - f | ^ { p }$ tend vers 0 et $| \varphi _ { n } - f | ^ { p } \leqslant 2 ^ { p + 1 } | f | ^ { p }$ , le théorème de convergence dominée de Lebesgue (théorème 3) implique 

$$
\lim _ {n \to + \infty} \int_ {[ a, b ]} | \varphi_ {n} - f | ^ {p} d m = 0.
$$

(ii) Il ressort de (i) qu’il sufit de montrer que si $\chi _ { \mathbf { A } }$ est la fonction caractéristique d’un ensemble mesurable $\textbf { A } \subset [ a , b ]$ étant donné $\delta > 0$ , il existe alors une fonction en escalier $\psi$ telle que $\begin{array} { r } { \int _ { [ a , b ] } | \chi _ { \mathbf { A } } - \psi | ^ { p } } \end{array}$ dm $< \delta$ D’après II.1.12, il existe un ensemble ouvert G tel que ${ \textbf { G } } \subset { \textbf { A } }$ et $m ( \mathbf { A } \backslash \mathbf { G } ) < \delta$ . Mais $\mathbf { G }$ est la réunion dénombrable d’intervalles ouverts disjoints $] a _ { i } , b _ { i } [$ . On a donc 

$$
m (\mathbf {G}) = \sum_ {i = 1} ^ {+ \infty} (b _ {i} - a _ {i}) <   m (\mathbf {A}) + \delta .
$$

Soit $\psi$ la fonction caractéristique de $[ a , b ] \cap \bigcup _ { i = 1 } ^ { N } ] a _ { i } , b _ { i } [$ [ où $N$ est sufisamment grand. Si h est la fonction caractéristique de $[ a , b ] \cap \bigcup _ { i = 1 } ^ { + \infty } ] a _ { i } , b _ { i } [ .$ d’après l’inégalité de Minkowski (voir I.6.35), 

$$
\begin{array}{l} \| \chi_ {\mathbf {A}} - \psi \| _ {p} \leqslant \| \chi_ {\mathbf {A}} - h \| _ {p} + \| h - \psi \| _ {p} \\ \quad \leqslant \left(m \left(\bigcup_ {i = 1} ^ {+ \infty} ] a _ {i}, b _ {i} [ \setminus \mathbf {A}\right)\right) ^ {1 / p} + \left(m \left(\bigcup_ {i = N + 1} ^ {+ \infty} ] a _ {i}, b _ {i} [\right)\right) ^ {1 / p} \\ <   \delta^ {1 / p} + \delta^ {1 / p} = 2 \delta^ {1 / p}. \end{array}
$$

Puisque l’on peut choisir $\delta > 0$ arbitrairement petit, la démonstration est complète. 

II.3.26. D’après II.1.38, il existe un sous-ensemble mesurable A de $[ a , b ]$ tel que 

$$
m \left(\mathbf {A} \cap ] \alpha , \beta [) > 0 \quad \text { et } \quad m \left(\left([ a, b ] \setminus \mathbf {A}\right) \cap ] \alpha , \beta [) > 0 \right. \right.
$$

pour tout intervalle $] \alpha , \beta [ \subset [ a , b ]$ . On va prouver que $f = \chi _ { \mathbf { A } }$ a la propriété voulue. En efet, si $\psi$ est une fonction en escalier égale à c sur $] \alpha , \beta [ \subset [ a , b ]$ alors 

$$
\left\| \chi_ {\mathbf {A}} - \psi \right\| _ {\infty} \geqslant \max \left\{| c |, | 1 - c | \right\} \geqslant \frac {1}{2}.
$$

On note ici que cet exemple montre que le résultat énoncé en II.3.25(ii) est faux lorsque $p = + \infty$ 

II.3.27. Il ressort du résultat de II.3.25 que, étant donné $\varepsilon > 0$ , il existe une fonction en escalier $\psi$ telle que $\begin{array} { r } { \| f - \psi \| _ { \infty } < \frac { \varepsilon } { 2 } } \end{array}$ . Il sufit donc de prouver qu’il existe une fonction continue $g$ telle que $\lceil \rceil \psi - g \rceil \rceil _ { p } ~ < ~ \frac { \varepsilon } { 2 }$ On pose $M = \operatorname* { s u p } \left\{ | \psi ( x ) | : x \in [ a , b ] \right\}$ et on construit une fonction g afine par morceaux sur $[ a , b ]$ telle que m $\begin{array} { r } { ( \{ x \in [ a , b ] : \psi ( x ) \neq g ( x ) \} ) < \left( \frac { \varepsilon } { 4 M } \right) ^ { p } \mathrm { e t } | g ( x ) | \leqslant M } \end{array}$ . On a alors 

$$
\begin{array}{l} \| \psi - g \| _ {p} = \left(\int_ {[ a, b ]} | \psi - g | ^ {p}   d m\right) ^ {1 / p} \\ \leqslant ((2 M) ^ {p}   m   (\{x \in [ a  , b ]: \psi (x) \neq g (x) \})) ^ {1 / p} <   \frac {\varepsilon}{2}. \end{array}
$$

II.3.28. Pour $a < c < b _ { \mathrm { : } }$ , on pose $\mathbf { A } = \left[ a , c \right]$ et $f = \chi _ { \mathbf { A } }$ . Si $g$ est une fonction continue sur $[ a , b ]$ , alors $\operatorname* { l i m } _ { x \to c ^ { - } } g ( x ) = \operatorname* { l i m } _ { x \to c ^ { + } } g ( x ) = g ( c )$ . Donc, 

$$
\left\| f - g \right\| _ {\infty} \geqslant \max \left\{\left| g (c) \right|, \left| g (c) - 1 \right| \right\} \geqslant \frac {1}{2}.
$$

II.3.29. On remarque d’abord que, d’après II.2.16, les fonctions $g ( f _ { n } ) , g ( f )$ et $g ( G )$ sont mesurables sur A. Comme dans la solution de II.3.23, on peut montrer que $g ( f _ { n } )$ tend vers $g ( f )$ en mesure sur $[ a , b ]$ . On prouve maintenant que $g ( G )$ est intégrable sur $[ a , b ]$ . D’après II.3.27, étant donné $\varepsilon > 0$ , il existe une fonction continue $h$ telle que $\int _ { [ a , b ] } | G - h |$ dm $< \varepsilon$ . Donc, 

$$
\begin{array}{c} \int_ {[ a, b ]} | g (G) |   d m \leqslant \int_ {[ a, b ]} | g (G) - g (h) |   d m + \int_ {[ a, b ]} | g (h) |   d m \\ \leqslant L \varepsilon + \int_ {[ a, b ]} | g (h) |   d m, \end{array}
$$

où $L$ est la constante de Lipschitz de $g .$ Puisque $g ( h )$ est continue, $g ( G )$ est intégrable sur $[ a , b ]$ . Le résultat découle alors de II.3.21. 

II.3.30. On trouve d’abord un intervalle fermé $[ a , b ]$ et une fonction h bornée et mesurable sur A s’annulant à l’extérieur de $[ a , b ]$ et vérifiant 

$$
\int_ {\mathbf {A}} | f - h | ^ {p} d m <   \frac {\varepsilon}{3}.\tag{\((*)\}
$$

Pour cela, on considère la suite de fonctions définies par 

$$
f _ {n} (x) = \left\{ \begin{array}{l l} f (x) & \text { si } x \in [ - n  , n ] \cap \mathbf {A} \text { et } | f (x) | \leqslant n, \\ n & \text { si } x \in [ - n  , n ] \cap \mathbf {A} \text { et } f (x) > n, \\ - n & \text { si } x \in [ - n  , n ] \cap \mathbf {A} \text { et } f (x) <   - n, \\ 0 & \text { si } x \notin [ - n  , n ]. \end{array} \right.
$$

$\mathrm { L a }$ suite $f _ { n }$ tend vers $f _ { \mathrm { ~ \tiny ~ \textnormal ~ { ~ p . p . ~ } ~ } }$ sur A et $\begin{array} { r l r } { | f _ { n } | ^ { p } } & { { } \leqslant } & { | f | ^ { p } } \end{array}$ D’après le théorème de convergence dominée de Lebesgue (voir théorème 3), $\begin{array} { r } { \underset { n  + \infty } { \operatorname* { l i m } } \int _ { \mathbf { A } } | f _ { n } | ^ { p } d m = \int _ { \mathbf { A } } | f | ^ { p } d m } \end{array}$ En utilisant le résultat de II.3.16, on voit ${ \mathrm { q u e } } \operatorname* { l i m } _ { n  + \infty } \int _ { \mathbf { A } } | f _ { n } - f | ^ { p } d m = 0 .$ On peut donc choisir N sufisamment grand et poser $h = f _ { N }$ et $[ a , b ] = [ - N , N ]$ Ceci prouve la proposition énoncée au début. D’après le théorème de Lusin (voir II.2.27), il existe alors un ensemble fermé $\mathbf { F } \subset \mathbf { A } \cap [ - N , N ]$ tel que h soit continue sur $\mathbf { F }$ et 

$$
m (\mathbf {A} \cap [ - N, N ] \setminus \mathbf {F}) <   \frac {\varepsilon}{3 (2 N) ^ {p}}.
$$

Puis, d’après le théorème de prolongement de Tietze, il existe une fonction continue g telle que $| g | \leqslant N$ et $g \ = \ h$ sur $\mathbf { F } \cup \left] - \infty , - N - \textstyle { \frac { \varepsilon } { 6 N ^ { p } } } \right.$ $\begin{array} { r } { \left[ N + \frac { \varepsilon } { 6 N ^ { p } } , + \infty \right] } \end{array}$ . Mais alors, 

$$
\begin{array}{l} \int_ {\mathbf {A}} | h - g | ^ {p} d m \leqslant \int_ {\mathbf {A} \cap [ - N, N ] \backslash \mathbf {F}} | h - g | ^ {p} d m + \int_ {[ - N - \frac {\varepsilon}{6 N ^ {p}}, - N ]} | h - g | ^ {p} d m \\ \qquad + \int_ {[ N, N + \frac {\varepsilon}{6 N ^ {p}} ]} | h - g | ^ {p} d m \\ \leqslant \frac {\varepsilon}{3 (2 N) ^ {p}} (2 N) ^ {p} + 2 \frac {\varepsilon}{6 N ^ {p}} N ^ {p} = \frac {2 \varepsilon}{3}. \end{array}
$$

Ceci, combiné avec ( ), montre que la fonction g résout notre problème. 

## II.3.31. On remarque, avec le lemme de Fatou (théorème 2), que

$$
\int_ {[ a, b ]} | f | ^ {p} d m \leqslant \varliminf_ {n \to + \infty} \int_ {[ a, b ]} | f _ {n} | ^ {p} d m \leqslant C ^ {p}
$$

et $| f | ^ { p }$ est donc intégrable sur $[ a , b ]$ . On prouve maintenant que $f _ { n }$ est équiintégrable sur $[ a , b ]$ . En efet, étant donné $\varepsilon > 0$ il existe $\begin{array} { r } { \delta = \frac { \varepsilon ^ { q } } { C ^ { q } } } \end{array}$ tel que si $m ( { \mathbf { B } } ) < \delta$ , d’après l’inégalité de Hölder (voir I.6.27), 

$$
\int_ {\mathbf {B}} | f _ {n} | d m \leqslant \| f _ {n} \| _ {p} (m (\mathbf {B})) ^ {\frac {1}{q}} \leqslant C \delta^ {\frac {1}{q}} = \varepsilon
$$

et, d’après II.3.20, 

$$
\lim _ {n \rightarrow + \infty} \int_ {[ a, b ]} f _ {n} d m = \int_ {[ a, b ]} f d m.
$$

On prouve tout aussi facilement que cette égalité est vérifiée lorsqu’on remplace $[ a , b ]$ par tout sous-intervalle $[ a _ { i } , b _ { i } ]$ de $[ a , b ]$ . Donc, si S est une fonction en escalier sur $[ a , b ]$ , alors 

$$
\lim _ {n \rightarrow + \infty} \int_ {[ a, b ]} f _ {n} S d m = \int_ {[ a, b ]} f S d m.
$$

Il découle de l’équi-intégrabilité de $| f _ { n } | ^ { p }$ que 

$$
\lim _ {n \rightarrow + \infty} \int_ {[ a, b ]} | f _ {n} | ^ {p} d m = \int_ {[ a, b ]} | f | ^ {p} d m.
$$

Donc, d’après II.3.16, $\| f _ { n } - f \| _ { p }$ tend vers 0. Si $g \in L ^ { q } [ a , b ]$ on a alors, avec l’inégalité de Hölder, 

$$
\int_ {[ a, b ]} | f _ {n} g - f g | d m \leqslant \| f _ {n} - f \| _ {p} \| g \| _ {q}
$$

et le résultat suit. 

II.3.32. Puisque $| g _ { n } | \leqslant C$ on remarque d’abord que l’on a $| g _ { n } f | ^ { p } \leqslant C ^ { p } | f | ^ { p }$ et, d’après le théorème de convergence dominée de Lebesgue (théorème 3), $\int _ { [ a , b ] } | g _ { n } f | ^ { p }$ dm tend vers $\int _ { [ a , b ] } | g f | ^ { p }$ dm. Donc, d’après le résultat de II.3.16, la suite $\{ g _ { n } f \}$ converge vers $\dot { g f }$ en norme dans $L ^ { p } [ a , b ]$ . De plus, 

$$
\begin{array}{c} \int_ {[ a, b ]} | f _ {n} g _ {n} - f g | ^ {p}   d m \leqslant 2 ^ {p} \left(\int_ {[ a, b ]} | g _ {n} | ^ {p}   | f _ {n} - f | ^ {p}   d m + \int_ {[ a, b ]} | f g _ {n} - f g | ^ {p}   d m\right) \\ \leqslant 2 ^ {p} \left(C ^ {p}   \| f _ {n} - f \| _ {p} ^ {p} + \| f g _ {n} - f g \| _ {p} ^ {p}\right) \end{array}
$$

et le résultat cherché suit. 

II.3.33. On renvoie le lecteur à la remarque ouvrant cette section pour la définition de $\| f \| _ { \infty } . \operatorname { S i } \| f \| _ { \infty } = 0$ , le résultat est évident. Supposons que $\| f \| _ { \infty } > 0$ Puisque $| f ( x ) | \leqslant \| f \| _ { \infty } \mathrm { p . p . }$ , on voit que 

$$
\varlimsup_ {p \rightarrow + \infty} \left(\int_ {[ a, b ]} | f | ^ {p} d m\right) ^ {1 / p} \leqslant \lim _ {p \rightarrow + \infty} (b - a) ^ {1 / p} \| f \| _ {\infty} = \| f \| _ {\infty}.
$$

D’autre part, étant donné $0 < \varepsilon < \| f \| _ { \infty }$ , on a 

$$
m \left(\{x: | f (x) | > \| f \| _ {\infty} - \varepsilon \}\right) = \delta > 0,
$$

d’où 

$$
\int_ {[ a, b ]} | f | ^ {p} d m \geqslant (\| f \| _ {\infty} - \varepsilon) ^ {p} \delta ,
$$

ce qui implique 

$$
\varliminf_ {p \to + \infty} \left(\int_ {[ a, b ]} | f | ^ {p} d m\right) ^ {1 / p} \geqslant \| f \| _ {\infty} - \varepsilon .
$$

On obtient le résultat cherché en faisant tendre $\varepsilon$ vers 0. 

II.3.34. On prouve d’abord que si $\varphi$ est convexe sur $\mathbb { R }$ , alors le graphe de $\varphi$ admet au moins une droite support en tout $x _ { 0 } \in \mathbb { R }$ , c’est-à-dire une droite passant par le point $( x _ { 0 } , \varphi ( x _ { 0 } ) )$ et se trouvant sous le graphe de $\varphi .$ . Pour ce faire, on remarque que si $\varphi$ est convexe, elle admet alors des dérivées à gauche et $\mathrm { { \dot { a } } }$ droite $\varphi _ { + } ^ { \prime }$ et $\varphi _ { - } ^ { \prime }$ et, pour $x < x _ { 0 } < x _ { 1 }$ 

$$
\frac {\varphi (x) - \varphi (x _ {0})}{x - x _ {0}} \leqslant \varphi_ {-} ^ {\prime} (x _ {0}) \leqslant \varphi_ {+} ^ {\prime} (x _ {0}) \leqslant \frac {\varphi (x _ {1}) - \varphi (x _ {0})}{x _ {1} - x _ {0}}
$$

(voir, par exemple, II.4.19 (vol. II)). Il s’ensuit que $y = A ( x - x _ { 0 } ) + \varphi ( x _ { 0 } )$ est une droite support en $x _ { 0 }$ si et seulement si $\varphi _ { - } ^ { \prime } ( x _ { 0 } ) \leqslant A \leqslant \varphi _ { + } ^ { \prime } ( x _ { 0 } )$ . Notre proposition est donc prouvée. On prend alors 

$$
x _ {0} = \frac {1}{b - a} \int_ {[ a, b ]} f d m
$$

et $y = A ( x - x _ { 0 } ) + \varphi ( x _ { 0 } )$ une droite support en $x _ { 0 }$ . On a 

$$
\varphi (f (x)) \geqslant A (f (x) - x _ {0}) + \varphi (x _ {0}).
$$

Une intégration de chacun des membres de cette inégalité par rapport à x donne le résultat cherché. 

II.3.35. On pose $\begin{array} { r } { p = { \frac { p _ { 2 } } { p _ { 1 } } } \operatorname { e t } { \frac { 1 } { p } } + { \frac { 1 } { p ^ { \prime } } } = 1 } \end{array}$ . On a alors, avec l’inégalité de Hölder (voir I.6.27), 

$$
\begin{array}{c} \int_ {\mathbf {A}} | f | ^ {p _ {1}}   d m \leqslant \left(\int_ {\mathbf {A}} | f | ^ {p p _ {1}}   d m\right) ^ {1 / p} \left(\int_ {\mathbf {A}} 1 ^ {p ^ {\prime}}   d m\right) ^ {1 / p ^ {\prime}} \\ = \left(\int_ {\mathbf {A}} | f | ^ {p _ {2}}   d m\right) ^ {1 / p} (m (\mathbf {A})) ^ {1 / p ^ {\prime}} <   + \infty . \end{array}
$$

II.3.36. On pose $\begin{array} { r } { r = \alpha p _ { 1 } + ( 1 - \alpha ) p _ { 2 } , 0 < \alpha < 1 . \mathrm { ~ S i ~ } p = \frac { 1 } { \alpha } \cot \frac { 1 } { p } + \frac { 1 } { p ^ { \prime } } = 1 } \end{array}$ alors $\begin{array} { r } { p ^ { \prime } = \frac { 1 } { 1 - \alpha } } \end{array}$ et, par l’inégalité de Hölder (voir I.6.27), 

$$
\begin{array}{l} \int_ {\mathbf {A}} | f | ^ {r} d m = \int_ {\mathbf {A}} | f | ^ {\alpha p _ {1}} | f | ^ {(1 - \alpha) p _ {2}} d m \\ \qquad \leqslant \left(\int_ {\mathbf {A}} | f | ^ {p _ {1}} d m\right) ^ {\alpha} \left(\int_ {\mathbf {A}} | f | ^ {p _ {2}} d m\right) ^ {1 - \alpha} <   + \infty . \end{array}
$$

Donc, 

$$
\left\| f \right\| _ {r} ^ {r} \leqslant \left(\left\| f \right\| _ {p _ {1}} ^ {p _ {1}}\right) ^ {\alpha} \left(\left\| f \right\| _ {p _ {2}} ^ {p _ {2}}\right) ^ {1 - \alpha}.
$$

En prenant le logarithme de chaque membre de cette inégalité, on obtient 

$$
\varphi (r) \leqslant \alpha \varphi (p _ {1}) + (1 - \alpha) \varphi (p _ {2}).
$$

II.3.37. D’après II.3.35, si $f \in L ^ { 1 } [ a , b ]$ , alors $f \in L ^ { p } [ a , b ]$ pour $0 < p \leqslant 1$ En utilisant l’inégalité ln $\textit { t } < \textit { t } - 1$ pour $t ~ > ~ 0$ et l’inégalité de Jensen (voir II.3.34) avec $\varphi ( x ) = - \ln { x } .$ on obtient 

$$
\begin{array}{r} \frac {1}{p} \cdot \frac {1}{b - a} \int_ {[ a, b ]} (| f | ^ {p} - 1) d m \geqslant \frac {1}{p} \ln \left(\frac {1}{b - a} \int_ {[ a, b ]} | f | ^ {p} d m\right) \\ \geqslant \frac {1}{b - a} \int_ {[ a, b ]} \ln | f | d m. \end{array}
$$

Puisque $\frac { | f ( x ) | ^ { p } - 1 } { p }$ décroît vers ln $| f ( x ) |$ lorsque p décroît vers 0, d’après le théorème de convergence monotone de Lebesgue (théorème 1), on a 

$$
\lim _ {p \to 0 ^ {+}} \frac {1}{p} \cdot \frac {1}{b - a} \int_ {[ a, b ]} (| f | ^ {p} - 1) d m = \frac {1}{b - a} \int_ {[ a, b ]} \ln | f | d m.
$$

Il s’ensuit que 

$$
\lim _ {p \to 0 ^ {+}} \frac {1}{p} \ln \left(\frac {1}{b - a} \int_ {[ a, b ]} | f | ^ {p} d m\right) = \frac {1}{b - a} \int_ {[ a, b ]} \ln | f | d m.
$$

II.3.38. 

(a) Si f est la fonction caractéristique d’un ensemble mesurable A, l’égalité à prouver découle alors de l’invariance par translation de l’intégrale de Lebesgue. L’égalité est donc aussi vérifiée pour les fonctions simples. 

Si $f$ est positive, il existe alors une suite croissante $\{ f _ { n } \}$ de fonctions simples convergente vers $f .$ Ce que l’on a $\mathrm { d } \dot { \mathrm { e j } } \dot { \mathrm { a } }$ prouvé et le théorème de convergence monotone de Lebesgue (théorème 1) impliquent 

$$
\int_ {\mathbb {R}} f d m = \lim _ {n \to + \infty} \int_ {\mathbb {R}} f _ {n} d m = \lim _ {n \to + \infty} \int_ {\mathbb {R}} (f _ {n}) _ {t} d m = \int_ {\mathbb {R}} f _ {t} d m.
$$

Finalement, le résultat se déduit du fait que 

$$
\int_ {\mathbb {R}} f d m = \int_ {\mathbb {R}} f ^ {+} d m - \int_ {\mathbb {R}} f ^ {-} d m.
$$

(b) D’après II.3.30, étant donné $\varepsilon > 0$ , il existe une fonction continue $\varphi$ s’annulant en dehors d’un intervalle borné, notons-le $[ a , b ]$ telle que $\begin{array} { r } { \int _ { \mathbb { R } } | f - \varphi | d m < \varepsilon . \mathrm { S i } | g ( x ) | \leqslant M . } \end{array}$ on obtient, en utilisant (a), 

$$
\begin{array}{l} \int_ {\mathbb {R}} | g (f - f _ {t}) | d m \leqslant \int_ {\mathbb {R}} | g (f - \varphi) | d m + \int_ {\mathbb {R}} | g (f _ {t} - \varphi_ {t}) | d m \\ \qquad + \int_ {\mathbb {R}} | g (\varphi - \varphi_ {t}) | d m \\ \leqslant M \varepsilon + \int_ {\mathbb {R}} | g (f _ {t} - \varphi_ {t}) | d m + M \int_ {\mathbb {R}} | \varphi - \varphi_ {t} | d m \\ = M \varepsilon + \int_ {\mathbb {R}} | g _ {- t} (f - \varphi) | d m + M \int_ {\mathbb {R}} | \varphi - \varphi_ {t} | d m \\ \leqslant 2 M \varepsilon + M \int_ {\mathbb {R}} | \varphi - \varphi_ {t} | d m. \end{array}
$$

La fonction $\varphi$ étant continue et s’annulant en dehors de $[ a , b ]$ , elle est uniformément continue. Il existe donc $0 < \delta < 1$ tel que $| \varphi ( x ) - \varphi _ { t } ( x ) | < \varepsilon$ <sup>si</sup> <sub>si</sub> $| t | < \delta$ . Il s’ensuit que, étant donné $\varepsilon > 0$ il existe $0 < \delta < 1$ tel que $| t | < \delta$ , alors 

$$
\int_ {\mathbb {R}} \left| g (f - f _ {t}) \right| d m \leqslant 2 M \varepsilon + M \varepsilon (b - a + 1).
$$

II.3.39. D’après II.3.30, étant donné $\varepsilon > 0$ il existe une fonction continue g s’annulant en dehors d’un intervalle borné, notons-le $[ a , b ]$ , telle que $\| f - g \| _ { p } < \varepsilon$ . Puisque g est uniformément continue, il existe $0 < \delta < 1$ tel que $| g ( x ) - \dot { g } _ { t } ( x ) | < \varepsilon \mathrm { ~ s i ~ } | t | < \delta$ . En utilisant $\mathrm { I I . 3 . 3 8 ( a ) }$ on voit donc que, étant donné $\varepsilon > 0$ , il existe $0 < \delta < 1$ tel que si $| t | < \delta$ , alors 

$$
\begin{array}{c} \| f - f _ {t} \| _ {p} \leqslant \| f - g \| _ {p} + \| g - g _ {t} \| _ {p} + \| g _ {t} - f _ {t} \| _ {p} \\ <   \varepsilon + \varepsilon (b - a + 1) ^ {1 / p} + \varepsilon . \end{array}
$$

II.3.40. Par hypothèse, f est intégrable sur A et 

$$
\int_ {\mathbf {A} \backslash \mathbf {A} _ {\delta}} f d m \leqslant \delta \alpha m (\mathbf {A}).
$$

Donc, $\int _ { \mathbf { A } _ { \delta } } f$ dm $\geqslant ( 1 - \delta ) \alpha m ( \mathbf { A } )$ . D’autre part, d’après l’inégalité de Cauchy-Schwarz, 

$$
\int_ {\mathbf {A} _ {\delta}} f d m \leqslant \left(\int_ {\mathbf {A} _ {\delta}} f ^ {2} d m\right) ^ {1 / 2} (m (\mathbf {A} _ {\delta})) ^ {1 / 2} \leqslant (\beta m (\mathbf {A})) ^ {1 / 2} (m (\mathbf {A} _ {\delta})) ^ {1 / 2}.
$$

Il s’ensuit que 

$$
(1 - \delta) \alpha m (\mathbf {A}) \leqslant (\beta m (\mathbf {A})) ^ {1 / 2} (m (\mathbf {A} _ {\delta})) ^ {1 / 2},
$$

ce qui implique le résultat désiré. 

## II.4. Continuité absolue, dérivation et intégration

II.4.1. Puisque f est absolument continue sur $[ a , b ]$ , il existe $\delta > 0$ tel que 

$$
\sum_ {k = 1} ^ {n} \left| f (x _ {k}) - f (x _ {k} ^ {\prime}) \right| <   1
$$

pour toute collection finie $\{ \} x _ { k } , x _ { k } ^ { \prime } [ \}$ d’intervalles ouverts deux à deux disjoints de $[ a , b ]$ vérifiant 

$$
\sum_ {k = 1} ^ {n} (x _ {k} ^ {\prime} - x _ {k}) <   \delta .
$$

Soit $a = c _ { 0 } < c _ { 1 } < \cdot \cdot \cdot < c _ { m } = b$ une partition de pas inférieur à δ. La variation totale $V ( f ; c _ { k - 1 } , c _ { k } )$ de $f$ sur chaque $[ c _ { k - 1 } , c _ { k } ]$ est inférieure à 1. Donc, $V ( f ; a , b ) < m$ 

II.4.2. Vu le problème précédent, il sufit de considérer la fonction définie en I.2.5 avec $\alpha = \beta = 1$ 

II.4.3. Si $\alpha > \beta > 0$ , alors 

$$
f (x) = \int_ {0} ^ {x} \left(\alpha t ^ {\alpha - 1} \sin \frac {1}{t ^ {\beta}} - \beta t ^ {\alpha - \beta - 1} \cos \frac {1}{t ^ {\beta}}\right) d t
$$

et l’intégrande est intégrable sur [0 , 1]. D’après le théorème 2, f est absolument continue. Si $0 < \alpha \leqslant \beta$ un raisonnement semblable à celui utilisé en I.2.5 montre alors que $f \ \mathrm { n ` e s t }$ pas à variation bornée et, d’après II.4.1, n’est pas absolument continue. 

II.4.4. On remarque que la fonction 

$$
f ^ {*} (x) = \left\{ \begin{array}{l l} x ^ {2} \sin (1 / x) & \text {si} x \in ] 0, 1 ], \\ 0 & \text {si} x = 0 \end{array} \right.
$$

a une dérivée bornée sur [0 , 1]. La fonction $f ^ { * }$ vérifie alors une condition de Lipschitz et elle est donc absolument continue. La fonction $f = | f ^ { * } |$ est aussi absolument continue sur [0 , 1]. De plus, puisque $\begin{array} { r } { g ( x ) \ = \ \sqrt { x } \ = \ \frac { \mathrm { i } } { 2 } \int _ { 0 } ^ { x } \frac { d t } { \sqrt { t } } } \end{array}$ et $\textstyle t \mapsto { \frac { 1 } { \sqrt { t } } }$ est intégrable sur [0 , 1] (on peut prolonger cette fonction en choisissant n’importe quelle valeur en 0), d’après le théorème 2, $g$ est absolument continue. D’après II.4.3, la fonction 

$$
h (x) = \left\{ \begin{array}{l l} x \sin \frac {1}{\sqrt {x}} & \text { si } x \in ] 0, 1 ], \\ 0 & \text { si } x = 0 \end{array} \right.
$$

est absolument continue sur [0 , 1] et en est de même de $f ( g ( x ) ) \ : = \ : | h ( x ) |$ D’autre part, $x \mapsto g ( f ( x ) )$ comme fonction à variation non bornée, n’est pas absolument continue. 

II.4.5. Étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que 

$$
\sum_ {k = 1} ^ {n} \left| f (x _ {k}) - f (x _ {k} ^ {\prime}) \right| <   \varepsilon
$$

pour toute collection finie $\{ \} x _ { k } , x _ { k } ^ { \prime } [ \}$ d’intervalles ouverts deux à deux disjoints de $[ a , b ]$ vérifiant 

$$
\sum_ {k = 1} ^ {n} (x _ {k} ^ {\prime} - x _ {k}) <   \delta .
$$

Supposons, par exemple, que $g$ est croissante. Elle est absolument continue et il existe $\delta _ { 1 } > 0$ tel que $\sum _ { k = 1 } ^ { m } ( t _ { k } ^ { \prime } - t _ { k } ) < \delta _ { 1 }$ implique $\sum _ { k = 1 } ^ { m } ( g ( t _ { k } ^ { \prime } ) - g ( t _ { k } ) ) < \delta$ Il s’ensuit que 

$$
\sum_ {k = 1} ^ {m} \left| f (g (t _ {k})) - f (g (t _ {k} ^ {\prime})) \right| <   \varepsilon .
$$

II.4.6. 

(a) Soit $\textbf { A } \subset [ a , b ]$ un ensemble de mesure nulle. On peut supposer, sans perte de généralité, que $\mathbf { A } \subset \ln , b [$ . Soit $\varepsilon > 0$ . Par continuité absolue de $f ,$ il existe $\delta > 0$ tel que 

$$
\sum_ {k = 1} ^ {n} \left| f (x _ {k}) - f (x _ {k} ^ {\prime}) \right| <   \varepsilon
$$

pour toute collection finie $\{ \} x _ { k } , x _ { k } ^ { \prime } [ \}$ d’intervalles ouverts deux à deux disjoints de $[ a , b ]$ vérifiant $\sum _ { k = 1 } ^ { n } \left( x _ { k } ^ { \prime } - x _ { k } \right) < \delta$ . Puisque $m ( \mathbf { A } ) = 0$ il existe un ensemble ouvert G tel que ${ \mathbf { A } } \subset { \mathbf { G } } \subset ] a , b [$ et $m ( \mathbf G ) < \delta$ On sait que G est l’union dénombrable d’intervalles ouverts deux à deux disjoints $] \alpha _ { i } , \beta _ { i } [ .$ On a donc $\sum _ { i = 1 } ^ { + \infty } ( \beta _ { i } - \alpha _ { i } ) < \delta$ Pour un entier strictement positif $i ,$ soit $x _ { i } < x _ { i } ^ { \prime }$ des points de $[ \alpha _ { i } , \beta _ { i } ]$ où $f$ atteint ses valeurs maximale et minimale. L’application f envoie alors l’intervalle $[ \alpha _ { i } , \beta _ { i } ]$ sur l’intervalle fermé d’extrémités $f ( x _ { i } )$ et $f ( x _ { i } ^ { \prime } )$ Clairement, $\sum _ { k = 1 } ^ { n } ( x _ { k } ^ { \prime } - x _ { k } ) < \delta$ pour tout $n \in \mathbb { N } ^ { * }$ . En conséquence, $\sum _ { k = 1 } ^ { n } | f ( x _ { k } ) - f ( x _ { k } ^ { \prime } ) | < \varepsilon$ On voit, en faisant tendre n vers + , que $\sum _ { k = 1 } ^ { + \infty } | f ( x _ { k } ) - f ( x _ { k } ^ { \prime } ) | \leqslant \varepsilon$ . D’autre part, 

$$
f (\mathbf {A}) \subset f (\mathbf {G}) = \bigcup_ {i = 1} ^ {+ \infty} f ([ \alpha_ {i}, \beta_ {i} ]) \subset \bigcup_ {i = 1} ^ {+ \infty} f ([ \alpha_ {i}, \beta_ {i} ]).
$$

Il existe donc un recouvrement dénombrable de $f ( \mathbf { A } )$ par des intervalles fermés dont la mesure totale est inférieure à ε. 

(b) Il s’agit d’une conséquence immédiate de II.2.15. 

II.4.7. Non. La fonction de Cantor $\varphi$ définie en II.2.11 envoie l’ensemble de Cantor (qui est de mesure nulle) sur $[ 0 , 1 ]$ Vu le résultat du précédent problème, $\varphi \mathrm { ~ n ~ } ^ { \prime }$ est pas absolument continue bien qu’elle soit continue et croissante. 

II.4.8. On suit la démonstration présentée dans [23]. Pour $n \in \mathbb { N } ^ { * }$ , on pose $\mathbf { I } _ { k , n } = ] a + k ( b - a ) 2 ^ { - n } , a + ( k + 1 ) ( b - a ) 2 ^ { - n } [ ( k = 0 , 1 , \ldots , 2 ^ { n } - 1 )$ et on définit 

$$
v _ {n} (y) = \sum_ {k = 0} ^ {2 ^ {n} - 1} \chi_ {\mathbf {B} _ {k, n}} (y)
$$

où $\mathbf { B } _ { k , n } ~ = ~ f ( \mathbf { I } _ { k , n } )$ . La fonction $v _ { n }$ compte le nombre d’intervalles ${ \bf { I } } _ { k , n }$ sur lesquels l’équation $f ( x ) = y$ admet au moins une solution. De plus, si 

$$
m _ {k, n} = \inf \left\{f (x): x \in \mathbf {I} _ {k, n} \right\}
$$

et $M _ { k , n } = \operatorname* { s u p } \left\{ f ( x ) : x \in \mathbf { I } _ { k , n } \right\}$ , alors $\mathbf { B } _ { k , n } = f ( \mathbf { I } _ { k , n } )$ est un intervalle d’extré- mités $m _ { k , n }$ et $M _ { k , n }$ . La fonction $v _ { n }$ est donc mesurable et 

$$
\int_ {\mathbb {R}} v _ {n} (y) d y = \sum_ {k = 0} ^ {2 ^ {n} - 1} m (\mathbf {B} _ {k, n}) = \sum_ {k = 0} ^ {2 ^ {n} - 1} \left(M _ {k, n} - m _ {k, n}\right).
$$

Il découle alors de I.2.16 que lim $\begin{array} { r } { \int _ { \mathbb { R } } v _ { n } ( y ) d y = V ( f ; a , b ) } \end{array}$ . Par ailleurs, $\{ v _ { n } \}$ n + est une suite croissante et $v _ { n } ( y ) \leqslant v ( y )$ . Si on prouve que $\operatorname* { l i m } _ { n  + \infty } v _ { n } ( y ) = v ( y )$ $\mathrm { p . p . }$ le résultat suivra comme conséquence du théorème de convergence monotone (voir II.3, th. 1). Pour cela, on note que si $y \neq f ( a + k ( b - a ) 2 ^ { - n } )$ et si $v ( y ) = p \in \mathbb { N } ^ { * }$ , on a alors aussi $v _ { n } ( y ) = p$ pour n sufisamment grand. Si $v ( y ) ~ = ~ + \infty$ et $y \ \ne \ f \left( a + k ( b - a ) 2 ^ { - n } \right)$ étant donné $q ~ \in \mathbb { N } ^ { * }$ il existe alors N tel que $v _ { N } ( y ) \geqslant q$ . Ceci montre que $\operatorname* { l i m } _ { n  + \infty } v _ { n } ( y ) = v ( y )$ pour tout $y \neq f \left( a + k ( b - a ) 2 ^ { - n } \right)$ 

II.4.9. On suit la démonstration présentée dans [23]. Supposons que f ne soit pas absolument continue, une contradiction en découlera. Il existe $\varepsilon _ { \mathrm { 0 } }$ tel que, pour tout $\delta > 0$ , il existe une collection finie $\{ \} x _ { k } , x _ { k } ^ { \prime } [ \}$ d’intervalles ouverts deux à deux disjoints de $[ a , b ]$ vérifiant $\sum _ { k = 1 } ^ { n } ( x _ { k } ^ { \prime } - x _ { k } ) \textless \delta$ et tels que $\sum _ { k = 1 } ^ { n } | f ( x _ { k } ) - f ( x _ { k } ^ { \prime } ) | \geqslant \varepsilon _ { 0 }$ On choisit une suite $\{ \delta _ { i } \}$ telle que la série $\sum _ { i = 1 } ^ { + \infty } \delta _ { i }$ converge. Pour chaque $\delta _ { i }$ , on trouve une collection finie $\left\{ \right] x _ { k , i } , x _ { k , i } ^ { \prime } \left[ \right\}$ d’intervalles ouverts de $[ a , b ]$ deux à deux disjoints, vérifiant $\sum _ { k = 1 } ^ { n } ( x _ { k , i } ^ { \prime } - x _ { k , i } ) < \delta _ { i }$ et tels que 

$$
\sum_ {k = 1} ^ {n _ {i}} (M _ {k, i} - m _ {k, i}) \geqslant \sum_ {k = 1} ^ {n _ {i}} \left| f (x _ {k, i} ^ {\prime}) - f (x _ {k, i}) \right| \geqslant \varepsilon_ {0},
$$

où $M _ { k , i } = \operatorname* { s u p } { \Bigl \{ } f ( x ) : x \in { \Bigr \} } x _ { k , i } , x _ { k , i } ^ { \prime } { \Bigl [ } { \Bigr \} } { \mathrm { ~ e t ~ } } m _ { k , i } = \operatorname* { i n f } { \Bigl \{ } f ( x ) : x \in { \Bigr ] } x _ { k , i } , x _ { k , i } ^ { \prime } { \Bigl [ } { \Bigr \} } .$ On pose 

$$
\mathbf {A} _ {i} = \bigcup_ {i = 1} ^ {n _ {i}} \big ] x _ {k, i}, x _ {k, i} ^ {\prime} \big [ \quad \text {et} \quad \mathbf {A} = \bigcap_ {n = 1} ^ {+ \infty} \bigcup_ {i = n} ^ {+ \infty} \mathbf {A} _ {i}.
$$

On vérifie facilement que $m ( \mathbf { A } ) = 0$ Donc, par hypothèse, $m ( f ( { \bf A } ) ) = 0 .$ Comme dans la solution du problème précédent, on définit 

$$
w _ {i} (y) = \sum_ {k = 1} ^ {n _ {i}} \chi_ {\mathbf {B} _ {k, i}} (y)
$$

où $\mathbf { B } _ { k , i } = f \left( \left] x _ { k , i } , x _ { k , i } ^ { \prime } \right[ \right)$ . La fonction $w _ { i } ( y )$ compte le nombre d’intervalles $\Big ] x _ { k , i } , x _ { k , i } ^ { \prime } \Big [$ sur lesquels l’équation $f ( x ) = y$ admet au moins une solution. $\mathrm { O n }$ a donc $w _ { i } \bar { ( \boldsymbol { y } ) } \leqslant \boldsymbol { v } ( \boldsymbol { y } )$ où $v ( y )$ est l’indicatrice de Banach définie au problème précédent. On a aussi 

$$
\int_ {\mathbb {R}} w _ {i} (y) d y = \sum_ {k = 1} ^ {n _ {i}} (M _ {k, i} - m _ {k, i}) \geqslant \varepsilon_ {0}.
$$

Puisque $v ( y )$ est intégrable, l’ensemble $\mathbf { C } = \{ y : v ( y ) = + \infty \}$ est de mesure nulle. Soit $\mathbf { B } = \left\{ y : \operatorname* { l i m } _ { i \to + \infty } w _ { i } ( y ) \neq 0 \right\}$ On va prouver que $\mathbf { B } \setminus \mathbf { C } \subset f ( \mathbf { A } )$ Si $y _ { 0 } \in \textbf { B } \backslash \textbf { C }$ , il existe alors une suite $\{ i _ { r } \}$ telle que $w _ { i _ { r } } ( y _ { 0 } ) \geqslant 1$ Puisque $w _ { i _ { r } } ( y _ { 0 } ) \leqslant v ( y _ { 0 } ) < + \infty$ il n’y a qu’un nombre fini d’éléments distincts de la suite $\{ x _ { i _ { r } } \}$ tels que $f ( x _ { i _ { r } } ) = y _ { 0 }$ et $x _ { i _ { r } } \in \mathbf { A } _ { i _ { r } }$ . Il y a donc un élément, notons-le $x _ { 0 }$ , apparaissant une infinité de fois dans la suite. Puisque $x _ { i _ { r } } \in \mathbf { A } _ { i _ { r } }$ , on voit que $x _ { 0 } \in \mathbf { A }$ et $f ( x _ { 0 } ) = y _ { 0 } \in f ( \mathbf { A } )$ ce qui prouve l’inclusion B $\backslash \mathbf { C } \subset f ( \mathbf { A } )$ d’où $m ( { \bf B } ) = 0$ et, en conséquence, lim $w _ { i } ( y ) = 0 ~ \mathrm { p . p }$ . D’après le théorème i + de convergence dominée de Lebesgue (voir II.3, th. 3), $\operatorname* { l i m } _ { i \to + \infty } \int _ { \mathbb { R } } w _ { i } ( y ) d y = 0 .$ ce qui contredit le fait que $\textstyle \int _ { \mathbb { R } } w _ { i } ( y ) d y \geqslant \varepsilon _ { 0 }$ 

II.4.10. $\mathrm { L e }$ résultat découle immédiatement du problème précédent, de II.4.1 et II.4.6. 

II.4.11. On prouve d’abord que $\begin{array} { r } { V ( F ; a , b ) \leqslant \int _ { a } ^ { b } | f ( t ) | } \end{array}$ dt. En efet, 

$$
\sum_ {k = 0} ^ {n - 1} | F (x _ {k + 1}) - F (x _ {k}) | = \sum_ {k = 0} ^ {n - 1} \left| \int_ {x _ {k}} ^ {x _ {k + 1}} f (t) d t \right|
$$

$$
\leqslant \sum_ {k = 0} ^ {n - 1} \int_ {x _ {k}} ^ {x _ {k + 1}} | f (t) | d t = \int_ {a} ^ {b} | f (t) | d t,
$$

si $a = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { n } = b$ est une partition de $[ a , b ]$ , ce qui implique 

$$
V (F; a, b) \leqslant \int_ {a} ^ {b} | f (t) | d t.
$$

Pour prouver l’inégalité opposée, on définit 

$$
\mathbf {P} = \{x \in ] a, b [: f (x) \geqslant 0 \} \quad \text { et } \quad \mathbf {N} = \{x \in ] a, b [: f (x) <   0 \}.
$$

On a alors 

$$
\int_ {a} ^ {b} | f (t) | d t = \int_ {\mathbf {P}} f (t) d t - \int_ {\mathbf {N}} f (t) d t.
$$

Par continuité absolue de l’intégrale de Lebesgue (voir II.3.4), étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\begin{array} { r } { \int _ { \mathbf { E } } \left| f ( t ) \right| d t < \varepsilon \mathrm { ~ s i ~ } \mathbf { E } \subset [ a , b ] } \end{array}$ et $m ( { \bf E } ) < \delta$ . Puisque P et N sont des ensembles mesurables, il existe des ensembles fermés $\mathbf { F _ { P } } \subset \mathbf { P }$ et $\mathbf { F } _ { \mathbf { N } } \subset \mathbf { N }$ tels que m $( \mathbf { P } \setminus  \mathbf { F } _ { \mathbf { P } }  < \delta$ et $m ( \mathbf { N } \setminus \mathbf { F _ { N } } ) < \delta$ . Donc, 

$$
\int_ {a} ^ {b} | f (t) | d t <   \int_ {\mathbf {F _ {P}}} f (t) d t - \int_ {\mathbf {F _ {N}}} f (t) d t + 2 \varepsilon .
$$

Les ensembles $\mathbf { F _ { P } }$ et ${ \bf { F } } _ { \bf { N } }$ étant fermés et disjoints, il existe des sous-ensembles ouverts de $] a , b [$ , notons-les $\mathbf { G } _ { \mathbf { P } }$ et $\mathbf { G } _ { \mathbf { N } }$ , contenant respectivement $\mathbf { F _ { P } }$ et ${ \bf { F } } _ { \bf { N } }$ tels que $m ( \mathbf { G } _ { \mathbf { P } } \setminus \mathbf { F } _ { \mathbf { P } } ) < \delta$ et $m ( \mathbf { G } _ { \mathbf { N } } \setminus \mathbf { F } _ { \mathbf { N } } ) < \delta$ . On a donc 

$$
\int_ {a} ^ {b} | f (t) | d t <   \int_ {\mathbf {G _ {P}}} f (t) d t - \int_ {\mathbf {G _ {N}}} f (t) d t + 4 \varepsilon .
$$

On sait que tout ensemble ouvert est l’union dénombrable d’intervalles ouverts deux à deux disjoints. Il existe donc une union finie $\bigcup _ { k = 1 } ^ { \cdot \mathrm { ~ l ~ } } ] \alpha _ { k } , \beta _ { k } [ = \mathbf { G } _ { n }$ telle que $m ( \mathbf { G } _ { \mathbf { P } } \setminus \mathbf { G } _ { n } ) < \delta$ . D’où, 

$$
\int_ {\mathbf {G} _ {\mathbf {P}}} f (t) d t - \int_ {\mathbf {G} _ {n}} f (t) d t <   \varepsilon .
$$

Puisque 

$$
\int_ {\mathbf {G} _ {n}} f (t) d t = \sum_ {k = 1} ^ {n} \int_ {\alpha_ {k}} ^ {\beta_ {k}} f (t) d t = \sum_ {k = 1} ^ {n} (F (\beta_ {k}) - F (\alpha_ {k})),
$$

on obtient 

$$
\int_ {\mathbf {G} _ {\mathbf {P}}} f (t) d t <   \sum_ {k = 1} ^ {n} (F (\beta_ {k}) - F (\alpha_ {k})) + \varepsilon .
$$

De même, si $\mathbf { G } _ { \mathbf { N } } = \bigcup _ { k = 1 } ^ { + \infty } ] \sigma _ { k } , \tau _ { k } [ \cdot$ où les $\left] \sigma _ { k } , \tau _ { k } \right[$ sont deux à deux disjoints, il existe m tel que 

$$
\int_ {\mathbf {G} _ {\mathbf {N}}} f (t) d t > \sum_ {k = 1} ^ {m} \left(F \left(\tau_ {k}\right) - F \left(\sigma_ {k}\right)\right) - \varepsilon .
$$

Il s’ensuit que 

$$
\int_ {a} ^ {b} | f (t) | d t <   \sum_ {k = 1} ^ {n} \left(F \left(\beta_ {k}\right) - F \left(\alpha_ {k}\right)\right) - \sum_ {k = 1} ^ {m} \left(F \left(\tau_ {k}\right) - F \left(\sigma_ {k}\right)\right) + 6 \varepsilon ,
$$

ce qui implique 

$$
\int_ {a} ^ {b} | f (t) | d t <   \sum_ {k = 1} ^ {n} | F (\beta_ {k}) - F (\alpha_ {k}) | + \sum_ {k = 1} ^ {m} | F (\tau_ {k}) - F (\sigma_ {k}) | + 6 \varepsilon .
$$

Puisque les intervalles deux à deux disjoints $] \alpha _ { k } , \beta _ { k } [$ sont disjoints des intervalles deux à deux disjoints $] \sigma _ { i } , \tau _ { i } [ $ , on voit que 

$$
\sum_ {k = 1} ^ {n} | F (\beta_ {k}) - F (\alpha_ {k}) | + \sum_ {k = 1} ^ {m} | F (\tau_ {k}) - F (\sigma_ {k}) | \leqslant V (F; a, b),
$$

d’où 

$$
\int_ {a} ^ {b} | f (t) | d t <   V (F; a, b) + 6 \varepsilon .
$$

II.4.12. 

(a) On pose $\mathbf { A } = g ( \mathbf { E } )$ . On sait, d’après II.4.6, que A est un sous-ensemble mesurable de $[ c , d ]$ . Si A est ouvert, alors ${ \textbf { A } } = \bigcup _ { n = 1 } ^ { \infty } \log n , \beta _ { n } [ ,$ où les $] \alpha _ { n } , \beta _ { n } [$ sont deux à deux disjoints et $\alpha _ { n } = g ( x _ { n } ) , \beta _ { n } = g ( y _ { n } )$ On obtient, en utilisant le théorème 2, 

$$
\begin{array}{c} m (\mathbf {A}) = \sum_ {n = 1} ^ {\infty} (\beta_ {n} - \alpha_ {n}) = \sum_ {n = 1} ^ {\infty} (g (y _ {n}) - g (x _ {n})) \\ = \sum_ {n = 1} ^ {\infty} \int_ {x _ {n}} ^ {y _ {n}} g ^ {\prime} (x) d x = \int_ {\mathbf {E}} g ^ {\prime} (x) d x. \end{array}
$$

Si A est fermé, $] c , d [ \backslash \mathbf { A }$ est alors ouvert et, d’après ce que l’on vient de prouver et le théorème 2, on voit que l’égalité proposée est aussi vérifiée dans ce cas. Puisque A est mesurable, étant donné $\varepsilon > 0$ , il existe un ensemble ouvert G et un ensemble fermé F tels que $\mathbf { F } \subset \mathbf { A } \subset \mathbf { G }$ $m ( \mathbf { G } ) < m ( \mathbf { A } ) + \varepsilon { \mathrm { ~ e t ~ } } m ( \mathbf { F } ) > m ( \mathbf { A } ) - \varepsilon$ . Puisque $g ^ { \prime } \geqslant 0$ , on a 

$$
\int_ {g ^ {- 1} (\mathbf {F})} g ^ {\prime} d m \leqslant \int_ {E} g ^ {\prime} d m \leqslant \int_ {g ^ {- 1} (\mathbf {G})} g ^ {\prime} d m,
$$

ce qui implique 

$$
m (\mathbf {A}) - \varepsilon <   m (\mathbf {F}) \leqslant \int_ {E} g ^ {\prime} d m \leqslant m (\mathbf {G}) <   m (\mathbf {A}) + \varepsilon .
$$

(b) On peut supposer, sans perte de généralité, que $\textbf { A } \subset \ \ker , d [$ . Puisque $m ( \mathbf { A } ) = 0$ , il existe une suite d’ensembles ouverts ${ \bf G } _ { n }$ telle que 

$$
\mathbf {A} \subset \mathbf {G} _ {n + 1} \subset \mathbf {G} _ {n} \subset ] c, d [ \quad (n \in \mathbb {N} ^ {*})
$$

et $\operatorname* { l i m } _ { n  + \infty } m ( \mathbf G _ { n } ) = 0$ . On pose $\widetilde { \mathbf { A } } = \bigcap _ { n = 1 } ^ { + \infty } \mathbf { G } _ { n }$ . On a alors $\mathbf { A } \subset \widetilde { \mathbf { A } } , m ( \widetilde { \mathbf { A } } ) = 0$ 

et $g ^ { - 1 } ( \widetilde { \mathbf { A } } ) = \bigcap _ { n = 1 } ^ { + \infty } g ^ { - 1 } ( \mathbf { G } _ { n } )$ est mesurable. D’après (a), 

$$
0 = m (\widetilde {\mathbf {A}}) = \int_ {g ^ {- 1} (\widetilde {\mathbf {A}})} g ^ {\prime} d m = \int_ {g ^ {- 1} (\widetilde {\mathbf {A}}) \cap \mathbf {H}} g ^ {\prime} d m.
$$

Donc $m ( g ^ { - 1 } ( \widetilde { \mathbf { A } } ) \cap \mathbf { H } ) = 0$ et la proposition suit car $g ^ { - 1 } ( \mathbf { A } ) \subset g ^ { - 1 } ( \widetilde { \mathbf { A } } )$ 

(c) D’après II.1.12, il existe un $\mathcal { G } _ { \delta } \mathrm { - e n s e m b l e }$ U et un ensemble A de mesure nulle tels que $\mathbf { B } = \mathbf { U } \cup \mathbf { A }$ On a alors $g ^ { - 1 } ( \mathbf { B } ) = g ^ { - 1 } ( \mathbf { U } ) \cup g ^ { - 1 } ( \mathbf { A } )$ et $g ^ { - 1 } ( \mathbf { U } )$ est aussi un <sub>δ</sub>-ensemble car g est continue et strictement croissante. Il découle de (b) que m $\left( g ^ { - 1 } ( \mathbf { A } ) \cap \mathbf { H } \right) = 0$ . Donc, $g ^ { - 1 } ( \mathbf { B } ) \cap \mathbf { H }$ est mesurable. De plus, 

$$
\int_ {\mathbf {C}} g ^ {\prime} d m = \int_ {g ^ {- 1} (\mathbf {U}) \cap \mathbf {H}} g ^ {\prime} d m = \int_ {g ^ {- 1} (\mathbf {U})} g ^ {\prime} d m = m (\mathbf {U}) = m (\mathbf {B}),
$$

la troisième égalité se déduisant de (a). On a aussi 

$$
\begin{array}{c} \int_ {\mathbf {C}} g ^ {\prime}   d m = \int_ {g ^ {- 1} (\mathbf {B}) \cap \mathbf {H}} g ^ {\prime}   d m = \int_ {a} ^ {b} \chi_ {g ^ {- 1} (\mathbf {B}) \cap \mathbf {H}} (x) g ^ {\prime} (x)   d x \\ = \int_ {a} ^ {b} \chi_ {\mathbf {B}} (g (x)) g ^ {\prime} (x)   d x. \end{array}
$$

II.4.13. On suppose d’abord que $f$ est une fonction simple sur $[ c , d ]$ , autrement dit, que $f ( x ) = \sum _ { i = 1 } ^ { n } c _ { i } \chi _ { \mathbf { A } _ { i } } ( x )$ , où $[ c , d ] = \bigcup _ { i = 1 } ^ { n } \mathbf { A } _ { i }$ D’après II.4.12(c), on a 

$$
\begin{array}{r l} & {\int_ {c} ^ {d} f (t) d t = \sum_ {i = 1} ^ {n} c _ {i} m (\mathbf {A} _ {i}) = \sum_ {i = 1} ^ {n} c _ {i} \int_ {a} ^ {b} \chi_ {\mathbf {A} _ {i}} (g (x)) g ^ {\prime} (x) d x} \\ & {\qquad = \int_ {a} ^ {b} \chi_ {\mathbf {B}} f (g (x)) g ^ {\prime} (x) d x.} \end{array}
$$

Si f est positive, il existe alors une suite croissante $\left\{ f _ { n } \right\}$ de fonctions simples convergente vers $f$ et l’égalité demandée se déduit du théorème de convergence monotone de Lebesgue (voir II.3, th. 1). Enfin, si $f$ est une fonction intégrable quelconque, l’égalité à prouver est une conséquence du fait que $\textstyle { \int _ { c } ^ { d } { \tilde { f ( t ) } d t } = { \bar { \int _ { c } ^ { d } } } f ^ { + } ( \dot { t } ) d t } - { \bar { \int _ { c } ^ { d } } } f ^ { - } ( t ) { \hat { d t } }$ 

II.4.14. D’après le théorème 2, F et G sont absolument continues sur $[ a , b ]$ Nous allons prouver que FG est aussi absolument continue. Pour cela, on note respectivement A et B les extrema de $| F ( x ) |$ et $| G ( x ) |$ sur $[ a , b ]$ et on observe que 

$$
\left| F (t) G (t) - F (s) G (s) \right| \leqslant A \left| G (t) - G (s) \right| + B \left| F (t) - F (s) \right|.
$$

Ceci implique clairement la continuité absolue de $F G$ . FG est donc dérivable p.p. et $( F G ) ^ { \prime } = F G ^ { \prime } + F ^ { \prime } G = F g + f G$ la dernière égalité se déduisant du théorème 2. L’égalité voulue en découle en faisant de nouveau appel au théorème 2. 

II.4.15. Ceci est une conséquence immédiate du théorème 2 et du résultat du problème précédent. 

II.4.16. Toute fonction f croissante sur $[ a , b ]$ est dérivable p.p. et, d’après le théorème 1, $f ^ { \prime }$ est intégrable. Donc, d’après le théorème 2, 

$$
g (x) = f (a) + \int_ {a} ^ {x} f ^ {\prime} (t) d t
$$

est absolument continue et $g ^ { \prime } ( x ) = f ^ { \prime } ( x ) ~ \mathrm { p . p }$ . Si on pose $h ( x ) = f ( x ) - g ( x )$ on obtient alors la représentation $f ( x ) = g ( x ) + h ( x )$ , où g est absolument continue et $h$ est singulière. Pour voir que h est croissante, on fait de nouveau appel au théorème 1 et on obtient 

$$
h (x _ {2}) - h (x _ {1}) = f (x _ {2}) - f (x _ {1}) - \int_ {x _ {1}} ^ {x _ {2}} f ^ {\prime} (t) d t \geqslant 0
$$

pour $x _ { 2 } > x _ { 1 }$ . 

II.4.17. L’exemple suivant est dû à L. Takács [Amer. Math. Monthly, 85(1978), 35-37]. Pour 

$$
x = \sum_ {n = 1} ^ {+ \infty} 2 ^ {- a _ {n}},\tag{\( \left( *\right) \}
$$

où $a _ { 1 } < a _ { 2 } < \cdots$ sont des entiers strictement positifs, on pose 

$$
f (x) = \sum_ {n = 1} ^ {+ \infty} \frac {r ^ {n}}{(1 + r) ^ {a _ {n}}}, \quad r > 0.
$$

De cette façon, $f$ est bien définie sur $] 0 , 1 ]$ et on pose $f ( 0 ) = 0$ . On prouve d’abord que f est strictement croissante sur [0 , 1]. Clairement, $f ( 0 ) < f ( x )$ pour $0 < x \leqslant 1 . { \mathrm { ~ S i ~ } } 0 < x < y \leqslant 1$ et $y = \sum _ { n = 1 } ^ { + \infty } 2 ^ { - b _ { n } }$ , où $b _ { 1 } < b _ { 2 } < \cdots$ sont des entiers strictement positifs, il existe alors un plus petit entier k tel que $a _ { k } > b _ { k }$ . Donc, 

$$
\begin{array}{c} \sum_ {n = k} ^ {+ \infty} \frac {r ^ {n}}{(1 + r) ^ {a _ {n}}} \leqslant \frac {r ^ {k}}{(1 + r) ^ {a _ {k}}} \left(1 + \frac {r}{1 + r} + \frac {r ^ {2}}{(1 + r) ^ {2}} + \dots\right) \\ = \frac {r ^ {k}}{(1 + r) ^ {a _ {k} - 1}} \leqslant \frac {r ^ {k}}{(1 + r) ^ {b _ {k}}} <   \sum_ {n = k} ^ {+ \infty} \frac {r ^ {n}}{(1 + r) ^ {b _ {n}}}, \end{array}
$$

ce qui prouve que $f \left( x \right) < f \left( y \right)$ <sup>.</sup> <sup>Pour</sup> <sup>x</sup> <sup>défini</sup> <sup>par</sup> <sup>(</sup>∗<sup>),</sup> <sup>on</sup> <sup>pose</sup> 

$$
x _ {n} = \sum_ {a _ {k} \leqslant n} 2 ^ {- a _ {k}} \quad \text { et } \quad y _ {n} = x _ {n} + 2 ^ {- n}.
$$

On a alors $x _ { n } \ < \ x \ \leqslant \ y _ { n }$ et $\begin{array} { r } { f ( y _ { n } ) - f ( x _ { n } ) = \frac { r ^ { k n + 1 } } { ( 1 + r ) ^ { n } } } \end{array}$ , où $k _ { n }$ est le nombre de $a _ { k }$ inférieurs ou égaux à n. Puisque $k _ { n } \leqslant n$ , on peut facilement vérifier ${ \mathrm { q u e ~ } } \operatorname* { l i m } _ { n \to + \infty } ( f ( y _ { n } ) - f ( x _ { n } ) ) = 0$ ce qui implique la continuité de f sur ]0 , 1]. Clairement, $\operatorname* { l i m } _ { x \to 0 } f ( x ) = 0$ 

On sait que f existe et est finie p.p. Donc (voir, par exemple, II.1.14 (vol. II)), 

$$
f ^ {\prime} (x) = \lim _ {n \to + \infty} \frac {f (y _ {n}) - f (x _ {n})}{y _ {n} - x _ {n}} = \lim _ {n \to + \infty} \left(\frac {2}{1 + r}\right) ^ {n} r ^ {k _ {n} + 1}.
$$

Il s’ensuit que lim $\textstyle r ^ { k _ { n } - k _ { n - 1 } } = { \frac { 1 + r } { 2 } }$ si $f ^ { \prime } ( x ) \neq 0$ Donc, soit $r \ = \ 1$ , soit n + lim $k _ { n } - k _ { n - 1 } = k$ . Dans le second cas (voir, par exemple, II.3.14 (vol. I)), n + on $\mathrm { a } \operatorname* { l i m } _ { n \to + \infty } { \frac { k _ { n } } { n } } = k$ . Puisque $0 \leqslant k _ { n } \leqslant n$ sont des entiers, on conclut que $k = 0$ ou $k = 1$ . Dans les deux cas, on obtient $r = 1$ . En conséquence, $f ^ { \prime } = 0 ~ \mathrm { p . p }$ si $r \neq 1$ 

II.4.18. On considère d’abord une fonction $f$ définie sur $\mathbb { R }$ de la forme $\begin{array} { r } { f ( x ) = \int _ { - \infty } ^ { x } \varphi ( t ) } \end{array}$ dt, où $\varphi$ est une certaine fonction intégrable sur R. La continuité absolue de f sur $[ - K , K ]$ découle alors de la continuité absolue de l’intégrale de Lebesgue (voir II.3.4). De plus, on sait de II.4.11 que 

$$
V (f; - K, K) = \int_ {- K} ^ {K} | \varphi (x) | d x \leqslant \int_ {\mathbb {R}} | \varphi | d m,
$$

ce qui implique $V ( f ; - \infty , \infty ) < + \infty$ . Soit $\{ x _ { n } \}$ une suite tendant vers $- \infty$ La suite $\varphi \cdot \chi _ { \mathrm { l } - \infty , x _ { n } }$ converge alors vers zéro sur R et, d’après le théorème de convergence de dominée de Lebesgue (voir II.3, th. 3), 

$$
\lim _ {n \to + \infty} f (x _ {n}) = \int_ {\mathbb {R}} \varphi \cdot \chi_ {] - \infty , x _ {n} ]} d m = 0.
$$

Réciproquement, si $f$ est absolument continue sur $[ - K , K ]$ alors, d’après le théorème 2, 

$$
f (x) = f (- K) + \int_ {- K} ^ {x} f ^ {\prime} (t) d t
$$

et, en faisant tendre K vers $+ \infty$ , on obtient 

$$
f (x) = \lim _ {K \to + \infty} \int_ {- K} ^ {x} f ^ {\prime} (t) d t.
$$

On a de plus 

$$
\begin{array}{c} \int_ {- \infty} ^ {+ \infty} \left| f ^ {\prime} (t) \right| d t = \lim _ {n \to + \infty} \int_ {- n} ^ {n} \left| f ^ {\prime} (t) \right| d t \\ = \lim _ {n \to + \infty} V (f; - n, n) = V (f; - \infty , + \infty) <   + \infty , \end{array}
$$

la seconde égalité se déduisant de II.4.11. 

II.4.19. Dans la formule d’intégration par parties donnée en II.4.15, on prend les limites lorsque a tend vers $- \infty$ et $b$ tend vers + et on applique le résultat du problème précédent. 

II.4.20. On remarque d’abord que $f _ { h }$ est bien définie car $L ^ { p } \left[ a , b \right] \subset L ^ { 1 } \left[ a , b \right]$ (voir II.3.35). Puisque 

$$
f _ {h} (x) = \frac {1}{2 h} \left(F (x + h) - F (x - h)\right) \quad \text {où} \quad F (x) = \int_ {a - h} ^ {x} f (t) d t,
$$

la continuité de $f _ { h }$ découle du théorème 2. Pour $p > 1$ et $\begin{array} { r } { \frac { 1 } { p } + \frac { 1 } { p ^ { \prime } } = 1 } \end{array}$ , d’après l’inégalité de Hölder (voir I.6.27), on a 

$$
| f _ {h} (x) | ^ {p} \leqslant \frac {1}{(2 h) ^ {p}} \left(\int_ {x - h} ^ {x + h} 1 d t\right) ^ {\frac {p}{p ^ {\prime}}} \int_ {x - h} ^ {x + h} | f (t) | ^ {p} d t = \frac {1}{2 h} \int_ {x - h} ^ {x + h} | f (t) | ^ {p} d t.
$$

Clairement, pour $p = 1$ , on a 

$$
| f _ {h} (x) | \leqslant \frac {1}{2 h} \int_ {x - h} ^ {x + h} | f (t) | d t.
$$

Donc, en utilisant le théorème de Fubini et la formule de changement de variable, on obtient 

$$
\begin{array}{r l} \int_ {a} ^ {b} | f _ {h} (x) | ^ {p} d x & \leqslant \frac {1}{2 h} \int_ {a} ^ {b} \left(\int_ {x - h} ^ {x + h} | f (t) | ^ {p} d t\right) d x \\ & = \frac {1}{2 h} \int_ {a} ^ {b} \left(\int_ {- h} ^ {h} | f (t + x) | ^ {p} d t\right) d x \\ & = \frac {1}{2 h} \int_ {- h} ^ {h} \left(\int_ {a} ^ {b} | f (t + x) | ^ {p} d x\right) d t \\ & = \frac {1}{2 h} \int_ {- h} ^ {h} \left(\int_ {a + t} ^ {b + t} | f (u) | ^ {p} d u\right) d t \end{array}
$$

$$
\leqslant \frac {1}{2 h} \int_ {- h} ^ {h} \left(\int_ {a} ^ {b} | f (u) | ^ {p} d u\right) d t = \int_ {a} ^ {b} | f (u) | ^ {p} d u,
$$

la dernière inégalité se déduisant du fait que f s’annule en dehors de $[ a , b ]$ L’inégalité $\| f _ { h } \| _ { p } \leqslant \| f \| _ { p }$ est donc prouvée. 

II.4.21. Si $p > 1$ et $\begin{array} { r } { \frac { 1 } { p } + \frac { 1 } { p ^ { \prime } } = 1 } \end{array}$ on a alors, avec l’inégalité de Hölder (voir I.6.27), 

$$
\begin{array}{l} \| f _ {h} - f \| _ {p} ^ {p} = \int_ {a} ^ {b} \left| \frac {1}{2 h} \int_ {x - h} ^ {x + h} f (t)   d t - \frac {1}{2 h} \int_ {x - h} ^ {x + h} f (x)   d t \right| ^ {p} d x \\ \leqslant \frac {1}{(2 h) ^ {p}} \int_ {a} ^ {b} \left(\int_ {x - h} ^ {x + h} | f (t) - f (x) |   d t\right) ^ {p} d x \\ \leqslant \frac {1}{(2 h) ^ {p}} \int_ {a} ^ {b} \left(\int_ {x - h} ^ {x + h} | f (t) - f (x) | ^ {p}   d t\right) (2 h) ^ {p / p ^ {\prime}}   d x \\ = \frac {1}{2 h} \int_ {a} ^ {b} \left(\int_ {x - h} ^ {x + h} | f (t) - f (x) | ^ {p}   d t\right) d x \\ = \frac {1}{2 h} \int_ {- h} ^ {h} \left(\int_ {a} ^ {b} | f (t + x) - f (x) | ^ {p}   d x\right) d t, \end{array}
$$

la dernière égalité se déduisant de la formule de changement de variable et du théorème de Fubini. Il est clair que l’inégalité obtenue est aussi vérifiée pour $p = 1$ . Donc, d’après II.3.39, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $\begin{array} { r } { \int _ { a } ^ { b } | f ( t + x ) - f ( x ) | ^ { p } d x < \varepsilon } \end{array}$ pour $| t | < \delta$ En conséquence, si $0 < h < \delta$ , alors $\| f _ { h } - f \| _ { p } ^ { p } < \varepsilon$ 

La fonction $f _ { h }$ étant continue sur $[ a , b ]$ on notera ici qu’elle réalise l’approximation énoncée en II.3.37. 

II.4.22. On a 

$$
\begin{array}{c} \left| \frac {F (x + h) - F (x)}{h} - f (x) \right| = \left| \frac {1}{h} \int_ {x} ^ {x + h} (f (t) - f (x)) d t \right| \\ \leqslant \frac {1}{h} \int_ {x} ^ {x + h} | f (t) - f (x) | d t, \end{array}
$$

ce qui donne $F ^ { \prime } ( x ) = f ( x )$ . 

II.4.23. Si f est continue en x, étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $| f ( t ) - f ( x ) | < \varepsilon \mathrm { \ s i } | t - x | < \delta$ . Donc, pour $| h | < \delta$ 

$$
\frac {1}{h} \int_ {x} ^ {x + h} | f (t) - f (x) | d t <   \varepsilon .
$$

II.4.24. Si r est un nombre rationnel, la fonction $t \mapsto | f ( t ) - r |$ est intégrable sur $[ a , b ]$ et, d’après le théorème 2, 

$$
\lim _ {h \to 0} \frac {1}{h} \int_ {x} ^ {x + h} | f (t) - r | d t = | f (x) - r |
$$

pour presque tout $x \in [ a , b ]$ . Notons $\mathbf { E } ( r )$ l’ensemble des points de $[ a , b ]$ où l’égalité précédente $\mathrm { n ^ { \prime } }$ est pas vérifiée, on a $m ( { \bf { E } } ( r ) ) = 0$ . Si $\{ r _ { n } \}$ est une énumération de tous les rationnels, l’ensemble 

$$
\mathbf {E} = \bigcup_ {n = 1} ^ {+ \infty} \mathbf {E} (r _ {n}) \cup \{x \in [ a, b ]: f (x) = \pm \infty \}
$$

est de mesure nulle. Notre but est de prouver que tout point de $[ a , b ] \backslash$ E est un point de Lebesgue de $f .$ . Soit $x _ { 0 } \in [ a , b ] \backslash \mathbf { E }$ et $\varepsilon > 0$ . Il existe alors $r _ { n }$ tel que $\begin{array} { r } { | f ( x _ { 0 } ) - r _ { n } | < \frac { \varepsilon } { 3 } } \end{array}$ et 

$$
\left| \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - r _ {n} | d t - \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - f (x _ {0}) | d t \right| <   \frac {\varepsilon}{3}.
$$

Puisque $x _ { 0 } \not \in \mathbf { E }$ , il existe $\delta > 0$ tel que 

$$
\left| \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - r _ {n} | d t - | f (x _ {0}) - r _ {n} | \right| <   \frac {\varepsilon}{3}
$$

si $| h | < \delta$ , ce qui implique 

$$
\frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - r _ {n} | d t <   \frac {2}{3} \varepsilon .
$$

On a alors, pour $| h | < \delta$ , 

$$
\frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - f (x _ {0}) | d t <   \varepsilon .
$$

II.4.25. On peut supposer, sans perte de généralité, que A est borné, par exemple $\mathbf { A } \subset [ \alpha , \beta ]$ . On pose $a = \alpha - 1$ et $b = \beta + 1$ . Alors, $\begin{array} { r } { F ( x ) = \int _ { a } ^ { x } \chi _ { \mathbf { A } } ( t ) } \end{array}$ dt vérifie $F ^ { \prime } ( x ) = \chi _ { \mathbf { A } } ( x )$ pour presque tout $x \in [ a , b ]$ . En particulier, $F ^ { \prime } ( x ) = 1$ presque partout sur A. Si x est tel que $F ^ { \prime } ( x ) = 1$ , alors 

$$
\begin{array}{l} 1 = F ^ {\prime} (x) = \lim _ {h \to 0} \frac {F (x + h) - F (x - h)}{2 h} = \lim _ {h \to 0} \frac {1}{2 h} \int_ {x - h} ^ {x + h} \chi_ {\mathbf {A}} (t) d t \\ = \lim _ {h \to 0} \frac {m (\mathbf {A} \cap [ x - h , x + h ])}{2 h}. \end{array}
$$

II.4.26. On sait par II.1.11 qu’il existe un $\mathcal { G } _ { \delta } \mathrm { - e n s e m b l e }$ E tel que $\mathbf { A } \subset \mathbf { E }$ et $m ( \mathbf { E } ) = m ^ { * } ( \mathbf { A } )$ . On peut supposer que $m ^ { * } ( { \bf A } ) < + \infty$ sans perte de généralité. Donc, pour tout intervalle I, 

$$
\begin{array}{c} m (\mathbf {E} \cap \mathbf {I}) = m (\mathbf {E}) - m (\mathbf {E} \setminus \mathbf {I}) = m ^ {*} (\mathbf {A}) - m (\mathbf {E} \setminus \mathbf {I}) \\ \leqslant m ^ {*} (\mathbf {A}) - m ^ {*} (\mathbf {A} \setminus \mathbf {I}) \leqslant m ^ {*} (\mathbf {A} \cap \mathbf {I}) \end{array}
$$

et la première proposition se déduit du résultat donné au problème précédent. Pour prouver la seconde proposition, on remarque que si A est mesurable, il en est alors de même de $\mathbf { A } ^ { c }$ et presque tous les points de $\mathbf { A } ^ { c }$ sont donc des points de densité de cet ensemble, d’où des points de dispersion de A. Pour démontrer l’implication réciproque, supposons que A ne soit pas mesurable. D’après II.1.11, il existe pour A un recouvrement mesurable E tel que $m ^ { * } ( \mathbf { A } ) = m ( \mathbf { E } )$ . Puisque E est mesurable, presque tous les points de E A sont des points de densité de E et, d’après ce qui précède, ce sont aussi des points de densité extérieure de A. Puisque A n’est pas mesurable, $m ^ { * } ( \mathbf { E } \setminus \mathbf { A } ) > 0$ Ceci implique que l’ensemble des points de $\mathbf { A } ^ { c }$ qui ne sont pas des points de dispersion extérieure de A est un ensemble de mesure extérieure strictement positive. 

II.4.27. On suppose que f est mesurable sur $[ a , b ]$ Le théorème de Lusin (voir II.2.27) implique que, étant donné $\varepsilon > 0$ , il existe un ensemble fermé ${ \bf F } \subset [ a , b ]$ tel que $m ( [ a , b ] \backslash \mathbf { F } ) < \varepsilon$ et $f _ { | \mathbf { F } }$ est continue. D’après le problème précédent, presque tous les points de F sont des points de dispersion de $\mathbf { F } ^ { c }$ Donc si $x _ { 0 } \in \mathbf { F }$ est un point de dispersion de $\mathbf { F } ^ { c }$ , on a alors, pour tout $\varepsilon _ { 1 } > 0$ 

$$
\{x \in [ x _ {0} - h, x _ {0} + h ]: | f (x) - f (x _ {0}) | \geqslant \varepsilon_ {1} \} \subset [ x _ {0} - h, x _ {0} + h ] \cap \mathbf {F} ^ {c}
$$

pour $h > 0$ sufisamment petit, ce qui prouve que l’ensemble sur lequel f n’est pas approximativement continue est de mesure plus petite que ε. Puisque l’on peut choisir arbitrairement $\varepsilon > 0$ , on a donc prouvé que la condition est né- cessaire. On suppose maintenant que f est approximativement continue p.p. sur $[ a , b ]$ . Soit c un réel. On montre que l’ensemble $\mathbf { A } = \{ x \in [ a , b ] : f ( x ) > c \}$ est mesurable. D’après II.4.26, il sufit de prouver que presque tous les points de $\mathbf { A } ^ { c }$ sont des points de dispersion extérieure de A. Soit $x _ { 0 } \in \mathbf { A }$ un point de continuité approximative de f. On prend $\varepsilon = f ( x _ { 0 } ) - c > 0$ . On a alors 

$$
\begin{array}{c} \frac {m ^ {*} \left(\{x \in [ x _ {0} - h , x _ {0} + h ] : | f (x) - f (x _ {0}) | \geqslant \varepsilon \}\right)}{2 h} \\ \geqslant \frac {m ^ {*} \left(\{x \in [ x _ {0} - h , x _ {0} + h ] : f (x) \leqslant c \}\right)}{2 h} \\ = \frac {m ^ {*} \left([ x _ {0} - h , x _ {0} + h ] \cap \mathbf {A} ^ {c}\right)}{2 h} \end{array}
$$

et la définition de la continuité approximative implique 

$$
\lim _ {h \to 0} \frac {m ^ {*} ([ x _ {0} - h , x _ {0} + h ] \cap {\bf A} ^ {c})}{2 h} = 0,
$$

ce qui signifie que $x _ { 0 }$ est un point de dispersion extérieure de ${ \bf A } ^ { c }$ . Presque tous les points de A étant des points de continuité approximative de $f ,$ , on a donc prouvé que la condition est sufisante. 

On notera ici qu’une fonction bornée sur $[ a , b ]$ est Riemann-intégrable si et seulement si elle est presque partout continue (voir II.1.55). Le résultat ci-dessus montre qu’une fonction bornée sur $[ a , b ]$ est mesurable et donc Lebesgue-intégrable si et seulement si elle est p.p. approximativement continue. 

II.4.28. On suppose que $x _ { 0 }$ est un point de Lebesgue de $f .$ Pour tout $\varepsilon > 0$ on a 

$$
\frac {m \left(\left\{x \in \left[ x _ {0} , x _ {0} + h \right] : | f (x) - f \left(x _ {0}\right) | \geqslant \varepsilon \right\}\right)}{h} \leqslant \frac {1}{\varepsilon} \cdot \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (x) - f \left(x _ {0}\right) | d x.
$$

On déduit de la définition d’un point de Lebesgue que 

$$
\lim _ {h \to 0 ^ {+}} \frac {m \left(\{x \in [ x _ {0} , x _ {0} + h ] : | f (x) - f (x _ {0}) | \geqslant \varepsilon \}\right)}{h} = 0,
$$

ce qui implique que chaque point de Lebesgue d’une fonction Lebesgueintégrable est un point où elle est approximativement continue. 

Pour prouver que la réciproque est fausse, on considère la fonction définie sur [ 1 , 1] par 

$$
f (x) = \left\{ \begin{array}{l l} 2 ^ {n} & \text { si } \frac {1}{2 ^ {n}} - \frac {1}{2 ^ {2 n + 1}} <   x \leqslant \frac {1}{2 ^ {n}},   n \in \mathbb {N}, \\ 0 & \text { sinon }. \end{array} \right.
$$

On montre d’abord que f est intégrable sur [ 1 , 1]. On a 

$$
\int_ {- 1} ^ {1} f (x) d x = \sum_ {n = 0} ^ {+ \infty} 2 ^ {n} \frac {1}{2 ^ {2 n + 1}} = 1.
$$

On observe maintenant que 0 est un point de continuité approximative de $f .$ Si $\textstyle { \frac { 1 } { 2 ^ { n + 1 } } } < h \leqslant { \frac { 1 } { 2 ^ { n } } }$ , pour $0 < \varepsilon < 1$ , on a 

$$
\begin{array}{l} \frac {m \left([ - h , h ] \cap \{x : f (x) > \varepsilon \}\right)}{2 h} \leqslant \frac {m \left(\left[ - \frac {1}{2 ^ {n}} , \frac {1}{2 ^ {n}} \right] \cap \{x : f (x) > \varepsilon \}\right)}{\frac {2}{2 ^ {n + 1}}} \\ = \frac {\frac {1}{2 ^ {2 n + 1}} + \frac {1}{2 ^ {2 (n + 1) + 1}} + \cdots}{\frac {1}{2 ^ {n}}} \\ = \frac {1}{3 \times 2 ^ {n - 1}} \xrightarrow [ n \to + \infty ]{} 0. \end{array}
$$

Puisque 

$$
\begin{array}{c} 2 ^ {n} \int_ {0} ^ {1 / 2 ^ {n}} | f (x) - f (0) | d x = 2 ^ {n} \int_ {0} ^ {1 / 2 ^ {n}} f (x) d x \\ = 2 ^ {n} \sum_ {k = n} ^ {+ \infty} 2 ^ {k} \frac {1}{2 ^ {2 k + 1}} = 1, \end{array}
$$

0 n’est donc pas un point de Lebesgue de $f .$ 

II.4.29. En considérant le résultat du problème précédent, il sufit de montrer que si f est bornée et mesurable sur $[ a , b ]$ alors tout point de continuité approximative de f est un point de Lebesgue de $f . { \mathrm { ~ S i ~ } } x \in \left] a , b \right[$ est un point de continuité approximative de f et $| f ( t ) | \leqslant M , a \leqslant t \leqslant b$ étant donné $\varepsilon > 0$ on a 

$$
\begin{array}{l} \frac {1}{h} \int_ {x} ^ {x + h} | f (t) - f (x) | d t = \frac {1}{h} \int_ {[ x, x + h ] \cap \{t: | f (t) - f (x) | \geqslant \varepsilon \}} | f (t) - f (x) | d t \\ \qquad + \frac {1}{h} \int_ {[ x, x + h ] \cap \{t: | f (t) - f (x) | <   \varepsilon \}} | f (t) - f (x) | d t \\ \leqslant 2 M \frac {m ([ x , x + h ] \cap \{t : | f (t) - f (x) | \geqslant \varepsilon \})}{b} + \varepsilon . \end{array}
$$

Un passage à la limite lorsque h tend vers 0 donne 

$$
\lim _ {h \rightarrow 0} \frac {1}{h} \int_ {x} ^ {x + h} | f (t) - f (x) | d t \leqslant \varepsilon
$$

et $\varepsilon > 0$ pouvant être choisi arbitrairement petit, le résultat demandé s’ensuit. 

II.4.30. On suppose d’abord que $x _ { 0 } \in ] a , b [$ est un point de continuité approximative de f au sens de la définition donnée en II.4.27. Pour $n \in \mathbb { N } ^ { * }$ on définit 

$$
\mathbf {B} _ {n} = \left\{x \in [ a, b ]: | f (x) - f (x _ {0}) | \geqslant \frac {1}{n} \right\}
$$

et, pour h strictement positif, on pose 

$$
\mathbf {B} _ {n, h} = \mathbf {B} _ {n} \cap [ x _ {0} - h, x _ {0} + h ].
$$

On sait de II.1.11 qu’il existe un <sub>δ</sub>-ensemble ${ \bf G } _ { n }$ tel que ${ \bf B } _ { n } ~ \subset ~ { \bf G } _ { n }$ et $m ^ { * } ( \mathbf { B } _ { n } ) = m ( \mathbf { G } _ { n } )$ Si ${ \bf G } _ { n , h } = { \bf G } _ { n } \cap [ x _ { 0 } - h , x _ { 0 } + h ]$ , alors ${ \bf G } _ { n , h }$ est un ensemble mesurable contenant $\mathbf { B } _ { n , h }$ et $m ^ { * } ( { \bf B } _ { n , h } ) = m ( { \bf G } _ { n , h } )$ . En efet, on a 

$$
\mathbf {G} _ {n} = \mathbf {G} _ {n, h} \cup (\mathbf {G} _ {n} \setminus [ x _ {0} - h  , x _ {0} + h ]),
$$

$$
\mathbf {B} _ {n} = \mathbf {B} _ {n, h} \cup (\mathbf {B} _ {n} \setminus [ x _ {0} - h  , x _ {0} + h ])
$$

et, puisque $\mathbf { B } _ { n } \subset \mathbf { G } _ { n }$ et ${ \bf B } _ { n , h } \subset { \bf G } _ { n , h }$ , on obtient 

$$
\begin{array}{l} m ^ {*} (\mathbf {B} _ {n}) \leqslant m ^ {*} (\mathbf {B} _ {n, h}) + m ^ {*} (\mathbf {B} _ {n} \setminus [ x _ {0} - h  , x _ {0} + h ]) \\ \quad \leqslant m (\mathbf {G} _ {n, h}) + m (\mathbf {G} _ {n} \setminus [ x _ {0} - h  , x _ {0} + h ]) \\ \quad = m (\mathbf {G} _ {n}) = m ^ {*} (\mathbf {B} _ {n}). \end{array}
$$

Ceci implique 

$$
m ^ {*} (\mathbf {B} _ {n, h}) = m (\mathbf {G} _ {n, h})
$$

et 

$$
m ^ {*} (\mathbf {B} _ {n} \setminus [ x _ {0} - h, x _ {0} + h ]) = m (\mathbf {G} _ {n} \setminus [ x _ {0} - h, x _ {0} + h ]).
$$

Par définition de la continuité approximative, 

$$
\lim _ {h \to 0} \frac {m ^ {*} (\mathbf {B} _ {n} \cap [ x _ {0} - h , x _ {0} + h ])}{2 h} = 0
$$

et il existe donc $h _ { n }$ tel que 

$$
\frac {m ^ {*} (\mathbf {B} _ {n} \cap [ x _ {0} - h , x _ {0} + h ])}{2 h} \leqslant \frac {1}{n}
$$

pour $0 < h \leqslant h _ { n }$ . Si maintenant $\mathbf { C } _ { n } = \left[ a , b \right] \backslash \mathbf { B } _ { n }$ , alors ${ \bf C } _ { n } \supset [ a , b ] \backslash { \bf G } _ { n } = { \bf H } _ { n }$ et $m ^ { * } ( \mathbf { C } _ { n } ) \geqslant m ( \mathbf { H } _ { n } ) = b - a - m ( \mathbf { G } _ { n } )$ . De plus, pour $0 < h \leqslant h _ { n }$ , on a 

$$
\frac {m ^ {*} (\mathbf {C} _ {n} \cap [ x _ {0} - h , x _ {0} + h ])}{2 h} \geqslant \frac {m (\mathbf {H} _ {n , h})}{2 h} \geqslant \frac {2 h - m (\mathbf {G} _ {n , h})}{2 h} \geqslant 1 - \frac {1}{n},
$$

où ${ \bf H } _ { n , h } = { \bf H } _ { n } \cap [ x _ { 0 } - h , x _ { 0 } + h ]$ . On remarque encore que l’on peut choisir $h _ { n }$ de sorte que $h _ { n + 1 } < h _ { n }$ et $\operatorname* { l i m } _ { n \to + \infty } h _ { n } = 0$ . On définit alors 

$$
\mathbf {A} _ {n} = \mathbf {H} _ {n, h _ {n}} \setminus \left[ x _ {0} - \frac {h _ {n + 1}}{n}, x _ {0} + \frac {h _ {n + 1}}{n} \right]
$$

et on pose 

$$
\mathbf {A} = \bigcup_ {n = 3} ^ {+ \infty} \mathbf {A} _ {n} \cup \{x _ {0} \}.
$$

Il découle de ce qui précède que, pour $h _ { n + 1 } < h \leqslant h _ { n }$ , on a 

$$
\begin{array}{l} \frac {m (\mathbf {A} \cap [ x _ {0} - h , x _ {0} + h ])}{2 h} \geqslant \frac {m (\mathbf {A} _ {n} \cap [ x _ {0} - h , x _ {0} + h ])}{2 h} \\ = \frac {m (\mathbf {H} _ {n , h}) - 2 \frac {h _ {n + 1}}{n}}{2 h} \geqslant 1 - \frac {1}{n} - \frac {h _ {n + 1}}{n h} \\ > 1 - \frac {2}{n}, \end{array}
$$

ce qui montre que $x _ { 0 }$ est un point de densité de A. On prouve maintenant que $f _ { | \mathbf { A } }$ est continue en $x _ { 0 }$ . Étant donné $\varepsilon > 0$ , il existe $n \in \mathbb { N } ^ { * }$ tel que $\begin{array} { r } { \frac { 1 } { n } \ < \ \varepsilon . \ \mathrm { S i } \ | x - x _ { 0 } | \ < \ \frac { h _ { n } } { n - 1 } } \end{array}$ et $x \in { \textbf { A } }$ il découle alors de la construction de A que $x \notin \mathbf { A } _ { m }$ pour $m \ < \ n$ Donc, $x \in \mathbf { A } _ { k }$ pour un certain $k \geqslant n$ et $\begin{array} { r } { | f ( x ) - f ( x _ { 0 } ) | < \frac { 1 } { k } \leqslant \frac { 1 } { n } < \varepsilon } \end{array}$ 

On suppose maintenant qu’il existe un ensemble mesurable A tel que x0 soit un point de densité de A et tel que la restriction de f à A soit continue en $x _ { 0 }$ . Étant donné $\varepsilon > 0$ , il existe alors $h > 0$ tel que 

$$
\{x \in [ x _ {0} - h  , x _ {0} + h ]: | f (x) - f (x _ {0}) | \geqslant \varepsilon \} \subset [ x _ {0} - h  , x _ {0} + h ] \setminus \mathbf {A}.
$$

Réciproquement, 

$$
\begin{array}{c} \varlimsup_ {h \to 0} \frac {m ^ {*} \left(\{x \in [ x _ {0} - h , x _ {0} + h ] : | f (x) - f (x _ {0}) | \geqslant \varepsilon \}\right)}{2 h} \\ \leqslant 1 - \lim _ {h \to 0} \frac {m \left(\mathbf {A} \cap [ x _ {0} - h , x _ {0} + h ]\right)}{2 h} = 0, \end{array}
$$

la dernière égalité se déduisant du fait que $x _ { 0 }$ est un point de densité de A. 

II.4.31. [C. Gofman, Amer. Math. Monthly 84(1977), 205-206]. Soit A l’ensemble de Cantor généralisé construit en I.7.12 pour $\alpha = \textstyle \frac { 1 } { 2 } . \mathbf { G } = [ 0 , 1 ] \setminus \mathbf { A }$ est un sous-ensemble ouvert dense de [0 , 1]. Si $\mathbf { G } = \bigcup _ { n = 1 } ^ { + \infty } \mathbf { I } _ { n }$ les ${ \mathbf I } _ { n }$ étant des intervalles ouverts deux à deux disjoints, alors $\begin{array} { r } { m ( \mathbf { G } ) = \displaystyle \sum _ { n = 1 } ^ { + \infty } | \mathbf { I } _ { n } | = \frac { 1 } { 2 } } \end{array}$ Pour tout n, soit $\mathbf { J } _ { n } \subset \mathbf { I } _ { n }$ un intervalle fermé à l’intérieur de $I _ { n }$ tel que $| { \bf J } _ { n } | = | { \bf I } _ { n } | ^ { 2 }$ Pour tout n, on définit f sur ${ \bf J } _ { n }$ comme étant continue, de valeurs comprises entre 0 et 1, valant 1 au centre de ${ \bf J } _ { n }$ et 0 à ses extrémités. Si x n’appartient pas $\mathrm { ~ \AA ~ } \bigcup _ { n = 1 } ^ { + \infty } \mathbf { J } _ { n }$ on pose alors $f ( x ) = 0$ On montre d’abord que f n’est pas Riemann-intégrable sur [0 , 1]. Soit $0 = x _ { 0 } < x _ { 1 } < \cdot \cdot \cdot < x _ { m } = 1$ une partition de [0 , 1]. Si $| x _ { k - 1 } , x _ { k } [ \cap \mathbf { A } \neq \emptyset$ l’oscillation de f sur $[ x _ { k - 1 } , x _ { k } ]$ est égale à 1. Puisque $\begin{array} { r } { m ( \mathbf { A } ) = \frac { 1 } { 2 } } \end{array}$ la somme des longueurs des intervalles $[ x _ { k - 1 } , x _ { k } ]$ sur lesquels l’oscillation de f est égale à 1 est supérieure $\begin{array} { r } { \mathrm { ~ \dot { ~ a ~ } ~ } \frac { 1 } { 2 } } \end{array}$ En conséquence, 

$$
\overline {{\int_ {0} ^ {1}}} f (x) d x - \underline {{\int_ {0} ^ {1}}} f (x) d x \geqslant \frac {1}{2}.
$$

On prouve maintenant que f est approximativement continue sur $[ 0 , 1 ]$ . Par définition, f est continue sur G. Soit $x _ { 0 } \in \mathbf { A }$ . On se donne $0 < \varepsilon < 1$ . Il est clair que tout intervalle $[ x _ { 0 } - h , x _ { 0 } + h ] \ ( h > 0 )$ contient une infinité d’intervalles ${ \mathbf { I } } _ { n } . \mathrm { S i } \ h$ est sufisamment petit, alors seuls des intervalles ${ \mathbf I } _ { n }$ pour n assez grand peuvent être contenus dans $[ x _ { 0 } - h , x _ { 0 } + h ]$ . Donc, pour h sufisamment petit, 

$$
\frac {m \left(\left\{x \in [ x _ {0} - h , x _ {0} + h ] : | f (x) - f (x _ {0}) | > \varepsilon \right\}\right)}{2 h} \leqslant \frac {\sum^ {\prime} | \mathbf {J} _ {n} | + r _ {1} + r _ {2}}{2 h},
$$

où $\Sigma ^ { \prime }$ représente la somme sur les n tels que $\mathbf { I } _ { n } ~ \subset ~ [ x _ { 0 } ~ - ~ h , x _ { 0 } ~ + ~ h ]$ $r _ { 1 } ~ = ~ m ( \mathbf { J } _ { k } \cap \left[ x _ { 0 } - h , x _ { 0 } + h \right] )$ si $x _ { 0 } \mathrm { ~ - ~ } h \in \mathrm { ~ } \mathbf { J } _ { k }$ et $r _ { 1 } ~ = ~ 0$ autrement, $r _ { 2 } = m ( \mathbf { J } _ { s } \cap [ x _ { 0 } - h , x _ { 0 } + h ] )$ si $x _ { 0 } + h \in \mathbf { J } _ { s }$ et $r _ { 2 } = 0$ autrement. On a 

$$
\frac {r _ {1}}{2 h} \leqslant \frac {| \mathbf {I} _ {k} | ^ {2}}{| \mathbf {I} _ {k} | - | \mathbf {J} _ {k} |} = \frac {| \mathbf {I} _ {k} |}{1 - | \mathbf {I} _ {k} |}
$$

et $\textstyle { \frac { r _ { 2 } } { 2 h } }$ vérifie aussi une majoration semblable. De plus, 

$$
\frac {\sum^ {\prime} | \mathbf {J} _ {n} |}{2 h} \leqslant \frac {\sum^ {\prime} | \mathbf {J} _ {n} |}{\sum^ {\prime} | \mathbf {I} _ {n} |} = \frac {\sum^ {\prime} | \mathbf {I} _ {n} | ^ {2}}{\sum^ {\prime} | \mathbf {I} _ {n} |} \leqslant \sum^ {\prime} \frac {| \mathbf {I} _ {n} | ^ {2}}{| \mathbf {I} _ {n} |} = \sum^ {\prime} | \mathbf {I} _ {n} |.
$$

Il s’ensuit que $x _ { 0 }$ est un point de continuité approximative de $f .$ . Il sufit alors de faire appel aux résultats de II.4.22 et II.4.29. 

II.4.32. On note d’abord que G est une fonction croissante sur $\mathbb { R } .$ lim $G ( t ) = 0$ et $\operatorname* { l i m } _ { t \to + \infty } G ( t ) = b - a$ Pour $n \in \mathbb { N } ^ { * }$ choisi arbitrairement $t {  } { - } \infty$ et $k \in \mathbb { Z }$ , on pose 

$$
\mathbf {I} _ {k} = \left[ \frac {k - 1}{n}, \frac {k}{n} \right] \quad \text { et } \quad \mathbf {A} _ {k} = \left\{x \in [ a, b ]: \frac {k - 1}{n} \leqslant f (x) <   \frac {k}{n} \right\}.
$$

On a alors $\begin{array} { r } { G \left( \frac k n \right) - G \left( \frac { k - 1 } { n } \right) = m ( \mathbf { A } _ { k } ) } \end{array}$ , 

$$
\frac {k - 1}{n} m (\mathbf {A} _ {k}) \leqslant \int_ {\mathbf {A} _ {k}} f d m \leqslant \frac {k}{n} m (\mathbf {A} _ {k})
$$

et 

$$
\begin{array}{c} \frac {k - 1}{n} \left(G \left(\frac {k}{n}\right) - G \left(\frac {k - 1}{n}\right)\right) \leqslant \int_ {(k - 1) / n} ^ {k / n} t   d (G (t)) \\ \leqslant \frac {k}{n} \left(G \left(\frac {k}{n}\right) - G \left(\frac {k - 1}{n}\right)\right). \end{array}
$$

Donc, 

$$
\left| \int_ {\mathbf {A} _ {k}} f d m - \int_ {(k - 1) / n} ^ {k / n} t d (G (t)) \right| \leqslant \frac {1}{n} \left(G \left(\frac {k}{n}\right) - G \left(\frac {k - 1}{n}\right)\right).
$$

Puisque 

$$
\sum_ {k = 1} ^ {+ \infty} \frac {1}{n} \left(G \left(\frac {k}{n}\right) - G \left(\frac {k - 1}{n}\right)\right) = \frac {1}{n} (b - a - G (0))
$$

et $\sum _ { k = 1 } ^ { + \infty } \int _ { \bf A } { } _ { k } \ : f d m = \int _ { a } ^ { b } f ^ { + } ( x ) d x < + \infty$ on voit que $\sum _ { k = 1 } ^ { + \infty } \int _ { ( k - 1 ) / n } ^ { k / n } t d ( G ( t ) )$ converge, ce qui signifie que l’intégrale $\textstyle \int _ { 0 } ^ { + \infty } t d ( G ( t ) )$ converge et on a 

$$
\left| \int_ {0} ^ {+ \infty} t d (G (t)) - \int_ {a} ^ {b} f ^ {+} (x) d x \right| \leqslant \frac {1}{n} (b - a - G (0)).
$$

 Un passage à la limite lorsque n tend vers + montre que 

$$
\int_ {0} ^ {+ \infty} t d (G (t)) = \int_ {a} ^ {b} f ^ {+} (x) d x.
$$

On peut prouver de façon complètement semblable que 

$$
\int_ {- \infty} ^ {0} t d (G (t)) = \int_ {a} ^ {b} f ^ {-} (x) d x.
$$

## II.5. Séries de Fourier

II.5.1. Si $\rho _ { n } = \sqrt { a _ { n } ^ { 2 } + b _ { n } ^ { 2 } } \neq 0$ , alors 

$$
a _ {n} \cos n x + b _ {n} \sin n x = \rho_ {n} \left(\frac {a _ {n}}{\rho_ {n}} \cos n x + \frac {b _ {n}}{\rho_ {n}} \sin n x\right)
$$

et il sufit de prendre $\alpha _ { n }$ tel que sin $\begin{array} { r } { \alpha _ { n } = \frac { a _ { n } } { \rho _ { n } } } \end{array}$ et cos $\begin{array} { r } { \alpha _ { n } = \frac { b _ { n } } { \rho _ { n } } } \end{array}$ 

II.5.2. D’après II.3.27, étant donné $\varepsilon > 0$ , il existe une fonction continue $g$ sur $[ - \pi , \pi ]$ telle que 

$$
\int_ {- \pi} ^ {\pi} | f (x) - g (x) | d x <   \frac {\varepsilon}{2}.
$$

D’après I.4.11, 

$$
\lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} g (x) \cos n x d x = \lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} g (x) \sin n x d x = 0
$$

et on obtient 

$$
\begin{array}{c} \left| \int_ {- \pi} ^ {\pi} f (x) \cos n x d x \right| \leqslant \int_ {- \pi} ^ {\pi} | f (x) - g (x) | d x + \left| \int_ {- \pi} ^ {\pi} g (x) \cos n x d x \right| \\ \leqslant \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon \end{array}
$$

pour n sufisamment grand. 

II.5.3. En faisant le changement de variable $\begin{array} { r } { x = t + \frac { \pi } { n } } \end{array}$ , on obtient 

$$
\begin{array}{l} a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x d x = - \frac {1}{\pi} \int_ {- \pi - \frac {\pi}{n}} ^ {\pi - \frac {\pi}{n}} f \left(t + \frac {\pi}{n}\right) \cos n t d t \\ = - \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f \left(t + \frac {\pi}{n}\right) \cos n t d t, \end{array}
$$

la dernière égalité se déduisant de la périodicité de l’intégrande. D’où, 

$$
a _ {n} = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \left(f (x) - f \left(t + \frac {\pi}{n}\right)\right) \cos n x d x = O \left(n ^ {- \alpha}\right).
$$

II.5.4. La fonction f étant à variation bornée sur $[ - \pi , \pi ]$ , on observe d’abord qu’elle est Riemann (et donc Lebesgue) intégrable sur cet intervalle. De plus, f peut s’écrire comme la diférence de deux fonctions croissantes positives, par exemple $f = f _ { 1 } - f _ { 2 }$ . D’après la forme de Bonnet du second théorème de la moyenne (voir I.3.17(a)), 

$$
\int_ {- \pi} ^ {\pi} f _ {1} (x) \cos n x d x = f _ {1} (\pi) \int_ {c} ^ {\pi} \cos n x d x = - f _ {1} (\pi) \frac {\sin n c}{n} = O \left(n ^ {- 1}\right).
$$

II.5.5. Puisque la fonction f est absolument continue sur $[ - \pi , \pi ]$ , il existe $g \in L ^ { 1 } \left[ - \pi , \pi \right]$ telle que 

$$
f (x) = f (- \pi) + \int_ {- \pi} ^ {x} g (t) d t
$$

(voir le théorème 2 énoncé au début de la section II.4). Une intégration par parties (II.4.14 ou II.4.15) donne donc 

$$
\begin{array}{c} a _ {n} = \frac {1}{\pi} \left(f (x) \frac {\sin n x}{n} \Big | _ {- \pi} ^ {\pi} - \frac {1}{n} \int_ {- \pi} ^ {\pi} g (x) \sin n x d x\right) \\ = - \frac {1}{n \pi} \int_ {- \pi} ^ {\pi} g (x) \sin n x d x. \end{array}
$$

On applique maintenant le résultat de II.5.2 pour voir que $a _ { n } = o \left( n ^ { - 1 } \right)$ . De même, $b _ { n } = o \left( n ^ { - 1 } \right)$ 

II.5.6. On voit, en intégrant k fois par parties, que les coeficients de Fourier de f sont égaux à 

$$
\pm \frac {1}{\pi n ^ {k}} \int_ {- \pi} ^ {\pi} f ^ {(k)} (x) \cos n x d x \quad \mathrm{ou} \quad \pm \frac {1}{\pi n ^ {k}} \int_ {- \pi} ^ {\pi} f ^ {(k)} (x) \sin n x d x.
$$

Puisque $f ^ { ( k ) }$ est continue sur $[ - \pi , \pi ]$ , d’après le résultat de I.4.11, on a 

$$
\lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} f ^ {(k)} (x) \sin n x d x = \lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} f ^ {(k)} (x) \cos n x d x = 0.
$$

II.5.7. On a 

$$
\begin{array}{l} s _ {n} (x) = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} f (t)   d t + \sum_ {k = 1} ^ {n} \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (t) (\cos k t \cos k x + \sin k t \sin k x)   d t \\ = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (t) \left(\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k (t - x)\right) d t \\ = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (t) \frac {\sin \left(n + \frac {1}{2}\right) (t - x)}{2 \sin \frac {1}{2} (t - x)}   d t, \end{array}
$$

la dernière égalité se déduisant de l’identité trigonométrique bien connue 

$$
\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k \alpha = \frac {\sin \left(n + \frac {1}{2}\right) \alpha}{2 \sin \frac {1}{2} \alpha}, \quad \alpha \neq 2 m \pi , m \in \mathbb {Z}.
$$

II.5.8. Comme dans la solution de I.4.8, on peut montrer que si f est $\mathrm { p } \acute { \mathrm { e } } -$ riodique de période $2 \pi$ et intégrable sur $[ - \pi , \pi ]$ , on a alors, pour tout x réel, 

$$
\int_ {- \pi + x} ^ {\pi + x} f (t) d t = \int_ {- \pi} ^ {\pi} f (t) d t.
$$

On obtient donc, en utilisant la formule démontrée en II.5.7, 

$$
\begin{array}{c} s _ {n} (x) = \frac {1}{\pi} \int_ {- \pi + x} ^ {\pi + x} f (t) \frac {\sin \left(n + \frac {1}{2}\right) (t - x)}{2 \sin \frac {1}{2} (t - x)} d t \\ = \int_ {- \pi} ^ {\pi} f (t + x) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t, \end{array}
$$

la dernière égalité se déduisant de la formule de changement de variable pour l’intégrale de Lebesgue (voir II.4.13). $\mathrm { D ' _ { o \dot { u } } }$ 

$$
\begin{array}{r} s _ {n} (x) = \frac {1}{\pi} \int_ {- \pi} ^ {0} f (t + x) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t + \frac {1}{\pi} \int_ {0} ^ {\pi} f (t + x) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t \\ = \frac {1}{\pi} \int_ {0} ^ {\pi} f (x - t) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t + \frac {1}{\pi} \int_ {0} ^ {\pi} f (t + x) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t. \end{array}
$$

II.5.9. Notre but est de montrer que $\operatorname* { l i m } _ { n  + \infty } s _ { n } ( x _ { 0 } ) = f ( x _ { 0 } )$ où $\{ s _ { n } ( x _ { 0 } ) \}$ est la suite des sommes partielles de la série de Fourier de $f$ en $x _ { 0 }$ . En appliquant à $f ( x ) \equiv 1$ la formule obtenue au problème précédent pour $s _ { n } ( x )$ , on obtient 

$$
1 = \frac {2}{\pi} \int_ {0} ^ {\pi} \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t.
$$

D’où, 

$$
s _ {n} (x _ {0}) - f (x _ {0}) = \frac {1}{\pi} \int_ {0} ^ {\pi} \left(f (x _ {0} + t) + f (x _ {0} - t) - 2 f (x _ {0})\right) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t.
$$

En posant $\varphi ( t ) = f ( x _ { 0 } + t ) + f ( x _ { 0 } - t ) - 2 f ( x _ { 0 } )$ on a $| \boldsymbol { \varphi } ( t ) | \leqslant 2 L | t | ^ { \alpha }$ pour $| t | < \delta$ . On remarque alors que $\textstyle { \frac { \varphi ( t ) } { t } }$ est intégrable sur $[ 0 , \pi ]$ . En efet, 

$$
\int_ {0} ^ {\delta} \frac {| \varphi (t) |}{t} d t \leqslant \int_ {0} ^ {\delta} 2 L t ^ {\alpha - 1} d t <   + \infty .
$$

La fonction 

$$
\frac {| \varphi (t) |}{\sin {\frac {1}{2}} t} = \frac {| \varphi (t) |}{t} \cdot \frac {t}{\sin {\frac {1}{2}} t}
$$

est donc aussi intégrable sur $[ 0 , \pi ]$ . Il découle de la solution de II.5.2 que 

$$
\lim _ {n \to + \infty} (s _ {n} (x _ {0}) - f (x _ {0})) = \lim _ {n \to + \infty} \frac {1}{\pi} \int_ {0} ^ {\pi} \varphi (t) \frac {\sin (n + \frac {1}{2}) t}{2 \sin \frac {1}{2} t} d t = 0.
$$

II.5.10. On prouve d’abord le lemme suivant. 

Si g est croissante sur $[ 0 , a ]$ , alors 

$$
\lim _ {n \to + \infty} \int_ {0} ^ {a} g (x) \frac {\sin n x}{x} d x = \frac {\pi}{2} g (0 ^ {+}).
$$

On a 

$$
\int_ {0} ^ {a} g (x) \frac {\sin n x}{x} d x = g (0 ^ {+}) \int_ {0} ^ {a} \frac {\sin n x}{x} d x + \int_ {0} ^ {a} \left(g (x) - g (0 ^ {+})\right) \frac {\sin n x}{x} d x.
$$

En faisant le changement de variable $n x = t$ et en utilisant le résultat de I.5.33, on obtient 

$$
g (0 ^ {+}) \int_ {0} ^ {a} \frac {\sin n x}{x} d x = g (0 ^ {+}) \int_ {0} ^ {n a} \frac {\sin t}{t} d t \xrightarrow [ n \to + \infty ]{} g (0 ^ {+}) \frac {\pi}{2}.
$$

De plus, étant donné $\varepsilon > 0$ il existe $\delta > 0$ tel que $0 \leqslant g ( x ) - g ( 0 ^ { + } ) < \varepsilon$ pour $0 < x \leqslant \delta$ . On écrit alors 

$$
\begin{array}{c} \int_ {0} ^ {a} \left(g (x) - g (0 ^ {+})\right) \frac {\sin n x}{x} d x = \int_ {0} ^ {\delta} \left(g (x) - g (0 ^ {+})\right) \frac {\sin n x}{x} d x \\ + \int_ {\delta} ^ {a} \left(g (x) - g (0 ^ {+})\right) \frac {\sin n x}{x} d x \\ = I _ {1} + I _ {2}. \end{array}
$$

On obtient, en utilisant la forme de Bonnet du second théorème de la moyenne donnée en I.3.17(a), 

$$
I _ {1} = \left(g (\delta) - g (0 ^ {+})\right) \int_ {c} ^ {\delta} \frac {\sin n x}{x} d x = \left(g (\delta) - g (0 ^ {+})\right) \int_ {n c} ^ {n \delta} \frac {\sin x}{x} d x
$$

pour un certain $c \in [ 0 , \delta ]$ . Puisque $\begin{array} { r } { \int _ { 0 } ^ { + \infty } { \frac { \sin { x } } { x } } d x = \frac { \pi } { 2 } } \end{array}$ , la fonction $x \mapsto \int _ { 0 } ^ { x } { \frac { \sin t } { t } }$ dt est bornée. Il existe donc $M > 0$ tel que $\begin{array} { r } { \left| \int _ { n c } ^ { n \delta } \frac { \sin x } { x } \overline { { d x } } \right| \leqslant M } \end{array}$ et $| I _ { 1 } | < M \varepsilon$ . Enfin, d’après I.3.18, $I _ { 2 }$  tend vers 0 lorsque n tend vers + , ce qui conclut la démonstration du lemme. 

On se tourne maintenant vers la démonstration du test de Dirichlet-Jordan. On a 

$$
\begin{array}{l} s _ {n} (x _ {0}) = \frac {1}{\pi} \int_ {0} ^ {\delta} \left(f (x _ {0} + t) + f (x _ {0} - t)\right) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t \\ \qquad + \frac {1}{\pi} \int_ {\delta} ^ {\pi} \left(f (x _ {0} + t) + f (x _ {0} - t)\right) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t \\ \qquad = J _ {1} + J _ {2}. \end{array}
$$

Puisque la fonction 

$$
t \mapsto \frac {f (x _ {0} + t) + f (x _ {0} - t)}{2 \sin \frac {1}{2} t}
$$

est intégrable sur $[ \delta , \pi ]$ , on voit, comme dans la solution de II.5.2, que $J _ { 2 }$ tend vers 0 lorsque n tend vers + . De plus, $J _ { 1 }$ peut aussi s’écrire sous la forme 

$$
J _ {1} = \frac {1}{\pi} \int_ {0} ^ {\delta} (f (x _ {0} + t) + f (x _ {0} - t)) \frac {\frac {1}{2} t}{\sin \frac {1}{2} t} \frac {\sin (n + \frac {1}{2}) t}{t} d t.
$$

La fonction $t \mapsto { \frac { { \frac { 1 } { 2 } } t } { \sin { \frac { 1 } { 2 } } t } }$ étant croissante sur $[ 0 , \delta ]$ , la fonction 

$$
t \mapsto (f (x _ {0} + t) + f (x _ {0} - t)) \frac {\frac {1}{2} t}{\sin \frac {1}{2} t}
$$

est à variation bornée sur $[ 0 , \delta ]$ et est donc égale à la diférence de deux fonctions croissantes. On obtient le résultat cherché en appliquant le lemme à ces deux fonctions. 

II.5.11. On considère la fonction définie par 

$$
f (x) = \left\{ \begin{array}{l l} \frac {1}{\ln \frac {| x |}{2 \pi}} & \text { si } x \in [ - \pi  , \pi ] \setminus \{0 \}, \\ 0 & \text { si } x = 0. \end{array} \right.
$$

La fonction $f$ est à variation bornée sur $[ - \pi , \pi ]$ mais ne vérifie aucune condition de Lipschitz (voir I.2.13). D’autre part, la fonction 

$$
g (x) = \left\{ \begin{array}{l l} x \cos \frac {x}{2 \pi} & \text { si } x \in [ - \pi  , \pi ] \setminus \{0 \}, \\ 0 & \text { si } x = 0 \end{array} \right.
$$

vérifie une condition de Lipschitz en $0 ,$ autrement dit $| g ( x ) - g ( 0 ) | \leqslant | x |$ mais n’est à variation bornée sur aucun voisinage de 0 (voir I.2.5). 

II.5.12. On pose $\begin{array} { r } { f ( x ) = \frac { \pi - x } { 2 } } \end{array}$ pour $x \in ] 0 , 2 \pi [ , f ( 0 ) = 0$ et on prolonge cette fonction à R en une fonction périodique de période 2π. D’après le test de Dirichlet-Jordan (voir II.5.10), la série de Fourier de $f$ converge vers $f .$ Puisque 

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \frac {\pi - x}{2} \cos n x d x = 0 \quad \mathrm{pour} n \in \mathbb {N}
$$

et 

$$
b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \frac {\pi - x}{2} \sin n x d x = \frac {1}{n} \quad \mathrm{pour} n \in \mathbb {N} ^ {*},
$$

on obtient 

$$
{\frac {\pi - x}{2}} = \sum_ {n = 1} ^ {+ \infty} {\frac {\sin n x}{n}}, \quad 0 <   x <   2 \pi .
$$

On voit, en remplaçant x par $2 x .$ , que 

$$
{\frac {\pi - 2 x}{4}} = \sum_ {n = 1} ^ {+ \infty} {\frac {\sin 2 n x}{2 n}}, \quad 0 <   x <   \pi .
$$

Donc, 

$$
{\frac {\pi}{4}} = \sum_ {n = 1} ^ {+ \infty} {\frac {\sin (2 n - 1) x}{2 n - 1}}, \quad 0 <   x <   \pi .
$$

Si on prend maintenant successivement $\begin{array} { r } { x = \frac { \pi } { 2 } } \end{array}$ et $\begin{array} { r } { x = \frac { \pi } { 3 } } \end{array}$ on obtient les deux dernières égalités. 

II.5.13. Si $f ( x ) = \sum _ { n = 1 } ^ { + \infty } { \frac { \cos n x } { n ^ { 2 } } }$ alors, d’après le résultat du problème précé- dent, $\begin{array} { r } { f ^ { \prime } ( x ) = - \frac { \pi - x } { 2 } } \end{array}$ . Puisque $\begin{array} { r } { f ( 0 ) = \frac { \pi ^ { 2 } } { 6 } } \end{array}$ on voit que $\begin{array} { r } { f ( x ) = \frac { \pi ^ { 2 } } { 6 } - \frac { \pi x } { 2 } + \frac { x ^ { 2 } } { 4 } } \end{array}$ . De même, si on pose 

$$
g (x) = \sum_ {n = 1} ^ {+ \infty} \frac {\sin n x}{n ^ {3}},
$$

alors $\begin{array} { r } { g ^ { \prime \prime } ( x ) = - \frac { \pi - x } { 2 } } \end{array}$ et $\begin{array} { r } { g ^ { \prime } ( 0 ) = \frac { \pi ^ { 2 } } { 6 } } \end{array}$ Donc, $\begin{array} { r } { g ( x ) = \frac { x ^ { 3 } } { 1 2 } - \frac { \pi x ^ { 2 } } { 4 } + \frac { \pi ^ { 2 } x } { 6 } . } \end{array}$ . 

II.5.14. La fonction f définie dans la solution de II.5.12 est à variation bornée sur $[ - \pi , \pi ]$ mais $\begin{array} { r } { b _ { n } = \frac { 1 } { n } } \end{array}$ n’est pas un $o ( n ^ { - 1 } )$ 

II.5.15. On a 

$$
s _ {n} ^ {\prime} (x) = \sum_ {k = 1} ^ {n} \cos k x = \frac {\cos \frac {(n + 1) x}{2} \sin \frac {n x}{2}}{\sin \frac {x}{2}}.
$$

Donc $\textstyle x _ { n } = { \frac { \pi } { n + 1 } }$ et 

$$
s _ {n} \left(\frac {\pi}{n + 1}\right) = \sum_ {k = 1} ^ {n} \frac {\sin \frac {k \pi}{n + 1}}{\frac {k \pi}{n + 1}} \frac {\pi}{n + 1} \xrightarrow [ n \to + \infty ]{} \int_ {0} ^ {\pi} \frac {\sin x}{x} d x.
$$

On remarque que, d’après le test de Dirichlet-Jordan (voir II.5.10), $\operatorname * { l i m } _ { n  + \infty } s _ { n } ( x ) = f ( x )$ pour $x \ \in \ ] 0 , 2 \pi [ \mathrm { \Large ~ e t } \ \operatorname* { l i m } _ { n \to + \infty } s _ { n } ( 0 ) \ = \ 0 \ = \ \operatorname* { l i m } _ { n \to + \infty } s _ { n } ( 2 \pi )$ et, d’après ce qui précède, la convergence de $\left\{ s _ { n } \right\}$ ne peut pas être uniforme sur [0 , 2π]. 

II.5.16. On pose $f ( x ) = e ^ { a x }$ pour $\begin{array} { r } { 0 < x < 2 \pi , f ( 0 ) = \frac { 1 + e ^ { 2 \pi a } } { 2 } } \end{array}$ et on prolonge cette fonction à R en une fonction 2π-périodique. On voit, en appliquant le test de Dirichlet-Jordan (voir II.5.10), que la série de Fourier de f converge vers f sur R et la première formule s’obtient par un simple calcul. Pour obtenir le seconde égalité, on prend la symétrie par rapport à l’axe des ordonnées du graphe de $x \mapsto e ^ { a x } , x \in [ 0 , \pi ]$ , pour obtenir une fonction g paire et définie sur $[ - \pi , \pi ]$ . Si l’on considère la symétrie par rapport à l’origine du graphe de $x \mapsto e ^ { a x } , x \in ] 0 , \pi [ .$ , on obtient une fonction impaire sur $] - \pi , 0 [ \cup ] 0 , \pi [$ Si on pose de plus $h ( 0 ) = h ( - \pi ) = h ( \pi ) = 0$ , on obtient la dernière égalité. On a 

aussi 

$$
f (0) = \frac {1 + e ^ {2 a \pi}}{2} = \frac {e ^ {2 a \pi} - 1}{\pi} \left(\frac {1}{2 a} + \sum_ {n = 1} ^ {+ \infty} \frac {a}{a ^ {2} + n ^ {2}}\right),
$$

$$
g (0) = 1 = \frac {e ^ {a \pi} - 1}{a \pi} + \frac {2}{\pi} \sum_ {n = 1} ^ {+ \infty} ((- 1) ^ {n} e ^ {a \pi} - 1) \frac {a}{a ^ {2} + n ^ {2}}.
$$

II.5.17. On obtient, en utilisant la première égalité de II.5.16, 

$$
{\frac {\pi}{e ^ {2 \pi a} - 1}} e ^ {a x} + {\frac {\pi}{e ^ {- 2 \pi a} - 1}} e ^ {- a x} = - 2 \sum_ {n = 1} ^ {+ \infty} {\frac {n \sin n x}{a ^ {2} + n ^ {2}}}, \quad 0 <   x <   2 \pi .
$$

Ceci peut se réécrire sous la forme 

$$
{\frac {\pi}{2}} \cdot {\frac {\operatorname{sh} a (\pi - x)}{\operatorname{sh} \pi a}} = \sum_ {n = 1} ^ {+ \infty} {\frac {n \sin n x}{a ^ {2} + n ^ {2}}}, \quad 0 <   x <   2 \pi .
$$

De même, 

$$
{\frac {\pi}{e ^ {2 \pi a} - 1}} e ^ {a x} - {\frac {\pi}{e ^ {- 2 \pi a} - 1}} e ^ {- a x} = {\frac {1}{a}} + 2 \sum_ {n = 1} ^ {+ \infty} {\frac {a \cos n x}{a ^ {2} + n ^ {2}}} 0 <   x <   2 \pi ,
$$

ou, de façon équivalente, 

$$
{\frac {\pi}{2}} \cdot {\frac {\operatorname{ch} a (\pi - x)}{\operatorname{sh} \pi a}} - {\frac {1}{2 a}} = \sum_ {n = 1} ^ {+ \infty} {\frac {a \cos n x}{a ^ {2} + n ^ {2}}}  , \quad 0 <   x <   2 \pi .
$$

II.5.18. On prolonge la fonction $f ( x ) = x ^ { 2 } , - \pi \leqslant x \leqslant \pi$ , à R de sorte que f soit 2π-périodique. Une telle fonction vérifie le test de Dirichlet-Jordan (voir II.5.10) pour tout $x \in \mathbb { R }$ et on arrive facilement à 

$$
x ^ {2} = \frac {\pi^ {2}}{3} + 4 \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {\cos n x}{n ^ {2}}, - \pi \leqslant x \leqslant \pi .
$$

On obtient les autres égalités en prenant $x = 0$ et $x = \pi$ 

II.5.19. 

(a) On a 

$$
\begin{array}{l} a _ {2 n - 1} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos (2 n - 1) x d x \\ \qquad = \frac {1}{\pi} \int_ {- \pi} ^ {0} f (x + \pi) \cos (2 n - 1) x d x + \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \cos (2 n - 1) x d x \\ \qquad = - \frac {1}{\pi} \int_ {0} ^ {\pi} f (t) \cos (2 n - 1) t d t + \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \cos (2 n - 1) x d x = 0. \end{array}
$$

De même, $b _ { 2 n - 1 } = 0$ . 

(b) La démonstration est semblable à celle de $\mathrm { ( a ) }$ 

II.5.20. On considère la symétrie du graphe de x cos x $( 0 < x < \pi )$ par rapport à l’origine pour obtenir une fonction $f$ impaire sur $] - \pi , \pi [ \backslash \{ 0 \}$ . La série de Fourier de $f$ se réduit donc à une série de sinus. De plus, puisque $f ( x + \pi ) = f ( x )$ pour $x \in ] - \pi , 0 [$ d’après la question (a) du problème précé- dent, $b _ { 2 n - 1 } = 0$ . Un calcul simple donne $\begin{array} { r } { b _ { 2 n } = \frac { 8 n } { \pi ( 4 n ^ { 2 } - 1 ) } } \end{array}$ . Pour obtenir l’autre formule, on considère la symétrie du graphe de x  sin x $( 0 < x < \pi )$ par rapport à l’axe des ordonnées pour obtenir une fonction g paire sur $] - \pi , \pi [$ La série de Fourier de g se réduit donc à une série de cosinus et, d’après la question (a) du problème précédent, $a _ { 2 n - 1 } = 0$ 

II.5.21. La fonction $\textstyle f ( x ) = \ln \left| 2 \sin { \frac { x } { 2 } } \right| ( x \neq 2 k \pi )$ est 2π-périodique et paire. D’après I.5.1(b), $ { \int _ { 0 } } ^ { \pi / 2 }$ ln sin $\ t d t = - { \frac { \pi } { 2 } }$ ln 2 et $a _ { 0 } = 0$ . De plus, 

$$
\begin{array}{l} a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} \ln \left(2 \sin \frac {x}{2}\right) \cos n x d x \\ \quad = \left. \frac {2}{\pi} \ln \left(2 \sin \frac {x}{2}\right) \frac {\sin n x}{n} \right] _ {0} ^ {\pi} - \frac {1}{n \pi} \int_ {0} ^ {\pi} \frac {\sin n x \cos \frac {x}{2}}{\sin \frac {x}{2}} d x \\ \quad = - \frac {1}{n \pi} \int_ {0} ^ {\pi} \frac {\sin n x \cos \frac {x}{2}}{\sin \frac {x}{2}} d x. \end{array}
$$

Puisque 

$$
\begin{array}{c} \frac {\sin n x \cos \frac {x}{2}}{\sin \frac {x}{2}} = \frac {\sin (n + \frac {1}{2}) x}{2 \sin \frac {x}{2}} + \frac {\sin (n - \frac {1}{2}) x}{2 \sin \frac {x}{2}} \\ = \frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k x + \frac {1}{2} + \sum_ {k = 1} ^ {n - 1} \cos k x, \end{array}
$$

on obtient $\textstyle a _ { n } = - { \frac { 1 } { n } }$ . On peut obtenir l’autre formule par un raisonnement semblable. 

II.5.22. Par périodicité, f est intégrable sur [0 , 2π]. La fonction F définie par $\begin{array} { r } { F ( x ) = \int _ { 0 } ^ { x } \left( f ( t ) - \frac { 1 } { 2 } a _ { 0 } \right) } \end{array}$ dt est donc à variation bornée sur [0 , 2π]. De plus, $F ( 0 ) = F ( 2 \pi ) = 0$ et F est 2π-périodique. D’après le test de Dirichlet-Jordan (voir II.5.10), 

$$
F (x) = \frac {1}{2} A _ {0} + \sum_ {n = 1} ^ {+ \infty} (A _ {n} \cos n x + B _ {n} \sin n x)
$$

où, pour $n \in \mathbb { N } ^ { * }$ , 

$$
A _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} F (x) \cos n x d x = \frac {- 1}{n \pi} \int_ {- \pi} ^ {\pi} \left(f (x) - \frac {1}{2} a _ {0}\right) \sin n x d x = \frac {- b _ {n}}{n}
$$

et 

$$
B _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} F (x) \sin n x d x = \frac {1}{n \pi} \int_ {- \pi} ^ {\pi} \left(f (x) - \frac {1}{2} a _ {0}\right) \cos n x d x = \frac {a _ {n}}{n}.
$$

En conséquence, 

$$
F (x) = \frac {1}{2} A _ {0} + \sum_ {n = 1} ^ {+ \infty} \frac {a _ {n} \sin n x - b _ {n} \cos n x}{n}.
$$

En prenant $x = 0$ , on obtient 

$$
{\frac {1}{2}} A _ {0} = \sum_ {n = 1} ^ {+ \infty} {\frac {b _ {n}}{n}},\tag{\((*)\}
$$

ce qui implique la formule demandée. 

II.5.23. La convergence de la série $\sum _ { n = 1 } ^ { + \infty } { \frac { b _ { n } } { n } }$ se déduit immédiatement de ( ) dans la solution du problème précédent. On remarque aussi que la série $\sum _ { n = 2 } ^ { + \infty } { \frac { \sin n x } { \ln n } }$ converge d’après le test de Dirichlet (voir, par exemple, III.2.13 (vol. II)), mais qu’elle n’est la série de Fourier d’aucune fonction intégrable car la série $\sum _ { n = 2 } ^ { + \infty } { \frac { 1 } { n \ln n } }$ diverge. 

## II.5.24. On a

$$
\int_ {- \pi} ^ {\pi} (f (x) - s _ {n} (x)) ^ {2} d x = \int_ {- \pi} ^ {\pi} f ^ {2} (x) d x - \pi \left(\frac {1}{2} a _ {0} ^ {2} + \sum_ {k = 1} ^ {+ \infty} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right)\right),
$$

car 

$$
\int_ {- \pi} ^ {\pi} f (x) s _ {n} (x) d x = \int_ {- \pi} ^ {\pi} \left(s _ {n} (x)\right) ^ {2} d x = \pi \left(\frac {1}{2} a _ {0} ^ {2} + \sum_ {k = 1} ^ {+ \infty} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right)\right).
$$

Puisque $\begin{array} { r } { \int _ { - \pi } ^ { \pi } \left( f ( x ) - s _ { n } ( x ) \right) ^ { 2 } d x \geqslant 0 } \end{array}$ , la série $\frac { 1 } { 2 } a _ { 0 } ^ { 2 } + \sum _ { k = 1 } ^ { + \infty } \left( a _ { k } ^ { 2 } + b _ { k } ^ { 2 } \right)$ converge et sa somme est inférieure à $\begin{array} { r } { { \frac { 1 } { \pi } } \int _ { - \pi } ^ { \pi } f ^ { 2 } ( x ) d x } \end{array}$ 

II.5.25. La solution du problème précédent implique qu’il existe une constante strictement positive $C$ telle que $\begin{array} { r } { \int _ { - \pi } ^ { \pi } \left( f ( x ) - s _ { n } ( x ) \right) ^ { 2 } d x \leqslant C } \end{array}$ . D’après l’inégalité de Cauchy-Schwarz, pour tout ensemble mesurable $\mathbf { B } \subset [ - \pi , \pi ]$ on a 

$$
\left| \int_ {\mathbf {B}} (f (x) - s _ {n} (x)) d x \right| \leqslant \sqrt {C} \sqrt {m (\mathbf {B})}.\tag{\( \left( *\right) \}
$$

 On peut, sans perte de généralité, supposer que $\mathbf { A } \subset \supset - \pi , \pi [ .$ . Étant donné $\varepsilon > 0$ il existe un ouvert G tel que $] - \pi , \pi [ \supset \textbf { G } \supset \textbf { A }$ et $m ( \mathbf G \backslash \mathbf { A } ) < \varepsilon$ De plus, G est l’union dénombrable d’intervalles ouverts deux à deux disjoints $] a _ { i } , b _ { i } [$ . On a 

$$
\int_ {\mathbf {A}} \left(f (x) - s _ {n} (x)\right) d x = \int_ {\mathbf {G}} \left(f (x) - s _ {n} (x)\right) d x - \int_ {\mathbf {G} \backslash \mathbf {A}} \left(f (x) - s _ {n} (x)\right) d x.
$$

De plus, il existe un entier strictement positif N tel que 

$$
m \left(\mathbf {G} \setminus \bigcup_ {n = 1} ^ {N} ] a _ {n}, b _ {n} [\right) <   \varepsilon .
$$

Si on pose ${ \bf G } _ { N } = \bigcup _ { n = 1 } ^ { N } ] a _ { n } \mathrm { , } b _ { n } [ ,$ on a 

$$
\int_ {\mathbf {G}} \left(f (x) - s _ {n} (x)\right) d x = \int_ {\mathbf {G} _ {N}} \left(f (x) - s _ {n} (x)\right) d x + \int_ {\mathbf {G} \backslash \mathbf {G} _ {N}} \left(f (x) - s _ {n} (x)\right) d x.
$$

On déduit alors de ( ) que 

$$
\left| \int_ {\mathbf {A}} (f (x) - s _ {n} (x)) d x \right| \leqslant \left| \int_ {\mathbf {G} _ {N}} (f (x) - s _ {n} (x)) d x \right| + 2 \sqrt {\varepsilon C}.
$$

On prolonge maintenant f à R par périodicité en posant $f ( x + 2 \pi ) = f ( x )$ et on utilise le résultat de II.5.22 pour prouver que lim $\begin{array} { r } { \int _ { \alpha { i } } ^ { \beta _ { i } } \left( f ( x ) - s _ { n } ( x ) \right) d x = 0 } \end{array}$ n + pour tout $] \alpha _ { i } , \beta _ { i } [ \textrm { \subset } [ 0 , 2 \pi ]$ . On obtient alors, par périodicité du prolongement de $f , \operatorname* { l i m } _ { n  + \infty } \int _ { a _ { i } } ^ { b _ { i } } ( f ( x ) - s _ { n } ( x ) ) d x = 0$ pour tout $] a _ { i } , b _ { i } [ \subset [ - \pi , \pi ]$ . Donc, $\begin{array} { r } { \underset { n  + \infty } { \operatorname* { l i m } } \int _ { \mathbf { G } _ { N } } ( f ( x ) - s _ { n } ( x ) ) d x = 0 } \end{array}$ et le résultat cherché s’en déduit. 

II.5.26. D’après II.3.25, étant donné $\varepsilon > 0$ il existe une fonction simple $\varphi$ telle que 

$$
\int_ {- \pi} ^ {\pi} (g (x) - \varphi (x)) ^ {2} d x <   \varepsilon .
$$

D’après le résultat du problème précédent, 

$$
\lim _ {n \to + \infty} \int_ {- \pi} ^ {\pi} \varphi (x) \left(f (x) - s _ {n} (x)\right) d x = 0.
$$

Donc, 

$$
\begin{array}{r l} \int_ {- \pi} ^ {\pi} g (x) \left(f (x) - s _ {n} (x)\right) d x & = \int_ {- \pi} ^ {\pi} \left(g (x) - \varphi (x)\right) \left(f (x) - s _ {n} (x)\right) d x \\ & \quad + \int_ {- \pi} ^ {\pi} \varphi (x) \left(f (x) - s _ {n} (x)\right) d x \\ & <   \sqrt {\varepsilon} \left(\int_ {- \pi} ^ {\pi} \left(f (x) - s _ {n} (x)\right) ^ {2} d x\right) ^ {1 / 2} \\ & \quad + \int_ {- \pi} ^ {\pi} \varphi (x) \left(f (x) - s _ {n} (x)\right) d x. \end{array}
$$

$\mathrm { L a }$ solution de II.5.25 implique l’existence d’une constante C telle que $\begin{array} { r } { \int _ { - \pi } ^ { \pi } \left( f ( x ) - s _ { n } ( x ) \right) ^ { 2 } d x \leqslant C } \end{array}$ , ce qui conduit au résultat désiré. 

## II.5.27. D’après le résultat du problème précédent,

$$
\begin{array}{c} \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) g (x) d x = \lim _ {n \to + \infty} \frac {1}{\pi} \int_ {- \pi} ^ {\pi} s _ {n} (x) g (x) d x \\ = \lim _ {n \to + \infty} \left(\frac {1}{2} a _ {0} \alpha_ {0} + \sum_ {k = 1} ^ {n} (a _ {k} \alpha_ {k} + b _ {k} \beta_ {k})\right). \end{array}
$$

On notera ici que si $f = g _ { ; }$ , on obtient alors l’égalité dite de Parseval : 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} f ^ {2} (x) d x = \frac {1}{2} a _ {0} ^ {2} + \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right).
$$

II.5.28. Le résultat se déduit immédiatement de II.5.12 et de l’identité prouvée au problème précédent. 

II.5.29. Le résultat de II.5.25 implique 

$$
\int_ {\mathbf {A}} f (x) d x = \int_ {\mathbf {A}} g (x) d x
$$

pour tout ensemble mesurable $\mathbf { A } \subset [ - \pi , \pi ]$ Il sufit alors de faire appel à II.3.7. 

II.5.30. 

(a) D’après II.5.18, 

$$
{\frac {2}{9}} \pi^ {4} + 1 6 \sum_ {n = 1} ^ {+ \infty} {\frac {1}{n ^ {4}}} = {\frac {1}{\pi}} \int_ {- \pi} ^ {\pi} x ^ {4} d x = {\frac {2}{5}} \pi^ {4}.
$$

Donc, $\sum _ { n = 1 } ^ { + \infty } { \frac { 1 } { n ^ { 4 } } } = { \frac { \pi ^ { 4 } } { 9 0 } }$ . De plus, d’après II.5.17, 

$$
{\frac {\pi}{2}} \cdot {\frac {\operatorname{ch} a (\pi - x)}{\operatorname{sh} \pi a}} = {\frac {1}{2 a}} + \sum_ {n = 1} ^ {+ \infty} {\frac {a \cos n x}{a ^ {2} + n ^ {2}}} \quad (0 <   x <   2 \pi)
$$

et 

$$
{\frac {\pi}{2}} \cdot {\frac {\operatorname{sh} a (\pi - x)}{\operatorname{sh} \pi a}} = \sum_ {n = 1} ^ {+ \infty} {\frac {n \sin n x}{a ^ {2} + n ^ {2}}} (0 <   x <   2 \pi).
$$

En conséquence, 

$$
\begin{array}{r} \frac {1}{2 a ^ {2}} + \sum_ {n = 1} ^ {+ \infty} \frac {a ^ {2}}{(a ^ {2} + n ^ {2}) ^ {2}} = \frac {\pi}{4 \mathrm{sh} ^ {2} \pi a} \int_ {0} ^ {2 \pi} \mathrm{ch} ^ {2} a (\pi - x) d x \\ = \frac {\pi \mathrm{ch} a \pi}{4 a \mathrm{sh} a \pi} + \frac {\pi^ {2}}{4 \mathrm{sh} ^ {2} a \pi} \end{array}
$$

et 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {n ^ {2}}{(a ^ {2} + n ^ {2}) ^ {2}} = \frac {\pi \operatorname{ch} a \pi}{4 a \operatorname{sh} a \pi} - \frac {\pi^ {2}}{4 \operatorname{sh} ^ {2} a \pi}.
$$

(b) Puisque 

$$
\cos^ {3} x = \frac {3 \cos x}{4} + \frac {\cos 3 x}{4},
$$

on obtient 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \cos^ {6} x d x = \frac {9}{1 6} + \frac {1}{1 6} = \frac {5}{8}.
$$

De même, 

$$
\cos^ {4} x = \frac {3}{8} + \frac {\cos 2 x}{2} + \frac {\cos 4 x}{8}
$$

et 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \cos^ {8} x d x = \frac {9}{3 2} + \frac {1}{4} + \frac {1}{6 4} = \frac {3 5}{6 4}.
$$

II.5.31. D’après l’inégalité de Cauchy-Schwarz et l’égalité de Parseval (II.5.27), 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {\left| a _ {n} \right|}{n} \leqslant \left(\sum_ {n = 1} ^ {+ \infty} a _ {n} ^ {2}\right) ^ {1 / 2} \left(\sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}}\right) ^ {1 / 2} <   + \infty .
$$

II.5.32. Une intégration par parties donne 

$$
a _ {m} = - \frac {1}{m} b _ {m} ^ {\prime} \quad \mathrm{et} \quad b _ {m} = \frac {1}{m} a _ {m} ^ {\prime} \qquad (m \in \mathbb {N} ^ {*}),
$$

où $a _ { m } ^ { \prime }$ et $b _ { m } ^ { \prime }$ sont les coeficients de Fourier de $f ^ { \prime } .$ . De plus, puisque $f ^ { \prime }$ est continue sur $[ - \pi , \pi ] , f ^ { \prime } \in L ^ { 2 } [ - \pi , \pi ]$ Donc, d’après le résultat de II.5.27, la série $\sum _ { n = 1 } ^ { + \infty } \left( ( a _ { n } ^ { \prime } ) ^ { 2 } + ( b _ { n } ^ { \prime } ) ^ { 2 } \right)$ converge. L’inégalité de Cauchy-Schwarz implique alors 

$$
\begin{array}{l} \max _ {x \in \mathbb {R}} | f (x) - s _ {n} (x) | = \max _ {x \in \mathbb {R}} \left| \sum_ {m = n + 1} ^ {+ \infty} a _ {m} \cos m x + b _ {m} \sin m x \right| \\ \leqslant \sum_ {m = n + 1} ^ {+ \infty} \frac {| a _ {m} ^ {\prime} | + | b _ {m} ^ {\prime} |}{m} \\ \leqslant \left(\sum_ {m = n + 1} ^ {+ \infty} \frac {1}{m ^ {2}}\right) ^ {\frac {1}{2}} \left(\sum_ {m = n + 1} ^ {+ \infty} 2 \left(| a _ {m} ^ {\prime} | ^ {2} + | b _ {m} ^ {\prime} | ^ {2}\right)\right) ^ {\frac {1}{2}} \\ = \left(\sum_ {m = n + 1} ^ {+ \infty} \frac {1}{m ^ {2}}\right) ^ {\frac {1}{2}} o (1) \leqslant \frac {1}{\sqrt {n}} o (1). \end{array}
$$

II.5.33. Si $\begin{array} { r } { f ( x ) \sim \frac { a _ { 0 } } { 2 } + \displaystyle \sum _ { n = 1 } ^ { + \infty } ( a _ { n } \cos n x + b _ { n } \sin n x ) } \end{array}$ , alors 

$$
f (x + h) - f (x - h) \sim 2 \sum_ {n = 1} ^ {+ \infty} \sin n h (b _ {n} \cos n x - a _ {n} \sin n x).\tag{\((*)\}
$$

D’après l’égalité de Parseval (voir II.5.27), 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} (f (x + h) - f (x - h)) ^ {2} d x = 4 \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} n h.
$$

Par hypothèse, 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} (f (x + h) - f (x - h)) ^ {2} d x \leqslant 2 L ^ {2} (2 h) ^ {2 \alpha}.
$$

On obtient, en prenant $\textstyle h = { \frac { \pi } { 2 ^ { k + 1 } } }$ , 

$$
\sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} \frac {n \pi}{2 ^ {k + 1}} \leqslant \frac {1}{2} L ^ {2} \left(\frac {\pi}{2 ^ {k}}\right) ^ {2 \alpha}.
$$

Donc, 

$$
\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} \frac {n \pi}{2 ^ {k + 1}} \leqslant \frac {1}{2} L ^ {2} \left(\frac {\pi}{2 ^ {k}}\right) ^ {2 \alpha}.
$$

Puisque sin $\begin{array} { r } { \lfloor ^ { 2 } \frac { n \pi } { 2 ^ { k + 1 } } \geqslant \frac { 1 } { 2 } } \end{array}$ pour $n = 2 ^ { k - 1 } + 1 , \cdot \cdot \cdot , 2 ^ { k }$ , on a 

$$
\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leqslant L ^ {2} \left(\frac {\pi}{2 ^ {k}}\right) ^ {2 \alpha}.
$$

D’après l’inégalité de Cauchy-Schwarz (voir I.2.12 (vol. I)), 

$$
\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}} \leqslant \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right)\right) ^ {1 / 2} \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} 1\right) ^ {1 / 2}
$$

$$
\leqslant L \left(\frac {\pi}{2 ^ {k}}\right) ^ {\alpha} 2 ^ {\frac {k - 1}{2}} <   L \left(\frac {\pi}{2 ^ {k}}\right) ^ {\alpha} 2 ^ {\frac {k}{2}}.
$$

Finalement, on obtient 

$$
\sum_ {n = 2} ^ {+ \infty} \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}} = \sum_ {k = 1} ^ {+ \infty} \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}}\right) \leqslant L \sum_ {k = 1} ^ {+ \infty} \left(\frac {\pi}{2 ^ {k}}\right) ^ {\alpha} 2 ^ {\frac {k}{2}}.
$$

II.5.34. La solution du problème précédent implique 

$$
\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leqslant L ^ {2} \left(\frac {\pi}{2 ^ {k}}\right) ^ {2 \alpha}.
$$

On peut supposer que $0 < \beta < 2$ On a alors, d’après l’inégalité de Hölder (voir I.6.27), 

$$
\begin{array}{l} \sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) ^ {\frac {\beta}{2}} \leqslant \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right)\right) ^ {\frac {\beta}{2}} \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} 1\right) ^ {1 - \frac {\beta}{2}} \\ \leqslant L ^ {\beta} \left(\frac {\pi}{2 ^ {k}}\right) ^ {\alpha \beta} 2 ^ {(k - 1) \left(1 - \frac {\beta}{2}\right)} \\ = \frac {L ^ {\beta} \pi^ {\alpha \beta}}{2 ^ {1 - \frac {\beta}{2}}} 2 ^ {k \left(1 - \frac {\beta}{2} - \alpha \beta\right)}. \end{array}
$$

Donc, 

$$
\sum_ {n = 2} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) ^ {\frac {\beta}{2}} = \sum_ {k = 1} ^ {+ \infty} \left(\sum_ {n = 2 ^ {k - 1} + 1} ^ {2 ^ {k}} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) ^ {\frac {\beta}{2}}\right)
$$

$$
\leqslant \sum_ {k = 1} ^ {+ \infty} \frac {L ^ {\beta} \pi^ {\alpha \beta}}{2 ^ {1 - \frac {\beta}{2}}} 2 ^ {k (1 - \frac {\beta}{2} - \alpha \beta)}
$$

et le résultat cherché suit. 

II.5.35. On a 

$$
\begin{array}{l} \sum_ {i = 1} ^ {2 N} \left(f \left(x + \frac {i \pi}{N}\right) - f \left(x + \frac {(i - 1) \pi}{N}\right)\right) ^ {2} \\ \leqslant L \left(\frac {\pi}{N}\right) ^ {\alpha} \sum_ {i = 1} ^ {2 N} \left| f \left(x + \frac {i \pi}{N}\right) - f \left(x + \frac {(i - 1) \pi}{N}\right) \right| \leqslant L \left(\frac {\pi}{N}\right) ^ {\alpha} V, \end{array}
$$

où V est la variation totale de f sur $[ 0 , 2 \pi ]$ . D’après ( ) dans la solution du problème II.5.33 et d’après l’égalité de Parseval (voir II.5.27), 

$$
2 N \int_ {0} ^ {2 \pi} \left(f \left(x + \frac {i \pi}{N}\right) - f \left(x + \frac {(i - 1) \pi}{N}\right)\right) ^ {2} d x = 8 N \pi \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} {\frac {n \pi}{2 N}}
$$

pour $i = 1 , 2 , \dots , 2 N$ . Donc, 

$$
\sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} {\frac {n \pi}{2 N}} \leqslant \frac {L}{4 N} \left(\frac {\pi}{N}\right) ^ {\alpha} V.
$$

En prenant $N = 2 ^ { k }$ , on obtient 

$$
\sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} {\frac {n \pi}{2 ^ {k + 1}}} \leqslant \frac {L}{2 ^ {k + 2}} \left(\frac {\pi}{2 ^ {k}}\right) ^ {\alpha} V.
$$

Il sufit alors de procéder comme dans la solution du problème II.5.33. 

II.5.36. L’exemple suivant est dû à Fejér. Soit $G _ { n }$ l’ensemble des $2 n$ nombres 

$$
\frac {1}{2 n - 1}, \frac {1}{2 n - 3}, \ldots , \frac {1}{3}, 1, - 1, - \frac {1}{3}, \ldots , - \frac {1}{2 n - 1}.
$$

On prend une suite strictement croissante d’entiers strictement positifs $\left\{ \lambda _ { n } \right\}$ et on considère les ensembles $G _ { \lambda _ { 1 } } , G _ { \lambda _ { 2 } } , . . .$ On multiplie chaque nombre de l’ensemble $G _ { \lambda _ { n } }$ par $n ^ { - 2 }$ pour obtenir la suite 

$$
\frac {1}{1 ^ {2} (2 \lambda_ {1} - 1)}, \dots , - \frac {1}{1 ^ {2} (2 \lambda_ {1} - 1)}, \frac {1}{2 ^ {2} (2 \lambda_ {2} - 1)}, \dots , - \frac {1}{2 ^ {2} (2 \lambda_ {2} - 1)}, \dots ,
$$

que l’on notera $\alpha _ { 1 } , \alpha _ { 2 } , \ldots .$ . Notre but est de prouver que 

$$
\sum_ {n = 1} ^ {\infty} \alpha_ {n} \cos n x
$$

est la série de Fourier d’une fonction continue. On regroupe les termes de cette série de la façon suivante : 

$$
\sum_ {n = 1} ^ {2 \lambda_ {1}} \alpha_ {n} \cos n x + \sum_ {n = 2 \lambda_ {1} + 1} ^ {2 \lambda_ {1} + 2 \lambda_ {2}} \alpha_ {n} \cos n x + \sum_ {n = 2 \lambda_ {1} + 2 \lambda_ {2} + 1} ^ {2 \lambda_ {1} + 2 \lambda_ {2} + 2 \lambda_ {3}} \alpha_ {n} \cos n x + \dots
$$

On peut écrire cette dernière série sous la forme 

$$
\sum_ {n = 1} ^ {2 \lambda_ {1}} \alpha_ {n} \cos n x + \sum_ {n = 2} ^ {+ \infty} \frac {\varphi (\lambda_ {n} , 2 \lambda_ {1} + 2 \lambda_ {2} + \cdots + 2 \lambda_ {n - 1} , x)}{n ^ {2}},
$$

où 

$$
\begin{array}{r l} & {\varphi (n, r, x) = \frac {\cos (r + 1) x}{2 n - 1} + \frac {\cos (r + 2) x}{2 n - 3} + \dots + \frac {\cos (r + n) x}{1}} \\ & {- \frac {\cos (r + n + 1) x}{1} - \frac {\cos (r + n + 2) x}{3} - \dots - \frac {\cos (r + 2 n) x}{2 n - 1}.} \end{array}
$$

On prouve maintenant qu’il existe une constante M (indépendante de n, r et x) telle que $| \varphi ( n , r , x ) | \leqslant M$ . En efet, 

$$
\begin{array}{c} \varphi (n, r, x) = \sum_ {k = 1} ^ {n} \frac {\cos (r + n - k + 1) x}{2 k - 1} - \sum_ {k = 1} ^ {n} \frac {\cos (r + n + k) x}{2 k - 1} \\ = 2 \sin \left(r + n + \frac {1}{2}\right) x \sum_ {k = 1} ^ {n} \frac {\sin \left(k + \frac {1}{2}\right) x}{2 k - 1}. \end{array}
$$

Puisque $\begin{array} { r } { \sum _ { k = 1 } ^ { + \infty } \frac { \sin ( 2 k - 1 ) \frac { x } { 2 } } { 2 k - 1 } = \frac { \pi } { 4 } } \end{array}$ pour $x \in ] 0 , 2 \pi [$ (voir II.5.12), la suite des sommes partielles de cette série est bornée. Il s’ensuit que les sommes de termes regroupés, 

$$
\sum_ {n = 1} ^ {2 \lambda_ {1}} \alpha_ {n} \cos n x + \sum_ {n = 2} ^ {+ \infty} \frac {\varphi (\lambda_ {n} , 2 \lambda_ {1} + 2 \lambda_ {2} + \cdots + 2 \lambda_ {n - 1} , x)}{n ^ {2}},\tag{1}
$$

convergent absolument et uniformément sur R vers une fonction f continue sur R. On vérifie aussi facilement que 

$$
f (x) \sim \sum_ {n = 1} ^ {+ \infty} \alpha_ {n} \cos n x.
$$

On montre enfin que l’on peut choisir la suite $\left\{ \lambda _ { n } \right\}$ de sorte que la série précé- dente diverge en 0, autrement dit, de sorte que $S _ { n } = \alpha _ { 1 } + \alpha _ { 2 } + \cdot \cdot \cdot + \alpha _ { n }$ diverge vers l’infini. Puisque 

$$
S _ {2 \lambda_ {1} + 2 \lambda_ {2} + \dots + 2 \lambda_ {n - 1} + \lambda_ {n}} = \frac {1}{n ^ {2}} \left(\frac {1}{2 \lambda_ {1} - 1} + \frac {1}{2 \lambda_ {1} - 3} + \dots + \frac {1}{3} + 1\right)
$$

se comporte comme $\frac { \ln \lambda _ { n } } { 2 n ^ { 2 } }$ lorsque n tend vers + (les deux divergent ou convergent vers la même limite), il sufit de prendre, par exemple, $\lambda _ { n } = n ^ { n ^ { 2 } }$ et la série de Fourier de f ne converge pas vers f en $x = 2 k \pi , k \in \mathbb { Z } . \mathrm { O n }$ remarquera ici que si on remplace x par n!x dans la série groupée (1), la sé- rie de Fourier correspondante diverge alors en tout point $\begin{array} { r } { x = \frac { k \pi } { m } , k \in \mathbb { Z } } \end{array}$ et $m \in \mathbb { N } ^ { * }$ . La série de Fourier diverge donc sur un ensemble dense. En efet, si $\begin{array} { r } { x = \frac { k \pi } { m } } \end{array}$ pour n assez grand, la partie du n-ième groupe dont les coeficients sont positifs a pour valeur 

$$
\frac {1}{n ^ {2}} \left(\frac {1}{2 \lambda_ {1} - 1} + \frac {1}{2 \lambda_ {1} - 3} + \dots + \frac {1}{3} + 1\right)
$$

et, en prenant $\lambda _ { n }$ comme ci-dessus, on voit que la série ne peut pas converger en ces points. 

II.5.37. Par la formule donnée en II.5.8 

$$
s _ {n} (x) = \frac {1}{\pi} \int_ {0} ^ {\pi} (f (x + t) + f (x - t)) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {1}{2} t} d t,
$$

on obtient 

$$
\begin{array}{l} | s _ {n} (x) | \leqslant \frac {2 M}{\pi} \int_ {0} ^ {\pi} \frac {| \sin \left(n + \frac {1}{2}\right) t |}{2 \sin \frac {1}{2} t} d t <   M \int_ {0} ^ {\pi} \frac {| \sin \left(n + \frac {1}{2}\right) t |}{t} t \\ = M \int_ {0} ^ {\left(n + \frac {1}{2}\right) \pi} \frac {| \sin u |}{u} d u <   M \int_ {0} ^ {1} d u + M \int_ {1} ^ {\left(n + \frac {1}{2}\right) \pi} \frac {d u}{u} \\ = M \left(1 + \ln \left(n + \frac {1}{2}\right) \pi\right). \end{array}
$$

On peut remarquer que la majoration est uniforme sur R. 

II.5.38. On a 

$$
\begin{array}{l} L _ {n} = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \left| \frac {\sin \left(n + \frac {1}{2}\right) x}{\sin \frac {x}{2}} \right| d x = \frac {1}{\pi} \int_ {0} ^ {\pi} \left| \frac {\sin \left(n + \frac {1}{2}\right) x}{\sin \frac {x}{2}} \right| d x \\ = \frac {2}{\pi} \int_ {0} ^ {\pi / 2} \left| \frac {\sin \left(n + \frac {1}{2}\right) 2 t}{\sin t} \right| d t > \frac {2}{\pi} \int_ {0} ^ {\pi / 2} \frac {\left| \sin \left(n + \frac {1}{2}\right) 2 t \right|}{t} d t \\ = \frac {2}{\pi} \int_ {0} ^ {(2 n + 1) \pi / 2} \frac {| \sin u |}{u} d u > \frac {2}{\pi} \sum_ {k = 0} ^ {n - 1} \int_ {k \pi} ^ {(k + 1) \pi} \frac {| \sin u |}{u} d u \\ = \frac {2}{\pi} \sum_ {k = 0} ^ {n - 1} \int_ {0} ^ {\pi} \frac {\sin u}{u + k \pi} d u > \frac {2}{\pi} \sum_ {k = 0} ^ {n - 1} \frac {1}{(k + 1) \pi} \int_ {0} ^ {\pi} \sin u d u \\ = \frac {4}{\pi^ {2}} \sum_ {k = 0} ^ {n - 1} \frac {1}{k + 1}. \end{array}
$$

On sait (voir, par exemple, II.1.41 (vol. I)) que la suite 

$$
b _ {n} = \sum_ {k = 0} ^ {n - 1} \frac {1}{k + 1} - \ln n
$$

décroît vers la constante d’Euler $\gamma = 0 , 5 7 7 2 . .$ . et $\begin{array} { r } { L _ { n } > \frac { 4 } { \pi ^ { 2 } } \ln n + \frac { 4 } { \pi ^ { 2 } } \gamma } \end{array}$ . Pour prouver l’inégalité inverse, on observe d’abord que 

$$
\left| \frac {\sin \left(n + \frac {1}{2}\right) t}{\sin \frac {t}{2}} - \frac {\sin n t}{\tan \frac {t}{2}} \right| \leqslant 1.
$$

Donc, 

$$
\begin{array}{l} L _ {n} \leqslant 1 + \frac {1}{\pi} \int_ {0} ^ {\pi} \left| \frac {\sin n t}{\tan \frac {t}{2}} \right| d t = 1 + \frac {2}{\pi} \int_ {0} ^ {\pi / 2} \left| \frac {\sin 2 n t}{\tan t} \right| d t \\ <   1 + \frac {2}{\pi} \int_ {0} ^ {\pi / 2} \frac {| \sin 2 n t |}{t} d t = 1 + \frac {2}{\pi} \int_ {0} ^ {n \pi} \frac {| \sin u |}{u} d u \\ = 1 + \frac {2}{\pi} \sum_ {k = 1} ^ {n} \int_ {(k - 1) \pi} ^ {k \pi} \frac {| \sin u |}{u} d u = 1 + \frac {2}{\pi} \sum_ {k = 1} ^ {n} \int_ {0} ^ {\pi} \frac {\sin t}{t + (k - 1) \pi} d t \\ <   1 + \frac {2}{\pi} \int_ {0} ^ {\pi} \frac {\sin t}{t} d t + \frac {4}{\pi^ {2}} \sum_ {k = 2} ^ {n} \frac {1}{k - 1} <   C + \frac {4}{\pi^ {2}} \ln n + \frac {4}{\pi^ {2}} \gamma . \end{array}
$$

On remarquera ici que le résultat du problème précédent est une conséquence immédiate du résultat présent. 

II.5.39. On sait, par la solution de II.5.8, que 

$$
s _ {n} (x) - f (x) = \frac {1}{\pi} \int_ {0} ^ {\pi} (f (x + t) + f (x - t) - 2 f (x)) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} d t.
$$

Il sufit donc de prouver que 

$$
I _ {n} = \int_ {0} ^ {\pi} \left| (f (x + t) + f (x - t) - 2 f (x)) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \right| d t = o (\ln n).
$$

Puisque f est uniformément continue, étant donné $\varepsilon > 0$ il existe $0 < \eta < 1$ tel que $| f ( x + t ) + f ( x - t ) - 2 f ( x ) | < \varepsilon$ pour $| t | < \eta$ . Pour $\textstyle n + { \frac { 1 } { 2 } } > { \frac { 1 } { \eta } }$ , on a 

$$
I _ {n} = \int_ {0} ^ {\left(n + \frac {1}{2}\right) ^ {- 1}} \Phi (t) d t + \int_ {\left(n + \frac {1}{2}\right) ^ {- 1}} ^ {\eta} \Phi (t) d t + \int_ {\eta} ^ {\pi} \Phi (t) d t,
$$

où Φ(t) est l’intégrande de $I _ { n }$ . Donc, 

$$
\begin{array}{l} \int_ {0} ^ {\left(n + \frac {1}{2}\right) ^ {- 1}} \Phi (t) d t = \int_ {0} ^ {\left(n + \frac {1}{2}\right) ^ {- 1}} \frac {\sin \left(n + \frac {1}{2}\right) t}{\left(n + \frac {1}{2}\right) t} \cdot \frac {\left(n + \frac {1}{2}\right) t}{\sin \frac {t}{2}} \\ \qquad \times | f (x + t) + f (x - t) - 2 f (x) | d t \\ \qquad \leqslant \left(n + \frac {1}{2}\right) \frac {\pi}{2} \int_ {0} ^ {\left(n + \frac {1}{2}\right) ^ {- 1}} | f (x + t) + f (x - t) - 2 f (x) | d t <   \frac {\pi}{2} \varepsilon , \end{array}
$$

$$
\int_ {\left(n + \frac {1}{2}\right) ^ {- 1}} ^ {\eta} \Phi (t) d t <   \frac {\pi}{2} \varepsilon \int_ {\left(n + \frac {1}{2}\right) ^ {- 1}} ^ {\eta} \frac {d t}{t} <   \frac {\pi}{2} \varepsilon \ln \left(n + \frac {1}{2}\right)
$$

et 

$$
\int_ {\eta} ^ {\pi} \Phi (t) d t <   \frac {\pi}{2} \frac {1}{\eta} \int_ {\eta} ^ {\pi} | f (x + t) + f (x - t) - 2 f (x) | d t.
$$

II.5.40. On a 

$$
\begin{array}{l} \sigma_ {n} (x) = \frac {s _ {0} (x) + s _ {1} (x) + \cdots + s _ {n - 1} (x)}{n} \\ \qquad = \frac {1}{2 n \pi} \int_ {0} ^ {\pi} \frac {\sin \frac {1}{2} t + \cdots + \sin \left(n - \frac {1}{2}\right) t}{\sin \frac {1}{2} t} \left(f (x + t) + f (x - t)\right) d t \\ \qquad = \frac {1}{2 n \pi} \int_ {0} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \left(f (x + t) + f (x - t)\right) d t. \end{array}
$$

II.5.41. Si on substitue $f ( x ) \equiv 1$ dans la formule obtenue au problème pré- cédent, on obtient 

$$
1 = \frac {1}{2 n \pi} \int_ {0} ^ {\pi} 2 \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} d t.
$$

La première proposition découle donc du fait que le noyau de $F e j \acute { e } r \ : \frac { \sin ^ { 2 } \frac { 1 } { 2 } n t } { \sin ^ { 2 } \frac { 1 } { 2 } t }$ est positif. Si on a $\sigma _ { n } ( x ) = M$ pour un n et un $x ,$ alors 

$$
{\frac {1}{n \pi}} \int_ {- \pi} ^ {\pi} {\frac {\sin^ {2} {\frac {1}{2}} n t}{\sin^ {2} {\frac {1}{2}} t}} \left(M - f (x + t)\right) d t = 0
$$

et l’intégrande est positif. La seconde proposition se déduit donc de II.3.6. 

II.5.42. On vérifie facilement que si $S _ { n } ~ = ~ c _ { 0 } + c _ { 1 } + \cdot \cdot \cdot + c _ { n - 1 }$ et si $\begin{array} { r } { \sigma _ { n } = \frac { S _ { 1 } + S _ { 2 } + \cdots + S _ { n } } { n } } \end{array}$ , alors 

$$
S _ {n} - \sigma_ {n} = \frac {c _ {1} + 2 c _ {2} + \cdots + (n - 1) c _ {n - 1}}{n}.
$$

Donc, 

$$
s _ {n} (x) = \sigma_ {n + 1} (x) + \frac {\sum_ {k = 1} ^ {n} k (a _ {k} \cos k x + b _ {k} \sin k x)}{n + 1},\tag{\( \left( *\right) \}
$$

où $s _ { n } ( x )$ et $\sigma _ { n } ( x )$ sont respectivement les sommes partielles et les moyennes de Cesàro de la série de Fourier de $f .$ . Donc, par hypothèse, 

$$
\left| s _ {n} (x) - \sigma_ {n + 1} (x) \right| \leqslant A + B
$$

et la première proposition se déduit du problème précédent. La seconde proposition est alors une conséquence immédiate de la formule (voir II.5.12) 

$$
{\frac {\pi - x}{2}} = \sum_ {n = 1} ^ {+ \infty} {\frac {\sin n x}{n}} \qquad (0 <   x <   2 \pi).
$$

On notera ici, d’après II.5.4, que si $f$ est à variation bornée sur $[ - \pi , \pi ]$ , les sommes partielles de la série de Fourier de $f$ sont alors uniformément bornées. 

II.5.43. On peut supposer que $0 < x < \pi$ . On pose $\textstyle m = \left[ { \frac { \pi } { x } } \right]$ et on écrit 

$$
\sum_ {k = 1} ^ {n} c _ {k} \sin k x = \sum_ {k = 1} ^ {m} c _ {k} \sin k x + \sum_ {k = m + 1} ^ {n} c _ {k} \sin k x,
$$

une somme vide étant considérée comme nulle. On a alors 

$$
0 \leqslant \sum_ {k = 1} ^ {m} c _ {k} \sin k x \leqslant \sum_ {k = 1} ^ {m} \frac {A}{k} \sin k x \leqslant \sum_ {k = 1} ^ {m} \frac {A}{k} k x = m A x \leqslant A \pi .
$$

Pour majorer la seconde somme, on utilise la formule de sommation par parties suivant $\cdot \mathrm { e } ^ { ( 3 ) }$ : 

$$
\sum_ {k = m + 1} ^ {n} c _ {k} \sin k x = \sum_ {k = m + 1} ^ {n - 1} (c _ {k} - c _ {k + 1}) (S _ {k} (x) - S _ {m} (x)) + c _ {n} (S _ {n} (x) - S _ {m} (x)),
$$

où 

$$
S _ {k} (x) = \sum_ {j = 1} ^ {k} \sin j x = \frac {\sin \frac {n \pi}{2} \sin \frac {(n + 1) x}{2}}{\sin \frac {x}{2}}.
$$

On note que 

$$
\begin{array}{c} | S _ {k} (x) - S _ {m} (x) | = \left| \frac {\sin \frac {k x}{2} \sin \frac {(k + 1) x}{2} - \sin \frac {m x}{2} \sin \frac {(m + 1) x}{2}}{\sin \frac {x}{2}} \right| \\ = \left| \frac {\cos \frac {(2 k + 1) x}{4} - \cos \frac {(2 m + 1) x}{4}}{2 \sin \frac {x}{2}} \right| \leqslant \frac {1}{\left| \sin \frac {x}{2} \right|}. \end{array}
$$

Donc, 

$$
\begin{array}{c} \left| \sum_ {k = m + 1} ^ {n} c _ {k} \sin k x \right| \leqslant \sum_ {k = m + 1} ^ {n} (c _ {k} - c _ {k + 1}) \frac {1}{\sin \frac {x}{2}} + c _ {n} \frac {1}{\sin \frac {x}{2}} \\ = \frac {c _ {m + 1}}{\sin \frac {x}{2}} \leqslant \frac {A}{(m + 1) \sin \frac {x}{2}} <   A. \end{array}
$$

II.5.44. On déduit de II.5.41 que $| \sigma _ { n } ( x ) | \leqslant M$ pour tout n et tout x. De plus, d’après l’égalité ( ) dans la solution de II.5.42, 

$$
\sigma_ {n + 1} (x) = \sum_ {k = 1} ^ {n} \left(1 - \frac {k}{n + 1}\right) b _ {k} \sin k x.
$$

En prenant $\begin{array} { r } { x = \frac { \pi } { 4 m } } \end{array}$ , on obtient 

$$
M \geqslant \sigma_ {2 m + 1} \left(\frac {\pi}{4 m}\right) = \sum_ {k = 1} ^ {2 m} \left(1 - \frac {k}{2 m + 1}\right) b _ {k} \frac {k}{2 m} \geqslant \frac {1}{2} \sum_ {k = 1} ^ {m} b _ {k} \frac {k}{2 m}.
$$

Donc, 

$$
\sum_ {k = 1} ^ {m} k b _ {k} \leqslant 4 m M.
$$

Ceci combiné à l’égalité ( ) de la solution de II.5.42 donne $| s _ { n } ( x ) | \leqslant 5 M$ 

II.5.45. On sait, d’après II.5.41, que $| \sigma _ { n } ( x ) | \leqslant M$ . Donc, puisque $a _ { n } \geqslant 0$ 

$$
M \geqslant \sigma_ {2 n + 1} (0) = \frac {1}{2 n + 1} \sum_ {k = 0} ^ {2 n} s _ {k} (0) \geqslant \frac {1}{2 n + 1} \sum_ {k = n} ^ {2 n} s _ {k} (0)
$$

$$
\geqslant \frac {n + 1}{2 n + 1} s _ {n} (0) \geqslant \frac {1}{2} s _ {n} (0).
$$

II.5.46. On a 

$$
f (x) = \sum_ {n = 1} ^ {+ \infty} \frac {n ^ {3}}{n ^ {4} + 1} \sin n x = \sum_ {n = 1} ^ {+ \infty} \frac {\sin n x}{n} - \sum_ {n = 1} ^ {+ \infty} \frac {\sin n x}{n (n ^ {4} + 1)}.
$$

Donc (voir II.5.12), 

$$
f (x) = \frac {\pi - x}{2} + g (x)
$$

et 

$$
g ^ {(4)} (x) = - f (x).
$$

II.5.47. Puisque 

$$
1 = \frac {1}{2 \pi n} \int_ {0} ^ {\pi} 2 \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} d t
$$

(voir II.5.41), on a 

$$
\sigma_ {n} (x) - s = \frac {1}{2 \pi n} \int_ {0} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \left(f (x + t) + f (x - t) - 2 s\right) d t
$$

pour tout réel s. On choisit alors $\begin{array} { r } { s = \frac { f ( x ^ { - } ) + f ( x ^ { + } ) } { 2 } } \end{array}$ . Pour prouver que la suite $\{ \sigma _ { n } ( x ) \}$ converge vers s, on pose $\varphi ( t ) = f ( x + t ) + f ( x - t ) - 2 s$ et on remarque qu’il sufit de montrer que 

$$
\lim _ {n \to + \infty} \frac {1}{n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t = 0
$$

pour un certain $0 < \delta < \pi$ car 

$$
\left| \frac {1}{n} \int_ {\delta} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t \right| \leqslant \frac {1}{n} \int_ {\delta} ^ {\pi} \frac {| \varphi (t) |}{\sin^ {2} \frac {1}{2} t} d t.
$$

Par hypothèse, étant donné $\varepsilon > 0$ , il existe $0 < \eta < \delta$ tel que $| \varphi ( t ) | < \varepsilon$ pour $| t | < \eta$ . On a alors 

$$
\begin{array}{r l} & {\frac {1}{n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t \leqslant \frac {\pi^ {2}}{n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{t ^ {2}} | \varphi (t) | d t} \\ & {\quad \leqslant \frac {\pi^ {2}}{n} \int_ {0} ^ {\eta} \frac {\sin^ {2} \frac {1}{2} n t}{t ^ {2}} \varepsilon d t + \frac {\pi^ {2}}{n} \int_ {\eta} ^ {\delta} \frac {1}{t ^ {2}} | \varphi (t) | d t} \\ & {\quad = \frac {\pi^ {2} \varepsilon}{n} \int_ {0} ^ {\eta} \frac {\sin^ {2} \frac {1}{2} n t}{t ^ {2}} d t + \frac {\pi^ {2}}{n} \int_ {\eta} ^ {\delta} \frac {| \varphi (t) |}{t ^ {2}} d t.} \end{array}
$$

De plus, d’après I.5.55, 

$$
\begin{array}{r} \frac {\pi^ {2} \varepsilon}{n} \int_ {0} ^ {\eta} \frac {\sin^ {2} \frac {1}{2} n t}{t ^ {2}} d t = \frac {\pi^ {2} \varepsilon}{2} \int_ {0} ^ {\frac {1}{2} n \eta} \frac {\sin^ {2} u}{u ^ {2}} d u \\ <   \frac {\pi^ {2} \varepsilon}{2} \int_ {0} ^ {+ \infty} \frac {\sin^ {2} u}{u ^ {2}} d u = \frac {\pi^ {3} \varepsilon}{4}. \end{array}
$$

II.5.48. On note que si x est un point de Lebesgue de f (voir II.4.22 pour la définition), alors 

$$
\Phi (t) = \int_ {0} ^ {t} | f (x + u) + f (x - u) - 2 f (x) | d u = o (t).
$$

On pose $\varphi ( t ) = f ( x + t ) + f ( x - t ) - 2 f ( x )$ . Comme dans la solution du problème précédent, 

$$
\sigma_ {n} (x) - f (x) = \frac {1}{2 \pi n} \int_ {0} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t
$$

et il sufit de prouver que 

$$
\lim _ {n \to + \infty} \frac {1}{2 \pi n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t = 0.
$$

pour un certain $0 < \delta < \pi$ . Soit $\varepsilon > 0$ , il existe $0 < \eta < \delta$ tel que $\Phi ( t ) < \varepsilon t$ pour $t < \eta$ . On prend alors n tel que $\textstyle { \sqrt [ { 4 } ] { n } } > { \frac { 1 } { \eta } }$ et on écrit 

$$
\begin{array}{r l} & {\frac {1}{2 \pi n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t = \frac {1}{2 \pi n} \int_ {0} ^ {\frac {1}{n}} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t} \\ & {\qquad + \frac {1}{2 \pi n} \int_ {\frac {1}{n}} ^ {\eta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t + \frac {1}{2 \pi n} \int_ {\eta} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \varphi (t) d t} \\ & {\qquad = I _ {1} + I _ {2} + I _ {3}.} \end{array}
$$

On a 

$$
| I _ {1} | \leqslant \frac {1}{2 \pi n} \int_ {0} ^ {\frac {1}{n}} \frac {\frac {n ^ {2} t ^ {2}}{4}}{\frac {t ^ {2}}{\pi^ {2}}} | \varphi (t) | d t = \frac {n \pi}{8} \int_ {0} ^ {\frac {1}{n}} | \varphi (t) | d t <   \frac {\pi}{8} \varepsilon .
$$

Une intégration par parties donne 

$$
\left| I _ {2} \right| \leqslant \frac {\pi}{2 n} \int_ {\frac {1}{n}} ^ {\eta} \frac {| \varphi (t) |}{t ^ {2}} d t = \frac {\pi}{2 n} \left(\frac {\Phi (\eta)}{\eta^ {2}} - n ^ {2} \Phi \left(\frac {1}{n}\right) + 2 \int_ {\frac {1}{n}} ^ {\eta} \frac {\Phi (t)}{t ^ {3}} d t\right)
$$

$$
<   \frac {\pi}{2 n} \left(\frac {\varepsilon}{\eta} + 2 \varepsilon \int_ {\frac {1}{n}} ^ {\eta} \frac {d t}{t ^ {2}}\right) = \frac {\pi}{2 n} \left(\frac {\varepsilon}{\eta} + 2 \varepsilon n - \frac {2 \varepsilon}{\eta}\right) <   \pi \varepsilon
$$

Enfin, 

$$
| I _ {3} | \leqslant \frac {\pi}{2 n \eta^ {2}} \int_ {\eta} ^ {\delta} | \varphi (t) | d t \leqslant \frac {\pi C}{2 n \eta^ {2}} \leqslant \frac {\pi C}{2 \sqrt {n}}
$$

où $\begin{array} { r } { C = \int _ { 0 } ^ { \pi } \left| \varphi ( t ) \right| d t . } \end{array}$ 

On remarque ici que, suivant le résultat de II.4.24, $\{ \sigma _ { n } ( x ) \}$ converge vers $f ( x )$ presque partout sur R. 

II.5.49. On commence par prouver que si f est périodique de période $2 \pi$ sur R, $f \in L ^ { p } [ - \pi , \pi ] , 1 \leqslant p < + \infty$ et $f _ { t } ( x ) = f ( x - t )$ , alors 

$$
\lim _ {t \to 0} \| f _ {t} - f \| _ {p} = 0,
$$

ce qui signifie que la translation est continue pour la norme $L ^ { p }$ . On suppose que $| t | < \pi$ . On note aussi que $\textstyle \int _ { - 2 \pi } ^ { 2 \pi } | f ( x ) | ^ { \bar { p } } d x < + \infty$ . D’après II.3.30, étant donné $\varepsilon > 0$ , il existe une fonction g, continue sur $[ - 2 \pi , 2 \pi ]$ , telle que $\begin{array} { r } { \int _ { - 2 \pi } ^ { 2 \pi } | f ( x ) - g ( x ) | ^ { p } d x < \varepsilon . \mathrm { D } ^ { \prime } \mathrm { o } \mathrm { i } } \end{array}$ 

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} | f (x - t) - f (x) | ^ {p} d x \\ \leqslant \int_ {- \pi} ^ {\pi} | f (x - t) - g (x - t) | ^ {p} d x + \int_ {- \pi} ^ {\pi} | g (x - t) - g (x) | ^ {p} d x \\ \quad + \int_ {- \pi} ^ {\pi} | g (x) - f (x) | ^ {p} d x \\ \leqslant \int_ {- \pi - t} ^ {\pi - t} | g (x) - f (x) | ^ {p} d x + \int_ {- \pi} ^ {\pi} | g (x - t) - g (x) | ^ {p} d x + \varepsilon \\ \leqslant 2 \varepsilon + \int_ {- \pi} ^ {\pi} | g (x - t) - g (x) | ^ {p} d x. \end{array}
$$

Donc, la fonction g étant uniformément continue sur $[ - 2 \pi , 2 \pi ]$ , il existe $\delta > 0$ tel que $| g ( x - t ) - g ( x ) | ^ { p } ~ < ~ \frac { \varepsilon } { 2 \pi }$ pour $| t | < \delta$ et $x \in [ - \pi , \pi ]$ d’où $\begin{array} { r } { \int _ { - \pi } ^ { \pi } | f ( x - t ) - f ( x ) | ^ { p } d x \leqslant 3 \varepsilon } \end{array}$ ce qui démontre la proposition énoncée plus haut. 

On suppose maintenant que $f$ est 2π-périodique sur R, $f \in L ^ { 2 } \left[ - \pi , \pi \right]$ et que $g$ est la fonction définie précédemment. En utilisant alors successivement l’inégalité de Cauchy-Schwarz, la formule de changement de variable (II.4.13) et la périodicité de $f _ { i }$ , on obtient 

$$
\begin{array}{l} | g (x _ {1}) - g (x _ {2}) | \leqslant \| f \| _ {2} \left(\int_ {- \pi} ^ {\pi} | f (x _ {1} + t) - f (x _ {2} + t) | ^ {2} d t\right) ^ {\frac {1}{2}} \\ = \| f \| _ {2} \left(\int_ {- \pi + x _ {1}} ^ {\pi + x _ {1}} | f (s) - f (s - (x _ {1} - x _ {2})) | ^ {2} d s\right) ^ {\frac {1}{2}} \\ = \| f \| _ {2} \left(\int_ {- \pi} ^ {\pi} | f (s) - f (s - (x _ {1} - x _ {2})) | ^ {2} d s\right) ^ {\frac {1}{2}} \\ = \| f \| _ {2} \| f _ {x _ {1} - x _ {2}} - f \| _ {2}. \end{array}
$$

Le résultat découle alors de la continuité de $f _ { t }$ pour la norme $L ^ { 2 }$ 

II.5.50. On a 

$$
\sigma_ {n} (x) - f (x) = \frac {1}{2 \pi n} \int_ {0} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} \left(f (x + t) + f (x - t) - 2 f (x)\right) d t.
$$

Puisque $f$ est continue sur $\mathbb { R } ,$ étant donné $\varepsilon > 0$ , il existe $\delta > 0$ tel que $| f ( x ) - f ( t ) | < \varepsilon$ dès que $| t - x | < \delta$ . Donc, 

$$
| \sigma_ {n} (x) - f (x) | \leqslant \frac {\varepsilon}{\pi n} \int_ {0} ^ {\delta} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} d t + \frac {2 M}{\pi n} \int_ {\delta} ^ {\pi} \frac {\sin^ {2} \frac {1}{2} n t}{\sin^ {2} \frac {1}{2} t} d t
$$

où $M = \operatorname* { s u p } { \big \{ } | f ( x ) | : x \in \mathbb { R } { \big \} }$ . On sait que (voir II.5.41) 

$$
{\frac {1}{\pi n}} \int_ {0} ^ {\pi} {\frac {\sin^ {2} {\frac {1}{2}} n t}{\sin^ {2} {\frac {1}{2}} t}} d t = 1.
$$

Donc, si $\begin{array} { r } { n > \frac { 1 } { \delta ^ { 4 } } } \end{array}$ , alors 

$$
| \sigma_ {n} (x) - f (x) | \leqslant \varepsilon + \frac {\pi}{n \delta^ {2}} 2 M \pi <   \varepsilon + \frac {2 \pi^ {2} M}{\sqrt {n}}.
$$

II.5.51. On sait, par le résultat du problème précédent, que la suite $\{ \sigma _ { n } ( x ) \}$ converge vers $f ( x )$ uniformément sur R. Donc, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que $| g _ { n } ( x ) | = | f ( x ) - \sigma _ { n } ( x ) | < \varepsilon$ pour tout x et tout $n \geqslant n _ { 0 }$ . Dans ce qui suit, $S _ { n } ( g ( x ) )$ représente la n-ième somme partielle de la série de Fourier d’une fonction intégrable $g .$ . On remarque d’abord que 

$$
S _ {p} (\sigma_ {n} (x)) = S _ {q} (\sigma_ {n} (x)) = \sigma_ {n} (x) \quad \mathrm{si} \quad p, q > n \geqslant n _ {0}.
$$

Donc, 

$$
\begin{array}{c} | S _ {p} (f (x)) - S _ {q} (f (x)) | \leqslant | S _ {p} (\sigma_ {n} (x)) - S _ {q} (\sigma_ {n} (x)) | + | S _ {p} (g _ {n} (x)) | + | S _ {q} (g _ {n} (x)) | \\ = | S _ {p} (g _ {n} (x)) | + | S _ {q} (g _ {n} (x)) |  . \end{array}
$$

On note maintenant que les coeficients de Fourier de $g _ { n }$ sont positifs. De plus, on peut écrire $g _ { n }$ comme la somme d’une fonction paire et d’une fonction impaire, soit 

$$
g _ {n} (x) = \frac {g _ {n} (x) + g _ {n} (- x)}{2} + \frac {g _ {n} (x) - g _ {n} (- x)}{2}.
$$

Chacun des termes est borné (minoré par $- \varepsilon$ et majoré par $\varepsilon )$ et leur série de Fourier est respectivement égale à la partie en cosinus et $\textup { \ r { a } }$ la partie en sinus de la série de Fourier de $g _ { n }$ . Les résultats de II.5.44 et de la solution de II.5.45 impliquent 

$$
\left| S _ {p} (f (x)) - S _ {q} (f (x)) \right| \leqslant \left| S _ {p} \left(g _ {n} (x)\right) \right| + \left| S _ {q} \left(g _ {n} (x)\right) \right| \leqslant 1 0 \varepsilon + 4 \varepsilon .
$$

II.5.52. Le théorème de Fejér-Lebesgue (voir II.5.48) implique lim $\sigma _ { n } ( x ) = f ( x ) \mathrm { p . p . }$ . La première proposition sera donc prouvée si n + on montre que $\operatorname* { l i m } _ { n  + \infty } ( s _ { n } ( x ) - \sigma _ { n } ( x ) ) = 0$ pour tout x. $\mathrm { D } '$ après l’égalité ( ) dans la solution de II.5.42, 

$$
| s _ {n} (x) - \sigma_ {n + 1} (x) | = \frac {\left| \sum_ {k = 1} ^ {n} k (a _ {k} \cos k x + b _ {k} \sin k x) \right|}{n + 1} \leqslant \frac {\sum_ {k = 1} ^ {n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}}}{n + 1}.
$$

De plus, suivant le résultat de II.5.50, l’autre proposition suit. 

II.5.53. On démarre avec la formule suivante démontrée dans la solution de II.5.33 : 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} (f (x + h) - f (x - h)) ^ {2} d x = 4 \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} n h
$$

et on obtient 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \left(f \left(x + \frac {k \pi}{r}\right) - f \left(x + \frac {(k - 1) \pi}{r}\right)\right) ^ {2} d x = 4 \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} \frac {n \pi}{2 r}.
$$

Donc, 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \sum_ {k = 1} ^ {2 r} \left(f \left(x + \frac {k \pi}{r}\right) - f \left(x + \frac {(k - 1) \pi}{r}\right)\right) ^ {2} d x = 8 r \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} \frac {n \pi}{2 r}.
$$

Puisque 

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \sum_ {k = 1} ^ {2 r} \left(f \left(x + \frac {k \pi}{r}\right) - f \left(x + \frac {(k - 1) \pi}{r}\right)\right) ^ {2} d x \leqslant 2 \omega \left(\frac {\pi}{r}\right) V (f; 0, 2 \pi)
$$

où $\omega ( h ) = \operatorname* { s u p } \left\{ | f ( x + h ) - f ( x ) | : x \in \mathbb { R } \right\}$ , on voit que 

$$
\lim _ {r \to + \infty} r \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \sin^ {2} {\frac {n \pi}{2 r}} = 0\tag{1}
$$

si $f$ est continue. On montre maintenant que (1) implique la continuité de $f .$ En efet, si $x _ { 0 }$ est un point où $f$ est discontinue, alors $\left| f ( x _ { 0 } ^ { + } ) - f ( x _ { 0 } ^ { - } ) \right| = d > 0$ ce qui implique qu’au moins un des termes de la somme 

$$
\sum_ {k = 1} ^ {2 r} \left(f \left(x + \frac {k \pi}{r}\right) - f \left(x + \frac {(k - 1) \pi}{r}\right)\right) ^ {2}
$$

apporte une contribution au moins égale à $\frac { d ^ { 2 } } { 4 }$ Ceci contredit (1). On a donc prouvé que $f$ est continue si et seulement si la condition (1) est vérifiée. Notre but est de montrer que la condition (1) est équivalente à 

$$
\lim _ {n \to + \infty} \frac {1}{n} \sum_ {k = 1} ^ {n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} = 0.\tag{2}
$$

On pose 

$$
P _ {n} = n \sum_ {k = 1} ^ {+ \infty} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \sin^ {2} \frac {k \pi}{2 n} \quad \text { et } \quad T _ {n} = \frac {1}{n} \sum_ {k = 1} ^ {n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}}.
$$

Si lim $P _ { n } = 0$ , alors n + 

$$
P _ {n} \geqslant n \sum_ {k = 1} ^ {n} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \sin^ {2} {\frac {k \pi}{2 n}} \geqslant \frac {1}{n} \sum_ {k = 1} ^ {n} k ^ {2} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \geqslant T _ {n} ^ {2},
$$

la dernière inégalité se déduisant de l’inégalité de Cauchy-Schwarz (voir, par exemple, I.2.12 (vol. I)). Ceci prouve que lim $T _ { n } = 0$ . Réciproquement, si n + lim $T _ { n } = 0$ , on a alors n + 

$$
\begin{array}{l} P _ {n} = n \sum_ {k = 1} ^ {N n} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \sin^ {2} \frac {k \pi}{2 n} + n \sum_ {k = N n + 1} ^ {+ \infty} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \sin^ {2} \frac {k \pi}{2 n} \\ \leqslant n \sum_ {k = 1} ^ {N n} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \frac {k ^ {2} \pi^ {2}}{4 n ^ {2}} + n \sum_ {k = N n + 1} ^ {+ \infty} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) \\ \leqslant \frac {\pi^ {2}}{4 n} \sum_ {k = 1} ^ {N n} k ^ {2} \left(a _ {k} ^ {2} + b _ {k} ^ {2}\right) + n C \sum_ {k = N n + 1} ^ {+ \infty} \frac {1}{k ^ {2}} \end{array}
$$

car, d’après le résultat de II.5.4, les coeficients $a _ { n }$ et $b _ { n }$ sont des $O \left( n ^ { - 1 } \right)$ . De plus, puisque 

$$
\sum_ {k = N n + 1} ^ {+ \infty} \frac {1}{k ^ {2}} <   \frac {1}{N n},
$$

étant donné $\varepsilon > 0$ , il existe N tel que 

$$
n C \sum_ {k = N n + 1} ^ {+ \infty} \frac {1}{k ^ {2}} <   \varepsilon .
$$

Donc, 

$$
P _ {n} \leqslant \frac {\pi^ {2}}{4 n} \sum_ {k = 1} ^ {N n} k ^ {2} (a _ {k} ^ {2} + b _ {k} ^ {2}) + \varepsilon \leqslant \frac {\sqrt {C} \pi^ {2}}{4 n} \sum_ {k = 1} ^ {N n} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} + \varepsilon .
$$

II.5.54. On va prouver que les hypothèses du théorème de Fatou (voir II.5.52) sont vérifiées. On a 

$$
n _ {k} \leqslant \frac {1}{q} n _ {k + 1} \leqslant \dots \leqslant \frac {1}{q ^ {m - k}} n _ {m}.
$$

De plus, d’après II.5.2, on sait que $\operatorname * { l i m } _ { n  + \infty } \sqrt { a _ { k } ^ { 2 } + b _ { k } ^ { 2 } } = 0$ Donc, étant donné $\varepsilon > 0$ , il existe $n ^ { * }$ tel que $\sqrt { a _ { k } ^ { 2 } + b _ { k } ^ { 2 } } < \varepsilon$ pour $n > n ^ { * }$ . Si $n ^ { * } \leqslant n _ { m } \leqslant N < n _ { m + 1 }$ alors 

$$
\frac {1}{N} \sum_ {k = 1} ^ {N} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} = \frac {1}{N} \sum_ {k = 1} ^ {n ^ {*}} k \sqrt {a _ {k} ^ {2} + b _ {k} ^ {2}} + \frac {1}{N} \sum_ {k = j} ^ {m} n _ {k} \sqrt {a _ {n _ {k}} ^ {2} + b _ {n _ {k}} ^ {2}}
$$

où $n _ { j - 1 } \leqslant n ^ { * } < n _ { j }$ . Puisque le premier terme tend vers 0 lorsque N tend vers + , il sufit de prouver que le second terme tend aussi vers 0 lorsque N tend vers $+ \infty$ . Pour cela, on observe que 

$$
\frac {1}{N} \sum_ {k = j} ^ {m} n _ {k} \sqrt {a _ {n _ {k}} ^ {2} + b _ {n _ {k}} ^ {2}} \leqslant \frac {\varepsilon}{n _ {m}} \sum_ {k = j} ^ {m} q ^ {k - m} n _ {m} <   \varepsilon \sum_ {l = 0} ^ {+ \infty} q ^ {- l} = \varepsilon \frac {q}{q - 1}.
$$

II.5.55. Soit g une fonction de $L ^ { q } \left[ - \pi , \pi \right]$ où $\begin{array} { r } { \frac { 1 } { p } + \frac { 1 } { q } = 1 } \end{array}$ . On a alors 

$$
\int_ {- \pi} ^ {\pi} (\sigma_ {n} (x) - f (x)) g (x) d x
$$

$$
= \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \left(\int_ {- \pi} ^ {\pi} (f (x - t) - f (x)) g (x) \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t\right) d x
$$

et on obtient, avec le théorème de Fubini et l’inégalité de Hölder, 

$$
\left| \int_ {- \pi} ^ {\pi} (\sigma_ {n} (x) - f (x)) g (x) d x \right|
$$

$$
\leqslant \int_ {- \pi} ^ {\pi} \left| \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} (f (x - t) - f (x)) g (x) d x \right| \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t
$$

$$
\leqslant \| g \| _ {q} \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \| f _ {t} - f \| _ {p} \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t,
$$

où $f _ { t } ( x ) = f ( x - t )$ est la translation de $f$ par $- t .$ . Puisque l’inégalité 

$$
\left| \int_ {- \pi} ^ {\pi} (\sigma_ {n} (x) - f (x)) g (x) d x \right| \leqslant \| g \| _ {q} \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \| f _ {t} - f \| _ {p} \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t
$$

est vérifiée pour tout $g \in L ^ { q } \left[ - \pi , \pi \right]$ et 

$$
\| \sigma_ {n} - f \| _ {p} = \sup _ {\| g \| _ {q} = 1} \left| \int_ {- \pi} ^ {\pi} (\sigma_ {n} (x) - f (x)) g (x) d x \right|,
$$

on obtient 

$$
\| \sigma_ {n} - f \| _ {p} \leqslant \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \| f _ {t} - f \| _ {p} \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t.
$$

On a alors, pour $0 < \delta < \pi$ 

$$
\begin{array}{l} \| \sigma_ {n} - f \| _ {p} \leqslant \frac {1}{2 \pi} \int_ {- \delta} ^ {\delta} \| f _ {t} - f \| _ {p} \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t + \frac {1}{2 \pi} \int_ {\delta \leqslant | t | \leqslant \pi} \| f _ {t} - f \| _ {p} \frac {\sin^ {2} \frac {n t}{2}}{n \sin^ {2} \frac {t}{2}} d t \\ \leqslant \sup _ {| t | <   \delta} \| f _ {t} - f \| _ {p} + 2 \| f \| _ {p} \frac {1}{n \sin^ {2} \frac {\delta}{2}} \end{array}
$$

et le résultat cherché se déduit du fait que la translation $f _ { t }$ est continue pour la norme $L ^ { p }$ (voir la solution de II.5.49). 

II.5.56. On montre d’abord que la condition $\operatorname* { l i m } _ { n \to + \infty } n b _ { n } = 0$ est sufisante pour la convergence uniforme de $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx sur $[ 0 , 2 \pi ]$ Puisque $\left\{ b _ { n } \right\}$ est une suite décroissante convergente vers 0, d’après le test de Dirichlet pour la convergence uniforme (voir, par exemple, III.2.13 (vol. II)), la série est uniformément convergente sur $[ \delta , 2 \pi - \delta ]$ pour $0 < \delta < \pi$ . Il sufit donc de prouver que la série est uniformément convergente sur $[ 0 , \textstyle { \frac { \pi } { 4 } } ]$ . La formule de sommation par parties (transformation d’Abel) implique 

$$
\sum_ {k = n} ^ {m} b _ {k} \sin k x = \sum_ {k = n} ^ {m - 1} (b _ {k} - b _ {k + 1}) D _ {k} (x) - b _ {n} D _ {n - 1} (x) + b _ {m} D _ {m} (x),
$$

où $D _ { k } ( x ) = \sin x + \sin 2 x + \cdot \cdot \cdot + \sin$ kx. En posant alors 

$$
r _ {n} (x) = \sum_ {k = n} ^ {+ \infty} b _ {k} \sin k x,
$$

on obtient 

$$
\left| r _ {n} (x) \right| \leqslant \sum_ {k = n} ^ {+ \infty} \left(b _ {k} - b _ {k + 1}\right) \left| D _ {k} (x) \right| + b _ {n} \left| D _ {n - 1} (x) \right|.\tag{1}
$$

Soit $\varepsilon > 0$ . Il existe $n _ { 0 } \in \mathbb { N } ^ { * }$ tel que $0 \leqslant n b _ { n } < \varepsilon$ pour tout $n \geqslant n _ { 0 }$ . On a $r _ { n } ( 0 ) = 0$ et, si $x \in ] 0 , { \frac { \pi } { 4 } } ]$ , il existe alors N tel que $\begin{array} { r } { \frac { 1 } { N } < x \leqslant \frac { 1 } { N - 1 } } \end{array}$ . Si $n \geqslant n _ { 0 }$ il y a alors deux cas possibles : soit $n \geqslant N$ , soit $n < N$ . Dans le premier cas, avec (1) et l’inégalité $\begin{array} { r } { | D _ { k } ( x ) | \leqslant \frac { \pi } { x } } \end{array}$ , on obtient 

$$
\left| r _ {n} (x) \right| \leqslant b _ {n} \frac {\pi}{x} + b _ {n} \frac {\pi}{x} <   2 \pi N b _ {n} \leqslant 2 \pi n b _ {n} <   2 \pi \varepsilon
$$

et, dans le second cas, 

$$
\begin{array}{l} | r _ {n} (x) | \leqslant \left| \sum_ {k = n} ^ {N - 1} b _ {k} \sin k x \right| + \left| \sum_ {k = N} ^ {+ \infty} b _ {k} \sin k x \right| \\ \leqslant \sum_ {k = n} ^ {N - 1} k b _ {k} x + 2 \pi \varepsilon \leqslant \frac {N - n}{N - 1} \varepsilon + 2 \pi \varepsilon \leqslant (2 \pi + 1) \varepsilon . \end{array}
$$

Ceci montre que $r _ { n } ( x )$ converge uniformément vers 0 sur $\left[ 0 , { \frac { \pi } { 4 } } \right]$ . 

Pour prouver que la condition est nécessaire, on suppose que la série $\sum _ { n = 1 } ^ { \infty } b _ { n }$ sin nx converge uniformément sur [0 , 2π]. D’après le critère de convergence uniforme de Cauchy, étant donné $\varepsilon > 0$ , il existe $n _ { 0 }$ tel que 

$$
\left| \sum_ {k = n + 1} ^ {2 n} b _ {k} \sin k x \right| <   \varepsilon
$$

pour tout $n \ \geqslant \ n _ { 0 }$ et tout $x \ \in \ [ 0 , 2 \pi ]$ . En prenant $\begin{array} { l } { x \ = \ { \frac { \pi } { 4 n } } } \end{array}$ on obtient $\begin{array} { r } { \frac { \pi } { 4 n } \leqslant k x \leqslant \frac { \pi } { 2 } } \end{array}$ pour $k = n + 1 , \ldots , 2 n$ , d’où 

$$
\varepsilon > \frac {1}{\sqrt {2}} \sum_ {k = n + 1} ^ {2 n} b _ {k} \geqslant \frac {1}{\sqrt {2}} n b _ {2 n},
$$

ce qui donne $2 n b _ { 2 n } < 2 { \sqrt { 2 } } \varepsilon$ . Il s’ensuit alors que $\operatorname* { l i m } _ { n \to + \infty } n b _ { n } = 0$ 

II.5.57. Le problème précédent implique que la série $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx converge uniformément vers une fonction continue si lim nb<sub>n</sub> = 0. On suppose mainten + nant que $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est la série de Fourier d’une fonction continue f. D’après le résultat de II.5.50, la suite $\{ \sigma _ { n } ( x ) \}$ des moyennes de Cesàro de $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx converge uniformément vers f. Donc $\begin{array} { r } { f ( 0 ) = 0 \operatorname { e t } \sigma _ { n } \left( { \frac { \pi } { n } } \right) } \end{array}$ converge vers 0 lorsque n tend vers $+ \infty$ . Puisque sin $\textstyle x > { \frac { 2 x } { \pi } }$ pour $\begin{array} { r } { 0 < x < \frac { \pi } { 2 } } \end{array}$ , on voit que 

$$
\begin{array}{l} \sigma_ {n} \left(\frac {\pi}{n}\right) \geqslant \frac {1}{n} \sum_ {k = 1} ^ {\left[ \frac {n}{2} \right]} (n - k) b _ {k} \sin \frac {k \pi}{n} \\ \quad \geqslant \frac {1}{n} \sum_ {k = 1} ^ {\left[ \frac {n}{2} \right]} 2 k b _ {k} \left(1 - \frac {k}{n}\right) \geqslant \frac {1}{n} \sum_ {k = 1} ^ {\left[ \frac {n}{2} \right]} 2 k b _ {k} \left(1 - \frac {\left[ \frac {n}{2} \right]}{n}\right) \\ \quad \geqslant \frac {1}{n} \sum_ {k = 1} ^ {\left[ \frac {n}{2} \right]} k b _ {k} \geqslant \frac {1}{n}   b _ {\left[ \frac {n}{2} \right]} \frac {\left[ \frac {n}{2} \right] \left(\left[ \frac {n}{2} \right] + 1\right)}{2}, \end{array}
$$

ce qui implique que $\left[ { \frac { n } { 2 } } \right] b _ { \left[ { \frac { n } { 2 } } \right] }$ tend vers 0 lorsque n tend vers $+ \infty$ 

II.5.58. Si $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est la série de Fourier d’une fonction bornée, la suite $\{ \sigma _ { n } ( x ) \}$ des moyennes de Cesàro de $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est alors bornée (voir II.5.41). En particulier, $\textstyle \left\{ \sigma _ { n } \left( { \frac { \pi } { n } } \right) \right\}$ est bornée et on peut prouver, comme )  *dans la solution du problème précèdent, que $n b _ { n } = O ( 1 )$ . Supposons maintenant que $n b _ { n } = O ( 1 )$ autrement dit, qu’il existe $C > 0$ tel que $n b _ { n } \leqslant C$ pour tout $n \in \mathbb { N } ^ { * }$ . Notre but est de prouver qu’il existe une constante M telle que 

$$
\left| s _ {n} (x) \right| = \left| \sum_ {k = 1} ^ {n} b _ {k} \sin k x \right| \leqslant M
$$

pour tout x et tout n. On peut supposer, sans perte de généralité, que $0 < x < \pi$ . Pour $\begin{array} { r } { \frac { \pi } { N + 1 } < x \leqslant \frac { \pi } { N } } \end{array}$ , on a alors 

$$
| s _ {n} (x) | = \sum_ {k = 1} ^ {N} b _ {k} \sin k x + \left| \sum_ {k = N + 1} ^ {n} b _ {k} \sin k x \right|
$$

(une somme vide étant comptée comme nulle) et 

$$
\sum_ {k = 1} ^ {N} b _ {k} \sin k x \leqslant x \sum_ {k = 1} ^ {N} k b _ {k} \leqslant \pi C.
$$

De plus, une sommation par parties donne 

$$
\begin{array}{c} \left| \sum_ {k = N + 1} ^ {n} b _ {k} \sin k x \right| \\ = \left| \sum_ {k = N + 1} ^ {n - 1} (b _ {k} - b _ {k + 1}) (D _ {k} (x) - D _ {N} (x)) + b _ {n} (D _ {n} (x) - D _ {N} (x)) \right|, \end{array}
$$

où 

$$
| D _ {k} (x) | = \left| \sum_ {j = 1} ^ {k} b _ {k} \sin j x \right| \leqslant \frac {1}{\sin \frac {x}{2}} \leqslant \frac {\pi}{x} <   N + 1.
$$

Donc, 

$$
\left| \sum_ {k = N + 1} ^ {n} b _ {k} \sin k x \right| \leqslant 2 (N + 1) b _ {N + 1} \leqslant 2 C.
$$

 Nous sommes donc arrivés à l’objectif annoncé. Il s’ensuit que la limite simple de $s _ { n } ( x )$ est une fonction bornée (que l’on note $f )$ et on peut utiliser le théorème de convergence dominée de Lebesgue (voir II.3, th. 3) pour prouver que $\sum _ { n = 1 } ^ { + \infty } b _ { n }$ sin nx est la série de Fourier de $f .$ 

II.5.59. D’après le test de convergence de Dirichlet, $\frac { a _ { 0 } } { 2 } + \sum _ { n = 1 } ^ { + \infty } a _ { n }$ cos nx converge simplement vers une fonction que l’on notera $f ( x )$ pour $x \neq$ 2kπ $( k \in \mathbb { Z } )$ . Montrons maintenant que f est positive. On pose 

$$
s _ {n} (x) = \frac {a _ {0}}{2} + \sum_ {k = 1} ^ {n} a _ {k} \cos k x.
$$

On a alors, avec la transformation d’Abel, 

$$
s _ {n} (x) = \sum_ {k = 0} ^ {n - 1} (a _ {k} - a _ {k + 1}) K _ {k} (x) + a _ {n} K _ {n} (x) = \sum_ {k = 0} ^ {n - 1} \Delta a _ {k} K _ {k} (x) + a _ {n} K _ {n} (x),
$$

où 

$$
K _ {n} (x) = \frac {1}{2} + \cos x + \cos 2 x + \dots + \cos n x = \frac {\sin \left(n + \frac {1}{2}\right) x}{2 \sin \frac {x}{2}}.
$$

De nouveau, avec la transformation $\mathrm { d } \ ' \mathrm { A }$ bel, 

$$
s _ {n} (x) = \sum_ {k = 0} ^ {n - 2} (\Delta a _ {k} - \Delta a _ {k + 1}) \sum_ {j = 0} ^ {k} K _ {j} (x) + \Delta a _ {n - 1} \sum_ {j = 0} ^ {n - 1} K _ {j} (x) + a _ {n} K _ {n} (x).
$$

Puisque 

$$
\sum_ {j = 0} ^ {k} K _ {j} (x) = \frac {\sin^ {2} \frac {(k + 1) x}{2}}{2 \sin^ {2} \frac {x}{2}}
$$

et, par hypothèse, $\Delta a _ { k } - \Delta a _ { k + 1 } = a _ { k } - 2 a _ { k + 1 } + a _ { k + 2 } \geqslant 0$ , on voit que 

$$
f (x) = \lim _ {n \rightarrow + \infty} s _ {n} (x) = \sum_ {k = 0} ^ {+ \infty} (\Delta a _ {k} - \Delta a _ {k + 1}) \sum_ {j = 0} ^ {k} K _ {j} (x) \geqslant 0.
$$

On sait que la série $\frac { a _ { 0 } } { 2 } + \sum _ { n = 1 } ^ { + \infty } a _ { n }$ cos nx converge uniformément sur $[ \varepsilon , \pi ]$ . Donc, 

$$
\begin{array}{c} \int_ {\varepsilon} ^ {\pi} f (x) d x = \frac {a _ {0}}{2} (\pi - \varepsilon) + \sum_ {n = 1} ^ {+ \infty} a _ {n} \int_ {\varepsilon} ^ {\pi} \cos n x d x \\ = \frac {a _ {0}}{2} (\pi - \varepsilon) + \sum_ {n = 1} ^ {+ \infty} a _ {n} \frac {\sin n \varepsilon}{n}. \end{array}
$$

D’après la solution de II.5.57, cette dernière série converge uniformément sur $[ 0 , \pi ]$ et on obtient donc, en faisant tendre ε vers 0, 

$$
\int_ {0} ^ {\pi} f (x) d x = \lim _ {\varepsilon \to 0} \int_ {\varepsilon} ^ {\pi} f (x) d x = \frac {a _ {0}}{2} \pi .
$$

Puisque f est paire, on voit que 

$$
a _ {0} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) d x.
$$

De même, 

$$
\begin{array}{c} \int_ {\varepsilon} ^ {\pi} f (x) \cos k x d x = \frac {a _ {0}}{2} \int_ {\varepsilon} ^ {\pi} \cos k x d x + \sum_ {n = 1} ^ {k - 1} a _ {n} \int_ {\varepsilon} ^ {\pi} \cos k x \cos n x d x \\ + a _ {k} \int_ {\varepsilon} ^ {\pi} \cos^ {2} k x d x + \sum_ {n = k + 1} ^ {+ \infty} a _ {n} \int_ {\varepsilon} ^ {\pi} \cos k x \cos n x d x \end{array}
$$

et, en faisant tendre ε vers 0, on obtient 

$$
\begin{array}{r l} & {\underset {\varepsilon \to 0} {\lim} \int_ {\varepsilon} ^ {\pi} f (x) \cos k x d x = a _ {k} \frac {\pi}{2} + \underset {\varepsilon \to 0} {\lim} \sum_ {n = k + 1} ^ {+ \infty} a _ {n} \int_ {\varepsilon} ^ {\pi} \cos k x \cos n x d x} \\ & {\qquad = a _ {k} \frac {\pi}{2} + \underset {\varepsilon \to 0} {\lim} \sum_ {n = k + 1} ^ {+ \infty} a _ {n} \left(\frac {\sin (k + n) \varepsilon}{2 (k + n)} + \frac {\sin (k - n) \varepsilon}{2 (k - n)}\right)} \\ & {\qquad = a _ {k} \frac {\pi}{2},} \end{array}
$$

la dernière égalité pouvant s’obtenir comme précédemment. 



[1] T. M. Apostol. Mathematical Analysis. Addison-Wesley Publishing Company, Reading, Mass., 1974. 





[2] N. K. Bari. A treatise on trigonometric series. Vols I, II. Pergamon Press, Oxford, Macmillan, New York, 1964. 





[3] P. Biler, A. Witkowski. Problems in Mathematical Analysis. Marcel Dekker, New York, Basel, 1990. 





[4] F. Burk. Lebesgue Measure and Integration : An Introduction. John Wiley & Sons, New York, 1997. 





[5] D. L. Cohn. Measure Theory. Birkhäuser, Boston, Basle, Berlin, 1980. 





[6] P. N. de Souza, J.-N. Silva. Berkeley Problems in Mathematics. Springer Verlag, New York, 2004. 





[7] A. J. Dorogovcev. Matemati˘ceskij analiz. Spravo˘cnoe posobe. Vy˘s˘caja Skola, <sup>˘</sup> Kiev, 1985. 





[8] A. J. Dorogovcev. Matemati˘ceskij analiz. Sbornik zada˘c. Vy˘s˘caja Skola, Kiev,<sup>˘</sup> 1987. 





[9] R. E. Edwards. Fourier series : A modern introduction. Vol. I. Holt, Rinehard and Winston, Inc., New York, Montreal, London, 1967. 





[10] L. C. Evans, R. F. Gariepy. Measure Theory and Fine Properties of Functions. CRC-Press, Boca Raton, 1992. 





[11] G. M. Fikhtengol’ts. A course in diferential and integral calculus, volume I, II, 7th ed., III, 5th ed. Nauka, Moscou, 1969. (Russe). Trad. all. : G. M. Fichtenholz, Diferential- und Integralrechnung, Verlag Harri Deutsch. 





[12] B. R. Gelbaum, J. M. Olmsted. Theorems and Counterexamples in Mathematics. Springer-Verlag, New York, Berlin, 1993. 





[13] G. H. Hardy, J. E. Littlewood, G. Pólya. Inequalities. Cambridge University Press, 1988. 





[14] E. Hewitt, K. Stromberg. Real and Abstract Analysis. Springer-Verlag, New York, Berlin, 1975. 





[15] E. W. Hobson. The Theory of Functions of a Real Variable and the Theory of Fourier’s Series, Vol. I. Dover, New York, 1957. 





[16] W. J. Kaczor, M. T. Nowak. Problems in Mathematical Analysis I : Real Numbers, Sequences and Series. American Mathematical Society, Providence, RI, 2000. 





[17] W. J. Kaczor, M. T. Nowak. Problems in Mathematical Analysis II : Continuity and Diferentiation. American Mathematical Society, Providence, RI, 2001. 





[18] G. Klambauer. Real analysis. American Elsevier, New York, 1973. 





[19] G. Klambauer. Mathematical Analysis. Marcel Dekker, New York, Basel, 1975. 





[20] S. Łojasiewicz. An Introduction to the Theory of Real Functions. John Wiley & Sons, Chichester, 1988. 





[21] D. S. Mitrinovi˘c, P. M. Vasi˘c. Analytic inequalities. Springer-Verlag, New York, Berlin, 1970. 





[22] M. E. Munroe. Introduction to measure and integration. Addison-Wesley, Cambridge, Mass., 1953. 





[23] I. P. Natanson. Teoria funkcij ve˘s˘cestvennoj peremennoj. Gosudarstv. Izdat. Tehn.-Teoret. Lit., Moscou, 1950. (Russe). Trad. Engl. : Theory of functions of a real variable, Vols 1,2, Ungar, New York, 1955, 1961. 





[24] J. Niewiarowski. Zadania z teorii miary. Wydawnictwo Uniwersytetu Łódzkiego, Łódź, 1999. (Polonais). 





[25] Y. S. O˘can. Sbornik zada˘c po matemati˘ceskomu analizu. Prosve˘senie, Moscou, 1981. (Russe). 





[26] G. Polya, G. Szegö. Problems and Theorems in Analysis I. Springer Verlag, Berlin Heidelberg New York, 1978. 





[27] W. Rogosinski. Volume and integral. Interscience Publishers, New York, 2<sup>nd</sup> edition, 1962. 





[28] H. Royden. Real Analysis. Prentice Hall, 3<sup>e</sup> edition, 1988. 





[29] W. Rudin. Principles of Mathematical Analysis. McGraw-Hill, 2<sup>nd</sup> edition, 1976. Trad. : Principes d’analyse mathématique, Dunod, 2000. 





[30] R. Sikorski. Funkcje rzeczywiste. PWN, Varsovie, 1958. (Polonais). 





[31] E. C. Titchmarsh. The Theory of Functions. Oxford University Press, 1976. 





[32] E. T. Whittaker, G. N. Watson. A Course of Modern Analysis. Cambridge University Press, 1963. 





[33] A. Zygmund. Trigonometric Series. Cambridge University Press, 1959. 



# TABLE DES RENVOIS

En règle générale, nous n’indiquons pas les renvois d’un problème au précédent ou au suivant. Si vous cherchez une application d’un problème, il est donc conseillé de commencer par regarder le problème suivant (parfois le précédent). Nous ne faisons pas dans cette table la diférence entre un énoncé et la solution proposée et le renvoi peut donc se trouver dans l’un ou dans l’autre. L’utilisation dans le cadre de l’intégrale de Lebesgue d’une inégalité prouvée pour l’intégrale de Riemann est indiquée par un renvoi à cette dernière. 

I.1, th.1 : I.1.1, I.1.21, I.3.9, I.7.18 

I.2.15 : I.2.25 

I.1.2 : I.3.4 

I.2.16 : II.4.8 

I.1.10 : I.1.13, I.1.14, I.3.3 

I.2.20 : I.3.5 

I.1.11 : I.1.23, I.3.20 

I.2.21 : II.4.11 

I.1.13 : I.1.24 

I.2.22 : I.6.9 

I.1.16 : I.1.19 

I.2.26 : I.3.3 

I.1.20 : I.1.23, I.1.24 

I.3, th.1 : I.3.16, I.3.21 

I.1.21 : I.2.22, II.2.10 

I.3, th.3 : I.3.2, I.3.4, I.3.12 

I.1.23 : I.1.28 

I.1.24 : I.3.1 

I.3.9 : I.3.11, I.4.20, I.4.21, I.4.34, I.5.40, I.5.52 

I.1.26 : I.1.28, I.1.29, I.1.30, I.2.25, I.2.26, I.3.6, I.3.16, I.4.16, I.4.20, I.4.22, I.4.37 

I.3.12 : I.3.14, I.3.15, I.3.22 

I.3.13 : I.3.22 

I.2, th.1 : I.2.17, I.2.21, I.2.22, I.2.24, I.3.14 

I.3.16 : I.5.22, I.5.36 

I.3.17 : II.5.4, II.5.10 

I.2.5 : II.4.2, II.4.3, II.5.11 

I.3.18 : II.5.10 

I.2.6 : I.2.10 

I.4.1 : I.5.1, I.7.33 

I.4.2 : I.5.34 

I.2.9 : I.2.18 

I.4.8 : I.5.25, II.5.8 

I.2.10 : I.2.12 

I.4.11 : I.5.33, II.5.2, II.5.6 

I.2.13 : II.5.11 

I.4.15 : I.4.17, I.4.18 

<table><tr><td>I.4.16 : I.4.19</td><td>I.5.70 : I.5.72</td></tr><tr><td>I.4.34 : I.4.36</td><td>I.6.1 : I.6.3, I.6.4, I.6.5, I.6.6, I.6.22,</td></tr><tr><td>I.4.41 : I.4.45, II.3.33</td><td>I.6.23, I.6.32, I.6.45, I.6.46, II.3.40,</td></tr><tr><td>I.4.42 : I.4.48</td><td>II.5.25, II.5.49</td></tr><tr><td>I.4.43 : I.4.48, I.5.44</td><td>I.6.10 : I.6.12</td></tr><tr><td>I.4.48 : I.5.47</td><td>I.6.11 : I.6.13</td></tr><tr><td>I.5.1 : I.5.6, I.5.34, I.5.42, I.5.61, I.5.62,</td><td>I.6.18 : I.6.21</td></tr><tr><td>I.5.67, I.5.70, I.6.48, II.5.21</td><td>I.6.26 : I.6.28, I.6.47</td></tr><tr><td>I.5.3 : I.5.6</td><td>I.6.27 : I.6.35, II.3.31, II.3.35, II.3.36,</td></tr><tr><td>I.5.10 : I.5.15, I.5.22, I.5.35</td><td>II.4.20, II.4.21, II.5.34, II.5.55</td></tr><tr><td>I.5.11 : I.5.17, I.5.29, I.5.44</td><td>I.6.29 : I.6.31, I.6.47, II.3.34</td></tr><tr><td>I.5.22 : I.5.28</td><td>I.6.30 : I.6.38, I.6.41</td></tr><tr><td>I.5.23 : I.5.25</td><td>I.6.34 : II.4.20</td></tr><tr><td>I.5.24 : I.5.27, I.5.33, I.5.39, I.5.42</td><td>I.6.35 : II.3.16, II.3.25</td></tr><tr><td>I.5.25 : I.5.27</td><td>I.6.37 : I.6.43, I.6.44</td></tr><tr><td>I.5.29 : I.5.31</td><td>I.6.38 : I.6.41</td></tr><tr><td>I.5.30 : I.5.55</td><td>I.7.1 : I.7.6, I.7.19</td></tr><tr><td>I.5.31 : I.5.72</td><td>I.7.2 : I.7.10, II.1.1</td></tr><tr><td>I.5.33 : I.5.39, I.5.42, I.5.56, II.5.10</td><td>I.7.3 : I.7.10, II.1.3</td></tr><tr><td>I.5.34 : I.5.45, I.5.46, I.5.51</td><td>I.7.4 : I.7.7, I.7.9, I.7.12</td></tr><tr><td>I.5.35 : I.5.39, I.5.42, I.5.49, I.5.50,</td><td>I.7.5 : I.7.7</td></tr><tr><td>I.5.56, I.5.63</td><td>I.7.8 : I.7.10</td></tr><tr><td>I.5.36 : I.5.38</td><td>I.7.12 : II.1.22, II.1.34, II.1.36, II.1.38,</td></tr><tr><td>I.5.37 : I.5.39, I.5.42</td><td>II.4.31</td></tr><tr><td>I.5.39 : I.5.48</td><td>I.7.17 : I.7.20</td></tr><tr><td>I.5.40 : I.5.42, I.5.50, I.5.51, I.5.54,</td><td>I.7.18 : II.1.55</td></tr><tr><td>I.5.55, I.5.56</td><td>I.7.19 : I.7.21, I.7.22, I.7.28</td></tr><tr><td>I.5.43 : I.5.47, I.5.71</td><td>I.7.22 : I.7.24</td></tr><tr><td>I.5.44 : I.5.46, I.5.71</td><td>I.7.34 : I.7.36</td></tr><tr><td>I.5.47 : I.5.49, I.5.50</td><td>II.1.1 : II.1.10, II.1.12, II.1.49</td></tr><tr><td>I.5.50 : I.5.65</td><td>II.1.2 : I.7.12</td></tr><tr><td>I.5.52 : I.5.54</td><td>II.1.5 : II.1.16, II.1.43</td></tr><tr><td>I.5.53 : I.5.57, I.5.59, I.5.60</td><td>II.1.6 : II.1.16, II.1.47</td></tr><tr><td>I.5.55 : II.5.47</td><td>II.1.7 : II.1.10</td></tr><tr><td>I.5.57 : I.5.64</td><td>II.1.8 : II.1.12, II.1.14, II.1.19</td></tr><tr><td>I.5.64 : I.5.69</td><td>II.1.9 : II.1.16</td></tr><tr><td>I.5.65 : I.5.68, I.5.71, I.5.72</td><td>II.1.10 : II.1.14</td></tr><tr><td>I.5.68 : I.5.72</td><td>II.1.11 : II.1.14, II.1.16, II.4.26, II.4.30</td></tr><tr><td>II.1.12 : II.1.31, II.2.15, II.2.27, II.3.25, II.4.12</td><td>II.3, th.1 : II.3.16, II.3.19, II.3.37, II.3.38, II.4.8, II.4.13</td></tr><tr><td>II.1.14 : II.1.17</td><td rowspan="2">II.3, th.2 : II.3.14, II.3.17, II.3.20, II.3.31</td></tr><tr><td>II.1.16 : II.2.22</td></tr><tr><td>II.1.17 : II.1.27, II.1.47, II.2.21</td><td rowspan="3">II.3, th.3 : II.3.15, II.3.19, II.3.21, II.3.25, II.3.32, II.4.9, II.4.18, II.5.58</td></tr><tr><td>II.1.18 : II.1.20, II.1.30, II.3.6</td></tr><tr><td>II.1.19 : II.2.31</td></tr><tr><td>II.1.21 : II.2.31</td><td>II.3.4 : II.3.16, II.4.11, II.4.18</td></tr><tr><td>II.1.22 : II.1.36</td><td>II.3.6 : I.6.38, II.3.8, II.5.41</td></tr><tr><td>II.1.23 : II.1.26</td><td>II.3.7 : II.5.29</td></tr><tr><td>II.1.31 : II.1.39</td><td>II.3.14 : II.3.16</td></tr><tr><td>II.1.32 : II.1.35</td><td>II.3.15 : II.3.20</td></tr><tr><td>II.1.38 : II.2.28, II.3.26</td><td>II.3.16 : II.3.30, II.3.31, II.3.32</td></tr><tr><td>II.1.39 : II.1.42</td><td>II.3.20 : II.3.22, II.3.31</td></tr><tr><td>II.1.40 : II.4.25</td><td>II.3.21 : II.3.23, II.3.29</td></tr><tr><td>II.1.43 : II.1.48</td><td>II.3.23 : II.3.29</td></tr><tr><td>II.1.44 : II.1.48</td><td>II.3.25 : II.3.27, II.5.26</td></tr><tr><td>II.1.45 : II.1.47, II.1.48, II.1.49, II.1.50, II.1.52, II.2.15, II.2.25</td><td>II.3.27 : II.3.29, II.5.2</td></tr><tr><td>II.1.48 : II.2.13, II.2.17, II.2.19</td><td>II.3.30 : II.3.38, II.3.39, II.5.49</td></tr><tr><td>II.1.51 : II.1.54</td><td>II.3.34 : II.3.37</td></tr><tr><td>II.1.55 : II.2.9, II.3.1, II.4.27</td><td>II.3.35 : II.3.37, II.4.20</td></tr><tr><td>II.2, th.3 : II.2.20</td><td>II.3.37 : II.4.21</td></tr><tr><td>II.2, th.4 : II.2.27</td><td>II.3.39 : II.4.21</td></tr><tr><td>II.2.5 : II.2.18</td><td>II.4, th.1 : II.4.16</td></tr><tr><td>II.2.6 : II.2.18</td><td>II.4, th.2 : II.4.3, II.4.4, II.4.12, II.4.14, II.4.15, II.4.16, II.4.18, II.4.20, II.4.24, II.5.5</td></tr><tr><td>II.2.7 : II.2.9, II.2.20</td><td>II.4.1 : II.4.3, II.4.10</td></tr><tr><td>II.2.11 : II.2.13, II.4.7</td><td>II.4.6 : II.4.10, II.4.12</td></tr><tr><td>II.2.12 : II.2.14</td><td>II.4.11 : II.4.18</td></tr><tr><td>II.2.13 : II.2.17, II.2.19</td><td>II.4.13 : II.5.8, II.5.49</td></tr><tr><td>II.2.15 : II.4.6</td><td>II.4.14 : II.5.5</td></tr><tr><td>II.2.16 : II.2.18, II.2.27, II.3.23, II.3.29</td><td>II.4.15 : II.4.19, II.5.5</td></tr><tr><td>II.2.22 : II.2.24, II.2.25, II.2.26, II.3.16, II.3.20</td><td>II.4.22 : II.4.31, II.5.48</td></tr><tr><td>II.2.27 : II.2.37, II.3.30, II.4.27</td><td>II.4.24 : II.5.48</td></tr><tr><td>II.2.33 : II.3.9</td><td>II.4.27 : II.4.30</td></tr><tr><td>II.2.35 : II.3.21</td><td>II.4.29 : II.4.31</td></tr><tr><td></td><td>II.5.2 : II.5.5, II.5.9, II.5.10, II.5.54</td></tr><tr><td>II.5.4 : II.5.14, II.5.42, II.5.53</td><td>II.5.33 : II.5.35, II.5.53</td></tr><tr><td>II.5.8 : II.5.37, II.5.39, II.5.40</td><td>II.5.40 : II.5.50, II.5.55</td></tr><tr><td>II.5.10 : II.5.12, II.5.15, II.5.16, II.5.18, II.5.22</td><td>II.5.41 : II.5.44, II.5.45, II.5.47, II.5.50, II.5.58</td></tr><tr><td>II.5.12 : II.5.14, II.5.15, II.5.28, II.5.36, II.5.42, II.5.46</td><td>II.5.42 : II.5.44, II.5.52</td></tr><tr><td>II.5.17 : II.5.30</td><td>II.5.44 : II.5.51</td></tr><tr><td>II.5.18 : II.5.30</td><td>II.5.45 : II.5.51</td></tr><tr><td>II.5.22 : II.5.25</td><td>II.5.48 : II.5.52</td></tr><tr><td>II.5.23 : II.5.59</td><td>II.5.49 : II.5.55</td></tr><tr><td>II.5.25 : II.5.29</td><td>II.5.50 : II.5.52, II.5.57</td></tr><tr><td>II.5.27 : II.5.30, II.5.31, II.5.32, II.5.33, II.5.35</td><td>II.5.52 : II.5.54</td></tr><tr><td></td><td>II.5.57 : II.5.59</td></tr></table>

## B

borne supérieure essentielle, 224 

## C

changement de variable, 14, 233 classes de Baire, 223 coeficients de Fourier, 236 condition de Carathéodory, 209 de Hölder, 10 de Lipschitz, 10, 77 constante de Lipschitz, 77 constantes de Lebesgue, 242 continuité absolue, 231 absolue de l’intégrale, 225 approximative, 235, 236 convergence en mesure, 222 uniforme d’une intégrale impropre, 35 critère de Cauchy pour les intégrales impropres, 31 de Lebesgue d’intégrabilité au sens de Riemann, 217 

## D

densité en un point, 215 extérieure en un point, 235 dérivation sous une intégrale, 37 diférence symétrique, 211 

## E

égalité de Parseval, 328 ensemble borélien, 210 de Vitali, 216 élémentaire, 53 ${ \mathcal { F } } _ { \sigma } , { \mathcal { G } } _ { \delta }$ , xi mesurable, 209 nulle part dense, 214 parfait, 214 équi-intégrabilité, 227 espaces L<sup>p</sup>, 224 

## F

fonction bêta d’Euler, 42 caractéristique, x de Cantor, 220 de Riemann, 3 de saut, 12 de variation, 8 en escalier, 4 essentiellement bornée, 224 gamma d’Euler, 34 formule de duplication, 42 intégrable, 223 mesurable, 217 simple, 218 singulière, 234 à variation bornée, 8 formule de la moyenne première, 7 

seconde, 17 formes de Bonnet, 17 formule de Stirling, 42 

## I

indicatrice de Banach, 232 inégalité de Bessel, 240 de Cauchy-Schwarz, 43 de Grüss, 44 de Hadamard-Hermite, 45 de Hölder, 48 de Jensen, 48, 229 de Minkowski, 49 d’Opial, 52 de Stefensen, 50 généralisation de Apéry, 51 généralisation de Bellman, 50, 51 de Tchebychev, 45 de Young, 46 réciproque, 47 intégrale de Fresnel, 39 de Frullani, 38 de Lebesgue, 223 de Riemann-Stieltjes, 2 intégration par parties, 14, 233 

## L

lemme de Fatou, 19, 224 limite inférieure, limite supérieure, 213 

## M

mesure de Jordan, 53 de Lebesgue, 210 extérieure de Lebesgue, 209 intérieure de Lebesgue, 212 moyenne de Cesàro d’une série de Fourier, 243 

## N

noyau de Fejér, 337 

## P

partition, 1 pas, 1 point de condensation, 258 de continuité approximative, 235 de densité, 215 de densité extérieure, 235 de dispersion, 215 de dispersion extérieure, 235 de Lebesgue, 234 presque partout (p.p.), 218 primitive, 20 

## S

σ-algèbre, 210 sommes de Darboux, 1 série de Fourier, 236 lacunaire, 245 

## T

test d’Abel, 33 de Dini-Lipschitz, 238 de Dirichlet, 33 de Dirichlet-Jordan, 238 théorème d’approximation des fonctions mesurables, 218 d’Arzelà, 19 de Banach-Zarecki, 232 de Bernstein, 242 de Cantor-Bendixson, 258 de convergence dominée, 40, 224 de convergence monotone, 19, 224 d’Egorov, 221 de Fatou, 245 de Fejér, 244 de Fejér-Lebesgue, 244 de Fréchet, 223 de Fubini-Tonelli, 39 de Helly, 17 

de Lebesgue, 222 de Lusin, 222 de Riesz, 223 de sélection de Helly, 17 de Vitali, 223 de Wiener, 245 transformation d’Abel, 338 translaté d’une fonction, 230 

## V

variation totale, 8 

volume 

d’un pavé, 53 

intérieur et extérieur, voir mesure de Jordan 
