# Introduction aux fonctions complexes de la variable complexe

Une fonction de R dans C n'est autre que la donnée simultanée de deux fonctions de R dans R (la partie réelle et la partie imaginaire) et les propriétés de telles fonctions sont des généralisations assez immédiates de celles des fonctions de R dans R. Il en va tout autrement des fonctions de C dans C qui possèdent de nombreuses propriétés très particulières par rapport aux fonctions de R dans R en liaison avec la notion de dérivabilité. 

On dit qu'une application $f$ de $\mathbb{C}$ dans $\mathbb{C}$ est $\mathbb{C}$ -dérivable en $z_0 \in \mathbb{C}$ si la limite $^{(1)}$ $\lim_{z \to z_0} \frac{f(z) - f(z_0)}{z - z_0}$ existe et est finie. Il s'agit là de la généralisation naturelle $^{(2)}$ de la définition de la dérivabilité pour les applications de $\mathbb{R}$ dans $\mathbb{R}$ . Toutefois, les applications $\mathbb{C}$ -dérivables en chaque point $z_0$ d'un ouvert $U$ de $\mathbb{C}$ (on parle de fonction holomorphes sur $U$ ) ont des propriétés spécifiques que ne possèdent pas les fonctions de la variable réelle dérivables. Citons à titre d'exemple le fait qu'une application holomorphe sur un ouvert $U$ de $\mathbb{C}$ (donc une fois $\mathbb{C}$ -dérivable en chaque point de $U$ ) est indéfiniment $\mathbb{C}$ -dérivable sur $U$ (autrement dit, admet des dérivées successives à tout ordre en tout point $U$ ). On montre aussi qu'une application $f$ de $\mathbb{C}$ dans $\mathbb{C}$ qui est holomorphe et qui vérifie $f(\frac{1}{n}) = 0$ pour tout $n \in \mathbb{N}^*$ est nulle sur $\mathbb{C}$ . On peut également citer comme propriété des fonctions holomorphes le principe du maximum : si $f$ est une fonction holomorphe sur un ouvert connexe $U$ de $\mathbb{C}$ et si $|f|$ (le module de $f$ ) admet un maximum local en un point $z_0 \in U$ alors $f$ est constante sur $U$ . Les trois propriétés que nous venons de citer sont bien entendu fausses dans le cas des fonctions de la variable réelle dérivables. 

Ce chapitre est entièrement consacré à l'étude des fonctions complexes de la variable complexe. Après avoir introduit quelques notions de topologie du plan complexe, nous étudierons les notions de limite, de continuité et de dérivabilité pour les fonctions complexes de la variable complexe. Nous apporterons également quelques compléments aux chapitres précédents consacrés aux suites et séries de fonctions dans le cas de la variable complexe. 

## 4.1 Fonctions complexes d'une variable réelle

Considérons une application $f$ d'un sous-ensemble $X$ de $\mathbb{R}$ à valeurs dans $\mathbb{C}$ qui à un réel $x$ associe le complexe $f(x)$ . Puisque $f(x)$ dépend de la variable $x$ , sa partie réelle et sa partie imaginaire dépendent aussi de $x$ . Ainsi, étant donné une fonction $f$ de $X$ dans $\mathbb{C}$ , il existe deux fonctions $f_r$ et $f_i$ de $X$ dans $\mathbb{R}$ (déterminées de manière unique) telles que pour tout $x \in X$ 

$$
f (x) = f _ {r} (x) + \mathrm{i} f _ {i} (x).
$$

On note $f_{r} = \mathcal{R}\mathrm{e}(f)$ et $f_{i} = \mathcal{I}\mathrm{m}(f)$ . 

L'ensemble $\mathcal{A}(X,\mathbb{C})$ des applications de $X$ dans $\mathbb{C}$ est un espace vectoriel sur $\mathbb{C}$ . 

## 4.1.1 Limite et continuité

On dit que $f$ admet pour limite le complexe $\ell$ en $x_{0} \in X$ si : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in X \quad (| x - x _ {0} | \leqslant \eta \implies | f (x) - \ell | \leqslant \varepsilon)
$$

où $|x - x_0|$ désigne la valeur absolue de $x - x_0$ et 

$$
| f (x) - \ell | = \sqrt {(\mathcal {R e} (f (x) - \ell)) ^ {2} + (\mathcal {I m} (f (x) - \ell)) ^ {2}}
$$

désigne le module de $f(x)-\ell$ . 

Dire que $f$ admet pour limite $\ell$ en $x_{0}$ équivaut à dire que les deux fonctions réelles de la variable réelle $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ ont pour limite en $x_{0}$ respectivement $\mathcal{Re}(\ell)$ et $\mathcal{Im}(\ell)$ . En effet, d'une part 

$$
\begin{array}{l l} & | \mathcal {R e} (f (x)) - \mathcal {R e} (\ell) | = | \mathcal {R e} (f (x) - \ell) | \leqslant | f (x) - \ell | \\ \text { et } & | \mathcal {I m} (f (x)) - \mathcal {I m} (\ell) | = | \mathcal {I m} (f (x) - \ell) | \leqslant | f (x) - \ell | \end{array}
$$

donc si $f$ admet pour limite $\ell$ en $x_0$ alors 

$$
\lim _ {x \rightarrow x _ {0}} | \mathcal {R e} (f (x)) - \mathcal {R e} (\ell) | = \lim _ {x \rightarrow x _ {0}} | \mathcal {I m} (f (x)) - \mathcal {I m} (\ell) | = 0
$$

autrement dit $\lim_{x\to x_0}\mathcal{Re}(f(x)) = \mathcal{Re}(\ell)$ et $\lim_{x\to x_0}\mathcal{Im}(f(x)) = \mathcal{Im}(\ell)$ . D'autre part, on a 

$$
\begin{array}{r l} & {| f (x) - \ell | = | \mathcal {R e} (f (x)) - \mathcal {R e} (\ell) + \mathrm{i} \big (\mathcal {I m} (f (x)) - \mathcal {I m} (\ell) \big) |} \\ & {\qquad \leqslant | \mathcal {R e} (f (x)) - \mathcal {R e} (\ell) | + | \mathcal {I m} (f (x)) - \mathcal {I m} (\ell) |} \end{array}
$$

donc si les deux fonctions $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ ont pour limite en $x_0$ respectivement $\mathcal{Re}(\ell)$ et $\mathcal{Im}(\ell)$ alors $\lim_{x\to x_0}|f(x)-\ell|=0$ , i.e. $f$ admet pour limite $\ell$ en $x_0$ . 

On dit que $f$ est continue en $x_{0} \in X$ si : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in X \quad (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon),
$$

où $|f(x) - f(x_0)|$ désigne le module de $f(x) - f(x_0)$ . 

Dire que $f$ est continue en $x_{0}$ équivaut à dire que les deux fonctions réelles de la variable réelle $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ sont continues en $x_{0}$ . 

On dit que $f$ est continue sur $X$ si pour tout $x \in X$ , l'application $f$ est continue en $x$ . On note $\mathcal{C}^0(X, \mathbb{C})$ l'ensemble des applications de $X$ dans $\mathbb{C}$ continues sur $X$ . Il s'agit d'un espace vectoriel sur $\mathbb{C}$ . 

On dit que $f$ est continue sur l'intervalle fermé borné $[a, b]$ si les applications réelles de la variable réelle $\mathcal{R}\mathrm{e}(f)$ et $\mathcal{I}\mathrm{m}(f)$ sont continues sur $[a, b]$ , i.e. si pour tout $x \in]a, b[$ elles sont continues en $x$ et si, de plus, elles sont continues à droite en $a$ et à gauche en $b$ . 

## 4.1.2 Dérivabilité

On dit qu'une application $f$ d'un sous-ensemble $X$ de $\mathbb{R}$ à valeurs dans $\mathbb{C}$ est dérivable en $x_{0} \in X$ si la quantité 

$$
\Delta f _ {x _ {0}} (x) = \frac {f (x) - f (x _ {0})}{x - x _ {0}} = \frac {\mathcal {R e} (f) (x) - \mathcal {R e} (f) (x _ {0})}{x - x _ {0}} + \mathrm{i} \frac {\mathcal {I m} (f) (x) - \mathcal {I m} (f) (x _ {0})}{x - x _ {0}}
$$

admet une limite lorsque $x$ tend vers $x_0$ . Cette limite notée $f'(x_0)$ est appelée (nombre) dérivée de $f$ en $x_0$ . 

On dit que $f$ est dérivable sur l'ensemble $A \subset X$ si, pour tout $x \in A$ , $f$ est dérivable en $x$ . On appelle alors dérivée de $f$ et on note $f'$ l'application qui à $x \in A$ associe le complexe $f'(x)$ . 

On montre que l'application $f$ est dérivable en $x \in X$ si et seulement si les deux applications réelles d'une variable réelle $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ sont dérivables en $x$ ; on a alors 

$$
f ^ {\prime} (x) = \mathcal {R e} (f) ^ {\prime} (x) + \mathrm{i} \mathcal {I m} (f) ^ {\prime} (x) = \mathcal {R e} (f ^ {\prime} (x)) + \mathrm{i} \mathcal {I m} (f ^ {\prime} (x)).
$$

## Exemples

1. L'application $f: x \in \mathbb{R} \mapsto \cos(x) + i\sin(x) \in \mathbb{C}$ est continue et dérivable sur $\mathbb{R}$ . Pour tout $x \in \mathbb{R}$ on a $f'(x) = -\sin(x) + i\cos(x)$ . On remarquera qu'en introduisant la notation exponentielle complexe, cette dernière relation s'écrit : 

$$
\boxed {\left(\mathrm{e} ^ {\mathrm{i} x}\right) ^ {\prime} = \mathrm{i} \mathrm{e} ^ {\mathrm{i} x}.}
$$

2. L'application $f: x \in \mathbb{R} \mapsto \alpha x + \beta \in \mathbb{C}$ , où $(\alpha, \beta) \in \mathbb{C}^2$ , est continue et dérivable sur $\mathbb{R}$ . Pour tout $x \in \mathbb{R}$ on a $f'(x) = \alpha$ . 

Comme dans le cas des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ , on peut définir par récurrence la dérivée d'ordre $k$ ( $k \in \mathbb{N}^*$ ) d'une fonction $f$ de $\mathbb{R}$ dans $\mathbb{C}$ , que l'on note $f^{(k)}$ , de la manière suivante : $f^{(1)} = f'$ et, pour tout $\ell \in \mathbb{N}$ avec $2 \leqslant \ell \leqslant k$ , 

$$
f ^ {(\ell)} = (f ^ {(\ell - 1)}) ^ {\prime}.
$$

On dit que $f$ est de classe $\mathcal{C}^{k}$ sur $X$ si $f$ admet une dérivée d'ordre $k$ ( $k \in \mathbb{N}^{*}$ ) sur $X$ qui est continue. On note $\mathcal{C}^{k}(X, \mathbb{C})$ l'ensemble des applications de $X$ dans $\mathbb{C}$ de classe $\mathcal{C}^{k}$ sur $X$ . Dire que $f$ est de classe $\mathcal{C}^{k}$ sur $X$ équivaut à dire que $\mathcal{Im}(f)$ et $\mathcal{Re}(f)$ sont de classe $\mathcal{C}^{k}$ sur $X$ . 

## 4.1.3 Intégrabilité

On dit qu'une application $f$ définie sur un intervalle $[a, b]$ de $\mathbb{R}$ , à valeurs complexes, est Riemann-intégrable sur $[a, b]$ si les applications réelles de la variable réelle $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ sont toutes les deux Riemann-intégrables sur $[a, b]$ . On appelle alors intégrale de $f$ sur $[a, b]$ et on note $\int_{a}^{b} f(x) \, dx$ le complexe 

$$
\int_ {a} ^ {b} f (x) \mathrm{d} x = \int_ {a} ^ {b} \mathcal {R e} (f) (x) \mathrm{d} x + \mathrm{i} \int_ {a} ^ {b} \mathcal {I m} (f) (x) \mathrm{d} x.
$$

Exemple Les fonctions sinus et cosinus étant continues sur $[0, \frac{\pi}{4}]$ , elles sont Riemann-intégrables sur cet intervalle. La fonction $f: x \in \mathbb{R} \mapsto e^{ix}$ est par conséquent Riemann-intégrable sur $[0, \frac{\pi}{4}]$ et 

$$
\int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {\mathrm{i} x} \mathrm{d} x = \int_ {0} ^ {\frac {\pi}{4}} \cos (x) \mathrm{d} x + \mathrm{i} \int_ {0} ^ {\frac {\pi}{4}} \sin (x) \mathrm{d} x = \frac {1}{\sqrt {2}} + \mathrm{i} (1 - \frac {1}{\sqrt {2}}).
$$

## 4.1.4 Applications bornées

On dit qu'une application $f$ définie sur sous-ensemble $X$ de $\mathbb{R}$ , à valeurs complexes, est bornée sur $X$ si 

$$
\exists K \in \mathbb {R} ^ {+} \quad \forall x \in X \quad | f (x) | \leqslant K.
$$

On en déduit qu'une application $f$ d'un sous-ensemble $X$ de $\mathbb{R}$ dans $\mathbb{C}$ n'est pas bornée sur $X$ si 

$$
\forall K \in \mathbb {R} ^ {+} \quad \exists x \in X \quad | f (x) | > K.
$$

## Exemples

1. L'application $f: x \in \mathbb{R} \mapsto \cos(x) + \mathrm{i}\sin(x) \in \mathbb{C}$ est bornée sur $\mathbb{R}$ puisque 

$$
\forall x \in \mathbb {R} \quad | f (x) | = \sqrt {\cos^ {2} (x) + \sin^ {2} (x)} = 1.
$$

2. L'application $f: x \in \mathbb{R} \mapsto \alpha x + \beta \in \mathbb{C}$ , où $(\alpha, \beta) \in \mathbb{C}^* \times \mathbb{C}$ , n'est pas bornée. En effet, pour tout $K \in \mathbb{R}^+$ , on peut trouver un réel $x$ tel que $|f(x)| > K$ ; il suffit de prendre $x = (K + 1 + |\beta|)/|\alpha|$ car on a alors 

$$
| f (x) | = | \alpha x + \beta | \geqslant \left| | \alpha x | - | \beta | \right| = K + 1 > K.
$$

Toutefois, la restriction de $f$ à un intervalle $I$ borné de $\mathbb{R}$ est une application bornée. En notant $a$ et $b$ les extrémités de $I$ , on $a$ en effet, pour tout $x \in I$ , 

$$
| f (x) | = | \alpha x + \beta | \leqslant | \alpha | | x | + | \beta | \leqslant | \alpha | \max \{| a |, | b | \} + | \beta |.
$$

## 4.1.5 Inégalité des accroissements finis

Dans le cas d'une fonction de $\mathbb{R}$ dans $\mathbb{C}$ , le théorème des accroissement finis $^{(3)}$ n'est plus valable sous la forme d'une égalité. Considérons par exemple l'application $f: x \in [0, 2\pi] \mapsto e^{ix} \in \mathbb{C}$ qui est continue sur $[0, 2\pi]$ et dérivable sur $]0, 2\pi[$ . Il n'existe pas de réel $c \in ]0, 2\pi[$ tel que $f(2\pi) - f(0) = 2\pi f'(c)$ car $f(2\pi) - f(0) = 0$ alors que $2\pi f'(c) = 2\pi ie^{ic} = 2\pi i (\cos(c) + i \sin(c))$ n'est jamais nul. On a toutefois le résultat suivant. 

## THÉORÈME 4.1 (Inégalité des accroissements finis)

Soit $f$ une application définie sur l'intervalle $[a, b]$ et à valeurs dans $\mathbb{C}$ . Si $f$ est continue sur $[a, b]$ , dérivable sur $]a, b[$ et si $f'$ est bornée sur $]a, b[$ alors 

$$
| f (b) - f (a) | \leqslant (b - a) \sup _ {x \in ] a, b [} | f ^ {\prime} (x) |.
$$

Démonstration Notons $f_r = \mathcal{R}\mathrm{e}(f)$ et $f_i = \mathcal{I}\mathrm{m}(f)$ la partie réelle et la partie imaginaire de $f$ respectivement. Les applications $f_r$ et $f_i$ sont continues sur $[a, b]$ et dérivables sur $]a, b[$ . 

$\geq \operatorname{Si} f(b) - f(a)$ est réel, alors $|f(b) - f(a)| = |f_r(b) - f_r(a)|$ et en appliquant le théorème des accroissements finis $^{(3)}$ à la fonction réelle de la variable réelle $f_r$ , on établit l'existence d'un réel $c \in ]a, b[$ tel que 

$$
| f (b) - f (a) | = | f _ {r} (b) - f _ {r} (a) | = (b - a) | f _ {r} ^ {\prime} (c) |.
$$

Comme 

$$
| f _ {r} ^ {\prime} (c) | \leqslant \sup _ {x \in ] a, b [} | f _ {r} ^ {\prime} (x) | = \sup _ {x \in ] a, b [} | \mathcal {R e} (f ^ {\prime} (x)) | \leqslant \sup _ {x \in ] a, b [} | f ^ {\prime} (x) |,
$$

le résultat est démontré sous l'hypothèse que $f(b) - f(a)$ est réel. 

$\triangleq \text{Si } f(b) - f(a) \text{ n'est pas réel, il existe } (r, \theta) \in \mathbb{R}_{+}^{*} \times] - \pi, 0[\cup]0, \pi[\text{ tel que } f(b) - f(a) = r e^{i\theta}$ . Considérons l'application $g_{\theta}: x \in [a, b] \mapsto e^{-i\theta} f(x)$ . Elle possède les propriétés suivantes. 

- L'application $g_{\theta}$ est continue sur $[a, b]$ , dérivable sur $]a, b[$ et l'application $g_{\theta}' : x \in ]a, b[\mapsto e^{-i\theta} f'(x)$ est bornée sur $]a, b[$ ; comme $|e^{-i\theta}| = .1$ , on a 

$$
\sup _ {x \in ] a, b [} | g _ {\theta} ^ {\prime} (x) | = \sup _ {x \in ] a, b [} | f ^ {\prime} (x) |
$$

- De plus, $g_{\theta}(b) - g_{\theta}(a) = \mathrm{e}^{-\mathrm{i}\theta}(f(b) - f(a)) = r$ ce qui montre que $g_{\theta}(b) - g_{\theta}(a)$ est réel. Notons aussi que $|g_{\theta}(b) - g_{\theta}(a)| = |f(b) - f(a)|$ . 

En appliquant la première partie de la démonstration à l'application g, on obtient : 

$$
| f (b) - f (a) | = | g _ {\theta} (b) - g _ {\theta} (a) | \leqslant (b - a) \sup _ {x \in ] a, b [} | g _ {\theta} ^ {\prime} (x) | = (b - a) \sup _ {x \in ] a, b [} | f ^ {\prime} (x) |.
$$

Le résultat est démontré. 

## 4.2 Topologie du plan complexe

Nous allons étendre au plan complexe un certain nombre de définitions qui ont été introduites dans le Cours de première année $^{(4)}$ sur la topologie de la droite réelle. Cette partie concernant la topologie du plan complexe constitue par ailleurs une introduction à la topologie dans un espace métrique qui sera présentée au chapitre 7. 

## 4.2.1 Ouverts et fermés de $\mathbb{C}$

DÉFINITION 4.1 Soient $z_{0}$ un complexe et $r$ un réel strictement positif. 

✗ On appelle boule ouverte (ou disque ouvert) de centre $z_{0}$ et de rayon r l'ensemble 

$$
D (z _ {0}, r) = \left\{z \in \mathbb {C}; | z - z _ {0} | <   r \right\}.
$$

✗ On appelle boule fermée (ou disque fermé) de centre $z_{0}$ et de rayon r l'ensemble 

$$
\overline {{{D}}} (z _ {0}, r) = \left\{z \in \mathbb {C}; | z - z _ {0} | \leqslant r \right\}.
$$

On pourra consulter la figure 1 pour une représentation graphique du disque ouvert $D(z_0, r)$ et du disque fermé $\overline{D}(z_0, r)$ . On a coutume de figurer par un trait plein la partie de la frontière de l'ensemble dont les points appartiennent à l'ensemble et par un trait pointillé la partie de la frontière correspondant à des points n'appartenant pas à l'ensemble. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/f4d02ba37cbaf5b8e838142c229500aeab3be95018de1d5034f5cd42ef3f57ae.jpg)



Fig. 1 Représentation graphique de la boule ouverte $D(z_{0},r)$ (à gauche) et de la boule fermée $\overline{D}(z_{0},r)$ (à droite).


Remarque On peut étendre la définition 4.1 au cas où $r = 0$ . La boule ouverte $D(z_0,0)$ est l'ensemble vide et la boule fermée $\overline{D}(z_0,0)$ est le singleton $\{z_0\}$ . 

On sera attentif à ne pas confondre au niveau des notations la boule fermée de centre $z_{0}$ et de rayon $r$ notée $\overline{D}(z_{0}, r)$ et le complémentaire dans $\mathbb{C}$ de la boule ouverte de centre $z_{0}$ et de rayon $r$ que nous noterons $\mathbb{C}D(z_{0}, r)$ . 

## DÉFINITION 4.2 (Voisinage d'un complexe)

On dit que le sous-ensemble $Z$ de $\mathbb{C}$ est un voisinage du complexe $z_0$ si $Z$ contient une boule ouverte de centre $z_0$ , i.e. si 

$$
\exists r \in \mathbb {R} _ {+} ^ {*} \quad D (z _ {0}, r) \subset Z.
$$

## Exemples

1. Par définition, toute boule (ouverte ou fermée) de centre $z_{0}$ est un voisinage de $z_{0}$ . 

2. L'ensemble $\mathbb{C}$ est voisinage de tout complexe $z_0$ puisque $D(z_0,1)\subset \mathbb{C}$ . 

3. L'ensemble $Z = \{z \in \mathbb{C} ; \mathcal{R}\mathrm{e}(z) \geqslant 0\}$ est un voisinage de $z_0 = 1 + \mathrm{i}$ (on vérifie sans peine que la boule ouverte de centre $1 + \mathrm{i}$ et de rayon $\frac{1}{2}$ est incluse dans $Z$ ). L'ensemble $Z$ contient le complexe 0, mais ce n'est pas un voisinage de 0 car toute boule ouverte $D(0,r)$ contient le complexe $z = -\frac{r}{2}(1 + \mathrm{i})$ qui est de partie réelle nulle donc qui n'appartient pas à $Z$ . 

## DÉFINITION 4.3 (Ensemble ouvert et ensemble fermé)

✗ Un sous-ensemble non vide Z de C est qualifié d'ensemble ouvert si pour tout élément z de Z, il existe une boule ouverte de centre z contenue dans Z, i.e. si 

$$
\forall z \in Z \quad \exists r \in \mathbb {R} _ {+} ^ {*} \quad D (z, r) \subset Z.
$$

✗ Un sous-ensemble Z de C est appelé ensemble fermé si son complémentaire dans C est un ensemble ouvert. 

## Remarques

1. Il résulte des définitions 4.2 et 4.3 qu'un ensemble est ouvert s'il est un voisinage de chacun de ses points. 

2. Par convention, l'ensemble vide est un ouvert de C. Son complémentaire dans C est donc un fermé de C, autrement dit C est un fermé de C. Nous avons vu que C est voisinage de chacun de ses points; c'est donc un ouvert de C. Son complémentaire dans C est par conséquent un fermé de C, autrement dit l'ensemble vide est un fermé de C. On retiendra que l'ensemble vide et C sont à la fois ouverts et fermés dans C. 

3. Un ensemble peut être ni ouvert ni fermé. Contrairement à son sens dans le langage courant, « fermé » n'est pas le contraire d' « ouvert ». De plus, en dehors de l'ensemble vide et de C, aucun sous-ensemble de C n'est à la fois un ouvert et un fermé de C. 

## Exemples

1. Montrons que toute boule fermée de $\mathbb{C}$ est un ensemble fermé (ce qui justifie a posteriori la terminologie introduite à la définition 4.1). Considérons la boule fermée $\overline{D}(z_0, r_0)$ où $z_0 \in \mathbb{C}$ et $r_0 \in \mathbb{R}_+^*$ . Pour montrer que $\overline{D}(z_0, r_0)$ est un ensemble fermé, il faut montrer que son complémentaire $\overline{\mathbb{C}}\overline{D}(z_0, r_0)$ est un ensemble ouvert de $\mathbb{C}$ . Désignant par $z_1$ un élément quelconque de $\overline{\mathbb{C}}\overline{D}(z_0, r_0)$ , il s'agit de montrer que l'on peut trouver une boule ouverte de centre $z_1$ incluse dans $\overline{\mathbb{C}}\overline{D}(z_0, r_0)$ . Un petit dessin, voir la figure 2, permet de repérer comme candidat potentiel la boule de rayon $r_1 = |z_1 - z_0| - r_0$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/99a16941d4c3df2a09443c4ac5d3995d194973ae09dfb773e2300826c7bc7b45.jpg)



Fig. 2 Boule ouverte de centre $z_{1}$ incluse dans $\mathbb{C}\overline{D}(z_0,r_0)$ .


Pour tout $z \in D(z_{1}, r_{1})$ , l'inégalité triangulaire nous donne 

$$
\left| z _ {1} - z _ {0} \right| \leqslant \left| z _ {1} - z \right| + \left| z - z _ {0} \right| <   r _ {1} + \left| z - z _ {0} \right| = \left| z _ {1} - z _ {0} \right| - r _ {0} + \left| z - z _ {0} \right|.
$$

On en déduit que $|z - z_0| > r_0$ ce qui signifie que tous les éléments $z$ de $D(z_1, r_1)$ appartiennent bien à $\overline{\mathbb{C}\overline{D}}(z_0, r_0)$ . L'ensemble $\overline{\mathbb{C}\overline{D}}(z_0, r_0)$ est donc bien un ensemble ouvert, ce qui implique que la boule fermée $\overline{D}(z_0, r_0)$ est un ensemble fermé. 

2. On montre également que toute boule ouverte de C est un ensemble ouvert, voir l'exercice 4.1. 

3. L'ensemble $Z = \{z \in \mathbb{C} ; |z| > r\}$ (où $r \in \mathbb{R}_+^*$ ) est le complémentaire de la boule fermée $\overline{D}(0, r)$ ; c'est donc un ensemble ouvert. 

4. L'ensemble $Z = \{z \in \mathbb{C} ; \mathcal{I}m(z) > 0\}$ est un ensemble ouvert puisque pour tout $z \in Z$ la boule ouverte $B(z, \frac{1}{2}\mathcal{I}m(z))$ est incluse dans $Z$ . Par conséquent l'ensemble $\{z \in \mathbb{C} ; \mathcal{I}m(z) \leqslant 0\}$ est un ensemble fermé. 

5. Pour tout $z_0 \in \mathbb{C}$ , le singleton $\{z_0\}$ est un ensemble fermé puisque l'ensemble $\mathbb{C}\{z_0\} = \mathbb{C} \setminus \{z_0\}$ est ouvert. En effet, pour tout $z \in \mathbb{C} \setminus \{z_0\}$ la boule ouverte $D(z, |z - z_0|)$ est incluse dans $\mathbb{C} \setminus \{z_0\}$ . 

Exercice 4.1 Montrer que toute boule ouverte de $\mathbb{C}$ est un ensemble ouvert. 

L'intervalle ]0, 1[ est un ensemble ouvert dans R. Mais le « même ensemble » considéré dans C, i.e. l'ensemble {z ∈ C ; Re(z) ∈]0, 1[ et Im(z) = 0}, n'est pas un sous-ensemble ouvert dans C. Il est facile de voir par exemple que dans C, il n'existe aucune boule ouverte de centre $\frac{1}{2}$ qui soit incluse dans cet ensemble. Ce n'est pas non plus un ensemble fermé dans C. 

PROPOSITION 4.1 (Union et intersection d'ouverts ou de fermés)
× L'union d'un nombre quelconque $^{(5)}$ d'ensembles ouverts est un ensemble ouvert. L'intersection d'un nombre fini d'ensembles ouverts est un ensemble ouvert. 

$\times L'intersection d'un nombre quelconque d'ensembles fermés est un ensemble fermé. L'union d'un nombre fini d'ensembles fermés est un ensemble fermé.$ 

Démonstration Ce résultat sera démontré dans un cadre plus général au chap. 7. La seconde partie de la proposition concernant les ensembles fermés s'obtient à partir de la première partie de la proposition en utilisant les lois de Morgan $^{(6)}$ . 

## Exemples

1. L'ensemble $\{z \in \mathbb{C} ; \mathcal{I}\mathrm{m}(z) = 0\}$ est un ensemble fermé car son complémentaire dans $\mathbb{C}$ est la réunion des deux ouverts $\{z \in \mathbb{C} ; \mathcal{I}\mathrm{m}(z) > 0\}$ et $\{z \in \mathbb{C} ; \mathcal{I}\mathrm{m}(z) < 0\}$ . 

2. La couronne $\{z\in\mathbb{C}; r_{1}<|z|<r_{2}\}$ où $(r_{1},r_{2})\in\mathbb{R}_{+}^{*}\times\mathbb{R}_{+}^{*}$ avec $r_{1}<r_{2}$ est un ensemble ouvert. En effet, son complémentaire dans $\mathbb{C}$ qui est l'ensemble $\overline{D}(0,r_{1})\cup\mathbb{C}D(0,r_{2})$ est la réunion de deux ensembles fermés. 

3. Le cercle $C(z_0, r) = \{z \in \mathbb{C} ; |z - z_0| = r\}$ où $z_0 \in \mathbb{C}$ et $r \in \mathbb{R}_+^*$ est un ensemble fermé car son complémentaire dans $\mathbb{C}$ qui est $D(z_0, r) \cup \overline{\mathbb{C}}\overline{D}(z_0, r)$ est la réunion de deux ensembles ouverts. 

On sera attentif au fait que l'intersection d'un nombre infini d'ensembles ouverts n'est pas nécessairement un ensemble ouvert, de même que la réunion d'un nombre infini d'ensembles fermés n'est pas nécessairement un ensemble fermé. Par exemple, l'intersection pour tous les entiers naturels n non nuls des boules ouvertes $D(z_{0}, \frac{1}{n})$ est le singleton $\{z_{0}\}$ qui est un ensemble fermé et par conséquent $^{(7)}$ qui n'est pas ouvert. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/213534d3f9171529fc004387a7e2a89a045c04ef9ba588124f1d0819fd5b5654.jpg)



Fig. 3 Exemple d'ensemble $Z$ borné dans $\mathbb{C}$ .


DÉFINITION 4.4 On dit qu'un sous-ensemble $Z$ de $\mathbb{C}$ est borné s'il existe un élément $z_{0}$ dans $\mathbb{C}$ et un réel strictement positif $r$ tel que $Z$ soit inclus dans la boule fermée $\overline{B}(z_{0}, r)$ , i.e. $si^{(8)}$ 

$$
\exists z _ {0} \in \mathbb {C} \quad \exists r \in \mathbb {R} ^ {+} \quad \forall z \in Z \quad | z - z _ {0} | \leqslant r.
$$

## Remarques

1. D'après la définition 4.4, un sous-ensemble $Z$ de $\mathbb{C}$ n'est pas borné si 

$$
\forall z _ {0} \in \mathbb {C} \quad \forall r \in \mathbb {R} ^ {+} \quad \exists z \in Z \quad | z - z _ {0} | > r.
$$

2. Dans $\mathbb{C}$ , un ensemble qui est fermé et borné est qualifié de compact. 

## Exemples

1. Il résulte de la définition 4.4 que toute boule, ouverte ou fermée, dans $\mathbb{C}$ est un ensemble borné. 

2. Un ensemble fini $Z = \{\zeta_1, \ldots, \zeta_n\}$ est borné. En effet, en prenant $z_0 = 0$ et $r = \max\{| \zeta_1|, \ldots, |\zeta_n|\}$ , pour tout $z \in Z$ on a $|z| \leqslant \max\{| \zeta_1|, \ldots, |\zeta_n|\} = r$ . 

3. L'ensemble $\mathbb{C}$ n'est pas borné car pour tout $z_0 \in \mathbb{C}$ et pour tout $r \in \mathbb{R}^+$ , le complexe $z = z_0 + r + 1$ est tel que $|z - z_0| = |r + 1| > r$ . 

## 4.2.2 Intérieur et adhérence d'un ensemble

Soient $Z$ un sous-ensemble non vide de $\mathbb{C}$ et $z_0 \in \mathbb{C}$ . On dit que $z_0$ est un point intérieur à $Z$ s'il existe une boule ouverte de centre $z_0$ qui soit incluse dans $Z$ , i.e. si 

$$
\exists r \in \mathbb {R} _ {+} ^ {*} \quad D (z _ {0}, r) \subset Z.
$$

L'ensemble des points intérieurs à Z est noté Int(Z) ou $\overset{\circ}{Z}$ et est appelé intérieur de Z. 

## Exemples

1. L'intérieur de la boule fermée $\overline{D}(z_{0},r)$ est la boule ouverte $D(z_{0},r)$ . 

2. L'intérieur de l'ensemble fermé $\{z\in\mathbb{C}\;;\mathcal{I}\mathrm{m}(z)\leqslant0\}$ est l'ensemble ouvert $\{z\in\mathbb{C};\mathcal{I}\mathrm{m}(z)<0\}$ . 

## Remarques

1. Il résulte de la définition 4.5 qu'un point intérieur à $Z$ appartient obligatoirement à $Z$ . On a donc $\operatorname{Int}(Z) \subset Z$ . 

2. D'après la définition 4.2 p. 165, l'élément $z_0$ est un point intérieur à $Z$ si et seulement si $Z$ est un voisinage de $z_0$ . 

3. L'intérieur de Z est un ensemble ouvert; on peut d'ailleurs montrer que $^{(9)}$ c'est le plus grand ouvert contenu dans Z. 

Soit $Z$ un sous-ensemble non vide de $\mathbb{C}$ et $z_0 \in \mathbb{C}$ . 

X On dit que $z_0$ est un point adhérent à $Z$ si toute boule ouverte de centre $z_0$ contient au moins un élément de $Z$ . L'ensemble des points adhérents à $Z$ est noté $\overline{Z}$ et est appelé adhérence de $Z$ . 

$\times$ On dit que $z_0$ est un point d'accumulation de $Z$ si toute boule ouverte de centre $z_0$ contient au moins un élément de $Z$ autre que $z_0$ . 

De manière équivalente, $z_0$ est un point adhérent à $Z$ si tout voisinage de $z_0$ contient au moins un élément de $Z$ et $z_0$ est un point d'accumulation de $Z$ si tout voisinage de $z_0$ contient au moins un élément de $Z$ autre que $z_0$ . 

## Remarques

1. Un point d'accumulation de Z est un point adhérent de Z mais la réciproque est fausse. Un point adhérent à l'ensemble Z qui n'est pas un point d'accumulation est appelé un point isolé. L'adhérence d'un sous-ensemble de C est donc l'union disjointe de ses points d'accumulation et de ses points isolés. 

2. L'adhérence de $Z$ est un ensemble fermé; on peut montrer $^{(10)}$ que c'est le plus petit ensemble fermé contenant $Z$ . On a donc $Z \subset \overline{Z}$ . 

## Exemples

1. L'adhérence de la boule ouverte $D(z_0, r)$ est la boule fermée $\overline{D}(z_0, r)$ , ce qui justifie la notation utilisée dans la définition 4.1. 

2. L'adhérence de l'ensemble ouvert $\{z\in\mathbb{C}$ ; $\mathcal{I}\mathrm{m}(z)<0\}$ est l'ensemble fermé $\{z\in\mathbb{C}$ ; $\mathcal{I}\mathrm{m}(z)\leqslant 0\}$ . 

3. L'ensemble $\{z \in \mathbb{C} ; \mathcal{I}\mathrm{m}(z) = 0\}$ (autrement dit le sous-ensemble de $\mathbb{C}$ constitué par les nombres réels) a pour intérieur l'ensemble vide et puisqu'il s'agit d'un ensemble fermé, son adhérence est l'ensemble lui-même. 

## 4.2.3 Arcs géométriques dans le plan complexe

L'étude des courbes dans le plan sera effectuée au chap. 11. L'objectif de cette partie est de fournir quelques définitions et propriétés concernant les courbes du plan complexe indispensables pour manipuler la notion de limite d'une fonction complexe de la variable complexe. 

```txt
DÉFINITION 4.7 (Arc paramétré dans C)
✗ On appelle arc paramétré (ou chemin) dans C toute application φ d'un intervalle I de R à valeurs dans C qui est continue.
✗ Si φ est de classe C^k sur I, k ∈ N ∪ {+∞}, alors l'arc paramétré est dit de classe C^k. 
```

## DÉFINITION 4.8 (Changement de paramètre)

DEFINITION 4.8 (Changement de paramètre)
Soient I et J deux intervalles et $k \in N \cup \{+\infty\}$ . Deux arcs paramétrés $\phi \in \mathcal{C}^{0}(I, \mathbb{C})$ et $\psi \in \mathcal{C}^{0}(J, \mathbb{C})$ sont dits $C^{k}$ -équivalents s'il existe une application bijective $\theta$ de I dans J qui est de classe $C^{k}$ sur I et $^{(11)}$ dont la bijection réciproque $\theta^{-1}$ est de classe $C^{k}$ sur J, telle que 

$$
\psi = \phi \circ \theta .
$$

On dit alors que $\phi$ se déduit de $\psi$ par changement de paramètre $\theta$ . 

Exemple Montrons que les deux arcs paramétrés 

$$
\phi : t \in ] 0, \pi [ \longmapsto \mathrm{e} ^ {\mathrm{i} t} \quad \text { et } \quad \psi : t \in ] - 1, 1 [ \longmapsto t + \mathrm{i} \sqrt {1 - t ^ {2}}
$$

représentés à la figure 4 sont $\mathcal{C}^{\infty}$ -équivalents 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/ee86a521a1c48bf27e0b522ec0325c1eae915559510762906722c23e854d110d.jpg)



Fig. 4 Représentation de deux arcs paramétrés dans C.


Pour tout $t \in ] - 1, 1[$ , on a $^{(12)}$ $\cos(\arccos(t)) = t$ et $\sin(\arccos(t)) = \sqrt{1 - t^2}$ de sorte que 

$$
\psi (t) = t + \mathrm{i} \sqrt {1 - t ^ {2}} = \cos (\arccos (t)) + \sin (\arccos (t)) = \phi (\theta (t))
$$

où la fonction $\theta$ est définie pour tout $t \in] - 1$ , $1[$ par $\theta(t) = \arccos(t)$ . La fonction arc-cosinus est une bijection de $] - 1$ , $1[$ dans $]0$ , $\pi[$ de classe $\mathcal{C}^{\infty}$ dont la bijection réciproque, qui est la fonction cosinus, est de classe $\mathcal{C}^{\infty}$ sur $]0$ , $\pi[$ . Les deux arcs paramétrés $\phi$ et $\psi$ sont donc $\mathcal{C}^{\infty}$ -équivalents. 

## Remarques

1. La continuité de l'application $\theta$ sur $I$ implique $^{(13)}$ la continuité de sa bijection réciproque sur $J$ . Mais le fait que $\theta$ soit de classe $\mathcal{C}^k$ sur $I$ (avec $k \in \mathbb{N}^*$ ) n'implique pas nécessairement que $\theta^{-1}$ soit de classe $\mathcal{C}^k$ sur $J$ . Il faut pour cela $^{(14)}$ que la dérivée de $\theta$ ne s'annule pas sur $I$ . 

2. La relation « les arcs paramétrés $\phi$ et $\psi$ sont $C^{k}$ -équivalents » définit une relation d'équivalence $^{(15)}$ sur l'ensemble des arcs paramétrés de C. 

3. Deux arcs paramétrés $C^{k}$ -équivalents ont la même image dans C. 

## DÉFINITION 4.9 (Arcs géométriques)

On appelle arc géométrique de classe $C^{k}$ une classe d'équivalence $\gamma$ d'arcs paramétrés de classe $C^{k}$ pour la relation « être $C^{k}$ -équivalents ». 

- Les arcs paramétrés de la classe $\gamma$ sont appelés représentations paramétriques admissibles (ou paramétrisations) de l'arc géométrique $\gamma$ . 

- L'image commune des arcs paramétrés de la classe $\gamma$ est appelée support de l'arc géométrique $\gamma$ . 

- Un arc géométrique est dit simple si toute paramétrisation de cet arc est injective. 

## Exemples

1. Pour $r \in \mathbb{R}_+^*$ fixé, l'application $\phi : t \in [0, 2\pi] \mapsto re^{it}$ définit un arc paramétré de classe $C^\infty$ . Le support de l'arc géométrique $\gamma$ associé à $\phi$ est le cercle de centre l'origine et de rayon $r$ . Cet arc géométrique n'est pas simple car $\phi(0) = \phi(2\pi) = r$ . 

2. L'application $\psi : t \in [-\pi, \pi] \mapsto -re^{it}$ définit un arc paramétré de classe $\mathcal{C}^{\infty}$ qui est $\mathcal{C}^{\infty}$ -équivalent à $\phi$ puisque $\psi = \phi \circ \theta$ où $\theta : t \in [-\pi, \pi] \mapsto \pi - t \in [0, 2\pi]$ est un $C^{\infty}$ -difféomorphisme de $[-\pi, \pi]$ dans $[0, 2\pi]$ . Les deux arcs paramétrés $\phi$ et $\psi$ sont donc associés au même arc géométrique $\gamma$ . 

3. Pour $(z_0, z_1) \in \mathbb{C}^* \times \mathbb{C}^*$ fixé, l'application $\phi : t \in \mathbb{R} \mapsto z_1 + tz_0$ définit un arc paramétré de classe $\mathcal{C}^\infty$ . Le support de l'arc géométrique associé à $\phi$ est la droite passant par le point d'affixe $z_1$ et de vecteur directeur $(\mathcal{Re}(z_0), \mathcal{Im}(z_0))$ . Cet arc géométrique est simple. 

4. Le support de l'arc géométrique associé à $\phi: t \in [0, +\infty [\mapsto t e^{it}$ , connu sous le nom de Spirale d'Archimède $^{(16)}$ , peut être aisément représenté avec MAPLE. 

> with(plots): 

> phi := t-> t*exp(I*t): 

> complexplot(phi(t), t=0..30, scaling=constrained); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/e11a5c084245c6b3cbd33849bc6adf4f5e81b9ae4f9485fc15c9b55bd6397657.jpg)


5. Pour $r \in \mathbb{R}_{+}^{*}$ fixé, l'application $\phi : t \in [0, 2\pi [\mapsto r(\cos^3(t) + i\cos^2(t)\sin(t))$ définit un arc paramétré de classe $\mathcal{C}^\infty$ . Le support de l'arc géométrique $\gamma$ associé à $\phi$ se visualise aisément avec MAPLE : 

> phi := t-> cos(t)^3 + I * sin(t) * cos(t)^2 : 

> complexplot(phi(t), t=0..2*Pi, scaling=constrained); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/94a6f818-0f4a-44af-b1b3-4cf95936d828/f18523235177200d663361b159e61d2b531abf553ec5c7b3cfc3ff30b8317bce.jpg)


L'arc géométrique $\gamma$ n'est pas simple car $\phi(\pi/2) = \phi(3\pi/2) = 0$ , autrement dit l'arc « passe deux fois par l'origine ». 

## 4.3 Fonctions complexes d'une variable complexe

## 4.3.1 Généralités

On appelle fonction complexe d'une variable complexe une relation $^{(17)}$ dont l'ensemble de départ Z et l'ensemble d'arrivée W sont des sous-ensembles de C et telle que tout élément de Z est en relation avec au plus un élément de W. 

On appelle ensemble de définition de la fonction complexe d'une variable complexe $f$ de $Z$ dans $W$ , le sous-ensemble $\mathcal{D}_{f}$ de $Z$ constitué des éléments de $Z$ ayant une image par $f$ ; autrement dit 

$$
\mathcal {D} _ {f} = \{z \in Z; \exists w \in W w = f (z) \}.
$$

Une fonction complexe d'une variable complexe $f$ de $Z$ dans $W$ est qualifiée d'application si son ensemble de définition est l'ensemble de départ $(Z = \mathcal{D}_f)$ . 

Puisqu'il existe plusieurs façons de représenter un nombre complexe, on peut aussi représenter une application complexe $f$ définie sur un sous-ensemble $Z$ de $\mathbb{C}$ de différentes manières. Si $z$ désigne un élément de $Z$ et $w$ son image par $f$ , on peut représenter $z$ et $w$ sous forme cartésienne : 

$$
\exists (x, y) \in \mathbb {R} ^ {2} \quad z = x + \mathrm{i}   y \qquad \text { et } \qquad \exists (u, v) \in \mathbb {R} ^ {2} \quad w = u + \mathrm{i}   v,
$$

ce qui nous donne la représentation $f(z) = u(z) + \mathrm{i}v(z)$ , les réels $u$ et $v$ dépendant de $z$ . 

- La fonction $U: z \in \mathbb{C} \mapsto u(z) \in \mathbb{R}$ est appelée partie réelle de $f$ et est notée $\mathcal{R}\mathrm{e}(f)$ . 

- La fonction $V: z \in \mathbb{C} \mapsto v(z) \in \mathbb{R}$ est appelée partie imaginaire de $f$ et est notée $\mathcal{Im}(f)$ . 

## Exemples

1. L'application $f: z \in \mathbb{C} \mapsto z^2 \in \mathbb{C}$ admet pour partie réelle l'application $U: z \in \mathbb{C} \mapsto \mathcal{R}\mathrm{e}(z)^2 - \mathcal{I}\mathrm{m}(z)^2 \in \mathbb{R}$ et pour partie imaginaire l'application $V: z \in \mathbb{C} \mapsto 2\mathcal{R}\mathrm{e}(z)\mathcal{I}\mathrm{m}(z) \in \mathbb{R}$ . En effet, si $z = x + iy$ alors 

$$
z ^ {2} = (x + \mathrm{i} y) ^ {2} = x ^ {2} - y ^ {2} + 2 \mathrm{i} x y.
$$

2. L'application $f: z \in \mathbb{C} \mapsto z + \overline{z} \in \mathbb{C}$ admet pour partie réelle l'application $U: z \in \mathbb{C} \mapsto 2\mathsf{Re}(z) \in \mathbb{R}$ et pour partie imaginaire l'application nulle car $z + \overline{z} = 2\mathsf{Re}(z)$ . 

## Surjection, injection et bijection

On appelle image de l'application complexe f de Z dans W le sous-ensemble suivant de W : 

$$
f (Z) = \{w \in \mathbb {C}; \exists z \in Z w = f (z) \}.
$$

Plus généralement, si A désigne un sous-ensemble de Z alors l'ensemble 

$$
f (A) = \{w \in \mathbb {C}; \exists z \in A w = f (z) \}
$$

est appelé image de A par f. 

L'application complexe $f$ de $Z$ dans $W$ est une surjection si tout élément de $W$ admet au moins un antécédent par $f$ dans $Z$ , autrement dit si : 

$$
\forall w \in W \quad \exists z \in Z \quad w = f (z).
$$

De manière équivalente, la surjectivité de $f$ de $Z$ dans $W$ se traduit par la relation $f(Z)=W$ . 

L'application complexe $f$ de $Z$ dans $W$ est une injection si tout élément de $W$ admet au plus un antécédent par $f$ dans $Z$ , autrement dit si : 

$$
\forall (z, z ^ {\prime}) \in Z ^ {2} \quad (f (z) = f (z ^ {\prime}) \implies z = z ^ {\prime}).
$$

De manière équivalente, par contraposition, l'application complexe $f$ de $Z$ dans $W$ est une injection si : 

$$
\forall (z, z ^ {\prime}) \in Z ^ {2} \quad (z \neq z ^ {\prime} \implies f (z) \neq f (z ^ {\prime})).
$$

Enfin, l'application complexe $f$ de $Z$ dans $W$ est une bijection s'il s'agit à la fois d'une injection et d'une surjection. Cela signifie que tout élément de $W$ admet un unique antécédent par $f$ dans $Z$ . 

## Parité et périodicité

✗ Soit f une application de C dans C. 

- On dit que $f$ est paire si : $\forall z \in \mathbb{C}$ $f(-z) = f(z)$ . 

- On dit que $f$ est impaire si: $\forall z \in \mathbb{C} \quad f(-z) = -f(z)$ . 

✗ On dit qu'une application f de C dans C admet le complexe non nul T pour période si 

$$
\forall z \in \mathbb {C} f (z + T) = f (z).
$$

Une fonction admettant une période est dite périodique de période T. 

## Exemples

1. L'application $z \in \mathbb{C} \mapsto z + \overline{z} \in \mathbb{C}$ est impaire. 

2. Pour tout $n \in \mathbb{N}$ , l'application $z \in \mathbb{C} \mapsto z^{2n} \in \mathbb{C}$ est paire. 

3. L'application $z \in \mathbb{C} \mapsto \mathrm{i}\cos(\mathcal{I}\mathrm{m}(z)) \in \mathbb{C}$ est périodique et admet pour période $2\pi$ i. 
## Application bornée

On dit qu'une application complexe $f$ définie sur un sous-ensemble $Z$ de $\mathbb{C}$ est bornée sur $Z$ si 

$$
\exists K \in \mathbb {R} ^ {+} \quad \forall z \in Z \quad | f (z) | \leqslant K.
$$

Une application complexe $f$ définie sur un sous-ensemble $Z$ de $\mathbb{C}$ n'est pas bornée sur $Z$ si 

$$
\forall K \in \mathbb {R} ^ {+} \quad \exists z \in Z \quad | f (z) | > K.
$$

## Exemples

1. L'application $f: z \in \mathbb{C}^* \mapsto |z| / z \in \mathbb{C}$ est bornée sur $\mathbb{C}^*$ car pour tout $z \in \mathbb{C}^*$ on a $|f(z)| = 1$ . 

2. L'application $f: z \in \mathbb{C}^* \mapsto 1/z \in \mathbb{C}$ n'est pas bornée sur $\mathbb{C}^*$ car pour tout $K \in \mathbb{R}^+$ le complexe $z = \frac{1}{K + \mathrm{i}}$ est tel que $|f(z)| = |K + \mathrm{i}| > K$ . 

## 4.3.2 Quelques exemples de fonctions de la variable complexe

## Fonction racine n-ième

Soient $n \in \mathbb{N}$ avec $n \geqslant 2$ et $w \in \mathbb{C}$ . Les complexes $z$ solutions de l'équation $z^n = w$ sont les racines $n$ -ièmes de $w$ . Si $w$ est non nul, il existe $n$ solutions qui sont données par la relation (18): 

$$
z _ {k} = \sqrt [ n ]{| w |} \mathrm{e} ^ {\mathrm{i} \frac {1}{n} (\operatorname{Arg} (w) + 2 k \pi)} \quad k \in \{0, \dots , n - 1 \}.
$$

La fonction puissance $z \mapsto z^{n}$ n'est donc pas une bijection de $\mathbb{C}$ dans $\mathbb{C}$ . Par contre, la relation ci-dessus indique qu'il s'agit d'une bijection de l'ensemble $\mathcal{D}_{n} = \{z \in \mathbb{C}^{*} ; \operatorname{Arg}(z) \in] - \frac{\pi}{n}, \frac{\pi}{n}]\}$ dans $\mathbb{C}$ . 

On appelle détermination principale de la fonction racine n-ième complexe l'application : 

$$
z \in \mathbb {C} ^ {*} \longmapsto \sqrt [ n ]{| z |} \mathrm{e} ^ {\mathrm{i} \frac {1}{n} \operatorname{Arg} (z)} \in \mathcal {D} _ {n}.
$$

## Fonctions de la variable complexe et géométrie

Intéressons-nous à quelques exemples de fonctions de la variable complexe intervenant en géométrie du plan. 

Translation. L'application $\mathcal{T}: z \in \mathbb{C} \mapsto z + z_0 \in \mathbb{C}$ où $z_0$ désigne un nombre complexe fixé est une bijection appelée translation. Un point $M$ d'affixe $z$ a pour image par $\mathcal{T}$ un point $M'$ qui est le translaté de $M$ par la translation de vecteur $\tau = (\mathcal{Re}(z_0), \mathcal{Im}(z_0))$ , autrement dit un point $M'$ tel que $\mathbf{MM}' = \tau$ . 

La bijection réciproque de T est la translation $T^{-1}: z \in C \mapsto z - z_{0} \in C$ . 

Rotation. L'application $\mathcal{R}: z \in \mathbb{C} \mapsto z e^{i\alpha} \in \mathbb{C}$ où $\alpha$ désigne un nombre réel fixé est une bijection appelée rotation. Un point $M$ d'affixe $z$ a pour image par $\mathcal{R}$ un point $M'$ qui s'obtient par la rotation de centre l'origine et d'angle $\alpha$ . 

La bijection réciproque de R est la rotation $R^{-1}: z \in C \mapsto z e^{-i\alpha} \in C$ . 

Dilatation. L'application $\mathcal{D}: z \in \mathbb{C} \mapsto kz \in \mathbb{C}$ où $k$ désigne un nombre réel strictement positif fixé est une bijection appelée dilatation. Un point $M$ d'affixe $z$ a pour image par $\mathcal{D}$ un point $M'$ tel que $\mathbf{OM}' = k\mathbf{OM}$ . 

La bijection réciproque de D est la dilatation $D^{-1}: z \in C \mapsto k^{-1} z$ . 

Inversion. L'application $\mathcal{I}: z \in \mathbb{C}^* \mapsto 1/z \in \mathbb{C}^*$ est une bijection appelée inversion. Une inversion est sa propre bijection réciproque. 

Homographie. L'application $\mathcal{H}: z \in \mathbb{C} \setminus \{-\frac{d}{c}\} \mapsto \frac{az + b}{cz + d} \in \mathbb{C}^*$ où $a, b, c, d$ désignent quatre complexes tels que $ad - bc \neq 0$ est appelée homographie. 

## 4.3.3 Représentation graphique d'une fonction de la variable complexe

La représentation graphique d'une fonction complexe de la variable complexe n'est pas aisée car l'ensemble de départ et l'ensemble d'arrivée étant dans le plan complexe, pour disposer d'une représentation graphique analogue à celle que l'on connaît pour les fonctions réelle de la variable réelle, il faudrait pouvoir visualiser un espace de dimension 4. Les représentations graphiques des fonctions complexes de la variable complexe sont donc « partielles » au sens où il faut choisir les aspects à privilégier pour la fonction (partie réelle, imaginaire, module, argument...). 

Nous allons illustrer les différentes façons de représenter une fonction complexe de la variable complexe en considérant la fonction $f: z \in \mathbb{C} \mapsto z^{2} \in \mathbb{C}$ et en ayant recours à MAPLE. 

On peut représenter une fonction complexe de la variable complexe en représentant séparément la partie réelle et la partie imaginaire. On visualise ainsi la fonction par deux surfaces dans l'espace. Si on associe au complexe z le couple $(x,y)$ de $R^{2}$ formé de sa partie réelle et de sa partie imaginaire, on représente graphiquement les deux fonctions $f_{r}:(x,y)\in\mathbb{R}^{2}\mapsto\mathcal{Re}(f(x+\mathrm{i}y))$ et $f_{i}:(x,y)\in\mathbb{R}^{2}\mapsto\mathcal{Im}(f(x+\mathrm{i}y))$ . 

Dans le cas de notre exemple on a $z^{2} = (x + \mathrm{i}y)^{2} = x^{2} - y^{2} + 2\mathrm{i}xy$ et on représente simultanément $f_{r}: (x,y) \in \mathbb{R}^{2} \mapsto x^{2} - y^{2}$ et $f_{i}: (x,y) \in \mathbb{R}^{2} \mapsto 2xy$ . 

```lisp
> f:=z->z^2:
> f_r:=unapply(Re(subs(z=x+I*y,f(z))),x,y):
> f_i:=unapply(Im(subs(z=x+I*y,f(z))),x,y):
> plot3d(f_r(x,y),x=-2..2,y=-2..2,axes=framed);
> plot3d(f_i(x,y),x=-2..2,y=-2..2,axes=framed); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/33857694d734592672b8ffa174bbea995bb33adf8a5f9c9fa5bb49da59751f50.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/36e12bc669a94a6c3b753e283b2f7eeb2e0e8b09b380077c18f6d1b854f0bcac.jpg)



On peut aussi représenter une fonction complexe de la variable complexe en représentant séparément le module et l'argument. On visualise là encore la fonction par deux surfaces dans l'espace. Si on identifie un complexe $z$ au couple $(x,y)$ de $\mathbb{R}^2$ formé de sa partie réelle et de sa partie imaginaire, on représente graphiquement les deux fonctions $f_m:(x,y)\in \mathbb{R}^2\mapsto |f(x + \mathrm{i}y)|$ et $f_{a}:(x,y)\in \mathbb{R}^{2}\mapsto \operatorname {Arg}(f(x + \mathrm{i}y))$ .


Dans le cas de notre exemple on a $z^2 = |z|^2\mathrm{e}^{2\mathrm{i}\mathrm{Arg}(z)}$ et on représente simultanément $f_{m}:(x,y)\in \mathbb{R}^{2}\mapsto x^{2} + y^{2}$ et $f_{a}:(x,y)\in \mathbb{R}^{2}\mapsto 2\mathrm{Arg}(x + \mathrm{i}y)$ . 

```txt
> f_m:=unapply(abs(subs(z=x+I*y,f(z))),x,y):
> f_a:=unapply(argument(subs(z=x+I*y,f(z))),x,y):
> plot3d(f_m(x,y),x=-2..2,y=-2..2,axes=framed);
> plot3d(f_a(x,y),x=-2..2,y=-2..2,axes=framed); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/df9a280d68f92f5fe7a18b37dc60bee51282329117cbff8f8b398fa5d1257871.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/5572888dfe57beec2ea5456c188e6dbbd2a05f55cc0d7b32df339d5e34d04df4.jpg)



Sous MAPLE, la commande complexplot3d trace la représentation graphique du module $f_{m}:(x,y)\in\mathbb{R}^{2}\mapsto|f(x+iy)|$ en assignant à chaque point $(x,y,f_{m}(x,y))$ de la surface correspondant à la représentation graphique de $f_{m}$


une couleur qui est fonction de l'argument $f_{a}(x,y) = 2\mathrm{Arg}(x + \mathrm{i}y)$ . Cette commande s'utilise de la manière suivante. 

```javascript
> complexplot3d(f(z), z=-2-2*I..2+2*I, axes=framed); 
```

MAPLE dispose également de la commande conformal qui permet de visualiser l'image par f d'un maillage régulier de lignes horizontales et de lignes verticales du plan complexe. 

```javascript
> conformal(z,z=-1-I..1+I,scaling=constrained);
> conformal(z^2,z=-1-I..1+I,scaling=constrained,
    view=[-1..1,-1..1]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/68d6ce30d59a712e796a74d4c940fb8935940cdd9517f21c0216dda364141551.jpg)



4.4 Limite d'une fonction de la variable complexe


## 4.4.1 Définition de la limite

La définition de la limite pour une fonction complexe d'une variable complexe prend une forme très voisine de celle connue pour une fonction réelle d'une variable réelle, voir la définition 13.2 p. 569 du Cours de première année. Elle s'énonce de la manière suivante (on sera attentif au fait qu'ici |·| désigne le module d'un nombre complexe). 

DÉFINITION 4.10 Soient U un ouvert non vide de C et $z_{0}$ un point adhérent à U. On dit que l'application f de U dans C admet $\ell\in\mathbb{C}$ pour limite en $z_{0}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta \Longrightarrow | f (z) - \ell | \leqslant \varepsilon\right).
$$

## Interprétation

$\times$ L'application $f$ de $U$ dans $\mathbb{C}$ admet pour limite en $z_0$ le complexe $\ell$ si, pour tout réel $\varepsilon$ strictement positif, on peut trouver une boule de centre $z_0$ telle que pour tout complexe $z$ de $U$ appartenant à cette boule, la distance entre les points d'affixe $f(z)$ et $\ell$ est plus petite que $\varepsilon$ , voir la figure 5. 

✗ Une autre façon d'interpréter la définition 4.10 est la suivante : pour toute boule centrée en $\ell$ et de rayon $\varepsilon$ , on peut trouver une boule $D(z_0, \eta)$ de centre $z_0$ et de rayon $\eta$ dont les points qui appartiennent aussi à $U$ , ont tous une image par $f$ appartenant à la boule $D(\ell, \varepsilon)$ , i.e. telle que $f(D(z_0, \eta) \cap U) \subset D(\ell, \varepsilon)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/78f2c35e5fbb08e82147c1248ee8fdb7aa06856f54a8dfb414161c4d5de5b488.jpg)



Fig. 5 Interprétation graphique de la définition de la limite.


## Remarques

1. L'application $f$ de $U$ dans $\mathbb{C}$ n'admet pas de limite en $z_0$ si 

$$
\forall \ell \in \mathbb {C} \quad \exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists z \in U \quad (| z - z _ {0} | \leqslant \eta \text {   et   } | f (z) - \ell | > \varepsilon).
$$

Cette assertion est la négation de l'assertion quantifiée donnée à la définition 4.10. Elle s'interprète de la manière suivante : $f$ n'a pas de limite en $z_0$ si pour tout complexe $\ell$ , on peut trouver un réel $\varepsilon$ strictement positif tel que quel que soit le rayon $\eta$ de la boule centrée en $z_0$ , au moins un élément de cette boule possède une image par $f$ qui est distante de $\ell$ de plus que $\varepsilon$ . 

2. Dans la définition 4.10, on peut prendre des inégalités larges ou des inégalités strictes; on obtient des définitions équivalentes pour la limite en $z_0$ de $f$ . Par ailleurs, on peut étendre la notion de limite à une application $f$ définie sur un ensemble $U$ non nécessairement ouvert. 

## 3. Il résulte des relations

$$
\begin{array}{l l} & | \mathcal {R e} (f (z)) - \mathcal {R e} (\ell) | = | \mathcal {R e} (f (z) - \ell) | \leqslant | f (z) - \ell | \\ \text { et } & | \mathcal {I m} (f (z)) - \mathcal {I m} (\ell) | = | \mathcal {I m} (f (z) - \ell) | \leqslant | f (z) - \ell | \end{array}
$$

que si l'application $f$ de $U$ dans $\mathbb{C}$ admet pour limite en $z_{0}$ le complexe $\ell$ alors les applications $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ de $U$ dans $\mathbb{R}$ admettent respectivement pour limite en $z_{0}$ les réels $\mathcal{Re}(\ell)$ et $\mathcal{Im}(\ell)$ . Réciproquement, puisque 

$$
| f (z) - \ell | ^ {2} \leqslant (\mathcal {R e} (f (z)) - \mathcal {R e} (\ell)) ^ {2} + (\mathcal {I m} (f (z)) - \mathcal {I m} (\ell)) ^ {2},
$$

si les applications $\mathcal{Re}(f)$ et $\mathcal{Im}(f)$ admettent pour limites respectives en $z_0$ les réels $a$ et $b$ alors l'application $f$ admet pour limite en $z_0$ le complexe $a + \mathrm{i}b$ . 

## Exemples

1. L'application $f: z \in \mathbb{C} \mapsto z e^{i\alpha} \in \mathbb{C}$ où $\alpha$ désigne un nombre réel fixé (cette application représente une rotation d'angle $\alpha$ de centre $O$ ) admet pour limite $\ell = 0$ en $z_0 = 0$ . En effet, pour tout réel $\varepsilon$ strictement positif, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z| \leqslant \eta$ alors 

$$
| f (z) - 0 | = | z \mathrm{e} ^ {\mathrm{i} \alpha} | = | z | \leqslant \eta = \varepsilon .
$$

2. L'application $f: z \in \mathbb{C}^* \mapsto z^2 / |z| \in \mathbb{C}$ admet pour limite $\ell = 0$ en $z_0 = 0$ . En effet, pour tout réel $\varepsilon$ strictement positif, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z| \leqslant \eta$ alors 

$$
| f (z) - 0 | = \left| \frac {z ^ {2}}{| z |} \right| = | z | \leqslant \eta = \varepsilon .
$$

3. Rappelons que la fonction $\operatorname{Arg}: z \in \mathbb{C} \mapsto \operatorname{Arg}(z) \in ]-\pi, \pi]$ qui à un complexe associe son argument principal n'est pas définie en $z_0 = 0$ . Toutefois, l'application $f: z \in \mathbb{C}^* \mapsto z \operatorname{Arg}(z)$ admet pour limite 0 en $z_0 = 0$ car pour tout réel $\varepsilon$ strictement positif fixé, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon/\pi$ ) tel que si $|z| \leqslant \eta$ alors 

$$
| f (z) - 0 | = | z \operatorname{Arg} (z) | \leqslant \pi | z | \leqslant \pi \eta = \varepsilon .
$$

Exercice 4.2 En utilisant la définition 4.10, montrer que : 

1 - l'application $z \in \mathbb{C} \mapsto \mathcal{Re}(z)$ admet pour limite $\mathcal{Re}(z_0)$ en $z_0 \in \mathbb{C}$ ; 

2 - l'application $z \in \mathbb{C} \mapsto \mathcal{Im}(z)$ admet pour limite $\mathcal{Im}(z_0)$ en $z_0 \in \mathbb{C}$ ; 

3 - l'application $z \in \mathbb{C} \mapsto \overline{z}$ admet pour limite $\overline{z_0}$ en $z_0 \in \mathbb{C}$ ; 

4 - l'application $z \in \mathbb{C} \mapsto |z|$ admet pour limite $|z_0|$ en $z_0 \in \mathbb{C}$ . 

PROPOSITION 4.2 Soient U un ouvert non vide de C et $z_{0}$ un point adhérent à U. Si l'application f de U dans C admet une limite en $z_{0}$ alors cette limite est unique. 

Démonstration Raisonnons par l'absurde et supposons que l'application $f$ admette en $z_0$ deux limites $\ell_1$ et $\ell_2$ distinctes. D'après la définition 4.10 considérée avec $\varepsilon = \frac{1}{3} |\ell_1 - \ell_2|$ , on a d'une part, 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {1} \Longrightarrow | f (z) - \ell_ {1} | \leqslant \frac {1}{3} | \ell_ {1} - \ell_ {2} |\right)
$$

et d'autre part, 

$$
\exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {2} \Longrightarrow | f (z) - \ell_ {2} | \leqslant \frac {1}{3} | \ell_ {1} - \ell_ {2} |\right).
$$

Notons $\eta = \min(\eta_1, \eta_2)$ ; en utilisant la première inégalité triangulaire, on obtient pour tout $z \in B(z_0, \eta) \cap U$ : 

$$
\left| \ell_ {1} - \ell_ {2} \right| \leqslant \left| f (z) - \ell_ {1} \right| + \left| f (z) - \ell_ {2} \right| \leqslant \frac {2}{3} \left| \ell_ {1} - \ell_ {2} \right|.
$$

La relation $|\ell_1 - \ell_2| \leqslant \frac{2}{3} |\ell_1 - \ell_2|$ est impossible si $\ell_1 \neq \ell_2$ . On aboutit à une contradiction. Cela signifie que l'hypothèse de deux limites distinctes pour $f$ en $z_0$ est absurde. On a ainsi démontré que si l'application $f$ admettait une limite en $z_0$ alors celle-ci était nécessairement unique. 

La limite (lorsqu'elle existe) d'une application complexe $f$ , définie sur un ouvert $U$ de $\mathbb{C}$ , en $z_{0} \in \overline{U}$ étant unique, on peut introduire un symbole pour désigner cette limite. Comme dans le cas des fonctions de la variable réelle, on désigne par 

$$
\lim_{\substack{z\to z_{0}\\ z\in U}}f(z)
$$

la limite de l'application $f$ en $z_0 \in \overline{U}$ . Lorsqu'il n'y a pas d'ambiguïté possible sur l'ensemble de départ de l'application $f$ , on écrit plus simplement $\lim_{z \to z_0} f(z)$ . 

Remarque Il résulte de la définition 4.10 que 

$$
\lim _ {z \to z _ {0}} f (z) = \ell \quad \Longleftrightarrow \quad \lim _ {w \to 0} f (z _ {0} + w) = \ell ,
$$

et, selon les situations, il peut être plus avantageux de privilégier l'une ou l'autre des deux formes. 

## 4.4.2 Étude de la limite

Contrairement au cas des fonctions réelles de la variable réelle, nous allons voir que dans le cas des fonctions complexes de la variable complexe, il est en général beaucoup plus facile (d'un point de vue pratique) de montrer qu'une fonction n'a pas de limite en un point que de montrer qu'elle en a une. 

## Un moyen pratique d'établir qu'une fonction n'a pas de limite

Soient $f$ une application complexe définie sur un ouvert $U$ de $\mathbb{C}$ admettant pour limite en $z_{0} \in \overline{U}$ le complexe $\ell$ et $\gamma$ un arc géométrique de classe $\mathcal{C}^{1}$ représenté par un arc paramétré $\phi \in \mathcal{C}^{1}(I, \mathbb{C})$ . Supposons que le support de $\gamma$ contienne le point d'affixe $z_{0}$ et que $z_{0} = \phi(t_{0})$ pour un certain $t_{0}$ appartenant à $I$ . Pour tout $z \in \gamma$ , il existe $t \in I$ tel que $z = \phi(t)$ et on a : 

$$
| z - z _ {0} | = | \phi (t) - \phi (t _ {0}) | = \sqrt {\mathcal {R e} (\phi (t) - \phi (t _ {0})) ^ {2} + \mathcal {I m} (\phi (t) - \phi (t _ {0})) ^ {2}}.
$$

Or $|\mathcal{R}\mathrm{e}(\phi(t)-\phi(t_0)| \leqslant |\phi(t)-\phi(t_0)|, |\mathcal{I}\mathrm{m}(\phi(t)-\phi(t_0))| \leqslant |\phi(t)-\phi(t_0)|$ et par l'inégalité des accroissements finis (théorème 4.1 p. 163), 

$$
| \phi (t) - \phi (t _ {0}) | \leqslant M | t - t _ {0} |
$$

où $M = \sup_{s \in I} |\phi'(s)|$ . On a par conséquent: $|z - z_0| \leqslant \sqrt{2}M |t - t_0|$ . 

Pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ , il existe $\eta\in\mathbb{R}_{+}^{*}$ tel que, pour tout $z\in U$ , 

$$
| z - z _ {0} | \leqslant \eta \quad \Longrightarrow \quad | f (z) - \ell | \leqslant \varepsilon .
$$

On en déduit que pour tout $t \in I$ , 

$$
\left(\phi (t) \in U \text {   et   } | t - t _ {0} | \leqslant \frac {\eta}{\sqrt {2} M}\right) \quad \Longrightarrow \quad | f (\phi (t)) - \ell | \leqslant \varepsilon .
$$

Cela signifie que si $f$ admet pour limite le complexe $\ell$ en $z_{0}$ alors nécessairement la limite de $f \circ \phi$ en $t_{0}$ est égale à $\ell$ . 

On dispose ainsi d'un moyen pratique de montrer qu'une fonction $f$ de la variable complexe n'a pas de limite en $z_{0}$ . 

1. On peut chercher un arc géométrique de paramétrisation $\phi$ ayant $z_0$ dans son support (i.e. tel qu'il existe $t_0 \in \mathbb{R}$ pour lequel $z_0 = \phi(t_0)$ ) tel que la fonction $f \circ \phi$ n'ait pas de limite en $t_0$ . 

2. On peut chercher deux arcs géométriques distincts de paramétrisations respectives $\phi$ et $\psi$ ayant $z_0$ dans leurs supports ( $\exists t_0 \in \mathbb{R}$ $z_0 = \phi(t_0)$ et $\exists s_0 \in \mathbb{R}$ $z_0 = \psi(s_0)$ ) tels que la limite de la fonction $f \circ \phi$ en $t_0$ et la limite de la fonction $f \circ \psi$ en $s_0$ soient distinctes. 

## Exemples

1. L'application $f: z \in \mathbb{C}^{*} \mapsto \operatorname{Arg}(z)$ n'a pas de limite en 0. Considérons l'arc géométrique dont le support est l'axe des imaginaires et dont une paramétrisation est $\phi: t \in \mathbb{R} \mapsto it \in \mathbb{C}$ . L'application $f \circ \phi: t \in \mathbb{R}^{*} \mapsto \operatorname{Arg}(it)$ n'a pas de limite en $t_{0} = 0$ , $\operatorname{car}(f \circ \phi)(t) = -\frac{\pi}{2}$ pour $t < 0$ et $(f \circ \phi)(t) = \frac{\pi}{2}$ pour $t > 0$ . On en déduit que $f$ n'a pas de limite en $z_{0} = \phi(t_{0}) = 0$ . 

2. Intéressons-nous à la limite en 0 de l'application $f: z \in \mathbb{C}^{*} \mapsto \frac{\mathcal{R}\mathrm{e}(z)\mathcal{I}\mathrm{m}(z)}{|z|^{2}}$ . Considérons un premier arc géométrique dont le support est l'axe des réels et dont une paramétrisation est $\phi_{1}: t \in \mathbb{R} \mapsto t \in \mathbb{C}$ . L'application $f \circ \phi_{1}: t \in \mathbb{R}^{*} \mapsto 0$ admet pour limite 0 en $t_{0} = 0$ . Considérons un second arc géométrique dont le support est la première bissectrice et dont une paramétrisation est $\phi_{2}: s \in \mathbb{R} \mapsto s + is \in \mathbb{C}$ . L'application $f \circ \phi_{2}: s \in \mathbb{R}^{*} \mapsto \frac{1}{2}$ admet pour limite $\frac{1}{2}$ en $s_{0} = 0$ . On en conclut que $f$ n'a pas de limite en 0. 

Remarque D'un point de vue pratique, lorsque l'on souhaite montrer par cette méthode qu'une application n'a pas de limite en $z_{0}$ , il est commode et souvent suffisant de considérer simultanément tous les arcs géométriques qui sont des droites passant par $z_{0}$ . Ces arcs admettent pour paramétrisation l'application $\phi: t \in \mathbb{R} \mapsto z_{0} + t e^{i\theta}$ avec $\theta$ fixé dans $[0, 2\pi[$ . En utilisant cette méthode, on montre aisément que l'application $f: z \in \mathbb{C}^{*} \mapsto z^{2}/|z|^{2}$ n'a pas de limite en 0. Si l'on considère les droites passant par l'origine de paramétrisation $\phi: t \in \mathbb{R} \mapsto t e^{i\theta}$ , on obtient 

$$
f (\phi (t)) = \frac {t ^ {2} \mathrm{e} ^ {2 \mathrm{i} \theta}}{| t | ^ {2}} = \mathrm{e} ^ {2 \mathrm{i} \theta}.
$$

La limite de cette quantité lorsque t tend vers 0 vaut $e^{2i\theta}$ et dépend par conséquent de l'arc paramétré choisi. 

Exercice 4.3 Soit $z_0 \in \mathbb{C}$ ; montrer que $f: z \in \mathbb{C} \setminus \{z_0\} \mapsto \frac{|z| - |z_0|}{z - z_0}$ n'a pas de limite en $z_0$ . 

## Comment établir qu'une fonction a une limite

Reprenons la définition : une application complexe $f$ de $U$ dans $\mathbb{C}$ admet pour limite $\ell\in\mathbb{C}$ en $z_{0}\in\overline{U}$ si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad (| z - z _ {0} | \leqslant \eta \implies | f (z) - \ell | \leqslant \varepsilon).
$$

Ainsi, pour montrer que $f$ admet $\ell$ pour limite en $z_{0}$ , il faut et il suffit de montrer que l'application $g: z \in U \mapsto |f(z) - \ell| \in \mathbb{R}^{+}$ admet pour limite 0 en $z_{0}$ . 

Il résulte du théorème d'encadrement que si $h$ est une application définie au voisinage de $z_0$ qui admet 0 pour limite en $z_0$ et telle qu'au voisinage de $z_0$ on ait $0 \leqslant g(z) \leqslant h(z)$ alors $g$ admet pour limite 0 en $z_0$ (et $f$ admet pour limite $\ell$ ). 

D'un point de vue pratique on peut donc procéder ainsi pour établir qu'une fonction $f$ a une limite en $z_{0}$ . 

1. On cherche la valeur de $\ell$ en considérant un arc géométrique ayant $z_0$ dans son support et on étudie la limite de $f$ en restriction à cet arc. 

2. On majore au voisinage de $z_{0}$ la fonction à valeurs réelles $g: z \mapsto |f(z) - \ell|$ par une fonction dont on sait que la limite en $z_{0}$ est 0. 

Illustrons la méthode sur un exemple. 

Exemple Étudions la limite en $z_{0}=\mathrm{i}$ de l'application 

$$
f: z \in \mathbb {C} \setminus \{- \mathrm{i}, \mathrm{i} \} \longmapsto \frac {(| z | - 1) ^ {2}}{z ^ {2} + 1}.
$$

En considérant l'arc géométrique formé par l'axe des imaginaires et en étudiant la limite de $f$ en i en restriction à cet arc, on obtient que si la limite existe sa valeur est nécessairement 0. Pour tout $z \in \mathbb{C} \setminus \{i, -i\}$ on a 

$$
g (z) = | f (z) - 0 | = \left| \frac {(| z | - 1) ^ {2}}{z ^ {2} + 1} \right| = \frac {| | z | - 1 | ^ {2}}{| z ^ {2} + 1 |}.
$$

Or $z^2 + 1 = (z - \mathrm{i})(z + \mathrm{i})$ et d'après la seconde inégalité triangulaire $^{(19)}$ on a : $||z| - 1| = ||z| - |\mathrm{i}|| \leqslant |z - \mathrm{i}|$ . On en déduit que 

$$
| g (z) | \leqslant \frac {| z - \mathrm{i} | ^ {2}}{| (z - \mathrm{i}) (z + \mathrm{i}) |} = \frac {| z - \mathrm{i} |}{| z + \mathrm{i} |}.
$$

La fonction $h: z \mapsto |z - i|/|z + i|$ admet pour limite 0 en i donc la limite en i de f est 0. 

## 4.4.3 Propriétés de la limite

PROPOSITION 4.3 Soient U un ouvert non vide de C et $z_0$ un point adhérent à U. Si l'application f de U dans C admet une limite en $z_0$ alors il existe un voisinage de $z_0$ sur lequel f est bornée. 

Démonstration Supposons que $f$ admette le complexe $\ell$ pour limite en $z_{0}$ . D'après la définition 4.10 considérée avec $\varepsilon = 1$ , il existe un réel strictement positif $\eta_{1}$ tel que pour tout $z \in U$ , 

$$
\left| z - z _ {0} \right| \leqslant \eta_ {1} \Longrightarrow | f (z) - \ell | \leqslant 1.
$$

On en déduit, en utilisant l'inégalité triangulaire, que pour $z \in B(z_0, \eta) \cap U$ on a 

$$
| f (z) | = | f (z) - \ell + \ell | \leqslant | f (z) - \ell | + | \ell | \leqslant 1 + | \ell |.
$$

L'application f est donc bornée sur $B(z_{0},\eta)\cap U$ . 

La proposition 4.3 peut être utilisée afin de montrer qu'une application n'a pas de limite. En effet, il résulte de la proposition 4.3, par contraposition, que s'il n'existe pas de voisinage de $z_0$ sur lequel l'application $f$ de $U$ dans $\mathbb{C}$ est bornée alors elle n'admet pas de limite en $z_0$ . Autrement dit, si 

$$
\forall r \in \mathbb {R} _ {+} ^ {*} \quad \forall M \in \mathbb {R} ^ {+} \quad \exists z \in U \cap D (z _ {0}, r) \quad | f (z) | > M,
$$

alors $f$ n'admet pas de limite en $z_{0}$ . 

Exemple L'application $f: z \in \mathbb{C}^{*} \mapsto 1/z$ n'est bornée sur aucun voisinage de $z_{0} = 0$ puisque pour tout $r \in \mathbb{R}_{+}^{*}$ et pour tout $M \in \mathbb{R}^{+}$ , le complexe $z = \frac{1}{2} \min\left(\frac{1}{M}, r\right)$ vérifie $z \in D(0, r)$ et $|f(z)| > M$ . On en déduit que $f$ n'a pas de limite en 0. 

PROPOSITION 4.4 Soient U un ouvert non vide de C et $z_{0}$ un point adhérent à U. L'application f de U dans C admet pour limite en $z_{0}$ le complexe $\ell$ si et seulement si pour toute suite complexe $(u_{n})_{n}$ d'éléments de U convergeant vers $z_{0}$ la suite de terme général $f(u_{n})$ converge vers $\ell$ . 

Démonstration $\triangleright$ Supposons que $f$ admette pour limite $\ell$ en $z_0$ et considérons une suite $(u_n)_n$ convergeant vers $z_0$ et un réel strictement positif $\varepsilon$ . Puisque $f$ admet pour limite $\ell$ en $z_0$ , d'après la définition 4.10, 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta \Longrightarrow | f (z) - \ell | \leqslant \varepsilon\right)
$$

et puisque $^{(20)}$ la suite $(u_{n})_{n}$ converge vers $z_{0}$ 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | u _ {n} - z _ {0} | \leqslant \eta).
$$

Pour $n \geqslant N$ on a $|u_n - z_0| \leqslant \eta$ et par conséquent $|f(u_n) - \ell| \leqslant \varepsilon$ . Ainsi, 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | f (u _ {n}) - \ell | \leqslant \varepsilon),
$$

autrement dit la suite de terme général $f(u_{n})$ converge vers $\ell$ . 

$\triangleright$ Pour montrer la réciproque, raisonnons par l'absurde. Supposons que pour toute suite $(u_n)_n$ convergeant vers $z_0$ la suite de terme général $f(u_n)$ converge vers $\ell$ et que $f$ n'admette pas pour limite $\ell$ en $z_0$ et montrons que l'on aboutit à une contradiction. La négation de l'assertion « $f$ admet pour limite $\ell$ en $z_0$ » s'écrit : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall \eta \in \mathbb {R} _ {+} ^ {*} \quad \exists \zeta_ {\eta} \in U \quad \left(| \zeta_ {\eta} - z _ {0} | \leqslant \eta \text {et} | f (\zeta_ {\eta}) - \ell | > \varepsilon\right).
$$

Pour cette valeur de $\varepsilon$ , en prenant pour $\eta$ des valeurs de la forme $1/n$ où $n \in \mathbb{N}^*$ , on obtient : 

$$
\forall n \in \mathbb {N} \quad \exists \zeta_ {n} \in U \quad \left(\left| \zeta_ {n} - z _ {0} \right| \leqslant \frac {1}{n} \quad \text { et } \quad | f (\zeta_ {n}) - \ell | > \varepsilon\right).\tag{1}
$$

On déduit de la condition $|\zeta_n - z_0| \leqslant \frac{1}{n}$ que la suite $(\zeta_n)_n$ converge vers $z_0$ . On déduit alors de l'assertion (1) en prenant $n = N$ l'assertion suivante : 

$$
\exists \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \forall N \in \mathbb {N} \quad \exists n \in \mathbb {N} \quad (n \geqslant N \quad \text { et } \quad | f (\zeta_ {n}) - \ell | > \varepsilon).
$$

Cette assertion constitue la négation $^{(21)}$ de l’assertion quantifiée exprimant que la suite de terme général $f(\zeta_{n})$ converge vers $\ell$ . On dispose donc d’une suite $(\zeta_{n})_{n}$ qui converge vers $z_{0}$ mais pour laquelle la suite de terme général $f(\zeta_{n})$ ne converge pas vers $\ell$ . C’est en contradiction avec nos hypothèses. 

Remarque Il est difficile en pratique d'utiliser la proposition 4.4 pour établir qu'une application donnée a une limite en un point $z_0$ ; cela nécessiterait de considérer toutes les suites complexes convergeant vers $z_0$ et il y en a beaucoup! Par contre, la proposition 4.4 fournit un moyen pratique pour montrer qu'une application donnée n'a pas de limite en un point $z_0$ . Il suffit d'exhiber deux suites $(u_n)_n$ et $(v_n)_n$ convergeant toutes deux vers $z_0$ mais pour lesquelles les deux suites de terme général $f(u_n)$ et $f(v_n)$ convergent vers deux limites distinctes. De la même manière, si on trouve une suite $(u_n)_n$ qui converge vers $z_0$ mais pour laquelle la suite de terme général $f(u_n)$ diverge, on peut conclure que $f$ n'a pas de limite en $z_0$ . 

Les exemples suivants viennent illustrer cette remarque. 

## Exemples

1. Montrons en utilisant la proposition 4.4 que quel que soit le complexe $z_0$ l'application 

$$
f: z \in \mathbb {C} \setminus \{z _ {0} \} \longmapsto \frac {\mathcal {I m} (z) - \mathcal {I m} (z _ {0})}{z - z _ {0}}
$$

n'a pas de limite en $z_{0}$ . Considérons la suite $(u_{n})_{n}$ de terme général $u_{n} = z_{0} + \frac{\mathrm{i}}{n}$ . Cette suite converge vers $z_{0}$ et on a pour tout $n \in \mathbb{N}^{*}$ , 

$$
f (u _ {n}) = \frac {\mathcal {I m} (u _ {n}) - \mathcal {I m} (z _ {0})}{u _ {n} - z _ {0}} = - \mathrm{i}.
$$

Par conséquent la suite de terme général $f(u_n)$ converge vers -i. 

Considérons à présent la suite $(v_{n})_{n}$ de terme général $v_{n}=z_{0}+\frac{1}{n}$ . Cette suite converge vers $z_{0}$ et on a pour tout $n\in N^{*}$ , 

$$
f (v _ {n}) = \frac {\mathcal {I m} (v _ {n}) - \mathcal {I m} (z _ {0})}{v _ {n} - z _ {0}} = 0.
$$

Par conséquent, la suite de terme général $f(v_n)$ converge vers 0. On peut affirmer d'après la proposition 4.4 que $f$ n'a pas de limite en $z_0$ . 

2. Montrons que quel que soit le complexe $z_0$ l'application 

$$
f: z \in \mathbb {C} \setminus \{z _ {0} \} \longmapsto \frac {\overline {{z}} - \overline {{z _ {0}}}}{z - z _ {0}}
$$

n'a pas de limite en $z_{0}$ . Considérons la suite $(u_{n})_{n}$ de terme général $u_{n} = \frac{1}{n}\mathrm{e}^{\mathrm{i}n} + z_{0}$ . Cette suite converge vers $z_{0}$ et pour tout $n\in \mathbb{N}^{*}$ on a, 

$$
f (u _ {n}) = \frac {\overline {{{{u _ {n}}}}} - \overline {{{{z _ {0}}}}}}{u _ {n} - z _ {0}} = \mathrm{e} ^ {- 2 \mathrm{i} n}.
$$

Comme $e^{-2in} = \cos(2n) - i\sin(2n)$ n'a pas de limite quand n tend vers $+\infty$ , la suite de terme général $f(u_n)$ diverge. On en déduit que f n'a pas de limite en $z_0$ . 

PROPOSITION 4.5 (Propriétés algébriques)
Soient U un ouvert non vide de C et $z_{0}$ un point adhérent à U. Soient f et g deux applications de U dans C telles que f ait pour limite $\ell$ en $z_{0}$ et g ait pour limite $\ell'$ en $z_{0}$ . On a les propriétés suivantes :
1. $\lim_{z\to z_{0}}|f(z)|=|\ell|$ ;
2. $\forall\lambda\in\mathbb{C}\quad\lim_{z\to z_{0}}(\lambda\cdot f)(z)=\lambda\ell;$ 3. $\lim_{z\to z_{0}}(f+g)(z)=\ell+\ell';$ 4. $\lim_{z\to z_{0}}(f\times g)(z)=\ell\ell';$ 5. si de plus on suppose que $\ell'\neq0$ alors $\lim_{z\to z_{0}}\frac{f}{g}(z)=\frac{\ell}{\ell'}$ . 

Démonstration $\triangleq$ Supposons que $f$ admette pour limite en $z_0$ le complexe $\ell$ ; on a alors 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {\varepsilon} \implies | f (z) - \ell | \leqslant \varepsilon\right).\tag{2}
$$

D'après la seconde inégalité triangulaire, on a $||f(z)| - |\ell|| \leqslant |f(z) - \ell|$ . On déduit alors de (2) que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad (| z - z _ {0} | \leqslant \eta_ {\varepsilon} \implies | | f (z) | - | \ell | | \leqslant \varepsilon).
$$

Autrement dit l'application $|f|$ admet pour limite en $z_0$ le réel $|\ell|$ . 

$\triangleright$ Supposons que $f$ admette pour limite $\ell$ en $z_0$ et montrons que pour tout $\lambda \in \mathbb{C}$ , l'application $\lambda \cdot f$ admet pour limite $\lambda \ell$ en $z_0$ , i.e. montrons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad (| z - z _ {0} | \leqslant \eta \Longrightarrow | \lambda f (z) - \lambda \ell | \leqslant \varepsilon).\tag{3}
$$

Si $\lambda = 0$ alors $|\lambda f(z) - \lambda \ell| = 0 \leqslant \varepsilon$ pour tout $\varepsilon \in \mathbb{R}_+^*$ et l'assertion (3) est évidente. Si $\lambda \in \mathbb{C}^*$ , alors pour tout $\varepsilon \in \mathbb{R}_+^*$ , on a d'après l'assertion (2) 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \big (| z - z _ {0} | \leqslant \eta \implies | f (z) - \ell | \leqslant \frac {1}{\lambda} \varepsilon \big).
$$

Comme $|\lambda f(z) - \lambda \ell| = |\lambda||f(z) - \ell|$ , on en déduit que pour tout $z \in U$ avec $|z - z_0| \leqslant \eta$ on a $|\lambda f(z) - \lambda \ell| \leqslant \varepsilon$ et l'assertion (3) est vraie. 

$\triangleright$ Intéressons-nous à la troisième assertion. Soit $\varepsilon \in \mathbb{R}_{+}^{*}$ fixé; puisque $f$ admet pour limite $\ell$ en $z_{0}$ et que $g$ admet pour limite $\ell'$ en $z_{0}$ , on a 

$$
\exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {1} \implies | g (z) - \ell^ {\prime} | \leqslant \frac {1}{2} \varepsilon\right),
$$

et 

$$
\exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad (| z - z _ {0} | \leqslant \eta_ {2} \implies | f (z) - \ell | \leqslant \frac {1}{2} \varepsilon).
$$

Pour $z \in \overline{D}(z_0, \eta_1)$ on a $|f(z) - \ell| \leqslant \frac{1}{2}\varepsilon$ et pour $z \in \overline{D}(z_0, \eta_2)$ on a $|g(z) - \ell'| \leqslant \frac{1}{2}\varepsilon$ . Ainsi pour tout réel $z \in U$ tel que $|z - z_0| \leqslant \min\{\eta_1, \eta_2\}$ on a 

$$
\left| (f (z) + g (z)) - (\ell + \ell^ {\prime}) \right| \leqslant \left| f (z) - \ell \right| + \left| g (z) - \ell^ {\prime} \right| \leqslant \frac {1}{2} \varepsilon + \frac {1}{2} \varepsilon = \varepsilon .
$$

On en conclut que si $f$ admet pour limite $\ell$ en $z_0$ et $g$ admet pour limite $\ell'$ en $z_0$ , alors $f + g$ admet pour limite $\ell + \ell'$ en $z_0$ . 

$\triangleright$ Les deux dernières assertions plus longues à établir sont admises. 

PROPOSITION 4.6 (Limite de la composée de 2 applications)
Soient U un ouvert non vide de C et $z_{0}$ un point adhérent à U. On considère une application f de U dans C, un ouvert V de C tel que $f(U) \subset V$ et une application g de V dans C. 

Si f admet pour limite $\omega_0$ en $z_0$ et si g admet pour limite $\ell$ en $\omega_0$ alors $g \circ f$ admet pour limite $\ell$ en $z_0$ . 

Démonstration Supposons que $f$ admette pour limite $\omega_{0}$ en $z_{0}$ , i.e. que 

$$
\forall \varepsilon_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {1} \Longrightarrow | f (z) - \omega_ {0} | \leqslant \varepsilon_ {1}\right).\tag{4}
$$

et supposons que g admette pour limite $\ell$ en $\omega_{0}$ , i.e. que 

$$
\forall \varepsilon_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall \omega \in V \quad \left(| \omega - \omega_ {0} | \leqslant \eta_ {2} \Longrightarrow | g (\omega) - \ell | \leqslant \varepsilon_ {2}\right).\tag{5}
$$

Pour montrer que $g \circ f$ admet pour limite $\ell$ en $z_0$ , il faut montrer que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta \Longrightarrow | g (f (z)) - \ell | \leqslant \varepsilon\right).\tag{6}
$$

Soit $\varepsilon$ un réel strictement positif fixé, $z$ un élément de $U$ et $\omega = f(z)$ un élément de $V$ . D'après (5) considérée avec $\varepsilon_2 = \varepsilon$ , il existe $\eta_2 \in \mathbb{R}_+^*$ tel que si $|\omega - \omega_0| = |f(z) - \omega_0| \leqslant \eta_2$ alors $|g(\omega) - \ell| = |g(f(z)) - \ell| \leqslant \varepsilon$ . D'après l'assertion (4) considérée avec $\varepsilon_1 = \eta_2$ , il existe $\eta_1 \in \mathbb{R}_+^*$ tel que si $|z - z_0| \leqslant \eta_1$ alors $|f(z) - \omega_0| \leqslant \eta_2$ . On en déduit que si $z \in U$ est tel que $|z - z_0| \leqslant \eta_1$ alors $|g(f(z)) - \ell| \leqslant \varepsilon$ . L'assertion (6) est démontrée. 

Il a été établi à l'exercice 4.2 que 

1. l'application $g_1: z \in \mathbb{C} \mapsto \mathcal{Re}(z)$ admet pour limite en $\ell$ le complexe $\mathcal{Re}(\ell)$ ; 

2. l'application $g_2: z \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(z)$ admet pour limite en $\ell$ le complexe $\mathcal{I}\mathrm{m}(\ell)$ ; 

3. l'application $g_{3}: z \in C \mapsto \overline{z}$ admet pour limite en $\ell$ le complexe $\overline{\ell}$ ; 

4. l'application $g_{4}: z \in C \mapsto |z|$ admet pour limite en $\ell$ le complexe $|\ell|$ . 

On déduit donc de la proposition 4.6 le résultat suivant. 

COROLLAIRE 4.1 Soient $U$ un ouvert de $\mathbb{C}$ , $z_{0}$ un point adhérent à $U$ et $f$ une application de $U$ dans $\mathbb{C}$ admettant pour limite en $z_{0}$ le complexe $\ell$ . On a les propriétés suivantes : 

1. $\lim_{z\to z_0}\mathcal{Re}(f(z)) = \mathcal{Re}(\ell)$ ; 

2. $\lim_{z\to z_0}\mathcal{I}m(f(z)) = \mathcal{I}m(\ell)$ ; 

3. $\lim_{z\to z_0}\overline{f(z)} = \overline{\ell};$ 

4. $\lim_{z\to z_{0}}|f(z)|=|\ell|$ . 

## 4.5 Continuité d'une fonction de la variable complexe

## 4.5.1 Définitions et premières propriétés

DÉFINITION 4.11 Soient U un ouvert non vide de C, f une application de U dans C et $z_{0}$ un élément de U.

✗ On dit que f est continue en $z_{0}$ si f admet pour limite $f(z_{0})$ en $z_{0}$ , i.e. si: $\forall \varepsilon \in R_{+}^{*} \quad \exists \eta \in R_{+}^{*} \quad \forall z \in U \quad (|z - z_{0}| \leqslant \eta \Longrightarrow |f(z) - f(z_{0})| \leqslant \varepsilon).$ (7)

✗ On dit que f est continue sur U si f est continue en $z_{0}$ pour tout $z_{0} \in U$ . 

On note $\mathcal{C}^0 (U,\mathbb{C})$ l'ensemble des applications de $U$ dans $\mathbb{C}$ continues sur $U$ . 

## Exemples

1. Toute application $f$ constante sur $\mathbb{C}$ est continue sur $\mathbb{C}$ puisque pour tous complexes $z$ et $z_0$ , on a $|f(z) - f(z_0)| = 0 \leqslant \varepsilon$ pour tout $\varepsilon \in \mathbb{R}_+^*$ . 

2. L'application identité est continue sur $\mathbb{C}$ puisque pour tous $z_0 \in \mathbb{C}$ et $\varepsilon \in \mathbb{R}_+^*$ , il existe $\eta \in \mathbb{R}_+^*$ (par exemple la valeur $\eta = \varepsilon$ convient) tel que pour tout $z \in \mathbb{C}$ tel que $|z - z_0| \leqslant \eta$ on ait $|f(z) - f(z_0)| = |z - z_0| = \eta \leqslant \varepsilon$ . 

3. Montrons que l'application $f: z \in \mathbb{C} \mapsto z^2$ est continue sur $\mathbb{C}$ . Pour tous complexes $z$ et $z_0$ , on a 

$$
| f (z) - f (z _ {0}) | = | z ^ {2} - z _ {0} ^ {2} | = | z - z _ {0} | \times | z + z _ {0} |.
$$

Comme $|z + z_0| \leqslant 2|z_0| + |z + z_0|$ , pour que la condition $|z - z_0| \leqslant \eta$ implique que $|f(z) - f(z_0)| \leqslant \varepsilon$ pour tout $\varepsilon \in \mathbb{R}_+^*$ , il suffit de choisir $\eta \in \mathbb{R}_+^*$ tel que $\eta(2|z_0| + \eta) \leqslant \varepsilon$ c'est-à-dire $\eta \leqslant \sqrt{|z_0|^2 + \varepsilon} - |z_0|$ . 

4. Les applications $z \in \mathbb{C} \mapsto \mathcal{R}\mathrm{e}(z)$ , $z \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(z)$ , $z \in \mathbb{C} \mapsto |z|$ et $z \in \mathbb{C} \mapsto \overline{z}$ sont continues sur $\mathbb{C}$ , voir l'exercice 4.2. 

## DÉFINITION 4.12 (Prolongement par continuité)

Soient $U$ un ouvert non vide de $\mathbb{C}$ , $z_{0}$ un élément de $U$ et $f$ une application de $U\setminus\{z_{0}\}$ dans $\mathbb{C}$ continue. Si $f$ admet pour limite en $z_{0}$ le complexe $\ell$ , alors l'application $\widetilde{f}$ définie sur $U$ par 

$$
\widetilde {f} (z) = \left\{ \begin{array}{l l} f (z) & s i z \in U \setminus \{z _ {0} \} \\ \ell & s i z = z _ {0} \end{array} \right.
$$

est une application continue sur U appelée prolongement par continuité de l'application f en $z_{0}$ . 

Exemple Nous établirons ultérieurement que $f: z \in \mathbb{C}^{*} \mapsto z^{2}/|z|$ est une application continue sur $\mathbb{C}^{*}$ . Nous avons montré p. 180 qu'elle admet pour limite 0 en 0. Elle est donc est prolongable par continuité en 0 et admet pour prolongement par continuité l'application : 

$$
\widetilde {f}: z \in \mathbb {C} \longmapsto \left\{ \begin{array}{l l} z ^ {2} / | z | & \text { si } z \neq 0 \\ 0 & \text { si } z = 0 \end{array} \right..
$$

Remarque Il est fréquent de confondre au niveau des notations l'application f et son prolongement par continuité en notant également f ce dernier. 

On a le résultat suivant qui découle de la proposition 4.3. 

PROPOSITION 4.7 Soient U un ouvert non vide de C, f une application de U dans C et $z_{0}$ un élément de U. Si f est continue en $z_{0}$ alors il existe un voisinage de $z_{0}$ sur lequel f est bornée. 

## Exemples

1. L'application $z \in \mathbb{C}^* \mapsto 1/z \in \mathbb{C}$ n'est pas continue en 0 car elle n'est pas bornée en 0, voir p. 184. 

2. L'application $z \in \mathbb{C}^* \mapsto |z| / z \in \mathbb{C}$ est bornée sur $\mathbb{R}$ , voir p. 175, mais elle n'est pas continue en 0 car elle n'a pas de limite en 0, voir l'exercice 4.3 p. 183. 

PROPOSITION 4.8 Soient $U$ un ensemble ouvert non vide de $\mathbb{C}$ , $f$ une application de $U$ dans $\mathbb{C}$ et $z_0$ un élément de $U$ . Si $f$ est continue en $z_0$ et si $f(z_0) \neq 0$ alors il existe un voisinage de $z_0$ sur lequel $f$ ne s'annule pas. 

Démonstration L'application $f$ est continue en $z_0$ donc, d'après la définition 4.11, 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \big (| z - z _ {0} | \leqslant \eta \implies | f (z) - f (z _ {0}) | \leqslant \varepsilon \big).
$$

Prenons $\varepsilon = \frac{1}{2} |f(z_0)|$ . On a $\varepsilon > 0$ car $f(z_0) \neq 0$ et il existe $\eta \in \mathbb{R}_+^*$ tel que: 

$$
\forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta \implies | f (z) - f (z _ {0}) | \leqslant \frac {1}{2} | f (z _ {0}) |\right).
$$

L'ensemble $\mathcal{V}=U\cap D(z_{0},\eta)$ est un voisinage de $z_{0}$ et pour $z\in\mathcal{V}$ , on obtient en utilisant la seconde inégalité triangulaire: 

$$
\left| f (z _ {0}) \right| - \left| f (z) \right| \leqslant \left| \left| f (z _ {0}) \right| - \left| f (z) \right| \right| \leqslant \left| f (z _ {0}) - f (z) \right| \leqslant \frac {1}{2} | f (z _ {0}) |.
$$

On en déduit que pour $z \in \mathcal{V}$ on a $|f(z)| \geqslant \frac{1}{2}|f(z_0)| > 0$ , autrement dit que $f$ ne s'annule pas sur $\mathcal{V}$ qui est un voisinage de $z_0$ . 

On a le résultat suivant qui est un corollaire de la proposition 4.4. Il est surtout utile pour montrer qu'une application n'est pas continue en un point. 

PROPOSITION 4.9 Soient $U$ un ouvert non vide de $\mathbb{C}$ , $f$ une application de $U$ dans $\mathbb{C}$ et $z_0$ un élément de $U$ . L'application $f$ est continue en $z_0$ si et seulement si pour toute suite $(u_n)_n$ d'éléments de $U$ convergeant vers $z_0$ , la suite de terme général $f(u_n)$ converge vers $f(z_0)$ . 

## 4.5.2 Opérations algébriques sur les applications continues

La proposition suivant découle de la proposition 4.5. 

```txt
PROPOSITION 4.10 Soient U un ouvert non vide de C, λ un complexe et f et g deux applications de U dans C. Si f et g sont continues en z₀ ∈ U (resp. sur U) alors :
1. |f| est continue en z₀ (resp. sur U);
2. f + g est continue en z₀ (resp. sur U);
3. f × g est continue en z₀ (resp. sur U);
4. λ · f est continue en z₀ (resp. sur U);
5. si de plus g(z₀) ≠ 0 (resp. g ne s'annule pas sur U) alors f/g est continue en z₀ (resp. sur U). 
```

## Exemples

1. On a démontré précédemment que l'application identité $z \in \mathbb{C} \mapsto z$ était continue sur $\mathbb{C}$ . En utilisant la troisième assertion de la proposition 4.10, on peut montrer par récurrence que pour tout entier $n$ avec $n \geqslant 2$ , l'application $z \in \mathbb{C} \mapsto z^n$ est continue sur $\mathbb{C}$ . La troisième et la quatrième assertion de la proposition 4.10 permettent alors d'en déduire que toute fonction polynomiale associée à un polynôme de $\mathbb{C}[X]$ est continue sur $\mathbb{C}$ . 

2. La cinquième des assertions permet d'établir qu'une fonction rationnelle $^{(22)}$ de $\mathbb{C}(X)$ est continue en tout complexe qui n'est pas un pôle de la fraction rationnelle. 

3. L'application $z \in \mathbb{C}^{*} \mapsto z^{2}/|z|$ est continue sur $\mathbb{C}^{*}$ car les deux applications $f: z \in \mathbb{C} \mapsto z^{2}$ et $g: z \in \mathbb{C} \mapsto |z|$ sont continues sur $\mathbb{C}$ et $g$ ne s'annule qu'en 0. 

Le résultat suivant concernant la composition d'applications continues résulte de la proposition 4.6. 

PROPOSITION 4.11 Soient U un ouvert non vide de C, f une application de U dans C, Z un ouvert de C tel que $f(U) \subset Z$ et g une application de Z dans C. Si f est continue en $z_{0} \in U$ (resp. sur U) et si g est continue en $f(z_{0})$ (resp. sur U) alors $g \circ f$ est continue en $z_{0}$ (resp. sur U). 

## Exemples

1. Les applications $z \in \mathbb{C} \mapsto \mathcal{R}\mathrm{e}(z)$ , $z \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(z)$ , $z \in \mathbb{C} \mapsto |z|$ et $z \in \mathbb{C} \mapsto \overline{z}$ étant continues sur $\mathbb{C}$ (voir l'exercice 4.2), on déduit de la proposition 4.11 que si $f$ est une application continue en $z_0 \in \mathbb{C}$ alors les applications $z \in \mathbb{C} \mapsto \mathcal{R}\mathrm{e}(f(z))$ , $z \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(f(z))$ , $z \in \mathbb{C} \mapsto |f(z)|$ et $z \in \mathbb{C} \mapsto \overline{f(z)}$ sont continues en $z_0$ . 

2. Montrons que la fonction Arg qui à un complexe non nul associe son argument principal est continue en $z_{0}=1$ . Pour tout $h\in B(0,1)$ on a 

$$
\operatorname{Arg} (1 + h) \in ] - \frac {\pi}{2}, \frac {\pi}{2} [ \quad \text { et } \quad \operatorname{Arg} (1 + h) = \arctan \left(\frac {\mathcal {I m} (h)}{1 + \mathcal {R e} (h)}\right).
$$

Comme les fonctions $\mathcal{R}$ e et $\mathcal{I}$ m sont continues en 0 avec $\mathcal{R}\mathrm{e}(0) = 0$ et $\mathcal{I}\mathrm{m}(0) = 0$ , on en déduit que $\lim_{\substack{h\to 0\\ h\in \mathbb{C}}}\operatorname {Arg}(1 + h) = 0$ . Finalement, comme $\operatorname {Arg}(1) = 0$ on peut en conclure que $\operatorname {\text{Arg}}$ est continue en 1. 

3. Pour montrer que la fonction Arg n'est pas continue en $z_0 = -1$ , on peut considérer l'arc paramétré $\phi: t \in [0, \frac{\pi}{2}] \mapsto -\mathrm{i}e^{-\mathrm{i}t}$ . On a $\operatorname{Arg}(\phi(t)) = -\frac{\pi}{2} - t$ , $z_0 = \phi(\frac{\pi}{2})$ et $\lim_{t \to \frac{\pi}{2}} \operatorname{Arg}(\phi(t)) = -\pi$ alors que $\operatorname{Arg}(-1) = \pi$ . 

On peut sur le même principe vérifier que la fonction Arg n'est continue en aucun complexe $z_{0}\in\{z\in\mathbb{C}$ ; $\mathcal{R}\mathrm{e}(z)\leqslant0$ et $\mathcal{I}\mathrm{m}(z)=0\}$ . 

4. Montrons à présent que la fonction Arg est continue sur l'ensemble $\mathbb{C}^{\ddagger} = \mathbb{C} \setminus \{z \in \mathbb{C} ; \mathcal{Re}(z) \leqslant 0 \text{ et } \mathcal{Im}(z) = 0\}$ . Soit $z_0 \in \mathbb{C}^{\ddagger}$ ; comme $\operatorname{Arg}(z_0) \in] - \pi, \pi]$ et que Arg est continue en 1, on peut trouver un voisinage $V$ de l'origine tel que pour tout $h \in V$ , 

$$
\operatorname{Arg} \left(\frac {z _ {0} + h}{z _ {0}}\right) + \operatorname{Arg} (z _ {0}) \in ] - \pi , \pi ] \quad \text { et } \quad \operatorname{Arg} \left(\frac {z _ {0} + h}{z _ {0}}\right) + \operatorname{Arg} (z _ {0}) = \operatorname{Arg} (z _ {0} + h).
$$

On en déduit que 

$$
\lim_{\substack{h\to 0\\ h\in \mathbb{C}}}\big(\operatorname{Arg}(z_{0} + h) - \operatorname{Arg}(z_{0})\big) = \lim_{\substack{h\to 0\\ h\in \mathbb{C}}}\operatorname{Arg}\left((z_{0} + h) / z_{0}\right) = 0
$$

car $\lim_{\substack{h\to 0\\ h\in \mathbb{C}}}(z_0 + h) / z_0 = 1$ et Arg est continue en 1 avec $\operatorname {Arg}(1) = 0$ . On en conclut que Arg est continue en tout $z_0\in \mathbb{C}^\ddagger$ . 

On a également le résultat suivant concernant la continuité de la composée d'applications continues. 

PROPOSITION 4.12 Soient $\phi$ une application d'un intervalle ] $a, b[$ de $\mathbb{R}$ à valeurs dans $\mathbb{C}$ et $f$ une application d'un ouvert $U$ de $\mathbb{C}$ à valeurs dans $\mathbb{C}$ tels que $\phi([a, b]) \subset U$ . Si $\phi$ est continue en $t_0 \in]a, b[$ (resp. sur ] $a, b[$ ) et si $f$ est continue en $z_0 = \phi(t_0)$ (resp. sur $U$ ) alors $f \circ \phi : t \in]a, b[\mapsto f(\phi(t)) \in \mathbb{C}$ est continue en $t_0$ (resp. sur ] $a, b[$ ). 

## Exercice 4.4 En s'inspirant de la preuve de la proposition 4.6, démontrer la proposition 4.12.

## 4.6 Dérivabilité d'une fonction de la variable complexe

## 4.6.1 Fonctions holomorphes et fonctions différentiables

La définition suivante généralise de manière naturelle aux fonctions de la variable complexe la notion de dérivée pour une fonction de la variable réelle. 

DÉFINITION 4.13 (Fonction holomorphe)
✗ Soient U un ouvert non vide de C, $z_0$ un élément de U et f une application de U dans C. On dit que f est holomorphe (ou C-dérivable) en $z_0$ si la quantité $\Delta f_{z_0}$ définie par $\Delta f_{z_0}(z) = \frac{f(z) - f(z_0)}{z - z_0}$ admet une limite quand z tend vers $z_0$ . Cette limite, notée $f'(z_0)$ , est appelée dérivée de f en $z_0$ .
✗ On dit que f est holomorphe sur un ouvert U inclus dans U si pour tout $z \in U$ , f est holomorphe en z. On appelle alors dérivée de f l'application de U dans C qui à $z \in U$ associe le complexe $f'(z)$ . On note $f'$ cette application. 

Il existe plusieurs manières de reformuler la définition 4.13. 

- $f$ est holomorphe en $z_0$ si la quantité $\frac{1}{h} (f(z_0 + h) - f(z_0))$ admet une limite $\ell$ quand le complexe $h$ tend vers 0. Le complexe $\ell$ est alors la dérivée de $f$ en $z_0$ . 

- $f$ est holomorphe en $z_0$ s'il existe $\ell \in \mathbb{C}$ tel que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta \implies \left| \frac {f (z) - f (z _ {0})}{z - z _ {0}} - \ell \right| \leqslant \varepsilon\right).
$$

Le complexe $\ell$ est alors la dérivée de $f$ en $z_0$ . 

- $f$ est holomorphe en $z_0$ s'il existe $\ell \in \mathbb{C}$ tel que, pour tout complexe $h$ dans un voisinage de 0, on ait : 

$$
f (z _ {0} + h) = f (z _ {0}) + h \ell + | h | \varepsilon (h)
$$

où $\varepsilon$ désigne une fonction de $\mathbb{C}$ dans $\mathbb{C}$ telle que $\lim_{\substack{h\to 0\\ h\in \mathfrak{S}}}\varepsilon (h) = 0$ . Le complexe $\ell$ est alors la dérivée de $f$ en $z_0$ . 

Remarque Une application de C dans C holomorphe sur tout C est appelée fonction entière. 

## Exemples

1. Une application constante sur $\mathbb{C}$ est holomorphe sur $\mathbb{C}$ , à dérivée nulle puisque pour tout $z_0 \in \mathbb{C}$ on a $\Delta_{z_0}(z) = 0$ . 

2. L'application identité $z \in \mathbb{C} \mapsto z$ est holomorphe sur $\mathbb{C}$ et admet pour dérivée la fonction constante égale à 1 puisque pour tout $z_0 \in \mathbb{C}$ on a $\Delta_{z_0}(z) = \frac{z - z_0}{z - z_0} = 1$ . 

3. L'application $z \in \mathbb{C} \mapsto z^2$ est holomorphe sur $\mathbb{C}$ . Sa dérivée est l'application $z \in \mathbb{C} \mapsto 2z$ . En effet, étant donné un nombre complexe $z_0$ , pour tout $z \in \mathbb{C} \setminus \{z_0\}$ , on a 

$$
\Delta_{z_{0}}(z) = \frac{z^{2} - z_{0}^{2}}{z - z_{0}} = z + z_{0}\quad \text{d'où}\quad \lim_{\substack{z\to z_{0}\\ z\in \mathbb{C}}}\Delta_{z_{0}}(z) = 2z_{0}.
$$

4. L'application $z \in \mathbb{C}^* \mapsto 1/z$ est holomorphe sur $\mathbb{C}^*$ et sa dérivée est l'application $z \in \mathbb{C}^* \mapsto -1/z^2$ . En effet, si $z_0$ désigne un complexe non nul alors pour tout $z \in \mathbb{C}^* \setminus \{z_0\}$ on a 

$$
\Delta_{z_{0}}(z) = \frac{\frac{1}{z} - \frac{1}{z_{0}}}{z - z_{0}} = -\frac{1}{zz_{0}}\quad \text{d'où}\quad \lim_{\substack{z\to z_{0}\\ z\in \mathbb{C}^{*}}}\Delta_{z_{0}}(z) = -\frac{1}{z_{0}^{2}}.
$$

5. L'application $z \in \mathbb{C} \mapsto \mathcal{Im}(z)$ n'est holomorphe en aucun complexe $z_0 \in \mathbb{C}$ . En effet, nous avons montré p. 185 que pour tout $z_0 \in \mathbb{C}$ la quantité 

$$
\Delta_ {z _ {0}} (z) = \frac {\mathcal {I} \mathrm{m} (z) - \mathcal {I} \mathrm{m} (z _ {0})}{z - z _ {0}}
$$

n'avait pas de limite lorsque z tendait vers $z_{0}$ . 

## Exercice 4.5

1 - Montrer que pour tout $n \in \mathbb{N}^{*}$ , l'application $f: z \in \mathbb{C} \mapsto z^{n}$ est holomorphe sur $\mathbb{C}$ et déterminer sa dérivée. 

2 - Montrer que l'application $z \in \mathbb{C} \mapsto |z|$ est holomorphe nulle part. 

Même si la définition 4.13 est une généralisation naturelle de la notion de dérivabilité introduite dans le cas des fonctions réelles de la variable réelle, la notion de dérivabilité pour les fonctions complexes de la variable complexe est assez différente de celle des fonctions réelles de la variable réelle. Pour en avoir une illustration, il suffit de considérer l'application $z \in \mathbb{C} \mapsto |z|$ qui n'est holomorphe en aucun $z \in \mathbb{C}$ alors que l'application $x \in \mathbb{R} \mapsto |x|$ est dérivable en tout $x \in \mathbb{R}^*$ . 

Dans le but de comprendre les raisons du comportement très différent vis-à-vis de la dérivabilité de ces deux applications, nous allons introduire la notion de différentielle pour une fonction de la variable complexe. 

## Différentielle d'une fonction de la variable complexe

Une application $L$ de $\mathbb{C}$ dans $\mathbb{C}$ est dite $\mathbb{C}$ -linéaire si pour tout $(z_1, z_2) \in \mathbb{C}^2$ et pour tout $(\lambda, \mu) \in \mathbb{C}^2$ on a 

$$
L (\lambda z _ {1} + \mu z _ {2}) = \lambda L (z _ {1}) + \mu L (z _ {2}).
$$

On montre qu'une application $L$ de $\mathbb{C}$ dans $\mathbb{C}$ qui est $\mathbb{C}$ -linéaire est de la forme : 

$$
L (z) = \beta z
$$

avec $\beta\in\mathbb{C}$ . On définit aussi la notion d'application complexe $\mathbb{R}$ -linéaire: une application $L$ de $\mathbb{C}$ dans $\mathbb{C}$ est $\mathbb{R}$ -linéaire si pour tout $(z_{1},z_{2})\in\mathbb{C}^{2}$ et pour tout $(\lambda,\mu)\in\mathbb{R}^{2}$ , on a 

$$
L (\lambda z _ {1} + \mu z _ {2}) = \lambda L (z _ {1}) + \mu L (z _ {2}).
$$

On ne confondra pas cette définition avec celle d'application C-linéaire. Il est facile de vérifier que toute application C-linéaire est R-linéaire mais que la réciproque est fausse. 

La bijection $z \in \mathbb{C} \mapsto (\mathcal{R}\mathrm{e}(z), \mathcal{I}\mathrm{m}(z)) \in \mathbb{R}^2$ permet d'identifier $\mathbb{C}$ à $\mathbb{R}^2$ et une fonction de $\mathbb{C}$ dans $\mathbb{C}$ peut être vue comme un fonction de $\mathbb{R}^2$ dans $\mathbb{R}^2$ . Une application $\mathbb{R}$ -linéaire de $\mathbb{C}$ dans $\mathbb{C}$ est alors identifiable à une application linéaire de $\mathbb{R}^2$ dans $\mathbb{R}^2$ de la manière suivante : 

$$
L: (x, y) \in \mathbb {R} ^ {2} \longmapsto \left(\alpha_ {1} x + \alpha_ {2} y, \alpha_ {3} x + \alpha_ {4} y\right).
$$

Ainsi, une application $L$ de $\mathbb{C}$ dans $\mathbb{C}$ qui est $\mathbb{R}$ -linéaire est de la forme : 

$$
L: z \in \mathbb {C} \mapsto (\alpha_ {1} \mathcal {R e} (z) + \alpha_ {2} \mathcal {I m} (z)) + \mathrm{i} (\alpha_ {3} \mathcal {R e} (z) + \alpha_ {4} \mathcal {I m} (z))
$$

$\mathrm{ou}\left(\alpha_{1},\alpha_{2},\alpha_{3},\alpha_{4}\right)\in \mathbb{R}^{4}.$ 

Cette distinction entre applications C-linéaires et R-linéaires qui à première lecture peut paraître assez peu importante est pourtant essentielle dans le cadre de la théorie des fonctions holomorphes. Elle permet d'expliquer pourquoi les fonctions holomorphes possèdent des propriétés très particulières que n'ont pas les fonctions de la variable réelle. Citons à titre d'exemple le fait que si une fonction de la variable complexe est une fois C-dérivable (autrement dit holomorphe) sur un ouvert, alors elle admet des dérivées à tout ordre sur cet ouvert. 

Disposant de la notion d'application R-linéaire, nous allons pouvoir introduire la notion de différentielle pour une fonction de C dans C. Signalons que cette notion a un caractère très général qui sera étudié en détail au chap. 10. 

## DÉFINITION 4.14 (Fonction différentiable)

Soient U un ouvert non vide de C et f une application de U dans C. On dit que f est différentiable en $z_{0} \in U$ s'il existe une application R-linéaire L de C dans C telle que pour tout complexe h dans un voisinage de 0 on ait 

$$
f (z _ {0} + h) - f (z _ {0}) = L (h) + \mathcal {O} _ {0} (| h |).
$$

$L^{\prime}$ application $\mathbb{R}$ -linéaire $L$ est notée $\mathrm{d}f_{z_0}$ et est appelée différentielle de $f$ en $z_0$ . 

L'application $\mathbb{R}$ -linéaire $L$ dans la définition 4.14 est unique. On le démontre en supposant qu'il existe deux applications $\mathbb{R}$ -linéaire $L_1$ et $L_2$ telles que pour tout complexe $h$ dans un voisinage de 0 on ait 

$$
f (z _ {0} + h) - f (z _ {0}) = L _ {1} (h) + \mathcal {O} _ {0} (| h |) \quad \text { et } \quad f (z _ {0} + h) - f (z _ {0}) = L _ {2} (h) + \mathcal {O} _ {0} (| h |).
$$

Par différence, l'application $L = L_{1} - L_{2}$ vérifie $L(h) = \mathcal{O}_{0}(|h|)$ , autrement dit il existe une fonction $\varepsilon$ de $\mathbb{C}$ dans $\mathbb{C}$ tel que $L(h) = |h|\varepsilon(h)$ avec $\lim_{h\to 0}\varepsilon(h) = 0$ . Pour tout $t\in \mathbb{R}^*$ , on a 

$$
\frac {1}{t} L (t h) = \frac {1}{t} | t h | \varepsilon (t h) = \frac {| t |}{t} | h | \varepsilon (t h).
$$

Comme l'application $t \in \mathbb{R}^* \mapsto |t| / t$ est bornée, on en déduit que pour tout $h \in \mathbb{R}$ on a $\lim_{t \to 0} \frac{1}{t} L(th) = 0$ . Or, par linéarité de l'application $L$ , on a $\frac{1}{t} L(th) = L(h)$ . On en déduit que $L(h) = 0$ pour tout $h \in \mathbb{R}$ , autrement dit que $L = 0$ . On a donc $L_1 = L_2$ . 

Si $f$ est une application de $U$ dans $\mathbb{C}$ qui est différentiable en tout $z\in U$ , on appelle différentielle de $f$ , et on note $df$ , l'application de $U$ dans l'ensemble $\mathcal{L}_{\mathbb{R}}(\mathbb{C},\mathbb{C})$ des applications $\mathbb{R}$ -linéaire de $\mathbb{C}$ dans $\mathbb{C}$ définie par : 

$$
\mathrm{d} f: z \in U \longmapsto \mathrm{d} f _ {z} \in \mathcal {L} _ {\mathbb {R}} (\mathbb {C}, \mathbb {C}).
$$

Remarque De manière équivalente, $f$ est différentiable en $z_{0} \in U$ s'il existe une application $\mathbb{R}$ -linéaire $L$ de $\mathbb{C}$ dans $\mathbb{C}$ telle que 

$$
\lim_{\substack{h\to 0\\ h\in \mathbb{C}^{*}}}\frac{f(z_{0} + h) - f(z_{0}) - L(h)}{|h|} = 0.
$$

On pourra comparer cette expression à celle de la définition 4.13. 

D'un point de vue pratique, comme cela est illustré dans les exemples qui suivent, pour étudier la différentiabilité d'une fonction complexe de la variable complexe $f$ en $z_0 \in \mathbb{C}$ , on forme la différence $f(z_0 + h) - f(z_0)$ et on cherche en général à isoler dans cette expression une partie correspondant à une application $\mathbb{R}$ -linéaire de $\mathbb{C}$ dans $\mathbb{C}$ et un terme complémentaire, non linéaire, dont il faut établir qu'il est négligeable au voisinage de 0 devant $|h|$ . 

## Exemples

1. L'application $f: z \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(z)$ est différentiable sur $\mathbb{C}$ puisque pour tous complexes $z_0$ et $h$ on a 

$$
f (z _ {0} + h) - f (z _ {0}) = \mathcal {I m} (h)
$$

et l'application $L: h \in \mathbb{C} \mapsto \mathcal{I}\mathrm{m}(h)$ est $\mathbb{R}$ -linéaire (on a $(\alpha_1, \alpha_2, \alpha_3, \alpha_4) = (0, 0, 0, 1)$ ). On remarquera que la différentielle en $z_0 \in \mathbb{C}$ est l'application $f$ elle-même: $\mathrm{d}f: z \in \mathbb{C} \mapsto f$ . On dispose là d'un exemple d'application qui est différentiable sur $\mathbb{C}$ mais qui est holomorphe nulle part, voir p. 194. 

2. Montrons que l'application $f: z \in \mathbb{C} \mapsto |z|$ est différentiable sur $\mathbb{C}^*$ . Soit $z_0$ un complexe non nul de partie réelle $x_0$ et de partie imaginaire $y_0$ ; pour tout complexe $h = h_1 + ih_2$ non nul on a 

$$
\begin{array}{r c l} f (z _ {0} + h) - f (z _ {0}) & = & \sqrt {(x _ {0} + h _ {1}) ^ {2} + (y _ {0} + h _ {2}) ^ {2}} - \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}} \\ & = & \frac {2 x _ {0} h _ {1} + 2 y _ {0} h _ {2} + h _ {1} ^ {2} + h _ {2} ^ {2}}{\sqrt {(x _ {0} + h _ {1}) ^ {2} + (y _ {0} + h _ {2}) ^ {2}} + \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}}. \end{array}
$$

On a une décomposition de la forme $f(z_0 + h) - f(z_0) = L(h) + \phi(h)$ en posant $\phi(h) = \frac{h_1^2 + h_2^2}{|z_0 + h| + |z_0|} + \frac{2x_0h_1 + 2y_0h_2}{|z_0 + h| + |z_0|} - \frac{x_0h_1 + y_0h_2}{|z_0|}$ et $L(h) = \frac{x_0h_1 + y_0h_2}{\sqrt{x_0^2 + y_0^2}}$ . 

On vérifie que $L: h \in \mathbb{C} \mapsto L(h)$ est $\mathbb{R}$ -linéaire (on a $\alpha_{1} = \mathcal{R}\mathrm{e}(z_{0})/|z_{0}|$ , $\alpha_{2} = \mathcal{I}\mathrm{m}(z_{0})/|z_{0}|$ et $\alpha_{3} = \alpha_{4} = 0$ ) et que $\lim_{h \to 0} \phi(h)/|h| = 0$ . Ainsi, pour tout $z \in \mathbb{C}^{*}$ on a 

$$
\mathrm{d} f _ {z _ {0}}: h \in \mathbb {C} \longmapsto \frac {\mathcal {R e} (z _ {0}) \mathcal {R e} (h) + \mathcal {I m} (z _ {0}) \mathcal {I m} (h)}{| z _ {0} |}.
$$

3. L'application $f: z \in \mathbb{C} \mapsto |z|$ n'est pas différentiable en 0. En effet si tel était le cas, il existerait une application linéaire $L$ telle que pour tout complexe $h$ dans un voisinage de 0 on ait $|h| = L(h) + \mathcal{O}_0(|h|)$ . On aurait alors également $|-h| = L(-h) + \mathcal{O}_0(|-h|)$ autrement dit $|h| = -L(h) + \mathcal{O}_0(|h|)$ , ce qui en sommant les deux relations impliquerait que $2|h| = \mathcal{O}_0(|h|)$ . Cela constitue une contradiction : $2|h|$ n'est pas négligeable devant $|h|$ . 

La proposition suivante indique que toute fonction holomorphe est différentiable. On a déjà vu avec l'application $z \in \mathbb{C} \mapsto \mathcal{Im}(z)$ , qui est différentiable sur $\mathbb{C}$ mais qui n'est holomorphe nulle part, que la réciproque est fausse. Les deux notions différentiable et C-dérivable (i.e. holomorphe) ne sont donc pas équivalentes. 

PROPOSITION 4.13 Soient U un ouvert non vide de C et f une application de U dans C. Si f est holomorphe en $z_{0} \in U$ (resp. sur U) alors f est différentiable en $z_{0}$ (resp. sur U). 

Démonstration Pour tout $z \in U \setminus \{z_0\}$ on a $f(z) = f(z_0) + (z - z_0)g(z)$ où 

$$
g: z \in U \setminus \{z _ {0} \} \longmapsto \frac {f (z) - f (z _ {0})}{z - z _ {0}}.
$$

Il en résulte que pour tout complexe h non nul dans un voisinage de 0 on a 

$$
f (z _ {0} + h) = f (z _ {0}) + h g (z _ {0} + h) = f (z _ {0}) + h f ^ {\prime} (z _ {0}) + \phi (h)
$$

$\mathrm{ou} \phi : h \mapsto h(g(z_0 + h) - f'(z_0))$ . Si $f$ est holomorphe en $z_0$ , alors 

$$
\lim _ {h \to 0} g (z _ {0} + h) = f ^ {\prime} (z _ {0}) \quad \text { et   par   conséquent } \quad \lim _ {h \to 0} \frac {h   \phi (h)}{| h |} = 0.
$$

On en conclut que si $f$ est holomorphe en $z_0$ alors $f$ est différentiable en $z_0$ et $df_{z_0}: h \in \mathbb{C} \mapsto h f'(z_0)$ . 

Dans la suite de ce chapitre nous ne considérerons plus que la notion de fonction holomorphe. La notion de fonction différentiable sera approfondie et généralisée au chap. 10. 

## 4.6.2 Propriétés des fonctions holomorphes

PROPOSITION 4.14 Soient U un ouvert non vide de C et f une application de U dans C. Si f est holomorphe en $z_{0} \in U$ (resp. sur U) alors f est continue en $z_{0}$ (resp. sur U). 

Démonstration Pour tout élément z de U différent de $z_{0}$ , on a (vérifier que le membre de droite se simplifie) : 

$$
f (z) = f (z _ {0}) + (z - z _ {0}) \frac {f (z) - f (z _ {0})}{z - z _ {0}}.
$$

Or, $f$ étant holomorphe en $z_0$ on a $\lim_{z \to z_0} \frac{f(z) - f(z_0)}{z - z_0} = f'(z_0)$ et par conséquent 

$$
\lim _ {z \rightarrow z _ {0}} (z - z _ {0}) \frac {f (z _ {0} + h) - f (z _ {0})}{z - z _ {0}} = 0.
$$

On en conclut que $\lim_{z\to z_0}f(z) = f(z_0)$ , autrement dit $f$ est continue en $z_0$ . 

PROPOSITION 4.15 Soient $U$ un ouvert non vide de $\mathbb{C}$ , $\lambda$ un complexe et $f$ et $g$ deux applications de $U$ dans $\mathbb{C}$ . Si $f$ et $g$ sont holomorphes en $z_0 \in U$ (resp. sur $U$ ) alors, 

$f + g$ est holomorphe en $z_0$ (resp. sur U) et 

$$
(f + g) ^ {\prime} (z _ {0}) = f ^ {\prime} (z _ {0}) + g ^ {\prime} (z _ {0});
$$

X la fonction $\lambda \cdot f$ est holomorphe en $z_0$ (resp. sur $U$ ) et 

$$
(\lambda \cdot f) ^ {\prime} (z _ {0}) = \lambda f ^ {\prime} (z _ {0});
$$

$f \times g$ est holomorphe en $z_0$ (resp. sur U) et 

$$
(f \times g) ^ {\prime} (z _ {0}) = f ^ {\prime} (z _ {0}) g (z _ {0}) + f (z _ {0}) g ^ {\prime} (z _ {0});
$$

$\times$ si de plus $g(z_0) \neq 0$ (resp. $g$ ne s'annule pas sur $U$ ), alors $\frac{f}{g}$ est holomorphe en $z_0$ (resp. sur $U$ ) et 

$$
\left(\frac {f}{g}\right) ^ {\prime} (z _ {0}) = \frac {f ^ {\prime} (z _ {0}) g (z _ {0}) - f (z _ {0}) g ^ {\prime} (z _ {0})}{g (z _ {0}) ^ {2}}.
$$

Démonstration Ces relations se démontrent à partir de la définition 4.13 en utilisant les propriétés des limites. Démontrons la dernière relation; les autres vérifications, plus simples, sont laissées en exercice. On a d'après la définition 4.13, 

$$
\left(\frac {f}{g}\right) ^ {\prime} (z _ {0}) = \lim _ {z \rightarrow z _ {0}} \frac {\frac {f}{g} (z) - \frac {f}{g} (z _ {0})}{z - z _ {0}}.
$$

Or, 

$$
\begin{array}{r c l} \frac {f}{g} (z) - \frac {f}{g} (z _ {0}) & = & \frac {1}{z - z _ {0}} \frac {g (z _ {0}) f (z) - g (z) f (z _ {0})}{g (z) g (z _ {0})} \\ & = & \frac {1}{z - z _ {0}} \frac {g (z _ {0}) (f (z) - f (z _ {0})) + f (z _ {0}) (g (z _ {0}) - g (z))}{g (z) g (z _ {0})} \\ & = & \frac {1}{g (z)} \frac {f (z) - f (z _ {0})}{z - z _ {0}} - \frac {f (z _ {0})}{g (z) g (z _ {0})} \frac {g (z _ {0}) - g (z)}{z _ {0} - z}. \end{array}
$$

Étudions la limite du premier terme du membre de droite. Comme g est holomorphe en $z_{0}$ , g est continue en $z_{0}$ et puisque $g(z_{0}) \neq 0$ , l'application 1/g est continue en $z_{0}$ (voir la proposition 4.10, p. 191). On a donc, 

$$
\lim _ {z \rightarrow z _ {0}} \frac {1}{g (z)} \frac {f (z) - f \left(z _ {0}\right)}{z - z _ {0}} = \lim _ {z \rightarrow z _ {0}} \frac {1}{g (z)} \times \lim _ {z \rightarrow z _ {0}} \frac {f (z) - f \left(z _ {0}\right)}{z - z _ {0}} = \frac {1}{g \left(z _ {0}\right)} f ^ {\prime} \left(z _ {0}\right).
$$

Étudions la limite du second terme du membre de droite. On a, 

$$
\begin{array}{r c l} \lim _ {z \to z _ {0}} \frac {f (z _ {0})}{g (z) g (z _ {0})} & \frac {g (z _ {0}) - g (z)}{z _ {0} - z} & = \lim _ {z \to z _ {0}} \frac {f (z _ {0})}{g (z) g (z _ {0})} \times \lim _ {z \to z _ {0}} \frac {g (z _ {0}) - g (z)}{z _ {0} - z} \\ & = & \frac {f (z _ {0})}{g (z _ {0}) ^ {2}} g ^ {\prime} (z _ {0}) \end{array}
$$

car $1 / g$ est continue en $z_0$ . On obtient finalement : 

$$
\begin{array}{r c l} \left(\frac {f}{g}\right) ^ {\prime} (z _ {0}) & = & \lim _ {z \to z _ {0}} \frac {\frac {f}{g} (z) - \frac {f}{g} (z _ {0})}{z - z _ {0}} = \frac {1}{g (z _ {0})} f ^ {\prime} (z _ {0}) - \frac {f (z _ {0})}{g (z _ {0}) ^ {2}} g ^ {\prime} (z _ {0}) \\ & = & \frac {f ^ {\prime} (z _ {0}) g (z _ {0}) - f (z _ {0}) g ^ {\prime} (z _ {0})}{g (z _ {0}) ^ {2}}. \end{array}
$$

La relation est démontrée. 

## Exemples

1. On a démontré précédemment que l'application $z \in \mathbb{C} \mapsto z$ est holomorphe sur $\mathbb{C}$ . En utilisant la troisième assertion de la proposition 4.15, on peut montrer par récurrence que pour tout entier $n$ avec $n \geqslant 2$ , l'application $z \in \mathbb{C} \mapsto z^n$ est holomorphe sur $\mathbb{C}$ de dérivée l'application $z \in \mathbb{C} \mapsto nz^{n-1}$ . La troisième et la quatrième assertion de la proposition 4.15 permettent alors d'en déduire que toute fonction polynomiale associée à un polynôme de $\mathbb{C}[X]$ est holomorphe sur $\mathbb{C}$ . 

2. La cinquième des assertions permet d'établir qu'une fonction rationnelle $^{(23)}$ de $\mathbb{C}(X)$ est holomorphe en tout complexe qui n'est pas un pôle de la fraction rationnelle. 

La proposition suivante que nous admettrons indique que la composée de deux fonctions holomorphes est holomorphe. 

PROPOSITION 4.16 Soient U un ouvert non vide de C, f une application de U dans C, Z un ouvert de C telle que $f(U) \subset Z$ et g une application de Z dans C. Si f est holomorphe en $z_{0} \in U$ et si g est holomorphe en $f(z_{0})$ alors l'application composée $g \circ f$ est holomorphe en $z_{0}$ et 

$$
(g \circ f) ^ {\prime} (z _ {0}) = f ^ {\prime} (z _ {0}) \times g ^ {\prime} (f (z _ {0})).
$$

On a également le résultat suivant. 

PROPOSITION 4.17 Soient $\phi$ une application de $]a, b[ \subset \mathbb{R}$ dans $\mathbb{C}$ , $U$ un ouvert de $\mathbb{C}$ tels que $\phi([a, b]) \subset U$ et $f$ une application de $U$ dans $\mathbb{C}$ . 

Si \(\phi\) est dérivable\(^{(24)}\) en \(t_0 \in]a, b[ (resp. sur ]a, b[)\) et si \(f\) est holomorphe en \(z_0 = \phi(t_0)\) (resp. sur \(U\)) alors \(f \circ \phi : t \in]a, b[\mapsto f(\phi(t)) \in \mathbb{C}\) est dérivable\(^{(24)}\) en \(t_0\) (resp. sur ]a, b[)\) et 

$$
(f \circ \phi) ^ {\prime} (t) = \phi^ {\prime} (t) \times f ^ {\prime} (\phi (t)).
$$

Nous allons établir un théorème des accroissements finis dans le cas des fonctions complexes de la variable complexe. Comme cela a déjà été mentionné dans le cas des fonctions complexes de la variable réelle (théorème 4.1 p. 163), le théorème des accroissement finis ne peut être énoncé sous forme d'égalité comme c'est le cas pour les fonctions réelles de la variable réelle. 

Étant donné deux complexes $a$ et $b$ , on appelle segment d'extrémités $a$ et $b$ , l'ensemble, noté $[a, b]$ , défini par 

$$
[ a, b ] = \left\{t a + (1 - t) b; t \in [ 0, 1 ] \right\} = \left\{(1 - s) a + s b; s \in [ 0, 1 ] \right\}.
$$

THÉORÈME 4.2 (Inégalité des accroissements finis)
Soit f une application holomorphe sur un ouvert U non vide de C, a et b deux complexes tels que le segment [a, b] soit inclus dans U. On a 

$$
| f (b) - f (a) | \leqslant | b - a | \sup _ {z \in [ a, b ]} | f ^ {\prime} (z) |.
$$

Démonstration Nous admettons l'existence de la quantité $\sup_{z\in[a,b]}\left|f'(z)\right|$ . Considérons l'application $\phi:t\in[0,1]\mapsto f((1-t)a+tb)\in\mathbb{C}$ . Comme $f$ est holomorphe sur $U$ , elle est continue sur $U$ et comme par hypothèse le segment $[a,b]$ est inclus dans $U$ , $\phi$ est continue sur $[0,1]$ et dérivable sur $[0,1[$ . Pour tout $t\in]0,1[$ , on a $\phi'(t)=(b-a)f'((1-t)a+tb)$ et, en utilisant le théorème 4.1, on obtient: 

$$
| \phi (1) - \phi (0) | \leqslant \sup _ {t \in [ 0, 1 ]} | (b - a) f ^ {\prime} ((1 - t) a + t b) |.
$$

On a $\phi(1) = f(b)$ , $\phi(0) = f(a)$ et 

$$
\sup _ {t \in [ 0, 1 ]} | (b - a) f ^ {\prime} ((1 - t) a + t b) | = | b - a | \sup _ {t \in [ 0, 1 ]} | f ^ {\prime} ((1 - t) a + t b) | = | b - a | \sup _ {z \in [ a, b ]} | f ^ {\prime} (z) |,
$$

ce qui établit l'inégalité des accroissements finis. 

Les fonctions holomorphes possèdent la propriété de conserver les angles (on dit qu'il s'agit de transformations conformes). Plus précisément, soit $f$ une application holomorphe sur un ouvert $U$ et $z_0$ un point de $U$ tel que $f'(z_0) \neq 0$ . Si $\gamma_1$ et $\gamma_2$ sont deux arcs géométriques admettant une « tangente » en $z_0$ , alors l'angle orienté existant entre les deux droites tangentes est le même que celui existant entre les deux droites tangentes en $f(z_0)$ aux deux arcs géométriques images par $f$ de $\gamma_1$ et $\gamma_2$ . 

Par exemple, l'application $z \in \mathbb{C} \mapsto z |z|^2$ est holomorphe nulle part car nous avons établi que le module définissait une application holomorphe en aucun point. On peut facilement illustrer avec la commande conformal de MAPLE le fait que les angles ne sont pas conservés par cette application, voir la représentation de gauche de la figure ci-dessous. Au contraire, l'application $z \in \mathbb{C}^* \mapsto 1/z^2$ qui est holomorphe dans $\mathbb{C}^*$ préserve les angles, voir la représentation de droite de la figure ci-dessous. 

```javascript
> with(plots):
> conformal(z*abs(z)^2,z=-1-I..1+I,scaling=constrained);
> conformal(1/z^2,z=-1-I..1+I,-2*(1+I)..2*(1+I),scaling=constrained); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/73341b1becf1e4cd629f3dc881f5442d0feaa6b72da47cd0deb36a4dacc1d6fd.jpg)


## 4.6.3 Dérivées successives

Soient $U$ un ouvert non vide de $\mathbb{C}$ et $f$ une application de $U$ dans $\mathbb{C}$ , holomorphe sur $U$ . Si la dérivée de $f$ est à son tour holomorphe, on note $f''$ ou $f^{(2)}$ la dérivée de $f'$ qui est appelée dérivée seconde de $f$ . On peut ainsi de proche en proche définir pour tout $n \in \mathbb{N}^*$ la dérivée $n$ -ième (ou d'ordre $n$ ) de $f$ que l'on note $f^{(n)}$ . Par convention $f^{(0)} = f$ . 

Exemple On vérifie, en utilisant un raisonnement par récurrence, que pour tout $(n,p)\in\mathbb{N}^{2}$ la dérivée n-ième de l'application $z\in C\mapsto z^{p}$ est 

$$
z \in \mathbb {C} \longmapsto (z ^ {p}) ^ {(n)} = \left\{ \begin{array}{l l} 0 & \text { si } p <   n \\ n! & \text { si } p = n \\ \frac {p !}{(p - n) !} z ^ {p - n} & \text { si } p > n \end{array} \right.
$$

On dit que $f$ est indéfiniment dérivable sur un ouvert $U$ de $\mathbb{C}$ si pour tout $n \in \mathbb{N}^*$ l'application $f$ admet une dérivée $n$ -ième sur $U$ . 

Une propriété très particulière des fonctions complexes de la variable complexe est que si elles sont dérivables sur un ouvert U donné alors elles sont automatiquement indéfiniment dérivables sur cet ouvert. Ce résultat sera précisé dans le chapitre suivant consacré aux séries entières (voir le théorème 5.6 et ses conséquences). Cette propriété n'est évidement pas vraie pour les fonctions réelles de la variable réelle. Cette différence s'explique par le fait que pour une fonction réelle de la variable réelle les deux notions « dérivable » et « différentiable » coïncident. Comme nous l'avons vu, ce n'est pas le cas pour les fonctions complexes de la variable complexe. La condition « C-dérivable » (i.e. holomorphe) est plus forte (ou plus contraignante) que la condition « différentiable ». 

On a le résultat suivant concernant les propriétés algébriques de la dérivée n-ième d'une fonction complexe de la variable complexe (résultat qui est du même type que celui existant pour les fonctions réelles de la variable réelle $^{(25)}$ ). 

PROPOSITION 4.18 Soient U un ouvert non vide de C, λ un complexe, f et g deux applications de U dans C. Si f et g sont holomorphes en $z_0 \in U$ (resp. sur U), alors pour tout $n \in \mathbb{N}^*$ ,  
✗ f + g admet une dérivée n-ième en $z_0$ (resp. sur U) et $(f + g)^{(n)}(z_0) = f^{(n)}(z_0) + g^{(n)}(z_0);$ ✗ λ · f admet une dérivée n-ième en $z_0$ (resp. sur U) et $(\lambda \cdot f)^{(n)}(z_0) = \lambda f^{(n)}(z_0);$ ✗ f × g admet une dérivée n-ième en $z_0$ (resp. sur U) et $(f \times g)^{(n)}(z_0) = \sum_{k=0}^{n} \mathcal{C}_n^k f^{(k)}(z_0) g^{(n-k)}(z_0) \quad \text{(formule de Leibniz)};$ ✗ de plus, si $g(z_0) \neq 0$ (resp. g ne s'annule pas sur U) alors f/g admet une dérivée n-ième en $z_0$ (resp. sur U). 

Démonstration Ces formules se démontrent par récurrence à partir des relations pour la dérivée première, en admettant provisoirement qu'une fonction holomorphe sur un ouvert U est indéfiniment dérivable sur cet ouvert. La formule donnant l'expression de la dérivée n-ième du quotient f/g en fonction des dérivées de f et de g est trop compliquée pour être mentionnée. On s'en convaincra en calculant les premières dérivées. 

## 4.7 Fonctions usuelles de la variable complexe

Nous allons voir dans cette partie comment un certain nombre de fonctions usuelles de la variable réelle admettent un prolongement en tant que fonctions de la variable complexe. 

## 4.7.1 La fonction exponentielle complexe

Pour tout complexe $z$ fixé, la série numérique complexe $\sum_{n} \frac{1}{n!} z^{n}$ est absolument convergente (on peut par exemple utiliser la règle de D'Alembert $^{(26)}$ pour l'établir). Cette propriété permet d'introduire la définition suivante. 

DÉFINITION 4.15 (Fonction exponentielle complexe)
On appelle exponentielle complexe et on note $^{(27)}$ exp l'application de C dans C définie par : 

$$
\forall z \in \mathbb {C} \qquad \exp (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} z ^ {n}.
$$

Le choix de l'appellation exponentielle complexe est justifié par le fait que la fonction exponentielle complexe exp prolonge à C la fonction exponentielle réelle, au sens où si z désigne un complexe de partie imaginaire nulle (z = x avec $x \in R$ ) l'exponentielle du nombre complexe z est un nombre réel égal à l'exponentielle réelle du réel $x : \exp(z) = e^{x}$ . Ceci résulte du fait que pour tout réel x la série numérique réelle $\sum_{n} \frac{1}{n!} x^{n}$ a pour somme $e^{x}$ , voir p. 5. 

PROPOSITION 4.19 Pour tout $(z_{1}, z_{2}) \in \mathbb{C}^{2}$ et tout $n \in \mathbb{Z}$ , on a les relations suivantes :  
1. $\exp(z_{1} + z_{2}) = \exp(z_{1}) \times \exp(z_{2})$ ;  
2. $\exp(-z_{1}) = \frac{1}{\exp(z_{1})}$ ;  
3. $\exp(z_{1} - z_{2}) = \frac{\exp(z_{1})}{\exp(z_{2})}$ ;  
4. $\exp(nz_{1}) = (\exp(z_{1}))^{n}$ . 

Démonstration $\triangleq$ Pour tout $(z_{1}, z_{2}) \in \mathbb{C}^{2}$ , on a d'après la définition 4.15: $\exp(z_{1} + z_{2}) = \sum_{n=0}^{+\infty} \frac{1}{n!}(z_{1} + z_{2})^{n}$ . Par ailleurs, $\exp(z_{1}) = \sum_{n=0}^{+\infty} \frac{1}{n!} z_{1}^{n}$ et $\exp(z_{2}) = \sum_{n=0}^{+\infty} \frac{1}{n!} z_{2}^{n}$ . On en déduit $^{(28)}$ que $\exp(z_{1}) \times \exp(z_{2}) = \sum_{n=0}^{+\infty} c_{n}$ où pour tout $n \in \mathbb{N}$ on a 

$$
c _ {n} = \sum_ {k = 0} ^ {n} \frac {1}{k !} z _ {1} ^ {k} \frac {1}{(n - k) !} z _ {2} ^ {n - k} = \frac {1}{n !} \sum_ {k = 0} ^ {n} \mathcal {C} _ {n} ^ {k} z _ {1} ^ {k} z _ {2} ^ {n - k} = \frac {1}{n !} (z _ {1} + z _ {2}) ^ {n},
$$

la dernière égalité découlant de la formule du binôme de Newton $^{(29)}$ . On en déduit que : 

$$
\exp (z _ {1}) \times \exp (z _ {2}) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} (z _ {1} + z _ {2}) ^ {n}.
$$

La première relation de la proposition est vérifiée. 

$\underline{\triangleright}$ Prenant $z_{2} = -z_{1}$ dans la relation que l'on vient d'établir, on obtient les égalités : 

$$
\exp (z _ {1} - z _ {1}) = \exp (0) = 1 = \exp (z _ {1}) \times \exp (- z _ {1}).
$$

On en déduit dans un premier temps que $\exp(z_1) \neq 0$ , puis dans un deuxième temps que 

$$
\exp (- z _ {1}) = \frac {1}{\exp (z _ {1})}.
$$

$\triangleright$ En utilisant la première relation avec $-z_{2}$ à la place de $z_{2}$ on obtient : 

$$
\exp (z _ {1} - z _ {2}) = \exp (z _ {1}) \times \exp (- z _ {2}).
$$

D'après la seconde relation on a $\exp(-z_2) = 1/\exp(z_2)$ et on déduit que : 

$$
\exp (z _ {1} - z _ {2}) = \frac {\exp (z _ {1})}{\exp (z _ {2})}.
$$

$\triangleright$ La dernière des relations s'obtient dans le cas où $n$ est un entier naturel non nul par récurrence à partir de la première relation. On étend alors la propriété aux entiers relatifs négatifs en ayant recours à la seconde relation. $\square$ 

Remarque On a établi dans la démonstration de la proposition 4.19 la relation $\exp(z) \times \exp(-z) = 1$ pour tout $z \in \mathbb{C}$ . Cette relation implique en particulier que la fonction exponentielle complexe ne s'annule pas sur $\mathbb{C}$ . 

## Exponentielle d'un imaginaire pur

Considérons le cas d'un complexe $z$ imaginaire pur : $z = \mathrm{i}\theta$ avec $\theta \in \mathbb{R}$ . On obtient par la définition 4.15, en séparant la partie réelle et la partie imaginaire de l'expression : 

$$
\exp (\mathrm{i} \theta) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} \mathrm{i} ^ {n} \theta^ {n} = \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k) !} \theta^ {2 k} + \mathrm{i} \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k + 1) !} \theta^ {2 k + 1}.\tag{8}
$$

Les séries réelles $\sum_{k} \frac{(-1)^{k}}{(2k)!} \theta^{2k}$ et $\sum_{k} \frac{(-1)^{k}}{(2k+1)!} \theta^{2k+1}$ convergent; elles ont pour somme respectives la partie réelle et la partie imaginaire du complexe $\exp(i\theta)$ . Intéressons-nous aux deux fonctions de la variable réelle $f_{c}$ et $f_{s}$ définies par : 

$$
f _ {c}: x \in \mathbb {R} \longmapsto \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k) !} x ^ {2 k} \quad \text { et } \quad f _ {s}: x \in \mathbb {R} \longmapsto \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k + 1) !} x ^ {2 k + 1}.
$$

Nous allons montrer que la première est la fonction cosinus et la seconde la fonction sinus. On peut remarquer d'une part que $f_{c}(0) = 1 = \cos(0)$ et $f_{c}$ est paire comme la fonction cosinus, et d'autre part que $f_{s}(0) = 0 = \sin(0)$ et $f_{s}$ est impaire comme la fonction sinus. Il suffit donc de s'intéresser à ces fonctions sur $\mathbb{R}_{+}^{*}$ uniquement. 

Pour tout $n \in \mathbb{N}$ et pour tout $x \in \mathbb{R}_+^*$ , la formule de Taylor-Lagrange appliquée à la fonction cosinus entre 0 et $x$ à l'ordre $2n$ , nous assure de l'existence d'un réel $c$ avec $0 < c < x$ tel que 

$$
\cos (x) = \sum_ {k = 0} ^ {2 n} \frac {\cos^ {(k)} (0)}{k !} x ^ {k} + \frac {\cos^ {(2 n + 1)} (c)}{(2 n + 1) !} x ^ {2 n + 1}.
$$

Rappelons $^{(30)}$ que la dérivée k-ième de la fonction cosinus est l'application $x \in R \mapsto \cos(x + k\frac{\pi}{2})$ . Les dérivées d'ordre k, où k est un entier impair, en 0 de la fonction cosinus valent donc 0 et les dérivées d'ordre k, où k est un entier pair, en 0 valent $(-1)^{k/2}$ . On en déduit que 

$$
\cos (x) = \sum_ {\ell = 0} ^ {n} \frac {(- 1) ^ {\ell}}{(2 \ell) !} x ^ {2 \ell} + \frac {\cos (c + (2 n + 1) \frac {\pi}{2})}{(2 n + 1) !} x ^ {2 n + 1}.
$$

Pour tout $x \in \mathbb{R}_+^*$ et pour tout $n \in \mathbb{N}$ , on a : 

$$
\left| \frac {\cos (c + (2 n + 1) \frac {\pi}{2})}{(2 n + 1) !} x ^ {2 n + 1} \right| \leqslant \frac {1}{(2 n + 1) !} x ^ {2 n + 1}.
$$

D'après la formule de Stirling $^{(31)}$ , $(2n+1)! \sim_{+\infty} \sqrt{2\pi(2n+1)} \left( \frac{2n+1}{e} \right)^{2n+1}$ . On en déduit que 

$$
\frac {1}{(2 n + 1) !} x ^ {2 n + 1} \underset {+ \infty} {\sim} \frac {1}{\sqrt {2 \pi (2 n + 1)}} \left(\frac {\mathrm{e} x}{2 n + 1}\right) ^ {2 n + 1} \underset {+ \infty} {\sim} \frac {1}{2 \sqrt {\pi n}} \left(\frac {\mathrm{e} x}{2 n}\right) ^ {2 n + 1}.
$$

Pour tout $x \in \mathbb{R}_{+}^{*}$ fixé, on a pour $n$ assez grand $\frac{\mathrm{e}x}{2n} < 1$ , ce qui permet d'affirmer que 

$$
\lim _ {n \rightarrow + \infty} \frac {1}{(2 n + 1) !} x ^ {2 n + 1} = \lim _ {n \rightarrow + \infty} \frac {1}{2 \sqrt {\pi n}} \left(\frac {\mathrm{e} x}{2 n}\right) ^ {2 n + 1} = 0.
$$

On en conclut que 

$$
\sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k) !} x ^ {2 k} = \lim _ {n \rightarrow + \infty} \sum_ {k = 0} ^ {n} \frac {(- 1) ^ {k}}{(2 k) !} x ^ {2 k} = \cos (x),
$$

et par conséquent que $f_{c}$ est la fonction cosinus. Un raisonnement similaire permet de montrer que $f_{s}$ est la fonction sinus. 

Ainsi, la relation (8) permet d'établir la relation suivante pour tout $\theta \in \mathbb{R}$ : 

$$
\boxed {\exp (\mathrm{i} \theta) = \cos (\theta) + \mathrm{i} \sin (\theta)}
$$

et on retrouve la notation introduite pour l'écriture polaire $^{(32)}$ d'un nombre complexe. En particulier la quatrième relation de la proposition 4.19 nous donne la formule de Moivre $^{(32)}$ : 

$$
(\cos (\theta) + \mathrm{i} \sin (\theta)) ^ {n} = \exp (\mathrm{i} \theta) ^ {n} = \exp (\mathrm{i} n \theta) = \cos (n \theta) + \mathrm{i} \sin (n \theta).
$$

Pour tout complexe $z$ de partie réelle $x$ et de partie imaginaire $y$ , on a d'après la proposition 4.19: $\exp(z) = \exp(x + \mathrm{i}y) = \exp(x) \exp(\mathrm{i}y)$ . Compte tenu du fait que $x$ et $y$ sont réels, on a $\exp(\mathrm{i}y) = \cos(y) + \mathrm{i}\sin(y)$ et $\exp(x) = \mathrm{e}^x$ . On a donc établi le lien suivant entre la fonction exponentielle de la variable complexe et les fonctions sinus, cosinus et exponentielle de la variable réelle. 

PROPOSITION 4.20 Pour tout complexe $z$ de partie réelle $x$ et de partie imaginaire $y$ , on a 

$$
\exp (z) = \mathrm{e} ^ {x} (\cos (y) + \mathrm{i} \sin (y)).
$$

La proposition 4.20 permet de représenter graphiquement la fonction exponentielle complexe, voir la figure 6. 

Exercice 4.6 Déterminer les complexes z pour lesquels $\exp(z)$ est un réel puis ceux pour lesquels il s'agit d'un imaginaire pur. 

On remarquera que la proposition 4.20 implique que la fonction exponentielle complexe est une fonction périodique de période $2\pi \mathrm{i}$ . L'ensemble de ses périodes est $\{2k\pi \mathrm{i} ; k \in \mathbb{Z}\}$ . 

COROLLAIRE 4.2 Pour tout $z \in \mathbb{C}$ on a $\exp(\overline{z}) = \overline{\exp(z)}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/470d2e669335f48d86f64e6ba94b573256e1084408d13a96b5bf66048f4596a5.jpg)



Fig. 6 Représentation graphique de la partie réelle (à gauche) et de la partie imaginaire (à droite) de la fonction exponentielle complexe.


Démonstration Soit $z$ un complexe de partie réelle $x$ et de partie imaginaire $y$ ; on a $\overline{z} = x - iy$ . On déduit de la proposition 4.20 que 

$$
\exp (\overline {{z}}) = \mathrm{e} ^ {x} \left(\cos (- y) + \mathrm{i} \sin (- y)\right) = \mathrm{e} ^ {x} \left(\cos (y) - \mathrm{i} \sin (y)\right).
$$

D'une part, puisque $x$ est un réel, $e^x$ est réel et par conséquent $e^x = \overline{e^x}$ . D'autre part, $y$ étant réel, $\cos(y)$ et $\sin(y)$ sont tous les deux réels et 

$$
\cos (y) - \mathrm{i} \sin (y) = \overline {{\cos (y) + \mathrm{i} \sin (y)}}.
$$

On en déduit que : 

$$
\exp (\overline {{z}}) = \overline {{\mathrm{e} ^ {x}}} \times \overline {{(\cos (y) + \mathrm{i} \sin (y))}} = \overline {{\mathrm{e} ^ {x} \times (\cos (y) + \mathrm{i} \sin (y))}} = \overline {{\exp (z)}}.
$$

La relation $\exp(\overline{z}) = \overline{\exp(z)}$ est démontrée pour tout $z \in \mathbb{C}$ . 

Exercice 4.7 

1 - Montrer que pour tout $z \in \mathbb{C}$ on a $|\exp(z)| = \mathrm{e}^{\mathcal{R}\mathrm{e}(z)}$ . 

2 - En déduire que $|\exp(z)| = 1$ si et seulement si $z$ est imaginaire pur. 

## 4.7.2 Fonctions trigonométriques circulaires et hyperboliques complexes

La fonction exponentielle complexe permet d'étendre de manière naturelle à C les fonctions circulaires et hyperboliques $^{(33)}$ de la variable réelle. Rappelons que pour tout réel x on a les formules d'Euler : 

$$
\cos (x) = \frac {\mathrm{e} ^ {\mathrm{i} x} + \mathrm{e} ^ {- \mathrm{i} x}}{2} \quad \text { et } \quad \sin (x) = \frac {\mathrm{e} ^ {\mathrm{i} x} - \mathrm{e} ^ {- \mathrm{i} x}}{2 \mathrm{i}},
$$

et les fonctions hyperboliques de la variable réelle sont définies par les relations : 

$$
\operatorname{ch} (x) = \frac {\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}{2} \quad \text { et } \quad \operatorname{sh} (x) = \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{2}.
$$

Il est alors naturel de définir les fonctions trigonométriques circulaires complexes et hyperboliques complexes de la manière suivante. 

## DÉFINITION 4.16

✗ On appelle fonction cosinus complexe et on note cos l'application 

$$
z \in \mathbb {C} \longmapsto {\frac {\exp (\mathrm{i} z) + \exp (- \mathrm{i} z)}{2}} \in \mathbb {C}.
$$

✗ On appelle fonction sinus complexe et on note sin l'application 

$$
z \in \mathbb {C} \longmapsto \frac {\exp (\mathrm{i} z) - \exp (- \mathrm{i} z)}{2 \mathrm{i}} \in \mathbb {C}.
$$

✗ On appelle fonction cosinus hyperbolique complexe et on note ch l'application 

$$
z \in \mathbb {C} \longmapsto \frac {\exp (z) + \exp (- z)}{2} \in \mathbb {C}.
$$

✗ On appelle fonction sinus hyperbolique complexe et on note sh l'application 

$$
z \in \mathbb {C} \longmapsto \frac {\exp (z) - \exp (- z)}{2} \in \mathbb {C}.
$$

Il résulte de manière directe de cette définition que les fonctions circulaires complexes et hyperboliques complexes sont liées par les relations suivantes pour tout $z \in \mathbb{C}$ : 

$$
\cos (z) = \operatorname{ch} (\mathrm{i} z)
$$

$$
\sin (z) = - \mathrm{i} \operatorname{sh} (\mathrm{i} z)
$$

$$
\operatorname{ch} (z) = \cos (\mathrm{i} z)
$$

$$
\operatorname{sh} (z) = - \mathrm{i} \sin (\mathrm{i} z)
$$

On a également les propriétés suivantes. 

✗ Les applications cosinus complexe et cosinus hyperbolique complexe sont des fonctions paires. Les applications sinus complexe et sinus hyperbolique complexe sont des fonctions impaires. 

✗ Les applications cosinus et sinus complexes sont des fonctions périodiques dont les périodes sont $2k\pi$ , $k \in Z$ . Les applications cosinus et sinus hyperboliques complexes sont des fonctions périodiques dont les périodes sont $2k\pi i$ , $k \in Z$ . 

PROPOSITION 4.21 Pour tout $z \in \mathbb{C}$ on $a$ 

$$
\cos (z) = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n) !} z ^ {2 n}, \quad \sin (z) = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} z ^ {2 n + 1},
$$

et 

$$
\operatorname{ch} (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n) !} z ^ {2 n}, \qquad \operatorname{sh} (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) !} z ^ {2 n + 1}.
$$

Démonstration Ces relations découlent de l'égalité $\exp(z) = \sum_{n=0}^{+\infty} \frac{1}{n!} z^n$ et de la définition 4.16. 

## Exemples

1. Résolvons dans $\mathbb{C}$ l'équation $\cos(z) = 0$ . D'après la définition de la fonction cosinus complexe, pour tout $z \in \mathbb{C}$ on a $\cos(z) = 0$ si et seulement si $\exp(-iz) = -\exp(iz)$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a 

$$
\begin{array}{c} \exp (- \mathrm{i} z) = - \exp (\mathrm{i} z) \iff \\ \mathrm{e} ^ {y} \cos (x) - \mathrm{i} \mathrm{e} ^ {y} \sin (x) = - \mathrm{e} ^ {- y} \cos (x) - \mathrm{i} \mathrm{e} ^ {- y} \sin (x). \end{array}\tag{9}
$$

Deux complexes égaux ayant même module, on déduit de la relation (9) que $e^{y} = e^{-y}$ . Cela implique que $e^{2y} = 1$ donc que y = 0. De la relation (9) on déduit alors, en identifiant les parties réelles, que $\cos(x) = -\cos(x)$ (on a toujours égalité des parties imaginaires). On a donc $\cos(x) = 0$ autrement dit $x = \frac{\pi}{2} + k\pi$ avec $k \in Z$ . L'ensemble des solutions de l'équation $\cos(z) = 0$ est $S = \left\{\frac{1}{2}\pi + k\pi ; k \in Z\right\}$ . 

Dans $\mathbb{C}$ , $\cos(z) = 0$ si et seulement s'il existe $k \in \mathbb{Z}$ tel que $z = \frac{1}{2}\pi + k\pi$ . 

2. Effectuons un raisonnement analogue pour déterminer l'ensemble des solutions dans $\mathbb{C}$ de l'équation $\operatorname{ch}(z) = 0$ . D'après la définition de la fonction cosinus hyperbolique complexe, pour tout $z \in \mathbb{C}$ on a $\operatorname{ch}(z) = 0$ si et seulement si $\exp(z) = -\exp(-z)$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a $\exp(z) = -\exp(-z)$ si et seulement si $\mathrm{e}^x \cos(y) + \mathrm{i} \mathrm{e}^x \sin(y) = -\mathrm{e}^{-x} \cos(y) + \mathrm{i} \mathrm{e}^{-x} \sin(y)$ . Deux complexes égaux ayant même module, on déduit de la relation précédente que $\mathrm{e}^x = \mathrm{e}^{-x}$ ce qui implique que $x = 0$ . On obtient alors, en identifiant les parties réelles, que $\cos(y) = -\cos(y)$ , autrement dit que $\cos(y) = 0$ . Par conséquent on a $y = \frac{\pi}{2} + k\pi$ avec $k \in \mathbb{Z}$ . L'ensemble des solutions de l'équation $\operatorname{ch}(z) = 0$ est donc $S = \left\{\frac{1}{2}\pi i + ik\pi ; k \in \mathbb{Z}\right\}$ . 

Dans $\mathbb{C}$ , $\operatorname{ch}(z) = 0$ si et seulement s'il existe $k \in \mathbb{Z}$ tel que $z = \frac{1}{2}\pi i + k\pi i$ . 

3. Résolvons dans $\mathbb{C}$ l'équation $\sin(z) = 2$ . D'après la définition de la fonction sinus complexe, pour tout $z \in \mathbb{C}$ on a $\sin(z) = 2$ si et seulement si $\exp (\mathrm{i}z) - \exp (-\mathrm{i}z) = 4\mathrm{i}$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a 

$$
\begin{array}{r c l} \exp (\mathrm{i} z) - \exp (- \mathrm{i} z) & = & \mathrm{e} ^ {- y} (\cos (x) + \mathrm{i} \sin (x)) - \mathrm{e} ^ {y} (\cos (x) - \mathrm{i} \sin (x)) \\ & = & \cos (x) (\mathrm{e} ^ {- y} - \mathrm{e} ^ {y}) + \mathrm{i} \sin (x) (\mathrm{e} ^ {- y} + \mathrm{e} ^ {y}) \\ & = & - 2 \cos (x) \operatorname{sh} (y) + 2 \mathrm{i} \sin (x) \operatorname{ch} (y). \end{array}
$$

On en déduit que $\sin(z) = 2$ si et seulement si $\cos(x)\operatorname{sh}(y) = 0$ et $\sin(x)\operatorname{ch}(y) = 2$ . Intéressons-nous à la première des deux conditions; on a $\cos(x)\operatorname{sh}(y) = 0$ si et seulement si $y = 0$ ou $x = \frac{\pi}{2} + k\pi$ , $k \in \mathbb{Z}$ . Si $y = 0$ alors $\sin(x)\operatorname{ch}(y) = 2$ devient $\sin(x) = 2$ et aucun réel $x$ ne satisfait cette relation. Si $x = \frac{\pi}{2} + k\pi$ avec $k \in \mathbb{Z}$ alors $\sin(x) = (-1)^{|k|}$ et $\sin(x)\operatorname{ch}(y) = 2$ devient $\operatorname{ch}(y) = (-2)^{|k|}$ . Comme la fonction cosinus hyperbolique est minorée par 1, il ne peut y avoir de solution que si l'entier naturel $|k|$ est pair; cette solution est $y = \operatorname{argch}(2)$ . Finalement, on en conclut que les solutions dans $\mathbb{C}$ de l'équation $\sin(z) = 2$ sont les complexes $z = \frac{\pi}{2} + 2\ell\pi + i\operatorname{argch}(2)$ avec $\ell \in \mathbb{Z}$ . 

Exercice 4.8 Résoudre dans C les équations suivantes : 

$$
1 - \sin (z) = 0
$$

$$
2 - \operatorname{sh} (z) = 0
$$

$$
3 - \cos (z) = i
$$

## DÉFINITION 4.17

$\mathbf{X}$ On appelle fonction tangente complexe et on note tan l'application définie pour tout $z \in \mathbb{C} \setminus \left\{\frac{1}{2}\pi + k\pi ; k \in \mathbb{Z}\right\}$ par 

$$
\tan (z) = \frac {\sin (z)}{\cos (z)}.
$$

✗ On appelle fonction tangente hyperbolique complexe et on note th l'application définie pour tout $z \in C \setminus \left\{\frac{1}{2}\pi i + k\pi i ; k \in Z\right\}$ par 

$$
\operatorname{th} (z) = \frac {\operatorname{sh} (z)}{\operatorname{ch} (z)}.
$$

La fonction tangente complexe (resp. tangente hyperbolique complexe) « prolonge » à C la fonction réelle de la variable réelle tangente (resp. tangente hyperbolique) au sens où si z désigne un complexe de partie imaginaire nulle ces deux fonctions prennent les mêmes valeurs. 

## Formulaire de trigonométrie circulaire complexe

Pour tout complexe $z$ , on obtient en utilisant la relation $a^{2}-b^{2}=(a-b)(a+b)$ , 

$$
\begin{array}{r c l} \cos^ {2} (z) + \sin^ {2} (z) & = & \frac {1}{4} \big ((\exp (\mathrm{i} z) + \exp (- \mathrm{i} z)) ^ {2} - (\exp (\mathrm{i} z) - \exp (- \mathrm{i} z)) ^ {2} \big) \\ & = & \exp (- \mathrm{i} z) \times \exp (\mathrm{i} z). \end{array}
$$

On en déduit la relation suivante : 

$$
\forall z \in \mathbb {C} \qquad \cos^ {2} (z) + \sin^ {2} (z) = 1
$$

De la même manière, en revenant à la définition des fonctions sinus et cosinus à l'aide de la fonction exponentielle complexe et en utilisant les propriétés de cette dernière, on montre pour tout $(z, z') \in \mathbb{C}^{2}$ les quatre relations suivantes, appelées formules d'addition des arcs : 

$$
\left| \begin{array}{l l l} \cos (z + z ^ {\prime}) & = & \cos (z) \cos (z ^ {\prime}) - \sin (z) \sin (z ^ {\prime}) \\ \cos (z - z ^ {\prime}) & = & \cos (z) \cos (z ^ {\prime}) + \sin (z) \sin (z ^ {\prime}) \\ \sin (z + z ^ {\prime}) & = & \sin (z) \cos (z ^ {\prime}) + \cos (z) \sin (z ^ {\prime}) \\ \sin (z - z ^ {\prime}) & = & \sin (z) \cos (z ^ {\prime}) - \cos (z) \sin (z ^ {\prime}) \end{array} \right|
$$

En prenant $z'$ égal à $z$ dans les égalités précédentes, on obtient les formules dites de doublement des arcs : 

$$
\begin{array}{r c l} \cos (2 z) & = & \cos^ {2} (z) - \sin^ {2} (z) = 2 \cos^ {2} (z) - 1 = 1 - 2 \sin^ {2} (z) \\ \sin (2 z) & = & 2 \cos (z) \sin (z) \end{array}
$$

Les formules suivantes se déduisent immédiatement des quatre formules $d'addition$ des arcs. Pour tout $(z, z') \in \mathbb{C}^2$ , 

$$
\boxed { \begin{array}{l l l} 2 \cos (z) \times \cos (z ^ {\prime}) & = & \cos (z + z ^ {\prime}) + \cos (z - z ^ {\prime}) \\ 2 \sin (z) \times \sin (z ^ {\prime}) & = & \cos (z - z ^ {\prime}) - \cos (z + z ^ {\prime}) \\ 2 \sin (z) \times \cos (z ^ {\prime}) & = & \sin (z + z ^ {\prime}) + \sin (z - z ^ {\prime}) \end{array} }
$$

En remplaçant $z$ par $\frac{1}{2}(z + z')$ et $z'$ par $\frac{1}{2}(z - z')$ dans les relations précédentes on obtient les relations : 

$$
\sin (z) + \sin (z ^ {\prime}) = 2 \sin \left(\frac {z + z ^ {\prime}}{2}\right) \cos \left(\frac {z - z ^ {\prime}}{2}\right)
$$

$$
\sin (z) - \sin \left(z ^ {\prime}\right) = 2 \sin \left(\frac {z - z ^ {\prime}}{2}\right) \cos \left(\frac {z + z ^ {\prime}}{2}\right)
$$

$$
\cos (z) + \cos \left(z ^ {\prime}\right) = 2 \cos \left(\frac {z + z ^ {\prime}}{2}\right) \cos \left(\frac {z - z ^ {\prime}}{2}\right)
$$

$$
\cos (z) - \cos \left(z ^ {\prime}\right) = - 2 \sin \left(\frac {z + z ^ {\prime}}{2}\right) \sin \left(\frac {z - z ^ {\prime}}{2}\right)
$$

## Formulaire de trigonométrie hyperbolique complexe

Pour tout $z\in\mathbb{C}$ , on a les relations suivantes qui s'obtiennent aisément à partir de la définition 4.16 : 

$$
\boxed { \begin{array}{r c l} \operatorname{ch} (z) + \operatorname{sh} (z) & = & \exp (z) \\ \operatorname{ch} (z) - \operatorname{sh} (z) & = & \exp (- z) \\ \operatorname{ch} ^ {2} (z) - \operatorname{sh} ^ {2} (z) & = & 1 \end{array} }
$$

Pour tout $(z, z') \in \mathbb{C}^2$ , on a les quatre relations suivantes : 

$$
\operatorname{ch} (z + z ^ {\prime}) = \operatorname{ch} (z) \operatorname{ch} (z ^ {\prime}) + \operatorname{sh} (z) \operatorname{sh} (z ^ {\prime})
$$

$$
\operatorname{ch} (z - z ^ {\prime}) = \operatorname{ch} (z) \operatorname{ch} (z ^ {\prime}) - \operatorname{sh} (z) \operatorname{sh} (z ^ {\prime})
$$

$$
\operatorname{sh} (z + z ^ {\prime}) = \operatorname{sh} (z) \operatorname{ch} (z ^ {\prime}) + \operatorname{ch} (z) \operatorname{sh} (z ^ {\prime})
$$

$$
\operatorname{sh} (z - z ^ {\prime}) = \operatorname{sh} (z) \operatorname{ch} (z ^ {\prime}) - \operatorname{ch} (z) \operatorname{sh} (z ^ {\prime})
$$

En prenant $z'$ égal à $z$ dans les égalités précédentes, on obtient : 

$$
\boxed { \begin{array}{l} \operatorname{ch} (2 z) = \operatorname{ch} ^ {2} (z) + \operatorname{sh} ^ {2} (z) = 2 \operatorname{ch} ^ {2} (z) - 1 = 1 + 2 \operatorname{sh} ^ {2} (z) \\ \operatorname{sh} (2 z) = 2 \operatorname{ch} (z) \operatorname{sh} (z) \end{array} }
$$

## Exercise 4.9

1 - Déterminer les ensembles de définition des fonctions complexes de la variable complexe suivantes : 

$$
f _ {1}: z \mapsto \frac {\sin (\mathcal {R e} (z))}{\operatorname{sh} (z)} \quad f _ {2}: z \mapsto \frac {\mathcal {R e} (\sin (z))}{\operatorname{sh} (z)} \quad f _ {3}: z \mapsto \frac {\sin (z)}{\mathcal {R e} (\operatorname{sh} (z))}.
$$

2 - En considérant des arcs paramétrés particuliers dans C, montrer que ces fonctions n'ont pas de limite dans C en 0. 

## 4.7.3 La fonction logarithme complexe

Dans le cadre des fonctions de la variable réelle, la fonction exponentielle définit une bijection de $\mathbb{R}$ dans $\mathbb{R}_{+}^{*}$ dont la bijection réciproque est la fonction logarithme. Nous allons voir que dans le cas des fonctions de la variable complexe, la fonction exponentielle complexe n'est pas injective sur $\mathbb{C}$ . 

Soient $w$ un nombre complexe de partie réelle $u$ et de partie imaginaire $v$ et $z$ un nombre complexe non nul tel que $\exp(w) = z$ . On a $\exp(w) = e^u \exp(iv)$ et $z = |z| \exp(i\text{Arg}(z))$ où Arg désigne la détermination principale de l'argument (i.e. $\text{Arg}(z) \in] - \pi, \pi]$ ). On déduit de la relation $e^u \exp(iv) = |z| \exp(i\text{Arg}(z))$ que $u$ est entièrement déterminé par $z$ via la relation $u = \ln(|z|)$ . Par contre, $v$ est égal à $\text{Arg}(z)$ modulo $2\pi$ . Cela implique que la fonction exponentielle complexe n'est pas une bijection sur $\mathbb{C}$ (alors que la fonction exponentielle réelle est une bijection de $\mathbb{R}$ dans $\mathbb{R}_+^*$ ). Si l'on fait le choix de prendre $v = \text{Arg}(z) (v \in] - \pi, \pi]$ ) alors on peut définir l'application : 

$$
L: z \in \mathbb {C} ^ {*} \longmapsto \ln (| z |) + \mathrm{iArg} (z) \in G
$$

$\mathrm{ou} G = \{w \in \mathbb{C}; \mathcal{I}\mathrm{m}(w) \in] - \pi, \pi]\}$ . Cette application vérifie : 

$$
\exp (L (z)) = z \quad \forall z \in \mathbb {C} ^ {*} \quad \text { et } \quad L (\exp (w)) = w \quad \forall w \in G.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/f1a251e8f312cbe7186d6b7ad0406082556df6df4724e8b9b2896bacf7d89659.jpg)



Fig. 7 Représentation graphique de l'ensemble de définition et de l'image de la fonction logarithme complexe.


Il s'agit donc de la bijection réciproque de la restriction à l'ensemble G de la fonction exponentielle. 

L'application $L$ présente la particularité de ne pas être continue sur son ensemble de définition $\mathbb{C}^*$ . Considérons en effet un complexe $z_0$ de partie réelle négative et de partie imaginaire nulle : $z_0 = x_0$ avec $x_0 \in \mathbb{R}_-^*$ . On a $L(z_0) = \ln(|z_0|) + \mathrm{iArg}(z_0) = \ln(-x_0) + \mathrm{i}\pi$ . Considérons un arc géométrique de paramétrisation $\phi : t \in \mathbb{R} \mapsto x_0 + it$ dont le support est une droite parallèle à l'axe des imaginaires contenant le point d'affixe $x_0$ . On a $\phi(0) = x_0$ et 

$$
L (\phi (t)) = \ln (| x _ {0} + \mathrm{i} t |) + \mathrm{iArg} (x _ {0} + \mathrm{i} t).
$$

Pour $t < 0$ , on a $\operatorname{Arg}(x_0 + \mathrm{i}t) \in] - \pi, -\frac{1}{2}\pi[$ et 

$$
\lim _ {t \to 0 ^ {-}} L (\phi (t)) = \ln (- x _ {0}) - \mathrm{i} \pi \neq L (x _ {0}).
$$

Comme la fonction Arg est continue $^{(34)}$ sur 

$$
\mathbb {C} ^ {\ddagger} = \mathbb {C} \setminus \{z \in \mathbb {C}; \mathcal {R e} (z) \leqslant 0 \text {et} \mathcal {I m} (z) = 0 \}
$$

et que la fonction $z \mapsto \ln |z|$ est continue sur $\mathbb{C}^*$ (donc sur $\mathbb{C}^\ddagger$ ), on en déduit que l'ensemble de continuité de $L$ est $\mathbb{C}^\ddagger$ . 

Ces considérations motivent la définition suivante. 

DÉFINITION 4.18 (Détermination principale du logarithme)
On appelle détermination principale du logarithme complexe (ou plus simplement logarithme complexe) l'application notée Log définie sur l'ensemble $C^{\dagger} = C \setminus \{z \in C ; Re(z) \leqslant 0 \text{ et } Im(z) = 0\} \text{ par}$ $\operatorname{Log}: z \in \mathbb{C}^{\dagger} \longmapsto \ln(|z|) + i\operatorname{Arg}(z) \in F$ où Arg désigne la détermination principale de l'argument : $\operatorname{Arg}(z) \in] - \pi, \pi[$ et $G = \{w \in C ; \operatorname{Im}(w) \in] - \pi, \pi[\}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/de64d6803dd81259f19118274638873a97c449bcac72ff9988ae949a4f4d9fa2.jpg)



Fig. 8 Représentation graphique de la partie réelle (à gauche) et de la partie imaginaire (à droite) de la fonction logarithme complexe.


## Remarques

1. Par construction, la fonction Log est une application continue sur $\mathbb{C}^{\ddagger}$ . 

2. Si $z_1, z_2$ et $z_1z_2$ appartiennent à $\mathbb{C}^\ddagger$ , on peut montrer qu'il existe un entier relatif $k$ tel que 

$$
\operatorname{Log} (z _ {1} z _ {2}) = \operatorname{Log} (z _ {1}) + \operatorname{Log} (z _ {2}) + 2 \mathrm{i} k \pi .
$$

Si de plus $\operatorname{Arg}(z_1) + \operatorname{Arg}(z_2) \in] - \pi, \pi]$ alors $^{(35)}$ : 

$$
\operatorname{Log} (z _ {1} z _ {2}) = \operatorname{Log} (z _ {1}) + \operatorname{Log} (z _ {2}).
$$

Rappelons, voir p. 175, que pour tout $n \in \mathbb{N}^{*}$ , on appelle détermination principale de la fonction racine $n$ -ième complexe l'application : 

$$
z \in \mathbb {C} ^ {*} \longmapsto \sqrt [ n ]{| z |} e ^ {\frac {i}{n} \operatorname{Arg} (z)}.
$$

Pour $z \in \mathbb{C}^{\ddagger}$ , on peut écrire : 

$$
\sqrt [ n ]{z} = \sqrt [ n ]{| z |} \mathrm{e} ^ {\frac {1}{n} \operatorname{Arg} (z)} = \exp \left(\frac {1}{\ln | z |} + \frac {\mathrm{i}}{n} \operatorname{Arg} (z)\right) = \exp (\frac {1}{n} \operatorname{Log} (z)).
$$

## 4.8 Suites et séries de fonctions complexes de la variable complexe

## 4.8.1 Suites de fonctions complexes de la variable complexe

Une suite de fonctions complexes de la variable complexe est une famille dénombrable (indicée par N) d'applications définies sur un même sous-ensemble Z de C à valeurs dans C. 

On dit que la suite d'applications $(f_n)_n$ converge simplement sur $Z$ vers l'application $f$ de $Z$ dans $\mathbb{C}$ si 

$$
\boxed {\forall z \in Z} \quad \forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {z, \varepsilon} \in \mathrm{N} \quad \forall n \in \mathrm{N} \quad (n \geqslant N _ {z, \varepsilon} \implies | f _ {n} (z) - f (z) | \leqslant \varepsilon).
$$

On remarquera que cette définition est identique à la définition 1 p. 71 de la convergence simple d'une suite de fonctions de la variable réelle, le module remplaçant la valeur absolue. 

De la même manière, en accord avec la définition 2 p. 73, on dit que la suite d'applications $(f_n)_n$ converge uniformément sur $Z$ vers l'application $f$ de $Z$ dans $\mathbb{C}$ , si 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \boxed {\forall z \in Z} \quad (n \geqslant N _ {\varepsilon} \implies | f _ {n} (z) - f (z) | \leqslant \varepsilon).
$$

On a le résultat suivant : si la suite d'applications $(f_{n})_{n}$ de Z dans C converge uniformément vers l'application f de Z dans C alors elle converge aussi simplement vers f sur Z. Ce résultat qui prolonge au cas de la variable complexe le théorème 2.1 p. 78 se démontre de la même manière : il suffit de considérer le module à chaque endroit où figurait la valeur absolue. 

Les façons de montrer qu'une suite de fonctions complexes de la variable complexe converge simplement ou uniformément sur un sous-ensemble $Z$ de $\mathbb{C}$ sont identiques à celles qui ont été présentées au chap. 2 dans le cas des de fonctions réelles de la variable réelle. Mentionnons en particulier, voir la proposition 2.2 p. 74, qu'une condition nécessaire et suffisante pour que la suite $(f_n)_n$ converge uniformément vers $f$ sur $Z$ est que la suite réelle de terme général 

$$
u _ {n} = \sup _ {z \in Z} | f _ {n} (z) - f (z) |
$$

converge vers 0. D'une manière générale, tous les résultats de la section 2.2 du chap. 2 restent valables dans le cas d'une suite de fonctions complexes de la variable complexe. Il suffit de considérer le module à la place de la valeur absolue. 

Concernant les propriétés de la limite d'une suite de fonctions de la variable complexe, on a le résultat suivant qui étend au cas des fonctions de la variable complexe le théorème 2.3 p. 86 et dont la preuve s'effectue de manière très semblable. 

<table><tr><td>PROPOSITION 4.22 Soient U un ouvert non vide de C, et <eq>(f_n)_n</eq> une suite d&#x27;applications de U dans C, convergeant uniformément sur U vers l&#x27;application f de U dans C. Si pour tout n ∈ N l&#x27;application fn est continue en z0 ∈ U (resp. sur U) alors f est continue en z0 (resp. sur U).</td></tr></table>

Signalons que les théorèmes 2.5 et 2.6 p. 92 donnant des conditions de dérivabilité de la limite d'une suite de fonctions de la variable réelle n'admettent pas d'énoncé sous la même forme dans le cas des suites de fonctions de la variable complexe. Cette distinction est liée aux propriétés très spéciales que possèdent les fonctions holomorphes. En particulier, la convergence uniforme d'une suite de fonctions $(f_n)_n$ de la variable complexe sur un ouvert connexe $U$ de $\mathbb{C}$ entraîne celle de la suite $(f_n')_n$ sur tout sous-ensemble fermé borné inclus dans $U$ . 

## 4.8.2 Séries de fonctions complexes de la variable complexe

Étant donné une suite d'applications $(f_n)_n$ définies sur un sous-ensemble non vide $Z$ de $\mathbb{C}$ , on appelle série d'applications de $Z$ dans $\mathbb{C}$ de terme général $f_n$ et on note $\sum_{n} f_n$ , le couple $((f_n)_{n \in \mathbb{N}}, (\phi_n)_{n \in \mathbb{N}})$ d'éléments de $S(Z, \mathbb{C}) \times S(Z, \mathbb{C})$ où $(\phi_n)_n$ est la suite d'applications de terme général $\phi_n = \sum_{k=0}^{n} f_k$ appelée suite des sommes partielles associée à la série $\sum_{n} f_n$ . 

On dit que la série d'applications $\sum_{n} f_{n}$ converge simplement sur $Z$ si la suite d'applications $(\phi_{n})_{n}$ converge simplement sur $Z$ . On appelle alors somme de la série d'applications $\sum_{n} f_{n}$ , la limite $\phi$ de la suite d'applications $(\phi_{n})_{n}$ et on note 

$$
\forall z \in Z \quad \phi (z) = \sum_ {n = 0} ^ {+ \infty} f _ {n} (z).
$$

On dit que la série d'applications $\sum_{n} f_{n}$ converge uniformément (resp. absolument) sur $Z$ si la suite d'applications $(\phi_{n})_{n}$ converge uniformément (resp. absolument) sur $Z$ . 

On dit que la série d'applications $\sum_{n} f_{n}$ de $Z$ dans $\mathbb{C}$ converge normalement sur $Z$ si la série numérique réelle $\sum_{n} u_{n}$ de terme général $u_{n} = \sup_{z \in Z} |f_{n}(z)|$ converge. 

Comme dans le cas des séries de fonctions de la variable réelle, l'étude de la convergence uniforme d'une série de fonctions de la variable complexe passe dans un premier temps par l'étude de la convergence normale. Si la série converge normalement sur un ensemble Z donné alors elle converge uniformément sur cet ensemble. Dans le cas où il n'y a pas convergence normale, on peut avoir recours au résultat suivant qui étend au cas des séries de fonctions de la variable complexe le théorème 3.6. 

THÉORÈME 4.3 (Règle d'Abel uniforme)
Soit $(f_n)_n$ une suite d'applications d'un sous-ensemble Z de C dans C dont le terme général est de la forme $f_n(z) = g_n(z) \times h_n(z)$ où $(g_n)_n$ est une suite d'applications de Z dans $\mathbb{R}_+^*$ et $(h_n)_n$ est une suite d'applications de Z dans C. Si,
1. pour tout $z \in Z$ fixé, la suite numérique réelle $(g_n(z))_n$ est une suite décroissante;
2. la suite d'applications $(g_n)_n$ converge uniformément sur Z vers l'application nulle;
3. il existe un réel positif M tel que : $\forall z \in Z \quad \forall n \in N \quad |\sum_{k=0}^{n} h_k(z)| \leqslant M$ ;
alors la série d'applications $\sum_n f_n$ converge uniformément sur Z. 


Comme dans le cas des séries de fonctions réelles, les liens d'implication entre les différents types de convergence peuvent être représentés de la manière suivante :


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/896b670186f86502568a8a288f0a95281b4f0c115a6b1d18d2be0ba44e2bbcd3.jpg)



Si l'on s'intéresse aux propriétés de la somme d'une série de fonctions de la variable complexe, on a le résultat suivant qui étend le théorème 3.7 p. 135 et qui se démontre d'une manière très semblable.



PROPOSITION 4.23 Soient U un ouvert non vide de C et $\sum_{n} f_{n}$ une série d'applications de U dans C convergeant uniformément sur U. Si pour tout $n \in N$ , l'application $f_{n}$ est continue en $z_{0} \in U$ (resp. sur U) alors la somme de la série $\phi : z \in U \mapsto \sum_{n=0}^{+\infty} f_{n}(z)$ est continue en $z_{0}$ (resp. sur U).


## 4.8.3 Continuité des fonctions usuelles de la variable complexe

La fonction exponentielle complexe a été définie comme la somme de la série $\sum_{n} \frac{1}{n!} z^{n}$ , voir la définition 4.15. La série d'applications $\sum_{n} f_{n}$ de terme général $f_{n}:z\in\mathbb{C}\mapsto\frac{1}{n!}z^{n}$ converge normalement sur la boule $D(0,R)$ pour tout $R\in\mathbb{R}_{+}^{*}$ puisque 

$$
\sup _ {z \in D (0, R)} | f _ {n} (z) | = \frac {1}{n !} R ^ {n}
$$

et le critère de D'Alembert permet d'établir que la série $\sum_{n} \frac{1}{n!} R^{n}$ converge. D'après la proposition 4.23, la fonction exponentielle complexe est continue sur la boule $D(0, R)$ pour tout $R \in \mathbb{R}_{+}^{*}$ , autrement dit elle est continue sur $\mathbb{C}$ . 

Il résulte alors de la définition 4.16 p. 209 et de la proposition 4.10 p. 191 que les fonctions sinus et sinus hyperbolique complexes, cosinus et cosinus hyperbolique complexes sont continues sur C. 

La proposition 4.23 permet également d'établir certains résultats concernant les limites des fonctions usuelles. Pour tout $z \in \mathbb{C}^*$ on a $\exp(z) = \sum_{n=0}^{+\infty} \frac{1}{n!} z^n$ et par conséquent 

$$
{\frac {\exp (z) - 1}{z}} = \sum_ {n = 0} ^ {+ \infty} {\frac {1}{(n + 1) !}} z ^ {n} = 1 + \sum_ {n = 1} ^ {+ \infty} {\frac {1}{(n + 1) !}} z ^ {n}.
$$

La série d'applications $\sum_{n} g_{n}$ de terme général $g_{n}: z \in \mathbb{C} \mapsto \frac{1}{(n+1)!} z^{n}$ convergeant normalement sur la boule $D(0, R)$ pour tout $R \in \mathbb{R}_{+}^{*}$ , on déduit de la proposition 4.23 que $\lim_{z \to 0} \sum_{n=1}^{+\infty} \frac{1}{(n+1)!} z^{n} = \sum_{n=1}^{+\infty} \lim_{z \to 0} \frac{1}{(n+1)!} z^{n} = 0$ . On a donc : 

$$
\boxed{\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\exp(z) - 1}{z} = 1.}
$$

Pour $z\in \mathbb{C}^*$ on a, 

$$
\frac {\sin (z)}{z} = \frac {\exp (\mathrm{i} z) - \exp (- \mathrm{i} z)}{2 \mathrm{i} z} = \exp (- \mathrm{i} z) \frac {\exp (2 \mathrm{i} z) - 1}{2 \mathrm{i} z}.
$$

Comme $\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\exp(2\mathrm{i}z) - 1}{2\mathrm{i}z} = \lim_{\substack{\zeta \to 0\\ \zeta \in \mathbb{C}}}\frac{\exp(\zeta) - 1}{\zeta} = 1$ et comme $\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\exp (-\mathrm{i}z) = 1,$ on en déduit que: 

$$
\boxed{\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\sin(z)}{z} = 1.}
$$

Pour $z \in \mathbb{C}^*$ on a $\operatorname{sh}(z) = -\mathrm{i}\sin (\mathrm{i}z)$ et 

$$
\frac {\operatorname{sh} (z)}{z} = - \frac {\mathrm{i} \sin (\mathrm{i} z)}{z} = \frac {\sin (\mathrm{i} z)}{\mathrm{i} z}.
$$

Comme $\lim_{z\to 0}\frac{\sin(iz)}{iz} = \lim_{\zeta \to 0}\frac{\sin(\zeta)}{\zeta}$ , on en déduit que 

$$
\boxed{\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\operatorname{sh}(z)}{z} = 1.}
$$

Compte tenu du fait que la fonction cosinus (resp. cosinus hyperbolique) est continue en 0 et prend la valeur 1 en 0, on déduit des relations précédentes que : 

$$
\boxed{\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\tan(z)}{z} = 1,\qquad \lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\operatorname{th}(z)}{z} = 1.}
$$

Enfin, pour tout $z \in \mathbb{C}$ on a $\cos(z) = \cos(2\frac{z}{2}) = 1 - 2\sin^2(\frac{z}{2})$ et par conséquent 

$$
\frac {\cos (z) - 1}{z ^ {2}} = - 2 \frac {\sin^ {2} (\frac {z}{2})}{z ^ {2}} = - \frac {1}{2} \left(\frac {\sin (\frac {z}{2})}{\frac {z}{2}}\right) ^ {2}.
$$

Comme $\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\sin(\frac{z}{2})}{\frac{z}{2}} = \lim_{\substack{\zeta \to 0\\ \zeta \in \mathbb{C}}}\frac{\sin(\zeta)}{\zeta} = 1$ , on en déduit que 

$$
\boxed {\lim _ {z \to 0 \atop z \in \mathbb {C}} \frac {\cos (z) - 1}{z ^ {2}} = - \frac {1}{2}.}
$$

De plus, comme $\operatorname{ch}(z) = \cos (\mathrm{i}z)$ on a 

$$
\frac {\operatorname{ch} (z) - 1}{z ^ {2}} = - \frac {\cos (\mathrm{i} z) - 1}{(\mathrm{i} z) ^ {2}}
$$

et puisque $\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\cos(iz) - 1}{(iz)^2} = \lim_{\substack{\zeta \to 0\\ \zeta \in \mathbb{C}}}\frac{\cos(\zeta) - 1}{\zeta^2} = -\frac{1}{2}$ , on en déduit que 

$$
\boxed{\lim_{\substack{z\to 0\\ z\in \mathbb{C}}}\frac{\operatorname{ch}(z) - 1}{z^{2}} = \frac{1}{2}.}
$$

## 4.9 Exercices de synthèse

## Exercice 4.10

1 - Soit $z$ un nombre complexe de partie réelle $x$ et de partie imaginaire $y$ . 

a) Exprimer $|\sin(z)|$ à l'aide des fonctions réelles de la variable réelle sinus, cosinus, sinus hyperbolique et cosinus hyperbolique en $x$ et $y$ . 

b) En déduire que $|\operatorname{sh}(y)| \leqslant |\sin(z)| \leqslant \operatorname{ch}(y)$ . 

c) Montrer que les fonction sinus et cosinus ne sont pas bornées sur $\mathbb{C}$ . 

2 - Montrer que pour tout $z \in \mathbb{C}$ on a $|\cos(z)|^2 + |\sin(z)|^2 \geqslant 1$ et que l'égalité a lieu uniquement si $z$ est réel. 

3 - a) Montrer que la série de fonctions complexes $\sum_{n} f_{n}$ de terme général $f_{n}: z \mapsto \frac{1}{n^{2}} \sin\left(\frac{z}{n^{2}}\right)$ converge absolument dans $\mathbb{C}$ . 

On désigne par $f$ l'application de $\mathbb{C}$ dans $\mathbb{C}$ qui est la somme de cette série. 

b) Montrer que cette série ne converge pas normalement sur $\mathbb{C}$ mais qu'elle converge normalement sur le disque $D(0,R)$ pour tout $R\in\mathbb{R}_{+}$ . 

c) Justifier que $f$ est une application continue sur $\mathbb{C}$ . 

## 4.10 Solutions des exercices

## SOLUTION DE L'EXERCICE 4.1

Considérons la boule ouverte $D(z_0, r_0)$ où $z_0 \in \mathbb{C}$ et $r_0 \in \mathbb{R}_+^*$ et montrons que pour tout $z_1 \in D(z_0, r_0)$ , il existe $r_1 \in \mathbb{R}_+^*$ tel que la boule ouverte $D(z_1, r_1)$ soit incluse dans $D(z_0, r_0)$ . 

Pour $z_1 \in D(z_0, r_0)$ posons $r_1 = r_0 - |z_0 - z_1|$ . Quel que soit $z \in D(z_1, r_1)$ on a $|z - z_1| < r_1$ et 

$$
\left| z - z _ {0} \right| \leqslant \left| z - z _ {1} \right| + \left| z _ {1} - z _ {0} \right| <   r _ {1} + \left| z _ {1} - z _ {0} \right| = r _ {0},
$$

ce qui signifie que $z \in D(z_{0}, r_{0})$ . On en déduit que pour tout $z_{1} \in D(z_{0}, r_{0})$ , la boule ouverte $D(z_{1}, r_{1})$ avec $r_{1} = r_{0} - |z_{0} - z_{1}|$ est incluse dans $D(z_{0}, r_{0})$ et on peut en conclure que toute boule ouverte de C est un ensemble ouvert. 

## SOLUTION DE L'EXERCICE 4.2

1 - Pour tous complexes $z$ et $z_0$ on a 

$$
\left| f _ {1} (z) - f _ {1} \left(z _ {0}\right) \right| = \left| \operatorname{Re} (z) - \operatorname{Re} \left(z _ {0}\right) \right| \leqslant \left| z - z _ {0} \right|.
$$

On en déduit que pour tout réel $\varepsilon$ strictement positif fixé, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z - z_0| \leqslant \eta$ alors $|f_1(z) - f_1(z_0)| \leqslant \varepsilon$ . 

2 - Pour tous complexes $z$ et $z_0$ on a 

$$
\left| f _ {2} (z) - f _ {2} \left(z _ {0}\right) \right| = \cdot \left| \mathcal {I} \mathrm{m} (z) - \mathcal {I} \mathrm{m} \left(z _ {0}\right) \right| \leqslant \left| z - z _ {0} \right|.
$$

On en déduit que pour tout réel $\varepsilon$ strictement positif fixé, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z - z_0| \leqslant \eta$ alors $|f_2(z) - f_2(z_0)| \leqslant \varepsilon$ . 

3 - Pour tous complexes $z$ et $z_0$ on a 

$$
| f _ {3} (z) - f _ {3} (z _ {0}) | = | \overline {{z}} - \overline {{z _ {0}}} | = | \overline {{z - z _ {0}}} | = | z - z _ {0} |.
$$

On en déduit que pour tout réel $\varepsilon$ strictement positif fixé, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z - z_0| \leqslant \eta$ alors $|f_3(z) - f_3(z_0)| \leqslant \varepsilon$ . 

4 - La seconde inégalité triangulaire implique que pour tous complexes $z$ et $z_{0}$ on a 

$$
\left| f _ {4} (z) - f _ {4} \left(z _ {0}\right) \right| = \left| \left| z \right| - \left| z _ {0} \right| \right| \leqslant \left| z - z _ {0} \right|.
$$

On en déduit que pour tout réel $\varepsilon$ strictement positif fixé, il existe un réel strictement positif $\eta$ (prendre par exemple $\eta = \varepsilon$ ) tel que si $|z - z_0| \leqslant \eta$ alors $|f_4(z) - f_4(z_0)| \leqslant \varepsilon$ . 

## SOLUTION DE L'EXERCICE 4.3

Supposons que $z_0 \neq 0$ et considérons un premier arc géométrique qui est la droite passant par $z_0$ et qui est parallèle à l'axe des réels. Cet arc admet pour paramétrisation $\phi_1 : t \in \mathbb{R} \mapsto z_0 + t$ . En désignant par $x_0$ la partie réelle de $z_0$ et par $y_0$ sa partie imaginaire, on obtient pour tout réel $t$ non nul, 

$$
\begin{array}{r c l} f (\phi_ {1} (t)) & = & \frac {| z _ {0} + t | - | z _ {0} |}{t} = \frac {1}{t} \left(\sqrt {(x _ {0} + t) ^ {2} + y _ {0} ^ {2}} - \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}\right) \\ & = & \frac {2 x _ {0} + t}{\sqrt {(x _ {0} + t) ^ {2} + y _ {0} ^ {2}} + \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}}. \end{array}
$$

On a donc 

$$
\lim _ {t \to 0} f (\phi_ {1} (t)) = \frac {x _ {0}}{\sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}}.
$$

Considérons à présent un arc géométrique qui est la droite passant par $z_{0}$ et qui est parallèle à l'axe des imaginaires. Cet arc admet pour paramétrisation $\phi_{2}: t \in \mathbb{R} \mapsto z_{0} + it$ . On obtient pour tout réel $t$ non nul, 

$$
\begin{array}{r c l} f (\phi_ {2} (t)) & = & \frac {| z _ {0} + t | - | z _ {0} |}{\mathrm{i} t} = \frac {1}{\mathrm{i} t} \left(\sqrt {x _ {0} ^ {2} + (y _ {0} + t) ^ {2}} - \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}\right) \\ & = & \frac {2 y _ {0} + t}{\mathrm{i} \sqrt {x _ {0} ^ {2} + (y _ {0} + t) ^ {2}} + \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}}. \end{array}
$$

On a donc 

$$
\lim _ {t \to 0} f (\phi_ {2} (t)) = \frac {y _ {0}}{\mathrm{i} \sqrt {x _ {0} ^ {2} + y _ {0} ^ {2}}}.
$$

Puisque la limite est différente selon les deux arcs paramétrés considérés, $f$ n'a pas de limite en $z_0$ . 

Si $z_{0}=0$ , on a $f:z\in\mathbb{C}^{*}\mapsto|z|/z$ . Considérons un arc géométrique qui est l'axe des réels de paramétrisation $\phi_{3}:t\in\mathbb{R}\mapsto t$ . Pour tout réel $t$ non nul, on a 

$$
f (\phi_ {3} (t)) = \frac {| t |}{t} = \left\{ \begin{array}{l l} 1 & \text { si } t > 0 \\ - 1 & \text { si } t <   0 \end{array} \right..
$$

La fonction $f \circ \phi_3$ n'ayant pas de limite en 0, $f$ n'a pas non plus de limite en 0. 

## SOLUTION DE L'EXERCICE 4.4

Supposons que $\phi$ soit continue en $t_0 \in ]a, b[$ i.e. supposons que 

$$
\forall \varepsilon_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {1} \in \mathbb {R} _ {+} ^ {*} \quad \dot {\forall t} \in ] a, b [ \quad \left(| t - t _ {0} | \leqslant \eta_ {1} \Longrightarrow | \phi (t) - \phi (t _ {0}) | \leqslant \varepsilon_ {1}\right).\tag{10}
$$

et supposons que $f$ soit continue en $z_0 = \phi(t_0)$ , i.e. supposons que 

$$
\forall \varepsilon_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta_ {2} \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in U \quad \left(| z - z _ {0} | \leqslant \eta_ {2} \Longrightarrow | f (z) - f (z _ {0}) | \leqslant \varepsilon_ {2}\right).\tag{11}
$$

Pour montrer que $f \circ \phi$ est continue en $t_0$ , il faut montrer que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall t \in ] a, b [ \quad \left(| t - t _ {0} | \leqslant \eta \Longrightarrow | f (\phi (t)) - f (\phi (t _ {0}) | \leqslant \varepsilon\right).\tag{12}
$$

Soit $\varepsilon$ un réel strictement positif fixé, $t$ un élément de $]a, b[$ et $z = \phi(t)$ un élément de $U$ . D'après (11) considérée avec $\varepsilon_2 = \varepsilon$ , il existe $\eta_2 \in \mathbb{R}_+^*$ tel que si $|z - z_0| = |\phi(t) - \phi(t_0)| \leqslant \eta_2$ alors $|f(z) - f(z_0)| = |f(\phi(t)) - f(\phi(t_0))| \leqslant \varepsilon$ . D'après l'assertion (10) considérée avec $\varepsilon_1 = \eta_2$ , il existe $\eta_1 \in \mathbb{R}_+^*$ tel que si $|t - t_0| \leqslant \eta_1$ alors $|\phi(t) - \phi(t_0)| \leqslant \eta_2$ . On en déduit que si $t \in ]a, b[$ est tel que $|t - t_0| \leqslant \eta_1$ alors $|f(\phi(t)) - f(\phi(t_0))| \leqslant \varepsilon$ . L'assertion (12) est démontrée. 

## SOLUTION DE L'EXERCICE 4.5

1 - Si z et $z_{0}$ désignent deux complexes distincts et n un entier supérieur ou égal à 2 on a : 

$$
f (z) - f (z _ {0}) = z ^ {n} - z _ {0} ^ {n} = (z - z _ {0}) (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \ldots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1}).
$$

On en déduit que : 

$$
\Delta_ {z _ {0}} (z) = \frac {z ^ {n} - z _ {0} ^ {n}}{z - z _ {0}} = z ^ {n - 1} + z _ {0} z ^ {n - 2} + \ldots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n}
$$

et $\lim_{z\to z_0}\Delta_{z_0}(z) = nz_0^{n - 1}$ . 

L'application $f$ est donc holomorphe sur $\mathbb{C}$ et admet pour dérivée l'application $f': z \in \mathbb{C} \mapsto nz^{n-1}$ . Les cas $n = 0$ et $n = 1$ sont triviaux. 

2 - Pour $z_0 \in \mathbb{C}$ , la quantité $\Delta_{z_0}(z) = \frac{|z| - |z_0|}{z - z_0}$ n'a pas de limite lorsque $z$ tend vers $z_0$ , voir l'exercice 4.3. On en déduit que l'application $z \in \mathbb{C} \mapsto |z|$ n'est holomorphe nulle part $z_0 \in \mathbb{C}$ . 

## SOLUTION DE L'EXERCICE 4.6

Pour tout $z \in \mathbb{C}$ , d'après la proposition 4.20, on a 

$$
\exp (z) = \mathrm{e} ^ {x} \cos (y) + \mathrm{ie} ^ {x} \sin (y).
$$

On en déduit que le complexe $\exp(z)$ de partie réelle $x$ et de partie imaginaire $y$ est un réel si et seulement si $\mathrm{e}^x\sin(y)=0$ . Comme la fonction exponentielle ne s'annule pas sur $\mathbb{R}$ , cette relation est vraie si et seulement s'il existe $k\in\mathbb{Z}$ tel que $y=k\pi$ . Les complexes pour lesquels $\exp(z)$ est un réel sont donc tous les complexes dont la partie imaginaire est multiple de $\pi$ . 

Par ailleurs, $\exp(z)$ est un imaginaire pur si et seulement si $e^x\cos(y) = 0$ , autrement dit, si $\cos(y) = 0$ . On en déduit que $\exp(z)$ est un imaginaire pur si et seulement s'il existe $k \in \mathbb{Z}$ tel que $\mathcal{Im}(z) = (2k + 1)\pi/2$ . 

## SOLUTION DE L'EXERCICE 4.7

1 - Pour tout $z \in \mathbb{C}$ , on a 

$$
\begin{array}{r c l} | \exp (z) | ^ {2} & = & \exp (z) \times \overline {{\exp (z)}} = \exp (z) \times \exp (\overline {{z}}) \\ & = & \exp (z + \overline {{z}}) = \exp (2 \mathcal {R e} (z)) = \exp (\mathcal {R e} (z)) ^ {2} = \left(\mathrm{e} ^ {\mathcal {R e} (z)}\right) ^ {2}. \end{array}
$$

De plus, comme $|\exp(z)|$ et $e^{\mathcal{R}e(z)}$ sont deux réels positifs, la relation $|\exp(z)|^2 = (e^{\mathcal{R}e(z)})^2$ est équivalente à $|\exp(z)| = e^{\mathcal{R}e(z)}$ . 

2 - La relation précédente indique que $|\exp(z)| = 1$ si et seulement si $e^{\mathcal{R}e(z)} = 1$ . D'après les propriétés de la fonction exponentielle réelle, ceci équivaut à $\mathcal{R}e(z) = 0$ , autrement dit à ce que $z$ soit un imaginaire pur. 

## SOLUTION DE L'EXERCICE 4.8

1 - D'après la définition de la fonction sinus complexe, pour tout $z \in \mathbb{C}$ on a $\sin(z) = 0$ si et seulement si $\exp(-iz) = \exp(iz)$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a $\exp(-iz) = \exp(iz)$ si et seulement si 

$$
\mathrm{e} ^ {y} \cos (x) - \mathrm{ie} ^ {y} \sin (x) = \mathrm{e} ^ {- y} \cos (x) + \mathrm{ie} ^ {- y} \sin (x).\tag{13}
$$

Deux complexes égaux ayant même module, on déduit de la relation (13) que $e^{y} = e^{-y}$ . Ceci implique que $e^{2y} = 1$ donc que y = 0. De la relation (13) on déduit alors en identifiant les parties imaginaires que $\sin(x) = \sin(x)$ (on a toujours égalité des parties réelles). On a donc $2\sin(x) = 0$ et par conséquent les réels x solutions sont tous les réels de la forme $x = k\pi$ avec $k \in Z$ . Finalement l'ensemble des solutions de l'équation $\sin(z) = 0$ est $S = \{k\pi ; k \in Z\}$ . 

2 - Effectuons un raisonnement analogue pour déterminer l'ensemble des solutions dans $\mathbb{C}$ de l'équation $\operatorname{sh}(z) = 0$ . D'après la définition de la fonction sinus hyperbolique complexe, pour tout $z \in \mathbb{C}$ on a $\operatorname{sh}(z) = 0$ si et seulement si $\exp(z) = \exp(-z)$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a $\exp(z) = \exp(-z)$ si et seulement si 

$$
\mathrm{e} ^ {x} \cos (y) + \mathrm{ie} ^ {x} \sin (y) = \mathrm{e} ^ {- x} \cos (y) - \mathrm{ie} ^ {- x} \sin (y).\tag{14}
$$

Deux complexes égaux ayant même module, on déduit de la relation (14) que $e^{x} = e^{-x}$ ce qui implique que x = 0. De la relation (14) on déduit alors en identifiant les parties réelles que $\sin(y) = -\sin(y)$ autrement dit que $\sin(y) = 0$ . Par conséquent on a $y = k\pi$ avec $k \in Z$ . L'ensemble des solutions de l'équation $\operatorname{sh}(z) = 0$ est donc $S = \{ik\pi ; k \in Z\}$ . 

3 - D'après la définition de la fonction cosinus complexe, pour tout $z \in \mathbb{C}$ on a $\cos(z) = i$ si et seulement si $\exp(iz) + \exp(-iz) = 2i$ . Désignons par $x$ la partie réelle de $z$ et par $y$ sa partie imaginaire. On a 

$$
\begin{array}{r c l} \exp (\mathrm{i} z) + \exp (- \mathrm{i} z) & = & \mathrm{e} ^ {- y} (\cos (x) + \mathrm{i} \sin (x)) + \mathrm{e} ^ {y} (\cos (x) - \mathrm{i} \sin (x)) \\ & = & \cos (x) (\mathrm{e} ^ {- y} + \mathrm{e} ^ {y}) + \mathrm{i} \sin (x) (\mathrm{e} ^ {- y} - \mathrm{e} ^ {y}) \\ & = & 2 \cos (x) \operatorname{ch} (y) - 2 \mathrm{i} \sin (x) \operatorname{sh} (y). \end{array}
$$

On en déduit que l'on a $\cos(z) = i$ si et seulement si $\cos(x)\operatorname{ch}(y) = 0$ et $\sin(x)\operatorname{sh}(y) = -1$ . Intéressons-nous à la première des deux conditions; on a $\cos(x)\operatorname{ch}(y) = 0$ si et seulement si $x = \frac{\pi}{2} + k\pi$ , $k \in \mathbb{Z}$ car la fonction cosinus hyperbolique réelle est minorée par 1. Pour $x = \frac{\pi}{2} + k\pi$ avec $k \in \mathbb{Z}$ , la seconde relation devient $(-1)^{|k|}\operatorname{sh}(y) = -1$ . Si l'entier naturel $|k|$ est impair, on obtient $y = \argsh(1)$ et si $|k|$ est pair, on obtient $y = \argsh(-1)$ . Comme la fonction argsh est impaire, on a $\argsh(-1) = -\argsh(1)$ et on peut regrouper les deux cas en exprimant la solution $y$ sous la forme $y = (-1)^{|k|+1}\argsh(1)$ . Finalement, on en conclut que les solutions dans $\mathbb{C}$ de l'équation $\cos(z) = i$ sont les complexes $z = \frac{\pi}{2} + k\pi - i(-1)^{|k|}\argsh(1)$ avec $k \in \mathbb{Z}$ . 

## SOLUTION DE L'EXERCICE 4.9

1 - a) $f_1$ et $f_2$ sont définies en tout $z \in \mathbb{C}$ tel que $\text{sh}(z) \neq 0$ . Or on a vu dans l'exercice 4.8 que $\text{sh}(z) = 0$ si et seulement si $z = ik\pi$ avec $k \in \mathbb{Z}$ . Les fonctions $f_1$ et $f_2$ sont donc définies sur $\mathbb{C} \setminus i\pi\mathbb{Z}$ . 

b) $f_3$ est définie en tout $z \in \mathbb{C}$ telle que $\mathcal{Re}(sh(z)) \neq 0$ . Soit $z$ un complexe de partie réelle $x$ et de partie imaginaire $y$ . On a d'après le formulaire de trigonométrie hyperbolique complexe : 

$$
\operatorname{sh} (z) = \operatorname{sh} (x + \mathrm{i} y) = \operatorname{sh} (x) \operatorname{ch} (\mathrm{i} y) + \operatorname{ch} (x) \operatorname{sh} (\mathrm{i} y).
$$

Comme $\operatorname{ch}(\mathrm{i}y) = \cos(\mathrm{i}^2y) = \cos(y)$ et $\operatorname{sh}(\mathrm{i}y) = -\mathrm{i}\sin(\mathrm{i}^2y) = \mathrm{i}\sin(y)$ , on a $\operatorname{sh}(z) = \operatorname{sh}(x)\cos(y) + \mathrm{i}\sin(y)\operatorname{ch}(x)$ . On a par conséquent $\mathcal{Re}(sh(z)) = 0$ si et seulement si $\operatorname{sh}(x)\cos(y) = 0$ , c'est à dire si $x = 0$ ou si $y = \frac{\pi}{2} + k\pi$ , $k \in \mathbb{Z}$ . L'ensemble de définition de $f_3$ est donc $\mathbb{C} \setminus E$ où 

$$
E = \{z \in \mathbb {C}; \mathcal {R e} (z) = 0 \} \cup \{z \in \mathbb {C}; \exists k \in \mathbb {Z} \mathcal {I m} (z) = \frac {\pi}{2} + k \pi \}.
$$

2 - a) Considérons l'arc paramétré $\phi: t \in \mathbb{R} \mapsto t \in \mathbb{C}$ dont l'image est l'axe des réels. On a $\phi(0) = 0$ et pour $t \in \mathbb{R}^*$ , on obtient 

$$
f _ {1} (\phi (t)) = \frac {\sin (t)}{\operatorname{sh} (t)} = \frac {\sin (t)}{t} \left(\frac {\operatorname{sh} (t)}{t}\right) ^ {- 1}
$$

Comme $\lim_{t\to 0}\frac{\sin(t)}{t} = \lim_{t\to 0}\frac{\operatorname{sh}(t)}{t} = 1$ , on en déduit que $\lim_{t\to 0}\frac{f_1(\phi(t))}{t\in\mathfrak{R}} = 1$ et par conséquent que si $f_{1}$ a une limite en 0 ce ne peut être que 1. Considérons à présent l'arc paramétré $\phi : t\in] - 1,1[\mapsto i\pi t$ . On a $\phi(0) = 0$ et pour $t\in] - 1,0[\cup]0,1[$ on obtient 

$$
f _ {1} (\phi (t)) = \frac {\sin (\mathcal {R e} (\mathrm{i} \pi t))}{\operatorname{sh} (\mathrm{i} \pi t)} = 0.
$$

On en déduit que $\lim_{\substack{t\to 0\\ t\in \mathbb{R}}}f_1(\phi (t)) = 0$ ce qui permet de conclure que $f_{1}$ n'a pas de limite en 0. 

b) Considérons l'arc paramétré $\phi : t \in \mathbb{R} \mapsto t \in \mathbb{C}$ dont l'image est l'axe des réels. On a $\phi(0) = 0$ et pour $t \in \mathbb{R}^*$ on obtient 

$$
f _ {2} (\phi (t)) = \frac {\sin (t)}{\operatorname{sh} (t)} = \frac {\sin (t)}{t} \left(\frac {\operatorname{sh} (t)}{t}\right) ^ {- 1}
$$

Comme $\lim_{t\to 0}\frac{\sin(t)}{t} = \lim_{t\to 0}\frac{\operatorname{sh}(t)}{t} = 1$ , on en déduit que $\lim_{t\to 0}\frac{f_2(\phi(t))}{t\in\mathfrak{R}} = 1$ et par conséquent que si $f_{2}$ a une limite en 0 ce ne peut être que 1. Considérons à présent l'arc paramétré $\phi : t\in] - 1,1[\mapsto i\pi t$ . On a $\phi(0) = 0$ et pour $t\in] - 1,0[\cup]0,1[$ on obtient 

$$
f _ {2} (\phi (t)) = \frac {\mathcal {R e} (\sin (\mathrm{i} \pi t))}{\operatorname{sh} (\mathrm{i} \pi t)}.
$$

Or $\sin (\mathrm{i}\pi t) = -\mathrm{i}\operatorname {sh}(\mathrm{i}^2\pi t) = \mathrm{i}\operatorname {sh}(\pi t)$ est un imaginaire pour donc $f_{2}(\phi (t)) = 0$ . On en déduit que $\lim_{\substack{t\to 0\\ t\in \mathbb{R}}}f_2(\phi (t)) = 0$ ce qui permet de conclure que $f_{2}$ n'a pas de limite en 0. 

c) Considérons l'arc paramétré $\phi : t \in \mathbb{R} \mapsto t \in \mathbb{C}$ dont l'image est l'axe des réels. On a $\phi(0) = 0$ et pour $t \in \mathbb{R}^*$ on obtient 

$$
f _ {3} (\phi (t)) = \frac {\sin (t)}{\operatorname{sh} (t)} = \frac {\sin (t)}{t} \left(\frac {\operatorname{sh} (t)}{t}\right) ^ {- 1}
$$

Comme $\lim_{t\to 0\atop t\in \mathbb{R}}\frac{\sin(t)}{t} = \lim_{t\to 0\atop t\in \mathbb{R}}\frac{\operatorname{sh}(t)}{t} = 1$ , on en déduit que $\lim_{t\to 0\atop t\in \mathbb{R}}f_3(\phi (t)) = 1$ et par conséquent que si $f_{3}$ a une limite en 0 ce ne peut être que 1. 

Considérons à présent l'arc paramétré $\phi : t \in] - 1, 1[\mapsto t + it$ . On a $\phi(0) = 0$ et pour $t \in] - 1,, 1[$ on obtient 

$$
f _ {3} (\phi (t)) = \frac {\sin (t + \mathrm{i} t)}{\mathcal {R e} (\mathrm{sh} (t + \mathrm{i} t))}.
$$

$\operatorname{Or} \operatorname{sh}(t + \mathrm{i}t) = \operatorname{sh}(t) \operatorname{ch}(\mathrm{i}t) + \operatorname{ch}(t) \operatorname{sh}(\mathrm{i}t) = \operatorname{sh}(t) \cos(t) + \mathrm{i} \sin(t) \operatorname{ch}(t)$ $\operatorname{et} \sin(t + \mathrm{i}t) = \sin(t) \cos(\mathrm{i}t) + \cos(t) \sin(\mathrm{i}t) = \sin(t) \operatorname{ch}(t) + \mathrm{i} \cos(t) \operatorname{sh}(t)$ donc 

$$
f _ {3} (\phi (t)) = \frac {\sin (t) \operatorname{ch} (t)}{\operatorname{sh} (t) \cos (t)} + \mathrm{i}.
$$

On en déduit que $\lim_{\substack{t\to 0\\ t\in \mathbb{R}}}f_3(\phi (t)) = 1 + \mathrm{i}$ ce qui permet de conclure que $f_{3}$ n'a pas de limite en 0. 

## SOLUTION DE L'EXERCICE 4.10

1 - a) Soit $z$ un complexe de partie réelle $x$ et de partie imaginaire $y$ . On a 

$$
\sin (z) = \sin (x + \mathrm{i} y) = \sin (x) \cos (\mathrm{i} y) + \sin (\mathrm{i} y) \cos (x).
$$

Or $\cos (\mathrm{i}y) = \frac{1}{2}\left(\exp (\mathrm{i}^2 y) + \exp (-\mathrm{i}^2 y)\right) = \frac{1}{2}\left(\exp (-y) + \exp (y)\right) = \operatorname {ch}(y)$ et $\sin (\mathrm{i}y) = \operatorname {ish}(y)$ donc $\sin (z) = \sin (x)\operatorname {ch}(y) + \operatorname {ish}(y)\cos (x)$ . On en déduit que: 

$$
| \sin (z) | ^ {2} = \sin (x) ^ {2} \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} \cos (x) ^ {2} = \operatorname{ch} (y) ^ {2} - \cos (x) ^ {2} = \sin (x) ^ {2} + \operatorname{sh} (y) ^ {2},
$$

b) Comme $\cos(x)^2 \geqslant 0$ , on en déduit que $|\sin(z)|^2 \leqslant \operatorname{ch}(y)^2$ et comme $\sin(x)^2 \geqslant 0$ , on en déduit que $|\sin(z)|^2 \geqslant \operatorname{sh}(y)^2$ . On en conclut que pour tout $z \in \mathbb{C}$ on a $|\operatorname{sh}(y)| \leqslant |\sin(z)| \leqslant |\operatorname{ch}(y)|$ et comme la fonction ch est positive, on a $|\operatorname{ch}(y)| = \operatorname{ch}(y)$ . 

c) Pour montrer que la fonction sinus complexe n'est pas bornée sur C, il faut montrer que $^{(36)}$ 

$$
\forall M \in \mathbb {R} _ {+} ^ {*} \quad \exists z \in \mathbb {C} \quad | \sin (z) | > M.\tag{15}
$$

Soit $M$ un réel strictement positif fixé et $z$ le complexe 2i $\operatorname{argsh}(M)$ . On a $|\sin(z)| \geqslant |\operatorname{sh}(\mathcal{Im}(z))| = |\operatorname{sh}(2\operatorname{argsh}(M))|$ . Comme $M$ est strictement positif, $\operatorname{argsh}(M)$ est lui aussi strictement positif et 2 $\operatorname{argsh}(M) > \operatorname{argsh}(M)$ . Comme la fonction sinus hyperbolique est strictement croissante et à valeurs positives sur $\mathbb{R}_{+}^{*}$ , on en déduit que : 

$$
| \operatorname{sh} (2 \operatorname{argsh} (M)) | = \operatorname{sh} (2 \operatorname{argsh} (M)) > \operatorname{sh} (\operatorname{argsh} (M)) = M.
$$

L'assertion est établie pour tout $M \in \mathbb{R}_{+}^{*}$ . Si $M = 0$ , le complexe $z = \frac{\pi}{2}$ vérifie $|\sin(z)| = 1 > 0 = M$ . On peut donc en conclure que la fonction sinus complexe n'est pas bornée sur $\mathbb{C}$ . Comme pour tout $z \in \mathbb{C}$ on a $\cos(z)^{2} = 1 - \sin(z)^{2}$ , on en déduit en utilisant la seconde inégalité triangulaire que 

$$
| \cos (z) | ^ {2} = | \cos (z) ^ {2} | = | 1 - \sin (z) ^ {2} | \geqslant | 1 - | \sin (z) | ^ {2} |.
$$

Soit $M' \in \mathbb{R}_+^*$ ; d'après l'assertion (15) considérée avec le réel $M = \sqrt{M'} + 1$ , on peut trouver un complexe $z_M$ tel que $|\sin(z_M)| > \sqrt{M' + 1}$ . On a alors $|\cos(z_M)|^2 \geqslant |1 - |\sin(z_M)|^2| > M'$ . On en conclut que la fonction cosinus complexe n'est pas bornée elle non plus sur $\mathbb{C}$ . 

Même si une partie des propriétés connues des fonctions circulaires réelles restent valables pour les fonctions circulaires complexes (par exemple les identités trigonométriques), on sera vigilant au fait que les fonctions circulaires complexes ne possèdent pas toutes les propriétés des fonctions circulaires réelles. Ainsi comme on vient de le voir, alors que les fonctions circulaires réelles sont bornées, les fonctions circulaires complexes ne le sont pas. 

d) Pour tout $z \in \mathbb{C}$ , on a 

$$
| \cos (z) | ^ {2} + | \sin (z) | ^ {2} = | \cos (z) ^ {2} | + | \sin (z) | ^ {2} = | 1 - \sin^ {2} (z) | + | \sin (z) | ^ {2}.
$$

Or $\sin (z) = \sin (x)\operatorname {ch}(y) + \mathrm{i}\operatorname {sh}(y)\cos (x)$ donc 

$$
\begin{array}{r} 1 - \sin^ {2} (z) = \left(1 - \sin (x) ^ {2} \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} \cos (x) ^ {2}\right) + 2 \mathrm{i} \sin (x) \operatorname{ch} (y) \operatorname{sh} (y) \cos (x) \\ = \left(\cos (x) ^ {2} \operatorname{ch} (y) ^ {2} - \sin (x) ^ {2} \operatorname{sh} (y) ^ {2}\right) + 2 \mathrm{i} \sin (x) \operatorname{ch} (y) \operatorname{sh} (y) \cos (x) \end{array}
$$

(on a utilisé la relation $1 = \cos(x)^{2} + \sin(x)^{2}$ et factorisé). On en déduit que 

$$
\begin{array}{r l} | 1 - \sin^ {2} (z) | ^ {2} & = (\cos (x) ^ {2} \operatorname{ch} (y) ^ {2} - \sin (x) ^ {2} \operatorname{sh} (y) ^ {2}) ^ {2} + (2 \sin (x) \operatorname{ch} (y) \operatorname{sh} (y) \cos (x)) ^ {2} \\ & = (\cos (x) ^ {2} \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} \sin (x) ^ {2}) ^ {2}. \end{array}
$$

On a également établi que $|\sin (z)|^2 = \sin (x)^2\operatorname {ch}(y)^2 +\operatorname {sh}(y)^2\cos (x)^2$ ce qui permet d'obtenir 

$$
\begin{array}{r l} & {| \cos (z) | ^ {2} + | \sin (z) | ^ {2} = \cos (x) ^ {2} \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} \sin (x) ^ {2}} \\ & {\qquad + \sin (x) ^ {2} \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} \cos (x) ^ {2}} \\ & {\qquad = \operatorname{ch} (y) ^ {2} + \operatorname{sh} (y) ^ {2} = \operatorname{ch} (2 y).} \end{array}
$$

Comme la fonction cosinus hyperbolique réelle est minorée par 1, on en déduit que pour tout $z \in \mathbb{C}$ on a $|\cos(z)|^2 + |\sin(z)|^2 \geqslant 1$ . 

La relation précédente nous indique que $|\cos(z)|^2 + |\sin(z)|^2 = 1$ si et seulement si $\operatorname{ch}(2y) = 1$ c'est-à-dire si $y = 0$ . L'égalité a donc lieu uniquement si $z$ est réel. 

2 - a) Montrons que la série de fonctions $\sum_{n} \frac{1}{n^{2}} \sin \left( z/n^{2} \right)$ converge absolument dans $\mathbb{C}$ . Pour tout complexe $z$ de partie réelle $x$ et de partie imaginaire $y$ , on a compte tenu de ce qui a été établi à la question précédente : 

$$
\left| \frac {1}{n ^ {2}} \sin \left(\frac {z}{n ^ {2}}\right) \right| \leqslant \frac {1}{n ^ {2}} \operatorname{ch} \left(\frac {y}{n ^ {2}}\right).
$$

Comme $\lim_{n\to +\infty}\operatorname{ch}\left(y / n^2\right) = 1$ on en déduit que $\frac{1}{n^2}\operatorname{ch}\left(\frac{y}{n^2}\right)_{n\to +\infty}\frac{1}{n^2}$ . Comme la série $\sum_{n}\frac{1}{n^{2}}$ converge, on peut affirmer que la série $\sum_{n}\frac{1}{n^{2}}\sin \left(\frac{z}{n^{2}}\right)$ converge absolument. 

b) La série $\sum_{n} f_{n}$ ne convergera pas normalement sur $\mathbb{C}$ si la série numérique de terme général $\sup_{z \in \mathbb{C}} |f_{n}(z)|$ converge. On a 

$$
\sup _ {z \in \mathbb {C}} | f _ {n} (z) | = \sup _ {z \in \mathbb {C}} \left| \frac {1}{n ^ {2}} \sin \left(\frac {z}{n ^ {2}}\right) \right| = \frac {1}{n ^ {2}} \sup _ {\zeta \in \mathbb {C}} | \sin (\zeta) |.
$$

Comme la fonction sinus n'est pas bornée dans $\mathbb{C}$ , la série $\sum_{n} f_{n}$ ne converge pas normalement sur $\mathbb{C}$ . 

Considérons à présent la convergence normale sur la boule $D(0, R)$ , $R \in \mathbb{R}_+^*$ . On a 

$$
\sup _ {z \in D (0, R)} \left| \frac {1}{n ^ {2}} \sin \left(\frac {z}{n ^ {2}}\right) \right| = \frac {1}{n ^ {2}} \sup _ {z \in D (0, \frac {R}{n ^ {2}})} | \sin (\zeta) | \leqslant \frac {1}{n ^ {2}} \sup _ {y \in ] - \frac {R}{n ^ {2}}, \frac {R}{n ^ {2}} [} \operatorname{ch} (y).
$$

Comme la fonction cosinus hyperbolique réelle est paire et strictement croissante sur $\mathbb{R}^{+}$ , on a 

$$
\sup _ {z \in D (0, R)} | f _ {n} (z) | = \frac {1}{n ^ {2}} \operatorname{ch} \left(\frac {R}{n ^ {2}}\right).
$$

Or $\frac{1}{n^2}\operatorname{ch}\left(R / n^2\right)_{n\to +\infty}\frac{1}{n^2}$ et la série $\sum_{n}1 / n^{2}$ converge. On en déduit donc que la série $\sum_{n}f_{n}$ converge normalement sur le disque $D(0,R)$ pour tout $R\in \mathbb{R}_{+}$ . 

c) Soit $z$ un complexe fixé et $R = |z| + 1$ . On a $z \in D(0, R)$ et comme la fonction sinus complexe est continue sur $\mathbb{C}$ , pour tout $n \in \mathbb{N}^*$ les fonctions $f_n$ sont continues sur $D(0, R)$ . La convergence normale donc uniforme de la série $\sum_{n} f_n$ sur $D(0, R)$ permet d'affirmer que la fonction $f$ somme de la série est continue en $z$ . On en conclut que $f$ est continue sur $\mathbb{C}$ puisqu'elle est continue en tout $z \in \mathbb{C}$ . 

<table><tr><td>DÉFINITION 5.1 On appelle série entière de la variable complexe (ou série entière complexe) toute série d&#x27;applications de terme général<eq>f_{n}: z \in \mathbb{C} \longmapsto a_{n} z^{n} \in \mathbb{C}</eq> où <eq>a_{n} \in \mathbb{C}</eq>.</td></tr></table>

## Séries entières

Une série entière de la variable complexe (resp. de la variable réelle) est une série d'applications de C dans C (resp. de R dans R) de terme général $f_{n}: z \mapsto a_{n}z^{n}$ où pour tout $n \in N$ , $a_{n}$ désigne un nombre complexe (resp. un nombre réel) appelé coefficient de rang n de la série entière. Les séries entières sont donc des cas particuliers de séries de fonctions, et les résultats généraux concernant les séries de fonctions s'appliquent aux séries entières. La présence d'un chapitre spécifique consacré aux séries entières est motivée par les propriétés de convergence spécifiques que possèdent les séries entières et les liens étroits existant entre les séries entières de la variable complexe et les fonctions holomorphes. 

Dans un premier temps, nous nous intéresserons dans ce chapitre exclusivement aux séries entières de la variable complexe, nous contentant dans un deuxième temps d'indiquer les différences notables existant pour les séries entières de la variable réelle. Nous terminerons ce chapitre avec une partie consacrée à l'utilisation des séries entières pour la résolution d'équations différentielles. 

## 5.1 Série entière de la variable complexe

## 5.1.1 Généralités sur les séries entières

On note $\sum_{n} a_{n} z^{n}$ la série entière dont le terme général est $f_{n}: z \in \mathbb{C} \mapsto a_{n} z^{n}$ . Pour tout $n \in \mathbb{N}$ , le complexe $a_{n}$ est appelé coefficient de rang $n$ de la série entière. Pour $r \in \mathbb{R}^{+}$ , on note $D(0, r)$ l'ensemble $\{z \in \mathbb{C} ; |z| < r\}$ . 

## Exemples

1. La série $\sum_{n} z^{n}$ , qui est une série géométrique de raison $z$ , est une série entière complexe dont tous les coefficients sont égaux à 1. Elle converge sur $D(0,1)$ et sa somme est l'application $z \in D(0,1) \mapsto (1 - z)^{-1}$ (voir le chap. 1 p. 3). 

2. $\sum_{n}z^{2n}$ est une série entière complexe dont les coefficients d'ordre pair valent 1 et les coefficients d'ordre impairs sont nuls. On parle de série entière lacunaire ; cette dénomination s'applique à toute série entière possédant un nombre infini de termes nuls. 

3. La fonction polynomiale $p: z \in \mathbb{C} \mapsto \sum_{k=0}^{d} a_k z^k$ ( $d \in \mathbb{N}$ ) définit une série entière complexe dont les coefficients d'ordre supérieur à $d$ sont nuls et dont les coefficients d'ordre inférieur où égal à $d$ sont égaux aux coefficients de même ordre du polynôme. 

4. $\sum_{n} \frac{1}{n!} z^{n}$ est une série entière complexe convergente sur $\mathbb{C}$ dont la somme est la fonction exponentielle complexe, voir la section 4.7.1 du chap. 4. 

5. $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ est une série entière complexe lacunaire qui converge sur $\mathbb{C}$ (voir l'exercice 5.4 p. 244) dont la somme est appelée fonction de Bessel d'ordre 0. 

## Lois de composition

On peut munir l'ensemble des séries entières $\Sigma_{e}(\mathbb{C},\mathbb{C})$ de deux lois de composition internes : somme $(+\Sigma_{e})$ et produit $(\times_{\Sigma_{e}})$ définies de la manière suivante : pour toutes séries entières $\sum_{n}a_{n}z^{n}$ et $\sum_{n}b_{n}z^{n}$ on a 

i) $(\sum_{n}a_{n}z^{n}) + _{\Sigma_{e}}(\sum_{n}b_{n}z^{n}) = \sum_{n}c_{n}z^{n}$ où $c_{n} = a_{n} + b_{n}$ pour tout $n\in \mathbb{N}$ ; ii) $(\sum_{n}a_{n}z^{n})\times_{\Sigma_{e}}(\sum_{n}b_{n}z^{n}) = \sum_{n}c_{n}z^{n}$ où $c_{n} = \sum_{k = 0}^{n}a_{k}\times b_{n - k}$ pour tout $n\in \mathbb{N}$ . 

$(\Sigma_e(\mathbb{C}, \mathbb{C}), +_{\Sigma_e}, \times_{\Sigma_e})$ est un anneau $^{(1)}$ commutatif. Le produit $\times_{\Sigma_e}$ est appelé produit de Cauchy, voir la définition 1.7 p. 38. 

On peut également munir l'ensemble $\Sigma_{e}(\mathbb{C},\mathbb{C})$ d'une loi de composition externe notée $\cdot$ définie de la manière suivante : pour toute série entière $\sum_{n}a_{n}z^{n}$ et pour tout complexe $\lambda$ on a : 

iii) $\lambda \cdot (\sum_{n}a_{n}z^{n}) = \sum_{n}c_{n}z^{n}$ où $c_{n} = \lambda \times a_{n}$ pour tout $n\in \mathbb{N}$ . 

$(\Sigma_e(\mathbb{C}, \mathbb{C}), +_{\Sigma_e}, \cdot)$ est un espace vectoriel $^{(2)}$ sur $\mathbb{C}$ . Par la suite, on notera plus simplement $+$ et $\times$ les deux lois $+\Sigma_e$ et $\times_{\Sigma_e}$ , le contexte précisant la signification du symbole en tant que loi. 

## 5.1.2 Rayon de convergence d'une série entière

En accord avec les définitions 1.2 p. 2 et 1.6 p. 28, on définit la convergence simple et la convergence absolue d'une série entière de la manière suivante. 

## DÉFINITION 5.2 (Convergence simple et convergence absolue)

$\times$ On dit que la série entière $\sum_{n} a_{n} z^{n}$ converge simplement sur un sous-ensemble $Z$ de $\mathbb{C}$ si pour tout $z \in Z$ la série numérique de terme général $u_{n} = a_{n} z^{n}$ converge. L'application $\phi: z \in Z \mapsto \sum_{n=0}^{+\infty} a_{n} z^{n}$ est alors appelée somme de la série entière. 

$\times$ On dit que la série entière $\sum_{n} a_{n} z^{n}$ converge absolument sur $Z$ si pour tout $z \in Z$ la série numérique de terme général $u_{n} = |a_{n} z^{n}|$ converge. 

## Remarques

1. Il résulte des propriétés des séries numériques que si une série entière converge absolument sur un sous-ensemble $Z$ de $\mathbb{C}$ alors elle converge simplement sur $Z$ . 

2. Une série entière $\sum_{n} a_{n} z^{n}$ converge simplement et converge absolument en $z = 0$ et a pour somme $a_{0}$ . 

Le résultat suivant, connu sous le nom de lemme d'Abel, est l'outil avec lequel nous allons mener l'étude des séries entières. 

LEMME 5.1 (Lemme d'Abel)
Soient $(a_n)_n$ une suite de complexes et $z_0$ un complexe non nul. Si la suite numérique $(u_n)_n$ de terme général $u_n = a_n z_0^n$ est bornée $^{(3)}$ alors la série entière $\sum_n a_n z^n$ converge absolument sur le disque ouvert $D(0, |z_0|)$ . 

Démonstration Supposons que la suite $(u_n)_n$ de terme général $u_n = a_n z_0^n$ soit bornée, i.e. supposons que : 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall n \in \mathbb {N} \quad | a _ {n} z _ {0} ^ {n} | \leqslant M.
$$

On a alors pour tout $z \in \mathbb{C}$ et pour tout $n \in \mathbb{N}$ : 

$$
| a _ {n} z ^ {n} | = | a _ {n} z _ {0} ^ {n} (z / z _ {0}) ^ {n} | = | a _ {n} z _ {0} ^ {n} | | z / z _ {0} | ^ {n} \leqslant M | z / z _ {0} | ^ {n}.
$$

Pour tout complexe $z$ tel que $|z| < |z_0|$ (i.e. pour $z \in D(0, |z_0|)$ ), la série numérique de terme général $v_n = M |z/z_0|^n$ est une série géométrique de raison $|z/z_0| < 1$ ; elle est donc convergente. Les critères de comparaison pour les séries numériques à termes positifs (voir le théorème 1.2 p. 14) indiquent que la série numérique $\sum_n |a_n z^n|$ converge. On en conclut que la série entière $\sum_n a_n z^n$ converge absolument sur $D(0, |z_0|)$ . 

COROLLAIRE 5.1 Soient $(a_{n})_{n}$ une suite de complexes et $z_0$ un complexe non nul. Si la série numérique $\sum_{n} a_{n} z_{0}^{n}$ converge alors la série entière $\sum_{n} a_{n} z^{n}$ converge absolument sur $D(0, |z_0|)$ . 

DÉFINITION 5.3 (Rayon de convergence)
Soit $(a_n)_n$ une suite de complexes et E l'ensemble des réels positifs r tels que la suite numérique $(a_nr^n)_{n\in\mathbb{N}}$ soit bornée.
- Si E est majoré alors on appelle rayon de convergence de la série entière $\sum_n a_n z^n$ la borne supérieure de l'ensemble E.
- Si l'ensemble E n'est pas majoré alors on convient que le rayon de convergence de la série entière $\sum_n a_n z^n$ est égal à +∞. 

Démonstration La convergence de la série numérique $\sum_{n} a_{n} z_{0}^{n}$ implique que la suite de terme général $a_{n} z_{0}^{n}$ admet pour limite 0 en $+\infty$ , voir la proposition 1.2 p. 11. Or, toute suite numérique convergente est bornée $^{(4)}$ . La suite de terme général $a_{n} z_{0}^{n}$ est donc bornée et on conclut en utilisant le lemme d'Abel que la série entière $\sum_{n} a_{n} z^{n}$ converge absolument sur $D(0, |z_{0}|)$ . 

Étant donné une suite $(a_{n})_{n}$ de complexes, on désigne par $E$ l'ensemble des réels positifs $r$ tels que la suite numérique de terme général $a_{n}r^{n}$ est bornée. Cet ensemble est non vide car 0 est élément de $E$ . De plus, 

- ou bien l'ensemble $E$ est majoré et dans ce cas il admet $^{(5)}$ une borne supérieure dans $\mathbb{R}$ ; 

- ou bien l'ensemble $E$ n'est pas majoré et dans ce cas il n'admet pas de borne supérieure dans $\mathbb{R}$ . 

## Remarques

1. De la définition 5.3, il résulte que le rayon de convergence d'une série entière est soit un réel positif, soit +∞. On dit parfois que R est la borne supérieure dans $^{(6)}$ $\overline{R}$ de l'ensemble E, englobant ainsi dans un même énoncé les deux possibilités. 

$$
\begin{array}{r c l} R & = & \sup \{r \in \mathbb {R}  ;   (a _ {n} r ^ {n}) _ {n \in \mathbb {N}} \text {   est   bornée   } \} \\ & = & \sup \{r \in \mathbb {R}  ;   \exists M \in \mathbb {R} ^ {+}   \forall n \in \mathbb {N}    | a _ {n} r ^ {n} | \leqslant M \}. \end{array}
$$

2. Si E est majoré, dire que R est la borne supérieure de l'ensemble E signifie $^{(5)}$ que : 

$$
(\forall r \in E \quad r \leqslant R) \quad \text { et } \quad (\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists r _ {0} \in E \quad r _ {0} > R - \varepsilon).\tag{1}
$$

La nature d'une série entière est déterminée par la valeur du rayon de convergence comme l'indique le théorème suivant illustré figure 1. 

THEORÈME 5.1 Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R$ .
- Si $R = 0$ alors la série $\sum_{n} a_{n} z^{n}$ diverge pour tout $z \in \mathbb{C}^*$ .
- Si $R \in ]0, +\infty[$ alors la série $\sum_{n} a_{n} z^{n}$ converge absolument pour tout complexe $z$ tel que $|z| < R$ et diverge pour tout complexe $z$ tel que $|z| > R$ .
- Si $R = +\infty$ alors la série $\sum_{n} a_{n} z^{n}$ converge absolument pour tout $z \in \mathbb{C}$ . 

Démonstration $\geq$ Supposons $R > 0$ et montrons que si $z_{1}$ est un complexe tel que $|z_{1}| < R$ alors la série $\sum_{n} a_{n} z_{1}^{n}$ converge absolument. 

- Établissons tout d'abord l'existence d'un élément $r_0$ dans $E$ tel que $|z_1| < r_0 \leqslant R$ . Si $z_1 = 0$ , le résultat est évident : $r_0 = R$ convient. Pour $z_1 \neq 0$ , on peut appliquer la relation (1) avec $\varepsilon = R - |z_1|$ : il existe un élément $r_0$ dans $E$ tel que $r_0 > R - \varepsilon = |z_1|$ et $r_0 \leqslant R$ . 

- La suite numérique de terme général $a_n r_0^n$ est bornée (car $r_0 \in E$ ) donc d'après le lemme d'Abel, la série entière $\sum_n a_n z^n$ est absolument convergente sur $D(0, r_0)$ . Elle converge en particulier en $z_1$ . On en conclut que si $R \in \mathbb{R}_+^*$ alors pour tout $z_1 \in \mathbb{C}$ tel que $|z_1| < R$ la série $\sum_n a_n z_1^n$ est absolument convergente. 

$\geq$ Supposons $R \in \mathbb{R}^{+}$ et montrons que si $z_{1}$ est un complexe tel que $|z_{1}| > R$ alors la série $\sum_{n} a_{n} z_{1}^{n}$ diverge. Si la série $\sum_{n} a_{n} z_{1}^{n}$ convergeait absolument, la suite de terme général $a_{n} z_{1}^{n}$ tendrait vers 0 et donc serait bornée $^{(7)}$ ; cela impliquerait que $|z_{1}|$ appartient à $E$ . On a une contradiction car $|z_{1}| > R$ où $R$ désigne la borne supérieure de $E$ . On en conclut que si $R \in \mathbb{R}^{+}$ alors pour tout $z_{1} \in \mathbb{C}$ tel que $|z_{1}| > R$ , la série $\sum_{n} a_{n} z_{1}^{n}$ diverge. 

$\triangleright$ Supposons que $R = +\infty$ et montrons que pour tout complexe $z_{1}$ la série numérique $\sum_{n} a_{n} z_{1}^{n}$ converge absolument. Puisque $R = +\infty$ , l'ensemble $E$ n'est pas majoré, donc (8) pour tout réel $M$ , il existe un élément $r_{0}$ dans $E$ (autrement dit un réel positif $r_{0}$ tel que la suite $(a_{n} r_{0}^{n})_{n}$ soit bornée) vérifiant $r_{0} > M$ . En prenant $M = |z_{1}|$ , on en déduit qu'il existe $r_{0} \in \mathbb{R}^{+}$ tel que $r_{0} > |z_{1}|$ et tel que la suite $(a_{n} r_{0}^{n})_{n}$ soit bornée. Ainsi $z_{1}$ appartient au disque ouvert $D(0, r_{0})$ et d'après le lemme d'Abel, la série $\sum_{n} a_{n} z_{1}^{n}$ converge absolument sur $D(0, r_{0})$ . On en conclut que si $R = +\infty$ alors pour tout $z_{1} \in \mathbb{C}$ , la série $\sum_{n} a_{n} z_{1}^{n}$ est absolument convergente. 

$\triangleright$ Pour conclure la démonstration du théorème, il suffit de remarquer qu'en $z = 0$ une série entière converge et a pour somme $a_0$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/870273e883ab73edfe1138f2d39a799561110949bdb3982112875e39c6f27750.jpg)



Fig. 1 Disque de convergence et nature d'une série entière complexe.


## Remarques

1. On peut préciser le comportement d'une série entière de rayon de convergence $R$ à l'extérieur du disque $\overline{D}(0, R)$ . Considérons un complexe $z_0$ dans $\mathbb{C}\overline{D}(0, R)$ ; la série numérique $\sum_n a_n z_0^n$ diverge. D'après le lemme d'Abel, la suite $(a_n z_0^n)_n$ n'est pas bornée. Cette suite ne converge donc pas vers 0; cela signifie que la série numérique $\sum_n a_n z_0^n$ diverge grossièrement. On en conclut qu'une série entière diverge grossièrement dans $\mathbb{C}\overline{D}(0, R)$ . 

2. Le rayon de convergence d'une série entière $\sum_{n} a_{n} z^{n}$ vérifie 

$$
R = \sup \left\{r \in \mathbb {R}; \sum_ {n} a _ {n} r ^ {n} \text {   converge } \right\}.
$$

3. Soient $(a_{n})_{n}$ et $(\alpha_{n})_{n}$ deux suites de complexes dont tous les termes sont non nuls à partir d'un certain rang et telles que $|\alpha_{n}| \underset{+\infty}{\sim} |a_{n}|$ . Les deux séries entières $\sum_{n} a_{n} z^{n}$ et $\sum_{n} \alpha_{n} z^{n}$ ont même rayon de convergence car pour tous $z \in \mathbb{C}^{*}$ on a $|\alpha_{n} z^{n}| \underset{+\infty}{\sim} |a_{n} z^{n}|$ , ce qui d'après les critères de comparaison pour les séries numériques, voir le corollaire 1.2 p. 17, indique que les séries $\sum_{n} |a_{n} z^{n}|$ et $\sum_{n} |\alpha_{n} z^{n}|$ sont de même nature. 

Exemple Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R$ . Montrons que pour tout $p \in \mathbb{N}$ fixé, les séries entières $\sum_{n} a_{n} z^{n}$ et $\sum_{n} a_{p+n} z^{n}$ ont même rayon de convergence. Désignons par $(S_{n})_{n}$ et $(T_{n})_{n}$ la suite des sommes partielles associée aux séries entières $\sum_{n} a_{n} z^{n}$ et $\sum_{n} a_{p+n} z^{n}$ . Pour tous $z \in \mathbb{C}^{*}$ et $n \in \mathbb{N}$ , on a 

$$
\begin{array}{r l} & T _ {n} (z) = \sum_ {k = 0} ^ {n} a _ {p + k} z ^ {k} = \frac {1}{z ^ {p}} \sum_ {k = 0} ^ {n} a _ {p + k} z ^ {p + k} = \frac {1}{z ^ {p}} \sum_ {k = p} ^ {n + p} a _ {k} z ^ {k} \\ & \qquad = \frac {1}{z ^ {p}} \left(S _ {n + p} (z) - S _ {p - 1} (z)\right). \end{array}
$$


De cette relation, on peut déduire que si la suite $(S_n(z))_{n\in \mathbb{N}}$ converge vers $S(z)$ alors la suite $(T_{n}(z))_{n\in \mathbb{N}}$ converge vers $\frac{1}{z^p} (S(z) - S_{p - 1}(z))$ . On peut en déduire aussi que si la suite $(T_{n}(z))_{n\in \mathbb{N}}$ converge vers $T(z)$ alors la suite $(S_{n}(z))_{n\in \mathbb{N}}$ converge vers $z^{p}T(z) + S_{p - 1}(z)$ . On en conclut que la suite $(T_{n}(z))_{n}$ converge si et seulement si la suite $(S_{n}(z))_{n}$ converge. Les séries entières $\sum_{n}a_{n}z^{n}$ et $\sum_{n}a_{p + n}z^{n}$ ont donc même ensemble de convergence, ce qui implique en particulier qu'elles ont même rayon de convergence.


DÉFINITION 5.4 (Disque de convergence)
Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R$ .
- L'ensemble $D(0, R) = \{z \in \mathbb{C} ; |z| < R\}$ est appelé disque de convergence de la série entière.
- L'ensemble $C(0, R) = \{z \in \mathbb{C} ; |z| = R\}$ est appelé cercle de convergence de la série entière. 

D'après le théorème 5.1, une série entière de rayon de convergence $R$ converge sur son disque de convergence $D(0, R)$ et diverge grossièrement sur $\overline{C\overline{D}}(0, R)$ le complémentaire de l'adhérence du disque de convergence. On ne peut rien dire de général sur la nature d'une série entière sur le cercle de convergence $C(0, R)$ . Elle peut selon les cas converger, diverger (grossièrement ou non), ou encore converger en certains points du cercle de convergence et diverger en d'autres. 

Considérons à titre d'exemple la série entière $\sum_{n\geqslant 1}n^{-\alpha}z^{n}$ (où $\alpha$ désigne un réel) dont le rayon de convergence est égal à 1 (cette affirmation sera établie au cours de l'exercice 5.2). Selon les valeurs de $\alpha$ on a les comportements suivants sur le cercle de convergence $C(0,1)$ : 

- si $\alpha \in] - \infty, 0]$ , la série diverge en tout point du cercle de convergence; 

- si $\alpha \in]0,1]$ , elle converge en tout point du cercle de convergence sauf en $z = 1$ ; 

- si $\alpha\in]1,+\infty[,$ elle converge en tout point du cercle de convergence. 

On pourra également considérer l'exercice 5.1 pour un autre exemple illustrant cette mise en garde. 

## 5.1.3 Détermination du rayon de convergence

Le théorème 5.1 permet d'obtenir plusieurs moyens de déterminer le rayon de convergence d'une série entière. Commençons par un résultat très utile dans la pratique. 

PROPOSITION 5.1 Soient $\sum_{n} a_{n} z^{n}$ et $\sum_{n} b_{n} z^{n}$ deux séries entières de rayon de convergence respectifs $R_{a}$ et $R_{b}$ . Si $|a_{n}| \underset{+\infty}{\sim} |b_{n}|$ alors $R_{a} = R_{b}$ . 

Démonstration Puisque $|a_n| \underset{+\infty}{\sim} |b_n|$ , pour tout $z \in \mathbb{C}^*$ on a $|a_n z^n| \underset{+\infty}{\sim} |b_n z^n|$ . On en déduit $^{(9)}$ que les séries numériques réelles $\sum_n |a_n z^n|$ et $\sum_n |b_n z^n|$ sont de même nature : elles convergent (resp. divergent) toutes les deux pour les mêmes valeurs de $z$ . Les séries entières $\sum_n a_n z^n$ et $\sum_n b_n z^n$ convergent donc absolument sur le même sous-ensemble de $\mathbb{C}$ . Le théorème 5.1 indique que l'ensemble sur lequel une série entière converge absolument est le disque de convergence de la série, auquel s'ajoutent éventuellement certains points du cercle de convergence. On a donc $R_a = R_b$ . 

## Exemples

1. Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\sin (\frac{1}{n})z^n$ est le même que celui de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^n$ car $\sin (\frac{1}{n})\sim \frac{1}{+\infty}\frac{1}{n}$ . 

2. Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{n^{n - 1} - 1}{n^n} z^n$ est le même que celui de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^n$ car $n^{n - 1} - 1\sim n^{n - 1}$ d'où $\frac{n^{n - 1} - 1}{n^n}\sim \frac{1}{n}$ . 

Remarque Plus généralement, on peut, sur le principe de la démonstration de la proposition 5.1, déduire des résultats de comparaison pour les séries numériques à termes positifs (voir la section 1.2.2 du chap. 1) des résultats pour les rayons de convergence de séries entières. On montre par exemple que si $\sum_{n} a_{n} z^{n}$ et $\sum_{n} b_{n} z^{n}$ sont deux séries entières de rayon de convergence respectifs $R_{a}$ et $R_{b}$ telles que à partir d'un certain rang on ait $|a_{n}| \leqslant |b_{n}|$ alors $R_{a} \leqslant R_{b}$ . 

Nous allons donner une autre utilisation du théorème 5.1 pour déterminer le rayon de convergence d'une série entière à travers deux exemples. 

## Exemples

1. Considérons la série entière $\sum_{n\geqslant 1}\frac{1}{n^2} z^n$ 

- Si $z_0$ est tel que $|z_0| < 1$ alors la série numérique $\sum_{n \geqslant 1} \frac{1}{n^2} z_0^n$ converge absolument puisque $|\frac{1}{n^2} z_0^n| \leqslant \frac{1}{n^2}$ et que la série de Riemann $\sum_{n \geqslant 1} \frac{1}{n^2}$ converge. On a donc nécessairement $R \geqslant 1$ . 

- Si $z_0$ est tel que $|z_0| > 1$ alors $\lim_{n \to +\infty} \frac{1}{n^2} |z_0|^n = +\infty$ et la série numérique $\sum_{n \geqslant 1} \frac{1}{n^2} z_0^n$ diverge grossièrement. On a donc $R \leqslant 1$ . On en conclut que $R = 1$ . 

Cette méthode est souvent utilisée pour déterminer le rayon de convergence d'une série entière en l'absence d'hypothèse permettant d'avoir recours à d'autres méthodes calculatoires comme celles qui vont être présentées dans la partie suivante. 

2. Utilisons cette méthode pour montrer qu'étant donnée une suite complexes $(a_{n})_{n}$ , les séries entières $\sum_{n} a_{n} z^{n}$ et $\sum_{n} (n + 1)a_{n+1} z^{n}$ ont même rayon de convergence. Désignons par $R$ le rayon de convergence de $\sum_{n} a_{n} z^{n}$ et par $R'$ le rayon de convergence de $\sum_{n} (n + 1)a_{n+1} z^{n}$ ; il s'agit de montrer que $R = R'$ . 

- Soit $z_0$ un complexe n'appartenant pas au disque de convergence de la série entière $\sum_n a_n z^n$ (i.e. tel que $|z_0| > R$ ). La série numérique $\sum_n a_n z_0^n$ divergeant, la série numérique $\sum_n |a_n z_0^n|$ diverge également. Pour tout $n \in \mathbb{N}$ tel que $(n + 1) \geqslant |z_0|$ , on a 

$$
\left| (n + 1) a _ {n + 1} z _ {0} ^ {n} \right| = (n + 1) \left| a _ {n + 1} z _ {0} ^ {n} \right| \geqslant \left| a _ {n + 1} z _ {0} ^ {n + 1} \right|,
$$

et les critères de comparaison $^{(10)}$ pour les séries numériques indiquent que la série $\sum_{n}|(n+1)a_{n+1}z_{0}^{n}|$ diverge. On en déduit que $z_{0}$ n'appartient pas au disque de convergence de la série entière $\sum_{n}(n+1)a_{n+1}z^{n}$ et on peut en conclure que $R'\leqslant R$ . 

- Soit maintenant $z_0$ un complexe appartenant au disque de convergence de $\sum_n a_n z^n$ (i.e. tel que $|z_0| < R$ ). Il existe un réel $\eta$ strictement positif tel que $|z_0| + \eta < R$ (on peut par exemple prendre $\eta = \frac{1}{2}(R - |z_0|)$ ). On a $^{(11)}$ 

$$
(| z _ {0} | + \eta) ^ {n + 1} = \sum_ {k = 0} ^ {n + 1} \mathcal {C} _ {n + 1} ^ {k} | z _ {0} | ^ {k} \eta^ {n + 1 - k} \geqslant \eta (n + 1) | z _ {0} | ^ {n}.
$$

On en déduit l'inégalité suivante : 

$$
(n + 1) \left| a _ {n + 1} \right| \left| z _ {0} \right| ^ {n} \leqslant \frac {1}{\eta} \left| a _ {n + 1} \right| \left(\left| z _ {0} \right| + \eta\right) ^ {n + 1}.
$$

Comme $|z_0| + \eta < R$ , la série numérique $\sum_{n}|a_{n+1}|(|z_0| + \eta)^{n+1}$ converge. Les critères de comparaison pour les séries numériques $^{(11)}$ impliquent que la série numérique $\sum_{n}(n+1)|a_{n+1}||z_0|^n$ converge. On en déduit que $z_0$ appartient au disque de convergence de la série entière $\sum_{n}(n+1)a_{n+1}z^n$ et on peut en conclure que $R' \geqslant R$ . 

Finalement des relations $R' \leqslant R$ et $R' \geqslant R$ , on déduit que $R = R'$ . 

Nous avons par ailleurs les résultats suivants. 

<table><tr><td>PROPOSITION 5.2 Soit ∑n anznune série entière complexe de rayon de convergence R. Les séries entières</td></tr><tr><td>∑nnazn, ∑n(n+1)anzn, ∑n≥11/2anzn, ∑n1/n+1anzn</td></tr><tr><td>et ∑n≥11/2an+nzn (où p ∈ N est fixé) ont pour rayon de convergence R.</td></tr></table>

Démonstration Nous avons établi en préambule à la proposition que si $(\alpha_{n})_{n}$ désigne une suite de complexes alors les séries entières $\sum_{n} \alpha_{n} z^{n}$ et $\sum_{n}(n+1)\alpha_{n+1} z^{n}$ ont même rayon de convergence. Nous avons par ailleurs montré p. 236 que pour toute suite complexe $(\beta_{n})_{n}$ , les séries entières $\sum_{n} \beta_{n} z^{n}$ et $\sum_{n} \beta_{p+n} z^{n}$ ont même rayon de convergence. 

$\geq$ En prenant $\alpha_{n} = a_{n}$ , on établit que les séries entières $\sum_{n}a_{n}z^{n}$ et $\sum_{n}(n + 1)a_{n + 1}z^{n}$ ont même rayon de convergence $R$ . De plus, en prenant $\beta_{n} = na_{n}$ et $p = 1$ , on établit que les séries entières $\sum_{n}(n + 1)a_{n + 1}z^{n}$ et $\sum_{n}na_{n}z^{n}$ ont même rayon de convergence $R$ . Comme pour tout $z\neq 0$ on a $|(n + 1)a_n z^n|_{+\infty}\sim |na_n z^n|$ , la série entière $\sum_{n}(n + 1)a_{n}z^{n}$ admet aussi pour rayon de convergence $R$ . 

$\geq$ En posant cette fois-ci $\alpha_{n}=a_{n}$ , on établit que les séries entières $\sum_{n\geqslant1}\frac{1}{n}a_{n}z^{n}$ et $\sum_{n}a_{n+1}z^{n}$ ont même rayon de convergence. Comme le rayon de convergence de la série $\sum_{n}a_{n+1}z^{n}$ est le même que celui de la série $\sum_{n}a_{n}z^{n}$ (prendre $\beta_{n}=a_{n}$ et $p=1$ ), on en déduit que le rayon de convergence de la série $\sum_{n\geqslant1}\frac{1}{n}a_{n}z^{n}$ est $R$ . De plus, puisque pour tout $z\neq0$ on a $\left|\frac{a_{n}}{n+1}z^{n}\right|_{+\infty}\left|\frac{a_{n}}{n}z^{n}\right|$ , la série entière $\sum_{n}\frac{1}{n+1}a_{n}z^{n}$ admet aussi pour rayon de convergence $R$ . 

$\triangleright$ Pour $p \in \mathbb{N}$ fixé et $z \in \mathbb{C}^*$ on a $\left|\frac{a_{n+p}}{n} z^n\right|_{+\infty} \sim \left|\frac{a_{n+p}}{n+p} z^n\right|$ . Comme les séries entières $\sum_n \frac{1}{n+p} a_{n+p} z^n$ et $\sum_n \frac{1}{n} a_n z^n$ ont même rayon de convergence, on en déduit que la série entière $\sum_{n \geqslant 1} \frac{1}{n} a_{n+p} z^n$ a pour rayon de convergence $R$ . On déduit également du théorème 5.1 la proposition suivante qui fournit un autre moyen de déterminer le rayon de convergence d'une série entière. 

PROPOSITION 5.3 Soit $(a_{n})_{n}$ une suite de complexes. Si $z_{0}$ est un complexe tel que la série numérique $\sum_{n} a_{n} z_{0}^{n}$ est semi-convergente alors le rayon de convergence de la série entière $\sum_{n} a_{n} z^{n}$ est $R = |z_{0}|$ . 

Démonstration La série numérique $\sum_{n} a_{n} z_{0}^{n}$ est semi-convergente donc elle converge mais ne converge pas absolument. Si elle converge, elle ne diverge pas donc d'après le théorème 5.1 le complexe $z_{0}$ n'appartient pas à $\overline{C D}(0, R)$ . Si elle ne converge pas absolument, d'après ce même théorème, on peut en déduire que $z_{0}$ n'appartient pas à $D(0, R)$ . On en conclut que nécessairement $z_{0}$ appartient au cercle de convergence $C(0, R)$ . On a donc bien $R = |z_{0}|$ . 

Exemple La série numérique $\sum_{n\geqslant 1}\frac{(-1)^n}{\sqrt{n}}$ est une série alternée qui n'est pas absolument convergente (car la série $\sum_{n\geqslant 1}\frac{1}{\sqrt{n}}$ est une série de Riemann divergente) mais qui satisfait au critère spécial pour les séries alternées $^{(12)}$ . C'est donc une série semi-convergente. On en déduit que le rayon de convergence de la série entière complexe $\sum_{n\geqslant 1}\frac{1}{\sqrt{n}} z^n$ est $R = 1$ (on a pris ici $z_0 = -1$ ). 

## Exercice 5.1

1 - En utilisant les propositions 5.2 et 5.3, montrer que les trois séries entières suivantes ont pour rayon de convergence $R = 1$ : 

$$
\sum_ {n} z ^ {n}, \quad \sum_ {n \geqslant 1} \frac {z ^ {n}}{n}, \quad \sum_ {n \geqslant 1} \frac {z ^ {n}}{n ^ {2}}.
$$

2 - En utilisant les résultats sur les séries numériques, montrer que la première ne converge en aucun point du cercle de convergence, que la seconde converge en tout point du cercle de convergence excepté z = 1 et que la troisième converge en tout point du cercle de convergence. 

PROPOSITION 5.4 (Règle de Cauchy pour les séries entières)
Soit $\sum_{n} a_{n} z^{n}$ une série entière de rayon de convergence $R$ telle que la suite de terme général $\sqrt[n]{|a_{n}|}$ admette une limite $\ell \in [0, +\infty[$ ou tende vers $+\infty$ .
On a les propriétés suivantes :
- si $\ell = 0$ alors $R = +\infty$ ;
- si $\ell \in]0, +\infty[$ alors $R = 1/\ell$ ;
- si $\ell = +\infty$ alors $R = 0$ . 

Démonstration $\triangleq$ Pour tous $z\in\mathbb{C}$ et $n\in\mathbb{N}$ , on a $\sqrt[n]{|a_{n}z^{n}|}=\sqrt[n]{a_{n}}|z|$ . Par conséquent, si la suite de terme général $\sqrt[n]{|a_{n}|}$ admet une limite $\ell\in]0,+\infty[$ alors la suite $(u_{n})_{n}$ de terme général $u_{n}=\sqrt[n]{|a_{n}z^{n}|}$ converge vers $\ell|z|$ . D'après la règle de Cauchy pour les séries numériques $^{(13)}$ , si la suite $(u_{n})_{n}$ converge vers une limite $k$ alors la série numérique $\sum_{n}|a_{n}z^{n}|$ converge absolument si $k<1$ et diverge si $k>1$ . On en déduit que: 

- si $\ell |z| < 1$ (i.e. si $|z| < 1 / \ell$ ) alors la série $\sum_{n} a_{n} z^{n}$ converge absolument;
- si $\ell |z| > 1$ (i.e. si $|z| > 1 / \ell$ ) alors elle diverge. 

D'après le théorème 5.1, le rayon de convergence de la série entière $\sum_{n} a_{n} z^{n}$ est $R = 1/\ell$ . 

$\triangleright$ Si la suite de terme général $\sqrt[n]{|a_n|}$ admet pour limite 0 alors la suite $(u_n)_n$ de terme général $u_n = \sqrt[n]{|a_n z^n}|$ converge vers 0. D'après la règle de Cauchy pour les séries numériques, la série numérique $\sum_{n}|a_{n}z^{n}|$ converge quelle que soit la valeur de $z$ ; on a donc $R = +\infty$ . 

$\triangleright$ Si la suite de terme général $\sqrt[n]{|a_n|}$ tend vers $+\infty$ alors la suite $(u_n)_n$ de terme général $u_n = \sqrt[n]{|a_n z^n|}$ tend également vers $+\infty$ pour tout $z \neq 0$ . D'après la règle de Cauchy pour les séries numériques, la série numérique $\sum_{n} |a_n z^n|$ diverge quel que soit $z \in \mathbb{C}^*$ ; on a donc $R = 0$ . 

## Exemples

1. Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n^n} z^n$ est $+\infty$ car 

$$
\lim _ {n \to + \infty} \sqrt [ n ]{n ^ {- n}} = \lim _ {n \to + \infty} n ^ {- 1} = 0.
$$

2. Le rayon de convergence de la série entière $\sum_{n} \frac{1}{(1 + i)^{n}} z^{n}$ est $\sqrt{2}$ car 

$$
\lim _ {n \to + \infty} \sqrt [ n ]{| (1 + \mathrm{i}) ^ {- n} |} = \lim _ {n \to + \infty} \sqrt [ n ]{2 ^ {- \frac {1}{2} n}} = \frac {1}{\sqrt {2}}.
$$

Exercice 5.2 En utilisant la règle de Cauchy, calculer le rayon de convergence des séries entières suivantes : 

$$
1 - \sum_ {n \geqslant 1} n ^ {\sqrt {n}} z ^ {n} \quad 2 - \sum_ {n \geqslant 1} n ^ {\alpha} z ^ {n} (\alpha \in \mathbb {R}) \quad 3 - \sum_ {n \geqslant 1} \frac {n ^ {\ln (n)}}{\ln (n) ^ {n}} z ^ {n}
$$

PROPOSITION 5.5 (Règle de D'Alembert pour les séries entières)
Soit $\sum_{n} a_{n} z^{n}$ une série entière de rayon de convergence $R$ dont les coefficients sont tous non nuls à partir d'un certain rang et telle que la suite de terme général $|a_{n+1}|/|a_{n}|$ admette une limite $\ell \in [0, +\infty[$ ou tende vers $+\infty$ . On a les propriétés suivantes : 

- si $\ell = 0$ alors $R = +\infty$ ; 

$$
- s i \ell \in ] 0, + \infty [ a l o r s R = 1 / \ell ;
$$

- si $\ell = +\infty$ alors $R = 0$ . 

Démonstration $\triangleright$ Pour $z\in\mathbb{C}^{*}$ , considérons la suite $(u_{n})_{n}$ de terme général 

$$
u _ {n} = \frac {\left| a _ {n + 1} z ^ {n + 1} \right|}{\left| a _ {n} z ^ {n} \right|} = \frac {\left| a _ {n + 1} \right|}{\left| a _ {n} \right|} | z |.
$$

Si la suite de terme général $|a_{n+1}| / |a_n|$ admet pour limite le réel $\ell \in ]0, +\infty[$ alors la suite $(u_n)_n$ converge vers $\ell |z|$ . D'après la règle de D'Alembert pour les séries numériques $^{(14)}$ , si la suite $(u_n)_n$ converge vers une limite $k$ alors la série numérique $\sum_n |a_n z^n|$ converge absolument si $k < 1$ et diverge si $k > 1$ . On en déduit que : 

- si $\ell |z| < 1$ (i.e. si $|z| < 1 / \ell$ ), la série $\sum_{n} a_{n} z^{n}$ converge absolument; 

- si $\ell |z| > 1$ (i.e. si $|z| > 1 / \ell$ ), elle diverge. 

Le rayon de convergence de la série entière $\sum_{n} a_{n} z^{n}$ est donc $R = 1/\ell$ . 

$\triangleright$ Si la suite de terme général $|a_{n+1}|/|a_n|$ admet pour limite 0, alors la suite $(u_n)_n$ converge vers 0. D'après la règle de D'Alembert pour les séries numériques, la série numérique $\sum_n |a_n z^n|$ converge quelle que soit la valeur de $z$ ; on a donc $R = +\infty$ . 

$\triangleright$ Si la suite de terme général $|a_{n+1}|/|a_n|$ tend vers $+\infty$ alors la suite $(u_n)_n$ tend également vers $+\infty$ . D'après la règle de D'Alembert pour les séries numériques, la série numérique $\sum_n |a_n z^n|$ diverge quel que soit $z \in \mathbb{C}^*$ ; on en déduit que $R = 0$ . 

## Exemples

1. Le rayon de convergence de la série entière $\sum_{n} \frac{1}{n!} z^{n}$ est $+\infty$ car : 

$$
\lim _ {n \rightarrow + \infty} \frac {\frac {1}{(n + 1) !}}{\frac {1}{n !}} = \lim _ {n \rightarrow + \infty} \frac {1}{n + 1} = 0.
$$

2. Le rayon de convergence de la série entière $\sum_{n} i^{n} z^{n}$ est 1 car : 

$$
\lim _ {n \to + \infty} \left| \frac {\mathrm{i} ^ {n + 1}}{\mathrm{i} ^ {n}} \right| = 1.
$$

3. Le rayon de convergence de la série entière $\sum_{n} n! z^{n}$ est 0 car : 

$$
\lim _ {n \to + \infty} \frac {(n + 1) !}{n !} = \lim _ {n \to + \infty} (n + 1) = + \infty .
$$

Remarque Comme dans le cas des séries numériques (voir la remarque p. 35), la règle de Cauchy s'applique dans tous les cas où la règle de D'Alembert s'applique. Toutefois selon l'expression du terme général de la série, la règle de D'Alembert peut être plus simple à appliquer que la règle de Cauchy (ce qui justifie l'énoncé des deux règles). Il existe des cas où la règle de Cauchy permet d'obtenir le rayon de convergence alors que la règle de D'Alembert ne le permet pas. 

Exercice 5.3 En utilisant la règle de D'Alembert, calculer le rayon de convergence des séries entières suivantes : 

$$
1 - \sum_ {n \geqslant 1} \frac {\operatorname{ch} (n)}{n} z ^ {n} \quad 2 - \sum_ {n \geqslant 2} \ln (n) z ^ {n} \quad 3 - \sum_ {n \geqslant 1} (\sqrt {n}) ^ {n} z ^ {n}
$$

La proposition 5.5 ne s'applique pas aux séries entières lacunaires, c'est-à-dire aux séries ayant un nombre infini de termes nuls (la suite de terme général $|a_{n+1}|/|a_n|$ n'étant alors pas définie). Dans ce cas, on peut toutefois revenir au critère de D'Alembert pour les séries numériques et l'utiliser comme cela a été fait dans la démonstration de la proposition 5.5. 

Considérons pour illustrer cette mise en garde la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^{2n}$ . Il s'agit d'une série entière lacunaire puisque ses coefficients sont donnés pour tout $m\in \mathbb{N}^*$ par : 

$$
a _ {m} = \left\{ \begin{array}{l l} 2 / m & \text { si   } m \text {   est   pair } \\ 0 & \text { si   } m \text {   est   impair } \end{array} \right.
$$

Appliquons le critère de D'Alembert pour les séries numériques à la série $\sum_{n} \frac{1}{n} z^{2n}$ , $z$ étant fixé dans $\mathbb{C}^*$ . Notant $u_n = \frac{1}{n} z^{2n}$ , on obtient pour tout $n \in \mathbb{N}$ : 

$$
\frac {| u _ {n + 1} |}{| u _ {n} |} = \frac {n + 1}{n} | z | ^ {2}.
$$

Comme cette quantité tend vers $|z|^2$ quand $n$ tend vers $+\infty$ , on en déduit que - si $|z|^2 < 1$ (i.e. si $|z| < 1$ ), la série numérique $\sum_n u_n$ converge absolument; - si $|z|^2 > 1$ (i.e. si $|z| > 1$ ), elle diverge. 

Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^{2n}$ est donc $R = 1$ . 

Dans le cas de cet exemple, on peut aussi procéder par changement de variable. Si l'on pose $Z = z^2$ , on est ramené à la série entière non lacunaire $\sum_{n\geqslant 1}\frac{1}{n}Z^n$ pour laquelle on peut appliquer le critère de D'Alembert pour les séries entières. On a 

$$
R = \lim _ {n \rightarrow + \infty} \left| \frac {\frac {1}{n + 1}}{\frac {1}{n}} \right| = 1.
$$

Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n} Z^n$ est donc $R = 1$ . Compte tenu du changement de variable qui a été effectué, on en conclut que le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^{2n}$ est $\sqrt{R}$ et vaut donc 1. 

Exercice 5.4 Déterminer le rayon de convergence de la série $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ ; en déduire l'ensemble de définition de la fonction de Bessel d'ordre 0 qui est la somme de cette série. 

Nous avons évoqué p. 232 que $(\Sigma_e(\mathbb{C},\mathbb{C}), + ,\times)$ est un anneau commutatif. La proposition suivante précise les propriétés du rayon de convergence de la somme et du produit de deux séries entières. 

PROPOSITION 5.6 Soient $\sum_{n} a_{n} z^{n}$ et $\sum_{n} b_{n} z^{n}$ deux séries entières de rayon de convergence respectifs $R_{a}$ et $R_{b}$ .

- La série entière qui est la somme de $\sum_{n} a_{n} z^{n}$ et de $\sum_{n} b_{n} z^{n}$ admet un rayon de convergence $R_{s}$ qui vérifie: $\cdot R_{s} = \min(R_{a}, R_{b})$ si $R_{a} \neq R_{b}$ ; $\cdot R_{s} \geqslant \min(R_{a}, R_{b})$ si $R_{a} = R_{b}$ .

- La série entière qui est le produit de $\sum_{n} a_{n} z^{n}$ et de $\sum_{n} b_{n} z^{n}$ admet un rayon de convergence $R_{p}$ qui vérifie: $R_{p} \geqslant \min(R_{a}, R_{b})$ . 

Démonstration $\geq$ Supposons sans restreindre la généralité $^{(15)}$ que $R_{a} \geqslant R_{b}$ . Les deux séries entières $\sum_{n} a_{n} z^{n}$ et $\sum_{n} b_{n} z^{n}$ convergeant absolument sur 

$D(0,R_{b})$ , on déduit de l'inégalité $|a_{n}+b_{n}|\leqslant|a_{n}|+|b_{n}|$ et des critères de comparaison pour les séries à termes positifs $^{(16)}$ que la série $\sum_{n}c_{n}z^{n}$ de terme général $c_{n}=a_{n}+b_{n}$ converge absolument sur $D(0,R_{b})$ . On a donc $R_{s}\geqslant R_{b}$ . 

$\triangleright$ Dans le cas où $R_{a} \neq R_{b}$ , pour montrer que $R_{s} = R_{b}$ , raisonnons par l'absurde et supposons que $R_{s} > R_{b}$ . Il existe alors un complexe $z_{0}$ tel que $R_{b} < |z_{0}| < \min(R_{s}, R_{a})$ . Les séries $\sum_{n} a_{n} z_{0}^{n}$ et $\sum_{n} c_{n} z_{0}^{n}$ convergent et puisque $b_{n} z_{0}^{n} = c_{n} z_{0}^{n} - a_{n} z_{0}^{n}$ , la série $\sum_{n} b_{n} z_{0}^{n}$ converge aussi. Cela est absurde car $z_{0}$ n'appartient pas au disque de convergence de la série entière $\sum_{n} b_{n} z^{n}$ . On en conclut que si $R_{a} > R_{b}$ alors $R_{s} = R_{b} = \min(R_{a}, R_{b})$ . 

$\triangleright$ Dans le cas où $R_{a} = R_{b}$ , on n'a pas nécessairement $R_{s} = \min(R_{a}, R_{b})$ comme le prouve l'exemple suivant : les séries $\sum_{n} \frac{1}{n} z^{n}$ et $\sum_{n} \frac{-1}{n} z^{n}$ ont pour rayon de convergence 1 et leur somme qui est la série nulle a pour rayon de convergence $+\infty$ . 

$\geqslant$ Le résultat concernant le rayon de convergence du produit de deux séries entières est admis. $\square$ 

Remarque Les résultats donnés par la proposition 5.6 s'étendent au cas où les séries ont pour rayon de convergence +∞. 

## Exemples

1. Les séries $\sum_{n} \frac{1}{n} z^{n}$ et $\sum_{n} \frac{-1}{n^{n}} z^{n}$ ont pour rayon de convergence respectifs $R_{a} = 1$ et $R_{b} = +\infty$ . On a $R_{a} \neq R_{b}$ et la série entière $\sum_{n} \frac{n^{n-1}-1}{n^{n}} z^{n}$ qui est la somme de ces deux séries entières a pour rayon de convergence $R_{s} = \min(R_{a}, R_{b}) = 1$ . 

2. Les séries $\sum_{n}(-1)^{n}z^{n}$ et $\sum_{n}z^{n}$ ont pour rayon de convergence $R_{a}=R_{b}=1$ . Leur somme qui est la série $\sum_{n}2z^{2n}$ a un rayon de convergence $R_{s}$ vérifiant $R_{s}\geqslant\min(R_{a},R_{b})=1$ . Comme par ailleurs la série entière lacunaire $\sum_{n}2z^{2n}$ diverge en $z=1$ , on peut affirmer que son rayon de convergence vaut $R_{s}=1$ .

3. Les séries entières $\sum_{n\geqslant 1}\frac{1}{n}z^{n}$ et $\sum_{n\geqslant 1}\frac{1-n^{n-1}}{n^{n}}z^{n}$ ont pour rayon de convergence $R_{a}=R_{b}=1$ et leur somme qui est la série $\sum_{n}\frac{1}{n^{n}}z^{n}$ a un rayon de convergence $R_{s}=+\infty$ . On a donc $R_{s}>\min(R_{a},R_{b})=1$ . 

4. Les séries entières $\sum_{n} \pi^{n} z^{n}$ et $\sum_{n} (1/\pi)^{n} z^{n}$ ont pour rayon de convergence respectifs $R_{a} = 1/\pi$ et $R_{b} = \pi$ . La série produit est $\sum_{n} c_{n} z^{n}$ où 

$$
c _ {n} = \sum_ {k = 0} ^ {n} \pi^ {n - 2 k} = \pi^ {n} \frac {\pi^ {2} - \pi^ {- 2 n}}{\pi^ {2} - 1} = \frac {\pi^ {n + 2} - \pi^ {- n}}{\pi^ {2} - 1}.
$$

En utilisant la règle de D'Alembert, on établit que le rayon de convergence de cette série entière est $1/\pi = \min(R_{a}, R_{b})$ . 

5. Les séries entières $\sum_{n} z^{n}$ et $\sum_{n} \frac{1-n}{n!} z^{n}$ ont pour rayon de convergence respectifs $R_{a}=1$ et $R_{b}=+\infty$ . La série produit qui est $\sum_{n} \frac{1}{n!} z^{n}$ a pour rayon de convergence $R=+\infty>\min(R_{a}, R_{b})$ . 

## 5.1.4 Convergence uniforme d'une série entière

La notion de convergence uniforme pour une série entière complexe correspond à un cas particulier de convergence uniforme pour une série de fonctions de la variable complexe et la définition suivante n'est qu'une reformulation de la définition 3.4 p. 120 dans le cas particulier des séries entières. 

## DÉFINITION 5.5 (Convergence uniforme)

Soit $(a_{n})_{n}$ une suite de complexes et $Z$ un sous-ensemble de $\mathbb{C}$ . On dit que la série entière $\sum_{n} a_{n} z^{n}$ converge uniformément sur $Z$ s'il existe une application $\phi$ de $Z$ dans $\mathbb{C}$ telle que : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \forall z \in Z
$$

$$
\left(n \geqslant N \implies \Big | \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} - \phi (z) \Big | \leqslant \varepsilon\right).\tag{2}
$$

L'assertion (2) peut encore s'exprimer sous la forme : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N \implies \sup _ {z \in Z} \left| \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} - \phi (z) \right| \leqslant \varepsilon\right)\tag{3}
$$

ou encore sous la forme : 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad \left(n \geqslant N \implies \sup _ {z \in Z} \Big | \sum_ {k = n + 1} ^ {+ \infty} a _ {k} z ^ {k} \Big | \leqslant \varepsilon\right).\tag{4}
$$

L'assertion (4) indique que la série entière $\sum_{n} a_{n} z^{n}$ converge uniformément sur $Z$ si 

$$
\lim _ {n \to + \infty} \sup _ {z \in Z} \Big | \sum_ {k = n + 1} ^ {+ \infty} a _ {k} z ^ {k} \Big | = 0.
$$

Exemple La série entière $\sum_{n} z^{n}$ ne converge pas uniformément sur $D(0,1)$ car $\sum_{k=n+1}^{+\infty} z^{k} = \frac{z^{n+1}}{1-z}$ et cette quantité n'est pas bornée sur $D(0,1)$ (considérer la limite en $z=1$ ). Par contre, pour tout $r \in]0,1[$ , la série entière $\sum_{n} z^{n}$ converge uniformément sur $D(0,r)$ car 

$$
\sup _ {z \in D (0, r)} \left| \sum_ {k = n + 1} ^ {+ \infty} z ^ {k} \right| = \frac {r ^ {n + 1}}{1 - r} \quad \text { et } \quad \lim _ {n \to + \infty} \frac {r ^ {n + 1}}{1 - r} = 0.
$$

De même, la notion de convergence normale pour une série entière complexe correspond à un cas particulier de convergence normale pour une série de fonctions de la variable complexe. 

DÉFINITION 5.6 (Convergence normale)
Soit $(a_n)_n$ une suite de complexes et Z un sous-ensemble de C. On dit que la série entière $\sum_{n} a_n z^n$ converge normalement sur Z si la série numérique réelle $\sum_{n} u_n$ de terme général $u_n = \sup_{z \in Z} |a_n z^n|$ converge. 

Les séries entières étant des cas particuliers de séries de fonctions, si une série entière converge uniformément sur un sous-ensemble de C alors elle converge également simplement sur cet ensemble. Par ailleurs, si elle converge normalement sur un sous-ensemble de C alors elle converge aussi uniformément, absolument et simplement sur cet ensemble. 

Par ailleurs, les résultats permettant d'établir la convergence uniforme ou la convergence normale des séries de fonctions énoncés dans les chapitres 3 et 4, s'appliquent au cas des séries entières. 

Le résultat suivant est propre aux séries entières ; il indique que les ensembles pour lesquels il y a convergence normale ou convergence uniforme d'une série entière sont inclus dans le disque de convergence. La figure 2 illustre le théorème. 

THÉORÈME 5.2 Soit $\sum_{n} a_{n} z^{n}$ une série entière de rayon de convergence $R$ . Pour tout réel $r \in]0, R[$ , la série entière $\sum_{n} a_{n} z^{n}$ converge normalement et converge uniformément sur le disque fermé $\overline{D}(0, r)$ . 

Démonstration Soit $z_0$ un complexe de module $r \in ]0, R[$ . Puisque $r < R$ , $z_0$ appartient au disque de convergence de la série entière et d'après le théorème 5.1, la série numérique $\sum_n a_n z_0^n$ converge absolument. Or, 

$$
\sup _ {z \in \overline {{D}} (0, r)} | a _ {n} z ^ {n} | = | a _ {n} | \sup _ {z \in \overline {{D}} (0, r)} | z ^ {n} | = | a _ {n} | r ^ {n} = | a _ {n} | | z _ {0} | ^ {n} = | a _ {n} z _ {0} ^ {n} |.
$$

La convergence absolue de la série numérique $\sum_{n} a_{n} z_{0}^{n}$ implique donc la convergence normale sur $\overline{D}(0, r)$ de la série entière $\sum_{n} a_{n} z^{n}$ et par conséquent la convergence uniforme sur $\overline{D}(0, r)$ . 

Une série entière converge simplement et absolument sur son disque de convergence, mais la convergence normale ou uniforme sur le disque de convergence n'est pas automatique comme le montrent les exemples suivants. 

## Exemples

1. La série entière $\sum_{n} z^{n}$ a pour rayon de convergence 1 mais ne converge pas normalement sur le disque $D(0,1)$ car $\sup_{z \in D(0,1)} |z^{n}| = 1$ (et la série $\sum_{n} 1$ diverge). Elle ne converge pas non plus uniformément sur $D(0,1)$ comme cela a été établi p. 246. 

2. La série entière $\sum_{n\geqslant 1}\frac{1}{n^2} z^n$ a pour rayon de convergence 1 et elle converge normalement sur le disque fermé $\overline{D} (0,1)$ car $\sup_{z\in \overline{D}(0,1)}|\frac{1}{n^2} z^n| = \frac{1}{n^2}$ et la série de Riemann $\sum_{n\geqslant 1}\frac{1}{n^2}$ converge. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/fa0b724269fc1e8101363682fb48300897895d2a5e8e07df18ce0ecb0e17a02b.jpg)



Fig. 2 Visualisation des différents type de convergence dans le disque de convergence d'une série entière.


## 5.2 Fonctions définies par une série entière

## 5.2.1 Continuité de la fonction somme

Le terme général d'une série entière étant polynomial, il définit une application continue sur C. On déduit des résultats généraux concernant les séries de fonctions que la somme d'une série entière est continue sur tout ensemble où la série converge uniformément; en particulier d'après le théorème 5.2 sur tout disque fermé $\overline{D}(0,r)$ où $r\in]0,R[$ inclus dans le disque de convergence. Le théorème suivant indique qu'une série entière est en fait continue sur tout son disque de convergence. 

THÉORÈME 5.3 (Continuité de la somme d'une série entière)
Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe dont le rayon de convergence $R$ est non nul. Sa somme est une application continue sur le disque de convergence $D(0, R)$ . 

Démonstration Désignons par $\phi$ l'application, définie sur le disque de convergence $D(0,R)$ , qui est la somme de la série entière $\sum_{n}a_{n}z^{n}$ . Montrer que l'application $\phi$ est continue sur $D(0,R)$ revient à montrer qu'elle est continue en $z_{0}$ pour tout $z_{0}\in D(0,R)$ . Pour $z\in D(0,R)$ fixé, désignons par $r$ le réel $\frac{1}{2}(R + |z_0|)$ ; il vérifie $|z_0| < r < R$ . Pour montrer que $\phi$ est continue en $z_{0}$ , il faut montrer $^{(17)}$ que pour tout réel $\varepsilon$ strictement positif fixé, on peut trouver un réel $\eta$ strictement positif tel que pour tout complexe $z\in D(0,r)$ avec $|z - z_0|\leqslant \eta$ on ait $|\phi (z) - \phi (z_0)|\leqslant \varepsilon$ . 

Pour tout $z \in D(0, r)$ et pour tout $n \in \mathbb{N}$ on a 

$$
\begin{array}{r c l} | \phi (z) - \phi (z _ {0}) | & = & \left| \phi (z) - \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} + \sum_ {k = 0} ^ {n} a _ {k} (z ^ {k} - z _ {0} ^ {k}) + \sum_ {k = 0} ^ {n} a _ {k} z _ {0} ^ {k} - \phi (z _ {0}) \right| \\ & \leqslant & \left| \phi (z) - \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} \right| + \left| \sum_ {k = 0} ^ {n} a _ {k} (z ^ {k} - z _ {0} ^ {k}) \right| + \left| \phi (z _ {0}) - \sum_ {k = 0} ^ {n} a _ {k} z _ {0} ^ {k} \right|. \end{array}
$$

Comme la série entière $\sum_{n} a_{n} z^{n}$ converge uniformément sur $D(0, r)$ et a pour somme $\phi$ , d'après l'assertion (2) p. 246, il existe $N \in \mathbb{N}$ tel que pour tout $z \in D(0, r)$ on ait $|\phi(z) - \sum_{k=0}^{N} a_{k} z^{k}| \leqslant \frac{1}{3} \varepsilon$ . De plus, puisque $z_{0} \in D(0, r)$ on a en particulier $|\phi(z_{0}) - \sum_{k=0}^{N} a_{k} z_{0}^{k}| \leqslant \frac{1}{3} \varepsilon$ . On en déduit que pour tout $z \in D(0, r)$ , 

$$
\left| \phi (z) - \phi (z _ {0}) \right| \leqslant \frac {2}{3} \varepsilon + \left| \sum_ {k = 0} ^ {N} a _ {k} (z ^ {k} - z _ {0} ^ {k}) \right|.\tag{5}
$$

Comme la fonction $\phi_{N}: z \mapsto \sum_{k=0}^{N} a_{k} z^{k}$ est continue sur $D(0, r)$ (il s'agit d'une fonction polynomiale), il existe un réel $\eta$ strictement positif tel que $^{(17)}$ 

$$
\forall z \in D (0, r) \quad \left(| z - z _ {0} | \leqslant \eta \implies | \phi_ {N} (x) - \phi_ {N} (x _ {0}) | \leqslant \frac {1}{3} \varepsilon\right).
$$

On déduit alors de la relation (5) que pour tout $z \in D(0, r)$ tel que $|z - z_0| \leqslant \eta$ on a $|\phi(z) - \phi(z_0)| \leqslant \frac{1}{3}\varepsilon + \frac{1}{3}\varepsilon + \frac{1}{3}\varepsilon = \varepsilon$ . On a ainsi montré que l'application $\phi$ est continue en $z_0$ pour tout $z_0 \in D(0, R)$ . Elle est donc continue sur $D(0, R)$ . 

## 5.2.2 Dérivabilité de la fonction somme

Les résultats concernant la dérivabilité de la fonction qui est la somme d'une série entière correspondent à des cas particuliers des résultats généraux concernant la dérivabilité de la somme d'une série de fonctions. Dans le chap. 3, nous avons établi ces résultats dans le cas des séries de fonctions réelles en ayant recours à l'intégrale de Riemann. Dans le cas des séries de fonctions de la variable complexe, la justification des résultats concernant la dérivabilité de la fonction somme ne peut utiliser la même approche. Dans le chap. 4 nous avons admis les résultats concernant la dérivabilité de la somme d'une série de fonctions de la variable complexe. Nous allons en donner ici une justification dans le cas particulier des séries entières. 

THÉORÈME 5.4 Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R$ non nul. Sa somme $\phi$ est une application holomorphe sur le disque de convergence $D(0, R)$ et pour tout $z \in D(0, R)$ on $a$ 

$$
\phi^ {\prime} (z) = \sum_ {n = 0} ^ {+ \infty} (n + 1) a _ {n + 1} z ^ {n} = \sum_ {n = 1} ^ {+ \infty} n a _ {n} z ^ {n - 1}.
$$

De plus, la série entière $\sum_{n} a_{n} z^{n}$ et sa dérivée $\sum_{n}(n+1) a_{n+1} z^{n}$ ont même rayon de convergence. 

Démonstration Commençons par remarquer que l'égalité des deux sommes $\sum_{n=0}^{+\infty}(n+1)a_{n+1}z^n$ et $\sum_{n=1}^{+\infty}na_n z^{n-1}$ résulte du changement d'indice $n$ en $n-1$ . Par ailleurs, d'après la proposition 5.2, les séries entières $\sum_n a_n z^n$ et $\sum_n (n+1)a_{n+1}z^n$ ont même rayon de convergence $R$ . Cela implique que pour tout $r \in [0,R[$ , la série numérique $\sum_n (n+1)a_{n+1}r^n$ converge absolument. 

Pour montrer que l'application $\phi$ est holomorphe sur $D(0,R)$ , il faut montrer qu'elle est holomorphe en $z_0$ pour tout $z_0 \in D(0,R)$ . Soit $z_0$ un complexe fixé tel que $|z_0| < R$ et $r$ le réel $\frac{1}{2}(R + |z_0|)$ . On a $|z_0| < r < R$ et pour tout $z \in D(0,r)$ avec $z \neq z_0$ et pour tout $n \in \mathbb{N}^*$ , 

$$
z ^ {n} - z _ {0} ^ {n} = (z - z _ {0}) (z ^ {n - 1} + z _ {0} z ^ {n - 2} + \ldots + z _ {0} ^ {n - 2} z + z _ {0} ^ {n - 1}) = (z - z _ {0}) p _ {n} (z)
$$

où $p_n: z \in \mathbb{C} \mapsto \sum_{k=1}^n z^{n-k} z_0^{k-1}$ est une fonction polynomiale de degré $n-1$ . On en déduit que : 

$$
\frac {\phi (z) - \phi (z _ {0})}{z - z _ {0}} = \sum_ {n = 0} ^ {+ \infty} a _ {n} \frac {z ^ {n} - z _ {0} ^ {n}}{z - z _ {0}} = \sum_ {n = 0} ^ {+ \infty} a _ {n} p _ {n} (z).
$$

Pour montrer que $\phi$ est holomorphe en $z_0$ , il faut montrer que cette quantité admet une limite quand $z$ tend vers $z_0$ . Pour tout $z \in D(0, r)$ , on a 

$$
\left| a _ {n} p _ {n} (z) \right| \leqslant \left| a _ {n} \right| \sum_ {k = 1} ^ {n} | z | ^ {n - k} \left| z _ {0} \right| ^ {k - 1} \leqslant \left| a _ {n} \right| \sum_ {k = 1} ^ {n} r ^ {n - k} r ^ {k - 1} = n \left| a _ {n} \right| r ^ {n - 1}.
$$

On en déduit que 

$$
\sup _ {z \in D (0, r)} | a _ {n} p _ {n} (z) | \leqslant n | a _ {n} | r ^ {n - 1}.
$$

Puisque la série numérique $\sum_{n}(n+1)|a_{n+1}|r^{n}$ converge $^{(18)}$ , on en déduit que la série $\sum_{n}a_{n}p_{n}(z)$ converge normalement sur $D(0,r)$ . Sa somme $\psi: z \in D(0,r) \mapsto \sum_{n=0}^{+\infty}a_{n}p_{n}(z)$ est d'après le théorème 5.3 une fonction continue sur $D(0,r)$ . En particulier, $\psi$ est continue en $z_{0}$ ; on a donc 

$$
\lim _ {z \rightarrow z _ {0}} \frac {\phi (z) - \phi (z _ {0})}{z - z _ {0}} = \lim _ {z \rightarrow z _ {0}} \psi (z) = \psi (z _ {0}).
$$

On en conclut que la dérivée de $\phi$ en $z_0$ existe et vaut $\phi'(z_0) = \psi(z_0)$ . Or, 

$$
\psi (z _ {0}) = \sum_ {n = 0} ^ {+ \infty} a _ {n} p _ {n} (z _ {0}) \quad \text { et } \quad p _ {n} (z _ {0}) = \sum_ {k = 1} ^ {n} z _ {0} ^ {n - k} z _ {0} ^ {k - 1} = \sum_ {k = 1} ^ {n} z _ {0} ^ {n - 1} = n   z _ {0} ^ {n - 1}.
$$

On a donc $\phi'(z_0) = \sum_{n=1}^{+\infty} n a_n z_0^{n-1}$ et le théorème est démontré. 

## Exemples

1. La série entière complexe $\sum_{n} z^{n}$ admet pour rayon de convergence 1 et pour somme l'application $\phi: z \in D(0,1) \mapsto (1-z)^{-1}$ . Elle est donc holomorphe sur $D(0,1)$ et pour tout $z \in D(0,1)$ on a 

$$
\phi^ {\prime} (z) = \frac {1}{(1 - z) ^ {2}} = \sum_ {n = 0} ^ {+ \infty} (n + 1) z ^ {n}.
$$

2. La série $\sum_{n}(n + 1)z^{n}$ a pour rayon de convergence 1. Sa somme qui est l'application $\phi^{\prime}:z\in D(0,1)\mapsto (1 - z)^{-2}$ est donc holomorphe sur $D(0,1)$ et pour tout $z\in D(0,1)$ , 

$$
\phi^ {\prime \prime} (z) = \frac {2}{(1 - z) ^ {3}} = \sum_ {n = 0} ^ {+ \infty} (n + 1) (n + 2) z ^ {n}.
$$

Remarque Il résulte du théorème 5.4 que les séries entières peuvent être dérivées « terme à terme » sur leur disque de convergence sans qu'il soit au préalable nécessaire d'étudier la série des dérivées comme c'est le cas pour les séries de fonctions, voir le théorème 3.9 p. 139. Attention toutefois au fait que cette propriété n'est pas valable sur le cercle de convergence. 

## Propriétés de dérivabilité des fonctions usuelles de la variable complexe

Intéressons-nous aux propriétés de dérivabilité des fonctions usuelles de la variable complexe introduites dans la section 4.7 du chap. 4. La série entière $\sum_{n} \frac{1}{n!} z^{n}$ a pour rayon de convergence $R = +\infty$ . Sa somme qui est la fonction exponentielle complexe est donc holomorphe sur $\mathbb{C}$ et pour tout $z \in \mathbb{C}$ , on a 

$$
\exp^ {\prime} (z) = \sum_ {n = 0} ^ {+ \infty} (n + 1) \frac {1}{(n + 1) !} z ^ {n} = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} z ^ {n} = \exp (z).
$$

La dérivée de la fonction exponentielle est donc la fonction exponentielle elle même : 

$$
\boxed {\forall z \in \mathbb {C} \quad \exp^ {\prime} (z) = \exp (z).}
$$

Exercice 5.5 En appliquant le théorème des accroissements finis $^{(19)}$ à la fonction exponentielle complexe entre z et 0, montrer que pour tout $z \in D(0,1)$ on a $|\exp(z)-1| \leqslant e|z|$ . 

Il résulte par ailleurs des relations 

$$
\cos (z) = \frac {1}{2} (\exp (\mathrm{i} z) + \exp (- \mathrm{i} z)), \quad \sin (z) = \frac {1}{2 \mathrm{i}} (\exp (\mathrm{i} z) - \exp (- \mathrm{i} z))
$$

et 

$$
\operatorname{ch} (z) = \frac {1}{2} (\exp (z) + \exp (- z)), \quad \operatorname{sh} (z) = \frac {1}{2} (\exp (z) - \exp (- z)),
$$

et de la proposition 4.15 p. 199 que les fonctions sinus et sinus hyperbolique complexes, cosinus et cosinus hyperbolique complexes sont holomorphe sur $\mathbb{C}$ . Pour tout $z \in \mathbb{C}$ , on a 

<table><tr><td><eq>\cos&#x27;(z)</eq> = <eq>-\sin(z)</eq></td><td><eq>\text{ch}&#x27;(z)</eq> = <eq>\text{sh}(z)</eq></td></tr><tr><td><eq>\sin&#x27;(z)</eq> = <eq>\cos(z)</eq></td><td><eq>\text{sh}&#x27;(z)</eq> = <eq>\text{ch}(z)</eq></td></tr></table>

La détermination principale du logarithme complexe est définie sur l'ensemble $\mathbb{C}^{\ddagger} = \mathbb{C} \setminus \{z \in \mathbb{C} ; \operatorname{Re}(z) \leqslant 0 \text{ et } \operatorname{Im}(z) = 0\}$ par 

$$
\operatorname{Log}: z \in \mathbb {C} ^ {\ddagger} \longmapsto \ln (| z |) + \mathrm{iArg} (z)
$$

où Arg désigne la détermination principale de l'argument : $\operatorname{Arg}(z) \in] - \pi, \pi[$ . Pour tout $z \in \mathbb{C}^{\ddagger}$ on a $\exp(\operatorname{Log}(z)) = z$ et par conséquent $\left(\exp(\operatorname{Log}(z))\right)' = 1$ . Comme par ailleurs, $\left(\exp(\operatorname{Log}(z))\right)' = \operatorname{Log}'(z) \exp(\operatorname{Log}(z)) = z \operatorname{Log}'(z)$ , on en déduit que 

$$
\boxed {\mathrm{Log} ^ {\prime} (z) = \frac {1}{z}.}
$$

Exercice 5.6 Montrer que la fonction de Bessel d'ordre 0 définie par 

$$
J _ {0} (z) = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(n !) ^ {2}} \left(\frac {z}{2}\right) ^ {2 n}
$$

est holomorphe sur $\mathbb{C}$ et que pour tout $z\in \mathbb{C}$ on a 

$$
J _ {0} ^ {\prime} (z) = - \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! \times (n + 1) !} \left(\frac {z}{2}\right) ^ {2 n + 1}.
$$

Plus généralement, on a le résultat suivant concernant les dérivées successives de la somme d'une série entière. Il se démontre par récurrence sur l'entier p en utilisant le théorème 5.4. 

PROPOSITION 5.7 Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R$ non nul. La somme $\phi$ de cette série entière est indéfiniment $\mathbb{C}$ -dérivable sur le disque de convergence $D(0, R)$ et pour tout $p \in \mathbb{N}^{*}$ on a 

$$
\phi^ {(p)}: z \in D (0, R) \longmapsto \sum_ {n = p} ^ {+ \infty} \frac {n !}{(n - p) !} a _ {n} z ^ {n - p}.
$$

## Exemples

1. La série entière complexe $\sum_{n} z^{n}$ admet pour rayon de convergence 1. La somme $\phi$ de cette série entière est donc indéfiniment $\mathbb{C}$ -dérivable sur $D(0,1)$ et pour tous $p \in \mathbb{N}^{*}$ et $z \in D(0,1)$ on a 

$$
\phi^ {(p)} (z) = \sum_ {n = p} ^ {+ \infty} \frac {n !}{(n - p) !} z ^ {n - p}.
$$

Comme la somme de la série entière est l'application $\phi: z \in D(0,1) \mapsto (1-z)^{-1}$ et que $\phi^{(p)}(z) = p! / (1-z)^{p+1}$ , on en déduit que 

$$
\boxed {\forall z \in D (0, 1) \qquad \frac {1}{(1 - z) ^ {p + 1}} = \sum_ {n = p} ^ {+ \infty} \mathcal {C} _ {n} ^ {p}   z ^ {n - p}.}
$$

2. Considérons la fonction de Bessel d'ordre 0 qui est la somme sur $\mathbb{C}$ de la série entière $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ . Nous avons établi à l'exercice 5.4 que cette série entière lacunaire a pour rayon de convergence $R = +\infty$ et pour tout $z \in \mathbb{C}$ , on peut écrire $J_{0}(z) = \sum_{k=0}^{+\infty} a_{k} z^{k}$ où $a_{k} = 0$ si $k$ est impair et $a_{k} = \frac{(-1)^{n}}{4^{n}(n!)^{2}}$ si $k$ est pair avec $k = 2n, n \in \mathbb{N}$ . Il résulte de la proposition 5.7 que $J_{0}$ est indéfiniment $\mathbb{C}$ -dérivable sur $\mathbb{C}$ . La dérivée seconde de $J_{0}$ est donnée par 

$$
\begin{array}{l l l} J _ {0} ^ {\prime \prime} (z) & = & \sum_ {k = 2} ^ {+ \infty} k (k - 1) a _ {k} z ^ {k - 2} \\ & & \overbrace {\sum_ {n = 1} ^ {+ \infty} (2 n + 1) (2 n) \underbrace {a _ {2 n + 1}} _ {= 0} z ^ {2 n - 1}} ^ {\text { indices   } k \text {   impairs   } k = 2 n + 1} + \overbrace {\sum_ {n = 0} ^ {+ \infty} (2 n + 2) (2 n + 1) a _ {2 n + 2} z ^ {2 n}} ^ {\text { indices   } k \text {   pairs   } k = 2 n + 2} \\ & = & \sum_ {n = 0} ^ {+ \infty} (2 n + 2) (2 n + 1) \frac {(- 1) ^ {n + 1}}{4 ^ {n + 1} ((n + 1) !) ^ {2}} z ^ {2 n} \\ & = & \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n + 1}}{n ! \times (n + 1) !} \frac {2 n + 1}{2} \left(\frac {z}{2}\right) ^ {2 n}. \end{array}
$$

## 5.2.3 Fonction développable en série entière

Jusqu'à présent notre propos a consisté, étant donné une série entière complexe de rayon de convergence R non nul, à étudier sur le disque de convergence les propriétés de la fonction qui est la somme de la série entière. Dans cette partie, nous nous intéressons au problème inverse : étant donné une fonction de la variable complexe définie dans un voisinage de l'origine, existe-t-il une série entière dont la somme soit cette fonction ? 

DÉFINITION 5.7 Soit f une fonction de C dans C définie dans un voisinage de l'origine. On dit que f est développable en série entière dans un voisinage de l'origine s'il existe une série entière complexe $\sum_{n} a_{n} z^{n}$ de rayon de convergence non nul et un voisinage V de l'origine tels que : 

$$
\forall z \in V \qquad f (z) = \sum_ {n = 0} ^ {+ \infty} a _ {n} z ^ {n}.
$$

## Exemples

1. Une fonction polynomiale $f_1: z \mapsto \sum_{n=0}^{d} c_n z^n$ de degré $d$ est développable en série entière dans un voisinage de l'origine car pour tout $z \in \mathbb{C}$ on a $f_1(z) = \sum_{n=0}^{+\infty} a_n z^n$ où les coefficients $(a_n)_n$ sont définis par $a_n = c_n$ pour tout $n \in \{0, \ldots, d\}$ et $a_n = 0$ sinon. 

2. La fonction $f_2: z \mapsto (1 - z)^{-1}$ est développable en série entière dans un voisinage de l'origine car pour tout $z \in D(0,1)$ on a $f_2(z) = \sum_{n=0}^{+\infty} z^n$ . 

3. La fonction $f_3: z \mapsto (1 - z^4)^{-1}$ est développable en série entière dans un voisinage de l'origine car par la substitution $z$ en $z^4$ dans l'expression obtenue dans l'exemple précédent, on obtient $f_3(z) = \sum_{k=0}^{+\infty} z^{4k}$ pour tout $z \in D(0,1)$ . 

4. La fonction exponentielle complexe est développable en série entière dans un voisinage de l'origine car pour tout $z \in \mathbb{C}$ on a, voir la définition 4.15 p. 204, $\exp(z) = \sum_{n=0}^{+\infty} \frac{1}{n!} z^n$ . 

5. Les fonctions sinus, cosinus, sinus hyperbolique et cosinus hyperbolique sont développables en série entière dans un voisinage de l'origine puisque d'après la proposition 4.21 p. 210, on a pour tout $z \in \mathbb{C}$ 

$$
\cos (z) = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n) !} z ^ {2 n}, \quad \sin (z) = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} z ^ {2 n + 1},
$$

$$
\operatorname{ch} (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n) !} z ^ {2 n}, \quad \operatorname{sh} (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) !} z ^ {2 n + 1}.
$$

## Remarques

1. Pour $z_0 \in \mathbb{C}^*$ , on dit qu'une fonction $f$ de $\mathbb{C}$ dans $\mathbb{C}$ est développable en série entière dans un voisinage de $z_0$ s'il existe une série entière complexe $\sum_n a_n z^n$ de rayon de convergence non nul et un voisinage $V$ de $z_0$ tels que 

$$
\forall z \in V \quad f (z) = \sum_ {n = 0} ^ {+ \infty} a _ {n} (z - z _ {0}) ^ {n}.
$$

2. Une application $f$ d'un ouvert $U$ de $\mathbb{C}$ dans $\mathbb{C}$ est dite analytique sur $U$ si pour tout $z_0 \in U$ l'application $f$ est développable en série entière dans un voisinage de $z_{0}$ . On démontre $^{(20)}$ que la somme d'une série entière de rayon de convergence R non nul est analytique dans le disque ouvert $D(0, R)$ . 

## THÉORÈME 5.5 (Série de Mac-Laurin)

Soit f une fonction de C dans C développable en série entière dans un voisinage de l'origine. Il existe un voisinage V de l'origine tel que f soit indéfiniment C-dérivable sur V et 

$$
\forall z \in V \quad f (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} f ^ {(n)} (0) z ^ {n}.
$$

La série entière $\sum_{n} \frac{1}{n!} f^{(n)}(0) z^{n}$ est appelée série de Mac-Laurin de $f$ . 

Démonstration Soit $f$ une fonction complexe de la variable complexe développable en série entière dans un voisinage de l'origine. D'après la définition 5.7, il existe un voisinage $V$ de 0 et une série entière $\sum_{n} a_{n} z^{n}$ de rayon de convergence $R$ non nul tels que pour tout $z \in V$ on ait : $f(z) = \sum_{n=0}^{+\infty} a_{n} z^{n}$ . 

D'après la proposition 5.7, l'application $f$ , qui sur $V$ est la somme de la série entière $\sum_{n} a_{n} z^{n}$ , est indéfiniment dérivable et pour tous $p \in \mathbb{N}^{*}$ et $z \in V$ on a 

$$
f ^ {(p)} (z) = \sum_ {k = p} ^ {+ \infty} \frac {k !}{(k - p) !} a _ {k} z ^ {k - p} = p! a _ {p} + \sum_ {k = p + 1} ^ {+ \infty} \frac {k !}{(k - p) !} a _ {k} z ^ {k - p}.
$$

En évaluant cette expression en $z=0$ , on obtient $f^{(p)}(0)=p!a_{p}$ pour tout $p\in\mathbb{N}^{*}$ . On a aussi $f(0)=a_{0}=0!a_{0}$ . On en déduit que pour tout $n\in\mathbb{N}$ on a $a_{n}=\frac{1}{n!}f^{(n)}(0)$ et par conséquent que pour tout $z\in V$ , on a $f(z)=\sum_{n=0}^{+\infty}\frac{1}{n!}f^{(n)}(0)z^{n}$ . $\square$ 

COROLLAIRE 5.2 (Unicité du développement en série entière)
Soit f une fonction de C dans C définie dans un voisinage de l'origine. Si f est développable en série entière dans un voisinage de l'origine alors ce développement est unique et est donné par la série de Mac-Laurin. 

Démonstration Il a été établi dans la preuve du théorème 5.5 que si $f$ est une fonction complexe admettant un développement en série entière dans un voisinage de l'origine de la forme $f(z) = \sum_{n=0}^{+\infty} a_n z^n$ alors $a_n = \frac{1}{n!} f^{(n)}(0)$ . Le développement est donc entièrement déterminé par $f$ et est unique : il s'agit du développement de Mac-Laurin. 

Remarque Le théorème 5.5 a une conséquence intéressante. Si deux fonctions $f$ et $g$ , développables en série entière dans un voisinage $V$ de l'origine, sont telles que 

$$
\exists r \in \mathbb {R} _ {+} ^ {*} \quad \forall z \in D (0, r) \quad f (z) = g (z)
$$

alors ces deux fonctions sont égales sur tout l'ensemble V. 

Si $f$ est une fonction de $\mathbb{C}$ dans $\mathbb{C}$ admettant un développement en série entière dans un voisinage $V$ de l'origine de la forme $f(z) = \sum_{k=0}^{+\infty} a_k z^k$ alors, en restriction aux valeurs $x$ réelles de la variable, on a pour tout $n \in \mathbb{N}$ 

$$
f (x) = \sum_ {k = 0} ^ {n} a _ {k} x ^ {k} + x ^ {n + 1} \sum_ {k = 0} ^ {+ \infty} a _ {n + 1 + k} x ^ {k} = \sum_ {k = 0} ^ {n} a _ {k} x ^ {k} + \mathcal {O} _ {0} (x ^ {n}).
$$

Cette expression constitue le développement limité $^{(21)}$ à l'ordre n de f à l'origine. 

Le résultat suivant, qui est un corollaire du théorème 5.5, étend au cas des fonctions de la variable complexe la notion de développement limité. 

PROPOSITION 5.8 (Développement limité d'une fonction complexe) Soit f une fonction de C dans C admettant un développement en série entière dans un voisinage V de l'origine de la forme $f(z) = \sum_{k=0}^{+\infty} a_k z^k$ . 

Pour tout $n \in \mathbb{N}$ , $f$ admet un développement limité d'ordre $n$ en 0 donné par : 

$$
\forall z \in V \qquad f (z) = \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} + \mathcal {O} _ {0} (z ^ {n}).
$$

Démonstration Désignons par $R$ le rayon de convergence de la série entière $\sum_{n} a_{n} z^{n}$ . L'ordre $n$ du développement limité étant fixé, il s'agit de montrer que pour tout $z \in V$ , 

$$
f (z) - \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} = z ^ {n} \varepsilon (z) \quad \text {   avec   } \lim _ {z \to 0} \varepsilon (z) = 0.
$$

Pour $z \in V$ , on a 

$$
f (z) - \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} = \sum_ {k = n + 1} ^ {+ \infty} a _ {k} z ^ {k} = z ^ {n + 1} \sum_ {k = 0} ^ {+ \infty} a _ {n + k + 1} z ^ {k} = z ^ {n} \varepsilon (z)
$$

où on a posé $\varepsilon(z) = z\sum_{k=0}^{+\infty}a_{n+k+1}z^k$ . 

Intéressons-nous à la série entière $\sum_{k} a_{n+k+1} z^{k}$ ; elle a même rayon de convergence que la série entière $\sum_{k} a_{k} z^{k}$ , voir p. 236. Elle converge donc dans $D(0, R)$ et sa somme $\psi$ est une fonction continue sur $D(0, R)$ . On en déduit que pour tout $z \in D(0, R)$ on a $\varepsilon(z) = z \phi(z)$ ce qui implique que $\lim_{z \to 0} \varepsilon(z) = 0$ car $\phi$ est continue en 0. Le résultat est démontré. 

Le théorème 5.5 indique que toute fonction complexe développable en série entière dans un voisinage de l'origine est indéfiniment C-dérivable sur un voisinage de l'origine ; elle est donc en particulier holomorphe dans ce voisinage. Ce résultat admet une réciproque : toute fonction holomorphe dans un voisinage de l'origine est développable en série entière dans un voisinage de l'origine. Plus précisément, on a le résultat suivant que nous admettrons $^{(22)}$ . 

THÉORÈME 5.6 Soit f une fonction holomorphe dans un disque ouvert $D(0,r)$ (où $r\in\mathbb{R}_{+}^{*}$ ). Il existe une série entière $\sum_{n}a_{n}z^{n}$ de rayon de convergence $R$ avec $R\geqslant r$ telle que : 

$$
\forall z \in D (0, r) \qquad f (z) = \sum_ {n = 0} ^ {+ \infty} a _ {n} z ^ {n}.
$$

## Remarques

1. Les théorèmes 5.4, 5.5 et 5.6 nous indiquent qu'il y a coïncidence entre l'ensemble des fonctions holomorphes sur un ouvert $U$ de $\mathbb{C}$ et l'ensemble des fonctions analytiques sur $U$ (i.e. développables en séries entières au voisinage de $z_{0}$ pour tout $z_{0} \in U$ ). 

2. Il résulte du théorème 5.6 que si une fonction $f$ est holomorphe dans le disque ouvert $D(0, r)$ alors elle est indéfiniment $\mathbb{C}$ -dérivable dans $D(0, r)$ puisque la somme d'une série entière est indéfiniment $\mathbb{C}$ -dérivable sur son disque de convergence, voir la proposition 5.7. En particulier, la dérivée d'une fonction holomorphe est elle-même une fonction holomorphe. Cette propriété est très forte et est spécifique aux fonctions de la variable complexe ; elle n'est bien entendu pas vraie dans le cas des fonctions réelles de la variable réelle. 

## Développement en série entière des fractions rationnelles

Rappelons qu'une fonction polynomiale $p: z \in \mathbb{C} \mapsto \sum_{k=0}^{d} a_k z^k$ ( $d \in \mathbb{N}$ ) définit une série entière complexe dont les coefficients d'ordre supérieur à $d$ sont nuls et dont les coefficients d'ordre inférieur où égal à $d$ sont égaux aux coefficients de même ordre du polynôme. 

Considérons deux polynômes $P$ et $Q$ de $\mathbb{C}[X]$ premiers entre eux (i.e. sans racine commune) et intéressons-nous au développement en série entière de la fonction rationnelle $F: z \mapsto P(z)/Q(z)$ dans un voisinage de l'origine. On peut déjà remarquer que si 0 est un pôle de $F$ (i.e. si 0 est une racine de $Q$ ) alors $F$ ne peut avoir de développement en série entière dans un voisinage de l'origine en vertu du théorème 5.5. 

Désignons par $\alpha_{1},\ldots,\alpha_{q}$ les racines distinctes de $Q$ , supposées non nulles, et par $\eta_{1},\ldots,\eta_{q}$ leur multiplicité respective. La fraction rationnelle $F$ admet une décomposition en éléments simples dans $\mathbb{C}(X)$ de la forme $^{(23)}$ : 

$$
F (z) = E (z) + \sum_ {i = 1} ^ {q} \sum_ {j = 1} ^ {\eta_ {i}} \frac {\beta_ {i j}}{(z - \alpha_ {i}) ^ {j}},
$$

où E désigne la partie entière $^{(24)}$ de F et les $\beta_{ij}$ désignent des complexes. La fonction polynomiale E constitue son propre développement en série entière dans un voisinage de l'origine. Pour déterminer le développement en série entière dans un voisinage de l'origine de la fonction rationnelle F, il suffit de savoir calculer le développement en série entière dans un voisinage de l'origine des fonctions de la forme $\phi: z \mapsto (z - a)^{-p}$ où a désigne un complexe non nul et p un entier naturel non nul. 

Il a été établi p. 253 que pour tout $z \in D(0,1)$ on a 

$$
\frac {1}{(1 - z) ^ {p + 1}} = \sum_ {n = p} ^ {+ \infty} \mathcal {C} _ {n} ^ {p} z ^ {n - p}.
$$

On en déduit que pour tout $z \in D(0, |a|)$ , 

$$
\begin{array}{r c l} \frac {1}{(z - a) ^ {p + 1}} & = & \frac {(- 1) ^ {p + 1}}{a ^ {p + 1}} \frac {1}{(1 - \frac {z}{a}) ^ {p + 1}} = \frac {(- 1) ^ {p + 1}}{a ^ {p + 1}} \sum_ {n = p} ^ {+ \infty} \mathcal {C} _ {n} ^ {p} \left(\frac {z}{a}\right) ^ {n - p} \\ & = & (- 1) ^ {p + 1} \sum_ {n = p} ^ {+ \infty} \mathcal {C} _ {n} ^ {p} \frac {1}{a ^ {n + 1}} z ^ {n - p}. \end{array}
$$

On en conclut que toute fonction rationnelle qui n'admet pas 0 pour pôle est développable en série entière dans un voisinage de l'origine et que le rayon de convergence R de la série entière est égal au minimum des distances entre 0 et les pôles de F, i.e. $R = \min_{1 \leqslant i \leqslant q} |\alpha_i|$ . 

On obtient l'expression du développement en série entière dans un voisinage de l'origine d'une fonction rationnelle en considérant successivement les différents termes de la décomposition en éléments simples de la fraction rationnelle. 

## Exemples

1. Le développement en série entière dans un voisinage de l'origine de la fonction rationnelle $z \mapsto \frac{1}{1 - z^2}$ s'obtient de la manière suivante. Pour tout $z \in D(0,1)$ on a 

$$
\frac {1}{1 - z ^ {2}} = \frac {\frac {1}{2}}{1 - z} + \frac {\frac {1}{2}}{1 + z} = \frac {1}{2} \sum_ {n = 0} ^ {+ \infty} z ^ {n} + \frac {1}{2} \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} z ^ {n} = \sum_ {n = 0} ^ {+ \infty} z ^ {2 n}.
$$

2. Pour obtenir le développement en série entière dans un voisinage de l'origine de la fonction rationnelle $F: z \mapsto \frac{z^{2} + i}{z^{4} - 1}$ , on part de la décomposition en éléments simples de la fraction rationnelle qui est donnée par $^{(24)}$ : 

$$
{\frac {X ^ {2} + \mathrm{i}}{X ^ {4} - 1}} = {\frac {{\frac {1}{4}} (1 + \mathrm{i})}{X - 1}} + {\frac {- {\frac {1}{4}} (1 + \mathrm{i})}{X - \mathrm{i}}} + {\frac {- {\frac {1}{4}} (1 + \mathrm{i})}{X + 1}} + {\frac {{\frac {1}{4}} (1 + \mathrm{i})}{X + \mathrm{i}}}.
$$

Pour tout $z \in D(0,1)$ , on a 

$$
\begin{array}{l l l l l l l} \frac {1}{z - 1} & = & - \sum_ {n = 0} ^ {+ \infty} z ^ {n} & \text {et} & \frac {1}{z - \mathrm{i}} & = & \frac {\mathrm{i}}{1 + \mathrm{i} z} = - \sum_ {n = 0} ^ {+ \infty} (- \mathrm{i}) ^ {n + 1} z ^ {n} \\ \frac {1}{z + 1} & = & \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} z ^ {n} & \text {et} & \frac {1}{z + \mathrm{i}} & = & - \frac {\mathrm{i}}{1 - \mathrm{i} z} = - \sum_ {n = 0} ^ {+ \infty} \mathrm{i} ^ {n + 1} z ^ {n}. \end{array}
$$

On en déduit que la fonction rationnelle $F$ admet pour développement en série entière dans un voisinage de l'origine $\sum_{n=0}^{+\infty} a_n z^n$ où pour tout $n \in \mathbb{N}$ on a 

$$
a _ {n} = \frac {1}{4} (1 + \mathrm{i}) (- 1 + (- \mathrm{i}) ^ {n + 1} - (- 1) ^ {n} - \mathrm{i} ^ {n + 1}) = \left\{ \begin{array}{r l} 0 & \text {si n est impair} \\ - \mathrm{i} & \text {si n = 4k,k\in\mathbb {N}} \\ - 1 & \text {si n = 4k + 2,k\in\mathbb {N}} \end{array} \right.
$$

On en conclut que pour tout $z \in D(0,1)$ on a $F(z) = -\sum_{k=0}^{+\infty} \alpha_k z^{2k}$ avec $\alpha_k = i$ si $k$ est impair et $\alpha_k = 1$ si $k$ est pair. 

On peut obtenir sur cet exemple l'expression du développement en série entière plus rapidement en remarquant que 

$$
\frac {z ^ {2} + \mathrm{i}}{z ^ {4} - 1} = - z ^ {2} \frac {1}{1 - z ^ {4}} - \mathrm{i} \frac {1}{1 - z ^ {4}} \quad \mathrm{et} \quad \frac {1}{1 - z ^ {4}} = \sum_ {k = 0} ^ {+ \infty} z ^ {4 k}.
$$

3. Déterminons le développement en série entière dans un voisinage de l'origine de la fonction rationnelle $F: z \mapsto \frac{1}{z^2 + z + 1}$ . En notant $j = e^{i\frac{2\pi}{3}}$ , la décomposition en éléments simples de la fraction rationnelle $F$ est 

$$
\frac {1}{X ^ {2} + X + 1} = - \frac {\mathrm{i}}{\sqrt {3}} \frac {1}{X - \mathrm{j}} + \frac {\mathrm{i}}{\sqrt {3}} \frac {1}{X - \overline {{\mathrm{j}}}}.
$$

On en déduit que pour tout $z \in D(0,1)$ , on a 

$$
\begin{array}{r l} \frac {1}{z ^ {2} + z + 1} & = \frac {\mathrm{i}}{\mathrm{j} \sqrt {3}} \frac {1}{1 - \frac {X}{\mathrm{j}}} - \frac {\mathrm{i}}{\overline {{\mathrm{j}}} \sqrt {3}} \frac {1}{1 - \frac {X}{\overline {{\mathrm{j}}}}} \\ & = \frac {\mathrm{i}}{\mathrm{j} \sqrt {3}} \sum_ {n = 0} ^ {+ \infty} \frac {1}{\mathrm{j} ^ {n}} z ^ {n} - \frac {\mathrm{i}}{\overline {{\mathrm{j}}} \sqrt {3}} \sum_ {n = 0} ^ {+ \infty} \frac {1}{\overline {{\mathrm{j}}} ^ {n}} z ^ {n} = \frac {\mathrm{i}}{\sqrt {3}} \sum_ {n = 0} ^ {+ \infty} \left(\frac {1}{\mathrm{j} ^ {n + 1}} - \frac {1}{\overline {{\mathrm{j}}} ^ {n + 1}}\right) z ^ {n}. \end{array}
$$

En remarquant que d'une part $j^{n+1}\bar{j}^{n+1} = (j\bar{j})^{n+1} = |j|^{2(n+1)} = 1$ et que d'autre part $\bar{j}^{n+1} - j^{n+1} = e^{-i\frac{2}{3}\pi(n+1)} - e^{i\frac{2}{3}\pi(n+1)} = -2i\sin(\frac{2}{3}\pi(n+1))$ , on obtient 

$$
{\frac {1}{z ^ {2} + z + 1}} = {\frac {2}{\sqrt {3}} \sum_ {n = 0} ^ {+ \infty} \sin \left(\frac {2}{3} \pi (n + 1)\right) z ^ {n}.}
$$

La série entière obtenue est une série entière lacunaire puisque si $n+1$ est un multiple de 3 on a $\sin\left(\frac{2}{3}\pi(n+1)\right)=0$ . On peut avoir recours à MAPLE pour expliciter ses coefficients et comparer au résultat obtenu avec la commande series de MAPLE. 

> a:=n->(2/sqrt(3))*sin((2*Pi*(n+1)/3)): 

> seq(a(i), i=0..12); 

$$
1, - 1, 0, 1, - 1, 0, 1, - 1, 0, 1, - 1, 0, 1
$$

> convert(series(1/(1+x+x^2), x=0,13),polynom); 

$$
1 - x + x ^ {3} - x ^ {4} + x ^ {6} - x ^ {7} + x ^ {9} - x ^ {1 0} + x ^ {1 2}
$$

Exercice 5.7 Déterminer le développement en série entière dans un voisinage de l'origine de la fonction rationnelle $z \mapsto \frac{z}{(z - 1)^2(z - 2)}$ . 

## 5.3 Série entière de la variable réelle

## 5.3.1 Propriétés des séries entières réelles

On appelle série entière de la variable réelle (ou série entière réelle) toute série d'applications de R dans R de terme général $f_{n}: x \in R \mapsto a_{n} x^{n}$ où $a_{n} \in R$ . Pour tout $n \in N$ , le réel $a_{n}$ est appelé coefficient d'ordre n de la série entière. 

Une série entière de la variable réelle étant définie d'une manière analogue à une série entière de la variable complexe, on peut introduire un cadre d'étude similaire. En particulier le rayon de convergence d'une série entière réelle est défini de la même manière que celui d'une série entière complexe, voir la définition 5.3. D'un point de vue pratique, le rayon de convergence d'une série entière réelle peut lui aussi être calculé en ayant recours aux règles de Cauchy ou de D'Alembert, voir les propositions 5.4 et 5.5. Par ailleurs, le rayon de convergence d'une série entière réelle $\sum_{n} a_{n} x^{n}$ est le même que celui de la série entière complexe $\sum_{n} a_{n} z^{n}$ à coefficients $a_{n}$ réels. 

Les différentes propriétés de convergence d'une série entière réelle de rayon de convergence R non nul sont les suivantes : 

- la série entière converge simplement et absolument sur ] - R, R[; 

- la série entière diverge grossièrement sur ] - ∞, -R[ et sur ]R, +∞[ ; 

- en $R$ et en $-R$ , la série entière peut selon les cas converger ou diverger; une étude spécifique est requise; 

- quel que soit le réel $r$ avec $0 < r < R$ , la série entière converge normalement et uniformément sur l'intervalle $[-r, r]$ . 

Les résultats qui suivent donnent les propriétés de la somme d'une série entière sur l'intervalle de convergence de la série. Ils découlent des résultats généraux concernant la somme des séries de fonctions réelles de la variable réelle, voir le chap. 3, et du fait que le terme général de la série, qui est un monôme, est de classe $C^{\infty}$ sur R. 

THÉORÈME 5.7 (Continuité d'une série entière réelle)
Soit $\sum_{n} a_{n} x^{n}$ une série entière réelle de rayon de convergence $R$ non nul. Sa somme $\phi$ est une application continue sur l'intervalle ] - $R$ , $R[$ . 

Démonstration Il n'est pas possible d'appliquer le théorème 3.7 p. 135 sur l'intervalle ]-R, R[ car on ne peut pas être assuré de la convergence uniforme de la série entière sur cet intervalle. Toutefois, pour tout r ∈]0, R[, on a convergence uniforme de la série entière sur ]-r, r[ et on peut donc appliquer le théorème 3.7 sur cet intervalle. 

Nous allons montrer que quel que soit le réel $x_0$ de l'intervalle ] - R, R[, la somme de la série est continue en $x_0$ . Pour $x_0 \in ] - R$ , R[ fixé, considérons le réel $r = |x_0| + \frac{1}{2}(R - |x_0|)$ ; on a $x_0 \in [-r, r]$ et $r < R$ . Puisque la série entière converge uniformément sur ] - r, r[, d'après le théorème 3.7, sa somme $\phi$ est continue sur ] - r, r[ et par conséquent en $x_0$ . Le théorème est démontré. 

Remarque En complément au théorème 5.7, on a le résultat suivant : si la série numérique $\sum_{n}a_{n}R^{n}$ converge alors l'application $\phi$ est continue à gauche en $R$ et si la série numérique $\sum_{n}a_{n}(-R)^{n}$ converge alors l'application $\phi$ est continue à droite en $-R$ . 

THÉORÈME 5.8 (Dérivabilité d'une série entière réelle)
Soit $\sum_{n} a_{n} x^{n}$ une série entière réelle de rayon de convergence $R$ non nul et de somme $\phi$ . L'application $\phi$ est une application dérivable sur ] - R, R[ et pour tout $x \in$ ] - R, R[ on a 

$$
\phi^ {\prime} (x) = \sum_ {n = 0} ^ {+ \infty} (n + 1) a _ {n + 1} x ^ {n} = \sum_ {n = 1} ^ {+ \infty} n a _ {n} x ^ {n - 1}.
$$

Démonstration On procède comme dans la preuve du théorème 5.7 : quel que soit le réel $x_0$ de l'intervalle ] - R, R[, il existe un réel $r \in]0$ , R[ tel que $x_0 \in] - r, r[$ . Puisque la série entière converge uniformément sur ] - r, r[, on peut appliquer le théorème 3.9 sur l'intervalle ] - r, r[. On obtient la dérivabilité en $x_0$ de la somme $\phi$ de la série entière et la relation $\phi'(x_0) = \sum_{n=1}^{+\infty} n a_n x_0^{n-1}$ . Par ailleurs, en effectuant le changement d'indice $n$ en $n-1$ , on obtient l'égalité entre les deux sommes indiquée dans le théorème.. 

Plus généralement, on a le résultat suivant qui découle du théorème 5.8 par récurrence sur l'ordre de dérivation. 

COROLLAIRE 5.3 Soit $\sum_{n} a_{n} x^{n}$ une série entière réelle de rayon de convergence $R$ non nul et de somme $\phi$ . L'application $\phi$ est indéfiniment dérivable sur ] - $R$ , $R[$ et pour tout $p \in \mathbb{N}^{*}$ on $a$ 

$$
\phi^ {(p)}: x \in ] - R, R [ \longmapsto \sum_ {n = p} ^ {+ \infty} \frac {n !}{(n - p) !} a _ {n} x ^ {n - p}.
$$

On a également le résultat suivant qui concerne l'intégrabilité de la somme d'une série entière réelle. 

PROPOSITION 5.9 Soit $\sum_{n} a_{n} x^{n}$ une série entière réelle de rayon de convergence $R$ non nul et de somme $\phi$ . Quels que soient les réels $\alpha$ et $\beta$ dans ]-R, R[ avec $\alpha < \beta$ , l'application $\phi$ est Riemann-intégrable sur $[\alpha, \beta]$ et 

$$
\int_ {\alpha} ^ {\beta} \phi (x) \mathrm{d} x = \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} (\beta^ {n + 1} - \alpha^ {n + 1}).
$$

Démonstration Par hypothèse, la série de fonctions de terme général $f_{n}: x \mapsto a_{n}x^{n}$ converge uniformément sur tout intervalle compact inclus dans $[-R, R[$ . Elle converge donc sur $[\alpha, \beta]$ pour tous $\alpha, \beta \in] - R$ , $R[$ avec $\alpha < \beta$ . Par ailleurs, les fonctions polynomiales $f_{n}$ étant Riemann-intégrables sur tout intervalle fermé et borné, il résulte du théorème 3.8 p. 136 que : 

$$
\int_ {\alpha} ^ {\beta} \phi (x) \mathrm{d} x = \sum_ {n = 0} ^ {+ \infty} \int_ {\alpha} ^ {\beta} a _ {n} x ^ {n} \mathrm{d} x = \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} (\beta^ {n + 1} - \alpha^ {n + 1}).
$$

Le résultat est démontré. 

□ 

On a le corollaire suivant qui permet de calculer la somme de certaines séries entières. 

COROLLAIRE 5.4 Soit $\sum_{n} a_{n} x^{n}$ une série entière réelle de rayon de convergence $R$ non nul et de somme $\phi$ . La série $\sum_{n \geqslant 1} \frac{a_{n-1}}{n} x^{n}$ a pour rayon de convergence $R$ et 

$$
\forall x \in ] - R, R [ \quad \sum_ {n = 1} ^ {+ \infty} \frac {a _ {n - 1}}{n} x ^ {n} = \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} x ^ {n + 1} = \int_ {0} ^ {x} \phi (t) \mathrm{d} t.
$$

Démonstration On a établi à la proposition 5.2 que les séries $\sum_{n} \frac{1}{n+1} a_{n} x^{n}$ et $\sum_{n} a_{n} x^{n}$ ont le même rayon de convergence. Pour $x \in]0$ , $R[$ fixé, appliquons la proposition 5.9 avec $\alpha = 0$ et $\beta = x$ , on a 

$$
\int_ {0} ^ {x} \phi (t) \mathrm{d} t = \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} x ^ {n + 1} = x \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} x ^ {n}.
$$

Pour $x \in ] - R, 0[$ , le résultat est obtenu de la même manière en prenant $\alpha = x$ et $\beta = 0$ . Si $x = 0$ , l'égalité a encore lieu car on a $\int_{0}^{x} \phi(t) \, dt = 0$ et $\sum_{n=0}^{+\infty} \frac{a_n}{n+1} x^{n+1} = 0$ . 

La série géométrique $\sum_{n} x^{n}$ est une série entière de rayon $R = 1$ et de somme $\phi : x \mapsto 1/(1 - x)$ . On en déduit du corollaire 5.4 que la série entière $\sum_{n \geqslant 1} \frac{1}{n} x^{n}$ a pour rayon de convergence 1 et que sa somme $\psi$ est donnée sur $[-1, 1[\text{ par } :$ 

$$
\dot {\psi} (x) = \int_ {0} ^ {x} \frac {1}{1 - t} \mathrm{d} t = - \ln (1 - x).
$$

Du point de vue pratique, on peut présenter les calculs sous la forme suivante : 

$$
\begin{array}{r c l} \sum_ {n = 1} ^ {+ \infty} \frac {1}{n} x ^ {n} & = & \sum_ {n = 0} ^ {+ \infty} \frac {1}{n + 1} x ^ {n + 1} = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {x} t ^ {n} \mathrm{d} t \\ & = & \int_ {0} ^ {x} \left(\sum_ {n = 0} ^ {+ \infty} t ^ {n}\right) \mathrm{d} t = \int_ {0} ^ {x} \frac {1}{1 - t} \mathrm{d} t = - \ln (1 - x). \end{array}
$$

On a donc la relation suivante : 

$$
\boxed {\forall x \in ] - 1, 1 [ \quad \sum_ {n = 1} ^ {+ \infty} \frac {1}{n} x ^ {n} = - \ln (1 - x)}
$$

et par substitution de $x$ en $-x$ , on obtient la relation : 

$$
\boxed {\forall x \in ] - 1, 1 [ \quad \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n}}{n} x ^ {n} = - \ln (1 + x)}
$$

De même, la série entière $\sum_{n} x^{2n}$ a pour rayon de converge 1 et pour somme $\phi : x \in] - 1, 1[\mapsto \frac{1}{1 - x^2}$ . Il s'agit d'une série entière lacunaire dont les coefficients $(a_n)_n$ sont données par $a_n = 0$ si $n$ est impair et $a_n = 1$ si $n$ est pair. Le corollaire 5.4 indique que la série entière $\sum_{n \geqslant 1} \frac{a_{n-1}}{n} x^n$ a pour rayon de convergence 1 et que sa somme $\psi$ est donnée sur $] - 1, 1[$ par : 

$$
\psi (x) = \sum_ {n = 0} ^ {+ \infty} \frac {a _ {n}}{n + 1} x ^ {n + 1} = \sum_ {k = 0} ^ {+ \infty} \frac {1}{2 k + 1} x ^ {2 k + 1} = \int_ {0} ^ {x} \frac {1}{1 - t ^ {2}} \mathrm{d} t = \operatorname{argth} (x).
$$

On en déduit la relation : 

$$
\boxed {\forall x \in ] - 1, 1 [ \quad \sum_ {n = 0} ^ {+ \infty} \frac {1}{2 n + 1}   x ^ {2 n + 1} = \operatorname{argth} (x)}
$$

Sur le même principe, la série entière $\sum_{n}(-1)^{n}x^{2n}$ a pour rayon de convergence 1 et pour somme $\phi : x \in] - 1, 1[\mapsto \frac{1}{1 + x^2}$ . Le corollaire 5.4 permet d'obtenir la relation : 

$$
\boxed {\forall x \in ] - 1, 1 [ \quad \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{2 n + 1} x ^ {2 n + 1} = \arctan (x)}
$$

## 5.3.2 Développement en série entière d'une fonction de la variable réelle

À l'instar de ce qui a été fait avec les fonctions de la variable complexe, on peut se demander si une fonction de la variable réelle définie dans un voisinage de l'origine est la somme d'une série entière de la variable réelle. Le théorème 5.6 indique que toute fonction de la variable complexe holomorphe dans un voisinage de l'origine est développable en série entière dans un voisinage de l'origine. Nous allons voir que dans le cas des fonctions de la variable réelle, une fonction dérivable (et même de classe $\mathcal{C}^{\infty}$ ) dans un voisinage de l'origine n'est pas nécessairement développable en série entière. 

DÉFINITION 5.8 Une fonction réelle de la variable réelle f définie dans un voisinage de l'origine est dite développable en série entière dans un voisinage de l'origine s'il existe une série entière réelle de rayon de convergence R non nul et un réel r ∈]0, R[ tel que 

$$
\forall x \in ] - r, r [ \quad f (x) = \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {n}.
$$

## Exemples

1. Une fonction polynomiale réelle $f_1: x \mapsto \sum_{n=0}^{d} c_n x^n$ de degré $d$ est développable en série entière dans un voisinage de l'origine car pour tout $x \in \mathbb{R}$ on a $f_1(x) = \sum_{n=0}^{+\infty} a_n x^n$ où les coefficients $(a_n)_n$ sont définis par $a_n = c_n$ pour tout $n \in \{0, \ldots, d\}$ et $a_n = 0$ sinon. 

2. La fonction $f_2: x \mapsto (1 - x)^{-1}$ est développable en série entière dans un voisinage de l'origine car pour tout $x \in ]-1, 1[$ on a $f_2(x) = \sum_{n=0}^{+\infty} x^n$ , voir p. 3. 

3. La fonction $f_3: x \mapsto (1 - x^2)^{-1}$ est développable en série entière dans un voisinage de l'origine car, par substitution de $x$ en $x^2$ dans l'expression de $f_2(x)$ , on obtient $f_3(x) = \sum_{n=0}^{+\infty} x^{2n}$ pour tout $x \in] - 1, 1[$ . 

4. La fonction exponentielle est développable en série entière dans un voisinage de l'origine car pour tout réel $x$ on a $\mathrm{e}^x = \sum_{n=0}^{+\infty} \frac{1}{n!} x^n$ , voir p. 3. 

Comme dans le cas des fonctions complexes de la variable complexe, le résultat suivant indique que si une fonction réelle de la variable réelle est développable en série entière de la variable réelle dans un voisinage de l'origine alors, dans un voisinage de l'origine, $f$ est égale à sa série de Mac-Laurin. La démonstration de ce résultat, qui reprend les idées développées dans celle du théorème 5.5, est omise. 

## PROPOSITION 5.10 (Série de Mac-Laurin)

Soit $f$ une fonction réelle de la variable réelle développable en série entière dans un voisinage de l'origine. Il existe un réel $r$ strictement positif tel que $f$ est de classe $C^\infty$ sur $] - r, r[$ et 

$$
\forall x \in ] - r, r [ \quad f (x) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} f ^ {(n)} (0) x ^ {n}.
$$

La série entière réelle $\sum_{n} \frac{1}{n!} f^{(n)}(0) x^{n}$ est appelée série de Mac-Laurin de $f$ . 

On déduit de la proposition 5.10 le corollaire suivant qui indique que si une fonction est développable en série entière dans un voisinage de l'origine alors ce développement est celui donné par la série de Mac-Laurin. 

COROLLAIRE 5.5 Soit f une fonction réelle de la variable réelle définie dans un voisinage de l'origine. Si f est développable en série entière dans un voisinage de l'origine alors ce développement est unique et est donné par la série de Mac-Laurin. 

Remarque La proposition 5.10 indique que toute fonction-réelle de la variable réelle développable en série entière sur un intervalle ] - r, r[, où $r \in \mathbb{R}_{+}^{*}$ , est de classe $\mathcal{C}^{\infty}$ sur cet intervalle. Mais la réciproque est fausse : il existe des fonctions de classe $\mathcal{C}^{\infty}$ sur un voisinage de l'origine qui ne sont pas développables en série entière dans un voisinage de l'origine. C'est le cas par exemple de l'application $f$ définie sur $\mathbb{R}$ par $f(x) = \exp(-1/x^{2})$ si $x \neq 0$ et $f(0) = 0$ . Cette application est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ et pour tout $n \in \mathbb{N}$ on a $f^{(n)}(0) = 0$ . La série de Mac-Laurin de $f$ est donc la série nulle mais il n'existe aucun voisinage de 0 sur lequel $f$ coïncide avec la fonction nulle. 

Étant donné une application $f$ de classe $\mathcal{C}^{\infty}$ sur un intervalle ] - $r, r[$ avec $r \in \mathbb{R}_{+}^{*}$ , on peut également se poser la question de savoir à quelle condition il existe une série entière dont elle soit la somme. D'après le corollaire 5.5, si une telle série existe, elle est nécessairement unique et est égale à la série de Mac-Laurin. Le problème est de savoir si la série de Mac-Laurin a un rayon de convergence non nul et, le cas échéant, si sa somme est bien égale à $f$ sur un voisinage de l'origine. 

Considérons une application $f$ de classe $\mathcal{C}^{\infty}$ sur un intervalle $[-r, r[$ et appliquons la formule de Taylor-Mac-Laurin $^{(25)}$ à l'ordre $n$ entre 0 et $x$ pour $x \in] - r, r[; \text{il existe } \theta \in]0, 1[$ tel que : 

$$
f (x) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (0)}{k !} x ^ {k} + \frac {f ^ {(n + 1)} (\theta x)}{(n + 1) !} x ^ {n + 1}.
$$

Cette relation indique que $f(x) = S_n(x) + R_n(x)$ où $S_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!} x^k$ est la somme partielle d'ordre $n$ de la série de Mac-Laurin $\sum_{n} \frac{f^{(n)}(0)}{n!} x^n$ et $R_n(x) = \frac{f^{(n+1)}(\theta x)}{(n+1)!} x^{n+1}$ correspond à un reste d'ordre $n$ . 

Il est clair que si pour tout $x \in ] - r, r[, R_n(x)$ tend vers 0 quand $n$ tend vers $+\infty$ alors $S_n(x)$ tend vers $f(x)$ et cela signifie que la série de Mac-Laurin associée à $f$ est convergente sur $] - r, r[$ et de somme $f$ . Inversement, si la série de Mac-Laurin associée à $f$ est convergente sur $] - r, r[$ alors pour tout $x \in ] - r, r[,$ la quantité $R_n(x) = f(x) - S_n(x)$ tend vers 0 quand $n$ tend vers $+\infty$ . On en déduit qu'une condition nécessaire et suffisante pour qu'une fonction $f$ de classe $C^\infty$ sur un intervalle $] - r, r[$ soit somme de sa série de Mac-Laurin sur $] - r, r[$ est que pour tout $x \in ] - r, r[$ la quantité $R_n(x)$ tende vers 0 quand $n$ tend vers $+\infty$ . 

D'un point de vue pratique, vérifier que pour tout $x \in ] - r, r[$ la quantité $R_n(x)$ tend vers 0 quand $n$ tend vers $+\infty$ peut se révéler ardu, en particulier en raison du fait que $\theta$ est généralement difficile à déterminer. Le résultat suivant qui se contente de donner une condition suffisante pour qu'une fonction réelle de la variable réelle soit développable en série entière dans un voisinage de l'origine est d'une utilisation plus aisée. 

THEORÈME 5.9 Soient $r$ un réel strictement positif et $f$ une application de $] - r, r[$ dans $\mathbb{R}$ de classe $\mathcal{C}^{\infty}$ . Si $f$ a toutes ses dérivées uniformément bornées sur $] - r, r[, i.e. si$ 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall n \in \mathbb {N} \quad \forall x \in ] - r, r [ \quad | f ^ {(n)} (x) | \leqslant M
$$

alors f est développable en série entière dans un voisinage de l'origine et cette série entière est égale à la série de Mac-Laurin. 

Démonstration Sous. l'hypothèse 

$$
\exists M \in \mathbb {R} ^ {+} \quad \forall n \in \mathbb {N} \quad \forall x \in ] - r, r [ \quad | f ^ {(n)} (x) | \leqslant M
$$

on a, pour tout $x \in] - r, r[,$ 

$$
| R _ {n} (x) | = \frac {| f ^ {(n + 1)} (\theta x) |}{(n + 1) !} | x | ^ {n + 1} \leqslant \frac {M}{(n + 1) !} | r | ^ {n + 1}.
$$

En utilisant le théorème d'encadrement, on en déduit que $\lim_{n\to +\infty}R_n(x) = 0$ pour tout $x\in ] - r,r[$ . Or, on a vu qu'une condition nécessaire et suffisante pour qu'une fonction $f$ de classe $\mathcal{C}^{\infty}$ sur un intervalle $[-r,r[$ soit somme de sa série de Mac-Laurin sur $[-r,r[$ , et par conséquent développable en série entière dans un voisinage de l'origine, est que pour tout $x\in ] - r,r[$ la quantité $R_{n}(x)$ tende vers 0 quand $n$ tend vers $+\infty$ . 

## Exemples

1. La fonction sinus est de classe $C^{\infty}$ sur R et pour tout $n \in N$ , la dérivée n-ième de sinus en $x \in R$ est donnée par $^{(26)}\sin^{(n)}(x) = \sin(x + \frac{n\pi}{2})$ . On a donc 

$$
\forall n \in \mathbb {N} \quad \forall x \in \mathbb {R} \quad | \sin^ {(n)} (x) | \leqslant 1.
$$

D'après le théorème 5.9, la fonction sinus est développable en série entière dans un voisinage de l'origine et 

$$
\boxed {\forall x \in \mathbb {R} \quad \sin (x) = \sum_ {n = 0} ^ {+ \infty} \frac {\sin^ {(n)} (0)}{n !} x ^ {n} = \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k + 1) !} x ^ {2 k + 1}}
$$

2. La fonction cosinus est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ et pour tout $n\in\mathbb{N}$ la dérivée $n$ -ième de sinus en $x\in\mathbb{R}$ est donnée $\operatorname{par}^{(26)}\cos^{(n)}(x)=\cos(x+\frac{n\pi}{2})$ . On a donc 

$$
\forall n \in \mathbb {N} \quad \forall x \in \mathbb {R} \quad | \cos^ {(n)} (x) | \leqslant 1.
$$

D'après le théorème 5.9, la fonction cosinus est développable en série entière dans un voisinage de l'origine et 

$$
\boxed {\forall x \in \mathbb {R} \qquad \cos (x) = \sum_ {n = 0} ^ {+ \infty} \frac {\cos^ {(n)} (0)}{n !} x ^ {n} = \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k) !} x ^ {2 k}}
$$

## 5.3.3 Quelques utilisations des séries entières de la variable réelle

## Séries entières et calcul d'intégrale

Intéressons-nous au calcul de l'intégrale $\int_{0}^{1}\frac{t\ln(t)}{t-1}\mathrm{d}t$ dont la valeur ne peut être calculée à l'aide des méthodes vues dans le Cours de première année (27). 

Remarquons tout d'abord que cette intégrale généralisée converge puisque $\lim_{t\to 0^{+}}\frac{t\ln(t)}{t - 1} = 0$ et que $\lim_{t\to 1^{-}}\frac{t\ln(t)}{t - 1} = 1$ . Par ailleurs, pour tout $t\in ] - 1,1[$ on a $\frac{1}{1 - t} = \sum_{n = 0}^{+\infty}t^n$ et le rayon de convergence de la série entière $\sum_n x^n$ est 1. On déduit de la proposition 5.9 que pour tout $x\in ]0,1[$ , on a 

$$
\int_ {0} ^ {x} \frac {t \ln (t)}{t - 1} \mathrm{d} t = \int_ {0} ^ {x} \sum_ {n = 0} ^ {+ \infty} \ln (t) t ^ {n + 1} \mathrm{d} t = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {x} \ln (t) t ^ {n + 1} \mathrm{d} t.
$$

En intégrant par parties, on obtient : 

$$
\int_ {0} ^ {x} \ln (t) t ^ {n + 1} \mathrm{d} t = \frac {1}{n + 2} x ^ {n + 2} \left(\ln (x) - \frac {1}{n + 2}\right).
$$

On a donc, 

$$
\begin{array}{r c l} \int_ {0} ^ {x} \frac {t \ln (t)}{t - 1} \mathrm{d} t & = & \ln (x) \sum_ {n = 0} ^ {+ \infty} \frac {1}{n + 2} x ^ {n + 2} - \sum_ {n = 0} ^ {+ \infty} \frac {1}{(n + 2) ^ {2}} x ^ {n + 2} \\ & = & \ln (x) \sum_ {n = 2} ^ {+ \infty} \frac {1}{n} x ^ {n} - \sum_ {n = 2} ^ {+ \infty} \frac {1}{n ^ {2}} x ^ {n} \\ & = & - \ln (x) (x + \ln (1 - x)) + 1 - \sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} x ^ {n}. \end{array}
$$

Notons que la série de fonctions $\sum_{n\geqslant 1}\frac{1}{n^2} x^n$ converge normalement sur $]0,1[$ car $\sup_{x\in ]0,1[}\left|\frac{1}{n^2} x^n\right| = \frac{1}{n^2}$ et la série de Riemann $\sum_{n\geqslant 1}\frac{1}{n^2}$ converge. Cette série de fonctions converge donc uniformément sur $]0,1[$ et il résulte du corollaire 3.2 p. 135 que 

$$
\lim _ {x \to 1 ^ {-}} \sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} x ^ {n} = \sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} = \frac {\pi^ {2}}{6}.
$$

Comme par ailleurs $\lim_{x\to1^{-}}\ln(x)(x+\ln(1-x))=0$ , on en déduit que 

$$
\int_ {0} ^ {1} \frac {t \ln (t)}{t - 1} \mathrm{d} t = \lim _ {x \rightarrow 1 ^ {-}} \int_ {0} ^ {x} \frac {t \ln (t)}{t - 1} \mathrm{d} t = 1 - \frac {\pi^ {2}}{6}.
$$

## Séries entières et dénombrement

Le BDE de l'école est confronté à la situation suivante : il dispose d'un budget de 100 euros pour organiser une fête et doit pour cela prévoir d'acheter x bouteilles d'une boisson X au coût unitaire de 2 euros et y gâteaux de la marque Y au coût unitaire de 3 euros. L'organisateur de la soirée charge les étudiants ASINSA de déterminer le nombre de possibilités de répartition existant entre les x bouteilles et les y gâteaux pour utiliser exactement le budget alloué (par exemple 50X + 0Y et 2X + 32Y sont deux possibilités d'utiliser exactement le budget de 100 euros). 

Il s'agit donc de déterminer tous les couples d'entiers naturels $(x,y)$ tels que $2x+3y=100$ . Nous allons voir qu'une utilisation astucieuse des séries entières va permettre de répondre à la question. 

Considérons les deux séries entières lacunaires $\sum_{n} x^{2n}$ et $\sum_{n} x^{3n}$ de rayon de convergence 1. Le produit de ces deux séries entières est une série entière $\sum_{n} c_{n} x^{n}$ de rayon de convergence $R \geqslant 1$ dont les coefficients sont donnés par la relation $c_{n} = \sum_{k=0}^{n} a_{k} b_{n-k}$ où $(a_{n})_{n}$ et $(b_{n})_{n}$ désignent respectivement les coefficients des séries entières lacunaires $\sum_{n} x^{2n}$ et $\sum_{n} x^{3n}$ . On a d'une part $a_{n} = 1$ si $n$ est un entier pair et $a_{n} = 0$ si $n$ est un entier impair et d'autre part $b_{n} = 1$ si $n$ est multiple de 3 et 0 sinon. On en déduit que $a_{k} b_{n-k} = 1$ si $k$ est multiple de 2 et $n - k$ est multiple de 3, autrement dit, $a_{k} b_{n-k} = 1$ s'il existe $(x, y) \in \mathbb{N}^{2}$ tel que $k = 2x$ et $n - k = 3y$ . Dans tous les autres cas, on a $a_{k} b_{n-k} = 0$ . Éliminant $k$ des deux équations $k = 2x$ et $n - k = 3y$ , on obtient la relation $2x + 3y = n$ . On en déduit que : 

$$
c_{n} = \sum_{k = 0}^{n}a_{k}  b_{n - k} = \sum_{\substack{(x,y)\in \mathbb{N}^{2}\\ 2x + 3y = n}}a_{2x}  b_{3y} = \sum_{\substack{(x,y)\in \mathbb{N}^{2}\\ 2x + 3y = n}}1 = \operatorname{Card}\bigl \{(x,y) \in \mathbb{N}^{2}  ;  2x + 3y = n\bigr \} .
$$

Le nombre de possibilités de répartition entre x bouteilles à 2 euros et y gâteaux à 3 euros pour utiliser exactement le budget de 100 euros est donc égal à $c_{100}$ . Il nous reste à déterminer la valeur de ce coefficient. 

La série entière $\sum_{n} c_{n} x^{n}$ étant le produit des deux séries entières $\sum_{n} x^{2n}$ et $\sum_{n} x^{3n}$ de sommes respectives $\phi: x \in] - 1, 1[\mapsto \frac{1}{1 - x^{2}}$ et $\psi: x \in] - 1, 1[\mapsto \frac{1}{1 - x^{3}}$ , on a pour tout $x \in] - 1, 1[$ 

$$
\sum_ {n = 0} ^ {+ \infty} c _ {n} x ^ {n} = \frac {1}{1 - x ^ {2}} \times \frac {1}{1 - x ^ {3}} = \frac {1}{(1 - x) ^ {2} (1 + x) (x ^ {2} + x + 1)}.
$$

La fraction rationnelle apparaissant dans le membre de droite admet pour décomposition en éléments simples dans $\mathbb{R}(X)$ : 

$$
\frac {1}{(1 - X ^ {2}) (1 - X ^ {3})} = \frac {1}{6 (X - 1) ^ {2}} - \frac {1}{4 (X - 1)} + \frac {1}{4 (X + 1)} + \frac {1}{3 (X ^ {2} + X + 1)}
$$

Or, pour tout $x \in ] - 1, 1[$ on a 

$$
\frac {1}{(x - 1) ^ {2}} = \sum_ {n = 0} ^ {+ \infty} (n + 1) x ^ {n}, \quad \frac {1}{x - 1} = - \sum_ {n = 0} ^ {+ \infty} x ^ {n}, \quad \frac {1}{x + 1} = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} x ^ {n},
$$

et, on a établi p. 259 que 

$$
{\frac {1}{x ^ {2} + x + 1}} = \sum_ {n = 0} ^ {+ \infty} {\frac {2}{\sqrt {3}}} \sin \left({\frac {2}{3}} (n + 1) \pi\right) x ^ {n}.
$$

On en déduit que, pour tout $x \in] - 1, 1[,$ 

$$
\frac {1}{(1 - x ^ {2}) (1 - x ^ {3})} = \sum_ {n = 0} ^ {+ \infty} \left(\frac {1}{6} (n + 1) + \frac {1}{4} + \frac {(- 1) ^ {n}}{4} + \frac {2}{3 \sqrt {3}} \sin (\frac {2}{3} (n + 1) \pi)\right) x ^ {n}
$$

et par conséquent que 

$$
c _ {n} = \frac {1}{6} (n + 1) + \frac {1}{4} + \frac {(- 1) ^ {n}}{4} + \frac {2}{3 \sqrt {3}} \sin (\frac {2}{3} (n + 1) \pi).
$$

On obtient finalement: $c_{100} = \frac{101}{6} + \frac{1}{2} + \frac{2}{3\sqrt{3}} \sin(\frac{2}{3}(101)\pi) = 17$ . 

Signalons que ce calcul pouvait être également effectué en ayant recours à MAPLE. 

$$
> \mathrm{P} := \text { convert } (\text { series } (1 / ((1 - x ^ {2}) * (1 - x ^ {3})), x, 1 0 1), \text { polynom }):
$$

> coeff(P,x,100); 

## 5.3.4 Développement en série entière des fonctions usuelles

Les développements en série entière des fonctions usuelles de la variable réelle sont indiqués dans le tableau suivant : 

<table><tr><td colspan="3">Développement en série entière</td><td>Validité</td></tr><tr><td><eq>\frac{1}{1-x}</eq></td><td>=</td><td><eq>\sum_{n=0}^{+\infty} x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td><eq>\frac{1}{(1-x)^2}</eq></td><td>=</td><td><eq>\sum_{n=0}^{+\infty} (n+1) x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td>∀α ∈ R (1+x)α</td><td>=</td><td><eq>1 + \sum_{n=1}^{+\infty} \frac{\alpha(\alpha-1) \ldots (\alpha-n+1)}{n!} x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td>∀α ∈ R (1-x)α</td><td>=</td><td><eq>1 + \sum_{n=1}^{+\infty} (-1)^n \frac{\alpha(\alpha-1) \ldots (\alpha-n+1)}{n!} x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td>ln(1+x)</td><td>=</td><td><eq>\sum_{n=1}^{+\infty} \frac{(-1)^{n+1}}{n} x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td>ln(1-x)</td><td>=</td><td><eq>-\sum_{n=1}^{+\infty} \frac{1}{n} x^n</eq></td><td>x ∈] - 1, 1[</td></tr><tr><td>ex</td><td>=</td><td><eq>\sum_{n=0}^{+\infty} \frac{1}{n!} x^n</eq></td><td>x ∈ R</td></tr><tr><td>ch(x)</td><td>=</td><td><eq>\sum_{n=0}^{+\infty} \frac{1}{(2n)!} x^{2n}</eq></td><td>x ∈ R</td></tr><tr><td>sh(x)</td><td>=</td><td><eq>\sum_{n=0}^{+\infty} \frac{1}{(2n+1)!} x^{2n+1}</eq></td><td>x ∈ R</td></tr><tr><td>cos(x)</td><td>=</td><td><eq>\sum_{n=0}^{+\infty} \frac{(-1)^n}{(2n)!} x^{2n}</eq></td><td>x ∈ R</td></tr><tr><td>sin(x)</td><td>=</td><td><eq>\sum_{n=0}^{+\infty} \frac{(-1)^n}{(2n+1)!} x^{2n+1}</eq></td><td>x ∈ R</td></tr></table>

<table><tr><td><eq>\arctan(x)</eq> = <eq>\sum_{n=0}^{+\infty} \frac{(-1)^n}{2n+1} x^{2n+1}</eq></td><td><eq>x \in] - 1, 1[</eq></td></tr><tr><td><eq>\operatorname{argth}(x)</eq> = <eq>\sum_{n=0}^{+\infty} \frac{1}{2n+1} x^{2n+1}</eq></td><td><eq>x \in] - 1, 1[</eq></td></tr></table>

Exercice 5.8 En utilisant le développement en série entière dans un voisinage de l'origine des fonctions $x \mapsto (1 + x)^{\alpha}$ et $x \mapsto (1 - x)^{\alpha}$ , déterminer ceux des fonctions arc-sinus, arc-cosinus, argument sinus hyperbolique et argument cosinus hyperbolique. 

## 5.4 Séries entières et équations différentielles

## 5.4.1 Résolution d'une équation différentielle à l'aide de séries entières

Nous avons vu dans le Cours de première année $^{(28)}$ des méthodes de résolution d'une équation différentielle linéaire du premier ordre et d'une équation différentielle linéaire du second ordre à coefficients constants. Il n'existe pas de méthode générale pour résoudre une équation différentielle linéaire à coefficients non constants d'ordre supérieur ou égal à 2. Dans certains cas, il est toutefois possible de rechercher des solutions d'une telle équation sous forme de séries entières et c'est cette problématique que nous allons considérer dans cette partie. 

Commençons par quelques compléments concernant les équations différentielles linéaires. Une équation différentielle linéaire d'ordre $p$ (où $p \in \mathbb{N}^*$ ) est une équation de la forme 

$$
a _ {0} (x) y ^ {(p)} (x) + a _ {1} (x) y ^ {(p - 1)} (x) + \dots + a _ {p - 1} (x) y ^ {\prime} (x) + a _ {p} (x) y (x) = b (x)\tag{6}
$$

où $b$ et $a_i, i \in \{0, \ldots, p\}$ désignent des applications définies sur un même intervalle $I$ de $\mathbb{R}$ tel que $a_0$ ne soit pas identiquement nul et $y$ est une fonction réelle de la variables réelle inconnue. 

Résoudre l'équation (6) sur un intervalle $I$ de $\mathbb{R}$ consiste à déterminer les applications $y$ de $I$ dans $\mathbb{R}$ de classe $\mathcal{C}^p$ sur $I$ et qui vérifient pour tout $x \in I$ la relation 

$$
a _ {0} (x) y ^ {(p)} (x) + a _ {1} (x) y ^ {(p - 1)} (x) + \dots + a _ {p - 1} (x) y ^ {\prime} (x) + a _ {p} (x) y (x) = b (x).
$$

Si $a_0$ ne s'annule pas sur $I$ alors, après division par $a_0$ , résoudre l'équation (6) sur $I$ revient à résoudre l'équation différentielle dite « normalisée » suivante : 

$$
y ^ {(p)} (x) + \alpha_ {1} (x) y ^ {(p - 1)} (x) + \ldots + \alpha_ {p - 1} (x) y ^ {\prime} (x) + \alpha_ {p} (x) y (x) = \beta (x)\tag{7}
$$

$\mathrm{ou}\beta = b / a_0$ et $\alpha_{i} = a_{i} / a_{0}$ pour tout $i\in \{1,\ldots ,p\}$ . 

Les conditions d'existence et d'unicité d'une solution à l'équation (7) sont données par le théorème suivant que nous admettrons. 

## THÉORÈME 5.10 (Théorème de Cauchy)

Soient $I$ un intervalle de $\mathbb{R}$ et pour $p\in\mathbb{N}^{*}$ fixé $b$ , $\alpha_{1},\ldots,\alpha_{p}$ des applications de $I$ dans $\mathbb{R}$ continues. Quels que soient $x_{0}\in I$ et $(\gamma_{0},\ldots,\gamma_{p-1})\in\mathbb{R}^{p}$ , l'équation différentielle 

$$
y ^ {(p)} (x) + \alpha_ {1} (x) y ^ {(p - 1)} (x) + \dots + \alpha_ {p - 1} (x) y ^ {\prime} (x) + \alpha_ {p} (x) y (x) = \beta (x)
$$

admet une unique solution y de I dans $\mathbb{R}$ vérifiant les conditions 

$$
y (x _ {0}) = \gamma_ {0}, y ^ {\prime} (x _ {0}) = \gamma_ {1}, \dots , y ^ {(p - 1)} (x _ {0}) = \gamma_ {p - 1}.
$$

La plupart des résultats concernant les équations différentielles d'ordre 1 et 2 s'étendent aux cas des équations différentielles linéaires d'ordre p quelconque. En particulier, on appelle équation homogène associée à l'équation différentielle (7) l'équation 

$$
y ^ {(p)} (x) + \alpha_ {1} (x) y ^ {(p - 1)} (x) + \ldots + \alpha_ {p - 1} (x) y ^ {\prime} (x) + \alpha_ {p} (x) y (x) = 0.\tag{8}
$$

Les solutions de l'équation homogène (8) forment un sous-espace vectoriel de dimension p de l'espace vectoriel des applications continues de I dans R. De plus, on obtient les solutions de l'équation différentielle (7) en sommant à l'expression générale des solutions de l'équation homogène (8) une solution particulière de l'équation (7). 

Dans le cas d'une équation différentielle linéaire d'ordre 1 homogène, nous avons vu dans le cours de première année qu'il existe une méthodologie générale pour la résoudre. Il n'en existe pas pour résoudre une équation différentielle linéaire d'ordre $p \geqslant 2$ si les fonctions $\alpha_1, \ldots, \alpha_p$ ne sont pas toutes constantes. Nous allons voir qu'il est toutefois possible dans certains cas de trouver une base de l'espace des solutions de l'équation homogène (8) formée par des fonctions qui sont sommes de séries entières. Cette approche est basée sur le résultat suivant que nous admettrons. 

PROPOSITION 5.11 Si les fonctions réelles de la variable réelle $\alpha_{1},\ldots,\alpha_{n}$ et $\beta$ sont développables en série entière dans un voisinage de l'origine, alors toutes les solutions de l'équation différentielle linéaire d'ordre $p$ 

$$
y ^ {(p)} (x) + \alpha_ {1} (x) y ^ {(p - 1)} (x) + \dots + \alpha_ {p - 1} (x) y ^ {\prime} (x) + \alpha_ {p} (x) y (x) = \beta (x)
$$

sont développables en série entière dans un voisinage de l'origine. 

Illustrons par un exemple l'utilisation de la proposition 5.11 ; considérons l'équation différentielle 

$$
y ^ {\prime \prime} (x) + x y (x) = 0
$$

connue sous le nom d'équation d'Airy $^{(29)}$ , qui apparaît dans la modélisation de nombreux phénomènes physiques comme les phénomènes de diffraction ou encore l'aérodynamique. La fonction $\alpha_{1}: x \mapsto x$ est développable en série entière sur R et la proposition 5.11 nous indique que les solutions de l'équation d'Airy sont toutes développables en série entière sur R. Une solution de l'équation d'Airy s'écrira sur R sous la forme $y(x) = \sum_{n=0}^{+\infty} a_{n} x^{n}$ où les coefficients $(a_{n})_{n \in \mathbb{N}}$ vérifieront des relations de récurrence que l'on va obtenir formellement en écrivant que cette série entière est solution de l'équation d'Airy. On a 

$$
\begin{array}{r c l} {y ^ {\prime} (x)} & {=} & { \sum_ {n = 1} ^ {+ \infty} n   a _ {n}   x ^ {n - 1}   =    \sum_ {n = 0} ^ {+ \infty} (n + 1)   a _ {n + 1}   x ^ {n}} \\ {y ^ {\prime \prime} (x)} & {=} & { \sum_ {n = 2} ^ {+ \infty} n (n - 1)   a _ {n}   x ^ {n - 2}   =    \sum_ {n = 0} ^ {+ \infty} (n + 2) (n + 1)   a _ {n + 2}   x ^ {n}} \end{array}
$$

et 

$$
\begin{array}{r c l} y ^ {\prime \prime} (x) + x y (x) & = & \sum_ {n = 0} ^ {+ \infty} (n + 2) (n + 1) a _ {n + 2}   x ^ {n} + \sum_ {n = 0} ^ {+ \infty} a _ {n}   x ^ {n + 1} \\ & = & 2 a _ {2} + \sum_ {n = 1} ^ {+ \infty} (n + 2) (n + 1) a _ {n + 2}   x ^ {n} + \sum_ {n = 1} ^ {+ \infty} a _ {n - 1}   x ^ {n} \\ & = & 2 a _ {2} + \sum_ {n = 1} ^ {+ \infty} \left((n + 2) (n + 1) a _ {n + 2} + a _ {n - 1}\right)   x ^ {n}. \end{array}
$$

On en déduit que pour que $y$ soit solution de l'équation d'Airy, il faut que pour tout $x \in \mathbb{R}$ 

$$
2 a _ {2} + \sum_ {n = 1} ^ {+ \infty} ((n + 2) (n + 1) a _ {n + 2} + a _ {n - 1}) x ^ {n} = 0.
$$

Cette relation indique que la série entière $\sum_{n} c_{n} x^{n}$ où $c_{0} = 2a_{2}$ et $c_{n} = (n + 2)(n + 1)a_{n + 2} + a_{n - 1}$ pour tout $n \in \mathbb{N}^{*}$ est égale à la série nulle. Or, deux séries entières sont égales si et seulement si elles ont mêmes coefficients : pour tout $n \in \mathbb{N}$ on a donc $c_{n} = 0$ . Les coefficients $(a_{n})_{n \in \mathbb{N}}$ vérifient par conséquent les relations : $2a_{2} = 0$ et $(n + 2)(n + 1)a_{n + 2} + a_{n - 1} = 0$ pour tout $n \in \mathbb{N}^{*}$ . On en déduit que 

$$
a _ {2} = 0 \quad \text { et } \quad a _ {n + 2} = - \frac {1}{(n + 2) (n + 1)}   a _ {n - 1} \quad \forall n \in \mathbb {N} ^ {*}.
$$

On peut remarquer qu'aucune condition ne s'applique à $a_{0}$ et $a_{1}$ , ce qui signifie que quelles que soient les valeurs prises pour $a_{0}$ et $a_{1}$ , on obtient une solution de l'équation d'Airy développable en série entière. Cela n'est guère surprenant car l'ensemble des solutions d'une équation différentielle linéaire du second ordre homogène est un $\mathbb{R}$ -espace vectoriel de dimension 2. Par ailleurs, on peut remarquer que $a_{0} = y(0)$ et $a_{1} = y'(0)$ , autrement dit que les valeurs de $a_{0}$ et $a_{1}$ sont déterminées par les conditions initiales ce qui est conforme au théorème 5.10. 

On déduit de ce qui précède que les réels $a_{n}$ s'obtiennent de la manière suivante : $a_{0}$ et $a_{1}$ sont quelconques, $a_{2}=0$ et pour tout entier $n\geqslant3$ 

$$
a _ {n} = - \frac {1}{n (n - 1)} a _ {n - 3}.
$$

Comme $a_2 = 0$ , on obtient $a_n = 0$ pour tout $n = 3k + 2$ avec $k \in \mathbb{N}$ . Si $n = 3k$ avec $k \in \mathbb{N}^*$ , on a 

$$
a _ {3 k} = - \frac {1}{3 k (3 k - 1)} a _ {3 (k - 1)}
$$

et on vérifie par récurrence que pour tout $k \in N^{*}$ , 

$$
a _ {3 k} = (- 1) ^ {k} \prod_ {i = 1} ^ {k} \frac {1}{3 i (3 i - 1)} a _ {0} = \frac {(- 1) ^ {k} a _ {0}}{(3 k) !} \prod_ {i = 1} ^ {k} (3 i - 2).
$$

Si $n = 3k + 1$ avec $k \in \mathbb{N}^*$ , on a 

$$
a _ {3 k + 1} = - \frac {1}{(3 k + 1) 3 k} a _ {3 k - 2} = - \frac {1}{3 k (3 k + 1)} a _ {3 (k - 1) + 1}
$$

et on vérifie par récurrence que pour tout $k \in N^{*}$ , 

$$
a _ {3 k + 1} = (- 1) ^ {k} \prod_ {i = 1} ^ {k} \frac {1}{3 i (3 i + 1)} a _ {1} = \frac {(- 1) ^ {k} a _ {1}}{(3 k + 1) !} \prod_ {i = 1} ^ {k} (3 i - 1).
$$

Les solutions de l'équation d'Airy sont donc de la forme : 

$$
\begin{array}{r c l} \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {n} & = & \sum_ {k = 0} ^ {+ \infty} a _ {3 k} x ^ {3 k} + \sum_ {k = 0} ^ {+ \infty} a _ {3 k + 1} x ^ {3 k + 1} \\ & = & a _ {0} \left(1 + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\prod_ {i = 1} ^ {k} (3 i - 2)}{(3 k) !} x ^ {3 k}\right) \\ & & + a _ {1} \left(x + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\prod_ {i = 1} ^ {k} (3 i - 1)}{(3 k + 1) !} x ^ {3 k + 1}\right). \end{array}
$$

Une base du $\mathbb{R}$ -espace vectoriel des solutions de l'équation d'Airy est $(f_0, f_1)$ où $f_0$ et $f_1$ sont les deux applications de $\mathbb{R}$ dans $\mathbb{R}$ , sommes sur $\mathbb{R}$ des séries entières lacunaires 

$$
1 + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\prod_ {i = 1} ^ {k} (3 i - 2)}{(3 k) !} x ^ {3 k} \quad \text { et } \quad x + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\prod_ {i = 1} ^ {k} (3 i - 1)}{(3 k + 1) !} x ^ {3 k + 1}.
$$

FROBENIUS, Ferdinand Georg (1849, Charlottenbourg - 1917, Berlin). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/a44d9b18c634bffc6d480550e4db84593774ec40c6446dfad658dc27388597f7.jpg)


Frobenius fut l'élève de Weierstrass à l'Université de Berlin avant d'obtenir un poste de Professeur à l'École polytechnique fédérale de Zurich. Il est l'un des premiers à s'intéresser à la théorie des groupes. Il travaille aussi en algèbre linéaire et donne en 1878 la première démonstration générale du théorème de Cayley-Hamilton. En analyse, il étudie les fonctions elliptiques et les équations aux dérivées partielles, et s'intéresse à la théorie des nombres, en particulier à la fonction $^{(31)}$ Zeta de Riemann. 

Plus généralement, on appelle équation d'Airy une équation différentielle de la forme 

$$
y ^ {\prime \prime} (x) + \gamma x y (x) = 0
$$

où $\gamma$ désigne un réel strictement positif fixé. Il est aisé de vérifier en reprenant ce qui vient d'être fait qu'une base du $\mathbb{R}$ -espace vectoriel des solutions de cette nouvelle équation d'Airy est $(f_0, f_1)$ où $f_0$ et $f_1$ sont les deux applications de $\mathbb{R}$ dans $\mathbb{R}$ , sommes sur $\mathbb{R}$ des séries entières lacunaires $^{(30)}$ 

$$
1 + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\gamma^ {k} \prod_ {i = 1} ^ {k} (3 i - 2)}{(3 k) !} x ^ {3 k} \quad \text { et } \quad x + \sum_ {k = 1} ^ {+ \infty} (- 1) ^ {k} \frac {\gamma^ {k} \prod_ {i = 1} ^ {k} (3 i - 1)}{(3 k + 1) !} x ^ {3 k + 1}.
$$

On remarquera que la méthode présentée ici fournit les solutions d'une équation différentielle comme somme de séries entières et qu'il est en général malaisé (voire impossible) d'en déduire l'expression des solutions à l'aide des fonctions usuelles. 

Par ailleurs, signalons que si les fonctions $\alpha_{1},\ldots,\alpha_{n}$ et $\beta$ sont développables en série entière sur un voisinage $V$ de $x_{0}\in\mathbb{R}^{*}$ alors le changement de variable $t=x-x_{0}$ permet d'établir que les solutions de l'équation différentielle considérée sont développables en série entière sur $V$ et on peut procéder comme dans l'exemple de l'équation d'Airy présenté. 

## 5.4.2 La méthode de Frobenius

Considérons à présent une équation différentielle linéaire d'ordre $p$ ( $p \in \mathbb{N}^{*}$ ) de la forme 

$$
\alpha_ {0} (x) y ^ {(p)} (x) + \alpha_ {1} (x) y ^ {(p - 1)} (x) + \dots + \alpha_ {p - 1} (x) y ^ {\prime} (x) + \alpha_ {p} (x) y (x) = \beta (x)\tag{9}
$$

où les fonctions réelles de la variable réelle $\alpha_{0},\alpha_{1},\ldots,\alpha_{n}$ et $\beta$ sont supposées développables en série entière sur un voisinage ]- $R,R[\ (R\in\mathbb{R}_{+}^{*}\cup\{+\infty\})$ de l'origine. Cette équation n'est pas écrite sous forme normalisée et deux situations peuvent se produire selon l'expression de $\alpha_{0}$ . 

1. Si $\alpha_0(0) \neq 0$ alors il existe $R_0 \in \mathbb{R}_+^* \cup \{+\infty\}$ tel que les fonctions $\frac{\alpha_1}{\alpha_0}, \ldots, \frac{\alpha_n}{\alpha_0}$ et $\frac{\beta}{\alpha_0}$ soient développables en série entière sur l'intervalle ] - $R_0, R_0[$ . On peut appliquer la méthode précédente à l'équation normalisée issue de (9). On dit que 0 est un point régulier pour l'équation différentielle. 

2. Si $\alpha_0(0) = 0$ alors la méthode précédente ne s'applique plus et il n'est pas certain que l'équation différentielle (9) admette des solutions développables en série entière (elle peut toutefois en admettre). On dit que 0 est un point singulier pour l'équation différentielle. 

## Exemples

1. Le point 0 est un point singulier de l'équation différentielle du second ordre $x^{2}y''(x) + xy'(x) + (x^{2} - 1)y(x) = 0$ . Recherchons une solution de cette équation qui soit développable en série entière dans un voisinage de l'origine. Formellement, les coefficients $(a_{n})_{n\in \mathbb{N}}$ de la série entière $\sum_{n}a_{n}x^{n}$ solution vérifient les relations suivantes obtenues par la méthode exposée précédemment : 

$$
a _ {0} = 0, \quad 2 a _ {1} = 0 \quad \text {   et   pour   } n \geqslant 2 \quad a _ {n + 2} + (n + 1) (n - 1) a _ {n} = 0.
$$

On en déduit que $a_{n}=0$ pour tout $n\in\mathbb{N}$ et la fonction nulle est la seule solution de l'équation développable en série entière dans un voisinage de l'origine. 

2. Le point 0 est un point singulier de l'équation différentielle du second ordre $xy''(x) + (x + 1)y'(x) + y(x) = 0$ mais cette équation admet des solutions développables en série entière dans un voisinage de l'origine. On vérifiera, en utilisant la méthode présentée dans la section 5.4.1, que la somme de la série entière $\sum_{n} a_{0} \frac{(-1)^{n}}{n!} x^{n}$ (où $a_{0}$ désigne une constante réelle) est solution de l'équation différentielle. Dans ce cas particulier, on peut expliciter la somme de la série entière solution ; il s'agit de la fonction $x \mapsto a_{0} e^{-x}$ . 

Plus généralement, si les fonctions réelles de la variable réelle $\alpha_{0},\alpha_{1},\ldots,\alpha_{n}$ et $\beta$ sont supposées développables en série entière sur un voisinage $V$ de $x_{0}$ , le changement de variable $t=x-x_{0}$ permet de se ramener à la situation d'un point régulier ou singulier situé en 0. 

Dans le cas où 0 est un point singulier, la recherche de solutions à l'équation différentielle (9) dans un voisinage de 0 peut s'effectuer en ayant recours à la méthode de Frobenius que nous allons exposer dans le cas d'une équation différentielle d'ordre 2. 

Considérons une équation différentielle linéaire du second ordre de la forme 

$$
\alpha_ {0} (x) y ^ {\prime \prime} (x) + \alpha_ {1} (x) y ^ {\prime} (x) + \alpha_ {2} (x) y (x) = 0\tag{10}
$$

dont 0 est un point singulier. La méthode de Frobenius consiste à rechercher des solutions de l'équation différentielle (10) qui sont de la forme $y(x) = x^{r} \sum_{n=0}^{+\infty} a_{n} x^{n}$ où $r$ est un paramètre réel et $^{(32)}$ $a_{0} \neq 0$ . On montre $^{(33)}$ que sous l'hypothèse que les deux fonctions $\aleph_{1}: x \mapsto x \alpha_{1}(x)/\alpha_{0}(x)$ et $\aleph_{2}: x \mapsto x^{2} \alpha_{2}(x)/\alpha_{0}(x)$ sont développables en série entière dans un voisinage de l'origine $^{(34)}$ , il existe au moins un réel $r$ et une fonction $f$ développable en série entière dans un voisinage de l'origine vérifiant $f(0) \neq 0$ tel que l'application $x \in V \cap \mathbb{R}_{+}^{*} \mapsto x^{r} f(x)$ soit solution de l'équation différentielle (10) sur $V \cap \mathbb{R}_{+}^{*}$ . 

Présentons l'utilisation de la méthode de Frobenius en considérant l'équation de Bessel d'ordre $\nu$ 

$$
x ^ {2} y ^ {\prime \prime} (x) + x y (x) + (x ^ {2} - \nu^ {2}) y (x) = 0\tag{11}
$$

où $\nu$ désigne un réel positif fixé. La fonction $\aleph_1$ est la fonction constante égale à 1 et $\aleph_2: x \mapsto x^2 - \nu^2$ ; ces deux fonctions sont développables en série entière dans un voisinage de l'origine. Recherchons une solution de l'équation de Bessel qui soit de la forme 

$$
y (x) = x ^ {r} \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {n} = \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {n + r}\tag{12}
$$

où r désigne un réel fixé à déterminer. Formellement, on a 

$$
y ^ {\prime} (x) = \sum_ {n = 0} ^ {+ \infty} a _ {n} (n + r) x ^ {n + r - 1} \quad \text { et } \quad y ^ {\prime \prime} (x) = \sum_ {n = 0} ^ {+ \infty} a _ {n} (n + r) (n + r - 1) x ^ {n + r - 2}
$$

et en substituant ces relations dans le membre de gauche de l'équation (11), on obtient : 

$$
\begin{array}{l} x ^ {2} y ^ {\prime \prime} (x) + x y (x) + (x ^ {2} - \nu^ {2}) y (x) \\ = \sum_ {n = 0} ^ {+ \infty} a _ {n} ((n + r) ^ {2} - \nu^ {2}) x ^ {r + n} + \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {r + n + 2} \\ = x ^ {r} \Big (a _ {0} (r ^ {2} - \nu^ {2}) + a _ {1} ((r + 1) ^ {2} - \nu^ {2}) x + \sum_ {n = 2} ^ {+ \infty} \big (a _ {n} ((n + r) ^ {2} - \nu^ {2}) + a _ {n - 2} \big) x ^ {n} \Big). \end{array}
$$

Pour que l'équation (11) soit satisfaite pour tout $x \in \mathbb{R}$ , il faut donc que 

$$
\left\{ \begin{array}{l l} a _ {0} (r ^ {2} - \nu^ {2}) & = 0 \\ a _ {1} ((r + 1) ^ {2} - \nu^ {2}) & = 0 \\ a _ {n} ((n + r) ^ {2} - \nu^ {2}) + a _ {n - 2} & = 0 \quad \text {pour tout entier n\geqslant 2}. \end{array} \right.\tag{13}
$$

Comme $a_{0} \neq 0$ , la première équation impose que le paramètre $r$ doit être fixé tel que $r^{2} = \nu^{2}$ . Autrement dit, il existe une solution de la forme (12) à l'équation de Bessel (11) pour $r = \nu$ et pour $r = -\nu$ et uniquement dans ces deux cas. La troisième équation quant à elle indique que pour tout entier $n \geqslant 2$ on a 

$$
a _ {n} = - \frac {1}{n (n + 2 r)} a _ {n - 2}.\tag{14}
$$

Distinguons les deux situations correspondant à $r=\nu$ et $r=-\nu$ . 

Cas où $r = \nu$ 

La seconde équation du système (13) devient $a_{1}(1+2\nu)=0$ et comme $\nu\geqslant0$ on a nécessairement $a_{1}=0$ . La relation (14) indique alors que pour tout entier $n$ impair $a_{n}=0$ . Si $n$ est un entier pair tel que $n=2k$ avec $k\in\mathbb{N}$ , la relation (14) fournit par récurrence l'expression 

$$
a _ {2 k} = \frac {(- 1) ^ {k} a _ {0}}{2 ^ {2 k} k ! (1 + \nu) (2 + \nu) \cdots (k + \nu)} \quad \forall k \in \mathbb {N} ^ {*}.
$$

Cas où $r = -\nu$ 

La seconde équation du système (13) devient $a_1(1 - 2\nu) = 0$ . Si $\nu \neq \frac{1}{2}$ on a nécessairement $a_1 = 0$ . La relation (14) indique que si $n$ est un entier impair alors $a_n = 0$ et que si $n$ est un entier pair de la forme $n = 2k$ avec $k \in \mathbb{N}$ alors 

$$
a _ {n} = a _ {2 k} = \frac {\left(- 1\right) ^ {k} a _ {0}}{2 ^ {2 k} k ! (1 - \nu) (2 - \nu) \cdots (k - \nu)}.
$$

Si $\nu = \frac{1}{2}$ , $a_{1}$ n'est pas nécessairement nul mais on vérifie que la prise en compte de cette possibilité fournit des solutions déjà exprimées. 

On peut conclure que les solutions de l'équation de Bessel d'ordre $\nu$ de la forme (12) sont les fonctions 

$$
J _ {\nu}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto a _ {0} x ^ {\nu} S _ {\nu} (x) \quad \text { et } \quad J _ {- \nu}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto a _ {0} x ^ {- \nu} S _ {- \nu} (x)
$$

où $S_{\nu}$ et $S_{-\nu}$ sont les sommes des séries entières de rayon de convergence $+\infty$ définies par 

$$
\begin{array}{r c l} S _ {\nu}: x \in \mathbb {R} & \longmapsto & 1 + \sum_ {k = 1} ^ {+ \infty} \frac {(- 1) ^ {k}}{2 ^ {2 k}   k !   (1 + \nu) (2 + \nu) \cdots (k + \nu)}   x ^ {2 k} \\ S _ {- \nu}: x \in \mathbb {R} & \longmapsto & 1 + \sum_ {k = 1} ^ {+ \infty} \frac {(- 1) ^ {k}}{2 ^ {2 k}   k !   (1 - \nu) (2 - \nu) \cdots (k - \nu)}   x ^ {2 k}. \end{array}
$$

On appelle fonctions de Bessel de première espèce les deux fonctions $J_{\nu}$ et $J_{-\nu}$ correspondant au choix 

$$
a _ {0} = \frac {1}{2 ^ {n}   \Gamma (1 + \nu)} \quad \mathrm{ou} ^ {(3 5)} \quad \Gamma (1 + \nu) = \int_ {0} ^ {+ \infty} t ^ {\nu}   \mathrm{e} ^ {- t}   \mathrm{d} t.
$$

On peut montrer que si $\nu\in\mathbb{R}^{+}\setminus\mathbb{N}$ alors les deux fonctions $J_{\nu}$ et $J_{-\nu}$ sont linéairement indépendantes et par conséquent que $\{J_{\nu},J_{-\nu}\}$ est une base de l'espace vectoriel (de dimension deux) des solutions de l'équation de Bessel d'ordre $\nu$ . Autrement dit, si $\nu$ n'est pas un entier naturel, les solutions de l'équation de Bessel d'ordre $\nu$ sont toutes les fonctions de la forme : 

$$
x \in \mathbb {R} _ {+} ^ {*} \longmapsto C _ {1} J _ {\nu} (x) + C _ {2} J _ {- \nu} (x),
$$

où $C_1$ et $C_2$ désignent deux réels quelconques. Par contre, si $\nu$ est un entier naturel, $\{J_{\nu}, J_{-\nu}\}$ ne forme plus une base de l'espace vectoriel des solutions car on montre que dans ce cas $J_{-\nu}(x) = (-1)^{\nu} J_{\nu}(x)$ pour tout $x \in \mathbb{R}_{+}^{*}$ . 

Dans le cas où $\nu = \frac{1}{2}$ , il est possible d'exprimer $J_{\frac{1}{2}}$ à l'aide des fonctions usuelles. Pour tout $x \in \mathbb{R}_{+}^{*}$ , on a 

$$
J _ {\frac {1}{2}} (x) = a _ {0} \sqrt {x} \left(1 + \sum_ {k = 1} ^ {+ \infty} \frac {(- 1) ^ {k}}{2 ^ {2 k} k ! (1 + \frac {1}{2}) (2 + \frac {1}{2}) \cdots (k + \frac {1}{2})} x ^ {2 k}\right)
$$

et 

$$
2 ^ {2 k} k! (1 + \frac {1}{2}) (2 + \frac {1}{2}) \dots (k + \frac {1}{2}) = 2 ^ {k} k! (3 \times 5 \times \dots \times (2 k + 1)) = (2 k + 1)!.
$$

On en déduit que 

$$
J _ {\frac {1}{2}} (x) = \frac {a _ {0}}{\sqrt {x}} \left(x + \sum_ {k = 1} ^ {+ \infty} \frac {(- 1) ^ {k}}{(2 k + 1) !} x ^ {2 k + 1}\right) = \frac {a _ {0}}{\sqrt {x}} \sin (x).
$$

L'exercice 5.10 est consacré à une étude détaillée de l'équation de Bessel d'indice 0. 

## 5.4.3 Équations différentielles et développement en série entière

Nous avons vu dans la partie précédente comment résoudre certaines équations différentielles en essayant d'obtenir une représentation des solutions sous forme de série entière. 

Cette méthode peut également être utilisée pour obtenir le développement en série entière d'une fonction f donnée. Pour cela, on procède de la manière suivante. On considère une équation différentielle dont f est l'unique solution pour des conditions initiales données. On recherche les solutions de l'équation différentielle développables en série entière. Si une de ces séries entières vérifie les conditions initiales, alors par unicité de la solution elle correspond au développement en série entière de f. 

Utilisons cette approche pour obtenir le développement en série entière de l'application $f: x \in] - 1, +\infty[\mapsto (1 + x)^{\alpha}$ où $\alpha \in R$ . Cette application est l'unique solution de l'équation différentielle linéaire du premier ordre $^{(36)}$ 

$$
(1 + x) y ^ {\prime} (x) - \alpha y (x) = 0 \quad \forall x \in ] - 1, + \infty [\tag{15}
$$

satisfaisant à la condition initiale $y(0) = 1$ . On en déduit que $f$ sera développable en série entière si et seulement si il existe une série entière $\sum_{n} a_{n} x^{n}$ de rayon de convergence $R$ dont la somme est solution l'équation différentielle (15) sur $] - R, R[$ et qui satisfait la condition initiale. 

On établit par la méthode exposée dans la section 5.4.1 que les coefficients $(a_{n})_{n}$ de la série entière doivent satisfaire les équations 

$$
(n + 1) a _ {n + 1} + (n - \alpha) a _ {n} = 0 \quad \forall n \in \mathbb {N} ^ {*}
$$

et $a_{0}=1$ . On obtient par récurrence l'expression suivante pour les coefficients: 

$$
a _ {n} = \frac {\alpha \times (\alpha - 1) \times \cdots \times (\alpha - n + 1)}{n !} \quad \forall n \in \mathbb {N} ^ {*}.
$$

La règle de D'Alembert indique que le rayon de convergence de la série entière $\sum_{n}a_{n}x^{n}$ vaut 1. On en conclut que : 

$$
\boxed {\forall x \in ] - 1, 1 [ \quad (1 + x) ^ {\alpha} = 1 + \sum_ {n = 1} ^ {+ \infty} \frac {\alpha \times (\alpha - 1) \times \cdots \times (\alpha - n + 1)}{n !} x ^ {n}.}
$$

## Exercice 5.9

1 - Montrer que l'application $f: x \in] - 1, 1[\mapsto \arcsin(x)^{2}$ est solution de l'équation différentielle $(\mathcal{E}): (1 - x^{2})y''(x) - xy'(x) = 2$ . 

2 - Rechercher les solutions de (E) développables en série entière dans un voisinage de l'origine et en déduire le développement en série entière de f. 

## 5.5 Exercices de synthèse

## Exercice 5.10 Fonction de BESSEL d'indice 0

Considérons l'équation différentielle de BESSEL d'indice 0 : 

$$
(\mathcal {E}) \quad x ^ {2} y ^ {\prime \prime} (x) + x y ^ {\prime} (x) + x ^ {2} y (x) = 0 \quad \forall x \in \mathbb {R} _ {+} ^ {*}.
$$

1 - Montrer que $(\mathcal{E})$ admet pour solutions développables en série entière dans un voisinage de l'origine, les fonctions $\lambda J_{0}$ où $\lambda \in \mathbb{R}$ et 

$$
J _ {0}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n}
$$

est la fonction de BESSEL d'indice 0. 

2 - a) Pour $n \in \mathbb{N}^*$ , on note $\alpha_n = \sum_{k=1}^{n} \frac{1}{k}$ ; montrer que $\alpha_n \sim \ln(n) + \infty$ . 

b) Montrer que la série entière $\sum_{n\geqslant 1}\frac{(-1)^n\alpha_n}{(n!)^2}\left(\frac{x}{2}\right)^{2n}$ converge sur $\mathbb{R}$ . On note $S$ sa somme. 

c) Montrer que: $x^{2}S''(x) + xS'(x) + x^{2}S(x) = 2xJ_{0}'(x)$ pour tout $x \in \mathbb{R}$ . 

d) Montrer que l'application $T_0: x \in \mathbb{R}_+^* \mapsto \ln(x)J_0(x) - S(x)$ est une solution de $(\mathcal{E})$ . 

e) Montrer que $J_0$ et $T_0$ sont deux solutions de $(\mathcal{E})$ linéairement-indépendantes de $J_0$ . (On pourra considérer les limites en 0 de $J_0$ et $T_0$ .) 

Une base de l'espace vectoriel de dimension 2 constitué des solutions de l'équation différentielle de Bessel d'indice 0 est donc $\{J_{0}, T_{0}\}$ . Il est de coutume de considérer la fonction fonction de Neumann d'indice 0 définie sur $\mathbb{R}_{+}^{*}$ par : 

$$
\begin{array}{r c l} N _ {0} (x) & = & \frac {2}{\pi} T _ {0} (x) + \frac {2}{\pi} (\gamma - \ln (2)) J _ {0} (x) \\ & = & \frac {2}{\pi} \left(\ln (x / 2) + \gamma\right) J _ {0} (x) - \frac {2}{\pi} \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} \alpha_ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n}, \end{array}
$$

où $\gamma$ désigne la constante d'Euler, comme second élément de base à la place de $T_0$ . Les solutions de l'équation différentielle de Bessel d'indice 0 sont alors toutes les applications de la forme $x \in \mathbb{R}_+^* \mapsto \lambda J_0(x) + \mu N_0(x)$ où $\lambda$ et $\mu$ désignent deux réels. 

3 - a) Pour $p \in \mathbb{N}$ , on note $I_p = \int_0^\pi \sin^{2p}(\theta) \, \mathrm{d}\theta$ . En utilisant une intégration par parties, montrer que $I_p = (2p - 1)I_{p-1} - (2p - 1)I_p$ pour tout $p \in \mathbb{N}^*$ . En déduire que $I_p = \frac{(2p)! \pi}{2^{2p}(p!)^2}$ . 

b) Montrer que la série de fonctions $\sum_{n} f_{n}$ de terme général $f_{n}: \theta \in \mathbb{R} \mapsto (-1)^{n} \frac{x_{0}^{2n}}{(2n)!} \sin^{2n}(\theta)$ où $x_{0} \in \mathbb{R}_{+}^{*}$ est fixé, converge uniformément sur $\mathbb{R}$ et que sa somme est $\phi: \theta \in \mathbb{R} \mapsto \cos(x_{0} \sin(\theta))$ . 

c) En déduire que pour tout $x \in \mathbb{R}_+^*$ on a $J_0(x) = \frac{1}{\pi} \int_0^\pi \cos(x \sin(\theta)) \, \mathrm{d}\theta$ . 

## Exercice 5.11 Formule d'EULER-ABEL

L'objet de cet exercice est d'établir la formule d'Euler-Abel et d'étudier deux de ses usages possibles : l'un pour accélérer la convergence d'une série vers sa somme $^{(37)}$ et l'autre pour calculer la somme des séries entières de la forme $\sum_{n} P(n) z^{n}$ où P désigne un polynôme de C[X]. 

1 - a) Calculer le rayon de convergence de la série entière $\sum_{n\geqslant 1}n^{\pi}z^{n}$ . 

b) On souhaite approcher $S(z) = \sum_{n=1}^{+\infty} n^{\pi} z^n$ pour $z = -0.99$ par $S_N(-0.99) = \sum_{n=1}^{N} n^{\pi} (-0.99)^n$ . Montrer que la série $\sum_{n \geqslant 1} n^{\pi} (-0.99)^n$ satisfait au critère d'Abel pour les séries alternées puis donner un majorant de $|S(-0.99) - S_N(-0.99)|$ en fonction de la valeur de $N$ . 

c) En utilisant MAPLE, déterminer à partir de quelle valeur de N le réel $S_{N}(-0.99)$ constitue une valeur approchée de S (-0.99) avec une erreur inférieure à $10^{-6}$ . Comment obtenir avec MAPLE cette valeur approchée de S (-0.99)? Renouveler le calcul avec z = -0.999 et commenter les valeurs obtenues. 

2 - Soit $\sum_{n} a_{n} z^{n}$ une série entière complexe de rayon de convergence $R = 1$ . On désigne par $f$ la somme de cette série entière et par $g$ l'application définie pour $z \in D(0,1) \setminus \{0\}$ par $g(z) = \frac{1}{z}(f(z) - a_{0})$ . 

a) Montrer que g est prolongable en une application continue sur $D(0,1)$ (que l'on désignera encore par g dans le reste de l'exercice). 

b) Montrer que pour tout $z \in D(0,1)$ , on a 

$$
(1 - z) g (z) = a _ {0} + \sum_ {n = 0} ^ {+ \infty} \dot {\Delta} ^ {[ 1 ]} a _ {n} z ^ {n} \quad \text { o   u } \quad \Delta^ {[ 1 ]} a _ {n} = a _ {n + 1} - a _ {n}.
$$

c) En déduire que pour tout $z \in D(0,1)$ , on a : 

$$
f (z) = \frac {a _ {0}}{1 - z} + \frac {z}{1 - z} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n}.
$$

d) En utilisant un raisonnement par récurrence, établir la formule d'Euler-Abel à l'ordre $p$ , où $p \in \mathbb{N}^*$ : 

$$
f (z) = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p}}{(1 - z) ^ {p}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n} \quad \forall z \in D (0, 1)
$$

où pour tout $n \in N$ on a défini : $\Delta^{[0]}a_{n} = a_{n}$ , $\Delta^{[1]}a_{n} = a_{n+1} - a_{n}$ et $\Delta^{[k]}a_{n} = \Delta^{[k-1]}a_{n+1} - \Delta^{[k-1]}a_{n}$ pour tout entier $k \geqslant 2$ . 

3 - On suppose que $a_n = n^\alpha$ où $\alpha \in \mathbb{R} \setminus \mathbb{Z}$ pour $n \in \mathbb{N}^*$ et que $a_0 = 0$ . 

a) Montrer que $(n + 1)^{\alpha} = n^{\alpha} + \alpha n^{\alpha -1} + \frac{1}{2}\alpha (\alpha -1)n^{\alpha -2} + \mathcal{O}_{+\infty}(n^{\alpha -2}).$ 

b) En déduire que $\Delta^{[1]}a_n\sim_{+\infty}\alpha n^{\alpha -1}$ puis que $\Delta^{[2]}a_n\sim_{+\infty}\alpha (\alpha -1)n^{\alpha -2}$ . 

c) Comment interprétez-vous ces résultats ? Quel est l'intérêt de la formule d'Euler-Abel ? 

4 - a) Calculer le rayon de convergence de la série entière $\sum_{n} n z^{n}$ et montrer que sur le disque de convergence de la série on a $\sum_{n=0}^{+\infty} nz^{n} = \frac{z}{(1-z)^{2}}$ . 

b) En utilisant la formule d'Euler-Abel, en déduire la somme de la série $\sum_{n} n^{2} z^{n}$ . 

c) Soit $P$ un polynôme de $\mathbb{C}[X]$ de degré $p-1$ ( $p\in\mathbb{N}^{*}$ ); déterminer le rayon de convergence $R$ de la série entière complexe $\sum_{n}a_{n}z^{n}$ où $a_{n}=P(n)$ . 

d) Montrer $\Delta^{[p]}P(n)=0$ pour tout $n\in\mathbb{N}$ . (On pourra utiliser un raisonnement par récurrence portant sur le degré de $p$ .) 

e) En utilisant la formule d'Euler-Abel à l'ordre $p$ , montrer que la somme de la série $\sum_{n} P(n) z^{n}$ sur $D(0,1)$ est 

$$
\sum_ {n = 0} ^ {+ \infty} P (n) z ^ {n} = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} P (0) \frac {z ^ {k}}{(1 - z) ^ {k + 1}}.
$$

f) Implémenter sous MAPLE un algorithme mettant en oeuvre la formule d'Euler-Abel pour calculer la somme d'une série entière $\sum_{n} P(n) z^{n}$ où $P$ désigne un polynôme de $\mathbb{C}[X]$ . 

## 5.6 Solutions des exercices

## SOLUTION DE L'EXERCICE 5.1

1 - La série géométrique alternée $\sum_{n\geqslant 1}\frac{(-1)^n}{n}$ est semi-convergente. On déduit de la proposition 5.3 que le rayon de convergence de la série entière complexe $\sum_{n\geqslant 1}\frac{1}{n} z^n$ est $R = 1$ . Comme $1 = n\times \frac{1}{n}$ et que le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^n$ est $R = 1$ , on déduit de la proposition 5.2 que le rayon de convergence de la série entière $\sum_{n\geqslant 1}z^n$ est $R = 1$ . Par ailleurs, comme $\frac{1}{n^2} = \frac{1}{n}\times \frac{1}{n}$ et que le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n} z^n$ est $R = 1$ , on déduit de la proposition 5.2 que le rayon de convergence de la série entière $\sum_{n}\frac{1}{n^{2}} z^{n}$ est $R = 1$ . 

2 - Soit $z$ un complexe appartenant au cercle de convergence de ces séries. On a $z = \mathrm{e}^{\mathrm{i}\theta}$ avec $\theta \in [0, 2\pi[$ . Sur le cercle de convergence, la série $\sum_{n} z^{n}$ s'exprime donc sous la forme $\sum_{n} \mathrm{e}^{\mathrm{i}n\theta}$ . Il s'agit d'une série géométrique de raison $\rho = \mathrm{e}^{\mathrm{i}\theta}$ . Comme $\rho$ est de module 1, cette série diverge quelle que soit la valeur de $\theta$ (voir p. 3). On en conclut que la série entière $\sum_{n} z^{n}$ ne converge en aucun point du cercle de convergence. 

Sur le cercle de convergence, la série $\sum_{n} \frac{1}{n} z^{n}$ est une série trigonométrique qui s'exprime sous la forme $\sum_{n} \frac{1}{n} e^{in\theta}$ . Le théorème 1.5 p. 48 indique que cette série converge pour tout $\theta \in]0, 2\pi[$ . Pour $\theta = 0$ , cette série est la série harmonique $\sum_{n} \frac{1}{n}$ qui diverge. 

Sur le cercle de convergence, la troisième série est une série trigonométrique de la forme $\sum_{n} \frac{1}{n^{2}} e^{in\theta}$ . Pour tout $n \in \mathbb{N}^{*}$ on a $\left|\frac{1}{n^{2}} e^{in\theta}\right| = \frac{1}{n^{2}}$ et la série $\sum_{n} \frac{1}{n^{2}}$ converge. Cette série est donc absolument convergente sur le cercle de convergence. 

## SOLUTION DE L'EXERCICE 5.2

1 - Pour $n \in \mathbb{N}^*$ , posons $a_n = n^{\sqrt{n}}$ ; on a 

$$
\sqrt [ n ]{a _ {n}} = \left(n ^ {\sqrt {n}}\right) ^ {1 / n} = n ^ {1 / \sqrt {n}} = \exp (\ln (n) / \sqrt {n}).
$$

Comme $\lim_{n\to +\infty}\ln (n) / \sqrt{n} = 0$ , on a $\lim_{n\to +\infty}\sqrt[n]{|a_n|} = 1$ et le rayon de convergence de la série entière $\sum_{n\geqslant 1}n^{\sqrt{n}}z^n$ est $R = 1$ . 

2 - Pour $n \in \mathbb{N}^*$ , posons $a_n = n^\alpha$ ; on a $\sqrt[n]{a_n} = n^{\alpha / n} = \exp(\alpha \ln(n) / n)$ . Comme $\lim_{n \to +\infty} \ln(n) / n = 0$ , on a $\lim_{n \to +\infty} \sqrt[n]{|a_n|} = 1$ et le rayon de convergence de la série entière $\sum_{n \geqslant 1} n^\alpha z^n$ est $R = 1$ quel que soit $\alpha \in \mathbb{N}^*$ . 

3 - Pour $n \in \mathbb{N}^*$ , posons $a_n = n^{\ln(n)} / \ln(n)^n$ ; on a 

$$
\sqrt [ n ]{a _ {n}} = \frac {1}{\ln (n)}   n ^ {\ln (n) / n} = \frac {1}{\ln (n)}   \exp (\ln (n) ^ {2} / n).
$$

Comme $\lim_{n\to +\infty}\ln (n)^2 /n = 0$ , on a $\lim_{n\to +\infty}\sqrt[n]{|a_n|} = 0$ et le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{n^{\ln(n)}}{\ln(n)^n} z^n$ est $R = +\infty$ 

## SOLUTION DE L'EXERCICE 5.3

1 - Pour $n \in \mathbb{N}^*$ , posons $a_n = \operatorname{ch}(n) / n$ ; en utilisant la formule de trigonométrie hyperbolique $\operatorname{ch}(n + 1) = \operatorname{ch}(n) \operatorname{ch}(1) + \operatorname{sh}(1) \operatorname{sh}(n)$ , on obtient 

$$
\frac {| a _ {n + 1} |}{| a _ {n} |} = \frac {\operatorname{ch} (n + 1)}{\operatorname{ch} (n)} \frac {n}{n + 1} = (\operatorname{ch} (1) + \operatorname{th} (n) \operatorname{sh} (1)) \frac {n}{n + 1}.
$$

On a $\lim_{n\to +\infty}\mathrm{th}(n) = 1$ d'où $\lim_{n\to +\infty}|a_{n + 1}| / |a_n| = \mathrm{ch}(1) + \mathrm{sh}(1) = \mathrm{e}$ . Le rayon de convergence de la série entière $\sum_{n\geqslant 1}\frac{1}{n}\operatorname {ch}(n)z^n$ est donc $R = 1 / \mathrm{e}$ . 

2 - Pour $n \in \mathbb{N}$ avec $n \geqslant 2$ , posons $a_n = \ln(n)$ ; on a 

$$
\frac {| a _ {n + 1} |}{| a _ {n} |} = \frac {\ln (n + 1)}{\ln (n)} = \frac {\ln (n) + \ln (1 + 1 / n)}{\ln (n)} = 1 + \frac {\ln (1 + 1 / n)}{\ln (n)}.
$$

Or, $\ln (1 + 1 / n)\underset {+\infty}{\sim}1 / n$ et $\lim_{n\to +\infty}\frac{1}{n\ln(n)} = 0$ donc $\lim_{n\to +\infty}|a_{n + 1}| / |a_n| = 1$ . Le rayon de convergence de la série entière $\sum_{n\geqslant 2}\ln (n)z^n$ est donc $R = 1$ . 

3 - Pour $n \in \mathbb{N}^*$ , posons $a_n = (\sqrt{n})^n$ ; on a 

$$
\frac {| a _ {n + 1} |}{| a _ {n} |} = \frac {(\sqrt {n + 1}) ^ {n + 1}}{(\sqrt {n}) ^ {n}} = \sqrt {n + 1} \frac {(\sqrt {n + 1}) ^ {n}}{(\sqrt {n}) ^ {n}} = \sqrt {n + 1} \left(1 + \frac {1}{n}\right) ^ {\frac {n}{2}}.
$$

Comme $\lim_{n\to +\infty}\left(1 + \frac{1}{n}\right)^n = e$ , on en déduit que $\lim_{n\to +\infty}\left(1 + \frac{1}{n}\right)^{\frac{n}{2}} = \sqrt{e}$ puis que $\lim_{n\to +\infty}|a_{n+1}|/|a_n| = +\infty$ . Ainsi (38), le rayon de convergence de la série entière $\sum_{n\geq 1}(\sqrt{n})^n z^n$ est $R = 0$ . 

## SOLUTION DE L'EXERCICE 5.4

La série $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ est une série entière lacunaire. Appliquons le critère de D'Alembert pour les séries numériques à la série $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ pour $z$ fixé dans $\mathbb{C}$ . En notant $u_{n} = \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ , on obtient pour tout $n \in \mathbb{N}$ : 

$$
\frac {| u _ {n + 1} |}{| u _ {n} |} = \frac {(n !) ^ {2}}{((n + 1) !) ^ {2}} \left(\frac {z}{2}\right) ^ {2} = \left(\frac {1}{n + 1} \frac {z}{2}\right) ^ {2}.
$$

On a $\lim_{n\to +\infty}\frac{|u_{n + 1}|}{|u_n|} = 0$ donc la série numérique complexe $\sum_{n}u_{n}$ converge absolument quel que soit $z\in \mathbb{C}$ . On en déduit que la série entière $\sum_{n}\frac{(-1)^{n}}{(n!)^{2}}\left(\frac{z}{2}\right)^{2n}$ converge absolument sur $\mathbb{C}$ . Son rayon de convergence est $R = +\infty$ . La fonction de Bessel d'ordre 0, qui est la somme de cette série, est donc définie sur $\mathbb{C}$ . 

## SOLUTION DE L'EXERCICE 5.5

Appliquons le théorème des accroissements finis $^{(39)}$ à la fonction exponentielle complexe entre z et 0 : 

$$
| \exp (z) - 1 | = | \exp (z) - \exp (0) | \leqslant | z | \sup _ {\zeta \in [ 0, z ]} | \exp (\zeta) | = | z | \sup _ {t \in [ 0, 1 ]} | \exp (t z) |.
$$

On a $|\exp (tz)| = \left|\mathrm{e}^{t\mathcal{R}\mathrm{e}(z)}\mathrm{e}^{\mathrm{i}t\mathcal{I}\mathrm{m}(z)}\right| = \mathrm{e}^{t\mathcal{R}\mathrm{e}(z)}.$ 

- Si $\mathcal{R}\mathrm{e}(z) < 0$ la fonction $\phi : t \mapsto \mathrm{e}^{t\mathcal{R}\mathrm{e}(z)}$ est positive, strictement décroissante sur $[0,1]$ donc $\sup_{t \in [0,1]} \mathrm{e}^{t\mathcal{R}\mathrm{e}(z)} = 1$ ; 

- si $\mathcal{R}\mathrm{e}(z) = 0$ la fonction $\phi$ est constante égale à 1; 

- si $\mathcal{R}\mathrm{e}(z) > 0$ la fonction $\phi$ est positive, strictement croissante sur $[0,1]$ donc $\sup_{t\in [0,1]}\mathrm{e}^{t\mathcal{R}\mathrm{e}(z)} = \mathrm{e}^{\mathcal{R}\mathrm{e}(z)}$ . 

Ainsi, dans tous les cas on a $\sup_{t\in [0,1]}\mathrm{e}^{t\mathcal{R}\mathrm{e}(z)}\leqslant \mathrm{e}^{|\mathcal{R}\mathrm{e}(z)|}$ . Comme pour $z\in D(0,1)$ , on a $|\mathcal{R}\mathrm{e}(z)|\leqslant |z|\leqslant 1$ , on en déduit que $|\exp (z) - 1|\leqslant \mathrm{e}|z|$ . 

## SOLUTION DE L'EXERCICE 5.6

Nous avons établi à l'exercice 5.4 que la série entière $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{z}{2} \right)^{2n}$ a pour rayon de convergence $R = +\infty$ et par conséquent que la fonction de Bessel $J_{0}$ est définie sur $\mathbb{C}$ . Il résulte du théorème 5.4 que $J_{0}$ est une application holomorphe sur $\mathbb{C}$ . 

Pour tout $z \in \mathbb{C}$ , on a $J_0(z) = \sum_{p=0}^{+\infty} a_p z^p$ où $a_p = 0$ si $p$ est impair et $a_p = \frac{(-1)^n}{4^n (n!)^2}$ si $p$ est pair avec $p = 2n, n \in \mathbb{N}$ . D'après le théorème 5.4, pour tout $z \in \mathbb{C}$ on a 

$$
\begin{array}{l l} J _ {0} ^ {\prime} (z) & = \sum_ {p = 0} ^ {+ \infty} (p + 1) a _ {p + 1} z ^ {p} = \overbrace {\sum_ {n = 0} ^ {+ \infty} (2 n + 1) \underbrace {a _ {2 n + 1}} _ {= 0} z ^ {2 n}} ^ {\text {indices p impairs}} + \overbrace {\sum_ {n = 0} ^ {+ \infty} (2 n + 2) a _ {2 n + 2} z ^ {2 n + 1}} ^ {\text {indices p pairs}} \\ & = \sum_ {n = 0} ^ {+ \infty} (2 n + 2) a _ {2 n + 2} z ^ {2 n + 1} = \sum_ {n = 0} ^ {+ \infty} (2 n + 2) \frac {(- 1) ^ {n + 1}}{4 ^ {n + 1} ((n + 1) !) ^ {2}} z ^ {2 n + 1} \\ & = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n + 1}}{n ! \times (n + 1) !} \left(\frac {z}{2}\right) ^ {2 n + 1}. \end{array}
$$

On en déduit que pour tout $z \in \mathbb{C}$ , on a 

$$
J _ {0} ^ {\prime} (z) = - \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! \times (n + 1) !} \left(\frac {z}{2}\right) ^ {2 n + 1}.
$$

SOLUTION DE L'EXERCICE 5.7 

1 - On a la décomposition en éléments simples $^{(40)}$ suivante : 

$$
{\frac {X}{(X - 1) ^ {2} (X - 2)}} = {\frac {a}{(X - 1) ^ {2}}} + {\frac {b}{X - 1}} + {\frac {c}{X - 2}}.
$$

Le coefficient c s'obtient en multipliant par X -2 puis en évaluant cette quantité en 2. On obtient c = 2. Le coefficient a s'obtient en multipliant par $(X - 1)^{2}$ puis en évaluant cette quantité en 1. On obtient a = -1. Enfin, le coefficient b peut s'obtenir en multipliant par X et en faisant tendre X vers l'infini : 

$$
\overbrace {\lim _ {X \to + \infty} \frac {X ^ {2}}{(X - 1) ^ {2} (X - 2)}} ^ {= 0} = \overbrace {\lim _ {X \to + \infty} \left(\frac {- X}{(X - 1) ^ {2}} + \frac {b X}{X - 1} + \frac {2 X}{X - 2}\right)} ^ {= b + 2},
$$

d'où b = -2. Ainsi 

$$
{\frac {X}{(X - 1) ^ {2} (X - 2)}} = {\frac {- 1}{(X - 1) ^ {2}}} + {\frac {- 2}{X - 1}} + {\frac {2}{X - 2}}.
$$

2 - On en déduit que pour tout $z \in D(0,1)$ , on a 

$$
f (z) = - \frac {1}{(z - 1) ^ {2}} - \frac {2}{z - 1} + \frac {2}{z - 2} = \frac {- 1}{(1 - z) ^ {2}} + \frac {2}{1 - z} - \frac {1}{1 - \frac {z}{2}}.
$$

Or $\frac{1}{1 - z} = \sum_{n=0}^{+\infty} z^n$ donc $\frac{1}{1 - \frac{z}{2}} = \sum_{n=0}^{+\infty} \left( \frac{z}{2} \right)^n = \sum_{n=0}^{+\infty} \frac{1}{2^n} z^n$ . Par ailleurs, comme 

le rayon de la série entière $\sum_{n} z^{n}$ vaut 1, on a pour tout $z \in D(0,1)$ , 

$$
\frac {1}{(1 - z) ^ {2}} = \left(\frac {1}{1 - z}\right) ^ {\prime} = \left(\sum_ {n = 0} ^ {+ \infty} z ^ {n}\right) ^ {\prime} = \sum_ {n = 0} ^ {+ \infty} (z ^ {n}) ^ {\prime} = \sum_ {n = 1} ^ {+ \infty} n z ^ {n - 1} = \sum_ {n = 0} ^ {+ \infty} (n + 1) z ^ {n}.
$$

On en déduit que pour tout $z \in D(0,1)$ on a 

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} \left(- (n + 1) + 2 - \frac {1}{2 ^ {n}}\right) z ^ {n} = \sum_ {n = 0} ^ {+ \infty} \left(- n + 1 - \frac {1}{2 ^ {n}}\right) z ^ {n}.
$$

SOLUTION DE L'EXERCICE 5.8 

Pour tous $\alpha \in \mathbb{R}$ et $x \in ] - 1, 1[$ , on a 

$$
(1 + x) ^ {\alpha} = 1 + \sum_ {n = 1} ^ {+ \infty} \frac {\alpha (\alpha - 1) \dots (\alpha - n + 1)}{n !} x ^ {n}
$$

et 

$$
(1 - x) ^ {\alpha} = 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {\alpha (\alpha - 1) \dots (\alpha - n + 1)}{n !} x ^ {n}.
$$

1 - La fonction arc-sinus est dérivable sur ]-1,1[ et pour tout $x \in$ -1,1[, on a arcsin'(x) = $\frac{1}{\sqrt{1-x^2}}$ . Or, la fonction $t \mapsto \frac{1}{\sqrt{1-t^2}}$ est développable en série entière dans un voisinage de l'origine et pour tout $t \in$ -1,1[, on a (prendre $\alpha = -\frac{1}{2}$ ) 

$$
{\frac {1}{\sqrt {1 - t ^ {2}}}} = 1 + \sum_ {n = 1} ^ {+ \infty} {\frac {1 \times 3 \times 5 \times \ldots \times (2 n - 1)}{2 ^ {n} n !}} t ^ {2 n}.
$$

On déduit du corollaire 5.4 que pour tout $x \in ] - 1, 1[$ , on a 

$$
\begin{array}{r c l} \arcsin (x) & = & \int_ {0} ^ {x} \frac {1}{\sqrt {1 - t ^ {2}}} \mathrm{d} t = x + \sum_ {n = 1} ^ {+ \infty} \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 ^ {n} n ! (2 n + 1)} x ^ {2 n + 1} \\ & = & x + \sum_ {n = 1} ^ {+ \infty} \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 \times 4 \times 6 \times \cdots \times 2 n} \frac {x ^ {2 n + 1}}{2 n + 1}. \end{array}
$$

2 - Comme pour tout $x \in] - 1, 1[$ , on a $\arccos(x) + \arcsin(x) = \frac{\pi}{2}$ , on en déduit que la fonction arc-cosinus est développable en série entière dans un voisinage de l'origine et que pour tout $x \in] - 1, 1[$ on a 

$$
\arccos (x) = \frac {\pi}{2} - x - \sum_ {n = 1} ^ {+ \infty} \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 \times 4 \times 6 \times \cdots \times 2 n} \frac {x ^ {2 n + 1}}{2 n + 1}.
$$

3 - La fonction argument sinus hyperbolique est dérivable sur $\mathbb{R}$ et pour tout $x \in \mathbb{R}$ on a $\operatorname{argsh}'(x) = \frac{1}{\sqrt{1 + x^2}}$ . Or, la fonction $t \mapsto \frac{1}{\sqrt{1 + t^2}}$ est développable en série entière dans un voisinage de l'origine et pour tout $t \in] - 1, 1[$ , on a (prendre $\alpha = -\frac{1}{2}$ ) 

$$
\frac {1}{\sqrt {1 + t ^ {2}}} = 1 + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {1 \times 3 \times 5 \times \dots \times (2 n - 1)}{2 ^ {n} n !} t ^ {2 n}.
$$

On déduit du corollaire 5.4 que pour tout $x \in ] - 1, 1[$ on a 

$$
\begin{array}{r c l} \operatorname{argsh} (x) & = & \int_ {0} ^ {x} \frac {1}{\sqrt {1 + t ^ {2}}} \mathrm{d} t = x + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 ^ {n} n ! (2 n + 1)} x ^ {2 n + 1} \\ & = & x + \sum_ {n = 1} ^ {+ \infty} (- 1) ^ {n} \frac {1 \times 3 \times 5 \times \cdots \times (2 n - 1)}{2 \times 4 \times 6 \times \cdots \times 2 n} \frac {x ^ {2 n + 1}}{2 n + 1}. \end{array}
$$

4 - La fonction argument cosinus hyperbolique n'étant pas définie sur un voisinage de l'origine (son ensemble de définition est $[1, +\infty[$ ), elle n'est pas développable en série entière dans un voisinage de l'origine. 

## SOLUTION DE L'EXERCICE 5.9

1 - La fonction arc-sinus étant dérivable sur ] - 1, 1[ de dérivée l'application $x \in] - 1$ , 1[map (1 - $x^2$ )^{- $\frac{1}{2}$ }, on en déduit que pour $x \in] - 1$ , 1[ on a : 

$$
\begin{array}{l l} & f ^ {\prime} (x) = 2 (1 - x ^ {2}) ^ {- \frac {1}{2}} \arcsin (x), \\ \text { et } & f ^ {\prime \prime} (x) = 2 (1 - x ^ {2}) \left(1 + x (1 - x ^ {2}) ^ {- \frac {1}{2}} \arcsin (x)\right). \end{array}
$$

On peut remarquer que $f''(x) = (1 - x^2)(xf'(x) + 2)$ , ce qui indique que $f$ est solution de l'équation différentielle $(1 - x^2)y''(x) - xy'(x) = 2$ . 

2 - Considérons l'équation différentielle normalisée associée à $(\mathcal{E})$ sur $] - 1,1[$ qui est 

$$
(\mathcal {E} _ {N}) \qquad y ^ {\prime \prime} (x) - \frac {x}{1 - x ^ {2}} y ^ {\prime} (x) = \frac {2}{1 - x ^ {2}}.
$$

Sur ] - 1, 1[, les deux équations (E) et (E_N) sont équivalentes. Les applications $\alpha_1 : x \in] - 1, 1[\mapsto \frac{x}{1 - x^2}$ et $\beta : x \in] - 1, 1[\mapsto \frac{2}{1 - x^2}$ sont développables en série entière dans un voisinage de l'origine puisque pour tout $x \in] - 1, 1|$ , on a $\frac{1}{1 - x^2} = \sum_{n=0}^{+\infty} x^{2n}$ . On déduit de la proposition 5.11 que toutes les solutions de (E_N) (et par conséquent de (E)) sont développables en série entière dans un voisinage de l'origine. 

Déterminons l'expression des solutions de $(\mathcal{E})$ sur $] - 1, 1[$ comme sommes de séries entières réelles. Considérons une solution $y$ de $(\mathcal{E})$ sur $] - 1, 1[$ de la forme $y(x) = \sum_{n=0}^{+\infty} a_n x^n$ . On a 

$$
y ^ {\prime} (x) = \sum_ {n = 1} ^ {+ \infty} n a _ {n} x ^ {n - 1} \quad \text { et } \quad y ^ {\prime \prime} (x) = \sum_ {n = 2} ^ {+ \infty} n (n - 1) a _ {n} x ^ {n - 2},
$$

ce qui implique que : 

$$
\begin{array}{l} (1 - x ^ {2}) y ^ {\prime \prime} (x) - x y ^ {\prime} (x) = 2 a _ {2} + (6 a _ {3} - a _ {1}) x \\ \qquad + \sum_ {n = 2} ^ {+ \infty} \big ((n + 2) (n + 1) a _ {n + 2} - n ^ {2} a _ {n} \big) x ^ {n}. \end{array}
$$

On en déduit que $2a_{2} = 2$ , que $6a_{3} - a_{1} = 0$ et que pour tout entier $n \geqslant 2$ on a $(n + 2)(n + 1)a_{n+2} - n^{2}a_{n} = 0$ . On a donc $a_{2} = 1$ , $a_{3} = a_{1}$ et pour $n \geqslant 2$ , $a_{n+2} = \frac{n^{2}}{(n+2)(n+1)} a_{n}$ . 

Comme $f(0) = 0$ et $f'(0) = 0$ , d'après le théorème de Cauchy (théorème 5.10 p. 272) l'application $f$ est l'unique solution de l'équation $(\mathcal{E})$ ou $(\mathcal{E}_N)$ vérifiant les conditions $y(0) = 0$ et $y'(0) = 0$ . La condition $y(0) = 0$ implique que $a_0 = 0$ et la condition $y'(0) = 0$ implique que $a_1 = 0$ . On déduit de la relation $a_{n+2} = \frac{n^2}{(n+2)(n+1)} a_n$ que pour tout entier $n$ impair on a $a_n = 0$ . Si $n$ est pair avec $n = 2k, k \geqslant 2$ , cette relation devient 

$$
a _ {2 k} = \frac {(2 k - 2) ^ {2}}{2 k (2 k - 1)} a _ {2 k - 2},
$$

ce qui permet d'établir par récurrence que $a_{2k} = \frac{2^{2k-1}((k-1)!)^2}{(2k)!}$ . On en déduit que l'unique série entière solution de l'équation (E) pour les conditions initiales $y(0) = 0$ et $y'(0) = 0$ est $\sum_{k=1}^{+\infty} \frac{2^{2k-1}((k-1)!)^2}{(2k)!} x^{2k}$ . 

Le rayon de convergence de cette série entière lacunaire est $R = 1$ et pour tout $x \in ] - 1, 1[$ , on a 

$$
\arcsin (x) ^ {2} = \sum_ {k = 1} ^ {+ \infty} \frac {2 ^ {2 k - 1} ((k - 1) !) ^ {2}}{(2 k) !} x ^ {2 k}.
$$

## SOLUTION DE L'EXERCICE 5.10

1 - Supposons que $(\mathcal{E})$ admette une solution $f$ développable en série entière dans un voisinage de l'origine : il existe un voisinage $V$ de l'origine tel que pour $x \in \mathbb{R}_{+}^{*} \cap V$ on ait $f(x) = \sum_{n=0}^{+\infty} a_{n} x^{n}$ . On a alors 

$$
f ^ {\prime} (x) = \sum_ {n = 1} ^ {+ \infty} n a _ {n} x ^ {n - 1}, \quad f ^ {\prime \prime} (x) = \sum_ {n = 2} ^ {+ \infty} n (n - 1) a _ {n} x ^ {n - 2}
$$

et en substituant ces expressions dans $(\mathcal{E})$ , il vient 

$$
x ^ {2} y ^ {\prime \prime} (x) + x y ^ {\prime} (x) + x ^ {2} y (x) = a _ {1} x + \sum_ {n = 2} ^ {+ \infty} (n (n - 1) a _ {n} + n a _ {n} + a _ {n - 2}) x ^ {n} = 0.
$$

On en déduit que pour que y soit solution de $(\mathcal{E})$ , on doit avoir 

$$
a _ {1} = 0 \quad \text {   et   } \quad n ^ {2} a _ {n} + a _ {n - 2} = 0 \text {   pour   tout   entier   } n \geqslant 2.
$$

La condition $a_1 = 0$ combinée à la relation $a_n = -\frac{1}{n^2} a_{n-2}$ permet d'établir par récurrence que $a_n = 0$ pour tout entier $n$ impair. Par ailleurs, si $n$ est un entier pair tel que $n = 2k$ avec $k \in \mathbb{N}^*$ , on établit par récurrence que 

$$
a _ {n} = a _ {2 k} = \frac {(- 1) ^ {k}}{2 ^ {2 k} (k !) ^ {2}} a _ {0}.
$$

On en déduit que les solutions de $(\mathcal{E})$ , développables en série entière dans un voisinage de l'origine, sont les fonctions $f$ définies par 

$$
f (x) = \sum_ {n = 0} ^ {+ \infty} a _ {n} x ^ {n} = \sum_ {k = 0} ^ {+ \infty} a _ {2 k} x ^ {2 k} = \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k} a _ {0}}{2 ^ {2 k} (k !) ^ {2}} x ^ {2 k} = a _ {0} \sum_ {k = 0} ^ {+ \infty} \frac {(- 1) ^ {k}}{(k !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 k}.
$$

Pour déterminer le rayon de convergence de la série entière lacunaire $\sum_{n} \frac{(-1)^{n}}{(n!)^{2}} \left( \frac{x}{2} \right)^{2n}$ , utilisons le critère de D'Alembert pour les séries numériques. Pour $x \in \mathbb{R}$ et $k \in \mathbb{N}$ , posons $u_{k} = \frac{(-1)^{k}}{(k!)^{2}} \left( \frac{x}{2} \right)^{2k}$ . On a 

$$
\left| \frac {u _ {k + 1}}{u _ {k}} \right| = \frac {(k !) ^ {2}}{((k + 1) !) ^ {2}} \left(\frac {x}{2}\right) ^ {2} = \left(\frac {x}{2 (k + 1)}\right) ^ {2}
$$

et $\lim_{k\to +\infty}|u_{k + 1}| / |u_k| = 0$ . On en déduit que la série numérique $\sum_{n}\frac{(-1)^{n}}{(n!)^{2}}\left(\frac{x}{2}\right)^{2n}$ converge pour tout $x\in \mathbb{R}$ . Les fonctions $a_0J_0$ sont donc solutions sur $\mathbb{R}$ de l'équation de Bessel $(\mathcal{E})$ . 

2 - a) Pour montrer que $\alpha_{n} \sim \ln(n)$ , il faut montrer que $\lim_{n \to +\infty} \alpha_{n} / \ln(n) = 1$ . Pour tout $n \in \mathbb{N}^{*}$ , on a 

$$
\begin{array}{r c l} \alpha_ {n} & = & \sum_ {k = 1} ^ {n} \frac {1}{k} = \sum_ {k = 1} ^ {n} \int_ {k} ^ {k + 1} \frac {1}{k} \mathrm{d} x \geqslant \sum_ {k = 1} ^ {n} \int_ {k} ^ {k + 1} \frac {1}{x} \mathrm{d} x \\ & = & \sum_ {k = 1} ^ {n} (\ln (k + 1) - \ln (k)) = \ln (n + 1) \end{array}
$$

et pour tout entier $n \geqslant 2$ 

$$
\begin{array}{r c l} \alpha_ {n} & = & \sum_ {k = 1} ^ {n} \frac {1}{k} = 1 + \sum_ {k = 2} ^ {n} \int_ {k - 1} ^ {k} \frac {1}{k} \mathrm{d} x \leqslant 1 + \sum_ {k = 2} ^ {n} \int_ {k - 1} ^ {k} \frac {1}{x} \mathrm{d} x \\ & = & 1 + \sum_ {k = 2} ^ {n} \bigl (\ln (k - 1) - \ln (k) \bigr) = 1 + \ln (n). \end{array}
$$

On en déduit que pour tout entier $n \geqslant 2$ , on a 

$$
\frac {\ln (n + 1)}{\ln (n)} \leqslant \frac {\alpha_ {n}}{\ln (n)} \leqslant 1 + \frac {1}{\ln (n)}
$$

et on conclut par le théorème d'encadrement que $\lim_{n\to+\infty}\alpha_n/\ln(n)=1$ . 

b) Pour déterminer le rayon de convergence de la série entière lacunaire $\sum_{n\geqslant 1}\frac{(-1)^n\alpha_n}{(n!)^2}\left(\frac{x}{2}\right)^{2n}$ , utilisons le critère de D'Alembert pour les séries numériques. Pour $x\in \mathbb{R}$ et $n\in \mathbb{N}$ , posons $u_{n} = \frac{(-1)^{n}\alpha_{n}}{(n!)^{2}}\left(\frac{x}{2}\right)^{2n}$ . On a 

$$
\left| \frac {u _ {n + 1}}{u _ {n}} \right| = \frac {\alpha_ {n + 1}}{\alpha_ {n}} \left(\frac {x}{2 (n + 1)}\right) ^ {2} \underset {+ \infty} {\sim} \left(\frac {x}{2 (n + 1)}\right) ^ {2}
$$

car d'après la question précédente $\alpha_{n+1} \underset{+\infty}{\sim} \ln(n+1) \underset{+\infty}{\sim} \ln(n)$ et $\alpha_n \underset{+\infty}{\sim} \ln(n)$ . Pour tout $x \in \mathbb{R}$ on a $\lim_{n \to +\infty} |u_{n+1}| / |u_n| = 0$ donc la série numérique $\sum_{n \geqslant 1} \frac{(-1)^n \alpha_n}{(n!)^2} \left(\frac{x}{2}\right)^{2n}$ converge pour tout $x \in \mathbb{R}$ . 

c) Comme la série entière $\sum_{n\geqslant 1}\frac{(-1)^{n}\alpha_{n}}{(n!)^{2}}\left(\frac{x}{2}\right)^{2n}$ converge sur $\mathbb{R}$ , elle a un rayon de convergence infini et elle est indéfiniment dérivable sur $\mathbb{R}$ , voir le corollaire 5.3 p. 262. Pour tout $x\in \mathbb{R}$ , on a 

$$
S ^ {\prime} (x) = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} n \alpha_ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n - 1}, \quad S ^ {\prime \prime} (x) = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} \alpha_ {n}}{(n !) ^ {2}} \frac {(2 n - 1) n}{2} \left(\frac {x}{2}\right) ^ {2 n - 2}
$$

On en déduit que 

$$
\begin{array}{l} x ^ {2} S ^ {\prime \prime} (x) = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} 2 n (2 n - 1) \alpha_ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n}, \\ x S ^ {\prime} (x) = \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} 2 n \alpha_ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n}, \\ x ^ {2} S (x) = 4 \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n} \alpha_ {n}}{(n !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n + 2} = - 4 \sum_ {n = 2} ^ {+ \infty} \frac {(- 1) ^ {n} \alpha_ {n - 1}}{((n - 1) !) ^ {2}} \left(\frac {x}{2}\right) ^ {2 n}. \end{array}
$$

On a donc 

$$
\begin{array}{r} x ^ {2} S ^ {\prime \prime} (x) + x S ^ {\prime} (x) + x ^ {2} S (x) = - 4 \left(\frac {x}{2}\right) ^ {2} + 4 \sum_ {n = 2} ^ {+ \infty} \frac {(- 1) ^ {n}}{((n - 1) !) ^ {2}} (\alpha_ {n} - \alpha_ {n - 1}) \left(\frac {x}{2}\right) ^ {2 n} \\ = - 4 \left(\frac {x}{2}\right) ^ {2} + 4 \sum_ {n = 2} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! (n - 1) ! .} \left(\frac {x}{2}\right) ^ {2 n}. \end{array}
$$

Par ailleurs, 

$$
\begin{array}{r c l} 2 x J _ {0} ^ {\prime} (x) & = & 2 x \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! (n - 1) !} \left(\frac {x}{2}\right) ^ {2 n - 1} = 4 \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! (n - 1) !} \left(\frac {x}{2}\right) ^ {2 n} \\ & = & - 4 \left(\frac {x}{2}\right) ^ {2} + 4 \sum_ {n = 2} ^ {+ \infty} \frac {(- 1) ^ {n}}{n ! (n - 1) !} \left(\frac {x}{2}\right) ^ {2 n}. \end{array}
$$

On a donc bien $x^{2}S''(x) + xS'(x) + x^{2}S(x) = 2xJ_{0}'(x)$ . 

d) Pour montrer que l'application $T_0: x \in \mathbb{R}_+^* \mapsto \ln(x)J_0(x) - S(x)$ est une solution de $(\mathcal{E})$ , il faut montrer que $x^2 T''(x) + xT'(x) + x^2 T(x) = 0$ pour tout $x \in \mathbb{R}_+^*$ . D'après la question précédente, on a 

$$
\begin{array}{r l} & x ^ {2} T ^ {\prime \prime} (x) + x T ^ {\prime} (x) + x ^ {2} T (x) = x ^ {2} (\ln (x) J _ {0} (x)) ^ {\prime \prime} + x (\ln (x) J _ {0} (x)) ^ {\prime} \\ & \qquad + x ^ {2} \ln (x) J _ {0} (x) - \underbrace {(x ^ {2} S ^ {\prime \prime} (x) + x S ^ {i} (x) + x ^ {2} S (x))} _ {= 2 x J _ {0} ^ {\prime} (x)}. \end{array}
$$

$$
\begin{array}{r l} & {\mathrm{Or}, (\ln (x) J _ {0} (x)) ^ {\prime} = \frac {1}{x} J _ {0} (x) + \ln (x) J _ {0} ^ {\prime} (x) \mathrm{et}} \\ & {\qquad (\ln (x) J _ {0} (x)) ^ {\prime \prime} = - \frac {1}{x ^ {2}} J _ {0} (x) + \frac {2}{x} J _ {0} ^ {\prime} (x) + \ln (x) J _ {0} ^ {\prime \prime} (x)} \end{array}
$$

d'où 

$$
\begin{array}{r l} & x ^ {2} \left(\ln (x) J _ {0} (x)\right) ^ {\prime \prime} + x \left(\ln (x) J _ {0} (x)\right) ^ {\prime} + x ^ {2} \ln (x) J _ {0} (x) \\ & \quad = 2 x J _ {0} ^ {\prime} (x) + \ln (x) \underbrace {\left(x ^ {2} J _ {0} ^ {\prime \prime} (x) + x J _ {0} ^ {\prime} (x) + x ^ {2} J _ {0} (x)\right)} _ {= 0} = 2 x J _ {0} ^ {\prime} (x) \end{array}
$$

car $J_0$ est solution de $(\mathcal{E})$ . 

e) Montrons que $J_0$ et $T_0$ sont deux solutions de $(\mathcal{E})$ linéairement indépendantes. Supposons $^{(41)}$ qu'il existe $(\lambda, \mu) \in \mathbb{R}^2$ tel que $\lambda J_0 + \mu T_0 = 0$ i.e. tel que pour tout $x \in \mathbb{R}_+^*$ on ait $\lambda J_0(x) + \mu T_0(x) = 0$ et montrons que nécessairement cela implique que $\lambda = \mu = 0$ . 

Remarquons que l'on a $\lim_{n\to 0^{+}}J_{0}(x) = 1$ et $\lim_{n\to 0^{+}}S(x) = 0$ ce qui implique que $\lim_{n\to 0^{+}}T_0(x) = -\infty$ . Raisonnons par l'absurde et supposons que $\lambda \neq 0$ . Pour tout $x\in \mathbb{R}_+^*$ on a $J_0(x) = -\frac{\mu}{\lambda} T_0(x)$ et par conséquent 

$$
\frac {\mu}{\lambda} \lim _ {n \to 0 ^ {+}} T _ {0} (x) = - \lim _ {n \to 0 ^ {+}} J _ {0} (x) = - 1.
$$

Comme $\lim_{n\to 0^{+}}T_{0}(x) = -\infty$ , cette égalité est impossible et cela quelle que soit la valeur de $\mu$ . On a donc nécessairement $\lambda = 0$ et par conséquent $\mu T_0(x) = 0$ pour tout $x\in \mathbb{R}_+^*$ . Comme $T_0(1) = S(1)\neq 0$ , on a obligatoirement $\mu = 0$ . On en conclut que $J_0$ et $T_0$ sont deux solutions de (E) linéairement indépendantes. 

3 - a) Intégrons par parties : pour tout $p \in \mathbb{N}$ , on a 

$$
\begin{array}{r c l} I _ {p} & = & \int_ {0} ^ {\pi} \sin (\theta) \sin (\theta) ^ {2 p - 1} \mathrm{d} \theta \\ & = & - \left[ \cos (\theta) \sin (\theta) ^ {2 p - 1} \right] _ {0} ^ {\pi} + (2 p - 1) \int_ {0} ^ {\pi} \cos (\theta) ^ {2} \sin (\theta) ^ {2 p - 2} \mathrm{d} \theta \\ & = & (2 p - 1) \int_ {0} ^ {\pi} (1 - \sin (\theta) ^ {2}) \sin (\theta) ^ {2 p - 2} \mathrm{d} \theta = (2 p - 1) (I _ {p - 1} - I _ {p}). \end{array}
$$

On en déduit que $I_{p} = \frac{2p - 1}{2p} I_{p - 1}$ . 

Montrons par récurrence que pour tout $p \in \mathbb{N}$ on a $I_p = \frac{(2p)! \pi}{2^{2p}(p!)^2}$ . 

- Pour $p = 0$ comme $0! = 1$ et $2^0 = 1$ , on a $\frac{(2p)! \pi}{2^{2p}(p!)^2} = \pi$ et $I_0 = \int_0^\pi \mathrm{d}\theta = \pi$ . 

- Supposons, c'est notre hypothèse de récurrence, que la relation est vraie pour l'entier $p - 1$ , i.e. supposons que $I_{p-1} = \frac{(2p-2)!\pi}{2^{2p-2}((p-1)!)^2}$ et montrons que la relation varie pour l'entier $p$ , i.e. montrons que $I_p = \frac{(2p)!\pi}{2^{2p}(p!)^2}$ . On a 

$$
\begin{array}{r c l} I _ {p} & = & \frac {2 p - 1}{2 p} I _ {p - 1} = \frac {2 p - 1}{2 p} \frac {(2 p - 2) ! \pi}{2 ^ {2 p - 2} ((p - 1) !) ^ {2}} = \frac {(2 p - 1) ! \pi}{2 ^ {2 p - 1} (p ! (p - 1) !)} \\ & = & \frac {(2 p) ! \pi}{2 p   2 ^ {2 p - 1} (p ! (p - 1) !)} = \frac {(2 p) ! \pi}{2 ^ {2 p} (p !) ^ {2}}. \end{array}
$$

La récurrence est achevée : pour tout $p \in \mathbb{N}$ on a $I_p = \frac{(2p)! \pi}{2^{2p}(p!)^2}$ . 

b) Montrons que la série de fonctions $\sum_{n} f_{n}$ de terme général $f_{n}: \theta \in \mathbb{R} \mapsto (-1)^{n} \frac{x_{0}^{2n}}{(2n)!} \sin^{2n}(\theta)$ où $x_{0} \in \mathbb{R}_{+}^{*}$ est fixé, converge normalement sur $\mathbb{R}$ . On a $\sup_{\theta \in \mathbb{R}} |f_{n}(\theta)| = \frac{x_{0}^{2n}}{(2n)!}$ . Intéressons-nous à la nature de la série de terme général $u_{n} = \frac{x_{0}^{2n}}{(2n)!}$ pour $x_{0} \in \mathbb{R}_{+}^{*}$ fixé. La quantité 

$$
\left| \frac {u _ {n + 1}}{u _ {n}} \right| = \frac {x _ {0} ^ {2}}{(2 n + 1) (2 n + 2)}
$$

tendant vers 0 quand $n$ tend vers $+\infty$ , le critère de D'Alembert indique que la série $\sum_{n} u_{n}$ converge. On en déduit que la série de fonctions $\sum_{n} f_{n}$ converge normalement et par conséquent uniformément sur $\mathbb{R}$ . 

Calculons la somme de la série de fonctions $\sum_{n} f_{n}$ . Pour tout $x \in \mathbb{R}$ , on a 

$$
\sum_ {n = 0} ^ {+ \infty} f _ {n} (x) = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {x _ {0} ^ {2 n}}{(2 n) !} \sin^ {2 n} (\theta) = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {(x _ {0} \sin (\theta)) ^ {2 n}}{(2 n) !}.
$$

Comme $\cos (u) = \sum_{n = 0}^{+\infty}(-1)^{n}\frac{u^{2n}}{(2n)!}$ , on en déduit que $\sum_{n = 0}^{+\infty}f_n(x) = \cos (x_0\sin (\theta))$ . 

c) D'après le théorème 3.8 p. 136, la convergence uniforme sur $\mathbb{R}$ et donc sur $[0,\pi]$ de la série de fonctions $\sum_{n}f_{n}$ permet d'écrire pour tout $x_0\in \mathbb{R}_+^*$ fixé : 

$$
\int_ {0} ^ {\pi} \cos (x \sin (\theta)) \mathrm{d} \theta = \int_ {0} ^ {\pi} \sum_ {n = 0} ^ {+ \infty} f _ {n} (\theta) \mathrm{d} \theta = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {\pi} f _ {n} (\theta) \mathrm{d} \theta .
$$

Or, 

$$
\begin{array}{r c l} \int_ {0} ^ {\pi} f _ {n} (\theta) \mathrm{d} \theta & = & (- 1) ^ {n} \frac {x _ {0} ^ {2 n}}{(2 n) !} \int_ {0} ^ {\pi} \sin^ {2 n} (\theta) \mathrm{d} \theta = (- 1) ^ {n} \frac {x _ {0} ^ {2 n}}{(2 n) !} I _ {2 n} \\ & = & (- 1) ^ {n} \frac {x _ {0} ^ {2 n}}{(2 n) !} \frac {(2 n) ! \pi}{2 ^ {2 n} (n !) ^ {2}}. \end{array}
$$

On en déduit que pour tout $x_0 \in \mathbb{R}_+^*$ , on a 

$$
\int_ {0} ^ {\pi} \cos (x \sin (\theta)) \mathrm{d} \theta = \pi \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {x _ {0} ^ {2 n}}{(2 n) !} \frac {(2 n) !}{2 ^ {2 n} (n !) ^ {2}},
$$

autrement dit, que $J_0(x_0) = \frac{1}{\pi} \int_0^\pi \cos (x_0 \sin (\theta)) \, \mathrm{d}\theta$ . 

## SOLUTION DE L'EXERCICE 5.11

1 - a) Pour calculer le rayon de convergence de la série entière $\sum_{n\geqslant 1}n^{\pi}z^{n}$ on peut utiliser le critère de D'Alembert. Pour tout $n\in \mathbb{N}^*$ on a 

$$
\left| \frac {(n + 1) ^ {\pi}}{n ^ {\pi}} \right| = (1 + 1 / n) ^ {\pi} = \exp (\pi \ln (1 + 1 / n)).
$$

```txt
> z0:=-0.99:
> alpha:=(n,z)->n**Pi*abs(z)**n:
> N:=solve(alpha(n+1,z0)=1E-6,n);
    N := -0.9876928418, 3963.443118
> SP:=(N,z)->sum(evalf(n^Pi*z**n),n=0..N):
> SP(ceil(N[2]),z0);
0.21856 
```

Cette quantité tend vers 1 quand $n$ tend vers $+\infty$ ce qui indique que le rayon de convergence de la série $\sum_{n} n^{\pi} z^{n}$ est 1. 

b) On a $S(-0.99) = \sum_{n=1}^{+\infty} (-1)^{n} n^{\pi}(0.99)^{n}$ . Pour tout $n \in \mathbb{N}^{*}$ , posons $\alpha_{n} = n^{\pi}(0.999)^{n} = \exp(\pi \ln(n) + n \ln(0.99))$ . La suite $(\alpha_{n})_{n}$ est clairement une suite à termes positifs. De plus, la suite $(\alpha_{n})_{n}$ converge vers 0 car $\pi \ln(n) = \mathcal{O}_{+\infty}(n \ln(0.99))$ et $\lim_{n \to +\infty} n \ln(0.99) = -\infty$ puisque $\ln(0.99) < 0$ . Pour pouvoir appliquer le critère spécial pour les séries alternées à la série $\sum_{n} (-1)^{n} n^{\pi}(0.999)^{n}$ , il reste à vérifier que la suite $(\alpha_{n})_{n}$ est décroissante. 

Pour tout $n \in \mathbb{N}^*$ on a 

$$
\beta_ {n} = \frac {\alpha_ {n + 1}}{\alpha_ {n}} = 0. 9 9 (1 + 1 / n) ^ {\pi} = 0. 9 9 \exp (\pi \ln (1 + 1 / n)).
$$

Il est difficile d'établir que $\beta_{n} \leqslant 1$ directement. Toutefois, la suite $(\beta_{n})_{n}$ admet pour limite 1. Elle est strictement croissante car les fonctions exponentielle et logarithme étant strictement croissantes, pour tout $(n,p) \in \mathbb{N}^{*} \times \mathbb{N}^{*}$ on a 

$$
\begin{array}{r c l} n <   p & \Longleftrightarrow & \ln (1 + 1 / n) <   \ln (1 + 1 / p) \\ & \Longleftrightarrow & \exp (\pi \ln (1 + 1 / n)) <   \exp (\pi \ln (1 + 1 / p)) \iff \beta_ {n} <   \beta_ {p} \end{array}
$$

Ceci implique que pour tout $n \in \mathbb{N}^*$ on a $\beta_n = \frac{\alpha_{n+1}}{\alpha_n} < 1$ . On en déduit que la suite $(\alpha_n)_n$ est décroissante. 

On déduit du critère spécial pour les séries alternées $^{(42)}$ que la série numérique $\sum_{n}(-1)^{n}n^{\pi}(0.99)^{n}$ est une série alternée convergente. Par conséquent, son reste d'ordre N est majoré par le premier terme négligé $^{(43)}$ , i.e. 

$$
\left| S (- 0. 9 9) - S _ {N} (- 0. 9 9) \right| = \left| \sum_ {n = N + 1} ^ {+ \infty} (- 1) ^ {n} \alpha_ {n} \right| \leqslant \alpha_ {N + 1} = (N + 1) ^ {\pi} (0. 9 9) ^ {N + 1}.
$$

c) On peut obtenir une valeur approchée à $10^{-6}$ prés de la valeur de $S(-0.99)$ avec MAPLE de la manière suivante : 

Avec la valeur $z = -0.99$ , le rang à partir duquel la somme partielle $S_{N}(z)$ constitue une valeur approchée de $S(z)$ est 3964. Avec la valeur $z = -0.999$ , le rang à partir duquel la somme partielle $S_{N}(z)$ constitue une valeur approchée de $S(z)$ est 47630 comme l'indique le calcul suivant : 

$$
\begin{array}{r l} > \mathrm {N:= solve(alpha(n + 1,z0) = 1E - 6,n);} \\ \mathrm {N: = -0.9876932781,47629.49147} \end{array}
$$

Il est peu raisonnable de devoir sommer environ cinquante mille termes pour obtenir une valeur approchée de $S(-0.999)$ avec une erreur de l'ordre de $10^{-6}$ . La transformée d'Euler-Abel, comme nous allons le voir, va permettre d'accélérer la convergence de la série vers sa somme. 

2 - a) Comme pour tout $z \in D(0,1)$ on a $f(z) = \sum_{n=0}^{+\infty} a_n z^n$ , la fonction $g$ est définie sur $D(0,1) \setminus \{0\}$ et pour tout $z \in D(0,1) \setminus \{0\}$ , on a : 

$$
g (z) = \frac {1}{z} \sum_ {n = 1} ^ {+ \infty} a _ {n} z ^ {n} = \sum_ {n = 1} ^ {+ \infty} a _ {n} z ^ {n - 1} = \sum_ {k = 0} ^ {+ \infty} a _ {k + 1} z ^ {k} = a _ {1} + \sum_ {k = 1} ^ {+ \infty} a _ {k + 1} z ^ {k}.
$$

On en déduit que $\lim_{z\to0}g(z)=a_{1}$ et par conséquent que g est prolongable par continuité en 0 en posant $g(0)=a_{1}$ . 

b) D'après le calcul précédent, il vient pour tout $z \in D(0,1)$ 

$$
\begin{array}{r c l} (1 - z) g (z) & = & (1 - z) \sum_ {n = 0} ^ {+ \infty} a _ {n + 1} z ^ {n} = \sum_ {n = 0} ^ {+ \infty} a _ {n + 1} z ^ {n} - \sum_ {n = 0} ^ {+ \infty} a _ {n + 1} z ^ {n + 1} \\ & = & a _ {1} + \sum_ {n = 1} ^ {+ \infty} (a _ {n + 1} - a _ {n}) z ^ {n} = a _ {1} + \sum_ {n = 1} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n} \\ & = & a _ {0} + (\underbrace {a _ {1} - a _ {0}} _ {\Delta^ {[ 1 ]} a _ {0}}) + \sum_ {n = 1} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n} = a _ {0} + \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n}. \end{array}
$$

c) Puisque pour tout $z \in D(0,1) \setminus \{0\}$ on a $g(z) = \frac{1}{z}(f(z) - a_0)$ , on en déduit que : 

$$
\begin{array}{r c l} {f (z)} & {=} & {a _ {0} + z g (z) = a _ {0} + \frac {z}{1 - z} (1 - z) g (z)} \\ & {=} & {a _ {0} + \frac {z}{1 - z} \Big (a _ {0} + \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n} \Big) = \frac {a _ {0}}{1 - z} + \frac {z}{1 - z} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n}.} \end{array}
$$

Pour $z = 0$ , la relation est encore vraie car $f(0) = 0$ et pour $z = 0$ on a $\frac{a_0}{1 - z} + \frac{z}{1 - z} \sum_{n=0}^{+\infty} \Delta^{[1]} a_n z^n = a_0$ . 

d) Utilisons un raisonnement par récurrence pour établir la formule d'Euler-Abel à l'ordre p. Elle s'écrit : 

$$
\left(\mathcal {E} _ {p}\right) \quad f (z) = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p}}{(1 - z) ^ {p}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n} \quad \forall z \in D (0, 1).
$$

Pour $p = 1$ la relation $(\mathcal{E}_1)$ est vraie, elle a été établie à la question précédente. Supposons pour un entier $p \geqslant 1$ fixé la relation $(\mathcal{E}_p)$ vraie et montrons que la relation $(\mathcal{E}_{p+1})$ est vraie. 

Comme $\Delta^{[p+1]}a_n = \Delta^{[p]}a_{n+1} - \Delta^{[p]}a_n$ on a pour tout $z\in D(0,1)$ , 

$$
\begin{array}{r l} & {\sum_ {k = 0} ^ {p} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p + 1}}{(1 - z) ^ {p + 1}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p + 1 ]} a _ {n} z ^ {n}} \\ & {\qquad = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p + 1}}{(1 - z) ^ {p + 1}} \left(\frac {\Delta^ {[ p ]} a _ {0}}{z} \right.} \\ & {\qquad \left. + \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n + 1} z ^ {n} - \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n}\right).} \end{array}\tag{16}
$$

De plus, on a : 

$$
\sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n + 1} z ^ {n} = \frac {1}{z} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n + 1} z ^ {n + 1} = \frac {1}{z} \sum_ {n = 1} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n}.
$$

On en déduit que : 

$$
\begin{array}{l} \frac {\Delta^ {[ p ]} a _ {0}}{z} + \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n + 1} z ^ {n} - \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n} \\ = \frac {\Delta^ {[ p ]} a _ {0}}{z} + \Delta^ {[ p ]} a _ {0} + \left(\frac {1}{z} - 1\right) \sum_ {n = 1} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n} = \left(\frac {1}{z} - 1\right) \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n}. \end{array} \tag {17}
$$

Or, $\frac{z^{p + 1}}{(1 - z)^{p + 1}}\left(\frac{1}{z} -1\right) = \frac{z^p}{(1 - z)^p}$ donc (16) combiné avec (17) donne : 

$$
\begin{array}{l} \sum_ {k = 0} ^ {p} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p + 1}}{(1 - z) ^ {p + 1}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p + 1 ]} a _ {n} z ^ {n} \\ = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} a _ {0} \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p}}{(1 - z) ^ {p}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} a _ {n} z ^ {n} = f (z). \end{array}
$$

On en conclut que la relation $(\mathcal{E}_p)$ est vraie pour tout $p \in \mathbb{N}^*$ . 

3 - a) On a $(n + 1)^{\alpha} = n^{\alpha}(1 + 1 / n)^{\alpha}$ et $(1 + u)^{\alpha} = 1 + \alpha u + \frac{1}{2}\alpha (\alpha -1)u^{2} + \mathcal{O}_{0}(u^{2})$ . On en déduit que: 

$$
\begin{array}{r c l} (n + 1) ^ {\alpha} & = & n ^ {\alpha} \Big (1 + \frac {\alpha}{n} + \alpha (\alpha - 1) \frac {1}{2 n ^ {2}} + \mathcal {O} _ {+ \infty} (n ^ {- 2}) \Big) \\ & = & n ^ {\alpha} + \alpha n ^ {\alpha - 1} + \frac {1}{2} \alpha (\alpha - 1) n ^ {\alpha - 2} + \mathcal {O} _ {+ \infty} (n ^ {\alpha - 2}) \end{array}
$$

b) On a, 

$$
\begin{array}{r c l} \Delta^ {[ 1 ]} a _ {n} & = & a _ {n + 1} - a _ {n} = n ^ {\alpha + 1} - n ^ {\alpha} \\ & = & \alpha n ^ {\alpha - 1} + \frac {1}{2} \alpha (\alpha - 1) n ^ {\alpha - 2} + \mathcal {O} _ {+ \infty} (n ^ {\alpha - 2}) \underset {+ \infty} {\sim} \alpha n ^ {\alpha - 1}. \end{array}
$$

Par ailleurs, 

$$
\begin{array}{r c l} \Delta^ {[ 2 ]} a _ {n} & = & \Delta^ {[ 1 ]} a _ {n + 1} - \Delta^ {[ 1 ]} a _ {n} \\ & = & \alpha (n + 1) ^ {\alpha - 1} + \frac {1}{2} \alpha (\alpha - 1) (n + 1) ^ {\alpha - 2} - \alpha n ^ {\alpha - 1} \\ & & - \frac {1}{2} \alpha (\alpha - 1) n ^ {\alpha - 2} + \mathcal {O} _ {+ \infty} (n ^ {\alpha - 2}) \end{array}
$$

car $(n + 1)^{\alpha -2}\underset {+\infty}{\sim}n^{\alpha -2}$ 

Or, d'après la question 3-a $(n + 1)^{\alpha - 1} = n^{\alpha - 1} + (\alpha - 1)n^{\alpha - 2} + \mathcal{O}_{+\infty}(n^{\alpha - 2})$ et $(n + 1)^{\alpha - 2} = n^{\alpha - 2} + \mathcal{O}_{+\infty}(n^{\alpha - 2})$ . On en déduit finalement que 

$$
\begin{array}{r c l} \Delta^ {[ 2 ]} a _ {n} & = & \alpha n ^ {\alpha - 1} + \alpha (\alpha - 1) n ^ {\alpha - 2} + \frac {1}{2} \alpha (\alpha - 1) n ^ {\alpha - 2} \\ & & - \alpha n ^ {\alpha - 1} - \alpha (\alpha - 1) n ^ {\alpha - 2} + \mathcal {O} _ {+ \infty} (n ^ {\alpha - 2}) \\ & = & \alpha (\alpha - 1) n ^ {\alpha - 2} + \mathcal {O} _ {+ \infty} (n ^ {\alpha - 2}) \underset {+ \infty} {\sim} \alpha (\alpha - 1) n ^ {\alpha - 2}. \end{array}
$$

c) On a vu que le calcul d'une approximation de la somme de la série $\sum_{n} n^{\pi} z^{n}$ pour $z = -0.999$ à partir des sommes partielles requérait le calcul d'un très grand nombre de termes car $n^{\pi} (-0.999)^{n}$ est une quantité qui tend très lentement vers 0. En utilisant la formule d'Euler-Abel, on améliore nettement la vitesse de convergence et le calcul d'une approximation de la somme de la série requiert beaucoup moins de termes à calculer. En effet, alors que $a_{n} \underset{+\infty}{\sim} n^{\alpha}$ on a $\Delta^{[1]} a_{n} \underset{+\infty}{\sim} \alpha n^{\alpha - 1}$ et $\Delta^{[2]} a_{n} \underset{+\infty}{\sim} \alpha (\alpha - 1) n^{\alpha - 2}$ . 

4 - a) Pour calculer le rayon de convergence de la série entière $\sum_{n} n z^{n}$ , on peut utiliser le critère de D'Alembert. On a $\lim_{n \to +\infty} \left| \frac{n+1}{n} \right| = 1$ ce qui indique que le rayon de convergence de la série $\sum_{n} n z^{n}$ est 1. 

Une série entière étant holomorphe sur son disque de convergence et la série entière $\sum_{n} z^{n}$ ayant pour rayon de convergence 1, on déduit du théorème 5.4 p. 249 que pour tout $z \in D(0,1)$ on a 

$$
\sum_ {n = 0} ^ {+ \infty} n z ^ {n} = \sum_ {n = 1} ^ {+ \infty} n z ^ {n} = z \sum_ {n = 1} ^ {+ \infty} n z ^ {n - 1} = z \sum_ {n = 1} ^ {+ \infty} (z ^ {n}) ^ {\prime} = z \left(\sum_ {n = 1} ^ {+ \infty} z ^ {n}\right) ^ {\prime} = z \left(\sum_ {n = 0} ^ {+ \infty} z ^ {n}\right) ^ {\prime}.
$$

Comme $\sum_{n=0}^{+\infty} z^n = \frac{1}{1-z}$ , on en déduit que $\sum_{n=0}^{+\infty} nz^n = z\left(\frac{1}{1-z}\right)' = \frac{z}{(1-z)^2}$ . 

b) Le rayon de convergence de la série entière $\sum_{n} n^{2} z^{n}$ est 1. Utilisons la formule d'Euler-Abel à l'ordre 1 pour calculer la somme $f$ de cette série. Pour tout $n \in \mathbb{N}$ , on a $\Delta^{[1]} a_{n} = (n + 1)^{2} - n^{2} = 2n + 1$ . On en déduit que pour tout $z \in D(0,1)$ , 

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ 1 ]} a _ {n} z ^ {n} = 2 \sum_ {n = 0} ^ {+ \infty} n z ^ {n} + \sum_ {n = 0} ^ {+ \infty} z ^ {n} = \frac {2 z}{(1 - z) ^ {2}} + \frac {1}{1 - z} = \frac {z (z + 1)}{(1 - z) ^ {3}}.
$$

c) Soit $P = \sum_{k=0}^{p-1} \alpha_k X^k$ un polynôme de $\mathbb{C}[X]$ de degré $p-1$ ( $p \in \mathbb{N}^*$ ). Pour déterminer le rayon de convergence $R$ de la série entière complexe $\sum_n P(n) z^n$ , utilisons le critère de D'Alembert. Comme $P$ est un polynôme de $\mathbb{C}[X]$ de degré $p-1$ , il admet exactement $p-1$ racines complexes comptées avec multiplicité et au plus $p-1$ racines réelles $^{(44)}$ . Pour tout entier $n$ supérieur à la valeur absolue de la racine réelle de $P$ ayant la plus grande valeur absolue, on a $P(n) \neq 0$ et 

$$
\left| \frac {P (n + 1)}{P (n)} \right| = \left| \frac {\sum_ {k = 0} ^ {p - 1} \alpha_ {k} (n + 1) ^ {k}}{\sum_ {k = 0} ^ {p - 1} \alpha_ {k} n ^ {k}} \right|.
$$

Or, 

$$
\sum_ {k = 0} ^ {p - 1} \alpha_ {k} (n + 1) ^ {k} \underset {n \to + \infty} {\sim} \alpha_ {p - 1} n ^ {p - 1} \quad \text { et } \quad \sum_ {k = 0} ^ {p - 1} \alpha_ {k} n ^ {k} \underset {n \to + \infty} {\sim} \alpha_ {p - 1} n ^ {p - 1}
$$

donc $\lim_{n\to +\infty}\left|\frac{P(n + 1)}{P(n)}\right| = 1$ . On en conclut que le rayon de convergence $R$ de la série entière complexe $\sum_{n}P(n)z^{n}$ vaut 1. 

d) Montrons en utilisant un raisonnement par récurrence que pour tout polynôme $P = \sum_{k=0}^{p-1} \alpha_k X^k$ de $\mathbb{C}[X]$ de degré $p-1$ ( $p \in \mathbb{N}^*$ ) on a $\Delta^{[p]} P(n) = 0$ pour tout $n \in \mathbb{N}$ . 

Pour $p = 1$ la relation est vraie : on a $P = \alpha_0$ donc pour tout $z \in \mathbb{C}$ , on a $\Delta^{[1]}P(n) = P(n + 1) - P(n) = \alpha_0 - \alpha_0 = 0$ . Supposons, c'est notre hypothèse de récurrence, que pour tout polynôme $P$ de $\mathbb{C}[X]$ de degré $p - 1$ fixé ( $p \in \mathbb{N}^*$ ) on a $\Delta^{[p]}P(n) = 0$ pour tout $n \in \mathbb{N}$ et montrons que pour tout polynôme $Q = \sum_{k=0}^{p} \alpha_k X^k$ de $\mathbb{C}[X]$ de degré $p$ on a $\Delta^{[p+1]}Q(n) = 0$ pour tout $n \in \mathbb{N}$ . On a $Q = Q_1 + \alpha_p X^p$ où $Q_1$ est le polynôme de $\mathbb{C}[X]$ de degré $p - 1$ donné par $Q_1 = \sum_{k=0}^{p-1} \alpha_k X^k$ . On en déduit que pour tout $m \in \mathbb{N}$ , on a 

$$
\begin{array}{r c l} \Delta^ {[ p + 1 ]} Q (m) & = & \Delta^ {[ p ]} Q (m + 1) - \Delta^ {[ p ]} Q (m) \\ & = & \Delta^ {[ p ]} (Q _ {1} (m + 1) + \alpha_ {p} (m + 1) ^ {p}) - \Delta^ {[ p ]} (Q _ {1} (m) + \alpha_ {p} m ^ {p}) \\ & = & \Delta^ {[ p ]} Q _ {1} (m + 1) - \Delta^ {[ p ]} Q _ {1} (m) + \alpha_ {p} \Delta^ {[ p ]} (m + 1) ^ {p} - \alpha_ {p} \Delta^ {[ p ]} m ^ {p}. \end{array}
$$

Comme $Q_{1}$ est de degré $p - 1$ , d'après l'hypothèse de récurrence $\Delta^{[p]}Q_{1}(m) = 0$ et $\Delta^{[p]}Q_{1}(m + 1) = 0$ . On en déduit que 

$$
\Delta^ {[ p + 1 ]} Q (m) = \alpha_ {p} \Delta^ {[ p ]} (m + 1) ^ {p} - \alpha_ {p} \Delta^ {[ p ]} m ^ {p} = \alpha_ {p} \Delta^ {[ p ]} ((m + 1) ^ {p} - m ^ {p}).
$$

Or, la formule du binôme de Newton donne 

$$
(m + 1) ^ {p} - m ^ {p} = \sum_ {k = 0} ^ {p} \mathcal {C} _ {p} ^ {k} m ^ {k} - m ^ {p} = \sum_ {k = 0} ^ {p - 1} \mathcal {C} _ {p} ^ {k} m ^ {k} = Q _ {2} (m)
$$

où $Q_2 = \sum_{k=0}^{p-1} \mathcal{C}_p^k X^k$ est un polynôme de $\mathbb{R}[X]$ de degré $p-1$ . On a donc d'après l'hypothèse de récurrence $\Delta^{[p]} Q_2(m) = 0$ et on en conclut que $\Delta^{[p+1]} Q(m) = 0$ . On a donc établi que pour tout polynôme $P$ de $\mathbb{C}[X]$ de degré $p-1 (p \in \mathbb{N}^*)$ on a $\Delta^{[p]} P(n) = 0$ pour tout $n \in \mathbb{N}$ . 

e) Pour $p \in \mathbb{N}^*$ fixé, en appliquant la formule d'Euler-Abel à l'ordre $p$ à la série entière $\sum_n P(n)z^n$ où $P$ est un polynôme de $\mathbb{C}[X]$ de degré $p - 1$ , on obtient pour tout $z \in D(0,1)$ 

$$
\sum_ {n = 0} ^ {+ \infty} P (n) z ^ {n} = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} P (0) \frac {z ^ {k}}{(1 - z) ^ {k + 1}} + \frac {z ^ {p}}{(1 - z) ^ {p}} \sum_ {n = 0} ^ {+ \infty} \Delta^ {[ p ]} P (n) z ^ {n}.
$$

D'après la question précédente, comme $P$ est un polynôme de $\mathbb{C}[X]$ de degré $p - 1$ on a $\Delta^{[p]}P(n) = 0$ pour tout $n \in \mathbb{N}$ . On en déduit que pour tout $z \in D(0,1)$ on a 

$$
\sum_ {n = 0} ^ {+ \infty} P (n) z ^ {n} = \sum_ {k = 0} ^ {p - 1} \Delta^ {[ k ]} P (0) \frac {z ^ {k}}{(1 - z) ^ {k + 1}}.\tag{18}
$$

f) Pour implémenter sous MAPLE un algorithme mettant en œuvre la formule d'Euler-Abel pour calculer la somme d'une série entière de la forme $\sum_{n} P(n) z^{n}$ où $P$ désigne un polynôme de $\mathbb{C}[X]$ , il convient dans un premier temps d'expliciter la relation permettant de calculer $\Delta^{[k]} P(0)$ . On montre par récurrence que pour tout $k \in \mathbb{N}$ , 

$$
\Delta^ {[ k ]} P (0) = \sum_ {i = 0} ^ {k} (- 1) ^ {i} \mathcal {C} _ {k} ^ {i} \Delta^ {[ 0 ]} P (k - i) = \sum_ {i = 0} ^ {k} (- 1) ^ {i} \mathcal {C} _ {k} ^ {i} P (k - i).
$$

La programmation avec MAPLE de la formule d'Euler-Abel pour calculer la somme de la série $\sum_{n} P(n) z^{n}$ est alors la suivante. 

$$
\begin{array}{r l} & > \mathrm {P:=z - > z^ {\wedge} 6 + 1: p:=degree(P(z),z) + 1:} \\ & > \text {Delta:=k- > add((-1)^ {\wedge} i*binomial(k,i)*P(k - i),i = 0..k):} \\ & > \mathrm {f:=z - > simplify(add(Delta(k)* z ^ {\wedge} k / (1 - z) ^ {\wedge} (k + 1),k = 0..p - 1)) : f(z);} \\ & \quad - \frac {1 + 2 z ^ {6} - 5 z + 7 2 z ^ {2} + 2 8 2 z ^ {3} + 3 1 7 z ^ {4} + 5 1 z ^ {5}}{(- 1 + z) ^ {7}} \end{array}
$$

Bien entendu cette formule d'Euler-Abel est connue des concepteurs de MAPLE et on obtient le même résultat directement avec la commande sum : 

> sum(P(n)*z^n,n=0..infinity); 

$$
- \frac {1 + 2 z ^ {6} - 5 z + 7 2 z ^ {2} + 2 8 2 z ^ {3} + 3 1 7 z ^ {4} + 5 1 z ^ {5}}{(- 1 + z) ^ {7}}
$$

On sera attentif au fait que la relation (18) n'a de sens que pour $z \in D(0,1)$ même si l'expression $\sum_{k=0}^{p-1} \Delta^{[k]} P(0) \frac{z^k}{(1-z)^{k+1}}$ est définie pour tout $z \neq 1$ . 

## Séries de Fourier

En analyse, les séries de Fourier sont un outil essentiel pour l'étude des fonctions périodiques. Elles sont également largement utilisées dans de nombreux domaines pour l'étude de signaux périodiques et interviennent par exemple en filtrage numérique, en synthèse sonore ou en traitement d'images. On fait habituellement remonter l'origine des séries de Fourier à l'ouvrage de Joseph Fourier Théorie analytique de la chaleur paru en 1822 où est exposée l'utilisation formelle de sommes trigonométriques infinies pour la résolution de l'équation de la chaleur. À cette époque toutefois, les notions d'intégration ou de continuité ainsi que les problèmes de convergence des séries de Fourier ne sont pas clairement maîtrisés et les séries de Fourier vont se trouver au cœur du développement de l'analyse au 19 $^{e}$ siècle. 

## 6.1 Séries trigonométriques

## 6.1.1 Convergence d'une série trigonométrique

DÉFINITION 6.1 On appelle série trigonométrique réelle toute série d'applications de terme général 

$$
f _ {n}: x \in \mathbb {R} \longmapsto a _ {n} \cos (n x) + b _ {n} \sin (n x)
$$

où $(a_{n})_{n}$ et $(b_{n})_{n}$ désignent deux suites numériques réelles. 

Une application de la forme $x \in \mathbb{R} \mapsto \sum_{k=0}^{n} a_k \cos(kx) + b_k \sin(kx)$ , où $(a_k)_{k \in \{0, \ldots, n\}}$ et $(b_k)_{k \in \{0, \ldots, n\}}$ désignent des réels, porte le nom de polynôme trigonométrique. Les sommes partielles associées à une série trigonométrique sont donc des polynômes trigonométriques. 

PROPOSITION 6.1 Si les séries numériques $\sum_{n} a_{n}$ et $\sum_{n} b_{n}$ convergent absolument alors la série trigonométrique dont le terme général est $f_{n}: x \mapsto a_{n} \cos(nx) + b_{n} \sin(nx)$ converge normalement (et par conséquent simplement, absolument et uniformément) sur $\mathbb{R}$ . 

Démonstration Les fonctions sinus et cosinus étant majorées par 1 et minorées par -1, pour tout $n \in \mathbb{N}$ et tout $x \in \mathbb{R}$ on a 

$$
\left| a _ {n} \cos (n x) + b _ {n} \sin (n x) \right| \leqslant \left| a _ {n} \right| | \cos (n x) | + \left| b _ {n} \right| | \sin (n x) | \leqslant \left| a _ {n} \right| + \left| b _ {n} \right|.
$$

On en déduit que $\sup_{x\in\mathbb{R}}|a_n\cos(nx)+b_n\sin(nx)|\leqslant|a_n|+|b_n|$ . Si les séries numériques $\sum_n a_n$ et $\sum_n b_n$ convergent absolument alors la série de terme général $\sum_n |a_n|+|b_n|$ converge. D'après les critères de convergence pour les séries à termes positifs $^{(1)}$ , la série de terme général $\sup_{x\in\mathbb{R}}|a_n\cos(nx)+b_n\sin(nx)|$ converge. Par définition, cela signifie que la série $\sum_n a_n\cos(nx)+b_n\sin(nx)$ converge normalement sur $\mathbb{R}$ . 

PROPOSITION 6.2 (Règle d'Abel pour les séries trigonométriques)
Soient $(a_n)_n$ et $(b_n)_n$ deux suites de nombres réels positifs, décroissantes et convergeant vers 0. La série trigonométrique de terme général $f_n: x \mapsto a_n \cos(nx) + b_n \sin(nx)$ ,
- converge simplement sur $\mathbb{R} \setminus 2\pi\mathbb{Z}$ ;
- converge uniformément sur tout intervalle $[2k\pi + \alpha, 2(k+1)\pi - \alpha]$ où $k \in \mathbb{Z}$ et $\alpha \in]0, \pi[$ . 

Démonstration Ce résultat se démontre en appliquant le théorème d'Abel pour les séries numériques (théorème 1.4 p. 46) et le théorème d'Abel uniforme pour les séries de fonctions (théorème 3.6 p. 133) à la série trigonométrique $\sum_{n} a_{n} \cos(nx) + b_{n} \sin(nx)$ . Le détail de la justification se situe à la p. 48 pour la première partie du théorème et à la p. 133 pour la seconde. 

## 6.1.2 Propriétés de la somme d'une série trigonométrique

On dit qu'une application définie sur un sous-ensemble $D$ de $\mathbb{R}$ est $2\pi$ -périodique si : 

$$
\forall x \in D \quad (x + 2 \pi \in D \quad \text { et } \quad f (x + 2 \pi) = f (x)).
$$

La période d'une telle application peut être inférieure à $2\pi$ ; c'est le cas par exemple de l'application $x \in R \mapsto \cos(2x)$ qui est $2\pi$ -périodique et qui admet pour période fondamentale $\pi$ . 

PROPOSITION 6.3 La somme d'une série trigonométrique est une application $2\pi$ -périodique. 

Démonstration Soit $\sum_{n} a_{n} \cos(nx) + b_{n} \sin(nx)$ une série trigonométrique qui converge en $x_{0} \in \mathbb{R}$ . Pour tout $n \in \mathbb{N}^{*}$ , on a 

et 

$$
\begin{array}{l} \cos (n (x _ {0} + 2 \pi)) = \cos (n x _ {0} + 2 \pi n) = \cos (n x _ {0}) \\ \sin (n (x _ {0} + 2 \pi)) = \sin (n x _ {0} + 2 \pi n) = \sin (n x _ {0}). \end{array}
$$

Ces relations sont encore valables si $n = 0$ . On en déduit que les deux séries $\sum_{n} a_{n} \cos(nx_{0}) + b_{n} \sin(nx_{0})$ et $\sum_{n} a_{n} \cos(n(x_{0} + 2\pi)) + b_{n} \sin(n(x_{0} + 2\pi))$ sont égales. Elles ont donc même somme. 

Une conséquence de la proposition 6.3 est qu'en pratique on peut se contenter d'étudier une série trigonométrique sur un intervalle de période, par exemple sur $[0, 2\pi]$ . 

PROPOSITION 6.4 Si une série trigonométrique converge uniformément sur un intervalle ouvert I alors sa somme est une application continue sur I. 

Démonstration L'application $f_n: x \in \mathbb{R} \mapsto a_n \cos(nx) + b_n \sin(nx)$ est continue quel que soit $n \in \mathbb{N}$ . S'il y a convergence uniforme de la série $\sum_n f_n$ sur un intervalle $I$ de $\mathbb{R}$ , la somme de cette série est, d'après le théorème 3.7 p. 135, continue sur $I$ . 

PROPOSITION 6.5 Soit $\sum_{n} f_{n}$ une série trigonométrique qui converge sur un intervalle ouvert $I$ de $\mathbb{R}$ et soit $\phi$ sa somme. Si la série trigonométrique $\sum_{n} f_{n}^{\prime}$ converge uniformément sur $I$ alors $\phi$ est dérivable sur $I$ et $\phi^{\prime}$ est la somme de la série $\sum_{n} f_{n}^{\prime}$ 

Démonstration Soit $\sum_{n} f_{n}$ une série trigonométrique de terme général $f_{n}: x \in \mathbb{R} \mapsto a_{n} \cos(nx) + b_{n} \sin(nx)$ . Pour tout $n \in \mathbb{N}$ , l'application $f_{n}$ est dérivable sur $\mathbb{R}$ et la série $\sum_{n} f_{n}'$ est une série trigonométrique. Si $\sum_{n} f_{n}$ converge simplement sur un intervalle $I$ et que la série $\sum_{n} f_{n}'$ converge uniformément sur $I$ alors il résulte du théorème 3.9 p. 139 que l'application $\phi$ , somme de la série $\sum_{n} f_{n}$ , est dérivable sur $I$ et que $\phi' = \psi$ où $\psi$ est la somme de la série $\sum_{n} f_{n}'$ . 

Dans l'énoncé des propositions 6.4 et 6.5, l'hypothèse de convergence uniforme de la série est une condition suffisante pour que la propriété indiquée soit vraie. Cette condition n'est toutefois pas nécessaire mais dans les cas où la convergence uniforme n'a pas lieu une étude spécifique doit être menée pour établir si la propriété est vraie ou pas. 

## Liens entre somme d'une série trigonométrique et coefficients de la série

Soit $\sum_{n} f_{n}$ une série trigonométrique de terme général $f_{n}: x \mapsto a_{n} \cos(nx) + b_{n} \sin(nx)$ , convergeant uniformément sur l'intervalle $[0, 2\pi]$ . D'après les propositions 6.3 et 6.4, la somme $\phi$ de cette série trigonométrique est une application continue sur $\mathbb{R}$ et $2\pi$ -périodique. Nous allons montrer que les coefficients $a_{n}$ et $b_{n}$ de la série trigonométrique $\sum_{n} f_{n}$ sont liés à $\phi$ de la série par des relations très simples. 

Pour tout $p \in \mathbb{N}$ , la série de terme général $g_n: x \in \mathbb{R} \mapsto f_n(x) \cos(px$ converge uniformément sur $\mathbb{R}$ et a pour somme l'application $\psi: x \in \mathbb{R} \mapsto \phi(x) \cos(px$ . En effet pour tout $n \in \mathbb{N}$ , on a 

$$
\begin{array}{r c l} \sup _ {x \in \mathbb {R}} \Big | \psi (x) - \sum_ {k = 0} ^ {n} g _ {k} (x) \Big | & = & \sup _ {x \in [ 0, 2 \pi ]} \Big | \underbrace {\cos (p x)} _ {\leqslant 1} \left(\phi (x) - \sum_ {k = 0} ^ {n} f _ {k} (x)\right) \Big | \\ & \leqslant & \sup _ {x \in [ 0, 2 \pi ]} \Big | \phi (x) - \sum_ {k = 0} ^ {n} f _ {k} (x) \Big |, \end{array}
$$

donc la convergence uniforme sur $[0, 2\pi]$ de la série $\sum_{n} f_{n}$ implique la convergence uniforme sur $[0, 2\pi]$ de la série $\sum_{n} g_{n}$ . Par un argument analogue, on montre que pour tout $p \in \mathbb{N}$ , la série de terme général $x \in \mathbb{R} \mapsto f_{n}(x)\sin(px$ converge uniformément sur $\mathbb{R}$ et a pour somme $x \in \mathbb{R} \mapsto \phi(x)\sin(px$ . 

Le théorème 3.8 p. 136 indique que l'on peut échanger l'ordre dans lequel sont effectuées la sommation et l'intégration : pour tout $p \in \mathbb{N}$ , on a 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} \phi (x) \cos (p x) \mathrm{d} x = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {2 \pi} f _ {n} (x) \cos (p x) \mathrm{d} x} \\ & {\qquad = \sum_ {n = 0} ^ {+ \infty} \left(a _ {n} \int_ {0} ^ {2 \pi} \cos (n x) \cos (p x) \mathrm{d} x + b _ {n} \int_ {0} ^ {2 \pi} \sin (n x) \cos (p x) \mathrm{d} x\right)} \end{array}
$$

et 

$$
\begin{array}{l} \int_ {0} ^ {2 \pi} \phi (x) \sin (p x) \mathrm{d} x = \sum_ {n = 0} ^ {+ \infty} \int_ {0} ^ {2 \pi} f _ {n} (x) \sin (p x) \mathrm{d} x \\ = \sum_ {n = 0} ^ {+ \infty} \left(a _ {n} \int_ {0} ^ {2 \pi} \cos (n x) \sin (p x) \mathrm{d} x + b _ {n} \int_ {0} ^ {2 \pi} \sin (n x) \sin (p x) \mathrm{d} x\right). \end{array}
$$

De la relation $^{(2)}$ $\cos(nx)\cos(px)=\frac{1}{2}(\cos((n-p)x)+\cos((n+p)x))$ , on déduit que : 

$$
\begin{array}{r c l} \int_ {0} ^ {2 \pi} \cos (n x) \cos (p x) \mathrm{d} x & = & \frac {1}{2} \int_ {0} ^ {2 \pi} \cos ((n - p) x) \mathrm{d} x + \frac {1}{2} \int_ {0} ^ {2 \pi} \cos ((n + p) x) \mathrm{d} x \\ & = & \left\{ \begin{array}{l l} 0 & \text {si} n \neq p \\ \pi & \text {si} n = p \text {avec} n \neq 0 \\ 2 \pi & \text {si} n = p = 0 \end{array} . \right. \end{array}
$$

On a aussi 

$$
\begin{array}{r c l} \int_ {0} ^ {2 \pi} \sin (n x) \cos (p x) \mathrm{d} x & = & \frac {1}{2} \int_ {0} ^ {2 \pi} \sin ((n - p) x) \mathrm{d} x + \frac {1}{2} \int_ {0} ^ {2 \pi} \sin ((n + p) x) \mathrm{d} x \\ & = & 0 \end{array}
$$

et 

$$
\begin{array}{r c l} \int_ {0} ^ {2 \pi} \sin (n x) \sin (p x) \mathrm{d} x & = & \frac {1}{2} \int_ {0} ^ {2 \pi} \cos ((n - p) x) \mathrm{d} x - \frac {1}{2} \int_ {0} ^ {2 \pi} \cos ((n + p) x) \mathrm{d} x \\ & = & \left\{ \begin{array}{l l} 0 & \text {si} n \neq p \\ \pi & \text {si} n = p \text {avec} n \neq 0 \\ 0 & \text {si} n = p = 0 \end{array} . \right. \end{array}
$$

Ainsi, pour tout $p \in \mathbb{N}$ on a : 

et 

$$
\begin{array}{r l} & {\int_ {0} ^ {2 \pi} \phi (x) \cos (p x) \mathrm{d} x = \left\{ \begin{array}{l l} 2 \pi a _ {0} & \text {si} p = 0 \\ \pi a _ {p} & \text {si} p \neq 0 \end{array} \right.} \\ {\mathrm{t}} & {\int_ {0} ^ {2 \pi} \phi (x) \sin (p x) \mathrm{d} x = \pi b _ {p}.} \end{array}
$$

On en déduit que lorsqu'une série trigonométrique $\sum_{n} a_{n} \cos(nx) + b_{n} \sin(nx)$ converge uniformément sur $[0, 2\pi]$ , les coefficients de la série et la somme $\phi$ de cette série sont liés par les relations : 

$$
\begin{array}{r c l} a _ {0} & = & \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \phi (x) \mathrm{d} x, \\ a _ {p} & = & \frac {1}{\pi} \int_ {0} ^ {2 \pi} \phi (x) \cos (p x) \mathrm{d} x \qquad \text {pour tout} p \in \mathbb {N} ^ {*} \\ b _ {p} & = & \frac {1}{\pi} \int_ {0} ^ {2 \pi} \phi (x) \sin (p x) \mathrm{d} x \qquad \text {pour tout} p \in \mathbb {N}. \end{array}\tag{1).}
$$

et 

(2) 

On pourra retenir les formules suivantes. 

LEMME 6.1 Quels que soient les entiers naturels $n$ et $p$ on a 

$$
\int_ {0} ^ {2 \pi} \cos (n x) ^ {\prime} \cos (p x) \mathrm{d} x = \left\{ \begin{array}{l l} 0 & s i n \neq p \\ \pi & s i n = p a v e c n \neq 0 \\ 0 & s i n = p = 0 \end{array} \right.
$$

$$
\int_ {0} ^ {2 \pi} \sin (n x) \sin (p x) \mathrm{d} x = \left\{ \begin{array}{l l} 0 & s i n \neq p \\ \pi & s i n = p a v e c n \neq 0 \\ 0 & s i n = p = 0 \end{array} \right.
$$

$$
\int_ {0} ^ {2 \pi} \sin (n x) \cos (p x) \mathrm{d} x = 0
$$

## 6.2 Décomposition en série de Fourier

## 6.2.1 Coefficients de Fourier

La décomposition d'une fonction $f$ en série de Fourier consiste à trouver une série trigonométrique dont $f$ est la somme. Il résulte des propriétés des séries trigonométriques que seule une fonction $2\pi$ -périodique peut être la somme d'une série trigonométrique (voir la proposition 6.3). Par ailleurs, les coefficients d'une série trigonométrique qui converge uniformément sur R sont liés à la somme de cette série par les relations (1) et (2) p. 305. Ces considérations motivent la définition suivante. 

## DÉFINITION 6.2 (Série de Fourier)

Soit $f$ une application définie sur $\mathbb{R}$ , $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ . 

✗ On appelle coefficients de Fourier de f les réels $^{(3)}$ 

$$
a _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \mathrm{d} x,\tag{3}
$$

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \cos (n x) \mathrm{d} x \quad p o u r t o u t n \in \mathbb {N} ^ {*}\tag{4}
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \sin (n x) d x \quad \text { pour   tout } n \in \mathbb {N}.\tag{5}
$$

✗ On appelle série de Fourier de f la série trigonométrique de terme général 

$$
x \in \mathbb {R} \mapsto a _ {n} \cos (n x) + b _ {n} \sin (n x).
$$

## Exemples

1. Considérons l'application $f: x \in \mathbb{R} \mapsto \cos^{4}\left(\frac{1}{2}x\right)$ . Cette application est continue sur $\mathbb{R}$ et $2\pi$ -périodique. Pour calculer ses coefficients de Fourier, on peut lineariser $^{(4)}$ $\cos^{4}\left(\frac{1}{2}x\right)$ . Pour tout réel $\theta$ , on a $\cos^{4}(\theta) = \frac{1}{8} (\cos(4\theta) + 4\cos(2\theta) + 3)$ ; donc pour tout réel $x$ , on a $f(x) = \frac{1}{8} (\cos(2x) + 4\cos(x) + 3)$ . On en déduit que : 

$$
a _ {0} = \frac {1}{8} \left(3 + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 x) d x + \frac {2}{\pi} \int_ {0} ^ {2 \pi} \cos (x) d x\right) = \frac {3}{8}.
$$

De plus, pour tout $n \in \mathbb{N}^*$ on a : 

$$
\begin{array}{r l} a _ {n} = \frac {1}{8} \Big (\frac {3}{\pi} \int_ {0} ^ {2 \pi} \cos (n x) \mathrm{d} x + \frac {1}{\pi} \int_ {0} ^ {2 \pi} \cos (2 x) \cos (n x) \mathrm{d} x \\ & \quad + \frac {4}{\pi} \int_ {0} ^ {2 \pi} \cos (x) \cos (n x) \mathrm{d} x \Big). \end{array}
$$

On déduit du lemme 6.1 que $a_{n}$ est nul si $n \geqslant 3$ et que $a_{1} = \frac{1}{2}$ , $a_{2} = \frac{1}{8}$ . De même, le lemme 6.1 indique que $b_{n}$ est nul quel que soit $n \in \mathbb{N}$ . Finalement, la série de Fourier de $f$ est $\frac{3}{8} + \frac{1}{2} \cos(x) + \frac{1}{8} \cos(2x)$ , expression que nous avions obtenue par la linéarisation $^{(5)}$ . On remarque que f est égale sur R à sa série de Fourier. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/ac8058381a09dc7595f9b223dbd752e56d53f0e2aee209bfdfdbe2c20142f984.jpg)



Fig. 1 Représentation graphique des fonctions $2\pi$ -périodiques $x \mapsto \cos(\frac{1}{2}x)^4$ (à gauche) et $x \in [0, 2\pi[\mapsto \pi - x$ (à droite).


2. Considérons l'application $2\pi$ -périodique $f$ qui en restriction à l'intervalle $[0, 2\pi[$ est $x \mapsto \pi - x$ . On a $a_0 = 0$ et en effectuant le changement de variable $y = \pi - x$ , on obtient pour tout $n \in \mathbb{N}^*$ : 

$$
\begin{array}{r c l} {a _ {n}} & {=} & { \frac {1}{\pi} \int_ {0} ^ {2 \pi} (\pi - x) \cos (n x) \mathrm{d} x = -  \frac {1}{\pi} \int_ {- \pi} ^ {\pi} y \cos (n y - n \pi) \mathrm{d} y} \\ & {=} & { \frac {1}{\pi} (- 1) ^ {n + 1} \int_ {- \pi} ^ {\pi} y \cos (n y) \mathrm{d} y.} \end{array}
$$

Comme la fonction $x \mapsto x \cos(nx)$ est impaire, on a $a_n = 0$ . Pour tout $n \in \mathbb{N}^*$ , on obtient en intégrant par parties : 

$$
\begin{array}{r c l} b _ {n} & = & \frac {1}{\pi} \int_ {0} ^ {2 \pi} (\pi - x) \sin (n x) \mathrm{d} x \\ & = & - \frac {1}{\pi} \left[ (\pi - x) \frac {\cos (n x)}{n} \right] _ {0} ^ {2 \pi} - \frac {1}{n \pi} \int_ {0} ^ {2 \pi} \cos (n x) \mathrm{d} x = \frac {2}{n}. \end{array}
$$

La série de Fourier de $f$ est donc $\sum_{n\geqslant 1}\frac{2}{n}\sin (nx)$ . La règle d'Abel pour les séries trigonométriques (voir la proposition 6.2) permet de conclure à la convergence simple de la série de Fourier de $f$ sur $\mathbb{R} \setminus 2\pi \mathbb{Z}$ . Il y a en fait convergence simple sur $\mathbb{R}$ car si $x\in 2\pi \mathbb{Z}$ , la série de Fourier de $f$ est la série nulle. Comme $f(x) = \pi$ pour $x\in 2\pi \mathbb{Z}$ , on pourra noter qu'en $x\in 2\pi \mathbb{Z}$ la série de Fourier de $f$ ne converge pas vers $f(x)$ . 

FOURIER, Joseph (1768, Auxerre - 1830, Paris). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/097f137de08b61eb23061fadb3b27220d53a5a0056101602231e15864ecbbaad.jpg)


Joseph Fourier se montra durant la Révolution un révolutionnaire actif, animateur du comité local révolutionnaire d'Auxerre. En 1794, il fut de la première promotion de l'École Normale Supérieure. Il fit partie en 1798 de l'expédition napoléonienne en Égypte. Fourier y séjourna jusqu'en 1801 où il mena des travaux scientifiques, historiques, administratifs et diplomatiques. À son retour en France, il fut nommé préfet du département de l'Isère. C'est à Grenoble que Fourier réalisée l'essentiel de ses travaux scientifiques consacrés à l'étude de l'évolution de la température d'un corps au cours du temps. 

En 1808, il fut nommé baron par Napoléon et en 1817 il fut élu à l'Académie des Sciences $^{(6)}$ dont il devint le secrétaire perpétuel pour les sciences mathématiques. 

## Exercice 6.1 Calculer la série de Fourier de la fonction $x \mapsto |\sin(x/2)|$ .

Les exemples précédents permettent de faire les constatations suivantes. La série de Fourier associée à une fonction $f$ donnée n'est pas nécessairement convergente sur l'ensemble de définition de $f$ . Par ailleurs, même si cette série converge, sa somme n'est pas nécessairement la fonction $f$ . 

Sans préjuger de la somme de la série de Fourier associée à une fonction $f$ nous écrirons : 

$$
\mathcal {S} _ {F} (f) (x) = \sum_ {n = 0} ^ {+ \infty} a _ {n} \cos (n x) + b _ {n} \sin (n x).
$$

Les conditions de convergence d'une série de Fourier selon la régularité de l'application f seront étudiées à la section 6.2.3. 

## Remarques

1. On peut étendre la définition des coefficients de Fourier donnée par les relations de la définition 6.2 au cas où $f$ est localement Riemann-intégrable $^{(7)}$ sur $[0, 2\pi]$ et admet une intégrale généralisée absolument convergente sur $[0, 2\pi]$ . Dans ce cas, pour tout entier naturel $n$ , les intégrales $\int_{0}^{2\pi} f(x) \cos(nx) \, dx$ et $\int_{0}^{2\pi} f(x) \sin(nx) \, dx$ sont des intégrales généralisées absolument convergentes. 

2. Il résulte des propriétés de l'intégrale de Riemann $^{(8)}$ que les coefficients de Fourier d'une fonction f ne sont pas modifiés si on modifie les valeurs de la fonction f un nombre fini de points. 

Il existe une variante dans la façon de définir la série de Fourier d'une fonction $f$ 2π-périodique et Riemann-intégrable sur [0, 2π] qui consiste à poser pour tout $n \in \mathbb{N}$ 

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \cos (n x) \mathrm{d} x, \qquad b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \sin (n x) \mathrm{d} x,
$$

et 

$$
\mathcal {S} _ {F} (f) (x) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {+ \infty} a _ {n} \cos (n x) + b _ {n} \sin (n x).
$$

Seule la valeur du coefficient $a_{0}$ diffère entre ces deux approches ; l'expression de la série de Fourier associée à la fonction f reste inchangée. 

## Écriture complexe d'une série de Fourier

En utilisant les formules d'Euler $^{(9)}$ , on peut représenter la série de Fourier d'une fonction réelle de la variable réelle sous forme complexe. Considérons une application $f$ de $\mathbb{R}$ dans $\mathbb{R}$ , $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ dont la série de Fourier est la série trigonométrique $\sum_{n} f_{n}$ de terme général $f_{n}: x \in \mathbb{R} \mapsto a_{n} \cos(nx) + b_{n} \sin(nx)$ . Les formules d'Euler permettent d'écrire pour tout $x \in \mathbb{R}$ et tout $n \in \mathbb{N}$ , 

$$
\begin{array}{r c l} {f _ {n} (x)} & = & {\frac {1}{2} a _ {n} \left(\mathrm{e} ^ {\mathrm{i} n x} + \mathrm{e} ^ {- \mathrm{i} n x}\right) + \frac {1}{2 \mathrm{i}} b _ {n} \left(\mathrm{e} ^ {\mathrm{i} n x} - \mathrm{e} ^ {- \mathrm{i} n x}\right)} \\ & = & {\frac {1}{2} (a _ {n} - \mathrm{i} b _ {n}) \mathrm{e} ^ {\mathrm{i} n x} + \frac {1}{2} (a _ {n} + \mathrm{i} b _ {n}) \mathrm{e} ^ {- \mathrm{i} n x}.} \end{array}
$$

La série de Fourier de $f$ s'écrit donc sous la forme $\sum_{k \in \mathbb{Z}} c_k e^{ikx}$ où on a posé pour $k \in \mathbb{Z}$ , 

$$
\left\{ \begin{array}{l c l l} c _ {k} & = & \frac {1}{2} (a _ {k} - \mathrm{i} b _ {k}) & \quad \text {si} k > 0 \\ c _ {0} & = & a _ {0} \\ c _ {k} & = & \frac {1}{2} (a _ {- k} + \mathrm{i} b _ {- k}) & \quad \text {si} k <   0 \end{array} \right.
$$

Pour tout $n \in \mathbb{N}$ , les coefficients de Fourier réels $a_{n}$ et $b_{n}$ de $f$ sont donnés par les relations (3), (4) et (5) p. 306. On déduit de ces relations, l'expression des coefficients de Fourier complexes de $f$ ; pour tout $k \in \mathbb{N}^{*}$ , on a $^{(10)}$ 

$$
c _ {k} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) (\cos (k x) - \mathrm{i} \sin (k x)) \mathrm{d} x = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \mathrm{e} ^ {- \mathrm{i} k x} \mathrm{d} x;
$$

pour $k = 0$ , on a 

$$
c _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \mathrm{d} x
$$

et pour $k \in \mathbb{Z} \setminus \mathbb{N}$ on a 

$$
\begin{array}{r c l} {c _ {k}} & {=} & {\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \left(\cos (- k x) + \mathrm{i} \sin (- k x)\right) \mathrm{d} x} \\ & {=} & {\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \left(\cos (k x) - \mathrm{i} \sin (k x)\right) \mathrm{d} x   =   \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x) \mathrm{e} ^ {- \mathrm{i} k x} \mathrm{d} x.} \end{array}
$$

On remarquera que ces trois expressions des coefficients $c_k$ pour $k > 0, k = 0$ et $k < 0$ prennent une même forme : 

$$
\boxed {\forall k \in \mathbb {Z} \qquad c _ {k} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (x)   \mathrm{e} ^ {- \mathrm{i} k x}   \mathrm{d} x.}
$$

La série de Fourier associée à une application $f$ définie sur $\mathbb{R}$ , $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ s'écrit sous la forme complexe 

$$
\sum_ {k \in \mathbb {Z}} c _ {k} \mathrm{e} ^ {\mathrm{i} k x}.
$$

Dans la manipulation des séries de Fourier données sous forme complexe, on sera attentif au fait que la sommation est effectuée sur les entiers relatifs et non pas sur les entiers naturels comme cela a été le cas jusqu'à présent. La série de Fourier donnée sous forme complexe $\sum_{k\in\mathbb{Z}}c_k\mathrm{e}^{\mathrm{i}kx}$ converge si la suite $(S_n)_n$ des sommes partielles de terme général $S_n = \sum_{k=-n}^{n}c_k\mathrm{e}^{\mathrm{i}kx}$ converge. 

LEMME 6.2 (Formule de Dirichlet)  
Soit $f$ une application définie sur $\mathbb{R}$ , $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ . La suite des sommes partielles $(S_n)_n$ associée à la série de Fourier de $f$ vérifie pour tous $n \in \mathbb{N}$ et $x \in \mathbb{R}$ 

$$
S _ {n} (x) = \frac {1}{2 \pi} \int_ {0} ^ {\pi} \frac {\sin ((2 n + 1) \frac {t}{2})}{\sin (\frac {t}{2})} \left(f (x + t) + f (x - t)\right) \mathrm{d} t.
$$

Démonstration $\triangleq$ Commençons par établir le résultat préliminaire suivant : pour tout $t\in\mathbb{R}\setminus2\pi\mathbb{Z}$ et $n\in\mathbb{N}$ , on a 

$$
\boxed {\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos (k t) = \frac {\sin ((2 n + 1) \frac {t}{2})}{2 \sin (\frac {t}{2})}.}\tag{6}
$$

D'après les formules d'Euler $^{(11)}$ on a : $\cos(kt) = \frac{1}{2}(e^{ikt} + e^{-ikt})$ ; par conséquent, en utilisant les propriétés des progressions géométriques, on obtient : 

$$
\sum_ {k = 1} ^ {n} \cos (k t) = \frac {1}{2} \sum_ {k = 1} ^ {n} \mathrm{e} ^ {\mathrm{i} k t} + \frac {1}{2} \sum_ {k = 1} ^ {n} \mathrm{e} ^ {- \mathrm{i} k t} = \frac {\mathrm{e} ^ {\mathrm{i} t}}{2} \frac {1 - \mathrm{e} ^ {\mathrm{i} n t}}{1 - \mathrm{e} ^ {\mathrm{i} t}} + \frac {\mathrm{e} ^ {- \mathrm{i} t}}{2} \frac {1 - \mathrm{e} ^ {- \mathrm{i} n t}}{1 - \mathrm{e} ^ {- \mathrm{i} t}}.
$$

On vérifie aisément en utilisant les formules d'Euler que $1 - e^{it} = -2ie^{i\frac{t}{2}} \sin(\frac{t}{2})$ et que $1 - e^{-it} = 2ie^{-i\frac{t}{2}} \sin(\frac{t}{2})$ . On en déduit que : 

$$
\begin{array}{r c l} \sum_ {k = 1} ^ {n} \cos (k t) & = & \frac {1}{4 \mathrm{i} \sin (\frac {t}{2})} \left(- \mathrm{e} ^ {\mathrm{i} \frac {t}{2}} + \mathrm{e} ^ {\mathrm{i} (n t + \frac {t}{2})} + \mathrm{e} ^ {- \mathrm{i} \frac {t}{2}} - \mathrm{e} ^ {- \mathrm{i} (n t + \frac {t}{2})}\right) \\ & = & \frac {1}{2 \sin (\frac {t}{2})} \left(\sin ((2 n + 1) \frac {t}{2}) - \sin (\frac {t}{2})\right) = \frac {\sin ((2 n + 1) \frac {t}{2})}{2 \sin (\frac {t}{2})} - \frac {1}{2}. \end{array}
$$

La relation (6) se déduit de la dernière égalité. Remarquons que si $t \in 2\pi \mathbb{Z}$ alors $\frac{1}{2} + \sum_{k=1}^{n} \cos(kt) = \frac{1}{2}(2n+1)$ , ce qui nous amène à définir l'application : 

$$
K _ {n}: t \in \mathbb {R} \mapsto \left\{ \begin{array}{l l} \frac {\sin ((2 n + 1) \frac {t}{2})}{2 \sin (\frac {t}{2})} & \text {si} t \in \mathbb {R} \setminus 2 \pi \mathbb {Z} \\ \frac {1}{2} (2 n + 1) & \text {sinon} \end{array} \right.\tag{7}
$$

Pour tout $t \in \mathbb{R}$ , on a la relation $\frac{1}{2} + \sum_{k=1}^{n} \cos(kt) = K_n(t)$ et il est aisé d'établir que $K_n$ est continue sur $\mathbb{R}$ en utilisant le fait que $\sin(x) \underset{0}{\sim} x$ et que $K_n$ est $2\pi$ -périodique. 

$\geq$ La suite des sommes partielles $(S_n)_n$ associée à la série de Fourier de $f$ a pour terme général $S_n : x \in \mathbb{R} \mapsto \sum_{k=0}^{n} a_k \cos(kx) + b_k \sin(kx)$ où pour $k \in \{0, \ldots, n\}$ les réels $a_k$ et $b_k$ sont donnés par les relations (3) à (5) p. 306. Ces relations permettent d'écrire pour tout $x \in \mathbb{R}$ : 

$$
\begin{array}{l l} S _ {n} (x) & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (t) \mathrm{d} t + \frac {1}{\pi} \sum_ {k = 1} ^ {n} \int_ {0} ^ {2 \pi} f (t) (\cos (k t) \cos (k x) + \sin (k t) \sin (k x)) \mathrm{d} t \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (t) \mathrm{d} t + \frac {1}{\pi} \sum_ {k = 1} ^ {n} \int_ {0} ^ {2 \pi} f (t) \cos (k (t - x)) \mathrm{d} t \\ & = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (t) \left(\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos (k (t - x))\right). \mathrm{d} t. \end{array}
$$

On déduit alors de la relation (6) que: $S_{n}(x) = \frac{1}{\pi} \int_{0}^{2\pi} f(t) K_{n}(t - x) \, \mathrm{d}t$ . En effectuant le changement de variables $s = t - x$ et en remarquant que la fonction intégrée est $2\pi$ -périodique, il est indifférent d'intégrer sur l'intervalle de période $[-x, 2\pi - x]$ ou $[-\pi, \pi]$ , on obtient : 

$$
S _ {n} (x) = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (s + x) K _ {n} (s) \mathrm{d} s,
$$

En utilisant le fait que la restriction de $K_{n}$ à $[- \pi, \pi]$ est paire, on peut écrire : 

$$
\begin{array}{r c l} S _ {n} (x) & = & \frac {1}{\pi} \int_ {- \pi} ^ {0} f (s + x) K _ {n} (s) \mathrm{d} s + \frac {1}{\pi} \int_ {0} ^ {\pi} f (s + x) K _ {n} (s) \mathrm{d} s \\ & = & \frac {1}{\pi} \int_ {0} ^ {\pi} f (- s + x) K _ {n} (- s) \mathrm{d} s + \frac {1}{\pi} \int_ {0} ^ {\pi} f (s + x) K _ {n} (s) \mathrm{d} s \\ & = & \frac {1}{\pi} \int_ {0} ^ {\pi} \bigl (f (x + s) + f (x - s) \bigr) K _ {n} (s) \mathrm{d} s. \end{array}
$$

Le résultat est démontré; d'après (7) on a en effet : 

$$
S _ {n} (x) = \frac {1}{2 \pi} \int_ {0} ^ {\pi} \frac {\sin ((2 n + 1) \frac {t}{2})}{\sin (\frac {t}{2})} \left(f (x + t) + f (x - t)\right) \mathrm{d} t.
$$

□ 

Exercice 6.2 En utilisant la formule de Dirichlet, montrer que pour tout $n \in \mathbb{N}$ on a 

$$
\int_ {0} ^ {\pi} \frac {\sin ((2 n + 1) \frac {t}{2})}{\sin (\frac {t}{2})} d t = \pi .
$$

## Calcul des coefficients de Fourier avec MAPLE

MAPLE peut se révéler utile pour calculer les coefficients de Fourier d'une fonction. Dans certains cas, MAPLE parvient à déterminer l'expression générique des coefficients $a_{n}$ et $b_{n}$ en fonction de $n$ . Considérons par exemple le calcul des coefficients de Fourier de la fonction $x \mapsto |\sin(x/2)|$ effectué à l'exercice 6.1. 

> f := x-> abs(sin(x/2)): 

> assume(n::integer); additionally(n>0); 

$$
a _ {n} := - 4 \frac {1}{\pi (- 1 + 4 n ^ {2})}
$$

$$
> b _ {n} := (1 / P i) * \operatorname{int} (f (x) * \sin (n * x), x = 0.. 2 * P i);
$$

$$
b _ {n} := 0
$$

On remarquera, en effectuant le calcul avec MAPLE des coefficients de Fourier de différentes fonctions, que l'on obtient assez fréquemment une expression des coefficients de Fourier à l'aide de fonctions « spéciales ». 

Dans d'autres cas, MAPLE ne parvient pas à calculer explicitement les coefficients de Fourier de la fonction considérée. C'est le cas par exemple avec la fonction $x \mapsto \exp(\sin(x))$ . 

La procédure suivante permet d'obtenir une valeur numérique approchée des $N$ premiers coefficients de Fourier d'une fonction $f$ donnée. Les coefficients de Fourier $a_0, \ldots, a_N$ et $b_0, \ldots, b_N$ sont retournés dans les tableaux a et b 

```python
SFcoef:=proc(f,N,a,b)
    local n;
    a[0]:= (2*Pi)^(−1)*int(f(t),t=0..2*Pi):
    b[0]:= 0;
    for n from 1 to N do
    a[n]:= evalf((Pi)^(−1)*Int(f(t)*cos(n*t),t=0..2*Pi)):
    b[n]:= evalf((Pi)^(−1)*Int(f(t)*sin(n*t),t=0..2*Pi)):
    od:
end proc: 
```

On peut ainsi obtenir des valeurs approchées pour les premiers coefficients de Fourier de la fonction $x \mapsto \exp(\sin(x))$ . 

```matlab
> f:=x-> exp(sin(x));
> SFcoef(f,4,a,b);
> seq(printf("n = %d | a_n = %+.6e | b_n = %+.6e \n",n,a[n],b[n]), n=0..4);
n = 0 | a_n = +1.266066e+00 | b_n = +0.000000e-01
n = 1 | a_n = +1.319448e-13 | b_n = +1.130318e+00
n = 2 | a_n = -2.714953e-01 | b_n = +1.186598e-17
n = 3 | a_n = +1.317857e-13 | b_n = -4.433685e-02
n = 4 | a_n = +5.474240e-03 | b_n = -9.111633e-17 
```

## Coefficients de Fourier d'une fonction périodique de période T

Il est possible de définir la notion de série de Fourier pour des fonctions périodiques dont la période est différente de $2\pi$ . Il est aisé de vérifier que si f est une application périodique de période $T \in R_{+}^{*}$ alors $\phi : x \in \mathbb{R} \mapsto f(x/\omega)$ où $\omega = 2\pi/T$ est une application périodique de période $2\pi$ . En effectuant le changement de variable $t = x/\omega$ , on obtient pour tout $n \in N$ : 

$$
\begin{array}{r c l} b _ {n} & = & \frac {1}{\pi} \int_ {0} ^ {2 \pi} \phi (x) \sin (n x) \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x / \omega) \sin (n x) \mathrm{d} x \\ & = & \frac {2}{T} \int_ {0} ^ {T} f (t) \sin (n \omega t) \mathrm{d} t. \end{array}
$$

De même, pour tout $n \in \mathbb{N}^{*}$ on obtient : 

$$
\begin{array}{r l} & a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \phi (x) \cos (n x) \mathrm{d} x = \frac {2}{T} \int_ {0} ^ {T} f (t) \cos (n \omega t) \mathrm{d} t \\ \mathrm{et} & a _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \phi (x) \mathrm{d} x = \frac {1}{T} \int_ {0} ^ {T} f (t) \mathrm{d} t. \end{array}
$$

Les réels $a_{n}$ et $b_{n}$ sont appelés coefficients de Fourier de rang $n$ de $f$ et la série 

$$
\sum_ {n} a _ {n} \cos (n \omega x) + b _ {n} \sin (n \omega x)
$$

est appelée série de Fourier de f. 

Tous les résultats liés aux propriétés des séries de Fourier pour les fonctions $2\pi$ -périodiques donnés dans ce chapitre s'étendent aux fonctions périodiques de période T en exploitant le changement de variable indiqué. 

## 6.2.2 Propriétés des coefficients de Fourier

La proposition suivante indique que l'on peut choisir n'importe quel intervalle de période pour calculer les coefficients de Fourier d'une application $2\pi$ -périodique. 

PROPOSITION 6.6 Soit $f$ une application définie sur $\mathbb{R}$ , $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ . Pour tout réel $\alpha$ on a 

$$
a _ {0} = \frac {1}{2 \pi} \int_ {\alpha} ^ {\alpha + 2 \pi} f (x) \mathrm{d} x,
$$

$$
a _ {n} = \frac {1}{\pi} \int_ {\alpha} ^ {\alpha + 2 \pi} f (x) \cos (n x) d x \quad \text { pour   tout } n \in \mathbb {N} ^ {*},
$$

$$
e t \qquad b _ {n} = \frac {1}{\pi} \int_ {\alpha} ^ {\alpha + 2 \pi} f (x) \sin (n x) \mathrm{d} x \qquad p o u r t o u t n \in \mathbb {N}.
$$

Démonstration Ce résultat découle des propriétés générales de l'intégrale des fonctions périodiques $^{(12)}$ . Soit g une application définie sur R, 2π-périodique et intégrable sur $[0,2\pi]$ . En utilisant la relation de Chasles on a : 

$$
\int_ {\alpha} ^ {\alpha + 2 \pi} g (t) \mathrm{d} t = \int_ {\alpha} ^ {0} g (t) \mathrm{d} t + \int_ {0} ^ {2 \pi} g (t) \mathrm{d} t + \int_ {2 \pi} ^ {\alpha + 2 \pi} g (t) \mathrm{d} t.
$$

Or, $\int_{2\pi}^{\alpha + 2\pi} g(t) \, \mathrm{d}t = \int_{\phi(0)}^{\phi(\alpha)} g(t) \, \mathrm{d}t$ où $\phi: x \in [0, \alpha] \mapsto x + 2\pi$ . En utilisant la formule du changement de variable $^{(13)}$ , on obtient : 

$$
\int_ {2 \pi} ^ {\alpha + 2 \pi} g (t) \mathrm{d} t = \int_ {0} ^ {\alpha} g (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {\alpha} g (t + 2 \pi) \mathrm{d} t = \int_ {0} ^ {\alpha} g (t) \mathrm{d} t,
$$

la dernière égalité résultant du fait que g est $2\pi$ -périodique. On en conclut que : 

$$
\int_ {\alpha} ^ {\alpha + 2 \pi} g (t) \mathrm{d} t = \int_ {\alpha} ^ {0} g (t) \mathrm{d} t + \int_ {0} ^ {2 \pi} g (t) \mathrm{d} t + \int_ {0} ^ {\alpha} g (t) \mathrm{d} t = \int_ {0} ^ {2 \pi} g (t) \mathrm{d} t.
$$

Les relations proposées découlent de l'utilisation de ce résultat avec les fonctions $x \mapsto f(x) \cos(nx)$ et $x \mapsto f(x) \sin(nx)$ pour $n \in N$ . ☐ 

COROLLAIRE 6.1 Soit $f$ une application définie sur $\mathbb{R}$ , $2\pi$ -périodique et intégrable sur $[0, 2\pi]$ . 

- Si $f$ est paire alors pour tout $n \in \mathbb{N}$ on a $b_n = 0$ et 

$$
a _ {0} = \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \mathrm{d} x, \quad a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos (n x) \mathrm{d} x.
$$

- Si f est impaire alors pour tout $n \in \mathbb{N}$ on a $a_n = 0$ et 

$$
b _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \sin (n x) \mathrm{d} x.
$$

Démonstration Supposons que $f$ est paire et appliquons la proposition 6.6 avec $\alpha = -\pi$ . En utilisant la relation de Chasles, on obtient pour tout $n \in \mathbb{N}$ : 

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin (n x) \mathrm{d} x = \frac {1}{\pi} \int_ {- \pi} ^ {0} f (x) \sin (n x) \mathrm{d} x + \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \sin (n x) \mathrm{d} x.
$$

L'application $f$ étant paire, le changement de variable $x \mapsto -x$ indique que $\int_{-\pi}^{0} f(x) \sin(nx) \, \mathrm{d}x = -\int_{0}^{\pi} f(x) \sin(nx) \, \mathrm{d}x$ , ce qui implique que $b_n = 0$ . 

On obtient aussi en utilisant le changement de variable $x \mapsto -x$ , compte tenu de la parité de $f$ , que pour tout $n \in \mathbb{N}$ 

$$
\int_ {- \pi} ^ {0} f (x) \cos (n x) \mathrm{d} x = \int_ {0} ^ {\pi} f (x) \cos (n x) \mathrm{d} x.
$$

Cela implique que pour $n \in \mathbb{N}^*$ , 

$$
\begin{array}{r c l} a _ {n} & = & \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos (n x) \mathrm{d} x \\ & = & \frac {1}{\pi} \int_ {- \pi} ^ {0} f (x) \cos (n x) \mathrm{d} x + \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \cos (n x) \mathrm{d} x \\ & = & \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos (n x) \mathrm{d} x, \end{array}
$$

et que 

$$
a _ {0} = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x = \frac {1}{2 \pi} \int_ {- \pi} ^ {0} f (x) \mathrm{d} x + \frac {1}{2 \pi} \int_ {0} ^ {\pi} f (x) \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} f (x) \mathrm{d} x.
$$

Dans le cas où $f$ est impaire, les relations données s'obtiennent de façon similaire. 

Exercice 6.3 Soit $f$ une application $2\pi$ -périodique de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$ . En utilisant une intégration par parties, montrer que les suites $(a_{n})_{n}$ et $(b_{n})_{n}$ des coefficients de Fourier de $f$ convergent vers 0. 

Le résultat suivant indique que la propriété établie à l'exercice 6.3 est valable non seulement pour des fonctions qui sont de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$ mais plus généralement pour toute fonction Riemann-intégrable sur $[0,2\pi]$ . Bien entendu, la démonstration requiert une justification différente de celle utilisée pour l'exercice 6.3 ; f n'étant plus nécessairement dérivable et à dérivée intégrable, il n'est plus possible d'avoir recours à la formule d'intégration par parties. 

PROPOSITION 6.7 Soit f une application définie sur R, 2π-périodique et Riemann-intégrable sur [0, 2π]. Les suites $(a_n)_n$ et $(b_n)_n$ de ses coefficients de Fourier convergent vers 0. 

Démonstration Dans un premier temps, nous montrerons le résultat dans le cas où $f$ est une fonction en escalier $^{(14)}$ , puis nous établirons le résultat dans le cas général d'une fonction Riemann-intégrable en ayant recours à la définition de la Riemann-intégrabilité. 

$\triangleright$ Supposons que l'application $f$ est en escalier sur $[0,2\pi]$ et considérons une subdivision $\sigma = (x_i)_{i=0,\ldots,p}$ de $[0,2\pi]$ adaptée $^{(14)}$ à $f$ . Pour $i \in \{1,\ldots,p\}$ , désignons par $\lambda_i$ la valeur prise par $f$ sur l'intervalle $]x_{i-1}, x_i[$ . Pour tout $n \in \mathbb{N}^*$ , on a 

$$
\begin{array}{r c l} \pi a _ {n} & = & \int_ {0} ^ {2 \pi} f (x) \cos (n x) \mathrm{d} x = \sum_ {i = 1} ^ {p} \int_ {x _ {i - 1}} ^ {x _ {i}} f (x) \cos (n x) \mathrm{d} x \\ & = & \sum_ {i = 1} ^ {p} \lambda_ {i} \int_ {x _ {i - 1}} ^ {x _ {i}} \cos (n x) \mathrm{d} x = \frac {1}{n} \sum_ {i = 1} ^ {p} \lambda_ {i} (\sin (n x _ {i}) - \sin (n x _ {i - 1})). \end{array}
$$

Puisque $|\sin(nx_i) - \sin(nx_{i-1})| \leqslant |\sin(nx_i)| + |\sin(nx_{i-1})| \leqslant 2$ , on en déduit que $|\pi a_n| \leqslant \frac{2}{n} \sum_{i=1}^{p} |\lambda_i|$ puis par le théorème d'encadrement $^{(15)}$ que $\lim_{n \to +\infty} a_n = 0$ . On procède de la même façon pour montrer que $\lim_{n \to +\infty} b_n = 0$ . 

$\geq$ Considérons à présent le cas d'une application $f$ Riemann-intégrable sur $[0, 2\pi]$ et montrons que la suite $(a_n)_n$ de terme général $a_n = \frac{1}{\pi} \int_0^{2\pi} f(x) \cos(nx) \, dx$ converge vers 0. Pour cela, montrons que (16): 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | a _ {n} | \leqslant \varepsilon).\tag{8}
$$

Soit $\varepsilon$ un réel strictement positif. Comme $f$ est Riemann-intégrable sur $[0,2\pi]$ , il existe $^{(17)}$ deux fonctions $\phi_{\varepsilon}$ et $\psi_{\varepsilon}$ en escalier sur $[0,2\pi]$ telles que $\psi_{\varepsilon} \leqslant f \leqslant \phi_{\varepsilon}$ et $\int_0^{2\pi} (\phi_{\varepsilon}(x) - \psi_{\varepsilon}(x)) \, \mathrm{d}x < \pi\varepsilon/2$ , voir la figure 2. On a donc 

$$
0 \leqslant \int_ {0} ^ {2 \pi} (\phi_ {\varepsilon} (x) - f (x)) \mathrm{d} x \leqslant \int_ {0} ^ {2 \pi} (\phi_ {\varepsilon} (x) - \psi_ {\varepsilon} (x)) \mathrm{d} x <   \pi \varepsilon / 2.\tag{9}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/6814f415f62df119fff73ca838a5dff3bb12b771f957485c511d1a19656117cc.jpg)



Fig. 2 Deux fonctions en escaliers vérifiant $\psi_{\varepsilon} \leqslant f \leqslant \phi_{\varepsilon}$ ; la surface de la partie grisée correspond à $\int_{0}^{2\pi} (\phi_{\varepsilon}(x) - \psi_{\varepsilon}(x)) \, \mathrm{d}x$ .


Par ailleurs, pour tout $n \in \mathbb{N}^*$ , on a 

$$
\begin{array}{r c l} \pi a _ {n} & = & \int_ {0} ^ {2 \pi} f (x) \cos (n x) \mathrm{d} x \\ & = & \int_ {0} ^ {2 \pi} \left(f (x) - \phi_ {\varepsilon} (x)\right) \cos (n x) \mathrm{d} x + \int_ {0} ^ {2 \pi} \phi_ {\varepsilon} (x) \cos (n x) \mathrm{d} x. \end{array}
$$

Notons $\alpha_{n} = \frac{1}{\pi}\int_{0}^{2\pi}\phi_{\varepsilon}(x)\cos(nx)\,\mathrm{d}x$ ; il s'agit d'un des deux coefficients de Fourier de rang $n$ de $\phi_{\varepsilon}$ . Comme $\phi_{\varepsilon}$ est une fonction $2\pi$ -périodique et en escalier sur $[0, 2\pi]$ , d'après ce qui a été établi dans la première partie de la démonstration la suite $(\alpha_{n})_{n}$ converge vers 0. On a donc $^{(17)}$ 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \Longrightarrow | \alpha_ {n} | \leqslant \frac {1}{2} \varepsilon).\tag{10}
$$

On déduit des assertions (9) et (10) que pour tout entier $n \geqslant N$ on a 

$$
\begin{array}{r c l} | \pi a _ {n} | & = & \left| \int_ {0} ^ {2 \pi} (f (x) - \phi_ {\varepsilon} (x)) \cos (n x) \mathrm{d} x + \pi \alpha_ {n} \right| \\ & \leqslant & \left| \int_ {0} ^ {2 \pi} (f (x) - \phi_ {\varepsilon} (x)) \mathrm{d} x \right| + | \pi \alpha_ {n} | \leqslant \frac {\pi}{2} \varepsilon + \frac {\pi}{2} \varepsilon = \pi \varepsilon . \end{array}
$$

Pour tout entier $n \geqslant N$ on a donc $|a_n| \leqslant \varepsilon$ . L'assertion (8) est démontrée. On procède de la même manière pour montrer que $\lim_{n \to +\infty} b_n = 0$ . 

## Remarques

1. Le résultat de la proposition 6.8 demeure vrai si $f$ est localement Riemann-intégrable sur $[0, 2\pi]$ . 

2. On déduit de la proposition 6.8 en considérant le changement de variable $x \mapsto 2\pi(x - a)/(b - a)$ que si $f$ est une application de $[a, b]$ dans $\mathbb{R}$ , Riemann-intégrable sur $[a, b]$ alors les suites $(\alpha_n)_n$ et $(\beta_n)_n$ de terme général 

$$
\alpha_ {n} = \int_ {a} ^ {b} f (t) \cos (n \omega t) \mathrm{d} t \quad \text { et } \quad \beta_ {n} = \int_ {a} ^ {b} f (t) \sin (n \omega t) \mathrm{d} t
$$

$\omega = 2\pi /(b - a)$ , convergent vers 0. 

3. On a également le résultat suivant appelé Lemme de Lebesgue que nous admettrons : si $f$ est une application de $[a, b]$ dans $\mathbb{R}$ , Riemann-intégrable sur $[a, b]$ alors les applications 

$$
A: x \in \mathbb {R} \longmapsto \int_ {a} ^ {b} f (t) \cos (t x) \mathrm{d} t \quad \text { et } \quad B: x \in \mathbb {R} \longmapsto \int_ {a} ^ {b} f (t) \sin (t x) \mathrm{d} t
$$

tendent vers 0 quand le réel x tend vers +∞. 

PROPOSITION 6.8 Soit f une application 2π-périodique de classe $C^{k}$ sur R. Pour $n \in N^{*}$ , les coefficients de Fourier $a_{n}(f)$ et $b_{n}(f)$ de f et les coefficients de Fourier $a_{n}(f^{(k)})$ et $b_{n}(f^{(k)})$ de $f^{(k)}$ sont liés par les relations suivantes :
1. si $k \in N^{*}$ est pair alors : $a_{n}(f)=\frac{(-1)^{\frac{k}{2}}}{n^{k}}\quad a_{n}(f^{(k)})\quad et\quad b_{n}(f)=\frac{(-1)^{\frac{k}{2}}}{n^{k}}\quad b_{n}(f^{(k)});$ 2. si $k \in N^{*}$ est impair alors : $a_{n}(f)=\frac{(-1)^{\frac{k+1}{2}}}{n^{k}}\quad b_{n}(f^{(k)})\quad et\quad b_{n}(f)=-\frac{(-1)^{\frac{k+1}{2}}}{n^{k}}\quad a_{n}(f^{(k)}).$ 

Démonstration Démontrons le résultat en utilisant un raisonnement par récurrence portant sur l'entier k. 

$\triangleq$ Considérons une application $2\pi$ -périodique $f$ de classe $\mathcal{C}^1$ sur $\mathbb{R}$ . Comme $f$ est une application dérivable et $2\pi$ -périodique, sa dérivée $f'$ est définie sur $\mathbb{R}$ et est elle aussi $2\pi$ -périodique. De plus, comme $f$ est de classe $\mathcal{C}^1$ sur $\mathbb{R}$ , $f'$ est continue sur $[0, 2\pi]$ donc intégrable sur $[0, 2\pi]$ . En intégrant par parties, on obtient pour $n \in \mathbb{N}^*$ : 

$$
\pi b _ {n} (f) = \int_ {0} ^ {2 \pi} f (x) \sin (n x) d x = \left[ - \frac {1}{n} \cos (n x) f (x) \right] _ {0} ^ {2 \pi} + \frac {1}{n} \int_ {0} ^ {2 \pi} f ^ {\prime} (x) \cos (n x) d x.
$$

Comme $f$ est $2\pi$ -périodique, on a $\left[\cos(nx)f(x)\right]_0^{2\pi} = f(2\pi) - f(0) = 0$ , ce qui implique que 

$$
b _ {n} (f) = \frac {1}{n \pi} \int_ {0} ^ {2 \pi} f ^ {\prime} (x) \cos (n x) \mathrm{d} x = \frac {1}{n} a _ {n} (f ^ {\prime}).
$$

Par un calcul analogue, on obtient 

$$
a _ {n} (f) = - \frac {1}{n} b _ {n} (f ^ {\prime}).
$$

La propriété est établie pour k = 1. 

$\geq$ Supposons la propriété vraie pour un entier $k \geqslant 1$ donné et montrons qu'elle est alors également vraie pour l'entier suivant $k + 1$ . Soit $f$ une application $2\pi$ -périodique, de classe $\mathcal{C}^{k+1}$ sur $\mathbb{R}$ . L'application $f^{(k)}$ est de classe $\mathcal{C}^1$ sur $[0, 2\pi]$ et en intégrant par parties, on obtient 

$$
\begin{array}{r c l} a _ {n} (f ^ {(k)}) & = & \frac {1}{\pi} \int_ {0} ^ {2 \pi} f ^ {(k)} (x) \cos (n x) \mathrm{d} x \\ & = & \left[ \frac {1}{\pi n} \sin (n x) f ^ {(k)} (x) \right] _ {0} ^ {2 \pi} - \frac {1}{\pi n} \int_ {0} ^ {2 \pi} f ^ {(k + 1)} (x) \sin (n x) \mathrm{d} x. \end{array}
$$

Comme $f$ est $2\pi$ -périodique et de classe $\mathcal{C}^{k+1}$ sur $\mathbb{R}$ , ses dérivées successives jusqu'à l'ordre $k+1$ sont également $2\pi$ -périodiques $^{(18)}$ , ce qui implique que le premier terme du membre de droite est nul. L'intégrale dans le second terme du membre de droite étant égale à $\pi b_{n}(f^{(k+1)})$ , on en déduit que 

$$
a _ {n} (f ^ {(k)}) = - \frac {1}{n} b _ {n} (f ^ {(k + 1)}).
$$

Un calcul similaire permet d'établir que 

$$
b _ {n} (f ^ {(k)}) = \frac {1}{n} a _ {n} (f ^ {(k + 1)}).
$$

$\triangleright$ Une application de classe $\mathcal{C}^{k+1}$ étant de classe $\mathcal{C}^k$ , il résulte de l'hypothèse de récurrence que si $k$ est impair (autrement dit si $\ell = k + 1$ est pair) alors 

$$
a _ {n} (f) = \frac {(- 1) ^ {\frac {k + 1}{2}}}{n ^ {k}} b _ {n} (f ^ {(k)}) = \frac {(- 1) ^ {\frac {k + 1}{2}}}{n ^ {k + 1}} a _ {n} (f ^ {(k + 1)}) = \frac {(- 1) ^ {\frac {\ell}{2}}}{n ^ {\ell}} a _ {n} (f ^ {(\ell)})
$$

et 

$$
b _ {n} (f) = - \frac {(- 1) ^ {\frac {k + 1}{2}}}{n ^ {k}} a _ {n} (f ^ {(k)}) = \frac {(- 1) ^ {\frac {k + 1}{2}}}{n ^ {k + 1}} b _ {n} (f ^ {(k + 1)}) = \frac {(- 1) ^ {\frac {\ell}{2}}}{n ^ {\ell}} b _ {n} (f ^ {(\ell)}).
$$

$\triangleright$ Par ailleurs, il résulte de l'hypothèse de récurrence que si $k$ est pair (autrement dit si $\ell = k + 1$ est impair) alors 

$$
a _ {n} (f) = \frac {(- 1) ^ {\frac {k}{2}}}{n ^ {k}} a _ {n} (f ^ {(k)}) = - \frac {(- 1) ^ {\frac {k}{2}}}{n ^ {k + 1}} b _ {n} (f ^ {(k + 1)}) = \frac {(- 1) ^ {\frac {\ell + 1}{2}}}{n ^ {\ell}} b _ {n} (f ^ {(\ell)})
$$

et 

$$
b _ {n} (f) = \frac {(- 1) ^ {\frac {k}{2}}}{n ^ {k}} b _ {n} (f ^ {(k)}) = \frac {(- 1) ^ {\frac {k}{2}}}{n ^ {k + 1}} a _ {n} (f ^ {(k + 1)}) = - \frac {(- 1) ^ {\frac {\ell + 1}{2}}}{n ^ {\ell}} a _ {n} (f ^ {(\ell)}).
$$

Dans les deux cas (k pair et k impair) les relations sont vraies pour l'entier $\ell = k + 1$ . La propriété est donc bien héréditaire. 

Il résulte de la proposition 6.8 que plus une fonction est régulière et plus les suites $(a_{n})_{n}$ et $(b_{n})_{n}$ de ses coefficients de Fourier tendent rapidement vers 0. Si $f$ est une application $2\pi$ -périodique de classe $\mathcal{C}^{k}$ sur $\mathbb{R}$ , la proposition 6.7 indique que les coefficients de Fourier de l'application $f^{(k)}$ tendent vers 0, ce qui compte tenu de la proposition 6.8 implique que $a_{n} = \mathcal{O}_{+\infty}(n^{-k})$ et que $b_{n} = \mathcal{O}_{+\infty}(n^{-k})$ . 

## 6.2.3 Convergence d'une série de Fourier

PROPOSITION 6.9 Soit $f$ une application $2\pi$ -périodique, de classe $\mathcal{C}^2$ sur $\mathbb{R}$ . La série de Fourier de $f$ converge normalement sur $\mathbb{R}$ . 

Démonstration En appliquant les relations de la proposition 6.8 pour n = 2, on obtient : 

$$
a _ {n} (f) = - \frac {1}{n ^ {2}} a _ {n} (f ^ {\prime \prime}) \quad \text { et } \quad b _ {n} (f) = - \frac {1}{n ^ {2}} b _ {n} (f ^ {\prime \prime}).
$$

Puisque $f$ est de classe $\mathcal{C}^2$ sur $\mathbb{R}$ , $f''$ est une application continue sur $[0, 2\pi]$ . Par conséquent, sur l'intervalle fermé borné $[0, 2\pi]$ , l'application $f''$ est bornée $^{(19)}$ et atteint ses bornes. En désignant par $M$ la borne supérieure de $|f''|$ sur $[0, 2\pi]$ , on obtient 

$$
\left| a _ {n} (f ^ {\prime \prime}) \right| = \left| \frac {1}{\pi} \int_ {0} ^ {2 \pi} f ^ {\prime \prime} (x) \cos (n x) \mathrm{d} x \right| \leqslant \frac {1}{\pi} \int_ {0} ^ {2 \pi} \underbrace {| f ^ {\prime \prime} (x) |} _ {\leqslant M} \underbrace {| \cos (n x) |} _ {\leqslant 1} \mathrm{d} x \leqslant 2 M.
$$

Par un calcul analogue, on obtient également $|b_n(f'')| \leqslant 2M$ . On en conclut que pour tout $n \in \mathbb{N}^*$ , 

$$
| a _ {n} (f) | \leqslant \frac {2 M}{n ^ {2}} \quad \text { et } \quad | b _ {n} (f) | \leqslant \frac {2 M}{n ^ {2}}.
$$

Les critères de comparaison pour les séries numériques $^{(20)}$ permettent d'affirmer que les séries $\sum_{n} a_{n}(f)$ et $\sum_{n} b_{n}(f)$ convergent absolument. La proposition 6.1 permet de conclure que la série de Fourier de f convergence normalement sur R. □ 

DÉFINITION 6.3 (Dérivabilité par morceaux)
Une application f définie sur un intervalle [a, b] et à valeurs réelles est dite dé-rivable par morceaux sur [a, b] s'il existe une subdivision $\sigma = (x_i)_{i \in \{0, \ldots, n\}}$ de [a, b] telle que pour tout $i \in \{1, \ldots, n\}$ la restriction de $f$ à l'intervalle ouvert $|x_{i-1}, x_i|$ coïncide avec la restriction d'une fonction dérivable sur l'intervalle fermé $[x_{i-1}, x_i]$ . 

## Exemples

1. La fonction partie entière est dérivable par morceaux sur [0, 5] (on peut dans ce cas prendre la subdivision $\sigma = \{0, 1, 2, 3, 4, 5\}$ de l'intervalle [0, 5]). 

2. Les fonctions $f_1: x \mapsto \sqrt{|x|}$ , $f_2: x \mapsto |\sin(x)|$ et $f_3: x \mapsto \sin(x)/|x|$ sont dérivables sur $[-\pi, 0[\cup]0, \pi]$ . Elles ne sont pas dérivables en 0. Les applications $f_2$ et $f_3$ sont toutefois dérivables par morceaux sur $[-\pi, \pi]$ (prendre $\sigma = \{-\pi, 0, \pi\}$ ). L'application $f_1$ n'est pas dérivable par morceaux sur $[-\pi, \pi]$ , voir la figure 3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/460851b406844a203681d52bae45454bf39968f77baed1838c0b21d015205189.jpg)



Fig. 3 Exemple d'applications dérivables par morceaux $(f_{2}$ et $f_{3})$ et d'une application qui ne l'est pas $(f_{1})$ .


On définit de la même manière la notion d'application continue par morceaux (resp. de classe $\mathcal{C}^1$ par morceaux). Une application $f$ de $[a,b]$ dans $\mathbb{R}$ est dite continue par morceaux (resp. de classe $\mathcal{C}^1$ par morceaux) sur $[a,b]$ s'il existe une subdivision $\sigma = (x_i)_{i\in \{0,\ldots,n\}}$ de $[a,b]$ telle que pour tout $i\in \{1,\ldots,n\}$ la restriction de $f$ à l'intervalle ouvert $]x_{i - 1},x_i[$ coïncide avec la restriction d'une fonction continue (resp. de classe $\mathcal{C}^1$ ) sur l'intervalle fermé $[x_{i - 1},x_i]$ . 

Il résulte de manière directe de ces définitions que toute application continue (resp. dérivable, resp. de classe $\mathcal{C}^1$ ) sur $[a,b]$ est continue (resp. dérivable, resp. de classe $\mathcal{C}^1$ ) par morceaux sur $[a,b]$ (considérer la subdivision $\sigma = \{a,b\}$ de $[a,b]$ ). Par contre, une application continue (resp. dérivable, resp. de classe $\mathcal{C}^1$ ) sur un intervalle ouvert $]a,b[$ n'est pas nécessairement continue (resp. dérivable, resp. de classe $\mathcal{C}^1$ ) par morceaux sur $[a,b]$ (considérer par exemple la fonction logarithme sur $]0,1[$ ). On notera également que toute fonction dérivable sur un intervalle étant continue sur cet intervalle, une application dérivable par morceaux sur un intervalle $[a,b]$ est continue par morceaux sur cet intervalle. De même, une application de classe $\mathcal{C}^1$ par morceaux sur $[a,b]$ est dérivable par morceaux et par conséquent continue par morceaux sur $[a,b]$ . 

Sur l'exemple présenté figure 3, les applications $f_1$ et $f_2$ sont continues sur $[-\pi, \pi]$ et l'application $f_3$ est continue par morceaux sur $[-\pi, \pi]$ . L'application $f_2$ est de classe $\mathcal{C}^1$ par morceaux $[-\pi, \pi]$ car sur $[-\pi, 0[$ (resp. sur $]0, \pi]$ ) 

elle est la restriction de la fonction $x \mapsto -\sin(x)$ (resp. de la fonction sinus) qui est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ donc qui est de classe $\mathcal{C}^{1}$ sur $[-\pi, 0]$ (resp. sur $[0, \pi]$ ). De même l'application $f_{3}$ est de classe $\mathcal{C}^{1}$ par morceaux $[-\pi, \pi]$ car sur $[-\pi, 0]$ elle est la restriction de la fonction 

$$
\phi : x \in \mathbb {R} \longmapsto \left\{ \begin{array}{l l} - \sin (x) / x & \text { si } x \neq 0 \\ - 1 & \text { sinon } \end{array} \right.
$$

qui est de classe $C^{1}$ sur R donc sur $[-\pi,0]$ . Sur $[0,\pi]$ , $f_{3}$ est la restriction de la fonction $-\phi$ qui est de classe $C^{1}$ sur $[0,\pi]$ . 

Une application continue (resp. dérivable) par morceaux sur un intervalle $[a, b]$ admet une limite (resp. une dérivée) à gauche et à droite en chaque nœud de la subdivision $\sigma = (x_i)_{i \in \{0, \ldots, n\}}$ de $[a, b]$ qui lui est associée. 

THÉORÈME 6.1 (Théorème de Dirichlet)
Si f est une application 2π-périodique, dérivable par morceaux sur [0, 2π] alors pour tout $x_0 \in \mathbb{R}$ , la série de Fourier de f converge. Sa somme en $x_0$ :
- vaut $f(x_0)$ si $x_0$ est un point où f est continue;
- vaut $\frac{1}{2} \left( \lim_{x \to x_0^+} f(x) + \lim_{x \to x_0^-} f(x) \right)$ si $x_0$ est un point où f est discontinue. 

Démonstration Pour tout réel $x_0$ , notons $y_0^+ = \lim_{x \to x_0^+} f(x)$ la limite de $f$ à gauche en $x_0$ , $y_0^- = \lim_{x \to x_0^-} f(x)$ la limite de $f$ à droite en $x_0$ et $y_0 = \frac{1}{2}(y_0^+ + y_0^-)$ . Notons que si $x_0$ est un point où $f$ est continue alors $y_0 = f(x_0)$ . Pour montrer que pour tout $x_0 \in \mathbb{R}$ , la série de Fourier de $f$ en $x_0$ converge et a pour somme $y_0$ , nous allons montrer que la suite $(S_n(x_0))_n$ des sommes partielles associée à la série de Fourier de $f$ converge et a pour limite $y_0$ . 

D'après la formule de Dirichlet, voir le lemme 6.2, la somme partielle d'ordre n en $x_{0}$ est donnée par : 

$$
\begin{array}{r c l} S _ {n} (x _ {0}) & = & \sum_ {k = 0} ^ {n} \bigl (a _ {k} \cos (k x _ {0}) + b _ {k} \sin (k x _ {0}) \bigr) \\ & = & \frac {1}{2 \pi} \int_ {0} ^ {\pi} K _ {n} (t) \left(f (x _ {0} + t) + f (x _ {0} - t)\right) \mathrm{d} t, \end{array}
$$

où $K_{n}$ est l'application $2\pi$ -périodique définie sur $[0, 2\pi[$ par 

$$
K _ {n} (x) = \frac {\sin (\frac {1}{2} (2 n + 1) x)}{2 \sin (\frac {1}{2} x)} \quad \text { si } x \neq 0 \quad \text { et } \quad K _ {n} (0) = \frac {1}{2} (2 n + 1).
$$

Puisque $\int_0^\pi K_n(t)\mathrm{d}t = \pi$ (voir l'exercice 6.2) et que $y_0 = \frac{1}{2\pi}\int_0^\pi 2y_0\mathrm{d}t$ , on a 

$$
\begin{array}{r c l} S _ {n} (x _ {0}) - y _ {0} & = & \frac {1}{2 \pi} \int_ {0} ^ {\pi} \left(f (x _ {0} + t) + f (x _ {0} - t) - 2 y _ {0}\right) K _ {n} (t) \mathrm{d} t \\ & = & \frac {1}{2 \pi} \int_ {0} ^ {\pi} \frac {f (x _ {0} + t) - y _ {0} ^ {+} + f (x _ {0} - t) - y _ {0} ^ {-}}{2 \sin (\frac {1}{2} t)} \sin (\frac {1}{2} (2 n + 1) t) \mathrm{d} t. \end{array}
$$

Considérons l'application g de $[0, \pi]$ dans R définie par 

$$
g (t) = \frac {f (x _ {0} + t) - y _ {0} ^ {+} + f (x _ {0} - t) - y _ {0} ^ {-}}{2 \sin (\frac {1}{2} t)}.
$$

Comme par hypothèse f est dérivable par morceaux, les deux limites suivantes existent : 

$$
\alpha = \lim _ {t \to 0 ^ {+}} \frac {f (x _ {0} + t) - y _ {0} ^ {+}}{t} \quad \text { et } \quad \beta = \lim _ {t \to 0 ^ {+}} \frac {f (x _ {0} - t) - y _ {0} ^ {-}}{t}.
$$

De plus, comme $2\sin \left(\frac{1}{2} t\right) \underset{0}{\sim} t$ , on a 

$$
\begin{array}{r c l} \lim _ {t \to 0} \frac {f (x _ {0} + t) - y _ {0} ^ {+} + f (x _ {0} - t) - y _ {0} ^ {-}}{2 \sin (\frac {1}{2} t)} & = & \lim _ {t \to 0} \frac {f (x _ {0} + t) - y _ {0} ^ {+} + f (x _ {0} - t) - y _ {0} ^ {-}}{t} \\ & = & \alpha + \beta . \end{array}
$$

Ainsi l'application g est prolongable par continuité en 0 en posant $g(0) = \alpha + \beta$ . Comme f est $2\pi$ -périodique et dérivable par morceaux sur $[0, 2\pi]$ , l'application g est continue par morceaux sur $[0, \pi]$ et par conséquent $^{(21)}$ . Riemann-intégrable sur $[0, \pi]$ . On déduit du Lemme de Lebesgue (voir p. 317) que 

$$
\lim _ {n \to + \infty} S _ {n} (x _ {0}) - y _ {0} = \frac {1}{2 \pi} \lim _ {n \to + \infty} \int_ {0} ^ {\pi} g (t) \sin ((2 n + 1) \frac {1}{2} t) \mathrm{d} t = 0.
$$

Ainsi, la suite $(S_n(x_0))_n$ converge et a pour limite $y_0$ ; le théorème de Dirichlet est démontré. 

Remarque Il existe de nombreux autres résultats de convergence concernant les séries de Fourier. Mentionnons par exemple le résultat suivant (théorème de Jordan $^{(22)}$ ): si f est une application $2\pi$ -périodique, monotone par morceaux $^{(23)}$ sur $[0,2\pi]$ alors la série de Fourier de f converge en $x_{0} \in R$ et a pour somme le réel $\frac{1}{2}\left(\lim_{x \to x_{0}^{+}} f(x) + \lim_{x \to x_{0}^{-}} f(x)\right)$ . 

COROLLAIRE 6.2 Soit f une application $2\pi$ -périodique, de classe $C^{2}$ sur R. La série de Fourier de f converge normalement sur R et a pour somme f. 

Démonstration D'après la proposition 6.9, la série de Fourier de $f$ converge normalement sur $\mathbb{R}$ et d'après le théorème de Dirichlet puisque $f$ est continue la série de Fourier de $f$ converge simplement sur $\mathbb{R}$ et a pour somme $f$ . 

Remarque On peut montrer que la conclusion du corollaire 6.2 est vraie avec des hypothèses plus faibles. Il suffit que $f$ soit une application $2\pi$ -périodique, continue sur $\mathbb{R}$ et de classe $\mathcal{C}^1$ par morceaux sur $\mathbb{R}$ pour que l'on puisse conclure que la série de Fourier de $f$ converge normalement sur $\mathbb{R}$ et ait pour somme $f$ . 

Le résultat suivant, que nous admettrons $^{(24)}$ , est d'une grande importance en traitement du signal. La formule de Parseval indique que l'énergie totale d'un signal périodique s'obtient en sommant l'énergie des différentes « harmoniques » du signal. 

PROPOSITION 6.10 (Égalité de Parseval $^{(25)}$ )

Soit f une application 2π-périodique, Riemann-intégrable sur [0,2π], de coefficients de Fourier $(a_{n})_{n}$ et $(b_{n})_{n}$ . Les séries numériques $\sum_{n} a_{n}^{2}$ et $\sum_{n} b_{n}^{2}$ convergent et on a 

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) ^ {2} \mathrm{d} x = 2 a _ {0} ^ {2} + \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right).
$$

Remarque L'égalité de Parseval permet d'affirmer qu'il existe des séries trigonométriques qui ne sont série de Fourier d'aucune fonction 2π-périodique et intégrable. C'est le cas par exemple de la série trigonométrique $\sum_{n}\frac{1}{\sqrt{n}}\sin(nx)$ . D'après la règle d'Abel pour les séries trigonométriques, voir la proposition 6.2 p. 302, cette série converge simplement sur R $\backslash 2\pi Z$ . Comme par ailleurs pour $x \in 2\pi Z$ cette série est la série nulle, elle converge simplement sur R. Si cette série trigonométrique était la série de Fourier d'une fonction f 2π-périodique et Riemann-intégrable sur $[0,2\pi]$ , alors on aurait : 

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) ^ {2} \mathrm{d} x = \sum_ {n = 1} ^ {+ \infty} \frac {1}{n}.
$$

Cette égalité conduit à une absurdité car comme $f$ est supposée Riemann-intégrable sur $[0, 2\pi]$ , l'intégrale $\int_{0}^{2\pi} f(x)^{2} \, \mathrm{d}x$ est bien définie alors que la série $\sum_{n \geqslant 1} \frac{1}{n}$ diverge. 

COROLLAIRE 6.3 L'unique application continue et $2\pi$ -périodique qui a tous ses coefficients de Fourier nuls est l'application nulle. 

Démonstration Il est clair que les coefficients de Fourier de l'application nulle sont tous nuls. Soit $f$ une application $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ de coefficients de Fourier tous nuls. D'après l'égalité de Parseval, on a 

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) ^ {2} \mathrm{d} x = 0.
$$

Comme $f$ est continue sur $[0, 2\pi]$ , l'application $f^2$ est elle aussi continue sur $[0, 2\pi]$ . On en déduit $^{(26)}$ que $f^2$ est l'application nulle ce qui implique que $f$ est également l'application nulle. 

On déduit du corollaire 6.3 qu'une fonction continue est entièrement déterminée par la donnée de ses coefficients de Fourier. En d'autres termes, on a le résultat suivant. 

COROLLAIRE 6.4 Si deux applications continues sur R et 2π-périodiques ont les même coefficients de Fourier alors ces deux applications sont égales. 

Démonstration Si $f$ et $g$ sont deux applications continues sur $\mathbb{R}$ et $2\pi$ -périodiques ayant mêmes coefficients de Fourier alors l'application $h = f - g$ est une application continue et $2\pi$ -périodique qui a tous ses coefficients de Fourier nuls. D'après le corollaire 6.3, $h$ est l'application nulle. On a donc $f = g$ . 

## 6.2.4 Quelques exemples

En mathématiques, les séries de Fourier constituent un moyen de déterminer la somme de certaines séries numériques. À titre d'illustration, nous allons voir comment nous pouvons obtenir la somme de la série numérique $\sum_{n\geqslant 1}\frac{1}{n^2}$ . On comparera avec la méthode utilisée dans le chap. 1 (voir l'exercice 1.15 p. 53) pour déterminer cette somme. 

## Un premier exemple

Considérons l'application $2\pi$ -périodique $f$ définie sur $[0, 2\pi[$ par : 

$$
f (x) = 1 \quad \text {   pour   } x \in ] 0, \pi [, \quad f (x) = - 1 \quad \text {   pour   } x \in ] \pi , 2 \pi [ \text {   et   } f (0) = f (\pi) = 0.
$$

```txt
> N:=2: 
```

```javascript
> plot([seq(f(n,x),n=-N..N)],x=-2*N*Pi..2*N*Pi,discont=true); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/87783220e0c51c38a7eace3973ea0b097da4eeddc4ab673a7b37078b50fe0b09.jpg)


L'application $f$ étant impaire $^{(27)}$ , pour tout $n \in \mathbb{N}$ on a $a_n = 0$ et 

$$
b _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \sin (n x) \mathrm{d} x = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin (n x) \mathrm{d} x = \frac {2}{n \pi} (1 - \cos (n \pi)).
$$

On a donc $b_{n} = 0$ si $n$ est pair et $b_{n} = \frac{4}{n\pi}$ si $n$ est impair. La série de Fourier de $f$ est donc 

$$
\mathcal {S} _ {F} (f) (x) = \sum_ {n = 0} ^ {+ \infty} \frac {4}{(2 n + 1) \pi} \sin ((2 n + 1) x).
$$

Puisque $f$ est dérivable par morceaux sur $\mathbb{R}$ et continue sur $]0, \pi[\cup] \pi, 2\pi[$ , d'après le théorème de Dirichlet, la série de Fourier de $f$ converge vers $f(x)$ pour tout $x \in \mathbb{R} \setminus \pi\mathbb{Z}$ , i.e. 

$$
\forall x \in \mathbb {R} \setminus \pi \mathbb {Z} \qquad f (x) = \sum_ {n = 0} ^ {+ \infty} \frac {4}{(2 n + 1) \pi} \sin ((2 n + 1) x).
$$

À l'origine, l'application $f$ est discontinue et $\lim_{x \to 0^+} f(x) + \lim_{x \to 0^-} f(x) = 0$ ; d'après le théorème de Dirichlet la série de Fourier de $f$ converge en 0 vers 0. On a la même chose en $\pi$ , puis par périodicité en tout $x \in \pi\mathbb{Z}$ . 

Comme $\sin((2n+1)\frac{\pi}{2}) = \sin(\frac{\pi}{2} + n\pi) = (-1)^{n}$ , on obtient en choisissant $x = \pi/2$ dans la relation précédente: 

$$
f (\pi / 2) = \frac {4}{\pi} \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n + 1)},
$$

et puisque $f(\pi / 2) = 1$ , on a établi la formule : 

$$
\boxed {\sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n}}{(2 n + 1)} = \frac {\pi}{4}}
$$

L'égalité de Parseval nous indique par ailleurs que la série $\sum_{n} \frac{1}{(2n+1)^{2}}$ converge et que 

$$
\frac {1 6}{\pi^ {2}} \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) ^ {2}} = \frac {1}{\pi} \int_ {0} ^ {\pi} 1 ^ {2} \mathrm{d} x + \frac {1}{\pi} \int_ {\pi} ^ {2 \pi} (- 1) ^ {2} \mathrm{d} x = 2.
$$

On en déduit que : 

$$
\boxed {\sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) ^ {2}} = \frac {\pi^ {2}}{8}}
$$

Soit $(S_n)_n$ la suite des sommes partielles associée à la série $\sum_{n\geqslant 1}\frac{1}{n^2}$ qui est une série de Riemann convergente et $(T_n)_n$ la suite des sommes partielles associée à la série $\sum_{n}\frac{1}{(2n + 1)^{2}}$ . Pour tout $n\in \mathbb{N}^*$ , on a 

$$
S _ {2 n + 1} = \sum_ {k = 1} ^ {2 n + 1} \frac {1}{k ^ {2}} = \sum_ {p = 1} ^ {n} \frac {1}{(2 p) ^ {2}} + \sum_ {p = 0} ^ {n} \frac {1}{(2 p + 1) ^ {2}} = \frac {1}{4} S _ {n} + T _ {n}.
$$

Comme $\sum_{n} \frac{1}{(2n+1)^{2}}$ a pour somme $\frac{1}{8}\pi^{2}$ , la suite $(T_{n})_{n}$ converge vers $\frac{1}{8}\pi^{2}$ . Puisque la suite de terme général $S_{2n+1}$ est extraite de la suite $(S_{n})_{n}$ qui converge vers $S$ , ces deux suites ont la même limite. On déduit de la relation précédente que : 

$$
S = \frac {1}{4} S + \frac {\pi^ {2}}{8},
$$

ce qui donne $\frac{3}{4} S = \frac{1}{8}\pi^2$ ; on a par conséquent : 

$$
\boxed {\sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {2}} = \frac {\pi^ {2}}{6}}
$$

Un second exemple 

Soit $f$ l'application $2\pi$ -périodique et paire définie sur $[0, \pi]$ par $f(x) = x$ . 

$$
\begin{array}{r l} & > f := (n, x) - > p i e c e w i s e (x > - P i + 2 * n * P i \text { and } x <   2 * n * P i, - x + 2 * n * P i, \\ & \quad x > 2 * n * P i \text { and } x <   P i + 2 * n * P i, x - 2 * n * P i, 0): \end{array}
$$

> N:=2: 

$$
> \text { plot } ([ \text { seq } (f (n, x), n = - N.. N) ], x = - P i - 2 * N * P i.. P i + 2 * N * P i, \text { discont } = \text { true });
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/cc5065fe3af50d3a3eacd9cf38fb68791b93259d05ceac89347d06cb84bc796e.jpg)


La parité de $f$ implique que pour tout $n \in \mathbb{N}$ on a $b_n = 0$ . De plus, 

$$
a _ {0} = \frac {1}{\pi} \int_ {0} ^ {\pi} x \mathrm{d} x = \frac {\pi}{2}
$$

et pour $n\in \mathbb{N}^*$ 

$$
a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos (n x) \mathrm{d} x = \frac {2}{\pi} \int_ {0} ^ {\pi} x \cos (n x) \mathrm{d} x.
$$

En intégrant par parties, on obtient : 

$$
a _ {n} = \frac {2}{n \pi} [ x \sin (n x) ] _ {0} ^ {\pi} - \frac {2}{n \pi} \int_ {0} ^ {\pi} \sin (n x) d x = \frac {2}{\pi n ^ {2}} (\cos (n \pi) - 1).
$$

On a donc $a_{n}=0$ si $n$ est pair et non nul et $a_{n}=-\frac{4}{n^{2}\pi}$ si $n$ est impair. La série de Fourier de $f$ est donc 

$$
\mathcal {S} _ {F} (f) (x) = \frac {\pi}{2} - \sum_ {k \in \mathbb {N}} \frac {4}{(2 k + 1) ^ {2} \pi} \cos ((2 k + 1) x).
$$

Puisque $f$ est continue et dérivable par morceaux sur $\mathbb{R}$ , d'après le théorème de Dirichlet la série de Fourier de $f$ converge vers $f(x)$ pour tout $x\in\mathbb{R}$ , i.e. 

$$
\forall x \in \mathbb {R} \quad f (x) = \frac {\pi}{2} - \sum_ {n = 0} ^ {+ \infty} \frac {4}{(2 n + 1) \pi} \cos ((2 n + 1) x).
$$

En prenant $x = 0$ , on obtient à nouveau la relation obtenue dans l'exemple précédent : 

$$
\sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) ^ {2}} = \frac {\pi^ {2}}{8}.
$$

Par ailleurs, l'égalité de Parseval nous donne : 

$$
\frac {\pi^ {2}}{2} + \frac {1 6}{\pi^ {2}} \sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) ^ {4}} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) ^ {2} \mathrm{d} x = \frac {2}{\pi} \int_ {0} ^ {\pi} x ^ {2} \mathrm{d} x = \frac {2}{3} \pi^ {2}.
$$

On en déduit la relation : 

$$
\boxed {\sum_ {n = 0} ^ {+ \infty} \frac {1}{(2 n + 1) ^ {4}} = \frac {\pi^ {4}}{9 6}}
$$

Reprenant l'approche utilisée dans l'exemple précédent, désignons par $(S_n)_n$ la suite des sommes partielles associée à la série $\sum_{n\geqslant 1}\frac{1}{n^4}$ qui est une série de Riemann convergente et par $(T_n)_n$ la suite des sommes partielles associée à la série $\sum_{n}\frac{1}{(2n + 1)^{4}}$ . Pour tout $n\in \mathbb{N}^*$ , on a 

$$
S _ {2 n + 1} = \sum_ {k = 0} ^ {2 n + 1} \frac {1}{k ^ {4}} = \sum_ {p = 0} ^ {n} \frac {1}{(2 p) ^ {4}} + \sum_ {p = 0} ^ {n} \frac {1}{(2 p + 1) ^ {4}} = \frac {1}{1 6} S _ {n} + T _ {n}.
$$

Comme $\sum_{n} \frac{1}{(2n+1)^{2}}$ a pour somme $\frac{1}{96}\pi^{4}$ , la suite $(T_{n})_{n}$ converge vers $\frac{1}{96}\pi^{4}$ . Par ailleurs, puisque la suite de terme général $S_{2n+1}$ est extraite de la suite $(S_{n})_{n}$ qui converge vers la somme $S$ de la série $\sum_{n\geqslant 1} \frac{1}{n^{4}}$ , ces deux suites ont la même limite. On en déduit que $S = \frac{1}{16}S + \frac{1}{96}\pi^{4}$ ce qui donne $\frac{15}{16}S = \frac{1}{96}\pi^{4}$ . On en conclut que 

$$
\boxed {\sum_ {n = 1} ^ {+ \infty} \frac {1}{n ^ {4}} = \frac {\pi^ {4}}{9 0}}
$$

On pourra consulter l'exercice 6.4 pour une autre manière d'obtenir la valeur des sommes $\sum_{n=1}^{+\infty} 1/n^p$ lorsque $p$ est un entier pair. 

Remarque On sait très peu de chose sur les valeurs de $\sum_{n=1}^{+\infty}\frac{1}{n^{p}}$ lorsque p est un entier impair. Ainsi, il a fallu attendre 1979 pour que soit démontré par Roger Apéry $^{(28)}$ le fait que $\sum_{n=1}^{+\infty}1/n^{3}$ est un nombre irrationnel. 

## 6.3 Exercices de synthèse

## Exercice 6.4 Calcul de valeurs de la fonction $\zeta$ de Riemann

On s'intéresse au calcul de la valeur prise par la fonction $\zeta$ de Riemann $\zeta: x \mapsto \sum_{n=1}^{+\infty} n^{-x}$ en $x = 2k$ où $k \in \mathbb{N}^*$ . On pourra consulter l'exercice 2.10 p. 96 pour l'étude de quelques propriétés de la fonctions $\zeta$ de Riemann. 

1 - Pour $t \in \mathbb{R} \setminus \mathbb{Z}$ fixé, on considère l'application $2\pi$ -périodique $f$ définie par $f(x) = \cos(tx)$ pour tout $x \in] - \pi, \pi]$ . 

a) Calculer les coefficients de Fourier de $f$ et donner l'expression de la série de Fourier de $f$ . 

b) Indiquer sur quel ensemble la série de Fourier de $f$ converge vers $f$ . 

c) En déduire que pour tout $t \in \mathbb{R} \setminus \mathbb{Z}$ on a $^{(29)}$ 

$$
\cot \mathrm{an} (\pi t) = \frac {1}{\pi} \left(\frac {1}{t} - \sum_ {n = 1} ^ {+ \infty} \frac {2 t}{n ^ {2} - t ^ {2}}\right)
$$

puis que pour tout $x \in \mathbb{R} \setminus \pi\mathbb{Z}$ on a: $x \cot(x) = 1 - \sum_{n=1}^{+\infty} \frac{2x^2}{n^2\pi^2 - x^2}$ . 

2 - a) Pour $n \in \mathbb{N}^*$ fixé, on définit l'application $g_n : x \in] - \pi, \pi[\mapsto \frac{x^2}{n^2\pi^2 - x^2}$ . Montrer que le développement en série entière de $g_n$ dans un voisinage de l'origine est $\sum_{k=1}^{+\infty}(n\pi)^{-2k} x^{2k}$ et indiquer le rayon de convergence de cette série entière. 

b) Pour $N \in \mathbb{N}^*$ ;, on définit $S_N : x \in ] - \pi, \pi[ \mapsto \sum_{n=1}^{N} \frac{2x^2}{n^2\pi^2 - x^2}$ . Montrer que le développement en série entière de $S_N$ dans un voisinage de l'origine que l'on précisera est $2\sum_{k=1}^{+\infty} \frac{1}{\pi^{2k}} \zeta_N(2k)x^{2k}$ où $\zeta_N : x \mapsto \sum_{n=1}^{N} n^{-x}$ . 

3 - a) Soit $T: x \in ] - \pi, \pi[ \mapsto 2 \sum_{n=1}^{+\infty} \zeta(2n) \frac{x^{2n}}{\pi^{2n}};$ montrer que pour tout $x \in ] - \pi, \pi[$ on a $\lim_{N \to +\infty} |T(x) - S_N(x)| = 0$ . 

b) En déduire que: $x \cot \mathrm{x} = 1 - 2 \sum_{n=1}^{+\infty} \zeta(2n) \frac{x^{2n}}{\pi^{2n}}$ pour tout $x \in ]-\pi, \pi[$ . 

c) On a effectué le calcul suivant avec MAPLE : 

> taylor(x*cot(x), x=0,9); 

$$
1 - \frac {1}{3} x ^ {2} - \frac {1}{4 5} x ^ {4} - \frac {2}{9 4 5} x ^ {6} - \frac {1}{4 7 2 5} x ^ {8} + \mathcal {O} _ {0} (x ^ {1 0})
$$

Déduire, en le justifiant, les valeurs de $\zeta(2)$ , $\zeta(4)$ , $\zeta(6)$ et $\zeta(8)$ . 

## Exercice 6.5 Phénomène de Gibbs

Au voisinage d'un point où une fonction $f$ présente une discontinuité, les valeurs prises par les sommes partielles $S_n$ de la série de Fourier de $f$ oscillent autour de la valeur vers laquelle elles doivent converger et l'augmentation de l'ordre $n$ de la somme partielle considérée ne diminue pas l'amplitude de l'oscillation contrairement à ce que l'intuition pourrait suggérer. Au contraire, l'écart reste toujours supérieur à une valeur seuil, aussi grand soit l'ordre de la somme partielle. Toutefois, l'oscillation s'effectue sur des intervalles de plus en plus petits. Ce phénomène, appelé « phénomène de Gibbs », fait l'objet de l'étude effectuée dans cet exercice. Il fut pour la première fois expliqué du point de vue mathématique par J.W. Gibbs $^{(30)}$ en 1899. Ce phénomène reflète les difficultés qu'il y a à approcher une fonction discontinue par une suite de polynômes trigonométriques (qui sont des fonctions continues). Ce phénomène est également lié au fait que la décroissance quand $n$ tend vers l'infini des coefficients de Fourier d'une fonction est contrôlée par la régularité de cette fonction. Les fonctions très régulières ont des coefficients de Fourier qui décroissent très rapidement quand $n$ augmente, tandis que les fonctions discontinues ont des coefficients de Fourier qui décroissent très lentement. 

Pour répondre aux questions qui suivent, on aura recours à MAPLE à chaque fois que cela sera possible, en particulier pour effectuer tous les calculs longs et fastidieux. Toutefois, les résultats proposés devront être en totalité justifiés et basés sur un raisonnement rigoureux. 

On considère la fonction $2\pi$ -périodique et impaire définie par $f(0) = 0$ et par $f(x) = \frac{1}{2}(\pi - x)$ pour $x \in]0, \pi[$ . 

1 - a) Déterminer la série de Fourier de $f$ . 

b) Représenter graphiquement sur l'intervalle $[-2\pi, 2\pi]$ les sommes partielles de la série de Fourier de f correspondant aux rangs 6, 12 et 24 ainsi que f. Qu'observe-t-on? 

On considère la suite de fonctions $(S_n)_n$ définie pour $n \in \mathbb{N}^*$ par : 

$$
S _ {n}: x \in [ - \pi , \pi ] \longmapsto \sum_ {k = 1} ^ {n} \frac {\sin (k x)}{k}.
$$

2 - a) Vers quelle fonction converge la suite de fonctions $(S_n)_n$ ? Quel type de convergence a-t-on? 

b) Montrer que pour tout $x \neq 0$ on a 

$$
S _ {n} ^ {\prime} (x) = \frac {\sin (n x / 2) \cos ((n + 1) x / 2)}{\sin (x / 2)}.
$$

Que vaut $S_{n}^{\prime}(0)$ ? 

c) Résoudre l'équation $S_{n}^{\prime}(x)=0$ sur $[0,\pi]$ . 

Pour $k \in \mathbb{N}$ , on note $u_k = 2k\pi / n$ , $v_k = (2k + 1)\pi / (n + 1)$ et $t_k = (u_k + v_k) / 2$ , $s_k = (v_k + u_{k+1}) / 2$ . 

d) Déterminer le signe de $S_n'(t_k)$ et de $S_n'(s_k)$ pour tout $k \in \mathbb{N}$ avec $k < n/2$ . 

e) Donner le tableau de variation de $S_{n}$ . 

L'entier $n$ étant fixé, on notera que le tableau de variation indique que les maxima relatifs de $S_{n}(x)$ sur $[0,\pi]$ sont les réels $m_{k}^{(n)} = S_{n}(v_{k})$ où $k\in \mathbb{N}$ est tel que $k\leqslant n / 2$ . 

3 - a) Montrer que pour tout $k \in \mathbb{N}^*$ tel que $k \leqslant n/2$ on a 

$$
m _ {k} ^ {(n)} - m _ {k - 1} ^ {(n)} = \int_ {v _ {k - 1}} ^ {v _ {k}} \frac {\sin (\frac {1}{2} n t) \cos (\frac {1}{2} (n + 1) t)}{\sin (\frac {1}{2} t)} d t.
$$

b) En déduire que pour tout $k \in \mathbb{N}^*$ tel que $k \leqslant n/2$ on a 

$$
m _ {k} ^ {(n)} - m _ {k - 1} ^ {(n)} \leqslant \frac {1}{\sin (\frac {1}{2} v _ {k - 1})} \int_ {v _ {k - 1}} ^ {v _ {k}} \sin \left(\frac {1}{2} n t\right) \cos \left(\frac {1}{2} (n + 1) t\right) d t.
$$

c) Montrer que 

$$
\int_ {v _ {k - 1}} ^ {v _ {k}} \sin \left(\frac {1}{2} n t\right) \cos \left(\frac {1}{2} (n + 1) t\right) \mathrm{d} t = 2 \left(\frac {(- 1) ^ {2 k + 1}}{2 n + 1} - 1\right) \sin \left(\frac {k}{n + 1} \pi\right) \sin \left(\frac {1}{2 (n + 1)} \pi\right)
$$

d) En déduire que la suite $(m_k^{(n)})_{k\in \{0,\dots ,\mathbf{E}(n / 2)\}}$ est strictement décroissante. 4 - On considère la suite $(\mu_n)_n$ de terme général $\mu_{n} = \sup_{x\in [0, \pi]}\mathcal{S}_{n}(x)$ . 

a) Montrer que $\mu_n = m_0^{(n)}$ . 

b) En déduire que la suite $(\mu_n)_n$ tend vers $I = \int_0^\pi \frac{\sin(t)}{t} dt$ . (Indication: on pourra interpréter $\mu_n$ comme une somme de Riemann $^{(31)}$ .) 

c) Calculer une valeur approchée de I. 

5 - Comparer les valeurs de 

$$
\sup _ {x \in [ 0, \pi ]} \left(\lim _ {n \rightarrow + \infty} S _ {n} (x)\right) \quad \text { et } \quad \lim _ {n \rightarrow + \infty} \left(\sup _ {x \in [ 0, \pi ]} S _ {n} (x)\right).
$$

et interpréter les résultats obtenus relativement au phénomène de Gibbs. 

## 6.4 Solutions des exercices

## SOLUTION DE L'EXERCICE 6.1

En effectuant le changement de variable y = x/2, on obtient 

$$
a _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | \sin (x / 2) | \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} | \sin (y) | \mathrm{d} y = \frac {1}{\pi} \int_ {0} ^ {\pi} \sin (y) \mathrm{d} y = \frac {2}{\pi}.
$$

De la même manière, pour $n \in \mathbb{N}^{*}$ on a 

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} | \sin (x / 2) | \cos (n x) d x = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin (y) \cos (2 n y) d y.
$$

Comme $\sin (y)\cos (2ny) = \frac{1}{2}\sin (y - 2ny) + \frac{1}{2}\sin (y + 2ny)$ , on obtient: 

$$
\begin{array}{r c l} a _ {n} & = & - \frac {1}{\pi} \int_ {0} ^ {\pi} \sin ((2 n - 1) y) \mathrm{d} y + \frac {1}{\pi} \int_ {0} ^ {\pi} \sin ((2 n + 1) y) \mathrm{d} y \\ & = & \frac {1}{\pi} \left[ \frac {1}{2 n - 1} \cos ((2 n - 1) y) \right] _ {0} ^ {\pi} - \frac {1}{\pi} \left[ \frac {1}{2 n + 1} \cos ((2 n + 1) y) \right] _ {0} ^ {\pi}. \end{array}
$$

Compte tenu du fait que $\cos((2n - 1)\pi) = \cos((2n + 1)\pi) = -1$ , on obtient $a_{n} = -\frac{4}{\pi(4n^{2} - 1)}$ . Par ailleurs, pour $n \in \mathbb{N}^{*}$ , on a 

$$
{b _ {n}} = {\frac {1}{\pi} \int_ {0} ^ {2 \pi} | \sin (x / 2) | \sin (n x) \mathrm{d} x = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin (y) \sin (2 n y) \mathrm{d} y.}
$$

Comme $\sin (y)\sin (2ny) = \frac{1}{2}\cos (2ny - y) - \frac{1}{2}\sin (2ny + y)$ , on obtient 

$$
\begin{array}{r c l} b _ {n} & = & \frac {1}{\pi} \int_ {0} ^ {\pi} \cos ((2 n - 1) y) \mathrm{d} y - \frac {1}{\pi} \int_ {0} ^ {\pi} \cos ((2 n + 1) y) \mathrm{d} y \\ & = & \frac {1}{\pi} \left[ \frac {1}{2 n - 1} \sin ((2 n - 1) y) \right] _ {0} ^ {\pi} - \frac {1}{\pi} \left[ \frac {1}{2 n + 1} \sin ((2 n + 1) y) \right] _ {0} ^ {\pi} = 0. \end{array}
$$

Nous verrons ultérieurement (voir le corollaire 6.1 p. 315) que ce dernier résultat était prévisible puisque la fonction f est paire. 

## SOLUTION DE L'EXERCICE 6.2

Appliquons la formule de Dirichlet à la fonction constante égale à 1 (qui est bien une application $2\pi$ -périodique et Riemann-intégrable sur $[0, 2\pi]$ ); pour tout $n \in \mathbb{N}$ 

$$
\int_ {0} ^ {\pi} \frac {\sin ((2 n + 1) \frac {t}{2})}{\sin (\frac {t}{2})} \mathrm{d} t = \pi S _ {n} (0),
$$

où $S_{n}$ désigne le $n$ -ième terme de la suite des sommes partielles associée à la série de Fourier de la fonction constante égale à 1. Calculons les coefficients de Fourier de cette fonction. Pour tout $n \in \mathbb{N}^{*}$ , on a 

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} \cos (n x) \mathrm{d} x = \left[ \frac {1}{\pi n} \sin (n x) \right] _ {0} ^ {2 \pi} = 0,
$$

$$
{b _ {n}} = {\frac {1}{\pi} \int_ {0} ^ {2 \pi} \sin (n x) \mathrm{d} x = \left[ - \frac {1}{\pi n} \cos (n x) \right] _ {0} ^ {2 \pi} = 0.}
$$

De plus, $a_0 = \frac{1}{2\pi} \int_0^{2\pi} 1 \, \mathrm{d}x = 1$ . On en déduit que $S_n(x) = a_0 = 1$ ce qui permet d'établir la formule. 

## SOLUTION DE L'EXERCICE 6.3

Pour tout $n\in\mathbb{N}^{*}$ , on obtient en intégrant par parties 

$$
\begin{array}{r c l} \pi b _ {n} & = & \int_ {0} ^ {2 \pi} f (x) \sin (n x) \mathrm{d} x \\ & = & \left[ - \frac {1}{n} f (x) \cos (n x) \right] _ {0} ^ {2 \pi} + \frac {1}{n} \int_ {0} ^ {2 \pi} f ^ {\prime} (x) \cos (n x) \mathrm{d} x \\ & = & \frac {1}{n} \int_ {0} ^ {2 \pi} f ^ {\prime} (x) \cos (n x) \mathrm{d} x. \end{array}
$$

Comme $f$ est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$ , l'application $f'$ est continue sur l'intervalle fermé et borné $[0, 2\pi]$ ; par conséquent, l'application $f'$ est bornée $^{(32)}$ et atteint ses bornes sur $[0, 2\pi]$ . Notons $M = \sup_{x \in [0, 2\pi]} |f'(x)|$ ; on a 

$$
\left| \pi b _ {n} \right| \leqslant \frac {1}{n} \int_ {0} ^ {2 \pi} \underbrace {\left| f ^ {\prime} (x) \right|} _ {\leqslant M} \underbrace {\left| \cos (n x) \right|} _ {\leqslant 1} \mathrm{d} x \leqslant \frac {2 \pi}{n} M.
$$

Par le théorème d'encadrement, on en déduit que la suite $(b_n)_n$ converge vers 0. On procède de même pour montrer que la suite $(a_n)_n$ converge vers 0. 

## SOLUTION DE L'EXERCICE 6.4

1 - a) Comme $f$ est une fonction paire, les coefficients $b_{n} = \frac{1}{\pi}\int_{0}^{2\pi}f(x)\sin (nx)\mathrm{d}x$ sont nuls. De plus, 

$$
a _ {0} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t x) \mathrm{d} x = \left[ \frac {1}{\pi t} \sin (t x) \right] _ {0} ^ {\pi} = \frac {1}{\pi t} \sin (\pi t)
$$

et pour tout $n \in \mathbb{N}^*$ on a 

$$
\begin{array}{r c l} a _ {n} & = & \frac {2}{\pi} \int_ {0} ^ {\pi} \cos (t x) \cos (n x) \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} \bigl (\cos ((n + t) x) + \cos ((n - t) x) \bigr) \mathrm{d} t \\ & = & \Big [ \frac {1}{\pi (n + t)} \sin ((n + t) x) + \frac {1}{\pi (n - t)} \sin ((n - t) x) \Big ] _ {0} ^ {\pi} \\ & = & \frac {1}{\pi (n + t)} \sin ((n + t) \pi) + \frac {1}{\pi (n - t)} \sin ((n - t) \pi). \end{array}
$$

Or, pour tout $\alpha \in \mathbb{R}$ on a $\sin (\alpha + n\pi) = (-1)^n\sin (\alpha)$ , donc 

$$
a _ {n} = \frac {(- 1) ^ {n}}{\pi} \sin (\pi t) \left(\frac {1}{n + t} - \frac {1}{n - t}\right) = \frac {(- 1) ^ {n}}{\pi} \sin (\pi t) \frac {2 t}{n ^ {2} - t ^ {2}}.
$$

La série de Fourier de f est donc 

$$
\mathcal {S} (f) (x) = \frac {1}{\pi t} \sin (\pi t) + \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n + 1}}{\pi} \frac {2 t}{n ^ {2} - t ^ {2}} \sin (\pi t) \cos (n x).
$$

b) La fonction $f$ est de classe $\mathcal{C}^{\infty}$ sur $[-\pi, \pi]$ et continue sur $\mathbb{R}$ car $\lim_{x \to -\pi^{+}} f(x) = \lim_{x \to \pi^{-}} = \cos(\pi t)$ . D'après le théorème de Dirichlet, on en déduit que la série de Fourier de $f$ converge simplement vers $f$ sur $\mathbb{R}$ . 

c) La série de Fourier de $f$ converge en $x = \pi$ vers $f(\pi)$ donc pour tout $t \in \mathbb{R} \setminus \mathbb{Z}$ , on a 

$$
\begin{array}{r c l} \cos (\pi t) & = & \frac {1}{\pi t} \sin (\pi t) + \sum_ {n = 1} ^ {+ \infty} \frac {(- 1) ^ {n + 1}}{\pi} \frac {2 t}{n ^ {2} - t ^ {2}} \sin (\pi t) \underbrace {\cos (n \pi)} _ {= (- 1) ^ {n}} \\ & = & \frac {1}{\pi} \sin (\pi t) \left(\frac {1}{t} - \sum_ {n = 1} ^ {+ \infty} \frac {2 t}{n ^ {2} - t ^ {2}}\right). \end{array}
$$

Pour tout $t \in \mathbb{R} \setminus \mathbb{Z}$ , on a $\sin(\pi t) \neq 0$ donc 

$$
\cot \mathrm{an} (\pi t) = \frac {\cos (\pi t)}{\sin (\pi t)} = \frac {1}{\pi} \left(\frac {1}{t} - \sum_ {n = 1} ^ {\infty} \frac {2 t}{n ^ {2} - t ^ {2}}\right)
$$

On déduit de la relation précédente que 

$$
\pi t \cot \mathrm{an} (\pi t) = 1 - \sum_ {n = 1} ^ {+ \infty} \frac {2 t ^ {2}}{n ^ {2} - t ^ {2}}.
$$

En effectuant le changement de variable $s = \pi t$ , pour $t \in \mathbb{R} \backslash \mathbb{Z}$ on a $s \in \mathbb{R} \setminus \pi \mathbb{Z}$ et 

$$
s \cot (s) = 1 - \sum_ {n = 1} ^ {+ \infty} \frac {2 s ^ {2}}{(n \pi) ^ {2} - s ^ {2}}.
$$

2 - a) Pour tout $x \in [-\pi, 0[\cup]0, \pi]$ on a 

$$
g _ {n} (x) = \frac {x ^ {2}}{n ^ {2} \pi^ {2}} \frac {1}{1 - \left(\frac {x}{n \pi}\right) ^ {2}}.
$$

Quand $x$ est a voisinage de 0, le réel $u = \left(\frac{x}{n\pi}\right)^2$ est au voisinage de 0. De plus, pour tout $u \in ] - 1, 1[$ , on a $\frac{1}{1 - u} = \sum_{k=0}^{+\infty} u^k$ donc 

$$
g _ {n} (x) = \frac {x ^ {2}}{n ^ {2} \pi^ {2}} \sum_ {k = 0} ^ {+ \infty} \left(\frac {x}{n \pi}\right) ^ {2 k} = \sum_ {k = 0} ^ {+ \infty} \left(\frac {x}{n \pi}\right) ^ {2 k + 2} = \sum_ {k = 1} ^ {+ \infty} \left(\frac {x}{n \pi}\right) ^ {2 k}.
$$

Le développement en série entière de $g_n$ au voisinage de 0 est donc $\sum_{k=1}^{+\infty} \left( \frac{x}{n\pi} \right)^{2k}$ et on a $g_n(x) = \sum_{k=1}^{+\infty} \left( \frac{x}{n\pi} \right)^{2k}$ pour tout $u = \frac{x}{n\pi}$ dans ] - 1, 1[ i.e. pour tout $x \in] - n\pi, n\pi[$ . Le rayon de convergence de la série est donc $R = n\pi$ . 

b) Pour tout $N \in \mathbb{N}^*$ et pour tout $x \in] - \pi, \pi[,$ on a 

$$
\begin{array}{r c l} S _ {N} (x) & = & 2 \sum_ {n = 1} ^ {N} g _ {n} (x) = 2 \sum_ {n = 1} ^ {N} \left(\sum_ {k = 1} ^ {+ \infty} \left(\frac {x}{n \pi}\right) ^ {2 k}\right) \\ & = & 2 \sum_ {k = 1} ^ {+ \infty} \left(\sum_ {n = 1} ^ {N} \left(\frac {x}{n \pi}\right) ^ {2 k}\right) = 2 \sum_ {k = 1} ^ {+ \infty} \frac {1}{\pi^ {2 k}} \left(\sum_ {n = 1} ^ {N} \frac {1}{n ^ {2 k}}\right) x ^ {2 k} \\ & = & 2 \sum_ {k = 1} ^ {+ \infty} \frac {1}{\pi^ {2 k}} \zeta_ {N} (2 k) x ^ {2 k} \end{array}
$$

où $\zeta_N: t \mapsto \sum_{n=1}^{N} \frac{1}{n^t}$ . Le rayon de convergence de la série entière $\sum_{k=1}^{+\infty} \frac{1}{\pi^{2k}} \zeta_N(2k) x^{2k}$ vaut $\pi \operatorname{car}^{(33)}$ on a effectué la somme de $N$ séries entières de rayon de convergence $\pi, 2\pi, \ldots, N\pi$ tous distincts dont le minimum est $\pi$ . 

3 - a) On obtient, en utilisant le développement en série entière de $S_{N}$ établi à la question précédente, que pour $x \in] - \pi$ , $\pi[$ : 

$$
\begin{array}{r c l} S _ {N} (x) - T (x) & = & 2 \sum_ {n = 1} ^ {+ \infty} \zeta_ {N} (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}} - 2 \sum_ {n = 1} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}} \\ & = & 2 \left(\sum_ {n = 1} ^ {+ \infty} \bigl (\zeta_ {N} (2 n) - \zeta (2 n) \bigr) \frac {x ^ {2 n}}{\pi^ {2 n}}\right). \end{array}
$$

On a $\zeta_N(2n) - \zeta(2n) = \sum_{k=1}^{N} \frac{1}{k^{2n}} - \sum_{k=1}^{+\infty} \frac{1}{k^{2n}} = \sum_{k=N+1}^{+\infty} \frac{1}{k^{2n}} = \lim_{p \to +\infty} \sum_{k=N+1}^{p} \frac{1}{k^{2n}}$ . 

De plus, la fonction $\psi : t \mapsto 1 / t^{2n}$ étant décroissante sur $]0, +\infty[$ , on a ${}^{(34)}$ pour tout $k \in \mathbb{N}^*$ : 

$$
{\frac {1}{(k + 1) ^ {2 n}}} \leqslant \int_ {k} ^ {k + 1} {\frac {1}{t ^ {2 n}}} \mathrm{d} t \leqslant {\frac {1}{k ^ {2 n}}}.
$$

On en déduit que : 

$$
\underbrace {\sum_ {k = N + 1} ^ {p} \int_ {k} ^ {k + 1} \frac {1}{t ^ {2 n}} \mathrm{d} t} _ {= \int_ {N + 1} ^ {P + 1} \frac {1}{t ^ {2 n}} \mathrm{d} t} \leqslant \sum_ {k = N + 1} ^ {P} \frac {1}{k ^ {2 n}} \leqslant \underbrace {\sum_ {k = N + 1} ^ {p} \int_ {k - 1} ^ {k} \frac {1}{t ^ {2 n}} \mathrm{d} t} _ {= \int_ {N} ^ {P} \frac {1}{t ^ {2 n}} \mathrm{d} t}
$$

En considérant la limite quand $P$ tend vers $+\infty$ , on obtient pour tout $n \in \mathbb{N}^*$ , 

$$
\begin{array}{l l} \underbrace {\int_ {N} ^ {+ \infty} \frac {1}{t ^ {2 n}} \mathrm{d} t} _ {= \frac {1}{2 n - 1} \frac {1}{(N + 1) ^ {2 n - 1}}} & \leqslant \zeta_ {N} (2 n) - \zeta (2 n) \leqslant \\ & = \underbrace {\int_ {N + 1} ^ {+ \infty} \frac {1}{t ^ {2 n}} \mathrm{d} t} _ {= \frac {1}{2 n - 1} \frac {1}{N ^ {2 n - 1}}} \end{array}
$$

Pour tout $n \in \mathbb{N}^*$ on a donc $0 \leqslant \zeta_N(2n) - \zeta(2n) \leqslant 1/N$ car la suite de terme général $v_n = 1/(2n-1)N^{2n-1}$ est une suite décroissante qui est majorée par $v_1 = 1/N$ . On en déduit que pour tout $x \in ]-\pi, \pi[$ et tout $n \in \mathbb{N}^*$ , on a 

$$
0 \leqslant (\zeta_ {N} (2 n) - \zeta (2 n)) \frac {x ^ {2 n}}{\pi^ {2 n}} \leqslant \frac {1}{N} \frac {x ^ {2 n}}{\pi^ {2 n}}
$$

ce qui implique que 

$$
0 \leqslant T (x) - S _ {N} (x) \leqslant \frac {1}{N} \sum_ {n = 1} ^ {+ \infty} \left(\frac {x}{\pi}\right) ^ {2 n}.
$$

Le théorème d'encadrement indique alors que $\lim_{N\to +\infty}S_N(x) = T(x)$ pour tout $x\in ] - \pi ,\pi [.$ Puisque $\lim_{N\to +\infty}S_N(x) = \sum_{n = 1}^{+\infty}\frac{2x^2}{n^2\pi^2 - x^2}$ on en conclut que pour tout $x\in ] - \pi ,\pi [$ on a 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {2 x ^ {2}}{n ^ {2} \pi^ {2} - x ^ {2}} = 2 \sum_ {n = 1} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}}.
$$

b) Pour $x \in ] - \pi, \pi[$ , on a : $x \cot (x) = 1 - \sum_{n=1}^{+\infty} \frac{2x^2}{n^2\pi^2 - x^2}$ et d'après ce qui précède 

$$
\sum_ {n = 1} ^ {+ \infty} \frac {2 x ^ {2}}{n ^ {2} \pi^ {2} - x ^ {2}} = 2 \sum_ {n = 1} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}}.
$$

On en déduit que pour tout $x \in] - \pi, \pi[,$ on a 

$$
x \cot (x) = 1 - 2 \sum_ {n = 1} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}}.
$$

c) Calculons le développement limité en 0 de $\phi : x \mapsto x \cot(x)$ . Le développement limité en 0 à l'ordre 7 de la fonction sinus est : 

$$
\sin (x) = x - \frac {1}{3 !} x ^ {3} + \frac {1}{5 !} x ^ {5} - \frac {1}{7 !} x ^ {7} + \mathcal {O} _ {0} (x ^ {7}).
$$

On en déduit que : 

$$
\frac {\sin (x)}{x} = \underbrace {1 - \frac {1}{3 !} x ^ {2} + \frac {1}{5 !} x ^ {4} - \frac {1}{7 !} x ^ {6}} _ {= Q (x)} + \mathcal {O} _ {0} (x ^ {6}).
$$

Le développement limité en 0 à l'ordre 6 de la fonction cosinus est : 

$$
\cos (x) = \underbrace {1 - \frac {1}{2 !} x ^ {2} + \frac {1}{4 !} x ^ {4} - \frac {1}{6 !} x ^ {6}} _ {= P (x)} + \mathcal {O} _ {0} (x ^ {6}).
$$

Pour tout $x \in ] - \pi, \pi[$ , on a $x \cot (x) = \cos (x) / (\sin (x) / x)$ . La partie régulière du développement limité à l'ordre 6 au voisinage de 0 de la fonction $\phi$ s'obtient donc en effectuant la division selon les puissances croissantes de $P$ par $Q$ à l'ordre 6. On obtient : 

$$
x \cot (x) = 1 - \frac {1}{3} x ^ {2} - \frac {1}{4 5} x ^ {4} - \frac {2}{9 4 5} x ^ {6} + \mathcal {O} _ {0} (x ^ {6}).
$$

Or, on a établi à la question précédente que pour tout $x \in] - \pi, \pi[,$ 

$$
x \cot \mathrm{an} (x) = 1 - 2 \sum_ {n = 1} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}} = 1 - \frac {2 \zeta (2)}{\pi^ {2}} x ^ {2} - \frac {2 \zeta (4)}{\pi^ {4}} x ^ {4} - \frac {2 \zeta (6)}{\pi^ {6}} x ^ {6} + R (x)
$$

$$
\mathrm{o} \grave {\mathrm{u}} R (x) = - 2 \sum_ {n = 4} ^ {+ \infty} \zeta (2 n) \frac {x ^ {2 n}}{\pi^ {2 n}} = - 2 x ^ {8} \sum_ {n = 0} ^ {+ \infty} \zeta (2 n + 8) \frac {x ^ {2 n}}{\pi^ {2 n + 8}} = \mathcal {O} _ {0} (x ^ {6}).
$$

Puisque 

et 

$$
\begin{array}{l} {x \cot (x) = 1 - \frac {1}{3} x ^ {2} - \frac {1}{4 5} x ^ {4} - \frac {2}{9 4 5} x ^ {6} + \mathcal {O} _ {0} (x ^ {6})} \\ {x \cot (x) = 1 - \frac {2 \zeta (2)}{\pi^ {2}} x ^ {2} - \frac {2 \zeta (4)}{\pi^ {4}} x ^ {4} - \frac {2 \zeta (6)}{\pi^ {6}} x ^ {6} + \mathcal {O} _ {0} (x ^ {6})} \end{array}
$$

et puisque le développement limité à un ordre fixé et en un point donné d'une fonction est unique, on en déduit que : 

$$
\frac {2 \zeta (2)}{\pi^ {2}} = \frac {1}{3} \quad \text { soit } \quad \zeta (2) = \frac {\pi^ {2}}{6},
$$

$$
\frac {2 \zeta (4)}{\pi^ {4}} = \frac {1}{4 5} \qquad \mathrm{soit} \qquad \zeta (4) = \frac {\pi^ {4}}{9 0},
$$

$$
\frac {2 \zeta (6)}{\pi^ {6}} = \frac {2}{9 4 5} \qquad \mathrm{soit} \qquad \zeta (6) = \frac {\pi^ {6}}{9 4 5}.
$$

On peut bien entendu poursuivre le développement limité à un ordre plus élevé et obtenir ainsi les valeurs de $\zeta(2k)$ pour $k \geqslant 4$ . 

## SOLUTION DE L'EXERCICE 6.5

1 - La fonction $f$ étant impaire, les coefficients $(a_{n})_{n}$ sont nuls et pour tout $n\in\mathbb{N}^{*}$ on a 

$$
b _ {n} = \frac {1}{\pi} \int_ {0} ^ {\pi} (\pi - x) \sin (n x) \mathrm{d} x = \int_ {0} ^ {\pi} \sin (n x) \mathrm{d} x - \frac {1}{\pi} \int_ {0} ^ {\pi} x \sin (n x) \mathrm{d} x.
$$

La première intégrale vaut 

$$
\int_ {0} ^ {\pi} \sin (n x) \mathrm{d} x = \left[ - \frac {1}{n} \cos (n x) \right] _ {0} ^ {\pi} = \frac {1}{n} - \frac {(- 1) ^ {n}}{n}.
$$

La seconde intégrale se calcule en effectuant une intégration par parties : 

$$
\int_ {0} ^ {\pi} x \sin (n x) \mathrm{d} x = \left[ - \frac {x}{n} \cos (n x) \right] _ {0} ^ {\pi} + \frac {1}{n} \int_ {0} ^ {\pi} \cos (n x) \mathrm{d} x = \frac {(- 1) ^ {n} \pi}{n}.
$$

On obtient $b_{n} = 1 / n$ pour tout $n \in \mathbb{N}^{*}$ . La série de Fourier de $f$ est donc 

$$
\mathcal {S} _ {F} (f) (x) = \sum_ {n = 1} ^ {+ \infty} \frac {1}{n} \sin (n x).
$$

Pour calculer les sommes partielles de la série de Fourier $\mathcal{S}_{F}(f)$ avec MAPLE, on peut utiliser la procédure suivante qui pour une fonction f donnée retourne la somme partielle SF d'ordre N. 

```txt
FScoef:=proc(f,N,SF)
local n,a0,a,b;
assume(n::integer): additionally(n>0):
a0:=(1/(2*Pi))*int(f(t),t=0..2*Pi):
    a:=n->simplify((1/Pi)*int(f(t)*cos(n*t),t=0..2*Pi)):
    b:=n->simplify((1/Pi)*int(f(t)*sin(n*t),t=0..2*Pi)):
    SF:=t->a0+sum(a(n)*cos(n*t)+b(n)*sin(n*t),n=1..N):
end proc: 
```

Pour visualiser les sommes partielles, on peut procéder de la manière suivante. 

```txt
> f:=x->piecewise(x>-2*Pi and x<0, (1/2)*(Pi+x), x>0 and x<2*Pi, (1/2)*(x-Pi));
> for i in [6,12,24] do FSecof(f,i,SF[i]): od:
> plot([f,SF[6]],-2*Pi..2*Pi,linestyle=[DOT,SOLID]);
plot([f,SF[12]],-2*Pi..2*Pi,linestyle=[DOT,SOLID]);
plot([f,SF[24]],-2*Pi..2*Pi,linestyle=[DOT,SOLID]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/ecb36d9fd4fa3e472f77c5f8e4d5130fdcef602605078cea07ac6b12d7ab5bc2.jpg)


On peut observer le phénomène de Gibbs : au voisinage des points de discontinuité $-\pi,0$ et $\pi$ , les valeurs prises par les sommes partielles de la série de Fourier oscillent autour de la valeur $\frac{\pi}{2}$ ou $-\frac{\pi}{2}$ . Par ailleurs, on peut observer qu'une augmentation de l'ordre de la somme partielle ne réduit pas l'amplitude de l'oscillation ; toutefois, l'oscillation s'effectue sur des intervalles de plus en plus petits. 

2 - a) La suite de fonctions $(S_n)_n$ correspond à la suite des sommes partielles associée à la série de Fourier de $f$ . La fonction $f$ est dérivable par morceaux sur $[- \pi, \pi]$ puisque sur chaque intervalle $]-\pi$ , 0[ et ]0, $\pi[$ elle est la restriction des fonctions affines $x \mapsto -\frac{1}{2} (\pi + x)$ et $x \mapsto \frac{1}{2} (\pi - x)$ . De plus, comme $f$ est continue sur $]-\pi$ , 0[ et sur ]0, $\pi[$ , d'après le théorème de Dirichlet (voir p. 322), pour tout $x \in] - \pi$ , 0[∪]0, $\pi[$ la série $S_F(f)(x)$ converge et a pour somme $f(x)$ . Pour $x = 0$ , la série $S_F(f)(0)$ a pour somme 

$$
\frac {1}{2} \lim _ {x \to 0 ^ {+}} f (x) + \frac {1}{2} \lim _ {x \to 0 ^ {-}} f (x) = 0 = f (0)
$$

et pour $x = \pi$ , la série $\mathcal{S}_F(f)(0)$ a pour somme 

$$
\frac {1}{2} \lim _ {x \to \pi^ {+}} f (x) + \frac {1}{2} \lim _ {x \to \pi^ {-}} f (x) = 0 = f (\pi).
$$

On en déduit que la série de Fourier de $f$ converge simplement sur $[-\pi, \pi]$ et a pour somme $f$ . La suite $(S_n)_n$ converge donc simplement sur $[-\pi, \pi]$ vers $f$ . 

La convergence de la série de Fourier de $f$ n'est pas uniforme sur $[- \pi, \pi]$ car $f$ n'est pas continue sur $[- \pi, \pi]$ . Comme pour tout $n \in \mathbb{N}^*$ , les fonctions $f_n: x \mapsto -\frac{1}{n} \sin(nx)$ sont continues sur $[- \pi, \pi]$ , si la convergence était uniforme, la somme de la série serait continue, voir le théorème 3.7 p. 135. 

b) L'application $S_{n}$ est dérivable sur $[-\pi, \pi]$ en tant que somme finie d'applications dérivables sur $[-\pi, \pi]$ . Pour tout $x \in [-\pi, \pi]$ on a $S_{n}'(x) = \sum_{k=1}^{n} \cos(kx)$ . On en déduit que $S_{n}'(0) = \sum_{k=1}^{n} \cos(0) = n$ . Pour $x \in [-\pi, 0[\cup]0, \pi]$ , en faisant intervenir les propriétés des sommes de progressions géométriques, on obtient : 

$$
S _ {n} ^ {\prime} (x) = \mathcal {R e} \left(\sum_ {k = 1} ^ {n} \mathrm{e} ^ {\mathrm{i} k x}\right) = \mathcal {R e} \left(\mathrm{e} ^ {\mathrm{i} x} \frac {1 - \mathrm{e} ^ {\mathrm{i} n x}}{1 - \mathrm{e} ^ {\mathrm{i} x}}\right) = \mathcal {R e} \left(\frac {1 - \mathrm{e} ^ {\mathrm{i} n x}}{\mathrm{e} ^ {- \mathrm{i} x} - 1}\right).
$$

On a 

$$
\frac {1 - \mathrm{e} ^ {\mathrm{i} n x}}{\mathrm{e} ^ {- \mathrm{i} x} - 1} = \frac {1 - \mathrm{e} ^ {\mathrm{i} n x}}{\cos (x) - 1 - \mathrm{i} \sin (x)}.
$$

En multipliant numérateur et dénominateur par $\cos (x) - 1 + \mathrm{i}\sin (x) = \mathrm{e}^{\mathrm{i}x} - 1$ , on obtient : 

$$
\frac {1 - \mathrm{e} ^ {\mathrm{i} n x}}{\mathrm{e} ^ {- \mathrm{i} x} - 1} = \frac {(1 - \mathrm{e} ^ {\mathrm{i} n x}) (\mathrm{e} ^ {\mathrm{i} x} - 1)}{(\cos (x) - 1) ^ {2} + \sin^ {2} (x)} = \frac {\mathrm{e} ^ {\mathrm{i} x} - 1 + \mathrm{e} ^ {\mathrm{i} n x} - \mathrm{e} ^ {\mathrm{i} (n + 1) x}}{2 (1 - \cos (x))}.
$$

La partie réelle de cette expression vaut 

$$
S _ {n} ^ {\prime} (x) = \frac {\cos (x) - 1 + \cos (n x) - \cos ((n + 1) x)}{2 (1 - \cos (x))}.
$$

En utilisant la formule $^{(35)}$ $\cos(a)-\cos(b)=-2\sin(\frac{a+b}{2})\sin(\frac{a-b}{2})$ , on obtient 

$$
\begin{array}{r c l} \cos (x) - 1 & = & - 2 \sin^ {2} (\frac {1}{2} x) \\ \cos (n x) - \cos ((n + 1) x) & = & 2 \sin ((n + \frac {1}{2}) x) \sin (\frac {1}{2} x) \end{array}
$$

ce qui nous donne 

$$
S _ {n} ^ {\prime} (x) = \frac {- \sin^ {2} (\frac {1}{2} x) + \sin ((n + \frac {1}{2}) x) \sin (\frac {1}{2} x)}{2 \sin^ {2} (\frac {1}{2} x)} = \frac {- \sin (\frac {1}{2} x) + \sin ((n + \frac {1}{2}) x)}{2 \sin (\frac {1}{2} x)}.
$$

En utilisant la formule $\sin(a) - \sin(b) = 2\sin(\frac{a-b}{2})\cos(\frac{a+b}{2})$ au numérateur avec $a = (n + \frac{1}{2})x$ et $b = \frac{1}{2}x$ , on obtient pour tout $x \in [-\pi, 0[\cup]0, \pi]$ 

$$
S _ {n} ^ {\prime} (x) = \frac {\sin (\frac {1}{2} n x) \cos (\frac {1}{2} (n + 1) x)}{\sin (\frac {1}{2} x)}.
$$

c) Comme $S_{n}^{\prime}(0) = n$ , pour $x \in [0, \pi]$ , on a $S_{n}^{\prime}(x) = 0$ si $x \in ]0, \pi]$ et si $\sin(\frac{1}{2}nx)\cos(\frac{1}{2}(n+1)x) = 0$ , i.e. $\sin(\frac{1}{2}nx) = 0$ ou $\cos(\frac{1}{2}(n+1)x) = 0$ . Or, 

$$
\left(\sin \left(\frac {1}{2} n x\right) = 0 \text {et} x \in ] 0, \pi ]\right) \Longleftrightarrow x \in \left\{\frac {2 k \pi}{n}; k \in \{1, \dots \mathrm{E} (\frac {n}{2}) \} \right\}
$$

et 

$$
\left(\cos \left(\frac {1}{2} (n + 1) x\right) = 0 \text {et} x \in ] 0, \pi ]\right) \Longleftrightarrow x \in \left\{\frac {(2 k + 1) \pi}{n + 1}; k \in \{0, \dots \mathrm{E} (\frac {n}{2}) \} \right\}.
$$

On en conclut que sur $[0, \pi]$ , l'ensemble des solutions de l'équation $S_n'(x) = 0$ est 

$$
\left\{\frac {2 k \pi}{n}, \frac {(2 k + 1) \pi}{n + 1}; k \in \{1, \dots \mathrm{E} (\frac {n}{2}) \} \right\} \cup \left\{\frac {\pi}{n + 1} \right\}.
$$

On ne peut pas dire que MAPLE soit très indiqué pour déterminer les zéros de $S_{n}^{\prime}(x)$ : 

> assume(n, integer); solve(sin(n*x/2)*cos((n+1)*x/2)=0,x); 

$$
0, \frac {\pi}{n + 1}
$$

d) Remarquons que pour $k \in \{0, \ldots, \mathrm{E}(n/2)\}$ , les réels $s_k$ et $t_k$ appartiennent à $[0, \pi]$ . Pour $x \in [0, \pi]$ , on a $\sin(x/2) \geqslant 0$ et le signe de $S_n'(x)$ est celui du numérateur $T_n(x) = \sin(\frac{1}{2}nx) \cos(\frac{1}{2}(n+1)x)$ . Pour déterminer le signe de $S_n(t_k)$ et celui de $T_n(t_k)$ , on peut avoir recours à MAPLE. 

> u:= k->2*k*Pi/n: v:=k->(2*k+1)*Pi/(n+1): 

$$
> t := k - > (u (k) + v (k)) / 2: s := k - > (u (k + 1) + v (k)) / 2:
$$

$$
> \mathrm{Tn} := (\mathrm{n}, \mathrm{x}) - > \sin (\mathrm{n} * \mathrm{x} / 2) * \cos ((\mathrm{n} + 1) * \mathrm{x} / 2)
$$

> simplify(Tn(n,t(k))); 

$$
\sin \left(\pi \frac {4 n k + n + 2 k}{4 (n + 1)}\right) \cos \left(\pi \frac {4 n k + n + 2 k}{4 n}\right)
$$

> simplify(Tn(n,s(k))); 

$$
\sin \left(\pi \frac {4 n k + 2 k + 3 n + 2}{4 (n + 1)}\right) \cos \left(\pi \frac {4 n k + 2 k + 3 n + 2}{4 n}\right)
$$

Posons $a_{nk} = \frac{\pi}{4}\frac{2k(2n + 1) + n}{n + 1}$ et $b_{nk} = \frac{\pi}{4}\frac{2k(2n + 1) + n}{n}$ ; on a 

$$
\begin{array}{l} T _ {n} (t _ {k}) = \sin (a _ {n k}) \cos (b _ {n k}), \\ T _ {n} (s _ {k}) = \sin \left(a _ {n k} + \frac {\pi}{2}\right) \cos \left(b _ {n k} + \frac {\pi}{2 n} + \frac {\pi}{2}\right) = - \cos (a _ {n k}) \sin \left(b _ {n k} + \frac {\pi}{2 n}\right). \end{array}
$$

On peut remarquer que l'on a aussi $a_{nk} = k\pi + \alpha_{nk}$ et $b_{nk} = k\pi + \beta_{nk}$ où 

$$
\alpha_ {n k} = \frac {\pi}{4} \frac {n - 2 k}{n + 1} \quad \text {et} \quad \beta_ {n k} = \frac {\pi}{4} \frac {n + 2 k}{n}.
$$

Comme pour tout réel $\theta$ , on a $\sin(\theta + k\pi) = (-1)^{k} \sin(\theta)$ et $\cos(\theta + k\pi) = (-1)^{k} \cos(\theta)$ , on en déduit que : 

$$
T _ {n} (t _ {k}) = \sin (\alpha_ {n k}) \cos (\beta_ {n k}) \quad \text { et } \quad T _ {n} (s _ {k}) = - \cos (\alpha_ {n k}) \sin \left(\beta_ {n k} + \frac {\pi}{2 n}\right).
$$

Comme $k < \frac{n}{2}$ , on a $\alpha_{nk} = \frac{\pi}{4} \frac{n-2k}{n+1} \in ]0, \frac{\pi}{4}]$ et $\beta_{nk} = \frac{\pi}{4} \frac{n+2k}{n} \in [\frac{\pi}{4}, \frac{\pi}{2}]$ . De plus $\beta_{nk} + \frac{\pi}{2n} \in [\frac{\pi}{4}, \pi[$ . On en déduit d'une part que $\sin (\alpha_{nk}) > 0$ , $\cos (\beta_{nk}) > 0$ et d'autre part que $\cos (\alpha_{nk}) > 0$ , $\sin (\beta_{nk} + \frac{\pi}{2n}) > 0$ . On en conclut que $T_n(t_k) > 0$ et $T_n(s_k) < 0$ pour tout $k \in \mathbb{N}$ avec $k < \frac{n}{2}$ . 

e) On déduit de l'étude précédente le tableau de variation suivant pour $S_{n}$ sur $[0, \pi]$ : 

<table><tr><td>x</td><td>0</td><td><eq>t_0</eq></td><td><eq>v_0</eq></td><td><eq>s_0</eq></td><td><eq>u_1</eq></td><td><eq>t_1</eq></td><td><eq>v_1</eq></td><td>...</td><td><eq>u_m</eq></td><td><eq>t_m</eq></td><td><eq>v_m</eq></td><td></td><td><eq>\pi</eq></td></tr><tr><td><eq>S_n&#x27;(x)</eq></td><td>n</td><td>+</td><td>0</td><td>-</td><td>0</td><td>+</td><td>0</td><td>...</td><td>0</td><td>+</td><td>0</td><td>-</td><td></td></tr><tr><td><eq>S_n(x)</eq></td><td>0</td><td><eq>\nearrow</eq></td><td></td><td><eq>\searrow</eq></td><td></td><td><eq>\nearrow</eq></td><td></td><td></td><td></td><td><eq>\nearrow</eq></td><td></td><td><eq>\searrow</eq></td><td>0</td></tr></table>

où on a posé $m = \operatorname{E}(n/2)$ . Le tableau de variation indique que les maxima relatifs de $S_n(x)$ sont les réels $m_k^{(n)} = S_n(v_k)$ où $k \in \mathbb{N}$ est tel que $k \leqslant n/2$ . 3 - a) Soit $k \in \mathbb{N}^*$ tel que $k \leqslant n/2$ ; on a 

$$
\begin{array}{r c l} m _ {k} ^ {(n)} - m _ {k - 1} ^ {(n)} & = & S _ {n} (v _ {k}) - S _ {n} (v _ {k - 1}) = \int_ {v _ {k _ {1}}} ^ {v _ {k}} S _ {n} ^ {\prime} (t) \mathrm{d} t \\ & = & \int_ {v _ {k - 1}} ^ {v _ {k}} \frac {\sin (\frac {1}{2} n t) \cos (\frac {1}{2} (n + 1) t)}{\sin (\frac {1}{2} t)} \mathrm{d} t. \end{array}
$$

b) Pour tout $k \in \mathbb{N}^*$ tel que $k \leqslant n/2$ on a $[v_{k_1}, v_k] \subset [0, \pi]$ donc si $t \in [v_{k_1}, v_k]$ alors $\frac{1}{2} t \in [0, \pi/2]$ . Comme la fonction sinus est croissante sur $[0, \pi/2]$ , on en déduit que pour tout $t \in [v_{k_1}, v_k]$ on a $\sin(\frac{1}{2}t) \geqslant \sin(\frac{1}{2}v_{k-1}) \geqslant 0$ . On déduit alors de l'expression obtenue à la question précédente que 

$$
m _ {k} ^ {(n)} - m _ {k - 1} ^ {(n)} \leqslant \frac {1}{\sin (\frac {1}{2} v _ {k - 1})} \int_ {v _ {k - 1}} ^ {v _ {k}} \sin (\frac {1}{2} n t) \cos (\frac {1}{2} (n + 1) t) d t.
$$

c) On a 

$$
\begin{array}{r c l} {J} & {=} & {\int_ {v _ {k - 1}} ^ {v _ {k}} \sin (\frac {1}{2} n t) \cos (\frac {1}{2} (n + 1) t) \mathrm{d} t = \frac {1}{2} \int_ {v _ {k - 1}} ^ {v _ {k}} \left(\sin (\frac {2 n + 1}{2} t) - \sin (\frac {1}{2} t)\right)} \\ & {=} & {\left[ - \frac {1}{2 n + 1} \cos \left(\frac {2 n + 1}{2} t\right) + \cos (\frac {1}{2} t) \right] _ {v _ {k - 1}} ^ {v _ {k}}} \\ & {=} & {\frac {1}{2 n + 1} \left(\cos \left(\frac {2 n + 1}{2} v _ {k - 1}\right) - \cos \left(\frac {2 n + 1}{2} v _ {k}\right)\right) + \cos (\frac {1}{2} v _ {k}) - \cos (\frac {1}{2} v _ {k - 1}).} \end{array}
$$

Comme 

$$
\frac {2 n + 1}{2} v _ {k - 1} = \frac {2 n + 1}{2} \frac {2 k - 1}{n + 1} \pi = (2 k - 1) \pi - \frac {2 k - 1}{n + 1} \frac {\pi}{2}
$$

on en déduit que $\cos \left(\frac{2n + 1}{2} v_{k - 1}\right) = (-1)^{2k - 1}\cos \left(\frac{2k - 1}{n + 1}\frac{\pi}{2}\right)$ . De même, $\cos \left(\frac{2n + 1}{2} v_k\right) = (-1)^{2k + 1}\cos \left(\frac{2k + 1}{n + 1}\frac{\pi}{2}\right)$ . On a donc 

$$
\begin{array}{r c l} J & = & \frac {(- 1) ^ {2 k + 1}}{2 n + 1} \left(\cos \left(\frac {2 k - 1}{n + 1} \frac {\pi}{2}\right) - \cos \left(\frac {2 k + 1}{n + 1} \frac {\pi}{2}\right)\right) + \cos \left(\frac {2 k + 1}{n + 1} \frac {\pi}{2}\right) - \cos \left(\frac {2 k - 1}{n + 1} \frac {\pi}{2}\right) \\ & = & \left(1 - \frac {(- 1) ^ {2 k + 1}}{2 n + 1}\right) \left(\cos \left(\frac {2 k + 1}{n + 1} \frac {\pi}{2}\right) - \cos \left(\frac {2 k - 1}{n + 1} \frac {\pi}{2}\right)\right) \\ & = & 2 \left(\frac {(- 1) ^ {2 k + 1}}{2 n + 1} - 1\right) \sin (\frac {k}{n + 1} \pi) \sin (\frac {1}{2 (n + 1)} \pi). \end{array}
$$

On notera que MAPLE ne parvient pas à obtenir une expression aussi simple que celle-ci. 

d) Pour tout $k \in \{1, \ldots, \mathrm{E}(\frac{n}{2})\}$ on a $\frac{k}{n+1}\pi \in ]0, \pi[$ donc $\sin(\frac{k}{n+1}\pi) > 0$ et par conséquent $J < 0$ . Comme $\frac{1}{2}v_{k-1} = \frac{2k-1}{2n+2}\pi$ appartient à $]0, \pi[$ pour tout $k \in \{1, \ldots, \mathrm{E}(\frac{n}{2})\}$ , on a $\sin(\frac{1}{2}v_{k-1}) > 0$ et on en déduit que $m_k^{(n)} - m_{k-1}^{(n)} < 0$ . La suite $(m_k^{(n)})_{k \in \{0, \ldots, \mathrm{E}(\frac{n}{2})\}}$ est donc strictement décroissante. 

4 - a) Pour tout $n \in \mathbb{N}$ , on a 

$$
\mu_ {n} = \sup _ {x \in [ 0, \pi ]} S _ {n} (x) = \max \left\{m _ {k} ^ {(n)}; k \in \{0, \dots , \mathrm{E} \left(\frac {n}{2}\right) \} = m _ {0} ^ {(n)} \right.
$$

car la suite $(m_k^{(n)})_{k\in \{0,\dots ,\mathrm{E}(\frac{n}{2})\}}$ est strictement décroissante. 

b) Pour tout $n \in \mathbb{N}$ , on a 

$$
\begin{array}{r c l} \mu_ {n} & = & m _ {0} ^ {(n)} = S _ {n} (v _ {0}) = S _ {n} (\frac {1}{n + 1} \pi) = \sum_ {k = 1} ^ {n} \frac {1}{k} \sin \left(\frac {k \pi}{n + 1}\right) \\ & = & \sum_ {k = 0} ^ {n} \frac {1}{k} \sin \left(\frac {k \pi}{n + 1}\right) = \frac {\pi}{n + 1} \sum_ {k = 0} ^ {n} \frac {n + 1}{k \pi} \sin \left(\frac {k \pi}{n + 1}\right). \end{array}
$$

```txt
> for i in [12,24,36] do FScoef(f,0,2*Pi,i,a,b,SF[i]): od: 
```

```lisp
> I1:=evalf(Int(sin(t)/t,t=0..Pi)); 
```

```txt
> g:=x-> I1-x/2: 
```

La quantité $\mu_{n}$ s'interprète comme la somme de Riemann associée à la fonction $x\mapsto\sin(x)/x$ sur l'intervalle $[0,\pi]$ pour une subdivision uniforme de $[0,\pi]$ de pas $h=\frac{\pi}{n+1}$ . Cette somme de Riemann $\mu_{n}$ tend vers $\int_{0}^{\pi}\sin(t)/t$ dt lorsque $n$ tend vers $+\infty$ , voir le théorème 18.3 p. 868 du Cours de première année. 

c) Pour obtenir une valeur approchée de $I$ , on peut avoir recours à MAPLE : > evalf(Int(sin(t)/t,t=0..Pi)); 

1.851937052 

5 - On a $\lim_{n\to +\infty}S_n(x) = \sum_{k=1}^{+\infty}\frac{\sin(kx)}{k}$ . Cette série de fonctions est la série de Fourier associée à $f$ . Nous avons établi à la question 1 que sa somme était égale à $f$ . On a donc 

$$
\sup _ {x \in [ 0, \pi ]} \left(\lim _ {n \rightarrow + \infty} S _ {n} (x)\right) = \sup _ {x \in [ 0, \pi ]} f (x) = \frac {\pi}{2} \approx 1, 5 7 0 7 9 6 3 2 7.
$$

Par ailleurs, 

$$
\lim _ {n \to + \infty} \left(\sup _ {\dot {x} \in [ 0, \pi ]} S _ {n} (x)\right) = \lim _ {n \to + \infty} \mu_ {n} = I \approx 1, 8 5 1 9 3 7 0 5 2.
$$

Les sommes partielles $S_n$ associées à la série de Fourier de $f$ prennent pour valeur maximale $\mu_n$ en $v_0 = \frac{\pi}{n+1}$ . Cette valeur maximale tend vers $\mu \approx 1,851937052$ lorsque $n$ tend vers $+\infty$ et la valeur pour laquelle ce maximum est réalisé tend vers 0. De plus, l'écart entre cette valeur maximale $\mu_n$ et la valeur prise par $f$ en $v_0$ ne tend pas vers 0 mais vers $\mu - \frac{\pi}{2} \approx 0,281140725$ . L'augmentation de l'ordre $n$ de la somme partielle considérée ne diminue donc pas l'écart entre $f$ et $S_n$ contrairement à ce que l'intuition pourrait suggérer. Au contraire, l'écart tend vers une valeur seuil non nulle lorsque l'ordre $n$ de la somme partielle augmente. Toutefois, l'oscillation s'effectue sur des intervalles de plus en plus petits puisque $v_0 = \frac{\pi}{n+1}$ tend vers 0 quand $n$ tend vers $+\infty$ . 

$$
I 1 := 1. 8 5 1 9 3 7 0 5 2
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/bf616186-6e6c-4119-9639-070cd0756af5/2b1454848e354ff0a97201991856df095e2986ff06517fdbf645f7a756dd4d82.jpg)


