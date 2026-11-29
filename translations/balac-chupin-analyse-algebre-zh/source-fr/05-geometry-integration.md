# Courbes et surfaces

Très souvent, la géométrie est apparentée aux dessins qu'elles peut engendrer $^{(1)}$ : tracés de droites, de courbes ou de surfaces. Ces notions apparaissent dans des domaines variés : on parle de ski « parabolique », de molécule d'ADN « hélicoïdale » ou de trajectoire « elliptique » des planètes. Ce chapitre a pour but d'introduire les notions de courbe et de surface dans l'espace et de répondre aux questions suivantes. Comment peut-on mathématiquement représenter une courbe ou une surface ? Existe-t-il plusieurs façons de le faire ? Laquelle est la meilleure ? 

La première partie de ce chapitre est consacrée à préciser mathématiquement les différentes représentations de courbes et de surfaces (représentations paramétrée, cartésienne et implicite) et à en étudier les propriétés. La seconde partie du chapitre a pour objectif d'établir et d'explorer les liens existant entre ces différentes descriptions d'une courbe ou d'une surface, en ayant recours au théorème d'inversion locale et au théorème des fonctions implicites. 

## 11.1 Trois définitions de courbes et de surfaces

On a coutume de concevoir les courbes dans le plan ou dans l'espace et les surfaces dans l'espace mais du point de vue mathématique, ces notions de courbes et de surfaces existent et se définissent de façon identique dans $\mathbb{R}^{n}$ pour tout $n\in\mathbb{N}^{*}$ . Nous allons dans cette partie présenter trois façons de définir une courbe ou une surface : de manière paramétrée, sous forme d'équation cartésienne et de manière implicite. 

## 11.1.1 Le règne des paramètres

La façon la plus intuitive de voir une courbe est de l'imaginer comme un « segment tordu » et c'est effectivement une manière de définir mathématiquement une courbe, voir la figure 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/0d9017d3546ae88d94e4dd386d7581acf96fd2b452b211258ccbd2f80c8c67c9.jpg)



Fig. 1 Une courbe paramétrée.


<table><tr><td>Définition 11.1 (Arc paramétré)Pour n ∈ N* et k ∈ N ∪ {∞}, on appelle arc paramétré de classe Ck de Rntoute application φ définie sur un intervalle I de R et à valeurs dans Rn qui est de classe Ck sur I. On note φ ∈ Ck(I, Rn).</td></tr></table>

Remarque L'hypothèse que $\varphi$ est de classe $C^k$ sur un intervalle $I$ de $\mathbb{R}$ peut sembler restrictive. Si l'application $\varphi$ est de classe $C^k$ sur un ensemble qui est une réunion finie d'intervalles, on préfère considérer la restriction de $\varphi$ à chacun de ces intervalles séparément. Par ailleurs, l'étude des arcs paramétrés qui sont continus sans être de classe $C^1$ conduit à des difficultés mathématiques importantes (Peano $^{(2)}$ a par exemple montré qu'il existe un arc paramétré continue de $\mathbb{R}^2$ , défini sur l'intervalle [0, 1], dont l'image est le pavé [0, 1] × [0, 1]). On se limitera donc principalement dans ce chapitre à l'étude des arcs paramétrés qui sont de classe $C^k$ avec $k \in \mathbb{N}^* \cup \{\infty\}$ . 

Considérons un arc paramétré $\varphi : t \in I \mapsto (\varphi_1(t), \ldots, \varphi_n(t))$ . Si on note $M(t)$ le point de $\mathbb{R}^n$ dont les coordonnées dans la base canonique de $\mathbb{R}^n$ sont $(\varphi_1(t), \varphi_2(t), \ldots, \varphi_n(t))$ alors lorsque le paramètre $t$ parcourt $I$ , le point $M(t)$ décrit un sous-ensemble $C$ de $\mathbb{R}^n$ , appelé courbe paramétrée de (ou associée à) $\varphi$ . On parle aussi de la trajectoire de $\varphi$ ou du support de $\varphi$ . Une courbe paramétrée est donc un sous-ensemble de $\mathbb{R}^n$ défini par 

$$
C = \{x \in \mathbb {R} ^ {n}; \exists t \in I x = \varphi (t) \}
$$

où $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ est un arc paramétré. On dit que l'arc paramétré $\varphi$ est un paramétrage de la courbe paramétrée $C$ et que la courbe paramétrée $C$ admet pour représentation paramétrique l'arc paramétré $\varphi$ . 

Il ne faut pas confondre une courbe paramétrée et un arc paramétré. Selon les définitions précédentes, un arc paramétré $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ est une application alors qu'une courbe paramétrée est un sous-ensemble de $\mathbb{R}^{n}$ correspondant à l'image $\varphi(I)\subset\mathbb{R}^{n}$ d'un arc paramétré. 

Par abus de langage, on parlera de courbe paramétrée de classe $C^{k}$ pour désigner une courbe paramétrée admettant pour représentation paramétrique un arc paramétré de classe $C^{k}$ . 

DÉFINITION 11.2 On dit qu'un arc paramétré $\varphi \in \mathcal{C}^0 (I,\mathbb{R}^n)$ est simple si l'application $\varphi$ est injective. 

## Exemples

1. L'arc paramétré $\varphi : [0, 2\pi [\mapsto (\cos(t), \sin(t)) \in \mathbb{R}^2$ est un arc simple. L'arc paramétré $\psi : [0, 4\pi] \mapsto (\cos(t), \sin(t)) \in \mathbb{R}^2$ n'est pas un arc simple car $\psi(\pi) = \psi(3\pi)$ . Ces deux arcs paramétrés ont pour image la même courbe paramétrée : le cercle de centre $(0,0)$ et de rayon 1 dans le plan. 

2. Une courbe de Lissajous $^{(3)}$ est l'image de l'arc paramétré 

$$
\varphi : t \in \mathbb {R} \longmapsto (a \sin (t), b \sin (\eta t + \phi))
$$

où $\phi$ et $\eta$ sont deux paramètres satisfaisant aux conditions $0 \leqslant \phi \leqslant \pi/2$ et $\eta \geqslant 1$ . Ces courbes peuvent avoir des allures très variées, allant d'une ellipse (lorsque $\eta = 1$ ) à une courbe dense dans le rectangle $[-a, a] \times [-b, b]$ (lorsque $\eta$ est nombre irrationnel) en passant par des motifs comme ceux de la figure 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/055664a1b843e0a5cb794856fa9b953538482e462df46cfad0f1801ca78b3c22.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/7354c59c4dc2adefb5155e06512d4e9e3695b9725aec7fdb71390603e3784cf1.jpg)



Fig. 2 Courbes de Lissajous correspondant aux valeurs $\eta = 7/5$ (à gauche) et $\eta = 6$ (à droite) avec $a = 2$ , $b = 1$ , $\phi = \pi/20$ pour $t \in [-100, 100]$ .


On dit qu'une courbe paramétrée est simple lorsqu'elle admet pour représentation paramétrique un arc paramétré simple. 

LISSAJOUS, Jules (1822, Versailles - 1880, Plombières-les-Dijon). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/f563603905b5ea76f3accdce698f638a15157b03b8f76fea02766e965b6f1c78.jpg)


Lissajous a été l'un des premiers physiciens français qui se soit consacré à l'étude des phénomènes acoustiques. Professeur de physique au Lycée Saint-Louis à Paris, il a développé une méthode qui permet d'étudier les sons à l'aide de l'œil, sans avoir recours à l'oreille. Elle se concrétise par le tracé de courbes dont les formes, obtenues par la réflexion successive sur des miroirs attachés à deux diapasons placés à angle droit, sont liées aux caractéristiques des sons. A la fin de sa carrière, Lissajous fut recteur de l'académie de Chambéry puis de celle de Besançon. 

Remarque On rencontre fréquemment des arcs paramétrés $\varphi \in \mathcal{C}^{0}(\mathbb{R},\mathbb{R}^{n})$ où les applications coordonnées $\varphi_{1},\ldots ,\varphi_{n}$ sont des applications de $\mathbb{R}$ dans $\mathbb{R}$ périodiques. Lorsque les applications $\varphi_{1},\ldots ,\varphi_{n}$ possèdent un multiple de période commun, l'arc paramétré est lui-même périodique et on peut se contenter de l'étudier sur un intervalle de période. Par exemple, l'arc paramétré $\varphi :t\in \mathbb{R}\mapsto (\sin (\frac{1}{3} t),\cos (\frac{1}{2} t))$ est périodique de période $12\pi$ car $\varphi_{1}$ est périodique de période $6\pi$ et $\varphi_{2}$ est périodique de période $4\pi$ . Par contre, l'arc paramétré $\varphi :t\in \mathbb{R}\mapsto (\sin (\sqrt{2} t),\cos (t))$ n'est pas périodique bien que les applications coordonnées le soient ( $\varphi_{1}$ est périodique de période $\sqrt{2}\pi$ et $\varphi_{2}$ est périodique de période $2\pi$ ); cela est lié au fait que $\sqrt{2}$ est irrationnel et ne possède donc pas de multiple commun avec 2. 

Une façon de définir la notion de surface consiste à généraliser la définition 11.1 : une courbe paramétrée étant l'image d'un segment par une application à valeurs dans $\mathbb{R}^{n}$ , une surface paramétrée peut être définie comme l'image d'un sous-ensemble de $\mathbb{R}^{2}$ par une application à valeurs dans $\mathbb{R}^{n}$ . 

DÉFINITION 11.3 (Nappe paramétrée)
Pour $n \in \mathbb{N}$ , $n \geqslant 2$ et $k \in \mathbb{N} \cup \{\infty\}$ , on appelle nappe paramétrée de classe $\mathcal{C}^k$ de $\mathbb{R}^n$ toute application $\varphi$ définie sur un sous-ensemble $U$ de $\mathbb{R}^2$ et à valeurs dans $\mathbb{R}^n$ qui est de classe $\mathcal{C}^k$ sur $U$ . On note $\varphi \in \mathcal{C}^k(U, \mathbb{R}^n)$ . 

Considérons une nappe paramétrée $\varphi : (u, v) \in U \mapsto (\varphi_1(u, v), \ldots, \varphi_n(u, v))$ où $U \subset \mathbb{R}^2$ . Si on note $M(u, v)$ le point de $\mathbb{R}^n$ dont les coordonnées dans la base canonique de $\mathbb{R}^n$ sont $(\varphi_1(u, v), \ldots, \varphi_n(u, v))$ alors lorsque les paramètres $(u, v)$ parcourent $U$ , le point $M(u, v)$ décrit un sous-ensemble $S$ de $\mathbb{R}^n$ , appelé la surface paramétrée de (ou associée à) $\varphi$ . Une surface paramétrée est donc un sous-ensemble de $\mathbb{R}^n$ défini par 

$$
S = \{x \in \mathbb {R} ^ {n}; \exists (u, v) \in U x = \varphi (u, v) \}
$$

où $\varphi$ est une application de $U$ dans $\mathbb{R}^n$ . On dit que la nappe paramétrée $\varphi$ est un paramétrage de la surface paramétrée $S$ et que la surface paramétrée $S$ admet pour représentation paramétrique la nappe paramétrée $\varphi$ . 

De la même manière qu'il ne faut pas confondre courbe paramétrée et arc paramétré, il ne faut pas confondre surface paramétrée et nappe paramétré : une nappe paramétrée $\varphi\in\mathcal{C}^{0}(U,\mathbb{R}^{n})$ est une application alors qu'une surface paramétrée est un sous-ensemble de $\mathbb{R}^{n}$ qui correspond à l'image $\varphi(U)\subset\mathbb{R}^{n}$ d'une nappe paramétrée. 

Par abus de langage, on parlera de surface paramétrée de classe $C^{k}$ pour désigner une surface paramétrée admettant pour représentation paramétrique une nappe paramétrée de classe $C^{k}$ . 

Remarque En général, l'ensemble des paramètres $U$ est un domaine de $\mathbb{R}^{2}$ , c'est-à-dire un ouvert connexe de $\mathbb{R}^{2}$ . Lorsque l'ensemble des paramètres comporte plusieurs composantes connexes $U = U_{1} \cup U_{2}$ avec $U_{1} \cap U_{2} = \emptyset$ , on préférera parler de deux surfaces, l'une pour laquelle les paramètres sont dans $U_{1}$ , l'autre pour laquelle les paramètres sont dans $U_{2}$ . 

On dit qu'une nappe paramétrée $\varphi\in\mathcal{C}^{k}(U,\mathbb{R}^{n})$ est simple si l'application $\varphi$ est injective. 

## Exemples

1. Étant donné $a$ , $b$ , $m$ et $k$ quatre nombres réels, considérons la surface paramétrée par 

$$
\varphi : (u, v) \in \mathbb {R} ^ {2} \longmapsto \left( \begin{array}{c} (a + b \cos (v)) e ^ {m u} \cos (u) \\ (a + b \cos (v)) e ^ {m u} \sin (u) \\ (k a + b \sin (v)) e ^ {m u} \end{array} \right).
$$

L'application $\varphi$ est une nappe paramétrée de classe $\mathcal{C}^{\infty}$ . En raison de leur forme, ces surfaces sont appelées coquillages. Les outils informatiques, comme MAPLE, se révèlent très utiles pour visualiser de telles surfaces. La commande plot3d du logiciel MAPLE permet de représenter graphiquement des surfaces paramétrées. La syntaxe est la suivante : 

plot3d([phi1(u,v),phi2(u,v),phi3(u,v)],u=umin..umax,v=vmin..vmax); où phi1(u,v),phi2(u,v),phi3(u,v) correspondent aux trois fonctions coordonnées de la nappe paramétrée $\varphi$ et où $U=[umin,umax]\times[vmin,vmax]$ . 

```python
> a:=1: m:=1/10: k:=3: b=:8/10:
> plot3d([(a+b*cos(v))*exp(m*u)*cos(u), (a+b*cos(v))*exp(m*u)*sin(u), (k*a+b*sin(v))*exp(m*u)], u=-50..0, v=0..2*Pi, numpoints=10000): 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/08c9f6b65abd36e3e699fbe7cf311ffc67236900dbb1ca9aca300cebc926ca65.jpg)


2. La nappe paramétrée $\varphi : (u, v) \in \mathbb{R}^2 \longmapsto ((u + v)^2, uv, u^2 + v^2) \in \mathbb{R}^3$ est de classe $\mathcal{C}^\infty$ . Montrons que la surface paramétrée $S$ associée à cette nappe paramétrée est incluse dans le plan $\mathcal{P}$ d'équation $x - 2y - z = 0$ . Pour cela, considérons un point $(x, y, z)$ de $S$ et montrons que ce point appartient au plan $\mathcal{P}$ en établissant que ses coordonnées satisfont $x - 2y - z = 0$ . Puisque $(x, y, z) \in S$ , il existe des paramètres $(u, v) \in \mathbb{R}^2$ tels que 

$$
x = (u + v) ^ {2}, \quad y = u v, \quad z = u ^ {2} + v ^ {2}.
$$

On a $x - 2y - z = (u + v)^2 - 2u$ $v - u^2 - v^2 = 0$ ce qui prouve que $S \subset \mathcal{P}$ . 

Remarquons que l'on n'a pas égalité entre les deux surfaces. Par exemple le point de coordonnées $(-1,0,-1)$ est un point du plan P alors que ce n'est pas un point de S car il n'existe pas de couple $(u,v)\in\mathbb{R}^{2}$ solution du système d'équations 

$$
(u + v) ^ {2} = - 1, \quad u v = 0 \quad \text { et } \quad u ^ {2} + v ^ {2} = - 1.
$$

On peut visualiser la situation en ayant recours à MAPLE. On utilise ici le fait que le plan d'équation $x - 2y - z = 0$ coïncide avec la nappe paramétrée $\psi : (x, y) \in \mathbb{R}^2 \mapsto (x, y, x - 2y)$ . 

> with(plots): 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/2413278e158d29991d1f3999e77015973a174ac6cfa8019f988ba23182895ac0.jpg)


## 11.1.2 Ensembles implicites

Dans les chapitres précédents, nous avons rencontré des surfaces qui n'étaient pas décrites de façon paramétrée. En particulier, l'étude des quadriques (voir p. 515) a permis d'obtenir une famille de surfaces définies par l'annulation d'une forme quadratique. Plus généralement, on peut définir une courbe de $\mathbb{R}^2$ (resp. une surface de $\mathbb{R}^3$ ) comme l'ensemble des points $(x,y)\in \mathbb{R}^2$ (resp. des points $(x,y,z)\in \mathbb{R}^3$ ) liés par une condition du type $F(x,y) = 0$ (resp. du type $F(x,y,z) = 0$ ). On parle de courbes (resp. de surfaces) définies par une équation implicite. 

DÉFINITION 11.4 (Courbe et surface implicites)
✗ On appelle courbe implicite de classe $\mathcal{C}^k$ , $k \in \mathbb{N} \cup \{\infty\}$ , un sous-ensemble de $\mathbb{R}^2$ de la forme $\{(x, y) \in U ; F(x, y) = 0\}$ où $F$ est une application définie sur un ouvert $U$ de $\mathbb{R}^2$ , à valeurs dans $\mathbb{R}$ qui est de classe $\mathcal{C}^k$ sur $U$ .
✗ On appelle surface implicite de classe $\mathcal{C}^k$ , $k \in \mathbb{N} \cup \{\infty\}$ , un sous-ensemble de $\mathbb{R}^3$ de la forme $\{(x, y, z) \in U ; F(x, y, z) = 0\}$ où $F$ est une application définie sur un ouvert $U$ de $\mathbb{R}^3$ , à valeurs dans $\mathbb{R}$ qui est de classe $\mathcal{C}^k$ sur $U$ . 

## Exemples

1. Dans le plan, l'équation $x^{2} + y^{2} = 1$ définit le cercle de centre $(0,0)$ et de rayon 1 comme une courbe implicite de la forme $\{(x,y) \in \mathbb{R}^{2} ; F(x,y) = 0\}$ où $F : (x,y) \in \mathbb{R}^{2} \mapsto x^{2} + y^{2} - 1$ . On sera vigilant au fait que cette même équation $x^{2} + y^{2} = 1$ définit dans l'espace un cylindre de hauteur infinie, la fonction décrivant la surface de façon implicite étant $F : (x,y,z) \in \mathbb{R}^{3} \mapsto x^{2} + y^{2} - 1$ . 

## 2. Dans le plan $\mathbb{R}^2$ , l'équation

$$
(x ^ {2} + y ^ {2}) ^ {2} + 2 a ^ {2} (y ^ {2} - x ^ {2}) + a ^ {4} - b ^ {4} = 0
$$

où $a$ et $b$ sont deux réels fixés définit des courbes implicites appelées $Ovales\ de\ Cassini^{(4)}$ . Pour représenter une telle courbe, on peut avoir recours à l'instruction implicitplot de la librairie plots de MAPLE. 

```txt
> with(plots):
> a:=3: b:=3.2:
> implicitplot((x^2+y^2)^2+2*a^2*(y^2-x^2)+a^4-b^4=0, x=-6..6, y=-6..6); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/ae2296ae9d3624c416fad3ccc01dcd6e31523692387b2ea9c119938b329d1a4e.jpg)


3. Dans $\mathbb{R}^3$ , l'équation $x^4 + y^4 + z^4 = x^2 + y^2 + z^2$ définit une surface implicite de la forme $\{(x, y, z) \in \mathbb{R}^3; F(x, y, z) = 0\}$ où 

$$
F: (x, y, z) \in \mathbb {R} ^ {3} \mapsto x ^ {4} - x ^ {2} + y ^ {4} - y ^ {2} + z ^ {4} - z ^ {2}.
$$

Pour représenter cette surface implicite, on peut avoir recours à l'instruction implicitplot3d de la librairie plots de MAPLE. 

```txt
> with(plots):
> implicitplot3d(x^4+y^4+z^4 = x^2+y^2+z^2, x=-1.2..1.2, y=-1.2..1.2, z=-1.2..1.2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/b6cdc268404ca13d34493f6572ca31fdb7703995108c951fbc589615d10598b3.jpg)



Remarque On n'a pas défini la notion de courbe implicite dans $\mathbb{R}^3$ . La raison en est la difficulté intrinsèque à formaliser mathématiquement une telle définition. On pourrait penser à définir une courbe implicite dans l'espace en considérant une fonction $F: (x, y, z) \in \mathbb{R}^3 \mapsto (F_1(x, y, z), F_2(x, y, z)) \in \mathbb{R}^2$ et, à l'instar de la définition 11.4, à voir une courbe implicite dans l'espace comme l'ensemble des points $(x, y, z)$ de $\mathbb{R}^3$ annulant les deux fonctions réelles $F_1$ et $F_2$ . Une telle courbe serait l'intersection des deux surfaces implicites définies par $F_1(x, y, z) = 0$ et $F_2(x, y, z) = 0$ .


Un des inconvénients majeurs de cette approche est que l'intersection de deux surfaces n'est pas toujours une courbe au sens usuel du terme. On peut s'en convaincre aisément en considérant l'intersection de deux plans : celle-ci peut-être vide si les deux plans sont parallèles non confondus, le plan lui-même si les deux plans sont confondus ou une droite dans le cas général. Pour lever cette difficulté dans une tentative de définir les courbes implicites dans $\mathbb{R}^{3}$ , il est nécessaire d'ajouter une condition d'indépendance entre les fonctions $F_{1}$ et $F_{2}$ . La notion mathématique sous-jacente à ce type de condition est celle de « sous-variété ». Cette notion sort du cadre de ce cours et nous nous restreindrons $^{(5)}$ aux seuls cas de la définition 11.4 : les courbes implicites dans le plan et les surfaces implicites dans l'espace. 

## 11.1.3 Courbes et surfaces cartésiennes

Un cas particulier de surface implicite (on pourrait faire la même remarque pour les courbes implicites) est celui où l'une des coordonnées dans l'équation implicite $F(x, y, z) = 0$ peut s'exprimer en fonction des deux autres coordonnées. Ainsi, si on a une équivalence du type 

$$
F (x, y, z) = 0 \quad \Longleftrightarrow \quad z = f (x, y),
$$

alors la surface implicite $\{(x,y,z) \in U ; F(x,y,z) = 0\}$ coïncide avec le graphe $^{(6)}$ de l'application $f$ . 

DÉFINITION 11.5 (Courbe et surface cartésiennes)
✗ On appelle courbe cartésienne de classe $\mathcal{C}^k$ , $k \in \mathbb{N} \cup \{\infty\}$ , le graphe d'une application définie sur un ensemble $I$ de $\mathbb{R}$ à valeurs dans $\mathbb{R}$ qui est de classe $\mathcal{C}^k$ sur $I$ .
✗ On appelle surface cartésienne de classe $\mathcal{C}^k$ , $k \in \mathbb{N} \cup \{\infty\}$ , le graphe d'une application définie sur un ensemble $U$ de $\mathbb{R}^2$ à valeurs dans $\mathbb{R}$ qui est de classe $\mathcal{C}^k$ sur $U$ . 

## Remarques

1. On parle de la courbe (resp. surface) cartésienne d'équation $y = f(x)$ (resp. $z = f(x, y)$ ) pour désigner la courbe (resp. surface) cartésienne qui est le graphe de la fonction $f$ de $\mathbb{R}$ dans $\mathbb{R}$ (resp. de $\mathbb{R}^2$ dans $\mathbb{R}$ ). 

2. Il résulte de la définition 11.5, qu'une courbe cartésienne est un sous-ensemble de $\mathbb{R}^2$ et qu'une surface cartésienne est un sous-ensemble de $\mathbb{R}^3$ . Ainsi que nous l'avons indiqué au sujet des courbes et surfaces implicites, bien qu'une généralisation de ces notions à des espaces de dimension supérieure existe, dans ce cours nous ne nous intéresserons pas à la notion de courbes cartésiennes dans $\mathbb{R}^n$ avec $n \geqslant 3$ ni à la notion de surface dans $\mathbb{R}^m$ avec $m \geqslant 4$ compte tenu des prérequis nécessaires à une telle étude. 

3. Puisqu'une courbe cartésienne correspond au graphe d'une fonction $f$ de $\mathbb{R}$ dans $\mathbb{R}$ , l'étude d'une telle courbe se réduit à l'étude de la fonction $f$ . Nous n'insisterons donc pas sur l'étude des courbes cartésiennes dans ce chapitre. 

## Exemples

1. L'application $f: x \in \mathbb{R} \mapsto x^{2} \in \mathbb{R}$ définit une courbe cartésienne d'équation $y = x^{2}$ . Cette courbe est une parabole. 

2. Une « boîte à œufs » est une surface cartésienne dont l’équation est de la forme $z = a(\sin(x/b) + \sin(y/b))$ , a et b étant deux réels non nuls. Cette surface est obtenue en translatant une sinusoïde le long d’une autre sinusoïde isométrique $^{(7)}$ , perpendiculairement à celle-ci. L’instruction MAPLE plot3d permet de visualiser des surfaces cartésiennes. 

```txt
> a:=1: b:=1:
> plot3d(a*(sin(x/b)+sin(y/b)), x=0..30, y=0..30); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/69333d5d5ff7ffb33bde1124064b7543a06b962d64c317fcbfd15a34a8b6d9cf.jpg)


3. Nous avons vu au chap. 8 que la surface cartésienne d'équation $z = x^{2} - y^{2}$ est un paraboloïde hyperbolique $^{(8)}$ . 

## 11.1.4 Premiers liens entre les différentes représentations

Un des objectifs de ce chapitre est de montrer que des liens très étroits existent entre les différentes représentations de courbes et de surfaces que nous avons présentées (paramétrées, implicites et cartésiennes). 

Un premier lien s'obtient en remarquant qu'une surface cartésienne définie comme le graphe d'une application $f:(x,y)\in U\mapsto f(x,y)\in\mathbb{R}$ , où $U$ est un sous-ensemble de $\mathbb{R}^{2}$ , peut également être vue comme une surface paramétrée représentée dont un paramétrage est $\varphi:(u,v)\in U\mapsto(u,v,f(u,v))\in\mathbb{R}^{3}$ . Le même constat est valable pour les courbes du plan : toute courbe cartésienne définie comme le graphe d'une application $f:x\in I\mapsto f(x)\in\mathbb{R}$ , où $I$ est un intervalle de $\mathbb{R}$ , peut être vue comme une courbe paramétrée dont un paramétrage est $\varphi:t\in I\mapsto(t,f(t))\in\mathbb{R}^{2}$ . Dans un tel cas, on parle de paramétrage cartésien de la surface ou de la courbe. 

Un autre lien est que toute courbe (resp. surface) cartésienne peut être vue comme une courbe (resp. surface) implicite. En effet, une courbe cartésienne définie comme le graphe d'une application $f: x \in I \mapsto f(x) \in \mathbb{R}$ , où $I$ est un intervalle de $\mathbb{R}$ , correspond à la courbe implicite définie par $F(x,y) = 0$ où $F: (x,y) \in I \times f(I) \mapsto y - f(x) \in \mathbb{R}$ . De même, une surface cartésienne définie comme le graphe d'une application $f: (x,y) \in U \mapsto f(x,y) \in \mathbb{R}$ , où $U$ est un sous-ensemble de $\mathbb{R}^2$ , correspond à la surface implicite définie par $F(x,y,z) = 0$ où $F: (x,y,z) \in U \times f(U) \mapsto z - f(x,y) \in \mathbb{R}$ . 

On peut visualiser ces liens entre les différentes représentations de surfaces (ou de courbes) par le diagramme suivant $^{(9)}$ : 

Représentation paramétrique ← Représentation cartésienne → Représentation implicite 

En ce qui concerne plus spécifiquement les courbes, la situation que l'on sait le mieux étudier est celle des courbes cartésiennes. En effet, l'analyse des fonctions d'une variable réelle $^{(10)}$ permet d'obtenir de nombreuses informations aussi bien locales (concernant les tangentes, la concavité ou les asymptotes) que globales (variations, maxima et minima) sur la courbe. Pour pouvoir étudier facilement des courbes paramétrées ou implicites, il est donc intéressant de pouvoir les décrire comme des courbes cartésiennes. 

Nous verrons ultérieurement que sous certaines conditions les courbes et les nappes paramétrées admettent aussi des représentations cartésiennes. L'outil pour établir ce lien sera le théorème d'inversion locale. De même, nous introduirons le théorème des fonctions implicites dont l'interprétation géométrique permet de décrire une courbe ou une surface implicite comme une courbe ou une surface cartésienne. Schématiquement, nous mettrons en évidence les liens suivants : 

Représentation paramétrique → (a) Représentation cartésienne ← (b) Représentation implicite 

(a) Sous les hypothèses du théorème d'inversion locale (voir la section 11.5). 

(b) Sous les hypothèses du théorème des fonctions implicites (voir la section 11.6). 

## 11.1.5 Quelques courbes et surfaces de référence

## La droite dans le plan

Dans le plan, un paramétrage de la droite passant par le point de coordonnées $(b, d)$ et dirigée par le vecteur $(a, c)$ est 

$$
\varphi : t \in \mathbb {R} \longmapsto (a t + b, c t + d).
$$

Une équation implicite de la droite de vecteur directeur $(-\beta, \alpha)$ passant par le point $(x_{0}, y_{0})$ est 

$$
\alpha x + \beta y + \gamma = 0,
$$

où $\gamma = -\alpha x_0 + \beta y_0$ . On pourra remarquer que si une même droite est décrite à la fois de façon paramétrée. et de façon implicite alors les réels $a, b, c, d$ d'une part et $\alpha, \beta, \gamma$ d'autre part sont liés par les relations $\alpha = -c, \beta = a$ et $\gamma = ad - bc$ . 

L'équation cartésienne d'une droite est de l'une des formes suivantes 

$$
y = \lambda x + \mu \quad \mathrm{ou} \quad x = \delta
$$

où $\lambda$ , $\mu$ et $\delta$ désignent trois réels. La seconde forme correspond à une droite parallèle à l'axe des ordonnées. 

## Le cercle dans le plan

Dans le plan, un paramétrage du cercle de centre $(a,b)\in \mathbb{R}^2$ et de rayon $R\in \mathbb{R}_+^*$ est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (R \cos (t) + a, R \sin (t) + b).
$$

En raison de la périodicité des applications cosinus et sinus d'autres paramétrages du cercle sont obtenus en considérant à la place de $[0,2\pi]$ un intervalle quelconque de longueur supérieur à $2\pi$ . Un autre paramétrage est obtenu en échangeant les rôles de sinus et cosinus car $\cos(\pi/2-t)=\sin(t)$ et $\sin(\pi/2-t)=\cos(t)$ . 

Une équation implicite du cercle de centre $(a,b)\in\mathbb{R}^{2}$ et de rayon $R\in\mathbb{R}_{+}^{*}$ dans le plan est 

$$
(x - a) ^ {2} + (y - b) ^ {2} = R ^ {2}.
$$

On ne peut pas décrire le cercle par une équation cartésienne. Toutefois, chaque demi-cercle « supérieur » et « inférieur » admet une représentation cartésienne respectivement d'équation 

$$
y = b + \sqrt {R ^ {2} - (x - a) ^ {2}} \quad \mathrm{et} \quad y = b - \sqrt {R ^ {2} - (x - a) ^ {2}}.
$$

## L'ellipse dans le plan

Étant donné deux réels strictement positifs $R_{1}$ et $R_{2}$ , la courbe paramétrée dont un paramétrage est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (a + R _ {1} \cos (t), b + R _ {2} \sin (t))
$$

est une ellipse dans le plan dont les axes sont les axes des cordonnées et qui est centrée en $(a,b)$ . Lorsque $R_{1}=R_{2}$ , on retrouve le paramétrage d'un cercle dont le centre est $(a,b)$ . 

Une équation implicite de cette ellipse est 

$$
\left(\frac {x - a}{R _ {1}}\right) ^ {2} + \left(\frac {y - b}{R _ {2}}\right) ^ {2} = 1.
$$

Comme pour le cercle, on ne peut pas donner de représentation cartésienne globale de l'ellipse. 

## L'hyperbole dans le plan

Étant donné deux réels strictement positifs $R_{1}$ et $R_{2}$ , l'arc paramétré 

$$
\varphi : t \in \mathbb {R} \longmapsto \left(R _ {1} \operatorname{ch} (t), R _ {2} \operatorname{sh} (t)\right)
$$

a pour image une hyperbole $^{(11)}$ dans le plan. L'hyperbole est appelée hyperbole équilatère lorsque $R_{1}=R_{2}$ . 

Une équation implicite de cette hyperbole est 

$$
\left(\frac {x}{R _ {1}}\right) ^ {2} - \left(\frac {y}{R _ {2}}\right) ^ {2} = 1.
$$

Signalons que $^{(12)}$ dans un repère $(O; \mathbf{u}, \mathbf{v})$ dont les axes sont les asymptotes de cette hyperbole, l'équation implicite de l'hyperbole s'écrit 

$$
X Y = \frac {R _ {1} ^ {2} + R _ {2} ^ {2}}{2},
$$

où $X$ et $Y$ désignent les coordonnées de ce nouveau repère. 

Dans le repère $(O; \mathbf{u}, \mathbf{v})$ une représentation cartésienne de l'hyperbole est 

$$
Y = \frac {R _ {1} ^ {2} + R _ {2} ^ {2}}{2 X}.
$$

Comme pour l'ellipse, il n'est pas possible de donner une représentation cartésienne dans le repère initial. 

## Le plan dans l'espace

Dans l'espace, un paramétrage du plan contenant le point de coordonnées $(c_{1}, c_{2}, c_{3})$ et de vecteurs directeurs $(a_{1}, a_{2}, a_{3})$ et $(b_{1}, b_{2}, b_{3})$ est 

$$
\varphi : (u, v) \in \mathbb {R} ^ {2} \longmapsto \left(a _ {1} u + b _ {1} v + c _ {1}, a _ {2} u + b _ {2} v + c _ {2}, a _ {3} u + b _ {3} v + c _ {3}\right).
$$

Une équation implicite du plan dans $\mathbb{R}^3$ de vecteur normal $(\alpha, \beta, \gamma)$ et contenant le point $(x_0, y_0, z_0)$ est 

$$
\alpha x + \beta y + \gamma z + \delta = 0
$$

$\mathrm{ou}\delta = -(\alpha x_0 + \beta y_0 + \gamma z_0)$ 

Selon les valeurs des coefficients $\alpha$ , $\beta$ ou $\gamma$ , on pourra obtenir une équation cartésienne de ce plan sous l'une des formes suivantes 

$$
z = \lambda x + \mu y + \nu \quad \text { ou } \quad y = \lambda^ {\prime} x + \nu^ {\prime} \quad \text { ou } \quad x = \delta
$$

où $\lambda, \mu, \nu, \lambda', \nu'$ et $\delta$ désignent des réels. 

## La droite dans l'espace

Dans l'espace, un paramétrage de la droite passant par le point de coordonnées $(c_{1}, c_{2}, c_{3})$ et de vecteur directeur $(a_{1}, a_{2}, a_{3})$ est 

$$
\varphi : t \in \mathbb {R} \longmapsto \left(a _ {1} t + c _ {1}, a _ {2} t + c _ {2}, a _ {3} t + c _ {3}\right).
$$

Nous n'avons pas introduit les notions permettant de définir la représentation cartésienne et la représentation implicite d'une droite dans l'espace. Insistons sur le fait que dans $\mathbb{R}^3$ une équation de la forme $\alpha x + \beta y + \gamma z + \delta = 0$ correspond à une représentation d'un plan et non d'une droite. Une droite dans l'espace peut toutefois être décrite comme l'intersection de deux plans. 

## La sphère dans l'espace

Un paramétrage de la sphère de centre $(a, b, c) \in \mathbb{R}^3$ et de rayon $R \in \mathbb{R}_+^*$ dans l'espace est 

$$
\varphi : (u, v) \in [ 0, 2 \pi ] \times [ - \frac {1}{2} \pi , \frac {1}{2} \pi ] \longmapsto \left( \begin{array}{c} a + R \cos (u) \sin (v) \\ b + R \sin (u) \sin (v) \\ c + R \cos (v) \end{array} \right).
$$

En raison de la périodicité des applications cosinus et sinus, d'autres paramétrages de la sphère sont obtenus en considérant des ensembles de définition de la forme $[\alpha,\alpha+2\pi]\times[\beta,\beta+\pi]$ ou $[\alpha,\alpha+\pi]\times[\beta,\beta+2\pi]$ avec $(\alpha,\beta)\in\mathbb{R}^{2}$ . 

Une équation implicite de la sphère de centre $(a, b, c) \in \mathbb{R}^3$ et de rayon $R \in \mathbb{R}_+^*$ dans l'espace est 

$$
(x - a) ^ {2} + (y - b) ^ {2} + (z - c) ^ {2} = R ^ {2}.
$$

Comme c'est le cas pour le cercle dans le plan, une sphère dans l'espace n'admet pas de représentation cartésienne. Toutefois, la demi-sphère de centre (0, 0, 0) et de rayon $R \in \mathbb{R}_{+}^{*}$ située dans le demi-espace $\{(x, y, z) \in \mathbb{R}^{3} ; z \geqslant 0\}$ admet une représentation cartésienne d'équation $z = \sqrt{R^{2} - x^{2} - y^{2}}$ et celle située dans le demi-espace $\{(x, y, z) \in \mathbb{R}^{3} ; z \leqslant 0\}$ admet une représentation cartésienne d'équation $z = -\sqrt{R^{2} - x^{2} - y^{2}}$ . 

## L'ellipsoïde dans l'espace

Un paramétrage de l'ellipsoïde de centre $(a, b, c)$ et de longueur d'axes $R_1$ , $R_2$ et $R_3$ (où $R_1, R_2, R_3 \in \mathbb{R}_+^*$ ) est 

$$
\varphi : (u, v) \in [ 0, 2 \pi ] \times [ - \frac {1}{2} \pi , \frac {1}{2} \pi ] \longmapsto \left( \begin{array}{c} a + R _ {1} \cos (u) \sin (v) \\ b + R _ {2} \sin (u) \sin (v) \\ c + R _ {3} \cos (v) \end{array} \right).
$$

Une équation implicite de cet ellipsoïde est 

$$
\left(\frac {x - a}{R _ {1}}\right) ^ {2} + \left(\frac {y - b}{R _ {2}}\right) ^ {2} + \left(\frac {z - c}{R _ {3}}\right) ^ {2} = 1.
$$

Comme pour la sphère, il n'existe pas d'équation cartésienne de l'ellipsoïde. 

## Le cylindre de révolution dans l'espace

Un paramétrage du cylindre de révolution $^{(13)}$ d'axe $(O;\mathbf{k})$ et de rayon $R\in\mathbb{R}_{+}^{*}$ dans l'espace est 

$$
\varphi : (u, v) \in [ 0, 2 \pi ] \times \mathbb {R} \longmapsto \left(R \cos (u), R \sin (u), v\right).
$$

Une équation implicite de ce cylindre dans l'espace est $^{(14)}$ 

$$
x ^ {2} + y ^ {2} = R ^ {2}.
$$

## 11.2 Surfaces cartésiennes dans l'espace

Les courbes cartésiennes étant définies comme le graphe d'une fonction $f$ de $\mathbb{R}$ dans $\mathbb{R}$ , l'étude d'une telle courbe se réduit à l'étude de la fonction $f$ . Nous n'insistons pas sur l'étude des courbes cartésiennes dans ce chapitre et renvoyons au Cours de première année. 

## 11.2.1 Courbes de niveau et lignes coordonnées

Considérons une surface cartésienne S de classe $C^{2}$ qui est le graphe d'une application f définie sur un ouvert U de $R^{2}$ et à valeurs dans R. Géométriquement, la surface S est obtenue en associant à tout point $m \in U$ de coordonnées $(x, y)$ le point $M \in \mathbb{R}^{3}$ de coordonnées $(x, y, z)$ où $z = f(x, y)$ . Pour représenter S il est commode de « couper » la surface par des plans « horizontaux » ou « verticaux ». On définit ainsi les courbes de niveau et les lignes coordonnées de la surface S. 

## Courbes de niveau

En « coupant » la surface S par des plans « horizontaux », autrement dit en cherchant l'intersection de la surface S avec des plans d'équation $z = z_{0}$ , on obtient des ensembles $^{(15)}$ appelés courbes de niveau de f. D'un point de vue pratique, pour obtenir une visualisation de la surface par courbes de niveau, on projette ces « courbes » dans le plan z = 0. Il est alors nécessaire de fournir, avec ce projeté, l'information de la cote $z_{0}$ de chacune des courbes projetées. Cette façon de procéder est celle qui est employée sur les cartes topographiques, comme celles de l'Institut Géographique National $^{(16)}$ . Ainsi, la surface peut être « reconstruite » en trois dimensions à partir du projeté des courbes de niveau et de la cote qui est mentionnée sur chaque courbe. Les logiciels de visualisation graphique offrent une alternative consistant à utiliser un code de couleur pour donner l'information sur la cote. 

Considérons par exemple la surface cartésienne $S$ qui est le graphe de l'application $f:(x,y)\in\mathbb{R}^{2}\mapsto x^{2}-y^{2}$ . Cette surface est connue sous le nom de paraboloïde hyperbolique, voir l'étude des quadriques effectuée p. 517. La courbe de niveau de $S$ correspondant à l'intersection de $S$ avec le plan d'équation $z=z_{0}$ a pour équation 

$$
x ^ {2} - y ^ {2} = z _ {0}.
$$

Pour $z_0 \neq 0$ , il s'agit d'une hyperbole dans le plan d'équation $z = z_0$ dont les foyers sont $(\sqrt{2z_0}, 0, z_0)$ et $(-\sqrt{2z_0}, 0, z_0)$ si $z_0 > 0$ et dont les foyers sont $(0, \sqrt{2|z_0|}, z_0)$ et $(0, -\sqrt{2|z_0|}, z_0)$ si $z_0 < 0$ . Les courbes de niveau dans le plan d'équation $z = 0$ sont deux droites d'équation $y = x$ et $y = -x$ . Le fait que les courbes de niveau de $S$ soient des hyperboles explique la présence du terme hyperbolique dans la dénomination de la surface. 

Il n'est pas toujours aussi aisé de déterminer les courbes de niveau d'une surface cartésienne et le recours à des logiciels pour visualiser ces courbes de niveau est très utile. La commande contourplot de la librairie plots du logiciel MAPLE permet de visualiser les courbes de niveau d'une surface cartésienne. Le nombre de courbes de niveau est déterminé par l'option contours. Par exemple, la représentation des courbes de niveau de la surface cartésienne qui est le graphe de la fonction $f: (x, y) \mapsto 2500 + \frac{1}{20} y \sin\left(\frac{x}{100}\right) - \left(\frac{y}{100}\right)^2 + \frac{x}{100}$ s'obtient de la manière suivante. 

> with(plots): 

> contourplot(f(x,y),x=-300..300, y=-500..500, contours=25) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/8c80b9d04dd57599125759b3d8fd2000904cf5c6b32a1d14d8fac5c776183277.jpg)


## Lignes coordonnées

Une autre technique pour visualiser une surface cartésienne S consiste à tracer les lignes coordonnées qui sont les courbes obtenues par intersection de la surface avec les plans d'équation $x = x_{0}$ ou d'équation $y = y_{0}$ . Il existe donc deux lignes coordonnées $\Gamma_{x_{0}}$ et $\Gamma_{y_{0}}$ passant par un point de coordonnées $(x_{0}, y_{0}, f(x_{0}, y_{0}))$ de la surface S. 

- La première ligne coordonnée $\Gamma_{x_0}$ est, dans le plan d'équation $x = x_0$ , la courbe cartésienne d'équation $z = f(x_0, y)$ . Cette courbe est le graphe de la fonction $y \in \mathbb{R} \mapsto f(x_0, y)$ qui est la seconde fonction partielle de $f$ en $(x_0, y_0)$ . 

- La seconde ligne coordonnée $\Gamma_{y_0}$ est, dans le plan d'équation $y = y_0$ , la courbe cartésienne d'équation $z = f(x, y_0)$ . Il s'agit du graphe de la fonction $y \in \mathbb{R} \mapsto f(x, y_0)$ qui est la première fonction partielle de $f$ en $(x_0, y_0)$ . 

Reprenons l'exemple du paraboloïde hyperbolique qui est le graphe de l'application $f:(x,y)\in\mathbb{R}^{2}\mapsto x^{2}-y^{2}$ . La première ligne coordonnée $\Gamma_{x_{0}}$ qui passe par le point $(x_{0},y_{0},x_{0}^{2}-y_{0}^{2})$ a pour équation $z=x_{0}^{2}-y^{2}$ . Il s'agit d'une parabole de centre $(x_{0},0,x_{0}^{2})$ et de foyer $(x_{0},0,x_{0}^{2}-\frac{1}{4})$ dans le plan $x=x_{0}$ . La seconde ligne coordonnée $\Gamma_{y_{0}}$ a pour équation $z=x^{2}-y_{0}^{2}$ . Il s'agit d'une parabole de centre $(0,y_{0},-y_{0}^{2})$ et de foyer $(0,y_{0},-y_{0}^{2}+\frac{1}{4})$ dans le plan $y=y_{0}$ . Le fait que les lignes coordonnées de cette surface soient des paraboles explique la présence du terme paraboloïde dans la dénomination de la surface. 

Cette façon de visualiser les surfaces par lignes coordonnées est également largement utilisée par les logiciels graphiques. Par exemple, la commande plot3d de MAPLE permet de représenter une surface sous cette forme, La surface cartésienne qui est le graphe de $f:(x,y)\mapsto2500+\frac{1}{20}y\sin(\frac{x}{100})-(\frac{y}{100})^{2}+\frac{x}{100}$ se visualise à l'aide de lignes coordonnées de là manière suivante sous MAPLE. 

$$
> \text { plot3d } (f (x, y), x = - 3 0 0.. 3 0 0, y = - 5 0 0.. 5 0 0, \text { grid } = [ 2 0, 2 0 ]);
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/efd0dc58d7369fb1f3bd9865cad5a70bb8ad5e4d3855e6d99a7bd06affa431fd.jpg)


## 11.2.2 Plan tangent à une surface cartésienne

Rappelons $^{(17)}$ que si f est une fonction de R dans R dérivable en $x_{0} \in R$ alors la tangente au graphe de f au point $(x_{0}, f(x_{0}))$ est la droite d'équation 

$$
y = f (x _ {0}) + (x - x _ {0}) f ^ {\prime} (x _ {0})
$$

dont un vecteur directeur est $\mathbf{u} = (1, f'(x_0))$ . Nous allons voir qu'il est possible d'étendre cette notion aux fonctions de $\mathbb{R}^2$ dans $\mathbb{R}$ . 

Une application $f$ d'un sous-ensemble $U$ de $\mathbb{R}^{2}$ à valeurs dans $\mathbb{R}$ qui est de classe $C^{1}$ admet un graphe $S$ qui est une surface cartésienne de classe $C^{1}$ . On définit le plan tangent au point $(x_{0},y_{0},f(x_{0},y_{0}))$ de la surface $S$ comme étant le plan contenant les droites tangentes aux deux lignes coordonnées $\Gamma_{x_{0}}$ et $\Gamma_{y_{0}}$ passant par ce point. 

La première ligne coordonnée $\Gamma_{x_0}$ est le graphe de $g:y\in\mathbb{R}\mapsto f(x_0,y)$ et la pente de la tangente à cette courbe en $y_0$ est $g'(y_0)=\partial_yf(x_0,y)$ . Cela signifie que le vecteur 

$$
\mathbf {u} = \left( \begin{array}{c} 0 \\ 1 \\ \partial_ {y} f (x _ {0}, y _ {0}) \end{array} \right)
$$

est un vecteur directeur de la tangente à la ligne coordonnée $\Gamma_{x_{0}}$ . De la même façon, on peut vérifier que le vecteur 

$$
\mathbf {v} = \left( \begin{array}{c} 1 \\ 0 \\ \partial_ {x} f (x _ {0}, y _ {0}) \end{array} \right)
$$

est un vecteur tangent à la ligne coordonnée $\Gamma_{y_0}$ d'équation $z = f(x, y_0)$ . Les deux vecteurs $\mathbf{u}$ et $\mathbf{v}$ étant linéairement indépendants, ils engendrent un plan dans $\mathbb{R}^3$ . Ce plan est appelé plan tangent à la surface $S$ au point $(x_0, y_0, f(x_0, y_0))$ . 

DÉFINITION 11.6 (Plan tangent)
Soient f une application de classe $C^{1}$ définie sur un ouvert U de $R^{2}$ , à valeurs dans R et $(x_{0}, y_{0})$ un élément de U. Le plan tangent à la surface cartésienne S d'équation $z = f(x, y)$ au point $M_{0} = (x_{0}, y_{0}, f(x_{0}, y_{0}))$ est le plan passant par $M_{0}$ et dirigé par les vecteurs $^{(18)}$ 

$$
\mathbf {u} = \left( \begin{array}{c} 1 \\ 0 \\ \partial_ {x} f (x _ {0}, y _ {0}) \end{array} \right) \quad e t \quad \mathbf {v} = \left( \begin{array}{c} 0 \\ 1 \\ \partial_ {y} f (x _ {0}, y _ {0}) \end{array} \right).
$$

Un vecteur normal N au plan tangent en $M_{0} = (x_{0}, y_{0}, f(x_{0}, y_{0}))$ à la surface cartésienne S d'équation $z = f(x, y)$ est obtenu en effectuant le produit vectoriel entre les deux vecteurs u et v; on a 

$$
\mathbf {N} = \left( \begin{array}{c} 1 \\ 0 \\ \partial_ {x} f (x _ {0}, y _ {0}) \end{array} \right) \wedge \left( \begin{array}{c} 0 \\ 1 \\ \partial_ {y} f (x _ {0}, y _ {0}) \end{array} \right) = \left( \begin{array}{c} - \partial_ {x} f (x _ {0}, y _ {0}) \\ - \partial_ {y} f (x _ {0}, y _ {0}) \\ 1 \end{array} \right).
$$

On en déduit $^{(19)}$ que l'équation du plan tangent est : 

$$
\boxed {z = f \left(x _ {0}, y _ {0}\right) + \left(x - x _ {0}\right) \frac {\partial f}{\partial x} \left(x _ {0}, y _ {0}\right) + \left(y - y _ {0}\right) \frac {\partial f}{\partial y} \left(x _ {0}, y _ {0}\right).}\tag{1}
$$

Exemple Les surfaces cartésiennes d'équation $z = f_{1}(x,y)$ et $z = f_{2}(x,y)$ où 

$$
f _ {1}: (x, y) \in \mathbb {R} ^ {2} \longmapsto e ^ {x + y} \quad \text {   et   } \quad f _ {2}: (x, y) \in \mathbb {R} ^ {2} \longmapsto 2 - \frac {1}{(1 + x) (1 + y)}
$$

passent toutes les deux par le point $(0,0,1)$ car $f_{1}(0,0) = f_{2}(0,0) = 1$ . Déterminons leur plan tangent au point $(0,0,1)$ . On a 

$$
\frac {\partial f _ {1}}{\partial x} (x, y) = \frac {\partial f _ {1}}{\partial y} (x, y) = e ^ {x + y} \quad \text {   donc   } \quad \frac {\partial f _ {1}}{\partial x} (0, 0) = \frac {\partial f _ {1}}{\partial y} (0, 0) = 1.
$$

L'équation du plan tangent en $(0,0,1)$ à la surface cartésienne $S_{1}$ qui est le graphe de $f_{1}$ est donc $z = 1 + x + y$ . Par ailleurs, on a 

$$
\frac {\partial f _ {2}}{\partial x} (x, y) = \frac {1}{(1 + x) ^ {2} (1 + y)} \quad \text { et } \quad \frac {\partial f _ {2}}{\partial y} (x, y) = \frac {1}{(1 + y) ^ {2} (1 + x)}
$$

donc $\partial_x f_2(0,0) = \partial_y f_2(0,0) = 1$ et l'équation du plan tangent en $(0,0,1)$ à la surface cartésienne $S_2$ qui est le graphe de $f_2$ est $z = 1 + x + y$ . Les deux surfaces cartésiennes $S_1$ et $S_2$ ont le même plan tangent en $(0,0,1)$ . On dit que les deux surfaces sont des surfaces tangentes. 

On peut visualiser les deux surfaces cartésiennes $S_{1}$ et $S_{2}$ ainsi que leur plan tangent en $(0,0,1)$ en ayant recours à MAPLE. 

```javascript
> f1:=(x,y)-> exp(x+y):
> f2:=(x,y)-> 2-1/((1+x)*(1+y)):
> plot3d({f1(x,y),f2(x,y),1+x+y},x=-1..1,y=-1..1,view=-10..10); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/57d483aedc4be9cf57909ebbb326f0dff429db0b4ac07ec7cb131ca14cd5c172.jpg)


## 11.2.3 Position d'une surface par rapport à son plan tangent

La droite tangente au graphe d'une fonction $f$ de $\mathbb{R}$ dans $\mathbb{R}$ en un point $(x_0, f(x_0))$ a pour équation $y = f(x_0) + (x - x_0)f'(x_0)$ . Rappelons $^{(20)}$ que la position de la courbe par rapport à sa tangente est obtenue en déterminant le signe de $\Delta = f(x) - (f(x_0) + (x - x_0)f'(x_0))$ . De la même manière, la position d'une surface cartésienne, qui est le graphe d'une fonction $f$ de $\mathbb{R}^2$ dans $\mathbb{R}$ , par rapport à son plan tangent en un point $(x_0, y_0, f(x_0, y_0))$ est obtenue en étudiant le signe de de la différence 

$$
\Delta = f (x, y) - \left(f (x _ {0}, y _ {0}) + (x - x _ {0}) \partial_ {x} f (x _ {0}, y _ {0}) + (y - y _ {0}) \partial_ {y} f (x _ {0}, y _ {0})\right).
$$

Si $f$ est de classe $\mathcal{C}^2$ , en utilisant la formule de Taylor $^{(21)}$ à l'ordre 2 au voisinage de $(x_0, y_0)$ , on obtient : 

$$
\begin{array}{l} \Delta = \frac {1}{2} \big ((x - x _ {0}) ^ {2}   \partial_ {x ^ {2}} ^ {2} f (x _ {0}, y _ {0}) + 2 (x - x _ {0}) (y - y _ {0})   \partial_ {x y} ^ {2} f (x _ {0}, y _ {0}) \\ \qquad \qquad \qquad + (y - y _ {0}) ^ {2}   \partial_ {y ^ {2}} ^ {2} f (x _ {0}, y _ {0}) \big) + \mathcal {O} _ {(x _ {0}, y _ {0})} (\| (x - x _ {0}, y - y _ {0}) \| ^ {2}) \\ = \frac {1}{2} ^ {t} \binom {x - x _ {0}} {y - y _ {0}} \cdot \mathrm{H} _ {f} (x _ {0}, y _ {0}) \cdot \binom {x - x _ {0}} {y - y _ {0}} + \mathcal {O} _ {(x _ {0}, y _ {0})} (\| (x - x _ {0}, y - y _ {0}) \| ^ {2}). \end{array}
$$

Le signe de $\Delta$ au voisinage de $(x_0, y_0)$ est $^{(22)}$ donné par le signe de la quantité 

$$
{ } ^ { t } \binom { x - x _ { 0 } } { y - y _ { 0 } } \cdot \mathrm{H} _ { f } ( x _ { 0 } , y _ { 0 } ) \cdot \binom { x - x _ { 0 } } { y - y _ { 0 } } .
$$

Il dépend des valeurs propres de la matrice hessienne $\mathrm{H}_{f}(x_{0},y_{0})\in\mathcal{M}_{2}(\mathbb{R})$ . Rappelons $^{(23)}$ que sous l'hypothèse où f est de classe $C^{2}$ , le théorème de Schwarz indique que la matrice $\mathrm{H}_{f}(x_{0},y_{0})$ est symétrique et que par conséquent ses deux valeurs propres sont réelles. Selon le signe de celles-ci, on peut déterminer $^{(22)}$ localement la position relative de la surface par rapport à son plan tangent en $(x_{0},y_{0},f(x_{0},y_{0}))$ . Les différentes situations envisageables au voisinage de ce point sont précisées dans la proposition suivante. 

PROPOSITION 11.1 (Position du plan tangent)
Soit f une application de classe $C^{2}$ définie sur un ouvert U de $R^{2}$ à valeurs dans R et soient $\lambda_{1}$ et $\lambda_{2}$ (avec $\lambda_{1} \leqslant \lambda_{2}$ ) les deux valeurs propres réelles de la matrice hessienne de f en $(x_{0}, y_{0}) \in U$ .
La position de la surface cartésienne d'équation $z = f(x, y)$ par rapport à son plan tangent en $M_{0} = (x_{0}, y_{0}, f(x_{0}, y_{0}))$ est donnée, au voisinage de $M_{0}$ , de la manière suivante :
1. si $0 < \lambda_{1} \leqslant \lambda_{2}$ alors le plan tangent en $M_{0}$ est en dessous de la surface;
2. si $\lambda_{1} \leqslant \lambda_{2} < 0$ alors le plan tangent en $M_{0}$ est au-dessus de la surface;
3. si $\lambda_{1} < 0 < \lambda_{2}$ alors le plan tangent en $M_{0}$ traverse la surface;
4. si $\lambda_{1} = 0$ ou $\lambda_{2} = 0$ alors on ne peut pas conclure. 

## Exemples

1. Considérons le paraboloïde elliptique d'équation $z = x^{2} + y^{2}$ . L'application $f: (x, y) \in \mathbb{R}^{2} \mapsto x^{2} + y^{2}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$ et a pour dérivées partielles premières en $(x, y) \in \mathbb{R}^{2}$ 

$$
\frac {\partial f}{\partial x} (x, y) = 2 x \quad \text { et } \quad \frac {\partial f}{\partial y} (x, y) = 2 y.
$$

En $(0,0)$ , ces deux dérivées sont nulles et l'équation du plan tangent est z = 0. Les dérivées partielles secondes de f sont 

$$
\frac {\partial^ {2} f}{\partial x ^ {2}} (x, y) = \frac {\partial^ {2} f}{\partial y ^ {2}} (x, y) = 2 \quad \mathrm{et} \quad \frac {\partial^ {2} f}{\partial x \partial y} (x, y) = \frac {\partial^ {2} f}{\partial y \partial x} (x, y) = 0
$$

ce qui implique que la matrice hessienne de $f$ en (0, 0) est : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} 2 & 0 \\ 0 & 2 \end{array} \right).
$$

Elle admet une valeur propre double qui est 2. D'après la proposition 11.1, on en déduit qu'au voisinage de l'origine le paraboloïde elliptique est au-dessus du plan $z=0$ . La proposition 11.1 ne permet de préciser la position du paraboloïde par rapport au plan tangent d'équation $z=0$ qu'au voisinage de l'origine mais comme que pour tout $(x,y)\in\mathbb{R}^{2}$ on a $f(x,y)=x^{2}+y^{2}\geqslant0$ , on peut affirmer que le paraboloïde est partout au-dessus du plan d'équation $z=0$ . 

On peut visualiser avec MAPLE le paraboloïde et son plan tangent à l'origine. 

$$
> \text { plot3d } (\{x ^ {2} + y ^ {2}, 0 \}, x = - 1.. 1, y = - 1.. 1);
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/ad7505c7a1674575c9c4b42a77c9603da88ad111635a420fb78e55af55b95a54.jpg)


2. Considérons le paraboloïde hyperbolique d'équation $z = x^{2} - y^{2}$ . L'application $f: (x, y) \in \mathbb{R}^{2} \mapsto x^{2} - y^{2}$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$ et a pour dérivées partielles premières en $(x, y) \in \mathbb{R}^{2}$ 

$$
{\frac {\partial f}{\partial x}} (x, y) = 2 x \quad \mathrm{et} \quad {\frac {\partial f}{\partial y}} (x, y) = - 2 y.
$$

En (0, 0), ces deux dérivées sont nulles et l'équation du plan tangent est $z = 0$ . Les dérivées partielles secondes de $f$ sont 

$$
\frac {\partial^ {2} f}{\partial x ^ {2}} (x, y) = 2, \quad \frac {\partial^ {2} f}{\partial y ^ {2}} (x, y) = - 2 \quad \mathrm{et} \quad \frac {\partial^ {2} f}{\partial x \partial y} (x, y) = \frac {\partial^ {2} f}{\partial y \partial x} (x, y) = 0
$$

ce qui implique que la matrice hessienne de $f$ en (0, 0) est : 

$$
\mathrm{H} _ {f} (0, 0) = \left( \begin{array}{c c} 2 & 0 \\ 0 & - 2 \end{array} \right).
$$

Elle possède deux valeurs propres distinctes qui sont 2 et -2. D'après la proposition 11.1, on en déduit que le plan z = 0 traverse la surface au point $(0,0)$ . On peut visualiser avec MAPLE la surface et son plan tangent à l'origine. 

$$
> \text { plot3d } (\{x ^ {\wedge} 2 - y ^ {\wedge} 2, 0 \}, x = - 1.. 1, y = - 1.. 1);
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/1160372f671584f4e30623b33f7bfb7cf36f9e68643ed6c0dcc59fb916c61174.jpg)


## 11.3 Étude des arcs paramétrés

Dans cette partie $I$ et $J$ désignent deux intervalles dans $\mathbb{R}$ . Nous définissons en toute généralité la notion d'arc paramétré dans $\mathbb{R}^{n}$ ; les deux cas particuliers importants sont le cas $n = 2$ correspondant aux arcs paramétrés dans le plan et le cas $n = 3$ correspondant aux arcs paramétrés dans l'espace. 

## 11.3.1 Classification des arcs paramétrés

Plusieurs arcs paramétrés $^{(24)}$ peuvent avoir la même image et décrire la même courbe paramétrée. Par exemple, le demi-cercle de centre $(0,0)$ et de rayon 1 situé dans le demi-plan supérieur peut être décrit par les deux arcs paramétrés $\varphi:t\in[0,\pi]\mapsto(\cos(t),\sin(t))$ et $\psi:t\in[-1,1]\mapsto(t,\sqrt{1-t^{2}})$ . Il est donc naturel de vouloir essayer de regrouper certains arcs paramétrés décrivant une même courbe et possédant des propriétés communes. Ce regroupement s'effectue par le biais d'une relation d'équivalence sur l'ensemble des arcs paramétrés. 

DÉFINITION 11.7 (Arcs paramétrés $\mathcal{C}^k$ -équivalents)  
Soit $k \in \mathbb{N}^* \cup \{\infty\}$ . On dit que l'arc paramétré $\psi \in \mathcal{C}^0(J, \mathbb{R}^n)$ est $\mathcal{C}^k$ -équivalent à l'arc paramétré $\varphi \in \mathcal{C}^0(I, \mathbb{R}^n)$ s'il existe un $\mathcal{C}^k$ -difféomorphisme $^{(25)}$ $\theta$ de $I$ sur $J$ tel que l'on ait $\varphi = \psi \circ \theta$ . 

Si l'arc paramétré $\psi \in \mathcal{C}^{0}(J,\mathbb{R}^{n})$ est $\mathcal{C}^{k}$ -équivalent à l'arc paramétré $\varphi \in \mathcal{C}^{0}(I,\mathbb{R}^{n})$ , on dit que $\psi$ se déduit de $\varphi$ par le changement de paramétrage $\theta$ . 

<table><tr><td>PROPOSITION 11.2 (Arc géométrique)Pour tout <eq>k \in \mathbb{N}^{*} \cup \{\infty\}</eq>, la relation <eq>\mathcal{R}</eq> définie par « les arcs paramétrés <eq>\psi \in \mathcal{C}^{0}(J, \mathbb{R}^{n})</eq> et <eq>\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})</eq> sont <eq>\mathcal{C}^{k}</eq>-équivalents » est une relation d’équivalence<eq>^{(26)}</eq> sur l’ensemble des arcs paramétrés. On appelle arc géométrique de classe <eq>\mathcal{C}^{k}</eq> toute classe d’équivalence<eq>^{(26)}</eq> pour cette relation.</td></tr></table>

Démonstration Pour montrer que la relation R est une relation d'équivalence sur l'ensemble des arcs paramétrés, il faut montrer $^{(26)}$ qu'elle est réflexive, symétrique et transitive. 

$\triangleq$ La relation $\mathcal{R}$ est réflexive puisque tout arc paramétré $\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ est équivalent à lui-même. On a en effet $\varphi = \varphi \circ \theta$ où $\theta$ est l'identité et l'identité est un $\mathcal{C}^{k}$ -difféomorphisme pour tout $k \in \mathbb{N}^{*} \cup \{\infty\}$ . 

$\geq$ Montrons que la relation $\mathcal{R}$ est symétrique. Si $\varphi \in \mathcal{C}^0(I, \mathbb{R}^n)$ est un arc paramétré $\mathcal{C}^k$ -équivalent à l'arc paramétré $\psi \in \mathcal{C}^0(J, \mathbb{R}^n)$ alors il existe un $\mathcal{C}^k$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta$ . L'application $\theta$ étant bijective, on a $\psi = \varphi \circ \theta^{-1}$ où $\theta^{-1}$ désigne la bijection réciproque de $\theta$ et par définition d'un difféomorphisme $^{(25)}$ , l'application $\theta^{-1}$ est aussi un $\mathcal{C}^k$ -difféomorphisme. La relation $\psi = \varphi \circ \theta^{-1}$ permet donc de conclure que l'arc paramétré $\psi \in \mathcal{C}^0(J, \mathbb{R}^n)$ est $\mathcal{C}^k$ -équivalent à l'arc paramétré $\varphi \in \mathcal{C}^0(I, \mathbb{R}^n)$ . 

$\triangleright$ Montrons que la relation $\mathcal{R}$ est transitive. Considérons trois arcs paramétrés $\varphi \in \mathcal{C}^0(I, \mathbb{R}^n)$ , $\psi \in \mathcal{C}^0(J, \mathbb{R}^n)$ et $\zeta \in \mathcal{C}^0(K, \mathbb{R}^n)$ où $I$ , $J$ et $K$ désignent trois intervalles de $\mathbb{R}$ et supposons d'une part que $\psi$ est $\mathcal{C}^k$ -équivalent à $\varphi$ et d'autre part que $\zeta$ est $\mathcal{C}^k$ -équivalent à $\psi$ . Nous devons montrer que $\zeta$ est $\mathcal{C}^k$ -équivalent à $\varphi$ . D'après les hypothèses, il existe un $\mathcal{C}^k$ -difféomorphisme $\theta_1$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta_1$ et il existe un $\mathcal{C}^k$ -difféomorphisme $\theta_2$ de $J$ sur $K$ tel que $\psi = \zeta \circ \theta_2$ . On en déduit que $\varphi = \zeta \circ \theta_2 \circ \theta_1$ . L'application $\theta = \theta_2 \circ \theta_1$ qui est la composée de deux bijections de classe $\mathcal{C}^k$ est une bijection de classe $\mathcal{C}^k$ sur $I$ . Sa bijection réciproque $\theta^{-1} = \theta_1^{-1} \circ \theta_2^{-1}$ qui est la composée de deux bijections de classe $\mathcal{C}^k$ est une bijection de classe $\mathcal{C}^k$ sur $K$ . L'application $\theta$ est donc un $\mathcal{C}^k$ -difféomorphisme de $I$ sur $K$ et la relation $\varphi = \zeta \circ \theta$ indique que l'arc paramétré $\zeta$ est $\mathcal{C}^k$ -équivalent à l'arc paramétré $\varphi$ . 

On ne confondra pas arc paramétré et arc géométrique. Un arc paramétré est une application d'un intervalle de R dans $R^{n}$ alors qu'un arc géométrique, défini comme une classe d'équivalence pour la relation R, est un ensemble d'applications; c'est l'ensemble de tous les arcs paramétrés $C^{k}$ -équivalents à un arc paramétré donné (que l'on appelle le représentant de la classe). 

## Remarques

1. Comme une application de classe $\mathcal{C}^k$ est également de classe $\mathcal{C}^\ell$ pour tout entier $\ell$ tel que $1 \leqslant \ell \leqslant k$ , si deux arcs paramétrés sont $\mathcal{C}^k$ -équivalents alors ils sont également $\mathcal{C}^\ell$ -équivalents pour tout entier $\ell$ tel que $1 \leqslant \ell \leqslant k$ . 

2. Deux arcs paramétrés $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{0}(J,\mathbb{R}^{n})$ qui sont $\mathcal{C}^{k}$ -équivalents ont pour image la même courbe paramétrée $C$ puisque $\varphi(I)=\psi(\theta(I))=\psi(J)$ . Ces deux arcs paramétrés appartiennent au même arc géométrique $\gamma_{\varphi}$ ; la courbe paramétrée $C$ qui est leur image commune est appelée support de l'arc géométrique $\gamma_{\varphi}$ . 

On peut représenter schématiquement la situation de la manière suivante : 

$$
\begin{array}{c c c} \text {Arcs paramétrés} & \text {Arc géométrique} \\ \mathcal {C} ^ {k} \text {-équivalents} & = \text {classe d'équivalence} \\ \varphi : I \mapsto \mathbb {R} ^ {n} & \\ \psi_ {1}: J _ {1} \mapsto \mathbb {R} ^ {n} & \gamma_ {\phi} = \{\psi_ {k}: J _ {k} \mapsto \mathbb {R} ^ {n} ; \psi_ {k}   \mathcal {R}   \varphi \} \\ \psi_ {2}: J _ {2} \mapsto \mathbb {R} ^ {n} & \\ & & \text {Support} \\ & & \text {de l'arc géométrique} \end{array}
$$

Deux arcs paramétrés peuvent avoir pour image la même courbe paramétrée sans être $C^{k}$ -équivalents pour aucun $k \in N^{*} \cup \{\infty\}$ comme le montrent les exemples suivants. 

## Exemples

1. Les deux arcs paramétrés 

$$
\varphi : t \in [ 0, \pi ] \longmapsto (\cos (t), \sin (t)) \quad \text { et } \quad \psi : t \in [ - 1, 1 ] \longmapsto (t, \sqrt {1 - t ^ {2}})
$$

vérifient $\varphi = \psi \circ \theta$ où $\theta : t \in [0, \pi] \mapsto \cos(t) \in [-1, 1]$ . L'application $\theta$ est une bijection de classe $C^\infty$ dont la réciproque arccos n'est pas dérivable en $-1$ et $1$ . Il ne s'agit donc pas d'un $C^1$ -difféomorphisme et par conséquent les arcs paramétrés $\varphi$ et $\psi$ ne sont pas $C^1$ -équivalents bien qu'ils aient la même image : le demi-cercle de centre $(0, 0)$ et de rayon $1$ situé dans le demi-plan supérieur. Toutefois, l'application arccos étant de classe $C^\infty$ sur $]-1, 1[$ , les deux arcs paramétrés 

$$
\varphi : t \in ] 0, \pi [ \longmapsto (\cos (t), \sin (t)) \quad \text { et } \quad \psi : t \in ] - 1, 1 [ \longmapsto (t, \sqrt {1 - t ^ {2}})
$$

sont $\mathcal{C}^{\infty}$ -équivalents. 

## 2. Les deux arcs paramétrés

$$
\varphi : t \in [ 0, 1 ] \longmapsto (t, t) \quad \text { et } \quad \psi : t \in [ 0, 1 ] \longmapsto (1 - t, 1 - t)
$$

sont $\mathcal{C}^{\infty}$ -équivalents. En effet, on a $\varphi = \psi \circ \theta$ où $\theta : t \in [0,1] \mapsto 1 - t \in [0,1]$ est un $\mathcal{C}^{\infty}$ -difféomorphisme $\operatorname{car}^{(27)}$ c'est une application 

- de classe $\mathcal{C}^{\infty}$ sur $[0,1]$ , 

- injective puisque strictement décroissante sur $[0,1]$ , 

- surjective puisque $\theta([0,1]) = [0,1]$ , 

- dont la dérivée $\theta'$ ne s'annule pas sur [0, 1]. 

Ils ont pour image la courbe paramétrée $\{(x,y)\in\mathbb{R}^{2}; x\in[0,1]$ et $x=y\}$ , autrement dit le segment de droite joignant le point de coordonnées $(1,1)$ à l'origine $(0,0)$ . 

3. Les arcs paramétrés 

$$
\varphi : t \in [ - 1, 1 ] \longmapsto (1 - | t |, 1 - | t |) \quad \text { et } \quad \psi : t \in [ 0, 1 ] \mapsto (t, t)
$$

ont pour image la courbe paramétrée $\{(x,y)\in\mathbb{R}^{2}\ ;\ x\in[0,1]\ \text{et}\ x=y\}$ , autrement dit le segment de droite joignant le point de coordonnées (1,1) à l'origine. Cependant, ces deux arcs paramétrés ne sont $C^{k}$ -équivalents pour aucune valeur de $k\in\mathbb{N}^{*}\cup\{\infty\}$ . En effet, pour que ces arcs paramétrés soient $C^{k}$ -équivalents, il doit exister un $C^{k}$ -difféomorphisme $\theta$ de $[-1,1]$ dans [0,1] tel que $\varphi=\psi\circ\theta$ , autrement dit tel que 

$$
\forall t \in [ - 1, 1 ] \quad 1 - | t | = \theta (t).
$$

La seule application $\theta$ telle que $\varphi = \psi \circ \theta$ est donc $\theta : t \in [-1, 1] \mapsto 1 - |t|$ ; elle n'est pas bijective (remarquer par exemple que $\theta(1) = \theta(-1) = 0$ ) donc ce n'est pas un difféomorphisme. 

4. Montrons que l'arc paramétré $\varphi : t \in [0,1] \mapsto ((t + t^{\frac{3}{2}})^{2}, 0)$ qui est de classe $\mathcal{C}^{2}$ et l'arc paramétré $\psi : t \in [0,2] \mapsto (t^{2}, 0)$ qui est de classe $\mathcal{C}^{\infty}$ sont $\mathcal{C}^{1}$ -équivalents mais ne sont pas $\mathcal{C}^{2}$ -équivalents. Remarquons tout d'abord que $\psi$ est de classe $\mathcal{C}^{2}$ sur $[0,1]$ mais n'est pas de classe $\mathcal{C}^{3}$ ; en effet, la première fonction coordonnées s'écrit $\psi_{1}: t \mapsto t^{3} + 2t^{\frac{5}{2}} + t^{2}$ et la fonction puissance $5/2$ est deux fois dérivable sur $[0,1]$ et admet pour dérivée seconde l'application $t \in [0,1] \mapsto \frac{15}{4}\sqrt{t}$ qui est continue sur $[0,1]$ mais n'est pas dérivable en 0. Établir que les arc paramétrés $\varphi$ et $\psi$ sont $\mathcal{C}^{1}$ -équivalents revient à établir l'existence d'un $\mathcal{C}^{1}$ -difféomorphisme $\theta$ de $[0,1]$ dans $[0,2]$ tel que $\varphi = \psi \circ \theta$ , autrement dit tel que 

$$
\forall t \in [ 0, 1 ] \qquad \big ((t + t ^ {\frac {3}{2}}) ^ {2}, 0 \big) = (\theta^ {2} (t), 0).
$$

Le fait que $\theta$ doit être continue implique que $\theta$ est l'une des deux applications 

$$
t \in [ 0, 1 ] \longmapsto t + t ^ {\frac {3}{2}} \quad \text { ou } \quad t \in [ 0, 1 ] \longmapsto - (t + t ^ {\frac {3}{2}}).
$$

Seule la première de ces deux applications est à valeurs dans [0,2] ce qui implique que $\theta : t \in [0,1] \mapsto t + t^{\frac{3}{2}} \in [0,2]$ . Cette application : 

- est de classe $\mathcal{C}^1$ sur $[0,1]$ mais n'est pas de classe $\mathcal{C}^2$ sur $[0,1]$ car elle n'est pas deux fois dérivable en $0$ , 

- est injective puisqu'elle est strictement croissante sur $[0,1]$ , 

- est surjective puisque $\theta([0,1]) = [0,2]$ , 

- admet une dérivée $\theta': t \in [0,1] \mapsto 1 + \frac{3}{2}\sqrt{t}$ qui ne s'annule pas sur $[0,1]$ . 

On en conclut $^{(27)}$ que l'application $\theta$ est $C^{1}$ -difféomorphisme mais n'est pas un $C^{2}$ -difféomorphisme; les deux arcs paramétrés $\varphi$ et $\psi$ sont donc $C^{1}$ -équivalents mais ne sont pas $C^{2}$ -équivalents. 

## Exercice 11.1

1 - Montrer que les applications $\varphi_{1}: t \in [0, 1[ \mapsto (\cos(2\pi t^{2}), \sin(2\pi t^{2}))$ et $\varphi_{2}: t \in [0, 2\pi[ \mapsto (\cos(t), \sin(t))$ définissent des arcs paramétrés simples ayant la même image. 

2 - Ces arcs paramétrés sont-ils $\mathcal{C}^1$ -équivalents? 

3 - Montrer que l'arc paramétré $\varphi_{3}: t \in]0,1] \mapsto (\cos(2\pi t^{2}), \sin(2\pi t^{2}))$ est 

$C^{\infty}$ -équivalent à l'arc paramétré $\varphi_{4}: t \in]0, 2\pi]\mapsto(\cos(t), \sin(t))$ . 

## Orientation des arcs paramétrés

Soient $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{0}(J,\mathbb{R}^{n})$ deux arcs paramétrés $\mathcal{C}^{k}$ -équivalents. D'après la définition 11.7, il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi=\psi\circ\theta$ . Tous les difféomorphismes d'un intervalle de $\mathbb{R}$ vers un intervalle de $\mathbb{R}$ étant des applications strictement monotones $^{(28)}$ , on peut les classer en deux catégories : ceux qui sont strictement croissants et ceux qui sont strictement décroissants. Cela nous amène à introduire la définition suivante. 

DÉFINITION 11.8 Soient $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{0}(J,\mathbb{R}^{n})$ deux arcs paramétrés $\mathcal{C}^{k}$ -équivalents ( $k\in\mathbb{N}^{*}\cup\{\infty\}$ ). On dit que les deux arcs paramétrés $\varphi$ et $\psi$ sont $\mathcal{O}^{k}$ -équivalents s'il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta$ de $I$ sur $J$ , strictement croissant tel que $\varphi=\psi\circ\theta$ . 

Considérons un arc paramétré $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et notons $\gamma_{\varphi}$ l'arc géométrique correspondant à la classe d'équivalence $c\ell(\varphi)$ de $\varphi$ pour la relation $\mathcal{R}:\ll$ être $\mathcal{C}^{k}$ -équivalent $\gg$ , voir la proposition 11.2. L'arc géométrique $\gamma_{\varphi}$ est l'ensemble des arcs paramétrés qui sont $\mathcal{C}^{k}$ -équivalents à l'arc paramétré $\varphi$ et la définition 11.8 introduit une relation d'équivalence sur l'ensemble $c\ell(\varphi)$ qui permet de regrouper entre eux les arcs paramétrés de $\gamma_{\varphi}$ qui se déduisent l'un de l'autre par un changement de paramétrage strictement croissant. 

Exercice 11.2 Montrer que la relation $\mathcal{R}_{\mathcal{O}}$ définie par « les arcs paramétrés $\varphi \in \mathcal{C}^{0}(J, \mathbb{R}^{n})$ et $\psi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ sont $\mathcal{O}^{k}$ -équivalents » est une relation d'équivalence sur l'ensemble des arcs paramétrés $^{(29)}$ . 

LEMME 11.1 Tout arc géométrique de classe $\mathcal{C}^{k}$ est la réunion d'au plus deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ : « être $\mathcal{O}^{k}$ -équivalent ». 

Démonstration Raisonnons par l'absurde; supposons qu'il y ait au moins trois classes d'équivalence, pour la relation $\mathcal{R}_{\mathcal{O}}$ dans un arc géométrique $\gamma$ . Notons $\varphi_{1} \in \mathcal{C}^{0}(I_{1}, \mathbb{R}^{n})$ , $\varphi_{2} \in \mathcal{C}^{0}(I_{2}, \mathbb{R}^{n})$ et $\varphi_{3} \in \mathcal{C}^{0}(I_{3}, \mathbb{R}^{n})$ trois arcs paramétrés appartenant à $\gamma$ et représentant ces trois classes pour la relation $\mathcal{R}_{\mathcal{O}}$ . Les trois arcs $\varphi_{1}$ , $\varphi_{2}$ et $\varphi_{3}$ sont par hypothèse $C^{k}$ -équivalents deux à deux (car ils appartiennent à $\gamma$ ) mais ne sont pas $O^{k}$ -équivalents (car ils n'appartiennent pas à la même classe d'équivalence pour $\mathcal{R}_{\mathcal{O}}$ ). Il existe par conséquent un $C^{k}$ -difféomorphisme $\theta_{12}$ de $I_{2}$ vers $I_{1}$ qui n'est pas strictement croissant tel que $\varphi_{2} = \varphi_{1} \circ \theta_{12}$ . Puisqu'un difféomorphisme d'un intervalle de $\mathbb{R}$ vers un intervalle de $\mathbb{R}$ qui n'est pas strictement croissant est strictement décroissant $^{(28)}$ , l'application $\theta_{12}$ est strictement décroissante. De même, il existe un $C^{k}$ -difféomorphisme $\theta_{23}$ de $I_{3}$ vers $I_{2}$ , strictement décroissant, tel que $\varphi_{3} = \varphi_{2} \circ \theta_{23}$ . On déduit de ces considérations que $\varphi_{3} = \varphi_{1} \circ \theta_{12} \circ \theta_{23}$ , autrement dit que $\varphi_{3} = \varphi_{1} \circ \theta$ où $\theta = \theta_{12} \circ \theta_{23}$ est un $C^{k}$ -difféomorphisme de $I_{3}$ dans $I_{1}$ . L'application $\theta$ est strictement croissante car c'est la composée de deux applications strictement décroissantes. On peut donc affirmer d'après la relation $\varphi_{3} = \varphi_{1} \circ \theta$ que les arcs $\varphi_{1}$ et $\varphi_{3}$ sont $O^{k}$ -équivalents. Cela contredit l'hypothèse initiale. Il ne peut donc exister plus de deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ dans un arc géométrique $\gamma$ . 

Il découle du lemme 11.1, qu'un arc géométrique admet ou bien une ou bien deux classes d'équivalence. 

## DÉFINITION 11.9 (Arc orientable)

On dit qu'un arc géométrique est orientable lorsqu'il est la réunion d'exactement deux classes d'équivalence pour la relation « être $\mathcal{O}^k$ -équivalent ». Orienter un arc géométrique, c'est choisir l'une de ces deux classes. 

## Exemples

1. Considérons dans le plan, la droite D passant par le point A de coordonnées $(1,1)$ et dirigée par le vecteur de composantes $(1,-1)$ , voir la figure 3. Un paramétrage de la droite D est, voir p. 724, 

$$
\varphi : t \in \mathbb {R} \longmapsto (1 + t, 1 - t).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/58c79d79cc20f0e76664fc0c2a61d4bc7476820ebf299b45734295b5133c1dde.jpg)



Fig. 3 Situation considérée.


Un autre vecteur directeur de la droite D est le vecteur de composantes $(-2,2)$ et la droite passe par le point B de coordonnées $(2,0)$ . Cette seconde description conduit à proposer pour autre paramétrage de la droite D, voir p. 724, 

$$
\psi : t \in \mathbb {R} \longmapsto (2 - 2 t, 2 t).
$$

Les deux arcs paramétrés $\varphi$ et $\psi$ sont $\mathcal{C}^{\infty}$ -équivalents puisque $\varphi = \psi \circ \theta$ où $\theta : t \in \mathbb{R} \mapsto \frac{1}{2}(1 - t) \in \mathbb{R}$ est un $\mathcal{C}^{\infty}$ -difféomorphisme. Puisque l'application $\theta$ est strictement décroissante sur $\mathbb{R}$ , les deux arcs paramétrés $\varphi$ et $\psi$ ne sont pas $\mathcal{O}^{1}$ -équivalents. Il n'appartiennent donc pas à la même classe d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ « être $\mathcal{O}^{k}$ -équivalent ». On peut montrer $^{(30)}$ qu'il n'existe pas de difféomorphisme $\widetilde{\theta}$ croissant tel que $\varphi = \psi \circ \widetilde{\theta}$ . Il existe donc deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ . On en déduit que l'arc géométrique dont le support est la droite $D$ est orientable et que les deux arcs paramétrés $\varphi$ et $\psi$ fournissent les deux orientations de l'arc géométrique. 

2. Les applications suivantes constituent deux paramétrages du cercle centré à l'origine et de rayon 1, voir p. 724, 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\cos (t), \sin (t)), \quad \psi : t \in [ 0, 2 \pi ] \longmapsto (\cos (t), - \sin (t)).
$$

Les deux arcs paramétrés $\varphi$ et $\psi$ sont $C^\infty$ -équivalents puisque $\varphi = \psi \circ \theta$ où on établit aisément que $\theta : t \in [0, 2\pi] \mapsto 2\pi - t \in [0, 2\pi]$ est un $C^\infty$ -difféomorphisme. Puisque l'application $\theta$ est strictement décroissante sur $\mathbb{R}$ , les deux arcs paramétrés $\varphi$ et $\psi$ ne sont pas $O^1$ -équivalents. Il n'appartiennent donc pas à la même classe d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ «être $O^k$ -équivalent ». On peut montrer $^{(30)}$ qu'il n'existe pas de difféomorphisme $\widetilde{\theta}$ croissant tel que $\varphi = \psi \circ \widetilde{\theta}$ . Il existe donc deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ . On en déduit que l'arc géométrique dont le support est le cercle centré à l'origine et de rayon 1 est orientable et les deux arcs paramétrés $\varphi$ et $\psi$ fournissent les deux orientations possibles de l'arc géométrique. L'orientation déterminée par $\varphi$ est habituellement appelée orientation dans le sens sens trigonométrique et l'orientation déterminée par $\psi$ orientation dans le sens sens antitrigonométrique. 

## Remarques

1. La notion d'orientation pour les arcs géométriques induit une notion d'orientation pour les arcs paramétrés : un arc paramétré $\varphi$ est orientable si l'arc géométrique $\gamma_{\varphi}$ correspondant à la classe d'équivalence de $\varphi$ pour la relation « être $\mathcal{C}^{k}$ -équivalent » est orientable (autrement dit si $\gamma_{\varphi}$ possède exactement deux classes d'équivalence pour la relation « être $\mathcal{O}^{k}$ -équivalent »). 

2. Deux arcs paramétrés qui sont $C^{k}$ -équivalents pour $k \in N^{*} \cup \{\infty\}$ étant également $C^{1}$ -équivalents, on peut contenter de la seule relation « être $O^{1}$ -équivalent » pour étudier la possibilité d'orienter un arc (géométrique ou paramétré). 

Les résultats que nous allons établir dans la suite du chapitre vont montrer que les arcs paramétrés qui ne sont pas orientables sont relativement peu courants. 

## PROPOSITION 11.3 Tout arc paramétré simple $^{(31)}$ est orientable.

Démonstration Considérons un arc paramétré simple $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et notons $\gamma_{\varphi}$ l'arc géométrique correspondant à l'ensemble des arcs paramétrés $\mathcal{C}^{1}$ -équivalents à l'arc $\varphi$ . Afin de montrer que l'arc paramétré $\varphi$ est orientable, il faut montrer qu'il existe dans l'ensemble $\gamma_{\varphi}$ exactement deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}:\ll\text{être } \mathcal{O}^{1}\text{-équivalent}$ . 

Considérons l'arc paramétré $\psi : t \in J \mapsto \varphi(-t)$ où $J = \{-t \in \mathbb{R} ; t \in I\}$ . Cet arc paramétré est $\mathcal{C}^1$ -équivalent à l'arc $\varphi$ car on a $\varphi = \psi \circ \theta$ où $\theta : t \in I \mapsto -t \in J$ est clairement un $\mathcal{C}^1$ -difféomorphisme. On a donc $\psi \in \gamma_{\varphi}$ . 

Pour montrer que l'arc paramétré $\varphi$ est orientable, nous allons montrer que dans $\gamma_{\varphi}$ , l'arc paramétré $\psi$ n'appartient pas à la même classe d'équivalence que $\varphi$ pour la relation $\mathcal{R}_{\mathcal{O}}$ . Cela établira que $\gamma_{\varphi}$ possède deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ et par conséquent qu'il est orientable. Raisonnons par l'absurde et supposons que les arcs $\varphi$ et $\psi$ sont $\mathcal{O}^{1}$ -équivalents : il existe un difféomorphisme $\widetilde{\theta}$ de $J$ sur $I$ strictement croissant tel que $\psi = \varphi \circ \widetilde{\theta}$ . Comme on a aussi $\varphi = \psi \circ \theta$ , on en déduit que $\varphi = \varphi \circ \widetilde{\theta} \circ \theta$ , c'est-à-dire que 

$$
\forall t \in I \quad \varphi (t) = \varphi (\widetilde {\theta} (\theta (t))).
$$

Puisque l'application $\varphi$ est injective, cette assertion implique que $^{(32)}$ pour tout $t \in I$ on a $t = \widetilde{\theta}(\theta(t))$ , c'est-à-dire que $\widetilde{\theta} \circ \theta = \text{id}$ . Comme l'application $\theta : t \in I \mapsto -t \in J$ est strictement croissante et que l'application $\widetilde{\theta}$ est strictement décroissante, la composée $\widetilde{\theta} \circ \theta$ est strictement décroissante. Cela est absurde car $\widetilde{\theta} \circ \theta = \text{id}$ et l'application id : $t \in I \mapsto t \in I$ est strictement croissante. 

## 11.3.2 Propriétés des arcs paramétrés

DÉFINITION 11.10 (Point simple, point multiple)
Soit $\varphi \in C^{0}(I, \mathbb{R}^{n})$ un arc paramétré et $C$ la courbe paramétrée qui lui est associé. $\times$ On dit que le point $M_{0}$ de $C$ est un point simple de l'arc paramétré $\varphi$ si il existe un unique réel $t_{0} \in I$ tel que $M_{0} = \varphi(t_{0})$ . $\times$ Si $M_{0}$ n'est pas un point simple de l'arc paramétré $\varphi$ on dit que c'est un point multiple. $\times$ On dit qu'un point multiple $M_{0}$ est un point double de l'arc paramétré $\varphi$ s'il existe exactement deux réels distincts $t_{1}$ et $t_{2}$ dans $I$ tels que $M_{0} = \varphi(t_{1}) = \varphi(t_{2})$ . 

## Remarques

1. Un arc paramétré simple, voir la définition 11.2, est un arc paramétré dont tous les points sont simples. 

2. Si un arc paramétré $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ possède un nombre fini de points multiples alors il existe un ensemble fini de réels deux à deux distincts $\{t_{0},\ldots,t_{N}\}\in I^{N}$ tel que l'application $\varphi:I\setminus\{t_{0},\ldots,t_{N}\}\to\mathbb{R}^{n}$ soit injective, autrement dit définisse un arc paramétré simple. Un arc paramétré possédant un nombre fini de points multiples peut donc être considéré comme la réunion d'un nombre fini d'arcs paramétrés simples. 

3. Deux arcs paramétrés qui sont $C^{k}$ -équivalents ont les mêmes points simples (et les mêmes points multiples). Cela implique en particulier que si on dispose de deux arcs paramétrés qui n'ont pas les mêmes points simples ou les mêmes points multiples, alors quel que soit $k \in N^{*} \cup \{\infty\}$ , ces deux arcs paramétrés ne sont pas $C^{k}$ -équivalents. C'est le cas par exemple des arcs paramétrés $\varphi : t \in [0, 2\pi[\mapsto(\cos(t), \sin(t))$ et $\psi : t \in [0, 2\pi] \mapsto(\cos(t), \sin(t))$ car le point, de coordonnées $(1, 0)$ est un point simple de $\varphi$ mais un point double de $\psi$ (on a $\psi(0) = \psi(2\pi) = (1, 0)$ ). Ces deux arcs paramétrés admettent la même image qui est le cercle centré à l'origine et de rayon 1 mais ne sont pas $C^{1}$ -équivalents. 

4. En complément à la proposition 11.3, signalons que l'on peut montrer $^{(33)}$ qu'un arc paramétré qui possède au moins deux points simples est orientable. 

(33) 

Exercice 11.3 Soient $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{0}(J,\mathbb{R}^{n})$ deux arcs paramétrés $\mathcal{C}^{k}$ -équivalents et $C$ la courbe paramétrée qui leur est associée. 

1 - Montrer que si $M_{0} \in C$ est un point simple de l'arc paramétré $\varphi$ alors $M_{0}$ est aussi un point simple de l'arc paramétré $\psi$ . 

2 - En déduire que si un arc paramétré est simple alors tous les arcs paramétrés qui lui sont $C^{k}$ -équivalents sont simples. 

## Exemples

1. L'origine est un point double de l'arc $\varphi : t \in [0, 4\pi [\mapsto (2\sin(t), \cos(\frac{3}{2}t))$ dont l'image est une courbe de Lissajous dans $\mathbb{R}^2$ . En effet, le système 

$$
\left\{ \begin{array}{l l} \sin (t) = 0 \\ \cos (\frac {3}{2} t) = 0 \end{array} \right.
$$

admet pour solutions dans $[0,4\pi]$ les réels $\pi$ et $3\pi$ . On pourra noter que l'application $t \in \mathbb{R} \mapsto (2\sin(t), \cos(\frac{3}{2}t))$ est périodique, de période $4\pi$ , et on pourrait établir en résolvant le système 

$$
\left\{ \begin{array}{l} \sin (t) = \sin (s) \\ \cos (\frac {3}{2} t) = \cos (\frac {3}{2} s) \end{array} \right.
$$

pour $(s,t)\in [0,4\pi ]^2$ que l'arc paramétré $\varphi$ possède sept points doubles. 

2. L'arc paramétré $\varphi: t \in \mathbb{R} \mapsto (\sin(t), \sin(\sqrt{2}t))$ représente lui aussi une courbe de Lissajous dans $\mathbb{R}^2$ . L'arc paramétré $\varphi$ n'est pas périodique (cela est lié au fait que $\sqrt{2}$ n'est pas un nombre rationnel). Montrons que l'origine est un point simple de cet arc paramétré en résolvant le système 

$$
\left\{ \begin{array}{l} \sin (t) = 0 \\ \sin (\sqrt {2} t) = 0 \end{array} \right.
$$

La première équation implique que $t = k\pi$ avec $k \in \mathbb{Z}$ et la seconde que $t = k' \pi / \sqrt{2}$ avec $k' \in \mathbb{Z}$ . On doit donc avoir $k = k' / \sqrt{2}$ pour que $t$ soit solution des deux équations simultanément. Comme $\sqrt{2}$ est un nombre irrationnel, $k' / \sqrt{2}$ est lui aussi un nombre irrationnel si $k' \neq 0$ et ne peut donc être égal à $k$ qui est un entier relatif. La seule solution du système est $t = 0$ et correspond à $k = k' = 0$ . 

Par contre, cette courbe paramétrée admet des points multiples. On peut par exemple vérifier que $\varphi(\pi/(2\sqrt{2})-\pi)=\varphi(\pi/(2\sqrt{2})+\pi)$ . 

3. Les courbes de Lissajous dans $\mathbb{R}^{3}$ sont les trajectoires d'un point dans l'espace dont les composantes ont un mouvement sinusoidal. Un paramétrage d'une courbe de Lissajous est 

$$
\varphi : t \in \mathbb {R} \longmapsto \left( \begin{array}{c} a \sin (t) \\ b \sin (\eta t + \phi) \\ c \sin (\mu t + \psi) \end{array} \right),\tag{2}
$$

où a, b, c, η, μ, φ et ψ sont des réels. Lorsque la courbe ne s'« auto-intersecte » pas (c'est-à-dire lorsqu'elle n'a pas de point multiple sur un intervalle de période), on dit qu'elle forme un « nœud » dans l'espace, appelé nœud de Lissajous. Les arcs paramétrés suivants sont des nœuds de Lissajous $^{(34)}$ : 

$$
t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \cos (3 t) \\ \sin (2 t) \\ 2 \sin (7 t) \end{array} \right), t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \cos (3 t) \\ \sin (4 t) \\ 2 \sin (1 7 t) \end{array} \right) \text {et} t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \cos (3 t) \\ \sin (5 t) \\ 2 \sin (2 2 t) \end{array} \right).
$$

```txt
> with(plots):
> spacecurve([cos(3*t),sin(2*t),2*sin(7*t)], t=0..2*Pi); 
```

Ils sont périodiques de période $2\pi$ . On pourra vérifier qu'en restriction à l'intervalle $[0, 2\pi[$ , ces arcs paramétrés sont injectifs et par conséquent qu'ils ne s'auto-intersectent pas. 

La commande spacecurve du logiciel MAPLE permet de tracer des courbes paramétrées de $\mathbb{R}^3$ . Ainsi la première des trois courbes définies ci-dessus se visualise en effectuant les commandes suivantes : 

Les trois nœuds de Lissajous sont représentés sur la figure 4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/15d34a1e7cc31cd47fde096303192323844b92a2c4493a485f5f1e3b3fb62a2b.jpg)



Fig. 4 Trois nœuds de Lissajous.


## Régularité des arcs paramétrés

DÉFINITION 11.11 (Point régulier, point singulier)
Soit $\varphi \in \mathcal{C}^1(I, \mathbb{R}^n)$ un arc paramétré et $C$ la courbe paramétrée qui lui est associée. $\times$ On dit qu'un point $M_0$ de $C$ tel que $M_0 = \varphi(t_0)$ avec $t_0 \in I$ est un point régulier de $C$ pour le paramétrage $\varphi$ si $\varphi'(t_0) \neq 0$ . $\times$ Un point qui n'est pas régulier est appelé point singulier $^{(35)}$ . $\times$ Dans le cas où $\varphi \in \mathcal{C}^2(I, \mathbb{R}^n)$ , on dit que le point $M_0$ de $C$ est birégulier pour le paramétrage $\varphi$ si les deux vecteurs $\varphi'(t_0)$ et $\varphi''(t_0)$ sont linéairement indépendants. 

Les notions de point régulier, de point birégulier et de point singulier pour une courbe paramétrée ne dépendent pas du paramétrage considéré. On dit que ces notions sont « intrinsèques à la courbe ». Plus précisément, on a la proposition suivante. 

PROPOSITION 11.4 Soient $\varphi$ et $\psi$ deux arcs paramétrés de classe $C^1$ (resp. de classe $C^2$ ) qui sont $C^1$ -équivalents (resp. $C^2$ -équivalents) et $C$ la courbe paramétrée qui leur est associée. 

Un point $M_{0} \in C$ est régulier (resp. birégulier) pour le paramétrage $\varphi$ si et seulement si il est régulier (resp. birégulier) pour le paramétrage $\psi$ . 

Démonstration $\triangleright$ Considérons deux arcs paramétrés $\varphi \in \mathcal{C}^{1}(I, \mathbb{R}^{n})$ et $\psi \in \mathcal{C}^{1}(J, \mathbb{R}^{n})$ qui sont $\mathcal{C}^{1}$ -équivalents. D'après la définition 11.7, il existe un $\mathcal{C}^{1}$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta$ . Tout point $M_{0}$ de la courbe paramétrée $C$ associée à $\varphi$ et à $\psi$ s'écrit $M_{0} = \varphi(t_{0})$ avec $t_{0} \in I$ et $M_{0} = \psi(s_{0})$ avec $s_{0} = \theta(t_{0}) \in J$ . 

En dérivant la relation $\varphi = \psi \circ \theta$ , on obtient en $t_0 \in I$ 

$$
\varphi^ {\prime} (t _ {0}) = \psi^ {\prime} (\theta (t _ {0})) \theta^ {\prime} (t _ {0}).\tag{3}
$$

On a $\psi'(\theta(t_0)) = \psi'(s_0)$ et puisque $\theta$ est un difféomorphisme, sa dérivée ne s'annule pas; la relation (3) fournit donc l'équivalence 

$$
\varphi^ {\prime} (t _ {0}) = \mathbf {0} \quad \Longleftrightarrow \quad \psi^ {\prime} (s _ {0}) = \mathbf {0}.
$$

On en déduit que le point $M_{0}$ est régulier pour le paramétrage $\varphi$ si et seulement si il est régulier pour le paramétrage $\psi$ . 

$\geq$ Considérons à présent deux arcs paramétrés $\varphi \in \mathcal{C}^2(I, \mathbb{R}^n)$ et $\psi \in \mathcal{C}^2(J, \mathbb{R}^n)$ , qui sont $\mathcal{C}^2$ -équivalents. Il existe donc un $\mathcal{C}^2$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta$ et tout point $M_0$ de la courbe paramétrée $C$ associée à $\varphi$ et à $\psi$ s'écrit $M_0 = \varphi(t_0)$ avec $t_0 \in I$ et $M_0 = \psi(s_0)$ avec $s_0 = \theta(t_0) \in J$ . Montrons que si le point $M_0$ est birégulier pour l'arc paramétré $\psi$ alors il est également birégulier pour l'arc paramétré $\varphi$ . Pour se faire, utilisons un raisonnement par contraposée $^{(36)}$ et montrons que si le point $M_0$ n'est pas birégulier pour $\varphi$ alors il n'est pas non plus birégulier pour $\psi$ . 

Supposer que le point $M_{0}$ n'est pas birégulier pour $\varphi$ revient à supposer que les vecteurs $\varphi'(t_{0})$ et $\varphi''(t_{0})$ sont liés, c'est-à-dire qu'il existe deux réels $\alpha$ et $\beta$ non tous les deux nuls tels que 

$$
\alpha \varphi^ {\prime} (t _ {0}) + \beta \varphi^ {\prime \prime} (t _ {0}) = \mathbf {0}.\tag{4}
$$

D'une part, d'après la relation (3) on a $\varphi'(t_0) = \psi'(s_0)\theta'(t_0)$ et d'autre part en dérivant deux fois la relation $\varphi = \psi \circ \theta$ , on obtient en $t_0 \in I$ 

$$
\varphi^ {\prime \prime} (t _ {0}) = \psi^ {\prime \prime} (\theta (t _ {0})) (\theta^ {\prime} (t _ {0})) ^ {2} + \psi^ {\prime} (\theta (t _ {0})) \theta^ {\prime \prime} (t _ {0})
$$

autrement dit : $\varphi''(t_0) = \psi''(s_0)(\theta'(t_0))^2 + \psi'(s_0)\theta''(t_0)$ . En substituant ces expressions de $\varphi'(t_0)$ et de $\varphi''(t_0)$ en fonction de $\psi'(s_0)$ et $\psi''(s_0)$ dans la relation (4), on obtient : 

$$
\left(\alpha \theta^ {\prime} (t _ {0}) + \beta \theta^ {\prime \prime} (t _ {0})\right) \psi^ {\prime} (s _ {0}) + \beta \left(\theta^ {\prime} (t _ {0})\right) ^ {2} \psi^ {\prime \prime} (s _ {0}) = \mathbf {0}.\tag{5}
$$

Notons $\lambda = \alpha \theta'(t_0) + \beta \theta''(t_0)$ et $\mu = \beta (\theta'(t_0))^2$ . Puisque $\theta$ est un difféomorphisme, sa dérivée ne s'annule pas et par conséquent l'un au moins des deux réels $\alpha$ ou $\beta$ est non nul. La relation (5) permet donc d'affirmer que les deux vecteurs $\psi'(s_0)$ et $\psi''(s_0)$ sont liés, autrement dit que le point $M_0$ n'est pas birégulier pour $\psi$ . 

On a ainsi montré qu'un point birégulier pour un arc paramétré est également un point birégulier pour tous les arcs paramétrés qui lui sont $C^{\infty}$ -équivalents, ce qui établit l'équivalence énoncée dans la proposition. 

## Remarques

1. Puisque d'après la proposition 11.4 la notion de point régulier (resp. de point birégulier) est invariante par changement de paramétrage $C^1$ -équivalent (resp. $C^2$ -équivalent), on dit qu'une courbe paramétrée est régulière (resp. birégulière) si et seulement si il existe un paramétrage $\varphi$ de $C$ tel que tous les points de $C$ sont réguliers (resp. biréguliers) pour $\varphi$ . 

2. Il résulte de la définition 11.11 qu'un point $M_0 = \varphi(t_0)$ d'une courbe paramétrée $C$ de classe $\mathcal{C}^2$ n'est pas birégulier pour un paramétrage $\varphi$ de $C$ si les deux vecteurs $\varphi'(t_0)$ et $\varphi''(t_0)$ sont liés. Dans le cas d'une courbe paramétrée dans le plan $\mathbb{R}^2$ , les deux vecteurs $\varphi'(t_0)$ et $\varphi''(t_0)$ de $\mathbb{R}^2$ sont liés si et seulement si $^{(37)}$ le déterminant $\det(\varphi'(t_0), \varphi''(t_0))$ est nul. On peut donc déterminer les points biréguliers pour un paramétrage $\varphi$ d'une courbe paramétrée de classe $\mathcal{C}^2$ en déterminant les valeurs du paramètre $t$ pour lequel $\det(\varphi'(t), \varphi''(t)) \neq 0$ . 

Les deux arcs paramétrés $\psi : t \in [-1, 1] \mapsto (\cos(2\pi t^2), \sin(2\pi t^2))$ et $\varphi : t \in [0, 2\pi] \mapsto (\cos(t), \sin(t))$ sont des paramétrages du cercle de centre $(0, 0)$ et de rayon 1. Le point $(1, 0)$ est régulier pour $\varphi$ mais singulier pour $\psi$ . Une telle singularité est qualifiée de cinématique car elle est liée à la façon dont la courbe est paramétrée et non à l'allure de la courbe elle-même. On a établi au cours de l'exercice 11.1 que ces deux arcs paramétrés n'étaient pas $C^1$ -équivalents. 

Par ailleurs, un point d'une courbe paramétrée C peut être à la fois régulier et singulier pour un même paramétrage $\varphi$ . En effet, si l'arc paramétré $\varphi$ n'est pas injectif alors il possède des points multiples et un point multiple $M_{0} = \varphi(t_{1}) = \varphi(t_{2})$ avec $t_{1} \neq t_{2}$ peut être régulier pour la valeur $t_{1}$ et singulier pour la valeur $t_{2}$ ; une telle situation se produit dans l'exemple 2 ci-après. 

## Exemples

1. Déterminons les points singuliers de la quartique piriforme qui est la courbe paramétrée du plan $R^{2}$ dont un paramétrage est 

$$
\varphi : t \in [ 0, \pi ] \longmapsto (\cos^ {2} (t), \cos^ {3} (t) \sin (t)) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [0, \pi]$ , on a 

$$
\begin{array}{c} \big (\cos^ {3} (t) \sin (t) \big) ^ {\prime} = - 3 \sin^ {2} (t) \cos^ {2} (t) + \cos^ {4} (t) = \cos^ {2} (t) \big (- 3 \sin^ {2} (t) + \cos^ {2} (t) \big) \\ = \cos^ {2} (t) \big (- 3 + 4 \cos^ {2} (t) \big). \end{array}
$$

La dérivée de $\varphi$ est donc l'application 

$$
\varphi^ {\prime}: t \in [ 0, \pi ] \longmapsto \big (- \sin (2 t), \cos^ {2} (t) (3 + 4 \cos^ {2} (t)) \big);
$$

elle ne s'annule que pour $t = \pi / 2$ . La quartique piriforme possède donc un unique point singulier qui est le point $M_0 = \varphi(\pi / 2) = (0, 0)$ . Tous les autres points de cette courbe sont réguliers. 

Déterminons à présent les points biréguliers de la quartique piriforme. Pour tout $t \in [0, \pi]$ , on a 

$$
\left(\cos^ {3} (t) \sin (t)\right) ^ {\prime \prime} = 6 \cos (t) \sin (t) - 1 6 \cos^ {3} (t) \sin (t) = \sin (2 t) \left(3 - 8 \cos^ {2} (t)\right)
$$

et la dérivée seconde de $\varphi$ est 

$$
\varphi^ {\prime \prime}: t \in [ 0, \pi ] \longmapsto \left(- 2 \cos (2 t), \sin (2 t) \left(3 - 8 \cos^ {2} (t)\right)\right).
$$

On en déduit que le déterminant $\det(\varphi'(t), \varphi''(t))$ vaut 

$$
\varphi_ {1} ^ {\prime} (t) \varphi_ {2} ^ {\prime \prime} (t) - \varphi_ {2} ^ {\prime} (t) \varphi_ {1} ^ {\prime \prime} (t) = - 2 \cos^ {2} (t) \left(8 \cos^ {4} (t) - 1 2 \cos^ {2} (t) + 3\right).
$$

Ce déterminant est nul si $t = \pi / 2$ ou si $\cos^2(t)$ est racine du polynôme $8X^2 - 12X + 3$ . Ce polynôme admet deux racines réelles qui sont $\lambda_1 = \frac{3 - \sqrt{3}}{4}$ et $\lambda_2 = \frac{3 + \sqrt{3}}{4}$ . Seule $\lambda_1$ appartient à [0, 1] (on a $\lambda_2 > 1$ ). Les valeurs de $t \in [0, \pi]$ pour lesquelles $\cos^2(t) = \lambda_1$ (i.e. $\cos(t) = \sqrt{\lambda_1}$ ou $\cos(t) = -\sqrt{\lambda_1}$ ) sont 

$$
t = \arccos \left(\sqrt {\lambda_ {1}}\right) \quad \text { et } \quad t = \arccos \left(- \sqrt {\lambda_ {1}}\right) = \pi - \arccos \left(\sqrt {\lambda_ {1}}\right).
$$

Tous les points de la quartique piriforme sont donc biréguliers excepté les trois points $M_{0} = \varphi(t)$ où 

$$
t \in \left\{\frac {\pi}{2}, \pi - \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right), \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right) \right\}.
$$

On peut utiliser MAPLE pour représenter la quartique piriforme et les trois points qui ne sont pas biréguliers. 

```txt
> phi:=t->[cos(t)~2,cos(t)~3*sin(t)]:
> lambda1:=(3-sqrt(3))/4:
> J:={Pi/2,arccos(sqrt(lambda1)),Pi-arccos(sqrt(lambda1))}:
> des1:=plot([op(phi(t)),t=0..Pi],scaling=constrained):
> des2:=plot([seq([op(phi(s))],s=J)],style=point,symbol=circle):
> display(des1,des2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/b5003f34c30d7a41971332bc20635d552dec020c1f659b7d7d86f286d3bf2efa.jpg)


2. Considérons la courbe paramétrée du plan dont un paramétrage est 

$$
\varphi : t \in \mathbb {R} \longmapsto \left(t ^ {3} (t - 2), \quad t ^ {2} (t - 2) (t - 1)\right).
$$

L'origine est un point double de la courbe car $(0,0) = \varphi(0) = \varphi(2)$ . On a pour tout $t \in \mathbb{R}$ , 

$$
\varphi^ {\prime} (t) = \left(2 t ^ {2} (2 t - 1), \quad t (4 t ^ {2} - 9 t + 4)\right).
$$

Puisque $\varphi'(0) = 0$ , l'origine est un point singulier de la courbe paramétrée pour le paramétrage $\varphi$ et puisque $\varphi'(2) = (24,4) \neq 0$ l'origine est également un point régulier pour le paramétrage $\varphi$ . 

## PROPOSITION 11.5 Tout arc paramétré régulier est orientable.

Démonstration Le raisonnement est très semblable à celui ayant permis de démontrer la proposition 11.3. Considérons un arc régulier $\varphi \in \mathcal{C}^{1}(I, \mathbb{R}^{n})$ et notons $\gamma_{\varphi}$ l'ensemble des arcs paramétrés $\mathcal{C}^{1}$ -équivalents à l'arc $\varphi$ . Remarquons que l'application $\psi : s \in J \mapsto \varphi(-s)$ où $J = \{-t \in \mathbb{R} ; t \in I\}$ est un arc paramétré $\mathcal{C}^{1}$ -équivalent à l'arc $\varphi$ puisque $\varphi = \psi \circ \theta$ avec $\theta : t \in I \mapsto -t \in J$ et l'application $\theta$ est très clairement un $\mathcal{C}^{1}$ -difféomorphisme. 

D'après la définition 11.9, montrer que l'arc paramétré $\varphi$ est orientable revient à montrer que dans l'ensemble $\gamma_{\varphi}$ il existe exactement $^{(38)}$ deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}: \ll$ être $\mathcal{O}^{1}$ -équivalent $\gg$ . Pour cela, nous allons montrer que les deux arcs·paramétrés $\varphi$ et $\psi$ , qui appartiennent tous deux à $\gamma_{\varphi}$ , ne sont pas $\mathcal{O}^{1}$ -équivalents; on pourra conclure qu'ils appartiennent à deux classes d'équivalence distinctes pour la relation $\mathcal{R}_{\mathcal{O}}$ dans $\gamma_{\varphi}$ , ce qui établira l'existence de deux classes d'équivalence. 

Raisonnons par l'absurde et supposons que les arcs paramétrés $\varphi$ et $\psi$ sont $\mathcal{O}^1$ -équivalents; d'après la définition 11.8, il existe un difféomorphisme $\theta$ de $J$ sur $I$ , strictement croissant, tel que $\psi = \varphi \circ \widetilde{\theta}$ . Comme par ailleurs on a $\varphi = \psi \circ \theta$ , on en déduit que $\varphi = \varphi \circ \widetilde{\theta} \circ \theta$ , c'est-à-dire que 

$$
\forall t \in I \quad \varphi (t) = \varphi (\widetilde {\theta} (\theta (t))).\tag{6}
$$

Notons $f = \widetilde{\theta} \circ \theta$ ; comme $\theta$ est un $\mathcal{C}^1$ -difféomorphisme de $I$ sur $J$ et que $\widetilde{\theta}$ est un $\mathcal{C}^1$ -difféomorphisme de $J$ sur $I$ , l'application $f$ est une application de classe $\mathcal{C}^1$ de $I$ dans $I$ . D'une part, comme $f$ est une application continue de l'intervalle $I$ dans lui-même, elle admet $^{(39)}$ un point fixe $c \in I$ . D'autre part, l'application $f$ est dérivable sur $I$ et la relation (6), qui se réécrit $\varphi(t) = \varphi(f(t))$ pour tout $t \in I$ , fournit, en dérivant les deux membres de l'égalité, la relation 

$$
\forall t \in I \quad \varphi^ {\prime} (t) = \varphi^ {\prime} (f (t)) f ^ {\prime} (t).
$$

En $t = c$ , on obtient $\varphi'(c) = \varphi'(c)f'(c)$ . Puisque l'arc paramétré $\varphi$ est régulier, on a $\varphi'(c) \neq 0$ et par conséquent $f'(c) = 1$ . Cela engendre une contradiction. En effet, comme $\theta : t \in I \mapsto -t \in J$ est une application strictement décroissante et que l'application $\widetilde{\theta}$ est strictement croissante, l'application $f$ est strictement décroissante sur $I$ , donc à dérivée négative ou nulle en $c$ . 

On en conclut que les arcs paramétrés $\varphi$ et $\psi$ ne sont pas $\mathcal{O}^{1}$ -équivalents et par conséquent que $\gamma_{\phi}$ est orientable. 

Remarque Les propositions 11.3 et 11.5 indiquent que tous les arcs paramétrés simples ou réguliers sont orientables. Autrement dit, la plupart des arcs paramétrés « usuels » sont orientables. Néanmoins, l'arc paramétré par 

$$
t \in [ - 1, 1 ] \longmapsto (\cos (2 \pi t ^ {2}), \sin (2 \pi t ^ {2}))
$$

n'est pas un arc simple (puisque $\varphi(-1) = \varphi(1)$ ), ni un arc régulier (puisque $\varphi'(0) = 0$ ). La courbe paramétrée associée à cet arc paramétré est un cercle parcouru une fois dans le sens trigonométrique puis une fois dans le sens inverse. 

## 11.3.3 Étude des arcs paramétrés dans le plan

Intéressons-nous à présent plus spécifiquement à l'étude des arcs paramétrés dans le plan. Les paragraphes précédents fournissent un certain nombre de notions permettant d'étudier les arcs paramétrés que nous allons compléter en introduisant des notions qui sont, elles, spécifiques au cas des arcs paramétrés dans le plan. 

En cinématique, les courbes paramétrées dans le plan représentent la trajectoire d'un mobile; le paramètre t désigne alors le temps et le vecteur $\varphi(t)$ la position du mobile dans un repère donné. 

## Symétries d'une courbe paramétrée dans le plan

L'étude d'une courbe paramétrée dans le plan peut être notablement simplifiée si celle-ci possède des symétries, c'est-à-dire s'il existe des isométries du plan qui laissent la courbe globalement invariante. 

Soit $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{2})$ un arc paramétré et $C$ la courbe paramétrée du plan qui lui est associée. On cherche à déterminer un intervalle $J$ inclus dans $I$ (de longueur la plus petite possible) tel que l'on puisse déduire les propriétés de la courbe paramétrée $C=\varphi(I)$ et sa construction de celle de $C^{\prime}=\varphi(J)$ . 

Supposons qu'il existe une application $\theta$ de $\mathbb{R}$ dans $\mathbb{R}$ , une application $s$ de $\mathbb{R}^2$ dans $\mathbb{R}^2$ et un intervalle $J$ inclus dans $I$ tel que 

$$
- I = J \cup \theta (J),
$$

$$
- \forall t \in I \quad \varphi (\theta (t)) = s (\varphi (t));
$$

on a dans ce cas 

$$
\varphi (I) = \varphi (J) \cup s (\varphi (J)),
$$

autrement dit, la courbe paramétrée $C = \varphi(I)$ est la réunion de la courbe paramétrée $C' = \varphi(J)$ et d'une courbe paramétrée $C''$ qui se déduit de $C'$ à l'aide de l'application $s$ . 

On rencontre souvent pour la fonction $\theta$ l'une des formes suivantes : 

- $I = [-a, a]$ (où $a \in \mathbb{R}_{+}^{*}$ ) et $\theta : t \in I \mapsto -t \in I$ et dans ce cas on peut prendre $J = [0, a]$ ; 

- $I = [a, b]$ (où $(a, b) \in \mathbb{R}^2, a < b$ ) et $\theta : t \in I \mapsto a + b - t \in I$ et dans ce cas on peut prendre $J = [a, \frac{1}{2}(a + b)]$ ; 

- $I = \mathbb{R}_+^*$ et $\theta : t \in I \mapsto 1/t \in I$ et dans ce cas on peut prendre $J = ]0, 1]$ . 

La fonction s est quant à elle fréquemment de l'une des formes suivantes : 

- $s:(x,y)\in \mathbb{R}^2\mapsto (x,y)\in \mathbb{R}^2$ et dans ce cas $C'' = C'$ ; 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(-x,y)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C^{\prime\prime}$ est l'image de la courbe $C^{\prime}$ par la symétrie orthogonale par rapport à l'axe des ordonnées; 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(x,-y)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C''$ est l'image de la courbe $C'$ par la symétrie orthogonale par rapport à l'axe des abscisses; 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(-x,-y)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C''$ est l'image de la courbe $C'$ par la symétrie centrale de centre l'origine 0 du repère; 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(y,x)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C^{\prime\prime}$ est l'image de la courbe $C'$ par la symétrie orthogonale par rapport la droite $y=x$ (première bissectrice); 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(-y,-x)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C^{\prime\prime}$ est l'image de la courbe $C^{\prime}$ par la symétrie orthogonale par rapport la droite $y=-x$ (deuxième bissectrice); 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(-y,x)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C''$ est l'image de la courbe $C'$ par la rotation de centre l'origine $O$ du repère et d'angle $^{(40)}\frac{\pi}{2}$ ; 

- $s:(x,y)\in\mathbb{R}^{2}\mapsto(y,-x)\in\mathbb{R}^{2}$ et dans ce cas la courbe $C''$ est l'image de la courbe $C'$ par la rotation de centre l'origine $O$ du repère et d'angle $^{(40)}-\frac{\pi}{2}$ ; 

- $s:(x,y)\in \mathbb{R}^2\mapsto (x + u_1,y + u_2)\in \mathbb{R}^2$ avec $(u_{1},u_{2})\in \mathbb{R}^{2}$ et dans ce cas la courbe $C''$ est l'image de la courbe $C'$ par la translation de vecteur $\mathbf{u} = (u_1,u_2)$ . 

Il arrive assez souvent que la courbe paramétrée étudiée possède plusieurs symétries et que l'on soit amené à utiliser plusieurs fois consécutivement cette stratégie de réduction de l'intervalle d'étude. 

## Exemples

1. Considérons l'arc paramétré $\varphi : t \in \mathbb{R} \mapsto (\cos(t), \sin(\frac{1}{3}t))$ . On peut commencer par remarquer que la première fonction coordonnée $\varphi_1$ est une application $2\pi$ -périodique et que la seconde fonction coordonnée $\varphi_2$ est une application $6\pi$ -périodique de sorte que 

$$
\forall t \in \mathbb {R} \quad \varphi (t + 6 \pi) = \varphi (t).
$$

On s'intéresse donc à l'arc paramétré $\varphi$ en restriction à un intervalle de période $I$ de longueur $6\pi$ . Notons $x(t) = \cos(t)$ , $y(t) = \sin(\frac{1}{3}t)$ et $C$ la courbe paramétrée qui est l'image de $I$ par $\varphi$ . En prenant $I = [-3\pi, 3\pi]$ , on a 

$$
\forall t \in I \quad (- t \in I \quad \text { et } \quad x (- t) = x (t) \quad \text { et } \quad y (- t) = - y (t))
$$

ce qui signifie que la courbe paramétrée C admet l'axe des abscisses comme axe de symétrie. On a ici $\theta: t \in I \mapsto -t \in I$ et $s: (x, y) \in \mathbb{R}^{2} \mapsto (x, -y) \in \mathbb{R}^{2}$ et en restreignant l'étude de l'arc paramétré $\varphi$ à l'intervalle $J_{1} = [0, 3\pi]$ , on pourra construire C à partir de $C_{1} = \varphi(J_{1})$ en effectuant une symétrie orthogonale par rapport à l'axe des abscisses. 

Considérons à présent l'application $\theta : t \in [0, 3\pi] \mapsto 3\pi - t \in [0, 3\pi]$ ; on a pour tout $t \in [0, 3\pi]$ , 

$$
\varphi (\theta (t)) = \binom{x (3 \pi - t)}{y (3 \pi - t)} = \binom{\cos (\pi - t)}{\sin (\pi - \frac {t}{3})} = \binom{- \cos (t)}{\sin (\frac {t}{3})} = s (\varphi (t))
$$

où $s:(x,y)\in\mathbb{R}^{2}\mapsto(-x,y)\in\mathbb{R}^{2}$ . De plus, en posant $J_{2}=[0,\frac{3}{2}\pi]$ , on a $J_{1}=[0,\frac{3}{2}\pi]\cup[\frac{3}{2}\pi,3\pi]=J_{2}\cup\theta(J_{2})$ , donc la courbe $C_{1}=\varphi(J_{1})$ peut être construite à partir de la courbe $C_{2}=\varphi(J_{2})$ par la symétrie orthogonale par rapport à l'axe des ordonnées. 

En résumé, on peut se contenter d'étudier l'arc paramétré $\varphi$ sur $[0, \frac{3}{2}\pi]$ ; la courbe paramétrée correspondant à $C = \varphi(I) = \varphi(\mathbb{R})$ s'obtient à partir de la courbe $C_2 = \varphi([0, \frac{3}{2}\pi])$ en effectuant successivement une symétrie orthogonale par rapport à l'axe des ordonnées puis une symétrie orthogonale par rapport à l'axe des abscisses comme cela est illustré sur la figure 5. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/842679c5d55ccc471d492de7774265c7574dba766c51357dd8eabecfb0247865.jpg)



Fig. 5 Construction de la courbe paramétrée $\varphi(\mathbb{R})$ à partir de $\varphi([0, \frac{3}{2}\pi])$ .


2. Intéressons-nous à l'arc paramétré $\varphi : t \in [-\pi, 3\pi] \mapsto (\frac{1}{4}t + \sin(t), \sin(t))$ . Notons $x(t) = \frac{1}{4}t + \sin(t)$ , $y(t) = \sin(t)$ et $C$ la courbe paramétrée qui est l'image de $I = [-\pi, 3\pi]$ par $\varphi$ . 

Considérons l'application $\theta : t \in [-\pi, \pi] \mapsto t + 2\pi \in [\pi, 3\pi]$ ; en posant $J_1 = [-\pi, \pi]$ , on a $I = [-\pi, \pi] \cup [\pi, 3\pi] = J_1 \cup \theta(J_1)$ et pour tout $t \in [-\pi, \pi]$ , 

$$
\varphi (\theta (t)) = \binom{x (t + 2 \pi)}{y (t + 2 \pi)} = \binom{\frac {\pi}{2} + \frac {1}{4} t + \sin (t)}{\sin (t)} = \binom{\frac {\pi}{2} + x (t)}{y (t)} = s (\varphi (t))
$$

où $s:(x,y)\in\mathbb{R}^{2}\mapsto(\frac{1}{2}\pi+x,y)\in\mathbb{R}^{2}$ . On en déduit que la courbe paramétrée $C=\varphi(I)$ peut être déduite de la courbe $C_{1}=\varphi(J_{1})$ par la translation de vecteur $\mathbf{u}=(\frac{1}{2}\pi,0)$ . 

Considérons à présent l'application $\theta : t \in [-\pi, \pi] \mapsto -t \in [-\pi, \pi]$ ; en posant $J_2 = [0, \pi]$ , on a $J_1 = [-\pi, 0] \cup [0, \pi] = J_2 \cup \theta(J_2)$ et pour tout $t \in [0, \pi]$ , 

$$
\varphi (\theta (t)) = \binom{x (- t)}{y (- t)} = \binom{- \frac {1}{4} t - \sin (t)}{- \sin (t)} = \binom{- x (t)}{- y (t)} = s (\varphi (t))
$$

où $s:(x,y)\in\mathbb{R}^{2}\mapsto(-x,-y)\in\mathbb{R}^{2}$ . On en déduit que la courbe paramétrée $C_{1}=\varphi(J_{1})$ peut être déduite de la courbe $C_{2}=\varphi(J_{2})$ par la symétrie axiale dont le centre est l'origine du repère. 

En résumé, on peut se contenter d'étudier l'arc paramétré $\varphi$ sur $[0, \pi]$ ; la courbe paramétrée correspondant à $\varphi([- \pi, 3\pi])$ s'obtient à partir de la courbe $\varphi([0, \pi])$ en effectuant successivement une symétrie axiale dont le centre est l'origine du repère puis translation de vecteur $\mathbf{u} = (\frac{1}{2}\pi, 0)$ comme cela est illustré sur la figure 6. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/1287f77011d59f659ebf9d80e928949f2084163aa57bdb92847c63497df05adc.jpg)



Fig. 6 Construction de la courbe paramétrée $\varphi([- \pi, 3\pi])$ à partir de $\varphi([0, \pi])$ .


Tangente à une courbe paramétrée dans le plan 

Soit $\varphi\in\mathcal{C}^{\infty}(I,\mathbb{R}^{2})$ un arc paramétré $^{(41)}$ et $t_{0}\in I$ une valeur du paramètre tel que l'une au moins des dérivées successives de $\varphi$ en $t_{0}$ ne soit pas nulle. On note alors $p$ l'entier défini par $^{(42)}$ $p=\min\left\{j\in\mathbb{N}^{*};\varphi^{(j)}(t_{0})\neq\mathbf{0}\right\}$ . 

DÉFINITION 11.12 (Tangente à une courbe paramétrée)
Soient $\varphi \in C^{\infty}(I, \mathbb{R}^{2})$ un arc paramétré, $C$ la courbe paramétrée qui lui est associée et $M_{0} = \varphi(t_{0})$ , où $t_{0} \in I$ , un point de $C$ .
On appelle tangente à la courbe paramétrée $C$ au point $M_{0}$ , la droite passant par $M_{0}$ et dirigée par le vecteur $\varphi^{(p)}(t_{0})$ où $p = \min \{j \in \mathbb{N}^{*} ; \varphi^{(j)}(t_{0}) \neq 0\}$ . 

La droite tangente à la courbe paramétrée C au point $M_{0} = \varphi(t_{0})$ peut être vue $^{(43)}$ comme la droite qui correspond à la limite des droites passant par les points $M_{0}$ et $M = \varphi(t)$ lorsque t tend vers $t_{0}$ , voir la figure 7. Un vecteur directeur unitaire à cette droite tangente est alors la limite lorsque t tend vers $t_{0}$ du vecteur directeur unitaire $^{(44)}$ $\mathbf{u}(t) = \overrightarrow{M_{0}M}/\|\overrightarrow{M_{0}M}\|$ de la droite $(M_{0}M)$ . 

Établissons cette affirmation. La formule de Taylor pour l'application $\varphi$ à l'ordre $p$ au voisinage de $t_0 \in I$ s'écrit $^{(45)}$ : 

$$
\varphi (t) = \sum_ {k = 0} ^ {p} \frac {(t - t _ {0}) ^ {k}}{k !} \varphi^ {(k)} (t _ {0}) + (t - t _ {0}) ^ {p} \varepsilon (t)
$$

Courbes et surfaces 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/85e04d601cb82a259ec9d3d9cc1558b58743b4693b734aad6a54097e92b82e33.jpg)



Fig. 7 Interprétation graphique de la notion de droite tangente.


où $\varepsilon$ est une fonction de $\mathbb{R}$ dans $\mathbb{R}^2$ de limite nulle en $t_0$ . Puisque toutes les dérivées d'ordre inférieur à $p$ sont nulles en $t_0$ , on a 

$$
\varphi (t) = \varphi (t _ {0}) + \frac {(t - t _ {0}) ^ {p}}{p !} \varphi^ {(p)} (t _ {0}) + (t - t _ {0}) ^ {p} \varepsilon (t).
$$

On en déduit que 

$$
\mathbf {u} (t) = \frac {\overrightarrow {M _ {0} M}}{\left\| \overrightarrow {M _ {0} M} \right\|} = \frac {\varphi (t) - \varphi (t _ {0})}{\left\| \varphi (t) - \varphi (t _ {0}) \right\|} = \frac {(t - t _ {0}) ^ {p}}{| (t . - t _ {0}) ^ {p} |} \frac {\varphi^ {(p)} (t _ {0}) + p ! \varepsilon (t)}{\left\| \varphi^ {(p)} (t _ {0}) + p ! \varepsilon (t) \right\|}.
$$

Si $p$ est pair, on a $\lim_{t\to t_0}\mathbf{u}(t) = \frac{\varphi^{(p)}(t_0)}{\|\varphi^{(p)}(t_0)\|}$ et si $p$ est impair, on a 

$$
\lim_{\substack{t\to t_{0}\\ t > t_{0}}}\mathbf{u}(t) = \frac{\varphi^{(p)}(t_{0})}{\|\varphi^{(p)}(t_{0}))\|}\quad \text{et}\quad \lim_{\substack{t\to t_{0}\\ t <   t_{0}}}\mathbf{u}(t) = -\frac{\varphi^{(p)}(t_{0})}{\|\varphi^{(p)}(t_{0}))\|}.
$$

Dans tous les cas, on peut en conclure que $\varphi^{(p)}(t_0)$ , que nous avons défini comme étant vecteur directeur de la tangente en $M_0$ à la courbe paramétrée $C$ , est un vecteur directeur de la droite qui correspond à la limite des droites passant par les points $M_0$ et $M = \varphi(t)$ lorsque $t$ tend vers $t_0$ . 

La tangente à une courbe paramétrée est une notion intrinsèque : elle ne dépend pas du paramétrage de la courbe choisi comme l'indique la proposition suivante. 

PROPOSITION 11.6 Soient C une courbe paramétrée dans le plan et $M_{0}$ un point de C. La tangente à la courbe paramétrée C au point $M_{0}$ est indépendante du choix du paramétrage $C^{1}$ -équivalent de C considéré. 

Démonstration Considérons deux paramétrages $\varphi \in \mathcal{C}^{\infty}(I, \mathbb{R}^{2})$ et $\psi \in \mathcal{C}^{\infty}(J, \mathbb{R}^{2})$ de la courbe paramétrée $C$ qui sont $\mathcal{C}^{1}$ -équivalents. Il existe un $\mathcal{C}^{1}$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta$ et un point $M_{0}$ de la courbe paramétrée $C$ est décrit par $M_{0} = \varphi(t_{0})$ avec $t_{0} \in I$ et par $M_{0} = \psi(s_{0})$ avec $s_{0} = \theta(t_{0}) \in J$ . On montre en utilisant un raisonnement par récurrence qu'en dérivant $r$ fois (pour $r \in \mathbb{N}^{*}$ ) la relation $\varphi = \psi \circ \theta$ , on obtient $^{(46)}$ 

$$
\varphi^ {(r)} (t) = \psi^ {(r)} (\theta (t)) (\theta^ {\prime} (t)) ^ {r} + \sum_ {i = 1} ^ {r - 1} \psi^ {(i)} (\theta (t)) f _ {i, r} (t),
$$

où $f_{i,r}$ désigne une application s'exprimant uniquement à l'aide de l'application $\theta$ et de ses dérivées. En particulier puisque $\theta(t_0) = s_0$ , on a 

$$
\varphi^ {(r)} (t _ {0}) = \psi^ {(r)} (s _ {0}) (\theta^ {\prime} (t _ {0})) ^ {r} + \sum_ {i = 1} ^ {r - 1} \psi^ {(i)} (s _ {0}) f _ {i, r} (t _ {0}).\tag{7}
$$

Soit $p = \min \left\{ j \in \mathbb{N}^* ; \psi^{(j)}(t_0) \neq 0 \right\}$ . La tangente à la courbe paramétrée $C$ au point $M_0 = \psi(s_0)$ est donc la droite passant par $M_0$ et dirigée par le vecteur $\psi^{(p)}(s_0)$ . La relation (7) indique que 

$$
\forall r \in \{1, \dots , p - 1 \} \quad \varphi^ {(r)} (t _ {0}) = \mathbf {0} \quad \text { et } \quad \varphi^ {(p)} (t _ {0}) = \psi^ {(p)} (s _ {0}) (\theta^ {\prime} (t _ {0})) ^ {p}.
$$

Comme $\theta$ est un difféomorphisme, sa dérivée ne s'annule pas; on a $\theta'(t_0) \neq 0$ et par conséquent $\varphi^{(p)}(t_0) \neq \mathbf{0}$ . On a $M_0 = \varphi(t_0)$ et les vecteurs $\varphi^{(p)}(t_0)$ et $\psi^{(p)}(s_0)$ sont colinéaires: la tangente à la courbe paramétrée $C$ au point $M_0 = \varphi(t_0)$ est donc également la droite passant par $M_0$ et dirigée par le vecteur $\varphi^{(p)}(t_0)$ . En d'autres termes, quel que soit le paramétrage de la courbe paramétrée $C$ considéré, on obtient pour tangente à la courbe paramétrée $C$ au point $M_0$ la même droite. 

## Remarques

1. Si $M_0 = \varphi(t_0)$ est un point régulier de la courbe paramétrée $C$ dont un paramétrage est $\varphi \in \mathcal{C}^1(I, \mathbb{R}^2)$ alors $\varphi'(t_0) \neq 0$ et l'entier $p$ de la définition 11.12 vaut 1. La tangente $\mathcal{T}$ à la courbe en $M_0$ est la droite passant par $M_0$ et dirigée par le vecteur $\varphi'(t_0)$ ; on a 

$$
\mathcal {T} = \left\{\mathbf {x} \in \mathbb {R} ^ {2}; \exists \alpha \in \mathbb {R} \quad \mathbf {x} = \varphi (t _ {0}) + \alpha \varphi^ {\prime} (t _ {0}) \right\}.
$$

2. Considérons une courbe paramétrée C qui coïncide avec le graphe d'une fonction f de R dans R qui est dérivable; un paramétrage de la courbe C est $\varphi: t \in \mathbb{R} \mapsto (t, f(t))$ . Tous les points de la courbe C sont réguliers car $\varphi'(t) = (1, f'(t))$ n'est jamais nul; on a p = 1. On retrouve les résultats concernant la tangente au graphe d'une fonction de la variable réelle $^{(47)}$ : $f'(t_0)$ est la pente de la tangente au point $M = (t_0, f(t_0))$ et la remarque précédente indique que l'équation de la tangente est $y = f(t_0) + f'(t_0) (x - t_0)$ . 

3. Un point multiple $M_0$ d'une courbe paramétrée $C$ peut posséder plusieurs tangentes distinctes. C'est le cas d'un point double $M_0 = \varphi(t_1) = \varphi(t_2)$ , où $\varphi \in \mathcal{C}^\infty(I, \mathbb{R}^2)$ désigne un paramétrage de $C$ et $t_1, t_2$ deux valeurs distinctes du paramètre, si les deux vecteurs $\varphi^{(p_1)}(t_1)$ et $\varphi^{(p_2)}(t_2)$ où $p_1 = \min \{j \in \mathbb{N}^* ; \varphi^{(j)}(t_1) \neq 0\}$ et $p_2 = \min \{j \in \mathbb{N}^* ; \varphi^{(j)}(t_2) \neq 0\}$ ne sont pas colinéaires. 

## Exemples

1. Considérons la quartique piriforme dont un paramétrage est 

$$
\varphi : t \in [ 0, \pi [ \mapsto (\cos^ {2} (t), \cos^ {3} (t) \sin (t)) \in \mathbb {R} ^ {2}.
$$

Le point $M_0 = \varphi(\frac{\pi}{4}) = (\frac{1}{2}, \frac{1}{4})$ est un point régulier de la courbe pour lequel on a $\varphi'(\frac{\pi}{4}) = (-1, -\frac{1}{2})$ . La tangente à la quartique piriforme au point $M_0$ est donc la droite de vecteur directeur $(-1, -\frac{1}{2})$ passant par $(\frac{1}{2}, \frac{1}{4})$ ; elle a pour équation $-\frac{1}{2}x + y = 0$ . 

Déterminons la tangente en $\varphi\left(\frac{\pi}{2}\right) = (0,0)$ . On a $\varphi'(\frac{\pi}{2}) = \mathbf{0}$ et $\varphi''(\frac{\pi}{2}) = (2,0)$ . On en déduit que $p = \min \left\{j \in \mathbb{N}^* ; \varphi^{(j)}(\frac{\pi}{2}) \neq \mathbf{0}\right\} = 2$ . La tangente à l'origine à la quartique piriforme est la droite passant par l'origine et de vecteur directeur le vecteur de composantes $(2,0)$ . Cette droite coïncide avec l'axe des abscisses. 

On peut avoir recours à MAPLE pour représenter la quartique piriforme ainsi que les vecteurs directeurs aux tangentes en $M_0 = (\frac{1}{2}, \frac{1}{4})$ et à l'origine. 

```txt
> with(plots):
> phi:=t->[cos(t)^2,cos(t)^3*sin(t)]:
> des1:=plot([phi(t)[1],phi(t)[2],t=0..Pi],scaling=constrained):
> t0:=Pi/4: v:=op(subs(t=t0,diff([phi(t]),t$1))): eval(%);
-1, -1/2
> des2 := arrow(<phi(t0)>,<v>, shape=arrow, length=0.2):
> t0:=Pi/2: v:=op(subs(t=t0,diff([phi(t)],t$2))): eval(%);
2, 0
> des3 := arrow(<phi(t0)>,<v>, shape=arrow, length=0.2):
> display(des1,des2,des3); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/47899b487d623b21186a37579aa035e123ca3ad6e66b0b1b2488ee5e6fb8f6d5.jpg)


2. Considérons l'arc paramétré $\varphi : t \in [0, 4\pi [\mapsto (2\sin(t), \cos(\frac{3}{2}t))$ dont l'image $C$ est une courbe de Lissajous dans $\mathbb{R}^2$ . On a établi p. 744 que l'origine est un point double de la courbe qui est l'image par $\varphi$ des valeurs $\pi$ et $3\pi$ du paramètre. On a $\varphi'(\pi) = (-2, \frac{3}{2})$ et $\varphi'(3\pi) = (-2, -\frac{3}{2})$ . Il existe donc deux tangentes à la courbe paramétrée $C$ à l'origine qui ont pour équation $\frac{3}{2}x + 2y = 0$ et $-\frac{3}{2}x + 2y = 0$ 

On peut avoir recours à MAPLE pour représenter cette courbe de Lissajous ainsi que les vecteurs directeurs aux deux tangentes à l'origine. 

```txt
> phi:=t->[2*sin(t),cos(3*t/2)]:
> dphi:=unapply(diff(phi(t),t),t):
> des1:=plot([phi(t)[1],phi(t)[2],t=0..4*Pi],scaling=constrained):
> des2:=arrow(<phi(Pi)>,<op(dphi(Pi))>,shape=arrow,length=1):
> des3:=arrow(<phi(3*Pi)>,<op(dphi(3*Pi))>,shape=arrow,length=1):
> display(des1,des2,des3); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/9fa1ec96e59a1897b900a21fcf0b71ed0ba3f0b84ec4f197713d43fb74876186.jpg)


Repère local d'une courbe paramétrée dans le plan 

L'entier $p$ étant donné par la définition 11.12, on suppose qu'il existe une dérivée $\varphi^{(j)}(t_0)$ (avec $j > p$ ) de $\varphi$ telle que la famille engendrée par $\varphi^{(p)}(t_0)$ et cette nouvelle dérivée soit une famille libre $^{(48)}$ . Notons $q$ l'entier défini par : 

$$
q = \min \left\{j \in \mathbb {N} ^ {*}; j > p \text {et} \{\varphi^ {(p)} (t _ {0}), \varphi^ {(j)} (t _ {0}) \} \text {est libre} \right\}.
$$

Remarquons que puisque $^{(49)}$ l'espace $R^{2}$ est de dimension 2, la famille libre $\{\varphi^{(p)}(t_{0}),\varphi^{(q)}(t_{0})\}$ forme une base de $R^{2}$ . 

DÉFINITION 11.13 (Repère local d'une courbe dans le plan)
Soient $\varphi \in \mathcal{C}^{\infty}(I, \mathbb{R}^{2})$ un arc paramétré du plan et $C$ la courbe paramétrée qui lui est associée. Soit $t_{0} \in I$ une valeur du paramètre tel que les entiers $p = \min\{j \in \mathbb{N}^{*}; \varphi^{(j)}(t_{0}) \neq 0\}$ et $q = \min\{j \in \mathbb{N}^{*}; j > p \text{ et } \{\varphi^{(p)}(t_{0}), \varphi^{(j)}(t_{0})\}\text{ est libre}\}$ soient définis. On appelle repère local au point $M_{0} = \varphi(t_{0})$ de la courbe paramétrée $C$ le repère d'origine $M_{0}$ dont les vecteurs de la base sont $\varphi^{(p)}(t_{0})$ et $\varphi^{(q)}(t_{0})$ . 

## Remarques

1. On montre $^{(50)}$ que la notion de repère local d'une courbe paramétrée est une notion intrinsèque : le repère ne dépend pas du paramétrage $C^{1}$ -équivalent choisi. 

2. On remarquera que d'après la définition 11.12, le premier vecteur de base du repère local est le vecteur directeur de la tangente à la courbe paramétrée au point considéré. 

3. Si $M_0 = \varphi(t_0)$ est un point birégulier de la courbe paramétrée $C$ dont un paramétrage est $\varphi$ alors d'après la définition 11.11 on a $\varphi'(t_0) \neq \mathbf{0}$ et la famille $\{\varphi'(t_0), \varphi''(t_0)\}$ est libre; on a donc dans ce cas $p = 1$ et $q = 2$ . Ainsi, le repère local à la courbe paramétrée $C$ en un point birégulier $M_0 = \varphi(t_0)$ est $(M_0; \varphi'(t_0), \varphi''(t_0))$ . 

Le repère local d'une courbe paramétrée en un point n'est en général pas un repère orthonormé direct. 

## Exemples

1. Déterminons le repère local en $M_0 = \varphi(\pi) = (0,0)$ à la courbe cardioïde dont un paramétrage est $^{(51)}$ 

$$
\varphi : t \in [ - \pi , \pi ] \longmapsto ((1 + \cos (t)) \cos (t), (1 + \cos (t)) \sin (t)).
$$

Les dérivées successives de $\varphi$ en $\pi$ sont : 

$$
\varphi^ {\prime} (\pi) = \binom{0}{0}, \quad \varphi^ {\prime \prime} (\pi) = \binom{- 1}{0} \quad \text { et } \quad \varphi^ {\prime \prime \prime} (\pi) = \binom{0}{- 3}.
$$

Avec les notations de la définition 11.13, on a $p = 2$ . Le point $M_0 = (0,0)$ est donc un point singulier et la tangente à la courbe en $M_0$ est la droite passant par ce point et dirigée par le vecteur de composantes $(-1,0)$ . Pour obtenir la valeur de l'entier $q$ , déterminons si les vecteurs $\varphi''(\pi)$ et $\varphi'''(\pi)$ forment un système libre ou non. Pour cela $^{(52)}$ , calculons le déterminant det $(\varphi''(\pi), \varphi'''(\pi))$ . On a 

$$
\det (\varphi^ {\prime \prime} (\pi), \varphi^ {\prime \prime \prime} (\pi)) = \left| \begin{array}{c c} - 1 & 0 \\ 0 & - 3 \end{array} \right| = 3.
$$

Comme ce déterminant est non nul, les vecteurs $\varphi''(\pi)$ et $\varphi'''(\pi)$ forment un système libre, donc on a $q=3$ . Le repère local de la courbe paramétrée $C$ au point $M_{0}=(0,0)$ est donc donné par $(M_{0};\varphi''(\pi),\varphi'''(\pi))$ . 

2. Intéressons-nous maintenant au point $M_0 = \varphi(\frac{1}{2}\pi) = (0,1)$ . Les dérivées successives de $\varphi$ en $\frac{\pi}{2}$ sont : 

$$
\varphi^ {\prime} (\frac {1}{2} \pi) = \binom{- 1}{- 1} \quad \text { et } \quad \varphi^ {\prime \prime} (\frac {1}{2} \pi) = \binom{2}{- 1}.
$$

On a donc $p = 1$ et $q = 2$ et le point $M_0 = (0,1)$ est un point birégulier. Le repère local de la courbe paramétrée $C$ au point $(0,1)$ est $(M_0; \varphi'(\frac{1}{2}\pi), \varphi''(\frac{1}{2}\pi))$ . 

On peut avec MAPLE représenter la courbe paramétrée C ainsi que ses repères locaux aux points $(0,0)$ et $(0,1)$ . 

```txt
> phi:= t-> [(1+cos(t))*cos(t),(1+cos(t))*sin(t)]:
> Dn:= proc(f,n,t0)
description "calcul la dérivée n-ieme de la fonction f en t0";
local dnf;
dnf:=diff(f(t),t$n);
eval(subs(t=t0,dnf));
end proc:
> des1:=plot([op(phi(t)),t=-Pi..Pi],scaling=constrained):
> t0:=Pi/2: des2:=arrow({phi(t0)},{Dn(phi,1,t0),Dn(phi,2,t0)}):
> t0:=Pi: des3:=arrow({phi(t0)},{Dn(phi,2,t0),Dn(phi,3,t0)}):
> display(des1,des2,des3); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/9ab297426622fb52c9c119d747cf6beb94658fcdb670d3080bd247aba016ac4d.jpg)



Exercice 11.4 Déterminer le repère local en $M_0 = \varphi(t_0)$ à la courbe paramétrée $C$ dont un paramétrage est $\varphi : t \in [-\pi, \pi] \mapsto (\cos(t), t^3)$ pour $t_0 = 0$ et $t_0 = 2$ .


## Allure d'une courbe paramétrée au voisinage d'un de ses points

Nous allons voir que la connaissance des entiers $p$ et $q$ , donnés par la définition 11.13, pour un point d'une courbe paramétrée fournit des informations sur l'allure de cette courbe au voisinage du point considéré. Supposons que l'on connaisse le couple $(p, q)$ en un point $M_0 = \varphi(t_0)$ d'une courbe paramétrée dont un paramétrage est $\varphi \in \mathcal{C}^\infty(I, \mathbb{R}^2)$ ; la formule de Taylor pour l'application $\varphi$ à l'ordre $q$ au voisinage de $t_0 \in I$ s'écrit $^{(53)}$ 

$$
\varphi (t) = \sum_ {k = 0} ^ {q} \frac {(t - t _ {0}) ^ {k}}{k !} \varphi^ {(k)} (t _ {0}) + (t - t _ {0}) ^ {q} \varepsilon (t)
$$

où $\varepsilon$ est une fonction de $\mathbb{R}$ dans $\mathbb{R}^2$ de limite nulle en $t_0$ . Puisque toutes les dérivées d'ordre inférieur à $p$ sont nulles en $t_0$ et que les dérivées d'ordre $j \in \{p+1, \ldots, q-1\}$ forment avec la dérivée d'ordre $p$ un système lié, autrement dit puisque 

$$
\begin{array}{r l} & {\forall i \in \{1, \ldots , p - 1 \} \quad \varphi^ {(i)} (t _ {0}) = \mathbf {0},} \\ {\mathrm{et}} & {\forall j \in \{p + 1, \ldots , q - 1 \} \quad \exists \lambda_ {j} \in \mathbb {R} \quad \varphi^ {(j)} (t _ {0}) = \lambda_ {j} \varphi^ {(p)} (t _ {0}),} \end{array}
$$

la formule de Taylor prend la forme : 

$$
\begin{array}{r l} & {\varphi (t) = \varphi (t _ {0}) + \left(\frac {(t - t _ {0}) ^ {p}}{p !} + \sum_ {j = p + 1} ^ {q - 1} \lambda_ {j} \frac {(t - t _ {0}) ^ {j}}{j !}\right) \varphi^ {(p)} (t _ {0})} \\ & {\qquad + \frac {(t - t _ {0}) ^ {q}}{q !} \varphi^ {(q)} (t _ {0}) + (t - t _ {0}) ^ {q} \varepsilon (t).} \end{array}
$$

Les coordonnées $(X(t), Y(t))$ d'un point $M(t) = \varphi(t)$ dans le repère local $(\varphi(t_0); \varphi^{(p)}(t_0), \varphi^{(q)}(t_0))$ de la courbe au point $M_0 = \varphi(t_0)$ vérifient donc 

$$
\left\{ \begin{array}{l} X (t) = \frac {(t - t _ {0}) ^ {p}}{p !} + \sum_ {j = p + 1} ^ {q - 1} \lambda_ {j} \frac {(t - t _ {0}) ^ {j}}{j !} + \mathcal {O} _ {t _ {0}} ((t - t _ {0}) ^ {q}) \\ Y (t) = \frac {(t - t _ {0}) ^ {q}}{q !} + \mathcal {O} _ {t _ {0}} ((t - t _ {0}) ^ {q}) \end{array} \right.\tag{8}
$$

Comme le terme $\sum_{j=p+1}^{q-1}\lambda_j\frac{(t-t_0)^j}{j!}$ est négligeable $^{(54)}$ devant $\frac{(t-t_0)^p}{p!}$ lorsque $t$ est au voisinage de $t_0$ , la courbe paramétrée $C$ , au voisinage du point $M_0 = \varphi(t_0)$ , est « proche » de la courbe paramétrée dont un paramétrage dans le repère local $(\varphi(t_0);\varphi^{(p)}(t_0),\varphi^{(q)}(t_0))$ est 

$$
\widetilde {\varphi}: t \in J \longmapsto \left(\frac {(t - t _ {0}) ^ {p}}{p !}, \frac {(t - t _ {0}) ^ {q}}{q !}\right)
$$

où J désigne un voisinage de $t_{0}$ . 

L'arc paramétré $\widetilde{\varphi}$ est $\mathcal{O}^{\infty}$ -équivalent à l'arc paramétré $\psi : s \in K \mapsto (s^{p}, s^{q})$ où $K$ désigne un voisinage de 0 dans $\mathbb{R}$ . L'intérêt de considérer l'arc paramétré $\psi$ plutôt que $\widetilde{\varphi}$ est que son étude est plus facile que celle de l'arc paramétré $\widetilde{\varphi}$ . En effet, en désignant par $X$ et $Y$ les coordonnées du point $\psi(t)$ dans le repère local $(\varphi(t_{0}); \varphi^{(p)}(t_{0}), \varphi^{(q)}(t_{0}))$ de la courbe paramétrée $C$ en $M_{0}$ , on a $X = t^{p}$ , $Y = t^{q}$ et 

- si $p$ est impair alors $t = X^{1/p}$ et $Y = X^{q/p}$ ; la courbe $C$ est - dans le repère local en $M_0$ et au voisinage de $M_0$ - le graphe de la fonction $x \mapsto x^{q/p}$ . 

- si $p$ est pair alors la relation $X = t^p$ est équivalente à $t = X^{1/p}$ ou à $t = -X^{1/p}$ ; la courbe $C$ est - dans le repère local en $M_0$ et au voisinage de $M_0$ - la réunion des graphes des deux fonctions $x \mapsto x^{q/p}$ et $x \mapsto (-x)^{q/p}$ . 

Ainsi, selon la parité des entiers p et q, on peut connaître l'allure de la courbe paramétrée au voisinage de $M_{0}$ dans le repère local de la courbe en ce point. Le tableau suivant indique les différentes allures possibles ainsi que la terminologie employée. 

<table><tr><td></td><td colspan="2">p impair</td><td colspan="2">p pair</td></tr><tr><td rowspan="2">q pair</td><td colspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/e8303570b9c122931938f56d6e4945930a7335234484f8ca06e50eff51e73599.jpg"/></td><td colspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/8d8535ddc21a216bb7977d2dcb7877d985a945876139d2243159778c5adba46b.jpg"/></td></tr><tr><td colspan="2">Point ordinaire</td><td colspan="2">Point de rebroussement de seconde espèce</td></tr><tr><td rowspan="2">q impair</td><td colspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/8feee67e12ebcb9a4001c03973cb197767fdca0cb6e8d0f93a030ce7a0a44311.jpg"/></td><td colspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/4314c74f363e7107a8484705723a69f5ce49fbc833c8edf963adfad1ff309c04.jpg"/></td></tr><tr><td colspan="2">Point d’inflexion</td><td colspan="2">Point de rebroussement de première espèce</td></tr></table>

## Exemples

1. Considérons la cardioïde étudiée p. 759 dont un paramétrage est $\varphi : t \in [-\pi, \pi] \mapsto ((1 + \cos(t)) \cos(t), (1 + \cos(t)) \sin(t))$ . Le point $(0,0)$ est un point de rebroussement de première espèce (on a vu que $p = 2$ et $q = 3$ ). Le point $(0,1)$ est un point ordinaire de cette cardioïde (on a vu que $p = 1$ et $q = 2$ ). 

2. Le point $(0,0)$ est un point de rebroussement de première espèce de la quartique piriforme dont un paramétrage est $\varphi:t\in[0,\pi]\mapsto(\cos^{2}(t),\cos^{3}(t)\sin(t))$ , voir p. 757. On a en effet $\varphi'(\frac{\pi}{2})=(0,0)$ , $\varphi''(\frac{\pi}{2})=(2,0)$ et $\varphi'''(\frac{\pi}{2})=(0,-6)$ donc p=2 et q=3 car $\det(\varphi''(\frac{\pi}{2}),\varphi'''(\frac{\pi}{2}))=-6\neq0$ . 

Exercice 11.5 Soient $\varphi \in \mathcal{C}^2(I, \mathbb{R}^2)$ un arc paramétré du plan et $M_0 = \varphi(t_0)$ où $t_0 \in I$ un point régulier de la courbe paramétrée $C$ associé à $\varphi$ . On suppose que $M_0$ est un point d'inflexion de la courbe. 

1 - a) Justifier que le système $\{\varphi'(t_0), \varphi''(t_0)\}$ est lié. 

b) En déduire que $t_0$ vérifie $\varphi_1'(t_0) \varphi_2''(t_0) - \varphi_1''(t_0) \varphi_2'(t_0) = 0$ où $\varphi_1$ et $\varphi_2$ désignent les deux fonctions coordonnées de $\varphi$ . 

2 - En utilisant la propriété établie à la question précédente, déterminer parmi les points réguliers quels sont les points d'inflexion de la quartique piriforme dont un paramétrage est $\varphi : t \in [0, \pi] \mapsto (\cos^2(t), \cos^3(t) \sin(t))$ . 

PROPOSITION 11.7 (Concavité d'une courbe paramétrée)
Soient $\varphi \in \mathcal{C}^2(I, \mathbb{R}^2)$ un arc paramétré dans le plan et $C$ la courbe paramétrée qui lui est associée. Si $M_0 = \varphi(t_0)$ avec $t_0 \in I$ est un point birégulier de la courbe paramétrée $C$ alors au voisinage de $M_0$ la courbe $C$ se trouve dans le demi-plan limité par la tangente en $M_0$ et $situé^{(55)}$ du coté de $\varphi''(t_0)$ . 

Démonstration Comme le point $M_0 = \varphi(t_0)$ est birégulier, on a $p = 1, q = 2$ et le repère local de la courbe paramétrée $C$ en $M_0$ est $(M_0; \varphi'(t_0), \varphi''(t_0))$ , voir la figure 8. D'après la relation (8) p. 762, les coordonnées $(X(t), Y(t))$ d'un point $M(t) = \varphi(t)$ dans ce repère local vérifient : 

$$
X (t) = t - t _ {0} + \mathcal {O} _ {t _ {0}} \big ((t - t _ {0}) ^ {2} \big) \quad \mathrm{et} \quad Y (t) = \frac {(t - t _ {0}) ^ {2}}{2 !} + \mathcal {O} _ {t _ {0}} \big ((t - t _ {0}) ^ {2} \big).
$$

Lorsque t est assez proche de $t_{0}$ , $Y(t)$ , qui est la coordonnée du point $M(t)$ relative au vecteur $\varphi''(t_{0})$ , est positive. Le point $M(t)$ se trouve donc dans le demi-plan limité par la droite passant par $M_{0}$ et de vecteur directeur $\varphi'(t_{0})$ et situé du coté de $\varphi''(t_{0})$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/4d623867df6dc11dc1a4c7a0840a10e9fd291b2cd3f4786e13885ddd536e44ba.jpg)



Fig. 8 En un point birégulier, une courbe paramétrée tourne sa concavité du coté de $\varphi''(t_0)$ .


## Branches infinies d'une courbe paramétrée plane

## DÉFINITION 11.14 (Branche infinie)

Soient $\varphi\in\mathcal{C}^{0}(I,\mathbb{R}^{2})$ un arc paramétré du plan et $C$ la courbe paramétrée qui lui est associée. On dit que la courbe paramétrée $C$ admet une branche infinie lorsque $t$ tend vers $t_{0}$ où $t_{0}\in\overline{I}$ si 

$$
\lim _ {t \to t _ {0}} \| \varphi (t) \| = + \infty .
$$

Détaillons les différents types de branches infinies possibles en $t_{0}\in\overline{I}$ ( $t_{0}$ est soit l'une des extrémités de l'intervalle $I$ , soit $\pm\infty$ ). Notons $(x(t),y(t))$ les coordonnées du point $M=\varphi(t)$ de la courbe paramétrée $C$ . 

1. Si $\lim_{t\to t_0}y(t) = \pm \infty$ et $\lim_{t\to t_0}x(t) = \alpha$ alors la courbe paramétrée $C$ possède pour branche infinie une droite asymptote verticale d'équation $x = \alpha$ . 

2. Si $\lim_{t\to t_0}y(t) = \beta$ et $\lim_{t\to t_0}x(t) = \pm \infty$ alors la courbe paramétrée $C$ possède pour branche infinie une droite asymptote horizontale d'équation $y = \beta$ . 

3. Si $\lim_{t\to t_0}y(t) = \pm \infty$ et $\lim_{t\to t_0}x(t) = \pm \infty$ alors on s'intéresse, si elle existe, à la limite $a = \lim_{t\to t_0}\frac{y(t)}{x(t)}$ . 

- Si $a = \pm\infty$ alors la courbe paramétrée $C$ possède pour branche infinie une branche parabolique de direction l'axe des ordonnées, voir la figure 9. 

- Si $a = 0$ alors la courbe paramétrée $C$ possède pour branche infinie une branche parabolique de direction l'axe des abscisses, voir la figure 9. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/344299f56e8e4a7ff83c1a8301c71fc92c0508542bee7174d73c917ff71bdc97.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/0e734f2fa70e763e39f6c7231d5b68cb0c69ecbaeedbe08e73acccf9f4b8f01a.jpg)



Fig. 9 Branche parabolique de direction l'axe des ordonnées (à gauche) et branche parabolique de direction l'axe des abscisses (à droite).


- Si $a \in \mathbb{R}^*$ alors on s'intéresse, si elle existe, à la limite $\lim_{t \to t_0} y(t) - ax(t)$ . 

- Si cette limite vaut $\pm\infty$ alors la courbe paramétrée $C$ possède pour branche infinie une branche parabolique de direction asymptotique la droite d'équation $y = ax$ , voir la figure 10. 

- Si cette limite existe et vaut $b \in \mathbb{R}$ alors la courbe paramétrée $C$ possède pour branche infinie une droite asymptote d'équation $y = ax + b$ . De plus, 

- si $\lim_{t\to t_0}y(t)-(ax(t)+b)>0$ , la courbe est au-dessus de son asymptote; 

- si $\lim_{t\to t_0}y(t) - (ax(t) + b) < 0$ , la courbe est au-dessous de son asymptote. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/2ec24fd592e8f11f7795c679882326913f92a12b246e0505afc2ec1ea7c735a5.jpg)



Fig. 10 Branche parabolique de direction asymptotique la droite d'équation y = ax (à gauche) et droite asymptote d'équation $y = ax + b$ (à droite).


Ne pas confondre du point de vue terminologique, « branche infinie » et « branche parabolique » ; les asymptotes et les branches paraboliques sont des branches infinies. 

## Exemples

1. Considérons l'arc paramétré 

$$
\varphi : t \in \mathbb {R} _ {+} ^ {*} \longmapsto \left(\operatorname{ch} (t) + \frac {1}{\operatorname{ch} (t)}, \operatorname{sh} (t) + \frac {1}{\operatorname{sh} (t)}\right).
$$

Comme $\| \varphi(t) \| = \sqrt{(\text{ch}(t) + (\text{ch}(t))^{-1})^2 + (\text{sh}(t) + (\text{sh}(t))^{-1})^2}$ admet pour limite $+\infty$ lorsque $t$ tend vers 0 ou lorsque $t$ tend vers $+\infty$ , la courbe paramétrée $C$ associée à $\varphi$ admet deux branches infinies. Posons $x(t) = \text{ch}(t) + (\text{ch}(t))^{-1}$ et $y(t) = \text{sh}(t) + (\text{sh}(t))^{-1}$ . On a $\text{ch}(t) \sim_0 1$ et $\text{sh}(t) \sim_0 t$ donc 

$$
\frac {y (t)}{x (t)} \sim_ {0} \frac {1}{2 t} \quad \mathrm {d^ {\prime} o\dot {u}} \quad \lim _ {t \to 0 ^ {+}} \frac {y (t)}{x (t)} = + \infty .
$$

La courbe paramétrée $C$ admet lorsque $t$ tend vers 0 pour branche infinie une branche parabolique de direction l'axe des ordonnées. Puisque $\operatorname{ch}(t) \sim \frac{1}{2} \mathrm{e}^t$ et $\operatorname{sh}(t) \sim \frac{1}{2} \mathrm{e}^t$ , on a $\lim_{t \to +\infty} y(t) / x(t) = 1$ et 

$$
\lim _ {t \to + \infty} y (t) - x (t) = \lim _ {t \to + \infty} \operatorname{sh} (t) - \operatorname{ch} (t) = \lim _ {t \to + \infty} - \mathrm{e} ^ {- t} = 0.
$$

La courbe paramétrée C admet, lorsque t tend vers $+\infty$ , pour branche infinie une droite asymptote d'équation y = x. 

On peut avoir recours à MAPLE pour illustrer la situation. 

```txt
> phi:=t-> [cosh(t)+1/cosh(t),sinh(t)+1/sinh(t)]:
> des1:=plot([op(phi(t)),t=0..10], thickness=2,view=[0..5,0..5]):
> des2:=plot(x,x=0..5,thickness=2,linestyle=dot):
> display(des1,des2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/55960fe97324f402e42e9195d2ad65c9d79b66a101e077625679842fe1bd863f.jpg)


2. Considérons l'arc paramétré 

$$
\varphi : t \in \mathbb {R} _ {+} ^ {*} \longmapsto \left(2 t ^ {2} + t, 4 t ^ {2} + \frac {5}{t ^ {2}}\right).
$$

Comme $\|\varphi(t)\|=\sqrt{(2t^{2}+t)^{2}+(4t^{2}+5/t^{2})^{2}}$ admet pour limite $+\infty$ lorsque t tend vers 0 ou lorsque t tend vers $+\infty$ , la courbe paramétrée C associée à $\varphi$ admet deux branches infinies. Posons $x(t)=2t^{2}+t$ et $y(t)=4t^{2}+5/t^{2}$ . Puisque 

$$
\frac {y (t)}{x (t)} = \frac {4 t ^ {4} + 5}{2 t ^ {4} + t ^ {3}} \sim \frac {5}{0} \quad \text { on   a } \quad \lim _ {t \to 0 ^ {+}} \frac {y (t)}{x (t)} = + \infty ,
$$

et la courbe paramétrée C admet lorsque t tend vers 0 pour branche infinie une branche parabolique de direction l'axe des ordonnées. Puisque 

$$
\lim _ {t \to + \infty} \frac {y (t)}{x (t)} = 2 \quad \text { et } \quad \lim _ {t \to + \infty} y (t) - 2 x (t) = \lim _ {t \to + \infty} \frac {5}{t ^ {2}} - 2 t = - \infty ,
$$

la courbe paramétrée C admet lorsque t tend vers +∞ pour branche infinie une branche parabolique de direction la droite d'équation y = 2x mais n'admet pas de droite asymptote. 

On peut avoir recours à MAPLE pour visualiser la situation. 

```txt
> phi:=t-> [2*t^2+t,4*t^2+5/t^2]:
> des1:=plot([op(phi(t)),t=0..10],view=[0..30,0..50]):
> des2:=plot(2*x,x=0..30):
> display(des1,des2); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/79ae2addb137f24903f96ca2cfa43a8736fefa96de68e85ff8127ddb35e3d36c.jpg)


Remarque Si les fonctions coordonnées x et y tendent vers des limites finies $x_{0}$ et $y_{0}$ lorsque le paramètre t tend vers les extrémités de l'intervalle I alors le point $(x_{0}, y_{0})$ est appelé une extrémité ou un point d'arrêt de la courbe. 

## Plan d'étude d'une courbe paramétrée dans le plan

L'étude de la courbe paramétrée dans le plan associée à l'arc paramétré $\varphi : t \in I \to (x(t), y(t)) \in \mathbb{R}^2$ inclut les étapes suivantes dont la mise en œuvre a été détaillée dans les paragraphes précédents. 

- Réduire l'intervalle d'étude en étudiant les propriétés de périodicité et de parité de $\varphi$ ou de symétrie de la courbe paramétrée $C$ . 

- Étudier les deux fonctions coordonnées de l'application $\varphi$ et donner leur tableau de variation. 

- Rechercher et étudier les points caractéristiques de la courbe : les points singuliers, les points multiples, etc. et évaluer les entiers $p$ et $q$ pour connaître l'allure de la courbe paramétrée $C$ au voisinage de ces points. 

- Étudier les branches infinies de la courbe paramétrée $C$ . 

- Tracer la courbe paramétrée $C$ en faisant apparaître le renseignements obtenus précédemment. 

Exemple Étudions la courbe paramétrée dans le plan associée à l'arc paramétré 

$$
\varphi : t \in \mathbb {R} \longmapsto \left(t ^ {3} (t - 2), t ^ {2} (t - 2) (t - 1)\right).
$$

On note $x: t \in \mathbb{R} \mapsto t^3(t-2)$ et $y: t \in \mathbb{R} \mapsto t^2(t-2)(t-1)$ les deux fonctions coordonnées de cette application. 

## $\trianglelefteq$ Ensemble de définition, réduction de l'intervalle d'étude

L'ensemble de définition de $\varphi$ est $\mathbb{R}$ car les deux fonctions coordonnées $x$ et $y$ sont polynomiales. L'arc paramétré $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ . Aucune symétrie ou périodicité n'est décelable : on ne peut donc pas réduire l'intervalle d'étude. 

## $\triangle$ Tableau de variation

Les dérivées des deux fonctions coordonnées $x$ et $y$ en $t \in \mathbb{R}$ sont 

$$
x ^ {\prime} (t) = 2 t ^ {2} (2 t - 3) \quad \text { et } \quad y ^ {\prime} (t) = t (4 t ^ {2} - 9 t + 4).
$$

On a $x'(t) = 0$ si $t = 0$ ou $t = 3/2$ et $y'(t) = 0$ si $t = 0$ ou si $t$ est racine du polynôme $4X^2 - 9X + 4$ . Le polynôme $4X^2 - 9X + 4$ admet deux racines réelles qui sont 

$$
r _ {1} = \frac {9 + \sqrt {1 7}}{8} \quad \text { et } \quad r _ {2} = \frac {9 - \sqrt {1 7}}{8}.
$$

Le tableau de variation de $\varphi$ est le suivant : 

<table><tr><td>t</td><td><eq>-\infty</eq></td><td>0</td><td><eq>r_2</eq></td><td><eq>\frac{3}{2}</eq></td><td><eq>r_1</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>x&#x27;(t)</eq></td><td>-</td><td>0</td><td>-</td><td>0</td><td>+</td><td></td></tr><tr><td><eq>x(t)</eq></td><td><eq>+\infty</eq></td><td>0</td><td><eq>x(r_2)</eq></td><td><eq>-\frac{27}{16}</eq></td><td><eq>x(r_1)</eq></td><td><eq>+\infty</eq></td></tr><tr><td><eq>y&#x27;(t)</eq></td><td>-</td><td>0</td><td>0</td><td>-</td><td>0</td><td>+</td></tr><tr><td><eq>y(t)</eq></td><td><eq>+\infty</eq></td><td>0</td><td><eq>y(r_2)</eq></td><td><eq>-\frac{9}{16}</eq></td><td><eq>y(r_1)</eq></td><td><eq>+\infty</eq></td></tr></table>

## $\triangleq$ Points singuliers

D'après la définition 11.11, les points singuliers de la courbe sont les points $M_0 = \varphi(t_0)$ tels que $\varphi'(t_0) = 0$ . Le tableau de variation indique que la seule valeur du paramètre $t_0$ pour lesquels $x'(t_0) = y'(t_0) = 0$ est $t_0 = 0$ . Il existe donc un unique point singulier qui a pour coordonnées $\varphi(0) = (0,0)$ . Pour déterminer l'allure de la courbe $C$ au voisinage de ce point, il faut calculer les entiers $p$ et $q$ définissant le repère local en ce point. Puisque 

$$
\varphi^ {\prime \prime} (0) = \binom{0}{4}, \quad \varphi^ {\prime \prime \prime} (0) = \binom{- 1 2}{- 1 8} \quad \text {   et   que   } \cdot \det (\varphi^ {\prime \prime} (0), \varphi^ {\prime \prime \prime} (0)) = 4 8 \neq 0,
$$

on a $p = 2$ et $q = 3$ . L'origine est donc un point de rebroussement de seconde espèce. 

## $\triangleq$ Points multiples

D'après la définition 11.10, un point $M \in \mathbb{R}^2$ est un point multiple s'il existe deux valeurs différentes $t_1$ et $t_2$ du paramètre telles que $M = \varphi(t_1) = \varphi(t_2)$ . Pour obtenir tous les points multiples de la courbe, déterminons les valeurs différentes $t_1$ et $t_2$ du paramètre telles que $\varphi(t_1) = \varphi(t_2)$ , i.e. résolvons le système (formé de deux équations non linéaires) suivant : 

$$
\left\{ \begin{array}{r c l} t _ {1} ^ {3} (t _ {1} - 2) & = & t _ {2} ^ {3} (t _ {2} - 2) \\ t _ {1} ^ {2} (t _ {1} - 2) (t _ {1} - 1) & = & t _ {2} ^ {2} (t _ {2} - 2) (t _ {2} - 1) \end{array} \right..
$$

En faisant la différence de la première équation multipliée au préalable par $(t_{1}-1)$ avec la seconde équation multipliée au préalable par $t_{1}$ , on obtient que le couple $(t_{1}, t_{2})$ solution du système vérifie l'équation 

$$
(t _ {1} - 1) t _ {2} ^ {3} (t _ {2} - 2) = t _ {1} (t _ {2} - 2) (t _ {2} - 1) t _ {2} ^ {2}.
$$

Si $t_2 \neq 0$ et si $t_2 \neq 2$ , cette équation se simplifie et est équivalente à $(t_1 - 1)t_2 = t_1(t_2 - 1)$ , c'est-à-dire à $t_1 = t_2$ . On en déduit que les valeurs du paramètre appartenant à $\mathbb{R} \setminus \{0, 2\}$ correspondent toutes à des points simples. Comme $\varphi(0) = \varphi(2) = (0, 0)$ , on en déduit aussi que l'origine est l'unique point multiple; il s'agit d'un point double. 

## $\triangleright$ Étude de l'allure de la courbe au voisinage de l'origine

Pour la valeur $t_{1}=0$ du paramètre, nous avons déjà établi que l'origine est un point singulier (point de rebroussement de seconde espèce) et que la tangente en ce point est dirigée par $\varphi''(0)=(0,4)$ . Pour la valeur $t_{2}=2$ du paramètre, l'origine est un point régulier dont la tangente est dirigée par $\varphi'(2)=(8,4)$ . Il est important de noter que l'on a $\varphi''(2)=(24,16)$ ce qui signifie que l'on a un point birégulier au voisinage duquel la concavité de la courbe est dirigée dans le sens du vecteur (24,16). 

## $\triangleright$ Étude des points d'arrêts ou branches infinies

Intéressons-nous au comportement de la courbe lorsque le paramètre tend vers les bords de son ensemble de définition. Ici, l'ensemble de l'étude étant $\mathbb{R}$ , on cherche à connaître le comportement de la courbe lorsque $t$ tend vers $+\infty$ et $-\infty$ . Comme 

$$
\lim _ {t \rightarrow - \infty} x (t) = \lim _ {t \rightarrow - \infty} y (t) = + \infty \quad \text { et } \lim _ {t \rightarrow + \infty} x (t) = \lim _ {t \rightarrow + \infty} y (t) = + \infty ,
$$

la courbe possède une branche infinie lorsque t tend vers +∞ ou -∞. De plus, $y(t)/x(t) = 1 - 1/t$ donc 

$$
\lim _ {t \rightarrow - \infty} \frac {y (t)}{x (t)} = \lim _ {t \rightarrow + \infty} \frac {y (t)}{x (t)} = 1
$$

et $y(t) - x(t) = -t^2 (t - 2)$ donc 

$$
\lim _ {t \to - \infty} y (t) - x (t) = \lim _ {t \to + \infty} y (t) - x (t) = - \infty .
$$

On en déduit que lorsque t tend vers $+\infty$ ou $-\infty$ , la courbe possède une branche parabolique de direction asymptotique la droite y = x. 

## $\underline{\triangleright}$ Tracé

Le tableau de variation permet de décrire le tracé de la courbe paramétrée C. La valeur t = 0 du paramètre correspond à l'origine. On a un point de rebroussement de seconde espèce. Lorsque t tend vers $-\infty$ la courbe s'éloigne de l'origine selon une branche parabolique de direction asymptotique la droite d'équation y = x, en passant par le point de coordonnées (3, 6) correspondant à la valeur t = -1 du paramètre. La demi-tangente au point de rebroussement situé à l'origine est dirigée par le vecteur $\varphi''(0) = (0, 4)$ . Lorsque t varie entre 0 et $r_{2} \approx 0, 61$ , la courbe rejoint le point $M_{1}$ de coordonnées $\varphi(r_{2}) \approx (-0, 31, 0, 20)$ et en ce point la courbe possède une tangente horizontale. La courbe joint ensuite le point $M_{2}$ de coordonnées $\varphi(3/2) = (-27/16, -9/16) \approx (-1, 69, -0, 56)$ où la tangente est verticale, en coupant l'axe des abscisses en $\varphi(1) = (-1, 0)$ . Lorsque t varie entre 3/2 et $r_{1}$ , la courbe va du point $M_{2}$ au point $M_{3}$ de coordonnées $\varphi(r_{1}) \approx (-1, 59, -0, 52)$ . La tangente à la courbe en $M_{3}$ est horizontale. Lorsque t varie de $r_{1}$ à $+\infty$ , la courbe repasse par l'origine pour la valeur t = 2 du paramètre et admet à l'origine une tangente de pente 1/2. Elle s'éloigne ensuite de l'origine selon une branche parabolique de direction asymptotique la droite d'équation y = x en passant par le point de coordonnées (27, 18) pour la valeur t = 3 du paramètre. 

La courbe paramétrée C est représentée à la figure 11. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/69b1412494277e6e77147093bffd35d6163c82a7d338e7340735cb8a6a6fc122.jpg)



Fig. 11 Tracé de la courbe paramétrée autour de l'origine.


Exercice 11.6 Étudier la courbe de Lissajous $C$ dont un paramétrage $\operatorname{est}^{(56)}\varphi : t \in \mathbb{R} \longmapsto (2\sin(t), \cos(3t/2))$ . 

## 11.3.4 Étude des arcs paramétrés dans l'espace

Une étude analogue à celle qui vient d'être menée pour les arcs paramétrés dans le plan peut être effectuée pour les arcs paramétrés dans l'espace. En étudiant les trois fonctions coordonnées d'un arc paramétré de $\mathbb{R}^3$ , on est en mesure d'obtenir de nombreuses informations sur la courbe paramétrée. Une différence importante avec ce qui a été présenté dans la partie précédente pour les courbes paramétrées dans le plan est que la famille de deux vecteurs $\{\varphi^{(p)}(t_0), \varphi^{(q)}(t_0)\}$ n'est pas une base de $\mathbb{R}^3$ ; cette famille définit un sous-espace vectoriel de $\mathbb{R}^3$ de dimension 2 qui nous amène à définir la notion de plan osculateur. Par ailleurs, pour une courbe paramétrée dans l'espace, on est en général confronté à la difficulté de dessiner l'allure de la courbe à partir de l'information donnée par les tableaux de variation des fonctions coordonnées. En pratique, les logiciels de visualisation graphique se révèlent souvent indispensables pour visualiser une courbe dans l'espace. L'étude analytique de l'arc paramétré reste nécessaire pour établir les caractéristiques de la courbe. 

## Plan osculateur et repère local

DÉFINITION 11.15 (Plan osculateur)
Soient $\varphi \in \mathcal{C}^{\infty}(I, \mathbb{R}^{3})$ un arc paramétré dans l'espace et $C$ la courbe paramétrée qui lui est associée. Soit $t_{0} \in I$ une valeur du paramètre tel que les entiers $p = \min\{j \in \mathbb{N}^{*}; \varphi^{(j)}(t_{0}) \neq 0\}$ et $q = \min\{j \in \mathbb{N}^{*}; j > p \text{ et } \{\varphi^{(p)}(t_{0}), \varphi^{(j)}(t_{0})\} \text{ est libre}\}$ soient définis. On appelle plan osculateur à la courbe paramétrée $C$ en $M_{0} = \varphi(t_{0})$ , le plan passant par $M_{0}$ et dirigé par les vecteurs $\varphi^{(p)}(t_{0})$ et $\varphi^{(q)}(t_{0})$ 

## Remarques

1. La notion de plan osculateur est une notion intrinsèque à la courbe paramétrée C; il est le même $^{(57)}$ pour tous les arcs paramétrés $C^{1}$ -équivalents à l'arc paramétré $\varphi$ choisi comme représentation paramétrique de la courbe. 

2. Le plan osculateur en $M_0 = \varphi(t_0)$ à la courbe paramétrée $C$ est, d'après la définition 11.15, l'ensemble 

$$
\mathcal {P} = \left\{\mathbf {x} \in \mathbb {R} ^ {3}; \exists (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \mathbf {x} = \varphi (t _ {0}) + \lambda \varphi^ {(p)} (t _ {0}) + \mu \varphi^ {(q)} (t _ {0}) \right\}.
$$

Il admet pour représentation paramétrique 

$$
\varphi : (u, v) \in \mathbb {R} ^ {2} \longmapsto \varphi (t _ {0}) + u \varphi^ {(p)} (t _ {0}) + v \varphi^ {(q)} (t _ {0}) \in \mathbb {R} ^ {3}
$$

En désignant par $(a,b,c)$ les composantes du produit vectoriel des vecteurs $\varphi^{(p)}(t_{0})$ et $\varphi^{(q)}(t_{0})$ et par $(x_{0},y_{0},z_{0})$ les coordonnées du point $M_{0}$ , l'équation cartésienne du plan osculateur en $M_{0}$ est 

$$
a \left(x - x _ {0}\right) + b \left(y - y _ {0}\right) + c \left(z - z _ {0}\right) = 0.
$$

3. Lorsque $M_0 = \varphi(t_0)$ est un point birégulier de la courbe paramétrée $C$ , la famille $\{\varphi'(t_0), \varphi''(t_0)\}$ est libre et $p = 1, q = 2$ . Le plan osculateur à la courbe paramétrée $C$ en $M_0$ est alors le plan passant par $M_0$ et dirigé par les vecteurs $\varphi'(t_0)$ et $\varphi''(t_0)$ . 

## Exemples

1. Déterminons le plan osculateur au point $(2,0,0)$ à la courbe paramétrée C de l'espace dont un paramétrage est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\cos (t) + \cos (3 t), \sin (t) - \sin (3 t), 2 \sin (2 t)).
$$

On a $(2,0,0) = \varphi(0)$ et 

$$
\varphi^ {\prime} (0) = \left( \begin{array}{c} 0 \\ - 2 \\ 4 \end{array} \right) \quad \text { et } \quad \varphi^ {\prime \prime} (0) = \left( \begin{array}{c} - 1 0 \\ 0 \\ 0 \end{array} \right).
$$

Les deux vecteurs $\varphi'(0)$ et $\varphi''(0)$ forment très clairement une famille libre car $\varphi''(0)$ est colinéaire au troisième vecteur de la base canonique de $\mathbb{R}^3$ alors que $\varphi'(0)$ est une combinaison linéaire des deux premiers vecteurs de la base. Le plan osculateur au point $(2,0,0)$ admet pour représentation paramétrique 

$$
(u, v) \in \mathbb {R} ^ {2} \longmapsto (- 1 0 v, - 2 u, 4 u)
$$

et pour équation cartésienne z = -2y. 

On pourra par ailleurs vérifier que $\varphi_1^2(t) + \varphi_2^2(t) + \varphi_3^2(t) = 4$ pour tout $t \in [0, 2\pi]$ , ce qui indique que la courbe paramétrée $C$ appartient à la sphère centrée de centre $(0, 0, 0)$ et de rayon 2. 

On peut avoir recours à MAPLE pour représenter $^{(58)}$ la courbe paramétrée C et son plan osculateur au point de coordonnées (2, 0, 0). 

```txt
> fy:=t->[cos(t)+cos(3*t),sin(t)-sin(3*t),2*sin(2*t)]:
> des1:=spacecurve(fy(t),t=0..2*Pi,scaling=constrained):
> des2:=plot3d(-2*y,x=1..3,y=-1..1):
> des3:=plot3d([2*cos(u)*sin(v),2*sin(u)*sin(v),2*cos(v)], u=0..2*Pi,v=0..Pi):
> des4:=arrow({fy(t0)},{Dn(fy,1,t0),-Dn(fy,2,t0)}):
# des1 : la courbe; des2 : le plan osculateur; des3 : la sphere;
# des4 : les vecteurs directeurs du plan osculateur
> display(des1,des2,des3,des4); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2692dfa4-4c46-4a53-80e4-6ed8e35890a1/7086aaf61a70216a40c3170f05c0201c1a65850415abd12e95adc79652dc56aa.jpg)


2. Déterminons le plan osculateur en chacun de ses points à la courbe paramétrée C de l'espace dont un paramétrage est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\sqrt {3} \cos (t), \cos (t), \sqrt {3} \sin (t))
$$

Pour tout $t \in [0, 2\pi]$ , on a 

$$
\varphi^ {\prime} (t) = \left( \begin{array}{c} - \sqrt {3} \sin (t) \\ - \sin (t) \\ \sqrt {3} \cos (t) \end{array} \right) \quad \text { et } \quad \varphi^ {\prime \prime} (t) = \left( \begin{array}{c} - \sqrt {3} \cos (t) \\ - \cos (t) \\ - \sqrt {3} \sin (t) \end{array} \right).
$$

La courbe est régulière et $p=1$ car les fonctions sinus et cosinus ne s'annulant jamais simultanément, on a $\varphi'(t)\neq0$ pour tout $t\in[0,2\pi]$ . Montrons que la courbe paramétrée $C$ est une courbe birégulière, c'est-à-dire que pour tout $t\in[0,2\pi]$ les vecteurs $\varphi'(t)$ et $\varphi''(t)$ sont libres. Pour cela, on peut montrer que le rang de la famille $\{\varphi'(t),\varphi''(t)\}$ vaut 2 en montrant que l'on peut extraire de la matrice A $\in\mathcal{M}_{3,2}(\mathbb{R})$ formée des vecteurs colonnes $\varphi'(t)$ et $\varphi''(t)$ un déterminant d'ordre 2 non nul $^{(59)}$ ; on a 

$$
\mathrm{A} = \left( \begin{array}{c c} - \sqrt {3} \sin (t) & - \sqrt {3} \cos (t) \\ - \sin (t) & - \cos (t) \\ \sqrt {3} \cos (t) & - \sqrt {3} \sin (t) \end{array} \right) \quad \text {et} \quad \left| \begin{array}{c c} - \sin (t) & - \cos (t) \\ \sqrt {3} \cos (t) & - \sqrt {3} \sin (t) \end{array} \right| = \sqrt {3} \neq 0.
$$

Une autre façon d'établir que pour tout $t \in [0, 2\pi]$ les vecteurs $\varphi'(t)$ et $\varphi''(t)$ sont libres, consiste à calculer le produit vectoriel $\varphi'(t) \wedge \varphi''(t)$ et à montrer que ce vecteur n'est jamais nul; on a 

$$
\varphi^ {\prime} (t) \wedge \varphi^ {\prime \prime} (t) = \left( \begin{array}{c} - \sqrt {3} \sin (t) \\ - \sin (t) \\ \sqrt {3} \cos (t) \end{array} \right) \wedge \left( \begin{array}{c} - \sqrt {3} \cos (t) \\ - \cos (t) \\ - \sqrt {3} \sin (t) \end{array} \right) = \left( \begin{array}{c} \sqrt {3} \\ - 3 \\ 0 \end{array} \right).
$$
On en déduit que $q=2$ et que le plan osculateur à la courbe paramétré $C$ en un point $M=\varphi(t)$ de la courbe paramétrée $C$ est le plan passant par $M$ et dirigé par les vecteurs $\varphi'(t)$ et $\varphi''(t)$ . Il admet pour représentation paramétrique 

$$
(u, v) \in \mathbb {R} ^ {2} \longmapsto \left( \begin{array}{c} - \sqrt {3}   \sin (t)   u - \sqrt {3}   \cos (t)   v \\ - \sin (t)   u - \cos (t)   v \\ \sqrt {3}   \cos (t)   u - \sqrt {3}   \sin (t)   v \end{array} \right)
$$

et pour équation cartésienne 

$$
\sqrt {3} (x - \sqrt {3} \cos (t)) - 3 (y - \cos (t)) = 0.
$$

On peut remarquer que cette équation cartésienne se réécrit $\sqrt{3}y - x = 0$ , ce qui indique que la courbe paramétrée C admet le même plan osculateur en chacun de ses points. 

Comme pour les courbes paramétrées dans le plan, on peut définir la notion de repère local d'une courbe paramétrée C dans l'espace en un point $M_{0}$ . L'espace étant de dimension 3, il faut adjoindre aux deux vecteurs $\varphi^{(p)}(t_{0})$ et $\varphi^{(q)}(t_{0})$ de la définition 11.15, un troisième vecteur qui leur est linéairement indépendant pour obtenir une base de $R^{3}$ . 

DÉFINITION 11.16 (Repère local d'une courbe dans l'espace)
Soient $\varphi \in \mathcal{C}^{\infty}(I, \mathbb{R}^{3})$ un arc paramétré dans l'espace et $C$ la courbe paramétrée qui lui est associée. Soit $t_{0} \in I$ une valeur du paramètre tel que les entiers $p = \min\{j \in \mathbb{N}^{*}; \varphi^{(j)}(t_{0}) \neq \mathbf{0}\},$ $q = \min\{j \in \mathbb{N}^{*}; j > p \text{ et } \{\varphi^{(p)}(t_{0}), \varphi^{(j)}(t_{0})\} \text{ est libre}\} \text{ et }$ $r = \min\{j \in \mathbb{N}^{*}; j > q \text{ et } \{\varphi^{(p)}(t_{0}), \varphi^{(q)}(t_{0}), \varphi^{(j)}(t_{0})\} \text{ est libre}\}$ soient définis. On appelle repère local au point $M_{0} = \varphi(t_{0})$ de la courbe paramétrée $C$ , le repère d'origine $M_{0}$ dont les vecteurs de la base sont $\varphi^{(p)}(t_{0})$ , $\varphi^{(q)}(t_{0})$ et $\varphi^{(r)}(t_{0})$ . 

## Remarques

1. Le repère local en un point d'une courbe paramétrée dans l'espace est formé des deux vecteurs définissant le plan osculateur, voir la définition 11.15, et d'un troisième vecteur qui n'appartient pas au plan osculateur. Ce troisième vecteur n'est pas nécessairement normal au plan osculateur. 

2. La famille $\{\varphi^{(p)}(t_0),\varphi^{(q)}(t_0),\varphi^{(j)}(t_0)\}$ est libre si et seulement si le déterminant $\det (\varphi^{(p)}(t_0),\varphi^{(q)}(t_0),\varphi^{(j)}(t_0))$ est non nul. Dans ce cas les deux vecteurs $\varphi^{(p)}(t_0)$ et $\varphi^{(q)}(t_0)$ sont également libres. 

## Exemples

1. Déterminons le repère local au point $(2,0,0)$ de la courbe paramétrée $C$ de l'espace dont un paramétrage est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\cos (t) + \cos (3 t), \sin (t) - \sin (3 t), 2 \sin (2 t)).
$$

On a $(2,0,0) = \varphi(0)$ et 

$$
\varphi^ {\prime} (0) = \left( \begin{array}{c} 0 \\ - 2 \\ 4 \end{array} \right), \quad \varphi^ {\prime \prime} (0) = \left( \begin{array}{c} - 1 0 \\ 0 \\ 0 \end{array} \right) \quad \text {et} \quad \varphi^ {\prime \prime \prime} (0) = \left( \begin{array}{c} 0 \\ 2 6 \\ - 1 6 \end{array} \right).
$$

Le déterminant de la matrice dont les vecteurs colonnes sont $\varphi'(0)$ , $\varphi''(0)$ et $\varphi'''(0)$ vaut $-720$ . Puisqu'il est non nul, les trois vecteurs $\varphi'(0)$ , $\varphi''(0)$ et $\varphi'''(0)$ sont libres. On a donc $p = 1$ , $q = 2$ , $r = 3$ . 

2. Déterminons à présent le repère local au point $(0,0,2)$ de cette même courbe paramétrée C. On a $(0,0,2)=\varphi(\frac{1}{4}\pi)$ et 

$$
\varphi^ {\prime} (\frac {1}{4} \pi) = \left( \begin{array}{c} - 2 \sqrt {2} \\ 2 \sqrt {2} \\ 0 \end{array} \right), \quad \varphi^ {\prime \prime} (\frac {1}{4} \pi) = \left( \begin{array}{c} 4 \sqrt {2} \\ 4 \sqrt {2} \\ - 8 \end{array} \right) \quad \text {et} \quad \varphi^ {\prime \prime \prime} (\frac {1}{4} \pi) = \left( \begin{array}{c} 1 4 \sqrt {2} \\ - 1 4 \sqrt {2} \\ 0 \end{array} \right).
$$

Le déterminant de la matrice dont les vecteurs colonnes sont $\varphi'(\frac{1}{4}\pi)$ , $\varphi''(\frac{1}{4}\pi)$ et $\varphi'''(\frac{1}{4}\pi)$ vaut 

$$
\left| \begin{array}{c c c} - 2   \sqrt {2} & 4   \sqrt {2} & 1 4   \sqrt {2} \\ 2   \sqrt {2} & 4   \sqrt {2} & - 1 4   \sqrt {2} \\ 0 & - 8 & 0 \end{array} \right| = 8 \left| \begin{array}{c c} - 2   \sqrt {2} & 1 4   \sqrt {2} \\ 2   \sqrt {2} & - 1 4   \sqrt {2} \end{array} \right| = 0.
$$

Puisque ce déterminant est nul, les trois vecteurs $\varphi'(\frac{1}{4}\pi)$ , $\varphi''(\frac{1}{4}\pi)$ et $\varphi'''(\frac{1}{4}\pi)$ sont liés. On peut facilement voir que le déterminant d'ordre 2 extrait de ce déterminant en conservant les deux premières lignes et deux premières colonnes vaut -32, ce qui indique que le rang de la famille $\{\varphi'(\frac{1}{4}\pi),\varphi''(\frac{1}{4}\pi)\}$ vaut 2 et par conséquent que les vecteurs $\varphi'(\frac{1}{4}\pi)$ et $\varphi''(\frac{1}{4}\pi)$ forment une famille libre. On a $\varphi^{(4)}(\frac{1}{4}\pi)=(-40\sqrt{2},-40\sqrt{2},32)$ et le déterminant de la matrice dont les vecteurs colonnes sont $\varphi'(\frac{1}{4}\pi)$ , $\varphi''(\frac{1}{4}\pi)$ et $\varphi^{(4)}(\frac{1}{4}\pi)$ vaut 

$$
\left| \begin{array}{c c c} - 2 \sqrt {2} & 4 \sqrt {2} & - 4 0 \sqrt {2} \\ 2 \sqrt {2} & 4 \sqrt {2} & - 4 0 \sqrt {2} \\ 0 & - 8 & 3 2 \end{array} \right| = 2 5 6 \left| \begin{array}{c c c} - 1 & 2 & - 5 \\ 1 & 2 & - 5 \\ 0 & - 1 & 1 \end{array} \right|.
$$

En remplaçant la première ligne par la première ligne à laquelle on a retranché la seconde, puis en développant le déterminant selon cette nouvelle première ligne, on établit qu'il vaut 1536. Puisqu'il est non nul, les trois vecteurs $\varphi'(\frac{1}{4}\pi)$ , $\varphi''(\frac{1}{4}\pi)$ et $\varphi^{(4)}(\frac{1}{4}\pi)$ sont libres On a donc $p=1$ , $q=2$ , $r=4$ . 

On peut avoir recours à MAPLE pour représenter $^{(60)}$ la courbe paramétrée C ainsi que les repères locaux à cette courbe aux points de coordonnées (2, 0, 0) et (0, 0, 2). 

```txt
> fy:=t->[cos(t)+cos(3*t),sin(t)-sin(3*t),2*sin(2*t)]:
> des1:=spacecurve(fy(t),t=0..2*Pi,scaling=constrained):
> t:=0: des2:=arrow({fy(t)},{Dn(fy,1,t),Dn(fy,2,t),Dn(fy,3,t)}):
> t:=Pi/4: des3:=arrow({fy(t)},{Dn(fy,1,t),Dn(fy,2,t),Dn(fy,4,t)}):
> display(des1,des2,des3); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/c76cadc400026a94072d4748502cc5c9afea0040e80c00e2b25d6d3ead493ba5.jpg)


La formule de Taylor-Young appliquée à l'arc paramétré $\varphi$ au voisinage de la valeur $t_0$ du paramètre permet, comme pour les courbes paramétrées dans le plan, de préciser l'allure de la courbe paramétrée $C$ au voisinage du point $M_0 = \varphi(t_0)$ et d'effectuer une classification des points de la courbe. Nous ne détaillons pas cet aspect. 

## Courbes planes dans l'espace

L'étude et la représentation d'une courbe paramétrée dans l'espace peuvent être notablement simplifiées si cette courbe appartient à une surface connue. Par exemple, il est beaucoup plus facile de tracer l'hélice circulaire dont un paramétrage est 

$$
\varphi : t \in \mathbb {R} \longmapsto \left(| a | \cos (t), a \sin (t), b t\right) \quad (a, b \in \mathbb {R} ^ {*})
$$

lorsque l'on a remarqué que $\varphi_{1}^{2}(t) + \varphi_{2}^{2}(t) = a^{2}$ , ce qui établit que cette courbe paramétrée est portée par le cylindre d'axe $(0, \mathbf{k})$ et de rayon $a$ , voir la figure 12. 

PROPOSITION 11.8 Soit C une courbe paramétrée birégulière de l'espace dont un paramétrage est $\varphi \in \mathcal{C}^2 (I,\mathbb{R}^3)$ . La courbe $C$ est une courbe plane si et seulement si $\exists t_0\in I\quad \forall t\in I\quad \mathrm{Vect}\{\varphi '(t),\varphi ''(t)\} = \mathrm{Vect}\{\varphi '(t_0),\varphi ''(t_0)\}$ (9) où $\mathrm{Vect}\{\varphi '(t),\varphi ''(t)\}$ désigne l'espace vectoriel engendré par les vecteurs $\varphi '(t)$ et $\varphi ''(t)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/56bfdcabd72ecf762fe7e171864fea2e28bbd01ce121b26bd023a3f6836bb590.jpg)



Fig. 12 Hélice circulaire tracée sur un cylindre.


Un cas particulièrement important en pratique est celui où la courbe paramétrée appartient à un plan; on qualifie une telle courbe de courbe plane. La proposition suivante donne une caractérisation des courbes planes birégulières à l'aide du plan osculateur $^{(61)}$ . Elle indique qu'une courbe paramétrée birégulière est plane si et seulement si le plan osculateur est le même $^{(62)}$ en tout point de la courbe. La courbe est alors contenue dans ce plan osculateur. 

Démonstration $\triangleq$ Montrons que si la condition (9) est satisfaite alors la courbe paramétrée $C$ est contenue dans le plan osculateur (il s'agira donc d'une courbe plane). Comme la courbe paramétrée $C$ est birégulière, le plan osculateur à la courbe paramétrée $C$ en un point $M_0 = \varphi(t_0)$ , où $t_0$ est fixé dans $I$ , est l'ensemble, voir la définition 11.15, 

$$
\mathcal {P} = \left\{\mathbf {x} \in \mathbb {R} ^ {3}; \exists (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \mathbf {x} = \varphi (t _ {0}) + \lambda \varphi^ {\prime} (t _ {0}) + \mu \varphi^ {\prime \prime} (t _ {0}) \right\}.
$$

Pour montrer que la courbe paramétrée C qui est l'ensemble $\{\varphi(t) \in \mathbb{R}^{3} ; t \in I\}$ est contenue dans le plan osculateur P, nous allons montrer que 

$$
\forall t \in I \qquad \exists (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \varphi (t) = \varphi (t _ {0}) + \lambda \varphi^ {\prime} (t _ {0}) + \mu \varphi^ {\prime \prime} (t _ {0}).\tag{10}
$$

La condition (9) implique que pour tout $t \in I$ , $\varphi'(t) \in \mathrm{Vect}\{\varphi'(t_0), \varphi''(t_0)\}$ ce qui signifie qu'il existe deux réels $\omega_t$ et $\sigma_t$ tels que 

$$
\varphi^ {\prime} (t) = \omega_ {t} \varphi^ {\prime} (t _ {0}) + \sigma_ {t} \varphi^ {\prime \prime} (t _ {0}).\tag{11}
$$

Commençons par étudier la régularité des applications $\Omega: t \in I \mapsto \omega_t \in \mathbb{R}$ et $\Sigma: t \in I \mapsto \sigma_t \in \mathbb{R}$ et montrons qu'elles sont de classe $\mathcal{C}^1$ . Désignons par w un vecteur orthogonal à $\varphi''(t_0)$ mais non orthogonal à $\varphi'(t_0)$ (un tel vecteur existe car le point $t_0$ étant birégulier, les vecteurs $\varphi'(t_0)$ et $\varphi''(t_0)$ ne sont pas colinéaires). Pour tout $t \in I$ , le produit scalaire de $\varphi'(t)$ avec w vaut, compte tenu de la relation (11), 

$$
\varphi^ {\prime} (t) \cdot \mathbf {w} = \omega_ {t}   \varphi^ {\prime} (t _ {0}) \cdot \mathbf {w} + \sigma_ {t}   \underbrace {\varphi^ {\prime \prime} (t _ {0}) \cdot \mathbf {w}} _ {= 0} = \omega_ {t}   \varphi^ {\prime} (t _ {0}) \cdot \mathbf {w}.
$$

On en déduit que 

$$
\forall t \in I \quad \Omega (t) = \frac {\varphi^ {\prime} (t) \cdot \mathbf {w}}{\varphi^ {\prime} (t _ {0}) \cdot \mathbf {w}},
$$

ce qui implique, puisque l'application $\varphi$ est de classe $\mathcal{C}^2$ sur $I$ , que l'application $\Omega$ est de classe $\mathcal{C}^1$ sur $I$ . En considérant un vecteur w qui cette fois-ci est orthogonal à $\varphi'(t_0)$ mais non orthogonal à $\varphi''(t_0)$ , on montre de la même manière que l'application $\Sigma$ est de classe $\mathcal{C}^1$ sur $I$ . 

Pour tout $t \in I$ , on a $^{(63)}$ $\varphi(t) = \varphi(t_0) + \int_{t_0}^t \varphi'(s)$ ds et en utilisant la relation (11), on obtient 

$$
\varphi (t) = \varphi (t _ {0}) + \left(\int_ {t _ {0}} ^ {t} \Omega (s) \mathrm{d} s\right) \varphi^ {\prime} (t _ {0}) + \left(\int_ {t _ {0}} ^ {t} \Sigma (s) \mathrm{d} s\right) \varphi^ {\prime \prime} (t _ {0}).
$$

Notons que comme les applications $\Omega$ et $\Sigma$ sont de classe $\mathcal{C}^1$ sur $I$ , elles sont Riemann-intégrables sur $[t_0, t]$ pour tout $t \in I$ et par conséquent les deux intégrales $\lambda = \int_{t_0}^{t} \Omega(s) \, \mathrm{d}s$ et $\mu = \int_{t_0}^{t} \Sigma(s) \, \mathrm{d}s$ existent. La relation (10) est établie et on peut conclure que la courbe paramétrée $C$ est contenue dans le plan osculateur $\mathcal{P}$ . 

$\triangleright$ Réciproquement, montrons que si une courbe plane $C$ dont un paramétrage est $\varphi \in \mathcal{C}^2(I, \mathbb{R}^3)$ est une courbe birégulière alors la condition (9) est satisfaite. Par hypothèse, la courbe paramétrée $C$ étant plane, elle appartient à un plan de $\mathbb{R}^3$ que nous noterons $\mathcal{P}_C$ . Soit $t \in I$ ; comme $\varphi$ est dérivable en $t$ , on a $^{(64)}$ 

$$
\varphi^ {\prime} (t) = \lim _ {h \to 0} \frac {\varphi (t + h) - \varphi (t)}{h}
$$

et par conséquent en considérant des valeurs de $h$ de la forme $h = \frac{1}{n}$ , où $n \in \mathbb{N}^*$ , on obtient 

$$
\lim _ {n \rightarrow + \infty} n \left(\varphi (t + \frac {1}{n}) - \varphi (t)\right) = \varphi^ {\prime} (t).
$$

Puisque la courbe C est incluse dans le plan $P_{C}$ , pour tout $n \in N^{*}$ tel que $t + \frac{1}{n} \in I$ , on a $\varphi(t + \frac{1}{n}) \in \mathcal{P}_{C}$ et par conséquent $n(\varphi(t + \frac{1}{n}) - \varphi(t)) \in \mathcal{P}_{C}$ . Le plan $P_{C}$ étant un sous-ensemble fermé de l'espace $R^{3}$ , toute limite d'une suite d'éléments de $P_{C}$ appartient $^{(65)}$ à $P_{C}$ ; on a donc $\varphi'(t) \in P_{C}$ . 

En effectuant un raisonnement analogue à partir de la relation 

$$
\varphi^ {\prime \prime} (t) = \lim _ {h \to 0} \frac {\varphi^ {\prime} (t + h) - \varphi^ {\prime} (t)}{h},
$$

on montre que $\varphi''(t)$ appartient lui aussi à $\mathcal{P}_C$ . Par ailleurs, comme la courbe paramétrée $C$ est birégulière, les vecteurs $\varphi'(t)$ et $\varphi''(t)$ sont libres et engendrent un sous-espace vectoriel de dimension 2 dans $\mathbb{R}^3$ . On en conclut que 

$$
\forall t \in I \quad \mathrm{Vect} \{\varphi^ {\prime} (t), \varphi^ {\prime \prime} (t) \} = \mathcal {P} _ {C}.
$$

En désignant par $t_{0}$ un élément de $I$ , on obtient 

$$
\forall t \in I \quad \operatorname{Vect} \{\varphi^ {\prime} (t), \varphi^ {\prime \prime} (t) \} = \operatorname{Vect} \{\varphi^ {\prime} (t _ {0}), \varphi^ {\prime \prime} (t _ {0}) \}
$$

ce qui prouve l'assertion (9). 

□ 

## Exemples

1. Montrons que la courbe paramétrée $C$ de l'espace dont un paramétrage est 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\sqrt {3} \cos (t), \cos (t), \sqrt {3} \sin (t))
$$

est une courbe plane. Nous avons établi p. 774 que cette courbe était birégulière et que pour tout $t \in [0, 2\pi]$ , on a 

$$
\varphi^ {\prime} (t) = \left( \begin{array}{c} - \sqrt {3} \sin (t) \\ - \sin (t) \\ \sqrt {3} \cos (t) \end{array} \right) \quad \text {et} \quad \varphi^ {\prime \prime} (t) = \left( \begin{array}{c} - \sqrt {3} \cos (t) \\ - \cos (t) \\ - \sqrt {3} \sin (t) \end{array} \right).
$$

D'après la proposition 11.8, pour montrer que la courbe $C$ est plane, on va montrer que 

$$
\forall t \in [ 0, 2 \pi ] \qquad \operatorname{Vect} \{\varphi^ {\prime} (t), \varphi^ {\prime \prime} (t) \} = \operatorname{Vect} \{\varphi^ {\prime} (0), \varphi^ {\prime \prime} (0) \}.
$$

Soient $t \in [0, \pi]$ et $\mathbf{u}$ un vecteur de l'espace vectoriel $\operatorname{Vect}\{\varphi'(t), \varphi''(t)\}$ engendré par $\varphi'(t)$ et $\varphi''(t)$ ; il existe $(\lambda, \mu) \in \mathbb{R}^2$ tel que 

$$
\begin{array}{r l} & {\mathbf {u} = \lambda \varphi^ {\prime} (t) + \mu \varphi^ {\prime \prime} (t) = \left( \begin{array}{c} - \lambda \sqrt {3} \sin (t) - \mu \sqrt {3} \cos (t) \\ - \lambda \sin (t) - \mu \cos (t) \\ \lambda \sqrt {3} \cos (t) - \mu \sqrt {3} \sin (t) \end{array} \right)} \\ & {\quad = (\lambda \cos (t) - \mu \sin (t)) \left( \begin{array}{c} 0 \\ 0 \\ \sqrt {3} \end{array} \right) + (\lambda \sin (t) + \mu \cos (t)) \left( \begin{array}{c} - \sqrt {3} \\ - 1 \\ 0 \end{array} \right)} \\ & {\quad = (\lambda \cos (t) - \mu \sin (t)) \varphi^ {\prime} (0) + (\lambda \sin (t) + \mu \cos (t)) \varphi^ {\prime \prime} (0).} \end{array}
$$

Le vecteur u s'exprimant comme combinaison linéaire des vecteurs $\varphi'(0)$ et $\varphi''(0)$ , il appartient à l'espace vectoriel $\operatorname{Vect}\{\varphi'(0),\varphi''(0)\}$ . On en déduit que pour tout $t\in[0,2\pi]$ , on a $\operatorname{Vect}\{\varphi'(t),\varphi''(t)\}\subset\operatorname{Vect}\{\varphi'(0),\varphi''(0)\}$ . L'égalité de ces deux espaces vectoriels découle du fait qu'ils sont tous les deux de dimension 2. La courbe paramétrée $C$ est donc une courbe plane contenue dans le plan passant par le point de coordonnées $\varphi(0)=(\sqrt{3},1,0)$ et dirigé par les vecteurs $\varphi'(0)=(0,0,\sqrt{3})$ et $\varphi''(0)=(-\sqrt{3},-1,0)$ . 

On peut noter que, pour tout $t \in [0, 2\pi]$ , on a 

$$
\varphi (t) = \left(\sqrt {3} \cos (t), \quad \cos (t), \quad \sqrt {3} \sin (t)\right)
$$

ce qui indique que la courbe paramétrée C est une ellipse $^{(66)}$ dans le plan d'équation $y = x/\sqrt{3}$ . 

2. Montrons que quels que soient $A = (a_0, a_1, a_2) \in \mathbb{R}^3$ , $\mathbf{u} = (b_0, b_1, b_2) \in \mathbb{R}^3$ et $\mathbf{v} = (c_0, c_1, c_2) \in \mathbb{R}^3$ non nuls, la courbe paramétrée dont un paramétrage est 

$$
\varphi : t \in [ 0, 1 ] \longmapsto \left( \begin{array}{c} a _ {0} + b _ {0} t + c _ {0} t ^ {2} \\ a _ {1} + b _ {1} t + c _ {1} t ^ {2} \\ a _ {2} + b _ {2} t + c _ {2} t ^ {2} \end{array} \right)
$$

est une courbe plane. Pour $t \in [0,1]$ , le plan osculateur à la courbe paramétrée en $M = \varphi(t)$ est dirigé par les vecteurs 

$$
\varphi^ {\prime} (t) = \left( \begin{array}{c} b _ {0} + 2 c _ {0} t \\ b _ {1} + 2 c _ {1} t \\ b _ {2} + 2 c _ {2} t \end{array} \right) \quad \text { et } \quad \varphi^ {\prime \prime} (t) = \left( \begin{array}{c} 2 c _ {0} \\ 2 c _ {1} \\ 2 c _ {2} \end{array} \right).
$$

Puisque $\varphi'(t) = \mathbf{u} + 2t\mathbf{v}$ et que $\varphi''(t) = 2\mathbf{v}$ , on a 

$$
\forall t \in [ 0, 1 ] \quad \operatorname{Vect} \{\varphi^ {\prime} (t), \varphi^ {\prime \prime} (t) \} = \operatorname{Vect} \{\mathbf {u}, \mathbf {v} \} = \operatorname{Vect} \{\varphi^ {\prime} (0), \varphi^ {\prime \prime} (0) \}.
$$

On déduit de la proposition 11.8 que la courbe est plane. 

Remarque Les courbes planes interviennent dans la description de nombreux phénomènes physiques. Citons à titre d'exemple : 

- la première loi de Kepler $^{(67)}$ affirme que les planètes décrivent une courbe plane qui est une ellipse dont le soleil occupe un des foyers; 

- un fil pesant flexible infiniment mince homogène inéxtensible suspendu entre deux points et placé dans un champ de pesanteur uniforme décrit une courbe plane appelée chaînette ; 

- les lignes de champ du champ magnétique créé par deux fils parallèles parcourus par un courant de même intensité et de même sens sont des courbes planes, contenues dans des plans orthogonaux aux fils, appelées ovales de Cassini, voir p. 719. 

## Projection d'une courbe paramétrée sur un plan

Nous avons vu dans la partie précédente comment établir qu'une courbe paramétrée est une courbe plane. Lorsqu'une courbe de $R^{3}$ n'est pas plane, il peut être intéressant pour son étude de la projeter sur certains plans choisis de manière idoine. Nous allons voir dans cette partie comment obtenir une représentation paramétrique du projeté d'une courbe paramétrée sur un plan donné. 

Soient $C$ une courbe paramétrée de $\mathbb{R}^3$ et $\mathcal{P}$ un plan de $\mathbb{R}^3$ dont l'équation cartésienne est $ax + by + cz = d$ . Un vecteur normal au plan $\mathcal{P}$ est le vecteur $\mathbf{n} = (a, b, c)$ . Considérons un point $M$ de la courbe paramétrée $C$ de coordonnées $(x_0, y_0, z_0)$ et notons $(x_1, y_1, z_1)$ les coordonnées du projeté orthogonal $P$ du point $M$ sur le plan $\mathcal{P}$ , voir la figure 13. Le point $P$ est caractérisé par le fait que le vecteur $\overrightarrow{MP}$ est colinéaire au vecteur $\mathbf{n}$ (i.e. il existe $\lambda \in \mathbb{R}$ tel que $\overrightarrow{MP} = \lambda \mathbf{n}$ ) et par le fait que le point $P$ appartient au plan $\mathcal{P}$ . Ces deux conditions impliquent que les coordonnées de $P$ vérifient : 

$$
\left\{ \begin{array}{l l} x _ {1} - x _ {0} = \lambda a \\ y _ {1} - y _ {0} = \lambda b & \text { et } \quad a x _ {1} + b y _ {1} + c z _ {1} = d. \\ z _ {1} - z _ {0} = \lambda c \end{array} \right.
$$

On en déduit que le réel $\lambda$ est donné par $\lambda = d - (ax_0 + by_0 + cz_0)$ et on a 

$$
\left\{ \begin{array}{l} x _ {1} = x _ {0} + \lambda a \\ y _ {1} = y _ {0} + \lambda b \\ z _ {1} = z _ {0} + \lambda c \end{array} \right..\tag{12}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/4fa88895be2342752d8edf50651a32caf7d6ee4b2d99e26f560d138b2e0d393f.jpg)



Fig. 13 Projection d'un point sur un plan.


On obtient le projeté de la courbe paramétrée C sur le plan P en projetant chacun de ses points. Si $\varphi: t \in I \mapsto (\varphi_{1}(t), \varphi_{2}(t), \varphi_{3}(t))$ est un paramétrage de la courbe paramétrée C alors, d'après les relations (12), le projeté de la courbe paramétrée C sur le plan P est la courbe paramétrée dont un paramétrage est 

$$
\psi : t \in I \longmapsto (\psi_ {1} (t), \psi_ {2} (t), \psi_ {3} (t))
$$

$$
\text { où } \quad \left\{ \begin{array}{l} \psi_ {1} (t) = \varphi_ {1} (t) + a   \lambda (t) \\ \psi_ {2} (t) = \varphi_ {2} (t) + b   \lambda (t) \\ \psi_ {3} (t) = \varphi_ {3} (t) + c   \lambda (t) \end{array} \right. \quad \text { avec } \quad \lambda (t) = d - \big (a \varphi_ {1} (t) + b \varphi_ {1} (t) + c \varphi_ {1} (t) \big).
$$

On notera que ces relations indiquent que le projeté d'une courbe paramétrée de classe $C^{k}$ sur un plan est une courbe paramétrée plane de classe $C^{k}$ . En pratique, plutôt que de retenir ces formules, il est préférable de refaire le raisonnement ayant permis de les établir dans chaque cas particulier rencontré. 

## Exemples

1. Déterminons le projeté orthogonal dans le plan d'équation $z = 0$ de la spirale dont une représentation paramétrique est 

$$
\varphi : t \in \mathbb {R} \longmapsto (\cos (t), \sin (t), t) \in \mathbb {R} ^ {3}.
$$

Un vecteur normal au plan d'équation z = 0 est le vecteur $\mathbf{n} = (0, 0, 1)$ . On a donc c = 1, a = b = d = 0. On en déduit que le projeté orthogonal de la spirale sur le plan d'équation z = 0 est la courbe paramétrée dont une représentation paramétrique est 

$$
\psi : t \in \mathbb {R} \longmapsto (\cos (t), \sin (t), 0) \in \mathbb {R} ^ {3}.
$$

Il s'agit d'un cercle centré en $(0,0,0)$ et de rayon 1. 

2. Intéressons-nous à présent à la projection de cette même spirale sur le plan $\mathcal{P}$ d'équation $x + y + z = 1$ . Un vecteur normal au plan $\mathcal{P}$ est le vecteur $\mathbf{n} = (1,1,1)$ . Désignons par $\psi : t \in \mathbb{R} \mapsto (\psi_1(t), \psi_2(t), \psi_3(t)) \in \mathbb{R}^3$ un paramétrage du projeté de la spirale sur le plan $\mathcal{P}$ . Pour tout $t \in \mathbb{R}$ , le projeté du point $M = \varphi(t) = (\cos(t), \sin(t), t)$ est le point $P = \psi(t)$ de $\mathcal{P}$ tel que le vecteur $\overrightarrow{MP}$ est colinéaire à $\mathbf{n}$ . Déterminer ce point revient à trouver $\lambda \in \mathbb{R}$ et $(\psi_1(t), \psi_2(t), \psi_3(t)) \in \mathbb{R}^3$ tels que 

$$
\left\{ \begin{array}{l} \psi_ {1} (t) = \cos (t) + \lambda \\ \psi_ {2} (t) = \sin (t) + \lambda \\ \psi_ {3} (t) = t + \lambda \end{array} \right. \quad \text {et} \quad \psi_ {1} (t) + \psi_ {2} (t) + \psi_ {3} (t) = 1.
$$

On obtient $\lambda = \frac{1}{3}(1 - \cos(t) - \sin(t) - t)$ , ce qui donne pour paramétrage du projeté de la spirale sur le plan d'équation $x + y + z = 1$ : 

$$
\psi : t \in \mathbb {R} \longmapsto \frac {1}{3} \left( \begin{array}{c} 1 + 2 \cos (t) - \sin (t) - t \\ 1 - \cos (t) + 2 \sin (t) - t \\ 1 - \cos (t) - \sin (t) + 2 t \end{array} \right) \in \mathbb {R} ^ {3}.
$$

On peut représenter graphiquement la spirale et son projeté dans le plan P avec MAPLE. 

```txt
> des1:=spacecurve([cos(t),sin(t),t],t=0..3*Pi):
> des2:=spacecurve([cos(t),sin(t),0],t=0..3*Pi):
> des3:=plot3d(1-x-y,x=-4..1,y=-4..1,transparency=0.5):
> des4:=spacecurve([(1+2*cos(t)-sin(t)-t)/3,(1-cos(t)+2*sin(t)-t)/3,(1-cos(t)-sin(t)+2*t)/3],t=0..3*Pi):
> display3d({des1,des2,des3,des4}); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/cdaab7da353f759cc90d017ec0cdf9a6e1871c192af39a3f0c4785f24aecca87.jpg)


Représentation paramétrique d'une courbe plane dans un système de coordonnées adapté 

Une courbe dans l'espace, même plane, n'est pas toujours simple à visualiser sans logiciel de visualisation graphique (considérer l'exemple précédent où la spirale est projetée sur le plan d'équation $x + y + z = 1$ ). En pratique, étant donné une courbe paramétrée plane, il peut être intéressant d'en obtenir une représentation paramétrique dans un système de coordonnées adapté au plan contenant la courbe. La méthode pour obtenir une telle représentation paramétrique consiste dans un premier temps à déterminer une base orthogonale de $R^{3}$ dans laquelle le plan P a pour équation Z = 0. On procède pour cela de la manière suivante. 

Considérons un plan $\mathcal{P}$ d'équation $ax + by + cz = d$ dans le repère canonique $(O; \mathbf{i}, \mathbf{j}, \mathbf{k})$ de $\mathbb{R}^3$ avec $^{(68)}$ $(a, b, c, d) \in \mathbb{R}^4$ , $a^2 + b^2 + c^2 = 1$ et $c \geqslant 0$ . On construit une base orthogonale $\{\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3\}$ dans laquelle le plan $\mathcal{P}$ aura pour équation $Z = 0$ en choisissant $\mathbf{e}_3 = \mathbf{n} = (a, b, c)$ , voir la figure 14. Le vecteur $\mathbf{e}_3$ est donc un vecteur normal au plan $\mathcal{P}$ de norme euclidienne égale à 1. On choisit ensuite $\mathbf{e}_1$ et $\mathbf{e}_2$ de sorte que $\mathbf{e}_1$ et $\mathbf{e}_2$ soient orthogonaux à $\mathbf{e}_3$ et orthogonaux entre eux. On peut choisir par exemple 

$$
\mathbf {e} _ {2} = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left( \begin{array}{c} - b \\ a \\ 0 \end{array} \right) \quad \text {puis} \quad \mathbf {e} _ {1} = \mathbf {e} _ {2} \wedge \mathbf {e} _ {3} = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left( \begin{array}{c} a c \\ b c \\ - a ^ {2} - b ^ {2} \end{array} \right).
$$

Par construction, dans le repère orthonormé direct $(\Omega; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ où $\Omega$ est un point quelconque du plan $\mathcal{P}$ de coordonnées $(x_{\Omega}, y_{\Omega}, z_{\Omega})$ choisi pour origine, le plan $\mathcal{P}$ a pour équation $Z = 0$ . 

Considérons une courbe paramétrée C, contenue dans le plan P, dont un paramétrage dans le repère canonique $(0;\mathbf{i},\mathbf{j},\mathbf{k})$ est $\varphi:t\in I\mapsto(\varphi_{1}(t),\varphi_{2}(t),\varphi_{3}(t))$ et déterminons un paramétrage de cette courbe dans le repère $(\Omega;\mathbf{e}_{1},\mathbf{e}_{2},\mathbf{e}_{3})$ où $\Omega=\varphi(t_{0})$ (avec $t_{0}\in I$ ) est un point de la courbe paramétrée C. 

Soit $M$ un point de la courbe paramétrée $C$ dont les coordonnées dans le repère $(O; \mathbf{i}, \mathbf{j}, \mathbf{k})$ sont $(x, y, z)$ et dont les coordonnées dans le repère $(\Omega; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ sont $(X, Y, Z)$ , voir la figure 14. On a $\overrightarrow{OM} = \overrightarrow{OM} + \overrightarrow{\Omega M}$ , c'est-à-dire 

$$
x \mathbf {i} + y \mathbf {j} + z \mathbf {k} = \overrightarrow {O \Omega} + X \mathbf {e} _ {1} + Y \mathbf {e} _ {2} + Z \mathbf {e} _ {3}.
$$

Dans la base canonique (i, j, k), cette égalité s'écrit 

$$
\left( \begin{array}{c} x \\ y \\ z \end{array} \right) = \left( \begin{array}{c} \varphi_ {1} (t _ {0}) \\ \varphi_ {2} (t _ {0}) \\ \varphi_ {3} (t _ {0}) \end{array} \right) + X \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left( \begin{array}{c} a c \\ b c \\ - a ^ {2} - b ^ {2} \end{array} \right) + Y \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left( \begin{array}{c} - b \\ a \\ 0 \end{array} \right) + Z \left( \begin{array}{c} a \\ b \\ c \end{array} \right).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/a401389179e6dc01907d5560e758db84f6f89446552c2793a53d59fea69a2c44.jpg)



Fig. 14 Dans le repère $(\Omega; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ , le plan $\mathcal{P}$ a pour équation $Z = 0$ .


On dispose donc de l'expression des coordonnées $(x,y,z)$ en fonction de $(X,Y,Z)$ . Cette relation permet également d'exprimer les coordonnées $(X,Y,Z)$ en fonction de $(x,y,z)$ en résolvant le système linéaire associé. On obtient $^{(69)}$ , compte tenu du fait que $a^{2}+b^{2}+c^{2}=1$ et que le point M appartient au plan P : 

$$
\left\{ \begin{array}{l} X = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left(a c (x - \varphi_ {1} (t _ {0})) + b c (y - \varphi_ {2} (t _ {0})) - (a ^ {2} + b ^ {2}) (z - \varphi_ {3} (t))\right) \\ Y = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left(- b (x - \varphi_ {1} (t _ {0})) + a (y - \varphi_ {2} (t _ {0}))\right) \\ Z = 0 \end{array} \right.
$$

On en conclut que la courbe paramétrée C admet pour paramétrage dans le repère $(\Omega; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ 

$$
\psi : t \in I \longmapsto (X (t), Y (t), 0) \in \mathbb {R} ^ {3}\tag{13}
$$

$$
\text {où} \left\{ \begin{array}{l l} X (t) = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left(a c (\varphi_ {1} (t) - \varphi_ {1} (t _ {0})) + b c (\varphi_ {2} (t) - \varphi_ {2} (t _ {0})) \right. \\ \left. - (a ^ {2} + b ^ {2}) (\varphi_ {3} (t) - \varphi_ {3} (t))\right) \\ Y (t) = \frac {1}{\sqrt {a ^ {2} + b ^ {2}}} \left(- b (\varphi_ {1} (t) - \varphi_ {1} (t _ {0})) + a (\varphi_ {2} (t) - \varphi_ {2} (t _ {0}))\right) \end{array} \right.
$$

Exemple Reprenons l'étude de la projection orthogonale sur le plan P d'équation $x + y + z = 1$ de la spirale effectuée p. 784. Dans le repère canonique $(O; i, j, k)$ , un paramétrage du projeté de la spirale est, 

$$
\varphi : t \in \mathbb {R} \longmapsto \frac {1}{3} \left( \begin{array}{c} 1 + 2 \cos (t) - \sin (t) - t \\ 1 - \cos (t) + 2 \sin (t) - t \\ 1 - \cos (t) - \sin (t) + 2 t \end{array} \right) \in \mathbb {R} ^ {3}.
$$

Déterminons un paramétrage du projeté de la spirale dans un repère local au plan P. On a $a = b = c = 1/\sqrt{3}$ . Choissons pour origine le point $\Omega = \varphi(3\pi) = (-\frac{1}{3} - \pi, \frac{2}{3} - \pi, \frac{2}{3} + 2\pi)$ et pour vecteurs de la base du repère du plan P les vecteurs 

$$
\mathbf {e} _ {3} = \frac {1}{\sqrt {3}} \left( \begin{array}{c} 1 \\ 1 \\ 1 \end{array} \right), \quad \mathbf {e} _ {2} = \frac {1}{\sqrt {2}} \left( \begin{array}{c} - 1 \\ 1 \\ 0 \end{array} \right) \quad \text {et} \quad \mathbf {e} _ {1} = \mathbf {e} _ {2} \wedge \mathbf {e} _ {3} = \frac {1}{\sqrt {6}} \left( \begin{array}{c} 1 \\ 1 \\ - 2 \end{array} \right).
$$

Un paramétrage du projeté de la spirale dans le repère $(\Omega; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ est donné d'après (13) par 

$$
\psi : t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \frac {1}{\sqrt {6}} (\sin (t) + \cos (t) + 1 - 2 t + 6 \pi) \\ \frac {1}{\sqrt {2}} (\sin (t) - \cos (t) - 1) \\ 0 \end{array} \right).
$$

Bien entendu, dans la pratique on refera le raisonnement ayant conduit au paramétrage (13) sur chaque cas particulier rencontré. 

On peut avoir recours à MAPLE pour illustrer la situation. Les instructions suivantes permettent de représenter d'une part la spirale, son projeté dans le plan P ainsi que le repère $(\Omega; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ et d'autre part la courbe paramétrée associée à $\psi$ . 

```txt
> a:=1/sqrt(3):b:=1/sqrt(3):c:=1/sqrt(3):cste:=1/sqrt(a^2+b^2):
> e1:=[a*c* cste,b*c*cste,-(a^2+b^2)*cste]:
> e2:=[-b*cste,a*cste,0]:
> e3:=[a,b,c];
> des1:=spacecurve([cos(t),sin(t),t], t=0..3*Pi):
> des2:=arrow({fy(t0)},{e1,e2,e3});
> des3:=plot3d(1-x-y,x=-4..1,y=-4..1,transparency=0.5):
> des4:=spacecurve([(1+2*cos(t)-sin(t)-t)/3,(1-cos(t)+2*sin(t)-t)/3,(1-cos(t)-sin(t)+2*t)/3],t=0..3*Pi):
> display3d({des1,des2,des3,des4},scaling=constrained);
> plot([(1+cos(t)+sin(t)-2*t+6*Pi)/sqrt(6),(-1-cos(t)+sin(t))/sqrt(2),t=0..3*Pi]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/65db52cb99d19fa4cd94fc473cc4179e5285fc17bb01147a2a8cac5465c4e52d.jpg)



11.4 Étude des nappes paramétrées


Rappelons $^{(70)}$ qu'une nappe paramétrée de classe $C^{k}$ ( $k \in N^{*} \cup \{\infty\}$ ) de $R^{n}$ ( $n \in N, n \geqslant 2$ ) est une application $\varphi$ de classe $C^{k}$ définie sur un sous-ensemble U de $R^{2}$ et à valeurs dans $R^{n}$ . Les ensembles U sur lesquels sont définies les nappes paramétrées étudiées ici sont supposés connexes $^{(71)}$ . Une surface paramétrée correspond à l'image $\varphi(U) \subset \mathbb{R}^{n}$ d'une nappe paramétrée $\varphi \in C^{0}(U, \mathbb{R}^{n})$ . 

Souvent, une surface n'est pas donnée comme une image d'une nappe paramétrée mais est définie de manière descriptive. Par exemple : « la surface S est formée d'un segment horizontal s'appuyant sur l'axe d'un cylindre d'une part, et sur une hélice tracée sur ce cylindre d'autre part. Le pas de l'hélice étant de 2π et le rayon du cylindre R = 1 ». La surface S est représentée figure 15. 

On peut toutefois dans de nombreux cas trouver une nappe paramétrée représentant la dite surface. Détaillons cette approche sur l'exemple cité. Tout d'abord, un paramétrage d'une hélice H de pas $2\pi$ et de rayon 1 est 

$$
t \in \mathbb {R} \longmapsto (\cos (t), \sin (t), t) \in \mathbb {R} ^ {3}.
$$

D'après l'énoncé, un point $M$ de coordonnées $(x,y,z)\in\mathbb{R}^{3}$ appartient à la surface $S$ s'il est sur un segment d'extrémités $N$ et $P$ , $N$ étant un point de l'hélice $H$ et $P$ le projeté de $N$ sur l'axe $(0;\mathbf{k})$ . Autrement dit, 

$$
M \in S \quad \Longleftrightarrow \quad \exists N \in H \quad \exists \lambda \in [ 0, 1 ] \quad \overrightarrow {O M} = \lambda \overrightarrow {O N} + (1 - \lambda) \overrightarrow {O P}.
$$

Le point $N$ appartient à l'hélice $H$ signifie qu'il existe $t \in \mathbb{R}$ tel que $N = (\cos(t), \sin(t), t)$ et le projeté $P$ de $N$ sur l'axe $(O; \mathbf{k})$ a pour coordonnées $(0, 0, t)$ . On a donc, 

$$
M \in S \Longleftrightarrow \exists t \in \mathbb {R} \quad \exists \lambda \in [ 0, 1 ] \quad (x, y, z) = (\lambda \cos (t), \lambda \sin (t), t).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/1ff8f3a649eb7c730b3b9102d8ebaf7722458ebeb3e4de088d27f7a39bf0853f.jpg)



Fig. 15 Escalier hélicoïdal.


Une représentation paramétrique de la surface $S$ est par conséquent 

$$
\varphi : (t, \lambda) \in \mathbb {R} \times [ 0, 1 ] \longmapsto (\lambda \cos (t), \lambda \sin (t), t) \in \mathbb {R} ^ {3}.
$$

Exercice 11.7 Dans un repère orthonormé (O; i, j, k), on note A le point de coordonnées (1, 0, 1) et B celui de coordonnées (0, 0, 1). Donner une représentation paramétrique de la surface S obtenue en faisant tourner le segment [AB] autour de l'axe (O; k). 

## 11.4.1 Classification des nappes paramétrées

À l'instar des courbes paramétrées qui peuvent être représentées par plusieurs arcs paramétrés, plusieurs nappes paramétrées peuvent représenter une même surface paramétrée. On est alors amené à considérer une relation d'équivalence $^{(72)}$ sur l'ensemble des nappes paramétrées. Cette relation consiste à essayer de regrouper les nappes décrivant une même surface. 

DÉFINITION 11.17 (Nappes paramétrées $\mathcal{C}^k$ -équivalentes)  
Soient $U$ et $V$ deux ouverts connexes de $\mathbb{R}^2$ , $n$ un entier supérieur ou égal à 2 et $k \in \mathbb{N}^* \cup \{\infty\}$ . On dit que la nappe paramétrée $\psi \in \mathcal{C}^0(V, \mathbb{R}^n)$ est $\mathcal{C}^k$ -équivalente à la nappe paramétrée $\varphi \in \mathcal{C}^0(U, \mathbb{R}^n)$ , s'il existe un $\mathcal{C}^k$ -difféomorphisme $\theta$ de $U$ sur $V$ tel que $\varphi = \psi \circ \theta$ . 

Si la nappe paramétrée $\psi\in\mathcal{C}^{0}(V,\mathbb{R}^{n})$ est $\mathcal{C}^{k}$ -équivalente à la nappe paramétrée $\varphi\in\mathcal{C}^{0}(U,\mathbb{R}^{n})$ , alors on dit que $\psi$ se déduit de $\varphi$ par le changement de paramétrage $\theta$ . 

## Remarques

1. La relation « être $C^{k}$ -équivalent » est une relation d'équivalence sur l'ensemble des nappes paramétrées. Cela se démontre d'une manière très similaire à la proposition 11.2 p. 736 concernant les arcs paramétrés. On appelle nappe géométrique toute classe d'équivalence pour cette relation. 

2. Si $\varphi \in \mathcal{C}^0 (U,\mathbb{R}^n)$ et $\psi \in \mathcal{C}^0 (V,\mathbb{R}^n)$ sont deux nappes paramétrées $\mathcal{C}^k$ -équivalentes alors elles ont pour image la même surface paramérée puisque $\varphi (U) = \psi (\theta (U)) = \psi (V)$ . 

## Orientation des nappes paramétrées

Un difféomorphisme étant une application dont le jacobien ne s'annule pas, le jacobien d'un difféomorphisme est une application à valeurs dans $\mathbb{R}$ qui ne change pas de signe $^{(73)}$ . On peut ainsi, comme on l'a fait pour les arcs paramétrés (voir la définition 11.8 p. 739), classer les nappes qui sont $C^k$ -équivalentes selon le signe du jacobien du changement de paramétrage. 

DÉFINITION 11.18 (Nappes paramétrées $\mathcal{O}^k$ -équivalentes)  
Soient $U$ et $V$ deux ouverts connexes de $\mathbb{R}^2$ , $n$ un entier supérieur ou égal à 2 et $k \in \mathbb{N}^* \cup \{\infty\}$ . On dit que les deux nappes paramétrées $\mathcal{C}^k$ -équivalentes $\varphi \in \mathcal{C}^0(U, \mathbb{R}^n)$ et $\psi \in \mathcal{C}^0(V, \mathbb{R}^n)$ sont $\mathcal{O}^k$ -équivalentes s'il existe un $\mathcal{C}^k$ -difféomorphisme $\theta$ de $U$ sur $V$ à jacobien positif tel que $\varphi = \psi \circ \theta$ . 

On montre, comme pour les arcs paramétrés, voir le lemme 11.1 p. 740, qu'il existe au plus deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ : « être $\mathcal{O}^{k}$ -équivalent » parmi les nappes $\mathcal{C}^{k}$ -équivalentes à une nappe donnée. On dit qu'une nappe paramétrée est orientable lorsque sa classe d'équivalence (i.e. la nappe géométrique qui lui est associée) pour la relation $\mathcal{R}$ : « être $\mathcal{C}^{k}$ -équivalent » possède deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ . Orienter une nappe paramétrée c'est choisir l'une de ces deux classes. 

Les propositions 11.3 et 11.5 affirment que tous les arcs paramétrés simples et que tous les arcs paramétrés réguliers sont orientables. On peut légitimement se demander s'il en est de même pour les nappes paramétrées. Nous allons voir que toutes les nappes paramétrées simples sont orientables mais qu'il existe des nappes paramétrées régulières qui ne le sont pas. 

PROPOSITION 11.9 Toute nappe paramétrée simple $^{(74)}$ est orientable. 

Démonstration La preuve de ce résultat, qui s'effectue en utilisant un raisonnement analogue à celui effectué pour établir la proposition 11.3, est laissée en exercice. 

Exercice 11.8 En s'inspirant de la preuve de la proposition 11.3, montrer que toute nappe paramétrée simple est orientable. 

## 11.4.2 Régularité des nappes paramétrées

Comme pour les courbes paramétrées, on peut définir une notion de point régulier d'une surface paramétrée. 

DÉFINITION 11.19 (Point régulier d'une surface paramétrée)
Soient $\varphi \in \mathcal{C}^1(U, \mathbb{R}^n)$ une nappe paramétrée et $S$ la surface paramétrée de classe $\mathcal{C}^1$ qui lui est associée. $\times$ On dit que le point $M_0$ de $S$ tel que $M_0 = \varphi(u_0, v_0)$ avec $(u_0, v_0) \in U$ est un point régulier de $S$ pour le paramétrage $\varphi$ si la famille $\left\{\frac{\partial \varphi}{\partial u}(u_0, v_0), \frac{\partial \varphi}{\partial v}(u_0, v_0)\right\}$ est une famille libre. $\times$ Un point qui n'est pas régulier est appelé un point singulier. 

## Remarques

1. Une surface paramétrée dont tous les points sont réguliers est appelée une surface régulière. 

2. La matrice jacobienne de l'application $\varphi \in \mathcal{C}^1(U, \mathbb{R}^n)$ en $(u_0, v_0) \in U$ est la matrice $\mathrm{J}_{\varphi}(u_0, v_0) \in \mathcal{M}_{n,2}(\mathbb{R})$ définie par 

$$
J _ {\varphi} (u _ {0}, v _ {0}) = \left( \begin{array}{c c} \partial_ {u} \varphi_ {1} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {1} (u _ {0}, v _ {0}) \\ \partial_ {u} \varphi_ {2} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {2} (u _ {0}, v _ {0}) \\ \vdots & \vdots \\ \partial_ {u} \varphi_ {n} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {n} (u _ {0}, v _ {0}) \end{array} \right).
$$

D'après la définition 11.19, un point $M_0 = \varphi(u_0, v_0)$ où $(u_0, v_0) \in U$ est un point régulier si et seulement si la matrice jacobienne $J_\varphi(u_0, v_0)$ est de rang 2. 

3. Dans le cas d'une surface paramétrée S dans l'espace (cas où n = 3), on peut également déterminer les points réguliers et les points singuliers de S à l'aide du produit vectoriel. Le point $M_{0} = \varphi(u_{0}, v_{0})$ avec $(u_{0}, v_{0}) \in U$ est un point singulier de S pour le paramétrage $\varphi$ si la famille $\{\partial_{u}\varphi(u_{0}, v_{0}), \partial_{v}\varphi(u_{0}, v_{0})\}$ est liée, autrement dit si les deux vecteurs $\partial_{u}\varphi(u_{0}, v_{0})$ et $\partial_{v}\varphi(u_{0}, v_{0})$ sont colinéaires. Or, dans l'espace, deux vecteurs sont colinéaires si et seulement si leur produit vectoriel est nul. Par conséquent, si 

$$
\frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) \wedge \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0}) = \mathbf {0}
$$

alors le point $M_0 = \varphi(u_0, v_0)$ est un point singulier et dans le cas contraire, il s'agit d'un point régulier. 

Comme toutes les notions définies à partir d'un paramétrage, il est important d'établir que la notion de point régulier ne dépend pas de la nappe paramétrée choisie comme paramétrage de la surface. 

PROPOSITION 11.10 Soient $\varphi$ et $\psi$ deux nappes paramétrées de classe $C^1$ qui sont $C^1$ -équivalentes et $S$ la surface paramétrée qui est leur est associée. Un point $M_0 \in S$ est régulier pour le paramétrage $\varphi$ si et seulement si il est régulier pour le paramétrage $\psi$ . 

Démonstration Soient $\varphi\in\mathcal{C}^{1}(U,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{1}(V,\mathbb{R}^{n})$ deux nappes paramétrées $\mathcal{C}^{1}$ -équivalentes et $S$ la surface paramétrée qui est leur image commune ( $S=\varphi(U)=\psi(V)$ ). D'après la définition 11.17, il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta$ de $U$ dans $V$ tel que $\varphi=\psi\circ\theta$ . Notons $\theta_{1}$ et $\theta_{2}$ les deux composantes de l'application $\theta$ ; pour tout $(u,v)\in U$ on a 

$$
\varphi (u, v) = \psi (\theta_ {1} (u, v), \theta_ {2} (u, v)).
$$

En dérivant cette égalité par rapport aux variables u et v, on obtient $^{(75)}$ : 

$$
\left\{ \begin{array}{l} \frac {\partial \varphi}{\partial u} (u, v) = \frac {\partial \theta_ {1}}{\partial u} (u, v) \frac {\partial \psi}{\partial s} (\theta (u, v)) + \frac {\partial \theta_ {2}}{\partial u} (u, v) \frac {\partial \psi}{\partial t} (\theta (u, v)) \\ \frac {\partial \varphi}{\partial v} (u, v) = \frac {\partial \theta_ {1}}{\partial v} (u, v) \frac {\partial \psi}{\partial s} (\theta (u, v)) + \frac {\partial \theta_ {2}}{\partial v} (u, v) \frac {\partial \psi}{\partial t} (\theta (u, v)) \end{array} . \right.\tag{14}
$$

Considérons un point $M_0$ de $S$ tel que $M_0 = \varphi(u_0, v_0)$ avec $(u_0, v_0) \in U$ et tel que $M_0 = \psi(s_0, t_0)$ avec $(s_0, t_0) \in V$ . On a $\theta(u_0, v_0) = (s_0, t_0)$ et les relations (14) évaluées en $(u_0, v_0)$ s'écrivent 

$$
\left\{ \begin{array}{l l} \frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) = a \frac {\partial \psi}{\partial s} (s _ {0}, t _ {0}) + b \frac {\partial \psi}{\partial t} (s _ {0}, t _ {0}) \\ \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0}) = c \frac {\partial \psi}{\partial s} (s _ {0}, t _ {0}) + d \frac {\partial \psi}{\partial t} (s _ {0}, t _ {0}) \end{array} \right.\tag{15}
$$

$$
\mathrm{ou} a = \partial_ {u} \theta_ {1} (u _ {0}, v _ {0}), b = \partial_ {u} \theta_ {2} (u _ {0}, v _ {0}), c = \partial_ {v} \theta_ {1} (u _ {0}, v _ {0}) \text {et} d = \partial_ {v} \theta_ {2} (u _ {0}, v _ {0}).
$$

Supposons que le point $M_0 = \varphi(u_0, v_0)$ est un point singulier de $S$ pour le paramétrage $\varphi$ . D'après la définition 11.19, la famille $\{\partial_u \varphi(u_0, v_0), \partial_v \varphi(u_0, v_0)\}$ est liée : 

$$
\exists (\lambda , \mu) \in \mathbb {R} _ {*} ^ {2} \qquad \lambda \frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) + \mu \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0}) = 0.
$$

On déduit des relations (15) que 

$$
(\lambda a + \mu c) \frac {\partial \psi}{\partial s} (s _ {0}, t _ {0}) + (\lambda b + \mu d) \frac {\partial \psi}{\partial t} (s _ {0}, t _ {0}) = 0.
$$

Comme $\theta$ est un difféomorphisme de $U$ sur $V$ , son jacobien ne s'annule pas sur $U$ . Par conséquent, les réels $a, b, c$ et $d$ ne sont pas tous nuls, ce qui implique que la famille $\{\partial_s \psi(s_0, t_0), \partial_t \psi(s_0, t_0)\}$ est liée. Le point $M_0$ est donc également un point singulier de $S$ pour le paramétrage $\psi$ . 

On en conclut que tout point de S qui est singulier pour le paramétrage $\varphi$ , l'est également pour le paramétrage $\psi$ (et inversement). La contraposée de cette assertion indique que tout point de S qui est régulier pour le paramétrage $\psi$ , l'est également pour le paramétrage $\varphi$ (et inversement) 

Remarque La proposition 11.10 peut également être démontrée en utilisant des résultats d'algèbre linéaire et la caractérisation d'un point régulier à l'aide du rang, donnée dans la remarque de la p. 791. Si $\varphi \in \mathcal{C}^{1}(U,\mathbb{R}^{n})$ et $\psi \in \mathcal{C}^{1}(V,\mathbb{R}^{n})$ sont deux nappes paramétrées $\mathcal{C}^{k}$ -équivalentes telles que $\varphi = \psi \circ \theta$ où $\theta$ est un $\mathcal{C}^{k}$ -difféomorphisme de $U$ sur $V$ alors pour tout $(u_{0},v_{0})\in U$ on a 

$$
\mathrm{J} _ {\varphi} (u _ {0}, v _ {0}) = \mathrm{J} _ {\psi} (s _ {0}, t _ {0}) \times \mathrm{J} _ {\theta} (u _ {0}, v _ {0})
$$

$\mathrm{ou}(s_0,t_0) = \theta (u_0,v_0)$ et où la $\mathrm{matrice}^{(76)}\mathrm{J}_{\theta}(u_0,v_0)\in \mathrm{GL}_2(\mathbb{R})$ . On en déduit que les matrices $\mathrm{J}_{\varphi}(u_0,v_0)$ et $\mathrm{J}_{\psi}(s_0,t_0)$ ont même image et par conséquent que leurs rangs sont égaux. 

Illustrons par un exemple les deux méthodes pour déterminer les points réguliers d'une nappe paramétrée qui ont été mentionnées dans la remarque de la p. 791. 

## Exemples

1. L'escalier hélicoïdal est la surface S de $R^{3}$ dont un paramétrage est $^{(77)}$ 

$$
\varphi : (u, v) \in \mathbb {R} \times [ 0, 1 ] \longmapsto (v \cos (u), v \sin (u), u) \in \mathbb {R} ^ {3}.
$$

Considérons le point $M_0 = \varphi(0, \frac{1}{2}) = (\frac{1}{2}, 0, 0)$ de $S$ . On a 

$$
\frac {\partial \varphi}{\partial u} (0, \frac {1}{2}) = \left( \begin{array}{c} 0 \\ \frac {1}{2} \\ 1 \end{array} \right), \quad \frac {\partial \varphi}{\partial v} (0, \frac {1}{2}) = \left( \begin{array}{c} 1 \\ 0 \\ 0 \end{array} \right) \quad \text {et} \quad J _ {\varphi} (0, \frac {1}{2}) = \left( \begin{array}{c c} 0 & 1 \\ \frac {1}{2} & 0 \\ 1 & 0 \end{array} \right).
$$

Le déterminant d'ordre 2 correspondant à la matrice extraite de $J_{\varphi}(0, \frac{1}{2})$ en conservant les deux premières lignes et les deux colonnes vaut $-\frac{1}{2}$ . Il est non nul, ce qui signifie que les deux vecteurs $\partial_u \varphi(0, \frac{1}{2})$ et $\partial_v \varphi(0, \frac{1}{2})$ sont linéairement indépendants et par conséquent que le point $M_0$ est un point régulier de $S$ . 

Plus généralement, considérons un point $M = \varphi(u, v)$ avec $(u, v) \in \mathbb{R} \times [0, 1]$ de $S$ ; on a 

$$
\begin{array}{l} \frac {\partial \varphi}{\partial u} (u, v) = \left( \begin{array}{c} - v \sin (u) \\ v \cos (u) \\ 1 \end{array} \right), \qquad \frac {\partial \varphi}{\partial v} (u, v) = \left( \begin{array}{c} \cos (u) \\ \sin (u) \\ 0 \end{array} \right) \\ \text {et} \quad J _ {\varphi} (u, v) = \left( \begin{array}{c c} - v \sin (u) & \cos (u) \\ v \cos (u) & \sin (u) \\ 1 & 0 \end{array} \right). \end{array}
$$

Le déterminant correspondant à la matrice carrée d'ordre 2 extraite de $J_{\varphi}(u,v)$ en conservant les deux premières lignes et les deux colonnes vaut $-v$ . Si $v \neq 0$ alors ce déterminant n'est pas nul et par conséquent le point $M = \varphi(u,v)$ est régulier. Si $v = 0$ , alors les déterminants des trois matrices carrées d'ordre 2 extraites de $J_{\varphi}(u,v)$ en conservant successivement les lignes 1, 2, puis 2, 3 et 1, 3 valent 

$$
\left| \begin{array}{c c} 0 & \cos (u) \\ 0 & \sin (u) \end{array} \right| = 0, \quad \left| \begin{array}{c c} 0 & \sin (u) \\ 1 & 0 \end{array} \right| = - \sin (u), \quad \left| \begin{array}{c c} 0 & \cos (u) \\ 1 & 0 \end{array} \right| = - \cos (u).
$$

Comme les fonctions sinus et cosinus ne s'annulent jamais simultanément, quel que soit la valeur de $u$ , il existe au moins un de ces déterminants qui est non nul. On en déduit que tous les points de la surface paramétrée $S$ sont réguliers. 

2. Considérons la nappe paramétrée 

$$
\varphi : (u, v) \in [ 0, 2 \pi [ \times \mathbb {R} ^ {+} \longmapsto (v \cos (u), v \sin (u), v) \in \mathbb {R} ^ {3}.
$$

dont la surface paramétrée associée est un cône de sommet l'origine du repère et d'axe $(O; \mathbf{k})$ . Pour tout $(u, v) \in [0, 2\pi[\times \mathbb{R}, \text{on a}$ 

$$
\frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial v} (u, v) = \left( \begin{array}{c} - v \sin (\theta) \\ v \cos (\theta) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} \cos (u) \\ \sin (u) \\ 1 \end{array} \right) = \left( \begin{array}{c} v \cos (u) \\ v \sin (u) \\ - v \end{array} \right).
$$

Ce vecteur est nul si et seulement si $v=0$ . Comme pour tout $u\in[0,2\pi[$ , on a $\varphi(u,0)=(0,0,0)$ , on en déduit que le sommet du cône est un point multiple et qu'il s'agit de l'unique point singulier du cône. 

La proposition 11.5 indique que tout arc paramétré régulier est un arc orientable. La proposition suivante établit que cette propriété est mise en défaut pour les nappes paramétrées. 

PROPOSITION 11.11
Il existe des nappes paramétrées régulières qui ne sont pas orientables. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/592d0c5b0341258cdd562f0aa4a6f87146f0c016c97a3c26a2fb19ceace5aef5.jpg)



Fig. 16 Ruban de Möbius


Démonstration Pour prouver cette proposition, il suffit de trouver une nappe paramétrée qui ne soit pas orientable. Un exemple bien connu de nappe paramétrée non orientable est le ruban de Möbius représenté à la figure 16 dont un paramétrage est 

$$
\varphi : (u, v) \in U \longmapsto \left( \begin{array}{c} R \cos (2 u) + v \sin (u) \cos (2 u) \\ R \sin (2 u) + v \sin (u) \sin (2 u) \\ v \cos (u) \end{array} \right)
$$

où $U = \mathbb{R} \times [-\frac{1}{2} R, \frac{1}{2} R]$ et $R \in \mathbb{R}_+^*$ . Montrons que la nappe paramétrée $\varphi$ est non orientable et qu'elle est régulière. 

$\geqslant$ L'application $\vartheta:(u,v)\in U\mapsto(\pi+u,-v)\in U$ est un $\mathcal{C}^{1}$ -difféomorphisme dont le jacobien vaut 

$$
\left| \begin{array}{c c} \partial_ {u} \vartheta_ {1} (u, v) & \partial_ {v} \vartheta_ {1} (u, v) \\ \partial_ {u} \vartheta_ {2} (u, v) & \partial_ {v} \vartheta_ {2} (u, v) \end{array} \right| = \left| \begin{array}{c c} 1 & 0 \\ 0 & - 1 \end{array} \right| = - 1.
$$

Les deux nappes $\varphi$ et $\phi = \varphi \circ \vartheta$ sont, par définition, $\mathcal{C}^1$ -équivalentes. De plus, pour tout $(u,v) \in U$ on a 

$$
\phi (u, v) = \varphi (\vartheta (u, v)) = \varphi (\pi + u, - v) = \varphi (u, v),
$$

ce qui signifie que $\phi = \varphi$ . Pour montrer que le ruban de Möbius n'est pas orientable, nous allons montrer que toute nappe paramétrée $C^1$ -équivalente à $\varphi$ est $O^1$ -équivalente à $\varphi$ . Cela établira qu'il existe une seule classe d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}: \ll$ être $O^1$ -équivalent $\gg$ parmi toutes les nappes paramétrées $C^1$ -équivalentes à $\varphi$ et donc que $\varphi$ n'est pas orientable. 

Considérons une nappe paramétrée $\psi\in\mathcal{C}^{1}(V,\mathbb{R}^{3})$ qui est $\mathcal{C}^{1}$ -équivalente à $\varphi$ ; il existe un $\mathcal{C}^{1}$ -difféomorphisme $\theta$ de $U$ sur $V$ tel que $\psi=\varphi\circ\theta$ . On distingue deux cas : 

- Si $\theta$ a un jacobien qui est toujours positif, alors d'après la définition 11.18, $\psi$ est $\mathcal{O}^1$ -équivalente à $\varphi$ . 

- Si $\theta$ a un jacobien qui est toujours négatif, alors, comme $\psi = \varphi \circ \theta$ et $\phi = \varphi \circ \vartheta$ , on a $\psi = \phi \circ \vartheta^{-1} \circ \theta$ . L'application $\vartheta^{-1} \circ \theta$ qui est la composée de deux $\mathcal{C}^1$ -difféomorphismes à jacobien négatif est un $\mathcal{C}^1$ -difféomorphisme à jacobien positif. On en déduit que $\psi$ est $\mathcal{O}^1$ -équivalente à $\phi$ . Mais puisque $\phi = \varphi$ , $\psi$ est aussi $\mathcal{O}^1$ -équivalente à $\varphi$ . 

MÖBIUS, August-Ferdinand (1790, Schulpforta - 1868, Leipzig). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/2208edb3a098b6ab613f13edb0a83988c52dfe3c076653bf5209da1e92f1b6b2.jpg)


August-Ferdinand Möbius, astronome et mathématicien allemand, fut directeur de l'observatoire de Leipzig. En astronomie, Möbius s'intéressa à la mécanique céleste et publia des travaux relatifs aux occultations des planètes. En mathématiques, les travaux de Möbius portent essentiellement sur la géométrie où il apporta une contribution importante à la géométrie projective $^{(78)}$ . Par ses études de surfaces atypiques, comme le ruban qui porte son nom et qui est une surface « à un seul côté », il fut un des précurseurs de la topologie. Le « ruban de Möbius » fut découvert indépendamment par Johann Benedict Listing (mathématicien allemand (1808-1882)) à peu près à la même époque. 

Dans tous les cas, la nappe paramétrée $\psi$ est $\mathcal{O}^1$ -équivalente à $\varphi$ . Il n'existe donc qu'une seule classe d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}$ . Le ruban de Möbius n'est pas orientable. 

$\triangle$ Montrons à présent que le ruban de Möbius est une nappe paramétrée régulière. Pour tout $(u,v)\in\mathbb{R}^{2}$ , le produit vectoriel $\mathbf{N}(u,v)$ entre les deux vecteurs $\partial_{u}\varphi(u,v)$ et $\partial_{v}\varphi(u,v)$ vaut 

$$
\begin{array}{l} \left( \begin{array}{c} - 2 R \sin (2 u) + v \cos (u) \cos (2 u) - 2 v \sin (u) \sin (2 u) \\ - 2 R \cos (2 u) + v \cos (u) \sin (2 u) + 2 v \sin (u) \cos (2 u) \\ - v \sin (u) \end{array} \right) \wedge \left( \begin{array}{c} \sin (u) \cos (2 u) \\ \sin (u) \sin (2 u) \\ \cos (u) \end{array} \right) \\ = \left( \begin{array}{c} 2 R \cos (u) \cos (2 u) + 2 v \sin (u) \cos (u) \cos (2 u) + v \sin (2 u) \\ 2 R \cos (u) \sin (2 u) + 2 v \sin (u) \cos (u) \sin (2 u) - v \cos (2 u) \\ - 2 R \sin (u) - 2 v \sin (u) ^ {2} \end{array} \right). \end{array}
$$

La nappe paramétrée $\varphi$ est une nappe régulière si et seulement si pour tout $(u,v)\in\mathbb{R}^{2}$ le vecteur $\mathbf{N}(u,v)$ est non nul, autrement dit, si et seulement si sa norme euclidienne est non nulle. Après simplification, on obtient 

$$
\| \mathbf {N} (u, v) \| ^ {2} = 4 (R + v \sin (u)) ^ {2} + v ^ {2},
$$

ce qui prouve que pour tout $(u,v)\in U$ on a $\|N(u,v)\|\neq0$ car R>0. On en conclut que le ruban de Möbius est une surface paramétrée régulière. □ 

Concrètement, on peut « fabriquer » un ruban de Möbius à l'aide d'une bande de papier dont on recolle les deux extrémités après avoir leur avoir fait subir un demi-tour. Contrairement à la même bande de papier recollée sans être vrillée, ce ruban n'a ni recto, ni verso. On s'en convainc aisément en traçant un trait au crayon sur le long du ruban de Möbius : en redécollant le ruban de Möbius, on s'aperçoit que le trait figure des deux côtés de la bande. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/2a44ebca9f14e1ce61f65689d672e83b7d9634e805d375a1600da2a2687f74d5.jpg)



Fig. 17 Bouteille de Klein.


Notons qu'une autre surface non orientable, également très connue, est la surface appelée bouteille de Klein $^{(79)}$ . Elle peut être obtenue par recollement de deux anneaux de Möbius le long de leurs bords. 

Il est néanmoins possible de comprendre la structure de la bouteille de Klein assez simplement. Imaginons un individu vivant dans un monde plat, à deux dimensions et essayons de lui expliquer ce qu'est un nœud. Pour cela, on lui dessine un nœud sur le plan : il ne voit qu'une courbe qui s'auto-intersecte. On lui explique alors que ce ne sont pas des points d'intersection qu'il voit, mais que la courbe passe au-dessus et au-dessous. Notre individu est interloqué puisque vivant dans un monde plat, il ne comprend pas ce qu'est le dessus ni ce qu'est le dessous. Il lui manque une dimension (le haut et le bas) pour pouvoir visualiser le nœud. Nous rencontrons le même problème lorsque nous essayons de visualiser la bouteille de Klein, puisque nous voyons une surface qui s'auto-intersecte; voir la figure 17. Néanmoins, si nous raisonnons avec une quatrième dimension, il suffit d'imaginer qu'aux endroits d'auto-intersection, la bouteille passe dessus et dessous au sens de cette quatrième dimension. 

## 11.4.3 Étude des surfaces paramétrées dans l'espace

Intéressons-nous à présent plus spécifiquement aux surfaces paramétrées dans l'espace $(n = 3)$ . 

DÉFINITION 11.20 (Plan tangent)

Soient $\varphi \in \mathcal{C}^{1}(U, \mathbb{R}^{3})$ une nappe paramétrée et $S$ la surface paramétrée de classe $\mathcal{C}^{1}$ qui lui est associée. On appelle plan tangent à la surface paramétrée $S$ en un point régulier $M_{0} = \varphi(u_{0}, v_{0})$ avec $(u_{0}, v_{0}) \in U$ de $S$ , le plan passant par $M_{0}$ et de vecteurs directeurs $\partial_{u} \varphi(u_{0}, v_{0})$ et $\partial_{v} \varphi(u_{0}, v_{0})$ . 

D'après la définition 11.20, le plan tangent à la surface paramétrée $S$ en $M_0 = \varphi(u_0, v_0)$ est l'ensemble des points $M \in \mathbb{R}^3$ tels que 

$$
\exists (\alpha , \beta) \in \mathbb {R} ^ {2} \quad \overrightarrow {M M _ {0}} = \alpha \partial_ {u} \varphi (u _ {0}, v _ {0}) + \beta \partial_ {v} \varphi (u _ {0}, v _ {0}).
$$

C'est donc l'ensemble 

$$
\mathcal {P} = \left\{\mathbf {x} \in \mathbb {R} ^ {3}; \exists (\alpha , \beta) \in \mathbb {R} ^ {2} \quad \mathbf {x} = \varphi (u _ {0}, v _ {0}) + \alpha \partial_ {u} \varphi (u _ {0}, v _ {0}) + \beta \partial_ {v} \varphi (u _ {0}, v _ {0}) \right\}
$$

L'espace vectoriel engendré par les vecteurs $\partial_{u}\varphi(u_{0},v_{0})$ et $\partial_{v}\varphi(u_{0},v_{0})$ coïncidant avec $\operatorname{Im}(\mathrm{J}_{\varphi}(u_0,v_0))$ , l'image de la matrice jacobienne de $\varphi$ en $(u_{0},v_{0})$ , on a aussi 

$$
\mathcal {P} = \left\{\mathbf {x} \in \mathbb {R} ^ {3}; \exists \mathbf {y} \in \operatorname{Im} \left(\mathrm{J} _ {\varphi} \left(u _ {0}, v _ {0}\right)\right) \quad \mathbf {x} = \varphi \left(u _ {0}, v _ {0}\right) + \mathbf {y} \right\}.
$$

La proposition suivante indique que la notion de plan tangent en un point régulier d'une surface paramétrée est indépendante du paramétrage $C^{1}$ -équivalent choisi, autrement dit que l'on a le même plan tangent pour toutes les nappes paramétrées $C^{1}$ -équivalentes représentant une surface S. 

PROPOSITION 11.12 Soient $\varphi \in \mathcal{C}^1 (U,\mathbb{R}^n)$ et $\psi \in \mathcal{C}^1 (V,\mathbb{R}^n)$ deux nappes paramétrés $C^1$ -équivalentes et $S$ la surface paramétrée qui est leur est associée. Si $M_0$ est un point régulier de $S$ tel que $M_0 = \varphi (u_0,v_0)$ avec $(u_0,v_0)\in U$ et $M_0 = \psi (s_0,t_0)$ avec $(s_0,t_0)\in V$ alors le plan passant par $M_0$ et de vecteurs directeurs $\partial_u\varphi (u_0,v_0)$ et $\partial_v\varphi (u_0,v_0)$ est identique au plan passant par $M_0$ et de vecteurs directeurs $\partial_s\psi (s_0,t_0)$ et $\partial_t\varphi (s_0,t_0)$ . 

Démonstration Puisque les deux nappes paramétrées $\varphi \in \mathcal{C}^{1}(U,\mathbb{R}^{3})$ et $\psi \in \mathcal{C}^{1}(V,\mathbb{R}^{3})$ sont $\mathcal{C}^{k}$ -équivalentes, d'après la définition 11.17, il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta$ de $U$ dans $V$ tel que $\varphi = \psi \circ \theta$ et on a d'après les relations (15) p. 792 

$$
\left\{ \begin{array}{l l} \partial_ {u} \varphi (u _ {0}, v _ {0}) = a   \partial_ {s} \psi (s _ {0}, t _ {0}) + b   \partial_ {t} \psi (s _ {0}, t _ {0}) \\ \partial_ {v} \varphi (u _ {0}, v _ {0}) = c   \partial_ {s} \psi (s _ {0}, t _ {0}) + d   \partial_ {t} \psi (s _ {0}, t _ {0}) \end{array} \right.
$$

$\mathrm{ou}~a = \partial_u\theta_1(u_0,v_0), b = \partial_u\theta_2(u_0,v_0), c = \partial_v\theta_1(u_0,v_0) \text{ et } d = \partial_v\theta_2(u_0,v_0).$ 

Ces relations indiquent que l'espace vectoriel $\operatorname{Im}(\mathrm{J}_{\varphi}(u_0,v_0))$ engendré par les deux vecteurs $\partial_u\varphi(u_0,v_0)$ et $\partial_v\varphi(u_0,v_0)$ est égal à l'espace vectoriel $\operatorname{Im}(\mathrm{J}_{\psi}(s_0,t_0))$ engendré par les deux vecteurs $\partial_s\psi(s_0,t_0)$ et $\partial_t\psi(s_0,t_0)$ . On en déduit que les deux plans tangents sont égaux et on peut en conclure que le plan tangent ne dépend pas du paramétrage choisi. 

La notion de plan tangent à une surface paramétrée n'est définie qu'en des points réguliers d'une surface paramétrée de classe $C^{1}$ . Nous avons vu qu'une façon de déterminer les points réguliers d'une surface paramétrée de classe $C^{1}$ dans l'espace est de calculer le produit vectoriel 

$$
\mathbf {N} (u, v) = \partial_ {u} \varphi (u, v) \wedge \partial_ {v} \varphi (u, v)
$$

où $\varphi \in \mathcal{C}^1 (U,\mathbb{R}^3)$ désigne un paramétrage de la surface. Le point $M_0 = \varphi (u_0,v_0)$ est régulier si et seulement si $\mathbf{N}(u_0,v_0)\neq 0$ . Cette façon de procéder pour déterminer les points réguliers d'une surface paramétrée possède l'avantage de fournir l'équation du plan tangent. En effet, si $M_0 = \varphi (u_0,v_0)$ est un point régulier alors $\mathbf{N}(u_0,v_0)$ est un vecteur normal au plan tangent. Le plan tangent en $M_0$ a donc pour équation cartésienne 

$$
a (x - x _ {0}) + b (y - y _ {0}) + c (z - z _ {0}) = 0\tag{16}
$$

où $(a, b, c)$ désignent les composantes de $\mathbf{N}(u_{0}, v_{0})$ et $(x_{0}, y_{0}, z_{0})$ les coordonnées de $M_{0}$ . 

Remarque La notion de plan tangent pour des surfaces paramétrées coïncide avec la notion de plan tangent pour des surfaces cartésiennes (donnée à la définition 11.6). En effet, une surface cartésienne dans $\mathbb{R}^3$ d'équation $z = f(x,y)$ où $f$ est une application définie sur un ouvert $U$ de $\mathbb{R}^2$ et à valeurs dans $\mathbb{R}$ est aussi une surface paramétrée dont un paramétrage est $\varphi : (u,v) \in U \mapsto (u,v,f(u,v)) \in \mathbb{R}^3$ . Pour cette nappe paramétrée, on a pour tout $(u,v) \in U$ 

$$
\mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial v} (u, v) = \left( \begin{array}{c} 1 \\ 0 \\ \partial_ {u} f (u, v) \end{array} \right) \wedge \left( \begin{array}{c} 0 \\ 1 \\ \partial_ {v} f (u, v) \end{array} \right) = \left( \begin{array}{c} - \partial_ {u} f (u, v) \\ - \partial_ {v} f (u, v) \\ 1 \end{array} \right)
$$

Le vecteur $\mathbf{N}(u,v)$ n'est jamais nul, ce qui montre que tous les points d'une surface cartésienne sont réguliers au sens de la définition 11.19. D'après la relation (16), l'équation du plan tangent à la surface paramétrée au point $M_{0}=\varphi(u_{0},v_{0})=(u_{0},v_{0},\varphi(u_{0},v_{0}))$ est 

$$
(x - u _ {0}) \partial_ {u} f (u _ {0}, v _ {0}) + (y - v _ {0}) \partial_ {v} f (u _ {0}, v _ {0}) + (z - \varphi (u _ {0}, v _ {0})) = 0.
$$

On retrouve l'équation du plan tangent à la surface cartésienne d'équation $z = f(x, y)$ donnée p. 731. 

## Exemples

1. Considérons la nappe paramétrée 

$$
\varphi : (u, v) \in \mathbb {R} \times [ 0, 1 ] \longmapsto (v \cos (u), v \sin (u), u) \in \mathbb {R} ^ {3}.
$$

Nous avons vu p. 793 que l'image de cette nappe paramétrée est l'escalier hélicoïdal et qu'il s'agit d'une surface paramétrée régulière. 

Pour $(u,v)\in \mathbb{R}\times [0,1]$ , on a 

$$
\frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial v} (u, v) = \left( \begin{array}{c} - v \sin (u) \\ v \cos (u) \\ 1 \end{array} \right) \wedge \left( \begin{array}{c} \cos (u) \\ \sin (u) \\ 0 \end{array} \right) = \left( \begin{array}{c} - \sin (u) \\ \cos (u) \\ - v \end{array} \right).
$$

Le plan tangent à l'escalier hélicoïdal en un point $M = \varphi(u, v)$ avec $(u, v) \in \mathbb{R} \times [0, 1]$ a donc pour équation cartésienne 

$$
- \sin (u) (x - v \cos (u)) + \cos (u) (y - v \sin (u)) - v (z - u) = 0.
$$

Au point $M_0$ de coordonnées $\varphi(0, \frac{1}{2}) = (\frac{1}{2}, 0, 0)$ , le plan tangent à l'escalier hélicoïdal a pour équation cartésienne $y - \frac{1}{2}z = 0$ . 

2. Cherchons à déterminer une équation du plan tangent en chaque point régulier d'un cône S dont un paramétrage est 

$$
\varphi : (u, v) \in [ 0, 2 \pi [ \times \mathbb {R} \longmapsto (v \cos (u), v \sin (u), v) \in \mathbb {R} ^ {3}.
$$

Nous avons établi p. 793 que tous les points du cône sont des points réguliers à l'exception de son sommet qui ici est l'origine et qui correspond à $\varphi(u,0)$ , avec $u\in[0,2\pi[$ . Pour tout $(u,v)\in[0,2\pi[\times\mathbb{R}^{*}$ on a 

$$
\mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial v} (u, v) = \left( \begin{array}{c} - v \sin (u) \\ v \cos (u) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} \cos (u) \\ \sin (u) \\ 1 \end{array} \right) = \left( \begin{array}{c} v \cos (u) \\ v \sin (u) \\ - v \end{array} \right).
$$

L'équation du plan tangent au cône en un point $M_{0} = \varphi(u, v)$ distinct de l'origine est : 

$$
v \cos (u) (x - v \cos (u)) + v \sin (u) (y - v \sin (u)) - v (z - v) = 0
$$

c'est-à-dire : $v \cos(u) x + v \sin(u) y - v z = 0$ . 

Exercice 11.9 On considère la nappe paramétrée $^{(80)}$ 

$$
\varphi : (u, v) \in [ 0, 2 \pi [ \times [ 0, 1 ] \longmapsto \left( \begin{array}{c} v \cos (u) - (1 - v) \sin (u) \\ v \sin (u) + (1 - v) \cos (u) \\ v \end{array} \right).
$$

1 - Montrer que la surface paramétrée S associée à $\varphi$ est régulière. 

2 - Déterminer l'équation du plan tangent à S en chacun de ses points. 

Remarque Si une nappe paramétrée $\varphi\in\mathcal{C}^{1}(U,\mathbb{R}^{n})$ est orientable alors l'application $\mathbf{N}:(u,v)\in U\mapsto\partial_{u}\varphi(u,v)\wedge\partial_{v}\varphi(u,v)$ est continue et on a 

$$
\varphi (u, v) = \varphi (\widetilde {u}, \widetilde {v}) \quad \Longrightarrow \quad \mathbf {N} (u, v) = \mathbf {N} (\widetilde {u}, \widetilde {v})
$$

pour presque $^{(81)}$ tout $((u,v),(\widetilde{u},\widetilde{v}))\in U^{2}$ . Autrement dit, si une surface est orientable alors on peut associer à chaque point $M\in S$ un vecteur normal à la surface S et cette association définit une application continue. 

## 11.4.4 Arcs tracés sur une nappe

Dans ce chapitre, nous avons défini d'une part les courbes comme des objets à un paramètre t et d'autre part les surfaces comme des objets à deux paramètres u et v indépendants. Une question naturelle qui se pose est la suivante : que se passe-t-il si on fige l'un des paramètres définissant une surface ou si on lie les deux paramètres définissant cette surface? On obtient une courbe (il n'existe plus qu'un seul paramètre libre) et cette courbe est tracée sur la surface initiale. 

Un exemple classique de courbes tracées sur une surface est celui des méridiens et des parallèles qui sont des courbes tracées sur la surface du globe terrestre assimilé à une sphère. En prenant pour paramétrage de cette surface 

$$
\varphi : (u, v) \in [ 0, 2 \pi [ \times [ 0, \pi [ \longmapsto (R \cos (u) \sin (v), R \sin (u) \sin (v), R \cos (v)) ,
$$

les méridiens, qui sont des demi-cercles joignant les deux pôles, correspondent aux courbes obtenues en figeant $u$ (autrement dit en supposant que $u$ prend une valeur fixée $u_{0} \in [0, 2\pi[$ ) et ont pour paramétrage 

$$
\varphi_ {u _ {0}}: v \in [ 0, \pi [ \longmapsto (R \cos (u _ {0}) \sin (v), R \sin (u _ {0}) \sin (v), R \cos (v)),
$$

alors que les parallèles, qui sont des cercles parallèles à l'équateur, correspondent aux courbes obtenues en figeant $v$ (autrement dit en supposant que $u$ prend une valeur fixée $v_0 \in [0, \pi[)$ et ont pour paramétrage 

$$
\varphi_ {v _ {0}}: u \in [ 0, 2 \pi [ \longmapsto (R \cos (u) \sin (v _ {0}), R \sin (u) \sin (v _ {0}), R \cos (v _ {0})) ,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/faf1554483978c9f554f0ffd554a07870b91635f422c985f329ec94459330519.jpg)



Fig. 18 Exemple de courbes tracées sur une surface : les méridiens et parallèles.


DÉFINITION 11.21 (Courbe tracée sur une surface)
Soient $\varphi\in\mathcal{C}^{0}(U,\mathbb{R}^{3})$ une nappe paramétrée et $S$ la surface paramétrée qui lui est associée. On appelle courbe tracée sur la surface $S$ , toute courbe paramétrée de $\mathbb{R}^{3}$ dont un paramétrage est 

$$
\xi : t \in I \longmapsto \varphi (f (t)) \in \mathbb {R} ^ {3}
$$

où $I$ est un intervalle de $\mathbb{R}$ et $f$ une application continue de $I$ dans $U$ . 

## Remarques

1. Figer l'un des paramètres comme cela a été fait pour les méridiennes et parallèles, revient à considérer des courbes paramétrées où l'application $f$ est respectivement de la forme $f: t \mapsto (u_0, t)$ ou $f: t \mapsto (t, v_0)$ avec $(u_0, v_0)$ fixé dans $U$ . Ces lignes particulières sont appelées lignes coordonnées tracées sur la surface. 

2. Les surfaces cartésiennes peuvent être considérées comme des surfaces paramétrées comme cela a été indiqué p. 722. Pour ces surfaces, la définition 11.21 coïncide avec la définition des lignes coordonnées donnée p. 728. 

La notion de lignes coordonnées sur une surface paramétrée dépend du paramétrage choisi. Si deux nappes paramétrées $C^{1}$ -équivalentes (distinctes) ont même image, alors les lignes coordonnées obtenues pour l'une des nappes paramétrées ne coïncident pas nécessairement avec les lignes coordonnées obtenues pour l'autre nappe paramétrée. 

Ainsi, la nappe paramétrée 

$$
\varphi : (u, v) \in \mathbb {R} ^ {2} \longmapsto \left(R \cos (u + v) \sin (v), R \sin (u + v) \sin (v), R \cos (v)\right)
$$

est un paramétrage de la sphère de centre $(0,0,0)$ et de rayon $R\in\mathbb{R}_{+}^{*}$ , dont les lignes coordonnées obtenues en figeant $u=u_{0}\in\mathbb{R}$ ne sont ni des méridiens, ni des parallèles. 

La proposition suivante indique que la droite tangente en un point régulier $M_{0}$ d'une courbe C tracée sur une surface paramétrée S est incluse dans le plan tangent à la surface en ce point si celui-ci est également un point régulier de la surface, voir la figure 19. 

PROPOSITION 11.13 Soient C une courbe tracée sur une surface paramétrée S de $R^{3}$ et $M_{0}$ un point de C. Si le point $M_{0}$ est à la fois un point régulier de la courbe C et un point régulier de la surface S alors la tangente à la courbe C en $M_{0}$ est incluse dans le plan tangent à la surface S en $M_{0}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/29585ec3476f9ffad05abbfe5a9f3aa68a05d86d4e85060ee036a3a5f62a43a9.jpg)



Fig. 19 La droite tangente en $M_0$ est incluse dans le plan tangent en $M_0$ .


Démonstration Soient $\varphi \in \mathcal{C}^{1}(U, \mathbb{R}^{3})$ un paramétrage de la surface $S$ et $\xi = \varphi \circ f$ , où $f \in \mathcal{C}^{1}(I, \mathbb{R}^{2})$ est une application d'un intervalle $I$ de $\mathbb{R}$ à valeurs dans $U \in \mathbb{R}^{2}$ , un paramétrage de la courbe $C$ tracée sur $S$ . Considérons un point $M_{0}$ qui est à la fois un point régulier de la courbe $C$ et un point régulier de la surface $S$ . D'une part, il existe $t_{0} \in I$ tel que $M_{0} = \xi(t_{0})$ avec $\xi'(t_{0}) \neq 0$ et d'autre part, il existe $(u_{0}, v_{0}) \in U$ tel que $M_{0} = \varphi(u_{0}, v_{0})$ et la famille $\{\partial_{u} \varphi(u_{0}, v_{0}), \partial_{v} \varphi(u_{0}, v_{0})\}$ est une famille libre. 

D'après la la définition 11.12, la tangente à la courbe $C$ en $M_0$ est 

$$
\mathcal {T} = \left\{\mathbf {x} \in \mathbb {R} ^ {3}; \exists \lambda \in \mathbb {R} \quad \mathbf {x} = \xi (t _ {0}) + \lambda \xi^ {\prime} (t _ {0}) \right\}
$$

et d'après la définition 11.19, le plan tangent à la surface $S$ en $M_0$ est 

$$
\mathcal {P} = \Big \{\mathbf {x} \in \mathbb {R} ^ {3}; \exists (\alpha , \beta) \in \mathbb {R} ^ {2} \quad \mathbf {x} = \varphi (u _ {0}, v _ {0}) + \alpha \partial_ {u} \varphi (u _ {0}, v _ {0}) + \beta \partial_ {v} \varphi (u _ {0}, v _ {0}) \Big \}.
$$

Avec ces notations, démontrer la proposition revient à monter que $\mathcal{T} \subset \mathcal{P}$ . Considérons un élément $\mathbf{x}$ de $\mathcal{T}$ et montrons que $\mathbf{x}$ appartient à $\mathcal{P}$ . Puisque $\mathbf{x} \in \mathcal{T}$ , il existe $\lambda \in \mathbb{R}$ tel que $\mathbf{x} = \xi(t_0) + \lambda \xi'(t_0)$ . Désignons par $f_1$ et $f_2$ les deux applications coordonnées de $f$ et explicitons $\xi'(t_0)$ . Pour tout $t \in I$ , on a $\xi(t) = \varphi(f_1(t), f_2(t))$ d'où en utilisant la formule de dérivation composée $^{(82)}$ 

$$
\xi^ {\prime} (t) = \frac {\partial f _ {1}}{\partial t} (t) \frac {\partial \varphi}{\partial u} (f _ {1} (t), f _ {2} (t)) + \frac {\partial f _ {2}}{\partial t} (t) \frac {\partial \varphi}{\partial v} (f _ {1} (t), f _ {2} (t)).
$$

On en déduit que 

$$
\xi^ {\prime} (t _ {0}) = \frac {\partial f _ {1}}{\partial t} (t _ {0}) \frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) + \frac {\partial f _ {2}}{\partial t} (t _ {0}) \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0})
$$

puis que 

$$
\begin{array}{r l} & {\mathbf {x} = \xi (t _ {0}) + \lambda \frac {\partial f _ {1}}{\partial t} (t _ {0}) \frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) + \lambda \frac {\partial f _ {2}}{\partial t} (t _ {0}) \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0})} \\ & {\quad = \varphi (u _ {0}, v _ {0}) + \alpha \frac {\partial \varphi}{\partial u} (u _ {0}, v _ {0}) + \beta \frac {\partial \varphi}{\partial v} (u _ {0}, v _ {0})} \end{array}
$$

où on a noté $\alpha = \partial_t f_1(t_0)$ et $\beta = \partial_t f_2(t_0)$ . On a donc bien $\mathbf{x} \in \mathcal{P}$ . 

Remarque Sous les hypothèses de la proposition 11.13, on peut montrer que le plan tangent à S en $M_{0}$ est la réunion de toutes les tangentes aux courbes régulières tracées sur S et passant par $M_{0}$ . 

## 11.5 Théorème d'inversion locale en géométrie

## 11.5.1 Application du théorème d'inversion locale à l'étude des courbes paramétrées

Nous avons vu qu'il existait pour une même courbe plusieurs descriptions possibles : sous forme paramétrée, sous forme cartésienne et sous forme implicite, et nous avons déjà mentionné p. 722 que toute courbe cartésienne admettait une représentation paramétrique. Dans cette partie, nous allons établir à quelles conditions une courbe paramétrée admet une représentation cartésienne. Commençons par illustrer la problématique sur un exemple en considérant la courbe paramétrée C du plan dont un paramétrage est 

$$
\varphi : t \in [ 0, 1 ] \longmapsto (t ^ {2}, \sin (t)) \in \mathbb {R} ^ {2}.
$$

Si un point $(x,y)\in\mathbb{R}^{2}$ appartient à la courbe paramétrée C alors il existe une valeur du paramètre $t\in[0,1]$ tel que $x=t^{2}\in[0,1]$ et $y=\sin(t)\in[0,\sin(1)]$ . Ainsi, on a $t=\sqrt{x}$ et une relation liant les coordonnées x et y est: $y=\sin(\sqrt{x})$ . La courbe paramétrée C admet donc une représentation cartésienne: c'est le graphe de l'application $f:x\in[0,1]\mapsto\sin(\sqrt{x})$ . 

On peut se demander si cette approche peut toujours être mise en œuvre ou à quelles conditions elle peut l'être. Le théorème d'inversion locale $^{(83)}$ est un outil permettant d'aborder ce problème. Dans la situation présente, nous allons avoir recours au théorème d'inversion locale en dimension 1 qui prend la forme suivante. 

THÉORÈME 11.1 (Théorème d'inversion locale en dimension 1)
Soient I un intervalle de R, $t_{0}$ un élément de I et f une application de I dans R de classe $C^{1}$ . Si $f'(t_{0}) \neq 0$ alors il existe un voisinage $I_{0}$ de $t_{0}$ et un voisinage $J_{0}$ de $f(t_{0})$ tels que f soit un $C^{1}$ -difféomorphisme de $I_{0}$ sur $J_{0}$ . 

Regardons comment le théorème d'inversion locale permet d'établir des conditions d'existence d'une représentation cartésienne pour une courbe paramétrée. Considérons un arc paramétré $\varphi : t \in I \mapsto (\varphi_1(t), \varphi_2(t)) \in \mathbb{R}^2$ de classe $C^1$ et un point $M_0 = \varphi(t_0)$ où $t_0 \in I$ de la courbe paramétrée $C$ associée à $\varphi$ . 

Si on suppose que $\varphi_{1}^{\prime}(t_{0})\neq 0$ alors, d'après le théorème d'inversion locale, il existe un voisinage $I_0$ de $t_0$ et un voisinage $J_0$ de $\varphi_1(t_0)$ tel que $\varphi_{1}$ soit un $\mathcal{C}^{1}$ -difféomorphisme de $I_0$ sur $J_0$ . On en déduit que la fonction $\varphi_{1}$ est « localement inversible » au voisinage de $t_0$ , c'est-à-dire que 

$$
\forall t \in I _ {0} \quad \exists x \in J _ {0} \quad t = \varphi_ {1} ^ {- 1} (x).
$$

Ainsi, pour tout $t \in I_0$ on a $\varphi_2(t) = \varphi_2(\varphi_1^{-1}(x))$ , ce qui signifie qu'au voisinage de $M_0 = \varphi(t_0)$ la courbe paramétrée $C$ admet une représentation cartésienne d'équation $y = \varphi_2(\varphi_1^{-1}(x))$ ; la courbe paramétrée $C$ est donc le graphe de l'application $\varphi_2 \circ \varphi_1^{-1}$ sur $J_0$ . 

Notons que le même raisonnement peut être effectué en inversant le rôle de $\varphi_{1}$ et $\varphi_{2}$ si $\varphi_{2}^{\prime}(t_{0})\neq 0$ . On obtient dans ce cas que la courbe paramétrée $C$ admet au voisinage de $M_0 = \varphi (t_0)$ une représentation cartésienne d'équation $x = \varphi_{1}(\varphi_{2}^{-1}(y))$ . La courbe paramétrée $C$ est donc le graphe de l'application $\varphi_{1}\circ \varphi_{2}^{-1}$ sur $J_{0}$ considérée relativement au repère $(O, - \mathbf{j},\mathbf{i})$ . 

On en conclut qu'il est possible, au voisinage du point $M_0 = \varphi(t_0)$ , d'obtenir une représentation cartésienne de l'arc paramétré $\varphi \in \mathcal{C}^1(I, \mathbb{R}^2)$ si $\varphi_1'(t_0) \neq 0$ ou si $\varphi_2'(t_0) \neq 0$ , autrement dit si $M_0$ est un point régulier de la courbe paramétrée. On est donc en mesure d'énoncer le résultat suivant. 

PROPOSITION 11.14 Soit C une courbe paramétrée de $\mathbb{R}^2$ . Si $M_0 \in C$ est un point régulier de $C$ alors la courbe paramétrée $C$ admet, au voisinage du point $M_0$ , une représentation cartésienne. 

Exemple Considérons l'arc paramétré $\varphi : t \in [0, 2\pi[\mapsto (\cos(t), \sin(t))$ dont l'image est le cercle $C$ centré à l'origine et de rayon 1. Pour $t \in [0, 2\pi[$ on a $\varphi'(t) = (-\sin(t), \cos(t))$ et ce vecteur ne s'annule jamais, ce qui permet d'établir que tous les points du cercle sont des points réguliers pour le paramétrage $\varphi$ . On en déduit que la courbe paramétrée $C$ admet une représentation cartésienne au voisinage de chacun de ses points. Considérons les différentes situations. 

Pour $t \in ]0, \pi[, \text{ on a } \varphi_1'(t) = \sin(t) > 0 \text{ et}$ 

$$
\varphi_ {2} (t) = \sin (t) = \sqrt {1 - \cos^ {2} (t)} = \sqrt {1 - \varphi_ {1} (t) ^ {2}}.
$$

Au voisinage des points $M$ du cercle tels que $M = \varphi(t)$ avec $t \in]0, \pi[,$ la courbe paramétrée $C$ est le graphe de l'application $f: x \in] - 1$ , $1[\mapsto \sqrt{1 - x^2}$ . 

Pour $t \in ]\pi, 2\pi[$ , on a $\varphi_1'(t) = \sin(t) < 0$ et 

$$
\varphi_ {2} (t) = \sin (t) = - \sqrt {1 - \cos^ {2} (t)} = - \sqrt {1 - \varphi_ {1} (t) ^ {2}}.
$$

Au voisinage des points $M$ du cercle tels que $M = \varphi(t)$ avec $t \in] \pi, 2\pi[, \text{ la courbe paramétrée } C$ est le graphe de l'application $f : x \in] - 1, 1[ \mapsto -\sqrt{1 - x^2}$ . Pour $t = \pi$ , on a $\varphi_1'(\pi) = 0$ mais $\varphi_2'(\pi) = 1$ et pour tout $t \in] \frac{1}{2}\pi, \frac{3}{2}\pi[$ on a 

$$
\varphi_ {1} (t) = \cos (t) = - \sqrt {1 - \sin^ {2} (t)} = - \sqrt {1 - \varphi_ {2} (t) ^ {2}}.
$$

On en déduit qu'au voisinage du point $M = \varphi(\pi) = (-1,0)$ , la courbe paramétrée $C$ est le graphe de l'application $f: x \mapsto -\sqrt{1 - x^2}$ relativement au repère $(O, -\mathbf{j}, \mathbf{i})$ . On établit de la même manière qu'au voisinage du point $M = \varphi(0) = (1,0)$ , la courbe paramétrée $C$ est le graphe de l'application $f: x \mapsto \sqrt{1 - x^2}$ relativement au repère $(O, -\mathbf{j}, \mathbf{i})$ . 

## Remarques

1. La proposition 11.14 assure l'existence d'une représentation cartésienne pour une courbe paramétrée au voisinage d'un point régulier. La détermination effective de l'équation cartésienne n'est pas toujours aussi aisée que dans les exemples traités ici. Il s'agit généralement d'une tâche relativement difficile. 

2. La proposition 11.14 donne une condition suffisante pour qu'une courbe paramétrée admette une représentation cartésienne au voisinage d'un de ses points. Cette condition n'est pas nécessaire : la courbe paramétrée dont un paramétrage est $\varphi : t \in \mathbb{R} \mapsto (t^2, t^6) \in \mathbb{R}^2$ est le graphe de l'application $f : x \in \mathbb{R} \mapsto x^3$ bien que l'origine soit un point singulier de la courbe. 

3. La proposition 11.14 assure l'existence d'une représentation cartésienne au voisinage d'un point régulier. Cette représentation n'est que « locale » et dans la plupart des cas il n'existe pas de représentation cartésienne « globale » valable pour toute la courbe paramétrée. C'est le cas par exemple du cercle; il admet pour paramétrage $\varphi : t \in [0, 2\pi[\mapsto (\cos(t), \sin(t))$ mais n'est le graphe d'aucune fonction de $\mathbb{R}$ dans $\mathbb{R}$ bien que tous ses points soient des points réguliers pour $\varphi$ . 

Le théorème d'inversion globale énoncé p. 665 donne une condition suffisante pour qu'une courbe paramétrée de classe $\mathcal{C}^{1}$ dont un paramétrage est $\varphi : t \in I \mapsto (\varphi_{1}(t), \varphi_{2}(t))$ admette une même représentation cartésienne pour toute la courbe : il suffit que l'application $\varphi_{1}$ soit injective sur $I$ et que $\varphi_{1}'$ ne s'annule pas sur $I$ ou que $\varphi_{2}$ soit injective sur $I$ et que $\varphi_{2}'$ ne s'annule pas sur $I$ . Comme une fonction réelle continue qui ne s'annule pas sur un intervalle est de signe constant, on peut affirmer que, si $\varphi_{1}$ est de classe $\mathcal{C}^{1}$ et si $\varphi_{1}'$ ne s'annule pas alors $\varphi_{1}$ est strictement monotone et par conséquent injective. Ainsi, une condition suffisante pour qu'une courbe paramétrée par $\varphi$ admette une représentation cartésienne globale est que la dérivée d'une des deux fonctions composantes $\varphi_{1}$ ou $\varphi_{2}$ ne s'annule pas sur $I$ . 

Exemple Considérons l'arc paramétré $\varphi : t \in] - \frac{1}{2}\pi, \frac{1}{2}\pi[\mapsto (\tan(t), \cos(t))$ dont l'image est une courbe paramétrée connue sous le nom de quartique de Külp $^{(84)}$ . Tous les points de la quartique de Külp sont des points réguliers car pour tout $t \in] - \frac{1}{2}\pi, \frac{1}{2}\pi[,$ on a 

$$
\varphi^ {\prime} (t) = (1 + \tan^ {2} (t), - \sin (t)) \quad \mathrm{et} \quad \varphi_ {1} ^ {\prime} (t) > 0.
$$

On en déduit que la quartique de Külp admet une représentation cartésienne de la forme $y = f(x)$ au voisinage de chacun de ses points. Comme $\varphi_1'$ est strictement positive sur $] - \frac{1}{2}\pi, \frac{1}{2}\pi[$ , on peut affirmer qu'il existe une représentation cartésienne globale de la quartique de Külp. 

Compte tenu de la relation $1 + \tan^2(t) = 1 / \cos^2(t)$ et du fait que pour tout $t \in] - \frac{1}{2}\pi, \frac{1}{2}\pi[$ on a $\cos(t) > 0$ , on en déduit que 

$$
\forall t \in ] - \frac {1}{2} \pi , \frac {1}{2} \pi [ \quad \varphi_ {2} (t) = \cos (t) = \left(1 + \tan^ {2} (t)\right) ^ {- 1 / 2} = \left(1 + \varphi_ {1} ^ {2} (t)\right) ^ {- 1 / 2}.
$$

La quartique de Külp admet donc une représentation cartésienne globale : elle est le graphe de l'application $f: x \in \mathbb{R} \mapsto 1/\sqrt{1 + x^{2}}$ . 

## 11.5.2 Application du théorème d'inversion locale à l'étude des surfaces paramétrées

On peut avoir une démarche analogue à celle qui vient d'être développée pour les courbes paramétrées avec les surfaces paramétrées. Le théorème d'inversion locale permet d'établir le résultat suivant qui joue un rôle analogue à celui de la proposition 11.14 pour les surfaces paramétrées de $\mathbb{R}^3$ . 

PROPOSITION 11.15 Si $M_0$ est un point régulier d'une surface paramétrée $S$ de $\mathbb{R}^3$ , alors la surface paramétrée $S$ admet une représentation cartésienne au voisinage du point $M_0$ . 

Démonstration Désignons par $\varphi\in\mathcal{C}^{1}(U,\mathbb{R}^{3})$ , où $U$ désigne un ouvert connexe de $\mathbb{R}^{2}$ , un paramétrage de la surface paramétrée $S$ et considérons un point $M_{0}$ de $S$ tel que $M_{0}=\varphi(u_{0},v_{0})$ avec $(u_{0},v_{0})\in U$ , qui est régulier pour le paramétrage $\varphi$ . Puisque le point $M_{0}$ est régulier, la matrice jacobienne de $\varphi$ en $(u_{0},v_{0})$ 

$$
\mathrm{J} _ {\varphi} (u _ {0}, v _ {0}) = \left( \begin{array}{c c} \partial_ {u} \varphi_ {1} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {1} (u _ {0}, v _ {0}) \\ \partial_ {u} \varphi_ {2} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {2} (u _ {0}, v _ {0}) \\ \partial_ {u} \varphi_ {3} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {3} (u _ {0}, v _ {0}) \end{array} \right)
$$

est de rang 2. Cela signifie que l'on peut en extraire de $J_{\varphi}(u_0, v_0)$ une matrice carrée d'ordre 2 dont le déterminant est non nul. Supposons dans un premier temps que cette matrice soit 

$$
\mathrm{A} = \left( \begin{array}{c c} \partial_ {u} \varphi_ {1} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {1} (u _ {0}, v _ {0}) \\ \partial_ {u} \varphi_ {2} (u _ {0}, v _ {0}) & \partial_ {v} \varphi_ {2} (u _ {0}, v _ {0}) \end{array} \right),
$$

et considérons l'application $\psi : (u, v) \in U \mapsto (\varphi_1(u, v), \varphi_2(u, v)) \in \mathbb{R}^2$ . La matrice jacobienne de $\psi$ en $(u_0, v_0)$ est la matrice A et par hypothèse le jacobien de $\psi$ est non nul. D'après le théorème d'inversion locale $^{(85)}$ , il existe un voisinage $\widetilde{U}$ de $(u_0, v_0)$ dans $U$ telle que l'application $\psi$ soit un difféomorphisme de $\widetilde{U}$ sur $\widetilde{V} = \psi(\widetilde{U})$ et pour tout $(u, v) \in \widetilde{U}$ on a 

$$
(u, v) = \psi^ {- 1} (\psi (u, v)) = \psi^ {- 1} (\varphi_ {1} (u, v), \varphi_ {2} (u, v)).
$$

On en déduit qu'au voisinage de $M_0 = \varphi(u_0, v_0)$ , les points $M = \varphi(u, v)$ de la surface paramétrée $S$ de coordonnées $(x, y, z) = (\varphi_1(u, v), \varphi_2(u, v), \varphi_3(u, v))$ vérifient $\varphi_3(u, v) = \varphi_3(\psi^{-1}(\varphi_1(u, v), \varphi_2(u, v)))$ . Ils appartiennent donc à la surface cartésienne d'équation $z = \varphi_3(\psi^{-1}(x, y))$ . 

Si ce ne sont pas les deux premières lignes de la matrice jacobienne $\mathrm{J}_{\varphi}(u_{0},v_{0})$ qui forment une matrice de déterminant non nul, alors ce sont soit les deux dernières lignes, soit la première et la dernière ligne. Dans ces deux cas, on peut faire le même raisonnement que celui décrit précédemment, en intervertissant les rôles de $\varphi_{1}$ , $\varphi_{2}$ et $\varphi_{3}$ . 

## Remarques

1. Dans la démonstration de la proposition 11.15, nous avons exploité le fait que $M_0 = \varphi(t_0)$ est régulier si et seulement si le rang de la matrice jacobienne de $\varphi$ en $(u_0, v_0)$ en égal à 2. Cette équivalence permet de reformuler la proposition 11.15 sous la forme suivante : si $M_0 = \varphi(u_0, v_0)$ est un point d'une surface paramétrée dont un paramétrage est $\varphi$ et si $\text{rg}(J_{\varphi}(u_0, v_0)) = 2$ , alors la surface $S$ admet une représentation cartésienne au voisinage du point $M_0$ . 

2. Tout comme la proposition 11.14, la proposition 11.15 assure l'existence d'une représentation cartésienne pour une surface paramétrée mais la détermination explicite de l'équation cartésienne peut être difficile. On notera là encore que la condition est une condition suffisante mais non nécessaire et qu'en général la représentation cartésienne de la surface paramétrée n'est que « locale » ; dans la plupart des cas il n'existe pas de représentation cartésienne « globale » valable pour toute la courbe paramétrée. 

Exemple Considérons la surface paramétrée S dont un paramétrage est 

$$
\varphi : (u, v) \in \mathbb {R} ^ {2} \longmapsto \left(3 u \cos (v), 2 v ^ {2} u, \sin (v)\right)
$$

et intéressons-nous à l'existence d'une représentation cartésienne pour $S$ au voisinage d'un point de la droite $D = \{(x, y, z) \in \mathbb{R}^3; y = 0 \text{ et } z = 0\}$ . Remarquons tout d'abord que la droite $D$ est incluse dans la surface paramétrée $S$ car tout point de $D$ est de la forme $(x, 0, 0)$ avec $x \in \mathbb{R}$ et $(x, 0, 0) = \varphi(\frac{1}{3} x, 0, 0)$ . Pour tout $(u, v) \in \mathbb{R}^2$ , la matrice jacobienne de l'application $\varphi$ en $(u, v)$ est 

$$
\mathrm{J} _ {\varphi} (u, v) = \left( \begin{array}{c c} 3 \cos (v) & - 3 u \sin (v) \\ 2 v ^ {2} & 4 u v \\ 0 & \cos (v) \end{array} \right).
$$

On a en particulier, 

$$
\mathrm{J} _ {\varphi} \left(\frac {1}{3} x, 0\right) = \left( \begin{array}{c c} 3 & 0 \\ 0 & 0 \\ 0 & 1 \end{array} \right) \quad \text {et} \quad \left| \begin{array}{c c} 3 & 0 \\ 0 & 1 \end{array} \right| = 3 \neq 0
$$

donc le rang de la matrice jacobienne $J_{\varphi}\left(\frac{x}{3},0\right)$ est égal à 2 puisque l'on peut extraire de la matrice $J_{\varphi}\left(\frac{x}{3},0\right)$ une matrice d'ordre 2 à déterminant non nul. On en déduit que tous les points de la droite D sont réguliers et par conséquent qu'il est possible, au voisinage de tout point de la droite D, de décrire la surface paramétrée S à l'aide d'une représentation cartésienne. 

On peut être un peu plus précis : parmi les trois déterminants d'ordre 2 que l'on peut extraire du jacobien $J_{\varphi}(\frac{1}{3}x,0)$ , un seul est non nul : c'est celui où l'on conserve la première et la troisième ligne. La démonstration de la proposition 11.15 indique que l'on peut par conséquent exprimer les paramètres $u$ et $v$ en fonction des coordonnées $x$ et $z$ . La surface paramétrée $S$ admet donc une représentation cartésienne d'équation $y = f(x,z)$ . 

On peut à partir de ces informations, tenter d'établir la représentation cartésienne de la surface. Cherchons à exprimer les paramètres $u$ et $v$ en fonction des coordonnées cartésiennes $x$ et $z$ . On a $v = \arcsin(z) \in [-\frac{1}{2}\pi, \frac{1}{2}\pi]$ et par conséquent $\cos(v) = \sqrt{1 - \sin^2(v)} = \sqrt{1 - z^2}$ . On en déduit que $x = 3u\cos(v) = 3u\sqrt{1 - z^2}$ d'où 

$$
u = \frac {x}{3 \sqrt {1 - z ^ {2}}} \quad \mathrm{et} \quad y = 2 v ^ {2} u = \frac {2 x \arcsin^ {2} (z)}{3 \sqrt {1 - z ^ {2}}}.
$$

Au voisinage des points de la droite $D$ , la surface paramétrée $S$ admet une représentation cartésienne d'équation $y = \frac{2}{3} x \arcsin^{2}(z) / \sqrt{1 - z^{2}}$ . 

## 11.6 Théorème des fonctions implicites

Nous avons vu comment on pouvait à l'aide du théorème d'inversion locale établir l'existence (localement) d'une représentation cartésienne pour une courbe paramétrée de $\mathbb{R}^2$ ou une surface paramétrée de $\mathbb{R}^3$ . Nous allons dans cette partie énoncer un résultat, le théorème des fonctions implicites, qui permet d'établir l'existence d'une représentation cartésienne pour une courbe ou pour une surface définie sous forme implicite. 

## 11.6.1 Théorème des fonctions implicites pour des fonctions de $\mathbb{R}^2$ dans $\mathbb{R}$

Considérons une courbe implicite C du plan d'équation $F(x,y)=0$ , où F est une application continue d'un ouvert U de $R^{2}$ à valeurs dans R, et intéressons-nous au problème de déterminer si cette courbe implicite possède une représentation cartésienne. 

Le cas du cercle est assez représentatif des différentes situations que l'on peut rencontrer. Une équation implicite du cercle de centre (0, 0) et de rayon 1 dans le plan est $x^{2} + y^{2} = 1$ . Si ce cercle admettait une représentation cartésienne de la forme $y = f(x)$ où $f$ désigne une fonction de $\mathbb{R}$ dans $\mathbb{R}$ , il serait la représentation graphique de la fonction $f$ et un point $\alpha \in ] - 1, 1[$ aurait deux images $\sqrt{1 - \alpha^{2}}$ et $-\sqrt{1 - \alpha^{2}}$ par $f$ , voir la figure 20. Cela est en contradiction avec la définition d'une fonction $^{(86)}$ . Géométriquement, la représentation graphique d'une fonction admet au plus un point d'intersection avec une droite parallèle à l'axe des ordonnées; ce n'est pas le cas ici. 

Toutefois, le demi-cercle « supérieur » représenté par le sous-ensemble $\{(x,y)\in\mathbb{R}^{2}; x^{2}+y^{2}=1$ et $y\geqslant0\}$ admet une représentation cartésienne : il est le graphe de l'application $f:x\in[-1,1]\mapsto\sqrt{1-x^{2}}$ . On a une situation analogue pour le demi-cercle « inférieur » $\{(x,y)\in\mathbb{R}^{2}; x^{2}+y^{2}=1$ et $y\leqslant0\}$ qui est le graphe de l'application $f:x\in[-1,1]\mapsto-\sqrt{1-x^{2}}$ . On notera cependant que pour un arc de cercle contenant le point $(1,0)$ ou le point $(-1,0)$ , il n'existe pas de représentation cartésienne de la forme $y=f(x)$ . Ici encore la condition d'existence d'une représentation cartésienne sera une condition locale. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/df4d7aea27a12b1e6ba69c1260bb28dff12aac062854b875c096d75e1002314d.jpg)



Fig. 20 Illustration du théorème des fonctions implicites sur un cercle.


Le théorème suivant indique à quelles conditions une courbe implicite admet au voisinage d'un de ses points une représentation cartésienne. 

THÉORÈME 11.2 (Théorème des fonctions implicites)
Soient U un ouvert de $\mathbb{R}^2$ , $F$ une application de $U$ dans $\mathbb{R}$ de classe $\mathcal{C}^k$ ( $k \in \mathbb{N}^* \cup \{\infty\}$ ) et $(a, b)$ un élément de $U$ .
Si $F(a, b) = 0$ et $\partial_y F(a, b) \neq 0$ alors il existe :
- un intervalle ouvert $I$ de $\mathbb{R}$ contenant $a$ ,
- un intervalle ouvert $J$ de $\mathbb{R}$ contenant $b$ tel que $I \times J \subset U$ ,
- et une unique application $f \in \mathcal{C}^k(I, J)$ tels que pour $(x, y) \in I \times J$ $F(x, y) = 0 \iff y = f(x)$ .
En particulier, on a $f(a) = b$ et $F(x, f(x)) = 0$ pour tout $x \in I$ . 

Démonstration $\triangleright$ Considérons l'application 

$$
G: (x, y) \in U \longmapsto (x, F (x, y)) \in \mathbb {R} ^ {2}.
$$

D'après les hypothèses du théorème, cette application est de classe $\mathcal{C}^{k}$ . Sa ma-trice jacobienne en $(x,y)\in U$ est : 

$$
\mathrm{J} _ {G} (x, y) = \left( \begin{array}{c c} 1 & \partial_ {x} F (x, y) \\ 0 & \partial_ {y} F (x, y) \end{array} \right).
$$

Le jacobien de l'application $G$ en $(a,b)$ vaut donc $\partial_y F(a,b)$ et, par hypothèse, il est non nul. Le théorème d'inversion locale $^{(87)}$ indique qu'il existe un voisinage $V$ de $(a,b)$ tel que l'application $G$ soit un $\mathcal{C}^k$ -difféomorphisme de $V$ sur $G(V)$ . Comme $V$ est un voisinage de $(a,b)$ , il existe $r \in \mathbb{R}_+^*$ tel que la boule ouverte de centre $(a,b)$ et de rayon $r$ pour la norme infinie $B((a,b),r) =]a - r, a + r[\times]b - r, b + r[$ soit incluse dans $V$ . Notons $I =]a - r, a + r[$ et $J =]b - r, b + r[$ ; l'application $G$ est un $\mathcal{C}^k$ -difféomorphisme de $I \times J$ sur $G(I \times J) = I \times F(I \times J)$ . 

D'après la définition de $G$ , pour tout $(x, y) \in I \times J$ on a 

$$
F (x, y) = 0 \quad \Longleftrightarrow \quad (x, F (x, y)) = (x, 0) \quad \Longleftrightarrow \quad G (x, y) = (x, 0).
$$

De plus, comme $G$ est un $\mathcal{C}^{k}$ -difféomorphisme de $I \times J$ sur $G(I \times J)$ , on a 

$$
\begin{array}{r l} G (x, y) = (x, 0) & \iff (x, y) = G ^ {- 1} (x, 0) \\ & \iff (x, y) = (G _ {1} ^ {- 1} (x, 0), G _ {2} ^ {- 1} (x, 0)) \end{array}
$$

où $G^{-1}$ désigne la bijection réciproque de $G$ , et $G_{1}^{-1}$ et $G_{2}^{-1}$ les deux applications composantes de l'application $G^{-1}$ . 

Remarquons que d'après la définition de l'application $G$ , on a pour $x \in I$ , 

$$
G (G ^ {- 1} (x, 0)) = \left(G _ {1} ^ {- 1} (x, 0), F (G ^ {- 1} (x, 0))\right).
$$

D'autre part, comme $G$ et $G^{-1}$ sont bijection réciproque l'une de l'autre, on a aussi $G(G^{-1}(x,0)) = (x,0)$ . On a donc $G_1^{-1}(x,0) = x$ et $F(G^{-1}(x,0)) = 0$ . On déduit de tout ce qui précède que pour tout $(x,y) \in I \times J$ on a 

$$
F (x, y) = 0 \quad \Longleftrightarrow \quad (x, y) = (x, G _ {2} ^ {- 1} (x, 0)) \quad \Longleftrightarrow \quad y = G _ {2} ^ {- 1} (x, 0).
$$

Définissons l'application $f: x \in I \mapsto G_{2}^{-1}(x,0) \in J$ . D'après l'équivalence précédente on a $F(x,y)=0$ si et seulement si $y=f(x)$ . La première affirmation du théorème est donc établie. 

$\geq$ Comme $G(a,b) = (a,0)$ , on a 

$$
(a, b) = G ^ {- 1} (G (a, b)) = G ^ {- 1} (a, 0) = \left(G _ {1} ^ {- 1} (a, 0), G _ {2} ^ {- 1} (a, 0)\right).
$$

On en déduit que $b = G_2^{-1}(a,0)$ c'est-à-dire que $b = f(a)$ . 

Par ailleurs, on a vu que pour tout $x \in I$ on a $F(G^{-1}(x,0)) = 0$ . Or, 

$$
F (G ^ {- 1} (x, 0)) = F (G _ {1} ^ {- 1} (x, 0), G _ {2} ^ {- 1} (x, 0)) = F (x, G _ {2} ^ {- 1} (x, 0)) = F (x, f (x)).
$$

On en déduit que $F(x, f(x)) = 0$ pour tout $x \in I$ . 

Le théorème des fonctions implicites ne donne pas explicitement la représentation cartésienne de la surface implicite; il en assure l'existence. Néanmoins, à partir de la relation $F(x, f(x)) = 0$ qui est valable pour tout $x \in I$ , on peut obtenir de nombreuses informations sur l'application $f$ . Ainsi, la dérivée de la fonction $f$ en $a$ peut s'obtenir en fonction des dérivées partielles de $F$ en $(a, b)$ . En effet, en dérivant l'égalité $F(x, f(x)) = 0$ par rapport à $x$ , on obtient $^{(88)}$ : 

$$
\partial_ {1} F (x, f (x)) + f ^ {\prime} (x) \partial_ {2} F (x, f (x)) = 0,
$$

ce qui fournit pour x = a l'égalité 

$$
\boxed {f ^ {\prime} (a) = - \frac {\partial_ {x} F (a , b)}{\partial_ {y} F (a , b)}.}\tag{17}
$$

On peut, de la même manière, en dérivant successivement par rapport à x la relation $F(x, f(x)) = 0$ , obtenir les dérivées d'ordre supérieur de l'application f en a en fonction des dérivées partielles de l'application F en $(a, b)$ . 

Si la condition $\partial_y F(a, b) \neq 0$ n'est pas réalisée, le théorème 11.2 ne s'applique pas. Toutefois, si $\partial_y F(a, b) = 0$ et $\partial_x F(a, b) \neq 0$ alors il est possible d'échanger le rôle des variables $x$ et $y$ dans la preuve du théorème 11.2 et ainsi d'expliciter $x$ en fonction de $y$ . Plus précisément, on a le résultat suivant. 

THÉORÈME 11.3 (Théorème des fonctions implicites - $2^{\text{e}}$ forme)  
Soient $U$ un ouvert de $\mathbb{R}^2$ , $F$ une application de classe $\mathcal{C}^k$ de $U$ dans $\mathbb{R}$ ( $k \in \mathbb{N}^* \cup \{\infty\}$ ) et $(a, b)$ un élément de $U$ .  
Si $F(a, b) = 0$ et $\partial_x F(a, b) \neq 0$ alors il existe:  
- un intervalle ouvert $I$ de $\mathbb{R}$ contenant $b$ ,  
- un intervalle ouvert $J$ de $\mathbb{R}$ contenant a tel que $J \times I \subset U$ ,  
- et une unique application $f \in \mathcal{C}^k(I, J)$ tels que pour tout $(x, y) \in J \times I$ $F(x, y) = 0 \iff x = f(y)$ .  
En particulier, on a $f(b) = a$ et $F(f(y), y) = 0$ pour tout $y \in I$ . 

Example L'application $F:(x,y)\in\mathbb{R}^{2}\mapsto x^{4}+x^{2}y^{2}+4x^{2}y-2x^{2}+3y^{2}-4y+1$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}^{2}$ et 

$$
\partial_ {y} F (x, y) = (2 x ^ {2} + 3) y + 4 (x ^ {2} - 1).
$$

On a $F(0,1)=0$ et $\partial_{y}F(0,1)=-1$ , donc, d'après le théorème 11.2, il existe un intervalle ouvert $I$ contenant 0, un intervalle ouvert $J$ contenant 1 et une unique application $f\in\mathcal{C}^{\infty}(I,J)$ tels que pour $(x,y)\in I\times J$ 

$$
F (x, y) = 0 \quad \Longleftrightarrow \quad y = f (x).
$$

Cherchons à déterminer l'application f. On a 

$$
F (x, y) = 0 \quad \Longleftrightarrow \quad (x ^ {2} + 3) y ^ {2} + 4 (x ^ {2} - 1) y + (x ^ {2} - 1) ^ {2} = 0.
$$

On en déduit que si $(x,y)\in I\times J$ vérifie $F(x,y)=0$ alors $y$ est racine du polynôme du second degré $P=aX^{2}+bX+c$ où $a=x^{2}+3$ , $b=4(x^{2}-1)$ et $c=(x^{2}-1)^{2}$ . Ce polynôme a pour discriminant 

$$
\Delta = b ^ {2} - 4 a c = 4 (1 - x ^ {2}) ^ {3}
$$

et cette quantité est toujours strictement positive pour $x \in] - 1, 1[$ . On en déduit que pour tout $x \in] - 1, 1[$ , le polynôme $P$ admet deux racines réelles distinctes qui sont 

$$
\frac {(1 - x ^ {2}) (2 + \sqrt {1 - x ^ {2}})}{x ^ {2} + 3} \quad \text { et } \quad \frac {(1 - x ^ {2}) (2 - \sqrt {1 - x ^ {2}})}{x ^ {2} + 3}.
$$

La première racine prend la valeur 1 en 0 alors que la seconde prend la valeur 1/3 en 0. C'est donc la première qui représente l'expression de $f(x)$ . On en déduit qu'au voisinage du point (0, 1), 

$$
F (x, y) = 0 \quad \Longleftrightarrow \quad y = \frac {(1 - x ^ {2}) (2 + \sqrt {1 - x ^ {2}})}{x ^ {2} + 3}.
$$

Notons que puisque $\partial_x F(0,1) = 0$ , le théorème des fonctions implicites dans sa seconde version ne s'applique pas. Enfin, on peut également noter que $F(1,0) = F(-1,0) = 0$ mais que $\partial_x F(1,0) = \partial_y F(1,0) = 0$ et que $\partial_x F(-1,0) = \partial_y F(-1,0) = 0$ , donc le théorème des fonctions implicites ne s'applique dans aucune de ses deux versions en $(1,0)$ et $(-1,0)$ . 

L'ensemble des points du plan de coordonnées $(x,y)$ tel que $F(x,y)=0$ est représenté sur la figure 21. La courbe implicite d'équation $F(x,y)=0$ est connue sous le nom de courbe du bicorne $^{(89)}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/55daab5860781e31ac6a2757cc953a0d5e8cbbcef513c8c19249031393aa1aea.jpg)



Fig. 21 La courbe du bicorne.


## 11.6.2 Étude des courbes implicites du plan

Le théorème des fonctions implicites permet d'obtenir une condition pour qu'une courbe implicite du plan admette une représentation cartésienne au voisinage d'un de ses points. Avant de l'énoncer, nous devons définir la notion de point régulier pour une courbe implicite. 

DÉFINITION 11.22 (Point régulier d'une courbe implicite)
Soit F une application de classe $C^{1}$ définie sur un ouvert U de $R^{2}$ et à valeurs dans R. Un point $(x_{0}, y_{0})$ de la courbe implicite du plan d'équation $F(x, y) = 0$ est dit régulier si $\nabla F(x_{0}, y_{0}) \neq 0$ . Dans le cas contraire, on dit que le point est singulier. 

## Exemples

1. Le Folium de Descartes $^{(90)}$ est la courbe implicite du plan d'équation $x^{3} + y^{3} - 3cxy = 0$ où $c \in R^{*}$ . L'application $F: (x, y) \in \mathbb{R}^{2} \mapsto x^{3} + y^{3} - 3cxy$ est de classe $C^{\infty}$ sur $R^{2}$ et pour tout $(x, y) \in \mathbb{R}^{2}$ on a 

$$
\nabla F (x, y) = \binom{\partial_ {x} F (x, y)}{\partial_ {y} F (x, y)} = \binom{3 (x ^ {2} - c)}{3 (y ^ {2} - c)}.
$$

Si $c < 0$ , le gradient de $F$ ne s'annule jamais et si $c > 0$ le gradient de $F$ s'annule pour $(x, y) \in \{-\sqrt{c}, \sqrt{c}\}^2$ mais ces points n'appartiennent pas à la courbe implicite d'équation $F(x, y) = 0$ . On en déduit que tous les points du Folium de Descartes sont des points réguliers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/68bb6f894042e0c4f21a5cbdaa6063d94117dcc132a5f87fe49f01106460e8f9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/17391c6044b35c78a12be8868df80c3092702333d9bd766cd94ec6e3e381526b.jpg)



Fig. 22 Folium de Descartes à gauche et Cissoïde de Dioclès à droite.


2. La Cissoïde de Dioclès $^{(91)}$ est la courbe implicite du plan d'équation $x^{3} + xy^{2} - cy = 0$ où $c \in R^{*}$ . L'application $F: (x, y) \in \mathbb{R}^{2} \mapsto x^{3} + xy^{2} - cy$ est de classe $C^{\infty}$ sur $R^{2}$ et pour tout $(x, y) \in \mathbb{R}^{2}$ on a 

$$
\nabla F (x, y) = \binom{\partial_ {x} F (x, y)}{\partial_ {y} F (x, y)} = \binom{3 x ^ {2} + y ^ {2}}{3 (x - c) y}.
$$

La première composante de $\nabla F$ ne s'annule que pour $x = y = 0$ . Pour ces valeurs, la seconde composante est nulle et comme $F(0,0) = 0$ , le point de coordonnées $(0,0)$ appartient à la courbe. On en déduit que l'origine est l'unique point singulier de la Cissoïde de Dioclès. 

## Remarques

1. Nous disposons de deux notions de points réguliers pour une courbe. L'une pour les courbes paramétrées (voir la définition 11.11 p. 745), l'autre pour les courbes implicites. On prendra garde au fait qu'un point d'une courbe peut être régulier pour l'une de ces deux définitions et singulier pour l'autre. Par exemple, dans le plan la droite d'équation $y = x$ peut être vue comme une courbe implicite d'équation $F(x, y) = 0$ où $F: (x, y) \in \mathbb{R}^2 \mapsto x - y$ et tous les points de cette courbe implicite sont réguliers. Cette même droite peut être décrite comme une courbe paramétrée dont un paramétrage est $\varphi: t \in \mathbb{R} \mapsto (t^3, t^3)$ et l'origine est un point singulier pour l'arc paramétré $\varphi$ . 

2. Dans le plan, une courbe cartésienne d'équation $y = f(x)$ peut être décrite comme une courbe paramétrée dont un paramétrage est $\varphi : t \mapsto (t, f(t))$ . Tous les points de cette courbe paramétrée sont réguliers (voir la remarque p. 799). Cette même courbe cartésienne peut être également décrite comme une courbe implicite d'équation $F(x, y) = 0$ où $F : (x, y) \mapsto y - f(x)$ . Le gradient de $F$ qui est l'application $(x, y) \mapsto (-f'(x), 1)$ ne s'annulant jamais, tous les points de cette courbe implicite sont réguliers. Ainsi, tous les points d'une courbe cartésienne sont réguliers, aussi bien au sens de points réguliers d'une courbe paramétrée qu'au sens de points réguliers d'une courbe implicite. 

Exercice 11.10 Montrer que le point de coordonnées (2,1) est un point régulier de la courbe implicite du plan d'équation $x^{2} + y^{4} - 3xy + x = 1$ . 

Le résultat suivant indique qu'au voisinage d'un point régulier, une courbe implicite du plan admet une représentation cartésienne. 

PROPOSITION 11.16 Soit $F$ une application de classe $\mathcal{C}^{1}$ définie sur un ouvert $U$ de $\mathbb{R}^{2}$ et à valeurs dans $\mathbb{R}$ . Au voisinage de tout point régulier, la courbe implicite de $\mathbb{R}^{2}$ d'équation $F(x,y)=0$ admet une représentation cartésienne de la forme $y=f(x)$ ou de la forme $x=f(y)$ où $f$ désigne une fonction de $\mathbb{R}$ dans $\mathbb{R}$ . 

Démonstration Soit $M_0 = (a, b)$ un point régulier de la courbe implicite $C$ d'équation $F(x, y) = 0$ . On a $F(a, b) = 0$ et l'une des dérivées partielles de $F$ en $(a, b)$ est non nulle. Supposons dans un premier temps qu'il s'agisse de la deuxième dérivée partielle et appliquons le théorème des fonctions implicites (théorème 11.2) : il existe un intervalle ouvert $I$ de $\mathbb{R}$ contenant $a$ , un intervalle ouvert $J$ de $\mathbb{R}$ contenant $b$ avec $I \times J \subset U$ et une unique application $f$ de $I$ dans $J$ de classe $\mathcal{C}^k$ tels que 

$$
\forall (x, y) \in I \times J \quad \left(F (x, y) = 0 \quad \Longleftrightarrow \quad y = f (x)\right).
$$

Cette équivalence signifie qu'au voisinage de $M_{0}$ , la courbe implicite d'équation $F(x,y)=0$ coïncide avec la courbe cartésienne d'équation $y=f(x)$ . 

Si $\partial_y F(a, b) = 0$ alors, comme le point $M_0$ est régulier, on a nécessairement $\partial_x F(a, b) \neq 0$ et on peut appliquer le théorème 11.3. Un raisonnement similaire au précédent, où le rôle des variables $x$ et $y$ est échangé, permet d'établir qu'au voisinage du point $M_0$ , la courbe implicite d'équation $F(x, y) = 0$ coïncide avec une courbe cartésienne dont l'équation est de la forme $x = f(y)$ où $f$ désigne une fonction de $\mathbb{R}$ dans $\mathbb{R}$ . 

Le théorème des fonctions implicites permet également de préciser l'allure d'une courbe implicite au voisinage d'un point régulier. Nous allons illustrer cela sur un exemple. 

Exemple Considérons la courbe implicite C du plan d'équation $F(x,y)=0$ où $F:(x,y)\in\mathbb{R}^{2}\mapsto x^{2}+y^{4}-3xy+x-1$ . Nous avons établi au cours de l'exercice 11.10 que le point $M_{0}$ de coordonnées (2,1) est un point régulier de la courbe C et que pour tout $(x,y)\in\mathbb{R}^{2}$ on a $\partial_{x}F(x,y)=2x-3y+1$ et $\partial_{y}F(x,y)=4y^{3}-3x$ . Étudions l'allure de la courbe C au voisinage de $M_{0}$ . 

L'application $F$ est de classe $\mathcal{C}^{\infty}$ et $\partial_y F(2,1) = -2 \neq 0$ donc, d'après le théorème des fonctions implicites, il existe un intervalle ouvert $I$ contenant 2, un intervalle ouvert $J$ contenant 1 et une unique application $f$ de $I$ dans $J$ de classe $\mathcal{C}^{\infty}$ tels que au voisinage du point $M_0$ , la courbe implicite $C$ coïncide avec la courbe cartésienne d'équation $y = f(x)$ . Pour préciser l'allure de la courbe $C$ au voisinage du point $M_0$ , déterminons un développement limité de l'application $f$ au voisinage de $x = 2$ . 

D'après le théorème 11.2, pour tout $x \in I$ on a $F(x, f(x)) = 0$ . En dérivant les deux membres de cette égalité par rapport à $x$ , on obtient : 

$$
\partial_ {x} F (x, f (x)) + f ^ {\prime} (x) \partial_ {y} F (x, f (x)) = 0.
$$

On en déduit que 

$$
f ^ {\prime} (2) = - \frac {\partial_ {x} F (2 , 1)}{\partial_ {y} F (2 , 1)} = 1.
$$

En dérivant une nouvelle fois par rapport à $x$ , on obtient : 

$$
\begin{array}{r} \partial_ {x x} ^ {2} F (x, f (x)) + 2 f ^ {\prime} (x) \partial_ {x y} ^ {2} F (x, f (x)) + f ^ {\prime \prime} (x) \partial_ {y} F (x, f (x)) \\ + f ^ {\prime} (x) ^ {2} \partial_ {y y} ^ {2} F (x, f (x)) = 0. \end{array}
$$

En prenant $x = 2$ dans cette égalité, on en déduit que $f''(2) = 4$ . L'application $f$ étant de classe $\mathcal{C}^{\infty}$ sur $I$ , elle admet un développement limité à l'ordre 2 donné par la formule de Taylor-Young $^{(92)}$ : 

$$
\begin{array}{c} f (x) = f (2) + (x - 2)   f ^ {\prime} (2) + \frac {1}{2} (x - 2) ^ {2}   f ^ {\prime \prime} (2) + \mathcal {O} _ {2} ((x - 2) ^ {2}) \\ = 1 + (x - 2) + 2 (x - 2) ^ {2} + \mathcal {O} _ {2} ((x - 2) ^ {2}). \end{array}
$$

On en déduit $^{(93)}$ que la tangente à la courbe C au point (2,1) a pour équation y = x - 1 et que la courbe est au-dessus de sa tangente. On en déduit aussi qu'au voisinage du point (2,1), la courbe est « proche » de la représentation graphique de la fonction polynomiale $p: x \mapsto 1 + (x - 2) + 2(x - 2)^{2}$ . On peut visualiser la courbe C, sa tangente et le graphe de l'application p avec MAPLE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/d82b6828d66f22afca1c0abe53a2808380607f14e189bbcb5eb84dc73c03401a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/db6d48b8e03765a13bcf684e04529cf6797391a931901eeb6a8655513d2f4352.jpg)



Plus généralement, la proposition 11.16 et le théorème des fonctions implicites permettent d'exploiter les résultats introduits pour l'étude des courbes cartésiennes dans le plan afin d'étudier localement les courbes implicites.


Exercice 11.11 On s'intéresse dans cet exercice à la courbe implicite C d'équation $F(x, y) = 0$ où $F: (x, y) \in \mathbb{R}^2 \mapsto \sin(x) - \sin(y) + 2x - y$ . 

1 - Montrer que l'on peut appliquer le théorème des fonctions implicites à $F$ en $(0,0)$ et en déduire qu'il existe une fonction $f$ telle qu'au voisinage de l'origine la courbe $C$ est le graphe de $f$ . 

2 - Calculer $f(0)$ , $f'(0)$ et $f''(0)$ et déterminer le développement limité à l'ordre 2 de $f$ au point $x = 0$ . 

3 - Dessiner l'allure de la courbe C au voisinage de l'origine. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/1b6b861036afacf11513234e44f1e460542fbd1eb678285d0ddef26e6ace18bb.jpg)



Fig. 23 Le vecteur gradient est orthogonal au vecteur tangent.


## Vecteur gradient et courbes de niveau

Nous avons défini p. 728 les courbes de niveau d'une surface cartésienne S d'équation $z = F(x, y)$ où F désigne une application de classe $C^{1}$ définie sur un ouvert U de $R^{2}$ et à valeurs dans R, comme étant les courbes implicites du plan d'équation $F(x, y) = K$ où K désigne un réel fixé. La proposition suivante, qui est une conséquence du théorème des fonctions implicites, exprime le fait que le vecteur gradient $\nabla F(x_{0}, y_{0}) \in \mathbb{R}^{2}$ en un point $(x_{0}, y_{0})$ d'une courbe de niveau de la surface S est orthogonal au vecteur tangent à la courbe en ce point, voir la figure 23. 

PROPOSITION 11.17 Soit $F$ une application de classe $\mathcal{C}^1$ définie sur un ouvert $U$ de $\mathbb{R}^2$ et à valeurs dans $\mathbb{R}$ . Le vecteur gradient $\nabla F(x_0, y_0)$ en un point régulier $M_0 = (x_0, y_0)$ de la courbe implicite d'équation $F(x, y) = K$ (où $K \in \mathbb{R}$ ) est orthogonal au vecteur tangent à la courbe en ce point. 

Démonstration Notons C la courbe implicite d'équation $F(x,y)=K$ où $K\in R$ . D'après la proposition 11.16, le point $M_{0}=(x_{0},y_{0})$ étant un point régulier, la courbe implicite C admet au voisinage de $M_{0}$ une représentation cartésienne de la forme $y=f(x)$ ou de la forme $x=f(y)$ où f est une fonction de R dans R de classe $C^{1}$ . Supposons que l'on ait $y=f(x)$ (le raisonnement est analogue dans l'autre cas, il suffit d'échanger les rôles de x et de y); d'après la relation (17) p. 812 on a 

$$
f ^ {\prime} (x _ {0}) = - \frac {\partial_ {x} F (x _ {0} , y _ {0})}{\partial_ {y} F (x _ {0} , y _ {0})}.\tag{18}
$$

La tangente à la courbe cartésienne d'équation $y = f(x)$ en $(x_{0}, y_{0})$ est dirigée par le vecteur $^{(94)}$ 

$$
\mathbf {u} = \binom{1}{f ^ {\prime} (x _ {0})},
$$

et le gradient de $F$ en $(x_0, y_0)$ est 

$$
\mathbf {v} = \binom{\partial_ {x} F (x _ {0}, y _ {0})}{\partial_ {y} F (x _ {0}, y _ {0})}.
$$

Pour établir le résultat énoncé, il faut montrer que le produit scalaire u · v est nul. On a 

$$
\mathbf {u} \cdot \mathbf {v} = \partial_ {x} F (x _ {0}, y _ {0}) + f ^ {\prime} (x _ {0}) \partial_ {y} F (x _ {0}, y _ {0})
$$

et cette quantité est nulle d'après la relation (18). 

## Remarques

1. Selon les valeurs du réel $K$ , la courbe implicite d'équation $F(x,y)=K$ peut être l'ensemble vide. C'est par exemple le cas pour $F:(x,y)\in\mathbb{R}^{2}\mapsto x^{2}+y^{2}$ si $K<0$ . 

2. La proposition 11.17 indique que « les gradients sont orthogonaux aux courbes de niveau d'une fonction ». Ainsi, en observant une carte topographique contenant des courbes de niveau, on peut en déduire que les lignes de plus grandes pentes (dirigées par les gradients) sont orthogonales à ces lignes de niveau. 

## 11.6.3 Théorème des fonctions implicites pour des fonctions de $\mathbb{R}^{n + q}$ dans $\mathbb{R}^q$

Le théorème des fonctions implicites énoncé p. 810 pour les fonctions $F$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ , qui indique à quelles conditions on peut exprimer les solutions de l'équation $F(x,y)=0$ sous la forme $y=f(x)$ , admet une généralisation aux fonctions de $\mathbb{R}^{m}$ dans $\mathbb{R}^{q}$ lorsque $m>q$ . Cette généralisation du théorème des fonctions implicites donne les conditions permettant d'expliciter $q$ variables $y_{1},\ldots,y_{q}$ en fonction de $n$ autres $x_{1},\ldots,x_{n}$ à partir de $q$ relations de la forme: 

$$
\left\{ \begin{array}{c} F _ {1} (x _ {1}, \ldots , x _ {n}, y _ {1}, \ldots , y _ {q}) = 0 \\ F _ {2} (x _ {1}, \ldots , x _ {n}, y _ {1}, \ldots , y _ {q}) = 0 \\ \vdots \\ F _ {q} (x _ {1}, \ldots , x _ {n}, y _ {1}, \ldots , y _ {q}) = 0 \end{array} \right.\tag{19}
$$

## Le théorème des fonctions implicites dans le cas d'une application linéaire F

Avant de considérer le cas général, commençons par nous intéresser au cas où le système (19) est un système linéaire, c'est-à-dire un système de la forme 

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1, n + q} x _ {n + q} = 0 \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2, n + q} x _ {n + q} = 0 \\ a _ {q 1} x _ {1} + a _ {q 2} x _ {2} + \dots + a _ {q, n + q} x _ {n + q} = 0 \end{array} \right.\tag{20}
$$

où $a_{ij}, (i,j) \in \{1,\ldots,q\} \times \{1,\ldots,n+q\}$ désignent $q(n+q)$ réels. 

En désignant par $F$ l'application linéaire de $\mathbb{R}^{n+q}$ dans $\mathbb{R}^q$ où $(n,q)\in\mathbb{N}^*\times\mathbb{N}^*$ dont les $q$ applications composantes $F_1,\ldots,F_q$ sont les applications linéaires 

$$
F _ {i}: \mathbf {x} \in \mathbb {R} ^ {n + q} \longmapsto a _ {i 1} x _ {1} + a _ {i 2} x _ {2} + \dots + a _ {i, n + q} x _ {n + q} \in \mathbb {R},
$$

le système (20) est bien de la forme (19). 

Ce système est un système sous-abondant c'est-à-dire qu'il possède plus d'inconnues $(n+q)$ que d'équations $(q)$ . D'après le théorème de Rouché-Fontené $^{(95)}$ , on sait que si le rang de ce système linéaire est égal à q alors il admet une infinité de solutions et grâce à la méthode d'élimination de Gauss $^{(96)}$ , on peut exprimer q des inconnues en fonction des n autres. Plus précisément, si on suppose $^{(97)}$ que ce sont les q dernières colonnes de la matrice $A = (a_{ij})_{i \in \{1,\ldots,q\}, j \in \{1,\ldots,n+q\}}$ qui ne sont pas liées alors on peut utiliser les inconnues $x_{n+1}, \ldots, x_{n+q}$ comme « inconnues principales » et écrire le système (20) sous la forme : 

$$
\left\{ \begin{array}{l} a _ {1, n + 1} x _ {n + 1} + a _ {1, n + 2} x _ {n + 2} + \dots + a _ {1, n + q} x _ {n + q} = - a _ {1 1} x _ {1} - a _ {1 2} x _ {2} - \ldots + a _ {1 n} x _ {n} \\ a _ {2, n + 1} x _ {n + 1} + a _ {2, n + 2} x _ {n + 2} + \dots + a _ {2, n + q} x _ {n + q} = - a _ {2 1} x _ {1} - a _ {2 2} x _ {2} - \ldots + a _ {2 n} x _ {n} \\ a _ {q, n + 1} x _ {n + 1} + a _ {q, n + 2} x _ {n + 2} + \dots + a _ {q, n + q} x _ {n + q} = - a _ {q 1} x _ {1} - a _ {q 2} x _ {2} - \ldots + a _ {q n} x _ {n} \end{array} \right.
$$

Ce système est, sous les hypothèses mentionnées, un système de Cramer $^{(98)}$ et possède donc pour chaque valeur de $\overline{\mathbf{x}} = (x_{1}, \ldots, x_{n}) \in \mathbb{R}^{n}$ , une unique solution $\overline{\mathbf{y}} = (x_{n+1}, \ldots, x_{n+q}) \in \mathbb{R}^{q}$ que la méthode d'élimination de Gauss permet d'exprimer en fonction des valeurs de $(x_{1}, \ldots, x_{n}) \in \mathbb{R}^{n}$ . En d'autres termes, on vient d'établir que si F est une application linéaire de $R^{n} \times R^{q} = R^{n+q}$ dans $R^{q}$ telle que $F(x_{1}, \ldots, x_{n+q}) = 0$ et 

$$
\det \left( \begin{array}{c c c c} a _ {1, n + 1} & a _ {1, n + 2} & \dots & a _ {1, n + q} \\ a _ {2, n + 1} & a _ {2, n + 2} & \dots & a _ {2, n + q} \\ \vdots & \vdots & & \vdots \\ a _ {q, n + 1} & a _ {q, n + 2} & \dots & a _ {q, n + q} \end{array} \right) \neq 0
$$

alors il existe une unique application linéaire $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}^{q}$ tel que 

$$
\forall (\overline {{\mathbf {x}}}, \overline {{\mathbf {y}}}) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {q} \quad \left(F (\overline {{\mathbf {x}}}, \overline {{\mathbf {y}}}) = 0 \quad \Longleftrightarrow \quad \overline {{\mathbf {y}}} = f (\overline {{\mathbf {x}}})\right).
$$

Exemple Intéressons-nous au système linéaire 

$$
\left\{ \begin{array}{c} 2 x _ {1} + 3 x _ {2} - x _ {3} = 0 \\ x _ {1} + x _ {2} + x _ {3} = 0 \end{array} \right.\tag{21}
$$

qui s'écrit $F(x_{1}, x_{2}, x_{3}) = 0$ où 

$$
F: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto (2 x _ {1} + 3 x _ {2} - x _ {3}, x _ {1} + x _ {2} + x _ {3}) \in \mathbb {R} ^ {2}
$$

et sous la forme matricielle Ax = 0 où 

$$
\mathrm{A} = \left( \begin{array}{c c c} 2 & 3 & - 1 \\ 1 & 1 & 1 \end{array} \right) \quad \text {et} \quad \mathbf {x} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right).
$$

La matrice A est de rang 2 et on peut récrire le système (21) sous la forme 

$$
\left\{ \begin{array}{c} 3 x _ {2} - x _ {3} = - 2 x _ {1} \\ x _ {2} + x _ {3} = - x _ {1} \end{array} . \right.
$$

Pour chaque réel $x_{1}$ fixé, ce système est un système de Cramer dont la solution est $x_{2} = -\frac{3}{4} x_{1}, x_{3} = -\frac{1}{3} x_{1}$ . Ainsi, pour tout $(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3}$ , 

$$
\left(\mathrm{Ax} = \mathbf {0} \iff F (x _ {1}, x _ {2}, x _ {3}) = 0 \iff (x _ {2}, x _ {3}) = f (x _ {1})\right)
$$

$\mathrm{ou} f: x_1 \in \mathbb{R} \mapsto \left(-\frac{3}{4} x_1, -\frac{1}{4} x_1\right) \in \mathbb{R}^2.$ 

## Le théorème des fonctions implicites dans le cas général

Le théorème suivant étend au cas d'une fonction $F$ quelconque le résultat obtenu dans le cas où $F$ est une application linéaire. On notera toutefois une différence notable : la relation $\mathbf{y} = f(\mathbf{x})$ n'est plus valable que localement. 

THÉORÈME 11.4 (Théorème des fonctions implicites)
Soient F une application de classe $\mathcal{C}^k$ ( $k \in \mathbb{N}^* \cup \{\infty\}$ ) définie sur un ouvert U de $\mathbb{R}^n \times \mathbb{R}^q$ , à valeurs dans $\mathbb{R}^q$ et (a, b) un élément de U.
Si $F(\mathbf{a}, \mathbf{b}) = \mathbf{0}$ et si $\det \begin{pmatrix} \frac{\partial F_1}{\partial y_1}(\mathbf{a}, \mathbf{b}) & \frac{\partial F_1}{\partial y_q}(\mathbf{a}, \mathbf{b}) \\ \vdots & \vdots \\ \frac{\partial F_q}{\partial y_1}(\mathbf{a}, \mathbf{b}) & \frac{\partial F_q}{\partial y_q}(\mathbf{a}, \mathbf{b}) \end{pmatrix} \neq 0,$ alors il existe :
- un ouvert V de $\mathbb{R}^n$ contenant a,
- un ouvert W de $\mathbb{R}^q$ contenant b avec $V \times W \subset U$ ,
- et une unique application $f \in \mathcal{C}^k(V, W)$ tels que pour tout $(\mathbf{x}, \mathbf{y}) \in V \times W$ $F(\mathbf{x}, \mathbf{y}) = 0 \iff \mathbf{y} = f(\mathbf{x}).$ En particulier, on a $f(\mathbf{a}) = \mathbf{b}$ et $F(\mathbf{x}, f(\mathbf{x})) = 0$ pour tout $\mathbf{x} \in V$ . 

Démonstration Nous allons généraliser le raisonnement qui a permis de démontrer le théorème 11.2 et qui correspondait au cas $n=1$ et $q=1$ . Considérons l'application $G$ de $U$ dans $\mathbb{R}^{n}\times\mathbb{R}^{q}$ définie pour $(\mathbf{x},\mathbf{y})\in U$ par $G(\mathbf{x},\mathbf{y})=(\mathbf{x},F(\mathbf{x},\mathbf{y}))$ . D'après les hypothèses, cette application est de classe $\mathcal{C}^{k}$ et son jacobien en $(\mathbf{a},\mathbf{b})$ vaut $^{(99)}$ 

$$
\mathcal {J} _ {G} (\mathbf {a}, \mathbf {b}) = \det \left( \begin{array}{c c} \mathrm{Id} _ {n} & \mathrm{M} _ {1} \\ 0 & \mathrm{M} _ {2} \end{array} \right) = \det (\mathrm{M} _ {2}),
$$

où $Id_{n}$ désigne la matrice identité de taille n et où les matrices $M_{1} \in M_{qn}$ et $M_{2} \in M_{q}$ ont pour termes généraux respectifs $\partial_{x_{j}} F_{i}(\mathbf{a}, \mathbf{b})$ et $\partial_{y_{j}} F_{i}(\mathbf{a}, \mathbf{b})$ . 

Par hypothèse, $\det(M_2)$ est non nul et par conséquent il en est de même de $\mathcal{J}_G(\mathbf{a},\mathbf{b})$ . Le théorème d'inversion locale $^{(100)}$ assure donc l'existence d'un voisinage $U_1$ de $(\mathbf{a},\mathbf{b})$ et d'un voisinage $V_1$ de $G(\mathbf{a},\mathbf{b}) = (\mathbf{a},\mathbf{0})$ tel que l'application $G$ soit un $\mathcal{C}^k$ -difféomorphisme de $U_1$ sur $V_1$ . On peut supposer $^{(101)}$ que $U_1 = V \times W$ et que $V_1 = W \times Z$ où $V, W$ et $Z$ désignent respectivement des voisinages de $\mathbf{a} \in \mathbb{R}^n$ , $\mathbf{b} \in \mathbb{R}^q$ et $0 \in \mathbb{R}$ . 

Notons $G^{-1} : (\chi, \zeta) \in V \times Z \mapsto (G_1^{-1}(\chi, \zeta), G_2^{-1}(\chi, \zeta)) \in V \times W$ la bijection réciproque de $G$ . Puisque $G(\mathbf{a}, \mathbf{b}) = (\mathbf{a}, \mathbf{0})$ , on a 

$$
G _ {1} ^ {- 1} (\mathbf {a}, \mathbf {0}) = \mathbf {a} \quad \text { et } \quad G _ {2} ^ {- 1} (\mathbf {a}, \mathbf {0}) = \mathbf {b}.
$$

De plus, pour tout $(\chi, \zeta) \in V \times Z$ , on a 

$$
\begin{array}{r l} & (\chi , \zeta) = G \left(G ^ {- 1} (\chi , \zeta)\right) = G \left(G _ {1} ^ {- 1} (\chi , \zeta), G _ {2} ^ {- 1} (\chi , \zeta)\right) \\ & \qquad = \left(G _ {1} ^ {- 1} (\chi , \zeta), F \big (G _ {1} ^ {- 1} (\chi , \zeta), G _ {2} ^ {- 1} (\chi , \zeta) \big)\right) \end{array}
$$

ce qui indique que $G_1^{-1} : (\chi, \zeta) \in V \times Z \mapsto \chi \in V$ et que 

$$
\forall (\chi , \zeta) \in V \times Z \quad F \bigl (\chi , G _ {2} ^ {- 1} (\chi , \zeta) \bigr) = \zeta .\tag{22}
$$

On déduit de ce qui précède que pour tout $(\mathbf{x},\mathbf{y})\in V\times W$ , on a les équivalences 

$$
\begin{array}{r c l} F (\mathbf {x}, \mathbf {y}) = \mathbf {0} & \Longleftrightarrow & G (\mathbf {x}, \mathbf {y}) = (\mathbf {x}, \mathbf {0}) \qquad \Longleftrightarrow (\mathbf {x}, \mathbf {y}) = G ^ {- 1} (\mathbf {x}, \mathbf {0}) \\ & \Longleftrightarrow & (\mathbf {x}, \mathbf {y}) = (G _ {1} ^ {- 1} (\mathbf {x}, \mathbf {0}), G _ {2} ^ {- 1} (\mathbf {x}, \mathbf {0})) \\ & \Longleftrightarrow & (\mathbf {x}, \mathbf {y}) = (\mathbf {x}, G _ {2} ^ {- 1} (\mathbf {x}, \mathbf {0})) \quad \Longleftrightarrow \mathbf {y} = G _ {2} ^ {- 1} (\mathbf {x}, \mathbf {0}). \end{array}
$$

On peut donc en conclure qu'il existe un ouvert $V$ de $\mathbb{R}^{n}$ contenant $\mathbf{a}$ , un ouvert $W$ de $\mathbb{R}^{q}$ contenant $\mathbf{b}$ avec $V \times W \subset U$ , et une unique application $f: \mathbf{x} \in V \mapsto G_{2}^{-1}(\mathbf{x}, \mathbf{0}) \in W$ de classe $\mathcal{C}^{k}$ tels que pour tout $(\mathbf{x}, \mathbf{y}) \in V \times W$ 

$$
F (\mathbf {x}, \mathbf {y}) = 0 \quad \Longleftrightarrow \quad \mathbf {y} = f (\mathbf {x}).
$$

De plus, on a $f(\mathbf{a}) = G_2^{-1}(\mathbf{a}, \mathbf{0}) = \mathbf{b}$ et d'après la relation (22), pour tout $\mathbf{x} \in V$ on a 

$$
F (\mathbf {x}, f (\mathbf {x})) = F (\mathbf {x}, G _ {2} ^ {- 1} (\mathbf {x}, \mathbf {0})) = \mathbf {0}.
$$

Le théorème est démontré. 

Exemple Considérons l'équation $F(x_{1}, x_{2}, x_{3}) = 0$ où 

$$
F: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto \left(2 x _ {1} + 3 x _ {2} - x _ {3} \cos (x _ {3}), x _ {1} + x _ {2} + x _ {3}\right) \in \mathbb {R} ^ {2}
$$

et montrons qu'il existe un voisinage $V$ de 0 dans $\mathbb{R}$ et un voisinage $W$ de $(0,0)$ dans $\mathbb{R}^2$ tel que pour tout réel $x_1$ fixé dans $V$ , l'équation admet une unique solution $(x_2, x_3)$ dans $W$ . 

Utilisons le théorème 11.4 avec $n=1$ et $q=2$ ; l'application $F$ est de classe $\mathcal{C}^{\infty}$ sur l'ouvert $U=\mathbb{R}^{3}$ , on a $F(0,0,0)=\mathbf{0}$ et 

$$
\det \left( \begin{array}{c c} \frac {\partial F _ {1}}{\partial x _ {2}} (0, 0, 0) & \frac {\partial F _ {1}}{\partial x _ {3}} (0, 0, 0) \\ \frac {\partial F _ {2}}{\partial x _ {2}} (0, 0, 0) & \frac {\partial F _ {2}}{\partial x _ {3}} (0, 0, 0) \end{array} \right) = \det \left( \begin{array}{c c} 3 & - 1 \\ 1 & 1 \end{array} \right) = 4 \neq 0.
$$

Le théorème 11.4 assure l'existence d'un ouvert $V$ dans $\mathbb{R}$ contenant 0, d'un ouvert $W$ de $\mathbb{R}^{2}$ contenant $(0,0)$ et d'une unique application $f$ définie sur $V$ et à valeurs dans $W$ telle que pour tout $(x_{1},(x_{2},x_{3}))\in V\times W$ on ait 

$$
F (x _ {1}, x _ {2}, x _ {3}) = 0 \quad \Longleftrightarrow \quad (x _ {2}, x _ {3}) = f (x _ {1}).
$$

Autrement dit, pour tout $x_1 \in V$ fixé, il existe un unique couple $(x_2, x_3) \in W$ (donné par $(x_2, x_3) = f(x_1)$ ) solution de l'équation $F(x_1, x_2, x_3) = \mathbf{0}$ . 

On remarquera avec cet exemple que le théorème des fonctions implicites est un théorème d'existence et qu'il est en pratique souvent impossible d'expliciter l'application f. Le théorème des fonctions implicites indique à quelles conditions une équation de la forme $F(\mathbf{x},\mathbf{y}) = \mathbf{0}$ admet au voisinage de $(\mathbf{a},\mathbf{b})$ une unique solution y de la forme $\mathbf{y} = f(\mathbf{x})$ mais ne fournit pas explicitement l'application f. Il ne fournit pas non plus d'information sur les ouverts V et W sur lesquels l'équivalence a lieu. On sait seulement que $f(\mathbf{a}) = \mathbf{b}$ et que $F(\mathbf{x}, f(\mathbf{x})) = \mathbf{0}$ dans un voisinage de a. Ces deux informations permettent toutefois de connaître toutes les dérivées partielles de l'application f en a, et par conséquent d'obtenir des développements limités pour f au voisinage de a. 

Exemple Considérons à nouveau l'équation $F(x_{1},x_{2},x_{3})=\mathbf{0}$ où 

$$
F: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto \left(2 x _ {1} + 3 x _ {2} - x _ {3} \cos (x _ {3}), x _ {1} + x _ {2} + x _ {3}\right) \in \mathbb {R} ^ {2}.
$$

Nous avons vu qu'il existe une unique application $f$ définie sur un voisinage $V$ de 0 et à valeurs dans un voisinage $W$ de $(0,0)$ telle que pour tout $(x_{1},(x_{2},x_{3}))$ dans $V\times W$ , on ait 

$$
F (x _ {1}, x _ {2}, x _ {3}) = 0 \quad \Longleftrightarrow \quad (x _ {2}, x _ {3}) = f (x _ {1}).
$$

D'après le théorème des fonctions implicites, on sait que $f(0) = (0,0)$ et $F(x,f(x)) = 0$ pour tout $x \in V$ . En notant $f_1$ et $f_2$ (resp. $F_1$ et $F_2$ ) les deux applications coordonnées de $f$ (resp. de $F$ ), on a $f_1(0) = 0$ , $f_2(0) = 0$ et 

$$
\forall x _ {1} \in V \quad \left(F _ {1} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) = 0 \text {   et   } F _ {2} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) = 0\right).
$$

En dérivant les deux membres de ces égalités par rapport à $x_{1}$ , on obtient 

$$
\begin{array}{r c l} \partial_ {1} F _ {1} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) & + & f _ {1} ^ {\prime} (x _ {1}) \partial_ {2} F _ {1} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) \\ & + & f _ {2} ^ {\prime} (x _ {1}) \partial_ {3} F _ {1} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) = 0 \end{array}
$$

et 

$$
\begin{array}{r c l} \partial_ {1} F _ {2} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) & + & f _ {1} ^ {\prime} (x _ {1}) \partial_ {2} F _ {2} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) \\ & + & f _ {2} ^ {\prime} (x _ {1}) \partial_ {3} F _ {2} (x _ {1}, f _ {1} (x _ {1}), f _ {2} (x _ {1})) = 0. \end{array}
$$

$$
\text { Or } \partial_ {1} F _ {1} (x _ {1}, x _ {2}, x _ {3}) = 2, \partial_ {2} F _ {1} (x _ {1}, x _ {2}, x _ {3}) = 3,
$$

$$
\partial_ {3} F _ {1} (x _ {1}, x _ {2}, x _ {3}) = - \cos (x _ {3}) + x _ {3} \sin (x _ {3})
$$

et $\partial_1F_2(x_1,x_2,x_3) = 1$ , $\partial_2F_2(x_1,x_2,x_3) = 1$ , $\partial_3F_3(x_1,x_2,x_3) = 1$ . Comme $f_{1}(0) = f_{2}(0) = 0$ , en $x_{1} = 0$ les équations précédentes s'écrivent 

$$
\left\{ \begin{array}{c} 2 + 3 f _ {1} ^ {\prime} (0) - f _ {2} ^ {\prime} (0) = 0 \\ 1 + f _ {1} ^ {\prime} (0) + f _ {2} ^ {\prime} (0) = 0 \end{array} \right..
$$

Le système obtenu est un système linéaire de Cramer $^{(102)}$ dont les solutions sont $f_{1}^{\prime}(0) = -3/4$ et $f_{2}^{\prime}(0) = -1/4$ . On en déduit que le développement limité à l'ordre 1 de la fonction f au voisinage de 0 est : 

$$
f (x _ {1}) = \left(- \frac {3}{4} x _ {1} + \mathcal {O} _ {0} (x _ {1}), - \frac {1}{4} x _ {1} + \mathcal {O} _ {0} (x _ {1})\right).
$$

Une approximation de la solution de l'équation $F(x_{1}, x_{2}, x_{3}) = 0$ au voisinage de $(0, 0, 0)$ est donc $(x_{1}, -\frac{3}{4} \dot{x}_{1}, -\frac{1}{4} x_{1})$ et l'erreur commise est de l'ordre de $x_{1}$ . 

Nous avons énoncé deux versions $^{(103)}$ du théorème des fonctions implicites pour les fonctions de $R^{2}$ dans R, la première indiquant à quelles conditions les solutions de l’équation $F(x,y)=0$ s’expriment sous la forme $y=f(x)$ et la seconde à quelles conditions elles s’expriment sous la forme $x=f(y)$ . Pour ce qui est des fonctions de $R^{n+q}$ dans $R^{q}$ , il existe autant de versions du théorème des fonctions implicites que de possibilités de choisir q variables parmi $n+q$ , c’est-à-dire $C_{n+q}^{q}$ versions! Ces différentes versions s’obtiennent à partir du théorème 11.4 en échangeant le rôle de certaines variables. Nous ne donnerons pas d’énoncé général mais nous allons illustrer sur un exemple les modifications à apporter dans la pratique au théorème 11.4 pour appliquer ces variantes. 

Exemple Considérons à nouveau l'équation $F(x_{1}, x_{2}, x_{3}) = 0$ où 

$$
F: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto \left(2 x _ {1} + 3 x _ {2} - x _ {3} \cos (x _ {3}), x _ {1} + x _ {2} + x _ {3}\right) \in \mathbb {R} ^ {2}
$$

et intéressons-nous à la possibilité, au voisinage de $(0,0,0)$ , d'exprimer les solutions de l'équation sous la forme $x_{3}=f(x_{1},x_{2})$ . 

L'application $F$ est de classe $\mathcal{C}^{\infty}$ sur l'ouvert $U = \mathbb{R}^{3}$ , on a $F(0,0,0) = \mathbf{0}$ et 

$$
\det \left( \begin{array}{c c} \partial_ {1} F _ {1} (0, 0, 0) & \partial_ {2} F _ {1} (0, 0, 0) \\ \partial_ {1} F _ {2} (0, 0, 0) & \partial_ {2} F _ {2} (0, 0, 0) \end{array} \right) = \left( \begin{array}{c c} 2 & 3 \\ 1 & 1 \end{array} \right) = - 1 \neq 0.
$$

On en déduit qu'il existe un ouvert $V$ dans $\mathbb{R}$ contenant 0, un ouvert $W$ de $\mathbb{R}^{2}$ contenant $(0,0)$ et une unique application $f$ définie sur $V$ et à valeurs dans $W$ telle que pour tout $((x_{1},x_{2}),x_{3})\in W\times V$ on ait 

$$
F (x _ {1}, x _ {2}, x _ {3}) = 0 \quad \Longleftrightarrow \quad (x _ {1}, x _ {2}) = f (x _ {3}).
$$

Autrement dit, pour tout $x_3 \in V$ fixé, il existe un unique couple $(x_1, x_2) \in W$ (donné par $(x_1, x_2) = f(x_2)$ ) solution de l'équation $F(x_1, x_2, x_3) = \mathbf{0}$ . 

Il est possible sur cet exemple d'expliciter la fonction $f$ . On a 

$$
F (x _ {1}, x _ {2}, x _ {3}) = 0 \quad \Longleftrightarrow \quad \left\{ \begin{array}{l l} 2 x _ {1} + 3 x _ {2} - x _ {3} \cos (x _ {3}) = 0 \\ x _ {1} + x _ {2} + x _ {3} = 0 \end{array} \right.
$$

On peut à partir de la seconde équation exprimer $x_{2}$ en fonction de $x_{1}$ et de $x_{3}$ . En substituant la relation $x_{2} = -x_{1} - x_{3}$ dans la première équation, on obtient $x_{1} = -x_{3}(3 + \cos(x_{3}))$ et on en déduit que $x_{2} = x_{3}(2 + \cos(x_{3}))$ . On a donc 

$$
f: x _ {3} \in \mathbb {R} \longmapsto \left(- x _ {3} (3 + \cos (x _ {3})), x _ {3} (2 + \cos (x _ {3}))\right).
$$

On peut vérifier que l'on a bien $f(0) = (0,0)$ et $F(f(x_3), x_3) = (0,0)$ , comme le prévoit le théorème des fonctions implicites. 

Exercice 11.12 Pour $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ fixé, on s'intéresse à l'équation $F(x_{1}, x_{2}, x_{3}) = 0$ où 

$$
F: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \mapsto x _ {1} ^ {3} + x _ {2} ^ {3} + x _ {3} ^ {3} - x _ {3} x _ {1} - x _ {1} + x _ {2} - 2 x _ {3} + 1 \in \mathbb {R}.
$$

On note $(\mathcal{E}_{x_{1},x_{2}})$ cette équation qui a pour inconnue le réel $x_{3}$ et pour paramètres les réels $x_{1}$ et $x_{2}$ . 

1 - Montrer que $x_{3} = 1$ est une solution de l'équation $(\mathcal{E}_{0,0})$ . 

2 - Montrer que pour $(x_{1}, x_{2})$ « proche » de $(0, 0)$ , il existe une unique solution $x_{3}$ « proche » de 1 à l'équation $(\mathcal{E}_{x_{1}, x_{2}})$ . On note par la suite $f(x_{1}, x_{2})$ cette solution. 

3 - Donner un développement limité au voisinage de $(0,0)$ à l'ordre 2 de la fonction $f:(x_1,x_2)\in \mathbb{R}^2\mapsto f(x_1,x_2)$ . 

## 11.6.4 Application du théorème des fonctions implicites à l'étude des surfaces implicites dans l'espace

Le théorème des fonctions implicites permet d'obtenir une condition pour qu'une surface implicite de $\mathbb{R}^3$ admette une représentation cartésienne au voisinage d'un de ses points. Avant de l'énoncer, nous devons définir la notion de point régulier pour une surface implicite. 

DÉFINITION 11.23 (Point régulier d'une surface implicite)
Soient U un ouvert de $\mathbb{R}^3$ et $F$ une application de $U$ dans $\mathbb{R}$ différentiable. Un point $M_0 = (x_0, y_0, z_0)$ de la surface implicite d'équation $F(x, y, z) = 0$ est dit régulier si $\nabla F(x_0, y_0, z_0) \neq 0$ . Dans le cas contraire, il est dit singulier. 

Remarque Comme pour les courbes de $R^{2}$ , nous avons deux notions de points réguliers pour une surface. L'une a trait aux surfaces paramétrées (voir la définition 11.19), l'autre aux surfaces implicites. On prendra garde au fait qu'un point d'une surface décrite à la fois comme surface implicite et comme surface paramétrée peut être régulier pour l'une des deux descriptions et singulier pour l'autre. On notera toutefois qu'une surface cartésienne est toujours une surface régulière qu'elle soit considérée comme surface paramétrée ou comme surface implicite. 

Considérons un point régulier $M_0 = (x_0, y_0, z_0)$ de la surface implicite d'équation $F(x, y, z) = 0$ où $F$ désigne une fonction de classe $\mathcal{C}^1$ définie sur un ouvert $U$ de $\mathbb{R}^3$ et à valeurs dans $\mathbb{R}$ . On a $F(x_0, y_0, z_0) = 0$ et $\nabla F(x_0, y_0, z_0) \neq 0$ ce qui implique que l'une au moins des trois dérivées partielles de $F$ est non nulle en $(x_0, y_0, z_0)$ . Supposons qu'il s'agisse de la troisième dérivée partielle. Nous sommes en mesure d'appliquer le théorème 11.4 avec $m = 3$ et $q = 1$ : il existe un ouvert $V$ de $\mathbb{R}^2$ contenant $(x_0, y_0)$ , un intervalle ouvert $J$ de $\mathbb{R}$ contenant $z_0$ avec $V \times J \subset U$ et une unique application $f$ de $V$ dans $J$ de classe $\mathcal{C}^1$ tels que pour tout $((x, y), z) \in V \times J$ 

$$
F (x, y, z) = 0 \quad \Longleftrightarrow \quad z = f (x, y).
$$

Cela signifie que la surface implicite d'équation $F(x, y, z) = 0$ coïncide au voisinage de $(x_0, y_0, z_0)$ avec la surface cartésienne d'équation $z = f(x, y)$ . Dans le cas où c'est une autre dérivée partielle de $F$ en $(x_0, y_0, z_0)$ qui est non nulle, on peut adapter le raisonnement en échangeant les variables $x, y$ et $z$ . On a ainsi établi le résultat suivant. 

PROPOSITION 11.18 Soit $F$ est une application de classe $\mathcal{C}^{1}$ définie sur un ouvert $U$ de $\mathbb{R}^{3}$ et à valeurs dans $\mathbb{R}$ . Au voisinage de tout point régulier, la surface implicite d'équation $F(x,y,z)=0$ admet une représentation cartésienne de l'une des formes suivantes: $z=f(x,y)$ ou $y=f(x,z)$ ou $x=f(y,z)$ , où $f$ désigne une fonction de classe $\mathcal{C}^{1}$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ . 

Pour une surface implicite $S$ dont tous les points sont réguliers, la proposition 11.18 affirme que cette surface peut être localement représentée par une équation cartésienne d'un des types suivants: $z = f(x,y)$ ou $y = f(x,z)$ ou $x = f(y,z)$ . Mais rien n'assure que ce soit le même type de représentation en tous les points de la surface. Ainsi, il est possible qu'au voisinage d'un point $M_0 \in S$ on sache représenter la surface sous la forme $z = f_1(x,y)$ et qu'en un autre point on ne puisse le faire que sous la forme $y = f_2(x,z)$ ou $x = f_3(y,z)$ . 

Exemple Soient $F$ l'application de $\mathbb{R}^3$ dans $\mathbb{R}$ définie par 

$$
F: (x, y, z) \in \mathbb {R} ^ {3} \longmapsto (x ^ {2} + y ^ {2} + z ^ {2} + 3) ^ {2} - 1 6 (x ^ {2} + y ^ {2}),
$$

et $S$ la surface implicite de $\mathbb{R}^{3}$ d'équation $F(x,y,z)=0$ . La surface $S$ est un tore qui peut être visualisé avec MAPLE. 

>implicitplot3d((x^2+y^2+z^2+3)^2=16*(x^2+y^2), 

$$
x = - 3.. 3, y = - 3.. 3, z = - 3.. 3);
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/dbb6b837b74a89e23615765d2f401ddb087083546bc3870fb22f08ff3f3ce579.jpg)


Montrons que tous les points de la surface $S$ sont réguliers. Un point $M_0 = (x_0, y_0, z_0)$ de $S$ est un point singulier si 

$$
\nabla F (x _ {0}, y _ {0}, z _ {0}) = \left( \begin{array}{c} 4 x _ {0} (x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} - 5) \\ 4 y _ {0} (x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} - 5) \\ 4 z _ {0} (x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} + 3) \end{array} \right) = \mathbf {0}.
$$

Ses coordonnées $(x_0, y_0, z_0)$ vérifient donc 

$$
\begin{array}{r l} & (x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} + 3) ^ {2} = 1 6 (x _ {0} ^ {2} + y _ {0} ^ {2}), \\ \text { et } x _ {0} = 0 & \text { ou } x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} = 5, \\ \text { et } y _ {0} = 0 & \text { ou } x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} = 5, \\ \text { et } z _ {0} = 0 & \text { car } x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} + 3 \neq 0. \end{array}
$$

La première équation indique que $x_0, y_0$ et $z_0$ ne peuvent pas être tous nuls. On a $z_0 = 0$ (dernière équation) ce qui implique que $x_0^2 + y_0^2 = 5$ . Cela est incompatible avec la première équation. On en conclut qu'il n'existe pas de point singulier, autrement dit que tous les points du tore sont des points réguliers. D'après la proposition 11.18, il s'ensuit que la surface $S$ coïncide au voisinage de chacun de ses points avec une surface cartésienne. 

Exercice 11.13 Soit S la surface implicite d'équation $F(x, y, z) = 0$ où 

$$
F: (x, y, z) \in [ - 2, 2 ] ^ {3} \longmapsto x ^ {3} + y ^ {3} + z ^ {3} + 1 - (x + y + z + 1) ^ {3}.
$$

Montrer que tous les points de la surface S sont réguliers. 

Reprenons l'étude générale d'une surface implicite dans l'espace; considérons un point régulier $M_0 = (x_0, y_0, z_0)$ de la surface implicite de classe $\mathcal{C}^1$ de $\mathbb{R}^3$ d'équation $F(x, y, z) = 0$ et supposons $^{(104)}$ que $\partial_z F(x_0, y_0, z_0) \neq 0$ . On a vu que le théorème des fonctions implicites assure l'existence d'un ouvert $V$ de $\mathbb{R}^2$ contenant $(x_0, y_0)$ , d'un intervalle ouvert $J$ de $\mathbb{R}$ contenant $z_0$ avec $V \times J \subset U$ et d'une unique application $f$ de $V$ dans $J$ de classe $\mathcal{C}^1$ tels que pour tout $((x, y), z) \in V \times J$ 

$$
F (x, y, z) = 0 \quad \Longleftrightarrow \quad z = f (x, y).
$$

De plus, $z_0 = f(x_0, y_0)$ et pour tout $(x, y) \in V$ on a $F(x, y, f(x, y)) = 0$ . Dérivons $^{(105)}$ cette relation par rapport à $x$ et à $y$ ; on a pour tout $(x, y) \in V$ 

$$
\left\{ \begin{array}{l} \partial_ {x} F (x, y, f (x, y)) = \partial_ {1} F (x, y, f (x, y)) + \partial_ {1} f (x, y)   \partial_ {3} F (x, y, f (x, y)) = 0 \\ \partial_ {y} F (x, y, f (x, y)) = \partial_ {2} F (x, y, f (x, y)) + \partial_ {2} f (x, y)   \partial_ {3} F (x, y, f (x, y)) = 0 \end{array} \right.
$$

ce qui indique que 

$$
\partial_ {1} f (x _ {0}, y _ {0}) = - \frac {\partial_ {1} F (x _ {0} , y _ {0} , z _ {0})}{\partial_ {3} F (x _ {0} , y _ {0} , z _ {0})} \quad \text { et } \quad \partial_ {2} f (x _ {0}, y _ {0}) = - \frac {\partial_ {2} F (x _ {0} , y _ {0} , z _ {0})}{\partial_ {3} F (x _ {0} , y _ {0} , z _ {0})}.
$$

Au voisinage du point $M_0$ , la surface implicite d'équation $F(x, y, z) = 0$ coïncide avec la surface cartésienne d'équation $z = f(x, y)$ . On a vu à la p. 731, qu'un vecteur normal à la surface cartésienne d'équation $z = f(x, y)$ au point $(x_0, y_0, z_0)$ est $\mathbf{n} = (-\partial_1 f(x_0, y_0), -\partial_2 f(x_0, y_0), 1)$ . On en déduit qu'un vecteur normal à la surface implicite d'équation $F(x, y, z) = 0$ au point $(x_0, y_0, z_0)$ est 

$$
\mathbf {n} = \left( \begin{array}{c} \frac {\partial_ {1} F (x _ {0} , y _ {0} , z _ {0})}{\partial_ {3} F (x _ {0} , y _ {0} , z _ {0})} \\ \frac {\partial_ {1} F (x _ {0} , y _ {0} , z _ {0})}{\partial_ {3} F (x _ {0} , y _ {0} , z _ {0})} \\ 1 \end{array} \right) = \frac {1}{\partial_ {3} F (x _ {0} , y _ {0} , z _ {0})} \nabla F (x _ {0}, y _ {0}, z _ {0}).
$$

On a donc le résultat suivant. 

PROPOSITION 11.19 (Vecteur normal à une surface implicite) Soient $F$ est une application de classe $\mathcal{C}^1$ définie sur un ouvert $U$ de $\mathbb{R}^3$ , à valeurs dans $\mathbb{R}$ et $M_0$ un point régulier de la surface implicite $S$ d'équation $F(x,y,z)=0$ . Un vecteur normal à la surface $S$ au point $M_0$ est le vecteur $\nabla F(x_0,y_0,z_0)$ . 

On a également vu p. 731 que le plan tangent à la surface cartésienne d'équation $z = f(x, y)$ au point $M_0 = (x_0, y_0, z_0)$ est le plan passant par $M_0$ dont un vecteur normal est le vecteur $\mathbf{n} = (-\partial_1 f(x_0, y_0), -\partial_2 f(x_0, y_0), 1)$ . On en déduit que la plan tangent à la surface implicite $S$ d'équation $F(x, y, z) = 0$ en un point régulier $M_0$ de coordonnées $(x_0, y_0, z_0)$ a pour équation 

$$
\partial_ {1} F (x _ {0}, y _ {0}, z _ {0}) (x - x _ {0}) + \partial_ {2} F (x _ {0}, y _ {0}, z _ {0}) (y - y _ {0}) + \partial_ {3} F (x _ {0}, y _ {0}, z _ {0}) (z - z _ {0}) = 0.
$$

## 11.6.5 Application du théorème des fonctions implicites à l'étude des courbes implicites dans l'espace

Nous n'avons jusqu'à présent jamais étudié les courbes implicites dans $\mathbb{R}^3$ . La raison en a été donnée à la p. 720 : il est difficile d'un point de vue mathématique de définir simplement la notion de courbe implicite dans l'espace. On peut vouloir définir une courbe implicite de $\mathbb{R}^3$ comme l'intersection de deux surfaces implicites : si $S_1$ et $S_2$ sont des surfaces implicites d'équation 

$$
F _ {1} (x, y, z) = 0 \quad \text { et } \quad F _ {2} (x, y, z) = 0
$$

où $F_1$ et $F_2$ désignent deux fonctions de $\mathbb{R}^3$ dans $\mathbb{R}$ alors l'intersection des deux surfaces $S_1$ et $S_2$ admet pour représentation implicite $F(x, y, z) = 0$ où $F$ est la fonction de $\mathbb{R}^3$ dans $\mathbb{R}^2$ définie par $F: \mathbf{x} \mapsto (F_1(\mathbf{x}), F_2(\mathbf{x}))$ . Toutefois, on sait que l'intersection de deux surfaces n'est pas toujours une courbe (il suffit par exemple de considérer le cas où $S_1 = S_2$ ) ce qui ne permet pas d'envisager cette façon de définir une courbe implicite dans l'espace en toute généralité. On peut introduire la notion de point régulier d'une « courbe implicite » dans l'espace pour éviter les cas dégénérés où l'intersection de deux surfaces n'est pas une courbe au sens usuel. On dit qu'un point $\mathbf{x}_0$ de la « courbe » $C$ est régulier si $\text{rg}(\text{J}_F(\mathbf{x}_0)) = 2$ . 

## Exemples

1. Considérons deux plans $P_{1}$ et $P_{2}$ dans $R^{3}$ d'équations respectives 

$$
a _ {1} x + b _ {1} y + c _ {1} z = d _ {1} \quad \text { et } \quad a _ {2} x + b _ {2} y + c _ {2} z = d _ {2}.
$$

L'intersection de ces deux plans admet pour représentation implicite $F(x,y,z)=0$ où 

$$
F: (x, y, z) \in \mathbb {R} ^ {3} \longmapsto \left(a _ {1} x + b _ {1} y + c _ {1} z - d _ {1}, a _ {2} x + b _ {2} y + c _ {2} z - d _ {2}\right) \in \mathbb {R} ^ {2}.
$$

La matrice jacobienne de $F$ au point $\mathbf{x}_0\in \mathbb{R}^3$ est 

$$
\mathrm{J} _ {F} (\mathbf {x} _ {0}) = \left( \begin{array}{c c c} a _ {1} & b _ {1} & c _ {1} \\ a _ {2} & b _ {2} & c _ {2} \end{array} \right).
$$

Cette matrice est de rang 2 si et seulement si les vecteurs $(a_{1}, b_{1}, c_{1})$ et $(a_{2}, b_{2}, c_{2})$ ne sont pas colinéaires. Ces vecteurs étant aussi des vecteurs normaux aux plans $P_{1}$ et $P_{2}$ , on en déduit que l'intersection des deux plans est une courbe régulière si et seulement si les deux plans ne sont pas parallèles. 

2. Considérons les deux surfaces implicites $S_{1}$ et $S_{2}$ de $\mathbb{R}^{3}$ d'équations $^{(106)}$ $F_{1}(x,y,z)=0$ et $F_{2}(x,y,z)=0$ où 

$$
\begin{array}{r l} & F _ {1}: (x, y, z) \in \mathbb {R} ^ {3} \longmapsto (x ^ {2} + y ^ {2} + z ^ {2} + 3) ^ {2} - 1 6 (x ^ {2} + y ^ {2}), \\ \text {et} & F _ {2}: (x, y, z) \in \mathbb {R} ^ {3} \longmapsto x ^ {3} + y ^ {3} + z ^ {3} + 1 - (x + y + z + 1) ^ {3}. \end{array}
$$

Le point de coordonnées $(-1,0,0) \in \mathbb{R}^3$ appartient aux deux surfaces $S_1$ et $S_2$ car $F_1(-1,0,0) = F_2(-1,0,0) = 0$ . Pour déterminer si ce point est un point régulier ou non de la courbe $S_1 \cap S_2$ , il faut déterminer le rang de la jacobienne de l'application $F: \mathbf{x} \in \mathbb{R}^3 \mapsto (F_1(\mathbf{x}), F_2(\mathbf{x}))$ en $\mathbf{x}_0 = (-1,0,0)$ . On a 

$$
\mathrm{J} _ {F} (\mathbf {x} _ {0}) = \left( \begin{array}{c c c} \partial_ {1} F _ {1} (\mathbf {x} _ {0}) & \partial_ {2} F _ {1} (\mathbf {x} _ {0}) & \partial_ {3} F _ {1} (\mathbf {x} _ {0}) \\ \partial_ {1} F _ {2} (\mathbf {x} _ {0}) & \partial_ {2} F _ {2} (\mathbf {x} _ {0}) & \partial_ {3} F _ {2} (\mathbf {x} _ {0}) \end{array} \right) = \left( \begin{array}{c c c} 1 6 & 0 & 0 \\ 3 & 0 & 0 \end{array} \right).
$$

Le rang de cette matrice vaut 1 car tous les déterminants d'ordre 2 extraits de la matrice $\mathrm{J}_{F}(\mathbf{x}_{0})$ sont nuls. On en déduit que le point $(-1,0,0)$ n'est pas un point régulier de la courbe $S_{1}\cap S_{2}$ . 

Graphiquement, la figure ci-dessous montre qu'au voisinage du point $(-1, 0, 0)$ l'intersection des deux surfaces est la réunion de deux courbes qui s'intersectent en $(-1, 0, 0)$ . 

> fig1:=implicitplot3d((x^2+y^2+z^2+3)^2=16*(x^2+y^2),x=-1.2..-0.8, y=-0.5..0.5,z=-0.5..0.5,color=green,style=patchnogrid):
> fig2:=implicitplot3d(x^3+y^3+z^3+1=(x+y+z+1)^3, x=-1.2..-0.8, y=-0.5..0.5,z=-0.5..0.5,color=gray,style=patchnogrid):
> fig3:=arrow({[-1,0,0]},{{[0,0,1],[0,1,0],[1,0,0]}): 

> display3d({fig1, fig2, fig3}, orientation=[-30, 70], axes=frame); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/927ca630aa0a30da9ae42ac0a9c2ec0133bea1674045bda78dbeb67ab4b4972d.jpg)


3. Considérons l'intersection des deux surfaces implicites d'équation $x^{2} + y^{2} + 4z^{2} = 1$ et $x + y + z = 1$ . En notant $F$ l'application $(x, y, z) \in \mathbb{R}^{3} \mapsto (x^{2} + y^{2} + 4z^{2} - 1, x + y + z - 1)$ , on a pour tout $(x, y, z) \in \mathbb{R}^{3}$ , 

$$
\mathrm{J} _ {F} (x, y, z) = \left( \begin{array}{c c c} 2 x & 2 y & 8 z \\ 1 & 1 & 1 \end{array} \right).
$$

Les 3 déterminants d'ordre 2 issus de $J_F(x, y, z)$ valent $2(x - y)$ , $2(x - 4z)$ et $2(y - 4z)$ . Pour que le rang de $J_F(x, y, z)$ ne soit pas égal à 2, il faut que ces 3 quantités soient nulles simultanément. Cela est réalisé si $(x, y, z) = (4\alpha, 4\alpha, \alpha)$ avec $\alpha \in \mathbb{R}$ . Ces points n'appartiennent pas à l'intersection des deux surfaces car $F(4\alpha, 4\alpha, \alpha) = (9\alpha - 1, 36\alpha^2 - 1)$ ne peut jamais être nul. On en déduit que pour tous les points de l'intersection des deux surfaces, le rang de la matrice jacobienne $J_F$ vaut 2. Tous les points de l'intersection des deux surfaces sont donc réguliers. 

L'intersection de ces deux surfaces implicites, qui correspondent à un ellipsoïde et à un plan, est une $\text{ellipse}^{(107)}$ que l'on peut visualiser avec MAPLE. 

> fig1:=implicitplot3d(x^2+y^2+4*z^2=1,x=-1..1,y=-1..1,z=-1..1): 

> fig2:=implicitplot3d(x+y+z=1,x=-2..2,y=-2..2,z=-2..2): 

> display(fig1, fig2); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/60f835184b73ffa85199aec1c037bb786f2eaa4663faee2a74ed968e6bdbbce6.jpg)


Nous disposons maintenant de deux descriptions possibles pour une courbe dans l'espace : l'une sous forme paramétrée, l'autre sous forme implicite. Le théorème des fonctions implicites permet d'établir le lien suivant entre ces deux notions. 

PROPOSITION 11.20 Soient $F$ une application de classe $\mathcal{C}^{1}$ définie sur un ouvert $U$ de $\mathbb{R}^{3}$ et à valeurs dans $\mathbb{R}^{2}$ , et $C$ la courbe implicite de $\mathbb{R}^{3}$ d'équation $F(x,y,z)=0$ . Au voisinage de tout point régulier, la courbe implicite $C$ admet une représentation paramétrique. 

Démonstration Considérons un point régulier $M_0 = (a, b, c)$ de la courbe implicite $C$ d'équation $F(x, y, z) = 0$ ; on a $F(a, b, c) = 0$ et $\operatorname{rg}(\operatorname{J}_F(a, b, c)) = 2$ . Puisque la matrice jacobienne de $F$ en $(a, b, c)$ est de rang 2, l'un au moins des déterminants suivant est non nul : 

$$
\left| \begin{array}{c c} \partial_ {1} F _ {1} (M _ {0}) & \partial_ {2} F _ {1} (M _ {0}) \\ \partial_ {1} F _ {2} (M _ {0}) & \partial_ {2} F _ {2} (M _ {0}) \end{array} \right|, \quad \left| \begin{array}{c c} \partial_ {2} F _ {1} (M _ {0}) & \partial_ {3} F _ {1} (M _ {0}) \\ \partial_ {2} F _ {2} (M _ {0}) & \partial_ {3} F _ {2} (M _ {0}) \end{array} \right|, \quad \left| \begin{array}{c c} \partial_ {1} F _ {1} (M _ {0}) & \partial_ {3} F _ {1} (M _ {0}) \\ \partial_ {1} F _ {2} (M _ {0}) & \partial_ {3} F _ {2} (M _ {0}) \end{array} \right|.
$$

Supposons qu'il s'agisse du second $^{(108)}$ . Nous sommes en mesure d'appliquer le théorème des fonctions implicites avec n = 1 et q = 2 : il existe un intervalle ouvert I contenant a, un ouvert W de $R^{2}$ contenant $(b, c)$ et une unique fonction f de I dans W telle que, pour $(x, y, z) \in I \times W$ on ait 

$$
F (x, y, z) = \mathbf {0} \quad \Longleftrightarrow \quad (y, z) = f (x).\tag{23}
$$

Désignons par $f_{1}$ et $f_{2}$ les deux composantes de l'application $f$ et considérons la courbe paramétrée $\widetilde{C}$ de $\mathbb{R}^{3}$ dont un paramétrage est 

$$
\varphi : x \in I \longmapsto (x, f _ {1} (x), f _ {2} (x)) \in \mathbb {R} ^ {3}.
$$

L'équivalence (23) exprime le fait que la courbe implicite $C$ d'équation $F(x, y, z) = 0$ coïncide dans un voisinage de $(a, b, c)$ avec la courbe paramétrée $\widetilde{C}$ . 

## 11.7 Exercices de synthèse

## Exercice 11.14

L'objectif de cet exercice est de déterminer l'ensemble des points de $\mathbb{R}^{3}$ par lesquels on peut mener trois plans perpendiculaires $^{(109)}$ entre eux et tangents à un même ellipsoïde. 

On considère un ellipsoïde dont l'équation implicite est 

$$
\mathcal {E}: \frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} = 1,
$$

où $a$ , $b$ et $c$ désignent trois réels non nuls. 

1 - Soient $A$ un point de $\mathbb{R}^{3}$ de coordonnées $(x_{0},y_{0},z_{0})$ et $\mathbf{e}_{1}$ un vecteur de norme 1 et de composantes $(\alpha,\beta,\gamma)$ . On désigne par $\mathcal{P}$ le plan passant par le point $A$ dont un vecteur normal est $\mathbf{e}_{1}$ . Donner l'équation de $\mathcal{P}$ . 

2 - Écrire l'équation du plan tangent à l'ellipsoïde en un point $M$ de coordonnées $(x_{1}, y_{1}, z_{1})$ . 

3 - Soient $\mathcal{P}_1$ et $\mathcal{P}_2$ deux plans d'équation respective 

$$
a _ {1} x + b _ {1} y + c _ {1} z = d _ {1} \quad \text { et } \quad a _ {2} x + b _ {2} y + c _ {2} z = d _ {2}
$$

où les réels $a_{2}, b_{2}, c_{2}$ et $d_{2}$ sont supposés non nuls. 

Montrer que 

$$
\mathcal {P} _ {1} = \mathcal {P} _ {2} \quad \Longleftrightarrow \quad \frac {a _ {1}}{a _ {2}} = \frac {b _ {1}}{b _ {2}} = \frac {c _ {1}}{c _ {2}} = \frac {d _ {1}}{d _ {2}}.
$$

4 - En déduire que le plan $\mathcal{P}$ défini à la question 1 est un plan tangent à l'ellipseïde si et seulement si $q(\mathbf{e}_1) = 0$ où $q$ est une forme quadratique dépendant du point $A$ et des coefficients $a, b$ et $c$ . 

5 - Montrer que l'on peut faire passer trois plans tangents à $\mathcal{E}$ et perpendiculaires entre eux par le point $A$ si et seulement si il existe une base orthonormée $\{\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3\}$ de $\mathbb{R}^3$ pour laquelle 

$$
\forall i \in \{1, 2, 3 \} q (\mathbf {e} _ {i}) = 0.
$$

En utilisant l'exercice 8.11, déterminer l'ensemble des points qui satisfont cette condition. 

## Exercice 11.15 Loxodromies sur la terre

Dans cet exercice, on assimile la terre à une sphère $S$ de $\mathbb{R}^{3}$ de centre 0 et de rayon $R$ . Les points de la terre peuvent être représentés par leur longitude $\theta \in [0, \pi[$ et leur latitude $\varphi \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ ou par leurs coordonnées cartésiennes $x$ , $y$ et $z$ , voir la figure 24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/e8dea7b9f435c44fb094dd7448555123f35c665853f2addeac89956b62ea004c.jpg)



Fig. 24 Notations utilisées.


On a la correspondance suivante entre les coordonnées cartésiennes d'un point à la surface de la terre et sa longitude $\theta$ et sa latitude $\varphi$ : 

$$
x = R \cos (\theta) \cos (\varphi), \quad y = R \sin (\theta) \cos (\varphi), \quad z = R \sin (\varphi).
$$

Un parallèle $P_{\varphi_{0}}$ est une courbe tracée sur la sphère S dont les points sont de même latitude $\varphi_{0}$ et dont un paramétrage est 

$$
\pi_ {\varphi_ {0}}: \theta \in \mathbb {R} \longmapsto (R \cos (\theta) \cos (\varphi_ {0}), R \sin (\theta) \cos (\varphi_ {0}), R \sin (\varphi_ {0})) \in S.
$$

1 - a) Indiquer, selon les valeurs de $\varphi_{0} \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ , les caractéristiques du parallèle $P_{\varphi_{0}}$ . 

b) Pour $\varphi_0 \in] - \frac{\pi}{2}, \frac{\pi}{2}[$ , donner un vecteur tangent $\tau_P$ au parallèle $P_{\varphi_0}$ en un point de longitude $\theta \in \mathbb{R}$ puis calculer la norme euclidienne de ce vecteur. 

On considère des courbes C tracées sur la sphère S dont un paramétrage, donné en fonction de la longitude $\theta$ , est 

$$
\gamma : \theta \in I \longmapsto (R \cos (\theta) \cos (f (\theta)), R \sin (\theta) \cos (f (\theta)), R \sin (f (\theta)))\tag{24}
$$

où $I$ désigne un intervalle de $\mathbb{R}$ et $f$ une application de $I$ dans $[- \frac{\pi}{2}, \frac{\pi}{2}[$ de classe $\mathcal{C}^2$ . 

2 - a) Indiquer à quelle application $f$ correspond le parallèle $P_{\varphi_0}$ ? 

b) Dans le cas général, calculer en fonction de $f$ et de $f'$ , le vecteur tangent $\tau_{C}$ à la courbe $C$ en un point de longitude $\theta \in \mathbb{R}$ . Donner la norme euclidienne de ce vecteur tangent. 

Soit $\theta_0$ un élément de $I$ fixé et $\varphi_0 = f(\theta_0)$ ; les deux courbes $P_{\varphi_0}$ et $C$ associées aux arcs paramétrées $\pi_{\varphi_0}$ et $\gamma$ s'intersectent au point $M_0$ de coordonnées $(\theta_0, \varphi_0)$ . On désigne par $\alpha$ avec $\alpha \in] - \frac{\pi}{2}, \frac{\pi}{2}[$ , l'angle formé au point $M_0$ par le vecteur tangent $\tau_C$ à la courbe $C$ et le vecteur tangent $\tau_P$ au parallèle $P_{\varphi_0}$ . 

3 - a) Calculer en fonction de $\alpha$ le produit scalaire et le produit vectoriel des deux vecteurs $\tau_{C}$ et $\tau_{P}$ . 

b) En déduire que 

$$
| \tan (\alpha) | = \frac {| f ^ {\prime} (\theta_ {0}) |}{\cos (f (\theta_ {0}))}.
$$

On appelle loxodromie une courbe C qui est l'image d'un arc paramétré $\gamma$ de la forme (24) et qui vérifie la propriété suivante : quel que soit le point de longitude $\theta \in I$ et de latitude $\varphi = f(\theta)$ de la courbe C, l'angle $\alpha$ formé par la courbe et le parallèle $P_{\varphi}$ est constant $^{(110)}$ . L'image d'un arc paramétré $\gamma$ est donc une loxodromie si 

$$
\exists \alpha \in ] - \frac {\pi}{2}, \frac {\pi}{2} [ \quad \forall \theta \in I \qquad \frac {| f ^ {\prime} (\theta) |}{\cos (f (\theta))} = | \tan (\alpha) |.
$$

Courbes et surfaces 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/5319cc7f375e5011f59732ad50679c4db457f2e10691377e1b05ffa13a1ff95f.jpg)



Fig. 25 Loxodromie : l'angle $\alpha$ formé par la courbe et les parallèles est constant.


4 - a) Montrer que l'application $g: x \in ]-\frac{\pi}{2}, \frac{\pi}{2}[\mapsto \ln\left(\tan\left(\frac{x}{2}+\frac{\pi}{4}\right)\right)$ est dérivable puis montrer que $g'(x)=1/\cos(x)$ pour tout $x \in ]-\frac{\pi}{2}, \frac{\pi}{2}[$ . 

b) En déduire que si la courbe C est une loxodromie passant par le point de coordonnées $(\theta_{1},\varphi_{1})$ et faisant un angle constant $\alpha\in[0,\frac{\pi}{2}]$ avec les parallèles alors la longitude $\theta\in I$ et la latitude $\varphi=f(\theta)$ des points de cette courbe sont liées par la relation 

$$
\ln (\tan (\frac {1}{2} f (\theta) + \frac {\pi}{4})) - \ln (\tan (\frac {1}{2} \varphi_ {1} + \frac {\pi}{4})) = (\theta - \theta_ {1}) \tan (\alpha).
$$

On considère à présent une loxodromie pour laquelle l'application f est définie sur R. 

5 - a) Calculer la limite de $f$ en $+\infty$ et $-\infty$ . En déduire qu'une telle loxodromie traverse nécessairement l'équateur (c'est-à-dire le parallèle $P_{0}$ ) lorsque $\alpha > 0$ . 

b) Que se passe-t-il lorsque $\alpha = 0$ ? 

## 11.8 Solutions des exercices

## SOLUTION DE L'EXERCICE 11.1

1 - Pour montrer que l'arc paramétré $\varphi_1: t \in [0, 1[ \longmapsto (\cos(2\pi t^2), \sin(2\pi t^2))$ est simple, considérons deux valeurs $t_1$ et $t_2$ du paramètre dans $[0, 1[$ telles que $\varphi_1(t_1) = \varphi_1(t_2)$ . On a $\cos(2\pi t_1^2) = \cos(2\pi t_2^2)$ et $\sin(2\pi t_1^2) = \sin(2\pi t_2^2)$ . Puisque $2\pi t_1^2 \in [0, 2\pi[$ et $2\pi t_2^2 \in [0, 2\pi[$ et que deux angles de $[0, 2\pi[$ ayant même sinus et cosinus sont égaux, on en déduit que $2\pi t_1^2 = 2\pi t_2^2$ . Comme la fonction puissance 2 est injective sur $[0, 1[$ , on en déduit que $t_1 = t_2$ . L'arc paramétré $\varphi_1$ est donc un arc simple. On peut procéder de la même manière pour montrer que l'arc paramétré $\varphi_2$ est lui aussi un arc paramétré simple. L'image de l'arc paramétré $\varphi_2$ est le cercle de centre $(0, 0)$ et de rayon 1. Lorsque le paramètre $t$ varie dans l'intervalle $[0, 1[$ , le réel $2\pi t^2$ décrit l'intervalle $[0, 2\pi[$ . L'image de l'arc paramétré $\varphi_1$ est donc elle aussi le cercle de centre $(0, 0)$ et de rayon 1. 

2 - On a $\varphi_{1} = \varphi_{2} \circ \theta_{1}$ où $\theta_{1}: t \in [0, 1[ \mapsto 2\pi t^{2} \in [0, 2\pi[$ . L'application $\theta_{1}$ est une bijection car la fonction puissance 2 est une bijection de $[0, 1[$ dans $[0, 1[$ . On détermine aisément l'expression de la bijection réciproque en résolvant l'équation $s = 2\pi t^{2}$ ; on obtient $\theta_{1}^{-1}: t \in [0, 2\pi[ \mapsto \sqrt{t/2\pi} \in [0, 1[$ . L'application $\theta_{1}$ n'est pas un $\mathcal{C}^{1}$ -difféomorphisme car $\theta_{1}^{-1}$ n'est pas dérivable en 0. 

3 - On a $\varphi_{3} = \varphi_{4} \circ \theta_{2}$ où $\theta_{2}: t \in]0,1]\mapsto 2\pi t^{2} \in]0,2\pi]$ . L'application $\theta_{2}$ est une bijection de classe $\mathcal{C}^{\infty}$ car la fonction puissance 2 est une bijection de $]0,1]$ dans $]0,1]$ et qu'elle est indéfiniment dérivable. Sa bijection réciproque qui est $\theta_{2}^{-1}: t \in]0,2\pi]\mapsto \sqrt{t/2\pi} \in]0,1]$ est de classe $\mathcal{C}^{\infty}$ car la fonction racine carré est indéfiniment dérivable sur $]0,1]$ . L'application $\theta_{2}$ est donc un $\mathcal{C}^{\infty}$ -difféomorphisme de $]0,1]$ dans $]0,2\pi]$ . 

## SOLUTION DE L'EXERCICE 11.2

Pour montrer que la relation $R_{O}$ est une relation d'équivalence sur l'ensemble des arcs paramétrés, il faut montrer $^{(111)}$ qu'elle est réflexive, symétrique et transitive. 

$\triangleright$ La relation est réflexive car tout arc paramétré $\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ est $\mathcal{C}^{k}$ -équivalent à lui-même; en effet, on a $\varphi = \varphi \circ \theta$ où $\theta : t \in I \mapsto t \in I$ est l'application identité et l'identité est un $\mathcal{C}^{k}$ -difféomorphisme pour tout $k \in \mathbb{N}^{*} \cup \{\infty\}$ qui est strictement croissant. 

$\triangleright$ Montrons que la relation $\mathcal{R}_{\mathcal{O}}$ est symétrique. Si $\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ est un arc paramétré $\mathcal{O}^{k}$ -équivalent à l'arc paramétré $\psi \in \mathcal{C}^{0}(J, \mathbb{R}^{n})$ alors il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta$ de $I$ sur $J$ , strictement croissant, tel que $\varphi = \psi \circ \theta$ . L'application $\theta$ étant bijective, on a $\psi = \varphi \circ \theta^{-1}$ où $\theta^{-1}$ désigne la bijection réciproque de $\theta$ . 

Par définition d'un difféomorphisme $^{(112)}$ , comme $\theta$ est un $C^{k}$ -difféomorphisme, l'application $\theta^{-1}$ est aussi un $C^{k}$ -difféomorphisme. Par ailleurs, une bijection et sa bijection réciproque ont même sens de variation $^{(113)}$ donc $\theta^{-1}$ est également strictement croissante. La relation $\psi = \varphi \circ \theta^{-1}$ permet alors de conclure que l'arc paramétré $\psi \in \mathcal{C}^{0}(J, \mathbb{R}^{n})$ est $O^{k}$ -équivalent à l'arc paramétré $\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ . 

$\triangleright$ Montrons que la relation $\mathcal{R}_{\mathcal{O}}$ est transitive. Considérons trois arcs paramétrés $\varphi \in \mathcal{C}^{0}(I, \mathbb{R}^{n})$ , $\psi \in \mathcal{C}^{0}(J, \mathbb{R}^{n})$ et $\zeta \in \mathcal{C}^{0}(K, \mathbb{R}^{n})$ où $I$ , $J$ et $K$ désignent trois intervalles de $\mathbb{R}$ et supposons d'une part que $\psi$ est $\mathcal{O}^{k}$ -équivalent à $\varphi$ et d'autre part que $\zeta$ est $\mathcal{O}^{k}$ -équivalent à $\psi$ . Nous devons montrer que $\zeta$ est $\mathcal{O}^{k}$ -équivalent à $\varphi$ . D'après les hypothèses, il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta_{1}$ de $I$ sur $J$ , strictement croissant, tel que $\varphi = \psi \circ \theta_{1}$ et il existe un $\mathcal{C}^{k}$ -difféomorphisme $\theta_{2}$ de $J$ sur $K$ , strictement croissant, tel que $\psi = \zeta \circ \theta_{2}$ . On en déduit que $\varphi = \zeta \circ \theta_{2} \circ \theta_{1}$ . L'application $\theta = \theta_{2} \circ \theta_{1}$ qui est la composée de deux bijections de classe $\mathcal{C}^{k}$ est une bijection de classe $\mathcal{C}^{k}$ sur $I$ . De plus, $\theta$ étant la composée de deux applications strictement croissantes, il s'agit d'une application strictement croissante. Sa bijection réciproque $\theta^{-1} = \theta_{1}^{-1} \circ \theta_{2}^{-1}$ qui est la composée de deux bijections de classe $\mathcal{C}^{k}$ est une bijection de classe $\mathcal{C}^{k}$ sur $K$ . L'application $\theta$ est donc un $\mathcal{C}^{k}$ -difféomorphisme de $I$ sur $K$ et la relation $\varphi = \zeta \circ \theta$ indique que l'arc paramétré $\zeta$ est $\mathcal{C}^{k}$ -équivalent à l'arc paramétré $\varphi$ . 

## SOLUTION DE L'EXERCICE 11.3

1 - D'après la définition 11.7, les deux arcs paramétrés $\varphi \in \mathcal{C}^0(I, \mathbb{R}^n)$ et $\psi \in \mathcal{C}^0(J, \mathbb{R}^n)$ étant $\mathcal{C}^k$ -équivalents, il existe un $\mathcal{C}^k$ -difféomorphisme $\theta$ de $I$ sur $J$ tel que $\varphi = \psi \circ \theta$ . Supposons que $M_0 = \varphi(t_0)$ est un point simple de l'arc paramétré $\varphi$ et qu'il existe deux paramètres $s_1$ et $s_2$ dans $J$ tel que $M_0 = \psi(s_1) = \psi(s_2)$ . Puisque $\psi = \varphi \circ \theta^{-1}$ , on a alors $\varphi(\theta^{-1}(s_1)) = \varphi(\theta^{-1}(s_2)) = M_0$ . Le point $M_0$ étant un point simple de l'arc $\varphi$ on a nécessairement $\theta^{-1}(s_1) = \theta^{-1}(s_2)$ . Cela implique que $s_1 = s_2$ car $\theta^{-1}$ est une bijection. On peut donc affirmer qu'il existe un unique paramètre $s_1 \in J$ tel que $M_0 = \psi(s_1)$ . Cela signifie que $M_0$ est un point simple de l'arc paramétré $\psi$ . 

2 - Un arc paramétré $\varphi$ est simple si tout les points de la courbe paramétrée qui est son image $C$ sont des points simples. On vient d'établir que si un point de $C$ est un point simple de l'arc paramétré $\varphi$ , il est aussi un point simple de tous les arcs paramétrés $\psi$ qui sont $\mathcal{C}^k$ -équivalents à $\varphi$ . Comme deux arcs paramétrés $\mathcal{C}^k$ -équivalents ont la même image $C$ , les points de $C$ sont également des points simples de $\psi$ . 

On peut également avoir recours à la définition 11.2 pour établir que si un arc paramétré est simple alors tous les arcs paramétrés qui lui sont $\mathcal{C}^k$ -équivalents sont simples en remarquant que si $\varphi$ est injective alors $\psi = \varphi \circ \theta^{-1}$ est également injective car $\theta^{-1}$ est une bijection. 

## SOLUTION DE L'EXERCICE 11.4

1 - Les dérivées successives de $\varphi$ en 0 sont : 

$$
\varphi^ {\prime} (0) = \binom{0}{0}, \quad \varphi^ {\prime \prime} (0) = \binom{- 1}{0} \quad \text { et } \quad \varphi^ {\prime \prime \prime} (0) = \binom{0}{6}.
$$

Avec les notations de la définition 11.13, on a donc p = 2. Le point $M_{0} = \varphi(0) = (1,0)$ est donc un point singulier et la tangente à la courbe en ce point est la droite passant par ce point et dirigée par le vecteur de composantes $(-1,0)$ . Pour déterminer la valeur de l'entier q, déterminons si les vecteurs $\varphi''(0)$ et $\varphi'''(0)$ forment un système libre ou non. Comme $^{(114)}$ le déterminant 

$$
\det (\varphi^ {\prime \prime} (0), \varphi^ {\prime \prime \prime} (0)) = \left| \begin{array}{c c} - 1 & 0 \\ 0 & 6 \end{array} \right| = - 6
$$

est non nul, les vecteurs $\varphi''(0)$ et $\varphi'''(0)$ forment un système libre. On a donc $q = 3$ . Le repère local de la courbe paramétrée $C$ au point $M_0 = (1,0)$ est par conséquent $(M_0; \varphi''(0), \varphi'''(0))$ . 

2 - Intéressons-nous maintenant au point $M_{2} = \varphi(2)$ correspondant au paramètre $t_{0} = 2$ . Les dérivées successives de $\varphi$ en 2 sont : 

$$
\varphi^ {\prime} (2) = \binom{- \sin (2)}{1 2}, \quad \varphi^ {\prime \prime} (2) = \binom{- \cos (2)}{1 2}.
$$

On a donc $p = 1$ et $q = 2$ et le point $M_2 = (\cos(2), 8)$ est un point birégulier. Le repère local de la courbe paramétrée $C$ au point $M_2 = (\cos(2), 8)$ est $(M_2; \varphi'(2), \varphi''(2))$ . 

## SOLUTION DE L'EXERCICE 11.5

1 - a) Puisque $M_0 = \varphi(t_0)$ où $t_0 \in I$ un point régulier de la courbe paramétrée $C$ associée à $\varphi$ , on a $\varphi'(t_0) \neq 0$ et $p = 1$ . Par ailleurs, comme $M_0$ est un point d'inflexion de la courbe, $q$ est impair. On en déduit que, s'il existe, l'entier $q$ ne peut être égal à 2 (on a $q \geqslant 3$ ). Dire que $q \neq 2$ , revient à dire, d'après la définition de $q$ , que le système $\{\varphi'(t_0), \varphi''(t_0)\}$ est lié. 

b) Puisque le système $\{\varphi'(t_0), \varphi''(t_0)\}$ est lié, il existe (115) un réel $\lambda$ non nul tel que $\varphi''(t_0) = \lambda \varphi''(t_0)$ , i.e. tel que 

$$
\left\{ \begin{array}{r c l} \varphi_ {1} ^ {\prime \prime} (t _ {0}) & = & \lambda   \varphi_ {1} ^ {\prime} (t _ {0}) \\ \varphi_ {2} ^ {\prime \prime} (t _ {0}) & = & \lambda   \varphi_ {2} ^ {\prime} (t _ {0}) \end{array} \right..
$$

Le membre de droite de la première équation multiplié par le membre de gauche de la seconde est égal au membre de gauche de la première équation multiplié par le membre de droite de la seconde. Comme $\lambda \neq 0$ , cette égalité s'écrit 

$$
\varphi_ {1} ^ {\prime} (t _ {0}) \varphi_ {2} ^ {\prime \prime} (t _ {0}) = \varphi_ {1} ^ {\prime \prime} (t _ {0}) \varphi_ {2} ^ {\prime} (t _ {0}).
$$

L'égalité demandée est établie. 

Si $M_0 = \varphi(t_0)$ où $t_0 \in I$ un point qui est à la fois point régulier et point d'inflexion de la courbe paramétrée $C$ associée à $\varphi$ , alors $t_0$ vérifie $\varphi_1'(t_0) \varphi_2''(t_0) - \varphi_1''(t_0) \varphi_2'(t_0) = 0$ . Mais tous les réels $t$ solution de l'équation 

$$
\varphi_ {1} ^ {\prime} (t) \varphi_ {2} ^ {\prime \prime} (t) - \varphi_ {1} ^ {\prime \prime} (t) \varphi_ {2} ^ {\prime} (t) = 0
$$

ne fournissent pas des points réguliers qui sont points d'inflexion de la courbe paramétrée. On a en effet obtenu cette relation par une succession d'implications, non d'équivalences. Par contre, un point régulier $M = \varphi(t)$ qui est point d'inflexion de la courbe paramétrée correspond à une valeur $t$ du paramètre qui vérifie cette relation. 

2 - Un point régulier $M = \varphi(t)$ qui est point d'inflexion de la courbe paramétrée correspond à une valeur $t$ du paramètre qui vérifie 

$$
\varphi_ {1} ^ {\prime} (t) \varphi_ {2} ^ {\prime \prime} (t) - \varphi_ {1} ^ {\prime \prime} (t) \varphi_ {2} ^ {\prime} (t) = 0.\tag{25}
$$

La dérivée de $\varphi$ est $\varphi': t \in [0, \pi] \mapsto (-\sin(2t), \cos^2(t)(3 + 4\cos^2(t)))$ et sa dérivée seconde est $\varphi'': t \in [0, \pi] \mapsto (-2\cos(2t), \sin(2t)(3 - 8\cos^2(t)))$ . On en déduit que : 

$$
\varphi_ {1} ^ {\prime} (t) \varphi_ {2} ^ {\prime \prime} (t) - \varphi_ {1} ^ {\prime \prime} (t) \varphi_ {2} ^ {\prime} (t) = - \sin^ {2} (2 t) (3 - 8 \cos^ {2} (t)) + 2 \cos (2 t) \cos^ {2} (t) (3 + 4 \cos^ {2} (t)).
$$

En utilisant les égalités trigonométriques $\cos(2t) = 2\cos^{2}(t) - 1$ et $\sin^{2}(2t) = 2\cos^{2}(t)\sin^{2}(t) = 2(\cos^{2}(t) - \cos^{4}(t))$ , on obtient après simplification : 

$$
\varphi_ {1} ^ {\prime} (t) \varphi_ {2} ^ {\prime \prime} (t) - \varphi_ {1} ^ {\prime \prime} (t) \varphi_ {2} ^ {\prime} (t) = - 2 \cos^ {2} (t) (8 \cos^ {4} (t) - 1 2 \cos^ {2} (t) + 3).
$$

Les réels $t$ solutions de l'équation (25) sont les réels $t$ pour lesquels $\cos^2(t) = 0$ ou $8\cos^4(t) - 12\cos^2(t) + 3 = 0$ . Dans l'intervalle $[0, \pi]$ qui est l'ensemble de définition de l'arc paramétré $\varphi$ , les solutions sont $t = \frac{\pi}{2}$ ou $t$ tel que $\cos^2(t)$ est racine du polynôme $8X^2 - 12X + 3$ . Ce polynôme admet deux racines réelles qui sont $\lambda_1 = \frac{3 - \sqrt{3}}{4}$ et $\lambda_2 = \frac{3 + \sqrt{3}}{4}$ . Seule $\lambda_1$ appartient à $[0, 1]$ (on a $\lambda_2 > 1$ ). Les valeurs de $t \in [0, \pi]$ pour lesquelles $\cos^2(t) = \lambda_1$ (i.e. $\cos(t) = \sqrt{\lambda_1}$ ou $\cos(t) = -\sqrt{\lambda_1}$ ) sont 

$$
t = \arccos \left(\sqrt {\lambda_ {1}}\right) \quad \text { et } \quad t = \arccos \left(- \sqrt {\lambda_ {1}}\right) = \pi - \arccos \left(\sqrt {\lambda_ {1}}\right).
$$

Les points qui sont susceptibles d'être des points réguliers correspondant à des points d'inflexion correspondent donc aux valeurs suivantes du paramètre t : 

$$
\frac {\pi}{2}, \pi - \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right), \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right).
$$

Comme $\varphi'$ s'annule en $\frac{\pi}{2}$ , ce point est à rejeter (nous avons établi p. 763 qu'il s'agit d'un point de rebroussement de première espèce). 

Pour être complet, il reste à vérifier que les points correspondant aux valeurs 

$$
t _ {1} = \pi - \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right) \quad \text {et} \quad t _ {2} = \arccos \left(\frac {\sqrt {3 - \sqrt {3}}}{2}\right)
$$

du paramètre, sont effectivement des points d'inflexion (ce sont des points réguliers). On peut remarquer que 

$$
\begin{array}{r l} & {\varphi_ {1} (\pi - t) = \cos^ {2} (\pi - t) = \cos^ {2} (t) = \varphi_ {1} (t)} \\ {\mathrm{et}} & {\varphi_ {2} (\pi - t) = \cos^ {3} (\pi - t) \sin (\pi - t) = - \cos^ {3} (t) \sin (t) = - \varphi_ {2} (t)} \end{array}
$$

ce qui indique que la courbe admet l'axe des abscisses comme axe de symétrie et que les points $M_1 = \varphi(t_1)$ et $M_2 = \varphi(t_2)$ sont symétriques par rapport à cet axe. On peut donc se contenter de vérifier que $M_2 = \varphi(t_2)$ est un point d'inflexion. 

La vérification par un calcul « à la main » que le système $\{\varphi'(t_{2}),\varphi'''(t_{2})\}$ est libre étant un peu fastidieuse, on peut avoir recours à MAPLE $^{(116)}$ . 

```txt
> phi:= t-> [cos(t)~2,cos(t)~3*sin(t)]:
> t2:=arccos(1/2*(3-3^(1/2))^(1/2)):
> with(linalg):
> B := transpose(matrix(2,2,[Dn(phi,1,t2),Dn(phi,3,t2)]));
> det(B); evalf(det(B)) 
```

$$
\begin{array}{r l} - 3 \sqrt {3 - \sqrt {3}} \sqrt {1 + \sqrt {3}} + 3 \sqrt {3 - \sqrt {3}} \sqrt {1 + \sqrt {3}} \sqrt {3} \\ & - 4. 0 8 7 5 0 0 2 3 1 \end{array}
$$

Comme le déterminant $\det(\varphi'(t_2), \varphi''(t_2))$ est non nul, les deux vecteurs $\varphi'(t_2)$ et $\varphi'''(t_2)$ forment une famille libre. On a donc $p = 1$ et $q = 3$ , ce qui indique que le point $M_2 = \varphi(t_2)$ est un point d'inflexion (et il en est de même du point $M_1 = \varphi(t_1)$ ). 

La quartique piriforme, ainsi que les deux points d'inflexion $M_1$ et $M_2$ , sont représentés p. 749. 

## SOLUTION DE L'EXERCICE 11.6

L'application $\varphi$ est de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ . Notons $x: t \in \mathbb{R} \mapsto 2\sin(t)$ et $y: t \in \mathbb{R} \mapsto \cos\left(\frac{3}{2}t\right)$ les deux fonctions coordonnées de $\varphi(t)$ . 

$\triangleright$ Réduction de l'intervalle d'étude. 

$\triangleright$ Puisque la première fonction coordonnée de $\varphi$ est $2\pi$ -périodique et que la seconde fonction coordonnée de $\varphi$ est $4\pi/3$ -périodique, l'application $\varphi$ est $4\pi$ -périodique $^{(117)}$ et la courbe $C$ est donc la même si on restreint l'arc paramétré $\varphi$ à l'intervalle $[-2\pi, 2\pi[$ . Par ailleurs, puisque pour tout $t \in [-2\pi, 2\pi[$ on a $x(t) \in [-2, 2]$ et $y(t) \in [-1, 1]$ , on en déduit que la courbe $C$ est comprise dans le rectangle $[-2, 2] \times [-1, 1]$ . 

$\triangleright$ Notons que pour tout $t \in [-2\pi, 2\pi]$ on a 

$$
- t \in [ - 2 \pi , 2 \pi ] \quad \mathrm{et} \quad x (- t) = - x (t), \qquad y (- t) = y (t).
$$

Cela signifie que si un point M de coordonnées $(x,y)$ appartient à la courbe alors le point $M'$ de coordonnées $(-x,y)$ appartient aussi à la courbe. La courbe C est symétrique par rapport à l'axe des ordonnées et il suffit donc d'étudier l'arc paramétré $\varphi$ en restriction à $[0,2\pi]$ . Pour obtenir la représentation graphique de C, on effectuera la symétrie de la courbe correspondant à $[0,2\pi]$ par rapport à l'axe des ordonnées. 

$\triangleright$ De la même façon, on remarque que pour tout $t \in [0, 2\pi]$ on a 

$$
2 \pi - t \in [ 0, 2 \pi ] \quad \text { et } \quad x (2 \pi - t) = - x (t), \qquad y (2 \pi - t) = - y (t).
$$

Cela signifie que si un point M de coordonnées $(x,y)$ appartient à la courbe alors le point $M''$ de coordonnées $(-x,-y)$ appartient aussi à la courbe. La courbe C est donc symétrique par rapport à l'origine et il suffit d'étudier l'arc paramétré $\varphi$ en restriction à $[0,\pi]$ . Pour obtenir la représentation graphique de C, on effectuera la symétrie de la courbe $C'$ correspondant à $[0,\pi]$ par rapport à l'origine puis par rapport à l'axe des ordonnées. 

$\triangleright$ Étude des variations des applications coordonnées. 

Les variations des applications $x$ et $y$ en restriction à $[0, \pi]$ s'étudient de la manière habituelle. On a pour tout $t \in [0, \pi]$ , 

$$
x ^ {\prime} (t) = 2 \cos (t) \quad \text { et } \quad y (t) = - \frac {3}{2} \sin (\frac {3}{2} t).
$$

Sur l'intervalle $[0, \pi]$ , l'application $x'$ ne s'annule que pour $t = \frac{1}{2}\pi$ et l'application $y'$ ne s'annule que pour $t = \frac{2}{3}\pi$ . On obtient donc le tableau de variation suivant pour $x$ et $y$ : 

<table><tr><td>t</td><td>0</td><td colspan="2"><eq>\frac{1}{2}\pi</eq></td><td colspan="2"><eq>\frac{2}{3}\pi</eq></td><td colspan="2"><eq>\pi</eq></td></tr><tr><td>x&#x27;(t)</td><td>2</td><td>+</td><td>0</td><td>-</td><td>-1</td><td>-</td><td>-2</td></tr><tr><td>x(t)</td><td>0</td><td><eq>\nearrow</eq></td><td>2</td><td><eq>\searrow</eq></td><td><eq>\sqrt{3}</eq></td><td><eq>\searrow</eq></td><td>0</td></tr><tr><td>y&#x27;(t)</td><td>0</td><td>-</td><td><eq>-\frac{3}{4}\sqrt{2}</eq></td><td>-</td><td>0</td><td>+</td><td><eq>\frac{3}{2}</eq></td></tr><tr><td>y(t)</td><td>1</td><td><eq>\searrow</eq></td><td><eq>-1/\sqrt{2}</eq></td><td><eq>\searrow</eq></td><td>-1</td><td><eq>\nearrow</eq></td><td>0</td></tr></table>

$\triangleright$ Recherche des points singuliers et des points multiples. 

Le tableau de variation nous indique qu'il n'existe aucun point singulier. 

D'après la définition 11.10, un point $M \in \mathbb{R}^2$ est un point multiple de la courbe $C'$ s'il existe deux valeurs différentes $t_1$ et $t_2$ du paramètre dans l'intervalle $[0, \pi]$ telles que $M = \varphi(t_1) = \varphi(t_2)$ . Pour obtenir tous les points multiples de la courbe, résolvons le système (formé de deux équations non linéaires) suivant pour $(t_1, t_2) \in [0, \pi]^2$ : 

$$
\left\{ \begin{array}{r c l} 2 \sin (t _ {1}) & = & 2 \sin (t _ {2}) \\ \cos (\frac {3}{2} t _ {1}) & = & \cos (\frac {3}{2} t _ {2}) \end{array} \right..
$$

La première équation indique que l'on a $t_1 = t_2$ ou $t_1 = \pi - t_2$ . Intéressons-nous au cas où $t_1 = \pi - t_2$ , seul cas susceptible de fournir des points multiples. En combinant la relation $t_1 = \pi - t_2$ avec la seconde équation, on obtient que $t_2$ vérifie $\cos\left(\frac{3}{2}t_2\right) = \cos\left(\frac{3}{2}\pi - \frac{3}{2}t_2\right)$ . Or, deux angles ont le même cosinus si, modulo $2\pi$ , ils sont égaux ou opposés. On a donc 

$$
\frac {3}{2} \pi - \frac {3}{2} t _ {2} = \frac {3}{2} t _ {2} + 2 k \pi \quad \text { ou } \quad \frac {3}{2} \pi - \frac {3}{2} t _ {2} = - \frac {3}{2} t _ {2} + 2 k \pi \quad (k \in \mathbb {Z}).
$$

La deuxième possibilité ne fournit pas de solution. La première indique que $t_2 = \frac{\pi}{2} - \frac{2}{3} k\pi$ . La seule solution de cette forme appartenant à $[0, \pi]$ est $t_2 = \frac{\pi}{2}$ . Dans ce cas, on a $t_1 = \pi - t_2 = \frac{\pi}{2} = t_2$ , donc il ne s'agit pas d'un point double. En conclusion, la courbe $C'$ ne possède pas de point double. 

$\triangleright$ Étude des points d'arrêt ou des branches infinies. 

L'arc paramétré $\varphi$ étant périodique, la courbe paramétrée $C$ ne possède ni point d'arrêt, ni branche infinie. Toutefois, la courbe $C'$ possède pour points d'arrêt le point $M_1$ de coordonnées $\varphi(0) = (0, 1)$ en lequel la courbe possède une tangente horizontale et l'origine correspondant à $\varphi(\pi)$ en lequel la tangente est dirigée par $\varphi'(\pi) = (-2, 3/2)$ . 

## $\triangleright$ Construction de la courbe.

Pour dessiner la courbe paramétrée associée à l'arc paramétré $\varphi$ on exploite les renseignements fournis par le tableau de variation. On peut commencer à tracer la courbe à partir du point $M_1 = \varphi(0)$ de coordonnées $(0,1)$ . Comme $\varphi'(0) = (2,0)$ , la courbe possède en ce point une tangente horizontale. Le tableau indique que la première coordonnée va croître et la seconde décroître : la courbe se dirige donc vers le bas à droite. Cette allure se poursuit jusqu'au point $M_2 = \varphi\left(\frac{\pi}{2}\right)$ de coordonnées $(2,-1/\sqrt{2})$ . En ce point, comme $\varphi'(\frac{1}{2}\pi) = (0,-\frac{3}{4}\sqrt{2})$ la tangente à la courbe est verticale. Le tableau indique que les deux coordonnées vont décroître : la courbe se dirige donc vers le bas à gauche. Cette allure se poursuit jusqu'au point $M_3 = \varphi\left(\frac{2}{3}\pi\right)$ de coordonnées $(\sqrt{3},-1)$ . En ce point, comme $\varphi'(\frac{2}{3}\pi) = (-1,0)$ la tangente à la courbe est horizontale. Le tableau indique que la première coordonnée va décroître et la seconde croître : la courbe se dirige donc vers le haut à gauche. On atteint finalement le point $\varphi(\pi)$ qui est l'origine du repère. En ce point le vecteur tangent est $(-2,3/2)$ . 

Il est également utile de déterminer les points d'intersection de la courbe avec les axes de coordonnées. La courbe intersecte l'axe des abscisses en des points de coordonnées $\varphi(t)$ où $t \in [0, \pi]$ est solution de $y(t) = 0$ . Les solutions sont $t = \frac{1}{3}\pi$ et $t = \pi$ . Cela nous donne deux points d'intersection : le point de coordonnées $M_5 = (\sqrt{3}, 0)$ et l'origine. La courbe intersecte l'axe des ordonnées en des points de coordonnées $\varphi(t)$ où $t \in [0, \pi]$ est solution de $x(t) = 0$ . Les solutions sont $t = 0$ et $t = \pi$ . Cela nous donne deux points d'intersection $M_1$ et l'origine. 

La courbe est présentée sur la figure 26. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/79585ceb50c80876fcd2b1304aa180ea1d49b479f9ae7e7a1a43ca9e60f34544.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/9626e5dbfda3921b27d5e5044060387bf2d2d817665b8cf37ead817fddae3fb4.jpg)



Fig. 26 La courbe paramétrée en restriction à l'intervalle $[0,\pi]$ (à gauche) et la courbe complète (à droite).


## SOLUTION DE L'EXERCICE 11.7

Un point $M(x, y, z)$ appartient à la surface $S$ si et seulement si il est l'image par une rotation d'axe $(O; \mathbf{k})$ d'un point issu du segment [AB]. Désignons par $r_{\theta}$ la rotation d'angle $\theta \in [0, 2\pi[$ autour de l'axe $(O; \mathbf{k})$ . Elle est représentée par la matrice 

$$
\left( \begin{array}{c c c} \cos (\theta) & - \sin (\theta) & 0 \\ \sin (\theta) & \cos (\theta) & 0 \\ 0 & 0 & 1 \end{array} \right).
$$

On a 

$$
\begin{array}{l l} M \in S \Longleftrightarrow \exists \theta \in [ 0, 2 \pi [ & \exists \lambda \in [ 0, 1 ] \\ \Longleftrightarrow \exists \theta \in [ 0, 2 \pi [ & \exists \lambda \in [ 0, 1 ] \end{array} \quad \begin{array}{l l} O M = r _ {\theta} (\lambda O A + (1 - \lambda) O B) \\ \left\{ \begin{array}{l} x = \lambda \cos (\theta) - (1 - \lambda) \sin (\theta) \\ y = \lambda \sin (\theta) + (1 - \lambda) \cos (\theta) \\ z = \lambda \end{array} \right. \end{array}
$$

La surface S admet donc pour paramétrage 

$$
\varphi : (\theta , \lambda) \in [ 0, 2 \pi [ \times [ 0, 1 ] ] \longmapsto \left( \begin{array}{c} \lambda \cos (\theta) - (1 - \lambda) \sin (\theta) \\ \lambda \sin (\theta) + (1 - \lambda) \cos (\theta) \\ \lambda \end{array} \right).
$$

## SOLUTION DE L'EXERCICE 11.8

Considérons une nappe paramétrée simple $\varphi\in\mathcal{C}^{0}(U,\mathbb{R}^{n})$ où $U$ désigne un domaine (i.e. un ouvert connexe) de $\mathbb{R}^{2}$ . Pour montrer que l'arc paramétré $\varphi$ est orientable, il faut montrer qu'il existe exactement deux classes d'équivalence pour la relation $\mathcal{R}_{\mathcal{O}}:\ll\text{être } \mathcal{O}^{1}\text{-équivalent}\gg\text{ parmi les nappes paramétrées } \mathcal{C}^{1}\text{-équivalentes à la nappe paramétrée } \varphi$ . 

Considérons la nappe paramétrée 

$$
\psi : (u, v) \in V \mapsto \varphi (- u, v) \quad \text { o   u } \quad V = \{(u, v) \in \mathbb {R} ^ {2}; (- u, v) \in U \}.
$$

Cette nappe paramétrée est $\mathcal{C}^{1}$ -équivalente à la nappe $\varphi$ car on a $\varphi = \psi \circ \theta$ où $\theta : t \in U \mapsto (-u, v) \in V$ est clairement un $\mathcal{C}^{1}$ -difféomorphisme. Le jacobien de $\theta$ en $(u, v) \in U$ vaut 

$$
\mathcal {J} _ {\tilde {\theta}} (u, v) = \left| \begin{array}{c c} \partial_ {u} \theta_ {1} (u, v) & \partial_ {v} \theta_ {1} (u, v) \\ \partial_ {u} \theta_ {2} (u, v) & \partial_ {v} \theta_ {2} (u, v) \end{array} \right| = \left| \begin{array}{c c} - 1 & 0 \\ 0 & 1 \end{array} \right| = - 1.
$$

Pour montrer que la nappe paramétrée $\varphi$ est orientable, nous allons montrer que la nappe paramétrée $\psi$ n'appartient pas à la même classe d'équivalence que la nappe paramétrée $\varphi$ pour la relation $\mathcal{R}_{\mathcal{O}}$ . Cela établira l'existence de deux classes d'équivalence distinctes pour la relation $\mathcal{R}_{\mathcal{O}}$ et par conséquent le fait que la nappe paramétrée $\varphi$ est orientable. 

Raisonnons par l'absurde et supposons que les nappes paramétrées $\varphi$ et $\psi$ sont $\mathcal{O}^{1}$ -équivalents : il existe un difféomorphisme $\widetilde{\theta}$ de $V$ sur $U$ à jacobien positif tel que $\psi = \varphi \circ \widetilde{\theta}$ . Comme on a aussi $\varphi = \psi \circ \theta$ , on en déduit que $\varphi = \varphi \circ \widetilde{\theta} \circ \theta$ , c'est-à-dire que 

$$
\forall (u, v) \in U \quad \varphi (u, v) = \varphi (\widetilde {\theta} (\theta (u, v))).
$$

Puisque l'application $\varphi$ est injective, cette assertion implique que (118) pour tout $(u,v)\in U$ on a $(u,v)=\widetilde{\theta}(\theta(u,v))$ , c'est-à-dire que $\widetilde{\theta}\circ\theta=\mathrm{id}$ . Cette égalité implique que le jacobien en $(u,v)\in U$ de l'application $\widetilde{\theta}\circ\theta$ est égal à celui de l'identité (qui vaut +1). D'après la proposition 10.10 p. 638, la matrice jacobienne de $\widetilde{\theta}\circ\theta$ en $(u,v)\in U$ vérifie 

$$
\mathrm{J} _ {\widetilde {\theta} \circ \theta} (u, v) = \mathrm{J} _ {\widetilde {\theta}} (\theta (u, v)) \times \mathrm{J} _ {\theta} (u, v)
$$

ce qui implique que le jacobien en $(u,v)\in U$ de $\widetilde{\theta}\circ \theta$ vaut 

$$
\mathcal {J} _ {\tilde {\theta}} (- u, v) \times \underbrace {\mathcal {J} _ {\theta} (u , v)} _ {= - 1} = - \mathcal {J} _ {\tilde {\theta}} (- u, v).
$$

On aboutit à la contradiction suivante : d'une part $\tilde{\theta}$ est à jacobien positif et d'autre part $-\mathcal{J}_{\tilde{\theta}}(-u,v)=1$ pour tout $(u,v)\in U$ . On en conclut que les nappes paramétrées $\varphi$ et $\psi$ ne sont pas $\mathcal{O}^{1}$ -équivalents, ce qui signifie qu'il existe deux classes d'équivalence distinctes pour la relation $\mathcal{R}_{\mathcal{O}}$ et par conséquent le fait que la nappe paramétrée $\varphi$ est orientable. 

## SOLUTION DE L'EXERCICE 11.9

1 - Pour montrer que la nappe $\varphi$ est régulière, il suffit d'établir que quel que soit $(u,v)\in[0,2\pi[\times[0,1]$ , le vecteur $\mathbf{N}(u,v)=\partial_{u}\varphi(u,v)\wedge\partial_{v}\varphi(u,v)$ n'est pas nul. On a 

$$
\begin{array}{c} \mathbf {N} (u, v) = \left( \begin{array}{c} - v \sin (u) - (1 - v) \cos (u) \\ v \cos (u) - (1 - v) \sin (u) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} \cos (u) + \sin (u) \\ \sin (u) - \cos (u) \\ 1 \end{array} \right) \\ = \left( \begin{array}{c} v \cos (u) - (1 - v) \sin (u) \\ v \sin (u) + (1 - v) \cos (u) \\ 1 - 2 v \end{array} \right). \end{array}
$$

On en déduit que $\|\mathbf{N}(u,v)\|^{2}=v^{2}+(1-v)^{2}+(1-2v)^{2}$ . Cette quantité est une somme de 3 carrés. Elle est nulle si et seulement les trois termes de la somme sont nuls simultanément, ce qui n'est pas possible. On en conclut que tous les points de S sont réguliers. 

2 - Un point $P(x,y,z)$ appartient au plan tangent à la surface $S$ en un point $M_0 = \varphi(u_0,v_0)$ si et seulement si le produit scalaire $\mathbf{N}(u_0,v_0) \cdot \overrightarrow{M_0P}$ est nul. Cette condition s'écrit 

$$
\left( \begin{array}{c} v _ {0} \cos (u _ {0}) - (1 - v _ {0}) \sin (u _ {0}) \\ v _ {0} \sin (u _ {0}) + (1 - v _ {0}) \cos (u _ {0}) \\ 1 - 2 v _ {0} \end{array} \right) \cdot \left( \begin{array}{c} x - v _ {0} \cos (u _ {0}) + (1 - v _ {0}) \sin (u _ {0}) \\ y - v _ {0} \sin (u _ {0}) - (1 - v _ {0}) \cos (u _ {0}) \\ z - v _ {0} \end{array} \right) = 0.
$$

En calculant ce produit scalaire, on obtient après simplification que l'équation du plan tangent en $M_{0} = \varphi(u_{0}, v_{0})$ est : 

$$
\begin{array}{r l} & {\big (v _ {0} \cos (u _ {0}) - (1 - v _ {0}) \sin (u _ {0}) \big) x + \big (v _ {0} \sin (u _ {0}) + (1 - v _ {0}) \cos (u _ {0}) \big) y} \\ & {\qquad + \big (1 - 2 v _ {0} \big) z = v _ {0} - 1.} \end{array}
$$

## SOLUTION DE L'EXERCICE 11.10

La courbe d'équation $x^{2} + y^{4} - 3xy + x = 1$ est une courbe implicite de la forme $F(x, y) = 0$ où $F : (x, y) \in \mathbb{R}^{2} \mapsto x^{2} + y^{4} - 3xy + x - 1$ . Le point de coordonnées $(2, 1)$ est bien un point de la courbe car $F(2, 1) = 0$ . L'application F est de classe $C^{\infty}$ sur $R^{2}$ et pour tout $(x, y) \in \mathbb{R}^{2}$ on a 

$$
\nabla F (x, y) = \binom{\partial_ {x} F (x, y)}{\partial_ {y} F (x, y)} = \binom{2 x - 3 y + 1}{4 y ^ {3} - 3 x}.
$$

On en déduit que $\nabla F(2,1) = (2,-2) \neq 0$ et par conséquent que le point de coordonnées (2, 1) est un point régulier de la courbe implicite du plan d'équation $x^{2} + y^{4} - 3xy + x = 1$ . 

## SOLUTION DE L'EXERCICE 11.11

1 - L'application $F$ est de classe $\mathcal{C}^{\infty}$ et puisque $\partial_{y}F(0,0) = -2 \neq 0$ , d'après le théorème des fonctions implicites, il existe un intervalle ouvert $I$ contenant 0, un intervalle ouvert $J$ contenant 0 et une unique application $f: I \to J$ de classe $\mathcal{C}^{\infty}$ tels que au voisinage de l'origine on ait 

$$
F (x, \psi (x)) = 0 \quad \Longleftrightarrow \quad y = f (x).
$$

2 - D'après le théorème des fonctions implicites on a $f(0)=0$ et en utilisant la relation (17) p. 812, on obtient $f'(0)=3/2$ . Pour déterminer $f''(0)$ , dérivons deux fois les deux membres de l'égalité $F(x,f(x))=0$ : 

$$
\begin{array}{r l} & {\frac {\partial^ {2} F}{\partial x ^ {2}} (x, f (x)) + 2 f ^ {\prime} (x) \frac {\partial^ {2} F}{\partial x \partial y} (x, f (x))} \\ & {\qquad + f ^ {\prime \prime} (x) \frac {\partial F}{\partial y} (x, f (x)) + f ^ {\prime} (x) ^ {2} \frac {\partial^ {2} F}{\partial y ^ {2}} (x, f (x)) = 0.} \end{array}\tag{26}
$$

En prenant $x = 0$ dans cette égalité, on obtient $f''(0) = 0$ . Le développement limité à l'ordre 2 de la fonction $f$ au voisinage de 0 est donc: $f(x) = \frac{3}{2}x + \mathcal{O}_0(x^2)$ . 3 - On en déduit que la tangente à la courbe au point $(0,0)$ a pour équation $y = 3x/2$ . Si on souhaite connaître la position de la courbe par rapport à sa tangente, on peut obtenir $f'''(0)$ en dérivant à nouveau les deux membres de la relation (26). On obtient $f'''(0) = -19/16$ ce qui montre qu'au voisinage de 0, l'application $f$ admet pour développement limité 

$$
f (x) = \frac {3}{2} x - \frac {1 9}{9 6} x ^ {3} + \mathcal {O} _ {0} (x ^ {3}).
$$

Ainsi, la courbe traverse sa tangente à l'origine. De plus, au voisinage de l'origine, elle est « proche » du graphe de la fonction polynomiale $p: x \mapsto \frac{3}{2}x - \frac{19}{96}x^3$ . Visualisons la courbe et sa tangente à l'aide de MAPLE au voisinage de l'origine : 

> fig1:=implicitplot(sin(x)-sin(y)+2*x-y, x=-3..3,y=-5..5) 

> fig2:=plot([3*x/2 - 19*x^3/96, 3*x/2], x=-3..3): 

> display({fig1, fig2}, scaling=constrained); 

SOLUTION DE L'EXERCICE 11.12 

1 - Puisque $F(0,0,1) = 0$ , une solution de $(\mathcal{E}_{0,0})$ est $x_3 = 1$ . On pourra vérifier que l'équation $(\mathcal{E}_{0,0})$ admet deux autres solutions: $\frac{-1 + \sqrt{5}}{2}$ et $\frac{-1 - \sqrt{5}}{2}$ . 

2 - Appliquons le théorème des fonctions implicites (théorème 11.4 p. 821); l'application $F$ est de classe $\mathcal{C}^{\infty}$ sur l'ouvert $\mathbb{R}^{3}$ , $F(0,0,1)=0$ et on a 

$$
\det \left(\frac {\partial F}{\partial x _ {3}} (0, 0, 1)\right) = - 2 \neq 0.
$$

Par conséquent il existe une unique application $f$ définie sur un voisinage $V$ de $(0,0)$ à valeurs dans un intervalle $I$ de $\mathbb{R}$ contenant 1 telle que pour tout $((x_{1},x_{2}),x_{3})\in V\times I$ on ait 

$$
F (x _ {1}, x _ {2}, x _ {3}) = 0 \quad \Longleftrightarrow \quad x _ {3} = f (x _ {1}, x _ {2}).
$$

Autrement dit, pour tout $(x_{1}, x_{2})$ proche de $(0, 0)$ (c'est-à-dire dans V) il existe un unique réel $x_{3} = f(x_{1}, x_{2})$ proche de 1 (c'est-à-dire dans I) solution de l'équation $(\mathcal{E}_{x_{1}, x_{2}})$ . 

3 - Le théorème des fonctions implicites affirme d'une part que $f$ est de classe $\mathcal{C}^{\infty}$ et satisfait $f(0,0) = 1$ et d'autre part que pour tout $(x_1,x_2) \in V$ on a $F(x_1,x_2,f(x_1,x_2)) = 0$ . En dérivant par rapport aux variables $x_1$ et $x_2$ cette dernière relation, on obtient 

$$
\left\{ \begin{array}{l} \partial_ {1} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) + \frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) \partial_ {3} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) = 0 \\ \partial_ {2} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) + \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) \partial_ {3} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) = 0 \end{array} \right.\tag{27}
$$

En prenant $(x_{1}, x_{2}) = (0, 0)$ et en utilisant le fait que $f(0, 0) = 1$ on obtient 

$$
\frac {\partial f}{\partial x _ {1}} (0, 0) = - \frac {\partial_ {1} F (0 , 0 , 1)}{\partial_ {3} F (0 , 0 , 1)} = - 1 \quad \mathrm{et} \quad \frac {\partial f}{\partial x _ {2}} (0, 0) = - \frac {\partial_ {2} F (0 , 0 , 1)}{\partial_ {3} F (0 , 0 , 1)} = \frac {1}{2}.
$$

Pour obtenir les dérivées secondes de $f$ en $(0,0)$ permettant d'établir le développement limité à l'ordre 2 de l'application $f$ , on dérive à nouveau les équations (27) par rapport aux variables $x_{1}$ et $x_{2}$ , puis on évalue le résultat au point $(0,0)$ . Par exemple, dérivons la première relation du système (27) par rapport à la variable $x_{1}$ ; on obtient 

$$
\begin{array}{l} \partial_ {1 1} ^ {2} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) + 2 \frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) \partial_ {1 3} ^ {2} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) \\ + \frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} (x _ {1}, x _ {2}) \partial_ {3} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) + \left(\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2})\right) ^ {2} \partial_ {3 3} ^ {2} F (x _ {1}, x _ {2}, f (x _ {1}, x _ {2})) = 0. \end{array}
$$

En prenant $(x_{1}, x_{2}) = (0, 0)$ , on établit à partir des valeurs des dérivées partielles premières de f en $(0, 0)$ obtenues précédemment, que 

$$
\frac {\partial^ {2} f}{\partial x _ {1} ^ {2}} (0, 0) = 4.
$$

De même, en dérivant la première équation de (27) par rapport à $x_{2}$ puis la seconde équation de (27) par rapport à $x_{2}$ , on obtient les valeurs des autres dérivées partielles secondes de $f$ en $(0,0)$ : 

$$
\frac {\partial^ {2} f}{\partial x _ {1} \partial x _ {2}} (0, 0) = - \frac {7}{4} \quad \mathrm{et} \quad \frac {\partial^ {2} f}{\partial x _ {2} ^ {2}} (0, 0) = \frac {3}{4}.
$$

On en conclut que le développement limité à l'ordre 2 de $f$ en $(0,0)$ est : 

$$
f (x _ {1}, x _ {2}) = 1 - x _ {1} + \frac {1}{2} x _ {2} + 2 x _ {1} ^ {2} - \frac {7}{8} x _ {1} x _ {2} + \frac {3}{8} x _ {2} ^ {2} + \mathcal {O} _ {(0, 0)} (\| (x _ {1}, x _ {2}) \| ^ {2}).
$$

## SOLUTION DE L'EXERCICE 11.13

Pour montrer que tous les points de la surface implicite S sont réguliers, il faut montrer que le gradient de F en un point $(x,y,z)$ de S n'est jamais nul. Ce gradient vaut 

$$
\nabla F (x, y, z) = \left( \begin{array}{c} 3 x ^ {2} + (x + y + z + 1) ^ {2} \\ 3 y ^ {2} + (x + y + z + 1) ^ {2} \\ 3 z ^ {2} + (x + y + z + 1) ^ {2} \end{array} \right).
$$

Chacune de ses composantes est une somme de carrés. Elle est nulle si et seulement si les deux termes sont nuls. On en déduit que le gradient de F est nul si et seulement si 

$$
x ^ {2} = 0, \quad y ^ {2} = 0, \quad z ^ {2} = 0 \quad \mathrm{et} \quad (x + y + z + 1) ^ {2} = 0.
$$

Ces quatre conditions ne pouvant être réalisées simultanément, on en déduit que le gradient de $F$ n'est jamais nul. Tous les points de la surface $S$ sont donc réguliers. 

## SOLUTION DE L'EXERCICE 11.14

1 - Le plan $\mathcal{P}$ passant par le point $A$ de coordonnées $(x_0, y_0, z_0)$ et dont un vecteur normal est le vecteur $\mathbf{e}_1$ de composantes $(\alpha, \beta, \gamma)$ a pour équation cartésienne $\alpha(x - x_0) + \beta(y - y_0) + \gamma(z - z_0) = 0$ . Elle se réécrit 

$$
\alpha x + \beta y + \gamma z = \alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}.
$$

2 - D'après la proposition 11.19 p. 829, un vecteur normal à l'ellipsoïde au point $M$ de coordonnées $(x_{1}, y_{1}, z_{1})$ est $\mathbf{n} = \nabla F(x_{1}, y_{1}, z_{1})$ où $F$ est l'application 

$$
F: (x, y, z) \in \mathbb {R} ^ {3} \longmapsto \frac {x ^ {2}}{a ^ {2}} + \frac {y ^ {2}}{b ^ {2}} + \frac {z ^ {2}}{c ^ {2}} - 1.
$$

On obtient qu'un vecteur normal a pour composantes $(2x_{1} / a^{2}, 2y_{1} / b^{2}, 2z_{1} / c^{2})$ . Le plan tangent à l'ellipsoïde en $M$ a donc pour équation 

$$
\frac {2 x _ {1}}{a ^ {2}} (x - x _ {1}) + \frac {2 y _ {1}}{b ^ {2}} (y - y _ {1}) + \frac {2 z _ {1}}{c ^ {2}} (z - z _ {1}) = 0.
$$

Étant donné que le point $M$ est un point de l'ellipse $\mathcal{E}$ , on a la relation $x_{1}^{2}/a^{2} + y_{1}^{2}/a^{2} + z_{1}^{2}/a^{2} = 1$ ; l'équation du plan tangent se réécrit donc 

$$
\frac {x _ {1}}{a ^ {2}} x + \frac {y _ {1}}{b ^ {2}} y + \frac {z _ {1}}{c ^ {2}} z = 1.
$$

3 - Notons tout d'abord que deux plans sont égaux si et seulement si ils ont des vecteurs normaux colinéaires et possèdent un point en commun. Un vecteur normal au plan $\mathcal{P}_{1}$ a pour composantes $(a_{1}, b_{1}, c_{1})$ et un vecteur normal au plan $\mathcal{P}_{2}$ a pour composantes $(a_{2}, b_{2}, c_{2})$ . Ces deux vecteurs sont colinéaires si et seulement si $^{(119)}$ $a_{1}/a_{2} = b_{1}/b_{2} = c_{1}/c_{2}$ . D'autre part, le point de coordonnées $(d_{2}/a_{2}, 0, 0)$ appartient au plan $\mathcal{P}_{2}$ . Ce point appartient au plan $\mathcal{P}_{1}$ si et seulement si $d_{2}\frac{a_{1}}{a_{2}} = d_{1}$ . Autrement dit on a établi que 

$$
\mathcal {P} _ {1} = \mathcal {P} _ {2} \quad \Longleftrightarrow \quad \left(\frac {a _ {1}}{a _ {2}} = \frac {b _ {1}}{b _ {2}} = \frac {c _ {1}}{c _ {2}} \quad \mathrm{et} \quad \frac {a _ {1}}{a _ {2}} = \frac {d _ {1}}{d _ {2}}\right),
$$

ce qui répond à la question. 

4 - Le plan $\mathcal{P}$ est tangent à l'ellipse $\mathcal{E}$ si et seulement si il existe $M \in \mathcal{E}$ tel que $\mathcal{P}$ coïncide avec le plan tangent à $\mathcal{E}$ en $M$ . On déduit des questions précédentes que le plan $\mathcal{P}$ est tangent à l'ellipse $\mathcal{E}$ si et seulement si il existe $(x_1, y_1, z_1) \in \mathbb{R}^3$ tel que 

$$
\frac {x _ {1} ^ {2}}{a ^ {2}} + \frac {y _ {1} ^ {2}}{b ^ {2}} + \frac {z _ {1} ^ {2}}{c ^ {2}} = 1 \quad \mathrm{et} \quad \frac {a ^ {2} \alpha}{x _ {1}} = \frac {b ^ {2} \beta}{y _ {1}} = \frac {c ^ {2} \gamma}{z _ {1}} = \alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}.
$$

Ces relations permettent d'exprimer $x_1, y_1$ et $z_1$ en fonction des réels $a, b, c, x_0, y_0$ et $z_0$ ; on a 

$$
x _ {1} = \frac {a ^ {2} \alpha}{\alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}}, y _ {1} = \frac {b ^ {2} \beta}{\alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}} \mathrm{et} z _ {1} = \frac {c ^ {2} \gamma}{\alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}}.
$$

Comme $\frac{x_1^2}{a^2} +\frac{y_1^2}{b^2} +\frac{z_1^2}{c^2} = 1$ , on en déduit que le plan $\mathcal{P}$ est tangent à l'ellipse $\mathcal{E}$ si et seulement si 

$$
a ^ {2} \alpha^ {2} + b ^ {2} \beta^ {2} + c ^ {2} \gamma^ {2} = (\alpha x _ {0} + \beta y _ {0} + \gamma z _ {0}) ^ {2}.
$$

Le vecteur $\mathbf{e}_{1}$ , normal au plan $\mathcal{P}$ , a pour coordonnées $(\alpha, \beta, \gamma)$ . On peut donc réécrire cette condition sous la forme $q(\mathbf{e}_{1}) = 0$ où $q$ est la forme quadratique sur $\mathbb{R}^{3}$ définie par 

$$
q: (X, Y, Z) \in \mathbb {R} ^ {3} \longmapsto a ^ {2} X ^ {2} + b ^ {2} Y ^ {2} + c ^ {2} Z ^ {2} - (X x _ {0} + Y y _ {0} + Z z _ {0}) ^ {2}.
$$

5 - Si on fait passer par le point $A$ trois plans tangents à l'ellipsoïde $\mathcal{E}$ qui de plus sont perpendiculaires deux à deux alors leur trois vecteurs normaux $\mathbf{n}_{1}$ , $\mathbf{n}_{2}$ et $\mathbf{n}_{3}$ forment une base orthogonale de $\mathbb{R}^{3}$ (car les plans sont au nombre de trois et sont perpendiculaires entre eux). De plus, ces vecteurs vérifient, d'après la question 4, la relation $q(\mathbf{n}_{i}) = 0$ pour tout $i \in \{1, 2, 3\}$ . En considérant les vecteurs $\mathbf{e}_{i} = \mathbf{n}_{i}/\|\mathbf{n}_{i}\|$ pour $i \in \{1, 2, 3\}$ , on obtient une base orthonormée $\{\mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3}\}$ de $\mathbb{R}^{3}$ pour laquelle 

$$
\forall i \in \{1, 2, 3 \} q (\mathbf {e} _ {i}) = 0.
$$

Réciproquement, supposons que trois vecteurs $\mathbf{e}_{1}$ , $\mathbf{e}_{2}$ et $\mathbf{e}_{3}$ forment une base orthonormée de $\mathbb{R}^{3}$ et satisfont $q(\mathbf{e}_{i}) = 0$ , $i \in \{1,2,3\}$ . D'après la question 4, chaque plan passant par le point $A$ et de vecteur normal $\mathbf{e}_{i}$ sera tangent à l'ellipsoïde $\mathcal{E}$ . 

6 - D'après l'exercice 8.11 p. 520 on sait qu'il existe une base $\{\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3\}$ de $\mathbb{R}^3$ telle que $q(\mathbf{e}_1) = q(\mathbf{e}_2) = q(\mathbf{e}_3) = 0$ si et seulement si la trace de la forme quadratique $q$ est nulle. La trace de la forme quadratique $q$ obtenue à la question 4 peut s'évaluer en écrivant la matrice de $q$ dans la base canonique de $\mathbb{R}^3$ : la trace correspond à la somme des éléments diagonaux, autrement dit la trace de $q$ est la somme des coefficients devant les termes en $\alpha^2$ , $\beta^2$ et $\gamma^2$ dans l'expression « développée » de $q$ . On a 

$$
\operatorname{Tr} (q) = \left(a ^ {2} - x _ {0} ^ {2}\right) + \left(b ^ {2} - y _ {0} ^ {2}\right) + \left(c ^ {2} - z _ {0} ^ {2}\right).
$$

On en déduit que le point $A(x_{0},y_{0},z_{0})$ est un point de $\mathbb{R}^{3}$ par lequel on peut faire passer trois plans tangents à $\mathcal{E}$ qui sont perpendiculaires entre eux si et seulement si 

$$
x _ {0} ^ {2} + y _ {0} ^ {2} + z _ {0} ^ {2} = a ^ {2} + b ^ {2} + c ^ {2}.
$$

L'ensemble de ces points est une sphère centrée en l'origine et ayant pour rayon $\sqrt{a^{2} + b^{2} + c^{2}}$ . 

## SOLUTION DE L'EXERCICE 11.15

1 - a) Lorsque $\varphi_0 \in] - \frac{\pi}{2}, \frac{\pi}{2}[$ le parallèle $P_{\varphi_0}$ est un cercle situé dans le plan d'équation $z = R \sin(\varphi_0)$ , de centre $(0, 0, R \sin(\varphi_0))$ et de rayon $R \cos(\varphi_0)$ . Lorsque $\varphi_0 = \frac{\pi}{2}$ (resp. $\varphi_0 = -\frac{\pi}{2}$ ), le parallèle $P_{\varphi_0}$ est le point de coordonnées $(0, 0, 1)$ (resp. $(0, 0, -1)$ ). 

b) La dérivée de l'application $\pi_{\varphi_0}$ pour $\varphi_0\in ]-\frac{\pi}{2},\frac{\pi}{2}[$ en $\theta\in\mathbb{R}$ est : 

$$
\pi_ {\varphi_ {0}} ^ {\prime} (\theta) = \left( \begin{array}{c} - R   \sin (\theta)   \cos (\varphi_ {0}) \\ R   \cos (\theta)   \cos (\varphi_ {0}) \\ 0 \end{array} \right).
$$

Comme d'une part pour $\varphi_0 \in] - \frac{\pi}{2}, \frac{\pi}{2}[$ on a $\cos(\varphi_0) \neq 0$ et comme d'autre part les fonction sinus et cosinus ne s'annulent jamais simultanément, on peut affirmer que le vecteur $\pi_{\varphi_0}'(\theta)$ n'est jamais nul, quel que soit $\theta \in \mathbb{R}$ . D'après la définition 11.12 p. 754, un vecteur tangent au parallèle $P_{\varphi_0}$ au point de longitude $\theta$ est $\pi_{\varphi_0}'(\theta)$ . Sa norme euclidienne vaut 

$$
\| \pi_ {\varphi_ {0}} ^ {\prime} (\theta) \| = \left(R ^ {2} \cos^ {2} (\varphi_ {0}) \left(\sin^ {2} (\theta) + \cos^ {2} (\theta)\right)\right) ^ {\frac {1}{2}} = R | \cos (\varphi_ {0}) | = R \cos (\varphi_ {0}).
$$

2 - a) Le parallèle $P_{\varphi_0}$ est une courbe qui coïncide avec la courbe $C$ qui est l'image de l'arc paramétré $\gamma$ associée à l'application $f$ constante égale à $\varphi_0$ . 

b) La dérivée de l'application $\gamma$ en $\theta \in \mathbb{R}$ est : 

$$
\gamma^ {\prime} (\theta) = \left( \begin{array}{c} - R   \sin (\theta)   \cos (f (\varphi)) - R   f ^ {\prime} (\theta)   \cos (\theta)   \sin (f (\varphi)) \\ R   \cos (\theta)   \cos (f (\varphi)) - R   f ^ {\prime} (\theta)   \sin (\theta)   \sin (f (\varphi)) \\ R   f ^ {\prime} (\varphi)   \cos (f (\varphi)) \end{array} \right).
$$

La norme euclidienne du vecteur $\gamma'(\theta)$ est 

$$
\| \gamma^ {\prime} (\theta) \| = R \sqrt {\cos (f (\theta)) ^ {2} + (f ^ {\prime} (\theta)) ^ {2}}.
$$

Comme $f$ est une application à valeurs dans $[- \frac{\pi}{2}, \frac{\pi}{2}]$ , quel que soit $\theta \in I$ on a $\cos(f(\theta)) \neq 0$ , ce qui implique que $\|\gamma'(\theta)\| \neq 0$ (le terme sous le radical est la somme de deux termes positifs dont l'un au moins est non nul) et donc que $\gamma'(\theta)$ est non nul. D'après la définition 11.12 p. 754, $\gamma'(\theta)$ est un vecteur tangent à la courbe $C$ au point de longitude $\theta$ . 

3 - a) Les composantes des vecteurs $\tau_{C} = \gamma'(\theta_{0})$ et $\tau_{P} = \pi_{\varphi_{0}}^{\prime}(\theta_{0})$ ont été déterminées aux questions précédentes. Le produit scalaire entre le vecteur $\tau_{C}$ et le vecteur $\tau_{P}$ vaut $^{(120)}$ : 

$$
\gamma^ {\prime} (\theta_ {0}) \cdot \pi_ {\varphi_ {0}} ^ {\prime} (\theta_ {0}) = R ^ {2} \cos^ {2} (\varphi_ {0}).
$$

Le produit vectoriel entre ces deux vecteurs vaut $^{(120)}$ : 

$$
\begin{array}{r c l} \gamma^ {\prime} (\theta_ {0}) \wedge \pi_ {\varphi_ {0}} ^ {\prime} (\theta_ {0}) & = & \left( \begin{array}{c} - R ^ {2}   f ^ {\prime} (\theta_ {0})   \cos (\theta_ {0})   \cos^ {2} (f (\theta_ {0})) \\ - R ^ {2}   f ^ {\prime} (\theta_ {0})   \sin (\theta_ {0})   \cos^ {2} (f (\theta_ {0})) \\ - R ^ {2}   f ^ {\prime} (\theta_ {0})   \cos (f (\theta_ {0}))   \sin (f (\theta_ {0})) \end{array} \right) \\ & = & - R ^ {2}   f ^ {\prime} (\theta_ {0})   \cos (f (\theta_ {0})) \left( \begin{array}{c} \cos (\theta_ {0})   \cos (f (\theta_ {0})) \\ \sin (\theta_ {0})   \cos (f (\theta_ {0})) \\ \sin (f (\theta_ {0})) \end{array} \right). \end{array}
$$

b) En utilisant les relations de calcul vectoriel : 

$$
\begin{array}{r} \tau_ {C} \cdot \tau_ {P} = \left\| \tau_ {C} \right\| \left\| \tau_ {P} \right\| \cos (\alpha) \\ \left\| \tau_ {C} \wedge \tau_ {P} \right\| = \left\| \tau_ {C} \right\| \left\| \tau_ {P} \right\| | \sin (\alpha) | \end{array}
$$

$\text{ou } \alpha \in] - \frac{\pi}{2}, \frac{\pi}{2}[\text{ désigne l'angle formé par le vecteur } \tau_C \text{ et le vecteur } \tau_P, \text{ on en déduit que}$ 

$$
| \tan (\alpha) | = \frac {| \sin (\alpha) |}{| \cos (\alpha) |} = \frac {\| \tau_ {C} \wedge \tau_ {P} \|}{| \tau_ {C} \cdot \tau_ {P} |}.
$$

On a $|\tau_C \cdot \tau_P| = R^2 \cos^2(\varphi_0)$ et $\|\tau_C \wedge \tau_P\| = R^2 |f'(\theta_0)| |\cos(f(\theta_0))|$ . De plus, comme $f(\theta_0) \in] - \frac{\pi}{2}, \frac{\pi}{2}[,$ on a $\cos(f(\theta_0)) > 0$ . On en déduit que 

$$
| \tan (\alpha) | = \frac {| f ^ {\prime} (\theta_ {0}) |}{\cos (\varphi (\theta_ {0}))}.
$$

4 - a) La fonction tangente est dérivable sur $] - \frac{\pi}{2}, \frac{\pi}{2}[$ . Pour $x \in ] - \frac{\pi}{2}, \frac{\pi}{2}[$ , on a $\frac{x}{2} + \frac{\pi}{4} \in ]0, \frac{\pi}{2}[$ et la fonction tangente est dérivable sur $]0, \frac{\pi}{2}[$ à valeurs dans $]0, +\infty[$ . Comme la fonction logarithme est dérivable sur $]0, +\infty[$ , on en déduit que l'application $g$ est dérivable sur $] - \frac{\pi}{2}, \frac{\pi}{2}[$ . Pour $x \in ] - \frac{\pi}{2}, \frac{\pi}{2}[$ , on obtient en utilisant la formule de dérivation d'une fonction composée : 

$$
\begin{array}{r c l} g ^ {\prime} (x) & = & \left(\tan \left(\frac {1}{2} x + \frac {\pi}{4}\right)\right) ^ {\prime} \times \left(\tan \left(\frac {1}{2} x + \frac {\pi}{4}\right)\right) ^ {- 1} \\ & = & \frac {1}{2} \frac {1}{\cos^ {2} \left(\frac {1}{2} x + \frac {\pi}{4}\right)} \times \frac {1}{\tan \left(\frac {1}{2} x + \frac {\pi}{4}\right)} = \frac {1}{2 \sin \left(\frac {1}{2} x + \frac {\pi}{4}\right) \cos \left(\frac {1}{2} x + \frac {\pi}{4}\right)} \\ & = & \frac {1}{\sin (x + \frac {\pi}{2})} = \frac {1}{\cos (x)}. \end{array}
$$

b) Pour $\alpha \in [0, \frac{\pi}{2}[$ , on a $\tan(\alpha) \geqslant 0$ et par conséquent $\tan(\alpha) = \frac{f'(\theta)}{\cos(f(\theta))}$ , pour tout $\theta \in I$ . On en déduit que pour tout $(\theta, \theta_1) \in I^2$ 

$$
\int_ {\theta_ {1}} ^ {\theta} \tan (\alpha) \mathrm{d} t = \int_ {\theta_ {1}} ^ {\theta} \frac {f ^ {\prime} (t)}{\cos (f (t))} \mathrm{d} t.
$$

On a $\int_{\theta_1}^{\theta}\tan (\alpha)\mathrm{d}t = (\theta -\theta_1)\tan (\alpha)$ et en effectuant le changement de variable $y = f(t)$ , on obtient 

$$
\begin{array}{r c l} \int_ {\theta_ {1}} ^ {\theta} \frac {f ^ {\prime} (t)}{\cos (f (t))} \mathrm{d} t & = & \int_ {f (\theta_ {1})} ^ {f (\theta)} \frac {1}{\cos (y)} \mathrm{d} y = \left[ \ln (\tan (\frac {1}{2} y + \frac {\pi}{4})) \right] _ {f (\theta_ {1})} ^ {f (\theta)} \\ & = & \ln (\tan (\frac {1}{2} f (\theta) + \frac {\pi}{4})) - \ln (\tan (\frac {1}{2} f (\theta_ {1}) + \frac {\pi}{4})). \end{array}
$$

On en conclut que pour tout $\theta\in I$ 

$$
(\theta - \theta_ {1}) \tan (\alpha) = \ln (\tan (\frac {1}{2} f (\theta) + \frac {\pi}{4})) - \ln (\tan (\frac {1}{2} \varphi_ {1} + \frac {\pi}{4}))\tag{28}
$$

$\mathrm{où}\varphi_{1} = f(\theta_{1}).$ 

5 - a) Si $\alpha > 0$ alors $\lim_{\theta \to +\infty} (\theta - \theta_1) \tan(\alpha) = +\infty$ et la relation (28) indique que $\lim_{\theta \to +\infty} \ln(\tan(\frac{1}{2} f(\theta) + \frac{\pi}{4})) = +\infty$ . Comme l'application logarithme est strictement croissante et admet pour limite $+\infty$ en $+\infty$ , cela signifie que $\lim_{\theta \to +\infty} \tan(\frac{1}{2} f(\theta) + \frac{\pi}{4}) = +\infty$ . Pour tout $\theta \in \mathbb{R}$ , on a $f(\theta) \in] - \frac{\pi}{2}, \frac{\pi}{2}[$ et par conséquent $\frac{1}{2} f(\theta) + \frac{\pi}{4} \in]0, \frac{\pi}{2}[$ . La fonction tangente étant une application strictement croissante sur $]0, \frac{\pi}{2}[$ de limite $+\infty$ en $\frac{\pi}{2}$ , on en déduit que $\lim_{\theta \to +\infty} \varphi(\theta) = \frac{\pi}{2}$ . 

Par ailleurs, on a $\lim_{\theta\to-\infty}(\theta-\theta_{1})\tan(\alpha)=-\infty$ et un raisonnement analogue permet d'établir que $\lim_{\theta\to+\infty}\varphi(\theta)=-\frac{\pi}{2}$ . 

Comme l'application $f$ est continue, le théorème des valeurs intermédiaires $^{(121)}$ indique qu'il existe $\theta_{2} \in \mathbb{R}$ tel que $\varphi(\theta_{2}) = 0$ . Cela signifie que la loxodromie traverse l'équateur au point de longitude $\theta_{2}$ . 

(121) 

b) Lorsque $\alpha = 0$ , l'application $f$ est constante (elle vaut $\varphi_1$ ) et la courbe $\gamma$ correspond au parallèle $P_{\varphi_1}$ . 

## Intégrale multiple

La construction de « l'intégrale multiple », i.e. de l'intégrale des fonctions de plusieurs variables réelles, présentée ici reprend les étapes de la construction qui a été menée pour l'intégrale d'une fonction d'une variable réelle dans le Cours de première année, chap. 18, qui est habituellement qualifiée d'« intégrale simple » par opposition à « intégrale multiple ». Dans un premier temps, nous allons définir l'intégrale multiple d'une fonction en escalier sur un pavé $P$ de $\mathbb{R}^n$ , $n \geqslant 2$ (un pavé étant la généralisation naturelle à $\mathbb{R}^n$ de la notion d'intervalle dans $\mathbb{R}$ ). Puis nous étendrons la définition d'intégrale multiple sur un pavé à un ensemble de fonctions beaucoup plus grand, dites fonctions intégrables au sens de Riemann. Il restera ensuite à définir la notion d'intégrale multiple pour des fonctions définies sur un ensemble borné quelconque de $\mathbb{R}^n$ . Outre le fait que le principe de la construction de l'intégrale multiple reprend le cheminement de la construction de l'intégrale simple, nous verrons dans la seconde partie du chapitre que les méthodes de calcul d'une intégrale multiple consistent principalement à écrire une telle intégrale à l'aide d'integrales simples et à recourir aux techniques de calcul des intégrales simples présentées dans le Cours de première année. 

## 12.1 Définition et premières propriétés

## 12.1.1 Fonctions en escalier sur un pavé de $\mathbb{R}^n$

DÉFINITION 12.1 (Pavé de $\mathbb{R}^n$ ) $\times$ On appelle pavé de $\mathbb{R}^n$ tout sous-ensemble P de $\mathbb{R}^n$ de la forme $\mathrm{P} = [a_1, b_1] \times \cdots \times [a_n, b_n]$ où pour tout $i \in \{1, \dots, n\}$ les réels $a_i$ et $b_i$ vérifient $a_i < b_i$ . $\times$ On appelle mesure du pavé $\mathrm{P} = \prod_{i=1}^{n}[a_i, b_i]$ le réel strictement positif $m(\mathrm{P}) = \prod_{i=1}^{n}(b_i - a_i)$ . 

Les pavés de R sont les intervalles fermés et bornés ; la mesure d'un pavé est égale à la longueur de l'intervalle. Dans $R^{2}$ , les pavés correspondent à des rectangles dont les côtés sont parallèles aux axes de coordonnées et la mesure d'un pavé est égale à l'aire du rectangle. 

Rappelons $^{(1)}$ qu'une subdivision d'un intervalle $[a,b]$ de R est une famille finie $\sigma=(c_{j})_{j\in\{0,\ldots,p\}}$ ( $p\in N^{*}$ ) de réels vérifiant : 

$$
1. \forall j \in \{0, \dots , p \} c _ {j} \in [ a, b ],
$$

2. $c_{0} = a$ et $c_{p} = b$ , 

3. $\forall j\in \{1,\dots ,p\} c_{j - 1} <   c_j.$ 

Les réels $c_{j}$ sont appelés les nœuds de la subdivision $\sigma$ . 

Dans $\mathbb{R}^n$ , une subdivision d'un pavé est définie de la manière suivante. 

DÉFINITION 12.2 (Subdivision d'un pavé de $\mathbb{R}^n$ ) $\times$ Dans $\mathbb{R}^n$ , on appelle subdivision du pavé $P = \prod_{i=1}^{n}[a_i, b_i]$ une famille $\sigma = \{\sigma_1, \ldots, \sigma_n\}$ où pour chaque $i \in \{1, \ldots, n\}$ , $\sigma_i$ désigne une subdivision de l'intervalle $[a_i, b_i]$ . $\times$ Pour tout $i \in \{1, \ldots, n\}$ , notons $c_{i,0}, \ldots, c_{i,p_i}$ les nœuds de la subdivision $\sigma_i$ . Les pavés $\prod_{i=1}^{n}[c_{i,k_i}, c_{i,k_{i+1}}]$ pour $k_i \in \{0, \ldots, p_i - 1\}$ sont appelés les cellules de la subdivision $\sigma$ de $P = \prod_{i=1}^{n}[a_i, b_i]$ . 

Dans $\mathbb{R}^2$ , une subdivision d'un pavé correspond à un « découpage » du pavé en un nombre fini de rectangles de côtés parallèles aux axes de coordonnées, voir la figure 1. Chacun de ces rectangles, qui lui-même est un pavé, est appelé cellule de la subdivision. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/d35a8b7b86d3321ae042fa37acf8f9db00f3064ffcca77f3f0042fc8aad2c869.jpg)



Fig. 1 Une subdivision d'un pavé du plan où la cellule $[c_{1,3}, c_{1,4}] \times [c_{2,1}, c_{2,2}]$ a été grisée.


De la même manière, dans $\mathbb{R}^n$ une subdivision d'un pavé correspond à un « découpage » du pavé en un nombre fini de pavés (les cellules). Pour toute subdivision d'un pavé P, la mesure du pavé $m(P)$ est égale à la somme des mesures des cellules $(P_k)_{k\in\{1,\ldots,N\}}$ formant la subdivision: $m(P) = \sum_{k=1}^{N} m(P_k)$ . Si toutes les cellules $(P_k)_{k\in\{1,\ldots,N\}}$ de la subdivision du pavé P ont la même mesure, on dit que la subdivision du pavé P est uniforme. 

DÉFINITION 12.3 (Fonction en escalier)
Soit f une application définie sur un pavé P de $\mathbb{R}^n$ , à valeurs dans $\mathbb{R}$ .
✗ L'application f est dite en escalier sur le pavé P si f est bornée sur P et s'il existe une subdivision du pavé P telle que f soit constante sur l'intérieur $^{(2)}$ de chaque cellule de la subdivision.
✗ Une subdivision du pavé P est dite adaptée à l'application en escalier f si f est constante sur l'intérieur de chaque cellule de la subdivision. 

Example Soit $\mathrm{P} = [0,3] \times [0,3]$ un pavé de $\mathbb{R}^2$ . L'application 

$$
(x _ {1}, x _ {2}) \in \mathrm{P} \longmapsto \max \{\mathrm{E} (x _ {1}), \mathrm{E} (x _ {2}) \} \in \mathbb {R},
$$

où E désigne la fonction partie entière $^{(3)}$ , est une application en escalier. Une subdivision adaptée est définie par les neuf cellules $\{[i,i+1]\times[j,j+1]\}_{0\leqslant i,j\leqslant2}$ . On peut visualiser graphiquement cette application avec MAPLE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/894776a9fd6fba8874736ef589d8f297bfabcec7e26e8229b45b276b6c803e3e.jpg)


Contrairement à ce qui a été vu pour les fonctions en escalier $^{(4)}$ sur R, une fonction en escalier sur un pavé P de $R^{n}$ avec $n \geqslant 2$ peut prendre un nombre infini de valeurs. En effet, à l'intérieur de chaque pavé la fonction ne prend qu'une seule valeur et il y a un nombre fini de pavés dans chaque subdivision mais la valeur de la fonction en escalier sur la frontière des pavés n'est pas imposée et peut prendre un nombre infini de valeurs. 

Remarque L'ensemble des applications en escalier sur un pavé P de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ est un sous-espace vectoriel de l'espace vectoriel $\mathcal{A}(\mathrm{P},\mathbb{R})$ des applications de P dans $\mathbb{R}$ . 

## 12.1.2 Intégrale d'une fonction en escalier

```txt
DÉFINITION 12.4 (Intégrale d'une fonction en escalier)
Soient f une fonction en escalier sur un pavé P et σ une subdivision adaptée à f. Désignons par P₁,...,Pₙ les cellules de cette subdivision et par λ₁,...,λₙ les valeurs constantes prises par f sur l'intérieur de chaque cellule.
On appelle intégrale de f sur le pavé P le réel
Iσ(f) = ∑k=1N m(Pk) λk
où m(Pk) désigne la mesure de la cellule Pk. Cette intégrale est notée ∫p f ou encore ∫p f(x) dx. 
```

## Remarques

1. On peut montrer que la valeur de $I_{\sigma}(f)$ ne dépend pas du choix de la subdivision $\sigma$ adaptée à $f$ . 

2. Si $f$ est la fonction constante égale à 1 alors $I_{\sigma}(f) = \sum_{k=1}^{N} m(\mathrm{P}_{k}) = m(\mathrm{P})$ , autrement dit, l'intégrale de la fonction constante égale à 1 sur un pavé fournit la mesure du pavé (l'aire du pavé dans $\mathbb{R}^2$ , le volume du pavé dans $\mathbb{R}^3$ ). 

3. On peut donner une interprétation géométrique à la notion d'intégrale d'une fonction en escalier sur un pavé. Si $f$ est une fonction positive en escalier sur un pavé P de $\mathbb{R}^{2}$ alors $m(\mathrm{P}_{k})\lambda_{k}$ s'interprète comme le volume du parallélépipède rectangle de base le rectangle $\mathrm{P}_{k}$ et de hauteur $\lambda_{k}$ , voir la figure 2. Ainsi, $I_{\sigma}(f)=\sum_{k=1}^{N}m(\mathrm{P}_{k})\lambda_{k}$ peut s'interpréter comme le volume compris entre la surface d'équation $z=f(x,y)$ pour $(x,y)\in\mathrm{P}$ et le plan d'équation $x_{3}=0$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/7df5d5e62df5ba3be9d631c463e5814d96032e90b46f6e054a5d0557b6231642.jpg)



Fig. 2 Interprétation géométrique de l'intégrale d'une fonction en escalier.


## Exemples

1. Considérons l'application $f$ définie sur le pavé $P = [0,3] \times [0,3]$ par 

$$
f: (x _ {1}, x _ {2}) \in \mathrm{P} \longmapsto \max \{\mathrm{E} (x _ {1}), \mathrm{E} (x _ {2}) \} \in \mathbb {R}.
$$

L'application $f$ est en escalier sur P et est constante sur l'intérieur de chacune des neufs cellules $\{[i, i + 1] \times [j, j + 1]\}_{(i,j) \in \{0,1,2\}}$ qui forment une subdivision du pavé P. Pour cette subdivision, la mesure des cellules est constante (on a une subdivision uniforme) et est égale à 1. Les valeurs prises par l'application $f$ sur l'intérieur de chacune de ces neuf cellules sont données sur la figure 3. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/fdb026f33dfbc824cbaccd665498f79c5d3b72efc14769448a67a0c627594bb4.jpg)



Fig. 3 Valeurs prises sur l'intérieur de chaque cellule par l'application $f:(x_{1},x_{2})\in[0,3]^{2}\mapsto\max\{\mathrm{E}(x_{1}),\mathrm{E}(x_{2})\}$ .


D'après la définition 12.4, on a : 

$$
\int_ {[ 0, 3 ] \times [ 0, 3 ]} f = 0 + 1 + 2 + 1 + 1 + 2 + 2 + 2 + 2 = 1 3.
$$

2. Dans $\mathbb{R}^2$ , considérons la subdivision uniforme du pavé $[0,1] \times [0,1]$ en $n^2$ cellules $(C_{ij})_{(i,j) \in \{1,\ldots,n\}^2}$ ( $n \in \mathbb{N}^*$ ) définies par 

$$
C _ {i j} = \left[ \frac {i - 1}{n}, \frac {i}{n} \right] \times \left[ \frac {j - 1}{n}, \frac {j}{n} \right]
$$

et l'application en escalier $\phi_n$ définie sur $[0,1]^2$ par la valeur constante $ij/n^2$ qu'elle prend sur l'intérieur de chaque cellule $^{(5)}$ $C_{ij}$ , voir la figure 4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/f2b25f4be6fd2bb3b446e743360210107665142f8f6c9651f219f1aabf737eb3.jpg)



Fig. 4 Valeurs prises sur chaque cellule du pavé $[0,1]^2$ par l'application $\phi_n$ .


D'après la définition 12.4, l'intégrale de $\phi_{n}$ sur le pavé $[0,1]^{2}$ vaut 

$$
\int_ {[ 0, 1 ] ^ {2}} \phi_ {n} = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} m (C _ {i j}) \frac {i j}{n ^ {2}}.
$$

Étant donné que la mesure de toutes les cellules $C_{ij}$ vaut $1/n^{2}$ , on obtient 

$$
\int_ {[ 0, 1 ] ^ {2}} \phi_ {n} = \frac {1}{n ^ {4}} \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} i j = \frac {1}{n ^ {4}} \left(\sum_ {i = 1} ^ {n} i\right) \times \left(\sum_ {j = 1} ^ {n} j\right) = \frac {(n + 1) ^ {2}}{4 n ^ {2}}
$$

car $\sum_{i=1}^{n} i = \frac{1}{2} n (n+1)$ . 

Exercice 12.1 Montrer que l'intégrale sur le pavé $[0,1]^2$ de l'application en escalier $\psi_n$ ( $n \in \mathbb{N}^*$ ) définie sur l'intérieur de chaque cellule $C_{ij} = \left[\frac{i-1}{n}, \frac{i}{n}\right] \times \left[\frac{j-1}{n}, \frac{j}{n}\right]$ où $(i,j) \in \{1,\dots,n\}^2$ par $\psi_n(x_1,x_2) = \frac{(i-1)(j-1)}{n^2}$ vaut $(n-1)^2/(4n^2)$ . 

## 12.1.3 Fonctions Riemann-intégrables sur un pavé

On étend la notion d'intégrale des fonctions en escalier sur un pavé de $\mathbb{R}^{n}$ aux fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}$ d'une manière similaire $^{(6)}$ à celle qui a permis d'étendre la notion d'intégrale des fonctions en escalier sur un intervalle $[a,b]$ aux fonctions de $\mathbb{R}$ dans $\mathbb{R}$ . 

DÉFINITION 12.5 (Riemann-intégrabilité sur un pavé)
Une application f définie sur un pavé P de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ est dite intégrable au sens de Riemann (ou encore Riemann-intégrable ou plus simplement intégrable) sur P si pour tout réel $\varepsilon$ strictement positif, il existe deux applications $\psi_{\varepsilon}$ et $\phi_{\varepsilon}$ de P dans $\mathbb{R}$ , en escalier sur P, telles que
1. $\forall x \in P \quad \psi_{\varepsilon}(x) \leqslant f(x) \leqslant \phi_{\varepsilon}(x)$ ,
2. $\int_{P} (\phi_{\varepsilon} - \psi_{\varepsilon}) \leqslant \varepsilon$ . 

## Remarques

1. Une fonction $f$ en escalier sur un pavé P est intégrable au sens de Riemann sur P puisque les conditions de la définition 12.5 sont satisfaites en considérant $\phi_{\varepsilon} = \psi_{\varepsilon} = f$ pour tout $\varepsilon \in \mathbb{R}_{+}^{*}$ . 

2. Une fonction $f$ en escalier sur un pavé P ayant été supposée bornée (voir la définition 12.3), une application intégrable au sens de Riemann sur un pavé P est bornée sur P d'après la condition 1 de la définition 12.5. 

Pour une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$ intégrable au sens de Riemann sur un pavé $P$ , on peut $^{(7)}$ d'après la définition 12.5 construire deux suites de fonctions en escalier $(\psi_{k})_{k\in\mathbb{N}}$ et $(\phi_{k})_{k\in\mathbb{N}}$ telles que : 

1. $\forall k\in \mathbb{N}$ $\forall x\in \mathrm{P}$ $\psi_k(x)\leqslant f(x)\leqslant \phi_k(x),$ 

$$
2. \lim _ {k \to \infty} \int_ {\mathrm{P}} (\phi_ {k} - \psi_ {k}) = 0.
$$

On peut montrer que les suites $(\int_{\mathbb{P}}\psi_{k})_{k\in\mathbb{N}}$ et $(\int_{\mathbb{P}}\phi_{k})_{k\in\mathbb{N}}$ sont des suites de Cauchy dans R et comme R est complet $^{(8)}$ , cela implique qu'elles sont convergentes. On peut par ailleurs montrer qu'elles ont une même limite qui dépend uniquement de f et de P. Cela justifie que l'on introduise la définition suivante. 

DÉFINITION 12.6 Soit $f$ une fonction de $\mathbb{R}^n$ dans $\mathbb{R}$ intégrable au sens de Riemann sur un pavé $P$ de $\mathbb{R}^n$ . On appelle intégrale de $f$ sur $P$ le réel $I = \lim_{k\to \infty}\int_{P}\psi_k = \lim_{k\to \infty}\int_{P}\phi_k$ que l'on note $\int_{P}f$ ou $\int_{P}f(x)\mathrm{d}x$ . 

Inversement, pour une fonction $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ donnée, si on dispose de deux suites $(\psi_{k})_{k\in\mathbb{N}}$ et $(\phi_{k})_{k\in\mathbb{N}}$ de fonctions en escalier sur un pavé P de $\mathbb{R}^{n}$ telles que : 

1. $\forall k\in \mathbb{N}\quad \forall x\in \mathrm{P}\quad \psi_k(x)\leqslant f(x)\leqslant \phi_k(x),$ 

2. $\lim_{k\to \infty}\int_{\mathrm{P}}(\phi_k - \psi_k) = 0,$ 

alors on peut en déduire que $f$ est intégrable au sens de Riemann sur le pavé P avec 

$$
\int_ {\mathrm{P}} f (x) \mathrm{d} x = \lim _ {k \rightarrow \infty} \int_ {\mathrm{P}} \psi_ {k} = \lim _ {k \rightarrow \infty} \int_ {\mathrm{P}} \phi_ {k}.
$$

En effet, la convergence de la suite $(I_{k})_{k}$ de terme général $I_{k} = \int_{\mathbb{P}} (\phi_{k} - \psi_{k})$ vers 0 donnée par la condition 2, se traduit par $^{(9)}$ 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N _ {\varepsilon} \in \mathbb {N} \quad \forall k \in \mathbb {N} \quad (k \geqslant N _ {\varepsilon} \implies I _ {k} \leqslant \varepsilon).
$$

On en déduit que pour tout $\varepsilon\in\mathbb{R}_{+}^{*}$ , les fonctions en escalier $\phi_{N_{\varepsilon}}$ et $\psi_{N_{\varepsilon}}$ , d'une part vérifient 

$$
\int_ {\mathrm{P}} \left(\phi_ {N _ {\varepsilon}} - \psi_ {N _ {\varepsilon}}\right) \leqslant \varepsilon
$$

et d'autre part, d'après la condition 1, vérifient 

$$
\forall x \in \mathrm{P} \quad \psi_ {N _ {\varepsilon}} (x) \leqslant f (x) \leqslant \phi_ {N _ {\varepsilon}} (x).
$$

Les deux conditions de la définition 12.6 étant satisfaites, on en conclut que l'application f est Riemann-intégrable sur P. 

## Remarques

1. Dans le cas où $n \geqslant 2$ , l'intégrale sur un pavé P d'une fonction de $R^{n}$ dans R Riemann-intégrable sur P est qualifiée d'intégrale multiple. Cette dénomination est opposée à l'intégrale sur un intervalle fermé et borné [a, b] d'une fonction de R dans R Riemann-intégrable sur [a, b] qui est qualifiée d'intégrale simple. 

2. De nombreuses notations sont employées pour désigner l'intégrale d'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$ Riemann-intégrable sur un pavé P. On rencontrera par exemple à la place de $\int_{\mathrm{P}} f(x) \, \mathrm{d}x$ les notations suivantes : 

$$
\int_ {\mathrm{P}} f \qquad \text {ou} \qquad \int_ {\mathrm{P}} f (x _ {1},..., x _ {n}) \mathrm{d} x _ {1}... \mathrm{d} x _ {n}.
$$

Dans le cas où n = 2, on parle d'intégrale double et on note le plus souvent l'intégrale avec deux symboles de sommation : $\iint_{P} f(x_{1}, x_{2}) \, dx_{1} dx_{2}$ ; dans le cas n = 3, on parle d'intégrale triple et on note souvent l'intégrale avec trois symboles de sommation : $\iiint_{P} f(x_{1}, x_{2}, x_{3}) \, dx_{1} dx_{2} dx_{3}$ . 

Example Considérons l'application $f:(x_{1},x_{2})\in[0,1]^{2}\mapsto x_{1}x_{2}\in\mathbb{R}$ et les deux suites fonctions en escalier $(\phi_{k\in\mathbb{N}})_{k\in\mathbb{N}}$ et $(\psi_{k\in\mathbb{N}})_{k\in\mathbb{N}}$ définies sur le pavé $^{(10)}$ P=[0,1] $^{2}$ par : $\forall(i,j)\in\{1,\ldots,k\}^{2}\quad\forall(x_{1},x_{2})\in]\frac{i-1}{k},\frac{i}{k}\left[\times\right]\frac{j-1}{k},\frac{j}{k}\left[\right.$ 

$$
\psi_ {k} (x _ {1}, x _ {2}) = \frac {(i - 1) (j - 1)}{k ^ {2}} \quad \text { et } \quad \phi_ {k} (x _ {1}, x _ {2}) = \frac {i j}{k ^ {2}}.
$$

Remarquons que pour tout $(x_{1},x_{2})\in \left]\frac{i - 1}{k},\frac{i}{k}\right[\times ]\frac{j - 1}{k},\frac{j}{k} [$ on a 

$$
\frac {(i - 1) (j - 1)}{k ^ {2}} \leqslant x _ {1} x _ {2} \leqslant \frac {i j}{k ^ {2}}
$$

ce qui implique, voir la figure 5, que $^{(10)}$ 

$$
\forall (x _ {1}, x _ {2}) \in [ 0, 1 ] ^ {2} \quad \psi_ {k} (x _ {1}, x _ {2}) \leqslant f (x _ {1}, x _ {2}) \leqslant \phi_ {k} (x _ {1}, x _ {2}).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/1064043c1bf0c6049a226cdc4c12d40a2ada446fc2c315e79ef10abf6045533b.jpg)



Fig. 5 Représentation graphique des fonctions $f$ , $\phi_{k}$ et $\psi_{k}$ sur la cellule $C_{ij} = \left[\frac{i-1}{k}, \frac{i}{k}\right] \times \left[\frac{j-1}{k}, \frac{j}{k}\right]$ .


Pour tout $k \in \mathbb{N}^*$ , on a $^{(11)} \int_{[0,1]^2} \psi_k = \frac{(k-1)^2}{4k^2}$ et $\int_{[0,1]^2} \phi_k = \frac{(k+1)^2}{4k^2}$ ; on en déduit que $^{(12)}$ : 

$$
\int_ {[ 0, 1 ] ^ {2}} (\phi_ {k} - \psi_ {k}) = \frac {(k + 1) ^ {2}}{4 k ^ {2}} - \frac {(k - 1) ^ {2}}{4 k ^ {2}} = \frac {1}{k}
$$

et par conséquent que $\lim_{k\to \infty}\int_{\mathbb{P}}(\phi_k - \psi_k) = 0$ . On en conclut que l'application $f$ est Riemann-intégrable sur le pavé $[0,1]^2$ et que l'on a 

$$
\int_ {[ 0, 1 ] ^ {2}} f (x) \mathrm{d} x = \lim _ {k \rightarrow + \infty} \int_ {[ 0, 1 ] ^ {2}} \psi_ {k} = \lim _ {k \rightarrow + \infty} \int_ {[ 0, 1 ] ^ {2}} \phi_ {k} = \frac {1}{4}.
$$

Nous verrons ultérieurement $^{(13)}$ qu'il est possible de déterminer la valeur de l'intégrale $\int_{[0,1]^{2}} x_{1}x_{2} dx_{1}dx_{2}$ de façon plus directe, sans avoir recours à la définition 12.6. 

Comme pour l'intégrale des fonctions d'une variable réelle, un point important dans l'étude de l'intégrale des fonctions de plusieurs variables consiste à déterminer des critères, simples à vérifier, permettant d'établir qu'une fonction est Riemann-intégrable. Le plus utilisé d'entre eux est donné dans la proposition suivante. 

PROPOSITION 12.1 Toute application continue sur un pavé est intégrable au sens de Riemann sur ce pavé. 

Ce résultat est admis. Sa démonstration reprend l'approche utilisée pour démontrer qu'une fonction continue sur un intervalle $[a, b]$ de R est Riemann-intégrable sur cet intervalle, voir la proposition 18.2 p. 842 du Cours de première année. 

## Remarques

1. La condition d'intégrabilité donnée à la proposition 12.1 est une condition suffisante mais non nécessaire. Il existe des fonctions non continues qui sont Riemann-intégrables, comme par exemple les fonctions en escalier. 

2. Si $f$ est une fonction continue sur un pavé $P = [a_{1}, b_{1}] \times [a_{2}, b_{2}]$ de $\mathbb{R}^{2}$ et positive, l'intégrale double $\int_{P} f(x_{1}, x_{2}) \, \mathrm{d}x_{1} \, \mathrm{d}x_{2}$ s'interprète comme le volume du domaine $\Omega$ limité par la surface d'équation $x_{3} = f(x_{1}, x_{2})$ , le pavé P et les plans d'équation $x_{1} = a_{1}$ , $x_{1} = b_{1}$ , $x_{2} = a_{2}$ et $x_{2} = b_{2}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/e21e13646fef75d231a4ae1c47edeb251e2d94a3aa701d7867d2380e0a75e9b3.jpg)



Fig. 6 Interprétation de l'intégrale double $\int_{P} f(x_{1}, x_{2}) \, \mathrm{d}x_{1} \, \mathrm{d}x_{2}$ .


Dans le cas où $f$ n'est pas positive, l'intégrale double $\int_{P} f(x_1, x_2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'interprète comme le volume « algébrique » du domaine $\Omega$ , ce qui signifie que la partie du volume appartenant au demi-espace d'équation $x_3 \leqslant 0$ est comptabilisée comme étant négative. 

## 12.1.4 Fonctions Riemann-intégrables sur un ensemble borné

Nous nous sommes intéressé jusqu'à présent à définir l'intégrale d'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$ sur un pavé de $\mathbb{R}^{n}$ . Dans la pratique du calcul intégral, on est souvent amené à devoir intégrer sur des ensembles de $\mathbb{R}^{n}$ plus généraux et il est indispensable de compléter la construction de l'intégrale multiple pour envisager cette situation. Nous allons décrire une manière de définir une notion d'intégrale sur un ensemble borné $^{(14)}$ quelconque. Une construction détaillée est donnée dans J. LELONG-FERRAND et J.M. ARNAUDIÈS, Cours de mathématiques, tome 4. 

Considérons une application $f$ définie sur un ensemble borné $X$ de $\mathbb{R}^{n}$ et prolongeons l'application $f$ à tout pavé $^{(15)}$ P de $\mathbb{R}^{n}$ contenant $X$ de la manière suivante 

$$
\forall x \in \mathrm{P} \qquad f _ {\mathrm{P}} (x) = \left\{ \begin{array}{l l} f (x) & \text {si} x \in X \\ 0 & \text {si} x \in \mathrm{P} \setminus X \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/eeae378d2884fa7034336dbec44ee74ae567d1322012d501fbed49076461b859.jpg)



Fig. 7 Prolongement au pavé P de l'application f définie sur X.


On montre que si pour un choix du pavé P contenant l'ensemble X la fonction $f_{P}$ est Riemann-intégrable sur P alors il en est de même pour tout autre choix de pavé contenant X ; de plus l'intégrale de $f_{P}$ sur P ne dépend pas du choix du pavé. On pose par conséquent la définition suivante. 

DÉFINITION 12.7 (Riemann-intégrabilité sur un ensemble borné)
Une application f définie sur un ensemble borné X de $\mathbb{R}^{n}$ est dite intégrable au sens de Riemann (ou encore Riemann-intégrable ou plus simplement intégrable) sur X s'il existe un pavé P contenant X tel que l'application $f_{\mathrm{P}}$ qui est le prolongement par 0 de f sur ce pavé, soit intégrable au sens de Riemann sur P. On appelle alors intégrale de f sur X, et on note $\int_{X} f(x)\,dx$ ou encore $\int_{X} f$ , l'intégrale de $f_{\mathrm{P}}$ sur P. 

Remarque Une application intégrable au sens de Riemann sur un pavé P étant bornée sur P, il en résulte qu'une application intégrable sur un ensemble borné X de $R^{n}$ est nécessairement bornée. 

Exemple Notons $T$ le sous-ensemble de $\mathbb{R}^2$ défini par $^{(16)}$ 

$$
T = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; 0 \leqslant x _ {1} \leqslant 1, \quad 0 \leqslant x _ {2} \leqslant 1, \quad x _ {1} + x _ {2} \leqslant 1 \right\}
$$

et considérons l'application $f:(x_{1},x_{2})\in T\mapsto x_{1}x_{2}\in\mathbb{R}$ . 

Notons $f_{\mathbb{P}}$ l'application qui prolonge $f$ par 0 sur le pavé $\mathrm{P} = [0,1] \times [0,1]$ et montrons que $f_{\mathbb{P}}$ est Riemann-intégrable sur $\mathbb{P}$ . 

```txt
> f:=proc(x,y)
    if (x>=0 and x<=1 and y>=0 and y<=1 and x+y<=1) then x*y;
    else 0; end if;
end proc:
> plot3d(f,0..1,0..1,axes=boxed,orientation=[130,70],color=grey); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/da9998dd86b9aa749516be9148cfa06d29670dfc16248ae4e2e64d9a0bf24d78.jpg)


Considérons l'application en escalier $\phi_n$ ( $n \in \mathbb{N}^*$ ) définie $^{(17)}$ sur les cellules $C_{ij} = \left[\frac{i-1}{n}, \frac{i}{n}\right] \times \left[\frac{j-1}{n}, \frac{j}{n}\right]$ par 

$$
\forall (x _ {1}, x _ {2}) \in \operatorname{Int} \left(C _ {i j}\right) \quad \phi_ {n} (x _ {1}, x _ {2}) = \left\{ \begin{array}{c c} \frac {i}{n} \times \frac {j}{n} & \text { si } \frac {i}{n} + \frac {j}{n} \leqslant 1 \\ 0 & \text { sinon } \end{array} \right.
$$

et l'application en escalier $\psi_{n}$ définie sur les cellules $C_{ij}$ par 

$$
\forall (x _ {1}, x _ {2}) \in \operatorname{Int} \left(C _ {i j}\right) \quad \psi_ {n} (x _ {1}, x _ {2}) = \left\{ \begin{array}{c c} \frac {i - 1}{n} \times \frac {j - 1}{n} & \text { si } \frac {i}{n} + \frac {j}{n} \leqslant 1 \\ 0 & \text { sinon } \end{array} \right..
$$

Les valeurs prises par l'application $\phi_{n}$ sont indiquées sur la figure 8. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/4d1902e7da4e5dc97809c008ef10e84a12fd0bbf05913ea8650ab4fea3b213fe.jpg)



Fig. 8 Représentation de la fonction en escalier $\phi_n$ sur le pavé $[0,1]^2$ .


Calculons l'intégrale de la fonction en escalier $\phi_{n}$ sur le pavé P. On a 

$$
\begin{array}{r l} \int_ {\mathrm{P}} \phi_ {n} & = \frac {1}{n ^ {4}} \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n - i} i j = \frac {1}{n ^ {4}} \sum_ {i = 1} ^ {n} i \frac {(n - i) (n - i + 1)}{2} \\ & = \frac {1}{2 n ^ {4}} \sum_ {i = 1} ^ {n} \left(i ^ {3} - (2 n + 1) i ^ {2} + n (n + 1) i\right) \\ & = \frac {1}{2 n ^ {4}} \left(\frac {n ^ {2} (n + 1) ^ {2}}{4} - \frac {n (n + 1) (2 n + 1) ^ {2}}{6} + \frac {n ^ {2} (n + 1) ^ {2}}{2}\right) \end{array}
$$

$$
\begin{array}{l} \text { car } ^ {(1 8)} \sum_ {i = 1} ^ {n} i ^ {3} = \frac {1}{4} n ^ {2} (n + 1) ^ {2}, \quad \sum_ {i = 1} ^ {n} i ^ {2} = \frac {1}{6} n (n + 1) (2 n + 1) \\ \sum_ {i = 1} ^ {n} i = \frac {1}{2} n (n + 1). \text { On   en   déduit   que: } \end{array}
$$

$$
\lim _ {n \rightarrow + \infty} \int_ {\mathrm{P}} \phi_ {n} = \frac {1}{2} \left(\frac {1}{4} - \frac {4}{6} + \frac {1}{2}\right) = \frac {1}{2 4}.
$$

Par un calcul analogue, on évalue $\int_{\mathbb{P}} \psi_n$ pour chaque $n \in \mathbb{N}^*$ et on montre que sa limite lorsque $n$ tend vers $+\infty$ vaut aussi 1/24. On a donc $\lim_{n \to +\infty} \int_{\mathbb{P}} (\phi_n - \psi_n) = 0$ . 

On vérifie par ailleurs que pour tout $n \in \mathbb{N}^*$ et pour tout $(x_1, x_2) \in \mathrm{P}$ , on a $^{(18)}$ 

$$
\psi_ {n} (x _ {1}, x _ {2}) \leqslant f _ {\mathrm{P}} (x _ {1}, x _ {2}) \leqslant \phi_ {n} (x _ {1}, x _ {2}).
$$

On déduit des définitions 12.5 et 12.6 que l'application $f_{\mathrm{P}}$ est Riemann-intégrable sur le pavé P et que $\int_{\mathrm{P}} f_{\mathrm{P}} = 1/24$ . Cela implique d'après la définition 12.7 que l'application $f$ est Riemann-intégrable sur le triangle $T$ et que $\int_{T} f = 1/24$ . 

Nous verrons ultérieurement dans ce chapitre des méthodes de calcul d'une intégrale multiple beaucoup plus rapides que celle présentée dans l'exemple précédent qui utilise explicitement la définition de l'intégrale multiple. Parallèlement, nous devons disposer de critères simples à utiliser permettant d'établir, sans avoir recours à la définition, qu'une fonction définie sur un ensemble borné est Riemann-intégrable. Nous avons indiqué à la proposition 12.1 que toute application continue sur un pavé est intégrable au sens de Riemann sur ce pavé. Un tel critère ne permet pas en pratique d'établir la Riemann-intégrabilité d'une fonction sur un ensemble borné X. En effet, en prolongeant une application f continue sur un ensemble borné X par la valeur 0 à un pavé P qui contient X, on dispose d'une application $f_{P}$ qui possède des discontinuités en chaque point de la frontière de X où f n'a pas une limite nulle. 

Nous allons dans ce qui suit expliciter des conditions d'intégrabilité sur un ensemble borné, pour des fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}$ . 

## 12.1.5 Conditions d'intégrabilité

DÉFINITION 12.8 (Ensemble négligeable au sens de Riemann)
Un ensemble E de $\mathbb{R}^{n}$ est dit négligeable au sens de Riemann si pour tout réel $\varepsilon$ strictement positif, il existe une famille finie de pavés $(\mathrm{P}_{k})_{k\in\{1,\ldots,N\}}$ tel que : 

1. la famille $(\mathrm{P}_k)_{k\in \{1,\dots ,N\}}$ recouvre $E$ , i.e. $E\subset \bigcup_{k = 1}^{N}\mathrm{P}_{k}$ ; 

2. la somme des mesures $^{(19)}$ est inférieure à $\varepsilon$ , i.e. $\sum_{k=1}^{N} m(P_k) \leqslant \varepsilon$ . 

## Exemples

1. La frontière du pavé $P = [0, 1] \times [0, 1]$ dans $R^{2}$ est négligeable. Pour l'établir, considérons les quatre pavés représentés à la figure 9 et définis par $P_{1} = [-1/n, 1 + 1/n] \times [-1/n, 1/n]$ , $P_{2} = [1 - 1/n, 1 + 1/n] \times [-1/n, 1 + 1/n]$ , $P_{3} = [-1/n, 1 + 1/n] \times [1 - 1/n, 1 + 1/n]$ et $P_{4} = [-1/n, 1/n] \times [-1/n, 1 + 1/n]$ . Ils constituent un recouvrement de la frontière du pavé $[0, 1]^{2}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/2ea52a01403bbe78ae8af54d24138fc7b72dcb71f93722a79bcdf66a6aeb544a.jpg)



Fig. 9 Recouvrement de la frontière du pavé $[0,1]^2$ à l'aide de quatre pavés.


On établit facilement que la somme des mesures de ces 4 pavés vaut $s_n = \frac{8}{n}(1 + \frac{2}{n})$ . Comme $\lim_{n \to +\infty} s_n = 0$ , pour tout réel $\varepsilon$ strictement positif, il existe un entier $N$ tel que ${}^{(20)} s_N \leqslant \varepsilon$ . On en conclut que la frontière du pavé $\mathrm{P} = [0,1]^2$ dans $\mathbb{R}^2$ est négligeable. 

On montrerait sur le même principe que le bord de tout polygone du plan $\mathbb{R}^2$ est négligeable. 

2. Montrons que dans $\mathbb{R}^2$ , le quart de cercle de centre $(0,0)$ , de rayon 1 et d'extrémités $(0,1)$ et $(1,0)$ est négligeable. Pour $n \in \mathbb{N}^*$ fixé, considérons les pavés représentés à la figure 10 et définis pour $k \in \{1, \ldots, n\}$ par 

$$
P _ {k} = \left[ \cos (\frac {k \pi}{2 n}), \cos (\frac {(k - 1) \pi}{2 n}) \right] \times \left[ \sin (\frac {(k - 1) \pi}{2 n}), \sin (\frac {k \pi}{2 n}) \right].
$$

Ils constituent un recouvrement du quart de cercle d'extrémités (0,1) et (1,0). La mesure du pave $P_k$ vaut $^{(21)}$ 

$$
\begin{array}{r c l} {m (P _ {k})} & = & {\left(\cos \left(\frac {(k - 1) \pi}{2 n}\right) - \cos \left(\frac {k \pi}{2 n}\right)\right) \times \left(\sin \left(\frac {k \pi}{2 n}\right) - \sin \left(\frac {(k - 1) \pi}{2 n}\right)\right)} \\ & = & {4 \sin \left(\frac {(2 k - 1) \pi}{2 n}\right) \sin^ {2} \left(\frac {\pi}{2 n}\right) \cos \left(\frac {(2 k - 1) \pi}{2 n}\right)} \\ & = & {2 \sin \left(\frac {(2 k - 1) \pi}{n}\right) \sin^ {2} \left(\frac {\pi}{2 n}\right).} \end{array}
$$

On en déduit que la somme $s_{n}$ des mesures de ces n pavés vérifie $^{(22)}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/9c13dcb87f9c6fb9dcadbb0774010f135e061578af1ef1813f1a76d74bbcd114.jpg)



Fig. 10 Recouvrement du quart de cercle unité à l'aide de pavés.


$$
0 \leqslant s _ {n} = \sum_ {k = 1} ^ {n} m (P _ {k}) = 2 \sin^ {2} \left(\frac {\pi}{2 n}\right) \sum_ {k = 1} ^ {n} \underbrace {\sin ((2 k - 1) \pi / n)} _ {\leqslant 1} \leqslant 2 n \sin^ {2} \left(\frac {\pi}{2 n}\right).
$$

Comme $2n \sin^{2} \left( \frac{\pi}{2n} \right)_{n \to +\infty} \sim 2n \left( \frac{\pi}{2n} \right)^{2} = \frac{\pi^{2}}{2n}$ , on a $\lim_{n \to +\infty} s_n = 0$ . Cela implique que pour tout réel $\varepsilon$ strictement positif, il existe un entier $N$ tel que $s_N \leqslant \varepsilon$ , ce qui permet de conclure que le quart de cercle d'extrémités (0,1) et (1,0) est négligeable. 

On peut également montrer en utilisant un raisonnement similaire que tout cercle du plan $R^{2}$ est négligeable. 

Remarque On montre qu'une réunion finie d'ensembles négligeables est un ensemble négligeable. 

Nous avons mentionné le fait qu'en prolongeant une application $f$ continue sur un ensemble borné $X$ par la valeur 0 à un pavé P qui contient $X$ (comme spécifié par la définition 12.7), on dispose d'une application $f_{\mathrm{P}}$ qui possède des discontinuités en chaque point de la frontière de $X$ où $f$ n'a pas une limite nulle et par conséquent que la proposition 12.1 ne permet pas d'établir l'intégrabilité de $f_{\mathrm{P}}$ sur P donc de $f$ sur $X$ . On démontre que si l'ensemble des points de discontinuité de $f$ est un ensemble négligeable alors $f_{\mathrm{P}}$ est Riemann-intégrable sur P et par conséquent $f$ est Riemann-intégrable sur $X$ . De façon pratique, on utilise le résultat suivant que nous admettrons. 

## PROPOSITION 12.2 (Condition suffisante d'intégrabilité)

Soient $X$ un sous-ensemble borné de $\mathbb{R}^n$ et $f$ une application continue et bornée de $X$ dans $\mathbb{R}$ . Une condition suffisante pour que $f$ soit Riemann-intégrable sur $X$ est que la frontière de $X$ soit négligeable. 

La proposition 12.2 indique que si l'ensemble des points de discontinuité de la fonction intégrée $f$ est négligeable alors il « n'intervient pas » au niveau de l'intégrabilité de $f$ . La proposition suivante indique que par ailleurs les ensembles négligeables « n'interviennent pas » dans la valeur de l'intégrale. 

PROPOSITION 12.3 Soient X un sous-ensemble négligeable de $\mathbb{R}^n$ et $f$ une application bornée sur $X$ . L'application $f$ est Riemann-intégrable sur $X$ et son intégrale sur $X$ est nulle. 

Démonstration Comme $X$ est négligeable, pour tout $\varepsilon' \in \mathbb{R}_+^*$ , il existe une famille finie de pavés $(\mathrm{P}_k)_{k \in \{1, \ldots, N\}}$ telle que 

$$
X \subset \bigcup_ {k = 1} ^ {N} \mathrm{P} _ {k} \quad \text { et } \quad \sum_ {k = 1} ^ {N} m (\mathrm{P} _ {k}) \leqslant \varepsilon^ {\prime}.
$$

Notons $Q = \bigcup_{k=1}^{N} P_k$ et considérons un pavé $P$ tel que $Q \subset P$ sur lequel on définit le prolongement $f_P$ de $f$ en posant $f_P(x) = f(x)$ si $x \in X$ et $f_P(x) = 0$ sinon. Pour montrer que $f$ est Riemann-intégrable sur $X$ , il faut montrer que $f_P$ est Riemann-intégrable sur $P$ . En d'autres termes, d'après la définition 12.5 il faut montrer que pour tout $\varepsilon \in \mathbb{R}_+^*$ , il existe deux applications $\psi$ et $\phi$ de $P$ dans $\mathbb{R}$ en escalier sur $P$ telles que 

$$
\forall x \in \mathrm{P} \quad \psi (x) \leqslant f (x) \leqslant \phi (x) \quad \text { et } \quad \int_ {\mathrm{P}} (\phi - \psi) \leqslant \varepsilon .
$$

L'application $f$ étant bornée sur $X$ , le réel $M = \sup_{x \in X} |f(x)|$ existe. Les fonctions $\phi$ et $\psi$ définies sur $P$ par 

$$
\psi (x) = \left\{ \begin{array}{c c} - M & \text {si} x \in \mathrm{Q} \\ 0 & \text {sinon} \end{array} \right. \quad \text {et} \quad \phi (x) = \left\{ \begin{array}{c c} M & \text {si} x \in \mathrm{Q} \\ 0 & \text {sinon} \end{array} \right.
$$

sont des fonctions en escalier sur P qui vérifient $\psi(x) \leqslant f(x) \leqslant \phi(x)$ pour tout $x \in \mathrm{P}$ . De plus, 

$$
\int_ {\mathrm{P}} (\phi - \psi) = \int_ {\mathrm{Q}} (\phi - \psi) = \sum_ {k = 1} ^ {N} \int_ {\mathrm{P} _ {\mathrm{k}}} 2 M = 2 M \sum_ {k = 1} ^ {N} m (\mathrm{P} _ {\mathrm{k}}) = 2 M \varepsilon^ {\prime}.
$$

En reconsidérant le raisonnement pour la valeur $\varepsilon' = \frac{\varepsilon}{2M}$ , on établit que $\int_{\mathbb{P}} (\phi - \psi) \leqslant \varepsilon$ . On en conclut que $f_{\mathbb{P}}$ est Riemann-intégrable sur $\mathbb{P}$ et par conséquent que $f$ est Riemann-intégrable sur $X$ . Comme par ailleurs, 

$$
0 \leqslant \int_ {\mathrm{P}} \phi = \int_ {\mathrm{Q}} M = \sum_ {k = 1} ^ {N} \int_ {\mathrm{P} _ {\mathrm{k}}} M = M \sum_ {k = 1} ^ {N} m (\mathrm{P} _ {\mathrm{k}}) = M \varepsilon^ {\prime} = \frac {\varepsilon}{2},
$$

on en déduit que $\lim_{\epsilon \to 0} \int_{\mathbb{P}} \phi = 0$ ce qui implique que $\int_{\mathbb{P}} f_P = 0$ . On a donc également $\int_X f = 0$ . 

La proposition 12.2 indique que les ensembles négligeables peuvent être « négligés » dans le calcul d'intégrales multiples. Si $X$ est un ensemble borné tel que $X = X_1 \cup X_2$ avec $X_1 \cap X_2 = \varnothing$ et que $X_2$ est un ensemble négligeable, alors 

$$
\int_ {X} f (x) \mathrm{d} x = \int_ {X _ {1}} f (x) \mathrm{d} x.
$$

D'un point de vue pratique, on a fréquemment recours au résultat suivant. 

PROPOSITION 12.4 Soit $X$ un sous-ensemble borné de $\mathbb{R}^n$ de frontière négligeable. Toute fonction $f$ de $\mathbb{R}^n$ dans $\mathbb{R}$ qui est Riemann-intégrable sur $X$ est aussi Riemann-intégrable sur son intérieur $\operatorname{Int}(X)$ et sur son adhérence $\overline{X}$ et on a 

$$
\int_ {X} f (x) \mathrm{d} x = \int_ {\operatorname{Int} (X)} f (x) \mathrm{d} x = \int_ {\overline {{{X}}}} f (x) \mathrm{d} x.
$$

Exemple Comme l'ensemble $X = [0,1]^2$ est de frontière négligeable, pour toute fonction $f$ continue sur $X$ et à valeurs réelles on a : 

$$
\int_ {[ 0, 1 ] ^ {2}} f (x) \mathrm{d} x = \int_ {] 0, 1 [ ^ {2}} f (x) \mathrm{d} x.
$$

De même, si $f$ est une fonction continue sur le disque ouvert $D(0,1)$ dans $\mathbb{R}^2$ alors $f$ est Riemann-intégrable sur le disque ouvert $D(0,1)$ ainsi que sur le disque fermé $\overline{D}(0,1)$ et on a 

$$
\int_ {D (0, 1)} f (x) \mathrm{d} x = \int_ {\overline {{{D}}} (0, 1)} f (x) \mathrm{d} x.
$$

## 12.1.6 Propriétés des fonctions Riemann-intégrables

Les propriétés suivantes de l'intégrale de Riemann s'obtiennent, comme dans le cas des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ , à partir des propriétés analogues que l'on peut prouver dans un premier temps pour l'intégrale des fonctions en escalier. Elles sont admises. La première de ces propriétés est une propriété de linéarité. 

PROPOSITION 12.5 Soient X un ensemble borné de $\mathbb{R}^n$ , $f$ et $g$ deux applications de $X$ dans $\mathbb{R}$ , Riemann-intégrables sur $X$ . Pour tous réels $\lambda$ et $\mu$ l'application $\lambda f + \mu g$ est Riemann-intégrable sur $X$ et on a 

$$
\int_ {X} (\lambda f (x) + \mu g (x)) \mathrm{d} x = \lambda \int_ {X} f (x) \mathrm{d} x + \mu \int_ {X} g (x) \mathrm{d} x.
$$

La seconde propriété est une propriété dite de positivité. 

PROPOSITION 12.6 Soient $X$ un ensemble borné de $\mathbb{R}^n$ et $f$ une application de $X$ dans $\mathbb{R}$ , Riemann-intégrable sur $X$ . Si l'application $f$ est positive alors $\int_X f(x) \, \mathrm{d}x \geqslant 0$ . 

Ces deux premières propriétés permettent de montrer que si $f$ et $g$ sont deux applications d'un ensemble borné $X$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ , Riemann-intégrables sur $X$ qui satisfont $f(x) \leqslant g(x)$ pour tout $x \in X$ alors $\int_{X} f(x) \, \mathrm{d}x \leqslant \int_{X} g(x) \, \mathrm{d}x$ . On montre aussi que si $f$ est une application d'un ensemble borné $X$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ , Riemann-intégrable sur $X$ , alors l'application $|f[$ est Riemann-intégrable sur $X$ et 

$$
\left| \int_ {X} f (x) \mathrm{d} x \right| \leqslant \int_ {X} | f (x) | \mathrm{d} x.
$$

La propriété suivante, connue sous le nom de relation de Chasles, nécessite l'introduction de la notion de partition d'un ensemble. Étant donné un sous-ensemble $X$ de $\mathbb{R}^{n}$ , on appelle partition de $X$ toute famille $\{X_{1},\ldots,X_{N}\}$ de sous-ensemble de $X$ vérifiant les deux conditions suivantes : 

1. $X = \bigcup_{k=1}^{N} X_k$ , 

$$
2. \forall (i, j) \in \{1,..., N \} ^ {2} \quad \left(  i \neq j   \Longrightarrow   \mathrm{Int} \left(X _ {i} \cap X _ {j}\right) = \varnothing  \right).
$$

## PROPOSITION 12.7 (Relation de Chasles $^{(23)}$ )

Soient $X$ un ensemble borné de $\mathbb{R}^n$ , $\{X_1, \ldots, X_N\}$ une partition de $X$ et $f$ une application de $X$ dans $\mathbb{R}$ , Riemann-intégrable sur $X$ . On a : 

$$
\int_ {X} f (x) \mathrm{d} x = \int_ {X _ {1}} f (x) \mathrm{d} x + \dots + \int_ {X _ {N}} f (x) \mathrm{d} x.
$$

On sera attentif au fait que la propriété suivante n'est vraie que pour des applications continues et positives. 

PROPOSITION 12.8 Soient $X$ un ensemble borné de $\mathbb{R}^n$ et $f$ une application de $X$ dans $\mathbb{R}$ , positive et continue sur $X$ . On a 

$$
\int_ {X} f (x) \mathrm{d} x = 0 \quad \Longleftrightarrow \quad f = 0.
$$

L'hypothèse de continuité dans la proposition 12.8 est essentielle. Par exemple la fonction en escalier 

$$
f: (x _ {1}, x _ {2}) \in [ 0, 1 ] \times [ 0, 1 ] \longmapsto \left\{ \begin{array}{l l} 1 & \text { si } x _ {1} = \frac {1}{2} \text { ou } x _ {2} = \frac {1}{2} \\ 0 & \text { sinon. } \end{array} \right.
$$

est non nulle mais son intégrale sur $[0,1]\times[0,1]$ est nulle. 

La proposition 12.9 concernant l'intégrabilité du produit de deux fonctions Riemann-intégrables est une extension à l'intégrale multiple d'un résultat établi dans le Cours de première année pour l'intégrale simple $^{(24)}$ . Elle se démontre exactement de la même manière. 

PROPOSITION 12.9 (Inégalité de Cauchy-Schwarz)  
Soient $X$ un ensemble borné de $\mathbb{R}^n$ , $f$ et $g$ deux applications de $X$ dans $\mathbb{R}$ Riemann-intégrables sur $X$ . L'application $f \times g$ est Riemann-intégrable sur $X$ et 

$$
\left(\int_ {X} f (x) g (x) \mathrm{d} x\right) ^ {2} \leqslant \left(\int_ {X} f (x) ^ {2} \mathrm{d} x\right) \times \left(\int_ {X} g (x) ^ {2} \mathrm{d} x\right).
$$

## Exemples d'intégrales multiples dans les sciences de l'ingénieur

Terminons cette partie consacrée à la présentation de l'intégrale multiple en donnant quelques situations où intervient la notion d'intégrale multiple. 

Le volume d'un solide $\Omega$ dans l'espace (de même que l'aire d'un solide dans le plan) est obtenu en intégrant la fonction constante égale à 1 sur $\Omega$ ; en d'autres termes 

$$
V = \int_ {\Omega} 1 \mathrm{d} x.
$$

La masse M d'un solide Ω de densité volumique de masse ρ est donnée par 

$$
M = \int_ {\Omega} \rho (x) \mathrm{d} x.
$$

Dans un repère orthonormé direct $(O; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ les coordonnées $(x_{1}^{G}, x_{2}^{G}, x_{3}^{G})$ du centre d'inertie (ou centre de masse) G d'un solide $\Omega$ de densité volumique de masse $\rho$ sont données pour $i \in \{1, 2, 3\}$ par 

$$
x _ {i} ^ {G} = \frac {1}{M} \int_ {\Omega} f _ {i} (x) \mathrm{d} x \quad \text {   où   } \quad f _ {i}: x = (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto x _ {i} \rho (x _ {1}, x _ {2}, x _ {3}).
$$

Dans le cas d'un solide de densité volumique de masse constante (« la matière est uniformément répartie ») on a plus simplement $x_i^G = \int_\Omega p_i(x) \, \mathrm{d}x$ où $p_i: x = (x_1, x_2, x_3) \in \mathbb{R}^3 \longmapsto x_i$ désigne la $i$ -ième projection canonique. 

Le moment d'inertie d'un solide par rapport à un axe quantifie la résistance de ce solide lorsqu'il est soumis à une mise en rotation par rapport à cet axe : plus le moment d'inertie est grand, plus il sera difficile de mettre en rotation l'objet. Le moment d'inertie d'un solide Ω de masse volumique ρ par rapport à un axe Δ est donné par l'intégrale 

$$
J _ {\Delta} = \int_ {\Omega} \rho (x) d (x, \Delta) ^ {2} \mathrm{d} x
$$

où $d(x,\Delta)$ désigne la distance du point de coordonnées $x=(x_{1},x_{2},x_{3})$ de $\Omega$ à l'axe $\Delta$ . 

Il est courant lorsque le solide est de faible épaisseur de faire abstraction de la troisième dimension d'espace et de considérer que l'objet est situé dans un plan; on est alors amené à calculer des intégrales doubles pour déterminer le centre de gravité de l'objet ou un de ses moments d'inertie. 

## 12.2 Calcul des intégrales multiples

## 12.2.1 Le théorème de Fubini

Le calcul d'intégrales multiples en utilisant la définition 12.6 est souvent long et fastidieux. Nous allons présenter dans cette partie un certain nombre de méthodes permettant de calculer la valeur de l'intégrale d'une fonction Riemann-intégrable sans avoir à utiliser la définition 12.6. Le principe dans ces différentes méthodes est d'exprimer l'intégrale multiple à l'aide d'intégrales simples (à comprendre au sens d'intégrales de fonctions d'une variable réelle) afin d'utiliser les différentes techniques de calcul de l'intégrale d'une fonction d'une variable réelle présentées dans le chap. 18 du Cours de première année. 

Les méthodes de calcul d'intégrales multiples que nous allons présenter ici sont toutes basées sur le théorème suivant que nous admettrons. 

FUBINI, Guido (1879, Venise - 1943, New York). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/b0defff4bcdd0b96ad4fad5233aec98b69c8d4bd7a979408c7c3ceb8ab8fe3d0.jpg)


Fubini entra à l'école Normale Supérieure de Pise en 1896 où il soutint en 1900 une thèse sur le parallélisme de Clifford dans les espaces elliptiques. À partir de 1908, il enseigna à l'Université de Turin où ses travaux de recherche concernèrent l'analyse complexe et l'analyse fonctionnelle. Lors de la Première Guerre mondiale, il s'intéressa à des sujets plus militaires notamment à la précision des tirs d'artillerie. En 1939, l'Italie de Mussolini adopta des lois anti-juives et Fubini craignit pour sa famille. Il accepta alors un poste d'enseignant à l'Université de Princeton où il mourut quatre ans plus tard. 

THÉORÈME 12.1 (Théorème de Fubini)
Soit P = $\prod_{i=1}^{n}[a_i, b_i]$ un pavé de $\mathbb{R}^n$ et $i_0 \in \{1, \ldots, n\}$ un entier. Pour toute application f de P dans $\mathbb{R}$ , continue sur P on a $\int_{\mathrm{P}} f = \int_{a_{i_0}}^{b_{i_0}} \left( \int_{\mathrm{Q}} f \right) = \int_{\mathrm{Q}} \left( \int_{a_{i_0}}^{b_{i_0}} f \right)$ où Q désigne le pavé de $\mathbb{R}^{n-1}$ défini par Q = $\prod_{i=1,i \neq i_0}^{n}[a_i, b_i]$ . 

Considérons une application $f$ de $\mathbf{P}=\prod_{i=1}^{n}[a_{i},b_{i}]$ dans $\mathbb{R}$ , continue sur $\mathbf{P}$ . En utilisant le théorème de Fubini successivement avec l'indice $i_{0}=1$ , puis $i_{0}=2$ , en poursuivant jusqu'à l'indice $i_{0}=n$ , on obtient : 

$$
\int_ {\mathrm{P}} f = \int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {a _ {2}} ^ {b _ {2}} \left(\dots \left(\int_ {a _ {n}} ^ {b _ {n}} f\right) \dots\right)\right);
$$

de plus, l'ordre dans lequel sont retenus les indices peut être choisi arbitrairement. Ainsi, le calcul d'une intégrale multiple sur un pavé de $\mathbb{R}^n$ se ramène au calcul de $n$ intégrales simples. 

Dans le cas où $n = 2$ , l'intégrale sur un pavé $\mathbf{P} = [a_{1}, b_{1}] \times [a_{2}, b_{2}]$ d'une application continue sur $\mathbf{P}$ vérifie d'après le théorème de Fubini les relations : 

$$
\int_ {\mathrm{P}} f = \int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {a _ {2}} ^ {b _ {2}} f\right) = \int_ {a _ {2}} ^ {b _ {2}} \left(\int_ {a _ {1}} ^ {b _ {1}} f\right).
$$

D'un point de vue pratique, afin de mieux préciser les variables successives par rapport auxquelles on intègre, on a coutume d'écrire ces relations de la manière suivante : 

$$
\begin{array}{r c l} \int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} & = & \int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {a _ {2}} ^ {b _ {2}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} \\ & = & \int_ {a _ {2}} ^ {b _ {2}} \left(\int_ {a _ {1}} ^ {b _ {1}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2}. \end{array}
$$

La condition de continuité de $f$ sur le pavé $\mathbf{P}=[a_{1},b_{1}]\times[a_{2},b_{2}]$ est une condition suffisante pour que l'égalité 

$$
\int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {a _ {2}} ^ {b _ {2}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {a _ {2}} ^ {b _ {2}} \left(\int_ {a _ {1}} ^ {b _ {1}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2}
$$

ait lieu. Bien que cette condition ne soit pas nécessaire, il serait faux de penser que l'on a toujours égalité. 

Par exemple, pour l'application $f$ définie sur $[0,1]^2$ par $f(x_1,x_2) = \frac{x_1 - x_2}{(x_1 + x_2)^3}$ si $(x_{1},x_{2})\neq 0$ et $f(0,0) = 0$ , on a 

$$
\int_ {0} ^ {1} \left(\int_ {0} ^ {1} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {0} ^ {1} \left(\int_ {0} ^ {1} \frac {2 x _ {1}}{(x _ {1} + x _ {2}) ^ {3}} - \frac {1}{(x _ {1} + x _ {2}) ^ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1}
$$

Or 

$$
\int_ {0} ^ {1} \frac {2 x _ {1}}{(x _ {1} + x _ {2}) ^ {3}} - \frac {1}{(x _ {1} + x _ {2}) ^ {2}} \mathrm{d} x _ {2} = \left[ \frac {- x _ {1}}{(x _ {1} + x _ {2}) ^ {2}} + \frac {1}{x _ {1} + x _ {2}} \right] _ {0} ^ {1} = \frac {1}{(x _ {1} + 1) ^ {2}}
$$

d'où 

$$
\int_ {0} ^ {1} \left(\int_ {0} ^ {1} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {0} ^ {1} \frac {1}{(x _ {1} + 1) ^ {2}} \mathrm{d} x _ {1} = \frac {1}{2}
$$

mais $^{(25)}$ 

$$
\int_ {0} ^ {1} \left(\int_ {0} ^ {1} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} = - \frac {1}{2}.
$$

On vérifiera que l'application f n'est pas continue en 0. 

## Exemples

1. Considérons l'application $f: (x_1, x_2) \in [0, 1]^2 \mapsto x_1 x_2$ . Cette application étant continue sur le pavé $[0, 1]^2$ , d'après le théorème de Fubini on a 

$$
\int_ {[ 0, 1 ] ^ {2}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left(\int_ {0} ^ {1} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1}.
$$

Pour tout $x_{1} \in [0, 1]$ , on a 

$$
\int_ {0} ^ {1} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2} = \int_ {0} ^ {1} x _ {1} x _ {2} \mathrm{d} x _ {2} = x _ {1} \int_ {0} ^ {1} x _ {2} \mathrm{d} x _ {2} = \frac {x _ {1}}{2},
$$

de sorte que 

$$
\int_ {[ 0, 1 ] ^ {2}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \frac {1}{2} x _ {1} \mathrm{d} x _ {1} = \frac {1}{4}.
$$

On retrouve le résultat obtenu à la p. 863 où le calcul avait été effectué en ayant recours à la définition 12.6 ; on pourra comparer les deux méthodes de calcul. 

2. Calculons l'intégrale sur le pavé P = [1,2] × [0,1] de l'application $f: (x_{1}, x_{2}) \in \mathrm{P} \mapsto (x_{1}^{2} + x_{2})^{-\frac{1}{2}}$ . Comme pour tout $(x_{1}, x_{2}) \in \mathrm{P}$ on a $x_{1}^{2} + x_{2} > 0$ et que la fonction puissance $-\frac{1}{2}$ est continue sur $R_{+}^{*}$ , l'application f est une application continue sur P. On en déduit, d'une part que f est bien Riemann-intégrable $^{(26)}$ sur P, et d'autre part que, d'après le théorème de Fubini, 

$$
\int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {1} ^ {2} \left(\int_ {0} ^ {1} \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2}}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1}.
$$

Pour tout $x_{1} \in [1, 2]$ fixé, on a 

$$
\int_ {0} ^ {1} \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2}}} \mathrm{d} x _ {2} = \left[ 2 \sqrt {x _ {1} ^ {2} + x _ {2}} \right] _ {x _ {2} = 0} ^ {x _ {2} = 1} = 2 \left(\sqrt {x _ {1} ^ {2} + 1} - x _ {1}\right).
$$

On en déduit que 

$$
\begin{array}{c} \int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = 2 \int_ {1} ^ {2} (\sqrt {x _ {1} ^ {2} + 1} - x _ {1}) \mathrm{d} x _ {1} = 2 \int_ {1} ^ {2} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1} - [ x _ {1} ^ {2} ] _ {1} ^ {2} \\ = - 3 + 2 \int_ {1} ^ {2} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1}. \end{array}
$$

Calculons $\int_{1}^{2}\sqrt{x_{1}^{2}+1}\mathrm{d}x_{1}$ en effectuant le changement de variables $^{(27)}$ $x_{1}=\mathrm{sh}(t)$ . L'application $\phi:t\in[\mathrm{argsh}(1),\mathrm{argsh}(2)]\mapsto\mathrm{sh}(t)\in[1,2]$ étant une application de classe $\mathcal{C}^{1}$ sur $[\mathrm{argsh}(1),\mathrm{argsh}(2)]$ , la formule de changement de variables $^{(28)}$ pour une intégrale simple permet d'écrire 

$$
\begin{array}{r l} \int_ {1} ^ {2} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1} & = \int_ {\phi (\operatorname{argsh} (1))} ^ {\phi (\operatorname{argsh} (2))} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1} = \int_ {\operatorname{argsh} (1)} ^ {\operatorname{argsh} (2)} \sqrt {\phi^ {2} (t) + 1} \phi^ {\prime} (t) \mathrm{d} t \\ & = \int_ {\operatorname{argsh} (1)} ^ {\operatorname{argsh} (2)} \sqrt {\operatorname{sh} ^ {2} (t) + 1} \operatorname{ch} (t) \mathrm{d} t. \end{array}
$$

Pour tout $t \in \mathbb{R}$ , on a $\sqrt{\operatorname{sh}^2(t) + 1} = \sqrt{\operatorname{ch}^2(t)} = |\operatorname{ch}(t)| = \operatorname{ch}(t)$ , donc $^{(29)}$ 

$$
\begin{array}{r l} & {\int_ {1} ^ {2} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1} = \int_ {\operatorname{argsh} (1)} ^ {\operatorname{argsh} (2)} \mathrm{ch} ^ {2} (t) \mathrm{d} t = \frac {1}{2} \int_ {\operatorname{argsh} (1)} ^ {\operatorname{argsh} (2)} (\mathrm{ch} (2 t) + 1) \mathrm{d} t} \\ & {\qquad = \frac {1}{2} \Big [ \frac {1}{2} \mathrm{sh} (2 t) + t \Big ] _ {\operatorname{argsh} (1)} ^ {\operatorname{argsh} (2)}} \\ & {\qquad = \frac {1}{2} \operatorname{argsh} (2) - \frac {1}{2} \operatorname{argsh} (1) + \frac {1}{4} \mathrm{sh} (2 \operatorname{argsh} (2)) - \frac {1}{2} \mathrm{sh} (2 \operatorname{argsh} (1)).} \end{array}
$$

Puisque $\operatorname{sh}(2t) = 2\operatorname{sh}(t)\operatorname{ch}(t) = 2\operatorname{sh}(t)\sqrt{1 + \operatorname{sh}^2(t)}$ , on en déduit que 

$$
\int_ {1} ^ {2} \sqrt {x _ {1} ^ {2} + 1} \mathrm{d} x _ {1} = \frac {1}{2} \operatorname{argsh} (2) - \frac {1}{2} \operatorname{argsh} (1) + \sqrt {5} - \frac {1}{2} \sqrt {2}
$$

puis que $\int_{\mathbb{P}}f(x_1,x_2)\mathrm{d}x_1\mathrm{d}x_2 = \operatorname {argsh}(2) - \operatorname {argsh}(1) + 2\sqrt{5} -\sqrt{2} -3.$ 

Nous avions mentionné que le principe du calcul d'une intégrale double sur un pavé en ayant recours au théorème de Fubini consiste à écrire l'intégrale de telle sorte que l'on soit amené à calculer deux intégrales simples. La maîtrise des techniques de calcul de l'intégrale simple, qui font l'objet d'un chapitre du Cours de première année, est donc indispensable pour mener à bien le calcul d'intégrales multiples comme l'illustre cet exemple. 

Pour une application $f$ continue sur un pavé P de $\mathbb{R}^{2}$ et à valeurs réelles on a, d'après le théorème de Fubini, 

$$
\begin{array}{r l} \int_ {P} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} & = \int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {a _ {2}} ^ {b _ {2}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} \\ & = \int_ {a _ {2}} ^ {b _ {2}} \left(\int_ {a _ {1}} ^ {b _ {1}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} \end{array}
$$

et le calcul de l'intégrale de $f$ sur P peut être mené : 

- soit en intégrant d'abord $f$ sur $[a_{2}, b_{2}]$ relativement à $x_{2}$ puis en intégrant l'expression obtenue (qui dépend de $x_{1}$ ) relativement à $x_{1}$ sur $[a_{1}, b_{1}]$ ; 

- soit en intégrant d'abord $f$ sur $[a_1, b_1]$ relativement à $x_1$ puis en intégrant l'expression obtenue (qui dépend de $x_2$ ) relativement à $x_2$ sur $[a_2, b_2]$ . 

On sera attentif au fait que si les deux approches doivent fournir le même résultat, elles ne sont pas toujours comparables en terme de calculs : l'une peut nécessiter beaucoup plus de calculs que l'autre, voire peut ne pas aboutir du point de vue calculatoire. 

Reprenons pour illustrer cette remarque l'exemple précédent et calculons l'intégrale sur le pavé $P = [1, 2] \times [0, 1]$ de l'application $f : (x_{1}, x_{2}) \in P \mapsto (x_{1}^{2} + x_{2})^{-\frac{1}{2}}$ en procédant de la manière suivante : 

$$
\int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left(\int_ {1} ^ {2} \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2}}} \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} = \int_ {0} ^ {1} I _ {x _ {2}} \mathrm{d} x _ {2}
$$

où pour $x_{2}\in]0,1]$ fixé, on a 

$$
I _ {x _ {2}} = \int_ {1} ^ {2} \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2}}} \mathrm{d} x _ {1} = \int_ {1} ^ {2} \frac {1}{\sqrt {\left(x _ {1} / \sqrt {x _ {2}}\right) ^ {2} + 1}} \frac {1}{\sqrt {x _ {2}}} \mathrm{d} x _ {1}.
$$

En effectuant le changement de variables $t = x_{1} / \sqrt{x_{2}}$ , on obtient 

$$
I _ {x _ {2}} = \int_ {\frac {1}{\sqrt {x _ {2}}}} ^ {\frac {1}{\sqrt {x _ {2}}}} \frac {1}{\sqrt {t ^ {2} + 1}} \mathrm{d} t = \operatorname{argsh} \left(\frac {2}{\sqrt {x _ {2}}}\right) - \operatorname{argsh} \left(\frac {1}{\sqrt {x _ {2}}}\right),
$$

mais la poursuite du calcul de $\int_{\mathbb{P}} f(x_1, x_2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ nécessite de déterminer une primitive de la fonction $x_2 \mapsto \argsh \left(1/\sqrt{x_2}\right)$ ce qui est loin d'être aisé $^{(30)}$ . 

Exercice 12.2 Calculer l'intégrale sur le pavé P = [0, 1] × [0, 1] de l'application $f: (x_{1}, x_{2}) \in \mathrm{P} \mapsto \sqrt{x_{1}^{2} + x_{2}}$ . 

Remarque Lorsqu'une application continue $f$ définie sur un pavé $\prod_{i=1}^{n}[a_i, b_i]$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}$ est « à variables séparées », c'est-à-dire lorsqu'elle peut s'exprimer sous la forme $f(x_1, ..., x_n) = g_1(x_1) \times \cdots \times g_n(x_n)$ , le théorème de Fubini permet d'écrire : 

$$
\int_ {\mathrm{P}} f (x _ {1}, \dots , x _ {n}) \mathrm{d} x _ {1} \dots \mathrm{d} x _ {n} = \left(\int_ {a _ {1}} ^ {b _ {1}} g _ {1} (x _ {1}) \mathrm{d} x _ {1}\right) \times \dots \times \left(\int_ {a _ {n}} ^ {b _ {n}} g _ {n} (x _ {n}) \mathrm{d} x _ {n}\right).
$$

On se ramène donc au calcul de n intégrales simples indépendantes les unes des autres. 

## 12.2.2 Intégration par pile et par tranche

Le théorème de Fubini admet une généralisation au cas où l'on intègre une application continue $f$ sur un ensemble $X$ qui, pour un entier $k$ tel que $1 \leqslant k \leqslant n$ , s'exprime sous la forme 

$$
\begin{array}{c} X = \left\{x = (x _ {1},..., x _ {n}) \in \mathbb {R} ^ {n}; \widetilde {x} = (x _ {1}, \dots , x _ {k - 1}, x _ {k + 1}, \dots , x _ {n}) \in \widetilde {X} \right. \\ \text { et } \quad g (\widetilde {x}) \leqslant x _ {k} \leqslant h (\widetilde {x}) \Big \} \end{array}
$$

où $\widetilde{X}$ désigne un sous-ensemble de $\mathbb{R}^{n-1}$ et où $g$ et $h$ sont deux applications continues de $\widetilde{X}$ dans $\mathbb{R}$ . On a alors l'intégrale de $f$ sur $X$ qui s'exprime comme 

$$
\int_ {X} f (x) \mathrm{d} x = \int_ {\tilde {X}} \left(\int_ {g (\tilde {x})} ^ {h (\tilde {x})} f (x _ {1},..., x _ {n}) \mathrm{d} x _ {k}\right) \mathrm{d} x _ {1} \dots \mathrm{d} x _ {k - 1} \mathrm{d} x _ {k + 1} \dots \mathrm{d} x _ {n - 1}.
$$

## Cas des intégrales doubles

Dans le cas $n=2$ , le résultat précédent est fréquemment utilisé pour calculer des intégrales doubles sur des sous-ensembles de $\mathbb{R}^{2}$ de la forme $^{(31)}$ 

$$
X = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; a _ {1} \leqslant x _ {1} \leqslant b _ {1} \quad \text { et } \quad g _ {2} (x _ {1}) \leqslant x _ {2} \leqslant h _ {2} (x _ {1}) \right\},
$$

ou de la forme $^{(32)}$ 

$$
X = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; a _ {2} \leqslant x _ {2} \leqslant b _ {2} \quad \text { et } \quad g _ {1} (x _ {2}) \leqslant x _ {1} \leqslant h _ {1} (x _ {2}) \right\},
$$

où $a_{1}, a_{2}, b_{1}$ et $b_{2}$ sont des réels et où $g_{1}, g_{2}, h_{1}$ et $h_{2}$ sont des fonctions continues de $\mathbb{R}$ dans $\mathbb{R}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/a90e260a262ca03d237805d06c3dc35cca60cf0585b53894a280e011b67bd369.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/617c67b84943ecdcde818ff57409955198b1e57a6f1db428592611abc629d336.jpg)



Fig. 11 Sous-ensembles de $\mathbb{R}^2$ décrits par pile (à gauche) et par tranche (à droite).


Dans le premier cas (correspondant à la figure 11 à gauche), on dit que l'on intègre par pile et on écrit : 

$$
\int_ {X} f = \int_ {a _ {1}} ^ {b _ {1}} \left(\int_ {g _ {2} (x _ {1})} ^ {h _ {2} (x _ {1})} f (x _ {1}, x _ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1},
$$

et dans le second (correspondant à la figure 11 à droite) on dit que l'on intègre par tranche et on écrit : 

$$
\int_ {X} f = \int_ {a _ {2}} ^ {b _ {2}} \left(\int_ {g _ {1} (x _ {2})} ^ {h _ {1} (x _ {2})} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2}.
$$

## Exemples

1. Le triangle $T = \left\{(x_1, x_2) \in \mathbb{R}^2; 0 \leqslant x_1 \leqslant 1, 0 \leqslant x_2 \leqslant 1, x_1 + x_2 \leqslant 1\right\}$ est décrit par pile en prenant $a_1 = 0, b_1 = 1, g_2 : x_1 \mapsto 0$ et $h_2 : x_1 \mapsto 1 - x_1$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/1858579c8667dce5e86b1e783fe7456c92a3937650e1ef0b7e5740fb4dd6fa58.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/51c31b58d55b8167f08659d03cfc2567ded3442425136042f6270dcf2e4b38bd.jpg)



Fig. 12 Découpage du triangle $T$ par pile (à gauche) et par tranche (à droite).


On intègre par pile l'application $f:(x_{1},x_{2})\in T\mapsto x_{1}x_{2}\in\mathbb{R}$ sur $T$ de la façon suivante $^{(33)}$ , voir la figure 12: 

$$
\begin{array}{r l} \int_ {T} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} & = \int_ {0} ^ {1} \left(\int_ {0} ^ {1 - x _ {1}} x _ {1} x _ {2} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {0} ^ {1} x _ {1} \left[ \frac {1}{2} x _ {2} ^ {2} \right] _ {0} ^ {1 - x _ {1}} \mathrm{d} x _ {1} \\ & = \frac {1}{2} \int_ {0} ^ {1} x _ {1} (1 - x _ {1}) ^ {2} \mathrm{d} x _ {1} = \frac {1}{2} \int_ {0} ^ {1} \left(x _ {1} ^ {3} - 2 x _ {1} ^ {2} + x _ {1}\right) \mathrm{d} x _ {1} \\ & = \frac {1}{2} \left[ \frac {1}{4} x _ {1} ^ {4} - \frac {2}{3} x _ {1} ^ {3} + \frac {1}{2} x _ {1} ^ {2} \right] _ {0} ^ {1} = \frac {1}{2 4}. \end{array}
$$

L'ensemble $T$ peut également être décrit par tranche en prenant $a_{2}=0$ , $b_{2}=1$ , $g_{1}:x_{2}\mapsto0$ et $h_{1}:x_{2}\mapsto1-x_{2}$ . On obtient dans ce cas, 

$$
\int_ {T} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left(\int_ {0} ^ {1 - x _ {2}} x _ {1} x _ {2} \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} = \frac {1}{2} \int_ {0} ^ {1} x _ {2} (1 - x _ {2}) ^ {2} \mathrm{d} x _ {2} = \frac {1}{2 4}.
$$

2. Calculons l'intégrale double $I = \int_{D} (x_1^2 + x_2^2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ où $D$ est le disque de $\mathbb{R}^2$ de centre l'origine et de rayon 1 en utilisant une intégration par pile. Le disque $D$ peut être décrit par pile de la façon suivante, voir la figure 13 : 

$$
D = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; - 1 \leqslant x _ {1} \leqslant 1 \quad \text { et } \quad - \sqrt {1 - x _ {1} ^ {2}} \leqslant x _ {2} \leqslant \sqrt {1 - x _ {1} ^ {2}} \right\}
$$

de sorte que l'on a $I = \int_{-1}^{1}\left(\int_{-\sqrt{1 - x_1^2}}^{\sqrt{1 - x_1^2}}(x_1^2 + x_2^2) \, \mathrm{d}x_2\right) \, \mathrm{d}x_1$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/3564730d8d3540cd362ea27f8136d596a9940320153b69daa798c7eb57eba7ce.jpg)



Fig. 13 Découpage du disque D par pile.


Pour tout $x_{1} \in [-1, 1]$ , on a 

$$
\int_ {0} ^ {\sqrt {1 - x _ {1} ^ {2}}} \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) \mathrm{d} x _ {2} = \left[ x _ {1} ^ {2} x _ {2} + \frac {1}{3} x _ {2} ^ {3} \right] _ {x _ {2} = 0} ^ {x _ {2} = \sqrt {1 - x _ {1} ^ {2}}} = x _ {1} ^ {2} \sqrt {1 - x _ {1} ^ {2}} + \frac {1}{3} (1 - x _ {1} ^ {2}) ^ {3 / 2}.
$$

Compte tenu du fait que la fonction $x_{2} \mapsto x_{1}^{2} + x_{2}^{2}$ est paire, on obtient 

$$
I = \int_ {- 1} ^ {1} \left(2 x _ {1} ^ {2} \sqrt {1 - x _ {1} ^ {2}} + \frac {2}{3} (1 - x _ {1} ^ {2}) ^ {3 / 2}\right) \mathrm{d} x _ {1}.
$$

Pour calculer cette intégrale d'une variable réelle, on utilise le changement de variables $x_1 = \cos(\theta)$ . L'application $\phi : \theta \in [0, \pi] \mapsto \cos(\theta) \in [-1, 1]$ est de classe $C^1$ sur $]0, \pi[$ et la formule de changement de variables $^{(34)}$ indique que 

$$
\begin{array}{r c l} I & = & \int_ {\phi (\pi)} ^ {\phi (0)} \left(2 x _ {1} ^ {2} \sqrt {1 - x _ {1} ^ {2}} + \frac {2}{3} (1 - x _ {1} ^ {2}) ^ {3 / 2}\right) \mathrm{d} x _ {1} \\ & = & \int_ {\pi} ^ {0} \left(2 \phi (\theta) ^ {2} \sqrt {1 - \phi (\theta) ^ {2}} + \frac {2}{3} (1 - \phi (\theta) ^ {2}) ^ {3 / 2}\right) \phi^ {\prime} (\theta) \mathrm{d} \theta . \end{array}
$$

On a $1 - \phi (\theta)^2 = 1 - \cos^2 (\theta) = \sin^2 (\theta)$ et pour $\theta \in [0,\pi ]$ , puisque $\sin (\theta)\geqslant 0$ , on a $\sqrt{1 - \phi(\theta)^2} = \sin (\theta)$ . Ainsi, 

$$
\begin{array}{r c l} {I} & {=} & {- \int_ {\pi} ^ {0} \left(2 \cos^ {2} (\theta) \sin (\theta) + \frac {2}{3} \sin^ {3} (\theta)\right) \sin (\theta) \mathrm{d} \theta} \\ & {=} & {\int_ {0} ^ {\pi} \left(2 \cos^ {2} (\theta) \sin^ {2} (\theta) + \frac {2}{3} \sin^ {4} (\theta)\right) \mathrm{d} \theta .} \end{array}
$$

En « linéarisant » les applications $\theta \mapsto \cos^{2}(\theta) \sin^{2}(\theta)$ et $\sin^{4}(\theta)$ , on obtient $^{(35)}$ : 

$$
I = \int_ {0} ^ {\pi} \left(\frac {1}{2} - \frac {1}{6} \cos (4 \theta) - \frac {1}{3} \cos (2 \theta)\right) \mathrm{d} \theta = \left[ \frac {1}{2} \theta - \frac {1}{2 4} \sin (4 \theta) - \frac {1}{6} \sin (2 \theta) \right] _ {0} ^ {\pi} = \frac {\pi}{2}.
$$

Nous verrons ultérieurement $^{(36)}$ qu'un changement de variables effectué sur l'intégrale double $\int_{D}(x_{1}^{2}+x_{2}^{2})\,\mathrm{d}x_{1}\mathrm{d}x_{2}$ permet d'obtenir ce résultat beaucoup plus simplement. 

3. Calculons l'intégrale double sur le rectangle $D$ de $\mathbb{R}^{2}$ de sommets $(-1,0)$ , $(0,1)$ , $(1,-2)$ et $(2,-1)$ de l'application $f:(x_{1},x_{2})\in D\mapsto\mathrm{e}^{x_{1}+x_{2}}$ . Pour cela « découpons » $D$ en trois morceaux $D_{1}$ , $D_{2}$ et $D_{3}$ où $D_{1}$ est le triangle de sommets $(-1,0)$ , $(0,-1)$ et $(0,1)$ , $D_{2}$ est le losange de sommets $(0,-1)$ , $(1,-2)$ $(1,0)$ et $(0,1)$ et $D_{3}$ est le triangle de sommets $(1,0)$ , $(2,-1)$ et $(1,-2)$ , voir la figure 14. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/3c7718740a4f56484a944c07d313bf0a8831ade6f73210efee8483f1c49ab2b4.jpg)



Fig. 14 Découpage du rectangle $D$ pour une intégration par pile.


La relation de Chasles $^{(37)}$ permet d'écrire $\int_{D} f = \int_{D_1} f + \int_{D_2} f + \int_{D_3} f.$ 

On évalue chacune des trois intégrales séparément en intégrant par pile; on obtient successivement 

$$
\begin{array}{r l} \int_ {D _ {1}} f & = \int_ {- 1} ^ {0} \left(\int_ {- 1 - x _ {1}} ^ {1 + x _ {1}} \mathrm{e} ^ {x _ {1} + x _ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {- 1} ^ {0} \left[ \mathrm{e} ^ {x _ {1} + x _ {2}} \right] _ {x _ {2} = - 1 - x _ {1}} ^ {x _ {2} = 1 + x _ {1}} \mathrm{d} x _ {1} \\ & = \int_ {- 1} ^ {0} (\mathrm{e} ^ {1 + 2 x _ {1}} - \mathrm{e} ^ {- 1}) \mathrm{d} x _ {1} = \left[ \frac {1}{2} \mathrm{e} ^ {1 + 2 x _ {1}} - \mathrm{e} ^ {- 1} x _ {1} \right] _ {- 1} ^ {0} \\ & = \frac {1}{2} (\mathrm{e} + \mathrm{e} ^ {- 1}) = \operatorname{ch} (1) \end{array}
$$

$$
\begin{array}{r l} \int_ {D _ {2}} f & = \int_ {0} ^ {1} \left(\int_ {- 1 - x _ {1}} ^ {1 - x _ {1}} \mathrm{e} ^ {x _ {1} + x _ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {0} ^ {1} \left[ \mathrm{e} ^ {x _ {1} + x _ {2}} \right] _ {x _ {2} = - 1 - x _ {1}} ^ {x _ {2} = 1 - x _ {1}} \mathrm{d} x _ {1} \\ & = \int_ {0} ^ {1} (\mathrm{e} - \mathrm{e} ^ {- 1}) \mathrm{d} x _ {1} = \mathrm{e} - \mathrm{e} ^ {- 1} = 2 \operatorname{sh} (1) \end{array}
$$

$$
\begin{array}{r l} & {\int_ {D _ {3}} f = \int_ {1} ^ {2} \left(\int_ {x _ {1} - 3} ^ {1 - x _ {1}} \mathrm{e} ^ {x _ {1} + x _ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {1} ^ {2} \left[ \mathrm{e} ^ {x _ {1} + x _ {2}} \right] _ {x _ {2} = x _ {1} - 3} ^ {x _ {2} = 1 - x _ {1}} \mathrm{d} x _ {1}} \\ & {\qquad = \int_ {1} ^ {2} (\mathrm{e} - \mathrm{e} ^ {- 3 + 2 x _ {1}}) \mathrm{d} x _ {1} = \left[ \mathrm{e} x _ {1} - \frac {1}{2} \mathrm{e} ^ {- 3 + 2 x _ {1}} \right] _ {1} ^ {2}} \\ & {\qquad = \frac {1}{2} (\mathrm{e} + \mathrm{e} ^ {- 1}) = \operatorname{ch} (1).} \end{array}
$$

On en conclut que $\int_{D}f = 2\mathrm{sh}(1) + 2\mathrm{ch}(1) = 2\mathrm{e}$ . 

Exercice 12.3 Calculer l'aire du disque de $\mathbb{R}^2$ de centre $(0,0)$ et de rayon $R\in \mathbb{R}_+^*$ , autrement dit, calculer l'intégrale double $I = \int_{X}1\mathrm{d}x_{1}\mathrm{d}x_{2}$ où $X = \{(x_{1},x_{2})\in \mathbb{R}^{2}; x_{1}^{2} + x_{2}^{2}\leqslant R^{2}\}$ , en utilisant une intégration par pile. 

Avant de se lancer dans un calcul d'intégrale double, il convient de prendre le temps de comparer les deux approches calculatoires que sont l'intégration par pile et l'intégration par tranche. Les calculs peuvent être plus ou moins rapides selon la méthode employée. 

Par exemple, pour calculer le moment d'inertie d'un solide homogène ayant la forme du triangle $T$ de sommets $(0,1)$ , $(2,1)$ et $(1,0)$ par rapport à un axe perpendiculaire au triangle passant par l'origine, il est préférable d'effectuer une intégration par tranche qu'une intégration par pile. Calculer le moment d'inertie de $T$ revient à calculer l'intégrale double $I = \int_{T}(x_{1}^{2} + x_{2}^{2}) \, \mathrm{d}x_{1} \, \mathrm{d}x_{2}$ . En intégrant par tranche, on obtient 

$$
\begin{array}{l} I = \int_ {0} ^ {1} \left(\int_ {1 - x _ {2}} ^ {1 + x _ {2}} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left[ \frac {1}{3} x _ {1} ^ {3} + x _ {2} ^ {2} x _ {1} \right] _ {1 - x _ {2}} ^ {1 + x _ {2}} \mathrm{d} x _ {2} \\ = \int_ {0} ^ {1} 2 x _ {2} + \frac {8}{3} x _ {2} ^ {3} \mathrm{d} x _ {2} = \left[ x _ {2} ^ {2} + \frac {2}{3} x _ {2} ^ {4} \right] _ {0} ^ {1} = \frac {5}{3}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/418319e0f2bf8e10a4cd8b5a094ae7cdfcc76f73c1209b5f5fe1108faebc7f45.jpg)



Fig. 15 Intégration par tranche (à gauche) et par pile (à droite).


Pour pouvoir intégrer par pile, il convient de découper le triangle T en deux triangles $T_{1}$ et $T_{2}$ et d'utiliser la relation de Chasles. On a $I = I_{1} + I_{2}$ où 

$$
\begin{array}{c} I _ {1} = \int_ {T _ {1}} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left(\int_ {1 - x _ {1}} ^ {1} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} \\ \text {et} I _ {2} = \int_ {T _ {2}} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {1} ^ {2} \left(\int_ {x _ {1} - 1} ^ {1} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1}. \end{array}
$$

On a donc deux fois plus de calculs que dans le cas où l'intégration est effectuée par tranche. 

## Cas des intégrales triples

$\times$ Dans le cas où n = 3, si X est un sous-ensemble de $R^{3}$ défini par 

$$
\begin{array}{c} X = \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}, (x _ {1}, x _ {2}) \in \widetilde {X} \right. \\ \text { et } g (x _ {1}, x _ {2}) \leqslant x _ {3} \leqslant h (x _ {1}, x _ {2}) \Bigg \} \end{array}
$$

où $\widetilde{X}$ est un sous-ensemble de $\mathbb{R}^2$ , $g$ et $h$ sont deux fonctions de $\widetilde{X}$ dans $\mathbb{R}$ , on a 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/c7bf655572fe5bfad59c4d2d2252c23eb9c827470c8e5aca1cffae93faec0c3a.jpg)


$$
\int_ {X} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {\widetilde {X}} \left(\int_ {g (x _ {1}, x _ {2})} ^ {h (x _ {1}, x _ {2})} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {3}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2}
$$

et on dit qu'on fait une intégration par pile dans la direction $\mathbf{e}_3$ (ou selon $x_3$ ). 

## Exemples

1. En utilisant une intégration par pile, déterminons le volume $V$ d'un cône $X$ de rayon $R$ et de hauteur $H$ . Considérons un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ où le vecteur $\mathbf{e}_3$ coïncide avec l'axe du cône et l'origine $O$ est le centre de la base du cône. Le volume $V$ du cône est obtenu en calculant l'intégrale triple $\int_X 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2 \, \mathrm{d}x_3$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/6efc1ed8137d45413c78ebb1e15356427c7b5ad31904f96986ed20e2213ad44d.jpg)



Fig. 16 Description par pile d'un cône.


Pour un point $(x_{1}, x_{2}, x_{3})$ appartenant à la surface latérale du cône, on a $(x_{1}, x_{2}) \in D(0, R)$ où $D(0, R) = \{(x_{1}, x_{2}) \in \mathbb{R}^{2} ; x_{1}^{2} + x_{2}^{2} \leqslant R^{2}\}$ et, voir la figure 16, 

$$
\tan (\theta) = \frac {R}{H} = \frac {\rho}{H - x _ {3}} \quad \text {   où   } \rho = \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}.
$$

On en déduit que $x_{3}$ est donné par $x_{3} = H - \frac{H}{R^{2}}\sqrt{x_{1}^{2} + x_{2}^{2}}$ . Ainsi, le cône est défini par 

$$
X = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; \left(x _ {1}, x _ {2}\right) \in D (0, R) \quad \text { et } \quad 0 \leqslant x _ {3} \leqslant h \left(x _ {1}, x _ {2}\right) \right\}
$$

avec $h:(x_1,x_2)\mapsto H - \frac{H}{R^2}\sqrt{x_1^2 + x_2^2}$ . On obtient en intégrant par pile : 

$$
\begin{array}{r c l} {V} & {=} & {\int_ {X} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {D (0, R)} \left(\int_ {0} ^ {h (x _ {1}, x _ {2})} 1 \mathrm{d} x _ {3}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2}} \\ & {=} & {\int_ {D (0, R)} h (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2}} \\ & {=} & {H \int_ {D (0, R)} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} - \frac {H}{R} \int_ {D (0, R)} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.} \end{array}
$$

La première intégrale s'interprète comme l'aire du disque centré à l'origine et de rayon R et vaut $\pi R^{2}$ . Nous verrons ultérieurement que la seconde intégrale se calcule facilement en ayant recours à la formule de changement de variables et qu'elle vaut $\frac{2}{3}\pi R^{3}$ (voir l'exercice 12.6). Le volume du cône vaut donc 

$$
V = H \pi R ^ {2} - \frac {H}{R} \frac {2}{3} \pi R ^ {3} = \frac {1}{3} \pi R ^ {2} H.
$$

2. Calculons, en utilisant une intégration par pile, le volume $^{(38)}$ d'une « canette » cylindrique de hauteur H et de rayon R dont la base bombée correspond à une calotte sphérique de hauteur $h \in]0, R[$ . Considérons un repère orthonormé direct $(O; e_{1}, e_{2}, e_{3})$ où le vecteur $e_{3}$ coïncide avec l'axe du cylindre et l'origine O est le centre de la base du cylindre, voir la figure 17. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/88c42ebf3e886f5294dee277263d13c3b402d76bc1c47cadd7f041960ad92f51.jpg)



Fig. 17 Canette cylindrique de hauteur H et de rayon R dont la base bombée correspond à une calotte sphérique de hauteur h.


La calotte sphérique formant la base de la canette est issue de la sphère de centre $(0,0,-a)$ et de rayon $\rho$ où les réels positifs a et $\rho$ vérifient : 

$$
a = \rho - h, \quad \rho^ {2} = a ^ {2} + R ^ {2}.
$$

En résolvant ces équations, on obtient $\rho = \frac{R^2 + h^2}{2h}$ et $a = \frac{R^2 - h^2}{2h}$ . L'équation de cette sphère de centre $(0,0,-a)$ et de rayon $\rho$ est 

$$
x _ {1} ^ {2} + x _ {2} ^ {2} + (x _ {3} + a) ^ {2} = \rho^ {2}.
$$

On a donc pour la demi-sphère supérieure $x_{3} = -a + \sqrt{\rho^{2} - (x_{1}^{2} + x_{2}^{2})}$ . 

On a donc pour la demi-spène supérieure $x_3 = -a + \sqrt{\rho^2 - (x_1^2 + x_2^2)}$ . Le volume $V$ de la canette $X$ est obtenu en calculant l'intégrale triple $V = \int_X 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2 \, \mathrm{d}x_3$ . Utilisons une intégration par pile : on décrit l'ensemble $X$ en faisant varier $(x_1, x_2)$ dans le disque 

$$
D (0, R) = \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \right\} = \widetilde {X}
$$

et pour $(x_{1}, x_{2})$ fixé dans $\widetilde{X}$ en faisant varier $x_{3}$ entre 

$$
g (x _ {1}, x _ {2}) = - a + \sqrt {\rho^ {2} - (x _ {1} ^ {2} + x _ {2} ^ {2})} \quad \mathrm{et} \quad h (x _ {1}, x _ {2}) = H.
$$

On a donc 

$$
\begin{array}{r c l} {V} & {=} & {\int_ {\tilde {X}} \left(\int_ {g (x _ {1}, x _ {2})} ^ {H} 1 \mathrm{d} x _ {3}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {D (0, R)} \left(H - g (x _ {1}, x _ {2})\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2}} \\ & {=} & {\int_ {D (0, R)} \left(H + a\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} - \int_ {D (0, R)} \sqrt {\rho^ {2} - \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right)} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.} \end{array}
$$

Les deux intégrales se calculent de façon distinctes. On a d'une part 

$$
\int_ {D (0, R)} (H + a) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = (H - a) \int_ {D (0, R)} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \pi R ^ {2} (H - a)
$$

car $\int_{D(0,R)} 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'interprète comme l'aire du disque $D(0,R)$ . Nous établirons en utilisant la formule de changement de variables (voir p. 902) que 

$$
\int_ {D (0, R)} \sqrt {\rho^ {2} - (x _ {1} ^ {2} + x _ {2} ^ {2})} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \frac {2}{3} \pi \left(\rho^ {3} - (\rho^ {2} - R ^ {2}) ^ {\frac {3}{2}}\right).
$$

On en conclut que la volume de la canette est 

$$
V = \pi R ^ {2} (H + a) - \frac {2}{3} \pi \left(\rho^ {3} - (\rho^ {2} - R ^ {2}) ^ {\frac {3}{2}}\right) = \pi R ^ {2} (H + a) - \frac {2}{3} \pi \left(\rho^ {3} - a ^ {3}\right)
$$

où $\rho = \frac{R^2 + h^2}{2h}$ et $a = \frac{R^2 - h^2}{2h}$ . On peut déterminer l'expression du volume en fonction des seuls données $H, h$ et $R$ ; on obtient $V = \frac{\pi}{6} (3R^2(2H - h) - h^3)$ . 

Remarque Sur le même principe que celui qui vient d'être présenté, si la géométrie du domaine $X$ s'y prête, on peut également avoir recours à une intégration par pile dans la direction $\mathbf{e}_2$ (ou selon $x_2$ ) ou encore dans la direction $\mathbf{e}_1$ (ou selon $x_1$ ). 

$\times$ Dans le cas où n = 3, si X est un sous-ensemble de $R^{3}$ défini par 

$$
\begin{array}{c} X = \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}, \quad a \leqslant x _ {3} \leqslant b \right. \\ \text {et} (x _ {1}, x _ {2}) \in \Delta_ {x _ {3}} \Bigg \} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/91d03d26ed074e21c78ffced8aebee9d2250d5c2c204158df0a50912659266f9.jpg)


où $\Delta_{x_3}$ désigne un sous-ensemble de $\mathbb{R}^2$ paramétré par $x_3$ , alors on a 

$$
\int_ {X} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {a} ^ {b} \left(\int_ {\Delta_ {x _ {3}}} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {1} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {3}
$$

et on dit qu'on fait une intégration par tranche dans la direction $\mathbf{e}_{3}$ (ou selon $x_{3}$ ). 

## Exemples

1. Calculons l'intégrale triple $\int_{X} x_{3} \, \mathrm{d}x_{1} \, \mathrm{d}x_{2} \, \mathrm{d}x_{3}$ lorsque $X$ désigne la demi-boule de $\mathbb{R} \times \mathbb{R} \times \mathbb{R}^{+}$ de rayon $R \in \mathbb{R}_{+}^{*}$ et de centre $(0, 0, 0)$ , voir la figure 18. On a 

$$
X = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; x _ {3} \geqslant 0 \text {et} x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} = R ^ {2} \right\}
$$

et on peut décrire $X$ par tranche de la manière suivante : 

$$
X = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; 0 \leqslant x _ {3} \leqslant R \text {et} \left(x _ {1}, x _ {2}\right) \in \Delta_ {x _ {3}} \right\},
$$

où pour $x_{3} \in [0, R]$ fixé l'ensemble $\Delta_{x_{3}}$ est défini par 

$$
\Delta_ {x _ {3}} = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} - x _ {3} ^ {2} \right\}.
$$

L'ensemble $\Delta_{x_3}$ est donc un disque de $\mathbb{R}^2$ de centre $(0,0)$ et de rayon $\sqrt{R^2 - x_3^2}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/48f15619c2f480d33ddaf1cfbeaf2383e7c5cdb9cd36aa8903c01d855cccbb21.jpg)



Fig. 18 Description d'une demi-boule par tranche.


En utilisant une intégration par tranche, on obtient 

$$
\begin{array}{l} I = \int_ {X} x _ {3} \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {0} ^ {R} \left(\int_ {\Delta_ {x _ {3}}} x _ {3} \mathrm{d} x _ {1} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {3} \\ = \int_ {0} ^ {R} x _ {3} \left(\int_ {\Delta_ {x _ {3}}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {3}. \end{array}
$$

L'intégrale $\int_{\Delta_{x_3}} 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'interprète comme l'aire du disque $\Delta_{x_3}$ de centre (0, 0) et de rayon $\sqrt{R^2 - x_3^2}$ ; elle vaut donc $\pi(R^2 - x_3^2)$ . On a donc 

$$
I = \int_ {0} ^ {R} \pi x _ {3} (R ^ {2} - x _ {3} ^ {2}) \mathrm{d} x _ {3} = \pi \Big [ \frac {1}{2} R ^ {2} x _ {3} ^ {2} - \frac {1}{4} x _ {3} ^ {4} \Big ] _ {0} ^ {R} = \frac {1}{4} R ^ {4}.
$$

Si la demi-boule représente un solide formé d'un matériau homogène, la valeur de cette intégrale divisée par le volume de la demi-boule $\left(\frac{2}{3}\pi R^{3}\right)$ fournit la troisième coordonnée $x_{3}^{G}$ de son centre d'inertie G, voir p. 875; on a donc $x_{3}^{G} = \frac{3}{8\pi} R$ . Pour des raisons de symétrie, le centre d'inertie de la demi-boule est situé sur l'axe $(O; \mathbf{e}_{3})$ . 

2. En utilisant une intégration par tranche, déterminons le volume $V$ d'un cône $X$ de rayon $R$ et de hauteur $H$ , voir la figure 19. Considérons un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ où le vecteur $\mathbf{e}_3$ coïncide avec l'axe du cône et l'origine 0 est le centre de la base du cône. La volume $V$ du cône est obtenu en calculant l'intégrale triple $\int_X 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2 \, \mathrm{d}x_3$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/27729c1b77d74ab72668c682e6a3d1f8a48f9f544b7506566e87d24a73c757d8.jpg)



Fig. 19 Description d'un cône par tranche.


On peut décrire le cône $X$ par tranche de la manière suivante : 

$$
X = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; 0 \leqslant x _ {3} \leqslant H \text {et} \left(x _ {1}, x _ {2}\right) \in \Delta_ {x _ {3}} \subset \mathbb {R} ^ {2} \right\},
$$

où pour $x_3 \in [0, R]$ fixé l'ensemble $\Delta_{x_3}$ un disque de $\mathbb{R}^2$ de centre $(0, 0)$ et de rayon $\rho$ . La valeur de $\rho$ qui dépend de $x_3$ peut être obtenue en remarquant que 

$$
\tan (\theta) = \frac {R}{H} = \frac {\rho}{H - x _ {3}}.
$$

On obtient $\rho = R(1 - x_3 / H)$ et par conséquent 

$$
\Delta_ {x _ {3}} = \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} (1 - x _ {3} / H) ^ {2} \right\}.
$$

On en déduit que $V = \int_{X} 1 \, \mathrm{d}x_{1} \, \mathrm{d}x_{2} \, \mathrm{d}x_{3} = \int_{0}^{H} \left( \int_{\Delta_{x_3}} 1 \, \mathrm{d}x_{1} \, \mathrm{d}x_{2} \right) \, \mathrm{d}x_{3}$ . 

L'intégrale $\int_{\Delta_{x_3}} 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'interprète comme l'aire du disque $\Delta_{x_3}$ de centre $(0,0)$ et de rayon $R(1 - x_3 / H)$ ; elle vaut donc $\pi R^2(1 - x_3 / H)^2$ . On a donc 

$$
V = \int_ {0} ^ {H} \pi R ^ {2} \left(1 - \frac {x _ {3}}{H}\right) ^ {2} \mathrm{d} x _ {3} = \left[ - \frac {\pi R ^ {2} H}{3} \left(1 - \frac {x _ {3}}{H}\right) ^ {2} \right] _ {0} ^ {H} = \frac {1}{3} \pi R ^ {2} H.
$$

## Exercice 12.4

1 - En utilisant une intégration par tranche, déterminer le volume d'une calotte sphérique obtenue dans un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ par l'intersection de la boule de centre l'origine et de rayon $R \in \mathbb{R}_+^*$ avec le demi-espace $\{(x_1, x_2, x_3) \in \mathbb{R}^3 ; x_3 \geqslant H\}$ où $H$ désigne un réel vérifiant $0 < H < R$ , voir la figure ci-contre. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/5601c6fb2151d7197eda070e8759f17b9a153f1ce9d5248e7beb3040d65575c9.jpg)


2 - En utilisant la relation de Chasles, retrouver en utilisant le résultat de la question précédente l'expression du volume de la canette obtenu p. 888. 

Remarque Sur le même principe que celui qui vient d'être présenté, si la géométrie du domaine X s'y prête, on peut également avoir recours à une intégration par tranche dans la direction $e_{2}$ (ou selon $x_{2}$ ) ou encore dans la direction $e_{1}$ (ou selon $x_{1}$ ). 

## Exercice 12.5

On considère une louche ayant la forme d'une demi-sphère de rayon R. À quelle hauteur faut-il remplir la louche pour que le volume de liquide soit égal à la moitié du volume total de la louche $^{(39)}$ (autrement dit, pour que la louche soit à moitié remplie)? 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/79b57c04691678852fb6c2de779283494ab4fb6058a906d9d547ef4cb9ab34d6.jpg)


Comme pour l'intégrale double, avant de se lancer dans un calcul d'intégrale triple, il convient de prendre le temps de comparer les deux approches calculatoires que sont l'intégration par pile et l'intégration par tranche. Les calculs peuvent être plus ou moins rapides selon la méthode employée. Ainsi, le volume d'un cône s'obtient relativement aisément en effectuant une intégration par tranche, mais plus difficilement en choisissant une intégration par tranche. Le choix est souvent dicté par la géométrie du domaine sur lequel on intègre. 

## 12.3 Changement de variables pour une intégrale multiple

## 12.3.1 Changement de variables dans $\mathbb{R}^n$

La formule du changement de variables pour l'intégrale d'une fonction de $\mathbb{R}$ dans $\mathbb{R}$ s'énonce de la façon suivante $^{(40)}$ : 

Soient $\varphi$ une application de classe $\mathcal{C}^1$ sur l'intervalle $[a,b]$ et $f$ une application continue sur l'intervalle fermé borné $\varphi([a,b])$ . On a 

$$
\int_ {\varphi (a)} ^ {\varphi (b)} f (y) \mathrm{d} y = \int_ {a} ^ {b} f (\varphi (x)) \varphi^ {\prime} (x) \mathrm{d} x.\tag{1}
$$

On dit que l'on effectue le changement de variables $y = \varphi(x)$ et « formellement » on remplace dy par $\varphi'(x)$ dx. Dans le cas des fonctions de plusieurs variables, un tel changement « intuitif » conduit à des résultats erronés. Considérons par exemple l'intégrale double 

$$
I = \int_ {X} \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2},
$$

où X est le disque de $R^{2}$ de centre $(0,0)$ et de rayon 1. Si on effectue le changement de variables $y_{1} = -x_{1}$ et $y_{2} = x_{2}$ en remplaçant « intuitivement » $dx_{1}$ par $-dy_{1}$ et $dx_{2}$ par $dy_{2}$ alors on obtient $^{(41)}$ 

$$
I = \int_ {X} \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = - \int_ {X} \left(y _ {1} ^ {2} + y _ {2} ^ {2}\right) \mathrm{d} y _ {1} \mathrm{d} y _ {2} = - I
$$

ce qui conduit à conclure que $I = 0$ . Or, à la p. 883, on a établi en ayant recours à une intégration par pile que $I = \pi / 2$ . 

La formulation correcte de la formule de changement de variables pour l'intégrale multiple est donnée par le théorème 12.2. Rappelons $^{(42)}$ qu'une application $\varphi$ de U dans V où U et V désignent deux ouverts de $R^{n}$ est qualifiée de $C^{1}$ -difféomorphisme si : 

1. $\varphi$ est de classe $\mathcal{C}^1$ sur $U$ ; 

2. $\varphi$ est une bijection de $U$ sur $V$ ; 

3. la bijection réciproque $\varphi^{-1}$ de $\varphi$ est de classe $C^{1}$ sur V. 

Rappelons également qu'en vertu du théorème d'inversion globale $^{(43)}$ une application $\varphi$ de U dans V réalise un $C^{1}$ -difféomorphisme si et seulement elle satisfait aux conditions suivantes : 

1. l'application $\varphi$ est de classe $\mathcal{C}^1$ sur $U$ , 

2. l'application $\varphi$ . est bijective de $U$ sur $V$ , 

3. le jacobien de $\varphi$ ne s'annule pas sur $U$ . 

L'intérêt du théorème d'inversion globale est qu'il dispense de déterminer la bijection réciproque $\varphi^{-1}$ de $\varphi$ et d'établir qu'elle est de classe $C^1$ sur $V$ . Rappelons enfin que l'application $\varphi$ est surjective de $U$ sur $V$ si et seulement si $V = \varphi(U)$ . Dans la pratique, on détermine donc l'image $V$ de $U$ par $\varphi$ et on montre que $\varphi$ est injective sur $U$ pour établir que $\varphi$ est bijective sur $U$ sur $V$ (condition 2 ci-dessus). 

THÉORÈME 12.2 (Formule de changement de variables)
Soient U et V deux ouverts de $\mathbb{R}^{n}$ et $\varphi$ un $C^{1}$ -difféomorphisme de U sur V de jacobien noté $\mathcal{J}_{\varphi}$ . Si $f: x \in V \mapsto f(x) \in \mathbb{R}^{n}$ est une application continue sur V alors l'application $y \in U \mapsto f(\varphi(y)) |\mathcal{J}_{\varphi}(y)|$ est continue sur U et on a 

$$
\int_ {V} f (x) \mathrm{d} x = \int_ {U} f (\varphi (y)) | \mathcal {J} _ {\varphi} (y) | \mathrm{d} y.
$$

## Remarques

1. La formule de changement de variables s'applique à des ensembles ouverts. Cette condition n'est pas contraignante d'un point de vue pratique car d'après la proposition 12.4 p. 872, la valeur de l'intégrale d'une fonction sur un ensemble $X$ borné et de frontière négligeable est égale à la valeur de l'intégrale de cette fonction sur l'intérieur de $X$ et l'intérieur d'un ensemble est un ouvert. En d'autres termes, si on souhaite appliquer la formule de changement de variables à l'intégrale d'une fonction $f$ sur un ensemble (borné et de frontière négligeable) $X$ qui n'est pas un ouvert, on commence par déterminer l'intérieur $V$ de $X$ et on applique la formule de changement de variables à $\int_V f(x) \, dx$ . 

2. La formule de changement de variables est fréquemment utilisée dans l'un des deux cas suivants $^{(44)}$ : 

- On cherche à calculer $\int_V f(x) \, dx$ et l'ensemble $V$ est « trop compliqué » pour que l'on puisse aisément effectuer une intégration par pile ou par tranche. En ayant recours à la formule de changement de variables, on « transforme » donc l'ensemble $V$ sur lequel on doit intégrer en un ensemble $U$ plus « simple »; en général la fonction à intégrer prend elle une expression plus compliquée que celle que l'on avait initialement. 

- On cherche à calculer $\int_V f(x) \, \mathrm{d}x$ mais la fonction $f$ a une expression « trop compliquée ». En ayant recours à la formule de changement de variables, on « transforme » donc la fonction $f$ à intégrer sur $V$ en une nouvelle fonction $y \mapsto f(\varphi(y)) |J_{\varphi}(y)|$ d'expression plus simple que l'on doit intégrer sur l'ensemble $U = \varphi^{-1}(V)$ . 

Même si toute application $\varphi$ réalisant un $C^1$ -difféomorphisme de $U$ sur $V$ peut être utilisée dans la formule de changement de variables pour calculer l'intégrale $\int_V f(x) \, \mathrm{d}x$ , d'un point de vue pratique seules les applications $\varphi$ pour lesquelles l'intégrale une fois transformée devient plus aisément calculable présentent évidement un intérêt. 

## Interprétation de la formule de changement de variables

Considérons une application $f$ définie sur l'ouvert $V = ]0, \alpha[\times]0, \beta[$ de $\mathbb{R}^2$ ( $\alpha$ et $\beta$ désignant deux réels strictement positifs) et intéressons-nous à l'intégrale double $\int_V f(x_1, x_2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ . Considérons le changement de variables défini par l'application 

$$
\varphi : (y _ {1}, y _ {2}) \in ] 0, 1 [ \times ] 0, 1 [ \longmapsto (\alpha y _ {1}, \beta y _ {2}).
$$

L'application $\varphi$ est de classe $\mathcal{C}^1$ sur $U = ]0, 1[\times]0, 1[$ et son jacobien vaut 

$$
\mathcal {J} _ {\varphi} (y _ {1}, y _ {2}) = \left| \begin{array}{c c} \frac {\partial \varphi_ {1}}{\partial y _ {1}} (y _ {1}, y _ {2}) & \frac {\partial \varphi_ {1}}{\partial y _ {2}} (y _ {1}, y _ {2}) \\ \frac {\partial \varphi_ {2}}{\partial y _ {1}} (y _ {1}, y _ {2}) & \frac {\partial \varphi_ {2}}{\partial y _ {2}} (y _ {1}, y _ {2}) \end{array} \right| = \left| \begin{array}{c c} \dot {\alpha} & 0 \\ 0 & \beta \end{array} \right| = \alpha \beta .
$$

L'application $\varphi$ réalise une bijection de $U$ sur $V$ dont la bijection réciproque $\varphi^{-1}:(x_1,x_2)\in ]0,\alpha [\times ]0,\beta [\mapsto (x_1 / \alpha ,x_2 / \beta)$ est de classe $\mathcal{C}^1$ sur $V$ . La formule de changement de variables indique que : 

$$
\int_ {V} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {U} f (\varphi (y _ {1}, y _ {2})) | J _ {\varphi} (y _ {1}, y _ {2}) | \mathrm{d} y _ {1} \mathrm{d} y _ {2}.
$$

Interprétons cette relation. Le point $(x_{1}, x_{2})$ qui parcourt V pour définir l'intégrale $\int_{V} f(x_{1}, x_{2}) \, dx_{1} \, dx_{2}$ est transformé par la fonction $\varphi$ de changement de variables en un point $(y_{1}, y_{2}) = \varphi^{-1}(x_{1}, x_{2})$ qui parcourt U; lorsque le point $(x_{1}, x_{2})$ de V prend la valeur $m = f(x_{1}, x_{2})$ , le point $(y_{1}, y_{2})$ de U qui lui correspond prend la valeur $f(\varphi(y_{1}, y_{2}))$ qui est égale à m puisque $(x_{1}, x_{2}) = \varphi(y_{1}, y_{2})$ . Ce point parcourt donc un autre domaine d'intégration, voir la figure 20, mais les valeurs prises par f et $f \circ \phi$ sont identiques. 

Intéressons-nous maintenant à la présence dans la formule de changement de variables du jacobien de $\varphi$ . Supposons que la fonction $f$ soit constante égale à 1; l'intégrale double $\int_{V} f(x_{1}, x_{2}) \, \mathrm{d}x_{1} \, \mathrm{d}x_{2}$ qui s'interprète comme le volume du parallélépipède de base $V =]0, \alpha[\times]0, \beta[$ et de hauteur 1 vaut $\alpha\beta$ mais l'intégrale $\int_{U} f(\varphi(y_{1}, y_{2})) \, \mathrm{d}y_{1} \, \mathrm{d}y_{2}$ qui s'interprète comme le volume du parallélépipède de base $U =]0, 1[\times]0, 1[$ et de hauteur 1 est égale à 1. Par contre, comme $J_{\varphi}(y_{1}, y_{2}) = \alpha\beta$ , l'intégrale $\int_{U} f(\varphi(y_{1}, y_{2})) |J_{\varphi}(y_{1}, y_{2})| \, \mathrm{d}y_{1} \, \mathrm{d}y_{2}$ est elle égale à $\alpha\beta$ et on peut considérer que la présence du jacobien $J_{\varphi}(y_{1}, y_{2})$ dans la formule de changement de variables vise à prendre en compte les variations d'aire du domaine d'intégration lorsqu'il est transformé géométriquement par la fonction de changement de variables. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/688e48b15a2df33088c133dfebfe9f192db482d97f571a2a67bc6eae1c278ee8.jpg)



Fig. 20 Illustration de la formule de changement de variables.


## Exemples

1. Calculons l'aire A du domaine délimité par l'ellipse d'équation 

$$
\frac {x _ {1} ^ {2}}{a ^ {2}} + \frac {x _ {2} ^ {2}}{b ^ {2}} = 1 (a, b) \in \mathbb {R} _ {+} ^ {*} \times \mathbb {R} _ {+} ^ {*}
$$

en considérant le changement de variables défini par l'application 

$$
\varphi : (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto \left(\frac {x _ {1}}{a}, \frac {x _ {2}}{b}\right) \in \mathbb {R} ^ {2}.
$$

Notons $V = \{(x_1, x_2) \in \mathbb{R}^2; x_1^2 / a^2 + x_2^2 / b^2 < 1\}$ l'ouvert correspondant à l'intérieur du domaine délimité par l'ellipse et désignons par $U$ le disque ouvert de rayon 1 et de centre $(0, 0)$ . L'application $\varphi$ réalise une bijection de l'ouvert $U$ dans $V$ . Par ailleurs, on a vu p. 895 que l'application $\varphi$ est de classe $C^1$ , de même que sa bijection réciproque, et que son jacobien vaut ab. L'application $\varphi$ est donc un $C^1$ -difféomorphisme de $U$ dans $V$ et la formule de changement de variables indique que l'aire de l'ellipse vaut : 

$$
A = \int_ {V} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {U} 1 | a b | \mathrm{d} y _ {1} \mathrm{d} y _ {2} = a b \int_ {U} 1 \mathrm{d} y _ {1} \mathrm{d} y _ {2}.
$$

L'intégrale double $\int_{U} 1 \, \mathrm{d}y_{1} \, \mathrm{d}y_{2}$ s'interprète comme l'aire du disque de rayon 1 et de centre $(0,0)$ et vaut donc $\pi$ . On en conclut que l'aire délimitée par l'ellipse vaut $\pi ab$ . 

2. Calculons $\int_V f$ lorsque $V$ est le rectangle de $\mathbb{R}^2$ de sommets $A = (-1,0)$ , $B = (0,1)$ , $C = (2,-1)$ et $D = (1,-2)$ et l'application $f$ est définie par $f: (x_1, x_2) \in V \mapsto \mathrm{e}^{x_1 + x_2}$ . L'ensemble $V$ peut être caractérisé par les conditions $-1 < x_1 + x_2 < 1$ et $-1 < x_1 - x_2 < 3$ de sorte que si on décide de prendre comme nouvelles variables $y_1 = x_1 + x_2$ et $y_2 = x_1 - x_2$ alors pour $(x_1, x_2) \in V$ on a $(y_1, y_2) \in U$ où $U =] - 1, 1[ \times ] - 1, 3[$ . On a l'expression suivante des anciennes variables $x_1$ et $x_2$ en fonction des nouvelles variables $y_1$ et $y_2$ : 

$$
x _ {1} = \frac {1}{2} (y _ {1} + y _ {2}) \quad \mathrm{et} \quad x _ {2} = \frac {1}{2} (y _ {1} - y _ {2}).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/4798c0a74fedfa5fc40561bfed3fb3eb2d8a87250899187423f13acaccebd8aa.jpg)



Fig. 21 Application de la fonction de changement de variables sur le rectangle de sommets $A = (-1,0)$ , $B = (0,1)$ , $C = (2,-1)$ et $D = (1,-2)$ .


Cela nous amène à introduire l'application de changement de variables 

$$
\varphi : (y _ {1}, y _ {2}) \in U \longmapsto \left(\frac {1}{2} (y _ {1} + y _ {2}), \frac {1}{2} (y _ {1} - y _ {2})\right) \in V.
$$

L'application $\varphi$ est de classe $\mathcal{C}^1$ sur $U$ et réalise une bijection de $U$ sur $V$ . Son jacobien en $(y_1, y_2) \in U$ vaut 

$$
\mathcal {J} _ {\varphi} (y _ {1}, y _ {2}) = \det \left( \begin{array}{c c} \frac {1}{2} & \frac {1}{2} \\ \frac {1}{2} & - \frac {1}{2} \end{array} \right) = - \frac {1}{2}
$$

et ne s'annule pas sur $U$ . D'après le théorème d'inversion locale, on en déduit que $\varphi$ est un $\mathcal{C}^{1}$ -difféomorphisme de $U$ sur $V$ . 

En utilisant la formule de changement de variables, on obtient 

$$
\begin{array}{r l} \int_ {V} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} & = \int_ {U} f (\varphi (y _ {1}, y _ {2})) | \mathcal {J} _ {\varphi} (y _ {1}, y _ {2}) | \mathrm{d} y _ {1} \mathrm{d} y _ {2} = \int_ {U} \frac {1}{2} \mathrm{e} ^ {y _ {1}} \mathrm{d} y _ {1} \mathrm{d} y _ {2} \\ & = \frac {1}{2} \int_ {- 1} ^ {1} \left(\int_ {- 1} ^ {3} \mathrm{e} ^ {y _ {1}} \mathrm{d} y _ {2}\right) \mathrm{d} y _ {1} = 2 \int_ {- 1} ^ {1} \mathrm{e} ^ {y _ {1}} \mathrm{d} y _ {1} = 2 (e - 1 / e). \end{array}
$$

On retrouve le résultat obtenu par une autre méthode à la p. 884. Cet exemple illustre l'utilisation du théorème de changement de variables pour transformer l'ensemble V sur lequel on doit initialement intégrer en un nouvel ensemble sur lequel le calcul devient plus aisé. 

3. Déterminons le moment d'inertie par rapport à son axe de symétrie d'un tore $^{(45)}$ T de rayon R et de distance à son centre a (a > R), supposé plein et formé d'un matériau homogène de masse M, voir la figure 22, en utilisant le changement de variables 

$$
\varphi : (r, \theta , t) \longmapsto ((a + r \cos (t)) \cos (\theta), (a + r \cos (t)) \sin (\theta), R \sin (t)).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/7560af98fade058445392d381b8cd4f9e4878d33a0832c8a3facf6da7004f673.jpg)



Fig. 22 Un tore engendré par la rotation d'un disque autour de l'axe (O; e₃).


Commençons par déterminer un ouvert U de $R^{3}$ tel que $\varphi$ réalise une bijection de U dans un ouvert V dont l'adhérence correspond au tore T. On peut découper par tranche le tore selon des plans d'équation $x_{3}=c$ avec c variant entre -R et R. Le réel c peut s'écrire sous la forme $x_{3}=R\sin(t)$ où t varie entre $-\frac{\pi}{2}$ et $\frac{\pi}{2}$ . L'intersection du tore avec un plan $x_{3}=R\sin(t)$ fixé est un anneau, voir la figure 23. Notons $\rho_{1}$ le rayon intérieur de l'anneau et $\rho_{2}$ son rayon extérieur; cet anneau admet la paramétrisation 

$$
(u, \theta) \in ] \rho_ {1}, \rho_ {2} [ \times ] 0, 2 \pi [ \longmapsto (u \cos (\theta), u \sin (\theta)).
$$

On détermine les valeurs de $\rho_{1}$ et $\rho_{2}$ en fonction du plan $x_{3}=R\sin(t)$ en ayant recours au théorème de Pythagore, voir la figure 23. 

Compte tenu du fait que $t \in] - \frac{\pi}{2}, \frac{\pi}{2}[,$ on a $\cos(t) > 0$ et 

$$
\rho_ {1} = a - \sqrt {R ^ {2} - x _ {3} ^ {2}} = a - \sqrt {R ^ {2} - R ^ {2} \sin^ {2} (t)} = a - R | \cos (t) | = a - R \cos (t)
$$

et $\rho_{2}=a+R\cos(t)$ . La variable $u$ qui varie entre $\rho_{1}$ et $\rho_{2}$ peut donc s'écrire sous la forme $u=a+r\cos(t)$ où la variable $r$ varie entre $-R$ et $R$ . On obtient donc pour paramétrage de l'anneau 

$$
(r, \theta) \in ] - R, R [ \times ] 0, 2 \pi [ \longmapsto ((a + r \cos (t)) \cos (\theta), (a + r \cos (t)) \sin (\theta)).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/c1b5a0632f20c282cb6b594def59c7edac8fc10b1592ce4f58cf517e4cac1802.jpg)



Fig. 23 Vue de coupe du tore dans le plan $x_{1} = 0$ (à gauche) et $x_{3} = R\sin(t)$ (à droite).


On en conclut que $\varphi$ réalise une bijection de $U = ] - R, R[\times]0, 2\pi[\times]\frac{\pi}{2}, \frac{\pi}{2}[$ dans un ouvert $V = \varphi(U)$ dont l'adhérence est le tore $T$ . Comme les fonctions sinus et cosinus sont de classe $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ , l'application $\varphi$ est de classe $\mathcal{C}^{1}$ sur $U$ . Son jacobien est donné par 

$$
\begin{array}{r l r} \mathcal {J} _ {\varphi} (r, \theta , t) & = & \left| \begin{array}{c c c} \cos (t) \cos (\theta) & - (a + r \cos (t)) \sin (\theta) & - r \sin (t) \cos (\theta) \\ \cos (t) \sin (\theta) & (a + r \cos (t)) \cos (\theta) & - r \sin (t) \sin (\theta) \\ 0 & 0 & R \cos (t) \end{array} \right|. \end{array}
$$

On calcule facilement ce déterminant en le développant selon la dernière ligne; on obtient $\mathcal{J}_{\varphi}(r,\theta,t)=R\cos^{2}(t)(a+r\cos(t))$ . On notera que le jacobien est strictement positif car $a>R>0$ . Comme le jacobien $\mathcal{J}_{\varphi}(r,\theta,t)$ ne s'annule pas sur $U$ , on peut conclure à l'aide du théorème d'inversion locale que $\varphi$ est un $\mathcal{C}^{1}$ -difféomorphisme de $U$ sur $V$ . 

En utilisant la formule de changement de variables $\varphi$ , le volume du tore $T$ s'exprime sous la forme 

$$
\begin{array}{l l l} V & = & \int_ {T} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} | \mathcal {J} _ {\varphi} (r, \theta , t) | \mathrm{d} t \mathrm{d} \theta \mathrm{d} r \\ & = & \int_ {- R} ^ {R} \int_ {0} ^ {2 \pi} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \left(R a \cos^ {2} (t) + R r \cos^ {3} (t)\right) \mathrm{d} t \mathrm{d} \theta \mathrm{d} r \\ & = & 2 \pi R a \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {2} (t) \left(\int_ {- R} ^ {R} 1 \mathrm{d} r\right) \mathrm{d} t + 2 \pi R \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {2} (t) \left(\int_ {- R} ^ {R} r \mathrm{d} r\right) \mathrm{d} t. \end{array}
$$

La seconde intégrale est nulle car $\int_{-R}^{R} r \, \mathrm{d}r = 0$ puisqu'on intègre une fonction impaire sur un intervalle de centre 0. En utilisant la relation $\cos(2t) = 2\cos^2(t) - 1$ , on obtient 

$$
V = 2 \pi R ^ {2} a \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} (1 + \cos (2 t)) \mathrm{d} t = 2 \pi R ^ {2} a \Big [ t + \frac {1}{2} \sin (2 t) \Big ] _ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} = 2 \pi^ {2} R ^ {2} a.
$$

Le volume du tore est donc $2\pi^{2}R^{2}a$ . 

Le tore étant supposé rempli d'un matériau homogène de masse M, sa masse volumique vaut M/V et son moment d'inertie par rapport à l'axe $(O;\mathbf{e}_{3})$ , compte tenu du fait que la distance d'un point $(x_{1},x_{2},x_{3})$ du tore à l'axe $(O;\mathbf{e}_{3})$ vaut $\sqrt{x_{1}^{2}+x_{2}^{2}}$ , est donné par 

$$
J = \frac {M}{V} \int_ {T} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

Puisque $\mathcal{J}_{\varphi}(r,\theta,t)=R\cos^{2}(t)(a+r\cos(t))$ et que $x_{1}^{2}+x_{2}^{2}=(a+r\cos(t))^{2}$ , en utilisant le changement de variables $\varphi$ , on obtient 

$$
{\frac {V}{M}} J = \int_ {- R} ^ {R} \int_ {0} ^ {2 \pi} \int_ {- {\frac {\pi}{2}}} ^ {{\frac {\pi}{2}}} R (a + r \cos (t)) ^ {3} \cos^ {2} (t) \mathrm{d} t \mathrm{d} \theta \mathrm{d} r.
$$

L'intégrant $g(r, \theta, t) = R(a + r \cos(t))^3 \cos^2(t)$ s'écrit encore, d'après la formule du binôme de Newton, sous la forme 

$$
g (r, \theta , t) = a ^ {3} R \cos^ {2} (t) + 3 a R r ^ {2} \cos^ {4} (t) + 3 a ^ {2} R r \cos^ {3} (t) + R r ^ {3} \cos^ {5} (t).
$$

Comme $\int_{-R}^{R} r \, \mathrm{d}r = \int_{-R}^{R} r^3 \, \mathrm{d}r = 0$ , seuls les deux premiers termes vont fournir une contribution non nulle; on a donc 

$$
\frac {V}{M} J = 4 \pi a ^ {3} R ^ {2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {2} (t) \mathrm{d} t + 6 \pi a R \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {4} (t) \left(\int_ {- R} ^ {R} r ^ {2} \mathrm{d} r\right) \mathrm{d} t.
$$

$$
\text {   On   a   } \int_ {- R} ^ {R} r ^ {2} \mathrm{d} r = \frac {2}{3} R ^ {3}, \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {2} (t) \mathrm{d} t = \frac {1}{2} \pi \text {   et   } \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos^ {4} (t) \mathrm{d} t = \frac {3}{8} \pi ,
$$

ce qui permet de conclure que 

$$
J = \frac {M}{V} \left(2 \pi^ {2} a ^ {3} R ^ {2} + \frac {3}{2} \pi^ {2} a R ^ {4}\right) = \frac {M}{V} 2 \pi^ {2} a R ^ {2} \left(a ^ {2} + \frac {3}{4} R ^ {2}\right) = M \left(a ^ {2} + \frac {3}{4} R ^ {2}\right),
$$

compte tenu du fait que $V = 2\pi^{2}aR^{2}$ . 

Les changements de variables les plus utilisés sont les changements de variables dits polaire, cylindrique et sphérique. Étant donné leur importance pratique, nous allons détailler leur formulation dans les paragraphes suivants. 

## 12.3.2 Changement de variables polaire

Le changement de variables polaire est un changement de variables dans $\mathbb{R}^2$ défini par l'application 

$$
\begin{array}{c} \varphi : \mathbb {R} ^ {2} \longrightarrow \mathbb {R} ^ {2} \\ (r, \theta) \longmapsto (r \cos (\theta), r \sin (\theta)). \end{array}
$$

L'application $\varphi$ est de classe $\mathcal{C}^1$ sur $\mathbb{R}^2$ car les fonctions sinus, cosinus et identité sont de classe $\mathcal{C}^\infty$ sur $\mathbb{R}$ . Sa matrice jacobienne est 

$$
\mathrm{J} _ {\varphi} (r, \theta) = \left( \begin{array}{c c} \cos (\theta) & - r \sin (\theta) \\ \sin (\theta) & r \cos (\theta) \end{array} \right)
$$

et son jacobien vaut $\mathcal{J}_{\varphi}(r,\theta)=r$ . Pour tout ouvert $U$ de $\mathbb{R}^{2}$ tel que $\varphi$ définisse un $\mathcal{C}^{1}$ -difféomorphisme de $U$ sur $V=\varphi(U)$ , on a d'après le théorème 12.2: 

$$
\boxed {\int_ {\varphi (U)} f \left(x _ {1}, x _ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {U} f (r \cos (\theta), r \sin (\theta)) | r | \mathrm{d} r \mathrm{d} \theta .}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/2edd820d7cf32b7c4f2fda7f6381625f319ec5bb85482e52d43610b8c041b518.jpg)



Fig. 24 Illustration du changement de variables polaire.


Intéressons-nous au cas où l'ouvert $U$ est $]0, +\infty[\times] - \pi, \pi[$ . L'image de $U$ par $\varphi$ est l'ouvert $V = \mathbb{R}^2 \setminus X$ où $X = \{(x_1, x_2) \in \mathbb{R}^2; x_1 \leqslant 0 \text{ et } x_2 = 0\}$ , voir la figure 24. Comme le jacobien de $\varphi$ ne s'annule pas sur $U$ , d'après le théorème d'inversion locale, pour établir que $\varphi$ est un $C^1$ -difféomorphisme de $U$ sur $V$ , il suffit de montrer que $\varphi$ est une injection de $U$ dans $V$ . Pour $(r_1, \theta_1)$ et $(r_2, \theta_2)$ dans $U$ on a 

$$
\varphi (r _ {1}, \theta_ {1}) = \varphi (r _ {2}, \theta_ {2}) \iff \left\{ \begin{array}{l l} r _ {1} \cos (\theta_ {1}) & = r _ {2} \cos (\theta_ {2}) \\ r _ {1} \sin (\theta_ {1}) & = r _ {2} \sin (\theta_ {2}) \end{array} \right.
$$

En sommant ces deux équations après les avoir élevées au carré, on obtient $r_1^2 = r_2^2$ ce qui, compte tenu du fait que $r_1$ et $r_2$ sont positifs, permet d'établir que $r_1 = r_2$ . On en déduit alors que les angles $\theta_1$ et $\theta_2$ , qui appartiennent tous les deux à $] - \pi, \pi[$ , ont même sinus et cosinus; ils sont donc égaux. On en conclut que l'application $\varphi$ est injective et par conséquent qu'il s'agit d'un $C^1$ -difféomorphisme de $U$ sur $V$ . 

On pourrait montrer que la bijection réciproque de $\varphi$ est l'application $\varphi^{-1}:(x_1,x_2)\in V\longmapsto (\varphi_1^{-1}(x_1,x_2),\varphi_2^{-1}(x_1,x_2))$ où $\varphi_{1}^{-1}(x_{1},x_{2}) = \sqrt{x_{1}^{2} + x_{2}^{2}}$ et 

$$
\varphi_ {2} ^ {- 1} (x _ {1}, x _ {2}) = \left\{ \begin{array}{c l} \arccos (x _ {1} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}) & \text {si} x _ {2} > 0 \\ 0 & \text {si} x _ {2} = 0 \\ - \arccos (x _ {1} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}) & \text {si} x _ {2} <   0 \end{array} \right..
$$

## Exemples

1. Nous avons calculé p. 883 l'intégrale double $I = \int_{D} (x_1^2 + x_2^2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ où $D$ désigne le disque de $\mathbb{R}^2$ centré à l'origine et de rayon 1 en effectuant une intégration par pile. Nous allons voir qu'un changement de variables polaire permet de calculer beaucoup plus rapidement la valeur de cette intégrale. Notons $f: (x_1, x_2) \in D \mapsto (x_1^2 + x_2^2)$ . Commençons par remarquer que l'ensemble $D$ est l'adhérence de l'ouvert 

$$
V = \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}; 0 <   x _ {1} ^ {2} + x _ {2} ^ {2} <   1 \right\} \setminus \left\{(a, 0) \in \mathbb {R} ^ {2}; a <   0 \right\}
$$

et que $V$ est l'image par l'application $\varphi$ de changement de variables polaire de l'ouvert $U = ]0,1[\times] - \pi, \pi[$ . On a donc 

$$
\int_ {D} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {V} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {\varphi (U)} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

Puisque $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $V$ , on obtient en utilisant la formule de changement de variables : 

$$
\begin{array}{l} {I = \int_ {\varphi (U)} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {U} f (r \cos (\theta), r \sin (\theta)) r \mathrm{d} r \mathrm{d} \theta} \\ {= \int_ {0} ^ {2 \pi} \left(\int_ {0} ^ {1} r ^ {3} \mathrm{d} r\right) \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \frac {1}{4} \mathrm{d} \theta = \frac {\pi}{2}.} \end{array}
$$

2. Calculons l'intégrale double $I = \int_{D} \sqrt{\rho^{2} - (x_{1}^{2} + x_{2}^{2})} \, \mathrm{d}x_{1} \, \mathrm{d}x_{2}$ où $D$ désigne le disque de $\mathbb{R}^2$ centré à l'origine et de rayon $R > 0$ et $\rho$ un réel tel que $\rho > R$ . Considérons la fonction $\varphi$ de changement de variables polaire sur l'ensemble ouvert $U = \{(r, \theta) \in \mathbb{R}^2; r \in]0, R[\text{ et } \theta \in] - \pi, \pi[\}$ . L'application $\varphi$ réalise un $C^1$ -difféomorphisme de $U$ sur $V = \varphi(U)$ où 

$$
V = \left\{(x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}; 0 <   x _ {1} ^ {2} + x _ {2} ^ {2} <   R ^ {2} \right\} \setminus \left\{(a, 0) \in \mathbb {R} ^ {2}; a <   0 \right\}
$$

et l'adhérence de $\varphi(U)$ est le disque $D$ de centre $(0,0)$ et de rayon $R$ . On a donc $I = \int_{\varphi(U)} \sqrt{\rho^2 - (x_1^2 + x_2^2)} \, \mathrm{d}x_1 \, \mathrm{d}x_2$ et la formule de changement de variables indique que 

$$
\begin{array}{l} I = \int_ {U} \sqrt {\rho^ {2} - ((r \cos (\theta)) ^ {2} + (r \cos (\theta)) ^ {2})} r \mathrm{d} r \mathrm{d} \theta \\ = \int_ {0} ^ {R} \left(\int_ {0} ^ {2 \pi} r \sqrt {\rho^ {2} - r ^ {2}} \mathrm{d} \theta\right) \mathrm{d} r = 2 \pi \int_ {0} ^ {R} r \sqrt {\rho^ {2} - r ^ {2}} \mathrm{d} r \\ = 2 \pi \left[ - \frac {1}{3} (\rho^ {2} - r ^ {2}) ^ {\frac {3}{2}} \right] _ {0} ^ {R} = \frac {2}{3} \pi (\rho^ {3} - (\rho^ {2} - R ^ {2}) ^ {\frac {3}{2}}). \end{array}
$$

3. Calculons l'aire de la région du plan définie par 

$$
D = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \text {et} (x _ {1} - a) ^ {2} + x _ {2} ^ {2} \leqslant a ^ {2} \right\}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/5ea6fbc0e8c922efe3f0e20189d0ba713b91b8b57694f9d15468c4a915bf8569.jpg)



Fig. 25 Représentation de l'ensemble $D$ intersection de deux disques.


où $a$ et $R$ désignent deux réels strictement positifs tels que $R \leqslant 2a$ . Graphiquement l'ensemble $D$ correspond à l'intersection des deux disques, $D_{1}$ centré à l'origine de rayon $R$ et $D_{2}$ centré en $(a,0)$ et de rayon $a$ , voir la figure 25. 

Les coordonnées du point P d'intersection des deux cercles situé dans le demi-plan d'équation $x_{2} \geqslant 0$ s'obtiennent en résolvant le système 

$$
\left\{ \begin{array}{l l} x _ {1} ^ {2} + x _ {2} ^ {2} = R ^ {2} \\ (x _ {1} - a) ^ {2} + x _ {2} ^ {2} = a ^ {2} \\ x _ {2} \geqslant 0 \end{array} \right..
$$

En développant le carré figurant dans la deuxième équation et en combinant cette expression avec la première équation, on établit que 

$$
a ^ {2} - 2 a x _ {1} + \underbrace {x _ {1} ^ {2} + x _ {2} ^ {2}} _ {= R ^ {2}} = a ^ {2} \text {d'où} x _ {1} = \frac {R ^ {2}}{2 a}.
$$

Les relations $x_1^2 + x_2^2 = R^2$ et $x_2 \geqslant 0$ permettent alors d'en déduire que $x_2 = \frac{R}{2a}\sqrt{4a^2 - R^2}$ . Les coordonnées du point $P$ sont donc $x_{1,P} = \frac{R^2}{2a}$ et $x_{2,P} = \frac{R}{2a}\sqrt{4a^2 - R^2}$ . 

Pour calculer l'aire A de l'intersection D des deux disques $D_{1}$ et $D_{2}$ , on peut commencer par remarquer que pour des raisons de symétrie, cette aire est égale à deux fois l'aire $A'$ de la portion du domaine D située dans le demi-plan d'équation $x_{2} \geqslant 0$ . L'aire $A'$ se décompose en la somme de l'aire des deux secteurs angulaires limités par la droite (OP), voir la figure 25. Pour calculer l'aire de ces deux secteurs angulaires, on peut effectuer un changement de variables polaire. Les coordonnées polaires du point P sont $(r_{P}, \theta_{P})$ avec $r_{P} = R$ car P appartient au cercle centré à l'origine de rayon R et 

$$
\theta_ {P} = \arctan (x _ {2, P} / x _ {1, P}) = \arctan \left(\sqrt {4 (a / R) ^ {2} - 1}\right).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/f7bd8594748d539866b12eaf1110787a4b34620a8f7b6d53037b29a174015fbc.jpg)



Fig. 26 Paramétrisation en coordonnées polaires des deux secteurs angulaires.


L'aire du premier secteur angulaire $S_{1}$ représenté à gauche sur la figure 26 se calcule sans difficulté en utilisant un changement de variables polaire; on a 

$$
A _ {1} ^ {\prime} = \int_ {S _ {1}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {\theta_ {P}} \left(\int_ {0} ^ {R} r \mathrm{d} r\right) \mathrm{d} \theta = \int_ {0} ^ {\theta_ {P}} \frac {1}{2} R ^ {2} \mathrm{d} \theta = \frac {1}{2} R ^ {2} \theta_ {P}.
$$

Pour pouvoir calculer l'aire du second secteur angulaire $S_{2}$ (représenté à droite sur la figure 26) en utilisant un changement de variables polaire, il convient de décrire $S_{2}$ à l'aide des coordonnées polaires. On peut le faire de la manière suivante : l'angle polaire $\theta$ varie entre $\theta_{P}$ et $\pi/2$ ; pour une valeur fixée $\theta \in [\theta_{P}, \pi/2]$ la variable radiale $r$ varie entre 0 et une valeur maximale $\rho$ dépendant de $\theta$ que l'on peut expliciter en exploitant le fait que le point $Q$ de coordonnées polaires $(\rho, \theta)$ appartient au cercle de centre $(a, 0)$ et de rayon $a$ . On a donc 

$$
(\rho \cos (\theta) - a) ^ {2} + \rho^ {2} \sin^ {2} (\theta) = a ^ {2} \quad \text { ce   qui   donne } \rho = 2 a \cos (\theta).
$$

L'aire de $S_{2}$ s'exprime donc sous la forme 

$$
\begin{array}{r c l} {A _ {2} ^ {\prime}} & = & {\int_ {S _ {2}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {\theta_ {P}} ^ {\frac {\pi}{2}} \left(\int_ {0} ^ {\rho (\theta)} r \mathrm{d} r\right) \mathrm{d} \theta = \int_ {\theta_ {P}} ^ {\frac {\pi}{2}} \frac {1}{2} \rho^ {2} (\theta) \mathrm{d} \theta} \\ & = & {2 a ^ {2} \int_ {\theta_ {P}} ^ {\frac {\pi}{2}} \cos^ {2} (\theta) \mathrm{d} \theta .} \end{array}
$$

Pour calculer cette intégrale, on utilise la formule : $2 \cos^{2}(\theta) = 1 + \cos(2\theta)$ ; on obtient 

$$
A _ {2} ^ {\prime} = a ^ {2} \int_ {\theta_ {P}} ^ {\frac {\pi}{2}} (1 + \cos (2 \theta)) d \theta = a ^ {2} \left[ \theta + \frac {1}{2} \sin (2 \theta) \right] _ {\theta_ {P}} ^ {\frac {\pi}{2}} = a ^ {2} \left(\frac {\pi}{2} - \theta_ {P}\right) - \frac {a ^ {2}}{2} \sin (2 \theta_ {P}).
$$

Comme $\theta_P\in ]0,\frac{\pi}{2} [,$ on a 

$$
\sin (2 \theta_ {P}) = 2 \cos (\theta) \sin (\theta) = 2 \cos^ {2} (\theta) \tan (\theta_ {P}) = \frac {2 \tan (\theta_ {P})}{1 + \tan^ {2} (\theta_ {P})}.
$$

Par ailleurs, on a 

$$
\tan (\theta_ {P}) = \frac {x _ {2 , P}}{x _ {1 , P}} = \sqrt {4 (a / R) ^ {2} - 1} = \frac {1}{R} \sqrt {(2 a) ^ {2} - R ^ {2}}
$$

ce qui permet d'établir que $\sin (2\theta_P) = \frac{1}{2a^2} R\sqrt{(2a)^2 - R^2}$ . On en conclut que 

$$
A _ {2} ^ {\prime} = a ^ {2} \left(\frac {1}{2} \pi - \theta_ {P}\right) - \frac {1}{4} R \sqrt {(2 a) ^ {2} - R ^ {2}}
$$

puis que l'aire de l'intersection des deux disques $A = 2A_{1}^{\prime} + 2A_{2}^{\prime}$ vaut 

$$
A = \pi a ^ {2} + (R ^ {2} - 2 a ^ {2}) \arctan \left(\sqrt {4 \left(\frac {a}{R}\right) ^ {2} - 1}\right) - \frac {1}{2} R \sqrt {(2 a) ^ {2} - R ^ {2}}.
$$

## Exercice 12.6

Calculer l'intégrale double $\int_{D}\sqrt{x_{1}^{2} + x_{2}^{2}}\mathrm{d}x_{1}\mathrm{d}x_{2}$ lorsque 

$$
1 - D = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \right\};
$$

$$
2 - D = \left\{\left(x _ {1}, x _ {2}\right) \in \left(\mathbb {R} ^ {+}\right) ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant 1 \text {et} x _ {1} ^ {2} + x _ {2} ^ {2} \geqslant 2 x _ {2} \right\}.
$$

## 12.3.3 Changement de variables cylindrique

Le changement de variables cylindrique est un changement de variables dans $\mathbb{R}^3$ défini par l'application 

$$
\begin{array}{c c c} \varphi : & \mathbb {R} ^ {3} & \longrightarrow \qquad \mathbb {R} ^ {3} \\ & (r, \theta , z) \longmapsto (r \cos (\theta), r \sin (\theta), z). \end{array}
$$

Cette application est de classe $\mathcal{C}^{1}$ sur $\mathbb{R}^{3}$ . Sa matrice jacobienne est 

$$
J _ {\varphi} (r, \theta , z) = \left( \begin{array}{c c c} \cos (\theta) & - r \sin (\theta) & 0 \\ \sin (\theta) & r \cos (\theta) & 0 \\ 0 & 0 & 1 \end{array} \right)
$$

et son jacobien vaut $\mathcal{J}_{\varphi}(r,\theta,z)=r$ . Pour tout ouvert $U\subset\mathbb{R}^{*}\times\mathbb{R}\times\mathbb{R}$ tel que $\varphi$ soit un $\mathcal{C}^{1}$ -difféomorphisme de $U$ sur $V=\varphi(U)$ , la formule de changement de variables s'écrit : 

$$
\boxed {\int_ {\varphi (U)} f \left(x _ {1}, x _ {2}, x _ {3}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} f (r \cos (\theta), r \sin (\theta), z) | r | \mathrm{d} r \mathrm{d} \theta \mathrm{d} z.}
$$

L'application $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de l'ouvert $U = ]0, +\infty[\times] - \pi, \pi[\times\mathbb{R}$ dans l'ouvert $V = \mathbb{R}^3 \setminus X$ où $X = \{(x_1, x_2, x_3) \in \mathbb{R}^3; x_1 \leqslant 0 \text{ et } x_2 = 0\}$ et 

$$
\varphi^ {- 1}: (x _ {1}, x _ {2}, x _ {3}) \in V \longmapsto (\varphi_ {1} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}), \varphi_ {2} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}), x _ {3})
$$

$\mathrm{ou}\varphi_1^{-1}(x_1,x_2,x_3) = \sqrt{x_1^2 + x_2^2}$ et 

$$
\varphi_ {2} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}) = \left\{ \begin{array}{c l} \arccos (x _ {1} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}) & \text {si} x _ {2} > 0 \\ 0 & \text {si} x _ {2} = 0 \\ - \arccos (x _ {1} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}) & \text {si} x _ {2} <   0 \end{array} \right..
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/21018ef77eb321aff9a8a22cc550a71a5c1a3908650448114833238894645688.jpg)



Fig. 27 Changement de variables cylindrique.


## Exemples

1. Calculons le moment d'inertie d'un solide homogène de masse M ayant la forme d'un cylindre de hauteur H et de rayon R par rapport à son axe. Le solide étant homogène de volume $V = \pi R^{2}H$ , sa densité volumique de masse est $\rho = M/V = M/(\pi R^{2}H)$ . Considérons un repère orthonormé direct $(O; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ d'origine le centre du disque formant la base du cylindre tel que le vecteur $e_{3}$ soit orienté selon l'axe du cylindre. La distance d'un point du cylindre à son axe $(O; \mathbf{e}_{3})$ vaut $d = \sqrt{x_{1}^{2} + x_{2}^{2}}$ . Pour déterminer le moment d'inertie du cylindre, il s'agit de calculer l'intégrale triple $I = \rho \int_{D}(x_{1}^{2} + x_{2}^{2}) \, dx_{1}dx_{2}dx_{3}$ où 

$$
D = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; 0 \leqslant x _ {3} \leqslant H \text {et} x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \right\}.
$$

Notons $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto x_{1}^{2}+x_{2}^{2}$ . Compte tenu de la géométrie particulière du domaine d'intégration, utilisons la formule de changement de variables cylindrique pour calculer $I$ . L'application $\varphi$ réalise un $\mathcal{C}^{1}$ -difféomorphisme de l'ouvert $U=]0,R[\times]-\pi,\pi[\times]0,H[$ sur l'ouvert $V=\varphi(U)$ dont l'adhérence est $D$ . La formule de changement de variables indique que 

$$
\begin{array}{l} {I = \rho \int_ {D} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}} \\ {= \rho \int_ {0} ^ {R} \int_ {- \pi} ^ {\pi} \int_ {0} ^ {H} f (r \cos (\theta), r \sin (\theta), z) r \mathrm{d} r \mathrm{d} \theta \mathrm{d} z = \rho \int_ {0} ^ {R} \int_ {- \pi} ^ {\pi} \int_ {0} ^ {H} r ^ {3} \mathrm{d} r \mathrm{d} \theta \mathrm{d} z.} \end{array}
$$

En utilisant le théorème de Fubini $^{(46)}$ , on obtient 

$$
I = \rho \int_ {0} ^ {H} \left(\int_ {- \pi} ^ {\pi} \left(\int_ {0} ^ {R} r ^ {3} \mathrm{d} r\right) \mathrm{d} \theta\right) \mathrm{d} z = \rho \int_ {0} ^ {H} \left(\int_ {- \pi} ^ {\pi} \frac {1}{4} R ^ {4} \mathrm{d} \theta\right) \mathrm{d} z = \frac {1}{2} \pi H R ^ {4} \rho .
$$

Le moment d'inertie d'un solide homogène de masse $M$ ayant la forme d'un cylindre de hauteur $H$ et de rayon $R$ par rapport à son axe vaut donc $MR^{2}/2$ . 

2. Calculons $I = \int_{D} x_{3} \cos (x_{1}^{2} + x_{2}^{2}) \, \mathrm{d}x_{1} \, \mathrm{d}x_{2} \, \mathrm{d}x_{3}$ où 

$$
D = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; x _ {3} \geqslant 0 \text {et} x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} \leqslant R ^ {2} \right\}
$$

est la demi-boule de $\mathbb{R}^3$ de centre $(0,0,0)$ et de rayon $R$ située dans le demi-espace $x_3 \geqslant 0$ . Pour appliquer la formule de changement de variables cylindrique, il faut déterminer l'ouvert $U$ tel que $\varphi$ réalise un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $V$ avec $\overline{V} = D$ . En « découpant » la demi-boule $D$ en tranches dans la direction $\mathbf{e}_3$ , on obtient pour intersection de la demi-boule avec les plans d'équation $x_3 = z$ où $z \in [0,R]$ , des disques de centre $(0,0,z)$ et dont le rayon, obtenu par le théorème de Pythagore, vaut $r = \sqrt{R^2 - z^2}$ , voir la figure 28. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/56fb582cc893334206b5959777f3b461f5775f4058876ac8c39e0110cc1d1ca5.jpg)



Fig. 28 Demi-boule paramétrée en coordonnées cylindriques.


On en déduit que $D = \overline{\varphi(U)}$ où 

$$
U = \left\{(r, \theta , z) \in \mathbb {R} ^ {3}; - \pi <   \theta <   \pi , 0 <   z <   R \text {et} 0 <   r <   \sqrt {R ^ {2} - z ^ {2}} \right\}.
$$

La formule du changement de variables cylindrique indique que 

$$
\begin{array}{l} I = \int_ {U} z \cos (r ^ {2}) r \mathrm{d} r \mathrm{d} \theta \mathrm{d} z = \int_ {0} ^ {R} \int_ {0} ^ {\sqrt {R ^ {2} - z ^ {2}}} z r \cos (r ^ {2}) \left(\int_ {0} ^ {2 \pi} \mathrm{d} \theta\right) \mathrm{d} r \mathrm{d} z \\ = 2 \pi \int_ {0} ^ {R} z \left(\int_ {0} ^ {\sqrt {R ^ {2} - z ^ {2}}} r \cos (r ^ {2}) \mathrm{d} r\right) \mathrm{d} z. \end{array}
$$

Comme pour tout réel $\beta$ on a $\int_0^\beta r\cos (r^2)\mathrm{d}r = \left[\frac{1}{2}\sin (r^2)\right]_0^\beta = \frac{1}{2}\sin (\beta^2)$ , on en déduit que 

$$
I = 2 \pi \int_ {0} ^ {R} \frac {1}{2} z \sin (R ^ {2} - z ^ {2}) \mathrm{d} z = 2 \pi \bigl [ \frac {1}{4} \cos (R ^ {2} - z ^ {2}) \bigr ] _ {0} ^ {R} = \frac {\pi}{2} \left(1 - \cos (R ^ {2})\right).
$$

## 12.3.4 Changement de variables sphérique

Le changement de variables sphérique est un changement de variables dans $\mathbb{R}^3$ défini par l'application 

$$
\begin{array}{r l} \varphi : & \mathbb {R} ^ {3} \longrightarrow \mathbb {R} ^ {3} \\ & (r, \theta , \phi) \longmapsto (r \cos (\theta) \sin (\phi), r \sin (\theta) \sin (\phi), r \cos (\phi)). \end{array}
$$

Cette application est de classe $C^{1}$ sur $R^{3}$ . Sa matrice jacobienne est 

$$
\mathrm{J} _ {\varphi} (r, \theta , \phi) = \left( \begin{array}{c c c} \cos (\theta) \sin (\phi) & - r \sin (\theta) \sin (\phi) & r \cos (\theta) \cos (\phi) \\ \sin (\theta) \cos (\phi) & r \cos (\theta) \sin (\phi) & r \sin (\theta) \cos (\phi) \\ \cos (\phi) & 0 & - r \sin (\phi) \end{array} \right)
$$

et son jacobien vaut $\mathcal{J}_{\varphi}(r,\theta,\phi)=r^{2}\sin(\phi)$ . Pour tout ouvert $U\subset\mathbb{R}^{3}$ tel que $\varphi$ soit un $\mathcal{C}^{1}$ -difféomorphisme, la formule de changement de variables s'écrit: 

$$
\boxed {\int_ {\varphi (U)} f (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} f (\varphi (r, \theta , \phi)) r ^ {2} | \sin (\phi) | \mathrm{d} r \mathrm{d} \theta \mathrm{d} \phi .}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/19ad516fb5b04887e2c713b7c27790994f3a3b15c515143ae15b02ae99a1d831.jpg)



Fig. 29 Changement de variables sphérique.


Par exemple, $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de l'ouvert $U = ]0, +\infty[ \times ]0, 2\pi[ \times ]0, \pi[$ dans l'ouvert $V = \mathbb{R}^3 \setminus X$ où $X = \{(x_1, x_2, x_3) \in \mathbb{R}^3 ; x_1 \geqslant 0 \text{ et } x_2 = 0\}$ et 

$$
\varphi^ {- 1}: (x _ {1}, x _ {2}, x _ {3}) \in V \longmapsto (\varphi_ {1} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}), \varphi_ {2} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}), \varphi_ {3} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}))
$$

où 

$$
\varphi_ {1} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}) = \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}},
$$

$$
\varphi_ {3} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}) = \arccos \left(x _ {3} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}}\right),
$$

$$
\varphi_ {2} ^ {- 1} (x _ {1}, x _ {2}, x _ {3}) = \left\{ \begin{array}{l l} \arcsin \left(x _ {2} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}\right) & \mathrm{si} x _ {1} \geqslant 0 \\ \pi - \arcsin \left(x _ {2} / \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}}\right) & \mathrm{si} x _ {1} <   0 \end{array} \right.
$$

## Exemples

1. Dans l'espace, considérons deux points A et B situés sur un même méridien $^{(47)}$ de la sphère de rayon R dont les coordonnées sphériques sont respectivement $(R, 0, \phi_{A})$ et $(R, 0, \phi_{B})$ . Déterminons le volume du secteur sphérique engendré par la rotation du secteur circulaire OAB autour de l'axe des pôles $(O; e_{3})$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/627ff95f68eebdfdb69810b75e5b0a26d89bfe4999b95a3ad2e836ecd7c9423b.jpg)



Fig. 30 Secteur sphérique engendré par la rotation du secteur circulaire OAB.


Le secteur sphérique $D$ est difficile à décrire en coordonnées cartésiennes ; c'est l'adhérence de l'image par la fonction $\varphi$ de changement de variables en coordonnées sphériques de l'ouvert $U = ]0, R[ \times ]0, 2\pi [ \times ]\phi_B, \phi_A[$ . Comme le jacobien de $\varphi$ ne s'annule pas sur $U$ , le théorème d'inversion locale indique que $\varphi$ réalise un $C^1$ -difféomorphisme de $U$ sur $\varphi(U)$ . En appliquant le théorème de changement de variables, le volume de $D$ s'exprime sous la forme 

$$
\begin{array}{r c l} V & = & \int_ {D} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} r ^ {2} \sin (\phi) \mathrm{d} r \mathrm{d} \theta \mathrm{d} \phi \\ & = & 2 \pi \int_ {\phi_ {B}} ^ {\phi_ {A}} \sin (\phi) \left(\int_ {0} ^ {R} r ^ {2} \mathrm{d} r\right) \mathrm{d} \phi = \frac {2}{3} \pi R ^ {3} (\cos (\phi_ {B}) - \cos (\phi_ {A})). \end{array}
$$

En notant $(x_{1,A}, x_{2,A}, x_{3,A})$ et $(x_{1,B}, x_{2,B}, x_{3,B})$ les coordonnées cartésiennes des points $A$ et $B$ , le volume du secteur sphérique vaut $V = \frac{2}{3}\pi R^2(x_{3,B} - x_{3,A})$ . 2. Considérons dans l'espace une boule $B_R$ de centre $(0,0,0)$ et de rayon $R \in \mathbb{R}_+^*$ supposée formée d'un matériau homogène de densité volumique de masse égale à 1 (sa masse $M$ vaut donc $M = \frac{4}{3}\pi R^3$ ). Cette boule est responsable d'une attraction gravitationnelle en tout point de l'espace dont le potentiel newtonien créé au point $(0,0,\gamma) \in \mathbb{R}^3$ est donné, lorsque le point $(0,0,\gamma)$ est en dehors de la boule, par : 

$$
\Sigma (\gamma) = \int_ {B _ {R}} \frac {1}{\sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + (x _ {3} - \gamma) ^ {2}}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

Utilisons le changement de variables sphérique pour calculer $\Sigma(\gamma)$ . La boule $B_R$ est l'adhérence de l'image par la fonction $\varphi$ de changement de variables en coordonnées sphériques de l'ouvert $U = ]0, R[\times]0, 2\pi[\times]0, \pi[$ . Comme le jacobien de $\varphi$ ne s'annule pas sur $U$ , le théorème d'inversion locale indique que $\varphi$ réalise un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $\varphi(U)$ et on obtient en appliquant le théorème de changement de variables : 

$$
\Sigma (\gamma) = \int_ {0} ^ {R} \int_ {0} ^ {2 \pi} \int_ {0} ^ {\pi} \frac {r ^ {2} \sin (\phi)}{\sqrt {r ^ {2} + \gamma^ {2} - 2 r \gamma \cos (\phi)}} \mathrm{d} \phi \mathrm{d} \theta \mathrm{d} r.
$$

Dans cette dernière intégrale, la quantité à intégrer ne dépend pas de $\theta$ ; on a donc 

$$
\Sigma (\gamma) = 2 \pi \int_ {0} ^ {R} \int_ {0} ^ {\pi} \frac {r ^ {2} \sin (\phi)}{\sqrt {r ^ {2} + \gamma^ {2} - 2 r \gamma \cos (\phi)}} \mathrm{d} \phi \mathrm{d} r = 2 \pi \int_ {0} ^ {R} I (r) \mathrm{d} r
$$

où pour $r \in [0, R]$ on a posé $I(r) = \int_{0}^{\pi} \frac{r^{2} \sin(\phi)}{\sqrt{r^{2} + \gamma^{2} - 2r\gamma \cos(\phi)}} \, \mathrm{d}\phi$ . 

Pour calculer l'intégrale $I(r)$ , on remarque que l'intégrant est de la forme 

$$
C \frac {u ^ {\prime}}{2 \sqrt {u}} \quad \text {   où   } u (\phi) = r ^ {2} + \gamma^ {2} - 2 r \gamma \cos (\phi) \quad \text {   et   } C = r / \gamma .
$$

Par conséquent, $I(r) = C[\sqrt{u(\phi)}]_0^\pi = \frac{r}{\gamma} (|r + \gamma| - |r - \gamma|)$ . Puisque le point $(0,0,\gamma)$ est en dehors de la boule $B_R$ , on a $|\gamma| > R$ et on obtient 

$$
\int_ {0} ^ {\pi} \frac {r ^ {2} \sin (\phi)}{\sqrt {r ^ {2} + \gamma^ {2} - 2 r \gamma \cos (\phi)}} \mathrm{d} \phi = \frac {2 r ^ {2}}{| \gamma |}.
$$

On en conclut que 

$$
\Sigma (\gamma) = 2 \pi \int_ {0} ^ {R} \frac {2 r ^ {2}}{| \gamma |} \mathrm{d} r = \frac {4 \pi R ^ {3}}{3 | \gamma |} = \frac {M}{| \gamma |}.
$$

Cette expression indique que l'attraction créée par une boule en un point situé à l'extérieur de celle-ci ne dépend pas du rayon de la boule mais uniquement de sa masse et de la distance entre le point et le centre de la boule. 

Exercice 12.7 

1 - Soient $a$ , $b$ et $c$ trois réels strictement positifs; en considérant le changement de variables défini par $\varphi : (y_1, y_2, y_3) \mapsto (ay_1, by_2, cy_3)$ , calculer le volume du domaine délimité par l'ellipsoïde d'équation $x_1^2/a^2 + x_2^2/b^2 + x_3^2/c^2 = 1$ . 

2 - On suppose que l'ellipsoïde est rempli d'un matériau dont la masse volumique au point $(x_{1}, x_{2}, x_{3})$ vaut $\rho(x_{1}, x_{2}, x_{3}) = x_{1}^{2}/a^{2} + x_{2}^{2}/b^{2} + x_{3}^{2}/c^{2}$ . Déterminer la masse de l'ellipsoïde. 

## 12.3.5 Exploitation de symétries

Il arrive assez fréquemment que les intégrales multiples issues de la modélisation d'une situation physique donnée présentent des « symétries », soit au niveau de la fonction intégrée, soit au niveau de l'ensemble sur lequel on intègre. Nous allons voir qu'il est possible le cas échéant d'exploiter ces symétries pour simplifier le calcul de l'intégrale multiple. Rappelons que dans le cas des fonctions de $\mathbb{R}$ dans $\mathbb{R}$ , les symétries les plus fréquentes correspondent au cas où l'on intègre une fonction paire ou impaire sur un intervalle centré en 0 et que l'on a le résultat suivant $^{(48)}$ : 

- si $f$ est une application continue sur $[-a, a]$ paire alors $\int_{-a}^{a} f = 2 \int_{0}^{a} f$ ; 

- si $f$ est une application continue sur $[-a, a]$ impaire alors $\int_{-a}^{a} f = 0$ . 

L'exploitation des symétries dans le cas de fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}$ nécessite l'introduction des définitions suivantes : 

- on appelle symétrie vectorielle de $\mathbb{R}^n$ une application $s_v$ de $\mathbb{R}^n$ dans $\mathbb{R}^n$ qui est linéaire et qui vérifie $^{(49)}$ $s_v \circ s_v = \mathrm{id}$ ; 

- on appelle symétrie affine de $\mathbb{R}^n$ une application $s$ de $\mathbb{R}^n$ dans $\mathbb{R}^n$ de la forme $s = s_v + c$ où $s_v$ est une symétrie vectorielle de $\mathbb{R}^n$ et $c$ une application constante de $\mathbb{R}^n$ dans $\mathbb{R}^n$ . 

## Exemples

1. Dans R, les seules symétries vectorielles sont l'application identité id et son opposée -id. 

2. Dans $\mathbb{R}^2$ la symétrie $s_1$ par rapport à la droite $D$ d'équation $x_1 = 1$ (voir la figure 31 à gauche) est une symétrie affine; elle est définie pour tout $(x_1, x_2) \in \mathbb{R}^2$ par $s_1(x_1, x_2) = (2 - x_1, x_2)$ . 

3. De même, la symétrie $s_2$ par rapport au point $(1,1)$ (voir la figure 31 à droite) est une symétrie affine; elle est définie pour tout $(x_1,x_2)\in\mathbb{R}^2$ par $s_2(x_1,x_2)=(2-x_1,2-x_2)$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/b046c8312f21ebf85f840015d8174bf4bb47d521990e203fa2c7479db17765c2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/33b56ab26f8800ab9b92d4cfc75e3036b253d5c48394fb70a30899a3d28b4714.jpg)



Fig. 31 Symétrie par rapport à une droite et symétrie par rapport à un point.


Une symétrie affine $s$ se décomposant sous la forme $s = s_v + c$ où $s_v$ est une symétrie vectorielle de $\mathbb{R}^n$ et $c$ une application constante de $\mathbb{R}^n$ dans $\mathbb{R}^n$ , les applications $s$ et $s_v$ ont mêmes dérivées partielles premières. Comme $s_v$ est une application linéaire de $\mathbb{R}^n$ dans $\mathbb{R}^n$ , la matrice jacobienne de l'application $s_v$ correspond à la matrice M représentant $s_v$ dans la base canonique de $\mathbb{R}^n$ . Par définition d'une symétrie vectorielle, on a $s_v \circ s_v = \mathrm{id}$ , ce qui matriciellement se traduit par $\mathbf{M}^2 = \mathbf{I}_n$ . On déduit des propriétés du déterminant $^{(50)}$ que 

$$
(\det (\mathrm{M})) ^ {2} = \det (\mathrm{M} ^ {2}) = \det (\mathrm{I} _ {n}) = 1.
$$

Par conséquent, le jacobien de $s_v$ est égal à 1 où $-1$ et comme $s$ et $s_v$ ont mêmes dérivées partielles premières, le jacobien de $s$ qui est égal à celui de $s_v$ est lui aussi égal à 1 où $-1$ . On en conclut que le jacobien d'une symétrie affine ou d'une symétrie vectorielle de $\mathbb{R}^n$ vaut 1 ou $-1$ . 

Considérons un sous-ensemble $X$ de $\mathbb{R}^{n}$ et une application $f$ continue de $X$ dans $\mathbb{R}$ et supposons qu'il existe une symétrie affine $s$ de $\mathbb{R}^{n}$ telle que les conditions suivantes soient satisfaites : 

- $s(X) = X$ et $f \circ s = f$ ; 

- il existe un sous-ensemble $X_1$ de $X$ tel que la famille $\{X_1, s(X_1)\}$ forme une partition $^{(51)}$ de $X$ . 

D'après la relation de Chasles $^{(52)}$ , on a 

$$
\int_ {X} f (x) \mathrm{d} x = \int_ {X _ {1}} f (x) \mathrm{d} x + \int_ {s (X _ {1})} f (x) \mathrm{d} x.\tag{2}
$$

Considérons le changement de variables $y = s(x)$ ; comme par hypothèse on a $f \circ s = f$ et que l'on a vu que le jacobien de $s$ vaut 1 ou -1, on obtient $^{(53)}$ 

$$
\int_ {s (X _ {1})} f (x) \mathrm{d} x = \int_ {X _ {1}} f (s (y)) | \mathcal {J} _ {s} (y) | \mathrm{d} y = \int_ {X _ {1}} f (y) \mathrm{d} y.
$$

On déduit alors de la relation (2) que 

$$
\int_ {X} f (x) \mathrm{d} x = 2 \int_ {X _ {1}} f (x) \mathrm{d} x.
$$

Sur le même principe, on établit que si $f$ est une application de $X$ dans $\mathbb{R}$ continue et qu'il existe une symétrie affine $s$ de $\mathbb{R}^{n}$ telle que 

- $s(X) = X$ et $f \circ s = -f$ ; 

- il existe un sous-ensemble $X_1$ de $X$ tel que la famille $\{X_1, s(X_1)\}$ forme une partition de $X$ , 

alors on a $\int_X f(x) \, \mathrm{d}x = 0$ . 

On a en définitive démontré la proposition suivante. 

PROPOSITION 12.10 Soient X un sous-ensemble de $\mathbb{R}^n$ et $f$ une application continue de $X$ dans $\mathbb{R}$ . On suppose qu'il existe une symétrie affine $s$ de $\mathbb{R}^n$ telle que $s(X) = X$ et qu'il existe un sous-ensemble $X_1$ de $X$ tel que la famille $\{X_1, s(X_1)\}$ forme une partition de $X$ .

- Si $f \circ s = f$ alors $\int_X f = 2 \int_{X_1} f$ .

- Si $f \circ s = -f$ alors $\int_X f = 0$ . 

Remarque Pour $n=1$ , on retrouve les résultats rappelés en préambule concernant l'intégration des fonctions paires ou impaires sur un intervalle centré en 0 en considérant $X=[-a,a]$ , $s:x\in\mathbb{R}\mapsto-x$ et $X_{1}=[0,a]$ dans la proposition 12.10. 

## Exemples

1. Calculons l'intégrale $I = \int_{X} f(x_1, x_2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ où $f: (x_1, x_2) \in X \mapsto |x_1| + |x_2|$ et $X = [-1, 1]^2$ . On peut dans un premier temps considérer la symétrie vectorielle d'axe $(O; \mathbf{e}_2)$ définie par $s_1: (x_1, x_2) \in \mathbb{R}^2 \mapsto (-x_1, x_2)$ . On vérifie que $s_1(X) = X$ , que $f \circ s_1 = f$ et que si $X_1 = [0, 1] \times [-1, 1]$ alors $\{X_1, s_1(X_1)\}$ est une partition de $X$ . On déduit de la proposition 12.10 que 

$$
I = \int_ {X} \left(| x _ {1} | + | x _ {2} |\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = 2 \int_ {X _ {1}} \left(| x _ {1} | + | x _ {2} |\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

Considérons à présent la symétrie vectorielle d'axe $(O; \mathbf{e}_1)$ définie par $s_2: (x_1, x_2) \in \mathbb{R}^2 \mapsto (x_1, -x_2)$ . On a $s_2(X_1) = X_1$ , $f \circ s_2 = f$ et si $X_2 = [0, 1] \times [0, 1]$ alors $\{X_2, s_2(X_2)\}$ est une partition de $X_1$ . On déduit de la proposition 12.10 que 

$$
\int_ {X _ {1}} \left(| x _ {1} | + | x _ {2} |\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = 2 \int_ {X _ {2}} \left(| x _ {1} | + | x _ {2} |\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2}
$$

et donc que $I = 4\int_{X_2}(|x_1| + |x_2|) \, \mathrm{d}x_1\mathrm{d}x_2$ . 

Pour $(x_{1}, x_{2}) \in X_{2}$ on a $|x_{1}| + |x_{2}| = x_{1} + x_{2}$ de sorte que 

$$
I = 4 \int_ {0} ^ {1} \left(\int_ {0} ^ {1} (x _ {1} + x _ {2}) \mathrm{d} x _ {1}\right) \mathrm{d} x _ {2} = 4 \int_ {0} ^ {1} \left(\frac {1}{2} + x _ {2}\right) \mathrm{d} x _ {2} = 4.
$$

2. Calculons le volume $V$ du domaine $D$ formé par l'intersection entre deux cylindres de même rayon $R$ et de même hauteur $H$ (où $H > 2R$ ) se coupant à mi-hauteur perpendiculairement à leur axe, voir la figure 32. Supposons que dans un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ les deux cylindres soient définis par 

$$
C _ {1} = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \text {et} x _ {3} \in [ - H, H ] \right\},
$$

$$
C _ {2} = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; x _ {1} ^ {2} + x _ {3} ^ {2} \leqslant R ^ {2} \text {et} x _ {2} \in [ - H, H ] \right\}.
$$

Le volume de D est obtenu en calculant la valeur de l'intégrale triple : 

$$
\int_ {D} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/10489659e8c16a1b65f1a06b97335812bc89ee1d6c0b85a9eec0d95e187f5cd9.jpg)



Fig. 32 Situation considérée : deux cylindres de même rayon et même hauteur s'intersectant perpendiculairement à mi-hauteur (à gauche) et représentation du domaine correspondant à l'intersection (à droite).


Compte tenu des symétries que possèdent les deux cylindres $C_{1}$ et $C_{2}$ par rapport aux plans d'équation $x_{1}=0$ , $x_{2}=0$ et $x_{3}=0$ , le volume de $D$ est égal à 8 fois le volume de la partie $D^{+}$ de $D$ situé dans la partie de l'espace $\mathbb{R}^{+}\times\mathbb{R}^{+}\times\mathbb{R}^{+}$ , i.e. 

$$
\begin{array}{r c l} D ^ {+} & = & \Big \{(x _ {1}, x _ {2}, x _ {3}) \in (\mathbb {R} ^ {+}) ^ {3}; (x _ {1}, x _ {2}, x _ {3}) \in C _ {1} \cap C _ {2} \Big \} \\ & = & \Big \{(x _ {1}, x _ {2}, x _ {3}) \in (\mathbb {R} ^ {+}) ^ {3}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \text {et} x _ {1} ^ {2} + x _ {3} ^ {2} \leqslant R ^ {2} \Big \}. \end{array}
$$

Afin de visualiser l'ensemble $D^{+}$ , montrons que son intersection avec un plan d'équation $x_{1} = c$ où $c \in ]0, R[$ est un carré. Les points à l'intersection de $D^{+}$ et du plan $x_{1} = c$ sont les points dont les coordonnées $(x_{1}, x_{2}, x_{3})$ vérifient 

$$
x _ {2} \geqslant 0, \quad x _ {3} \geqslant 0, \quad x _ {1} = c, \quad x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \text { et } x _ {1} ^ {2} + x _ {3} ^ {2} \leqslant R ^ {2}.
$$

On a donc $x_2^2 \leqslant R^2 - c^2$ et $x_3^2 \leqslant R^2 - c^2$ . Ces points appartiennent au carré $A_c = [0, \sqrt{R^2 - c^2}] \times [0, \sqrt{R^2 - c^2}]$ dans le plan d'équation $x_1 = c$ . L'ensemble $D^+$ est représenté figure 32. 

Pour intégrer sur l'ensemble $D^{+}$ , on peut intégrer par pile dans la direction $\mathbf{e}_{1}$ ; on a: 

$$
V = 8 \int_ {D ^ {+}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = 8 \int_ {0} ^ {R} \left(\int_ {A _ {c}} 1 \mathrm{d} x _ {2} \mathrm{d} x _ {3}\right) \mathrm{d} x _ {1}.
$$

L'intégrale $\int_{A_c} 1 \, \mathrm{d}x_2 \, \mathrm{d}x_3$ s'interprète comme l'aire du pavé $A_c = [0, \sqrt{R^2 - c^2}]^2$ et vaut donc $R^2 - c^2$ . On a par conséquent : 

$$
V = 8 \int_ {0} ^ {R} (R ^ {2} - x _ {1} ^ {2}) \mathrm{d} x _ {1} = 8 \left[ R ^ {2} x _ {1} - \frac {1}{3} x _ {1} ^ {3} \right] _ {0} ^ {R} = \frac {1 6}{3} R ^ {3}.
$$

Il est indispensable qu'à la fois la fonction à intégrer et l'ensemble sur lequel on intègre possèdent des propriétés de symétrie « compatibles » pour pouvoir les exploiter au niveau du calcul. Par exemple, la fonction $(x_{1}, x_{2}) \mapsto \text{sh}(x_{1}) \text{ch}(x_{2})$ et l'ensemble $X = [1, 2]^{2}$ possèdent des propriétés de symétrie, mais celles-ci ne sont pas compatibles entre elles et ne peuvent être exploitées lors du calcul de $\int_{X} \text{sh}(x_{1}) \text{ch}(x_{2}) \, dx_{1}dx_{2}$ . 

## 12.4 Intégrale multiple généralisée

Jusqu'à présent nous n'avons défini l'intégrale multiple que de fonctions $f$ bornées sur un ensemble borné $X$ de $\mathbb{R}^{n}$ . Comme cela a été fait pour l'intégrale simple $^{(54)}$ , on peut chercher à étendre la notion d'intégrale multiple : 

- à des fonctions bornées sur un ensemble $X$ non borné (par exemple lorsque $X = \mathbb{R}^{n}$ ); 

- à des fonctions $f$ non bornées sur un ensemble borné (par exemple lorsque $f:(x_{1},x_{2},x_{3})\in\mathbb{R}_{*}^{3}\mapsto(x_{1}^{2}+x_{2}^{2}+x_{3}^{2})^{-1/2}$ sur la boule $B(0,1)$ ). 

Dans le cas de l'intégrale simple, cette extension de la notion d'intégrale avait été réalisée par « passage à la limite » de l'intégrale considérée sur intervalle $[a, x]$ fermé et borné à un intervalle non fermé $[a, b[$ (cas de l'intégration d'une fonction non bornée en $b$ ) ou à un intervalle non borné $[a, +\infty[$ (cas de l'intégration sur un intervalle non borné). Une telle approche pour l'intégrale multiple est envisageable mais se révèle beaucoup plus compliquée; en particulier la notion de limite d'une suite d'ensembles dans $\mathbb{R}^n$ a besoin d'être précisée. 

Nous nous contenterons dans cette partie de donner, sans justification, quelques résultats permettant d'appréhender simplement le concept d'intégrale multiple généralisée $^{(55)}$ pour les besoins pratiques pouvant apparaître dans les applications. Signalons qu'un cadre théorique beaucoup mieux adapté pour traiter cette extension de la notion d'intégrale multiple est fourni par la théorie de l'intégrale de Lebesgue $^{(56)}$ . 

Afin de pouvoir considérer la notion de limite d'une suite d'ensembles de $\mathbb{R}^{n}$ , nous avons besoin d'introduire la définition suivante. 

DÉFINITION 12.9 Étant donné un ensemble $X$ de $\mathbb{R}^n$ , on appelle suite exhaustive de compacts de $X$ toute suite d'ensembles $(K_{\ell})_{\ell \in \mathbb{N}}$ vérifiant les conditions suivantes :  
- pour tout $\ell \in \mathbb{N}$ , l'ensemble $K_{\ell}$ est compact $^{(57)}$ ;  
- pour tout $\ell \in \mathbb{N}$ , l'ensemble $K_{\ell}$ en inclus dans $X$ ;  
- pour tout $\ell \in \mathbb{N}$ , $K_{\ell} \subset K_{\ell+1}$ (autrement dit la suite est croissante) ;  
- pour tout sous-ensemble compact $K$ de $X$ , il existe $\ell \in \mathbb{N}$ tel que $K \subset K_{\ell}$ . 

## Exemples

1. La suite $(K_{\ell})_{\ell}$ , où $K_{\ell} = \{(x_1, x_2) \in \mathbb{R}^2; x_1^2 + x_2^2 \leqslant \ell^2\}$ correspond au disque fermé de centre l'origine et de rayon $\ell$ dans le plan, constitue une suite exhaustive de compacts de $\mathbb{R}^2$ , voir la figure 33 (à gauche). En effet, pour tout $\ell \in \mathbb{N}$ , l'ensemble $K_{\ell}$ qui correspond à la boule fermée de centre 0 et de rayon $\ell$ pour la norme euclidienne, est un ensemble fermé et borné donc compact. Il est clair que pour tout $\ell \in \mathbb{N}$ on a $K_{\ell} \subset K_{\ell+1}$ . Enfin, si $K$ est un compact de $\mathbb{R}^2$ , $K$ est borné et d'après la définition 7.11 p. 382 il existe un réel strictement positif $r$ tel que $K \subset \overline{B}(0, r)$ ; on en déduit que $K \subset \overline{B}(0, \ell) = K_{\ell}$ pour $\ell = \mathrm{E}(r) + 1$ . Plus généralement, la suite $(K_{\ell})_{\ell}$ où $K_{\ell} = \{\mathbf{x} \in \mathbb{R}^n; \| \mathbf{x} \|_2 \leqslant \ell\}$ constitue une suite exhaustive de compacts de $\mathbb{R}^n$ . 

2. La suite $(K_{\ell})_{\ell}$ où $K_{\ell} = \{(x_1,x_2)\in \mathbb{R}^2; 1 / \ell^2\leqslant x_1^2 +x_2^2\leqslant R^2\}$ est la couronne centrée à l'origine de rayons $1 / \ell$ et $R$ (avec $R > 1$ ) est une suite exhaustive de compacts de $X = \{(x_{1},x_{2})\in \mathbb{R}^{2}; x_{1}^{2} + x_{2}^{2}\leqslant R^{2}\} = \overline{B} (0,R)$ , voir la figure 33 (à droite). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/bebd49f30338a4cd0aebaba7b175c53dc31e1872ae032351a815731875c24c2b.jpg)



Fig. 33 Suite exhaustive de compacts de $X = \mathbb{R}^2$ (à gauche) et suite exhaustive de compacts de $X = \overline{B}(0, R)$ (à droite).


3. Soit $U$ un ouvert borné de $\mathbb{R}^{2}$ ; on désigne par $d(\mathbf{x},\mathbb{C}U)$ la distance euclidienne d'un élément $\mathbf{x}$ de $U$ au complémentaire $^{(58)}$ de $U$ dans $\mathbb{R}^{2}$ . La suite $(K_{\ell})_{\ell}$ où 

$$
K _ {\ell} = \left\{\mathbf {x} = (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant \ell^ {2} \text {et} d (\mathbf {x}, \mathbb {R} ^ {n} \setminus U) \geqslant 1 / \ell \right\}
$$

est une suite exhaustive de compacts de $U$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/ea73f8e4d7d6777785f1af2efa42db6c9d3313a0fcabfaffee0ec6843801a94f.jpg)



Fig. 34 Suite exhaustive de compacts de l'ouvert borné U représenté en pointillés.


Plus généralement, si U désigne un ouvert borné de $R^{n}$ , la suite $(K_{\ell})_{\ell}$ où 

$$
K _ {\ell} = \left\{\mathbf {x} \in \mathbb {R} ^ {n}; \| \mathbf {x} \| _ {2} \leqslant \ell \text {   et   } d (\mathbf {x}, \complement U) \geqslant 1 / \ell \right\}
$$

est une suite exhaustive de compacts de $U$ . 

Remarque Si $(K_{\ell})_{\ell \in \mathbb{N}}$ est une suite exhaustive de compacts d'un ensemble $X$ de $\mathbb{R}^n$ alors $X = \bigcup_{\ell \in \mathbb{N}} K_{\ell}$ . 

Exercice 12.8 Montrer que la suite $(K_{\ell})_{\ell}$ , dont le terme général est $K_{\ell} = [-\ell, \ell] \times [-\ell, \ell]$ , constitue une suite exhaustive de compacts de $\mathbb{R}^2$ . 

Disposant de la notion de suite exhaustive de compacts, on peut définir la notion d'intégrale multiple généralisée de la manière suivante $^{(59)}$ . 

DÉFINITION 12.10 (Intégrale multiple généralisée convergente)
Soient X un ensemble de $\mathbb{R}^n$ et $f$ une application de $X$ dans $\mathbb{R}$ . On dit que $f$ admet une intégrale généralisée convergente sur $X$ s'il existe une suite exhaustive $(K_{\ell})_{\ell}$ de compacts de $X$ telle que:
- pour tout $\ell \in \mathbb{N}$ , $f$ est Riemann-intégrable sur le compact $K_{\ell}$ ;
- la suite numérique $(J_{\ell})_{\ell}$ de terme général $J_{\ell} = \int_{K_{\ell}} |f(x)| \, \mathrm{d}x$ est une suite convergente.
On appelle alors intégrale de $f$ sur $X$ le réel $\int_X f(x) \, \mathrm{d}x = \lim_{\ell \to +\infty} \int_{K_{\ell}} f(x) \, \mathrm{d}x.$ 

## Remarques

1. Si l'intégrale généralisée $\int_{X} f(x) \, \mathrm{d}x$ converge pour une suite exhaustive de compacts de $X$ alors on montre qu'elle converge pour toute suite exhaustive de compacts de $X$ . De plus, la valeur obtenue pour l'intégrale généralisée ne dépend pas de la suite exhaustive de compacts de $X$ utilisée. 

2. Reprenant la terminologie utilisée pour l'intégrale simple généralisée, si l'intégrale généralisée $\int_{X} f(x) \, \mathrm{d}x$ ne converge pas alors on dit qu'elle diverge. 

3. On notera que d'après la définition 12.10 la convergence de l'intégrale généralisée $\int_{X} f(x) \, \mathrm{d}x$ équivaut à la convergence de l'intégrale généralisée $\int_{X} |f(x)| \, \mathrm{d}x$ . Il n'existe donc pas de notion d'intégrale multiple semi-convergente contrairement au cas de l'intégrale simple $^{(60)}$ . 

## Exemples

1. Étudions l'intégrabilité sur $\mathbb{R}^2$ de $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto e^{-x_1^2 - x_2^2}$ . La suite $(K_\ell)_\ell$ , où $K_\ell = \{(x_1, x_2) \in \mathbb{R}^2; x_1^2 + x_2^2 \leqslant \ell^2\}$ est le disque centré à l'origine de rayon $\ell$ , constitue une suite exhaustive de compacts de $\mathbb{R}^2$ . Pour tout $\ell \in \mathbb{N}$ , le compact $K_\ell$ est de frontière négligeable $^{(61)}$ et l'application $f$ est continue et bornée sur $K_\ell$ ; l'application $f$ est donc Riemann-intégrable $^{(62)}$ sur $K_\ell$ . De plus, comme $f$ est positive on a 

$$
J _ {\ell} = \int_ {K _ {\ell}} | f (x) | \mathrm{d} x = \int_ {K _ {\ell}} f (x) \mathrm{d} x = \int_ {K _ {\ell}} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

En effectuant un changement de variables polaire, on obtient 

$$
J _ {\ell} = \int_ {0} ^ {2 \pi} \int_ {0} ^ {\ell} \mathrm{e} ^ {- r ^ {2}} r \mathrm{d} r \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \left[ - \frac {1}{2} \mathrm{e} ^ {- r ^ {2}} \right] _ {0} ^ {\ell} \mathrm{d} \theta = \pi (1 - \mathrm{e} ^ {- \ell^ {2}}).
$$

Comme $\lim_{\ell \to +\infty} J_{\ell} = \pi$ , on en déduit que l'intégrale généralisée $\int_{\mathbb{R}^2} f(x) \, \mathrm{d}x$ converge. De plus, comme $\int_{K_{\ell}} f(x) \, \mathrm{d}x = J_{\ell}$ on a $\int_{\mathbb{R}^2} \mathrm{e}^{-x_1^2 - x_2^2} \, \mathrm{d}x_1 \, \mathrm{d}x_2 = \pi$ . 

2. Considérons à nouveau l'intégrale généralisée $\int_{\mathbb{R}^2}\mathrm{e}^{-x_1^2 - x_2^2}\mathrm{d}x_1\mathrm{d}x_2$ et la suite exhaustive $(K_{\ell})_{\ell}$ de compacts de $\mathbb{R}^2$ de terme général $K_{\ell} = [-\ell ,\ell ]^{2}$ . Comme l'intégrale généralisée converge, on a d'après le calcul effectué à l'exercice précédent 

$$
\pi = \int_ {\mathbb {R} ^ {2}} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \lim _ {\ell \rightarrow + \infty} \int_ {K _ {\ell}} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

Or 

$$
\begin{array}{r l} & {\int_ {K _ {\ell}} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {- \ell} ^ {\ell} \int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- x _ {1} ^ {2}} \left(\int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- x _ {2} ^ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1}} \\ & {\qquad = \left(\int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- x _ {2} ^ {2}} \mathrm{d} x _ {2}\right) \left(\int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- x _ {1} ^ {2}} \mathrm{d} x _ {1}\right) = \left(\int_ {- \ell} ^ {\ell} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t\right) ^ {2}} \end{array}
$$

et par conséquent 

$$
\lim _ {\ell \rightarrow + \infty} \int_ {K _ {\ell}} \mathrm{e} ^ {- x _ {1} ^ {2} - x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \left(\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t\right) ^ {2}.
$$

On en déduit que 

$$
\boxed {\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t = \sqrt {\pi}.}
$$

En effectuant le changement de variables $s = t\sqrt{2}$ , on obtient que 

$$
\boxed {\frac {1}{\sqrt {2 \pi}} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- s ^ {2} / 2} \mathrm{d} s = 1.}
$$

Cette relation joue un rôle important en théorie des probabilités où l'application $x \in \mathbb{R} \mapsto e^{-x^2/2}$ est la densité de probabilité de la loi normale centrée réduite (encore appelée loi gaussienne). 

3. Étudions l'intégrabilité sur $X = \{(x_1, x_2) \in \mathbb{R}^2; 0 < x_2^2 + x_2^2 \leqslant 1\}$ de l'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto (x_1^2 + x_2^2)^{-\frac{1}{2}}$ . La suite $(K_\ell)_\ell$ de terme général $K_\ell = \{(x_1, x_2) \in \mathbb{R}^2; 1/\ell^2 \leqslant x_1^2 + x_2^2 \leqslant 1\}$ constitue une suite exhaustive de compacts de $X$ . Pour tout $\ell \in \mathbb{N}$ , le compact $K_\ell$ est de frontière négligeable $^{(63)}$ et l'application $f$ est continue et bornée sur $K_\ell$ ; l'application $f$ est donc Riemann-intégrable $^{(64)}$ sur $K_\ell$ . De plus, comme $f$ est positive on a 

$$
J _ {\ell} = \int_ {K _ {\ell}} | f (x) | \mathrm{d} x = \int_ {K _ {\ell}} f (x) \mathrm{d} x = \int_ {K _ {\ell}} (x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {- \frac {1}{2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

En effectuant un changement de variables polaire, on obtient 

$$
J _ {\ell} = \int_ {0} ^ {2 \pi} \int_ {1 / \ell} \frac {1}{r} r \mathrm{d} r \mathrm{d} \theta = 2 \pi \left(1 - \frac {1}{\ell}\right).
$$

Comme $\lim_{\ell \to +\infty} J_\ell = 2\pi$ , on en déduit que l'intégrale généralisée $\int_X f(x) \, \mathrm{d}x$ converge. De plus, comme $\int_{K_\ell} f(x) \, \mathrm{d}x = J_\ell$ on a $\int_X (x_1^2 + x_2^2)^{-\frac{1}{2}} \, \mathrm{d}x_1 \, \mathrm{d}x_2 = 2\pi$ . 4. Étudions l'intégrabilité sur $X = \{(x_1, x_2) \in \mathbb{R}^2; 0 < x_2^2 + x_2^2 \leqslant 1\}$ de l'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto 1 / (x_1^2 + x_2^2)$ . La suite $(K_\ell)_\ell$ de terme général $K_\ell = \{(x_1, x_2) \in \mathbb{R}^2; 1 / \ell^2 \leqslant x_1^2 + x_2^2 \leqslant 1\}$ constitue une suite exhaustive de compacts de $X$ . Pour tout $\ell \in \mathbb{N}$ , le compact $K_\ell$ est de frontière négligeable et l'application $f$ est continue et bornée sur $K_\ell$ ; l'application $f$ est donc Riemann-intégrable sur $K_\ell$ . De plus, comme $f$ est positive on a 

$$
J _ {\ell} = \int_ {K _ {\ell}} | f (x) | \mathrm{d} x = \int_ {K _ {\ell}} f (x) \mathrm{d} x = \int_ {K _ {\ell}} \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) ^ {- 1} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

En effectuant un changement de variables polaire, on obtient 

$$
J _ {\ell} = \int_ {0} ^ {2 \pi} \int_ {1 / \ell} ^ {1} \frac {1}{r ^ {2}} r \mathrm{d} r \mathrm{d} \theta = 2 \pi \int_ {1 / \ell} ^ {1} \frac {1}{r} \mathrm{d} r = 2 \pi [ \ln (r) ] _ {1 / \ell} ^ {1} = 2 \pi \ln (\ell).
$$

Comme $\lim_{\ell \to +\infty} J_\ell = +\infty$ , on en déduit que l'intégrale généralisée $\int_X 1/(x_1^2 + x_2^2) \, \mathrm{d}x_1 \, \mathrm{d}x_2$ diverge. 

## 12.5 Exercices de synthèse

## Exercice 12.9 Second théorème de Guldin $^{(65)}$

1 - Dans l'espace muni d'un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ , on considère un tore $T$ engendré par la rotation autour de l'axe $(O; \mathbf{e}_3)$ d'un disque $D = \{(0, x_2, x_3) \in \mathbb{R}^3 ; (x_2 - a)^2 + x_3^2 \leqslant R^2\}$ de centre $(0, a, 0)$ et de rayon $R$ avec $0 < R < a$ . 

a) En considérant un changement de variables en coordonnées cylindriques, montrer que le volume $V$ du tore $T$ est égal à $2\pi \int_{\Delta} r \, \mathrm{d}r \, \mathrm{d}z$ où $\Delta = \{(r,z) \in \mathbb{R}^2; (r - a)^2 + z^2 \leqslant R^2\}$ . 

b) Calculer le volume du tore T. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/3dfa16b9151e571db3a4d8ece8501ee4b2f9164a3615ba4d7d0d9c67e1b9b451.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/d8ae2c94123e9601ad7d1d3cc7dc2e47449cea22d1ba61b50483ba71fc3f5f28.jpg)



Fig. 35 Un tore (à gauche); solide engendré par la rotation du domaine $\Delta$ autour de l'axe ( $O; e_3$ ) (à droite).


2 - Dans l'espace muni d'un repère orthonormé direct $(O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ , on considère un domaine $\Delta$ situé dans le demi-plan $\{(x_1, x_2, x_3) \in \mathbb{R}^3 ; x_1 = 0, x_2 > 0\}$ . On désigne par $A$ l'aire du domaine $\Delta$ et par $G$ le centre d'inertie $^{(66)}$ de $\Delta$ . Montrer que le volume du solide de révolution $\Omega$ engendré par la rotation de $\Delta$ autour de l'axe $(O; \mathbf{e}_3)$ est égal à $^{(67)} 2\pi Ad$ où $d$ désigne la distance du point $G$ à la droite $(O; \mathbf{e}_3)$ . 

## Exercice 12.10 Moments d'inertie d'un balai

1 - Déterminer $^{(68)}$ les moments d'inertie d'une boule de $R^{3}$ de rayon $\widetilde{R}$ et de densité volumique de masse constante $\rho$ par rapport aux trois axes du repère canonique de $R^{3}$ . 

Considérons un balai tel celui représenté cicontre formé d'un manche en bois de hauteur H, de rayon R et de densité volumique de masse constante $\rho = 380 \, kg \cdot m^{-3}$ (cette densité correspond à du bois de peuplier) et d'une brosse du même bois ayant la forme d'un parallélépipède rectangle de longueur L, de largeur $\ell$ et de hauteur h. On introduit un repère orthonormé direct $(O; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ dont l'origine O est le point de contact entre l'axe de symétrie du manche avec la brosse, le vecteur $e_{3}$ étant orienté vers le haut selon l'axe du balai. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/fbcd9ba31664040ac56474eb5a316d7bbcfbe7ba3e9f10b1b36e603dd445c139.jpg)


Désignons par $\Omega$ le domaine de l'espace correspondant à ce balai, par 

$$
\Omega_ {1} = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; 0 \leqslant x _ {3} \leqslant H \text {et} 0 \leqslant x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant R ^ {2} \right\}
$$

celui correspondant au manche du balai et par 

$$
\Omega_ {2} = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; - L \leqslant x _ {1} \leqslant L, - \ell \leqslant x _ {2} \leqslant \ell , - h \leqslant x _ {3} \leqslant 0 \right\}
$$

celui correspondant à la brosse (on omet de prendre en considération les poils du balai). 

2 - Calculer le moment d'inertie $J_{\Delta_1}$ du balai par rapport à l'axe $\Delta_1$ coïncidant avec l'axe de symétrie du manche. 

3 - Calculer le moment d'inertie $J_{\Delta_2}$ du balai par rapport à un axe $\Delta_2$ horizontal, coupant le manche du balai perpendiculairement à celui-ci à mi-hauteur. 

4 - On suppose que le balai à les dimensions suivantes : 

$$
H = 1. 5 \mathrm{m}, \quad R = 2 \mathrm{cm}, \quad L = 2 0 \mathrm{cm}, \quad \ell = 6 \mathrm{cm} \quad \text {et} \quad h = 3 \mathrm{cm}.
$$

Déterminer les valeurs approchées de $J_{\Delta_1}$ et $J_{\Delta_2}$ . Pour quel rayon $\widetilde{R}$ le moment d'inertie de la boule de $\mathbb{R}^3$ de rayon $\widetilde{R}$ et de densité 380 kg·m $^{-3}$ par rapport à un axe du repère canonique de $\mathbb{R}^3$ est-il égal à $J_{\Delta_1}$ ? à $J_{\Delta_2}$ ? 

## 12.6 Solutions des exercices

## SOLUTION DE L'EXERCICE 12.1

D'après la définition 12.4, l'intégrale de $\psi_{n}$ sur le pavé $[0,1]\times[0,1]$ vaut 

$$
\int_ {[ 0, 1 ] ^ {2}} \psi_ {n} = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} m (C _ {i j}) \frac {i - 1}{n} \times \frac {j - 1}{n}.
$$

Étant donné que la mesure de toutes les cellules $C_{ij}$ est identique et vaut $1/n^{2}$ , on obtient : 

$$
\begin{array}{r l} & {\int_ {[ 0, 1 ] ^ {2}} \psi_ {n} = \frac {1}{n ^ {4}} \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} (i - 1) (j - 1) = \frac {1}{n ^ {4}} \left(\sum_ {k = 0} ^ {n - 1} k\right) \left(\sum_ {\ell = 0} ^ {n - 1} \ell\right)} \\ & {\qquad = \frac {1}{n ^ {4}} \frac {(n - 1) n}{2} \frac {(n - 1) n}{2} = \frac {(n - 1) ^ {2}}{4 n ^ {2}}} \end{array}
$$

car $\sum_{i=1}^{n-1} i = \frac{1}{2} n (n-1)$ . 

## SOLUTION DE L'EXERCICE 12.2

L'application $f$ est continue sur $P$ et d'après le théorème de Fubini, on a 

$$
\begin{array}{r c l} I & = & \int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {0} ^ {1} \left(\int_ {0} ^ {1} \sqrt {x _ {1} ^ {2} + x _ {2}} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} \\ & = & \int_ {0} ^ {1} \left[ \frac {2}{3} (x _ {1} ^ {2} + x _ {2}) ^ {\frac {3}{2}} \right] _ {0} ^ {1} \mathrm{d} x _ {1} = \frac {2}{3} \int_ {0} ^ {1} ((x _ {1} ^ {2} + 1) ^ {\frac {3}{2}} - x _ {1} ^ {3}) \mathrm{d} x _ {1} \\ & = & - \frac {1}{6} + \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {\frac {3}{2}} \mathrm{d} x _ {1}. \end{array}
$$

On a choisi d'intégrer d'abord relativement à la variable $x_2$ car la primitive de la fonction $x_2 \mapsto \sqrt{x_1^2 + x_2}$ est facilement accessible alors que celle de la fonction $x_1 \mapsto \sqrt{x_1^2 + x_2}$ ne l'est pas. 

Pour calculer l'intégrale simple $\int_0^1 (x_1^2 + 1)^{\frac{3}{2}} \, \mathrm{d}x_1$ plusieurs méthodes sont envisageables. En intégrant une première fois par partie, on obtient 

$$
J = \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {\frac {3}{2}} \mathrm{d} x _ {1} = \left[ x _ {1} (x _ {1} ^ {2} + 1) ^ {\frac {3}{2}} \right] _ {0} ^ {1} - 3 \int_ {0} ^ {1} x _ {1} ^ {2} (x _ {1} ^ {2} + 1) ^ {\frac {1}{2}} \mathrm{d} x _ {1} = 2 ^ {\frac {3}{2}} - 3 K
$$

où, en écrivant $x_{1}^{2}=(x_{1}^{2}+1)-1$ , 

$$
K = \int_ {0} ^ {1} x _ {1} ^ {2} (x _ {1} ^ {2} + 1) ^ {\frac {1}{2}} \mathrm{d} x _ {1} = \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {\frac {3}{2}} \mathrm{d} x _ {1} - \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {\frac {1}{2}} \mathrm{d} x _ {1}.
$$

On a $K = J - L$ où $L = \int_{0}^{1}(x_{1}^{2} + 1)^{\frac{1}{2}}\mathrm{d}x_{1}$ . En intégrant une seconde fois par partie, on obtient 

$$
L = \left[ x _ {1} (x _ {1} ^ {2} + 1) ^ {\frac {1}{2}} \right] _ {0} ^ {1} - \int_ {0} ^ {1} x _ {1} ^ {2} (x _ {1} ^ {2} + 1) ^ {- \frac {1}{2}} \mathrm{d} x _ {1} = \sqrt {2} - M,
$$

où, en écrivant $x_{1}^{2} = (x_{1}^{2} + 1) - 1$ , 

$$
\begin{array}{r c l} M & = & \int_ {0} ^ {1} x _ {1} ^ {2} (x _ {1} ^ {2} + 1) ^ {- \frac {1}{2}} \mathrm{d} x _ {1} = \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {\frac {1}{2}} \mathrm{d} x _ {1} - \int_ {0} ^ {1} (x _ {1} ^ {2} + 1) ^ {- \frac {1}{2}} \mathrm{d} x _ {1} \\ & = & L - \left[ \operatorname{argsh} (x _ {1}) \right] _ {0} ^ {1} = L - \operatorname{argsh} (1). \end{array}
$$

On a donc $M = L - \operatorname{argsh}(1)$ et $L = \sqrt{2} - M$ ; en résolvant ce système linéaire de deux équations à deux inconnues, on établit que $L = \frac{1}{\sqrt{2}} + \frac{1}{2} \operatorname{argsh}(1)$ . Par ailleurs, on a $K = J - L$ et $J = 2^{\frac{3}{2}} - 3K$ ce qui nous donne $4J = 2^{\frac{3}{2}} + 3L$ donc $J = \frac{7}{4\sqrt{2}} + \frac{3}{8} \operatorname{argsh}(1)$ . On en conclut que 

$$
I = \int_ {\mathrm{P}} f (x _ {1}, x _ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = - \frac {1}{6} + \frac {7}{4 \sqrt {2}} + \frac {3}{8} \operatorname{argsh} (1).
$$

Signalons qu'une autre méthode de calcul de l'intégrale $J = \int_0^1 (x_1^2 + 1)^{\frac{3}{2}} \, \mathrm{d}x_1$ consiste à effectuer le changement de variables $x_1 = \operatorname{sh}(t)$ . 

## SOLUTION DE L'EXERCICE 12.3

On peut écrire l'ensemble X sous la forme 

$$
X = \left\{\left(x _ {1}, x _ {2}\right) \in \mathbb {R} ^ {2}; a _ {1} \leqslant x _ {1} \leqslant b _ {1} \quad \text { et } \quad g _ {2} (x _ {1}) \leqslant x _ {2} \leqslant h _ {2} (x _ {1}) \right\}
$$

où $a_1 = -R$ , $a_2 = R$ , $g_2 : x_1 \mapsto -\sqrt{R^2 - x_1^2}$ et $h_2 : x_1 \mapsto \sqrt{R^2 - x_1^2}$ . En intégrant par pile, l'intégrale double $I = \int_X 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'écrit 

$$
I = \int_ {- R} ^ {R} \left(\int_ {- \sqrt {R ^ {2} - x _ {1} ^ {2}}} ^ {\sqrt {R ^ {2} - x _ {1} ^ {2}}} 1 \mathrm{d} x _ {2}\right) \mathrm{d} x _ {1} = \int_ {- R} ^ {R} 2 \sqrt {R ^ {2} - x _ {1} ^ {2}} \mathrm{d} x _ {1}.
$$

Considérons le changement de variables défini par l'application de classe $\mathcal{C}^1$ $\varphi : \theta \in] - \pi, \pi[\mapsto R\sin(\theta)$ . On a $\varphi'(\theta) = R\cos(\theta)$ et 

$$
\sqrt {R ^ {2} - \varphi (\theta) ^ {2}} = R \sqrt {1 - \sin (\theta)} = R \sqrt {\cos^ {2} (\theta)} = R | \cos (\theta) |.
$$

La formule de changement de variables pour l'intégrale simple $^{(69)}$ permet d'écrire 

$$
\begin{array}{l} I = 2 \int_ {- R} ^ {R} \sqrt {R ^ {2} - x _ {1} ^ {2}} \mathrm{d} x _ {1} = 2 \int_ {\varphi (- \frac {\pi}{2})} ^ {\varphi (- \frac {\pi}{2})} \sqrt {R ^ {2} - x _ {1} ^ {2}} \mathrm{d} x _ {1} \\ = 2 \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \sqrt {R ^ {2} - \varphi (\theta) ^ {2}} \varphi^ {\prime} (\theta) \mathrm{d} \theta = 2 \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} R ^ {2} | \cos (\theta) | \cos (\theta) \mathrm{d} \theta . \end{array}
$$

Comme la fonction cosinus est positive sur $[- \frac{\pi}{2}, \frac{\pi}{2}]$ , on a 

$$
| \cos (\theta) | \cos (\theta) = \cos (\theta) ^ {2} = \frac {1}{2} (\cos (2 \theta) + 1)
$$

et comme la fonction cosinus est $2\pi$ -périodique, d'intégrale nulle sur une période, on obtient 

$$
I = R ^ {2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} (\cos (2 \theta) + 1) \mathrm{d} \theta = R ^ {2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \mathrm{d} \theta = \pi R ^ {2}.
$$

## SOLUTION DE L'EXERCICE 12.4

1 - Le volume $V$ de la calotte sphérique $X$ est obtenu en calculant l'intégrale triple $V = \int_{X} 1 \, \mathrm{d}x_{1} \, \mathrm{d}x_{2} \, \mathrm{d}x_{3}$ . Utilisons une intégration par tranche pour calculer $V$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/2bb7916162582dce7242ce896ac52a8f6acec78004299229404959aeca9644bc.jpg)



Fig. 36 Illustration de l'intégration par tranche.


L'ensemble $X$ est décrit par tranche de la manière suivante : 

$$
X = \left\{\left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3}; R - H \leqslant x _ {3} \leqslant R \text {et} \left(x _ {1}, x _ {2}\right) \in \Delta_ {x _ {3}} \right\}
$$

où $\Delta_{x_3}$ est le sous-ensemble de $\mathbb{R}^2$ correspondant au disque de centre (0,0) et dont le rayon $\rho$ , déterminé en utilisant le théorème de Pythagore, vaut $\rho = \sqrt{R^2 - x_3^2}$ . 

En utilisant une intégration par tranche, on obtient 

$$
V = \int_ {X} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {R - H} ^ {R} \left(\int_ {\Delta_ {x _ {3}}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2}\right) \mathrm{d} x _ {3}.
$$

L'intégrale double $\int_{\Delta_{x_3}} 1 \, \mathrm{d}x_1 \, \mathrm{d}x_2$ s'interprète comme l'aire du disque $\Delta_{x_3}$ ; elle est donc égale à $\pi \rho^2$ . On en déduit que 

$$
\begin{array}{r c l} {V} & {=} & {\pi \int_ {R - H} ^ {R} \left(R ^ {2} - x _ {3} ^ {2}\right) \mathrm{d} x _ {3} = \pi \int_ {R - H} ^ {R} R ^ {2} \mathrm{d} x _ {3} - \pi \left[ \frac 13 x _ {3} ^ {3} \right] _ {R - H} ^ {R}} \\ & {=} & {\pi R ^ {2} H - \frac {\pi}{3} \left(R ^ {3} - (R - H) ^ {3}\right) = \frac {\pi}{3} H ^ {2} (3 R - H).} \end{array}
$$

2 - La canette X est composée d'un cylindre $X_{1}$ auquel on retranche la calotte $X_{2}$ . La relation de Chasles permet d'écrire 

$$
V = \int_ {X} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {X _ {1}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} - \int_ {X _ {2}} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = V _ {1} - V _ {2}
$$

où $V_{1}$ désigne le volume du cylindre et $V_{2}$ celui de la calotte. En reprenant les notations de l'exemple traité p. 888, on a $V_{1} = \pi R^{2}H$ et $V_{2} = \frac{1}{3}\pi h^{2}(3\rho - h)$ où $\rho = \frac{R^{2} + h^{2}}{2h}$ . On obtient 

$$
V = \pi R ^ {2} H - \frac {1}{3} \pi h ^ {2} \left(3 \frac {R ^ {2} + h ^ {2}}{2 h} - h\right) = \frac {\pi}{6} \left(3 R ^ {2} (2 H - h) - h ^ {3}\right)
$$

ce qui correspond au résultat obtenu p. 888 en effectuant une intégration par pile. 

## SOLUTION DE L'EXERCICE 12.5

Le volume d'une sphère de rayon $R$ étant égal à $\frac{4}{3}\pi R^3$ , celui de la louche vaut $\frac{2}{3}\pi R^3$ . Il s'agit donc de déterminer la hauteur $H$ de liquide devant être dans la louche pour que le volume du liquide soit égal à $\frac{1}{3}\pi R^3$ . 

Dans un premier temps, nous avons à déterminer le volume d'une calotte sphérique de rayon $R$ et de hauteur $H$ avec $H \in ]0, R[$ puis nous aurons à déterminer pour quelle valeur de $H$ on a $V = \frac{1}{3}\pi R^3$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/c6a2fc9c8bd0b0b3cd5df03d4d2716d0361d6c6cd12b73977aff893f5e2e0f85.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/9f0e9a0ec9935fca4b84a6afc2765953c245cb0cb064bf59ec54fe582896c562.jpg)



Fig. 37 Illustration de la situation étudiée.


Le volume $V$ d'une calotte sphérique de rayon $R$ et de hauteur $H$ avec $H \in]0, R[$ a été calculé à l'exercice 12.4. On a $V = \frac{\pi}{3} H^2(3R - H)$ . Il reste à déterminer la valeur de $H$ pour que $V = \frac{1}{3}\pi R^3$ , autrement dit à résoudre l'équation suivante d'inconnue $H$ : 

$$
\frac {\pi}{3} H ^ {2} (3 R - H) = \frac {\pi}{3} R ^ {3}
$$

En posant t = R/H, résoudre l'équation précédente revient à trouver les solutions t > 1 de l'équation $t^{3} - 3t + 1 = 0$ . 

L'étude de la fonction $t \mapsto t^{3} - 3t + 1$ permet d'établir qu'il existe une unique solution à cette équation supérieure à 1. Vérifions que cette solution est bien $t_{0} = 2\cos(2\pi/9)$ . On peut remarquer que $0 < 2\pi/9 < 3\pi/9 = \pi/3$ ; comme la fonction cosinus est décroissante sur $[0, \pi]$ , on a $\cos(2\pi/9) > \cos(\pi/3) = 1/2$ donc $t_{0} > 1$ . 

D'après les formules d'Euler, on a $t_0 = \mathrm{e}^{\mathrm{i}2\pi / 9} + \mathrm{e}^{-\mathrm{i}2\pi / 9}$ donc en utilisant la formule du binôme de Newton, on obtient 

$$
\begin{array}{r c l} t _ {0} ^ {3} & = & \left(\mathrm{e} ^ {\mathrm{i} 2 \pi / 9} + \mathrm{e} ^ {- \mathrm{i} 2 \pi / 9}\right) ^ {3} = \mathrm{e} ^ {\mathrm{i} 2 \pi / 3} + 3 \mathrm{e} ^ {\mathrm{i} 4 \pi / 9} \mathrm{e} ^ {- \mathrm{i} 2 \pi / 9} + 3 \mathrm{e} ^ {\mathrm{i} 2 \pi / 9} \mathrm{e} ^ {- \mathrm{i} 4 \pi / 9} \mathrm{e} ^ {- \mathrm{i} 2 \pi / 3} \\ & = & \mathrm{e} ^ {\mathrm{i} 2 \pi / 3} + 3 \mathrm{e} ^ {\mathrm{i} 2 \pi / 9} + 3 \mathrm{e} ^ {- \mathrm{i} 2 \pi / 9} + \mathrm{e} ^ {- \mathrm{i} 2 \pi / 3}. \end{array}
$$

On en déduit que 

$$
t _ {0} ^ {3} - 3 t _ {0} = \mathrm{e} ^ {\mathrm{i} 2 \pi / 3} + \mathrm{e} ^ {- \mathrm{i} 2 \pi / 3} = 2 \cos (2 \pi / 3) = 1.
$$

Le réel $t_{0} = 2 \cos(2\pi/9)$ est donc bien l'unique solution supérieure à 1 de l'équation $t^{3} - 3t + 1 = 0$ . On en conclut que pour que la louche soit à moitié pleine, elle doit être remplie à une hauteur 

$$
H = \frac {R}{t _ {0}} \approx 0, 6 5 3 R.
$$

Il faut donc que la louche soit approximativement remplie aux 2/3 de sa hauteur pour qu'elle soit à moitié pleine de liquide. 

## SOLUTION DE L'EXERCICE 12.6

1 - Considérons la fonction $\varphi : (r, \theta) \mapsto (r \cos(\theta), r \sin(\theta))$ de changement de variables polaire sur l'ouvert $U = \{(r, \theta) \in \mathbb{R}^2 ; r \in]0, R[\text{ et } \theta \in]0, 2\pi[\}$ . L'application $\varphi$ réalise un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $\varphi(U)$ et l'adhérence de $\varphi(U)$ est $D$ . On a donc 

$$
\begin{array}{r c l} \int_ {D} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} & = & \int_ {0} ^ {R} \int_ {0} ^ {2 \pi} \sqrt {(r \cos (\theta)) ^ {2} + (r \cos (\theta)) ^ {2}} r \mathrm{d} \theta \mathrm{d} r \\ & = & \int_ {0} ^ {R} \int_ {0} ^ {2 \pi} r ^ {2} \mathrm{d} \theta \mathrm{d} r = \int_ {0} ^ {R} r ^ {2} \left(\int_ {0} ^ {2 \pi} 1 \mathrm{d} \theta\right) \mathrm{d} r \\ & = & \int_ {0} ^ {R} 2 \pi r ^ {2} \mathrm{d} r = \left[ \frac {2}{3} \pi r ^ {3} \right] _ {0} ^ {R} = \frac {2}{3} \pi R ^ {3}. \end{array}
$$

2 - Commençons par visualiser l'ensemble $D$ . Pour $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ , l'inéquation $x_{1}^{2} + x_{2}^{2} \geqslant 2x_{2}$ se réécrit $x_{1}^{2} + (x_{2} - 1)^{2} \geqslant 1$ ; géométriquement il s'agit de l'extérieur du disque fermé de centre $(0, 1)$ et de rayon 1. Par ailleurs, l'inéquation $x_{1}^{2} + x_{2}^{2} \leqslant 1$ décrit le disque fermé de centre $(0, 0)$ et de rayon 1. On en déduit que l'ensemble $D$ correspond géométriquement à l'intersection des demi-plans $x_{1} \geqslant 0$ et $x_{2} \geqslant 0$ , du disque de centre $(0, 0)$ et de rayon 1 et de l'extérieur du disque de centre $(0, 1)$ et de rayon 1. Cet ensemble est représenté en hachuré sur la figure 38. Les coordonnées $(x_{1}, x_{2})$ du point $Q$ intersection des deux cercles dans $\mathbb{R}^{+} \times \mathbb{R}^{+}$ s'obtiennent en considérant simultanément les équations des deux cercles et en résolvant le système 

$$
\left\{ \begin{array}{r c l} x _ {1} ^ {2} + x _ {2} ^ {2} & = & 2 x _ {2} \\ x _ {1} ^ {2} + x _ {2} ^ {2} & = & 1 \end{array} \right..
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/122c0e7338dbe53919b26405c7e8cb3a5a000a70eb87f0df737280d0a5de2761.jpg)



Fig. 38 Représentation graphique de l'ensemble D.


On obtient facilement que $x_{2} = 1/2$ , ce qui implique ensuite que $x_{1}^{2} = 3/4$ et par conséquent que $x_{1} = \sqrt{3}/2$ . 

Pour appliquer la formule de changement de variables polaire, il faut déterminer un ouvert U de $R^{+} \times R$ tel que la fonction 

$$
\varphi : (r, \theta) \in \mathbb {R} ^ {+} \times \mathbb {R} \longmapsto (r \cos (\theta), r \sin (\theta))
$$

soit une bijection de U dans $\varphi(U)$ et que l'adhérence de $\varphi(U)$ soit D. 

Remarquons que si $(x_{1}, x_{2}) = \varphi(r, \theta)$ alors $x_{1}^{2} + x_{2}^{2} \leqslant 1$ équivaut à $r \leqslant 1$ et $x_{1}^{2} + x_{2}^{2} \geqslant 2x_{2}$ équivaut à $r \geqslant 2\sin(\theta)$ . Par ailleurs, le point $Q$ a pour coordonnées cartésiennes ( $\sqrt{3}/2, 1/2$ ) ce qui implique qu'en polaire ses coordonnées sont $r = 1$ et $\theta = \frac{\pi}{6}$ . On en déduit que $D = \varphi(\Delta)$ où 

$$
\Delta = \left\{(r, \theta) \in [ 0, 1 ] \times [ 0, \pi / 6 ]; r \geqslant 2 \sin (\theta) \right\}
$$

ce qui nous amène à prendre ouvert U l'ensemble suivant : 

$$
U = \left\{(r, \theta) \in ] 0, 1 [ \times ] 0, \pi / 6 [; r > 2 \sin (\theta) \right\}.
$$

D'après la formule de changement de variables, on obtient : 

$$
\begin{array}{r c l} I & = & \int_ {D} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {\varphi (U)} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {U} r ^ {2} \mathrm{d} \theta \mathrm{d} r \\ & = & \int_ {0} ^ {\frac {\pi}{6}} \left(\int_ {2 \sin (\theta)} ^ {1} r ^ {2} \mathrm{d} r\right) \mathrm{d} \theta = \int_ {0} ^ {\pi / 6} \left[ \frac {1}{3} r ^ {3} \right] _ {2 \sin (\theta)} ^ {1} \mathrm{d} \theta \\ & = & \int_ {0} ^ {\pi / 6} \frac {1}{3} (1 - 8 \sin^ {3} (\theta)) \mathrm{d} \theta = \frac {1}{1 8} \pi - \frac {8}{3} \int_ {0} ^ {\pi / 6} \sin^ {3} (\theta) \mathrm{d} \theta . \end{array}
$$

Or 

$$
\begin{array}{r c l} \int_ {0} ^ {\pi / 6} \sin^ {3} (\theta) \mathrm{d} \theta & = & \int_ {0} ^ {\pi / 6} \sin (\theta) (1 - \cos^ {2} (\theta)) \mathrm{d} \theta \\ & = & \int_ {0} ^ {\pi / 6} \sin (\theta) \mathrm{d} \theta - \int_ {0} ^ {\pi / 6} \cos^ {2} (\theta) \sin (\theta) \mathrm{d} \theta \\ & = & \left[ - \cos (\theta) \right] _ {0} ^ {\pi / 6} + \left[ \frac {1}{3} \cos^ {3} (\theta) \right] _ {0} ^ {\pi / 6} = - \frac {3 \sqrt {3}}{8} + \frac {2}{3}. \end{array}
$$

Finalement, on obtient 

$$
\int_ {D} \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \sqrt {3} + \frac {\pi}{1 8} - \frac {1 6}{9}.
$$

SOLUTION DE L'EXERCICE 12.7 

1 - L'application $\varphi : (y_1, y_2, y_3) \mapsto (ay_1, by_2, cy_3) \in \mathbb{R}^3$ est une application de classe $\mathcal{C}^1$ dont le jacobien vaut 

$$
\left| \begin{array}{c c c} \frac {\partial \varphi_ {1}}{\partial y _ {1}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {1}}{\partial y _ {2}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {1}}{\partial y _ {3}} (y _ {1}, y _ {2}, y _ {3}) \\ \frac {\partial \varphi_ {2}}{\partial y _ {1}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {2}}{\partial y _ {2}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {2}}{\partial y _ {3}} (y _ {1}, y _ {2}, y _ {3}) \\ \frac {\partial \varphi_ {3}}{\partial y _ {1}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {3}}{\partial y _ {2}} (y _ {1}, y _ {2}, y _ {3}) & \frac {\partial \varphi_ {3}}{\partial y _ {3}} (y _ {1}, y _ {2}, y _ {3}) \end{array} \right| = \left| \begin{array}{c c c} a & 0 & 0 \\ 0 & b & 0 \\ 0 & 0 & c \end{array} \right| = a b c.
$$

On notera que ce jacobien est constant et non nul. Par ailleurs, l'ellipsoïde 

$$
E = \left\{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}; \frac {x _ {1} ^ {2}}{a ^ {2}} + \frac {x _ {2} ^ {2}}{b ^ {2}} + \frac {x _ {3} ^ {2}}{c ^ {2}} <   1 \right\}
$$

est l'image par $\varphi$ de la boule $B = \left\{(y_1, y_2, y_3) \in \mathbb{R}^3; y_1^2 + y_2^2 + y_3^2 < 1\right\}$ . On déduit du théorème d'inversion locale que $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de $B$ dans $E$ et en utilisant la formule de changement de variables, on obtient 

$$
\operatorname{Volume} (E) = \int_ {E} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {B} | a b c | \mathrm{d} y _ {1} \mathrm{d} y _ {2} \mathrm{d} y _ {3} = a b c \operatorname{Volume} (B).
$$

Comme on sait que le volume de la boule B de rayon 1 vaut $\frac{4}{3}\pi$ , on en déduit que le volume délimité par l'ellipsoïde vaut $\frac{4}{3}\pi abc$ . 

2 - La masse $M$ de l'ellipsoïde est donnée par $M = \int_{E} \rho(x_1, x_2, x_3) \, \mathrm{d}x_1 \, \mathrm{d}x_2 \, \mathrm{d}x_3$ . En utilisant le changement de variables défini par $\varphi$ , on obtient 

$$
M = \int_ {B} \rho (\varphi (y _ {1}, y _ {2}, y _ {3})) a b c \mathrm{d} y _ {1} \mathrm{d} y _ {2} \mathrm{d} y _ {3} = a b c \int_ {B} (y _ {1} ^ {2} + y _ {2} ^ {2} + y _ {3} ^ {2}) \mathrm{d} y _ {1} \mathrm{d} y _ {2} \mathrm{d} y _ {3}.
$$

Pour calculer cette intégrale, utilisons un changement de variables en coordonnées sphériques. On obtient 

$$
\begin{array}{r c l} {M} & {=} & {a b c \int_ {0} ^ {1} \int_ {0} ^ {2 \pi} \int_ {0} ^ {\pi} r ^ {2} r \sin (\phi) \mathrm{d} r \mathrm{d} \theta \mathrm{d} \phi = 2 \pi a b c \int_ {0} ^ {1} \int_ {0} ^ {\pi} r ^ {3} \sin (\phi) \mathrm{d} r \mathrm{d} \phi} \\ & {=} & {2 \pi a b c \int_ {0} ^ {1} r ^ {3} \left[ - \cos (\phi) \right] _ {0} ^ {\pi} \mathrm{d} r = 4 \pi a b c \int_ {0} ^ {1} r ^ {3} \mathrm{d} r = \pi a b c.} \end{array}
$$

La masse de l'ellipsoïde vaut donc πabc unités de masse. 

## SOLUTION DE L'EXERCICE 12.8

Pour tout $\ell\in\mathbb{N}$ , l'ensemble $K_{\ell}$ est la boule fermée de centre 0 et de rayon $\ell$ dans $\mathbb{R}^{2}$ pour la norme de la convergence uniforme $\|\cdot\|_{\infty}$ ; c'est donc un ensemble fermé et borné, autrement dit un ensemble compact d'après le théorème 7.7 p. 415. Il est clair que pour tout $\ell\in\mathbb{N}$ on a $K_{\ell}\subset K_{\ell+1}$ . Si $K$ désigne un compact de $\mathbb{R}^{2}$ , $K$ est borné et d'après la définition 7.11 p. 382, il existe un réel strictement positif $r$ tel que $K\subset\overline{B}(0,r)$ ; on en déduit que $K\subset\overline{B}(0,\ell)=K_{\ell}$ pour $\ell=\mathrm{E}(r)+1$ . 

Notons que le fait que sur $R^{2}$ toutes les normes sont équivalentes (voir le théorème 7.2 p. 367) laisse la possibilité de faire le choix de la norme pour laquelle le raisonnement est le plus simple. En l'occurrence, ici la norme de la convergence uniforme est mieux adaptée que la norme euclidienne pour le raisonnement. 

Plus généralement, on montre sur le même principe que la suite $(K_{\ell})_{\ell}$ où $K_{\ell} = [-\ell, \ell]^{n}$ constitue une suite exhaustive de compacts de $R^{n}$ . 

## SOLUTION DE L'EXERCICE 12.9

1 - a) Le volume $V$ du tore $T$ est donné par $V = \int_{T} 1 \, \mathrm{d}x$ . Puisque le tore $T$ est engendré par la rotation autour de l'axe $(O; \mathbf{e}_{3})$ du disque $D$ de centre $(0, a, 0)$ et de rayon $R$ avec $0 < R < a$ , dans la base des coordonnées cylindriques $(r, \theta, z)$ le tore $T$ est décrit par l'ensemble $\{(r, \theta, z) \in \mathbb{R}^{3} ; \theta \in [0, 2\pi]$ et $(r, z) \in \Delta\}$ où $\Delta = \{(r, z) \in \mathbb{R}^{2} ; (r - a)^{2} + z^{2} \leqslant R^{2}\}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/d41427bf3ea2680673e9c1593c019f87669256b67db092a6c0904b76142a3915.jpg)



Fig. 39 Obtention d'un tore par rotation d'un disque autour d'un axe.


Considérons le changement de variables cylindrique défini par l'application $\varphi : (r, \theta, z) \in U \mapsto (r \cos(\theta), r \sin(\theta), z)$ où 

$$
U = \left\{(r, \theta , z) \in \mathbb {R} ^ {3}; \theta \in ] 0, 2 \pi [ \text { et } (r - a) ^ {2} + z ^ {2} <   R ^ {2} \right\}.
$$

L'application $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $\varphi(U)$ et on a $\overline{\varphi(U)} = T$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/c8827e1ab47a6f4592cf4bc0d4be50d4305639b115e6e104eccc4cbf531c9df5.jpg)



Fig. 40 Représentation en coupe du tore T dans les plans d'équation $x_{3}=0$ (à gauche) et $\theta=0$ (à droite).


La formule de changement de variables indique que 

$$
\begin{array}{r c l} {V} & {=} & {\int_ {T} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {\varphi (U)} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} r \mathrm{d} r \mathrm{d} \theta \mathrm{d} z} \\ & {=} & {\int_ {\Delta} \left(\int_ {0} ^ {2 \pi} r \mathrm{d} \theta\right) \mathrm{d} r \mathrm{d} z = 2 \pi \int_ {\Delta} r \mathrm{d} r \mathrm{d} z.} \end{array}
$$

b) Pour obtenir la valeur du volume $V$ , il convient de calculer l'intégrale double $I = \int_{\Delta} r \, dr dz$ où $\Delta = \{(r,z) \in \mathbb{R}^2 ; (r - a)^2 + z^2 \leqslant R^2\}$ est le disque de centre $(a,0)$ et de rayon $R$ du plan, voir la figure 40. Considérons le changement de variables $\varphi : (u,v) \in \Delta_0 \mapsto (u + a,v) \in \Delta$ où $\Delta_0$ désigne le disque ouvert de rayon $R$ centré à l'origine. L'application $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de $\Delta_0$ sur l'intérieur de $\Delta$ et la formule de changement de variables indique que 

$$
I = \int_ {\Delta} r \mathrm{d} r \mathrm{d} z = \int_ {\varphi (\Delta_ {0})} r \mathrm{d} r \mathrm{d} z = \int_ {\Delta_ {0}} (u + a) \mathrm{d} u \mathrm{d} v = \int_ {\Delta_ {0}} u \mathrm{d} u \mathrm{d} v + a \int_ {\Delta_ {0}} \mathrm{d} u \mathrm{d} v.
$$

On obtient rapidement les valeurs des deux intégrales du membre de droite en remarquant que l'intégrale $\int_{\Delta_0} \mathrm{d}u \, \mathrm{d}v$ s'interprète comme l'aire du disque $\Delta_0$ (qui vaut $\pi R^2$ ) et que l'intégrale $\frac{1}{2\pi R^2} \int_{\Delta_0} u \, \mathrm{d}u \, \mathrm{d}v$ s'interprète comme ${}^{(70)}$ l'absuisse du centre d'inertie du disque $\Delta_0$ supposé homogène (l'intégrale est donc nulle car le centre d'inertie de $\Delta_0$ est l'origine pour des raisons de symétrie). On en déduit que $I = \pi R^2 a$ et par conséquent que $V = 2\pi^2 R^2 a$ . 

On peut également calculer ces intégrales en effectuant un changement de variables polaire. On a $^{(71)}$ 

$$
\int_ {\Delta_ {0}} u \mathrm{d} u \mathrm{d} v = \int_ {0} ^ {R} \left(\int_ {0} ^ {2 \pi} \rho^ {2} \cos (\alpha) \mathrm{d} \alpha\right) \mathrm{d} \rho = \int_ {0} ^ {R} \rho^ {2} \left(\int_ {0} ^ {2 \pi} \cos (\alpha) \mathrm{d} \alpha\right) \mathrm{d} \rho = 0
$$

car $\int_0^{2\pi}\cos (\alpha)\mathrm{d}\alpha = 0$ . De même, 

$$
\int_ {\Delta_ {0}} \mathrm{d} u \mathrm{d} v = \int_ {0} ^ {R} \left(\int_ {0} ^ {2 \pi} \rho \mathrm{d} \alpha\right) \mathrm{d} \rho = 2 \pi \int_ {0} ^ {R} \rho \mathrm{d} \rho = \pi R ^ {2}.
$$

2 - Pour établir le second théorème de Guldin, reprenons le raisonnement effectué pour calculer le volume du tore. Le volume du solide de révolution $\Omega$ engendré par la rotation de l'ensemble $\Delta$ autour de l'axe ( $O; \mathbf{e}_3$ ) est égal à $V = \int_{\Omega} 1 \, \mathrm{d}x$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/9a7c3c9545ef3d59cc2a24879ed2c035de512a918bd1b7f43cfbac6e2fce0bd9.jpg)



Fig. 41 Représentation du domaine $\Delta$ .


Considérons le changement de variables cylindrique défini par l'application $\varphi : (r, \theta, z) \in U \mapsto (r \cos(\theta), r \sin(\theta), z)$ où 

$$
U = \left\{(r, \theta , z) \in \mathbb {R} ^ {3}; \theta \in ] 0, 2 \pi [ \text { et } (r, z) \in \Delta \right\}.
$$

L'application $\varphi$ est un $\mathcal{C}^1$ -difféomorphisme de $U$ sur $\varphi(U)$ avec $\overline{\varphi(U)} = \Omega$ et la formule de changement de variables indique que 

$$
\begin{array}{r c l} {V} & {=} & {\int_ {\Omega} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {\varphi (U)} 1 \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \int_ {U} r \mathrm{d} r \mathrm{d} \theta \mathrm{d} z} \\ & {=} & {\int_ {\Delta} \left(\int_ {0} ^ {2 \pi} r \mathrm{d} \theta\right) \mathrm{d} r \mathrm{d} z = 2 \pi \int_ {\Delta} r \mathrm{d} r \mathrm{d} z.} \end{array}
$$

En désignant par $A$ l'aire du domaine $\Delta$ , l'intégrale $\frac{1}{A} \int_{\Delta} r \, dr dz = \frac{1}{A} \int_{\Delta} x_2 \, dx_2 dx_3$ s'interprète comme $^{(72)}$ l'ordonnée $x_2^G$ du centre d'inertie $G$ du domaine $\Delta$ supposé homogène. On a donc $V = 2\pi A x_2^G$ et dans le plan $x_1 = 0$ , le réel $x_2^G$ correspond bien à la distance $d$ du point $G$ à la droite $(O; e_3)$ , voir la figure 42. 

## SOLUTION DE L'EXERCICE 12.10

1 - Puisque la densité volumique de masse de la boule est supposée constante, le moment d'inertie de la boule par rapport à l'axe (O; $e_{1}$ ) est donné par 

$$
J _ {1} = \rho \int_ {B (0, \widetilde {R})} d (\mathbf {x}) ^ {2} \mathrm{d} x.
$$

où $d(\mathbf{x})$ désigne la distance d'un point $\mathbf{x}$ de la boule de coordonnées $(x_{1}, x_{2}, x_{3})$ à l'axe $(O; \mathbf{e}_{1})$ et vaut $\sqrt{x_{2}^{2} + x_{3}^{2}}$ . On a donc 

$$
J _ {1} = \rho \int_ {B (0, \widetilde {R})} \left(x _ {2} ^ {2} + x _ {3} ^ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

De même, les moments d'inertie de la boule par rapport aux axes $(O; \mathbf{e}_{2})$ et $(O; \mathbf{e}_{3})$ sont donnés par 

$$
J _ {2} = \rho \int_ {B (0, \widetilde {R})} \left(x _ {1} ^ {2} + x _ {3} ^ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}, J _ {3} = \rho \int_ {B (0, \widetilde {R})} \left(x _ {1} ^ {2} + x _ {2} ^ {2}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

Pour des raisons de symétrie, les moments d'inertie d'une boule de $\mathbb{R}^{3}$ de rayon $\widetilde{R}$ et de densité constante $\rho$ par rapport aux trois axes sont égaux : $J_{1}=J_{2}=J_{3}$ . Le calcul des moments d'inertie est facilité si on remarque que cette égalité entraîne que 

$$
J _ {1} = \frac {1}{3} (J _ {1} + J _ {2} + J _ {3}) = \frac {2 \rho}{3} \int_ {B (0, \tilde {R})} (x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}.
$$

En effectuant un changement de variables sphérique, on obtient 

$$
\begin{array}{r} J _ {1} = \frac {2 \rho}{3} \int_ {0} ^ {\widetilde {R}} \int_ {0} ^ {\pi} \int_ {0} ^ {2 \pi} r ^ {4} \sin (\phi) \mathrm{d} \theta \mathrm{d} \phi \mathrm{d} r = \frac {4 \pi \rho}{3} \int_ {0} ^ {\widetilde {R}} \int_ {0} ^ {2 \pi} r ^ {4} \sin (\phi) \mathrm{d} \phi \mathrm{d} r \\ = \frac {8 \pi \rho}{3} \int_ {0} ^ {\widetilde {R}} r ^ {4} \mathrm{d} r = \frac {8 \pi \rho \widetilde {R} ^ {5}}{1 5}. \end{array}
$$

2 - Compte tenu de la relation de Chasles, le moment d'inertie du balai par rapport à l'axe $\Delta_{1}$ coïncidant avec l'axe de symétrie du manche est : 

$$
J _ {\Delta_ {1}} = \int_ {\Omega} \rho d (\mathbf {x}, \Delta_ {1}) ^ {2} \mathrm{d} x = \rho \int_ {\Omega_ {1}} d (\mathbf {x}, \Delta_ {1}) ^ {2} \mathrm{d} x + \rho \int_ {\Omega_ {2}} d (\mathbf {x}, \Delta_ {1}) ^ {2} \mathrm{d} x.
$$

La distance d'un point x du balai de coordonnées $(x_{1}, x_{2}, x_{3})$ à l'axe $\Delta_{1}$ est $d(\mathbf{x}, \Delta_{1}) = \sqrt{x_{1}^{2} + x_{2}^{2}}$ . On a donc 

et 

$$
\begin{array}{l} {J _ {1 1} = \int_ {\Omega_ {1}} d (\mathbf {x}, \Delta_ {1}) ^ {2} \mathrm{d} x = \int_ {\Omega_ {1}} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}} \\ {\qquad = \int_ {0} ^ {H} \int_ {0} ^ {2 \pi} \int_ {0} ^ {R} r ^ {3} \mathrm{d} r \mathrm{d} \theta \mathrm{d} x _ {3} = 2 \pi H \int_ {0} ^ {R} r ^ {3} \mathrm{d} r = \frac {\pi}{2} R ^ {4} H} \\ {J _ {1 2} = \int_ {\Omega_ {2}} d (\mathbf {x}, \Delta_ {1}) ^ {2} \mathrm{d} x = \int_ {\Omega_ {2}} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}} \\ {\qquad = \int_ {- h} ^ {0} \int_ {0} ^ {L} \int_ {0} ^ {\ell} (x _ {1} ^ {2} + x _ {2} ^ {2}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3} = \frac {1}{3} L \ell h (\ell^ {2} + L ^ {2}).} \end{array}
$$

On en déduit que le moment d'inertie du balai par rapport à l'axe $\Delta_{1}$ vaut 

$$
J _ {\Delta_ {1}} = \frac {\pi}{2} R ^ {4} H \rho + \frac {1}{3} L \ell h (\ell^ {2} + L ^ {2}) \rho .
$$

3 - Le moment d'inertie du balai par rapport à un axe $\Delta_{2}$ horizontal, coupant le manche du balai perpendiculairement à celui-ci à mi hauteur, est : 

$$
J _ {\Delta_ {2}} = \int_ {\Omega} \rho d (\mathbf {x}, \Delta_ {2}) ^ {2} \mathrm{d} x = \rho \int_ {\Omega_ {1}} d (\mathbf {x}, \Delta_ {2}) ^ {2} \mathrm{d} x + \rho \int_ {\Omega_ {2}} d (\mathbf {x}, \Delta_ {2}) ^ {2} \mathrm{d} x.
$$

La distance d'un point x du manche du balai de coordonnées $(x_{1}, x_{2}, x_{3})$ à l'axe $\Delta_{2}$ est $d(\mathbf{x}, \Delta_{1}) = \sqrt{x_{1}^{2} + (x_{3} - H/2)^{2}}$ . On a donc 

$$
J _ {2 1} = \int_ {\Omega_ {1}} d (\mathbf {x}, \Delta_ {2}) ^ {2} \mathrm{d} x = \int_ {\Omega_ {1}} x _ {1} ^ {2} + (x _ {3} - \frac {H}{2}) ^ {2} \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}
$$

En utilisant un changement de variables cylindrique, on obtient 

$$
\begin{array}{l} J _ {2 1} = \int_ {0} ^ {H} \int_ {0} ^ {2 \pi} \int_ {0} ^ {R} (r ^ {2} (\cos (\theta)) ^ {2} + (x _ {3} - \frac {H}{2}) ^ {2}) r \mathrm{d} r \mathrm{d} \theta \mathrm{d} x _ {3} \\ = H \int_ {0} ^ {2 \pi} \int_ {0} ^ {R} r ^ {3} (\cos (\theta)) ^ {2} \mathrm{d} r \mathrm{d} \theta + 2 \pi \int_ {0} ^ {H} \int_ {0} ^ {R} r (x _ {3} - \frac {H}{2}) ^ {2} \mathrm{d} r \mathrm{d} x _ {3} \\ = H \left(\int_ {0} ^ {2 \pi} (\cos (\theta)) ^ {2} \mathrm{d} \theta\right) \left(\int_ {0} ^ {R} r ^ {3} \mathrm{d} r\right) + 2 \pi \left(\int_ {0} ^ {H} (x _ {3} - \frac {H}{2}) ^ {2} \mathrm{d} x _ {3}\right) \left(\int_ {0} ^ {R} r \mathrm{d} r\right) \\ = \frac {\pi H R ^ {4}}{4} + \frac {\pi H ^ {3} R ^ {2}}{1 2}. \end{array}
$$

On calcule la contribution de la brosse du balai : 

$$
\begin{array}{r c l} {J _ {2 2}} & {=} & {\int_ {\Omega_ {2}} d (\mathbf {x}, \Delta_ {2}) ^ {2} \mathrm{d} x = \int_ {\Omega_ {2}} x _ {1} ^ {2} + (\frac {1}{2} H - x _ {3}) ^ {2} \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}} \\ & {=} & {\int_ {- h} ^ {0} \int_ {0} ^ {L} \int_ {0} ^ {\ell} x _ {1} ^ {2} \mathrm{d} x _ {1} \cdot \mathrm{d} x _ {2} \mathrm{d} x _ {3} + \int_ {- h} ^ {0} \int_ {0} ^ {L} \int_ {0} ^ {\ell} (\frac {1}{2} H - x _ {3}) ^ {2} \mathrm{d} x _ {1} \mathrm{d} x _ {2} \mathrm{d} x _ {3}} \\ & {=} & {\frac {1}{3} \ell^ {3} h L + L \ell \Big [ - \frac {1}{3} (\frac {1}{2} H - x _ {3}) ^ {3} \Big ] _ {- h} ^ {0} = \frac {1}{3} \ell L \left(h \ell^ {2} + (h + \frac {1}{2} H) ^ {3} - \frac {h ^ {3}}{8}\right)} \end{array}
$$

On en déduit que le moment d'inertie du balai par rapport à l'axe $\Delta_{2}$ vaut 

$$
J _ {\Delta_ {2}} = \frac {\pi H R ^ {4} \rho}{4} + \frac {\pi H ^ {3} R ^ {2} \rho}{1 2} + \frac {1}{3} \ell L \left(h \ell^ {2} + (h + \frac {1}{2} H) ^ {3} - \frac {h ^ {3}}{8}\right) \rho .
$$

4 - En utilisant les valeurs numériques données dans l'énoncé, on obtient 

$$
J _ {\Delta_ {1}} \approx 0. 0 0 2 1 3 1 4 \quad \text { et } \quad J _ {\Delta_ {2}} \approx 0. 8 5 5 8 5 2 8.
$$

Le moment d'inertie de la boule de rayon $\widetilde{R}$ et de densité 380 kg. m $^{-3}$ par rapport à un axe du repère ( $O; \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ ) est égal à $J_{\Delta_1}$ si 

$$
\frac {8 \pi \rho \widetilde {R} ^ {5}}{1 5} = \frac {\pi}{2} R ^ {4} H \rho + \frac {1}{3} L \ell h (\ell^ {2} + L ^ {2}) \rho ,
$$

autrement dit, si 

$$
\widetilde {R} ^ {5} = \frac {1 5}{8 \pi} \left(\frac {\pi}{2} R ^ {4} H + \frac {1}{3} L \ell h (\ell^ {2} + L ^ {2})\right)
$$

Numériquement, on obtient $\widetilde{R} \approx 8.03$ cm. 

De même, le moment d'inertie de là boule de $\mathbb{R}^{3}$ de rayon $\widetilde{R}$ et de densité $380\mathrm{kg}\cdot \mathrm{m}^{-3}$ par rapport à un axe du repère $(O;\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)$ est égal à $J_{\Delta_2}$ si 

$$
\frac {8 \pi \rho \widetilde {R} ^ {5}}{1 5} = \frac {\pi H R ^ {4} \rho}{4} + \frac {\pi H ^ {3} R ^ {2} \rho}{1 2} + \frac {1}{3} \ell L \left(h \ell^ {2} + (h + \frac {1}{2} H) ^ {3} - \frac {h ^ {3}}{8}\right) \rho ,
$$

autrement dit, si 

$$
\widetilde {R} ^ {5} = \frac {1 5}{8 \pi} \left(\frac {\pi H R ^ {4}}{4} + \frac {\pi H ^ {3} R ^ {2}}{1 2} + \frac {1}{3} \ell L \left(h \ell^ {2} + (h + \frac {1}{2} H) ^ {3} - \frac {h ^ {3}}{8}\right)\right).
$$

Numériquement, on obtient $\widetilde{R} \approx 26.65$ cm. 

# Intégration sur des courbes et des surfaces

Savoir calculer la longueur d'une courbe, l'aire d'une surface ou le volume d'un objet a toujours été au cœur des préoccupations des mathématiciens : depuis les travaux d'Archimède sur le calcul des aires et des volumes cherchant une approximation du nombre $\pi$ , jusqu'aux travaux actuels comme la résolution de la conjecture de Poincaré $^{(1)}$ qui valut la médaille Fields à Grigori Perelman $^{(2)}$ en 2003. 

Nous avons depuis quelques chapitres mis en place tous les outils mathématiques permettant de définir correctement les notions d'intégrale le long d'une courbe et d'intégrale sur une surface qui sont le cœur de ce chapitre et qui, dans le cas où la fonction intégrée est la fonction constante égale à 1, fournissent le moyen de déterminer la longueur d'une courbe ou l'aire d'une surface. Dans la dernière partie de ce chapitre, nous montrerons brièvement que l'idée de calculer la longueur d'une courbe (ensemble à un paramètre) ou l'aire d'une surface (ensemble à deux paramètres) peut être définie de manière générale sur des ensembles à n paramètres. Nous évoquerons alors un résultat essentiel du calcul intégral : le théorème de Stokes, dont les corollaires les plus simples portent les noms de formule de Green et de formule d'Ostrogradski. 

## 13.1 Intégrale curviligne

Nous considérons dans cette partie l'espace euclidien $\mathbb{R}^{n}$ ( $n \in \mathbb{N}^{*}$ ) muni du produit scalaire canonique $^{(3)}$ défini par 

$$
\forall (\mathbf {x}, \mathbf {y}) \in \mathbb {R} ^ {n} \times \mathbb {R} ^ {n} \quad \mathbf {x} \cdot \mathbf {y} = \sum_ {i = 1} ^ {n} x _ {i} y _ {i},
$$

où $(x_{1},\ldots ,x_{n})$ et $(y_{1},\ldots ,y_{n})$ désignent les composantes de $\mathbf{x}$ et $\mathbf{y}$ dans la base canonique de $\mathbb{R}^n$ . On note $\| \mathbf{x}\|$ la norme euclidienne d'un vecteur $\mathbf{x}\in \mathbb{R}^n$ . 

## 13.1.1 Intégrer le long d'une courbe

On se donne une application $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{n}$ continue (une telle application est qualifiée de champ de vecteurs sur $U$ ) et une courbe paramétrée $^{(4)}$ $C$ de classe $\mathcal{C}^{1}$ de $\mathbb{R}^{n}$ dont un paramétrage est $\varphi \in \mathcal{C}^{1}([a,b],U)$ . En chaque point $M = \varphi(t)$ de la courbe paramétrée $C$ , on dispose du vecteur $f(\varphi(t)) \in \mathbb{R}^{n}$ correspondant à la valeur prise par l'application $f$ en $M \in U$ et du vecteur $\varphi'(t) \in \mathbb{R}^{n}$ correspondant au vecteur tangent à la courbe paramétrée $C$ au point $M$ . On peut ainsi définir l'application 

$$
\xi : t \in [ a, b ] \longmapsto f (\varphi (t)) \cdot \varphi^ {\prime} (t) \in \mathbb {R}
$$

qui à une valeur du paramètre $t$ associe le produit scalaire des deux vecteurs $f(\varphi(t))$ et $\varphi'(t)$ . D'après les hypothèses, l'application $\xi$ de $[a,b]$ dans $\mathbb{R}$ est continue et par conséquent $^{(5)}$ Riemann-intégrable sur $[a,b]$ . On appelle intégrale de $f$ le long de la courbe $C$ l'intégrale $\int_{a}^{b}\xi(t)\,\mathrm{d}t$ , ce qui conduit à poser la définition suivante. 

DÉFINITION 13.1 Soient $f$ une application continue sur un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^n$ et $C$ une courbe paramétrée dont un paramétrage est $\varphi \in \mathcal{C}^1([a,b],U)$ . On appelle intégrale curviligne de $f$ le long de $C$ et on note $\int_{C} f \cdot \mathrm{d}\mathbf{x}$ le réel défini par 

$$
\int_ {C} f \cdot \mathrm{d} {\bf x} = \int_ {a} ^ {b} f (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t.
$$

La notion d'intégrale curviligne est utilisée par exemple pour définir le travail d'une force s'exerçant sur un objet qui se déplace le long d'une trajectoire dans l'espace. En physique, la quantité dx peut être interprétée comme un déplacement infinitésimal et le travail d'une force f le long d'une courbe C est donné par 

$$
W = \int_ {C} f \cdot \mathrm{d} \mathbf {x}.
$$

- Ainsi, si la force $f$ est parallèle au déplacement dx et orientée dans le sens du déplacement alors le travail $W$ fourni par la force est positif : du point de vue physique, la force a augmenté l'énergie cinétique du système, celui-ci se déplace donc plus rapidement. On appelle une telle force, une force motrice. 

- Si la force $f$ est parallèle au déplacement dx mais orientée dans le sens opposé au déplacement alors le travail $W$ fourni par la force est négatif : du point de vue physique, la force a diminué l'énergie cinétique du système, celui-ci se déplace donc plus lentement. On appelle une telle force, une force résistante. 

- Si la force $f$ est perpendiculaire au déplacement dx, le travail $W$ de la force est nul; la force n'a pas modifié l'énergie cinétique du système. 

Remarque L'intégrale curviligne $\int_{C} f \cdot dx$ est dans certains contextes appelée la circulation du champ de vecteurs $f$ le long de la courbe $C$ . 

La notation $\int_{C} f \cdot \mathrm{d}\mathbf{x}$ introduite dans la définition 13.1 peut sembler porter à confusion car elle ne fait pas apparaître explicitement la dépendance de cette quantité par rapport au paramétrage $\varphi$ choisi pour la courbe. La proposition suivante permet de lever cette confusion. 

PROPOSITION 13.1 Soient $f$ une application continue sur un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^n$ et $C$ une courbe paramétrée de classe $C^1$ contenue dans $U$ . La valeur de l'intégrale curviligne $\int_C f \cdot \mathrm{d}\mathbf{x}$ est invariante par changement de paramétrage $\mathcal{O}^1$ -équivalent $^{(6)}$ de la courbe $C$ . 

Démonstration Soient $\varphi\in\mathcal{C}^{1}([a,b],U)$ et $\psi\in\mathcal{C}^{1}([c,d],U)$ deux paramétrages $\mathcal{O}^{1}$ -équivalents de la courbe paramétrée $C$ . D'après la définition 11.8, il existe une application $\theta$ de $[a,b]$ vers $[c,d]$ , de classe $\mathcal{C}^{1}$ , strictement croissante et qui vérifie $\varphi=\psi\circ\theta$ . Pour tout $t\in[a,b]$ , on obtient en utilisant la formule de dérivation de la composée de fonctions: $\varphi'(t)=\psi'(\theta(t))\theta'(t)$ . En utilisant la formule du changement de variable pour une intégrale $^{(7)}$ , on obtient : 

$$
\begin{array}{r l} \int_ {c} ^ {d} f (\psi (s)) \cdot \psi^ {\prime} (s) \mathrm{d} s & = \int_ {\theta (a)} ^ {\theta (b)} f (\psi (s)) \cdot \psi^ {\prime} (s) \mathrm{d} s \\ & = \int_ {a} ^ {b} f (\psi (\theta (t))) \cdot \psi^ {\prime} (\theta (t)) \theta^ {\prime} (t) \mathrm{d} t = \int_ {a} ^ {b} f (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t. \end{array}
$$

Autrement dit, la valeur de l'intégrale curviligne $\int_{C} f \cdot \mathrm{d}\mathbf{x}$ est la même que l'on choisisse le paramétrage $\varphi$ ou le paramétrage $\psi$ . 

## Remarques

1. Si on dispose d'un paramétrage $C^{1}$ -équivalent mais non $O^{1}$ -équivalent alors ${}^{(8)}$ la valeur de l'intégrale curviligne change de signe. Géométriquement, cela signifie que si la courbe est parcourue dans le sens inverse, alors le signe de l'intégrale curviligne est modifié. 

2. Pour l'instant dx est à prendre comme une notation; on verra par la suite quel sens mathématique on peut lui donner. 

## Exemples

1. Soient $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto(x_{1}x_{2},x_{1}+x_{2})$ et $C$ le segment de droite joignant les points $A=(0,1)$ et $B=(1,1)$ , orienté de $A$ vers $B$ . Un paramétrage de $C$ est $^{(9)}$ 

$$
\varphi : t \in [ 0, 1 ] \longmapsto (t, 1) \in \mathbb {R} ^ {2}.
$$

Pour $t \in [0,1]$ on a $\varphi'(t) = (1,0)$ et $f(\varphi(t)) = (t,1+t)$ donc $f(\varphi(t)) \cdot \varphi'(t) = t$ et on en déduit que 

$$
\int_ {C} \boldsymbol {f} \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {1} t \mathrm{d} t = \frac {1}{2}.
$$

2. Considérons à nouveau l'application $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto(x_{1}x_{2},x_{1}+x_{2})$ et calculons l'intégrale curviligne de $f$ le long du segment de droite $C'$ joignant les points $B=(1,1)$ et $A=(0,1)$ , orienté de $B$ vers $A$ . Un paramétrage de $C'$ est 

$$
\varphi : t \in [ 0, 1 ] \longmapsto (1 - t, 1) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [0,1]$ on a $\varphi'(t) = (-1,0)$ et $f(\varphi(t)) = (1 - t,2 - t)$ et par conséquent $f(\varphi(t)) \cdot \varphi'(t) = t - 1$ . On en déduit que 

$$
\int_ {C ^ {\prime}} f \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {1} (t - 1) \mathrm{d} t = - \frac {1}{2}.
$$

On illustre par ce calcul la remarque indiquant que si on dispose d'un paramétrage $\mathcal{C}^{1}$ -équivalent mais non $\mathcal{O}^{1}$ -équivalent, c'est-à-dire si l'on change l'orientation de la courbe, alors la valeur de l'intégrale change de signe. 

3. Dans l'exemple précédent, le segment de droite $C'$ joignant les points $B = (1, 1)$ et $A = (0, 1)$ admet également pour paramétrage 

$$
\varphi : t \in [ - 1, 0 ] \longmapsto (- t, 1) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [-1,0]$ on a $\varphi'(t) = (-1,0)$ et $f(\varphi(t)) = (-t,1 - t)$ de sorte que $f(\varphi(t)) \cdot \varphi'(t) = t$ et 

$$
\int_ {C ^ {\prime}} f \cdot \mathrm{d} \mathbf {x} = \int_ {- 1} ^ {0} t \mathrm{d} t = - \frac {1}{2}.
$$

On illustre avec cet exemple la proposition 13.1 : la valeur de l'intégrale curviligne est invariante par changement de paramétrage. 

4. Soient $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto(x_{1}x_{2},x_{1}+x_{2})$ et $C$ le demi-cercle joignant les points $A=(0,1)$ et $B=(1,1)$ , orienté de $A$ vers $B$ dans le sens trigonométrique. Un paramétrage de $C$ est $^{(9)}$ 

$$
\varphi : t \in [ \pi , 2 \pi ] \longmapsto \left(\frac {1}{2} + \frac {1}{2} \cos (t), 1 + \frac {1}{2} \sin (t)\right) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [\pi, 2\pi]$ on a 

$$
\begin{array}{l} \varphi^ {\prime} (t) = \big (- \frac {1}{2} \sin (t), \frac {1}{2} \cos (t) \big) \\ f (\varphi (t)) = \big (\frac {1}{4} (1 + \cos (t)) (2 + \sin (t)), \frac {3}{2} + \frac {1}{2} (\cos (t) + \sin (t)) \big) \end{array}
$$

et par conséquent $f(\varphi(t)) \cdot \varphi'(t) = \frac{1}{8} \left( 6 \cos(t) - 2 \sin(t) - \sin(t)^2 \cos(t) - \sin(t)^2 \right)$ . En utilisant les résultats suivants 

$$
\int_ {\pi} ^ {2 \pi} \cos (t) \mathrm{d} t = 0, \qquad \int_ {\pi} ^ {2 \pi} \sin (t) \mathrm{d} t = - 2,
$$

$$
\int_ {\pi} ^ {2 \pi} \sin (t) ^ {2} \cos (t) \mathrm{d} t = \left[ \frac {1}{3} \sin (t) ^ {3} \right] _ {\pi} ^ {2 \pi} = 0 \quad \mathrm{et}
$$

$$
\int_ {\pi} ^ {2 \pi} \sin (t) ^ {2} \mathrm{d} t = \int_ {\pi} ^ {2 \pi} \frac {1 - \cos (2 t)}{2} \mathrm{d} t = \frac {\pi}{2},
$$

on en déduit que 

$$
\int_ {C} f \cdot \mathrm{d} {\bf x} = \frac {1}{8} (4 - \frac {\pi}{2}) = \frac {1}{2} - \frac {\pi}{1 6}.
$$

De par sa définition, l'intégrale curviligne hérite des propriétés de l'intégrale de Riemann. En particulier l'intégrale curviligne possède la propriété de linéarité suivante : pour tout $(\lambda,\mu)\in\mathbb{R}^{2}$ et tout $(f,g)\in\mathcal{C}(U,\mathbb{R}^{n})^{2}$ on a 

$$
\int_ {C} (\lambda f + \mu g) \cdot \mathrm{d} {\bf x} = \lambda \int_ {C} f \cdot \mathrm{d} {\bf x} + \mu \int_ {C} g \cdot \mathrm{d} {\bf x}.
$$

La relation de Chasles $^{(10)}$ permet d'étendre la définition 13.1 à des courbes qui ne sont pas de classe $C^{1}$ . Lorsque l'application $\varphi$ de $[a, b]$ dans U est continue sur $[a, b]$ et de classe $C^{1}$ sur $[a, c]$ et sur $[c, b]$ avec a < c < b sans être pour autant de classe $C^{1}$ sur $[a, b]$ , alors on peut définir deux sous-arcs de C de classe $C^{1}$ , le premier $C_{1}$ défini par la restriction de $\varphi$ à l'intervalle $[a, c[$ et le second $C_{2}$ défini par la restriction de $\varphi$ à l'intervalle $[c, b]$ . La relation de Chasles appliquée à la définition de l'intégrale curviligne, voir p. 938, indique que 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \int_ {C _ {1}} f \cdot \mathrm{d} \mathbf {x} + \int_ {C _ {2}} f \cdot \mathrm{d} \mathbf {x}.
$$

Plus généralement, considérons une application $\varphi$ continue sur $[a,b]$ , à valeurs dans $U$ et de classe $\mathcal{C}^1$ par morceaux, c'est-à-dire telle qu'il existe une subdivision $(c_k)_{k\in \{1,\dots,N\}}$ de l'intervalle $[a,b]$ telle que pour tout entier $k\in \{1,\dots,N - 1\}$ l'application $\varphi$ est de classe $\mathcal{C}^1$ sur $[c_k,c_{k + 1}]$ . Désignons par $C_k$ la courbe de classe $\mathcal{C}^1$ de $\mathbb{R}^n$ dont un paramétrage est la restriction de l'application $\varphi$ à l'intervalle $[c_k,c_{k + 1}]$ . L'intégrale curviligne le long de la courbe $C$ d'une application $f$ continue de $U$ dans $\mathbb{R}^n$ est donnée par 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \sum_ {k = 1} ^ {N - 1} \int_ {C _ {k}} f \cdot \mathrm{d} \mathbf {x}.
$$

Exemple Calculons l'intégrale curviligne de $f:(x_{1},x_{2})\in\mathbb{R}^{2}\mapsto(x_{1}x_{2},x_{1}+x_{2})$ le long du carré $C$ de sommet $O$ , $A=(0,1)$ , $B=(1,1)$ et $D=(1,0)$ parcouru dans le sens $OABD$ . Il n'est pas possible d'obtenir un paramétrage du carré qui soit de classe $\mathcal{C}^{1}$ ; on utilise donc la relation de Chasles: 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \int_ {C _ {1}} f \cdot \mathrm{d} \mathbf {x} + \int_ {C _ {2}} f \cdot \mathrm{d} \mathbf {x} + \int_ {C _ {3}} f \cdot \mathrm{d} \mathbf {x} + \int_ {C _ {4}} f \cdot \mathrm{d} \mathbf {x}
$$

où 

- la courbe $C_1$ est le segment $[OA]$ dont un paramétrage est 

$$
\varphi_ {1}: t \in [ 0, 1 ] \longmapsto (0, t) \in \mathbb {R} ^ {2},
$$

- la courbe $C_{2}$ est le segment $[AB]$ ; on a déjà établi dans les exemples précédents que 

$$
\int_ {C _ {2}} f \cdot \mathrm{d} \mathbf {x} = \frac {1}{2},
$$

- la courbe $C_3$ est le segment $[BD]$ dont un paramétrage est 

$$
\varphi_ {3}: t \in [ 0, 1 ] \longmapsto (1, 1 - t) \in \mathbb {R} ^ {2},
$$

- la courbe $C_4$ est le segment $[DO]$ dont un paramétrage est 

$$
\varphi_ {4}: t \in [ 0, 1 ] \longmapsto (1 - t, 0) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [-1,0]$ on a $\varphi_1'(t) = (0,1)$ et $f(\varphi_1(t)) = (0,t)$ de sorte que $f(\varphi_1(t)) \cdot \varphi_1'(t) = t$ . De même, $\varphi_3'(t) = (0,-1)$ et $f(\varphi_3(t)) = (1-t,2-t)$ de sorte que $f(\varphi_3(t)) \cdot \varphi_3'(t) = t-2$ , et $\varphi_4'(t) = (-1,0)$ et $f(\varphi_4(t)) = (0,1-t)$ de sorte que $f(\varphi_4(t)) \cdot \varphi_4'(t) = 0$ . On en déduit que 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {1} t \mathrm{d} t + \frac {1}{2} + \int_ {0} ^ {1} (t - 2) \mathrm{d} t + \int_ {0} ^ {1} 0 \mathrm{d} t = - \frac {1}{2}.
$$

## Calcul pratique d'une intégrale curviligne

En pratique, pour calculer l'intégrale curviligne $\int_{C} f \cdot \mathrm{d}\mathbf{x}$ on procède de la manière suivante : 

1. Dans un premier temps, on détermine un paramétrage $\varphi \in \mathcal{C}^{1}([a,b],\mathbb{R}^{n})$ de la courbe $C$ . Dans le cas où seul existe un paramétrage de classe $\mathcal{C}^{1}$ par morceaux, on utilise la relation de Chasles sur chaque morceau. 

2. Ensuite, on calcule le vecteur tangent à la courbe pour ce paramétrage, c'est-à-dire le vecteur $\varphi'(t)$ pour tout $t \in [a, b]$ . 

3. Enfin, on utilise la définition de l'intégrale curviligne pour se ramener au calcul de l'intégrale de Riemann d'une fonction réelle d'une variable réelle. 

4. On calcule cette intégrale en utilisant les techniques de calcul de l'intégrale de Riemann, voir le Cours de première année chap. 18. 

## Exercice 13.1

1 - Calculer l'intégrale curviligne le long du carré de sommets $C = (1, 1)$ , $A = (-1, 1)$ , $S = (-1, -1)$ , et $I = (1, -1)$ parcouru dans le sens trigonométrique de l'application $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto (x_1 + x_2, x_1 x_2)$ .  
2 - Calculer l'intégrale curviligne de $f: (x_1, x_2) \in \mathbb{R}^2 \mapsto (-x_2, x_1) \in \mathbb{R}^2$ le long du cercle de centre 0 et de rayon $R \in \mathbb{R}_+^*$ parcouru dans le sens trigonométrique. 

## DÉFINITION 13.2 (Extrémités d'une courbe paramétrée)

Soient $I$ un intervalle d'extrémités $a$ et $b$ $((a,b)\in\overline{\mathbb{R}}\times\overline{\mathbb{R}}, a<b)$ et $C$ une courbe paramétrée de $\mathbb{R}^{n}$ dont un paramétrage est $\varphi\in\mathcal{C}(I,\mathbb{R}^{n})$ . 

$\times$ Si $\varphi$ a une limite à droite $A \in \mathbb{R}^{n}$ en a et une limite à gauche $B \in \mathbb{R}^{n}$ en b alors A et B constituent les extrémités de la courbe C. 

✗ Lorsque les deux extrémités d'une courbe C sont égales, on dit que la courbe C est fermée. 

## Exemples

1. L'image de l'arc paramétré $\varphi : t \in [-\pi/2, \pi/2[\mapsto (\cos(t), \sin(t))$ est une courbe paramétrée qui a pour extrémités $A = (0, -1)$ et $B = (0, 1)$ . On notera que l'extrémité de la courbe n'appartient pas nécessairement à la courbe. 

2. L'image de l'arc paramétré $\varphi : t \in]0, 2\pi[\mapsto (\cos(t), \sin(t))$ est une courbe paramétrée fermée. 

## Travail d'une force conservative

En physique, on qualifie de forces conservatives, des forces dont le travail le long d'une courbe quelconque ne dépend pas du chemin suivi mais uniquement des extrémités de la courbe. Nous allons montrer que le poids est un exemple de force conservative. 

Considérons un corps de masse m se déplaçant dans l'espace d'un point A vers un point B dans un référentiel galiléen $(O;\mathbf{i},\mathbf{j},\mathbf{k})$ , l'axe $(O;\mathbf{k})$ étant supposé vertical et dirigé dans le sens opposé à la gravité g. Si la trajectoire suivie par le corps entre les points A et B est donnée par une courbe paramétrée C de classe $C^{1}$ alors le travail du poids $P = mg = -mg k$ vaut 

$$
W = \int_ {C} \mathbf {P} \cdot \mathrm{d} \mathbf {x}.
$$

Soit $\varphi : t \in [0,1] \mapsto (x(t), y(t), z(t)) \in \mathbb{R}^3$ un paramétrage de la courbe paramétrée $C$ tel que $\varphi(0) = A$ et $\varphi(1) = B$ . On a 

$$
W = \int_ {0} ^ {1} P (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {1} m g z ^ {\prime} (t) \mathrm{d} t = m g (z (1) - z (0)).
$$

On remarque que le travail du poids d'un corps est indépendant du chemin suivi lors de son déplacement ; il ne dépend que de la variation d'altitude de ce corps. Par exemple, pour monter en haut du Mont Blanc (4808 m) en partant de la ville de Chamonix (1042 m), un alpiniste de masse 80 kg doit effectuer un travail correspondant à celui de son poids sur une hauteur de 3766 m, soit un travail W égal au produit mgh où la masse m vaut 80 kg, g est l'accélération due à la gravité (9, 81 m·s $^{-2}$ ) et h vaut 3766 m. Le travail de son poids, correspondant à l'énergie mécanique dépensée, vaut par conséquent environ 2955 kJ (quel que soit l'itinéraire emprunté). 

## Intégrale d'un gradient le long d'une courbe

Intéressons-nous au calcul de l'intégrale curviligne le long d'une courbe paramétrée C de classe $C^{1}$ d'une fonction f de $R^{n}$ dans $R^{n}$ qui s'exprime comme le gradient d'une fonction h de $R^{n}$ dans R de classe $C^{1}$ , i.e. $f = \nabla h$ . En considérant un paramétrage $\varphi \in \mathcal{C}^{1}([a, b], \mathbb{R}^{n})$ de la courbe paramétrée C, on obtient 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \int_ {C} \nabla h \cdot \mathrm{d} \mathbf {x} = \int_ {a} ^ {b} \nabla h (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t.
$$

Désignons par $\varphi_{1},\ldots,\varphi_{n}$ les composantes de la fonction $\varphi$ . On a 

$$
\nabla h (\varphi (t)) \cdot \varphi^ {\prime} (t) = \left( \begin{array}{c} \partial_ {1} h (\varphi (t)) \\ \vdots \\ \partial_ {n} h (\varphi (t)) \end{array} \right) \cdot \left( \begin{array}{c} \varphi_ {1} ^ {\prime} (t) \\ \vdots \\ \varphi_ {n} ^ {\prime} (t) \end{array} \right) = \sum_ {i = 1} ^ {n} \partial_ {i} h (\varphi_ {1} (t), \dots , \varphi_ {n} (t)) \varphi_ {i} ^ {\prime} (t).
$$

Cette expression s'interprète d'après la formule de dérivation des fonctions composées $^{(11)}$ comme la dérivée de $h \circ \varphi$ évaluée en t. On en déduit que 

$$
\int_ {C} f \cdot \mathrm{d} \mathbf {x} = \int_ {a} ^ {b} (h \circ \varphi) ^ {\prime} (t) \mathrm{d} t = h (\varphi (b)) - h (\varphi (a)).
$$

On s'aperçoit que la valeur de l'intégrale curviligne de $f$ le long de $C$ ne dépend que des valeurs prises par $h$ en $\varphi(a)$ et $\varphi(b)$ . On peut énoncer le résultat suivant. 

PROPOSITION 13.2 Soient $h$ une application de classe $\mathcal{C}^{1}$ sur un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ et $C$ une courbe paramétrée de $U$ , de classe $\mathcal{C}^{1}$ et d'extrémités $A$ et $B$ . On a 

$$
\int_ {C} \nabla h \cdot \mathrm{d} \mathbf {x} = h (B) - h (A).
$$

En particulier, si la courbe paramétrée C est fermée alors $\int_{C}\nabla h\cdot dx=0$ . 

En physique, lorsqu'une force $f$ est le gradient d'une application $h$ , on dit que cette force dérive d'un potentiel ( $h$ est appelé le potentiel). La proposition 13.2 indique que, dans ce contexte, le travail d'une force qui dérive d'un potentiel ne dépend que de la position initiale et de la position finale. Par exemple, la force correspondant au poids $\mathbf{P} = mg$ est une force qui dérive du potentiel $^{(12)}$ $h : (x_1, x_2, x_3) \in \mathbb{R}^3 \mapsto (0, 0, -mgx_3)$ . On dit que la force gravitationnelle dérive du potentiel de gravitation. De la même manière, en électricité, la force électrique dérive du potentiel électrique. Dans un gaz, les interactions entre les particules sont des interactions à courte portée (forces de Van Der Waals) qui dérivent elles aussi d'un potentiel. 

## 13.1.2 Longueur d'une courbe

Un segment $[P_0P_1]$ de l'espace vectoriel normé $(\mathbb{R}^n, \| \cdot \|)$ , où $\| \cdot \|$ désigne la norme euclidienne, correspond à l'ensemble 

$$
\left\{M \in \mathbb {R} ^ {n}; \exists \lambda \in [ 0, 1 ] \overrightarrow {O M} = \lambda \overrightarrow {O P _ {0}} + (1 - \lambda) \overrightarrow {O P _ {1}} \right\}
$$

et a pour longueur $\operatorname{Long}([P_0 P_1]) = \| \overrightarrow{P_0 P_1}\|$ . Une courbe formée par la réunion de plusieurs segments successifs $[P_0 P_1], [P_1 P_2], \ldots; [P_{N-1} P_N]$ ( $N \in \mathbb{N}^*$ ) est appelée ligne polygonale et a pour longueur la somme des longueurs des segments qui la composent. Intuitivement, la longueur d'une courbe peut être introduite à partir de la longueur d'un segment de la façon suivante. 

Considérons une courbe $C$ paramétrée par une application $\varphi$ de $[a, b]$ dans $\mathbb{R}^{n}$ de classe $\mathcal{C}^{1}$ . Pour $N \in \mathbb{N}^{*}$ , prenons une subdivision de l'intervalle $[a, b]$ en $N$ parties : 

$$
a = t _ {0} <   t _ {1} <   \dots <   t _ {N - 1} <   t _ {N} = b.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/e0a4524ce59dc26ce63f8a2af59e227e6bc9cf0c35844f07b65b78fb559081c1.jpg)



Fig. 1 Ligne polygonale inscrite dans une courbe.


Notons $C_N$ la ligne polygonale passant par tous les points $P_i = \varphi(t_i)$ , $i \in \{0, \ldots, N\}$ de la courbe $C$ et notons $L_N = \text{Long}(C_N)$ la longueur de cette ligne polygonale. Une telle ligne polygonale est appelée une ligne polygonale inscrite dans la courbe $C$ . Montrons que si la courbe $C$ est de classe $C^1$ alors la borne supérieure de l'ensemble des longueurs des lignes polygonales inscrites dans la courbe $C$ existe; on peut alors définir la longueur de $C$ comme étant cette borne supérieure. Intuitivement ce processus consiste à « approcher » la courbe par des lignes polygonale en prenant de plus en plus de points de passage, voir la figure 1. 

Les $n$ fonctions coordonnées $\varphi_{1},\ldots,\varphi_{n}$ de l'application $\varphi$ sont des applications de classe $\mathcal{C}^{1}$ de $[a,b]$ dans $\mathbb{R}$ et pour tout $i\in\{1,\ldots,N\}$ , on a 

$$
\varphi (t _ {i}) - \varphi (t _ {i - 1}) = \int_ {t _ {i - 1}} ^ {t _ {i}} \varphi^ {\prime} (t) \mathrm{d} t,
$$

où la quantité $\int_{t_{i-1}}^{t_i} \varphi'(t) \, dt$ désigne le vecteur de $\mathbb{R}^n$ de coordonnées $(\int_{t_{i-1}}^{t_i} \varphi_1'(t) \, dt, \ldots, \int_{t_{i-1}}^{t_i} \varphi_n'(t) \, dt)$ . En considérant la norme euclidienne sur $\mathbb{R}^n$ et en appliquant une version généralisée de l'inégalité triangulaire $^{(13)}$ , on en déduit que 

$$
\left| \left| \varphi (t _ {i}) - \varphi (t _ {i - 1}) \right| \right| = \left\| \int_ {t _ {i - 1}} ^ {t _ {i}} \varphi^ {\prime} (t) \mathrm{d} t \right\| \leqslant \int_ {t _ {i - 1}} ^ {t _ {i}} \left\| \varphi^ {\prime} (t) \right\| \mathrm{d} t.
$$

Le terme de gauche de cette inégalité correspond à la longueur du segment $[P_{i-1}P_i]$ . En effectuant la somme sur tous les entiers $i \in \{1, \ldots, N\}$ , on obtient : 

$$
\operatorname{Long} \left(C _ {N}\right) = \sum_ {i = 1} ^ {N} \operatorname{Long} \left(\left[ P _ {i - 1} P _ {i} \right]\right) \leqslant \sum_ {i = 1} ^ {N} \int_ {t _ {i - 1}} ^ {t _ {i}} \| \varphi^ {\prime} (t) \| d t \leqslant \int_ {a} ^ {b} \| \varphi^ {\prime} (t) \| d t.\tag{1}
$$

On en déduit que l'ensemble des longueurs des lignes polygonales inscrites dans la courbe C est un ensemble borné dont un majorant est $\int_{a}^{b}\|\varphi'(t)\|dt$ . Ceci permet de justifier que la borne supérieure des longueurs de lignes polygonales inscrites dans la courbe C existe $^{(14)}$ . La définition suivante a donc un sens. 

DÉFINITION 13.3 La longueur d'une courbe paramétrée C de classe $\mathcal{C}^{1}$ est la borne supérieure des longueurs des lignes polygonales inscrites dans $C$ . 

Cette définition, bien qu'intuitive, n'est pas pratique puisque pour calculer la longueur d'une courbe paramétrée, il faut déterminer la borne supérieure de l'ensemble des longueurs de toutes les lignes polygonales qui sont inscrites dans la courbe. La proposition suivante indique que la longueur d'une courbe paramétrée peut être exprimée par une intégrale curviligne, ce qui rend généralement le calcul plus aisé. 

PROPOSITION 13.3 La longueur d'une courbe paramétrée régulière est l'intégrale curviligne le long de cette courbe de son vecteur tangent unitaire. En d'autres termes, si $\varphi\in\mathcal{C}^{1}([a,b],\mathbb{R}^{n})$ désigne un paramétrage d'une courbe paramétrée régulière $^{(15)}$ C alors la longueur de C est donnée par 

$$
\operatorname{Long} (C) = \int_ {a} ^ {b} \| \varphi^ {\prime} (t) \| \mathrm{d} t
$$

où ||·|| désigne la norme euclidienne. 

Démonstration Un vecteur tangent à la courbe paramétrée C en $\varphi(t)$ où $t \in [a, b]$ , est donné par $\varphi'(t)$ . Pour obtenir un vecteur unitaire, il suffit de diviser ce vecteur par sa norme $^{(16)}$ . On en déduit que l'intégrale curviligne le long de la courbe C de son vecteur tangent unitaire, que nous noterons provisoirement $L(C)$ , vaut 

$$
L (C) = \int_ {a} ^ {b} \frac {\varphi^ {\prime} (t)}{\| \varphi^ {\prime} (t) \|} \cdot \varphi^ {\prime} (t) d t = \int_ {a} ^ {b} \| \varphi^ {\prime} (t) \| d t.
$$

Démontrer la proposition 13.3 revient donc à montrer que $L(C)=\operatorname{Long}(C)$ . 

Pour tout $t \in [a, b]$ , notons $C_t$ la courbe paramétrée de $\mathbb{R}^n$ dont un paramétrage est la restriction de l'application $\varphi$ à l'intervalle $[a, t]$ et considérons les deux applications $f: t \in [a, b] \mapsto \text{Long}(C_t)$ et $g: t \in [a, b] \mapsto L(C_t)$ . Avec ces notations, montrer que $L(C)$ est égal à $\text{Long}(C)$ revient à montrer que $f(b) = g(b)$ . Pour établir cette relation, nous allons prouver que les deux applications $f$ et $g$ ont la même dérivée; puisque les deux applications $f$ et $g$ sont nulles en $a$ et continues sur $[a, b]$ , on en déduira qu'elles sont égales sur $[a, b]$ donc en particulier en $b$ . 

L'application $g$ qui est donnée en $t \in [a, b]$ par $g(t) = \int_{a}^{t} \| \varphi'(s) \| \, ds$ est l'intégrale indéfinie $^{(17)}$ associée à $t \mapsto \| \varphi'(t) \|$ . Cela implique que $g$ est dérivable sur $[a, b]$ et que pour tout $t \in [a, b]$ on a $g'(t) = \| \varphi'(t) \|$ . Pour prouver que l'application $f$ est dérivable sur $]a, b[$ , il faut montrer que pour tout $t \in ]a, b[$ le taux d'accroissement $(f(t + h) - f(t)) / h$ admet une limite lorsque $h$ tend vers zéro. Tout d'abord, puisque $f(t + h)$ est par définition la borne supérieure des longueurs des lignes polygonales inscrites dans $C_{t+h}$ , on a $^{(18)}$ 

$$
f (t + h) \geqslant f (t) + \| M _ {t} M _ {t + h} \|,\tag{2}
$$

où $M_t$ et $M_{t+h}$ sont les points de $C$ paramétrés par $t$ et $t+h$ , voir la figure 2. Par ailleurs, si on s'intéresse à la courbe paramétrée $C_h'$ dont un paramétrage est la restriction de l'application $\varphi$ à l'intervalle $[t,t+h]$ alors, en utilisant l'inégalité (1) de la p. 946, on obtient 

$$
f (t + h) - f (t) \leqslant \int_ {t} ^ {t + h} \| \varphi^ {\prime} (s) \| d s.\tag{3}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/ba9b73922a25826ee9dcc297628255018ceb22e89e4e1beb781608f95878f990.jpg)



Fig. 2 Illustration de la construction.


Des inégalités (2) et (3), on déduit l'encadrement suivant : 

$$
\frac {\| \varphi (t + h) - \varphi (t) \|}{h} \leqslant \frac {f (t + h) - f (t)}{h} \leqslant \frac {1}{h} \int_ {t} ^ {t + h} \| \varphi^ {\prime} (s) \| \mathrm{d} s.
$$

Le membre de gauche de l'inégalité a pour limite $\|\varphi'\|$ car par définition de la dérivée $^{(19)}$ on a $\lim_{h\to0}\frac{1}{h}\left(\varphi(t+h)-\varphi(t)\right)=\varphi'(t)$ et la norme est une application continue $^{(20)}$ . Le membre de droite de l'inégalité se réécrit : 

$$
\begin{array}{r c l} \frac {1}{h} \int_ {t} ^ {t + h} \| \varphi^ {\prime} (s) \| \mathrm{d} s & = & \frac {1}{h} \left(\int_ {t} ^ {t + h} \| \varphi^ {\prime} (s) \| \mathrm{d} s - \int_ {t} ^ {t} \| \varphi^ {\prime} (s) \| \mathrm{d} s\right) \\ & = & \frac {1}{h} (\Phi (t + h) - \Phi (t)) \end{array}
$$

où $\Phi$ désigne l'intégrale indéfinie $x \mapsto \int_{t}^{x} \| \varphi'(s) \| \, ds$ . Lorsque $h$ tend vers 0, le membre de droite de l'inégalité a donc pour limite la dérivée de $\Phi$ en $t$ , c'est-à-dire $\| \varphi'(t) \|$ . Comme le membre de droite et celui de gauche ont tous les deux pour limite $\| \varphi'(t) \|$ quand $h$ tend vers 0, on en déduit que 

$$
\lim _ {h \to 0} \frac {f (t + h) - f (t)}{h} = \| \varphi^ {\prime} (t) \|.
$$

On en conclut que $f$ est dérivable sur $[a, b]$ et que pour tout $t \in [a, b]$ sa dérivée en $t$ vaut $\| \varphi'(t) \|$ . Finalement, les deux applications $f$ et $g$ ont la même dérivée sur $[a, b]$ . De plus, ces deux applications étant nulles en $a$ , comme elles sont continues sur $[a, b]$ , elles sont égales sur $[a, b]$ donc en particulier en $b$ . On a $f(b) = g(b)$ ce qui conclut la preuve. 

## Exemples

1. Calculons la longueur du cercle C de centre $(0,0)$ et de rayon $R \in R_{+}^{*}$ en considérant le paramétrage 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (R \cos (t), R \sin (t)) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in [0, 2\pi]$ , le vecteur tangent $\varphi'(t)$ est donné par $(-R\sin(t), R\cos(t))$ et sa norme euclidienne vaut $\|\varphi'(t)\| = R$ . On en déduit que : 

$$
\operatorname{Long} (\text { C   e   r   c   l   e }) = \int_ {0} ^ {2 \pi} R \mathrm{d} t = 2 \pi R.
$$

2. L'arc paramétré $\varphi : t \in [0, 2\pi] \mapsto (R_1 \cos(t), R_2 \sin(t)) \in \mathbb{R}^2$ a pour image (lorsque $R_1$ et $R_2$ sont deux réels strictement positifs) une ellipse du plan de grand axe et de petit axe correspondant aux axes de coordonnées. C'est une courbe régulière dont la longueur vaut 

$$
\operatorname{Long} (\text {   Ellipse   }) = \int_ {0} ^ {2 \pi} \sqrt {R _ {1} ^ {2} \sin (t) ^ {2} + R _ {2} ^ {2} \cos (t) ^ {2}} \mathrm{d} t.
$$

Ces intégrales ne peuvent pas s'exprimer à l'aide des fonctions usuelles. Elles sont appelées intégrales elliptiques de seconde espèce. 

```txt
> R1:=2: R2:=1: phi:= t-> [R1*cos(t),R2*sin(t)]:
> plot([phi(t)[1],phi(t)[2],t=0..2*Pi],scaling=CONSTRAINED); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/a960a7d3a5af056c0377e5815a7041abf219cffc3789cdc4023193f1442d5d8e.jpg)


> dphi := unapply(diff(phi(t), t), t): 

> int(sqrt((dphi(t)[1])^2+(dphi(t)[2])^2),t=0..2*Pi); 

> evalf(%); 

## 9.688448216

3. L'hélice dont un paramétrage est $\varphi : t \in [0, \alpha] \mapsto (\cos(t), \sin(t), t) \in \mathbb{R}^3$ a pour vecteur tangent en $t \in [0, \alpha]$ le vecteur $\varphi'(t) = (-\sin(t), \cos(t), 1)$ qui a pour norme euclidienne $\| \varphi'(t) \| = \sqrt{2}$ . On en déduit que 

$$
\operatorname{Long} (\text { Hélice }) = \int_ {0} ^ {\alpha} \sqrt {2} \mathrm{d} t = \sqrt {2} \alpha .
$$

```typescript
> with(plots): alpha:=8*Pi; 
```

```prolog
> phi:= t-> [cos(t),sin(t),t]: 
```

> spacecurve([phi(t)[1],phi(t)[2],phi(t)[3],t=0..alpha]); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/351b9906170d6053374d195defcd4842fe0cad7654c3fca5015b2faf16511135.jpg)


4. La spirale dont un paramétrage est $\varphi : t \in [0, \beta] \mapsto (t \cos(t), t \sin(t)) \in \mathbb{R}^2$ a pour vecteur tangent en $t \in [0, \beta]$ le vecteur $\varphi'(t) = (\cos(t) - t \sin(t), \sin(t) + t \cos(t))$ . Il a pour norme euclidienne $\| \varphi'(t) \| = \sqrt{1 + t^2}$ . 

> beta:=8*Pi: 

> phi := t-> [t*cos(t), t*sin(t)]: 

> plot([phi(t)[1],phi(t)[2],t=0..beta],scaling=CONSTRAINED); 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/5c03a09f5f700705a9b7f84b357cf55ebcda4210171a97009e487e95863d8a9f.jpg)


La longueur de la spirale est Long(Spirale) = $\int_{0}^{\beta}\sqrt{1+t^{2}}\,dt$ . Pour calculer cette intégrale utilisons une intégration par parties. En notant L l'intégrale, on a 

$$
\begin{array}{r c l} L & = & \left[ t \sqrt {1 + t ^ {2}} \right] _ {0} ^ {\beta} - \int_ {0} ^ {\beta} \frac {t ^ {2}}{\sqrt {1 + t ^ {2}}} \mathrm{d} t = \beta \sqrt {1 + \beta^ {2}} - \int_ {0} ^ {\beta} \frac {1 + t ^ {2}}{\sqrt {1 + t ^ {2}}} + \int_ {0} ^ {\beta} \frac {1}{\sqrt {1 + t ^ {2}}} \\ & = & \beta \sqrt {1 + \beta^ {2}} - L + \int_ {0} ^ {\beta} \frac {1}{\sqrt {1 + t ^ {2}}} = \beta \sqrt {1 + \beta^ {2}} - L + \operatorname{argsh} (\beta). \end{array}
$$

La longueur de la spirale est $L = \frac{1}{2}\left(\beta \sqrt{1 + \beta^2} + \arg \mathrm{sh}(\beta)\right)$ . 

Pour obtenir au sens usuel la longueur d'une courbe, on prendra garde au fait que celle-ci ne doit être parcourue qu'une seule fois. Cette condition est satisfaite si par exemple le paramétrage choisi est injectif. 

Exercice 13.2 Pour $a \in \mathbb{R}_+^*$ , calculer la longueur $\text{Long}(a)$ de la branche de parabole $\{(x, y) \in \mathbb{R}^2; y = x^2 / 2 \text{ et } x \in [0, a]\}$ . 

Intéressons-nous à une utilisation ludique de la notion de longueur d'une courbe dans le plan et dans l'espace. Un randonneur dispose d'une carte lui donnant le relief du terrain et en première approximation, la forme de la montagne est celle de la surface cartésienne d'équation $z = f(x, y)$ où 

$$
f: (x, y) \in [ - 3 0 0, 3 0 0 ] \times [ - 5 0 0, 5 0 0 ] \longmapsto 2 5 0 0 + \frac {y}{2 0} \sin \left(\frac {x}{1 0 0}\right) - \left(\frac {y}{1 0 0}\right) ^ {2} + \frac {x}{1 0 0}.
$$

Entre deux points, il trace sur sa carte deux itinéraires possibles correspondant aux deux arcs paramétrés : 

$$
\varphi : s \in [ - 1 0 0, 1 0 0 ] \longmapsto \binom{3 s}{5 s} \quad \text { et } \quad \psi : s \in [ - 1 0 0, 1 0 0 ] \longmapsto \binom{3 s}{5 s ^ {3} / 1 0 0 0 0}.
$$

Pour visualiser les courbes de niveau de cette surface ainsi que les deux itinéraires, utilisons le logiciel MAPLE : 

```txt
> with(plots):
> fig1:=contourplot(2500+y*sin(x/100)/20-(y/100)^2+x/100, x=-300..300, y=-500..500, contours=25):
> fig2:=plot([3*s,5*s,s=-100..100]):
> fig3:=plot([3*s,5*s^3/10000,s=-100..100]):
> display(fig1,fig2,fig3); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/6f46c4e33a6acda508bd8d559fe704cf59a77384e9b9488e76db32e0908d901b.jpg)


Dans un premier temps, le randonneur veut connaître la longueur de ces itinéraires sur la carte. En utilisant le logiciel MAPLE et la proposition 13.3 on obtient pour longueur des deux courbes sur la carte $^{(21)}$ : 

$$
\begin{array}{r} \mathrm{Long} ^ {\mathrm{carte}} (\varphi) = \int_ {- 1 0 0} ^ {1 0 0} \sqrt {\varphi_ {1} ^ {\prime} (s) ^ {2} + \varphi_ {2} ^ {\prime} (s) ^ {2}} \mathrm{d} s = 1 2 0 0 \mathrm{m}, \\ \mathrm{Long} ^ {\mathrm{carte}} (\psi) = \int_ {- 1 0 0} ^ {1 0 0} \sqrt {\psi_ {1} ^ {\prime} (s) ^ {2} + \psi_ {2} ^ {\prime} (s) ^ {2}} \mathrm{d} s \approx 1 2 7 2 \mathrm{m}. \end{array}
$$

Sur la carte, le chemin le plus court est la ligne droite, c'est-à-dire l'itinéraire correspondant à l'arc paramétré $\varphi$ . 

Si le randonneur veut connaître la longueur sur le terrain des deux itinéraires, il doit calculer leur longueur dans l'espace. Les deux itinéraires précédents sont représentés dans l'espace par les deux arcs paramétrés : 

$$
\widetilde {\varphi}: s \in [ - 1 0 0, 1 0 0 ] \longmapsto \left(\varphi_ {1} (s), \quad \varphi_ {2} (s), \quad f (\varphi_ {1} (s), \varphi_ {2} (s))\right),
$$

$$
\widetilde {\psi}: s \in [ - 1 0 0, 1 0 0 ] \longmapsto \left(\psi_ {1} (s), \quad \psi_ {2} (s), \quad f (\psi_ {1} (s), \psi_ {2} (s))\right).
$$

Les longueurs de ces itinéraires sur le terrain calculées avec MAPLE sont : 

$$
\begin{array}{r l} & {\mathrm{Long} ^ {\mathrm{terrain}} (\widetilde {\varphi}) = \int_ {- 1 0 0} ^ {1 0 0} \sqrt {\varphi_ {1} ^ {\prime} (s) ^ {2} + \varphi_ {2} ^ {\prime} (s) ^ {2} + (f \circ \varphi) ^ {\prime} (s) ^ {2}} \mathrm{d} s \approx 1 3 4 8 \mathrm{m},} \\ & {\mathrm{Long} ^ {\mathrm{terrain}} (\widetilde {\psi}) = \int_ {- 1 0 0} ^ {1 0 0} \sqrt {\psi_ {1} ^ {\prime} (s) ^ {2} + \psi_ {2} ^ {\prime} (s) ^ {2} + (f \circ \psi) ^ {\prime} (s) ^ {2}} \mathrm{d} s \approx 1 3 0 3 \mathrm{m}.} \end{array}
$$

Contrairement à la carte, sur le terrain le chemin le plus court est celui correspondant à l'arc paramétré $\widetilde{\psi}$ . Cela n'est pas très surprenant car lors du premier calcul, le dénivelé n'a pas été pris en compte. Il faut parfois mieux faire le tour de la montagne que de passer par-dessus, mais la vue est souvent moins belle... 

Intéressons-nous à présent à deux utilisations de la notion de longueur d'une courbe paramétrée. La première permet de majorer la valeur d'une intégrale le long d'une courbe C à l'aide de la longueur de cette courbe. La seconde permet de paramétrer toutes les courbes régulières en ayant toujours comme vecteur tangent un vecteur de norme 1. 

PROPOSITION 13.4 Soient $f$ une application continue d'un ouvert $U$ de $\mathbb{R}^n$ dans $\mathbb{R}^n$ et $C$ une courbe paramétrée régulière de $\mathbb{R}^n$ contenue dans l'ouvert $U$ . On a 

$$
\left| \int_ {C} f \cdot \mathrm{d} \mathbf {x} \right| \leqslant \operatorname{Long} (C) \times \sup _ {\mathbf {x} \in C} \| f (\mathbf {x}) \|.
$$

Démonstration Soit $\varphi\in\mathcal{C}^{1}([a,b],\mathbb{R}^{n})$ un paramétrage de la courbe $C$ ; par définition de l'intégrale curviligne, on a 

$$
\left| \int_ {C} f \cdot \mathrm{d} \mathbf {x} \right| = \left| \int_ {a} ^ {b} f (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t \right|.
$$

En utilisant successivement l'inégalité triangulaire puis l'inégalité de Cauchy-Schwarz, on obtient : 

$$
\left| \int_ {C} f \cdot \mathrm{d} \mathbf {x} \right| \leqslant \int_ {a} ^ {b} | f (\varphi (t)) \cdot \varphi^ {\prime} (t) | \mathrm{d} t \leqslant \int_ {a} ^ {b} \| f (\varphi (t)) \| \| \varphi^ {\prime} (t) \| \mathrm{d} t.
$$

Puisque pour tout $t \in [a, b]$ , on a $\| f(\varphi(t)) \| \leqslant \sup_{\mathbf{x} \in C} \| f(\mathbf{x}) \|$ on en déduit que 

$$
\left| \int_ {C} f \cdot \mathrm{d} \mathbf {x} \right| \leqslant \left(\int_ {a} ^ {b} \| \varphi^ {\prime} (t) \| \mathrm{d} t\right) \times \sup _ {\mathbf {x} \in C} \| f (\mathbf {x}) \| = \operatorname{Long} (C) \times \sup _ {\mathbf {x} \in C} \| f (\mathbf {x}) \|
$$

ce qui conclut la preuve. 

□ 

PROPOSITION 13.5 Soit C une courbe paramétrée régulière dans $\mathbb{R}^n$ . Il existe un paramétrage de $C$ pour lequel la tangente à la courbe en tout point de la courbe est de norme 1. 

Démonstration Soit $\varphi\in\mathcal{C}^{1}([a,b],\mathbb{R}^{n})$ un paramétrage de la courbe $C$ . Considérons $\psi\in\mathcal{C}^{1}([c,d],\mathbb{R}^{n})$ un paramétrage $\mathcal{O}^{1}$ -équivalent à $\varphi$ . D'après la définition 11.8 p. 739, il existe une application $\theta$ de $[a,b]$ vers $[c,d]$ de classe $\mathcal{C}^{1}$ et strictement croissante telle que $\varphi=\psi\circ\theta$ . En dérivant la relation $\varphi=\psi\circ\theta$ on obtient pour tout $t\in[a,b]$ l'égalité $\varphi'(t)=\psi'(\theta(t))\theta'(t)$ . Puisque l'application $\theta$ est strictement croissante, pour tout $t\in[a,b]$ on a $\theta'(t)>0$ et par conséquent $\|\varphi'(t)\|=\theta'(t)\|\psi'(\theta(t))\|$ . Si on souhaite que pour le paramétrage $\psi$ , la tangente à la courbe en tout point de la courbe soit de norme 1, autrement dit que $\|\psi'(t)\|=1$ , alors il faut et il suffit que pour tout $t\in[a,b]$ on ait $\|\varphi'(t)\|=\theta'(t)$ . En posant 

$$
\forall t \in [ a, b ] \quad \theta (t) = \int_ {a} ^ {t} \| \varphi^ {\prime} (s) \| d s,
$$

on a pour tout $t \in [a, b]$ l'égalité $\| \psi'(\theta(t)) \| = 1$ . Notons que l'application $\theta$ ainsi définie est une application strictement croissante de $[a, b]$ vers $[0, L]$ où $L$ est la longueur de la courbe $C$ . Puisque $\theta$ est une bijection de $[a, b]$ vers $[0, L]$ on a $\| \psi'(\tau) \| = 1$ pour tout $\tau \in [0, L]$ ce qui prouve la proposition. 

Remarque La preuve donnée ci-dessus permet de justifier que toute courbe paramétrée régulière C dans $R^{n}$ peut être « paramétrée par sa longueur d'arc ». Plus exactement, en notant $s(t) = \text{Long}(C_{t})$ la longueur de la courbe $C_{t}$ paramétrée par la restriction de $\varphi$ à l'intervalle [a, t] et L la longueur de la courbe C, on a $s'(t) = \|\varphi'(t)\| > 0$ de sorte que l'application s est strictement croissante et donc bijective de [a, b] dans [0, L]. On peut paramétrer la courbe C par l'application $\tau \in [0, L] \mapsto \varphi(s^{-1}(\tau))$ . On dit que $\tau$ est l'abscisse curviligne de la courbe C. 

Considérons par exemple le cercle de centre 0 et de rayon R paramétré par 

$$
\varphi : t \in [ 0, 2 \pi ] \longmapsto (\cos (t), \sin (t)) \in \mathbb {R} ^ {2}.
$$

Puisque $\operatorname{Long}(C_t) = Rt$ , l'application $s$ correspondant à ce cercle est l'application $t \in [0, 2\pi] \mapsto Rt \in [0, 2\pi R]$ dont la réciproque est l'application $\tau \in [0, 2\pi R] \mapsto \tau / R \in [0, 2\pi]$ . En utilisant l'abscisse curviligne, le cercle est paramétré de la façon suivante 

$$
\tau \in [ 0, 2 \pi R ] \longmapsto (\cos (\tau / R), \sin (\tau / R)).
$$

## Intégrale d'une application à valeurs dans R le long d'une courbe

Dans les paragraphes précédents, nous avons introduit l'intégrale d'une application à valeurs dans $\mathbb{R}^{n}$ le long d'une courbe de $\mathbb{R}^{n}$ . On définit l'intégrale d'une application à valeurs dans $\mathbb{R}$ le long d'une courbe de $\mathbb{R}^{n}$ de la façon suivante. 

DÉFINITION 13.4 Soient $f$ une application continue sur un ouvert $U$ de $\mathbb{R}^{n}$ et à valeurs dans $\mathbb{R}$ et $C$ une courbe paramétrée dont un paramétrage est $\varphi\in\mathcal{C}^{1}([a,b],U)$ . On appelle intégrale curviligne de $f$ le long de $C$ et on note $\int_{C}f\,\mathrm{d}\tau$ l'intégrale 

$$
\int_ {C} f \mathrm{d} \tau = \int_ {a} ^ {b} f (\varphi (t)) \| \varphi^ {\prime} (t) \| \mathrm{d} t.
$$

Remarquons que d'après la proposition 13.3 p. 947, la longueur d'une courbe paramétrée régulière C est donnée par : 

$$
\operatorname{Long} (C) = \int_ {C} 1 \mathrm{d} \tau .
$$

Donnons deux applications en physique de l'intégrale curviligne, l'une ayant trait à la géométrie des masses, l'autre à l'optique. 

✗ Considérons un fil métallique dont la forme épouse celle d'une courbe paramétrée C de $R^{2}$ et dont la densité linéique en un point $(x,y)\in C$ est $\rho(x,y)\in\mathbb{R}_{+}^{*}$ . La masse M de ce fil et les coordonnées $(x_{G},y_{G})$ du centre de gravité de ce fil sont données par des intégrales curvilignes suivantes : 

$$
\mathrm{M} = \int_ {C} \rho \mathrm{d} \tau , x _ {G} = \frac {1}{M} \int_ {C} f _ {x} \mathrm{d} \tau \mathrm{et} y _ {G} = \frac {1}{M} \int_ {C} f _ {y} \mathrm{d} \tau .
$$

où 

$$
f _ {x}: (x, y) \in C \longmapsto x \rho (x, y) \quad \text { et } \quad f _ {y}: (x, y) \in C \longmapsto y \rho (x, y).
$$

Si le fil métallique est homogène (de densité constante $\rho = \rho_0$ ) et a la forme d'un arc de cercle paramétré par $\varphi : t \in [0, \pi] \mapsto (\cos(t), \sin(t))$ alors sa masse vaut : 

$$
\mathrm{M} = \int_ {C} \rho_ {0} \mathrm{d} \tau = \rho_ {0} \int_ {0} ^ {\pi} 1 \mathrm{d} t = \rho_ {0} \pi ,
$$

et les coordonnées de son centre de gravité valent : 

$$
x _ {G} = \frac {1}{\rho_ {0} \pi} \int_ {0} ^ {\pi} \rho_ {0} \cos (t) \mathrm{d} t = 0 \quad \mathrm{et} \quad y _ {G} = \frac {1}{\rho_ {0} \pi} \int_ {0} ^ {\pi} \rho_ {0} \sin (t) \mathrm{d} t = \frac {2}{\pi}.
$$

Exercice 13.3 Déterminer la masse et les coordonnées du centre de gravité d'un fil rectiligne, de longueur $L \in \mathbb{R}_{+}^{*}$ , dont la densité linéique de masse en un point situé à une distance $x$ de l'une des extrémités choisie comme origine vaut $1 + x^{2}$ . 

✗ Selon les lois de l'optique, l'indice de réfraction n d'un rayon lumineux en un point dépend de la vitesse v de la lumière en ce point. On a la relation $n = c/v$ où c est la vitesse de la lumière dans le vide. Le temps que met la lumière pour aller d'un point A à un point B en suivant une courbe C vaut $T_{C} = \int_{C} 1/v \, d\tau$ et est par conséquent proportionnel à $\int_{C} n \, d\tau$ . Selon le principe de Fermat $^{(22)}$ , parmi tous les chemins possibles pour aller d'un point à un autre, la lumière choisit le plus court en temps. Autrement dit, pour aller du point A au point B, la lumière empreinte le chemin qui minimise la valeur de $\int_{C} n \, d\tau$ . 

Par exemple, dans un milieu homogène (c'est-à-dire lorsque l'indice de réfraction $n=n_{0}$ est constant), l'intégrale curviligne $\int_{C}n\,\mathrm{d}\tau$ vaut $n_{0}\mathrm{Long}(C)$ et la lumière empreinte le chemin qui minimise la longueur entre les points $A$ et $B$ , c'est-à-dire le segment $[AB]$ : on en déduit que dans un milieu homogène, la lumière se propage de façon rectiligne. Lorsque $n$ n'est pas constant, le problème de trouver le chemin $C$ entre les points $A$ et $B$ qui minimise la quantité $\int_{C}n\,\mathrm{d}\tau$ est plus difficile $^{(23)}$ . Voici deux applications de ce phénomène. 

- Pour transmettre une information sous forme d'onde on utilise des fibres optiques à gradient d'indice. Ce sont des fibres cylindriques dans lesquelles on fait varier l'indice de réfraction $n$ pour « guider » les ondes (voir la figure 3 à gauche). 

- La même raison physique explique l'effet des mirages. Au voisinage du sol chauffé par le soleil, l'indice de réfraction de l'air est plus faible qu'en altitude. Les rayons lumineux ont alors des trajectoires non rectilignes, ce qui explique qu'en regardant dans une direction, on puisse voir un objet qui est situé dans une autre direction (voir la figure 3 à droite). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/23e011697741f6b54c329cdaf2734415fd0ae0091fddb93710e83eab1d7cd37b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/96c3afea59df566a8e08144e2d451f547f86650debd6afe7f407b6658a9ff33d.jpg)



Fig. 3 Guide d'onde (à gauche) et phénomène de mirage (à droite).


## 13.2 Circulation et formes différentielles

## 13.2.1 Formes différentielles de degré 1

DÉFINITION 13.5 Soit U un ouvert de $\mathbb{R}^{n}$ . On note $\Lambda^{1}(U)$ l'ensemble des applications définies sur $U$ à valeurs dans $^{(24)}$ $\mathcal{L}(\mathbb{R}^{n},\mathbb{R})$ . De telles applications sont appelées des formes différentielles de degré 1 ou plus simplement des 1-formes. 

Nous avons déjà rencontré des 1-formes : par exemple $^{(25)}$ la différentielle df d'une application f définie sur un ouvert $U \subset R^{n}$ à valeurs dans R est une 1-forme puisque 

$$
\forall \mathbf {x} \in U \quad \mathrm{d} f _ {\mathbf {x}} \in \mathcal {L} (\mathbb {R} ^ {n}, \mathbb {R}).
$$

En particulier, pour tout $i \in \{1, \ldots, n\}$ , la $i$ -ième projection canonique $p_i : (x_1, \ldots, x_n) \in \mathbb{R}^n \mapsto x_i \in \mathbb{R}$ est une application linéaire dont la différentielle ne dépend pas $^{(26)}$ de $\mathbf{x} = (x_1, \ldots, x_n)$ ; on a 

$$
\forall \mathbf {x} \in \mathbb {R} ^ {n} \quad \mathrm{d} p _ {i _ {\mathbf {x}}}: (h _ {1}, \dots , h _ {n}) \in \mathbb {R} ^ {n} \longmapsto h _ {i} \in \mathbb {R}
$$

On note $dx_{i}$ cette 1-forme : $dx_{i} = dp_{i_{x}}$ . La proposition suivante, que nous admettrons, indique en quoi ces 1-formes $dx_{i}$ sont particulièrement importantes. 

PROPOSITION 13.6 Soit U un ouvert de $\mathbb{R}^n$ ; la famille $\{\mathrm{d}x_1, \ldots, \mathrm{d}x_n\}$ engendre $\Lambda^1(U)$ au sens suivant: pour toute 1-forme $\omega \in \Lambda^1(U)$ il existe $n$ applications $\{\alpha_1, \ldots, \alpha_n\}$ de $U$ dans $\mathbb{R}$ telles que $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ .
De plus, cette décomposition est unique. 

De façon plus condensée, on écrit $\omega = \alpha \cdot \mathrm{d}\mathbf{x}$ plutôt que $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ . Cette notation est justifiée par le fait que le terme $\sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ peut s'obtenir en effectuant « formellement » le produit de $\alpha = (\alpha_1, \ldots, \alpha_n)$ par $\mathrm{d}\mathbf{x} = (\mathrm{d}x_1, \ldots, \mathrm{d}x_n)$ de la même manière qu'est calculé le produit scalaire canonique entre vecteurs de $\mathbb{R}^n$ . 

La différentielle d'une application différentiable $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ est donnée par $df: \mathbf{x} \in U \mapsto \mathrm{d}f_{\mathbf{x}} \in \mathcal{L}(\mathbb{R}^{n}, \mathbb{R})$ où pour tout $\mathbf{h} \in \mathbb{R}^{n}$ on a $^{(27)}$ 

$$
\mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} (\mathbf {x}) h _ {j}.
$$

Par définition des 1-formes $\mathrm{d}x_{i}$ , on peut encore écrire cette relation de la façon suivante : 

$$
\forall \mathbf {x} \in U \quad \forall \mathbf {h} \in \mathbb {R} ^ {n} \quad \mathrm{d} f _ {\mathbf {x}} (\mathbf {h}) = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} (\mathbf {x}) \mathrm{d} x _ {j} (\mathbf {h}).
$$

Ainsi la décomposition de la 1-forme $df$ selon la famille $\{dx_1, \ldots, dx_n\}$ s'écrit 

$$
\boxed {\mathrm{d} f = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} \mathrm{d} x _ {j}.}\tag{4}
$$

On écrit aussi parfois cette relation sous la forme $df = \nabla f \cdot dx$ . 

## Exemples

1. Considérons l'application $f$ de $U = \{(x_1, x_2) \in \mathbb{R}^2; x_1 \neq 0\}$ dans $\mathbb{R}$ définie par $f(x_1, x_2) = \arctan (x_2 / x_1)$ . Cette application est de classe $C^\infty$ sur $U$ et ses deux dérivées partielles en $(x_1, x_2) \in U$ sont : 

$$
\frac {\partial f}{\partial x _ {1}} (x _ {1}, x _ {2}) = \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \quad \text { et } \quad \frac {\partial f}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}}.
$$

La différentielle $df$ est une 1-forme qui s'exprime de la manière suivante : 

$$
\mathrm{d} f = \alpha_ {1} \mathrm{d} x _ {1} + \alpha_ {2} \mathrm{d} x _ {2},
$$

où $\alpha_{1}$ et $\alpha_{2}$ sont les applications définies par 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in U \longmapsto \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \in \mathbb {R} \quad \text { et } \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in U \longmapsto \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \in \mathbb {R}.
$$

On écrit souvent de façon condensé, pour $\mathbf{x} = (x_{1}, x_{2}) \in U$ , 

$$
\mathrm{d} f _ {\mathbf {x}} = \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}.
$$

2. Si la différentielle de $f: (x_1, x_2) \in U \mapsto \frac{x_1 x_2^2}{x_1^2 + x_2^2}$ est donnée par 

$$
\mathrm{d} f _ {\mathbf {x}} = \frac {x _ {2} ^ {2} (x _ {2} ^ {2} - x _ {1} ^ {2})}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} \mathrm{d} x _ {1} + \frac {2 x _ {1} ^ {3} x _ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} \mathrm{d} x _ {2},
$$

cela signifie que 

$$
\mathrm{d} f _ {\mathbf {x}}: (h _ {1}, h _ {2}) \in \mathbb {R} ^ {2} \longmapsto \frac {x _ {2} ^ {2} (x _ {2} ^ {2} - x _ {1} ^ {2})}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} h _ {1} + \frac {2 x _ {1} ^ {3} x _ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} h _ {2}.
$$

En particulier, on a $\mathrm{d}f_{(1,1)}(h_1,h_2) = \frac{h_2}{2}$ . 

## Exercice 13.4 On considère l'application

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in U \longmapsto x _ {1} \sqrt {\frac {x _ {2}}{4 x _ {1} - x _ {2} x _ {3} ^ {2}}}
$$

$\mathrm{ou} U = \{(x_1, x_2, x_3) \in \mathbb{R}^3; x_1 > 0, x_2 > 0, x_3 > 0 \text{ et } 4x_1 - x_2x_3^2 > 0\}$ . 

1 - Exprimer $h(x_{1}, x_{2}, x_{3}) = \ln(f(x_{1}, x_{2}, x_{3}))$ pour tout $(x_{1}, x_{2}, x_{3}) \in U$ . 

$$
U
$$

3 - En déduire l'expression de $\frac{\mathrm{d}f}{f}$ sur $U$ , et donner l'expression de $\mathrm{d}f_{(1,1,1)}$ . 

DÉFINITION 13.6 Soit $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ une 1-forme définie sur un ouvert $U$ de $\mathbb{R}^n$ . $\times$ La 1-forme $\omega$ est constante si pour tout $i \in \{1, \ldots, n\}$ l'application $\alpha_i$ est une application constante sur $U$ . $\times$ La 1-forme $\omega$ est de classe $\mathcal{C}^k$ où $k \in \mathbb{N} \cup \{\infty\}$ si pour tout $i \in \{1, \ldots, n\}$ l'application $\alpha_i$ est une application de classe $\mathcal{C}^k$ sur $U$ . 

Une application $f$ de $U$ dans $\mathbb{R}$ de classe $\mathcal{C}^{k}$ ( $k\in\mathbb{N}$ ) admet des dérivées partielles $\frac{\partial f}{\partial x_{i}}$ qui sont des applications de classe $\mathcal{C}^{k-1}$ . La relation (4) implique dans ce cas que la 1-forme $df$ est de classe $\mathcal{C}^{k-1}$ . Si $f$ est de classe $\mathcal{C}^{\infty}$ sur $U$ alors la 1-forme $df$ est de classe $\mathcal{C}^{\infty}$ . 

Pour l'instant les seules 1-formes que nous avons rencontrées sont les différentielles d'applications. On peut se demander si toutes les 1-formes sont de ce type. La réponse est non et la proposition suivante donne une condition nécessaire pour qu'une 1-forme soit la différentielle d'une application. 

PROPOSITION 13.7 Soit $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ une 1-forme définie sur un ouvert $U$ de $\mathbb{R}^n$ . S'il existe $f \in \mathcal{C}^2(U, \mathbb{R})$ telle que $w = \mathrm{d}f$ alors $\omega$ est une 1-forme de classe $\mathcal{C}^1$ et 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial \alpha_ {i}}{\partial x _ {j}} = \frac {\partial \alpha_ {j}}{\partial x _ {i}}.\tag{5}
$$

Démonstration Supposons que $w = \mathrm{d}f$ avec $f \in \mathcal{C}^2(U, \mathbb{R})$ ; on a d'une part $\mathrm{d}f = \sum_{j=1}^{n} \frac{\partial f}{\partial x_j} \, \mathrm{d}x_j$ et d'autre part $\omega = \sum_{i=1}^{n} \alpha_i \, \mathrm{d}x_i$ . Par unicité de la décomposition d'une 1-forme $^{(28)}$ selon la famille $\{dx_1, \ldots, dx_n\}$ , on en déduit que pour tout $i \in \{1, \ldots, n\}$ on a $\alpha_i = \frac{\partial f}{\partial x_i}$ . L'application $f$ étant de classe $\mathcal{C}^2$ sur $U$ , les applications $\alpha_i$ sont toutes de classe $\mathcal{C}^1$ sur $U$ et on a 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial \alpha_ {i}}{\partial x _ {j}} = \frac {\partial^ {2} f}{\partial x _ {j} \partial x _ {i}} \quad \text { et } \quad \frac {\partial \alpha_ {j}}{\partial x _ {i}} = \frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}}.
$$

Puisque l'application $f$ est de classe $\mathcal{C}^2$ , le théorème de Schwarz $^{(29)}$ indique que : 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial^ {2} f}{\partial x _ {j} \partial x _ {i}} = \frac {\partial^ {2} f}{\partial x _ {i} \partial x _ {j}}.
$$

Cela implique que $\frac{\partial\alpha_i}{\partial x_j} = \frac{\partial\alpha_j}{\partial x_i}$ ; le résultat est démontré. 

Remarque La proposition 13.7 est le plus souvent utilisée sous sa forme contraposée. Si $\omega = \sum_{i=1}^{n} \alpha_i \, dx_i$ est une 1-forme sur un ouvert $U$ de $\mathbb{R}^n$ où les applications $\alpha_i$ sont toutes de classe $\mathcal{C}^1$ et s'il existe $(i,j) \in \{1,\ldots,n\}^2$ tel que $\frac{\partial \alpha_i}{\partial x_j} \neq \frac{\partial \alpha_j}{\partial x_i}$ alors il n'existe pas d'application $f \in \mathcal{C}^2(U, \mathbb{R})$ telle que $\omega = \mathrm{d}f$ . 

## Exemples

1. Considérons la forme différentielle définie sur $U = \{(x_1, x_2) \in \mathbb{R}^2; x_1 \neq 0\}$ par 

$$
\omega = \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}.
$$

On a vu p. 957 que $\omega = \mathrm{d}f$ où $f:(x_1,x_2)\in U\mapsto \arctan (x_2 / x_1)$ . On peut vérifier sur cet exemple que la condition (5) est respectée par 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in U \longmapsto \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \in \mathbb {R} \quad \text { et } \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in U \longmapsto \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \in \mathbb {R}.
$$

2. Considérons la 1-forme $\omega : (x_1, x_2) \in \mathbb{R}^2 \mapsto 2x_2\mathrm{d}x_1 + x_1\mathrm{d}x_2$ . Elle est du type $\omega = \alpha_1\mathrm{d}x_1 + \alpha_2\mathrm{d}x_2$ où les applications $\alpha_1$ et $\alpha_2$ sont définies par 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto 2 x _ {2} \quad \text { et } \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto x _ {1}.
$$

Puisque pour tout $(x_{1},x_{2})\in \mathbb{R}^{2}$ 

$$
\frac {\partial \alpha_ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}) = 2 \quad \text { et } \quad \frac {\partial \alpha_ {2}}{\partial x _ {1}} (x _ {1}, x _ {2}) = 1,
$$

on en déduit qu'il n'existe pas d'application $f \in \mathcal{C}^{2}(\mathbb{R}^{2}, \mathbb{R})$ telle que $\omega = df$ . 

3. La condition (5) est une condition nécessaire pour qu'une 1-forme soit la différentielle d'une application de classe $\mathcal{C}^2$ mais cette condition n'est pas suffisante. Ainsi, la 1-forme 

$$
\omega : (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto - \frac {x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}
$$

s'écrit $\omega = \alpha_{1} \mathrm{~d} x_{1} + \alpha_{2} \mathrm{~d} x_{2}$ où 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto - \frac {x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \quad \text { et } \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}}.
$$

Ces deux applications sont de classe $\mathcal{C}^1$ sur l'ouvert $\mathbb{R}_*^2$ et on $a$ , pour tout $(x_1, x_2) \in \mathbb{R}_*^2$ 

$$
\frac {\partial \alpha_ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}) = \frac {x _ {2} ^ {2} - x _ {1} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}} \quad \mathrm{et} \quad \frac {\partial \alpha_ {2}}{\partial x _ {1}} (x _ {1}, x _ {2}) = \frac {x _ {2} ^ {2} - x _ {1} ^ {2}}{(x _ {1} ^ {2} + x _ {2} ^ {2}) ^ {2}}.\tag{6}
$$

Ces deux dérivées partielles étant égales, on en déduit que la 1-forme $\omega$ vérifie la condition (5). Nous verrons p. 971 qu'il n'existe toutefois pas d'application $f$ de classe $\mathcal{C}^2$ sur $\mathbb{R}^2$ tel que $\omega = \mathrm{d}f$ . La condition (5) n'est donc pas une condition suffisante pour que $\omega$ soit la différentielle d'une application. 

Cette constatation conduit à introduire la définition suivante. 

DÉFINITION 13.7 Soient $U$ un ouvert de $\mathbb{R}^{n}$ et $\omega = \sum_{i=1}^{n} \alpha_{i} \, \mathrm{d}x_{i} \in \Lambda^{1}(U)$ . ✗ Si toutes les applications $\alpha_{i}, i \in \{1, \ldots, n\}$ sont de classe $\mathcal{C}^{1}$ et si 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial \alpha_ {i}}{\partial x _ {j}} = \frac {\partial \alpha_ {j}}{\partial x _ {i}}
$$

alors ω est dite fermée. 

$\mathbf{X}S^{\prime}$ il existe $f\in \mathcal{C}^2 (U,\mathbb{R})$ telle que $w = \mathrm{d}f$ alors $\omega$ est dite exacte. 

## Exemples

1. On a établi p. 959-que la 1-forme $\omega : (x_1, x_2) \in \mathbb{R}^2 \mapsto 2x_2\mathrm{d}x_1 + x_1\mathrm{d}x_2$ n'est pas une 1-forme fermée. On déduit de la proposition 13.7 que $\omega$ n'est pas une 1-forme exacte. 

2. La relation (6) se traduit de la façon suivante : la 1-forme 

$$
\omega : (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}
$$

est une 1-forme fermée. 

3. Considérons la 1-forme $\omega : (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto \alpha_{1} \mathrm{d}x_{1} + \alpha_{2} \mathrm{d}x_{2}$ où 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (2 x _ {1} x _ {2} ^ {3} + 1) \quad \text { et } \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (3 x _ {1} ^ {2} x _ {2} ^ {2} - 2 x _ {2})
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/cf27f0e62e667e9e5a55715a291c603dc9a146d10f6a31922599ee7bb94e7b70.jpg)



Fig. 4 Illustration de la notion d'ouvert étoilé.


Pour tout $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ , on a 

$$
\frac {\partial \alpha_ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}) = 6 x _ {1} x _ {2} ^ {2} \quad \mathrm{et} \quad \frac {\partial \alpha_ {2}}{\partial x _ {1}} (x _ {1}, x _ {2}) = 6 x _ {1} x _ {2} ^ {2}.
$$

Ces deux dérivées partielles étant égales, $\omega$ est une 1-forme fermée. 

La proposition 13.7 peut se reformuler de la manière suivante : si une 1-forme est exacte alors elle est fermée. Comme nous l'avons mentionné, la réciproque est fausse. Néanmoins, moyennant certaines hypothèses sur l'ouvert U, pour une 1-forme sur U de classe $C^{1}$ on a équivalence entre être exacte et être fermée. Afin de formuler une condition sur l'ouvert U, nous allons introduire la notion d'ouvert étoilé. 

DÉFINITION 13.8 (Ouvert étoilé)
Un ouvert U de $\mathbb{R}^n$ est dit étoilé si $\exists \mathbf{a} \in U \quad \forall \mathbf{x} \in U \quad [\mathbf{a}, \mathbf{x}] \subset U,$ où [a, x] = {z ∈ $\mathbb{R}^n$ ; ∃λ ∈ [0, 1], z = a + λ(x - a)} désigne le segment d'extrémités a et x dans $\mathbb{R}^n$ . 

## Remarques

1. On peut interpréter la définition 13.8 de la manière suivante : un ouvert $U$ de $\mathbb{R}^{n}$ est étoilé lorsqu'il contient un point a depuis lequel on peut voir tous les points de l'ouvert (en supposant que les rayons lumineux se propagent en lignes droites, et qu'il n'y a pas de miroir!), voir la figure 4. 

2. Les ouverts étoilés de R correspondent aux intervalles ouverts. Pour tout $n \in N$ , l'ouvert $R^{n}$ est étoilé. 

3. Tout ouvert convexe $^{(30)}$ est un ouvert étoilé. Par contre, la réciproque est fausse : il existe des ouverts qui sont étoilés sans être convexes (voir les exemples qui suivent). 

## Exemples

1. Montrons que l'ouvert $U = \mathbb{R}^2 \setminus \{(x_1, x_2) \in \mathbb{R}^2; x_1 \leqslant 0 \text{ et } x_2 = 0\}$ est un ouvert étoilé. Considérons le point $\mathbf{a} = (1, 0) \in U$ et montrons que pour tout $\mathbf{x} \in U$ on a $[\mathbf{a}, \mathbf{x}] \subset U$ . Il s'agit de montrer que pour tout $\mathbf{x} \in U$ et pour tout $\lambda \in [0, 1]$ , l'élément $\mathbf{z} = \mathbf{a} + \lambda(\mathbf{x} - \mathbf{a})$ appartient à l'ouvert $U$ , voir la figure 5. Notons $\mathbf{x} = (x_1, x_2)$ et $\mathbf{z} = (z_1, z_2)$ ; on a 

$$
z _ {1} = 1 + \lambda (x _ {1} - 1) \quad \text { et } \quad z _ {2} = \lambda x _ {2}.
$$

Montrer que $\mathbf{z} \in U$ revient à prouver que $\mathbf{z} \notin \{(x_1, x_2) \in \mathbb{R}^2; x_1 \leqslant 0 \text{ et } x_2 = 0\}$ c'est-à-dire que $z_1 > 0$ ou que $z_2 \neq 0$ . Pour cela on va utiliser le fait que $\mathbf{x} \in U$ c'est-à-dire que $x_1 > 0$ ou que $x_2 \neq 0$ . 

- Soit $x_{1} > 0$ et dans ce cas $z_{1} = 1 + \lambda (x_{1} - 1) > 1 + (\lambda - 1) \geqslant 0$ donc $z_{1} > 0$ . 

- Soit $x_{2} \neq 0$ et dans ce cas l'égalité $z_{2} = \lambda x_{2}$ implique que $z_{2} \neq 0$ ou bien que $\lambda = 0$ mais dans ce dernier cas, $z_{1} = 1 > 0$ . 

Dans tous les cas, on en déduit que $z_{1}>0$ ou que $z_{2}\neq0$ , c'est-à-dire que $\mathbf{z}\in U$ et par conséquent que l'ouvert $U$ est étoilé. 

Cet ouvert U fournit un exemple d'ouvert étoilé qui n'est pas convexe. Pour montrer que U n'est pas convexe, il suffit de déterminer deux éléments b et c de U tels que le segment $[b,c]$ ne soit pas inclus dans U. En s'inspirant de la figure 5, on pose $\mathbf{b}=(-1,1)$ et $\mathbf{c}=(-1,-1)$ (on vérifie aisément que $(\mathbf{b},\mathbf{c})\in U^{2}$ ). Le point $\mathbf{b}+\frac{1}{2}(\mathbf{c}-\mathbf{b})=(-1,0)$ est un élément du segment $[b,c]$ qui n'est pas dans l'ouvert U, ce qui montre que U n'est pas convexe. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/cc19f59c07d12a258b4ee6af9c01563a39fa7181d9bbf2dfd295ed6cb348590f.jpg)



Fig. 5 Illustration de la situation considérée.


2. Montrons que l'ouvert $U = \mathbb{R}^2 \setminus \{\mathbf{0}\}$ n'est pas un ouvert étoilé. Il s'agit de montrer que $^{(31)}$ 

$$
\forall \mathbf {a} \in U \quad \exists \mathbf {x} \in U \quad [ \mathbf {a}, \mathbf {x} ] \not \subseteq U.
$$

Pour $\mathbf{a} \in U$ , en choisissant $\mathbf{x} = -\mathbf{a}$ , on a $\mathbf{x} \in U$ et $\mathbf{0} \in [\mathbf{a}, \mathbf{x}]$ mais $\mathbf{0} \notin U$ . Par conséquent $[\mathbf{a}, \mathbf{x}] \not\subseteq U$ , ce qui prouve que l'ouvert $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ n'est pas étoilé. 

THÉORÈME 13.1 (Théorème de Poincaré)
Si U est un ouvert étoilé alors toute 1-forme fermée sur U est une 1-forme exacte. 

Démonstration Soit $\omega = \sum_{i=1}^{n} \alpha_i \, dx_i$ une 1-forme fermée sur un ouvert étoilé $U$ de $\mathbb{R}^n$ . Les applications $\alpha_i$ sont de classe $\mathcal{C}^1$ et vérifient $^{(32)}$ 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \frac {\partial \alpha_ {i}}{\partial x _ {j}} = \frac {\partial \alpha_ {j}}{\partial x _ {i}}.
$$

Pour montrer que $\omega$ est une 1-forme exacte, il faut exhiber une fonction $f$ telle que $\mathrm{d}f = \omega$ . L'unicité de la décomposition $^{(33)}$ d'une 1-forme selon la famille $\{\mathrm{d}x_1, \ldots, \mathrm{d}x_n\}$ , indique que la fonction $f$ recherchée est telle que 

$$
\forall i \in \{1, \dots , n \} \frac {\partial f}{\partial x _ {i}} = \alpha_ {i}.\tag{7}
$$

Par hypothèse, l'ouvert U est étoilé donc il existe $a \in U$ tel que pour tout élément $x \in U$ on ait $[a, x] \subset U$ . Cela implique que pour tout $t \in [0, 1]$ on a $\mathbf{a} + t(\mathbf{x} - \mathbf{a}) \in U$ . Par conséquent la fonction 

$$
f: \mathbf {x} \in U \longmapsto \int_ {0} ^ {1} \sum_ {j = 1} ^ {n} (x _ {j} - a _ {j}) \alpha_ {j} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})) \mathrm{d} t
$$

est bien définie sur $U$ . Nous allons vérifier que cette application satisfait $\mathrm{d}f = \omega$ en montrant que $f$ vérifie la relation (7). 

Soit $i \in \{1, \ldots, n\}$ fixé; pour tout $\mathbf{x} \in U$ on a 

$$
\frac {\partial f}{\partial x _ {i}} (\mathbf {x}) = \int_ {0} ^ {1} \sum_ {j = 1} ^ {n} \frac {\partial}{\partial x _ {i}} \left(\left(x _ {j} - a _ {j}\right) \alpha_ {j} (\mathbf {a} + t (\mathbf {x} - \mathbf {a}))\right) d t.
$$

Pour $(i,j)\in \{1,\ldots ,n\} ^2$ et $t\in [0,1]$ , calculons 

$$
A _ {i, j} (t) = \frac {\partial}{\partial x _ {i}} \left(\left(x _ {j} - a _ {j}\right) \alpha_ {j} (\mathbf {a} + t (\mathbf {x} - \mathbf {a}))\right).
$$

Si $i \neq j$ , on a $A_{i,j}(t) = (x_j - a_j)\frac{\partial}{\partial x_i}\left(\alpha_j(\mathbf{a} + t(\mathbf{x} - \mathbf{a}))\right)$ et la formule de dérivation des applications composées indique que 

$$
A _ {i, j} (t) = \left(x _ {j} - a _ {j}\right) t \frac {\partial \alpha_ {j}}{\partial x _ {i}} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})).
$$

Si $i = j$ alors en utilisant la formule de dérivation d'un produit, on obtient 

$$
A _ {i, i} (t) = \alpha_ {i} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})) + (x _ {i} - a _ {i}) t \frac {\partial \alpha_ {j}}{\partial x _ {i}} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})).
$$

POINCARÉ, Henri (1854, Nancy - 1912, Paris). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/16c09465-f498-43bd-9abd-2e4c3810bc4b/d272b238b940767f3a9f03e2f21db72b3d8ed9013cba6e31563cf99e7f70926e.jpg)


Henri Poincaré est connu pour ses travaux sur les formes différentielles mais également pour ses études sur la stabilité du système solaire et pour ses réflexions sur les fondements des sciences. En 30 ans, il a publié une trentaine d'ouvrages, et près de 500 notes, articles ou longs mémoires. Ses travaux ont changé totalement le paysage mathématique de son époque. Il a révolutionné l'étude des équations différentielles par ses études qualitatives de solutions. Son cousin Raymond Poincaré fut Président de la République Française de 1913 à 1920. 

On en déduit que 

$$
\frac {\partial f}{\partial x _ {i}} (\mathbf {x}) = \int_ {0} ^ {1} \Bigl (\alpha_ {i} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})) + \sum_ {j = 1} ^ {n} (x _ {j} - a _ {j}) t \left. \frac {\partial \alpha_ {j}}{\partial x _ {i}} (\mathbf {a} + t (\mathbf {x} - \mathbf {a}))\right) \mathrm{d} t.\tag{8}
$$

Par ailleurs, l'application $g: t \in [0,1] \mapsto t \alpha_i(\mathbf{a} + t(\mathbf{x} - \mathbf{a}))$ est différentiable et on a 

$$
g ^ {\prime} (t) = \alpha_ {i} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})) + \sum_ {j = 1} ^ {n} (x _ {j} - a _ {j}) t \frac {\partial \alpha_ {i}}{\partial x _ {j}} (\mathbf {a} + t (\mathbf {x} - \mathbf {a})).\tag{9}
$$

Puisque $\omega$ est une 1-forme fermée, on a $\frac{\partial\alpha_i}{\partial x_j} = \frac{\partial\alpha_j}{\partial x_i}$ pour tout $(i,j)\in \{1,\ldots ,n\} ^2$ et les relations (8) et (9) indiquent que pour tout $i\in \{1,\ldots n\}$ 

$$
\frac {\partial f}{\partial x _ {i}} (\mathbf {x}) = \int_ {0} ^ {1} g ^ {\prime} (t) \mathrm{d} t = g (1) - g (0) = \alpha_ {i} (\mathbf {x}).
$$

L'application f satisfait donc la relation (7), ce qui permet de conclure que la forme différentielle $\omega$ est exacte. 

Remarque Plus généralement, le théorème de Poincaré est vrai pour des ouverts appelés ouverts contractiles. Un ouvert U est dit contractile s'il existe un élément p de U et une application continue $r: U \times [0,1] \to U$ vérifiant pour tout $x \in U$ les relations $r(\mathbf{x}, 0) = \mathbf{x}$ et $r(\mathbf{x}, 1) = \mathbf{p}$ . La démonstration du théorème de Poincaré sous cette hypothèse est plus difficile mais l'idée reste la même : trouver une « primitive » de la 1-forme $\omega$ . 

Exemple Nous avons vu p. 960 que la 1-forme 

$$
\omega : (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}
$$

est une 1-forme fermée mais nous avons vu p. 962 que l'ouvert $\mathbb{R}_*^2$ n'est pas un ouvert étoilé. On ne peut donc pas utiliser le théorème de Poincaré. Nous verrons ultérieurement que la 1-forme $\omega$ sur $\mathbb{R}_*^2$ n'est pas exacte. Par contre, nous avons vu p. 962 que l'ouvert $U = \mathbb{R}^2 \setminus D$ où $D = \{(x_1,0) ; x_1 \leqslant 0\}$ est un ouvert étoilé. Par conséquent, si on s'intéresse à la restriction de la 1-forme $\omega$ à $U$ alors, d'après le théorème de Poincaré, il existe une application $f$ de $U$ dans $\mathbb{R}$ telle que $df = \omega$ sur $U$ . 

On notera que le théorème de Poincaré assure l'existence d'une application $f$ telle que $\omega = \mathrm{d}f$ mais ne donne pas l'application $f$ de façon explicite $^{(34)}$ . Dans le cas considéré ici, on peut vérifier que $^{(35)}$ l'application 

$$
f: (x _ {1}, x _ {2}) \in U \longmapsto \left\{ \begin{array}{c l} \arctan (x _ {2} / x _ {1}) & \text {si} x _ {1} \neq 0 \\ \pi / 2 & \text {si} x _ {1} = 0 \text {et} x _ {2} > 0 \\ - \pi / 2 & \text {si} x _ {1} = 0 \text {et} x _ {2} <   0 \end{array} \right.
$$

satisfait $\omega = \mathrm{d}f$ . 

## Application à l'étude de solutions d'équations différentielles

L'introduction des 1-formes différentielles et du théorème de Poincaré permet d'étudier certaines équations différentielles non linéaires. Considérons deux applications $\alpha_{1}$ et $\alpha_{2}$ de classe $\mathcal{C}^{1}$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ ; résoudre l'équation différentielle 

$$
\alpha_ {1} (x, y) y ^ {\prime} + \alpha_ {2} (x, y) = 0\tag{10}
$$

sur $\mathbb{R}$ consiste à déterminer les applications $y: x \in \mathbb{R} \mapsto y(x) \in \mathbb{R}$ de classe $\mathcal{C}^1$ telles que pour tout $x \in \mathbb{R}$ on ait $\alpha_1(x, y(x)) y'(x) + \alpha_2(x, y(x)) = 0$ . Remarquons que s'il existe une application $f \in \mathcal{C}^1(\mathbb{R}^2, \mathbb{R})$ telle que 

$$
\alpha_ {1} = \frac {\partial f}{\partial x} \quad \text { et } \quad \alpha_ {2} = \frac {\partial f}{\partial y}
$$

alors l'équation différentielle (10) est équivalente à $\frac{d}{dx}(f(x,y(x))) = 0$ , c'est-à-dire équivalente à $f(x,y(x)) = C$ où $C$ est une constante réelle. Autrement dit, si la 1-forme définie sur $\mathbb{R}^2$ par $\omega = \alpha_1\mathrm{d}y + \alpha_2\mathrm{d}x$ est une 1-forme exacte, alors les solutions de l'équation (10) vérifient une relation du type $f(x,y(x)) = C$ où $C$ est une constante réelle. Illustrons ce résultat par un exemple. 

Considérons l'équation différentielle suivante : 

$$
(3 x ^ {2} y ^ {2} - 2 y) y ^ {\prime} + 2 x y ^ {3} + 1 = 0 \quad \forall x \in \mathbb {R}\tag{11}
$$

et introduisons la 1-forme $\omega$ définie sur $\mathbb{R}^2$ par 

$$
\omega (x, y) = \left(2 x y ^ {3} + 1\right) \mathrm{d} x + \left(3 x ^ {2} y ^ {2} - 2 y\right) \mathrm{d} y.
$$

Cette 1-forme $\omega$ est fermée $^{(36)}$ et, puisque $\mathbb{R}^2$ est un ouvert étoilé, le théorème de Poincaré assure que la 1-forme $\omega$ est une 1-forme exacte : il existe donc une application $f \in \mathcal{C}^1(\mathbb{R}^2, \mathbb{R})$ telle que $\omega = \mathrm{d}f$ . Pour tout $(x, y) \in \mathbb{R}^2$ on a 

$$
\left\{ \begin{array}{l} \frac {\partial f}{\partial x} (x, y) = 2 x y ^ {3} + 1, \\ \frac {\partial f}{\partial x} (x, y) = 3 x ^ {2} y ^ {2} - 2 y. \end{array} \right.\tag{12}
$$

Pour que $f$ vérifie la première de ces deux relations il faut et il suffit qu'il existe une application $g \in \mathcal{C}^1(\mathbb{R}, \mathbb{R})$ telle que pour tout $(x, y) \in \mathbb{R}^2$ on ait $f(x, y) = x^2y^3 + x + g(y)$ . En reportant cette relation dans la seconde relation du système (12), on en déduit que pour tout $y \in \mathbb{R}$ on a $g'(y) = -2y$ , c'est-à-dire $g(y) = k - y^2$ où $k$ est une constante réelle. Les applications $f$ telles que $\mathrm{d}f = \omega$ sont donc les applications $f: (x, y) \in \mathbb{R}^2 \mapsto x^2y^3 + x + k - y^2$ où $k$ est une constante réelle. Si $y$ est une solution de l'équation différentielle (11) alors on a $\mathrm{d}f = 0$ . Cela implique que $f$ est constante et donc que pour tout $x \in \mathbb{R}$ on a 

$$
x ^ {2} y (x) ^ {3} + x + y (x) ^ {2} = C \quad \text { où   } C \text {   est   une   constante   réelle. }\tag{13}
$$

Cette méthode ne fournit pas de solution de l'équation différentielle mais permet d'obtenir des informations qualitatives sur d'éventuelles solutions. Ainsi, considérons une solution $y$ de l'équation différentielle (11) telle que $y(0) = 0$ . D'après la relation (13), pour tout $x \in \mathbb{R}$ on a $x^2 y(x)^3 + x + y(x)^2 = 0$ . On peut aussi établir que cette solution $y$ ne s'annulera jamais ailleurs qu'en $x = 0$ puisque si $y(x) = 0$ alors $x^2 y(x)^3 + x + y(x)^2 = x = 0$ . 

Exercice 13.5 Montrer que les solutions sur $\mathbb{R}$ de l'équation différentielle 

$$
3 x ^ {2} y + (x ^ {3} - \sin (y)) y ^ {\prime} = 0
$$

vérifient, pour tout $x \in R$ , la relation $x^{3}y(x) + \cos(y(x)) = C$ où C est une constante réelle. En déduire que toute solution sur R de cette équation a pour limite 0 en $+\infty$ et en $-\infty$ . 

## 13.2.2 Utilisation du formalisme des 1-formes en physique

Étant donné une application $f$ de $\mathbb{R}^{n}$ dans $\mathbb{R}$ de classe $\mathcal{C}^{1}$ et un vecteur $\mathbf{h} = (h_{1},\ldots,h_{n})\in\mathbb{R}^{n}$ , notons $\delta f=f(\mathbf{x}+\mathbf{h})-f(\mathbf{x})$ un accroissement des valeurs prises par $f$ autour d'un élément $\mathbf{x}=(x_{1},\ldots,x_{n})\in\mathbb{R}^{n}$ . Il est important de remarquer que $\delta f$ est un nombre réel qui, malgré sa notation, dépend de $\mathbf{x}$ et de $\mathbf{h}$ . Considérons aussi, pour ces valeurs de $\mathbf{x}$ et de $\mathbf{h}$ , les accroissements $\delta x_{i}=(x_{i}+h_{i})-x_{i}=h_{i}$ pour $i\in\{1,\ldots n\}$ . 

La formule de Taylor $^{(37)}$ à l'ordre 1 pour l'application f au voisinage de x s'écrit : 

$$
f (\mathbf {x} + \mathbf {h}) - f (\mathbf {x}) = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} (\mathbf {x}) h _ {j} + \mathcal {O} _ {\mathbf {0}} (\| \mathbf {h} \|).
$$

Avec les notations précédentes, on en déduit que l'on peut approcher $\delta f$ par 

$$
\boxed {\delta f \approx \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} (\mathbf {x}) \delta x _ {j}.}\tag{14}
$$

Dans cette approximation, l'erreur commise est de l'ordre de $\max_{i\in\{1,\ldots,n\}}(\delta x_i^2)$ . 

On ne confondra pas la relation (14) avec la relation (4) obtenue à la p. 957. La relation (14) est une valeur approchée de l'écart entre deux nombres réels alors que la relation (4) est une égalité entre deux 1-formes. 

Illustrons l'utilisation possible de la relation (14) par quelques exemples. 

✗ Considérons un circuit électrique ayant une résistance ohmique R, une inductance propre L et un condensateur de capacité C. Lorsque la résistance R est suffisamment petite, ce circuit est responsable d'oscillations électriques amorties. Plus précisément, lorsque $R < 2\sqrt{L/C}$ la pseudo-période des oscillations s'exprime par : 

$$
T = 4 \pi L \sqrt {\frac {C}{4 L - C R ^ {2}}}.
$$

Par exemple, pour $R=120\ \Omega$ , $L=0,1\ H$ et $C=2\times10^{-5}\ F$ , des oscillations amorties de période $T\approx16,79\times10^{-3}\ s$ se développent. 

Un expérimentateur sait que la résistance, l'inductance et la capacité de son système électrique subissent les variations relatives suivantes : 

$$
\frac {\delta R}{R} = 1 0 ^ {- 2}, \quad \frac {\delta L}{L} = - 1 0 ^ {- 2} \quad \mathrm{et} \quad \frac {\delta C}{C} = 1 0 ^ {- 2},
$$

et il veut en déduire la variation relative de la pseudo-période T. Définissons l'application 

$$
T: (L, C, R) \in U \longmapsto 4 \pi L \sqrt {\frac {C}{4 L - C R ^ {2}}}
$$

où $U$ est l'ouvert de $\mathbb{R}^3$ défini par 

$$
U = \left\{(L, C, R) \in \mathbb {R} ^ {3}; L > 0, C > 0, R > 0 \text {et} 4 L - C R ^ {2} > 0 \right\}.
$$

Lors de l'exercice 13.4, il a été montré que pour tout $\mathbf{x} = (L, C, R) \in U$ on a 

$$
\frac {\mathrm{d} T _ {\mathbf {x}}}{T (\mathbf {x})} = \left(\frac {1}{L} - \frac {2}{4 L - C R ^ {2}}\right) \mathrm{d} L + \left(\frac {1}{2 C} + \frac {R ^ {2}}{2 (4 L - C R ^ {2})}\right) \mathrm{d} C + \frac {C R}{4 L - C R ^ {2}} \mathrm{d} R.
$$

En utilisant les notations introduites au début de cette partie, on en déduit 

$$
\frac {\delta T}{T} \approx \left(1 - \frac {2 L}{4 L - C R ^ {2}}\right) \frac {\delta L}{L} + \left(\frac {1}{2} + \frac {C R ^ {2}}{2 (4 L - C R ^ {2})}\right) \frac {\delta C}{C} + \frac {C R ^ {2}}{4 L - C R ^ {2}} \frac {\delta R}{R},
$$

ce qui fourni pour valeur approchée : $\frac{\delta T}{T} \approx 5, 14 \times 10^{-2}$ . 

Cet exemple montre comment, à partir d'une loi physique (donnant ici la pseudo-période des oscillations en fonction des paramètres R, C et L), on peut obtenir des informations sur des petites variations. Inversement, à partir d'observations ou de mesures physiques, on peut obtenir une loi décrivant un phénomène physique. Illustrons cette approche par un exemple. 

✗ Un physicien sait que pour de petites variations $\delta V$ du volume et $\delta\theta$ de la température d'un gaz, la variation de pression $\delta P$ obéit à la loi suivante (R étant une constante fixée): 

$$
\delta P = - \frac {\mathcal {R} \theta}{V ^ {2}} \left(1 + \frac {4}{V}\right) \delta V + \frac {\mathcal {R}}{V} \left(1 + \frac {2}{V}\right) \delta \theta .\tag{15}
$$

Il sait aussi que lorsque le volume devient très grand, la pression tend à devenir nulle. À partir de ces informations, il voudrait établir une relation $P = f(V, \theta)$ exprimant la valeur de la pression $P$ en fonction du volume $V$ et de la température $\theta$ . La relation (14) indique que la relation (15) exprime le fait que l'application $f$ doit vérifier 

$$
\frac {\partial f}{\partial V} (V, \theta) = - \frac {\mathcal {R} \theta}{V ^ {2}} \left(1 + \frac {4}{V}\right) \quad \mathrm{et} \quad \frac {\partial f}{\partial \theta} (V, \theta) = \frac {\mathcal {R}}{V} \left(1 + \frac {2}{V}\right).\tag{16}
$$

De la deuxième relation dans (16), on déduit que $f$ est de la forme 

$$
f (V, \theta) = \frac {\mathcal {R} \theta}{V} \left(1 + \frac {2}{V}\right) + g (V),
$$

où g est une fonction de classe $C^{1}$ sur R. En reportant dans la première relation de (16), on en déduit que pour tout $V \in R$ on a $g'(V) = 0$ , donc que g est une constante. La valeur de cette constante C se calcule en utilisant l'hypothèse $\lim_{V \to +\infty} f(V, \theta) = 0$ . On obtient C = 0 et on en conclut que la pression du gaz dépend du volume et de la température de la manière suivante : 

$$
f (V, \theta) = \frac {\mathcal {R} \theta}{V} \left(1 + \frac {2}{V}\right).
$$

## 13.2.3 Circulation d'une 1-forme

Intéressons-nous maintenant à la façon d'intégrer une 1-forme. Considérons une application continue $\alpha$ d'un ouvert $U$ de $\mathbb{R}^n$ à valeurs dans $\mathbb{R}^n$ et une courbe paramétrée $C$ de $\mathbb{R}^n$ incluse dans $U$ et paramétrée par une application $\varphi \in C^1([a,b],U)$ . Dans la section 13.1.1, nous avons défini l'intégrale curviligne $\int_C\alpha \cdot \mathrm{d}\mathbf{x}$ de l'application $\alpha$ le long de $C$ de la façon suivante : 

$$
\int_ {C} \boldsymbol {\alpha} \cdot \mathrm{d} \mathbf {x} = \int_ {a} ^ {b} \boldsymbol {\alpha} (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t.
$$

À cette application $\alpha : \mathbf{x} \in U \mapsto (\alpha_1(\mathbf{x}), \ldots, \alpha_n(\mathbf{x})) \in \mathbb{R}^n$ on peut associer la 1-forme $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ et la proposition 13.6 indique que l'application qui à $\alpha$ associe $\omega$ est bijective. Cette observation conduit à définir l'intégrale d'une 1-forme de la manière suivante. 

DÉFINITION 13.9 Soient U un ouvert de $\mathbb{R}^n$ , C une courbe paramétrée de $\mathbb{R}^n$ de classe $C^1$ incluse dans U et $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ une 1-forme continue sur U. On appelle circulation de la 1-forme $\omega$ le long de la courbe C, le réel $\int_C \omega = \int_C \alpha \cdot \mathrm{d}\mathbf{x},$ où $\int_C \alpha \cdot \mathrm{d}\mathbf{x}$ désigne l'intégrale curviligne de $\alpha: \mathbf{x} \in U \mapsto (\alpha_1(\mathbf{x}), \ldots, \alpha_n(\mathbf{x}))$ le long de la courbe C. 

## Exemples

1. Considérons la 1-forme $\omega : (x_1, x_2) \in \mathbb{R}^2 \mapsto x_1 \, \mathrm{d}x_1 + x_2 \, \mathrm{d}x_2$ , et calculons la circulation de cette 1-forme le long de l'ellipse $C$ paramétrée par l'application $\varphi : t \in [0, 2\pi] \mapsto (2\cos(t), \sin(t))$ qui est de classe $\mathcal{C}^1$ . La 1-forme $\omega$ s'écrit $\omega = \alpha_1 \, \mathrm{d}x_1 + \alpha_2 \, \mathrm{d}x_2$ où $\alpha_1 : (x_1, x_2) \in \mathbb{R}^2 \mapsto x_1$ et $\alpha_2 : (x_1, x_2) \in \mathbb{R}^2 \mapsto x_2$ et en notant $\alpha$ l'application de $\mathbb{R}^2$ dans $\mathbb{R}^2$ dont les composantes sont $\alpha_1$ et $\alpha_2$ , on obtient : 

$$
\begin{array}{l} \int_ {C} \omega = \int_ {C} \alpha \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {2 \pi} \alpha (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {2 \pi} \binom{\alpha_ {1} (\varphi (t))}{\alpha_ {2} (\varphi (t))} \cdot \binom{- 2 \sin (t)}{\cos (t)} \mathrm{d} t \\ \qquad = \int_ {0} ^ {2 \pi} \binom{2 \cos (t)}{\sin (t)} \cdot \binom{- 2 \sin (t)}{\cos (t)} \mathrm{d} t = \int_ {0} ^ {2 \pi} - 3 \cos (t) \sin (t) \mathrm{d} t \\ \qquad = \int_ {0} ^ {2 \pi} - \frac {3}{2} \sin (2 t) \mathrm{d} t = \left[ \frac {3}{4} \cos (2 t) \right] _ {0} ^ {2 \pi} = 0. \end{array}
$$

2. Considérons la 1-forme définie sur $\mathbb{R}_*^2$ par 

$$
\omega : (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2},
$$

et calculons la circulation de cette 1-forme le long du cercle $C$ de centre $\mathbf{0}$ et de rayon 1. Notons que le cercle $C$ est une courbe incluse dans l'ouvert $\mathbb{R}_{*}^{2}$ qui peut être paramétrée par l'application $\varphi : t \in [0, 2\pi] \mapsto (\cos(t), \sin(t))$ qui est de classe $\mathcal{C}^{1}$ . La 1-forme $\omega$ s'écrit $\omega = \alpha_{1} \, dx_{1} + \alpha_{2} \, dx_{2}$ où 

$$
\alpha_ {1}: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto - \frac {x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \quad \text {et} \quad \alpha_ {2}: (x _ {1}, x _ {2}) \in \mathbb {R} _ {*} ^ {2} \longmapsto \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}}
$$

et en notant $\alpha$ l'application de $\mathbb{R}_*^2$ dans $\mathbb{R}^2$ dont les composantes sont $\alpha_1$ et $\alpha_2$ , on obtient 

$$
\int_ {C} \omega = \int_ {C} \alpha \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {2 \pi} \alpha (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {2 \pi} \binom{\alpha_ {1} (\varphi (t))}{\alpha_ {2} (\varphi (t))} \cdot \binom{- \sin (t)}{\cos (t)} \mathrm{d} t.
$$

Pour tout $t \in [0, 2\pi]$ on a $\alpha_1(\varphi(t)) = -\sin(t)$ et $\alpha_2(\varphi(t)) = \cos(t)$ de sorte que 

$$
\int_ {C} \omega = \int_ {0} ^ {2 \pi} \left(\sin (t) ^ {2} + \cos (t) ^ {2}\right) \mathrm{d} t = \int_ {0} ^ {2 \pi} 1 \mathrm{d} t = 2 \pi .
$$

Les notions de formes différentielles fermées et exactes, et la distinction faite entre elles peuvent sembler assez abstraites. Le rôle particulier joué par les 1-formes exactes et fermées s'éclaire lorsque l'on s'intéresse à la circulation de 1-formes le long d'une courbe de $\mathbb{R}^n$ . Si $\omega$ est une 1-forme exacte sur un ouvert $U$ de $\mathbb{R}^n$ alors $\omega = \mathrm{d}f$ où $f$ est une application de $U$ dans $\mathbb{R}$ . Cette 1-forme a pour décomposition dans la famille $\{\mathrm{d}x_1, \ldots, \mathrm{d}x_n\}$ : 

$$
\mathrm{d} f = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} \mathrm{d} x _ {j} = \nabla f \cdot \mathrm{d} \mathbf {x},
$$

de sorte que la circulation de $df$ le long d'une courbe $C$ correspond à l'intégrale de l'application $\nabla f$ le long de $C$ . On déduit de la proposition 13.2 le résultat suivant. 

PROPOSITION 13.8 Soient U un ouvert de $\mathbb{R}^n$ , $C$ une courbe paramétrée de $\mathbb{R}^n$ de classe $\mathcal{C}^1$ , incluse dans $U$ , d'extrémités $A$ et $B$ , et f une application de $U$ dans $\mathbb{R}^n$ de classe $\mathcal{C}^1$ . On a $\int_C \mathrm{d}f = f(B) - f(A)$ . 

La proposition 13.8 indique que si $\omega$ est une 1-forme exacte alors sa circulation le long d'une courbe paramétrée $C$ de classe $\mathcal{C}^1$ ne dépend que des extrémités de la courbe. En particulier la circulation de cette 1-forme exacte $\omega$ sur une autre courbe paramétrée de classe $\mathcal{C}^1$ ayant les mêmes extrémités est égale à la circulation de $\omega$ le long de $C$ . 

Les lois de la physique affirment qu'une particule de charge élémentaire $e$ immergée dans un champ électrique $\mathbf{E}$ subit une force $\mathbf{F}$ (force dite électrostatique ou force de Coulomb) donnée par la relation $\mathbf{F} = e\mathbf{E}$ . Le champ électrique $\mathbf{E}$ « dérive d'un potentiel » ce qui signifie qu'il existe une application $V$ telle que $\mathbf{E} = \nabla V$ . L'application $V$ est appelé le potentiel électrique et s'exprime en volts. En vertu de la proposition 13.8, on en déduit que le travail de la force électrostatique ne dépend pas du trajet de la particule. 

## Remarques

1. On peut symboliquement écrire la relation $\int_{C} \mathrm{d}f = f(B) - f(A)$ sous la forme 

$$
\int_ {C} \mathrm{d} f = \int_ {\partial C} f\tag{17}
$$

où $\partial C$ désigne les extrémités de $C$ qui correspondent ici aux deux points $A$ et $B$ . On verra ultérieurement qu'une telle notation est justifiée par des résultats plus généraux. 

2. Si $U$ est un ouvert de $\mathbb{R}$ et $C$ le segment $[a, b]$ alors la relation (17) s'écrit 

$$
\int_ {a} ^ {b} f ^ {\prime} (x) \mathrm{d} x = f (b) - f (a).
$$

Cette relation permet de relier une donnée sur un intervalle à une donnée sur le bord de cet intervalle. On peut en donner différentes interprétations en physique : si $f$ représente la température le long d'un fil métallique alors $f'$ représente la variation de température ; si $f'$ représente la densité d'une barre en fonction de la position alors $f(b) - f(a)$ représente le poids total de la barre, etc. Il est intéressant de remarquer que dans ces exemples, $f$ et $f'$ sont exprimées dans des unités différentes; ainsi un changement de paramétrage modifiera la valeur de $f'$ mais pas celle de $f$ . Un changement de paramétrage fréquent est un changement d'unité. Par exemple, le poids d'une barre ne dépend pas de l'unité de longueur choisie mais il n'en est pas de même pour la densité : on n'obtient pas le même résultat selon qu'on l'exprime en g·m $^{-1}$ ou en g·cm $^{-1}$ . La raison profonde de ces différences est que ce n'est pas l'objet $f'$ qui est adapté à ce type de calcul mais l'objet $f'$ dx qui est une forme différentielle. 

3. Si on change l'orientation de la courbe (par exemple en choisissant un paramétrage équivalent mais non O-équivalent) alors la valeur de $\int_{C} df$ change de signe: $\int_{C} df = f(\mathbf{A}) - f(\mathbf{B})$ . Rigoureusement, dans la formule (17) on doit orienter le bord $\partial C$ en fonction de l'orientation de C : orienter $\partial C$ revient ici à affecter les valeurs +1 ou -1 aux deux extrémités. 

La proposition 13.8 fournit un moyen d'établir qu'une 1-forme n'est pas exacte. En effet, si une 1-forme $\omega \in \Lambda^{1}(U)$ est exacte alors il existe une application $f \in \mathcal{C}(U, \mathbb{R})$ telle que $\omega = \mathrm{d}f$ et par conséquent la circulation de $\omega$ le long de toute courbe fermée incluse dans $U$ doit être nulle. 

COROLLAIRE 13.1 Soient U un ouvert de $\mathbb{R}^{n}$ et $\omega$ une 1-forme sur $U$ . Si il existe une courbe fermée $C$ incluse dans $U$ pour laquelle $\int_{C} \omega \neq 0$ alors $\omega$ n'est pas exacte. 

## Exemples

1. Considérons sur l'ouvert $U = \mathbb{R}_*^2$ la 1-forme définie par 

$$
\omega (x _ {1}, x _ {2}) = \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}.
$$

D'après l'exemple de la p. 969, la circulation de $\omega$ le long du cercle $C$ de centre $(0,0)$ et de rayon 1 (qui est une courbe fermée incluse dans $U$ ) n'est pas nulle. Par conséquent la 1-forme $\omega$ n'est pas exacte $^{(38)}$ . 

2. La 1-forme $\omega : (x_1, x_2) \in \mathbb{R}^2 \mapsto x_1 \, \mathrm{d}x_1 + x_2 \, \mathrm{d}x_2$ est une 1-forme exacte puisqu'on a $\omega = \mathrm{d}f$ où $f$ est l'application $f : (x_1, x_2) \in \mathbb{R}^2 \mapsto \frac{1}{2}(x_1^2 + x_2^2)$ . D'après la réciproque du corollaire 13.1, on en déduit que pour toute courbe fermée de $\mathbb{R}^2$ on aura $\int_C \omega = 0$ . Dans le cas où la courbe $C$ est l'ellipse dont un paramétrage est $\varphi : t \in [0, 2\pi] \mapsto (2\cos(t), \sin(t))$ , on retrouve le résultat obtenu p. 969. 

La proposition 13.8 admet également le corollaire suivant. 

COROLLAIRE 13.2 Soient U un ouvert étoilé de $\mathbb{R}^{n}$ , $C$ une courbe fermée de $\mathbb{R}^{n}$ incluse dans $U$ et $\omega$ une 1-forme fermée sur $U$ . On a 

$$
\int_ {C} \omega = 0.
$$

Démonstration D'après le théorème de Poincaré, U étant un ouvert étoilé, on sait que la forme fermée $\omega$ est une forme exacte. Par conséquent il existe une application f telle que $\omega = df$ . La courbe C est fermée donc d'après la proposition 13.8, on en déduit que $\int_{C}\omega = \int_{C} df = 0$ . ☐ 

Exemple Considérons à nouveau sur l'ouvert $U = R_{*}^{2}$ la 1-forme 

$$
\omega (x _ {1}, x _ {2}) = \frac {- x _ {2}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {1} + \frac {x _ {1}}{x _ {1} ^ {2} + x _ {2} ^ {2}} \mathrm{d} x _ {2}.
$$

On a vu p. 960 que cette 1-forme est fermée. L'ouvert $U$ n'étant pas un ouvert étoilé, on ne peut pas appliquer le corollaire 13.2. Par contre si on restreint la 1-forme $\omega$ à un ouvert $V$ étoilé inclus dans $U$ alors le corollaire 13.2 indique que $\int_{C}\omega=0$ pour toute courbe $C$ incluse dans $V$ . Considérons par exemple le cercle de centre (2,0) et de rayon 1. Ce cercle est contenu dans l'ouvert $V=\{(x_{1},x_{2})\in\mathbb{R}^{2}; x_{1}\neq0\}$ qui est un ouvert étoilé inclus dans $U$ . Ainsi $\int_{C}\omega=0$ . 

## 13.3 Intégrale de surface

## 13.3.1 Intégrer sur une surface

On se donne une application continue $f$ d'un ouvert $U$ de $\mathbb{R}^{n}$ ( $n \geqslant 2$ ) à valeurs dans $\mathbb{R}^{n}$ (une telle application est qualifiée de champ de vecteurs sur $U$ ) et $S$ une surface paramétrée de classe $\mathcal{C}^{1}$ de $\mathbb{R}^{n}$ représentée par une nappe $\varphi$ de classe $\mathcal{C}^{1}$ sur un sous-ensemble $K$ de $\mathbb{R}^{2}$ à valeurs dans $U$ . 

En chaque point $M = \varphi(u, v)$ de la surface $S$ , le vecteur $f(\varphi(u, v)) \in \mathbb{R}^n$ correspond à la valeur prise par l'application $f$ en $M \in U$ . Lorsque le produit vectoriel des deux vecteurs $\frac{\partial \varphi}{\partial u}(u, v)$ et $\frac{\partial \varphi}{\partial v}(u, v)$ est non nul, il permet de définir $^{(39)}$ un vecteur normal $\mathbf{N}(u, v)$ à la surface $S$ au point $M$ . On peut ainsi considérer l'application 

$$
\xi : (u, v) \in K \longmapsto f (\varphi (u, v)) \cdot \mathbf {N} (u, v) \in \mathbb {R},
$$

qui à un couple de paramètres $(u,v)$ associe le produit scalaire des deux vecteurs $f(\varphi(u,v))$ et $\mathbf{N}(u,v)$ . Si on suppose de plus que la surface S est orientable alors l'application $\xi$ de K dans R est continue $^{(40)}$ et par conséquent Riemann-intégrable sur K. Ces considérations conduisent à introduire la définition suivante. 

DÉFINITION 13.10 (Intégrale de surface)
Soient U un ouvert de $\mathbb{R}^n$ , f une application de U dans $\mathbb{R}^n$ continue et S une surface paramétrée, orientée, de classe $\mathcal{C}^1$ , dont un paramétrage est $\varphi \in \mathcal{C}^1(K,U)$ où K désigne un sous-ensemble de $\mathbb{R}^2$ . On appelle intégrale de f sur la surface S et on note $\int_S f \cdot ds$ l'intégrale $\int_K f(\varphi(u,v)) \cdot \mathbf{N}(u,v) \, \mathrm{d}udv$ où $\mathbf{N}(u,v) = \frac{\partial \varphi}{\partial u}(u,v) \wedge \frac{\partial \varphi}{\partial v}(u,v)$ . 

En physique, la notion d'intégrale de surface est par exemple utilisée pour définir le flux d'une force à travers une surface. Par exemple, la puissance thermique est une notion attachée au flux de chaleur à travers une surface. Plus précisément, le transfert de chaleur d'une région de température élevée vers une région de température plus basse obéit à la loi dite de Fourier $^{(41)}$ . Cette loi exprime le fait que la densité J de flux de chaleur est proportionnelle au gradient de température T, c'est-à-dire $J = \lambda \nabla T$ où la constante $\lambda$ est appelée la conductivité thermique du milieu. La puissance thermique P à travers une surface S est définie par le flux du vecteur J à travers la surface S, c'est-à-dire : $P = \int_{S} J \cdot ds$ . 

La proposition suivante indique que la valeur de l'intégrale de $f$ sur une surface ne dépend pas du choix du paramétrage de la surface choisi pour effectuer le calcul. 

PROPOSITION 13.9 Soient $f$ une application continue d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}^{n}$ et $S$ une surface paramétrée orientable de classe $\mathcal{C}^{1}$ contenue dans $U$ . La valeur de l'intégrale de surface $\int_{S} f \cdot ds$ est invariante par changement de paramétrage $\mathcal{O}^{1}$ -équivalent de la surface $S$ . 

Démonstration Soient $\varphi\in\mathcal{C}^{1}(K,\mathbb{R}^{n})$ et $\psi\in\mathcal{C}^{1}(H,\mathbb{R}^{n})$ , où $H$ et $K$ désignent deux ensembles de $\mathbb{R}^{2}$ , des paramétrages $\mathcal{O}^{1}$ -équivalents de la surface $S$ . D'après la définition 11.18 p. 790, il existe un $\mathcal{C}^{1}$ -difféomorphisme $\theta$ de $K$ dans $H$ dont le jacobien $\mathcal{J}_{\theta}$ est strictement positif et tel que $\varphi=\psi\circ\theta$ . 

Pour $(u,v)\in K$ notons $\mathbf{N}_{\varphi}(u,v)$ le vecteur normal à la surface au point $\varphi (u,v)$ correspondant au paramétrage $\varphi$ , et pour $(s,t)\in H$ notons $\mathbf{N}_{\psi}(s,t)$ le vecteur normal au point $\psi (s,t)$ correspondant au paramétrage $\psi$ ; on a 

$$
\mathbf {N} _ {\varphi} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial v} (u, v)\tag{18}
$$

et 

$$
\mathbf {N} _ {\psi} (s, t) = \frac {\partial \psi}{\partial s} (s, t) \wedge \frac {\partial \psi}{\partial t} (s, t).\tag{19}
$$

Notons $\theta_{1}$ et $\theta_{2}$ les deux composantes de l'application $\theta$ . Pour tout $(u,v)\in K$ on a $\varphi(u,v)=\psi(\theta(u,v))=\psi(\theta_{1}(u,v),\theta_{2}(u,v))$ et en utilisant la formule de dérivation des applications composées $^{(42)}$ , on obtient 

$$
\frac {\partial \varphi}{\partial u} (u, v) = \frac {\partial \theta_ {1}}{\partial u} (u, v) \frac {\partial \psi}{\partial s} (\theta (u, v)) + \frac {\partial \theta_ {2}}{\partial u} (u, v) \frac {\partial \psi}{\partial t} (\theta (u, v)),
$$

$$
\frac {\partial \varphi}{\partial v} (u, v) = \frac {\partial \theta_ {1}}{\partial v} (u, v) \frac {\partial \psi}{\partial s} (\theta (u, v)) + \frac {\partial \theta_ {2}}{\partial v} (u, v) \frac {\partial \psi}{\partial t} (\theta (u, v)).
$$

En substituant ces relations dans la relation (18), on obtient 

$$
\begin{array}{r l} \mathbf {N} _ {\varphi} (u, v) = & \left(\frac {\partial \theta_ {1}}{\partial u} (u, v) \frac {\partial \theta_ {2}}{\partial v} (u, v) - \frac {\partial \theta_ {2}}{\partial u} (u, v) \frac {\partial \theta_ {1}}{\partial v} (u, v)\right) \\ & \times \left(\frac {\partial \psi}{\partial s} (\theta (u, v)) \wedge \frac {\partial \psi}{\partial t} (\theta (u, v))\right) \end{array}
$$

On peut réécrire cette égalité en utilisant la relation (19) de la façon suivante : 

$$
\mathbf {N} _ {\varphi} (u, v) = \det \left( \begin{array}{c c} \frac {\partial \theta_ {1}}{\partial u} (u, v) & \frac {\partial \theta_ {1}}{\partial v} (u, v) \\ \frac {\partial \theta_ {2}}{\partial u} (u, v) & \frac {\partial \theta_ {2}}{\partial v} (u, v) \end{array} \right) \mathbf {N} _ {\psi} (\theta (u, v)) = \mathcal {J} _ {\theta} (u, v) \mathbf {N} _ {\psi} (\theta (u, v)).
$$
On a donc 

$$
\int_ {K} f (\varphi (u, v)) \cdot {\bf N} _ {\varphi} (u, v) \mathrm{d} u \mathrm{d} v = \int_ {K} f (\psi (\theta (u, v))) \cdot {\bf N} _ {\psi} (\theta (u, v)) \mathcal {J} _ {\theta} (u, v) \mathrm{d} u \mathrm{d} v
$$

et en appliquant la formule du changement de variable (voir le théorème 12.2 p. 894), on obtient : 

$$
\int_ {K} f (\varphi (u, v)) \cdot \mathbf {N} _ {\varphi} (u, v) \mathrm{d} u \mathrm{d} v = \int_ {H} f (\psi (s, t)) \cdot \mathbf {N} _ {\psi} (s, t) \mathrm{d} s \mathrm{d} t.
$$

La valeur de l'intégrale de $f$ sur la surface $S$ est donc la même quel que soit le paramétrage $\mathcal{O}^{1}$ -équivalent choisi pour $S$ . 

Remarque Comme lors de l'étude des intégrales curvilignes, l'orientation intervient implicitement dans la définition de l'intégrale de surface. Pour une surface orientable S donnée, si on considère deux paramétrages $\varphi$ et $\psi$ qui sont $C^{1}$ -équivalent mais non $O^{1}$ -équivalent (autrement dit, ils représentent la même surface mais l'orientent de façon différente) alors $^{(43)}$ la valeur de l'intégrale sur S d'une fonction f donnée aura un signe opposé selon qu'elle est calculée avec le paramétrage $\varphi$ ou avec le paramétrage $\psi$ . 

Cela implique en particulier qu'on ne peut pas parler de l'intégrale d'une fonction $f$ sur une surface orientable sans préciser l'orientation choisie. Pour préciser une orientation, soit on indique explicitement le paramétrage choisi, soit on donne le sens du vecteur normal à la surface $^{(44)}$ , par exemple en imposant que le vecteur normal soit dirigé vers l'extérieur. Compte tenu des difficultés inhérentes à l'orientation des surfaces, la notion de normale extérieure pour une surface sera, au niveau de ce cours, purement intuitive. 

Dans les applications physiques, l'orientation de la surface est généralement liée au problème considéré : on cherche par exemple un flux « entrant » à travers une surface ou un flux « sortant ». En toute généralité, seul le cas où la surface sépare l'espace en exactement deux composantes connexes (comme le fait par exemple la sphère) permet de définir assez simplement la notion de normale extérieure. En pratique, on se contente d'une vision intuitive de cette notion de normale extérieure pour les applications visées. 

## Exemples

1. Calculons le flux de $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(x_{1}^{2}+x_{2}^{2},x_{3},x_{1})$ à travers le demi-cylindre $S$ dont un paramétrage est 

$$
\varphi : (u, v) \in [ 0, \pi / 2 ] \times [ 0, h ] \longmapsto (a \cos (u), a \sin (u), v),
$$

a et h étant deux nombres réels strictement positifs décrivant respectivement le rayon et la hauteur du cylindre. Ce flux est donné par $F = \int_{S} f \cdot ds$ . 

Le vecteur normal à S en un point $M = \varphi(u, v)$ de S est 

$$
\mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v) = \left( \begin{array}{c} - a \sin (u) \\ a \cos (u) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} 0 \\ 0 \\ 1 \end{array} \right) = \left( \begin{array}{c} a \cos (u) \\ a \sin (u) \\ 0 \end{array} \right).
$$

En un point de la surface paramétré par $(u, v) \in [0, \pi/2] \times [0, h]$ , on a 

$$
f (\varphi (u, v)) = \left(a ^ {2}, v, a \cos (u)\right)
$$

et le produit scalaire $f(\varphi(u,v))\cdot\mathbf{N}(u,v)$ vaut $a^{3}\cos(u)+av\sin(u)$ . On en déduit que le flux de f à travers S vaut 

$$
\begin{array}{r l} & {F = \int_ {0} ^ {\pi / 2} \left(\int_ {0} ^ {h} (a ^ {3} \cos (u) + a v \sin (u)) \mathrm{d} v\right) \mathrm{d} u} \\ & {\qquad = \int_ {0} ^ {\pi / 2} \left(a ^ {3} h \cos (u) + \frac {a}{2} h ^ {2} \sin (u)\right) \mathrm{d} u = a ^ {3} h + \frac {a}{2} h ^ {2}.} \end{array}
$$

2. Soit S la demi-sphère de $R^{3}$ de centre 0 et de rayon $R \in R_{+}^{*}$ dont un paramétrage est $^{(45)}$ 

$$
\varphi : (u, v) \in [ 0, 2 \pi ] \times [ 0, \pi / 2 ] \longmapsto \left(R \cos (u) \sin (v), R \sin (u) \sin (v), R \cos (v)\right).
$$

Calculons le flux sortant (c'est-à-dire dirigé vers l'extérieur de la sphère) de S de l'application (k désigne un réel strictement positif fixé) 

$$
f: (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto (k x _ {1}, k x _ {2}, k x _ {3}).
$$

Pour ce paramétrage de la demi-sphère, un vecteur normal à $S$ en un point $\varphi(u,v)$ , $(u,v) \in [0,2\pi] \times [0,\pi/2]$ est donné par 

$$
\begin{array}{l} \mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v) \\ \qquad = \left( \begin{array}{c} - R \sin (u) \sin (v) \\ R \cos (u) \sin (v) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} R \cos (u) \cos (v) \\ R \sin (u) \cos (v) \\ - R \sin (v) \end{array} \right) = \left( \begin{array}{c} - R ^ {2} \cos (u) \sin (v) ^ {2} \\ - R ^ {2} \sin (u) \sin (v) ^ {2} \\ - R ^ {2} \sin (v) \cos (v) \end{array} \right). \end{array}
$$

Notons que ce vecteur normal est dirigé vers l'intérieur de la sphère. On le voit en considérant par exemple le vecteur normal au point $\varphi(0,\pi/2) = (R,0,0)$ qui vaut $\mathbf{N}(0,\pi/2) = (-R^{2},0,0)$ . Pour calculer le flux sortant on utilisera par conséquent le vecteur normal $-\mathbf{N}$ . 

On a $f(\varphi(u,v)) = (kR\cos(u)\sin(v), kR\sin(u)\sin(v), kR\cos(v))$ et par conséquent le flux de $f$ à travers la demi-sphère $S$ vaut 

$$
\begin{array}{r l} & {\int_ {S} f \cdot \mathrm{d} \mathbf {s} = - \int_ {[ 0, 2 \pi ] \times [ 0, \pi / 2 ]} f (\varphi (u, v)) \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v} \\ & {\qquad = \int_ {0} ^ {2 \pi} \left(\int_ {0} ^ {\pi / 2} k R ^ {3} (\sin (v) ^ {3} + \sin (v) \cos (v) ^ {2}) \mathrm{d} v\right) \mathrm{d} u} \\ & {\qquad = 2 \pi k R ^ {3} \int_ {0} ^ {\pi / 2} \sin (v) \mathrm{d} v = 2 \pi k R ^ {3}.} \end{array}
$$

Exercice 13.6 Considérons un morceau S de l'escalier hélicoïdal de hauteur h dont un paramétrage est $^{(46)}$ 

$$
\varphi : (t, \lambda) \in [ 0, h ] \times [ 0, 1 ] \longmapsto (\lambda \cos (t), \lambda \sin (t), t) \in \mathbb {R} ^ {3}.
$$

Pour $(t, \lambda) \in [0, h] \times [0, 1]$ , on note $\mathbf{N}(t, \lambda)$ le vecteur $\frac{\partial \varphi}{\partial \lambda}(t, \lambda) \wedge \frac{\partial \varphi}{\partial t}(t, \lambda)$ . Vérifier que ce vecteur n'est jamais le vecteur nul, puis calculer l'intégrale de $\frac{\mathbf{N}}{\|\mathbf{N}\|}$ à travers la surface $S$ . 

## Propriétés de l'intégrale de surface

L'intégrale de surface hérite des propriétés de l'intégrale multiple, en particulier celle de linéarité. Considérons une surface paramétrée $S$ , orientable, de classe $\mathcal{C}^{1}$ contenue dans un ouvert $U$ de $\mathbb{R}^{n}$ ; pour tout $(\lambda, \mu) \in \mathbb{R}^{2}$ et pour tout $(f, g) \in \mathcal{C}(U, \mathbb{R}^{n})^{2}$ , on a 

$$
\int_ {S} (\lambda f + \mu g) \cdot \mathrm{d} \mathbf {s} = \lambda \int_ {S} f \cdot \mathrm{d} \mathbf {s} + \mu \int_ {S} g \cdot \mathrm{d} \mathbf {s}.
$$

Par ailleurs, soit $\{S_1, \ldots, S_N\}$ où $N \in \mathbb{N}^*$ une partition $^{(47)}$ de la surface $S$ et $f$ une fonction de $U$ dans $\mathbb{R}^n$ continue. On a la relation 

$$
\int_ {S} f \cdot \mathrm{d} \mathbf {s} = \int_ {S _ {1}} f \cdot \mathrm{d} \mathbf {s} + \dots + \int_ {S _ {N}} f \cdot \mathrm{d} \mathbf {s}
$$

appelée relation de Chasles. Dans le cas où $f$ est seulement continue par morceaux sur $S$ ou dans le cas où la surface $S$ est de classe $\mathcal{C}^1$ par morceaux, la relation de Chasles permet de donner un sens à l'intégrale $\int_S f \cdot ds$ . Il suffit pour cela de considérer une partition de $S$ telle que $f$ soit continue sur chaque morceau $S_i$ de la partition et telle que chaque morceau $S_i$ soit de classe $\mathcal{C}^1$ . 

## Intégrale de surface d'une fonction de $\mathbb{R}^{n}$ dans $\mathbb{R}$

Nous avons défini l'intégrale de surface pour des fonctions de $\mathbb{R}^{n}$ dans $\mathbb{R}^{n}$ . Comme pour l'intégrale curviligne, nous allons étendre la notion d'intégrale de surface aux fonctions à valeurs dans $\mathbb{R}$ . 

DÉFINITION 13.11 Soient $f$ une application continue d'un ouvert $U$ de $\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ et $S$ une surface paramétrée, orientable, de classe $\mathcal{C}^{1}$ , dont un paramétrage est $\varphi\in\mathcal{C}^{1}(K,U)$ où $K$ désigne un sous-ensemble de $\mathbb{R}^{2}$ . On appelle intégrale de $f$ à travers la surface $S$ et on note $\int_{S}f$ d $\sigma$ l'intégrale 

$$
\int_ {S} f \mathrm{d} \sigma = \int_ {K} f (\varphi (u, v)) \| \mathbf {N} (u, v) \| \mathrm{d} u \mathrm{d} v,
$$

$où \mathbf{N}(u,v) = \frac{\partial \varphi}{\partial u}(u,v) \wedge \frac{\partial \varphi}{\partial v}(u,v) \text{ désigne le vecteur normal à la surface } S \text{ au point } \varphi(u,v).$ 

Cette notion d'intégrale surfacique permet par exemple de calculer la masse d'une plaque supposée extrêmement fine épousant la forme d'une surface S. Si cette plaque a pour densité surfacique de masse $\rho(x_{1}, x_{2}, x_{3})$ en un point $(x_{1}, x_{2}, x_{3})$ de la surface alors la masse totale de la plaque est donnée par 

$$
\mathrm{M} = \int_ {S} \rho \mathrm{d} \sigma .
$$

De la même façon, les coordonnées $(x_{G,1}, x_{G,2}, x_{G,3})$ du centre de gravité G d'une telle plaque sont données pour $i \in \{1, 2, 3\}$ par $^{(48)}$ 

$$
x _ {G, i} = \frac {1}{M} \int_ {S} x _ {i} \rho (x _ {1}, x _ {2}, x _ {3}) \mathrm{d} \sigma , \quad i \in \{1, 2, 3 \}
$$

## Exemples

1. Calculons l'intégrale de $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto x_{1}^{2}+x_{2}^{2}+x_{3}^{2}$ sur la surface $S$ qui est la paroi latérale du cylindre de génératrice l'axe $(0,\mathbf{e}_{3})$ , de hauteur $H\in\mathbb{R}_{+}^{*}$ et de rayon $R\in\mathbb{R}_{+}^{*}$ . Un paramétrage de la surface $S$ est 

$$
\varphi : (\theta , z) \in [ 0, 2 \pi ] \times [ 0, H ] \longmapsto (R \cos (\theta), R \sin (\theta), z).
$$

Pour $(\theta, z) \in [0, 2\pi] \times [0, H]$ , le vecteur normal en $\varphi(\theta, z)$ est donné par 

$$
\mathbf {N} (\theta , z) = \left( \begin{array}{c} - R \sin (\theta) \\ R \cos (\theta) \\ 0 \end{array} \right) \wedge \left( \begin{array}{c} 0 \\ 0 \\ 1 \end{array} \right) = \left( \begin{array}{c} R \cos (\theta) \\ R \sin (\theta) \\ 0 \end{array} \right)
$$

et a pour norme $\| \mathbf{N}(\theta, z) \| = \sqrt{R^2 \cos(\theta)^2 + R^2 \sin(\theta)^2} = R$ . On en déduit que 

$$
\begin{array}{r l} \int_ {S} f \mathrm{d} \sigma & = \int_ {0} ^ {H} \int_ {0} ^ {2 \pi} (R ^ {2} \cos (\theta) ^ {2} + R ^ {2} \sin (\theta) ^ {2} + z ^ {2}) R \mathrm{d} \theta \mathrm{d} z \\ & = R \int_ {0} ^ {H} \int_ {0} ^ {2 \pi} (R ^ {2} + z ^ {2}) \mathrm{d} \theta \mathrm{d} z \\ & = 2 \pi R \int_ {0} ^ {H} (R ^ {2} + z ^ {2}) \mathrm{d} z = 2 \pi R \left(R ^ {2} H + \frac {1}{3} H ^ {3}\right). \end{array}
$$

2. Calculons la masse d'une plaque métallique de forme circulaire de rayon R qui épouse la forme de la surface dont une représentation paramétrique est 

$$
\varphi : (r, \theta) \in [ 0, R ] \times [ 0, 2 \pi ] \longmapsto (r \cos (\theta), r \sin (\theta), 0)
$$

et dont la densité surfacique de masse $\rho$ est proportionnelle à la distance au centre de la plaque : 

$$
\rho : \left(x _ {1}, x _ {2}, x _ {3}\right) \in \mathbb {R} ^ {3} \longmapsto k \sqrt {x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2}} \quad \text {   avec   } k \in \mathbb {R} _ {+} ^ {*}.
$$

Pour $(r,\theta)\in[0,R]\times[0,2\pi]$ , le vecteur normal à la plaque au point $\varphi(r,\theta)$ vaut $\mathbf{N}(r,\theta)=(0,0,r)$ . On en déduit que la masse $M$ cherchée vaut 

$$
\begin{array}{r l} M & = \int_ {S} \rho \mathrm{d} \sigma = \int_ {0} ^ {R} \int_ {0} ^ {2 \pi} \rho (r \cos (\theta), r \sin (\theta), 0) r \mathrm{d} r \mathrm{d} \theta \\ & = \int_ {0} ^ {R} \int_ {0} ^ {2 \pi} k r ^ {2} \mathrm{d} r \mathrm{d} \theta = \frac {2 \pi}{3} k R ^ {3}. \end{array}
$$

Cet exemple illustre le fait que lorsqu'une surface S appartient à un plan (ce qui est le cas du disque représentant la plaque métallique dans cet exemple), l'intégrale de surface d'une application f coïncide avec l'intégrale double de f. 

## 13.3.2 Aire d'une surface

Nous avons vu à la p. 874 que l'aire d'un ensemble $D$ du plan $\mathbb{R}^{2}$ peut être obtenue en intégrant la fonction constante égale à 1 sur $D$ . Autrement dit, on a $\operatorname{Aire}(D)=\int_{D}1\,\mathrm{d}x_{1}\mathrm{d}x_{2}$ . Pour calculer l'aire d'une surface paramétrée, on peut étendre cette définition de la manière suivante 

DÉFINITION 13.12 Soit S une surface régulière. L'aire de S est égale à l'intégrale de l'application constante égale à 1 sur la surface S : 

$$
\operatorname{Aire} (S) = \int_ {S} 1 \mathrm{d} \sigma .
$$

L'aire d'une surface paramétrée $S$ , orientable, de classe $\mathcal{C}^{1}$ , dont un paramétrage est $\varphi \in \mathcal{C}^{1}(K, S)$ où $K \subset \mathbb{R}^{2}$ vaut donc 

$$
\boxed {\operatorname{Aire} (S) = \int_ {K} \| \mathbf {N} (u, v) \| \mathrm{d} u \mathrm{d} v \quad \text {où} \mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v).}
$$

Remarque La relation précédente indique que l'aire d'une surface régulière S est égale au flux du vecteur normal unitaire à travers S. En effet, supposons que N désigne un vecteur normal à la surface correspondant à un paramétrage $\varphi \in \mathcal{C}^{1}(K, \mathbb{R}^{n})$ . Cette normale n'est pas nécessairement unitaire $^{(49)}$ . Un vecteur normal unitaire est $n = N / \|N\|$ de sorte que le flux de n à travers la surface est égal à 

$$
\int_ {S} \mathbf {n} \cdot \mathrm{d} \mathbf {s} = \int_ {K} \frac {\mathbf {N} (u , v)}{\| \mathbf {N} (u , v) \|} \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v = \int_ {K} \| \mathbf {N} (u, v) \| \mathrm{d} u \mathrm{d} v,
$$

ce qui correspond à l'aire de la surface S. 

◇ 

Exemple Calculons l'aire du morceau S de l'escalier hélicoïdal de hauteur h dont un paramétrage est $^{(50)}$ 

$$
\varphi : (u, v) \in [ 0, h ] \times [ 0, 1 ] \longmapsto (v \cos (u), v \sin (u), u) \in \mathbb {R} ^ {3}.
$$

Nous avons établi au cours de l'exercice 13.6 p. 977, que cette surface est régulière et qu'un vecteur normal au point $\varphi(u,v)$ , pour $(u,v) \in K$ où $K = [0,h] \times [0,1]$ , est 

$$
\mathbf {N} (u, v) = \frac {\partial \varphi}{\partial v} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v) = \left(\sin (u), - \cos (u), v\right).
$$

L'aire de cette surface vaut donc 

$$
\operatorname{Aire} (S) = \int_ {K} \| \mathbf {N} (u, v) \| \mathrm{d} u \mathrm{d} v = \int_ {0} ^ {h} \int_ {0} ^ {1} \sqrt {1 + v ^ {2}} \mathrm{d} u \mathrm{d} v = h \int_ {0} ^ {1} \sqrt {1 + v ^ {2}} \mathrm{d} v.
$$

Cette intégrale a été calculée au cours de l'exercice 13.6 ; elle vaut $\frac{1}{2}\left(\sqrt{2} + \arg\mathrm{sh}(1)\right)$ . Finalement, on obtient 

$$
\operatorname{Aire} (S) = \frac {h}{2} \left(\sqrt {2} + \operatorname{argsh} (1)\right).
$$

## Les lampions de Schwarz

Nous avons introduit $^{(51)}$ la longueur d'une courbe comme la borne supérieure des longueurs des lignes polygonales inscrites dans cette courbe. Pour la notion d'aire, ce raisonnement intuitif est inexact : par exemple, les lampions de Schwarz (détaillés ci-dessous) fournissent des suites de polyèdres tous inscrits dans un cylindre donné, qui s'approchent du cylindre, mais dont la limite des aires peut prendre n'importe quelle valeur supérieure à l'aire du cylindre. 

Précisons cette affirmation en considérant le cylindre de rayon 1 et de hauteur 1. En le découpant le long d'une de ses génératrices et en le déployant, on obtient un rectangle de longueur $2\pi$ et de largeur 1. On réalise un quadrillage de ce rectangle par mn petits rectangles avec m rectangles par colonne et n rectangles par ligne. On trace ensuite les diagonales de chacun de ces mn rectangles (voir la figure 6, à gauche). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/4f240c2fa2c8a91f07fc9af8c86e6d8689fa258c0e300c1e03a2fbb932f4ac77.jpg)



Fig. 6 Quadrillage avec m = 4 et n = 6.


On reforme le cylindre et on remplace chaque triangle dessiné sur le cylindre par un triangle plat ayant les mêmes sommets. La réunion des petits triangles plats forme un polyèdre $A_{mn}$ inscrit dans le cylindre (voir la figure 6, à droite) appelé lampion de Schwarz. 

L'aire du polyèdre $A_{mn}$ est la somme des aires des triangles. Le nombre de triangles est égal à 4mn. La moitié de ces triangles a pour base 1/m (base « verticale »), la hauteur de ces triangles étant $2\sin(\pi/2n)$ . L'autre moitié des triangles est formée par des triangles dont une base « horizontale » vaut $2\sin(\pi/n)$ , la hauteur correspondante valant $\sqrt{1/(4m^{2})+(1-\cos(\pi/n))^{2}}$ . Finalement, on obtient 

$$
\mathcal {A} _ {m n} = m n \left(\frac {1}{m} \times 2 \sin \left(\frac {\pi}{2 n}\right) + 2 \sin \left(\frac {\pi}{n}\right) \times \sqrt {\frac {1}{4 m ^ {2}} + \left(1 - \cos \left(\frac {\pi}{n}\right)\right) ^ {2}}\right).
$$

Cette expression peut se réécrire en utilisant les formules de trigonométrie sous la forme suivante : 

$$
\mathcal {A} _ {m n} = 2 n \sin \left(\frac {\pi}{2 n}\right) \left(1 + 2 \cos \left(\frac {\pi}{2 n}\right) \sqrt {\frac {1}{4} + 4 m ^ {2} \sin^ {4} \left(\frac {\pi}{2 n}\right)}\right).
$$

Nous allons montrer que selon les valeurs de $m$ et de $n$ , la limite lorsque $m$ et $n$ tendent vers $+\infty$ de $\mathcal{A}_{mn}$ prend des valeurs différentes. Tout d'abord, rappelons que pour $k$ au voisinage de $+\infty$ on a les équivalents suivants : 

$$
2 k \sin \left(\frac {\pi}{2 k}\right) \underset {+ \infty} {\sim} \pi \quad \text { et } \quad \cos \left(\frac {\pi}{2 k}\right) \underset {+ \infty} {\sim} 1.
$$

Ainsi en prenant $m = n$ et en faisant tendre $n$ vers $+\infty$ on obtient : 

$$
\lim _ {n \to + \infty} \mathcal {A} _ {n n} = 2 \pi .
$$

Par contre, en prenant $m = n^3$ on obtient : 

$$
\lim _ {n \rightarrow + \infty} \mathcal {A} _ {n ^ {3} n} = + \infty .
$$

Plus généralement, montrons que selon les valeurs de $m$ et $n$ , la quantité $\mathcal{A}_{mn}$ peut tendre vers tout réel $A \in [2\pi, +\infty[$ . Soit $x \in \mathbb{R}$ ; comme ${}^{(52)}\mathbb{Q}$ est dense dans $\mathbb{R}$ le réel $x$ est la limite d'une suite de rationnels $(q_p)_p$ avec $q_p = \alpha_p / \beta_p$ où $\alpha_p \in \mathbb{Z}$ et $\beta_p \in \mathbb{N}^*$ . Quitte à multiplier $\alpha_p$ et $\beta_p$ par un même nombre (dépendant de $p$ ), on peut supposer que les suites $(\alpha_p)_p$ et $(\beta_p)_p$ tendent vers $+\infty$ lorsque $p$ tend vers $+\infty$ . Pour $p \in \mathbb{N}$ fixé, prenons $n = \beta_p$ et $m = \alpha_p\beta_p$ ; on a alors 

$$
\mathcal {A} _ {m n} = 2 \beta_ {p} \sin \left(\frac {\pi}{2 \beta_ {p}}\right) \left(1 + 2 \cos \left(\frac {\pi}{2 \beta_ {p}}\right) \sqrt {\frac {1}{4} + 4 \alpha_ {p} ^ {2} \beta_ {p} ^ {2} \sin^ {4} \left(\frac {\pi}{2 \beta_ {p}}\right)}\right)
$$

$$
\mathcal {A} _ {m n} \underset {p \to + \infty} {\sim} \pi \left(1 + 2 \sqrt {\frac {1}{4} + \frac {\alpha_ {p} ^ {2} \pi^ {4}}{4 \beta_ {p} ^ {2}}}\right) = \pi \left(1 + \sqrt {1 + q _ {p} ^ {2} \pi^ {4}}\right).
$$

En passant à la limite lorsque $p$ tend vers $+\infty$ , on obtient 

$$
\lim _ {p \to + \infty} \mathcal {A} _ {m n} = \pi \left(1 + \sqrt {1 + x ^ {2} \pi^ {4}}\right).
$$

Lorsque $x$ décrit $\mathbb{R}$ , la quantité $\pi \left(1 + \sqrt{1 + x^2\pi^4}\right)$ décrit $[2\pi, +\infty[$ . Ainsi pour tout réel $y$ supérieur ou égal à $2\pi$ , il existe une suite de lampions dont l'aire tend vers $y$ . 

## Aire d'une surface cartésienne

Considérons une surface cartésienne $S$ définie par l'équation $x_{3} = g(x_{1}, x_{2})$ où $g$ est une application de classe $\mathcal{C}^{1}$ sur un ouvert $K$ de $\mathbb{R}^{2}$ à valeurs dans $\mathbb{R}$ . Cette surface admet pour paramétrage 

$$
\varphi : (x _ {1}, x _ {2}) \in K \longmapsto (x _ {1}, x _ {2}, g (x _ {1}, x _ {2}))
$$

de sorte qu'on peut utiliser la définition 13.12 de l'aire d'une surface paramétrée pour obtenir l'aire de S. 

Pour $(x_{1}, x_{2}) \in K$ , le vecteur normal en $(x_{1}, x_{2}, g(x_{1}, x_{2}))$ à $S$ vaut $^{(53)}$ : 

$$
\mathbf {N} (x _ {1}, x _ {2}) = \left(- \frac {\partial g}{\partial x _ {2}} (x _ {1}, x _ {2}), \frac {\partial g}{\partial x _ {1}} (x _ {1}, x _ {2}), 1\right).
$$

On déduit que l'aire de cette surface cartésienne vaut 

$$
\mathcal {A} = \int_ {K} \sqrt {1 + \left(\frac {\partial g}{\partial x _ {1}} (x _ {1} , x _ {2})\right) ^ {2} + \left(\frac {\partial g}{\partial x _ {2}} (x _ {1} , x _ {2})\right) ^ {2}} \mathrm{d} x _ {1} \mathrm{d} x _ {2}.
$$

## Aire d'une surface de révolution

Dans un repère orthonormé direct $(O; \mathbf{e}_{1}, \mathbf{e}_{2}, \mathbf{e}_{3})$ de $R^{3}$ , intéressons-nous à une surface de révolution d'axe $(O; \mathbf{e}_{3})$ obtenue de la façon suivante. Soit $[a, b]$ un intervalle de R et $\Gamma$ la courbe de $R^{3}$ paramétrée par 

$$
\gamma : r \in [ a, b ] \longmapsto (\rho (r), 0, \varphi (r)) \in \mathbb {R} ^ {3},
$$

où $\rho$ et $\varphi$ désignent deux applications de classe $\mathcal{C}^1$ de $[a,b]$ dans $\mathbb{R}$ avec $\rho$ positive; cette condition implique que la courbe $\Gamma$ est incluse dans le demi-plan $\{x_2 = 0, x_1 \geqslant 0\}$ . Une surface de révolution $\Sigma$ est obtenue en faisant « tourner » la courbe $\Gamma$ autour de l'axe $(O; \mathbf{e}_3)$ . Elle admet pour paramétrage 

$$
\sigma : (r, \theta) \in [ a, b ] \times [ 0, 2 \pi ] \longmapsto (\rho (r) \cos (\theta), \rho (r) \sin (\theta), \varphi (r)) \in \mathbb {R} ^ {3}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/9b669ba3fcf1fba8b84cdeae5112faba57207e7e561908f7925941d8ea6026c5.jpg)



Fig. 7 Une surface de révolution engendrée par la rotation de la courbe $\Gamma$ autour de l'axe $(O; \mathbf{e}_3)$ .


Un vecteur normal à cette surface $\Sigma$ au point $\sigma(r, \theta)$ est donné par 

$$
\mathbf {N} (r, \theta) = \frac {\partial \sigma}{\partial r} \wedge \frac {\partial \sigma}{\partial \theta} = \left(- \rho (r) \varphi^ {\prime} (r) \cos (\theta), - \rho (r) \varphi^ {\prime} (r) \sin (\theta), \varphi (r)\right).
$$

D'après la définition 13.12, l'aire de $\Sigma$ s'exprime sous la forme de l'intégrale double sur le domaine $K = [a, b] \times [0, 2\pi]$ suivante : 

$$
\mathcal {A} = \int_ {K} | \rho (r) | \sqrt {\varphi^ {\prime} (r) ^ {2} + \rho^ {\prime} (r) ^ {2}} d r d \theta = 2 \pi \int_ {a} ^ {b} | \rho (r) | \sqrt {\varphi^ {\prime} (r) ^ {2} + \rho^ {\prime} (r) ^ {2}} d r.
$$

Exemple La sphère de $\mathbb{R}^{3}$ de rayon $R\in\mathbb{R}_{+}^{*}$ et de centre (0,0,0) est une surface de révolution d'axe ( $O;\mathbf{e}_{3}$ ) obtenue en faisant tourner le demi-cercle de centre (0,0,0) de rayon $R$ situé dans le plan $x_{2}=0$ autour de l'axe ( $O;\mathbf{e}_{3}$ ). Ce demi-cercle peut être paramétré par 

$$
\gamma : r \in [ - R, R ] \longmapsto \left(R \sqrt {1 - (r / R) ^ {2}}, 0, r\right).
$$

D'après ce qui précède, un paramétrage de la sphère est 

$$
\sigma : \because (r, \theta) \in [ - R, R ] \times [ 0, 2 \pi ] \longmapsto (\rho (r) \cos (\theta), \rho (r) \sin (\theta), \varphi (r)) \in \mathbb {R} ^ {3}
$$

avec $\rho(r) = R\sqrt{1 - (r/R)^2}$ et $\varphi(r) = r$ . Puisque pour $r \in [-R, R]$ on a 

$$
\varphi^ {\prime} (r) = 1 \quad \text { et } \quad \rho^ {\prime} (r) = \frac {- (r / R)}{\sqrt {1 - (r / R) ^ {2}}},
$$

on en déduit que 

$$
\sqrt {\varphi^ {\prime} (r) ^ {2} + \rho^ {\prime} (r) ^ {2}} = \sqrt {1 + \frac {(r / R) ^ {2}}{1 - (r / R) ^ {2}}} = \sqrt {\frac {1}{1 - (r / R) ^ {2}}}.
$$

Par conséquent, l'aire de la sphère vaut 

$$
\mathcal {A} = 2 \pi \int_ {- R} ^ {R} R \sqrt {1 - (r / R) ^ {2}} \sqrt {\frac {1}{1 - (r / R) ^ {2}}} \mathrm{d} r = 2 \pi \int_ {- R} ^ {R} R \mathrm{d} r = 4 \pi R ^ {2}.
$$

Exercice 13.7 Déterminer l'aire $\mathcal{A}(\alpha, h)$ d'un tronçon de cône d'axe $(O; \mathbf{e}_3)$ et d'angle au sommet $\alpha \in]0, \pi/2[$ compris entre les plans horizontaux d'équation $x_3 = 0$ et $x_3 = h$ ( $h \in \mathbb{R}$ ). 

PROPOSITION 13.10 Soient f une application continue sur un ouvert U de $\mathbb{R}^n$ , à valeurs dans $\mathbb{R}^n$ et S une surface paramétrée régulière de $\mathbb{R}^n$ contenue dans l'ouvert U. On a 

$$
\left| \int_ {S} f \cdot \mathrm{d} \mathbf {s} \right| \leqslant \operatorname{Aire} (S) \times \sup _ {\mathbf {x} \in S} \| f (\mathbf {x}) \|.
$$

Démonstration Soit $\varphi\in\mathcal{C}^{1}(K,\mathbb{R}^{n})$ où $K\subset\mathbb{R}^{2}$ , un paramétrage de la surface $S$ . On a 

$$
\left| \int_ {S} f \cdot \mathrm{d} \mathbf {s} \right| = \left| \int_ {K} f (\varphi (u, v)) \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v \right| \leqslant \int_ {K} \left| f (\varphi (u, v)) \cdot \mathbf {N} (u, v) \right| \mathrm{d} u \mathrm{d} v,
$$

où $\mathbf{N}(u,v) = \frac{\partial\varphi}{\partial u}(u,v) \wedge \frac{\partial\varphi}{\partial u}(u,v)$ . D'après l'inégalité de Cauchy-Schwarz $^{(54)}$ , pour tout $(u,v) \in K$ , on a $|f(\varphi(u,v)) \cdot \mathbf{N}(u,v)| \leqslant \|f(\varphi(u,v))\|\, \| \mathbf{N}(u,v)\|$ . On en déduit que 

$$
\left| \int_ {S} f \cdot \mathrm{d} \mathbf {s} \right| \leqslant \int_ {K} \left\| f (\varphi (u, v)) \right\| \left\| \mathbf {N} (u, v) \right\| \mathrm{d} u \mathrm{d} v.
$$

Puisque pour tout $(u,v)\in K$ , on a $\left\| f(\varphi (u,v))\right\| \leqslant \sup_{\mathbf{x}\in S}\| f(\mathbf{x})\|$ , on obtient finalement 

$$
\left| \int_ {S} f \cdot \mathrm{d} \mathbf {s} \right| \leqslant \left(\int_ {K} \| \mathbf {N} (u, v) \| \mathrm{d} u \mathrm{d} v\right) \times \sup _ {\mathbf {x} \in S} \| f (\mathbf {x}) \|.
$$

D'après la définition 13.12, l'intégrale $\int_{K} \| \mathbf{N}(u,v) \| \, dudv$ s'interprète comme l'aire de la surface $S$ , ce qui conclut la preuve. 

## 13.4 Formule de Stokes

## 13.4.1 Généralités sur les formes de degré p

Rappelons $^{(55)}$ qu'une application f de $R^{n} \times R^{n}$ à valeurs dans R est une forme bilinéaire si elle est linéaire par rapport à chacune des deux variables, c'est-à-dire si 

$$
\begin{array}{r l} \forall (\mathbf {x}, \mathbf {y}, \mathbf {z}) \in (\mathbb {R} ^ {n}) ^ {3} & \forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \big (\varphi (\lambda \mathbf {x} + \mu \mathbf {y}, \mathbf {z}) = \lambda \varphi (\mathbf {x}, \mathbf {z}) + \mu \varphi (\mathbf {y}, \mathbf {z}) \\ & \mathrm{et} \quad \varphi (\mathbf {x}, \lambda \mathbf {y} + \mu \mathbf {z}) = \lambda \varphi (\mathbf {x}, \mathbf {y}) + \mu \varphi (\mathbf {x}, \mathbf {z}) \big). \end{array}
$$

Cette notion se généralise à des applications définies sur $(\mathbb{R}^{n})^{p} = \mathbb{R}^{n} \times \cdots \times \mathbb{R}^{n}$ (produit cartésien p fois de $R^{n}$ avec lui-même) de la façon suivante : 

DÉFINITION 13.13 Soit f une application de $(\mathbb{R}^n)^p$ , $p \in \mathbb{N}^*$ , à valeurs dans $\mathbb{R}^q$ , $q \in \mathbb{N}^*$ . On dit que l'application f est une application p-linéaire si elle est « linéaire par rapport à chaque variable », c'est-à-dire si 

$$
\begin{array}{r l} & {\forall i \in \{1, \ldots , p \} \quad \forall \mathbf {y} _ {i} \in \mathbb {R} ^ {n} \quad \forall (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) \in (\mathbb {R} ^ {n}) ^ {p} \quad \forall (\lambda , \mu) \in \mathbb {R} ^ {2}} \\ & {f (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {i - 1}, \lambda \mathbf {x} _ {i} + \mu \mathbf {y} _ {i}, \mathbf {x} _ {i + 1}, \ldots , \mathbf {x} _ {n}) = \lambda f (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {i - 1}, \mathbf {x} _ {i}, \mathbf {x} _ {i + 1}, \ldots , \mathbf {x} _ {n})} \\ & {\qquad + \mu f (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {i - 1}, \mathbf {y} _ {i}, \mathbf {x} _ {i + 1}, \ldots , \mathbf {x} _ {n}).} \end{array}
$$

Remarque Une application 2-linéaire est une application bilinéaire. Une application 3-linéaire est aussi appelée une application trilinéaire. 

Soit $f$ une application bilinéaire de $\mathbb{R}^{n}\times\mathbb{R}^{n}$ dans $\mathbb{R}$ antisymétrique $^{(56)}$ . 

- Pour tout $(\mathbf{x},\mathbf{y})\in \mathbb{R}^n\times \mathbb{R}^n$ on a $f(\mathbf{x},\mathbf{y}) = -f(\mathbf{y},\mathbf{x})$ et en particulier lorsque $\mathbf{x} = \mathbf{y}$ , on obtient $f(\mathbf{x},\mathbf{x}) = 0$ . 

- Réciproquement, considérons une application bilinéaire $f$ de $\mathbb{R}^n \times \mathbb{R}^n$ dans $\mathbb{R}$ vérifiant $f(\mathbf{z}, \mathbf{z}) = 0$ pour tout $\mathbf{z} \in \mathbb{R}^n$ . Pour tout $(\mathbf{x}, \mathbf{y}) \in (\mathbb{R}^n)^2$ on a $f(\mathbf{x} + \mathbf{y}, \mathbf{x} + \mathbf{y}) = 0$ et la bilinéarité de l'application $f$ implique que pour tout $(\mathbf{x}, \mathbf{y}) \in (\mathbb{R}^n)^2$ on a $f(\mathbf{x}, \mathbf{y}) = -f(\mathbf{y}, \mathbf{x})$ , ce qui signifie que l'application $f$ est antisymétrique. 

On a établi l'équivalence suivante : une application bilinéaire de $\mathbb{R}^{n}\times\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ est antisymétrique si et seulement si elle est vérifie 

$$
\forall \mathbf {x} \in \mathbb {R} ^ {n} \quad f (\mathbf {x}, \mathbf {x}) = 0.
$$

On dit dans ce cas que $f$ est alternée. C'est sous cette forme que l'on généralise la notion d'« antisymétrie » pour une application $p$ -linéaire définie sur $(\mathbb{R}^{n})^{p}$ . 

DÉFINITION 13.14 Soit f une application p-lineaire de $(\mathbb{R}^n)^p$ dans $\mathbb{R}$ . On dit que l'application $f$ est alternée lorsqu'elle vérifie $f(\mathbf{x}_1, \ldots, \mathbf{x}_p) = 0$ dès que deux des vecteurs $\mathbf{x}_i \in \mathbb{R}^n$ sont identiques; en d'autres termes, $f$ est dite alternée si pour tout $(\mathbf{x}_1, \ldots, \mathbf{x}_n) \in (\mathbb{R}^n)^p$ , 

$$
\left(\exists (i, j) \in \{1, \dots , p \} ^ {2} \quad i \neq j \quad e t \quad \mathbf {x} _ {i} = \mathbf {x} _ {j}\right) \Longrightarrow f (\mathbf {x} _ {1}, \dots , \mathbf {x} _ {n}) = 0.
$$

Comme nous l'avons établi en préambule, on a l'équivalence suivante : une application bilinéaire de $\mathbb{R}^{n}\times\mathbb{R}^{n}$ à valeurs dans $\mathbb{R}$ est antisymétrique si et seulement si elle est alternée. La terminologie employée est celle d'application « alternée », le terme antisymétrique étant réservé aux applications bilinéaires. 

Remarque De la même manière que l'on a montré l'équivalence entre être antisymétrique et être alternée pour une application bilinéaire de $\mathbb{R}^{n}\times\mathbb{R}^{n}$ dans $\mathbb{R}$ , on peut caractériser une application $p$ -linéaire alternée $f$ de $(\mathbb{R}^{n})^{p}$ dans $\mathbb{R}$ par la condition 

$$
\begin{array}{c} \forall (i, j) \in \{(k, \ell) \in \mathbb {N} ^ {2}  ;   1 \leqslant k <   \ell \leqslant n \} \quad \forall (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {n}) \in (\mathbb {R} ^ {n}) ^ {p} \\ f (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {i}, \ldots , \mathbf {x} _ {j}, \ldots , \mathbf {x} _ {n}) = - f (\mathbf {x} _ {1}, \ldots , \mathbf {x} _ {j}, \ldots , \mathbf {x} _ {i}, \ldots , \mathbf {x} _ {n}). \end{array}
$$

Autrement dit, le signe de $f$ change si l'on permute deux des arguments parmi les $p$ arguments de $f$ . 

## Exemples

1. Considérons deux vecteurs u et v de $R^{2}$ et notons A(u,v). l'aire algébrique $^{(57)}$ du parallélogramme construit à partir des vecteurs u et v, voir la figure 8. On a 

$$
\mathrm{A} (\mathbf {u}, \mathbf {v}) = \det (\mathbf {u}, \mathbf {v}) = \det \left( \begin{array}{c c} u _ {1} & v _ {1} \\ u _ {2} & v _ {2} \end{array} \right) = u _ {1} v _ {2} - u _ {2} v _ {1}
$$

où $(u_{1}, u_{2})$ et $(v_{1}, v_{2})$ désignent respectivement les composantes des vecteurs $\mathbf{u}$ et $\mathbf{v}$ . L'application $\mathbf{A} : (\mathbf{u}, \mathbf{v}) \in \mathbb{R}^{3} \times \mathbb{R}^{3} \mapsto \det(\mathbf{u}, \mathbf{v})$ ainsi définie vérifie les propriétés suivantes $^{(58)}$ : 

- l'application A est une application bilinéaire, 

- pour tout $\mathbf{u} \in \mathbb{R}^2$ on a $A(\mathbf{u}, \mathbf{u}) = 0$ . 

Autrement dit, l'application A est une application 2-linéaire alternée. 

2. Étant donné trois vecteurs u, v et w de $R^{3}$ , le volume algébrique V(u, v, w) du parallélépipède construit à partir de ces vecteurs, voir la figure 8, vaut 

$$
V (\mathbf {u}, \mathbf {v}, \mathbf {w}) = \det (\mathbf {u}, \mathbf {v}, \mathbf {w}) = \det \left( \begin{array}{c c c} u _ {1} & v _ {1} & w _ {1} \\ u _ {2} & v _ {2} & w _ {2} \\ u _ {3} & v _ {3} & w _ {3} \end{array} \right)
$$

où $(u_{1}, u_{2}, u_{3})$ , $(v_{1}, v_{2}, v_{3})$ et $(w_{1}, w_{2}, w_{3})$ désignent respectivement les composantes des vecteurs $\mathbf{u}$ , $\mathbf{v}$ et $\mathbf{w}$ . Il résulte des propriétés du déterminant que l'application 

$$
\mathrm{V}: (\mathbf {u}, \mathbf {v}, \mathbf {w}) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \mapsto \det (\mathbf {u}, \mathbf {v}, \mathbf {w})
$$

est trilinéaire et vérifie A(u,v,w) = 0 dès que deux des trois vecteurs u, v, w sont égaux. Autrement dit, l'application V est une application trilinéaire alternée. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/4de3533f089086decbaf98cccc898b7ae9b844fc4772a87a74e2befce134f893.jpg)



Fig. 8 Parallélogramme et parallélépipède construits à partir des vecteurs u, v et u, v, w.


## Exercice 13.8 Produit vectoriel

Considérons l'application 

$$
f: (\mathbf {u}, \mathbf {v}) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \longmapsto (u _ {2} v _ {3} - u _ {3} v _ {2}, u _ {3} v _ {1} - u _ {1} v _ {3}, u _ {1} v _ {2} - u _ {2} v _ {1}) \in \mathbb {R} ^ {3},
$$

où $(u_{1}, u_{2}, u_{3})$ et $(v_{1}, v_{2}, v_{3})$ désignent respectivement les composantes de $\mathbf{u}$ et $\mathbf{v}$ dans la base canonique de $\mathbb{R}^3$ . 

1 - Montrer que $f$ est une application bilinéaire alternée. 

Étant donné deux vecteurs u et v de $\mathbb{R}^{3}$ , le vecteur $f(\mathbf{u},\mathbf{v})$ est appelé le produit vectoriel de u par v, et on le note $\mathbf{u} \wedge \mathbf{v}$ . 

2 - Montrer les propriétés suivantes, pour tout $(\mathbf{u},\mathbf{v},\mathbf{w})\in (\mathbb{R}^3)^3$ : 

a) $\mathbf{u} \wedge \mathbf{v} = -\mathbf{v} \wedge \mathbf{u}$ ; b) $\mathbf{u} \wedge \mathbf{u} = 0$ ; 

c) $(\mathbf{u} + \mathbf{v}) \wedge \mathbf{w} = \mathbf{u} \wedge \mathbf{w} + \mathbf{v} \wedge \mathbf{w};$ d) $\mathbf{w} \wedge (\mathbf{u} + \mathbf{v}) = \mathbf{w} \wedge \mathbf{u} + \mathbf{w} \wedge \mathbf{v}.$ 

Exercice 13.9 Produit mixte 

Considérons l'application 

$$
g: (\mathbf {u}, \mathbf {v}, \mathbf {w}) \in \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \times \mathbb {R} ^ {3} \longmapsto (\mathbf {u} \wedge \mathbf {v}) \cdot \mathbf {w} \in \mathbb {R},
$$

où ∧ désigne le produit vectoriel et · désigne le produit scalaire canonique entre deux vecteurs de $R^{3}$ . 

1 - Montrer que $g$ est une application trilinéaire alternée. 

2 - En déduire que pour tout $(\mathbf{u},\mathbf{v})\in\mathbb{R}^{3}\times\mathbb{R}^{3}$ le produit vectoriel $u\wedge v$ est un vecteur de $R^{3}$ orthogonal aux vecteurs u et v. 

Étant donné trois vecteurs u, v et w de $\mathbb{R}^{3}$ , le réel $g(\mathbf{u},\mathbf{v},\mathbf{w})$ est appelé le produit mixte de u, v et w, et on le note «u,v,w». 

3 - Comparer le produit mixte $\langle u, v, w \rangle$ et le volume du parallélépipède construit à partir des trois vecteurs u, v et w. 

4 - Montrer que pour tout $(\mathbf{u},\mathbf{v},\mathbf{w})\in \mathbb{R}^3\times \mathbb{R}^3\times \mathbb{R}^3$ on a. 

$$
\mathbf {u} \wedge (\mathbf {v} \wedge \mathbf {w}) = (\mathbf {w} \cdot \mathbf {u}) \mathbf {v} - (\mathbf {u} \cdot \mathbf {v}) \mathbf {w}.
$$

DÉFINITION 13.15 Soient U un ouvert de $\mathbb{R}^{n}$ et $p\in\mathbb{N}^{*}$ . On note $\Lambda^{p}(U)$ l'ensemble des applications définies sur U et à valeurs dans l'ensemble des applications p-linéaires alternées de $(\mathbb{R}^{n})^{p}$ dans $\mathbb{R}$ . De telles applications sont appelées formes différentielles de degré $p$ ou plus simplement $p$ -formes. 

Par convention, on appelle 0-forme (ou forme différentielle de degré 0) sur un ouvert U de $R^{n}$ toute application de U dans R. Bien entendu, la définition des p-formes avec p = 1 coïncide avec la définition des 1-formes donnée p. 956. 

## Exemples

1. L'application $x \in R^{2} \mapsto A$ où A est l'application 2-linéaire alternée définie par $^{(59)}$ $A : (\mathbf{u}, \mathbf{v}) \in (\mathbb{R}^{2})^{2} \mapsto \det(\mathbf{u}, \mathbf{v})$ est une 2-forme de $R^{2}$ . On dira $^{(60)}$ que c'est une 2-forme constante puisqu'à tout élément $x \in R^{2}$ elle associe l'application 2-linéaire alternée A qui ne dépend pas de x. 

2. Plus généralement, l'application $x \in R^{n} \mapsto \det$ où det est l'application déterminant (qui est une application n-linéaire alternée $^{(61)}$ ) définie par 

$$
\det: (\mathbf {u} _ {1}, \dots , \mathbf {u} _ {n}) \in (\mathbb {R} ^ {n}) ^ {n} \longmapsto \det (\mathbf {u} _ {1}, \dots , \mathbf {u} _ {n})
$$

est une $n$ -forme constante de $\mathbb{R}^n$ . 

## Cas particulier des 2-formes

On a vu $^{(62)}$ qu'il existe des 1-formes qui ont un rôle particulier : elles « engendrent » tous les autres 1-formes. On va construire des 2-formes qui ont un rôle similaire pour l'ensemble des 2-formes. Pour tout $(i,j)\in\{1,\ldots,n\}^{2}$ , l'application notée $dx_{i}\wedge dx_{j}$ et définie par 

$$
\mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}: (\mathbf {u}, \mathbf {v}) \in (\mathbb {R} ^ {n}) ^ {2} \longmapsto \det \left( \begin{array}{c c} u _ {i} & v _ {i} \\ u _ {j} & v _ {j} \end{array} \right)
$$

où $(u_1, \ldots, u_n)$ et $(v_1, \ldots, v_n)$ désignent respectivement les composantes de $\mathbf{u}$ et $\mathbf{v}$ dans la base canonique de $\mathbb{R}^n$ est une 2-forme constante sur $\mathbb{R}^n$ . On peut montrer que ces 2-formes « engendrent » tous les autres 2-formes. Il résulte des propriétés du déterminant que pour $(i, j) \in \{1, \ldots, n\}^2$ on a 

$$
\mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j} = - \mathrm{d} x _ {j} \wedge \mathrm{d} x _ {i}
$$

et qu'en particulier pour $i \in \{1, \ldots, n\}$ on a $\mathrm{d}x_i \wedge \mathrm{d}x_i = 0$ . Cela permet d'affirmer que pour décrire l'ensemble des 2-formes, il suffit de considérer uniquement les 2-formes $\mathrm{d}x_i \wedge \mathrm{d}x_j$ avec $1 \leqslant i < j \leqslant n$ . Plus précisément, on a la proposition suivante que nous admettrons. 

PROPOSITION 13.11 Soit $U$ un ouvert de $\mathbb{R}^{n}$ ; la famille $\{\mathrm{d}x_{i} \wedge \mathrm{d}x_{j}\}_{1 \leqslant i < j \leqslant n}$ engendre $\Lambda^{2}(U)$ au sens suivant: pour toute 2-forme $\omega \in \Lambda^{2}(U)$ il existe une unique famille d'applications $\{\alpha_{ij}\}_{1 \leqslant i < j \leqslant n}$ de $U$ dans $\mathbb{R}$ telle que 

$$
\omega = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {i - 1} \alpha_ {i j} \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}.
$$

Remarque La somme « double » $\sum_{i=1}^{n}\sum_{j=1}^{i-1}$ s'écrit aussi $\sum_{1\leqslant i<j\leqslant n}$ . Elle correspond à la somme sur tous les couples d'entiers $(i,j)\in\{1,\ldots,n\}^{2}$ tels que $i<j$ . 

Le cardinal de la famille $\{dx_i \wedge dx_j\}_{1 \leqslant i < j \leqslant n}$ est égal à $\frac{1}{2}n(n-1)$ . 

- Cette famille est vide pour $n=1$ , autrement dit la seule 2-forme sur un ouvert de $\mathbb{R}$ est la 2-forme nulle: $\Lambda^{2}(\mathbb{R})=\{0\}$ . 

- Lorsque $n=2$ , cette famille contient le seul élément $\mathrm{d}x_{1}\wedge\mathrm{d}x_{2}$ , ce qui montre que toutes les 2-formes de $\mathbb{R}^{2}$ sont du type $\omega=\alpha\,\mathrm{d}x_{1}\wedge\mathrm{d}x_{2}$ où $\alpha\in\mathcal{A}(U,\mathbb{R})$ . On pourra remarquer que cette 2-forme $\mathrm{d}x_{1}\wedge\mathrm{d}x_{2}$ est la 2-forme notée A dans les exemples des pp. 986 et 988. 

- Pour $n = 3$ , il existe trois 2-formes qui engendrent toutes les 2-formes de $\mathbb{R}^3$ ; ce sont les 2-formes $\mathrm{d}x_2 \wedge \mathrm{d}x_3$ , $\mathrm{d}x_3 \wedge \mathrm{d}x_1$ et $\mathrm{d}x_1 \wedge \mathrm{d}x_2$ . 

<table><tr><td>DÉFINITION 13.16 Soit ω = ∑i=1n ∑j=1i-1αij dxi ∧ dxj une 2-forme définie sur un ouvert U de Rn.</td></tr><tr><td>× La 2-forme ω est constante si pour tout (i, j) ∈ {1, ..., n}2 l&#x27;application αij est une application constante.</td></tr><tr><td>× La 2-forme ω est de classe Ck où k ∈ N∪{∞} si pour tout (i, j) ∈ {1, ..., n}2 l&#x27;application αij est une application de classe Ck.</td></tr></table>

## Cas particulier des 3-formes

Pour ce qui est des 3-formes d'un ouvert $U$ de $\mathbb{R}^{n}$ , on peut effectuer le même raisonnement que celui effectué avec les 2-formes. Pour tout $(i,j,k)\in\{1,\ldots,n\}^{3}$ , l'application notée $\mathrm{d}x_{i}\wedge\mathrm{d}x_{j}\wedge\mathrm{d}x_{k}$ et définie par 

$$
\mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j} \wedge \mathrm{d} x _ {k}: (\mathbf {u}, \mathbf {v}, \mathbf {w}) \in (\mathbb {R} ^ {n}) ^ {3} \longmapsto \det \left( \begin{array}{c c c} u _ {i} & v _ {i} & w _ {i} \\ u _ {j} & v _ {j} & w _ {j} \\ u _ {k} & v _ {k} & w _ {k} \end{array} \right).
$$

où $(u_{1},\ldots ,u_{n})$ et $(v_{1},\ldots ,v_{n})$ désignent respectivement les composantes de $\mathbf{u}$ et $\mathbf{v}$ dans la base canonique de $\mathbb{R}^n$ , est une 3-forme constante sur $\mathbb{R}^n$ . Les 3-formes d'un ouvert $U$ de $\mathbb{R}^n$ sont toutes du type 

$$
\omega = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {i - 1} \sum_ {k = 1} ^ {j - 1} \alpha_ {i j k} \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j} \wedge \mathrm{d} x _ {k},
$$

où $\alpha_{ijk}$ désigne une application de $U$ dans $\mathbb{R}$ . Notons que cette somme « triple » $\sum_{i=1}^{n} \sum_{j=1}^{i-1} \sum_{k=1}^{j-1} s'$ écrit aussi $\sum_{1 \leqslant i < j < k \leqslant n}$ . Le cardinal de la famille de 3-formes engendrant toutes les 3-formes de $\mathbb{R}^n$ est donc le cardinal de l'ensemble 

$$
\{(i, j, k) \in \{1, \dots , n \} ^ {3}; 1 \leqslant i <   j <   k \leqslant n \}.
$$

On en déduit en particulier que 

$$
\Lambda^ {3} (\mathbb {R}) = \Lambda^ {3} (\mathbb {R} ^ {2}) = \{0 \} \quad \text {et} \quad \Lambda^ {3} (\mathbb {R} ^ {3}) = \{\alpha \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}; \alpha \in \mathcal {A} (\mathbb {R} ^ {3}, \mathbb {R}) \}.
$$

On notera que la 3-forme $dx_{1} \wedge dx_{2} \wedge dx_{3}$ est la 3-forme notée V à la p. 986. 

## Décomposition des p-formes

On montre que plus généralement, une $p$ -forme $\omega$ sur un ouvert $U$ de $\mathbb{R}^n$ est toujours du type 

$$
\omega = \sum_ {1 \leqslant i _ {1} <   \dots <   i _ {p} \leqslant n} \alpha_ {i _ {1} \dots i _ {p}} \mathrm{d} x _ {i _ {1}} \wedge \dots \wedge \mathrm{d} x _ {i _ {p}}
$$

où chaque $\alpha_{i_1\ldots i_p}$ ( $1 \leqslant i_1 < \cdots < i_p \leqslant n$ ) est une application de $U$ dans $\mathbb{R}$ et où les $p$ -formes constantes $\mathrm{d}x_{i_1} \wedge \cdots \wedge \mathrm{d}x_{i_p}$ désignent des applications de $\mathbb{R}^p$ dans $\mathbb{R}$ définies de façon analogue aux 2-formes $\mathrm{d}x_i \wedge \mathrm{d}x_j$ et aux 3-formes $\mathrm{d}x_i \wedge \mathrm{d}x_j \wedge \mathrm{d}x_k$ données précédemment : la $p$ -forme $\mathrm{d}x_{i_1} \wedge \cdots \wedge \mathrm{d}x_{i_p}$ est l'application qui aux $p$ vecteurs $\mathbf{u}_1, \ldots, \mathbf{u}_p$ de $\mathbb{R}^n$ associe le déterminant 

$$
\det \left( \begin{array}{c c c c} u _ {1 i _ {1}} & u _ {2 i _ {1}} & & u _ {p i _ {1}} \\ u _ {1 i _ {2}} & u _ {2 i _ {2}} & & u _ {p i _ {2}} \\ \vdots & \vdots & & \vdots \\ u _ {1 i _ {p}} & u _ {2 i _ {p}} & & u _ {p i _ {p}} \end{array} \right)
$$

où $(u_{1},\ldots ,u_{n})$ et $(v_{1},\ldots ,v_{n})$ désignent respectivement les composantes de $\mathbf{u}$ et $\mathbf{v}$ dans la base canonique de $\mathbb{R}^n$ . 

Remarque Il résulte des propriétés du déterminant que si deux indices parmi les $p$ indices $i_1, \ldots, i_p$ sont égaux alors la $p$ -forme $\mathrm{d}x_{i_1} \wedge \cdots \wedge \mathrm{d}x_{i_p}$ est nulle. De même, si on échange deux indices alors on obtient la $p$ -forme opposée. Ainsi, pour $p = 2$ , on obtient 

$$
\forall (i, j) \in \{1, \dots , n \} ^ {2} \quad \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {i} = 0 \quad \text { et } \quad \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j} = - \mathrm{d} x _ {j} \wedge \mathrm{d} x _ {i},
$$

alors que lorsque $p = 3$ on a par exemple 

$$
\mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {1} = 0 \quad \text { et } \quad \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} = - \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {2}.
$$

À l'aide de cette décomposition des $p$ -formes, on construit une loi somme sur l'ensemble $\Lambda^{p}(U)$ : si $\omega = \sum_{1 \leqslant i_{1} < \ldots < i_{p} \leqslant n} \alpha_{i_{1} \ldots i_{p}} \mathrm{d}x_{i_{1}} \wedge \cdots \wedge \mathrm{d}x_{i_{p}}$ et $\widetilde{\omega} = \sum_{1 \leqslant i_{1} < \ldots < i_{p} \leqslant n} \beta_{i_{1} \ldots i_{p}} \mathrm{d}x_{i_{1}} \wedge \cdots \wedge \mathrm{d}x_{i_{p}}$ sont deux $p$ -formes alors on définit la $p$ -forme somme de $\omega$ et $\widetilde{\omega}$ de la manière suivante : 

$$
\omega + \widetilde {\omega} = \sum_ {1 \leqslant i _ {1} <   \dots <   i _ {p} \leqslant n} \left(\alpha_ {i _ {1} \dots i _ {p}} + \beta_ {i _ {1} \dots i _ {p}}\right) \mathrm{d} x _ {i _ {1}} \wedge \dots \wedge \mathrm{d} x _ {i _ {p}}.
$$

On définit le produit d'une p-forme $\omega = \sum_{1 \leqslant i_1 < \ldots < i_p \leqslant n} \alpha_{i_1 \ldots i_p} \, dx_{i_1} \wedge \cdots \wedge dx_{i_p}$ par une application f de U dans R de la façon suivante : 

$$
f \omega = \sum_ {1 \leqslant i _ {1} <   \dots <   i _ {p} \leqslant n} \left(f \alpha_ {i _ {1} \dots i _ {p}}\right) \mathrm{d} x _ {i _ {1}} \wedge \dots \wedge \mathrm{d} x _ {i _ {p}}.
$$

## Produit extérieur

Nous avons introduit, sans le mentionner explicitement, une loi sur l'ensemble des formes différentielles appelée produit extérieur et noté ∧. Le produit des deux 1-formes $dx_{i}$ et $dx_{j}$ est la 2-forme $dx_{i} \wedge dx_{j}$ , le produit de la 1-forme $dx_{i}$ et de la 2-forme $dx_{j} \wedge dx_{k}$ est la 3-forme $dx_{i} \wedge dx_{j} \wedge dx_{k}$ , etc. Puisque chaque forme différentielle se décompose selon une famille de formes différentielles $\{dx_{i_{1}} \wedge \cdots \wedge dx_{i_{p}}\}_{1 \leqslant i_{1} \leqslant \ldots \leqslant i_{p} \leqslant n}$ , on prolonge par linéarité le produit extérieur à toute p-forme sur le principe suivant : le produit extérieur des deux 1-formes $\sum_{i=1}^{n} \alpha_{i} dx_{i}$ et $\sum_{j=1}^{n} \beta_{j} dx_{j}$ est la 2-forme 

$$
\left(\sum_ {i = 1} ^ {n} \alpha_ {i} \mathrm{d} x _ {i}\right) \wedge \left(\sum_ {j = 1} ^ {n} \beta_ {j} \mathrm{d} x _ {j}\right) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {n} \alpha_ {i} \beta_ {j} \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}.
$$

Malgré leur notation commune, on prendra garde à ne pas confondre le produit extérieur entre deux formes différentielles $\omega$ et $\widetilde{\omega}$ , noté $\omega \wedge \widetilde{\omega}$ et le produit vectoriel entre deux vecteurs $\mathbf{u}$ et $\mathbf{v}$ , noté $\mathbf{u} \wedge \mathbf{v}$ . 

Exemple En utilisant la remarque de la p. 991, on établit que le produit extérieur des deux 1-formes $\omega = \sum_{i=1}^{n} \alpha_i \mathrm{d}x_i$ et $\widetilde{\omega} = \sum_{j=1}^{n} \beta_j \mathrm{d}x_j$ s'écrit 

$$
\begin{array}{r l} & {\left(\sum_ {i = 1} ^ {n} \alpha_ {i} \mathrm{d} x _ {i}\right) \wedge \left(\sum_ {j = 1} ^ {n} \beta_ {j} \mathrm{d} x _ {j}\right) = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {i - 1} \alpha_ {i} \beta_ {j} \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}} \\ & {\qquad + \sum_ {i = 1} ^ {n} \alpha_ {i} \beta_ {i} \underbrace {\mathrm{d} x _ {i} \wedge \mathrm{d} x _ {i}} _ {= 0} + \sum_ {i = 1} ^ {n} \sum_ {j = i + 1} ^ {n} \alpha_ {i} \beta_ {j} \underbrace {\mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}} _ {= - \mathrm{d} x _ {j} \wedge \mathrm{d} x _ {i}}} \\ & {\qquad = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {i - 1} (\alpha_ {i} \beta_ {j} - \alpha_ {j} \beta_ {i}) \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}.} \end{array}
$$

En prenant $\omega = \widetilde{\omega}$ on en déduit que pour toute 1-forme $\omega$ on a $\omega \wedge \omega = 0$ . 

Exercice 13.10 Soit $\omega = \mathrm{d}x_{1} \wedge \mathrm{d}x_{2} + \mathrm{d}x_{3} \wedge \mathrm{d}x_{4}$ une 2-forme de $\mathbb{R}^{n}$ où $n$ est un entier supérieur ou égal à 4. Calculer $\omega \wedge \omega$ . 

## 13.4.2 Intégrale d'une 2-forme sur une surface de $\mathbb{R}^3$

Considérons une application continue $\alpha$ d'un ouvert $U$ de $\mathbb{R}^3$ à valeurs dans $\mathbb{R}^3$ et une surface paramétrée $S$ de $\mathbb{R}^3$ incluse dans $U$ dont un paramétrage est l'application $\varphi \in \mathcal{C}^1(K, U)$ . Dans la section 13.3, nous avons défini l'intégrale $\int_S \alpha \cdot \mathrm{d}s$ de $\alpha$ à travers la surface $S$ de la façon suivante : 

$$
\int_ {S} \alpha \cdot \mathrm{d} \mathbf {s} = \int_ {K} \alpha (\varphi (u, v)) \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v,
$$

$$
\mathrm{ou} \mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v).
$$

On peut associer à l'application $\alpha : \mathbf{x} \in U \mapsto (\alpha_1(\mathbf{x}), \alpha_2(\mathbf{x}), \alpha_3(\mathbf{x})) \in \mathbb{R}^3$ la 2-forme $\omega = \alpha_1 \, \mathrm{d}x_2 \wedge \mathrm{d}x_3 + \alpha_2 \, \mathrm{d}x_3 \wedge \mathrm{d}x_1 + \alpha_3 \, \mathrm{d}x_1 \wedge \mathrm{d}x_2$ . En utilisant la proposition 13.11, on montre que l'application qui à $\alpha$ associe $\omega$ est bijective. Cela conduit à définir l'intégrale d'une 2-forme de la manière suivante. 

DÉFINITION 13.17 Soient $U$ un ouvert de $\mathbb{R}^{3}$ , $S$ une surface de $\mathbb{R}^{3}$ paramétrée, orientable, de classe $\mathcal{C}^{1}$ incluse dans $U$ et 

$$
\omega = \alpha_ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \alpha_ {2} \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} + \alpha_ {3} \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}
$$

une 2-forme continue sur $U$ . 

On appelle intégrale de la 2-forme $\omega$ sur la surface $S$ l'intégrale de l'application $\alpha : \mathbf{x} \in U \mapsto (\alpha_1(\mathbf{x}), \alpha_2(\mathbf{x}), \alpha_3(\mathbf{x}))$ sur $S$ ; en d'autres termes 

$$
\int_ {S} \omega = \int_ {S} \alpha \cdot \mathrm{d} \mathbf {s}.
$$

Exemple Considérons sur $\mathbb{R}^3$ la 2-forme $\omega = x_1 \, \mathrm{d}x_2 \wedge \mathrm{d}x_3$ et la surface paramétrée $^{(63)}$ $S$ de $\mathbb{R}^3$ dont un paramétrage est 

$$
\varphi : (u, v) \in K \longmapsto (u, v, u ^ {2} + v ^ {2}) \in \mathbb {R} ^ {3}
$$

où $K$ est le disque de $\mathbb{R}^{2}$ de centre $(0,0)$ et de rayon 1. Intégrer $\omega$ sur $S$ revient à intégrer l'application $\alpha:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(x_{1},0,0)\in\mathbb{R}^{3}$ sur la surface $S$ ; on a : 

$$
\int_ {S} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} = \int_ {S} \alpha \cdot \mathrm{d} \mathbf {s}.
$$

Pour $(u,v)\in K$ , un vecteur normal à la surface au point $\varphi (u,v)$ est 

$$
\mathbf {N} (u, v) = \frac {\partial \varphi}{\partial u} (u, v) \wedge \frac {\partial \varphi}{\partial u} (u, v) = (2 u, 2 v, 1)
$$

et $\alpha(\varphi(u,v))=(u,0,0)$ . L'intégrale de la 2-forme $\omega$ sur la surface $S$ est donc 

$$
\int_ {S} \omega = \int_ {S} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} = \int_ {K} \alpha (\varphi (u, v)) \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v = \int_ {K} 2 u ^ {2} \mathrm{d} u \mathrm{d} v.
$$

En utilisant un changement de variable en coordonnées polaires, on obtient 

$$
\int_ {S} \omega = \int_ {0} ^ {2 \pi} \int_ {0} ^ {1} 2 r ^ {2} \cos (\theta) ^ {2} r \mathrm{d} r \mathrm{d} \theta = \left(\int_ {0} ^ {2 \pi} \cos (\theta) ^ {2} \mathrm{d} \theta\right) \left(\int_ {0} ^ {1} 2 r ^ {3} \mathrm{d} r\right) = \frac {\pi}{2}.
$$

Exercice 13.11 Calculer l'intégrale de la 2-forme 

$$
\omega : (x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3} \longmapsto x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}
$$

sur la surface $S = \{(x_1, x_2, x_3) \in \mathbb{R}^3; x_3 = 1 \text{ et } (x_1, x_2) \in K\}$ où $K$ est un sous-ensemble borné quelconque de $\mathbb{R}^2$ . 

On a vu que la quantité dx pouvait être interprétée comme le « vecteur » de $R^{n}$ dont les n composantes correspondent aux 1-formes qui engendrent toutes les 1-formes de $R^{n}$ , c'est-à-dire dx = (dx₁, ..., dxₙ). Chacune de ces 1-formes pouvant être assimilée à un déplacement infinitésimal dans une direction de la base canonique de $R^{n}$ , la quantité dx peut être interprétée comme un déplacement infinitésimal de $R^{n}$ . De même, d'après la définition 13.17, la quantité ds peut être interprétée comme le « vecteur » de $R^{3}$ dont les 3 composantes correspondent aux 2-formes qui engendrent toutes les 2-formes de $R^{3}$ , c'est-à-dire que l'on peut considérer que ds = (dx₂ ∧ dx₃, dx₃ ∧ dx₁, dx₁ ∧ dx₂). Chacune de ces 2-formes étant assimilable à une mesure d'aire infinitésimale $^{(64)}$ , la quantité ds peut être interprétée comme un élément d'aire infinitésimal. 

## 13.4.3 Intégrale d'une $p$ -forme sur un sous-ensemble de dimension $p$ de $\mathbb{R}^n$

Nous avons défini p. 968 l'intégrale d'une 1-forme de $\mathbb{R}^{n}$ sur une courbe paramétrée de $\mathbb{R}^{n}$ . La définition 13.17 permet d'intégrer une 2-forme de $\mathbb{R}^{n}$ sur une surface paramétrée de $\mathbb{R}^{n}$ . Plus généralement, on peut définir l'intégrale d'une $p$ -forme de $\mathbb{R}^{n}$ sur des sous-ensembles de $\mathbb{R}^{n}$ appelés sous-variétés de dimension $p$ de $\mathbb{R}^{n}$ . Sans entrer dans les détails, une sous-variété de dimension 1 est une courbe et une sous-variété de dimension 2 est une surface. La notion générale de sous-variété ne sera pas abordée dans ce cours, nous allons uniquement donner quelques-unes de leurs propriétés, utiles pour la suite du chapitre, en les illustrant dans le cas $p \leqslant 3$ et $n = 3$ . 

## Exemples

1. Les sous-variétés de dimension 0 de $\mathbb{R}^3$ correspondent aux points de $\mathbb{R}^3$ . 

2. La spirale $V_{1} = \{(\cos(t), \sin(t), t) \in \mathbb{R}^{3} ; t \in [0, 2\pi]\}$ est une sous-variété de dimension 1 de $\mathbb{R}^{3}$ . 

3. Le « morceau » de paraboloïde $V_2 = \{(x_1, x_2, x_1^2 + x_2^2) ; x_1^2 + x_2^2 \leqslant 1\}$ est une sous-variété de dimension 2 de $\mathbb{R}^3$ . 

4. La boule fermée $V_{3} = \{(x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3} ; x_{1}^{2} + x_{2}^{2} + x^{3} \leqslant 1\}$ est une sous-variété de dimension 3 de $\mathbb{R}^{3}$ . 

Certaines sous-variétés possèdent des points particuliers qui forment ce que l'on appelle le bord de la sous-variété. Si une sous-variété V est de dimension $p \in N^{*}$ et possède un bord, noté $\partial V$ , alors celui-ci est une sous-variété de dimension p - 1. Reprenons les exemples précédents. 

## Exemples

1. La spirale $V_{1}$ est une sous-variété à bord. Son bord correspond aux deux extrémités de la courbe, c'est-à-dire que l'on a $\partial V_{1} = \{(1,0,0),(1,0,2\pi)\}$ , voir la figure 9 à droite. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/d307ef2a9f87c9b9dbf4bef2a2f36e8e96aab048cecaf265f9f9c5132969c1c3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/95322ee653e94f3f3faba8cf82bf0b4ef2401aaea521993f950405f3c7b8b307.jpg)



Fig. 9 Orientation d'une variété de dimension 2 (à gauche) ou de dimension 1 (à droite) et l'orientation induite de son bord.


2. Le « morceau » de paraboloïde $V_2$ est une sous-variété dont le bord $\partial V_2$ est le cercle dans le plan $x_3 = 1$ de centre $(0,0,1)$ et de rayon 1, voir la figure 9 à gauche. L'ensemble $\partial V_2$ est une sous-variété de dimension 1 qui n'a pas de bord. 

3. Le bord $\partial V_{3}$ de la boule fermée $V_{3}$ est la sphère de $\mathbb{R}^{3}$ de centre $(0,0,0)$ et de rayon 1. L'ensemble $\partial V_{3}$ est une sous-variété de dimension 2 qui n'a pas de bord. 

On a vu que l'orientation du domaine jouait un rôle dans les calculs d'intégrales, que ce soit pour intégrer une 1-forme sur une courbe ou pour intégrer une 2-forme sur une surface. Pour intégrer une p-forme sur une sous-variété de dimension p, il faut que celle-ci soit orientable. On peut noter que si une sous-variété possédant un bord est orientable alors il existe une orientation « induite » pour le bord de cette variété. 

## Exemples

1. On a vu que toutes les courbes régulières sont orientables (l'orientation étant donnée par le vecteur tangent). Le bord d'une sous-variété de dimension 1 étant réduit aux deux extrémités de la courbe, on oriente ce bord en affectant les signes + et - aux deux extrémités (voir la figure 9 à droite dans le cas de la variété $V_1$ ). 

2. Une surface orientable peut être orientée en imposant le sens du vecteur normal en tout point. L'orientation induite sur le bord d'une telle surface s'obtient en appliquant la règle du bonhomme d'Ampère : « laisser la surface sur la gauche lorsqu'on parcourt le bord » (voir la figure 9 à gauche dans le cas de la variété $V_2$ ). 

## 13.4.4 Différentielle extérieure

Rappelons $^{(65)}$ que U étant un ouvert de $R^{n}$ et k un entier naturel, on note $\Lambda^{k}(U)$ l'ensemble des k-formes sur U. En particulier, $\Lambda^{0}(U)$ correspond à l'ensemble des applications de U dans R. Afin de regrouper toutes les formes différentielles dans un seul ensemble, on définit 

$$
\Lambda (U) = \bigcup_ {k \in \mathbb {N}} \Lambda^ {k} (U).
$$

PROPOSITION 13.12 Il existe un unique opérateur d nommé différentielle qui à toute $(k-1)$ -forme $\omega$ , où $k \in N^{*}$ , de classe $C^{1}$ fait correspondre une k-forme d $\omega$ en satisfaisant aux conditions suivantes. 

1. L'opérateur d est R-linéaire, c'est-à-dire 

$$
\forall (\lambda , \mu) \in \mathbb {R} ^ {2} \quad \forall (\omega , \widetilde {\omega}) \in \Lambda (U) \quad \mathrm{d} (\lambda \omega + \mu \widetilde {\omega}) = \lambda \mathrm{d} \omega + \mu \mathrm{d} \widetilde {\omega}.
$$

2. L'opérateur d associe à toute application f de U dans R de classe $C^{1}$ sa différentielle, c'est-à-dire 

$$
\forall f \in \mathcal {C} ^ {1} (U, \mathbb {R}) \quad \mathrm{d} f = \sum_ {j = 1} ^ {n} \frac {\partial f}{\partial x _ {j}} \mathrm{d} x _ {j}.
$$

3. Pour tous $f \in \mathcal{C}^1(U, \mathbb{R})$ et $\omega \in \Lambda(U)$ on $a$ $\mathrm{d}(f\omega) = \mathrm{d}f \wedge \omega + f\mathrm{d}\omega$ . 

4. Pour tout $\omega \in \Lambda(U)$ de classe $\mathcal{C}^2$ on $a$ $\mathrm{d}(\mathrm{d}\omega) = 0$ . 

Comme l'indique la propriété 2 de la proposition 13.12, cet opérateur d prolonge l'« opérateur de différentiation » vu pour les fonctions de plusieurs variables (voir le chap. 8). Étudions plus précisément comment il « transforme » une 1-forme en une 2-forme. Considérons ω une 1-forme définie sur un ouvert U de R $^{n}$ , de classe C $^{1}$ . D'après la proposition 13.6, il existe n applications α $_{1}$ ,... , α $_{n}$ de U dans R telles que 

$$
\omega = \sum_ {j = 1} ^ {n} \alpha_ {j} \mathrm{d} x _ {j}.\tag{20}
$$

En utilisant les règles de calcul données pour l'opérateur différentiel d dans la proposition 13.12, on obtient 

$$
\begin{array}{r l} & {\mathrm{d} \omega = \mathrm{d} \left(\sum_ {j = 1} ^ {n} \alpha_ {j} \mathrm{d} x _ {j}\right) = \sum_ {j = 1} ^ {n} \mathrm{d} (\alpha_ {j} \mathrm{d} x _ {j}) = \sum_ {j = 1} ^ {n} \big (\mathrm{d} \alpha_ {j} \wedge \mathrm{d} x _ {j} + \alpha_ {j} \mathrm{d} (\mathrm{d} x _ {j}) \big)} \\ & {\qquad = \sum_ {j = 1} ^ {n} \left(\sum_ {i = 1} ^ {n} \frac {\partial \alpha_ {j}}{\partial x _ {i}} \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}\right).} \end{array}
$$

Puisque pour tout $(i,j)\in \{1,\ldots ,n\} ^2$ on a $\mathrm{dx}_i\wedge \mathrm{dx}_j = -\mathrm{dx}_j\wedge \mathrm{dx}_i$ , on en déduit que 

$$
\mathrm{d} \omega = \sum_ {i = 1} ^ {n} \sum_ {j = 1} ^ {i - 1} \left(\frac {\partial \alpha_ {j}}{\partial x _ {i}} - \frac {\partial \alpha_ {i}}{\partial x _ {j}}\right) \mathrm{d} x _ {i} \wedge \mathrm{d} x _ {j}.\tag{21}
$$

Ainsi, la différentielle d'une 1-forme donnée par la relation (20) est la 2-forme donnée par la relation (21). 

Par exemple, la différentielle de la 1-forme de $\mathbb{R}^2$ définie par $\omega = \alpha_{1}\mathrm{d}x_{1} + \alpha_{2}\mathrm{d}x_{2}$ vaut $\mathrm{d}\omega = \left(\frac{\partial\alpha_2}{\partial x_1} -\frac{\partial\alpha_1}{\partial x_2}\right)\mathrm{d}x_1\wedge \mathrm{d}x_2.$ 

L'opérateur d « transforme » de la même manière les 2-formes en 3-formes. Considérons une 2-forme $\omega$ sur $\mathbb{R}^{3}$ . On sait d'après la proposition 13.11 qu'il existe 3 applications $\alpha_{1}, \alpha_{2}$ et $\alpha_{3}$ de $\mathbb{R}^{2}$ dans $\mathbb{R}$ telles que 

$$
\omega = \alpha_ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \alpha_ {2} \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} + \alpha_ {3} \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}.
$$

Compte tenu du fait que $dx_{i} \wedge dx_{j} \wedge dx_{k} = 0$ dès que deux indices parmi $\{i, j, k\}$ sont égaux, d'après la proposition 13.12, la 3-forme dω est donnée par 

$$
\mathrm{d} \omega = \left(\frac {\partial \alpha_ {1}}{\partial x _ {1}} + \frac {\partial \alpha_ {2}}{\partial x _ {2}} + \frac {\partial \alpha_ {3}}{\partial x _ {3}}\right) \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}.
$$

En introduisant les notations 

$$
\mathrm{d} \mathbf {s} = \left( \begin{array}{l} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \\ \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \end{array} \right) \quad \text { et } \quad \mathrm{d} v = \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}
$$

on obtient formellement $\omega = \alpha \cdot \mathrm{ds}$ et $\mathrm{d}\omega = \mathrm{div}(\alpha)\mathrm{d}v$ . 

Exercice 13.12 Soit $\omega$ une 1-forme de $\mathbb{R}^3$ dont la décomposition dans la famille $\{\mathrm{d}x_1, \mathrm{d}x_2, \mathrm{d}x_3\}$ est $\omega = \alpha_1 \mathrm{d}x_1 + \alpha_2 \mathrm{d}x_2 + \alpha_3 \mathrm{d}x_3$ où pour tout $i \in \{1, 2, 3\}$ , $\alpha_i$ est une application de $\mathbb{R}^3$ dans $\mathbb{R}$ de classe $\mathcal{C}^1$ . 

1 - Déterminer l'expression de la différentielle dω en la décomposant selon la famille $\{dx_{2} \wedge dx_{3}, dx_{3} \wedge dx_{1}, dx_{1} \wedge dx_{2}\}$ . 

2 - En utilisant les notations 

$$
\mathrm{d} \mathbf {x} = \left( \begin{array}{c} \mathrm{d} x _ {1} \\ \mathrm{d} x _ {2} \\ \mathrm{d} x _ {3} \end{array} \right) \quad \text {et} \quad \mathrm{d} \mathbf {s} = \left( \begin{array}{c} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \\ \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \end{array} \right),
$$

vérifier que l'on peut écrire « formellement » $\omega = \alpha \cdot dx$ et $d\omega = \text{rot}(\alpha) \cdot ds$ . 

## 13.4.5 Théorème de Stokes

Imaginons un conservateur de musée voulant contrôler à chaque instant le nombre de personnes qui est à l'intérieur de son musée. Il décide d'installer des portillons automatiques à l'entrée et à la sortie du musée. Si au début de la journée le musée est vide alors le conservateur peut à tout instant de la journée avoir, grâce à cette donnée « au bord », une information globale à l'intérieur du musée $^{(66)}$ . 

De façon similaire, le théorème de Stokes permet de connaître l'intégrale (assimilable à une somme) d'une forme différentielle dω sur une variété Ω à partir de la donnée de la forme différentielle ω sur le bord ∂Ω de Ω. 

THÉORÈME 13.2 (Théorème de Stokes)
Soit $(n,p) \in \mathbb{N}^* \times \mathbb{N}^*$ tel que $p \leqslant n$ . Si $\omega$ est une forme différentielle de degré $p - 1$ et de classe $C^1$ sur un ouvert $U$ de $\mathbb{R}^n$ et $\Omega$ une sous-variété bornée orientable de $\mathbb{R}^n$ de dimension $p$ contenue dans $U$ alors
[ \int_{\Omega} d\omega = \int_{\partial\Omega} \omega. \tag{22} ] 

La démonstration de cette égalité dépasse le cadre de ce cours. Son énoncé est néanmoins intéressant car le théorème de Stokes, dont la formulation est très générale, englobe un certain nombre de formules intégrales très utilisées en physique : la formule de Green-Riemann, celle de Stokes et la formule d'Ostrogradski. Ces différentes formules correspondent au théorème 13.2 dans le cas de valeurs particulières des nombres p et n. Ce sont ces cas que nous allons détailler dans ce qui suit. 

Remarque On a vu à plusieurs reprises dans ce chapitre que l'on sait intégrer des objets de « dimension » k sur des ensembles de même « dimension ». On peut s'assurer que dans la relation (22), ce principe est respecté : dω est une p-forme que l'on intègre sur Ω qui est de dimension p ; de même ω est une (p - 1)-forme que l'on intègre sur ∂Ω qui est de dimension p - 1. 

## Le théorème de Stokes pour les fonctions de la variable réelle

Écrivons le théorème de Stokes lorsque $n=1$ . L'entier $p\in\mathbb{N}^{*}$ doit vérifier $p\leqslant n$ et on a par conséquent $p=1$ . Le théorème de Stokes affirme que si $\omega$ est une forme différentielle de degré 0 et de classe $\mathcal{C}^{1}$ sur $\mathbb{R}$ et si $\Omega$ une sous-variété orientable de $\mathbb{R}$ de dimension 1 alors $\int_{\Omega}\mathrm{d}\omega=\int_{\partial\Omega}\omega$ . Explicitons ce résultat. 

STOKES, George-Gabriel (1819, Skreen, Irlande - 1903, Cambridge, Angleterre). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/7ebc31537a368978b02ce929cd17868ec614b58b43dd91bbde9c688f07c21dc4.jpg)


Stokes est connu pour ses recherches en mécanique des fluides, en particulier sur la modélisation de la viscosité. Au cours de ses travaux, il a été amené à analyser des variétés (courbes de l'espace, surfaces, volumes) décrivant les systèmes physiques étudiés. L'énoncé de la formule de Stokes est dû à Lord Kelvin. Stokes reprend cet énoncé dans une question d'examen pour le prix Smith à l'Université de Cambridge en 1854. Cependant la première démonstration publiée de cette formule semble avoir été celle de Hermann Hankel en 1861. 

Les formes différentielles de degré 0 sur $\mathbb{R}$ sont les applications de $\mathbb{R}$ dans $\mathbb{R}$ et les sous-variétés de $\mathbb{R}$ de dimension 1 sont des segments (plus exactement des réunions de segments) du type $]a, b[$ . La différentielle d'une application $f \in \mathcal{C}^{1}(\mathbb{R}, \mathbb{R})$ est la 1-forme $df = f'\, dx$ et le bord du segment $]a, b[$ est le couple orienté $^{(67)}$ de points $\{(a, -), (b, +)\}$ . Le théorème de Stokes s'énonce dans ce cas particulier de la manière suivante : si $f$ est une application de $\mathbb{R}$ dans $\mathbb{R}$ de classe $\mathcal{C}^{1}$ et $]a, b[$ un segment de $\mathbb{R}$ alors 

$$
\int_ {a} ^ {b} f ^ {\prime} (x) \mathrm{d} x = f (b) - f (a).
$$

Remarque Écrite ainsi, la formule de Stokes suggère que l'intégration est la « procédure inverse » de la dérivation. L'intégrale d'une application $f$ de $\mathbb{R}$ dans $\mathbb{R}$ entre deux réels $a$ et $b$ correspond à l'aire algébrique de la surface comprise entre la représentation graphique de l'application $f$ et l'axe des abscisses. La dérivée d'une application de $\mathbb{R}$ dans $\mathbb{R}$ correspond à la pente de la tangente à la courbe représentant $f$ . Le théorème de Stokes qui relie les deux notions d'intégration et de dérivation est parfois appelé théorème fondamental de l'analyse. 

## Formule de Green-Riemann

Explicitons le théorème de Stokes lorsque n = 2; l'entier p peut prendre les deux valeurs p = 1 ou p = 2. 

Lorsque $p=1$ , l'ensemble $\Omega$ est une courbe, que l'on notera $C$ , du plan $\mathbb{R}^{2}$ dont le bord est réduit à deux points $A$ et $B$ (que l'on peut orienter grâce à l'orientation de la courbe $C$ ). Les 0-formes de $\mathbb{R}^{2}$ étant assimilées aux applications de $\mathbb{R}^{2}$ dans $\mathbb{R}$ , la formule de Stokes s'écrit 

$$
\int_ {C} \mathrm{d} f = f (B) - f (A).
$$

On retrouve la proposition 13.8 p. 970. 

GREEN, George (1793, Sneinton, Angleterre - 1841, Sneinton). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/69280d45afd3efdadb5ed6bc4857c61b8705045350cb2b3d8fac6773ddb439ea.jpg)


Physicien anglais autodidacte (il n'a passé qu'un an environ à l'école, entre 8 et 9 ans et fut apprenti boulanger), Green intégra l'Université de Cambridge comme étudiant en 1833 à l'âge de 40 ans. Il avait écrit en 1828 un Essai sur l'application de l'analyse mathématique aux théories de l'électricité et du magnétisme. Il enseigna à Cambridge jusqu'à ce qu'il tombe malade en 1840. Ses travaux sur l'électricité, le magnétisme et l'électrostatique le conduirent à d'importants résultats sur l'intégration des formes différentielles sur un contour du plan mais ceux-ci furent peu reconnus par la communauté scientifique de son vivant. 

Intéressons-nous au cas $p = 2$ . Une sous-variété $\Omega$ de dimension 2 dans le plan $\mathbb{R}^2$ est un sous-ensemble de $\mathbb{R}^2$ , que l'on notera $D$ , contenant un ouvert non vide et possédant un bord qui est une courbe $C$ du plan, régulière et sans point double. Lorsque $p = 2$ , la forme différentielle $\omega$ est une 1-forme de $\mathbb{R}^2$ , de classe $\mathcal{C}^1$ . On sait $^{(68)}$ qu'elle s'écrit $\omega = \alpha_1 dx_1 + \alpha_2 dx_2$ où $\alpha_1$ et $\alpha_2$ sont deux applications de classe $\mathcal{C}^1$ de $\mathbb{R}^2$ dans $\mathbb{R}$ . On a vu à la p. 997 que la 2-forme $d\omega$ est 

$$
\mathrm{d} \omega = \left(\frac {\partial \alpha_ {2}}{\partial x _ {1}} - \frac {\partial \alpha_ {1}}{\partial x _ {2}}\right) \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}.
$$

Dans ce cas ( $n = 2$ et $p = 2$ ) le théorème de Stokes prend le nom de formule de Green-Riemann. 

PROPOSITION 13.13 (Formule de Green-Riemann)  
Soit $D$ un sous-ensemble borné de $\mathbb{R}^2$ possédant un bord $C$ qui est une courbe régulière et sans point double. Si $\alpha_1$ et $\alpha_2$ sont deux fonctions de classe $\mathcal{C}^1$ sur $\overline{D}$ alors 

$$
\int_ {D} \left(\frac {\partial \alpha_ {2}}{\partial x _ {1}} - \frac {\partial \alpha_ {1}}{\partial x _ {2}}\right) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {C} (\alpha_ {1} \mathrm{d} x _ {1} + \alpha_ {2} \mathrm{d} x _ {2}).
$$

Remarque Dans cette égalité, $dx_{1}dx_{2}$ est vue comme une notation. On devrait écrire $dx_{1}\wedge dx_{2}$ . On remarque que la 1-forme $dx_{1}\wedge dx_{2}$ engendre l'ensemble $\Lambda^{2}(\mathbb{R}^{2})$ et prend en compte l'orientation du sous-ensemble D de $R^{2}$ . 

Une application importante de la formule de Green-Riemann est donnée par le corollaire suivant. 

COROLLAIRE 13.3 Si D est un sous-ensemble borné de $\mathbb{R}^2$ possédant un bord qui est une courbe C régulière et sans point double alors l'aire de D est donnée par 

$$
\operatorname{Aire} (D) = \int_ {C} x _ {1} \mathrm{d} x _ {2} = \int_ {C} - x _ {2} \mathrm{d} x _ {1} = \frac {1}{2} \int_ {C} (x _ {1} \mathrm{d} x _ {2} - x _ {2} \mathrm{d} x _ {1}).
$$

Démonstration Rappelons que l'aire de $D$ est donnée par $\int_{D} \mathrm{d}x_{1}\mathrm{d}x_{2}$ . Le résultat du corollaire 13.3 se démontre en utilisant la proposition 13.13 avec les applications $\alpha_{1}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto 0$ et $\alpha_{2}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{1}$ . Pour tout $(x_{1}, x_{2}) \in \mathbb{R}^{2}$ on a 

$$
\frac {\partial \alpha_ {2}}{\partial x _ {1}} (x _ {1}, x _ {2}) = 1 \quad \mathrm{et} \quad \frac {\partial \alpha_ {1}}{\partial x _ {2}} (x _ {1}, x _ {2}) = 0,
$$

d'où la relation 

$$
\int_ {D} \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {C} \alpha_ {2} \mathrm{d} x _ {2}.
$$

En notant abusivement $\int_{C} \alpha_{2} \, \mathrm{d}x_{2} = \int_{C} x_{1} \, \mathrm{d}x_{2}$ , on obtient la première égalité du corollaire. On obtient la seconde égalité de la même manière en choisissant cette fois-ci $\alpha_{1}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto x_{2}$ et $\alpha_{2}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto 0$ . La troisième égalité s'obtient quant à elle en choisissant dans le théorème 13.13 les applications $\alpha_{1}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto -\frac{1}{2}x_{2}$ et $\alpha_{2}: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto \frac{1}{2}x_{1}$ . 

Exemple Considérons le Folium de Descartes qui est la courbe C du plan $R^{2}$ d'équation implicite 

$$
x _ {1} ^ {3} + x _ {2} ^ {3} = 3 x _ {1} x _ {2}.
$$

Cette courbe fait une boucle (voir la figure 10) dont il semble a priori difficile de calculer l'aire. Le corollaire 13.3 permet d'effectuer ce calcul. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/96c54077713600941cb3ccd041ce3e535d5ed1e30d0bddfb7aed7d2c2dfe53f5.jpg)



Fig. 10 Le Folium de Descartes


dt 

Dans un premier temps, on détermine un paramétrage de la courbe C en cherchant $^{(69)}$ l'intersection de C avec toutes les droites $D_{t}$ d'équation $x_{2} = tx_{1}, t \in R$ , passant par $(0,0)$ . On a 

$$
\left(x _ {1}, x _ {2}\right) \in C \cap D _ {t} \quad \Longleftrightarrow \quad \left( \begin{array}{l l l} x _ {1} ^ {3} + x _ {2} ^ {3} = 3 x _ {1} x _ {2} & \text { et } & x _ {2} = t x _ {1} \end{array} \right).
$$

En utilisant l'expression $x_{2} = tx_{1}$ dans l'équation de $C$ , on a 

$$
\left(x _ {1}, x _ {2}\right) \in C \cap D _ {t} \quad \Longleftrightarrow \quad \left( \begin{array}{l l l} x _ {1} ^ {3} + t ^ {3} x _ {1} ^ {3} = 3 t x _ {1} ^ {2} & \text { et } & x _ {2} = t x _ {1} \end{array} \right).
$$

Il s'agit donc de résoudre, pour $t \in \mathbb{R}$ fixé, l'équation $x_1^3 + t^3 x_1^3 = 3tx_1^2$ . On remarque que si $t = -1$ , cette équation admet $x_1 = 0$ pour unique solution alors que si $t \neq -1$ , c'est une équation polynomiale de degré 3 qui admet 0 comme racine double, l'autre racine étant donnée par $x_1 = 3t / (1 + t^3)$ . On a donc $C \cap D_{-1} = (0,0)$ et pour tout $t \neq -1$ 

$$
(x _ {1}, x _ {2}) \in C \cap D _ {t} \setminus (0, 0) \quad \Longleftrightarrow \quad \left( \begin{array}{l l l} x _ {1} = \frac {3 t}{1 + t ^ {3}} & \text { et } & x _ {2} = \frac {3 t ^ {2}}{1 + t ^ {3}} \end{array} \right).
$$

Enfin, l'intersection de C avec la droite $D_{\infty}$ d'équation $x_{1}=0$ est réduite à l'origine $(0,0)$ . On en déduit $^{(69)}$ qu'un paramétrage de la courbe C est 

$$
\varphi : t \in \mathbb {R} \setminus \{- 1 \} \longmapsto \left(\frac {3 t}{1 + t ^ {3}}, \frac {3 t ^ {2}}{1 + t ^ {3}}\right) \in \mathbb {R} ^ {2}.
$$

Le bord de la boucle est obtenu pour t compris entre 0 et +∞. On peut alors utiliser le corollaire 13.3 pour calculer l'aire de cette boucle; on a 

$$
\begin{array}{r l} \mathrm{Aire(Boucle)} & = \frac {1}{2} \int_ {C} (x _ {1} \mathrm{d} x _ {2} - x _ {2} \mathrm{d} x _ {1}) = \frac {1}{2} \int_ {0} ^ {+ \infty} (x _ {1} (t) x _ {2} ^ {\prime} (t) - x _ {2} (t) x _ {1} ^ {\prime} (t)) \\ & = \frac {1}{2} \int_ {0} ^ {+ \infty} \frac {9 t ^ {2}}{(1 + t ^ {3}) ^ {2}} \mathrm{d} t = \frac {3}{2} \left[ \frac {- 1}{1 + t ^ {3}} \right] _ {0} ^ {+ \infty} = \frac {3}{2}. \end{array}
$$

L'aire de la boucle du Folium de Descartes vaut donc 3/2. 

Exercice 13.13 Considérons l'ellipse d'équation $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ où $a$ et $b$ sont deux réels strictement positifs. 

1 - Donner un paramétrage de cette ellipse. 

2 - En utilisant le corollaire 13.3, retrouver l'aire du domaine délimité par cette ellipse. 

Un autre corollaire très utile de la formule de Green-Riemann est la formule de la divergence qui s'obtient de la manière suivante. Considérons l'application suivante définie sur un voisinage U d'un sous-ensemble borné D de $R^{2}$ : 

$$
\mathbf {u}: (x _ {1}, x _ {2}) \in U \longmapsto (\alpha_ {2} (x _ {1}, x _ {2}), - \alpha_ {1} (x _ {1}, x _ {2}))
$$

où $\alpha_{1}$ et $\alpha_{2}$ sont deux applications de classe $\mathcal{C}^{1}$ sur $U$ . La divergence de $\mathbf{u}$ est l'application 

$$
\operatorname{div} (\mathbf {u}) = \frac {\partial \alpha_ {2}}{\partial x _ {1}} - \frac {\partial \alpha_ {1}}{\partial x _ {2}}.
$$

Si le bord de l'ensemble $D$ est une courbe régulière $C$ sans point double alors la formule de Green-Riemann s'écrit : 

$$
\int_ {D} \operatorname{div} (\mathbf {u}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {C} \left(\alpha_ {1} \mathrm{d} x _ {1} + \alpha_ {2} \mathrm{d} x _ {2}\right).
$$

Pour une telle courbe $C$ , on sait $^{(70)}$ qu'il existe toujours un paramétrage $\psi : \tau \in [a, b] \mapsto (\psi_1(\tau), \psi_2(\tau)) \in \mathbb{R}^2$ pour lequel le vecteur tangent à la courbe, qui est donné par $(\psi_1'(\tau), \psi_2'(\tau))$ , est de norme 1. On dit que la courbe est paramétrée par l'abscisse curviligne. Par définition de la circulation d'une 1-forme $^{(71)}$ , on a 

$$
\int_ {C} (\alpha_ {1} \mathrm{d} x _ {1} + \alpha_ {2} \mathrm{d} x _ {2}) = \int_ {a} ^ {b} \Bigl (\alpha_ {1} (\psi_ {1} (\tau), \psi_ {2} (\tau)) \psi_ {1} ^ {\prime} (\tau) + \alpha_ {2} (\psi_ {1} (\tau), \psi_ {2} (\tau)) \psi_ {2} ^ {\prime} (\tau) \Bigr) \mathrm{d} \tau .
$$

Au point $(\psi_1(\tau), \psi_2(\tau))$ , un vecteur normal unitaire à $C$ est $\mathbf{n} = (\psi_2'(\tau), -\psi_1'(\tau))$ et la valeur prise par l'application $\mathbf{u}$ est $(\alpha_2(\psi_1(\tau), \psi_2(\tau)), -\alpha_1(\psi_1(\tau), \psi_2(\tau)))$ . La relation précédente se réécrit donc de la manière suivante 

$$
\int_ {C} \left(\alpha_ {1} \mathrm{d} x _ {1} + \alpha_ {2} \mathrm{d} x _ {2}\right) = \int_ {C} \mathbf {u} \cdot \mathbf {n} \mathrm{d} \tau .
$$

Cette formule est connue sous le nom de formule de la divergence. 

COROLLAIRE 13.4 (Formule de la divergence)
Soit D un sous-ensemble borné de $R^{2}$ dont le bord C est une courbe régulière, sans point double et dont la normale unitaire « sortante » est notée n.
Si u est une application de $\overline{D}$ dans $R^{2}$ de classe $C^{1}$ alors 

$$
\int_ {D} \operatorname{div} (\mathbf {u}) \mathrm{d} x _ {1} \mathrm{d} x _ {2} = \int_ {C} \mathbf {u} \cdot \mathbf {n} \mathrm{d} \tau ,
$$

où τ désigne l'abscisse curviligne. 

Exemple L'évolution de la masse d'un fluide contenue dans un domaine V du plan $R^{2}$ exprime le fait que la variation de la masse totale de fluide contenu dans V à l'instant t est égale au flux de masse entrant à travers le bord $\partial V$ de V. En notant $\rho(t, x)$ (respectivement $\mathbf{u}(t, x)$ ) la densité (respectivement la vitesse) du fluide au point x de l'espace (c'est-à-dire $x \in V$ ) et à l'instant $t \in R$ , le principe de conservation de la masse s'écrit : 

$$
\frac {d}{d t} \left(\int_ {\mathcal {V}} \rho (t, \mathbf {x}) \mathrm{d} \mathbf {x}\right) = - \int_ {\partial \mathcal {V}} \rho (t, \mathbf {x}) \mathbf {u} (t, \mathbf {x}) \cdot \mathbf {n} \mathrm{d} \tau .
$$

En utilisant la formule de la divergence, on obtient 

$$
\int_ {\nu} \left(\frac {\partial \rho}{\partial t} + \operatorname{div} (\rho \mathbf {u})\right) \mathrm{d} \mathbf {x} = 0.
$$

Cette relation étant vraie à tout instant t et pour tout voisinage V d'un point x quelconque de l'ouvert sur lequel on étudie le fluide, nous obtenons une expression locale de la conservation de la masse qui est : 

$$
\frac {\partial \rho}{\partial t} + \operatorname{div} (\rho \mathbf {u}) = 0.
$$

Cette dernière équation, qui correspond à la forme « locale » de la conservation de la masse d'un fluide, est très utilisée en mécanique des fluides. 

## Formule de Stokes

Étudions le théorème de Stokes lorsque n = 3 ; les valeurs possibles pour p sont p = 1, p = 2 et p = 3. 

Lorsque $p=1$ , l'ensemble $\Omega$ est une courbe dans l'espace $\mathbb{R}^{3}$ : le bord de $\Omega$ est réduit à deux points $A$ et $B$ (que l'on peut orienter grâce à l'orientation induite par la courbe $C$ , voir p. 994). Le cas est similaire au cas $n=2$ , $p=1$ et la formule de Stokes s'écrit 

$$
\int_ {C} \mathrm{d} f = f (B) - f (A).
$$

On retrouve la proposition 13.8. 

Considérons le cas $p = 2$ ; l'ensemble $\Omega$ est une surface de $\mathbb{R}^3$ , que l'on notera $S$ , dont le bord est une courbe $^{(72)}$ , que l'on notera $C$ , et $\omega$ est une 1-forme de classe $\mathcal{C}^1$ sur $\mathbb{R}^3$ . Cette 1-forme s'écrit $^{(73)}$ $\omega = f_1\mathrm{d}x_1 + f_2\mathrm{d}x_2 + f_3\mathrm{d}x_3$ où pour tout $i \in \{1,2,3\}$ l'application $f_i$ est une application de $\mathbb{R}^3$ dans $\mathbb{R}$ de classe $\mathcal{C}^1$ . La 2-forme $\mathrm{d}\omega$ vaut $^{(74)}$ 

$$
\begin{array}{r l} \mathrm{d} \omega = \left(\frac {\partial f _ {3}}{\partial x _ {2}} - \frac {\partial f _ {2}}{\partial x _ {3}}\right) & \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \left(\frac {\partial f _ {1}}{\partial x _ {3}} - \frac {\partial f _ {3}}{\partial x _ {1}}\right) \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ & + \left(\frac {\partial f _ {2}}{\partial x _ {1}} - \frac {\partial f _ {1}}{\partial x _ {2}}\right) \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}. \end{array}
$$

En utilisant les notations 

$$
\mathrm{d} \mathbf {x} = \left( \begin{array}{c} \mathrm{d} x _ {1} \\ \mathrm{d} x _ {2} \\ \mathrm{d} x _ {3} \end{array} \right) \quad \text {et} \quad \mathrm{d} \mathbf {s} = \left( \begin{array}{c} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \\ \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \end{array} \right),
$$

on peut écrire formellement $\omega = \mathbf{f} \cdot \mathrm{d}\mathbf{x}$ et $\mathrm{d}\omega = \operatorname{rot}(\mathbf{f}) \cdot \mathrm{d}\mathbf{s}$ . Le théorème de Stokes donne alors lieu à la proposition suivante connue sous le nom de formule de Stokes. 

## PROPOSITION 13.14 (Formule de Stokes)

Soit $S$ une surface bornée de $\mathbb{R}^{3}$ dont le bord $C$ est une courbe régulière sans point double. Si $f$ est une application de $\overline{S}$ dans $\mathbb{R}^{3}$ de classe $\mathcal{C}^{1}$ alors 

$$
\int_ {S} \mathrm{rot} (f) \cdot \mathrm{d} \mathbf {s} = \int_ {C} f \cdot \mathrm{d} \mathbf {x}.
$$

Remarque Si S est une surface sans bord (par exemple si S est une sphère) alors la formule de Stokes affirme que le flux d'un rotationnel à travers S est toujours nul. 

## Exemples

1. Calculons, en utilisant la formule de Stokes, l'intégrale 

$$
I = \int_ {C} (x _ {2} + x _ {3}) \mathrm{d} x _ {1} + (x _ {3} + x _ {1}) \mathrm{d} x _ {2} + (x _ {1} + x _ {2}) \mathrm{d} x _ {3},
$$

où le cercle C est le bord de la demi-sphère S d'équation $x_{1}^{2} + x_{2}^{2} + x_{3}^{2} = 1$ limitée par la condition $x_{1} + x_{2} + x_{3} \geqslant 0$ . On a $I = \int_{S} \operatorname{rot}(f) \cdot \operatorname{ds}$ où l'application f est définie par $f : (x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3} \mapsto (x_{2} + x_{3}, x_{3} + x_{1}, x_{1} + x_{2})$ . Un calcul montre que $\operatorname{rot}(f) = \mathbf{0}$ de sorte que I = 0. 

2. Calculons à l'aide de la formule de Stokes la circulation $J$ de l'application $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(2x_{1}+x_{2}x_{3},x_{1}x_{3},x_{1}x_{2})$ le long du cercle de centre $(0,0)$ de rayon 1 inclus dans le plan d'équation $x_{3}=0$ . Par définition de la circulation de $f$ le long de $C$ , on a $J=\int_{C}f\cdot dx$ . En utilisant la formule de Stokes et le fait que $\operatorname{rot}(f)=0$ , on en déduit là aussi que $J=0$ . 

## Formule d'Ostrogradski

Intéressons-nous au théorème de Stokes dans le cas où n = 3 et p = 3. L'ensemble Ω est un sous-ensemble de $R^{3}$ que l'on notera B et le bord de Ω est une surface que l'on notera S. Une 2-forme sur $R^{3}$ est engendrée $^{(75)}$ par la famille $\{dx_{2} \wedge dx_{3}, dx_{3} \wedge dx_{1}, dx_{1} \wedge dx_{2}\}$ et s'écrit 

$$
\omega = f _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + f _ {2} \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} + f _ {3} \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2},
$$

où, pour tout $i \in \{1, 2, 3\}$ , $f_i$ est une application de $\mathbb{R}^3$ dans $\mathbb{R}$ de classe $\mathcal{C}^1$ . La 3-forme d $\omega$ s'écrit 

$$
\mathrm{d} \omega = \mathrm{d} f _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \mathrm{d} f _ {2} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} + \mathrm{d} f _ {3} \wedge \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2},
$$

OSTROGRADSKI, Mikhaïl Vassilievitch (1801, Pachenna - 1861, Poltava). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/f9b81bd01d7f5dd8d4f9c1d8b1909aa9507ac5ffc81c21417823d05dd0eaac56.jpg)


Né en Ukraine, Ostrogradski, après avoir commencé ses études de mathématiques à l'Université de Kharkov, vint les poursuivre à Paris. Entre 1824 et 1832, il présente à l'Académie des Sciences de Paris de nombreux mémoires contenant des découvertes nouvelles dans le domaine de la physique mathématique et du calcul intégral, ainsi qu'un mémoire sur l'hydrodynamique. Scientifique éminent dans le domaine de la mécanique céleste, il s'intéresse également au problème des petites déformations des corps élastiques, aux mouvements des corps dans un milieu visqueux et aux conditions d'équilibre des fluides incompressibles. 

$\mathrm{ou} \, \mathrm{df}_i = \frac{\partial f_i}{\partial x_1} \, \mathrm{dx}_1 + \frac{\partial f_i}{\partial x_2} \, \mathrm{dx}_2 + \frac{\partial f_i}{\partial x_3} \, \mathrm{dx}_3$ pour $i \in \{1, 2, 3\}$ . On a donc 

$$
\mathrm{d} \omega = \left(\frac {\partial f _ {1}}{\partial x _ {1}} + \frac {\partial f _ {2}}{\partial x _ {2}} + \frac {\partial f _ {3}}{\partial x _ {3}}\right) \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}.
$$

Si on utilise les notations 

$$
f = \left( \begin{array}{c} f _ {1} \\ f _ {2} \\ f _ {3} \end{array} \right), \quad \mathrm{d} \mathbf {s} = \left( \begin{array}{c} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \\ \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \end{array} \right) \quad \text { et } \quad \mathrm{d} v = \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}
$$

alors on a $\omega = f \cdot \mathrm{d}\mathbf{s}$ et $\mathrm{d}\omega = \operatorname{div}(f) \, \mathrm{d}v$ . Le théorème de Stokes fournit la formule d'Ostrogradski. 

PROPOSITION 13.15 (Formule d'Ostrogradski)  
Soit $B$ un sous-ensemble borné de $\mathbb{R}^3$ dont le bord $S$ est une surface régulière sans point double. Si $f$ est une application de $\overline{B}$ dans $\mathbb{R}^3$ de classe $\mathcal{C}^1$ alors 

$$
\int_ {B} \operatorname{div} (f) \mathrm{d} v = \int_ {S} f \cdot \mathrm{d} \mathbf {s}.
$$

La formule d'Ostrogradski permet entre autres d'exprimer le volume d'un sous-ensemble B borné de $R^{3}$ à l'aide de l'intégrale de surface d'une 2-forme sur le bord de B. Considérons l'application $f: (x_{1}, x_{2}, x_{3}) \in \mathbb{R}^{3} \mapsto (x_{1}, 0, 0) \in \mathbb{R}^{3}$ . Puisque $\text{div}(f) = 1$ , on a $\int_{B} \text{div}(f) \, \mathrm{d}v = \text{Vol}(B)$ . Supposons que le bord S de l'ensemble B soit une surface régulière sans point double. On a vu à la p. 993 que $\int_{S} f \cdot ds = \int_{S} x_{1} dx_{2} \wedge dx_{3}$ . La formule d'Ostrogradski s'écrit 

$$
\operatorname{Vol} (B) = \int_ {S} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}.\tag{23}
$$

De même, en considérant l'application $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(0,x_{2},0)\in\mathbb{R}^{3}$ puis l'application $f:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(0,0,x_{3})\in\mathbb{R}^{3}$ , on montré que l'on a aussi 

$$
\operatorname{Vol} (B) = \int_ {S} x _ {2} \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} = \int_ {S} x _ {3} \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}.
$$

Exemple Calculons le volume de l'ensemble 

$$
B = \{(x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {3}; x _ {1} ^ {2} + x _ {2} ^ {2} \leqslant x _ {3} \leqslant 1 \}
$$

représenté sur la figure ci-dessous. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/df548cf25832d465219c1f11776dbfc34e9953f22a43b6c4957916fa9db48700.jpg)


Le bord de $B$ est composé d'un « morceau » $S_{1}$ du paraboloïde d'équation $x_{3} = x_{1}^{2} + x_{2}^{2}$ et du disque $S_{2}$ de centre $(0,0,1)$ et de rayon 1 dans le plan d'équation $x_{3} = 1$ . 

La relation (23) permet d'exprimer le volume de $B$ de la manière suivante 

$$
\operatorname{Vol} (B) = \int_ {S _ {1}} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \int_ {S _ {2}} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3}.
$$

On a établi à la p. 993 que $\int_{S_1} x_1 \mathrm{d}x_2 \wedge \mathrm{d}x_3 = \pi/2$ et dans l'exercice 13.11 que $\int_{S_2} x_1 \mathrm{d}x_2 \wedge \mathrm{d}x_3 = 0$ . On en conclut que $\operatorname{Vol}(B) = \pi/2$ . 

Remarque La formule d'Ostrogradski peut être considérée comme la généralisation à $\mathbb{R}^3$ de la formule de la divergence dans $\mathbb{R}^2$ (voir le corollaire 13.4). En effet, on peut écrire la formule d'Ostrogradski sous la forme 

$$
\int_ {B} \mathrm{div} (f) \mathrm{d} v = \int_ {S} f \cdot {\bf n} \mathrm{d} \sigma ,
$$

le vecteur n étant le vecteur normal unitaire sortant à la surface S et dσ une mesure « adaptée » $^{(76)}$ sur cette surface. 

La formule d'Ostrogradski est très utilisée en analyse numérique pour écrire des équations aux dérivées partielles sous des formes dites « faibles ». Ces formulations sont basées sur les relations suivantes. 

COROLLAIRE 13.5 Soit B un sous-ensemble borné de $R^{3}$ dont le bord S est une surface régulière sans point double. Si f est une application de $\overline{B}$ dans $R^{3}$ de classe $C^{2}$ et g une application de $\overline{B}$ dans $R^{3}$ de classe $C^{1}$ alors 

$$
\int_ {B} \Delta (f) g \mathrm{d} v = - \int_ {B} \nabla f \cdot \nabla g \mathrm{d} v + \int_ {S} g \frac {\partial f}{\partial \mathbf {n}} \mathrm{d} \sigma ,
$$

où $\frac{\partial f}{\partial \mathbf{n}}$ correspond à la dérivée de l'application $f$ dans la direction $^{(77)}$ du vecteur normal $\mathbf{n}$ . 

Démonstration D'après les propriétés $^{(78)}$ des opérateurs différentiels div, $\nabla$ et $\Delta$ on a 

$$
\operatorname{div} (g \nabla f) = g \operatorname{div} (\nabla f) + \nabla g \cdot \nabla f = \Delta (f) g + \nabla f \cdot \nabla g.
$$

Étant donné que d'après les hypothèses du corollaire 13.5, tous les termes apparaissant dans la relation ci-dessus sont continus sur $\overline{B}$ , on obtient en intégrant sur $B$ 

$$
\int_ {B} \operatorname{div} (g \nabla f) \mathrm{d} v = \int_ {B} \Delta (f) g \mathrm{d} v + \int_ {B} \nabla f \cdot \nabla g \mathrm{d} v.
$$

D'après la formule d'Ostrogradski, on a 

$$
\int_ {S} g \nabla f \cdot \mathbf {n} \mathrm{d} \sigma = \int_ {B} \Delta (f) g \mathrm{d} v + \int_ {B} \nabla f \cdot \nabla g \mathrm{d} v.
$$

Par définition de la dérivée directionnelle d'une application, voir la définition 10.5 p. 627, le produit scalaire $\nabla f \cdot \mathbf{n}$ correspond à la dérivée de l'application $f$ dans la direction du vecteur normal $\mathbf{n}$ . Autrement dit, on a l'égalité $\nabla f \cdot \mathbf{n} = \frac{\partial f}{\partial \mathbf{n}}$ ce qui achève la preuve. 

Exemple Le corollaire 13.5 permet d'obtenir de nombreux résultats en analyse. Par exemple, il permet d'établir que la seule application $f \in \mathcal{C}^2(\overline{B}, \mathbb{R})$ , où $B$ est un ouvert de $\mathbb{R}^3$ dont le bord $S$ est supposé être une surface régulière sans point double, qui soit la solution du système suivant 

$$
\Delta f = 0 \quad \text { sur } B \quad \text { et } \quad f = 0 \quad \text { sur } S\tag{24}
$$

est l'application nulle f = 0. 

D'une part il est immédiat que l'application nulle est une solution du système (24). D'autre part, si $f \in \mathcal{C}^2(\overline{B}, \mathbb{R})$ est une solution du système (24) alors, en utilisant le corollaire 13.5 avec $g = f$ on en déduit que 

$$
0 = \int_ {B} \Delta (f) f \mathrm{d} v = - \int_ {B} | \nabla f | ^ {2} \mathrm{d} v + \int_ {S} f \frac {\partial f}{\partial \mathbf {n}} \mathrm{d} \sigma = - \int_ {B} | \nabla f | ^ {2} \mathrm{d} v.
$$

Par conséquent $^{(79)}$ , $\nabla f = 0$ sur B ce qui implique $^{(80)}$ que l'application f est constante sur chaque composante connexe de B. Étant nulle sur la frontière S et continue sur $\overline{B}$ on en conclut qu'elle est nulle sur B. 

## 13.5 Exercices de synthèse

## Exercice 13.14 Navigation sur la terre

Dans tout cet exercice, la terre est notée S et est assimilée à une sphère de $R^{3}$ de centre 0 et de rayon R. Les points de la terre peuvent être représentés par leurs coordonnées sphériques $\theta$ et $\varphi$ , $\theta$ représentant la longitude et $\varphi$ la latitude (en radians) ou par leurs coordonnées cartésiennes x, y et z, la correspondance se faisant par 

$$
x = R \cos (\theta) \cos (\varphi), \quad y = R \sin (\theta) \cos (\varphi), \quad z = R \sin (\varphi).
$$

La norme $\|\cdot\|$ désigne la norme euclidienne de $R^{3}$ . 

Pour se déplacer sur la surface de la terre, un des moyens les plus anciens consiste à utiliser une boussole et à garder un cap constant (c'est-à-dire un angle constant avec les parallèles). Autrement dit, à l'aide d'une boussole il est facile pour un avion ou un bateau de suivre des courbes tracées sur la terre appelées des loxodromies. Une loxodromie d'angle $\alpha$ et passant par le point de la terre de coordonnées $(\theta_{1},\varphi_{1})$ est donnée $^{(81)}$ par la relation suivante entre la latitude et la longitude : 

$$
\ln \left(\tan \left(\frac {\varphi}{2} + \frac {\pi}{4}\right)\right) - \ln \left(\tan \left(\frac {\varphi_ {1}}{2} + \frac {\pi}{4}\right)\right) = (\theta - \theta_ {1}) \tan (\alpha).\tag{25}
$$

On suppose qu'un avion part du point de la terre de coordonnées $(\theta_{1},\varphi_{1})$ et qu'il suit suit une loxodromie d'angle $\alpha\in]-\pi/2,\pi/2[$ avec $\alpha\neq0$ . 

1 - Donner un arc paramétré F représentant la trajectoire de l'avion à l'aide de l'angle $\varphi$ . On pourra, pour simplifier, noter $\theta(\varphi)$ la valeur de $\theta$ obtenue en fonction de $\varphi$ à partir de la relation (25). 

2 - Montrer que la longueur de la trajectoire que parcourt l'avion entre son point de départ $(\theta_1, \varphi_1)$ et le point d'arrivée $(\theta_2, \varphi_2)$ s'écrit 

$$
L = C \left| \frac {\varphi_ {2} - \varphi_ {1}}{\sin (\alpha)} \right|
$$

où l'on déterminera la constante C (qui ne dépend que de R). 

Le rayon de la terre est approximativement R = 6370 km. Le point P représente la ville de Lyon et le point Q représente la ville de Wuhan en Chine. Les coordonnées de ces deux villes sont données (en degrés) par 

$$
\theta_ {1} = 4, \quad \varphi_ {1} = 4 6, \quad \theta_ {2} = 1 1 0 \quad \mathrm{et} \quad \varphi_ {2} = 3 0.
$$

3 - Si un avion décide d'aller de Lyon à Wuhan en suivant une loxodromie, quel angle (constant) serait-il le plus judicieux de suivre sur sa boussole $^{(82)}$ ? 

4 - Quelle distance parcourra cet avion entre Lyon et Wuhan? 

## Exercice 13.15 Flot conservant le volume

Soit $f$ une application de $\mathbb{R}^{n}$ dans $\mathbb{R}^{n}$ de classe $\mathcal{C}^{1}$ . Résoudre l'équation différentielle 

$$
\mathbf {x} ^ {\prime} (t) = f (\mathbf {x} (t)) \quad \forall t \in \mathbb {R}\tag{26}
$$

consiste à déterminer $n$ applications $x_{1},\ldots,x_{n}$ de $\mathbb{R}$ dans $\mathbb{R}$ satisfaisant pour tout $i\in\{1,\ldots,n\}$ et pour tout $t\in\mathbb{R}$ la relation $x_{i}^{\prime}(t)=f_{i}(x_{1}(t),\ldots,x_{n}(t))$ . On suppose que 

$$
\forall \mathbf {x} _ {0} \in \mathbb {R} ^ {n} \quad \exists ! \mathbf {x} \in \left(\mathcal {C} ^ {2} (\mathbb {R}, \mathbb {R})\right) ^ {n} \quad \left(\forall t \in \mathbb {R} \quad \mathbf {x} ^ {\prime} (t) = f (\mathbf {x} (t))\right) \quad \text { et } \quad \mathbf {x} (0) = \mathbf {x} _ {0},
$$

autrement dit, on suppose que pour tout $\mathbf{x}_0$ de $\mathbb{R}^n$ , il existe une unique solution du système (26) vérifiant la condition initiale $\mathbf{x}(0) = \mathbf{x}_0$ . Pour tout $t \in \mathbb{R}$ , on note $g_t$ l'application de $\mathbb{R}^n$ dans $\mathbb{R}^n$ définie par 

$g_{t}:\mathbf{x}_{0}\in\mathbb{R}^{n}\longmapsto\mathbf{x}(t)\in\mathbb{R}^{n}\quad\text{où x est la solution de (26) vérifiant } \mathbf{x}(0)=\mathbf{x}_{0}.$ 

On admettra que pour tout $t \in \mathbb{R}$ l'application $g_t$ est de classe $\mathcal{C}^1$ sur $\mathbb{R}^n$ . L'ensemble des applications $g_t$ où $t \in \mathbb{R}$ s'appelle le flot associé à l'application $f$ . 

$$
\text { PARTIE   1 - ÉTUDE   D'UN   EXAMPLE }
$$

1 - Déterminer la solution de l'équation différentielle 

$$
y ^ {\prime \prime} (t) + y (t) = 0 \quad \forall t \in \mathbb {R}\tag{27}
$$

telle que $y(0) = x_{01}$ et $y'(0) = x_{02}$ où $x_{01}$ et $x_{02}$ sont deux réels donnés. 

2 - Écrire l'équation (27) sous la forme du système différentiel (26). 

3 - En déduire le flot associé à l'équation (27). 

4 - Montrer que le flot associé à l'équation (27), muni de la loi de composition des applications, correspond au groupe des rotations $^{(83)}$ du plan $R^{2}$ . 

## PARTIE 2 - ÉTUDE DU FLOT

Revenons au cas général et considérons le système différentiel (26). On admet que le flot $\{g_{t} ; t \in R\}$ est un groupe pour la loi de composition des applications. 

5 - Montrer que pour tout $\mathbf{x}_0 \in \mathbb{R}^n$ on a 

$$
g _ {t} (\mathbf {x} _ {0}) = \mathbf {x} _ {0} + t f (\mathbf {x} _ {0}) + \mathcal {O} _ {0} (t ^ {2}).
$$

Soit $D$ un sous-ensemble borné de $\mathbb{R}^{n}$ . Pour tout $t\in\mathbb{R}$ , on note $D(t)$ l'image de $D$ par l'application $g_{t}$ et $v(t)$ le volume de l'ensemble $D(t)$ . 

6 - Montrer que $v(t) = \int_{D(0)} |\mathcal{J}_{g_t}(\mathbf{x})| \, \mathrm{d}\mathbf{x}$ où $\mathcal{J}_{g_t}$ désigne le jacobien de l'application $g_t$ . 

7 - Montrer que pour toute matrice $\mathbf{A} \in \mathcal{M}_n(\mathbb{R})$ on a 

$$
\det (\mathrm{Id} + t \mathrm{A}) = 1 + t \operatorname{Tr} (\mathrm{A}) + \mathcal {O} _ {0} (t ^ {2}).
$$

8 - En déduire que pour tout $\mathbf{x}_0 \in \mathbb{R}^n$ on a 

$$
\mathcal {J} _ {g _ {t}} (\mathbf {x} _ {0}) = 1 + t \operatorname{div} f (\mathbf {x} _ {0}) + \mathcal {O} _ {0} (t ^ {2}).
$$

9 - Montrer que si l'application $f$ est à divergence nulle alors le flot conserve les volumes, c'est-à-dire que $v(t) = v(0)$ pour tout $t \in \mathbb{R}$ . 

## PARTIE 3 - THÉORÈME DU RETOUR DE POINCARÉ

Soient U un sous-ensemble de $R^{n}$ et g une application de U à valeurs dans U. On suppose que g est bijective, continue et qu'elle conserve les volumes. 

Pour tout ouvert $V$ non vide inclus dans $U$ , on note $g(V)$ l'image de $V$ par l'application $g$ et on définit par récurrence $g^n(V)$ pour $n \in \mathbb{N} \setminus \{0,1\}$ , comme étant l'image de $g^{n-1}(V)$ par l'application $g$ . 

10 - Montrer qu'il existe $(p,q)\in\mathbb{N}^{2}$ tel que $p\neq q$ et $g^{p}(V)\cap g^{q}(V)\neq\varnothing$ . 

11 - En déduire qu'il existe un élément $\mathbf{x} \in V$ qui « retourne » dans l'ouvert $V$ , c'est-à-dire un élément $\mathbf{x} \in V$ pour lequel il existe $n \in \mathbb{N}^*$ avec $g^n(\mathbf{x}) \in V$ . Ce résultat est connu sous le nom de théorème de retour de Poincaré. 

12 - Notons C le cercle du plan de centre $(0,0)$ et de rayon 1 et g une rotation d'angle $\alpha \in R$ . Montrer qu'à partir de tout point $x \in C$ , en appliquant un nombre fini de fois la rotation g, on peut se rapprocher autant que l'on souhaite du point initial x. 

13 - Selon le principe de moindre action de Hamilton $^{(84)}$ , le mouvement d'une particule située au temps $t \in R$ à la position $p(t) \in \mathbb{R}^{3}$ et animée d'une vitesse $q(t) \in \mathbb{R}^{3}$ est régi par les équations suivantes $^{(85)}$ , appelées équations de Hamilton : 

$$
p ^ {\prime} (t) = - \nabla_ {q} H (p (t), q (t)) \quad \mathrm{et} \quad q ^ {\prime} (t) = \nabla_ {p} H (p (t), q (t)),
$$

où H est une application $^{(86)}$ de $R^{6}$ dans R de classe $C^{2}$ . Montrer le résultat suivant : si l'on ouvre la cloison séparant une chambre remplie de gaz (composé d'un nombre fini de particules) et une chambre sous vide (voir la figure 11) alors au bout d'un moment toutes les molécules de gaz repasseront en même temps dans la première chambre. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/d105da8b-ab34-490d-b38b-72fe7e5b2b20/b577d9195ad01e06d9ac6806e6e716f81ca07200fb6edc97dff485c01bf1fac2.jpg)



Fig. 11 Position des particules à l'instant initial. Il existe un temps (sans doute très grand) pour lequel toutes les particules retournerons dans la chambre de gauche.


## 13.6 Solutions des exercices

## SOLUTION DE L'EXERCICE 13.1

1 - On paramètre le carré CASI en utilisant un arc continu et de classe $C^{1}$ par morceaux : 

$$
\varphi : t \in [ 0, 4 ] \quad \longmapsto \quad \left\{ \begin{array}{l l} (1 - 2 t, 1) \quad \text { si } t \in [ 0, 1 ], & (\text { segment } [ C A ]) \\ (- 1, 3 - 2 t) \quad \text { si } t \in [ 1, 2 ], & (\text { segment } [ A S ]) \\ (- 5 + 2 t, - 1) \quad \text { si } t \in [ 2, 3 ], & (\text { segment } [ S I ]) \\ (1, - 7 + 2 t) \quad \text { si } t \in [ 3, 4 ]. & (\text { segment } [ I C ]) \end{array} \right.
$$

En utilisant la relation de Chasles, on en déduit que l'intégrale curviligne de $f$ le long du carré CASI est la somme des quatre intégrales curvilignes de $f$ le long des quatre côtés du carré. Le long du côté $[CA]$ , on a $\varphi(t) = (1 - 2t, 1)$ donc $\varphi'(t) = (-2, 0)$ et $f(\varphi(t)) = (2 - 2t, 1 - 2t)$ de sorte que l'intégrale curviligne de $f$ le long du segment $[CA]$ vaut 

$$
\int_ {[ C A ]} f \cdot \mathrm{d} x = \int_ {0} ^ {1} f (\varphi (t)) \cdot \varphi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {1} 4 t - 4 \mathrm{d} t = - 2.
$$

En effectuant un calcul similaire sur chacun des quatre côtés du carré, on obtient 

$$
\int_ {C A S I} f \cdot \mathrm{d} x = \underbrace {\int_ {[ C A ]} f \cdot \mathrm{d} x} _ {= - 2} + \underbrace {\int_ {[ A S ]} f \cdot \mathrm{d} x} _ {= 0} + \underbrace {\int_ {[ S I ]} f \cdot \mathrm{d} x} _ {= - 2} + \underbrace {\int_ {[ I C ]} f \cdot \mathrm{d} x} _ {= 0} = - 4
$$

2 - Un. paramétrage du cercle $\Gamma$ de centre 0 et de rayon $R \in \mathbb{R}_{+}^{*}$ est $\varphi : t \in [0,2\pi] \mapsto (R\cos(t), R\sin(t))$ . On vérifie que ce paramétrage respecte l'orientation indiquée. Le vecteur tangent à $\Gamma$ en $\varphi(t)$ est donné par $\varphi'(t) = (-R\sin(t), R\cos(t))$ . On en déduit que l'intégrale curviligne de $f$ le long du cercle $\Gamma$ vaut : 

$$
\int_ {\Gamma} f \cdot \mathrm{d} \mathbf {x} = \int_ {0} ^ {2 \pi} R \big (\sin^ {2} (t) + \cos^ {2} (t) \big) \mathrm{d} t = 2 \pi R.
$$

## SOLUTION DE L'EXERCICE 13.2

Un paramétrage de la parabole est $\varphi : t \in [0, a] \mapsto (t, t^2/2)$ . Pour $t \in [0, a]$ on a $\|\varphi'(t)\| = \sqrt{1 + t^2}$ et la longueur de la parabole est 

$$
\operatorname{Long} (a) = \int_ {0} ^ {a} \sqrt {1 + t ^ {2}} \mathrm{d} t.
$$

Pour obtenir la valeur de cette intégrale, on peut effectuer le changement de variable $t = \operatorname{sh}(u)$ . On a 

$$
\begin{array}{r l} & {\int_ {0} ^ {a} \sqrt {1 + t ^ {2}} \mathrm{d} t = \int_ {\mathrm{sh(0)}} ^ {\mathrm{sh(argsh(a))}} \sqrt {1 + t ^ {2}} \mathrm{d} t = \int_ {0} ^ {\mathrm{argsh(a)}} \sqrt {1 + \mathrm{sh(u)} ^ {2}} \mathrm{ch(u)} \mathrm{d} u} \\ & {\qquad = \int_ {0} ^ {\mathrm{argsh(a)}} \mathrm{ch(u)} ^ {2} \mathrm{d} u.} \end{array}
$$

On « linéarise » $\operatorname{ch}(u)^2$ en écrivant que $\operatorname{ch}(u)^2 = \frac{1}{2} (\operatorname{ch}(2u) + 1)$ et on obtient 

$$
\begin{array}{l} \int_ {0} ^ {a} \sqrt {1 + t ^ {2}} \mathrm{d} t = \frac {1}{2} \int_ {0} ^ {\operatorname{argsh} (a)} \operatorname{ch} (2 u) \mathrm{d} u + \frac {1}{2} \operatorname{argsh} (a) \\ \qquad = \frac {1}{4} \left[ \operatorname{sh} (2 u) \right] _ {0} ^ {\operatorname{argsh} (a)} + \frac {1}{2} \operatorname{argsh} (a) = \frac {1}{4} \operatorname{sh} (2 \operatorname{argsh} (a)) + \frac {1}{2} \operatorname{argsh} (a). \end{array}
$$

Comme pour tout $u \in \mathbb{R}$ on a $\operatorname{sh}(2u) = 2\operatorname{sh}(u)\operatorname{ch}(u) = 2\operatorname{sh}(u)\sqrt{1 + \operatorname{sh}(u)^2}$ , on en déduit que 

$$
\operatorname{Long} (a) = \frac {1}{2} \left(a \sqrt {1 + a ^ {2}} + \operatorname{argsh} (a)\right).
$$

Une autre manière de procéder pour calculer $\int_{0}^{a}\sqrt{1+t^{2}}\,dt$ consiste à intégrer par parties. 

## SOLUTION DE L'EXERCICE 13.3

Un paramétrage du fil dans le plan est $\varphi : t \in [0, L] \mapsto (t, 0) \in \mathbb{R}^2$ . Introduisons les notations $\rho : (x, y) \in \mathbb{R}^2 \mapsto 1 + x^2$ et $f_x : (x, y) \in \mathbb{R}^2 \mapsto x\rho(x, y)$ , $f_y : (x, y) \in \mathbb{R}^2 \mapsto y\rho(x, y)$ . Par définition, la masse du fil vaut 

$$
\mathrm{M} = \int_ {C} \rho \mathrm{d} \tau = \int_ {0} ^ {L} (1 + t ^ {2}) \mathrm{d} t = L + \frac {L ^ {3}}{3},
$$

et les coordonnées de son centre de gravité sont données par 

$$
x _ {G} = \frac {1}{M} \int_ {C} f _ {x} \mathrm{d} \tau = \frac {1}{M} \int_ {0} ^ {L} t (1 + t ^ {2}) \mathrm{d} t = \frac {6 L + 3 L ^ {3}}{1 2 + 4 L ^ {2}},
$$

$$
y _ {G} = \frac {1}{M} \int_ {C} f _ {y} \mathrm{d} \tau = \frac {1}{M} \int_ {0} ^ {L} 0 \times (1 + t ^ {2}) \mathrm{d} t = 0.
$$

## SOLUTION DE L'EXERCICE 13.4

Ainsi, pour $\mathbf{x} = (x_{1}, x_{2}, x_{3}) \in U$ on a 

$$
\mathrm{d} h _ {\mathbf {x}} = \left(\frac {1}{x _ {1}} - \frac {2}{4 x _ {1} - x _ {2} x _ {3} ^ {2}}\right) \mathrm{d} x _ {1} + \left(\frac {1}{2 x _ {2}} + \frac {x _ {3} ^ {2}}{2 (4 x _ {1} - x _ {2} x _ {3} ^ {2})}\right) \mathrm{d} x _ {2} + \frac {x _ {2} x _ {3}}{4 x _ {1} - x _ {2} x _ {3} ^ {2}} \mathrm{d} x _ {3}.
$$

3 - D'après les règles de dérivations des fonctions composées, pour $i \in \{1, 2, 3\}$ 

on a $\frac{\partial h}{\partial x_i} = \frac{\partial (\ln(f))}{\partial x_i} = \frac{1}{f}\frac{\partial f}{\partial x_i}$ . Par conséquent pour tout $\mathbf{x} \in U$ on a 

$$
\begin{array}{r l} \frac {\mathrm{d} f}{f} (\mathbf {x}) & = \frac {1}{f (\mathbf {x})} \mathrm{d} f (\mathbf {x}) = \frac {1}{f (\mathbf {x})} \left(\frac {\partial f}{\partial x _ {1}} (\mathbf {x}) \mathrm{d} x _ {1} + \frac {\partial f}{\partial x _ {2}} (\mathbf {x}) \mathrm{d} x _ {2} + \frac {\partial f}{\partial x _ {3}} (\mathbf {x}) \mathrm{d} x _ {3}\right) \\ & = \frac {\partial h}{\partial x _ {1}} (\mathbf {x}) \mathrm{d} x _ {1} + \frac {\partial h}{\partial x _ {2}} (\mathbf {x}) \mathrm{d} x _ {2} + \frac {\partial h}{\partial x _ {3}} (\mathbf {x}) \mathrm{d} x _ {3} = \mathrm{d} h (\mathbf {x}). \end{array}
$$

Cela implique que $\frac{\mathrm{d}f}{f} = \mathrm{d}h$ . 

## SOLUTION DE L'EXERCICE 13.5

Soit $y$ une solution de l'équation différentielle $3x^{2}y + (x^{3} - \sin(y))y' = 0$ . Introduisons la 1-forme de $\mathbb{R}^2$ , $\omega(x, y) = 3x^{2}y\mathrm{d}x + (x^{3} - \sin(y))\mathrm{d}y$ . Cette 1-forme est fermée et $\mathbb{R}^2$ est un ouvert étoilé. Par conséquent la 1-forme $\omega$ est exacte : il existe une application $f \in \mathcal{C}^1(\mathbb{R}^2, \mathbb{R})$ telle que $\omega = \mathrm{d}f$ . Pour tout $(x, y) \in \mathbb{R}^2$ on a 

$$
\left\{ \begin{array}{l l} \frac {\partial f}{\partial x} (x, y) = 3 x ^ {2} y, \\ \frac {\partial f}{\partial y} (x, y) = x ^ {3} - \sin (y). \end{array} \right.
$$

Pour que $f$ vérifie la première de ces deux relations, il faut et il suffit qu'il existe une application $g \in \mathcal{C}^1(\mathbb{R}, \mathbb{R})$ telle que pour tout $(x, y) \in \mathbb{R}^2$ on ait $f(x, y) = x^3y + g(y)$ . En reportant cette relation dans la seconde équation du système, on en déduit que pour tout $y \in \mathbb{R}$ on a $g'(y) = -\sin(y)$ , c'est-à-dire $g(y) = \cos(y) + k$ où $k$ est une constante réelle. Les applications $f$ telles que $\mathrm{d}f = \omega$ sont donc les applications $f: (x, y) \in \mathbb{R}^2 \mapsto x^3y + \cos(y) + k$ où $k$ est une constante réelle. Finalement, si $y$ est une solution de l'équation différentielle $3x^2y + (x^3 - \sin(y))y' = 0$ alors on a $\mathrm{d}f = 0$ , c'est-à-dire $f$ est constante et donc pour tout $x \in \mathbb{R}$ 

$$
x ^ {3} y (x) + \cos (y (x)) = C \quad \text {   où   } C \text {   est   une   constante   réelle.   }
$$

On en déduit que pour tout $x \in \mathbb{R}$ on a $C - 1 \leqslant x^3 y(x) \leqslant C + 1$ , autrement dit pour tout $x \in \mathbb{R}_+^*$ on a 

$$
\frac {C - 1}{x ^ {3}} \leqslant y (x) \leqslant \frac {C + 1}{x ^ {3}}.
$$

D'après le théorème d'encadrement, on en déduit que $\lim_{x\to +\infty}y(x) = 0$ . De même, pour tout $x\in \mathbb{R}_{-}^{*}$ on a 

$$
\frac {C + 1}{x ^ {3}} \leqslant y (x) \leqslant \frac {C - 1}{x ^ {3}},
$$

et par conséquent $\lim_{x\to -\infty}y(x) = 0$ 

SOLUTION DE L'EXERCICE 13.6 

Pour $(t,\lambda)\in [0,h]\times [0,1]$ , on a 

$$
\mathbf {N} (t, \lambda) = (\sin (t), - \cos (t), \lambda).
$$

La norme de ce vecteur vaut $\sqrt{1 + \lambda^2}$ ; elle n'est jamais nulle et par conséquent le vecteur $\mathbf{N}(t, \lambda)$ n'est pas $\mathrm{nul}^{(87)}$ . 

Notons I l'intégrale de N/||N|| à travers la surface S. On a 

$$
\begin{array}{l} I = \int_ {[ 0, h ] \times [ 0, 1 ]} \frac {\mathbf {N} (t , \lambda)}{\| \mathbf {N} (t , \lambda) \|} \cdot \mathbf {N} (t, \lambda) \mathrm{d} t \mathrm{d} \lambda = \int_ {[ 0, h ] \times [ 0, 1 ]} \| \mathbf {N} (t, \lambda) \| \mathrm{d} t \mathrm{d} \lambda \\ = \int_ {0} ^ {1} \int_ {0} ^ {h} \sqrt {1 + \lambda^ {2}} \mathrm{d} t \mathrm{d} \lambda = h \int_ {0} ^ {1} \sqrt {1 + \lambda^ {2}} \mathrm{d} \lambda . \end{array}
$$

L'intégrale $\int_0^1\sqrt{1 + \lambda^2}\mathrm{d}\lambda$ vaut (88) $\frac{1}{2}\left(\sqrt{2} +\arg \mathrm{sh}(1)\right)\approx 1,148$ de sorte que 

$$
I = \frac {h}{2} \left(\sqrt {2} + \operatorname{argsh} (1)\right) \approx 1, 1 4 8 h.
$$

## SOLUTION DE L'EXERCICE 13.7

Le cône considéré est la surface de révolution engendrée par la rotation autour de l'axe $(O; \mathbf{e}_{3})$ du segment [OA] où A est le point de $R^{3}$ de coordonnées $(h \tan(\alpha), 0, h)$ . Le segment [OA] est paramétré par 

$$
f: r \in [ 0, h \tan (\alpha) ] \longmapsto \left(r, 0, \frac {1}{\tan (\alpha)} r\right).
$$

On en déduit qu'un paramétrage du cône est 

$$
\varphi : (r, \theta) \in [ 0, h \tan (\alpha) ] \times [ 0, 2 \pi ] \mapsto (r \cos (\theta), r \sin (\theta), f (r)).
$$

Ainsi, une normale au cône est donnée au point $\varphi(r,\theta)$ par 

$$
\begin{array}{r l} \mathbf {N} (r, \theta) & = \frac {\partial \varphi}{\partial r} (r, \theta) \wedge \frac {\partial \varphi}{\partial \theta} (r, \theta) \\ & = (\cos (\theta), \sin (\theta), f ^ {\prime} (r)) \wedge (- r \sin (\theta), r \cos (\theta), 0) \\ & = (- f ^ {\prime} (r) r \cos (\theta), - f ^ {\prime} (r) r \sin (\theta), r) \end{array}
$$

et sa norme vaut $\|N(r,\theta)\| = r\sqrt{1 + (f'(r))^2} = r\sqrt{1 + \tan^{-2}(\alpha)} = \frac{r}{\sin(\alpha)}$ .
On en déduit que 

$$
\begin{array}{l} \mathcal {A} (\alpha , h) = \int_ {[ 0, h \tan (\alpha) ] \times [ 0, 2 \pi ]} \| \mathbf {N} (r, \theta) \| \mathrm{d} r \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \int_ {0} ^ {h \tan (\alpha)} \frac {r}{\sin (\alpha)} \mathrm{d} r \mathrm{d} \theta \\ = \frac {1}{\sin (\alpha)} \left(\int_ {0} ^ {h \tan (\alpha)} r \mathrm{d} r\right) \left(\int_ {0} ^ {2 \pi} \mathrm{d} \theta\right) = \frac {\pi h ^ {2} \sin (\alpha)}{\cos^ {2} (\alpha)}. \end{array}
$$

## SOLUTION DE L'EXERCICE 13.8

1 - On vérifie facilement que pour tout $(\mathbf{u},\mathbf{v})\in (\mathbb{R}^3)^2$ on a $f(\mathbf{u},\mathbf{v}) = -f(\mathbf{v},\mathbf{u})$ . Cela signifie que si l'application $f$ est bilinéaire, elle est alternée. De plus, cette observation permet, pour montrer que $f$ est bilinéaire, de se contenter de montrer qu'elle est linéaire par rapport à sa première variable. Pour tout $(\mathbf{u},\mathbf{v},\mathbf{w})\in (\mathbb{R}^3)$ et pour tout $(\lambda ,\mu)\in \mathbb{R}^2$ , on a 

$$
\begin{array}{l} f (\lambda \mathbf {u} + \mu \mathbf {w}, \mathbf {v}) = \left( \begin{array}{c} (\lambda u _ {2} + \mu w _ {2}) v _ {3} - (\lambda u _ {3} + \mu w _ {3}) v _ {2} \\ (\lambda u _ {3} + \mu w _ {3}) v _ {1} - (\lambda u _ {1} + \mu w _ {1}) v _ {3} \\ (\lambda u _ {1} + \mu w _ {1}) v _ {2} - (\lambda u _ {2} + \mu w _ {2}) v _ {1} \end{array} \right) \\ = \lambda \left( \begin{array}{c} u _ {2} v _ {3} - u _ {3} v _ {2} \\ u _ {3} v _ {1} - u _ {1} v _ {3} \\ u _ {1} v _ {2} - u _ {2} v _ {1} \end{array} \right) + \mu \left( \begin{array}{c} w _ {2} v _ {3} - w _ {3} v _ {2} \\ w _ {3} v _ {1} - w _ {1} v _ {3} \\ w _ {1} v _ {2} - w _ {2} v _ {1} \end{array} \right) = \lambda f (\mathbf {u}, \mathbf {v}) + \mu f (\mathbf {w}, \mathbf {v}). \end{array}
$$

L'application f étant linéaire par rapport à sa première variable, on en déduit des remarques préliminaires que f est une application bilinéaire alternée. 

2 - Comme $f$ est une application bilinéaire alternée, pour tous $\mathbf{u},\mathbf{v},\mathbf{w}\in\mathbb{R}^{3}$ , on a 

$$
\begin{array}{c} f (\mathbf {u}, \mathbf {v}) = - f (\mathbf {v}, \mathbf {u}) \\ f (\mathbf {u}, \mathbf {u}) = 0 \\ f (\mathbf {u} + \mathbf {v}, \mathbf {w}) = f (\mathbf {u}, \mathbf {w}) + f (\mathbf {v}, \mathbf {w}) \\ f (\mathbf {w}, \mathbf {u} + \mathbf {v}) = f (\mathbf {w}, \mathbf {u}) + f (\mathbf {w}, \mathbf {v}). \end{array}
$$

Les propriétés a), b), c) et d) sont l'écriture à l'aide du symbole ∧ de ces 4 propriétés. 

## SOLUTION DE L'EXERCICE 13.9

1 - Le produit scalaire $(\mathbf{u},\mathbf{v})\in (\mathbb{R}^3)^2\mapsto \mathbf{u}\cdot \mathbf{v}\in \mathbb{R}$ est une application bilinéaire, voir la définition 8.15 p. 479. Le produit vectoriel est lui aussi une application bilinéaire, voir l'exercice 13.8. On en déduit que pour tout $(\mathbf{u},\mathbf{v},\mathbf{w},\mathbf{z})\in (\mathbb{R}^3)^4$ et pour tout $\lambda \in \mathbb{R}$ on a 

$$
\begin{array}{r l} & g (\lambda \mathbf {u} + \mathbf {z}, \mathbf {v}, \mathbf {w}) = ((\lambda \mathbf {u} + \mathbf {z}) \wedge \mathbf {v}) \cdot \mathbf {w} = (\lambda \mathbf {u} \wedge \mathbf {v} + \mathbf {z} \wedge \mathbf {v}) \cdot \mathbf {w} \\ & \qquad = \lambda (\mathbf {u} \wedge \mathbf {v}) \cdot \mathbf {w} + (\mathbf {z} \wedge \mathbf {v}) \cdot \mathbf {w} = \lambda g (\mathbf {u}, \mathbf {v}, \mathbf {w}) + g (\mathbf {z}, \mathbf {v}, \mathbf {w}). \end{array}
$$

De la même manière, on montre que 

$$
\begin{array}{l} g (\mathbf {u}, \lambda \mathbf {v} + \mathbf {z}, \mathbf {w}) = \lambda   g (\mathbf {u}, \mathbf {v}, \mathbf {w}) + g (\mathbf {u}, \mathbf {z}, \mathbf {w}), \\ g (\mathbf {u}, \mathbf {v}, \lambda \mathbf {w} + \mathbf {z}) = \lambda   g (\mathbf {u}, \mathbf {v}, \mathbf {w}) + g (\mathbf {u}, \mathbf {v}, \mathbf {z}). \end{array}
$$

On en conclut que $g$ est bien une application trilinéaire. Pour montrer que $g$ est une application alternée, nous devons montrer que si deux des trois vecteurs $\mathbf{u}$ , $\mathbf{v}$ et $\mathbf{w}$ sont égaux alors $g(\mathbf{u},\mathbf{v},\mathbf{w}) = 0$ . En utilisant la propriété b) de l'exercice 13.8, on obtient pour tout $(\mathbf{u},\mathbf{w}) \in (\mathbb{R}^3)^2$ 

$$
g (\mathbf {u}, \mathbf {u}, \mathbf {w}) = 0.\tag{28}
$$

Soit $(\mathbf{u},\mathbf{v})\in (\mathbb{R}^3)^2$ . On a 

$$
g (\mathbf {u}, \mathbf {v}, \mathbf {u}) = (\mathbf {u} \wedge \mathbf {v}) \cdot \mathbf {u} = \left( \begin{array}{c} u _ {2} v _ {3} - u _ {3} v _ {2} \\ u _ {3} v _ {1} - u _ {1} v _ {3} \\ u _ {1} v _ {2} - u _ {2} v _ {1} \end{array} \right) \cdot \left( \begin{array}{c} u _ {1} \\ u _ {2} \\ u _ {3} \end{array} \right) = 0.\tag{29}
$$

D'après la propriété a) de l'exercice 13.8 et la linéarité de l'application g par rapport à sa première variable, on a aussi $g(\mathbf{u},\mathbf{v},\mathbf{v}) = g(-\mathbf{v},\mathbf{u},\mathbf{v}) = -g(\mathbf{v},\mathbf{u},\mathbf{v})$ . Par conséquent, en utilisant la relation (29) on en déduit 

$$
g (\mathbf {u}, \mathbf {v}, \mathbf {v}) = 0.\tag{30}
$$

Les trois résultats (28), (29) et (30) impliquent que l'application g est alternée. 2 - Les relations (29) et (30) impliquent que pour tout $(\mathbf{u},\mathbf{v})\in\mathbb{R}^{3}\times\mathbb{R}^{3}$ le produit vectoriel $u\wedge v$ est un vecteur de $R^{3}$ orthogonal aux vecteurs u et v. 

3 - En calculant explicitement la valeur de $\langle u, v, w \rangle$ en fonction des coordonnées des vecteurs u, v et w, on remarque que 

$$
\langle \mathbf {u}, \mathbf {v}, \mathbf {w} \rangle = \det (\mathbf {u}, \mathbf {v}, \mathbf {w}),
$$

autrement dit que $\langle u, v, w \rangle$ correspond au volume algébrique du parallélépipède construit à partir des trois vecteurs u, v et w. 

4 - Soit $(\mathbf{u},\mathbf{v},\mathbf{w})\in \mathbb{R}^3\times \mathbb{R}^3\times \mathbb{R}^3$ de coordonnées respectives $(u_{1},u_{2},u_{3})$ $(v_{1},v_{2},v_{3})$ et $(w_{1},w_{2},w_{3})$ . D'une part on a 

$$
\mathbf {u} \wedge (\mathbf {v} \wedge \mathbf {w}) = \left( \begin{array}{c} u _ {1} \\ u _ {2} \\ u _ {3} \end{array} \right) \wedge \left( \begin{array}{c} v _ {2} w _ {3} - v _ {3} w _ {2} \\ v _ {3} w _ {1} - v _ {1} w _ {3} \\ v _ {1} w _ {2} - v _ {2} w _ {1} \end{array} \right) = \left( \begin{array}{c} u _ {2} (v _ {1} w _ {2} - v _ {2} w _ {1}) - u _ {3} (v _ {3} w _ {1} - v _ {1} w _ {3}) \\ u _ {3} (v _ {2} w _ {3} - v _ {3} w _ {2}) - u _ {1} (v _ {1} w _ {2} - v _ {2} w _ {1}) \\ u _ {1} (v _ {3} w _ {1} - v _ {1} w _ {3}) - u _ {2} (v _ {2} w _ {3} - v _ {3} w _ {2}) \end{array} \right)
$$

et d'autre part 

$$
(\mathbf {w} \cdot \mathbf {u}) \mathbf {v} - (\mathbf {u} \cdot \mathbf {v}) \mathbf {w} = (w _ {1} u _ {1} + w _ {2} u _ {2} + w _ {3} u _ {3}) \left( \begin{array}{c} v _ {1} \\ v _ {2} \\ v _ {3} \end{array} \right) - (u _ {1} v _ {1} + u _ {2} v _ {2} + u _ {3} v _ {3}) \left( \begin{array}{c} w _ {1} \\ w _ {2} \\ w _ {3} \end{array} \right)
$$

En développant ces deux quantités, on montre qu'elles sont égales, ce qui conclut l'exercice. 

## SOLUTION DE L'EXERCICE 13.10

Par définition du produit extérieur, on a 

$$
\begin{array}{r l} \omega \wedge \omega & = (\mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} + \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4}) \wedge (\mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} + \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4}) \\ & = \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} + \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} \\ & + \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} \wedge \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} + \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4}. \end{array}
$$

Or, si deux 1-formes parmi les 1-formes $a$ , $b$ , $c$ et $d$ sont égales dans le produit extérieur $a \wedge b \wedge c \wedge d$ alors celui-ci est nul. On sait aussi que l'échange de deux 1-formes change le signe du résultat, par exemple $a \wedge b \wedge c \wedge d = -a \wedge b \wedge d \wedge c$ . Ainsi, on a 

$$
\mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} = 0,
$$

$$
\mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} \wedge \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} = \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4},
$$

$$
\mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} \wedge \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {4} = 0.
$$

Par conséquent, on obtient $\omega \wedge \omega = 2\mathrm{d}x_{1}\wedge \mathrm{d}x_{2}\wedge \mathrm{d}x_{3}\wedge \mathrm{d}x_{4}\neq 0$ 

## SOLUTION DE L'EXERCICE 13.11

Un paramétrage de la surface $S$ est $\varphi:(u,v)\in K\mapsto(u,v,1)$ . L'intégrale de la 2-forme $x_{1}\mathrm{d}x_{2}\wedge\mathrm{d}x_{3}$ est égale à l'intégrale sur la surface $S$ de l'application $\alpha:(x_{1},x_{2},x_{3})\in\mathbb{R}^{3}\mapsto(x_{1},0,0)\in\mathbb{R}^{3}$ , c'est-à-dire 

$$
\int_ {S} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} = \int_ {K} \alpha (\varphi (u, v)) \cdot \mathbf {N} (u, v) \mathrm{d} u \mathrm{d} v,
$$

où $\mathbf{N}(u,v)$ qui est la normale à la surface au point paramétré par $(u,v)\in K$ vaut $\mathbf{N}(u,v)=\frac{\partial\varphi}{\partial u}(u,v)\wedge\frac{\partial\varphi}{\partial v}(u,v)=(0,0,1)$ . Puisque $\alpha(\varphi(u,v))=(u,0,0)$ , on en déduit que 

$$
\int_ {S} x _ {1} \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} = \int_ {K} 0 \mathrm{d} u \mathrm{d} v = 0.
$$

## SOLUTION DE L'EXERCICE 13.12

1 - En utilisant la différentielle d'une 1-forme donnée par la relation (21), p. 997, on a immédiatement dans le cas où n = 3 la relation 

$$
\begin{array}{r l} \mathrm{d} \omega = \left(\frac {\partial \alpha_ {3}}{\partial x _ {2}} - \frac {\partial \alpha_ {2}}{\partial x _ {3}}\right) & \mathrm{d} x _ {2} \wedge \mathrm{d} x _ {3} + \left(\frac {\partial \alpha_ {1}}{\partial x _ {3}} - \frac {\partial \alpha_ {3}}{\partial x _ {1}}\right) \mathrm{d} x _ {3} \wedge \mathrm{d} x _ {1} \\ & + \left(\frac {\partial \alpha_ {2}}{\partial x _ {1}} - \frac {\partial \alpha_ {1}}{\partial x _ {2}}\right) \mathrm{d} x _ {1} \wedge \mathrm{d} x _ {2}. \end{array}
$$

2 - La 1-forme $\alpha_{1}dx_{1} + \alpha_{2}dx_{2} + \alpha_{3}dx_{3}$ peut s'obtenir en effectuant « formellement » le produit de $\alpha = (\alpha_{1},\alpha_{2},\alpha_{3})$ par dx de la même manière qu'est calculé un produit scalaire. De même, on reconnaît dans l'expression de d $\omega$ qu'il peut s'obtenir « formellement » comme le produit scalaire de rot( $\alpha$ ) par ds. 

## SOLUTION DE L'EXERCICE 13.13

1 - Un paramétrage de l'ellipse est $^{(89)}$ $\varphi: t \in [0, 2\pi] \mapsto (a \cos(t), b \sin(t))$ . 

2 - Selon le corollaire 13.3, en notant $C$ l'ellipse et $A$ le domaine du plan qu'elle délimite, on a 

$$
\begin{array}{r} \mathrm{Aire} (A) = \frac {1}{2} \int_ {C} (x _ {1} \mathrm{d} x _ {2} - x _ {2} \mathrm{d} x _ {1}) = \frac {1}{2} \int_ {0} ^ {2 \pi} (\varphi_ {1} (t) \varphi_ {2} ^ {\prime} (t) - \varphi_ {2} (t) \varphi_ {1} ^ {\prime} (t)) \mathrm{d} t \\ = \frac {1}{2} \int_ {0} ^ {2 \pi} (a b \cos (t) ^ {2} + a b \sin (t) ^ {2}) \mathrm{d} t = \frac {a b}{2} \int_ {0} ^ {2 \pi} \mathrm{d} t = a b \pi . \end{array}
$$

## SOLUTION DE L'EXERCICE 13.14

1 - Puisque le réel $\alpha$ est non nul, la relation (25) permet d'établir que pour tout $\varphi \in ] - \pi / 2, \pi / 2[$ 

$$
\theta (\varphi) = \theta_ {1} + \frac {1}{\tan (\alpha)} \left(\ln (\tan (\frac {\varphi}{2} + \frac {\pi}{4})) - \ln (\tan (\frac {\varphi_ {1}}{2} + \frac {\pi}{4}))\right).
$$

En utilisant la représentation paramétrique d'une sphère $^{(90)}$ à l'aide des coordonnées sphériques, on en déduit que l'application F paramétrant la trajectoire de l'avion est 

$$
F: \varphi \in ] - \pi / 2, \pi / 2 [ \longmapsto \left( \begin{array}{c} R \cos (\theta (\varphi)) \cos (\varphi) \\ R \sin (\theta (\varphi)) \cos (\varphi) \\ R \sin (\varphi) \end{array} \right).
$$

2 - La longueur $L$ de la courbe paramétrée par $F$ est $^{(91)}$ égale à $\left|\int_{\varphi_1}^{\varphi_2}\|F'(\varphi)\|\mathrm{d}\varphi\right|$ . Pour tout $\varphi\in]-\pi/2,\pi/2[$ , la norme du vecteur $F'(\varphi)$ vaut $\frac{R}{|\sin(\alpha)|}$ . Par conséquent 

$$
L = \left| \int_ {\varphi_ {1}} ^ {\varphi_ {2}} \frac {R}{| \sin (\alpha) |} \mathrm{d} \varphi \right| = R \left| \frac {\varphi_ {2} - \varphi_ {1}}{\sin (\alpha)} \right|.
$$

3 - On déduit de la relation (25) que 

$$
\tan (\alpha) = \frac {1}{\theta_ {2} - \theta_ {1}} \left(\ln (\tan (\frac {\varphi_ {2}}{2} + \frac {\pi}{4})) - \ln (\tan (\frac {\varphi_ {1}}{2} + \frac {\pi}{4}))\right).
$$

On obtient $^{(92)}$ pour valeur de l'angle à suivre sur la boussole -100, 9°. 

4 - En utilisant la question 2, on montre que la distance que parcourt l'avion entre Lyon et Wuhan est d'environ 9389 km. 

SOLUTION DE L'EXERCICE 13.15 

$$
\text { PARTIE   1 - ÉTUDE   D'UN   EXAMPLE }
$$

1 - L'équation différentielle $y''(t) + y(t) = 0$ est une équation différentielle du second ordre linéaire et à coefficients constants. Son équation caractéristique qui est $X^2 + 1 = 0$ admet deux solutions imaginaires i et -i. L'ensemble des solutions est par conséquent $^{(93)}$ l'espace vectoriel de dimension 2 engendré par les deux applications $t \mapsto \cos(t)$ et $t \mapsto \sin(t)$ . L'unique solution telle que $y(0) = x_{01}$ et $y'(0) = x_{02}$ est la solution 

$$
y (t) = x _ {0 1} \cos (t) + x _ {0 2} \sin (t).
$$

2 - Pour une application $y$ de $\mathbb{R}$ dans $\mathbb{R}$ de classe $\mathcal{C}^2$ , considérons l'application $\mathbf{x}$ de $\mathbb{R}$ dans $\mathbb{R}^2$ par $\mathbf{x}: t \in \mathbb{R} \mapsto (y(t), y'(t))$ . Cette application est différentiable sur $\mathbb{R}$ et pour tout $t \in \mathbb{R}$ on a $\mathbf{x}'(t) = (y'(t), y''(t))$ . Si $y$ est une solution de l'équation $y''(t) + y(t) = 0$ alors $\mathbf{x}$ satisfait $\mathbf{x}'(t) = f(\mathbf{x}(t))$ où $f$ est l'application de $\mathbb{R}^2$ dans $\mathbb{R}^2$ définie par 

$$
f: (x _ {1}, x _ {2}) \in \mathbb {R} ^ {2} \longmapsto (x _ {2}, - x _ {1}).\tag{31}
$$

Réciproquement, si x est solution de l'équation $\mathbf{x}^{\prime}(t)=f(\mathbf{x}(t))$ où f est donné par la relation (31) alors la première composante $x_{1}$ de x est solution de l'équation différentielle $x_{1}^{\prime\prime}(t)+x_{1}(t)=0$ . 

3 - Le flot associé à cette application $f$ est défini comme l'ensemble de applications $g_t, t \in \mathbb{R}$ qui à des conditions initiales $\mathbf{x}_0 = (x_{01}, x_{02}) \in \mathbb{R}^2$ associent $\mathbf{x}(t)$ où $\mathbf{x}$ est la solution du système différentiel $\mathbf{x}' = f(\mathbf{x})$ sous la condition initiale $\mathbf{x}(0) = \mathbf{x}_0$ . D'après la question précédente, l'application $g_t$ est l'application qui à $(x_{01}, x_{02}) \in \mathbb{R}^2$ associe le couple $(y(t), y'(t))$ où $y$ est la solution de l'équation (27) vérifiant $y(0) = x_{01}$ et $y'(0) = x_{02}$ . D'après la première question, on en conclut que pour tout $t \in \mathbb{R}$ on a 

$$
g _ {t}: \left(x _ {0 1}, x _ {0 2}\right) \in \mathbb {R} ^ {2} \longmapsto \left(x _ {0 1} \cos (t) + x _ {0 2} \sin (t), - x _ {0 1} \sin (t) + x _ {0 2} \cos (t)\right) \in \mathbb {R} ^ {2}.
$$

4 - Pour $t \in \mathbb{R}$ , on remarque que l'application $g_t$ est une application linéaire de $\mathbb{R}^2$ dans $\mathbb{R}^2$ . Sa matrice dans la base canonique de $\mathbb{R}^2$ s'écrit 

$$
\operatorname{Mat} (g _ {t}) = \left( \begin{array}{c c} \cos (t) & \sin (t) \\ - \sin (t) & \cos (t) \end{array} \right).
$$

On reconnaît $^{(94)}$ la matrice d'une rotation dans le plan d'angle -t. Par conséquent, l'application $g_{t}$ correspond à la rotation d'angle -t et l'ensemble $\{g_{t}; t \in R\}$ est le groupe $\mathrm{SO}_{2}(\mathbb{R})$ des rotations du plan. 

$$
\text { PARTIE   2 - ÉTUDE   DU   FLOT }
$$

5 - La solution x du système (26) étant de classe $C^{2}$ , on peut considérer son développement de Taylor à l'ordre 1 qui s'écrit : 

$$
\mathbf {x} (t) = \mathbf {x} (0) + t \mathbf {x} ^ {\prime} (0) + \mathcal {O} _ {0} (t ^ {2}).
$$

Puisque $\mathbf{x}(0) = \mathbf{x}_0$ , $\mathbf{x}'(0) = f(\mathbf{x}(0)) = f(\mathbf{x}_0)$ et $g_t(\mathbf{x}_0) = \mathbf{x}(t)$ , on en déduit que : 

$$
g _ {t} (\mathbf {x} _ {0}) = \mathbf {x} _ {0} + t f (\mathbf {x} _ {0}) + \mathcal {O} _ {0} (t ^ {2}).
$$

6 - Le volume $v(t)$ du sous-ensemble $D(t)$ vaut 

$$
v (t) = \int_ {D (t)} 1 \mathrm{d} \mathbf {x} = \int_ {g _ {t} (D (0))} 1 \mathrm{d} \mathbf {x}.
$$

Puisque $g_{t}$ est une application de classe $C^{1}$ , bijective et que sa réciproque $g_{-t}$ est aussi de classe $C^{1}$ , l'application $g_{t}$ est un $C^{1}$ -difféomorphisme et la formule du changement de variables $^{(95)}$ permet d'écrire 

$$
v (t) = \int_ {D (0)} | \mathcal {J} _ {g _ {t}} (\mathbf {x}) | d \mathbf {x}.
$$

7 - Notons $\mathbf{c}_1, \ldots, \mathbf{c}_n$ les colonnes de la matrice A et $\mathbf{e}_1, \ldots, \mathbf{e}_n$ les vecteurs de la base canonique de $\mathbb{R}^n$ . Le déterminant de la matrice $\mathrm{Id} + t\mathrm{A}$ vaut 

$$
\det (\mathrm{Id} + t \mathrm{A}) = \det (\mathbf {e} _ {1} + t \mathbf {c} _ {1}, \dots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}).
$$

Puisque l'application det est linéaire par rapport à chacune de ses colonnes, en particulier par rapport à sa première colonne, on a 

$$
\begin{array}{c} \det (\mathrm{Id} + t \mathrm{A}) = \det (\mathbf {e} _ {1}, \mathbf {e} _ {2} + t \mathbf {c} _ {2}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}) \\ \qquad + t \det (\mathbf {c} _ {1}, \mathbf {e} _ {2} + t \mathbf {c} _ {2}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}). \end{array}\tag{32}
$$

De même, on peut utiliser la linéarité du déterminant par rapport à la deuxième colonne dans chacun des deux déterminants du membre de droite de l'équation (32) ; on obtient : 

$$
\begin{array}{l} \det (\mathrm{Id} + t \mathrm{A}) = \det (\mathbf {e} _ {1}, \mathbf {e} _ {2}, \mathbf {e} _ {3} + t \mathbf {c} _ {3}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}) \\ + t \det (\mathbf {e} _ {1}, \mathbf {c} _ {2}, \mathbf {e} _ {3} + t \mathbf {c} _ {3}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}) \\ + t \det (\mathbf {c} _ {1}, \mathbf {e} _ {2}, \mathbf {e} _ {3} + t \mathbf {c} _ {3}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}) + t ^ {2} \det (\mathbf {c} _ {1}, \mathbf {c} _ {2}, \mathbf {e} _ {3} + t \mathbf {c} _ {3}, \ldots , \mathbf {e} _ {n} + t \mathbf {c} _ {n}). \end{array}
$$

Par récurrence, on obtient la relation suivante : 

$$
\begin{array}{c} \det (\mathrm{Id} + t \mathrm{A}) = \det (\mathbf {e} _ {1}, \ldots , \mathbf {e} _ {n}) + t \big (\det (\mathbf {c} _ {1}, \mathbf {e} _ {2}, \ldots , \mathbf {e} _ {n}) + \det (\mathbf {e} _ {1}, \mathbf {c} _ {2}, \mathbf {e} _ {3}, \ldots , \mathbf {e} _ {n}) \\ + \dots + \det (\mathbf {e} _ {1}, \mathbf {e} _ {2}, \ldots , \mathbf {e} _ {n - 1}, \mathbf {c} _ {n}) \big) + \mathcal {O} _ {0} (t ^ {2}). \end{array}
$$

La matrice dont les colonnes sont les vecteurs de la base canonique $\mathbf{e}_1, \ldots, \mathbf{e}_n$ est la matrice Id et a pour déterminant 1. En développant par rapport à la $k$ -ième colonne le déterminant $\det(\mathbf{e}_1, \ldots, \mathbf{e}_{k-1}, \mathbf{c}_k, \mathbf{e}_{k+1}, \ldots, \mathbf{e}_n)$ , on obtient la valeur $a_{kk}$ correspondant au coefficient en position $(k, k)$ de la matrice A. Finalement, on obtient la relation 

$$
\det (\mathrm{Id} + t \mathrm{A}) = 1 + t (a _ {1 1} + \dots + a _ {n n}) + \mathcal {O} _ {0} (t ^ {2}).
$$

On en déduit la formule demandée puisque la trace de la matrice A correspond à la somme des éléments diagonaux de A : $\mathrm{Tr}(A) = a_{11} + \cdots + a_{nn}$ . 

8 - Soit $\mathbf{x}_0 \in \mathbb{R}^n$ . Le jacobien de l'application $g_t$ en $\mathbf{x}_0$ est le déterminant de la matrice jacobienne de $g_t$ en $\mathbf{x}_0$ , c'est-à-dire $\mathcal{J}_{g_t}(\mathbf{x}_0) = \det(\mathrm{J}_{g_t}(\mathbf{x}_0))$ . D'après la question 6, on a 

$$
\mathrm{J} _ {g _ {t}} (\mathbf {x} _ {0}) = \mathrm{Id} + t \mathrm{J} _ {f} (\mathbf {x} _ {0}) + \mathcal {O} _ {0} (t ^ {2}) = \mathrm{Id} + t \mathrm{A},
$$

où $A = J_f(x_0) + \mathcal{O}_0(t)$ . En utilisant la question précédente et le fait que la trace est une application linéaire (c'est-à-dire que $\text{Tr}(B + C) = \text{Tr}(B) + \text{Tr}(C)$ pour toutes matrices carrées B et C), on obtient 

$$
\mathcal {J} _ {g _ {t}} (\mathbf {x} _ {0}) = 1 + t \operatorname{Tr} \left(\mathrm{J} _ {f} (\mathbf {x} _ {0})\right) + \mathcal {O} _ {0} (t ^ {2}).
$$

On en déduit la relation demandée puisque la trace de la matrice jacobienne de $f$ au point $\mathbf{x}_{0}$ correspond $^{(96)}$ à la divergence de $f$ en $\mathbf{x}_{0}$ : 

$$
\mathcal {J} _ {g _ {t}} (\mathbf {x} _ {0}) = 1 + t \operatorname{div} f (\mathbf {x} _ {0}) + \mathcal {O} _ {0} (t ^ {2}).\tag{33}
$$

9 - Supposons que l'application $f$ soit à divergence nulle. La relation (33) ainsi que le résultat de la question 7 montre que le volume de $D(t)$ vaut 

$$
v (t) = \int_ {D (0)} | \mathcal {J} _ {g _ {t}} (\mathbf {x}) | \mathrm{d} \mathbf {x} = \int_ {D (0)} 1 \mathrm{d} \mathbf {x} + \mathcal {O} _ {0} (t ^ {2}) = v (0) + \mathcal {O} _ {0} (t ^ {2}).
$$

On en déduit que l'application $v$ est dérivable en $t = 0$ et que $v'(0) = 0$ . En utilisant le fait que le flot $\{g_t ; t \in \mathbb{R}\}$ est un groupe pour la loi de composition des applications, on va vérifier que ce que l'on vient de prouver pour $t = 0$ est encore vrai pour tout $t_0 \in \mathbb{R}$ . En utilisant le changement de variable $g_{t_0 - t}$ , on montre comme à la question 7 que 

$$
v (t) = \int_ {D (t _ {0})} \left| \mathcal {J} _ {g _ {t - t _ {0}}} (\mathbf {x}) \right| \mathrm{d} \mathbf {x}.
$$

Puisque l'on a, d'après la question 9, 

$$
\mathcal {J} _ {g _ {t - t _ {0}}} (\mathbf {x} _ {0}) = 1 + (t - t _ {0}) \operatorname{div} (f (\mathbf {x} _ {0})) + \mathcal {O} _ {t _ {0}} ((t - t _ {0}) ^ {2}),
$$

on obtient, pour une application $f$ à divergence nulle, la relation 

$$
v (t) = \int_ {D (t _ {0})} 1 \mathrm{d} \mathbf {x} + \mathcal {O} _ {t _ {0}} ((t - t _ {0}) ^ {2}) = v (t _ {0}) + \mathcal {O} _ {t _ {0}} ((t - t _ {0}) ^ {2}),
$$

et par conséquent $v'(t_0) = 0$ . Ainsi, si l'application $f$ est à divergence nulle alors $v(t) = v(0)$ pour tout $t \in \mathbb{R}$ . 

## PARTIE 3 - THÉORÈME DU RETOUR DE POINCARÉ

10 - Puisque $g$ est une application de $U$ dans $U$ , tous les ensembles $g^n(V), n \in \mathbb{N}$ , sont inclus dans $U$ . De plus, puisque l'application $g$ conserve les volumes, tous les ensembles $g^n(V)$ pour $n \in \mathbb{N}$ , possèdent le même volume et celui-ci est strictement $^{(97)}$ positif. Si ces ensembles étaient d'intersection vide, le volume de $U$ serait infini ce qui est absurde puisque l'ensemble $U$ est borné $^{(98)}$ . Donc, pour certains entiers naturels $p$ et $q$ avec $p > q$ on a $g^p(V) \cap g^q(V) \neq \emptyset$ . 

11 - Soit $\mathbf{z} \in g^{p}(V) \cap g^{q}(V)$ ; il existe $(\mathbf{x}, \mathbf{y}) \in V^{2}$ tel que $\mathbf{z} = g^{p}(\mathbf{x})$ et $\mathbf{z} = g^{q}(\mathbf{y})$ . On a donc $\mathbf{y} = g^{p - q}(\mathbf{x})$ , ce qui signifie qu'il existe $n \in \mathbb{N}^{*}$ ( $n = p - q$ ) tel que $g^{n}(\mathbf{x}) \in V$ . 

12 - D'après la première partie de cet exercice, l'ensemble des rotations du plan correspond au flot de l'application $f: (x_{1}, x_{2}) \in \mathbb{R}^{2} \mapsto (x_{2}, -x_{1})$ . Puisque l'application $f$ est à divergence nulle, on déduit de la seconde partie de l'exercice que les rotations conservent les volumes. 

Pour $\mathbf{x} \in C$ , on obtient en appliquant le théorème de retour de Poincaré (voir la question précédente) que pour tout voisinage $V$ de $\mathbf{x}$ , il existe $n \in \mathbb{N}^*$ tel que $g^n(\mathbf{x}) \in V$ . Cela montre que l'on peut se rapprocher autant que l'on souhaite $^{(99)}$ du point initial $\mathbf{x}$ . 

13 - Notons $p_1(t), p_2(t), \ldots, p_N(t)$ les positions des particules au temps $t \in \mathbb{R}$ et $q_1(t), q_2(t), \ldots, q_N(t)$ leurs vitesses respectives. D'après le principe de moindre action de Hamilton, on a 

$$
\left\{ \begin{array}{c} p _ {1} ^ {\prime} (t) = - \nabla_ {q} H (p _ {1} (t), q _ {1} (t)) \\ \vdots \\ p _ {N} ^ {\prime} (t) = - \nabla_ {q} H (p _ {N} (t), q _ {N} (t)) \end{array} \right. \quad \text {et} \quad \left\{ \begin{array}{c} q _ {1} ^ {\prime} (t) = - \nabla_ {p} H (p _ {1} (t), q _ {1} (t)) \\ \vdots \\ q _ {N} ^ {\prime} (t) = - \nabla_ {p} H (p _ {N} (t), q _ {N} (t)) \end{array} \right.
$$

Ces systèmes peuvent aussi s'écrire sous la forme d'un système différentiel de type (26), c'est-à-dire sous la forme $\mathbf{x}'(t) = f(\mathbf{x}(t))$ où 

$$
\mathbf {x}: t \in \mathbb {R} \longmapsto (p _ {1} (t), q _ {1} (t), \dots , p _ {N} (t), q _ {N} (t)) \in \mathbb {R} ^ {6 N}
$$

où l'application f est définie par 

$$
\begin{array}{l} f: (p _ {1}, q _ {1}, \ldots , p _ {N}, q _ {N}) \in \mathbb {R} ^ {6 N} \longmapsto \bigg (- \nabla_ {q} H (p _ {1}, q _ {1}), \nabla_ {p} H (p _ {1}, q _ {1}), \ldots \\ \qquad \qquad \qquad \qquad \qquad \qquad \qquad \ldots , - \nabla_ {q} H (p _ {N}, q _ {N}), \nabla_ {p} H (p _ {N}, q _ {N}) \bigg) \in \mathbb {R} ^ {6 N}. \end{array}
$$

Le flot de ce système est l'ensemble des applications $g_t$ ( $t \in \mathbb{R}$ ) qui, au vecteur $(p_1(0), q_1(0), \ldots, p_N(0), q_N(0))$ (c'est-à-dire aux positions et vitesses initiales) associe la solution $(p_1(t), q_1(t), \ldots, p_N(t), q_N(t))$ du système au temps $t$ (c'est-à-dire les positions et vitesses au temps $t$ ). 

Remarquons que pour tout $(p_1, q_1, \ldots, p_N, q_N) \in \mathbb{R}^{6N}$ on a 

$$
\operatorname{div} f (p _ {1}, q _ {1}, \dots , p _ {N}, q _ {N}) = 0.
$$

D'après la seconde partie, toutes les applications $g_t$ du flot conservent les volumes et on peut par conséquent appliquer le théorème de retour de Poincaré à l'application $g_1$ : pour tout voisinage $V$ de $(p_1(0), q_1(0), \ldots, p_N(0), q_N(0))$ , il existe un entier $n \in \mathbb{N}^*$ tel que $g_1^n(p_1(0), q_1(0), \ldots, p_N(0), q_N(0)) \in V$ . Puisque $g_1^n(p_1(0), q_1(0), \ldots, p_N(0), q_N(0)) = g_n(p_1(0), q_1(0), \ldots, p_N(0), q_N(0))$ , c'est-à-dire $g_1^n(p_1(0), q_1(0), \ldots, p_N(0), q_N(0)) = (p_1(n), q_1(n), \ldots, p_N(n), q_N(n))$ , on en déduit que pour tout voisinage $V$ de $(p_1(0), q_1(0), \ldots, p_N(0), q_N(0))$ il existe un entier $n \in \mathbb{N}^*$ tel que $(p_1(n), q_1(n), \ldots, p_N(n), q_N(n)) \in V$ . 

Notons $C \subset \mathbb{R}^3$ la chambre dans laquelle se trouve toutes les particules initialement. L'ensemble $(C \times \mathbb{R}^3)^N$ est un voisinage de $(p_1(0), q_1(0), \ldots, p_N(0), q_N(0))$ et il existe donc $n \in \mathbb{N}^*$ tel que $(p_1(n), q_1(n), \ldots, p_N(n), q_N(n)) \in (C \times \mathbb{R}^3)^N$ c'est-à-dire tel que $(p_1(n), \ldots, p_N(n)) \in C^N$ : toutes les particules seront dans la chambre $C$ au temps $n$ . 

## Bibliographie



[1] S. Balac et F. Sturm, Algèbre et analyse, cours de mathématiques de première année, Presses polytechnique et universitaires romandes, Lausanne, 2003. 





[2] J. Borowczyk, J.L. Chabert, M. Guillemot, A. Djebbar, J.C. Martzloff et A. Michel-Pajus, Histoire d'algorithms. Du caillou à la puce, Belin Coll. Pour la Science, Paris, 1995. 





[3] J. Cornil et P. Testud, Maple V. Introduction raisonnée à l'usage de l'étudiant, de l'ingénieur et du chercheur, Spinger Verlag, Paris, 1997. 





[4] A. Doneddu, Cours de mathématiques (en 8 tomes), Vuibert, Paris, 1985. 





[5] D. Hauchecorne et B. Suratteau, Des mathématiciens de A à Z, Ellipse, Paris, 1996. 





[6] S. Lang, Undergraduate analysis, Springer Verlag, New York, 1983. 





[7] S. Lang, Undergraduate algebra, Springer Verlag, New York, 1987. 





[8] J. Lelong-Ferrand et J.M. Arnaudiès, Cours de mathématiques (en 4 tomes), Dunod, Paris, 1977. 





[9] A. Quarteroni, R. Sacco et F. Saleri, Méthodes numériques pour le calcul scientifique, Springer Verlag, Paris, 2000. 



## Index

Abel
    formule, 281
    lemme, 233
    règle, 218, 302
Abscisse, curviligne, 953
Absolue, convergence, 28, 118
Accroissements finis, 163, 201, 679
Adhérence
    d'un ensemble, 169, 378
    point, 169, 378
    valeur, 394
Adjacentes, suites, 7
Adjoint, endomorphisme, 496
Aire, 874, 979
Airy, équation d', 273
Algèbre, 544
Alternée
    application, 986
    critère spécial, 42, 130
    série, 41
    série harmonique, 4
Application
    alternée, 986
    bijective, 174
    bilinéaire, 438
    conforme, 202
    continue, 189, 546
    contractante, 558
    dérivable, 193
    de classe Cq, 647
    différentiable, 609
    holomorphe, 193
    injective, 174
    lipschitzienne, 558
    partielle, 554
    surjective, 174
    trilinéaire, 985
Arc
    géométrique, 171, 736 

orientable, 740
paramétré, 170, 714
simple, 715
Automorphisme, 573

Banach
espace, 403
point fixe, 585
Base(s)
cylindriques, 670
orthogonale, 461
orthonormale, 461
polaire, 668
sphérique, 674
Bertrand, série, 26
Bessel
équation, 280
fonction, 232, 244, 252, 278
Bijection, 174
Bilinéaire
application, 438
forme, 438
Borné
application, 175
ensemble, 168, 382
suite, 392
Boule
fermée, 164, 369
ouverte, 164, 369
unité, 369
Bouteille de Klein, 796

Cône, isotrope, 457
Cardioïde, 759
Cauchy
critère, 9, 124
produit, 38
règle, 30, 241
suite, 398 

Cauchy-Schwarz, inégalité de, 481  
Cellule, 856  
Centre, d'inertie, 875  
Cercle de convergence, 237  
Changement de variables, 894  
Chasles, relation de, 873  
Chemin, 170, 385  
Circulation  
d'un champ, 939  
d'une 1-forme, 969  
Compact  
ensemble, 168  
intervalle, 413  
Complet, espace métrique, 401  
Conforme, transformation, 202  
Congrue, matrice, 444  
Conique, 507  
Connexe, 384  
Continuité, 160, 189, 546  
par morceaux, 321  
prolongement, 189  
uniforme, 556  
Contractante, application, 558  
Convergence  
absolue, 28, 118  
cercle, 237  
disque, 237  
normale, 125, 247  
rayon, 234  
simple, 2, 71, 114, 216, 217  
uniforme, 73, 120, 216  
Coordonnées  
cylindriques, 670  
ligne, 802  
polaires, 668  
sphériques, 674  
Cosinus  
complexe, 209  
hyperbolique complexe, 209  
Courbe  
birégulière, 745  
cartésienne, 721  
de Lissajous, 715  
de niveau, 728  
fermée, 943  
implicite, 719  
longueur, 946 

paramétrée, 714
plane, 778
régulière, 745
simple, 715
Critère
de Cauchy, 9
de Cauchy uniforme, 82, 124
des séries alternées, 42, 130
Cylindre, 518

D'Alembert, règle de, 34, 242
Définie positive, 477
Dérivée, 193
directionnelle, 627
par morceaux, 320
partielle, 630, 647
Développement, limité, 256
Densité, 380
Diagonalisable
endomorphisme, 503
matrice, 503
Difféomorphisme, 170, 663, 664
Différentiable, 609
Différentielle
d'une application, 611
forme, 956
Dilatation, 176
Dirichlet, théorème de, 322
Disque
de convergence, 237
fermé, 164
ouvert, 164
Distance, 345
équivalentes, 352
d'un point à un ensemble, 386
discrète, 346
entre deux ensembles, 388
euclidienne, 346, 356
subordonnée à une norme, 361
Divergence, 2, 656
grossière, 11
intégrale généralisée, 918
Domaine, 384
Dual, 464

Ellipse, 509, 511, 725
Ellipsoïde, 516 

Endomorphisme, 573
adjoint, 496
diagonalisable, 503
Ensemble
convexe, 678
fermé, 165, 371
orthogonal, 455
ouvert, 165, 371
Entière
fonction, 194
série, 231, 260
Equilatère, hyperbole, 725
Equivalence
de distances, 352
de nappes paramétrées, 790
de normes, 360
Equivalentes, matrices, 443
Espace
complet, 401
connexe, 384
de Banach, 403
euclidien, 484
isométriques, 561
métrique, 345
préhilbertien, 484
vectoriel, 358
Euclidien, espace, 484
Euclidienne
distance, 346, 356
norme, 362
Euler
constante, 27
formule, 281, 309
Exacte, forme, 960
Extraite, suite, 7, 395
Extremum, 687
Famille
liée, 459
libre, 459
orthogonale, 458
orthonormale, 458
Fermé
courbe, 943
ensemble, 165, 371
forme, 960
Flot, 1010 

Flux, 973
Fonction
    de Van der Waerden, 142
    de Bessel, 278, 280
    de Neumann, 280
    en escalier, 857
    entière, 194
    zeta de Riemann, 53, 129, 140, 329

Forme
    bilinéaire, 438
    bilinéaire antisymétrique, 446
    bilinéaire symétrique, 446
    définie, 476
    différentielle, 956, 988
    exacte, 960
    fermée, 960
    linéaire, 463
    polaire, 449
    positive, 476
    quadratique, 448

Formule(s)
    d'Euler, 309
    d'Euler-Abel, 281
    d'Ostrogradski, 1006
    de Green-Riemann, 1000
    de Leibniz, 203
    de Moivre, 53, 207
    de polarisation, 449
    de Stirling, 18, 96
    de Stokes, 1005
    de Taylor, 683, 684
    de Taylor-Lagrange, 206
    tigonométriques, 212

Fourier
    coefficient, 306
    série, 306

Fubini, théorème de, 876

Gauss
    loi, 920
    méthode de, 467
    théorème de, 469

Gibbs, phénomène, 330
Gradient, 655

Green, formule de, 1000

Groupe 

des isométries, 491
orthogonal, 493
spécial orthogonal, 497

Hadamard, inégalité d', 551
Hessienne, matrice, 653
Holomorphe, 193
Homéomorphisme, 664
Homographie, 176
Hyperbole, 509, 512, 725
Hyperboloïde, 516
Hyperplan, 466

Inégalité
triangulaire (première), 346
triangulaire (seconde), 351
de Cauchy-Schwarz, 481
de Hadamard, 551
des accroissements finis, 163,
201, 679

Inertie, 875
Injection, 174
Intégrale
convergente, 918
curviligne, 938
d'une 1-forme, 969
d'une 2-forme, 993
d'une fonction en escalier, 858
divergente, 918
généralisée, 918
multiple, 855
sur une surface, 973

Intérieur, 168, 377
Inversion, 176
Isométrie, 490, 560
directe, 498
groupe des, 491
indirecte, 498

Isométriques
espaces, 561
formes, 475

Isomorphisme, 573
Isotrope
cône, 457
vecteur, 457

Jacobienne, matrice, 636 

Jordan, théorème, 323
Klein, bouteille de, 796
Kronecker, symbole de, 463
Lacunaire, 232, 243
Laplacien, 659
Lebesgue
    lemme, 318
    théorème, 91
Lemme
    d'Abel, 233
    de Lebesgue, 318
Lié, 459
Libre, 459
Ligne
    coordonnées, 802
    pêche à la, 658
Limite
    d'une fonction, 160, 178, 536,
    538
    d'une suite, 388
Lipschitzienne, application, 558
Lissajous, courbe de, 715
Loi d'inertie de Sylvester, 472
Longueur, d'une courbe, 946
Loupe, règle de la, 15
Möbius, ruban de, 794
Méridien, 801
Méthode
    de Gauss, 467
    par éclatement, 48
Métrique, 345, 350
Mac-Laurin, série, 255, 265
Matrice(s)
    équivalentes, 443
    application bilinéaire, 441
    application linéaire, 440, 492
    congrue, 444
    diagonalisable, 503
    forme quadratique, 452
    hessienne, 653
    jacobienne, 636
    orthogonale, 493
    semblables, 443
Maximum 

principe du, 159, 697
local, global, 687
Minimum, local, global, 687
Mixte, produit, 988
Moivre, formule de, 53
Moment, d'inertie, 875

Négligeable, 868
Nappe
géométrique, 789
orientable, 790
paramétrée, 716, 790
Normé
algèbre, 544
espace vectoriel, 358
Normale
convergence, 125, 247
vecteur, 731
Norme, 358
équivalence, 360
de la conv. en moyenne, 368
de la conv. quadratique, 368
de la conv. uniforme, 368
de matrice, 365
de Schur, 365
euclidienne, 362
semi, 358
Noyau, 457, 581

Orientable
arc, 740
nappe, 790
Orthogonal(e), 454
ensemble, 455
groupe, 493
matrice, 493
famille, 458
Orthonormale, famille, 458
Osculateur, plan, 772
Ostrogradski, formule d', 1006
Ouvert
étoilé, 961
ensemble, 165, 371

Périodique, 174, 302
Parabole, 509, 510
Paraboloïde, 517 

Parallèle, 801
Paramétrage
d'une courbe, 714
d'une surface, 716
Parseval, égalité, 324
Partielle
application, 554
dérivée, 630
Partition, 384, 873
Pavé, 855
Permutation, 52
Plan
osculateur, 772
tangent, 731, 798, 799
Poincaré
théorème de, 963
théorème du retour, 1011
Point
adhérent, 169, 378
birégulier, 745
col, 693
critique, 689
d'accumulation, 169, 378
d'arrêt, 768
d'inflexion, 762
de rebroussement, 762
double, 743
fixe, 584
intérieur, 168, 377
isolé, 169, 379
multiple, 743
ordinaire, 762
régulier, 745, 791, 814, 826, 829
selle, 693
simple, 743
singulier, 745, 791, 814, 826
stationnaire, 745
Polynôme, trigonométrique, 301
Préhilbertien, espace, 484
Principe du maximum, 159, 697
Produit
cartésien, 346
extérieur, 992
mixte, 988
scalaire, 479
vectoriel, 987
Prolongement par continuité, 189 

Pythagore, théorème de, 485 

Quadrique, 514 

Règle
d'Abel, 218, 302
de Cauchy, 30, 241
de D'Alembert, 34, 242
de la loupe, 15

Rang
d'une application linéaire, 445
d'une forme quadratique, 452
théorème du, 458

Rayon
de convergence, 234
spectral, 366

Relation de Chasles, 873

Repère local, 759, 775

Reste, 8

Riemann
fonction zeta de, 53, 129, 140,
329
intégrale, 861
série, 24

Rotation, 175, 498

Rotationnel, 657

Ruban, de Möbius, 794 

Série
alternée, 29, 41
d'applications, 113
de Bertrand, 26
de fonctions, 113
de Fourier, 306
de Mac-Laurin, 255, 265
de Riemann, 24
entière, 231, 260
géométrique, 3
harmonique, 10
harmonique alternée, 4
lacunaire, 232, 243
numérique, 2
trigonométrique, 29, 47, 126,
133, 301
Schwarz
inégalité, 481
théorème de, 650 

Segment, 201, 678, 961
Semblables, matrices, 443
Semi-norme, 358
Sesquilinéaire, 439
Signature, 474
Simple
    arc, 715
    convergence, 71, 114, 216, 217
    courbe, 715
    nappe paramétrée, 717
Singulier, point, 745, 814, 826
Sinus
    complexe, 209
    hyperbolique complexe, 209
Somme
    d'une série, 114, 217
    partielle, 1, 114
Sous-espace
    vectoriel normé, 358
    métrique, 350
Sous-suite, 7, 395
Spectral, rayon, 366
Stationnaire, point, 745
Stirling, formule, 18
Stokes
    formule, 1005
    théorème de, 998
Subdivision, 856
Suite(s), 388
    adjacentes, 7, 131
    bornée, 392
    d'applications, 70
    de Cauchy, 82, 398
    de fonctions, 70
    des sommes partielles, 114
    extraite, 7, 395
Support d'un arc géométrique, 737
Surface
    cartésienne, 721
    implicite, 719
    paramétrée, 716
    régulière, 791
    tangente, 731
Surjection, 174
Sylvester, loi d'inertie de, 472
Symétrie
    affine, 911 

Tangent(e)  
à une courbe, 754  
plan, 731  
Taylor  
formule de, 683, 684  
Théorème  
d'inversion globale, 665  
d'inversion locale, 665  
de Banach, 585  
de Dirichlet, 322  
de Fubini, 876  
de Gauss, 469  
de Jordan, 323  
de la convergence dominée, 91  
de Lebesgue, 91  
de Poincaré, 963  
de Pythagore, 485  
de Schwarz, 650  
de Stokes, 998  
des fonctions implicites, 810, 812, 821  
du point fixe, 585  
du rang, 458 

Topologie, 374
Translation, 175
Travail, 938
Trigonométrique
polynôme, 301
série, 133, 301
Trilinéaire, application, 985
Uniforme
continuité, 556
convergence, 73, 120, 216
de Cauchy, 82
subdivision, 857
Unitaire, vecteur, 358
Valeur d'adhérence, 394
Van der Waerden, fonction de, 142
Variables, séparées, 880
Vecteur
champ de, 939
isotrope, 457
normal, 731
unitaire, 358
Vectoriel, produit, 987
Voisinage, 165, 371
Volume, 874
Zeta, fonction, 53, 129, 140, 329 

## Analyse et algèbre

## Cours de mathématiques de deuxième année avec exercices corrigés et illustrations avec Maple

Cet ouvrage, réunissant en un tout cohérent analyse et algèbre, s'adresse de manière plus spécifique aux élèves de deuxième année des cycles préparatoires intégrés des écoles d'ingénieurs mais il peut être utilisé avec profit par tout étudiant se destinant à des études supérieures d'ingénieur. Il est la suite naturelle de l'ouvrage «Algèbre et analyse, Cours de mathématiques de première année» publié dans la même collection par S. Balac et F. Sturm. Il est issu de l'enseignement dispensé par les auteurs dans la filière de premier cycle international ASINSA de l'INSA de Lyon. À ce titre, il ne constitue pas seulement une somme de connaissances mathématiques de deuxième année de l'enseignement supérieur mais vise à présenter de manière précise les résultats essentiels à une formation d'ingénieur généraliste. 

L'ouvrage est divisé en 13 chapitres regroupés en 4 grandes parties: suites et séries de fonctions, algèbre bilinéaire, calcul différentiel et calcul intégral pour les fonctions de plusieurs variables. Chaque chapitre contient de courts exercices visant à tester la bonne compréhension des notions introduites et se termine par quelques exercices de synthèse. Une correction détaillée et commentée de tous les exercices est fournie en fin de chapitre. Le logiciel de calcul formel Maple est largement utilisé dans tout l'ouvrage pour illustrer les notions introduites. 

STÉPHANE BALAC est Maître de conférence en mathématiques à l'Ecole Nationale Supérieure des Sciences Appliquées et de Technologie (ENSSAT) de Lannion. Agrégé de mathématiques, il a enseigné pendant plusieurs années les mathématiques en premier cycle à l'INSA de Lyon dans la filière classique et dans la filière internationale ASINSA. Docteur de l'Université de Rennes 1, ses recherches portent sur la modélisation mathématique et l'étude de méthodes numériques en électromagnétisme dans le cadre d'applications en imagerie médicale et plus récemment en optronique et télécommunications optiques. 

LAURENT CHUPIN, ancien élève de l'Ecole Normale Supérieure de Caéhan, est Maître de conférence en mathématiques à l'INSA de Lyon. Il enseigne les mathématiques en premier cycle, principalement dans la filière internationale ASINSA. Il est Docteur de l'Université de Bordeaux 1 et chercheur à l'Institut Camille Jordan (Lyon). Ses recherches portent sur l'étude théorique et numérique de certaines équations aux dérivées partielles issues du domaine de la mécanique des fluides. 
