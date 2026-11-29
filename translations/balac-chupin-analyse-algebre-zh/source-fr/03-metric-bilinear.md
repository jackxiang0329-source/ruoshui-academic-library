# Espaces métriques et espaces vectoriels normés

## 7.1 Distance et espace métrique

Nous avons étudié dans le cours de première année la notion de limite et de continuité pour les fonctions de la variable réelle ainsi que la notion de convergence pour les suites numériques réelles. On a pu constater qu'intervenait de façon prépondérante dans leur définition et dans l'étude de leurs propriétés la notion de distance entre deux nombres réels. Cette distance entre deux nombres réels $x$ et $y$ définie à l'aide de la valeur absolue par $|x - y|$ possède les propriétés suivantes : c'est une quantité positive qui est nulle si et seulement si les deux réels sont égaux, elle est symétrique (la distance $|x - y|$ entre $x$ et $y$ est la même que celle $|y - x|$ entre $y$ et $x$ ) et la distance entre $x$ et $y$ est toujours inférieure à celle séparant $x$ et $z$ d'une part et $z$ et $y$ d'autre part (c'est l'inégalité triangulaire $|x - y| \leqslant |x - z| + |z - y|$ ). Nous avons par ailleurs pu constater que la notion de limite et de continuité pour les fonctions de la variable complexe ainsi que la notion de convergence pour les suites numériques complexes étaient également basées sur la notion de distance entre deux nombres complexes. Cette distance définie à l'aide du module possédait des propriétés analogues à celles énumérées ici pour la distance entre réels. 

Ces constatations motivent l'introduction d'une notion générale de distance sur un ensemble quelconque afin de pouvoir définir la notion de limite pour une fonction définie sur un ensemble autre que R ou C (on pense en particulier à $R^{2}$ ou $R^{3}$ pour la modélisation de phénomènes physiques) ou celle de convergence d'une suite sur un tel ensemble. 

DÉFINITION 7.1 On appelle distance sur un ensemble $E$ non vide toute application $d$ de $E^{2}$ dans $\mathbb{R}$ qui vérifie les conditions suivantes $^{(1)}$ : 

$$
1. \forall (x, y) \in E ^ {2} \quad d (x, y) \geqslant 0;
$$

$$
2. \forall (x, y) \in E ^ {2} \quad (d (x, y) = 0 \Longleftrightarrow x = y);
$$

$$
3. \forall (x, y) \in E ^ {2} d (x, y) = d (y, x);
$$

$$
4. \forall (x, y, z) \in E ^ {3} d (x, y) \leqslant d (x, z) + d (z, y).
$$

Un ensemble E muni d'une distance d est appelé un espace métrique et est noté $(E, d)$ . 

Remarque La première condition de la définition 7.1 est appelée condition de positivité, la deuxième condition de séparation et la troisième condition de symétrie ; la quatrième condition est appelée première inégalité triangulaire. ◊ 

## Exemples

1. L'application $d: (x, y) \in \mathbb{R}^2 \times \mathbb{R}^2 \mapsto \sqrt{(y_1 - x_1)^2 + (y_2 - x_2)^2}$ où $(x_1, x_2)$ et $(y_1, y_2)$ désignent respectivement les coordonnées de $x$ et de $y$ est une distance sur $\mathbb{R}^2$ appelée distance euclidienne dans le plan. Il est clair que l'application $d$ est à valeurs positives et que la condition de symétrie est satisfaire par $d$ . De plus, on a $d(x, y) = 0$ si et seulement si $(y_1 - x_1)^2 + (y_2 - x_2)^2 = 0$ ; une somme de termes positifs étant nulle si et seulement si chacun de ses termes est nulle, l'égalité précédente a lieu uniquement lorsque $x_1 = y_1$ et $x_2 = y_2$ . On a donc bien $d(x, y) = 0$ si et seulement si $x = y$ . Il reste à établir l'inégalité triangulaire pour $d$ . Pour $x = (x_1, x_2), y = (y_1, y_2)$ et $z = (z_1, z_2)$ dans $\mathbb{R}^2$ on a 

$$
\begin{array}{r c l} d (x, y) ^ {2} & = & (y _ {1} - x _ {1}) ^ {2} + (y _ {2} - x _ {2}) ^ {2} \\ & = & \overbrace {\big ((y _ {1} - z _ {1}) + (z _ {1} - x _ {1}) \big) ^ {2}} ^ {= 0} + \overbrace {\big ((y _ {2} - z _ {2}) + (z _ {2} - x _ {2}) \big) ^ {2}} ^ {= 0} \\ & = & \underbrace {(x _ {1} - z _ {1}) ^ {2} + (x _ {2} - z _ {2}) ^ {2}} _ {= d (x, z) ^ {2}} + \underbrace {(y _ {1} - z _ {1}) ^ {2} + (y _ {2} - z _ {2}) ^ {2}} _ {= d (z, y) ^ {2}} \\ & & + 2 \underbrace {\big ((y _ {1} - z _ {1}) (z _ {1} - x _ {1}) + (y _ {2} - z _ {2}) (z _ {2} - x _ {2}) \big)} _ {= \alpha} \end{array}
$$

et d'après l'inégalité de Cauchy-Schwarz $^{(2)}$ , on a 

$$
\begin{array}{r c l} \alpha & \leqslant & \big ((y _ {1} - z _ {1}) ^ {2} + (y _ {2} - z _ {2}) ^ {2} \big) ^ {\frac {1}{2}} \times \big ((z _ {1} - x _ {1}) ^ {2} + (z _ {2} - x _ {2}) ^ {2} \big) ^ {\frac {1}{2}} \\ & = & d (y, z)   d (z, x). \end{array}
$$

On en déduit que 

$$
d (x, y) ^ {2} \leqslant d (x, z) ^ {2} + d (z, y) ^ {2} + 2 d (y, z) d (z, x) = \bigl (d (x, z) + d (z, y) \bigr) ^ {2};
$$

comme toutes les quantités sont positives, on a $d(x,y) \leqslant d(x,z) + d(z,y)$ . L'inégalité triangulaire pour $d$ est établie. 

2. On vérifie aisément à partir des propriétés de la valeur absolue que l'application $d:(x,y)\in\mathbb{R}^{2}\times\mathbb{R}^{2}\mapsto|y_{1}-x_{1}|+|y_{2}-x_{2}|$ où $(x_{1},x_{2})$ et $(y_{1},y_{2})$ désignent les coordonnées de $x$ et $y$ est également une distance sur $\mathbb{R}^{2}$ . 

3. Si $E$ est un ensemble non vide, l'application $d$ de $E^2$ dans $\mathbb{R}^+$ définie par $d(x,y) = 1$ si $x \neq y$ et 0 si $x = y$ est une distance sur $E$ appelée distance discrète. Cette distance est souvent utilisée pour construire des contre-exemples. 

Nous avons évoqué en introduction le fait que l'application $(x,y)\in\mathbb{R}^{2}\mapsto|x-y|$ définit une distance sur R. Cette distance est qualifiée de distance « usuelle » (ou « canonique ») sur R mais l'ensemble des réels peut être muni d'autres distances comme par exemple celle définie dans l'exercice suivant. 

Exercice 7.1 Montrer que l'application 

$$
d: (x, y) \in \mathbb {R} ^ {2} \longmapsto \ln \left(1 + \frac {| x - y |}{1 + | x - y |}\right)
$$

définit une distance dans $\mathbb{R}$ . 

D'une façon générale, si $f$ est une application injective définie sur $\mathbb{R}$ à valeurs dans $\mathbb{R}$ alors l'application $d: (x, y) \in \mathbb{R}^2 \mapsto |f(x) - f(y)|$ est une distance sur $\mathbb{R}$ . En effet, il résulte des propriétés de la valeur absolue que pour tout $(x, y) \in \mathbb{R}^2$ on a $d(x, y) \geqslant 0$ et $d(x, y) = d(y, x)$ . Par ailleurs, $d(x, y) = 0$ si et seulement si $f(x) = f(y)$ ; sous l'hypothèse que $f$ est une application injective $^{(3)}$ cette dernière relation équivaut à $x = y$ . Enfin, pour tout $(x, y, z) \in \mathbb{R}^3$ on obtient en utilisant les propriétés de la valeur absolue $^{(4)}$ , 

$$
\begin{array}{r c l} d (x, y) & = & | f (x) - f (y) | = | f (x) - f (z) + f (z) - f (y) | \\ & \leqslant & | f (x) - f (z) | + | f (\dot {z}) - f (y) | = d (x, z) + d (z, y). \end{array}
$$

Par exemple, l'application arc-tangente étant injective de $\mathbb{R}$ dans ] - $\frac{\pi}{2}$ , $\frac{\pi}{2}$ [, l'application $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ est une distance sur $\mathbb{R}$ . 

Sur le même principe, l'application f de $\overline{R}$ dans $[-1,1]$ définie par $^{(5)}$ 

$$
f (x) = \frac {x}{1 + | x |} \text { si } x \in \mathbb {R} \quad \text { et } f (+ \infty) = 1, f (- \infty) = - 1
$$

étant injective, l'application $d:(x,y)\in\overline{\mathbb{R}}\times\overline{\mathbb{R}}\mapsto|f(x)-f(y)|$ est une distance sur $\overline{\mathbb{R}}$ . 

## Exercice 7.2

1 - Montrer que si $\phi$ est une application de $[0, +\infty[$ dans $\mathbb{R}$ , strictement croissante, vérifiant $\phi(0) = 0$ et $\phi(u + v) \leqslant \phi(u) + \phi(v)$ pour tout $(u, v) \in [0, +\infty[^2]$ alors l'application $d: (x, y) \in \mathbb{R}^2 \mapsto \phi(|x - y|)$ est une distance sur $\mathbb{R}$ . 

2 - En déduire que $(x,y)\in \mathbb{R}^2\mapsto \frac{|x - y|}{1 + |x - y|}$ est une distance sur $\mathbb{R}$ . 

3 - Plus généralement, montrer que si $\delta$ est une distance sur $\mathbb{R}$ alors $d:(x,y)\in\mathbb{R}^{2}\mapsto\phi(\delta(x,y))$ est aussi une distance sur $\mathbb{R}$ . 

Bien entendu, il existe de nombreux ensembles autres de $\mathbb{R}$ ou $\mathbb{C}$ qui peuvent être munis de distances. On peut en particulier introduire des distances sur des ensembles de fonctions comme l'illustrent les exemples suivants. 

Exemples On désigne par $a$ et $b$ deux réels tels que $a < b$ . 

1. L'application 

$$
\boxed {d _ {1}: (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \times \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \longmapsto \int_ {a} ^ {b} | f (x) - g (x) | \mathrm{d} x}
$$

est une distance sur l'ensemble $\mathcal{C}^{0}([a,b],\mathbb{R})$ des applications continues sur $[a,b]$ , à valeurs réelles. Remarquons que pour tous $f$ et $g$ appartenant à $\mathcal{C}^{0}([a,b],\mathbb{R})$ , l'application $f: x \in [a,b] \mapsto |f(x) - g(x)|$ est continue et donc Riemann-intégrable $^{(6)}$ sur $[a,b]$ . Par conséquent $d_{1}(f,g)$ est bien définie, voir la figure 1. Vérifions que $d_{1}$ satisfait aux quatre conditions de la définition 7.1. 

- Si $f$ et $g$ sont deux applications continues sur $[a, b]$ alors l'application $x \in [a, b] \mapsto |f(x) - g(x)|$ étant continue et positive sur l'intervalle $[a, b]$ , on a $^{(7)}$ d'une part $\int_{a}^{b} |f(x) - g(x)| \, \mathrm{d}x \geqslant 0$ et d'autre part 

$$
\int_ {a} ^ {b} | f (x) - g (x) | \mathrm{d} x = 0 \iff \forall x \in [ a, b ] \quad | f (x) - g (x) | = 0 \iff f = g,
$$

autrement dit: $d_{1}(f,g) \geqslant 0$ et $(d_{1}(f,g) = 0 \Leftrightarrow f = g)$ . 

- Soit $(f,g)\in \mathcal{C}^0 ([a,b],\mathbb{R})^2$ ; pour tout réel $x\in [a,b]$ on a $|f(x) - g(x)| = |g(x) - f(x)|$ ce qui implique que $d_{1}(f,g) = d_{1}(g,f)$ . 

- Pour $(f,g,h)\in\mathcal{C}^{0}([a,b],\mathbb{R})^{3}$ on obtient en utilisant la première inégalité triangulaire pour la valeur absolue: 

$$
\forall x \in [ a, b ] \quad | f (x) - h (x) | \leqslant | f (x) - g (x) | + | g (x) - h (x) |.
$$

On en déduit $^{(8)}$ que : 

$$
\int_ {a} ^ {b} | f (x) - h (x) | \mathrm{d} x \leqslant \int_ {a} ^ {b} | f (x) - g (x) | \mathrm{d} x + \int_ {a} ^ {b} | g (x) - h (x) | \mathrm{d} x,
$$

autrement dit que: $d_{1}(f,h)\leqslant d_{1}(f,g) + d_{1}(g,h)$ . 

2. L'application 

$$
d _ {\infty}: (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \times \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \longmapsto \sup _ {x \in [ a, b ]} | f (x) - g (x) |
$$

est également une distance sur $\mathcal{C}^0([a,b],\mathbb{R})$ appelée distance de la convergence uniforme. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/5d603a532c0f1172151693c84b2c94e6e0295756b8f89a274d210f917eb046b4.jpg)



Fig. 1 Illustration graphique des distances $d_{\infty}(f, g)$ et $d_1(f, g)$ (valeur de l'aire grisée) entre les applications $f$ et $g$ .


Si $f$ et $g$ appartiennent à $\mathcal{C}^{0}([a,b],\mathbb{R})$ alors la fonction $f - g$ est continue sur l'intervalle fermé borné $[a,b]$ . Elle est donc bornée $^{(9)}$ et atteint ses bornes. La quantité 

$$
d _ {\infty} (f, g) = \sup _ {x \in [ a, b ]} | f (x) - g (x) | = \max _ {x \in [ a, b ]} | f (x) - g (x) |
$$

est bien définie, voir la figure 1. Vérifions que $d_{\infty}$ satisfait aux quatre conditions de la définition 7.1. 

- On a clairement $d_{\infty}(f,g) \geqslant 0$ pour tout $(f,g) \in \mathcal{C}^0([a,b],\mathbb{R})^2$ . 

- Supposons que $d_{\infty}(f, g) = 0$ ; on a alors $\max_{x \in [a, b]} |f(x) - g(x)| = 0$ , ce qui implique que pour tout $x \in [a, b]$ on a $|f(x) - g(x)| = 0$ , autrement dit que $f = g$ . La réciproque est quant à elle évidente : si $f = g$ alors $\max_{x \in [a, b]} |f(x) - g(x)| = 0$ . 

- Soit $(f,g)\in \mathcal{C}^0 ([a,b],\mathbb{R})^2$ ; pour tout réel $x\in [a,b]$ on a $|f(x) - g(x)| = |g(x) - f(x)|$ donc $\max_{x\in [a,b]}|f(x) - g(x)| = \max_{x\in [a,b]}|g(x) - f(x)|$ . On en déduit que $d_{\infty}(f,g) = d_{\infty}(g,f)$ . 

- Pour tout $(f,g,h)\in \mathcal{C}^0 ([a,b],\mathbb{R})^3$ on $a:$ 

$$
\forall x \in [ a, b ] \quad | f (x) - h (x) | \leqslant | f (x) - g (x) | + | g (x) - h (x) |.
$$

Or, pour tout $x \in [a, b]$ 

$$
| f (x) - g (x) | \leqslant \max _ {y \in [ a, b ]} | f (y) - g (y) | = d _ {\infty} (f, g)
$$

et 

$$
| g (x) - h (x) | \leqslant \max _ {y \in [ a, b ]} | g (y) - h (y) | = d _ {\infty} (g, h).
$$

On en déduit donc que $|f(x) - g(x)| \leqslant d_{\infty}(f, g) + d_{\infty}(g, h)$ pour tout $x \in [a, b]$ . Cela implique que $\max_{x \in [a, b]} |f(x) - g(x)| \leqslant d_{\infty}(f, g) + d_{\infty}(g, h)$ , autrement dit que $d_{\infty}(f, h) \leqslant d_{\infty}(f, g) + d_{\infty}(g, h)$ . 

Exercice 7.3 Montrer que l'application 

$$
d _ {2}: (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \times \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \longmapsto \left(\int_ {a} ^ {b} (f (x) - g (x)) ^ {2} \mathrm{d} x\right) ^ {\frac {1}{2}}
$$

est une distance sur $\mathcal{C}^{0}([a,b],\mathbb{R})$ . 

## Remarques

1. On vérifie sans difficulté que si $d_{1}$ et $d_{2}$ sont deux distances sur un ensemble E alors $d_{1} + d_{2}$ est aussi une distance sur E. De plus, si $\lambda$ est un réel strictement positif alors $\lambda d_{1}$ est une distance sur E. 

2. Si $(E,d)$ est un espace métrique et $A$ est un sous-ensemble de $E$ , la restriction de l'application $d$ à l'ensemble $A\times A$ qui est définie par $d_A(x,y) = d(x,y)$ pour tout $(x,y)\in A^2$ est une distance sur $A$ . On qualifie $(A,d)$ de sous-espace métrique de $(E,d)$ . Par exemple l'ensemble $\mathbb{Q}$ des nombres rationnels muni de la distance $d_{\mathbb{Q}}:(x,y)\in \mathbb{Q}^2\mapsto |x - y|$ est un sous-espace métrique de $\mathbb{R}$ muni de la distance usuelle $d:(x,y)\in \mathbb{R}^2\mapsto |x - y|$ . 

La distance de Hamming qui est utilisée en informatique et dans les télécommunications joue un rôle très important en théorie des codes correcteurs. Elle permet de quantifier la différence entre deux séquences de symboles. Si on pose $a = a_0 \ldots a_n$ et $b = b_0 \ldots b_n$ , où les $a_i$ et $b_i$ sont des symboles appartenant à un ensemble A ( $A = \{0,1\}$ dans le cas de bits en informatique), la distance de Hamming est définie par : $d(a,b) = \text{Card}\{i; a_i \neq b_i\}$ . Si on considère les séquences binaires suivantes : $a = 0\ 0\ 0\ 1\ 1\ 1$ et $b = 1\ 1\ 0\ 1\ 0\ 1\ 1$ on a $d(a,b) = 3$ ; il y a 3 bits qui diffèrent. 

En infographie, elle est utilisée pour comparer deux images et quantifier la façon dont ces deux images diffèrent. Calculer la distance de Hamming entre deux images revient à comptabiliser le nombre de pixels dont la couleur diffère. Par exemple, la distance de Hamming entre les deux images de gauche sur la figure 2 vaut 4078 : il y a 4078 pixels qui diffèrent entre les deux images qui sont chacune constituées de $512^{2}$ pixels. L'image de droite indique les pixels qui diffèrent entre les deux images. Bien entendu, en pratique on essaie d'avoir une valeur relative qui ne dépende pas du nombre de pixel des deux images. Dans notre cas la distance de Hamming relative est $4078/512^{2} = 0.0156$ . 

Ainsi définie, la distance de Hamming relative est une application à valeurs dans [0,1]. La valeur 0 est atteinte lorsque les deux images sont identiques alors que la valeur 1 est atteinte dans le cas où aucun des pixels entre les deux images est identique. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/b71324e379055275dd213bbf593b5b2d0d912fe8d6fa72f2a80416980c4bd33c.jpg)



Fig. 2 Illustration de l'utilisation de la distance de Hamming en infographie.


## Exercice 7.4

1 - Montrer que quelle que soit la suite numérique $(u_n)_n$ , la série $\sum_{n} \frac{1}{2^n} \frac{|u_n|}{1 + |u_n|}$ converge. 

2 - Montrer que sur l'ensemble des suites numériques $\mathcal{S}(\mathbb{K})$ , l'application $d: ((u_n)_n, (v_n)_n) \in \mathcal{S}(\mathbb{K})^2 \mapsto \sum_{n=0}^{+\infty} \frac{1}{2^n} \frac{|u_n - v_n|}{1 + |u_n - v_n|}$ est une distance $^{(10)}$ . 

PROPOSITION 7.1 (Seconde inégalité triangulaire)
Soit $(E,d)$ un espace métrique; pour tout $(x,y,z)\in E^{3}$ on a 

$$
\left| d (x, z) - d (y, z) \right| \leqslant d (x, y).
$$

Démonstration Remarquons pour commencer que, sans restreindre la portée de la démonstration, on peut supposer que $d(x,z) - d(y,z)$ est positif car si l'on se donne trois éléments quelconques de l'ensemble $E$ , on peut appeler $z$ l'un des trois et nommer $x$ celui des deux autres éléments dont la distance à $z$ est la plus grande. En utilisant la première inégalité triangulaire (quatrième condition de la définition 7.1), on obtient 

$$
d (x, z) \leqslant d (x, y) + d (y, z)
$$

et par conséquent $d(x,z) - d(y,z) \leqslant d(x,y)$ . Comme par hypothèse le réel $d(x,z) - d(y,z)$ est positif, on a $d(x,z) - d(y,z) = |d(x,z) - d(y,z)|$ et le résultat est démontré. 

Remarque Si $E$ est l'ensemble $\mathbb{R}$ muni de la distance définie par $d:(x,y)\in\mathbb{R}^{2}\mapsto|x-y|$ alors en prenant $z=0$ , la relation de la proposition 7.1 indique que pour tout $(x,y)\in\mathbb{R}^{2}$ on a 

$$
\left| \left| x \right| - \left| y \right| \right| \leqslant | x - y |.
$$

On retrouve la seconde inégalité triangulaire pour les réels $^{(11)}$ . 

Il arrive parfois que deux distances différentes $d_{1}$ et $d_{2}$ sur un même ensemble $E$ soient assez « ressemblantes » pour que les espaces métriques $(E,d_{1})$ et $(E,d_{2})$ possèdent certaines propriétés communes. On définit ainsi la notion de distances équivalentes. 

## DÉFINITION 7.2 (Distances équivalentes)

On dit que deux distances $d_{1}$ et $d_{2}$ sur un ensemble $E$ sont équivalentes s'il existe deux réels strictement positifs $C_{1}$ et $C_{2}$ tels que 

$$
\forall (x, y) \in E ^ {2} \quad C _ {1} d _ {1} (x, y) \leqslant d _ {2} (x, y) \leqslant C _ {2} d _ {1} (x, y).
$$

## Remarques

1. Sur l'ensemble des distances sur un ensemble $E$ donné, la relation « être équivalentes à » est une relation réflexive (une distance est équivalente à elle même), symétrique (si une distance $d_1$ est équivalente à une distance $d_2$ , cette dernière est également équivalente à la distance $d_1$ ) et transitive (si $d_1$ est une distance équivalente à $d_2$ et que $d_2$ est équivalente à $d_3$ alors $d_1$ est équivalente à $d_3$ ). Il s'agit donc d'une relation d'équivalence $^{(12)}$ . La propriété de symétrie indique en particulier que pour montrer que deux distances $d_1$ et $d_2$ sont équivalentes, il faut et il suffit d'établir que l'une des deux assertions suivantes est vraie : 

$$
\exists (C _ {1}, C _ {2}) \in \mathbb {R} _ {+} ^ {* 2} \quad \forall (x, y) \in E ^ {2} \quad C _ {1} d _ {1} (x, y) \leqslant d _ {2} (x, y) \leqslant C _ {2} d _ {1} (x, y)
$$

$$
\text { ou } \quad \exists (C _ {3}, C _ {4}) \in \mathbb {R} _ {+} ^ {* 2} \quad \forall (x, y) \in E ^ {2} \quad C _ {3}   d _ {2} (x, y) \leqslant d _ {1} (x, y) \leqslant C _ {4}   d _ {2} (x, y).
$$

2. Pour montrer que deux distances ne sont pas équivalentes, il faut et il suffit de montrer que l'une des deux assertions suivantes est vraie : 

$$
\forall C _ {1} \in \mathbb {R} _ {+} ^ {*} \quad \exists (x, y) \in E ^ {2} \qquad C _ {1} d _ {1} (x, y) > d _ {2} (x, y)
$$

$$
\text { ou } \quad \forall C _ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists (x, y) \in E ^ {2} \qquad d _ {1} (x, y) > C _ {2}   d _ {2} (x, y).
$$

## Exemples

1. Les deux applications $d_1: (x, y) \in \mathbb{R}^2 \times \mathbb{R}^2 \mapsto |y_1 - x_1| + |y_2 - x_2|$ et $d_2: (x, y) \in \mathbb{R}^2 \times \mathbb{R}^2 \mapsto \sqrt{(y_1 - x_1)^2 + (y_2 - x_2)^2}$ où $(x_1, x_2)$ et $(y_1, y_2)$ désignent respectivement les composantes de $x$ et $y$ , sont des distances équivalentes sur $\mathbb{R}^2$ . En effet, la relation $\sqrt{a^2 + b^2} \leqslant |a| + |b| \leqslant \sqrt{2} \sqrt{a^2 + b^2}$ valable $^{(13)}$ pour tous réels $a, b$ implique que pour tous $x, y \in \mathbb{R}^2$ , on a 

$$
\sqrt {(y _ {1} - x _ {1}) ^ {2} + (y _ {2} - x _ {2}) ^ {2}} \leqslant | y _ {1} - x _ {1} | + | y _ {2} - x _ {2} | \leqslant \sqrt {2} \sqrt {(y _ {1} - x _ {1}) ^ {2} + (y _ {2} - x _ {2}) ^ {2}}.
$$

2. Sur $\mathbb{R}$ , la distance $d_1: (x, y) \in \mathbb{R}^2 \mapsto |\arctan(x) - \arctan(y)|$ n'est pas équivalente à la distance usuelle $d_2: (x, y) \in \mathbb{R}^2 \mapsto |x - y|$ . Remarquons tout d'abord que pour tout $(x, y) \in \mathbb{R}^2$ on a $d_1(x, y) \leqslant d_2(x, y)$ car d'après le théorème des accroissements finis appliqué à la fonction arc-tangente entre $x$ et $y$ (avec $x < y$ ), il existe un réel $c \in ]x, y[$ tel que : 

$$
\arctan (x) - \arctan (y) = \frac {1}{1 + c ^ {2}} (x - y).
$$

On en déduit que $^{(14)}$ $|\arctan(x)-\arctan(y)|=\frac{1}{1+c^{2}}|x-y|\leqslant|x-y|$ pour tout $(x,y)\in\mathbb{R}^{2}$ . 

Pour montrer que ces deux distances ne sont pas équivalentes il faut donc montrer qu'il n'existe pas de réel strictement positif $C$ tel que $d_2(x,y) \leqslant C d_1(x,y)$ , autrement dit, il faut montrer que 

$$
\forall C \in \mathbb {R} _ {+} ^ {*} \quad \exists (x, y) \in \mathbb {R} ^ {2} \quad C _ {3} | x - y | > | \arctan (x) - \arctan (y) |.
$$

Pour $C \in \mathbb{R}_{+}^{*}$ fixé, considérons les réels $x = \pi / C$ et $y = 0$ . On a $C|x - y| = \pi$ et $|\arctan(x) - \arctan(y)| = \arctan(\pi / C)$ . Comme la fonction arc-tangente est bornée par $\pi / 2$ on a $C|x - y| > |\arctan(x) - \arctan(y)|$ . 

Cet exemple illustre le fait que pour deux distances non équivalentes, l'une des inégalités de la définition 7.2 peut toutefois être vraie. 

3. Sur $\mathcal{C}^0 ([a,b],\mathbb{R})$ , les distances $d_1$ et $d_{\infty}$ définies p. 348 ne sont pas équivalentes. Pour tout $(f,g)\in \mathcal{C}^0 ([a,b],\mathbb{R})^2$ on a bien: 

$$
d _ {1} (f, g) = \int_ {a} ^ {b} | f (x) - g (x) | \mathrm{d} x \leqslant (b - a) \sup _ {x \in [ a, b ]} | f (x) - g (x) | = (b - a) d _ {\infty} (f, g),
$$

mais il n'existe pas de réel strictement positif $C$ tel que pour tout $(f,g)\in\mathcal{C}^{0}([a,b],\mathbb{R})^{2}$ on ait $d_{\infty}(f,g)\leqslant C d_{1}(f,g)$ . Pour le vérifier, montrons que: 

$$
\forall C \in \mathbb {R} _ {+} ^ {*} \quad \exists (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) ^ {2} \sup _ {x \in [ a, b ]} | f (x) - g (x) | > C \int_ {a} ^ {b} | f (x) - g (x) | d x.
$$

Pour $C \in \mathbb{R}_{+}^{*}$ fixé, considérons l'application $f: x \in [a, b] \mapsto (b - x)^{n-1}$ où l'entier naturel $n$ vaut $^{(15)}$ $2 + \mathrm{E}(C(b - a))$ et prenons pour $g$ l'application nulle. On a, 

$$
\sup _ {x \in [ a, b ]} | f (x) - g (x) | = (b - a) ^ {n - 1} \quad \text { et } \quad \int_ {a} ^ {b} | f (x) - g (x) |   \mathrm{d} x = \frac {1}{n} (b - a) ^ {n}.
$$

Puisque $^{(15)}$ n > C(b - a), on en déduit que : 

$$
C d _ {1} (f, g) = \frac {C}{n} (b - a) ^ {n} = \frac {1}{n} C (b - a) (b - a) ^ {n - 1} <   (b - a) ^ {n - 1} = d _ {\infty} (f, g).
$$

Pour tout $C \in \mathbb{R}_{+}^{*}$ , on dispose donc de deux fonctions $f$ et $g$ telles que $d_{\infty}(f, g) > C d_{1}(f, g)$ . Les distances ne sont par conséquent pas équivalentes. 

Dans la suite du cours nous serons amenés à considérer les propriétés des fonctions de plusieurs variables réelles et nous aurons besoin de distances sur $\mathbb{R}^{n}$ . On désigne par $x$ un élément de $\mathbb{R}^{n}$ et par $(x_{1},\ldots,x_{n})$ le $n$ -uplet de $\mathbb{R}^{n}$ correspondant à $x$ . 

PROPOSITION 7.2 (Distances usuelles sur $\mathbb{R}^n$ )
Soit $n \in \mathbb{N}$ tel que $n \geqslant 2$ ; les applications suivantes définissent trois distances sur $\mathbb{R}^n$ : $d_{\infty}: (x, y) \in \mathbb{R}^n \times \mathbb{R}^n \longmapsto \max_{i \in \{1, \ldots, n\}} |x_i - y_i|$ , $d_1: (x, y) \in \mathbb{R}^n \times \mathbb{R}^n \longmapsto \sum_{i=1}^{n} |x_i - y_i|$ , $d_2: (x, y) \in \mathbb{R}^n \times \mathbb{R}^n \longmapsto \sqrt{\sum_{i=1}^{n} |x_i - y_i|^2}$ .

Ces distances sont équivalentes deux à deux et on a pour tout $(x, y) \in E^2$ : $d_{\infty}(x, y) \leqslant d_1(x, y) \leqslant \sqrt{n} d_2(x, y) \leqslant n d_{\infty}(x, y)$ . 

Démonstration $\triangleright$ La vérification que $d_{\infty}$ et $d_{1}$ sont des distances est laissée en exercice. Montrons que $d_{2}$ définit une distance sur $\mathbb{R}^{n}$ en établissant les conditions de la définition 7.1. 

1. La condition de positivité est évidente. 

2. Soit $(x,y) \in \mathbb{R}^n \times \mathbb{R}^n$ tel que $d_2(x,y) = 0$ . La quantité $d_2(x,y)^2$ est alors une somme de carrés qui est nulle. On en déduit que pour tout entier $i$ avec $1 \leqslant i \leqslant n$ on a $|x_i - y_i| = 0$ . Ceci implique que $x_i = y_i$ pour tout $i \in \{1, \ldots, n\}$ et donc que $x = y$ . Il est immédiat que si $x = y$ alors $d_2(x,y) = 0$ . 

3. Soit $(x,y)\in \mathbb{R}^n\times \mathbb{R}^n$ ; l'égalité $d_{2}(x,y) = d_{2}(y,x)$ résulte du fait que pour tout $i\in \{1,\ldots ,n\}$ on a $(x_{i} - y_{i})^{2} = (y_{i} - x_{i})^{2}$ . 

4. Soient $x, y$ et $z$ des éléments de $\mathbb{R}^n$ . Montrer que $d_2(x, y) \leqslant d_2(x, z) + d_2(z, y)$ revient à montrer que $d_2^2(x, y) \leqslant d_2^2(x, z) + d_2^2(z, y) + 2d_2(x, z)d_2(z, y)$ . On a 

$$
\begin{array}{r c l} {d _ {2} (x, y) ^ {2}} & = & {\sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) ^ {2} = \sum_ {i = 1} ^ {n} \big ((x _ {i} - z _ {i}) + (z _ {i} - y _ {i}) \big) ^ {2}} \\ & = & {\sum_ {i = 1} ^ {n} (x _ {i} - z _ {i}) ^ {2} + \sum_ {i = 1} ^ {n} (z _ {i} - y _ {i}) ^ {2} + 2 \sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) (z _ {i} - y _ {i}).} \end{array}
$$

D'après l'inégalité de Cauchy-Schwarz $^{(16)}$ on a 

$$
\begin{array}{r c l} \sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) (z _ {i} - y _ {i}) & \leqslant & \left(\sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) ^ {2}\right) ^ {\frac {1}{2}} \times \left(\sum_ {i = 1} ^ {n} (z _ {i} - y _ {i}) ^ {2}\right) ^ {\frac {1}{2}} \\ & = & d _ {2} (x, z) \times d _ {2} (z, y). \end{array}
$$

On a donc bien $d_2^2 (x,y)\leqslant d_2^2 (x,z) + d_2^2 (z,y) + 2d_2(x,z)d_2(z,y)$ . 

$\triangleright$ Montrons que les trois distances sont équivalentes. Tout d'abord, la relation $d_{\infty}(x,y)\leqslant d_1(x,y)$ est évidente car $d_{1}(x,y)$ est égal à la somme de $d_{\infty}(x,y)$ (le plus grand des réels positifs $|x_i - y_i|$ lorsque $i$ varie dans $\{1,\ldots ,n\}$ ) et de réels positifs. Par ailleurs, en utilisant l'inégalité de Cauchy-Schwarz $^{(16)}$ on obtient : 

$$
d _ {1} ^ {2} (x, y) = \left(\sum_ {i = 1} ^ {n} 1 \times | x _ {i} - y _ {i} |\right) ^ {2} \leqslant \sum_ {i = 1} ^ {n} 1 ^ {2} \times \sum_ {i = 1} ^ {n} | x _ {i} - y _ {i} | ^ {2} = n \times d _ {2} ^ {2} (x, y).
$$

On a donc $d_1(x, y) \leqslant \sqrt{n} d_2(x, y)$ . 

Enfin, $d_{\infty}(x,y)$ est le plus grand des réels positifs $|x_i - y_i|$ lorsque $i$ varie dans $\{1,\ldots,n\}$ donc la somme $\sum_{i=1}^{n}|x_i - y_i|^2$ est constituée de $n$ termes tous inférieurs ou égaux à $d_{\infty}^2(x,y)$ . On en déduit que : 

$$
d _ {2} (x, y) = \sqrt {\sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) ^ {2}} \leqslant \sqrt {\sum_ {i = 1} ^ {n} d _ {\infty} (x , y) ^ {2}} = \sqrt {n} d _ {\infty} (x, y).
$$

On a donc montré que : $d_{\infty}(x,y) \leqslant d_{1}(x,y) \leqslant \sqrt{n} d_{2}(x,y) \leqslant n d_{\infty}(x,y)$ ; les distances $d_{\infty}$ , $d_{1}$ et $d_{2}$ sont donc équivalentes deux à deux. 

La distance $d_{2}$ dans $R^{2}$ mesure la distance « à vol d'oiseau » entre deux points. On peut également donner une interprétation à la distance $d_{1}$ : elle permet de calculer la distance entre deux points en ville où le déplacement ne peut se faire que selon les rues qui sont toutes orientées dans deux directions perpendiculaires $^{(17)}$ . 

Exercice 7.5 Montrer que dans $\mathbb{R}^3$ l'application 

$$
d: (x, y) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \mapsto \sqrt {(| x _ {1} - y _ {1} | + | x _ {2} - y _ {2} |) ^ {2} + (x _ {3} - y _ {3}) ^ {2}}
$$

est une distance $^{(18)}$ équivalente à la distance $d_{2}$ définie à la proposition 7.2. 

## Remarques

1. La distance $d_2$ est appelée distance euclidienne sur $\mathbb{R}^n$ . On notera que pour $n = 1$ les trois distances usuelles sur $\mathbb{R}^n$ se confondent et on retrouve la distance usuelle sur $\mathbb{R}: (x, y) \in \mathbb{R}^2 \mapsto |x - y|$ . 

2. De façon plus générale, pour tout $p \in \mathbb{N}^*$ l'application 

$$
d _ {p}: (x, y) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \longmapsto \left(\sum_ {i = 1} ^ {n} (x _ {i} - y _ {i}) ^ {p}\right) ^ {1 / p}
$$

définit une distance sur $\mathbb{R}^{n}$ qui est équivalentes aux distances $d_{\infty}, d_{1}$ et $d_{2}$ .

3. On montre également que sur $\mathbb{C}^{n}$ ( $n \in \mathbb{N}^{*}$ ) les applications suivantes (où |·| désigne le module) définissent des distances équivalentes : 

$$
d _ {\infty}: (x, y) \in \mathbb {C} ^ {n} \times \mathbb {C} ^ {n} \quad \longmapsto \quad \max _ {i \in \{1, \dots , n \}} | x _ {i} - y _ {i} |,
$$

$$
d _ {1}: (x, y) \in \mathbb {C} ^ {n} \times \mathbb {C} ^ {n} \quad \longmapsto \quad \sum_ {i = 1} ^ {n} | \dot {x} _ {i} - y _ {i} |,
$$

$$
d _ {2}: (x, y) \in \mathbb {C} ^ {n} \times \mathbb {C} ^ {n} \quad \longmapsto \quad \sqrt {\sum_ {i = 1} ^ {n} | x _ {i} - y _ {i} | ^ {2}},
$$

avec les notations : $x = (x_1, \ldots, x_n)$ et $y = (y_1, \ldots, y_n)$ . Plus généralement, si $(E_1, \delta_1), \ldots, (E_n, \delta_n)$ sont des espaces métriques alors sur le produit cartésien $E = E_1 \times \ldots \times E_n$ les applications : 

$$
d _ {\infty}: (x, y) \in E ^ {2} \quad \longmapsto \quad \max (\delta_ {1} (x _ {1}, y _ {1}), \ldots , \delta_ {n} (x _ {n}, y _ {n})),
$$

$$
d _ {1}: (x, y) \in E ^ {2} \longmapsto \delta_ {1} (x _ {1}, y _ {1}) + \ldots + \delta_ {n} (x _ {n}, y _ {n}),
$$

$$
d _ {2}: (x, y) \in E ^ {2} \longmapsto \sqrt {\delta_ {1} (x _ {1} , y _ {1}) ^ {2} + \ldots + \delta_ {n} (x _ {n} , y _ {n}) ^ {2}},
$$

définissent des distances équivalentes. 

## 7.2 Normes et espaces vectoriels normés

Un cas particulier d'espace métrique $(E,d)$ est constitué par les espaces vectoriels dits « normés » : l'ensemble E possède une structure d'espace vectoriel et la distance d est définie par une « norme ». 

Rappelons $^{(19)}$ qu'un espace vectoriel sur un corps $(\mathbb{K}, +_{\mathbb{K}}, \times_{\mathbb{K}})$ (on parle de K-espace vectoriel et on note K-e.v.) est un ensemble E muni d'une loi de composition interne + : 

$$
(\mathbf {x}, \mathbf {y}) \in E \times E \longmapsto \mathbf {x} + \mathbf {y} \in E
$$

et muni d'une loi de composition externe · sur le corps K : 

$$
(\alpha , \mathbf {x}) \in \mathbb {K} \times E \longmapsto \alpha \cdot \mathbf {x} \in E
$$

## telles que

1. $(E, +)$ est un groupe commutatif, i.e.: 

- la loi + est associative, 

- il existe un élément neutre dans $(E, +)$ , 

- tout élément de $(E, +)$ admet un symétrique, 

- la loi + est commutative ; 

2. la loi externe · possède les propriétés suivantes : 

$$
\forall \alpha \in \mathbb {K} \quad \forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \alpha \cdot (\mathbf {x} + \mathbf {y}) = \alpha \cdot \mathbf {x} + \alpha \cdot \mathbf {y},
$$

$$
\forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall \mathbf {x} \in E \quad (\alpha + _ {\mathbb {K}} \beta) \cdot \mathbf {x} = \alpha \cdot \mathbf {x} + \beta \cdot \mathbf {x},
$$

$$
\forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall \mathbf {x} \in E \qquad \alpha \cdot (\beta \cdot \mathbf {x}) = (\alpha \times_ {\mathbb {K}} \beta) \cdot \mathbf {x},
$$

$$
\forall \mathbf {x} \in E \quad 1 _ {\mathbb {K}} \cdot \mathbf {x} = \mathbf {x}.
$$

Les éléments de $E$ sont appelés vecteurs et les éléments de $\mathbb{K}$ sont appelés scalaires. 

On considérera par la suite uniquement des espaces vectoriels sur le corps R ou C. Si aucune ambiguïté n'est à craindre, on se contentera de parler d'espace vectoriel pour désigner un espace vectoriel sur le corps R ou sur le corps C. Rappelons $^{(20)}$ les principaux exemples d'espaces vectoriels réels et complexes (K désigne R ou C) 

- $\mathbb{K}[X]$ le $\mathbb{K}$ -espace vectoriel des polynômes $^{(21)}$ à coefficients dans $\mathbb{K}$ ; 

- $\mathcal{A}(X,\mathbb{K})$ le $\mathbb{K}$ -espace vectoriel des applications $^{(22)}$ de $X\subset\mathbb{K}$ dans $\mathbb{K}$ ; 

- $\mathcal{S}(\mathbb{K})$ le $\cdot\mathbb{K}$ -espace vectoriel des suites numériques $^{(23)}$ ; 

- $\Sigma(\mathbb{K})$ le $\mathbb{K}$ -espace vectoriel des séries numériques $^{(24)}$ ; 

- $\mathcal{M}_n(\mathbb{K})$ le $\mathbb{K}$ -espace vectoriel $^{(25)}$ des matrices carrées $n \times n$ dont les éléments appartiennent à $\mathbb{K}$ . 

Rappelons $^{(26)}$ également qu'un sous-ensemble non vide F d'un K-espace vectoriel E est qualifié de sous-espace vectoriel de E si 

$$
\forall (\alpha , \beta) \in \mathbb {K} ^ {2} \quad \forall (x, y) \in F ^ {2} \quad \alpha \cdot x + \beta \cdot y \in F.
$$

En particulier un sous-espace vectoriel d'un $\mathbb{K}$ -espace vectoriel est lui-même un $\mathbb{K}$ -espace vectoriel. 

Exemples Soit X un ensemble de réels. 

1. L'ensemble $\mathcal{C}^{0}(X,\mathbb{R})$ des applications continues sur $X$ à valeurs réelles est un sous-espace vectoriel de $\mathcal{A}(X,\mathbb{R})$ . 

2. L'ensemble $\mathcal{B}(X,\mathbb{R})$ des applications bornées sur $X$ à valeurs réelles est un sous-espace vectoriel de $\mathcal{A}(X,\mathbb{R})$ . 

3. L'ensemble $\mathbb{K}_n[X]$ des polynômes de $\mathbb{K}[X]$ de degré au plus $n$ est un sous-espace vectoriel de $\mathbb{K}[X]$ . 

4. L'ensemble $\ell^1 (\mathbb{K})$ des séries numériques à coefficients dans $\mathbb{K}$ , absolument convergentes, est un sous-espace vectoriel de $\Sigma (\mathbb{K})$ . 

```txt
DÉFINITION 7.3 (Norme sur un espace vectoriel)
On appelle norme sur l'espace vectoriel E toute application N de E dans R vérifiant les quatre conditions suivantes :
1. Pour tout x ∈ E, N(x) ≥ 0 ;
2. N(x) = 0 si et seulement si x = 0 ;
3. pour tout x ∈ E et pour tout λ ∈ K on a N(λx) = |λ|N(x) ;
4. pour tout (x,y) ∈ E² on a N(x+y) ≤ N(x)+N(y).
Un espace vectoriel normé est défini par la donnée simultanée d'un espace vectoriel E et d'une norme N sur cet espace vectoriel. Il est noté (E,N). 
```

## Remarques

1. Il est courant de noter $\| \cdot \|_E$ (ou plus simplement $\| \cdot \|$ lorsqu'il n'y a pas d'ambiguïté possible) une norme sur l'espace vectoriel $E$ . Par ailleurs, le terme espace vectoriel normé est souvent écrit de manière abrégée e.v.n.. 

2. On appelle semi-norme sur l'espace vectoriel $E$ toute application $N$ de $E$ dans $\mathbb{R}^+$ vérifiant les conditions 1, 3 et 4 de la définition 7.3 mais pas nécessairement la condition 2. 

3. Il est aisé de vérifier, voir l'exercice 7.6, que si $N_1$ et $N_2$ sont deux normes (resp. semi-normes) sur un espace vectoriel $E$ , leur somme $N_1 + N_2$ définit elle aussi une norme (resp. semi-norme) sur $E$ . On vérifiera également que si $a$ désigne un réel strictement positif, alors $aN_1$ est également une norme (resp. semi-norme) sur $E$ . 

4. Si $(E, N)$ est un espace vectoriel normé et si $A$ est un sous-espace vectoriel de $E$ alors la restriction à $A$ de l'application $N$ définit une norme sur $A$ . On qualifie alors $(A, N)$ de sous-espace vectoriel normé de $(E, N)$ . 

5. On appelle vecteur unitaire tout vecteur x de l'espace vectoriel normé $(E, N)$ tel que $N(\mathbf{x}) = 1$ . 

## Exercice 7.6

1 - Soit $(E, N)$ un e.v.n. et $a$ un réel strictement positif. Montrer que $\widetilde{N}: \mathbf{x} \in E \mapsto aN(\mathbf{x})$ est aussi une norme sur $E$ . 

2 - Soient $E$ un espace vectoriel, $N_1$ , $N_2$ deux normes sur $E$ et $a, b$ deux réels strictement positifs. Montrer que $N: \mathbf{x} \in E \mapsto aN_1(\mathbf{x}) + bN_2(\mathbf{x})$ est aussi une norme sur $E$ . 

## Exemples

1. Il résulte des propriétés de la valeur absolue (resp. du module) que sur $\mathbb{R}$ (resp. sur $\mathbb{C}$ ) l'application $x \in \mathbb{K} \mapsto |x|$ est une norme. 

2. Sur $\mathbb{K}[X]$ , l'application $N_{1}$ qui au polynôme $P = \sum_{k=0}^{n} a_{k} X^{k}$ associe le réel positif $\sum_{k=0}^{n} |a_{k}|$ est une norme. 

- Si $N_{1}(P) = 0$ alors pour tout $k \in \{0, \ldots, n\}$ on a $|a_{k}| = 0$ car $N_{1}(P)$ est une somme de termes positifs. Tous les coefficients du polynôme $P$ étant nuls, $P$ est le polynôme nul. Il est par ailleurs clair que si $P$ est le polynôme nul alors $N_{1}(P) = 0$ . 

- Les deux autres conditions de la définition 7.3 résultent de la linéarité de la somme et des propriétés de la valeur absolue (ou du module): $|\lambda a_k| = |\lambda||a_k|$ et $|a_k + b_k| \leqslant |a_k| + |b_k|$ . 

On vérifiera sans peine que l'application $N_{\infty}$ qui au polynôme $P = \sum_{k=0}^{n} a_k X^k$ associe $\sup_{k \in \{0, \ldots, n\}} |a_k|$ est aussi une norme sur $\mathbb{K}[X]$ . 

3. Montrons que sur l'espace vectoriel $\ell^1 (\mathbb{K})$ des séries numériques absolument convergentes, l'application $N_{1}$ qui à la série $u = \sum_{n}u_{n}$ associe le réel positif $\sum_{n = 0}^{+\infty}|u_n|$ est une norme. 

- Si $N_1(u) = 0$ alors $\sum_{n=0}^{+\infty} |u_n| = 0$ ; or la seule série à termes positifs dont la somme est nulle est la série nulle donc $|u_n| = 0$ pour tout $n \in \mathbb{N}$ . Ceci implique que $u_n = 0$ pour tout $n \in \mathbb{N}$ et par conséquent que $u$ est la série nulle. Il est par ailleurs clair que si $u$ est la série nulle alors on a : $N_1(u) = 0$ . 

- La troisième condition de la définition 7.3 résulte des propriétés générales des séries (voir la proposition 1.3 p. 12). 

- Enfin, si $u = \sum_{n} u_{n}$ et $v = \sum_{n} v_{n}$ sont deux séries absolument convergentes, pour tout $N \in \mathbb{N}$ on a : 

$$
\sum_ {n = 0} ^ {N} \left| u _ {n} + v _ {n} \right| \leqslant \sum_ {n = 0} ^ {N} \left(\left| u _ {n} \right| + \left| v _ {n} \right|\right) = \sum_ {n = 0} ^ {N} \left| u _ {n} \right| + \sum_ {n = 0} ^ {N} \left| v _ {n} \right|.
$$

En passant à la limite quand $N$ tend vers l'infini $^{(27)}$ , on obtient: $N_{1}(u + v) \leqslant N_{1}(u) + N_{1}(v)$ . 

On pourra vérifier que l'application $N_{\infty}:\sum_{n}u_{n}\in\ell^{1}(\mathbb{K})\mapsto\sup_{n\in\mathbb{N}}|u_{n}|$ est aussi une norme sur $\ell^{1}(\mathbb{K})$ . 

## DÉFINITION 7.4 (Normes équivalentes)

Deux normes $N_{1}$ et $N_{2}$ sur un même espace vectoriel $E$ sont dites équivalentes s'il existe deux réels strictement positifs $C_{1}$ et $C_{2}$ tels que : 

$$
\forall \mathbf {x} \in E \quad C _ {1} N _ {1} (\mathbf {x}) \leqslant N _ {2} (\mathbf {x}) \leqslant C _ {2} N _ {1} (\mathbf {x}).
$$

Remarque Pour montrer que deux normes $N_{1}$ et $N_{2}$ sur un espace vectoriel $E$ ne sont pas équivalentes, il faut montrer que (c'est la négation de l'assertion quantifiée de la définition 7.4) 

$$
\begin{array}{l l l l} & \forall C _ {1} \in \mathbb {R} _ {+} ^ {*} & \exists \mathbf {x} \in E & N _ {2} (\mathbf {x}) <   C _ {1} N _ {1} (\mathbf {x}) \\ \text { ou } & \forall C _ {2} \in \mathbb {R} _ {+} ^ {*} & \exists \mathbf {x} \in E & N _ {2} (\mathbf {x}) > C _ {2} N _ {1} (\mathbf {x}). \end{array}
$$

Signalons que dans le cas où deux normes ne sont pas équivalentes, il arrive souvent que l'une des deux inégalités intervenant dans la définition 7.4 soit tout de même vraie. Dans une telle situation, pour montrer que les deux normes ne sont pas équivalentes, il conviendra donc d'identifier au préalable l'inégalité qui n'est pas vraie. D'un point de vue pratique, pour un réel strictement positif $C_2$ fixé, il s'agit de déterminer, ou construire, un élément $\mathbf{x}$ de $E$ (qui dépendra de $C_2$ ) pour lequel $N_2(\mathbf{x}) > C_2N_1(\mathbf{x})$ . Le second exemple détaillé ci-dessous illustre la méthode. 

## Exemples

1. Sur l'espace vectoriel $\mathbb{K}_{n}[X]$ des polynômes $P = \sum_{k=0}^{n} a_{k} X^{k}$ à coefficients dans $\mathbb{K}$ qui sont de degré au plus $n$ , les applications : 

$$
N _ {1}: P \in \mathbb {K} _ {n} [ X ] \longmapsto \sum_ {k = 0} ^ {n} | a _ {k} | \quad \text { et } \quad N _ {\infty}: P \in \mathbb {K} _ {n} [ X ] \longmapsto \max _ {k \in \{0, \ldots , n \}} | a _ {k} |
$$

définissent des normes équivalentes. Pour tout $P \in \mathbb{K}_n[X]$ , on a d'une part $N_1(P) \leqslant (n + 1)N_\infty(P)$ car $|a_k| \leqslant \sup_{j \in \{0, \ldots, n\}} |a_j|$ pour tout $k \in \{0, \ldots, n\}$ et d'autre part $N_\infty(P) \leqslant N_1(P)$ car $\sup_{j \in \{0, \ldots, n\}} |a_j|$ est l'un des termes, tous positifs, de la somme définissant $N_1(P)$ . On en déduit que 

$$
\forall P \in \mathbb {K} _ {n} [ X ] \quad \frac {1}{n + 1} N _ {1} (P) \leqslant N _ {\infty} (P) \leqslant N _ {1} (P).
$$

2. Sur l'espace vectoriel $\mathbb{K}[X]$ des polynômes à coefficients dans $\mathbb{K}$ , les normes $N_{1}$ et $N_{\infty}$ de l'exemple précédent ne sont pas équivalentes. On a toujours $N_{\infty}(P) \leqslant N_{1}(P)$ pour tout $P \in \mathbb{K}[X]$ mais nous allons vérifier qu'il n'existe pas de réel positif $C$ tel que pour tout $P \in \mathbb{K}[X]$ on ait $^{(28)}$ $N_{1}(P) \leqslant C N_{\infty}(P)$ . 

Considérons pour $n \in \mathbb{N}$ , le polynôme $P_n = \sum_{k=0}^{n} X^k$ ; on a $N_\infty(P_n) = 1$ et $N_1(P_n) = n+1$ . Quel que soit le réel strictement positif $C$ , en prenant pour $n$ la partie entière de $C$ , on obtient $N_1(P_n) = n+1 = \mathrm{E}(C)+1>C=C N_\infty(P_n)$ . On en déduit que l'assertion $\forall C \in \mathbb{R}_+^* \exists P \in \mathbb{K}[X] N_1(P) > C N_\infty(P) \gg$ est vraie, ce qui établit la non-équivalence des normes. 

Remarque Nous établirons ultérieurement que sur un espace vectoriel de dimension finie toutes les normes sont équivalentes. 

```txt
PROPOSITION 7.3 (Distance subordonnée à une norme)
Si(E,N) est un espace vectoriel normé, l'application
d : (x,y) ∈ E² ↦ N(x-y) ∈ ℝ⁺
définit une distance sur E appelée distance subordonnée à la norme N. 
```

Démonstration Il s'agit de montrer que l'application d vérifie les quatre conditions de la définition 7.1. Les deux premières conditions de la définition 7.3 impliquent que l'application d vérifie pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ , 

$$
1. d (\mathbf {x}, \mathbf {y}) = N (\mathbf {x} - \mathbf {y}) \geqslant 0;
$$

$$
2. d (\mathbf {x}, \mathbf {y}) = 0 \iff N (\mathbf {x} - \mathbf {y}) = 0 \iff \mathbf {x} - \mathbf {y} = 0 \iff \mathbf {x} = \mathbf {y}.
$$

En utilisant la troisième condition avec $\lambda = -1$ , on obtient : 

$$
d (\mathbf {y}, \mathbf {x}) = N (\mathbf {y} - \mathbf {x}) = N (- (\mathbf {x} - \mathbf {y})) = | - 1 | N (\mathbf {x} - \mathbf {y}) = N (\mathbf {x} - \mathbf {y}) = d (\mathbf {x}, \mathbf {y}).
$$

Enfin, en utilisant la quatrième condition de la définition 7.3, on établit que pour tout $(\mathbf{x},\mathbf{y},\mathbf{z})\in E^{3}$ on a : 

$$
d (\mathbf {x}, \mathbf {y}) = N (\mathbf {x} - \mathbf {y}) = N (\mathbf {x} - \mathbf {z} + \mathbf {z} - \mathbf {y}) \leqslant N (\mathbf {x} - \mathbf {z}) + N (\mathbf {z} - \mathbf {y}) = d (\mathbf {x}, \mathbf {z}) + d (\mathbf {z}, \mathbf {y}).
$$

L'application d satisfaisant aux conditions de la définition 7.1, il s'agit bien d'une distance. 

Remarque Sur un espace vectoriel E, deux normes $N_{1}$ et $N_{2}$ sont équivalentes si et seulement si les deux distances qui leur sont subordonnées sont équivalentes. Ceci résulte du fait que si d est la distance subordonnée à la norme N alors pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ on a $d(\mathbf{x},\mathbf{y})=N(\mathbf{x}-\mathbf{y})$ et $N(\mathbf{x})=d(\mathbf{x},\mathbf{0}_{E})$ . 

Sur un espace vectoriel, il peut exister des distances qui ne sont pas subordonnées à une norme. C'est le cas, par exemple, sur $\mathbb{R}$ de la distance $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ . En effet, s'il existait une norme $N$ sur $\mathbb{R}$ telle que $d$ lui soit subordonnée, on aurait pour tous réels $x,y$ la relation $N(x-y)=|\arctan(x)-\arctan(y)|$ . En particulier, pour $x=2$ et $y=0$ on obtiendrait $N(2)=\arctan(2)$ . Si $N$ est une norme, la seconde relation de la définition 7.3 implique que $N(2)=2N(1)=2\arctan(1)=2\times\frac{\pi}{4}=\frac{\pi}{2}$ . On aurait alors $\arctan(2)=\frac{\pi}{2}$ , ce qui est absurde puisque la fonction arctangente est à valeurs dans $[- \frac{\pi}{2},\frac{\pi}{2}]$ . 

Dans la suite du cours nous serons amenés à considérer les propriétés des fonctions de plusieurs variables réelles et nous aurons recours aux normes sur $\mathbb{R}^{n}$ . La proposition suivante indique les normes les plus utilisées sur $\mathbb{R}^{n}$ et $\mathbb{C}^{n}$ ; $|\cdot|$ désigne la valeur absolue ou le module selon que $\mathbb{K} = \mathbb{R}$ ou $\mathbb{K} = \mathbb{C}$ . Étant donné un élément $\mathbf{x}$ de l'espace vectoriel $\mathbb{K}^{n}$ , on désigne par $(x_{1},\ldots,x_{n})$ ses composantes. 

PROPOSITION 7.4 (Normes usuelles sur $\mathbb{K}^n$ ) 

Pour tout $n \in \mathbb{N}^*$ , les applications suivantes définissent des normes sur $\mathbb{K}^n$ 

$$
N _ {\infty}: \mathbf {x} \in \mathbb {K} ^ {n} \quad \longmapsto \quad \max _ {i \in \{1, \dots , n \}} | x _ {i} |,
$$

$$
N _ {1}: \mathbf {x} \in \mathbb {K} ^ {n} \quad \longmapsto \quad \sum_ {i = 1} ^ {n} | x _ {i} |,
$$

$$
N _ {2}: \mathbf {x} \in \mathbb {K} ^ {n} \longmapsto \sqrt {\sum_ {i = 1} ^ {n} | x _ {i} | ^ {2}}.
$$

Ces normes sont équivalentes deux à deux et pour tout $\mathbf{x} \in \mathbb{K}^n$ on $a$ : 

$$
N _ {\infty} (\mathbf {x}) \leqslant N _ {1} (\mathbf {x}) \leqslant \sqrt {n}   N _ {2} (\mathbf {x}) \leqslant n   N _ {\infty} (\mathbf {x}).
$$

Démonstration $\geq$ Montrons que $N_{2}$ définit une norme sur $\mathbb{K}^{n}$ . Elle est appelée la norme euclidienne. 

1. Soit $\mathbf{x} \in \mathbb{K}^n$ tel que $N_2(\mathbf{x}) = 0$ . Le réel $N_2(\mathbf{x})^2 = \sum_{i=1}^{n} |x_i|^2$ est une somme de carrés qui vaut 0. Chacun des termes de la somme est donc nul, autrement dit, pour $i \in \{1, \ldots, n\}$ on a $x_i = 0$ . On en déduit que $\mathbf{x} = 0$ . Inversement, si $\mathbf{x} = 0$ alors pour tout $i \in \{1, \ldots, n\}$ on a $x_i = 0$ et $N_2(\mathbf{x}) = \left( \sum_{i=1}^{n} |x_i|^2 \right)^{\frac{1}{2}} = 0$ . 

2. Soient $\mathbf{x} \in \mathbb{K}^n$ et $\lambda \in \mathbb{K}$ ; on a 

$$
N _ {2} (\lambda \mathbf {x}) ^ {2} = \sum_ {i = 1} ^ {n} | \lambda x _ {i} | ^ {2} = \sum_ {i = 1} ^ {n} | \lambda | ^ {2} | x _ {i} | ^ {2} = | \lambda | ^ {2} \sum_ {i = 1} ^ {n} | x _ {i} | ^ {2} = | \lambda | ^ {2} N _ {2} (\mathbf {x}) ^ {2}.
$$

On en déduit que $N_{2}(\lambda \mathbf{x}) = |\lambda| N_{2}(\mathbf{x})$ . 

3. Soient x et y deux éléments de $K^{n}$ ; montrer que $N_{2}(\mathbf{x}+\mathbf{y}) \leqslant N_{2}(\mathbf{x}) + N_{2}(\mathbf{y})$ revient à montrer que $N_{2}(\mathbf{x}+\mathbf{y})^{2} \leqslant N_{2}(\mathbf{x})^{2} + N_{2}(\mathbf{y})^{2} + 2N_{2}(\mathbf{x})N_{2}(\mathbf{y})$ . On a 

$$
N _ {2} (\mathbf {x} + \mathbf {y}) ^ {2} = \sum_ {i = 1} ^ {n} | x _ {i} + y _ {i} | ^ {2} = \sum_ {i = 1} ^ {n} | x _ {i} | ^ {2} + \sum_ {i = 1} ^ {n} | y _ {i} | ^ {2} + 2 \sum_ {i = 1} ^ {n} (| x _ {i} | \times | y _ {i} |),
$$

et d'après l'inégalité de Cauchy-Schwarz $^{(29)}$ 

$$
\sum_ {i = 1} ^ {n} (| x _ {i} | \times | y _ {i} |) \leqslant \left(\sum_ {i = 1} ^ {n} | x _ {i} | ^ {2}\right) ^ {\frac {1}{2}} \times \left(\sum_ {i = 1} ^ {n} | y _ {i} | ^ {2}\right) ^ {\frac {1}{2}} = N _ {2} (\mathbf {x}) \times N _ {2} (\mathbf {y}).
$$

$$
\text { On   a   donc   bien } N _ {2} (\mathbf {x} + \mathbf {y}) ^ {2} \leqslant N _ {2} (\mathbf {x}) ^ {2} + N _ {2} (\mathbf {y}) ^ {2} + 2 N _ {2} (\mathbf {x}) N _ {2} (\mathbf {y}).
$$

$\geq$ La vérification du fait que $N_{1}$ et $N_{\infty}$ sont des normes sur $\mathbb{K}^{n}$ est laissée en exercice. 

$\triangleright$ Montrons que les trois normes $N_{1}, N_{2}$ et $N_{\infty}$ sont équivalentes. La relation $N_{\infty}(\mathbf{x}) \leqslant N_{1}(\mathbf{x})$ est évidente car $N_{1}(\mathbf{x})$ est égal à la somme de $N_{\infty}(\mathbf{x})$ (le plus grand des réels positifs $|x_{i}|$ lorsque $i$ varie dans $\{1, \ldots, n\}$ ) et de réels positifs (les autres $|x_{i}|$ ). Par ailleurs, en utilisant l'inégalité de Cauchy-Schwarz $^{(29)}$ on obtient : 

$$
N _ {1} (\mathbf {x}) ^ {2} = \left(\sum_ {i = 1} ^ {n} 1 \times | x _ {i} |\right) ^ {2} \leqslant \sum_ {i = 1} ^ {n} 1 ^ {2} \times \sum_ {i = 1} ^ {n} | x _ {i} | ^ {2} = n \times N _ {2} (\mathbf {x}) ^ {2}.
$$

On a donc $N_{1}(\mathbf{x}) \leqslant \sqrt{n} N_{2}(\mathbf{x})$ . 

Enfin, $N_{\infty}(\mathbf{x})$ est le plus grand des réels positifs $|x_i|$ lorsque $i$ varie dans $\{1, \ldots, n\}$ donc la somme $\sum_{i=1}^{n} |x_i|^2$ est constituée de $n$ termes tous inférieurs ou égaux à $N_{\infty}(\mathbf{x})^2$ . On en déduit que 

$$
N _ {2} (\mathbf {x}) = \sqrt {\sum_ {i = 1} ^ {n} | x _ {i} | ^ {2}} \leqslant \sqrt {\sum_ {i = 1} ^ {n} N _ {\infty} (\mathbf {x}) ^ {2}} = \sqrt {n N _ {\infty} (\mathbf {x}) ^ {2}} = \sqrt {n} N _ {\infty} (\mathbf {x}).
$$

On en conclut que: $N_{\infty}(\mathbf{x}) \leqslant N_1(\mathbf{x}) \leqslant \sqrt{n} N_2(\mathbf{x}) \leqslant n N_{\infty}(\mathbf{x})$ . 

## Remarques

1. Les distances usuelles sur $\mathbb{R}^n$ définies à la proposition 7.2 sont les distances subordonnées aux normes définies à la proposition 7.4. 

2. On peut montrer que pour tout réel $p \in [1, +\infty[$ l'application 

$$
N _ {p}: \mathbf {x} \in \mathbb {K} ^ {n} \longmapsto \left(\sum_ {i = 1} ^ {n} | x _ {i} | ^ {p}\right) ^ {\frac {1}{p}}
$$

est une norme sur $\mathbb{K}^n$ . 

Exercice 7.7 Soit $\| \cdot \|$ une norme sur $\mathbb{K}^n$ et A une matrice non nulle de $\mathcal{M}_n(\mathbb{K})$ . 

1 - Montrer que l'application $N: \mathbf{x} \in \mathbb{K}^{n} \mapsto \| \mathbf{A} \, \mathbf{x}\|$ est une semi-norme sur $\mathbb{K}^{n}$ . 

2 - Quelle propriété doit vérifier A pour que N soit une norme? 

Les normes sur $\mathbb{K}^{n}$ peuvent être utilisées pour définir des normes sur n'importe quel $\mathbb{K}$ -espace vectoriel $E$ de dimension $n$ . Considérons une base $\mathcal{B} = (\mathbf{e}_{1}, \ldots, \mathbf{e}_{n})$ de $E$ ; l'application qui à tout élément $\mathbf{x}$ de $E$ associe ses composantes $(x_{1},\ldots ,x_{n})$ dans la base $\mathcal{B}$ est un isomorphisme (30) de $E$ dans $\mathbb{K}^n$ . Cela implique que si $N$ désigne une norme sur $\mathbb{K}^n$ , l'application 

$$
N _ {E}: \mathbf {x} \in E \longmapsto N (x _ {1}, \dots , x _ {n})
$$

est une norme sur E. 

Exemple L'espace vectoriel $\mathbb{K}_{n}[X]$ des polynômes à coefficients dans $\mathbb{K}$ de degré inférieur ou égal à $n$ est un espace vectoriel de dimension $n+1$ . Dans la base canonique $\{0_{\mathbb{K}[X]}, X, \ldots, X^{n}\}$ de $\mathbb{K}_{n}[X]$ , un polynôme $P$ de $\mathbb{K}_{n}[X]$ s'écrit $P = \sum_{k=0}^{n} a_{k} X^{k}$ où $a_{0}, \ldots, a_{n}$ désignent les coefficients de $P$ . Les applications suivantes sont donc des normes sur $\mathbb{K}_{n}[X]$ : 

$$
N _ {\infty}: P \in \mathbb {K} _ {n} [ X ] \quad \longmapsto \quad \max _ {k \in \{0, \dots , n \}} | a _ {k} |,
$$

$$
N _ {1}: P \in \mathbb {K} _ {n} [ X ] \longmapsto \sum_ {k = 0} ^ {n} | a _ {k} |,
$$

$$
N _ {2}: P \in \mathbb {K} _ {n} [ X ] \longmapsto \sqrt {\sum_ {k = 0} ^ {n} | a _ {k} | ^ {2}}.
$$

Ces normes sont équivalentes puisque d'après la proposition 7.4 on a pour tout $P \in \mathbb{K}_n[X]$ , 

$$
N _ {\infty} (P) \leqslant N _ {1} (P) \leqslant \sqrt {n + 1} N _ {2} (P) \leqslant (n + 1) N _ {\infty} (P).
$$

Ces trois applications définissent également des normes sur l'espace vectoriel $\mathbb{K}[X]$ des polynômes à coefficients dans $\mathbb{K}$ mais qu'elles ne sont pas équivalentes sur $\mathbb{K}[X]$ , voir p. 360. 

Par ailleurs, on déduit également de la proposition 7.4 que si $(E_1, N_1), \ldots, (E_p, N_p)$ sont des espaces vectoriels normés alors les applications suivantes sont des normes sur le produit cartésien $E = E_1 \times \cdots \times E_p$ : 

$$
\nu_ {0}: (x _ {1}, \dots , x _ {p}) \in E \quad \longmapsto \quad \max (N _ {1} (x _ {1}), \dots , N _ {p} (x _ {p})),
$$

$$
\nu_ {1}: (x _ {1}, \dots , x _ {p}) \in E \quad \longmapsto \quad N _ {1} (x _ {1}) + \dots + N _ {p} (x _ {p}),
$$

$$
\nu_ {2}: (x _ {1}, \dots , x _ {p}) \in E \quad \longmapsto \quad \sqrt {N _ {1} (x _ {1}) ^ {2} + \cdots + N _ {p} (x _ {p}) ^ {2}}.
$$

De plus, ces trois normes sont équivalentes sur $E$ : pour tout $(x_{1},\ldots,x_{p})\in E$ on a : 

$$
\nu_ {0} (x _ {1}, \dots , x _ {p}) \leqslant \nu_ {1} (x _ {1}, \dots , x _ {p}) \leqslant \sqrt {p} \nu_ {2} (x _ {1}, \dots , x _ {p}) \leqslant p \nu_ {0} (x _ {1}, \dots , x _ {p}).
$$

Un autre espace vectoriel de dimension finie qui est très souvent utilisé est celui des matrices. La proposition suivantes précise les normes usuelles sur $\mathcal{M}_{m,n}(\mathbb{K})$ . 

## PROPOSITION 7.5 (Normes usuelles sur $\mathcal{M}_{m,n}(\mathbb{K})$ )

Pour tous entiers naturels m, n non nuls, les applications suivantes définissent des normes sur $\mathcal{M}_{m,n}(\mathbb{K})$ : 

$$
N _ {1}: \mathrm{A} \in \mathcal {M} _ {m, n} (\mathbb {K}) \quad \longmapsto \quad \max _ {1 \leqslant j \leqslant m} \sum_ {i = 1} ^ {n} | a _ {i j} |,
$$

$$
N _ {s}: \mathrm{A} \in \mathcal {M} _ {m, n} (\mathbb {K}) \longmapsto \sqrt {\sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {m} | a _ {i j} | ^ {2}},
$$

$$
N _ {\infty}: \mathrm{A} \in \mathcal {M} _ {m, n} (\mathbb {K}) \quad \longmapsto \quad \max _ {1 \leqslant i \leqslant n} \sum_ {j = 1} ^ {m} | a _ {i j} |.
$$

Démonstration La vérification que $N_{1}$ et $N_{\infty}$ sont des normes fait l'objet de l'exercice 7.8. Montrons que $N_{s}$ est une norme sur $\mathcal{M}_{m,n}(\mathbb{K})$ . Elle est appelée norme de Schur $^{(31)}$ . Plutôt que de vérifier les 4 conditions de la définition 7.3, on peut avoir à nouveau recours à la proposition 7.4. La base canonique $^{(32)}$ de l'espace vectoriel $\mathcal{M}_{m,n}(\mathbb{K})$ des matrices à $m$ lignes et $n$ colonnes est formée par l'ensemble des matrices $E_{ij}$ pour $i \in \{1, \ldots, m\}$ et $j \in \{1, \ldots, n\}$ où $E_{ij}$ désigne la matrice dont tous les termes sont nuls à l'exception du terme placé à la $i$ -ième ligne et à la $j$ -ième colonne. Pour toute matrice A = $(a_{ij})_{1 \leqslant i \leqslant m, 1 \leqslant j \leqslant n}$ de $\mathcal{M}_{m,n}(\mathbb{K})$ on a 

$$
A = \sum_ {i = 1} ^ {m} \sum_ {j = 1} ^ {n} a _ {i j} \cdot E _ {i j}.
$$

On peut réécrire l'application $N_{s}$ sous la forme 

$$
N _ {s}: \mathrm{A} \in \mathcal {M} _ {m, n} (\mathbb {K}) \longmapsto N _ {2} \left(\left(a _ {i j}\right) _ {1 \leqslant i \leqslant m, 1 \leqslant j \leqslant n}\right),
$$

où $N_{2}$ désigne la norme euclidienne de $\mathbb{K}^{mn}$ . Comme l'application qui à une ma-trice de $\mathcal{M}_{m,n}(\mathbb{K})$ associe ses composantes dans la base canonique de $\mathcal{M}_{m,n}(\mathbb{K})$ est un isomorphisme, on en conclut que $N_{s}$ est une norme sur $\mathcal{M}_{m,n}(\mathbb{K})$ . 

## Exercice 7.8

1 - Montrer que les applications $N_{1}$ et $N_{\infty}$ définies à la proposition 7.5 sont des normes sur $\mathcal{M}_{m,n}(\mathbb{K})$ . 

2 - Montrer, en utilisant l'inégalité de Cauchy-Schwarz $^{(33)}$ , que si $A = (a_{ij})_{i,j}$ et $B = (b_{ij})_{i,j}$ sont deux matrices de $\mathcal{M}_{n}(\mathbb{K})$ alors 

$$
N _ {s} (\mathrm{A} \times \mathrm{B}) \leqslant N _ {s} (\mathrm{A}) \times N _ {s} (\mathrm{B}).
$$

On sera attentif au fait que cette relation portant sur la norme du produit n'est pas une propriété que possèdent toutes les normes. 

Nous avons utilisé au cours de la démonstration de la proposition 7.5 l'isomorphisme entre $\mathcal{M}_{m,n}(\mathbb{K})$ et $\mathbb{K}^{mn}$ pour relier la norme de Schur sur $\mathcal{M}_{m,n}(\mathbb{K})$ à la norme euclidienne sur $\mathbb{K}^{mn}$ . Indiquons quelques liens supplémentaires entre normes sur l'ensemble des matrices et normes sur l'ensemble des vecteurs. 

$\mathbf{X}$ Si on identifie le vecteur $\mathbf{x}$ de $\mathbb{K}^n$ au vecteur colonne $X \in \mathcal{M}_{n,1}(\mathbb{K})$ alors $\| \mathbf{x} \|_{\infty} = N_{\infty}(X)$ où $N_{\infty}$ désigne la norme infinie dans $\mathcal{M}_{n,1}(\mathbb{K})$ et $\| \mathbf{x} \|_{\infty} = \max_{i \in \{1, \ldots, n\}} |x_i|$ désigne la norme infinie de $\mathbf{x}$ . 

$\pmb{x}$ Par ailleurs, pour tout $\mathbf{A} \in \mathcal{M}_n(\mathbb{K})$ et pour tout $\mathbf{x} \in \mathbb{K}^n$ on a 

$$
\begin{array}{r l} & {\| \mathrm{A} \mathbf {x} \| _ {\infty} = \max _ {i \in \{1, \dots , m \}} \Big | \sum_ {j = 1} ^ {n} a _ {i j} x _ {j} \Big | \leqslant \max _ {i \in \{1, \dots , m \}} \sum_ {j = 1} ^ {n} | a _ {i j} | | x _ {j} |} \\ & {\qquad \leqslant \| \mathbf {x} \| _ {\infty} \max _ {i \in \{1, \dots , m \}} \sum_ {j = 1} ^ {n} | a _ {i j} | = \| \mathbf {x} \| _ {\infty} N _ {\infty} (\mathrm{A}),} \end{array}
$$

où $N_{\infty}(A)$ désigne ici la norme infinie de A dans $\mathcal{M}_{n}(\mathbb{K})$ . 

✗ On appelle rayon spectral de la matrice A ∈ M_n(C) et on note ρ(A) le réel positif égal au module des valeurs propres de A le plus grand, i.e. 

$$
\rho (\mathrm{A}) = \max \left\{\left| \lambda \right|; \exists \mathbf {x} \in \mathbb {C} ^ {n} \quad \mathbf {x} \neq \mathbf {0} \quad \text { et } \quad \mathrm{A} \mathbf {x} = \lambda \mathbf {x} \right\}.
$$

En notant $\lambda_{1}$ une valeur propre de A telle que $\rho(A) = |\lambda_{1}|$ et $x_{1}$ un vecteur propre associé, on obtient 

$$
\left| \lambda_ {1} \right| \| \mathbf {x} _ {1} \| _ {\infty} = \left\| \lambda_ {1} \mathbf {x} _ {1} \right\| _ {\infty} = \left\| A \mathbf {x} _ {1} \right\| _ {\infty} \leqslant N _ {\infty} (A) \| \mathbf {x} _ {1} \| _ {\infty}.
$$

On en déduit que $\rho(\mathbf{A}) = |\lambda_1| \leqslant N_\infty(\mathbf{A})$ . Le rayon spectral d'une matrice est donc toujours inférieur à la norme infinie de cette matrice. 

Donnons à présent un résultat indiquant que sur $\mathbb{R}^{n}$ et sur $\mathbb{C}^{n}$ ( $n \in \mathbb{N}^{*}$ ), toutes le normes sont équivalentes deux à deux. Sa démonstration, qui utilise la notion de suite de Cauchy, sera donnée ultérieurement (voir p. 406). 

THÉORÈME 7.1 Toutes les normes sur $\mathbb{K}^{n}$ ( $n\in\mathbb{N}^{*}$ ) sont équivalentes. 

Sur $\mathbb{K}^{n}$ , toutes les normes sont équivalentes mais toutes les distances ne le sont pas. Par exemple, sur $\mathbb{R}^{2}$ la distance euclidienne $d_{2}$ n'est pas équivalente à la distance $^{(34)}$ $d$ définie par : 

$$
\begin{array}{l} d (\mathbf {x}, \mathbf {y}) = d _ {2} (\mathbf {x}, \mathbf {y}) \quad \text { si } \mathbf {x}, \mathbf {y} \text { et   l'origine   sont   alignés } \\ d (\mathbf {x}, \mathbf {y}) = d _ {2} (\mathbf {x}, \mathbf {0}) + d (\mathbf {0}, \mathbf {y}) \quad \text { sinon. } \end{array}
$$

On a $d_{2} \leqslant d$ mais pour tout réel strictement positif $C$ les éléments $\mathbf{x} = (C,0)$ et $\mathbf{y} = (C,1)$ vérifient: $d_{2}(\mathbf{x},\mathbf{y}) = 1$ et $d(\mathbf{x},\mathbf{y}) = C + \sqrt{1 + C^{2}}$ . On a donc $d(\mathbf{x},\mathbf{y}) > C d_{2}(\mathbf{x},\mathbf{y})$ . 

On peut toutefois déduire du théorème 7.1 que sur $\mathbb{K}^n$ , toutes les distances subordonnées à des normes sont équivalentes. 

Plus généralement, on a le résultat suivant qui est un corollaire du théorème 7.1. 

THÉORÈME 7.2 Sur un K-espace vectoriel de dimension finie, toutes les normes sont équivalentes deux à deux. 

Démonstration Soit $E$ un $\mathbb{K}$ -espace vectoriel de dimension $n$ dont la base canonique est notée $(\mathbf{e}_{1},\ldots,\mathbf{e}_{n})$ . Considérons l'isomorphisme $\phi$ qui à un élément $\mathbf{x}=\sum_{k=1}^{n}x_{i}\mathbf{e}_{i}$ de $E$ associe ses composantes $(x_{1},\ldots,x_{n})$ dans la base canonique: 

$$
\phi : \mathbf {x} \in E \longmapsto (x _ {1}, \dots , x _ {n}) \in \mathbb {K} ^ {n}.
$$

À deux normes $N_{1}$ et $N_{2}$ sur $E$ , on peut associer les applications 

$$
\begin{array}{l l} & \nu_ {1}: (x _ {1}, \ldots , x _ {n}) \in \mathbb {K} ^ {n} \longmapsto N _ {1} (\phi^ {- 1} (x _ {1}, \ldots , x _ {n})) \in \mathbb {R} ^ {+} \\ \text {et} & \nu_ {2}: (x _ {1}, \ldots , x _ {n}) \in \mathbb {K} ^ {n} \longmapsto N _ {2} (\phi^ {- 1} (x _ {1}, \ldots , x _ {n})) \in \mathbb {R} ^ {+} \end{array}
$$

qui sont des normes sur $\mathbb{K}^{n}$ . D'après le théorème 7.1, elles sont équivalentes : il existe donc $C_{1}, C_{2} \in \mathbb{R}_{+}^{*}$ tels que pour tout $(x_{1}, \ldots, x_{n}) \in \mathbb{K}^{n}$ 

$$
C _ {1} \nu_ {1} (x _ {1}, \dots , x _ {n}) \leqslant \nu_ {2} (x _ {1}, \dots , x _ {n}) \leqslant C _ {2} \nu_ {1} (x _ {1}, \dots , x _ {n}),
$$

autrement dit tels que, 

$$
C _ {1} N _ {1} \left(\phi^ {- 1} \left(x _ {1}, \dots , x _ {n}\right)\right) \leqslant N _ {2} \left(\phi^ {- 1} \left(x _ {1}, \dots , x _ {n}\right)\right) \leqslant C _ {2} N _ {1} \left(\phi^ {- 1} \left(x _ {1}, \dots , x _ {n}\right)\right).
$$

On en conclut que pour tout $\mathbf{x} \in E$ , on a $C_1 N_1(\mathbf{x}) \leqslant N_2(\mathbf{x}) \leqslant C_2 N_1(\mathbf{x})$ ; les deux normes $N_1$ et $N_2$ sont donc équivalentes. 

Sur un espace vectoriel qui n'est pas de dimension finie, cette propriété n'est pas vraie. Certaines normes peuvent être équivalentes, mais toutes les normes ne sont pas équivalentes deux à deux. Nous avons par exemple vu p. 360 que sur l'espace vectoriel K[X] les normes $N_{1}$ et $N_{\infty}$ n'étaient pas équivalentes. 

COROLLAIRE 7.1 Soient $E$ un espace vectoriel sur $\mathbb{K}$ de dimension $n$ et $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ une base de $E$ . Toute norme sur $E$ est équivalente à la norme infinie définie pour tout vecteur $\mathbf{x}$ de $E$ de composantes $(x_1, \ldots, x_n)$ dans la base $\mathcal{B}$ par $\| \mathbf{x} \|_{\infty} = \max_{1 \leqslant i \leqslant n} |x_i|$ 

Terminons cette partie consacrée aux espaces vectoriels normés en donnant les normes usuelles sur l'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ des applications continues de $[a,b]$ dans R. 

## PROPOSITION 7.6 (Normes usuelles sur $\mathcal{C}^0 ([a,b],\mathbb{R}))$

Les applications suivantes sont des normes sur l'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ des applications continues de $[a,b]$ dans $\mathbb{R}$ : 

$$
N _ {1}: f \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \quad \longmapsto \quad \int_ {a} ^ {b} | f (x) | \mathrm{d} x,
$$

$$
N _ {2}: f \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \quad \longmapsto \quad \sqrt {\int_ {a} ^ {b} | f (x) | ^ {2} \mathrm{d} x}
$$

$$
N _ {\infty}: f \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \quad \longmapsto \sup _ {x \in [ a, b ]} | f (x) |.
$$

L'application $N_{1}$ est appelée norme de la convergence en moyenne, $N_{2}$ norme de la convergence quadratique et $N_{\infty}$ norme de la convergence uniforme. 

Démonstration Il résulte des propriétés de la borne supérieure (voir la proposition 2.1 p. 68) que l'application $N_{\infty}$ est une norme. La vérification du fait que $N_1$ et $N_2$ sont des normes est laissée en exercice; on pourra s'inspirer des exemples de la p. 348. 

Remarque L'application $N_{\infty}: f \in \mathcal{B}([a, b], \mathbb{R}) \mapsto \sup_{x \in [a, b]} |f(x)|$ définit aussi une norme sur l'ensemble $\mathcal{B}([a, b], \mathbb{R})$ des applications bornées de $[a, b]$ dans R. Par contre, une application bornée n'étant pas nécessairement intégrable, les fonctions $N_{1}$ et $N_{2}$ ne sont pas des normes sur $\mathcal{B}([a, b], \mathbb{R})$ . 

## 7.3 Topologie dans un espace métrique

Nous allons étendre au cas d'un espace métrique $(E,d)$ quelconque un certain nombre de notions de topologie $^{(35)}$ qui ont été introduites dans le Cours de première année dans le cas de la droite réelle $^{(36)}$ puis dans le chap. 4 de cet ouvrage dans le cas du plan complexe. Toutes les notions topologiques introduites dans cette partie restent bien entendu valables dans le cas d'un espace vectoriel normé $(E,N)$ en considérant sur E la distance d subordonnée à la norme N : 

$$
d: (\mathbf {x}, \mathbf {y}) \in E \longmapsto N (\mathbf {y} - \mathbf {x}).
$$

## 7.3.1 Ensembles ouverts et ensembles fermés

DÉFINITION 7.5 Soient (E,d) un espace métrique, $x_0$ un élément de E et r un réel strictement positif.
✗ On appelle boule ouverte de centre $x_0$ et de rayon r l'ensemble $B_d(x_0,r) = \{x\in E; d(x,x_0) < r\}$ .
✗ On appelle boule fermée de centre $x_0$ et de rayon r l'ensemble $\overline{B}_d(x_0,r) = \{x\in E; d(x,x_0)\leqslant r\}$ . 

## Remarques

1. La notion de boule est étroitement liée à la distance $d$ dont est muni l'ensemble $E$ . Si $\delta$ est une autre distance sur $E$ , les ensembles $B_{d}(x_{0},r)$ et $B_{\delta}(x_{0},r)$ sont distincts (même si les distances sont équivalentes). Lorsqu'aucune confusion n'est à craindre concernant la distance utilisée, nous noterons plus simplement $B(x_{0},r)$ la boule ouverte de centre $x_{0}$ et de rayon $r$ . 

2. Dans le cas où l'espace métrique $(E,d)$ est l'ensemble des complexes muni de la distance subordonnée au module, i.e. $d:(z,z^{\prime})\in\mathbb{C}^{2}\mapsto|z-z^{\prime}|$ , la définition 7.5 correspond à la définition 4.1 p. 164. Plus généralement, on pourra relier les définitions données dans cette partie aux notions concernant la topologie du plan complexe étudiées au chap. 4. 

## Exemples

1. La figure 3 donne les représentations graphiques des boules unités (i.e. les boules de centre l'origine du repère et de rayon $r=1$ ) dans $\mathbb{R}^{2}$ et dans $\mathbb{R}^{3}$ associées aux distances $d_{1}, d_{2}$ et $d_{\infty}$ définies à la proposition 7.2. Par exemple, 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/7bc15c2400b5fa3d9cd982da8147b1ba11047f039d481e27ae1577fa149424d6.jpg)



Fig. 3 Boules unités dans $\mathbb{R}^2$ et dans $\mathbb{R}^3$ pour les distances $d_1$ , $d_2$ et $d_{\infty}$ .


dans $\mathbb{R}^2$ on a 

$$
B _ {d _ {2}} (0, 1) = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) ^ {\frac {1}{2}} <   1 \right\} = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} <   1 \right\}.
$$

La boule unité pour la distance euclidienne dans $\mathbb{R}^2$ est donc le disque de centre l'origine et de rayon 1. Dans $\mathbb{R}^3$ , la boule unité pour la distance euclidienne est la « boule » de centre l'origine et de rayon 1. On a par ailleurs, 

$$
\begin{array}{l} B _ {d _ {\infty}} (0, 1) = \big \{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} ; \max (| x _ {1} |, | x _ {2} |) <   1 \big \} \\ \qquad = \big \{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} ; - 1 <   x _ {1} <   1 \text {   et   } - 1 <   x _ {2} <   1 \big \}. \end{array}
$$

La boule unité pour la distance $d_{\infty}$ dans $\mathbb{R}^{2}$ est donc le carré ]-1, 1[×]-1, 1[. Dans $\mathbb{R}^{3}$ , la boule unité pour la distance euclidienne est le cube ]-1, 1[³. Enfin, on pourra vérifier que la boule unité pour la distance $d_{1}$ dans $\mathbb{R}^{2}$ est un losange et que dans $\mathbb{R}^{3}$ il s'agit d'un octaèdre. 

Signalons que dans $\mathbb{R}$ la boule ouverte (resp. fermée) de centre $x_0$ et de rayon $r$ pour ces trois distances est l'intervalle ouvert $]x_0 - r, x_0 + r[$ (resp. fermé $[x_0 - r, x_0 + r]$ ). 

2. Dans $\mathcal{C}^0 ([a,b],\mathbb{R})$ muni de la distance 

$$
d _ {\infty}: (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \times \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \longmapsto \sup _ {x \in [ a, b ]} | f (x) - g (x) |,
$$

la boule ouverte de centre $f \in \mathcal{C}^{0}([a,b],\mathbb{R})$ et de rayon $r \in \mathbb{R}_{+}^{*}$ correspond à l'ensemble des fonctions continues sur $[a,b]$ dont la représentation graphique se trouve dans le domaine du plan limité par les représentations des applications $f_{-}: x \in [a,b] \mapsto f(x) - r$ et $f_{+}: x \in [a,b] \mapsto f(x) + r$ , voir la figure 4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/e4ec6d358e252e33582792aa534da4b762b50d6eb266982d2de6bdf74933f1ca.jpg)



Fig. 4 Dans $\mathcal{C}^0([a,b],\mathbb{R})$ , représentation de la boule de centre $f$ et de rayon $r$ .


On sera attentif à ne pas confondre au niveau des notations la boule fermée de centre $x_0$ et de rayon $r$ notée $\overline{B}(x_0, r)$ et le complémentaire dans $E$ de la boule ouverte de centre $x_0$ et de rayon $r$ que nous noterons $\complement_E B(x_0, r)$ ou $\complement B(x_0, r)$ quand il n'y aura pas de confusion possible sur l'ensemble $E$ . 

## DÉFINITION 7.6 (Voisinage d'un point)

Soient $(E,d)$ un espace métrique et $x_0$ un élément de $E$ . On dit que le sous-ensemble $A$ de $E$ est un voisinage de $x_0$ dans $E$ si $A$ contient une boule ouverte de centre $x_0$ , i.e. si 

$$
\exists r \in \mathbb {R} _ {+} ^ {*} \quad B (x _ {0}, r) \subset A.
$$

On note $\mathcal{V}(x_0)$ l'ensemble des voisinages de $x_0$ dans $E$ . 

## Remarques

1. L'intersection et la réunion de deux voisinages de l'élément $x_0$ sont aussi des voisinages de $x_0$ . 

2. Toute boule (ouverte ou fermée) de centre $x_{0}$ est un voisinage de $x_{0}$ . 

3. L'ensemble $E$ est voisinage de tous ses éléments. 

## DÉFINITION 7.7 (Ensemble ouvert et ensemble fermé)

✗ Soit (E, d) un espace métrique. Un sous-ensemble non vide A de E est qualifié d'ensemble ouvert si pour tout élément x de A il existe une boule ouverte de centre x contenue dans A, i.e. si 

$$
\forall x \in A \quad \exists r \in \mathbb {R} _ {+} ^ {*} \quad B (x, r) \subset A.
$$

✗ Un sous-ensemble A de E est appelé ensemble fermé si son complémentaire dans E est un ensemble ouvert. 

## Remarques

1. Il résulte de la définition 7.6 qu'un ensemble est ouvert s'il est un voisinage de chacun des ses points. 

2. Par convention, l'ensemble vide est un ouvert de E. Son complémentaire qui est l'ensemble E est donc un fermé. Nous avons mentionné que l'ensemble E est voisinage de chacun de ses points; c'est donc aussi un ouvert. Le complémentaire de l'ensemble E qui est l'ensemble vide est donc un fermé. On retiendra que l'ensemble vide et l'ensemble E sont à la fois des ouverts et des fermés. 

3. Si $(A, d)$ est un sous-espace métrique de $(E, d)$ alors les ensembles ouverts dans $A$ sont les intersections de $A$ avec les ouverts de $E$ . 

## Exemples

1. Soit $(E, d_{E})$ est un espace métrique et $x_{0}$ un élément de E. Le singleton $\{x_{0}\}$ est un sous-ensemble fermé de E. En effet, son complémentaire qui est l'ensemble $A = \{x \in E ; x \neq x_{0}\}$ est ouvert puisque pour tout $x \in A$ la boule de centre x et de rayon $r = \frac{1}{2}d_{E}(x, x_{0}) > 0$ ne contient pas $x_{0}$ donc est incluse dans A. 

2. Munissons l'ensemble $E$ de la distance $d: (x, y) \in E \mapsto \left\{ \begin{array}{ll} 1 & \text{si } x = y \\ 0 & \text{sinon} \end{array} \right.$ 

appelée distance discrète. Pour tout $x_{0} \in E$ on a $B(x_{0}, \frac{1}{2}) = \{x_{0}\}$ donc pour cette distance le singleton $\{x_{0}\}$ est un sous-ensemble ouvert de E (il est donc à la fois ouvert et fermé dans E compte tenu de ce qui a été établi à l'exemple précédent). 

3. Soit $(E, d_E)$ est un espace métrique et $D = \{(y_1, y_2) \in E^2; y_1 = y_2\}$ . Dans $E^2$ muni de la distance produit $^{(37)}$ 

$$
d _ {1}: ((x _ {1}, x _ {2}), (y _ {1}, y _ {2})) \in E ^ {2} \mapsto d _ {E} (x _ {1}, y _ {1}) + d _ {E} (x _ {2}, y _ {2}),
$$

l'ensemble $D$ est fermé. Pour le montrer, établissons que le complémentaire de $D$ est un ensemble ouvert. Il s'agit de montrer que si $y = (y_1, y_2)$ désigne un élément quelconque de $\mathbb{C}D$ alors il existe un réel $\alpha > 0$ tel que la boule $B(y, \alpha)$ soit incluse dans $\mathbb{C}D$ . Notons $\beta = d_E(y_1, y_2)$ (qui est strictement positif car $y_1 \neq y_2$ puisque $y \in \mathbb{C}D$ ) et montrons que pour $\alpha = \frac{1}{2}\beta$ on a $B(y, \alpha) \subset \mathbb{C}D$ . Considérons un élément quelconque $z = (z_1, z_2)$ de $B(y, \alpha)$ et montrons que $z \in \mathbb{C}D$ , i.e. que $z_1 \neq z_2$ . On a $d_1(y, z) = d_E(y_1, z_1) + d_E(y_2, z_2) < \frac{1}{2}\beta$ et par l'inégalité triangulaire 

$$
d _ {E} (y _ {1}, y _ {2}) \leqslant d _ {E} (y _ {1}, z _ {1}) + d _ {E} (z _ {1}, z _ {2}) + d _ {E} (z _ {2}, y _ {2}).
$$

On en déduit que 

$$
d _ {E} (z _ {1}, z _ {2}) \geqslant d _ {E} (y _ {1}, y _ {2}) - (\underbrace {d _ {E} (y _ {1} , z _ {1}) + d _ {E} (z _ {2} , y _ {2})} _ {= d _ {1} (y, z)}) > \beta - \frac {1}{2} \beta = \frac {1}{2} \beta .
$$

On en conclut que $d_E(z_1, z_2)$ est strictement positif ce qui implique que $z_1$ est nécessairement distinct de $z_2$ . 

Un ensemble peut être ni ouvert ni fermé. Contrairement à son sens dans le langage courant, « fermé » n'est pas le contraire d' « ouvert ». Par ailleurs, un ensemble peut être à la fois ouvert et fermé. Par exemple, dans $\mathbb{R}^n$ muni de la distance discrète (voir p. 346), la boule ouverte $B(x_0,1)$ est réduite au singleton $\{x_0\}$ qui est un ouvert et un fermé pour cette distance. 

PROPOSITION 7.7 Dans un espace métrique $(E,d)$ , toute boule ouverte est un ensemble ouvert et toute boule fermée est un ensemble fermé $^{(38)}$ . 

Démonstration $\triangleright$ Considérons la boule ouverte $B(x_0, r_0)$ où $x_0 \in E$ et $r_0 \in \mathbb{R}_+^*$ et un élément $x_1$ quelconque de $B(x_0, r_0)$ ; il s'agit de montrer que l'on peut trouver une boule ouverte de centre $x_1$ incluse dans $B(x_0, r_0)$ , voir le dessin de gauche de la figure 5. Si $r_1 = r_0 - d(x_1, x_0)$ alors pour tout $x \in B(x_1, r_1)$ , l'inégalité triangulaire $^{(39)}$ nous donne : 

$$
d (x, x _ {0}) \leqslant d (x, x _ {1}) + d (x _ {1}, x _ {0}) <   r _ {1} + d (x _ {1}, x _ {0}) = r _ {0}.
$$

Cela signifie que tous les éléments $x$ de $B(x_1, r_1)$ appartiennent à $B(x_0, r_0)$ et ceci quel que soit le choix de $x_1$ dans $B(x_0, r_0)$ . D'après la définition 7.7, l'ensemble $B(x_0, r_0)$ est un ensemble ouvert. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/cee07c48af25ca130813e992bf71f297cc8bd72441c1e270b919980d9ebb0e43.jpg)



Fig. 5 Les deux situations considérées.


$\geq$ Considérons la boule fermée $\overline{B}(x_0, r_0)$ où $x_0 \in E$ et $r_0 \in \mathbb{R}_+^*$ . Pour montrer que $\overline{B}(x_0, r_0)$ est un ensemble fermé, il faut montrer que son complémentaire $\overline{\mathbb{C}}\overline{B}(x_0, r_0)$ est un ensemble ouvert de $E$ . Considérons un élément $x_1$ quelconque de $\overline{\mathbb{C}}\overline{B}(x_0, r_0)$ ; il s'agit de montrer que l'on peut trouver une boule ouverte de centre $x_1$ incluse dans $\overline{\mathbb{C}}\overline{B}(x_0, r_0)$ , voir le dessin de droite de la figure 5. Soit $r_1 = d(x_1, x_0) - r_0$ ; pour tout $x \in B(x_1, r_1)$ , l'inégalité triangulaire nous donne: 

$$
d \left(x _ {1}, x _ {0}\right) \leqslant d \left(x _ {1}, x\right) + d \left(x, x _ {0}\right) <   r _ {1} + d \left(x, x _ {0}\right) = d \left(x _ {1}, x _ {0}\right) - r _ {0} + d \left(x, x _ {0}\right).
$$

On en déduit que $d(x, x_0) > r_0$ ce qui signifie que tous les éléments $x$ de $B(x_1, r_1)$ appartiennent à $\mathbb{C}\overline{B}(x_0, r_0)$ et ceci quel que soit le choix de $x_1$ dans $\mathbb{C}\overline{B}(x_0, r_0)$ . L'ensemble $\mathbb{C}\overline{B}(x_0, r_0)$ est donc bien un ensemble ouvert ce qui implique que la boule fermée $\overline{B}(x_0, r_0)$ est un ensemble fermé. 

La notion d'ensemble ouvert dans un espace métrique $(E,d)$ dépend de la distance d. En général, un même ensemble E possède des sous-ensembles ouverts et fermés différents si on le munit successivement de deux distances différentes. 

Les ouverts définis sur un ensemble E par une distance d, forment ce qui est appelé la « topologie » induite par la distance d. Deux distances d et $\delta$ définissent la même topologie sur E si les sous-ensembles qui sont ouverts pour d le sont aussi pour $\delta$ , et inversement $^{(40)}$ . Dans ce cas on dit que les deux distances sont « topologiquement équivalentes ». 

La proposition suivante indique que deux distances d et $\delta$ , équivalentes au sens de la définition 7.2, sont topologiquement équivalentes et induisent la même topologie sur E (les ensembles ouverts dans $(E,d)$ et $(E,\delta)$ sont les mêmes). 

PROPOSITION 7.8 Soient $(E,d)$ un espace métrique et A un sous-ensemble de E, ouvert dans $(E,d)$ . Si $\delta$ est une distance équivalente à d alors A est aussi un ouvert dans $(E,\delta)$ . 

Démonstration Pour montrer que $A$ est un ouvert dans $(E, \delta)$ , il faut montrer qu'étant donné un élément $x$ de $A$ , on peut trouver un réel $\rho$ strictement positif tel que la boule $B_{\delta}(x, \rho)$ soit incluse dans $A$ . D'après la définition 7.7, puisque $A$ est ouvert dans $(E, d)$ , 

$$
\exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in E \quad (d (x, y) <   r \implies y \in A).
$$

Comme $d$ et $\delta$ sont deux distances équivalentes, il existe $C \in \mathbb{R}_{+}^{*}$ tel que $d(x,y) \leqslant C \delta(x,y)$ . On en déduit que si $\delta(x,y) < r/C$ alors $d(x,y) < r$ et $y \in A$ . On en conclut qu'en prenant $\rho = r/C$ , on a 

$$
\forall y \in E \quad (\delta (x, y) <   \rho \implies y \in A),
$$

autrement dit que la boule $B_{\delta}(x,\rho)$ est incluse dans $A$ . 

Un corollaire de la proposition 7.8 est que si un ensemble est fermé dans $(E,d)$ alors il est fermé dans $E$ muni d'une distance équivalente à $d$ . 

La proposition 7.8 n'admet pas de réciproque : deux distances peuvent être topologiquement équivalentes sans être équivalentes au sens de la définition 7.2. Par exemple, sur $\mathbb{R}$ la distance $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ 
n'est pas équivalente à la distance usuelle $\delta : (x, y) \in \mathbb{R}^2 \mapsto |x - y|$ , voir p. 352. Toutefois, ces deux distances sont topologiquement équivalentes : on peut montrer que les ensembles ouverts dans $\mathbb{R}$ muni de la distance $d$ sont également les ensembles ouverts dans $\mathbb{R}$ muni de la distance $\delta$ . 

## Remarques

1. Le cas des espaces vectoriels normés est un peu particulier. Les distances associées à deux normes qui ne sont pas équivalentes ne peuvent pas engendrer une même topologie. 

2. Pour montrer que deux topologies induites sur un ensemble E par deux distances d et $\delta$ sont distinctes, il suffit de montrer qu'un sous-ensemble de E est ouvert (ou fermé, ou ni ouvert ni fermé) avec l'une des distances mais pas avec l'autre. 

LEMME 7.1 Tout ouvert d'un espace métrique $(E,d)$ est réunion de boules ouvertes. 

Démonstration Si $A$ est un ensemble non vide et ouvert dans l'espace métrique $(E, d)$ , on peut associer, par définition, à tout élément $a$ de $A$ un réel $r_a > 0$ tel que $B(a, r_a) \subset A$ . On a donc $\bigcup_{a \in A} B(a, r_a) \subset A$ . Par ailleurs, puisque $a \in B(a, r_a)$ on a aussi $A = \bigcup_{a \in A} \{a\} \subset \bigcup_{a \in A} B(a, r_a)$ . On en déduit que $A = \bigcup_{a \in A} B(a, r_a)$ . 

D'un point de vue pratique, comme tout ensemble ouvert est réunion de boules ouvertes, pour étudier les propriétés topologiques d'un espace métrique, on peut se contenter de considérer les boules ouvertes de cet espace. 

La proposition suivante indique que le lemme 7.1 admet une réciproque : la réunion de boules ouvertes est un ouvert. 

PROPOSITION 7.9 (Union et intersection d'ouverts ou de fermés)
✗ L'union d'un nombre quelconque $^{(41)}$ d'ensembles ouverts est un ensemble ouvert. L'intersection d'un nombre fini d'ensembles ouverts est un ensemble ouvert.
✗ L'intersection d'un nombre quelconque d'ensembles fermés est un ensemble fermé. L'union d'un nombre fini d'ensembles fermés est un ensemble fermé. 

Démonstration $\triangleq$ Soit $(O_{i})_{i\in I}$ ( $I\subset\mathbb{R}$ ) une famille (non nécessairement dénombrable) d'ensembles ouverts et soit $O$ la réunion de ces ensembles. Un élément $x$ quelconque de $O$ appartient nécessairement à au moins un des ensembles $O_{i}$ . Supposons que $x$ appartienne à l'ensemble $O_{i_{0}}$ , voir le dessin de gauche de la figure 6. Comme $O_{i_{0}}$ est un ensemble ouvert, on peut trouver pour chacun de ses éléments une boule ouverte centrée en l'élément considéré qui soit incluse dans $O_{i_0}$ . C'est en particulier le cas pour $x$ : il existe un réel $r > 0$ tel que $B(x, r) \subset O_{i_0}$ . Mais comme $O_{i_0}$ est inclus dans $O$ la boule $B(x, r)$ est incluse dans $O$ . On a ainsi montré que pour tout élément $x$ de $O$ , il existe un réel $r > 0$ tel que $B(x, r) \subset O$ . L'ensemble $O$ est donc ouvert. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/d36f847457b78fddb31d6da3401c70a856310e938c9c614564a246b28177f116.jpg)



Fig. 6 Les deux situations considérées.


$\geq$ Soit $(O_{i})_{i\in\{1,\ldots,n\}}$ une famille finie d'ensembles ouverts; désignons par $O$ l'intersection de ces ensembles. Si l'intersection est l'ensemble vide, il s'agit bien d'un ouvert. Supposons donc cette intersection non vide et considérons un élément $x$ quelconque de $O$ , voir le dessin de droite de la figure 6. Il appartient nécessairement à tous les ensembles $O_{i}$ et comme ces ensembles sont ouverts, pour tout $i\in\{1,\ldots,n\}$ il existe un réel $r_{i}>0$ tel que $B(x,r_{i})\subset O_{i}$ . Si $r=\min_{i\in\{1,\ldots,n\}}r_{i}$ alors $r>0$ et pour tout $i\in\{1,\ldots,n\}$ on a $B(x,r)\subset B(x,r_{i})\subset O_{i}$ . On a par conséquent $B(x,r)\subset O$ et $O$ est donc un ensemble ouvert. 

$\triangleright$ Les propriétés concernant les ensembles fermés s'obtiennent à partir des propriétés montrées pour les ensembles ouverts en utilisant les lois de Morgan $^{(42)}$ . 

Remarque L'intersection d'un nombre infini d'ouverts n'est pas nécessairement un ensemble ouvert. Ce qui ne « marche pas » avec une intersection infinie dans la démonstration qui a été faite de la proposition 7.9 est que si l'ensemble I est infini, on doit remplacer $r = \min_{i \in \{1, \ldots, n\}} r_i$ par $r = \inf_{i \in I} r_i$ et $r$ peut alors valoir 0. Pour illustrer cette possibilité, on peut de considérer l'intersection sur $\mathbb{N}^*$ (qui est un ensemble infini) de toutes les boules ouvertes de centre 0 et de rayon $1/n$ . On a $r = \inf_{n \in \mathbb{N}^*} \frac{1}{n} = 0$ et $\bigcap_{n \in \mathbb{N}^*} B(0, \frac{1}{n}) = \{0\}$ qui est un ensemble fermé. 

## 7.3.2 Intérieur et adhérence d'un ensemble

DÉFINITION 7.8 (Intérieur)
Soient $E,d$ un espace métrique, A un sous-ensemble non vide de E et $x_{0}$ un élément de E.
✗ On dit que $x_{0}$ est un point intérieur à A si A est un voisinage de $x_{0}$ .
Autrement dit, si $\exists r \in \mathbb{R}_{+}^{*} \quad B(x_{0},r) \subset A$ .
✗ L'ensemble des points intérieurs à A est noté Int(A) ou $\mathring{A}$ et est appelé intérieur de A. 

## Remarques

1. L'intérieur d'un sous-ensemble $A$ de $E$ est un ensemble ouvert. Pour le montrer, il faut vérifier que pour tout $x_0 \in \operatorname{Int}(A)$ , il existe $r \in \mathbb{R}_+^*$ tel que $B(x_0, r) \subset \operatorname{Int}(A)$ . D'après la définition 7.8, pour tout $x_0 \in \operatorname{Int}(A)$ , il existe $r \in \mathbb{R}_+^*$ tel que $B(x_0, r) \subset A$ . Or $B(x_0, r)$ est un ouvert, donc pour tout $x \in B(x_0, r)$ il existe $\rho \in \mathbb{R}_+^*$ tel que $B(x, \rho) \subset B(x_0, r)$ . Ceci implique en particulier que $B(x, \rho) \subset A$ et par conséquent que $x$ est un point intérieur à $A$ . On a donc bien $B(x_0, r) \subset \operatorname{Int}(A)$ . 

2. L'intérieur d'un sous-ensemble $A$ de $E$ est le plus grand ouvert contenu dans $A$ . Considérons en effet un ouvert $O$ contenu dans $A$ ; pour tout $x \in O$ , il existe $r \in \mathbb{R}_+^*$ tel que $B(x, r) \subset O$ et par conséquent tel que $B(x, r) \subset A$ . Cela signifie que $x \in \operatorname{Int}(A)$ et donc que $O \subset \operatorname{Int}(A)$ . Ainsi, $\operatorname{Int}(A)$ est un ouvert et tout ouvert inclus dans $A$ est inclus dans $\operatorname{Int}(A)$ ; c'est donc que $\operatorname{Int}(A)$ est le plus grand ouvert contenu dans $A$ . On en déduit que $\operatorname{Int}(A) \subset A$ et $\operatorname{Int}(\operatorname{Int}(A)) = \operatorname{Int}(A)$ . De plus, $A$ est ouvert si et seulement si $\operatorname{Int}(A) = A$ . 

3. L'intérieur d'un sous-ensemble $A$ de $E$ est la réunion de tous les ouverts contenus dans $A$ . En effet, la réunion $X$ de tous les ouverts contenus dans $A$ contient l'ouvert $\operatorname{Int}(A)$ et est un ouvert inclus dans $A$ ; on a donc $\operatorname{Int}(A) \subset X$ . Par ailleurs, comme $\operatorname{Int}(A)$ est le plus grand ouvert contenu dans $A$ on a également $X \subset \operatorname{Int}(A)$ . Ainsi, $X = \operatorname{Int}(A)$ . 

On a également les propriétés suivantes. 

PROPOSITION 7.10 Soient $(E,d)$ un espace métrique et $A$ et $B$ deux sous-ensembles non vides de $E$ .  
1. $A \subset B \Longrightarrow \operatorname{Int}(A) \subset \operatorname{Int}(B)$ ;  
2. $\operatorname{Int}(A \cap B) = \operatorname{Int}(A) \cap \operatorname{Int}(B)$ ;  
3. $\operatorname{Int}(A) \cup \operatorname{Int}(B) \subset \operatorname{Int}(A \cup B)$ . 

Démonstration $\geq$ Si A est inclus dans B alors $\operatorname{Int}(A)$ qui est inclus dans A est inclus dans B. Or $\operatorname{Int}(A)$ est un ouvert et $\operatorname{Int}(B)$ est le plus grand ouvert inclus dans B. On a donc nécessairement $\operatorname{Int}(A) \subset \operatorname{Int}(B)$ . 

$\triangleright$ D'une part, Int $(A \cap B)$ est un ouvert qui est inclus dans $A \cap B$ . Il est donc inclus dans $A$ (resp. dans $B$ ). Comme Int $(A)$ (resp. Int $(B)$ ) est le plus grand ouvert inclus dans $A$ (resp. $B$ ) on a Int $(A \cap B) \subset$ Int $(A)$ (resp. Int $(A \cap B) \subset$ Int $(B)$ ). On en déduit que Int $(A \cap B) \subset$ Int $(A) \cap$ Int $(B)$ . D'autre part, Int $(A) \cap$ Int $(B)$ est un ouvert (c'est l'intersection de deux ouverts) qui est inclus dans $A \cap B$ car Int $(A) \subset A$ et Int $(B) \subset B$ . Comme Int $(A \cap B)$ est le plus grand ouvert inclus dans $A \cap B$ on en déduit que Int $(A) \cap$ Int $(B) \subset$ Int $(A \cap B)$ . 

$\triangleright$ Int $(A)\cup$ Int $(B)$ est un ouvert (c'est la réunion de deux ouverts) qui est inclus dans $A\cup B$ . Comme Int $(A\cup B)$ est le plus grand ouvert inclus dans $A\cup B$ , on a nécessairement Int $(A)\cup$ Int $(B)\subset$ Int $(A\cup B)$ . 

On n'a pas nécessairement $\operatorname{Int}(A) \cup \operatorname{Int}(B) = \operatorname{Int}(A \cup B)$ . Prenons par exemple $A = [0,1[\text{ et } B = [1,2]; \text{ on a } \operatorname{Int}(A) =]0,1[\text{ et } \operatorname{Int}(B) =]1,2[\text{ et par conséquent } \operatorname{Int}(A) \cup \operatorname{Int}(B) =]0,2[\setminus\{1\}\text{ alors que } A \cup B = [0,2]\text{ et } \operatorname{Int}(A \cup B) =]0,2[$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/affa88969e6eb963886c7c26fabbdf7bdfaf70a1bd271a2518430be6969b02aa.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/f6d2aa8a3ba646f764de4e2f5558adac981c885846d3f5f169a4ce9f7d04d2af.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/800cbfbf8382ca5e5559a2a362c4b1ed80be0797f458e61bb9e00d508efb9456.jpg)



Fig. 7 Exemple d'un ensemble A de $R^{2}$ (à gauche en grisé), de son intérieur (au centre) et de son adhérence (à droite). On matérialise par des traits pleins l'appartenance à l'ensemble et par des pointillés la non-appartenance.


## DÉFINITION 7.9 (Adhérence)

Soient $(E, d)$ un espace métrique, $A$ un sous-ensemble non vide de $E$ et $x_0$ un élément de $E$ . 

✗ On dit que $x_{0}$ est un point adhérent à A si toute boule ouverte de centre $x_{0}$ contient au moins un élément de A, i.e. si 

$$
\forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in A \quad d (y, x _ {0}) <   r.
$$

L'ensemble des points adhérents à A est noté $\overline{A}$ et est appelé adhérence de A. $\times$ On dit que $x_0$ est un point d'accumulation de A si toute boule ouverte de centre $x_0$ contient au moins un élément de A autre que $x_0$ . 

1 - Montrer que $A \subset \overline{A}$ mais qu'en général il n'y a pas égalité de ces ensembles. 

## Remarques

1. D'après la définition 7.6, $x_0$ est un point adhérent à $A$ si et seulement si tout voisinage de $x_0$ contient au moins un élément de $A$ et $x_0$ est un point d'accumulation de $A$ si et seulement si tout voisinage de $x_0$ contient au moins un élément de $A$ autre que $x_0$ . 

2. Un point d'accumulation de $A$ est un point adhérent à $A$ mais la réciproque est fausse. Un point adhérent à l'ensemble $A$ qui n'est pas un point d'accumulation est appelé un point isolé. 

3. L'adhérence d'un sous-ensemble non vide $A$ de $E$ est l'intersection de tous les fermés qui contiennent $A$ (c'est donc un fermé). Il s'agit du plus petit ensemble fermé contenant $A$ ; on a donc $A \subset \overline{A}$ et $\overline{\overline{A}} = \overline{A}$ . De plus, voir l'exercice 7.9, 

A est fermé si et seulement si $A = \overline{A}$ . 

4. On appelle frontière d'un sous-ensemble $A$ de $E$ et on note $\operatorname{Fr}(A)$ l'ensemble des éléments de $E$ qui appartiennent à l'adhérence de $A$ mais pas à l'intérieur de $A$ , i.e. $\operatorname{Fr}(A) = \overline{A} \setminus \operatorname{Int}(A)$ . On montre que $\operatorname{Fr}(A) = \overline{A} \cap \overline{\mathbb{C}_E A}$ autrement dit que les éléments de la frontière de $A$ sont les points qui sont adhérents à $A$ et à son complémentaire. Comme il s'agit de l'intersection de deux fermés, la frontière de $A$ est un ensemble fermé. 

Exercice 7.9 Soient $(E,d)$ un espace métrique et $A$ un sous-ensemble non vide de $E$ . 

$$
A = \overline {{A}}.
$$

b) Montrer que si $A = \overline{A}$ alors $A$ est fermé. 

On a également les propriétés suivantes. 

PROPOSITION 7.11 Soient $(E,d)$ un espace métrique et $A$ et $B$ deux sous- ensembles non vides de $E$ .  
1. $\overline{\mathbb{C}_EA} = \mathbb{C}_E\mathrm{Int}(A)$ et $\operatorname {Int}\left(\mathbb{C}_EA\right) = \mathbb{C}_EA$ ;  
2. $A\subset B\Longrightarrow \overline{A}\subset \overline{B}$ ;  
3. $\overline{A\cup B} = \overline{A}\cup \overline{B}$ ;  
4. $\overline{A\cap B}\subset \overline{A}\cap \overline{B}$ . 

Démonstration $\triangleright$ Montrons que $\overline{\mathbb{C}_{E}A}=\mathbb{C}_{E}\operatorname{Int}(A)$ . Un élément $x$ appartient à $\mathbb{C}_{E}\operatorname{Int}(A)$ s'il n'appartient pas à $\operatorname{Int}(A)$ , on a donc $^{(43)}$ : 

$$
\begin{array}{r c l r c l} x \in \mathbb {C} _ {E} \mathrm{Int} (A) & \Longleftrightarrow & \forall r \in \mathbb {R} _ {+} ^ {*} & B (x, r) \not \subseteq A \\ & \Longleftrightarrow & \forall r \in \mathbb {R} _ {+} ^ {*} & \exists y \in B (x, r) & y \notin A. \end{array}
$$

Par ailleurs, d'après la définition 7.9, 

$$
\begin{array}{r c l r c l} x \in \overline {{\mathbb {C} _ {E} A}} & \Longleftrightarrow & \forall r \in \mathbb {R} _ {+} ^ {*} & \exists y \in \mathbb {C} _ {E} A & d (x, y) <   r \\ & \Longleftrightarrow & \forall r \in \mathbb {R} _ {+} ^ {*} & \exists y \in \mathbb {C} _ {E} A & y \in B (x, r). \end{array}
$$

On en déduit que $\overline{\mathbb{C}_{E}A}=\mathbb{C}_{E}\mathrm{Int}(A)$ . 

$\triangleq$ Montrons que $\operatorname{Int}\left(\mathbb{C}_{E}A\right)=\mathbb{C}_{E}\overline{A}$ . On a d'une part, d'après la définition 7.8, 

$$
\begin{array}{r c l} x \in \operatorname{Int} \left(\mathbb {C} _ {E} A\right) & \Longleftrightarrow & \exists r \in \mathbb {R} _ {+} ^ {*} \quad B (x, r) \subset \mathbb {C} _ {E} A \\ & \Longleftrightarrow & \exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in B (x, r) \quad y \in \mathbb {C} _ {E} A. \end{array}
$$

D'autre part, d'après la définition 7.9, on a $^{(44)}$ 

$$
\begin{array}{r c l} x \in \mathbb {C} _ {E} \overline {{A}} & \Longleftrightarrow & x \notin \overline {{A}} \\ & & \Longleftrightarrow \\ & & \Longleftrightarrow \end{array} \quad \text { non }   (\forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in B (x, r) \quad y \in A)   (\exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in B (x, r) \quad y \in \mathbb {C} _ {E} A).
$$

On en déduit que $x \in \operatorname{Int}\left(\mathbb{C}_E A\right)$ si et seulement si $x \in \mathbb{C}_E \overline{A}$ , ce qui signifie que $\operatorname{Int}\left(\mathbb{C}_E A\right) = \mathbb{C}_E \overline{A}$ . 

$\triangleq$ D'après la proposition 7.10, pour tous sous-ensembles $C$ et $D$ non vides de $E$ , on a $\operatorname{Int}(C \cap D) = \operatorname{Int}(C) \cap \operatorname{Int}(D)$ . En prenant $C = \complement_E A$ , $D = \complement_E B$ et en utilisant la première des relations que l'on vient de montrer, on obtient : 

$$
\mathbb {C} _ {E} \mathrm{Int} (C \cap D) = \overline {{\mathbb {C} _ {E} (C \cap D)}} = \overline {{\mathbb {C} _ {E} C \cup \mathbb {C} _ {E} D}} = \overline {{A \cup B}}
$$

$$
\text { et } \quad \mathbb {C} _ {E} (\operatorname{Int} (C) \cap \operatorname{Int} (D)) = \mathbb {C} _ {E} \operatorname{Int} (C) \cup \mathbb {C} _ {E} \operatorname{Int} (D) = \overline {{\mathbb {C} _ {E} C}} \cup \overline {{\mathbb {C} _ {E} D}} = \overline {{A}} \cup \overline {{B}}.
$$

On a donc $\overline{A\cup B}=\overline{A}\cup\overline{B}$ . Les deux autres relations, qui se démontrent sur le même principe, sont laissées en exercice. □ 

Dans $\mathbb{R}^n$ muni des distances $d_1$ , $d_2$ ou $d_\infty$ , définies à la proposition 7.2, l'adhérence d'une boule ouverte $B(x_0,r)$ est la boule fermée $\overline{B}(x_0,r)$ , mais cette propriété n'est pas toujours vraie dans un espace métrique. Par exemple, dans $\mathbb{R}^n$ muni de la distance discrète (voir les exemples de la p. 346), la boule ouverte $B(x_0,1)$ est réduite au singleton $\{x_0\}$ (qui est un ouvert et un fermé pour cette distance) et par conséquent l'adhérence de la boule ouverte qui est $\overline{B(x_0,1)} = \{x_0\}$ n'est pas égale à la boule fermée $\overline{B}(x_0,1) = \mathbb{R}^n$ . On montre toutefois que dans le cas où l'espace métrique est un espace vectoriel normé (la distance étant subordonnée à la norme) l'adhérence d'une boule ouverte est toujours une boule fermée. 

## DÉFINITION 7.10 (Densité d'un ensemble)

Soient $(E,d)$ un espace métrique et $A$ et $B$ deux sous-ensembles non vides de $E$ . On dit que $A$ est dense dans $B$ si $\overline{A} = B$ , autrement dit si $^{(45)}$ 

$$
\forall x \in B \quad \forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in A \quad d (x, y) <   r.
$$

Remarque La propriété de densité est une relation transitive : si A est dense dans B et si B est dense dans C alors A est dense dans C. En effet, A est dense dans B si et seulement si $\overline{A} = B$ et B est dense dans C si et seulement si $\overline{B} = C$ ; on a donc $\overline{A} = \overline{\overline{A}} = \overline{B} = C$ . 

## Exemples

1. L'ensemble des rationnels $\mathbb{Q}$ est dense dans $\mathbb{R}$ , voir la proposition 3.13 p. 108 du Cours de première année. Plus généralement, l'ensemble $\mathbb{Q}^n$ est dense dans $\mathbb{R}^n$ pour les distances définies p. 354. 

2. Montrons que l'ensemble $\mathcal{GL}_n(\mathbb{K})$ des matrices inversibles de $\mathcal{M}_n(\mathbb{K})$ est dense dans $\mathcal{M}_n(\mathbb{K})$ muni de la distance subordonnée à l'une des normes $N_1$ ou $N_{\infty}$ définies à la proposition 7.5 p. 365 et notée ici $\|\cdot\|$ . Soient M une matrice de $\mathcal{M}_n(\mathbb{K})$ et $r$ un réel strictement positif. Considérons l'application $p_{\mathrm{M}}$ qui au scalaire $\lambda \in \mathbb{K}$ associe le déterminant de $\mathrm{M} - \lambda \mathrm{I}$ ( $p_{\mathrm{M}}$ est la fonction polynomiale associée au polynôme caractéristique $^{(46)}$ de M). Le polynôme caractéristique étant de degré $n$ , il admet au plus $^{(47)}$ $n$ racines dans $\mathbb{K}$ . On peut donc trouver un scalaire $\lambda_0 \in \mathbb{K}$ vérifiant $0 < |\lambda_0| < r$ et $p_{\mathrm{M}}(\lambda_0) \neq 0$ . Posons $\mathrm{M}_0 = \mathrm{M} - \lambda_0\mathrm{I}$ ; Comme $p_{\mathrm{M}}(\lambda_0) = \det(\mathrm{M}_0) \neq 0$ , la matrice M est inversible. De plus, on a 

$$
\left\| \mathrm{M} - \mathrm{M} _ {0} \right\| = \left\| \lambda_ {0} \mathrm{I} \right\| = \left| \lambda_ {0} \right| \left\| \mathrm{I} \right\| = \left| \lambda_ {0} \right| <   r.
$$

On a donc montré que pour tout $M \in \mathcal{M}_{n}(\mathbb{K})$ et pour tout $r \in R_{+}^{*}$ , il existe une matrice $M_{0} \in \mathcal{GL}_{n}(\mathbb{K})$ tel que $d(M_{0}, M) = \|M - M_{0}\| < r$ , ce qui permet d'affirmer que $\mathcal{GL}_{n}(\mathbb{K})$ est dense dans $\mathcal{M}_{n}(\mathbb{K})$ . 

3. Montrons que l'ensemble $S_{00}(\mathbb{K})$ des suites numériques nulles à partir d'un certain rang est dense dans l'ensemble $S_0(\mathbb{K})$ des suites numériques qui convergent vers 0, muni de la distance $d_\infty : ((u_n)_n, (v_n)_n) \in S(\mathbb{K})^2 \mapsto \sup_{n \in \mathbb{N}} |u_n - v_n|$ . Soient $(u_n)_n$ une suite numérique qui converge vers 0 et $r \in \mathbb{R}_+^*$ . Puisque $\lim_{n \to +\infty} u_n = 0$ , 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \qquad (n \geqslant N \quad \Longrightarrow \quad | u _ {n} | \leqslant \frac {1}{2} r).
$$

La suite $(v_{n})_{n}$ définie par $v_{n} = u_{n}$ si $n < N$ et $v_{n} = 0$ sinon, est une suite de $\mathcal{S}_{00}(\mathbb{K})$ et on a 

$$
d _ {\infty} ((u _ {n}) _ {n}, (v _ {n}) _ {n}) = = \sup _ {n <   N} | u _ {n} - v _ {n} | + \sup _ {n \geqslant N} | u _ {n} - v _ {n} | = \sup _ {n \geqslant N} | u _ {n} | \leqslant \frac {1}{2} r <   r.
$$

D'après la définition 7.10, on en déduit que $\mathcal{S}_{00}(\mathbb{K})$ est dense dans $\mathcal{S}_0(\mathbb{K})$ pour la distance $d_{\infty}$ . 

4. L'ensemble des fonctions polynomiales à coefficients réels est dense dans $\mathcal{C}^{0}([a,b],\mathbb{R})$ pour la distance $d_{\infty}$ définie p. 348. Ce résultat est connu sous le nom de théorème de Weierstrass $^{(49)}$ . 

Soient $(E,d)$ un espace métrique et $A$ et $B$ deux sous-ensembles non vides de $E$ ; d'après la proposition 7.11 on a l'inclusion $\overline{A\cap B}\subset\overline{A}\cap\overline{B}$ mais en général il n'y a pas égalité. En particulier, si $A$ et $B$ .sont denses dans $E$ alors $\overline{A}=\overline{B}=E$ et $\overline{A}\cap\overline{B}=E$ mais $A\cap B$ n'est pas nécessairement dense dans $E$ . Par exemple, l'ensemble $\mathbb{Q}$ des nombres rationnels est dense dans $\mathbb{R}$ de même que l'ensemble $\mathbb{R}\setminus\mathbb{Q}$ des nombres irrationnels mais $\mathbb{Q}\cap(\mathbb{R}\setminus\mathbb{Q})$ qui est l'ensemble vide n'est pas dense dans $\mathbb{R}$ . 

Toutefois, on montre que si $A$ et $B$ sont denses dans $E$ et si l'un des deux ensembles est ouvert alors $A \cap B$ est dense dans $E$ . Cette propriété fait l'objet de l'exercice suivant. 

Exercice 7.10 Soient $(E,d)$ un espace métrique et $A$ , $B$ deux sous-ensembles de $E$ . Montrer que si $A$ et $B$ sont denses dans $E$ et si $A$ est ouvert alors $A \cap B$ est dense dans $E$ . 

## 7.3.3 Ensembles bornés

DÉFINITION 7.11 Soient $(E,d)$ un espace métrique et A un sous-ensemble de E. On dit que A est borné s'il existe un élément $x_0$ dans E et un réel strictement positif r tel que A soit inclus dans la boule fermée $\overline{B}(x_0,r)$ , i.e. $si^{(50)}$ 

$$
\exists x _ {0} \in E \quad \exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in A \quad d (x, x _ {0}) \leqslant r.
$$

## Remarques

1. L'inégalité triangulaire permet de vérifier que la propriété d'être bornée ne dépend pas du choix de $x_0$ . Cela signifie en particulier que si $A$ est borné alors il existe un réel strictement positif $r$ tel que $A$ soit inclus dans la boule de centre 0 et de rayon $r$ . 

2. D'après la définition 7.11, l'ensemble $A$ n'est pas borné si 

$$
\forall x _ {0} \in E \quad \forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists x \in A \quad d (x, x _ {0}) > r.
$$

3. Si $A$ et $B$ sont deux sous-ensembles de $E$ avec $A \subset B$ et si $B$ est borné alors $A$ est borné. Par ailleurs, si $A$ est borné alors $\overline{A}$ est borné. 

4. L'intersection d'un nombre quelconque (fini ou infini) d'ensembles bornés et borné. La réunion d'un nombre fini d'ensembles bornés est bornée. Attention, la réunion d'un nombre infini d'ensembles bornés n'est pas nécessairement bornée. Ainsi, dans R muni de la distance usuelle $\bigcup_{n\in\mathbb{N}^{*}}[-1/n,1/n]=[-1,1]$ est borné mais $\bigcup_{n\in\mathbb{N}^{*}}[-n,n]=\mathbb{R}$ n'est pas borné. 

## Exemples

1. Il résulte de la définition 7.11 que dans un espace métrique $(E,d)$ , toute boule fermée $\overline{B}(x_0,r)$ est bornée. Il en est de même des boules ouvertes. 

2. Dans $\mathbb{R}$ muni de la distance usuelle, $\mathbb{R}$ n'est pas borné car pour tout $x_0 \in \mathbb{R}$ et pour tout $r \in \mathbb{R}_+^*$ , le réel $x = x_0 + 2r$ est tel que $d(x, x_0) = |x - x_0| = 2r > r$ . Par contre, si on munit $\mathbb{R}$ de la distance $d: (x, y) \in \mathbb{R} \times \mathbb{R} \mapsto |\arctan(x) - \arctan(y)|$ alors $\mathbb{R}$ est borné car pour tout $x \in \mathbb{R}$ on a $d(x, 0) = |\arctan(x)| \leqslant \frac{\pi}{2}$ . Nous avions établi p. 353 que ces deux distances sur $\mathbb{R}$ n'étaient pas équivalentes. 

3. Considérons l'ensemble $\mathcal{B}(I,\mathbb{R})$ des applications bornées sur l'intervalle $I$ et munissons-le de la distance $d_{\infty}:(f,g)\in\mathcal{B}(I,\mathbb{R})^{2}\mapsto\sup_{x\in I}|f(x)-g(x)|$ . L'ensemble des applications bornées sur $I$ n'est pas borné pour $d_{\infty}$ car pour tout $f_{0}\in\mathcal{B}(I,\mathbb{R})$ et pour tout $r\in\mathbb{R}_{+}^{*}$ la fonction $f:x\in I\mapsto2r+f_{0}(x)$ appartient à $\mathcal{B}(I,\mathbb{R})$ et vérifie 

$$
d _ {\infty} (f _ {0}, f) = \sup _ {x \in I} | f _ {0} (x) - f (x) | = 2 r > r.
$$

Il n'y a pas de contradiction; en considérant des applications de $I$ dans $\mathbb{R}$ « bornées », on considère des applications pour lesquelles l'ensemble $f(I)$ est borné dans $\mathbb{R}$ pour la distance usuelle, voir le Cours de première année p. 565. 

Il résulte de la définition 7.11 que si A est un ensemble borné dans l'espace métrique $(E, d)$ alors A est borné dans l'espace métrique $(E, \delta)$ pour toute distance $\delta$ équivalente à la distance d. Mais un ensemble A peut être borné dans l'espace métrique $(E, d)$ et non borné dans l'espace métrique $(E, \delta)$ si d et $\delta$ sont deux distances qui ne sont pas équivalente, voir les exemples précédents. 

Puisque si deux distances sont équivalentes alors tout ensemble borné pour l'une est également borné pour l'autre, on dispose d'un moyen d'établir que deux distances ne sont pas équivalentes : il suffit de trouver un ensemble qui soit borné pour l'une des distances et pas pour l'autre. Ainsi, nous avons établi au cours de l'exercice 7.1 que l'application 

$$
d: (x, y) \in \mathbb {R} ^ {2} \longmapsto \ln \left(1 + \frac {| x - y |}{1 + | x - y |}\right)
$$

définit une distance dans $\mathbb{R}$ . Pour cette distance, $\mathbb{R}$ est borné car car pour tout $x \in \mathbb{R}$ on a $d(x,0) = \ln\left(1 + \frac{|x|}{1+|x|}\right) \leqslant \ln(2)$ . Cette distance n'est donc pas équivalente à la distance usuelle de $\mathbb{R}$ . 

## 7.3.4 Espaces connexes

On appelle partition $^{(51)}$ d'un ensemble E toute famille $\{A_{i}\}_{i\in I}$ , indicée par un sous-ensemble I de R, de sous-ensembles $A_{i}$ de E qui : 

- sont non vides : $\forall i \in I$ $A_i \neq \varnothing$ ; 

- sont deux à deux disjointes : $\forall (i,j)\in I^{2}$ $(i\neq j\Rightarrow A_{i}\cap A_{j} = \varnothing)$ ; 

- dont la réunion est l'ensemble $E: \bigcup_{i \in I} A_i = E$ . 

DÉFINITION 7.12 (Connexité) 

✗ Un espace métrique $(E,d)$ est dit connexe s'il n'existe pas de partition de E en deux ouverts non vides disjoints. 

✗ Un sous-ensemble A de E est appelée partie connexe de $(E,d)$ si A muni de la distance induite par d est un espace métrique connexe. 

## Remarques

1. De manière équivalente, un espace métrique est connexe s'il n'existe pas de partition de E en deux fermés non vides disjoints. On peut également caractériser un espace métrique connexe de la manière suivante : un espace métrique $(E,d)$ est connexe si les seuls ensembles à la fois ouverts et fermés dans $(E,d)$ sont l'ensemble vide et E. Intuitivement, une partie est connexe si elle est formée « d'un seul morceau », voir la figure 8. 

2. En topologie, le terme « domaine » désigne un sous-ensemble d'un espace métrique qui est à la fois ouvert et connexe. 

## Exemples

1. L'ensemble $\mathbb{R}$ muni de la distance usuelle est connexe. Les parties connexes de $\mathbb{R}$ sont des intervalles. Pour le vérifier, raisonnons par l'absurde et supposons qu'il existe un sous-ensemble $X$ dans $\mathbb{R}$ qui ne soit pas un intervalle et qui soit connexe. Si $X$ n'est pas un intervalle $^{(52)}$ , il existe $(a, b, c) \in \mathbb{R}^3$ tel que 

$$
a \in X, \quad b \in X, \quad a \leqslant c \leqslant b \quad \text { et } \quad c \notin X.
$$

Considérons les ensembles $U = ] - \infty, c[\cap X \text{ et } V = ]c, +\infty[\cap X; U \text{ et } V \text{ sont deux ouverts non vides } (a \in U \text{ et } b \in V)$ , disjoints et $U \cup V = X$ . Par conséquent $\{U, V\}$ forme une partition de $X$ , ce qui contredit l'hypothèse que $X$ est connexe. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/86c6b1029ddbbce2e234301147197981714c562c8765657048e5c0c407cafe87.jpg)



Fig. 8 Exemple d'une partie connexe de $\mathbb{R}^{2}$ muni de la distance euclidienne à gauche et d'une partie non connexe à droite.


2. Plus généralement, $\mathbb{R}^{n}$ muni de l'une des distances définies p. 354 est connexe. De même, $\mathbb{R}^{n} \setminus \{0\}$ est connexe pour la distance euclidienne. 

## Remarques

1. L'intersection de deux parties connexes n'est pas nécessairement connexe. On montre que l'union de deux parties connexes dont l'intersection est non vide est connexe. Si cette intersection est vide, l'union des deux parties connexes peut être ou non connexe; considérer successivement ] - ∞, 0[∪[0, +∞[ et ] - ∞, 0[∪[1, +∞[. 

2. L'adhérence d'une partie connexe est connexe, mais son intérieur ne l'est pas nécessairement. 

3. Dans un espace vectoriel normé, les boules (ouvertes et fermées) sont connexes. Attention, cette propriété n'est pas toujours vraie dans un espace métrique. ◇ 

Il existe une notion plus restrictive $^{(53)}$ que la connexité : la connexité par arcs. 

DÉFINITION 7.13 (Connexité par arcs)  
Un espace métrique $(E,d)$ est dit connexe par arcs si pour tout $(\alpha,\beta)\in E^{2}$ il existe une application continue $^{(54)}\phi$ de $[a,b]$ dans $E$ telle que $\phi(a)=\alpha$ et $\phi(b)=\beta$ . 

On appelle chemin dans un espace métrique $(E,d)$ toute application continue $\phi$ d'un intervalle $[a,b]$ de R dans E. Un espace métrique $(E,d)$ est donc connexe par arcs si deux quelconques de ses points peuvent être joints par un chemin. 

## 7.3.5 Distance à un ensemble

DÉFINITION 7.14 (Distance d'un point à un ensemble)
Soient $(E, d)$ un espace métrique et A un sous-ensemble non vide de E. On appelle distance de l'élément $x_0$ de E à l'ensemble A et on note $\delta(x, A)$ la borne inférieure de l'ensemble $\{d(x, y) ; y \in A\}$ . 

## Remarques

1. Si·A est non vide, la borne inférieure de l'ensemble $\{d(x,y) ; y \in A\}$ existe bien car $^{(55)}$ cet ensemble de réels est non vide et minoré par 0. De plus, cette borne inférieure $\delta(x,A)$ est caractérisée par 

$$
\left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\varepsilon} \in A \quad d (y _ {\varepsilon}, x) <   \delta (x, A) + \varepsilon\right) \quad \text { et } \quad \left(\forall y \in A \quad d (x, y) \geqslant \delta (x, A)\right).
$$

2. Pour tout $(x,y)\in E$ on a $|\delta (x,A) - \delta (y,A)|\leqslant d(x,y)$ . 

Nous allons voir avec les exemples qui suivent, que la définition 7.14 de la distance d'un élément à un ensemble recouvre bien la notion de distance d'un point à une droite ou à un plan définie en géométrie. 

## Exemples

1. Calculons dans $\mathbb{R}^2$ muni de la distance euclidienne, la distance du point $P$ de coordonnées $(x_0, y_0)$ à l'ensemble $\mathcal{D} = \{(x, y) \in \mathbb{R}^2; ax + by + c = 0\}$ où $(a, b, c) \in \mathbb{R}^3, b \neq 0$ (il s'agit d'une droite non parallèle à l'axe des ordonnées), voir la figure 9. On a 

$$
\begin{array}{r c l} \delta (P, \mathcal {D}) & = & \inf _ {Q \in \mathcal {D}} d _ {2} (P, Q) = \inf _ {(x, y) \in \mathcal {D}} \sqrt {(x _ {0} - x) ^ {2} + (y _ {0} - y) ^ {2}} \\ & = & \inf _ {x \in \mathbb {R}} \sqrt {(x _ {0} - x) ^ {2} + \left(y _ {0} + \frac {a x + c}{b}\right) ^ {2}}. \end{array}
$$

En étudiant l'application $f: x \in \mathbb{R} \mapsto (x_0 - x)^2 + (y_0 + \frac{1}{b}(ax + c))^2$ , on vérifie qu'elle atteint son maximum en $x^* = (x_0 b^2 - aby_0 - ac) / (b^2 + a^2)$ . On en déduit que 

$$
\delta (P, \mathcal {D}) = \sqrt {(x _ {0} - x ^ {*}) ^ {2} + \left(y _ {0} + \frac {a x ^ {*} + c}{b}\right) ^ {2}} = \frac {| a x _ {0} + b y _ {0} + c |}{\sqrt {a ^ {2} + b ^ {2}}}.
$$

2. On peut établir de la même manière que dans $\mathbb{R}^3$ muni de la distance euclidienne, la distance du point $P$ de coordonnées $(x_0, y_0, z_0)$ au plan $\mathcal{P} = \{(x, y, z) \in \mathbb{R}^3; ax + by + cz + d = 0\}$ (où $(a, b, c) \neq (0, 0, 0)$ ) est, voir la figure 9, 

$$
\delta (P, \mathcal {P}) = \frac {| a x _ {0} + b y _ {0} + c z _ {0} + d |}{\sqrt {a ^ {2} + b ^ {2} + c ^ {2}}}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/8206c1b112118ff1f1783a46aa56e4273805365df84ddf8d5be0d0c4f2432b70.jpg)



Fig. 9 Distance d'un point à une droite dans $\mathbb{R}^2$ muni de la distance euclidienne et distance d'un point à un plan dans $\mathbb{R}^3$ .


PROPOSITION 7.12 Soient $(E,d)$ un espace métrique et A un sous-ensemble de E. On a 

$$
\overline {{{{A}}}} = \left\{x \in E; \delta (x, A) = 0 \right\}
$$

où $\delta(x, A)$ désigne la distance de l'élément $x$ à l'ensemble $A$ . 

Démonstration $\geq$ Soit $x$ un élément de $E$ tel que $\delta(x, A) = \inf_{y \in A} d(x, y) = 0$ . 

Il résulte des propriétés de la borne inférieure $^{(56)}$ d'un ensemble de réels que : 

$$
\left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\varepsilon} \in A \quad d (x, y _ {\varepsilon}) <   \varepsilon\right) \quad \text { et } \quad \left(\forall y \in A \quad d (x, y) \geqslant 0\right).
$$

On déduit de la première partie de cette assertion que toute boule ouverte de centre $x$ et de rayon $\varepsilon$ contient au moins un élément $y_{\varepsilon}$ de $A$ . Cela signifie d'après la définition 7.9 que $x \in \overline{A}$ . 

$\triangleright$ Réciproquement, montrons que si $x \in \overline{A}$ alors $\delta(x, A) = 0$ ou, ce qui est équivalent $^{(57)}$ , montrons que si $\delta(x, A) \neq 0$ alors $x \notin \overline{A}$ . Supposons que $\delta(x, A) \neq 0$ ; il résulte des propriétés de la borne inférieure $^{(56)}$ d'un ensemble de réels que : 

$$
\left(\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists y _ {\varepsilon} \in A \quad d (y _ {\varepsilon}, x) <   \delta (x, A) + \varepsilon\right) \quad \text { et } \quad \left(\forall y \in A \quad d (x, y) \geqslant \delta (x, A)\right).
$$

Puisque pour tout $y \in A$ on a $d(x, y) \geqslant \delta(x, A)$ , la boule ouverte de centre x et de rayon $\frac{1}{2}\delta(x, A)$ ne contient aucun élément de A. Cela signifie, voir la définition 7.9, que $x \notin \overline{A}$ . 

Remarque La proposition 7.12 permet d'établir que dans un espace métrique $(E,d)$ , les singletons $\{x_0\}$ avec $x_0 \in E$ sont des ensembles fermés. En effet, on a 

$$
\overline {{\{x _ {0} \}}} = \left\{x \in E; d (\{x _ {0} \}, x) = 0 \right\} = \left\{x \in E; d (x _ {0}, x) = 0 \right\} = \{x _ {0} \},
$$

car $d$ étant une distance $d(x_{0},x)=0\Leftrightarrow x=x_{0}$ . Par ailleurs, un sous-ensemble fini de $E$ pouvant s'écrire comme la réunion finie des singletons formés par les éléments qui le composent, c'est un ensemble fermé dans $E$ , voir la proposition 7.9. 

DÉFINITION 7.15 (Distance entre deux ensembles)
Soient $(E,d)$ un espace métrique et A et B deux sous-ensembles non vides de E. On appelle distance de l'ensemble A à l'ensemble B et on note $\delta(A,B)$ la borne inférieure de l'ensemble $\{d(x,y);(x,y)\in A\times B\}$ . 

## 7.4 Suites dans un espace métrique

## 7.4.1 Définitions et propriétés

Une suite dans un ensemble $E$ est une application définie sur $^{(58)}$ N et qui est à valeurs dans $E$ : 

$$
\begin{array}{c c c} \mathbb {N} & \longrightarrow & E \\ n & \longmapsto & x _ {n} \end{array}
$$

que l'on note $(x_{n})_{n}$ où $x_{n}$ est appelé le terme général de la suite. 

L'étude des propriétés liées à la convergence d'une suite nécessite de munir l'ensemble $E$ d'une distance $d$ , autrement dit de considérer un espace métrique. 

DÉFINITION 7.16 Soient $(E, d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. On dit que la suite $(x_{n})_{n}$ converge s'il existe un élément $\ell$ dans E tel que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant \eta_ {\varepsilon} \implies d (x _ {n}, \ell) \leqslant \varepsilon).
$$

L'élément $\ell$ de $E$ est appelé limite de la suite $(x_{n})_{n}$ et on dit que la suite $(x_{n})_{n}$ converge vers $\ell$ . 

## Remarques

1. L'assertion quantifiée de la définition 7.16 indique que la suite $(x_{n})_{n}$ converge vers $\ell$ si et seulement si la suite réelle de terme général $d(x_{n},\ell)$ converge vers 0. On déduit donc du théorème d'encadrement $^{(59)}$ pour les suites réelles; le résultat suivant : s'il existe une suite réelle $(\alpha_{n})_{n}$ à termes positifs convergeant vers 0 telle que pour tout $n\in\mathbb{N}$ on ait $0\leqslant d(x_{n},\ell)\leqslant\alpha_{n}$ alors la suite $(x_{n})_{n}$ converge vers $\ell$ . 

2. On dit que la suite $(x_{n})_{n}$ de l'espace métrique $(E,d)$ diverge s'il n'existe pas d'élément $\ell$ dans $E$ , tel que la suite $(x_{n})_{n}$ converge vers $\ell$ , c'est-à-dire si : 

$$
\forall \ell \in E \quad \exists \varepsilon \in \mathbb {R} ^ {+} \quad \forall \eta_ {\varepsilon} \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \leqslant \eta_ {\varepsilon} \text {   et   } d (x _ {n}, \ell) > \varepsilon).
$$

3. La notion de convergence pour les suites numériques $^{(60)}$ réelles (resp. complexes) étudiée dans le Cours de première année correspond à la définition 7.16 lorsque E est l'ensemble des réels muni de la distance subordonnée à la valeur absolue (resp. lorsque E est l'ensemble des complexes muni de la distance subordonnée au module). 

4. La suite $(f_n)_n$ converge vers $f$ dans $\mathcal{C}^0([a,b],\mathbb{R})$ muni de la distance subordonnée à la norme uniforme $N_{\infty}: f \in \mathcal{C}^0([0,1],\mathbb{R}) \mapsto \sup_{x \in [0,1]} |f(x)|$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant \eta_ {\varepsilon} \implies \sup _ {x \in [ a, b ]} | f _ {n} (x) - f (x) | \leqslant \varepsilon).
$$

On retrouve la notion de convergence uniforme d'une suite de fonctions étudiée au chap. 2, voir la définition 2.2 p. 73. C'est la raison pour laquelle la norme $N_{\infty}$ est appelée norme de la convergence uniforme. 

## Exemples

1. Dans $\mathbb{R}$ muni de la distance $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ , la suite de terme général $x_{n}=n$ est une suite qui diverge. En effet, quel que soit le réel $\ell$ , la suite de terme général $d(x_{n},\ell)=|\arctan(n)-\arctan(\ell)|$ converge vers $\frac{\pi}{2}-\arctan(\ell)$ et comme la fonction arc-tangente est à valeurs dans $[- \frac{\pi}{2},\frac{\pi}{2}]$ , on a $\frac{\pi}{2}-\arctan(\ell)\neq0$ . Cela indique qu'il n'existe pas de réel $\ell$ tel que la suite de terme général $d(x_{n},\ell)$ puisse converger vers 0. 

(61) 

2. Munissons l'espace vectoriel $\mathbb{K}[X]$ de la distance $d$ subordonnée à la norme $^{(61)}$ $N:P\in\mathbb{K}[X]\mapsto\sup_{x\in[-1,1]}\left|P(x)\right|$ . La suite $(P_{n})_{n}$ de polynômes de $\mathbb{K}[X]$ de terme général $P_{n}=\frac{1}{n}X^{n}$ converge vers le polynôme nul $0_{\mathbb{K}[X]}$ dans $(\mathbb{K}[X],d)$ 

car pour tout $n\in \mathbb{N}^*$ 

$$
d (P _ {n}, 0 _ {\mathbb {K} [ X ]}) = \sup _ {x \in [ - 1, 1 ]} | P _ {n} (x) | = \frac {1}{n} \quad \text { d'où } \quad \lim _ {n \to 0} d (P _ {n}, 0 _ {\mathbb {K} [ X ]}) = 0
$$

3. La suite de fonctions $(f_n)_n$ de terme général $f_n: x \in [0,1] \mapsto x^n$ converge simplement vers la fonction qui prend la valeur 0 sur $[0,1]$ et la valeur 1 en 1. Dans $\mathcal{C}^0([0,1],\mathbb{R})$ muni de la distance subordonnée à la norme de la convergence uniforme $N_\infty: f \in \mathcal{C}^0([0,1],\mathbb{R}) \mapsto \sup_{x \in [0,1]} |f(x)|$ la suite $(f_n)_n$ diverge. En effet, cette suite de fonctions continues convergeant simplement vers une fonction qui n'est pas continue, d'après le théorème 2.3 p. 86 il ne peut y avoir convergence uniforme. Dans $\mathcal{C}^0([0,1],\mathbb{R})$ muni de la distance $d_1$ subordonnée à la norme de la convergence en moyenne $N_1: f \in \mathcal{C}^0([0,1],\mathbb{R}) \mapsto \int_0^1 |f(x)| \, dx$ la suite $(f_n)_n$ converge vers la fonction nulle car pour tout $n \in \mathbb{N}$ 

$$
d _ {1} (f _ {n}, 0) = \int_ {0} ^ {1} | f _ {n} (x) | \mathrm{d} x = \frac {1}{n + 1} \quad \text { d'où } \quad \lim _ {n \to 0} d _ {1} (f _ {n}, 0) = 0.
$$

PROPOSITION 7.13 Si une suite de l'espace métrique $(E,d)$ converge alors la limite de cette suite est unique. 

Démonstration Raisonnons par l'absurde et supposons que la suite $(x_{n})_{n}$ converge dans $(E,d)$ et admet deux limites $\ell_{1}$ et $\ell_{2}$ distinctes. On a $d(\ell_{1},\ell_{2})\neq0$ et le réel $\varepsilon=\frac{1}{3}d(\ell_{2},\ell_{1})$ est strictement positif. On déduit de la définition 7.16 que 

et 

$$
\begin{array}{l l} \exists \eta_ {1} \in \mathbb {N} & \forall n \in \mathbb {N} \quad (n \geqslant \eta_ {1} \Longrightarrow d (x _ {n}, \ell_ {1}) \leqslant \varepsilon) \\ \exists \eta_ {2} \in \mathbb {N} & \forall n \in \mathbb {N} \quad (n \geqslant \eta_ {2} \Longrightarrow d (x _ {n}, \ell_ {2}) \leqslant \varepsilon). \end{array}
$$

Notons $\eta = \max\{\eta_1, \eta_2\}$ . En utilisant la quatrième propriété de la définition 7.1, on obtient 

$$
d (\ell_ {2}, \ell_ {1}) \leqslant d (\ell_ {2}, x _ {\eta}) + d (x _ {\eta}, \ell_ {1}) \leqslant 2 \varepsilon = \frac {2}{3} d (\ell_ {2}, \ell_ {1})
$$

ce qui est absurde puisque $1 > 2/3$ . On en conclut que si la suite $(x_{n})_{n}$ converge dans $(E,d)$ , sa limite est unique. 

LEMME 7.2 Si $\delta$ est une distance sur $E$ équivalente à une distance $d$ alors toute suite convergeant dans $(E,d)$ converge aussi dans $(E,\delta)$ et admet la même limite. 

Démonstration Pour établir ce résultat, considérons une suite $(x_{n})_{n}$ convergeant dans $(E,d)$ vers $\ell$ . Si la distance $\delta$ est équivalente à la distance $d$ alors il existe $(C_1,C_2)\in (\mathbb{R}_+^*)^2$ tel que pour tout $n\in \mathbb{N}$ on ait : 

$$
C _ {1} d (x _ {n}, \ell) \leqslant \delta (x _ {n}, \ell) \leqslant C _ {2} d (x _ {n}, \ell).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/b34a6fdca783a638beb8bfe931353428dac7e9f543a0a4a1bf6efe2d7b0ebb4e.jpg)



Fig. 10 Représentation graphique des premiers termes de la suite $(f_n)_n$ .


La suite $(x_{n})_{n}$ convergeant dans $(E,d)$ vers $\ell$ on a $\lim_{n\to +\infty}d(x_n,\ell) = 0$ d'où par le théorème d'encadrement: $\lim_{n\to +\infty}\delta (x_n,\ell) = 0$ . La suite $(x_{n})_{n}$ converge donc vers $\ell$ dans $(E,\delta)$ . 

Si $d$ et $\delta$ sont deux distances sur $E$ qui ne sont pas équivalentes alors une suite $(x_{n})_{n}$ peut être de nature différente dans $(E,d)$ et dans $(E,\delta)$ . L'exemple suivant illustre cette mise en garde. 

Exemple Considérons dans $\mathcal{C}^{0}([0,1],\mathbb{R})$ la suite $(f_{n})_{n}$ de terme général : 

$$
f _ {n}: x \in [ 0, 1 ] \longmapsto \left\{ \begin{array}{l l} 0 & \text {si} x \in [ 0, \frac {1}{n} ] \cup [ \frac {2}{n}, 1 ] \\ 2 \sqrt {n} (n x - 1) & \text {si} x \in ] \frac {1}{n}, \frac {3}{2 n} [ \\ - 2 \sqrt {n} (n x - 2) & \text {si} x \in ] \frac {3}{2 n}, \frac {2}{n} [ \end{array} \right.
$$

Cette suite de fonction converge simplement vers la fonction nulle, voir la figure 10. Munissons $\mathcal{C}^{0}([0,1],\mathbb{R})$ des distances subordonnées aux 3 normes définies à la proposition 7.6. Pour tout $n\in\mathbb{N}$ avec $n\geqslant2$ , on a 

- $d_{1}(f_{n},0) = \| f_{n}\|_{1} = \frac{1}{2\sqrt{n}}$ ce qui implique que dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),d_1)$ la suite $(f_n)_n$ converge vers la fonction nulle; 

- $d_{2}(f_{n},0) = \| f_{n}\|_{2} = \frac{1}{\sqrt{3}}$ ce qui implique que dans $(\mathcal{C}^{0}([0,1],\mathbb{R}),d_{2})$ la suite $(f_n)_n$ ne converge pas vers la fonction nulle; 

- $d_{\infty}(f_n,0) = \| f_n\|_\infty = \sqrt{n}$ ce qui implique que dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),d_{\infty})$ la suite $(f_n)_n$ ne converge pas non plus vers la fonction nulle. 

## Exercice 7.11

1 - a) Soit $(f_n)_n$ une suite dans $\mathcal{C}^0([a,b],\mathbb{R})$ . Montrer que si la suite $(f_n)_n$ converge uniformément vers $f$ alors elle converge vers $f$ dans $\mathcal{C}^0([a,b],\mathbb{R})$ muni de la distance $d_2$ subordonnée à la norme de la convergence quadratique (62). La réciproque est-elle vraie? 

b) Nous avons établi, voir le théorème 2.1 p. 78, qu'une suite de fonctions convergeant uniformément sur un intervalle $[a, b]$ convergeait simplement sur cet intervalle. Montrer, en trouvant un contre-exemple, que la convergence d'une suite de fonctions dans $(\mathcal{C}^0([a, b], \mathbb{R}), d_2)$ n'implique pas nécessairement la convergence simple de la suite sur $[a, b]$ . 

2 - Montrer que si une suite $(f_n)_n$ converge dans $(\mathcal{C}^0([a,b],\mathbb{R}),d_2)$ alors elle converge aussi dans $(\mathcal{C}^0([a,b],\mathbb{R}),d_1)$ où $d_{1}$ est la distance subordonnée à la norme de la convergence en moyenne $^{(62)}$ . La réciproque est-elle vraie? 

## Remarques

1. Par le même procédé que celui qui nous a permis d'introduire la notion de série numérique à partir de celle de suite numérique, on peut définir des séries dans un espace métrique. 

2. Soient $(E_1, d_1), \ldots, (E_p, d_p)$ des espaces métriques et $(E, d)$ l'espace produit, voir p. 356. La suite $(\mathbf{x}_n)_n$ de terme général $\mathbf{x}_n = (x_n^{(1)}, \ldots, x_n^{(p)})$ converge vers $\ell = (\ell^{(1)}, \ldots, \ell^{(p)})$ dans $(E, d)$ si et seulement si pour tout $k \in \{1, \ldots, p\}$ la suite $(x_n^{(k)})_n$ converge dans $(E_k, d_k)$ vers $\ell_k$ . 

Nous allons voir dans ce qui suit qu'un certain nombre de notions vues dans la cadre des suites numériques $^{(63)}$ se généralisent aux suites dans un espace métrique $(E,d)$ . On sera vigilant au fait que certaines des propriétés des suites numériques ne se généralisent pas aux suites dans un espace métrique. C'est en particulier le cas de la notion de suite monotone qui ne peut être définie que si E peut être muni d'une relation d'ordre total $^{(64)}$ . 

DÉFINITION 7.17 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. La suite $(x_{n})_{n}$ est dite bornée dans $(E,d)$ si 

$$
\exists e \in E \quad \exists K \in \mathbb {R} _ {+} ^ {*} \quad \forall n \in \mathbb {N} \quad d (x _ {n}, e) \leqslant K.
$$

## Remarques

1. Il résulte de la définition 7.17, qu'une suite $(x_{n})_{n}$ d'éléments de $E$ n'est pas bornée dans $(E,d)$ si 

$$
\forall e \in E \quad \forall K \in \mathbb {R} _ {+} ^ {*} \quad \exists n \in \mathbb {N} \quad d (x _ {n}, e) > K.\tag{1}
$$

2. Dire qu'une suite $(x_{n})_{n}$ d'éléments de l'espace métrique $(E,d)$ est bornée revient à dire que l'ensemble $U=\{x_{n}; n\in N\}$ des valeurs prises par la suite est un ensemble borné dans E, voir la définition 7.11. 

## Exemples

1. Dans $\mathbb{R}$ muni de la distance usuelle, la suite $(x_{n})_{n}$ de terme général $x_{n} = n$ n'est pas bornée car pour tout $e \in \mathbb{R}$ et pour tout $K \in \mathbb{R}_{+}^{*}$ le terme d'indice $n = \operatorname{E}(e + K) + 1$ est tel que $|x_{n} - e| > K$ . Dans $\mathbb{R}$ muni de la distance $d: (x, y) \in \mathbb{R}^{2} \mapsto \frac{|x - y|}{1 + |x - y|}$ , voir l'exercice 7.2 p. 347, cette suite $(x_{n})_{n}$ est bornée car pour tout $n \in \mathbb{N}$ , on a $d(x_{n}, 0) = \frac{n}{1 + n} \leqslant 1$ . 

2. Considérons l'espace vectoriel $\mathbb{K}[X]$ muni de la distance $d$ subordonnée à la norme $P\in\mathbb{K}[X]\mapsto\sup_{x\in[-1,1]}\left|P(x)\right|$ , voir p. 389. La suite $(P_{n})_{n}$ de terme général $P_{n}=\frac{1}{n}X^{n}$ est bornée dans $(\mathbb{K}[X],d)$ car pour tout $n\in\mathbb{N}^{*}$ 

$$
d (P _ {n}, 0 _ {\mathbb {K} [ X ]}) = \sup _ {x \in [ - 1, 1 ]} | P _ {n} (x) | = \frac {1}{n} \leqslant 1.
$$

Munissons à présent l'espace vectoriel $\mathbb{K}[X]$ de la distance $\delta$ subordonnée à la norme $^{(65)}$ $N: P \in \mathbb{K}[X] \mapsto \sum_{k=0}^{+\infty} |P^{(k)}(0)|$ et considérons à nouveau la suite $(P_n)_n$ de terme général $P_n = \frac{1}{n} X^n$ . Cette suite n'est pas bornée dans $(\mathbb{K}[X], \delta)$ . En effet, soit $P = \sum_{k=0}^{m} a_k X^k$ un polynôme de $\mathbb{K}[X]$ et $K \in \mathbb{R}_+^*$ ; pour $n > m$ et $n > 2$ , on a 

$$
\begin{array}{l} \delta (P _ {n}, P) = \sum_ {k = 0} ^ {n} | P ^ {(k)} (0) - P _ {n} ^ {(k)} (0) | = | P ^ {(m)} (0) | + | P _ {n} ^ {(n)} (0) | \\ \qquad = m!   | a _ {m} | + (n - 1)! > (n - 1)! > n. \end{array}
$$

On en déduit qu'en choisissant $n = 1 + \max(2, m, \mathrm{E}(K))$ , on a $\delta(P_n, P) > K$ ce qui prouve l'assertion (1). 

Remarque Il résulte des définitions que si la suite $(x_{n})_{n}$ est bornée dans $(E,d)$ et que $\delta$ est une distance équivalente à d, alors la suite $(x_{n})_{n}$ est bornée dans $(E, \delta)$ . Par contraposition, on dispose d'un moyen d'établir que deux distances ne sont pas équivalentes : il suffit de trouver une suite $(x_n)_n$ qui soit bornée pour l'une des distances et pas pour l'autre. Ainsi, les exemples précédents indiquent que sur $\mathbb{R}$ la distance $d : (x, y) \in \mathbb{R}^2 \mapsto \frac{|x - y|}{1 + |x - y|}$ n'est pas équivalente à la distance usuelle et que sur $\mathbb{K}[X]$ les deux normes 

$$
P \in \mathbb {K} [ X ] \longmapsto \sup _ {x \in [ - 1, 1 ]} | P (x) | \quad \text { et } \quad P \in \mathbb {K} [ X ] \longmapsto \sum_ {k = 0} ^ {+ \infty} | P ^ {(k)} (0) |
$$

ne sont pas non plus équivalentes. 

PROPOSITION 7.14 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de $E$ . Si la suite $(x_{n})_{n}$ converge alors la suite $(x_{n})_{n}$ est bornée. 

Démonstration Notons $\ell$ la limite dans $(E,d)$ de la suite $(x_{n})_{n}$ ; d'après la définition 7.16, on a : 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies d (x _ {n}, \ell) \leqslant 1).
$$

Posons $K = \max(d(x_1, \ell), \ldots, d(x_N, \ell), 1)$ ; pour tout $n \in \mathbb{N}$ , on a $d(x_n, \ell) \leqslant K$ ce qui d'après la définition 7.17 permet d'affirmer que la suite $(x_n)_n$ est bornée. 

Remarque Par contraposition, la proposition 7.14 indique que si une suite n'est pas bornée dans l'espace métrique $(E,d)$ alors elle ne converge pas dans $(E,d)$ . Ainsi, on déduit des exemples de la p. 393 que la suite $(P_n)_n$ de terme général $P_n = \frac{1}{n} X^n$ ne converge pas dans l'espace vectoriel $\mathbb{K}[X]$ muni de la distance $\delta$ subordonnée à la norme $N: P \in \mathbb{K}[X] \mapsto \sum_{k=0}^{+\infty} |P^{(k)}(0)|$ . En effet, on a établi que cette suite n'était pas bornée. 

DÉFINITION 7.18 (Valeur d'adhérence)
Soient $(E, d)$ un espace métrique et $(x_n)_n$ une suite d'éléments de E. On dit que l'élément a de E est une valeur d'adhérence de la suite $(x_n)_n$ si $\forall r \in \mathbb{R}_+^* \quad \forall N \in \mathbb{N} \quad \exists n \in \mathbb{N} \quad (n \geqslant N \text{ et } x_n \in B(a, r))$ . 

## Remarques

1. On peut montrer que l'ensemble des valeurs d'adhérence d'une suite est toujours un ensemble fermé. 

2. D'après la définition 7.18, $a$ est une valeur d'adhérence de la suite $(x_{n})_{n}$ dans $(E,d)$ si pour toute boule ouverte $B(a,r)$ centrée en $a$ et pour tout élément $x_{N}$ de la suite $(x_{n})_{n}$ , on peut trouver un élément de la suite $(x_{n})_{n}$ de rang supérieur à $N$ qui appartienne à la boule ouverte $B(a,r)$ , voir la figure 11. 

Exemple Dans $\mathbb{R}^2$ muni de la distance euclidienne, la suite $(x_{n})_{n}$ de terme général 

$$
x _ {n} = \left((- 1) ^ {n} \cos (\pi n ^ {- \frac {1}{2}}), (- 1) ^ {n} n ^ {- \frac {1}{2}} \sin (\pi n ^ {\frac {1}{2}})\right)
$$

possède deux valeurs d'adhérence qui sont $(-1,0)$ et $(1,0)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/77baecd393a74526a3a6ddb227a1f58a71b08688d45800ed98357ee2dfbbc556.jpg)



Fig. 11 La suite $(x_{n})_{n}$ possède deux valeurs d'adhérence.


Montrons que $a = (1,0)$ est valeur d'adhérence de la suite. Pour tout $k \in \mathbb{N}^*$ , on a 

$$
d _ {2} (x _ {2 k}, a) ^ {2} = \left(\cos (\pi / \sqrt {2 k}) - 1\right) ^ {2} + \frac {\sin^ {2} (\pi \sqrt {2 k})}{2 k}.
$$

Puisque $\lim_{k\to +\infty}d_2(x_{2k},a) = 0$ , pour tout $r > 0$ on a (66) 

$$
\exists K \in \mathbb {N} \quad \forall k \in \mathbb {N} \quad (k \geqslant K \quad \Longrightarrow \quad d _ {2} (x _ {2 k}, a) \leqslant \frac {1}{2} r).
$$

On en déduit que pour tout $N \in \mathbb{N}$ , l'entier $n = \max(2K, N)$ vérifie $n \geqslant N$ et $d_2(x_n, a) \leqslant \frac{1}{2} r < r$ , autrement dit $x_n \in B(a, r)$ . On déduit de la définition 7.18 que $a = (1, 0)$ est valeur d'adhérence de la suite $(x_n)_n$ . On procède de manière similaire pour montrer que $(-1, 0)$ est aussi valeur d'adhérence de la suite $(x_n)_n$ . 

Nous allons voir dans ce qui suit que la notion de valeur d'adhérence d'une suite est très liée à la notion de sous-suite et à la notion de limite. 

## 7.4.2 Suites extraites

DÉFINITION 7.19 Soient $E$ un ensemble et $(x_{n})_{n}$ une suite d'éléments de $E$ . On dit que la suite $(y_{n})_{n}$ est une suite extraite ou une sous-suite de la suite $(x_{n})_{n}$ s'il existe une application $h$ de $\mathbb{N}$ dans $\mathbb{N}$ , strictement croissante, telle que pour tout $n \in \mathbb{N}$ on ait $y_{n} = x_{h(n)}$ . 

## Remarques

1. L'application $h$ de la définition 7.19 est appelée extractrice. On vérifie par récurrence que si $h$ est une extractrice alors pour tout $n \in \mathbb{N}$ on a $h(n) \geqslant n$ . 

2. Toute sous-suite d'une sous-suite de la suite $(x_{n})_{n}$ est une sous-suite de la suite $(x_{n})_{n}$ car la composée de deux applications strictement croissantes est une application strictement croissante (et par conséquent la composée de deux extractrices est une extractrice). 

PROPOSITION 7.15 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de $E$ . Si la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ alors toute sous-suite de la suite $(x_{n})_{n}$ converge également vers $\ell$ . 

Démonstration Supposons que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ ; d'après la définition 7.16, pour tout réel $\varepsilon$ strictement positif fixé : 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow d (x _ {n}, \ell) \leqslant \varepsilon).
$$

Considérons une extractrice $h$ et montrons que la suite $(x_{h(n)})_{n\in \mathbb{N}}$ converge vers $\ell$ . Comme $h$ est une extractrice, $h$ est strictement croissante et $h(N)\geqslant N$ . Donc, si $n\geqslant N$ on a $h(n)\geqslant h(N)\geqslant N$ et par conséquent $d(x_{h(n)},\ell)\leqslant \varepsilon$ . Ainsi, pour tout réel strictement positif $\varepsilon$ , il existe un entier $N$ tel que si $n\geqslant N$ alors $d(x_{h(n)},\ell)\leqslant \varepsilon$ . D'après la définition 7.16, la suite $(x_{h(n)})_{n\in \mathbb{N}}$ converge vers $\ell$ dans $(E,d)$ . 

PROPOSITION 7.16 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. Une condition nécessaire et suffisante pour que la suite $(x_{n})_{n}$ converge dans $(E,d)$ est que la sous-suite des termes d'indice pair et la sous-suite des termes d'indice impair convergent dans $(E,d)$ et aient même limite. Dans ce cas, cette limite commune est la limite de la suite $(x_{n})_{n}$ . 

Démonstration $\triangleright$ D'après la proposition 7.15 si la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ , la sous-suite des termes d'indice pairs et la sous-suite des termes d'indice impairs convergent vers $\ell$ . 

$\triangleright$ Réciproquement, supposons que la sous-suite des termes d'indice pairs et la sous-suite des termes d'indice impairs convergent toutes les deux vers $\ell$ dans $(E,d)$ . Pour tout réel $\varepsilon$ strictement positif on a 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {1} \Longrightarrow d (x _ {2 n}, \ell) \leqslant \varepsilon),
$$

$$
\exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \Longrightarrow d (x _ {2 n + 1}, \ell) \leqslant \varepsilon).
$$

Soient $N = \max(2N_1, 2N_2 + 1)$ et $p \in \mathbb{N}$ tel que $p \geqslant N$ . 

1. Si $p$ est pair, il existe un entier $k$ tel que $p = 2k$ et $k \geqslant N_1$ . 

2. Si $p$ est impair, il existe un entier $k$ tel que $p = 2k + 1$ et $k \geqslant N_2$ . 

Dans les deux cas, on a $d(x_{p},\ell)\leqslant\varepsilon$ . Ainsi, pour tout réel $\varepsilon$ strictement positif, il existe un entier $N$ tel que $d(x_{p},\ell)\leqslant\varepsilon$ pour tout entier $p$ supérieur à $N$ . D'après la définition 7.16, la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ . 

THÉORÈME 7.3 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. L'élément a de E est valeur d'adhérence de la suite $(x_{n})_{n}$ si et seulement si il est limite d'une suite extraite de la suite $(x_{n})_{n}$ . 

Démonstration $\triangleright$ Supposons que $a$ soit limite de la suite $(x_{h(n)})_n$ extraite de la suite $(x_n)_n$ . Pour montrer que $a$ est valeur d'adhérence de la suite $(x_n)_n$ dans $(E,d)$ , il faut montrer que : 

$$
\forall r \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \geqslant N \text {   et   } x _ {h (n)} \in B (a, r)).
$$

Soient $r \in \mathbb{R}_{+}^{*}$ et $N \in \mathbb{N}$ fixés; montrons que l'on peut trouver un entier naturel $n$ tel que $n \geqslant N$ et $x_{h(n)} \in B(a, r)$ . Comme $a = \lim_{n \to +\infty} x_{h(n)}$ , d'après la définition 7.16 considérée avec $\varepsilon = \frac{1}{2} r$ , 

$$
\exists N _ {0} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \big (n \geqslant N _ {0} \implies d (x _ {h (n)}, a) \leqslant \frac {1}{2} r \big),
$$

ce qui signifie qu'à partir du rang $N_{0}$ tous les termes de la suite sont dans la boule fermée $\overline{B}(a,\frac{1}{2}r)$ et donc dans $B(a,r)$ . Considérons les entiers $n_{0}=\max(N,N_{0})$ et $n_{1}=h(n_{0})$ ; on a $n_{1}\geqslant n_{0}$ (car $h$ est une extractrice) donc, d'une part $n_{1}\geqslant N$ , et d'autre part $n_{1}\geqslant N_{0}$ , ce qui implique que $x_{n_{1}}$ appartient à $B(a,r)$ . L'entier $n_{1}$ vérifie donc les conditions requises. On en conclut que l'élément $a$ est bien valeur d'adhérence de la suite $(x_{n})_{n}$ dans $(E,d)$ . 

$\triangleright$ Réciproquement, supposons que $a$ est valeur d'adhérence de la suite $(x_{n})_{n}$ et construisons une suite extraite de la suite $(x_{n})_{n}$ dont il est la limite. Construire une suite extraite de la suite $(x_{n})_{n}$ qui converge vers $a$ revient à trouver une extractrice $h$ (c'est-à-dire une application strictement croissante de $\mathbb{N}$ dans $\mathbb{N}$ ) telle que la suite $(x_{h(n)})_{n}$ obtenue converge vers $a$ . On construit cette extractrice par récurrence. On pose $h(0) = 0$ . Supposons connue la valeur de $h(n - 1)$ pour $n \in \mathbb{N}^{*}$ ; comme $a$ est valeur d'adhérence de la suite $(x_{n})_{n}$ , d'après la définition 7.18 considérée avec $r = \frac{1}{n}$ et $N = h(n - 1) + 1$ 

$$
\exists m \in \mathbb {N} \quad (m \geqslant h (n - 1) + 1 \text {   et   } x _ {m} \in B (a, \frac {1}{n})).
$$

En posant $h(n) = m$ , on a d'une part $h(n) > h(n - 1)$ et d'autre part $0 \leqslant d(x_{h(n)}, a) < 1/n$ . La première relation assure que $h$ est bien une application strictement croissante de $\mathbb{N}$ dans $\mathbb{N}$ et par la théorème d'encadrement, la seconde relation indique que la suite $(x_{h(n)})_n$ extraite de la suite $(x_n)_n$ converge vers $a$ . 

On a le résultat suivant qui est une simple conséquence du théorème 7.3 et de la proposition 7.15. 

PROPOSITION 7.17 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de $E$ . Si la suite $(x_{n})_{n}$ possède plus d'une valeur d'adhérence dans $(E,d)$ alors elle diverge dans $(E,d)$ . 

Par contraposition, la proposition 7.17 fournit le résultat suivant : si une suite converge alors elle possède une unique valeur d'adhérence ; de plus cette valeur d'adhérence est sa limite car d'après la proposition 7.15, toutes les sous-suites convergent vers la limite. On sera toutefois attentif au fait que la réciproque est fausse. Par exemple la suite réelle de terme général $x_{n} = (1 - (-1)^{n})\mathrm{e}^{n}$ admet 0 pour seule valeur d'adhérence et pourtant elle diverge. 

## 7.4.3 Suites de Cauchy

DÉFINITION 7.20 (Suite de Cauchy)
Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. On dit que la suite $(x_{n})_{n}$ est une suite de Cauchy dans $(E,d)$ si : $\forall \varepsilon \in \mathbb{R}_{+}^{*} \quad \exists N_{\varepsilon} \in \mathbb{N} \quad \forall (m,n) \in \mathbb{N}^{2} \quad (n \geqslant m \geqslant N_{\varepsilon} \implies d(x_{n},x_{m}) \leqslant \varepsilon).$ (2) 

## Remarques

1. On peut également exprimer que la suite $(x_{n})_{n}$ est une suite de Cauchy dans $(E,d)$ de la manière suivante : 

$$
\forall \varepsilon \in \mathbb {R} ^ {+} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (n, p) \in \mathbb {N} ^ {2} \quad (n \geqslant N _ {\varepsilon} \implies d (x _ {n + p}, x _ {n}) \leqslant \varepsilon).
$$

2. Pour $\mathbb{K}$ muni de la distance usuelle, la définition 7.20 coïncide avec celle de suite numérique de Cauchy donnée dans le Cours de première année p. 191. Par ailleurs, pour $\mathcal{C}^0([a,b],\mathbb{R})$ muni de la distance subordonnée à la norme $N_{\infty}:f\in \mathcal{C}^{0}([a,b],\mathbb{R})\mapsto \sup_{x\in [a,b]}|f(x)|$ la définition 7.20 coïncide avec celle d'une suite d'applications uniformément de Cauchy donnée au chap. 2, voir p. 82. 

3. En prenant la négation $^{(67)}$ de l'assertion (2), on obtient qu'une suite $(x_{n})_{n}$ n'est pas une suite de Cauchy dans $(E,d)$ si : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \text {et} d (x _ {n}, x _ {m}) > \varepsilon).
$$

4. Toute suite extraite d'une suite de Cauchy est elle-même une suite de Cauchy. Cela résulte du fait que si $h$ est une extractrice alors $h(n) \geqslant n$ pour tout $n \in \mathbb{N}$ . 

## Exemples

1. Dans $\mathbb{R}$ muni de la distance $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ , la suite $(u_{n})_{n}$ de terme général $u_{n}=n$ est une suite de Cauchy. En effet, la relation $^{(68)}$ $\arctan(x)+\arctan(1/x)=\pi/2$ valable pour tout réel $x>0$ implique que pour tout $(m,n)\in\mathbb{N}^{2}$ on a : 

$$
d (u _ {n}, u _ {m}) = | \arctan (n) - \arctan (m) | = | \arctan (1 / n) - \arctan (1 / m) |.
$$

Dans le cas où $n = m$ on a $d(u_n, u_m) = 0$ . Supposons que l'on ait $n > m$ ; le théorème des accroissements finis appliqué à la fonction arc-tangente sur l'intervalle $[\frac{1}{n}, \frac{1}{m}]$ établit l'existence d'un réel $c \in]_{n}$ , $\frac{1}{m}$ [tel que : 

$$
d (u _ {n}, u _ {m}) = \frac {1}{1 + c ^ {2}} \left(\frac {1}{m} - \frac {1}{n}\right).
$$

Puisque $1 + c^2 > 1$ et $0 < 1/n < 1/m$ , on a $0 \leqslant d(u_n, u_m) \leqslant 1/m$ . Ainsi,. pour tout $\varepsilon \in \mathbb{R}_+^*$ , en considérant l'entier $N = \mathrm{E}(\varepsilon^{-1}) + 1$ , on obtient pour tout $(m, n) \in \mathbb{N}^2$ avec $n \geqslant m \geqslant N_\varepsilon$ la relation $d(u_n, u_m) \leqslant \varepsilon$ . L'assertion (2) est démontrée et la suite $(u_n)_n$ est une suite de Cauchy. 

2. La suite de terme général $u_{n} = n$ n'est pas une suite de Cauchy dans $\mathbb{R}$ muni de la distance usuelle car si $\varepsilon = \frac{1}{2}$ alors pour tout $N \in \mathbb{N}$ les entiers $n = N + 1$ et $m = N$ vérifient $n \geqslant m \geqslant N$ et $d(x_{n}, x_{m}) = |n - m| = 1 > \varepsilon$ . 

3. Considérons la suite $(f_n)_n$ de $\mathcal{C}^0 ([0,1])$ définie pour $n\geqslant 3$ par 

$$
f _ {n}: x \in [ 0, 1 ] \mapsto \left\{ \begin{array}{l l} 1 & \text {si} x \in [ 0, \frac {1}{2} ] \\ n \left(\frac {1}{2} - \frac {1}{n} - x\right) & \text {si} x \in ] \frac {1}{2}, \frac {1}{2} + \frac {1}{n} [ \\ 0 & \text {si} x \in [ \frac {1}{2} + \frac {1}{n}, 1 ] \end{array} \right.
$$

et montrons qu'il s'agit d'une suite de Cauchy dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),d_1)$ où $d_{1}$ est la distance subordonnée à la norme $N_{1}$ de la convergence en moyenne: $f\in \mathcal{C}^0 ([0,1],\mathbb{R})\mapsto \int_0^1 |f(x)|  \mathrm{d}x$ . Soient $\varepsilon$ un réel strictement positif fixé et $m,n$ deux entiers tels que $n\geqslant m$ . On a 

$$
\begin{array}{r c l} d _ {1} (f _ {n}, f _ {m}) & = & m \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{m}} \left(x - \frac {1}{2} + \frac {1}{m}\right) \mathrm{d} x - n \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} \left(x - \frac {1}{2} + \frac {1}{n}\right) \mathrm{d} x \\ & = & \frac {1}{2 m} - \frac {1}{2 n} \leqslant \frac {1}{2 m}. \end{array}
$$

On en déduit que $d_1(f_n, f_m) \leqslant \varepsilon$ pour tout $(m, n) \in \mathbb{N}^2$ avec $n \geqslant m \geqslant N$ où $N = \operatorname{E}\left(\frac{1}{2\varepsilon}\right) + 1$ . 

Soit $(x_{n})_{n}$ une suite d'éléments de $E$ qui est de Cauchy dans $(E,d_{1})$ ; si $d_{2}$ est une distance équivalente à $d_{1}$ sur $E$ alors la suite $(x_{n})_{n}$ est aussi une suite de 

Cauchy dans $(E, d_{2})$ . La vérification de cette propriété, qui découle de manière simple des définitions 7.20 et 7.2, est laissée en exercice. 

Si $d_{1}$ et $d_{2}$ sont deux distances équivalentes sur $E$ , les espaces métriques $(E,d_{1})$ et $(E,d_{2})$ ont les mêmes suites de Cauchy. Mais si les distances ne sont pas équivalentes, les suites de Cauchy ne sont pas nécessairement les mêmes pour les deux distances. On a vu dans les exemples précédents que dans $\mathbb{R}$ muni de la distance $(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ , la suite de terme général $n$ est une suite de Cauchy, mais elle n'est pas de Cauchy avec la distance usuelle. 

THÉORÈME 7.4 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite d'éléments de E. Si la suite $(x_{n})_{n}$ converge dans $(E,d)$ alors c'est une suite de Cauchy dans $(E,d)$ . 

Démonstration Supposons que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ et montrons qu'elle est de Cauchy en établissant l'assertion (2). Soit $\varepsilon$ un réel strictement positif; montrons que l'on peut trouver un entier naturel $N$ tel que pour tout $(m,n)\in\mathbb{N}^{2}$ avec $m\geqslant n\geqslant N$ on ait $d(x_{n},x_{m})\leqslant\varepsilon$ . Puisque la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ , il résulte de la définition 7.16 que 

$$
\exists N _ {\varepsilon} \in \mathbb {N} \quad \forall k \in \mathbb {N} \quad (k \geqslant N _ {\varepsilon} \implies d (x _ {k}, \ell) \leqslant \frac {1}{2} \varepsilon).
$$

Pour tout $(m,n)\in\mathbb{N}^{2}$ , la première inégalité triangulaire indique que : 

$$
d (x _ {n}, x _ {m}) \leqslant d (x _ {n}, \ell) + d (\ell , x _ {m}).
$$

On en déduit que si $m \geqslant n \geqslant N_{\varepsilon}$ alors, 

$$
d (x _ {n}, x _ {m}) \leqslant \frac {1}{2} \varepsilon + \frac {1}{2} \varepsilon = \varepsilon .
$$

La suite $(x_{n})_{n}$ est donc bien une suite de Cauchy. 

Exercice 7.12 Soient $(E,d)$ un espace métrique et $(x_{n})_{n}$ une suite de Cauchy dans $(E,d)$ . Soit $(y_{n})_{n}$ une suite d'éléments de $E$ telle que $y_{0} = x_{0}$ et telle que pour tout $n\in \mathbb{N}^{*}$ on ait $d(x_{n},y_{n})\leqslant 1 / n$ . 

1 - Montrer que la suite $(y_{n})_{n}$ est une suite de Cauchy dans $(E,d)$ . 

2 - Montrer que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ si et seulement si la suite $(y_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ . 

Le théorème 7.4 n'admet pas de réciproque : dans un espace métrique, il existe des suites de Cauchy qui ne convergent pas. Par exemple, on a vu que dans $\mathbb{R}$ muni de la distance $d:(x,y)\in\mathbb{R}^{2}\mapsto|\arctan(x)-\arctan(y)|$ , la suite de terme général $u_{n}=n$ est une suite de Cauchy et que cette suite diverge, voir p. 389. 

Cette mise en garde motive la définition suivante. 

<table><tr><td>DÉFINITION 7.21 (Espace métrique complet)</td></tr><tr><td>Un espace métrique (E,d) est qualifié d&#x27;espace métrique complet si toute suite de Cauchy dans (E,d) est une suite convergente dans (E,d).</td></tr></table>

## Exemples

1. Dans $\mathbb{R}$ et dans $\mathbb{C}$ munis de leur distance usuelle $d:(x,y)\in\mathbb{R}^{2}\mapsto|x-y|$ , toute suite de Cauchy converge $^{(69)}$ . Il s'agit donc d'espaces métriques complets. 

2. L'ensemble $\mathbb{R}$ muni de la distance $^{(70)}$ $\delta : (x, y) \in \mathbb{R}^2 \mapsto \frac{|x - y|}{1 + |x - y|}$ est complet. Pour établir ce résultat, nous allons utiliser un moyen détourné et commencer par montrer que toute suite de Cauchy dans $(\mathbb{R}, \delta)$ est aussi une suite de Cauchy dans $(\mathbb{R}, d)$ où $d$ désigne la distance usuelle. Considérons une suite $(x_n)_n$ de Cauchy dans $(\mathbb{R}, \delta)$ ; d'après la définition 7.20 on a $^{(71)}$ : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists N _ {\varepsilon} \in \mathbb {N} \forall (m, n) \in \mathbb {N} ^ {2} \quad \left(n \geqslant m \geqslant N _ {\varepsilon} \implies \frac {| x _ {n} - x _ {m} |}{1 + | x _ {n} - x _ {m} |} \leqslant \frac {\varepsilon}{1 + \varepsilon}\right).
$$

Comme 

$$
\begin{array}{r l} \frac {| x _ {n} - x _ {m} |}{1 + | x _ {n} - x _ {m} |} \leqslant \frac {\varepsilon}{1 + \varepsilon} & \iff | x _ {n} - x _ {m} | (1 + \varepsilon) \leqslant \varepsilon (1 + | x _ {n} \cdot - x _ {m} |) \\ & \iff | x _ {n} - x _ {m} | \leqslant \varepsilon , \end{array}
$$

on en déduit que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N _ {\varepsilon} \implies | x _ {n} - x _ {m} | \leqslant \varepsilon),
$$

ce qui indique que la suite $(x_{n})_{n}$ est de Cauchy pour la distance usuelle. Comme $\mathbb{R}$ muni de la distance usuelle est complet, la suite $(x_{n})_{n}$ converge dans $(\mathbb{R},d)$ vers un réel $\ell$ . Montrons à présent que la suite $(x_{n})_{n}$ converge également vers $\ell$ dans $(\mathbb{R},\delta)$ ; pour tout $n\in\mathbb{N}$ , on a 

$$
\delta (x _ {n}, \ell) = \frac {| x _ {n} - \ell |}{1 + | x _ {n} - \ell |} = \frac {d (x _ {n} , \ell)}{1 + d (x _ {n} , \ell)}.
$$

Puisque $\lim_{n\to +\infty}d(x_n,\ell) = 0$ , lorsque $n$ tend vers $+\infty$ , le numérateur dans l'expression précédente tend vers 0 et le dénominateur vers 1. On en déduit que $\lim_{n\to +\infty}\delta (x_n,\ell) = 0$ , ce qui signifie que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(\mathbb{R},\delta)$ . 

3. L'ensemble Q muni de la distance usuelle n'est pas complet $^{(72)}$ . Cela prouve qu'un sous-espace métrique d'un espace métrique complet n'est pas nécessairement complet. 

4. L'intervalle ]0,1[ muni de la distance usuelle sur R n'est pas complet; on vérifiera par exemple que la suite de terme général $x_{n} = \frac{1}{n+2}$ est une suite de Cauchy dans ]0,1[ mais qu'elle n'a pas de limite dans ]0,1[. Par contre [0,1] muni de la distance usuelle sur R est complet $^{(73)}$ . 

5. L'espace vectoriel $S(\mathbb{R})$ des suites réelles muni de la distance $^{(74)}$ $d$ définie pour $(x,y) = ((x_n)_n,(y_n)_n)\in S(\mathbb{R})^2$ par $d(x,y) = \sum_{n=0}^{+\infty}\frac{1}{2^n}\frac{|x_n - y_n|}{1 + |x_n - y_n|}$ est complet. Pour le montrer, considérons une suite $(X_n)_n$ de Cauchy dans $S(\mathbb{R})$ : c'est une suite dont les termes sont des suites réelles... ; le terme général de la suite $(X_n)_n$ est noté $X_n = (x_{n,k})_k$ . La suite $(X_n)_n$ étant supposée de Cauchy, on a : 

$$
\begin{array}{l l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \\ & \Big (n \geqslant m \geqslant N _ {\varepsilon} \implies \sum_ {k = 0} ^ {+ \infty} \frac {1}{2 ^ {k}}   \frac {| x _ {n , k} - x _ {m , k} |}{1 + | x _ {n , k} - x _ {m , k} |} \leqslant \varepsilon \Big). \end{array}\tag{3}
$$

La série étant à termes positifs, on en déduit que pour tout $k \in N$ : 

$$
\begin{array}{l l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \\ & \Big (n \geqslant m \geqslant N _ {\varepsilon} \implies \frac {1}{2 ^ {k}}   \frac {| x _ {n , k} - x _ {m , k} |}{1 + | x _ {n , k} - x _ {m , k} |} \leqslant \varepsilon \Big). \end{array}
$$

Cette assertion indique que pour tout $k$ fixé la suite $(x_{n,k})_n$ est une suite de Cauchy dans $\mathbb{R}$ muni de la distance $^{(75)}$ $\delta : (x,y) \in \mathbb{R}^2 \mapsto \frac{|x - y|}{1 + |x - y|}$ . Or comme $\mathbb{R}$ muni de la distance $\delta$ est complet (voir l'exemple précédent), pour tout $k$ fixé la suite $(x_{n,k})_n$ converge dans $(\mathbb{R}, \delta)$ vers un réel que nous notons $\ell_k$ . En considérant la limite quand $n$ tend vers $+\infty$ dans l'assertion (3), on obtient: 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad \left(m \geqslant N _ {\varepsilon} \right. \Longrightarrow \sum_ {k = 0} ^ {+ \infty} \frac {1}{2 ^ {k}} \frac {| \ell_ {k} - x _ {m , k} |}{1 + | \ell_ {k} - x _ {m , k} |} \leqslant \varepsilon),
$$

autrement dit que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad (m \geqslant N _ {\varepsilon} \implies d ((X _ {n}) _ {n}, (\ell_ {n}) _ {n}) \leqslant \varepsilon).
$$

Cela indique que la suite $(X_{n})_{n}$ converge vers la suite $(\ell_n)_n$ dans $\mathcal{S}(\mathbb{R})$ muni de la distance $d$ . L'espace vectoriel $\mathcal{S}(\mathbb{R})$ est donc complet pour la distance $d$ . 

Remarque Si $d_{1}$ et $d_{2}$ sont deux distances équivalentes sur $E$ et si l'espace métrique $(E,d_{1})$ est complet alors $(E,d_{2})$ est lui aussi un espace métrique 

BANACH, Stefan (1892, Cracovie - 1945, Lvov). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/98cc1bf3546fcd59980c92256d95d030e01fb076b01c914b0b8512ae8faba286.jpg)


BANACH était un mathématicien polonais qui a posé les bases de l'analyse fonctionnelle. C'est dans sa thèse soutenue en 1922 qu'apparaît pour la première fois la notion d'espace de Banach et que sont démontrés les théorèmes fondamentaux concernant ces espaces. Cette thèse marque la naissance de « l'analyse fonctionnelle ». En 1929, il fonde avec HUGO STEINHAUS la revue mathématique $^{(76)}$ Studia Mathematica, consacrée au développement de l'analyse fonctionnelle. 

complet. Attention ceci est faux si les distances ne sont pas équivalentes (voir les mises en garde précédentes pour des contre-exemples). 

Exercice 7.13 Soit $(E,d)$ un espace métrique. 

1 - Montrer que toute suite de Cauchy dans $(E, d)$ est bornée. 

2 - Montrer qu'une suite de Cauchy dans $(E, d)$ qui possède une sous-suite convergente est une suite convergente. 

DÉFINITION 7.22 On appelle espace de Banach un espace vectoriel normé qui est complet (pour la distance subordonnée à sa norme). 

## Exemples

1. L'espace vectoriel normé $(\mathcal{C}^0([a,b],\mathbb{R}),\|\cdot\|_{\infty})$ est un espace de Banach. Considérons une suite $(f_n)_n$ qui est de Cauchy dans $(\mathcal{C}^0([a,b],\mathbb{R}),\|\cdot\|_{\infty})$ ; elle vérifie: 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2}
$$

$$
\left(n \geqslant m \geqslant N _ {\varepsilon} \implies \sup _ {x \in [ a, b ]} | f _ {n} (x) - f _ {m} (x) | \leqslant \varepsilon\right),\tag{4}
$$

autrement dit : 

$$
\begin{array}{r l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad \forall x \in [ a, b ] \\ & (n \geqslant m \geqslant N _ {\varepsilon} \implies | f _ {n} (x) - f _ {m} (x) | \leqslant \varepsilon). \end{array}\tag{5}
$$

Cela implique, compte tenu de la place du quantificateur ( $\forall x \in [a, b]$ ), que pour tout $x \in [a, b]$ on a : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists N _ {\varepsilon} \in \mathbb {N} \forall (m, n) \in \mathbb {N} ^ {2} (n \geqslant m \geqslant N _ {\varepsilon} \Longrightarrow | f _ {n} (x) - f _ {m} (x) | \leqslant \varepsilon).
$$

Cette assertion se traduit par : pour tout $x \in [a, b]$ , la suite numérique $(f_n(x))_n$ est une suite de Cauchy dans $\mathbb{R}$ muni de la distance usuelle $d$ . Comme $(\mathbb{R}, d)$ est complet, cette suite converge vers un réel que nous notons $f(x)$ . En considérant la limite lorsque $n$ tend vers $+\infty$ dans l'assertion (5), on obtient : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists N _ {\varepsilon} \in \mathbb {N} \forall m \in \mathbb {N} \forall x \in [ a, b ] (m \geqslant N _ {\varepsilon} \Longrightarrow | f (x) - f _ {m} (x) | \leqslant \varepsilon).
$$

Ainsi, la suite $(f_n)_n$ converge uniformément vers $f$ . Comme les applications $f_n$ sont continues sur $[a,b]$ , d'après le théorème 2.3 p. 86, $f$ est continue sur $[a,b]$ . On en conclut que toute suite de Cauchy dans $(\mathcal{C}^0([a,b],\mathbb{R}),\|\cdot\|_\infty)$ converge dans $(\mathcal{C}^0([a,b],\mathbb{R}),\|\cdot\|_\infty)$ . 

2. L'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ muni de la norme $\|\cdot\|_{1}$ de la convergence en moyenne définie par $f\in\mathcal{C}^{0}([a,b],\mathbb{R})\mapsto\int_{0}^{1}|f(t)|\,\mathrm{d}t$ n'est pas un espace de Banach. Nous avons établi p. 399 que la suite $(f_{n})_{n}$ de terme général 

$$
f _ {n}: x \in [ 0, 1 ] \mapsto \left\{ \begin{array}{l l} 1 & \text {si} x \in [ 0, \frac {1}{2} ] \\ n \left(\frac {1}{2} - \frac {1}{n} - x\right) & \text {si} x \in ] \frac {1}{2}, \frac {1}{2} + \frac {1}{n} [ \\ 0 & \text {si} x \in [ \frac {1}{2} + \frac {1}{n}, 1 ] \end{array} \right.
$$

est de Cauchy dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _1)$ . Cette suite converge simplement sur $[0,1]$ vers l'application $f$ définie par $f(x) = 1$ si $x\in [0,\frac{1}{2} ]$ et $f(x) = 0$ si $x\in ]\frac{1}{2},1]$ . L'application $f$ n'est pas continue sur $[0,1]$ ; toutefois, elle est Riemann-intégrable sur $[0,1]$ car elle est continue par morceaux. Dans l'espace vectoriel de $\mathcal{RI}([0,1],\mathbb{R})$ des fonctions Riemann-intégrables sur $[0,1]$ muni de la norme $\| \cdot \| _1$ , on a pour tout $n\in \mathbb{N}$ : 

$$
\| f _ {n} - f \| _ {1} = \int_ {0} ^ {1} | f _ {n} (t) - f (t) | \mathrm{d} t = n \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} \left(t - \frac {1}{2} + \frac {1}{n}\right) \mathrm{d} t = \frac {1}{n}
$$

ce qui implique que $\lim_{n\to +\infty}\| f_n - f\| _1 = 0$ . On en déduit que la suite $(f_n)_n$ converge dans $(\mathcal{RI}([0,1],\mathbb{R}),\| \cdot \| _1)$ vers $f$ . Comme $\mathcal{C}^0 ([0,1],\mathbb{R})$ est un sous-espace vectoriel de $\mathcal{RI}([0,1])$ , si $(f_n)_n$ convergeait dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _1)$ ce serait nécessairement vers $f$ . Puisque $f$ n'est pas continue sur $[0,1]$ , on en conclut que la suite $(f_n)_n$ ne converge pas dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _1)$ . 

3. Montrons que muni de la norme $f \mapsto \sup_{x \in [a, b]} |f(x)| + \sup_{x \in [a, b]} |f'(x)|$ , que l'on notera $\| \cdot \|$ , l'espace vectoriel $C^1([a, b], \mathbb{R})$ est un espace de Banach $^{(77)}$ . Soit $(f_n)_n$ une suite de Cauchy dans $(C^1([a, b], \mathbb{R}), \| \cdot \|)$ ; on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies \| f _ {n} - f _ {m} \| \leqslant \varepsilon).
$$

Puisque $\| f_n - f_m\| = \sup_{x\in [a,b]}|f_n(x) - f_m(x)| + \sup_{x\in [a,b]}|f_n'(x) - f_m'(x)|$ , on en déduit que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists N \in \mathbb {N} \forall (m, n) \in \mathbb {N} ^ {2} \quad \left(n \geqslant m \geqslant N \implies \sup _ {x \in [ a, b ]} | f _ {n} (x) - f _ {m} (x) | \leqslant \varepsilon\right)
$$

c'est-à-dire que la suite $(f_n)_n$ est uniformément de Cauchy $^{(78)}$ . D'après le théorème 2.2 p. 82, la suite $(f_n)_n$ converge uniformément vers une application $f \in \mathcal{C}^0([a,b],\mathbb{R})$ et on a 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \sup _ {x \in [ a, b ]} | f _ {n} (x) - f (x) | \leqslant \varepsilon).\tag{6}
$$

Un raisonnement analogue permet d'établir que la suite $(f_n')_n$ converge uniformément vers une application $g$ dans $\mathcal{C}^0([a,b],\mathbb{R})$ . Le théorème 2.5 p. 92 permet d'affirmer que $g = f'$ ce qui en particulier implique que $f \in \mathcal{C}^1([a,b],\mathbb{R})$ . On a ainsi, 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \sup _ {x \in [ a, b ]} | f _ {n} ^ {\prime} (x) - f ^ {\prime} (x) | \leqslant \varepsilon)\tag{7}
$$

et on déduit des assertions (6) et (7), considérées avec $\frac{1}{2}\varepsilon$ , que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \| f _ {n} - f \| \leqslant \varepsilon).
$$

Ceci permet de conclure que $(f_n)_n$ converge vers $f$ dans $(\mathcal{C}^1([a,b],\mathbb{R}),\| \cdot \|)$ . 

Exercice 7.14 En considérant la suite de fonctions $(f_n)_n$ définies p. 404, montrer que l'espace vectoriel $\mathcal{C}^0([0,1],\mathbb{R})$ muni de la norme $\| \cdot \| _2$ de la converge quadratique n'est pas un espace de Banach. 

LEMME 7.3 Pour tout $p \in \mathbb{N}^*$ , les espaces vectoriels $\mathbb{R}^p$ et $\mathbb{C}^p$ munis de la norme infinie sont des espaces de Banach. 

Démonstration Désignons par K l'espace vectoriel R ou C et par $|\cdot|$ la valeur absolue lorsque K = R ou le module lorsque K = C. Considérons une suite de Cauchy $(\mathbf{x}_{n})_{n}$ dans $K^{p}$ muni de la norme infinie $\|\cdot\|_{\infty}$ ; on a $^{(79)}$ 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (n, m) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies \| \mathbf {x} _ {n} - \mathbf {x} _ {m} \| _ {\infty} \leqslant \varepsilon).
$$

Pour tout $n\in\mathbb{N}$ , désignons par $(x_{n}^{(1)},\ldots,x_{n}^{(p)})$ les composantes de $\mathbf{x}_{n}$ . Puisque 

$$
\| \mathbf {x} _ {n} - \mathbf {x} _ {m} \| _ {\infty} = \max _ {i \in \{1, \dots , p \}} | x _ {n} ^ {(i)} - x _ {m} ^ {(i)} |,
$$

on a $\| \mathbf{x}_n - \mathbf{x}_m\|_{\infty}\leqslant \varepsilon$ si et seulement si $|x_n^{(i)} - x_m^{(i)}|\leqslant \varepsilon$ pour tout $i\in \{1,\ldots ,p\}$ . On en déduit que la suite $(\mathbf{x}_n)_n$ est de Cauchy si et seulement si: 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (n, m) \in \mathbb {N} ^ {2} \quad \forall i \in \{1, \ldots , p \}
$$

$$
(n \geqslant m \geqslant N \implies | x _ {n} ^ {(i)} - x _ {m} ^ {(i)} | \leqslant \varepsilon).
$$

Cette assertion indique que la suite $(x_{n}^{(i)})_{n}$ , dont les termes sont formés par la $i$ -ième composante des termes de la suite $(\mathbf{x}_n)_n$ , est une suite de Cauchy dans $\mathbb{K}$ . Comme $\mathbb{R}$ (resp. $\mathbb{C}$ ) muni de la distance usuelle est complet $^{(80)}$ , on en déduit que la suite $(x_{n}^{(i)})_{n}$ converge. En désignant par $\ell^{(i)}$ la limite de la suite $(\mathbf{x}_n)_n$ , on a donc $^{(81)}$ 

$$
\forall i \in \{1, \dots , p \} \quad \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {i} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {i} \implies | x _ {n} ^ {(i)} - \ell^ {(i)} | \leqslant \varepsilon).
$$

En notant $N = \max_{i \in \{1, \ldots, p\}} N_i$ , on en déduit que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall i \in \{1, \dots , p \} \quad (n \geqslant N \implies | x _ {n} ^ {(i)} - \ell^ {(i)} | \leqslant \varepsilon).
$$

Si pour tout $i \in \{1, \ldots, p\}$ on a $|x_n^{(i)} - \ell^{(i)}| \leqslant \varepsilon$ alors $\max_{i \in \{1, \ldots, p\}} |x_n^{(i)} - \ell^{(i)}| \leqslant \varepsilon$ ; en notant $\ell = (\ell_1, \ldots, \ell_p) \in \mathbb{K}^p$ , l'assertion précédente se réécrit 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \| x _ {n} - \ell \| _ {\infty} \leqslant \varepsilon).
$$

D'après la définition 7.16, on en conclut que la suite $(\mathbf{x}_n)_n$ converge vers $\ell$ . 

Nous sommes à présent en mesure de démontrer le résultat suivant dont un corollaire est le théorème 7.1 énoncé p. 367. 

LEMME 7.4 Dans l'espace vectoriel $\mathbb{K}^{p}$ ( $p \in \mathbb{N}^{*}$ ), toutes les normes sont équivalentes à la norme infinie 

$$
(x _ {1}, \dots , x _ {p}) \in \mathbb {K} ^ {p} \longmapsto \max _ {i \in \{1, \dots , p \}} | x _ {i} |
$$

Démonstration Nous allons montrer par récurrence $^{(82)}$ que pour tout $p \in N^{*}$ , une norme $\nu$ sur $K^{p}$ est équivalente à la norme infinie sur $K^{p}$ que l'on notera $\|\cdot\|_{\infty,K^{p}}$ . 

$\triangleright$ Si $p = 1$ alors pour tout $x \in \mathbb{K}$ on a: $\nu(x) = \nu(x \cdot 1) = |x| \nu(1) = \nu(1) \| x \|_{\infty, \mathbb{K}}$ . L'équivalence des deux normes est établie. 

$\triangle$ Supposons que sur $\mathbb{K}^{p-1}$ toutes les normes sont équivalentes à $\|\cdot\|_{\infty,\mathbb{K}^{p-1}}$ . Considérons une norme $\nu$ sur $\mathbb{K}^p$ et montrons qu'elle est équivalente à $\|\cdot\|_{\infty,\mathbb{K}^p}$ , i.e. montrons qu'il existe $C_1, C_2 \in \mathbb{R}_+^*$ tels que $C_1 \nu(\mathbf{x}) \leqslant \| \mathbf{x} \|_{\infty, \mathbb{K}^p} \leqslant C_2 \nu(\mathbf{x})$ . 

$\triangleright$ Munissons $K^{p}$ de sa base canonique $(\mathbf{e}_{1},\mathbf{e}_{2},\ldots,\mathbf{e}_{p})$ et considérons un élément $\mathbf{x}$ de $K^{p}$ de composantes $(x_{1},x_{2},\ldots,x_{p})$ , i.e. $\mathbf{x}=\sum_{i=1}^{p}x_{i}\mathbf{e}_{i}$ . On a : 

$$
\nu (\mathbf {x}) = \nu (\sum_ {i = 1} ^ {p} x _ {i} \mathbf {e} _ {i}) \leqslant \sum_ {i = 1} ^ {p} \nu (x _ {i} \mathbf {e} _ {i}) = \sum_ {i = 1} ^ {p} | x _ {i} | \nu (\mathbf {e} _ {i}) \leqslant \| \mathbf {x} \| _ {\infty , \mathbb {K} ^ {p}} \sum_ {i = 1} ^ {p} \nu (\mathbf {e} _ {i}),
$$

la première des inégalités résultant de l'inégalité triangulaire, la seconde du fait que pour tout $i \in \{1, \ldots, p\}$ on a $|x_i| \leqslant \| \mathbf{x} \|_{\infty, \mathbb{K}^p}$ . Ainsi, si l'on note $C$ le réel strictement positif $\sum_{i=1}^{p} \nu(\mathbf{e}_i)$ on a $\nu(\mathbf{x}) \leqslant C \| \mathbf{x} \|_{\infty, \mathbb{K}^p}$ et $\| \mathbf{x} \|_{\infty, \mathbb{K}^p} \geqslant \frac{1}{C} \nu(\mathbf{x})$ . On remarquera que pour obtenir cette première inégalité, il n'a pas été fait usage de l'hypothèse de récurrence. 

$\triangleright$ Montrons à présent qu'il existe un réel strictement positif $C_2$ tel que pour tout $\mathbf{x} \in \mathbb{K}^p$ on ait $\| \mathbf{x} \|_{\infty, \mathbb{K}^p} \leqslant C_2 \nu(\mathbf{x})$ . Pour cela raisonnons par l'absurde et supposons qu'un tel réel n'existe pas, c'est-à-dire supposons que : 

$$
\forall C _ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists \mathbf {x} \in \mathbb {K} ^ {p} \quad \| \mathbf {x} \| _ {\infty , \mathbb {K} ^ {p}} > C _ {2} \nu (\mathbf {x}).
$$

Remarquons que nécessairement x est non nul car $\|0\|_{\infty,\mathbb{K}^{p}}=\nu(0)=0$ . On déduit (en prenant des réels $C_{2}$ de la forme $C_{2}=n$ où $n\in N^{*}$ ) que : 

$$
\forall n \in \mathbb {N} ^ {*} \quad \exists \mathbf {x} ^ {(n)} \in \mathbb {K} ^ {p} \setminus \{0 \} \quad \| \mathbf {x} ^ {(n)} \| _ {\infty , \mathbb {K} ^ {p}} > n \nu (\mathbf {x} ^ {(n)}).\tag{8}
$$

Fixons $n$ et notons $i_0$ l'entier vérifiant $|x_{i_0}^{(n)}| = \max_{i\in \{1,\dots ,p\}}|x_i^{(n)}|$ ; on a $|x_{i_0}^{(n)}| = \| \mathbf{x}^{(n)}\|_{\infty ,\mathbb{K}^p}$ . Le scalaire $x_{i_0}^{(n)}$ est non nul (car $\mathbf{x}^{(n)}$ est non nul) et si l'on note $\hat{\mathbf{x}}^{(n)} = \mathbf{x}^{(n)} / x_{i_0}^{(n)}$ on obtient 

$$
\| \hat {\mathbf {x}} ^ {(n)} \| _ {\infty , \mathbb {K} ^ {p}} = \frac {\| \mathbf {x} ^ {(n)} \| _ {\infty , \mathbb {K} ^ {p}}}{| x _ {i _ {0}} ^ {(n)} |} = 1 \quad \text {   et   } \quad \nu (\hat {\mathbf {x}} ^ {(n)}) = \frac {\nu (\mathbf {x} ^ {(n)})}{| x _ {i _ {0}} ^ {(n)} |}.
$$

On déduit alors de l'assertion (8) que : 

$$
\forall n \in \mathbb {N} ^ {*} \quad \exists \hat {\mathbf {x}} ^ {(n)} \in \mathbb {K} ^ {p} \setminus \{0 \} \quad \left(\| \hat {\mathbf {x}} ^ {(n)} \| _ {\infty , \mathbb {K} ^ {p}} = 1 \text {et} \nu (\hat {\mathbf {x}} ^ {(n)}) <   1 / n\right).
$$

L'entier $i_0$ dépend bien entendu de $n$ et prend ses valeurs dans l'ensemble $I = \{1, \ldots, p\}$ . Lorsque $n$ décrit $\mathbb{N}$ , comme $I$ est fini, il y a (au moins) une valeur de l'ensemble $I$ qui correspond à l'indice $i_0$ un nombre infini de fois. Autrement dit, il existe $j_0 \in \{1, \ldots, p\}$ tel que l'ensemble $S = \{n \in \mathbb{N}^* ; i_0(n) = j_0\}$ est infini. On a donc démontré l'assertion suivante : 

$$
\exists j _ {0} \in \{1, \ldots , p \} \forall n \in S \exists \hat {\mathbf {x}} ^ {(n)} \in \overline {{B ^ {\prime}}} (0, 1) \left(\hat {x} _ {j _ {0}} ^ {(n)} = 1 \mathrm{et} \nu (\hat {\mathbf {x}} ^ {(n)}) <   1 / n\right),
$$

où $\overline{B'}(0,1)$ désigne la boule unité fermée privée de 0 dans $\mathbb{K}^p$ muni de la norme $\| \cdot \|_{\infty,\mathbb{K}^p}$ . Comme $S$ est un sous-ensemble infini de $\mathbb{N}$ , on peut extraire de la suite $(\hat{\mathbf{x}}^{(n)})_n$ une sous-suite $(\tilde{\mathbf{x}}^{(n)})_n$ construite en ne considérant que les termes d'indice $n$ appartenant à $S$ . On obtient alors l'assertion suivante : 

$$
\exists j _ {0} \in \{1, \dots , p \} \quad \forall n \in \mathbb {N} \quad \exists \tilde {\mathbf {x}} ^ {(n)} \in \overline {{B ^ {\prime}}} (0, 1) \quad \left(\tilde {x} _ {j _ {0}} ^ {(n)} = 1 \text {et} \nu (\tilde {\mathbf {x}} ^ {(n)}) <   1 / n\right).
$$

Considérons à présent le sous-espace vectoriel $F = \{\mathbf{x} \in \mathbb{K}^{p} ; x_{j_{0}} = 0\}$ de dimension $p - 1$ dans $\mathbb{K}^{p}$ que l'on identifie (83) à $\mathbb{K}^{p-1}$ . En restriction à $F$ , les deux applications $\nu$ et $\| \cdot \|_{\infty, \mathbb{K}^p}$ induisent des normes qui, par hypothèse de récurrence, sont équivalentes. Désignons par $\nu_F$ la norme qui est issue de la restriction à $F$ de $\nu$ . 

Comme pour tout $n \in \mathbb{N}$ on a $\tilde{x}_{j_0}^{(n)} = 1$ , il existe un élément $\mathbf{y}^{(n)}$ dans $F$ tel que $\tilde{\mathbf{x}}^{(n)} = \mathbf{e}_{j_0} + \mathbf{y}^{(n)}$ . Intéressons-nous à la suite $(\mathbf{y}^{(n)})_n$ . On a pour tout $(m, n) \in \mathbb{N}^* \times \mathbb{N}^*$ , 

$$
\begin{array}{r c l} \nu_ {F} (\mathbf {y} ^ {(n)} - \mathbf {y} ^ {(m)}) & = & \nu_ {F} (\mathbf {y} ^ {(n)} + \mathbf {e} _ {j _ {0}} - (\mathbf {y} ^ {(m)} + \mathbf {e} _ {j _ {0}})) = \nu_ {F} (\mathbf {x} _ {n} - \mathbf {x} _ {m}) \\ & \leqslant & \nu_ {F} (\mathbf {x} _ {n}) + \nu_ {F} (\mathbf {x} _ {m}) <   1 / n + 1 / m. \end{array}
$$

Pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ , en prenant $N=\mathrm{E}(2/\varepsilon)+1$ , on déduit de l'assertion précédente que : 

$$
\forall (m, n) \in \mathbb {N} ^ {*} \times \mathbb {N} ^ {*} \quad \left(n \geqslant m \geqslant N \implies \nu_ {F} (\mathbf {y} ^ {(n)} - \mathbf {y} ^ {(m)}) \leqslant \varepsilon\right),
$$

autrement dit, que la suite $(\mathbf{y}^{(n)})_n$ est de Cauchy dans $\mathbb{K}^{p-1}$ pour la norme $\nu_F$ . Comme sur $\mathbb{K}^{p-1}$ toutes les normes sont équivalentes à la norme $\|\cdot\|_{\infty,\mathbb{K}^{p-1}}$ , la suite $(\mathbf{y}^{(n)})_n$ est aussi de Cauchy pour la norme $\|\cdot\|_{\infty,\mathbb{K}^{p-1}}$ . Puisque $\mathbb{K}^{p-1}$ est complet pour la norme $\|\cdot\|_{\infty,\mathbb{K}^{p-1}}$ , la suite $(\mathbf{y}^{(n)})_n$ converge pour la norme $\|\cdot\|_{\infty,\mathbb{K}^{p-1}}$ dans $F$ vers $\mathbf{y} \in F$ . Elle converge aussi vers $\mathbf{y}$ pour la norme $\nu_F$ car ces deux normes sont équivalentes sur $F$ . Pour tout $n \in \mathbb{N}^*$ on obtient, 

$$
\nu_ {F} (\mathbf {y} + \mathbf {e} _ {j _ {0}}) = \nu_ {F} (\mathbf {y} - \mathbf {y} ^ {(n)} + \mathbf {y} ^ {(n)} + \mathbf {e} _ {j _ {0}}) \leqslant \nu_ {F} (\mathbf {y} - \mathbf {y} ^ {(n)}) + \underbrace {\nu_ {F} (\mathbf {y} ^ {(n)} + \mathbf {e} _ {j _ {0}})} _ {= \nu_ {F} (\tilde {\mathbf {x}} ^ {(n)})}
$$

soit : $0 \leqslant \nu_{F}(\mathbf{y} + \mathbf{e}_{j_{0}}) \leqslant \nu_{F}(\mathbf{y} - \mathbf{y}^{(n)}) + 1/n.$ 

Comme cette inégalité est vraie pour tout $n \in \mathbb{N}$ , en considérant la limite du membre de droite lorsque $n$ tend vers $+\infty$ , on obtient $\nu_{F}(\mathbf{y} + \mathbf{e}_{j_{0}}) = 0$ . Puisque $\nu_{F}$ est une norme cela implique que $\mathbf{y} + \mathbf{e}_{j_{0}} = 0$ soit $y_{j_{0}} = -1$ . On a obtenu la contradiction : comme $\mathbf{y} \in F$ on devrait avoir $y_{j_{0}} = 0$ . On en conclut qu'il existe bien un réel strictement positif $C_{2}$ tel que pour tout $\mathbf{x} \in \mathbb{K}^{p}$ on ait $\|\mathbf{x}\|_{\infty, \mathbb{K}^{p}} \leqslant C_{2} \nu(\mathbf{x})$ , ce qui achève d'établir l'équivalence des deux normes. 

Il résulte du lemme précédent que pour l'espace vectoriel $\mathbb{K}^{p}$ ( $p \in \mathbb{N}^{*}$ ) toutes les normes sont équivalentes. Comme par ailleurs nous avons établi que l'espace vectoriel $\mathbb{K}^{p}$ muni de la norme infinie est complet, il en résulte que $\mathbb{K}^{p}$ muni de l'une quelconque de ses normes est complet. 

PROPOSITION 7.18 Les espaces vectoriels $\mathbb{R}^{p}$ et $\mathbb{C}^{p}$ ( $p \in \mathbb{N}^{*}$ ) munis de l'une quelconque de leurs normes sont des espaces de Banach. 

Plus généralement, on a le résultat suivant qui indique que tout espace vectoriel normé de dimension finie est complet. 

THÉORÈME 7.5 (Complétude en dimension finie)
Tous les espaces vectoriels normés de dimension finie sont complets. 

Démonstration Soient $E$ un $\mathbb{K}$ -espace vectoriel de dimension $p \in \mathbb{N}^*$ et $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_p)$ la base canonique de $E$ . On munit $E$ de la norme infinie définie pour tout vecteur $\mathbf{x}$ de $E$ de composantes $(x^{(1)}, \ldots, x^{(p)}) \in \mathbb{K}^p$ par 

$$
\| \mathbf {x} \| _ {\infty , E} = \max _ {i = 1, \dots , p} | x ^ {(i)} | = \| (x ^ {(1)}, \dots , x ^ {(p)}) \| _ {\infty , \mathbb {K} ^ {n}}.
$$

Considérons une suite de Cauchy $(\mathbf{x}_n)_n$ dans $(E, \| \cdot \|_{\infty, E})$ et désignons par $(x_n^{(1)}, \ldots, x_n^{(p)})$ les composantes du terme général $\mathbf{x}_n$ dans la base $\mathcal{B}$ . On a $^{(84)}$ 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (n, m) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies \| \mathbf {x} _ {n} - \mathbf {x} _ {m} \| _ {\infty , E} \leqslant \varepsilon).
$$

Puisque 

$$
\| \mathbf {x} _ {n} - \mathbf {x} _ {m} \| _ {\infty , E} = \max _ {i \in \{1, \ldots , p \}} | x _ {n} ^ {(i)} - x _ {m} ^ {(i)} | = \| (x _ {n} ^ {(1)}, \ldots , x _ {n} ^ {(p)}) - (x _ {m} ^ {(1)}, \ldots , x _ {m} ^ {(p)}) \| _ {\infty , \mathbb {K} ^ {n}},
$$

on déduit de cette assertion que la suite de terme général $(x_{n}^{(1)},\ldots,x_{n}^{(p)})$ est une suite de Cauchy dans $K^{p}$ muni de la norme infinie $\|\cdot\|_{\infty,K^{p}}$ . Comme $K^{p}$ est complet, cette suite converge vers un élément $(\ell^{(1)},\ldots,\ell^{(p)})$ de $K^{p}$ pour la norme infinie, ce qui ce traduit par : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \max _ {i \in \{1, \dots , p \}} | x _ {n} ^ {(i)} - \ell^ {(i)} | \leqslant \varepsilon).
$$

Notons $\ell$ l'élément de $E$ de composantes $(\ell^{(1)},\ldots,\ell^{(p)})$ dans la base $\mathcal{B}$ ; on a $\max_{i\in\{1,\ldots,p\}}|x_n^{(i)}-\ell^{(i)}|=\|\mathbf{x}-\ell\|_\infty,E$ et l'assertion précédente qui se réécrit 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \| \mathbf {x} - \ell \| _ {\infty , E} \leqslant \varepsilon)
$$

indique que la suite $(\mathbf{x}_n)_n$ converge vers $\ell$ dans $E$ pour la norme $\| \cdot \|_{\infty, E}$ . 

Remarque En adaptant la démonstration qui vient d'être faite, on peut montrer que si $(E_{1},\delta_{1}),\ldots,(E_{p},\delta_{p})$ sont des espaces métriques complets alors le produit cartésien $E=E_{1}\times\cdots\times E_{p}$ muni d'une des distances produit (voir p. 356) est un espace métrique complet. 

Exercice 7.15 On considère l'espace vectoriel réel $E$ des applications de $[0,1]$ dans $\mathbb{R}$ , de classe $\mathcal{C}^1$ , s'annulant en 0. 

1 - Montrer que $N: f \in E \mapsto \sup_{x \in [0,1]} |f(x)| + \sup_{x \in [0,1]} |f'(x)|$ est une norme sur $E$ . 

2 - On rappelle que $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \|_\infty)$ est un espace de Banach, voir p. 403. a) Montrer que si $(f_n)_n$ est une suite de Cauchy dans $(E,N)$ , elle converge dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \|_\infty)$ . 

b) Montrer que $(E, N)$ est un espace de Banach. 

## 7.4.4 Caractérisation des fermés dans un espace métrique

THÉORÈME 7.6 Soient $(E,d)$ un espace métrique et A un sous-ensemble de E.

✗ Un élément a de E appartient à l'adhérence $\overline{A}$ de A si et seulement si il est la limite d'une suite d'éléments de A.

✗ Une condition nécessaire et suffisante pour que A soit un ensemble fermé dans $(E,d)$ est que toutes les suites $(x_{n})_{n}$ d'éléments de A convergentes aient pour limite un élément de A. 

Démonstration $\triangleq$ Supposons que $a$ soit la limite d'une suite $(x_{n})_{n}$ d'éléments de $A$ et montrons que $a\in\overline{A}$ . Pour cela, voir la définition 7.9, montrons que toute boule ouverte de centre $a$ contient au moins un élément de $A$ , c'est-à-dire que pour tout $r\in\mathbb{R}_{+}^{*}$ l'ensemble $B(a,r)\cap A$ est non vide. En prenant $\varepsilon=\frac{r}{2}$ dans la définition 7.16, on obtient 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies d (x _ {n}, a) \leqslant \frac {r}{2}).
$$

ce qui signifie que pour tout $n \geqslant N$ , $x_{n} \in \overline{B}(a, \frac{r}{2})$ . Puisque $\overline{B}(a, \frac{r}{2}) \subset B(a, r)$ , à partir du rang $N$ tous les éléments de la suite $(x_{n})_{n}$ (qui sont des éléments de $A$ ) appartiennent à $B(a, r)$ . La boule $B(a, r)$ contient donc des éléments de $A$ . 

$\triangleright$ Inversement, supposons que $a \in \overline{A}$ et construisons une suite $(x_n)_n$ d'éléments de $A$ qui converge vers $a$ . Puisque $a \in \overline{A}$ , toute boule ouverte de centre $a$ et de rayon $\frac{1}{n}$ où $n \in \mathbb{N}^*$ contient au moins un élément de $A$ ; notons $x_n$ l'un de ces éléments. Comme $x_n \in B(a, \frac{1}{n})$ , on a $d(x_n, a) < \frac{1}{n}$ et par conséquent la suite $(x_n)_n$ converge vers $a$ . 

$\triangleright$ La seconde propriété résulte de la première propriété qui vient d'être démontré et du fait que l'ensemble $A$ est fermé dans $(E,d)$ si et seulement si $\overline{A}=A$ . 

## Exemples

1. Le théorème 7.6 va nous permettre de montrer facilement que si $(F, d_F)$ est un espace métrique alors l'ensemble $B = \{(y_1, y_2) \in F^2; y_1 = y_2\}$ est un fermé dans $F^2$ (muni d'une des distances produit). Considérons une suite $(u_n)_n$ d'éléments de $B$ qui converge vers l'élément $\ell = (\ell_1, \ell_2)$ de $F^2$ et montrons que $\ell$ appartient à $B$ , c'est-à-dire que $\ell_1 = \ell_2$ . Pour tout $n \in \mathbb{N}$ on a $u_n = (a_n, b_n)$ avec $(a_n, b_n) \in F^2$ et $a_n = b_n$ . Puisque la suite $(u_n)_n$ converge vers $\ell = (\ell_1, \ell_2)$ , la suite $(a_n)_n$ converge vers $\ell_1$ et la suite $(b_n)_n$ converge vers $\ell_2$ . Comme les deux suites $(a_n)_n$ et $(b_n)_n$ sont égales, par unicité de la limite, elles convergent vers le même élément : on a donc $\ell_1 = \ell_2$ . 

2. L'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ n'est pas un sous-espace vectoriel fermé dans l'espace vectoriel $\mathcal{RI}([0,1],\mathbb{R})$ des fonctions Riemann-intégrables sur $[0,1]$ muni de la distance subordonnée à la norme $N_{1}: f \mapsto \int_{0}^{1} |f(t)| \, dt$ de la convergence en moyenne. En effet, nous avons vu (voir p. 403) que la suite $(f_{n})_{n}$ de $\mathcal{C}^{0}([0,1],\mathbb{R})$ définie pour $n \geqslant 3$ par 

$$
f _ {n}: x \in [ 0, 1 ] \mapsto \left\{ \begin{array}{l l} 1 & \text {si} t \in [ 0, \frac {1}{2} ] \\ n \left(\frac {1}{2} - \frac {1}{n} - x\right) & \text {si} x \in ] \frac {1}{2}, \frac {1}{2} + \frac {1}{n} [ \\ 0 & \text {si} t \in [ \frac {1}{2} + \frac {1}{n}, 1 ] \end{array} \right.
$$

converge dans $(\mathcal{RI}([0,1],\mathbb{R}),N_1)$ vers la fonction $f$ définie par $f(x) = 1$ si $x\in [0,\frac{1}{2} ]$ et $f(x) = 0$ si $x\in ]\frac{1}{2},1[$ . Cette fonction n'étant pas continue en $\frac{1}{2}$ , elle n'appartient pas à $\mathcal{C}^0 ([0,1],\mathbb{R})$ . 

3. L'ensemble $\mathcal{B}(I, \mathbb{R})$ des applications de $I$ dans $\mathbb{R}$ qui sont bornées est fermé dans l'ensemble $\mathcal{A}(I, \mathbb{R})$ des applications de $I$ dans $\mathbb{R}$ muni de la distance $d_{\infty}$ subordonnée à la norme $\| \cdot \|_{\infty}$ de la convergence uniforme. Pour le montrer, considérons une suite $(f_n)_n$ d'éléments de l'ensemble $\mathcal{B}(I, \mathbb{R})$ qui converge vers une application $f$ dans $(\mathcal{A}(I, \mathbb{R}), \| \cdot \|_{\infty})$ et montrons que $f$ est bornée. Puisque pour tout $n \in \mathbb{N}$ , l'application $f_n$ est bornée $^{(85)}$ , 

$$
\forall n \in \mathbb {N} \quad \exists M _ {n} \in \mathbb {R} ^ {+} \quad \forall x \in I \quad | f _ {n} (x) | \leqslant M _ {n}
$$

et puisque $^{(86)}$ la suite $(f_{n})_{n}$ converge uniformément vers f, 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies \| f _ {n} - f \| _ {\infty , I} \leqslant 1).
$$

On en déduit, en ayant recours à l'inégalité triangulaire, que : 

$$
\| f \| _ {\infty , I} \leqslant \| f - f _ {N} \| _ {\infty , I} + \| f _ {N} \| _ {\infty , I} \leqslant 1 + M _ {N},
$$

ce qui prouve que l'application f est bornée. 

4. Dans un espace vectoriel normé $(E, \|\cdot\|)$ , la sphère $S = \{x \in E ; \|x\| = 1\}$ est un fermé. En effet, considérons une suite $(\mathbf{x}_n)_n$ d'éléments de S qui converge vers x dans $(E, \|\cdot\|)$ . Pour tout $n \in N$ , on obtient en ayant recours à la seconde inégalité triangulaire : 

$$
\left| \left\| \mathbf {x} _ {n} \right\| - 1 \right| = \left| \left\| \mathbf {x} _ {n} \right\| - \left\| \mathbf {x} \right\| \right| \leqslant \left\| \mathbf {x} _ {n} - \mathbf {x} \right\|,
$$

et par conséquent $1 - \| \mathbf{x}_n - \mathbf{x}\| \leqslant \| \mathbf{x}\| \leqslant 1 + \| \mathbf{x}_n - \mathbf{x}\|$ . Puisque la suite $(\mathbf{x}_n)_n$ converge vers $\mathbf{x}$ on a $\lim_{n\to +\infty}\| \mathbf{x}_n - \mathbf{x}\| = 0$ et on conclut par le théorème d'encadrement que $\| \mathbf{x}\| = \lim_{n\to +\infty}\| \mathbf{x}\| = 1$ , autrement dit que $\mathbf{x} \in S$ . 

COROLLAIRE 7.2 Soient $(E,d)$ un espace métrique et A un sous-ensemble de E. A est dense dans E si et seulement si tout élément de E est la limite d'une suite d'éléments de A. 

Démonstration D'après la définition 7.10, $A$ est dense dans $E$ si $\overline{A}=E$ et d'après le théorème 7.6, un élément $a$ de $E$ appartient à l'adhérence $\overline{A}$ de $A$ si et seulement s'il est la limite d'une suite d'éléments de $A$ . 

Nous avons vu p. 401 qu'un sous-espace métrique d'un espace métrique complet n'était pas nécessairement complet. La proposition suivante fournit une condition nécessaire et suffisante pour qu'un sous-espace métrique d'un espace métrique complet soit lui-même complet. 

PROPOSITION 7.19 Soient $(E,d)$ un espace métrique complet et A un sous-ensemble de E. Une condition nécessaire et suffisante pour que $(A,d)$ soit un sous-espace métrique complet est que A soit fermé dans $(E,d)$ . 

Démonstration $\triangleq$ Nous allons établir l'assertion : « $(A,d)$ est un espace métrique complet implique que $A$ est fermé dans $(E,d)$ », en montrant que sa contraposée est vraie. Supposons donc que $A$ n'est pas un ensemble fermé dans $(E,d)$ . D'après le théorème 7.6, il existe alors (au moins) une suite $(x_{n})_{n}$ d'éléments de $A$ qui converge dans $(E,d)$ et dont la limite n'appartient pas à $A$ (elle appartient à $\complement_{E}A$ ). Comme la suite $(x_{n})_{n}$ converge dans $(E,d)$ , c'est une suite de Cauchy dans $(E,d)$ et par conséquent dans $(A,d)$ car $A\subset E$ . On en conclut que $(A,d)$ n'est pas un espace métrique complet car on dispose d'une suite d'éléments de $A$ qui est de Cauchy dans $(A,d)$ mais qui ne converge pas dans $(A,d)$ . 

$\geq$ Montrons l'implication réciproque : « $A$ est fermé dans $(E,d)$ implique que $(A,d)$ est un espace métrique complet ». Soit $(x_{n})_{n}$ une suite d'éléments de $A$ qui est de Cauchy dans $(A,d)$ . Puisque $A \subset E$ , cette suite est aussi une suite d'éléments de $E$ et, comme $(E,d)$ est complet, cette suite de Cauchy converge dans $(E,d)$ . Comme il s'agit d'une suite d'éléments de $A$ et que $A$ est fermé, sa limite est un élément de $A$ . On en déduit que la suite $(x_{n})_{n}$ converge dans $(A,d)$ et par conséquent que $(A,d)$ est complet. 

Remarque La première partie de la démonstration, qui n'utilise pas l'hypothèse de complétude de $(E,d)$ , établit le résultat suivant. Dans un espace métrique $(E,d)$ , un sous-espace métrique complet $(A,d)$ est nécessairement fermé. La contraposée nous indique qu'un sous-espace métrique qui n'est pas fermé ne peut être complet. On établit par ce moyen la non-complétude de Q pour la distance usuelle : il n'est pas fermé dans R (on a $\overline{Q}=R$ ) donc il ne peut pas être complet. 

## 7.4.5 Ensembles compacts

Dans les problèmes de « passage à la limite » une classe d'ensembles joue un rôle important, ce sont les ensembles dits « compacts ». 

DÉFINITION 7.23 Soient $(E,d)$ un espace métrique et $K$ un sous-ensemble de $E$ . L'ensemble $K$ est dit compact dans $(E,d)$ si de toute suite d'éléments de $K$ on peut extraire une sous-suite qui converge vers un élément de $K$ . 

## Remarques

1. Si un sous-ensemble $K$ est compact pour $E$ muni de la distance $d$ , il est compact pour toute distance équivalente à $d$ sur $E$ puisque toute suite convergeant dans $(E, d)$ converge également dans $E$ muni d'une distance équivalente à $d$ . 

2. D'après la définition 7.18, un ensemble $K$ est compact si toute suite d'éléments de $K$ admet au moins une valeur d'adhérence appartenant à $K$ . 

## Exemples

1. Dans un espace métrique $(E, d)$ , tout sous-ensemble K de E possédant un nombre fini d'éléments est compact. En effet, une suite $(x_{n})_{n}$ d'éléments de K a nécessairement un nombre infini de ses termes qui prennent une même valeur a de K. On dispose ainsi d'une suite extraite de la suite $(x_{n})_{n}$ qui est constante. Comme une suite constante converge, on en déduit que la suite $(x_{n})_{n}$ possède une sous-suite qui converge et dont la limite qui est a appartient à K. 

2. L'ensemble $\mathbb{R}$ muni de la distance usuelle n'est pas un ensemble compact car il n'existe pas de suite extraite de la suite de terme général $u_{n}=n$ qui soit convergente. 

3. Dans $\mathbb{R}$ muni de la distance usuelle, tout intervalle fermé et borné $[a, b]$ , où $a, b$ désignent deux réels tels que $a < b$ , est un ensemble compact. Considérons en effet une suite $(u_n)_n$ d'éléments de $[a, b]$ ; cette suite est bornée (elle est majorée par $b$ et minorée par $a$ ). Or, d'après le théorème de Bolzano-Weierstrass $^{(87)}$ , de toute suite réelle bornée on peut extraire une sous-suite convergente. Les termes de cette sous-suite sont des éléments de $[a, b]$ ; comme l'intervalle $[a, b]$ est fermé, d'après le théorème 7.6 sa limite est nécessairement un élément de $[a, b]$ . On peut donc extraire de la suite $(u_n)_n$ une sous-suite convergeant vers un élément de $[a, b]$ ; l'intervalle $[a, b]$ est compact. Cela justifie la terminologie d'intervalle compact souvent utilisée pour désigner un intervalle fermé et borné de $\mathbb{R}$ . 

4. Dans $\mathbb{R}^2$ muni d'une distance équivalente à la distance euclidienne, tout pavé $P = [a_1, b_1] \times [a_2, b_2]$ , où $a_1, b_1, a_2, b_2$ désignent quatre réels tels que $a_1 < b_1$ et $a_2 < b_2$ , est compact. Considérons une suite $(u_n)_n$ d'éléments de $P$ ; pour tout $n \in \mathbb{N}$ , on a $u_n = (x_n, y_n)$ avec $x_n \in [a_1, b_1]$ et $y_n \in [a_2, b_2]$ . La suite $(x_n)_n$ est une suite d'éléments de l'intervalle $[a_1, b_1]$ ; comme cet intervalle est compact, on peut extraire de la suite $(x_n)_n$ une sous-suite $(x_{h(n)})_n$ ( $h$ désignant l'extractrice $^{(88)}$ ) qui converge vers un élément $\ell_1$ de $[a_1, b_1]$ . De manière similaire, la suite $(y_n)_n$ étant une suite d'éléments de l'intervalle compact $[a_1, b_1]$ , on peut extraire de cette suite une sous-suite $(y_{g(n)})_{n}$ (g désignant l'extractrice) qui converge vers un élément $\ell_{2}$ de $[a_{2}, b_{2}]$ . En posant $f = g \circ h$ , on en déduit que la suite $(v_{n})_{n}$ de terme général $v_{n} = (x_{f(n)}, y_{f(n)})$ est une suite extraite de la suite $(u_{n})_{n}$ qui converge vers $(\ell_{1}, \ell_{2}) \in [a_{1}, b_{1}] \times [a_{2}, b_{2}]$ . L'ensemble P est donc bien un ensemble compact. 

Remarque En utilisant un raisonnement analogue à celui développé dans l'exemple précédent, on montre que si $K_{1}$ et $K_{2}$ sont deux ensembles compacts dans les espaces métriques $(E_{1},d_{1})$ et $(E_{2},d_{2})$ respectivement, alors l'ensemble $K_{1} \times K_{2}$ est un ensemble compact dans $E_{1} \times E_{2}$ muni de l'une des distances produit. Par récurrence, on étend ce résultat au produit cartésien de $n$ ensembles compacts. En particulier, dans $\mathbb{R}^{n}$ muni d'une distance équivalente à la distance euclidienne, tout pavé $\prod_{i=1}^{n}[a_{i},b_{i}]$ (où pour $i \in \{1,\ldots,n\}$ ( $a_{i},b_{i}$ ) $\in \mathbb{R}^{2}$ avec $a_{i} < b_{i}$ ) est un ensemble compact. 

PROPOSITION 7.20 Soient $(E,d)$ un espace métrique et K un sous-ensemble de E. Si K est compact alors K est fermé et borné. 

Démonstration $\triangleright$ Raisonnons par l'absurde et supposons que $K$ n'est pas fermé. Il existe dans ce cas une suite $(x_{n})_{n}$ d'éléments de $K$ qui converge et dont la limite $\ell$ n'appartient pas à $K$ . Comme $K$ est compact, on peut extraire de cette suite une sous-suite $(x_{h(n)})_{n}$ qui converge et dont la limite $\ell'$ est un élément de $K$ . On aboutit à une contradiction : comme la suite $(x_{n})_{n}$ converge vers $\ell$ , toute suite extraite de cette suite converge obligatoirement vers $\ell$ ; on a donc $\ell = \ell'$ avec $\ell' \in K$ et $\ell \notin K$ . 

$\triangleq$ Raisonnons par l'absurde et supposons que $K$ n'est pas borné, c'est-à-dire supposons que (89): 

$$
\forall \ell \in K \quad \forall C \in \mathbb {R} ^ {+} \quad \exists x \in K \quad d (x, a) > C.
$$

En considérant des réels $C = 1/n$ où $n \in \mathbb{N}^{*}$ , cette assertion implique qu'il existe une suite $(x_{n})_{n}$ d'éléments de $K$ tel que 

$$
\forall \ell \in K \quad \forall n \in \mathbb {N} ^ {*} \qquad d (x _ {n}, \ell) > n.
$$

Considérons une sous-suite quelconque $(x_{h(n)})_n$ extraite de la $(x_n)_n$ , $h$ désignant l'extractrice. D'après l'assertion précédente, 

$$
\forall \ell \in K \quad \forall N \in \mathbb {N} ^ {*} \quad d (x _ {h (N)}, \ell) > h (N)
$$

et comme $h$ est une extractrice $h(N) \geqslant N > \frac{1}{2}$ . On en déduit que 

$$
\forall \ell \in K \quad \forall N \in \mathbb {N} ^ {*} \qquad d (x _ {h (N)}, \ell) > \frac {1}{2},
$$

puis en posant $\varepsilon = \frac{1}{2}$ et $n = N$ , que 

$$
\forall \ell \in K \quad \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \leqslant N \text {   et   } d (x _ {h (n)}, \ell) > \varepsilon).
$$

Cette assertion exprime le fait que la suite $(x_{h(n)})_n$ diverge dans $(K,d)$ , voir p. 389. On obtient une contradiction : puisque $K$ est compact, on devrait pouvoir extraire de la suite $(x_n)_n$ une sous-suite qui converge vers un élément de $K$ . 

Remarque Par contraposition, la proposition 7.20 indique qu'un ensemble qui n'est pas fermé ou qui n'est pas borné, ne peut pas être un compact. 

La proposition suivante indique que pour qu'un sous-ensemble d'un ensemble compact soit lui-même compact, il suffit qu'il soit fermé. 

PROPOSITION 7.21 Soient $(E,d)$ un espace métrique et $K$ un sous-ensemble de $E$ qui est compact. Si $A$ est un sous-ensemble fermé de $K$ alors $A$ est compact dans $(E,d)$ . 

Démonstration Considérons une suite $(x_{n})_{n}$ d'éléments de $A$ . Pour montrer que $A$ est un ensemble compact, d'après la définition 7.23, il faut montrer que l'on peut extraire de la suite $(x_{n})_{n}$ une sous-suite qui converge dans $(E,d)$ vers un élément $\ell$ de $A$ . Comme $A \subset K$ , les éléments de la suite $(x_{n})_{n}$ appartiennent à $K$ . L'ensemble $K$ étant par hypothèse compact, on peut extraire de la suite $(x_{n})_{n}$ une sous-suite $(x_{h(n)})_{n}$ qui converge dans $(E,d)$ vers un élément $\ell$ de l'ensemble $K$ . Comme les termes de la suite extraite $(x_{n})_{n}$ appartiennent à l'ensemble $A$ , les termes de la suite $(x_{h(n)})_{n}$ appartiennent aussi à l'ensemble $A$ . On peut donc extraire de la suite $(x_{n})_{n}$ une sous-suite $(x_{h(n)})_{n}$ d'éléments de $A$ qui converge dans $(E,d)$ . Par ailleurs, comme $A$ est par hypothèse un ensemble fermé, d'après le théorème 7.6, la limite $\ell$ de la suite $(x_{h(n)})_{n}$ est un élément de $A$ . On a donc montré que l'on peut extraire de la suite $(x_{n})_{n}$ une sous-suite $(x_{h(n)})_{n}$ d'éléments de $A$ qui converge dans $(E,d)$ vers un élément de $A$ . L'ensemble $A$ est donc compact dans $(E,d)$ . 

La proposition 7.20 indique qu'un ensemble compact est nécessairement fermé et borné. Le théorème suivant indique que dans $\mathbb{R}^{n}$ , la réciproque est vraie : tout ensemble fermé et borné est compact. Il y a donc coïncidence entre les ensembles compacts et les ensembles fermés et bornés dans $\mathbb{R}^{n}$ . 

THÉORÈME 7.7 (Caractérisation des compacts de $\mathbb{R}^n$ )
Dans le $\mathbb{R}$ -espace vectoriel $\mathbb{R}^n$ , un sous-ensemble est compact si et seulement s'il est fermé et borné. 

Démonstration D'après la proposition 7.20, tout ensemble compact de $\mathbb{R}^{n}$ est fermé et borné. Réciproquement, considérons un ensemble $A$ fermé et borné dans $\mathbb{R}^n$ muni de la norme infinie; comme $A$ est borné $^{(90)}$ , il existe $\mathbf{a} \in A$ et $r \in \mathbb{R}^+$ tel que $A \subset \overline{B}(\mathbf{a}, r)$ . En désignant par $(a_1, \ldots, a_n)$ les composantes de $\mathbf{a}$ , on $\mathbf{a}: \overline{B}(\mathbf{a}, r) = \prod_{i=1}^{n}[a_i - r, a_i + r]$ . Puisque le pavé $P = \prod_{i=1}^{n}[a_i - r, a_i + r]$ est un ensemble compact de $\mathbb{R}^n$ (voir p. 414) et que $A$ est un sous-ensemble fermé de $P$ , d'après la proposition 7.21, $A$ est compact. 

On montre également que dans le C-espace vectoriel $C^{n}$ , un sous-ensemble est compact si et seulement s'il est fermé et borné et plus généralement, on a le résultat suivant que nous admettrons. 

PROPOSITION 7.22 Soit $(E, \| \cdot \|$ ) un espace vectoriel normé de dimension finie et $K$ un sous-ensemble de $E$ . $K$ est compact si et seulement si $K$ est fermé et borné dans $(E, \| \cdot \|$ ). 

## 7.5 Exercices de synthèse

## Exercice 7.16

1 - a) Montrer que l'application $N_{2}: f \in \mathcal{C}^{1}([a, b], \mathbb{R}) \mapsto \left( \int_{a}^{b} |f(t)|^{2} \, \mathrm{d}t \right)^{\frac{1}{2}}$ est une norme sur $\mathcal{C}^{1}([a, b], \mathbb{R})$ . 

b) Montrer que l'application $N_2': f \in \mathcal{C}^1([a, b], \mathbb{R}) \mapsto \left( \int_a^b |f'(t)|^2 \, \mathrm{d}t \right)^{\frac{1}{2}}$ est une semi-norme sur $\mathcal{C}^1([a, b], \mathbb{R})$ mais qu'il ne s'agit pas d'une norme. 

2 - a) Montrer que $E = \{f \in \mathcal{C}^1([a, b], \mathbb{R}) ; f(a) = 0\}$ est un espace vectoriel. 

b) Montrer que $N_{2}$ et $N_{2}^{\prime}$ sont deux normes sur $E$ . 

3 - Montrer que pour tout $f \in E$ on a 

$$
N _ {2} (f) \leqslant \frac {b - a}{\sqrt {2}} N _ {2} ^ {\prime} (f)
$$

mais que les deux normes ne sont pas équivalentes (on pourra considérer les fonctions puissances pour l'établir). 

Exercice 7.17 Norme de Holder $^{(91)}$ sur $R^{n}$ 

1 - a) Pour $a \in \mathbb{R}_{+}$ fixé, étudier l'application $f: x \in \mathbb{R}^{+} \mapsto \frac{1}{3} a^{3} + \frac{2}{3} x^{\frac{3}{2}} - ax$ . 

b) En déduire que pour tous $a, b \in \mathbb{R}^{+}$ on a $ab \leqslant \frac{1}{3} a^{3} + \frac{2}{3} b^{\frac{3}{2}}$ . 

2 - Pour tout $p \in]1, +\infty[,$ on considère l'application $N_p: \mathbf{x} \in \mathbb{R}^n \mapsto (\sum_{k=1}^n |x_k|^p)^{\frac{1}{p}}$ où $(x_1, \ldots, x_n)$ désignent les composantes de $\mathbf{x}$ . 

a) Soient $\mathbf{u},\mathbf{v}\in \mathbb{R}^n$ tels que $N_{3}(\mathbf{u}) = 1$ et $N_{\frac{3}{2}}(\mathbf{v}) = 1$ ; montrer que $\sum_{k = 1}^{n}|u_{k}v_{k}|\leqslant 1$ . 

b) En déduire que pour tous $\mathbf{U},\mathbf{V}\in \mathbb{R}^n$ on a $\sum_{k = 1}^{n}|U_kV_k|\leqslant N_3(\mathbf{U})N_{\frac{3}{2}}(\mathbf{V}).$ 3-a) Montrer que pour tous $\mathbf{x} = (x_1,\ldots ,x_n)$ et $\mathbf{y} = (y_1,\ldots ,y_n)$ dans $\mathbb{R}^n$ on a 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} \leqslant \sum_ {k = 1} ^ {n} | x _ {k} | | x _ {k} + y _ {k} | ^ {2} + \sum_ {k = 1} ^ {n} | y _ {k} | | x _ {k} + y _ {k} | ^ {2}.
$$

b) En utilisant la question 2, en déduire que $N_3(\mathbf{x} + \mathbf{y}) \leqslant N_3(\mathbf{x}) + N_3(\mathbf{y})$ . 4 - Montrer que l'application $N_3: \mathbf{x} \in \mathbb{R}^n \mapsto \left( \sum_{k=1}^n |x_k|^3 \right)^{\frac{1}{3}}$ est une norme sur $\mathbb{R}^n$ . 

Plus généralement, on montre que pour tout $p \in]1,+\infty[$ l'application $\mathbf{x} \in \mathbb{R}^{n} \mapsto (\sum_{k=1}^{n} |x_{k}|^{p})^{\frac{1}{p}}$ est une norme sur $\mathbb{R}^{n}$ . 

## 7.6 Solutions des exercices

## SOLUTION DE L'EXERCICE 7.1

1 - Pour tout $(x, y) \in \mathbb{R}^2$ on a $\frac{|x - y|}{1 + |x - y|} \geqslant 0$ . Comme l'application logarithm est strictement croissante sur $]0, +\infty[$ et que $\ln(1) = 0$ , on en déduit que l'on a bien $d(x, y) \geqslant 0$ . Par ailleurs, puisque $|x - y| = |y - x|$ on peut affirmer que $d(x, y) = d(y, x)$ . 

2 - Puisque $\ln(z) = 0 \Leftrightarrow z = 1$ , on a les équivalences suivantes pour tout $(x, y) \in \mathbb{R}^2$ : 

$$
d (x, y) = 0 \quad \Longleftrightarrow \quad \frac {| x - y |}{1 + | x - y |} = 0 \quad \Longleftrightarrow \quad | x - y | = 0 \quad \Longleftrightarrow \quad x = y.
$$

3 - Pour montrer que $\forall (x,y,z)\in \mathbb{R}^3$ $d(x,y) + d(y,z)\leqslant d(x,z)$ , on peut montrer que $d(x,y) + d(y,z) - d(x,z)\geqslant 0$ ou encore, l'application exponentielle étant strictement croissante, montrer que $Q = \exp (d(x,y) + d(y,z) - d(x,z))\geqslant 1$ . On a, 

$$
\begin{array}{r c l} Q & = & \left(1 + \frac {| x - y |}{1 + | x - y |}\right) \times \left(1 + \frac {| y - z |}{1 + | y - z |}\right) \times \left(1 + \frac {| x - z |}{1 + | x - z |}\right) ^ {- 1} \\ & = & \frac {(1 + 2 | x - y |) (1 + 2 | y - z |) (1 + | x - z |)}{(1 + | x - y |) (1 + | y - z |) (1 + 2 | x - z |)} \stackrel {n o t.} {=} \frac {N}{D}. \end{array}
$$

Remarquons que le dénominateur $D$ est une quantité strictement positive. Montrer que $Q \geqslant 1$ revient à montrer que $N \geqslant D$ . En développant et en simplifiant l'expression $N \geqslant D$ , on obtient que cette inégalité est satisfaite si et seulement si 

$$
\underbrace {- | x - z | + | y - z | + | x - y |} _ {= A} + \underbrace {| x - y | | y - z | (3 + 2 | z - x |)} _ {= B} \geqslant 0.
$$

Il est clair que B est une quantité positive. Par ailleurs d'après la première inégalité triangulaire 

$$
| x - z | = | (x - y) + (y - z) | \leqslant | x - y | + | y - z |,
$$

ce qui permet d'affirmer que A est également une quantité positive. 

Remarque On peut aussi établir que $A$ est une quantité positive en invoquant le fait que $\delta:(x,y)\in\mathbb{R}^{2}\mapsto|x-y|$ est la distance usuelle de $\mathbb{R}$ . On a donc $\delta(x,z)=|x-z|\leqslant\delta(x,y)+\delta(y,z)=|x-y|+|y-z|$ d'après la troisième condition intervenant dans la définition d'une distance. 

On conclut de ce qui précède que l'application d est bien une distance dans R. 

a) Comme $\phi$ est strictement croissante et que $\phi(0)=0$ , l'application $d$ est bien à valeurs positives. 

b) Si $(x,y)\in \mathbb{R}^2$ sont tels que $x = y$ alors on a $d(x,y) = 0$ car $\phi (0) = 0$ . Réciproquement, si $d(x,y) = 0$ alors $\phi (|x - y|) = 0$ et comme $\phi$ est strictement croissante avec $\phi (0) = 0$ , on en déduit que $|x - y| = 0$ , autrement dit que $x = y$ . 

c) Pour tout $(x,y)\in \mathbb{R}^2$ on a $|x - y| = |y - x|$ donc $d(x,y) = d(y,x)$ . 

d) Pour tout $(x,y,z)\in \mathbb{R}^3$ on a $|x - y|\leqslant |x - z| + |y - z|$ et comme $\phi$ est strictement croissante, on a $\phi (|x - y|)\leqslant \phi (|x - z| + |y - z|)$ . Or par hypothèse, pour tout $(u,v)\in [0, + \infty [^{2}$ on a $\phi (u + v)\leqslant \phi (u) + \phi (v)$ , donc $\phi (|x - z| + |y - z|)\leqslant \phi (|x - z|) + \phi (|y - z|)$ . On en conclut que: 

$$
d (x, y) = \phi (| x - y |) \leqslant \phi (| x - z |) + \phi (| y - z |) = d (x, z) + d (z, y).
$$

2 - Pour établir que l'application $d:(x,y)\in\mathbb{R}^{2}\mapsto\frac{|x-y|}{1+|x-y|}$ est une distance sur $\mathbb{R}$ , il suffit de remarquer que pour tout $(x,y)\in\mathbb{R}^{2}$ on a $d(x,y)=\phi(|x-y|)$ où $\phi$ est l'application $u\in\mathbb{R}^{+}\mapsto\frac{u}{1+u}$ et montrer que cette application $\phi$ satisfait les conditions de la question 1. 

a) L'application $\phi$ est dérivable sur $\mathbb{R}^{+}$ car c'est une fraction rationnelle sans pôle dans $\mathbb{R}^{+}$ ; pour tout $u \in \mathbb{R}^{+}$ on a $\phi'(u) = \frac{1}{1 + u^2} > 0$ donc $\phi$ est strictement croissante sur $\mathbb{R}^{+}$ . 

b) On a bien $\phi(0) = 0$ . 

c) Pour montrer que pour tout $(u,v)\in[0,+\infty]^{2}$ on a $\phi(u+v)\leqslant\phi(u)+\phi(v)$ , il suffit d'étudier le signe de $\phi(u+v)-\phi(u)-\phi(v)$ . On a 

$$
\phi (u + v) - \phi (u) - \phi (v) = - \frac {(2 + u + v) u v}{(1 + u) (1 + v) (1 + u + v)}.
$$

Comme $u \geqslant 0$ et $v \geqslant 0$ , il est clair que $\phi(u + v) - \phi(u) - \phi(v) \leqslant 0$ . 

3 - Reprenons et généralisons le raisonnement de la question 1. Montrons que compte tenu des hypothèses vérifiées par $\phi$ et du fait que $\delta$ est une distance sur $\mathbb{R}$ , l'application $d:(x,y)\in\mathbb{R}^{2}\mapsto\phi(\delta(x,y))$ satisfait aux quatre conditions de la définition 7.1. 

a) Comme $\phi$ est strictement croissante et que $\phi(0)=0$ , l'application $d$ est bien à valeurs positives. 

b) Si $(x,y)\in \mathbb{R}^2$ sont tels que $x = y$ alors on a $d(x,y) = 0$ car $\phi (0) = 0$ . Réciproquement, si $d(x,y) = 0$ alors $\phi (\delta (x,y)) = 0$ et comme $\phi$ est strictement croissante avec $\phi (0) = 0$ , on en déduit que $\delta (x,y) = 0$ , autrement dit que $x = y$ car $\delta$ est une distance. 

c) Pour tout $(x,y)\in \mathbb{R}^2$ , puisque $\delta$ est une distance on a $\delta (x,y) = \delta (y,x)$ et par conséquent $d(x,y) = \phi (\delta (x,y)) = \phi (\delta (y,x)) = d(y,x)$ . 

d) Comme $\delta$ est une distance, pour tout $(x,y,z)\in\mathbb{R}^{3}$ on a l'inégalité triangulaire $\delta(x,y)\leqslant\delta(x,z)+\delta(y,z)$ et comme $\phi$ est strictement croissante, on a $\phi(\delta(x,y))\leqslant\phi(\delta(x,z)+\delta(y,z))$ . Or, par hypothèse, pour tout $(u,v)\in[0,+\infty]^{2}$ on a $\phi(u+v)\leqslant\phi(u)+\phi(v)$ , donc 

$$
\phi (\delta (x, z) + \delta (y, z)) \leqslant \phi (\delta (x, z)) + \phi (\delta (y, z)).
$$

On en conclut que: $d(x, y) \leqslant d(x, z) + d(z, y)$ . 

## SOLUTION DE L'EXERCICE 7.3

Remarquons que pour tous $f$ et $g$ appartenant à $\mathcal{C}^{0}([a,b],\mathbb{R})$ , l'application $f: x \in [a,b] \mapsto (f(x) - g(x))^{2}$ est continue et donc Riemann-intégrable $^{(92)}$ sur $[a,b]$ . Par conséquent $d_{2}(f,g)$ est bien définie. Vérifions que $d_{2}$ satisfait aux quatre conditions de la définition 7.1. 

1 - Si $f$ et $g$ sont deux applications continues sur $[a, b]$ alors l'application $x \in [a, b] \mapsto (f(x) - g(x))^2$ étant continue et positive sur l'intervalle $[a, b]$ , on a $^{(93)}$ d'une part $\int_{a}^{b}(f(x) - g(x))^2 \, \mathrm{d}x \geqslant 0$ et d'autre part 

$$
\int_ {a} ^ {b} (f (x) - g (x)) ^ {2} \mathrm{d} x = 0 \iff (\forall x \in [ a, b ] (f (x) - g (x)) ^ {2} = 0) \iff f = g.
$$

On en déduit que $d_2(f, g) \geqslant 0$ et $(d_2(f, g) = 0 \Leftrightarrow f = g)$ . 

2 - Soit $(f,g)\in \mathcal{C}^0 ([a,b],\mathbb{R})^2$ ; Comme $(f(x) - g(x))^2 = (g(x) - f(x))^2$ pour tout réel $x\in [a,b]$ , on en déduit que $d_2(f,g) = d_2(g,f)$ . 

3 - Pour $(f,g,h)\in \mathcal{C}^0 ([a,b],\mathbb{R})^3$ on a 

$$
\begin{array}{l} d _ {2} (f, h) ^ {2} = \int_ {a} ^ {b} (f (x) - h (x)) ^ {2} \mathrm{d} x = \int_ {a} ^ {b} \Big ((f (x) - g (x)) + (g (x) - h (x)) \Big) ^ {2} \mathrm{d} x \\ = \int_ {a} ^ {b} (f (x) - g (x)) ^ {2} \mathrm{d} x + \int_ {a} ^ {b} (g (x) - h (x)) ^ {2} \mathrm{d} x \\ \qquad + 2 \int_ {a} ^ {b} \big (f (x) - g (x) \big) \times \big (g (x) - h (x) \big) \mathrm{d} x. \end{array}
$$

Or, d'après l'inégalité de Cauchy-Schwarz $^{(94)}$ , on a 

$$
\begin{array}{l} \int_ {a} ^ {b} (f (x) - g (x)) \times (g (x) - h (x)) \mathrm{d} x \leqslant \left(\int_ {a} ^ {b} (f (x) - g (x)) ^ {2} \mathrm{d} x\right) ^ {\frac {1}{2}} \\ \times \left(\int_ {a} ^ {b} (g (x) - h (x)) ^ {2} \mathrm{d} x\right) ^ {\frac {1}{2}} = d _ {2} (f, g) d _ {2} (g, h). \end{array}
$$

On en déduit que : 

$$
d _ {2} (f, h) ^ {2} \leqslant d _ {2} (f, g) ^ {2} + d _ {2} (g, h) ^ {2} + 2 d _ {2} (f, g) d _ {2} (g, h) = \left(d _ {2} (f, g) + d _ {2} (g, h)\right) ^ {2},
$$

autrement dit que: $d_{2}(f,h)\leqslant d_{2}(f,g) + d_{2}(g,h)$ . 

## SOLUTION DE L'EXERCICE 7.4

1 - La série $\sum_{n} v_{n}$ de terme général $v_{n} = \frac{1}{2^{n}} \frac{|u_{n}|}{1 + |u_{n}|}$ est une série à termes positifs. Pour tout $n \in \mathbb{N}$ , on a $|u_{n}| \leqslant |u_{n}| + 1$ donc $v_{n} \leqslant \frac{1}{2^{n}}$ . Comme la série géométrique de raison $\frac{1}{2}$ converge, on déduit des critères de comparaison pour les séries à termes positifs (voir le théorème 1.2 p. 14) que la série $\sum_{n} v_{n}$ converge. 

2 - Vérifions que $d$ satisfait aux quatre conditions de la définition 7.1. 

- Soit $((u_n)_n, (v_n)_n) \in S(\mathbb{K})^2$ . On a clairement, compte tenu des propriétés de la valeur absolue dans le cas où $\mathbb{K} = \mathbb{R}$ ou du module dans le cas où $\mathbb{K} = \mathbb{C}$ , 

$$
d ((u _ {n}) _ {n}, (v _ {n}) _ {n}) \geqslant 0 \quad \text { et } \quad d ((u _ {n}) _ {n}, (v _ {n}) _ {n}) = d ((v _ {n}) _ {n}, (u _ {n}) _ {n}).
$$

- Par ailleurs $d((u_n)_n, (v_n)_n) = 0$ si et seulement si pour tout $n \in \mathbb{N}$ on a $\frac{1}{2^n} \frac{|u_n - v_n|}{1 + |u_n - v_n|} = 0$ . Il est évident que si les deux suites $(u_n)_n$ et $(v_n)_n$ sont égales alors pour tout $n \in \mathbb{N}$ on a $\frac{1}{2^n} \frac{|u_n - v_n|}{1 + |u_n - v_n|} = 0$ . Inversement, Comme $2^n (1 + |u_n - v_n|) > 0$ , la relation $\frac{1}{2^n} \frac{|u_n - v_n|}{1 + |u_n - v_n|} = 0$ pour tout $n \in \mathbb{N}$ ne peut avoir lieu que si $|u_n - v_n| = 0$ i.e. si $u_n = v_n$ . On en conclut que $d((u_n)_n, (v_n)_n) = 0$ si et seulement si les deux suites $(u_n)_n$ et $(v_n)_n$ sont égales. 

- Reste à établir la première inégalité triangulaire pour $d$ . L'application $\phi : x \in \mathbb{R}^{+} \mapsto \frac{x}{1 + x}$ est continue et dérivable de dérivée l'application $x \in \mathbb{R}^{+} \mapsto \frac{1}{(1 + x)^{2}}$ qui est strictement positive. L'application $\phi$ est donc strictement croissante, ce qui implique que si $(x, y) \in \mathbb{R}^{+} \times \mathbb{R}^{+}$ vérifie $x \leqslant y$ alors 

$$
\phi (x) = \frac {x}{1 + x} \leqslant \phi (y) = \frac {y}{1 + y}.
$$

Soient $(u_n)_n$ , $(v_n)_n$ et $(w_n)_n$ trois suites numériques. Pour tout $n \in \mathbb{N}$ , on a: $|u_n - v_n| \leqslant |u_n - w_n| + |w_n - v_n|$ . En appliquant la relation précédente avec $x = |u_n - v_n|$ et $y = |u_n - w_n| + |w_n - v_n|$ , on obtient: 

$$
\begin{array}{r l} & {\frac {| u _ {n} - v _ {n} |}{1 + | u _ {n} - v _ {n} |} \leqslant \frac {| u _ {n} - w _ {n} | + | w _ {n} - v _ {n} |}{1 + | u _ {n} - w _ {n} | + | w _ {n} - v _ {n} |}} \\ & {\qquad = \frac {| u _ {n} - w _ {n} |}{1 + | u _ {n} - w _ {n} | + | w _ {n} - v _ {n} |} + \frac {| w _ {n} - v _ {n} |}{1 + | u _ {n} - w _ {n} | + | w _ {n} - v _ {n} |}.} \end{array}
$$

Mais 

$$
\begin{array}{l} {1 + | u _ {n} - w _ {n} | + | w _ {n} - v _ {n} | \geqslant 1 + | u _ {n} - w _ {n} |,} \\ {1 + | u _ {n} - w _ {n} | + | w _ {n} - v _ {n} | \geqslant 1 + | w _ {n} - v _ {n} |} \end{array}
$$

donc 

$$
\frac {\left| u _ {n} - w _ {n} \right|}{1 + \left| u _ {n} - w _ {n} \right| + \left| w _ {n} - v _ {n} \right|} \leqslant \frac {\left| u _ {n} - w _ {n} \right|}{1 + \left| u _ {n} - w _ {n} \right|}
$$

et 

$$
\frac {\left| w _ {n} - v _ {n} \right|}{1 + \left| u _ {n} - w _ {n} \right| + \left| w _ {n} - v _ {n} \right|} \leqslant \frac {\left| w _ {n} - v _ {n} \right|}{1 + \left| w _ {n} - v _ {n} \right|}.
$$

On en déduit que pour tout $n \in \mathbb{N}$ 

$$
\frac {1}{2 ^ {n}} \frac {| u _ {n} - v _ {n} |}{1 + | u _ {n} - v _ {n} |} \leqslant \frac {1}{2 ^ {n}} \frac {| u _ {n} - w _ {n} |}{1 + | u _ {n} - w _ {n} |} + \frac {1}{2 ^ {n}} \frac {| w _ {n} - v _ {n} |}{1 + | w _ {n} - v _ {n} |}
$$

et par conséquent, en sommant sur $n \in \mathbb{N}$ , que 

$$
\begin{array}{l l l} d ((u _ {n}) _ {n}, (v _ {n}) _ {n}) & = & \sum_ {n = 0} ^ {+ \infty} \frac {1}{2 ^ {n}} \frac {| u _ {n} - v _ {n} |}{1 + | u _ {n} - v _ {n} |} \\ & \leqslant & \sum_ {n = 0} ^ {+ \infty} \frac {1}{2 ^ {n}} \frac {| u _ {n} - w _ {n} |}{1 + | u _ {n} - w _ {n} |} + \sum_ {n = 0} ^ {+ \infty} \frac {1}{2 ^ {n}} \frac {| w _ {n} - v _ {n} |}{1 + | w _ {n} - v _ {n} |} \\ & = & d ((u _ {n}) _ {n}, (w _ {n}) _ {n}) + d ((w _ {n}) _ {n}, (v _ {n}) _ {n}). \end{array}
$$

## SOLUTION DE L'EXERCICE 7.5

La vérification du fait que $d$ définit bien une distance sur $\mathbb{R}^{3}$ est très semblable à ce qui a été fait dans le preuve de la proposition 7.2. Montrons l'équivalence des deux distances. On a 

$$
d ^ {2} (x, y) = \left(x _ {1} - y _ {1}\right) ^ {2} + \left(x _ {2} - y _ {2}\right) ^ {2} + \underbrace {2 \left| x _ {1} - y _ {1} \right| \left| x _ {2} - y _ {2} \right|} _ {\geqslant 0} + \left(x _ {3} - y _ {3}\right) ^ {2},
$$

donc $d(x,y) \geqslant d_2(x,y)$ . Par ailleurs la relation $2ab \leqslant a^2 + b^2$ indique que 

$$
d ^ {2} (x, y) \leqslant 2 (x _ {1} - y _ {1}) ^ {2} + 2 (x _ {2} - y _ {2}) ^ {2} + (x _ {3} - y _ {3}) ^ {2} \leqslant 2 d _ {2} ^ {2} (x, y).
$$

Les deux distances $d$ et $d_{2}$ sont donc équivalentes avec $d_{2} \leqslant d \leqslant \sqrt{2} d_{2}$ . 

## SOLUTION DE L'EXERCICE 7.6

1 - Montrons que $\widetilde{N}:\mathbf{x}\in E\mapsto aN(\mathbf{x})$ vérifie les 4 conditions de la définition 7.3. 

i) Pour tout $\mathbf{x} \in E$ on a $\widetilde{N}(\mathbf{x}) = aN(\mathbf{x}) \geqslant 0$ car $a > 0$ et $N(\mathbf{x}) \geqslant 0$ puisque $N$ est une norme. 

ii) Pour tout $\mathbf{x} \in E$ on a $\tilde{N}(\mathbf{x}) = 0 \Leftrightarrow aN(\mathbf{x}) = 0 \Leftrightarrow N(\mathbf{x}) = 0$ car $a > 0$ . Or $N$ étant une norme $N(\mathbf{x}) = 0 \Leftrightarrow \mathbf{x} = 0$ . 

iii) Pour tout $\mathbf{x} \in E$ et pour tout $\lambda \in \mathbb{K}$ on a $\widetilde{N}(\lambda\mathbf{x}) = aN(\lambda\mathbf{x}) = a|\lambda|N(\mathbf{x})$ car $N$ est une norme. On a donc $\widetilde{N}(\lambda\mathbf{x}) = |\lambda|(aN(\mathbf{x})) = |\lambda|\widetilde{N}(\mathbf{x})$ . 

iv) Pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ on a $\widetilde{N} (\mathbf{x} + \mathbf{y}) = aN(\mathbf{x} + \mathbf{y})\leqslant a(N(\mathbf{x}) + N(\mathbf{y}))$ en utilisant la quatrième condition de la définition 7.3 pour $N$ . On en déduit que $\widetilde{N} (\mathbf{x} + \mathbf{y})\leqslant aN(\mathbf{x}) + aN(\mathbf{y}) = \widetilde{N} (\mathbf{x}) + \widetilde{N} (\mathbf{y}).$ 

2 - Montrons que $N: \mathbf{x} \in E \mapsto a N_1(\mathbf{x}) + b N_2(\mathbf{x})$ est une norme sur $E$ . 

i) Pour tout $\mathbf{x} \in E$ , $N(\mathbf{x}) = a N_1(\mathbf{x}) + b N_2(\mathbf{x}) \geqslant 0$ car $a > 0, b > 0$ et $N_1(\mathbf{x}) \geqslant 0, N_2(\mathbf{x}) \geqslant 0$ puisque $N_1$ et $N_2$ sont deux normes. 

ii) La somme de deux réels positifs étant nulle si et seulement si ces deux réels sont nuls, on a $N(\mathbf{x}) = 0$ si et seulement si $aN_{1}(\mathbf{x}) = 0$ et $bN_{2}(\mathbf{x}) = 0$ . Comme $a \neq 0$ et $b \neq 0$ ceci équivaut encore à $N_{1}(\mathbf{x}) = N_{2}(\mathbf{x}) = 0$ . Puisque $N_{1}$ et $N_{2}$ sont des normes, cette relation équivaut à $\mathbf{x} = \mathbf{0}$ . 

iii) Pour tout $\mathbf{x} \in E$ et pour tout $\lambda \in \mathbb{K}$ on a 

$$
N (\lambda \mathbf {x}) = a N _ {1} (\lambda \mathbf {x}) + b N _ {2} (\lambda \mathbf {x}) = a | \lambda | N _ {1} (\mathbf {x}) + b | \lambda | N _ {2} (\mathbf {x}) = | \lambda | N (\mathbf {x}).
$$

iv) Pour tout $(\mathbf{x},\mathbf{y})\in E^2$ on a 

$$
\begin{array}{r c l} N (\mathbf {x} + \mathbf {y}) & = & a   N _ {1} (\mathbf {x} + \mathbf {y}) + b   N _ {2} (\mathbf {x} + \mathbf {y}) \\ & \leqslant & a   (N _ {1} (\mathbf {x}) + N _ {2} (\mathbf {y})) + b   (N _ {2} (\mathbf {x}) + N _ {2} (\mathbf {y})) \\ & = & \underbrace {a   N _ {1} (\mathbf {x}) + b   N _ {2} (\mathbf {x})} _ {= N (\mathbf {x})} + \underbrace {a   N _ {1} (\mathbf {y}) + b   N _ {2} (\mathbf {y})} _ {= N (\mathbf {y})}. \end{array}
$$

On en déduit que $N(\mathbf{x} + \mathbf{y}) \leqslant N(\mathbf{x}) + N(\mathbf{y})$ . 

## SOLUTION DE L'EXERCICE 7.7

1 - Montrons que l'application $N: \mathbf{x} \in \mathbb{K}^{n} \mapsto \|A\mathbf{x}\|$ est une semi-norme sur $\mathbb{K}^{n}$ . Comme $\|\cdot\|$ est une norme, pour tout $\mathbf{x} \in \mathbb{K}^{n}$ on a $N(\mathbf{x}) \geqslant 0$ . De plus, pour tout $\mathbf{x} \in \mathbb{K}^{n}$ et pour tout $\lambda \in \mathbb{K}$ , on a 

$$
N (\lambda \cdot \mathbf {x}) = \| \mathrm{A} (\lambda \cdot \mathbf {x}) \| = \| \lambda \mathrm{A} \mathbf {x} \|.
$$

Comme $\| \cdot \|$ est une norme, $\| \lambda A\mathbf{x}\| = |\lambda | \| A\mathbf{x}\| = |\lambda | N(\mathbf{x})$ , ce qui permet de conclure que $N(\lambda \cdot \mathbf{x}) = |\lambda | N(\mathbf{x})$ . Reste à établir l'inégalité triangulaire. Pour tout $(\mathbf{x},\mathbf{y}) \in E^2$ on a 

$$
N (\mathbf {x} + \mathbf {y}) = \| A (\mathbf {x} + \mathbf {y}) \| = \| A \mathbf {x} + A \mathbf {y} \|.
$$

Comme $\| \cdot \|$ est une norme, $\| A\mathbf{x} + A\mathbf{y}\| \leqslant \| A\mathbf{x}\| +\| A\mathbf{y}\| = N(\mathbf{x}) + N(\mathbf{y})$ . On a donc $N(\mathbf{x} + \mathbf{y})\leqslant N(\mathbf{x}) + N(\mathbf{y})$ et on peut conclure que $N$ est une semi-norme sur $\mathbb{K}^n$ 

2 - a) L'application N n'est pas une norme puisque, par exemple, en prenant pour A la matrice dont tous les coefficients sont nuls sauf les coefficients diagonaux de position 2 à n qui valent 1, i.e. en prenant 

$$
\mathbf {A} = \left( \begin{array}{c c c c c} 0 & 0 & 0 & & 0 \\ 0 & 1 & 0 & & 0 \\ \vdots & & \ddots & & \vdots \\ 0 & & 0 & 1 & 0 \\ 0 & & 0 & 0 & 1 \end{array} \right) \quad \text {et} \quad \mathbf {x} = \left( \begin{array}{c} 1 \\ 0 \\ \vdots \\ 0 \\ 0 \end{array} \right)
$$

on obtient A x = 0. On a donc $N(\mathbf{x}) = 0$ mais $x \neq 0$ . 

b) Comme $\| \cdot \|$ est une norme, pour tous $A\in \mathcal{M}_n(\mathbb{K})$ et $\mathbf{x}\in \mathbb{K}^n$ on a 

$$
N (\mathbf {x}) = 0 \quad \Longleftrightarrow \quad \| A \mathbf {x} \| = 0 \quad \Longleftrightarrow \quad A \mathbf {x} = \mathbf {0}.
$$

L'application $N$ sera une norme si $\mathbf{A}\mathbf{x}=0\Leftrightarrow\mathbf{x}=\mathbf{0}$ . Or $\mathbf{A}\mathbf{x}$ signifie que $\mathbf{x}$ appartient au noyau de A. Donc pour que l'on ait obligatoirement $\mathbf{x}=\mathbf{0}$ , il faut que $\operatorname{Ker}(\mathbf{A})$ soit égal à $\{\mathbf{0}\}$ . Cette condition équivaut $^{(95)}$ à ce que A soit une matrice inversible. 

En conclusion, l'application $N: \mathbf{x} \in \mathbb{K}^{n} \mapsto \| \mathbf{A} \mathbf{x}\|$ est une norme sur $\mathbb{K}^{n}$ si et seulement si A est une matrice invertible. 

## SOLUTION DE L'EXERCICE 7.8

1 - a) L'application $N_{1}$ est clairement à valeurs positives. Il est par ailleurs immédiat, d'après la définition de l'application $N_{1}$ , que d'une part $N_{1}(A)=0$ si et seulement si A est la matrice nulle et que d'autre part pour tout $\lambda\in\mathbb{K}$ on a $N_{1}(\lambda A)=|\lambda| N_{1}(A)$ . Soient $A=(a_{ij})_{i,j}$ et $B=(b_{ij})_{i,j}$ deux matrices de $\mathcal{M}_{m,n}(\mathbb{K})$ ; on a 

$$
N _ {1} (\mathrm{A} + \mathrm{B}) = \max _ {1 \leqslant j \leqslant m} \left(\sum_ {i = 1} ^ {n} | a _ {i j} + b _ {i j} |\right).
$$

Pour tout $(i,j)\in \mathbb{N}^2$ on a $|a_{ij} + b_{ij}|\leqslant |a_{ij}| + |b_{ij}|$ et par conséquent 

$$
\gamma_ {j} = \sum_ {i = 1} ^ {n} | a _ {i j} + b _ {i j} | \leqslant \sum_ {i = 1} ^ {n} (| a _ {i j} | + | b _ {i j} |) = \underbrace {\sum_ {i = 1} ^ {n} | a _ {i j} |} _ {= \alpha_ {j}} + \underbrace {\sum_ {i = 1} ^ {n} | b _ {i j} |} _ {= \beta_ {j}}.
$$

On peut remarquer que: $\max_{1\leqslant j\leqslant m}(\alpha_j + \beta_j)\leqslant \max_{1\leqslant j\leqslant m}\alpha_j + \max_{1\leqslant j\leqslant m}\beta_j$ , ce qui entraîne que : 

$$
\begin{array}{r c l} N _ {1} (\mathrm{A+B}) & = & \max _ {1 \leqslant j \leqslant m} \sum_ {i = 1} ^ {n} | a _ {i j} + b _ {i j} | \\ & \leqslant & \max _ {1 \leqslant j \leqslant m} \sum_ {i = 1} ^ {n} | a _ {i j} | + \max _ {1 \leqslant j \leqslant m} \sum_ {i = 1} ^ {n} | b _ {i j} | = N _ {1} (\mathrm{A}) + N _ {1} (\mathrm{B}). \end{array}
$$

On en déduit que $N_{1}(\mathbf{A}+\mathbf{B})\leqslant N_{1}(\mathbf{A})+N_{1}(\mathbf{B})$ . On a donc établi que l'application $N_{1}$ est une norme sur $\mathcal{M}_{n}(\mathbb{K})$ . 

b) Pour montrer que $N_{\infty}$ est une norme sur $\mathcal{M}_n(\mathbb{K})$ , on peut remarquer que pour tout $A \in \mathcal{M}_n(\mathbb{K})$ on a $N_{\infty}(A) = N_1(A^T)$ . On en déduit que $N_{\infty}$ est bien à valeurs positives et que $N_{\infty}(A) = 0$ si et seulement si $A^T$ est la matrice nulle autrement dit si et seulement $A = 0$ . Par ailleurs, pour tout $\lambda \in \mathbb{K}$ on a $N_{\infty}(\lambda A) = N_1(\lambda A^T) = |\lambda| N_1(A^T) = |\lambda| N_{\infty}(A)$ . Enfin, pour toutes matrices $A$ et $B$ de $\mathcal{M}_{m,n}(\mathbb{K})$ on a 

$$
\begin{array}{r c l} N _ {\infty} (\mathbf {A} + \mathbf {B}) & = & N _ {1} ((\mathbf {A} + \mathbf {B}) ^ {T}) = N _ {1} (\mathbf {A} ^ {T} + \mathbf {B} ^ {T}) \\ & \leqslant & N _ {1} (\mathbf {A} ^ {T}) + N _ {1} (\mathbf {B} ^ {T}) = N _ {\infty} (\mathbf {A}) + N _ {\infty} (\mathbf {B}). \end{array}
$$

2 - Soient $\mathrm{A} = (a_{ij})_{1 \leqslant i \leqslant n, 1 \leqslant j \leqslant m}$ et $\mathrm{B} = (b_{ij})_{1 \leqslant i \leqslant n, 1 \leqslant j \leqslant m}$ deux matrices de $\mathcal{M}_{m,n}(\mathbb{K})$ et $\mathrm{C} = \mathrm{A} \times \mathrm{B}$ . Les coefficients $c_{ij}, (i,j) \in \{1, \dots, n\}^2$ de la matrice C sont données par $^{(96)}: c_{ij} = \sum_{k=1}^{n} a_{ik} b_{kj}$ . On a $N_s(\mathrm{A} \times \mathrm{B})^2 = \sum_{i=1}^{n} \sum_{j=1}^{n} |c_{ij}|^2$ et d'après l'inégalité de Cauchy-Schwarz $^{(97)}$ , 

$$
\left| c _ {i j} \right| ^ {2} = \left| \sum_ {k = 1} ^ {n} a _ {i k} b _ {k j} \right| ^ {2} \leqslant \left(\sum_ {k = 1} ^ {n} \left| a _ {i k} \right| ^ {2}\right) \times \left(\sum_ {k = 1} ^ {n} \left| b _ {k j} \right| ^ {2}\right).
$$

On en déduit que 

$$
\begin{array}{l l} N _ {s} (A \times B) ^ {2} & \leqslant \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} \underbrace {\left(\sum_ {k = 1} ^ {n} | a _ {i k} | ^ {2}\right)} _ {\text { indépendant   de } j} \left(\sum_ {k = 1} ^ {n} | b _ {k j} | ^ {2}\right) \\ & = \left(\sum_ {i = 1} ^ {n} \sum_ {k = 1} ^ {n} | a _ {i k} | ^ {2}\right) \left(\sum_ {j = 1} ^ {n} \sum_ {k = 1} ^ {n} | b _ {k j} | ^ {2}\right) = N _ {s} (A) ^ {2} N _ {s} (B) ^ {2}. \end{array}
$$

## SOLUTION DE L'EXERCICE 7.9

1 - Soit $x$ un élément quelconque de $A$ ; pour tout $r \in \mathbb{R}_+^*$ le point $x$ appartient à $B(x, r)$ et il appartient $A$ ; on a donc $x \in \overline{A}$ . On en déduit que $A \subset \overline{A}$ . Il n'y a toutefois pas égalité de ces ensembles car par exemple dans $\mathbb{R}$ muni de la distance usuelle, l'ensemble $A = [0, 1[$ a pour adhérence $[0, 1]$ donc $A \neq \overline{A}$ . 

2 - a) Montrons que si $A$ est fermé alors $\overline{A} \subset A$ ou compte tenu de la première question que $\overline{A} = A$ . Supposons que $A$ est fermé, autrement dit supposons que $\complement_E A$ est ouvert. Pour montrer que $\overline{A} \subset A$ , raisonnons par l'absurde et supposons que que cette inclusion n'a pas lieu : il existe donc un élément $x_0 \in \overline{A}$ qui n'appartient pas à $A$ (autrement dit qui appartient à $\complement_E A$ ). D'après la définition 7.9, puisque $x_0 \in \overline{A}$ 

$$
\forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in B (x _ {0}, r) \cap A.\tag{9}
$$

Comme par hypothèse l'ensemble $\mathbb{C}_E A$ est ouvert, il existe $r' \in \mathbb{R}_+^*$ tel que $B(x_0, r') \subset \mathbb{C}_E A$ . Cela constitue une contradiction avec l'assertion (9): il n'existe pas d'élément $y$ de l'ensemble $A$ dans la boule $B(x_0, r')$ . On en conclut que si $A$ est fermé alors $\overline{A} \subset A$ . 

b) Réciproquement, montrons que si $\overline{A} = A$ alors $A$ est fermé (autrement dit $\complement_E A$ est ouvert), ou, de manière équivalente $^{(98)}$ , montrons que si $\complement_E A$ n'est pas ouvert alors $\overline{A} \neq A$ . On a les équivalences suivantes : 

$$
\begin{array}{r l} \mathbb {C} _ {E} A \text {n'est pas ouvert} & \Longleftrightarrow \text {non} (\forall x \in \mathbb {C} _ {E} A \quad \exists r \in \mathbb {R} _ {+} ^ {*} \quad B (x, r) \subset \mathbb {C} _ {E} A) \\ & \Longleftrightarrow \text {non} (\forall x \in \mathbb {C} _ {E} A \quad \exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall y \in B (x, r) \quad y \in \mathbb {C} _ {E} A) \\ & \Longleftrightarrow \exists x \in \mathbb {C} _ {E} A \quad \forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in B (x, r) \quad y \notin \mathbb {C} _ {E} A \\ & \Longleftrightarrow \exists x \in \mathbb {C} _ {E} A \quad \forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in B (x, r) \quad y \in A \\ & \Longleftrightarrow \exists x \in \mathbb {C} _ {E} A \quad x \in \overline {{A}}. \end{array}
$$

Ainsi si $\complement_E A$ n'est pas ouvert alors il existe un élément $x$ appartenant à $\overline{A}$ mais pas à $A$ ; cela signifie que $\overline{A} \neq A$ . On en conclut que si $\overline{A} = A$ alors $A$ est fermé. On a donc établi l'équivalence, 

A est fermé si et seulement si $A = \overline{A}$ . 

## SOLUTION DE L'EXERCICE 7.10

Montrons que si $A$ et $B$ sont denses dans $E$ et si $A$ est ouvert alors $A \cap B$ est dense dans $E$ . D'après la définition 7.10, il s'agit de montrer que 

$$
\forall x \in E \quad \forall r \in \mathbb {R} _ {+} ^ {*} \quad \exists y \in (A \cap B) \quad d (x, y) <   r,\tag{10}
$$

Soit $x$ un élément de $E$ et $r$ un réel strictement positif; comme $A$ est dense dans $E$ , il existe $y \in A$ tel que $d(x, y) < r$ , i.e. tel que $y \in A \cap B(x, r)$ . Puisque $A$ et $B(x, r)$ sont des ouverts, $A \cap B(x, r)$ est un voisinage de $y$ (un ensemble ouvert est voisinage de chacun de ses points) et par conséquent, il existe un réel strictement positif $r'$ tel que $B(y, r') \subset A \cap B(x, r)$ . Or $B$ étant dense dans $E$ , il existe $y' \in B$ tel que $y' \in B(y, r')$ . Cet élément $y'$ appartient à $B$ et à $B(y, r')$ , donc à $B$ et à $A$ et à $B(x, r)$ . On a par conséquent $y' \in A \cap B$ et $d(x, y') < r$ . L'assertion (10) est démontrée et on peut conclure que si $A$ et $B$ sont denses dans $E$ et si $A$ est ouvert alors $A \cap B$ est dense dans $E$ . 

## SOLUTION DE L'EXERCICE 7.11

1 - a) Supposons que la suite $(f_n)_n$ converge uniformément vers $f \in \mathcal{C}^0([a, b], \mathbb{R})$ , autrement dit qu'elle converge vers $f$ pour la distance 

$$
d _ {\infty}: (f, g) \in \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \times \mathcal {C} ^ {0} ([ a, b ], \mathbb {R}) \longmapsto \sup _ {x \in [ a, b ]} | f (x) - g (x) |
$$

et montrons qu'elle converge vers $f$ pour la distance $d_{2}$ . Pour tout $n \in \mathbb{N}$ , on a 

$$
\begin{array}{l} d _ {2} (f _ {n}, f) ^ {2} = \int_ {a} ^ {b} \big (f _ {n} (x) - f (x) \big) ^ {2} \mathrm{d} x \leqslant \int_ {a} ^ {b} \Big (\sup _ {y \in [ a, b ]} | f _ {n} (y) - f (y) | \Big) ^ {2} \mathrm{d} x \\ = (b - a) d _ {\infty} (f _ {n}, f) ^ {2}. \end{array}
$$

On en déduit que pour tout $n \in \mathbb{N}$ , on $\mathrm{a}0 \leqslant d_2(f_n, f) \leqslant \sqrt{b - a} d_\infty(f_n, f)$ . Comme la suite $(f_n)_n$ converge uniformément vers $f \in \mathcal{C}^0([a, b], \mathbb{R})$ , on a $\lim_{n \to +\infty} d_\infty(f_n, f) = 0$ et le théorème d'encadrement permet de conclure que $\lim_{n \to +\infty} d_2(f_n, f) = 0$ , autrement dit que la suite $(f_n)_n$ converge vers $f$ dans $(\mathcal{C}^0([a, b], \mathbb{R}), d_2)$ . 

La réciproque est fausse. Considérons la suite de fonctions $(\phi_n)_n$ de terme général 

$$
\phi_ {n}: x \in [ 0, 1 ] \longmapsto \left\{ \begin{array}{c l} - n ^ {\frac {5}{2}} x + \sqrt {n} & \text {si} x \in [ 0, 1 / n ^ {2} ] \\ 0 & \text {si} x \in ] 1 / n ^ {2}, 1 ] \end{array} \right.
$$

Cette suite converge dans $(\mathcal{C}^0 ([a,b],\mathbb{R}),d_2)$ vers la fonction nulle car 

$$
\begin{array}{r l} & {d _ {2} (\phi_ {n}, 0) ^ {2} = \int_ {0} ^ {1} \phi_ {n} ^ {2} (x) \mathrm{d} x = \int_ {0} ^ {1 / n ^ {2}} \phi_ {n} ^ {2} (x) \mathrm{d} x = \int_ {0} ^ {1 / n ^ {2}} \left(- n ^ {\frac {5}{2}} x + \sqrt {n}\right) ^ {2} \mathrm{d} x} \\ & {\qquad = \left[ - \frac {1}{3 n ^ {\frac {5}{2}}} \left(- n ^ {\frac {5}{2}} x + \sqrt {n}\right) ^ {3} \right] _ {0} ^ {1 / n ^ {2}} = \frac {1}{3 n},} \end{array}
$$

donc $\lim_{n\to +\infty}d_2(\phi_n,0) = 0$ . Par contre, on a $d_{\infty}(\phi_n,\phi) = \sup_{x\in [0,1]}|\phi_n(x)| = \sqrt{n}$ et cette quantité ne tend pas vers 0 quand $n$ tend vers $+\infty$ . La suite $(\phi_n)_n$ ne converge donc pas vers la fonction nulle dans $(C^0 ([a,b],\mathbb{R}),d_\infty)$ . 

b) On a vu que la suite $(\phi_n)_n$ converge vers la fonction nulle dans $\mathcal{C}^0([0,1],\mathbb{R})$ pour la distance $d_2$ . Elle converge simplement vers la fonction nulle sur $]0,1]$ mais ne converge pas simplement en 0 puisque pour tout $n\in \mathbb{N}$ on a $\phi_n(0) = \sqrt{n}$ et la suite numérique réelle $(\sqrt{n})_n$ diverge. 

2 - Supposons que la suite $(f_n)_n$ converge vers $f$ dans $(\mathcal{C}^0([0,1],\mathbb{R}),d_2)$ ; on a 

$$
\lim _ {n \rightarrow + \infty} d _ {2} (f _ {n}, f) = \lim _ {n \rightarrow + \infty} \left(\int_ {a} ^ {b} \left(f _ {n} (x) - f (x)\right) ^ {2} \mathrm{d} x\right) ^ {1 / 2} = 0.
$$

En utilisant l'inégalité de Cauchy-Schwarz $^{(99)}$ , on obtient pour tout $n \in N$ , 

$$
\begin{array}{l} 0 \leqslant \left(\int_ {a} ^ {b} \big | f _ {n} (x) - f (x) \big |   \mathrm{d} x\right) ^ {2} \leqslant \int_ {a} ^ {b} 1   \mathrm{d} x \times \int_ {a} ^ {b} \big (f _ {n} (x) - f (x) \big) ^ {2}   \mathrm{d} x \\ = (b - a) d _ {2} ^ {2} (f _ {n}, f). \end{array}
$$

Le théorème d'encadrement permet de déduire de cette inégalité que $\lim_{n\to +\infty}d_1(f_n,f)$ , autrement dit que la suite $(f_n)_n$ converge vers $f$ dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),d_1)$ . 

La réciproque est fausse. Considérons la suite de fonctions $(\psi_n)_n$ de terme général 

$$
\psi_ {n}: x \in [ 0, 1 ] \longmapsto \left\{ \begin{array}{c l} - n ^ {\frac {3}{2}} x + \sqrt {n} & \text {si} x \in [ 0, 1 / n ] \\ 0 & \text {si} x \in ] 1 / n, 1 ] \end{array} \right.
$$

Cette suite converge dans $(\mathcal{C}^0 ([a,b],\mathbb{R}),d_1)$ vers la fonction nulle car 

$$
d _ {1} (\psi_ {n}, 0) = \int_ {0} ^ {1} | \psi_ {n} (x) | \mathrm{d} x = \frac {1}{2 \sqrt {n}},
$$

donc $\lim_{n\to +\infty}d_1(\psi_n,0) = 0$ . Par contre, on a 

$$
\begin{array}{r l} d _ {2} (\psi_ {n}, 0) ^ {2} & = \int_ {0} ^ {1} \psi_ {n} ^ {2} (x) \mathrm{d} x = \int_ {0} ^ {1 / n} \psi_ {n} ^ {2} (x) \mathrm{d} x = \int_ {0} ^ {1 / n} \left(- n ^ {\frac {3}{2}} x + \sqrt {n}\right) ^ {2} \mathrm{d} x \\ & = \left[ - \frac {1}{3 n ^ {\frac {3}{2}}} \left(- n ^ {\frac {3}{2}} x + \sqrt {n}\right) ^ {3} \right] _ {0} ^ {1 / n} = \frac {1}{3}, \end{array}
$$

donc $\lim_{n\to+\infty}d_{2}(\psi_{n},\psi)\neq0$ , ce qui signifie que la suite $(\psi_{n})_{n}$ ne converge pas vers la fonction nulle dans $(\mathcal{C}^{0}([0,1],\mathbb{R}),d_{2})$ . 

## SOLUTION DE L'EXERCICE 7.12

1 - Pour montrer que la suite $(y_{n})_{n}$ est de Cauchy dans $(E,d)$ , il s'agit de d'établir l'assertion suivante : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N \implies d (y _ {n}, y _ {m}) \leqslant \varepsilon).\tag{11}
$$

Soit $\varepsilon$ un réel strictement positif et $m$ , $n$ deux entiers naturels; on a en vertu de l'inégalité triangulaire : 

$$
d (y _ {n}, y _ {m}) \leqslant d (y _ {n}, x _ {n}) + d (x _ {n}, x _ {m}) + d (x _ {m}, y _ {m}) \leqslant \frac {1}{n} + \frac {1}{m} + d (x _ {m}, y _ {m}).\tag{12}
$$

Par hypothèse, la suite $(x_{n})_{n}$ est de Cauchy dans $(E,d)$ donc 

$$
\exists N _ {1} \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad (n \geqslant m \geqslant N _ {1} \implies d (x _ {n}, x _ {m}) \leqslant \frac {1}{3} \varepsilon).
$$

Par ailleurs, la suite $(x_{n})_{n}$ de terme général $x_{n} = 1 / n$ converge dans $\mathbb{R}$ muni de la distance euclidienne vers 0, donc 

$$
\exists N _ {2} \in \mathbb {N} \quad \forall k \in \mathbb {N} \quad (k \geqslant N _ {2} \implies \frac {1}{k} \leqslant \frac {1}{3} \varepsilon).
$$

On en déduit que si $m$ et $n$ sont choisis tels que $n \geqslant m \geqslant N = \max(N_1, N_2)$ alors d'après (12) on a $d(y_n, y_m) \leqslant 3\frac{1}{3}\varepsilon = \varepsilon$ . On a donc établi l'assertion (11).
2 - Compte tenu du rôle identique joué par les suites $(x_n)_n$ et $(y_n)_n$ (elles sont toutes les deux des suites de Cauchy et l'hypothèse « $y_0 = x_0$ et pour tout $n \in \mathbb{N}^*$ on ait $d(x_n, y_n) \leqslant 1/n$ » donne le même rôle à $(x_n)_n$ et $(y_n)_n$ ), pour montrer que la suite $(x_n)_n$ converge vers $\ell$ dans $(E, d)$ si et seulement si la suite $(y_n)_n$ converge vers $\ell$ dans $(E, d)$ , il suffit de montrer que si la suite $(x_n)_n$ converge vers $\ell$ dans $(E, d)$ alors la suite $(y_n)_n$ converge vers $\ell$ dans $(E, d)$ . 

Pour tout $n \in N$ , compte tenu de l'inégalité triangulaire, on obtient 

$$
0 \leqslant d (y _ {n}, \ell) \leqslant d (y _ {n}, x _ {n}) + d (x _ {n}, \ell) \leqslant d (x _ {n}, \ell) + 1 / n.
$$

Si on suppose que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ , alors en vertu du théorème d'encadrement, on obtient $\lim_{n\to +\infty}d(y_n,\ell) = 0$ . Cela signifie que la suite $(y_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ . 

## SOLUTION DE L'EXERCICE 7.13

1 - Considérons une suite $(x_{n})_{n}$ de Cauchy dans $(E,d)$ et montrons que cette suite est bornée, i.e. montrons que $^{(100)}$ 

$$
\exists e \in E \quad \exists K \in \mathbb {R} ^ {+} \quad \forall n \in \mathbb {N} \quad d (x _ {n}, e) \leqslant K.
$$

D'après la définition 7.20 (on prend $\varepsilon = 1$ ), 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \quad ((n \geqslant N \text {   et   } m \geqslant N) \implies d (x _ {n}, x _ {m}) \leqslant 1).
$$

On en déduit en prenant $m = N$ que pour tout $n \in \mathbb{N}$ avec $n \geqslant N$ , 

$$
d (x _ {n}, x _ {0}) \leqslant d (x _ {0}, x _ {N}) + d (x _ {N}, x _ {n}) \leqslant d (x _ {0}, x _ {N}) + 1.
$$

Par ailleurs, pour $n \in \mathbb{N}$ avec $n < N$ on a 

$$
d (x _ {n}, x _ {0}) \leqslant M \quad \text {   où   } \quad M = \max _ {k = 1, \dots , N - 1} d (x _ {k}, x _ {0}).
$$

En posant $e = x_0$ et $K = \max(d(x_0, x_N) + 1, M)$ , on obtient que pour tout $n \in \mathbb{N}$ , $d(x_n, x_0) \leqslant K$ , ce qui signifie que la suite $(x_n)_n$ est bornée. 

2 - Soit $(x_{n})_{n}$ une suite de Cauchy dans $(E,d)$ possédant une sous-suite convergente. D'après la définition 7.20, 

$$
\begin{array}{l l} \forall \varepsilon_ {1} \in \mathbb {R} _ {+} ^ {*} & \exists N _ {1} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall m \in \mathbb {N} \\ & \big ((n \geqslant N _ {1} \text {et} m \geqslant N _ {1}) \implies d (x _ {n}, x _ {m}) \leqslant \varepsilon_ {1} \big). \end{array}\tag{13}
$$

Par hypothèse, la suite $(x_{n})_{n}$ possède une sous-suite $(x_{h(n)})_{n}$ qui converge. En désignant par $\ell\in E$ la limite de cette sous-suite, on a d'après la définition 7.16, 

$$
\forall \varepsilon_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {2} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N _ {2} \implies d (x _ {h (n)}, \ell) \leqslant \varepsilon_ {2}).\tag{14}
$$

Considérons un réel strictement positif $\varepsilon$ fixé et prenons $\varepsilon_1 = \varepsilon / 2$ dans (13) et $\varepsilon_2 = \varepsilon / 2$ dans (14). Pour tout $n \in \mathbb{N}$ avec $n \geqslant N$ où $N = \max\{N_1, N_2\}$ , on a $h(n) \geqslant n \geqslant N$ car $h$ est une exactrice. Par ailleurs, en utilisant la première inégalité triangulaire et les assertions (13) et (14), on obtient : 

$$
d (x _ {n}, \ell) \leqslant \underbrace {d (x _ {n} , x _ {h (n)})} _ {\leqslant \varepsilon / 2} + \underbrace {d (x _ {h (n)} , \ell)} _ {\leqslant \varepsilon / 2} \leqslant \varepsilon .
$$

On a donc montré que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies d (x _ {n}, \ell) \leqslant \varepsilon)
$$

autrement dit, que la suite $(x_{n})_{n}$ converge vers $\ell$ dans $(E,d)$ . 

## SOLUTION DE L'EXERCICE 7.14

Commençons par montrer que la suite $(f_n)_n$ est une suite de Cauchy dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\parallel \| _2)$ . Soient $\varepsilon$ un réel strictement positif fixé et $m,n$ deux entiers naturels tels que $n\geqslant m$ . On a 

$$
\begin{array}{l} d _ {2} (f _ {n}, f _ {m}) ^ {2} = \int_ {0} ^ {1} (f _ {n} (x) - f _ {m} (x)) ^ {2} \mathrm{d} x = \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{m}} (f _ {n} (x) - f _ {m} (x)) ^ {2} \mathrm{d} x \\ \qquad = \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{m}} f _ {m} (x) ^ {2} \mathrm{d} x + \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} f _ {n} (x) ^ {2} \mathrm{d} x - 2 \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} f _ {m} (x) f _ {n} (x) \mathrm{d} x \\ \qquad = m ^ {2} \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{m}} \left(x - \frac {1}{2} + \frac {1}{m}\right) ^ {2} \mathrm{d} x + n ^ {2} \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} \left(x - \frac {1}{2} + \frac {1}{n}\right) ^ {2} \mathrm{d} x \\ \qquad - 2 m n \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} \left(x - \frac {1}{2} + \frac {1}{m}\right) \left(x - \frac {1}{2} + \frac {1}{n}\right) \mathrm{d} x \\ \qquad = \frac {7}{3 n} + \frac {7}{3 m} - \frac {5 m + 9 n}{6 n ^ {2}} \leqslant \frac {1 4}{3 m}. \end{array}
$$

On en déduit que $d_2(f_n, f_m) \leqslant \varepsilon$ pour tout $(m, n) \in \mathbb{N}^2$ avec $n \geqslant m \geqslant N$ où $N = \operatorname{E}\left(\frac{14}{3\varepsilon^2}\right) + 1$ . 

La suite $(f_n)_n$ converge simplement sur $[0,1]$ vers l'application $f$ définie par $f(x) = 1$ si $x \in [0, \frac{1}{2}]$ et $f(x) = 0$ si $x \in ]\frac{1}{2}, 1]$ . L'application $f$ n'est pas continue sur $[0,1]$ ; toutefois, elle est Riemann-intégrable sur $[0,1]$ car elle est continue par morceaux. Pour tout $n \in \mathbb{N}$ , on a : 

$$
\| f _ {n} - f \| _ {2} ^ {2} = \int_ {0} ^ {1} (f _ {n} (t) - f (t)) ^ {2} \mathrm{d} t = n ^ {2} \int_ {\frac {1}{2}} ^ {\frac {1}{2} + \frac {1}{n}} \left(t - \frac {1}{2} + \frac {1}{n}\right) ^ {2} \mathrm{d} t = \frac {7}{3 n}
$$

ce qui implique que $\lim_{n\to +\infty}\| f_n - f\| _2 = 0$ . On en déduit que la suite $(f_n)_n$ converge dans $(\mathcal{RI}([0,1],\mathbb{R}),\| \cdot \| _2)$ vers $f$ . Comme $\mathcal{C}^0 ([0,1],\mathbb{R})$ est un sous-espace vectoriel de $\mathcal{RI}([0,1])$ , si $(f_n)_n$ convergeait dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _2)$ ce serait nécessairement vers $f$ . Puisque $f$ n'est pas continue sur $[0,1]$ , on en déduit que la suite $(f_n)_n$ ne converge pas dans $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _2)$ et par conséquent que $(\mathcal{C}^0 ([0,1],\mathbb{R}),\| \cdot \| _2)$ n'est pas un espace de Banach. 

## SOLUTION DE L'EXERCICE 7.15

1 - Remarquons que l'on a $N(f) = \|f\|_{\infty} + \|f'\|_{\infty}$ pour tout $f \in E$ . On en déduit que $N(f) \geqslant 0$ pour tout $f \in E$ . Par ailleurs, si $N(f) = 0$ alors $\|f\|_{\infty} = 0$ et $\|f'\|_{\infty} = 0$ . Comme $\| \cdot \|_{\infty}$ est une norme sur $\mathcal{C}^1([0,1],\mathbb{R})$ , il en résulte que $f = 0$ . De plus, le fait que $\| \cdot \|_{\infty}$ soit une norme implique que pour tout $(f,g) \in E^2$ et pour tout $\lambda \in \mathbb{R}$ , on a 

$$
N (\lambda f) = \| \lambda f \| _ {\infty} + \| (\lambda f) ^ {\prime} \| _ {\infty} = | \lambda | \| f \| _ {\infty} + | \lambda | \| f ^ {\prime} \| _ {\infty} = | \lambda | N (f);
$$

$$
\begin{array}{r l r} & & {N (f + g) = \| f + g \| _ {\infty} + \| (f + g) ^ {\prime} \| _ {\infty} = \| f + g \| _ {\infty} + \| f ^ {\prime} + g ^ {\prime} \| _ {\infty}} \\ & & {\leqslant \| f \| _ {\infty} + \| g \| _ {\infty} + \| f ^ {\prime} \| _ {\infty} + \| g ^ {\prime} \| _ {\infty} = N (f) + N (g).} \end{array}
$$

On en conclut que $N$ est bien une norme sur $E = \{f \in \mathcal{C}^1([0,1],\mathbb{R}) \mid f(0) = 0\}$ . 

2 - a) Considérons une suite de Cauchy $(f_n)_n$ dans $(E, N)$ ; on a : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \quad \big (m \geqslant n \geqslant N \Longrightarrow N (f _ {n} - f _ {m}) \leqslant \varepsilon \big),
$$

ce qui implique que 

$$
\begin{array}{l l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \\ & \left(m \geqslant n \geqslant N \Longrightarrow \sup _ {x \in [ 0, 1 ]} | f _ {n} (x) - f _ {m} (x) | \leqslant \varepsilon\right) \end{array}\tag{15}
$$

et que 

$$
\begin{array}{l l} \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} & \exists N \in \mathbb {N} \quad \forall (m, n) \in \mathbb {N} ^ {2} \\ & \big (m \geqslant n \geqslant N \Longrightarrow \sup _ {x \in [ 0, 1 ]} | f _ {n} ^ {\prime} (x) - f _ {m} ^ {\prime} (x) | \leqslant \varepsilon \big). \end{array}\tag{16}
$$

On déduit de l'assertion (15) que la suite $(f_n)_n$ est une suite de Cauchy dans $(\mathcal{C}^0([0,1],\mathbb{R}),\| \cdot \|_\infty)$ qui est complet donc que la suite $(f_n)_n$ converge vers un élément $f\in \mathcal{C}^0 ([0,1],\mathbb{R})$ pour la norme $\| \cdot \|_{\infty}$ . 

b) On déduit par ailleurs de l'assertion (16) que la suite $(f_n')_n$ est une suite de Cauchy dans $(\mathcal{C}^0([0,1],\mathbb{R}),\| \cdot \|_\infty)$ qui est complet donc que la suite $(f_n')_n$ converge vers un élément $g\in \mathcal{C}^0 ([0,1],\mathbb{R})$ pour la norme $\| \cdot \|_\infty$ . 

Pour montrer que $(E, N)$ est un espace vectoriel normé complet, il faut montrer que la suite $(f_n)_n$ converge pour la norme $N$ vers un élément de $E$ . Si on vérifie que $f' = g$ et que $f(0) = 0$ alors on pourra d'une part conclure à l'appartenance de $f$ à $E$ et d'autre part affirmer que la suite $(f_n)_n$ converge pour la norme $N$ car on a 

$$
N (f _ {n} - f) = \| f _ {n} - f \| _ {\infty} + \| f _ {n} ^ {\prime} - f ^ {\prime} \| _ {\infty}.
$$

Tout d'abord, la suite $(f_n)_n$ converge uniformément vers $f$ sur $[0,1]$ , donc en particulier la suite converge simplement en 0 vers $f(0)$ . Puisque pour tout $n \in \mathbb{N}$ on a $f_n(0) = 0$ , on en déduit que $f(0) = 0$ . Par ailleurs, les fonctions $f_n$ sont de classe $\mathcal{C}^1$ sur $[0,1]$ , la suite $(f_n)_n$ converge simplement en 0 et la suite $(f_n')_n$ converge uniformément sur $[0,1]$ . Il résulte du théorème 2.5 p. 92 que la fonction $f$ est de classe $\mathcal{C}^1$ sur $[0,1]$ et que $g = f'$ . 

## SOLUTION DE L'EXERCICE 7.16

1 - a) Montrons que l'application $N_{2}: f \in \mathcal{C}^{1}([a, b], \mathbb{R}) \mapsto \left(\int_{a}^{b} |f(t)|^{2} dt\right)^{\frac{1}{2}}$ est une norme sur $\mathcal{C}^{1}([a, b], \mathbb{R})$ . Cette application est clairement à valeurs positives. 

i) Si $f$ est l'application nulle sur $[a, b]$ , on a $N_2(f) = \left( \int_a^b 0^2 dt \right)^{\frac{1}{2}} = 0$ . Inversement, supposons que $f \in \mathcal{C}^1([a, b], \mathbb{R})$ soit telle que $N_2(f) = 0$ ; on a alors $\int_a^b |f(t)|^2 \, \mathrm{d}t = 0$ . Comme $f$ est continue sur $[a, b]$ , l'application $g: x \in [a, b] \mapsto |f(x)|^2$ est continue et à valeurs positives; la relation $\int_a^b |f(t)|^2 \, \mathrm{d}t = 0$ implique $^{(101)}$ alors que $g$ est l'application nulle. On en déduit que $f$ est elle-même l'application nulle. 

ii) Il résulte des propriétés de l'intégrale de Riemann que pour tout $f \in \mathcal{C}^{1}([a, b], \mathbb{R})$ et pour tout $\lambda \in \mathbb{R}$ on $a$ , 

$$
N _ {2} (\lambda f) = \left(\int_ {a} ^ {b} | \lambda f (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} = \left(\lambda^ {2} \int_ {a} ^ {b} | f (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} = | \lambda | N _ {2} (f).
$$

iii) Pour tout $(f,g)\in \mathcal{C}^1 ([a,b],\mathbb{R})\times \mathcal{C}^1 ([a,b],\mathbb{R})$ on a 

$$
N _ {2} (f + g) = \left(\int_ {a} ^ {b} | f (t) + g (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} \leqslant \left(\int_ {a} ^ {b} | f (t) | ^ {2} \mathrm{d} t + \int_ {a} ^ {b} | g (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}}
$$

En utilisant la relation $\sqrt{\alpha + \beta} \leqslant \sqrt{\alpha} + \sqrt{\beta}$ valable pour tout $(\alpha, \beta) \in \mathbb{R}_+ \times \mathbb{R}_+$ , on en déduit que 

$$
N _ {2} (f + g) \leqslant \left(\int_ {a} ^ {b} | f (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} + \left(\int_ {a} ^ {b} | g (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} = N _ {2} (f) + N _ {2} (g).
$$

b) Comme $N_{2}$ est une norme sur $\mathcal{C}^{1}([a,b],\mathbb{R})$ et que $E$ est un sous-espace vectoriel de $\mathcal{C}^{1}([a,b],\mathbb{R})$ , $N_{2}$ est aussi une norme sur $E$ . On peut remarquer qu'en ce qui concerne l'application $N_{2}^{\prime}$ , les conditions ii) et iii) ont une justification en tout point analogue. Intéressons-nous à la condition i). 

Si $f$ est l'application nulle sur $[a, b]$ , on a $N_2'(f) = \left( \int_a^b 0^2 dt \right)^{\frac{1}{2}} = 0$ . Inversement, supposons que $f \in \mathcal{C}^1([a, b], \mathbb{R})$ soit telle que $N_2'(f) = 0$ ; on a alors $\int_a^b |f'(t)|^2 \, \mathrm{d}t = 0$ . Comme $f'$ est continue sur $[a, b]$ , l'application $g: x \in [a, b] \mapsto |f'(x)|^2$ est continue et à valeurs positives; la relation $\int_a^b g(t) \, \mathrm{d}t = \int_a^b |f'(t)|^2 \, \mathrm{d}t = 0 \, \text{implique}^{(101)}$ alors que $g$ est l'application nulle. On en déduit que $f'$ est elle-même l'application nulle ce qui permet d'affirmer que $f$ est une application constante sur $[a, b]$ , mais pas nécessairement l'application nulle. 

2 - a) Pour montrer que $E$ est un espace vectoriel, il suffit $^{(102)}$ d'établir que $E$ est un sous-espace vectoriel de l'espace vectoriel $\mathcal{C}^{0}([a,b],\mathbb{R})$ . Pour cela il faut montrer $^{(103)}$ que $E$ est non vide et que pour tout $(\lambda,\mu)\in\mathbb{R}^{2}$ et pour tout $(f,g)\in E^{2}$ , la fonction $\lambda f+\mu g$ appartient à $E$ . 

L'ensemble $E$ est non vide puisque la fonction nulle appartient clairement à $E$ . De plus, si $(f,g)\in E^{2}$ alors $f(a)=g(a)=0$ et par conséquent pour tout $(\lambda,\mu)\in\mathbb{R}^{2}$ la fonction $\lambda f+\mu g\in\mathcal{C}^{0}([a,b],\mathbb{R})$ vérifie $\lambda f(a)+\mu g(a)=0$ ce qui permet d'affirmer que $\lambda f+\mu g$ appartient à $E$ . 

b) Pour montrer que $N_2'$ est une norme sur $E$ , reprenons notre raisonnement de la question 1-b. On a vu que la condition $N_2'(f) = 0$ impliquait que $f$ était une application constante sur $[a, b]$ . Si $f$ appartient à $E$ alors $f(a) = 0$ ce qui implique que la constante est 0 et l'application $f$ est l'application nulle. On en conclut que $N_2'$ est bien une norme sur $E$ . 

3 - a) Soit $f \in E$ ; pour tout $x \in [a, b]$ on a 

$$
f (x) = f (a) + \int_ {a} ^ {x} f ^ {\prime} (t) \mathrm{d} t = \int_ {a} ^ {x} f ^ {\prime} (t) \mathrm{d} t.
$$

On en déduit que 

$$
| f (x) | = \left| \int_ {a} ^ {x} f ^ {\prime} (t) \mathrm{d} t \right| \leqslant \int_ {a} ^ {x} | f ^ {\prime} (t) | \mathrm{d} t
$$

puis en utilisant l'inégalité de Cauchy-Schwarz $^{(104)}$ que 

$$
\begin{array}{r c l} \int_ {a} ^ {x} | f ^ {\prime} (t) | \mathrm{d} t & \leqslant & \left(\int_ {a} ^ {x} 1 ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} \times \left(\int_ {a} ^ {x} | f ^ {\prime} (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} \\ & = & \sqrt {x - a} \left(\int_ {a} ^ {x} | f ^ {\prime} (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} \leqslant \sqrt {x - a} \left(\int_ {a} ^ {b} | f ^ {\prime} (t) | ^ {2} \mathrm{d} t\right) ^ {\frac {1}{2}} \end{array}
$$

On a donc $|f(x)| \leqslant \sqrt{x - a} N_2'(f)$ . On en déduit alors que 

$$
\begin{array}{r c l} {N _ {2} (f) ^ {2}} & = & {\int_ {a} ^ {b} | f (x) | ^ {2} \mathrm{d} x \leqslant \int_ {a} ^ {b} (x - a) N _ {2} ^ {\prime} (f) ^ {2} \mathrm{d} x} \\ & = & {N _ {2} ^ {\prime} (f) ^ {2} \int_ {a} ^ {b} (x - a) \mathrm{d} x = \frac {(b - a) ^ {2}}{2} N _ {2} ^ {\prime} (f) ^ {2}.} \end{array}
$$

On en conclut que $N_{2}(f) \leqslant \frac{b - a}{\sqrt{2}} N_{2}'(f)$ . 

b) Pour montrer que les deux normes ne sont pas équivalentes, montrons que l'assertion « $\exists C \in R_{+}^{*} \quad \forall f \in E \quad N_{2}'(f) \leqslant CN_{2}(f)$ » est fausse. Il s'agit donc de montrer que $\forall C \in R_{+}^{*} \quad \exists f \in E \quad N_{2}'(f) > CN_{2}(f)$ . Considérons les fonctions puissances de la forme $f : x \in ]a, b] \mapsto (x - a)^{\alpha}$ pour $\alpha \in R^{+}$ prolongées par continuité en x = a en posant $f(a) = 0$ . Ces applications sont de classe $C^{\infty}$ sur $[a, b]$ et s'annulent en x = a, donc appartiennent à E. On a 

$$
\begin{array}{r c l} {N _ {2} (f) ^ {2}} & = & {\int_ {a} ^ {b} (t - a) ^ {2 \alpha} \mathrm{d} t = \frac {1}{2 \alpha + 1} \big [ (t - a) ^ {2 \alpha + 1} \big ] _ {a} ^ {b} = \frac {(b - a) ^ {2 \alpha + 1}}{2 \alpha + 1},} \\ {N _ {2} ^ {\prime} (f) ^ {2}} & = & {\int_ {a} ^ {b} \big (\alpha (t - a) ^ {\alpha - 1} \big) ^ {2} \mathrm{d} t = \alpha^ {2} \int_ {a} ^ {b} (t - a) ^ {2 \alpha - 2} \mathrm{d} t} \\ & = & {\alpha^ {2} \frac {1}{2 \alpha - 1} \big [ (t - a) ^ {2 \alpha - 1} \big ] _ {a} ^ {b} = \frac {\alpha^ {2} (b - a) ^ {2 \alpha - 1}}{2 \alpha - 1}.} \end{array}
$$

Pour $C \in \mathbb{R}_{+}^{*}$ fixé, on cherche à déterminer $\alpha$ tel que $N_{2}'(f) > CN_{2}(f)$ , c'est-à-dire tel que $N_{2}'(f)^{2} > C^{2}N_{2}(f)^{2}$ . Remarquons que 

$$
N _ {2} ^ {\prime} (f) ^ {2} > C ^ {2} N _ {2} (f) ^ {2} \quad \Longleftrightarrow \quad \frac {\alpha^ {2}}{2 \alpha - 1} > C ^ {2} \frac {(b - a) ^ {2}}{2 \alpha + 1}.
$$

Posons $\alpha = C(b - a)$ ; comme $2\alpha - 1 < 2\alpha + 1$ on a 

$$
\frac {\alpha^ {2}}{2 \alpha - 1} > \frac {\alpha^ {2}}{2 \alpha + 1} = \frac {C ^ {2} (b - a) ^ {2}}{2 \alpha - 1}.
$$

On en conclut que pour tout $C \in \mathbb{R}_{+}^{*}$ , l'application $f: x \in ]a, b] \mapsto (x - a)^{\alpha}$ où $\alpha = C(b - a)$ est telle que $N_{2}'(f) > CN_{2}(f)$ . Les deux normes ne sont donc pas équivalentes. 

## SOLUTION DE L'EXERCICE 7.17

1 - a) Comme la fonction puissance 3/2 est continue et dérivable sur $[0, +\infty[$ , l'application $f$ est continue et dérivable sur $[0, +\infty[$ . Pour tout $x \in [0, +\infty[$ , on a $f'(x) = \sqrt{x} - a$ . On en déduit le tableau de variation suivant pour $f$ : 

<table><tr><td>x</td><td>0</td><td colspan="3"><eq>a^{2}</eq></td><td>+∞</td></tr><tr><td>f&#x27;(x)</td><td>-a</td><td>-</td><td>0</td><td>+</td><td>+∞</td></tr><tr><td>f(x)</td><td><eq>\frac{a^{3}}{3}</eq></td><td></td><td></td><td></td><td>+∞</td></tr></table>

b) On déduit de la question précédente que pour tout $b \in \mathbb{R}^+$ , on a $f(b) \geqslant 0$ . Or, 

$$
f (b) \geqslant 0 \iff \frac {1}{3} a ^ {3} + \frac {2}{3} b ^ {\frac {3}{2}} - a b \geqslant 0 \iff a b \leqslant \frac {1}{3} a ^ {3} + \frac {2}{3} b ^ {\frac {3}{2}}.
$$

2 - a) Soient $\mathbf{u},\mathbf{v}\in\mathbb{R}^{n}$ tels que $N_{3}(\mathbf{u})=1$ et $N_{\frac{3}{2}}(\mathbf{v})=1$ ; en utilisant l'inégalité obtenue à la question précédente, on obtient 

$$
\begin{array}{r c l} \sum_ {k = 1} ^ {n} | u _ {k} v _ {k} | & = & \sum_ {k = 1} ^ {n} | u _ {k} | | v _ {k} | \leqslant \sum_ {k = 1} ^ {n} \left(\frac {1}{3} | u _ {k} | ^ {3} + \frac {2}{3} | v _ {k} | ^ {\frac {3}{2}}\right) \\ & = & \frac {1}{3} \sum_ {k = 1} ^ {n} | u _ {k} | ^ {3} + \frac {2}{3} \sum_ {k = 1} ^ {n} | v _ {k} | ^ {\frac {3}{2}} = \frac {1}{3} N _ {3} (\mathbf {u}) ^ {3} + \frac {2}{3} N _ {\frac {3}{2}} (\mathbf {v}) ^ {\frac {2}{3}} = \frac {1}{3} + \frac {2}{3} = 1. \end{array}
$$

b) Soient U et V deux vecteurs de $R^{n}$ supposés non nuls et 

$$
\mathbf {u} = \frac {1}{N _ {3} (\mathbf {U})} \mathbf {U} \quad \text { et } \quad \mathbf {v} = \frac {1}{N _ {\frac {3}{2}} (\mathbf {V})} \mathbf {V}.
$$

On a 

$$
\begin{array}{r c l} N _ {3} (\mathbf {u}) & = & N _ {3} \left(\frac {1}{N _ {3} (\mathbf {U})} \textbf {U}\right) = \left(\sum_ {k = 1} ^ {n} \frac {1}{N _ {3} (\mathbf {U}) ^ {3}} | U _ {k} | ^ {3}\right) ^ {\frac {1}{3}} \\ & = & \frac {1}{N _ {3} (\mathbf {U})} \left(\sum_ {k = 1} ^ {n} | U _ {k} | ^ {3}\right) ^ {\frac {1}{3}} = \frac {1}{N _ {3} (\mathbf {U})} N _ {3} (\mathbf {U}) = 1. \end{array}
$$

De même, on vérifie que $N_{\frac{3}{2}}(\mathbf{v}) = 1$ . On peut donc appliquer le résultat établi à la question précédente; on a 

$$
\sum_ {k = 1} ^ {n} | u _ {k} v _ {k} | = \sum_ {k = 1} ^ {n} \left| \frac {1}{N _ {3} (\mathbf {U})} U _ {k} \frac {1}{N _ {\frac {3}{2}} (\mathbf {V})} V _ {k} \right| = \frac {1}{N _ {3} (\mathbf {U})} \frac {1}{N _ {\frac {3}{2}} (\mathbf {V})} \sum_ {k = 1} ^ {n} | U _ {k} V _ {k} |.
$$

De la relation $|\sum_{k=1}^{n} u_k v_k| \leqslant 1$ on déduit que : 

$$
\sum_ {k = 1} ^ {n} \left| U _ {k} V _ {k} \right| \leqslant N _ {3} (\mathbf {U}) N _ {\frac {3}{2}} (\mathbf {V}).
$$

Si l'un des vecteurs $\mathbf{U}$ ou $\mathbf{V}$ est nul, la relation est encore vraie car on a dans ce cas: $\sum_{k=1}^{n}|U_k V_k| = 0$ et $N_3(\mathbf{U}) N_{\frac{3}{2}}(\mathbf{V}) = 0$ . 

3 - a) Soient $\mathbf{x} = (x_1, \ldots, x_n)$ et $\mathbf{y} = (y_1, \ldots, y_n)$ deux vecteurs de $\mathbb{R}^n$ ; on a $\mathbf{x} + \mathbf{y} = (x_1 + y_1, \ldots, x_n + y_n)$ et 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} = \sum_ {k = 1} ^ {n} | x _ {k} + y _ {k} | ^ {3} = \sum_ {k = 1} ^ {n} | x _ {k} + y _ {k} | | x _ {k} + y _ {k} | ^ {2}.
$$

Or, $|x_{k} + y_{k}| \leqslant |x_{k}| + |y_{k}|$ donc 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} \leqslant \sum_ {k = 1} ^ {n} | x _ {k} | | x _ {k} + y _ {k} | ^ {2} + \sum_ {k = 1} ^ {n} | y _ {k} | | x _ {k} + y _ {k} | ^ {2}.
$$

b) En désignant par z le vecteur de composantes $((x_{1}+y_{1})^{2},\ldots,(x_{n}+y_{n})^{2})$ , la relation précédente s'écrit 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} \leqslant \sum_ {k = 1} ^ {n} | x _ {k} | | z _ {k} | + \sum_ {k = 1} ^ {n} | y _ {k} | | z _ {k} |.
$$

On en déduit en utilisant la relation établie à la question 2 que : 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} \leqslant N _ {3} (\mathbf {x})   N _ {\frac {3}{2}} (\mathbf {z}) + N _ {3} (\mathbf {y})   N _ {\frac {3}{2}} (\mathbf {z}).
$$

$\mathrm{Or}, N_{\frac{3}{2}}(\mathbf{z}) = \left(\sum_{k=1}^{n}|(x_k + y_k)^2|^{\frac{3}{2}}\right)^{\frac{2}{3}} = \left(\sum_{k=1}^{n}|x_k + y_k|^3\right)^{\frac{2}{3}} = N_3(\mathbf{x} + \mathbf{y})^2,$ donc la relation précédente se réécrit 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) ^ {3} \leqslant N _ {3} (\mathbf {x} + \mathbf {y}) ^ {2} (N _ {3} (\mathbf {x}) + N _ {3} (\mathbf {y})).
$$

Si x + y n'est pas le vecteur nul, on en déduit en divisant par $N_{3}(\mathbf{x} + \mathbf{y})^{2}$ que 

$$
N _ {3} (\mathbf {x} + \mathbf {y}) \leqslant N _ {3} (\mathbf {x}) + N _ {3} (\mathbf {y}).
$$

Par ailleurs, la relation est encore vraie si $\mathbf{x} + \mathbf{y} = \mathbf{0}$ car on a alors $N_{3}(\mathbf{x} + \mathbf{y}) = 0$ et $N_{3}(\mathbf{x}) + N_{3}(\mathbf{y})\geqslant 0$ . 

4 - Montrons que l'application $N_{3}: \mathbf{x} \in \mathbb{R}^{n} \mapsto \left( \sum_{k=1}^{n} |x_{k}|^{3} \right)^{\frac{1}{3}}$ est une norme sur $\mathbb{R}^{n}$ . L'application $N_{3}$ est clairement à valeur positive et $N_{3}(\mathbf{x}) = 0$ si et seulement si pour tout $k \in \{1, \ldots, n\}$ on a $|x_{k}| = 0$ (on a une somme de termes positifs) autrement dit, si et seulement si $\mathbf{x}$ est le vecteur nul. Par ailleurs, pour tout $\lambda \in \mathbb{R}$ et pour tout $\mathbf{x} \in \mathbb{R}^{n}$ , on a 

$$
\begin{array}{r c l} N _ {3} (\lambda \mathbf {x}) & = & \left(\sum_ {k = 1} ^ {n} | \lambda x _ {k} | ^ {3}\right) ^ {\frac {1}{3}} = \left(\sum_ {k = 1} ^ {n} | \lambda | ^ {3}   | x _ {k} | ^ {3}\right) ^ {\frac {1}{3}} = \left(| \lambda | ^ {3}\right) ^ {\frac {1}{3}} \left(\sum_ {k = 1} ^ {n} | x _ {k} | ^ {3}\right) ^ {\frac {1}{3}} \\ & = & | \lambda |   N _ {3} (\mathbf {x}). \end{array}
$$

Enfin, le calcul effectué à la question précédente établit l'inégalité triangulaire : pour tous $\mathbf{x},\mathbf{y}\in\mathbb{R}^{n}$ on a $N_{3}(\mathbf{x}+\mathbf{y})\leqslant N_{3}(\mathbf{x})+N_{3}(\mathbf{y})$ . 

## Algèbre bilinéaire

La plupart des lois physiques, des modèles économiques, des processus biologiques sont décrits par des équations non linéaires. Une des façons les plus simples d'étudier de tels phénomènes est de les « linéariser » (c'est-à-dire de les approcher par des équations linéaires). La formule de Taylor $^{(1)}$ indique que l'on peut approcher une fonction de R dans R qui est régulière, au premier ordre par une fonction linéaire et au second ordre par une fonction « quadratique ». L'interprétation géométrique de ces approximations est la suivante : une courbe est approchée au premier ordre par sa tangente ; au second ordre, elle est approchée par une courbe qui s'appelle une « conique ». Les notions relevant de l'algèbre linéaire ont été introduits dans le chap. 9 du Cours de première année. Ce chapitre est consacré à l'algèbre bilinéaire. Outre les formes quadratiques, différentes notions relevant de l'algèbre bilinéaire seront présentées dans ce chapitre, dont celle de produit scalaire. L'algèbre bilinéaire est donc une porte naturelle vers les notions d'orthogonalité et d'espace euclidien. Sauf mention explicite du contraire, tous les espaces vectoriels considérés ici sont des espaces vectoriels réels, c'est-à-dire que le corps de base est R. 

## 8.1 Formes bilinéaires et formes quadratiques

## 8.1.1 Formes bilinéaires

Rappelons $^{(2)}$ qu'une application f entre deux R-espaces vectoriels E et F est qualifiée d'application linéaire lorsqu'elle vérifie l'assertion suivante : 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad f (\lambda \mathbf {x} + \mu \mathbf {y}) = \lambda f (\mathbf {x}) + \mu f (\mathbf {y}).
$$

Sur le même principe, une application $f$ « à deux variables » de $E \times E$ vers $F$ est appelée application bilinéaire si elle est linéaire par rapport à chacune de ces deux variables. Plus précisément, on a la définition suivante. 

DÉFINITION 8.1 Soient $E$ et $F$ deux $\mathbb{R}$ -espaces vectoriels. L'application 

$$
\begin{array}{r l} \varphi : E \times E & \longrightarrow F \\ (\mathbf {x}, \mathbf {y}) & \longmapsto \varphi (\mathbf {x}, \mathbf {y}) \end{array}
$$

est qualifiée d'application bilinéaire si 

$$
\begin{array}{r l} \forall (\mathbf {x}, \mathbf {y}, \mathbf {z}) \in E ^ {3} & \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \big (\varphi (\lambda \mathbf {x} + \mu \mathbf {y}, \mathbf {z}) = \lambda \varphi (\mathbf {x}, \mathbf {z}) + \mu \varphi (\mathbf {y}, \mathbf {z}) \\ & e t \quad \varphi (\mathbf {x}, \lambda \mathbf {y} + \mu \mathbf {z}) = \lambda \varphi (\mathbf {x}, \mathbf {y}) + \mu \varphi (\mathbf {x}, \mathbf {z}) \big). \end{array}
$$

Il découle de cette définition que si les vecteurs x et y s'expriment comme des combinaisons linéaires à coefficients réels d'éléments de E, i.e. si $x = \sum_{i=1}^{p} \lambda_i x_i$ et $y = \sum_{j=1}^{q} \mu_j y_j$ avec $\lambda_i$ et $\mu_j$ des réels et $x_i, y_i$ des éléments de E, alors on a 

$$
\begin{array}{c} \varphi (\mathbf {x}, \mathbf {y}) = \varphi (\sum_ {i = 1} ^ {p} \lambda_ {i} \mathbf {x} _ {i}, \mathbf {y}) = \sum_ {i = 1} ^ {p} \lambda_ {i} \varphi (\mathbf {x} _ {i}, \mathbf {y}) \\ = \sum_ {i = 1} ^ {p} \lambda_ {i} \varphi (\mathbf {x} _ {i}, \sum_ {j = 1} ^ {q} \mu_ {j} \mathbf {y} _ {j}) = \sum_ {i = 1} ^ {p} \sum_ {j = 1} ^ {q} \lambda_ {i} \mu_ {j} \varphi (\mathbf {x} _ {i}, \mathbf {y} _ {j}). \end{array}\tag{1}
$$

D'autre part, il résulte de la définition 8.1 que l'on a pour tout $\mathbf{x} \in E$ , 

$$
\varphi (\mathbf {x}, \mathbf {0} _ {E}) = \mathbf {0} _ {F} \quad \mathrm{et} \quad \varphi (\mathbf {0} _ {E}, \mathbf {x}) = \mathbf {0} _ {F}.
$$

## Structure d'espace vectoriel

On note $\mathcal{L}_2(E \times E, F)$ l'ensemble des applications bilinéaires de $E \times E$ dans $F$ . L'ensemble $\mathcal{L}_2(E \times E, F)$ possède une structure de $\mathbb{R}$ -espace vectoriel $^{(3)}$ : pour tout $(f, g) \in \mathcal{L}_2(E \times E, F)^2$ et pour tout $(\alpha, \beta) \in \mathbb{R}^2$ on a 

$$
\alpha \cdot f + \beta \cdot g \in \mathcal {L} _ {2} (E \times E, F).
$$

## Remarques

1. On appelle $^{(4)}$ « forme » toute application définie sur un espace vectoriel qui est à valeurs dans le corps de base de cet espace vectoriel. Ainsi, une forme bilinéaire sur le R-espace vectoriel E est une application bilinéaire f de $E \times E$ à valeurs dans R. 

2. Dans ce chapitre, le corps de base des espaces vectoriels est le corps des nombres réels R. Signalons toutefois qu'une théorie similaire à celle que nous présentons dans ce chapitre existe pour des espaces vectoriels sur des corps différents, comme par exemple le corps des nombres complexes. Dans le cas d'un C-espace vectoriel, l'analogue des formes bilinéaires de la définition 8.1 sont les formes « sesquilinéaires ». Une forme sesquilinéaire ψ sur un C-espace vectoriel E est une application de $E \times E$ dans C qui vérifie 

$$
\begin{array}{r l} \forall (\mathbf {x}, \mathbf {y}, \mathbf {z}) \in E ^ {3} & \forall (\lambda , \mu) \in \mathbb {C} ^ {2} \\ & \left(\varphi (\lambda \mathbf {x} + \mu \mathbf {y}, \mathbf {z}) = \overline {{\lambda}} \varphi (\mathbf {x}, \mathbf {z}) + \overline {{\mu}} \varphi (\mathbf {y}, \mathbf {z}) \right. \\ & \left. \text {et} \varphi (\mathbf {x}, \lambda \mathbf {y} + \mu \mathbf {z}) = \lambda \varphi (\mathbf {x}, \mathbf {y}) + \mu \varphi (\mathbf {x}, \mathbf {z})\right) \end{array}
$$

où $\overline{\lambda}$ et $\overline{\mu}$ désignent les complexes conjugués de $\lambda$ et $\mu$ respectivement. 

## Exemples

1. On vérifiera sans peine que l'application $\varphi : \mathbb{R}^3 \times \mathbb{R}^3 \to \mathbb{R}$ définie pour $\mathbf{x} = (x_1, x_2, x_3)$ et $\mathbf{y} = (y_1, y_2, y_3)$ par 

$$
\varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3}
$$

est une forme bilinéaire sur $E = R^{3}$ . 

2. Dans l'espace vectoriel $\mathbb{R}^4$ , l'application $\varphi : \mathbb{R}^4 \times \mathbb{R}^4 \to \mathbb{R}$ définie pour $\mathbf{x} = (x_1, x_2, x_3, x_4)$ et $\mathbf{y} = (y_1, y_2, y_3, y_4)$ par 

$$
\varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3} - c ^ {2} x _ {4} y _ {4}
$$

où c désigne un paramètre réel, est une forme bilinéaire. Cette forme bilinéaire qui intervient dans la théorie de la relativité est nommée forme de Lorentz $^{(5)}$ . 

3. Sur l'espace vectoriel $\mathcal{C}([0,1],\mathbb{R})$ des applications continues de $[0,1]$ dans $\mathbb{R}$ , l'application $\varphi : \mathcal{C}([0,1],\mathbb{R}) \times \mathcal{C}([0,1],\mathbb{R}) \to \mathbb{R}$ définie par 

$$
\varphi (f, g) = \int_ {0} ^ {1} f (t) g (t) \mathrm{d} t
$$

est une forme bilinéaire. Ce résultat découle des propriétés de linéarité de l'intégrale $^{(6)}$ . 

4. Sur l'espace vectoriel $\mathcal{M}_n(\mathbb{R})$ des matrices carrées de taille $n$ à coefficients réels, l'application $\varphi$ définie par 

$$
\varphi : (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {n} (\mathbb {R}) \times \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (^ {t} \mathrm{AB}) \in \mathbb {R}
$$

est une forme bilinéaire. Le résultat découle de la linéarité de l'application Trace $^{(7)}$ qui à une matrice de $\mathcal{M}_{n}(\mathbb{R})$ associe la somme de ses éléments diagonaux. 

## 8.1.2 Cas d'un espace vectoriel en dimension finie

## Rappel sur le lien entre les matrices et les applications linéaires

Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension $p$ muni d'une base $\mathcal{B}$ et $F$ un $\mathbb{R}$ -espace vectoriel de dimension $n$ muni d'une base $\mathcal{B}'$ . À une application linéaire $f$ de $E$ dans $F$ , on peut $^{(8)}$ associer une matrice relativement aux bases $\mathcal{B}$ et $\mathcal{B}'$ . C'est une matrice de taille $(n, p)$ à coefficients dans $\mathbb{R}$ dont la $j$ -ième colonne est constituée par les coordonnées de l'image du $j$ -ième vecteur de la base de départ $\mathcal{B}$ par rapport à la base d'arrivée $\mathcal{B}'$ . On la note 

$$
\operatorname{Mat} _ {\mathcal {B}, \mathcal {B} ^ {\prime}} (f)
$$

et on dit que la matrice $\operatorname{Mat}_{\mathcal{B},\mathcal{B}'}(f)$ représente $f$ dans les bases $\mathcal{B}$ et $\mathcal{B}'$ . En pratique, en notant $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_p)$ et $\mathcal{B}' = (\mathbf{e}_1', \ldots, \mathbf{e}_n')$ les deux bases, on a de façon symbolique 

$$
\operatorname{Mat} _ {\mathcal {B}, \mathcal {B} ^ {\prime}} (f) = \left( \begin{array}{c c c c} f (\boldsymbol {e} _ {1}) & f (\boldsymbol {e} _ {2}) & & f (\boldsymbol {e} _ {p}) \\ a _ {1 1} & a _ {1 2} & & a _ {1 p} \\ a _ {2 1} & a _ {2 2} & & a _ {2 p} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & & a _ {n p} \end{array} \right) \begin{array}{c} \boldsymbol {e} _ {1} ^ {\prime} \\ \boldsymbol {e} _ {2} ^ {\prime} \\ \vdots \\ \boldsymbol {e} _ {n} ^ {\prime} \end{array} .
$$

Cette identification entre les applications linéaires et les matrices permet d'utiliser toute une classe de résultats issue de l'algèbre matriciel. 

## Formes bilinéaires et matrices

Comme pour les applications linéaires, il est possible de représenter les formes bilinéaires par des matrices. Insistons sur le fait qu'une telle représentation n'est possible que pour des formes bilinéaires et non pour des applications bilinéaires à valeurs dans un espace vectoriel quelconque. 

Soit $E$ un $\mathbb{R}$ -espace vectoriel de dimension $n$ muni d'une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ . Considérons un couple $(\mathbf{x}, \mathbf{y}) \in E^2$ donné dans la base $\mathcal{B}$ par 

$$
\mathbf {x} = \sum_ {i = 1} ^ {n} x _ {i} \mathbf {e} _ {i} \quad \text { et } \quad \mathbf {y} = \sum_ {j = 1} ^ {n} y _ {j} \mathbf {e} _ {j}.
$$

La bilinéarité de $\varphi$ , voir la relation (1), entraîne que $\varphi(\mathbf{x},\mathbf{y})$ peut s'écrire sous la forme 

$$
\varphi (\mathbf {x}, \mathbf {y}) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} x _ {i} y _ {j} \varphi (\mathbf {e} _ {i}, \mathbf {e} _ {j}).\tag{2}
$$

Cela signifie que la connaissance des valeurs de $\varphi(\mathbf{e}_{i},\mathbf{e}_{j})$ pour tout couple $(i,j)\in\{1,\ldots n\}$ permet d'évaluer $\varphi(\mathbf{x},\mathbf{y})$ dès que l'on sait décomposer $\mathbf{x}$ et $\mathbf{y}$ dans la base $\mathcal{B}$ : une forme bilinéaire est déterminée par les valeurs $a_{ij} = \varphi(\mathbf{e}_i, \mathbf{e}_j)$ qu'elle prend sur une base de $E$ . 

DÉFINITION 8.2 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension $n$ muni d'une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ et $\varphi$ une forme bilinéaire sur $E$ . On appelle matrice de la forme bilinéaire $\varphi$ par rapport à la base $\mathcal{B}$ la matrice de $\mathcal{M}_n(\mathbb{R})$ dont les coefficients sont $\varphi(\mathbf{e}_i, \mathbf{e}_j)$ pour $(i, j) \in \{1, \ldots, n\}^2$ . On la note 

$$
\operatorname{Mat} _ {\mathcal {B}} (\varphi) = \left( \begin{array}{c c c c} \varphi (\mathbf {e} _ {2}, \mathbf {e} _ {1}) & \varphi (\mathbf {e} _ {2}, \mathbf {e} _ {2}) & & \varphi (\mathbf {e} _ {2}, \mathbf {e} _ {n}) \\ \vdots & \vdots & & \vdots \\ \varphi (\mathbf {e} _ {n}, \mathbf {e} _ {1}) & \varphi (\mathbf {e} _ {n}, \mathbf {e} _ {2}) & & \varphi (\mathbf {e} _ {n}, \mathbf {e} _ {n}) \end{array} \right)
$$

et on dit que la matrice $\mathrm{Mat}_{\mathcal{B}}(\varphi)$ représente $\varphi$ dans la base $\mathcal{B}$ . 

La relation (2) s'écrit matriciellement 

$$
\varphi (\mathbf {x}, \mathbf {y}) = ^ {t} \mathrm{XAY}\tag{3}
$$

où A = Mat$_{B}(\varphi)$ et où X et Y sont les matrices colonnes représentant x et y dans la base $B$ : 

$$
\mathrm{X} = \left( \begin{array}{c} x _ {1} \\ \vdots \\ x _ {n} \end{array} \right) \quad \text {et} \quad \mathrm{Y} = \left( \begin{array}{c} y _ {1} \\ \vdots \\ y _ {n} \end{array} \right).
$$

## Remarques

1. Inversement, toute matrice de $\mathcal{M}_n(\mathbb{R})$ définit une forme bilinéaire sur $E$ via la formule (3). 

2. L'application qui à une forme bilinéaire $\varphi$ associe sa matrice est un isomorphisme d'espaces vectoriels $^{(9)}$ entre l'espace vectoriel $\mathcal{L}_{2}(E\times E,\mathbb{R})$ et l'espace vectoriel $\mathcal{M}_{n}(\mathbb{R})$ . L'existence de cet isomorphisme permet d'affirmer que les dimensions du $\mathbb{R}$ -espace vectoriel $\mathcal{L}_{2}(E\times E,\mathbb{R})$ et du $\mathbb{R}$ -espace vectoriel $\mathcal{M}_{n}(\mathbb{R})$ sont les mêmes. Sachant que l'espace vectoriel $\mathcal{M}_{n}(\mathbb{R})$ est de dimension $n^{2}$ , on en déduit que $\dim_{\mathbb{R}}\mathcal{L}_{2}(E\times E,\mathbb{R})=n^{2}$ . 

## Exemples

1. Pour déterminer la matrice de la forme bilinéaire définie sur $\mathbb{R}^3$ par 

$$
\forall (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {3} \quad \varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3}
$$

dans la base canonique $^{(10)}$ de $R^{3}$ , on calcule les valeurs de $\varphi(\mathbf{e}_{i},\mathbf{e}_{j})$ pour tous les couples $(i,j)\in\{1,2,3\}^{2}$ . On a par exemple $\varphi(\mathbf{e}_{1},\mathbf{e}_{1})=1$ et $\varphi(\mathbf{e}_{1},\mathbf{e}_{2})=0$ . On obtient 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\mathrm{can}}} (\varphi) = \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

2. La forme de Lorentz définie sur $\mathbb{R}^4$ par 

$$
\varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3} - c ^ {2} x _ {4} y _ {4} \quad \text {   avec   } c \in \mathbb {R}
$$

admet pour matrice dans la base canonique de $\mathbb{R}^4$ 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\text {can}}} (\varphi) = \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & - c ^ {2} \end{array} \right).
$$

Exercice 8.1 Déterminer la matrice de l'application $\varphi$ définie sur l'espace vectoriel $\mathcal{M}_{2}(\mathbb{R})\times\mathcal{M}_{2}(\mathbb{R})$ par 

$$
\varphi : (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {2} (\mathbb {R}) \times \mathcal {M} _ {2} (\mathbb {R}) \longmapsto \operatorname{Tr} (^ {t} \mathrm{AB})
$$

par rapport à base canonique $^{(11)}$ de $\mathcal{M}_{2}(\mathbb{R})$ . 

Une matrice carré de taille n à coefficients réels peut représenter aussi bien une application linéaire entre deux espaces vectoriels de dimension n qu'une forme bilinéaire sur un espace de dimension n. On sera attentif à ne pas confondre ces deux notions (applications linéaires de E vers F et formes bilinéaires sur E) même si toutes les deux peuvent être représentées par le même objet mathématique : une matrice. 

## 8.1.3 Changement de base

Bien entendu, comme pour les applications linéaires, la notion de matrice représentant une forme bilinéaire dépend de la base choisie sur l'espace vectoriel E. Il est donc important de savoir comment est modifiée cette représentation lorsque l'on change de base. 

## Changement de base pour représenter une application linéaire

Commençons par effectuer quelques rappels concernant les applications linéaires. Considérons une application linéaire $f$ entre deux $\mathbb{R}$ -espaces vectoriels $E$ et $F$ . On munit $E$ des bases $\mathcal{B}$ et $\mathcal{B}'$ et $F$ des bases $\mathcal{C}$ et $\mathcal{C}'$ . On sait $^{(12)}$ que les deux matrices $\mathrm{M} = \mathrm{Mat}_{\mathcal{B},\mathcal{C}}(f)$ et $\mathrm{M}' = \mathrm{Mat}_{\mathcal{B}',\mathcal{C}'}(f)$ vérifient : 

$$
\mathrm{M} ^ {\prime} = \mathrm{Q} ^ {- 1} \mathrm{MP}\tag{4}
$$

où P est la matrice de passage $^{(13)}$ de B à B' et Q est la matrice de passage de C à C'. Deux matrices M et M' pour lesquelles il existe deux matrices inversibles P et Q satisfaisant l'égalité (4) sont dites équivalentes. Deux matrices sont donc équivalentes si elles représentent la même application linéaire dans des bases différentes. 

Considérons maintenant un endomorphisme $f$ de $E$ (c'est-à-dire une application linéaire de $E$ dans $E$ ) et deux bases $\mathcal{B}$ et $\mathcal{B}'$ de l'espace vectoriel $E$ . Les deux matrices $M = \text{Mat}_{\mathcal{B}}(f)$ et $M' = \text{Mat}_{\mathcal{B}'}(f)$ vérifient : 

$$
\mathrm{M} ^ {\prime} = \mathrm{P} ^ {- 1} \mathrm{MP}\tag{5}
$$

où P désigne la matrice de passage de B à B'. Deux matrices M et M' pour lesquels il existe une matrice inversible P satisfaisant l'égalité (5) sont dites semblables. Deux matrices carrées sont donc semblables si elles représentent le même endomorphisme dans deux bases différentes. 

Rappelons que l'on note $\mathrm{GL}_{n}(\mathbb{R})$ le sous-espace vectoriel de $\mathcal{M}_{n}(\mathbb{R})$ formé par les matrices inversibles. 

## Changement de base pour représenter une application bilinéaire

Intéressons-nous à présent au changement de base dans la représentation matricielle d'une application bilinéaire. 

PROPOSITION 8.1 Soient B et B' deux bases d'un espace vectoriel E de dimension finie et P la matrice de passage de B à B'. Si φ est une forme bilinéaire sur E, de matrice M dans la base B et de matrice M' dans la base B' alors 

$$
\mathbf {M} ^ {\prime} = \mathbf {\Sigma} ^ {t} \mathbf {P M P}.
$$

Démonstration Soient $\mathcal{B} = (\mathbf{e}_1, \mathbf{e}_2, ..., \mathbf{e}_n)$ et $\mathcal{B}' = (\mathbf{e}_1', \mathbf{e}_2', ..., \mathbf{e}_n')$ deux bases d'un espace vectoriel $E$ de dimension finie $n$ , et $\varphi$ une forme bilinéaire sur $E$ . Par définition de la matrice d'une forme bilinéaire dans une base donnée $^{(14)}$ les matrices $\mathrm{M} = \mathrm{Mat}_{\mathcal{B}}(\varphi)$ et $\mathrm{M}' = \mathrm{Mat}_{\mathcal{B}'}(\varphi)$ ont respectivement pour coefficients $(m_{ij})_{(i,j)\in \{1,\dots,n\}^2}$ et $(m'_{ij})_{(i,j)\in \{1,\dots,n\}^2}$ où 

$$
\forall (i, j) \in \{1,..., n \} ^ {2} \quad m _ {i j} = \varphi (\mathbf {e} _ {i}, \mathbf {e} _ {j}) \quad \text { et } \quad m _ {i j} ^ {\prime} = \varphi (\mathbf {e} _ {i} ^ {\prime}, \mathbf {e} _ {j} ^ {\prime}).
$$

Pour établir le lien entre les coefficients $m_{ij}$ et $m'_{ij}$ , on part de celui existant entre les deux bases $\mathcal{B}$ et $\mathcal{B}'$ . En notant $\mathrm{P} = (p_{ij})_{ij}$ la matrice de passage de la base $\mathcal{B}$ à la base $\mathcal{B}'$ , on a $^{(15)}$ 

$$
\forall i \in \{1, \dots , n \} \quad \mathbf {e} _ {i} ^ {\prime} = \sum_ {k = 1} ^ {n} p _ {k i} \mathbf {e} _ {k}.
$$

En utilisant la bilinéarité de l'application $\varphi$ , On obtient pour tout $(i,j)\in\{1,...,n\}^{2}$ , 

$$
m _ {i j} ^ {\prime} = \varphi (\sum_ {k = 1} ^ {n} p _ {k i} \mathbf {e} _ {k}, \sum_ {\ell = 1} ^ {n} p _ {\ell j} \mathbf {e} _ {\ell}) = \sum_ {k = 1} ^ {n} \sum_ {\ell = 1} ^ {n} p _ {k i} p _ {\ell j} \varphi (\mathbf {e} _ {k}, \mathbf {e} _ {\ell}).
$$

Cette égalité se réécrit en faisant intervenir les coefficients $m_{ij} = \varphi(\mathbf{e}_{i}, \mathbf{e}_{j})$ de la manière suivante : 

$$
m _ {i j} ^ {\prime} = \sum_ {k = 1} ^ {n} \sum_ {\ell = 1} ^ {n} p _ {k i} p _ {\ell j} m _ {k \ell} = \sum_ {k = 1} ^ {n} p _ {k i} \left(\sum_ {\ell = 1} ^ {n} m _ {k \ell} p _ {\ell j}\right) = \sum_ {k = 1} ^ {n} p _ {k i} q _ {k j}
$$

où $q_{kj}$ désigne le coefficient $(k,j)$ de la matrice MP. Le membre de droite de l'égalité correspond donc à l'expression du terme $(i,j)$ du produit matriciel $^t\mathrm{P}(\mathrm{MP})$ , i.e. 

$$
m _ {i j} ^ {\prime} = (^ {t} \mathrm{PMP}) _ {i j}.
$$

Cette relation étant vraie pour tout $(i,j)\in\{1,...,n\}^{2}$ , on a bien M′ = $^{t}$ PMP. □ , 

Matrices congrues 

DÉFINITION 8.3 Une matrice M de $\mathcal{M}_n(\mathbb{R})$ est dite congrue à une matrice $\mathrm{M}'$ de $\mathcal{M}_n(\mathbb{R})$ si 

$$
\exists \mathrm{P} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{M} ^ {\prime} = ^ {t} \text { PMP }.
$$

Remarque La définition 8.3 indique que deux matrices carrées de même taille sont congrues si elles représentent la même application bilinéaire dans deux bases différentes. 

PROPOSITION 8.2 La relation de congruence entre matrices de $\mathcal{M}_{n}(\mathbb{R})$ définit une relation d'équivalence sur $\mathcal{M}_{n}(\mathbb{R})$ . 

Démonstration Pour vérifier que la relation de congruence est une relation d'équivalence, il faut montrer $^{(16)}$ que cette relation est réflexive, symétrique et 

transitive. 

- Toute matrice M de $\mathcal{M}_n(\mathbb{R})$ est congrue à elle-même (propriété de réflexivité) puisque 

$$
\mathrm{M} = ^ {t} \mathrm{I} _ {n} \mathrm{MI} _ {n} \quad \text { et } \quad \mathrm{I} _ {n} \in \mathrm{GL} _ {n} (\mathbb {R}).
$$

- Soient M et M' deux matrices de $\mathcal{M}_{n}(\mathbb{R})$ . Montrons que si M est congrue à M' alors M' est congrue à M (propriété de symétrie). La matrice M est congrue à M' si 

$$
\exists \mathrm{P} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{M} ^ {\prime} = ^ {t} \mathrm{PMP}.
$$

En multipliant à gauche par $(^{t}\mathrm{P})^{-1}$ et à droite par $P^{-1}$ , on en déduit la relation $(^{t}\mathrm{P})^{-1}\mathrm{M}'\mathrm{P}^{-1}=\mathrm{M}$ , puis la relation $^{(17)}\mathrm{M}={}^{t}(\mathrm{P}^{-1})\mathrm{M}'\mathrm{P}^{-1}$ qui permet de conclure que $M'$ est congrue à M. 

- Soient M, M' et M'' trois matrices de $\mathcal{M}_{n}(\mathbb{R})$ . Montrons que si M est congrue à M' et si M' est congrue à M'' alors M est congrue à M'' (propriété de transitivité). D'une part, si M est congrue à M' alors 

$$
\exists \mathrm{P} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{M} ^ {\prime} = ^ {t} \mathrm{PMP}.\tag{6}
$$

D'autre part, si M' est congrue à M'' alors 

$$
\exists \mathrm{Q} \in \operatorname{GL} _ {n} (\mathbb {R}) \quad \mathrm{M} ^ {\prime \prime} = ^ {t} \mathrm{QM} ^ {\prime} \mathrm{Q}.\tag{7}
$$

En combinant la relation (6) avec la relation (7), on obtient $M'' = {}^{t}Q^{t}PMPQ$ . Comme ${}^{t}Q^{t}P = {}^{t}(PQ)$ et que le produit de 2 matrices inversibles est une matrice invertible, cette relation s'écrit sous la forme $M'' = {}^{t}(PQ)M(PQ)$ . On en conclut que $M''$ est congrue à M. 

Si deux matrices sont congrues alors elles sont équivalentes. Par ailleurs, le fait que deux matrices équivalentes aient toujours le même rang $^{(18)}$ justifie la définition suivante. 

DÉFINITION 8.4 Soit $\varphi$ une application bilinéaire sur un $\mathbb{R}$ -espace vectoriel de dimension finie. On appelle rang de l'application bilinéaire $\varphi$ le rang de la matrice de $\varphi$ dans une base quelconque de $E$ . 

Exemple Calculons le rang de la forme de Lorentz dont la matrice dans la base canonique de $\mathbb{R}^4$ s'écrit, voir p. 441, 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\text {can}}} (\varphi) = \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & - c ^ {2} \end{array} \right).
$$

$$
^ t \mathrm{P}
$$

$$
\mathbf {P} ^ {- 1}
$$

$$
\mathrm{P} \in \operatorname{GL} _ {n} (\mathbb {R})
$$

$$
a ^ {t} (P ^ {- 1}) = (^ {t} P) ^ {- 1}
$$

Les trois premiers vecteurs lignes de cette matrice forment une famille de trois vecteurs libres dans $\mathbb{R}^{4}$ (ce sont en effet les trois premiers vecteurs de la base canonique de $\mathbb{R}^{4}$ ). Si $c = 0$ alors le quatrième vecteur ligne de la matrice $\mathrm{Mat}_{\mathcal{B}_{\mathrm{can}}}(\varphi)$ est le vecteur nul, il est par conséquent lié aux trois premiers et l'espace vectoriel engendré par les quatre vecteurs lignes de la matrice $\mathrm{Mat}_{\mathcal{B}_{\mathrm{can}}}(\varphi)$ est un espace vectoriel de dimension 3. Dans ce cas, le rang de cette matrice et donc le rang de la forme de Lorentz valent 3. Par contre, si $c \neq 0$ alors les quatre vecteurs lignes de la matrice $\mathrm{Mat}_{\mathcal{B}_{\mathrm{can}}}(\varphi)$ forment une famille libre de $\mathbb{R}^{4}$ et engendrent un espace vectoriel de dimension 4. Dans ce cas, le rang de la forme de Lorentz vaut 4. 

## 8.1.4 Formes bilinéaires symétriques

DÉFINITION 8.5 Soit $\varphi$ une forme bilinéaire sur un $\mathbb{R}$ -espace vectoriel $E$ . $\pmb{x}\varphi$ est dite symétrique si pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ on a $\varphi (\mathbf{x},\mathbf{y}) = \varphi (\mathbf{y},\mathbf{x})$ . $\pmb{x}\varphi$ est dite antisymétrique si pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ on a $\varphi (\mathbf{x},\mathbf{y}) = -\varphi (\mathbf{y},\mathbf{x})$ . 

Par la suite, on notera $\mathcal{L}_{2}^{\mathrm{s}}(E\times E,\mathbb{R})$ l'ensemble des formes bilinéaires symétriques sur $E$ et $\mathcal{L}_{2}^{\mathrm{a}}(E\times E,\mathbb{R})$ celui des formes bilinéaires antisymétriques sur $E$ . Ces deux ensembles sont des sous-espaces vectoriels de l'espace vectoriel $\mathcal{L}_{2}(E\times E,\mathbb{R})$ des formes bilinéaires sur $E$ . 

## Exemples

1. On vérifie facilement que la forme bilinéaire sur $\mathbb{R}^3$ définie par 

$$
\forall (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {3} \quad \varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3}
$$

est une forme bilinéaire symétrique. 

2. La forme bilinéaire sur $\mathcal{M}_n(\mathbb{R})$ définie par 

$$
\varphi : (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {n} (\mathbb {R}) \times \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (^ {t} \mathrm{AB})
$$

est une forme bilinéaire symétrique. La trace d'une matrice étant égale à la somme des éléments diagonaux et lors de la transposition les éléments diagonaux restant inchangés, pour tout (A, B) ∈ M_n(R)^2, on a 

$$
\varphi (\mathrm{A}, \mathrm{B}) = \operatorname{Tr} (^ {t} \mathrm{AB}) = \operatorname{Tr} (^ {t} (^ {t} \mathrm{AB})).
$$

Comme $^{(19)}$ $^{t}$ ( $^{t}$ AB) = $^{t}$ BA, on en déduit que $\varphi(\mathrm{A},\mathrm{B})=\mathrm{Tr}(^{t}\mathrm{BA})=\varphi(\mathrm{B},\mathrm{A})$ . 

La proposition suivante résulte de la définition 8.5 ainsi que de la représentation matricielle des formes bilinéaires en dimension finie introduite dans la partie précédente. 

PROPOSITION 8.3 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension finie, $\mathcal{B}$ une base de $E$ et $\varphi$ une forme bilinéaire sur $E$ . La forme bilinéaire $\varphi$ est symétrique (resp. antisymétrique) si et seulement si la matrice $\mathrm{Mat}_{\mathcal{B}}(\varphi)$ est symétrique (resp. antisymétrique). 

Rappelons $^{(20)}$ qu'une matrice A de $\mathcal{M}_{n}(\mathbb{R})$ est dite symétrique si ${}^{t}A = A$ et qu'elle est dite antisymétrique si ${}^{t}A = -A$ . L'ensemble des matrices symétriques de taille n à coefficients réels est noté $S_{n}(\mathbb{R})$ et l'ensemble des matrices antisymétriques de taille n à coefficients réels est noté $\mathcal{A}_{n}(\mathbb{R})$ . On peut montrer $^{(21)}$ que les deux sous-espaces vectoriels $S_{n}(\mathbb{R})$ et $\mathcal{A}_{n}(\mathbb{R})$ sont en somme directe $^{(22)}$ dans $\mathcal{M}_{n}(\mathbb{R})$ . Plus précisément, on a la proposition suivante, dont la preuve qui a été effectuée dans le Cours de première année p. 402, est basée sur la décomposition de toute matrice M de $\mathcal{M}_{n}(\mathbb{R})$ comme la somme d'une matrice symétrique S et d'une matrice antisymétrique A : 

$$
\mathrm{M} = \underbrace {\frac {1}{2} \left(\mathrm{M} + \mathbf {\Sigma} ^ {t} \mathrm{M}\right)} _ {= \mathrm{S}} + \underbrace {\frac {1}{2} \left(\mathrm{M} - \mathbf {\Sigma} ^ {t} \mathrm{M}\right)} _ {= \mathrm{A}}.\tag{8}
$$

PROPOSITION 8.4 Les deux sous-espaces $S_{n}(\mathbb{R})$ et $\mathcal{A}_{n}(\mathbb{R})$ sont supplémentaires dans $\mathcal{M}_{n}(\mathbb{R})$ : 

$$
\mathcal {S} _ {n} (\mathbb {R}) \oplus \mathcal {A} _ {n} (\mathbb {R}) = \mathcal {M} _ {n} (\mathbb {R}).
$$

De plus, les dimensions des $\mathbb{R}$ -espaces vectoriels $S_{n}(\mathbb{R})$ et $\mathcal{A}_{n}(\mathbb{R})$ sont : 

$$
\dim_ {\mathbb {R}} \left(\mathcal {S} _ {n} (\mathbb {R})\right) = \frac {1}{2} n (n + 1) \quad e t \quad \dim_ {\mathbb {R}} \left(\mathcal {A} _ {n} (\mathbb {R})\right) = \frac {1}{2} n (n - 1).
$$

Remarque Tous les coefficients diagonaux d'une matrice antisymétrique sont nuls. 

En mécanique des milieux continus, le gradient des vitesses d'un fluide est représenté en chaque point par une matrice $\nabla\mathbf{v}\in\mathcal{M}_{3}(\mathbb{R})$ . La partie symétrique de cette matrice, c'est-à-dire la matrice $D=\frac{1}{2}(\nabla\mathbf{v}+^{t}\nabla\mathbf{v})$ , est appelée la matrice des déformations et la partie antisymétrique $W=\frac{1}{2}(\nabla\mathbf{v}-^{t}\nabla\mathbf{v})$ est appelée la matrice de vorticité. Ces deux matrices jouent des rôles très importants dans la descriptions des écoulements d'un fluide. 

En vertu de la proposition 8.3 toutes les propriétés des matrices symétriques ou antisymétriques réelles pourront être interprétées comme propriétés des formes bilinéaires symétriques ou antisymétriques. La proposition suivante en est l'illustration. 

PROPOSITION 8.5 Soit $E$ un $\mathbb{R}$ -espace vectoriel. Les deux sous-espaces $\mathcal{L}_{2}^{s}(E\times E,\mathbb{R})$ et $\mathcal{L}_{2}^{a}(E\times E,\mathbb{R})$ sont supplémentaires dans $\mathcal{L}_{2}(E\times E,\mathbb{R})$ : 

$$
\mathcal {L} _ {2} ^ {s} (E \times E, \mathbb {R}) \oplus \mathcal {L} _ {2} ^ {a} (E \times E, \mathbb {R}) = \mathcal {L} _ {2} (E \times E, \mathbb {R}).
$$

Dans le cas où $E$ est un $\mathbb{R}$ -espace vectoriel de dimension finie $n \in \mathbb{N}^*$ , on a 

$$
\dim_ {\mathbb {R}} \left(\mathcal {L} _ {2} ^ {s} (E \times E, \mathbb {R})\right) = \frac {1}{2} n (n + 1) \quad e t \quad \dim_ {\mathbb {R}} \left(\mathcal {L} _ {2} ^ {a} (E \times E, \mathbb {R})\right) = \frac {1}{2} n (n - 1).
$$

La proposition 8.5 n'est pas un corollaire de la proposition 8.4. Elle ne peut en effet pas s'en déduire car elle couvre aussi le cas où $E$ n'est pas de dimension finie. Par contre, la démonstration reste identique à celle qui est généralement utilisée pour prouver la proposition 8.4 (voir par exemple le Cours de première année p. 402). En particulier, on montre que toute forme bilinéaire $\varphi$ sur un R-espace vectoriel $E$ se décompose de la façon suivante (on pourra comparer avec la relation (8)) : 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \varphi (\mathbf {x}, \mathbf {y}) = \underbrace {\frac {1}{2} \big (\varphi (\mathbf {x} , \mathbf {y}) + \dot {\varphi} (\mathbf {y} , \mathbf {x}) \big)} _ {= \varphi_ {s} (\mathbf {x}, \mathbf {y})} + \underbrace {\frac {1}{2} \big (\varphi (\mathbf {x} , \mathbf {y}) - \varphi (\mathbf {y} , \mathbf {x}) \big)} _ {= \varphi_ {a} (\mathbf {x}, \mathbf {y})}\tag{9}
$$

où l'application $\varphi_s: (\mathbf{x}, \mathbf{y}) \in E^2 \mapsto \frac{1}{2} \left( \varphi(\mathbf{x}, \mathbf{y}) + \varphi(\mathbf{y}, \mathbf{x}) \right)$ est une forme bilinéaire symétrique et où $\varphi_a: (\mathbf{x}, \mathbf{y}) \in E^2 \mapsto \frac{1}{2} \left( \varphi(\mathbf{x}, \mathbf{y}) - \varphi(\mathbf{y}, \mathbf{x}) \right)$ est une forme bilinéaire antisymétrique. 

Remarque Une forme bilinéaire $\varphi_{a}$ antisymétrique sur E vérifie 

$$
\forall \mathbf {x} \in E \quad \varphi_ {a} (\mathbf {x}, \mathbf {x}) = 0
$$

car pour tout $\mathbf{x} \in E$ on a $\varphi_{a}(\mathbf{x}, \mathbf{x}) = -\varphi_{a}(\mathbf{x}, \mathbf{x})$ . 

## 8.1.5 Formes quadratiques

DÉFINITION 8.6 (Forme quadratique)
Une application q d'un espace vectoriel E dans R est appelée forme quadratique s'il existe une forme bilinéaire φ sur E telle que 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \varphi (\mathbf {x}, \mathbf {x}).
$$

Remarque Soient H un sous-espace vectoriel d'un R-espace vectoriel E et q une forme quadratique sur E. L'application $q|_{H}: x \in H \mapsto q(x)$ est une forme quadratique sur H. On dira que c'est la restriction de la forme quadratique q au sous-espace vectoriel H. 

Par définition, toute forme quadratique $q$ est issue d'une forme bilinéaire $\varphi$ . Cette forme bilinéaire n'a aucune raison d'être unique ni d'être symétrique. On a toutefois le résultat suivant. 

## PROPOSITION 8.6 (Formule de polarisation)

Soit $E$ un $\mathbb{R}$ -espace vectoriel. Pour toute forme quadratique $q$ sur $E$ , il existe une unique forme bilinéaire symétrique $\varphi_{0}$ pour laquelle on a 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \varphi_ {0} (\mathbf {x}, \mathbf {x}).
$$

Cette forme bilinéaire symétrique $\varphi_{0}$ s'appelle la forme polaire de $q$ . Elle est donnée par la relation 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \varphi_ {0} (\mathbf {x}, \mathbf {y}) = \frac {1}{2} (q (\mathbf {x} + \mathbf {y}) - q (\mathbf {x}) - q (\mathbf {y})) = \frac {1}{4} (q (\mathbf {x} + \mathbf {y}) - q (\mathbf {x} - \mathbf {y})),
$$

appelée formule de polarisation. 

Démonstration Considérons une forme quadratique $q$ définie sur un $\mathbb{R}$ -espace vectoriel $E$ . Par définition, il existe une forme bilinéaire $\varphi: E \times E \to \mathbb{R}$ telle que 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \varphi (\mathbf {x}, \mathbf {x}).\tag{10}
$$

$\geq$ Dans un premier temps, on va montrer que l'on peut trouver une forme bilinéaire symétrique $\varphi_0$ vérifiant (10). D'après la proposition 8.5, on sait que la forme bilinéaire $\varphi$ se décompose comme la somme d'une forme bilinéaire symétrique $\varphi_s$ et d'un forme bilinéaire antisymétrique $\varphi_a: \varphi = \varphi_s + \varphi_a$ . D'après la remarque de la p. 448, on sait que pour tout $\mathbf{x} \in E$ on a $\varphi_a(\mathbf{x}, \mathbf{x}) = 0$ . Ainsi, la forme quadratique $q$ vérifie 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \varphi_ {s} (\mathbf {x}, \mathbf {x}).
$$

L'application $\varphi_{s}$ est une forme bilinéaire symétrique : on pose $\varphi_{0} = \varphi_{s}$ . 

$\triangleright$ On va maintenant prouver que toute forme bilinéaire symétrique satisfaisant l'égalité (10) est donnée par la formule de polarisation; cela permettra de prouver que $\varphi_0$ est unique. Considérons une forme bilinéaire symétrique $\varphi$ satisfaisant la relation (10). En utilisant la bilinéarité de $\varphi$ , pour $(\mathbf{x},\mathbf{y})\in E^2$ , on a 

$$
q (\mathbf {x} + \mathbf {y}) = \varphi (\mathbf {x} + \mathbf {y}, \mathbf {x} + \mathbf {y}) = \varphi (\mathbf {x}, \mathbf {x}) + \varphi (\mathbf {x}, \mathbf {y}) + \varphi (\mathbf {y}, \mathbf {x}) + \varphi (\mathbf {y}, \mathbf {y}).
$$

Comme $\varphi$ est supposée symétrique, cette relation s'écrit encore 

$$
q (\mathbf {x} + \mathbf {y}) = q (\mathbf {x}) + 2 \varphi (\mathbf {x}, \mathbf {y}) + q (\mathbf {y}).\tag{11}
$$

On en déduit que $\varphi(\mathbf{x},\mathbf{y})=\frac{1}{2}\big(q(\mathbf{x}+\mathbf{y})-q(\mathbf{x})-q(\mathbf{y})\big)$ , ce qui correspond à la première formule de polarisation. On peut donc affirmer que $\varphi$ est unique. 

$\triangleq$ Pour établir la seconde formule de polarisation, on utilise la relation (11) puis cette même relation en substituant $-\mathbf{y}$ à $\mathbf{y}$ . Puisque $q(-\mathbf{y}) = \varphi(-\mathbf{y}, -\mathbf{y}) = \varphi(\mathbf{y}, \mathbf{y}) = q(\mathbf{y})$ , on en déduit que : 

$$
\begin{array}{r l} & q (\mathbf {x} + \mathbf {y}) = q (\mathbf {x}) + 2 \varphi (\mathbf {x}, \mathbf {y}) + q (\mathbf {y}), \\ \mathrm{et} & q (\mathbf {x} - \mathbf {y}) = q (\mathbf {x}) - 2 \varphi (\mathbf {x}, \mathbf {y}) + q (\mathbf {y}). \end{array}
$$

En ajoutant membre à membre ces deux relations, on a la seconde formule de polarisation $\varphi(\mathbf{x},\mathbf{y})=\frac{1}{4}\big(q(\mathbf{x}+\mathbf{y})-q(\mathbf{x}-\mathbf{y})\big)$ . 

La façon la plus immédiate d'obtenir une forme quadratique est d'utiliser une forme bilinéaire $\varphi$ et de construire l'application $\mathbf{x} \in E \mapsto \varphi(\mathbf{x}, \mathbf{x})$ . 

## Exemples

1. L'application $q:\mathbb{R}^{3}\to \mathbb{R}$ , définie par 

$$
q (\mathbf {x}) = x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}
$$

est une forme quadratique sur $E=\mathbb{R}^{3}$ . Elle est construite à partir de la forme bilinéaire sur $\mathbb{R}^{3}$ définie par 

$$
\varphi (\mathbf {x}, \mathbf {y}) = x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3}.
$$

Puisque cette forme bilinéaire est symétrique, on déduit de la proposition 8.6 que $\varphi$ est la forme polaire de $q$ . 

2. La forme bilinéaire $\varphi : (f, g) \in \mathcal{C}([0,1], \mathbb{R})^2 \mapsto \int_0^1 f(t)g(t) \, \mathrm{d}t$ permet de construire la forme quadratique sur $\mathcal{C}([0,1], \mathbb{R})$ définie par 

$$
q (f) = \int_ {0} ^ {1} f (t) ^ {2} \mathrm{d} t.
$$

3. Sur l'espace vectoriel $\mathcal{M}_n(\mathbb{R})$ , l'application $q: \mathcal{M}_n(\mathbb{R}) \to \mathbb{R}$ définie par 

$$
q (\mathbf {A}) = \mathrm{Tr} (^ {t} \mathbf {A A})
$$

est une forme quadratique. Sa forme polaire est l'application bilinéaire $^{(23)}$ 

$$
\varphi : (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {n} (\mathbb {R}) \times \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (^ {t} \mathrm{AB}) \in \mathbb {R}.
$$

## Remarques

1. Un fois que l'on connaît la forme polaire $\varphi_0$ associée à une forme quadratique $q$ , il est intéressant de réécrire la formule de polarisation sous la forme suivante : 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} q (\mathbf {x} + \mathbf {y}) = q (\mathbf {x}) + 2 \varphi_ {0} (\mathbf {x}, \mathbf {y}) + q (\mathbf {y}).
$$

Cela donne le comportement d'une forme quadratique vis-à-vis de l'addition dans $E$ (en particulier cela prouve qu'une forme quadratique n'est en général pas linéaire). 

2. Soient $q$ une forme quadratique sur un $\mathbb{R}$ -espace vectoriel $E$ et $\varphi$ la forme bilinéaire la définissant (voir la définition 8.6, $\varphi$ peut par exemple être la forme polaire de $q$ ). Pour tout $\lambda \in \mathbb{R}$ et tout $\mathbf{x} \in E$ , on a 

$$
q (\lambda \mathbf {x}) = \varphi (\lambda \mathbf {x}, \lambda \mathbf {x}) = \lambda^ {2} \varphi (\mathbf {x}, \mathbf {x}) = \lambda^ {2} q (\mathbf {x}).
$$

Cela donne le comportement d'une forme quadratique vis-à-vis de la multiplication par un scalaire. 

Pour montrer qu'une application q définie sur un R espace vectoriel E et à valeurs dans R est une forme quadratique, on peut utiliser la caractérisation suivante. 

PROPOSITION 8.7 Une application $q$ d'un espace vectoriel $E$ dans $\mathbb{R}$ est une forme quadratique si et seulement si
1. $\forall x \in E \quad \forall \lambda \in \mathbb{R} \quad q(\lambda x) = \lambda^2 q(x)$ ,
2. l'application $(x, y) \in E^2 \mapsto \frac{1}{2}(q(x + y) - q(x) - q(y)) \in \mathbb{R}$ est une forme bilinéaire. 

Démonstration $\triangleright$ Supposons que l'application $q$ de $E$ dans $\mathbb{R}$ soit une forme quadratique. D'après la remarque qui précède, elle satisfait la première condition. L'application donnée par la condition 2 correspond à la forme polaire de la forme quadratique $q$ , c'est donc une forme bilinéaire. 

$\triangleright$ Réciproquement, supposons que l'application $q$ vérifie les conditions 1 et 2 et considérons l'application $\varphi : (\mathbf{x}, \mathbf{y}) \in E^2 \mapsto \frac{1}{2} (q(\mathbf{x} + \mathbf{y}) - q(\mathbf{x}) - q(\mathbf{y})) \in \mathbb{R}$ . D'après la condition 2, l'application $\varphi$ est une forme bilinéaire. De plus, d'après la condition 1, on a 

$$
\forall \mathbf {x} \in E \quad \varphi (\mathbf {x}, \mathbf {x}) = \frac {1}{2} (q (2 \mathbf {x}) - q (\mathbf {x}) - q (\mathbf {x})) = \frac {1}{2} (4 q (\mathbf {x}) - 2 q (\mathbf {x})) = q (\mathbf {x}).
$$

Cela implique, d'après la définition 8.6, que $q$ est une forme quadratique. 

Exemple Montrons en utilisant la proposition 8.7 que l'application q définie sur le R-espace vectoriel $R_{2}[X]$ des polynômes de degré 2 à coefficients réels par $q: P \in \mathbb{R}_{2}[X] \mapsto P(0)P(1)$ est une forme quadratique. 

D'une part, pour tout $P \in \mathbb{R}_2[X]$ et tout $\lambda \in \mathbb{R}$ on a 

$$
q (\lambda P) = \lambda P (0) \lambda P (1) = \lambda^ {2} q (P).
$$

La condition 1 de la proposition 8.7 est satisfaite. 

Montrons d'autre part que l'application 

$$
\varphi : (P, Q) \in \mathbb {R} _ {2} [ X ] ^ {2} \longmapsto \frac {1}{2} \big (q (P + Q) - q (P) - q (Q) \big)
$$

est une application bilinéaire sur $\mathbb{R}_2[X]$ . Pour tout $(P, Q) \in \mathbb{R}_2[X]^2$ on a $\varphi(P, Q) = \frac{1}{2}\big(P(0)Q(1) + P(1)Q(0)\big)$ . Remarquons tout d'abord que pour tout $(P, Q) \in \mathbb{R}_2[X]^2$ on a $\varphi(P, Q) = \varphi(Q, P)$ , autrement dit, l'application $\varphi$ est symétrique. Ainsi, pour prouver que $\varphi$ est bilinéaire, il suffit de prouver qu'elle est linéaire par rapport à sa première variable $^{(24)}$ . Soient $(P, Q, R) \in \mathbb{R}_2[X]^3$ et $(\lambda, \mu) \in \mathbb{R}^2$ . On a 

$$
\begin{array}{r l} & {\varphi (\lambda P + \mu Q, R) = \frac {1}{2} \big ((\lambda P + \mu Q) (0) R (1) + (\lambda P + \mu Q) (1) R (0) \big)} \\ & {\qquad = \frac {1}{2} \big (\lambda P (0) R (1) + \mu Q (0) R (1) + \lambda P (1) R (0) + \mu Q (1) R (0) \big)} \\ & {\qquad = \frac {1}{2} \lambda \big (P (0) R (1) + P (1) R (0) \big) + \frac {1}{2} \mu \big (Q (0) R (1) + Q (1) R (0) \big)} \\ & {\qquad = \lambda \varphi (P, R) + \mu \varphi (Q, R),} \end{array}
$$

ce qui montre la linéarité de $\varphi$ par rapport à la première variable. 

DÉFINITION 8.7 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension finie, $\mathcal{B}$ une base de $E$ et $q$ une forme quadratique sur $E$ . 

✗ On appelle matrice de q dans la base B la matrice de la forme polaire de q dans la base B. 

$\times Le$ rang de la forme quadratique $q$ est le rang de la matrice de $q$ . 

En désignant par X la matrice colonne dont les éléments sont les composantes d'un vecteur $x \in E$ dans une base donnée B de l'espace vectoriel E, par A la matrice d'une forme quadratique q sur E dans cette même base B et par $\varphi_{0}$ la forme polaire de q, l'égalité $q(\mathbf{x}) = \varphi_{0}(\mathbf{x}, \mathbf{x})$ s'écrit matriciellement 

$$
q (\mathbf {x}) = ^ {t} X \mathrm{A} X.
$$

## Remarques

1. Soit $E$ un $\mathbb{R}$ -espace vectoriel de dimension $n$ muni d'une base $\mathcal{B} = (\mathbf{e}_1, \dots, \mathbf{e}_n)$ . Considérons une forme quadratique $q$ sur $E$ , dont la forme polaire est notée $\varphi_0$ et la matrice associée A. Si $\mathbf{x} \in E$ est donné dans la base $\mathcal{B}$ par $\mathbf{x} = \sum_{i=1}^{n} x_i \mathbf{e}_i$ alors on sait que $^{(25)}$ 

$$
q (\mathbf {x}) = \varphi_ {0} (\mathbf {x}, \mathbf {x}) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} a _ {i j} x _ {i} x _ {j}.
$$

Dans la somme sur l'indice noté « j », on peut distinguer les cas j = i, j > i et j < i. On remarque que puisque $\varphi_{0}$ est la forme polaire de q, sa matrice A est symétrique et les coefficients $a_{ij}$ et $a_{ji}$ sont égaux. On obtient : 

$$
q (\mathbf {x}) = \sum_ {i = 1} ^ {n} a _ {i i} x _ {i} ^ {2} + 2 \sum_ {i = 1} ^ {n} \sum_ {j = i + 1} ^ {n} a _ {i j} x _ {i} x _ {j}.
$$

2. Inversement, si $\mathrm{A} \in S_n(\mathbb{R})$ est une matrice symétrique, l'expression 

$$
q (\mathbf {x}) = \sum_ {i = 1} ^ {n} a _ {i i} x _ {i} ^ {2} + 2 \sum_ {i = 1} ^ {n} \sum_ {j = i + 1} ^ {n} a _ {i j} x _ {i} x _ {j}
$$

définit la forme quadratique $q:\mathbf{x}\mapsto q(\mathbf{x})$ associée à la forme bilinéaire symétrique donnée par 

$$
\varphi_ {0} (\mathbf {x}, \mathbf {y}) = \sum_ {i = 1} ^ {n} a _ {i i} x _ {i} y _ {i} + \sum_ {i = 1} ^ {n} \sum_ {j = i + 1} ^ {n} a _ {i j} (x _ {i} y _ {j} + x _ {j} y _ {i}).
$$

Matriciellement, cela permet d'associer à toute matrice symétrique $A \in \mathcal{S}_{n}(\mathbb{R})$ une forme quadratique q sur $R^{n}$ telle que $q(\mathbf{x}) = {}^{t}\mathrm{XAX}$ , le vecteur X correspondant à la matrice colonne dont les éléments sont les composantes du vecteur x dans la base canonique de $R^{n}$ . La forme polaire $\varphi_{0}$ associée à q est déterminée matriciellement par $\varphi_{0}(\mathbf{x}, \mathbf{y}) = {}^{t}\mathrm{XAY}$ . 

Example L'application $q:\mathbb{R}^{3}\to\mathbb{R}$ définie par 

$$
q (\mathbf {x}) = 3 x _ {1} ^ {2} + x _ {2} ^ {2} + 2 x _ {1} x _ {2} - 3 x _ {1} x _ {3}
$$

est une forme quadratique sur $E=\mathbb{R}^{3}$ . La matrice de $q$ dans la base canonique de $\mathbb{R}^{3}$ est 

$$
M = \left( \begin{array}{c c c} 3 & 1 & - 3 / 2 \\ 1 & 1 & 0 \\ - 3 / 2 & 0 & 0 \end{array} \right).
$$

## 8.1.6 Orthogonalité

Si deux droites $D_{1}$ et $D_{2}$ sont dessinées sur une feuille, on connaît des critères permettant de dire si elles sont ou non perpendiculaires. Par exemple, en considérant les vecteurs directeurs 

$$
\mathbf {u} = \binom{u _ {1}}{u _ {2}} \quad \text { et } \quad \mathbf {v} = \binom{v _ {1}}{v _ {2}}
$$

des droites $D_{1}$ et $D_{2}$ , il suffit d'évaluer la quantité $u_{1}v_{1} + u_{2}v_{2}$ appelée « produit scalaire » des vecteurs u et v. Si cette valeur est nulle alors les droites sont perpendiculaires, sinon elles ne sont pas perpendiculaires. Comme on va le voir, cette notion familière d'orthogonalité est liée à un choix d'application bilinéaire sur le plan et peut être généralisée à des espaces de dimension quelconque. 

DÉFINITION 8.8 Soient E un R-espace vectoriel, q une forme quadratique sur E et $\varphi_0$ la forme polaire de q. Deux vecteurs x et y de E sont dits orthogonaux selon q (ou selon $\varphi_0$ ) si $\varphi_0(x,y) = 0$ . 

Remarque Une forme polaire étant symétrique, si x et y sont orthogonaux selon q alors y et x sont aussi orthogonaux selon q. 

## Exemples

1. Dans l'espace vectoriel $\mathbb{R}^2$ , la forme quadratique $q: \mathbf{x} \in \mathbb{R}^2 \mapsto x_1^2 + x_2^2$ fournit la notion d'orthogonalité usuelle dans le plan. La forme polaire de $q$ est l'application $\varphi_0: (\mathbf{x}, \mathbf{y}) \in (\mathbb{R}^2)^2 \mapsto x_1 y_1 + x_2 y_2$ de sorte que deux vecteurs $\mathbf{u}$ et $\mathbf{v}$ de composantes $(u_1, u_2)$ et $(v_1, v_2)$ sont orthogonaux selon cette forme quadratique $q$ si et seulement si $u_1 v_1 + v_1 v_2 = 0$ . Ainsi, selon la forme quadratique $q$ , les vecteurs 

$$
\mathbf {u} ^ {\prime} = \binom{4}{0} \quad \text {et} \quad \mathbf {v} ^ {\prime} = \binom{5}{5}
$$

ne sont pas orthogonaux car $\varphi_0(\mathbf{u}',\mathbf{v}') = 20\neq 0$ mais les vecteurs 

$$
\mathbf {u} = \binom{4}{0} \quad \text {et} \quad \mathbf {v} = \binom{0}{5}
$$

le sont car $\varphi_0(\mathbf{u},\mathbf{v}) = 0$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/d48fb37ff754493af108428c09cd40d1cc3d828ae5e52aff34fb0623c94f2277.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/3b8deadacc4d76403d6d84a6ad34b210ede4969a456dd3b2e3d6a9a8f6023ec6.jpg)


2. Dans l'espace vectoriel $\mathbb{R}^2$ , la forme quadratique $q: \mathbf{x} \in \mathbb{R}^2 \mapsto x_1^2 - 2x_1 x_2$ a pour forme polaire $\varphi_0: (\mathbf{x}, \mathbf{y}) \in (\mathbb{R}^2)^2 \mapsto x_1 y_1 - x_1 y_2 - x_2 y_1$ . Selon cette forme quadratique $q$ , les vecteurs 

$$
\mathbf {u} ^ {\prime} = \binom{4}{0} \quad \text {et} \quad \mathbf {v} ^ {\prime} = \binom{5}{5}
$$

sont orthogonaux car $\varphi_0(\mathbf{u}',\mathbf{v}') = 0$ , mais les vecteurs 

$$
\mathbf {u} = \binom{4}{0} \quad \text {et} \quad \mathbf {v} = \binom{0}{5}
$$

ne le sont pas car $\varphi_0(\mathbf{u},\mathbf{v}) = -20\neq 0$ 

DÉFINITION 8.9 (Orthogonal)
Soient A et B deux sous-ensembles d'un R-espace vectoriel E, q une forme quadratique sur E et $\varphi_{0}$ la forme polaire associée à q.
✗ On appelle orthogonal de A selon q (ou selon $\varphi_{0}$ ) l'ensemble $A^{\perp} = \{x \in E; \forall y \in A \quad \varphi_{0}(x, y) = 0\}$ .
✗ Les deux ensembles A et B sont dit orthogonaux selon q (ou selon $\varphi_{0}$ ) et on note $A \perp B$ si $\forall x \in A \quad \forall y \in B \quad \varphi_{0}(x, y) = 0.$ 

On notera que $\{\mathbf{0}\}^{\perp}=E$ car pour tout $\mathbf{x}\in E$ on a $\varphi_{0}(\mathbf{x},\mathbf{0})=0$ . Pour la même raison, l'ensemble $\{\mathbf{0}\}$ est orthogonal à tous les autres sous-ensembles de $E$ . 

De nombreuses formes quadratiques pouvant être définies sur un espace vectoriel $E$ , il s'ensuit qu'il existe plusieurs relations d'orthogonalité sur un même espace. La notation $\perp$ ne précise pas la forme quadratique pour laquelle il y a orthogonalité. Lorsqu'une ambiguïté est possible, on notera $\perp_{\varphi_0}$ ou $\perp_q$ pour faire référence à la forme quadratique ou forme bilinéaire symétrique considérée. 

PROPOSITION 8.8 Soient $E$ un $\mathbb{R}$ -espace vectoriel, $q$ une forme quadratique sur $E$ et $A$ un sous-ensemble de $E$ . $\times L$ 'ensemble $A^{\perp}$ est un sous-espace vectoriel de $E$ . $\times$ On a $A \subset A^{\perp \perp}$ . 

Démonstration $\triangleq$ On a $A^{\perp}\subset E$ ; pour montrer que $A^{\perp}$ est un sous-espace vectoriel de $E$ , il faut $^{(26)}$ montrer que $\mathbf{0}\in A^{\perp}$ (ce qui est immédiat selon la définition de l'orthogonal $A^{\perp}$ ), et que 

$$
\forall (\mathbf {x}, \mathbf {y}) \in (A ^ {\perp}) ^ {2} \quad \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \lambda \mathbf {x} + \mu \mathbf {y} \in A ^ {\perp}.
$$

Soit $(\mathbf{x},\mathbf{y})\in(A^{\blacktriangle})^{2}$ et $(\lambda,\mu)\in\mathbb{R}^{2}$ ; afin de prouver que $\lambda x+\mu y\in A^{\blacktriangle}$ , considérons un élément $z\in A$ et évaluons la quantité $\varphi_{0}(\lambda x+\mu y,z)$ . En vertu de la bilinéarité de $\varphi_{0}$ , on a 

$$
\varphi_ {0} (\lambda \mathbf {x} + \mu \mathbf {y}, \mathbf {z}) = \lambda \varphi_ {0} (\mathbf {x}, \mathbf {z}) + \mu \varphi_ {0} (\mathbf {y}, \mathbf {z}).
$$

Les éléments x et y étant dans $A^{\blacktriangle}$ , ils satisfont les relations $\varphi_{0}(\mathbf{x},\mathbf{z})=0$ et $\varphi_{0}(\mathbf{y},\mathbf{z})=0$ pour tout $\mathbf{z}\in A$ . On en déduit que $\varphi_{0}(\lambda\mathbf{x}+\mu\mathbf{y},\mathbf{z})=0$ pour tout $z\in A$ , ce qui prouve que $\lambda\mathbf{x}+\mu\mathbf{y}\in A^{\blacktriangle}$ . 

$\triangleq$ Dire qu'un élément $\mathbf{z} \in E$ appartient à $A^{\blacktriangleleft}$ signifie que 

$$
\forall \mathbf {y} \in A ^ {\blacktriangle} \quad \varphi_ {0} (\mathbf {z}, \mathbf {y}) = 0.
$$

Soit $\mathbf{x} \in A$ ; pour tout $\mathbf{y} \in A^{\blacktriangle}$ par définition de $A^{\blacktriangle}$ on a $\varphi_0(\mathbf{x}, \mathbf{y}) = 0$ . On en déduit que $\mathbf{x} \in A^{\blacktriangle\blacktriangle}$ ce qui prouve que $A \subset A^{\perp\perp}$ . 

Example Soient $E = \mathbb{R}_2[X]$ et $q: P \in \mathbb{R}_2[X] \mapsto P(0)P(1) \in \mathbb{R}$ . On a vu p. 451 que $q$ est une forme quadratique sur $\mathbb{R}_2[X]$ dont la forme polaire $\varphi_0: \mathbb{R}_2[X] \times \mathbb{R}_2[X] \to \mathbb{R}$ est définie par 

$$
\varphi_ {0} (P, Q) = \frac {1}{2} \bigl (P (0) Q (1) + P (1) Q (0) \bigr).
$$

Considérons comme sous-ensemble de $\mathbb{R}_{2}[X]$ le singleton $A=\{P\}$ où $P$ désigne le polynôme $P=X^{2}+X+1$ . Par définition, un polynôme $Q\in\mathbb{R}_{2}[X]$ appartient à $A^{\blacktriangle}$ si et seulement si $\varphi_{0}(P,Q)=0$ . On a donc 

$$
Q \in A ^ {\blacktriangle} \iff \frac {1}{2} (P (0) Q (1) + P (1) Q (0)) = 0.
$$

Compte tenu de l'expression du polynôme $P$ , on obtient 

$$
Q \in A ^ {\blacktriangle} \quad \Longleftrightarrow \quad Q (1) + 3 Q (0) = 0.
$$

En écrivant $Q$ dans la base canonique de $\mathbb{R}_{2}[X]$ sous la forme $Q = aX^{2} + bX + c$ avec $a, b$ et $c$ trois nombres réels, on a 

$$
Q \in A ^ {\blacktriangle} \quad \Longleftrightarrow \quad a + b + 4 c = 0.
$$

L'ensemble $A^{\blacktriangle}$ est par conséquent constitué des polynômes $Q$ de la forme $Q = (-b - 4c)X^{2} + bX + c$ ; c'est-à-dire de la forme $Q = b(X - X^{2}) + c(1 - 4X^{2})$ , $b$ et $c$ étant deux réels quelconques. On en conclut que 

$$
A ^ {\blacktriangle} = \operatorname{Vect} \{X - X ^ {2}, 1 - 4 X ^ {2} \}.
$$

De la même manière, un polynôme $R = \alpha X^{2} + \beta X + \gamma \in \mathbb{R}_{2}[X]$ appartiendra à $A^{\blacktriangle\blacktriangle}$ si et seulement si $^{(27)}$ 

$$
\left\{ \begin{array}{l} \varphi_ {0} (R, X - X ^ {2}) = 0 \\ \varphi_ {0} (R, 1 - 4 X ^ {2}) = 0 \end{array} \right.
$$

autrement dit, si et seulement si $\alpha + \beta - 2\gamma = 0$ . On en déduit que $R \in A^{\perp \perp}$ si et seulement si il est de la forme $R = \alpha(X^2 + \frac{1}{2}) + \beta(X + \frac{1}{2})$ , $\alpha$ et $\beta$ étant deux réels quelconques. On a donc $^{(28)}$ 

$$
A ^ {\perp \perp} = \operatorname{Vect} \left\{X ^ {2} + \frac {1}{2}, X + \frac {1}{2} \right\} = \operatorname{Vect} \left\{X ^ {2} - X, X ^ {2} + X + 1 \right\}.
$$

Avec cet exemple, on peut noter qu'en général l'inclusion $A \subset A^{\perp\perp}$ est stricte. 

DÉFINITION 8.10 (Noyau et cône isotrope)
Soient E un R-espace vectoriel et q une forme quadratique sur E.
✗ On appelle noyau de la forme quadratique q, l'ensemble $N(q) = E^{\perp}$ .
✗ On appelle cône isotrope de q, l'ensemble $C(q) = \{x \in E; q(x) = 0\}$ .
Les éléments du cône isotrope sont appelés des vecteurs isotropes. 

## Remarques

1. On a toujours $\mathbf{0} \in N(q)$ et $\mathbf{0} \in C(q)$ . 

2. Il ne faut pas confondre $N(q)$ et $C(q)$ . L'ensemble $N(q)$ est l'ensemble des vecteurs qui sont orthogonaux à tous les vecteurs de $E$ alors que $C(q)$ est l'ensemble des vecteurs qui sont orthogonaux à eux-mêmes. Ainsi, on a l'inclusion $N(q) \subset C(q)$ et cette inclusion est en général stricte: $N(q) \neq C(q)$ . 

Exemple · Considérons la forme quadratique définie sur $\mathbb{R}^{2}$ par 

$$
q: \mathbf {x} \in \mathbb {R} ^ {2} \mapsto x _ {1} ^ {2} - x _ {2} ^ {2}.
$$

La forme polaire de $q$ est l'application $\varphi_0:(\mathbf{x},\mathbf{y})\in (\mathbb{R}^2)^2\mapsto x_1y_1 - x_2y_2$ et le noyau $N(q)$ de la forme quadratique $q$ correspond à l'ensemble des éléments $\mathbf{x}\in \mathbb{R}^2$ tels que $x_{1}y_{1} - x_{2}y_{2} = 0$ pour tout $\mathbf{y}\in \mathbb{R}^2$ . En choisissant successivement $\mathbf{y} = (1,0)$ et $\mathbf{y} = (0,1)$ , on établit que le noyau de $q$ est $N(q) = \{\mathbf{0}\}$ . 

Le cône isotrope de cette forme quadratique $q$ n'est pas égal à $\{\mathbf{0}\}$ puisque l'élément $\mathbf{x} = (1,1)$ appartient à $C(q)$ (on vérifiera que $q(1,1) = 0$ ). Plus précisément, le cône isotrope $C(q)$ est 

$$
C (q) = \{\mathbf {x} \in \mathbb {R} ^ {2}; x _ {1} = x _ {2} \text {ou} x _ {1} = - x _ {2} \},
$$

c'est-à-dire $C(q)$ est la réunion de deux droites du plan qui sont la première et la seconde bissectrice. 

Intéressons-nous au cas où $E$ est un espace vectoriel de dimension finie $n$ . Étant donné une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ , à toute forme quadratique $q$ sur $E$ est associée une matrice $M \in \mathcal{S}_n(\mathbb{R})$ . Dire qu'un élément $\mathbf{x} \in E$ , représenté par la matrice colonne $X \in \mathbb{R}^n$ dans la base $\mathcal{B}$ , appartient au noyau de la forme quadratique $q$ signifie que 

$$
\forall \mathrm{Y} \in \mathbb {R} ^ {n} \quad {} ^ {t} \mathrm{YMX} = 0.
$$

En choisissant pour Y le vecteur Y = MX, on en déduit $^{(29)}$ que $\mathbf{x} \in N(q)$ si et seulement si MX = 0. Ainsi, en dimension finie, le noyau d'une forme quadratique correspond exactement au noyau de l'endomorphisme ayant la même matrice que la forme quadratique dans une même base donnée. En particulier, le théorème du rang $^{(30)}$ s'écrit dans le cadre de l'algèbre bilinéaire sous la forme suivante : « La dimension de E est la somme du rang de q et de la dimension du noyau de q ». Autrement dit, en dimension finie on a 

$$
\boxed {\dim (E) = \operatorname{rg} (q) + \dim (N (q)).}
$$

## 8.1.7 Bases orthogonales

Commençons par quelques rappels. Étant donnés un espace vectoriel $E$ et un ensemble $I$ , on appelle $^{(31)}$ famille de vecteurs indexée par $I$ toute application 

$$
i \in I \longmapsto \mathbf {v} _ {i} \in E.
$$

On la note $(\mathbf{v}_{i})_{i\in I}$ . L'ensemble de départ I est appelé ensemble des indices de la famille. Lorsque I est un ensemble fini (resp. infini), on dit que $(\mathbf{v}_{i})_{i\in I}$ est une famille finie (resp. infinie). 

DÉFINITION 8.11 Soit $\mathcal{F}$ une famille de vecteurs $^{(32)}$ d'un $\mathbb{R}$ -espace vectoriel $E$ et $q$ une forme quadratique sur $E$ de forme polaire associée $\varphi_0$ . 

✗ La famille F est dite q-orthogonale si 

$$
\forall (\mathbf {f}, \mathbf {f} ^ {\prime}) \in \mathcal {F} ^ {2} \quad \left(\mathbf {f} \neq \mathbf {f} ^ {\prime} \implies \varphi_ {0} (\mathbf {f}, \mathbf {f} ^ {\prime}) = 0\right).
$$

✗ La famille F est dite q-orthonormale si 

la famille $\mathcal{F}$ est $q$ -orthogonale et $\forall \mathbf{f} \in \mathcal{F} \quad \varphi_0(\mathbf{f}, \mathbf{f}) = 1$ . 

Remarque Une famille à un seul élément non nul sera considérée comme $q$ -orthogonale pour toute forme quadratique $q$ . 

## Exemples

1. Sur l'espace vectoriel $\mathcal{C}([0,1],\mathbb{R})$ des applications continues de $[0,1]$ dans $\mathbb{R}$ , l'application $\varphi : \mathcal{C}([0,1],\mathbb{R}) \times \mathcal{C}([0,1],\mathbb{R}) \to \mathbb{R}$ définie par 

$$
\varphi (f, g) = \int_ {0} ^ {1} f (t) g (t) \mathrm{d} t
$$

est une forme bilinéaire dont la forme quadratique associée est l'application $q: f \in \mathcal{C}([0,1],\mathbb{R}) \mapsto \int_{0}^{1} f(t)^{2} \, dt$ , voir p. 439. Considérons la famille $(f_n)_{n \in \mathbb{N}^*}$ de $\mathcal{C}([0,1],\mathbb{R})$ indexée par l'ensemble des entiers naturels non nuls et définie par 

$$
\forall n \in \mathbb {N} ^ {*} f _ {n}: t \in [ 0, 1 ] \longmapsto \cos (2 \pi n t).
$$

Pour tout $(n,m)\in (\mathbb{N}^{*})^{2}$ on a 

$$
\begin{array}{l} \varphi (f _ {n}, f _ {m}) = \int_ {0} ^ {1} \cos (2 \pi n t) \cos (2 \pi m t) \mathrm{d} t \\ \qquad = \frac {1}{2} \left(\int_ {0} ^ {1} \cos (2 \pi (n + m) t) \mathrm{d} t + \int_ {0} ^ {1} \cos (2 \pi (n - m) t) \mathrm{d} t\right). \end{array}
$$

Puisque pour tout réel $\lambda \neq 0$ on a $\int_0^1\cos (2\pi \lambda t)\mathrm{d}t = 0$ , on en déduit que lorsque $n\neq m$ on a $\varphi (f_n,f_m) = 0$ , ce qui montre que la famille $(f_{n})_{n\in \mathbb{N}^{*}}$ est une famille orthogonale. 

Cette famille n'est pas orthonormale puisque pour tout $n \in N^{*}$ on a 

$$
\varphi (f _ {n}, f _ {n}) = \frac {1}{2} \left(\int_ {0} ^ {1} \cos (4 \pi n t) \mathrm{d} t + \int_ {0} ^ {1} 1 \mathrm{d} t\right) = \frac {1}{2} \neq 1.
$$

Par contre, en considérant la famille $(g_n)_{n\in \mathbb{N}^*}$ définie par $g_{n} = \sqrt{2} f_{n}$ alors on a d'une part, pour tout couple $(n,m)\in (\mathbb{N}^{*})^{2}$ tel que $n\neq m$ la relation $\varphi (g_n,g_m) = 2\varphi (f_n,f_m) = 0$ et d'autre part, pour tout $n\in \mathbb{N}^*$ , la relation $\varphi (g_n,g_n) = 2\varphi (f_n,f_n) = 1$ . Ainsi, la famille $(g_{n})_{n\in \mathbb{N}^{*}}$ est orthonormale. 

2. Dans l'espace vectoriel $\mathbb{R}^4$ , la forme de Lorentz, voir p. 439, est la forme bilinéaire définie par 

$$
\varphi : (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {4} \times \mathbb {R} ^ {4} \longmapsto x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3} - c ^ {2} x _ {4} y _ {4}
$$

où $c$ désigne un paramètre réel. La base canonique de $\mathbb{R}^4$ , c'est-à-dire la famille finie $\{\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4\}$ , est une famille orthogonale pour cette forme bilinéaire puisque pour tout $(i,j) \in \{1,2,3,4\}^2$ avec $i \neq j$ on a $\varphi(\mathbf{e}_i, \mathbf{e}_j) = 0$ . Par contre, la famille $\{\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4\}$ n'est pas orthonormale pour la forme de Lorentz puisque on a $\varphi(\mathbf{e}_4, \mathbf{e}_4) = -c^2 \neq 1$ . 

Rappelons $^{(33)}$ qu'une famille finie $(\mathbf{v}_{i})_{i\in\{1,\ldots,p\}}$ ( $p\in N^{*}$ ) d'un espace vectoriel est dite liée s'il existe des réels $\alpha_{1},\ldots,\alpha_{p}$ , dont un au moins est non nul, tels que 

$$
\alpha_ {1} \mathbf {v} _ {1} + \alpha_ {2} \mathbf {v} _ {2} + \ldots + \alpha_ {p} \mathbf {v} _ {p} = 0.
$$

Si une famille finie n'est pas liée, on dit que c'est une famille libre (ou que les vecteurs de la familles sont linéairement indépendants). 

Ces définitions de familles liées et libres se généralisent aux familles infinies de la manière suivante : une famille infinie est libre si toutes ses sous-familles $^{(34)}$ finies sont libres, et une famille infinie est liée si elle n'est pas libre. 

Concernant les familles q-orthonormales, on a la proposition suivante. 

PROPOSITION 8.9 Soient E un R-espace vectoriel et q une forme quadratique sur E. Toute famille de vecteurs de E qui est q-orthonormale est une famille libre. 

Démonstration Soit $(\mathbf{v}_{i})_{i\in I}$ une famille de vecteurs de E qui est q-orthogonale. Si cette famille est une famille infinie, pour montrer que c'est une famille libre, il faut montrer que toutes ses sous-familles finies sont libres. Ainsi, si on montre que toute famille finie de vecteurs de E qui est q-orthonormale est une famille libre alors la proposition sera démontrée aussi bien pour les familles finies que pour les familles infinies. 

Considérons une famille finie $\mathcal{F} = \{\mathbf{v}_1, \ldots, \mathbf{v}_p\}$ ( $p \in \mathbb{N}^*$ ) $q$ -orthonormale. Supposons qu'il existe des réels $\lambda_1, \ldots, \lambda_p$ tels que $\lambda_1\mathbf{v}_1 + \cdots + \lambda_p\mathbf{v}_p = 0$ . Pour tout $k \in \{1, \ldots, p\}$ , on a 

$$
\varphi_ {0} (\lambda_ {1} \mathbf {v} _ {1} + \dots + \lambda_ {p} \mathbf {v} _ {p}, \mathbf {v} _ {k}) = 0.
$$

La bilinéarité de l'application $\varphi_0$ implique que 

$$
\lambda_ {1} \varphi_ {0} (\mathbf {v} _ {1}, \mathbf {v} _ {k}) + \dots + \lambda_ {p} \varphi_ {0} (\mathbf {v} _ {p}, \mathbf {v} _ {k}) = 0.
$$

Puisque la famille $\mathcal{F}$ est orthonormale, tous les termes $\varphi_0(\mathbf{v}_i,\mathbf{v}_k)$ sont nuls, excepté celui correspondant à $i = k$ qui vaut 1. On en déduit que $\lambda_{k} = 0$ pour tout $k\in \{1,\ldots ,p\}$ . Cela montre que tous les $\lambda_{k}$ sont nuls : la famille $\{\mathbf{v}_1,\dots ,\mathbf{v}_p\}$ est libre. 

Une famille peut être $q$ -orthogonale sans pour autant être libre. Par exemple la famille $\{(1,1),(2,2)\}$ de $\mathbb{R}^2$ est $q$ -orthogonale pour la forme quadratique $q(\mathbf{x}) = x_1^2 - x_2^2$ mais cette famille n'est manifestement pas libre puisque l'un des vecteurs est le double de l'autre. 

## Cas de la dimension finie

Dans le cas où l'on considère un R-espace vectoriel de dimension finie, certaines familles de vecteurs jouent un rôle particulier : ce sont les bases. 

DÉFINITION 8.12 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension finie et $q$ une forme quadratique sur $E$ . On dit qu'une base $\mathcal{B}$ de $E$ est $q$ -orthogonale (resp. $q$ -orthonormale) si la famille $\mathcal{B}$ est $q$ -orthogonale (resp. $q$ -orthonormale). 

Si on dispose d'une base $\mathcal{B} = (\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_n)$ de $E$ qui est $q$ -orthonormale alors on peut facilement déterminer la matrice de la forme quadratique $q$ dans cette base : par définition, cette matrice est celle de la forme polaire $\varphi_0$ associée à la forme quadratique $q$ . Les coefficients de cette matrice sont donc les réels $\varphi_0(\mathbf{e}_i, \mathbf{e}_j)$ . Puisque la famille $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_n\}$ est $q$ -orthonormale, tous les termes $\varphi_0(\mathbf{e}_i, \mathbf{e}_j)$ sont nuls sauf ceux correspondant à $i = j$ qui valent 1. La matrice de la forme quadratique est donc la matrice identité. On a démontré la proposition suivante. 

PROPOSITION 8.10 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension finie et $q$ une forme quadratique sur $E$ . La matrice de $q$ dans une base $q$ -orthonormale est la matrice identité. 

Remarque La matrice de q dans une base q-orthogonale est une matrice diagonale. 

En dimension finie, si $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ est une base de $E$ alors d'après la relation (2) p. 440, on a 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \varphi_ {0} (\mathbf {x}, \mathbf {x}) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} x _ {i} x _ {j} \varphi_ {0} (\mathbf {e} _ {i}, \mathbf {e} _ {j}),
$$

où $x_1, \ldots, x_n$ désignent les composantes de $\mathbf{x}$ dans la base $\mathcal{B}$ . Si la base considérée est $q$ -orthogonale alors tous les coefficients $\varphi_0(\mathbf{e}_i, \mathbf{e}_j)$ sont nuls sauf lorsque $i = j$ où ils valent $q(\mathbf{e}_i)$ . On a donc 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \sum_ {i = 1} ^ {n} x _ {i} ^ {2} q (\mathbf {e} _ {i}).
$$

Lorsque la base considérée est $q$ -orthonormale, les coefficients $q(\mathbf{e}_i)$ sont égaux à 1 et on a 

$$
\forall \mathbf {x} \in E q (\mathbf {x}) = \sum_ {i = 1} ^ {n} x _ {i} ^ {2}.
$$

On voit donc quel est l'intérêt de disposer d'une base $q$ -orthonormale (ou $q$ -orthogonale) : la donnée des images d'une telle base par $q$ permet de connaître l'image de n'importe quel élément de $E$ . 

Étant donné une forme quadratique, une question que l'on peut se poser est de savoir s'il existe toujours une base orthogonale pour cette forme quadratique. Le théorème suivant apporte la réponse. 

THÉORÈME 8.1 Soient E un R-espace vectoriel de dimension finie et q une forme quadratique sur E. L'espace vectoriel E admet une base q-orthogonale. 

Démonstration On procède par récurrence sur la dimension de $E$ . Pour tout $n \in \mathbb{N}^*$ , on va prouver l'assertion $(\mathcal{P}_n)$ suivante : 

« Pour tout R-espace vectoriel E de dimension n et toute forme quadratique q sur E, il existe une base q-orthogonale de E. » 

$\triangleright$ Si $n = 1$ alors une base d'un $\mathbb{R}$ -espace vectoriel de dimension $n = 1$ est formé par n'importe quel élément non nul de $E$ . Pour toute forme quadratique, une telle base est $q$ -orthogonale : la propriété $(\mathcal{P}_1)$ est donc vraie. 

$\triangleright$ Supposons la propriété $(\mathcal{P}_n)$ vraie pour un entier $n \in \mathbb{N}^*$ et montrons que cela entraîne que la propriété $(\mathcal{P}_{n+1})$ est vraie. Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension $n+1$ et $q$ une forme quadratique sur $E$ . Si $q$ est l'application nulle alors toute base de $E$ est $q$ -orthogonale. Intéressons-nous au cas où $q$ n'est pas l'application nulle : il existe $\mathbf{v} \in E$ tel que $q(\mathbf{v}) \neq 0$ . La forme polaire $\varphi_0$ associée à $q$ étant bilinéaire, l'application $f: \mathbf{x} \in E \mapsto \varphi_0(\mathbf{v}, \mathbf{x})$ est une forme linéaire. Ce n'est pas l'application nulle car $f(\mathbf{v}) = \varphi_0(\mathbf{v}, \mathbf{v}) = q(\mathbf{v})$ et $q(\mathbf{v}) \neq 0$ . Le noyau $H$ de cette forme linéaire $^{(35)}$ est un sous-espace vectoriel de $E$ de dimension $^{(36)}$ $n$ . D'après l'hypothèse de récurrence $(\mathcal{P}_n)$ , il existe une base $(\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_n)$ de $H$ orthogonale pour la forme quadratique $^{(37)}$ $q|_H$ . Ainsi, la famille $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_n, \mathbf{v}\}$ est une base $q$ -orthogonale de $E$ : la propriété $(\mathcal{P}_{n+1})$ est vraie. 

Jusqu'à présent nous avons utilisé les propriétés matricielles (produit d'une matrice par un vecteur, changement de bases, etc.) afin d'obtenir des résultats sur les formes bilinéaires ou quadratiques. Ici, c'est le contraire : la formulation du théorème 8.1 sous forme matricielle implique le résultat suivant. 

PROPOSITION 8.11 Toute matrice symétrique réelle est congrue à une matrice diagonale. En d'autres termes, pour toute matrice A ∈ S_n(R) il existe une matrice P telle que ${}^t$ PAP soit diagonale. De plus, la matrice P est inversible. 

Démonstration À toute matrice $\mathbf{A} \in \mathcal{S}_n(\mathbb{R})$ , on peut associer la forme quadratique $q$ sur $\mathbb{R}^n$ définie par 

$$
\forall \mathbf {x} \in \mathbb {R} ^ {n} q (\mathbf {x}) = ^ {t} \mathrm{XAX},
$$

le vecteur X correspondant à la matrice colonne dont les éléments sont les composantes du vecteur x dans la base canonique de $R^{n}$ . D'après le théorème 8.1, il existe une base B de $R^{n}$ qui est q-orthogonale. La matrice D représentant la forme quadratique q dans cette base q-orthogonale est diagonale $^{(38)}$ . Si P désigne la matrice de passage de la base canonique de $R^{n}$ à la base B alors P est une matrice inversible $^{(39)}$ et on a $D = {}^{t}PAP$ . La matrice ${}^{t}PAP$ est donc diagonale. 

## 8.1.8 Décomposition en somme de carrés de formes linéaires

## Quelques notions sur l'ensemble des formes linéaires

L'ensemble $\mathcal{L}(E,\mathbb{R})$ des formes linéaires sur un $\mathbb{R}$ -espace vectoriel $E$ possède lui-même une structure de $\mathbb{R}$ -espace vectoriel. Cet espace vectoriel $\mathcal{L}(E,\mathbb{R})$ est généralement noté $E^{*}$ et est appelé le dual algébrique $^{(40)}$ de $E$ . 

Intéressons-nous au cas où l'espace vectoriel $E$ est un espace vectoriel de dimension finie $n$ . Le dual $E^*$ est un espace vectoriel de dimension finie et on a $^{(41)}$ dim $E = \dim E^*$ . Considérons une base $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ et définissons $n$ formes linéaires $\mathbf{e}_j^*, j \in \{1, \ldots, n\}$ par 

$$
\forall j \in \{1, \dots , n \} \quad \mathbf {e} _ {j} ^ {*}: \mathbf {x} \longmapsto x _ {j} \in \mathbb {R},
$$

où les réels $x_1, \ldots, x_n$ désignent les composantes de $\mathbf{x}$ dans la base $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ . Les formes linéaires $\mathbf{e}_j^*$ sont caractérisées par les valeurs qu'elles prennent sur une base de $E$ . On a $^{(42)}$ 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \mathbf {e} _ {j} ^ {*} (\mathbf {e} _ {i}) = \delta_ {i j}.
$$

Il est aisé de vérifier que les $n$ formes linéaires $\mathbf{e}_{1}^{*},\ldots,\mathbf{e}_{n}^{*}$ sont linéairement indépendantes. Puisque l'espace vectoriel $E^{*}$ des formes linéaires sur $E$ est un espace vectoriel de dimension $n$ , on en déduit que la famille $(\mathbf{e}_{1}^{*},\ldots,\mathbf{e}_{n}^{*})$ est une base de $E^{*}$ . 

PROPOSITION 8.12 Soient $E$ un espace vectoriel de dimension finie et $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ une base de $E$ . La famille de formes linéaires $\{\mathbf{e}_1^*, \ldots, \mathbf{e}_n^*\}$ définie par 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \mathbf {e} _ {j} ^ {*} (\mathbf {e} _ {i}) = \delta_ {i j}.
$$

est une base de $E^{*}$ . Cette base est appelée la base duale de $\mathcal{B}$ . 

Le principe des méthodes dite « par dualité » est d'obtenir des informations sur un vecteur $x \in E$ à partir des images de ce vecteur par des formes linéaires sur E. La proposition suivante en est l'illustration. 

PROPOSITION 8.13 Soit x un élément d'un espace vectoriel E de dimension finie. On a l'équivalence 

$$
(\forall f \in E ^ {*} \quad f (\mathbf {x}) = 0) \quad \Longleftrightarrow \quad \mathbf {x} = \mathbf {0}.
$$

Démonstration Considérons une base $(\mathbf{e}_{1},\ldots,\mathbf{e}_{n})$ de E et désignons par $x_{1}$ , $x_{2}$ , $\ldots$ , $x_{n}$ les composantes de x dans cette base. Par définition des formes linéaires $e_{i}^{*}$ , on a $\mathbf{e}_{i}^{*}(\mathbf{x}) = x_{i}$ pour tout $i \in \{1, \ldots, n\}$ . Si pour toute forme linéaire $f \in E^{*}$ on a $f(\mathbf{x}) = 0$ alors en considérant le cas particulier des formes linéaires $e_{i}^{*}$ on obtient $\mathbf{e}_{i}^{*}(\mathbf{x}) = 0$ pour tout $i \in \{1, \ldots, n\}$ . Comme $\mathbf{e}_{i}^{*}(x) = x_{i}$ , toutes les composantes de x sont nulles et par conséquent x = 0. La réciproque est évidente $^{(43)}$ : l'image du vecteur nul par une forme linéaire est le réel 0. □ 

Nous avons construit, pour toute base de $E$ , une base de $E^{*}$ appelée base duale. La proposition suivante montre qu'inversement, à partir d'une base $\widetilde{\mathcal{B}}$ de $E^{*}$ , il est possible de trouver une base de $E$ dont $\widetilde{\mathcal{B}}$ est la base duale. 

PROPOSITION 8.14 Soient $E$ un espace vectoriel de dimension finie et $\widetilde{\mathcal{B}} = (f_1, \ldots, f_n)$ qui est une base de $E^*$ . Il existe une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ telle que $\widetilde{\mathcal{B}}$ soit la base duale de $\mathcal{B}$ , c'est-à-dire telle que 

$$
\forall i \in \{1, \dots , n \} f _ {i} = \mathbf {e} _ {i} ^ {*}.
$$

Démonstration Puisque $\widetilde{\mathcal{B}}$ est une base de l'espace vectoriel $E^{*}$ , en utilisant la proposition 8.12, on peut construire $(f_{1}^{*},\ldots ,f_{n}^{*})$ la base duale de $\widetilde{\mathcal{B}}$ qui est une base de l'espace vectoriel $(E^{*})^{*}$ . Montrons que l'application 

$$
\begin{array}{c} \Phi : E \longrightarrow (E ^ {*}) ^ {*} \\ \mathbf {x} \longmapsto \varphi_ {\mathbf {x}} \quad \text { où } \quad \varphi_ {\mathbf {x}}: f \in E ^ {*} \mapsto f (\mathbf {x}) \in \mathbb {R} \end{array}
$$

est un isomorphisme, c'est-à-dire une application linéaire bijective. Cela établira que les deux espaces vectoriels $E$ et $(E^{*})^{*}$ sont isomorphes. 

$\geq$ Pour montrer que l'application $\Phi$ est un isomorphisme, commençons par remarquer que l'application $\Phi$ est linéaire : pour tous $(\lambda, \mu) \in \mathbb{R}^2$ et $(\mathbf{x}, \mathbf{y}) \in E^2$ , $\Phi(\lambda \mathbf{x} + \mu \mathbf{y})$ est l'application qui à une forme linéaire $f \in E^*$ associe le réel $f(\lambda \mathbf{x} + \mu \mathbf{y})$ . Ainsi pour toute application linéaire $f$ , on a 

$$
\begin{array}{r l} \Phi (\lambda \mathbf {x} + \mu \mathbf {y}) (f) & = f (\lambda \mathbf {x} + \mu \mathbf {y}) = \lambda f (\mathbf {x}) + \mu f (\mathbf {y}) \\ & = \lambda \Phi (\mathbf {x}) (f) + \mu \Phi (\mathbf {y}) (f) = (\lambda \Phi (\mathbf {x}) + \mu \Phi (\mathbf {y})) (f), \end{array}
$$

autrement dit, $\Phi (\lambda \mathbf{x} + \mu \mathbf{y}) = \lambda \Phi (\mathbf{x}) + \mu \Phi (\mathbf{y}).$ 

Montrons ensuite que l'application $\Phi$ est injective $^{(44)}$ : si $\Phi(\mathbf{x}) = 0$ alors pour toute application linéaire $f \in E^{*}$ , on a $f(\mathbf{x}) = 0$ . D'après la proposition 8.13, cela implique que $\mathbf{x} = \mathbf{0}$ : l'application $\Phi$ est donc bien injective. 

Les dimensions des espaces vectoriels $E$ et $(E^{*})^{*}$ étant identiques, on en déduit que $\Phi$ est une application linéaire bijective, et par conséquent un isomorphisme de $E$ sur $(E^{*})^{*}$ . 

$\triangleq$ La famille $(f_1^*, \ldots, f_n^*)$ est une base de l'espace vectoriel $(E^*)^*$ , en utilisant l'isomorphisme $\Phi$ , la famille $\{\Phi^{-1}(f_1^*), \ldots, \Phi^{-1}(f_n^*)\}$ est (45) une base de l'espace vectoriel $E$ . Il ne reste plus qu'à montrer que cette base vérifie la condition donnée dans la proposition 8.14, i.e. à montrer que 

$$
\forall i \in \{1, \dots , n \} \quad \left(\Phi^ {- 1} (f _ {i} ^ {*})\right) ^ {*} = f _ {i}.
$$

Soit $i \in \{1, \ldots, n\}$ un entier fixé. Pour montrer que les deux formes linéaires $\left(\Phi^{-1}(f_i^*)\right)^*$ et $f_i$ sont égales, il suffit de prouver qu'elles agissent de la même façon sur une base donnée de $E$ . Considérant la base $(\Phi^{-1}(f_1^*), \ldots, \Phi^{-1}(f_n^*))$ de $E$ , il suffit donc de montrer que : 

$$
\forall j \in \{1, \dots , n \} \quad \left(\Phi^ {- 1} (f _ {i} ^ {*})\right) ^ {*} (\Phi^ {- 1} (f _ {j} ^ {*})) = f _ {i} (\Phi^ {- 1} (f _ {j} ^ {*})).\tag{12}
$$

Tout d'abord, par définition d'une base duale, on a 

$$
\forall j \in \{1, \dots , n \} \quad \left(\Phi^ {- 1} (f _ {i} ^ {*})\right) ^ {*} (\Phi^ {- 1} (f _ {j} ^ {*})) = \delta_ {i j}.\tag{13}
$$

D'autre part, par définition de l'application $\Phi$ , on a $\Phi(\mathbf{x})(f) = f(\mathbf{x})$ pour tous $\mathbf{x} \in E$ et $f \in E^{*}$ . En particulier, pour $\mathbf{x} = \Phi^{-1}(f_{j}^{*})$ et pour $f = f_{i}$ on a $\Phi(\Phi^{-1}(f_{j}^{*})) (f_{i}) = f_{i} (\Phi^{-1}(f_{j}^{*}))$ . On obtient donc 

$$
\forall j \in \{1, \dots , n \} f _ {i} (\Phi^ {- 1} (f _ {j} ^ {*})) = f _ {j} ^ {*} (f _ {i}) = \delta_ {i j}.\tag{14}
$$

Les relations (13) et (14) établissent la relation (12) et termine la démonstration. 

PROPOSITION 8.15 Soient E un espace vectoriel de dimension finie $n \in N^{*}$ et $\{f_{1}, \ldots, f_{r}\}$ une famille de r formes linéaires indépendantes. On a 

$$
\dim \left(\bigcap_ {i = 1} ^ {r} \operatorname{Ker} (f _ {i})\right) = n - r.
$$

Démonstration D'après le théorème de la base incomplète $^{(46)}$ , la famille libre $\{f_1, \ldots, f_r\}$ de l'espace vectoriel $E^*$ peut être complétée en une base $\widetilde{\mathcal{B}} = (f_1, f_2, \ldots, f_n)$ de $E^*$ . D'après la proposition 8.14, il existe une base $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ dont la base duale est $\widetilde{\mathcal{B}}$ . 

Soit $\mathbf{x}$ un élément de $E$ dont la décomposition dans la base $\mathcal{B}$ est $\mathbf{x} = \sum_{j=1}^{n} x_j \mathbf{e}_j$ avec $(x_1, \ldots, x_n) \in \mathbb{R}^n$ . On a les équivalences suivantes : 

$$
\begin{array}{r c l l} \mathbf {x} \in \bigcap_ {i = 1} ^ {r} \mathrm{Ker} (f _ {i}) & \Longleftrightarrow & \forall i \in \{1, \ldots , r \} & f _ {i} (\mathbf {x}) = 0 \\ & \Longleftrightarrow & \forall i \in \{1, \ldots , r \} & f _ {i} \Big (\sum_ {j = 1} ^ {n} x _ {j} \mathbf {e} _ {j} \Big) = 0 \\ & \Longleftrightarrow & \forall i \in \{1, \ldots , r \} & \sum_ {j = 1} ^ {n} x _ {j} f _ {i} (\mathbf {e} _ {j}) = 0 \end{array}
$$

Puisque $\widetilde{\mathcal{B}}$ est la base duale de la base $\mathcal{B}$ , d'après la proposition 8.12, on a pour tout $(i,j)\in\{1,\ldots,n\}^{2}$ l'égalité $f_{i}(\mathbf{e}_{j})=\delta_{ji}$ , de sorte que 

$$
\begin{array}{l l} \mathbf {x} \in \bigcap_ {i = 1} ^ {r} \operatorname{Ker} (f _ {i}) & \Longleftrightarrow \quad \forall i \in \{1, \ldots , r \} \quad x _ {i} = 0 \\ & \Longleftrightarrow \quad \mathbf {x} \in \operatorname{Vect} \{\mathbf {e} _ {r + 1}, \ldots , \mathbf {e} _ {n} \}. \end{array}
$$

Autrement dit on a montré que $\bigcap_{i=1}^{r} \operatorname{Ker}(f_i) = \operatorname{Vect}\{\mathbf{e}_{r+1}, \ldots, \mathbf{e}_n\}$ . Les $n - r$ vecteurs $\mathbf{e}_{r+1}, \ldots, \mathbf{e}_n$ étant des vecteurs linéairement indépendants $^{(47)}$ , l'espace vectoriel $\operatorname{Vect}\{\mathbf{e}_{r+1}, \ldots, \mathbf{e}_n\}$ est de dimension $n - r$ ce qui termine la preuve. $\square$ 

## Remarques

1. Un sous-espace vectoriel de dimension n-1 d'un espace vectoriel E de dimension n est appelé un hyperplan de E. Par exemple, les hyperplans de $R^{3}$ sont les plans vectoriels alors que les hyperplans de $R^{2}$ correspondent aux droites vectorielles. La proposition 8.15 affirme (en prenant r=1) que le noyau d'une forme linéaire non nulle est un hyperplan. 

2. Il existe un résultat plus général que celui énoncé dans la proposition 8.15 (mais qui ne sera pas utilisé dans ce cours) affirmant que tout sous-espace vectoriel de dimension n - r d'un espace vectoriel de dimension n est l'intersection de r noyaux de formes linéaires indépendantes. Par exemple, tout hyperplan est le noyau d'une forme linéaire non nulle. 

## .Exemples

1. L'application $(x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto a_{1}x_{1} + a_{2}x_{2} \in \mathbb{R}$ où $(a_{1}, a_{2}) \in \mathbb{R}^{2}$ est une forme linéaire sur $\mathbb{R}^{2}$ . Elle est non nulle si $(a_{1}, a_{2}) \neq (0, 0)$ . Dans ce cas, son noyau, qui est l'ensemble $\{(x_{1}, x_{2}) \in \mathbb{R}^{2} ; a_{1}x_{1} + a_{2}x_{2} = 0\}$ est un espace vectoriel de dimension 1. 

2. Étant donnés deux vecteurs $\mathbf{a} = (a_{1}, a_{2}, a_{3})$ et $\mathbf{b} = (b_{1}, b_{2}, b_{3})$ dans $\mathbb{R}^{3}$ , les deux applications $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3} \mapsto a_{1}x_{1} + a_{2}x_{2} + a_{3}x_{3} \in \mathbb{R}$ et $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3} \mapsto b_{1}x_{1} + b_{2}x_{2} + b_{3}x_{3} \in \mathbb{R}$ sont deux formes linéaires sur $\mathbb{R}^{3}$ . Elles sont indépendantes si les 2 vecteurs $\mathbf{a}$ et $\mathbf{b}$ sont indépendants. La proposition 8.15 indique que l'ensemble 

$$
\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}; a _ {1} x _ {1} + a _ {2} x _ {2} + a _ {3} x _ {3} = 0 \quad \text { et } \quad b _ {1} x _ {1} + b _ {2} x _ {2} + b _ {3} x _ {3} = 0 \}
$$

est un espace vectoriel de dimension 1. 

## Le théorème de Gauss

Le premier exemple de forme quadratique en dimension finie que l'on a vu p. 450 est l'application $\mathbf{x} \in \mathbb{R}^3 \mapsto x_1^2 + x_2^2 + x_3^2$ . Sur $\mathbb{R}^4$ , on a introduit la forme quadratique de Lorentz définie par $\mathbf{x} \in \mathbb{R}^4 \mapsto x_1^2 + x_2^2 + x_3^2 - c^2x_4^2$ . Ces deux formes quadratiques sont des sommes de formes quadratiques « simples » du type $\mathbf{x} \in \mathbb{R}^n \mapsto x_i^2$ . La forme quadratique sur $\mathbb{R}^2$ définie par $q: \mathbf{x} \in \mathbb{R}^2 \mapsto 4x_1x_2$ n'a pas, semble-t-il, cette structure. Néanmoins, pour tout $(x_1, x_2) \in \mathbb{R}^2$ en écrivant $4x_1x_2 = (x_1 + x_2)^2 - (x_1 - x_2)^2$ on en déduit que la forme quadratique $q$ peut aussi s'écrire comme la somme de « carrés ». Ce résultat se généralise à toutes les formes quadratiques sur un espace vectoriel de dimension finie et la méthode pour déterminer la décomposition est appelée la méthode de Gauss. Nous allons maintenant décrire cette méthode. 

Nous avons établi à la p. 453 que toute forme quadratique sur un R-espace vectoriel E de dimension n peut s'écrire sous la forme $^{(48)}$ 

$$
q (\mathbf {x}) = \sum_ {i = 1} ^ {n} a _ {i i} x _ {i} ^ {2} + \sum_ {i = 1} ^ {n} \sum_ {j = i + 1} ^ {n} a _ {i j} x _ {i} x _ {j},
$$

chaque $a_{ij}, (i,j) \in \{1, \ldots, n\}^2$ désignant un nombre réel et les $x_i, i \in \{1, \ldots, n\}$ désignant les coefficients de $\mathbf{x} \in E$ dans une base fixée de $E$ . 

GAUSS, Carl-Friedrich (1777, Brunswick - 1855, Göttingen). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/0fcdd32cf203147eba8bacb2913169e2c94199ec800846f65d7e821914493738.jpg)


Carl-Friedrich Gauss a soutenu en 1799 une thèse sur le théorème fondamental de l'algèbre : « tout polynôme sur le corps des nombres complexes a au moins un zéro » dont il apporta une preuve rigoureuse. Il s'intéressa aussi à la géométrie non euclidienne et étudia les surfaces. Le nom de Gauss est également attaché au domaine des probabilités avec la loi de Gauss ou loi normale. En tant que physicien, ses travaux les plus remarquables concernent la mesure des grandeurs magnétiques et en particulier l'induction magnétique. 

Afin de faire apparaître uniquement des « carrés », on va utiliser une méthode connue sous le nom de méthode de Gauss $^{(49)}$ . Selon les coefficients $a_{ij}$ , deux cas sont à envisager. 

$\triangleq$ Premier cas : il existe au moins un entier $i$ tel que $a_{ii} \neq 0$ ; supposons qu'il s'agisse de $a_{11}$ . En notant $\mathbf{x}' = (x_2, \ldots, x_n)$ , on écrit dans un premier temps $q$ sous la forme : 

$$
q (\mathbf {x}) = a _ {1 1} x _ {1} ^ {2} + x _ {1} B (\mathbf {x} ^ {\prime}) + C (\mathbf {x} ^ {\prime}),
$$

où B est une forme linéaire sur un espace vectoriel de dimension n-1 et C une forme quadratique sur un espace vectoriel de dimension n-1. La forme quadratique q peut ensuite s'écrire comme la somme du carré d'une forme linéaire et d'une forme quadratique en $x'$ de la manière suivante : 

$$
q (\mathbf {x}) = a _ {1 1} \left(x _ {1} + \frac {B \left(\mathbf {x} ^ {\prime}\right)}{2 a _ {1 1}}\right) ^ {2} + \left(C \left(\mathbf {x} ^ {\prime}\right) - \frac {B \left(\mathbf {x} ^ {\prime}\right) ^ {2}}{4 a _ {1 1}}\right).
$$

$\triangleright$ Deuxième cas : tous les termes $a_{ii}$ sont nuls et il existe un coefficient $a_{ij}$ , $i \neq j$ , non nul $^{(50)}$ . Supposons qu'il s'agisse de $a_{12}$ . En notant $\mathbf{x}'' = (x_3, \ldots, x_n)$ , on écrit dans un premier temps $q$ sous la forme : 

$$
q (\mathbf {x}) = a _ {1 2} x _ {1} x _ {2} + x _ {1} B \left(\mathbf {x} ^ {\prime \prime}\right) + x _ {2} C \left(\mathbf {x} ^ {\prime \prime}\right) + D \left(\mathbf {x} ^ {\prime \prime}\right),
$$

où B et C sont des formes linéaires et D une forme quadratique. On écrit ensuite q comme la somme de deux carrés de forme linéaire et d'une forme quadratique en x'' de la façon suivante : 

$$
\begin{array}{r l} & q (\mathbf {x}) = a _ {1 2} \bigg (x _ {1} + \frac {C (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg) \bigg (x _ {2} + \frac {B (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg) + \bigg (D (\mathbf {x} ^ {\prime \prime}) - \frac {B (\mathbf {x} ^ {\prime \prime}) C (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg) \\ & \qquad = \frac {a _ {1 2}}{4} \bigg (\bigg (x _ {1} + x _ {2} + \frac {B (\mathbf {x} ^ {\prime \prime}) + C (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg) ^ {2} - \bigg (x _ {1} - x _ {2} + \frac {C (\mathbf {x} ^ {\prime \prime}) - B (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg) ^ {2} \bigg) \\ & \qquad + \bigg (D (\mathbf {x} ^ {\prime \prime}) - \frac {B (\mathbf {x} ^ {\prime \prime}) C (\mathbf {x} ^ {\prime \prime})}{a _ {1 2}} \bigg). \end{array}
$$

On peut itérer alors ce processus pour décomposer une forme quadratique comme la somme de carrés de formes linéaires sur l'espace vectoriel E et d'une forme quadratique sur un espace vectoriel de dimension m < n. Au terme du processus, on a démontré le théorème suivant. 

THÉORÈME 8.2 (Théorème de Gauss)
Soit q une forme quadratique sur un R-espace vectoriel E de dimension n.
Les assertions suivantes sont équivalentes :
- le rang de q est égal à r ;
- il existe r formes linéaires indépendantes $^{(51)}$ f $_{1}$ , f $_{2}$ ,... ,f $_{r}$ sur E et il existe r réels non nuls γ $_{1}$ , γ $_{2}$ ,... ,γ $_{r}$ tels que
q = ∑ $_{i=1}^{r} \gamma_{i}f_{i}^{2}$ . 

Démonstration La construction qui a été effectuée en préambule indique que la première assertion implique la seconde. Montrons la réciproque; supposons qu'il existe $r$ formes linéaires indépendantes $f_{1}, f_{2}, \ldots, f_{r}$ et qu'il existe $r$ réels non nuls $\gamma_{1}, \gamma_{2}, \ldots, \gamma_{r}$ tels que $q = \sum_{i=1}^{r} \gamma_{i} f_{i}^{2}$ . D'après le théorème de la base incomplète $^{(52)}$ , la famille $\{f_{1}, \ldots, f_{r}\}$ de l'espace vectoriel $E^{*}$ , qui est une famille libre, peut être complétée en une base $\widetilde{\mathcal{B}} = (f_{1}, f_{2}, \ldots, f_{n})$ de $E^{*}$ . D'après la proposition 8.14, il existe une base $\mathcal{B} = (\mathbf{e}_{1}, \ldots, \mathbf{e}_{n})$ de $E$ dont la base duale est $\widetilde{\mathcal{B}}$ . Déterminons la matrice de $q$ dans cette base en évaluant $\varphi_{0}(\mathbf{e}_{i}, \mathbf{e}_{j})$ pour tout $(i, j) \in \{1, \ldots, n\}^{2}$ où $\varphi_{0}$ est la forme polaire de $q$ définie par 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \varphi_ {0} (\mathbf {x}, \mathbf {y}) = \sum_ {k = 1} ^ {r} \gamma_ {k} f _ {k} (\mathbf {x}) f _ {k} (\mathbf {y}).
$$

Par définition d'une base duale $^{(53)}$ on a $f_i(\mathbf{e}_j) = \delta_{ij}$ pour tout $(i,j) \in \{1,\ldots,n\}^2$ et par conséquent 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \varphi_ {0} (\mathbf {e} _ {i}, \mathbf {e} _ {j}) = \sum_ {k = 1} ^ {r} \gamma_ {k} \delta_ {i k} \delta_ {j k}.
$$

On a $\delta_{ik} \neq 0$ si et seulement si $k = i$ et $\delta_{jk} \neq 0$ si et seulement si $k = j$ donc $\varphi_0(\mathbf{e}_i, \mathbf{e}_j) \neq 0$ si et seulement si $i = j$ . La matrice de $q$ dans la base $\mathcal{B}$ est donc diagonale. De plus, pour tout $i \in \{1, \ldots, r\}$ on a $\varphi_0(\mathbf{e}_i, \mathbf{e}_i) = \gamma_i$ et pour tout $i \in \{r + 1, \ldots, n\}$ on a $\varphi_0(\mathbf{e}_i, \mathbf{e}_i) = 0$ . La matrice est donc composée sur la diagonale des réels non nuls $\gamma_1, \gamma_2, \ldots, \gamma_r$ , complétée par des 0. Le rang d'une telle matrice est $r$ . 

## Exemples

1. Décomposons en utilisant la méthode de Gauss la forme quadratique q définie sur $R^{3}$ par 

$$
q (\mathbf {x}) = x _ {1} ^ {2} + 2 x _ {2} ^ {2} + 8 x _ {3} ^ {2} - 2 x _ {1} x _ {2} + 4 x _ {1} x _ {3}.
$$

On a 

$$
\begin{array}{r l} & {q (\mathbf {x}) = x _ {1} ^ {2} + x _ {1} (- 2 x _ {2} + 4 x _ {3}) + 2 x _ {2} ^ {2} + 8 x _ {3} ^ {2}} \\ & {\quad = \left((x _ {1} ^ {2} + 2 x _ {1} (2 x _ {3} - x _ {2}) + (2 x _ {3} - x _ {2}) ^ {2}\right) - (2 x _ {3} - x _ {2}) ^ {2} + 2 x _ {2} ^ {2} + 8 x _ {3} ^ {2}} \\ & {\quad = (x _ {1} + 2 x _ {3} - x _ {2}) ^ {2} + 4 x _ {3} ^ {2} + x _ {2} ^ {2} + 4 x _ {2} x _ {3} = (x _ {1} + 2 x _ {3} - x _ {2}) ^ {2} + (x _ {2} + 2 x _ {3}) ^ {2}.} \end{array}
$$

On a donc $q(\mathbf{x}) = f_1(\mathbf{x})^2 + f_2(\mathbf{x})^2$ où $f_1(\mathbf{x}) = x_1 + 2x_3 - x_2$ et $f_1(\mathbf{x}) = x_2 + 2x_3$ . 2. Décomposons en utilisant la méthode de Gauss la forme quadratique $q$ définie sur $\mathbb{R}^4$ par 

$$
q (\mathbf {x}) = x _ {1} x _ {2} + x _ {1} x _ {3} + x _ {1} x _ {4} + x _ {2} x _ {3} + x _ {2} x _ {4} + x _ {3} x _ {4}.
$$

Aucun carré n'apparaissant, on regroupe tous les termes faisant apparaître $x_{1}$ et $x_{2}$ de la façon suivante : 

$$
\begin{array}{r l} & {q (\mathbf {x}) = x _ {1} x _ {2} + x _ {1} (x _ {3} + x _ {4}) + x _ {2} (x _ {3} + x _ {4}) + x _ {3} x _ {4}} \\ & {\quad = (x _ {1} + x _ {3} + x _ {4}) (x _ {2} + x _ {3} + x _ {4}) - (x _ {3} + x _ {4}) ^ {2} + x _ {3} x _ {4}} \\ & {\quad = \frac {1}{4} (x _ {1} + x _ {2} + 2 (x _ {3} + x _ {4})) ^ {2} - \frac {1}{4} (x _ {1} - x _ {2}) ^ {2} - x _ {3} ^ {2} - x _ {4} ^ {2} - x _ {3} x _ {4}.} \end{array}
$$

Il reste ensuite à s'occuper des termes ne faisant pas apparaître $x_{1}$ et $x_{2}$ , c'est-à-dire de la forme quadratique sur $\mathbb{R}^{2}$ définie par 

$$
\widetilde {q} (x _ {3}, x _ {4}) = x _ {3} ^ {2} + x _ {4} ^ {2} + x _ {3} x _ {4}.
$$

On regroupe dans un même terme tous les termes où est présent $x_{3}$ : 

$$
\widetilde {q} (x _ {3}, x _ {4}) = \left(x _ {3} + \frac {1}{2} x _ {4}\right) ^ {2} - \frac {1}{4} x _ {4} ^ {2} + x _ {4} ^ {2} = \left(x _ {3} + \frac {1}{2} x _ {4}\right) ^ {2} + \frac {3}{4} x _ {4} ^ {2}.
$$

On obtient finalement : 

$$
q (\mathbf {x}) = f _ {1} (\mathbf {x}) ^ {2} - f _ {2} (\mathbf {x}) ^ {2} - f _ {3} (\mathbf {x}) ^ {2} - 3 f _ {4} (\mathbf {x}) ^ {2}
$$

où les formes linéaires $f_{i}$ sont données par $f_{1}(\mathbf{x}) = \frac{1}{2}(x_{1} + x_{2} + 2x_{3} + 2x_{4})$ , $f_{2}(\mathbf{x}) = \frac{1}{2}(x_{1} - x_{2})$ , $f_{3}(\mathbf{x}) = x_{3} + \frac{1}{2} x_{4}$ et $f_{4}(\mathbf{x}) = \frac{1}{2} x_{4}$ . 

Remarque Il existe bien sûr d'autres décompositions d'une forme quadratique comme combinaison linéaire de carrés de formes linéaires que celle donnée par le théorème de Gauss. Par exemple, la forme quadratique q définie sur $R^{2}$ par 

$$
q (\mathbf {x}) = (x _ {1} + x _ {2}) ^ {2} - x _ {1} ^ {2} + (x _ {1} - x _ {2}) ^ {2}
$$

est une combinaison linéaire de carrés de formes linéaires. On a $q(\mathbf{x}) = g_1(\mathbf{x})^2 - g_2(\mathbf{x})^2 + g_3(\mathbf{x})^2$ avec 

$$
g _ {1} (\mathbf {x}) = x _ {1} + x _ {2}, \quad g _ {2} (\mathbf {x}) = x _ {1}, \quad g _ {3} (\mathbf {x}) = x _ {1} - x _ {2}.
$$

Par contre, les trois formes linéaires $g_1$ , $g_2$ et $g_3$ ne sont pas linéairement indépendantes car $g_1 + g_3 = 2g_2$ . 

Ici, en développant l'écriture de la forme quadratique $q$ , on a 

$$
q (\mathbf {x}) = x _ {1} ^ {2} + 2 x _ {2} ^ {2} = f _ {1} (\mathbf {x}) ^ {2} + 2 f _ {2} (\mathbf {x}) ^ {2},
$$

et les deux formes linéaires $f_{1}:\mathbf{x}\mapsto x_{1}$ et $f_{2}:\mathbf{x}\mapsto x_{2}$ sont indépendantes. 

Un des avantages de la méthode de Gauss est qu'elle assure l'indépendance des formes linéaires obtenues. 

Exercice 8.2 Pour $a \in \mathbb{R}$ , on considère la forme quadratique $q_{a}$ définie sur $\mathbb{R}^{3}$ par 

$$
q _ {a} (\mathbf {x}) = x _ {1} ^ {2} + (1 + a) x _ {2} ^ {2} + (1 + a + a ^ {2}) x _ {3} ^ {2} + 2 x _ {1} x _ {2} - 2 a x _ {2} x _ {3}.
$$

Trouver une décomposition de $q_{a}$ comme combinaison linéaire de carrés de formes linéaires indépendantes. 

## 8.1.9 Classification des formes quadratiques

De nombreux travaux mathématiques ont pour but de classifier les objets qu'ils définissent. La question se pose de savoir si on peut classer les formes quadratiques par type, et selon quels critères. Le théorème de Gauss (théorème 8.2) fournit une première classification selon le rang de la forme quadratique : toute forme quadratique de rang r est une somme de r carrés de formes linéaires. On peut être plus précis au niveau de la classification en prenant en compte le signe devant les carrés dans la décomposition. 

Soient q une forme quadratique sur un R-espace vectoriel E de dimension n et $\mathcal{B} = (\mathbf{e}_{1}, \ldots, \mathbf{e}_{n})$ une base q-orthogonale de E. On note 

$$
\begin{array}{l l} & \alpha (\mathcal {B}) = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant n \text {et} q (\mathbf {e} _ {i}) > 0 \} \\ \text {et} & \beta (\mathcal {B}) = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant n \text {et} q (\mathbf {e} _ {i}) <   0 \}. \end{array}
$$

On a vu p. 461 que la matrice de $q$ dans la base $q$ -orthogonale $\mathcal{B}$ est une matrice diagonale, les coefficients diagonaux de cette matrice étant les réels $q(\mathbf{e}_i)$ . Les entiers $\alpha(\mathcal{B})$ et $\beta(\mathcal{B})$ correspondent respectivement aux nombres de valeurs propres strictement positives et strictement négatives de la matrice de $q$ dans la base $\mathcal{B}$ . On en déduit que le rang de $q$ , que l'on sait être indépendant de la base choisie $^{(54)}$ , vaut $\mathrm{rg}(q) = \alpha(\mathcal{B}) + \beta(\mathcal{B})$ . 

Le théorème suivant indique que non seulement $\alpha(\mathcal{B}) + \beta(\mathcal{B})$ est indépendant de la base orthogonale $\mathcal{B}$ mais que les deux entiers $\alpha(\mathcal{B})$ et $\beta(\mathcal{B})$ sont eux-mêmes indépendants de ce choix. 

```txt
THÉORÈME 8.3 (Loi d'inertie de Sylvester)
Soient q une forme quadratique sur un R-espace vectoriel E de dimension n et B = (e₁, ..., eₙ) une base q-orthogonale de E. On note
α(B) = card{i ∈ N ; 1 ≤ i ≤ n et q(eᵢ) > 0}
et β(B) = card{i ∈ N ; 1 ≤ i ≤ n et q(eᵢ) < 0}.
Les entiers α(B) et β(B) sont indépendants de la base orthogonale B. 
```

Démonstration Afin de montrer que les deux entiers $\alpha(\mathcal{B})$ et $\beta(\mathcal{B})$ ne dépendent pas de la base orthogonale choisie, nous allons considérer deux bases $q$ -orthogonales $\mathcal{B} = (\mathbf{b}_1, \ldots, \mathbf{b}_n)$ et $\mathcal{C} = (\mathbf{c}_1, \ldots, \mathbf{c}_n)$ et montrer que $\alpha(\mathcal{B}) = \alpha(\mathcal{C})$ puis que $\beta(\mathcal{B}) = \beta(\mathcal{C})$ . Quitte à échanger l'ordre des vecteurs des deux bases $\mathcal{B}$ et $\mathcal{C}$ , on peut supposer que : 

$$
\begin{array}{l l l} q (\mathbf {b} _ {i}) > 0 & \text {pour} & 1 \leqslant i \leqslant \alpha (\mathcal {B}), \\ q (\mathbf {b} _ {i}) <   0 & \text {pour} & \alpha (\mathcal {B}) + 1 \leqslant i \leqslant \alpha (\mathcal {B}) + \beta (\mathcal {B}) = \operatorname{rg} (q), \\ q (\mathbf {c} _ {i}) > 0 & \text {pour} & 1 \leqslant i \leqslant \alpha (\mathcal {C}), \\ q (\mathbf {c} _ {i}) <   0 & \text {pour} & \alpha (\mathcal {C}) + 1 \leqslant i \leqslant \alpha (\mathcal {C}) + \beta (\mathcal {C}) = \operatorname{rg} (q). \end{array}
$$

$\geq$ Considérons les sous-espaces vectoriels $G_{+} = \operatorname{Vect}\{\mathbf{b}_{i}; 1 \leqslant i \leqslant \alpha(\mathcal{B})\}$ et $H_{-} = \operatorname{Vect}\{\mathbf{c}_{i}; \alpha(\mathcal{C}) + 1 \leqslant i \leqslant n\}$ . Nous allons dans un premier temps montrer que $G_{+} \cap H_{-} = \{\mathbf{0}\}$ . L'inclusion $\{\mathbf{0}\} \subset G_{+} \cap H_{-}$ est immédiate car l'intersection de deux sous-espaces vectoriels est un sous-espace vectoriel et tout sous-espace vectoriel contient l'élément $\mathbf{0}$ . Considérons $\mathbf{x} \in G_{+} \cap H_{-}$ et montrons, en raisonnant par l'absurde, que nécessairement $\mathbf{x} = \mathbf{0}$ . Supposons $\mathbf{x} \neq \mathbf{0}$ ; il se 

SYLVESTER, James-Joseph (1814, Londres - 1897, Londres). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/2045527274210d5a814e905ea7f5c81387a7b5075b6e2ac055507dd3decf23b6.jpg)


Mathématicien et géomètre anglais, Sylvester a enseigné à l'université de Baltimore aux Etats-Unis, puis à l'université d'Oxford en Angleterre. Ses principaux travaux portent sur les formes quadratiques et sur la théorie des déterminants. On lui doit le terme de matrice qu'il introduit en 1850 pour désigner un tableau rectangulaire de nombres. En 1901, une distinction est créée en son honneur : la médaille Sylvester. Elle est décernée tous les trois ans par la Royal Society (Académie des Sciences britannique). 

décompose de manière unique dans la base $\{\mathbf{b}_i; 1 \leqslant i \leqslant \alpha(\mathcal{B})\}$ de $G_+$ de la manière suivante: $\mathbf{x} = \sum_{i=1}^{\alpha(\mathcal{B})} \lambda_i \mathbf{b}_i$ où les $\lambda_i$ sont des réels non tous nuls. Puisque la base $\mathcal{B}$ est $q$ -orthogonale, on en déduit que $q(\mathbf{x}) = \sum_{i=1}^{\alpha(\mathcal{B})} \lambda_i^2 q(\mathbf{b}_i)$ . De plus, chaque $q(\mathbf{b}_i) (i = 1, \ldots, \alpha(B))$ est strictement positif, ce qui implique $q(\mathbf{x}) > 0$ . En raisonnant de manière analogue, on montre à partir de l'hypothèse $\mathbf{x} \in H_- \setminus \{\mathbf{0}\}$ que $q(\mathbf{x}) \leqslant 0$ . Ainsi, si $\mathbf{x} \in G_+ \cap H_-$ et si $\mathbf{x} \neq \mathbf{0}$ alors on a à la fois $q(\mathbf{x}) > 0$ et $q(\mathbf{x}) \leqslant 0$ ce qui constitue la contradiction. 

$\triangleleft$ L'intersection des espaces $G_{+}$ et $H_{-}$ étant réduite à $\{0\}$ , on sait que $^{(55)}$ : 

$$
\dim G _ {+} + \dim H _ {-} = \dim (G _ {+} \oplus H _ {-}).
$$

Par ailleurs, comme $G_{+} \oplus H_{-} \subset E$ , on a $\dim(G_{+} \oplus H_{-}) \leqslant \dim E$ . On en déduit que $\dim G_{+} + \dim H_{-} \leqslant \dim E$ , c'est-à-dire que $\alpha(\mathcal{B}) + n - \alpha(\mathcal{C}) \leqslant n$ ou encore que $\alpha(\mathcal{B}) \leqslant \alpha(\mathcal{C})$ . On a donc prouvé que si $\mathcal{B}$ et $\mathcal{C}$ sont deux bases $q$ -orthogonales alors $\alpha(\mathcal{B}) \leqslant \alpha(\mathcal{C})$ . En effectuant un raisonnement analogue en échangeant le rôle de $\mathcal{B}$ et celui de $\mathcal{C}$ , c'est-à-dire en introduisant les espaces $H_{+} = \operatorname{Vect}\{\mathbf{c}_{i}; 1 \leqslant i \leqslant \alpha(\mathcal{C})\}$ et $G_{-} = \operatorname{Vect}\{\mathbf{b}_{i}; \alpha(\mathcal{B}) + 1 \leqslant i \leqslant n\}$ , on montre que $\alpha(\mathcal{C}) \leqslant \alpha(\mathcal{B})$ . Ceci permet de prouver que $\alpha(\mathcal{B}) = \alpha(\mathcal{C})$ . 

Pour conclure cette preuve remarquons que puisque le rang de la forme quadratique $q$ ne dépend pas de la base $^{(56)}$ on a $\operatorname{rg}(q) = \alpha(\mathcal{B}) + \beta(\mathcal{B}) = \alpha(\mathcal{C}) + \beta(\mathcal{C})$ . L'égalité des entiers $\alpha(\mathcal{B})$ et $\alpha(\mathcal{C})$ implique celle des entiers $\beta(\mathcal{B})$ et $\beta(\mathcal{C})$ . 

Les entiers $\alpha(\mathcal{B})$ et $\beta(\mathcal{B})$ ne dépendant pas de la base $\mathcal{B}$ , ils peuvent donc être notés $\alpha$ et $\beta$ sans faire référence à la base. 

## DÉFINITION 8.13 (Signature d'une forme quadratique)

Soient $q$ une forme quadratique sur un espace vectoriel $E$ de dimension $n$ , $\mathcal{B} = (\mathbf{e}_1, \ldots, \mathbf{e}_n)$ est une base $q$ -orthogonale de $E$ et $\alpha, \beta$ les entiers 

$$
\alpha = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant n e t q (\mathbf {e} _ {i}) > 0 \}
$$

$$
e t \quad \beta = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant n e t q (\mathbf {e} _ {i}) <   0 \}.
$$

On appelle signature de la forme quadratique $q$ le couple $\varepsilon(q) = (\alpha, \beta)$ . 

Calculer la signature d'une forme quadratique en utilisant la définition des entiers $\alpha$ et $\beta$ requiert une base orthogonale pour cette forme quadratique. Le théorème de Gauss permet de déterminer la signature d'une forme quadratique sans avoir recours à une telle base. Plus précisément, on a le théorème suivant. 

THÉORÈME 8.4 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension finie et $q$ une forme quadratique sur $E$ dont une décomposition en carrés de formes linéaires indépendantes est $q = \sum_{i=1}^{r} \gamma_i f_i^2$ . La signature de $q$ est $(\alpha, \beta)$ avec 

$$
\alpha = \operatorname{card} \{i \in \mathbb {N}; 1 \leqslant i \leqslant r e t \gamma_ {i} > 0 \}
$$

$$
e t \quad \beta = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant r e t \gamma_ {i} <   0 \}.
$$

Démonstration Le théorème de la base incomplète $^{(57)}$ permet de compléter la famille libre $\{f_{1},\ldots,f_{r}\}$ en une base $\widetilde{\mathcal{B}}=(f_{1},\ldots,f_{n})$ de l'espace vectoriel $E^{*}$ . D'après la proposition 8.14, il existe une base $\mathcal{B}=(\mathbf{e}_{1},\ldots,\mathbf{e}_{n})$ de E dont la base duale est $\widetilde{\mathcal{B}}$ . Dans cette base B, la matrice de q est une matrice diagonale $^{(58)}$ qui s'écrit 

$$
\operatorname{Mat} _ {\mathcal {B}} (q) = \left( \begin{array}{c c c c c c} \gamma_ {1} & & & & & \\ & & & & 0 & \\ & & \gamma_ {r} & & \\ & & & 0 & & \\ & 0 & & & & \\ & & & & & 0 \end{array} \right).
$$

En particulier, la base B est orthogonale selon q et on a 

$$
\begin{array}{l l} & \alpha (\mathcal {B}) = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant r \text {et} \gamma_ {i} > 0 \} \\ \text {et} & \beta (\mathcal {B}) = c a r d \{i \in \mathbb {N}; 1 \leqslant i \leqslant r \text {et} \gamma_ {i} <   0 \}. \end{array}
$$

Le théorème est démontré. 

## Exemples

1. La forme de Lorentz définie sur $\mathbb{R}^4$ par 

$$
\varphi : (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {4} \times \mathbb {R} ^ {4} \longmapsto x _ {1} y _ {1} + x _ {2} y _ {2} + x _ {3} y _ {3} - c ^ {2} x _ {4} y _ {4},
$$

où c désigne un paramètre réel, admet pour forme quadratique associée l'application 

$$
q: \mathbf {x} \in \mathbb {R} ^ {4} \longmapsto x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} - c ^ {2} x _ {4} ^ {2}.
$$

Déterminons la signature de $q$ en utilisant le théorème 8.4. Remarquons que l'expression $q(\mathbf{x}) = x_1^2 + x_2^2 + x_3^2 - c^2 x_4^2$ est une décomposition en somme de quatre carrées de formes linéaires et les quatre formes linéaires $\mathbf{x} \mapsto x_1, \mathbf{x} \mapsto x_2, \mathbf{x} \mapsto x_3$ et $\mathbf{x} \mapsto x_4$ sont indépendantes. Selon la valeur du coefficient $c$ on a 

$$
\varepsilon (q) = (3, 0) \text {si} c = 0 \quad \text {et} \quad \varepsilon (q) = (3, 1) \text {si} c \neq 0.
$$

2. La forme quadratique sur $\mathbb{R}^4$ définie par 

$$
q: \mathbf {x} \in \mathbb {R} ^ {4} \longmapsto x _ {1} x _ {2} + x _ {1} x _ {3} + x _ {1} x _ {4} + x _ {2} x _ {3} + x _ {2} x _ {4} + x _ {3} x _ {4}
$$

a pour décomposition $^{(59)}$ en somme de carrés de formes linéaires indépendantes 

$$
q (\mathbf {x}) = f _ {1} (\mathbf {x}) ^ {2} - f _ {2} (\mathbf {x}) ^ {2} - f _ {3} (\mathbf {x}) ^ {2} - 3 f _ {4} (\mathbf {x}) ^ {2}
$$

où les formes linéaires $f_{i}$ sont données par $f_{1}(\mathbf{x}) = \frac{1}{2}(x_{1} + x_{2} + 2x_{3} + 2x_{4})$ , $f_{2}(\mathbf{x}) = \frac{1}{2}(x_{1} - x_{2})$ , $f_{3}(\mathbf{x}) = x_{3} + \frac{1}{2}x_{4}$ et $f_{4}(\mathbf{x}) = \frac{1}{2}x_{4}$ . D'après le théorème 8.2, le rang de $q$ est 4 et d'après le théorème 8.4 sa signature vaut (1, 3). 

Exercice 8.3 Déterminer en fonction du réel $a$ le rang et la signature de la forme quadratique $q_{a}$ définie par, voir l'exercice 8.2 p. 471, 

$$
q _ {a} (\mathbf {x}) = x _ {1} ^ {2} + (1 + a) x _ {2} ^ {2} + (1 + a + a ^ {2}) x _ {3} ^ {2} + 2 x _ {1} x _ {2} - 2 a x _ {2} x _ {3}.
$$

## Autre critère de classification

On dit que deux formes quadratiques $q$ et $q'$ sur un $\mathbb{R}$ -espace vectoriel $E$ de dimension finie sont isométriques s'il existe une application linéaire et bijective $u$ de $E$ sur $E$ telle que : 

$$
\forall \mathbf {x} \in E \quad q (\mathbf {x}) = q ^ {\prime} (u (\mathbf {x})).
$$

Notons $\varphi$ (respectivement $\varphi'$ ) la forme polaire de $q$ (resp. de $q'$ ). En utilisant la relation de polarisation donnée à la proposition 8.6, on établit que les deux formes quadratiques $q$ et $q'$ sont isométriques si et seulement si 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \varphi (\mathbf {x}, \mathbf {y}) = \varphi^ {\prime} (u (\mathbf {x}), u (\mathbf {y})).\tag{15}
$$

Considérons la matrice A (resp. B) représentant $q$ (resp. $q'$ ) dans une base $\mathcal{B}$ de $E$ . Matriciellement, la relation (15) se traduit sous la forme 

$$
\forall (\mathrm{X}, \mathrm{Y}) \in (\mathbb {R} ^ {n}) ^ {2} \quad {} ^ {t} \mathrm{XAY} = ^ {t} (\mathrm{PX}) \mathrm{B} (\mathrm{PY}) = ^ {t} \mathrm{X} ^ {t} \mathrm{PBPY},\tag{16}
$$

où P est la matrice de l'application linéaire $u$ dans la base $\mathcal{B}$ et où X et Y sont les vecteurs colonnes représentant les éléments $\mathbf{x}$ et $\mathbf{y}$ de $E$ dans cette base. La relation (16) étant valable pour tout $(\mathrm{X},\mathrm{Y})\in (\mathbb{R}^n)^2$ , on en déduit $^{(60)}$ que $q$ et $q'$ sont isométriques si et seulement si il existe une matrice $\mathrm{P}\in \mathrm{GL}_n(\mathbb{R})$ telle que 

$$
\mathrm{A} = ^ {t} \mathrm{PBP}.\tag{17}
$$

La relation d'isométrie est une relation d'équivalence sur l'ensemble des formes quadratiques sur $E$ . Classifier les formes quadratiques pour cette relation revient à trouver les classes d'équivalence pour cette relation d'équivalence. Ainsi, on dispose de deux façons pour classer les formes quadratiques : les ranger selon leur signature ou les ranger par classe d'isométrie. On peut montrer que ces deux classifications sont identiques. 

PROPOSITION 8.16 Deux formes quadratiques sur un R-espace vectoriel de dimension finie sont isométriques si et seulement si elles ont même signature. 

## 8.2 Produit scalaire sur un espace vectoriel

## 8.2.1 Produit scalaire

DÉFINITION 8.14 Soient E un R-espace vectoriel et q une forme quadratique sur E.
✗ La forme quadratique q est dite positive si $q(\mathbf{x}) \geqslant 0$ pour tout $\mathbf{x} \in E$ .
✗ La forme quadratique q est dite définie si $q(\mathbf{x}) \neq 0$ pour tout $\mathbf{x} \in E \setminus \{\mathbf{0}\}$ . 

Remarque Pour montrer qu'une forme quadratique $q$ sur un $\mathbb{R}$ -espace vectoriel $E$ est définie, il faut montrer que si $\mathbf{x} \neq \mathbf{0}$ alors $q(\mathbf{x}) \neq 0$ . En pratique, il est souvent plus simple d'utiliser la contraposée : on montre que si $q(\mathbf{x}) = 0$ alors nécessairement $\mathbf{x} = \mathbf{0}$ . 

Inversement, pour montrer qu'une forme quadratique $q$ sur un $\mathbb{R}$ -espace vectoriel $E$ n'est pas définie, il suffit de trouver un vecteur $\mathbf{x} \neq \mathbf{0}$ pour lequel $q(\mathbf{x}) = 0$ . 

Le terme « défini » n'est pas à prendre dans son sens usuel en mathématiques. Pour une forme quadratique $q$ sur un espace vectoriel $E$ , le réel $q(\mathbf{x})$ « existe » pour tout $\mathbf{x} \in E$ . 

## Exemples

1. La forme quadratique $q: \mathbf{x} \in \mathbb{R}^{n} \mapsto \sum_{i=1}^{n} x_{i}^{2}$ est une forme quadratique définie et une forme quadratique positive. En effet, cette application est positive car une somme de carrés est toujours positive. Elle est définie car $q(\mathbf{x}) = 0$ implique que $x_{i} = 0$ pour tout $i \in \{1, \ldots, n\}$ , donc que $\mathbf{x} = \mathbf{0}$ (une somme de réels positifs est nulle si et seulement si tous les termes la composant sont nuls). 

2. La forme quadratique $q: f \in \mathcal{C}([0,1], \mathbb{R}) \mapsto \int_{0}^{1} f(t)^{2} \, \mathrm{d}t$ est aussi une forme quadratique définie et une forme quadratique positive. La positivité provient de la positivité de l'intégrale d'une fonction positive $^{(61)}$ . C'est la continuité de $f$ qui permet $^{(62)}$ d'affirmer que $\varphi(f, f) \neq 0$ lorsque $f \neq 0: l$ -application $q$ est donc une forme quadratique définie. 

3. La forme quadratique associée à la forme de Lorentz donnée par : $q : x \in R^{4} \mapsto x_{1}^{2} + x_{2}^{2} + x_{3}^{2} - c^{2}x_{4}^{2}$ avec c > 0 n'est ni positive (puisque $q((0,0,0,1)) = -c^{2} < 0$ ), ni définie (puisque $q((c,0,0,1)) = 0$ ). 

4. La forme quadratique $q: \mathrm{A} \in \mathcal{M}_n(\mathbb{R}) \mapsto \operatorname{Tr}(^t\mathrm{AA})$ est une forme quadratique définie et une forme quadratique positive. En effet, si on note $(a_{ij})_{(i,j) \in \{1,\ldots,n\}^2}$ les coefficients de la matrice A alors le coefficient $(i,j)$ de la matrice $^t\mathrm{AA}$ vaut $\sum_{k=1}^{n} a_{ki} a_{kj}$ . La trace d'une matrice étant la somme de ces coefficients diagonaux, on obtient 

$$
q (\mathrm{A}) = \sum_ {i = 1} ^ {n} \sum_ {k = 1} ^ {n} a _ {k i} ^ {2}.
$$

On se retrouve dans le même cas que celui du premier des exemples décrits ici : pour tout $A \in \mathcal{M}_{n}(\mathbb{R})$ , $q(A)$ est positive car c'est une somme de carrés. Elle est définie car $q(A) = 0$ implique que pour tout $(i, j) \in \{1, \ldots, n\}^{2}$ on a $a_{ij} = 0$ , autrement dit que A = 0. 

## Remarques

1. On dira qu'une forme quadratique $q$ sur un $\mathbb{R}$ -espace vectoriel $E$ est définie positive si elle est à la fois définie et positive. Autrement dit, une forme quadratique $q$ est définie positive si $q(\mathbf{x}) > 0$ pour tout $\mathbf{x} \in E \setminus \{\mathbf{0}\}$ . 

<table><tr><td>PROPOSITION 8.17 Soient E un R-espace vectoriel et q une forme quadratique sur E.</td></tr><tr><td>✕ La forme quadratique q est une forme quadratique définie si et seulement si son cône isotrope C(q) est {0}.</td></tr><tr><td>✕ Si la forme quadratique q est une forme quadratique positive alors son cône isotrope C(q) et son noyau N(q) coïncident.</td></tr></table>

2. On dira qu'une forme bilinéaire $\varphi$ sur un $\mathbb{R}$ -espace vectoriel $E$ est définie positive si la forme quadratique qui lui est associée $\mathbf{x} \in E \mapsto \varphi(\mathbf{x}, \mathbf{x})$ est une forme quadratique définie positive. 

Démonstration $\triangleright$ D'après la définition du cône isotrope d'une forme quadratique, il est immédiat qu'une forme quadratique est définie si et seulement si son cône isotrope est {0}. 

$\triangleq$ Considérons une forme quadratique $q$ sur un espace vectoriel $E$ et notons $N(q)$ le noyau de cette forme quadratique et $C(q)$ son cône isotrope. L'inclusion $N(q) \subset C(q)$ étant toujours vraie $^{(64)}$ , il s'agit de prouver que si la forme quadratique $q$ est positive alors $C(q) \subset N(q)$ . 

Supposons donc que la forme quadratique $q$ est positive et considérons sa décomposition en carrés de formes linéaires indépendantes (voir le théorème 8.4) $q = \sum_{i=1}^{r} \alpha_i f_i^2$ où $r \leqslant n$ et où chaque $\alpha_i$ est un réel non nul. On montre par l'absurde que tous les coefficients $\alpha_i$ sont strictement positifs : supposons que $\alpha_{i_0} < 0$ où $i_0 \in \{1, \ldots, r\}$ . En vertu de la proposition 8.15, l'espace vectoriel $\cap_{i=1, i \neq i_0}^{r} \text{Ker}(f_i)$ est un espace vectoriel de dimension $n - (r-1)$ alors que l'espace vectoriel $\cap_{i=1}^{r} \text{Ker}(f_i)$ est un espace vectoriel de dimension $n - r$ . Il existe donc un élément non nul $\mathbf{x}$ dans $(\cap_{i=1, i \neq i_0}^{r} \text{Ker}(f_i)) \setminus \text{Ker}(f_{i_0})$ . Pour ce choix de $\mathbf{x} \neq \mathbf{0}$ , on a $q(\mathbf{x}) = \sum_{i=1}^{r} \alpha_i f_i(\mathbf{x})^2 = \alpha_{i_0} f_{i_0}(\mathbf{x})^2 < 0$ ce qui contredit le fait que la forme quadratique $q$ est positive. 

Ainsi, si $\mathbf{x} \in C(q)$ alors on a $q(\mathbf{x}) = \sum_{i=1}^{r} \alpha_i f_i(\mathbf{x})^2 = 0$ où tous les coefficients $\alpha_i$ sont strictement positifs, ce qui implique que $f_i(\mathbf{x}) = 0$ pour chaque $i \in \{1, \ldots, r\}$ . La forme polaire de $q$ qui est $\varphi_0 : (\mathbf{x}, \mathbf{y}) \mapsto \sum_{i=1}^{r} \alpha_i f_i(\mathbf{x}) f_i(\mathbf{y})$ vérifie donc $\varphi_0(\mathbf{x}, \mathbf{y}) = 0$ pour tout $\mathbf{y} \in E$ . Cela implique que $\mathbf{x} \in N(q)$ . On a donc montré l'inclusion $C(q) \subset N(q)$ . 

Remarque On déduit $^{(65)}$ de la proposition 8.17 que, si une forme bilinéaire $\varphi$ sur un R-espace vectoriel est une forme bilinéaire définie alors on a 

$$
\forall \mathbf {x} \in E \quad \varphi (\mathbf {x}, \mathbf {y}) = 0 \quad \Longleftrightarrow \quad \mathbf {y} = \mathbf {0}.
$$

Par linéarité, on en déduit que si $\varphi$ est une forme bilinéaire définie alors 

$$
\forall \mathbf {x} \in E \quad \varphi (\mathbf {x}, \mathbf {a}) = \varphi (\mathbf {x}, \mathbf {b}) \quad \Longleftrightarrow \quad \mathbf {a} = \mathbf {b}.
$$

<table><tr><td>DÉFINITION 8.15 (Produit scalaire)On appelle produit scalaire sur un R-espace vectoriel E une forme bilinéaire symétrique définie positive.</td></tr></table>

Pour établir qu'une forme bilinéaire $\varphi$ est un produit scalaire, il faut montrer que : 

- l'application $\varphi$ est symétrique: $\forall (\mathbf{x},\mathbf{y})\in E^{2}$ $\varphi (\mathbf{x},\mathbf{y}) = \varphi (\mathbf{y},\mathbf{x}),$ 

- la forme quadratique $q: \mathbf{x} \in E \mapsto \varphi(\mathbf{x}, \mathbf{x})$ est définie positive : 

$$
\cdot \forall \mathbf {x} \in E \quad \varphi (\mathbf {x}, \mathbf {x}) \geqslant 0,
$$

$$
\cdot \forall \mathbf {x} \in E \quad (\varphi (\mathbf {x}, \mathbf {x}) = 0 \implies \mathbf {x} = 0).
$$

## Exemples

1. La forme bilinéaire $\varphi : (\mathbf{x}, \mathbf{y}) \in (\mathbb{R}^n)^2 \mapsto \sum_{i=1}^{n} x_i y_i$ est un produit scalaire sur $\mathbb{R}^n$ , appelé produit scalaire canonique. Matriciellement, on a 

$$
\varphi (\mathbf {x}, \mathbf {y}) = ^ {t} \mathrm{XY},
$$

X et Y étant les matrices colonnes ayant pour coordonnées les composantes de x et y dans la base canonique de $R^{n}$ . 

2. La forme bilinéaire $\varphi : (f, g) \in \mathcal{C}([0,1], \mathbb{R})^2 \mapsto \int_0^1 f(t)g(t) \, \mathrm{d}t$ est un produit scalaire. Le fait que cette application est bilinéaire a été montré p. 439. Elle est clairement symétrique et le fait qu'elle soit définie positive a été établi p. 477. 

3. Sur l'espace vectoriel $\mathcal{M}_n(\mathbb{R})$ des matrices carrées de taille $n$ à coefficients réels, l'application $\varphi$ définie par 

$$
\varphi : (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {n} (\mathbb {R}) \times \mathcal {M} _ {n} (\mathbb {R}) \longmapsto \operatorname{Tr} (^ {t} \mathrm{AB}) \in \mathbb {R}
$$

est un produit scalaire. On a établi p. 439 qu'il s'agit d'une forme bilinéaire et p. 477 que la forme quadratique qui lui est associée est définie positive. 

Exercice 8.4 Soient $\mathcal{M}_{n}(\mathbb{R})$ l'espace vectoriel des matrices carrées réelles de taille $n$ et $\mathcal{S}_{n}(\mathbb{R})$ le sous-espace vectoriel formé des matrices symétriques. On considère l'application $\varphi$ définie sur $\mathcal{M}_{n}(\mathbb{R})$ par 

$$
\forall (\mathrm{A}, \mathrm{B}) \in \mathcal {M} _ {n} (\mathbb {R}) ^ {2} \quad \varphi (\mathrm{A}, \mathrm{B}) = \operatorname{Tr} (\mathrm{AB})
$$

où Tr désigne l'application trace $^{(66)}$ . 

1 - Montrer que $\varphi$ est un produit scalaire sur $S_{n}(\mathbb{R})$ . 

2 - Cette application définit-elle un produit scalaire sur $\mathcal{M}_{n}(\mathbb{R})$ ? 

PROPOSITION 8.18 Soient E un R-espace vectoriel de dimension finie égale à n et q une forme quadratique sur E. La forme polaire de q est un produit scalaire si et seulement si sa signature est $(n,0)$ . 

Démonstration $\triangleright$ Supposons que $q$ soit un produit scalaire sur $E$ . Puisque la forme quadratique $q$ est positive, sa décomposition en carrés de formes linéaires indépendantes donnée par le théorème 8.4 s'écrit $q = \sum_{i=1}^{r} \alpha_i f_i^2$ . De plus, on peut montrer comme dans la preuve de la proposition 8.17 que si la forme quadratique $q$ est positive alors tous les coefficients $\alpha_i$ sont strictement positifs. La signature de $q$ est donc $(r,0)$ . 

Montrons en raisonnant par l'absurde que $r = n$ . Supposons que $r < n$ . Puisque les $r$ formes linéaires $f_1, \ldots, f_r$ sont indépendantes, on sait d'après la proposition 8.15 que l'espace vectoriel $\cap_{i=1}^{r} \text{Ker}(f_i)$ est de dimension $n - r > 0$ . Par conséquent, il existe $\mathbf{x} \in \cap_{i=1}^{r} \text{Ker}(f_i)$ tel que $\mathbf{x} \neq \mathbf{0}$ . Ce vecteur non nul satisfait $q(\mathbf{x}) = 0$ ce qui est impossible car $q$ est positive. 

$\triangleright$ Réciproquement, supposons que la signature de $q$ soit $(n,0)$ . La décomposition de $q$ en carrés de formes linéaires indépendantes (voir le théorème 8.4) s'écrit $q = \sum_{i=1}^{n} \alpha_i f_i^2$ où tous les coefficients $\alpha_i$ sont strictement positifs. Il s'ensuit que pour tout $\mathbf{x} \in E$ , $q(\mathbf{x}) \geqslant 0$ (donc que la forme quadratique $q$ est positive) et que si $q(\mathbf{x}) = 0$ alors $f_i(\mathbf{x}) = 0$ pour tout $i \in \{1, \ldots, n\}$ . Puisque la famille $(f_1, \ldots, f_n)$ est une base de $E^*$ , ceci implique que $f(\mathbf{x}) = 0$ pour toute forme linéaire $f \in E^*$ . On en conclut, d'après la proposition 8.13 que $\mathbf{x} = \mathbf{0}$ . 

Remarque On dit qu'une forme quadratique permet de définir un produit scalaire, lorsque sa forme polaire associée est un produit scalaire. 

## Exemples

1. La forme quadratique $q$ donnée sur $\mathbb{R}^4$ par 

$$
q (\mathbf {x}) = x _ {1} x _ {2} + x _ {1} x _ {3} + x _ {1} x _ {4} + x _ {2} x _ {3} + x _ {2} x _ {4} + x _ {3} x _ {4}
$$

admet pour écriture en somme de carrés de formes linéaires indépendantes (voir l'exemple de la p. 470) : 

$$
q (\mathbf {x}) = f _ {1} (\mathbf {x}) ^ {2} - f _ {2} (\mathbf {x}) ^ {2} - f _ {3} (\mathbf {x}) ^ {2} - 3 f _ {4} (\mathbf {x}) ^ {2}
$$

où les formes linéaires $f_i$ sont données par : $f_1(\mathbf{x}) = \frac{1}{2}(x_1 + x_2 + 2x_3 + 2x_4)$ , $f_2(\mathbf{x}) = \frac{1}{2}(x_1 - x_2)$ , $f_3(\mathbf{x}) = x_3 + \frac{1}{2}x_4$ et $f_4(\mathbf{x}) = \frac{1}{2}x_4$ . On en déduit que la signature de $q$ vaut (1,3). En vertu de la proposition 8.18, cette forme quadratique ne permet pas de définir un produit scalaire sur $\mathbb{R}^4$ . À partir de la décomposition de $q$ en somme de carrés de formes linéaires, on peut trouver un vecteur non nul $\mathbf{x} \in \mathbb{R}^4$ tel que $q(\mathbf{x}) < 0$ (ce qui prouve que $q$ n'est pas une forme quadratique positive), par exemple pour $\mathbf{x} = (1, -1, 0, 0)$ on a $q(\mathbf{x}) = -1$ (plus généralement n'importe quel vecteur $\mathbf{x}$ non nul dans le noyau de l'application linéaire $f_1$ est tel que $q(\mathbf{x}) < 0$ ). 

2. La forme quadratique $q$ donnée sur $\mathbb{R}^4$ par 

$$
q (\mathbf {x}) = f _ {1} (\mathbf {x}) ^ {2} + 2 f _ {2} (\mathbf {x}) ^ {2} + 2 f _ {3} (\mathbf {x}) ^ {2},
$$

où $f_1, f_2$ et $f_3$ sont les trois formes linéaires de l'exemple précédent, a pour signature (3,0) et ne définit donc pas un produit scalaire sur $\mathbb{R}^4$ . Bien entendu, cette forme quadratique est positive mais puisque que sa décomposition en somme de carrés de formes linéaires indépendantes ne comporte que trois termes, on peut trouver un élément $\mathbf{x} \in \mathbb{R}^4$ non nul tel que $q(\mathbf{x}) = 0$ . Par exemple, le vecteur $\mathbf{x} = (1,1,1,-2)$ annule les trois formes linéaires $f_1, f_2$ et $f_3$ et donc annule aussi la forme quadratique $q$ . 

## THÉORÈME 8.5 (Inégalité de Cauchy-Schwarz)

Pour tout produit scalaire $\varphi$ sur un $\mathbb{R}$ -espace vectoriel $E$ , on a 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \varphi (\mathbf {x}, \mathbf {y}) ^ {2} \leqslant \varphi (\mathbf {x}, \mathbf {x}) \varphi (\mathbf {y}, \mathbf {y}).
$$

Démonstration Considérons un produit scalaire $\varphi$ sur $E$ et $(\mathbf{x},\mathbf{y})\in E^{2}$ . L'application bilinéaire $\varphi$ est étant positive on a $\varphi (\mathbf{x} + ty,\mathbf{x} + ty)\geqslant 0$ pour tout $t\in \mathbb{R}$ . De plus, en vertu de la bilinéarité de $\varphi$ on a 

$$
\varphi (\mathbf {x} + t \mathbf {y}, \mathbf {x} + t \mathbf {y}) = t ^ {2} \varphi (\mathbf {y}, \mathbf {y}) + 2 t \varphi (\mathbf {x}, \mathbf {y}) + \varphi (\mathbf {x}, \mathbf {x}).
$$

On en déduit que l'application $t \in \mathbb{R} \mapsto \varphi(\mathbf{x} + ty, \mathbf{x} + ty)$ est une application polynomiale de degré 2 qui est à valeurs positives. Elle admet donc au plus une racine réelle et par conséquent, son discriminant $\Delta$ est négatif. Ce discriminant vaut : 

$$
\Delta = 4 \varphi (\mathbf {x}, \mathbf {y}) ^ {2} - 4 \varphi (\mathbf {y}, \mathbf {y}) \varphi (\mathbf {x}, \mathbf {x})
$$

et l'inégalité $\Delta \leqslant 0$ correspond exactement à l'inégalité de Cauchy-Schwarz. $\square$ 

Au cours de la preuve, on peut remarquer les deux choses suivantes. 

- À aucun moment de la preuve nous avons utilisé le fait que la forme bilinéaire $\varphi$ est définie. L'inégalité de Cauchy-Schwarz est donc plus généralement vraie pour une forme bilinéaire symétrique et positive. 

- On peut trouver les conditions sur les vecteurs x et y pour que l'inégalité de Cauchy-Schwarz devienne l'égalité 

$$
\varphi (\mathbf {x}, \mathbf {y}) ^ {2} = \varphi (\mathbf {x}, \mathbf {x}) \varphi (\mathbf {y}, \mathbf {y}).\tag{18}
$$

En effet, en reprenant les notations de la démonstration, l'égalité (18) a lieu si le discriminant $\Delta$ est nul. Ceci correspond à l'existence d'une unique racine $t_0$ pour l'application polynomiale $t \in \mathbb{R} \mapsto \varphi(\mathbf{x} + t\mathbf{y}, \mathbf{x} + t\mathbf{y})$ : 

$$
\exists t _ {0} \in \mathbb {R} \quad \varphi (\mathbf {x} + t _ {0} \mathbf {y}, \mathbf {x} + t _ {0} \mathbf {y}) = 0.
$$

Compte tenu du fait que l'application $\varphi$ est définie, cela équivaut à 

$$
\exists t _ {0} \in \mathbb {R} \quad \mathbf {x} + t _ {0} \mathbf {y} = \mathbf {0}.
$$

SCHWARZ, Hermann-Amandus (1843, Hermsdorf - 1921, Berlin). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/d005e5daf78b8c5f3a672334db5d835b9ced17c6d5c0ab54951c618cc088d633.jpg)


Schwarz fit des études de chimie et de mathématiques à Berlin. Les travaux de Schwarz sont marqués par une forte interaction entre l'analyse et la géométrie. Son mémoire de thèse avait trait aux surfaces d'aire minimale. En 1884, il résolut le problème isopérimétrique en dimension 3 qui consiste à trouver une surface d'aire minimale qui délimite un volume maximal. Schwarz réalisée également des travaux importants en analyse fonctionnelle : étude des fonctions analytiques, des fonctions holomorphes et de la théorie du potentiel. 

Ainsi, l'inégalité de Cauchy-Schwarz devient une égalité si et seulement si $^{(67)}$ les vecteurs x et y sont liés. 

L'inégalité de Cauchy-Schwarz permet, en effectuant des choix particuliers de produits scalaires, d'obtenir de nombreuses inégalités classiques $^{(68)}$ : 

- Dans $\mathbb{R}^n$ , l'inégalité de Cauchy-Schwarz pour le produit scalaire canonique (voir l'exemple p. 479) s'écrit : 

$$
\forall (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \left(\sum_ {i = 1} ^ {n} x _ {i} y _ {i}\right) ^ {2} \leqslant \left(\sum_ {i = 1} ^ {n} x _ {i} ^ {2}\right) \left(\sum_ {i = 1} ^ {n} y _ {i} ^ {2}\right).
$$

Cette relation a été donnée dans le Cours de première année p. 101, proposition 3.6. 

- En utilisant le produit scalaire $\varphi : (f, g) \in \mathcal{C}([0,1], \mathbb{R})^2 \mapsto \int_0^1 f(t)g(t) \, \mathrm{d}t$ , l'inégalité de Cauchy-Schwarz devient 

$$
\forall (f, g) \in \mathcal {C} ([ 0, 1 ], \mathbb {R}) ^ {2} \quad \left(\int_ {0} ^ {1} f (t) g (t) \mathrm{d} t\right) ^ {2} \leqslant \left(\int_ {0} ^ {1} f (t) ^ {2} \mathrm{d} t\right) \left(\int_ {0} ^ {1} g (t) ^ {2} \mathrm{d} t\right).
$$

Cette relation a été donnée dans le Cours de première année p. 846, proposition 18.6. 

PROPOSITION 8.19 Soit $\varphi$ est un produit scalaire sur un $\mathbb{R}$ -espace vectoriel $E$ . L'application $N: \mathbf{x} \in E \mapsto \sqrt{\varphi(\mathbf{x}, \mathbf{x})}$ est une norme sur $E$ , appelée norme associée au produit scalaire $\varphi$ . 

Démonstration D'après la définition 7.3 p. 358, pour montrer que l'application N est une norme, il faut montrer que : 

1. $\forall \mathbf{x} \in E$ $N(\mathbf{x}) \geqslant 0$ , 

2. $\forall \mathbf{x} \in E$ $N(\mathbf{x}) = 0 \implies \mathbf{x} = 0,$ 

3. $\forall \mathbf{x} \in E$ $\forall \lambda \in \mathbb{R}$ $N(\lambda \mathbf{x}) = |\lambda| N(\mathbf{x}),$ 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad N (\mathbf {x} + \mathbf {y}) \leqslant N (\mathbf {x}) + N (\mathbf {y}).
$$

La première condition est évidente d'après la définition de $N$ . La deuxième résulte du fait que $\varphi$ est une forme bilinéaire définie. La troisième condition découle de manière immédiate de la bilinéarité de $\varphi$ . Afin de montrer la dernière condition, considérons $(\mathbf{x},\mathbf{y})\in E^{2}$ . Par définition de l'application $N$ , on a 

$$
N (\mathbf {x} + \mathbf {y}) ^ {2} = \varphi (\mathbf {x} + \mathbf {y}, \mathbf {x} + \mathbf {y}).
$$

L'application $\varphi$ étant bilinéaire et symétrique, on en déduit que 

$$
N (\mathbf {x} + \mathbf {y}) ^ {2} = N (\mathbf {x}) ^ {2} + 2 \varphi (\mathbf {x}, \mathbf {y}) + N (\mathbf {y}) ^ {2}.
$$

En utilisant l'inégalité de Cauchy-Schwarz (voir le théorème 8.5), on a 

$$
\varphi (\mathbf {x}, \mathbf {y}) \leqslant \sqrt {\varphi (\mathbf {x} , \mathbf {x})} \sqrt {\varphi (\mathbf {y} , \mathbf {y})} = N (\mathbf {x}) N (\mathbf {y}).
$$

On en déduit que 

$$
N (\mathbf {x} + \mathbf {y}) ^ {2} \leqslant N (\mathbf {x}) ^ {2} + 2 N (\mathbf {x}) N (\mathbf {y}) + N (\mathbf {y}) ^ {2} = (N (\mathbf {x}) + N (\mathbf {y})) ^ {2}.
$$

La quatrième condition est établie. 

Exercice 8.5 En utilisant l'inégalité de Cauchy-Schwarz dans le cas du produit scalaire canonique de $\mathbb{R}^{n}$ (voir p. 482), montrer l'inégalité : 

$$
\forall (x _ {1}, \dots , x _ {n}) \in (\mathbb {R} _ {+} ^ {*}) ^ {n} \quad (x _ {1} + \dots + x _ {n}) \left(\frac {1}{x _ {1}} + \dots + \frac {1}{x _ {n}}\right) \geqslant n ^ {2},
$$

puis étudier pour quelles valeurs de $(x_{1},\ldots ,x_{n})\in (\mathbb{R}_{+}^{*})^{n}$ on a égalité des deux membres de l'inégalité précédente. 

<table><tr><td>DÉFINITION 8.16</td></tr><tr><td>✕ On appelle espace préhilbertien un R-espace vectoriel muni d&#x27;un produit scalaire.</td></tr><tr><td>✕ On appelle espace euclidien un espace préhilbertien de dimension finie.</td></tr></table>

EUCLIDE (vers 295 avant J.-C., Grèce). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/1980e53042db2b66876e21a3f3416523050fe64e04052ceb68b128dc43a8c17f.jpg)


On ne sait que très peu de choses sur la vie d'Euclide en dehors du fait qu'il ait enseigné les mathématiques à Alexandrie. Il est connu pour être le fondateur de l'École d'Alexandrie qui influenza entre autres les travaux d'Archimède. Les théories d'Euclide, dont l'œuvre maîtresse est constituée des Éléments $^{(69)}$ , sont une référence dans l'histoire des mathématiques. Parmi les cinq axiomes énoncés dans les Éléments, on trouve le célèbre postulat d'Euclide : « par tout point du plan passe une et une seule droite parallèle à une autre droite ». Cet axiome constitue le fondement de la « géométrie euclidienne ». 

## 8.2.2 Espace euclidien

Lorsqu'il n'y aura pas d'ambiguïté, on notera $\langle x,y\rangle$ le produit scalaire entre deux éléments x et y, et $\|x\|$ la norme associée. Un espace euclidien correspond à la donnée d'un couple $(E,\langle\cdot,\cdot\rangle)$ formé d'un R-espace vectoriel de dimension finie et d'un produit scalaire sur cet espace. 

Avec ces notations, l'inégalité de Cauchy-Schwarz (théorème 8.5) se réécrit 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad | \langle \mathbf {x}, \mathbf {y} \rangle | \leqslant \| \mathbf {x} \| \| \mathbf {y} \|.
$$

Puisqu'à un produit scalaire $\langle \cdot, \cdot \rangle$ on peut toujours associer une norme $\| \cdot \|$ (voir la proposition 8.19), un espace euclidien $(E, \langle \cdot, \cdot \rangle)$ est toujours un espace vectoriel normé $(E, \| \cdot \|)$ . 

Réciproquement, on peut montrer que tout espace vectoriel normé $(E, \|\cdot\|)$ où la norme satisfait la relation suivante, appelée identité du parallélogramme, 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \| \mathbf {x} + \mathbf {y} \| ^ {2} + \| \mathbf {x} - \mathbf {y} \| ^ {2} = 2 \left(\| \mathbf {x} \| ^ {2} + \| \mathbf {y} \| ^ {2}\right)
$$

est un espace préhilbertien. 

Le produit scalaire étant une forme bilinéaire, dans un espace préhilbertien, il existe une notion d'orthogonalité intrinsèque qui est définie par ce produit scalaire et on a le théorème suivant. 

HILBERT, David (1862, Königsberg - 1943, Göttingen). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/2469fb2ce222cbf17027b6921c517aa94fe5fc8d05e995236a3c0a323ca8165c.jpg)


Hilbert, dont l'œuvre est immense, est unanimement reconnu comme la figure emblématique des mathématiques du 20 $^{e}$ siècle. Professeur à l'université de Göttingen, il fit de cette ville le centre des mathématiques du début du 20 $^{e}$ siècle. En août 1900, au Second Congrès International des Mathématiciens, Hilbert a exposé 23 problèmes. Ces problèmes ont depuis été au cœur de nombreuses recherches et il en reste à l'heure actuelle trois qui ne sont pas résolus $^{(70)}$ . Hilbert a introduit les espaces qui portent son nom dans le cadre de son travail sur des équations intégrales. 

## THÉORÈME 8.6 (Théorème de Pythagore)

```txt
Soient x et y deux vecteurs d'un espace préhilbertien E. Les deux assertions suivantes sont équivalentes : 
```

- x et y sont orthogonaux, 

$$
- \left\| \mathbf {x} + \mathbf {y} \right\| ^ {2} = \left\| \mathbf {x} \right\| ^ {2} + \left\| \mathbf {y} \right\| ^ {2}.
$$

Démonstration Dans un espace préhilbertien $E$ , pour tout $(\mathbf{x},\mathbf{y})\in E^{2}$ on a $^{(71)}$ 

$$
\| \mathbf {x} + \mathbf {y} \| ^ {2} = \| \mathbf {x} \| ^ {2} + 2 \langle \mathbf {x}, \mathbf {y} \rangle + \| \mathbf {y} \| ^ {2}.
$$

Par définition, deux vecteurs x et y sont orthogonaux si et seulement si $\langle x,y\rangle=0$ ce qui établit le résultat. □ 

Dans le cas où l'espace préhilbertien $E$ est l'espace vectoriel $\mathbb{R}^{2}$ muni du produit scalaire canonique, le théorème de Pythagore s'interprète de la manière suivante $^{(72)}$ : « le carré de la longueur de l'hypoténuse d'un triangle rectangle est égal à la somme des carrés des deux autres longueurs des cotés du triangle ». 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/d8c465b180a6c779f6a3fd5fc2d14cfef3b7a1bacc924bbdd5999d4f83581b7a.jpg)



Fig. 1 Illustration du théorème de Pythagore dans le plan $\mathbb{R}^2$ .


PYTHAGORE (vers 500 avant J.-C., Grèce). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/76eb4b8a5a30470c135ffbb5259f4e1e8e58f927c13299b28374b251136ac9de.jpg)


Mathématicien et philosophe grec, Pythagore est né dans l'île de Samos. Sa vie et son œuvre restent mal connues. Pythagore créa à Crotone dans le sud de l'Italie en 529 avant J.-C. une École où il professait les mathématiques et la philosophie, attirant autour de lui un certain nombre de disciples. Ils forment une communauté aux règles de vie très strictes dont le but est d'abord philosophique puis politique. La philosophie pythagoricienne met en avant la toute puissance du nombre qui doit pouvoir expliquer le monde. Les disciples doivent prêter serment de ne pas divulguer les connaissances qui leur sont révélées. On doit aux pythagoriciens la découverte de l'incommensurabilité de $\sqrt{2}$ , autrement dit le fait que $\sqrt{2}$ est un nombre irrationnel. Pythagore fut assassiné avec de nombreux disciples dans l'incendie de l'école. 

## 8.2.3 Procédé d'orthogonalisation de Schmidt

D'après le théorème 8.1, dans tout R-espace vectoriel E de dimension finie et pour toute forme quadratique q sur E, il existe une base q-orthogonale. La démonstration de ce théorème établit l'existence d'une telle base mais ne fournit pas de moyen de construire une telle base. Dans le cas d'un espace préhilbertien, en plus d'une notion d'orthogonalité « naturelle » (celle associée à la forme quadratique issue du produit scalaire) nous disposons de la notion de produit scalaire. La méthode d'orthogonalisation de Schmidt est une méthode permettant, à l'aide du produit scalaire, de construire des bases orthogonales à partir d'une base quelconque. 

## PROPOSITION 8.20 (Orthogonalisation de Schmidt)

Soient $E$ un espace préhilbertien et $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_p\}$ une famille libre de $E$ . La famille $(\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_p)$ définie par récurrence par 

$$
\varepsilon_ {1} = \mathbf {e} _ {1} \quad e t p o u r t o u t k \in \{2, \dots , p \} \quad \varepsilon_ {k} = \mathbf {e} _ {k} - \sum_ {i = 1} ^ {k - 1} \frac {\left\langle \varepsilon_ {i} , \mathbf {e} _ {k} \right\rangle}{\| \varepsilon_ {i} \| ^ {2}} \varepsilon_ {i}\tag{19}
$$

est une famille orthogonale qui engendre le même espace vectoriel que la famille $\{\mathbf{e}_{1},\mathbf{e}_{2},\ldots,\mathbf{e}_{p}\}$ . 

Démonstration Montrons par récurrence sur l'entier $p \in \mathbb{N}^{*}$ la propriété $(\mathcal{P}_{p})$ suivante : 

Pour toute famille libre à $p$ éléments $\{\mathbf{e}_{1},\mathbf{e}_{2},\ldots,\mathbf{e}_{p}\}$ , la famille $\{\varepsilon_{1},\varepsilon_{2},\ldots,\varepsilon_{p}\}$ définie par la relation (19) est orthogonale et ces deux familles engendrent le même espace vectoriel. 

$\triangleright$ La propriété $(\mathcal{P}_1)$ est vraie : en effet, si une famille à un élément $\{\varepsilon_1\}$ est libre alors cet élément est non nul. La famille $\{\varepsilon_1\}$ est alors une famille orthogonale puisque toute famille à un seul élément non nul est orthogonale. 

$\triangleright$ Supposons que la propriété $(\mathcal{P}_q)$ est vraie pour $q \in \mathbb{N}^*$ et montrons que la propriété $(\mathcal{P}_{q+1})$ est vraie. Considérons une famille à $q+1$ éléments $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_{q+1}\}$ et construisons la famille $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ en utilisant la relation (19). Puisque le procédé de construction est itératif, les $q$ premiers vecteurs $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_q\}$ sont construit à partir des $q$ premiers vecteurs $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_q\}$ . Par hypothèse de récurrence, la famille $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_q\}$ est donc orthogonale et engendre le même espace vectoriel que la famille $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_q\}$ . 

Pour montrer que la famille $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ est orthogonale, montrons que le vecteur $\varepsilon_{q+1}$ est orthogonal aux autres vecteurs $\varepsilon_k$ pour $k \in \{1, \ldots, q\}$ . On a 

$$
\varepsilon_ {q + 1} = \mathbf {e} _ {q + 1} - \sum_ {i = 1} ^ {q} \frac {\left\langle \varepsilon_ {i} , \mathbf {e} _ {q + 1} \right\rangle}{\left\| \varepsilon_ {i} \right\| ^ {2}} \varepsilon_ {i},
$$

et en effectuant le produit scalaire de $\varepsilon_{q+1}$ avec un vecteur $\varepsilon_k$ où $k \in \{1, \ldots, q\}$ , on obtient 

$$
\langle \varepsilon_ {q + 1}, \varepsilon_ {k} \rangle = \langle \mathbf {e} _ {q + 1}, \varepsilon_ {k} \rangle - \sum_ {i = 1} ^ {q} \frac {\langle \varepsilon_ {i} , \mathbf {e} _ {q + 1} \rangle}{\| \varepsilon_ {i} \| ^ {2}} \langle \varepsilon_ {i}, \varepsilon_ {k} \rangle .
$$

Puisque la famille $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_q\}$ est orthogonale, les termes $\langle \varepsilon_i, \varepsilon_k \rangle$ apparaissant dans la dernière somme sont nuls excepté le terme correspondant à la valeur $i = k$ . On obtient donc 

$$
\left\langle \varepsilon_ {q + 1}, \varepsilon_ {k} \right\rangle = \left\langle \mathbf {e} _ {q + 1}, \varepsilon_ {k} \right\rangle - \frac {\left\langle \varepsilon_ {k} , \mathbf {e} _ {q + 1} \right\rangle}{\left\| \varepsilon_ {k} \right\| ^ {2}} \left\langle \varepsilon_ {k}, \varepsilon_ {k} \right\rangle = 0,
$$

ce qui permet de conclure que la famille $\{\varepsilon_{1},\varepsilon_{2},\ldots,\varepsilon_{q+1}\}$ est orthogonale. 

Il reste à prouver que la famille $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ engendre le même espace que la famille $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_{q+1}\}$ . Par hypothèse de récurrence, les deux familles $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_q\}$ et $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_q\}$ engendrent le même espace. Puisque $\mathbf{e}_{q+1}$ s'exprime comme combinaison linéaire de $\varepsilon_{q+1}$ et des autres $\varepsilon_k$ , on en déduit que l'espace engendré par $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_{q+1}\}$ est inclus dans celui engendré par $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ . De même, $\varepsilon_{q+1}$ est défini (voir la proposition 8.20) comme combinaison linéaire de $\mathbf{e}_{q+1}$ et des $\varepsilon_k$ , $k \in \{1, \ldots, q\}$ , ces derniers étant eux-mêmes des combinaisons des $\mathbf{e}_k$ , $k \in \{1, \ldots, q\}$ ; l'espace engendré par $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ est donc inclus dans celui engendré par $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_{q+1}\}$ . Finalement on peut conclure que les espaces vectoriels engendrés par les deux familles $\{\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_{q+1}\}$ et $\{\mathbf{e}_1, \mathbf{e}_2, \ldots, \mathbf{e}_{q+1}\}$ sont égaux. 

Remarque Puisque les vecteurs $\varepsilon_{i}$ sont non nuls, on a $||\varepsilon_{i}|| \neq 0$ et on peut diviser chacun des vecteurs de $\{\varepsilon_{1}, \varepsilon_{2}, \ldots, \varepsilon_{p}\}$ par sa norme afin d'obtenir une famille orthonormale. 

SCHMIDT, Erhard (1876, Tartu, en Estonie - 1959, Berlin). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/2dd1ee143cff4de462d17a39416773260afe3bceb9659448657996460f28ef11.jpg)


En 1905, sous la direction de David Hilbert, Schmidt obtient son doctorat à l'université de Göttingen. L'activité de recherche de Schmidt a alors trait aux équations intégrales et aux espaces dits de Hilbert. Dès 1908, il publie des articles où apparaît le procédé d'orthogonalisation donnant ainsi naissance à ce qui s'appelle aujourd'hui les opérateurs de Hilbert-Schmidt. En 1917, Schmidt obtint un poste de professeur à l'université de Berlin. Ses travaux de recherche ont progressivement évolué vers la topologie et il a en particulier étudié les liens entre l'aire d'une surface et son périmètre. 

## Cas de la dimension finie

Dans un R-espace vectoriel E de dimension finie certaines familles de vecteurs ont un rôle particulier : ce sont les bases de E. Dans un espace euclidien l'orthogonalisation de Schmidt permet de construire, à partir d'une base quelconque de E, une base orthonormale. 

Exemple Considérons le R-espace vectoriel $R_{2}[X]$ des polynômes à coefficients réels de degré inférieur à 2. Il s'agit d'un espace vectoriel de dimension 3 dont la base canonique est $(1, X, X^{2})$ . En tant que sous-espace vectoriel de $\mathcal{C}^{0}([0, 1], \mathbb{R})$ , l'espace vectoriel des fonctions continues sur $[0, 1]$ , l'espace vectoriel $R_{2}[X]$ peut être muni du produit scalaire suivant $^{(73)}$ : 

$$
\varphi : (P, Q) \in \mathbb {R} _ {2} [ X ] \times \mathbb {R} _ {2} [ X ] \longmapsto \int_ {0} ^ {1} P (t) Q (t) d t.
$$

À partir de la base canonique de l'espace vectoriel $\mathbb{R}_{2}[X]$ , construisons une base orthonormée de l'espace euclidien $(\mathbb{R}_{2}[X],\varphi)$ en utilisant le procédé d'orthogonalisation de Schmidt. On a 

$$
\varepsilon_ {1} = 1, \quad \varepsilon_ {2} = X - \frac {\varphi (\varepsilon_ {1} , X)}{\varphi (\varepsilon_ {1} , \varepsilon_ {1})} \varepsilon_ {1}, \quad \varepsilon_ {3} = X ^ {2} - \frac {\varphi (\varepsilon_ {1} , X ^ {2})}{\varphi (\varepsilon_ {1} , \varepsilon_ {1})} \varepsilon_ {1} - \frac {\varphi (\varepsilon_ {2} , X ^ {2})}{\varphi (\varepsilon_ {2} , \varepsilon_ {2})} \varepsilon_ {2}.
$$

Pour faciliter l'obtention de l'expression de chaque terme $\varepsilon_{k}$ , il est utile de calculer la matrice associée au produit scalaire $\varphi$ dans la base que l'on souhaite orthogonaliser car cette matrice contient toutes les valeurs $\varphi(X^{i}, X^{j})$ utile pour le calcul de chaque $\varepsilon_{k}$ . On a 

$$
\operatorname{Mat} (\varphi , (1, X, X ^ {2})) = \left( \begin{array}{c c c} 1 & \frac {1}{2} & \frac {1}{3} \\ \frac {1}{2} & \frac {1}{3} & \frac {1}{4} \\ \frac {1}{3} & \frac {1}{4} & \frac {1}{5} \end{array} \right),
$$

et on obtient $\varepsilon_{1}=1$ , $\varepsilon_{2}=X-\frac{1}{2}$ et $\varepsilon_{3}=X^{2}-\frac{1}{3}-(X-\frac{1}{2})=X^{2}-X+\frac{1}{3}$ . Si on souhaite obtenir une base orthonormée, il suffit de diviser chaque vecteur de la base orthogonale $(\varepsilon_{1},\varepsilon_{2},\varepsilon_{3})$ par sa norme pour le produit scalaire utilisé: 

$$
\mathbf {f} _ {1} = \frac {\varepsilon_ {1}}{\sqrt {\varphi (\varepsilon_ {1} , \varepsilon_ {1})}}, \quad \mathbf {f} _ {2} = \frac {\varepsilon_ {2}}{\sqrt {\varphi (\varepsilon_ {2} , \varepsilon_ {2})}}, \quad \mathbf {f} _ {3} = \frac {\varepsilon_ {3}}{\sqrt {\varphi (\varepsilon_ {3} , \varepsilon_ {3})}}.
$$

On obtient ainsi la base orthonormale $(\mathbf{f}_{1},\mathbf{f}_{2},\mathbf{f}_{3})$ où : 

$$
\mathbf {f} _ {1} = 1, \quad \mathbf {f} _ {2} = 2 \sqrt {3} (X - \frac {1}{2}) \quad \mathrm{et} \quad \mathbf {f} _ {3} = 3 \sqrt {\frac {1 0}{2 3}} (X ^ {2} - X + \frac {1}{3}).
$$

Remarque Considérons une base orthonormale $(\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_n)$ d'un espace vectoriel $E$ de dimension $n$ . Pour tous $\mathbf{x}, \mathbf{y} \in E$ de composantes $(x_1, \ldots, x_n)$ et $(y_1, \ldots, y_n)$ dans la base $(\varepsilon_1, \varepsilon_2, \ldots, \varepsilon_p)$ , on a 

$$
\langle \mathbf {x}, \mathbf {y} \rangle = \langle \sum_ {i = 1} ^ {n} x _ {i}   \varepsilon_ {i}, \sum_ {j = 1} ^ {n} x _ {j}   \varepsilon_ {j} \rangle = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} x _ {i} y _ {j}   \underbrace {\langle \varepsilon_ {i} , \varepsilon_ {j} \rangle} _ {= \delta_ {i j}} = \sum_ {i = 1} ^ {n} x _ {i} y _ {i}
$$

et $\|x\|^{2}=\sum_{i=1}^{n}x_{i}^{2}$ . En terme matriciel, on a $\langle x,y\rangle=^{t}XY$ et $\|x\|^{2}=^{t}XX$ , X et Y étant les matrices colonnes ayant pour coefficients les composantes de x et y dans une base orthonormale de E. 

Ainsi, dans un espace euclidien de dimension n muni d'une base orthonormale, tout se passe comme dans l'espace euclidien $R^{n}$ muni du produit scalaire canonique. 

Exercice 8.6 Considérons l'espace vectoriel $E = \mathcal{C}([0, \pi], \mathbb{R})$ des applications continues de $[0, \pi]$ à valeurs dans $\mathbb{R}$ , muni du produit scalaire défini pour tout $(f, g) \in E^2$ par $\langle f, g \rangle = \int_0^\pi f(t)g(t) \, dt$ . Désignons par $\| \cdot \|$ la norme associée au produit scalaire. 

1 - Que valent $\|\sin\|$ , $\|\cos\|$ et $\|id\|$ où sin et cos désignent les applications sinus et cosinus et où id : $t \in [0, \pi] \mapsto t \in R$ est l'application identité? 

2 - On note $F$ le sous-espace vectoriel de $E$ engendré par les applications sin, cos et id. Montrer que les trois applications sin, cos et id ne sont pas liées et en déduire que $F$ est un espace vectoriel réel de dimension 3, dont une base est donnée par $\mathcal{B} = (\sin, \cos, \mathrm{id})$ . 

3 - Quelle est la matrice de l'application bilinéaire $\langle \cdot, \cdot \rangle$ dans cette base?
4 - Soit $G$ le sous-espace vectoriel de $E$ engendré par les applications sin et cos. Montrer que $G$ est un espace vectoriel réel de dimension 2. 

5 - Construire une base orthonormale $\mathcal{B}_{0} = (\mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ (pour le produit scalaire $\langle \cdot, \cdot \rangle$ ) de l'espace vectoriel $F$ telle que la famille $\{\mathbf{e}_{1}, \mathbf{e}_{2}\}$ soit une base orthonormale de l'espace vectoriel $G$ . 

## 8.3 Isométries et matrices orthogonales

## 8.3.1 Isométries

Dans un espace euclidien E, certains endomorphismes $^{(74)}$ ont la propriété de « conserver » le produit scalaire de l'espace euclidien E, ce qui signifie que le produit scalaire entre les images de deux éléments x et y de E est égal au produit scalaire entre les deux éléments x et y. Ces endomorphismes sont appelés isométries. 

Soient $E$ un espace euclidien et $u$ un endomorphisme de $E$ . On dit que $u$ est une isométrie si 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \quad \langle u (\mathbf {x}), u (\mathbf {y}) \rangle = \langle \mathbf {x}, \mathbf {y} \rangle .\tag{20}
$$

En choisissant x = y on établit aisément qu'une isométrie u est une application qui conserve la norme, i.e. que $\|u(\mathbf{x})\| = \|\mathbf{x}\|$ pour tout $x \in E$ . On a plus précisément le résultat suivant. 

PROPOSITION 8.21 Soient E un espace euclidien et u un endomorphisme de E. L'endomorphisme u est une isométrie si et seulement si 

$$
\forall \mathbf {x} \in E \| u (\mathbf {x}) \| = \| \mathbf {x} \|.
$$

Démonstration Nous avons montré en préambule que toute isométrie conserve la norme. Montrons la réciproque; supposons que l'endomorphisme u vérifie 

$$
\forall \mathbf {x} \in E \| u (\mathbf {x}) \| = \| \mathbf {x} \|\tag{21}
$$

et considérons deux vecteurs x et y de E. En utilisant la formule de polarisation $^{(75)}$ , on obtient 

$$
\langle u (\mathbf {x}), u (\mathbf {y}) \rangle = \frac {1}{4} (\| u (\mathbf {x}) + u (\mathbf {y}) \| ^ {2} - \| u (\mathbf {x}) - u (\mathbf {y}) \| ^ {2}).
$$

La linéarité de l'application $u$ et l'assertion (21) indiquent que 

$$
\begin{array}{r l} & {\| u (\mathbf {x}) + u (\mathbf {y}) \| ^ {2} = \| u (\mathbf {x} + \mathbf {y}) \| ^ {2} = \| \mathbf {x} + \mathbf {y} \| ^ {2},} \\ {\mathrm{et}} & {\| u (\mathbf {x}) - u (\mathbf {y}) \| ^ {2} = \| u (\mathbf {x} - \mathbf {y}) \| ^ {2} = \| \mathbf {x} - \mathbf {y} \| ^ {2}.} \end{array}
$$

Ainsi, on obtient 

$$
\langle u (\mathbf {x}), u (\mathbf {y}) \rangle = \frac {1}{4} (\| \mathbf {x} + \mathbf {y} \| ^ {2} - \| \mathbf {x} - \mathbf {y} \| ^ {2}).
$$

La formule de polarisation $^{(76)}$ permet de conclure que $\langle u(\mathbf{x}), u(\mathbf{y})\rangle = \langle \mathbf{x}, \mathbf{y} \rangle$ . ☐ 

Remarque L'ensemble des isométries d'un espace euclidien E est un groupe $^{(77)}$ , plus précisément c'est un sous-groupe du groupe des isomorphismes de E muni de la loi de composition des endomorphisme (GL(E), o). Le groupe des isométries est noté O(E). 

En dimension finie, une autre manière de caractériser les isométries est de considérer leur action sur une base orthonormale. On a le résultat suivant. 

PROPOSITION 8.22 Soient $E$ un espace euclidien de dimension finie $n$ et $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ une base orthonormale de $E$ . Un endomorphisme $u$ de $E$ est une isométrie si et seulement si $(u(\mathbf{e}_1), \ldots, u(\mathbf{e}_n))$ est une base orthonormale de $E$ . 

Démonstration $\triangleright$ Supposons que l'endomorphisme $u$ soit une isométrie et considérons une base orthonormale $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ de $E$ . D'après la définition 8.17, pour tout $(i,j) \in \{1, \ldots, n\}^2$ avec $i \neq j$ on a $\langle u(\mathbf{e}_i), u(\mathbf{e}_j) \rangle = \langle \mathbf{e}_i, \mathbf{e}_j \rangle = 0$ et pour tout $i \in \{1, \ldots, n\}$ on a $\|u(\mathbf{e}_i)\| = \| \mathbf{e}_i\| = 1$ . On en déduit que la famille $\{u(\mathbf{e}_1), \ldots, u(\mathbf{e}_n)\}$ est orthonormale. Puisque toute famille orthonormale est libre $^{(78)}$ , la famille $\{u(\mathbf{e}_1), \ldots, u(\mathbf{e}_n)\}$ est libre. Étant donné que le cardinal de cette famille est égale à la dimension de $E$ , on en déduit $^{(79)}$ que cette famille est une base de $E$ . 

$\geq$ Réciproquement, supposons que les familles $\{\mathbf{e}_1,\ldots ,\mathbf{e}_n\}$ et $\{u(\mathbf{e}_1),\ldots ,u(\mathbf{e}_n)\}$ soient deux bases orthonormales. Pour montrer que l'endomorphisme $u$ est une isométrie, il suffit d'après la proposition 8.21 de montrer que l'application $u$ conserve la norme. Considérons un vecteur $\mathbf{x}$ de $E$ dont la décomposition dans la base $(\mathbf{e}_1,\dots ,\mathbf{e}_n)$ est $\mathbf{x} = \sum_{i = 1}^{n}x_i\mathbf{e}_i$ . L'application $u$ étant linéaire, on a 

$$
u (\mathbf {x}) = \sum_ {i = 1} ^ {n} u (x _ {i} \mathbf {e} _ {i}) = \sum_ {i = 1} ^ {n} x _ {i} u (\mathbf {e} _ {i}).
$$

Cette dernière égalité donne la décomposition du vecteur $u(\mathbf{x})$ dans la base $(u(\mathbf{e}_1), \ldots, u(\mathbf{e}_n))$ . Les bases considérées étant toutes les deux orthonormées, on a $^{(80)}$ $\| \mathbf{x} \| = \sum_{i=1}^{n} x_i^2$ et $\| u(\mathbf{x}) \| = \sum_{i=1}^{n} x_i^2$ ce qui permet de conclure que $\| u(\mathbf{x}) \| = \| \mathbf{x} \|$ . 

## 8.3.2 Matrices orthogonales

## Rappels sur le lien entre les applications linéaires et les matrices

On rappelle qu'une application linéaire est entièrement déterminée par les images des vecteurs d'une base. On peut ainsi caractériser une application linéaire par une matrice $^{(81)}$ . Plus précisément, on a la définition suivante. 

DÉFINITION 8.18 Soient $E$ un $\mathbb{R}$ -espace vectoriel de dimension $n$ muni d'une base $\mathcal{B}$ et $f$ une application linéaire de $E$ dans $E$ . On appelle matrice associée à $f$ relativement à la base $\mathcal{B}$ la matrice de $\mathcal{M}_n(\mathbb{R})$ dont la $j$ -ième colonne est constituée par les composantes de l'image du $j$ -ième vecteur de la base $\mathcal{B}$ exprimé dans la base $\mathcal{B}$ . 

Cette définition permet d'affirmer que tout endomorphisme d'un R-espace vectoriel E de dimension finie peut être représenté, relativement à une base, sous forme matricielle. Inversement, une matrice carrée est toujours la représentation d'une application linéaire. Plus précisément, on a la proposition suivante $^{(82)}$ . 

PROPOSITION 8.23 Soit A une matrice carré de taille n à coefficients réels. Il existe une unique application linéaire de $\mathbb{R}^n$ dans $\mathbb{R}^n$ admettant A pour matrice associée relativement à la base canonique. On dit qu'une telle application linéaire est canoniquement associée à la matrice A. 

La définition 8.18 ainsi que la proposition 8.23 permettent $^{(83)}$ d'établir un isomorphisme d'espace vectoriel entre l'ensemble $\mathcal{L}_{\mathbb{R}}(E)$ des endomorphismes d'un R-espace vectoriel E de dimension n et l'ensemble $\mathcal{M}_{n}(\mathbb{R})$ des matrices carrées de taille n. En dimension finie les résultats concernant les applications linéaires peuvent ainsi toujours se traduire en terme matriciel. 

Considérons par exemple un endomorphisme $f \in \mathcal{L}_{\mathbb{R}}(E)$ et un couple de vecteurs $(\mathbf{x}, \mathbf{y}) \in E^2$ tel que 

$$
\mathbf {y} = f (\mathbf {x}).
$$

Matriciellement, si on désigne par $A \in \mathcal{M}_{n}(\mathbb{R})$ la matrice de $f$ dans une base $\mathcal{B}$ , X et Y les matrices colonnes composées des coordonnées de x et y dans la base $\mathcal{B}$ alors l'égalité $y = f(x)$ s'écrit 

$$
\mathrm{Y} = \mathrm{AX}.
$$

Les isométries étant des endomorphismes possédant des propriétés particulières, les matrices associées auront elles aussi des propriétés spécifiques. 

<table><tr><td>DÉFINITION 8.19 (Matrice orthogonale)On appelle matrice orthogonale la matrice d&#x27;une isométrie dans une base orthonormale d&#x27;un espace euclidien.</td></tr></table>

Comme pour l'ensemble $\mathrm{O}(E)$ des isométries d'un espace euclidien $E$ , l'ensemble des matrices orthogonales de taille $n$ , noté $\mathrm{O}_n(\mathbb{R})$ , possède une structure de groupe. Plus précisément, $\mathrm{O}_n(\mathbb{R})$ est un sous-groupe du groupe des matrice inversible $(\mathrm{GL}_n(\mathbb{R}),\times)$ . Il est appelé le groupe orthogonal. 

Considérons une isométrie $u$ d'un espace euclidien $(E, \langle \cdot, \cdot \rangle)$ de dimension $n$ . Par définition, pour tout couple de vecteurs $(\mathbf{x}, \mathbf{y}) \in E^2$ , on a 

$$
\langle u (\mathbf {x}), u (\mathbf {y}) \rangle = \langle \mathbf {x}, \mathbf {y} \rangle .
$$

Matriciellement cette relation se traduit par : 

$$
\langle \mathrm{UX}, \mathrm{UY} \rangle_ {\mathbb {R} ^ {n}} = \langle \mathrm{X}, \mathrm{Y} \rangle_ {\mathbb {R} ^ {n}},\tag{22}
$$

où les matrices colonnes X et Y correspondent aux coordonnées des vecteurs x et y dans une base orthonormale de E, U est la matrice de l'endomorphisme u dans cette même base, et $\langle\cdot,\cdot\rangle_{R^{n}}$ désigne le produit scalaire canonique sur $R^{n}$ . 

PROPOSITION 8.24 Pour tous vecteurs X et Y de $\mathbb{R}^n$ et pour toute matrice $\mathrm{M} \in \mathcal{M}_n(\mathbb{R})$ on $a$ $\langle \mathrm{MX}, \mathrm{Y} \rangle_{\mathbb{R}^n} = \langle \mathrm{X}, {}^t \mathrm{MY} \rangle_{\mathbb{R}^n}$ . 

Démonstration Considérons deux vecteurs X et Y de $\mathbb{R}^{n}$ et une matrice M $\in$ $\mathcal{M}_{n}(\mathbb{R})$ . On sait $^{(84)}$ que $\langle X,Y\rangle_{\mathbb{R}^{n}} = ^{t}XY$ et $^t (\mathrm{MX}) = ^{t}\mathrm{X}^{t}\mathrm{M}$ . On en déduit aisément que $\langle \mathrm{MX},\mathrm{Y}\rangle_{\mathbb{R}^{n}} = \langle \mathrm{X},{}^{t}\mathrm{MY}\rangle_{\mathbb{R}^{n}}$ . 

En pratique, étant donné une matrice $U \in \mathcal{M}_{n}(\mathbb{R})$ , il n'est pas simple, à l'aide de la définition 8.19, de déterminer si cette matrice est orthogonale ou non. On va voir que les matrices orthogonales vérifient certaines propriétés les caractérisant. 

Étant donné une matrice orthogonale U, la proposition 8.24 permet d'établir que pour tout $(\mathrm{X},\mathrm{Y})\in (\mathbb{R}^n)^2$ on a 

$$
\langle \mathrm{X}, ^ {t} \mathrm{UUY} \rangle_ {\mathbb {R} ^ {n}} = \langle \mathrm{UX}, \mathrm{UY} \rangle_ {\mathbb {R} ^ {n}} = \langle \mathrm{X}, \mathrm{Y} \rangle_ {\mathbb {R} ^ {n}}.
$$

Le produit scalaire étant une forme bilinéaire définie, on en déduit que $^{(85)}$ 

$$
\forall \mathrm{Y} \in \mathbb {R} ^ {n} \quad {} ^ {t} \mathrm{UUY} = \mathrm{Y}.
$$

En choisissant pour Y le i-ème vecteur $e_{i}$ de la base canonique de $R^{n}$ , on établit que la i-ème colonne de la matrice carrée ${}^{t}UU$ est égale au vecteur $e_{i}$ . Autrement dit, ${}^{t}UU$ est égale à la matrice identité : 

$$
^ t \mathrm{UU} = \mathrm{Id}.
$$

On vient ainsi de montrer que toute matrice orthogonale U est une matrice invertible et que sa matrice inverse $U^{-1}$ n'est autre que sa matrice transposée ${}^{t}U$ . La proposition suivante montre que cette propriété caractérise les matrices orthogonales. 

```txt
PROPOSITION 8.25 Pour U ∈ M_n(R) les assertions suivantes sont équivalentes :
(1) la matrice U est une matrice orthogonale;
(2) la matrice U est inversible et U^{-1} = ^t U;
(3) les colonnes (resp. les lignes) de la matrice U forment une base orthonormée pour le produit scalaire canonique de R^n. 
```

Démonstration L'implication (1) $\Rightarrow$ (2) a été justifiée en préambule. Nous allons montrer successivement que (2) implique (3) puis que (3) implique (1) ce qui établira les équivalences par transitivité. 

On considère sur $\mathbb{R}^n$ le produit scalaire canonique que l'on note $\langle \cdot, \cdot \rangle$ et on désigne par $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ la base canonique de $\mathbb{R}^n$ . Cette base est orthonormée pour le produit scalaire canonique, i.e. $\langle \mathbf{e}_i, \mathbf{e}_j \rangle = 0$ si $i \neq j$ et $\langle \mathbf{e}_i, \mathbf{e}_i \rangle = 1$ . 

$\triangleright$ Supposons que l'assertion (2) soit vraie, c'est-à-dire supposons que la ma-trice U est inversible et $\mathrm{U}^{-1} = {}^{t}\mathrm{U}$ . On a en particulier ${}^{t}\mathrm{UU} = \mathrm{Id}$ . Les colonnes de la matrice U sont les vecteurs $\mathrm{Ue}_i$ où les $\mathbf{e}_i$ correspondent aux vecteurs de la base canonique de $\mathbb{R}^n$ . En utilisant la proposition 8.24, on obtient 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \langle \mathrm{Ue} _ {i}, \mathrm{Ue} _ {j} \rangle = \langle \mathbf {e} _ {i}, ^ {t} \mathrm{UUe} _ {j} \rangle = \langle \mathbf {e} _ {i}, \mathbf {e} _ {j} \rangle = \delta_ {i j}.
$$

On en déduit que la famille $\{\mathrm{Ue}_1, \ldots, \mathrm{Ue}_n\}$ est aussi une famille orthonormée et par conséquent $^{(86)}$ que c'est une famille libre. Puisque $^{(87)}$ son cardinal est égal à la dimension de l'espace $\mathbb{R}^n$ , c'est une base de l'espace vectoriel $\mathbb{R}^n$ . Ainsi, les colonnes de la matrice U forment une base orthonormale de $\mathbb{R}^n$ . Le même raisonnement avec la matrice $^t\mathrm{U}$ à la place de U montre que les lignes de U forment aussi une base orthonormale de $\mathbb{R}^n$ . On a donc établit que (2) $\Rightarrow$ (3). 

$\triangleright$ Supposons que l'assertion (3) soit vraie. Pour montrer que la matrice U est une matrice orthogonale, d'après la proposition 8.21, on peut montrer que pour tout vecteur $X \in R^{n}$ on a $\|UX\|^{2} = \|X\|^{2}$ . La décomposition d'un vecteur X de $R^{n}$ dans la base canonique $(\mathbf{e}_{1}, \ldots, \mathbf{e}_{n})$ sous la forme $X = \sum_{i=1}^{n} x_{i} e_{i}$ implique, par linéarité, que l'on a 

$$
\mathrm{UX} = \mathrm{U} \left(\sum_ {i = 1} ^ {n} x _ {i} \mathbf {e} _ {i}\right) = \sum_ {i = 1} ^ {n} x _ {i} \left(\mathrm{U} \mathbf {e} _ {i}\right).
$$

Les familles $\{\mathbf{e}_1, \ldots, \mathbf{e}_n\}$ et $\{\mathrm{Ue}_1, \ldots, \mathrm{Ue}_n\}$ étant toute les deux orthonormales, on en déduit (88) que $\|X\|^2 = \sum_{i=1}^{n} x_i^2$ et que $\|UX\|^2 = \sum_{i=1}^{n} x_i^2$ . On en conclut que $\|UX\|^2 = \|X\|^2$ . 

Inverser une matrice n'est en général pas très « simple » $^{(89)}$ , par contre, calculer la transposée d'une matrice est « simple » $^{(90)}$ . Un des avantages des matrices orthogonales est que, d'après la proposition 8.25, leurs inverses sont leurs transposées. 

Exemple Considérons la matrice 

$$
\mathrm{U} = \left( \begin{array}{c c c} 2 / \sqrt {6} & 0 & 1 / \sqrt {3} \\ 1 / \sqrt {6} & 1 / \sqrt {2} & - 1 / \sqrt {3} \\ - 1 / \sqrt {6} & 1 / \sqrt {2} & 1 / \sqrt {3} \end{array} \right).
$$

Il s'agit d'une matrice orthogonale car ses colonnes $C_1$ , $C_2$ et $C_3$ forment une base orthonormée de $\mathbb{R}^3$ pour le produit scalaire canonique puisque : 

$$
\begin{array}{r l} & {\langle \mathrm{C} _ {1}, \mathrm{C} _ {2} \rangle = 0, \quad \langle \mathrm{C} _ {2}, \mathrm{C} _ {3} \rangle = 0, \quad \langle \mathrm{C} _ {3}, \mathrm{C} _ {1} \rangle = 0,} \\ & {\| \mathrm{C} _ {1} \| = 1, \quad \| \mathrm{C} _ {2} \| = 1 \quad \text {et} \quad \| \mathrm{C} _ {3} \| = 1.} \end{array}
$$

On en déduit d'après la proposition 8.25 que la matrice U est une matrice inversible et que son inverse est donné par sa transposée : 

$$
\mathrm{U} ^ {- 1} = \left( \begin{array}{c c c} 2 / \sqrt {6} & 1 / \sqrt {6} & - 1 / \sqrt {6} \\ 0 & 1 / \sqrt {2} & 1 / \sqrt {2} \\ 1 / \sqrt {3} & - 1 / \sqrt {3} & 1 / \sqrt {3} \end{array} \right).
$$

Exercice 8.7 Montrer que la matrice suivante est inversible et calculer son inverse : 

$$
A = \frac {1}{3} \left( \begin{array}{c c c} 2 & 2 & 1 \\ - 1 & 2 & - 2 \\ - 2 & 1 & - 2 \end{array} \right).
$$

Nous avons indiqué qu'il y avait une correspondance (un isomorphisme) entre l'espace vectoriel $\mathcal{M}_{n}(\mathbb{R})$ des matrices carrées de taille $n$ à coefficients réels et l'espace vectoriel $\mathcal{L}(\mathbb{R}^{n},\mathbb{R}^{n})$ des applications linéaires de $\mathbb{R}^{n}$ dans $\mathbb{R}^{n}$ . Il est donc possible de traduire en terme d'applications linéaires les propriétés liées aux matrices orthogonales. 

DÉFINITION 8.20 Soient u une isométrie d'un espace euclidien E et U la matrice de u dans une base orthonormale de E.

✗ On appelle endomorphisme adjoint de u, et on note $^{t}$ u, l'endomorphisme associé à la matrice $^{t}$ U.

✗ On dit qu'un sous-ensemble F de E est stable par l'endomorphisme u (ou par la matrice U) si pour tout x ∈ F on a u(x) ∈ F. 

Remarque On sait que, pour une matrice $A \in \mathcal{M}_{n}(\mathbb{R})$ on a $^{t}(^{t}A) = A$ . D'après la définition précédente, on en déduit que pour isométrie u d'un espace euclidien E, on a $^{t}(^{t}u) = u$ . 

On a le lien suivant entre les sous-espaces stables par un endomorphisme et ceux stables par l'endomorphisme adjoint. 

PROPOSITION 8.26 Soient u une isométrie d'un espace euclidien E et F un sous-ensemble de E. Si F est stable par l'endomorphisme u alors $F^{\perp}$ est stable par l'endomorphisme adjoint $^{t}u$ . 

Démonstration Considérons une isométrie $u$ de $E$ et un sous-ensemble $F$ de $E$ stable par $u$ . Pour montrer que $F^{\perp}$ est stable par $^{t}u$ , il faut prouver que 

$$
\forall \mathbf {y} \in E \quad \left(\mathbf {y} \in F ^ {\perp} \implies {} ^ {t} u (\mathbf {y}) \in F ^ {\perp}\right).
$$

Soit $\mathbf{y} \in F^{\perp}$ . Pour tout $\mathbf{z} \in F$ , formons le produit scalaire $\langle^{t}u(\mathbf{y}), \mathbf{z} \rangle$ . Matriciellement, en notant U la matrice de l'endomorphisme $u$ dans une base donnée de $E$ , Y et Z les vecteurs colonnes représentant $\mathbf{y}$ et $\mathbf{z}$ dans la même base, on a $^{(91)}$ 

$$
\langle^ {t} u (\mathbf {y}), \mathbf {z} \rangle = \langle^ {t} \mathrm{UY}, \mathrm{Z} \rangle_ {\mathbb {R} ^ {n}}.
$$

```txt
PROPOSITION 8.27
Le déterminant d'une matrice orthogonale vaut +1 ou -1. 
```

En vertu des propriétés du produit scalaire vis-à-vis de la transposition, voir la proposition 8.24 p. 493, on en déduit que 

$$
\langle^ {t} u (\mathbf {y}), \mathbf {z} \rangle = \langle \mathrm{Y}, \mathrm{UZ} \rangle_ {\mathbb {R} ^ {n}} = \langle \mathbf {y}, u (\mathbf {z}) \rangle .
$$

Puisque $F$ est stable par $u$ et que $\mathbf{z} \in F$ , on a $u(\mathbf{z}) \in F$ . De plus, comme $\mathbf{y} \in F^{\perp}$ , on en déduit que 

$$
\langle^ {t} u (\mathbf {y}), \mathbf {z} \rangle = \langle \mathbf {y}, u (\mathbf {z}) \rangle = 0.
$$

Ceci prouve que $^{t}u(\mathbf{y}) \in F^{\perp}$ . 

Remarque La proposition 8.25 peut se traduire en terme d'applications linéaires de la façon suivante : u est une isométrie si et seulement si u est inversible et $u^{-1} = {}^{t}u$ . 

Démonstration Considérons une matrice orthogonale U. Puisque ${}^{t}UU=Id$ , on a $\det(^{t}UU)=\det(^{t}U)\det(U)=1$ . Puisque le déterminant d'une matrice est égale au déterminant de sa transposée $^{(92)}$ , on obtient $(\det(U))^{2}=1$ . La matrice U étant réelle, son déterminant est un nombre réel; on en déduit que $\det(U)=1$ ou que $\det(U)=-1$ . 

Remarque L'ensemble des matrices orthogonales de déterminant +1 est noté $\mathrm{SO}_{n}(\mathbb{R})$ ; c'est un sous-groupe $^{(93)}$ de $(\mathrm{O}_{n}(\mathbb{R}),\times)$ qui est appelé groupe spécial orthogonal. 

## Cas de la dimension 2

La troisième assertion de la proposition 8.25 indique que toutes les isométries du plan $\mathbb{R}^{2}$ s'écrivent matriciellement sous la forme 

$$
\mathrm{U} = \left( \begin{array}{c c} a & b \\ c & d \end{array} \right) \quad \text { avec } \quad \left\{ \begin{array}{l} a ^ {2} + b ^ {2} = 1 \\ c ^ {2} + d ^ {2} = 1 \\ a b + c d = 0 \end{array} \right..\tag{23}
$$

Les deux premières égalités de (23) indiquent qu'il existe $(\theta, \phi) \in [0, 2\pi[^{2}]$ tel que $a = \cos(\theta)$ , $b = \sin(\theta)$ , $c = \cos(\phi)$ et $d = \sin(\phi)$ . En utilisant la dernière égalité de (23) on a $\phi = \theta \pm \pi/2 \pmod{2\pi}$ . La matrice U est donc l'une des deux formes suivantes : 

$$
\mathrm{R} _ {\theta} = \left( \begin{array}{c c} \cos (\theta) & - \sin (\theta) \\ \sin (\theta) & \cos (\theta) \end{array} \right) \quad \text {ou} \quad \mathrm{S} _ {\theta} = \left( \begin{array}{c c} \cos (\theta) & \sin (\theta) \\ \sin (\theta) & - \cos (\theta) \end{array} \right).
$$

Dans le premier cas, on a $\det(R_{\theta}) = +1$ alors que dans le second cas, on a $\det(S_{\theta}) = -1$ . Notons que les matrices $S_{\theta}$ possède toujours deux valeurs propres réelles distinctes (1 et -1). La matrice $S_{\theta}$ est donc diagonalisable $^{(94)}$ et s'écrit dans une base de vecteurs propres 

$$
\left( \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right).
$$

## 8.3.3 Description géométrique des isométries

On dispose maintenant de deux points de vue concernant les isométries : le point de vue des applications linéaires où une isométrie est une application linéaire ne « changeant » pas le produit scalaire, et le point de vue matricielle où la matrice d'une isométrie est une matrice orthogonale. On va s'intéresser au point de vue géométrique, tout d'abord dans le cas du plan $R^{2}$ puis dans le cas plus général d'un espace vectoriel de dimension finie. 

Du point de vue des applications linéaires, la proposition 8.27 permet de distinguer les isométries dont le déterminant $^{(95)}$ est +1 de celles dont le déterminant est -1. 

```txt
DÉFINITION 8.21 Soit u une isométrie d'un espace euclidien.
✗ On dit que u est une rotation (ou une isométrie directe) si son déterminant vaut +1,
✗ On dit que u est une isométrie indirecte si son déterminant vaut -1. 
```

Contrairement à l'ensemble des isométries directes, l'ensemble des isométries indirectes ne possède pas de structure de groupe. En effet, si deux matrices ont pour déterminant -1 alors leur produit aura pour déterminant +1 : le produit de deux isométries indirectes n'est pas une isométrie indirecte. 

Cas de la dimension $n = 2$ 

On déduit de l'étude effectuée à la p. 497, le résultat suivant. 

THÉORÈME 8.7 Les rotations du plan ont pour matrice 

$$
\mathrm{R} _ {\theta} = \left( \begin{array}{c c} \cos (\theta) & - \sin (\theta) \\ \sin (\theta) & \cos (\theta) \end{array} \right) a v e c \theta \in [ 0, 2 \pi [,
$$

et les isométries indirectes du plan ont pour matrice 

$$
\mathrm{S} = \left( \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right).
$$

Géométriquement, les isométries indirectes correspondent à des symétries par rapport à une droite vectorielle. Cette droite peut être déterminée en trouvant l'espace propre associé à la valeur propre +1. 

Exemple Considérons l'endomorphisme $u$ de l'espace vectoriel $\mathbb{R}^{2}$ dont la ma-trice dans la base canonique $(\mathbf{e}_{1},\mathbf{e}_{2})$ de $\mathbb{R}^{2}$ est 

$$
\mathrm{A} = \operatorname{Mat} (u, (\mathbf {e} _ {1}, \mathbf {e} _ {2})) = \frac {1}{\sqrt {2}} \left( \begin{array}{c c} 1 & 1 \\ 1 & - 1 \end{array} \right).
$$

On vérifie aisément que la matrice A est orthogonale (par exemple en vérifiant que les deux colonnes de cette matrice forment une base orthonormale de $\mathbb{R}^2$ ). Par conséquent, l'endomorphisme $u$ est une isométrie. Puisque le déterminant de A vaut $-1$ , il s'agit d'une isométrie indirecte. 

Recherchons une base de $\mathbb{R}^2$ dans laquelle la matrice de $u$ est égale à la matrice $S = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ . Pour cela, on diagonalise la matrice A. Un vecteur propre associé à la valeur propre 1 est le vecteur $\varepsilon_1 = (1, \sqrt{2} - 1)$ et un vecteur propre associé à la valeur propre $-1$ est le vecteur $\varepsilon_2 = (1, -\sqrt{2} - 1)$ . Ainsi, dans la base $(\varepsilon_1, \varepsilon_2)$ , la matrice de l'endomorphisme $u$ vaut S : 

$$
\operatorname{Mat} (u, (\varepsilon_ {1}, \varepsilon_ {2})) = \left( \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right).
$$

Si on désigne par $x_{1}$ et $x_{2}$ les deux composantes d'un vecteur $\mathbf{x} \in \mathbb{R}^{2}$ dans la base $(\varepsilon_{1}, \varepsilon_{2})$ alors on a 

$$
u (\mathbf {x}) = u (x _ {1} \varepsilon_ {1} + x _ {2} \varepsilon_ {2}) = x _ {1} u (\varepsilon_ {1}) + x _ {2} u (\varepsilon_ {2}) = x _ {1} \varepsilon_ {1} - x _ {2} \varepsilon_ {2}.
$$

L'application $u$ est la symétrie par rapport à la droite vectorielle dirigée par le vecteur $\varepsilon_{1}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/c1825a1518cda09285c8d1618c95e4307f058e5d989c530efe8cbeec53b11cb3.jpg)



Fig. 2 Symétrie par rapport à une droite vectorielle.


Cas de la dimension $n > 2$ 

Dans le cas d'un espace euclidien de dimension $n > 2$ , on a le résultat suivant. 

THÉORÈME 8.8 Soit u une isométrie d'un espace euclidien E. Il existe une base orthonormée de E dans laquelle la matrice de u est de la forme 

$$
\mathrm{U} = \left( \begin{array}{c c c c c c} \varepsilon_ {1} & & & & & \\ & & & & 0 & \\ & & \varepsilon_ {r} & & \\ & & & R _ {\theta_ {1}} & & \\ & 0 & & & & R _ {\theta_ {s}} \end{array} \right)
$$

avec $r \in \mathbb{N}$ , $s \in \mathbb{N}$ et où pour tout $i \in \{1, \ldots, r\}$ , $\varepsilon_i \in \{-1, +1\}$ et pour tout $j \in \{1, \ldots, s\}$ , $\theta_j \in [0, 2\pi[$ . 

Démonstration La démonstration est basée sur une récurrence sur la dimension n de l'espace euclidien E dont le principe est le suivant. 

$\triangleright$ Dans le cas $n = 1$ , le résultat est immédiat puisque les seules isométries de $\mathbb{R}$ sont les applications $x \in \mathbb{R} \mapsto x$ et $x \in \mathbb{R} \mapsto -x$ dont les matrices dans une base de $\mathbb{R}$ sont respectivement (1) et (-1). 

$\triangleright$ Supposons que le théorème soit vrai pour tout espace euclidien de dimension inférieure strictement à $n$ . Considérons une isométrie $u$ d'un espace euclidien de dimension $n$ . On distingue deux cas. 

- Si $u$ possède au moins une valeur propre réelle alors on note $\mathbf{e}_1$ un vecteur propre associé à cette valeur propre. On remarque $^{(96)}$ que la droite $\mathbb{R}\mathbf{e}_1$ est stable 

par $u$ . D'après la proposition 8.26, on en déduit le sous-espace $H = (\mathbb{R}\mathrm{e}_1)^\perp$ est stable par $^t u$ . La dimension de $H$ est strictement inférieure à $n$ et on applique l'hypothèse de récurrence à l'endomorphisme $^t u: H \to H$ . 

- Si $u$ ne possède pas de valeur propre réelle alors on exhibe un plan vectoriel $P$ stable par $u$ en considérant l'endomorphisme $^{(97)}$ $f = u + u^{-1}$ . Puisque $u$ est une isométrie on a $^t u = u^{-1}$ et la matrice associée à l'endomorphisme $f$ est une matrice symétrique. On verra à la proposition 8.28 que tout endomorphisme symétrique admet une valeur propre réelle. Notons $\mathbf{e}_1$ un vecteur propre de $f$ associé à cette valeur propre $\lambda$ ; on a 

$$
(u + u ^ {- 1}) (\mathbf {e} _ {1}) = u (\mathbf {e} _ {1}) + u ^ {- 1} (\mathbf {e} _ {1}) = \lambda \mathbf {e} _ {1}.\tag{24}
$$

Notons $\mathbf{e}_2 = u(\mathbf{e}_1)$ ; en appliquant l'endomorphisme $u$ à chaque membre de l'égalité (24) on obtient $u(\mathbf{e}_2) + \mathbf{e}_1 = \lambda \mathbf{e}_2$ . On a donc $u(\mathbf{e}_1) = \mathbf{e}_2$ et $u(\mathbf{e}_2) = \lambda \mathbf{e}_2 - \mathbf{e}_1$ et on en déduit que le plan vectoriel $P$ engendré par les vecteurs $\mathbf{e}_1$ et $\mathbf{e}_2$ est stable par $u$ . L'endomorphisme $u$ restreint au plan $P, u: P \to P$ est une isométrie et d'après l'étude en dimension 2, on sait $^{(98)}$ qu'il s'agit d'une rotation. D'après la proposition 8.26, l'endomorphisme $^t u$ est stable par $P^\perp$ et la dimension de $P^\perp$ est strictement inférieure à $n$ . On peut donc appliquer l'hypothèse de récurrence à l'endomorphisme $^t u: P^\perp \to P^\perp$ . 

Le théorème 8.8 n'exclut pas d'avoir r = 0 ou s = 0. Autrement dit, une isométrie d'un espace euclidien peut avoir pour matrice 

$$
\mathrm{U} = \left( \begin{array}{c c c} \varepsilon_ {1} & & \\ & & \varepsilon_ {r} \end{array} \right) ^ {\cdot} \quad \text {ou} \quad \mathrm{U} = \left( \begin{array}{c c c} R _ {\theta_ {1}} & & \\ & & R _ {\theta_ {s}} \end{array} \right).
$$

On notera que le second cas ne peut se produire que si la dimension de E est paire. 

Cas de la dimension $n = 3$ 

Si E est un espace de dimension 3, le théorème 8.8 prend la forme suivante. 

THÉORÈME 8.9 Soit u une isométrie d'un espace euclidien E de dimension 3. Il existe une base orthonormée de E dans laquelle la matrice de u a l'une des formes suivantes : 

$$
\left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & - 1 & 0 \\ 0 & 0 & - 1 \end{array} \right) \quad o u \quad \left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right) \quad o u \quad \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & \cos (\theta) & - \sin (\theta) \\ 0 & \sin (\theta) & \cos (\theta) \end{array} \right)
$$

avec $\theta \in [0, 2\pi[$ . 

Dans le théorème 8.9, les deux premiers cas correspondent aux isométries indirectes car le déterminant de la matrice vaut -1. Le dernier cas correspond aux rotations (le déterminant de la matrice vaut +1). 

En pratique, lorsque l'on dispose d'une rotation en dimension 3, c'est-à-dire d'une isométrie de $\mathbb{R}^3$ de déterminant $+1$ , on ne dispose pas toujours d'une base dans laquelle cette rotation a l'expression donnée par le théorème 8.9. Néanmoins, on peut déterminer l'angle de cette rotation (la valeur $\theta$ dans le théorème 8.9) en calculant la trace de l'isométrie $^{(99)}$ ; on a $\mathrm{Tr}(u) = 2\cos(\theta) + 1$ , ce qui permet d'obtenir la valeur de $\cos(\theta)$ . On détermine l'angle $\theta$ en connaissant le signe de $\sin(\theta)$ . Celui-ci est donné par le signe du déterminant de la famille de trois vecteurs ( $\mathbf{e}_1, \mathbf{x}, u(\mathbf{x})$ ) où $\mathbf{e}_1$ est le vecteur propre de $u$ associé à la valeur propre 1 (ce vecteur est appelé l'axe de la rotation) et $\mathbf{x}$ un vecteur non colinéaire à l'axe de la rotation. 

Exemple Considérons la matrice 

$$
U = \left( \begin{array}{c c c} 2 / \sqrt {6} & 0 & 1 / \sqrt {3} \\ 1 / \sqrt {6} & 1 / \sqrt {2} & - 1 / \sqrt {3} \\ - 1 / \sqrt {6} & 1 / \sqrt {2} & 1 / \sqrt {3} \end{array} \right).
$$

On a vu p. 495 que la matrice U est une matrice orthogonale. On a det(U) = 1 ce qui montre que la matrice U est la matrice d'une rotation. 

L'axe de cette rotation est l'ensemble des vecteurs invariants par cette rotation, autrement dit l'axe de la rotation correspond à l'espace propre associé à la valeur propre +1 (un vecteur propre $e_{1}$ associé à la valeur propre 1 vérifie $Ue_{1} = e_{1}$ ). En résolvant le système linéaire $Ux = x$ , on établit que ce vecteur propre est 

$$
\mathbf {e} _ {1} = \left( \begin{array}{c} 1 \\ (\sqrt {2} + 1) (\sqrt {3} - \sqrt {2}) \\ \sqrt {3} - \sqrt {2} \end{array} \right).
$$

$\triangleright$ Pour déterminer l'angle $\theta$ de la rotation, on utilise la trace de la matrice U; on a $\operatorname{Tr}(\mathbf{U}) = \frac{2 + \sqrt{2} + \sqrt{3}}{\sqrt{6}} = 2\cos (\theta) + 1$ d'où $\cos (\theta) = \frac{2 + \sqrt{2} + \sqrt{3} - \sqrt{6}}{2\sqrt{6}}$ . Comme le vecteur $\mathbf{x} = (1,0,0)$ n'est pas colinéaire à $\mathbf{e}_1$ , le signe de $\sin (\theta)$ est celui du déterminant de la famille $\{\mathbf{e}_1,\mathbf{x},u(\mathbf{x})\}$ . On a $^{(100)}$ 

$$
\det (\mathbf {e} _ {1}, \mathbf {x}, u (\mathbf {x})) = \left| \begin{array}{c c c} 1 & 1 & 2 / \sqrt {6} \\ (\sqrt {2} + 1) (\sqrt {3} - \sqrt {2}) & 0 & 1 / \sqrt {6} \\ \sqrt {3} - \sqrt {2} & 0 & - 1 / \sqrt {6} \end{array} \right| = \frac {1 + \sqrt {2}}{\sqrt {3}} (\sqrt {3} - \sqrt {2}).
$$

Ce déterminant étant positif, on a $\sin(\theta) > 0$ donc $\theta \in]0$ , $\pi[$ et par conséquent la relation $\cos(\theta) = \frac{2 + \sqrt{2} + \sqrt{3} - \sqrt{6}}{2\sqrt{6}}$ implique $\theta = \arccos(\frac{2 + \sqrt{2} + \sqrt{3} - \sqrt{6}}{(2\sqrt{6})}) \approx 56, 6^{\circ}$ . 

## 8.4 Diagonalisation des matrices symétriques réelles

## Rappel sur la diagonalisation

De manière générale, diagonaliser une matrice $A \in \mathcal{M}_{n}(\mathbb{R})$ , c'est trouver une matrice semblable à A qui soit diagonale. Plus précisément, une matrice A est diagonalisable s'il existe une matrice invertible $P \in \mathrm{GL}_{n}(\mathbb{R})$ et une matrice diagonale $D \in \mathcal{M}_{n}(\mathbb{R})$ telles que $D = P^{-1}AP$ . Diagonaliser A, c'est trouver D et P. 

En terme d'application linéaire, un endomorphisme $f$ d'un $\mathbb{R}$ -espace vectoriel $E$ de dimension finie est dit diagonalisable sur $\mathbb{R}$ s'il existe une base de $E$ formée de vecteurs propres de $f$ . Diagonaliser $f$ , c'est trouver une telle base. 

Tous les endomorphismes ne sont pas diagonalisables. En effet, on montre $^{(101)}$ qu'un endomorphisme d'un R-espace vectoriel E est diagonalisable si et seulement si les deux conditions suivantes sont satisfaites : 

1. le nombre de ses valeurs propres (comptées avec leur multiplicité) est égal à la dimension de E; 

2. la dimension de chacun des sous-espaces propres est égale à l'ordre de multiplicité de la valeur propre correspondante. 

Il existe des endomorphismes pour lesquels l'une ou l'autre de ces deux conditions (ou les deux à la fois) n'est pas vérifiée. En particulier, on sait que le nombre de valeurs propres correspond au nombre de racines réelles du polynôme caractéristique. Ce polynôme étant de degré égal à n (la dimension de E), on sait que le nombre de racine ne peut excéder n mais rien n'affirme que ce polynôme a exactement n racines réelles. 

Nous allons montrer dans cette partie que toutes les matrices symétriques à coefficients réels sont diagonalisables. De plus, nous établirons que les matrices de passage P qui permettent de diagonaliser les matrices symétriques réelles peuvent être choisies orthogonales. Commençons par étudier quelques propriétés des matrices symétriques réelles. 

PROPOSITION 8.28 Toutes les valeurs propres d'une matrice symétrique à coefficients réels sont réelles. 

Démonstration Toute matrice à coefficients réels admet au moins $^{(102)}$ une valeur propre dans C. Considérons $\lambda \in C$ une valeur propre complexe d'une matrice symétrique réelle $M \in \mathcal{M}_n(\mathbb{R})$ . Afin de montrer que cette valeur propre est réelle, on va montrer qu'elle est égale à son conjugué, c'est-à-dire que $\lambda = \overline{\lambda}$ . 

Soit $Z \in \mathbb{C}^n \setminus \{\mathbf{0}\}$ un vecteur propre associé à la valeur propre $\lambda$ ; on a 

$$
\mathrm{MZ} = \lambda \mathrm{Z}.\tag{25}
$$

D'une part, en multipliant l'égalité (25) par $^{t}\overline{\mathbb{Z}}$ à gauche, on obtient 

$$
^ t \overline {{\mathbb {Z}}} \mathrm{MZ} = \lambda^ {t} \overline {{\mathbb {Z}}} \mathrm{Z}.\tag{26}
$$

D'autre part, en transposant l'égalité (25), on a $^{t}\mathbf{Z}^{t}\mathbf{M} = \lambda^{t}\mathbf{Z}$ . Puisque la matrice M est symétrique, on en déduit $^{t}\mathbf{Z}\mathbf{M} = \lambda^{t}\mathbf{Z}$ . En prenant le conjugué de cette égalité, on a $^{t}\overline{\mathbf{Z}}\overline{\mathbf{M}} = \overline{\lambda}^{t}\overline{\mathbf{Z}}$ . La matrice M étant réelle, on obtient $^{t}\overline{\mathbf{Z}}\mathbf{M} = \overline{\lambda}^{t}\overline{\mathbf{Z}}$ . Enfin, en multipliant cette égalité par Z à droite, on a 

$$
^ t \overline {{\mathbb {Z}}} \mathrm{MZ} = \overline {{\lambda}} ^ {t} \overline {{\mathbb {Z}}} \mathrm{Z}.\tag{27}
$$

Les relations (26) et (27) permettent d'affirmer que $\lambda^{t}\overline{\mathbb{Z}}\mathbb{Z} = \overline{\lambda}^{t}\overline{\mathbb{Z}}\mathbb{Z}$ . Puisque $Z = (z_1, \ldots, z_n)$ est non nul, on a $^{t}\overline{\mathbb{Z}}\mathbb{Z} = |z_1|^2 + \cdots + |z_n|^2 \neq 0$ . On en déduit donc que $\lambda = \overline{\lambda}$ , autrement dit $\lambda \in \mathbb{R}$ . 

PROPOSITION 8.29 Les sous-espaces propres d'une matrice symétrique à coefficients réels sont deux à deux orthogonaux $^{(103)}$ . 

Démonstration Soient $\lambda$ et $\mu$ deux valeurs propres distinctes $^{(104)}$ de la ma-trice M; d'après la proposition 8.28, ces valeurs propres sont réelles. Considérons deux sous-espaces propres $E_{\lambda}$ et $E_{\mu}$ associés respectivement aux deux valeurs $\lambda$ et $\mu$ . Pour montrer que $E_{\lambda}$ est orthogonal à $E_{\mu}$ , il faut montrer que pour tous $X \in E_{\lambda}$ et $Y \in E_{\mu}$ on a $\langle X, Y \rangle_{\mathbb{R}^n} = 0$ , c'est-à-dire $^t\mathrm{YX} = 0$ . 

La matrice M étant symétrique on a ${}^{t}YMX = {}^{t}({}^{t}XMY)$ . Or, par définition d'un sous-espace propre, on a MX = λX et MY = μY. Cela implique que $\lambda^{t}YX = \mu^{t}({}^{t}XY)$ , c'est-à-dire que $(\lambda - \mu)^{t}YX = 0$ . Puisque $\lambda \neq \mu$ , on en conclut que ${}^{t}YX = 0$ . 

THÉORÈME 8.10 Toute matrice symétrique réelle est diagonalisable dans une base orthonormale. Autrement dit, si $\mathrm{M} \in S_n(\mathbb{R})$ alors il existe une matrice orthogonale $\mathrm{P} \in \mathrm{O}_n(\mathbb{R})$ telle que $\mathrm{P}^{-1}\mathrm{MP}$ soit une matrice diagonale réelle. 

Démonstration On procède par récurrence sur la taille n de la matrice M. Si n = 1 alors M est diagonale et le résultat est vérifié. Supposons le théorème démontré pour toutes les matrices symétriques réelles de taille n - 1 et montrons qu'il est vrai pour toutes les matrices symétriques réelles de taille n. 

Soit M une matrice symétrique réelle de taille n. On sait d'après la proposition 8.28 que M possède au moins une valeur propre réelle. Notons $\lambda_1 \in \mathbb{R}$ cette valeur propre et $\mathbf{v} \in \mathbb{R}^n \setminus \{\mathbf{0}\}$ un vecteur propre associé. Le vecteur $\mathbf{e}_1 = \mathbf{v}/\|\mathbf{v}\|$ est aussi un vecteur propre associé à $\lambda_1$ ; il est de norme 1 et la droite $\mathbb{R}\mathbf{e}_1$ est stable $^{(105)}$ par M. D'après la proposition 8.26, on en déduit que $H = (\mathbb{R}\mathbf{e}_1)^\perp$ est stable par $^t\mathbf{M}$ . La matrice M étant symétrique, il s'ensuit que l'espace vectoriel $H$ est stable par M. 

En notant $u$ l'endomorphisme associé à la matrice M, on a donc montré que $u$ est un endomorphisme de $H$ sur $H$ . Puisque $\dim H = n - 1$ , on peut appliquer l'hypothèse de récurrence à la matrice de l'endomorphisme $u: H \to H$ . Il existe une base orthonormale $(\mathbf{e}_2, \ldots, \mathbf{e}_n)$ de $H$ dans laquelle $u|_H$ est diagonale, c'est-à-dire telle que pour tout $i \in \{2, \ldots, n\}$ on a $u(\mathbf{e}_i) = \lambda_i \mathbf{e}_i$ avec $\lambda_i \in \mathbb{R}$ . En complétant cette base avec le vecteur $\mathbf{e}_1$ , on obtient une base de $\mathbb{R}^n$ qui convient puisque d'une part on a 

$$
\forall i \in \{1, \dots , n \} \quad \exists \lambda_ {i} \in \mathbb {R} \quad u (\mathbf {e} _ {i}) = \lambda_ {i} \mathbf {e} _ {i},
$$

ce qui exprime le fait que dans cette base $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ la matrice de $u$ est diagonale, et d'autre part la base $(\mathbf{e}_1, \ldots, \mathbf{e}_n)$ est une base orthonormale puisque la famille $\{\mathbf{e}_2, \ldots, \mathbf{e}_n\}$ est orthogonale et que le vecteur $\mathbf{e}_1$ de norme 1 et orthogonale à $H$ , donc à la famille $\{\mathbf{e}_2, \ldots, \mathbf{e}_n\}$ . 

Ne pas confondre ce résultat avec celui énoncé dans la proposition 8.11 qui dit que toute matrice symétrique réelle est congrue à une matrice diagonale. Ici, le résultat est plus fort : le théorème 8.10 indique que la matrice de passage est orthogonale. 

Le résultat énoncé dans le théorème 8.10 admet des corollaires intéressants. En effet, le fait d'affirmer que toute matrice symétrique réelle se diagonalise dans une base orthonormale laisse libre choix au sens donné au mot « orthonormale ». Plus précisément, on ne spécifie pas par rapport à quel produit scalaire la base est orthonormale. Prenons ainsi deux formes quadratiques $q$ et $q'$ telles que $q$ est définie positive (et permet donc de définir un produit scalaire). Le théorème 8.10 affirme qu'il existe une base $\mathcal{B}_0$ qui est orthonormale pour $q$ et telle que la matrice de $q'$ dans $\mathcal{B}_0$ est une matrice diagonale. Un tel résultat est appelé un résultat de codiagonalisation puisque la matrice de $q$ dans $\mathcal{B}_0$ est la matrice identité (et par conséquent une matrice diagonale) et celle de $q'$ dans cette même base est elle aussi une matrice diagonale. 

Exemple La matrice $A = \begin{pmatrix} 16 & -12 \\ -12 & 9 \end{pmatrix}$ est une matrice symétrique réelle, elle est par conséquent diagonalisable dans une base orthonormale. 

Pour diagonaliser la matrice A, commençons par chercher ses valeurs propres. Le polynôme caractéristique P de A est donné par 

$$
P (\lambda) = \det (A - \lambda I d) = \det \left( \begin{array}{c c} 1 6 - \lambda & - 1 2 \\ - 1 2 & 9 - \lambda \end{array} \right) = \lambda (\lambda - 2 5).
$$

Les valeurs propres de A sont $\lambda_{1}=0$ et $\lambda_{2}=25$ . Pour déterminer la matrice de passage orthogonale, calculons les espaces propres associés à $\lambda_{1}$ et $\lambda_{2}$ . L'espace propre associé à $\lambda_{1}$ est l'ensemble des vecteurs $\mathbf{x}=^{t}(x,y)$ tels que $\mathbf{A}\mathbf{x}=\lambda_{1}\mathbf{x}$ . Ce qui donne ici $16x-12y=0$ . L'espace propre associé à la valeur propre $\lambda_{1}$ est donc engendré par $\mathbf{v}_{1}=^{t}(3,4)$ . Afin d'obtenir une matrice de passage orthogonale, considérons un vecteur colinéaire à $\mathbf{v}_{1}$ et de norme 1: 

$$
\mathbf {e} _ {1} = \frac {\mathbf {v} _ {1}}{\| \mathbf {v} _ {1} \|} = \binom{\frac {3}{5}}{\frac {4}{5}}.
$$

Pour calculer le second vecteur propre, on peut soit procéder comme pour le premier vecteur propre, soit utiliser le fait que la matrice de passage (c'est-à-dire la matrice formée par les vecteurs propres associés aux deux valeurs propres) doit être orthogonale. En utilisant cette seconde méthode, on établit qu'un vecteur orthogonal à $v_{1}$ et de norme 1 est donné par $\mathbf{e}_{2}=^{t}(-\frac{4}{5},\frac{3}{5})$ . La matrice A s'écrit $A=PD^{t}P$ avec $P=\begin{pmatrix}\frac{3}{5}&-\frac{4}{5}\\ \frac{4}{5}&\frac{3}{5}\end{pmatrix}$ et $D=\begin{pmatrix}0&0\\ 0&25\end{pmatrix}$ . 

Exercice 8.8 Considérons la matrice symétrique réelle 

$$
\mathrm{M} = \left( \begin{array}{c c c} 7 & 2 & - 2 \\ 2 & 4 & - 1 \\ - 2 & - 1 & 4 \end{array} \right).
$$

1 - Déterminer les valeurs propres de M. 

2 - Trouver les sous-espaces propres associés à chacune des valeurs propres et vérifier qu'ils sont orthogonaux deux à deux. 

3 - Diagonaliser la matrice M avec une matrice de passage orthogonale. 

## 8.5 Réduction des coniques et quadriques

## 8.5.1 Étude des coniques

Étant donné un triplet $(a, b, c) \in \mathbb{R}^3$ , l'ensemble des points $(x, y)$ du plan $\mathbb{R}^2$ qui sont les solutions de l'équation « linéaire » 

$$
a x + b y + c = 0
$$

correspond $^{(106)}$ généralement à une droite. On peut se demander de la même manière à quoi correspond géométriquement l'ensemble des points $(x,y)\in\mathbb{R}^{2}$ qui sont les solutions de l'équation « quadratique » 

$$
a x ^ {2} + b y ^ {2} + 2 c x y + \ell x + m y + h = 0?
$$

On appelle conique l'ensemble des points $(x,y)\in\mathbb{R}^{2}$ tels que 

$$
a x ^ {2} + b y ^ {2} + 2 c x y + \ell x + m y + h = 0 \quad a v e c (a, b, c, \ell , m, h) \in \mathbb {R} ^ {6}.
$$

Étant donné une conique, notons $P$ l'application définie sur $\mathbb{R}^{2}$ par 

$$
P (x, y) = a x ^ {2} + b y ^ {2} + 2 c x y + \ell x + m y + h.
$$

Elle peut se décomposer en la somme d'une forme quadratique $q$ sur $\mathbb{R}^{2}$ , d'une forme linéaire $L$ sur $\mathbb{R}^{2}$ et d'une forme constante $h$ ; on a $P = q + L + h$ avec 

$$
q (x, y) = a x ^ {2} + b y ^ {2} + 2 c x y \quad \mathrm{et} \quad L (x, y) = \ell x + m y.
$$

Introduisons la matrice de cette forme quadratique dans la base canonique de $\mathbb{R}^2$ 

$$
\mathrm{A} = \left( \begin{array}{c c} a & c \\ c & b \end{array} \right) \quad \text {et posons} \quad \mathrm{B} = \binom{\ell}{m}, \quad \mathrm{X} = \binom{x}{y}.
$$

L'expression matricielle de l'équation de la conique devient : 

$$
^ t \mathrm{XAX} + ^ {t} \mathrm{BX} + h = 0.
$$

## Autres définitions équivalentes des coniques

✗ Une définition géométrique des coniques d'où est issue la dénomination « conique » est la suivante : les coniques sont des courbes planes résultant de l'intersection d'un plan avec un cône de révolution dans $\mathbb{R}^{3}$ . Selon les positions relatives du plan et du cône, plus exactement selon l'angle d'inclinaison du plan avec l'axe du cône, on obtient les différents types de coniques, voir la figure 3 : 

- si cet angle est supérieur à l'angle d'ouverture du cône, l'intersection est une ellipse ; 

- si l'angle d'inclinaison est inférieur à l'angle d'ouverture, c'est une hyperbole; 

- si les deux angles sont égaux, c'est une parabole. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/41970fc6656278e87372639214b6bac75fa9ddf0b52b97bb3a7668adc0e71077.jpg)



Fig. 3 Intersection d'un plan et d'un cône.


✗ Une définition par foyer et directrice. Dans le plan, on considère une droite D, un point F non situé sur D et un réel e strictement positif. On appelle conique de droite directrice D, de foyer F et d'excentricité e l'ensemble des points M du plan $R^{2}$ vérifiant : 

$$
d (M, F) = e d (M, D),
$$

$d(M,F)$ mesurant la distance du point $M$ au point $F$ et $d(M,D)$ celle entre le point $M$ et la droite $D$ . 

- si $0 < e < 1$ alors l'ensemble des points $M$ est une ellipse; 

- si $e = 1$ alors l'ensemble des points $M$ est une parabole; 

- si $e > 1$ alors l'ensemble des points $M$ est une hyperbole. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/49495a3b5a6480b58222773cd5faaa6749f73fa3e2537b6fe69c628a04c25320.jpg)



Fig. 4 Conique définie par foyer et directrice.


✗ Une définition bifocale. L'ellipse peut être définie comme le lieu des points dont la somme des distances à deux points fixes appelés foyers de l'ellipse est constante et égale à une valeur fixée, voir la figure 5. 

$$
d (M, F) + d (M, F ^ {\prime}) = \text { constante }.
$$

Cette définition reste valable dans le cas du cercle, dans lequel les foyers sont confondus. L'hyperbole peut être définie comme le lieu des points dont la différence des distances à deux points fixes appelés foyers de l'hyperbole est constante et égale à une valeur fixée. La parabole n'a pas de définition bifocale. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/fe8e709f1baa381b24e22c9a3671e6a3dd1e4353abc130a465e4d77060c5dafc.jpg)



Fig. 5 Ellipse définie par deux foyers.


## 8.5.2 Classification des coniques

On peut classer les coniques selon la signature $\varepsilon(q) = (\alpha, \beta)$ de la forme quadratique qui lui est attachée $^{(107)}$ . 

DÉFINITION 8.23 Soit C une conique d'équation $ax^{2} + by^{2} + 2cxy + \ell x + my + h = 0.$ On note q la forme quadratique $(x, y) \in \mathbb{R}^{2} \mapsto ax^{2} + by^{2} + 2cxy$ et $\varepsilon(q)$ la signature de q.
✗ Si $\varepsilon(q) = (2, 0)$ ou $\varepsilon(q) = (0, 2)$ alors la conique C est appelée ellipse.
✗ Si $\varepsilon(q) = (1, 1)$ alors la conique C est appelée hyperbole.
✗ Si $\varepsilon(q) = (1, 0)$ ou $\varepsilon(q) = (0, 1)$ alors la conique C est appelée parabole. 

Notons que quasiment tous les cas possibles de coniques sont décrits dans cette définition. En effet, le rang d'un forme quadratique sur $\mathbb{R}^2$ ne pouvant excéder deux, on a nécessairement $\varepsilon(q) = (\alpha, \beta)$ avec $\alpha + \beta \leqslant 2$ . L'unique conique non décrite par la définition précédente est donc la conique pour laquelle la signature vaut $\varepsilon(q) = (0, 0)$ . Pour une telle conique, on a $q = 0$ et l'ensemble $\mathcal{C}$ est une droite. 

La signature d'une forme quadratique correspond au nombre de valeurs propres strictement positives et strictement négatives de la matrice de la forme quadratique dans une base. Connaître le déterminant $\Delta$ de cette matrice (c'est-à-dire le produit de ses deux valeurs propres) permet de connaître le genre de la conique. Pour une conique d'équation $ax^2 + by^2 + 2cxy + \ell x + my + h = 0$ , ce déterminant vaut $\Delta = ab - c^2$ . Si $\Delta > 0$ alors les deux valeurs propres doivent nécessairement être de même signe (et non nulles), la signature de la forme quadratique sera (2, 0) ou (0, 2) et la conique de genre ellipse. Si $\Delta = 0$ alors l'une des valeurs propres est nulle $^{(108)}$ : la signature est (1, 0) ou (0, 1) et on est dans le cas du genre parabole. Enfin, si $\Delta < 0$ alors les deux valeurs propres sont de signe opposé, l'une est strictement positive et l'autre strictement négative, la signature est (1, 1) et la conique est du genre hyperbole. Pour résumer, on a la classification suivante. 

PROPOSITION 8.30 Soit C une conique d'équation $ax^{2} + by^{2} + 2cxy + \ell x + my + h = 0,$ $où (a,b,c) \neq (0,0,0).$ ✗ Si ab - c² > 0 alors C est une ellipse.
✗ Si ab - c² = 0 alors C est une parabole.
✗ Si ab - c² < 0 alors C est une hyperbole. 

## 8.5.3 Description des différents genres de coniques

Nous venons de classer les coniques en trois catégories en fonction de la signature de la forme quadratique décrivant cette conique. Nous allons dans cette partie étudier géométriquement ces trois types de conique. 

Considérons une conique d'équation $ax^2 + by^2 + 2cxy + \ell x + my + h = 0$ . Notons (i,j) la base canonique du plan et (O;i,j) un repère du plan. Dans ce repère, la conique correspond à l'ensemble des points $\mathbf{x} = x\mathbf{i} + y\mathbf{j}$ satisfaisant $ax^2 + by^2 + 2cxy + \ell x + my + h = 0$ . 

On note q la forme quadratique définie sur $R^{2}$ par $q:(x,y)\mapsto ax^{2}+by^{2}+2cxy$ . 

## Description du genre parabole

Supposons que la signature de $q$ soit $(1,0)$ ou $(0,1)$ . La matrice de $q$ dans la base $(\mathbf{i},\mathbf{j})$ qui est une matrice symétrique et à coefficients réels est, d'après le théorème 8.10, diagonalisable dans une base orthonormale $(\mathbf{i}',\mathbf{j}')$ . Puisque la signature de $q$ est $(1,0)$ ou $(0,1)$ , une (et une seule) des valeurs propres de $q$ est nulle. Dans le repère $(O,\mathbf{i}',\mathbf{j}')$ l'équation de la conique s'écrit $^{(109)}$ 

$$
x ^ {\prime 2} + \ell^ {\prime} x ^ {\prime} + m ^ {\prime} y ^ {\prime} + h = 0.
$$

1. Supposons que $m' \neq 0$ et effectuons les changements de variables $x'' = x' + \ell'/2$ et $y'' = y' + (4h - \ell'^2)/(4m')$ . Géométriquement, ce changement de variables correspond à une translation du repère $(O; \mathbf{i}', \mathbf{j}')$ en le repère $(O'; \mathbf{i}', \mathbf{j}')$ où $O'$ a pour coordonnées $(-\ell'/2, (\ell'^2 - 4h)/(4m'))$ dans le repère $(O; \mathbf{i}', \mathbf{j}')$ . Dans ce nouveau repère, l'équation de la conique est : 

$$
y ^ {\prime \prime} = - \frac {1}{m ^ {\prime}} x ^ {\prime \prime 2}.
$$

La conique correspond donc au graphe de la fonction $x'' \mapsto -x''^2 / m'$ , voir la figure 6 à gauche. C'est une parabole. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/c532d52b0de4998fc919ee97839ef6afa952d8c16bc6fd440c10fc1774fb3cb8.jpg)



Fig. 6 Une parabole (à gauche) et deux droites parallèles (à droite).


2. Supposons que $m' = 0$ et effectuons le changement de variable $x'' = x' + \ell' / 2$ . On obtient, en posant $k = \ell' / 4 - h$ , pour équation de la conique 

$$
x ^ {\prime \prime 2} = k.
$$

Selon le signe du réel $k$ , on obtient deux droites distinctes ( $k > 0$ , voir la figure 6 à droite), une seule droite ( $k = 0$ ) ou l'ensemble vide ( $k < 0$ ). 

## Description du genre ellipse

Supposons que la signature de $q$ soit (2, 0) ou (0, 2). La matrice de $q$ dans la base $(\mathbf{i}, \mathbf{j})$ est une matrice symétrique à coefficients réels. D'après le théorème 8.10, elle est diagonalisable dans une base orthonormale $(\mathbf{i}', \mathbf{j}')$ . Puisque les deux valeurs propres sont de même signe (et non nulles), dans le repère $(O; \mathbf{i}', \mathbf{j}')$ l'équation de la conique s'écrit : 

$$
\frac {x ^ {\prime 2}}{a ^ {2}} + \frac {y ^ {\prime 2}}{b ^ {2}} + \ell^ {\prime} x ^ {\prime} + m ^ {\prime} y ^ {\prime} + h = 0.
$$

Effectuons le changement de variables $x'' = x' + a^2 \ell'/2$ et $y'' = y' + b^2 m'/2$ . Géométriquement, ce changement de variables correspond à une translation du repère $(O; \mathbf{i}', \mathbf{j}')$ en le repère $(O'; \mathbf{i}', \mathbf{j}')$ où l'origine $O'$ du nouveau repère a pour coordonnées $(-a^2 \ell'/2, -b^2 m'/2)$ dans $(O; \mathbf{i}', \mathbf{j}')$ . L'équation s'écrit sous la forme (on a posé $k = a^2 \ell'^2 / 4 + b^2 m'^2 / 4 - h$ ) 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} + \frac {y ^ {\prime \prime 2}}{b ^ {2}} = k.
$$

Si k > 0 alors la conique correspond à une ellipse $^{(110)}$ , voir la figure 7, si k = 0, la conique est réduite à un seul point et si k < 0 on obtient l'ensemble vide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/83acbef14cbc9409e1e42290e5094e3fc158ef74aa29f18532d43a044f4a9c7b.jpg)



Fig. 7 Une ellipse.


## Description du genre hyperbole

Supposons que la forme quadratique $q$ ait pour signature (1, 1). Comme pour les deux cas précédents, le théorème 8.10 permet d'affirmer que dans un repère $(O; i', j')$ l'équation de cette conique s'écrit 

$$
\frac {x ^ {\prime 2}}{a ^ {2}} - \frac {y ^ {\prime 2}}{b ^ {2}} + \ell^ {\prime} x ^ {\prime} + m ^ {\prime} y ^ {\prime} + h = 0.
$$

En utilisant le changement de variables $x'' = x' + a^2 \ell'/2$ et $y'' = y' + b^2 m'/2$ , on écrit l'équation de l'hyperbole sous la forme 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} - \frac {y ^ {\prime \prime 2}}{b ^ {2}} = k.
$$

Si $k \neq 0$ alors on obtient une hyperbole dont les asymptotes sont les droites d'équation $x'' = y''$ et $x'' = -y''$ ; si $k = 0$ , on obtient une hyperbole dégénérée en ses deux asymptotes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/55d6b0a96b74748a78afe1de1c51ecf452b6697c35110c1f2c8317bc83a315c5.jpg)



Fig. 8 Une hyperbole.


Exemple Étudions la conique C dont l'équation dans le plan $R^{2}$ , muni de son repère orthonormé canonique $(O; i, j)$ , est 

$$
1 6 x ^ {2} + 9 y ^ {2} - 2 4 x y + 3 5 x - 2 0 y = 0.
$$

Avec les notations de la proposition 8.30 on a $ab - c^2 = 16 \times 9 - 12^2 = 0$ , ce qui permet d'affirmer que la conique $\mathcal{C}$ est une parabole. Matriciellement, l'équation de la conique est $^t\mathrm{XAX} + ^t\mathrm{BX} + C = 0$ , où 

$$
\mathrm{A} = \left( \begin{array}{c c} 1 6 & - 1 2 \\ - 1 2 & 9 \end{array} \right), \qquad \mathrm{B} = \binom{3 5}{- 2 0}, \qquad C = 0 \quad \text {et} \quad \mathrm{X} = \binom{x}{y}.
$$

Étape 1 - Au cours de l'exemple de la p. 506, nous avons diagonalisé la matrice A en écrivant A sous a forme $\mathrm{A} = \mathrm{PD}^t\mathrm{P}$ avec 

$$
P = \left( \begin{array}{c c} 3 / 5 & - 4 / 5 \\ 4 / 5 & 3 / 5 \end{array} \right) \quad \text {et} \quad D = \left( \begin{array}{c c} 0 & 0 \\ 0 & 2 5 \end{array} \right).
$$

Étape 2 - La matrice de changement de base P est une matrice de rotation puisqu'elle est de la forme $\mathrm{P} = \begin{pmatrix} \cos(\theta) & -\sin(\theta) \\ \sin(\theta) & \cos(\theta) \end{pmatrix}$ avec $\theta = \arccos(3/5)$ . Autrement dit, dans un repère obtenu par une rotation d'angle $\theta$ par rapport au repère initial, la forme quadratique $(x, y) \mapsto 16x^{2} + 9y^{2} - 24xy$ s'écrira $(x', y') \mapsto 25y'^{2}$ . 

Étape 3 - L'équation de la conique C dans le repère (O; i, j) s'écrit matriciellement 

$$
^ t \mathrm{XPD} ^ {t} \mathrm{PX} + ^ {t} \mathrm{BX} + C = 0.
$$

En posant $X' = {}^t\mathrm{PX}$ on a 

$$
^ t \mathrm{X} ^ {\prime} \mathrm{DX} ^ {\prime} + ^ {t} \mathrm{BPX} ^ {\prime} + C = 0
$$

et en notant $x'$ et $y'$ les composantes de $X'$ , on obtient dans le repère $^{(111)}$ ( $O; i', j')$ l'équation de la conique $C$ : 

$$
2 5 y ^ {\prime 2} + 5 x ^ {\prime} - 4 0 y ^ {\prime} = 0.
$$

Étape 4 - On effectue une translation de l'origine du repère (O; i', j'). Pour cela on regroupe les deux termes contenant y' en faisant apparaître un carré : 

$$
2 5 y ^ {\prime 2} + 5 x ^ {\prime} - 4 0 y ^ {\prime} = 2 5 \left(y ^ {\prime} - \frac {4}{5}\right) ^ {2} - 1 6 + 5 x ^ {\prime}.
$$

En posant $x'' = x' - \frac{16}{5}$ et $y'' = y' - \frac{4}{5}$ , on obtient l'équation réduite dans le nouveau repère $(O';\mathbf{i}',\mathbf{j}')$ déduit par translation du repère $(O;\mathbf{i}',\mathbf{j}')$ : 

$$
5 y ^ {\prime \prime 2} + x ^ {\prime \prime} = 0.
$$

Étape 5 - Pour tracer la parabole dans le repère initial $(O; \mathbf{i}, \mathbf{j})$ , on place successivement les repères $(O; \mathbf{i}', \mathbf{j}')$ et $(O'; \mathbf{i}', \mathbf{j}')$ . On dessine dans $(O'; \mathbf{i}', \mathbf{j}')$ la parabole d'équation réduite $5y''^2 + x'' = 0$ , voir la figure 9. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/7bfe93a04b8a7f78bb45b53fb883feea66982fb4e308003e907a7336ca25af3f.jpg)



Fig. 9 La conique C dans les différents repères.


Exercice 8.9 Dans un repère orthonormé du plan $\mathbb{R}^2$ , On considère la conique $\Gamma$ d'équation $2xy + \sqrt{2} x - 1 = 0$ . 

1 - Préciser la nature de cette conique. 

2 - Trouver un repère orthonormé dans lequel l'équation de $\Gamma$ est réduite. 

3 - Représenter la conique dans le repère initial. 

## 8.5.4 Étude des quadriques

Rappelons que dans $\mathbb{R}^3$ , l'ensemble des points $(x,y,z)$ vérifiant une équation « linéaire » de la forme : 

$$
a x + b y + c z + d = 0 \quad \text { o   u } (a, b, c, d) \in \mathbb {R} ^ {4} \text { a   v   e   c } (a, b, c) \neq (0, 0, 0)
$$

est un plan. On peut là encore se demander ce que représente géométriquement l'ensemble des points $(x, y, z) \in \mathbb{R}^{3}$ qui sont les solutions de l'équation « quadratique » 

$$
a x ^ {2} + b y ^ {2} + c z ^ {2} + 2 d x y + 2 e y z + 2 f z x + \ell x + m y + n z + h = 0.
$$

DÉFINITION 8.24 On appelle quadrique, l'ensemble des points $(x,y,z)\in \mathbb{R}^3$ tels que 

$$
a x ^ {2} + b y ^ {2} + c z ^ {2} + 2 d x y + 2 e y z + 2 f z x + \ell x + m y + n z + h = 0
$$

$$
o \dot {u} (a, b, c, d, e, f, \ell , m, n, h) \in \mathbb {R} ^ {1 0}.
$$

Comme pour les coniques, on peut classifier les quadriques selon la signature de la forme quadratique $q:(x,y,z)\mapsto ax^{2}+by^{2}+cz^{2}+2dxy+2eyz+2fzx$ . Introduisons la matrice de cette forme quadratique 

$$
\mathrm{A} = \left( \begin{array}{c c c} a & d & f \\ d & b & e \\ f & e & c \end{array} \right) \quad \text {et posons} \quad \mathrm{B} = \left( \begin{array}{c} \ell \\ m \\ n \end{array} \right) \quad \text {et} \quad X = \left( \begin{array}{c} x \\ y \\ z \end{array} \right).
$$

L'écrire matricielle d'une quadrique est : 

$$
^ t \mathrm{XAX} + ^ {t} \mathrm{BX} + h = 0.
$$

## 8.5.5 Classification des quadriques

La matrice A étant symétrique réelle, d'après le théorème 8.10, elle est diagonalisable et admet des vecteurs propres formant une base orthonormale de $\mathbb{R}^3$ . Ces vecteurs propres sont appelés « directions propres » de la quadrique. 

Le signature de la forme quadratique q étant déterminée par le signe $^{(112)}$ des valeurs propres de la matrice A, on peut classifier les quadriques selon le signe des valeurs propres $\lambda_{1}$ , $\lambda_{2}$ et $\lambda_{3}$ de A. 

✗ Supposons dans un premier temps que les trois valeurs propres sont non nulles : dans ce cas, comme l'illustre l'exemple suivant, on peut $^{(113)}$ se ramener après transformation orthogonale puis translation à une équation du type 

$$
\lambda_ {1} x ^ {\prime \prime 2} + \lambda_ {2} y ^ {\prime \prime 2} + \lambda_ {3} z ^ {\prime \prime 2} = k.\tag{28}
$$

Exemple Intéressons-nous à la quadrique dont l'équation dans un repère orthonormé $(O; \mathbf{i}, \mathbf{j}, \mathbf{k})$ est 

$$
4 z ^ {2} + 2 x y - 2 x = 0.
$$

Le principe de cette étude est similaire à celui mené pour les coniques. En posant 

$$
X = \left( \begin{array}{c} x \\ y \\ z \end{array} \right), \quad A = \left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 4 \end{array} \right) \quad \text {et} \quad B = \left( \begin{array}{c} - 2 \\ 0 \\ 0 \end{array} \right),
$$

on obtient pour équation matricielle de la quadrique : ${}^{t}XAX + {}^{t}BX = 0$ . Les valeurs propres de la matrice A sont $\lambda_{1} = 1$ , $\lambda_{2} = -1$ et $\lambda_{3} = 4$ . La matrice A est donc diagonalisable et la matrice de passage entre la base canonique et la base des vecteurs propres est la matrice orthogonale 

$$
P = \left( \begin{array}{c c c} 1 / \sqrt {2} & - 1 / \sqrt {2} & 0 \\ 1 / \sqrt {2} & 1 / \sqrt {2} & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

Cette matrice correspond à une matrice de rotation d'angle $\pi/4$ et d'axe ( $O; \mathbf{k}$ ). En effectuant le changement de variable $X = PX'$ , l'équation devient 

$$
x ^ {\prime 2} - y ^ {\prime 2} + 4 z ^ {\prime 2} - \sqrt {2} x ^ {\prime} + \sqrt {2} y ^ {\prime} = 0.
$$

En regroupant les termes contenant les mêmes variables, on obtient : 

$$
\left(x ^ {\prime} - \frac {1}{\sqrt {2}}\right) ^ {2} - \left(y ^ {\prime} - \frac {1}{\sqrt {2}}\right) ^ {2} + 4 z ^ {\prime 2} = 0.
$$

Ainsi, en posant $x'' = x' - \frac{1}{\sqrt{2}}$ , $y'' = y' - \frac{1}{\sqrt{2}}$ et $z'' = z'$ , c'est-à-dire en effectuant une translation, l'équation réduite de la quadrique est : $x''^2 - y''^2 + 4z''^2 = 0$ . 

Dans le cas où les trois valeurs propres de la matrice A sont non nulles, on a l'un des deux genres suivants. 

## Genre ellipsoïde

On dit qu'une quadrique est du genre ellipsoïde lorsque les trois valeurs propres $\lambda_{1}$ , $\lambda_{2}$ et $\lambda_{3}$ sont strictement positives. Dans ce cas, on peut écrire l'équation (28) de la quadrique sous la forme 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} + \frac {y ^ {\prime \prime 2}}{b ^ {2}} + \frac {z ^ {\prime \prime 2}}{c ^ {2}} = k.
$$

Lorsque $k > 0$ on obtient un ellipsoïde (voir la figure 10), lorsque $k = 0$ on obtient un point et lorsque $k < 0$ on obtient l'ensemble vide. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/f0d1417aac41f702eccfa08830a53e5dfb3c39631ee52f8c10e10ef10e920cc6.jpg)



Fig. 10 Un ellipsoïde.


## Genre hyperboloïde

Si $\lambda_{1} > 0$ , $\lambda_{2} > 0$ et $\lambda_{3} < 0$ alors on peut alors écrire l'équation (28) sous la forme 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} + \frac {y ^ {\prime \prime 2}}{b ^ {2}} - \frac {z ^ {\prime \prime 2}}{c ^ {2}} = k.
$$

Lorsque $k > 0$ la quadrique est un hyperboloïde à une nappe (voir la figure 11 à gauche), lorsque $k = 0$ on obtient un cône et lorsque $k < 0$ la quadrique est un hyperboloïde à deux nappes (voir la figure 11 à droite). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/8c46de80d9fb0b57e6bb78ea606bdd74e7936e7cf9f56f23c997b5b204e08176.jpg)



Fig. 11 Un hyperboloïde à une nappe (à gauche) et un hyperboloïde à deux nappes (à droite).


✗ Supposons maintenant qu'une des valeurs propres $\lambda_{1}$ , $\lambda_{2}$ ou $\lambda_{3}$ et une seule soit nulle; pour fixer les choses, on supposera qu'il s'agit de $\lambda_{3}$ . Dans ce cas, l'équation de la quadrique peut s'écrire sous la forme 

$$
\lambda_ {1} x ^ {\prime \prime 2} + \lambda_ {2} y ^ {\prime \prime 2} + \alpha z ^ {\prime \prime} = k.\tag{29}
$$

On distingue les deux genres suivants. 

## Genre paraboloïde

Si $\alpha \neq 0$ alors en posant $Z = z'' - k / \alpha$ , c'est-à-dire en effectuant une translation du repère, on écrit l'équation (29) de la quadrique sous la forme 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} + \varepsilon \frac {y ^ {\prime \prime 2}}{b ^ {2}} + \alpha Z = 0 \quad \mathrm{ou} \varepsilon = + 1 \mathrm{ou} \varepsilon = - 1.
$$

Si $\varepsilon = 1$ alors la quadrique est un paraboloïde elliptique (voir la figure 12 à gauche) et si $\varepsilon = -1$ alors la quadrique est un paraboloïde hyperbolique (voir la figure 12 à droite). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/561a441d0cd9660fe6631c3b6b780c9b5ffc7499ecbb1918395849290412b1ae.jpg)



Fig. 12 Paraboloïdes elliptique (à gauche) et hyperbolique (à droite).


## Genre cylindrique

Si $\alpha = 0$ alors l'équation (29) ne dépend plus de $z''$ et on obtient 

$$
\frac {x ^ {\prime \prime 2}}{a ^ {2}} + \varepsilon \frac {y ^ {\prime \prime 2}}{b ^ {2}} = k \quad \mathrm{ou} \varepsilon = + 1 \mathrm{ou} \varepsilon = - 1.
$$

Lorsque $k=0$ , ou bien $\varepsilon=+1$ et l'ensemble cherché est la droite correspondant à l'axe des $z''$ , ou bien $\varepsilon=-1$ et on obtient deux plans sécants d'équation $bx''=\pm ay''$ . Lorsque $k>0$ , la quadrique est un cylindre elliptique ( $\varepsilon=1$ , voir la figure 13 à gauche) ou un cylindre hyperbolique ( $\varepsilon=-1$ , voir la figure 13 à droite). Enfin, lorsque $k<0$ , soit $\varepsilon=+1$ et on obtient l'ensemble vide, soit $\varepsilon=-1$ et on obtient à nouveau un cylindre hyperbolique (en « échangeant » les rôles de $x''$ et de $y''$ ). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/aeaa64913e3de82caa21e118d8f19a113f006500da7cfec8d72b5e99a79f09fe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/d5f9ec632e89ff375988396e151d814f48b310ecd967ee6f83b01b8b01c8f115.jpg)



Fig. 13 Cylindres elliptique (à gauche) et hyperbolique (à droite).


✗ Supposons enfin que deux valeurs propres parmi $\lambda_{1}$ , $\lambda_{2}$ et $\lambda_{3}$ soient nulles (par exemple $\lambda_{2} = \lambda_{3} = 0$ ). On se trouve dans l'une des deux situations suivantes. Soit on peut enlever les termes constants et l'équation de la quadrique s'écrit : 

$$
x ^ {\prime \prime 2} + k y ^ {\prime \prime} = 0.
$$

On a un cylindre parabolique (voir la figure 14 à gauche), soit on peut ôter les termes linéaire et l'équation de la quadrique peut s'écrire sous la forme 

$$
x ^ {\prime \prime 2} = k
$$

auquel cas selon le signe du réel $k$ on a deux plans parallèles ( $k > 0$ , voir la figure 14 à droite) qui dégénère en un seul plan lorsque $k = 0$ , ou bien l'ensemble vide si $k < 0$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/fcd6d08846f56d55e7453b23751c467a7424138cc47d1ca71323bd33d3e81295.jpg)



Fig. 14 Un cylindre parabolique (à gauche) et deux plans parallèles (à droite).


Remarque Les noms donnés à ces surfaces sont issus de la terminologie des coniques. Par exemple, un cylindre elliptique est une surface dont l'intersection avec certains plans (par exemple le plan d'équation $z'' = 0$ dans la présentation ci-dessus) est une ellipse. De la même façon, le paraboloïde hyperbolique admet pour section avec les axes coordonnées des paraboles ou des hyperboles... 

Exemple On a vu lors de l'exemple de la p. 515 que la quadrique d'équation $4z^{2} + 2xy - 2x = 0$ dans le repère $(O; \mathbf{i}, \mathbf{j}, \mathbf{k})$ avait dans un autre repère $(O; \mathbf{i}^{\prime\prime}, \mathbf{j}^{\prime\prime}, \mathbf{k}^{\prime\prime})$ orthonormé du plan pour équation $x^{\prime\prime2} - y^{\prime\prime2} + 4z^{\prime\prime2} = 0$ . D'après la classification précédente, cette quadrique correspond à un cône. Pour obtenir la forme de ce cône dans le repère $(O; \mathbf{i}^{\prime\prime}, \mathbf{j}^{\prime\prime}, \mathbf{k}^{\prime\prime})$ , on peut identifier quelles sont les courbes obtenues par intersection du cône avec des plans. 

- L'intersection du cône avec le plan $x'' = 0$ , a pour équation $y'' = \pm 2z''$ ce qui correspond à deux droites. 

- L'intersection du cône avec le plan $y'' = 1$ , a pour équation $x''^2 + 4z''^2 = 1$ ce qui est l'équation d'une ellipse. 

Ces informations permettent d'obtenir la représentation graphique de la quadrique de la figure 15. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/9a8d8ce524d683c199b8d55ee943dcbd7edf0ab191d24f9c12474d4da45494ed.jpg)



Fig. 15 La quadrique d'équation $x''2 - y''2 + 4z''2 = 0$ .


Si on veut connaître la position du cône dans le repère initial, il faut faire intervenir les transformations effectuées au cours de la réduction ayant permis de passer du repère initial au repère final. Il s'agit d'une part un rotation d'angle $\pi/4$ et d'axe ( $O; \mathbf{k}$ ) puis une translation de vecteur ( $1/\sqrt{2}, 1/\sqrt{2}, 0$ ). Ils sont représentées sur la figure 16. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/8c77f430a2b3f26a9d7757cb6c5eb770e1f2e3bf87a7dce964b756f568993099.jpg)



Fig. 16 Position des différents repères.


Exercice 8.10 Déterminer la nature la quadrique d'équation 

$$
x ^ {2} + 4 y ^ {2} + 5 z ^ {2} - 4 x y - 2 x + 4 y = 0.
$$

## 8.6 Exercices de synthèse

## Exercice 8.11

Dans cet exercice, $q$ désigne une forme quadratique sur $\mathbb{R}^n$ . Les termes « orthonormé » et « norme » utilisés dans l'énoncé font référence au produit scalaire canonique sur $\mathbb{R}^n$ . 

1 - Montrer que s'il existe une base orthonormée $\{\mathbf{f}_i\}_{i\in\{1,\ldots,n\}}$ de $\mathbb{R}^n$ telle que 

$$
\forall i \in \{1, 2, \dots , n \} q (\mathbf {f} _ {i}) = 0
$$

alors la trace $^{(114)}$ de q est nulle. 

2 - Supposons maintenant que la trace de q est nulle. 

a) Rappeler pourquoi il existe une base orthonormée $\{\mathbf{e}_{i}\}_{i\in\{1,\ldots,n\}}$ de $\mathbb{R}^{n}$ dans laquelle la forme quadratique s'écrit 

$$
q (x _ {1}, x _ {2}, \dots , x _ {n}) = \lambda_ {1} x _ {1} ^ {2} + \lambda_ {2} x _ {2} ^ {2} + \dots + \lambda_ {n} x _ {n} ^ {2}
$$

où les $\lambda_{i}$ sont des réels vérifiant $\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n} = 0$ . 

b) Trouver un vecteur $\mathbf{f}_1$ de $\mathbb{R}^n$ de norme égale à 1 et tel que $q(\mathbf{f}_1) = 0$ . 

c) En déduire par récurrence sur la dimension $n$ qu'il existe une base orthonormée $\{\mathbf{f}_i\}_{i\in \{1,\dots,n\}}$ de $\mathbb{R}^n$ telle que 

$$
\forall i \in \{1, 2, \dots , n \} q (\mathbf {f} _ {i}) = 0.
$$

## Exercice 8.12 Projection sur un convexe fermé

Soit $(E, \langle \cdot, \cdot \rangle)$ un espace préhilbertien complet. On note $\| \cdot \|$ la norme associée au produit scalaire $\langle \cdot, \cdot \rangle$ . Soit $K$ un sous-ensemble convexe $^{(115)}$ fermé non vide de $E$ . L'objectif de cet exercice est de montrer le résultat suivant : 

$$
\forall \mathbf {f} \in E \quad \exists ! \mathbf {u} \in K \quad \| \mathbf {f} - \mathbf {u} \| = \inf _ {\mathbf {w} \in K} \| \mathbf {f} - \mathbf {w} \|.\tag{30}
$$

1 - Dans le cas où $E = \mathbb{R}^2$ est muni du produit scalaire canonique, illustrer à l'aide d'un dessin la propriété (30). On pourra prendre, par exemple, pour $K$ une boule fermée du plan et pour $\mathbf{f}$ un point extérieur à cette boule. 

2 - Montrer que 

$$
\forall (\mathbf {x}, \mathbf {y}) \in E ^ {2} \| \mathbf {x} + \mathbf {y} \| ^ {2} + \| \mathbf {x} - \mathbf {y} \| ^ {2} = 2 \left(\| \mathbf {x} \| ^ {2} + \| \mathbf {y} \| ^ {2}\right).\tag{31}
$$

3 - La propriété (31) a pour nom identité du parallélogramme. En considérant le cas où $E = \mathbb{R}^2$ est muni du produit scalaire canonique, justifier cette terminologie. 

4 - On désigne par f un élément quelconque de E et on considère une suite $(\mathbf{w}_{n})_{n}$ telle que ${}^{(116)}$ 

$$
\forall n \in \mathbb {N} \quad \mathbf {w} _ {n} \in K \qquad \text { et } \qquad \lim _ {n \to + \infty} \| \mathbf {f} - \mathbf {w} _ {n} \| = \inf _ {\mathbf {w} \in K} \| \mathbf {f} - \mathbf {w} \|.
$$

a) En utilisant l'identité du parallélogramme, montrer que pour tout $(p,q)\in\mathbb{N}^{2}$ on a 

$$
2 \left(\left\| \mathbf {f} - \frac {1}{2} (\mathbf {w} _ {p} + \mathbf {w} _ {q}) \right\| ^ {2} + \left\| \frac {1}{2} (\mathbf {w} _ {p} - \mathbf {w} _ {q}) \right\| ^ {2}\right) = \| \mathbf {f} - \mathbf {w} _ {p} \| ^ {2} + \| \mathbf {f} - \mathbf {w} _ {q} \| ^ {2}.
$$

b) En déduire que la suite $(\mathbf{w}_n)_n$ est une suite de Cauchy. 

c) En déduire qu'il existe $\mathbf{u} \in K$ tel que 

$$
\| \mathbf {f} - \mathbf {u} \| = \inf _ {\mathbf {w} \in K} \| \mathbf {f} - \mathbf {w} \|.\tag{32}
$$

5 - Soient $\mathbf{f}$ un élément de $E$ et $\mathbf{u}$ un élément de $K$ vérifiant la relation (32). Pour $\mathbf{w} \in K$ et $t \in [0,1]$ , on note $\mathbf{v} = (1 - t)\mathbf{u} + tw$ . 

a) Montrer que $\| \mathbf{f} - \mathbf{v}\|^2 = \| \mathbf{f} - \mathbf{u}\|^2 - 2t\langle \mathbf{f} - \mathbf{u}, \mathbf{w} - \mathbf{u} \rangle + t^2\| \mathbf{w} - \mathbf{u}\|^2$ . 

b) En déduire que $\| \mathbf{f} - \mathbf{u}\|^2 \leqslant \| \mathbf{f} - \mathbf{u}\|^2 - 2t\langle \mathbf{f} - \mathbf{u}, \mathbf{w} - \mathbf{u} \rangle + t^2 \| \mathbf{w} - \mathbf{u}\|^2$ . 

c) En déduire que u vérifie 

$$
\forall \mathbf {w} \in K \quad \langle \mathbf {f} - \mathbf {u}, \mathbf {w} - \mathbf {u} \rangle \leqslant 0.\tag{33}
$$

6 - Soient f un élément de E et u un élément de K vérifiant l'assertion (33). 

a) Montrer que pour tout $\mathbf{w} \in K$ , on a $\| \mathbf{f} - \mathbf{w} \|^2 \geqslant \| \mathbf{f} - \mathbf{u} \|^2$ . 

b) En déduire que u vérifie (32). 

7 - a) Montrer qu'il existe un seul $\mathbf{u} \in K$ vérifiant (33). 

b) En déduire le résultat annoncé par l'assertion (30). 

## 8.7 Solutions des exercices

## SOLUTION DE L'EXERCICE 8.1

L'espace $\mathcal{M}_{2}(\mathbb{R})$ est un $\mathbb{R}$ -espace vectoriel de dimension 4. La base canonique est constituée des quatre matrices suivantes : 

$$
\mathrm{E} ^ {1 1} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} ^ {1 2} = \left( \begin{array}{c c} 0 & 1 \\ 0 & 0 \end{array} \right), \quad \mathrm{E} ^ {2 1} = \left( \begin{array}{c c} 0 & 0 \\ 1 & 0 \end{array} \right) \quad \text {et} \quad \mathrm{E} ^ {2 2} = \left( \begin{array}{c c} 0 & 0 \\ 0 & 1 \end{array} \right).
$$

Notons $E_{1}$ , $E_{2}$ , $E_{3}$ et $E_{4}$ ces quatre matrices (dans l'ordre où elles sont décrites ci-dessus). En calculant les valeurs de chaque $\varphi(\mathbf{E}_{i},\mathbf{E}_{j})$ , on obtient les coefficients de la matrice recherchée : 

$$
\operatorname{Mat} _ {\mathcal {B} _ {\mathrm{can}}} (\varphi) = \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{array} \right).
$$

## SOLUTION DE L'EXERCICE 8.2

On utilise la méthode de Gauss en écrivant successivement 

$$
\begin{array}{c} q _ {a} (x _ {1}, x _ {2}, x _ {3}) = x _ {1} ^ {2} + x _ {1} (2 x _ {2}) + \big ((1 + a) x _ {2} ^ {2} + (1 + a + a ^ {2}) x _ {3} ^ {2} - 2 a x _ {2} x _ {3} \big) \\ = (x _ {1} + x _ {2}) ^ {2} + \big (\underbrace {a x _ {2} ^ {2} + (1 + a + a ^ {2}) x _ {3} ^ {2} - 2 a x _ {2} x _ {3}} _ {= \widetilde {q} _ {a} (x _ {2}, x _ {3})} \big) \end{array}
$$

puis pour la forme quadratique $\widetilde{q}_{a}$ : 

$$
\widetilde {q} _ {a} (x _ {2}, x _ {3}) = a x _ {2} ^ {2} + x _ {2} (- 2 a x _ {3}) + (1 + a + a ^ {2}) x _ {3} ^ {2} = a (x _ {2} - x _ {3}) ^ {2} + (1 + a ^ {2}) x _ {3} ^ {2}.
$$

On obtient finalement la décomposition suivante : 

$$
q _ {a} (x _ {1}, x _ {2}, x _ {3}) = (x _ {1} + x _ {2}) ^ {2} + a (x _ {2} - x _ {3}) ^ {2} + (1 + a ^ {2}) x _ {3} ^ {2}.
$$

## SOLUTION DE L'EXERCICE 8.3

Puisque la forme quadratique $q_{a}$ se décompose sous la forme 

$$
q _ {a} (\mathbf {x}) = (x _ {1} + x _ {2}) ^ {2} + a (x _ {2} - x _ {3}) ^ {2} + (1 + a ^ {2}) x _ {3} ^ {2},
$$

le théorème 8.4 nous donne directement la signature et le rang de cette forme quadratique : 

- Si $a < 0$ alors $\varepsilon(q_a) = (2,1)$ et $\operatorname{rg}(q_a) = 3$ , 

$$
- \text {   Si   } a = 0 \text {   alors   } \varepsilon (q _ {a}) = (2, 0) \text {   et   } \operatorname{rg} (q _ {a}) = 2,
$$

$$
- \operatorname{Si} a > 0 \text {   alors   } \varepsilon (q _ {a}) = (3, 0) \text {   et   } \operatorname{rg} (q _ {a}) = 3.
$$

## SOLUTION DE L'EXERCICE 8.4

1 - L'application $\varphi$ est symétrique car pour tout couple $(\mathbf{A},\mathbf{B})\in\mathcal{M}_{n}(\mathbb{R})^{2}$ on a $\mathrm{Tr}(\mathrm{AB})=\mathrm{Tr}(\mathrm{AB})$ . Pour montrer qu'il s'agit d'une application bilinéaire il suffit donc de montrer qu'elle est linéaire par rapport à la première variable. Pour tout $(\mathbf{A},\mathbf{B},\mathbf{C})\in\mathcal{M}_{n}(\mathbb{R})^{3}$ et pour tout $(\lambda,\mu)\in\mathbb{R}^{2}$ , il résulte des propriétés de l'application trace que $^{(117)}$ : 

$$
\begin{array}{c} \varphi (\lambda \mathrm{A} + \mu \mathrm{B}, \mathrm{C}) = \operatorname{Tr} (\lambda \mathrm{AC} + \mu \mathrm{AC}) = \lambda \operatorname{Tr} (\mathrm{AC}) + \mu \operatorname{Tr} (\mathrm{AC}) \\ = \lambda \varphi (\mathrm{A}, \mathrm{C}) + \mu \varphi (\mathrm{B}, \mathrm{C}). \end{array}
$$

L'application $\varphi$ est donc bien une forme bilinéaire symétrique sur $\mathcal{M}_{n}(\mathbb{R})$ et par conséquent sur $S_{n}(\mathbb{R})$ . Par ailleurs, si $\mathrm{A} = (a_{i,j})$ est une matrice symétrique, on a 

$$
\varphi (\mathrm{A}, \mathrm{A}) = \operatorname{Tr} \left(\mathrm{A} ^ {2}\right) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} a _ {i, j} a _ {j, i} = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} a _ {i, j} ^ {2}.
$$

Ainsi, l'application $\varphi$ est positive et est définie car une somme de nombres réels élevés au carré est nulle si et seulement si tous les termes de la somme sont nuls. On en conclut que $\varphi$ est un produit scalaire sur $S_{n}(\mathbb{R})$ . 

2 - L'application $\varphi$ n'est pas un produit scalaire sur $\mathcal{M}_{n}(\mathbb{R})$ car la forme quadratique de $\varphi$ n'est pas une forme quadratique définie : la matrice $A_{0}$ contenant que zéro excepté en position $(1,n)$ vérifie $A_{0}^{2}=0$ donc $\varphi(A_{0},A_{0})=0$ alors qu'elle n'est pas nulle. 

## SOLUTION DE L'EXERCICE 8.5

Si on utilise le produit scalaire canonique sur $\mathbb{R}^{n}$ , l'inégalité de Cauchy-Schwarz s'écrit 

$$
\forall \bigl ((a _ {1}, \dots , a _ {n}), (b _ {1}, \dots , b _ {n}) \bigr) \in (\mathbb {R} ^ {n}) ^ {2} \quad \left(\sum_ {i = 1} ^ {n} a _ {i} b _ {i}\right) ^ {2} \leqslant \left(\sum_ {i = 1} ^ {n} a _ {i} ^ {2}\right) \left(\sum_ {i = 1} ^ {n} b _ {i} ^ {2}\right).
$$

Pour $(x_{1},\ldots ,x_{n})\in (\mathbb{R}^{* + })^{n}$ , on choisit $a_{i} = \sqrt{x_{i}}$ et $b_{i} = 1 / \sqrt{a_{i}}$ de sorte que l'inégalité ci-dessus devient 

$$
\left(\sum_ {i = 1} ^ {n} 1\right) ^ {2} \leqslant \left(\sum_ {i = 1} ^ {n} x _ {i}\right) \left(\sum_ {i = 1} ^ {n} \frac {1}{x _ {i}}\right)
$$

ce qui correspond au résultat demandé. 

D'après la remarque de la p. 481, il y a égalité si et seulement si $(a_{1},\ldots ,a_{n})$ et $(b_{1},\ldots ,b_{n})$ sont colinéaires, c'est-à-dire lorsqu'il existe $\lambda \in \mathbb{R}$ tel que 

$$
\forall i \in \{1, \dots , n \} \quad b _ {i} = \lambda a _ {i}.
$$

Autrement dit, il y a égalité si et seulement si il existe $\lambda\in\mathbb{R}$ tel que 

$$
\forall i \in \{1, \dots , n \} \quad x _ {i} = \lambda .
$$

donc lorsque tous les $x_{i}$ sont égaux. 

SOLUTION DE L'EXERCICE 8.6 

1 - Par définition de la norme ||·||, on a 

$$
\| \sin \| = \sqrt {\int_ {0} ^ {\pi} \sin (t) ^ {2} \mathrm{d} t} = \sqrt {\frac {\pi}{2}} \quad \text {et} \quad \| \cos \| = \sqrt {\int_ {0} ^ {\pi} \cos (t) ^ {2} \mathrm{d} t} = \sqrt {\frac {\pi}{2}}.
$$

De même, on a $\| \mathrm{id}\| = \sqrt{\int_0^\pi t^2\mathrm{d}t} = \sqrt{\frac{\pi^3}{3}}.$ 

2 - Supposons qu'il existe trois réels $a, b$ et $c$ tels que $a \sin + b \cos + c \text{ id} = 0$ . On a donc, pour tout $t \in [0; \pi]$ , 

$$
a \sin (t) + b \cos (t) + c t = 0.
$$

En choisissant $t = 0$ , ceci implique que $b = 0$ . En choisissant ensuite $t = \pi$ on obtient $c\pi = 0$ , c'est-à-dire $c = 0$ et en choisissant finalement $t = \pi/2$ on a $a = 0$ . Ceci montre que la famille $\{\sin, \cos, \mathrm{id}\}$ est une famille libre. 

3 - Pour déterminer la matrice de l'application bilinéaire $\langle\cdot,\cdot\rangle$ dans cette base ( $\sin$ , $\cos$ , $\mathrm{id}$ ) de $F$ , on évalue les réels $\langle f,g\rangle$ où $f$ et $g$ sont des éléments de la famille $\{\sin$ , $\cos$ , $\mathrm{id}\}$ . Remarquons que l'on a déjà calculé les termes $\langle f,f\rangle$ pour les trois valeurs $f\in\{\sin$ , $\cos$ , $\mathrm{id}\}$ à la question 1. On a 

$$
\langle \sin , \cos \rangle = \int_ {0} ^ {\pi} \sin (t) \cos (t) d t = \int_ {0} ^ {\pi} \frac {1}{2} \sin (2 t) d t = 0,
$$

et en effectuant une intégration par partie dans les deux intégrales suivantes, on a 

$$
\langle \sin , \mathrm{id} \rangle = \int_ {0} ^ {\pi} t \sin (t) \mathrm{d} t = \pi \quad \text {et} \quad \langle \cos , \mathrm{id} \rangle = \int_ {0} ^ {\pi} t \cos (t) \mathrm{d} t = - 2.
$$

La matrice A de l'application bilinéaire $\langle \cdot, \cdot \rangle$ dans la base (sin, cos, id) vaut donc 

$$
\mathbf {A} = \left( \begin{array}{c c c} \pi / 2 & 0 & \pi \\ 0 & \pi / 2 & - 2 \\ \pi & - 2 & \pi^ {3} / 3 \end{array} \right).
$$

4 - Comme à la question 2, on montre aisément que les deux applications sin et cos ne sont pas liées, elles engendrent donc un sous-espace vectoriel de dimension 2. 

5 - On utilise le procédé d'orthogonalisation de Schmidt à partir de la base (sin, cos, id) de $F$ dont les deux premiers vecteurs forment une base de $G$ : on pose 

$$
\varepsilon_ {1} = \sin , \quad \varepsilon_ {2} = \cos - \frac {\langle \varepsilon_ {1} , \cos \rangle}{\langle \varepsilon_ {1} , \varepsilon_ {1} \rangle} \varepsilon_ {1} \quad \text { et } \quad \varepsilon_ {3} = \mathrm{id} - \frac {\langle \varepsilon_ {1} , \mathrm{id} \rangle}{\langle \varepsilon_ {1} , \varepsilon_ {1} \rangle} \varepsilon_ {1} - \frac {\langle \varepsilon_ {2} , \mathrm{id} \rangle}{\langle \varepsilon_ {2} , \varepsilon_ {2} \rangle} \varepsilon_ {2}.
$$

En utilisant les calculs précédents (en particuliers les calculs effectués pour obtenir la matrice A), on obtient 

$$
\varepsilon_ {1} = \sin , \quad \varepsilon_ {2} = \cos \quad \text { et } \quad \varepsilon_ {3} = \mathrm{id} - 2 \sin + \frac {4}{\pi} \cos .
$$

Selon l'orthogonalisation de Schmidt, la famille $\{\varepsilon_{1},\varepsilon_{2}\}$ est orthogonale et engendre $G$ , et la famille $\{\varepsilon_{1},\varepsilon_{2},\varepsilon_{3}\}$ est orthogonale et engendre $F$ . Pour obtenir des familles orthonormales, il suffit de diviser chacun de ces vecteurs de la base $\{\varepsilon_{1},\varepsilon_{2}\}$ par leur norme : on pose 

$$
\mathbf {f} _ {1} = \frac {\varepsilon_ {1}}{\| \varepsilon_ {1} \|}, \quad \mathbf {f} _ {2} = \frac {\varepsilon_ {2}}{\| \varepsilon_ {2} \|}, \quad \mathbf {f} _ {3} = \frac {\varepsilon_ {3}}{\| \varepsilon_ {3} \|}.
$$

On obtient ainsi la base orthonormale suivante: $f_{1} = \sqrt{2/\pi} \sin, f_{2} = \sqrt{2/\pi} \cos et$ 

$$
\mathbf {f} _ {3} = \frac {1}{\sqrt {\pi^ {3} / 3 - 2 \pi - 8 / \pi}} \left(\mathrm{id} - 2 \sin + \frac {4}{\pi} \cos\right).
$$

## SOLUTION DE L'EXERCICE 8.7

On calcul ce déterminant en utilisant les méthodes vues dans le Cours de première année, chap. 11. En remplaçant la dernière colonne de ce déterminant par la somme des deux dernières, on a 

$$
\det (\mathrm{M} - X \mathrm{I} _ {3}) = \left| \begin{array}{c c c} 7 - X & 2 & 0 \\ 2 & 4 - X & 3 - X \\ - 2 & - 1 & 3 - X \end{array} \right| = (3 - X) \left| \begin{array}{c c c} 7 - X & 2 & 0 \\ 2 & 4 - X & 1 \\ - 2 & - 1 & 1 \end{array} \right|.
$$

Ensuite, en remplaçant la dernière ligne par la différence des deux dernières, on a 

$$
\det (\mathrm{M} - X \mathrm{I} _ {3}) = (3 - X) \left| \begin{array}{c c c} 7 - X & 2 & 0 \\ 2 & 4 - X & 1 \\ 4 & 5 - X & 0 \end{array} \right|.
$$

Enfin, on développe ce déterminant suivant la dernière colonne. On obtient 

$$
\begin{array}{r l} & {\det (M - X I _ {3}) = - (3 - X) \left| \begin{array}{c c} 7 - X & 2 \\ 4 & 5 - X \end{array} \right| = - (3 - X) (2 7 - 1 2 X + X ^ {2})} \\ & {\qquad = - (3 - X) ^ {2} (9 - X).} \end{array}
$$

Les racines de ce polynôme sont 9 et 3 (cette dernière étant double). Par conséquent, les valeurs propres de M sont 9 et 3. 

2 - Soit $\mathbf{x} = {}^{t}(x, y, z)$ un vecteur propre de la matrice M associé à la valeur propre 3. On a 

$$
\mathrm{M} \mathbf {x} = 3 \mathbf {x} \quad \Longleftrightarrow \quad \left\{ \begin{array}{c} 7 x + 2 y - 2 z = 3 x \\ 2 x + 4 y - z = 3 y \\ - 2 x - y + 4 z = 3 z \end{array} \right. \quad \Longleftrightarrow \quad \left\{ \begin{array}{c} 4 x + 2 y - 2 z = 0 \\ 2 x + y - z = 0. \\ - 2 x - y + z = 0 \end{array} \right.
$$

Ces trois dernières égalités étant équivalentes, on en déduit que Mx = 3x si et seulement si $2x + y - z = 0$ . 

De même, considérons $\mathbf{x} = {}^{t}(x, y, z)$ un vecteur propre de la matrice M associé à la valeur propre 9. On a 

$$
\mathrm{M} \mathbf {x} = 9 \mathbf {x} \quad \Longleftrightarrow \quad \left\{ \begin{array}{c} - 2 x + 2 y - 2 z = 0 \\ 2 x - 5 y - z = 0. \\ - 2 x - y - 5 z = 0 \end{array} \right.
$$

En ajoutant les deux dernières égalités, on obtient $y = -z$ . En utilisant cette relation, on déduit que 

$$
\mathrm{M} \mathbf {x} = 9 \mathbf {x} \quad \Longleftrightarrow \quad (x = 2 y \quad \text { et } \quad y + z = 0).
$$

Finalement, le sous-espace propre associé à la valeur propre 9 est la droite $D$ d'équations $x = 2y$ et $y + z = 0$ . Le sous-espace propre associé à la valeur propre 3 est le plan $P$ d'équation $2x + y - z = 0$ . Afin de prouver que ces deux sous-espaces sont orthogonaux, considérons $\mathbf{a} = (x_D, y_D, z_D) \in D$ et $\mathbf{b} = (x_P, y_P, z_P) \in P$ . Le produit scalaire canonique de ces deux vecteurs de $\mathbb{R}^3$ vaut 

$$
\mathbf {a} \cdot \mathbf {b} = x _ {D} x _ {P} + y _ {D} y _ {P} + z _ {D} z _ {P}.\tag{34}
$$

Puisque $(x_{D},y_{D},z_{D})\in D$ on a $x_{D} = 2y_{D}$ et $z_{D} = -y_{D}$ la relation (34) s'écrit 

$$
\mathbf {a} \cdot \mathbf {b} = 2 y _ {D} x _ {P} + y _ {D} y _ {P} - y _ {D} z _ {P} = y _ {D} (2 x _ {P} + y _ {P} - z _ {P}).
$$

Puisque $(x_{P},y_{P},z_{P})\in P$ on a aussi $2x_{P} + y_{P} - z_{P} = 0$ . Le produit scalaire $\mathbf{a}\cdot \mathbf{b}$ est donc nul, ce qui montre que la droite $D$ et le plan $P$ sont orthogonaux. 

3 - Puisque la droite $D$ est un espace vectoriel de dimension 1, tout élément non nul de $D$ est une base orthogonale de $D$ . Ainsi, le vecteur $\mathbf{e}_1 = {}^t (2,1,-1)$ , qui est dans $D$ , est une base orthogonale de $D$ . Sa norme valant $\| \mathbf{e}_1 \| = \sqrt{6}$ , la famille $\left\{{}^t (\frac{2}{\sqrt{6}}, \frac{1}{\sqrt{6}}, \frac{-1}{\sqrt{6}})\right\}$ est une base orthogonale de $D$ . 

Afin de déterminer une base orthonormale du plan P nous allons utiliser la méthode d'orthogonalisation de Schmidt. Une base du plan est donnée par $\mathbf{f}_{2}={}^{t}(0,1,1)$ et $\mathbf{f}_{3}={}^{t}(1,0,2)$ . La méthode de Schmidt $^{(118)}$ permet, à partir de cette base, d'obtenir une base $\{e_{2},e_{3}\}$ qui est orthogonale : 

$$
\mathbf {e} _ {2} = \mathbf {f} _ {2} \quad \mathrm{et} \quad \mathbf {e} _ {3} = \mathbf {f} _ {3} - \frac {\mathbf {f} _ {2} \cdot \mathbf {f} _ {3}}{\| \mathbf {f} _ {2} \| ^ {2}} \mathbf {f} _ {2} = \mathbf {f} _ {3} - \mathbf {f} _ {2}.
$$

On a $\mathbf{e}_2 = {}^t (0,1,1)$ et $\mathbf{e}_3 = {}^t (-1,1, - 1)$ . Pour obtenir une base orthonormale du plan $P$ , on divise chacun de ces deux vecteurs par leur norme respective. La famille $\{^t (0,\frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}}),{}^t (\frac{-1}{\sqrt{3}},\frac{1}{\sqrt{3}},\frac{-1}{\sqrt{3}})\}$ est une base orthogonale de $D$ . 

Cette étude permet de conclure que la matrice M est semblable à une matrice diagonale M' et que la matrice de passage P est orthogonale : 

$$
M ^ {\prime} = \left( \begin{array}{c c c} 9 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{array} \right) \quad \text {et} \quad P = \left( \begin{array}{c c c} \frac {2}{\sqrt {6}} & 0 & \frac {- 1}{\sqrt {3}} \\ \frac {1}{\sqrt {6}} & \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {3}} \\ \frac {- 1}{\sqrt {6}} & \frac {1}{\sqrt {2}} & \frac {- 1}{\sqrt {3}} \end{array} \right).
$$

1 - En utilisant la proposition 8.30 p. 510, on en déduit immédiatement que la quadrique est une hyperbole. 

2 - La matrice de la forme quadratique $(x, y) \in \mathbb{R}^2 \mapsto 2xy$ est 

$$
\mathrm{A} = \left( \begin{array}{c c} 0 & 1 \\ 1 & 0 \end{array} \right).
$$

Cette matrice possède pour valeurs propres 1 et -1, dont des vecteurs propres sont $^{t}(1,1)$ et $^{t}(1,-1)$ . En divisant ces deux vecteurs par leur propre norme, on en déduit que la matrice A s'écrit A = PDP $^{-1}$ où 

$$
D = \left( \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right) \quad \text {et} \quad P = \left( \begin{array}{c c} 1 / \sqrt {2} & 1 / \sqrt {2} \\ 1 / \sqrt {2} & - 1 / \sqrt {2} \end{array} \right).
$$

Remarquons que la matrice orthogonale P correspond à la matrice de la symétrie par rapport à la droite vectorielle dirigée par le vecteur $\mathbf{eps} = {}^{t}(1, \sqrt{2} - 1)$ (voir l'exemple de la p. 499). 

Notons $\mathbf{i}' = \binom{1/\sqrt{2}}{1/\sqrt{2}}$ et $\mathbf{j}' = \binom{1/\sqrt{2}}{-1/\sqrt{2}}$ les deux vecteurs qui forment une base orthonormale du plan et dans laquelle la matrice de la forme quadratique $(x,y) \in \mathbb{R}^2 \mapsto 2xy$ est diagonale. Afin d'écrire l'équation de la conique dans le repère $(O; \mathbf{i}', \mathbf{j}')$ , remarquons que l'équation de la conique s'écrit matriciellement $^t\mathrm{XPD}^t\mathrm{PX} + {}^t\mathrm{BX} = 1$ où $^t\mathrm{B} = (2\sqrt{2},0)$ . En posant $X' = {}^t\mathrm{PX}$ on a 

$$
{ } ^ { t } \mathrm{X} ^ { \prime } \mathrm{DX} ^ { \prime } + { } ^ { t } \mathrm{BPX} ^ { \prime } = 1 ,
$$

et en notant $x'$ et $y'$ les composantes de $X'$ on obtient dans le repère $(O; \mathbf{i}', \mathbf{j}')$ l'équation de la conique $C$ suivante : $x'^2 - y'^2 + 2x' + 2y' = 1$ . En regroupant les termes comportant $x'$ et ceux comportant $y'$ , on obtient pour équation de la conique, l'équation $(x' + 1)^2 - (y' - 1)^2 = 1$ . Autrement dit, en effectuant le changement de variables $x'' = x' + 1$ et $y'' = y' - 1$ , ce qui correspond à effectuer une translation du repère $(O; \mathbf{i}', \mathbf{j}')$ , l'équation de la conique s'écrit $x''^2 - y''^2 = 1$ . 

3 - On trace successivement, le repère d'origine $(O; \mathbf{i}, \mathbf{j})$ , le repère $(O; \mathbf{i}', \mathbf{j}')$ puis le repère $(O'; \mathbf{i}', \mathbf{j}')$ obtenu par la translation. Dans ce dernier repère, on trace l'hyperbole d'équation $x''^2 - y''^2 = 1$ dont les asymptotes sont les deux droites $x'' = y''$ et $x'' = -y''$ . On obtient la représentation graphique suivante pour l'hyperbole $\Gamma$ : 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/af173fe9d72697dd1215d778d42d7c89e4c03b34c6ee04c6ae4bbec2dbecbe95.jpg)


Pour connaître le type de la quadrique, on peut déterminer le signe des valeurs propres de cette matrice. Ces valeurs propres sont les racines du polynôme caractéristique de la matrice A. On a 

$$
\det (\mathbf {A} - \lambda \mathrm{Id}) = \left| \begin{array}{c c c} 1 - \lambda & - 2 & 0 \\ - 2 & 4 - \lambda & 0 \\ 0 & 0 & 5 - \lambda \end{array} \right| = - \lambda (5 - \lambda) ^ {2}
$$

et par conséquent, les valeurs propres de A sont 0 et 5. La quadrique est donc soit du type paraboloïde, soit du type cylindrique. Pour préciser le type de la quadrique, une première méthode consiste à calculer les vecteurs propres associés aux valeurs propres 0 et 5, en déduire une base dans laquelle la forme quadratique $q$ est diagonale et ensuite écrire les termes linéaire $-2x + 4y$ dans cette base. 

On peut aussi directement obtenir le type de la quadrique en utilisant la décomposition de Gauss de la forme quadratique $q$ : on écrit, pour tout $(x,y,z)\in\mathbb{R}^{3}$ : 

$$
x ^ {2} + 4 y ^ {2} + 5 z ^ {2} - 4 x y = (x - 2 y) ^ {2} + 5 z ^ {2},
$$

et en posant $X = x - 2y$ on a 

$$
x ^ {2} + 4 y ^ {2} + 5 z ^ {2} - 4 x y - 2 x + 4 y = 0 \quad \Longleftrightarrow \quad (X - 1) ^ {2} + 5 Z ^ {2} = 1.
$$

La quadrique est par conséquent un cylindre elliptique. 

## SOLUTION DE L'EXERCICE 8.11

1 - Soit $\varphi$ la forme polaire associée à la forme quadratique $q$ . La matrice de la forme bilinéaire $\varphi$ dans une base $\{\mathbf{f}_i\}_{i\in \{1,\dots,n\}}$ vaut 

$$
\operatorname{Mat} (\varphi , \{\mathbf {f} _ {i} \}) = \left( \begin{array}{c c c c} \varphi (\mathbf {f} _ {1}, \mathbf {f} _ {1}) & \varphi (\mathbf {f} _ {1}, \mathbf {f} _ {2}) & & \varphi (\mathbf {f} _ {1}, \mathbf {f} _ {n}) \\ \varphi (\mathbf {f} _ {2}, \mathbf {f} _ {1}) & \varphi (\mathbf {f} _ {2}, \mathbf {f} _ {2}) & & \varphi (\mathbf {f} _ {2}, \mathbf {f} _ {n}) \\ \vdots & \vdots & & \vdots \\ \varphi (\mathbf {f} _ {n}, \mathbf {f} _ {1}) & \varphi (\mathbf {f} _ {n}, \mathbf {f} _ {2}) & & \varphi (\mathbf {f} _ {n}, \mathbf {f} _ {n}) \end{array} \right).
$$

En particulier, ses coefficients diagonaux valent $\varphi(\mathbf{f}_{i},\mathbf{f}_{i})=q(\mathbf{f}_{i})$ de sorte que la trace de $\mathrm{Mat}(\varphi,\{\mathbf{f}_{i}\})$ , c'est-à-dire la trace de la forme quadratique q vaut $q(\mathbf{f}_{1})+q(\mathbf{f}_{2})+\cdots+q(\mathbf{f}_{n})$ . Par conséquent, si tous les réels $q(\mathbf{f}_{i})$ sont nuls alors la trace de q est nulle. 

2 - a) On utilise le théorème 8.10 de la page 505. Celui-ci indique qu'il existe une base orthonormale pour le produit scalaire canonique de $\mathbb{R}^{n}$ et dans laquelle la matrice de la forme quadratique $q$ est diagonale. Si on désigne par $\{\mathbf{e}_{i}\}_{i\in\{1,\ldots,n\}}$ la base obtenue et par $\lambda_{i}$ ( $i\in\{1,\ldots,n\}$ ) les coefficients diagonaux de la matrice de $q$ dans cette base alors on a, pour tout $(x_{1},\ldots,x_{n})\in\mathbb{R}^{n}$ 

$$
q (x _ {1}, x _ {2}, \dots , x _ {n}) = \lambda_ {1} x _ {1} ^ {2} + \lambda_ {2} x _ {2} ^ {2} + \dots + \lambda_ {n} x _ {n} ^ {2}.
$$

Puisque, par hypothèse, la trace de la forme quadratique $q$ est nulle, la trace de la matrice représentant $q$ dans la base $\{\mathbf{e}_{i}\}_{i\in\{1,\ldots,n\}}$ est nulle. Or cette matrice étant la matrice diagonale composée des réels $\lambda_{i}$ , on a $\lambda_{1}+\lambda_{2}+\cdots+\lambda_{n}=0$ . 

b) En remarquant que $q(1,1,\ldots,1)=\lambda_{1}+\lambda_{2}+\cdots+\lambda_{n}=0$ , il suffit de normer le vecteur $(1,1,\ldots,1)$ , c'est-à-dire de le diviser par sa norme, pour obtenir un vecteur $f_{1}$ de $R^{n}$ de norme égale à 1 et tel que $q(\mathbf{f}_{1})=0$ . On peut donc choisir $\mathbf{f}_{1}=\frac{1}{\sqrt{n}}(1,1,\ldots,1)$ . 

c) Intéressons-nous au cas de la dimension 1. Dans $\mathbb{R}$ , une forme quadratique est représentée par sa matrice qui est une matrice à un seul élément. Si la trace d'une telle matrice est nulle, c'est que la matrice et par conséquent la forme quadratique est nulle. La seule forme quadratique de trace nulle sur $\mathbb{R}$ est la forme quadratique nulle. Il existe donc un vecteur $f_{1} \in \mathbb{R}$ non nul tel que $q(f_{1}) = 0$ . 

Supposons que la propriété à démontrer soit satisfaite pour un entier $n-1 \in \mathbb{N}^*$ , c'est-à-dire que pour toute forme quadratique $\widetilde{q}$ sur $\mathbb{R}^{n-1}$ dont la trace est nulle il existe une base orthonormale $\{\mathbf{f}_i\}_{i \in \{1, \ldots, n-1\}}$ de $\mathbb{R}^{n-1}$ telle que pour tout $i \in \{1, \ldots, n-1\}$ on ait $\widetilde{q}(\mathbf{f}_i) = 0$ . Montrons que cette propriété est vraie pour l'entier $n$ . Considérons une forme quadratique $q$ sur $\mathbb{R}^n$ dont la trace est nulle. D'après la question précédente, il existe un vecteur $\mathbf{f}_1$ de $\mathbb{R}^n$ de norme égale à 1 et tel que $q(\mathbf{f}_1) = 0$ . Notons $E$ l'orthogonal du vecteur $\mathbf{f}_1$ pour le produit scalaire canonique. Ce sous-espace vectoriel est de dimension $n-1$ et ne contient pas $\mathbf{f}_1$ . En appliquant l'hypothèse de récurrence à la forme quadratique $q$ restreinte à $E$ qui est aussi de trace nulle, on en déduit qu'il existe une base orthonormée $\{\mathbf{f}_i\}_{i \in \{2, \ldots, n\}}$ de $E$ telle que pour tout $i \in \{1, 2, \ldots, n\}$ on ait $q(\mathbf{f}_i) = 0$ . La base $\{\mathbf{f}_i\}_{i \in \{1, \ldots, n\}}$ est une base orthonormée de $\mathbb{R}^n$ qui satisfait ainsi 

$$
\forall i \in \{1, 2, \dots , n \} q (\mathbf {f} _ {i}) = 0.
$$

## SOLUTION DE L'EXERCICE 8.12

1 - La $^{(119)}$ figure 17 représente une boule dans $R^{2}$ , un point u à l'extérieur de la boule, sa projection f et un point w à l'intérieur de la boule « indiquant » que la distance entre u et f est plus petite que celle entre u et w. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/0cf35d0067e020eae13aae890783726759d3bee19d0f4fc94bd4515d97eb06f2.jpg)



Fig. 17 Illustration graphique de la propriété.


2 - Soit $(\mathbf{x},\mathbf{y})\in E^{2}$ . Par définition de la norme associée à un produit scalaire, on a $\|x+y\|^{2}=\langle x+y,x+y\rangle$ . En utilisant la bilinéarité et symétrie du produit scalaire, on en déduit que 

$$
\left\| \mathbf {x} + \mathbf {y} \right\| ^ {2} = \langle \mathbf {x}, \mathbf {x} \rangle + \langle \mathbf {x}, \mathbf {y} \rangle + \langle \mathbf {y}, \mathbf {x} \rangle + \langle \mathbf {y}, \mathbf {y} \rangle = \| \mathbf {x} \| ^ {2} + 2 \langle \mathbf {x}, \mathbf {y} \rangle + \| \mathbf {y} \| ^ {2}.
$$

De la même manière, on a $\|x-y\|^{2}=\|x\|^{2}-2\langle x,y\rangle+\|y\|^{2}$ de sorte que la somme $\|x+y\|^{2}+\|x-y\|^{2}$ est égale à $2\left(\|x\|^{2}+\|y\|^{2}\right)$ . 

3 - Dans le cas où $E = \mathbb{R}^2$ est muni du produit scalaire canonique, la figure 18 indique que l'identité du parallélogramme signifie que la somme des carrés des côtés d'un parallélogramme est égale à la somme des carrés de ces diagonales. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2030660c-4ed0-4d5b-9bcb-25a697348fab/b02da7a8b09cc81fc03030316fc22a29efb845b8b019e575f59330581729f8c5.jpg)



Fig. 18 Illustration graphique de l'identité du parallélogramme.


4 - a) Pour tout $(p, q) \in \mathbb{N}^2$ , en utilisant la relation (31) avec $\mathbf{x} = \mathbf{f} - \frac{1}{2} (\mathbf{w}_p + \mathbf{w}_q)$ et $\mathbf{y} = \frac{1}{2} (\mathbf{w}_p - \mathbf{w}_q)$ , on obtient : 

$$
2 \left(\left\| \mathbf {f} - \frac {1}{2} (\mathbf {w} _ {p} + \mathbf {w} _ {q}) \right\| ^ {2} + \left\| \frac {1}{2} (\mathbf {w} _ {p} - \mathbf {w} _ {q}) \right\| ^ {2}\right) = \left(\left\| \mathbf {f} - \mathbf {w} _ {p} \right\| ^ {2} + \left\| \mathbf {f} - \mathbf {w} _ {q} \right\| ^ {2}\right).
$$

b) Pour $n \in \mathbb{N}$ , notons $d_n = \| \mathbf{f} - \mathbf{w}_n \|$ et $d = \inf_{\mathbf{w} \in K} \| \mathbf{f} - \mathbf{w} \|$ . Puisque le sous-ensemble $K$ est convexe, pour tous entiers $p$ et $q$ , on a $\frac{1}{2} (\mathbf{w}_p + \mathbf{w}_q) \in K$ et par définition de $d$ , on a $\| \mathbf{f} - \frac{1}{2} (\mathbf{w}_p + \mathbf{w}_q) \| \geqslant d$ . On déduit de la question précédente que pour tout $(p, q) \in \mathbb{N}^2$ 

$$
d _ {p} ^ {2} + d _ {q} ^ {2} = 2 \left(\left\| \mathbf {f} - \frac {1}{2} (\mathbf {w} _ {p} + \mathbf {w} _ {q}) \right\| ^ {2} + \left\| \frac {1}{2} (\mathbf {w} _ {p} - \mathbf {w} _ {q}) \right\| ^ {2}\right) \geqslant 2 d ^ {2} + \frac {1}{2} \| \mathbf {w} _ {p} - \mathbf {w} _ {q} \| ^ {2}.
$$

Autrement dit, on a $\| \mathbf{w}_p - \mathbf{w}_q\|^2 \leqslant 2(d_p^2 + d_q^2 - 2d^2)$ . 

Or, par définition de $d$ , on a $\lim_{n\to+\infty}d_n^2=d^2$ ce qui implique que $^{(120)}$ : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N \Longrightarrow | d _ {n} ^ {2} - d ^ {2} | \leqslant \frac {1}{4} \varepsilon\right).
$$

Ainsi, pour tout réel $\varepsilon\in\mathbb{R}_{+}^{*}$ il existe un entier $N\in\mathbb{N}$ tel que pour tout couple d'entiers $(p,q)\in\mathbb{N}^{2}$ 

$$
(p \geqslant N \quad \text {et} \quad q \geqslant N) \quad \Longrightarrow \quad \| \mathbf {w} _ {p} - \mathbf {w} _ {q} \| ^ {2} \leqslant 2 (\frac {1}{4} \varepsilon + \frac {1}{4} \varepsilon) = \varepsilon .
$$

On en déduit, voir la définition 7.20 p. 398, que la suite $(\mathbf{w}_n)_n$ est une suite de Cauchy. P@!?#>, ils viennent d'en prendre un troisième... 

c) Puisque l'espace vectoriel $E$ est complet, d'après la définition 7.21 p. 401, la suite de Cauchy $(\mathbf{w}_n)_n$ est une suite convergente. Notons $\mathbf{u} \in E$ sa limite; puisque l'ensemble $K$ est fermé, et que les éléments $\mathbf{w}_n$ appartiennent à $K$ , la limite $\mathbf{u}$ est aussi un élément de $K$ et vérifie 

$$
\| \mathbf {f} - \mathbf {u} \| = \inf _ {\mathbf {w} \in K} \| \mathbf {f} - \mathbf {w} \|.
$$

5 - a) Écrivons $\mathbf{f} - \mathbf{v} = (\mathbf{f} - \mathbf{u}) - t(\mathbf{w} - \mathbf{u})$ . On a alors $^{(121)}$ 

$$
\left\| \mathbf {f} - \mathbf {v} \right\| ^ {2} = \left\| \mathbf {f} - \mathbf {u} \right\| ^ {2} - 2 t \langle \mathbf {f} - \mathbf {u}, \mathbf {w} - \mathbf {u} \rangle + t ^ {2} \| \mathbf {w} - \mathbf {u} \| ^ {2}.
$$

b) Par définition de $\mathbf{u}$ , pour tout $\mathbf{v} \in K$ on a $\|\mathbf{f} - \mathbf{u}\| \leqslant \|\mathbf{f} - \mathbf{v}\|$ . Par conséquent, d'après la question précédente on obtient 

$$
\| \mathbf {f} - \mathbf {u} \| ^ {2} \leqslant \| \mathbf {f} - \mathbf {u} \| ^ {2} - 2 t \langle \mathbf {f} - \mathbf {u}, \mathbf {w} - \mathbf {u} \rangle + t ^ {2} \| \mathbf {w} - \mathbf {u} \| ^ {2}.
$$

c) D'après la question précédente, pour tout $\mathbf{w} \in K$ et pour tout $t \in]0,1]$ on a $2\langle \mathbf{f} - \mathbf{u}, \mathbf{w} - \mathbf{u} \rangle \leqslant t \| \mathbf{w} - \mathbf{u} \|^2$ de sorte que lorsque $t$ tend vers 0, on obtient 

$$
\langle \mathbf {f} - \mathbf {u}, \mathbf {w} - \mathbf {u} \rangle \leqslant 0.\tag{35}
$$

6 - a) Écrivons $\mathbf{f} - \mathbf{w} = (\mathbf{f} - \mathbf{u}) - (\mathbf{w} - \mathbf{u})$ . On a alors 

$$
\left\| \mathbf {f} - \mathbf {w} \right\| ^ {2} = \left\| \mathbf {f} - \mathbf {u} \right\| ^ {2} - 2 \langle \mathbf {f} - \mathbf {u}, \mathbf {w} - \mathbf {u} \rangle + \left\| \mathbf {w} - \mathbf {u} \right\| ^ {2}.
$$

En utilisant le fait que $\mathbf{u}$ vérifie la relation (33), on obtient immédiatement l'inégalité suivante : $\| \mathbf{f} - \mathbf{w} \|^{2} \geqslant \| \mathbf{f} - \mathbf{u} \|^{2}$ . 

b) D'après la question précédente l'élément u vérifie la relation (32). Et de 4! Ils sont vraiment très forts ces Hollandais. 

7 - a) Supposons qu'il existe deux éléments $\mathbf{u}_{1} \in K$ et $\mathbf{u}_{2} \in K$ satisfaisant la relation (35), i.e. 

$$
\forall \mathbf {w} \in K \quad \langle \mathbf {f} - \mathbf {u} _ {1}, \mathbf {w} - \mathbf {u} _ {1} \rangle \leqslant 0, \quad \forall \mathbf {w} \in K \quad \langle \mathbf {f} - \mathbf {u} _ {2}, \mathbf {w} - \mathbf {u} _ {2} \rangle \leqslant 0.
$$

En choisissant $\mathbf{w} = \mathbf{u}_2$ dans la première de ces deux relations et $\mathbf{w} = \mathbf{u}_1$ dans la seconde, on obtient d'une part $\langle \mathbf{f} - \mathbf{u}_1, \mathbf{u}_2 - \mathbf{u}_1 \rangle \leqslant 0$ et d'autre part $\langle \mathbf{f} - \mathbf{u}_2, \mathbf{u}_1 - \mathbf{u}_2 \rangle \leqslant 0$ . En effectuant la somme de ces deux relations, on en déduit que $\| \mathbf{u}_1 - \mathbf{u}_2 \|^2 \leqslant 0$ et donc que $\mathbf{u}_1 = \mathbf{u}_2$ ce qui prouve qu'il existe un seul $\mathbf{u} \in K$ vérifiant (35). 

b) D'après la question 5-c, on sait que pour tout $\mathbf{f} \in E$ il existe $\mathbf{u} \in K$ tel que $\| \mathbf{f} - \mathbf{u} \| = \inf_{\mathbf{w} \in K} \| \mathbf{f} - \mathbf{w} \|$ . Selon la question 6 cet élément $\mathbf{u}$ vérifie la relation (35) et il y a d'après la question 8 au plus un élément vérifiant cette relation. On en déduit l'unicité de l'élément $\mathbf{u} \in K$ vérifiant $\| \mathbf{f} - \mathbf{u} \| = \inf_{\mathbf{w} \in K} \| \mathbf{f} - \mathbf{w} \|$ . 

