# Limite et continuité

L'objectif de ce chapitre est de généraliser les notions de limite et de continuité, vues dans le cas des fonctions réelles de la variable réelle dans le Cours de première année (au chapitre 13) puis dans le cas des fonctions complexes de la variable complexe dans le chapitre 4 de cet ouvrage, aux fonctions d'un espace métrique $(E,d_E)$ dans un espace métrique $(F,d_F)$ . Nous insisterons plus particulièrement sur le cas des fonctions de $\mathbb{R}^n$ dans $\mathbb{R}^p$ puis sur le cas des applications linéaires compte tenu de leur importance dans la pratique. Nous aborderons enfin dans la dernière partie du chapitre le théorème du point fixe aux nombreuses applications en mathématiques. 

## 9.1 Limite et continuité dans un espace métrique

Les résultats de cette première partie du chapitre énoncés dans le cadre d'espaces métriques sont transposables au cas d'espaces vectoriels normés en prenant la distance subordonnée à la norme. 

## 9.1.1 Limite d'une fonction

Dans le cours de première année nous avions défini la limite pour une application à valeurs réelles $f$ définie sur un sous-ensemble $D$ de $\mathbb{R}$ de la manière suivante : $f$ admet pour limite $\ell \in \mathbb{R}$ en $x_0 \in \overline{D}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon \big).
$$

Dans cette définition $|x - x_0|$ mesure la distance entre $x$ et $x_0$ et $|f(x) - \ell|$ la distance entre $f(x)$ et $\ell$ . Elle s'interprète de la manière suivante : $f$ admet pour limite $\ell$ en $x_0$ si pour tout réel strictement positif $\varepsilon$ la distance de $f(x)$ à $\ell$ peut être rendue inférieure à $\varepsilon$ pour tous les réels $x$ assez proches de $x_0$ (dont la distance à $x_0$ est inférieure à un certain réel strictement positif $\eta$ déterminé en fonction de la valeur prise pour $\varepsilon$ ). 

Dans le cas d'une application d'un espace métrique $(E, d_{E})$ dans un espace métrique $(F, d_{F})$ , cette définition se généralise de manière naturelle : on mesure la distance entre x et $x_{0}$ en utilisant la distance $d_{E}$ et on mesure la distance entre $f(x)$ et $\ell$ en utilisant la distance $d_{F}$ . 

DÉFINITION 9.1 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . On dit que $f$ admet une limite en $x_0 \in \overline{D}$ s'il existe un élément $\ell \in F$ tel que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta \implies d _ {F} (f (x), \ell) \leqslant \varepsilon).
$$

L'élément ℓ de F est appelé limite de f en $x_{0}$ . 

## Remarques

1. Il résulte de la définition 9.1 que l'application $f$ n'a pas de limite en $x_0 \in \overline{D}$ si $^{(1)}$ quel que soit $\ell \in F$ , 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \text { et } d _ {F} (f (x), \ell) > \varepsilon\right).
$$

2. L'existence et la valeur d'une limite ne changent pas si on remplace les distances $d_E$ et $d_F$ par des distances équivalentes. Supposons que $f$ admette $\ell \in F$ pour limite en $x_0 \in \overline{D}$ et considérons deux distances $d'_E$ et $d'_F$ respectivement équivalentes à $d_E$ et $d_F$ avec $^{(2)}$ 

$$
\begin{array}{l l} & \forall (x _ {1}, x _ {2}) \in E ^ {2} \quad C _ {1}   d _ {E} (x _ {1}, x _ {2}) \leqslant d _ {E} ^ {\prime} (x _ {1}, x _ {2}) \leqslant C _ {2}   d _ {E} (x _ {1}, x _ {2}) \\ \text { et } & \forall (y _ {1}, y _ {2}) \in F ^ {2} \quad C _ {3}   d _ {F} (y _ {1}, y _ {2}) \leqslant d _ {F} ^ {\prime} (y _ {1}, y _ {2}) \leqslant C _ {4}   d _ {F} (y _ {1}, y _ {2}), \end{array}
$$

où $C_1, C_2, C_3$ et $C_4$ désignent des réels strictement positifs. Pour tout $\varepsilon' \in \mathbb{R}_+^*$ , on obtient en considérant l'assertion de la définition 9.1 avec $\varepsilon = \varepsilon'/C_4$ , l'existence d'un réel strictement positif $\eta$ tel que pour tout $x \in D$ vérifiant $d_E(x, x_0) \leqslant \eta$ on ait $d_F'(f(x), \ell) \leqslant C_4 d_F(f(x), \ell) \leqslant \varepsilon'$ . Par ailleurs, puisque $d_E(x, x_0) \leqslant \eta \Leftrightarrow d_E'(x, x_0) \leqslant \eta'$ où $\eta' = C_1 \eta$ , on a 

$$
\forall \varepsilon^ {\prime} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta^ {\prime} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} ^ {\prime} (x, x _ {0}) \leqslant \eta^ {\prime} \implies d _ {F} ^ {\prime} (f (x), \ell) \leqslant \varepsilon^ {\prime}\right)
$$

ce qui signifie que $f$ admet également pour limite $\ell$ en $x_{0}$ lorsque $E$ est muni de la distance $d_{E}^{\prime}$ et $F$ est muni de la distance $d_{F}^{\prime}$ . 

3. Dans le cas où $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ sont deux $\mathbb{K}$ -espaces vectoriels normés, la définition 9.1 indique qu'une application $f$ d'un sous-ensemble $D$ de $E$ à valeurs dans $F$ admet pour limite $\ell$ en $x_0 \in \overline{D}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(\| x - x _ {0} \| _ {E} \leqslant \eta \implies \| f (x) - \ell \| _ {F} \leqslant \varepsilon\right).
$$

Par ailleurs, dans le cas où les K-espaces vectoriels sont de dimension finie, toutes les normes étant équivalentes, en pratique on choisit celle pour laquelle l'assertion précédente est la plus aisée à établir. 

Dans la pratique, on est souvent amené à s'intéresser à la limite de fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ et nous consacrerons une partie de ce chapitre aux méthodes spécifiques de calcul de limites pour les fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , voir p. 565. La définition 9.1 permet déjà dans certains cas d'étudier la limite de telles fonctions. 

## Exemples

1. Montrons que l'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{x_1 x_2}{|x_1| + |x_2|}$ admet pour limite 0 en (0, 0) lorsque $\mathbb{R}^2$ est muni de la distance subordonnée à la norme infinie $(x_1, x_2) \in \mathbb{R}^2 \mapsto \max(|x_1|, |x_2|)$ , notée $\| \cdot \|_\infty$ , et $\mathbb{R}$ est muni de la distance usuelle. D'après la définition 9.1, il s'agit d'établir que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \quad \left(\| (x _ {1}, x _ {2}) \| _ {\infty} \leqslant \eta \implies | f (x _ {1}, x _ {2}) | \leqslant \varepsilon\right).
$$

Compte tenu des inégalités 

$$
\left| x _ {1} \right| \left| x _ {2} \right| \leqslant \max \left(\left| x _ {1} \right|, \left| x _ {2} \right|\right) ^ {2} \quad \text { et } \quad \left| x _ {1} \right| + \left| x _ {2} \right| \geqslant \max \left(\left| x _ {1} \right|, \left| x _ {2} \right|\right),
$$

on a pour tout $(x_{1},x_{2})\in \mathbb{R}_{*}^{2}$ 

$$
| f (x _ {1}, x _ {2}) | = \frac {| x _ {1} | | x _ {2} |}{| x _ {1} | + | x _ {2} |} \leqslant \max (| x _ {1} |, | x _ {2} |) = \| (x _ {1}, x _ {2}) \| _ {\infty}.
$$

Soit $\varepsilon$ un réel strictement positif fixé et $\eta = \varepsilon$ ; on déduit de la majoration précédente que $|f(x_1, x_2)| \leqslant \varepsilon$ pour tout élément $(x_1, x_2) \in \mathbb{R}_*^2$ tel que $\|(x_1, x_2)\|_{\infty} \leqslant \eta$ . L'assertion est démontrée; l'application $f$ admet pour limite 0 en $(0, 0)$ . 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \mapsto \frac {x _ {1} x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}}
$$

$$
\mathbb {R} ^ {2}
$$

distance subordonnée à la norme $^{(3)}$ $(x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto |x_{1}| + |x_{2}|$ , notée $\|\cdot\|_{1}$ , et R est muni de la distance usuelle. On peut remarquer qu'en restriction à l'axe des abscisses $(x_{2} = 0)$ ou en restriction à l'axe des ordonnées $(x_{1} = 0)$ , f est l'application nulle; toutefois, l'application f n'admet pas pour limite 0 en $(0, 0)$ . Pour l'établir, il s'agit de montrer que 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \quad \left(\| (x _ {1}, x _ {2}) \| _ {1} \leqslant \eta \text {et} | f (x _ {1}, x _ {2}) | > \varepsilon\right).
$$

Soient $\eta \in \mathbb{R}_+^*$ et $(x_{1},x_{2}) = (\frac{1}{2}\eta ,\frac{1}{2}\eta)$ ; on a $\| (x_1,x_2)\| _1 = |x_1| + |x_2| = \eta$ et 

$$
| f (x _ {1}, x _ {2}) - 0 | = \left| \frac {x _ {1} x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \right| = \frac {\frac {1}{4} \eta^ {2}}{\frac {1}{4} \eta^ {2} + \frac {1}{4} \eta^ {2}} = \frac {1}{2}.
$$

On en déduit qu'il existe $\varepsilon \in \mathbb{R}_{+}^{*}$ (prendre $\varepsilon = \frac{1}{4}$ ) tel que pour tout $\eta \in \mathbb{R}_{+}^{*}$ l'élément $(x_{1}, x_{2}) = (\frac{1}{2}\eta, \frac{1}{2}\eta)$ de $\mathbb{R}^2$ vérifie $|f(x_1, x_2)| > \varepsilon$ . L'application $f$ n'admet donc pas pour limite 0 en $(0, 0)$ . On peut en fait montrer que l'application $f$ n'admet pas de limite en $(0, 0)$ . En effet, pour tout $\ell \in \mathbb{R}$ , il existe $\varepsilon \in \mathbb{R}_{+}^{*}$ (prendre $\varepsilon = \frac{1}{4}|1 - 2\ell|$ ) tel que pour tout $\eta \in \mathbb{R}_{+}^{*}$ l'élément $(x_1, x_2) = (\frac{1}{2}\eta, \frac{1}{2}\eta)$ de $\mathbb{R}^2$ est tel que $|f(x_1, x_2) - \ell| > \varepsilon$ . 

PROPOSITION 9.1 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . Si $f$ admet une limite en $x_0 \in \overline{D}$ alors cette limite est unique. Elle est notée $\lim_{\substack{x \to x_0 \\ x \in D}} f(x)$ . 

Démonstration Raisonnons par l'absurde et supposons que l'application $f$ admette deux limites $\ell_1$ et $\ell_2$ distinctes en $x_0 \in \overline{D}$ . Considérons le réel strictement positif $\varepsilon = \frac{1}{3} d_F(\ell_1, \ell_2)$ ; d'après la définition 9.1, on a d'une part 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta_ {1} \implies d _ {F} (f (x), \ell_ {1}) \leqslant \varepsilon\right)
$$

et d'autre part 

$$
\exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta_ {2} \implies d _ {F} (f (x), \ell_ {2}) \leqslant \varepsilon).
$$

Notons $\eta = \min(\eta_1, \eta_2)$ ; pour tout $x \in B(x_0, \eta) \cap D$ , d'après les assertions précédentes, on a : 

$$
d _ {F} (\ell_ {1}, \ell_ {2}) \leqslant d _ {F} (f (x), \ell_ {1}) + d _ {F} (f (x), \ell_ {2}) \leqslant 2 \epsilon \leqslant \frac {2}{3} d _ {F} (\ell_ {1}, \ell_ {2}).
$$

Cela constitue une contradiction : comme $\ell_1 \neq \ell_2$ on a $d_F(\ell_1, \ell_2) \neq 0$ et cette assertion implique que $1 \leqslant \frac{2}{3}$ . Il y a donc unicité de la limite. 

## Cas des fonctions à valeurs réelles

Dans le cas de fonctions à valeurs réelles, on peut introduire la notion de limite infinie en généralisant les définitions données pour les fonctions de R dans R dans le Cours de première année p. 573. 

DÉFINITION 9.2 Soient $(E, d_E)$ un espace métrique, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $\mathbb{R}$ . On munit $\mathbb{R}$ de la distance usuelle. 

$\times$ On dit que $f$ admet pour limite $+\infty$ en $x_0 \in \overline{D}$ si 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta \implies f (x) \geqslant \kappa).
$$

$\times$ On dit que $f$ admet pour limite $-\infty$ en $x_0 \in \overline{D}$ si 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \big (d _ {E} (x, x _ {0}) \leqslant \eta \implies f (x) \leqslant \kappa \big).
$$

Ces définitions sont conformes à la définition 9.1 lorsque l'on munit $\overline{\mathbb{R}}$ de la distance $^{(4)}$ : 

$$
d: (x, y) \in \overline {{\mathbb {R}}} \times \overline {{\mathbb {R}}} \mapsto | \phi (x) - \phi (y) | \quad \text {ou} \phi : x \in \overline {{\mathbb {R}}} \longmapsto \left\{ \begin{array}{c l} \frac {x}{1 + | x |} & \text {si} x \in \mathbb {R} \\ 1 & \text {si} x = + \infty \\ - 1 & \text {si} x = - \infty \end{array} \right.
$$

En effet, d'après la définition 9.1, l'application $f$ de $D$ dans $\overline{\mathbb{R}}$ muni de la distance $d$ admet pour limite $+\infty$ en $x_{0}\in\overline{D}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \implies d (f (x), + \infty) \leqslant \varepsilon\right).
$$

Or, 

$$
d (f (x), + \infty) = \left| \frac {f (x)}{1 + f (x)} - 1 \right| = \frac {1}{| 1 + f (x) |}
$$

donc pour une fonction $f$ à valeurs positives, $d(f(x), +\infty) \leqslant \varepsilon$ équivaut à $f(x) + 1 \geqslant 1/\varepsilon$ . En posant $\kappa = 1/\varepsilon - 1$ , on établit le lien entre les deux assertions. 

Dans le cas des fonctions à valeurs réelles, on dispose également du résultat suivant qui généralise le théorème d'encadrement pour les fonctions réelles de la variable réelle $^{(5)}$ . 

THÉORÈME 9.1 (Théorème d'encadrement)
Soient $E, d_{E}$ un espace métrique, D un sous-ensemble de E et f, g, h trois applications de D dans $\mathbb{R}$ ;
- si les applications f et h ont pour limite le réel l en $x_{0} \in \overline{D}$ ,
- et si pour tout $x \in D$ on a $f(x) \leqslant g(x) \leqslant h(x)$ ,
alors g admet pour limite l en $x_{0}$ . 

Démonstration Puisque les applications $f$ et $h$ ont pour limite le réel $\ell$ en $x_{0}$ , d'après la définition 9.1 on a : 

$$
\begin{array}{r l} & \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta_ {1} \implies | f (x) - \ell | \leqslant \varepsilon), \\ \text { et } & \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta_ {2} \implies | h (x) - \ell | \leqslant \varepsilon). \end{array}
$$

Soit $\varepsilon$ un réel strictement positif fixé; pour tout $x \in V$ où $V$ est l'ensemble $\overline{B}(x_0, \eta_1) \cap \overline{B}(x_0, \eta_2) \cap D$ on a $-\varepsilon \leqslant f(x) - \ell \leqslant \varepsilon$ et $-\varepsilon \leqslant h(x) - \ell \leqslant \varepsilon$ . Comme par hypothèse, pour tout $x \in D$ on a $f(x) \leqslant g(x) \leqslant h(x)$ , on en déduit que pour $x \in V$ on a $|g(x) - \ell| \leqslant \varepsilon$ car 

$$
- \varepsilon \leqslant f (x) - \ell \leqslant g (x) - \ell \leqslant h (x) - \ell \leqslant \varepsilon .
$$

Puisque $V$ est un voisinage de $x_0$ , il existe $\eta \in \mathbb{R}_+^*$ tel que $\overline{B}(x_0, \eta) \subset V$ . On en conclut que: 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \implies | g (x) - \ell | \leqslant \varepsilon\right),
$$

c'est-à-dire que g admet pour limite $\ell$ en $x_{0}$ . 

Remarque On s'apercoit dans la démonstration du théorème 9.1, que l'encadrement $f(x) \leqslant g(x) \leqslant h(x)$ n'est requis « qu'au voisinage » de $x_0$ , c'est-à-dire sur un ensemble de la forme $B(x_0, r) \cap D$ où $r \in \mathbb{R}_+^*$ . 

La proposition suivante, utilisée conjointement avec le théorème d'encadrement est d'un usage pratique très intéressant. Elle ramène l'étude de la limite d'une fonction entre deux espaces métriques, à l'étude de la limite d'une fonction à valeurs réelles. 

PROPOSITION 9.2 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . $L$ -application $f$ admet pour limite $\ell \in F$ en $x_0 \in \overline{D}$ si et seulement si l'application $x \in D \mapsto d_F(x, \ell) \in \mathbb{R}$ , où l'ensemble $\mathbb{R}$ est muni de la distance usuelle, admet pour limite le réel 0 en $x_0$ . 

Démonstration La justification de ce résultat est immédiate en utilisant la définition 9.1. En effet, l'application f admet pour limite $\ell \in F$ en $x_0 \in \overline{D}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta \implies d _ {F} (f (x), \ell) \leqslant \varepsilon).
$$

Munissons $\mathbb{R}$ de la distance usuelle; l'application $\phi : x \in D \mapsto d_F(x, \ell) \in \mathbb{R}$ admet pour limite le réel 0 en $x_0$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta \implies | \phi (x) - 0 | \leqslant \varepsilon).
$$

Comme $|\phi(x)-0|=|d_{F}(f(x),\ell)-0|=d_{F}(f(x),\ell)$ , ces deux assertions sont identiques. □ 

Lien avec la notion de limite d'une suite 

Intéressons-nous au cas particulier où $E = \overline{\mathbb{R}}$ est muni de la distance (voir p. 347) 

$$
d: (x, y) \in \overline {{\mathbb {R}}} \times \overline {{\mathbb {R}}} \mapsto | \phi (x) - \phi (y) | \quad \text {ou} \phi : x \in \overline {{\mathbb {R}}} \longmapsto \left\{ \begin{array}{c l} \frac {x}{1 + | x |} & \text {si} x \in \mathbb {R} \\ 1 & \text {si} x = + \infty \\ - 1 & \text {si} x = - \infty \end{array} \right.
$$

Considérons une application $f$ de $D = \mathbb{N}$ dans $(F, d_F)$ ; cette application admet une limite en $x_0 = +\infty$ s'il existe un élément $\ell$ de $F$ tel que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in \mathbb {N} \quad (d (x, + \infty) \leqslant \eta \implies d _ {F} (f (x), \ell) \leqslant \varepsilon).\tag{1}
$$

Pour $x \in \mathbb{N}$ , on a : 

$$
d (x, + \infty) \leqslant \eta \iff \left| 1 - \frac {x}{1 + x} \right| \leqslant \eta \iff \frac {1}{1 + x} \leqslant \eta \iff x \geqslant \frac {1}{\eta} - 1.
$$

En posant $N = \mathrm{E}(\eta^{-1})$ , l'assertion (1) est donc équivalente à l'assertion : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies d _ {F} (f (n), \ell) \leqslant \varepsilon),
$$

qui indique que la suite de terme général $u_{n} = f(n)$ converge vers $\ell$ dans $(F, d_{F})$ , voir la définition 7.16 p. 388. 

On a ainsi explicité le lien existant entre la limite d'une application et la limite d'une suite : la définition donnée pour la limite d'une suite $(u_{n})_{n}$ dans un espace métrique $(F,d_{F})$ correspond à la limite de l'application $f:n\in N\mapsto u_{n}\in F$ en $+\infty$ au sens de la définition 9.1 pour la distance d, ou pour toute distance qui lui est équivalente. 

On a également le résultat suivant qui relie limite d'une application et limite d'une suite. 

PROPOSITION 9.3 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . Une condition nécessaire et suffisante pour que $f$ admette pour limite l'élément $\ell$ de $F$ en $x_0 \in \overline{D}$ est que pour toute suite $(u_n)_n$ d'éléments de $D$ convergeant vers $x_0$ dans $(E, d)$ , la suite de terme général $f(u_n)$ converge dans $(F, d_F)$ vers $\ell$ . 

Démonstration $\triangleright$ Supposons que $f$ admette pour limite l'élément $\ell$ de $F$ en $x_0$ et considérons une suite $(u_n)_n$ convergeant vers $x_0$ . Soit $\varepsilon \in \mathbb{R}_+^*$ fixé; puisque $f$ admet pour limite $\ell$ en $x_0$ , 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \implies d _ {F} (f (x), \ell) \leqslant \varepsilon\right)\tag{2}
$$

et puisque $^{(6)}$ la suite $(u_{n})_{n}$ converge vers $x_{0}$ dan E, 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow d _ {E} (u _ {n}, x _ {0}) \leqslant \eta).
$$

Pour $n \geqslant N$ on a $d_E(u_n, x_0) \leqslant \eta$ donc $d_F(f(u_n), \ell) \leqslant \varepsilon$ d'après l'assertion (2). On a donc établi que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow d _ {F} (f (u _ {n}), \ell) \leqslant \varepsilon),
$$

autrement dit $^{(6)}$ que la suite de terme général $f(u_{n})$ converge vers $\ell$ . 

$\triangleright$ Pour montrer la réciproque, raisonnons par l'absurde. Supposons que pour toute suite $(u_n)_n$ convergeant vers $x_0$ dans $(E, d_E)$ , la suite de terme général $f(u_n)$ converge vers $\ell$ dans $(F, d_F)$ et que $f$ n'admet pas pour limite $\ell$ en $x_0$ . Montrons que l'on aboutit alors à une contradiction. La négation de l'assertion « $f$ admet pour limite $\ell$ en $x_0$ » s'écrit : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists u _ {\eta} \in D \quad \left(d _ {E} (u _ {\eta}, x _ {0}) \leqslant \eta \text {et} d _ {F} (f (u _ {\eta}), \ell) > \varepsilon\right).
$$

Pour la valeur de $\varepsilon$ donnée par l'assertion précédente, en prenant pour $\eta$ des valeurs de la forme $1/n$ où $n\in\mathbb{N}^{*}$ , on obtient : 

$$
\forall n \in \mathbb {N} \quad \exists u _ {n} \in D \quad \left(d _ {E} (u _ {n}, x _ {0}) \leqslant 1 / n \text {   et   } d _ {F} (f (u _ {n}), \ell) > \varepsilon\right).
$$

On dispose donc d'une suite $(u_n)_n$ qui converge vers $x_0$ (car pour tout $n \in \mathbb{N}^*$ on a $d_E(u_n, x_0) \leqslant 1/n$ ) mais comme 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall n \in \mathbb {N} \quad d _ {F} (f (u _ {n}), \ell) > \varepsilon ,
$$

la suite de terme général $f(u_n)$ ne converge pas vers $\ell$ . C'est en contradiction avec nos hypothèses. 

## Opérations algébriques sur la limite

Le résultat suivant précise les conditions d'existence et la valeur de la limite de la composée de deux applications. 

PROPOSITION 9.4 Soient $(E, d_E)$ , $(F, d_F)$ et $(G, d_G)$ trois espaces métriques, $f$ une application de $E$ dans $F$ et $g$ une application de $F$ dans $G$ . Si $f$ admet pour limite $y_0 \in F$ en $x_0 \in E$ et que $g$ admet pour limite $\ell \in G$ en $y_0 \in F$ alors l'application composée $g \circ f$ admet pour limite $\ell$ en $x_0$ . 

Démonstration Par hypothèse, comme $f$ admet pour limite $y_{0}$ en $x_{0}$ , on a 

$$
\forall \varepsilon_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta_ {1} \Longrightarrow d _ {F} (f (x), y _ {0}) \leqslant \varepsilon_ {1}\right)\tag{3}
$$

et comme $g$ admet pour limite $\ell$ en $y_0$ , on a 

$$
\forall \varepsilon_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in F \quad \left(d _ {F} (y, y _ {0}) \leqslant \eta_ {2} \Longrightarrow d _ {G} (g (y), \ell) \leqslant \varepsilon_ {2}\right).\tag{4}
$$

Pour montrer que $g \circ f$ admet pour limite $\ell$ en $x_0$ , il faut montrer que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad (d _ {E} (x, x _ {0}) \leqslant \eta \Longrightarrow d _ {G} (g (f (x)), \ell) \leqslant \varepsilon).\tag{5}
$$

Soit $\varepsilon$ un réel strictement positif fixé, $x$ un élément de $E$ et $y = f(x)$ un élément de $F$ . D'après l'assertion (4) considérée avec $\varepsilon_2 = \varepsilon$ , il existe $\eta_2 \in \mathbb{R}_+^*$ tel que si $d_F(y, y_0) = d_F(f(x), y_0) \leqslant \eta_2$ alors $d_G(g(y), \ell) = d_G(g(f(x)), \ell) \leqslant \varepsilon$ . D'après l'assertion (3) considérée avec $\varepsilon_1 = \eta_2$ , il existe $\eta_1 \in \mathbb{R}_+^*$ tel que si $d(x, x_0) \leqslant \eta_1$ alors $d_F(f(x), y_0) \leqslant \eta_2$ . En combinant ces deux propriétés, on en déduit que si $x \in E$ est tel que $d_E(x, x_0) \leqslant \eta_1$ alors $d_G(g(f(x)), \ell) \leqslant \varepsilon$ . L'assertion (5) est démontrée. 

Un espace métrique n'étant pas nécessairement muni de lois de composition interne, il n'est pas possible d'énoncer de résultat sur la limite d'une somme ou d'un produit d'applications. Dans le cas d'un K-espace vectoriel normé, on dispose toutefois d'une loi somme et d'une loi de composition externe pour lesquelles il est possible de préciser le comportement vis à vis de la limite. 

Propriétés de la limite dans un espace vectoriel normé 

PROPOSITION 9.5 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{K}$ -espaces vectoriels normés, $D$ un sous-ensemble de $E$ et $f_1$ et $f_2$ deux applications de $D$ dans $F$ . Si $f_1$ et $f_2$ admettent pour limites respectives $\ell_1$ et $\ell_2$ en $x_0 \in \overline{D}$ , alors quels que soient $\lambda_1, \lambda_2$ dans $\mathbb{K}$ , l'application $\lambda_1 \cdot f_1 + \lambda_2 \cdot f_2$ admet une limite en $x_0 \in \overline{D}$ qui est $\lambda_1 \ell_1 + \lambda_2 \ell_2$ . 

Démonstration Supposons que les deux applications $f_1$ et $f_2$ de $D$ dans $F$ admettent pour limites respectives $\ell_1$ et $\ell_2$ en $\mathbf{x}_0 \in \overline{D}$ et notons $f = \lambda_1 \cdot f_1 + \lambda_2 \cdot f_2$ et $\ell = \lambda_1 \ell_1 + \lambda_2 \ell_2$ . Pour tout $\mathbf{x} \in D$ , on a $f(\mathbf{x}) = \lambda_1 f_1(\mathbf{x}) + \lambda_2 f_2(\mathbf{x})$ et en exploitant les propriétés de la norme, on obtient : 

$$
\begin{array}{r c l} \| f (\mathbf {x}) - \ell \| _ {F} & = & \| \lambda_ {1} (f _ {1} (\mathbf {x}) - \ell_ {1}) + \lambda_ {2} (f _ {2} (\mathbf {x}) - \ell_ {2}) \| _ {F} \\ & \leqslant & | \lambda_ {1} | \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} + | \lambda_ {2} | \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F}. \end{array}
$$

Commençons par supposer que $\lambda_1 \neq 0$ et $\lambda_2 \neq 0$ et considérons un réel strictement positif $\varepsilon$ ; d'après la définition 9.1 on a 

$$
\begin{array}{r l} \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} & \forall \mathbf {x} \in D \quad \big (\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {1} \implies \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} \leqslant \frac {1}{2 | \lambda_ {1} |} \varepsilon \big) \\ \text { et } \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} & \forall \mathbf {x} \in D \quad \big (\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {2} \implies \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} \leqslant \frac {1}{2 | \lambda_ {2} |} \varepsilon \big). \end{array}
$$

On en déduit que pour $\mathbf{x} \in D$ avec $d_E(\mathbf{x}, \mathbf{x}_0) \leqslant \eta$ où $\eta = \min(\eta_1, \eta_2)$ on a 

$$
\left| \lambda_ {1} \right| \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} + \left| \lambda_ {2} \right| \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} \leqslant \left| \lambda_ {1} \right| \frac {1}{2 \left| \lambda_ {1} \right|} \varepsilon + \left| \lambda_ {2} \right| \frac {1}{2 \left| \lambda_ {2} \right|} \varepsilon = \varepsilon .
$$

On a donc démontré que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \quad \left(\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta \right. \Longrightarrow \| f (\mathbf {x}) - \ell \| _ {F} \leqslant \varepsilon),
$$

autrement dit que $f = \lambda_1 \cdot f_1 + \lambda_2 \cdot f_2$ admet pour limite $\ell = \lambda_1 \ell_1 + \lambda_2 \ell_2$ en $\mathbf{x}_0 \in \overline{D}$ . Dans le cas où $\lambda_1 = 0$ et $\lambda_2 \neq 0$ et dans le cas où $\lambda_2 = 0$ et $\lambda_1 \neq 0$ , le raisonnement précédent s'adapte sans difficulté en ne considérant qu'une des deux majorations à chaque fois. Si $\lambda_1 = 0$ et $\lambda_2 = 0$ alors $f$ est l'application nulle; elle admet pour limite 0 en $\mathbf{x}_0$ qui est bien de la forme $\lambda_1 \ell_1 + \lambda_2 \ell_2$ . 

## Limite d'un produit dans une algèbre normée

Afin de pouvoir considérer, comme dans le cas des fonctions réelles de la variable réelle, la limite du produit de deux fonctions à valeurs dans un K-espace vectoriel normé, il faut pouvoir munir cet espace d'arrivée d'une loi de composition interne produit ×. Il n'est pas toujours possible de le faire. On est amené à définir la notion d'algèbre normée. 

DÉFINITION 9.3 (Algèbre normée)
✗ Un ensemble structure $^{(7)}$ (A, +, ·, ×) est qualifié d’algèbre sur un corps K (ou encore de K-algèbre) si
1. (A, +, ·) est un K-espace vectoriel,
2. (A, +, ×) est un anneau $^{(8)}$ ,
3. les lois · et × sont compatibles, i.e.
∀(λ, a, b) ∈ K × A $^{2}$ λ · (a × b) = (λ · a) × b = a × (λ · b).
✗ On appelle K-algèbre normée une algèbre sur le corps K pour laquelle le K-espace vectoriel (A, +, ·) est muni d’une norme N vérifiant :
∀(x, y) ∈ A $^{2}$ N(x × y) ≤ N(x) N(y). 

## Exemples

1. L'ensemble structuré $(\mathbb{R}, +, \times, \times)$ des nombres réels muni de l'addition $+$ et de la multiplication $\times$ des réels est une $\mathbb{R}$ -algèbre (les deux multiplications $\cdot$ et $\times$ coïncident). Muni de la valeur absolue, il s'agit d'une algèbre normée. 

2. Il n'y a pas de structure naturelle d'algèbre sur l'espace vectoriel $\mathbb{R}^3$ . Autrement dit, on ne sait pas construire une multiplication entre les vecteurs de $\mathbb{R}^3$ qui satisfasse la définition 9.3. 

3. L'ensemble $\mathcal{M}_{n}(\mathbb{R})$ des matrices carrées d'ordre $n\in\mathbb{N}^{*}$ à coefficients dans $\mathbb{R}$ est une $\mathbb{R}$ -algèbre lorsqu'on munit cet ensemble des lois $^{(9)}$ 

- addition de matrices (+), 

- multiplication d'une matrice par un réel ( $\cdot$ ), 

- produit de matrices (×). 

Si on munit $\mathcal{M}_{n}(\mathbb{R})$ de la norme de Schur, on dispose d'une algèbre normée puisque $^{(10)}$ 

$$
\forall (A, B) \in \mathcal {M} _ {n} (\mathbb {K}) ^ {2} \quad \| A \times B \| _ {s} \leqslant \| A \| _ {s} \| B \| _ {s}.
$$

4. L'ensemble $\mathcal{B}(X,\mathbb{K})$ , des applications bornées sur l'ensemble $X$ et à valeurs dans $\mathbb{K}$ , muni de l'addition et de la multiplication entre fonctions (les deux multiplication $\cdot$ et $\times$ coïncidant) est une $\mathbb{K}$ -algèbre. Si on munit $\mathcal{B}(X,\mathbb{K})$ de la norme infinie, on dispose d'une algèbre normée puisque $^{(11)}$ pour tous $f,g\in\mathcal{B}(X,\mathbb{K})$ , on a $\|f\times g\|_{\infty}\leqslant\|f\|_{\infty}\|\|g\|_{\infty}$ . 

PROPOSITION 9.6 Soient $(E, \| \cdot \|_E)$ un $\mathbb{K}$ -espace vectoriel normé, $(F, \| \cdot \|_F)$ une $\mathbb{K}$ -algèbre normée, $D$ un sous-ensemble de $E$ et $f_1$ et $f_2$ deux applications de $D$ dans $F$ . Si $f_1$ et $f_2$ admettent pour limite respective $\ell_1$ et $\ell_2$ en $\mathbf{x}_0 \in \overline{D}$ , alors l'application $\mathbf{x} \in E \mapsto f_1(\mathbf{x}) \times f_2(\mathbf{x}) \in F$ admet une limite en $\mathbf{x}_0 \in \overline{D}$ qui est $\ell_1 \times \ell_2$ . 

Démonstration Pour tout $x \in D$ , en utilisant les propriétés de la norme d'algèbre, on obtient : 

$$
\begin{array}{r c l} \| f _ {1} (\mathbf {x}) \times f _ {2} (\mathbf {x}) - \ell_ {1} \times \ell_ {2} \| _ {F} & = & \| f _ {1} (\mathbf {x}) \times (f _ {2} (\mathbf {x}) - \ell_ {2}) + \ell_ {2} \times (f _ {1} (\mathbf {x}) - \ell) \| _ {F} \\ & \leqslant & \| f _ {1} (\mathbf {x}) \| _ {F}   \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} + \| \ell_ {2} \| _ {F}   \| f _ {1} (\mathbf {x}) - \ell \| _ {F}. \end{array}
$$

Par ailleurs, $\| f_1(\mathbf{x})\| _F = \| (f_1(\mathbf{x}) - \ell_1) + \ell_1\| _F\leqslant \| f_1(\mathbf{x}) - \ell_1\| _F + \| \ell_1\| _F.$ En combinant ces deux majorations, on obtient: 

$$
\begin{array}{r l} 0 \leqslant & \| f _ {1} (\mathbf {x}) \times f _ {2} (\mathbf {x}) - \ell_ {1} \times \ell_ {2} \| _ {F} \leqslant \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} \\ & + \| \ell_ {2} \| _ {F} \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} + \| \ell_ {1} \| _ {F} \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F}. \end{array}\tag{6}
$$

Supposons que $\ell_1 \neq 0$ et que $\ell_2 \neq 0$ . Pour montrer que $f_1 \times f_2$ admet pour limite $\ell_1 \times \ell_2$ en $\mathbf{x}_0$ , il faut montrer que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \quad \left(\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta \Longrightarrow \| f _ {1} (\mathbf {x}) f _ {2} (\mathbf {x}) - \ell_ {1} \ell_ {2} \| _ {F} \leqslant \varepsilon\right).
$$

Considérons un réel strictement positif $\varepsilon$ ; Comme $f_{1}$ admet pour limite $\ell_{1}$ en $\mathbf{x}_{0}$ , on a 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \quad \left(\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {1} \Longrightarrow \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} \leqslant \frac {\varepsilon}{3 \| \ell_ {2} \| _ {F}}\right)
$$

$$
\text { et } \quad \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \qquad \big (\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {2} \Longrightarrow \| f _ {1} (\mathbf {x}) - \ell_ {1} \| _ {F} \leqslant \sqrt {\varepsilon / 3} \big).
$$

Et comme $f_{2}$ admet pour limite $\ell_{2}$ en $\mathbf{x}_{0}$ , on a 

$$
\exists \eta_ {3} \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \quad \left(\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {3} \Longrightarrow \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} \leqslant \frac {\varepsilon}{3 \| \ell_ {1} \| _ {F}}\right)
$$

$$
\text {et} \quad \exists \eta_ {4} \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \qquad \big (\| \mathbf {x} - \mathbf {x} _ {0} \| _ {E} \leqslant \eta_ {4} \Longrightarrow \| f _ {2} (\mathbf {x}) - \ell_ {2} \| _ {F} \leqslant \sqrt {\varepsilon / 3} \big).
$$

Posons $\eta = \min\{\eta_1, \eta_2, \eta_3, \eta_4\}$ et prenons $\mathbf{x} \in B(\mathbf{x}_0, \eta) \cap D$ . D'après la majoration (6), on déduit des assertions précédentes que 

$$
\| f _ {1} (\mathbf {x}) f _ {2} (\mathbf {x}) - \ell_ {1} \ell_ {2} \| _ {F} \leqslant \sqrt {\frac {\varepsilon}{3}} \sqrt {\frac {\varepsilon}{3}} + \| \ell_ {2} \| _ {F} \frac {\varepsilon}{3 \| \ell_ {2} \| _ {F}} + \| \ell_ {1} \| _ {F} \frac {\varepsilon}{3 \| \ell_ {1} \| _ {F}} = \varepsilon .
$$

On a donc établi que pour tout réel strictement positif $\varepsilon$ , il existait un réel strictement positif $\eta$ tel que pour tout réel $\mathbf{x} \in D$ , 

$$
\left\| \mathbf {x} - \mathbf {x} _ {0} \right\| _ {E} \leqslant \eta \Longrightarrow \left\| f _ {1} (\mathbf {x}) \times f _ {2} (\mathbf {x}) - \ell_ {1} \times \ell_ {2} \right\| _ {F} \leqslant \varepsilon .
$$

D'après la définition 9.1, cela signifie que la fonction $f_1 \times f_2$ admet pour limite $\ell_1 \times \ell_2$ en $\mathbf{x}_0$ . Pour démontrer le résultat, dans le cas où $\ell_1$ ou $\ell_2$ est nul, il est nécessaire d'adapter légèrement la démonstration précédente en ne considérant que les majorations utiles. 

## Applications bornées

DÉFINITION 9.4 Soient X un ensemble et $(F, d_{F})$ un espace métrique. Une application f de X dans F est dite bornée si l'ensemble $f(X)$ est borné dans F, i.e. $si^{(12)}$ 

$$
\exists y _ {0} \in F \quad \exists M \in \mathbb {R} ^ {+} \quad \forall x \in X \quad d _ {F} (f (x), y _ {0}) \leqslant M.
$$

Remarque Si $F$ est un $\mathbb{K}$ -espace vectoriel muni de la norme $N_{F}$ alors une application $f$ de $X$ dans $F$ est bornée si 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall x \in X \quad N _ {F} (f (x)) \leqslant M.
$$

Cette assertion est obtenu en prenant dans la définition 9.4 pour $y_0$ le vecteur nul $\mathbf{0}_F$ . 

PROPOSITION 9.7 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . Si $f$ admet une limite en $x_0 \in D$ alors $f$ est bornée au voisinage de $x_0$ . 

Démonstration Notons $\ell\in F$ la limite de $f$ en $x_{0}$ ; d'après la définition 9.1 considérée avec $\varepsilon=1$ , on a : 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad (d _ {E} (x, x _ {0}) \leqslant \eta \implies d _ {F} (f (x), \ell) \leqslant 1).
$$

En introduisant l'ensemble $V = \{x \in D; d_E(x, x_0) \leqslant \eta\} = \overline{B}(x_0, \eta) \cap D$ qui est un voisinage de $x_0$ , l'assertion précédente indique que pour tout $x \in V$ on a $d_F(f(x), \ell) \leqslant 1$ . L'application $f$ est donc bornée sur $V$ . 

## 9.1.2 Continuité d'une fonction

Soient $f$ une application de $D$ dans $F$ et $x_0$ un élément de $D$ . Lorsque la limite en $x_0$ de $f$ est égale à $f(x_0)$ , on dit que $f$ est continue en $x_0$ . Plus précisément, on a la définition suivante. 

DÉFINITION 9.5 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . 

$\times$ On dit que $f$ est continue en $x_0 \in D$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \implies d _ {F} (f (x), f (x _ {0})) \leqslant \varepsilon\right).
$$

✗ On dit que f est continue sur D si pour tout $x_{0} \in D$ , f est continue en $x_{0}$ . 

Étant donné deux espaces métriques $(E, d_E)$ et $(F, d_F)$ , on note $\mathcal{C}^0(D, F)$ l'ensemble des applications continues de $D$ dans $F$ où $D$ est un sous-ensemble de $E$ . 

## Remarques

1. D'après la définition 9.1, une application $f$ de $D$ dans $F$ est continue en $x_0 \in D$ si $\lim_{\substack{x \to x_0 \\ x \in D}} d_F(f(x), f(x_0)) = 0$ . 

2. La propriété de continuité d'une application de E dans F n'est pas modifiée si l'on change les distances sur E et sur F par des distances équivalentes ${}^{(13)}$ . 

3. Si $f$ n'est pas continue en $x_0$ , on dit que $f$ est discontinue en $x_0$ . Cela se traduit par : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in D \quad \left(d _ {E} (x, x _ {0}) \leqslant \eta \quad \text { et } \quad d _ {F} (f (x), f (x _ {0})) > \varepsilon\right).
$$

4. Dans le cas où $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ sont deux $\mathbb{K}$ -espaces vectoriels normés, la définition 9.5 indique qu'une application $f$ d'un sous-ensemble $D$ de $E$ à valeurs dans $F$ est continue en $x_0 \in \overline{D}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in D \quad \left(\| x - x _ {0} \| _ {E} \leqslant \eta \implies \| f (x) - f (x _ {0}) \| _ {F} \leqslant \varepsilon\right).
$$

Par ailleurs, dans le cas où les K-espaces vectoriels sont de dimension finie, toutes les normes étant équivalentes, en pratique on choisit celle pour laquelle l'assertion précédente est la plus aisée à établir. 

## Exemples

1. Toute application constante de $E$ dans $F$ est continue sur $E$ puisque pour tous $\varepsilon \in \mathbb{R}_{+}^{*}$ et $(x, x_{0}) \in E^{2}$ on a $d_{F}(f(x), f(x_{0})) = 0 \leqslant \varepsilon$ . 

2. Montrons que l'application $f: (x_{1}, x_{2}) \in \mathbb{K}^{2} \mapsto x_{1} + x_{2} \in \mathbb{K}$ où $\mathbb{K}$ est muni de la distance usuelle et $\mathbb{K}^{2}$ de la distance subordonnée à la norme infinie $(x_{1}, x_{2}) \in \mathbb{K}^{2} \mapsto \max(|x_{1}|, |x_{2}|)$ , notée $\|\cdot\|_{\infty}$ , est une application continue. Soit $\mathbf{y} = (y_{1}, y_{2}) \in \mathbb{K}^{2}$ ; on a pour tout $\mathbf{x} = (x_{1}, x_{2}) \in \mathbb{K}^{2}$ 

$$
\begin{array}{r c l} | f (x _ {1}, x _ {2}) - f (y _ {1}, y _ {2}) | & = & | x _ {1} - y _ {1} + x _ {2} - y _ {2} | \leqslant | x _ {1} - y _ {1} | + | x _ {2} - y _ {2} | \\ & \leqslant & 2 \| \mathbf {x} - \mathbf {y} \| _ {\infty}. \end{array}
$$

On en déduit que pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ , il existe un réel $\eta=\frac{1}{2}\varepsilon$ tel que pour tout $\mathbf{x}\in\mathbb{K}^{2}$ avec $\|\mathbf{x}-\mathbf{y}\|_{\infty}\leqslant\eta$ on ait 

$$
\left| f \left(x _ {1}, x _ {2}\right) - f \left(y _ {1}, y _ {2}\right) \right| \leqslant 2 \| \mathbf {x} - \mathbf {y} \| _ {\infty} \leqslant 2 \frac {1}{2} \varepsilon = \varepsilon .
$$

L'application $f$ est donc continue en $(y_{1},y_{2})\in\mathbb{K}^{2}$ pour tout $(y_{1},y_{2})\in\mathbb{K}^{2}$ . 

3. Munissons $E = \mathcal{C}^0([0,1],\mathbb{R})$ de la distance subordonnée à la norme de la convergence uniforme $f \in E \mapsto \sup_{x \in [0,1]} |f(x)|$ , notée $\| \cdot \|_\infty$ , et $\mathbb{R}$ de la distance usuelle. Montrons que l'application $f: \varphi \in E \mapsto \int_0^1 \cos(\varphi(x)) \, dx \in \mathbb{R}$ est une application continue sur $E$ . Il s'agit de montrer que pour tout $\varphi_0 \in E$ , l'application $f$ est continue en $\varphi_0$ , autrement dit d'établir pour $\varphi_0 \in E$ fixé l'assertion suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \varphi \in E \quad \left(\| \varphi - \varphi_ {0} \| _ {\infty} \leqslant \eta \implies | f (\varphi) - f (\varphi_ {0}) | \leqslant \varepsilon\right).
$$

Pour tout $\varphi \in E$ , on a 

$$
\begin{array}{c} | f (\varphi) - f (\varphi_ {0}) | = \left| \int_ {0} ^ {1} \big (\cos (\varphi (x)) - \cos (\varphi_ {0} (x)) \big) \mathrm{d} x \right| \\ \leqslant \int_ {0} ^ {1} | \cos (\varphi (x)) - \cos (\varphi_ {0} (x)) | \mathrm{d} x. \end{array}
$$

Pour tout $x \in [0,1]$ , le théorème des accroissements finis $^{(14)}$ appliqué à la fonction cosinus entre $\varphi(x)$ et $\varphi_0(x)$ indique qu'il existe un réel $c_x$ tel que 

$$
\cos (\varphi (x)) - \cos (\varphi_ {0} (x)) = (\varphi (x) - \varphi_ {0} (x)) \cos (c _ {x}).
$$

Comme la fonction cosinus est bornée par 1, on en déduit que 

$$
\begin{array}{l} | f (\varphi) - f (\varphi_ {0}) | \leqslant \int_ {0} ^ {1} | \varphi (x) - \varphi_ {0} (x)) | | \cos (c _ {x}) | \mathrm{d} x \leqslant \int_ {0} ^ {1} | \varphi (x) - \varphi_ {0} (x) | \mathrm{d} x \\ \leqslant \int_ {0} ^ {1} \sup _ {y \in [ 0, 1 ]} | \varphi (y) - \varphi_ {0} (y) | \mathrm{d} x = \| \varphi - \varphi_ {0} \| _ {\infty}. \end{array}
$$

Ainsi, pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ , en prenant $\eta = \varepsilon$ on a pour tout $\varphi \in E$ tel que $\| \varphi - \varphi_{0} \|_{\infty} \leqslant \eta$ la majoration $|f(\varphi) - f(\varphi_{0})| \leqslant \varepsilon$ . L'assertion est démontrée et on peut en conclure que $f$ est continue sur $E$ . 

4. Soit $E$ le sous-espace vectoriel de $\mathcal{C}^{1}([0,1],\mathbb{R})$ formé des fonctions s'annulant en 0. On considère sur cet espace les deux normes $^{(15)}$ 

$$
N _ {1}: f \in E \mapsto \sup _ {x \in [ 0, 1 ]} | f (x) | \quad \text { et } \quad N _ {2}: f \in E \mapsto \sup _ {x \in [ 0, 1 ]} | f ^ {\prime} (x) |.
$$

Montrons que l'application identité de $E$ muni de la norme $N_{2}$ , dans $E$ muni de la norme $N_{1}$ est continue. Il s'agit de montrer que pour tout $f_{0} \in E$ , l'identité est continue en $f_{0}$ , c'est-à-dire d'établir pour $f_{0} \in E$ fixé l'assertion suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall f \in E \quad \left(N _ {2} (f - f _ {0}) \leqslant \eta \implies N _ {1} (f - f _ {0}) \leqslant \varepsilon\right).
$$

Pour tout $x \in [0,1]$ , on a 

$$
f (x) = f (x) - f (0) = \int_ {0} ^ {x} f ^ {\prime} (t) \mathrm{d} t \quad \text {et} \quad f _ {0} (x) = f _ {0} (x) - f _ {0} (0) = \int_ {0} ^ {x} f _ {0} ^ {\prime} (t) \mathrm{d} t.
$$

On en déduit que 

$$
\begin{array}{l} | f (x) - f _ {0} (x) | = \left| \int_ {0} ^ {x} \left(f ^ {\prime} (t) - f _ {0} ^ {\prime} (t)\right) \mathrm{d} t \right| \leqslant \int_ {0} ^ {x} \left| f ^ {\prime} (t) - f _ {0} ^ {\prime} (t) \right| \mathrm{d} t \\ \leqslant \int_ {0} ^ {x} \sup _ {s \in [ 0, 1 ]} \left| f ^ {\prime} (s) - f _ {0} ^ {\prime} (s) \right| \mathrm{d} t = x \sup _ {s \in [ 0, 1 ]} \left| f ^ {\prime} (s) - f _ {0} ^ {\prime} (s) \right| \leqslant N _ {2} (f - f _ {0}). \end{array}
$$

On a donc $N_1(f - f_0) = \sup_{x \in [0,1]} |f(x) - f_0(x)| \leqslant N_2(f - f_0)$ . Ainsi, pour tout $\varepsilon \in \mathbb{R}_+^*$ , en prenant $\eta = \varepsilon$ on a pour tout $f \in E$ tel que $N_2(f - f_0) \leqslant \eta$ la majoration $N_1(f - f_0) \leqslant \varepsilon$ . L'assertion est démontrée et on peut en conclure que l'identité de $(E, N_2)$ dans $(E, N_1)$ est continue. 

Nous allons à présent montrer que l'application identité de $(E, N_{1})$ dans $(E, N_{2})$ n'est pas continue $^{(16)}$ en $0_{E}$ où $0_{E}$ désigne ici l'application nulle. Pour montrer la non-continuité de l'identité en $0_{E}$ , il faut montrer que 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists f \in E \quad (N _ {1} (f) \leqslant \eta \quad \text { et } \quad N _ {2} (f) > \varepsilon).
$$

Pour $\varepsilon = \frac{1}{2}$ et $\eta \in \mathbb{R}_{+}^{*}$ , considérons l'application $f: x \in [0,1] \mapsto \frac{1}{n} x^{n}$ où $n = 1 + \mathrm{E}(\eta^{-1})$ . Cette application est bien de classe $\mathcal{C}^{1}$ et prend la valeur 0 en 0. Elle vérifie $N_{1}(f) = \frac{1}{n} \leqslant \eta$ et $N_{2}(f) = 1 > \varepsilon$ . L'assertion est établie. L'application identité de $(E,N_{1})$ dans $(E,N_{2})$ n'est donc pas continue en 0. 

Comme par définition une application $f$ est continue en $x_0$ si elle admet pour limite $f(x_0)$ en $x_0$ , on déduit des propriétés de la limite énoncées dans la partie précédente un certain nombre de résultats concernant les applications continues. En particulier, d'après la proposition 9.7, une application continue sur un ensemble $D$ est bornée sur cet ensemble. On a également les propositions suivantes qui sont des corollaires des propositions 9.3 et 9.4 respectivement. 

PROPOSITION 9.8 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . Une condition nécessaire et suffisante pour que $f$ soit continue en $x_0 \in D$ est que pour toute suite $(u_n)_n$ d'éléments de $D$ convergeant vers $x_0$ , la suite de terme général $f(u_n)$ converge dans $(F, d_F)$ vers $f(x_0)$ . 

PROPOSITION 9.9 Soient $(E, d_E)$ , $(F, d_F)$ et $(G, d_G)$ trois espaces métriques, $f$ une application de $E$ dans $F$ et $g$ une application de $F$ dans $G$ . Si $f$ est continue en $x_0 \in E$ (resp. sur $E$ ) et que $g$ est continue en $y_0 = f(x_0)$ (resp. sur $F$ ) alors l'application composée $g \circ f$ est continue en $x_0$ (resp. sur $E$ ). 

Par ailleurs, dans le cas d'espaces vectoriels normés, on dispose de la propriété suivante qui est un corollaire de la proposition 9.5. 

PROPOSITION 9.10 Soient $(E, N_E)$ et $(F, N_F)$ deux $\mathbb{K}$ -espaces vectoriels normés, $D$ un sous-ensemble de $E$ et $f_1$ et $f_2$ deux applications de $D$ dans $F$ . Si $f_1$ et $f_2$ sont continues en $x_0 \in D$ (resp. sur $D$ ) alors quels que soient $\lambda_1, \lambda_2$ dans $\mathbb{K}$ l'application $\lambda_1 \cdot f_1 + \lambda_2 \cdot f_2$ est continue en $x_0 \in D$ (resp. sur $D$ ). 

Afin de pouvoir considérer du point de vue de la continuité le produit de deux fonctions à valeurs dans un espace vectoriel normé, il faut pouvoir munir l'espace d'arrivée d'une loi de composition interne produit ×, autrement dit considérer des algèbres normées. On a la proposition suivante qui est un corollaire de la proposition 9.6. 

PROPOSITION 9.11 Soient $(E, \| \cdot \|_E)$ un $\mathbb{K}$ -espace vectoriel normé, $(F, \| \cdot \|_F)$ une $\mathbb{K}$ -algèbre normée, $D$ un sous-ensemble de $E$ et $f_1$ et $f_2$ deux applications de $D$ dans $F$ . Si $f_1$ et $f_2$ sont continues en $\mathbf{x}_0 \in D$ (resp. sur $D$ ) alors l'application $f_1 \times f_2$ définie par $\mathbf{x} \in E \mapsto f_1(\mathbf{x}) \times f_2(\mathbf{x}) \in F$ est continue en $\mathbf{x}_0 \in D$ (resp. sur $D$ ). 

Exemple L'espace vectoriel $(\mathcal{M}_n(\mathbb{K}), +, \cdot)$ muni de la norme de Schur est une algèbre normée pour le produit entre matrices. L'application identité $M \in \mathcal{M}_n(\mathbb{K}) \mapsto M$ étant continue sur $\mathcal{M}_n(\mathbb{K})$ , on déduit de la proposition 9.11 en utilisant un raisonnement par récurrence que pour tout $k \in \mathbb{N}^*$ , l'application $M \in \mathcal{M}_n(\mathbb{K}) \mapsto M^k$ est continue sur $\mathcal{M}_n(\mathbb{K})$ . La proposition 9.10 permet alors d'affirmer que pour tout polynôme $P \in \mathbb{K}[X]$ l'application 

$$
M \in \mathcal {M} _ {n} (\mathbb {K}) \mapsto P (M) \in \mathcal {M} _ {n} (\mathbb {K})
$$

est continue sur $\mathcal{M}_n(\mathbb{K})$ . 

## Continuité de l'application déterminant

L'objet de cette partie est d'établir que l'application déterminant $^{(17)}$ d'ordre n par rapport à une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $R^n$ , qui est l'unique forme n-linéaire alternée $^{(18)}$ vérifiant $\det_{\mathcal{B}}(\mathbf{e}_1, \ldots, \mathbf{e}_n) = 1$ , est une application continue de $R^n \times \cdots \times R^n$ dans R. Rappelons que si $x_1, \ldots, x_n$ sont des vecteurs de $R^n$ alors 

$$
\det _ {\mathcal {B}} \left(\mathbf {x} _ {1}, \dots , \mathbf {x} _ {n}\right) = \sum_ {\sigma \in \mathfrak {S} _ {n}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {n} x _ {i j}\right)
$$

où $\mathfrak{S}_n$ désigne l'ensemble des permutations de $\{1,\ldots,n\}$ , $\varepsilon(\sigma)$ la signature de la permutation $\sigma$ et $(x_{1j},\ldots,x_{nj})$ les composantes du vecteur $\mathbf{x}_j$ dans la base $\mathcal{B}$ . Pour établir la continuité de l'application déterminant, nous allons avoir recours à l'inégalité de Hadamard. 

<table><tr><td>LEMME 9.1 (Inégalité de Hadamard)Le déterminant d&#x27;ordre n par rapport à une base <eq>\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)</eq> de <eq>\mathbb{R}^n</eq> des vecteurs <eq>\mathbf{x}_1, \ldots, \mathbf{x}_n</eq> vérifie<eq>|\det_{\mathcal{B}}(\mathbf{x}_1, \ldots, \mathbf{x}_n)| \leqslant \prod_{j=1}^{n} \| \mathbf{x}_j \|_2</eq>où <eq>\| \mathbf{x}_j \|_2</eq> désigne la norme euclidienne du vecteur <eq>\mathbf{x}_j</eq>.</td></tr></table>

Démonstration Procédons par disjonction de cas : si les vecteurs de la famille $(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})$ sont liés alors ${}^{(19)}\det_{\mathcal{B}}(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})=0$ ; la norme d'un vecteur étant un réel positif, l'inégalité est vraie. Intéressons-nous au cas où la famille $(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})$ est libre. S'agissant d'une famille libre de n vecteurs, elle forme ${}^{(20)}$ une base de $R^{n}$ . Nous savons par le théorème 8.1 que dans l'espace euclidien $R^{n}$ muni du produit scalaire canonique $\langle,\rangle$ il existe une base $\mathcal{B}_{o}=(\mathbf{u}_{1},\ldots,\mathbf{u}_{n})$ de $R^{n}$ qui est orthonormale. Cette base peut être construite par le procédé d'orthogonalisation de Schmidt; la matrice de passage $P=(p_{ij})_{i,j}\in\mathcal{M}_{n}(\mathbb{R})$ de la base orthogonale $B_{o}$ à la base $\mathcal{B}_{\mathbf{x}}=(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})$ est une matrice triangulaire. On a ${}^{(21)}\det(P)=\prod_{i=1}^{n}p_{ii}$ et compte tenu de l'inégalité de Cauchy-Schwarz ${}^{(22)}$ , 

$$
\left| p _ {i i} \right| = \left| \left\langle \mathbf {x} _ {i}, \mathbf {u} _ {i} \right\rangle \right| \leqslant \left\| \mathbf {x} _ {i} \right\| _ {2} \left\| \mathbf {u} _ {i} \right\| _ {2} = \left\| \mathbf {x} _ {i} \right\| _ {2}.
$$

Notons A la matrice représentant l'identité relativement aux bases $\mathcal{B}_{\mathbf{x}}$ et $\mathcal{B}$ , autrement dit $^{(23)}$ la matrice de passage de $\mathcal{B}$ à $\mathcal{B}_{\mathbf{x}}$ , et par B la matrice représentant l'identité relativement aux bases $\mathcal{B}_{o}$ et $\mathcal{B}$ , autrement dit la matrice de passage de $\mathcal{B}$ à $\mathcal{B}_{o}$ . La matrice B est orthogonale $^{(24)}$ ; son déterminant vaut donc $^{(25)}$ 1 ou $-1$ . La formule de changement de base $^{(26)}$ 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\mathbf {x}}, \mathcal {B}} (\mathrm{id}) = \operatorname{Mat} _ {\mathcal {B} _ {o}, \mathcal {B}} (\mathrm{id}) \times \operatorname{Mat} _ {\mathcal {B} _ {o}, \mathcal {B} _ {o}} (\mathrm{id}) \times \operatorname{Mat} _ {\mathcal {B} _ {\mathbf {x}}, \mathcal {B} _ {o}} (\mathrm{id})
$$

indique que $\mathrm{A} = \mathrm{B} \times \mathrm{P}$ . On en déduit que 

$$
| \det _ {\mathcal {B}} (\mathbf {x} _ {1}, \dots , \mathbf {x} _ {n}) | = | \det (A) | = | \det (B) | \times | \det (P) | = \prod_ {i = 1} ^ {n} | p _ {i i} | \leqslant \prod_ {i = 1} ^ {n} \| \mathbf {x} _ {i} \| _ {2}.
$$

L'inégalité d'Hadamard est démontrée. 

Munissons $\mathbb{R}^{n}\times\cdots\times\mathbb{R}^{n}$ de la distance produit associée à la norme euclidienne sur $\mathbb{R}^{n}$ , voir p. 364, et $\mathbb{R}$ de la distance usuelle. Comme le déterminant du $n$ -uplet $(\mathbf{0},\ldots,\mathbf{0})$ est 0, l'inégalité d'Hadamard, combinée au théorème d'encadrement, indique que l'application déterminant est continue en $(\mathbf{0},\ldots,\mathbf{0})$ . Plus généralement, on montre en utilisant l'inégalité d'Hadamard et le fait que l'application déterminant d'ordre $n$ est une forme $n$ -linéaire que l'application déterminant d'ordre $n$ est une application continue sur $\mathbb{R}^{n}\times\cdots\times\mathbb{R}^{n}$ . 

PROPOSITION 9.12 L'application déterminant d'ordre n est une application continue de $\mathbb{R}^{n}\times\cdots\times\mathbb{R}^{n}$ dans $\mathbb{R}$ . 

Démonstration Pour montrer que l'application déterminant d'ordre n par rapport à une base B de $R^{n}$ 

$$
\det: \left(\mathbf {x} _ {1}, \dots , \mathbf {x} _ {n}\right) \in \mathbb {R} ^ {n} \times \dots \times \mathbb {R} ^ {n} \longmapsto \sum_ {\sigma \in \mathfrak {S} _ {n}} \left(\varepsilon (\sigma) \prod_ {i = 1} ^ {n} x _ {i j}\right),
$$

où $(x_{1j},\ldots ,x_{nj})$ désignent les composantes du vecteur $\mathbf{x}_j$ dans la base $\mathcal{B}$ , est une application continue de $E = \mathbb{R}^n\times \dots \times \mathbb{R}^n$ dans $\mathbb{R}$ , il faut montrer que pour tout $(\mathbf{a}_1,\ldots ,\mathbf{a}_n)\in E$ , l'application det $_{\mathcal{B}}$ est continue en $(\mathbf{a}_1,\ldots ,\mathbf{a}_n)$ , i.e. que la quantité $\Delta (\mathbf{x}_1,\ldots ,\mathbf{x}_n) = \det (\mathbf{x}_1,\ldots ,\mathbf{x}_n) - \det (\mathbf{a}_1,\ldots ,\mathbf{a}_n)$ tend vers 0 quand $(\mathbf{x}_1,\ldots ,\mathbf{x}_n)$ tend vers $(\mathbf{a}_1,\ldots ,\mathbf{a}_n)$ . Soit $(\mathbf{a}_1,\ldots ,\mathbf{a}_n)\in E$ ; pour tout $(\mathbf{x}_1,\ldots ,\mathbf{x}_n)\in E$ on a: 

$$
\begin{array}{l} \Delta (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) = \det (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) - \det (\mathbf {a} _ {1}, \mathbf {x} _ {2}, \ldots , \mathbf {x} _ {n}) + \det (\mathbf {a} _ {1}, \mathbf {x} _ {2}, \ldots , \mathbf {x} _ {n}) \\ \quad - \det (\mathbf {a} _ {1}, \mathbf {a} _ {2}, \mathbf {x} _ {3}, \ldots , \mathbf {x} _ {n}) + \det (\mathbf {a} _ {1}, \mathbf {a} _ {2}, \mathbf {x} _ {3}, \ldots , \mathbf {x} _ {n}) - \det (\mathbf {a} _ {1}, \mathbf {a} _ {2}, \mathbf {a} _ {3}, \mathbf {x} _ {4}, \ldots , \mathbf {x} _ {n}) \\ \quad + \dots + \det (\mathbf {a} _ {1}, \ldots , \mathbf {a} _ {n - 1}, \mathbf {x} _ {\mathbf {n}}) - \det (\mathbf {a} _ {1}, \ldots , \mathbf {a} _ {n}). \end{array}
$$

En utilisant le fait que le déterminant est une forme n-linéaire alternée, il vient 

$$
\begin{array}{l} \Delta (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) = \det (\mathbf {x} _ {1} - \mathbf {a} _ {1}, \mathbf {x} _ {2}, \ldots , \mathbf {x} _ {n}) + \det (\mathbf {a} _ {1}, \mathbf {x} _ {2} - \mathbf {a} _ {2}, \mathbf {x} _ {3}, \ldots , \mathbf {x} _ {n}) \\ + \dots + \det (\mathbf {a} _ {1}, \ldots , \mathbf {a} _ {n - 2}, \mathbf {x} _ {n - 1} - \mathbf {a} _ {n - 1}, \mathbf {x} _ {n}) + \det (\mathbf {a} _ {1}, \ldots , \mathbf {a} _ {n - 1}, \mathbf {x} _ {n} - \mathbf {a} _ {n}). \end{array}
$$

En utilisant l'inégalité triangulaire puis l'inégalité d'Hadamard, on obtient : 

$$
\begin{array}{l l l} | \Delta (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) | & = & \left| \sum_ {i = 1} ^ {n} \det (\mathbf {a} _ {1}, \ldots , \mathbf {a} _ {i - 1}, \mathbf {x} _ {i} - \mathbf {a} _ {i}, \mathbf {x} _ {i + 1}, \ldots , \mathbf {x} _ {n}) \right| \\ & \leqslant & \sum_ {i = 1} ^ {n} \left(\| \mathbf {x} _ {i} - \mathbf {a} _ {i} \| _ {2} \prod_ {j = 1} ^ {i - 1} \| \mathbf {a} _ {\mathbf {j}} \| _ {2} \prod_ {j = i + 1} ^ {n} \| \mathbf {x} _ {\mathbf {j}} \| _ {2}\right). \end{array}
$$

Le théorème d'encadrement permet de conclure que la limite quand $(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})$ tend vers $(\mathbf{a}_{1},\ldots,\mathbf{a}_{n})$ de $\det(\mathbf{x}_{1},\ldots,\mathbf{x}_{n})$ vaut $\det(\mathbf{a}_{1},\ldots,\mathbf{a}_{n})$ , ce qui signifie que l'application det est continue en $(\mathbf{a}_{1},\ldots,\mathbf{a}_{n})$ . La proposition est démontrée. □ 

## Remarques

1. Plus généralement, on montre que toute forme $n$ -linéaire $^{(27)}$ sur $E = E_1 \times \cdots \times E_n$ continue en $\mathbf{0}_E$ est continue sur $E$ . 

2. Le déterminant d'une matrice $A \in \mathcal{M}_{n}(\mathbb{R})$ étant défini comme le déterminant dans la base canonique de $\mathbb{R}^{n}$ de ses $n$ vecteurs colonnes, la proposition 9.12 indique que l'application qui à une matrice associe son déterminant est continue sur $\mathcal{M}_{n}(\mathbb{R})$ . 

3. La proposition 9.12 a été démontrée pour le déterminant d'ordre n par rapport à une base $\mathcal{B} = (\mathbf{e}_{1}, \ldots, \mathbf{e}_{n})$ de $R^{n}$ compte tenu du fait que l'inégalité d'Hadamard a été établie pour des vecteurs de $R^{n}$ (on utilise des résultats concernant les espaces euclidiens). La propriété de continuité de l'application déterminant est toutefois encore vraie pour des vecteurs de $C^{n}$ et peut être établie par une approche analogue à celle présentée ici en exploitant les propriétés des espaces dits « hermitiens ». 

## Applications définies sur un produit d'espaces métriques

Soient $(F, d_F)$ et $(E_1, d_1), \ldots, (E_p, d_p)$ des espaces métriques $(p \in \mathbb{N}^*)$ . On munit l'espace produit $E = E_1 \times \cdots \times E_p$ d'une des distances $d_E$ définies par : 

$$
(x, y) \in E ^ {2} \quad \longmapsto \quad \max (d _ {1} (x _ {1}, y _ {1}), \ldots , d _ {p} (x _ {p}, y _ {p})),\tag{7}
$$

$$
(x, y) \in E ^ {2} \quad \longmapsto \quad d _ {1} (x _ {1}, y _ {1}) + \dots + d _ {p} (x _ {p}, y _ {p}),\tag{8}
$$

$$
(x, y) \in E ^ {2} \longmapsto \sqrt {d _ {1} (x _ {1} , y _ {1}) ^ {2} + \cdots + d _ {p} (x _ {p} , y _ {p}) ^ {2}},\tag{9}
$$

où $x = (x_{1}, \ldots, x_{p})$ et $y = (y_{1}, \ldots, y_{p})$ . Ces distances sont équivalentes, voir p. 356. 

PROPOSITION 9.13 Pour tout $k \in \{1, \ldots, p\}$ , la $k$ -ème fonction de projection $p_k : (x_1, \ldots, x_p) \in E \mapsto x_k \in E_k$ est une application continue sur $E$ . 

Démonstration Considérons sur l'espace produit $E = E_{1} \times \cdots \times E_{p}$ la distance $\delta$ définie par la relation (7). Pour montrer que l'application $p_{k}$ est continue sur E pour tout $k \in \{1, \ldots, p\}$ , il faut montrer pour tout $y \in E$ l'assertion suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad (\delta (x, y) \leqslant \eta \implies d _ {k} (p _ {k} (x), p _ {k} (y)) \leqslant \varepsilon).
$$

Soit $y = (y_{1}, \ldots, y_{p})$ un élément quelconque de $E$ ; pour tout $x = (x_{1}, \ldots, x_{p}) \in E$ on a 

$$
d _ {k} \left(p _ {k} (x), p _ {k} (y)\right) = d _ {k} \left(x _ {k}, y _ {k}\right) \leqslant \max \left(d _ {1} \left(x _ {1}, y _ {1}\right), \dots , d _ {p} \left(x _ {p}, y _ {p}\right)\right) = \delta (x, y).
$$

On en déduit que pour tout réel $\varepsilon \in \mathbb{R}_{+}^{*}$ , il existe un réel $\eta \in \mathbb{R}_{+}^{*}$ (il suffit de prendre $\eta = \varepsilon$ ) tel que pour tout $x \in E$ si $\delta(x, y) \leqslant \eta$ alors $d_{k}(p_{k}(x), p_{k}(y)) \leqslant \varepsilon$ . L'application $p_{k}$ est continue en $y$ pour tout $y \in E$ . On en conclut que pour tout $k \in \{1, \ldots, p\}$ , l'application $p_{k}$ est continue sur $E$ . 

## DÉFINITION 9.6 (Applications partielles)

Soient D un sous-ensemble de l'espace produit $E_{1} \times \cdots \times E_{p}$ , f une application de D dans F et $a = (a_{1}, \ldots, a_{p})$ un élément de U. Pour tout entier i avec $1 \leqslant i \leqslant p$ , on appelle i-ième application partielle de f en a l'application 

$$
x _ {i} \in D _ {i} \longmapsto f (a _ {1}, \dots , a _ {i - 1}, x _ {i}, a _ {i + 1}, \dots , a _ {p}) \in F
$$

définie sur $D_{i} = \{x_{i}\in E_{i};(a_{1},\ldots ,a_{i - 1},x_{i},a_{i + 1},\ldots ,a_{n})\in D\} .$ 

## Exemples

1. La i-ième application partielle de $f:(x_{1},\ldots,x_{n})\in\mathbb{R}^{n}\mapsto x_{1}+\cdots+x_{n}$ en $a=(0,\ldots,0)$ est $\phi_{a,i}:x_{i}\in\mathbb{R}\mapsto x_{i}$ . La i-ième application partielle de f en $a=(1,\ldots,1)$ est $\phi_{a,i}:x_{i}\in\mathbb{R}\mapsto(n-1)+x_{i}$ . 

2. L'application $f: (x_1, x_2) \in \mathbb{R}^2 \longmapsto \left\{ \begin{array}{ll} \frac{x_1 x_2}{x_1^2 + x_2^2} & \text{si } (x_1, x_2) \neq (0, 0) \\ 1 & \text{si } (x_1, x_2) = (0, 0) \end{array} \right.$ 

admet pour applications partielles en $a = (0,0)$ les applications 

$$
\phi_ {a, 1}: x _ {1} \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 0 & \text {si} x _ {1} \neq 0 \\ 1 & \text {si} x _ {1} = 0 \end{array} \right. \quad \text {et} \quad \phi_ {a, 2}: x _ {2} \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} 0 & \text {si} x _ {2} \neq 0 \\ 1 & \text {si} x _ {2} = 0 \end{array} \right..
$$

3. Notons U la matrice de $\mathcal{M}_n(\mathbb{K})$ dont tous les coefficients valent 1. L'application $f: (\mathrm{A}, \mathrm{B}) \in \mathcal{M}_n(\mathbb{K})^2 \mapsto \mathrm{A} \times \mathrm{B} - \mathrm{B} \times \mathrm{A}$ , appelée commutateur de A et B, admet pour première application partielle en (U, I) où $\mathrm{I} \in \mathcal{M}_n(\mathbb{K})$ désigne la matrice identité, l'application $\mathrm{A} \in \mathcal{M}_n(\mathbb{K}) \mapsto 0$ où $0 \in \mathcal{M}_n(\mathbb{K})$ désigne l'application nulle. La seconde application partielle en (U, I) est l'application $\mathrm{B} \in \mathcal{M}_n(\mathbb{K}) \mapsto \left( \sum_{k=1}^{n} (b_{kj} - b_{ik}) \right)_{ij}$ . 

PROPOSITION 9.14 Soient $(E, d_E)$ dans $(F, d_F)$ deux espaces métriques, $f$ une application de $E$ dans $F$ et $a = (a_1, \ldots, a_p)$ un élément de $E$ . Si $f$ est continue en a alors pour tout entier $i$ avec $1 \leqslant i \leqslant p$ , la $i$ -ième application partielle de $f$ en a est continue en $a_i$ . 

Démonstration Supposons que $f$ soit continue en $a$ ; on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad (d _ {E} (x, a) \leqslant \eta \implies d _ {F} (f (x), f (a)) \leqslant \varepsilon).\tag{10}
$$

Considérons un entier $i$ avec $1 \leqslant i \leqslant p$ . L'assertion précédente étant vraie pour tout élément $x = (x_1, \ldots, x_p)$ de $E$ , elle est vraie pour les éléments de $E$ de la forme $\tilde{x} = (a_1, \ldots, a_{i-1}, x_i, a_{i+1}, \ldots, a_p)$ où $x_i$ désigne un élément de $E_i$ . Désignons par $\phi_{a,i}$ la $i$ -ième application partielle de $f$ en $a$ . La distance $d_E$ étant l'une des distances définies par les relations (7) à (9), on a d'une part $d_E(\tilde{x}, a) = d_i(x_i, a_i)$ et d'après la définition de la $i$ -ième application partielle de $f$ en $a$ , on a d'autre part : 

$$
f (\tilde {x}) = f (a _ {1}, \dots , a _ {i - 1}, x _ {i}, a _ {i + 1}, \dots , a _ {p}) = \phi_ {a, i} (x _ {i})
$$

avec $f(a) = \phi_{a,i}(a_i)$ . L'assertion (10) implique donc que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x _ {i} \in E _ {i} \quad (d _ {i} (x _ {i}, a _ {i}) \leqslant \eta \implies d _ {F} (\phi_ {a, i} (x _ {i}), \phi_ {a, i} (a _ {i})) \leqslant \varepsilon).
$$

D'après la définition 9.5, cela signifie que $\phi_{a,i}$ est continue en $a_i$ . 

La proposition 9.14 n'admet pas de réciproque : toutes les applications partielles de $f$ en $a$ peuvent être continues sans que $f$ soit continue en $a$ . Par exemple, l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{l l} \frac {x _ {1} x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

n'est pas continue en $(0,0)$ (voir les exemples de la p. 537) alors que les deux applications partielles en $(0,0)$ le sont (les deux applications partielles $\phi_{(0,0),1}$ et $\phi_{(0,0),2}$ sont toutes deux égales à l'application nulle). 

D'un point de vue pratique, la proposition 9.14 est souvent utilisée sous sa forme contraposée pour montrer qu'une application $f$ définie sur un espace produit $E = E_{1} \times \ldots \times E_{p}$ n'est pas continue en $a = (a_{1}, \ldots, a_{p}) \in E$ : si l'une des applications partielles de $f$ en $a$ , disons la $i$ -ème, n'est pas continue en $a_{i}$ alors $f$ n'est pas continue en $a$ . Par exemple, l'application : 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{l l} \frac {x _ {1} + x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

n'est pas continue en $(0,0)$ car la première application partielle en 0 qui est l'application $\phi_{(0,0),1}$ définie par $\phi_{(0,0),1}(x_1) = 1 / x_1$ si $x_1 \neq 0$ et $\phi_{(0,0),1}(0) = 0$ n'est pas continue en $x_1 = 0$ . 

## Applications à valeurs dans un produit d'espaces métriques

Soient $(E, d_E)$ , $(F_1, d_1), \ldots, (F_q, d_q)$ des espaces métriques et $F = F_1 \times \ldots \times F_q$ l'espace produit muni de l'une des distances $d_F$ définies par : 

$$
(x, y) \in F ^ {2} \longmapsto \max (d _ {1} (x _ {1}, y _ {1}), \ldots , d _ {q} (x _ {q}, y _ {q})),\tag{11}
$$

$$
(x, y) \in F ^ {2} \quad \longmapsto \quad d _ {1} (x _ {1}, y _ {1}) + \dots + d _ {q} (x _ {q}, y _ {q}),\tag{12}
$$

$$
(x, y) \in F ^ {2} \longmapsto \sqrt {d _ {1} (x _ {1} , y _ {1}) ^ {2} + \cdots + d _ {q} (x _ {q} , y _ {q}) ^ {2}},\tag{13}
$$

où $x = (x_{1}, \ldots, x_{q})$ et $y = (y_{1}, \ldots, y_{q})$ . Ces distances sont équivalentes. 

PROPOSITION 9.15 L'application $f: x \in E \mapsto (f_1(x), \ldots, f_q(x)) \in F$ est continue en $a \in E$ si et seulement si pour tout entier $i$ avec $1 \leqslant i \leqslant p$ , l'application $f_i$ de $E$ dans $F_i$ est continue en $a$ . 

Démonstration Considérons sur l'espace produit $F = F_{1} \times \ldots \times F_{q}$ la distance $d_{F}$ définie par la relation (11). L'application $f$ est continue en $a$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad (d _ {E} (x, a) \leqslant \eta \implies d _ {F} (f (x), f (a)) \leqslant \varepsilon).
$$

Puisque $d_F(f(x), f(a)) = \max(d_1(f_1(x), f_1(a)), \ldots, d_q(f_q(x), f_q(a)))$ , la condition $d_F(f(x), f(a)) \leqslant \varepsilon$ implique que $d_i(f_i(x), f_i(a)) \leqslant \varepsilon$ pour tout entier $i$ avec $1 \leqslant i \leqslant n$ . On en déduit pour tout $i \in \{1, \ldots, n\}$ l'assertion 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in E \quad (d _ {E} (x, a) \leqslant \eta \implies d _ {i} (f _ {i} (x), f _ {i} (a)) \leqslant \varepsilon).
$$

D'après la définition 9.5, on en déduit que $f_i$ est continue en $a$ . On établit la réciproque en remarquant que si $d_i(f_i(x), f_i(a)) \leqslant \varepsilon$ pour tout $i \in \{1, \ldots, n\}$ , alors 

$$
d _ {F} (f (x), f (a)) = \max (d _ {1} (f _ {1} (x), f _ {1} (a)), \dots , d _ {q} (f _ {q} (x), f _ {q} (a))) \leqslant \varepsilon .
$$

la proposition est démontrée. 

□ 

## 9.1.3 Continuité uniforme

Étant donné deux espaces métriques $(E, d_E)$ et $(F, d_F)$ , une application $f$ de $E$ dans $F$ est continue sur un sous-ensemble $D$ de $E$ si : 

$$
\begin{array}{r l} \forall x \in D & \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {x, \varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in D \\ & \big (d _ {E} (x, y) \leqslant \eta_ {x, \varepsilon} \implies d _ {F} (f (x), f (y)) \leqslant \varepsilon \big). \end{array}
$$

Pour certaines applications, le réel $\eta_{x,\varepsilon}$ peut être identique pour tous les éléments $x$ de $D$ : il ne dépend alors pas de $x$ . En choisissant d'imposer cette condition à une application, on définit alors une notion plus « forte » que la continuité appelée continuité uniforme. 

DÉFINITION 9.7 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $D$ un sous-ensemble de $E$ et $f$ une application de $D$ dans $F$ . On dit que $f$ est uniformément continue sur $D$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, y) \in D ^ {2} \quad \big (d _ {E} (x, y) \leqslant \eta \implies d _ {F} (f (x), f (y)) \leqslant \varepsilon \big).
$$

## Remarques

1. Pour une application de E dans F, la propriété d'être uniformément continue n'est pas modifiée si l'on change les distances sur E et sur F pour des distances équivalentes. 

2. Il résulte des définitions 9.5 et 9.7 que toute application uniformément continue sur D est continue sur D. La réciproque n'est bien évidemment pas vraie. 

## Exemples

1. Toute application $f$ de $(E, d_E)$ dans $(F, d_F)$ constante sur $D \subset E$ est uniformément continue sur $D$ puisqu'on a $d_F(f(x), f(y)) = 0$ pour tout $(x, y) \in D^2$ . 

2. Soit $(E,d)$ un espace métrique; munissons $E^2$ de la distance $\delta_1$ définie par $\delta_1(x,y) = d(x_1,y_1) + d(x_2,y_2)$ pour tous $x = (x_1,x_2)$ et $y = (y_1,y_2)$ dans $E^2$ et munissons $\mathbb{R}$ de la distance usuelle. Montrons que l'application $d$ de $E^2$ dans $\mathbb{R}$ est uniformément continue sur $E^2$ . En utilisant successivement les deux inégalités triangulaires $^{(28)}$ , on établit que pour tous $x = (x_1,x_2) \in E^2$ et $y = (y_1,y_2) \in E^2$ : 

$$
\begin{array}{r c l} | d (x _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | & = & | d (x _ {1}, x _ {2}) - d (y _ {1}, x _ {2}) + d (y _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | \\ & \leqslant & | d (x _ {1}, x _ {2}) - d (y _ {1}, x _ {2}) | + | d (y _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | \\ & \leqslant & d (x _ {1}, y _ {1}) + d (x _ {2}, y _ {2}) = \delta_ {1} (x, y). \end{array}
$$

On en déduit que pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ , il existe $\eta\in\mathbb{R}_{+}^{*}$ (prendre $\eta=\varepsilon$ ) tel que pour tout $(x,y)\in E^{2}\times E^{2}$ , si $\delta_{1}(x,y)\leqslant\eta$ alors $|d(y_{1},y_{2})-d(x_{1},x_{2})|\leqslant\eta=\varepsilon$ . 

On a ainsi montré qu'une distance sur un ensemble $E$ est une application uniformément continue de $E^{2}$ dans $\mathbb{R}^{+}$ . 

3. L'application $f: x \in \mathbb{R} \mapsto \frac{1}{1 + |x|} \in \mathbb{R}$ est uniformément continue sur $\mathbb{R}$ . En effet, puisque pour tout $(x, y) \in \mathbb{R}^2$ on a $|x| + 1 \geqslant 1$ et $|y| + 1 \geqslant 1$ , on obtient : 

$$
| f (x) - f (y) | = \left| \frac {| y | - | x |}{(1 + | x |) (1 + | y |)} \right| \leqslant \left| | y | - | x | \right| \leqslant | y - x |.
$$

On en déduit que pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ , il existe $\eta \in \mathbb{R}_{+}^{*}$ (prendre $\eta = \varepsilon$ ) tel que pour tout $(x, y) \in \mathbb{R}^2$ , si $|x - y| \leqslant \eta$ alors $|f(y) - f(x)| \leqslant |y - x| = \eta = \varepsilon$ . 

4. Soit $(E, \| \cdot \|_E)$ un $\mathbb{K}$ -espace vectoriel normé et $\mathbf{v}_1, \ldots, \mathbf{v}_n$ des vecteurs de $E$ non tous nuls. Montrons que l'application 

$$
f: (x _ {1}, \dots , x _ {n}) \in \mathbb {K} ^ {n} \mapsto \sum_ {i = 1} ^ {n} x _ {i} \cdot \mathbf {v} _ {i} \in E
$$

est uniformément continue sur $\mathbb{K}^n$ muni de l'une quelconque de ses normes. L'espace vectoriel $\mathbb{K}^n$ étant de dimension finie, toutes les normes y sont équivalentes; munissons-le de la norme $\| \cdot \|_1$ définie par $\| \mathbf{x}\|_1 = \sum_{i=1}^{n}|x_i|$ pour tout $\mathbf{x} = (x_1,\ldots,x_n)\in\mathbb{K}^n$ . Pour tous $\mathbf{x} = (x_1,\ldots,x_n)$ et $\mathbf{y} = (y_1,\ldots,y_n)$ , on a 

$$
\begin{array}{r c l} \| f (\mathbf {x}) - f (\mathbf {y}) \| _ {E} & = & \left\| \sum_ {i = 1} ^ {n} x _ {i} \cdot \mathbf {v} _ {i} - \sum_ {i = 1} ^ {n} y _ {i} \cdot \mathbf {v} _ {i} \right\| _ {E} = \left\| \sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) \cdot \mathbf {v} _ {i} \right\| _ {E} \\ & \leqslant & \sum_ {i = 1} ^ {n} \| (x _ {i} - y _ {i}) \cdot \mathbf {v} _ {i} \| _ {E} = \sum_ {i = 1} ^ {n} | x _ {i} - y _ {i} |   \| \mathbf {v} _ {i} \| _ {E} \\ & \leqslant & \big (\max _ {i = 1, \ldots , n} \| \mathbf {v} _ {i} \| _ {E} \big) \sum_ {i = 1} ^ {n} | x _ {i} - y _ {i} | = C   \| \mathbf {x} - \mathbf {y} \| _ {1}, \end{array}
$$

où $C = \max_{i \in \{1, \ldots, n\}} \| \mathbf{v}_i \|_E$ . On en déduit que pour tout $\varepsilon \in \mathbb{R}_+^*$ il existe $\eta \in \mathbb{R}_+^*$ (prendre $\eta = \varepsilon / C$ ) tel que pour tout $(\mathbf{x}, \mathbf{y}) \in \mathbb{K}^n \times \mathbb{K}^n$ , si $\| \mathbf{x} - \mathbf{y} \|_1 \leqslant \eta$ alors $\| f(\mathbf{x}) - f(\mathbf{y}) \|_E \leqslant C\eta = \varepsilon$ . L'application $f$ est donc uniformément continue de $\mathbb{K}^n$ dans $E$ . 

## 9.1.4 Applications lipschitziennes

Une classe de fonctions possédant la propriété d'être uniformément continues est celle des fonctions lipschitziennes. Nous verrons ultérieurement que certaines fonctions lipschitziennes, appelées fonctions contractantes, interviennent dans l'étude des points fixes. 

DÉFINITION 9.8 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques. ✗ Une application $f$ de $E$ dans $F$ est lipschitzienne si 

$$
\exists k \in \mathbb {R} ^ {+} \quad \forall (x, y) \in E ^ {2} \quad d _ {F} (f (x), f (y)) \leqslant k d _ {E} (x, y).
$$

✗ Une application f de E dans F est qualifiée d'application lipschitzienne de rapport k, où k désigne un réel positif, si 

$$
\forall (x, y) \in E ^ {2} d _ {F} (f (x), f (y)) \leqslant k d _ {E} (x, y).
$$

$\times$ Une application $f$ de $E$ dans $F$ est qualifiée d'application contractante s'il s'agit d'une application lipschitzienne de rapport $k \in [0,1[$ . 

## Exemples

1. Une application $f$ de $(E, d_E)$ dans $(F, d_F)$ qui est constante est lipschitzienne de rapport 0 puisque pour tout $(x, y) \in E^2$ on a $d_F(f(x), f(y)) = 0$ . Réciproquement, toute application $f$ de $(E, d_E)$ dans $(F, d_F)$ qui est lipschitzienne de rapport 0 est constante car si pour tout $(x, y) \in E^2$ on a $d_F(f(x), f(y)) \leqslant 0$ alors $d_F(f(x), f(y)) = 0$ , autrement dit $f(x) = f(y)$ . 

2. Soit $(E, d)$ est un espace métrique; munissons $E^2$ de la distance $\delta_1$ définie par $\delta_1(x, y) = d(x_1, y_1) + d(x_2, y_2)$ pour tous $x = (x_1, x_2)$ et $y = (y_1, y_2)$ dans $E^2$ et munissons $\mathbb{R}$ de la distance usuelle. L'application $f: (x_1, x_2) \in E^2 \mapsto d(x_1, x_2)$ est lipschitzienne de rapport 1. En effet, en utilisant la seconde inégalité triangulaire $^{(29)}$ , on obtient pour tous $x = (x_1, x_2) \in E^2$ et $y = (y_1, y_2) \in E^2$ , 

$$
\begin{array}{r c l} | f (x) - f (y) | & = & | d (x _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | \\ & = & | d (x _ {1}, x _ {2}) - d (y _ {1}, x _ {2}) + d (y _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | \\ & \leqslant & | d (x _ {1}, x _ {2}) - d (y _ {1}, x _ {2}) | + | d (y _ {1}, x _ {2}) - d (y _ {1}, y _ {2}) | \\ & \leqslant & d (x _ {1}, y _ {1}) + d (x _ {2}, y _ {2}) = \delta_ {1} (x, y). \end{array}
$$

3. Soient $(E_{1},d_{1}),\ldots,(E_{p},d_{p})$ des espaces métriques et $E=E_{1}\times\cdots\times E_{p}$ l'espace produit muni de la distance $\delta_{1}$ définie par la relation (7) p. 553. Pour tout entier k avec $1\leqslant k\leqslant n$ , considérons la k-ème fonction de projection $p_{k}:(x_{1},\ldots,x_{p})\in E\mapsto x_{k}\in E_{k}$ . Il s'agit d'une application lipschitzienne de rapport 1 car pour tous $x=(x_{1},\ldots,x_{p})\in E$ et $y=(y_{1},\ldots,y_{p})$ dans E, on a 

$$
d _ {k} (p _ {k} (x), p _ {k} (y)) = d _ {k} (x _ {k}, y _ {k}) \leqslant \max (d _ {1} (x _ {1}, y _ {1}), \dots , d _ {p} (x _ {p}, y _ {p})) = \delta_ {1} (x, y).
$$

4. On munit $\mathcal{M}_n(\mathbb{K})$ de la distance subordonnée à la norme de Schur $^{(30)}$ , et on considère une matrice U dans $\mathcal{M}_n(\mathbb{K})$ . Montrons que l'application $f: A \in \mathcal{M}_n(\mathbb{K}) \mapsto A \times U - U \times A$ est Lipschitzienne. Pour tous $A, B \in \mathcal{M}_n(\mathbb{K})$ on a 

$$
\begin{array}{r l} & {\| f (\mathrm{A}) - f (\mathrm{B}) \| _ {s} = \| \mathrm{A} \times \mathrm{U} - \mathrm{U} \times \mathrm{A} - \mathrm{B} \times \mathrm{U} + \mathrm{U} \times \mathrm{B} \| _ {s}} \\ & {\qquad = \| (\mathrm{A} - \mathrm{B}) \times \mathrm{U} - \mathrm{U} \times (\mathrm{A} - \mathrm{B}) \| _ {s} \leqslant \| (\mathrm{A} - \mathrm{B}) \times \mathrm{U} \| _ {s} + \| \mathrm{U} \times (\mathrm{A} - \mathrm{B}) \| _ {s}.} \end{array}
$$

Or, on a établi au cours de l'exercice 7.8 p. 366 que pour la norme de Schur, on a $\|A\times B\|_{s}\leqslant\|\mathbf{A}\|_{s}\|\mathbf{B}\|_{s}$ pour tous $A,B\in\mathcal{M}_{n}(\mathbb{K})$ . On en déduit que 

$$
\| f (\mathrm{A}) - f (\mathrm{B}) \| _ {s} \leqslant \| (\mathrm{A} - \mathrm{B}) \| _ {s} \| \mathrm{U} \| _ {s} + \| \mathrm{U} \| _ {s} \| \mathrm{A} - \mathrm{B} \| _ {s} = 2 \| \mathrm{U} \| _ {s} \| \mathrm{A} - \mathrm{B} \| _ {s}.
$$

On en conclut que $f$ est lipschitzienne de rapport $k = 2\| \mathrm{U}\| _s$ . 

La proposition suivante est très utile; elle indique que toute application lipschitzienne est uniformément continue. 

PROPOSITION 9.16 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques et f une application de E dans F. Si f est lipschitzienne alors f est uniformément continue sur E. 

Démonstration Une application de E dans F lipschitzienne de rapport 0 est constante et par conséquent uniformément continue sur E comme cela a été mentionné p. 557. Il s'agit donc d'établir que si f est lipschitzienne de rapport $k \in R_{+}^{*}$ alors f est uniformément continue sur E, autrement dit de montrer l'assertion suivante $^{(31)}$ : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, y) \in E ^ {2} \quad \left(d _ {E} (x, y) \leqslant \eta \implies d _ {F} (f (x), f (y)) \leqslant \varepsilon\right).
$$

Soient $\varepsilon \in \mathbb{R}_{+}^{*}$ et $(x,y)\in E^{2}$ ; puisque $f$ est lipschitzienne de rapport $k$ , on a $d_{F}(f(x),f(y))\leqslant k d_{E}(x,y)$ et par conséquent, en prenant $\eta = \varepsilon /k$ on obtient: 

$$
d _ {E} (x, y) \leqslant \eta \implies d _ {F} (f (x), f (y)) \leqslant \varepsilon .
$$

On en conclut que pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ , il existe $\eta \in \mathbb{R}_{+}^{*}$ ( $\eta = \varepsilon / k$ convient) tel que pour tout $(x, y) \in E^{2}$ vérifiant $d_{E}(x, y) \leqslant \eta$ on a $d_{F}(f(x), f(y)) \leqslant \varepsilon$ . L'application $f$ est donc uniformément continue sur $E$ . 

Remarque Comme toute application uniformément continue est continue, toute application lipschitzienne est continue. 

Exercice 9.1. Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques et $f$ une application de $E$ dans $F$ lipschitzienne de rapport $k \in \mathbb{R}^+$ . Montrer que si on munit $E$ et $F$ de deux distances $\delta_E$ et $\delta_F$ équivalentes à $d_E$ et $d_F$ respectivement, alors $f$ est toujours une application lipschitzienne pour ces deux nouvelles distances sur $E$ et $F$ . 

Un cas particulier d'applications lipschitziennes de rapport 1 est celui des isométries. 

Soient $(E, d_{E})$ et $(F, d_{F})$ deux espaces métriques. Une application f de E dans F est qualifiée d'isométrie si : 

$$
\forall (x, y) \in E ^ {2} d _ {F} (f (x), f (y)) = d _ {E} (x, y).
$$

## Remarques

1. Une isométrie est toujours injective car pour tout $(x,y)\in E^{2}$ si $f(x)=f(y)$ alors $d_{F}(f(x),f(y))=0$ ce qui, par définition d'une isométrie, implique que $d_{E}(x,y)=0$ autrement dit que $x=y$ . Par contre, une isométrie n'est pas nécessairement surjective. 

2. Une isométrie de E dans F étant une application lipschitzienne de rapport 1, elle est uniformément continue sur E. 

3. On dit que deux espaces métriques sont isométriques s'il existe une isométrie surjective de l'un sur l'autre. 

4. La notion d'isométrie est étroitement liée aux distances dont sont munis $E$ et $F$ . Si $f$ est une isométrie de $(E, d_E)$ dans $(F, d_F)$ et si $\delta_E$ et $\delta_F$ sont des distances équivalentes à $d_E$ et $d_F$ alors $f$ n'est pas nécessairement une isométrie de $(E, \delta_E)$ dans $(F, \delta_F)$ . 

La notion d'isométrie sera étudiée en détail au chapitre 8 dans le cadre des espaces euclidiens, voir p. 490. 

## 9.1.5 Applications continues et topologie

La proposition suivante, que nous admettrons, fournit un moyen d'établir qu'un ensemble est ouvert ou fermé. 

PROPOSITION 9.17 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques et $f$ une application de $E$ dans $F$ . On a les équivalences suivantes:
1. l'application $f$ est continue sur $E$ ;
2. l'image réciproque par $f$ de tout ouvert de $F$ est un ouvert de $E$ (i.e. quel que soit l'ouvert $X$ de $F$ , l'ensemble $f^{-1}(X)$ est ouvert dans $E$ );
3. l'image réciproque par $f$ de tout fermé de $F$ est un fermé de $E$ (i.e. quel que soit le fermé $X$ de $F$ , l'ensemble $f^{-1}(X)$ est fermé dans $E$ ); 

## Exemples

1. Comme $\mathbb{R}_{+}^{*}$ est un ouvert de $\mathbb{R}$ et que $\mathbb{R}^{+}$ et $\{0\}$ sont des fermés de $\mathbb{R}$ , si $f$ est une application de $(E,d)$ dans $\mathbb{R}$ continue alors : 

- l'ensemble $\{x\in E; f(x) > 0\}$ est un ouvert de $E$ ; 

- l'ensemble $\{x\in E; f(x) = 0\}$ est un fermé de $E$ ; 

- l'ensemble $\{x\in E; f(x)\geqslant 0\}$ est un fermé de $E$ . 

2. L'ensemble $\mathcal{GL}_n(\mathbb{K})$ des matrices inversibles de $\mathcal{M}_n(\mathbb{K})$ est un ouvert de $\mathcal{M}_n(\mathbb{K})$ car l'ensemble des matrices inversibles coïncide avec l'ensemble des matrices de déterminant non nul $^{(32)}$ . On a donc $\mathcal{GL}_n(\mathbb{K}) = \complement E$ où l'ensemble $E$ est donné par $E = \{\mathrm{A} \in \mathcal{M}_n(\mathbb{K}) ; \det(A) = 0\}$ . L'application déterminant étant continue sur $\mathcal{M}_n(\mathbb{K})$ (voir la proposition 9.12), on en déduit que l'ensemble $E$ est fermé en tant qu'image réciproque du fermé $\{0\}$ de $\mathbb{R}$ par une application continue. Puisque $E$ est fermé, son complémentaire $\mathcal{GL}_n(\mathbb{K})$ est ouvert. 

3. Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, et $f$ et $g$ deux applications continues de $E$ dans $F$ . Montrons que l'ensemble $\{x \in E ; f(x) = g(x)\}$ est fermé dans $E$ . Munissons $F^2$ de l'une des distances produits données p. 556; d'après la proposition 9.15, l'application $\Phi : x \in E \mapsto (f(x), g(x)) \in F^2$ est continue de $E$ . Considérons les ensembles $B = \{(y_1, y_2) \in F^2 ; y_1 = y_2\}$ et $\Phi^{-1}(B)$ image réciproque par $\Phi$ de $B$ . On a 

$$
\begin{array}{r c l} \Phi^ {- 1} (B) & = & \{x \in E; \exists y \in B y = \Phi (x) \} \\ & = & \left\{x \in E; \exists (y _ {1}, y _ {2}) \in F ^ {2} y _ {1} = y _ {2} \text {et} (y _ {1}, y _ {2}) = (f (x), g (x)) \right\} \\ & = & \{x \in E; f (x) = g (x) \}. \end{array}
$$

On a établi p. 410 que $B$ est un fermé de $F^2$ , donc d'après la proposition 9.17, l'ensemble $\Phi^{-1}(B)$ est un fermé. L'ensemble $\{x \in E ; f(x) = g(x)\}$ est donc fermé dans $E$ . 

L'image d'un ouvert par une application continue n'est pas nécessairement un ouvert. De même l'image d'un fermé par une application continue n'est pas nécessairement un fermé. Par exemple, la fonction $f: x \in \mathbb{R} \mapsto \frac{1}{x(x-1)}$ est continue sur l'ouvert $]0, 1[$ mais $f([0, 1]) = [4, +\infty[n]$ est pas ouvert (c'est un intervalle fermé); elle est également continue sur le fermé $[2, +\infty[$ mais $f([2, +\infty]) = ]0, \frac{1}{2}]$ n'est pas un fermé. 

Le résultat suivant indique toutefois que l'image par une application continue d'un ensemble compact $^{(33)}$ est un ensemble compact. 

PROPOSITION 9.18 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques et $f$ une application de $E$ dans $F$ qui est continue. Si $K$ est un sous-ensemble compact de $E$ alors $f(K)$ est un sous-ensemble compact de $F$ . 

Démonstration Pour montrer que $f(K) = \{y \in F; \exists x \in K y = f(x)\}$ est compact, montrons que $^{(34)}$ de toute suite $(y_n)_n$ d'éléments de $f(K)$ , on peut extraire une sous-suite qui converge vers un élément de $f(K)$ . Soit $(y_n)_n$ une suite d'éléments de $f(K)$ ; pour tout $n \in \mathbb{N}$ , il existe $x_n \in K$ tel que $y_n = f(x_n)$ . Comme $K$ est compact, on peut extraire de la suite $(x_n)_n$ une sous-suite $(x_{h(n)})_n$ ( $h$ étant l'application de $\mathbb{N}$ dans $\mathbb{N}$ strictement croissante désignant l'extractrice) qui converge vers un élément $x \in K$ . Comme $f$ est une application continue sur $E$ , elle est continue en $x$ et par conséquent $^{(35)}$ la suite de terme général $y_n' = f(x_{h(n)})$ converge vers $y = f(x)$ . La suite $(y_n')_n$ est par construction une suite extraite de la suite $(y_n)_n$ et elle converge vers un élément $y \in f(K)$ puisque $x \in K$ . On peut donc extraire de la suite $(y_n)_n$ une sous-suite qui converge vers un élément de $f(K)$ . Le résultat est démontré. 

La notion de densité est d'un point de vue pratique très intéressante en analyse. Elle permet lorsque l'on souhaite montrer certaines propriétés pour les éléments d'un ensemble B de ne faire la vérification que pour les éléments d'un sous-ensemble A de B. On conclut alors en invoquant des résultats généraux de densité tel que celui donné dans la proposition suivante. 

PROPOSITION 9.19 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques, $f$ et $g$ deux applications continues de $E$ dans $F$ et $A$ un sous-ensemble dense dans $E$ . Si pour tout $x \in A$ on a $f(x) = g(x)$ alors pour tout $x \in E$ on a $f(x) = g(x)$ . 

Démonstration Montrons que l'ensemble $B = \{x \in E; f(x) = g(x)\}$ est égal à l'ensemble $E$ . Par hypothèse, on a $A \subset B$ donc $\overline{A} \subset \overline{B}$ . Par ailleurs, puisque $f$ et $g$ sont continues, l'ensemble $B$ est fermé, voir p. 562. On a donc $\overline{B} = B$ . On en déduit que $\overline{A} \subset B \subset E$ . Mais comme $A$ est dense dans $E$ on a $\overline{A} = E$ , ce qui implique que $B = E$ . 

Exercice 9.2 Soient $(E,d)$ un espace métrique et $f,g$ deux applications de $E$ dans $\mathbb{R}$ . On munit $\mathbb{R}$ de la distance usuelle. 

1 - Soient $A = \{x \in E; f(x) > g(x)\}$ , a un élément de $A$ et $\alpha$ le réel $\frac{1}{2}(f(a) + g(a))$ . On note $U = f^{-1}([ \alpha, +\infty[)$ et $V = g^{-1}(] - \infty, \alpha[)$ . 

a) Montrer que $U \cap V$ est un sous-ensemble de $A$ et que $U \cap V$ est ouvert.
b) En déduire que $A$ est un ouvert de $(E, d)$ . 

2 - Soit $D$ un sous-ensemble de $E$ , dense dans $E$ . Montrer que si $f(x) \leqslant g(x)$ pour tout $x \in D$ alors $f(x) \leqslant g(x)$ pour tout $x \in E$ . 

PROPOSITION 9.20 Soient $(E, d_E)$ et $(F, d_F)$ deux espaces métriques et $f$ une application continue de $E$ dans $F$ . Si $A$ est un sous-ensemble de $E$ qui est dense dans $E$ alors $f(A)$ est dense dans $f(E)$ . 

Démonstration Pour établir que $f(A)$ est dense dans $f(E)$ , montrons que $^{(36)}$ pour tout $y \in f(E)$ , il existe une suite $(y_n)_n$ d'éléments de $f(A)$ qui converge vers $y$ . Soit $y$ un élément de $f(E)$ : il existe $x \in E$ tel que $y = f(x)$ . Comme $A$ est dense dans $E$ , $x$ est la limite d'une suite $(x_n)_n$ d'éléments de $A$ . Puisque $f$ est continue sur $E$ , elle est continue en $x$ et par conséquent $^{(37)}$ la suite de terme général $f(x_n)$ converge vers $f(x)$ (autrement dit vers $y$ ). Par ailleurs, comme pour tout $n \in \mathbb{N}$ on a $x_n \in A$ , on en déduit que la suite de terme général $y_n = f(x_n)$ est une suite d'éléments de $f(A)$ qui converge vers $y$ . 

Le théorème suivant concerne les fonctions continues de $\mathbb{R}^{n}$ dans $\mathbb{R}$ et généralise un résultat connu pour les fonctions réelles de la variable réelle $^{(38)}$ . L'espace vectoriel $\mathbb{R}^{n}$ est muni de l'une quelconque de ses normes, notée $\|\cdot\|$ et $\mathbb{R}$ est muni de la distance usuelle. 

THÉORÈME 9.2 Soient $X$ un ensemble non vide, fermé et borné dans $(\mathbb{R}^n, \| \cdot \|)$ , et $f$ une application continue de $X$ dans $\mathbb{R}$ . L'application $f$ est bornée sur $X$ et atteint ses bornes, i.e.: 

$$
i l \text {   existe   } (a, b) \in X ^ {2} \text {   tel   que   } f (a) = \inf _ {x \in X} f (x) \text {   et   } f (b) = \sup _ {x \in X} f (x).
$$

Démonstration L'ensemble X qui est un ensemble fermé et borné de $R^{n}$ est un ensemble compact, voir le théorème 7.7 p. 415. Comme f est une application continue de X dans R, d'après la proposition 9.18, l'ensemble $f(X)$ est un compact de R. C'est donc $^{(39)}$ un ensemble non vide et borné de R; il admet par conséquent $^{(40)}$ une borne supérieure M et une borne inférieure m dans R qui vérifient : 

$$
\begin{array}{r l} & {\left(\forall y \in f (X) \quad y \leqslant M\right) \quad \text {et} \quad \left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\varepsilon} \in f (X) \quad y _ {\varepsilon} > M - \varepsilon\right)} \\ {\text {et}} & {\left(\forall y ^ {\prime} \in f (X) \quad y \geqslant m\right) \quad \text {et} \quad \left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\varepsilon} ^ {\prime} \in f (X) \quad y _ {\varepsilon} ^ {\prime} <   m + \varepsilon\right).} \end{array}
$$

En considérant des réels $\varepsilon = 1/n$ avec $n \in \mathbb{N}^*$ , on en déduit d'une part qu'il existe une suite $(y_n)_n$ d'éléments de $f(X)$ tel que pour tout $n \in \mathbb{N}^*$ on ait $M - 1/n < y_n \leqslant M$ et d'autre part qu'il existe une suite $(y_n')_n$ d'éléments de $f(X)$ tel que pour tout $n \in \mathbb{N}^*$ on ait $m \leqslant y_n' < m + 1/n$ . Le théorème d'encadrement indique que la suite $(y_n)_n$ d'éléments de $f(X)$ converge vers $M$ et que la suite $(y_n')_n$ d'éléments de $f(X)$ converge vers $m$ . Comme $f(X)$ est compact, c'est un ensemble fermé $^{(39)}$ ce qui implique que $M \in f(X)$ et que $m \in f(X)$ (voir le théorème 7.6 p. 410), autrement dit qu'il existe $(a, b) \in X^2$ tel que $f(a) = \inf_{x \in X} f(x)$ et $f(b) = \sup_{x \in X} f(x)$ . 

Remarque On sera attentif aux hypothèses du théorème 9.2. Les exemples suivants précisent l'importance de chacune des hypothèses. 

1. Soit $X = \{(x_1, x_2) \in \mathbb{R}^2; 0 < x_1^2 + x_2^2 \leqslant 1\}$ ; considérons l'application $f: (x_1, x_2) \in X \mapsto (x_1^2 + x_2^2)^{-\frac{1}{2}}$ qui donne l'inverse de la distance euclidienne du point de coordonnées $(x_1, x_2)$ à l'origine. Cette application est continue sur l'ensemble $X$ qui est borné mais pas fermé. Elle n'est pas bornée sur $X$ puisque pour tout $M \in \mathbb{R}^+$ le point $(\frac{1}{M+1}, 0)$ a pour image par $f$ le réel $\sqrt{(M+1)^2}$ qui est strictement supérieur à $M$ . 

2. L'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto \sqrt{x_1^2 + x_2^2}$ qui donne la distance euclidienne du point de coordonnées $(x_1, x_2)$ à l'origine est continue sur $\mathbb{R}^2$ qui est un ensemble fermé mais non borné. L'application $f$ n'est pas bornée. 

3. L'application $f:(x_{1},x_{2})\in B(0,1)\mapsto \sqrt{x_{1}^{2} + x_{2}^{2}}$ où $B(0,1)$ désigne la boule ouverte $\{(x_{1},x_{2})\in \mathbb{R}^{2}$ ; $x_{1}^{2} + x_{2}^{2} < 1\}$ , est continue sur $B(0,1)$ qui est un ensemble borné mais non fermé. Cette application est bornée, mais n'atteint pas sa borne supérieure 1 (elle atteint toutefois sa borne inférieure qui est 0). 

On sera par ailleurs attentif au fait que le théorème 9.2 fournit une condition suffisante pour qu'une application atteigne ses bornes. Cette condition n'est pas nécessaire : par exemple l'application $f: (x_{1}, x_{2}) \in X \mapsto \sqrt{x_{1}^{2} + x_{2}^{2}}$ où $X = B(0,1) \cup \{(1,0)\}$ est bornée et atteint ses bornes bien que $X$ ne soit pas fermé. 

## 9.2 Limite et continuité des fonctions de $\mathbb{R}^n$ dans $\mathbb{R}^p$

Considérons une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^{n}$ ( $n\in\mathbb{N}^{*}$ ) à valeurs dans $\mathbb{R}^{p}$ ( $p\in\mathbb{N}^{*}$ ): 

$$
f: \begin{array}{c c c} U \subset \mathbb {R} ^ {n} & \longrightarrow & \mathbb {R} ^ {p} \\ x = (x _ {1}, \ldots , x _ {n}) & \longmapsto & (f _ {1} (x), \ldots , f _ {p} (x)) \end{array}
$$

où pour tout $i \in \mathbb{N}$ avec $1 \leqslant i \leqslant p$ , $f_i$ désigne la $i$ -ième application composante de $f$ . 

✗ Il résulte de la proposition 9.15 que $f$ est continue en $a \in U$ (resp. admet une limite en $a$ ) si et seulement si pour tout entier $i$ avec $1 \leqslant i \leqslant p$ l'application $f_i$ est continue en $a \in U$ (resp. admet une limite en $a$ ). En conséquence, l'étude de la continuité (resp. le calcul d'une limite) pour une fonction de $\mathbb{R}^n$ dans $\mathbb{R}^p$ consiste à étudier la continuité (resp. à calculer la limite) de $p$ fonctions de $\mathbb{R}^n$ dans $\mathbb{R}$ . 

× Comme $R^{n}$ est un R-espace vectoriel de dimension finie, pour l'étude de la continuité de f (resp. l'étude de l'existence d'une limite pour f), on peut prendre dans la définition 9.5 (resp. la définition 9.1) pour distance $d_{E}$ n'importe quelle distance subordonnée à une norme; elles sont toutes équivalentes. D'un point de vue pratique, on choisit celle pour laquelle les calculs sont les plus aisés. 

## Exemples

1. Pour montrer que l'application $f:(x_{1},x_{2})\in\mathbb{R}_{*}^{2}\mapsto\frac{x_{1}x_{2}}{\sqrt{x_{1}^{2}+x_{2}^{2}}}$ admet pour limite 0 en $(0,0)$ , le raisonnement est facilité par le choix de la distance euclidienne. Compte tenu de l'inégalité $|x_{1}x_{2}|\leqslant2|x_{1}||x_{2}|\leqslant x_{1}^{2}+x_{2}^{2}=||(x_{1},x_{2})||_{2}^{2}$ , on a pour tout $(x_{1},x_{2})\in\mathbb{R}_{*}^{2}$ , 

$$
| f (x _ {1}, x _ {2}) - 0 | = \left| \frac {x _ {1} x _ {2}}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}} \right| = \frac {| x _ {1} x _ {2} |}{\| (x _ {1} , x _ {2}) \| _ {2}} \leqslant \| (x _ {1}, x _ {2}) \| _ {2}.
$$

On en déduit que pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ , on a $|f(x_{1},x_{2}) - 0| \leqslant \varepsilon$ pour tout $(x_{1},x_{2}) \in \mathbb{R}_{*}^{2}$ tel que $\|(x_{1},x_{2}) - (0,0)\|_{2} \leqslant \varepsilon$ . D'après la définition 9.1, cela indique que $f$ admet pour limite 0 en $(0,0)$ . 

2. Pour montrer que l'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{(x_1 + x_2)^2}{|x_1| + |x_2|}$ admet pour limite 0 en (0,0), il est préférable de considérer la distance subordonnée à la norme 1. Pour tout $(x_1, x_2) \in \mathbb{R}_*^2$ on a : 

$$
| f (x _ {1}, x _ {2}) - 0 | = \left| \frac {(x _ {1} + x _ {2}) ^ {2}}{| x _ {1} | + | x _ {2} |} \right| = \frac {(x _ {1} + x _ {2}) ^ {2}}{\| (x _ {1} , x _ {2}) \| _ {1}} \leqslant \frac {(| x _ {1} | + | x _ {2} |) ^ {2}}{\| (x _ {1} , x _ {2}) \| _ {1}} = \| (x _ {1}, x _ {2}) \| _ {1}.
$$

On en déduit que pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ , on a $|f(x_{1},x_{2}) - 0| \leqslant \varepsilon$ pour tout $(x_{1},x_{2}) \in \mathbb{R}_{*}^{2}$ tel que $\|(x_{1},x_{2}) - (0,0)\|_{1} \leqslant \varepsilon$ . D'après la définition 9.1, cela indique que $f$ admet pour limite 0 en $(0,0)$ . 

Dans le cas des applications définies sur un ouvert de $R^{n}$ à valeurs dans R, on a les résultats suivants qui généralisent les propriétés liées à la continuité des applications réelles de la variable réelle $^{(41)}$ . 

PROPOSITION 9.21 Soient $\lambda$ un réel, $U$ un ouvert de $\mathbb{R}^n$ et $f$ et $g$ deux applications de $U$ dans $\mathbb{R}$ . Si $f$ et $g$ sont continues en $\mathbf{a} \in U$ (resp. sur $U$ ) alors : :  
1. $|f|$ est continue en $\mathbf{a}$ (resp. sur $U$ );  
2. $f + g$ est continue en $\mathbf{a}$ (resp. sur $U$ );  
3. $f \times g$ est continue en $\mathbf{a}$ (resp. sur $U$ );  
4. $\lambda \cdot f$ est continue en $\mathbf{a}$ (resp. sur $U$ );  
5. si de plus $g(\mathbf{a}) \neq 0$ (resp. $g$ ne s'annule pas sur $U$ ) alors $f/g$ est continue en $\mathbf{a}$ (resp. sur $U$ ). 

Rappelons qu'un tel résultat ne peut être énoncé pour des applications d'un espace métrique $E$ dans un espace métrique $F$ de façon générale, faute de disposer des lois de composition interne + et × sur $F$ . 

## Un moyen pratique d'établir qu'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$ n'a pas de limite

La méthode présentée p. 181 pour montrer qu'une fonction complexe de la variable complexe n'avait pas de limite se généralise, comme nous allons le voir, aux fonctions de $\mathbb{R}^n$ dans $\mathbb{R}$ . 

Il résulte de la proposition 9.14 qu'une condition nécessaire pour qu'une application définie sur un ouvert $U$ de $\mathbb{R}^{n}$ et à valeurs réelles admette en $\mathbf{a} \in U$ pour limite le réel $\ell$ est que les fonctions partielles 

$$
f _ {i}: t \in \mathbb {R} \mapsto f (a _ {1}, \dots , a _ {i - 1}, t, a _ {i + 1}, \dots , a _ {n}) \in \mathbb {R}
$$

admettent toutes pour limite le réel $\ell$ lorsque $t$ tend vers $a_i$ . Ainsi, pour montrer qu'une fonction $f$ de $\mathbb{R}^n$ dans $\mathbb{R}$ n'a pas de limite en $\mathbf{a} = (a_1, \ldots, a_n)$ , il suffit : - de montrer qu'une des fonctions partielles $f_i$ n'a pas de limite en $a_i$ ; 

- ou bien que deux fonctions partielles $f_i$ et $f_j$ n'ont pas le même réel pour limite en $a_i$ et $a_j$ respectivement. 

## Exemples

1. L'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{\operatorname{ch}(x_1) \operatorname{sh}(x_2)}{x_1 + x_2}$ n'a pas de limite en (0,0) car les applications partielles en (0,0) qui sont : 

$$
f _ {1}: x _ {1} \in \mathbb {R} ^ {*} \longmapsto 0 \quad \text { et } \quad f _ {2}: x _ {2} \in \mathbb {R} ^ {*} \longmapsto \frac {\operatorname{sh} (x _ {2})}{x _ {2}}
$$

ont pour limites 0 et 1 respectivement en $x_{1} = 0$ et $x_{2} = 0$ . 

2. L'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{\cos(x_1) \sin(x_2)}{x_1^2 + x_2^2}$ n'a pas de limite en (0,0) car la deuxième application partielle $f_2: x_2 \in \mathbb{R}^* \mapsto \sin(x_2)/x_2^2$ n'a pas de limite en $x_2 = 0$ . 

Même si toutes les fonctions partielles ont la même limite, on ne peut rien conclure quant à l'existence d'une limite pour $f$ . 

On a toutefois l'information suivante : si $f$ admet une limite en $\mathbf{a}$ , sa valeur est la valeur de la limite des fonctions partielles. Par exemple, l'application $f: (x_{1}, x_{2}) \in \mathbb{R}_{*}^{2} \mapsto \frac{x_{1}x_{2}}{x_{1}^{2} + x_{2}^{2}}$ admet pour applications partielles en $(0, 0)$ 

$$
f _ {1}: x _ {1} \in \mathbb {R} ^ {*} \longmapsto f (x _ {1}, 0) = 0 \quad \text { et } \quad f _ {2}: x _ {2} \in \mathbb {R} ^ {*} \longmapsto f (0, x _ {2}) = 0
$$

qui ont une limite nulle en $x_1 = 0$ et $x_2 = 0$ respectivement. On ne peut pas dire si $f$ a une limite ou non en $(0,0)$ , mais on peut affirmer que si $f$ a une limite en $(0,0)$ cette limite est obligatoirement 0. 

Nous venons de voir que des informations sur l'existence d'une limite pour une fonction $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ pouvaient être obtenues en considérant les applications partielles. S'intéresser à la limite des applications partielles revient à considérer le limite de la fonction $f$ en restriction à des droites parallèles aux axes de coordonnées ou, en d'autres termes, à considérer la limite de la quantité $f(\mathbf{x})$ lorsque $\mathbf{x}$ tend vers $\mathbf{a}$ selon des droites passant par $\mathbf{a}$ et parallèles aux axes de coordonnées. 

Plus généralement, si $f$ admet pour limite le réel $\ell$ en a et si $C$ désigne une courbe paramétrée $^{(42)}$ de $\mathbb{R}^n$ de classe $\mathcal{C}^1$ contenant a, alors la restriction à la courbe paramétrée $C$ de la fonction $f$ admet aussi pour limite le réel $\ell$ en a. Autrement dit, si $\varphi \in \mathcal{C}^1(I, \mathbb{R}^n)$ est une paramétrisation de $C$ telle que $\mathbf{a} = \varphi(t_0), t_0 \in I$ alors la limite lorsque $t$ tend vers $t_0$ de $f(\varphi(t))$ est égale $^{(43)}$ à $\ell$ . 

On dispose ainsi d'un moyen supplémentaire pour montrer qu'une fonction $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ n'a pas de limite en a. 

1. On peut chercher un arc paramétré $\varphi$ ayant $\mathbf{a}$ dans son image (i.e. $\exists t_0 \in \mathbb{R} \, \mathbf{a} = \varphi(t_0)$ ) tel que la fonction $f \circ \varphi$ n'ait pas de limite en $t_0$ . 

2. On peut chercher deux arcs paramétrés distincts $\varphi$ et $\psi$ ayant a dans leur image $(i.e \exists(s_0, t_0) \in \mathbb{R}^2 \varphi(t_0) = \psi(s_0) = \mathbf{a})$ tels que la limite de la fonction $f \circ \varphi$ en $t_0$ et la limite de la fonction $f \circ \psi$ en $s_0$ soient distinctes. 

## Exemples

1. L'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{x_1 x_2}{x_1^2 + x_2^2}$ n'a pas de limite en $(0, 0)$ . Considérons l'arc paramétré $\varphi: t \in \mathbb{R} \mapsto (t, t) \in \mathbb{R}^2$ dont l'image est la première bissectrice; on a $(0, 0) = \varphi(t_0)$ avec $t_0 = 0$ et pour tout $t \in \mathbb{R}$ , on a $f(\varphi(t)) = \frac{1}{2}$ . On en déduit que l'application $f \circ \varphi$ admet pour limite $\frac{1}{2}$ lorsque $t$ tend vers $t_0 = 0$ alors que l'on a vu que les applications partielles ont pour limite 0. 

2. L'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{x_1 x_2^2}{x_1^4 + x_2^3}$ n'a pas de limite en (0, 0). Considérons l'arc paramétré $\varphi: t \in \mathbb{R} \mapsto (t^3, t^4) \in \mathbb{R}^2$ ; on a (0, 0) = $\varphi(0)$ et pour tout $t \in \mathbb{R}^*$ , on a $f(\varphi(t)) = 1/t$ . Comme $f \circ \varphi$ n'a pas de limite en 0, $f$ n'a pas non plus de limite en (0, 0). 

D'un point de vue pratique, il est commode de considérer simultanément toutes les droites de $\mathbb{R}^n$ concourantes en $\mathbf{a}$ dont les paramétrisations sont $\varphi : t \in \mathbb{R} \mapsto \mathbf{a} + t\mathbf{u}$ où $\mathbf{u}$ désigne le vecteur dont toutes les composantes sont égales à un réel $\lambda$ fixé à l'exception de l'une d'entre elle qui vaut 1. On a $\varphi(0) = \mathbf{a}$ et si la limite lorsque $t$ tend vers 0 de $f(\varphi(t))$ dépend de $\lambda$ alors $f$ n'a pas de limite en $\mathbf{a}$ . 

## Exemples

1. Intéressons-nous à l'existence d'une limite en (0, 0) à l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {| x _ {1} | + | x _ {2} |}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}}.
$$

Considérons l'arc paramétré $\varphi : t \in \mathbb{R} \mapsto t\mathbf{u}$ avec $\mathbf{u} = (1, \lambda)$ où $\lambda$ désigne un réel fixé. On a $(0, 0) = \varphi(0)$ et 

$$
\forall t \in \mathbb {R} \qquad f (\varphi (t))) = \frac {(1 + | \lambda |) | t |}{\sqrt {(1 + \lambda^ {2}) t ^ {2}}} = \frac {1 + | \lambda |}{\sqrt {1 + \lambda^ {2}}}.
$$

Comme la limite en 0 de $f(\varphi(t))$ dépend de la valeur de $\lambda$ , l'application $f$ n'a pas de limite en $(0,0)$ . 

## 2. L'application

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} _ {*} ^ {3} \longmapsto \frac {| x _ {1} x _ {2} x _ {3} |}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {\frac {3}{2}}}
$$

n'a pas de limite en 0. Considérons l'arc paramétré $\varphi : t \in \mathbb{R} \mapsto t\mathbf{u}$ avec $\mathbf{u} = (1, \lambda, \lambda)$ où $\lambda$ désigne un réel fixé; on a $(0,0,0) = \varphi(0)$ et 

$$
\forall t \in \mathbb {R} \qquad f (\varphi (t))) = \frac {\lambda^ {2}}{\sqrt {1 + 2 \lambda^ {2}}}.
$$

Comme la limite de $f \circ \varphi$ en 0 dépend de $\lambda$ , l'application $f$ n'a pas de limite en $(0, 0, 0)$ . 

## Comment établir qu'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$ a une limite?

Considérons une application $f$ définie sur un ensemble $D$ de $\mathbb{R}^{n}$ et à valeurs dans $\mathbb{R}$ ; munissons $\mathbb{R}^{n}$ d'une quelconque de ses normes $\|\cdot\|$ et $\mathbb{R}$ de la distance usuelle. 

D'après la définition 9.1, l'application $f$ admet pour limite en $\mathbf{a} \in \overline{D}$ le réel $\ell$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in D \quad \left(\| \mathbf {x} - \mathbf {a} \| \leqslant \eta \Longrightarrow | f (\mathbf {x}) - \ell | \leqslant \varepsilon\right).
$$

Cette assertion indique que pour montrer que $f$ admet $\ell$ pour limite en $\mathbf{a}$ , il faut et il suffit de montrer que l'application $g: \mathbf{x} \in D \mapsto |f(\mathbf{x}) - \ell| \in \mathbb{R}^{+}$ admet pour limite 0 en $\mathbf{a}$ . Il résulte par ailleurs du théorème 9.1 que si $h$ est une fonction à valeurs réelles qui admet 0 pour limite en $\mathbf{a}$ et telle qu'au voisinage de $\mathbf{a}$ on ait $0 \leqslant g(\mathbf{x}) \leqslant h(\mathbf{x})$ alors $g$ admet pour limite 0 en $\mathbf{a}$ . 

D'un point de vue pratique, pour établir qu'une fonction $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ a une limite en $\mathbf{a}$ on peut procéder ainsi. 

1. On cherche la valeur $\ell$ de la limite de $f$ en $\mathbf{a}$ en considérant un arc paramétré $\varphi$ ayant $\mathbf{a}$ dans son image (i.e. $\exists t_0 \in \mathbb{R} \, \mathbf{a} = \varphi(t_0)$ ) et on calcule la limite de la restriction de $f$ à la courbe paramétrée associée à $\varphi$ , c'est-à-dire, on calcule la limite de $f \circ \varphi$ en $t_0$ . 

2. On majore au voisinage de a la fonction $g: \mathbf{x} \in \mathbb{R}^{n} \mapsto |f(\mathbf{x}) - \ell| \in \mathbb{R}$ par une fonction $h$ dont on sait que la limite en a est 0. 

## Exemples

1. Considérons l'application $f: (x_1, x_2) \in \mathbb{R}_*^2 \mapsto \frac{\sin(x_1 x_2)}{|x_1| + |x_2|}$ . Ses applications partielles en (0, 0) correspondent à l'application nulle. On en déduit que si $f$ a une limite en (0, 0), cette limite est nécessairement 0. En utilisant les inégalités $|\sin(t)| \leqslant |t|$ pour tout $t \in \mathbb{R}$ et $|x_1 x_2| \leqslant (|x_1| + |x_2|)^2$ , on obtient que pour tout $(x_1, x_2) \in \mathbb{R}^2$ 

$$
| f (x _ {1}, x _ {2}) - 0 | = \frac {| \sin (x _ {1} x _ {2}) |}{| x _ {1} | + | x _ {2} |} \leqslant \frac {| x _ {1} x _ {2} |}{| x _ {1} | + | x _ {2} |} \leqslant | x _ {1} | + | x _ {2} | = \| (x _ {1}, x _ {2}) \| _ {1}.
$$

Puisque $\lim_{(x_1, x_2) \to (0, 0)} \| (x_1, x_2) \|_1 = 0$ , on en déduit que $f$ admet pour limite $0$ en $(0, 0)$ . 

2. Considérons l'application $f: (x_1, x_2, x_3) \in \mathbb{R}_*^3 \mapsto \frac{x_1 x_2 x_3}{\sqrt{x_1^2 + x_2^2 + x_3^2}}$ en (0, 0, 0). 

Ses applications partielles à l'origine coïncidant avec l'application nulle, si $f$ a une limite en $(0,0,0)$ ce ne peut être que 0. Pour tout $\mathbf{x} = (x_{1}, x_{2}, x_{3}) \in \mathbb{R}_{*}^{3}$ , on a $^{(44)}$ 

$$
| f (x _ {1}, x _ {2}, x _ {3}) | = \frac {| x _ {1} | | x _ {2} | | x _ {3} |}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}}} \leqslant \frac {1}{6} \frac {\left(| x _ {1} | + | x _ {2} | | + | x _ {3} |\right) ^ {3}}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}}} = \frac {1}{6} \frac {\| \mathbf {x} \| _ {1} ^ {3}}{\| \mathbf {x} \| _ {2}}.
$$

D'après la proposition 7.4 p. 362, on a $\| \mathbf{x}\| _1\leqslant \sqrt{3}\| \mathbf{x}\| _2$ . On en déduit que $|f(x_{1},x_{2},x_{3})|\leqslant \frac{\sqrt{3}}{2}\| \mathbf{x}\| _2^2$ . Le théorème d'encadrement permet de conclure que $f$ admet pour limite 0 en $(0,0,0)$ . 

3. Déterminons la limite de l'application $f:(x_{1},x_{2})\in\mathbb{R}_{*}^{2}\mapsto x_{1}x_{2}\ln(x_{1}^{2}+x_{2}^{2})$ en $(0,0)$ . Ses applications partielles à l'origine coïncidant avec l'application nulle, si $f$ a une limite en $(0,0)$ ce ne peut être que 0. Pour tout $(x_{1},x_{2})\in\mathbb{R}_{*}^{2}$ , on a $2|x_{1}x_{2}|\leqslant x_{1}^{2}+x_{2}^{2}$ d'où 

$$
\begin{array}{c} | f (x _ {1}, x _ {2}) | = | x _ {1} x _ {2} \ln (x _ {1} ^ {2} + x _ {2} ^ {2}) | \leqslant (x _ {1} ^ {2} + x _ {2} ^ {2}) \ln (\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}) \\ = \| (x _ {1}, x _ {2}) \| _ {2} ^ {2} \ln (\| (x _ {1}, x _ {2}) \| _ {2}). \end{array}
$$

Comme $\lim_{t\to 0^{+}}t^{2}\ln (t) = 0$ , on en conclut que $f$ admet pour limite $0$ en $(0,0)$ . 

Exercice 9.3 Déterminer, si elles existent, les limites des fonctions suivantes en $(0,0)$ : 

$$
\begin{array}{l l} 1 - (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {x _ {1}}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}} & 2 - (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {| \sin (x _ {1} + x _ {2}) |}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}} \\ 3 - (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {\sin (x _ {1} ^ {2} + x _ {2} ^ {2})}{| x _ {1} | + | x _ {2} |} & 4 - f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {\ln (1 + x _ {1} x _ {2})}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}} \\ 5 - (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {x _ {1} x _ {2} ^ {2}}{x _ {1} ^ {4} + x _ {2} ^ {3}} & 6 - (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \mapsto \frac {x _ {1} x _ {2} ^ {2}}{x _ {1} ^ {4} + x _ {2} ^ {2}} \end{array}
$$

## Représentation graphique

La visualisation de la représentation graphique d'une fonction de $\mathbb{R}^n$ dans $\mathbb{R}$ n'est pas aisée et n'est guère envisageable que lorsque $n = 2$ . Le logiciel MAPLE dispose de plusieurs commandes permettant de représenter graphiquement des fonctions de deux variables réelles soit sous la forme de lignes de niveau, soit sous la forme de surfaces. L'étude de telles courbes et surfaces sera présentée au chapitre 11; nous nous contenterons dans cette partie de présenter les différents outils de visualisation des fonctions de $\mathbb{R}^2$ dans $\mathbb{R}$ disponibles avec MAPLE. 

plot3d(f(x,y), x=-1..1, y=-1..1); 

Considérons la fonction $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}x_{2}/\sqrt{x_{1}^{2}+x_{2}^{2}}$ . On peut visualiser cette fonction en dessinant les courbes de niveaux de $f$ , c'est-à-dire les courbes d'équation $f(x,y)=C$ où $C$ est un paramètre réel. Pour ce faire, on dispose avec MAPLE de la commande contourplot (elle requiert l'utilisation de la librairie plots) dont l'utilisation est illustrée sur l'exemple suivant. 

```javascript
> f:=(x,y)-> x*y/sqrt(x^2+y^2):
> with(plots):
> contourplot(f(x,y), x=-1..1, y=-1..1,contours=20); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/ced1dc0ded605436386fd220e526fbf4af78470d8835a4657aac9bec79cf0560.jpg)



Le nombre de lignes de niveau est spécifié par l'option contours.


La commande plot3d permet de visualiser la représentation graphique d'une fonction $f$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ sous forme de surface dans l'espace. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/a0fd87fcdd227fa59dca89e5545ab1a6401ffc5214ee6358f80caf66650a2d94.jpg)


Il existe également la commande contourplot3d qui permet de concilier les deux types de représentation précédents en visualisant les lignes de niveau de $f$ sur la surface dont l'équation est $z = f(x, y)$ . 

> contourplot3d(f(x,y), x=-1..1, y=-1..1,contours=20); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/dc3c01dd7b1ad7d7576c191ee677056967c382d17af865e2c277274cbf93d57f.jpg)



Signalons que l'on peut visualiser une fonction de $\mathbb{R}^{2}$ dans $\mathbb{R}^{p}$ en représentant séparément chacune des $p$ fonctions composantes.


## 9.3 Continuité des applications linéaires

Si $(E, N_E)$ et $(F, N_F)$ sont deux $\mathbb{K}$ -espaces vectoriels normés, on dit que l'application $f$ de $E$ dans $F$ est continue si : 

$$
\begin{array}{r l} \forall \mathbf {x} _ {0} \in E & \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in E \\ & (N _ {E} (\mathbf {x} - \mathbf {x} _ {0}) \leqslant \eta \implies N _ {F} (f (\mathbf {x}) - f (\mathbf {x} _ {0})) \leqslant \varepsilon). \end{array}
$$

Cette assertion correspond à la définition 9.5 où les distances considérées sur $E$ et $F$ sont celles subordonnées aux normes $N_{E}$ et $N_{F}$ respectivement. 

Dans le cas où $E$ (resp. $F$ ) est un $\mathbb{K}$ -espace vectoriel de dimension finie, toutes les normes sur $E$ (resp. $F$ ) sont équivalentes. Comme la notion de continuité est inchangée par le choix de distances équivalentes, il n'est pas nécessaire en dimension finie de préciser la norme qui a été choisie. On prendra garde au fait qu'une application linéaire entre $\mathbb{K}$ -espaces vectoriels de dimension infinie peut être continue pour un certain choix de normes et non continue pour un autre choix de normes sur ces espaces. 

PROPOSITION 9.22 Soit $(E,N)$ un $\mathbb{K}$ -espace vectoriel normé; l'application $N:\mathbf{x}\in E\mapsto N(\mathbf{x})$ est continue de $(E,N)$ dans $(\mathbb{R},||$ . 

Démonstration Si x et y désignent deux éléments de E, on a 

$$
N (\mathbf {x}) \leqslant N (\mathbf {y}) + N (\mathbf {x} - \mathbf {y}) \quad \text { et } \quad N (\mathbf {y}) \leqslant N (\mathbf {x}) + N (\mathbf {x} - \mathbf {y}).
$$

On en déduit que 

$$
- N (\mathbf {x} - \mathbf {y}) \leqslant N (\mathbf {x}) - N (\mathbf {y}) \leqslant N (\mathbf {x} - \mathbf {y}),
$$

autrement dit, que $|N(\mathbf{x}) - N(\mathbf{y})| \leqslant N(\mathbf{x} - \mathbf{y})$ . Ainsi, $N$ est une application lipschitzienne de rapport 1; d'après la proposition 9.16, elle est continue. 

Rappelons $^{(45)}$ qu'une application linéaire d'un K-espace vectoriel E vers un K-espace vectoriel F est une application de E dans F vérifiant : 

$$
1. \forall \mathbf {x} \in E \quad \forall \mathbf {y} \in E \quad f (\mathbf {x} + \mathbf {y}) = f (\mathbf {x}) + f (\mathbf {y}),
$$

$$
2. \forall \mathbf {x} \in E \quad \forall \alpha \in \mathbb {K} \quad f (\alpha \cdot \mathbf {x}) = \alpha \cdot f (\mathbf {x}).
$$

On note $\mathcal{L}_{K}(E,F)$ (ou plus simplement $\mathcal{L}(E,F)$ ) l'ensemble des applications linéaires de $E$ dans $F$ . Cet ensemble muni des lois + (somme d'applications) et $\cdot$ (multiplication d'une application par un scalaire) possède une structure d'espace vectoriel sur $\mathbb{K}$ . 

Rappelons aussi qu'une condition nécessaire et suffisante pour qu'une application $f$ d'un $\mathbb{K}$ -espace vectoriel $E$ vers un $\mathbb{K}$ -espace vectoriel $F$ soit une application linéaire est que pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ et pour tout $(\alpha,\beta)\in\mathbb{K}^{2}$ on ait : 

$$
f (\alpha \cdot \mathbf {x} + \beta \cdot \mathbf {y}) = \alpha \cdot f (\mathbf {x}) + \beta \cdot f (\mathbf {y}).
$$

Exercice 9.4 Soit $f$ une application linéaire d'un $\mathbb{K}$ -espace vectoriel normé $(E, \| \cdot \|_E)$ vers un $\mathbb{K}$ -espace vectoriel normé $(F, \| \cdot \|_F)$ . 

1 - Montrer que $f(\mathbf{0}_E) = \mathbf{0}_F$ . 

2 - Soit $U$ un ouvert non vide de $E$ ; montrer que si pour tout $\mathbf{x} \in U$ on a $f(\mathbf{x}) = \mathbf{0}_F$ alors $f$ est l'application nulle. 

Terminons par quelques rappels de terminologie concernant les applications linéaires. 

✗ On appelle isomorphisme d'espaces vectoriels une application linéaire de E dans F qui est bijective. On dit alors que E et F sont isomorphes par f. 

✗ On appelle endomorphisme de E une application linéaire de l'espace E dans lui-même. On note $\mathcal{L}(E)$ l'ensemble des endomorphismes de E. Cet ensemble muni des lois + (somme d'applications), · (multiplication d'une application par un scalaire) et o (composition d'applications) possède une structure de K-algèbre. 

✗ En particulier, si un endomorphisme f est bijectif alors on dit que f est un automorphisme de l'espace E. On note $\mathcal{GL}(E)$ l'ensemble des automorphismes de E. 

Le théorème suivant est d'une grande importance pratique puisqu'il fournit plusieurs moyens de montrer qu'une application linéaire est continue. Il indique en particulier que dès qu'une application linéaire est continue en 0, elle est continue dans tout l'espace. 

<table><tr><td>THÉORÈME 9.3 Soient <eq>(E, \| \cdot \|_E)</eq> et <eq>(F, \| \cdot \|_F)</eq> deux K-espaces vectoriels normés et f une application linéaire de E dans F. Les assertions suivantes sont équivalentes :</td></tr><tr><td>1. l’application f est continue sur E ;</td></tr><tr><td>2. l’application f est continue en <eq>\mathbf{0}_E</eq> (<eq>\mathbf{0}_E</eq> désignant le vecteur nul dans E) ;</td></tr><tr><td>3. l’application f est bornée sur la boule fermée <eq>\overline{B}(\mathbf{0}_E, 1)</eq> ;</td></tr><tr><td>4. il existe un réel positif C tel que pour tout <eq>\mathbf{x} \in E : \|f(\mathbf{x})\|_F \leqslant C\|\mathbf{x}\|_E</eq>.</td></tr></table>

Démonstration Comme une application est continue sur un ensemble si elle est continue en chaque point de l'ensemble, l'assertion (1) implique l'assertion (2). Nous allons montrer que l'assertion (2) implique l'assertion (3) et que l'assertion (3) implique l'assertion (4). Par transitivité de la relation d'implication l'assertion (1) impliquera l'assertion (3) et l'assertion (4), et l'assertion (2) impliquera l'assertion (4). Pour établir l'équivalence des quatre assertions, il suffira ensuite de montrer que l'assertion (4) implique l'assertion (1). La transitivité de la relation d'implication établira l'équivalence entre toutes les relations. 

$\triangleq$ Supposons que $f$ est continue en $\mathbf{0}_E$ ; puisque $f$ est linéaire, on a $f(\mathbf{0}_E) = \mathbf{0}_F$ et l'hypothèse de continuité de $f$ se traduit par 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in E \quad (\| \mathbf {x} \| _ {E} \leqslant \eta \implies \| f (\mathbf {x}) \| _ {F} \leqslant \varepsilon).
$$

On en déduit qu'il existe $\eta\in\mathbb{R}_{+}^{*}$ tel que 

$$
\forall \mathbf {x} \in E \quad (\| \mathbf {x} \| _ {E} \leqslant \eta_ {1} \implies \| f (\mathbf {x}) \| _ {F} \leqslant 1).\tag{14}
$$

Montrer que $f$ est bornée sur la boule fermée $\overline{B}(\mathbf{0}_{E},1)=\{\mathbf{x}\in E;\|\mathbf{x}\|_{E}\leqslant1\}$ revient à montrer que $^{(46)}$ 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall \mathbf {x} ^ {\prime} \in \overline {{B}} (\mathbf {0} _ {E}, 1) \quad \| f (\mathbf {x} ^ {\prime}) \| _ {F} \leqslant M.\tag{15}
$$

Soit $\mathbf{x}'$ un élément de $\overline{B}(\mathbf{0}_E,1)$ ; on a $\|\eta_1\mathbf{x}'\|_E = \eta_1\|\mathbf{x}'\|_E \leqslant \eta_1$ . On déduit de l'assertion (14) que $\|f(\eta_1\mathbf{x}')\|_F \leqslant 1$ . Comme $f$ est une application linéaire, 

$$
\| f (\eta_ {1} \mathbf {x} ^ {\prime}) \| _ {F} = \| \eta_ {1} f (\mathbf {x} ^ {\prime}) \| _ {F} = | \eta_ {1} | \| f (\mathbf {x} ^ {\prime}) \| _ {F} = \eta_ {1} \| f (\mathbf {x} ^ {\prime}) \| _ {F}.
$$

On en déduit que $\| f(\mathbf{x}')\|_F \leqslant 1 / \eta_1$ . L'assertion (15) est démontrée (il suffit de prendre $M = 1 / \eta_1$ ). 
$\geq$ Supposons maintenant que $f$ est bornée par $M \in \mathbb{R}^{+}$ sur la boule fermée $\overline{B}(\mathbf{0}_{E}, 1)$ et montrons qu'il existe un réel positif $C$ tel que pour tout $\mathbf{x} \in E$ on ait $\|f(\mathbf{x})\|_{F} \leqslant C\|\mathbf{x}\|_{E}$ . Remarquons que si $\mathbf{x} = \mathbf{0}_{E}$ alors la relation est vraie puisque $f$ étant linéaire $f(\mathbf{0}_{E}) = \mathbf{0}_{F}$ . Considérons un élément $\mathbf{x}$ de $E$ qui est non nul; l'élément $\mathbf{x}' = \mathbf{x}/\|\mathbf{x}\|_{E}$ appartient à la boule fermée $\overline{B}(\mathbf{0}_{E}, 1)$ puisque $\|\mathbf{x}'\|_{E} = 1$ . Par hypothèse, on a $\|f(\mathbf{x}')\|_{F} \leqslant M$ , voir l'assertion (15). Or, puisque $f$ est linéaire, 

$$
\| f (\mathbf {x} ^ {\prime}) \| _ {F} = \left\| \frac {1}{\| \mathbf {x} \| _ {E}} f (\mathbf {x}) \right\| _ {F} = \frac {1}{\| \mathbf {x} \| _ {E}} \| f (\mathbf {x}) \| _ {F}.
$$

On en déduit que $\|f(\mathbf{x})\|_{F} \leqslant M\|\mathbf{x}\|_{E}$ . La quatrième assertion du théorème 9.3 est démontrée. 

$\geq$ Supposons qu'il existe un réel positif $C$ tel que pour tout $\mathbf{x} \in E$ on ait $\|f(\mathbf{x})\|_F \leqslant C\|\mathbf{x}\|_E$ et montrons que $f$ est continue sur $E$ . Soit $(\mathbf{x}', \mathbf{x}'') \in E^2$ ; en utilisant la linéarité de $f$ et l'hypothèse, on obtient: 

$$
\left\| f \left(\mathbf {x} ^ {\prime}\right) - f \left(\mathbf {x} ^ {\prime \prime}\right) \right\| _ {F} = \left\| f \left(\mathbf {x} ^ {\prime} - \mathbf {x} ^ {\prime \prime}\right) \right\| _ {F} \leqslant C \| \mathbf {x} ^ {\prime} - \mathbf {x} ^ {\prime \prime} \| _ {E}.
$$

Cette relation indique que $f$ est lipschitzienne sur $E$ de rapport $C$ . La proposition 9.16 permet de conclure que $f$ est uniformément continue sur $E$ et par conséquent continue sur $E$ . 

On sera attentif au fait que les différentes manières d'établir qu'une application linéaire est continue données par le théorème 9.3 ne sont valables que pour les applications qui sont effectivement linéaires. La démonstration du théorème 9.3 permet de bien comprendre l'importance du caractère linéaire de l'application pour que les équivalences indiquées soient vraies. Il ne saurait être question d'utiliser la même approche pour montrer la continuité d'une application qui n'est pas linéaire. 

Remarque Dans l'énoncé du théorème 9.3, on peut remplacer dans l'assertion (2) l'élément $\mathbf{0}_E$ par n'importe quel autre élément de $E$ . Dans l'assertion (3), on peut remplacer la boule fermée de rayon 1 par n'importe quelle autre boule de rayon non nul. 

En complément au théorème 9.3, l'exercice suivant permet d'établir d'autres propriétés des applications linéaires. 

Exercice 9.5 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{K}$ -espaces vectoriels normés et $f$ une application linéaire de $E$ dans $F$ . Montrer que les assertions suivantes sont équivalentes : 

1. $f$ est continue sur $E$ ; 

2. $f$ est lipschitzienne sur $E$ ; 

3. $f$ est uniformément continue sur $E$ . 

## Exemples

1. Pour $n \in \mathbb{N}^{*}$ fixé, montrons que l'application trace, qui à une matrice A de $\mathcal{M}_{n}(\mathbb{K})$ associe la somme de ses éléments diagonaux, est une forme linéaire continue. Munissons $\mathcal{M}_{n}(\mathbb{K})$ de la norme de Schur $^{(47)}$ ; en utilisant l'inégalité de Cauchy-Schwarz, on obtient pour tout $A = (a_{ij})_{(i,j) \in \{1,\ldots,n\}^2}$ : 

$$
\begin{array}{l l} | \mathrm{Tr} (A) | & = \left| \sum_ {i = 1} ^ {n} a _ {i i} \right| \leqslant \sum_ {i = 1} ^ {n} | a _ {i i} | \leqslant \sqrt {n} \left(\sum_ {i = 1} ^ {n} | a _ {i i} | ^ {2}\right) ^ {\frac {1}{2}} \\ & \leqslant \sqrt {n} \left(\sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} | a _ {i j} | ^ {2}\right) ^ {\frac {1}{2}} = \sqrt {n} \| A \| _ {s}. \end{array}
$$

D'après l'assertion (4) du théorème 9.3, on en conclut que l'application trace est une application linéaire continue de $(\mathcal{M}_n(\mathbb{K}), \| \cdot \|_s)$ dans $(\mathbb{R}, |\cdot|)$ . 

2. Considérons l'application $\Phi$ qui à une application $f$ continue sur $[a, b]$ à valeurs réelles associe sont intégrale indéfinie $F: x \in [a, b] \mapsto \int_{a}^{x} f(t) \, \mathrm{d}t$ . Cette application est linéaire car pour tous $f_{1}, f_{2} \in \mathcal{C}^{0}([a, b], \mathbb{R})$ , pour tout $\lambda_{1}, \lambda_{2} \in \mathbb{R}$ et pour tout $x \in [a, b]$ on a 

$$
\begin{array}{r c l} \Phi (\lambda_ {1} f _ {1} + \lambda_ {2} f _ {2}) (x) & = & \int_ {a} ^ {x} (\lambda_ {1} f _ {1} + \lambda_ {2} f _ {2}) (t) \mathrm{d} t \\ & = & \lambda_ {1} \int_ {a} ^ {x} f _ {1} (t) \mathrm{d} t + \lambda_ {2} \int_ {a} ^ {x} f _ {2} (t) \mathrm{d} t = \lambda_ {1} \Phi (f _ {1}) (x) + \lambda_ {2} \Phi (f _ {2}) (x). \end{array}
$$

Par ailleurs, si $f$ est continue sur $[a,b]$ alors $F$ est également continue $^{(48)}$ sur $[a,b]$ ; $\Phi$ est donc un endomorphisme de $\mathcal{C}^{0}([a,b],\mathbb{R})$ . Munissons $\mathcal{C}^{0}([a,b],\mathbb{R})$ de la norme infinie définie pour $f\in\mathcal{C}^{0}([a,b],\mathbb{R})$ par $\|f\|_{\infty}=\sup_{x\in[a,b]}\left|f(x)\right|$ , et montrons que $\Phi$ est une application continue de $(\mathcal{C}^{0}([a,b],\mathbb{R}),\|\cdot\|_{\infty})$ dans $(\mathcal{C}^{0}([a,b],\mathbb{R}),\|\cdot\|_{\infty})$ . Pour tout $x\in[a,b]$ , on a 

$$
| \Phi (f) (x) | = \left| \int_ {a} ^ {x} f (t) \mathrm{d} t \right| \leqslant \int_ {a} ^ {x} | f (t) | \mathrm{d} t \leqslant \int_ {a} ^ {x} \left(\sup _ {s \in [ a, b ]} | f (s) |\right) \mathrm{d} t = (b - a) \| f \| _ {\infty}.
$$

On en déduit que $\| \Phi(f) \|_{\infty} = \sup_{x \in [a, b]} |\Phi(f)(x)| \leqslant (b - a) \|f\|_{\infty}$ , ce qui d'après l'assertion (4) du théorème 9.3 permet d'affirmer que $\Phi$ est continue. 

## Exercice 9.6

1 - Montrer que l'application $f$ qui à un polynôme $P$ de $\mathbb{K}[X]$ associe son polynôme dérivé $P'$ est une application linéaire. 

2 - Montrer que l'application $N$ qui à un polynôme $P = \sum_{k=0}^{n} a_k X^k$ de $\mathbb{K}[X]$ associe le réel $N(P) = |a_0| + \max_{k \in \{1, \ldots, n\}} |k a_k|$ est une norme sur $\mathbb{K}[X]$ . 

3 - En utilisant le théorème 9.3, montrer que $f$ est une application continue de $\mathbb{K}[X]$ muni de la norme $N$ dans $\mathbb{K}[X]$ muni de la norme $\|\cdot\|_{\infty}$ définie pour tout $P=\sum_{k=0}^{n}a_{k}X^{k}$ par $\|P\|_{\infty}=\max_{k\in\{0,\ldots,n\}}|a_{k}|$ , voir p. 350. 

Remarque Pour montrer qu'une application linéaire $f$ de $(E, \| \cdot \|_E)$ dans $(F, \| \cdot \|_F)$ n'est pas continue, il suffit de montrer que l'assertion suivante, qui constitue la négation de la quatrième assertion du théorème 9.3, est vraie : 

$$
\forall C \in \mathbb {R} _ {+} \quad \exists \mathbf {x} \in E \quad \| f (\mathbf {x}) \| _ {F} > C \| \mathbf {x} \| _ {E}.
$$

L'exemple suivant illustre la remarque. 

Exemple L'exercice 9.6 a permis d'établir que l'application $f$ qui à un polynôme $P$ de $\mathbb{K}[X]$ associe son polynôme dérivé $P'$ est une application linéaire continue de $(\mathbb{K}(X), N)$ dans $(\mathbb{K}(X), \| \cdot \|_{\infty})$ . Montrons que $f$ n'est pas continue de $(\mathbb{K}(X), \| \cdot \|_{\infty})$ dans $(\mathbb{K}(X), \| \cdot \|_{\infty})$ . Soient $C$ un réel positif et $n = \mathrm{E}(C) + 1$ ; le polynôme $P = X^n$ est tel que $\| P \|_{\infty} = 1$ et $P' = nX^{n-1}$ de sorte que 

$$
\| f (P) \| _ {\infty} = \| P ^ {\prime} \| _ {\infty} = n = \operatorname{E} (C) + 1 > C = C \| P \| _ {\infty}.
$$

L'application $f$ . n'est donc pas une application linéaire continue de $\mathbb{K}(X)$ dans $\mathbb{K}[X]$ lorsque l'espace vectoriel de départ et d'arrivée sont munis de la norme $\|\cdot\|_{\infty}$ car pour tout réel $C$ positif, le polynôme $P = X^{\mathrm{E}(C)+1}$ est tel que $\|f(P)\|_{\infty} > C\|P\|_{\infty}$ . 

La proposition suivante précise la structure de l'ensemble des applications linéaires continues. 

PROPOSITION 9.23 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{K}$ -espaces vectoriels normés. L'ensemble $\mathcal{L}_c(E, F)$ des applications linéaires de $E$ dans $F$ qui sont continues est un sous-espace vectoriel de $\mathcal{L}(E, F)$ . De plus, l'application 

$$
f\in \mathcal{L}_{c}(E,F)\longmapsto \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\frac{\|f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}}
$$

est une norme sur $\mathcal{L}_{c}(E,F)$ appelée norme linéaire et notée $\| \cdot \| .$ 

Démonstration $\geq L'$ ensemble $\mathcal{L}_{c}(E,F)$ des applications linéaires de E dans F continues est non vide car l'application nulle $x\in E\mapsto0_{F}\in F$ est une application linéaire continue. Pour montrer que l'ensemble $\mathcal{L}_{c}(E,F)$ est un sous-espace vectoriel de $\mathcal{L}(E,F)$ , il faut montrer $^{(49)}$ que : 

$$
\forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall (f, g) \in \mathcal {L} _ {c} (E, F) \qquad \alpha \cdot f + \beta \cdot g \in \mathcal {L} _ {c} (E, F).
$$

Soient $(\alpha, \beta) \in \mathbb{K}^2$ et $(f, g) \in \mathcal{L}_c(E, F)$ ; l'application $h = \alpha \cdot f + \beta \cdot g$ est une application linéaire car $\mathcal{L}(E, F)$ est un espace vectoriel. Il s'agit donc de montrer que cette application linéaire $h$ est continue sur $E$ . Par hypothèse, $f$ et $g$ sont continues sur $E$ donc d'après l'assertion (4) du théorème 9.3, 

- il existe $C_1 \in \mathbb{R}^+$ tel que pour tout $\mathbf{x} \in E: \| f(\mathbf{x}) \|_F \leqslant C_1 \| \mathbf{x} \|_E$ ; 

- il existe $C_2 \in \mathbb{R}^+$ tel que pour tout $\mathbf{x} \in E: \| g(\mathbf{x})\|_F \leqslant C_2 \| \mathbf{x}\|_E$ . 

On en déduit que pour tout $x \in E$ , 

$$
\left\| h (\mathbf {x}) \right\| _ {F} = | \alpha | \left\| f (\mathbf {x}) \right\| _ {F} + | \beta | \left\| g (\mathbf {x}) \right\| _ {F} \leqslant \left(| \alpha | C _ {1} + | \beta | C _ {2}\right) \| \mathbf {x} \| _ {E}.
$$

On a ainsi montré qu'il existe $C \in \mathbb{R}^+$ (prendre $C = |\alpha|C_1 + |\beta|C_2$ ) tel que pour tout $\mathbf{x} \in E: \| h(\mathbf{x})\|_F \leqslant C \| \mathbf{x}\|_E$ . D'après le théorème 9.3 ceci implique que $h$ est continue sur $E$ . 

$\triangleright$ Montrons que l'application $N: f \in \mathcal{L}_c(E, F) \longmapsto \sup_{\substack{\mathbf{x} \in E \\ \mathbf{x} \neq 0}} \frac{\|f(\mathbf{x})\|_F}{\|\mathbf{x}\|_E}$ est une norme sur $\mathcal{L}_c(E, F)$ . 

$\triangleright$ Notons tout d'abord que cette application est bien définie car d'après le théorème 9.3, pour toute application $f \in \mathcal{L}_c(E, F)$ l'ensemble 

$$
U = \left\{\frac {\| f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}}; \mathbf {x} \in E \quad \mathbf {x} \neq 0 \right\}
$$

est borné ; de plus, cette application est à valeurs positives car les éléments de l'ensemble U sont des réels positifs. 

Vérifions que l'application $N$ satisfait aux quatre conditions de la définition 7.3. ▷ Les propriétés de la borne supérieure impliquent que $N(f) = 0$ si et seulement si pour tout $\mathbf{x} \in E$ avec $\mathbf{x} \neq \mathbf{0}_E$ on a $\|f(\mathbf{x})\|_F = 0$ . Or $\|f(\mathbf{x})\|_F = 0$ équivaut à $f(\mathbf{x}) = \mathbf{0}_F$ ; comme par ailleurs $f(\mathbf{0}_E) = \mathbf{0}_F$ , on en déduit que $N(f) = 0$ si et seulement si pour tout $\mathbf{x} \in E$ on a $f(\mathbf{x}) = \mathbf{0}_F$ , autrement dit si $f$ est l'application nulle. 

$\triangleright$ Soient $f \in \mathcal{L}_c(E, F)$ et $\lambda \in \mathbb{K}$ ; pour tout $\mathbf{x} \in E$ avec $\mathbf{x} \neq \mathbf{0}_E$ on a 

$$
\frac {\| \lambda f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} = | \lambda | \frac {\| f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}}.
$$

Deux fonctions égales sur un ensemble ayant même borne supérieure sur cet ensemble, on en déduit que 

$$
N(\lambda f) = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\frac{\|\lambda f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}} = |\lambda |\sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\frac{\|f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}} = |\lambda | N(f).
$$

$\triangleright$ Pour tout $(f,g)\in \mathcal{L}_c(E,F)^2$ et pour tout $\mathbf{x}\in E$ avec $\mathbf{x}\neq \mathbf{0}_E$ , on a $\| (f + g)(\mathbf{x})\| _F\leqslant \| f(\mathbf{x})\| _F + \| g(\mathbf{x})\| _F$ . Par conséquent, 

$$
\begin{array}{l l l} \frac {\| (f + g) (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} \leqslant \frac {\| f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} + \frac {\| g (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} & \leqslant & \sup_ {\substack {\mathbf {x} ^ {\prime} \in E \\ \mathbf {x} ^ {\prime} \neq 0}} \frac {\| f (\mathbf {x} ^ {\prime}) \| _ {F}}{\| \mathbf {x} ^ {\prime} \| _ {E}} + \sup_ {\substack {\mathbf {x} ^ {\prime} \in E \\ \mathbf {x} ^ {\prime} \neq 0}} \frac {\| g (\mathbf {x} ^ {\prime}) \| _ {F}}{\| \mathbf {x} ^ {\prime} \| _ {E}} \\ & = & N (f) + N (g). \end{array}
$$

On en déduit que : 

$$
N (f + g) = \sup_ {\substack {\mathbf {x} \in E \\ \mathbf {x} \neq 0}} \frac {\| (f + g) (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} \leqslant N (f) + N (g).
$$

On en conclut que l'application $N$ est bien une norme sur $\mathcal{L}_{c}(E,F)$ . 

## Remarques

1. Pour tout $\mathbf{x} \in E$ on a $\|f\|$ = $\sup_{\substack{\mathbf{x}' \in E \\ \mathbf{x}' \neq 0}} \frac{\|f(\mathbf{x}')\|_F}{\|\mathbf{x}'\|_E} \gtrless \frac{\|f(\mathbf{x})\|_F}{\|\mathbf{x}\|_E}$ et par conséquent: 

$$
\| f (\mathbf {x}) \| _ {F} \leqslant \| | f \| \| \quad \| \mathbf {x} \| _ {E}.
$$

2. En exploitant les propriétés de la norme et le fait que $f$ est une application linéaire, on obtient : 

$$
\| |f\| | = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\frac{\|f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}} = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\| f(\mathbf{x} / \| \mathbf{x}\|_{E})\|_{F} = \sup_{\substack{\mathbf{x}^{\prime}\in E\\ \| \mathbf{x}^{\prime}\| = 1}}\| f(\mathbf{x}^{\prime})\|_{F}.
$$

Par ailleurs, comme $\{\mathbf{x} \in \overline{B}(0,1) ; \mathbf{x} \neq 0\} \subset \{\mathbf{x} \in E ; \mathbf{x} \neq 0\}$ et que pour $\mathbf{x} \in \overline{B}(0,1)$ on a $1 / \| \mathbf{x} \|_E \geqslant 1$ et par conséquent, 

$$
\| |f\| \| = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0.}}\frac{\|f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}}\geqslant \sup_{\substack{\mathbf{x}\in \overline{B} (0,1)\\ \mathbf{x}\neq 0}}\frac{\|f(\mathbf{x})\|_{F}}{\|\mathbf{x}\|_{E}}\geqslant \sup_{\substack{\mathbf{x}\in \overline{B} (0,1)\\ \mathbf{x}\neq 0}}\| f(\mathbf{x})\|_{F} = \sup_{\mathbf{x}\in \overline{B} (0,1)}\| f(\mathbf{x})\|_{F}.
$$

De plus, comme pour tout $\mathbf{x} \in E$ avec $\mathbf{x} \neq \mathbf{0}_E$ , le vecteur $\mathbf{y} = \mathbf{x}/\|\mathbf{x}\|_E$ est de norme 1, on a $\mathbf{y} \in \overline{B}(\mathbf{0}_E, 1)$ et 

$$
\frac {\| f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} = \| f (\mathbf {x} / \| \mathbf {x} \| _ {E}) \| _ {F} = \| f (\mathbf {y}) \| _ {F} \leqslant \sup _ {\mathbf {x} ^ {\prime} \in \overline {{{B}}} (0, 1)} \| f (\mathbf {x} ^ {\prime}) \| _ {F}
$$

ce qui entraîne que $\sup_{\substack{\mathbf{x} \in E \\ \mathbf{x} \neq 0}} \frac{\|f(\mathbf{x})\|_F}{\|\mathbf{x}\|_E} \leqslant \sup_{\mathbf{x} \in \overline{B}(0,1)} \|f(\mathbf{x})\|_F$ et finalement que $\|f\| = \sup_{\mathbf{x} \in \overline{B}(0,1)} \|f(\mathbf{x})\|_F$ . On a donc 

$$
\boxed {\| | f \| | = \sup_ {\substack {\mathbf {x} \in E \\ \mathbf {x} \neq 0}} \frac {\| f (\mathbf {x}) \| _ {F}}{\| \mathbf {x} \| _ {E}} = \sup_ {\mathbf {x} \in \overline {{B}} (0, 1)} \| f (\mathbf {x}) \| _ {F} = \sup_ {\substack {\mathbf {x} ^ {\prime} \in E \\ \| \mathbf {x} ^ {\prime} \| = 1}} \| f (\mathbf {x} ^ {\prime}) \| _ {F}}
$$

3. L'endomorphisme identité de $(E, \| \cdot \|_E)$ dans $(E, \| \cdot \|_E)$ est de norme 1 puisque pour tout $\mathbf{x} \in E$ on a $\| \mathrm{id}(\mathbf{x}) \|_E = \| \mathbf{x} \|_E$ . 

## Exemples

1. Nous avons établi que pour $n \in \mathbb{N}^*$ fixé, l'application trace qui à une matrice de $\mathcal{M}_n(\mathbb{K})$ associe la somme de ses éléments diagonaux, est une forme linéaire continue et que pour tout $A = (a_{ij})_{i,j}$ on a $|\mathrm{Tr}(A)| \leqslant \sqrt{n} \| A \|_s$ . On en déduit que si $\mathcal{M}_n(\mathbb{K})$ est muni de la norme de Schur, alors 

$$
\| \mathrm{Tr}\| = \sup_{\substack{\mathrm{A}\in \mathcal{M}_{n}(\mathbb{K})\\ \mathrm{A}\neq 0}}\frac{|\mathrm{Tr}(\mathrm{A})|}{\| \mathrm{A}\|_{s}}\leqslant \sqrt{n}.
$$

Par ailleurs, la trace de la matrice identité I valant $n$ et sa norme de Schur valant $\sqrt{n}$ , on a 

$$
\sqrt{n} = \frac{|\mathrm{Tr}(\mathrm{I})|}{\| \mathrm{I}\|_{s}}\leqslant \sup_{\substack{\mathrm{A}\in \mathcal{M}_{n}(\mathbb{K})\\ \mathrm{A}\neq 0}}\frac{|\mathrm{Tr}(\mathrm{A})|}{\| \mathrm{A}\|_{s}} = \| \mathrm{Tr}\| ,
$$

et on en conclut que $\|\|Tr\|\|=\sqrt{n}$ . 

2. Notons $E$ l'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ et considérons l'endomorphisme $\Phi$ de $E$ qui à une application associe son intégrale indéfinie. On a établi p. 576 que $\Phi$ est une application continue de $(E,\|\cdot\|_{\infty})$ dans $(E,\|\cdot\|_{\infty})$ et que pour tout $f\in E$ , on a $\|\Phi(f)\|_{\infty}\leqslant(b-a)\|f\|_{\infty}$ . On en déduit que 

$$
\| \Phi \| = \sup_{\substack{f\in E\\ f\neq 0}}\frac{\|\Phi(f)\|_{\infty}}{\|f\|_{\infty}}\leqslant (b - a).
$$

Soit $g$ l'application constante égale à 1 sur $[a, b]$ ; on a $\|g\|_{\infty} = 1$ et 

$$
\| \Phi (g) \| _ {\infty} = \sup _ {x \in [ a, b ]} \left| \int_ {a} ^ {x} 1 \mathrm{d} x \right| = \sup _ {x \in [ a, b ]} | x - a | = b - a.
$$

On en déduit que 

$$
b - a = \frac{\|\Phi(g)\|_{\infty}}{\|g\|_{\infty}}\leqslant \sup_{\substack{f\in E\\ f\neq 0}}\frac{\|\Phi(f)\|_{\infty}}{\|f\|_{\infty}} = \| \Phi \| \|
$$

et par conséquent que $\|\Phi\| = b - a$ pour le choix de la norme de la convergence uniforme sur E. 

Exercice 9.7 Soit $\Phi$ l'endomorphisme de $C^0([a,b],\mathbb{R})$ qui à une application $f$ de $C^0([a,b],\mathbb{R})$ associe son intégrale indéfinie. On munit l'espace vectoriel $C^0([a,b],\mathbb{R})$ de la norme de la convergence en moyenne $f\in C^{0}([a,b],\mathbb{R})\mapsto \int_{a}^{b}|f(x)|\mathrm{d}x$ , notée $\| \cdot \| _1$ . 

1 - Montrer que $\Phi$ est continue. 

2 - Pour $n \in \mathbb{N}$ fixé, on note $f_n : x \in [a, b] \mapsto n^2 \mathrm{e}^{n(a - x)}$ . 

a) Calculer $\| f_n\| _1$ et $\| \Phi (f_n)\| _1$ 

b) En déduire que la norme linéaire de $\Phi$ vaut $b - a$ pour le choix de la norme de la convergence en moyenne sur $\mathcal{C}^0([a, b], \mathbb{R})$ . 

## Noyau d'une application linéaire continue

Si $f$ est une application linéaire continue d'un espace vectoriel normé $(E, \| \cdot \|_E)$ dans un espace vectoriel normé $(F, \| \cdot \|_F)$ alors son noyau est un sous-espace vectoriel fermé de $E$ car par définition $\operatorname{Ker}(f) = \{x \in E ; f(x) = 0_F\}$ est l'image réciproque par $f$ de $\{0_F\}$ qui est fermé $^{(50)}$ dans $F$ , voir la proposition 9.17. 

Dans la cas où $F = \mathbb{R}$ , on peut montrer que l'on a une équivalence : une forme linéaire sur $E$ est continue si et seulement si son noyau est fermé dans $E$ . 

Exercice 9.8 Soit $(E, \|\cdot\|_{E})$ un K-espace vectoriel normé et p un endomorphisme de E, continu sur E et vérifiant $p \circ p = p$ (p est un projecteur). Montrer que le noyau et l'image de p sont des fermés de E. 

## Interprétation géométrique de |||f|||

Soit $f$ une forme linéaire (non nulle) continue sur un $\mathbb{K}$ -espace vectoriel normé $(E, \| \cdot \|_E)$ ; le réel $\| \| f\|\|$ correspond à l'inverse de la distance de l'origine $\mathbf{0} \in E$ à l'hyperplan d'équation $f(\mathbf{x}) = 1$ pour la distance subordonnée à la norme $\| \cdot \|_E$ . Pour établir cette propriété, notons $H = \{\mathbf{x} \in E ; f(\mathbf{x}) = 1\}$ ; d'après la définition 7.14 p. 386, la distance de $\mathbf{0} \in E$ à $H$ est : 

$$
d (\mathbf {0}, H) = \inf \left\{\| \mathbf {y} \| _ {E}; \mathbf {y} \in H \right\}.
$$

Commençons par remarquer que pour tout $\mathbf{y} \in H$ on a $f(\mathbf{y}) = 1$ et par conséquent que 

$$
\frac{1}{\| \mathbf{y}\|_{E}} = \frac{|f(\mathbf{y})|}{\| \mathbf{y}\|_{E}}\leqslant \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}\frac{|f(\mathbf{x})|}{\|\mathbf{x}\|_{E}} = \| |f\|\| .
$$

On en déduit que pour tout $\mathbf{y} \in H$ on a $\| \mathbf{y} \|_E \geqslant 1 / \| f\|$ et par conséquent que que $d(\mathbf{0}, H) \geqslant 1 / \| f\|$ . Comme 

$$
\| |f\| \| = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0}}|f(\mathbf{x})| / \| \mathbf{x}\|_{E} = \sup \left\{|f(\mathbf{x})| / \| \mathbf{x}\|_{E}  ;   \mathbf{x}\in E    \mathbf{x}\neq 0\right\} ,
$$

on en déduit des propriétés de la borne supérieure $^{(51)}$ que pour tout $\varepsilon \in R_{+}^{*}$ , il existe $x \in E \setminus \{0\}$ tel que 

$$
\left\| \left\| f \right\| \right\| - \varepsilon \leqslant \frac {\left| f (\mathbf {x}) \right|}{\left\| \mathbf {x} \right\| _ {E}} \leqslant \left\| \left\| f \right\| \right\|.
$$

Puisque $f$ n'est pas la forme linéaire nulle, on a $\|f\| \neq 0$ ; on en déduit que pour tout réel $\varepsilon$ strictement positif tel que $\|f\| - \varepsilon > 0$ , il existe $\mathbf{x} \in E \setminus \{\mathbf{0}\}$ avec $f(\mathbf{x}) \neq 0$ et 

$$
\frac {1}{\| | f | \|} \leqslant \frac {\| \mathbf {x} \| _ {E}}{| f (\mathbf {x}) |} \leqslant \frac {1}{\| | f | \| - \varepsilon}.
$$

Le vecteur $\mathbf{y} = \mathbf{x} / f(\mathbf{x})$ appartient à $H$ car $f$ étant une forme linéaire, on a $f(\mathbf{y}) = f(\mathbf{x} / f(\mathbf{x})) = \frac{1}{f(\mathbf{x})}$ $f(\mathbf{x}) = 1$ . Par conséquent 

$$
d (\mathbf {0} _ {E}, H) \leqslant d (\mathbf {0} _ {E}, \mathbf {y}) = \| \mathbf {y} \| _ {E} = \frac {\| \mathbf {x} \| _ {E}}{| f (\mathbf {x}) |} \leqslant \frac {1}{\| | f | \| - \varepsilon}.
$$

Cette inégalité étant vraie pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ tel que $\varepsilon<\|\|f\|$ , on en déduit en considérant la limite à droite lorsque $\varepsilon$ tend vers 0 que : 

$$
d (\mathbf {0} _ {E}, H) = \lim _ {\varepsilon \rightarrow 0 ^ {+}} d (\mathbf {0} _ {E}, H) \leqslant \lim _ {\varepsilon \rightarrow 0 ^ {+}} \frac {1}{\| | f \| | - \varepsilon} = \frac {1}{\| | f \| |}.
$$

Puisque l'on a simultanément $d(\mathbf{0}, H) \leqslant 1 / \| f \|$ et $d(\mathbf{0}, H) \geqslant 1 / \| f \|$ , on en conclut que $d(\mathbf{0}, H) = 1 / \| f \|$ . 

Considérons la forme linéaire $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto ax_{1}+bx_{2}+cx_{3}\in\mathbb{R}$ où $a,b,c$ désignent trois réels. Dans $\mathbb{R}^{3}$ , la distance du plan d'équation $ax_{1}+bx_{2}+cx_{3}=1$ à l'origine valant $^{(52)}$ $1/\sqrt{a^{2}+b^{2}+c^{2}}$ , on en déduit que $\|\|f\|\|=\sqrt{a^{2}+b^{2}+c^{2}}$ . 

## Exercice 9.9 Complétude de $\mathcal{L}_c(E)$

On désigne par $(E, \| \cdot \|)$ un espace de Banach et par $\mathcal{L}_c(E)$ l'espace vectoriel des endomorphismes de $E$ qui sont continus, muni de la norme linéaire $\| \| \|$ . Soit $(f_n)_n$ une suite de Cauchy dans $(\mathcal{L}_c(E), \| \| \|$ ). 

1 - Justifier que pour tout $\mathbf{x} \in E$ , la suite $(f_n(\mathbf{x}))_n$ converge vers un élément $f(\mathbf{x})$ de $E$ . On note $f$ l'application $\mathbf{x} \in E \mapsto f(\mathbf{x}) \in E$ . 

2 - Montrer que $f$ est un endomorphisme de $E$ et qu'il est continu. 

3 - Montrer que la suite $(f_n)_n$ converge vers $f$ dans $(\mathcal{L}_c(E), \| \|)$ et conclure. 

THÉORÈME 9.4 Soient $(F, N_F)$ un K-espace vectoriel normé et $(E, N_E)$ un K-espace vectoriel normé de dimension finie. Toute application linéaire de E dans F est continue. 

Démonstration Notons $\mathcal{B} = \{\mathbf{e}_1, \ldots, \mathbf{e}_n\}$ et considérons une application linéaire $f$ de $E$ dans $F$ . Pour montrer que $f$ est continue sur $E$ , d'après le théorème 9.3, il faut et il suffit de montrer que $f$ est continue en $\mathbf{0}_E$ , c'est-à-dire montrer que $\lim_{\mathbf{x} \to \mathbf{0}_E} \|f(\mathbf{x})\|_F = 0$ car $f(\mathbf{0}_E) = \mathbf{0}_F$ . 

Soit $\mathbf{x}$ un vecteur de $E$ de composantes $(x_{1},\ldots ,x_{n})$ dans la base $\mathcal{B}$ ; on a $\mathbf{x} = \sum_{k = 1}^{n}x_{k}\mathbf{e}_{k}$ et $f$ étant linéaire, $f(\mathbf{x}) = \sum_{k = 1}^{n}x_{k}f(\mathbf{e}_{k})$ . On en déduit, en utilisant les propriétés de la norme, que 

$$
\| f (\mathbf {x}) \| _ {F} = \left\| \sum_ {k = 1} ^ {n} x _ {k} f (\mathbf {e} _ {k}) \right\| _ {F} \leqslant \sum_ {k = 1} ^ {n} \| x _ {k} f (\mathbf {e} _ {k}) \| _ {F} = \sum_ {k = 1} ^ {n} | x _ {k} | \| f (\mathbf {e} _ {k}) \| _ {F}.
$$

Pour tout $k \in \{1, \ldots, n\}$ , on a $|x_k| \leqslant \max_{1 \leqslant i \leqslant n} |x_i| = \| \mathbf{x} \|_\infty$ d'où 

$$
0 \leqslant \| f (\mathbf {x}) \| _ {F} \leqslant C   \| \mathbf {x} \| _ {\infty} \quad \text { où } \quad C = \sum_ {k = 1} ^ {n} \| f (\mathbf {e} _ {k}) \| _ {F}.
$$

Toute norme sur $E$ étant équivalente $^{(53)}$ à la norme $\|\cdot\|_{\infty}$ , on en déduit par le théorème d'encadrement que $\lim_{\mathbf{x}\to\mathbf{0}_{E}}\|f(\mathbf{x})\|_{F}=0$ . 

On sera attentif au fait que le théorème 9.4 n'est valide que dans le cas où $E$ un $\mathbb{K}$ -espace vectoriel de dimension finie. Il existe des applications linéaires qui ne sont pas continues. C'est le cas, voir l'exercice 9.12, de la forme linéaire $f: h \in \mathcal{C}^0([0,1],\mathbb{R}) \longmapsto h(1)$ qui n'est pas continue sur $\mathcal{C}^0([0,1],\mathbb{R})$ muni de la norme $\| \cdot \|_1$ définie par $\|h\|_1 = \int_0^1 |h(x)| \, \mathrm{d}x$ . 

## Continuité des applications bilinéaires

En complément au théorème 9.3 concernant la continuité des applications linéaires, le théorème suivant permet de caractériser la continuité des applications bilinéaires (voir la définition 8.1 p. 438). La vérification de ces propriétés reprend le principe de la démonstration du théorème 9.3 et est laissée en exercice. 

THÉORÈME 9.5 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{R}$ -espaces vectoriels normés et $f$ une application bilinéaire de $E \times E$ dans $F$ . Les assertions suivantes sont équivalentes :  
1. l'application $f$ est continue sur $E \times E$ ;  
2. l'application $f$ est continue en $(\mathbf{0}_E, \mathbf{0}_E)$ (où $\mathbf{0}_E$ est le vecteur nul dans $E$ );  
3. l'application $f$ est bornée sur $\overline{B}(\mathbf{0}_E, 1) \times \overline{B}(\mathbf{0}_E, 1)$ (où $\overline{B}(\mathbf{0}_E, 1)$ désigne la boule fermée de centre $\mathbf{0}_E$ et de rayon unité dans $E$ );  
4. il existe un réel positif $C$ tel que pour tout $(\mathbf{x}, \mathbf{y}) \in E^2$ : $\| f(\mathbf{x}, \mathbf{y}) \|_F \leqslant C \| \mathbf{x} \|_E \| \mathbf{y} \|_E$ . 

## Exemples

1. Soit $E$ un espace préhilbertien (i.e. un $\mathbb{R}$ -espace vectoriel muni d'un produit scalaire $\varphi$ ). La forme bilinéaire symétrique $f$ qui à deux vecteurs $\mathbf{x}$ et $\mathbf{y}$ de $E$ associe le produit scalaire $\varphi(\mathbf{x},\mathbf{y})$ est continue sur $E\times E$ lorsque $E$ est muni de la norme $\| \cdot \|$ associée au produit scalaire $^{(54)}$ . En effet, d'après l'inégalité de Cauchy-Schwarz $^{(55)}$ , pour tous $\mathbf{x}$ et $\mathbf{y}$ dans $E$ on a 

$$
| f (\mathbf {x}, \mathbf {y}) | = | \varphi (\mathbf {x}, \mathbf {y}) | \leqslant \sqrt {\varphi (\mathbf {x} , \mathbf {x}) \varphi (\mathbf {y} , \mathbf {y})} = \| \mathbf {x} \| \cdot \| \mathbf {y} \|.
$$

La quatrième assertion du théorème 9.5 est établie et permet de conclure que $f$ est continue sur $E \times E$ . 

2. Dans l'algèbre $\mathbb{K}[X]$ des polynômes à coefficients dans $\mathbb{K}$ , considérons l'application bilinéaire symétrique $f:(P,Q)\in\mathbb{K}[X]\times\mathbb{K}[X]\mapsto P\times Q\in\mathbb{K}[X]$ qui à deux polynômes associe leur produit. Munissons $\mathbb{K}[X]$ de la norme $\|\cdot\|_{1}$ définie pour tout $P=\sum_{k=0}^{p}a_{k}X^{k}$ par $\|P\|_{1}=\sum_{k=0}^{p}|a_{k}|$ . Pour tous polynômes $P=\sum_{k=0}^{p}a_{k}X^{k}$ et $Q=\sum_{k=0}^{q}b_{k}X^{k}$ de $\mathbb{K}[X]$ , on a $P\times Q=\sum_{k=0}^{p+q}c_{k}X^{k}$ où $c_{k}=\sum_{\ell=0}^{k}a_{\ell}b_{k-\ell}$ et 

$$
\begin{array}{r l} \| f (P, Q) \| _ {1} = & \| P \times Q \| _ {1} = \sum_ {k = 0} ^ {p + q} | c _ {k} | = \sum_ {k = 0} ^ {p + q} \Big | \sum_ {\ell = 0} ^ {k} a _ {\ell} b _ {k - \ell} \Big | \\ & \leqslant \sum_ {k = 0} ^ {p + q} \sum_ {\ell = 0} ^ {k} | a _ {\ell} b _ {k - \ell} | = \sum_ {i = 0} ^ {p} \sum_ {j = 0} ^ {q} | a _ {i} | | b _ {j} | = \sum_ {i = 0} ^ {p} | a _ {i} | \sum_ {j = 0} ^ {q} | b _ {j} | = \| P \| _ {1} \| Q \| _ {1}. \end{array}
$$

La quatrième assertion du théorème 9.5 permet de conclure que $f$ est continue sur $\mathbb{K}[X] \times \mathbb{K}[X]$ lorsque $\mathbb{K}[X]$ est muni de la norme $\|\cdot\|_1$ . 

3. Si on munit $\mathbb{K}[X]$ de la norme $\| \cdot \|_{\infty}$ définie pour tout $P = \sum_{k=0}^{p} a_k X^k$ par $\| P \|_{\infty} = \max_{k \in \{0, \ldots, p} |a_k|$ alors l'application bilinéaire symétrique $f$ qui à deux polynômes associe leur produit n'est pas continue. Pour l'établir, nous allons montrer que $f$ n'est pas bornée sur la boule unité fermée dans $\mathbb{K}[X] \times \mathbb{K}[X]$ pour la norme $\| \cdot \|_{\infty}$ que l'on note $\overline{B}(0,1)$ (on a recours à la troisième assertion du théorème 9.5). Pour $n \in \mathbb{N}$ , soit $P_n = \sum_{k=0}^{n} X^k$ ; on a $\| P_n \|_{\infty} = 1$ donc $P_n$ appartient à la boule fermée unité. De plus, $f(P, P) = P \times P = \sum_{k=0}^{2n} c_k X^k$ où $c_k = \min(k+1, 2n-k+1)$ donc $\| f(P, P) \|_{\infty} = \max_{k \in \{0, \ldots, 2n\}} |c_k| = n+1$ . Comme $\lim_{n \to +\infty} \| f(P, P) \|_{\infty} = +\infty$ , on en déduit que $f$ n'est pas bornée sur $\overline{B}(0,1)$ donc que $f$ n'est pas continue pour la norme $\| \cdot \|_{\infty}$ . 

## 9.4 Le théorème du point fixe

Le théorème du point fixe est un résultat essentiel en mathématiques pour la résolution d'équations. Il indique qu'une fonction $f$ admet, sous certaines conditions, un unique point fixe, c'est-à-dire qu'il existe un unique élément $\zeta$ solution de l'équation $f(x)=x$ . De plus, le théorème du point fixe fournit une méthode permettant de calculer une approximation de la solution lorsque celle-ci ne peut être déterminée explicitement. Signalons que la recherche des zéros d'une fonction numérique $g$ donnée, i.e. la résolution de l'équation $g(x)=0$ se ramène à la recherche des points fixes de la fonction $f:x\in\mathbb{K}\mapsto g(x)-x\in\mathbb{K}$ . Outre la résolution d'équations d'inconnue réelle ou complexe, le théorème du point fixe s'applique notamment à l'étude des solutions d'équations dites « fonctionnelles » (l'inconnue est une fonction) dont les équations différentielles. 

DÉFINITION 9.10 (Point fixe)
Soit f une application d'un ensemble E dans lui-même. On appelle point fixe de f tout élément x de E tel que $f(x) = x$ . 

Remarque Si $f(E) \cap E = \varnothing$ alors $f$ ne peut pas avoir de point fixe dans $E$ . 

THÉORÈME 9.6 (Théorème du point fixe de Banach)
Soit $(E, d)$ un espace métrique complet et $f$ une application de $E$ dans $E$ . Si $f$ est contractante $^{(56)}$ alors $f$ admet un unique point fixe. De plus, quel que soit l'élément $\alpha$ de $E$ , la suite $(u_n)_n$ définie par $u_0 = \alpha$ et $u_{n+1} = f(u_n)$ converge vers ce point fixe. 

Démonstration $\geq$ Soit $\alpha\in E$ ; comme $E$ est complet, pour montrer que la suite $(u_{n})_{n}$ définie par 

$$
\left\{ \begin{array}{l l} u _ {0} = \alpha , \\ u _ {n + 1} = f (u _ {n}) & \forall n \in \mathbb {N} \end{array} \right.
$$

converge, il suffit de montrer qu'il s'agit d'une suite de Cauchy dans $E$ . L'application $f$ étant contractante de rapport $k \in [0,1]$ , un raisonnement par récurrence permet d'établir que pour tout $i \in \mathbb{N}$ , on a 

$$
d (u _ {i + 1}, u _ {i}) \leqslant k ^ {i} d (u _ {1}, u _ {0}).
$$

Soient m et n deux entiers tels que $m \geqslant n \geqslant 0$ ; en utilisant la première inégalité triangulaire et les propriétés des progressions géométriques $^{(57)}$ , on obtient : 

$$
\begin{array}{r c l} d (u _ {m}, u _ {n}) & \leqslant & \sum_ {i = n} ^ {m - 1} d (u _ {i + 1}, u _ {i}) \leqslant \sum_ {i = n} ^ {m - 1} k ^ {i} d (u _ {1}, u _ {0}) = d (u _ {1}, u _ {0}) k ^ {n} \sum_ {j = 0} ^ {m - n - 1} k ^ {j} \\ & = & d (u _ {1}, u _ {0}) k ^ {n} \frac {1 - k ^ {m - n}}{1 - k} \leqslant \frac {k ^ {n}}{1 - k} d (u _ {1}, u _ {0}). \end{array}
$$

Puisque $k \in [0,1[$ , la suite réelle positive de terme général $v_n = \frac{k^n}{1-k} d(u_1, u_0)$ converge vers 0; on a donc 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N \Longrightarrow \frac {k ^ {n}}{1 - k} d (u _ {1}, u _ {0}) \leqslant \varepsilon\right).
$$

On en déduit que 

$$
\forall \varepsilon_ {,} \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad ((n \geqslant N \text {et} m \geqslant N) \Longrightarrow d (u _ {m}, u _ {n}) \leqslant \varepsilon),
$$

ce qui signifie que la suite $(u_n)_n$ est une suite de Cauchy dans $E$ . Comme $E$ est complet, la suite $(u_n)_n$ converge dans $E$ vers un élément $\zeta$ de $E$ . 

D'après la proposition 9.16 p. 559, puisque $f$ est une application contractante sur $E$ , elle est continue sur $E$ . On déduit de la proposition 9.8 que la suite de terme général $f(u_n)$ converge vers $f(\zeta)$ . La relation $u_{n+1} = f(u_n)$ pour tout $n \in \mathbb{N}$ exprime le fait que les deux suites de terme général $f(u_n)$ et $u_{n+1}$ sont égales et donc qu'elles ont même limite. Comme la première converge vers $f(\zeta)$ et que la seconde converge vers $\zeta$ , on en déduit que $\zeta = f(\zeta)$ , autrement dit que $\zeta$ est un point fixe de $f$ . 

$\triangleright$ Montrons à présent que $f$ ne peut pas admettre deux points fixes $\zeta$ et $\eta$ distincts. Puisque $f$ est une application contractante sur $E$ , il existe un réel $k \in [0,1[$ tel que: $\forall(x,y) \in E^{2} \quad d(f(x), f(y)) \leqslant k \, d(x,y)$ . On a alors, 

$$
d (\zeta , \eta) = d (f (\zeta), f (\eta)) \leqslant k d (\zeta , \eta)
$$

et par conséquent : $(k-1)d(\zeta,\eta)\geqslant0$ . Puisque $k\in[0,1]$ on a k-1<0 ce qui impose que $d(\zeta,\eta)=0$ c'est-à-dire $\eta=\zeta$ . 

## Remarques

1. L'hypothèse 1-lipschitzienne n'est pas suffisante pour assurer l'existence et l'unicité du point fixe. L'exemple de la fonction identité qui est lipschitzienne de rapport 1 pour la distance euclidienne sur $\mathbb{R}$ montre qu'il n'y a pas forcement unicité. L'exemple de la translation $f: \mathbf{x} \in E \mapsto \mathbf{x} + \mathbf{a}$ (où $\mathbf{a} \in E$ , $\mathbf{a} \neq \mathbf{0}_E$ ) qui est aussi lipschitzienne de rapport 1 montre qu'il n'y a pas toujours existence. 

2. La condition $d(f(x), f(y)) < d(x, y)$ pour tout $(x, y) \in E^2$ n'est pas suffisante pour assurer l'existence et l'unicité du point fixe. Par exemple, l'application $f: x \in \mathbb{R} \mapsto \sqrt{1 + x^2}$ n'a pas de point fixe bien que pour tous réels $x$ et $y$ on ait $^{(58)}$ $|f(x) - f(y)| < |x - y|$ . 

3. Il se peut que $f$ ne soit pas contractante sur l'espace vectoriel $E$ tout entier mais seulement sur une partie $A \subset E$ . Dans ce cas, le théorème s'applique encore à condition que $f(A) \subset A$ et que $A$ soit fermé $^{(59)}$ . 

Exercice 9.10 Soient $(E, \|\cdot\|)$ un espace de Banach et $f$ une application continue de $E$ dans $E$ . Montrer que s'il existe $n \in \mathbb{N}^*$ tel que l'application $f^n = f \circ f \circ \cdots \circ f$ (n fois) est contractante alors l'application $f$ admet un point fixe et que celui-ci est unique. 

Le théorème du point fixe de Banach indique qu'une application contractante d'un espace métrique complet dans lui-même admet un unique point fixe et fournit une suite qui converge vers cet unique point fixe. Cette suite permet d'un point de vue pratique de calculer une valeur approchée du point fixe lorsque celui-ci ne peut pas être calculé explicitement. La proposition suivante nous donne une majoration de l'erreur commise si l'on considère le n-ème terme de la suite comme valeur approchée du point fixe. 

PROPOSITION 9.24 Soit $(E,d)$ un espace métrique complet et $f$ une application de $E$ dans $E$ contractante de rapport $k\in [0,1[$ . Pour tout $\alpha \in E$ , la suite $(u_n)_n$ définie par $u_0 = \alpha$ et $u_{n + 1} = f(u_n)$ , qui converge vers l'unique point fixe $\zeta$ de $f$ , vérifie (60) pour tout $n\in \mathbb{N}$ : 

$$
d (u _ {n}, \zeta) \leqslant \frac {k ^ {n}}{1 - k} d (u _ {1}, u _ {0}) \quad e t \quad d (u _ {n}, \zeta) \leqslant k ^ {n} d (u _ {0}, \zeta).
$$

Démonstration $\geq$ Pour tous $N\in\mathbb{N}^{*}$ et $n\in\mathbb{N}$ , on obtient en utilisant l'inégalité triangulaire : 

$$
\begin{array}{r c l} d (u _ {n}, \zeta) & \leqslant & d (u _ {n}, u _ {n + 1}) + d (u _ {n + 1}, u _ {n + 2}) + \ldots \\ & & \dots + d (u _ {n + N}, u _ {n + N + 1}) + d (u _ {n + N + 1}, \zeta) \\ & = & \sum_ {j = n} ^ {N + n} d (u _ {j}, u _ {j + 1}) + d (u _ {n + N + 1}, \zeta). \end{array}\tag{16}
$$

Or, comme $f$ est contractante de rapport $k \in [0,1[$ , on a pour tout $j \in \mathbb{N}^*$ : 

$$
d (u _ {j}, u _ {j + 1}) = d (f (u _ {j - 1}), f (u _ {j})) \leqslant k d (u _ {j - 1}, u _ {j}).
$$

On montre par récurrence que cela implique que pour tout $j \in \mathbb{N}$ , on a: $d(u_j, u_{j+1}) \leqslant k^j$ $d(u_1, u_0)$ . On déduit alors de l'inégalité (16) que pour tous $N \in \mathbb{N}^*$ et $n \in \mathbb{N}$ on a $^{(61)}$ 

$$
\begin{array}{r c l} d (u _ {n}, \zeta) & \leqslant & \sum_ {j = n} ^ {N + n} k ^ {j} d (u _ {1}, u _ {0}) + d (u _ {n + N + 1}, \zeta) \\ & = & k ^ {n} \frac {1 - k ^ {N + 1}}{1 - k} d (u _ {1}, u _ {0}) + d (u _ {n + N + 1}, \zeta). \end{array}
$$

D'après le théorème 9.6, la suite $(u_n)_n$ converge vers $\zeta$ ; en considérant la limite quand $N$ tend vers $+\infty$ dans l'inégalité précédente, on obtient $^{(62)}$ : 

$$
\forall n \in \mathbb {N} \quad d (u _ {n}, \zeta) \leqslant \frac {k ^ {n}}{1 - k} d (u _ {1}, u _ {0}).
$$

$\triangleright$ La seconde partie de la proposition se démontre par récurrence sur $n$ . Pour $n = 0$ , l'inégalité qui s'écrit $d(u_1, u_0) \leqslant d(u_1, u_0)$ est vraie. Supposons la relation vraie pour un entier $n$ donné. En utilisant successivement le fait que $\zeta$ est point fixe de $f$ , que $f$ est contractante de rapport $k$ puis l'hypothèse de récurrence, on obtient 

$$
d (u _ {n + 1}, \zeta) = d (f (u _ {n}), f (\zeta)) \leqslant k d (u _ {n}, \zeta) \leqslant k k ^ {n} d (u _ {1}, u _ {0}) = k ^ {n + 1} d (u _ {1}, u _ {0}).
$$

La relation est donc encore vraie pour l'entier $n + 1$ . On en conclut que la relation est vraie pour tout $n \in N$ . □ 

Application du théorème du point fixe à la résolution de systèmes d'équations non linéaires 

Le théorème du point fixe joue un rôle essentiel dans l'étude et la résolution de systèmes d'équations non linéaires. Intéressons-nous par exemple à la résolution du système 

$$
\left\{ \begin{array}{r c l} x _ {1} & = & \lambda_ {1} \cos (x _ {2}) \\ x _ {2} & = & \lambda_ {2} \sin (x _ {1}) \end{array} \right.\tag{S}
$$

où $\lambda_{1}$ et $\lambda_{2}$ désignent deux réels appartenant à ] - 1,1[. Les solutions de ce système sont les points fixes de l'application 

$$
\Phi : (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (\lambda_ {1} \cos (x _ {2}), \lambda_ {2} \sin (x _ {1})) \in \mathbb {R} ^ {2}.
$$

On peut remarquer que $\Phi(\mathbb{R}^{2}) =] - \lambda_{1}, \lambda_{1}[ \times ] - \lambda_{2}, \lambda_{2}[ \subset [-1, 1]^{2}$ ce qui implique que les points fixes de $\Phi$ appartiennent nécessairement à $D = [-1, 1]^{2}$ . L'espace vectoriel $\mathbb{R}^{2}$ muni de l'une quelconque de ses normes est un espace de Banach, voir la proposition 7.18 p. 408. Par ailleurs, $D$ est un sous-ensemble fermé de $\mathbb{R}^{2}$ donc il est complet, voir la proposition 7.19 p. 412. Pour pouvoir utiliser le théorème du point fixe, il reste à montrer que $\Phi$ est contractante dans $\mathbb{R}^{2}$ que l'on munit de la norme infinie. Soient $\mathbf{x} = (x_{1}, x_{2})$ et $\mathbf{y} = (y_{1}, y_{2})$ deux éléments de $\mathbb{R}^{2}$ ; on a 

$$
\left\| \Phi (\mathbf {x}) - \Phi (\mathbf {y}) \right\| _ {\infty} = \max \left(\lambda_ {1} | \cos (x _ {2}) - \cos (y _ {2}) |, \lambda_ {2} | \sin (x _ {1}) - \sin (y _ {1}) |\right).
$$

Or, 

$$
\begin{array}{r c l} | \cos (x _ {2}) - \cos (y _ {2}) | & = & 2 \left| \sin \left(\frac {1}{2} (x _ {2} + y _ {2})\right) \sin \left(\frac {1}{2} (x _ {2} - y _ {2})\right) \right|, \\ | \sin (x _ {1}) - \sin (y _ {1}) | & = & 2 \left| \cos \left(\frac {1}{2} (x _ {1} + y _ {1})\right) \sin \left(\frac {1}{2} (x _ {1} - y _ {1})\right) \right|, \end{array}
$$

et pour tout $(\mathbf{x},\mathbf{y})\in D^{2}$ on a $\left|\sin \left(\frac{1}{2} (x_2 + y_2)\right)\right|\leqslant 1$ et $\left|\cos \left(\frac{1}{2} (x_1 + y_1)\right)\right|\leqslant 1$ . Par ailleurs, comme pour tout $u\in \mathbb{R}$ on a $|\sin (u)|\leqslant |u|$ , on en déduit que 

$$
\left\| \Phi (\mathbf {x}) - \Phi (\mathbf {y}) \right\| _ {\infty} \leqslant \max \left(\left| \lambda_ {1} \right| \left| x _ {1} - y _ {1} \right|, \left| \lambda_ {2} \right| \left| x _ {2} - y _ {2} \right|\right) \leqslant \max \left(\left| \lambda_ {1} \right|, \left| \lambda_ {2} \right|\right) \| \mathbf {x} - \mathbf {y} \| _ {\infty}.
$$

L'application $\Phi$ est donc une application contractante de $D$ dans $D$ de rapport $k = \max(|\lambda_1|, |\lambda_2|) < 1$ pour la norme infinie. Le théorème du point fixe permet de conclure que $\Phi$ admet un unique point fixe dans $D$ . Cela signifie que le système $(S)$ admet une unique solution $\tilde{\mathbf{x}}$ appartenant à $D$ . 

On peut obtenir une valeur approchée de cette solution en considérant la suite $(\mathbf{u}_{n})_{n}$ définie par la relation de récurrence $\mathbf{u}_{n+1} = \Phi(\mathbf{u}_{n})$ à partir d'une valeur $\mathbf{u}_{0} = (u_{0}^{(1)}, u_{0}^{(2)})$ quelconque. D'après la proposition 9.24, le n-ième terme de cette suite est une approximation du point fixe recherché et l'erreur commise est inférieure à 

$$
\frac {k ^ {n}}{1 - k} \left\| \mathbf {u} _ {1} - \mathbf {u} _ {0} \right\| _ {\infty} = \frac {k ^ {n}}{1 - k} \max \left(\left| \lambda_ {1} \cos (u _ {0} ^ {(2)}) - u _ {0} ^ {(1)} \right|, \left| \lambda_ {2} \sin (u _ {0} ^ {(1)}) - u _ {0} ^ {(2)} \right|\right).
$$

L'erreur est donc majorée par $M_{n}=2k^{n}/(1-k)$ . 

Considérons le cas où $\lambda_{1} = \lambda_{2} = \frac{1}{2}$ . On obtiendra une valeur approchée de la solution avec une erreur inférieure à $10^{-3}$ en prenant $n$ tel que $M_{n} \leqslant 10^{-3}$ . Cette valeur correspond à $n = 12$ . Le programme MAPLE ci-dessous met en œuvre l'approche qui vient d'être décrite pour calculer une valeur approchée de $\tilde{\mathbf{x}}$ . 

```txt
> lambda1:=1/2: lambda2:=1/2: k:=max(abs(lambda1),abs(lambda2)):
> Phi:= x->[lambda1*cos(x[2]),lambda2*sin(x[1])]:
> err:=10^(-3): n:=ceil(solve(2*k^x/(1-k)=err,x)):
> u:=array(0..n): u[0]:= [0,0]:
> for i from 1 to n do
    u[i]:=evalf(Phi(u[i-1]),4):
    od;

    u[1] := [.5000, 0.]
    u[2] := [.5000, .2397]
    u[3] := [.4857, .2397]
    u[4] := [.4857, .2334]
    u[5] := [.4864, .2334]
    u[6] := [.4864, .2337]
    u[7] := [.4864, .2337]
    u[8] := [.4864, .2337]
    u[9] := [.4864, .2337]
    u[10] := [.4864, .2337]
    u[11] := [.4864, .2337]
    u[12] := [.4864, .2337] 
```

On peut constater qu'à partir de $u_{5}$ la valeur approchée de la solution n'évolue plus si l'on s'intéresse à une précision de $10^{-3}$ . Cela est à mettre en relation avec la fait que la valeur n = 12 a été obtenue en effectuant une majoration de l'erreur commise ; l'erreur réelle étant en général inférieure au majorant obtenu. 

Le théorème du point fixe a également un rôle dans l'étude des équations dites « intégrales » comme l'illustre l'exercice suivant. 

Exercice 9.11 Soient $f \in \mathcal{C}^0([0,1],\mathbb{R})$ et $k \in \mathcal{C}^0([0,1]^2,\mathbb{R})$ telle que $\sup_{(x,y) \in [0,1]^2} |k(x,y)| = \frac{1}{2}$ . On considère l'application $\phi$ qui à une application $g \in \mathcal{C}^0([0,1],\mathbb{R})$ associe l'application $\phi(g)$ est définie par 

$$
\forall x \in [ 0, 1 ] \quad \phi (g) (x) = f (x) + \int_ {0} ^ {1} k (x, y) g (y) \mathrm{d} y.
$$

En utilisant le théorème du point fixe, montrer qu'il existe une unique application $g \in \mathcal{C}^{0}([0,1],\mathbb{R})$ solution de l'équation de Volterra $^{(63)}$ : 

$$
\forall x \in [ 0, 1 ] g (x) = f (x) + \int_ {0} ^ {1} k (x, y) g (y) \mathrm{d} y.
$$

## Application du théorème du point fixe à l'étude d'équations différentielles

Le théorème du point fixe est également un outil important pour l'étude et la résolution de certaines équations différentielles. Nous allons l'illustrer au travers d'exemples. 

Considérons l'équation différentielle linéaire du premier ordre 

$$
y ^ {\prime} (t) + t y (t) = t ^ {2}\tag{17}
$$

sur l'intervalle $I = [0,1]$ sous la condition initiale $y(0) = 1$ . L'équation homogène associée à (17) admet pour solution générale $y_0: x \in I \mapsto C \mathrm{e}^{-x^2/2}$ où $C$ désigne une constante réelle. On peut penser avoir recours à la méthode de la variation de la constante pour déterminer une solution particulière de l'équation (17): une solution particulière est de la forme $y_1: x \in I \mapsto C(x) \mathrm{e}^{-x^2/2}$ où $C(x) = \int x^2 \mathrm{e}^{-x^2/2} \mathrm{d}x$ . Malheureusement, cette primitive n'est pas exprimable à l'aide des fonctions usuelles. 

Le théorème du point fixe permet toutefois de construire une suite de fonctions qui converge vers la solution y de notre équation. On peut remarquer que cette solution y vérifie pour tout $t \in I$ , 

$$
y (t) = y (0) + \int_ {0} ^ {t} y ^ {\prime} (s) \mathrm{d} s = 1 + \int_ {0} ^ {t} \left(s ^ {2} - s y (s)\right) \mathrm{d} s;
$$

elle est donc point fixe de l'application $\Phi : \varphi \in \mathcal{C}^0(I, \mathbb{R}) \mapsto \Phi(\varphi) \in \mathcal{C}^0(I, \mathbb{R})$ où pour tout $x \in I$ , 

$$
\Phi (\varphi) (x) = 1 + \int_ {0} ^ {x.} \left(s ^ {2} - s \varphi (s)\right) \mathrm{d} s.
$$

Munissons l'espace vectoriel $\mathcal{C}^{0}(I,\mathbb{R})$ de la norme infinie et montrons que $\Phi$ est contractante dans $(\mathcal{C}^{0}(I,\mathbb{R}),\|\cdot\|_{\infty})$ . Soient $\varphi_{1}$ et $\varphi_{2}$ deux applications continues sur $I$ et $x\in I$ ; on a 

$$
\begin{array}{r c l} | \Phi (\varphi_ {1}) (x) - \Phi (\varphi_ {2} (x)) | & = & \left| \int_ {0} ^ {x} \bigl (s ^ {2} - s \varphi_ {1} (s) \bigr)   \mathrm{d} s - \int_ {0} ^ {x} \bigl (s ^ {2} - s \varphi_ {2} (s) \bigr)   \mathrm{d} s \right| \\ & = & \left| \int_ {0} ^ {x} s \bigl (\varphi_ {1} (s) - \varphi_ {2} (s) \bigr)   \mathrm{d} s \right|   \leqslant   \int_ {0} ^ {x} | s | \bigl | \varphi_ {1} (s) - \varphi_ {2} (s) \bigr |   \mathrm{d} s. \end{array}
$$

Or, pour tout $s \in [0, x]$ on a 

$$
\left| \varphi_ {1} (s) - \varphi_ {2} (s) \right| \leqslant \sup _ {t \in [ 0, x ]} \left| \varphi_ {1} (t) - \varphi_ {2} (t) \right| \leqslant \sup _ {t \in I} \left| \varphi_ {1} (t) - \varphi_ {2} (t) \right|
$$

et $\int_0^x |s|\mathrm{d}s = \int_0^x s\mathrm{d}s = \frac{1}{2} x^2\leqslant \frac{1}{2}$ . On en déduit que pour tout $x\in I$ on a 

$$
\left| \Phi (\varphi_ {1}) (x) - \Phi (\varphi_ {2} (x)) \right| \leqslant \frac {1}{2} \| \varphi_ {1} - \varphi_ {2} \| _ {\infty},
$$

ce qui implique que $\| \Phi (\varphi_1) - \Phi (\varphi_2)\|_{\infty}\leqslant \frac{1}{2}\| \varphi_1 - \varphi_2\|_{\infty}$ . Ainsi, l'application $\Phi$ est contractante dans $(\mathcal{C}^0 (I,\mathbb{R}),\| \cdot \|_{\infty})$ qui est un espace de Banach (voir p. 403) et le théorème du point fixe indique que la suite de fonctions $(f_n)_n$ définie par la relation de récurrence $f_{n + 1} = \Phi (f_n)$ converge quel que soit le choix de la fonction $f_0$ vers l'unique point fixe de $\Phi$ . Ce point fixe coïncide sur $I$ avec la solution de l'équation différentielle (17) sous la condition initiale $y(0) = 1$ . On peut établir en utilisant un raisonnement par récurrence que si $f_0$ est une fonction polynomiale de degré $p$ , alors $f_{n}$ est une fonction polynomiale de degré $p + n$ pour tout $n\in \mathbb{N}^*$ . Cela permet de construire très facilement une suite de fonctions qui converge vers la solution recherchée. Illustrons cette étude avec MAPLE. 

```txt
> N:=10: f:=array(0..N);
> Phi := phi -> unapply(y0 + int(g(t) - t * phi(t), t = 0..x), x):
> f[0] := x-> 1;
> for n from 1 to N do
    f[n] := Phi(f[n-1]);
    od;
> plot([seq(f[i](x), i=1..N)], x=0..1.1); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/4a21267be232275f1932abc11516c9cedfc449976b71549166773d925ec16910.jpg)


Graphiquement, on remarque que la suite de fonctions polynomiales $(f_{n})_{n}$ converge très rapidement. Le tracé plus sombre, correspondant à la superposition des représentations graphiques des fonctions $f_{4}$ à $f_{10}$ , donne la forme de la représentation graphique de notre solution. D'après la proposition 9.24, l'écart entre le n-ième terme de la suite $(f_{n})_{n}$ et la solution exacte mesuré par la distance subordonnée à la norme infinie est majoré par 

$$
2 ^ {1 - n} \| f _ {1} - f _ {0} \| _ {\infty} = 2 ^ {1 - n} \sup _ {x \in [ 0, 1 ]} \left| \frac {1}{3} x ^ {3} - \frac {1}{2} x ^ {2} \right| = \frac {2 ^ {- n}}{3}.
$$

Ainsi, $f_{n}$ sera une approximation de la solution avec une erreur inférieure à 1 pour cent pour $n$ tel que $2^{-n} / 3 \leqslant 10^{-2}$ soit pour $n \geqslant -\ln (310^{-2}) / \ln (2)$ . La fonction polynomiale $f_{6}$ convient; son expression est 

$$
\begin{array}{l} f _ {6} (x) = - \frac {1}{1 3 5 1 3 5} x ^ {1 3} + \frac {1}{4 6 0 8 0} x ^ {1 2} + \frac {1}{1 0 3 9 5} x ^ {1 1} - \frac {1}{3 8 4 0} x ^ {1 0} - \frac {1}{9 4 5} x ^ {9} + \frac {1}{3 8 4} x ^ {8} \\ \qquad + \frac {1}{1 0 5} x ^ {7} - \frac {1}{4 8} x ^ {6} - \frac {1}{1 5} x ^ {5} + \frac {1}{8} x ^ {4} + \frac {1}{3} x ^ {3} - \frac {1}{2} x ^ {2} + 1. \end{array}
$$

Insistons sur le fait que $2^{-n}/3$ est un majorant de l'erreur maximale commise sur l'intervalle $[0,1]$ ; l'erreur réellement commise peut être très inférieure à ce majorant. 

## 9.5 Exercices de synthèse

## Exercice 9.12

1 - Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{K}$ -espaces vectoriels normés et $f$ une application linéaire de $E$ dans $F$ vérifiant la propriété suivante : pour toute suite $(\mathbf{x}_n)_n$ d'éléments de $E$ convergeant pour $\| \cdot \|_E$ vers $\mathbf{0}_E$ , la suite de terme général $f(\mathbf{x}_n)$ est bornée dans $(F, \| \cdot \|_F)$ . 

a) Montrer que $^{(64)}$ si une suite $(\mathbf{y}_n)_n$ d'éléments de E converge vers $\mathbf{0}_E$ alors la suite de terme général $f(\mathbf{y}_n)$ converge vers $\mathbf{0}_F$ . 

b) En déduire que $f$ est une application continue sur $E$ . 

2 - a) Montrer, en utilisant le résultat établi à la question précédente, que la forme linéaire $f: h \in \mathcal{C}^{0}([0,1],\mathbb{R}) \mapsto h(1)$ n'est pas continue si $\mathcal{C}^{0}([0,1],\mathbb{R})$ est muni de la norme: $h \in \mathcal{C}^{0}([0,1],\mathbb{R}) \mapsto \int_{0}^{1}|h(x)| \, dx$ (norme de la convergence en moyenne, notée $\|\cdot\|_{1}$ ). 

b) Montrer que $f$ est une application continue de $(\mathcal{C}^{0}([0,1],\mathbb{R}),\|\cdot\|_{\infty})$ dans $\mathbb{R}$ . 

## Exercice 9.13

Soit $b$ une fonction positive et continue sur $[0,T]$ (où $T\in\mathbb{R}_{+}^{*}$ est fixé). On s'intéresse au problème suivant $^{(65)}$ : trouver $y\in\mathcal{C}^{1}([0,T],\mathbb{R})$ telle que 

$$
\left\{ \begin{array}{r c l l} y ^ {\prime} (t) & = & b (t) & \forall t \in [ 0, T ] \\ y (0) & = & \sqrt {1 + y (T)} \end{array} \right..\tag{P}
$$

1 - Justifier que résoudre le problème $(\mathcal{P})$ revient à trouver $y \in \mathcal{C}^0([0, T], \mathbb{R})$ telle que 

$$
\forall t \in [ 0, T ] \qquad y (t) = \sqrt {1 + y (T)} + \int_ {0} ^ {t} b (s) \mathrm{d} s.
$$

2 - Dans $\mathcal{C}^0([0,T],\mathbb{R})$ muni de la norme uniforme, montrer que l'ensemble $A$ des fonctions positives est complet. 

3 - En utilisant le théorème du point fixe, montrer que le problème (P) admet une unique solution. 

## Exercice 9.14

Soit $f$ une forme linéaire sur $\mathcal{C}^{0}([0,1],\mathbb{R})$ qui vérifie la propriété $(\mathcal{P})$ suivante : 

« l'image par f de toute application continue et positive 

sur [0, 1] est un réel positif. » 

Le but de cet exercice est de montrer que $f$ est une application continue de $(\mathcal{C}^0([0,1],\mathbb{R}),\| \cdot \|_\infty)$ dans $(\mathbb{R},|\cdot|)$ . 

1 - Donner un exemple d'application de $\mathcal{L}((\mathcal{C}^{0}([0,1],\mathbb{R}),\mathbb{R})$ vérifiant la propriété $(\mathcal{P})$ et calculer l'image par cette application de la fonction constante égale à 1. 

2 - a) Montrer que si $f$ est une forme linéaire sur $\mathcal{C}^0([0,1],\mathbb{R})$ vérifiant la propriété $(\mathcal{P})$ alors $f$ est une application croissante. 

b) En déduire que pour tout $h \in \mathcal{C}^0([0,1],\mathbb{R})$ on a $|f(h)| \leqslant f(|h|)$ puis que $f(|h|) \leqslant \| h\|_{\infty} f(\mathbf{1})$ où $\mathbf{1}$ désigne la fonction constante égale à 1. 

3 - Montrer que $f$ est une application continue de $(\mathcal{C}^0([0,1],\mathbb{R}),\| \cdot \|_\infty)$ dans $(\mathbb{R},|\cdot|)$ et calculer la norme linéaire de $f$ . 

## 9.6 Solutions des exercices

## SOLUTION DE L'EXERCICE 9.1

Puisque $\delta_E$ est une distance sur $E$ équivalente à $d_E$ , il existe $C_1, C_2 \in \mathbb{R}_+^*$ tels que $C_1 d_E \leqslant \delta_E \leqslant C_2 d_E$ et puisque $\delta_F$ est une distance sur $F$ équivalente à $d_F$ , il existe $C_1', C_2' \in \mathbb{R}_+^*$ tels que $C_1' d_F \leqslant \delta_F \leqslant C_2' d_F$ . On en déduit que pour tout $(x, y) \in E^2$ on a 

$$
\delta_ {F} (f (x), f (y)) \leqslant C _ {2} ^ {\prime} d _ {F} (f (x), f (y)) \leqslant C _ {2} ^ {\prime} k d _ {E} (x, y) \leqslant C _ {2} ^ {\prime} k C _ {1} ^ {- 1} \delta_ {E} (x, y).
$$

L'application $f$ est donc une application lipschitzienne de $(E, \delta_E)$ dans $(F, \delta_F)$ de rapport $C_2' C_1^{-1} k$ . On notera toutefois que le rapport dépend en général des distances choisies sur $E$ et $F$ . 

## SOLUTION DE L'EXERCICE 9.2

1 - a) On a 

$$
\begin{array}{r c l} U & = & f ^ {- 1} (| \alpha , + \infty |) = \{x \in E; f (x) > \alpha \}, \\ V & = & g ^ {- 1} (| - \infty , \alpha |) = \{x \in E; g (x) <   \alpha \}, \end{array}
$$

et par conséquent si $x \in U \cap V$ alors $f(x) > \alpha$ et $g(x) < \alpha$ donc $f(x) > g(x)$ ce qui implique que $x \in A$ . On en déduit que $U \cap V \subset A$ . 

Pour montrer que $A$ est ouvert, montrons que $^{(66)}$ pour tout $a \in A$ , il existe $r \in \mathbb{R}_+^*$ tel que $B(a, r) \subset A$ . Soit $a \in A$ ; on a $f(a) > g(a)$ et par conséquent $g(a) < \alpha < f(a)$ ce qui indique que $a \in U$ et $a \in V$ . Les ensembles $U$ et $V$ sont des ensembles ouverts (ils sont images réciproques d'intervalles ouverts de $\mathbb{R}$ par des fonctions continues) donc $U \cap V$ est un ensemble ouvert $^{(67)}$ . 

Comme $a$ est un élément de $U \cap V$ et que $U \cap V$ est ouvert, on en déduit qu'il existe $r \in \mathbb{R}_{+}^{*}$ tel que $B(a, r) \subset (U \cap V)$ . Pour conclure que $A$ est ouvert, il suffit d'utiliser l'inclusion $U \cap V \subset A$ . 

2 - Notons $B = \{x \in E; f(x) \leqslant g(x)\}$ ; montrer que $f(x) \leqslant g(x)$ pour tout $x \in E$ revient à montrer que $B = E$ . Par hypothèse, $D \subset B \subset E$ ce qui implique que $^{(68)}\overline{D} \subset \overline{B} \subset E$ . Or, comme $D$ est dense dans $E$ , on a $\overline{D} = E$ et par conséquent $\overline{B} = E$ . Ainsi, montrer que $B = E$ , revient à montrer que $B$ est fermé (car on a alors $\overline{B} = B$ ). L'ensemble $B$ est bien un fermé de $E$ car son complémentaire est 

$$
\mathbb {C} _ {E} B = \{x \in E; f (x) > g (x) \} = A
$$

et on a montré que $A$ est un ouvert. 

## SOLUTION DE L'EXERCICE 9.3

1 - La fonction $f: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{1}/\sqrt{x_{1}^{2} + x_{2}^{2}}$ est définie sur $\mathbb{R}_{*}^{2}$ . Sa première application partielle en $(0, 0)$ est l'application $f_{(0,0),1}: x_{1} \in \mathbb{R}^{*} \mapsto x_{1}/|x_{1}|$ . Comme celle-ci n'admet pas de limite en $0$ , on en déduit que $f$ n'a pas de limite en $(0, 0)$ . 

2 - La fonction $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto |\sin(x_1 + x_2)| / \sqrt{x_1^2 + x_2^2}$ est définie sur $\mathbb{R}_*^2$ . Comme $\sin(u) \sim u$ , on a pour tout $\lambda \in \mathbb{R}$ 

$$
f (x _ {1}, \lambda x _ {1}) = \frac {| \sin ((\lambda + 1) x _ {1}) |}{\sqrt {(1 + \lambda^ {2}) x _ {1} ^ {2}}} \sim_ {0} \frac {| \lambda + 1 |}{\sqrt {1 + \lambda^ {2}}}.
$$

On en déduit que $f$ n'a pas de limite en $(0,0)$ . 

3 - La fonction $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto \sin(x_1^2 + x_2^2) / (|x_1| + |x_2|)$ est définie sur $\mathbb{R}_*^2$ . Pour tout $\mathbf{x} = (x_1, x_2) \in \mathbb{R}_*^2$ , on a 

$$
f (x _ {1}, x _ {2}) = \frac {\sin (x _ {1} ^ {2} + x _ {2} ^ {2})}{x _ {1} ^ {2} + x _ {2} ^ {2}} \times \frac {x _ {1} ^ {2} + x _ {2} ^ {2}}{| x _ {1} | + | x _ {2} |}.
$$

Puisque $\sin (u)\sim_{0}u$ , on a $\lim_{(x_1,x_2)\to (0,0)}\frac{\sin(x_1^2 + x_2^2)}{x_1^2 + x_2^2} = 1$ . Par ailleurs, 

$$
0 \leqslant \frac {x _ {1} ^ {2} + x _ {2} ^ {2}}{| x _ {1} | + | x _ {2} |} = \frac {\| \mathbf {x} \| _ {2} ^ {2}}{\| \mathbf {x} \| _ {1}}.
$$

Comme sur $\mathbb{R}^2$ , toutes les normes sont équivalentes, il existe $C \in \mathbb{R}_+^*$ tel que $\| \mathbf{x} \|_2^2 / \| \mathbf{x} \|_1 \leqslant C \| \mathbf{x} \|^2$ . On en déduit que $\lim_{(x_1, x_2) \to (0, 0)} \frac{x_1^2 + x_2^2}{|x_1| + |x_2|} = 0$ et par conséquent que $f$ a pour limite $0$ en $(0, 0)$ . 

4 - Pour tout $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ avec $x_{1} \neq 0$ et $x_{2} \neq 0$ on a 

$$
f (x _ {1}, x _ {2}) = \frac {\ln (1 + x _ {1} x _ {2})}{x _ {1} x _ {2}} \times \frac {x _ {1} x _ {2}}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}}
$$

Comme $\lim_{(x_1,x_2)\to (0,0)}x_1x_2 = 0$ et que $\lim_{u\to 0}\frac{\ln(1 + u)}{u} = 1$ on a $\lim_{(x_1,x_2)\to (0,0)}\frac{\ln(1 + x_1x_2)}{x_1x_2} = 1$ . Par ailleurs, comme $2|x_{1}x_{2}| \leqslant x_{1}^{2} + x_{2}^{2}$ on a 

$$
0 \leqslant \frac {\left| x _ {1} x _ {2} \right|}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}} \leqslant \frac {1}{2} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} = \frac {1}{2} \| (x _ {1}, x _ {2}) \| _ {2}
$$

et d'après le théorème d'encadrement $\lim_{(x_1, x_2) \to (0, 0)} \frac{|x_1 x_2|}{\sqrt{x_1^2 + x_2^2}} = 0$ . Enfin, en restriction aux droites d'équations $x_1 = 0$ et $x_2 = 0$ , $f$ est l'application nulle donc elle admet également 0 pour limite en $(0, 0)$ . On en conclut que $\lim_{(x_1, x_2) \to (0, 0)} f(x_1, x_2) = 0$ . 

5 - La fonction $f: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{1}x_{2}^{2}/(x_{1}^{4} + x_{2}^{3})$ est définie sur $\mathbb{R}_{*}^{2}$ . Considérons l'arc paramétré $\varphi: t \in \mathbb{R} \mapsto t\mathbf{u}$ avec $\cdot\mathbf{u} = (1, \lambda)$ où $\lambda$ désigne un réel fixé dont l'image est une droite passant par l'origine. On a $(0, 0) = \varphi(0)$ et 

$$
\forall t \in \mathbb {R} \quad f (\varphi (t))) = \frac {\lambda^ {2} t ^ {3}}{t ^ {4} + \lambda^ {3} t ^ {3}} = \frac {\lambda^ {2}}{t + \lambda^ {3}}.
$$

Comme la limite en 0 de $f(\varphi(t)))$ , qui vaut $1/\lambda$ , dépend de la valeur de $\lambda$ , l'application $f$ n'a pas de limite à l'origine. 

6 - La fonction $f: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{1}x_{2}^{2}/(x_{1}^{4} + x_{2}^{2})$ est définie sur $\mathbb{R}_{*}^{2}$ . Considérons l'arc paramétré $\varphi: t \in \mathbb{R} \mapsto t\mathbf{u}$ avec $\mathbf{u} = (1, \lambda)$ où $\lambda$ désigne un réel fixé dont l'image est une droite passant par l'origine. On a $(0, 0) = \varphi(0)$ et 

$$
\forall t \in \mathbb {R} \qquad f (\varphi (t))) = \frac {\lambda^ {2} t ^ {3}}{t ^ {4} + \lambda^ {2} t ^ {2}} = \frac {t \lambda^ {2}}{t ^ {2} + \lambda^ {2}}.
$$

La limite en 0 de $f(\varphi(t))$ vaut 0. Contrairement à la fonction précédente, on n'a pas pu établir que $f$ n'avait pas de limite en (0,0) par cette méthode. Par contre, on peut déduire de cette étude que si la limite de $f$ en (0,0) existe, elle vaut 0. Essayons d'établir que $f$ a pour limite 0 en (0,0). Pour tout $(x_1, x_2) \in \mathbb{R}_*^2$ , on a $x_1^4 + x_2^2 \geqslant x_2^2 \geqslant 0$ donc 

$$
0 \leqslant | f (x _ {1}, x _ {2}) | \leqslant \frac {| x _ {1} x _ {2} ^ {2} |}{x _ {2} ^ {2}} = | x _ {1} | \leqslant \| (x _ {1}, x _ {2}) \| _ {1}.
$$

Le théorème d'encadrement permet de conclure que $f$ a pour limite 0 en (0, 0). 

## SOLUTION DE L'EXERCICE 9.4

1 - L'application $f$ étant une application linéaire de $E$ dans $F$ , on a pour tous $\mathbf{x}$ et $\mathbf{y}$ dans $E: f(\mathbf{x} + \mathbf{y}) = f(\mathbf{x}) + f(\mathbf{y})$ . En particulier en prenant $\mathbf{y} = -\mathbf{x}$ , on obtient d'une part 

$$
f (\mathbf {x} + \mathbf {y}) = f (\mathbf {x} - \mathbf {x}) = f (\mathbf {0} _ {E})
$$

et d'autre part, 

$$
f (\mathbf {x}) + f (\mathbf {y}) = f (\mathbf {x}) + f (- \mathbf {x}) = f (\mathbf {x}) - f (\mathbf {x}) = \mathbf {0} _ {F}.
$$

On peut donc en conclure que $f(\mathbf{0}_E) = \mathbf{0}_F$ . 

2 - Pour montrer que $f$ est l'application nulle, considérons un élément $\mathbf{y}$ quelconque de $E$ et montons que $f(\mathbf{y}) = \mathbf{0}_F$ . 

L'ensemble U étant non vide, il existe $a \in U$ tel que $f(\mathbf{a}) = \mathbf{0}_{F}$ . De plus, U étant un ouvert $^{(69)}$ il existe $r \in R_{+}^{*}$ tel que la boule ouverte $B(\mathbf{a}, r)$ soit incluse dans U. 

Soit y un élément quelconque de E différent de $0_{E}$ et $z = a + \frac{ry}{2\|y\|_{E}}$ . On a 

$$
\left\| \mathbf {z} - \mathbf {a} \right\| _ {E} = \left\| \frac {r \mathbf {y}}{2 \left\| y \right\| _ {E}} \right\| _ {E} = \frac {1}{2} r \left\| \frac {\mathbf {y}}{\left\| y \right\| _ {E}} \right\| _ {E} = \frac {1}{2} r <   r.
$$

On en déduit que z appartient à $B(\mathbf{a},r)$ , donc que z appartient à $U$ . D'après l'hypothèse, cela implique que $f(\mathbf{z})=\mathbf{0}_{F}$ . Or, $f$ étant une application linéaire, on a 

$$
f (\mathbf {z}) = \underbrace {f (\mathbf {a})} _ {= \mathbf {0} _ {F}} + \underbrace {\frac {r}{2 \| y \| _ {E}}} _ {\neq 0} f (\mathbf {y}).
$$

On en déduit que $f(\mathbf{y}) = \mathbf{0}_F$ , ce qui permet de conclure que $f$ est l'application nulle. 

## SOLUTION DE L'EXERCICE 9.5

Commençons par remarquer que les implications suivantes sont vraies, pas uniquement pour des applications linéaires, mais pour toute application de $E$ dans $F$ (voir la proposition 9.16 p. 559): 

1. f est lipschitzienne sur E implique f est continue sur E; 

2. $f$ est lipschitzienne sur $E$ implique $f$ est uniformément continue sur $E$ ; 

3. f est uniformément continue sur E implique f est continue sur E. 

Pour établir l'équivalence des trois assertions proposées, il reste à établir que pour les applications linéaires, on a les implications suivantes : 

1. si $f$ est continue sur $E$ alors $f$ est uniformément continue sur $E$ ; 

2. si f est continue sur E alors f est lipschitzienne sur E. 

La troisième implication (si $f$ est uniformément continue sur $E$ alors. $f$ est lipschitzienne sur $E$ ) s'obtiendra par transitivité. 

1 - Soit $f$ une application linéaire de $E$ dans $F$ continue sur $E$ . On a $f(\mathbf{0}_E) = \mathbf{0}_F$ et $f$ étant continue en $0_E$ on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {z} \in E \quad \left(\| \mathbf {z} \| _ {E} \leqslant \eta \implies \| f (\mathbf {z}) \| _ {F} \leqslant \varepsilon\right).\tag{18}
$$

Montrons que $f$ est uniformément continue sur $E$ , i.e. montrons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \left(\| \mathbf {x} - \mathbf {y} \| _ {E} \leqslant \eta \implies \| f (\mathbf {x}) - f (\mathbf {y}) \| _ {F} \leqslant \varepsilon\right).\tag{19}
$$

Comme $f$ est une application linéaire, pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ , on a $\| f(\mathbf{x}) - f(\mathbf{y}).\|_{F} = \| f(\mathbf{x} - \mathbf{y})\|_{F}$ et l'assertion (19) est une conséquence de l'assertion (18) considérée avec $\mathbf{z} = \mathbf{x} - \mathbf{y}$ . 

2 - Soit $f$ une application linéaire de $E$ dans $F$ continue sur $E$ ; d'après le théorème 9.3, il existe un réel positif $C$ tel que pour tout $\mathbf{z} \in E$ on ait $\|f(\mathbf{z})\|_{F} \leqslant C\|\mathbf{z}\|_{E}$ . Montrons que $f$ est lipschitzienne, i.e. montrons qu'il existe un réel positif $K$ tel que : 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \| f (\mathbf {x}) - f (\mathbf {y}) \| _ {F} \leqslant K \| \mathbf {x} - \mathbf {y} \| _ {E}.
$$

Comme $f$ est une application linéaire, pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ , on a $\| f(\mathbf{x}) - f(\mathbf{y})\|_{F} = \| f(\mathbf{x} - \mathbf{y})\|_{F}$ . L'hypothèse, qui se traduit par l'assertion (18), considérée avec $\mathbf{z} = \mathbf{x} - \mathbf{y}$ indique que $\| f(\mathbf{x}) - f(\mathbf{y})\|_{F}\leqslant C\| \mathbf{x} - \mathbf{y}\|_{E}$ . On en déduit que $f$ est lipschitzienne de rapport $K = C$ . On peut bien entendu démontrer ce résultat sans avoir recours au théorème 9.3 en utilisant directement l'approche qui a permis d'établir dans la démonstration du théorème que si $f$ est une application linéaire de $E$ dans $F$ continue sur $E$ alors il existe un réel positif $C$ tel que pour tout $\mathbf{z}\in E$ on ait $\| f(\mathbf{z})\|_{F}\leqslant C\| \mathbf{z}\|_{E}$ . 

## SOLUTION DE L'EXERCICE 9.6

1 - Le fait que l'application $f$ est une application linéaire découle des propriétés de la dérivation de polynôme, voir la proposition 6.4 p. 234 du Cours de première année; pour tous $P, Q \in \mathbb{K}[X]$ et pour tous $\lambda \in \mathbb{K}$ , on a 

$$
(P + Q) ^ {\prime} = P ^ {\prime} + Q ^ {\prime} \quad \text { et } \quad (\lambda P) ^ {\prime} = \lambda P ^ {\prime}.
$$

2 - Pour montrer que l'application $N$ qui à un polynôme $P = \sum_{k=0}^{n} a_k X^k$ de $\mathbb{K}[X]$ associe le réel $N(P) = |a_0| + \max_{k \in \{1, \ldots, n\}} |ka_k|$ est une norme, il s'agit d'établir les quatre conditions de la définition 7.3 p. 358. 

L'application $N$ est bien à valeurs positives. De plus, si $P$ désigne le polynôme nul alors tous les coefficients de $P$ sont nuls de sorte que $N(P) = 0$ . Réciproquement, si un polynôme $P = \sum_{k=0}^{n} a_k X^k$ vérifie $N(P) = 0$ alors $|a_0| = 0$ et pour tout $k \in \{1, \ldots, n\}$ on a $|ka_k| = 0$ car une somme de réels positifs est nulle si et seulement si chacun des termes de la somme est égal à 0. On a donc $a_k = 0$ pour tout $k \in \{0, \ldots, n\}$ ce qui implique que $P$ est le polynôme nul. Si $P = \sum_{k=0}^{n} a_k X^k$ est un polynôme de $\mathbb{K}[X]$ et $\lambda$ un réel, le polynôme $\lambda \cdot P$ est le polynôme de degré $n$ dont les coefficients sont $\lambda a_k$ pour $k \in \{0, \ldots, n\}$ . On en déduit que 

$$
N (\lambda \cdot P) = | \lambda a _ {0} | + \max _ {k \in \{1, \dots , n \}} | k \lambda a _ {k} | = | \lambda | \left(| a _ {0} | + \max _ {k \in \{1, \dots , n \}} | k a _ {k} |\right) = | \lambda | N (P).
$$

Pour pouvoir affirmer que N est une norme sur K[X], il reste à établir l'inégalité triangulaire : 

$$
\forall (P, Q) \in \mathbb {K} [ X ] \times \mathbb {K} [ X ] \qquad N (P + Q) \leqslant N (P) + N (Q).
$$

Considérons deux polynômes $P = \sum_{k=0}^{n} a_k X^k$ et $Q = \sum_{k=0}^{m} b_k X^k$ et supposons $^{(70)}$ que le degré $n$ de $P$ soit supérieur au degré $m$ de $Q$ . De plus, si $n > m$ , on peut poser $b_k = 0$ pour tout $k \in \{m+1,\ldots,n\}$ . Le polynôme $P + Q$ s'écrit alors $\sum_{k \in \{0,\ldots,n\}} (a_k + b_k) X^k$ et on a 

$$
N (P + Q) = | a _ {0} + b _ {0} | + \max _ {k \in \{1, \dots , n \}} | k (a _ {k} + b _ {k}) |.
$$

En utilisant la première inégalité triangulaire pour la valeur absolue (ou le module si $\mathbb{K} = \mathbb{C}$ ), on en déduit que 

$$
N (P + Q) \leqslant | a _ {0} | + | b _ {0} | + \max _ {k \in \{1, \dots , n \}} \left\{| k a _ {k} | + | k b _ {k}) | \right\}.
$$

Comme pour tous réels $\alpha_{1},\alpha_{2},\beta_{1},\beta_{2}$ , on a l'inégalité 

$$
\max \left\{\left(\alpha_ {1} + \beta_ {1}\right), \left(\alpha_ {2} + \beta_ {2}\right) \right\} \leqslant \max \left\{\alpha_ {1}, \alpha_ {2} \right\} + \max \left\{\beta_ {1}, \beta_ {2} \right\},
$$

on en conclut que : 

$$
N (P + Q) \leqslant | a _ {0} | + | b _ {0} | + \max _ {k \in \{1, \dots , n \}} \left\{| k a _ {k} | \right\} + \max _ {k \in \{1, \dots , n \}} \left\{| k b _ {k} | \right\} = N (P) + N (Q).
$$

L'application $N$ définit bien une norme sur $\mathbb{K}[X]$ . 

3 - Montrons que l'application linéaire $f$ qui à un polynôme $P = \sum_{k=0}^{n} a_k X^k$ associe son polynôme dérivé $P' = \sum_{k=1}^{n} k a_k X^{k-1} = \sum_{\ell=0}^{n-1} (\ell + 1) a_{\ell+1} X^\ell$ est continue de $(\mathbb{K}(X), N)$ dans $(\mathbb{K}(X), \| \cdot \|_\infty)$ . Pour tout $P \in \mathbb{K}[X]$ on a 

$$
\begin{array}{r c l} \| f (P) \| _ {\infty} & = & \| P ^ {\prime} \| _ {\infty} = \max _ {\ell \in \{0, \ldots , n - 1 \}} | (\ell + 1)   a _ {\ell + 1} | = \max _ {k \in \{1, \ldots , n \}} | k   a _ {k} | \\ & \leqslant & | a _ {0} | + \max _ {k \in \{1, \ldots , n \}} | k   a _ {k} | = N (P). \end{array}
$$

La quatrième assertion du théorème 9.3 permet de conclure à la continuité de l'application $f$ (on a $C = 1$ ). 

## SOLUTION DE L'EXERCICE 9.7

1 - Pour tout $f \in \mathcal{C}^0([a, b], \mathbb{R})$ et pour tout $x \in [a, b]$ , on a 

$$
| \Phi (f) (x) | = \left| \int_ {a} ^ {x} f (t) \mathrm{d} t \right| \leqslant \int_ {a} ^ {x} | f (t) | \mathrm{d} t \leqslant \int_ {a} ^ {b} | f (t) | \mathrm{d} t = \| f \| _ {1}.
$$

On en déduit que 

$$
\| \Phi (f) \| _ {1} = \int_ {a} ^ {b} | \Phi (f) (x) | \mathrm{d} x \leqslant \int_ {a} ^ {b} \| f \| _ {1} \mathrm{d} x = (b - a) \| f \| _ {1},
$$

ce qui d'après le théorème 9.3 indique que $\Phi$ est continue sur $(\mathcal{C}^0([a,b],\mathbb{R}),\|\cdot\|_1)$ . 2 - Comme pour tout $f\in\mathcal{C}^0([a,b],\mathbb{R})$ , on a $\|\Phi(f)\|_1\leqslant(b-a)\|f\|_1$ , on en déduit que 

$$
\| \Phi \| = \sup_{\substack{f\in \mathcal{C}^{0}([a,b],\mathbb{R})\\ f\neq 0}}\frac{\|\Phi(f)\|_{1}}{\|f\|_{1}}\leqslant (b - a).
$$

Considérons la suite $(f_n)_n$ de terme général $f_n: x \in [a, b] \mapsto n^2 \mathrm{e}^{n(a - x)}$ . Pour tout $n \in \mathbb{N}^*$ , on a 

$$
\frac {\| \Phi (f _ {n}) \| _ {1}}{\| f _ {n} \| _ {1}} \leqslant \| | \Phi | \| \leqslant b - a.\tag{20}
$$

Pour tous $n \in \mathbb{N}$ et $x \in [a, b]$ , on a $\Phi(f_n)(x) = \int_a^x f_n(t) \, \mathrm{d}t = n(1 - \mathrm{e}^{n(a - x)})$ . On en déduit que 

$$
\| f _ {n} \| _ {1} = \int_ {a} ^ {b} | f _ {n} (x) | \mathrm{d} x = \int_ {a} ^ {b} f _ {n} (x) \mathrm{d} x = \Phi (f _ {n}) (b) = n (1 - \mathrm{e} ^ {- n (b - a)})
$$

$$
\| \Phi (f _ {n}) \| _ {1} = \int_ {a} ^ {b} \Phi (f _ {n}) (x) \mathrm{d} x = \mathrm{e} ^ {- n (b - a)} + n (b - a) - 1
$$

puis que $\frac{\|\Phi(f_n)\|_1}{\|f_n\|_1} = -\frac{1}{n} + \frac{b - a}{1 - e^{-n(b - a)}}$ . Comme $\lim_{n \to +\infty} \| \Phi(f_n) \|_1 = b - a$ , le théorème d'encadrement appliqué à la relation (20) permet de conclure que $\| \Phi \| = b - a$ . 

## SOLUTION DE L'EXERCICE 9.8

Le fait que le noyau de p est fermé est une propriété qui a été établie p. 581 pour toute application linéaire continue. Intéressons-nous à l'image de p : 

$$
\operatorname{Im} (p) = \{\mathbf {y} \in E; \exists \mathbf {x} \in E \quad \mathbf {y} = p (\mathbf {x}) \}.
$$

Soit $\mathbf{y} \in \operatorname{Im}(p)$ ; il existe $\mathbf{x} \in E$ tel que $p(\mathbf{y}) = p(p(\mathbf{x})) = p(\mathbf{x}) = \mathbf{y}$ donc tout élément de $\operatorname{Im}(p)$ vérifie $p(\mathbf{y}) = \mathbf{y}$ . Inversement, si $\mathbf{y} = p(\mathbf{y})$ alors $\mathbf{y}$ appartient à $\operatorname{Im}(p)$ (prendre $\mathbf{x} = \mathbf{y}$ ). On a donc 

$$
\operatorname{Im} (p) = \{\mathbf {y} \in E; p (\mathbf {y}) = \mathbf {y} \} = \{\mathbf {y} \in E; p (\mathbf {y}) - \mathbf {y} = 0 \} = \operatorname{Ker} (p - \mathrm{id} _ {E}).
$$

Comme $p$ est continue sur $E$ , l'application $f = p - \mathrm{id}_E$ est un endomorphisme de $E$ continu. Son noyau est donc fermé dans $E$ ; cela implique que $\operatorname{Im}(p)$ est fermé dans $E$ (voir p. 581). 

## SOLUTION DE L'EXERCICE 9.9

1 - La suite $(f_n)_n$ étant une suite de Cauchy dans $\mathcal{L}_c(E)$ , on a (71) 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies \| f _ {n} - f _ {m} \| \| \leqslant \varepsilon).\tag{21}
$$

Or, $f$ étant un endomorphisme continu, pour tous $\mathbf{x} \in E$ et $m, n \in \mathbb{N}$ , on a $^{(72)}$ 

$$
\left\| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \right\| = \left\| \left(f _ {n} - f _ {m}\right) (\mathbf {x}) \right\| \leqslant \left\| \left| f _ {n} - f _ {m} \right. \right\| \| \mathbf {x} \|.
$$

Soient $\varepsilon'$ un réel strictement positif fixé et $\mathbf{x} \in E$ avec $\mathbf{x} \neq \mathbf{0}_E$ ; d'après l'assertion (21) considérée avec $\varepsilon = \varepsilon' / \| \mathbf{x}\|$ , il existe $N \in \mathbb{N}$ tel que 

$$
\forall (m, n) \in \mathbb {N} ^ {2} \quad \big (n \geqslant m \geqslant N \implies \| f _ {n} - f _ {m} \| \leqslant \varepsilon^ {\prime} / \| \mathbf {x} \| \big).
$$

On déduit des deux dernières assertions que pour tout $\mathbf{x} \in E$ avec $\mathbf{x} \neq \mathbf{0}_E$ on a : 

$$
\forall \varepsilon^ {\prime} \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad \big (n \geqslant m \geqslant N \Rightarrow \| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \| \leqslant \varepsilon^ {\prime} \big).\tag{22}
$$

Si $\mathbf{x} = \mathbf{0}_E$ alors l'assertion est encore vraie car on a dans ce cas $\| f_n(\mathbf{x}) - f_m(\mathbf{x})\| = 0 \leqslant \varepsilon'$ . 

D'après l'assertion 22, pour tout $\mathbf{x} \in E$ , la suite $(f_n(\mathbf{x}))_n$ est une suite de Cauchy dans $(E, \| \cdot \|)$ . L'espace vectoriel normé $(E, \| \cdot \|)$ étant complet, la suite $(f_n(\mathbf{x}))_n$ converge dans $(E, \| \cdot \|)$ vers un élément $\ell_{\mathbf{x}}$ de $E$ . 

2 - a) Montrons que l'application $f: \mathbf{x} \in E \mapsto \ell_{\mathbf{x}} \in E$ est un endomorphisme. Soient $\mathbf{y}$ et $\mathbf{z}$ deux éléments de $E$ et $\lambda, \mu$ deux scalaires. Pour tout $n \in \mathbb{N}$ , l'application $f_n$ étant un endomorphisme de $E$ on a 

$$
f _ {n} (\lambda \mathbf {y} + \mu \mathbf {z}) = \lambda f _ {n} (\mathbf {y}) + \mu f _ {n} (\mathbf {z})
$$

Comme pour tout $\mathbf{x} \in E$ , la suite $(f_n(\mathbf{x}))_n$ converge dans $(E, \| \cdot \|)$ vers $\ell_{\mathbf{x}} = f(\mathbf{x})$ , la suite de terme général $f_n(\lambda \mathbf{y} + \mu \mathbf{z})$ converge vers $f(\lambda \mathbf{y} + \mu \mathbf{z})$ . On déduit par ailleurs des propriétés de la limite que la suite de terme général $\lambda f_n(\mathbf{y}) + \mu f_n(\mathbf{z})$ converge vers $\lambda f(\mathbf{y}) + \mu f(\mathbf{z})$ . Par unicité de la limite d'une suite on obtient 

$$
f (\lambda \mathbf {y} + \mu \mathbf {z}) = \lambda f (\mathbf {y}) + \mu f (\mathbf {z})
$$

ce qui permet de conclure que $f$ est une application linéaire de $E$ dans $E$ . 

b) Montrons maintenant que $f$ est un endomorphisme continu. Pour tout $\mathbf{x} \in E$ on obtient d'après (22) considérée avec $\varepsilon' = \| \mathbf{x}\|$ , 

$$
\exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies \| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \| \leqslant \| \mathbf {x} \|).\tag{23}
$$

Puisque la suite de terme général $f_n(\mathbf{x})$ converge vers $f(\mathbf{x})$ , pour tout $m \in \mathbb{N}$ , la suite de terme général $f_n(\mathbf{x}) - f_m(\mathbf{x})$ converge vers $f(\mathbf{x}) - f_m(\mathbf{x})$ . La norme $\| \cdot \|$ sur $E$ étant une application continue $^{(73)}$ sur $E$ , on a 

$$
\lim _ {n \to + \infty} \| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \| = \| f (\mathbf {x}) - f _ {m} (\mathbf {x}) \|.
$$

On déduit de (23) (en considérant $N = \operatorname{E}(N) + 1$ ) que 

$$
\exists N \in \mathbb {N} ^ {*} \quad \forall m \in \mathbb {N} \quad (m \geqslant N \implies \| f (\mathbf {x}) - f _ {m} (\mathbf {x}) \| \leqslant \| \mathbf {x} \|)\tag{24}
$$

puis en utilisant successivement l'inégalité triangulaire, la relation (24) et le fait que $f_N$ est une application linéaire continue, que 

$$
\begin{array}{r c l} \| f (\mathbf {x}) \| & \leqslant & \| f (\mathbf {x}) - f _ {N} (\mathbf {x}) \| + \| f _ {N} (\mathbf {x}) \| \leqslant \| \mathbf {x} \| + \| f _ {N} (\mathbf {x}) \| \\ & \leqslant & \| \mathbf {x} \| + \| | f _ {N} | \| \| \mathbf {x} \| = (1 + \| | f _ {N} | \|) \| \mathbf {x} \|. \end{array}
$$

La quatrième assertion du théorème 9.3 permet de conclure à la continuité de $f$ sur $E$ . 

3 - Puisque pour tout $n \in \mathbb{N}$ , $f_n$ est une application linéaire, on a $\| f_n(\mathbf{x}) - f_m(\mathbf{x}) \| = \| (f_n - f_m)(\mathbf{x}) \| \leqslant \| f_n - f_m \| \| \mathbf{x} \|$ ce qui d'après l'assertion (21) implique que 

$$
\begin{array}{r l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad \forall \mathbf {x} \in E \\ & (n \geqslant m \geqslant N \implies \| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \| \leqslant \varepsilon \| \mathbf {x} \|). \end{array}\tag{25}
$$

On a établi à la question précédente que pour tout $\mathbf{x} \in E$ , 

$$
\lim _ {n \to + \infty} \| f _ {n} (\mathbf {x}) - f _ {m} (\mathbf {x}) \| = \| f (\mathbf {x}) - f _ {m} (\mathbf {x}) \|.
$$

En considérant la limite quand n tend vers +∞ dans l'assertion (25) on obtient : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad \forall \mathbf {x} \in E \quad (m \geqslant N \implies \| f (\mathbf {x}) - f _ {m} (\mathbf {x}) \| \leqslant \varepsilon \| \mathbf {x} \|).
$$

Puisque $\| f - f_m\| = \sup_{\substack{\mathbf{x}\in E\\ \mathbf{x}\neq 0_E}}\frac{\|f(\mathbf{x}) - f_m(\mathbf{x})\|}{\|\mathbf{x}\|}$ , on en déduit que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad (m \geqslant N \implies \| f - f _ {m} \| | \leqslant \varepsilon),
$$

ce qui signifie que la suite $(f_n)_n$ converge vers $f$ dans $(\mathcal{L}_c(E), ||| \cdot |||)$ . 

## SOLUTION DE L'EXERCICE 9.10

L'application $f^n$ étant une application de $E$ dans $E$ contractante, d'après le théorème 9.6 elle admet un unique point fixe $\zeta$ dans $E$ . Puisque $f^n(\zeta) = \zeta$ , en composant avec l'application $f$ , on en déduit que $f^{n+1}(\zeta) = f(\zeta)$ . Or $f^{n+1}(\zeta) = f^n(f(\zeta))$ , ce qui implique que $f^n(f(\zeta)) = f(\zeta)$ , autrement dit que $f(\zeta)$ est un point fixe de $f^n$ . Comme $\zeta$ est l'unique point fixe de $f^n$ , on a $f(\zeta) = \zeta$ . Cette égalité indique que $\zeta$ est un point fixe de $f$ . 

Supposons à présent que $f$ possède un second point fixe $\zeta'$ . La relation $f(\zeta') = \zeta'$ implique que $f^2(\zeta') = f(\zeta') = \zeta'$ , puis par récurrence que pour tout $p \in \mathbb{N}^*$ , $f^p(\zeta') = \zeta'$ . L'élément $\zeta'$ est alors également point fixe de $f^n$ . Comme $f^n$ admet un unique point fixe, on a nécessairement $\zeta' = \zeta$ . On en conclut que $f$ admet un unique point fixe. 

## SOLUTION DE L'EXERCICE 9.11

L'espace vectoriel $E = \mathcal{C}^0([0,1],\mathbb{R})$ muni de la norme $\| \cdot \|_{\infty}$ est complet. Montrons que $\phi$ est une application contractante de $(E,\| \cdot \|_{\infty})$ dans $(E,\| \cdot \|_{\infty})$ . Pour $g_1,g_2\in \mathcal{C}^0 ([0,1],\mathbb{R})$ , on a 

$$
\begin{array}{r c l} \| \phi (g _ {1}) - \phi (g _ {2}) \| _ {\infty} & = & \sup _ {x \in [ 0, 1 ]} | \phi (g _ {1}) (x) - \phi (g _ {2}) (x) | \\ & = & \sup _ {x \in [ 0, 1 ]} \left| \int_ {0} ^ {1} k (x, y) g _ {1} (y) \mathrm{d} y - \int_ {0} ^ {1} k (x, y) g _ {2} (y) \mathrm{d} y \right| \\ & = & \sup _ {x \in [ 0, 1 ]} \left| \int_ {0} ^ {1} k (x, y) (g _ {1} (y) - g _ {2} (y)) \mathrm{d} y \right|. \end{array}
$$

Or, 

$$
\begin{array}{l} \Big | \int_ {0} ^ {1} k (x, y) (g _ {1} (y) - g _ {2} (x)) \mathrm{d} y \Big | \leqslant \int_ {0} ^ {1} | k (x, y) | | g _ {1} (y) - g _ {2} (y)) | \mathrm{d} y \\ \quad \leqslant \int_ {0} ^ {1} \Big (\sup _ {(x ^ {\prime}, y ^ {\prime}) \in [ 0, 1 ] ^ {2}} | k (x ^ {\prime}, y ^ {\prime}) | \times \sup _ {y ^ {\prime} \in [ 0, 1 ]} | g _ {1} (y ^ {\prime}) - g _ {2} (y ^ {\prime})) | \Big) \mathrm{d} y \\ = \sup _ {(x ^ {\prime}, y ^ {\prime}) \in [ 0, 1 ] ^ {2}} | k (x ^ {\prime}, y ^ {\prime}) | \times \sup _ {y ^ {\prime} \in [ 0, 1 ]} | g _ {1} (y ^ {\prime}) - g _ {2} (y ^ {\prime})) | \\ = \frac {1}{2} \| g _ {1} - g _ {2} \| _ {\infty}. \end{array}
$$

On en déduit que $\phi$ est contractante de rapport $1/2$ et par conséquent que $\phi$ admet un unique point fixe $g$ dans $(E, \| \cdot \|_{\infty})$ . L'application $g$ est l'unique application continue sur $[0, 1]$ telle que $\phi(g) = g$ , autrement dit telle que pour tout $x \in [0, 1]$ on ait $\phi(g)(x) = g(x)$ . L'équation de Volterra admet donc une unique solution dans $E$ . 

L'espace $\mathcal{C}^{0}([0,1],\mathbb{R})$ muni de la norme $\| \cdot \|_{1}$ n'étant pas complet (voir p. 404), il est indispensable de choisir la norme $\| \cdot \|_{\infty}$ pour pouvoir appliquer le théorème du point fixe à $\phi$ . 

## SOLUTION DE L'EXERCICE 9.12

1 - a) Soit $(\mathbf{y}_n)_n$ une suite d'éléments de $E$ convergeant vers $\mathbf{0}_E$ ; pour tout $n \in \mathbb{N}$ , on a $\mathbf{y}_n = \sqrt{\|\mathbf{y}_n\|_E} \mathbf{u}_n$ où la suite $(\mathbf{u}_n)_n$ est la suite d'éléments de $E$ définie par 

$$
\forall n \in \mathbb {N} \quad \mathbf {u} _ {n} = \left\{ \begin{array}{c c} \mathbf {y} _ {n} / \sqrt {\| \mathbf {y} _ {n} \| _ {E}} & \text {si} \| \mathbf {y} _ {n} \| \neq 0 \\ 0 & \text {si} \| \mathbf {y} _ {n} \| = 0 \end{array} \right..
$$

Pour tout $n \in \mathbb{N}$ on a $\| \mathbf{u}_n\|_E = \sqrt{\|\mathbf{y}_n\|_E}$ (cette égalité a lieu dans les deux cas correspondant à la définition de la suite $(\mathbf{u}_n)_n$ , car si $\| \mathbf{y}_n\|_E = 0$ alors $\| \mathbf{u}_n\|_E = 0 = \sqrt{\|\mathbf{y}_n\|_E}$ ). Comme la suite $(\mathbf{y}_n)_n$ converge vers $\mathbf{0}_E$ , on déduit de la relation $\| \mathbf{u}_n\|_E = \sqrt{\|\mathbf{y}_n\|_E}$ que la suite $(\mathbf{u}_n)_n$ converge aussi vers 0. D'après les hypothèses, cela implique que la suite $(f(\mathbf{u}_n))_n$ est bornée $^{(74)}$ , i.e.: 

$$
\exists K \in \mathbb {R} _ {+} ^ {*} \quad \forall n \in \mathbb {N} \quad \| f (\mathbf {u} _ {n}) \| _ {F} \leqslant K.
$$

L'application f étant linéaire, on a 

$$
0 \leqslant \| f (\mathbf {y} _ {n}) \| _ {F} = \| f (\| \mathbf {y} _ {n} \| _ {E} ^ {\frac {1}{2}} \mathbf {u} _ {n}) \| _ {F} = \| \mathbf {y} _ {n} \| _ {E} ^ {\frac {1}{2}} \| f (\mathbf {u} _ {n}) \| _ {F} \leqslant K \| \mathbf {y} _ {n} \| _ {E} ^ {\frac {1}{2}}.
$$

Comme la suite $(\mathbf{y}_n)_n$ converge vers $\mathbf{0}_E$ , on a $\lim_{n\to +\infty}\| \mathbf{y}_n\|_{E}^{\frac{1}{2}} = 0$ et le théorème d'encadrement permet de conclure que $\lim_{n\to +\infty}\| f(\mathbf{y}_n)\| _F = 0$ . 

b) On a ainsi établi que pour toute suite $(\mathbf{x}_n)_n$ d'éléments de $E$ convergeant vers $\mathbf{0}_E$ , la suite de terme général $f(\mathbf{x}_n)$ converge vers $\mathbf{0}_F$ . Or comme $f$ est une application linéaire, on a $\mathbf{0}_F = f(\mathbf{0}_E)$ . D'après la proposition 9.8 p. 549, on en conclut que $f$ est continue en $\mathbf{0}_E$ ce qui d'après le théorème 9.3 implique que $f$ est une application continue sur $E$ . 

On a démontré le résultat suivant. 

Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux $\mathbb{K}$ -espaces vectoriels normés et $f$ une application linéaire de $E$ dans $F$ . Si pour toute suite $(\mathbf{x}_n)_n$ d'éléments de $E$ convergeant pour $\| \cdot \|_E$ vers $\mathbf{0}_E$ , la suite de terme général $f(\mathbf{x}_n)$ est bornée dans $(F, \| \cdot \|_F)$ alors $f$ est une application linéaire continue. 

2 - a) Considérons la suite $(h_n)_n$ d'éléments de $\mathcal{C}^0([0,1],\mathbb{R})$ définie par 

$$
\forall n \in \mathbb {N} \qquad h _ {n}: x \in [ 0, 1 ] \longmapsto \left\{ \begin{array}{c l} 0 & \text {si} 0 \leqslant x \leqslant 1 - \frac {1}{n} \\ n ^ {\frac {3}{2}} x + \sqrt {n} (1 - n) & \text {si} 1 - \frac {1}{n} <   x \leqslant 1 \end{array} \right.
$$

La suite $(h_{n})_{n}$ converge pour la norme $\|\cdot\|_{1}$ vers la fonction nulle puisque $^{(75)}$ 

$$
\| h _ {n} \| _ {1} = \int_ {0} ^ {1} | h _ {n} (x) | \mathrm{d} x = \int_ {1 - \frac {1}{n}} ^ {1} | h _ {n} (x) | \mathrm{d} x = \frac {1}{2 \sqrt {n}}
$$

et par conséquent, $\lim_{n\to +\infty}\| h_n\| _1 = 0$ 

Considérons la suite de terme général $f(h_{n})$ ; pour tout $n \in \mathbb{N}$ , on a $f(h_{n}) = h_{n}(1) = \sqrt{n}$ . Cette suite n'étant pas bornée $^{(76)}$ dans $\mathbb{R}$ , on déduit de la question précédente que $f$ n'est pas une application continue de $\mathcal{C}^{0}([0,1],\mathbb{R})$ dans $\mathbb{R}$ pour la norme $\|\cdot\|_{1}$ . 

b) Considérons une suite $(h_n)_n$ d'éléments de $\mathcal{C}^0([0,1],\mathbb{R})$ convergeant vers la fonction nulle pour la norme $\| \cdot \|_{\infty}$ , i.e. telle que $\lim_{n\to +\infty}\| h_n\|_{\infty} = 0$ . Pour tout $n\in \mathbb{N}$ , on a 

$$
0 \leqslant | f (h _ {n}) | = | h _ {n} (1) | \leqslant \sup _ {x \in [ 0, 1 ]} | h _ {n} (x) | = \| h _ {n} \| _ {\infty}.
$$

D'après le théorème d'encadrement, la suite de terme général $f(h_n)$ converge vers 0 dans $\mathbb{R}$ et par conséquent est bornée $^{(77)}$ . On déduit de la question 1 que $f$ est une application continue de $\mathcal{C}^0([0,1],\mathbb{R})$ dans $\mathbb{R}$ pour la norme $\| \cdot \|_1$ . 

## SOLUTION DE L'EXERCICE 9.13

1 - Pour toute fonction $y$ de classe $\mathcal{C}^1$ sur $[0, T]$ , on a 

$$
\forall t \in [ 0, T ] \quad y (t) = y (0) + \int_ {0} ^ {t} y ^ {\prime} (s) \mathrm{d} s.
$$

On en déduit que si $y$ est solution du problème $(\mathcal{P})$ alors 

$$
\forall t \in [ 0, T ] \quad y (t) = \sqrt {1 + y (T)} + \int_ {0} ^ {t} b (s) d s.
$$

Réciproquement, l'application $y: t \in [0, T] \mapsto \sqrt{1 + y(T)} + \int_0^t b(s) \, \mathrm{d}s$ prend la valeur $\sqrt{1 + y(T)}$ et a pour dérivée $b$ ; elle est donc de classe $C^1$ sur $[0, T]$ (puisque $b$ est continue) et est solution du problème $(\mathcal{P})$ . 

2 - Comme $\mathcal{C}^0([0,T],\mathbb{R})$ muni de la norme uniforme est complet (voir p. 403) pour montrer que $A$ est complet, il suffit de montrer qu'il est fermé dans $\mathcal{C}^0([0,T],\mathbb{R})$ pour la norme uniforme (voir la proposition 7.19 p. 412). 

Considérons une suite $(f_n)_n$ d'éléments de $A$ qui converge dans $\mathcal{C}^0([0,T],\mathbb{R})$ pour la norme uniforme. D'après le théorème 7.6, montrer que $A$ est fermé revient à montrer que la limite $f$ de la suite $(f_n)_n$ appartient à $A$ , autrement dit que $f$ est continue et positive sur $[0,T]$ . Puisque la suite $(f_n)_n$ converge vers $f$ pour la norme uniforme, la suite $(f_n)_n$ converge uniformément vers $f$ sur $[0,T]$ . La continuité des termes de la suite sur $[0,T]$ implique la continuité de $f$ sur $[0,T]$ (voir le théorème 2.3 p. 86). Pour tout $t\in[0,T]$ , la suite numérique réelle de terme général $f_n(t)$ est une suite à termes positifs qui converge. Sa limite qui est le réel $f(t)$ est positive. La fonction $f$ est donc bien à valeurs positives. On en conclut que $A$ est fermé. 

3 - Considérons l'application 

$$
\Phi : f \in A \longmapsto \Phi (f) \quad \text {   où   } \quad \Phi (f): t \in [ 0, T ] \longmapsto \sqrt {1 + f (T)} + \int_ {0} ^ {t} b (s) \mathrm{d} s.
$$

Comme $b$ est une fonction continue et positive, son intégrale indéfinie $t \in [0, T] \mapsto \int_{0}^{t} b(s) \, ds$ est une fonction positive de classe $\mathcal{C}^{1}$ . On a donc $\Phi(A) \subset A$ . Pour appliquer le théorème du point fixe, il reste à établir que $\Phi$ est une application contractante sur $A$ . Soient $f_{1}$ et $f_{2}$ deux fonctions appartenant à $A$ ; on a 

$$
\begin{array}{r c l} \| \Phi (f _ {1}) - \Phi (f _ {2}) \| _ {\infty} & = & \sup _ {t \in [ 0, T ]} | \Phi (f _ {1}) (t) - \Phi (f _ {2}) (t) | \\ & = & \sup _ {t \in [ 0, T ]} \left| \sqrt {1 + f _ {1} (T)} - \sqrt {1 + f _ {2} (T)} \right| \\ & = & \left| \sqrt {1 + f _ {1} (T)} - \sqrt {1 + f _ {2} (T)} \right| \\ & = & \frac {| f _ {1} (T) - f _ {2} (T) |}{\sqrt {1 + f _ {1} (T)} + \sqrt {1 + f _ {2} (T)}} \end{array}
$$

Comme $f_{1}$ et $f_{2}$ sont à valeurs positives, on a $\sqrt{1 + f_{1}(T)} + \sqrt{1 + f_{2}(T)} \geqslant 2$ et par conséquent 

$$
\begin{array}{r c l} \| \Phi (f _ {1}) - \Phi (f _ {2}) \| _ {\infty} & \leqslant & \frac {1}{2} | f _ {1} (T) - f _ {2} (T) | \leqslant \frac {1}{2} \sup _ {t \in [ 0, T ]} | f _ {1} (t) - f _ {2} (t) | \\ & = & \frac {1}{2} \| f _ {1} - f _ {2} \| _ {\infty}. \end{array}
$$

Ainsi $\Phi$ est contractante de rapport $1/2$ et le théorème du point fixe assure qu'il existe une unique fonction $y \in A$ telle que $\Phi(y) = y$ . On en conclut qu'il existe une unique fonction continue et positive sur $[0, T]$ qui soit solution du problème $(\mathcal{P})$ . 

## SOLUTION DE L'EXERCICE 9.14

1 - Notons $\mathcal{C}_{+}^{0}([0,1],\mathbb{R})$ l'ensemble des applications positives et continues sur $[0,1]$ . Un exemple d'application linéaire de $\mathcal{C}_{+}^{0}([0,1],\mathbb{R})$ dans $\mathbb{R}$ qui vérifie la propriété $(\mathcal{P})$ est : 

$$
f: h \in \mathcal {C} _ {+} ^ {0} ([ 0, 1 ], \mathbb {R}) \longmapsto \int_ {0} ^ {1} h (x) \mathrm{d} x
$$

puisque l'intégrale d'une fonction Riemann-intégrable et positive est un réel positif $^{(78)}$ et que par ailleurs l'image de la fonction constante égale à 1 par f est bien égale à 1. Un autre exemple est l'application 

$$
f: h \in \mathcal {C} _ {+} ^ {0} ([ 0, 1 ], \mathbb {R}) \longmapsto \sup _ {x \in [ 0, 1 ]} h (x).
$$

En effet, une fonction continue sur un intervalle fermé et borné étant bornée et atteignant ses bornes $^{(79)}$ , il existe $c \in [0,1]$ tel que $f(h) = \sup_{x \in [0,1]} h(x) = h(c) \geqslant 0$ . De plus, l'image de la fonction constante égale à 1 par f vaut bien 1. 2 - a) Montrons que si f est une forme linéaire sur $C^{0}([0,1],\mathbb{R})$ vérifiant la propriété (P) alors f est une application croissante en établissant l'assertion suivante : 

$$
\forall (h _ {1}, h _ {2}) \in \mathcal {C} ^ {0} ([ 0, 1 ], \mathbb {R}) ^ {2} \quad \left(h _ {1} \leqslant h _ {2} \implies f (h _ {1}) \leqslant f (h _ {2})\right).
$$

Soient $h_1, h_2 \in \mathcal{C}^0([0,1], \mathbb{R})$ telles que $h_1 \leqslant h_2$ ; l'application $h = h_2 - h_1$ est une application continue et positive sur [0, 1]. D'après la propriété $(\mathcal{P})$ , on en déduit que $f(h) \geqslant 0$ . Or, puisque $f$ est une application linéaire, $f(h) = f(h_2) - f(h_1)$ , autrement dit $f(h_1) \leqslant f(h_2)$ . L'application $f$ est bien croissante. 

b) Montrer que pour tout $h \in \mathcal{C}^0([0,1],\mathbb{R})$ on a $|f(h)| \leqslant f(|h|)$ revient à montrer que $-f(|h|) \leqslant f(h) \leqslant f(|h|)$ . Soit $h \in \mathcal{C}^0([0,1],\mathbb{R})$ ; on a $h \leqslant |h|$ car si $x \in [0,1]$ est tel que $h(x) \geqslant 0$ alors $h(x) = |h(x)|$ et si $x \in [0,1]$ est tel que $h(x) \geqslant 0$ alors $h(x) < 0$ et $|h(x)| > 0$ . Comme $f$ est une application croissante, voir la question précédente, on en déduit que $f(h) \leqslant f(|h|)$ . De la même manière, on a $h \geqslant -|h|$ , donc comme $f$ est croissante on a $f(h) \geqslant f(-|h|)$ et $f$ étant linéaire $f(-|h|) = -f(|h|)$ . Le résultat est établi. 

Comme $\| h\|_{\infty} = \sup_{x\in [0,1]}|h(x)|$ , on a pour tout $x\in [0,1]$ , $|h(x)|\leqslant \| h\|_{\infty}$ 1. Puisque $f$ est croissante, on en déduit que $f(|h|)\leqslant f(\| h\|_{\infty}$ 1). Or $f$ étant linéaire, on a $f(\| h\|_{\infty}$ 1) = $\| h\|_{\infty}$ $f(1)$ . Le résultat est établi. 

Remarquons que la conjonction des deux résultats qui viennent d'être établis indique que pour tout $h \in \mathcal{C}^0([0,1],\mathbb{R})$ on a $|f(h)| \leqslant C \| h \|_{\infty}$ où $C = f(\mathbf{1})$ . 

3 - L'application $f$ est une forme linéaire sur $\mathcal{C}^{0}([0,1],\mathbb{R})$ qui, d'après la question précédente, vérifie 

$$
\forall h \in \mathcal {C} ^ {0} ([ 0, 1 ], \mathbb {R}) \quad | f (h) | \leqslant C \| h \| _ {\infty}
$$

ou $C = f(\mathbf{1})$ . Cela permet d'affirmer d'après le théorème 9.3 que $f$ une application continue de $(\mathcal{C}^0([0,1],\mathbb{R}),\| \cdot \|_\infty)$ dans $(\mathbb{R},|\cdot|)$ . De plus, 

$$
\| |f\| \| = \sup_{\substack{h\in C^{0}([0,1],\overline{\mathfrak{x}})\\ h\neq 0}}\frac{|f(h)|}{\|h\|_{\infty}}\leqslant C = f(\mathbf{1}).
$$

Remarquons que si $h = 1$ alors $\| h \|_{\infty} = 1$ et par conséquent $\frac{|f(h)|}{\|h\|_{\infty}} = f(1)$ . On en déduit que 

$$
\| |f\| | = \sup_{\substack{h\in \mathcal{C}^{0}([0,1],\mathfrak{R})\\ h\neq 0}}\frac{|f(h)|}{\|h\|_{\infty}},\geqslant f(\mathbf{1})
$$

ce qui implique finalement que $\|f\| = f(\mathbf{1})$ . 

# Calcul différentiel

Nous avons dans le chapitre 9 introduit la notion de continuité pour une application d'un espace vectoriel normé $(E, \| \cdot \|_E)$ dans un espace vectoriel normé $(F, \| \cdot \|_F)$ et avons insisté sur le cas particulier, très important dans la pratique, des fonctions de $\mathbb{R}^n$ dans $\mathbb{R}^p$ . Dans le prolongement du chapitre 9, nous allons introduire dans ce chapitre, pour une application d'un espace vectoriel normé $(E, \| \cdot \|_E)$ dans un espace vectoriel normé $(F, \| \cdot \|_F)$ la notion de différentielle, notion qui généralise celle de dérivée dans le cas des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ . Nous insisterons une fois encore sur le cas des fonctions de $\mathbb{R}^n$ dans $\mathbb{R}^p$ , introduisant les opérateurs différentiels usuels de la physique que sont le gradient, la divergence et le rotationnel ainsi que les résultats essentiels pour les applications que sont le théorème d'inversion locale et la formule de Taylor. Dans ce chapitre, les espaces vectoriels considérés auront tous pour corps de base $\mathbb{R}$ . 

## 10.1 Différentiabilité dans un espace vectoriel

## 10.1.1 Applications différentiables

DÉFINITION 10.1 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux espaces vectoriels normés et $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ . On dit qu'une application $f$ de $U$ dans $F$ est différentiable en $\mathbf{a} \in U$ s'il existe une application linéaire continue $L \in \mathcal{L}_c(E, F)$ et une fonction $\varepsilon$ de $E$ dans $F$ telles que, sur un voisinage de $\mathbf{a}$ dans $U$ , on ait 

$$
f (\mathbf {x}) = f (\mathbf {a}) + L (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon (\mathbf {x})\tag{1}
$$

avec $\lim_{\mathbf{x}\to \mathbf{a}}\varepsilon (\mathbf{x}) = \mathbf{0}_F.$ 

## Remarques

1. Rappelons que la fonction $\varepsilon$ de $E$ dans $F$ admet pour limite $\mathbf{0}_F$ en $\mathbf{a} \in E$ si 

$$
\forall \delta \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall \mathbf {x} \in E \quad \left(\| \mathbf {x} - \mathbf {a} \| _ {E} \leqslant \eta \implies \| \varepsilon (\mathbf {x}) \| _ {F} \leqslant \delta\right).
$$

2. Lorsque l'espace vectoriel E est de dimension finie, toutes les applications linéaires de E dans F sont continues $^{(1)}$ . 

3. Toutes les normes sur un espace vectoriel de dimension finie sont équivalentes $^{(2)}$ de sorte que lorsque E ou F sont de dimension finie, on peut utiliser n'importe quelle norme sur ces espaces afin de montrer qu'une application est différentiable. 

## Exemples

1. Soit $f$ une application de $\mathbb{R}^{2}$ dans $\mathbb{R}$ constante, c'est-à-dire telle que 

$$
\exists C \in \mathbb {R} \quad \forall (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \quad f (x _ {1}, x _ {2}) = C.
$$

L'application $f$ est différentiable en $\mathbf{a}$ pour tout $\mathbf{a} = (a_{1}, a_{2}) \in \mathbb{R}^{2}$ . En effet, pour tout $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ on peut écrire : 

$$
f (x _ {1}, x _ {2}) = f (a _ {1}, a _ {2}) + L (x _ {1} - a _ {1}, x _ {2} - a _ {2}) + \| (x _ {1} - a _ {1}, x _ {2} - a _ {2}) \| _ {\mathbb {R} ^ {2}} \varepsilon (x _ {1}, x _ {2}),
$$

où $L$ est l'application linéaire nulle de $\mathbb{R}^2$ dans $\mathbb{R}$ , $\|\cdot\|$ désigne une norme quelconque de $\mathbb{R}^2$ et $\varepsilon : (x_1, x_2) \in \mathbb{R}^2 \mapsto 0 \in \mathbb{R}$ tend vers 0 quand $(x_1, x_2)$ tend vers $(0, 0)$ . 

2. L'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto x_1^2 + 2(x_1 + x_2) + x_2^2 \in \mathbb{R}$ est différentiable en $(0, 0)$ . En effet, puisque $f(0, 0) = 0$ , on a pour tout $(x_1, x_2) \in \mathbb{R}^2$ 

$$
f (x _ {1}, x _ {2}) = f (0, 0) + 2 (x _ {1} + x _ {2}) + x _ {1} ^ {2} + x _ {2} ^ {2}.
$$

En posant $L:(x_{1},x_{2})\in \mathbb{R}^{2}\mapsto 2(x_{1} + x_{2})$ et $\varepsilon :(x_1,x_2)\in \mathbb{R}^2\mapsto \sqrt{x_1^2 + x_2^2}$ , on obtient 

$$
f (x _ {1}, x _ {2}) = f (0, 0) + L (x _ {1}, x _ {2}) + \| (x _ {1}, x _ {2}) \| _ {2} \varepsilon (x _ {1}, x _ {2}),
$$

où $L$ est une application linéaire de $\mathbb{R}^2$ dans $\mathbb{R}$ et où pour tout $(x_1, x_2) \in \mathbb{R}^2$ , $\varepsilon(x_1, x_2) = \| (x_1, x_2) \|_2$ tend vers 0 quand $(x_1, x_2)$ tend vers $(0, 0)$ . 

## Remarques

1. En utilisant les notations de Landau $^{(3)}$ , la relation (1) s'écrit aussi 

$$
f (\mathbf {x}) = f (\mathbf {a}) + L (\mathbf {x} - \mathbf {a}) + \mathcal {O} _ {\mathbf {a}} (\| \mathbf {x} - \mathbf {a} \| _ {E}).
$$

2. On peut aussi reformuler la définition 10.1 de la manière suivante : une application $f$ est différentiable en $\mathbf{a} \in U$ s'il existe une application linéaire continue $L \in \mathcal{L}_{c}(E, F)$ telle que pour tout $\mathbf{h}$ au voisinage de $\mathbf{0}_{E}$ , on ait : 

$$
f (\mathbf {a} + \mathbf {h}) = f (\mathbf {a}) + L (\mathbf {h}) + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \| _ {E}).
$$

Exemple Montrons que l'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}^{2}+2(x_{1}+x_{2})+x_{2}^{2}$ est différentiable en un point $\mathbf{a}=(a_{1},a_{2})$ quelconque de $\mathbb{R}^{2}$ en exploitant la remarque précédente. Dans un premier temps, formons la différence entre les termes $f(a_{1}+h_{1},a_{2}+h_{2})$ et $f(a_{1},a_{2})$ : 

$$
f (a _ {1} + h _ {1}, a _ {2} + h _ {2}) - f (a _ {1}, a _ {2}) = 2 a _ {1} h _ {1} + h _ {1} ^ {2} + 2 h _ {1} + 2 h _ {2} + 2 a _ {2} h _ {2} + h _ {2} ^ {2}.
$$

Dans cette expression, on identifie les termes qui sont « linéaires » en la variable $\mathbf{h} = (h_{1}, h_{2})$ et on pose 

$$
L: (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \mapsto 2 a _ {1} h _ {1} + 2 h _ {1} + 2 h _ {2} + 2 a _ {2} h _ {2}.
$$

On en déduit que 

$$
f (a _ {1} + h _ {1}, a _ {2} + h _ {2}) - f (a _ {1}, a _ {2}) = L (h _ {1}, h _ {2}) + \| (h _ {1}, h _ {2}) \| _ {2} \varepsilon (h _ {1}, h _ {2}),
$$

$\mathrm{ou}\varepsilon :(h_1,h_2)\in \mathbb{R}^2\mapsto \sqrt{h_1^2 + h_2^2}$ tend vers 0 lorsque $(h_1,h_2)$ tend vers $(0,0)$ . 

PROPOSITION 10.1 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux espaces vectoriels normés, $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ et $f$ une application de $U$ dans $F$ . Si $f$ est différentiable en $\mathbf{a} \in U$ alors l'application linéaire $L$ de la définition 10.1 est unique. Elle est appelée différentielle de $f$ en $\mathbf{a}$ et est notée $\mathrm{d}f_{\mathbf{a}}$ . 

Démonstration Supposons que l'on dispose de deux applications $L_{1}$ et $L_{2}$ satisfaisant la définition 10.1. Dans un voisinage $V_{\mathbf{a}}$ de $\mathbf{a}$ , on a $^{(4)}$ 

$$
\begin{array}{l} f (\mathbf {x}) = f (\mathbf {a}) + L _ {1} (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon_ {1} (\mathbf {x}), \\ f (\mathbf {x}) = f (\mathbf {a}) + L _ {2} (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon_ {2} (\mathbf {x}), \end{array}
$$

où $\varepsilon_{1}$ et $\varepsilon_{2}$ sont deux applications de $E$ dans $F$ de limite nulle en $\mathbf{a}$ . L'application linéaire $L = L_{1} - L_{2}$ vérifie pour tout $\mathbf{x} \in V_{\mathbf{a}}$ : 

$$
L (\mathbf {x} - \mathbf {a}) = \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon (\mathbf {x}) \quad \text { o   u } \quad \varepsilon (\mathbf {x}) = \varepsilon_ {1} (\mathbf {x}) - \varepsilon_ {2} (\mathbf {x}).
$$

Soit $\mathbf{u} \in U$ fixé; en considérant des éléments $\mathbf{x}$ de la forme $\mathbf{x} = \mathbf{a} + t\mathbf{u}$ avec $t \in \mathbb{R}$ tels que $\mathbf{x} \in V_{\mathbf{a}}$ , la relation précédente s'écrit : 

$$
L (t \mathbf {u}) = \| t \mathbf {u} \| _ {E} \varepsilon (t \mathbf {u} + \mathbf {a}).
$$

D'une part, l'application $L$ étant linéaire, on a $L(t\mathbf{u}) = tL(\mathbf{u})$ et d'autre part $^{(5)}$ $\|t\mathbf{u}\|_E = |t||\mathbf{u}\|_E$ . Pour tout réel $t$ non nul, on a donc 

$$
L (\mathbf {u}) = \frac {| t |}{t} \| \mathbf {u} \| _ {E} \varepsilon (t \mathbf {u} + \mathbf {a}).
$$

Or, $\lim_{t\to 0}\mathbf{a} + t\mathbf{u} = \mathbf{a}$ et $\lim_{\mathbf{x}\to \mathbf{a}}\varepsilon (\mathbf{x}) = \mathbf{0}_F$ donc $\lim_{t\to 0}\varepsilon (\mathbf{a} + t\mathbf{u}) = \mathbf{0}_F$ . On a par conséquent 

$$
\lim _ {t \to 0 ^ {+}} \frac {| t |}{t} \| \mathbf {u} \| _ {E} \varepsilon (t \mathbf {u} + \mathbf {a}) = \mathbf {0} _ {F} \quad \mathrm{et} \quad \lim _ {t \to 0 ^ {-}} \frac {| t |}{t} \| \mathbf {u} \| _ {E} \varepsilon (t \mathbf {u} + \mathbf {a}) = \mathbf {0} _ {F}.
$$

On en déduit que $L(\mathbf{u}) = \mathbf{0}_F$ pour tout $\mathbf{u} \in U$ . L'application $L$ est donc l'application linéaire nulle sur $U$ , et donc $^{(6)}$ sur $E$ . On en conclut que $L_1 = L_2$ , autrement dit que l'application linéaire $L$ de la définition 10.1 est unique. 

PROPOSITION 10.2 Soient f une application définie sur un ouvert U de E à valeurs dans F et a un élément de U. Si f est différentiable en a alors elle est continue en a. 

Démonstration Si $f$ est différentiable en $\mathbf{a}$ alors, d'après la définition 10.1, il existe une application linéaire continue $L$ de $E$ dans $F$ telle que pour $\mathbf{x}$ au voisinage de $\mathbf{a}$ , on ait : 

$$
f (\mathbf {x}) = f (\mathbf {a}) + L (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon (\mathbf {x}) \quad \text { et } \quad \lim _ {\mathbf {x} \to \mathbf {a}} \varepsilon (\mathbf {x}) = \mathbf {0} _ {F}.
$$

L'application linéaire $L$ étant continue sur $E$ , on a $\lim_{\mathbf{x} \to \mathbf{a}} L(\mathbf{x} - \mathbf{a}) = L(\mathbf{0}_E) = \mathbf{0}_F$ et par conséquent $\lim_{\mathbf{x} \to \mathbf{a}} f(\mathbf{x}) = f(\mathbf{a})$ . Cela exprime la continuité de $f$ en $\mathbf{a}$ . 

## DÉFINITION 10.2

✗ Une application f définie sur un ouvert U de E à valeurs dans F est dite différentiable sur U si elle est différentiable en tout point de U. 

✗ Soit f une application définie sur un ouvert U de E à valeurs dans F, différentiable sur U. On appelle différentielle de f et on note d f l'application 

$$
\begin{array}{c} \mathrm{d} f: U \longrightarrow \mathcal {L} _ {c} (E, F) \\ \mathbf {a} \longmapsto \mathrm{d} f _ {\mathbf {a}} \end{array}
$$

On déduit de la proposition 10.2 que si une application f d'un ouvert U de E à valeurs dans F est différentiable sur U alors elle est continue sur U. 

Exemple Considérons l'application $^{(7)}$ $\Phi: M \in \mathrm{GL}_{n}(\mathbb{R}) \mapsto M^{-1} \in \mathrm{GL}_{n}(\mathbb{R})$ qui à une matrice inversible de $\mathcal{M}_{n}(\mathbb{R})$ associe son inverse. Pour une matrice $H \in \mathcal{M}_{n}(\mathbb{R})$ telle que $M + H \in \mathrm{GL}_{n}(\mathbb{R})$ , commençons par remarquer que 

$$
\mathbf {M} \big ((\mathbf {M} + \mathbf {H}) ^ {- 1} - \mathbf {M} ^ {- 1} \big) (\mathbf {M} + \mathbf {H}) = \mathbf {M} - (\mathbf {M} + \mathbf {H}) = - \mathbf {H}
$$

d'où 

$$
(\mathrm{M} + \mathrm{H}) ^ {- 1} - \mathrm{M} ^ {- 1} = - \mathrm{M} ^ {- 1} \mathrm{H} (\mathrm{M} + \mathrm{H}) ^ {- 1}.
$$

On a donc $(\mathbf{M} + \mathbf{H})^{-1} = \mathbf{M}^{-1} - \mathbf{M}^{-1}\mathbf{H}(\mathbf{M} + \mathbf{H})^{-1}$ de sorte que 

$$
\begin{array}{r l} \Phi (\mathrm{M} + \mathrm{H}) - \Phi (\mathrm{M}) & = (\mathrm{M} + \mathrm{H}) ^ {- 1} - \mathrm{M} ^ {- 1} \\ & = - \mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1} + \mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1} \mathrm{H} (\mathrm{M} + \mathrm{H}) ^ {- 1}. \end{array}
$$

Vérifions que cette relation est formée d'un « terme linéaire en H » et d'un « terme petit par rapport à H ». Posons $^{(8)}$ : 

$$
\begin{array}{l} L: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto - \mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1} \quad \text {et} \\ \varepsilon : \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \left\{ \begin{array}{c l} \frac {1}{\| \mathrm{H} \|} \mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1} \mathrm{H} (\mathrm{M} + \mathrm{H}) ^ {- 1} & \text {si H\neq 0}, \\ 0 & \text {si H = 0}. \end{array} \right. \end{array}
$$

D'une part, l'application L est linéaire puisque $\forall(\lambda,\mu)\in\mathbb{R}^{2}\;\forall(\mathrm{A},\mathrm{B})\in\mathcal{M}_{n}(\mathbb{R})^{2}$ , 

$$
\begin{array}{c} L (\lambda \mathrm{A} + \mu \mathrm{B}) = - \mathrm{M} ^ {- 1} (\lambda \mathrm{A} + \mu \mathrm{B}) \mathrm{M} ^ {- 1} = - \lambda \mathrm{M} ^ {- 1} \mathrm{AM} ^ {- 1} - \mu \mathrm{M} ^ {- 1} \mathrm{BM} ^ {- 1} \\ = \lambda L (\mathrm{A}) + \mu L (\mathrm{B}) \end{array}
$$

et elle est continue car d'après le théorème 9.4 p. 582, en dimension finie toutes les applications linéaires sont continues. D'autre part, on a $^{(8)}$ : 

$$
0 \leqslant \| \varepsilon (\mathrm{H}) \| \leqslant \| \mathrm{M} ^ {- 1} \| ^ {2} \| \mathrm{H} \| \| (\mathrm{M} + \mathrm{H}) ^ {- 1} \|.
$$

Par le théorème d'encadrement $^{(9)}$ , on en déduit que $\varepsilon(\mathrm{H})$ tend vers 0 lorsque H tend vers 0. Ceci prouve que $\Phi$ est différentiable sur $\mathrm{GL}_{n}(\mathbb{R})$ et que sa différentielle $d\Phi$ est 

$$
\mathrm{d} \Phi : \mathrm{M} \in \operatorname{GL} _ {n} (\mathbb {R}) \longmapsto \mathrm{d} \Phi_ {\mathrm{M}},
$$

$\mathrm{où~d}\Phi_{\mathbb{M}}:\mathrm{H}\in \mathcal{M}_{n}(\mathbb{R})\longmapsto -\mathrm{M}^{-1}\mathrm{HM}^{-1}.$ 

Liens entre la notion de différentiabilité et de dérivabilité pour les fonctions d'une variable réelle 

PROPOSITION 10.3 Soit f une application définie sur un intervalle ouvert I de R à valeurs dans R. L'application f est différentiable sur I si et seulement si f est dérivable sur I. Dans ce cas, la différentielle de f en a ∈ I est 

$$
\mathrm{d} f _ {a}: h \in \mathbb {R} \longmapsto h f ^ {\prime} (a) \in \mathbb {R}.
$$

Démonstration $\triangleright$ Supposons que l'application $f$ est différentiable en $a\in I$ . Il existe une application linéaire $\mathrm{d}f_{a}$ de $\mathbb{R}$ dans $\mathbb{R}$ telle que pour $h$ au voisinage de 0 avec $a + h\in I$ , on ait 

$$
f (a + h) = f (a) + \mathrm{d} f _ {a} (h) + | h | \varepsilon (h) \quad \text { avec } \quad \lim _ {h \to 0} \varepsilon (h) = 0.
$$

L'application $\mathrm{df}_a$ étant linéaire, pour $h\in \mathbb{R}$ on a $\mathrm{df}_a(h) = h\mathrm{df}_a(1)$ et le taux d'accroissement de $f$ en $a$ vaut : 

$$
\frac {f (a + h) - f (a)}{h} = \frac {\mathrm{d} f _ {a} (h)}{h} + \frac {| h |}{h} \varepsilon (h) = \mathrm{d} f _ {a} (1) + \frac {| h |}{h} \varepsilon (h).
$$

On en déduit que le taux d'accroissement de $f$ en $a$ admet $\mathrm{d}f_a(1)$ pour limite lorsque $h$ tend vers 0 et par conséquent que l'application $f$ est dérivable en $a$ et de dérivée $f'(a) = \mathrm{d}f_a(1)$ . 

$\triangleright$ Réciproquement, supposons que $f$ est dérivable en $a$ . On a alors 

$$
f ^ {\prime} (a) = \lim _ {h \to 0} \frac {f (a + h) - f (a)}{h},
$$

et par conséquent : 

$$
\lim _ {h \to 0} \frac {f (a + h) - f (a) - h f ^ {\prime} (a)}{h} = 0.
$$

Cela signifie que $f(a + h) - f(a) - hf'(a) = \mathcal{O}_0(h)$ , autrement dit que l'on a $f(a + h) = f(a) + L(h) + \mathcal{O}_0(h)$ où $L: h \in \mathbb{R} \mapsto hf'(a) \in \mathbb{R}$ est une application linéaire. On en déduit que $f$ est différentiable en $a$ de différentielle en $a$ l'application 

$$
\mathrm{d} f _ {a}: h \in \mathbb {R} \longmapsto h f ^ {\prime} (a) \in \mathbb {R}.
$$

En appliquant la proposition 10.3 à chacune des fonctions coordonnées $f_{1}, f_{2}, \ldots, f_{p}$ d'une fonction $f$ de $\mathbb{R}$ dans $\mathbb{R}^{p}$ , on obtient le résultat suivant. 

PROPOSITION 10.4 Soit f une application définie sur un intervalle ouvert I de R à valeurs dans $\mathbb{R}^p$ . L'application f est différentiable sur I si et seulement si les p fonctions coordonnées $f_1, f_2, \ldots, f_p$ de f sont dérivables sur I. Dans ce cas, la différentielle de f en $a \in I$ est 

$$
\mathrm{d} f _ {a}: h \in \mathbb {R} \longmapsto \left(h f _ {1} ^ {\prime} (a), h f _ {2} ^ {\prime} (a), \dots , h f _ {p} ^ {\prime} (a)\right) \in \mathbb {R} ^ {p}.
$$

Par la suite, lorsque l'on étudiera une application définie sur $I \subset \mathbb{R}$ et à valeurs dans $\mathbb{R}^{p}$ , on utilisera assez fréquemment la notation $f'$ pour désigner la différentielle $df$ de $f$ , i.e. on notera 

$$
f ^ {\prime} (a) = (f _ {1} ^ {\prime} (a), f _ {2} ^ {\prime} (a), \ldots , f _ {p} ^ {\prime} (a)) \in \mathbb {R} ^ {p}.
$$

## Différentiabilité des applications linéaires

D'après le théorème 9.4 p. 582, toute application linéaire d'un espace vectoriel normé de dimension finie E à valeurs dans un espace vectoriel normé F est continue. On montre ici un résultat concernant la différentiabilité d'une telle application. 

PROPOSITION 10.5 Soit f une application linéaire d'un espace vectoriel E de dimension finie à valeurs dans un espace vectoriel F. L'application f est différentiable sur E et on a 

$$
\forall \mathbf {a} \in E \quad \mathrm{d} f _ {\mathbf {a}} = f.
$$

Démonstration Puisque l'application f est linéaire, pour tous $a \in E$ et $h \in E$ on a $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + f(\mathbf{h})$ . D'après la définition 10.1, cela implique que f est différentiable en a et que sa différentielle ${}^{(10)}$ est $df_{a}: h \in E \mapsto f(h) \in F$ . □ 

## Exemples.

1. Pour $n \in \mathbb{N}^*$ , considérons l'application $f: P \in \mathbb{R}_n[X] \mapsto P' \in \mathbb{R}_{n-1}[X]$ qui à un polynôme associe son polynôme dérivé. Cette application est linéaire et l'espace vectoriel $\mathbb{R}_n[X]$ est de dimension finie. On en déduit que l'application $f$ est différentiable sur $\mathbb{R}_n[X]$ et que, pour tout $P \in \mathbb{R}_n[X]$ on a $\mathrm{d}f_P = f$ . 

2. Considérons l'application linéaire $f: P \in \mathbb{R}[X] \mapsto P' \in \mathbb{R}[X]$ . Contrairement à l'exemple précédent, l'espace vectoriel sur lequel est définie l'application $f$ n'est pas de dimension finie. On va montrer que la différentiabilité de $f$ dépend du choix de la norme $\|\cdot\|$ sur l'espace $\mathbb{R}[X]$ . Il résulte de la preuve de la proposition 10.5, que si $f$ est différentiable sur $\mathbb{R}[X]$ , sa différentielle en $P \in \mathbb{R}[X]$ est nécessairement $\mathrm{d}f_{P} = f$ . L'application $f$ sera différentiable sur $\mathbb{R}[X]$ si pour tout $P \in \mathbb{R}[X]$ , l'application linéaire $\mathrm{d}f_{P}$ est continue sur $\mathbb{R}[X]$ pour la norme $\|\cdot\|$ . 

Munissons l'espace vectoriel $\mathbb{R}[X]$ de la norme $\| \cdot \|_{\infty}$ définie pour $P = \sum_{k=1}^{n} a_k X^k$ par $\| P \|_{\infty} = \max_{k \in \{1, \ldots, n\}} |a_k|$ . Considérons, pour $n \in \mathbb{N}^*$ , le polynôme $P_n = X^n$ . On a $\| P_n \|_{\infty} = 1$ et $\| f(P_n) \|_{\infty} = \| nX^{n-1} \|_{\infty} = n$ . Cela montre qu'il n'existe pas de constante $C \in \mathbb{R}$ telle que pour tout polynôme $P \in \mathbb{R}[X]$ on ait $\| f(P) \|_{\infty} \leqslant C \| P \|_{\infty}$ . Ainsi, l'application linéaire $f$ n'est pas continue lorsque $\mathbb{R}[X]$ est muni de la norme $\| \cdot \|_{\infty}$ , voir la définition 9.5 p. 546. On en déduit que $\mathrm{d}f_P$ n'est pas continue sur $\mathbb{R}[X]$ muni de la norme $\| \cdot \|_{\infty}$ et donc que $f$ n'est pas différentiable en $P \in \mathbb{R}[X]$ . On peut également conclure en utilisant la proposition 10.2 : $f$ n'étant pas continue sur $\mathbb{R}[X]$ muni de la norme $\| \cdot \|_{\infty}$ , elle ne peut pas être différentiable. 

On peut aussi munir l'espace vectoriel $\mathbb{R}[X]$ de la norme $\| \cdot \| _0$ définie par 

$$
P \in \mathbb {R} [ X ] \longmapsto | P (0) | + \| P ^ {\prime} \| _ {\infty}.
$$

Notons que l'application linéaire $f$ de $(\mathbb{R}[X],\|\cdot\|_{0})$ dans $(\mathbb{R}[X],\|\cdot\|_{\infty})$ est continue puisque pour tout polynôme $P\in\mathbb{R}[X]$ on a $^{(11)}$ 

$$
\| f (P) \| _ {\infty} = \| P ^ {\prime} \| _ {\infty} \leqslant | P (0) | + \| P ^ {\prime} \| _ {\infty} = \| P \| _ {0}.
$$

Le même raisonnement que celui effectué lors de la preuve de la proposition 10.5 permet d'affirmer que, bien que l'espace vectoriel $\mathbb{R}[X]$ ne soit pas de dimension finie, l'application $f$ de $(\mathbb{R}[X], \| \cdot \|_0)$ dans $(\mathbb{R}[X], \| \cdot \|_\infty)$ est différentiable sur $\mathbb{R}[X]$ et pour tout $P \in \mathbb{R}[X]$ on a $\mathrm{d}f_P = f$ . 

Exercice 10.1 Soit $E$ un espace vectoriel normé de dimension finie égale à $n$ et $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ une base de $E$ . 

1 - Déterminer la différentielle d'une forme bilinéaire $^{(12)}$ sur $E \times E$ . 

2 - Déterminer la différentielle d'une forme quadratique $^{(13)}$ sur E. 

## Différentiabilité de la norme

On a montré p. 572 que dans un espace vectoriel normé \((E, \| \cdot \|\)\), l'application \(N: \mathbf{x} \in E \mapsto \| \mathbf{x} \|\) était continue sur \((E, \| \cdot \|\)\). On va vérifier que cette application n'est pas différentiable en \(\mathbf{0}_E\). 

Raisonnons par l'absurde. Si $N$ est différentiable en $\mathbf{0}_{E}$ alors d'après la définition 10.1, il existe une application linéaire continue $\mathrm{d}N_{\mathbf{0}_{E}}$ de $E$ dans $\mathbb{R}$ , et une application $\varepsilon$ de $E$ dans $\mathbb{R}$ de limite nulle en $\mathbf{0}_{E}$ telles que pour tout $\mathbf{x}$ dans un voisinage de $\mathbf{0}_{E}$ on ait 

$$
\| \mathbf {x} \| = \| \mathbf {0} _ {E} \| + \mathrm{d} N _ {\mathbf {0} _ {E}} (\mathbf {x}) + \| \mathbf {x} \| \varepsilon (\mathbf {x}).
$$

En écrivant cette égalité pour -x, on obtient 

$$
\| - \mathbf {x} \| = \| \mathbf {0} _ {E} \| + \mathrm{d} N _ {\mathbf {0} _ {E}} (- \mathbf {x}) + \| - \mathbf {x} \| \varepsilon (- \mathbf {x}).
$$

Puisque $\| \mathbf{0}_E\| = 0$ , que $\| -\mathbf{x}\| = \| \mathbf{x}\|$ et que $\mathrm{d}N_{\mathbf{0}_E}$ est une application linéaire, on obtient en sommant les deux égalités ci-dessus : 

$$
2 \| \mathbf {x} \| = \cdot \| \mathbf {x} \| + \| - \mathbf {x} \| = \mathrm{d} N _ {\mathbf {0} _ {E}} (\mathbf {x}) - \mathrm{d} N _ {\mathbf {0} _ {E}} (\mathbf {x}) + \| \mathbf {x} \| \varepsilon_ {1} (\mathbf {x}) = \| \mathbf {x} \| \varepsilon_ {1} (\mathbf {x})
$$

où $\varepsilon_{1}: \mathbf{x} \mapsto \varepsilon(\mathbf{x}) + \varepsilon(-\mathbf{x})$ . On en déduit que pour tout $\mathbf{x} \neq \mathbf{0}_{E}$ on a $\varepsilon_{1}(\mathbf{x}) = 2$ . Cela est incompatible avec la propriété : 

$$
\lim _ {\mathbf {x} \rightarrow \mathbf {0} _ {E}} \varepsilon_ {1} (\mathbf {x}) = \lim _ {\mathbf {x} \rightarrow \mathbf {0} _ {E}} \varepsilon (\mathbf {x}) + \lim _ {\mathbf {x} \rightarrow \mathbf {0} _ {E}} \varepsilon (- \mathbf {x}) = 0.
$$

Remarque En un point $\mathbf{a} \neq \mathbf{0}_E$ , on ne pas conclure sur la différentiabilité de l'application norme. En effet, selon le choix de la norme $N$ sur $E$ et selon le choix du point $\mathbf{a} \in E$ , l'application $N$ peut être différentiable en $\mathbf{a}$ ou non différentiable en $\mathbf{a}$ . Par exemple, si la norme est subordonnée à un produit scalaire, c'est-à-dire s'il existe un produit scalaire $\langle \cdot, \cdot \rangle$ sur $E$ tel que pour tout $\mathbf{x} \in E$ on ait $N(\mathbf{x}) = \sqrt{\langle \mathbf{x}, \mathbf{x} \rangle}$ alors en vertu des propriétés de bilinéarité du produit scalaire et de la dérivabilité de l'application $x \in \mathbb{R}_+^* \mapsto \sqrt{x}$ , on montre que $N$ est différentiable en tout $\mathbf{a} \in E \setminus \{\mathbf{0}\}$ . Par contre, si on considère la norme sur $\mathbb{R}^2$ définie par $N(x_1, x_2) = |x_1| + |x_2|$ alors on peut montrer (comme on l'a fait ci-dessus) que l'application $N$ n'est pas différentiable en $\mathbf{a} = (1, 0)$ . 

## Applications de classe $\mathcal{C}^1$

Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux espaces vectoriels normés et $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ . Si une application $f$ de $U$ dans $F$ est différentiable en tout point a de $U$ alors on dit que l'application $f$ est différentiable sur $U$ . On appelle différentielle de $f$ l'application 

$$
\mathrm{d} f: \mathbf {a} \in U \longmapsto \mathrm{d} f _ {\mathbf {a}} \in \mathcal {L} _ {c} (E, F).
$$

Une norme sur l'espace des applications linéaires de E dans F est définie par $^{(14)}$ 

$$
\forall L \in \mathcal {L} _ {c} (E, F) \quad \| | L \| | _ {\mathcal {L} _ {c} (E, F)} = \sup _ {\mathbf {h} \in E} \frac {\| L (\mathbf {h}) \| _ {F}}{\| \mathbf {h} \| _ {E}}.
$$

Ainsi, l'application $df$ sera continue sur $U$ si pour tout $\mathbf{a} \in U$ , on a 

$$
\lim _ {\mathbf {x} \to \mathbf {a}} \| | \mathrm{d} f _ {\mathbf {x}} - \mathrm{d} f _ {\mathbf {a}} | \| _ {\mathcal {L} _ {c} (E, F)} = 0,
$$

$\mathrm{ou}\|\mathrm{d}f_{\mathbf{x}} - \mathrm{d}f_{\mathbf{a}}\|_{\mathcal{L}_{\mathbf{c}}(E,F)} = \sup_{\mathbf{h}\in E}\frac{\|\mathrm{d}f_{\mathbf{x}}(\mathbf{h}) - \mathrm{d}f_{\mathbf{a}}(\mathbf{h})\|_F}{\|\mathbf{h}\|_E}.$ 

Les considérations sur la continuité de l'application différentielle nous amènent à introduire la définition suivante. 

DÉFINITION 10.3 Soient $(E, \| \cdot \|_E)$ et $(F, \| \cdot \|_F)$ deux espaces vectoriels normés et $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ . Une application $f$ de $U$ dans $F$ est dite de classe $C^1$ sur $U$ si elle est différentiable sur $U$ et si df est continue sur $U$ . 

Exemple Nous avons vu p. 611 que l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto x _ {1} ^ {2} + 2 (x _ {1} + x _ {2}) + x _ {2} ^ {2}
$$

est différentiable sur $\mathbb{R}^2$ et que sa différentielle en $\mathbf{a} = (a_1, a_2) \in \mathbb{R}^2$ est 

$$
\mathrm{d} f _ {\mathbf {a}}: (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \mapsto 2 a _ {1} h _ {1} + 2 h _ {1} + 2 h _ {2} + 2 a _ {2} h _ {2}.
$$

Considérons pour $\mathbf{x} = (x_{1}, x_{2}) \in \mathbb{R}^{2}$ et pour $\mathbf{h} = (h_{1}, h_{2}) \in \mathbb{R}^{2}$ la quantité 

$$
\Delta = \frac {\left| \mathrm{d} f _ {\mathbf {x}} (h _ {1} , h _ {2}) - \mathrm{d} f _ {\mathbf {a}} (h _ {1} , h _ {2}) \right|}{\| \mathbf {h} \| _ {\infty}}.
$$

On a 

$$
\begin{array}{l l} \Delta & = \frac {| 2 (x _ {1} - a _ {1}) h _ {1} + 2 (x _ {2} - a _ {2}) h _ {2} |}{\| \mathbf {h} \| _ {\infty}} \leqslant 2 | x _ {1} - a _ {1} | \frac {| h _ {1} |}{\| \mathbf {h} \| _ {\infty}} + 2 | x _ {2} - a _ {2} | \frac {| h _ {2} |}{\| \mathbf {h} \| _ {\infty}} \\ & \leqslant 2 | x _ {1} - a _ {1} | + 2 | x _ {2} - a _ {2} | = 2 \| \mathbf {x} - \mathbf {a} \| _ {1}. \end{array}
$$

Lorsque x tend vers a, la quantité $|x_{1}-a_{1}|+|x_{2}-a_{2}|$ tend vers zéro. On en déduit que pour tout $a\in R^{2}$ , la différentielle df est continue en a. L'application df est donc continue sur $R^{2}$ . 

Une application différentiable sur un ouvert U n'est pas nécessairement une application de classe $C^{1}$ sur l'ouvert U. Nous verrons ultérieurement que l'application f définie sur $R^{2}$ par 

$$
f (x _ {1}, x _ {2}) = \left\{ \begin{array}{c l} x _ {2} ^ {2} \sin \left(\frac {x _ {1}}{x _ {2}}\right) & \text {si} x _ {2} \neq 0 \\ 0 & \text {si} x _ {2} = 0 \end{array} \right.
$$

est différentiable sur $\mathbb{R}^2$ mais n'est pas de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$ . 

## 10.1.2 Opérations sur les applications différentiables

## Somme d'applications différentiables

Tout comme la dérivée dans le cas des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ , la notion de différentielle se comporte bien vis-à-vis de l'addition et de la multiplication par un scalaire : si $f$ et $g$ sont deux applications de $U$ dans $E$ , différentiables sur $U$ , et si $\lambda$ et $\mu$ sont deux réels alors $\lambda f + \mu g$ est aussi différentiable sur $U$ . De plus, la différentielle est donnée par 

$$
\mathrm{d} (\lambda f + \mu g) = \lambda \mathrm{d} f + \mu \mathrm{d} g.
$$

Example L'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}^{2}+2(x_{1}+x_{2})+x_{2}^{2}$ étant la somme de l'application linéaire $L:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto 2(x_{1}+x_{2})$ et de la forme quadratique $q:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}^{2}+x_{2}^{2}$ , on a $df=dL+dq$ . Or, pour tout $(a_{1},a_{2})\in\mathbb{R}^{2}$ et tout $(h_{1},h_{2})\in\mathbb{R}^{2}$ on a 

- d'une part $\mathrm{d}L_{(a_1,a_2)}(h_1,h_2) = L(h_1,h_2)$ , voir la proposition 10.5; 

- et d'autre part $\mathrm{d}q_{(a_1,a_2)}(h_1,h_2) = 2B((a_1,a_2),(h_1,h_2))$ où $B$ est la forme polaire associée à la forme quadratique $q$ , voir l'exercice 10.1 p. 616. 

On en déduit que $^{(15)}$ 

$$
\mathrm{d} f _ {(a _ {1}, a _ {2})}: (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \mapsto 2 h _ {1} + 2 h _ {2} + 2 a _ {1} h _ {1} + 2 a _ {2} h _ {2}.
$$

## Composée d'applications différentiables

On a également le résultat suivant concernant la différentiabilité de la composée de deux applications. 

PROPOSITION 10.6 Soient E, F et G trois espaces vectoriels normés, U un ouvert de E et V un ouvert de F. Soit f une application de U dans V, différentiable en a ∈ U et g une application de V dans G, différentiable en b = f(a). L'application composée g ∘ f de U dans G est différentiable en a et on a 

$$
d (g \circ f) _ {\mathbf {a}} = \mathrm{d} g _ {\mathbf {b}} \circ \mathrm{d} f _ {\mathbf {a}}.
$$

Démonstration L'application g étant différentiable en $f(\mathbf{a})$ , pour y dans un voisinage de $\mathbf{b} = f(\mathbf{a})$ , on a 

$$
g (\mathbf {y}) = g (\mathbf {b}) + \mathrm{d} g _ {\mathbf {b}} (\mathbf {y} - \mathbf {b}) + \| \mathbf {y} - \mathbf {b} \| _ {F} \varepsilon_ {1} (\mathbf {y}) \quad \text {   avec   } \quad \lim _ {\mathbf {y} \to \mathbf {b}} \varepsilon_ {1} (\mathbf {y}) = \mathbf {0} _ {G}.
$$

En prenant pour y des valeurs de la forme $\mathbf{y} = f(\mathbf{x})$ avec x dans un voisinage de a, on obtient 

$$
g (f (\mathbf {x})) = g (f (\mathbf {a})) + \mathrm{d} g _ {\mathbf {b}} (f (\mathbf {x}) - f (\mathbf {a})) + \| f (\mathbf {x}) - f (\mathbf {a}) \| _ {F} \varepsilon_ {1} (f (\mathbf {x}))\tag{2}
$$

avec $\lim_{\mathbf{x}\to \mathbf{a}}\varepsilon_1(f(\mathbf{x})) = \mathbf{0}_G$ . L'application $f$ étant différentiable en $\mathbf{a}$ , on a aussi 

$$
f (\mathbf {x}) - f (\mathbf {a}) = \mathrm{d} f _ {\mathbf {a}} (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon_ {2} (\mathbf {x}) \quad \text { avec } \quad \lim _ {\mathbf {x} \to \mathbf {a}} \varepsilon_ {2} (\mathbf {x}) = \mathbf {0} _ {F}.\tag{3}
$$

En combinant les relations (2) et (3), on obtient 

$$
g (f (\mathbf {x})) = g (f (\mathbf {a})) + \mathrm{d} g _ {f (\mathbf {a})} (\mathrm{d} f _ {\mathbf {a}} (\mathbf {x} - \mathbf {a})) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon (\mathbf {x})
$$

où on a posé 

$$
\varepsilon (\mathbf {x}) = \mathrm{d} g _ {f (\mathbf {a})} (\varepsilon_ {2} (\mathbf {x})) + \frac {\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| _ {E} \varepsilon_ {2} (\mathbf {x}) \| _ {F}}{\| \mathbf {x} - \mathbf {a} \| _ {E}} \varepsilon_ {1} (f (\mathbf {x})).
$$

Comme $\mathrm{d}f$ et $\mathrm{d}g$ sont des applications linéaires et continues, la fonction $\varepsilon$ admet zéro pour limite lorsque $\mathbf{x}$ tend vers $\mathbf{a}$ . On en conclut que $g \circ f$ est différentiable en $\mathbf{a}$ , de différentielle en $\mathbf{a}$ l'application $d(g \circ f)_{\mathbf{a}}: \mathbf{h} \in E \longmapsto \mathrm{d}g_{f(\mathbf{a})}(\mathrm{d}f_{\mathbf{a}}(\mathbf{h}))$ . 

Exemple Considérons l'application $\Psi: M \in \mathrm{GL}_{n}(\mathbb{R}) \mapsto \mathrm{Tr}(M^{-1})$ qui est la composée de l'application trace avec l'application « inversion de matrice ». Schématiquement on a : 

$$
\begin{array}{c} \operatorname{GL} _ {n} (\mathbb {R}) \longrightarrow \operatorname{GL} _ {n} (\mathbb {R}) \longrightarrow \mathbb {R} \\ \operatorname{M} \longmapsto \operatorname{M} ^ {- 1} \longmapsto \operatorname{Tr} (\operatorname{M} ^ {- 1}). \end{array}
$$

L'application trace étant linéaire, d'après la proposition 10.5, sa différentielle en tout point est égale à elle-même, i.e. 

$$
\forall \mathrm{M} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{dTr} _ {\mathrm{M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (H).
$$

La différentielle de l'application $\Phi : \mathbf{M} \in \mathrm{GL}_n(\mathbb{R}) \mapsto \mathbf{M}^{-1}$ a été étudiée p. 613; on a 

$$
\forall \mathrm{M} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{d} \Phi_ {\mathrm{M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto - \mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1}.
$$

La proposition 10.6 indique que $\mathrm{d}\Psi_{\mathbf{M}} = \mathrm{d}\mathrm{Tr}_{\Phi (\mathbf{M})}\circ \mathrm{d}\Phi_{\mathbf{M}}$ pour tout $\mathbf{M}\in \mathrm{GL}_n(\mathbb{R})$ . Autrement dit, on a 

$$
\forall \mathrm{M} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{d} \Psi_ {\mathrm{M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto - \operatorname{Tr} \left(\mathrm{M} ^ {- 1} \mathrm{HM} ^ {- 1}\right).
$$

Exercice 10.2 Soient $U$ l'ensemble des matrices de $\mathcal{M}_n(\mathbb{R})$ de trace non nulle et $\xi : \mathrm{M} \mapsto 1 / \mathrm{Tr}(\mathrm{M})$ . 

1 - Justifier que $U$ est un sous-ensemble ouvert de $\mathcal{M}_{n}(\mathbb{R})$ . 

2 - En utilisant la proposition 10.6, montrer que la différentielle de $\xi$ est 

$\mathrm{d}\xi : M \in U \mapsto \mathrm{d}\xi_M \in \mathcal{L}_c(\mathcal{M}_n(\mathbb{R}), \mathbb{R})$ où $\mathrm{d}\xi_M : H \in \mathcal{M}_n(\mathbb{R}) \mapsto -\mathrm{Tr}(H) / \mathrm{Tr}(\mathrm{M})^2$ . 

## Au sujet du produit et du quotient d'applications différentiables

Parmi les exemples de calcul d'applications différentielles remarquons que l'on a su calculer $^{(16)}$ la différentielle d'une forme quadratique, c'est-à-dire $^{(17)}$ la différentielle d'un produit de formes linéaires et que l'on a aussi déterminé p. 620 la différentielle de l'application $M \in \mathrm{GL}_{n}(\mathbb{R}) \mapsto M^{-1}$ , c'est-à-dire la différentielle de l'inverse $^{(18)}$ de l'application $id: M \in \mathrm{GL}_{n}(\mathbb{R}) \mapsto M$ . 

Plus généralement, on peut se poser la question suivante : si deux applications $f$ et $g$ définies sur un ouvert $U$ de $E$ à valeurs dans $F$ sont différentiables, est-ce que le produit $f \times g$ et le quotient $f/g$ sont différentiables ? 

Une première remarque est de constater que ces deux opérations, produit et quotient entre applications, n'ont pas toujours de sens. Par exemple si $F = R^{2}$ alors on ne sait pas faire le produit de deux éléments de $R^{2}$ . Pour pouvoir définir le produit ou le quotient, il faut supposer que l'ensemble d'arrivée F possède non seulement une structure d'espace vectoriel normé mais puisse aussi être muni d'une loi de composition interne « produit ». 

Avec la structure d'algèbre normé, voir la définition 9.3 p. 544, on dispose de la structure nécessaire pour définir la différentielle d'un produit. 

PROPOSITION 10.7 Soient $(E, \| \cdot \|_E)$ un espace vectoriel normé, $(F, \| \cdot \|_F)$ une algèbre normée, $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ et $f$ et $g$ deux applications de $U$ dans $F$ . Si les applications $f$ et $g$ sont différentiables en $\mathbf{x} \in U$ alors le produit $f \times g$ est différentiable en $\mathbf{x}$ et la différentielle de $f \times g$ en $\mathbf{x}$ est l'application $\mathrm{d}(f \times g)_\mathbf{x}$ définie par 

$$
\forall \mathbf {h} \in E \quad \mathrm{d} (f \times g) _ {\mathbf {x}} (\mathbf {h}) = \mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) \times g (\mathbf {x}) + f (\mathbf {x}) \times \mathrm{d} g _ {\mathbf {x}} (\mathbf {h}).
$$

Démonstration Pour montrer que $f \times g$ est différentiable en $\mathbf{x} \in U$ , de différentielle l'application $\mathrm{d}(f \times g)_{\mathbf{x}}: \mathbf{h} \in E \mapsto \mathrm{d}f_{\mathbf{x}}(\mathbf{h}) \times g(\mathbf{x}) + f(\mathbf{x}) \times \mathrm{d}g_{\mathbf{x}}(\mathbf{h})$ , nous allons montrer que pour tout $\mathbf{h} \in E$ , on a 

$$
(f \times g) (\mathbf {x} + \mathbf {h}) = (f \times g) (\mathbf {x}) + \mathrm{d} (f \times g) _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \| _ {E}).
$$

On peut remarquer que comme les applications $df_{x}$ et $dg_{x}$ sont des applications linéaires continues, l'application $\mathrm{d}(f \times g)_{\mathbf{x}}$ est une application linéaire continue. 

Puisque les applications $f$ et $g$ sont différentiables en $\mathbf{x}$ , pour tout $\mathbf{h}$ au voisinage de $\mathbf{0}$ dans $E$ on a 

$$
\begin{array}{l} f (\mathbf {x} + \mathbf {h}) = f (\mathbf {x}) + \mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \| _ {E}), \\ g (\mathbf {x} + \mathbf {h}) = g (\mathbf {x}) + \mathrm{d} g _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \| _ {E}) = g (\mathbf {x}) + \mathcal {O} _ {\mathbf {0}} (1). \end{array}\tag{4}
$$

$\mathrm{Or}^{(19)}$ : 

$$
(f \times g) (\mathbf {x} + \mathbf {h}) - (f \times g) (\mathbf {x}) = (f (\mathbf {x} + \mathbf {h}) - f (\mathbf {x})) \times g (\mathbf {x} + \mathbf {h}) + f (\mathbf {x}) \times (g (\mathbf {x} + \mathbf {h}) - g (\mathbf {x})).
$$

En utilisant les relations (4), on en déduit que 

$$
\begin{array}{r l} (f \times g) (\mathbf {x} + \mathbf {h}) - (f \times g) (\mathbf {x}) & = \big (\mathrm{d} f _ {\mathbf {x}} (h) + \mathcal {O} _ {0} (\| \mathbf {h} \| _ {E}) \big) \times \big (g (\mathbf {x}) + \mathcal {O} _ {0} (1) \big) \\ & \qquad + f (\mathbf {x}) \times \big (\mathrm{d} g _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {0} (\| \mathbf {h} \| _ {E}) \big) \\ & = \mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) \times g (\mathbf {x}) + f (\mathbf {x}) \times \mathrm{d} g _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {0} (\| \mathbf {h} \| _ {E}) \\ & = \mathrm{d} (f \times g) _ {\mathbf {x}} (\mathbf {h}) + \mathcal {O} _ {0} (\| \mathbf {h} \| _ {E}). \end{array}
$$

Le résultat est démontré. 

## Exemples

1. Considérons deux applications $f$ et $g$ définies sur un ouvert $I$ de $\mathbb{R}$ à valeurs dans $\mathbb{R}$ et considérons l'application produit $f \times g$ par 

$$
f \times g: x \in I \longmapsto f (x) g (x) \in \mathbb {R}.
$$

La proposition 10.7 indique que si $f$ et $g$ sont différentiables sur $I$ , autrement dit si $f$ et $g$ sont dérivables $^{(20)}$ sur $I$ alors le produit $f \times g$ est aussi différentiable (donc dérivable) sur $I$ . De plus, on a 

$$
\begin{array}{r l} \forall x \in I & \forall h \in \mathbb {R} \quad \mathrm{d} (f \times g) _ {x} (h) = f ^ {\prime} (x) h g (x) + f (x) g ^ {\prime} (x) h \\ & \qquad \qquad \qquad \qquad \qquad = (f ^ {\prime} (x) g (x) + f (x) g ^ {\prime} (x)) h = (f \times g) ^ {\prime} (x) h. \end{array}
$$

On retrouve la formule de la dérivée d'un produit de deux applications réelles d'une variable réelle $^{(21)}$ . 

2. L'application id: $M \in \mathcal{M}_{n}(\mathbb{R}) \mapsto M$ étant une application linéaire, elle est différentiable sur $\mathcal{M}_{n}(\mathbb{R})$ et 

$$
\forall \mathrm{M} \in \mathcal {M} _ {n} (\mathbb {R}) \quad \mathrm{d} (\mathrm{id}) _ {\mathrm{M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \mathrm{H}.
$$

L'espace d'arrivée $\mathcal{M}_{n}(\mathbb{R})$ pouvant être muni d'une structure d'algèbre (voir p. 544), on peut s'intéresser à l'application $f = \mathrm{id} \times \mathrm{id}: M \in \mathcal{M}_{n}(\mathbb{R}) \mapsto M^{2}$ . D'après la proposition 10.7, cette application est différentiable sur $\mathcal{M}_{n}(\mathbb{R})$ et on a 

$$
\forall \mathrm{M} \in \mathcal {M} _ {n} (\mathbb {R}) \quad \mathrm{d} f _ {\mathrm{M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \mathrm{HM} + \mathrm{MH}.
$$

Rappelons $^{(22)}$ qu'un élément a d'un anneau $(A, +, \times)$ est inversible s'il existe $b \in A$ tel que $a \times b = 1_A$ et $b \times a = 1_A$ où l'élément $1_A$ est l'unité de l'anneau A (c'est-à-dire l'élément neutre pour la loi ×). L'inverse d'un élément inversible $a \in A$ est unique $^{(23)}$ et est noté $a^{-1}$ . 

DÉFINITION 10.4 L'ensemble de tous les éléments inversibles d'une algèbre $(A, +, \cdot, \times)$ est l'ensemble, noté $A^{*}$ , défini par 

$$
A ^ {*} = \left\{\mathbf {a} \in A; \exists \mathbf {b} \in . A \quad \mathbf {a} \times \mathbf {b} = \mathbf {1} _ {A} \quad e t \quad \mathbf {b} \times \mathbf {a} = \mathbf {1} _ {A} \right\}
$$

où l'élément 1 $_{A}$ est l'unité de l'anneau (A, +, ×). 

## Exemples

1. L'ensemble des éléments inversibles de l'algèbre des nombres réels $(\mathbb{R}, +, \cdot, \times)$ est l'ensemble $\mathbb{R}^* = \{x \in \mathbb{R} ; x \neq 0\}$ . 

2. Considérons l'algèbre $(\mathcal{M}_{n}(\mathbb{R}), +, \cdot, \times)$ . L'élément unité est la matrice identité $I_{n}$ et l'ensemble des éléments inversibles de l'algèbre $\mathcal{M}_{n}(\mathbb{R})$ est l'ensemble $\mathrm{GL}_{n}(\mathbb{R})$ des matrices inversibles. 

Si une application $f$ définie sur un ouvert $U$ d'un espace vectoriel normé $E$ est à valeurs dans l'ensemble des éléments inversibles $F^{*}$ d'une algèbre normée $F$ alors on définit l'application inverse de $f$ , notée $\frac{1}{f}$ par 

$$
\frac {1}{f}: \mathbf {x} \in U \longmapsto f (\mathbf {x}) ^ {- 1} \in F ^ {*}.
$$

On prendra garde à ne pas confondre l'inverse $\frac{1}{f}$ d'une application $f$ avec d'une part $f(\mathbf{x})^{-1}$ l'inverse de l'élément $f(\mathbf{x})$ pour la multiplication dans le groupe $(F^{*},\times)$ et avec d'autre part $f^{-1}$ la bijection réciproque de $f$ (dans la mesure où elle existe). 

PROPOSITION 10.8 Soient $(E, \| \cdot \|_E)$ un espace vectoriel normé, $(F, \| \cdot \|_F)$ une algèbre normée, $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ et $f$ une application de $U$ dans l'ensemble $F^*$ des éléments inversibles de l'algèbre normée $F$ . Si l'application $f$ est différentiable en $\mathbf{x} \in U$ alors son inverse $\frac{1}{f}$ est différentiable en $\mathbf{x}$ et 

$$
\forall \mathbf {h} \in E \quad \mathrm{d} \left(\frac {1}{f}\right) _ {\mathbf {x}} (\mathbf {h}) = - f (\mathbf {x}) ^ {- 1} \mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) f (\mathbf {x}) ^ {- 1}.
$$

Démonstration La démonstration de ce résultat qui reprend, en la généralisant, l'approche utilisée p. 620 pour déterminer la différentielle de l'application $\mathrm{M} \in \mathrm{GL}_n(\mathbb{R}) \mapsto \mathrm{M}^{-1}$ est laissée en exercice. 

COROLLAIRE 10.1 Soient $(E, \| \cdot \|_E)$ un espace vectoriel normé, $U$ un ensemble ouvert dans $(E, \| \cdot \|_E)$ et $f$ une application de $U$ dans $\mathbb{R}^*$ . Si l'application $f$ est différentiable en $\mathbf{x} \in U$ alors son inverse $\frac{1}{f}$ est différentiable en $\mathbf{x}$ et 

$$
\forall \mathbf {h} \in E \quad \mathrm{d} \left(\frac {1}{f}\right) _ {\mathbf {x}} (\mathbf {h}) = - \frac {\mathrm{d} f _ {\mathbf {x}} (\mathbf {h})}{f (\mathbf {x}) ^ {2}}.
$$

Si $E = F = \mathbb{R}$ alors les notions de dérivabilité et de différentiabilité coincident $^{(24)}$ : si $f$ est une application d'un ouvert $U$ de $\mathbb{R}$ à valeurs dans $\mathbb{R}$ qui est différentiable en $x \in U$ alors elle est dérivable en $x$ et on a 

$$
f ^ {\prime} (x) = \mathrm{d} f _ {x} (1).
$$

La proposition 10.1 s'énonce alors en disant que l'inverse de toute application dérivable $f$ de $U \subset \mathbb{R}$ dans $\mathbb{R}^*$ est dérivable et que 

$$
\forall x \in U \quad \left(\frac {1}{f}\right) ^ {\prime} (x) = - \frac {f ^ {\prime} (x)}{f (x) ^ {2}}.
$$

Signalons qu'une approche analogue peut être mise en œuvre pour étudier les applications de classe $C^{1}$ : la somme, la composée, le produit, etc. d'applications de classe $C^{1}$ sont aussi de classe $C^{1}$ . 

## 10.1.3 Utilisation des différentielles en physique

Pour conclure cette partie, donnons deux exemples d'utilisation des différentielles pour l'étude de problèmes physiques. 

## Conservation de l'énergie le long d'une trajectoire

Le principe fondamental de la dynamique exprime le fait que dans un repère galiléen, la somme des forces F qui s'exercent sur un point matériel de masse m est proportionnelle à son accélération. Si on note $\mathbf{x}(t) \in \mathbb{R}^{3}$ la position et $\mathbf{v}(t) = \mathbf{x}'(t) \in \mathbb{R}^{3}$ la vitesse de ce point au temps $t \in R^{+}$ alors son accélération est donnée par $^{(25)}\mathbf{v}'(t)$ et le principe fondamental de la dynamique s'écrit : 

$$
m \mathbf {v} ^ {\prime} (t) = \mathbf {F} (\mathbf {x} (t)).
$$

L'inconnue dans ce problème est le vecteur position $\mathbf{x}(t)$ à chaque instant $t$ . L'application $\mathbf{x}: t \in \mathbb{R}^{+} \mapsto \mathbf{x}(t) \in \mathbb{R}^{3}$ est un arc paramétré dans l'espace $^{(26)}$ . La trajectoire du point, qui est la courbe de l'espace décrite par cet arc paramétré, est l'ensemble 

$$
\left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; \exists t \in \mathbb {R} ^ {+} \quad \left(x _ {1}, x _ {2}, x _ {3}\right) = \mathbf {x} (t) \right\}.
$$

Par exemple, si un point de coordonnées $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3}$ est soumis à la seule gravité alors la force s'exerçant sur lui est 

$$
\mathbf {F} (x _ {1}, x _ {2}, x _ {3}) = \left( \begin{array}{c} 0 \\ 0 \\ - m g \end{array} \right).
$$

Les équations $\mathbf{v}(t) = \mathbf{x}'(t)$ et $m\mathbf{v}'(t) = \mathbf{F}(\mathbf{x}(t))$ forment un système différentiel $^{(27)}$ d'ordre 1 qui se réécrit, en posant $\mathbf{X} = (\mathbf{x}, \mathbf{v})$ , sous la forme $\mathbf{X}'(t) = f(\mathbf{X}(t))$ où $f$ est l'application $f: (\mathbf{x}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3 \mapsto (\mathbf{v}, \mathbf{F}(\mathbf{x}))$ . 

Dans de nombreuses situations physiques, la force F « dérive » d'un potentiel, c'est-à-dire qu'il existe une application V de $R^{3}$ dans R, différentiable, telle que 

$$
\forall (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \quad \mathbf {F} (\mathbf {x}) \cdot \mathbf {y} = - m d V _ {\mathbf {x}} (\mathbf {y}).
$$

L'énergie totale du « système » est alors introduite de la façon suivante : 

$$
E (\mathbf {x}, \mathbf {v}) = \frac {m}{2} \| \mathbf {v} \| ^ {2} + V (\mathbf {x}).
$$

Par exemple, la force de gravité dérive du potentiel $V:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto gx_{3}$ et l'énergie associée est $E((x_{1},x_{2},x_{3}),\mathbf{v})=\frac{1}{2}m\|\mathbf{v}\|^{2}+g x_{3}$ . 

L'introduction des applications différentiables, et en particulier de la proposition 10.6, permet d'établir le principe suivant. 

L'énergie totale d'un système soumis à une force dérivant d'un potentiel est conservée le long des trajectoires. 

Démonstration Considérons un système soumis à une force F qui dérive d'un potentiel V. Prouver que l'énergie totale est conservée le long des trajectoires revient à montrer que l'application composée $E \circ \mathbf{X} : t \in \mathbb{R} \mapsto E(\mathbf{X}(t)) \in \mathbb{R}$ est une application constante. Puisque l'application $E \circ X$ est une fonction réelle de la variable réelle qui est continue, il suffit de prouver que sa dérivée $^{(28)}$ est nulle. 

La formule de différentiation des applications composées (voir la proposition 10.6) indique que pour tout $t \in \mathbb{R}$ on a 

$$
\begin{array}{r l} & {(E \circ \mathbf {X}) ^ {\prime} (t) = \mathrm{d} E _ {\mathbf {X} (t)} (\mathbf {X} ^ {\prime} (t)) = \mathrm{d} E _ {\mathbf {X} (t)} (f (\mathbf {X} (t)))} \\ & {\qquad = \mathrm{d} E _ {(\mathbf {x} (t), \mathbf {v} (t))} (\mathbf {v} (t), \mathbf {F} (\mathbf {x} (t))).} \end{array}\tag{5}
$$

L'application $E: (\mathbf{x}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3 \mapsto \frac{m}{2} \| \mathbf{v} \|^2 + V(\mathbf{x}) \in \mathbb{R}$ étant la somme d'une forme quadratique et de l'application $(\mathbf{x}, \mathbf{v}) \mapsto V(\mathbf{x})$ , sa différentielle en $(\mathbf{x}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3$ vaut 

$$
\mathrm{d} E _ {(\mathbf {x}, \mathbf {v})}: (\mathbf {y}, \mathbf {w}) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \longmapsto m \mathbf {v} \cdot \mathbf {w} + m \mathrm{d} V _ {\mathbf {x}} (\mathbf {y}).
$$

Étant donné que la force $\mathbf{F}$ dérive du potentiel $V$ , on a $\mathrm{d}V_{\mathbf{x}}(\mathbf{y}) = -m\mathbf{F}(\mathbf{x}) \cdot \mathbf{y}$ et on déduit de la relation (5) que : 

$$
(E \circ {\bf X}) ^ {\prime} (t) = m {\bf v} (t) \cdot {\bf F} ({\bf x} (t)) - m {\bf F} ({\bf x} (t)) \cdot {\bf v} (t) = 0.
$$

L'application $E \circ X$ est donc à dérivée nulle, ce qui permet de conclure à la conservation de l'énergie le long des trajectoires. 

## Application à la mécanique des milieux continus

En mécanique des milieux continus, on appelle loi de comportement, une relation qui exprime la contrainte exercée sur une particule en fonction du mouvement passé et des changements d'état que la particule a subis. Les lois de comportement les plus simples se traduisent par une expression mathématique de la contrainte représentée par une matrice symétrique $S \in S_3(\mathbb{R})$ en fonction du taux de déformation $D \in S_3(\mathbb{R})$ . Elle est suggérée par des essais expérimentaux sur le milieu qu'on étudie. 

Pour un fluide polymère comme du blanc d'œuf ou du dentifrice, une loi de comportement parfois utilisée pour relier la contrainte S à la déformation D est 

$$
\mathrm{S} = \mu \operatorname{Tr} (\mathrm{D} ^ {2}) \mathrm{D} \quad \text { où } \mu \in \mathbb {R}.\tag{6}
$$

Pour calculer la différentielle de l'application $f: \mathbf{D} \in \mathcal{S}_{3}(\mathbb{R}) \mapsto \mathbf{S} \in \mathcal{S}_{3}(\mathbb{R})$ ainsi définie, on forme le taux d'accroissement, pour tout $\mathbf{H} \in \mathcal{S}_{3}(\mathbb{R})$ : 

$$
\begin{array}{l} f (\mathrm{D} + \mathrm{H}) = \mu \operatorname{Tr} ((\mathrm{D} + \mathrm{H}) ^ {2}) (\mathrm{D} + \mathrm{H}) \\ = f (\mathrm{D}) + \underbrace {\mu \operatorname{Tr} (\mathrm{D} ^ {2}) \mathrm{H} + 2 \mu \operatorname{Tr} (\mathrm{DH}) \mathrm{D}} _ {\text {linéaire en H}} + \underbrace {\mu \operatorname{Tr} (\mathrm{H} ^ {2}) (\mathrm{D} + \mathrm{H}) + 2 \mu \operatorname{Tr} (\mathrm{DH}) \mathrm{H}} _ {= \mathcal {O} _ {0} (\| \mathrm{H} \|)}. \end{array}
$$

On obtient : 

$$
\mathrm{d} f _ {\mathrm{D}}: \mathrm{H} \in \mathcal {S} _ {3} (\mathbb {R}) \longmapsto 2 \mu \operatorname{Tr} (\mathrm{DH}) \mathrm{D} + \mu \operatorname{Tr} (\mathrm{D} ^ {2}) \mathrm{H}.
$$

Si on soumet l'écoulement de fluide à un cisaillement (entre deux plaques parallèles distantes d'une longueur $L$ et dont la vitesse relative est $V$ ), le taux de déformation $D_{0}$ est donné par 

$$
\mathrm{D} _ {0} = \left( \begin{array}{c c c} {0} & {a} & {0} \\ {a} & {0} & {0} \\ {0} & {0} & {0} \end{array} \right) \quad \text { où } a = \frac {V}{L}.
$$

La relation (6) indique que la contrainte associée à un tel écoulement est 

$$
f (\mathrm{D} _ {0}) = 2 \mu a ^ {2} \mathrm{D} _ {0}.
$$

Supposons qu'on souhaite déterminer la contrainte S lorsque le fluide est soumis à un écoulement proche d'un cisaillement, c'est-à-dire à un écoulement dont le taux de déformation est de la forme $D = D_{0} + H$ avec $\mathrm{H} = (h_{i,j})_{(i,j) \in \{1,2,3\}^{2}}$ modélisant une petite déformation. D'après la définition 10.1, on a la relation 

$$
f (\mathrm{D} _ {0} + \mathrm{H}) = 2 \mu a ^ {2} \mathrm{D} _ {0} + 2 \mu \mathrm{Tr} (\mathrm{D} _ {0} \mathrm{H}) \mathrm{D} _ {0} + \mu \mathrm{Tr} (\mathrm{D} _ {0} ^ {2}) \mathrm{H} + \mathcal {O} _ {0} (\| \mathrm{H} \|).
$$

Comme $\mathrm{Tr}(\mathrm{D}_0\mathrm{H}) = 2ah_{2,1}$ et $\mathrm{Tr}(\mathrm{D}_0^2) = 2a^2$ , la perturbation (en première approximation) qu'entraîne la déformation H sur la contrainte est égale à 

$$
4 \mu a h _ {2, 1} D _ {0} + 2 \mu a ^ {2} H.
$$

## 10.2 Différentiabilité en dimension finie

Dans le chapitre 9, nous avons vu que pour des applications entre espaces vectoriels de dimension finie un certain nombre de notions prenaient une forme simplifiée par rapport au cadre général. C'est également le cas en ce qui concerne les résultats liés à la différentiabilité. Moyennant le choix d'une base, un espace vectoriel réel de dimension finie $n \in \mathbb{N}^*$ peut être identifié à l'espace vectoriel $\mathbb{R}^n$ . 

## 10.2.1 Dérivation selon un vecteur

DÉFINITION 10.5 (Dérivée directionnelle)
Soient f une application définie sur un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^p$ et $\mathbf{v} \in \mathbb{R}^n$ un vecteur non nul. On dit que l'application f est dérivable en $\mathbf{a} \in U$ selon le vecteur v (ou dans la direction du vecteur v) si $\lim_{t \to 0} \frac{f(\mathbf{a} + t\mathbf{v}) - f(\mathbf{a})}{t}$ existe.
Cette limite est notée $d_{\mathbf{v}} f_{\mathbf{a}}$ . 

## Remarques

1. L'existence de la dérivée directionnelle ne dépend pas du vecteur mais uniquement de sa direction. En effet, si $f$ est dérivable en $\mathbf{a}$ selon un vecteur $\mathbf{v} \in \mathbb{R}^n \setminus \{0\}$ alors $f$ est aussi dérivable en $\mathbf{a}$ selon tous les vecteurs de la forme $\lambda \mathbf{v}, \lambda \in \mathbb{R}^*$ puisque 

$$
\lim _ {t \to 0} \frac {f (\mathbf {a} + t \lambda \mathbf {v}) - f (\mathbf {a})}{t} = \lambda \lim _ {s \to 0} \frac {f (\mathbf {a} + s \mathbf {v}) - f (\mathbf {a})}{s}.
$$

Plus exactement cette égalité indique que si l'application $f$ est dérivable en $\mathbf{a} \in U$ selon le vecteur $\mathbf{v}$ alors 

$$
\forall \lambda \in \mathbb {R} ^ {*} \quad d _ {\lambda v} f _ {a} = \lambda d _ {v} f _ {a}.
$$

2. Lorsque $n = 1$ on a seulement deux directions correspondant aux valeurs $v = 1$ et $v = -1$ . Une application $f$ définie sur un intervalle ouvert $I$ de $\mathbb{R}$ , à valeurs dans $\mathbb{R}^p$ , est dérivable en $a \in I$ selon $v = 1$ si 

$$
\lim _ {t \to 0} \frac {f (a + t) - f (a)}{t} \quad \text { existe },
$$

et elle est dérivable en $a \in I$ selon $v = -1$ si 

$$
\lim _ {t \rightarrow 0} \frac {f (a - t) - f (a)}{t} = - \lim _ {s \rightarrow 0} \frac {f (a + s) - f (a)}{s} \quad \text { existe. }
$$

Autrement dit, dans le cas où n = 1, il y a équivalence entre « dérivable » et « dérivable selon un vecteur ». 

3. D'après le théorème 7.2, en dimension finie toutes les normes sont équivalentes et en conséquence l'existence d'une limite est indépendante de la norme choisie. Ainsi, en dimension finie, l'existence d'une dérivée directionnelle est elle aussi indépendante du choix de la norme. 

Exemple Considérons l'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}^{2}-2x_{1}x_{2}+|\sin(x_{2})|$ et le vecteur $\mathbf{v}_{1}=(2,1)$ . Pour déterminer si cette application est dérivable selon le vecteur $\mathbf{v}_{1}$ en $(0,0)$ , on forme pour $t\in\mathbb{R}^{*}$ le taux d'accroissement suivant: 

$$
{\frac {f (0 + 2 t , 0 + t) - f (0 , 0)}{t}} = {\frac {| \sin (t) |}{t}}.
$$

Puisque cette quantité n'a pas de limite lorsque t tend vers 0, l'application f n'est pas dérivable en (0,0) selon le vecteur $v_{1}$ . Par contre, f est dérivable selon le vecteur $v_{2} = (1,0)$ en (0,0) puisque le taux d'accroissement en (0,0) qui vaut 

$$
\frac {f (0 + t , 0) - f (0 , 0)}{t} = t
$$

admet pour limite 0 lorsque $t$ tend vers 0. L'application $f$ est dérivable en $(0,0)$ dans la direction $\mathbf{v}_2 = (1,0)$ et on a $d_{\mathbf{v}_2}f_{(0,0)} = 0$ . 

Exercice 10.3 

1 - Montrer que l'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto\sin(x_{1}+x_{2})\in\mathbb{R}$ est dérivable selon les deux vecteurs $\mathbf{v}_{1}=(-1,1)$ et $\mathbf{v}_{2}=(1,1)$ en tout $\mathbf{a}\in\mathbb{R}^{2}$ et calculer $\mathrm{d}_{\mathbf{v}_{1}}f_{\mathbf{a}}$ et $\mathrm{d}_{\mathbf{v}_{2}}f_{\mathbf{a}}$ . 

2 - Soient $g$ une application de $\mathbb{R}$ dans $\mathbb{R}$ dérivable sur $\mathbb{R}$ et $f$ l'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto g(x_1 + x_2)$ . Déterminer les dérivées de $f$ dans toutes les directions $\mathbf{v} \in \mathbb{R}_*^2$ et en tout $\mathbf{a} \in \mathbb{R}^2$ . 

THÉORÈME 10.1 Soit $f$ une application définie sur un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ . Si l'application $f$ est différentiable en $\mathbf{a} \in U$ alors elle admet en $\mathbf{a}$ une dérivée selon tout vecteur $\mathbf{v} \in \mathbb{R}^{n} \setminus \{\mathbf{0}\}$ et on a $\mathrm{d}_{\mathbf{v}} f_{\mathbf{a}} = \mathrm{d} f_{\mathbf{a}}(\mathbf{v})$ . 

Démonstration Puisque $f$ est différentiable en $\mathbf{a}$ , pour $\mathbf{x}$ dans un voisinage de $\mathbf{a}$ , on a 

$$
f (\mathbf {x}) = f (\mathbf {a}) + \mathrm{d} f _ {\mathbf {a}} (\mathbf {x} - \mathbf {a}) + \| \mathbf {x} - \mathbf {a} \| \varepsilon (\mathbf {x}) \quad \text { avec } \quad \lim _ {\mathbf {x} \to \mathbf {a}} \varepsilon (\mathbf {x}) = \mathbf {0},
$$

où $df_{a}$ désigne la différentielle de f en a. Considérons des éléments x de U de la forme $x = a + tv$ où t est un réel appartenant à un voisinage de 0. En notant $\widetilde{\varepsilon}$ la fonction $t \in R \mapsto \varepsilon(a + tv)$ la relation précédente devient 

$$
f (\mathbf {a} + t \mathbf {v}) = f (\mathbf {a}) + t \mathrm{d} f _ {\mathbf {a}} (\mathbf {v}) + | t | \| \mathbf {v} \| \widetilde {\varepsilon} (t) \quad \text { avec } \quad \lim _ {t \to 0} \widetilde {\varepsilon} (t) = 0.
$$

Lorsque $t \neq 0$ , elle se réécrit sous la forme 

$$
\frac {f (\mathbf {a} + t \mathbf {v}) - f (\mathbf {a})}{t} = \mathrm{d} f _ {\mathbf {a}} (\mathbf {v}) + \frac {| t |}{t} \| \mathbf {v} \| \widetilde {\varepsilon} (t).
$$

Comme $|t| / t$ est borné par 1 et que $\widetilde{\varepsilon}(t)$ tend vers 0 lorsque $t$ tend vers 0, on en déduit que le taux d'accroissement $(f(\mathbf{a} + tv) - f(\mathbf{a})) / t$ admet $\mathrm{d}f_{\mathbf{a}}(\mathbf{v})$ comme limite lorsque $t$ tend vers 0. Ceci montre que l'application $f$ est dérivable selon le vecteur $\mathbf{v}$ au point $\mathbf{a} \in U$ . 

Remarque On a vu dans les exemples donnés p. 611 et p. 618 que l'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto x_{1}^{2}+2(x_{1}+x_{2})+x_{2}^{2}$ est différentiable et que sa différentielle en $(a_{1},a_{2})\in\mathbb{R}^{2}$ est 

$$
\mathrm{d} f _ {(a _ {1}, a _ {2})}: (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \mapsto 2 a _ {1} h _ {1} + 2 h _ {1} + 2 h _ {2} + 2 a _ {2} h _ {2}.
$$

Le théorème 10.1 permet de retrouver l'expression de la différentielle en calculant les dérivées directionnelles de $f$ en $(a_{1}, a_{2}) \in \mathbb{R}^{2}$ dans la direction $(h_{1}, h_{2}) \in \mathbb{R}^{2}$ ; on a : 

$$
\begin{array}{c} \mathrm{d} _ {(h _ {1}, h _ {2})} f _ {(a _ {1}, a _ {2})} = \lim _ {t \to 0} \frac {f (a _ {1} + t h _ {1} , a _ {2} + t h _ {2}) - f (a _ {1} , a _ {2})}{t} \\ = 2 a _ {1} h _ {1} + 2 h _ {1} + 2 h _ {2} + 2 a _ {2} h _ {2}. \end{array}
$$

Attention toutefois au fait que le théorème 10.1 ne permet pas d'établir que l'application $f$ est différentiable en $(a_{1}, a_{2}) \in \mathbb{R}^{2}$ . Cela est une hypothèse du théorème. 

Le théorème 10.1 n'admet pas de réciproque : une application peut admettre des dérivées selon tous les vecteurs sans pour autant être différentiable (voir l'exemple suivant). 

Exemple Considérons l'application $f$ de $\mathbb{R}^2$ dans $\mathbb{R}$ définie par 

$$
f (x _ {1}, x _ {2}) = \left\{ \begin{array}{c l} \frac {x _ {1} x _ {2}}{x _ {1} ^ {2} + x _ {2}} & \text { lorsque } x _ {2} \neq - x _ {1} ^ {2}, \\ 0 & \text { sinon. } \end{array} \right.
$$

Cette application n'étant pas continue en 0 (on vérifie par exemple que l'on a $\lim_{x\to 0}f(x,x^3 -x^2) = -1\neq 0$ ), d'après la proposition 10.2, elle n'est pas différentiable en 0. Par contre, elle admet des dérivées directionnelles en 0 selon tous les vecteurs puisque si $\mathbf{v} = (\alpha ,\beta)$ désigne un vecteur non nul de $\mathbb{R}^2$ alors on a 

$$
{\frac {f (\mathbf {0} + t \mathbf {v}) - f (\mathbf {0})}{t}} = {\frac {f (t \alpha , t \beta)}{t}} = {\frac {\alpha \beta}{t \alpha^ {2} + \beta}}.
$$

Cette quantité admet toujours une limite quand $t$ tend vers 0 qui vaut 0 si $\beta = 0$ et $\alpha$ sinon. 

## 10.2.2 Dérivées partielles

Soit $f$ une application d'un ouvert $U$ de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ différentiable en $\mathbf{a} \in U$ ; la différentielle de $f$ en $\mathbf{a}$ est une application linéaire de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ ce qui implique que pour tous vecteurs $\mathbf{u}$ , $\mathbf{v}$ de $\mathbb{R}^{n}$ non nuls et pour tous réels $\lambda$ et $\mu$ tels que $\lambda \mathbf{u} + \mu \mathbf{v} \neq \mathbf{0}$ on a 

$$
\mathrm{d} _ {\lambda \mathbf {u} + \mu \mathbf {v}} f _ {\mathbf {a}} = \mathrm{d} f _ {\mathbf {a}} (\lambda \mathbf {u} + \mu \mathbf {v}) = \lambda \mathrm{d} f _ {\mathbf {a}} (\mathbf {u}) + \mu \mathrm{d} f _ {\mathbf {a}} (\mathbf {v}) = \lambda \mathrm{d} _ {\mathbf {u}} f _ {\mathbf {a}} + \mu \mathrm{d} _ {\mathbf {v}} f _ {\mathbf {a}}.
$$

On en déduit que si on connaît les dérivées directionnelles selon $k$ vecteurs non nuls alors on dispose de la dérivée directionnelle selon n'importe quel vecteur non nul engendré par ces $k$ vecteurs. En particulier, si on connaît les dérivées directionnelles selon les $n$ vecteurs d'une base $(\mathbf{e}_1,\ldots ,\mathbf{e}_n)$ de $\mathbb{R}^n$ alors on connaît la dérivée selon tous les vecteurs $\mathbf{v}$ non nuls de $\mathbb{R}^n$ : si on désigne par $v_{1},\ldots ,v_{n}$ les composantes de $\mathbf{v}$ dans la base $(\mathbf{e}_1,\ldots ,\mathbf{e}_n)$ alors on a, pour tout $\mathbf{a}\in U$ 

$$
\mathrm{d} _ {\mathbf {v}} f _ {\mathbf {a}} = \sum_ {i = 1} ^ {n} v _ {i} \mathrm{d} _ {\mathbf {e} _ {i}} f _ {\mathbf {a}}.\tag{7}
$$

Cette constatation nous amène à introduire la définition suivante. 

DÉFINITION 10.6 (Dérivées partielles)
Soient $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ une base de $\mathbb{R}^n$ , $U$ un ouvert de $\mathbb{R}^n$ et $f$ une application de $U$ dans $\mathbb{R}^p$ différentiable en $\mathbf{a} \in U$ . On appelle $i$ -ième dérivée partielle de $f$ en $\mathbf{a}$ et on note $\frac{\partial f}{\partial x_i}(\mathbf{a})$ ou $\partial_i f(\mathbf{a})$ , la dérivée de $f$ en $\mathbf{a}$ selon le vecteur de base $\mathbf{e}_i$ , i.e. 

$$
\frac {\partial f}{\partial x _ {i}} (\mathbf {a}) = \mathrm{d} _ {\mathbf {e} _ {i}} f _ {\mathbf {a}}.
$$

## Remarques

1. Le plus souvent $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ est la base canonique de $\mathbb{R}^n$ , mais on aura également recours ultérieurement à la base des coordonnées sphérique et cylindrique de $\mathbb{R}^3$ . 

2. Si l'application $f$ considérée dans la définition 10.6 est différentiable sur $U$ , on peut définir l'application $\partial_{i}f:\mathbf{a}\in U\mapsto\partial_{i}f(\mathbf{a})\in\mathbb{R}^{p}$ qui est appelée $i$ -ième dérivée partielle de $f$ . Cette application $\partial_{i}f$ est aussi notée $\frac{\partial f}{\partial x_{i}}$ . 

Example Soit $f$ l'application $(x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto (x_{1} \cos(x_{2}), x_{1} \sin(x_{2})) \in \mathbb{R}^{2}$ . 

Pour tout $(x_{1},x_{2})\in \mathbb{R}^{2}$ et pour tout $t\in \mathbb{R}^*$ on a 

$$
\frac {f (x _ {1} + t , x _ {2}) - f (x _ {1} , x _ {2})}{t} = (\cos (x _ {2}), \sin (x _ {2})).
$$

Ainsi, l'application $f$ admet une dérivée partielle selon le premier vecteur de la base canonique de $\mathbb{R}^{2}$ donnée par : 

$$
\forall (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \quad \frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = (\cos (x _ {2}), \sin (x _ {2})).
$$

Pour tout $(x_{1},x_{2})\in \mathbb{R}^{2}$ et pour tout $t\in \mathbb{R}^*$ on a 

$$
\frac {f (x _ {1} , x _ {2} + t) - f (x _ {1} , x _ {2})}{t} = \left(x _ {1} \frac {\cos (x _ {2} + t) - \cos (x _ {2})}{t}, x _ {1} \frac {\sin (x _ {2} + t) - \sin (x _ {2})}{t}\right).
$$

Or, on a 

$$
\begin{array}{l l}&\lim _ {t \rightarrow 0} \frac {\cos (x _ {2} + t) - \cos (x _ {2})}{t} = - \sin (x _ {2})\\\text { et }&\lim _ {t \rightarrow 0} \frac {\sin (x _ {2} + t) - \sin (x _ {2})}{t} = \cos (x _ {2})\end{array}
$$

ce qui permet d'affirmer que $f$ admet une dérivée partielle selon le second vecteur de la base canonique de $\mathbb{R}^{2}$ donnée par : 

$$
\forall (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = (- x _ {1} \sin (x _ {2}), x _ {1} \cos (x _ {2})).
$$

Exercice 10.4 Montrer que l'application $f$ définie sur $\mathbb{R}^3$ par 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto (x _ {1} \cos (x _ {2}) \sin (x _ {3}), x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {3})) \in \mathbb {R} ^ {3}
$$

admet des dérivées partielles selon les trois vecteurs de la base canonique de $\mathbb{R}^3$ et calculer les dérivées partielles $\partial_1f$ , $\partial_2f$ et $\partial_3f$ . 

## Lien entre dérivées partielles et fonctions partielles

La $i$ -ième dérivée partielle d'une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^n$ et à valeurs dans $\mathbb{R}^p$ , qui est différentiable sur $U$ , n'est rien d'autre que la dérivée de la $i$ -ième application partielle $^{(29)}$ de $f$ . D'après la définition 10.6, on a en effet pour tout $\mathbf{a} = (a_1, \ldots, a_n) \in U$ , 

$$
\begin{array}{r l} & {\frac {\partial f}{\partial x _ {i}} (\mathbf {a}) = \mathrm{d} _ {\mathbf {e} _ {i}} f _ {\mathbf {a}} = \lim _ {h \to 0} \frac {f (\mathbf {a} + h \mathbf {e} _ {i}) - f (\mathbf {a})}{h}} \\ & {\qquad = \lim _ {h \to 0} \frac {\varphi_ {\mathbf {a} , i} (a _ {i} + h) - \varphi_ {\mathbf {a} , i} (a _ {i})}{h} = \varphi^ {\prime} (a _ {i})} \end{array}
$$

où $\varphi_{\mathbf{a},i}: x_i \in \mathbb{R} \mapsto f(a_1, \ldots, a_{i-1}, x_i, a_{i+1}, \ldots, a_n)$ désigne la $i$ -ième application partielle de $f$ en $\mathbf{a}$ . 

On en déduit que pour calculer la $i$ -ième dérivée partielle de l'application $f$ en $\mathbf{a} = (a_1, \ldots, a_n) \in U$ , on peut procéder de la manière suivante : on fige toutes les variables $x_1, \ldots, x_{i-1}, x_{i+1}, \ldots, x_n$ et on calcule la dérivée de la quantité $f(x_1, \ldots, x_n)$ par rapport à la seule variable $x_i$ ; on évalue ensuite l'expression obtenue en $(a_1, \ldots, a_n)$ . 

Exemple Calculons les dérivées partielles en $(0,0,0)$ de l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto \left(x _ {1} + \operatorname{sh} (x _ {1} x _ {2} x _ {3}), x _ {2} \operatorname{ch} (x _ {1} + x _ {2} + x _ {3})\right) \in \mathbb {R} ^ {2}.
$$

En dérivant l'expression de $f(x_{1},x_{2},x_{3})$ par rapport à $x_{1}$ en considérant $x_{2}$ et $x_{3}$ fixés, on obtient 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = \left(1 + x _ {2} x _ {3} \operatorname{ch} (x _ {1} x _ {2} x _ {3}), x _ {2} \operatorname{sh} (x _ {1} + x _ {2} + x _ {3})\right)
$$

et en $(0,0,0)$ , on a $\partial_{1}f(0,0,0)=(1,0)$ . En dérivant l'expression de $f(x_{1},x_{2},x_{3})$ par rapport à $x_{2}$ en considérant $x_{1}$ et $x_{3}$ fixés, on obtient 

$$
\frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = \left(x _ {1} x _ {3} \operatorname{ch} (x _ {1} x _ {2} x _ {3}), \operatorname{ch} (x _ {1} + x _ {2} + x _ {3}) + x _ {2} \operatorname{sh} (x _ {1} + x _ {2} + x _ {3})\right)
$$

et en $(0,0,0)$ , on a $\partial_2 f(0,0,0) = (0,1)$ . Enfin, en dérivant l'expression de $f(x_1,x_2,x_3)$ par rapport à $x_3$ en considérant $x_1$ et $x_2$ fixés, on obtient 

$$
\frac {\partial f}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = \left(x _ {1} x _ {2} \operatorname{ch} (x _ {1} x _ {2} x _ {3}), x _ {2} \operatorname{sh} (x _ {1} + x _ {2} + x _ {3})\right)
$$

et en $(0,0,0)$ , on a $\partial_3 f(0,0,0) = (0,0)$ . 

Exercice 10.5 Calculer les deux dérivées partielles des applications : 

$$
1 - f: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}}. \quad 2 - f: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {4 x _ {1} ^ {2} x _ {2} ^ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.
$$

## Expression de la différentielle à l'aide des dérivées partielles

Le théorème 10.1 indique qu'une application différentiable admet des dérivées partielles selon tous les vecteurs de base et fournit l'expression des dérivées partielles à l'aide de la différentielle. La proposition suivante indique qu'à l'inverse, la différentielle en a d'une application différentiable en a peut être exprimée à l'aide des dérivées partielles en a. 

PROPOSITION 10.9 Soit f une application définie sur un ouvert U de $R^{n}$ à valeurs dans $R^{p}$ , différentiable en $a \in U$ . La différentielle de f en a est donnée par 

$$
\mathrm{d} f _ {\mathbf {a}}: \mathbf {h} \in \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} h _ {i} \frac {\partial f}{\partial x _ {i}} (\mathbf {a}),
$$

où les réels $h_{i}$ correspondent aux composantes de h dans la base où sont calculées les dérivées partielles. 

Nous avons introduit la notion de dérivées partielles dans le cas d'applications de $R^{n}$ dans $R^{p}$ . Moyennant le choix d'une base de l'espace de départ, la définition que nous avons donnée d'une dérivée partielle s'étend à une application d'un espace vectoriel de dimension finie E sur un espace vectoriel de dimension finie F. Nous allons illustrer cette remarque à l'aide d'un exemple. 

Exemple Considérons l'application $f$ qui à toute matrice de $\mathcal{M}_{2}(\mathbb{R})$ associe son polynôme caractéristique : 

$$
\begin{array}{c} f: \mathcal {M} _ {2} (\mathbb {R}) \longrightarrow \mathbb {R} _ {2} [ X ] \\ \mathrm{M} \longmapsto \det (\mathrm{M} - X \mathrm{I} _ {2}). \end{array}
$$

Pour $\mathrm{M} = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathcal{M}_2(\mathbb{R})$ on a $f(\mathrm{M}) = X^2 - (a + d)X + (ad - bc)$ . L'espace vectoriel $\mathcal{M}_2(\mathbb{R})$ est un espace vectoriel de dimension 4. Choissons pour base de cet espace la famille composée des matrices suivantes : 

$$
\mathrm{E} _ {1 1} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} _ {1 2} = \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} _ {2 1} = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) \quad \text {et} \quad \mathrm{E} _ {2 2} = \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right).
$$

Pour calculer les dérivées partielles de l'application $f$ en $\mathrm{I}_{2}$ selon cette base, il suffit de déterminer les limites des taux d'accroissement 

$$
\frac {f (\mathrm{I} _ {2} + t \mathrm{E} _ {i j}) - f (\mathrm{I} _ {2})}{t}
$$

lorsque t tend vers zéro. Ainsi, la dérivée partielle selon le premier vecteur de base est 

$$
\begin{array}{r l} \partial_ {1} f (\mathrm{I} _ {2}) & = \lim _ {t \to 0} \frac {f (\mathrm{I} _ {2} + t \mathrm{E} _ {1 1}) - f (\mathrm{I} _ {2})}{t} \\ & = \lim _ {t \to 0} \frac {(X ^ {2} - (2 + t) X + (1 + t)) - (X ^ {2} - 2 X + 1)}{t} = 1 - X. \end{array}
$$

De la même manière, on obtient pour les autres dérivées partielles (correspondant aux autres vecteurs de la base $E_{12}$ , $E_{21}$ puis $E_{22}$ ): $\partial_{2}f(I_{2}) = \partial_{3}f(I_{2}) = 0$ et $\partial_{4}f(I_{2}) = 1 - X$ . 

À l'aide de ces dérivées partielles, on peut $^{(30)}$ en utilisant la proposition 10.9 obtenir l'expression de la différentielle de l'application f en I $_{2}$ : pour toute matrice H ∈ M $_{2}$ (R) de composantes h $_{ij}$ ∈ R on a 

$$
\begin{array}{r l} & {\mathrm{d} f _ {\mathrm {I_ {2}}} (\mathrm{H}) = \partial_ {1} f (\mathrm {I_ {2}}) h _ {1 1} + \partial_ {2} f (\mathrm {I_ {2}}) h _ {1 2} + \partial_ {3} f (\mathrm {I_ {2}}) h _ {2 1} + \partial_ {4} f (\mathrm {I_ {2}}) h _ {2 2}} \\ & {\qquad = (1 - X) (h _ {1 1} + h _ {2 2}) = (1 - X) \mathrm{Tr} (\mathrm{H}).} \end{array}
$$

Exercice 10.6 L'espace vectoriel $\mathbb{R}_2[X]$ des polynômes de degré inférieur ou égal à 2 est un espace vectoriel de dimension 3 que l'on peut munir de la base $\mathcal{B} = \{1, 1 + X, 1 + X^2\}$ . Calculer selon cette base les trois dérivées partielles en $Q = 1 + X^2$ de l'application 

$$
\begin{array}{r l} & f: \mathbb {R} _ {2} [ X ] \longrightarrow \mathbb {R} _ {2} [ X ] \\ & a + b X \dot {+} c X ^ {2} \longmapsto \sin (a b) X - \cos (c) X ^ {2}. \end{array}
$$

L'intérêt des dérivées partielles est, comme on vient de le voir, de ramener le calcul de différentielles au calcul de dérivées de fonctions d'une seule variable réelle. Les dérivées partielles permettent aussi de caractériser les applications de classe $C^{1}$ comme l'indique le théorème suivant. 

THÉORÈME 10.2 Une application d'un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^p$ est de classe $\mathcal{C}^1$ sur U si et seulement si elle admet des dérivées partielles par rapport à tous les vecteurs d'une base de $\mathbb{R}^n$ qui sont continues sur U. 

Démonstration $\triangleright$ Supposons que l'application $f$ admette des dérivées partielles selon tous les vecteurs de la base canonique de $\mathbb{R}^{n}$ et que ces dérivées partielles soient continues sur $U$ . D'après la proposition 10.9, pour tout $\mathbf{a} \in U$ , l'application 

$$
\mathbf {h} \in \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} h _ {i} \partial_ {i} f (\mathbf {a})
$$

est la différentielle $df_{a}$ de l'application f en a. Afin de prouver que f est de classe $C^{1}$ , nous allons montrer que l'application $df: a \in U \mapsto df_{a}$ ainsi définie est une application continue sur U, autrement dit, nous allons montrer $^{(31)}$ que pour tout $a \in U$ on a 

$$
\lim _ {\mathbf {x} \rightarrow \mathbf {a}} \| | \mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}} | \| _ {\mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})} = 0,
$$

où 

$$
\| \mathrm{d}f_{\mathbf{a}} - \mathrm{d}f_{\mathbf{x}}\|_{\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p})} = \sup_{\substack{\mathbf{h}\in \mathfrak{X}^{n}\\ \mathbf{h}\neq 0}}\frac{\|(\mathrm{d}f_{\mathbf{a}} - \mathrm{d}f_{\mathbf{x}})(\mathbf{h})\|_{\infty,\mathbb{R}^{p}}}{\|h\|_{\infty,\mathbb{R}^{n}}}.
$$

Pour tous $(\mathbf{a},\mathbf{x})\in U^{2}$ et $\mathbf{h}\in \mathbb{R}^n$ avec $\mathbf{h}\neq \mathbf{0}$ , on a 

$$
\begin{array}{l} \| (\mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}}) (\mathbf {h}) \| _ {\infty , \mathbb {R} ^ {p}} = \left\| \sum_ {i = 1} ^ {n} h _ {i} \left(\partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x})\right) \right\| _ {\infty , \mathbb {R} ^ {p}} \\ \leqslant \sum_ {i = 1} ^ {n} | h _ {i} | \left\| \partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x}) \right\| _ {\infty , \mathbb {R} ^ {p}}. \end{array}
$$

Pour tout $i \in \{1, \ldots, n\}$ on a $|h_i| \leqslant \| h \|_{\infty, \mathbb{R}^n}$ de sorte que 

$$
\frac {\left\| \left(\mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}}\right) (\mathbf {h}) \right\| _ {\infty , \mathbb {R} ^ {p}}}{\left\| h \right\| _ {\infty , \mathbb {R} ^ {n}}} \leqslant \sum_ {i = 1} ^ {n} \left\| \partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x}) \right\| _ {\infty , \mathbb {R} ^ {p}}.
$$

Cette inégalité étant vraie pour tout vecteur $\mathbf{h} \in \mathbb{R}_{*}^{n}$ , on en déduit que 

$$
0 \leqslant \| \mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}} \| _ {\mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})} \leqslant \sum_ {i = 1} ^ {n} \left\| \partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x}) \right\| _ {\infty , \mathbb {R} ^ {p}}.\tag{8}
$$

Par hypothèse, les dérivées partielles étant continues sur $U$ , pour tout $\mathbf{a} \in U$ on a 

$$
\lim _ {\mathbf {x} \to \mathbf {a}} \partial_ {i} f (\mathbf {x}) = \partial_ {i} f (\mathbf {a})
$$

ce qui implique que tous les termes de la somme dans le membre de droite de l'inégalité (8) tendent vers 0 lorsque x tend vers a. Le théorème d'encadrement permet d'affirmer que $df_{x}$ tend vers $df_{a}$ lorsque x tend vers a ce qui prouve que l'application df est continue en a pour tout $a \in U$ . 

$\geq$ Réciproquement, supposons que l'application $f$ soit de classe $\mathcal{C}^1$ sur $U$ . L'application $f$ étant différentiable sur $U$ , les dérivées partielles selon tous les vecteurs de la base canonique $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $\mathbb{R}^n$ existent en tout $\mathbf{a} \in U$ . Il s'agit de montrer que ces dérivées partielles sont continues sur $U$ , c'est-à-dire que pour tout $\mathbf{a} \in U$ et pour tout $i \in \{1, \ldots, n\}$ on a 

$$
\lim _ {\mathbf {x} \rightarrow \mathbf {a}} \partial_ {i} f (\mathbf {x}) = \partial_ {i} f (\mathbf {a}).
$$

Soient $i \in \{1, \ldots, n\}$ et $(\mathbf{a}, \mathbf{x}) \in U^2$ ; par définition de la dérivée partielle selon le vecteur $\mathbf{e}_{i}$ , on a 

$$
\partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x}) = \mathrm{d} f _ {\mathbf {a}} (\mathbf {e} _ {i}) - \mathrm{d} f _ {\mathbf {x}} (\mathbf {e} _ {i}) = (\mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}}) (\mathbf {e} _ {i}).
$$

On en déduit que 

$$
0 \leqslant \left\| \partial_ {i} f (\mathbf {a}) - \partial_ {i} f (\mathbf {x}) \right\| _ {\infty , \mathbb {R} ^ {p}} \leqslant \left\| \left(\mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}}\right) \left(\mathbf {e} _ {i}\right) \right\| _ {\infty , \mathbb {R} ^ {p}} \leqslant \| | \mathrm{d} f _ {\mathbf {a}} - \mathrm{d} f _ {\mathbf {x}} \| | _ {\mathcal {L} \left(\mathbb {R} ^ {n}, \mathbb {R} ^ {p}\right)}.
$$

Comme l'application $\mathrm{d}f$ est continue, la limite de $\| \mathrm{d}f_{\mathbf{a}} - \mathrm{d}f_{\mathbf{x}}\|_{\mathcal{L}(\mathbb{R}^n,\mathbb{R}^p)}$ lorsque $\mathbf{x}$ tend vers $\mathbf{a}$ est nulle. Le théorème d'encadrement permet d'affirmer que $\partial_i f(\mathbf{x})$ tend vers $\partial_if(\mathbf{a})$ lorsque $\mathbf{x}$ tend vers $\mathbf{a}$ ce qui prouve que la $i$ -ième dérivée partielle de $f$ est une application continue en $\mathbf{a}$ . 

## 10.2.3 Matrice jacobienne

Il est commode, lorsque l'on est amené à manipuler les dérivées partielles d'une fonction $f$ de $\mathbb{R}^n$ dans $\mathbb{R}^p$ , d'introduire une matrice, appelée matrice jacobienne de $f$ , dont les éléments sont les dérivées partielles de $f$ en un point. 

DÉFINITION 10.7 Soit f une application d'un ouvert U de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ , différentiable en $\mathbf{a} \in U$ . La matrice jacobienne de $f$ en $\mathbf{a}$ est la matrice de $\mathcal{M}_{n,p}(\mathbb{R})$ définie par 

$$
\mathrm{J} _ {f} (\mathbf {a}) = \left( \begin{array}{c c c c} \frac {\partial f _ {1}}{\partial x _ {1}} (\mathbf {a}) & \frac {\partial f _ {1}}{\partial x _ {2}} (\mathbf {a}) & & \frac {\partial f _ {1}}{\partial x _ {n}} (\mathbf {a}) \\ \vdots & \vdots & & \vdots \\ \frac {\partial f _ {p}}{\partial x _ {1}} (\mathbf {a}) & \frac {\partial f _ {p}}{\partial x _ {2}} (\mathbf {a}) & & \frac {\partial f _ {p}}{\partial x _ {n}} (\mathbf {a}) \end{array} \right).
$$

Lorsque $n = p$ , on appelle jacobien de $f$ en a le déterminant de la matrice jacobienne de $f$ en a : $\mathcal{J}_f(\mathbf{a}) = \det(\mathrm{J}_f(\mathbf{a}))$ . 

Remarque On appelle encore matrice jacobienne d'une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ différentiable, la «matrice» dont les éléments sont des applications de $U$ dans $\mathbb{R}$ : 

$$
J _ {f} = \left( \begin{array}{c c c c} \frac {\partial f _ {1}}{\partial x _ {1}} & \frac {\partial f _ {1}}{\partial x _ {2}} & & \frac {\partial f _ {1}}{\partial x _ {n}} \\ \vdots & \vdots & & \vdots \\ \frac {\partial f _ {p}}{\partial x _ {1}} & \frac {\partial f _ {p}}{\partial x _ {2}} & & \frac {\partial f _ {p}}{\partial x _ {n}} \end{array} \right).
$$

On sera vigilant au fait que ce tableau n'est pas une matrice au sens défini en première année $^{(32)}$ car les éléments de ce tableau sont des applications de U dans R et l'ensemble des applications de U dans R n'est pas un corps. 

De même, lorsque n = p par abus de langage on appelle jacobien d'une application f, le « déterminant » de la « matrice » jacobienne de f. Le jacobien de f est ainsi une application de U dans R. 

Exemple L'application $^{(33)}f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto(x_{1}\cos(x_{2}),x_{1}\sin(x_{2}))\in\mathbb{R}^{2}$ est une application qui admet des dérivées partielles selon tous les vecteurs de la base canonique de $R^{2}$ (voir p. 630) et pour $(x_{1},x_{2})\in\mathbb{R}^{2}$ on a 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = (\cos (x _ {2}), \sin (x _ {2})) \quad \text { et } \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = (- x _ {1} \sin (x _ {2}), x _ {1} \cos (x _ {2})).
$$

La matrice jacobienne de $f$ en $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ vaut 

$$
\mathrm{J} _ {f} (x _ {1}, x _ {2}) = \left( \begin{array}{c c} \cos (x _ {2}) & - x _ {1} \sin (x _ {2}) \\ \sin (x _ {2}) & x _ {1} \cos (x _ {2}) \end{array} \right).
$$

et le jacobien de $f$ en $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ qui est le déterminant de cette matrice vaut $\mathcal{J}_{f}(x_{1}, x_{2}) = x_{1}$ . 

JACOBI, Carl-Gustav-Jakob (1804, Postdam - 1851, Berlin). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/d5f5054443ab2340cd25e7e66e4f614039dae625fdc2ba21b1b2d258e2a8c7bc.jpg)


On doit à Jacobi des découvertes majeures en théorie des nombres (il a calculé notamment le nombre de façon de décomposer un entier en somme de quatre carrés). En même temps qu'Abel, mais indépendamment, il a établi des résultats fondamentaux concernant les fonctions elliptiques. En mécanique, il a prolongé des travaux d'Euler concernant le problème des trois corps $^{(34)}$ . Il est surtout resté célèbre pour son étude systématique des déterminants, dans un mémoire intitulé De determinantibus functionalibus paru en 1841. 

Exercice 10.7 Déterminer la matrice jacobienne ainsi que le jacobien de l'application $^{(35)}$ 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto (x _ {1} \cos (x _ {2}) \sin (x _ {3}), x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {3})) \in \mathbb {R} ^ {3}.
$$

Considérons une fonction $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , différentiable en $\mathbf{a} \in \mathbb{R}^{n}$ et une fonction $g$ de $\mathbb{R}^{p}$ dans $\mathbb{R}^{q}$ , différentiable en $\mathbf{b} = f(\mathbf{a})$ . Les applications coordonnées $(g \circ f)_{i}, i \in \{1, \ldots, q\}$ , de la fonction $g \circ f$ sont des fonctions à valeurs dans $\mathbb{R}$ dont les dérivées partielles se calculent en utilisant les règles de calcul de la dérivée $^{(36)}$ de fonctions de $\mathbb{R}$ dans $\mathbb{R}$ . Pour tout couple $(i, j) \in \{1, \ldots, q\} \times \{1, \ldots, n\}$ , on a 

$$
\partial_ {j} (g \circ f) _ {i} (\mathbf {a}) = \sum_ {k = 1} ^ {p} \partial_ {k} g _ {i} (f (\mathbf {a})) \times \partial_ {j} f _ {k} (\mathbf {a}) = \sum_ {k = 1} ^ {p} \partial_ {k} g _ {i} (\mathbf {b}) \times \partial_ {j} f _ {k} (\mathbf {a}),\tag{9}
$$

où les fonctions $f_i, i \in \{1, \ldots, p\}$ et $g_j, j \in \{1, \ldots, q\}$ correspondent aux applications coordonnées de $f$ et $g$ respectivement. La relation (9) peut s'interpréter matriciellement en utilisant les matrices jacobiennes des applications $f, g$ et $f \circ g$ . 

PROPOSITION 10.10 Soient $f$ une application d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans un ouvert $V$ de $\mathbb{R}^{p}$ , et $g$ une application de $V$ dans $\mathbb{R}^{q}$ . Si l'application $f$ est différentiable en $\mathbf{a} \in U$ et si l'application $g$ est différentiable en $\mathbf{b} = f(\mathbf{a})$ alors l'application $g \circ f$ est différentiable en $\mathbf{a}$ et on a 

$$
\mathrm{J} _ {g \circ f} (\mathbf {a}) = \mathrm{J} _ {g} (\mathbf {b}) \times \mathrm{J} _ {f} (\mathbf {a}).\tag{10}
$$

Démonstration Notons $\varphi = g \circ f$ . Comme $f$ est différentiable en $\mathbf{a} \in U$ et que $g$ est différentiable en $\mathbf{b} = f(\mathbf{a})$ , d'après la proposition 10.6 l'application $\varphi$ est différentiable en $\mathbf{a}$ . 

Le produit C de la matrice $\mathbf{J}_g(\mathbf{b}) \in \mathcal{M}_{p,q}(\mathbb{R})$ par la matrice $\mathbf{J}_f(\mathbf{a}) \in \mathcal{M}_{n,p}(\mathbb{R})$ est une matrice appartenant à $\mathcal{M}_{n,q}(\mathbb{R})$ . Les coefficients de C sont 

$$
c _ {i j} = \sum_ {k = 1} ^ {p} \left(\mathrm{J} _ {g} (\mathbf {b})\right) _ {i k} \left(\mathrm{J} _ {f} (\mathbf {a})\right) _ {k j} = \sum_ {k = 1} ^ {p} \partial_ {k} g _ {i} (\mathbf {b}) \partial_ {j} f _ {k} (\mathbf {a}).
$$

D'après la relation (9), ce terme est égal à $\partial_j(g \circ f)_i(\mathbf{a})$ . On a donc pour tous $i \in \{1, \ldots, p\}$ et $j \in \{1, \ldots, q\}$ la relation $(\mathrm{J}_{g \circ f}(\mathbf{a}))_{ij} = \partial_i(g \circ f)_i(\mathbf{a})$ , ce qui permet de conclure que $\mathrm{J}_{g \circ f}(\mathbf{a}) = \mathrm{J}_g(\mathbf{b}) \times \mathrm{J}_f(\mathbf{a})$ . 

Exemple Soient $g$ une application de $\mathbb{R}^2$ dans $\mathbb{R}$ , différentiable sur $\mathbb{R}^2$ et $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto (x_1 \cos(x_2), x_1 \sin(x_2)) \in \mathbb{R}^2$ . Intéressons-nous au calcul des dérivées partielles de l'application composée $\varphi = g \circ f$ . Puisque les applications $g$ et $f$ sont toutes les deux différentiables $^{(37)}$ , d'après la proposition 10.6, la composée $\varphi = g \circ f$ est différentiable sur $\mathbb{R}^2$ . Nous allons donner deux méthodes permettant de calculer les dérivées partielles de l'application $\varphi$ , la première en utilisant la formule (9) et la seconde utilisant la proposition 10.10. Dans les deux cas, on notera $f_1$ et $f_2$ les deux fonctions coordonnées de l'application $f$ de sorte que 

$$
\varphi : (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto g (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) \in \mathbb {R}.
$$

En utilisant la formule (9), on a 

$$
\begin{array}{r l} \frac {\partial \varphi}{\partial x _ {1}} (x _ {1}, x _ {2}) & = \frac {\partial f _ {1}}{\partial x _ {1}} (x _ {1}, x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) \\ & \quad + \frac {\partial f _ {2}}{\partial x _ {1}} (x _ {1}, x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})), \end{array}
$$

et 

$$
\begin{array}{r l} & {\frac {\partial \varphi}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {\partial f _ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2}))} \\ & {\qquad + \frac {\partial f _ {2}}{\partial x _ {2}} (x _ {1}, x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})),} \end{array}
$$

Ayant calculé p. 630 les dérivées partielles des applications $f_{1}$ et $f_{2}$ , on obtient 

$$
\begin{array}{r l} & {\frac {\partial \varphi}{\partial x _ {1}} (x _ {1}, x _ {2}) = \cos (x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2}))} \\ & {\qquad + \sin (x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})),} \end{array}\tag{11}
$$

et 

$$
\begin{array}{r l} & {\frac {\partial \varphi}{\partial x _ {2}} (x _ {1}, x _ {2}) = - x _ {1} \sin (x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2}))} \\ & {\qquad + x _ {1} \cos (x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})).} \end{array}\tag{12}
$$

D'après la proposition 10.10, on peut également obtenir les dérivées partielles de $g \circ f$ en effectuant le produit matriciel entre la matrice jacobienne de $g$ en $f(x_1, x_2)$ et la matrice jacobienne de $f$ en $(x_1, x_2)$ (qui a été calculée à la p. 636). On a 

$$
\begin{array}{r l r} & & {\mathrm{J} _ {\varphi} (x _ {1}, x _ {2}) = \mathrm{J} _ {g} (f (x _ {1}, x _ {2})) \times \mathrm{J} _ {f} (x _ {1}, x _ {2})} \\ & & {= \left( \begin{array}{l l} \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) & \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) \end{array} \right)} \\ & & {\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \times \left( \begin{array}{l l} \cos (x _ {2}) & - x _ {1} \sin (x _ {2}) \\ \sin (x _ {2}) & x _ {1} \cos (x _ {2}) \end{array} \right)} \\ & & {=} \\ & & {\left( \begin{array}{l} \cos (x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) + \sin (x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) \\ - x _ {1} \sin (x _ {2}) \frac {\partial g}{\partial x _ {1}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) + x _ {1} \cos (x _ {2}) \frac {\partial g}{\partial x _ {2}} (f _ {1} (x _ {1}, x _ {2}), f _ {2} (x _ {1}, x _ {2})) \end{array} \right)} \end{array}
$$

et on retrouve les deux relations (11) et (12). 

On se rend compte sur cet exemple de l'ambiguïté de certaines notations lors de la manipulation des dérivées partielles. Ainsi $\frac{\partial g}{\partial x_1}(f_1(x_1, x_2), f_2(x_1, x_2))$ doit être compris comme la dérivée partielle de l'application $g$ selon le premier vecteur de la base canonique de $\mathbb{R}^2$ calculée au point $(f_1(x_1, x_2), f_2(x_1, x_2))$ et non comme la dérivée par rapport à $x_1$ de la quantité $g(f_1(x_1, x_2), f_2(x_1, x_2))$ . On peut pour cette raison préférer pour un calcul comme celui-ci noter $\partial_i g$ les dérivées partielles de $g$ plutôt que $\frac{\partial g}{\partial x_i}$ . 

Exercice 10.8 Soient $g$ une application de $\mathbb{R}^3$ dans $\mathbb{R}$ , différentiable sur $\mathbb{R}^3$ et $f$ l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto (x _ {1} \cos (x _ {2}) \sin (x _ {3}), x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {3})) \in \mathbb {R} ^ {3}.
$$

Calculer les dérivées partielles de l'application composée $\varphi = g \circ f$ en fonction des dérivées partielles de l'application $g$ . 

Remarque Dans le cas d'une application $\varphi: t \in I \mapsto g(f_1(t), \ldots, f_p(t))$ où $I$ est un intervalle fermé de $\mathbb{R}$ , $f_1, \ldots, f_p$ des applications de $I$ dans $\mathbb{R}$ dérivables sur $I$ et $g$ une application de $\mathbb{R}^p$ dans $\mathbb{R}$ différentiable sur $\mathbb{R}^p$ , la formule (9) s'écrit 

$$
\forall t \in I \quad \varphi^ {\prime} (t) = f _ {1} ^ {\prime} (t) \partial_ {1} g \left(f _ {1} (t), \dots , f _ {p} (t)\right) + \dots + f _ {p} ^ {\prime} (t) \partial_ {p} g \left(f _ {1} (t), \dots , f _ {p} (t)\right).
$$

Exemple Deux bateaux naviguent en ligne droite sur un plan d'eau (assimilé à un domaine du plan $\mathbb{R}^2$ ). La position $(a_1(t), a_2(t))$ du premier bateau à l'instant $t \in [0, 2]$ est donnée par 

$$
a _ {1} (t) = t + 1 \quad \text { et } \quad a _ {2} (t) = 1 - 2 t,
$$

tandis que la position $(b_{1}(t), b_{2}(t))$ du second bateau est donnée à l'instant $t \in [0, 2]$ par 

$$
b _ {1} (t) = 3 t + 1 \quad \text { et } \quad b _ {2} (t) = t - 3.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/fb9ed170391654999a32838292441c2a81c7c0068c75e414ff2c1c8147974a5b.jpg)



Fig. 1 Trajectoires de deux bateaux sur un plan d'eau.


À chaque instant $t$ , le carré de la distance entre les deux bateaux est donné par $\varphi(t) = g(a_1(t), a_2(t), b_1(t), b_2(t))$ où $g(x_1, x_2, y_1, y_2) = (y_1 - x_1)^2 + (y_2 - x_2)^2$ est le carré de la distance entre les points $(x_1, x_2)$ et $(y_1, y_2)$ . Afin de déterminer l'instant où les deux bateaux seront les plus proches, calculons le minimum de l'application $\varphi$ sur [0, 2]. Les applications $a_1, a_2, b_1, b_2$ et $g$ étant toutes différentiables sur leur ensemble de définition, il en est de même pour l'application $\varphi$ . Sa dérivée est donnée par 

$$
\begin{array}{l} \varphi^ {\prime} (t) = a _ {1} ^ {\prime} (t) \frac {\partial g}{\partial x _ {1}} (a _ {1} (t), a _ {2} (t), b _ {1} (t), b _ {2} (t)) + a _ {2} ^ {\prime} (t) \frac {\partial g}{\partial x _ {2}} (a _ {1} (t), a _ {2} (t), b _ {1} (t), b _ {2} (t)) \\ \qquad + b _ {1} ^ {\prime} (t) \frac {\partial g}{\partial x _ {3}} (a _ {1} (t), a _ {2} (t), b _ {1} (t), b _ {2} (t)) + b _ {2} ^ {\prime} (t) \frac {\partial g}{\partial x _ {4}} (a _ {1} (t), a _ {2} (t), b _ {1} (t), b _ {2} (t)) \\ \qquad = 1 1 t - 1 2. \end{array}
$$

L'application $\varphi'$ s'annule pour $t_0 = 12/11$ . Au temps $t_0 = 12/11$ , l'application $\varphi$ atteint un minimum $\text{car}^{(38)}$ on a aussi $\varphi''(12/11) = 11 > 0$ . Les deux bateaux sont donc les plus proches l'un de l'autre au temps $t_0 = 12/11$ , la distance entre les deux bateaux valant alors $\sqrt{\varphi(12/11)} = 8\sqrt{10}/11$ . Si les deux bateaux sont assimilés à des disques de rayon 1, vont-ils entrer en collision? (39) 

## 10.2.4 Cas des applications à valeurs dans $\mathbb{R}$

Lors du calcul de la différentielle d'une application de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , on se rend compte que l'espace de départ $\mathbb{R}^{n}$ et l'espace d'arrivée $\mathbb{R}^{p}$ ont des rôles différents : pour calculer la différentielle d'une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ , on est amené à reproduire le même processus calculatoire pour chaque application coordonnée $f_{1},\ldots,f_{p}$ qui sont des applications à valeurs dans $\mathbb{R}$ . 

Considérons une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ , différentiable en $\mathbf{a} \in U$ . Pour tout $\mathbf{h} = (h_{1}, \ldots, h_{n}) \in \mathbb{R}^{n}$ on a 

$$
\mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) = \sum_ {j = 1} ^ {n} h _ {j} \frac {\partial f}{\partial x _ {j}} (\mathbf {a}).
$$

La matrice jacobienne en a est réduite à une matrice à 1 ligne et n colonnes; la relation précédente peut aussi s'écrire 

$$
\boxed {\mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) = \mathrm{J} _ {f} (\mathbf {a}) ^ {t} \mathbf {h}.}\tag{13}
$$

Exemple Considérons l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text {si} (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text {si} (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

et déterminons sa dérivée partielle première. Au voisinage de tout point $(x_{1}, x_{2})$ autre que l'origine la dérivée partielle de f par rapport à $x_{1}$ vaut : 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} + \frac {4 x _ {1} ^ {2} x _ {2} ^ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.
$$

Pour calculer cette dérivée partielle première en $(0,0)$ , utilisons la définition 10.5 et évaluons la limite du taux d'accroissement de $f$ en $(0,0)$ dans la direction $\mathbf{e}_1$ ; on a 

$$
{\frac {f (t , 0) - f (0 , 0)}{t}} = {\frac {0 - 0}{t}} = 0.
$$

Ainsi, l'application $f$ admet une dérivée partielle selon le premier vecteur de la base canonique de $\mathbb{R}^2$ donnée par 

$$
\frac {\partial f}{\partial x _ {1}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} + \frac {4 x _ {1} ^ {2} x _ {2} ^ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} & \text {si} (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text {si} (x _ {1}, x _ {2}) = (0, 0) \end{array} . \right.
$$

Un calcul analogue permet de déterminer la seconde dérivée partielle de $f$ . On a 

$$
\frac {\partial f}{\partial x _ {2}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} - \frac {4 x _ {1} ^ {3} x _ {2} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} . \right.
$$

On en déduit que les matrices jaciennes de $f$ en (1, 1) et en (0, 0) sont respectivement 

$$
\mathrm{J} _ {f} (1, 1) = \left( \begin{array}{c c} 1 & - 1 \end{array} \right) \quad \text { et } \quad \mathrm{J} _ {f} (0, 0) = \left( \begin{array}{c c} 0 \cdot & 0 \end{array} \right).
$$

En utilisant la formule (13), on obtient l'expression de la différentielle de $f$ aux deux points $(1,1)$ et $(0,0)$ ; pour $\mathbf{h} = (h_1,h_2)\in \mathbb{R}^2$ on a 

$$
\begin{array}{l} \mathrm{d} f _ {(1, 1)} (h _ {1}, h _ {2}) = \left( \begin{array}{c c} 1 & - 1 \end{array} \right) \binom {h _ {1}} {h _ {2}} = h _ {1} - h _ {2} \\ \mathrm{d} f _ {(0, 0)} (h _ {1}, h _ {2}) = \left( \begin{array}{c c} 0 & 0 \end{array} \right) \binom {h _ {1}} {h _ {2}} = 0. \end{array}
$$

et 

On notera l'approche utilisée dans l'exemple précédent pour calculer les dérivées partielles de $f$ qui est une application définie par un prolongement par continuité. Pour les points où $f$ est définie par une expression littérale, ici $\mathbb{R}_*^2$ , on a recours à la méthode présentée p. 632. Pour le point correspondant au prolongement par continuité, ici (0,0), on a recours à la définition 10.5. 

## Comment établir la différentiabilité d'une application de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ ?

Nous avons pu constater qu'établir qu'une application était différentiable en ayant recours à la définition 10.1 n'était pas toujours aisé. Tout comme pour étudier la dérivabilité des fonctions de R dans R, on peut « décomposer » la fonction de $R^{n}$ dans R en sommes, produits, quotients ou composées d'applications dont il est plus aisé d'établir la différentiabilité et utiliser les propriétés algébriques présentées à la section 10.1.2. Pour établir la différentiabilité de cette manière, on a souvent recours au fait que les projections canoniques $(x_{1},\ldots,x_{n})\in\mathbb{R}^{n}\mapsto x_{i}\in\mathbb{R}$ sont des applications différentiables sur $R^{n}$ . Une approche analogue peut être mise en œuvre pour montrer qu'une application est de classe $C^{1}$ . Nous allons illustrer cette façon de procéder sur un exemple. 

Exemple Montrons que l'application $f$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ définie par 

$$
f (x _ {1}, x _ {2}) = \left\{ \begin{array}{c l} x _ {2} ^ {2} \sin \left(\frac {x _ {1}}{x _ {2}}\right) & \text {si} x _ {2} \neq 0 \\ 0 & \text {si} x _ {2} = 0 \end{array} \right.
$$

est différentiable sur $\mathbb{R}^2$ mais n'est pas de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$ . 

L'application $f$ est de classe $\mathcal{C}^1$ sur l'ouvert $U = \{(x_1, x_2) \in \mathbb{R}^2; x_2 \neq 0\}$ car en restriction à $U$ , $f$ est le produit de l'application $(x_1, x_2) \in U \mapsto x_2^2$ qui est de classe $\mathcal{C}^1$ sur $U$ et de l'application $(x_1, x_2) \in U \mapsto \sin(x_1/x_2)$ qui est de classe $\mathcal{C}^1$ sur $U$ en tant que composée de l'application $(x_1, x_2) \in U \mapsto x_1/x_2$ de classe $\mathcal{C}^1$ sur $U$ (le dénominateur ne s'annulant pas sur $U$ ) et de la fonction sinus qui est de classe $\mathcal{C}^1$ sur $\mathbb{R}$ . Nous allons prouver successivement que : 

1. L'application $f$ est continue sur $\mathbb{R}^2$ , 

2. L'application $f$ est différentiable sur $\mathbb{R}^2$ , 

3. L'application $f$ n'est pas de classe $\mathcal{C}^{1}$ sur $\mathbb{R}^{2}$ . 

Comme $f$ est de classe $\mathcal{C}^{1}$ sur $U$ , il s'agit d'étudier la continuité, la différentiabilité et la continuité des dérivées partielles sur $V = \{(x_{1},0); x_{1} \in \mathbb{R}\}$ . 

1. Commençons par montrer la continuité de $f$ sur $V$ , c'est-à-dire, étudions la continuité de $f$ en tous les points de la forme $(a_1,0)$ . Pour tout $t \in \mathbb{R}$ on a $|\sin t| \leqslant |t|$ et par conséquent pour $x_1 \in \mathbb{R}$ et $x_2 \in \mathbb{R}^*$ on a $|f(x_1,x_2)| \leqslant |x_1x_2|$ . On en déduit que $\lim_{(x_1,x_2)\to (a_1,0)}f(x_1,x_2) = 0$ . Comme $f(a_1,0) = 0$ , l'application $f$ est continue en tout point de la forme $(a_1,0)$ , $a_1 \in \mathbb{R}$ . 

2. Montrons que l'application $f$ admet des dérivées partielles en $(a_1,0)$ . Pour calculer la première dérivée partielle, on forme le taux d'accroissement de $f$ en $(a_1,0)$ dans la direction $\mathbf{e}_1$ : 

$$
\frac {f (a _ {1} + t , 0) - f (a _ {1} , 0)}{t} = 0 \quad \text { pour } t \in \mathbb {R} ^ {*}.
$$

Celui-ci étant constant, sa limite lorsque t tend vers 0 existe (et vaut 0). De même, pour calculer la seconde dérivée partielle, on forme le taux d'accroissement de f en $(a_{1},0)$ dans la direction $e_{2}$ : 

$$
\frac {f (a _ {1} , t) - f (a _ {1} , 0)}{t} = t \sin \left(\frac {a _ {1}}{t}\right) \quad \text { pour } t \in \mathbb {R} ^ {*}.
$$

Comme la fonction sinus est bornée, ce taux d'accroissement admet 0 pour limite lorsque t tend vers 0. On en déduit que les deux dérivées partielles de f existent en tout point de la forme $(a_{1},0)$ et qu'elles valent 0. 

Montrons maintenant que l'application $f$ est différentiable en $(a_1,0)$ . D'après la proposition 10.9, si $f$ est différentiable en $(a_1,0)$ alors sa différentielle en $(a_1,0)$ est donnée par 

$$
\mathrm{d} f _ {(a _ {1}, 0)}: \mathbf {h} \in \mathbb {R} ^ {2} \longmapsto \sum_ {i = 1} ^ {2} \frac {\partial f}{\partial x _ {i}} (a _ {1}, 0) h _ {i}
$$

et coïncide avec l'application nulle. Comme pour tout $(h_1, h_2) \in \mathbb{R}^2$ on a 

$$
\begin{array}{r l} & f (a _ {1} + h _ {1}, h _ {2}) - f (a _ {1}, 0) = h _ {2} ^ {2} \sin \left(\frac {a _ {1} + h _ {1}}{h _ {2}}\right) \\ & \qquad = \mathrm{d} f _ {(a _ {1}, 0)} (h _ {1}, h _ {2}) + \sqrt {h _ {1} ^ {2} + h _ {2} ^ {2}} \varepsilon (h _ {1}, h _ {2}) \end{array}
$$

avec 

$$
\varepsilon : (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \longmapsto \frac {h _ {2} ^ {2}}{\sqrt {h _ {1} ^ {2} + h _ {2} ^ {2}}} \sin \left(\frac {a _ {1} + h _ {1}}{h _ {2}}\right),
$$

et que la fonction $\varepsilon$ vérifie pour tout $(h_1, h_2) \in \mathbb{R}^2$ 

$$
\left| \varepsilon (h _ {1}, h _ {2}) \right| \leqslant \frac {h _ {2} ^ {2}}{\sqrt {h _ {1} ^ {2} + h _ {2} ^ {2}}} \leqslant \frac {h _ {1} ^ {2} + h _ {2} ^ {2}}{\sqrt {h _ {1} ^ {2} + h _ {2} ^ {2}}} \leqslant \sqrt {h _ {1} ^ {2} + h _ {2} ^ {2}} = \| (h _ {1}, h _ {2}) \| _ {2},
$$

on en déduit que $\lim_{(h_1, h_2) \to (0, 0)} \varepsilon(h_1, h_2) = 0$ et on peut conclure que $f$ est différentiable en $(a_1, 0)$ , de différentielle nulle. 

On en conclut que $f$ est différentiable sur $\mathbb{R}^{2}$ . 

3. Intéressons-nous à la continuité de la seconde dérivée partielle de f qui est donnée par : 

$$
\frac {\partial f}{\partial x _ {2}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} 2 x _ {2} \sin \left(\frac {x _ {1}}{x _ {2}}\right) - x _ {1} \cos \left(\frac {x _ {1}}{x _ {2}}\right) & \text {si} x _ {2} \neq 0 \\ 0 & \text {si} x _ {2} = 0 \end{array} \right.
$$

Cette application n'est pas continue en un point de la forme $(a_{1},0)$ avec $a_{1}\neq0$ puisque la limite de $\frac{\partial f}{\partial x_{2}}(a_{1},x_{2})$ lorsque $x_{2}$ tend vers 0 n'existe pas (le terme $2x_{2}\sin(a_{1}/x_{2})$ tend vers 0 lorsque $x_{2}$ tend vers 0 mais le terme $a_{1}\cos(a_{1}/x_{2})$ n'a pas de limite). Puisque $^{(40)}$ la dérivée seconde de f n'est pas continue sur $R^{2}$ , l'application f n'est pas de classe $C^{1}$ sur $R^{2}$ . 

Exercice 10.9 Soit $f$ l'application de $\mathbb{R}^3$ dans $\mathbb{R}$ définie par 

$$
f (x _ {1}, x _ {2}, x _ {3}) = \left\{ \begin{array}{c l} \frac {x _ {1} x _ {2}}{x _ {3} ^ {2}} & \text {si} x _ {3} \neq 0, \\ 0 & \text {si} x _ {3} = 0. \end{array} \right.
$$

1 - Calculer les trois dérivées partielles de $f$ au point (1, 1, 1). 

2 - Montrer que $f$ est différentiable en ce point et calculer sa différentielle. 

3 - L'application $f$ est-elle différentiable en $(0, 0, 0)$ ? 

## 10.3 Applications de classe $\mathcal{C}^q$

## 10.3.1 Notion de dérivées d'ordre supérieur

Soit $f$ une application définie $^{(41)}$ sur un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ . Si $f$ est une application différentiable sur $U$ alors sa différentielle $df$ est une application définie sur $U$ et à valeurs dans l'espace vectoriel $\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p})$ des applications linéaires de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ . On peut étudier la différentielle de $df$ en un point $\mathbf{a}\in U$ qui si elle existe est notée $\mathrm{d}^{2}f_{\mathbf{a}}$ . Par définition $\mathrm{d}^{2}f_{\mathbf{a}}$ est une application linéaire continue de $\mathbb{R}^{n}$ dans $\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p})$ , c'est-à-dire que l'on a $\mathrm{d}^{2}f_{\mathbf{a}}\in \mathcal{L}(\mathbb{R}^{n},\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p}))$ . 

## Quelques cas particuliers

$\triangleright$ Soit $f$ une application linéaire de $\mathbb{R}^n$ dans $\mathbb{R}^p$ . On sait que $^{(42)}$ toute application linéaire est différentiable et que pour tout $\mathbf{a} \in \mathbb{R}^n$ on a $\mathrm{d}f_{\mathbf{a}} = f$ . Ainsi, l'application $\mathrm{d}f$ est une application constante de $\mathbb{R}^n$ dans $\mathcal{L}(\mathbb{R}^n, \mathbb{R}^p)$ . Or $^{(43)}$ la différentielle d'une application constante est l'application nulle, par conséquent pour tout $\mathbf{a} \in \mathbb{R}^n$ on a $\mathrm{d}^2 f_{\mathbf{a}} = 0$ . 

$\triangleright$ Soit $f$ une application définie sur un intervalle ouvert $I$ de $\mathbb{R}$ à valeurs dans $\mathbb{R}$ deux fois dérivable sur $I$ (au sens usuel des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ ). Cette application $f$ est différentiable $^{(44)}$ en tout point $a \in I$ et on a 

$$
\mathrm{d} f _ {a}: h \in \mathbb {R} \longmapsto f ^ {\prime} (a) h \in \mathbb {R}.
$$

La différentielle de $f$ est l'application 

$$
\mathrm{d} f: a \in I \longmapsto (h \mapsto f ^ {\prime} (a) h) \in \mathcal {L} (\mathbb {R}, \mathbb {R}).
$$

Calculons la différentielle en $a \in I$ de l'application $\mathrm{d}f$ . Pour $(h, k) \in \mathbb{R}^2$ , on a $\mathrm{d}f_{a+k}(h) = f'(a+k)h$ . Puisque l'application $f$ est une application de $I$ dans $\mathbb{R}$ deux fois dérivable sur $I$ , la formule de Taylor-Young (45) s'écrit 

$$
f ^ {\prime} (a + k) = f ^ {\prime} (a) + f ^ {\prime \prime} (a) k + \mathcal {O} _ {0} (k ^ {2})
$$

de sorte que 

$$
\mathrm{d} f _ {a + k} (h) = f ^ {\prime} (a) h + f ^ {\prime \prime} (a) k h + \mathcal {O} _ {0} (k ^ {2}) h = \mathrm{d} f _ {a} (h) + f ^ {\prime \prime} (a) k h + \mathcal {O} _ {0} (k ^ {2}) h.
$$

Ainsi, pour tout $k \in \mathbb{R}$ on a $\mathrm{d}f_{a+k} = \mathrm{d}f_a + L(k) + \mathcal{O}_0(k^2)$ où l'application $L$ définie par $L: k \in \mathbb{R} \mapsto (h \mapsto f''(a)kh) \in \mathcal{L}(\mathbb{R}, \mathbb{R})$ est une application linéaire. Ceci montre que l'application $\mathrm{d}f$ est différentiable en $a \in I$ et que 

$$
\mathrm{d} ^ {2} f _ {a}: k \in \mathbb {R} \mapsto (h \mapsto f ^ {\prime \prime} (a) k h) \in \mathcal {L} (\mathbb {R}, \mathbb {R}).
$$

## Cadre général

L'ensemble $\mathcal{L}(\mathbb{R}^{n},\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p}))$ auquel appartiennent les applications $\mathrm{d}^2 f_{\mathbf{a}}$ peut s'identifier à l'ensemble des applications bilinéaires $^{(46)}$ de $\mathbb{R}^{n}\times\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , noté $\mathcal{L}_{2}(\mathbb{R}^{n},\mathbb{R}^{p})$ . Considérons une application bilinéaire $\varphi\in\mathcal{L}_{2}(\mathbb{R}^{n},\mathbb{R}^{p})$ ; pour tout $\mathbf{x}\in\mathbb{R}^{n}$ fixé, l'application $\mathbf{y}\in\mathbb{R}^{n}\mapsto\varphi(\mathbf{x},\mathbf{y})\in\mathbb{R}^{p}$ est une application linéaire appartenant à l'espace vectoriel $\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p})$ et par conséquent l'application 

$$
\mathbf {x} \in \mathbb {R} ^ {n} \longmapsto (\mathbf {y} \mapsto \varphi (\mathbf {x}, \mathbf {y})) \in \mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})
$$

est une application linéaire appartenant à l'espace vectoriel $\mathcal{L}(\mathbb{R}^{n},\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p}))$ . On peut montrer que l'application 

$$
\begin{array}{r l} \Phi : \mathcal {L} _ {2} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p}) & \longrightarrow \mathcal {L} (\mathbb {R} ^ {n}, \mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})) \\ \varphi & \longmapsto \big (\mathbf {x} \mapsto \varphi (\mathbf {x},.) \big) \end{array}
$$

est un isomorphisme d'espace vectoriel. Il permet d'identifier les deux espaces vectoriels. Ainsi, en général l'application $d^{2}f_{a}$ sera identifié à une application bilinéaire de $R^{n} \times R^{n}$ dans $R^{p}$ . 

Considérons à nouveau le cas d'une application $f$ définie sur un intervalle ouvert $I$ de $\mathbb{R}$ et à valeurs dans $\mathbb{R}$ , deux fois dérivable sur $I$ (au sens usuel des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ ). Pour $a \in I$ fixé, notons $\varphi$ l'application bilinéaire de $\mathbb{R} \times \mathbb{R}$ dans $\mathbb{R}$ définie par 

$$
\varphi : (h, k) \in \mathbb {R} \times \mathbb {R} \longmapsto f ^ {\prime \prime} (a) h k.
$$

Cette application bilinéaire peut être identifiée, en utilisant l'isomorphisme $\Phi$ , à l'application 

$$
\Phi (\varphi): k \in \mathbb {R} \mapsto (h \mapsto f ^ {\prime \prime} (a) k h) \in \mathcal {L} (\mathbb {R}, \mathbb {R}).
$$

Autrement dit, on a $\Phi(\varphi) = \mathrm{d}^2 f_a$ et la différentielle seconde de $f$ en $a \in I$ pourra être identifiée à la forme bilinéaire $\mathrm{d}^2 f_a : (h, k) \in \mathbb{R}^2 \mapsto f''(a) kh \in \mathbb{R}$ . 

On peut itérer le procédé et définir la différentielle d'ordre $q \in N^{*}$ d'une application f en $a \in U$ que l'on note $d^{q}f_{a}$ . Cette application est isomorphe à une application de $\mathcal{L}_{q}(\mathbb{R}^{n}, \mathbb{R}^{p})$ , l'espace vectoriel des applications q-linéaires de $(\mathbb{R}^{n})^{q}$ dans $R^{p}$ , c'est-à-dire linéaire en chacune des q variables. Lorsque la différentielle d'ordre q d'une application f existe, on dit que f est q fois différentiable. 

On introduit par ailleurs, la définition suivante. 

<table><tr><td>DÉFINITION 10.8 Soient f une application d’un ouvert U de <eq>\mathbb{R}^n</eq> à valeurs dans <eq>\mathbb{R}^p</eq> et q un entier naturel non nul.</td></tr><tr><td>✗ On dit que f est de classe <eq>\mathcal{C}^q</eq> si f est q fois différentiable et si <eq>\mathrm{d}^q f</eq> est continue.</td></tr><tr><td>✗ On dit que f est de classe <eq>\mathcal{C}^\infty</eq> si elle est de classe <eq>\mathcal{C}^r</eq> pour tout r ∈ <eq>\mathbb{N}^*</eq>.</td></tr></table>

## 10.3.2 Dérivations partielles d'ordre supérieur

Soit $f$ une application d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ , différentiable sur $U$ ; elle admet des dérivées partielles sur $U$ et dans le cas où ces dérivées partielles sont elles-mêmes des applications différentiables, on peut calculer leurs dérivées partielles. On définit ainsi ce que l'on appelle les dérivées partielles secondes. 

Exemple Considérons l'application de $\mathbb{R}^2$ dans $\mathbb{R}$ définie par 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text {si} (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text {si} (x _ {1}, x _ {2}) = (0, 0) \end{array} . \right.
$$

Nous avons établi p. 641 que cette application est différentiable sur $\mathbb{R}^2$ et que sa première dérivée partielle d'ordre 1 est 

$$
\frac {\partial f}{\partial x _ {1}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} + \frac {4 x _ {1} ^ {2} x _ {2} ^ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

Pour calculer la seconde dérivée partielle d'ordre 1 de l'application $\frac{\partial f}{\partial x_1}$ en $(0,0)$ , on évalue la limite du taux d'accroissement de $\frac{\partial f}{\partial x_1}$ en $(0,0)$ dans la direction du vecteur $\mathbf{e}_2$ ; on a 

$$
\lim _ {t \rightarrow 0} \frac {\frac {\partial f}{\partial x _ {1}} (0 , t) - \frac {\partial f}{\partial x _ {1}} (0 , 0)}{t} = \lim _ {t \rightarrow 0} \frac {- t - 0}{t} = - 1.
$$

On en déduit que la seconde dérivée partielle de $\frac{\partial f}{\partial x_1}$ en $(0,0)$ existe et vaut 

$$
\frac {\partial \frac {\partial f}{\partial x _ {1}}}{\partial x _ {2}} (0, 0) = - 1.
$$

Cette dérivée partielle est notée $\frac{\partial^2 f}{\partial x_2 \partial x_1}(0, 0)$ ou $\partial_{21}^2 f(0, 0)$ . 

Pour calculer la seconde dérivée partielle d'ordre 1 de l'application $\frac{\partial f}{\partial x_1}$ en $(x_1, x_2) \neq (0, 0)$ , on peut avoir recours à la méthode présentée p. 632. On dérive par rapport à la variable $x_2$ , la variable $x_1$ étant fixée, la quantité 

$$
x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} + \frac {4 x _ {1} ^ {2} x _ {2} ^ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.
$$

On obtient $^{(47)}$ 

$$
\frac {\partial^ {2} f}{\partial x _ {2} \partial x _ {1}} (x _ {1}, x _ {2}) = \frac {\partial \frac {\partial f}{\partial x _ {1}}}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {x _ {1} ^ {6} + 9   x _ {1} ^ {4} x _ {2} ^ {2} - 9   x _ {1} ^ {2} x _ {2} ^ {4} - x _ {2} ^ {6}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {3}}.
$$

Plus généralement, pour $(i,j)\in\{1,\ldots,n\}^{2}$ , la $i$ -ième dérivée partielle de l'application $\frac{\partial f}{\partial x_{j}}$ au point $\mathbf{a}\in U$ est notée $\frac{\partial^{2}f}{\partial x_{i}\partial x_{j}}(\mathbf{a})$ ou encore $\partial_{ij}^{2}f(\mathbf{a})$ . Lorsque $i=j$ , cette dérivée partielle est notée $\frac{\partial^{2}f}{\partial x_{i}^{2}}(\mathbf{a})$ ou $\partial_{ii}^{2}f(\mathbf{a})$ . 

## Lien entre dérivées partielles et différentielle d'ordre 2

Rappelons que pour une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , différentiable en $\mathbf{a} \in U$ , la différentielle de $f$ en $\mathbf{a}$ est une application linéaire de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ qui s'exprime à l'aide des dérivées partielles de $f$ sous la forme $^{(48)}$ : 

$$
\mathrm{d} f _ {\mathbf {a}}: \mathbf {h} \in \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} h _ {i} \partial_ {i} f (\mathbf {a}) \in \mathbb {R} ^ {p}.
$$

Notons $g$ l'application $\mathbf{a} \in U \mapsto \mathrm{d}f_{\mathbf{a}} \in \mathcal{L}(\mathbb{R}^n, \mathbb{R}^p)$ et supposons que cette application soit différentiable en $\mathbf{a} \in U$ ; on a alors 

$$
\mathrm{d} g _ {\mathbf {a}}: \mathbf {k} \in \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} k _ {i} \partial_ {i} g (\mathbf {a}) \in \mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p}).\tag{14}
$$

Pour tout $i \in \{1, \ldots, n\}$ , la quantité $\partial_{i} g(\mathbf{a})$ est une application linéaire de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ qui par définition satisfait 

$$
\partial_ {i} g (\mathbf {a}) = \lim _ {t \to 0} \frac {g (\mathbf {a} + t \mathbf {e} _ {i}) - g (\mathbf {a})}{t},
$$

où $\mathbf{e}_i$ désigne le $i$ -ième vecteur de la base canonique de $\mathbb{R}^n$ . Puisque $g(\mathbf{a}) = \mathrm{d}f_{\mathbf{a}}$ , pour tout $\mathbf{h} \in \mathbb{R}^n$ on a $g(\mathbf{a})(\mathbf{h}) = \mathrm{d}f_{\mathbf{a}}(\mathbf{h}) = \sum_{j=1}^{n} h_j \partial_j f(\mathbf{a})$ de sorte que 

$$
\frac {g (\mathbf {a} + t \mathbf {e} _ {i}) - g (\mathbf {a})}{t} (\mathbf {h}) = \sum_ {j = 1} ^ {n} h _ {j} \frac {\partial_ {j} f (\mathbf {a} + t \mathbf {e} _ {i}) - \partial_ {j} f (\mathbf {a})}{t}.
$$

Lorsque le réel $t$ tend vers 0, chaque fraction de la somme dans le membre de droite tend vers la dérivée seconde $\partial_{ij}^{2}f(\mathbf{a})$ ; on a ainsi pour tout $i\in\{1,\ldots,n\}$ 

$$
\partial_ {i} g (\mathbf {a}) (\mathbf {h}) = \sum_ {j = 1} ^ {n} h _ {j} \partial_ {i j} ^ {2} f (\mathbf {a}).\tag{15}
$$

En utilisant l'expression (14) et la relation (15), la différentielle de g en a, c'est-à-dire la différentielle seconde de f en a s'exprime $^{(49)}$ de la façon suivante : 

$$
\boxed {\mathrm{d} ^ {2} f _ {\mathbf {a}}: (\mathbf {h}, \mathbf {k}) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} h _ {i} k _ {j} \frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}} (\mathbf {a}).}\tag{16}
$$

## Ordre des dérivations : le théorème de Schwarz

Étant donné une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ , on peut se demander si pour $\mathbf{a} \in U$ le vecteur $\partial_{ij}^{2} f(\mathbf{a})$ est égal au vecteur $\partial_{ji}^{2} f(\mathbf{a})$ , autrement dit si l'ordre de la dérivation peut être permuté. La réponse à cette question est que cette égalité n'a pas lieu sans hypothèse supplémentaire. Reprenons l'exemple de la p. 647 et considérons l'application de $\mathbb{R}^{2}$ dans $\mathbb{R}$ définie par 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} . \right.
$$

Après avoir établi p. 647 que $\partial_{21}^{2}f(0,0) = -1$ , calculons la dérivée partielle $\partial_{12}^{2}f$ en $(0,0)$ . Autrement dit, évaluons la dérivée partielle selon le premier vecteur de la base canonique de $\mathbb{R}^{2}$ en $(0,0)$ de l'application $^{(50)}$ 

$$
\frac {\partial f}{\partial x _ {2}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} - \frac {4 x _ {1} ^ {3} x _ {2} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} & \text {si} (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text {si} (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

On a 

$$
\lim _ {t \to 0} \frac {\partial_ {2} f (t , 0) - \partial_ {2} f (0 , 0)}{t} = \lim _ {t \to 0} \frac {t - 0}{t} = 1,
$$

et par conséquent $\partial_{12}^{2}f(0,0)=1$ ; on en déduit que $\partial_{21}^{2}f(0,0)\neq\partial_{12}^{2}f(0,0)$ . 

Le théorème suivant donne une condition suffisante pour qu'il y ait égalité entre $\partial_{ij}^{2}f(\mathbf{a})$ et $\partial_{ji}^{2}f(\mathbf{a})$ . On remarquera que l'application $f$ de l'exemple précédent ne satisfait pas aux hypothèses du théorème. 

## THÉORÈME 10.3 (Théorème de Schwarz)

Soient $f$ une application d'un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^p$ et $\mathbf{a} \in U$ .  
- Si pour $(i,j) \in \{1,\ldots,n\}^2$ , les deux dérivées partielles secondes $\frac{\partial^2f}{\partial x_i\partial x_j}$ et $\frac{\partial^2f}{\partial x_j\partial x_i}$ sont des applications continues en $\mathbf{a} \in U$ alors 

$$
\frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}} (\mathbf {a}) = \frac {\partial^ {2} f}{\partial x _ {j} \partial x _ {i}} (\mathbf {a}).
$$

- Si l'application $f$ est de classe $\mathcal{C}^2$ sur $U$ alors 

$$
\forall \mathbf {a} \in U \quad \forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial f}{\partial x _ {i} \partial x _ {j}} (\mathbf {a}) = \frac {\partial f}{\partial x _ {j} \partial x _ {i}} (\mathbf {a}).
$$

## Remarques

1. Puisque d'après l'exemple précédent, l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} x _ {2} \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} & \text { si } (x _ {1}, x _ {2}) \neq (0, 0) \\ 0 & \text { si } (x _ {1}, x _ {2}) = (0, 0) \end{array} \right.
$$

ne satisfait pas la conclusion du théorème de Schwarz en $(0,0)$ , il s'ensuit qu'elle ne vérifie pas les hypothèses de ce théorème. Ainsi, on peut en conclure que au moins une des deux applications $\partial_{12}^{2}f$ ou $\partial_{21}^{2}f$ n'est pas continue en $(0,0)$ . 

2. Nous verrons qu'il est possible d'établir que les dérivées partielles secondes sont continues sans les calculer, ce qui justifie l'intérêt du théorème 10.3. 

Exercice 10.10 Considérons l'application f définie sur $R^{2}$ par 

$$
f (x _ {1}, x _ {2}) = \left\{ \begin{array}{c l} x _ {1} ^ {2} \sin {(x _ {2} / x _ {1})} & \text { lorsque } x _ {1} \neq 0, \\ 0 & \text { lorsque } x _ {1} = 0. \end{array} \right.
$$

1 - Déterminer les applications $\partial_1 f$ et $\partial_2 f$ sur $\mathbb{R}^2$ . 

2 - Calculer $\partial_{21}^{2}f(0,0)$ et $\partial_{12}^{2}f(0,0)$ . 

Dans le cas d'une application de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , on peut établir qu'elle est de classe $\mathcal{C}^{q}$ en étudiant la continuité de ces dérivées partielles. Plus précisément, on a la proposition suivante. 

PROPOSITION 10.11 Soit f une application d'un ouvert U de $R^{n}$ à valeurs dans $R^{p}$ et $q \in N^{*}$ . Si toutes les dérivées partielles d'ordre q de f sont continues sur U alors l'application f est une application de classe $C^{q}$ sur U. 

Démonstration Cette proposition se démontre par récurrence sur l'entier $q$ en utilisant le théorème 10.2 p. 634. La rédaction du raisonnement par récurrence peut être effectuée à titre d'exercice. 

## Remarques

1. Considérons une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ de classe $\mathcal{C}^{q}$ sur $U$ et un élément $\mathbf{a}$ de $U$ . On sait $^{(51)}$ exprimer la différentielle de $f$ en $\mathbf{a}$ à l'aide des dérivées partielles de $f$ en $\mathbf{a}$ : 

$$
\boxed {\mathrm{d} f _ {\mathbf {a}}: \mathbf {h} \in \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} h _ {i} \frac {\partial f}{\partial x _ {i}} (\mathbf {a}).}
$$

On sait $^{(52)}$ aussi exprimer la différentielle seconde de f en a à l'aide des dérivées partielles seconde de f en a : 

$$
\boxed {\mathrm{d} ^ {2} f _ {\mathbf {a}}: (\mathbf {h}, \mathbf {k}) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \longmapsto \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} h _ {i} k _ {j} \frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}} (\mathbf {a}).}
$$

De même, il est possible d'exprimer la différentielle d'ordre q de f en a à l'aide des dérivées partielles d'ordre q de f en a : 

$$
\boxed {d ^ {q} f _ {\mathbf {a}}: (\mathbf {h} _ {1}, \dots , \mathbf {h} _ {q}) \in (\mathbb {R} ^ {n}) ^ {q} \longmapsto \sum_ {i _ {1} = 1} ^ {n} \dots \sum_ {i _ {q} = 1} ^ {n} h _ {i _ {1}} \dots h _ {i _ {q}} \frac {\partial^ {q} f}{\partial x _ {i _ {1}} \cdots \partial x _ {i _ {q}}} (\mathbf {a}).}
$$

2. Le théorème de Schwarz se généralise aux applications de classe $C^{q}$ : si f est une application de classe $C^{q}$ alors pour calculer une dérivée partielle d'ordre inférieure ou égale à q, on peut effectuer les dérivées partielles dans l'ordre que l'on souhaite. 

## 10.3.3 Propriétés des applications de classe $\mathcal{C}^q$

Pour $q \in \mathbb{N}^* \cup \{\infty\}$ , on note $\mathcal{C}^q(U, \mathbb{R}^p)$ l'ensemble des applications définies sur l'ouvert $U$ de $\mathbb{R}^n$ et à valeurs dans $\mathbb{R}^p$ qui sont de classe $\mathcal{C}^q$ . On note aussi $\mathcal{C}^0(U, \mathbb{R}^p)$ ou plus simplement $\mathcal{C}(U, \mathbb{R}^p)$ l'ensemble des applications continues de $U$ dans $\mathbb{R}^p$ . Notons que si une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^n$ et à valeurs dans $\mathbb{R}^p$ est une application de classe $\mathcal{C}^q$ avec $q \geqslant 2$ , alors elle est aussi de classe $\mathcal{C}^{q-1}$ ; en d'autres termes on a les inclusions suivantes : 

$$
\mathcal {C} ^ {\infty} (U, \mathbb {R} ^ {p}) \subset \dots \subset \mathcal {C} ^ {q} (U, \mathbb {R} ^ {p}) \subset \mathcal {C} ^ {q - 1} (U, \mathbb {R} ^ {p}) \subset \dots \subset \mathcal {C} ^ {1} (U, \mathbb {R} ^ {p}) \subset \mathcal {C} (U, \mathbb {R} ^ {p}).
$$

Étant donné un ouvert $U$ de $\mathbb{R}^{n}$ , l'ensemble $\mathcal{C}(U, \mathbb{R}^{p})$ des applications continues de $U$ dans $\dot{\mathbb{R}}^{p}$ est un espace vectoriel. Pour $q \in \mathbb{N}^{*} \cup \{\infty\}$ , l'ensemble $\mathcal{C}^{q}(U, \mathbb{R}^{p})$ est un sous-espace vectoriel de $\mathcal{C}(U, \mathbb{R}^{p})$ . Cela se traduit pour les applications de classe $\mathcal{C}^{q}$ par la proposition suivante : 

PROPOSITION 10.12 Soient $f$ et $g$ deux applications de classe $\mathcal{C}^q$ définie sur un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^p$ et $\lambda$ et $\mu$ deux réels. L'application $\lambda f + \mu g$ est une application de classe $\mathcal{C}^q$ sur $U$ . 

Cette proposition, comme les deux suivantes, résulte des propriétés des dérivées partielles et du lien existant entre la régularité des dérivées partielles d'une application f et la régularité de l'application f elle-même. 

PROPOSITION 10.13 Soient f une application définie sur un ouvert U de $R^{n}$ à valeurs dans un ouvert V de $R^{p}$ , g une application de V à valeurs dans $R^{m}$ . Si f est une application de classe $C^{q}$ sur U et si g une application de classe $C^{q}$ sur V alors $g \circ f$ est une application de classe $C^{q}$ sur U. 

PROPOSITION 10.14 Soient f et g deux applications définies sur un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ . $\times$ Si f et g sont deux applications de classe $C^q$ sur U alors le produit $f \times g$ est une application de classe $C^q$ sur U. $\times$ Si f et g sont deux applications de classe $C^q$ sur U et que g ne s'annule pas sur U alors le quotient $f/g$ est une application de classe $C^q$ sur U. 

## Remarques

1. La proposition 10.14 permet de prouver que le produit d'applications de classe $\mathcal{C}^{q}$ à valeurs réelles est une application de classe $\mathcal{C}^{q}$ . Ce résultat est valide dès que l'espace d'arrivée est muni d'une structure sur laquelle on peut effectuer un « produit ». Ainsi le produit de deux applications qui sont à valeurs dans une algèbre $^{(53)}$ et de classe $\mathcal{C}^{q}$ est aussi de classe $\mathcal{C}^{q}$ . 

2. En pratique, on utilise les propositions 10.12, 10.13 et 10.14 pour établir qu'une application est de classe $\mathcal{C}^q$ comme cela est fait pour montrer qu'une application est continue, voir p. 549. En particulier, c'est à l'aide de ces propositions qu'on établit le plus souvent qu'une application est de classe $\mathcal{C}^2$ afin d'appliquer le théorème de Schwarz. 

## 10.3.4 Cas des applications à valeurs dans $\mathbb{R}$

Comme nous l'avons déjà indiqué, l'étude d'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ se ramène le plus souvent à l'étude de chacune de ses applications coordonnées qui sont des fonctions à valeurs réelles. Cela justifie l'intérêt particulier porté à l'étude des fonctions à valeurs réelles. 

DÉFINITION 10.9 Soit f une application définie sur un ouvert U de $R^{n}$ à valeurs dans R, supposée deux fois différentiable en $a \in U$ . La matrice hes- sienne ${}^{(54)}$ de f en a est la matrice de $\mathcal{M}_{n}(\mathbb{R})$ définie par : 

$$
\mathrm{H} _ {f} (\mathbf {a}) = \left( \begin{array}{c c} \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {1}} (\mathbf {a}) & \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {n}} (\mathbf {a}) \\ \vdots & \vdots \\ \frac {\partial^ {2} f}{\partial x _ {n} \partial x _ {1}} (\mathbf {a}) & \frac {\partial^ {2} f}{\partial x _ {n} \partial x _ {n}} (\mathbf {a}) \end{array} \right).
$$

## Remarques

1. On appelle « matrice hessienne » d'une application f de U dans R la « ma-trice » dont les éléments sont les applications partielles de f : 

$$
\mathrm{H} _ {f} = \left( \begin{array}{c c} \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {1}} & \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {n}} \\ \vdots & \vdots \\ \frac {\partial^ {2} f}{\partial x _ {n} \partial x _ {1}} & \frac {\partial^ {2} f}{\partial x _ {n} \partial x _ {n}} \end{array} \right).
$$

On sera vigilant au fait que ce tableau n'est pas une matrice au sens défini dans le Cours de première année car les éléments sont des applications de U dans R et l'ensemble des applications de U dans R n'est pas un corps. 

2. Considérons une application $f \in \mathcal{C}^2(U, \mathbb{R})$ où $U$ est un ouvert de $\mathbb{R}^n$ et $\mathbf{a} \in U$ . D'après la relation (16) p. 649, la forme bilinéaire $d^2 f_{\mathbf{a}}$ a pour matrice dans la base canonique de $\mathbb{R}^n$ , la matrice hessienne de $f$ en $\mathbf{a}$ ce qui signifie que pour tous $\mathbf{h} = (h_1, \ldots, h_n) \in \mathbb{R}^n$ et $\mathbf{k} = (k_1, \ldots, k_n) \in \mathbb{R}^n$ on a 

$$
\boxed {\mathrm{d} ^ {2} f _ {a} (\mathbf {h}, \mathbf {k}) = \mathbf {h} \mathrm{H} _ {f} (\mathbf {a}) ^ {t} \mathbf {k}.}\tag{17}
$$

3. Le théorème de Schwarz implique que si $f$ est une application de classe $\mathcal{C}^{2}$ sur $U$ alors sa matrice hessienne en $\mathbf{a}$ est symétrique pour tout $\mathbf{a} \in U$ . 

Example Considérons l'application $f$ de $U = ] - 1, 1[^{2}$ dans $\mathbb{R}$ définie par 

$$
f: (x _ {1}, x _ {2}) \in U \quad \longmapsto \quad - \frac {1 + x _ {1}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}} \in \mathbb {R}.
$$

Cette application est de classe $\mathcal{C}^{\infty}$ car c'est le quotient de la fonction $(x_{1}, x_{2}) \mapsto 1 + x_{1}$ qui est de classe $\mathcal{C}^{\infty}$ sur $U$ par la fonction $(x_{1}, x_{2}) \mapsto ((1 + x_{1})^{2} + x_{2}^{2})^{3/2}$ qui ne s'annule pas sur $U$ et est de classe $\mathcal{C}^{\infty}$ sur $U$ . Les deux dérivées partielles de $f$ en $(x_{1}, x_{2}) \in U$ sont 

$$
\partial_ {1} f (x _ {1}, x _ {2}) = \frac {2 (1 + x _ {1}) ^ {2} - x _ {2} ^ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {5 / 2}} \quad \text {et} \quad \partial_ {2} f (x _ {1}, x _ {2}) = \frac {3 (1 + x _ {1}) x _ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {5 / 2}}.
$$

Pour évaluer les dérivées partielles secondes, on dérive les dérivées partielles premières. L'application $f$ étant de classe $\mathcal{C}^2$ sur $U$ , d'après le théorème de Schwarz pour calculer la dérivée partielle seconde $\partial_{12}^2 f$ , on peut soit dériver l'application $\partial_1 f$ par rapport à $x_2$ , soit (55) dériver l'application $\partial_2 f$ par rapport à $x_1$ . On obtient 

$$
\partial_ {1 1} ^ {2} f (x _ {1}, x _ {2}) = 3 (1 + x _ {1}) \frac {3 x _ {2} ^ {2} - 2 (1 + x _ {1}) ^ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {7 / 2}},
$$

$$
\partial_ {2 1} ^ {2} f (x _ {1}, x _ {2}) = \partial_ {1 2} ^ {2} f (x _ {1}, x _ {2}) = 3 x _ {2} \frac {x _ {2} - 4 (1 + x _ {1}) ^ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {7 / 2}},
$$

$$
\partial_ {2 2} ^ {2} f (x _ {1}, x _ {2}) = 3 (1 + x _ {1}) \frac {(1 + x _ {1}) ^ {2} - 4 x _ {2} ^ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {7 / 2}}.
$$

On en déduit que la matrice hessienne de l'application f en $(0,0)$ est : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} \partial_ {1 1} ^ {2} f (0, 0) & \partial_ {1 2} ^ {2} f (0, 0) \\ \partial_ {2 1} ^ {2} f (0, 0) & \partial_ {2 2} ^ {2} f (0, 0) \end{array} \right) = \left( \begin{array}{c c} - 6 & 0 \\ 0 & 3 \end{array} \right).
$$

## 10.3.5 Opérateurs différentiels

La notion de dérivée partielle intervient très fréquemment dans la formulation mathématique de nombreux phénomènes physiques. Ces formulations relient souvent les dérivées partielles d'une quantité physique par le biais d'« opérateurs différentiels ». Certains de ces opérateurs (le gradient, la divergence, le rotationnel et le laplacien) sont présentés dans cette partie. 

DÉFINITION 10.10 Soit f une application d'un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ , différentiable en $\mathbf{a} \in U$ . On appelle gradient de $f$ en $\mathbf{a}$ , le vecteur de $\mathbb{R}^n$ défini par 

$$
\nabla f (\mathbf {a}) = \left( \begin{array}{c} \frac {\partial f}{\partial x _ {1}} (\mathbf {a}) \\ \vdots \\ \frac {\partial f}{\partial x _ {n}} (\mathbf {a}) \end{array} \right).
$$

## Remarques

1. On rencontre parfois la notation $\text{grad}f(\mathbf{a})$ au lieu de $\nabla f(\mathbf{a})$ . 

2. Le gradient de $f$ en a n'est rien d'autre que la transposée de la matrice jacobienne de $f$ en a. D'ailleurs, on utilise parfois la notation $\nabla f(\mathbf{a})$ pour des applications à valeurs dans $\mathbb{R}^p$ avec $p \geqslant 2$ . Dans ce cas, la définition de ce « gradient » est donnée par $\nabla f(\mathbf{a}) = {}^t J_f(\mathbf{a})$ . 

3. Si l'application $f$ est différentiable sur l'ouvert $U$ alors on définit l'application $\nabla f: \mathbf{a} \in U \mapsto \nabla f(\mathbf{a}) \in \mathbb{R}^n$ appelée le gradient de $f$ que l'on note 

$$
\nabla f = \left( \begin{array}{c} \frac {\partial f}{\partial x _ {1}} \\ \vdots \\ \frac {\partial f}{\partial x _ {n}} \end{array} \right).
$$

4. Le symbole $\nabla$ , qui se lit nabla, tire son nom d'une lyre antique dont la forme est celle d'un triangle pointant vers le bas. Il contient toutes les informations sur la différentielle. On peut voir cet opérateur comme un opérateur formel, vecteur des dérivées partielles : 

$$
\nabla = \left( \begin{array}{c} \frac {\partial}{\partial x _ {1}} \\ \vdots \\ \frac {\partial}{\partial x _ {n}} \end{array} \right).
$$

Attention, ce « vecteur » n'a rien d'un vecteur classique puisque ces composantes ne sont pas dans un espace que l'on peut décrire dans le cadre de ce cours. Il ne contient pas de valeurs scalaires, mais on va utiliser ses éléments constitutifs (que l'on peut voir comme des opérateurs en attente d'argument) exactement comme on aurait utilisé les valeurs scalaires composant un vecteur. 

Exemple Considérons l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} _ {*} ^ {3} \longmapsto \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}}} \in \mathbb {R}.
$$

Si on note $\mathbf{r} = (x_1, x_2, x_3)$ le vecteur « position » et $\| \mathbf{r} \| = \sqrt{x_1^2 + x_2^2 + x_3^2}$ sa norme euclidienne canonique alors $f(x_1, x_2, x_3) = 1 / \| \mathbf{r} \|$ correspond à l'inverse de la distance du point $(x_1, x_2, x_3)$ à l'origine. Pour calculer le gradient de cette application, on calcule les dérivées partielles selon les trois vecteurs de la base canonique de $\mathbb{R}^3$ . Pour $(x_1, x_2, x_3) \in \mathbb{R}_*^3$ , on a 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {x _ {1}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} = - \frac {x _ {1}}{\| \mathbf {r} \| ^ {3}}
$$

$$
\frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {x _ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} = - \frac {x _ {2}}{\| \mathbf {r} \| ^ {3}}
$$

$$
\frac {\partial f}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {x _ {3}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} = - \frac {x _ {3}}{\| \mathbf {r} \| ^ {3}}
$$

et on obtient $\nabla f(x_1, x_2, x_3) = -\mathbf{r} / \| \mathbf{r} \|^3$ . 

DÉFINITION 10.11 Soit f une application d'un ouvert U de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{n}$ différentiable en $\mathbf{a} \in U$ . On appelle divergence de $f$ en $\mathbf{a}$ , le réel 

$$
\operatorname{div} f (\mathbf {a}) = \frac {\partial f _ {1}}{\partial x _ {1}} (\mathbf {a}) + \frac {\partial f _ {2}}{\partial x _ {2}} (\mathbf {a}) + \dots + \frac {\partial f _ {n}}{\partial x _ {n}} (\mathbf {a}),
$$

où les applications $f_1, f_2, \ldots, f_n$ désignent les $n$ applications coordonnées de $f$ . 

## Remarques

1. La divergence est un opérateur différentiel qui agit uniquement sur les fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}^{n}$ . Autrement dit, il faut que les espaces vectoriels de départ et d'arrivée aient la même dimension. 

2. Si l'application $f$ est différentiable sur l'ouvert $U$ alors on définit l'application div $f: \mathbf{a} \in U \mapsto \operatorname{div} f(\mathbf{a}) \in \mathbb{R}$ appelée la divergence de $f$ . 

3. La notation $\nabla$ introduite pour noter le gradient d'une application fournit un moyen commode pour exprimer les opérateurs différentiels, et en particulier la divergence. Formellement, on a div $f = \nabla : f$ : on fait comme un « produit scalaire » entre le « vecteur » $\nabla$ et le « vecteur » dont les composantes sont les applications $f_1, f_2, \ldots, f_n$ . 

4. La divergence d'une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{n}$ en $\mathbf{a} \in U$ peut aussi être définie comme la trace de la matrice jacobienne de $f$ ; on a div $f(\mathbf{a}) = \operatorname{Tr}(\mathrm{J}_{f}(\mathbf{a}))$ . 

Exemple Considérons l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} _ {*} ^ {3} \longmapsto \frac {- 1}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}.
$$

Notons $\mathbf{r} = (x_1, x_2, x_3)$ le vecteur « position »; on a donc $f(x_1, x_2, x_3) = -\mathbf{r}/\|\mathbf{r}\|^3$ . Pour déterminer la divergence de $f$ , on calcule d'abord la dérivée partielle selon le $i$ -ième vecteur de la base canonique de $\mathbb{R}^3$ de la $i$ -ième composante de $f$ , pour $i \in \{1, 2, 3\}$ . La première dérivée partielle de $f_1$ vaut 

$$
\frac {\partial f _ {1}}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} + \frac {3 x _ {1} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {5 / 2}} = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {1} ^ {2}}{\| \mathbf {r} \| ^ {5}}.
$$

De même, les variables $x_{1}, x_{2}$ et $x_{3}$ ayant un rôle symétrique, on obtient 

$$
\frac {\partial f _ {2}}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {2} ^ {2}}{\| \mathbf {r} \| ^ {5}} \quad \mathrm{et} \quad \frac {\partial f _ {3}}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {3} ^ {2}}{\| \mathbf {r} \| ^ {5}}.
$$

En additionnant ces trois dérivées partielles, on en déduit que la divergence de $f$ est donnée par 

$$
\operatorname{div} f (x _ {1}, x _ {2}, x _ {3}) = - \frac {3}{\| \mathbf {r} \| ^ {3}} + \frac {3 \| \mathbf {r} \| ^ {2}}{\| \mathbf {r} \| ^ {5}} = 0.
$$

Le troisième opérateur différentiel que nous allons introduire est le rotationnel. On sera attentif au fait qu'il n'est défini que pour des fonctions de $R^{3}$ dans $R^{3}$ . 

DÉFINITION 10.12 Soit f une application d'un ouvert U de $\mathbb{R}^{3}$ à valeurs dans $\mathbb{R}^{3}$ , différentiable en $\mathbf{a} \in U$ . On appelle rotationnel de f en a le vecteur de $\mathbb{R}^{3}$ défini par 

$$
\left(\frac {\partial f _ {3}}{\partial x _ {2}} (\mathbf {a}) - \frac {\partial f _ {2}}{\partial x _ {3}} (\mathbf {a})\right)
$$

$$
\operatorname{rot} f (\mathbf {a}) = \left(\frac {\partial f _ {1}}{\partial x _ {3}} (\mathbf {a}) - \frac {\partial f _ {3}}{\partial x _ {1}} (\mathbf {a}) \right. \left. \frac {\partial f _ {2}}{\partial x _ {1}} (\mathbf {a}) - \frac {\partial f _ {1}}{\partial x _ {2}} (\mathbf {a})\right),
$$

où les applications $f_1, f_2$ et $f_3$ désignent les trois fonctions coordonnées de $f$ . 

## Remarques

1. Le rotationnel défini ici est un opérateur différentiel qui agit uniquement sur des fonctions de $\mathbb{R}^{3}$ dans $\mathbb{R}^{3}$ . Il existe néanmoins une définition de rotationnel pour les applications d'un ouvert $U$ de $\mathbb{R}^{2}$ dans $\mathbb{R}^{2}$ différentiables qui est défini en $\mathbf{a} \in U$ par 

$$
\operatorname{rot} f (\mathbf {a}) = \frac {\partial f _ {2}}{\partial x _ {1}} (\mathbf {a}) - \frac {\partial f _ {1}}{\partial x _ {2}} (\mathbf {a}) \in \mathbb {R}.
$$

Il n'existe pas de moyen simple de généraliser la notion de rotationnel à des fonctions de $n$ variables pour $n \geqslant 4$ . 

2. Si l'application $f$ est différentiable sur un ouvert $U$ de $\mathbb{R}^3$ et à valeurs dans $\mathbb{R}^3$ alors on définit l'application rot $f: \mathbf{a} \in U \mapsto \operatorname{rot} f(\mathbf{a}) \in \mathbb{R}^3$ appelée le rotationnel de $f$ . 

3. Comme pour la divergence, la notation $\nabla$ introduite pour noter la gradient d'une application fournit un moyen commode pour exprimer le rotationnel. Formellement, on a rot $f = \nabla \wedge f$ : on fait comme un « produit vectoriel » entre le « vecteur » $\nabla$ et le « vecteur » dont les composantes sont les applications $f_1$ , $f_2$ et $f_3$ . 

Exemple Considérons à nouveau l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} _ {*} ^ {3} \longmapsto - \frac {1}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}.
$$

La seconde dérivée partielle d'ordre 1 de la première application coordonnée en $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}_{*}^{3}$ est donnée par 

$$
\frac {\partial f _ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = \frac {3 x _ {1} x _ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {5 / 2}}.
$$

Par raison de symétrie, on obtient pour tout $(i,j)\in\{1,2,3\}^{2}$ avec $i\neq j$ 

$$
\frac {\partial f _ {i}}{\partial x _ {j}} (x _ {1}, x _ {2}, x _ {3}) = \frac {3 x _ {i} x _ {j}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {5 / 2}}.
$$

On en déduit que rot $f(x_{1}, x_{2}, x_{3}) = 0$ . 

Un moyen de se faire une idée de ce que représente le gradient, la divergence et le rotationnel est d'imaginer un banc de poissons qui se laisse porter par les courants marins. Quand un poisson se trouve en un point $(x_{1}, x_{2}, x_{3})$ de l'océan, il se déplace à la vitesse $\mathbf{v}(x_{1}, x_{2}, x_{3})$ du courant à cet endroit. Si nous suivons la trajectoire d'un poisson en particulier, nous verrons sa vitesse changer au cours du temps : chaque fois qu'il se trouve en un endroit, il adopte comme vitesse la valeur du courant à cet endroit. Ce faisant, il se déplace légèrement, et doit alors prendre pour vitesse la valeur de v au nouveau point où il se trouve. Si nous observons maintenant le banc d'une façon plus globale, nous constatons que la densité $\rho$ des poissons, c'est-à-dire leur nombre par unité de volume, n'est pas constante. 

- Le gradient de $\rho$ en un point de l'océan est un vecteur dirigé vers l'endroit où il y a le plus de poissons à côté de ce point. La longueur de ce vecteur est d'autant plus grande que le nombre de poissons dans cette direction varie rapidement. 

- Les poissons ont tendance à se concentrer à certains endroits, et en revanche à déserter d'autres endroits. La divergence de v est la quantité qui mesure cette tendance : les poissons se concentrent aux endroits où la divergence de v est négative et désertent les endroits où elle est positive. Là où la divergence de v est nulle, la densité des poissons reste constante. 

- Comme son nom l'indique, le rotationnel de v a quelque chose à voir avec une rotation. Il exprime dans quelle mesure, lorsqu'on regarde un petit secteur du banc de poissons, celui-ci tourne au cours du temps. Le rotationnel de v en un point est un vecteur dirigé selon l'axe de la rotation que subit le banc de poissons en ce point au cours de son mouvement, et il est de longueur proportionnelle à la vitesse de cette rotation. 

Terminons cette partie consacrée aux opérateurs différentiels par le laplacien qui contrairement au gradient, à la divergence et au rotationnel est un opérateur d'ordre 2, c'est-à-dire un opérateur qui fait intervenir les dérivées partielles secondes. 

DÉFINITION 10.13 Soit $f$ une application d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ deux fois différentiable en $\mathbf{a} \in U$ . On appelle laplacien de $f$ en $\mathbf{a}$ , le vecteur de $\mathbb{R}^{p}$ défini par 

$$
\Delta f (\mathbf {a}) = \frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} (\mathbf {a}) + \frac {\partial^ {2} f}{\partial x _ {2} ^ {2}} (\mathbf {a}) + \dots + \frac {\partial^ {2} f}{\partial x _ {n} ^ {2}} (\mathbf {a}).
$$

## Remarques

1. Si l'application $f$ est deux fois différentiable sur l'ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{p}$ alors on définit l'application $\Delta f: \mathbf{a} \in U \mapsto \Delta f(\mathbf{a}) \in \mathbb{R}^{p}$ appelée le laplacien de $f$ . 

2. L'opérateur laplacien $\Delta$ peut s'exprimer de façon formelle à l'aide de la notation $\nabla$ introduite pour noter la gradient. On écrit $\Delta = \nabla \cdot \nabla$ : on fait comme un « produit scalaire » entre le « vecteur » $\nabla$ et lui-même. 

3. Le laplacien d'une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ en $\mathbf{a} \in U$ peut aussi être défini comme la trace de la matrice hessienne de $f$ en $\mathbf{a}$ ; on a $\Delta f(\mathbf{a}) = \dot{\mathrm{Tr}}(\mathrm{H}_{f}(\mathbf{a}))$ . 

Exemple Considérons l'application 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} _ {*} ^ {3} \longmapsto \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}}} \in \mathbb {R}.
$$

Pour obtenir le laplacien de $f$ , il faut calculer ses dérivées partielles secondes selon les trois vecteurs de la base canonique de $\mathbb{R}^{3}$ . On a $^{(56)}$ 

$$
\frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {3 / 2}} + \frac {3 x _ {1} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) ^ {5 / 2}} = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {1} ^ {2}}{\| \mathbf {r} \| ^ {5}}.
$$

Compte tenu des symétries dans l'expression de $f(x_{1}, x_{2}, x_{3})$ , on obtient 

$$
\frac {\partial^ {2} f _ {2}}{\partial x _ {2} ^ {2}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {2} ^ {2}}{\| \mathbf {r} \| ^ {5}} \quad \mathrm{et} \quad \frac {\partial^ {2} f _ {3}}{\partial x _ {3} ^ {2}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {1}{\| \mathbf {r} \| ^ {3}} + \frac {3 x _ {3} ^ {2}}{\| \mathbf {r} \| ^ {5}}.
$$

En additionnant ces trois dérivées partielles secondes on en déduit que pour tout $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}_{*}^{3}$ 

$$
\Delta f (x _ {1}, x _ {2}, x _ {3}) = - \frac {3}{\| \mathbf {r} \| ^ {3}} + \frac {3 \| \mathbf {r} \| ^ {2}}{\| \mathbf {r} \| ^ {5}} = 0.
$$

En observant les exemples détaillés dans les pages précédentes, on se rend compte qu'il existe des liens entre les différents opérateurs introduits auparavant. Ces liens apparents sont en fait le résultat de relations générales existant entre ces différents opérateurs. Nous allons en donner les principales. 

PROPOSITION 10.15 Soient f une application d'un ouvert U de $\mathbb{R}^3$ à valeurs dans $\mathbb{R}$ et $\mathbf{F}$ une application de U dans $\mathbb{R}^3$ . Si f et $\mathbf{F}$ sont de classe $\mathcal{C}^2$ sur $U$ alors $\times$ rot( $\nabla f$ ) = 0, $\times$ div(rot $\mathbf{F}$ ) = 0. 

Démonstration $\triangleright$ L'application $G = \nabla f$ étant une application de $U$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^1$ son rotationnel est bien défini sur $U$ . Désignons par $g_1, g_2$ et $g_3$ les trois applications coordonnées de $G$ . Le rotationnel de $G$ vaut 

$$
\text {rot} G = \left( \begin{array}{c} \frac {\partial g _ {3}}{\partial x _ {2}} - \frac {\partial g _ {2}}{\partial x _ {3}} \\ \frac {\partial g _ {1}}{\partial x _ {3}} - \frac {\partial g _ {3}}{\partial x _ {1}} \\ \frac {\partial g _ {2}}{\partial x _ {1}} - \frac {\partial g _ {1}}{\partial x _ {2}} \end{array} \right) = \left( \begin{array}{c} \frac {\partial^ {2} f}{\partial x _ {2} \partial x _ {3}} - \frac {\partial^ {2} f}{\partial x _ {3} \partial x _ {2}} \\ \frac {\partial^ {2} f}{\partial x _ {3} \partial x _ {1}} - \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {3}} \\ \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {2}} - \frac {\partial^ {2} f}{\partial x _ {2} \partial x _ {1}} \end{array} \right).
$$

Puisque l'application $f$ est de classe $\mathcal{C}^{2}$ sur $U$ , le théorème de Schwarz indique que 

$$
\forall (i, j) \in \{1, 2, 3 \} ^ {2} \quad \frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}} = \frac {\partial^ {2} f}{\partial x _ {j} \partial x _ {j}}.
$$

On en conclut que rot G est l'application nulle. 

$\geq$ Puisque $\mathbf{F}$ est une application de $U$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^2$ , rot $\mathbf{F}$ est une application de $U$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^1$ et sa divergence est bien définie sur $U$ . Notons $F_1$ , $F_2$ et $F_3$ les trois applications coordonnées de $\mathbf{F}$ et notons $G = \text{rot } \mathbf{F}$ . Les trois applications coordonnées de $G$ sont 

$$
g _ {1} = \frac {\partial F _ {3}}{\partial x _ {2}} - \frac {\partial F _ {2}}{\partial x _ {3}}, \quad g _ {2} = \frac {\partial F _ {1}}{\partial x _ {3}} - \frac {\partial F _ {3}}{\partial x _ {1}} \quad \text {et} \quad g _ {3} = \frac {\partial F _ {2}}{\partial x _ {1}} - \frac {\partial F _ {1}}{\partial x _ {2}}.
$$

La divergence de $g$ vaut 

$$
\begin{array}{r l} \operatorname{div} g & = \frac {\partial g _ {1}}{\partial x _ {1}} + \frac {\partial g _ {2}}{\partial x _ {2}} + \frac {\partial g _ {3}}{\partial x _ {3}} \\ & = \frac {\partial^ {2} F _ {3}}{\partial x _ {1} \partial x _ {2}} - \frac {\partial^ {2} F _ {2}}{\partial x _ {1} \partial x _ {3}} + \frac {\partial^ {2} F _ {1}}{\partial x _ {2} \partial x _ {3}} - \frac {\partial^ {2} F _ {3}}{\partial x _ {2} \partial x _ {1}} + \frac {\partial^ {2} F _ {2}}{\partial x _ {3} \partial x _ {1}} - \frac {\partial^ {2} F _ {1}}{\partial x _ {3} \partial x _ {2}}. \end{array}
$$

Puisque l'application F est une application de classe $C^{2}$ , en utilisant le théorème de Schwarz, on obtient div g est l'application nulle. ☐ 

Remarque La proposition 10.15 est énoncée uniquement pour des applications $f$ et $\mathbf{F}$ dont le domaine de définition est un ouvert de $\mathbb{R}^{3}$ . Si le domaine de définition est un ouvert de $\mathbb{R}^{2}$ alors la proposition est toujours vraie en prenant cette fois-ci la définition adaptée pour le rotationnel d'une fonction de $\mathbb{R}^{2}$ dans $\mathbb{R}^{2}$ , voir p. 657. 

## PROPOSITION 10.16

$\times$ Soit $f$ une application d'un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ . Si $f$ est deux fois différentiable sur $U$ alors 

$$
\Delta f = \operatorname{div} (\nabla f).
$$

✗ Soit F une application d'un ouvert V de $R^{3}$ à valeurs dans $R^{3}$ . Si F est deux fois différentiable sur V alors 

$$
\operatorname{rot} (\operatorname{rot} \mathbf {F}) = \nabla (\operatorname{div} \mathbf {F}) - \Delta \mathbf {F}.
$$

Démonstration $\triangleright$ Puisque $f$ est une application de $U$ dans $\mathbb{R}$ deux fois différentiable, $g = \nabla f$ est une application de $U \subset \mathbb{R}^n$ dans $\mathbb{R}^n$ un fois différentiable et sa divergence est bien définie. Les trois applications coordonnées de l'application $g$ sont $g_1 = \frac{\partial f}{\partial x_1}$ , $g_2 = \frac{\partial f}{\partial x_2}$ et $g_3 = \frac{\partial f}{\partial x_3}$ et la divergence de $g$ vaut 

$$
\operatorname{div} g = \frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} + \frac {\partial^ {2} f}{\partial x _ {2} ^ {2}} + \frac {\partial^ {2} f}{\partial x _ {3} ^ {2}} = \Delta f.
$$

$\triangleright$ Puisque $\mathbf{F}$ est une application de $U$ dans $\mathbb{R}^3$ deux fois différentiable, div $\mathbf{F}$ est une application de $U$ dans $\mathbb{R}$ une fois différentiable dont le gradient est bien défini et rot $\mathbf{F}$ est une application de $U$ dans $\mathbb{R}^3$ une fois différentiable dont le rotationnel est bien défini. En calculant les composantes de rot(rot $\mathbf{F}$ ) puis celles de $\nabla(\text{div } \mathbf{F})$ , on obtient $\nabla(\text{div } \mathbf{F}) - \text{rot}(\text{rot } \mathbf{F}) = \Delta \mathbf{F}$ . 

Remarque La seconde égalité, faisant intervenir l'opérateur rotationnel, est aussi vraie pour une application F définie sur un ouvert de $R^{2}$ , à valeurs dans $R^{2}$ et qui est deux fois différentiable, à condition d'utiliser la définition adaptée pour le rotationnel d'une fonction de $R^{2}$ dans $R^{2}$ . 

PROPOSITION 10.17 Soient $f$ , $g$ deux applications d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ et $\mathbf{F}$ une application de $U$ dans $\mathbb{R}^{n}$ . Si $f$ , $g$ et $\mathbf{F}$ sont deux fois différentiable sur $U$ alors : 

$\mathbf{x}$ $\operatorname {div}(f\mathbf{F}) = f\operatorname {div}\mathbf{F} + \mathbf{F}\cdot \nabla f,$ 

$$
\Delta (f g) = f \Delta g + 2 \nabla f \cdot \nabla g + g \Delta f.
$$

Démonstration Pour établir ces relations, nous allons avoir recours aux propriétés suivantes. Si $g_1$ et $g_2$ sont deux applications différentiables de $U$ dans $\mathbb{R}$ alors leur produit $g_1g_2$ est aussi une application différentiable sur $U$ et pour tout $k \in \{1, \ldots, n\}$ , on a 

$$
\partial_ {k} (g _ {1} g _ {2}) = g _ {1} \partial_ {k} g _ {2} + g _ {2} \partial_ {k} g _ {1}.
$$

De plus, si $g_1$ et $g_2$ sont deux fois différentiable sur $U$ , le produit $g_1g_2$ est deux fois différentiable sur $U$ et pour tout $k \in \{1, \ldots, n\}$ , on a 

$$
\partial_ {k k} ^ {2} (g _ {1} g _ {2}) = g _ {1} \partial_ {k k} ^ {2} g _ {2} + 2 \partial_ {k} g _ {1} \partial_ {k} g _ {2} + g _ {2} \partial_ {k k} ^ {2} g _ {1}.
$$

$\triangleq$ Notons $F_{1}, F_{2}, \ldots, F_{n}$ les applications coordonnées de $\mathbf{F}$ . L'application $f\mathbf{F}$ est une application de $U$ dans $\mathbb{R}^{n}$ dont les applications coordonnées sont $fF_{1}, fF_{2}, \ldots, fF_{n}$ . La divergence de $f\mathbf{F}$ vaut donc 

$$
\operatorname{div} (f \mathbf {F}) = \sum_ {k = 1} ^ {n} \partial_ {k} (f F _ {k}) = \sum_ {k = 1} ^ {n} (f \partial_ {k} F _ {k} + F _ {k} \partial_ {k} f) = f \sum_ {k = 1} ^ {n} \partial_ {k} F _ {k} + \sum_ {k = 1} ^ {n} F _ {k} \partial_ {k} f.
$$

La première somme dans la dernière égalité est égale à div F. Quant à la seconde somme, elle s'interprète comme le « produit scalaire » de F par $\nabla f$ . On a donc 

$$
\operatorname{div} (f \mathbf {F}) = f \operatorname{div} \mathbf {F} + \mathbf {F} \cdot \nabla f.
$$

$\triangleright$ Intéressons-nous à la seconde relation. On a 

$$
\begin{array}{c} \Delta (f g) = \sum_ {k = 1} ^ {n} \partial_ {k k} ^ {2} (f g) = \sum_ {k = 1} ^ {n} \left(f \partial_ {k k} ^ {2} g + 2 \partial_ {k} f \partial_ {k} g + g \partial_ {k k} ^ {2} f\right) \\ = f \sum_ {k = 1} ^ {n} \partial_ {k k} ^ {2} g + 2 \sum_ {k = 1} ^ {n} \partial_ {k} f \partial_ {k} g + g \sum_ {k = 1} ^ {n} \partial_ {k k} ^ {2} f. \end{array}
$$

La première somme dans la dernière égalité est égale à $\Delta g$ et la dernière somme vaut $\Delta f$ . Quant à la seconde du milieu, elle s'interprète comme le « produit scalaire » de $\nabla f$ et de $\nabla g$ . On a donc 

$$
\Delta (f g) = f \Delta g + 2 \nabla f \cdot \nabla g + g \Delta f.
$$

La seconde relation de la proposition est démontrée. 

Les opérateurs introduits dans cette partie permettent d'écrire les équations régissant de nombreux phénomènes physiques dont voici quelques exemples. 

1. La température $\theta$ dans un corps dépend de la position $\mathbf{x} \in \mathbb{R}^3$ et évolue au cours du temps $t \in \mathbb{R}^+$ selon l' « équation de la chaleur » : 

$$
\frac {\partial \theta}{\partial t} (t, \mathbf {x}) - \kappa \Delta \theta (t, \mathbf {x}) = 0,
$$

où la constante $\kappa\in\mathbb{R}_{+}^{*}$ est liée à la capacité calorifique du corps. 

2. Le champ magnétique H dans un milieu de perméabilité magnétique $\mu \in R_{+}^{*}$ vérifie les « équations de la magnétostatique » : 

$$
\operatorname{rot} \mathbf {H} (\mathbf {x}) = \mathbf {0} \quad \text { et } \quad \operatorname{div} (\mu \mathbf {H}) (\mathbf {x}) = 0.
$$

3. Le vecteur vitesse U d'un fluide et la pression p au sein de ce fluide sont régis au cours du temps par les « équations de Stokes » : 

$$
\frac {\partial \mathbf {U}}{\partial t} (t, \mathbf {x}) + \nabla p (t, \mathbf {x}) - \eta \Delta \mathbf {U} (t, \mathbf {x}) = 0 \quad \mathrm{et} \quad \mathrm{div} \mathbf {U} (\mathbf {x}) = 0,
$$

où $\eta\in\mathbb{R}_{+}^{*}$ désigne la viscosité du fluide. 

Considérons par exemple une pièce rectangulaire, assimilée au sous-ensemble de $\mathbb{R}^2$ défini par $P = \{(x_1, x_2) \in \mathbb{R}^2; 0 \leqslant x_1 \leqslant 2 \text{ et } 0 \leqslant x_2 \leqslant 1\}$ dont le mur $\{(x_1, x_2) \in \mathbb{R}^2; x_1 = 0\}$ est constamment chauffé à $100^\circ\text{C}$ , le mur $\{(x_1, x_2) \in \mathbb{R}^2; x_1 = 2\}$ est refroidi à $0^\circ\text{C}$ alors que les autres murs, représentés par les ensembles $\{(x_1, x_2) \in \mathbb{R}^2; x_2 = 0\}$ et $\{(x_1, x_2) \in \mathbb{R}^2; x_2 = 1\}$ , sont supposés isolés thermiquement. La température $\theta$ de la pièce, que l'on suppose indépendante du temps, satisfait l'équation de la chaleur stationnaire $^{(57)}$ et les conditions imposées au bord de la pièce. Elle est solution du « problème aux dérivées partielle »: 

$$
\left\{ \begin{array}{l l} \Delta \theta (x _ {1}, x _ {2}) = 0 & \text { pour   tout } (x _ {1}, x _ {2}) \in P, \\ \theta (0, x _ {2}) = 1 0 0, & \theta (2, x _ {2}) = 0 \\ \frac {\partial \theta}{\partial x _ {2}} (x _ {1}, 0) = 0, & \frac {\partial \theta}{\partial x _ {2}} (x _ {1}, 1) = 0 \end{array} \right. \quad \text { pour   tout } 0 \leqslant x _ {2} \leqslant 1,
$$

Il arrive fréquemment que contrairement à l'exemple précédent, le domaine physique ne soit pas « adapté » aux coordonnées cartésiennes. Par exemple lorsque le problème de la chaleur est posé dans une boule, ou lorsqu'un fluide satisfaisant aux équations de Stokes s'écoule dans un cylindre. L'outil permettant de « changer de domaine » est présenté dans la partie suivante. 

## 10.3.6 Théorèmes d'inversion locale et globale

DÉFINITION 10.14 Soient $U$ et $V$ deux ouverts de $\mathbb{R}^n$ . On dit qu'une application $f$ de $U$ dans $V$ est un $\mathcal{C}^1$ -difféomorphisme si $f$ est bijective et si les applications $f$ et $f^{-1}$ sont de classe $\mathcal{C}^1$ . 

Exemple Considérons l'application $f$ définie de $\mathbb{R}^{2}$ dans $\mathbb{R}^{2}$ par 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (x _ {1} \cos (x _ {2}), x _ {1} \sin (x _ {2})) \in \mathbb {R} ^ {2}.
$$

Cette application est une application de classe $\mathcal{C}^{1}$ sur $\mathbb{R}^{2}$ (chacune des applications coordonnées étant le produit de deux applications de classe $\mathcal{C}^{1}$ sur $\mathbb{R}^{2}$ ). Le calcul des dérivées partielles de $f$ a été effectué à la p. 630. Remarquons que pour tout $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ , on a $f(x_{1}, x_{2}) = f(x_{1}, x_{2} + 2\pi)$ ce qui prouve que l'application $f$ n'est pas injective, ce n'est donc pas un $\mathcal{C}^{1}$ -difféomorphisme. Par contre, si on restreint l'application $f$ à $\mathbb{R}_{+}^{*} \times [0, 2\pi]$ alors on obtient une application injective. Toutefois cet ensemble n'étant pas un ouvert, on est amené à considérer son intérieur $U = \mathbb{R}_{+}^{*} \times ]0, 2\pi[$ . La fonction $f$ est donc une bijection de $U$ sur $V = f(U)$ . On vérifie que $V = \mathbb{R}^{2} \setminus \{(y_{1}, 0) \in \mathbb{R}^{2}; y_{1} \geqslant 0\}$ . Pour montrer que $f: U \to V$ est un $\mathcal{C}^{1}$ -difféomorphisme en utilisant la définition 10.14, on doit déterminer l'application réciproque $f^{-1}$ . Pour $(x_{1}, x_{2}) \in U$ et $(y_{1}, y_{2}) \in V$ avec $y_{1} \neq 0$ , on a 

$$
\begin{array}{r c l} (y _ {1}, y _ {2}) = f (x _ {1}, x _ {2}) & \Longleftrightarrow & y _ {1} = x _ {1} \cos (x _ {2}) \quad \text { et } \quad y _ {2} = x _ {1} \sin (x _ {2}) \\ & \Longleftrightarrow & y _ {1} ^ {2} + y _ {2} ^ {2} = x _ {1} ^ {2} \quad \text { et } \quad \frac {y _ {2}}{y _ {1}} = \tan (x _ {2}) \\ & \Longleftrightarrow & x _ {1} = (y _ {1} ^ {2} + y _ {2} ^ {2}) ^ {\frac {1}{2}} \quad \text { et } \quad x _ {2} = \arctan (y _ {2} / y _ {1}). \end{array}
$$

Si $y_{1} = 0$ alors on obtient 

$$
(y _ {1}, y _ {2}) = f (x _ {1}, x _ {2}) \quad \Longleftrightarrow \left\{ \begin{array}{l} x _ {1} = y _ {2} \quad \text {et} \quad x _ {2} = \pi / 2 \quad \text {si} \quad y _ {2} > 0, \\ x _ {1} = - y _ {2} \quad \text {et} \quad x _ {2} = - \pi / 2 \quad \text {si} \quad y _ {2} > 0. \end{array} \right.
$$

On en déduit que l'application réciproque de $f$ est donnée par 

$$
f ^ {- 1}: (y _ {1}, y _ {2}) \in V \longmapsto \left\{ \begin{array}{l l} \big ((y _ {1} ^ {2} + y _ {2} ^ {2}) ^ {\frac {1}{2}}, \arctan (y _ {2} / y _ {1}) \big) & \text {si} y _ {1} \neq 0 \\ \big (y _ {2}, \pi / 2 \big) & \text {si} y _ {1} = 0 \text {et} y _ {2} > 0 \\ \big (- y _ {2}, - \pi / 2 \big) & \text {si} y _ {1} = 0 \text {et} y _ {2} <   0 \end{array} \right..
$$

On peut vérifier que cette application $f^{-1}$ est une application de classe $C^{1}$ sur V ce qui prouve que l'application f est un $C^{1}$ -difféomorphisme de U sur V. 

À l'instar des $\mathcal{C}^{1}$ -difféomorphismes, on peut définir les $\mathcal{C}^{q}$ -difféomorphismes : ce sont les applications bijectives de classe $\mathcal{C}^{q}$ ( $q \in \mathbb{N}^{*} \cup \{\infty\}$ ) dont la réciproque est aussi une application de classe $\mathcal{C}^{q}$ . 

DÉFINITION 10.15 Soient U et V deux ouverts de $\mathbb{R}^{n}$ et $q\in\mathbb{N}^{*}\cup\{\infty\}$ . On dit qu'une application f de U sur V est un $\mathcal{C}^{q}$ -difféomorphisme si f est bijective et si les applications f et $f^{-1}$ sont de classe $\mathcal{C}^{q}$ . 

Remarque Les applications continues (c'est-à-dire de classe $\mathcal{C}^{0}$ ) bijectives dont la réciproque est aussi continue sont appelées des homéomorphismes. L'étude des homéomorphismes est différente de celle que l'on va présenter ici pour les $\mathcal{C}^{q}$ -difféomorphisme où $q \in \mathbb{N}^{*} \cup \{\infty\}$ . Cette différence résulte principalement de la caractérisation qui sera donnée pour les $\mathcal{C}^{q}$ -difféomorphismes au théorème 10.4. 

D'un point de vue pratique, montrer qu'une application $f$ est un $\mathcal{C}^q$ -difféomorphisme à l'aide de la définition n'est en général pas simple. En effet, elle nécessite d'avoir une expression de la réciproque de $f$ . Celle-ci n'est pas toujours facile à expliciter. Le théorème suivant, que nous admettrons, permet de savoir si une application est un $\mathcal{C}^q$ -difféomorphisme sans avoir besoin d'exhiber sa réciproque. 

THÉORÈME 10.4 (Théorème d'inversion locale)
Soient U un ouvert de $\mathbb{R}^n$ , $f$ une application de $U$ dans $\mathbb{R}^n$ de classe $\mathcal{C}^q$ , $q \in \mathbb{N}^* \cup \{\infty\}$ , et $\mathbf{a} \in U$ . Si le jacobien de $f$ ne s'annule pas en $\mathbf{a}$ alors il existe un voisinage $U_{\mathbf{a}}$ de $\mathbf{a}$ dans $U$ tel que l'application $f$ soit un $\mathcal{C}^q$ -difféomorphisme de $U_{\mathbf{a}}$ sur son image $f(U_{\mathbf{a}})$ . 

Exemple Considérons à nouveau l'application f définie de $R^{2}$ dans $R^{2}$ par 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (x _ {1} \cos (x _ {2}), x _ {1} \sin (x _ {2})) \in \mathbb {R} ^ {2}
$$

et le point $\mathbf{a} = (1,1) \in \mathbb{R}^2$ . L'application $f$ est de classe $\mathcal{C}^\infty$ sur $\mathbb{R}^2$ et le jacobien $^{(58)}$ de $f$ en $\mathbf{a} = (1,1)$ vaut $\mathcal{J}_f(1,1) = 1 \neq 0$ . Le jacobien étant non nul, on peut appliquer le théorème d'inversion locale qui assure l'existence d'un voisinage $U_{\mathbf{a}}$ de $\mathbf{a}$ dans $\mathbb{R}^2$ sur lequel $f$ est un $\mathcal{C}^\infty$ -difféomorphisme. 

Le théorème d'inversion local permet de déterminer si une application est un difféomorphisme au voisinage d'un point donné. Le théorème suivant, que nous admettons également, permet avec une hypothèse supplémentaire de déterminer le voisinage « maximal » sur lequel l'application est un difféomorphisme. 

THÉORÈME 10.5 (Théorème d'inversion globale)
Soient U un ouvert de $\mathbb{R}^n$ , $q \in \mathbb{N}^* \cup \{\infty\}$ et f une application de U dans $\mathbb{R}^n$ . L'application $f: U \to f(U)$ est un $\mathcal{C}^q$ -difféomorphisme si et seulement si
1. l'application f est de classe $\mathcal{C}^q$ sur U,
2. l'application f est injective sur U,
3. le jacobien de f ne s'annule pas sur U. 

Exemple On peut ainsi compléter l'exemple précédent : on a montré, grâce au théorème d'inversion locale, que l'application 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (x _ {1} \cos (x _ {2}), x _ {1} \sin (x _ {2})) \in \mathbb {R} ^ {2}
$$

est un $C^{\infty}$ -difféomorphisme d'un voisinage $U_{a}$ de a = (1,1) sur $f(U_{\mathbf{a}})$ . En remarquant $^{(59)}$ que l'application f est injective sur l'ouvert $U = R_{+}^{*} \times ]0, 2\pi[$ et que sur cet ouvert, le jacobien de f ne s'annule pas $^{(60)}$ , on établit à l'aide du théorème d'inversion globale que f est un $C^{\infty}$ -difféomorphisme de U sur son image $f(U)$ de façon plus rapide qu'en ayant recours à la définition 10.15 comme dans l'exemple de la p. 663. 

D'un point de vue pratique, pour montrer qu'une application $f$ définie sur un ouvert $U$ de $\mathbb{R}^{n}$ et à valeurs dans un ouvert $V$ de $\mathbb{R}^{n}$ est un $\mathcal{C}^{q}$ -difféomorphisme, on vérifie que : 

- l'application $f$ est de classe $\mathcal{C}^q$ sur $U$ , 

- le jacobien de $f$ ne s'annule pas sur $U$ , 

- l'application $f$ est injective sur $U$ , 

- l'image de $U$ par $f$ est l'ouvert $V$ . 

Exercice 10.11 Considérons l'application de $\mathbb{R}^3$ dans $\mathbb{R}^3$ définie par 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto (x _ {1} \cos (x _ {2}) \sin (x _ {3}), x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {3})) \in \mathbb {R} ^ {3}.
$$

1 - Montrer que $f$ n'est pas un $\mathbf{C}^{1}$ -difféomorphisme de $\mathbb{R}^{3}$ sur $\mathbb{R}^{3}$ . 

2 - Montrer $^{(61)}$ que f est un C $^{1}$ -difféomorphisme de $R_{+}^{*}\times]0,2\pi[\times]-\frac{\pi}{2},\frac{\pi}{2}$ [sur son image. 

## 10.3.7 Changements de coordonnées

De nombreux problèmes physiques sont posés dans des domaines qui ne sont pas « adaptés » aux coordonnées cartésiennes. On utilise alors des « changements de coordonnées » pour exprimer mathématiquement ces problèmes dans des systèmes mieux adaptés où leur résolution s'en trouvera facilitée. Les changements de coordonnées les plus courants sont les changements en coordonnées polaires, en coordonnées cylindriques et en coordonnées sphériques. 

## Changement de coordonnées en polaire

La fonction de changement de coordonnées 

$$
\Phi : (r, \theta) \longmapsto (r \cos (\theta), r \sin (\theta))
$$

est un $\mathcal{C}^{\infty}$ -difféomorphisme de $U$ sur $V$ où 

$$
U = \mathbb {R} _ {+} ^ {*} \times ] 0, 2 \pi [ \quad \text {et} \quad V = \mathbb {R} ^ {2} \setminus \{(x, 0) \in \mathbb {R} ^ {2}; x \geqslant 0 \}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/0f311703687fc6163b877f058e6ddf65bed023ea166a18832d243f60b9299a9a.jpg)



Fig. 2 Illustration du changement de coordonnées en polaire


Considérons un ouvert $V' \subset V$ et une application $f$ de $V'$ dans $\mathbb{R}$ de classe $\mathcal{C}^q$ sur $V'$ avec $q \in \mathbb{N}^* \cup \{\infty\}$ . Pour tout $(x, y) \in V'$ , il existe un unique couple $(r, \theta)$ dans $U' = \Phi^{-1}(V')$ tel que $x = r \cos(\theta)$ et $y = r \sin(\theta)$ et 

$$
f (x, y) = f (r \cos (\theta), r \sin (\theta)) = g (r, \theta)
$$

où $g = f \circ \Phi$ . L'application $g$ est de classe $\mathcal{C}^q$ de $U'$ sur $f(V')$ . 

Remarque La fonction $\Phi$ est un $\mathcal{C}^{\infty}$ -difféomorphisme de $U$ sur $V$ . On peut aussi montrer que c'est un $\mathcal{C}^{\infty}$ -difféomorphisme de $U' = \mathbb{R}_{+}^{*} \times] - \pi, \pi[$ sur $V' = \mathbb{R}^{2} \setminus \{(x,0) \in \mathbb{R}^{2} ; x \leqslant 0\}$ . Ainsi, si l'application $f$ à laquelle on veut appliquer le changement de coordonnées n'est pas définie sur un ouvert de $V$ , mais sur un ouvert de $V'$ alors on pourra encore utiliser le même changement de coordonnées. 

Le principe du changement de coordonnées est de traduire toutes les informations connues sur l'application $g$ en informations sur l'application $f$ et inversement. Ainsi, les applications $\Phi$ et $\Phi^{-1}$ étant de classe $\mathcal{C}^{\infty}$ , d'après la proposition 10.13, pour tout $q \in \mathbb{N} \cup \{\infty\}$ , on a 

$$
g \in \mathcal {C} ^ {q} (U, \mathbb {R}) \quad \Longleftrightarrow \quad f \in \mathcal {C} ^ {q} (V, \mathbb {R}).
$$

On peut exprimer les dérivées partielles de l'application g en fonction des dérivées partielles de l'application f et inversement. Ainsi, les dérivées partielles de g s'expriment en fonction des dérivées partielles de f de la manière suivante : 

$$
\frac {\partial g}{\partial r} (r, \theta) = \cos (\theta) \frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta)) + \sin (\theta) \frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta))
$$

et 

$$
\frac {\partial g}{\partial \theta} (r, \theta) = - r \sin (\theta) \frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta)) + r \cos (\theta) \frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta)).
$$

On en déduit l'expression des dérivées partielles de $f$ en fonction des dérivées partielles de $g$ : 

$$
\frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta)) = \cos (\theta) \frac {\partial g}{\partial r} (r, \theta) - \frac {\sin (\theta)}{r} \frac {\partial g}{\partial \theta} (r, \theta)
$$

$$
\mathrm{et} \quad \frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta)) = \sin (\theta) \frac {\partial g}{\partial r} (r, \theta) + \frac {\cos (\theta)}{r} \frac {\partial g}{\partial \theta} (r, \theta).
$$

Par conséquent, le gradient de $f$ en fonction des dérivées partielles de $g$ a pour expression dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2})$ de $\mathbb{R}^{2}$ : 

$$
\nabla f (x, y) = \frac {\partial g}{\partial r} (r, \theta) (\cos (\theta) \mathbf {e} _ {1} + \sin (\theta) \mathbf {e} _ {2}) + \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta) (- \sin (\theta) \mathbf {e} _ {1} + \cos (\theta) \mathbf {e} _ {2}).
$$

Notons $\mathbf{e}_r = \cos(\theta) \mathbf{e}_1 + \sin(\theta) \mathbf{e}_2$ et $\mathbf{e}_{\theta} = -\sin(\theta) \mathbf{e}_1 + \cos(\theta) \mathbf{e}_2$ . On vérifie que $(\mathbf{e}_r, \mathbf{e}_{\theta})$ est une base de $\mathbb{R}^2$ et que cette base est orthonormée pour le produit scalaire usuel. Elle est appelée base des coordonnées polaires. Le gradient de $f$ dans cette base s'exprime sous la forme 

$$
\nabla f (x, y) = \frac {\partial g}{\partial r} (r, \theta) \mathbf {e} _ {r} + \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta) \mathbf {e} _ {\theta}.
$$

Autrement dit, dans la base des coordonnées polaires, l'opérateur gradient s'exprime sous la forme 

$$
\boxed {\nabla f (x, y) = \binom{\frac {\partial g}{\partial r} (r, \theta)}{\frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta)}.}
$$

On peut, sur le même principe, exprimer l'opérateur divergence en coordonnées polaires. Considérons une application F d'un ouvert $V'$ de V dans $R^{2}$ de classe $C^{q}$ , $q \in N^{*} \cup \{\infty\}$ . Pour tout $(x, y) \in V'$ il existe un unique couple $(r, \theta)$ dans $U' = \Phi^{-1}(V')$ tel que $x = r \cos(\theta)$ , $y = r \sin(\theta)$ et on a 

$$
\mathbf {F} (x, y) = \left(f _ {1} (r \cos (\theta), r \sin (\theta)), f _ {2} (r \cos (\theta), r \sin (\theta))\right) = \left(g _ {1} (r, \theta), g _ {2} (r, \theta)\right)
$$

où $g_1 = f_1 \circ \Phi$ et $g_2 = f_2 \circ \Phi$ sont les applications coordonnées de $\mathbf{G} = \mathbf{F} \circ \Phi$ dans la base canonique $(\mathbf{e}_1, \mathbf{e}_2)$ . L'application $\mathbf{G}$ est de classe $\mathcal{C}^q$ de $U'$ sur $\Phi(V')$ et la divergence de $\mathbf{F}$ s'exprime à l'aide des dérivées partielles premières de $\mathbf{G}$ de la façon suivante. 

$$
\begin{array}{l} \text {div} \mathbf {F} (x, y) = \frac {\partial f _ {1}}{\partial x} (x, y) + \frac {\partial f _ {2}}{\partial y} (x, y) \\ = \cos (\theta) \frac {\partial g _ {1}}{\partial r} (r, \theta) - \frac {\sin (\theta)}{r} \frac {\partial g _ {1}}{\partial \theta} (r, \theta) + \sin (\theta) \frac {\partial g _ {2}}{\partial r} (r, \theta) + \frac {\cos (\theta)}{r} \frac {\partial g _ {2}}{\partial \theta} (r, \theta). \end{array}
$$

Cette relation constitue l'expression de la divergence en coordonnées polaires dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2})$ de $R^{2}$ . Notons $g_{r}$ et $g_{\theta}$ les applications coordonnées de G dans la base des coordonnées polaires $(\mathbf{e}_{r},\mathbf{e}_{\theta})$ . On a 

$$
\begin{array}{r l} & {\mathbf {G} (r, \theta) = g _ {r} (r, \theta) \mathbf {e} _ {r} + g _ {\theta} (r, \theta) \mathbf {e} _ {\theta}} \\ & {\qquad = g _ {r} (r, \theta) (\cos (\theta) \mathbf {e} _ {1} + \sin (\theta) \mathbf {e} _ {2}) + g _ {\theta} (r, \theta) (- \sin (\theta) \mathbf {e} _ {1} + \cos (\theta) \mathbf {e} _ {2})} \\ & {\qquad = (g _ {r} (r, \theta) \cos (\theta) - g _ {\theta} (r, \theta) \sin (\theta)) \mathbf {e} _ {1} + (g _ {r} (r, \theta) \sin (\theta) + g _ {\theta} (r, \theta) \cos (\theta)) \mathbf {e} _ {2}.} \end{array}
$$

On en déduit que $g_1(r, \theta) = g_r \cos(\theta) - g_\theta \sin(\theta)$ et $g_2(r, \theta) = g_r \sin(\theta) + g_\theta \cos(\theta)$ . On a donc 

$$
\frac {\partial g _ {1}}{\partial r} (r, \theta) = \cos (\theta) \frac {\partial g _ {r}}{\partial r} (r, \theta) - \sin (\theta) \frac {\partial g _ {\theta}}{\partial r} (r, \theta),
$$

$$
\frac {\partial g _ {1}}{\partial \theta} (r, \theta) = - \sin (\theta) g _ {r} (r, \theta) + \cos (\theta) \frac {\partial g _ {r}}{\partial \theta} (r, \theta) + \cos (\theta) g _ {\theta} (r, \theta) - \sin (\theta) \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta),
$$

$$
\frac {\partial g _ {2}}{\partial r} (r, \theta) = \sin (\theta) \frac {\partial g _ {r}}{\partial r} (r, \theta) + \cos (\theta) \frac {\partial g _ {\theta}}{\partial r} (r, \theta),
$$

$$
\frac {\partial g _ {2}}{\partial \theta} (r, \theta) = \cos (\theta) g _ {r} (r, \theta) + \sin (\theta) \frac {\partial g _ {r}}{\partial \theta} (r, \theta) - \sin (\theta) g _ {\theta} (r, \theta) + \cos (\theta) \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta).
$$

On obtient donc en coordonnées polaires l'expression suivante de la divergence dans la base des coordonnées polaires : 

$$
\operatorname{div} \mathbf {F} (x, y) = \frac {1}{r} \frac {\partial g _ {r}}{\partial r} (r, \theta) + \frac {\partial g _ {r}}{\partial r} (r, \theta) + \frac {1}{r} \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta)
$$

$$
\boxed {\operatorname{div} \mathbf {F} (x, y) = \frac {1}{r} \frac {\partial (r g _ {r})}{\partial r} (r, \theta) + \frac {1}{r} \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta).}
$$

On peut déterminer l'expression du laplacien en coordonnées polaires dans la base des coordonnées polaires : pour une application $f$ d'un ouvert $V'$ de $V$ dans $\mathbb{R}$ de classe $\mathcal{C}^{2}$ on a 

$$
\Delta f (x, y) = \operatorname{div} \left(\nabla f (x, y)\right) = \operatorname{div} \left(\nabla g (r, \theta)\right) = \operatorname{div} \binom{\frac {\partial g}{\partial r} (r, \theta)}{\frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta)}
$$

$$
\boxed {\Delta f (x, y) = \frac {1}{r} \frac {\partial}{\partial r} \left(r \frac {\partial g}{\partial r} (r, \theta)\right) + \frac {1}{r ^ {2}} \frac {\partial^ {2} g}{\partial \theta^ {2}} (r, \theta).}
$$

Changement de coordonnées en cylindrique 

La fonction de changement de coordonnées 

$$
\Phi : (r, \theta , z) \longmapsto (r \cos (\theta), r \sin (\theta), z)
$$

est un $\mathcal{C}^{\infty}$ -difféomorphisme de l'ensemble $U = \mathbb{R}_{+}^{*} \times]0, 2\pi[\times\mathbb{R}$ sur l'ensemble $V = V_{1} \times \mathbb{R}$ où $V_{1} = \mathbb{R}^{2} \setminus \{(x,0) \in \mathbb{R}^{2}; x \geqslant 0\}$ . 

Considérons une application $f$ définie sur un ouvert $V'$ de $V$ , à valeurs dans $\mathbb{R}$ et de classe $\mathcal{C}^q$ sur $V'$ avec $q \in \mathbb{N}^* \cup \{\infty\}$ . Pour tout $(x, y, z) \in V'$ , il existe un unique couple de réels $(r, \theta)$ tel que $(r, \theta, z) \in U' = \Phi^{-1}(V')$ , $x = r \cos(\theta)$ , $y = r \sin(\theta)$ et 

$$
f (x, y, z) = f (r \cos (\theta), r \sin (\theta), z) = g (r, \theta , z)
$$

où $g = f \circ \Phi$ . L'application $g$ est de classe $\mathcal{C}^q$ de $U'$ sur $f(V')$ . 

Le principe du changement de coordonnées est de traduire toutes les informations connues sur l'application $g$ en informations sur l'application $f$ et in-versement. Ainsi, les applications $\Phi$ et $\Phi^{-1}$ étant de classe $C^\infty$ , d'après la proposition 10.13, pour tout $q \in \mathbb{N} \cup \{\infty\}$ , on a 

$$
g \in \mathcal {C} ^ {q} (U, \mathbb {R}) \quad \Longleftrightarrow \quad f \in \mathcal {C} ^ {q} (V, \mathbb {R}).
$$

On peut exprimer les dérivées partielles de l'application g en fonction des dérivées partielles de l'application f et inversement. Ainsi, les dérivées partielles de g s'expriment en fonction des dérivées partielles de f de la manière suivante : 

$$
\begin{array}{r l} & {\frac {\partial g}{\partial r} (r, \theta , z) = \cos (\theta) \frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta), z) + \sin (\theta) \frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta), z),} \\ & {\frac {\partial g}{\partial \theta} (r, \theta , z) = - r \sin (\theta) \frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta), z) + r \cos (\theta) \frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta), z),} \\ & {\frac {\partial g}{\partial z} (r, \theta , z) = \frac {\partial f}{\partial z} (r \cos (\theta), r \sin (\theta), z).} \end{array}
$$

On en déduit l'expression des dérivées partielles de $f$ en fonction des dérivées partielles de $g$ : 

$$
\frac {\partial f}{\partial x} (r \cos (\theta), r \sin (\theta), z) = \cos (\theta) \frac {\partial g}{\partial r} (r, \theta , z) - \frac {1}{r} \sin (\theta) \frac {\partial g}{\partial \theta} (r, \theta , z),
$$

$$
\frac {\partial f}{\partial y} (r \cos (\theta), r \sin (\theta), z) = \sin (\theta) \frac {\partial g}{\partial r} (r, \theta , z) + \frac {1}{r} \cos (\theta) \frac {\partial g}{\partial \theta} (r, \theta , z),
$$

$$
\frac {\partial f}{\partial z} (r \cos (\theta), r \sin (\theta), z) = \frac {\partial g}{\partial z} (r, \theta , z).
$$

Ainsi, on exprime le gradient de $f$ en fonction des dérivées partielles de $g$ dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2},\mathbf{e}_{3})$ de $\mathbb{R}^{3}$ : 

$$
\begin{array}{r l} & {\nabla f (x, y, z) = \frac {\partial g}{\partial r} (r, \theta , z) (\cos (\theta) \mathbf {e} _ {1} + \sin (\theta) \mathbf {e} _ {2})} \\ & {\qquad + \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta , z) (- \sin (\theta) \mathbf {e} _ {1} + \cos (\theta) \mathbf {e} _ {2}) + \frac {\partial g}{\partial z} (r, \theta , z) \mathbf {e} _ {3}.} \end{array}
$$

Notons $\mathbf{e}_{r} = \cos(\theta) \mathbf{e}_{1} + \sin(\theta) \mathbf{e}_{2}, \mathbf{e}_{\theta} = -\sin(\theta) \mathbf{e}_{1} + \cos(\theta) \mathbf{e}_{2}$ et $e_{z} = e_{3}$ . On vérifie que $(\mathbf{e}_{r}, \mathbf{e}_{\theta}, \mathbf{e}_{z})$ est une base de $R^{3}$ et que cette base est orthonormée. Elle est appelée base des coordonnées cylindriques. Le gradient de f dans cette base s'exprime sous la forme 

$$
\nabla f (x, y, z) = \frac {\partial g}{\partial r} (r, \theta , z) \mathbf {e} _ {r} + \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta , z) \mathbf {e} _ {\theta} + \frac {\partial g}{\partial z} (r, \theta , z) \mathbf {e} _ {z}.
$$

Autrement dit, dans la base des coordonnées cylindriques, l'opérateur gradient s'exprime sous la forme 

$$
\boxed {\nabla f (x, y, z) = \left( \begin{array}{c} \frac {\partial g}{\partial r} (r, \theta , z) \\ \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta , z) \\ \frac {\partial g}{\partial z} (r, \theta , z) \end{array} \right).}
$$

On peut, sur le même principe, exprimer l'opérateur divergence en coordonnées cylindriques. Considérons une application $\mathbf{F}$ d'un ouvert $V'$ de $V$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^q$ , $q \in \mathbb{N}^* \cup \{\infty\}$ . Pour tout $(x, y, z) \in V'$ il existe un unique couple de réels $(r, \theta)$ tel que $(r, \theta, z) \in U' = \Phi^{-1}(V')$ , $x = r \cos(\theta)$ , $y = r \sin(\theta)$ et 

$$
\mathbf {F} (x, y, z) = \left(g _ {1} (r, \theta , z), g _ {2} (r, \theta , z), g _ {3} (r, \theta , z)\right)
$$

où $g_1 = f_1 \circ \Phi$ , $g_2 = f_2 \circ \Phi$ et $g_3 = f_3 \circ \Phi$ sont les applications coordonnées de $\mathbf{G} = \mathbf{F} \circ \Phi$ dans la base canonique $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ . L'application $\mathbf{G}$ est de classe $\mathcal{C}^q$ de $U'$ sur $\Phi(V')$ et la divergence de $\mathbf{F}$ s'exprime à l'aide des dérivées partielles premières de $\mathbf{G}$ de la façon suivante. 

$$
\begin{array}{r c l} \operatorname{div} \mathbf {F} (x, y, z) & = & \frac {\partial f _ {1}}{\partial x} (x, y, z) + \frac {\partial f _ {2}}{\partial y} (x, y, z) + \frac {\partial f _ {3}}{\partial z} (x, y, z) \\ & = & \cos (\theta) \frac {\partial g _ {1}}{\partial r} (r, \theta , z) - \frac {\sin (\theta)}{r} \frac {\partial g _ {1}}{\partial \theta} (r, \theta , z) \\ & & + \sin (\theta) \frac {\partial g _ {2}}{\partial r} (r, \theta , z) + \frac {\cos (\theta)}{r} \frac {\partial g _ {2}}{\partial \theta} (r, \theta , z) + \frac {\partial g _ {3}}{\partial z} (r, \theta , z). \end{array} \tag {1}\tag{18}
$$

Cette expression constitue l'expression de la divergence en coordonnées cylindriques dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2},\mathbf{e}_{3})$ de $R^{3}$ . Notons $g_{r}, g_{\theta}$ et $g_{z}$ les applications coordonnées de G dans la base des coordonnées cylindriques $(\mathbf{e}_{r},\mathbf{e}_{\theta},\mathbf{e}_{z})$ . On a 

$$
\begin{array}{r l} & {\mathbf {G} (r, \theta , z) = g _ {r} (r, \theta , z) \mathbf {e} _ {r} + g _ {\theta} (r, \theta , z) \mathbf {e} _ {\theta} + g _ {z} (r, \theta , z) \mathbf {e} _ {z}} \\ & {\qquad = g _ {r} (r, \theta , z) (\cos (\theta) \mathbf {e} _ {1} + \sin (\theta) \mathbf {e} _ {2})} \\ & {\qquad \qquad + g _ {\theta} (r, \theta , z) (- \sin (\theta) \mathbf {e} _ {1} + \cos (\theta) \mathbf {e} _ {2}) + g _ {z} (r, \theta , z) \mathbf {e} _ {3}} \\ & {\qquad = (g _ {r} (r, \theta , z) \cos (\theta) - g _ {\theta} (r, \theta , z) \sin (\theta)) \mathbf {e} _ {1}} \\ & {\qquad \qquad + (g _ {r} (r, \theta , z) \sin (\theta) + g _ {\theta} (r, \theta , z) \cos (\theta)) \mathbf {e} _ {2} + g _ {z} (r, \theta , z) \mathbf {e} _ {3}.} \end{array}
$$

On en déduit que $g_1(r, \theta, z) = g_r(r, \theta, z) \cos(\theta) - g_\theta(r, \theta, z) \sin(\theta)$ , que $g_2(r, \theta, z) = g_r(r, \theta, z) \sin(\theta) + g_\theta(r, \theta, z) \cos(\theta)$ et que $g_3(r, \theta, z) = g_z(r, \theta, z)$ . On a donc 

$$
\begin{array}{r l} & {\frac {\partial g _ {1}}{\partial r} (r, \theta , z) = \cos (\theta) \frac {\partial g _ {r}}{\partial r} (r, \theta , z) - \sin (\theta) \frac {\partial g _ {\theta}}{\partial r} (r, \theta , z),} \\ & {\frac {\partial g _ {1}}{\partial \theta} (r, \theta , z) = - \sin (\theta) g _ {r} (r, \theta , z) + \cos (\theta) \frac {\partial g _ {r}}{\partial \theta} (r, \theta , z) + \cos (\theta) g _ {\theta} (r, \theta , z)} \\ & {- \sin (\theta) \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta , z),} \end{array}
$$

$$
\begin{array}{r l} & {\frac {\partial g _ {2}}{\partial r} (r, \theta , z) = \sin (\theta) \frac {\partial g _ {r}}{\partial r} (r, \theta , z) + \cos (\theta) \frac {\partial g _ {\theta}}{\partial r} (r, \theta , z),} \\ & {\frac {\partial g _ {2}}{\partial \theta} (r, \theta , z) = \cos (\theta) g _ {r} (r, \theta , z) + \sin (\theta) \frac {\partial g _ {r}}{\partial \theta} (r, \theta , z) - \sin (\theta) g _ {\theta} (r, \theta , z)} \\ & {\qquad + \cos (\theta) \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta , z),} \end{array}
$$

et 

$$
\frac {\partial g _ {1}}{\partial z} (r, \theta , z) = 0, \quad \frac {\partial g _ {2}}{\partial z} (r, \theta , z) = 0.
$$

De plus, 

$$
\frac {\partial g _ {3}}{\partial r} (r, \theta , z) = 0, \quad \frac {\partial g _ {3}}{\partial \theta} (r, \theta , z) = 0 \quad \text { et } \quad \frac {\partial g _ {3}}{\partial z} (r, \theta , z) = \frac {\partial g _ {z}}{\partial z} (r, \theta , z).
$$

De l'équation (18), on déduit l'expression en coordonnées cylindriques de la divergence dans la base des coordonnées cylindriques : 

$$
\operatorname{div} \mathbf {F} (x, y, z) = \frac {1}{r} \frac {\partial g _ {r}}{\partial r} (r, \theta , z) + \frac {\partial g _ {r}}{\partial r} (r, \theta , z) + \frac {1}{r} \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta , z) + \frac {\partial g _ {z}}{\partial z} (r, \theta , z),
$$

ce que l'on peut encore écrire : 

$$
\left| \operatorname{div} \mathbf {F} (x, y, z) = \frac {1}{r} \frac {\partial (r g _ {r})}{\partial r} (r, \theta , z) + \frac {1}{r} \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta , z) + \frac {\partial g _ {z}}{\partial z} (r, \theta , z). \right|
$$

On peut aussi déterminer l'expression du laplacien en coordonnées cylindriques dans la base des coordonnées cylindriques : pour une application $f$ d'un ouvert $V'$ de $V$ dans $\mathbb{R}$ de classe $\mathcal{C}^2$ , on a 

$$
\Delta f (x, y, z) = \operatorname{div} \left(\nabla f (x, y, z)\right) = \operatorname{div} \left(\nabla g (r, \theta , z)\right) = \operatorname{div} \left( \begin{array}{c} \frac {\partial g}{\partial r} (r, \theta , z) \\ \frac {1}{r} \frac {\partial g}{\partial \theta} (r, \theta , z) \\ \frac {\partial g}{\partial z} (r, \theta , z). \end{array} \right).
$$

On en déduit que 

$$
\boxed {\Delta f (x, y, z) = \frac {1}{r} \frac {\partial}{\partial r} \left(r \frac {\partial g}{\partial r} (r, \theta , z)\right) + \frac {1}{r ^ {2}} \frac {\partial^ {2} g}{\partial \theta^ {2}} (r, \theta , z) + \frac {\partial^ {2} g}{\partial z ^ {2}} (r, \theta , z).}
$$

Changement de coordonnées en sphérique 

La fonction de changement de coordonnées 

$$
\Phi : (r, \theta , \psi) \longmapsto (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))
$$

est un $\mathcal{C}^{\infty}$ -difféomorphisme de l'ensemble $U = \mathbb{R}_{+}^{*} \times]0, 2\pi[\times] - \pi/2, \pi/2[$ sur l'ensemble $V = \mathbb{R}^{3} \setminus \{(x, 0, z) \in \mathbb{R}^{3} ; x \geqslant 0\}$ . 

Considérons une application $f$ définie sur un ouvert $V'$ inclus dans $V$ , à valeurs dans $\mathbb{R}$ et de classe $\mathcal{C}^q$ sur $V'$ avec $q \in \mathbb{N}^* \cup \{\infty\}$ . Pour tout $(x, y, z) \in V'$ il existe un unique triplet $(r, \theta, \psi) \in U' = \Phi^{-1}(V')$ tel que $x = r \cos(\theta) \sin(\psi)$ , $y = r \sin(\theta) \sin(\psi)$ , $z = r \cos(\psi)$ et 

$$
f (x, y, z) = f (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)) = g (r, \theta , \psi)
$$

où $g = f \circ \Phi$ . L'application $g$ est de classe $C^q$ de $U'$ sur $f(V')$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/a952efae18dfe1db5f0a833e339f8d395f1abd0ae8679b966e2759909ebd1240.jpg)



Fig. 3 Illustration du changement de coordonnées en sphérique.


Le principe du changement de coordonnées est de traduire toutes les informations connues sur l'application g en informations sur l'application f et inversement. Ainsi, les applications $\Phi$ et $\Phi^{-1}$ étant de classe $C^{\infty}$ , d'après la proposition 10.13, pour tout $q \in N \cup \{\infty\}$ , on a 

$$
g \in \mathcal {C} ^ {q} (U, \mathbb {R}) \quad \Longleftrightarrow \quad f \in \mathcal {C} ^ {q} (V, \mathbb {R}).
$$

On peut exprimer les dérivées partielles de l'application g en fonction des dérivées partielles de l'application f et inversement. Ainsi, les dérivées partielles de g s'expriment en fonction des dérivées partielles de f de la manière suivante : 

$$
\begin{array}{r l} & {\frac {\partial g}{\partial r} (r, \theta , \psi) = \cos (\theta) \sin (\psi) \frac {\partial f}{\partial x} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))} \\ & {\qquad + \sin (\theta) \sin (\psi) \frac {\partial f}{\partial y} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))} \\ & {\qquad + \cos (\psi) \frac {\partial f}{\partial z} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)),} \\ & {\frac {\partial g}{\partial \theta} (r, \theta , \psi) = - r \sin (\theta) \sin (\psi) \frac {\partial f}{\partial x} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))} \\ & {\qquad + r \cos (\theta) \sin (\psi) \frac {\partial f}{\partial y} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)),} \\ & {\frac {\partial g}{\partial \psi} (r, \theta , \psi) = r \cos (\theta) \cos (\psi) \frac {\partial f}{\partial x} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))} \\ & {\qquad + r \sin (\theta) \cos (\psi) \frac {\partial f}{\partial y} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi))} \\ & {\qquad - r \sin (\psi) \frac {\partial f}{\partial z} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)).} \end{array}
$$

On en déduit l'expression suivante des dérivées partielles de $f$ en fonction des dérivées partielles de $g$ : 

$$
\begin{array}{r l} & {\frac {\partial f}{\partial x} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)) =} \\ & {\cos (\theta) \sin (\psi) \frac {\partial g}{\partial r} (r, \theta , \psi) - \frac {\sin (\theta)}{r \sin (\psi)} \frac {\partial g}{\partial \theta} (r, \theta , \psi) + \frac {1}{r} \cos (\theta) \cos (\psi) \frac {\partial g}{\partial \psi} (r, \theta , \psi),} \\ & {\frac {\partial f}{\partial y} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)) =} \\ & {\sin (\theta) \sin (\psi) \frac {\partial g}{\partial r} (r, \theta , \psi) + \frac {\cos (\theta)}{r \sin (\psi)} \frac {\partial g}{\partial \theta} (r, \theta , \psi) + \frac {1}{r} \sin (\theta) \cos (\psi) \frac {\partial g}{\partial \psi} (r, \theta , \psi),} \\ & {\frac {\partial f}{\partial z} (r \cos (\theta) \sin (\psi), r \sin (\theta) \sin (\psi), r \cos (\psi)) =} \\ & {\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \cos (\psi) \frac {\partial g}{\partial r} (r, \theta , \psi) - \frac {1}{r} \sin (\psi) \frac {\partial g}{\partial \psi} (r, \theta , \psi).} \end{array}
$$

On définit les vecteurs $e_{r}$ , $e_{\theta}$ et $e_{\psi}$ de la façon suivante : 

$$
\begin{array}{r l} & {\mathbf {e} _ {r} = \cos (\theta) \sin (\psi) \mathbf {e} _ {1} + \sin (\theta) \sin (\psi) \mathbf {e} _ {2} + \cos (\psi) \mathbf {e} _ {3},} \\ & {\mathbf {e} _ {\theta} = - \sin (\theta) \mathbf {e} _ {1} + \cos (\theta) \mathbf {e} _ {2},} \\ & {\mathbf {e} _ {\psi} = \cos (\theta) \cos (\psi) \mathbf {e} _ {1} + \sin (\theta) \cos (\psi) \mathbf {e} _ {2} - \sin (\psi) \mathbf {e} _ {3}.} \end{array}
$$

On vérifie que $(\mathbf{e}_{r},\mathbf{e}_{\theta},\mathbf{e}_{\psi})$ est une base de $R^{3}$ et que cette base est orthonormée. Elle est appelée base des coordonnées sphériques. Le gradient de f dans cette base s'exprime sous la forme 

$$
\nabla f (x, y, z) = \frac {\partial g}{\partial r} (r, \theta , \psi) \mathbf {e} _ {r} + \frac {1}{r \sin (\psi)} \frac {\partial g}{\partial \theta} (r, \theta , \psi) \mathbf {e} _ {\theta} + \frac {1}{r} \frac {\partial g}{\partial \psi} (r, \theta , \psi) \mathbf {e} _ {\psi}.
$$

Autrement dit, dans la base des coordonnées sphériques, l'opérateur gradient s'exprime sous la forme 

$$
\nabla f (x, y, z) = \left( \begin{array}{c} \frac {\partial g}{\partial r} (r, \theta , \psi) \\ \frac {1}{r \sin (\psi)} \frac {\partial g}{\partial \theta} (r, \theta , \psi) \\ \frac {1}{r} \frac {\partial g}{\partial \psi} (r, \theta , \psi) \end{array} \right).
$$

On peut, sur le même principe, exprimer l'opérateur divergence en coordonnées sphériques. Considérons une application $\mathbf{F}$ d'un ouvert $V'$ de $V$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^q$ , $q \in \mathbb{N}^* \cup \{\infty\}$ . Pour tout $(x, y, z) \in V'$ , il existe un unique triplet $(r, \theta, \psi) \in U' = \Phi^{-1}(V')$ tel que $x = r \cos(\theta) \sin(\psi)$ , $y = r \sin(\theta) \sin(\psi)$ , $z = r \cos(\psi)$ et 

$$
\mathbf {F} (x, y, z) = \left(g _ {1} (r, \theta , \psi), g _ {2} (r, \theta , \psi), g _ {3} (r, \theta , \psi)\right)
$$

où $g_1 = f_1 \circ \Phi$ , $g_2 = f_2 \circ \Phi$ et $g_3 = f_3 \circ \Phi$ sont les applications coordonnées de $\mathbf{G} = \mathbf{F} \circ \Phi$ dans la base canonique $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ . L'application $\mathbf{G}$ est de classe $\mathcal{C}^q$ de $U'$ sur $\Phi(V')$ et la divergence de $\mathbf{F}$ donnée par 

$$
\operatorname{div} \mathbf {F} (x, y, z) = \frac {\partial f _ {1}}{\partial x} (x, y, z) + \frac {\partial f _ {2}}{\partial y} (x, y, z) + \frac {\partial f _ {3}}{\partial z} (x, y, z)
$$

s'exprime à l'aide des dérivées partielles premières de G de la façon suivante : 

$$
\begin{array}{r l} \operatorname{div} \mathbf {F} (x, y, z) = & \cos (\theta) \sin (\psi) \frac {\partial g _ {1}}{\partial r} (r, \theta , \psi) - \frac {\sin (\theta)}{r \sin (\psi)} \frac {\partial g _ {1}}{\partial \theta} (r, \theta , \psi) \\ & + \frac {1}{r} \cos (\theta) \cos (\psi) \frac {\partial g _ {1}}{\partial \psi} (r, \theta , \psi) + \sin (\theta) \sin (\psi) \frac {\partial g _ {2}}{\partial r} (r, \theta , \psi) \\ & + \frac {\cos (\theta)}{r \sin (\psi)} \frac {\partial g _ {2}}{\partial \theta} (r, \theta , \psi) + \frac {1}{r} \sin (\theta) \cos (\psi) \frac {\partial g _ {2}}{\partial \psi} (r, \theta , \psi) \\ & + \cos (\psi) \frac {\partial g _ {3}}{\partial r} (r, \theta , \psi) - \frac {1}{r} \sin (\psi) \frac {\partial g _ {3}}{\partial \psi} (r, \theta , \psi). \end{array}\tag{19}
$$

Cette expression constitue l'expression de la divergence en coordonnées sphériques dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2},\mathbf{e}_{3})$ de $R^{3}$ . Notons $g_{r}$ , $g_{\theta}$ et $g_{\psi}$ les composantes de G dans la base des coordonnées sphériques $(\mathbf{e}_{r},\mathbf{e}_{\theta},\mathbf{e}_{\psi})$ . On a $^{(62)}$ 

$$
\begin{array}{r l} & {\mathbf {G} = g _ {r} \mathbf {e} _ {r} + g _ {\theta} \mathbf {e} _ {\theta} + g _ {\psi} \mathbf {e} _ {\psi}} \\ & {\qquad = (g _ {r} \cos (\theta) \sin (\psi) - g _ {\theta} \sin (\theta) + g _ {\psi} \cos (\theta) \cos (\psi)) \mathbf {e} _ {1}} \\ & {+ (g _ {r} \sin (\theta) \sin (\psi) + g _ {\theta} \cos (\theta) + g _ {\psi} \sin (\theta) \cos (\psi)) \mathbf {e} _ {2} + (g _ {r} \cos (\psi) - g _ {\psi} \sin (\psi)) \mathbf {e} _ {3}.} \end{array}
$$

On en déduit que 

$$
\begin{array}{l} g _ {1} (r, \theta , \psi) = g _ {r} (r, \theta , \psi) \cos (\theta) \sin (\psi) - g _ {\theta} (r, \theta , \psi) \sin (\theta) + g _ {\psi} (r, \theta , \psi) \cos (\theta) \cos (\psi) \\ g _ {2} (r, \theta , \psi) = g _ {r} (r, \theta , \psi) \sin (\theta) \sin (\psi) + g _ {\theta} (r, \theta , \psi) \cos (\theta) + g _ {\psi} (r, \theta , \psi) \sin (\theta) \cos (\psi) \\ g _ {3} (r, \theta , \psi) = g _ {r} (r, \theta , \psi) \cos (\psi) - g _ {\psi} (r, \theta , \psi) \sin (\psi) \end{array}
$$

On peut exprimer les dérivées partielles des applications $g_1$ , $g_2$ et $g_3$ et par conséquent obtenir à partir de l'équation (19) l'expression en coordonnées sphériques de la divergence dans la base des coordonnées sphériques : 

$$
\boxed { \begin{array}{c} \operatorname{div} \mathbf {F} (x, y, z) = \frac {1}{r ^ {2}} \frac {\partial (r ^ {2} g _ {r})}{\partial r} (r, \theta , \psi) + \frac {1}{r \sin (\psi)} \frac {\partial g _ {\theta}}{\partial \theta} (r, \theta , \psi) \\ \qquad \qquad + \frac {1}{r \sin (\psi)} \frac {\partial (\sin (\psi) g _ {\psi})}{\partial \psi} (r, \theta , \psi). \end{array} }
$$

On peut déterminer l'expression du laplacien en coordonnées sphériques dans la base des coordonnées sphériques : pour une application $f$ d'un ouvert $V'$ de $V$ dans $\mathbb{R}$ de classe $\mathcal{C}^{2}$ on a 

$$
\Delta f (x, y, z) = \operatorname{div} (\nabla f (x, y, \psi)) = \operatorname{div} (\nabla g (r, \theta , \psi)).
$$

D'après les relations obtenues pour le gradient et la divergence en coordonnées sphériques, on en déduit que : 

$$
\boxed { \begin{array}{c} \Delta f (x, y, z) = \frac {1}{r ^ {2}} \frac {\partial}{\partial r} \left(r ^ {2} \frac {\partial g}{\partial r} (r, \theta , \psi)\right) + \frac {1}{r ^ {2} \sin^ {2} (\psi)} \frac {\partial^ {2} g}{\partial \theta^ {2}} (r, \theta , \psi) \\ + \frac {1}{r \sin (\psi)} \frac {\partial}{\partial \psi} \left(\frac {\sin (\psi)}{r} \frac {\partial g}{\partial \psi} (r, \theta , \psi)\right). \end{array} }
$$

Application : comportement de la pression dans un coin 

La pression $p$ d'un fluide newtonien, comme par exemple de l'eau, dans un domaine $\Omega\subset\mathbb{R}^{2}$ est régie par l'équation 

$$
\Delta p = 0 \quad \mathrm{dans} \Omega\tag{20}
$$

à laquelle on adjoint des conditions au bord $\partial\Omega$ du domaine, par exemple $^{(63)}$ 

$$
\frac {\partial p}{\partial n} = 0 \quad \text { sur } \partial \Omega .\tag{21}
$$

Pour résoudre ces équations dans le cas où le domaine $\Omega$ présente un coin caractérisé par un angle $\alpha\in]0,\pi[$ comme représenté sur la figure ci-contre, il peut être utile d'écrire les équations (20) et (21) en coordonnées polaires, en prenant comme origine le sommet du coin : $p(x,y)=q(r,\theta)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/02a95fe0201fedf50bbee0572842ca28c5ecf10960558672d58fd81f5aa9a763.jpg)


Les équations (20) et (21) sont équivalentes aux équations suivantes 

$$
\left\{ \begin{array}{l l} \frac {\partial}{\partial r} \left(r \frac {\partial q}{\partial r} (r, \theta)\right) + \frac {1}{r} \frac {\partial^ {2} q}{\partial \theta^ {2}} (r, \theta) = 0 & \forall (r, \theta) \in ] 0, + \infty [ \times ] - \alpha , \alpha [ \\ \frac {\partial q}{\partial \theta} (r, \theta) = 0 & \forall (r, \theta) \in ] 0, + \infty [ \times \{- \alpha , \alpha \} \end{array} \right.\tag{22}
$$

Afin de connaître le comportement de la pression au voisinage du coin, déterminons le plus petit réel m > 0 pour lequel il existe une solution de la forme 

$$
q (r, \theta) = r ^ {m} \varphi (\theta) \quad \text { avec } \varphi \in \mathcal {C} ^ {\infty} (] - \alpha , \alpha [, \mathbb {R}).
$$

En utilisant les équations (22), on en déduit que $\varphi$ doit vérifier 

$$
\left\{ \begin{array}{l} \varphi^ {\prime \prime} (\theta) + m ^ {2} \varphi (\theta) = 0 \quad \text {pour} \theta \in ] - \alpha , \alpha [, \\ \varphi^ {\prime} (- \alpha) = 0 \quad \text {et} \quad \varphi^ {\prime} (\alpha) = 0. \end{array} \right.\tag{23}
$$

Les solutions de cette équation différentielle linéaire du second ordre à coefficients constants $^{(64)}$ sont de la forme $\varphi(\theta)=A\sin(m\theta)+B\cos(m\theta)$ où A et B sont deux constantes réelles. On montre aisément qu'une telle application $\varphi$ satisfaisant aux conditions $\varphi'(-\alpha)=0$ et $\varphi'(\alpha)=0$ est nécessairement de la forme 

$$
\varphi (\theta) = A \sin (m \theta), \quad m = \frac {k \pi}{\alpha} \quad \text { avec } A \in \mathbb {R} \text { et } k \in \mathbb {Z},
$$

ou bien de la forme 

$$
\varphi (\theta) = B \cos (m \theta), \quad m = \frac {\pi}{2 \alpha} + \frac {k \pi}{\alpha} \quad \text { avec } B \in \mathbb {R} \text { et } k \in \mathbb {Z}.
$$

Ainsi, le plus petit réel m > 0 qui convient vaut 

$$
m = \frac {\pi}{2 \alpha}.
$$

En particulier, lorsque $\alpha = 3\pi/4$ , le réel $m$ correspondant vaut $m = 2/3$ alors que lorsque $\alpha = \pi/4$ on obtient $m = 2$ . Les comportements obtenus pour la pression au voisinage du coin dans ces deux cas sont décrits sur la figure 4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/e7c17a480c3fb025196d5984a9787b837fe35b7630d9c57598c69574640cf327.jpg)



Fig. 4 Pression au voisinage d'un coin sortant (à gauche) et d'un coin rentrant (à droite).


## 10.4 Inégalité des accroissements finis ; formules de Taylor

## 10.4.1 Inégalité des accroissements finis

Pour les fonctions réelles de la variable réelle, le théorème des accroissements finis $^{(65)}$ exprime le fait que, pour tous réels a et b, si f est continue sur [a, b] et dérivable sur ]a, b[ alors on a une égalité de la forme 

$$
f (b) - f (a) = f ^ {\prime} (c) (b - a)\tag{24}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/98a0dfe7360d971149d01342cb35dc57e72dcc6b31d9467eef42c2c5ede5c3c1.jpg)



Fig. 5 Ensemble non convexe et ensemble convexe.


où c est un réel compris strictement entre a et b. Pour les fonctions de la variable complexe, un résultat analogue ${}^{(66)}$ a été démontré où l'égalité dans la relation (24) « devient » une inégalité. Pour des fonctions de $R^{n}$ dans $R^{p}$ , le théorème des accroissements finis s'exprime également sous forme d'une inégalité. Nous allons, dans un premier temps, définir la notion de segment [a, b] dans $R^{n}$ . 

DÉFINITION 10.16 Soient a et b sont deux éléments de l'espace vectoriel $\mathbb{R}^{n}$ . On appelle segment d'extrémités a et b l'ensemble noté [a, b] défini par 

$$
[ \mathbf {a}, \mathbf {b} ] = \left\{\mathbf {c} \in \mathbb {R} ^ {n}; \exists t \in [ 0, 1 ] \quad \mathbf {c} = t \mathbf {a} + (1 - t) \mathbf {b} \right\}.
$$

Un sous-ensemble $X$ de $\mathbb{R}^n$ est dit convexe si 

$$
\forall (\mathbf {a}, \mathbf {b}) \in X ^ {2} [ \mathbf {a}, \mathbf {b} ] \subset X.
$$

## Exemples

1. La boule unité de l'espace euclidien $\mathbb{R}^2$ , c'est-à-dire l'ensemble défini par $\{(x_1, x_2) \in \mathbb{R}^2; x_1^2 + x_2^2 < 1\}$ est un sous-ensemble convexe de $\mathbb{R}^2$ . Plus généralement, toute boule d'un espace vectoriel normé $(E, \| \cdot \|)$ est convexe. En effet, notons $B = \{\mathbf{x} \in E; \| \mathbf{x} \| < 1\}$ la boule ouverte $^{(67)}$ de centre $\mathbf{0}_E$ et de rayon 1 de l'espace vectoriel $(E, \| \cdot \|)$ . Si $\mathbf{a}$ et $\mathbf{b}$ sont deux éléments de $B$ alors pour tout $t \in [0,1]$ on a 

$$
\left\| t \mathbf {a} + (1 - t) \mathbf {b} \right\| \leqslant t \| \mathbf {a} \| + (1 - t) \| \mathbf {b} \| <   t + (1 - t) = 1.
$$

Ainsi, le segment $[a,b]$ est inclus dans la boule B. Ceci étant vrai pour tout couple $(a,b)\in B^{2}$ , on en conclut que la boule B est convexe. 

2. L'ensemble $\{(x_1, x_2) \in \mathbb{R}^2; x_1^2 - x_2^2 < 1\}$ n'est pas un ensemble convexe. En effet, les deux vecteurs $\mathbf{a} = (2, 2)$ et $\mathbf{b} = (2, -2)$ appartiennent à cet ensemble alors que le milieu du segment $[\mathbf{a}, \mathbf{b}]$ , c'est-à-dire le point $\mathbf{c} = t\mathbf{a} + (1 - t)\mathbf{b}$ avec $t = 1/2$ n'appartient pas à cet ensemble. 

THEORÈME 10.6 (Inégalité des accroissements finis)
Soient f une application définie sur un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^p$ de classe $C^1$ et K un sous-ensemble fermé et borné de U. Pour tout $(\mathbf{a},\mathbf{b})\in K^2$ on a $[\mathbf{a},\mathbf{b}]\subset K\quad \Longrightarrow \quad \| f(\mathbf{b}) - f(\mathbf{a})\|_{\mathbb{R}^p}\leqslant M_K\| \mathbf{b} - \mathbf{a}\|_{\mathbb{R}^n},$ où $M_K = \sup_{\mathbf{x}\in K}\| \mathrm{d}f_{\mathbf{x}}\|_{\mathcal{L}(\mathbb{R}^n,\mathbb{R}^p)}.$ 

Démonstration Tout d'abord, on peut noter que $f$ est de classe $\mathcal{C}^{1}$ donc $df$ est continue ce qui justifie que $M_{K} = \sup_{\mathbf{x} \in K} \| \mathrm{d}f_{\mathbf{x}}\|_{\mathcal{L}(\mathbb{R}^{n}, \mathbb{R}^{p})}$ existe $^{(68)}$ . 

Soient a et b deux éléments de K tels que $[a,b]\subset K$ et soit $\varphi$ l'application définie par $^{(69)}$ 

$$
\begin{array}{c} \varphi : [ 0, 1 ] \longrightarrow \mathbb {R} ^ {p} \\ t \longmapsto f (\mathbf {a} + t (\mathbf {b} - \mathbf {a})) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/fe7086b18af2cddf819dc77252ee2c8490fa6ec703b2922623f086e70104aa67.jpg)


L'application $\varphi$ est de classe $\mathcal{C}^1$ (en tant que composée d'applications de classe $\mathcal{C}^1$ , voir la proposition 10.6) et on a 

$$
\forall i \in \{1, \dots , n \} \quad \varphi_ {i} (1) - \varphi_ {i} (0) = \int_ {0} ^ {1} \varphi_ {i} ^ {\prime} (t) d t.
$$

Puisque $\varphi(1) = f(\mathbf{b})$ , que $\varphi(0) = f(\mathbf{a})$ et que pour tout $t \in [0,1]$ on a $\varphi'(t) = \mathrm{d}f_{\mathbf{a}+t(\mathbf{b}-\mathbf{a})}(\mathbf{b}-\mathbf{a})$ , on en déduit que 

$$
\begin{array}{r c l} \| f (\mathbf {b}) - f (\mathbf {a}) \| _ {\mathbb {R} ^ {p}} & = & \left\| \int_ {0} ^ {1} \mathrm{d} f _ {\mathbf {a} + t (\mathbf {b} - \mathbf {a})} (\mathbf {b} - \mathbf {a}) \mathrm{d} t \right\| _ {\mathbb {R} ^ {p}} \\ & \leqslant & \int_ {0} ^ {1} \| \mathrm{d} f _ {\mathbf {a} + t (\mathbf {b} - \mathbf {a})} (\mathbf {b} - \mathbf {a}) \| _ {\mathbb {R} ^ {p}} \mathrm{d} t \\ & \leqslant & \left(\int_ {0} ^ {1} \| | \mathrm{d} f _ {\mathbf {a} + t (\mathbf {b} - \mathbf {a})} \| | _ {\mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})} \mathrm{d} t\right) \| (\mathbf {b} - \mathbf {a}) \| _ {\mathbb {R} ^ {n}} \\ & \leqslant & M _ {K} \| (\mathbf {b} - \mathbf {a}) \| _ {\mathbb {R} ^ {n}}. \end{array}
$$

L'inégalité des accroissements finis est démontrée. 

## Remarques

1. Dans le théorème 10.6, l'hypothèse « $f$ de classe $C^1$ » est une condition suffisante. Le théorème est encore vrai si $f$ est seulement différentiable, mais dans ce cas rien n'assure que $M_K$ soit fini (car l'application $df$ n'est plus continue). 

2. Contrairement au cas des fonctions d'une variable réelle, il n'y a en général pas égalité entre $\|f(\mathbf{b})-f(\mathbf{a})\|_{\mathbb{R}^{p}}$ et $M_{K}\|\mathbf{a}-\mathbf{b}\|_{\mathbb{R}^{n}}$ . Par exemple pour l'application 

$$
f: t \in \mathbb {R} \longmapsto (\cos (t), \sin (t), t) \in \mathbb {R} ^ {3}
$$

il n'existe aucun réel $c \in [0, 2\pi]$ tel que $f(2\pi) - f(0) = 2\pi f'(c)$ car $f(2\pi) - f(0) = (0, 0, 2\pi)$ alors que $f'(c) = (-\sin(c), \cos(c), 1)$ . Géométriquement, cela se traduit par le fait que le vecteur tangent à la courbe paramétrée par $f$ n'est jamais colinéaire au vecteur $(0, 0, 2\pi)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/887293acb547cd4e5a1ab9bc7feefa8f64eb2f0d9740d9e0cd44363e78626fec.jpg)


L'inégalité des accroissements finis prend la forme suivante lorsque l'ensemble $K$ est convexe. 

COROLLAIRE 10.2 Soient $U$ un ouvert de $\mathbb{R}^n$ , $f$ une application de $U$ dans $\mathbb{R}^p$ de classe $\mathcal{C}^1$ et $K$ un sous-ensemble fermé, borné et convexe de $U$ . Pour tout $(\mathbf{a}, \mathbf{b}) \in K^2$ on $a$ 

$$
\left\| f (\mathbf {b}) - f (\mathbf {a}) \right\| _ {\mathbb {R} ^ {p}} \leqslant M _ {K} \left\| \mathbf {b} - \mathbf {a} \right\| _ {\mathbb {R} ^ {n}},
$$

$o\dot{u} M_{K} = \sup_{\mathbf{x}\in K}\|\| \mathrm{d}f_{\mathbf{x}}\|\|_{\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{p})}.$ 

Le résultat suivant qui découle du théorème des accroissements finis permet de caractériser les applications lipschitiennes sur un ensemble convexe U parmi les applications de classe $C^{1}$ sur U. 

PROPOSITION 10.18 Soient U un ouvert convexe de $\mathbb{R}^{n}$ , $f$ une application de $U$ dans $\mathbb{R}^{p}$ de classe $C^{1}$ et $k\in\mathbb{R}^{+}$ . L'application $f$ est $k$ -lipschitzienne $^{(70)}$ si et seulement si 

$$
\forall \mathbf {x} \in U \quad \| | \mathrm{d} f _ {\mathbf {x}} \| | _ {\mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R} ^ {p})} \leqslant k.
$$

Démonstration $\geq$ Supposons que pour tout $\mathbf{x}\in U$ on ait $\| \mathrm{d}f_{\mathbf{x}}\|_{\mathcal{L}(\mathbb{R}^n,\mathbb{R}^p)}\leqslant k$ et montrons que l'application $f$ est $k$ -lipschitzienne, c'est-à-dire montrons que : 

$$
\forall (\mathbf {a}, \mathbf {b}) \in U ^ {2} \quad \| f (\mathbf {b}) - f (\mathbf {a}) \| _ {\mathbb {R} ^ {p}} \leqslant k \| \mathbf {b} - \mathbf {a} \| _ {\mathbb {R} ^ {n}}.
$$

Considérons deux éléments a et b de l'ouvert U. Puisque U est un ensemble convexe, il s'ensuit que le segment $[a,b]$ est inclus dans U. En considérant l'inégalité des accroissements finis avec $K = [a,b]$ qui est un sous-ensemble fermé et borné de U, on a 

$$
\| f (\mathbf {b}) - f (\mathbf {a}) \| _ {\mathbb {R} ^ {p}} \leqslant M _ {K} \| \mathbf {b} - \mathbf {a} \| _ {\mathbb {R} ^ {n}},
$$

où $M_K = \sup_{\mathbf{x} \in K} \| \mathrm{d}f_{\mathbf{x}} \|_{\mathcal{L}(\mathbb{R}^n, \mathbb{R}^p)}$ . Puisque $\| \mathrm{d}f_{\mathbf{x}} \|_{\mathcal{L}(\mathbb{R}^n, \mathbb{R}^p)} \leqslant k$ pour tout $\mathbf{x} \in U$ , on a donc $M_K \leqslant k$ ce qui montre que l'application $f$ est $k$ -lipschitzienne. 

$\geq$ Supposons que l'application $f$ soit $k$ -lipschitzienne et montrons que pour tout $\mathbf{a} \in U$ on a $\| \mathrm{d}f_{\mathbf{a}}\|_{\mathcal{L}(\mathbb{R}^n, \mathbb{R}^p)} \leqslant k$ . Considérons un élément $\mathbf{a}$ de $U$ ; l'application $f$ étant $k$ -lipschitzienne, pour $\mathbf{h} \in \mathbb{R}^n$ dans un voisinage de $\mathbf{0}$ , on a 

$$
\| f (\mathbf {a} + \mathbf {h}) - f (\mathbf {a}) \| _ {\mathbb {R} ^ {p}} \leqslant k \| \mathbf {h} \| _ {\mathbb {R} ^ {n}}.\tag{25}
$$

D'autre part, puisque l'application $f$ est différentiable, on a aussi 

$$
f (\mathbf {a} + \mathbf {h}) = f (\mathbf {a}) + \mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) + \| \mathbf {h} \| _ {\mathbb {R} ^ {n}} \varepsilon (\mathbf {h}) \quad \text { avec } \quad \lim _ {\mathbf {h} \to \mathbf {0}} \varepsilon (\mathbf {h}) = \mathbf {0}.
$$

On en déduit que 

$$
\mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) = f (\mathbf {a} + \mathbf {h}) - f (\mathbf {a}) - \| \mathbf {h} \| _ {\mathbb {R} ^ {n}} \varepsilon (\mathbf {h}),
$$

puis par l'inégalité triangulaire, que 

$$
\left\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) \right\| _ {\mathbb {R} ^ {p}} \leqslant \left\| f (\mathbf {a} + \mathbf {h}) - f (\mathbf {a}) \right\| _ {\mathbb {R} ^ {p}} + \left\| \mathbf {h} \right\| _ {\mathbb {R} ^ {n}} \| \varepsilon (\mathbf {h}) \| _ {\mathbb {R} ^ {p}}.\tag{26}
$$

En combinant les équations (25) et (26), on obtient 

$$
\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) \| _ {\mathbb {R} ^ {p}} \leqslant \| \mathbf {h} \| _ {\mathbb {R} ^ {n}} (k + \| \varepsilon (\mathbf {h}) \| _ {\mathbb {R} ^ {p}}).
$$

Comme $\lim_{\mathbf{h}\to \mathbf{0}}\varepsilon (\mathbf{h}) = \mathbf{0}$ , on a (71) 

$$
\forall \xi \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad (\| \mathbf {h} \| _ {\mathbb {R} ^ {n}} \leqslant \eta \implies \| \varepsilon (\mathbf {h}) \| _ {\mathbb {R} ^ {p}} \leqslant \xi).
$$

On en déduit que pour tout $\xi\in\mathbb{R}_{+}^{*}$ , il existe $\eta\in\mathbb{R}_{+}^{*}$ tel que si $\|\mathbf{h}\|_{\mathbb{R}^{n}}\leqslant\eta$ alors 

$$
\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) \| _ {\mathbb {R} ^ {p}} \leqslant \| \mathbf {h} \| _ {\mathbb {R} ^ {n}} (k + \xi).\tag{27}
$$

Pour $\mathbf{H} \in \mathbb{R}_*^n$ , l'élément $\mathbf{h} = \frac{\eta \mathbf{H}}{\|\mathbf{H}\|_{\mathbb{R}^n}}$ vérifie $\|\mathbf{h}\|_{\mathbb{R}^n} = \eta$ et d'après la relation (27) on a 

$$
\left\| \mathrm{d} f _ {\mathbf {a}} \left(\frac {\eta \mathbf {H}}{\| \mathbf {H} \| _ {\mathbb {R} ^ {n}}}\right) \right\| _ {\mathbb {R} ^ {p}} \leqslant \left\| \frac {\eta \mathbf {H}}{\| \mathbf {H} \| _ {\mathbb {R} ^ {n}}} \right\| _ {\mathbb {R} ^ {n}} (k + \xi).\tag{28}
$$

En utilisant le fait que la différentielle $df_{a}$ est une application linéaire, on a 

$$
\left\| \mathrm{d} f _ {\mathbf {a}} \left(\frac {\eta \mathbf {H}}{\| \mathbf {H} \| _ {\mathbb {R} ^ {n}}}\right) \right\| _ {\mathbb {R} ^ {p}} = \frac {\eta}{\| \mathbf {H} \| _ {\mathbb {R} ^ {n}}} \| \mathrm{d} f _ {\mathbf {a}} (\mathbf {H}) \| _ {\mathbb {R} ^ {p}},
$$

et la relation (28) s'écrit 

$$
\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {H}) \| _ {\mathbb {R} ^ {p}} \leqslant (k + \xi) \| \mathbf {H} \| _ {\mathbb {R} ^ {n}}.
$$

On a ainsi établi que, pour tout $\xi \in \mathbb{R}_{+}^{*}$ et pour tout $\mathbf{H} \in \mathbb{R}_{*}^{n}$ on a $\| \mathrm{d}f_{\mathbf{a}}(\mathbf{H})\|_{\mathbb{R}^p} \leqslant (k + \xi)\| \mathbf{H}\|_{\mathbb{R}^n}$ . En considérant la limite à droite lorsque $\xi$ tend vers 0, on obtient : 

$$
\forall \mathbf {H} \in \mathbb {R} _ {*} ^ {n} \| \mathrm{d} f _ {\mathbf {a}} (\mathbf {H}) \| _ {\mathbb {R} ^ {p}} \leqslant k \| \mathbf {H} \| _ {\mathbb {R} ^ {n}},
$$

ce qui implique que : 

$$
\left\| \mathrm{d} f _ {\mathbf {a}} \right\| _ {\mathcal {L} \left(\mathbb {R} ^ {n}, \mathbb {R} ^ {p}\right)} = \sup _ {\mathbf {H} \in \mathbb {R} ^ {n} \backslash \{\mathbf {0} \}} \frac {\left\| \mathrm{d} f _ {\mathbf {a}} (\mathbf {H}) \right\| _ {\mathbb {R} ^ {p}}}{\left\| \mathbf {H} \right\| _ {\mathbb {R} ^ {n}}} \leqslant k.
$$

La proposition est démontrée. 

□ 

Le théorème des accroissements finis permet également d'établir le résultat suivant. 

PROPOSITION 10.19 Soient $U$ un ouvert convexe de $\mathbb{R}^n$ et $f$ une application de $U$ dans $\mathbb{R}^p$ de classe $\mathcal{C}^1$ . L'application $f$ est constante sur $U$ si et seulement si la différentielle de $f$ est nulle sur $U$ . 

Démonstration $\geq$ Si l'application f est constante sur un ouvert U alors elle est différentiable sur U et sa différentielle est nulle, voir p. 610. 

$\geq$ Réciproquement, quel que soit $(\mathbf{a},\mathbf{b})\in U^{2}$ , on a toujours $[\mathbf{a},\mathbf{b}]\subset U$ car $U$ est convexe. Si $\mathrm{d}f = 0$ alors l'inégalité des accroissements finis implique que : 

$$
\| f (\mathbf {a}) - f (\mathbf {b}) \| _ {\mathbb {R} ^ {p}} \leqslant 0.
$$

On en déduit que pour tout $(\mathbf{a},\mathbf{b})\in U^{2}$ , on a $\| f(\mathbf{a}) - f(\mathbf{b})\|_{\mathbb{R}^p} = 0$ c'est-à-dire $f(\mathbf{a}) = f(\mathbf{b})$ : l'application $f$ est constante sur $U$ . 

Remarque Dans la proposition 10.19, l'hypothèse de convexité sert à appliquer l'inégalité des accroissements finis. Le résultat « $f$ est constante si et seulement si $df$ est nulle » est vrai plus généralement sur tout ouvert $U$ connexe $^{(72)}$ . Notons qu'un ensemble convexe est toujours connexe. 

## 10.4.2 Formule de Taylor

L'objet de cette partie est de généraliser aux cas de fonctions de plusieurs variables la formule de Taylor vue dans le cas des applications réelles de la variable réelle $^{(73)}$ . Rappelons la formule de Taylor-Young pour les fonctions réelles de la variable réelle : étant donné une application f définie sur un intervalle ouvert I de R, à valeurs dans R et de classe $C^{q}$ , on a pour tout $a \in I$ et pour tout $h \in R$ tel que $a + h \in I$ , 

$$
\begin{array}{c} f (a + h) = f (a) + h f ^ {\prime} (a) + \frac {h ^ {2}}{2} f ^ {\prime \prime} (a) + \dots + \frac {h ^ {q}}{q !} f ^ {(q)} (a) + \mathcal {O} _ {0} (h ^ {q}) \\ = f (a) + \sum_ {j = 1} ^ {q} \frac {h ^ {j}}{j !} f ^ {(j)} (a) + \mathcal {O} _ {0} (h ^ {q}). \end{array}
$$

La formule de Taylor-Young pour les fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}^{p}$ , que nous admettrons, s'énonce de la manière suivante. 

THEORÈME 10.7 (Formule de Taylor)
Soient U un ouvert de $\mathbb{R}^n$ et $f$ une application de $U$ dans $\mathbb{R}^p$ de classe $\mathcal{C}^q$ .
Pour tout $\mathbf{a} \in U$ et $\mathbf{h} \in U$ tel que $\mathbf{a} + \mathbf{h} \in U$ , on $a$ $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \mathrm{d}f_{\mathbf{a}}(\mathbf{h}) + \frac{1}{2!}\mathrm{d}^2 f_{\mathbf{a}}(\mathbf{h}, \mathbf{h}) + \cdots$ $+ \frac{1}{q!}\mathrm{d}^q f_{\mathbf{a}}(\underbrace{\mathbf{h}, \ldots, \mathbf{h}}_{q \text {fois }}) + \mathcal{O}_0(\|\mathbf{h}\|_{\mathbb{R}^n}^q)$ $= f(\mathbf{a}) + \sum_{j=1}^{q} \frac{1}{j!}\mathrm{d}^j f_{\mathbf{a}}(\underbrace{\mathbf{h}, \ldots, \mathbf{h}}_{j \text { fois }}) + \mathcal{O}_0(\|\mathbf{h}\|_{\mathbb{R}^n}^q)$ . 

Rappelons $^{(74)}$ que la différentielle d'ordre j où $j \in N^{*}$ d'une fonction de $R^{n}$ dans $R^{p}$ peut être vue comme une application j-linéaire de $(\mathbb{R}^{n})^{j}$ dans $R^{p}$ ce qui justifie la notation $\mathrm{d}^{j}f_{\mathbf{a}}(\mathbf{h},\ldots,\mathbf{h})$ . Les différentielles première et seconde d'une application f définie sur un ouvert U de $R^{n}$ à valeurs dans R s'écrivent en $a \in U$ de façon matricielle respectivement 

$$
\mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) = \mathrm{J} _ {f} (\mathbf {a}) ^ {t} \mathbf {h} \quad \mathrm{et} \quad \mathrm{d} ^ {2} f _ {\mathbf {a}} (\mathbf {h}, \mathbf {h}) = \mathbf {h} \mathrm{H} _ {f} (\mathbf {a}) ^ {t} \mathbf {h}.
$$

On peut ainsi énoncer la formule de Taylor à l'ordre 2 pour les applications à valeurs réelles sous forme matricielle. 

TAYLOR, Brook (1685, Edmonton - 1731, Londres). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/3c3ac00c5dae05dddaec92fbc93f8aee2295c1bd1ce968350143a1ca3beae425.jpg)


En 1715, Brook Taylor publie son œuvre principale Methodus incrementorum directa et inversa dans laquelle figure la formule qui porte son nom, sans mention du reste ni étude de convergence toutefois. Son intérêt pour le problème des cordes vibrantes l'amène par ailleurs à l'étude des équations différentielles du second ordre et à l'existence de solutions singulières pour ces équations. En 1717, il publie également un traité sur les problèmes de la perspective géométrique. 

THÉORÈME 10.8 (Formule de Taylor à l'ordre 2)
Soient U un ouvert de $\mathbb{R}^n$ et $f$ une application de $U$ dans $\mathbb{R}$ de classe $\mathcal{C}^2$ .
Pour tout $\mathbf{a} \in U$ et $\mathbf{h} \in U$ tel que $\mathbf{a} + \mathbf{h} \in U$ , on $a$ $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + J_f(\mathbf{a})^t \mathbf{h} + \frac{1}{2} \mathbf{h} H_f(\mathbf{a})^t \mathbf{h} + \mathcal{O}_0(\|\mathbf{h}\|_{\mathbb{R}^n}^2)$ ,

où $J_f$ et $H_f$ désignent respectivement la matrice jacobienne et la matrice hessienne de l'application $f$ . 

Exemple Considérons l'application $f$ de ] - 1, $1[^2]$ dans $\mathbb{R}$ définie par 

$$
f: (x _ {1}, x _ {2}) \in ] - 1, 1 [ ^ {2} \quad \longmapsto \quad \frac {- (1 + x _ {1})}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}} \in \mathbb {R}.
$$

L'application $f$ est de classe $\mathcal{C}^{\infty}$ car c'est un quotient de deux applications de classe $\mathcal{C}^{\infty}$ dont la fonction au dénominateur ne s'annule pas sur $] - 1,1[^{2}$ . La matrice jacobienne et la matrice hessienne de $f$ au point $(0,0)$ sont $^{(75)}$ 

$$
\mathrm{J} _ {f} (0, 0) = \binom{2}{0} \quad \text { et } \quad \mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} - 6 & 0 \\ 0 & 3 \end{array} \right).
$$

Puisque $f(0,0) = -1$ , la formule de Taylor à l'ordre 2 au voisinage de $(0,0)$ pour $f$ s'écrit 

$$
\begin{array}{r l} & f (h _ {1}, h _ {2}) = - 1 + \binom {2} {0} (h _ {1} h _ {2}) + \frac {1}{2} (h _ {1} h _ {2}) \left( \begin{array}{c c} - 6 & 0 \\ 0 & 3 \end{array} \right) \binom {h _ {1}} {h _ {2}} + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \| _ {\mathbb {R} ^ {2}} ^ {2}) \\ & \qquad = - 1 + 2 h _ {1} - 3 h _ {1} ^ {2} + \frac {3}{2} h _ {2} ^ {2} + \mathcal {O} _ {(0, 0)} (h _ {1} ^ {2} + h _ {2} ^ {2}). \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/08a5aa1b7cad2f7324433d67ded710930d0dbdd108c5b12729c0210cbb6192fe.jpg)



Fig. 6 Illustration du phénomène de marée.


Exercice 10.12 Soit $f$ l'application de $[-1,1]^2$ dans $\mathbb{R}$ définie par 

$$
f: (x _ {1}, x _ {2}) \in ] - 1, 1 [ ^ {2} \quad \longmapsto \quad \frac {- x _ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}} \in \mathbb {R}.
$$

Écrire le développement de Taylor à l'ordre 2 de cette application au voisinage de (0,0). 

## Application de la formule de Taylor aux phénomènes des marées

Le potentiel d'interaction P entre deux corps de masse m et M est donné par $P = G mM/r$ où G est la constante de gravitation et r la distance entre les deux corps. Intéressons-nous à l'interaction de la lune sur un point au voisinage de la Terre. Notons T le centre de la terre, L celui de la lune et d la distance terre-lune. Considérons un point, de masse m situé non loin de la terre. Notons $(x_{1}, x_{2})$ ses coordonnées dans le repère centré en T et d'axe des abscisses selon la droite $(TL)$ , voir la figure 6. 

Le potentiel d'interaction de la lune (de masse M) sur ce point est donné par : 

$$
\mathcal {P} (x _ {1}, x _ {2}) = \frac {\mathcal {G} m M}{\sqrt {(d + x _ {1}) ^ {2} + x _ {2} ^ {2}}}.
$$

La force de gravité exercée par la lune est donnée par le gradient du potentiel d'interaction P : 

$$
F (x _ {1}, x _ {2}) = \nabla \mathcal {P} (x _ {1}, x _ {2}) = \binom{- \frac {\mathcal {G} m M (d + x _ {1})}{((d + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}}}{- \frac {\mathcal {G} m M x _ {2}}{((d + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}}}.
$$

Essayons d'analyser grâce à la formule de Taylor l'action de la force de gravité dans le cas où les grandeurs $x_1$ et $x_2$ sont petites devant la distance $d$ . On fait apparaître les quantités $x_1 / d$ et $x_2 / d$ qui sont « petites devant 1 » de la façon suivante : 

$$
F (x _ {1}, x _ {2}) = \binom{- \frac {\mathcal {G} m M (1 + x _ {1} / d)}{\mathrm{d} ^ {2} ((1 + x _ {1} / d) ^ {2} + (x _ {2} / d) ^ {2}) ^ {3 / 2}}}{- \frac {\mathcal {G} m M x _ {2} / d}{\mathrm{d} ^ {2} ((1 + x _ {1} / d) ^ {2} + (x _ {2} / d) ^ {2}) ^ {3 / 2}}} = \frac {\mathcal {G} m M}{d ^ {2}} f (x _ {1} / d, x _ {2} / d)
$$

où 

$$
f: (x _ {1}, x _ {2}) \in ] - 1, 1 [ ^ {2} \longmapsto \left(\frac {- (1 + x _ {1})}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}}, \frac {- x _ {2}}{((1 + x _ {1}) ^ {2} + x _ {2} ^ {2}) ^ {3 / 2}}\right) \in \mathbb {R} ^ {2}.
$$

Les formules de Taylor à l'ordre 2 au voisinage de (0,0) pour chacune des composantes de l'application f ont été établies p. 684 et au cours de l'exercice 10.12. On en déduit le développement de Taylor à l'ordre 1 en (0,0) suivant pour F 

$$
F (x _ {1}, x _ {2}) = F (0, 0) + \binom{\frac {2 \mathcal {G} m M}{d ^ {3}} x _ {1}}{- \frac {\mathcal {G} m M}{d ^ {3}} x _ {2}} + \mathcal {O} _ {(0, 0)} \left(\left(\frac {x _ {1}}{d}\right) ^ {2} + \left(\frac {x _ {2}}{d}\right) ^ {2}\right).
$$

Cette relation indique que lorsque $x_{1}$ et $x_{2}$ sont petits devant d, les forces de gravité tendent à allonger le corps T dans l'axe (LT) (c'est-à-dire augmenter la première composante de F lorsque $x_{1}$ augmente) et à le contracter dans la direction perpendiculaire (c'est-à-dire diminuer la seconde composante de F lorsque $x_{2}$ augmente), voir la figure 6. 

C'est principalement ce phénomène qui est à l'origine des marées sur les océans. On explique ainsi qu'il y a une marée « haute » toutes les 12h30 environ, la lune faisant le tour de la terre en 25h environ. 


Tab. 10.1 Horaires des marées à Trébeurden (22) en janvier 2008.


<table><tr><td rowspan="2">Date</td><td colspan="3">Matin</td><td colspan="3">Après-midi</td></tr><tr><td>Coef.</td><td>Pleine mer</td><td>Basse mer</td><td>Coef.</td><td>Pleine mer</td><td>Basse mer</td></tr><tr><td>1</td><td>45</td><td>0h35</td><td>6h56</td><td>41</td><td>12h56</td><td>19h27</td></tr><tr><td>2</td><td>38</td><td>1h33</td><td>7h56</td><td>37</td><td>14h00</td><td>20h32</td></tr><tr><td>3</td><td>36</td><td>2h42</td><td>9h08</td><td>38</td><td>15h13</td><td>21h43</td></tr><tr><td>4</td><td>40</td><td>3h54</td><td>10h19</td><td>43</td><td>16h23</td><td>22h48</td></tr><tr><td>5</td><td>47</td><td>4h54</td><td>11h18</td><td>51</td><td>17h20</td><td>23h41</td></tr><tr><td>6</td><td>55</td><td>5h43</td><td>-</td><td>59</td><td>18h06</td><td>12h07</td></tr><tr><td>7</td><td>63</td><td>6h25</td><td>0h28</td><td>67</td><td>18h47</td><td>12h50</td></tr></table>

## 10.5 Extrema d'une fonction réelle de plusieurs variables

Dans cette partie on cherche à étudier l'existence d'extrema pour une fonction de $\mathbb{R}^n$ dans $\mathbb{R}$ , puis à calculer ces éventuels extrema. 

## DÉFINITION 10.17 (Extrema locaux)

Soit f une application définie sur un sous-ensemble X de $R^{n}$ à valeurs dans R. 

$\mathbf{X}$ On dit que $f$ présente un maximum local en $\mathbf{a} \in X$ s'il existe une boule ouverte $B(\mathbf{a}, r)$ de centre $\mathbf{a}$ et de rayon $r \in \mathbb{R}_{+}^{*}$ tel que 

$$
\forall \mathbf {x} \in B (\mathbf {a}, r) \cap X \quad f (\mathbf {x}) \leqslant f (\mathbf {a}).
$$

X On dit que ce maximum est strict si l'inégalité est stricte pour x ≠ a. 

$\times$ On dit que $f$ présente un minimum local en $\mathbf{a} \in X$ s'il existe une boule ouverte $B(\mathbf{a}, r)$ de centre $\mathbf{a}$ et de rayon $r \in \mathbb{R}_{+}^{*}$ tel que 

$$
\forall \mathbf {x} \in B (\mathbf {a}, r) \cap X f (\mathbf {x}) \geqslant f (\mathbf {a}).
$$

X On dit que ce minimum est strict si l'inégalité est stricte pour x ≠ a. 

$\times$ On appelle extremum local un minimum ou un maximum local. 

## DÉFINITION 10.18 (Extrema globaux)

Soit f une application définie sur un sous-ensemble X de $R^{n}$ à valeurs dans R. 

$\times$ On dit que $f$ présente un maximum global en $\mathbf{a} \in X$ si 

$$
\forall \mathbf {x} \in X f (\mathbf {x}) \leqslant f (\mathbf {a}).
$$

$\times$ On dit que $f$ présente un minimum global en $\mathbf{a} \in X$ si 

$$
\forall \mathbf {x} \in X f (\mathbf {x}) \geqslant f (\mathbf {a}).
$$

$\times$ On appelle extremum global un minimum ou un maximum global. 

Dans le cas de fonctions de plusieurs variables, contrairement au cas de fonctions d'une variable réelle, la visualisation des extrema est délicate. Considérons l'application $f: (x_1, x_2) \in X \mapsto 1 + 30x_1^2 + 20x_1^3 - 15x_1^4 - 12x_1^5 + 8x_2^2$ où $X$ est l'ensemble ouvert $X = ] - 2, 2[ \times ] - 1, 1[$ dont la représentation graphique est donnée à la figure 7. On observe que sur l'ensemble $X$ , l'application $f$ admet deux extrema : un minimum local et un minimum global. Sur l'ensemble fermé $\overline{X} = [-2, 2] \times [-1, 1]$ l'application $f$ possède, en plus des deux minima sur $X$ , six maxima et six autre minima (situés sur la frontière $\overline{X} \setminus X$ de $X$ ). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/4bf4e8eeede42c6cc6178385d098059e8cfc42ca5d4ee0a1c491affa218becc9.jpg)



Fig. 7 Représentation graphique des extrema d'une application de $\mathbb{R}^2$ dans $\mathbb{R}$ .


Remarque Généralement les deux problèmes mathématiques « montrer qu'il existe un objet » et « trouver un tel objet » sont assez différents. Le second problème entraînant le premier (car si on a trouvé un objet c'est bien qu'il existe !), il est en général plus difficile à résoudre. Par exemple, nous avons déjà à notre disposition un résultat d'existence d'extrema $^{(76)}$ : 

« Toute application continue sur un ensemble fermé et borné est une application bornée qui atteint ses bornes. » 

Ce résultat d'existence d'extrema globaux ne donne toutefois aucune indication sur la valeur de ces extrema. Dans ce qui suit, nous allons voir que le cadre pour obtenir des informations sur les valeurs des extrema s'applique à des fonctions définies sur des ensembles ouverts. 

## 10.5.1 Conditions nécessaires d'existence d'un extremum local

L'étude des extrema de fonctions de $\mathbb{R}$ dans $\mathbb{R}$ a été effectuée dans le Cours de première année et on a vu que les extrema d'une application $f$ d'un intervalle ouvert $I \subset \mathbb{R}$ à valeurs dans $\mathbb{R}$ qui est dérivable sur $I$ sont atteints en des points où la dérivée $f'$ s'annule. Comme pour les fonctions de $\mathbb{R}$ dans $\mathbb{R}$ , nous allons voir qu'une condition nécessaire pour qu'une application différentiable sur un ouvert $U$ de $\mathbb{R}^n$ admette un extrema local en $\mathbf{a} \in U$ est que sa différentielle soit nulle en $\mathbf{a}$ . 

DÉFINITION 10.19 Soient U un ouvert de $\mathbb{R}^n$ et $f$ une application de $U$ dans $\mathbb{R}$ , différentiable sur $U$ . On appelle point critique de $f$ un élément $\mathbf{a} \in U$ tel que $\mathrm{d}f_{\mathbf{a}} = 0$ . 

Remarque La condition $df_{a}=0$ peut se réinterpréter en termes matriciels par la relation $J_{f}(\mathbf{a})=0$ et en termes vectoriels par $\nabla f(\mathbf{a})=0$ . Par la suite, on utilisera alternativement ces trois aspects selon le contexte. 

THÉORÈME 10.9 Soit $f$ une application définie sur un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ qui est différentiable sur $U$ . Si $f$ présente un extremum local en $\mathbf{a} \in U$ alors $\mathbf{a}$ est un point critique de $f$ . 

Démonstration Si $f$ admet un extremum local en $\mathbf{a} = (a_1, \ldots, a_n)$ alors la $j$ -ième fonction partielle $\varphi_j : x_j \in \mathbb{R} \mapsto f(a_1, \ldots, a_{j-1}, x_j, a_{j+1}, \ldots, a_n)$ définie sur un voisinage $V_{a_j}$ de $a_j$ présente un extremum local en $a_j$ . Or, pour tout $j \in \{1, \ldots, n\}$ la fonction $\varphi_j$ est une fonction réelle de la variable réelle qui est dérivable. Puisqu'elle admet un extremum local en $a_j$ on a $^{(77)}$ $\varphi_j'(a_j) = 0$ . Comme $\varphi_j'(a_j) = \frac{\partial f}{\partial x_j}(\mathbf{a})$ on en déduit que pour tout $j \in \{1, \ldots, n\}$ la dérivée partielle $\frac{\partial f}{\partial x_j}(\mathbf{a})$ est nulle et donc que 

$$
\forall \mathbf {h} \in \mathbb {R} ^ {n} \quad \mathrm{d} f _ {\mathbf {a}} (\mathbf {h}) = \sum_ {j = 1} ^ {n} h _ {j} \frac {\partial f}{\partial x _ {j}} (\mathbf {a}) = 0.
$$

On en conclut que $df_{a}=0$ , c'est-à-dire que a est un point critique de f. ☐ 

La condition donnée par ce théorème 10.9 n'est pas suffisante : il existe des points critiques qui ne sont pas des extrema. D'un point de vue pratique, après avoir calculé les points critiques, il convient d'établir s'il s'agit ou non d'un extrema. 

Exemple Considérons l'application 

$$
f: (x _ {1}, x _ {2}) \in ] - 2, 2 [ \times ] - 1, 1 [ \longmapsto 1 + 3 0 x _ {1} ^ {2} + 2 0 x _ {1} ^ {3} - 1 5 x _ {1} ^ {4} - 1 2 x _ {1} ^ {5} + 8 x _ {2} ^ {2}.
$$

La représentation graphique de cette application est donnée à la figure 7. Les deux dérivées partielles de $f$ en $(x_1, x_2)$ valent 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = 6 0 x _ {1} (1 - x _ {1}) (1 + x _ {1}) ^ {2} \quad \text { et } \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = 1 6 x _ {2}.
$$

On en déduit que $f$ admet les trois points critiques suivants : $(-1,0)$ , $(0,0)$ et $(1,0)$ . Le point $(-1,0)$ n'est pas un extrema de $f$ puisque pour $\delta \in \mathbb{R}$ on a $f(-1 + \delta,0) - f(-1,0) = -\delta^3(40 - 45\delta + 12\delta^2)$ et cette quantité change de signe lorsque $\delta$ change de signe. Autrement dit, pour tout $\delta > 0$ assez petit on a $f(-1 + \delta,0) < f(-1,0)$ ce qui implique $(-1,0)$ ne peut pas être un minimum, et pour tout $\delta < 0$ assez petit on a $f(-1 + \delta,0) > f(-1,0)$ ce qui implique $(-1,0)$ ne peut pas être un maximum. 

On sera vigilant au fait que le théorème 10.9 s'applique à des ensembles ouverts. Une application définie sur un ensemble non ouvert peut admettre un extrema sans que sa différentielle s'annule. Par exemple, l'application $(x_{1}, x_{2}) \in \overline{B}(0, 1) \mapsto x_{1}^{2} + x_{2}^{2}$ présente des maxima en tout point du bord du disque $\overline{B}(0, 1)$ alors que sa différentielle ne s'annule qu'en $(0, 0)$ . 

Remarque Comme dans le cas des fonctions de R dans R, la méthodologie pour déterminer les extrema globaux d'une fonction sur un ensemble X quelconque consiste à déterminer les extrema locaux dans l'intérieur Int(X) de l'ensemble, puis à comparer ces extrema entre eux ainsi qu'aux valeurs prises par la fonction sur la frontière de X. 

Exemple Déterminons quels sont les triangles d'aire maximale inscrits dans le cercle de centre (0,0) et de rayon 1. On suppose $^{(78)}$ que l'un des sommets du triangle est le point C de coordonnées (1,0), que les deux autres sommets A et B du triangles sont déterminés par les angles $\alpha = (\widehat{OC,OA})$ et $\beta = (\widehat{OC,OB})$ avec $^{(79)}$ $0 \leqslant \alpha \leqslant \beta \leqslant 2\pi$ , voir la figure 8. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/2af73dedfbc72f88bafe7cc215e5e4a3ef32f42374f71253f237891088eb92ae.jpg)



Fig. 8 Situation considérée : un triangle inscrit dans un cercle.


L'aire $\mathcal{A}(\alpha, \beta)$ du triangle $ABC$ est donnée par 

$$
\begin{array}{c} \mathcal {A} (\alpha , \beta) = \frac {1}{2} \| \mathbf {C A} \wedge \mathbf {C B} \| = \frac {1}{2} | (\cos \alpha - 1) \sin \beta - (\cos \beta - 1) \sin \alpha | \\ = 2 \sin \left(\frac {\alpha}{2}\right) \sin \left(\frac {\beta}{2}\right) \sin \left(\frac {\beta - \alpha}{2}\right). \end{array}
$$

Il s'agit de chercher le maximum de la fonction $\mathcal{A}$ sur l'ensemble 

$$
K = \{(\alpha , \beta) \in \mathbb {R} ^ {2}; \quad 0 \leqslant \alpha \leqslant \beta \leqslant 2 \pi \}.
$$

Remarquons que $\mathcal{A}$ étant une fonction continue sur l'ensemble $K$ qui est fermé et borné dans $\mathbb{R}^2$ , la fonction $\mathcal{A}$ admet $^{(80)}$ un maximum global sur $K$ . Le théorème 10.9 qui fournit un moyen d'obtenir d'éventuels maxima ne s'applique que sur des ensembles ouverts. Il faut donc étudier séparément les maxima situés sur la frontière de $K$ puis ceux situés sur l'intérieur de $K$ (qui est un ouvert). Sur la frontière de $K$ , on a soit $\alpha = 0$ , soit $\alpha = \beta$ , soit $\beta = 2\pi$ et dans tous les cas on a $\mathcal{A} = 0$ , ce qui représente un minimum pour $\mathcal{A}$ . L'intérieur de $K$ est l'ouvert $U = \{(\alpha, \beta) \in \mathbb{R}^2; 0 < \alpha < \beta < 2\pi\}$ . Les points critiques sur $U$ sont obtenus en résolvant les équations 

$$
\frac {\partial \mathcal {A}}{\partial \alpha} (\alpha , \beta) = 0 \quad \text { et } \quad \frac {\partial \mathcal {A}}{\partial \beta} (\alpha , \beta) = 0.
$$

Puisque $\frac{\partial\mathcal{A}}{\partial\alpha} (\alpha ,\beta) = \sin \left(\frac{\beta}{2}\right)\sin (2\alpha -\beta)$ et $\frac{\partial\mathcal{A}}{\partial\beta} (\alpha ,\beta) = \sin \left(\frac{\alpha}{2}\right)\sin (2\beta -\alpha),$ 

on en déduit que $(\alpha, \beta)$ est un point critique si et seulement si 

$$
0 <   \alpha <   \beta <   2 \pi , \quad 2 \alpha - \beta = 0 (\mathrm{mod} \pi) \quad \text { et } \quad 2 \beta - \alpha = 0 (\mathrm{mod} \pi).
$$

Autrement dit, $(\alpha, \beta)$ est un point critique si et seulement si $0 < \alpha < \beta < 2\pi$ et si il existe deux entiers $k$ et $k'$ tels que $2\alpha - \beta = k\pi$ et $2\beta - \alpha = k'\pi$ . Ces deux dernières relations impliquent que $\alpha$ et $\beta$ s'écrivent sous la forme 

$$
\alpha = \frac {2 k + k ^ {\prime}}{3} \pi \quad \text { et } \quad \beta = \frac {2 k ^ {\prime} + k}{3} \pi .
$$

Pour assurer les conditions $0 < \alpha < \beta < 2\pi$ il faut que les entiers $k$ et $k'$ satisfassent $0 < 2k + k'$ , $k < k'$ et $2k' + k > 6$ ce qui impose pour valeurs de $(k, k')$ les valeurs suivantes : 

$$
(k, k ^ {\prime}) \in \{(- 1, 3), (0, 1), (0, 2), (1, 2) \}.
$$

On en déduit qu'il existe exactement quatre points critiques pour l'application A; ils correspondent aux valeurs de $(\alpha,\beta)$ obtenues à partir des couples $(k,k')$ précédents, i.e. 

$$
(\alpha , \beta) \in \left\{\left(\frac {\pi}{3}, \frac {5 \pi}{3}\right), \left(\frac {\pi}{3}, \frac {2 \pi}{3}\right), \left(\frac {2 \pi}{3}, \frac {4 \pi}{3}\right), \left(\frac {4 \pi}{3}, \frac {5 \pi}{3}\right) \right\}.
$$

Parmi ces quatre points critiques, on sait qu'il y a au moins un point en lequel l'application A atteint son maximum. On peut calculer « à la main » les valeurs de A en chacun de ces points (ou observer sur les quatre figures lequel des triangles a la plus grande aire). Le maximum est atteint au point $(\alpha,\beta)=(2\pi/3,4\pi/3)$ . L'aire maximale d'un triangle inscrit dans le cercle vaut $\mathcal{A}(2\pi/3,4\pi/3)=3\sqrt{3}/4$ et correspond aux points $C=(1,0)$ , $A=(-1/2,\sqrt{3}/2)$ et $B=(-1/2,-\sqrt{3}/2)$ . Cette configuration est celle d'un triangle équilatéral. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/5a739f76818a073d43cccbac330e3df1528f914cca68ca5d6a87300ee49958d0.jpg)



Fig. 9 Les quatre triangles correspondants aux quatre points critiques.


Dans cet exemple, nous avons réussi à trouver le maximum global grâce à deux propriétés : d'une part il n'y avait qu'un petit nombre de points critiques et d'autre part on était certain d'avoir un maximum global. On ne peut pas toujours conclure ainsi. En général il est nécessaire d'étudier la fonction au voisinage des points critiques pour savoir s'il s'agit d'un extremum. 

## 10.5.2 Conditions suffisantes d'existence d'un extremum local

Dans le cas d'une application de classe $C^{2}$ , il est possible de déterminer à partir de l'expression de la différentielle seconde si un point critique correspond à un minimum, à un maximum ou si ce n'est pas un extremum. 

On a vu dans le Cours de première année, p. 736, qu'une condition suffisante pour qu'une application $f$ d'un ouvert $I$ de $\mathbb{R}$ à valeurs dans $\mathbb{R}$ atteigne un extremum en $x_0 \in I$ est que $f'(x_0) = 0$ (i.e. que $x_0$ est un point critique de $f$ ) et que $f'$ change de signe en $x_0$ . Dans le cas d'applications deux fois dérivables, cette dernière condition peut s'exprimer sous la forme : $f''$ est de signe constant au voisinage de $x_0$ . Nous allons chercher à caractériser les points critiques d'une manière analogue dans le cas de fonctions de plusieurs variables réelles. 

Remarquons d'abord que la notion de dérivée seconde pour une application d'un ouvert $U$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ de classe $\mathcal{C}^{2}$ se généralise par la notion de différentielle seconde en $x_{0}$ , autrement dit via une application bilinéaire de $\mathbb{R}^{n} \times \mathbb{R}^{n}$ dans $\mathbb{R}$ pour laquelle être de signe constant est ambigu. La différentielle seconde peut s'exprimer à l'aide de la matrice hessienne et compte tenu du théorème de Schwarz, cette matrice est symétrique. Elle admet donc des valeurs propres qui sont toutes réelles. La condition « la dérivée est de signe constant » servant à caractériser les extrema dans le cas des fonctions d'une variable réelle devient pour les fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}$ de classe $\mathcal{C}^{2}$ une condition de signe sur les valeurs propres de la matrice hessienne. 

THÉORÈME 10.10 Soit f une application définie sur un ouvert U de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ , de classe $\mathcal{C}^2$ admettant $\mathbf{x}_0 \in U$ comme point critique. On suppose que les valeurs propres de la matrice hessienne $\mathrm{H}_f(\mathbf{x}_0)$ sont toutes non nulles. 

1. Si toutes ses valeurs propres sont strictement positives alors $x_{0}$ est un minimum local de f. 

2. Si toutes ses valeurs propres sont strictement négatives alors $x_{0}$ est un maximum local de f. 

3. Si certaines valeurs propres sont strictement positives et d'autres sont strictement négatives alors $x_{0}$ n'est ni un minimum ni un maximum (on dit que $x_{0}$ est un point col ou point selle). 

Démonstration Le point $x_{0}$ étant un point critique pour f, la formule de Taylor à l'ordre 2 appliquée à la fonction f en $x_{0}$ indique que pour tout $h \in R^{n}$ tel que $x_{0} + h \in U$ , on a 

$$
f (\mathbf {x} _ {0} + \mathbf {h}) - f (\mathbf {x} _ {0}) = \frac {1}{2} \mathbf {h} \mathrm{H} _ {f} (\mathbf {x} _ {0}) ^ {t} \mathbf {h} + \| \mathbf {h} \| ^ {2} \varepsilon (\mathbf {h}),\tag{29}
$$

où $\varepsilon$ est une fonction de $\mathbb{R}^n$ dans $\mathbb{R}$ de limite nulle en zéro. La matrice $\mathrm{H}_f(\mathbf{x}_0)$ est une matrice de $\mathcal{M}_n(\mathbb{R})$ symétrique, elle est donc $^{(81)}$ diagonalisable et la matrice de passage P est orthogonale. En désignant par $\lambda_1,\ldots ,\lambda_n$ les $n$ valeurs propres de $\mathrm{H}_f(\mathbf{x}_0)$ , on a 

$$
\mathrm{H} _ {f} (\mathbf {x} _ {0}) = ^ {t} \mathrm{PDP}
$$

où D est la matrice diagonale dont les éléments diagonaux sont $\lambda_{1},\ldots,\lambda_{n}$ . Le terme h H $_{f}$ (x $_{0}$ ) $^{t}$ h dans l'égalité (29) s'écrit 

$$
\textbf {h} \mathrm{H} _ {f} (\mathbf {x} _ {0}) ^ {t} \textbf {h} = ^ {t} (\mathrm{P} ^ {t} \textbf {h}) \mathrm{D} \mathrm{P} ^ {t} \textbf {h}.
$$

En désignant par $k_{1},\ldots,k_{n}$ les composantes du vecteur $\mathbf{P}^{t}\mathbf{h}$ , la relation (29) devient, pour tout $\mathbf{h}\in\mathbb{R}^{n}$ tel que $\mathbf{x}_{0}+\mathbf{h}\in U$ , 

$$
f (\mathbf {x} _ {0} + \mathbf {h}) - f (\mathbf {x} _ {0}) = \frac {1}{2} \sum_ {i = 1} ^ {n} \lambda_ {i} k _ {i} ^ {2} + \| \mathbf {h} \| ^ {2} \varepsilon (\mathbf {h}).\tag{30}
$$

$\triangleright$ Intéressons-nous au cas où toutes les valeurs propres de la matrice hessienne sont strictement positives et notons $\lambda_{1}$ la plus petite valeur propre. On a 

$$
\sum_ {i = 1} ^ {n} \lambda_ {i} k _ {i} ^ {2} \geqslant \lambda_ {1} \sum_ {i = 1} ^ {n} k _ {i} ^ {2} = \lambda_ {1} \| \mathbf {k} \| _ {2} ^ {2} = \lambda_ {1} \| \mathrm{P} ^ {t} \mathbf {h} \| _ {2} ^ {2}.
$$

La matrice P étant orthogonale, on a $\mathbf{a}^{(82)}\|\mathbf{P}^{t}\mathbf{h}\|_{2}=\|\mathbf{h}\|_{2}$ et la relation (30) utilisée avec la norme euclidienne sur $R^{n}$ implique 

$$
f (\mathbf {x} _ {0} + \mathbf {h}) - f (\mathbf {x} _ {0}) \geqslant \left(\frac {\lambda_ {1}}{2} + \varepsilon (\mathbf {h})\right) \| \mathbf {h} \| _ {2} ^ {2}.
$$

Comme $\lambda_1 > 0$ et que $\lim_{\mathbf{h} \to 0} \varepsilon(\mathbf{h}) = 0$ , pour $\mathbf{h}$ assez petit on a $\frac{1}{2} \lambda_1 + \varepsilon(\mathbf{h}) > 0$ . On en déduit que pour $\mathbf{x} = \mathbf{x}_0 + \mathbf{h}$ dans un voisinage de $\mathbf{x}_0$ on a $f(\mathbf{x}) \geqslant f(\mathbf{x}_0)$ , ce qui permet d'affirmer que $\mathbf{x}_0$ est un minimum local pour $f$ . 

$\triangleright$ Dans le cas où toutes les valeurs propres de la matrice hessienne sont négatives, un raisonnement analogue en considérant la plus grande valeur propre fournit le résultat annoncé. 

$\triangle$ Supposons que l'on ait deux valeurs propres de signe opposé. Notons $\lambda_{1}$ une valeur propre strictement positive, $\lambda_{2}$ une valeur propre strictement négative et désignons par $\mathbf{e}_{1}$ (resp. $\mathbf{e}_{2}$ ) un vecteur propre unitaire associé à $\lambda_{1}$ (resp. $\lambda_{2}$ ). Considérons l'équation (29) avec $\mathbf{h} = \delta^{t}\mathbf{P}\mathbf{e}_{1}$ où $\delta \in \mathbb{R}$ ; on a 

$$
f (\mathbf {x} _ {0} + \delta^ {t} \mathrm{Pe} _ {1}) - f (\mathbf {x} _ {0}) = \delta^ {2} \left(\frac {\lambda_ {1}}{2} + \varepsilon (\delta^ {t} \mathrm{Pe} _ {1})\right).
$$

Comme $\lambda_1 > 0$ et comme $\lim_{\delta \to 0} \varepsilon(\delta^t \mathbf{P}\mathbf{e}_1) = 0$ , pour $\delta$ assez petit on a $\frac{1}{2}\lambda_1 + \varepsilon(\delta^t \mathbf{P}\mathbf{e}_1) > 0$ et par conséquent $f(\mathbf{x}_0 + \delta^t \mathbf{P}\mathbf{e}_1) > f(\mathbf{x}_0)$ . On en déduit que $\mathbf{x}_0$ n'est pas un minimum local pour $f$ . 

Considérons à présent l'équation (29) avec $\mathbf{h} = \delta^{t}\mathbf{P}\mathbf{e}_{2}$ où $\delta \in \mathbb{R}$ : 

$$
f (\mathbf {x} _ {0} + \delta^ {t} \mathrm{Pe} _ {2}) - f (\mathbf {x} _ {0}) = \delta^ {2} \left(\frac {\lambda_ {2}}{2} + \varepsilon (\delta^ {t} \mathrm{Pe} _ {2})\right).
$$

Comme $\lambda_{2} < 0$ et comme $\lim_{\delta \to 0} \varepsilon(\delta^{t}\mathbf{P}\mathbf{e}_{2}) = 0$ , pour $\delta$ assez petit on a $\frac{1}{2}\lambda_{2} + \varepsilon(\delta^{t}\mathbf{P}\mathbf{e}_{2}) < 0$ et par conséquent $f(\mathbf{x}_{0} + \delta^{t}\mathbf{P}\mathbf{e}_{2}) > f(\mathbf{x}_{0})$ . On en déduit que $\mathbf{x}_{0}$ n'est pas un maximum local pour $f$ . 

On en conclut que dans le cas où la matrice hessienne $H_{f}(\mathbf{x}_{0})$ a des valeurs propres de signe opposé, $x_{0}$ n'est ni un minimum ni un maximum. □ 

Si la matrice hessienne de $f$ admet une valeur propre nulle alors le théorème 10.10 ne permet pas de conclure. En effet, supposons que $\lambda_{1}$ soit une valeur propre nulle de $\mathrm{H}_{f}(\mathbf{x}_{0})$ et désignons par $\mathbf{e}_{1}$ un vecteur propre unitaire associé. En considérant l'équation (29) avec $\mathbf{h} = \delta^{t}\mathrm{Pe}_{1}$ où $\delta \in \mathbb{R}$ , on obtient : 

$$
f (\mathbf {x} _ {0} + \delta^ {t} \mathrm{Pe} _ {1}) - f (\mathbf {x} _ {0}) = \delta^ {2} \varepsilon (\delta^ {t} \mathrm{Pe} _ {1}).
$$

Il est impossible, avec cette démarche, de déterminer le signe de la différence $f(\mathbf{x}_{0} + \delta^{t}\mathbf{P}\mathbf{e}_{1}) - f(\mathbf{x}_{0})$ puisque la seule hypothèse $\lim_{\mathbf{h}\to \mathbf{0}}\varepsilon (\mathbf{h}) = 0$ sur la fonction $\varepsilon$ ne permet pas de déterminer le signe de $\delta^2\varepsilon (\delta^t\mathrm{P}\mathbf{e}_1)$ . 

Plus généralement, sans supposer que les valeurs propres de la hessienne sont non nulles, on a la disjonction de cas donnée dans le corollaire suivant. 

COROLLAIRE 10.3 Soit f une application définie sur un ouvert U de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ de classe $\mathcal{C}^{2}$ et admettant $\mathbf{x}_{0} \in U$ comme point critique. Considérons les valeurs propres de la matrice $\mathrm{H}_{f}(\mathbf{x}_{0})$ : 

1. soit toutes ses valeurs propres sont strictement positives : $x_{0}$ est un minimum local de f ; 

2. soit toutes ses valeurs propres sont strictement négatives : $x_{0}$ est un maximum local de f ; 

3. soit il existe au moins une valeur propre strictement positive et une valeur propre strictement négative : $x_{0}$ est un point col de f. 

4. Dans les autres cas $^{(83)}$ , on ne peut pas conclure directement. 

## Exemples

1. Considérons l'application $^{(84)}$ 

$$
f: (x _ {1}, x _ {2}) \in ] - 2, 2 [ \times ] - 1, 1 [ \mapsto 1 + 3 0 x _ {1} ^ {2} + 2 0 x _ {1} ^ {3} - 1 5 x _ {1} ^ {4} - 1 2 x _ {1} ^ {5} + 8 x _ {2} ^ {2}
$$

dont les dérivées partielles sont : 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = 6 0 x _ {1} (1 - x _ {1}) (1 + x _ {1}) ^ {2} \quad \text { et } \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = 1 6 x _ {2}.
$$

Il existe trois points critiques : $(0,0)$ , $(1,0)$ et $(-1,0)$ . Les matrices hessiennes de f en ces trois points valent : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} 6 0 & 0 \\ 0 & 1 6 \end{array} \right), \quad \mathrm{H} _ {f} (1, 0) = \left( \begin{array}{c c} - 2 4 0 & 0 \\ 0 & 1 6 \end{array} \right) \quad \text {et} \quad \mathrm{H} _ {f} (- 1, 0) = \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 6 \end{array} \right)
$$

On a vu lors de l'exemple de la p. 689 que le point $(-1,0)$ n'est ni un maximum ni un minimum. On détermine la nature des deux autres points critiques à l'aide du corollaire $10.3: \text{le point } (0,0)$ est un minimum et le point $(1,0)$ est un point col. La représentation graphique de l'application $f$ est donnée p. 690. 

2. Considérons l'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto x_1^2 - x_2^2$ qui est de classe $\mathcal{C}^\infty$ et possède un seul point critique: (0,0). La hessienne de $f$ en (0,0) vaut : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} 2 & 0 \\ 0 & - 2 \end{array} \right).
$$

D'après le théorème 10.10, le point (0, 0) est un point col et il n'y a donc pas d'extrema pour l'application f. 

La démonstration du théorème 10.10 permet d'obtenir des informations supplémentaires sur le comportement de $f$ au voisinage du point critique (0,0). En effet, considérons deux vecteurs propres unitaires $\mathbf{e}_1 = (10)$ et $\mathbf{e}_2 = (01)$ associés respectivement aux valeurs propres 2 et -2 de la matrice $H_f(0,0)$ . La démonstration du théorème 10.10 indique que l'application $f$ atteint un minimum lorsqu'on la restreint à la droite engendrée par le vecteur $\mathbf{e}_1$ et qu'elle atteint un maximum lorsqu'on la restreint à la droite engendrée par le vecteur $\mathbf{e}_2$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/664ac3b243ff8fe99f6999e2fc470354bb9704ef1222a892c77f97c462c5d6c9.jpg)



Fig. 10 Représentation des fonctions $(x_{1}, x_{2}) \mapsto x_{1}^{2} - x_{2}^{2}$ et $(x_{1}, x_{2}) \mapsto x_{1}^{4} - x_{2}^{4}$ .


3. Considérons l'application $f: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{1}^{4} - x_{2}^{4}$ qui est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$ et possède un seul point critique: $(0, 0)$ . Remarquons que la hessienne de $f$ en $(0, 0)$ est la matrice nulle: ses deux valeurs propres sont nulles et le théorème 10.10 n'est pas applicable. Dans ce cas précis on peut facilement observer que $f$ n'admet pas d'extremum en $(0, 0)$ : dans tout voisinage de $(0, 0)$ il y a des points pour lesquels $f$ est strictement négative, par exemple les points du type $(0, \delta)$ avec $\delta \in \mathbb{R}$ et d'autres pour lesquels $f$ est strictement positive (les points du type $(\delta, 0))$ : l'application $f$ n'admet pas d'extremum. 

Exercice 10.13 Trouver les points critiques de l'application $f$ définie sur $\mathbb{R}^2$ par $f(x_1, x_2) = x_1^2 + x_2^3$ . Cette application admet-elle un extremum? 

## 10.6 Exercices de synthèse

## Exercice 10.14 Étude des fonctions harmoniques du plan

Soit $f$ une application définie sur un ouvert $U$ de $\mathbb{R}^{2}$ à valeurs dans $\mathbb{R}$ et de classe $\mathcal{C}^{2}$ . Le laplacien de l'application $f$ est, par définition, l'application $\Delta f$ définie dans l'ouvert $U$ par la relation suivante : 

$$
\Delta f (x, y) = \frac {\partial^ {2} f}{\partial x ^ {2}} (x, y) + \frac {\partial^ {2} f}{\partial y ^ {2}} (x, y).
$$

Une telle application $f$ est dite harmonique si son laplacien est nul sur $U$ , i.e. si : 

$$
\forall (x, y) \in U \quad \Delta f (x, y) = 0.
$$

PARTIE 1 - QUELQUES EXEMPLES DE FONCTIONS HARMONIQUES 

1 - Trouver toutes les applications $u$ définies sur $[0, +\infty[$ de classe $\mathcal{C}^2$ qui sont des solutions de l'équation différentielle $^{(85)}$ 

$$
\forall r \in ] 0, + \infty [ \frac {1}{r} u ^ {\prime} (r) + u ^ {\prime \prime} (r) = 0.\tag{31}
$$

2 - En utilisant la question précédente, déterminer les applications $u$ définies sur $]0, +\infty[$ à valeurs dans $\mathbb{R}$ de classe $\mathcal{C}^2$ telles que l'application $h$ définie sur $\mathbb{R}^2 \setminus \{(0,0)\}$ par $h(x,y) = u(\sqrt{x^2 + y^2})$ soit harmonique (on pourra poser $r = \sqrt{x^2 + y^2}$ ). 

3 - Résoudre l'équation différentielle suivante $^{(86)}$ sur R : 

$$
2 t v ^ {\prime} (t) + (1 + t ^ {2}) v ^ {\prime \prime} (t) = 0.\tag{32}
$$

4 - En utilisant la question précédente, déterminer les applications $v$ de $\mathbb{R}$ dans $\mathbb{R}$ de classe $\mathcal{C}^2$ telles que l'application $k$ , définie sur $\mathbb{R}^2 \setminus \{(0,y), y \in \mathbb{R}\}$ par la relation $k(x,y) = v(y/x)$ soit harmonique. 

## PARTIE 2 - LE PRINCIPE DU MAXIMUM

Soit $f$ une application harmonique définie dans $\mathbb{R}^2$ . Soient $D$ le disque fermé de centre $(0,0)$ et de rayon $r \in \mathbb{R}_+^*$ et $C$ le cercle de centre $(0,0)$ et de rayon $r$ : 

$$
D = \{(x, y) \in \mathbb {R} ^ {2}; x ^ {2} + y ^ {2} \leqslant r ^ {2} \} \quad \text {et} \quad C = \{(x, y) \in \mathbb {R} ^ {2}; x ^ {2} + y ^ {2} = r ^ {2} \}.
$$

Étant donné un entier $n \in \mathbb{N}^*$ , on note $f_n$ de $\mathbb{R}^2$ dans $\mathbb{R}$ définie par la relation 

$$
f _ {n} (x, y) = f (x, y) + \frac {x ^ {2} + y ^ {2}}{n}.
$$

5 - Démontrer qu'il existe un point $(a_{n}, b_{n})$ , appartenant au disque fermé D, en lequel l'application $f_{n}$ atteint son maximum. 

6 - Démontrer que, si le point $(a_{n}, b_{n})$ appartient à l'intérieur du disque $D$ alors (87) 

$$
\frac {\partial^ {2} f _ {n}}{\partial x ^ {2}} (a _ {n}, b _ {n}) \leqslant 0 \quad \text { et } \quad \frac {\partial^ {2} f _ {n}}{\partial y ^ {2}} (a _ {n}, b _ {n}) \leqslant 0.
$$

7 - En calculant le laplacien de l'application $f_{n}$ , en déduire que le point $(a_{n}, b_{n})$ est situé sur le cercle $C$ . 

8 - Démontrer qu'il existe un point $(a, b)$ du cercle C en lequel la fonction f atteint son maximum sur D. 

9 - En déduire que si deux applications sont harmoniques dans le plan $\mathbb{R}^2$ et égales le long d'un cercle $\widetilde{C}$ du plan alors ces deux applications sont égales dans tout le disque $\widetilde{D}$ de frontière $\widetilde{C}$ . 

## Exercice 10.15

Sur l'espace vectoriel $\mathcal{M}_{2}(\mathbb{R})$ des matrices carrées d'ordre 2 à coefficients réels, on considère la norme $\|\cdot\|$ définie pour $A = (a_{i,j})_{1 \leqslant i,j \leqslant 2}$ par $\|A\| = \sum_{1 \leqslant i,j \leqslant 2} |a_{i,j}|$ . Étant donné les deux matrices 

$$
A _ {0} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 2 \end{array} \right) \quad \text {et} \quad B _ {0} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 4 \end{array} \right),
$$

on se propose de résoudre dans $\mathcal{M}_{2}(\mathbb{R})$ l'équation $X^{2}=B$ pour B proche de $B_{0}$ . 1 - Calculer la différentielle de l'application $X\in\mathcal{M}_{2}(\mathbb{R})\mapsto X^{2}\in\mathcal{M}_{2}(\mathbb{R})$ au point $A_{0}$ . 

2 - Prouver qu'il existe $\alpha \in \mathbb{R}_{+}^{*}$ et $\beta \in \mathbb{R}_{+}^{*}$ tels que si $\|B - B_{0}\| \leqslant \alpha$ alors il existe une unique matrice $X \in \mathcal{M}_{2}(\mathbb{R})$ vérifiant $\|X - A_{0}\| \leqslant \beta$ et $X^{2} = B$ . 

3 - Calculer le développement limité à l'ordre 2 du coefficient $x_{11}$ de X en fonction de ceux de B, supposée proche de $B_0$ . 

## 10.7 Solutions des exercices

## SOLUTION DE L'EXERCICE 10.1

1 - Considérons une application bilinéaire $B: E \times E \to \mathbb{R}$ . Pour $(\mathbf{a}, \mathbf{b}) \in E \times E$ et $(\mathbf{h}, \mathbf{k}) \in E \times E$ , on obtient par bilinéarité de $B$ : 

$$
B ((\mathbf {a}, \mathbf {b}) + (\mathbf {h}, \mathbf {k})) = B (\mathbf {a} + \mathbf {h}, \mathbf {b} + \mathbf {k}) = B (\mathbf {a}, \mathbf {b}) + B (\mathbf {a}, \mathbf {k}) + B (\mathbf {h}, \mathbf {b}) + B (\mathbf {h}, \mathbf {k}).
$$

Vérifions que la différentielle de l'application B au point $(\mathbf{a}, \mathbf{b})$ est donnée par 

$$
\mathrm{d} B _ {(\mathbf {a}, \mathbf {b})}: (\mathbf {h}, \mathbf {k}) \in E \times E \longmapsto B (\mathbf {a}, \mathbf {k}) + B (\mathbf {h}, \mathbf {b}) \in \mathbb {R}.
$$

Cette application est linéaire car l'application bilinéaire $B$ est linéaire par rapport à chacune de ses variables. Elle est par conséquent continue puisque $E \times E$ est de dimension finie. Il reste à montrer que le terme $B(\mathbf{h}, \mathbf{k})$ est négligeable devant $\|(\mathbf{h}, \mathbf{k})\|_{E \times E} = \sqrt{\|\mathbf{h}\|_E^2 + \|\mathbf{k}\|_E^2}$ au voisinage de $(\mathbf{0}, \mathbf{0})$ . Pour cela, montrons qu'il existe une constante $C > 0$ telle que pour tout $(\mathbf{h}, \mathbf{k}) \in E^2$ on a 

$$
| B (\mathbf {h}, \mathbf {k}) | \leqslant C \| \mathbf {h} \| _ {E} \| \mathbf {k} \| _ {E}.\tag{33}
$$

En utilisant l'inégalité $ab \leqslant \frac{1}{2}(a^2 + b^2)$ , on en déduira alors que 

$$
| B (\mathbf {h}, \mathbf {k}) | \leqslant \frac {1}{2} C \| (\mathbf {h}, \mathbf {k}) \| _ {E \times E} ^ {2} \quad \text { et   comme } \quad \| (\mathbf {h}, \mathbf {k}) \| _ {E \times E} ^ {2} = \mathcal {O} _ {(0, 0)} (\| (\mathbf {h}, \mathbf {k}) \| _ {E \times E})
$$

on pourra conclure. 

Considérons une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ et notons $C'$ le réel 

$$
C ^ {\prime} = \max _ {(i, j) \in \{1, \dots , n \} ^ {2}} | B (\mathbf {e} _ {i}, \mathbf {e} _ {j}) |.
$$

Les vecteurs $\mathbf{h}$ et $\mathbf{k}$ se décomposent dans la base $\mathcal{B}$ sous la forme: $\mathbf{h} = \sum_{i=1}^{n} h_i \mathbf{e}_i$ et $\mathbf{k} = \sum_{j=1}^{n} k_j \mathbf{e}_j$ . On peut choisir de munir $E$ de la norme 2 et on a dans ce cas 

$$
\| \dot {\mathbf {h}} \| _ {E} = \left(\sum_ {i = 1} ^ {n} | h _ {i} | ^ {2}\right) ^ {\frac {1}{2}} \quad \text {et} \quad \| \mathbf {k} \| _ {E} = \left(\sum_ {i = 1} ^ {n} | k _ {i} | ^ {2}\right) ^ {\frac {1}{2}}.
$$

En utilisant le fait que B est linéaire par rapport à chacune de ses variables, on obtient : 

$$
| B (\mathbf {h}, \mathbf {k}) | = \left| \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} h _ {i} k _ {j} B (\mathbf {e} _ {i}, \mathbf {e} _ {j}) \right| \leqslant C ^ {\prime} \left| \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} h _ {i} k _ {j} \right|.
$$

En utilisant l'inégalité de Cauchy-Schwarz $^{(88)}$ , on en déduit que 

$$
\begin{array}{l} | B (\mathbf {h}, \mathbf {k}) | \leqslant C ^ {\prime} \Big (\sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} h _ {i} ^ {2} \Big) ^ {\frac {1}{2}} \Big (\sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} k _ {j} ^ {2} \Big) ^ {\frac {1}{2}} = C ^ {\prime} \Big (\sum_ {i = 1} ^ {n} n h _ {i} ^ {2} \Big) ^ {\frac {1}{2}} \Big (n \sum_ {j = 1} ^ {n} k _ {j} ^ {2} \Big) ^ {\frac {1}{2}} \\ \leqslant C ^ {\prime} n \Big (\sum_ {i = 1} ^ {n} h _ {i} ^ {2} \Big) ^ {\frac {1}{2}} \Big (\sum_ {j = 1} ^ {n} k _ {j} ^ {2} \Big) ^ {\frac {1}{2}} = C ^ {\prime} n \| \mathbf {h} \| _ {E} \| \mathbf {k} \| _ {E}. \end{array}
$$

L'inégalité (33) est établie avec $C = C' n$ . 

2 - Soit $q$ une forme quadratique sur $E$ ; il existe une forme bilinéaire symétrique $B: E \times E \mapsto \mathbb{R}$ telle que 

$$
\forall \mathbf {a} \in E q (\mathbf {a}) = B (\mathbf {a}, \mathbf {a}).
$$

Considérons $\mathbf{a} \in E$ et $\mathbf{h} \in E$ . On a 

$$
\begin{array}{c} q (\mathbf {a} + \mathbf {h}) = B (\mathbf {a} + \mathbf {h}, \mathbf {a} + \mathbf {h}) = B (\mathbf {a}, \mathbf {a}) + B (\mathbf {a}, \mathbf {h}) + B (\mathbf {h}, \mathbf {a}) + B (\mathbf {h}, \mathbf {h}) \\ = q (\mathbf {a}) + 2 B (\mathbf {a}, \mathbf {h}) + q (\mathbf {h}). \end{array}
$$

L'application $\mathbf{h} \in E \mapsto 2B(\mathbf{a}, \mathbf{h})$ est linéaire et d'après l'inégalité (33), on a $q(\mathbf{h}) = \| \mathbf{h} \|_E \varepsilon(\mathbf{h})$ où $\lim_{\mathbf{h} \to \mathbf{0}} \varepsilon(\mathbf{h}) = 0$ . Par conséquent la différentielle de la forme quadratique $q$ en $\mathbf{a}$ est l'application linéaire $\mathrm{d}q_{\mathbf{a}}: \mathbf{h} \in E \mapsto 2B(\mathbf{a}, \mathbf{h})$ . 

## SOLUTION DE L'EXERCICE 10.2

1 - L'application trace qui à une matrice de $\mathcal{M}_{n}(\mathbb{R})$ associe sa trace (i.e. la somme de ses éléments diagonaux) est une application continue de $\mathcal{M}_{n}(\mathbb{R})$ (muni d'une norme quelconque) dans $\mathbb{R}$ (muni de la norme définie par la valeur absolue), voir p. 576. L'ensemble $U = \{\mathrm{M} \in \mathcal{M}_{n}(\mathbb{R}) ; \operatorname{Tr}(\mathrm{M}) \neq 0\}$ est donc un ouvert de $\mathcal{M}_{n}(\mathbb{R})$ puisque $^{(89)}$ c'est l'image réciproque de l'ensemble $\mathbb{R}^{*}$ qui est ouvert dans $\mathbb{R}$ par l'application continue Tr. 

2 - L'application $\xi$ est la composée de l'application trace Tr et de la fonction $g: x \in \mathbb{R}^* \mapsto 1/x$ ; schématiquement on a : 

$$
\xi : \mathrm{M} \in U \xrightarrow {\operatorname{Tr}} \operatorname{Tr} (\mathrm{M}) \in \mathbb {R} ^ {*} \xrightarrow {g} \frac {1}{\operatorname{Tr} (\mathrm{M})} \in \mathbb {R} ^ {*}.
$$

Comme $g$ est une application réelle de la variable réelle, sa différentielle en un point $x \in \mathbb{R}^*$ est $\mathrm{d}g_x : h \mapsto g'(x)h$ , soit $\mathrm{d}g_x : h \mapsto -h / x^2$ , voir la proposition 10.3. Par ailleurs, l'application trace étant linéaire, d'après la proposition 10.5 sa différentielle en tout point $M \in \mathcal{M}_n(\mathbb{R})$ est égale à elle-même et vaut : 

$$
\mathrm{dTr} _ {\mathbb {M}}: \mathrm{H} \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (H).
$$

La proposition 10.6 indique que $\xi$ est différentiable sur $U$ et que pour tout $M \in U$ on a $\mathrm{d}\xi_M = \mathrm{d}g_{\mathrm{Tr}(M)} \circ \mathrm{d}f_M$ , autrement dit pour tout $H \in \mathcal{M}_n(\mathbb{R})$ on a 

$$
\mathrm{d} \xi_ {M} (H) = \mathrm{d} g _ {\operatorname{Tr} (M)} (\mathrm{d} f _ {M} (H)) = \mathrm{d} g _ {\operatorname{Tr} (M)} (\operatorname{Tr} (H)) = - \frac {\operatorname{Tr} (H)}{\operatorname{Tr} (M) ^ {2}}.
$$

On a donc $\mathrm{d}\xi : M \in U \longmapsto \mathrm{d}\xi_M \in \mathcal{L}(\mathcal{M}_n(\mathbb{R}), \mathbb{R})$ où 

$$
\mathrm{d} \xi_ {M}: H \in \mathcal {M} _ {n} (\mathbb {R}) \longmapsto - \frac {\operatorname{Tr} (H)}{\operatorname{Tr} (M) ^ {2}} \in \mathbb {R}.
$$

C'est l'expression souhaitée. 

SOLUTION DE L'EXERCICE 10.3 

1 - Remarquons que pour tout $\mathbf{a} = (a_1, a_2) \in \mathbb{R}^2$ et pour tout réel $t$ , on a 

$$
f (\mathbf {a} + t \mathbf {v} _ {1}) = \sin (a _ {1} - t + a _ {2} + t) = \sin (a _ {1} + a _ {2}) = f (\mathbf {a})
$$

de sorte que le taux d'accroissement $(f(\mathbf{a} + t\mathbf{v}_1) - f(\mathbf{a})) / t$ tend vers 0 lorsque $t$ tend vers 0. On a donc $\mathrm{d}_{\mathbf{v}_1}f_{\mathbf{a}} = 0$ . 

Pour calculer la dérivée de $f$ dans la direction $\mathbf{v}_{2}$ , calculons la limite du taux d'accroissement de $f$ en $\mathbf{a}$ dans la direction de $\mathbf{v}_{2}$ . On a : 

$$
\begin{array}{r l} \lim _ {t \to 0} \frac {f (\mathbf {a} + t \mathbf {v} _ {2}) - f (\mathbf {a})}{t} & = \lim _ {t \to 0} \frac {\sin (a _ {1} + a _ {2} + 2 t) - \sin (a _ {1} + a _ {2})}{t} \\ & = 2 \lim _ {t \to 0} \frac {\sin (a _ {1} + a _ {2} + 2 t) - \sin (a _ {1} + a _ {2})}{2 t} \\ & = 2 \lim _ {s \to 0} \frac {\sin (a _ {1} + a _ {2} + s) - \sin (a _ {1} + a _ {2})}{s}. \end{array}
$$

Cette dernière limite s'interprète comme la limite du taux d'accroissement de la fonction sinus en $a_{1}+a_{2}$ . Elle est donc égale à la dérivée de la fonction sinus en $a_{1}+a_{2}$ , c'est-à-dire à $\cos(a_{1}+a_{2})$ . On en déduit que la dérivée de l'application $f$ dans la direction $\mathbf{v}_{2}$ existe en tout point $\mathbf{a}\in\mathbb{R}^{2}$ et on a $\mathrm{d}_{\mathbf{v}_{2}}f_{\mathbf{a}}=2\cos(a_{1}+a_{2})$ . 

2 - Soient $\mathbf{a} = (a_1, a_2) \in \mathbb{R}^2$ et $\mathbf{v} = (v_1, v_2) \in \mathbb{R}^2 \setminus \{(0, 0)\}$ . Étudions la limite du taux d'accroissement de $f$ en $\mathbf{a}$ dans la direction de $\mathbf{v}$ : 

$$
\lim _ {t \to 0} \frac {f (\mathbf {a} + t \mathbf {v}) - f (\mathbf {a})}{t} = \lim _ {t \to 0} \frac {g (a _ {1} + a _ {2} + t (v _ {1} + v _ {2})) - g (a _ {1} + a _ {2})}{t}.
$$

Lorsque $v_{1} + v_{2} = 0$ le taux d'accroissement est nul. Supposons que $v_{1} + v_{2} \neq 0$ ; on a 

$$
\begin{array}{c} \lim _ {t \to 0} \frac {f (\mathbf {a} + t \mathbf {v}) - f (\mathbf {a})}{t} = (v _ {1} + v _ {2}) \lim _ {t \to 0} \frac {g (a _ {1} + a _ {2} + t (v _ {1} + v _ {2})) - g (a _ {1} + a _ {2})}{t (v _ {1} + v _ {2})} \\ = (v _ {1} + v _ {2}) \lim _ {s \to 0} \frac {g (a _ {1} + a _ {2} + s) - g (a _ {1} + a _ {2})}{s} \end{array}
$$

Cette dernière limite s'interprète comme la limite du taux d'accroissement de la fonction $g$ en $a_1 + a_2$ . Elle est donc égale à la dérivée de la fonction $g$ en $a_1 + a_2$ . On en déduit que la dérivée de $f$ dans la direction $\mathbf{v}$ en $\mathbf{a} = (a_1, a_2) \in \mathbb{R}^2$ existe et vaut $\mathrm{d}_{\mathbf{v}} f_{\mathbf{a}} = (v_1 + v_2) g'(a_1 + a_2)$ . 

## SOLUTION DE L'EXERCICE 10.4

Comme dans l'exemple de la p. 630, pour calculer la dérivée selon le premier vecteur de la base canonique de $\mathbb{R}^{3}$ , on calcule la limite lorsque $t$ tend vers 0 du taux d'accroissement 

$$
\frac {f \left(x _ {1} + t , x _ {2} , x _ {3}\right) - f \left(x _ {1} , x _ {2} , x _ {3}\right)}{t} = \left(\cos \left(x _ {2}\right) \sin \left(x _ {3}\right), \sin \left(x _ {2}\right) \sin \left(x _ {3}\right), \cos \left(x _ {3}\right)\right).
$$

Le taux d'accroissement étant constant, on obtient 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = (\cos (x _ {2}) \sin (x _ {3}), \sin (x _ {2}) \sin (x _ {3}), \cos (x _ {3})).
$$

Les deux autres dérivées partielles s'obtiennent sur le même principe; elles valent 

$$
\frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = (- x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {2}) \sin (x _ {3}), 0),
$$

$$
\frac {\partial f}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = (x _ {1} \cos (x _ {2}) \cos (x _ {3}), x _ {1} \sin (x _ {2}) \cos (x _ {3}), - x _ {1} \sin (x _ {3})).
$$

## SOLUTION DE L'EXERCICE 10.5

1 - Pour calculer la première dérivée partielle de $f:(x_{1},x_{2})\in\mathbb{R}_{*}^{2}\mapsto x_{2}\frac{x_{1}^{2}-x_{2}^{2}}{x_{1}^{2}+x_{2}^{2}}$ , on dérive l'expression de $f(x_{1},x_{2})$ par rapport à $x_{1}$ en considérant que $x_{2}$ est une constante. On obtient 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = \frac {4 x _ {2} ^ {3} x _ {1}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.
$$

Pour calculer la seconde dérivée partielle de $f$ , on dérive l'expression de $f(x_{1}, x_{2})$ par rapport à $x_{2}$ en considérant que $x_{1}$ est une constante. On obtient 

$$
\frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {x _ {1} ^ {2} - x _ {2} ^ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} - \frac {4 x _ {1} ^ {2} x _ {2} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} = \frac {x _ {1} ^ {4} - x _ {2} ^ {4} - 4 x _ {1} ^ {2} x _ {2} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.
$$

2 - Pour calculer la première dérivée partielle de $f:(x_{1},x_{2})\in\mathbb{R}_{*}^{2}\mapsto\frac{4x_{1}^{2}x_{2}^{3}}{(x_{1}^{2}+x_{2}^{2})^{2}}$ , on dérive l'expression de $f(x_{1},x_{2})$ par rapport à $x_{1}$ en considérant que $x_{2}$ est une constante. On obtient 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = - \frac {8   x _ {1}   x _ {2} ^ {3}   (  x _ {1} ^ {2} - x _ {2} ^ {2}  )}{(  x _ {1} ^ {2} + x _ {2} ^ {2}  ) ^ {3}}.
$$

Pour calculer la seconde dérivée partielle de $f$ , on dérive l'expression de $f(x_{1}, x_{2})$ par rapport à $x_{2}$ en considérant que $x_{1}$ est une constante. On obtient 

$$
\frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {4 x _ {1} ^ {2} x _ {2} ^ {2} \left(3 x _ {1} ^ {2} - x _ {2} ^ {2}\right)}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {3}}.
$$

## SOLUTION DE L'EXERCICE 10.6

On a $f(Q) = f(Q + t) = -\cos (1)X^2$ , $f(Q + t(1 + X)) = \sin (t(1 + t))X - \cos (1)X^2$ et $f((Q + t(1 + X^2)) = -\cos (1 + t)X^2$ . On en déduit que pour tout $t \in \mathbb{R}^*$ , 

$$
\begin{array}{l} \frac {f (Q + t) - f (Q)}{t} = 0, \\ \frac {f (Q + t (1 + X)) - f (Q)}{t} = \frac {1}{t} \sin (t (1 + t)) X, \\ \frac {f (Q + t (1 + X ^ {2})) - f (Q)}{t} = \frac {1}{t} \left(\cos (1) - \cos (1 + t)\right) X ^ {2}. \end{array}
$$

On a $\sin(t(1+t)) \sim_0 \sin(t) \sim_0 t$ et $\cos(1+t) = \cos(1) - t \sin(1) + o_0(t^2)$ . On en déduit que 

$$
\lim _ {t \to 0} \frac {1}{t} \sin (t (1 + t)) = 1 \quad \text { et } \quad \lim _ {t \to 0} \frac {1}{t} \left(\cos (1) - \cos (1 + t)\right) = \sin (1).
$$

On obtient finalement 

$$
\partial_ {1} f (Q) = 0, \quad \partial_ {2} f (Q) = X \quad \text { et } \quad \partial_ {3} f (Q) = \sin (1)   X ^ {2}.
$$

## SOLUTION DE L'EXERCICE 10.7

D'après l'exercice 10.4, les dérivées partielles de $f$ en $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3}$ sont données par 

$$
\left\{ \begin{array}{l} \frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = (\cos (x _ {2}) \sin (x _ {3}), \sin (x _ {2}) \sin (x _ {3}), \cos (x _ {3})), \\ \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = (- x _ {1} \sin (x _ {2}) \sin (x _ {3}), x _ {1} \cos (x _ {2}) \sin (x _ {3}), 0), \\ \frac {\partial f}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = (x _ {1} \cos (x _ {2}) \cos (x _ {3}), x _ {1} \sin (x _ {2}) \cos (x _ {3}), - x _ {1} \sin (x _ {3})). \end{array} \right.
$$

La matrice jacobienne de $f$ en $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3}$ est donc 

$$
\mathrm{J} _ {f} (x _ {1}, x _ {2}, x _ {3}) = \left( \begin{array}{c c c} \cos (x _ {2}) \sin (x _ {3}) & - x _ {1} \sin (x _ {2}) \sin (x _ {3}) & x _ {1} \cos (x _ {2}) \cos (x _ {3}) \\ \sin (x _ {2}) \sin (x _ {3}) & x _ {1} \cos (x _ {2}) \sin (x _ {3}) & x _ {1} \sin (x _ {2}) \cos (x _ {3}) \\ \cos (x _ {3}) & 0 & - x _ {1} \sin (x _ {3}) \end{array} \right)
$$

et le jacobien de $f$ en $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3}$ qui est le déterminant de cette matrice jacobienne vaut $\mathcal{J}_{f}(x_{1}, x_{2}, x_{3}) = -x_{1} \sin(x_{3})$ . 

## SOLUTION DE L'EXERCICE 10.8

Les dérivées partielles de l'application composée $\varphi = g \circ f$ peuvent être obtenues en utilisant soit la formule (9) de la p. 637 soit la formule (10) de la p. 638. Cette dernière s'écrit 

$$
\begin{array}{r l} & {\left(\frac {\partial \varphi}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) \quad \frac {\partial \varphi}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) \quad \frac {\partial \varphi}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3})\right) =} \\ & {\qquad = \left(\partial_ {1} g (f (x _ {1}, x _ {2}, x _ {3})) \quad \partial_ {2} g (f (x _ {1}, x _ {2}, x _ {3})) \quad \partial_ {3} g (f (x _ {1}, x _ {2}, x _ {3}))\right)} \\ & {\qquad \times \left( \begin{array}{c c c} \cos (x _ {2}) \sin (x _ {3}) & - x _ {1} \sin (x _ {2}) \sin (x _ {3}) & x _ {1} \cos (x _ {2}) \cos (x _ {3}) \\ \sin (x _ {2}) \sin (x _ {3}) & x _ {1} \cos (x _ {2}) \sin (x _ {3}) & x _ {1} \sin (x _ {2}) \cos (x _ {3}) \\ \cos (x _ {3}) & 0 & - x _ {1} \sin (x _ {3}) \end{array} \right),} \end{array}
$$

les dérivées partielles de l'application f ayant été calculées au cours des exercices 10.4 et 10.7. Après avoir effectué le produit matriciel du membre de droite, on obtient par identification toutes les dérivées partielles de $\varphi$ 

$$
\begin{array}{r l} & {\frac {\partial \varphi}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = \cos (x _ {2}) \sin (x _ {3}) \partial_ {1} g (f (x _ {1}, x _ {2}, x _ {3}))} \\ & {\qquad + \sin (x _ {2}) \sin (x _ {3}) \partial_ {2} g (f (x _ {1}, x _ {2}, x _ {3})) + \cos (x _ {3}) \partial_ {3} g (f (x _ {1}, x _ {2}, x _ {3}))} \\ & {\frac {\partial \varphi}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = - x _ {1} \sin (x _ {2}) \sin (x _ {3}) \partial_ {1} g (f (x _ {1}, x _ {2}, x _ {3}))} \\ & {\qquad + x _ {1} \cos (x _ {2}) \sin (x _ {3}) \partial_ {2} g (f (x _ {1}, x _ {2}, x _ {3}))} \\ & {\frac {\partial \varphi}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = x _ {1} \cos (x _ {2}) \cos (x _ {3}) \partial_ {1} g (f (x _ {1}, x _ {2}, x _ {3}))} \\ & {\qquad + x _ {1} \sin (x _ {2}) \cos (x _ {3}) \partial_ {2} g (f (x _ {1}, x _ {2}, x _ {3})) - x _ {1} \sin (x _ {3}) \partial_ {3} g (f (x _ {1}, x _ {2}, x _ {3})).} \end{array}
$$

## SOLUTION DE L'EXERCICE 10.9

1 - On peut obtenir les dérivées partielles de $f$ en $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{2} \times \mathbb{R}^{*}$ en dérivant l'expression $x_{1}x_{2}/x_{3}^{2}$ successivement par rapport à chacune des 3 variables en considérant à chaque fois les deux autres comme étant des constantes. On obtient 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}, x _ {3}) = \frac {x _ {2}}{x _ {3} ^ {2}}, \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}, x _ {3}) = \frac {x _ {1}}{x _ {3} ^ {2}}, \quad \frac {\partial f}{\partial x _ {3}} (x _ {1}, x _ {2}, x _ {3}) = - \frac {2 x _ {1} x _ {2}}{x _ {3} ^ {3}}.
$$

On en déduit que $\frac{\partial f}{\partial x_1}(1,1,1) = 1$ , $\frac{\partial f}{\partial x_2}(1,1,1) = 1$ et $\frac{\partial f}{\partial x_3}(1,1,1) = -2$ . 

2 - Les trois dérivées partielles de $f$ sont des applications continues sur l'ouvert $U = \mathbb{R}^{2} \times \mathbb{R}^{*}$ car il s'agit du quotient d'applications continues sur $\mathbb{R}^{3}$ dont le dénominateur ne s'annule pas sur $U$ . D'après le théorème 10.2, on en déduit que $f$ est de classe $\mathcal{C}^{1}$ sur $U$ . Elle est donc différentiable sur $U$ et en particulier en (1, 1, 1). On déduit de la question précédente et de la proposition 10.9 que 

$$
\mathrm{d} f _ {(1, 1, 1)}: (h _ {1}, h _ {2}, h _ {3}) \mapsto h _ {1} + h _ {2} - 2 h _ {3}.
$$

3 - La fonction $f$ n'est pas continue à l'origine car en restriction à la courbe paramétrée de l'espace dont un paramétrage est $\varphi : t \in \mathbb{R} \mapsto (\sqrt{t}, \sqrt{t}, t)$ et pour laquelle $(0, 0, 0) = \varphi(0)$ , la fonction $f$ vaut $f(\varphi(t)) = 1/t$ et cette quantité n'a pas de limite. Comme $f$ n'est pas continue à l'origine, d'après la proposition 10.2, $f$ n'est pas différentiable à l'origine. 

## SOLUTION DE L'EXERCICE 10.10

Notons $U$ l'ouvert $\mathbb{R}^* \times R$ . 

1 - On obtient la première dérivée partielle de $f$ en $(x_1, x_2) \in U$ en dérivant la quantité $x_1^2 \sin(x_2 / x_1)$ par rapport à la variable $x_1$ en supposant $x_2$ fixée. On obtient 

$$
\frac {\partial f}{\partial x _ {1}} \left(x _ {1}, x _ {2}\right) = 2 x _ {1} \sin \left(\frac {x _ {2}}{x _ {1}}\right) - x _ {2} \cos \left(\frac {x _ {2}}{x _ {1}}\right).
$$

Considérons à présent le cas où $(x_{1}, x_{2}) \notin U$ , autrement dit un point de la forme $(0, x_{2})$ avec $x_{2} \in \mathbb{R}$ . On a 

$$
\lim _ {h \to 0} \frac {f (h , x _ {2}) - f (0 , x _ {2})}{h} = \lim _ {h \to 0} h \sin \left(\frac {x _ {2}}{h}\right) = 0,
$$

ce qui prouve que la dérivée partielle de $f$ selon le premier vecteur de la base canonique de $\mathbb{R}^{2}$ existe en $(0,x_{2})$ et vaut 0. On en conclut que la première dérivée partielle d'ordre 1 de $f$ est : 

$$
\frac {\partial f}{\partial x _ {1}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} 2 x _ {1} \sin \left(\frac {x _ {2}}{x _ {1}}\right) - x _ {2} \cos \left(\frac {x _ {2}}{x _ {1}}\right) & \text { lorsque } x _ {1} \neq 0 \\ 0 & \text { lorsque } x _ {1} = 0 \end{array} . \right.
$$

De la même manière, on montre que la seconde dérivée partielle de $f$ est l'application 

$$
\frac {\partial f}{\partial x _ {2}}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left\{ \begin{array}{c l} x _ {1} \cos \left(\frac {x _ {2}}{x _ {1}}\right) & \text { lorsque } x _ {1} \neq 0 \\ 0 & \text { lorsque } x _ {1} = 0 \end{array} \right..
$$

2 - Évaluons la dérivée partielle seconde $\frac{\partial^2 f}{\partial x_2 \partial x_1}$ en $(0,0)$ ; on a $\frac{\partial^2 f}{\partial x_2 \partial x_1} = \frac{\partial}{\partial x_2} \left( \frac{\partial f}{\partial x_1} \right)$ et 

$$
\lim _ {h \to 0} \frac {\frac {\partial f}{\partial x _ {1}} (0 , h) - \frac {\partial f}{\partial x _ {1}} (0 , 0)}{h} = \lim _ {h \to 0} \frac {0 - 0}{h} = 0.
$$

On en déduit que $\frac{\partial^2 f}{\partial x_2 \partial x_1}(0, 0) = 0$ . De même, on a 

$$
\lim _ {h \to 0} \frac {\frac {\partial f}{\partial x _ {2}} (h , 0) - \frac {\partial f}{\partial x _ {2}} (0 , 0)}{h} = \lim _ {h \to 0} \frac {h \cos (0 / h) - 0}{h} = 1,
$$

$$
\mathrm {d^ {\prime} o \dot {u}}   \frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {2}} (0, 0) = 1.
$$

## SOLUTION DE L'EXERCICE 10.11

1 - L'application $f$ n'est pas injective sur $\mathbb{R}^3$ car $f(1,0,0) = (0,0,1) = f(1,2\pi,0)$ . L'application $f: \mathbb{R}^3 \to \mathbb{R}^3$ ne peut donc pas être un difféomorphisme. 

2 - Notons $U = \mathbb{R}_{+}^{*}\times ]0,2\pi [\times ]-\frac{\pi}{2},\frac{\pi}{2}$ . Vérifions que l'application $f$ est un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $f(U)$ . 

- L'application $f$ est une application de classe $\mathcal{C}^1$ sur $\mathbb{R}^3$ (c'est le produit d'applications de classe $\mathcal{C}^1$ sur $\mathbb{R}^3$ ), elle est donc aussi de classe $\mathcal{C}^1$ sur $U$ . 

- Le jacobien de $f$ a été calculé lors de l'exercice 10.7. On a montré que $\mathcal{J}_{f}(x_{1}, x_{2}, x_{3}) = -x_{1} \sin(x_{3})$ ; il ne s'annule pas pour $(x_{1}, x_{2}, x_{3}) \in U$ . 

- L'application $f$ est injective sur $U$ . En effet, supposons que $f(\mathbf{x}) = f(\mathbf{y})$ où $\mathbf{x} = (x_1, x_2, x_3) \in U$ et $\mathbf{y} = (y_1, y_2, y_3) \in U$ ; on a 

$$
\left\{ \begin{array}{l} x _ {1} \cos (x _ {2}) \sin (x _ {3}) = y _ {1} \cos (y _ {2}) \sin (y _ {3}), \\ x _ {1} \sin (x _ {2}) \sin (x _ {3}) = y _ {1} \sin (y _ {2}) \sin (y _ {3}), \\ x _ {1} \cos (x _ {3}) = y _ {1} \cos (y _ {3}). \end{array} \right.\tag{34}
$$

En effectuant la somme du carré de chacune de ces trois égalités, on obtient l'égalité $x_1^2 = y_1^2$ . Les deux réels $x_1$ et $y_1$ étant strictement positifs, on en déduit $x_1 = y_1$ . La dernière équation du système (34) devient $\cos(x_3) = \cos(y_3)$ mais puisque $x_3$ et $y_3$ sont dans l'intervalle $] - \pi/2, \pi/2[$ , on a nécessairement $x_3 = y_3$ . En reportant les égalités $x_1 = y_1$ et $x_3 = y_3$ dans les deux premières équations du système (34), on obtient $\cos(x_2) = \cos(y_2)$ et $\sin(x_2) = \sin(y_2)$ . Les réels $x_2$ et $y_2$ appartenant tous les deux à l'intervalle $]0, 2\pi[$ , on a $x_2 = y_2$ . Finalement on en conclut que $x = y$ et donc que la fonction $f$ est injective. 

## SOLUTION DE L'EXERCICE 10.12

L'application $f$ de classe $\mathcal{C}^{\infty}$ sur $] - 1, 1[^2]$ car c'est un quotient de deux applications de classe $\mathcal{C}^{\infty}$ sur $] - 1, 1[^2]$ dont la fonction au dénominateur ne s'annule pas sur $] - 1, 1[^2]$ . Les dérivées partielles premières de $f$ en $(x_1, x_2) \in ] - 1, 1[^2]$ , obtenue en dérivant l'expression de $f(x_1, x_2)$ par rapport à l'une des variables, en supposant l'autre fixée, sont : 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = \frac {3}{2} \frac {x _ {2} (2 x _ {1} + 2)}{\left((x _ {1} + 1) ^ {2} + x _ {2} ^ {2}\right) ^ {5 / 2}}
$$

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = - \frac {x _ {1} ^ {2} + 2 x _ {1} + 1 - 2 x _ {2} ^ {2}}{(x _ {1} ^ {2} + 2 x _ {1} + 1 + x _ {2} ^ {2}) ^ {5 / 2}}
$$

$$
J _ {f} (0, 0) = \binom{0}{- 1}.
$$

On en déduit que la matrice jacobienne de $f$ en $(0,0)$ est la matrice 

Les dérivées partielles secondes de $f(x_1, x_2) \in ] - 1, 1[^2 \text{ sont}$ 

$$
\begin{array}{r l} & {\frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} (x _ {1}, x _ {2}) = - 3 \frac {x _ {2} (4 x _ {1} ^ {2} + 8 x _ {1} + 4 - x _ {2} ^ {2})}{(x _ {1} ^ {2} + 2 x _ {1} + 1 + x _ {2} ^ {2}) ^ {7 / 2}}} \\ & {\frac {\partial^ {2} f}{\partial x _ {2} ^ {2}} (x _ {1}, x _ {2}) = 3 \frac {x _ {2} (3 x _ {1} ^ {2} + 6 x _ {1} + 3 - 2 x _ {2} ^ {2})}{(x _ {1} ^ {2} + 2 x _ {1} + 1 + x _ {2} ^ {2}) ^ {7 / 2}}} \\ & {\frac {\partial^ {2} f}{\partial x _ {1} x _ {2}} (x _ {1}, x _ {2}) = \frac {\partial^ {2} f}{\partial x _ {2} x _ {1}} (x _ {1}, x _ {2}) = 3 \frac {(x _ {1} + 1) (x _ {1} ^ {2} + 2 x _ {1} + 1 - 4 x _ {2} ^ {2})}{(x _ {1} ^ {2} + 2 x _ {1} + 1 + x _ {2} ^ {2}) ^ {7 / 2}}} \end{array}
$$

On en déduit que la matrice hessienne de $f$ en $(0,0)$ est : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} 0 & 3 \\ 3 & 0 \end{array} \right).
$$

La formule de Taylor à l'ordre 2 au voisinage de (0, 0) pour $f$ s'écrit 

$$
\begin{array}{r l r} & & {f (h _ {1}, h _ {2}) = f (0, 0) + \mathrm{J} _ {f} (0, 0) \left(h _ {1} \quad h _ {2}\right) + \frac {1}{2} \left( \begin{array}{l} h _ {1} \\ h _ {2} \end{array} \right) \dot {\mathrm{H}} _ {f} (0, 0) \left( \begin{array}{l l} h _ {1} & h _ {2} \end{array} \right)} \\ & & {+ \mathcal {O} _ {(0, 0)} (h _ {1} ^ {2} + h _ {2} ^ {2})} \\ & & {= - h _ {2} + 3 h _ {1} h _ {2} + \mathcal {O} _ {(0, 0)} (h _ {1} ^ {2} + h _ {2} ^ {2}).} \end{array}
$$

## SOLUTION DE L'EXERCICE 10.13

2 - Soit $h$ une fonction de la forme $h(x, y) = u(\sqrt{x^2 + y^2})$ . Exprimons le laplacien de la fonction $h$ en terme de dérivées de la fonction $u$ . En dérivant la relation $h(x, y) = u(\sqrt{x^2 + y^2})$ par rapport à la variable $x$ , on obtient pour tout $(x, y) \in \mathbb{R}_*^2$ 

$$
\frac {\partial h}{\partial x} (x, y) = \frac {x}{\sqrt {x ^ {2} + y ^ {2}}} u ^ {\prime} (\sqrt {x ^ {2} + y ^ {2}}).
$$

En dérivant à nouveau cette relation par rapport à la variable x, on obtient 

$$
\begin{array}{r} \frac {\partial^ {2} h}{\partial x ^ {2}} (x, y) = \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} u ^ {\prime} (\sqrt {x ^ {2} + y ^ {2}}) - \frac {x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {3 / 2}} u ^ {\prime} (\sqrt {x ^ {2} + y ^ {2}}) \\ + \frac {x ^ {2}}{x ^ {2} + y ^ {2}} u ^ {\prime \prime} (\sqrt {x ^ {2} + y ^ {2}}). \end{array}
$$

De même, on évalue la dérivée seconde de h par rapport à la variable y. En ajoutant les deux résultats, on a 

$$
\Delta h (x, y) = \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} u ^ {\prime} (\sqrt {x ^ {2} + y ^ {2}}) + u ^ {\prime \prime} (\sqrt {x ^ {2} + y ^ {2}}).
$$

Ainsi, l'application h est harmonique si et seulement si l'application u est solution sur $]0, +\infty[$ de l'équation différentielle $\frac{1}{r}u'(r) + u''(r) = 0$ . D'après la question précédente, la solution u de cette équation différentielle s'écrit sous la forme $u(r) = A \ln(r) + B$ , A et B étant deux constantes réelles quelconques. 

3 - On remarque que $((1 + t^{2})v'(t))' = 2tv'(t) + (1 + t^{2})v''(t)$ . On peut donc intégrer de la même manière que lors de la première question l'équation sur v. On obtient : 

$$
\exists (C, D) \in \mathbb {R} ^ {2}; v (t) = C \arctan (t) + D.
$$

4 - Soit $k$ une fonction du type $k(x,y)=v(y/x)$ où $v$ est une application définie sur $\mathbb{R}^{2}\setminus\{(0,y),y\in\mathbb{R}\}$ . En dérivant la relation $k(x,y)=v(y/x)$ par rapport à la variable $x$ et par rapport à la variable $y$ on a 

$$
\frac {\partial k}{\partial x} (x, y) = - \frac {y}{x ^ {2}} v ^ {\prime} \left(\frac {y}{x}\right) \quad \text { et } \quad \frac {\partial k}{\partial y} (x, y) = \frac {1}{x} v ^ {\prime} \left(\frac {y}{x}\right).
$$

En dérivant une seconde fois, on obtient 

$$
\frac {\partial^ {2} k}{\partial x ^ {2}} (x, y) = - \frac {2 y}{x ^ {3}} v ^ {\prime} \left(\frac {y}{x}\right) + \frac {y ^ {2}}{x ^ {4}} v ^ {\prime \prime} \left(\frac {y}{x}\right) \quad \text {et} \quad \frac {\partial^ {2} k}{\partial y ^ {2}} (x, y) = \frac {1}{x ^ {2}} v ^ {\prime \prime} \left(\frac {y}{x}\right).
$$

Ainsi pour tout $(x,y)\in \mathbb{R}^2\setminus \{(0,y);y\in \mathbb{R}\}$ on a la relation 

$$
\Delta k (x, y) = - \frac {1}{x ^ {2}} \left(2 \frac {y}{x} v ^ {\prime} \left(\frac {y}{x}\right) + \left(1 + \frac {y ^ {2}}{x ^ {2}}\right) v ^ {\prime \prime} \left(\frac {y}{x}\right)\right).
$$

Par conséquent l'application k est harmonique si et seulement si l'application v est solution sur R de l'équation différentielle $2tv'(t) + (1 + t^{2})v''(t) = 0$ . D'après la question précédente, la solution v de cette équation différentielle s'écrit sous la forme $v(t) = C \arctan(t) + D$ où C et D sont deux constantes réelles quelconques. 

5 - L'application $f_n$ est continue sur un ensemble fermé et borné (le disque $D$ ) on sait donc $^{(90)}$ qu'elle atteint ses bornes, et en particulier son maximum, sur $D$ . 

6 - La dérivée seconde de $f_n$ par rapport à la première variable au point $(a_n, b_n)$ est $^{(91)}$ la dérivée seconde de la fonction $x \mapsto f_n(x, b_n)$ au point $a_n$ . Puisque cette application atteint son maximum en $a_n$ , on sait $^{(92)}$ que la dérivée seconde y est négative $^{(93)}$ . On procède de la même manière pour la dérivée seconde par rapport à la variable $y$ . 

7 - Puisque l'application $f$ est harmonique, le laplacien de $f_n$ est égal à celui de la fonction $(x, y) \mapsto \frac{1}{n} (x^2 + y^2)$ , c'est-à-dire qu'il vaut $\Delta f_n = \frac{4}{n}$ . Au point $(a_n, b_n)$ on a donc une contradiction puisque d'une part $\Delta f_n(a_n, b_n) = \frac{4}{n} > 0$ et d'autre part d'après la question précédente 

$$
\Delta f _ {n} (a _ {n}, b _ {n}) = \frac {\partial^ {2} f _ {n}}{\partial x ^ {2}} (a _ {n}, b _ {n}) + \frac {\partial^ {2} f _ {n}}{\partial y ^ {2}} (a _ {n}, b _ {n}) \leqslant 0.
$$

On en déduit que le point $(a_{n}, b_{n})$ n'est pas à l'intérieur du disque D mais sur sa frontière : le cercle C. 

8 - D'après la caractérisation des compacts de $\mathbb{R}^n$ , voir le théorème 7.7, p. 415, un ensemble fermé et borné est un ensemble compact. Or le cercle $C$ est un ensemble borné (puisqu'il est contenu dans le disque $D$ ) et le cercle $C$ est un ensemble fermé $^{(94)}$ et par conséquent le cercle $C$ est un ensemble compact. D'après la définition d'un ensemble compact $^{(95)}$ , on en déduit que l'on peut extraire des deux suites $(a_n)_{n \in \mathbb{N}^*}$ et $(b_n)_{n \in \mathbb{N}^*}$ deux sous-suites $(a_{n_j})_{j \in \mathbb{N}^*}$ et $(b_{n_j})_{j \in \mathbb{N}^*}$ qui convergent et telles que les limites respectives $a$ et $b$ sont aussi dans $C$ . Soit $(x, y) \in D$ ; pour tout $j \in \mathbb{N}^*$ on a $f_{n_j}(a_{n_j}, b_{n_j}) \geqslant f_{n_j}(x, y)$ . En passant à la limite lorsque $j$ tend vers $+\infty$ , on obtient $f(a, b) \geqslant f(x, y)$ ce qui prouve que $(a, b)$ est un maximum pour l'application $f$ . 

9 - Considérons deux applications harmoniques dans $\mathbb{R}^2$ qui sont égales le long d'un cercle $\widetilde{C}$ . On va montrer que ces deux applications sont égales dans tout le disque $\widetilde{D}$ de frontière $\widetilde{C}$ . Notons $f$ la différence de ces deux applications. L'application $f$ est harmonique et nulle sur $\widetilde{C}$ . D'après les questions précédentes $^{(96)}$ , la maximum d'une fonction harmonique sur un disque est obtenu sur la frontière du disque. On en déduit $f \leqslant 0$ sur $\widetilde{D}$ . En considérant l'application $-f$ , qui est aussi harmonique et nulle sur $\widetilde{C}$ , on en déduit que $-f \leqslant 0$ sur $\widetilde{D}$ . Cela implique que $f = 0$ sur $\widetilde{D}$ . 

## SOLUTION DE L'EXERCICE 10.15

1 - Notons $f$ l'application $\mathrm{X} \in \mathcal{M}_{2}(\mathbb{R}) \mapsto \mathrm{X}^{2} \in \mathcal{M}_{2}(\mathbb{R})$ . Afin de déterminer la différentielle de l'application $f$ en $\mathrm{X} \in \mathcal{M}_{2}(\mathbb{R})$ on va $^{(97)}$ d'abord former, pour $\mathrm{H} \in \mathcal{M}_{2}(\mathbb{R})$ , la différence entre les termes $f(\mathrm{X} + \mathrm{H})$ et $f(\mathrm{X})$ puis identifier les « termes linéaires » en la variable H. En prenant garde au fait que la multiplication des matrices n'est pas une opération commutative, on obtient 

$$
f (\mathrm{X} + \mathrm{H}) - f (\mathrm{X}) = (\mathrm{X} + \mathrm{H}) ^ {2} - \mathrm{X} ^ {2} = \mathrm{XH} + \mathrm{HX} + \mathrm{H} ^ {2}.
$$

Il est aisé de vérifier que l'application $L_{\mathbf{X}}: \mathbf{H} \in \mathcal{M}_2(\mathbb{R}) \mapsto \mathbf{XH} + \mathbf{HX}$ est une application linéaire. Puisque l'ensemble $\mathcal{M}_2(\mathbb{R})$ est de dimension finie, cette application linéaire est une application continue : c'est naturellement le « bon candidat » pour être la différentielle de l'application $f$ en $\mathbf{X}$ . Pour le prouver, il faut montrer que le terme $\mathbf{H}^2$ obtenu en effectuant la différence $f(\mathbf{X} + \mathbf{H}) - f(\mathbf{X})$ est de la forme $\| \mathbf{H}\| \varepsilon (\mathbf{H})$ et que l'application $\varepsilon$ ainsi définie tend vers 0 en 0. Posons 

$$
\varepsilon : \mathrm{H} \in \mathcal {M} _ {2} (\mathbb {R}) \longmapsto \left\{ \begin{array}{c l} \frac {\mathrm{H} ^ {2}}{\| \mathrm{H} \|} & \text {si H\neq 0}, \\ 0 & \text {si H = 0}. \end{array} \right.
$$

La norme $\|\cdot\|$ utilisée ici peut être n'importe quelle norme sur l'ensemble $\mathcal{M}_{2}(\mathbb{R})$ car on sait qu'en dimension finie toutes les normes sont équivalentes. On peut choisir une des normes de la proposition 7.5 p. 365. On notera que pour de telles normes on a la propriété suivante $^{(98)}$ 

$$
\forall (\mathrm{C}, \mathrm{D}) \in \mathcal {M} _ {2} (\mathbb {R}) \| \mathrm{CD} \| \leqslant \| \mathrm{C} \| \| \mathrm{D} \|.
$$

On en déduit que pour tout $\mathrm{H} \in \mathcal{M}_2(\mathbb{R})$ , on a $\| \varepsilon(\mathrm{H}) \| \leqslant \| \mathrm{H}\|$ ce qui prouve que $\varepsilon(\mathrm{H})$ tend vers 0 lorsque $\mathrm{H}$ tend vers 0. Ainsi, la relation 

$$
f (\mathrm{X} + \mathrm{H}) - f (\mathrm{X}) = L _ {\mathrm{X}} (\mathrm{H}) + \| \mathrm{H} \| \varepsilon (\mathrm{H})
$$

montre que $f$ est différentiable sur $\mathcal{M}_n(\mathbb{R})$ et que $\mathrm{d}f_{\mathrm{X}} = L_{\mathrm{X}}$ . Au point $\mathrm{X} = \mathrm{A}_0$ on obtient 

$$
\mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{H}) = \mathrm{A} _ {0} \mathrm{H} + \mathrm{HA} _ {0}.
$$

2 - Ainsi en notant $^{(99)}$ H = $\begin{pmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{pmatrix}$ on a $\mathrm{d}f_{\mathrm{A}_{0}}(\mathrm{H}) = \begin{pmatrix} 2h_{11} & 3h_{12} \\ 3h_{21} & 4h_{22} \end{pmatrix}$ . On peut en déduire l'expression de la matrice de $df_{A_{0}}$ dans la base canonique $^{(100)}$ de $\mathcal{M}_{2}(\mathbb{R})$ : 

$$
\operatorname{Mat} (\mathrm{d} f _ {\mathrm{A} _ {0}}, \text {can}) = \left( \begin{array}{c c c c} 2 & 0 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 4 \end{array} \right)
$$

Le déterminant de cette matrice est non nul. Puisque $f$ est de classe $\mathcal{C}^{\infty}$ , on peut appliquer le théorème d'inversion locale : il existe un ouvert $U \subset \mathcal{M}_{2}(\mathbb{R})$ contenant $\mathrm{A}_{0}$ et un ouvert $V \subset \mathcal{M}_{2}(\mathbb{R})$ contenant $\mathrm{B}_{0}$ tels que la fonction $f$ soit un $\mathcal{C}^{1}$ -difféomorphisme de $U$ sur $V$ . En particulier, la fonction $f$ est une surjection sur $V$ : 

$$
\forall \mathrm{B} \in V \quad \exists \mathrm{X} \in U \mathrm{X} ^ {2} = f (\mathrm{X}) = \mathrm{B}.
$$

Par définition d'un ensemble ouvert $^{(101)}$ cela implique directement le résultat. 3 - Notons g l'application réciproque de f, définie grâce à la question précédente sur la boule ouverte de centre B $_{0}$ et de rayon $\alpha$ ; g est de classe $C^{\infty}$ et la formule de Taylor à l'ordre 2 s'écrit, pour tout B ∈ $\mathcal{M}_{2}(\mathbb{R})$ telle que $\|B - B_{0}\| \leqslant \alpha$ 

$$
\mathrm{X} = g (\mathrm{B}) = g (\mathrm{B} _ {0}) + \mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H}) + \frac {1}{2} \mathrm{d} ^ {2} g _ {\mathrm{B} _ {0}} (\mathrm{H}, \mathrm{H}) + \| \mathrm{H} \| ^ {2} \varepsilon (\mathrm{H})
$$

où $H = B - B_0$ et où $\varepsilon$ est une application de $\mathcal{M}_2(\mathbb{R})$ dans $\mathcal{M}_2(\mathbb{R})$ de limite nulle en 0. Évaluons les différents termes du membre de droite de cette relation. – Puisque $f(A_0) = B_0$ , on a $g(B_0) = A_0$ . Le coefficient en position (1,1) dans la matrice $A_0$ vaut 1. 

- D'après la proposition 10.6 de la page 619 on a $\mathrm{d}(g \circ f)_{\mathrm{A}_0} = \mathrm{d}g_{\mathrm{B}_0} \circ \mathrm{d}f_{\mathrm{A}_0}$ . Puisque $g$ est la réciproque de $f$ , on a aussi $\mathrm{d}(g \circ f)_{\mathrm{A}_0} = \mathrm{d}(\mathrm{id})_{\mathrm{A}_0} = \mathrm{id}$ de sorte que $\mathrm{d}g_{\mathrm{B}_0} = (\mathrm{d}f_{\mathrm{A}_0})^{-1}$ . D'après l'expression matricielle de la différentielle $\mathrm{d}f_{\mathrm{A}_0}$ , on en déduit l'expression matricielle de $(\mathrm{d}f_{\mathrm{A}_0})^{-1}$ : 

$$
(\mathrm{d} f _ {\mathrm{A} _ {0}}) ^ {- 1} (\mathrm{H}) = \left( \begin{array}{c c} \frac {1}{2} h _ {1 1} & \frac {1}{3} h _ {1 2} \\ \frac {1}{3} h _ {2 1} & \frac {1}{4} h _ {2 2} \end{array} \right).
$$

$$
\mathrm{E} _ {1 1} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} _ {1 2} = \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} _ {2 1} = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) \quad \text {et} \quad \mathrm{E} _ {2 2} = \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right).
$$

Par conséquent que le coefficient en position (1,1) dans la matrice $\mathrm{d}g_{\mathrm{B}_{0}}(\mathrm{H})$ vaut $\frac{1}{2}h_{11}$ . 

- De manière générale, la différentielle de l'application $g$ en $B \in \mathcal{M}_n(\mathbb{R})$ vaut $\mathrm{d}g_{\mathrm{B}} = (\mathrm{d}f_{g(\mathrm{B})})^{-1}$ . On peut ainsi écrire $\mathrm{d}g = \Phi \circ \mathrm{d}f \circ g$ où $\Phi$ désigne l'application définie sur l'ensemble $E^*$ des éléments inversibles de $E = L(\mathcal{M}_n(\mathbb{R}), \mathcal{M}_n(\mathbb{R}))$ par $\Phi : \Lambda \in E^* \mapsto \Lambda^{-1} \in E^*$ . En utilisant la proposition 10.6 de la page 619, on calcule la différentielle de $\mathrm{d}g$ , c'est-à-dire $\mathrm{d}^2 g$ comme la différentielle d'applications composées. On a $\mathrm{d}^2 g_{\mathrm{B}_0} = \mathrm{d}\Phi_{\mathrm{d}f_{g(\mathrm{B}_0)}} \circ \mathrm{d}^2 f_{g(\mathrm{B}_0)} \circ \mathrm{d}g_{\mathrm{B}_0}$ , c'est-à-dire $\mathrm{d}^2 g_{\mathrm{B}_0} = \mathrm{d}\Phi_{\mathrm{d}f_{\mathrm{A}_0}} \circ \mathrm{d}^2 f_{\mathrm{A}_0} \circ \mathrm{d}g_{\mathrm{B}_0}$ . 

Remarquons tout d'abord $^{(102)}$ que l'application $\Phi$ est différentiable et que pour tout $\Lambda \in E^{*}$ on a 

$$
\mathrm{d} \Phi_ {\Lambda}: \Psi \in E \longmapsto - \Lambda^ {- 1} \Psi \Lambda \in E.
$$

Calculons maintenant la différentielle $d^{2}f_{A_{0}}$ . Cette différentielle seconde est la différentielle de l'application F = df évaluée en $A_{0}$ . Puisque l'application F a été déterminée lors de la première question, on évalue, pour $(\mathrm{H}, \mathrm{K}) \in \mathcal{M}_{n}(\mathbb{R})^{2}$ , la quantité 

$$
\begin{array}{r l} & {\big (F (\mathrm{A} _ {0} + \mathrm{K}) - F (\mathrm{A} _ {0}) \big) \mathrm{H} = \big (\mathrm{d} f _ {\mathrm{A} _ {0} + \mathrm{K}} - \mathrm{d} f _ {\mathrm{A} _ {0}} \big) \mathrm{H}} \\ & {\qquad = (\mathrm{A} _ {0} + \mathrm{K}) \mathrm{H} + \mathrm{H} (\mathrm{A} _ {0} + \mathrm{K}) - \mathrm{A} _ {0} \mathrm{H} - \mathrm{HA} _ {0}} \\ & {\qquad = \mathrm{HK} + \mathrm{KH}.} \end{array}
$$

On en déduit que, l'application $f$ est deux fois différentiable et $\mathrm{d}^{2}f_{\mathrm{A}_{0}}$ est l'application 

$$
\mathrm{d} ^ {2} f _ {\mathrm{A} _ {0}}: (\mathrm{H}, \mathrm{K}) \in \mathcal {M} _ {n} (\mathbb {R}) \times \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \mathrm{HK} + \mathrm{KH}.
$$

Ainsi, pour tout $(\mathrm{H},\mathrm{K})\in \mathcal{M}_n(\mathbb{R})\times \mathcal{M}_n(\mathbb{R})$ , on a 

$$
\begin{array}{r l} \mathrm{d} ^ {2} g _ {\mathrm{B} _ {0}} (\mathrm{H}, \mathrm{K}) & = - (\mathrm{d} f _ {\mathrm{A} _ {0}}) ^ {- 1} \left(\mathrm{d} ^ {2} f _ {\mathrm{A} _ {0}} \circ \mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H})\right) \mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{K}) \\ & = - (\mathrm{d} f _ {\mathrm{A} _ {0}}) ^ {- 1} \left(\mathrm{d} ^ {2} f _ {\mathrm{A} _ {0}} (\mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H}), \mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{K}))\right) \\ & = - (\mathrm{d} f _ {\mathrm{A} _ {0}}) ^ {- 1} \left(\mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H}) \mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{K}) + \mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{K}) \mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H})\right). \end{array}
$$

En particulier, pour tout $\mathbf{H} \in \mathcal{M}_n(\mathbb{R})$ , on obtient 

$$
\mathrm{d} ^ {2} g _ {\mathrm{B} _ {0}} (\mathrm{H}, \mathrm{H}) = - 2 \left(\mathrm{d} f _ {\mathrm{A} _ {0}}\right) ^ {- 1} \left(\mathrm{d} g _ {\mathrm{B} _ {0}} (\mathrm{H}) \mathrm{d} f _ {\mathrm{A} _ {0}} (\mathrm{H})\right).
$$

Ainsi en utilisant les relations déterminées auparavant pour les matrices $\mathrm{d}f_{\mathrm{A}_{0}}(\mathrm{H})$ et $\mathrm{d}g_{\mathrm{B}_{0}}(\mathrm{H})$ , on en déduit que le coefficient en position (1,1) dans la matrice $\mathrm{d}^{2}g_{\mathrm{B}_{0}}(\mathrm{H},\mathrm{H})$ vaut $-h_{11}^{2}-h_{12}h_{21}$ . 

On en conclut que le développement demandé est 

$$
x _ {1 1} = 1 + \frac {1}{2} h _ {1 1} - \frac {1}{2} \left(h _ {1 1} ^ {2} + h _ {1 2} h _ {2 1}\right) + \| \mathrm{H} \| ^ {2} \varepsilon_ {1 1} (\mathrm{H}),
$$

où $\varepsilon_{11}(\mathbf{H})$ correspond à la composante en position (1, 1) de la matrice $\varepsilon(\mathbf{H})$ . L'application $\varepsilon_{11}$ ainsi définie satisfait $\lim_{\mathbf{H}\to 0}\varepsilon_{11}(\mathbf{H}) = 0$ . 

