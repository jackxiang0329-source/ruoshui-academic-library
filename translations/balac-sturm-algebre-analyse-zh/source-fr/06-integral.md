CALCUL INTÉGRAL 

## L'intégrale de Riemann

La théorie de l'intégration est issue de la nécessité pratique de calculer des aires et des volumes ; elle est liée à la notion très générale de mesure et part du principe que l'intégrale d'une fonction constante sur un ensemble est égale au produit de cette constante par la mesure de l'ensemble. Nous nous intéressons dans ce chapitre à l'intégrale de fonctions définies sur un intervalle fermé et borné de <sub>R</sub> L'intégrale d'une telle fonction est dite simple par opposition à l'intégrale de fonctions définies sur une partie de $\mathbb { R } ^ { n } ( n \geqslant 2 )$ qualifiée d'intégrale multiple<sup>( ')</sup> . Il existe plusieurs théories de l 'intégration. Nous nous limiterons à la théorie de l'intégrale de Riemann qui est largement sufisante pour les utilisations courantes. 

## 18.1 Intégrale d'une fonction en escalier

Sauf indication contraire, a et b désignent deux réels tels que $a < b$ 

## 18.1.1 Fonction en escalier

DÉFINITION 18.1 On appelle subdivision de l'intervalle [a, b] toute famille finie $(x_{i})_{i\in \{0,\ldots ,n\}}$ de réels vérifiant les conditions suivantes :  
1. pour tout $i\in \{0,\dots ,n\}$ $x_{i}\in [a,b]$ ;  
2. $x_0 = a$ et $x_{n} = b$ ;  
3. pour tout $i\in \{1,\dots ,n\}$ $x_{i - 1} <   x_i$ 

## Remarques

1. Une subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ comprend $n + 1$ points (appelés nœuds de la subdivision) et détermine n intervalles non vides $[ x _ { i - 1 } , x _ { i } ]$ Le réel $h = \operatorname* { m a x } _ { i \in \{ 1 , . . . , n \} } ( x _ { i } - x _ { i - 1 } )$ est appelé le pas de la subdivision, voir la figure 1 . 

2 . O n dit que la subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ est plus fine que la subdivision $\sigma ^ { \prime } = ( x _ { i } ^ { \prime } ) _ { i \in \{ 0 , \ldots , m \} }$ si 

$$
\left\{x _ {i} ^ {\prime} \mid i = 0, \dots , m \right\} \subset \left\{x _ {i} \mid i = 0, \dots , n \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/1a628a5f0b7739261187d4e7cd496c625645b3eab5dc0909229f558403ac5b25.jpg)



Fig. 1 Exemple d'une subdivision uniforme $( x _ { i } ) _ { i \in \{ 0 , \ldots , 7 \} }$ de l'intervalle et d'une subdivision $( x _ { i } ^ { \prime } ) _ { i \in \{ 0 , \ldots , 1 4 \} }$ plus fine.


Exemple La famille $( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ où $\begin{array} { r } { x _ { i } = a + \frac { i } { n } \left( b - a \right) } \end{array}$ définit une subdivision de l'intervalle $[ a , b ]$ de pas $\begin{array} { r } { h \stackrel { \cdot } { = } \frac { 1 } { n } ( b - a ) } \end{array}$ appelée subdivision uniforme de l 'intervalle $[ a , b ]$ . La famille $\left( x _ { i } ^ { \prime } \right) _ { i \in \{ 0 , \ldots , 2 n \} }$ où $\begin{array} { r } { x _ { i } ^ { \prime } = a + \frac { i } { 2 n } \left( b - a \right) } \end{array}$ définit une subdivision de l'intervalle $[ a , b ]$ , de pas $\begin{array} { r } { \dot { h ^ { \prime } } = \frac { 1 } { 2 } h } \end{array}$ , plus fine que la subdivision $( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ <sub>></sub> voir la figure 1 . 

D ÉFINITION 18.2 Soit f une application définie sur l 'intervalle $[ a , b ]$ 

)(L 'application f est qualifiée de fonction en escalier sur l 'intervalle [a, b] s 'il existe une subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ telle que f soit constante sur chaque intervalle $| x _ { i - 1 } , x _ { i } | , i \in \{ 1 , \ldots , n \}$ 

)(Une subdivision $\sigma ^ { \prime } = ( x _ { i } ^ { \prime } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ est dite adaptée à la fonction en escalier f si f est constante sur chaque intervalle $] x _ { i - 1 } ^ { \prime } , x _ { i } ^ { \prime } [ ,$ $i \in \{ 1 , \ldots , n \}$ 

## Remarques

1 . L'image d'une fonction en escalier sur $[ a , b ]$ est un ensemble fini (une fonction en escalier ne prend qu'un nombre fini de valeurs) . Une fonction en escalier est donc bornée et ne possède qu 'un nombre fini de points de discontinuité 

2 . L'ensemble $\mathcal { E } ( [ a , b ] , \mathbb { R } )$ des fonctions en escalier sur l'intervalle $[ a , b ]$ est un sous-espace vectoriel de l'espace vectoriel $\mathcal { A } ( [ a , b ] , \mathbb { R } )$ des applications définies sur l'intervalle $[ a , b ]$ 

Exemple La fonction partie entière E est une fonction en escalier, voir la figure 2 . Sur l 'intervalle $[ - 2 , 2 ]$ , la subdivision $\sigma _ { 1 } = ( - 2 , - 1 , 0 , 1 , 2 )$ est une subdi vision uniforme adaptée à la fonction partie entière. La subdivision $\sigma _ { 2 } ~ = ~ ( - 2 , - { \textstyle \frac { 3 } { 2 } } , - 1 , - { \textstyle \frac { 1 } { 4 } } , 0 , 1 , { \textstyle \frac { 7 } { 4 } } , 2 )$ est également une subdivision adaptée. subdivision a2 est plus fine que la subdivision $\sigma _ { 1 }$ . Par contre, la subdivision $\sigma _ { 3 } = ( - 2 , - \frac { 3 } { 2 } , - 1 , 1 , 2 )$ n'est pas une subdivision adaptée à la fonction partie entière. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/c1e1ede6bffbc079ee20f7c003a38436aac4c5a280ecd50f3bfd202dc425d1f4.jpg)



Fig. 2 Représentation graphique de la fonction partie entière.


## 18.1.2 Intégrale d'une fonction en escalier

DÉFINITION 18.3 (Intégrale d'une fonction en escalier)
Soient f une fonction en escalier sur [a, b] et $\sigma = (x_i)_{i \in \{0, \ldots, n\}}$ une subdivision de l'intervalle [a, b] adaptée à f. Pour $i \in \{1, \ldots, n\}$ , on désigne par $\lambda_i$ la valeur prise par f sur l'intervalle ] $x_{i-1}, x_i[$ . On appelle intégrale de f sur l'intervalle [a, b] le réel $\int_a^b f = \sum_{i=1}^n (x_i - x_{i-1}) \lambda_i$ .
On note aussi ce réel $\int_a^b f(x) \, dx$ . 

## Remarques

1. On peut montrer que la valeur de $\textstyle \int _ { a } ^ { b } f$ est indépendante du choix de la subdivision $\sigma ,$ ce qui justifie que l 'on ne fasse pas référence à $\sigma$ dans la notation. 

2. Les valeurs de $f$ aux nœuds $x _ { i } , i \in \{ 1 , \ldots , n - 1 \}$ de la subdivision $\sigma$ n 'interviennent pas dans la définition de l'intégrale, seules interviennent les valeurs $\lambda _ { i }$ prises par $f$ sur les intervalles $] x _ { i - 1 } , x _ { i } [$ 

Exemple Considérons la fonction partie entière E sur l 'intervalle [-2, 2] et la subdivision adaptée $\sigma _ { 1 } = ( - 2 , - 1 , 0 , 1 , 2 )$ qui est une subdivision uniforme de pas $h = 1$ , voir la figure 2. Sur l 'intervalle $] - 2 , - 1 [$ [ la fonction prend la valeur $\lambda _ { 1 } = - 2$ , sur l 'intervalle ] - 1,0[ elle prend la valeur $\lambda _ { 2 } = - 1$ , sur l 'intervalle ]O, 1[ elle prend la valeur $\lambda _ { 3 } = 0$ et enfin sur l 'intervalle ]1, 2[ elle prend la valeur $\lambda _ { 4 } = 1$ . L 'intégrale de la fonction partie entière sur l'intervalle [-2, 2] vaut donc 

$$
\int_ {- 2} ^ {2} E = \sum_ {i = 1} ^ {4} (x _ {i} - x _ {i - 1}) \lambda_ {i} = h \sum_ {i = 1} ^ {4} \lambda_ {i} = - 2 + (- 1) + 0 + 1 = - 2.
$$

Si on considère la subdivision $\sigma _ { 2 } = ( - 2 , - \textstyle { \frac { 3 } { 2 } } , - 1 , - \textstyle { \frac { 1 } { 4 } } , 0 , 1 , \frac { 7 } { 4 } , 2 )$ , on obtient 

$$
\begin{array}{c} \int_ {- 2} ^ {2} E = \sum_ {i = 1} ^ {7} (x _ {i} - x _ {i - 1}) \lambda_ {i} = \frac {1}{2} \times (- 2) + \frac {1}{2} \times (- 2) + \frac {3}{4} \times (- 1) + \frac {1}{4} \times (- 1) \\ + 1 \times 0 + \frac {3}{4} \times 1 + \frac {1}{4} \times 1 = - 2. \end{array}
$$

Interprétation graphique Le réel $\textstyle \int _ { a } ^ { b } f$ la représentation graphique de la fonction en escalier f sur l 'intervalle [a, b] et l'axe des abscisses. La quantité $\left( x _ { i } - x _ { i - 1 } \right) \lambda _ { i }$ est en efet l'aire d 'un rectangle de longueur $x _ { i } - x _ { i - 1 }$ et de hauteur $\lambda _ { i }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/e6dd5ab485d219749011f0dd3994c3540f9d13ae1671b05a1576effb1c5bcf90.jpg)



Fig. 3 Le réel $\textstyle \int _ { a } ^ { b } f$ représente la somme des aires algébriques des rectangles hachurés.


RIEMANN, Bernhard (1826, Hanovre - 1866, Selasca en Italie) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/95655f917418cfcd9741d456c72569569dd483cdba55f082e6f88a175e911091.jpg)


Bernhard Riemann fut un étudiant de Gauss à Gi:ttingen. Sa thèse de doctorat défendue en est un travail im portant sur les fonctions de la variable complexe. L'œuvre de Riemann couvre de nombreux domaines des mathématiques : étude des surfaces, définition de l'intégrale, équations diférentielles, théorie des nombres, séries, etc. Riemann était également profondément attaché aux relations entre les mathématiques et la physique. On lui doit des travaux sur les théories de la chaleur, de la lumière, de l'acous tique, etc. Riemann est mort précocement de tuberculose. 

PROPOSITION 18.1 Étant données deux fonctions f et $g$ en escalier sur $[ a , b ]$ , on a les propriétés suivantes : 

$$
1. \left| \int_ {a} ^ {b} f \right| \leqslant \int_ {a} ^ {b} | f |.
$$

2. <sup>Si</sup> f <sup>est</sup> <sup>positive</sup> <sup>alors</sup> $\textstyle \int _ { a } ^ { b } f \geqslant 0$ 

3. <sup>Si</sup> $f \leqslant g$ alors $\textstyle \int _ { a } ^ { b } f \leqslant \int _ { a } ^ { b } g .$ 

4. <sup>Pour</sup> <sup>tout</sup> $c \in \left] a , b \right[$ la fonction f est une fonction en escalier sur $[ a , c ]$ et sur $[ c , b ]$ ; de plus 

$$
\int_ {a} ^ {b} f = \int_ {a} ^ {c} f + \int_ {c} ^ {b} f
$$

$$
(r e l a t i o n d e C h a s l e s) .
$$

Pour tout $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ la fonction $\alpha f + \beta g$ est une fonction en escalier sur [a , b] et 

$$
\int_ {a} ^ {b} (\alpha f + \beta g) = \alpha \int_ {a} ^ {b} f + \beta \int_ {a} ^ {b} g.
$$

Démonstration ['." Soit f une fonction en escalier sur $[ a , b ]$ et $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ une subdivision de l 'intervalle $[ a , b ]$ adaptée à $f$ . Pour $i \in \{ 1 , \ldots , n \}$ , soit $\lambda _ { i }$ la valeur prise par $f$ sur l 'intervalle $] x _ { i - 1 } , x _ { i } [ .$ . En utilisant la première inégalité triangulaire, on obtient 

$$
\left| \int_ {a} ^ {b} f \right| = \left| \sum_ {i = 1} ^ {n} (x _ {i} - x _ {i - 1}) \lambda_ {i} \right| \leqslant \sum_ {i = 1} ^ {n} (x _ {i} - x _ {i - 1}) | \lambda_ {i} | = \int_ {a} ^ {b} | f |.
$$

La première propriété est démontrée. 

['." La deuxième propriété résulte de la première propriété car $| f | = f$ si $f$ est positive. 

$\trianglerighteq$ La quatrième propriété est évidente si on choisit une subdivision associée à $f$ contenant $c ,$ ce qui est toujours possible. 

['." Pour vérifier la cinquième propriété, il sufit de considérer pour la fonction $\alpha f + \beta g$ , la subdivision obtenue par réunion de deux subdivisions de $[ a , b ]$ adaptées aux fonctions $f$ et $g$ 

['." On obtient alors la troisième propriété en appliquant la deuxième propriété à la fonction $g - f$ □ 

## 18.2 Intégrale de Riemann

Nous allons étendre la notion d'intégrale à une classe de fonctions beaucoup plus générale que celle des fonctions en escalier. Cette extension sera guidée par le souci de conserver avec ces nouvelles fonctions les propriétés de l 'intégrale pour les fonctions en escalier énoncées à la proposition 18. 1 . 

## 18.2.1 Définition

```txt
DÉFINITION 18.4 Une application f définie sur [a, b] est dite intégrable au sens de Riemann (ou encore Riemann-intégrable ou plus simplement intégrable) si pour tout réel ε strictement positif, il existe deux fonctions φε et ψε en escalier sur [a, b] telles que
1. φε ≤ f ≤ ψε;
2. ∫ₐᵇ(ψε - φε) < ε.
On note RI([a, b], R) l'ensemble des fonctions intégrables au sens de Riemann sur [a, b]. 
```

## Remarques

1 . Puisque les fonctions en escalier sont bornées, il résulte de la définition 18.4, qu'une application intégrable sur $[ a , b ]$ est nécessairement bornée sur $[ a , b ]$ 

2 . L 'ensemble $\mathcal { R T } ( [ a , b ] , \mathbb { R } )$ est un sous espace vectoriel de l'espace vectoriel $\textstyle A ( [ a , b ] , \mathbb { R } )$ des applications définies sur $[ a , b ]$ 

Interprétation On se fixe une valeur strictement positive pour E. On peut trouver deux fonctions $\phi _ { \varepsilon } , \psi _ { \varepsilon }$ en escalier sur $[ a , b ]$ qui encadrent $f$ sur $[ a , b ]$ et telles que la diférence de leurs intégrales sur $[ a , b ]$ (l'aire de la surface grisée sur la figure 4) soit plus petite que E:. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/f6dd8f9ebce19c5402e39a26be39c52265a58a2c791b36595d2b9d2e99165dc9.jpg)



Fig. 4 Exemple de deux fonctions en escaliers telles que $\phi _ { \varepsilon } \leqslant f \leqslant \psi _ { \varepsilon }$


Intuitivement, pour définir l 'intégrale sur $[ a , b ]$ d'une fonction Riemann-intégrable on a envie de considérer, pour E très petit , les fonctions en escalier $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ (elles encadrent f de très près si E est choisi très petit) et de dire que l'intégrale sur $[ a , b ]$ de $f$ est 

$$
\frac {1}{2} \left(\int_ {a} ^ {b} \psi_ {\varepsilon} + \int_ {a} ^ {b} \phi_ {\varepsilon}\right).
$$

Comme nous allons le voir, il est possible de construire de manière rigoureus<sup>e</sup> l'intégrale sur $[ a , b ]$ de f à partir de cette idée. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/33cf244102402088888bbc10d002b778b124deffa7bf8214b6d430a27e53e3f0.jpg)



Fig. 5 Illustration du principe de la construction de l'intégrale de Riemann.


## Construction de l'intégrale de Riemann

['. Soit f une fonction Riemann-intégrable sur $[ a , b ]$ . On considère l'ensemble $E _ { - } ( f )$ des fonctions en escalier qui minorent f sur $[ a , b ]$ et l'ensemble $E _ { + } ( f )$ des fonctions en escalier qui majorent f sur $[ a , b ]$ , voir la figure 5 , i.e. 

$$
E _ {-} (f) = \left\{\phi \in \mathcal {E} ([ a, b ], \mathbb {R}) \mid \phi \leqslant f \right\} \quad \text { et } \quad E _ {+} (f) = \left\{\psi \in \mathcal {E} ([ a, b ], \mathbb {R}) \mid f \leqslant \psi \right\}.
$$

On définit aussi les ensembles, 

$$
A _ {-} (f) = \left\{\int_ {a} ^ {b} \phi \mid \phi \in E _ {-} (f) \right\} \quad \text { et } \quad A _ {+} (f) = \left\{\int_ {a} ^ {b} \psi \mid \psi \in E _ {+} (f) \right\}.
$$

Puisque $f$ est Riemann-intégrable sur $[ a , b ]$ , pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ il existe deux fonctions $\phi _ { \varepsilon } , \psi _ { \varepsilon }$ en escalier sur $[ a , b ]$ telles que 

$$
\phi_ {\varepsilon} \leqslant f \leqslant \psi_ {\varepsilon} \quad \text { et } \quad \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .
$$

Première conséquence les ensembles $A _ { - } ( f )$ et $A _ { + } ( f )$ sont non vides (par exemple en prenant $\varepsilon = 1$ , on établit que $\phi _ { 1 } \in E _ { - } ( f )$ et que $\psi _ { 1 } \in E _ { + } ( f ) )$ 

Deuxième conséquence soit u un élément de $A _ { - } ( f )$ et v un élément de $A _ { + } ( f )$ 

- il existe $\phi \in E _ { - } ( f )$ tel que $\begin{array} { r } { u = \int _ { a } ^ { b } \phi } \end{array}$ ; 

- et il existe $\psi \in E _ { + } ( f )$ tel que $\begin{array} { r } { v = \int _ { a } ^ { b } \psi . } \end{array}$ 

Puisque $\phi \leqslant f \leqslant \psi ,$ la troisième assertion de la proposition 18. 1 indique que $u \leqslant v$ . Cela signifie que l'ensemble $A _ { - } ( f )$ est majoré par tout élément de $A _ { + } ( f )$ et l'ensemble $A _ { + } ( f )$ est minoré par tout élément de $A _ { - } ( f )$ . D ' après la proposition 3.2, page 1 0 1 , l'ensemble $A _ { - } ( f )$ admet une borne supérieure $I _ { - } ( f )$ et l 'ensemble $A _ { + } ( f )$ admet une borne inférieure $I _ { + } ( f )$ . De plus, 

$$
I _ {-} (f) \leqslant I _ {+} (f).
$$

Troisième conséquence : pour $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , définissons $\begin{array} { r } { u _ { \varepsilon } = \int _ { a } ^ { b } \phi _ { \varepsilon } } \end{array}$ et $\begin{array} { r } { v _ { \epsilon } = \int _ { a } ^ { b } \psi _ { \epsilon } } \end{array}$ On a $u _ { \epsilon } \in A _ { - } ( f ) , v _ { \epsilon } \in A _ { + } ( f )$ et 

$$
v _ {\varepsilon} - u _ {\varepsilon} = \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) \leqslant \varepsilon .
$$

$$
u _ {\varepsilon} \leqslant I _ {-} (f) \leqslant I _ {+} (f) \leqslant v _ {\varepsilon}.
$$

On en déduit que pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ 

$$
0 \leqslant I _ {+} (f) - I _ {-} (f) \leqslant v _ {\varepsilon} - u _ {\varepsilon} \leqslant \varepsilon
$$

ce qui implique, voir la proposition 3 . 1 2 , page 1 13 , que $I _ { + } ( f ) = I _ { - } ( f )$ 

Conclusion : nous avons démontré que si f est Riemann-intégrable sur $[ a , b ]$ alors l'ensemble $A _ { - } ( f )$ admet une borne supérieure $I _ { - } ( f )$ qui est égale à la borne inférieure $I _ { + } ( f )$ de l'ensemble $A _ { + } ( f )$ 

Réciproquement, considérons maintenant une fonction f bornée telle que $I _ { + } ( f ) = I _ { - } ( f )$ et montrons que cette fonction est intégrable au sens de Riemann sur $[ a , b ]$ . Pour cela, fixons $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ 'f- et montrons qu'il existe deux fonctions $\phi _ { \varepsilon }$ et $\psi _ { \varepsilon }$ en escalier sur $[ a , b ]$ telles que 

$$
\phi_ {\varepsilon} \leqslant f \leqslant \psi_ {\varepsilon} \quad \text { et } \quad \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .
$$

(3) En utilisant la définition de la borne supérieure et de la borne inférieure <3> on établit que pour tout $\delta \in \mathbb { R } _ { + } ^ { \ast }$ 

- il existe $u _ { \delta } \in A _ { - }$ tel que $u _ { \delta } > I _ { - } ( f ) - \delta$ ; 

- et il existe $v _ { \delta } \in A _ { + }$ tel que $\upsilon _ { \delta } < I _ { + } ( f ) + \delta$ 

Les fonctions $\boldsymbol { u } _ { \delta }$ et $\boldsymbol { v } _ { \delta }$ vérifient 

$$
v _ {\delta} - u _ {\delta} <   I _ {+} (f) + \delta - (I _ {-} (f) - \delta) = 2 \delta .
$$

Puisque cette relation est vraie pour tout réel o strictement positif, si l'on prend $\begin{array} { r } { \delta = \frac { 1 } { 2 } \varepsilon . } \end{array}$ , on établit l'existence de $u _ { \epsilon } \in A _ { - }$ (i . e . de $\phi _ { \varepsilon } \in E _ { - } )$ et de $v _ { \epsilon } \in A _ { + }$ (i . e . de $\tilde { \psi _ { \varepsilon } } \in E _ { + } )$ tels que 

$$
v _ {\varepsilon} - u _ {\varepsilon} = \int_ {a} ^ {b} \psi_ {\varepsilon} - \int_ {a} ^ {b} \phi_ {\varepsilon} = \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .
$$

Cela permet de conclure d'après la définition 18.4, que $f$ est Riemann-intégrable sur [a, b]. 

Remarque Dans le cas particulier où $f$ est une application en escalier su $[ a , b ]$ , on a $f \in E _ { - } ( f )$ et $f \in E _ { + } ( f )$ . Par conséquent, l'ensemble $A _ { - } ( f )$ admet pour borne supérieure $\textstyle \int _ { a } ^ { b } f$ (qui est élément maximal) et l 'ensemble $A _ { + } ( f )$ admet pour borne inférieure $\textstyle \int _ { a } ^ { b } f$ (qui est élément minimal) . Ainsi, si $f \in { \mathcal { E } } ( [ a , b ] , \mathbb { R } )$ alors $f$ est Riemann-intégrable et l 'intégrale de cette fonction en escalier satisfait 

$$
\int_ {a} ^ {b} f = I _ {+} (f) = I _ {-} (f).
$$

Notre construction de l'intégrale de Riemann est donc d'une part cohérente avec la définition de l'intégrale d 'une fonction en escalier que nous avons donnée dans la section précédente et d'autre part elle prolonge cette définition 

En résumé, à chaque fonction $f \in \mathcal { A } ( [ a , b ] , \mathbb { R } )$ intégrable au sens de Riemann sur $[ a , b ]$ , on peut associer le réel $I ( f )$ défini par 

$$
I (f) = I _ {-} (f) = I _ {+} (f).
$$

La fonction $I : f \in { \mathcal { A } } ( [ a , b ] , \mathbb { R } ) \mapsto I ( f )$ constitue un prolongement de la fonction 

$$
f \in \mathcal {E} ([ a, b ], \mathbb {R}) \longmapsto \int_ {a} ^ {b} f.
$$

Cela nous permet d'énoncer la définition suivante. 

D ÉFINITION 18.5 Soit f une application intégrable au sens de Riemann sur [a, b]. On appelle intégrale de $f$ sur $[ a , b ]$ le réel $I ( f )$ défini comme la borne supérieure de l'ensemble 

$$
A _ {-} (f) = \left\{\int_ {a} ^ {b} \phi \Big | \phi \in \mathcal {E} ([ a, b ], \mathbb {R}), \phi \leqslant f \right\}
$$

$^ { o u , }$ de manière équivalente, comme la borne inférieure de l 'ensemble 

$$
A _ {+} (f) = \left\{\int_ {a} ^ {b} \psi \Big | \psi \in \mathcal {E} ([ a, b ], \mathbb {R}), \psi \geqslant f \right\}.
$$

On note ce réel $\textstyle \int _ { a } ^ { b } f ( t )$ dt . 

Remarque Dans la notation $\textstyle \int _ { a } ^ { b } f ( t )$ dt, la variable t est une « variable muette» et on peut noter également $\textstyle \int _ { a } ^ { b } f ( \zeta )$ d( l'intégrale de $f$ sur $[ a , b ]$ . Cette notation exprime de manière claire par rapport à quelle variable, dont dépend la fonction $f _ { i }$ ; on intègre. $\mathrm { C } '$ est très utile dans le cas où $f$ dépend de plusieurs paramètres . 

Interprétation graphique Si f est continue sur l'intervalle $[ a , b ]$ , le réel $\textstyle \int _ { a } ^ { b } f ( t )$ les droites d'équations $x = a , x = b ,$ , l'axe des abscisses et la représentation graphique de f (voir la fig. 6). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/7bad2792d7a4722625e3c5926467baa85798826dc0721b8403b2a3ff46e2952d.jpg)



Fig. 6 L'aire algébrique hachurée représente $\textstyle \int _ { a } ^ { b } f ( t )$ dt.


EXERCICE 1 Soient $f : x \in [ 0 , 1 ] \mapsto x ^ { 2 }$ et $\sigma = ( x _ { i } ) _ { i \in \{ 0 , . . . , n \} }$ une subdivision uniforme de l 'intervalle [O, 1]. On considère les fonctions en escalier $\phi _ { n }$ et $\psi _ { n }$ définies sur [O, 1] par 

$$
\forall i \in \{0, \dots , n - 1 \} \quad \forall x \in [ x _ {i}, x _ {i + 1} [ \phi_ {n} (x) = f (x _ {i});
$$

$$
\forall i \in \{0, \dots , n - 1 \} \quad \forall x \in ] x _ {i}, x _ {i + 1} ] \quad \psi_ {n} (x) = f (x _ {i + 1}).
$$

1 - Représenter graphiquement les fonctions $f , \phi _ { n }$ et $\psi _ { n }$ pour $n = 1 0$ 

2 - Calculer, en utilisant la définition de l'intégrale d'une fonction en escalier, 

$$
I _ {n} = \int_ {0} ^ {1} \phi_ {n} (x) \mathrm{d} x \quad \text {et} \quad J _ {n} = \int_ {0} ^ {1} \psi_ {n} (x) \mathrm{d} x.
$$

3 - En déduire que $f$ est Riemann-intégrable sur [O, 1] et donner la valeur de l 'intégrale de Riemann $\textstyle \int _ { 0 } ^ { 1 } f ( x )$ dx. 

## Remarques

1. Par convention, si $b < a$ et si f est Riemann-intégrable sur $[ b , a ]$ alors on pose $\textstyle \int _ { a } ^ { b } f ( t ) \mathrm { d } t = - \int _ { b } ^ { a } f ( t )$ dt . 

2 . On convient également que si a = b alors $\textstyle \int _ { a } ^ { b } f ( t ) \ d t = 0$ 

## 18.2.2 Principaux exemples de fonctions Riemann-intégrables

Un point important dans l'étude de l'intégrale de Riemann consiste à déterminer des critères , simples à vérifier , permettant d 'établir qu 'une fonction es Riemann-intégrable. Il est en efet malaisé d 'utiliser la définition 18.4 pour s'assurer qu'une fonction donnée est Riemann-intégrable. Un certain nombre de critères sont donnés dans ce paragraphe, dont le plus important est le suivant. 

PROPOSITION 18.2 Toute application continue $s u r \ [ a , b ]$ est intégrable au sens de Riemann sur $[ a , b ]$ 

Démonstration Considérons une application $f$ continue sur l'intervalle fermé $[ a , b ]$ $f$ continue sur $[ a , b ]$ , autrement dit 

$$
\forall \mu \in \mathbb {R} _ {+} ^ {*} \exists \eta \in \mathbb {R} _ {+} ^ {*} \forall (x, x ^ {\prime}) \in [ a, b ] ^ {2} \left(| x - x ^ {\prime} | \leqslant \eta \implies | f (x) - f (x ^ {\prime}) | \leqslant \mu\right).\tag{1}
$$

D'après la définition $^ { 1 8 . 4 , }$ pour montrer que $f$ est intégrable au sens de Riemann sur $[ a , b ]$ , nous devons montrer que pour tout réel $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe deux fonctions $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ en escalier sur $[ a , b ]$ telles que 

$$
\phi_ {\varepsilon} \leqslant f \leqslant \psi_ {\varepsilon} \quad \text {et} \quad \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .
$$

Considérons un réel $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ et un réel $\mu _ { \varepsilon }$ vérifiant $\begin{array} { r } { 0 < \mu _ { \varepsilon } < \frac { \varepsilon } { 2 ( b - a ) } } \end{array}$ Soit $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ une subdivision uniforme de l'intervalle $[ a , b ]$ de pas h tel que $h \leqslant \eta$ où le réel est défini par la relation (1) et la donnée de $\mu _ { \varepsilon }$ . Soient $\phi _ { \varepsilon }$ et $\psi _ { \varepsilon }$ les fonctions en escalier sur $[ a , b ]$ définies par 

1. <PE(x) = f(xi) - µE pour tout $x \in [ x _ { i } , x _ { i + 1 } [$ ; 

2 . $\psi _ { \varepsilon } ( x ) = f ( x _ { i } ) + \mu _ { \varepsilon }$ pour tout $x \in [ x _ { i } , x _ { i + 1 } [$ ; 

3 . $\phi _ { \varepsilon } ( b ) = \psi _ { \varepsilon } ( b ) = f ( b )$ 

Puisque pour tout $x \in [ x _ { i } , x _ { i + 1 } [$ on a $0 \leqslant | x - x _ { i } | \leqslant h \leqslant \eta ,$ , on déduit de (1) que $| f ( x ) - f ( x _ { i } ) | \leqslant \mu _ { \varepsilon }$ , autrement dit que 

$$
\underbrace {f (x _ {i}) - \mu_ {\varepsilon}} _ {= \phi_ {\varepsilon} (x)} \leqslant f (x) \leqslant \underbrace {f (x _ {i}) + \mu_ {\varepsilon}} _ {= \psi_ {\varepsilon} (x)}.
$$

On a ainsi $\phi _ { \epsilon } \leqslant f \leqslant \psi _ { \epsilon }$ sur $[ x _ { i } , x _ { i + 1 } [$ pour tout $i \in \{ 0 , \ldots , n - 1 \}$ autrement dit sur $[ a , b ]$ . Par ailleurs , 

$$
\begin{array}{r l r} & & {\int_ {a} ^ {b} \big (\psi_ {\varepsilon} - \phi_ {\varepsilon} \big) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \big (\psi_ {\varepsilon} - \phi_ {\varepsilon} \big) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} 2 \mu_ {\varepsilon}} \\ & & {= 2 \mu_ {\varepsilon} n h = 2 \mu_ {\varepsilon} (b - a) <   \varepsilon .} \end{array}
$$

On en conclut que l'application f est Riemann-intégrable sur l'intervalle $[ a , b ]$ . 

D ÉFINITION 18.6 On dit qu'une application f définie sur $[ a , b ]$ est conti<sub>nue</sub> par morceaux sur $[ a , b ]$ s'il existe une subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l'intervalle $[ a , b ]$ t<:lle que pour tout $i \in \{ 0 , \ldots , n - 1 \}$ l'application f est continue sur l'intervalle $\left| x _ { i } , x _ { i + 1 } \right|$ $x _ { i }$ gauche en $x _ { i + 1 }$ 

On admet le résultat suivant qui en un certain sens est un peu plus général que celui énoncé à la proposition 18.2 et qui pourrait être démontré selon le même principe en considérant les diférents intervalles $\left| x _ { i } , x _ { i + 1 } \right|$ de la subdivision sur lesquels f est continue. 

PROPOSITION 18.3 Toute application continue par morceaux sur $[ a , b ]$ est intégrable au sens de Riemann sur $[ a , b ]$ 

EXERCICE 2 Montrer que toute application monotone sur $[ a , b ]$ est inté- grable au sens de Riemann sur $[ a , b ]$ (on s'inspirera de la démonstration de la proposition 18.2). 

Remarque Même si l'ensemble des fonctions Riemann-intégrables semble vaste et inclut les fonctions habituellement manipulées, il ne faut pas pour autant croire que toute fonction est intégrable au sens de Riemann. Ainsi l'ap plication $f$ définie sur [a, b] par 

$$
f (x) = \left\{ \begin{array}{l l} 0 & \quad \text { si } x \text { est   rationnel } \\ 1 & \quad \text { si } x \text { est   irrationnel } \end{array} \right.
$$

n'est pas Riemann-intégrable. Pour l'établir raisonnons par l'absurde. Suppo sons que $f$ est intégrable au sens de Riemann ; dans ce cas, d'après la définition 18. 4, pour tout réel $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ il existe deux fonctions $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ en escalier sur $[ a , b ]$ telles que 

$$
\forall x \in [ a, b ] \quad \phi_ {\varepsilon} (x) \leqslant f (x) \leqslant \psi_ {\varepsilon} (x) \qquad \text {et} \qquad \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .\tag{2}
$$

Prenons $\varepsilon = b - a$ et considérons une subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ adaptée aux fonctions en escalier $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ . Comme Q et IR \ Q sont des ensembles <sup>(�</sup> denses dans IR, pour tout $i \in \{ 0 , \ldots , n - 1 \}$ on peut trouver un nom b re rationnel $t _ { 1 }$ dans l 'intervalle $\left] x _ { i } , x _ { i + 1 } \right[$ et un nombre irrationnel $t _ { 2 }$ dans l'intervalle $] x _ { i } , x _ { i + 1 }$ Compte tenu des conditions données en (2) et du fait que $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ sont constantes sur chaque sous-intervalle de la subdivision $\sigma ,$ , pour tout $i \in \left\{ 0 , \ldots , n - 1 \right\}$ , on a 

$$
\begin{array}{l l} \forall x \in ] x _ {i}, x _ {i + 1} [ & \phi_ {\varepsilon} (x) = \phi_ {\varepsilon} (t _ {1}) \leqslant f (t _ {1}) = 0 \\ \forall x \in ] x _ {i}, x _ {i + 1} [ & 1 = f (t _ {2}) \leqslant \psi_ {\varepsilon} (t _ {2}) = \psi_ {\varepsilon} (x). \end{array}
$$

on a donc $\phi _ { \epsilon } ( x ) \leqslant 0$ et $\psi _ { \varepsilon } ( x ) \geqslant 1$ et par conséquent $\psi _ { \epsilon } - \phi _ { \epsilon } \geqslant 1$ pour tout $x \in ] x _ { i } , x _ { i + 1 } [ .$ . Cela implique que 

$$
\int_ {a} ^ {b} \left(\psi_ {\varepsilon} - \phi_ {\varepsilon}\right) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \left(\psi_ {\varepsilon} - \phi_ {\varepsilon}\right) \geqslant \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} 1 = b - a = \varepsilon .
$$

Cette propriété est en contradiction avec l'hypothèse que l'application $f$ est Riemann-intégrable sur $[ a , b ]$ et la relation (2) . L ' application $f \ \mathrm { n ` e s t }$ donc pas intégrable au sens de Riemann. 

## 18.2.3 Propriétés de l'intégrale de Riemann

Les propriétés énoncées dans la proposition suivante sont admises . Elles s 'obtiennent à partir des propriétés de l'intégrale des fonctions en escalier données à la proposition 18.1 et de la définition de la Riemann-intégrabilité. 

PROPOSITION 18.4 Soient f et g deux fonctions Riemann-intégrables sur l'intervalle [a, b].
1. $\left|\int_{a}^{b}f(t)\,\mathrm{d}t\right| \leqslant \int_{a}^{b}|f(t)|\,\mathrm{d}t.$ 2. Si f est positive alors $\int_{a}^{b}f(t)\,\mathrm{d}t \geqslant 0.$ 3. Si f $\leqslant g$ alors $\int_{a}^{b}f(t)\,\mathrm{d}t \leqslant \int_{a}^{b}g(t)\,\mathrm{d}t.$ 4. Pour tout réel c ∈ ]a, b[ la fonction f est Riemann-intégrable sur [a, c] et sur [c, b]; de plus, $\int_{a}^{b}f(t)\,\mathrm{d}t = \int_{a}^{c}f(t)\,\mathrm{d}t + \int_{c}^{b}f(t)\,\mathrm{d}t \quad (\text{relation de Chasles})$ .
5. Pour tout $(\alpha, \beta) \in \mathbb{R}^2$ la fonction $\alpha f + \beta g$ est Riemann-intégrable sur [a, b] et $\int_{a}^{b}(\alpha f + \beta g)(t)\,\mathrm{d}t = \alpha \int_{a}^{b}f(t)\,\mathrm{d}t + \beta \int_{a}^{b}g(t)\,\mathrm{d}t.$ 

<sub>CHASLES,</sub> Michel (1793, Epernon - 1880, Paris) . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/49f34d67fbf2502fe1ee772075864b0a32b33220bab152a8c53bf82312a89768.jpg)


Après des études secondaires brillantes, Chasles, baptisé Floréal par ses parents, entra à !'École polytechnique en 1812. Ses travaux mathématiques ont porté sur la géomé- trie projective et dès 1827 il acquit une réputation de grand mathématicien et de grand historien des mathématiques. Le principal de son œuvre a été publié dans son Traité de technique en 1841, il fut en 1873 le premier président de la resté célèbre pour avoir été la victime d'un faussaire qui lu a vendu très cher des correspondances prétendument origi nales de savants célèbres. 

PROPOSITION 18.5 Soit $f$ une application continue sur [a, b] et à valeurs positives. On a 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = 0 \qquad \Longleftrightarrow \qquad f = 0.
$$

Démonstration � Montrons que si $f$ est l'application nulle alors son intégrale sur $[ a , b ]$ vaut O. La fonction nulle est une fonction en escalier sur $[ a , b ]$ et $\sigma = \{ a , b \}$ est une subdivision de $[ a , b ]$ adaptée. D'après la définition 18.3, on a $\begin{array} { r } { \int _ { a } ^ { b } f ( t ) \mathrm { d } t = ( b - a ) \times 0 = 0 . } \end{array}$ 

<sub>�</sub> Pour montrer que la réciproque est vraie, utilisons un raisonnement par contraposée. Supposons que f n'est pas l'application nulle, $\mathrm { c ^ { \prime } e s t { - } a { - } d i r e ^ { ( 1 0 ) } }$ qu 'il existe $x _ { 0 } \in \left] a , b \right[$ tel que $f ( x _ { 0 } ) \neq 0$ et montrons que dans ce cas $\textstyle { \int _ { a } ^ { b } f ( t ) \ d t \neq 0 }$ Puisque $f$ est continue sur [a, b] , d'après la proposition 13. 16, page 620, il existe un voisinage de $x _ { 0 }$ sur lequel $f$ ne s'annule pas. Autrement dit , on peut trouver deux réels $\alpha$ et $\beta$ dans $\textstyle \left| a , b \right|$ avec $\alpha < x _ { 0 } < \beta$ tels que 

$$
\forall x \in [ \alpha , \beta ] \quad f (x) \neq 0.
$$

Puisque par hypothèse $f$ est positive, elle est strictement positive sur l'intervalle $[ \alpha , \beta ]$ ; cela implique que 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in [ \alpha , \beta ] \quad f (x) \geqslant \eta .
$$

En utilisant la proposition 18.4, on en déduit que 

$$
\begin{array}{c} \int_ {a} ^ {b} f (t) \mathrm{d} t = \underbrace {\int_ {a} ^ {\alpha} f (t) \mathrm{d} t} _ {\geqslant 0} + \int_ {\alpha} ^ {\beta} f (t) \mathrm{d} t + \underbrace {\int_ {\beta} ^ {b} f (t) \mathrm{d} t} _ {\geqslant 0} \\ \geqslant \int_ {\alpha} ^ {\beta} f (t) \mathrm{d} t \geqslant \int_ {\alpha} ^ {\beta} \eta \mathrm{d} t = \eta (\beta - \alpha) > 0. \end{array}
$$

On a donc bien $\textstyle \int _ { a } ^ { b } f ( t )$ dt $\neq 0$ ce qui achève la preuve. 

## Remarques

1. L'hypothèse $\ll f$ est positive sur $[ a , b ] \gg$ est indispensable. Par exemple, toute application impaire a une intégrale qui est nulle sur un intervalle de centre O. De même, l'hypothèse $\ll f$ est continue sur $[ a , b ] \gg$ est indispensable. Par exemple, l'application $f$ définie sur $[ - 1 , 1 ]$ par $f ( 0 ) = 1$ et $f ( x ) = 0$ pour tout $x \neq 0$ est une application positive sur $[ - 1 , 1 ]$ , non nulle qui a une intégrale $\textstyle \int _ { - 1 } ^ { 1 } f$ qui est nulle . 

2. On a un résultat analogue à celui énoncé à la proposition 18.5 dans le cas où f est une application à valeurs négatives. 

3. Si f et g sont Riemann-intégrables sur $[ a , b ]$ et si leurs valeurs ne difèrent qu'en un nombre fini de points, leurs intégrales sont égales. En efet la diférence $f - g$ est une fonction en escalier, nulle sauf en un nombre fini de points. Par conséquent son intégrale est nulle. Par contre 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = \int_ {a} ^ {b} g (t) \mathrm{d} t \quad \text {n'implique pas} \quad f = g.
$$

Par exemple $\begin{array} { r } { \int _ { 0 } ^ { \frac { \pi } { 2 } } \cos ( t ) \mathrm { d } t = \int _ { 0 } ^ { \frac { \pi } { 2 } } \sin ( t ) } \end{array}$ dt bien que les fonctions sinus e t cosinus ne soient pas égales sur $[ 0 , \frac { \pi } { 2 } ]$ 

On montre que si $f$ et g sont deux fonctions Riemann-intégrables sur un intervalle $[ a , b ]$ alors leur produit $f \times g$ est également Riemann-intégrable sur $[ a , b ]$ Bien entendu, comme on s'en convaincra aisément par un contre-exemple, l'intégrale sur $[ a , b ]$ du produit $f \times g \mathrm { \ n } ^ { \prime } \mathrm { e s t }$ pas ${ \mathsf { e g a l e } } ^ { ( 1 { \bar { 1 } } ) }$ au produit es intégrales sur $[ a , b ]$ de f et de g. On a toutefois l'inégalité suivante. 

PROPOSITION 18.6 (Inégalité de Cauchy-Schwarz) Soient f et g deux fonctions Riemann-intégrables sur $[ a , b ]$ . Le produit $f \times g$ est une fonction Riema,nn-intégrable sur $[ a , b ]$ et 

$$
\left(\int_ {a} ^ {b} f (t) \times g (t) \mathrm{d} t\right) ^ {2} \leqslant \left(\int_ {a} ^ {b} (f (t)) ^ {2} \mathrm{d} t\right) \times \left(\int_ {a} ^ {b} (g (t)) ^ {2} \mathrm{d} t\right).
$$

Démonstration Considérons l'application $T$ définie sur � $\mathrm { p a r } ^ { ( 1 2 ) }$ 

$$
T (\lambda) = \int_ {a} ^ {b} \left(\lambda f (t) + g (t)\right) ^ {2} \mathrm{d} t.
$$

D 'après la seconde assertion de la proposition 18.4, l'application $T$ est positive sur <sub>R</sub> D 'autre part pour tout $\lambda \in \mathbb { R }$ 

$$
T (\lambda) = \lambda^ {2} \underbrace {\int_ {a} ^ {b} (f (t)) ^ {2} \mathrm{d} t} _ {A} + 2 \lambda \underbrace {\int_ {a} ^ {b} f (t) g (t) \mathrm{d} t} _ {B} + \underbrace {\int_ {a} ^ {b} (g (t)) ^ {2} \mathrm{d} t} _ {C}.
$$

Si $A \neq 0$ alors l'application $_ { T }$ est donc une fonction polynomiale du second degré. Puisqu'elle est positive sur � elle ne peut avoir qu'une racine double ou deux racines complexes. Son discriminant $\Delta = 4 B ^ { 2 } - 4 A C$ est donc négatif ou nul . Cela implique que 

$$
B ^ {2} - A C = \left(\int_ {a} ^ {b} f (t) \times g (t) \mathrm{d} t\right) ^ {2} - \left(\int_ {a} ^ {b} (f (t)) ^ {2} \mathrm{d} t\right) \times \left(\int_ {a} ^ {b} (g (t)) ^ {2} \mathrm{d} t\right) \leqslant 0.
$$

Si $A = 0$ alors pour tout $\lambda \in \mathbb { R }$ on a $\begin{array} { r } { T ( \lambda ) = 2 \lambda B + C \geqslant 0 . } \end{array}$ . Cette relation ne peut être satisfaite que si $B = 0$ . L'inégalité de Cauchy-Schwarz se réduit dans ce cas $\dot { \mathsf { a } } _ { } 0 = 0$ D 

## 18.3 Intégrales indéfinies et primitives

## 18.3.1 Intégrales indéfinies

Soit f une fonction Riemann-intégrable sur $[ a , b ]$ . Pour tout $x \in [ a , b ]$ , la fonction $f$ est Riemann-intégrable sur $[ a , x ]$ et l'application 

$$
F: x \in [ a, b ] \longmapsto \int_ {a} ^ {x} f (t) \mathrm{d} t
$$

est appelée intégrale indéfinie de $f$ sur $[ a , b ]$ . D 'après la relation de Chasles, pour tout $( x _ { 1 } , \bar { x _ { 2 } } ) \in [ a , b ] ^ { 2 }$ , on a 

$$
\begin{array}{r l} F (x _ {2}) - F (x _ {1}) & = \int_ {a} ^ {x _ {2}} f (t) \mathrm{d} t - \int_ {a} ^ {x _ {1}} f (t) \mathrm{d} t \\ & = \int_ {a} ^ {x _ {1}} f (t) \mathrm{d} t + \int_ {x _ {1}} ^ {x _ {2}} f (t) \mathrm{d} t - \int_ {a} ^ {x _ {1}} f (t) \mathrm{d} t = \int_ {x _ {1}} ^ {x _ {2}} f (t) \mathrm{d} t. \end{array}\tag{3}
$$

PROPOSITION 18. 7 Soit f une fonction Riemann-intégrable sur $[ a , b ] . { \cal L } ^ { \prime } i n -$ tégrale indéfinie sur $[ a , b ]$ de f est une application continue sur $[ a , b ]$ 

Démonstration La fonction f étant Riemann-intégrable sur $[ a , b ]$ , elle est bor-${ \mathrm { n e e } } ^ { ( 1 3 ) }$ sur $[ a , b ]$ ; notons $\begin{array} { r } { M = \operatorname* { s u p } _ { x \in [ a , b ] } | f ( x ) | } \end{array}$ . Pour montrer que $F$ est contmue sur $| a , b [ ,$ , montrons que pour tout ${ \dot { x } } _ { 0 } \in ] a , b [$ on a $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } F ( x ) = F ( x _ { 0 } ) } \end{array}$ . Soit $x _ { 0 } \in \left| a , b \right|$ ; pour tout $x \in \left] a , b \right[$ avec $x < x _ { 0 }$ , en utilisant la proposition 18.4 on obtient 

$$
| F (x) - F (x _ {0}) | = \left| \int_ {x} ^ {x _ {0}} f (t) \mathrm{d} t \right| \leqslant \int_ {x} ^ {x _ {0}} | f (t) | \mathrm{d} t \leqslant (x _ {0} - x) M.\tag{4}
$$

Le théorème d'encadrement c<sup>14</sup>J permet d 'en déduire que 

$$
\lim _ {x \to x _ {0} ^ {-}} | F (x _ {0}) - F (x) | = 0.
$$

Pour $x \in \left] a , b \right[$ avec $x > x _ { 0 }$ , un calcul analogue où les bornes d 'intégration sont inversées, permet d'établir que $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } ^ { + } } | F ( x _ { 0 } ) - F ( x ) | = 0 } \end{array}$ . On en conclut que (l5) $\begin{array} { r } { \operatorname* { l i m } _ { x  x _ { 0 } } | F ( x _ { 0 } ) - F ( x ) | = 0 , } \end{array}$ l' , ce qm 1mp 1que que (l6) 

$$
\lim _ {x \to x _ {0}} F (x) = F (x _ {0}).
$$

Par ailleurs , la relation (4) qui reste valable pour $x _ { 0 } = b$ permet d'établir que $\begin{array} { r } { \operatorname* { l i m } _ { x  b ^ { - } } F ( x ) = F ( b ) } \end{array}$ et donc que $F$ est continue à gauche en b. De même, on établit que $\begin{array} { r } { \operatorname* { l i m } _ { x \to a ^ { + } } F ( x ) = F ( a ) } \end{array}$ et donc que $F$ est continue à droite en a. On en conclut que $F$ est continue sur $[ a , b ]$ □ 

PROPOSITION 18 8 (Dérivabilité de l'intégrale indéfinie) Soit f une fonction Riemann-intégrable sur $[ a , b ]$ . Si f est continue en $x _ { 0 } \in \left| a , b \right|$ alors son intégrale indéfinie $F$ sur $[ a , b ]$ est dérivable en $x _ { 0 }$ et admet pour dérivée $F ^ { \prime } ( x _ { 0 } ) = f ( x _ { 0 } )$ 

Démonstration Pour montrer que $F$ est dérivable en $x _ { 0 }$ de dérivée $f ( x _ { 0 } )$ montrons ${ \mathsf { q u e } } ^ { ( 1 7 ) }$ le taux d'accroissement $\begin{array} { r } { \Delta _ { x _ { 0 } } ( h ) = \frac { 1 } { h } \left( F ( x _ { 0 } + h ) - F ( x _ { 0 } ) \right) } \end{array}$ a pour limite $f ( x _ { 0 } )$ lorsque h tend vers O. Il s'agit pour cela de montrer que 18 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall h \in \mathbb {R} ^ {*} \quad \big (| h | \leqslant \eta \implies \big | \Delta_ {x _ {0}} (h) - f (x _ {0}) \big | \leqslant \varepsilon \big).
$$

Soit $h$ un réel strictement positif tel que $[ x _ { 0 } , x _ { 0 } + h ] \subset [ a , b ]$ ; en utilisant la relation (3) p . 902, on obtient 

$$
\Delta_ {x _ {0}} (h) = \frac {F (x _ {0} + h) - F (x _ {0})}{h} = \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} f (t) \mathrm{d} t.
$$

Par ailleurs, l'intégrale d'une fonction constante sur un intervalle donné étant $\mathsf { \bar { e } g a l e } ^ { ( 1 9 ) }$ au produit de la valeur de la constante par la longueur de cet intervale on a 

$$
f (x _ {0}) = \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} f (x _ {0}) \mathrm{d} t.
$$

Les propriétés de l 'intégrale énoncées à la proposition 18.4, permettent en uti lisant les deux relations précédentes , d 'écrire 

$$
\left| \Delta_ {x _ {0}} (h) - f (x _ {0}) \right| = \frac {1}{h} \left| \int_ {x _ {0}} ^ {x _ {0} + h} \left(f (t) - f (x _ {0})\right) \mathrm{d} t \right| \leqslant \frac {1}{h} \int_ {x _ {0}} ^ {x _ {0} + h} | f (t) - f (x _ {0}) | \mathrm{d} t.
$$

Un calcul analogue peut être mené dans le cas où h est un réel strictement négatif. Il conduit à l 'inégalité 

$$
| \Delta_ {x _ {0}} (h) - f (x _ {0}) | \leqslant \frac {1}{| h |} \int_ {x _ {0} + h} ^ {x _ {0}} | f (t) - f (x _ {0}) | \mathrm{d} t = \frac {1}{| h |} \int_ {x _ {0} - | h |} ^ {x _ {0}} | f (t) - f (x _ {0}) |
$$

Soit $\varepsilon$ un réel strictement positif fixé ; d'après la définition 13.4, page 616, puisque $f$ est continue en $x _ { 0 } \in [ a , b ]$ , il existe $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que 

$$
\forall x \in [ a, b ] \quad \big (| x - x _ {0} | \leqslant \eta \implies | f (x) - f (x _ {0}) | \leqslant \varepsilon \big).
$$

Supposons que le réel h soit tel que $| h | \leqslant \eta$ . Pour tout t dans l 'intervalle d'extrémité $\scriptstyle x _ { 0 }$ et $x _ { 0 } + h .$ , on a $| t - x _ { 0 } | \leqslant | h | \leqslant \eta$ et par conséquent $| f ( t ) - f ( x _ { 0 } ) | \leqslant \varepsilon .$ On en déduit que 

$$
| \Delta_ {x _ {0}} (h) - f (x _ {0}) | \leqslant \left\{ \begin{array}{l l} \frac {1}{h} \int_ {.} ^ {x _ {0} + h} \varepsilon \mathrm{d} t = \varepsilon & \text {si} h > 0 \\ \frac {1}{| h |} \int_ {x _ {0} - | h |} ^ {x _ {0}} \varepsilon \mathrm{d} t = \varepsilon & \text {si} h <   0 \end{array} \right.
$$

On en conclut que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall h \in \mathbb {R} ^ {*} \quad \left(| h | \leqslant \eta \implies \left| \Delta_ {x _ {0}} (h) - f (x _ {0}) \right| \leqslant \varepsilon\right)
$$

ce qui achève la preuve. 

## Remarques

1 . L'application f étant par hypothèse continue à droite en a (resp. à gauche en b) , la démonstration de la proposition 18.8 indique aussi que l 'intégrale 

2 . O n peut montrer que si $x _ { 0 } \in \left| a , b \right[$ est un point de discontinuité de première $f$ $F$ $f$ $[ a , b ]$ admet une dérivée à gauche $F _ { g } ^ { \prime } ( x _ { 0 } )$ et une dérivée à droite $F _ { d } ^ { \prime } ( x _ { 0 } )$ en xo avec $F _ { g } ^ { \prime } ( x _ { 0 } ) = \mathrm { l i m } _ { x  x _ { 0 } ^ { - } } f ( x )$ et $\begin{array} { r } { F _ { d } ^ { \prime } ( x _ { 0 } ) = \operatorname* { l i m } _ { x  x _ { 0 } ^ { + } } f ( x ) } \end{array}$ 

COROLLAIRE 18.1 Si f est une application continue sur $[ a , b ]$ alors son inté grale indéfinie $F$ sur $[ a , b ]$ est une application de classe $\mathcal { C } ^ { 1 }$ sur $[ a , b ]$ et $F ^ { \prime } = f$ 

Remarque Étant donnés une application $f$ continue sur $[ a , b ]$ et u n réel $x _ { 0 }$ appartenant à $[ a , b ]$ , il résulte du corollaire 18.l que l'application G définie pour $x \in [ a , b ]$ par 

$$
G (x) = \int_ {x _ {0}} ^ {x} f (t) \mathrm{d} t = F (x) - F (x _ {0})
$$

où $F$ désigne l'intégrale indéfinie de $f$ sur $[ a , b ]$ , est une application de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ a , b ]$ dont la dérivée est $f .$ 

Dans l a pratique, i l arrive que l'on soit amené à considérer des fonctions d'une variable x définies par des intégrales dont les bornes varient en fonction de x. La proposition suivante précise les propriétés de telles fonctions. 

PROPOSITION 18.9 (Intégrale fonction des bornes)
Soient f une application continue sur un intervalle J et u et v deux applications de classe $C^{1}$ sur un intervalle ouvert I tel que $u(I) \subset J$ et $v(I) \subset J$ . L'application $\Phi: x \in I \longmapsto \int_{u(x)}^{v(x)} f(t) \, dt$ est de classe $C^{1}$ sur I et pour tout $x \in I$ , on a $\Phi'(x) = f(v(x)) \times v'(x) - f(u(x)) \times u'(x).$ 

Démonstration Puisque $f$ est continue sur J et que $u ( I ) \subset J$ et $v ( I ) \subset J ,$ pour tout $x \in I$ , l'application $f$ est continue sur l 'intervalle fermé et borné d'extrémités $u ( x )$ et $ { \boldsymbol { v } } (  { \boldsymbol { { x } } } )$ . D ' après la proposition 1 8 . 2 , l'application $f$ est Riemannintégrable sur cet intervalle. On en conclut que le réel $\Phi ( x )$ est bien défini pou tout $x \in I$ 

Soit $a \in J$ ; pour tout $x \in I$ on a 

$$
\Phi (x) = \int_ {a} ^ {v (x)} f (t) \mathrm{d} t - \int_ {a} ^ {v (x)} f (t) \mathrm{d} t = G (v (x)) - G (u (x))\tag{5}
$$

où $G$ est l'application $\textstyle y \in J \mapsto \int _ { a } ^ { y } f ( t )$ dt. On remarquera que comme l'intervalle J n 'est supposé ni fermé, ni borné, il n'est pas possible d'avoir recours <sub>à</sub> la proposition 18.8 pour établir que G est dérivable. 

Considérons l'application $\phi _ { 1 } : x \in I \mapsto G ( \upsilon ( x ) )$ et montrons que $\phi _ { 1 }$ est dé- rivable sur I, c'est-à-dire que $\phi _ { 1 }$ est dérivable en xo E I pour tout $x _ { 0 } \in I$ Comme l'intervalle I est ouvert , étant donné $x _ { 0 } \in I _ { : }$ , il existe $\eta \in \mathbb { R } _ { + } ^ { * }$ tel que $[ x _ { 0 } - \eta , x _ { 0 } + \eta ] \subset I$ . Comme v est continue, l 'image de l'intervalle fermé borné $U = \left[ x _ { 0 } - \eta , x _ { 0 } + \eta \right]$ par v est un intervalle $V$ fermé et borné qui contient $y _ { 0 } = f ( x _ { 0 } )$ . Pour tout $x \in U ,$ , on a 

$$
\phi_ {1} (x) = G (v (x)) = \int_ {a} ^ {v (x)} f (t) \mathrm{d} t = \int_ {a} ^ {y _ {0}} f (t) \mathrm{d} t + \int_ {y _ {0}} ^ {v (x)} f (t) \mathrm{d} t = G (y _ {0}) + F (v (x))
$$

où $\textstyle F : y \in V \mapsto \int _ { y _ { 0 } } ^ { y } f ( t )$ dt. Comme $f$ est continue sur J et que $V = v ( U ) \subset$ $v ( I ) \subset J ,$ l'application $f$ est continue sur l'intervalle fermé et borné <sub>V.</sub> D 'après la proposition 1 8 . 8 , $F$ est dérivable sur $V$ et $F ^ { \prime } ( x ) = f ( x )$ pour tout $x \in U$ On a donc 

$$
\forall x \in U \qquad \phi_ {1} ^ {\prime} (x) = \bigl (G (y _ {0}) + F (v (x)) \bigr) ^ {\prime} = v ^ {\prime} (x)   F ^ {\prime} (v (x)) = v ^ {\prime} (x)   f (v (x)).
$$

En particulier, puisque xo appartient à $U ,$ l'application $\phi _ { 1 }$ est dérivable en $x _ { 0 }$ avec $\phi _ { 1 } ^ { \prime } ( x _ { 0 } ) = \upsilon ^ { \prime } ( x _ { 0 } ) f ( \upsilon ( x _ { 0 } ) )$ . Un raisonnement en tout point analogue permet d 'établir que pour tout $x _ { 0 } \in I _ { : }$ , l ' application $\phi _ { 2 } : x \in I \mapsto G ( u ( x ) )$ est dérivable en $x _ { 0 }$ avec $\phi _ { 2 } ^ { \prime } ( x _ { 0 } ) = u ^ { \prime } ( x _ { 0 } ) f ( u ( x _ { 0 } ) )$ . Ainsi , les applications $\phi _ { 1 }$ et $\phi _ { 2 }$ sont dérivables sur I avec pour tout $x \in I$ 

$$
\phi_ {1} ^ {\prime} (x) = v ^ {\prime} (x) f (v (x)) \quad \text { et } \quad \phi_ {2} ^ {\prime} (x) = u ^ {\prime} (x) f (u (x)).
$$

Revenant à l a relation (5) , on en déduit que $\Phi = \phi _ { 1 } - \phi _ { 2 }$ est dérivable sur I avec pour tout $x \in I$ 

$$
\Phi^ {\prime} (x) = \phi_ {1} ^ {\prime} (x) - \phi_ {2} ^ {\prime} (x) = v ^ {\prime} (x) f (v (x)) - u ^ {\prime} (x) f (u (x)).
$$

Enfin, comme u et v sont des application de classe ${ \mathcal { C } } ^ { 1 }$ sur I à valeurs dans J et que $f$ est une application continue sur $J ,$ cette relation permet d'afirmer que $\Phi$ est de classe $\mathcal { C } ^ { 1 }$ sur I. □ 

Exemple Considérons l'application 

$$
\Phi : x \in ] - \frac {1}{2}, + \infty [ \longmapsto \int_ {x} ^ {2 x} \sqrt {1 + t ^ {3}} \mathrm{d} t.
$$

L'application $f : x \in \left| - 1 , + \infty \right| \mapsto { \sqrt { 1 + t ^ { 3 } } }$ est continue et les deux applications $\begin{array} { r } { u : x \in \left| - \frac { 1 } { 2 } , + \infty [ \mapsto \stackrel { \cdot } { x } \in \left] - 1 , + \infty [ \operatorname { e t } v : x \in \right] - \frac { 1 } { 2 } , + \infty [ \mapsto 2 x \in \left] - 1 , + \infty [ \operatorname { e t } v : x \in \right] \right| = - \frac { 1 } { 2 } \cdot \stackrel { \cdot } { x } \in \partial _ { t } \operatorname { d e t } v : x . } \end{array}$ sont de classe $\mathcal { C } ^ { \bar { 1 } }$ . D 'après la proposition 18 . 9 , l'application est de classe $\mathcal { C } ^ { 1 }$ et 

$$
\forall x \in ] - \frac {1}{2}, + \infty [ \Phi^ {\prime} (x) = 2 \sqrt {1 + 8 x ^ {3}} - \sqrt {1 + x ^ {3}}.
$$

## 18.3.2 Primitives

DÉFINITION 18. 7 Soient I un intervalle et f une application définie sur I . < 2 1 O n appelle primitive d e f sur I toute application G définie sur I qui vérifie 

$$
\forall x \in I \quad G ^ {\prime} (x) = f (x).
$$

Les primitives de f sont notées J f (x) dx ou J f . 

## Exemples

1 . La fonction $x \mapsto \ln ( x - 1 )$ est une primitive sur $\mathrm { l } 1 , + \infty [$ de $x \mapsto { \textstyle { \frac { 1 } { x - 1 } } }$ car 

$$
\forall x \in ] 1, + \infty [ \qquad (\ln (x - 1)) ^ {\prime} = \frac {1}{x - 1}.
$$

La fonction $x \mapsto \ln ( 1 - x )$ est une primitive sur $] - \infty , 1 [$ de $x \mapsto { \textstyle { \frac { 1 } { x - 1 } } }$ car 

$$
\forall x \in ] - \infty , 1 [ \quad (\ln (1 - x)) ^ {\prime} = \frac {1}{x - 1}.
$$

On pourra regrouper les deux situations en disant que la fonction $x \mapsto \ln ( | x - 1 | )$ est une primitive de $x \mapsto { \textstyle { \frac { 1 } { x - 1 } } }$ sur chacun des 2 intervalles $] - \infty , 1 [ \operatorname { e t } ] 1 , + \infty [ .$ De même, on vérifie que fonction $x \mapsto \ln ( | x + 1 | )$ est une primitive de $\textstyle x \mapsto { \frac { 1 } { x + 1 } }$ sur chacun des 2 intervalles $] - \infty , - 1 [ \mathrm { \ e t \ } ] - 1 , + \infty [$ 

2 . Sur l 'intervalle $] - 1 , 1 [$ , la fonction argument tangente hyperbolique est une primitive de la fonction $f : x \mapsto { \textstyle { \frac { 1 } { 1 - x ^ { 2 } } } }$ puisque $\mathrm { a r g t h } ( x ) ^ { \prime } = f ( x )$ pour tout $x \in ] - 1 , 1 [$ [. On note 

$$
\int \frac {1}{1 - x ^ {2}} \mathrm{d} x = \operatorname{argth} (x) \quad \text {   sur   } ] - 1, 1 [.
$$

La fonction $x \mapsto \pi + \mathrm { a r g t h } ( x )$ est aussi une primitive de f sur l 'intervalle ] - 1 , l [ On sera vigilant au fait que bien que f soit définie sur $\mathrm { \Delta } ] 1 , + \infty [$ et sur $] - \infty , - 1 [$ sa primitive sur chacun de ces deux intervalles n 'est pas la fonction argument tangente hyperbolique puisque celle-ci n'est pas définie sur ces intervalles. La 24 décomposition en éléments simples 

$$
\frac {1}{1 - X ^ {2}} = \frac {1}{2} \frac {1}{X + 1} - \frac {1}{2} \frac {1}{X - 1}
$$

permet d'établir que sur chacun des 2 intervalles $] - \infty , - 1 [ \mathrm { \ e t \ } ] 1 , + \infty [$ [ , une primitive de f est $\begin{array} { r } { G : x \mapsto \frac { 1 } { 2 } \ln ( | x + 1 | ) - \frac { 1 } { 2 } \ln ( | x - 1 | ) } \end{array}$ et on a aussi< 

$$
\int {\frac {1}{1 - x ^ {2}}} \mathrm{d} x = \frac {1}{2} \ln \left(\left| \frac {x + 1}{x - 1} \right|\right) = \frac {1}{2} \ln \left(\frac {x + 1}{x - 1}\right).
$$

PROPOSITION 18.10 Soit $f$ une application continue sur $[ a , b ]$ . L 'intégrale indéfinie de f sur [a, b] 

$$
F: x \in [ a, b ] \longmapsto \int_ {a} ^ {x} f (t) \mathrm{d} t
$$

est une primitive de f sur $[ a , b ]$ . De plus, pour toute primitive $G$ de $f$ sur $[ a , b ]$ il existe un réel c tel que $G = F + c .$ 

Démonstration D 'après le corollaire 18. 1 , puisque $f$ est une application conti nue sur $[ a , b ]$ , l'application $F$ qui est son intégrale indéfinie sur $[ a , b ]$ est une application de classe $\mathcal { C } ^ { 1 }$ sur $[ a , b ]$ dont la dérivée est $F ^ { \prime } = f .$ . D 'après la défini tion 1 8 . 7 , l ' application $F$ est une primitive de $f$ sur $[ a , b ]$ 

Soit G une primitive de $f$ sur $[ a , b ]$ ; on a $G ^ { \prime } = f .$ . Puisque $f$ est continue sur [a, b] , l ' application $G$ est de classe $\mathcal { C } ^ { 1 }$ sur $[ a , b ]$ . De plus , 

$$
\forall x \in ] a, b [ \quad (G - F) ^ {\prime} (x) = G ^ {\prime} (x) - F ^ {\prime} (x) = f (x) - f (x) = 0.
$$

La fonction $G - F$ est donc une application continue sur $[ a , b ]$ , d e dérivée nulle sur $| a , b |$ . D 'après la proposition 1 6 . 1 0 , page 771 , il s'agit d 'une application constante sur $[ a , b ]$ . On en conclut qu'il existe un réel c tel que $G = F + c .$ □ 

## Remarques

1 . On déduit de la proposition 18. 1 0 que si f est une application continue sur $[ a , b ]$ , il existe une unique primitive de $f$ sur $[ a , b ]$ qui s'annule en ${ a ; }$ il s 'agit de l 'intégrale indéfinie de $f$ sur $[ a , b ]$ . Plus généralement , étant donné un réel $x _ { 0 } \in [ a , b ]$ , il existe une unique primitive $G$ de $f$ sur $[ a , b ]$ qui s'annule en $x _ { 0 }$ ; cette primitive a pour expression 

$$
G: x \in [ a, b ] \longmapsto \int_ {x _ {0}} ^ {x} f (t) \mathrm{d} t
$$

et correspond à la valeur $\begin{array} { r } { c = - \int _ { a } ^ { x _ { 0 } } f ( t ) } \end{array}$ dt dans la proposition 1 8 . 1 0 

2 . On peut également établir le résultat suivant qui peut être vu comme une conséquence de la proposition 18.9. Si $f$ est une application continue sur un intervalle I quelconque (non nécessairement un intervalle fermé et borné $[ a , b ] )$ et $x _ { 0 }$ un élément de I alors l'application $\begin{array} { r } { G : x \in I \mapsto \int _ { x _ { 0 } } ^ { x } f ( t ) } \end{array}$ dt est une primitive de $f$ sur I. 

La proposition 18.10 indique qu'une fonction continue possède une infi nité de primitives , qui se déduisent les unes des autres par l'ajout d'une constante. Nous ne ferons mention dans le reste de ce chapitre que d'une primitive pour une fonction donnée, omettant systématiquement lorsque cela ne sera pas utile de faire référence à l'ensemble des primitives de la fonction considérée via l'ajout d'une constante. 

La proposition 1 8 . 1 0 admet le corollaire suivant qui assure l'existence de pri mitives à toute fonction continue. Il n 'indique toutefois pas qu'elle est la forme explicite de ces primitives. On notera à ce sujet que, par exemple, la fonction $f : x \in \mathbb { R } \mapsto \mathrm { e } ^ { - x ^ { 2 } }$ qui est continue admet des primitives mais il est connu que ces primitives ne peuvent $\mathbf { s } ^ { \prime }$ exprimer à l'aide des fonctions usuelles. 

COROLLAIRE 18.2 Toute fonction continue sur un intervalle admet une $p r i -$ mitive sur cet intervalle. 

On sera attentif au fait suivant . Si $f$ est une fonction continue sur un intervalle fermé et borné $[ a , b ]$ , alors d'après la proposition 1 8 . 2 elle est Riemann intégrable sur $[ a , b ]$ et d'après le corollaire 1 8 . 2 , elle admet une primitive sur $[ a , b ]$ Toutefois, il existe des fonctions Riemann-intégrables qui n'admettent pas de primitive. Et inversement , si une application admet une primitive sur un inter valle, elle $\boldsymbol { \mathrm { n ^ { \prime } } }$ est pas nécessairement intégrable sur cet intervalle. L 'intégration ne peut être considérée comme $\measuredangle$ l 'opération inverse $\gg$ de la dérivation que si on se restreint à l 'ensemble des fonctions continues . 

COROLLAIRE 18.3 Si f est une application de classe $\mathcal{C}^1$ sur $[a,b]$ alors pour tout $x\in [a,b]$ on a $f(x) = f(a) + \int_{a}^{x}f'(t)\mathrm{d}t.$ 

Démonstration Comme $f$ est une application de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ a , b ]$ , l ' application $f ^ { \prime }$ est continue sur $[ a , b ]$ . D 'après la proposition 1 8 . 1 0 , l ' application $\begin{array} { r } { \dot { x } \in [ a , b ] \stackrel { \cdot } { \mapsto } \int _ { a } ^ { x } f ^ { \prime } ( t ) } \end{array}$ dt est une primitive de $f ^ { \prime }$ sur $[ a , b ]$ . Or, d'après la définition 18.7, f est également une primitive de $f ^ { \prime }$ sur $[ a , b ]$ . D ' après la proposition 1 8 . 1 0 , il existe donc un réel c tel que 

$$
\forall x \in [ a, b ] \quad f (x) = c + \int_ {a} ^ {x} f ^ {\prime} (t) \mathrm{d} t.
$$

Pour $x = a$ cette relation s'écrit $f ( a ) = c + 0$ ; on a donc $c = f ( a )$ ce qui établit la formule énoncée dans le corollaire □ 

PROPOSITION 18.11 (Lien entre primitive et intégrale)
Soit f une application Riemann-intégrable sur [a,b] admettant une primitive G sur [a,b]. On a
 [ \int_{a}^{b}f(t)\mathrm{d}t=G(b)-G(a). ] 
Le réel $G(b)-G(a)$ est souvent noté $\left[G(t)\right]_{a}^{b}$ . 

Démonstration Nous admettons ce résultat nous contentant de remarquer que dans le cas où $f$ est supposée non seulement Riemann-intégrable sur $[ a , b ]$ mais aussi continue sur $[ a , b ]$ , le résultat découle de la proposition 1 8 . 1 0 

$$
\exists c \in \mathbb {R} \quad \forall x \in [ a, b ] \quad G (x) = F (x) + c
$$

où $F$ est l'intégrale indéfinie de $f .$ On a donc 

$$
G (b) - G (a) = F (b) - F (a) = \int_ {a} ^ {b} f (t) \mathrm{d} t.
$$

0 

La proposition 18. 1 1 est extrêmement importante puisqu'elle fournit un moyen élémentaire de calculer une intégrale dès que l'on connaît une primitive de la fonction à intégrer. Ainsi, la fonction sinus étant continue sur [O, 7r] et admettant pour primitive sur l 'intervalle $[ 0 , \pi ]$ la fonction $G : x \mapsto - \cos ( x )$ , on a 

$$
\int_ {0} ^ {\pi} \sin (t) \mathrm{d} t = \left[ - \cos (t) \right] _ {0} ^ {\pi} = \cos (0) - \cos (\pi) = 2.
$$

EXERCICE 3 

Soit $\phi$ la fonction définie par $\begin{array} { r } { \phi ( x ) = \int _ { 1 } ^ { 1 + x ^ { 2 } } \ln ( t ) } \end{array}$ dt. 

1 - Montrer que $\phi$ est dérivable sur lR et déterminer $\phi ^ { \prime }$ sans expliciter $\phi .$ 2 - Montrer qu'une primitive de la fonction logarithme sur $\textstyle \left| 0 , + \infty \right|$ est x f- x $\ln ( x ) - x .$ En déduire l'expression de $\phi$ puis retrouver l'expression de $\phi ^ { \prime }$ obtenue à la question précédente. 

## 18 3 3 Liste des primitives usuelles

Des ouvrages entiers ont pour seul but de fournir des tables de primitives. On pourra consulter par exemple le fameux ouvrage de I.S. Gradshteyn et c26J LM. Ryzhik intitulé Table of Integrals, Series and Products 

Le logiciel de calcul formel permet également d 'obtenir les primitives d'un grand nombre de fonctions grâce à la commande int. 

> int(sqrt(1-x-2),x) ; 

$$
\frac {1}{2} x \sqrt {1 - x ^ {2}} + \frac {1}{2} \arcsin (x)
$$

Ce calcul est efectué page 914. On interprétera toutefois avec prudence les résultats retournés par 

> int(x-2*exp(x-2),x) ; 

$$
\frac {1}{2} x e ^ {x ^ {2}} + \frac {1}{4} \mathrm{i} \sqrt {\pi} \operatorname{erf} (\mathrm{i} x)
$$

Nous présentons dans ce qui suit une liste des primitives les plus courantes. On vérifiera aisément les résultats énoncés en dérivant la fonction primitive proposée. Signalons que l'on se contente d'indiquer une primitive, i.e. la constante est omise. La première liste que nous donnons contient les primitives usuelles qu'il est indispensable de connaître. La seconde liste, intitulée primitives utiles regroupe les primitives de quelques fonctions fréquemment rencontrées dans les calculs. 


Liste des primitives usuelles :


<table><tr><td>fonction</td><td>primitive</td><td>domaine de validité</td></tr><tr><td><eq>e^{\alpha x} \quad \alpha \in \mathbb{R}^{*}</eq><eq>\ln(x)</eq></td><td><eq>\frac{1}{\alpha} e^{\alpha x}</eq><eq>x \ln(x) - x</eq></td><td><eq>\mathbb{R}</eq><eq>]0, +\infty[</eq></td></tr><tr><td><eq>\cos(x)</eq><eq>\sin(x)</eq><eq>\tan(x)</eq><eq>\text{ch}(x)</eq><eq>\text{sh}(x)</eq><eq>\text{th}(x)</eq></td><td><eq>\sin(x)</eq><eq>-\cos(x)</eq><eq>-\ln(|\cos(x)|)</eq><eq>\text{sh}(x)</eq><eq>\text{ch}(x)</eq><eq>\ln(\text{ch}(x))</eq></td><td><eq>\mathbb{R}</eq><eq>\mathbb{R}</eq><eq>]- \frac{\pi}{2} + n\pi, \frac{\pi}{2} + n\pi[, n \in \mathbb{Z}</eq><eq>\mathbb{R}</eq><eq>\mathbb{R}</eq><eq>\mathbb{R}</eq></td></tr><tr><td><eq>\frac{1}{x}</eq><eq>x^{n} \quad n \in \mathbb{N}</eq><eq>\frac{1}{x^{n}} \quad n \in \mathbb{N}^{*} \setminus \{1\}</eq><eq>x^{\alpha} \quad \alpha \in \mathbb{R} \setminus \mathbb{Z}</eq></td><td><eq>\ln(|x|)</eq><eq>\frac{1}{n+1} x^{n+1}</eq><eq>-\frac{1}{n-1} \frac{1}{x^{n-1}}</eq><eq>\frac{1}{\alpha+1} x^{\alpha+1}</eq></td><td><eq>]-\infty, 0[ \text{ou} ]0, +\infty[</eq><eq>\mathbb{R}</eq><eq>]-\infty, 0[ \text{ou} ]0, +\infty[</eq><eq>]0, +\infty[</eq></td></tr><tr><td><eq>\frac{1}{1+x^{2}}</eq><eq>\frac{1}{\sqrt{1-x^{2}}}</eq><eq>\frac{1}{\sqrt{1+x^{2}}}</eq><eq>\frac{1}{\sqrt{x^{2}-1}}</eq><eq>\frac{1}{1-x^{2}}</eq></td><td><eq>\arctan(x)</eq><eq>\arcsin(x)</eq>ou <eq>-\arccos(x)</eq><eq>\argsh(x)</eq><eq>\argch(x)</eq><eq>-\argch(|x|)</eq><eq>\frac{1}{2} \ln\left(\left|\frac{1+x}{1-x}\right|\right)</eq></td><td><eq>\mathbb{R}</eq><eq>]-1, 1[</eq><eq>\mathbb{R}</eq><eq>]1, +\infty[</eq><eq>]-\infty, -1[</eq><eq>]-\infty, -1[</eq>ou <eq>]-1, 1[ \text{ou} ]1, +\infty[</eq></td></tr></table>


Liste de primitives utiles :


<table><tr><td>fonction</td><td>primitive</td><td>domaine de validité</td></tr><tr><td><eq>\frac{1}{\cos(x)}</eq></td><td><eq>\ln\left(\left|\tan\left(\frac{1}{2}x+\frac{\pi}{4}\right)\right|\right)</eq></td><td><eq>]-\frac{\pi}{2}+n\pi,\frac{\pi}{2}+n\pi[,n\in\mathbb{Z}</eq></td></tr><tr><td><eq>\frac{1}{\sin(x)}</eq></td><td><eq>\ln\left(\left|\tan\left(\frac{1}{2}x\right)\right|\right)</eq></td><td><eq>]n\pi,(n+1)\pi[,n\in\mathbb{Z}</eq></td></tr><tr><td><eq>\cot an(x)</eq></td><td><eq>\ln\left(|\sin(x)|\right)</eq></td><td><eq>]n\pi,(n+1)\pi[,n\in\mathbb{Z}</eq></td></tr><tr><td><eq>\frac{1}{\text{ch}(x)}</eq></td><td><eq>2\arctan(e^{x})</eq></td><td><eq>\mathbb{R}</eq></td></tr><tr><td><eq>\frac{1}{\text{sh}(x)}</eq></td><td><eq>\ln\left(|\text{th}\left(\frac{1}{2}x\right)|\right)</eq></td><td><eq>\mathbb{R}^{*}</eq></td></tr><tr><td><eq>\coth(x)</eq></td><td><eq>\ln\left(|\text{sh}(x)|\right)</eq></td><td><eq>\mathbb{R}^{*}</eq></td></tr><tr><td><eq>\frac{1}{\cos^{2}(x)}</eq></td><td><eq>\tan(x)</eq></td><td><eq>]-\frac{\pi}{2}+n\pi,\frac{\pi}{2}+n\pi[,n\in\mathbb{Z}</eq></td></tr><tr><td><eq>\frac{1}{\sin^{2}(x)}</eq></td><td><eq>-\cot an(x)</eq></td><td><eq>]n\pi,(n+1)\pi[,n\in\mathbb{Z}</eq></td></tr><tr><td><eq>\frac{1}{\text{ch}^{2}(x)}</eq></td><td><eq>\text{th}(x)</eq></td><td><eq>\mathbb{R}</eq></td></tr><tr><td><eq>\frac{1}{\text{sh}^{2}(x)}</eq></td><td><eq>-\coth(x)</eq></td><td><eq>\mathbb{R}^{*}</eq></td></tr></table>

Remarque On est fréquemment amené à chercher les primitives d'une fonc tion f donnée. Il s'agit de déterminer des intervalles aussi grands que possible sur chacun desquels f admet une primitive et, pour chacun de ces intervalles, de trouver une expression aussi simple que possible de ces primitives. On prendra garde que l'on peut avoir 

$$
\int f (t) \mathrm{d} t = G (t) + c \quad \mathrm{avec} c \in \mathbb {R}
$$

sur plusieurs intervalles sans pour autant que la relation soit vraie sur la réunion de ces intervalles. Des précautions sont à prendre car la constante c est liée à l 'intervalle sur lequel $G$ est dérivable. Ainsi l'écriture $\begin{array} { r } { \int { \frac { 1 } { x } } ~ \mathrm { d } x = \ln ( | x | ) + c } \end{array}$ signifie que : 

- sur $\mathbb { R } _ { + } ^ { * }$ les primitives de $x \mapsto 1 / x$ sont les fonctions $x \mapsto \ln ( x ) + c _ { 1 }$ où c est une constante ; 

- sur $\mathbb { R } _ { - } ^ { \ast }$ les primitives de $x \mapsto 1 / x$ sont les fonctions $x \mapsto \ln ( - x ) + c _ { 2 }$ où c est une constante ; 

mais il $\mathbf { n } ^ { \prime } \mathbf { y }$ a pas de lien entre les 2 familles de primitives. $\mathrm { O n }$ évitera d'écrire ${ \mathrm { q u e } } ^ { ( 2 7 ) }$ sur $\mathbb { R } ^ { * }$ les primitives de $x \mapsto 1 / x$ sont les fonctions $x \mapsto \ln ( | x | ) + c$ et on se gardera d'en conclure que 

$$
\int_ {- 1} ^ {1} \frac {1}{x} \mathrm{d} x = (\ln (| 1 |) + c) - (\ln (| - 1 |) + c) = 0
$$

puisque la fonction $x \mapsto 1 / x$ n'est pas Riemann-intégrable sur $[ - 1 , 1 ]$ 

## 18.3.4 Formule de primitivation par parties

PROPOSITION 18.12 (Primitivation par parties)
Étant données deux applications u et v de classe C¹ sur un intervalle I, on a la relation suivante sur I $\int u'(x) \times v(x) \, \mathrm{d}x = u(x) \times v(x) - \int u(x) \times v'(x) \, \mathrm{d}x.$ 

Démonstration Puisque u et V sont deux applications de classe $\mathcal { C } ^ { 1 }$ sur I, l'application $f : x \in I \mapsto u ( x ) \times v ( x )$ est dérivable sur I et 

$$
f ^ {\prime} (x) = u ^ {\prime} (x) \times v (x) + u (x) \times v ^ {\prime} (x).
$$

On en déduit qu'une primitive sur I de la fonction $x \mapsto u ^ { \prime } ( x ) \times v ( x ) + u ( x ) \times v ^ { \prime } ( x )$ est $f = u \times v$ . En d'autres termes, 

$$
\begin{array}{r l} & {u (x) \times v (x) = \int \left(u ^ {\prime} (x) \times v (x) + u (x) \times v ^ {\prime} (x)\right) \mathrm{d} x} \\ & {\qquad = \int u ^ {\prime} (x) \times v (x) \mathrm{d} x + \int u (x) \times v ^ {\prime} (x) \mathrm{d} x.} \end{array}
$$

La relation énoncée s'en déduit de manière immédiate. 

Remarque On sera vigilant à la signification de la formule énoncée dans la proposition 18. 12. En efet, $\begin{array} { r } { \int u ^ { \prime } ( x ) \times v ( x ) } \end{array}$ dx désigne une primitive de la fonction $x \mapsto u ^ { \prime } ( x ) \times v ( x )$ . La formule indique donc qu'une primitive de la fonction $x \mapsto u ^ { \prime } ( x ) \times v ( x )$ est la somme de la fonction $x \mapsto u ( x ) \times v ( x )$ et d'une primitive de la fonction $x \mapsto - u ( x ) \times v ^ { \prime } ( x )$ 

## Exemples

1 . Calculons une primitive sur lR de la fonction $f : x \mapsto x \mathrm { e } ^ { - 2 x }$ . Pour tout $x \in \mathbb { R } .$ , on a $f ( x ) = u ^ { \prime } ( x ) v ( x )$ où $u ^ { \prime } ( x ) = \mathrm { e } ^ { - 2 x }$ et $v ( x ) = x .$ . On considère donc les applications $u : x \in \mathbb { R } \mapsto - { \frac { 1 } { 2 } } \mathrm { e } ^ { - 2 x } { \mathrm { ~ e t ~ } } v : x \in \mathbb { R } \mapsto x .$ . La formule de primitivation par parties indique que 

$$
\int x \mathrm{e} ^ {- 2 x} \mathrm{d} x = - \frac {1}{2} x \mathrm{e} ^ {- 2 x} + \int \frac {1}{2} \mathrm{e} ^ {- 2 x} \mathrm{d} x = - \frac {1}{2} x \mathrm{e} ^ {- 2 x} - \frac {1}{4} \mathrm{e} ^ {- 2 x} = - \frac {1}{4} (1 + 2 x) \mathrm{e} ^ {- 2 x}.
$$

Une primitive sur IR de la fonction $f : x \mapsto x \mathrm { e } ^ { - 2 x }$ est donc $x \mapsto - { \textstyle { \frac { 1 } { 4 } } } { \big ( } 1 + 2 x { \big ) } \mathrm { e } ^ { - 2 x }$ 

2 . Calculons une primitive de la fonction logarithme sur $\mathrm { \Delta } ] 0 , + \infty [$ en utilisant la formule de primitivation par parties. On peut considérer la décomposition $\ln ( x ) = u ^ { \prime } ( x ) \times v ( x )$ où $u : x \in | 0 , + \infty | \mapsto x \mathrm { ~ e t ~ } v : x \in | 0 , + \infty | \mapsto \ln ( x )$ . On a $u ^ { \prime } ( x ) v ( x ) = \ln ( x )$ et $u ( x ) v ^ { \prime } ( x ) = 1$ et par conséquent 

$$
\int \ln (x) \mathrm{d} x = x \ln (x) - \int 1 \mathrm{d} x = x \ln (x) - x.
$$

Une primitive de la fonction logarithme sur $\mathrm { \Delta } ] 0 , + \infty [$ est donc $x \mapsto x \ln ( x ) - x$ 3. Calculons une primitive F de $f : x \mapsto { \sqrt { 1 - x ^ { 2 } } } { \mathrm { ~ s u r ~ } } | - 1 , 1 [ \cdot$ . On peut considérer la décomposition $f ( x ) = u ^ { \prime } ( x ) \times v ( x )$ où $u : x \in ] - 1 , 1 [ \mapsto \ x$ et $\upsilon : x \in \big ] - 1 , 1 \big [ \mapsto \sqrt { 1 - x ^ { 2 } }$ . On a $\textstyle v ^ { \prime } ( x ) = - { \frac { x } { \sqrt { 1 - x ^ { 2 } } } }$ et la formule de primitivation par parties indique que 

$$
F (x) = \int {\sqrt {1 - x ^ {2}}} \mathrm{d} x = x {\sqrt {1 - x ^ {2}}} + \int {\frac {x ^ {2}}{\sqrt {1 - x ^ {2}}}} \mathrm{d} x.
$$

On a 

$$
\begin{array}{l} \int \frac {x ^ {2}}{\sqrt {1 - x ^ {2}}} \mathrm{d} x = \int \frac {1 - 1 + x ^ {2}}{\sqrt {1 - x ^ {2}}} \mathrm{d} x = \int \frac {1}{\sqrt {1 - x ^ {2}}} \mathrm{d} x - \int \sqrt {1 - x ^ {2}} \mathrm{d} x \\ = \arcsin (x) - F (x). \end{array}
$$

On en déduit que 

$$
F (x) = x \sqrt {1 - x ^ {2}} + \arcsin (x) - F (x)
$$

ce qui indique que $F ( x ) = { \textstyle { \frac { 1 } { 2 } } } x \sqrt { 1 - x ^ { 2 } } + { \textstyle { \frac { 1 } { 2 } } } \arcsin ( x )$ . Finalement, on a établi qu'une primitive de la fonction $f : x \mapsto { \sqrt { 1 - x ^ { 2 } } } { \mathrm { ~ s u r ~ } } | - 1 , 1 [$ est la fonction ${ \bar { F } } : x \mapsto { \overset { 1 } { \frac { } { 2 } } } x { \sqrt { 1 - x ^ { 2 } } } + { \overset { 1 } { 2 } } \arcsin ( x )$ 

## I8.3.5 Formules de changement de variable pour une primitive

PROPOSITION 18 13 (Première formule du changement de variable) Soient I et J deux intervalles de $\mathbb { R } , \phi$ une application de I dans J dérivable et f une application de J dans IR continue. Si F est une primitive de f sur J alors F o </> est une primitive de $( f \circ \phi ) \times \phi ^ { \prime }$ sur I . On note 

$$
\int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x = \left[ \int f (t) \mathrm{d} t \right] _ {t = \phi (x)}
$$

et on dit que l 'on a efectué le changement de variable $t = \phi ( x )$ 

Démonstration L'application F, qui est une primitive de f sur J, est d'après la définition I8.7 une application dérivable sur J de dérivée l'application $f .$ 

Puisque $\phi$ est dérivable sur 1, l'application $F \circ \phi$ est dérivable sur $\boldsymbol { I } ~ \mathrm { e t } ^ { ( 2 8 ) }$ 

$$
\forall x \in I \qquad \big (F (\phi (x)) \big) ^ {\prime} = \phi^ {\prime} (x) F ^ {\prime} (\phi (x)) = \phi^ {\prime} (x) f (\phi (x)).
$$

D 'après la définition 18. 7 , cette relation indique que $F \circ \phi$ est une primitive de $( f \circ \phi ) \times \phi ^ { \prime }$ sur l. D 

## Exemples

1. Calculons une primitive de $g : x \mapsto x / { \sqrt { 1 + x ^ { 2 } } }$ sur R On remarque que 

$$
\forall x \in \mathbb {R} \qquad g (x) = \frac {x}{\sqrt {1 + x ^ {2}}} = \frac {1}{2} \frac {2 x}{\sqrt {1 + x ^ {2}}} = \frac {1}{2} \frac {(1 + x ^ {2}) ^ {\prime}}{\sqrt {1 + x ^ {2}}},
$$

ce qui nous suggère d'avoir recours au changement de variable $\phi : x \mapsto 1 + x ^ { 2 }$ en considérant l'application $\textstyle f : t \mapsto { \frac { 1 } { 2 { \sqrt { t } } } }$ . L'application $\phi$ est dérivable sur $I = \mathbb { R }$ à valeurs dans $J = \left[ 1 , + \infty \right[$ et l'application $f$ est continue sur J. D 'après la proposition 18.13, une primitive de $g = ( f \circ \phi ) \times \phi ^ { \prime }$ sur � est donnée par 

$$
\begin{array}{r l} & {\int \frac {x}{\sqrt {1 + x ^ {2}}} \mathrm{d} x = \int \frac {1}{2} \frac {(1 + x ^ {2}) ^ {\prime}}{\sqrt {1 + x ^ {2}}} \mathrm{d} x = \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x = \left[ \int f (t) \mathrm{d} t \right] _ {t = \phi (x)}} \\ & {\qquad = \left[ \int \frac {1}{2 \sqrt {t}} \mathrm{d} t \right] _ {t = 1 + x ^ {2}} = \left[ \sqrt {t} \right] _ {t = 1 + x ^ {2}} = \sqrt {1 + x ^ {2}}.} \end{array}
$$

Une primitive sur � de $g$ est donc $G : x \mapsto { \sqrt { 1 + x ^ { 2 } } }$ et toutes les primitives de $g \ { \mathsf { s } } ^ { \prime } { \mathsf { e n } }$ déduisent en ajoutant une constante à l'expression de G. 

De manière formelle, on peut aussi présenter le calcul ainsi : posons $t = 1 + x ^ { 2 }$ ; on a $\mathrm { d } t = 2 x$ dx et 

$$
\int {\frac {x}{\sqrt {1 + x ^ {2}}}} \mathrm{d} x = \int {\frac {1}{2}} {\frac {1}{\sqrt {t}}} \mathrm{d} t = \left[ \sqrt {t} \right] _ {t = 1 + x ^ {2}} = \sqrt {1 + x ^ {2}}.
$$

2. Calculons une primitive de $g : x \mapsto { 1 } / { \mathrm { c h } } ( x )$ sur $\mathbb { R } . \mathrm { ~ O n ~ a ~ } ^ { ( 2 9 ) }$ 

$$
\frac {1}{\operatorname{ch} (x)} = \frac {2}{\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}} = \frac {2 \mathrm{e} ^ {x}}{\mathrm{e} ^ {2 x} + 1} = \frac {2}{(\mathrm{e} ^ {x}) ^ {2} + 1} \mathrm{e} ^ {x}.
$$

Cette relation suggère d'efectuer le changement de variable $\phi : x \mapsto \mathrm { e } ^ { x }$ et de considérer la fonction $f : t \mapsto 2 / ( t ^ { 2 } + 1 )$ . L'application $\phi$ est dérivable sur $I = \mathbb { R }$ $\grave { \mathbf { a } } ,$ valeurs dans $J = \mathbb { R } _ { * } ^ { + }$ et $f$ est continue sur J. D 'après la proposition 18.13, une primitive de $g = ( f \circ \phi ) \times \phi ^ { \prime }$ sur � est donnée par 

$$
\begin{array}{r l} \int \frac {1}{\operatorname{ch} (x)} \mathrm{d} x & = \int \frac {2}{(\mathrm{e} ^ {x}) ^ {2} + 1} \mathrm{e} ^ {x} \mathrm{d} x = \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \\ & = \left[ \int f (t) \mathrm{d} t \right] _ {t = \mathrm{e} ^ {x}} = \left[ 2 \arctan (t) \right] _ {t = \mathrm{e} ^ {x}} = 2 \arctan (\mathrm{e} ^ {x}). \end{array}
$$

Une primitive sur lR de g est donc $G : x \mapsto 2$ arctan $\left( \mathrm { e } ^ { x } \right)$ et toutes les primitives de $g \ { \mathsf { s } } ^ { \prime } { \mathsf { e n } }$ déduisent en ajoutant une constante à l'expression de $G .$ 

De manière formelle, on peut aussi présenter le calcul de la manière suivante : posons $t = \mathrm { e } ^ { x }$ ; on a $\mathrm { d } t = e ^ { x }$ dx et 

$$
\begin{array}{r l} \int {\frac {1}{\operatorname{ch} (x)}} \mathrm{d} x & = \int {\frac {2}{(\mathrm{e} ^ {x}) ^ {2} + 1}} \mathrm{e} ^ {x} \mathrm{d} x = 2 \int {\frac {1}{t ^ {2} + 1}} \mathrm{d} t \\ & = 2 \Big [ \arctan (t) \Big ] _ {t = \mathrm{e} ^ {x}} = 2 \arctan (\mathrm{e} ^ {x}). \end{array}
$$

EXERCICE 4 Calculer les primitives suivantes en utilisant le changement de variable proposé. 

1 - $\int \tan (x)\mathrm{d}x$ avec $\phi :x\mapsto \cos (x)$ 2 - $\int \cos (x)\sin^2 (x)\mathrm{d}x$ avec $\phi :x\mapsto \sin (x)$ 3 - $\int \frac{\mathrm{e}^{-x}}{\mathrm{sh}^3(x)}$ $\mathrm{d}x$ avec $\phi :x\mapsto \mathrm{e}^{2x}$ 

On notera au travers des exemples précédents la façon dont est utilisée la proposition 18.13. On essaie de faire apparaître la forme $( f \circ \phi ) \times \phi ^ { \prime }$ , éventuellement par transformation de l'expression de la fonction à l'aide de formules usuelles, pour l'expression de la fonction dont on cherche la primitive ce qui « suggère » le changement de variable $t = \phi ( x )$ . Bien entendu une telle approche n'est pas toujours possible en pratique et on dispose d'une autre approche pour calculer une primitive par changement de variable qui est donnée dans la proposition suivante. L'idée est de se donner a priori une fonction de changement de variable, d'appliquer la formule de changement de variable, en espérant que la fonction obtenue se prête mieux au calcul d'une primitive (si ce n'est pas le cas, le calcul n'aura servi à rien) . On efectue alors le changement de variable inverse pour obtenir une primitive de la fonction de départ. 

PROPOSITION 18.14 (Seconde formule du changement de variable) Soient I et J deux intervalles, cjJ une bijection de I dans J continue dont la bijection réciproque est continue de J dans I et f une application continue sur J. On suppose que $\phi$ est dérivable sur I et que $\phi ^ { \prime }$ ne s 'annule pas sur I. Si H est une primitive de $( f \circ \phi ) \times \phi ^ { \prime }$ sur I alors H $\circ \phi ^ { - 1 }$ est une primitive de f sur J. On note 

$$
\int f (t) \mathrm{d} t = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)}
$$

et on dit que l 'on a efectué le changement de variable $x = \phi ^ { - 1 } ( t )$ 

Démonstration L'application H, qui est la primitive de $( f \circ \phi ) \times \phi ^ { \prime }$ sur $I ,$ est d'après la définition 18.7 dérivable sur Par ailleurs, puisque l'application $\phi$ est dérivable sur I et que $\phi ^ { \prime }$ ne $\mathbf { s } ^ { \star }$ annule pas sur $I ,$ sa bijection réciproque $\phi ^ { - 1 }$ <sup>,</sup> <sup>•</sup> est denvable sur $J ,$ a valeurs dans $\bar { I \ \mathrm { e t } } ^ { ( 3 \bar { 0 } ) }$ 

$$
\forall x \in J \quad (\phi^ {- 1} (x)) ^ {\prime} = \frac {1}{\phi^ {\prime} (\phi^ {- 1} (x))}.
$$

L'application $H \circ \phi ^ { - 1 }$ est donc dérivable sur $\boldsymbol J ~ \mathrm { e t } ^ { ( 3 1 ) }$ pour tout $x \in J ,$ 

$$
\left(H \left(\phi^ {- 1} (x)\right)\right) ^ {\prime} = \left(\phi^ {- 1} (x)\right) ^ {\prime} H ^ {\prime} \left(\phi^ {- 1} (x)\right) = \frac {1}{\phi^ {\prime} \left(\phi^ {- 1} (x)\right)} H ^ {\prime} \left(\phi^ {- 1} (x)\right).
$$

Comme par hypothèse H est une primitive de $( f \circ \phi ) \times \phi ^ { \prime }$ sur $I ,$ on a $H ^ { \prime } = ( f \circ \phi ) \times \phi ^ { \prime }$ et par conséquent 

$$
H ^ {\prime} (\phi^ {- 1} (x)) = f (\phi (\phi^ {- 1} (x))) \phi^ {\prime} (\phi^ {- 1} (x)) = f (x) \phi^ {\prime} (\phi^ {- 1} (x)).
$$

Finalement, on obtient pour tout $x \in J$ 

$$
\left(H (\phi^ {- 1} (x))\right) ^ {\prime} = f (x).
$$

D'après la définition 18.7, cette relation indique que $H \circ \phi ^ { - 1 }$ est une primitive de $f$ sur $J .$ □ 

Remarque Étant donnés deux intervalles I et $J ,$ une application $\phi$ de I dans J qui est continue et bijective et dont la bijection réciproque est continue sur J est appelée un homéomorphisme de I dans J. Si de plus on impose que $\phi$ est dérivable sur I et que sa dérivée $\phi ^ { \prime }$ ne s'annule pas sur $I ,$ , alors d'après la proposition 14.2, page 659, la bijection réciproque $\phi ^ { - 1 }$ est elle même dérivable sur J. L'application $\phi$ est dans ce cas qualifiée de diféomorphisme. Les hypothèses de la seconde formule du changement de variable se résument donc en : $\phi$ est un diféomorphisme de I dans J et f est une application continue sur $J .$ 

On peut expliquer la diférence entre les deux formules du changement de variable de la façon suivante. Dans la première formule du changement de variable, on fait apparaître dans l'expression de la fonction à intégrer la quantité $\phi ( x )$ On détermine donc la primitive $\int f ( \phi ( x ) ) \phi ^ { \prime } ( x )$ dx par le biais de la primitive $\textstyle \int f ( t )$ dt. Une fois la primitive de la fonction f reconnue ou calculée, il est facile d'obtenir l'expression de la primitive de départ par simple substitution de variable $t = \phi ( x )$ . La fonction de changement de variable $\phi$ n'a pas besoin d'être une bijection. Dans la seconde formule du changement de variable, on cherche à transformer ex abrupto l'expression de la primitive $\textstyle \int f ( t )$ dt par le changement de variable $t = \phi ( x )$ afin d'obtenir une primitive $\int \bar { f } ( \phi ( x ) ) \phi ^ { \prime } ( x )$ dx plus simple à calculer. Cela nécessite, une fois ce calcul efectué, d 'exprimer le résultat en fonction de la variable t pour avoir l'expression de la primitive $\textstyle \int f ( t )$ dt. On ne peut exprimer x en fonction de t que dans la mesure où $\phi$ est une bijection. 

La substitution de variable $x = \phi ^ { - 1 } ( t )$ permet d'obtenir l'expression cherchée. Mentionnons qu'il est parfois possible d'utiliser indiféremment l 'une ou l'autre des deux formules du changement de variable pour calculer une primitive. On pourra considérer à ce sujet l 'exemple fourni pour le calcul d'une primitive sur � de $x \mapsto 1 / \cosh ( x )$ 

## Exemples

1. Calculons une primitive sur $] - 1 , 1 [$ de $f : t \mapsto t ^ { 2 } / \sqrt { 1 - t ^ { 2 } }$ en considérant le changement de variable défini par l'application $\begin{array} { r } { \phi : x \in ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [ \mapsto \sin ( x ) } \end{array}$ L'application $\phi$ est continue sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et bijective de $] - \textstyle { \frac { \pi } { 2 } } , \textstyle { \frac { \pi } { 2 } } \big [ \mathrm { d a n s } \big ] - 1 , 1 [ $ . Elle est dérivable sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ et sa dérivée qui est la fonction $x \mapsto \cos ( x )$ ne s'annule pas sur $] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [ .$ La bijection réciproque $\phi ^ { - 1 } : t \in ] - 1$ , 1 [ r- arcsin $\textstyle ( t ) \in ] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [$ est continue sur $] - 1 , 1 [ .$ . D'après la proposition 18. 14, une primitive de f sur $] - 1 , 1 [$ est $H \circ \phi ^ { - 1 }$ où H est une primitive de $\begin{array} { r } { h = ( f \circ \phi ) \times \phi ^ { \prime } \ \mathrm { s u r } \ \big ] - \frac { \check { \pi } } { 2 } , \frac { \pi } { 2 } \big [ . } \end{array}$ Pour tout $\begin{array} { r } { x \in ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } \big [ \frac { } { 2 } \big , \frac { \pi } { 2 } \big [ \frac { } { 2 } , \frac { \pi } { 2 } \big ] , } \end{array}$ , on a 

$$
h (x) = \frac {\sin^ {2} (x) \cos (x)}{\sqrt {1 - \sin^ {2} (x)}} = \frac {\sin^ {2} (x) \cos (x)}{| \cos (x) |} = \sin^ {2} (x)
$$

car sur $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } [$ la fonction cosinus est à valeurs positives. On a donc 

$$
\begin{array}{r l} & {\int f (t) \mathrm{d} t = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)} = \left[ \int \sin^ {2} (x) \mathrm{d} x \right] _ {x = \arcsin (t)}} \\ & {\qquad = \left[ \int \frac {1}{2} (1 - \cos (2 x)) \mathrm{d} x \right] _ {x = \arcsin (t)} = \left[ \frac {1}{2} x - \frac {1}{4} \sin (2 x) \right] _ {x = \arcsin (t)}} \\ & {\qquad = \frac {1}{2} \arcsin (t) - \frac {1}{4} \sin (2 \arcsin (t)) = \frac {1}{2} \arcsin (t) - \frac {1}{2} t \sqrt {1 - t ^ {2}}.} \end{array}
$$

Une primitive sur $] - 1 , 1 [$ de f est donc $\begin{array} { r } { t \mapsto \frac { 1 } { 2 } \arcsin ( t ) - \frac { 1 } { 2 } t \sqrt { 1 - t ^ { 2 } } . } \end{array}$ 

Mentionnons qu'une autre manière de calculer une primitive de f consiste à écrire pour $t \in ] - 1 , 1 [$ , 

$$
f (t) = \frac {1 - 1 + t ^ {2}}{\sqrt {1 - t ^ {2}}} = \frac {1}{\sqrt {1 - t ^ {2}}} - \sqrt {t ^ {2} - 1}.
$$

Une primitive de $\scriptstyle t \mapsto { \frac { 1 } { \sqrt { 1 - t ^ { 2 } } } }$ est $t \mapsto \arcsin ( t )$ et on peut calculer une primi tive de $t \mapsto \sqrt { t ^ { 2 } - 1 }$ par un changement de variable comme cela est indiqué à l'exercice 4 ou encore en utilisant une primitivation par parties comme cela a été fait page 914. 

2. Calculons une primitive sur � de $f : t \mapsto { 1 } / { \mathrm { c h } } ( t )$ en considérant le changement de variable défini par l'application $\phi : x \in ] 0 , + \infty [ \mapsto \ln ( x )$ . L'application $\phi$ est continue sur $\textstyle | 0 , + \infty [$ et bijective de $\mathrm { \Delta } ] 0 , + \infty [$ dans Elle est dérivable sur $\mathrm { \Delta } ] 0 , + \infty [$ et sa dérivée qui est la fonction x r- 1 / x ne s'annule pas sur $| 0 , + \infty [ .$ La bijection réciproque $\phi ^ { - 1 } : x \in \mathbb { R } \mapsto \mathrm { e } ^ { x }$ est continue sur En utilisant la seconde formule du changement de variable, on obtient 

$$
\int \frac {1}{\operatorname{ch} (t)} \mathrm{d} t = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)} = \left[ \int \frac {1}{\operatorname{ch} (\ln (x))} \frac {1}{x} \mathrm{d} x \right] _ {x = e ^ {t}}.
$$

$$
\begin{array}{l} \operatorname{Or}, \operatorname{ch} (\ln (x)) = \frac {1}{2} \left(\mathrm{e} ^ {\ln (x)} + \mathrm{e} ^ {- \ln (x)}\right) = \frac {1}{2} \left(x + \frac {1}{x}\right) = \frac {x ^ {2} + 1}{2 x}. \text {On a donc} \\ \int \frac {1}{\operatorname{ch} (t)} \mathrm{d} t = \left[ \int \frac {2}{1 + x ^ {2}} \mathrm{d} x \right] _ {x = \mathrm{e} ^ {t}} = 2 \left[ \arctan (x) \right] _ {x = \mathrm{e} ^ {t}} = 2 \arctan \left(\mathrm{e} ^ {t}\right). \end{array}
$$

Une primitive sur lR de $t \mapsto 1 / \cosh ( t )$ est donc $t \mapsto 2 \arctan ( \mathrm { e } ^ { t } )$ 

D e manière formelle, on peut aussi présenter le calcul ainsi : soit $u = \mathrm { e } ^ { t }$ ; on a $\mathrm { d } u = u ^ { \prime } ( t ) \ \mathrm { d } t = e ^ { t } \ \mathrm { d } t = u$ dt et par conséquent $\mathrm { i } t = 1 / u$ du. Ainsi, 

$$
\begin{array}{r l} \int \frac {1}{\operatorname{ch} (t)} \mathrm{d} t & = \int \frac {2 \mathrm{e} ^ {t}}{\left(\mathrm{e} ^ {t}\right) ^ {2} + 1} \mathrm{d} t = \int \frac {2 u}{u ^ {2} + 1} \frac {1}{u} \mathrm{d} u = 2 \int \frac {1}{u ^ {2} + 1} \mathrm{d} u \\ & = 2 \Big [ \arctan (u) \Big ] _ {u = \mathrm{e} ^ {t}} = 2 \arctan (\mathrm{e} ^ {t}). \end{array}
$$

## EXERCICE 5

1 - En considérant le changement de variable $\phi : x \mapsto \ln ( x )$ , déterminer une primitive de $f : t \mapsto 1 / \mathrm { s h } ( t )$ 

2 - En considérant le changement de variable $\phi : x \mapsto \sin ( x )$ , déterminer une primitive de $f : t \mapsto { \sqrt { 1 - x ^ { 2 } } }$ 

## 18.4 Résultats généraux sur l'intégrale de Riemann

## 18.4.1 Intégration par parties

```txt
THÉORÈME 18.1 (Formule d'intégration par parties)
Soient u et v deux applications de classe C¹ sur un intervalle fermé borné d'extrémités a et b. On a
 [ \int_{a}^{b} u(t) v'(t) \, dt = \left[ u(t) v(t) \right]_{a}^{b} - \int_{a}^{b} u'(t) v(t) \, dt. ] 
```

Démonstration Nous supposons que $a \ < \ b$ ; dans le cas où $a > b$ un raisonnement identique peut être efectué en inversant les rôles de a et de b. La fonction $F : x \mapsto u ( x ) v ( x )$ est une primitive sur $[ a , b ]$ de la fonction $f : x \mapsto u ( x ) v ^ { \prime } ( x ) + u ^ { \prime } ( x ) v ( x )$ puisque $F ^ { \prime } = f$ . D ' après la proposition 1 8 . 1 1 , on a donc 

$$
\begin{array}{r l r} & & {\int_ {a} ^ {b} \left(u (t) v ^ {\prime} (t) + u ^ {\prime} (t) v (t)\right) \mathrm{d} t = \int_ {a} ^ {b} f (t) \mathrm{d} t = \left[ F (t) \right] _ {a} ^ {b}} \\ & & {= \left[ u (t) v (t) \right] _ {a} ^ {b} = u (b) v (b) - u (a) v (a),} \end{array}
$$

ce qui implique que $\int _ { a } ^ { b } u ( t ) v ^ { \prime } ( t ) \mathrm { d } t = { \Big [ } u ( t ) v ( t ) { \Big ] } _ { a } ^ { b } - \int _ { a } ^ { b } u ^ { \prime } ( t ) v ( t ) \mathrm { d } t .$ 

## Remarques

1 . Pour que la fonction $g : x \mapsto u ( x ) v ^ { \prime } ( x ) + u ^ { \prime } ( x ) v ( x )$ soit définie sur $[ a , b ]$ , il sufit de supposer u et v dérivables sur $[ a , b ]$ . Par contre, cette hypothèse n'est pas sufisante pour être certain que le terme $\begin{array} { r } { \int _ { a } ^ { b } \big ( u ( t ) v ^ { \prime } ( t ) + u ^ { \prime } ( t ) v ( t ) \big ) } \end{array}$ dt soit toujours défini ; il faut supposer que $g$ est Riemann-intégrable sur $[ a , b ]$ . On a vu qu'il était souvent dificile dans le cas général de s'assurer qu'une fonction était Riemann intégrable, mais que toute fonction continue était Riemann-intégrable En supposant u et v de classe $\mathcal { C } ^ { 1 }$ sur $[ a , b ]$ , on s'assure que g est continue su $[ a , b ]$ (en tant que produit et somme d'applications continues sur $[ a , b ] )$ et par conséquent qu'elle est Riemann-intégrable sur $[ a , b ]$ . Bien entendu l'hypothèse u et v de classe $\mathcal { C } ^ { 1 }$ sur $[ a , b ]$ est alors une condition sufisante pour que la formule d 'intégration par parties ait un sens. Il ne s'agit pas d 'une condition nécessaire. 

2 . La formule d'intégration par parties peut également être établie à partir de la formule de primitivation par parties par le biais de la proposition 18. 1 1 . 

Cette formule constitue un moyen puissant de calculer des intégrales comme l 'illustrent les exemples suivants 

## Exemples

1 . Calculons $\textstyle \int _ { a } ^ { b }$ arctan(t) dt où a et b sont deux réels tels que $a < b$ . Considérons les applications u $: t \in [ a , b ] \mapsto$ arctan(t) et $v : t \in [ a , b ] \mapsto t .$ . Les applications u et V sont de classe $\mathcal { C } ^ { 1 }$ et pour tout $t \in [ a , b ]$ on a 

$$
u ^ {\prime} (t) = \frac {1}{1 + t ^ {2}} \qquad \text { et } \qquad v ^ {\prime} (t) = 1.
$$

La formule d'intégration par parties indique que 

$$
\begin{array}{r l} \int_ {a} ^ {b} \arctan (t) \mathrm{d} t & = [ t \arctan (t) ] _ {a} ^ {b} - \int_ {a} ^ {b} \frac {t}{1 + t ^ {2}} \mathrm{d} t \\ & = [ t \arctan (t) ] _ {a} ^ {b} - [ \frac {1}{2} \ln (1 + t ^ {2}) ] _ {a} ^ {b} \\ & = b \arctan (b) - a \arctan (a) + \frac {1}{2} \ln \left(\frac {1 + a ^ {2}}{1 + b ^ {2}}\right). \end{array}
$$

2. Calculons $\begin{array} { r } { I = \int _ { a } ^ { b } } \end{array}$ cos(t) et dt où a et b sont deux réels avec $a < b .$ Considérons les applications $u : t \in [ a , b ] \mapsto \cos ( t )$ et $v : t \in [ a , b ] \mapsto \mathsf { e } ^ { t }$ . Les applications u et $v$ sont de classe $\mathcal { C } ^ { 1 }$ et $u ^ { \prime } : t \in [ a , b ] \mapsto - \sin ( t )$ et $v ^ { \prime } : t \in [ a , b ] \mapsto \mathsf { e } ^ { t }$ . La formule d'intégration par parties indique que 

$$
I = \int_ {a} ^ {b} \cos (t) \mathrm{e} ^ {t} \mathrm{d} t = \left[ \cos (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} + \int_ {a} ^ {b} \sin (t) \mathrm{e} ^ {t} \mathrm{d} t.
$$

Une seconde utilisation de la formule d'intégration par parties, en considérant cette fois-ci les applications $\widetilde u : t \in [ a , b ] \mapsto \sin ( t )$ et $\widetilde { \boldsymbol { v } } : t \in [ a , b ] \mapsto \mathrm { e } ^ { t }$ permet d'établir que 

$$
\int_ {a} ^ {b} \sin (t) \mathrm{e} ^ {t} \mathrm{d} t = \left[ \sin (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} - \int_ {a} ^ {b} \cos (t) \mathrm{e} ^ {t} \mathrm{d} t = \left[ \sin (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} - I.
$$

On combinant les deux relations obtenues, on obtient 

$$
I = \left[ \cos (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} + \left[ \sin (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} - I,
$$

ce qui permet d'en déduire que 

$$
I = \frac {1}{2} \left[ \cos (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} + \frac {1}{2} \left[ \sin (t) \mathrm{e} ^ {t} \right] _ {a} ^ {b} = \frac {1}{2} (\cos b + \sin b) \mathrm{e} ^ {b} - \frac {1}{2} (\cos a + \sin a) \mathrm{e} ^ {a}.
$$

3. Considérons pour $n \in \mathbb { N } ^ { * }$ et $x \in \mathbb { R }$ l 'intégrale $\begin{array} { r } { J _ { n } ( x ) = \int _ { 0 } ^ { x } ( 1 + t ^ { 2 } ) ^ { - n } } \end{array}$ dt. Les applications $u : t \in \mathbb { R } \mapsto ( 1 + t ^ { 2 } ) ^ { - n }$ et $\upsilon : t \in \mathbb { R } \mapsto t$ sont de classe ${ \mathcal { C } } ^ { 1 }$ sur IR avec $u ^ { \prime } : t \in \mathbb { R } \mapsto - 2 n t ( 1 + t ^ { 2 } ) ^ { - n - 1 }$ et $\boldsymbol { v } ^ { \prime } : \boldsymbol { t } \in \mathbb { R } \mapsto 1$ . L a formule d'intégration par partie indique que pour tout $x \in \mathbb { R }$ , on a 

$$
\begin{array}{l} J _ {n} (x) = \int_ {0} ^ {x} u (t) v ^ {\prime} (t) \mathrm{d} t = \left[ u (t) v (t) \right] _ {0} ^ {x} - \int_ {0} ^ {x} u ^ {\prime} (t) v (t) \mathrm{d} t \\ = \left[ \frac {t}{(1 + t ^ {2}) ^ {n}} \right] _ {0} ^ {x} + 2 n \int_ {0} ^ {x} \frac {t ^ {2}}{(1 + t ^ {2}) ^ {n + 1}} \mathrm{d} t. \end{array}
$$

En considérant la décomposition $t ^ { 2 } = ( 1 + t ^ { 2 } ) - 1$ , on obtient 

$$
\begin{array}{c} J _ {n} (x) = \frac {x}{(1 + x ^ {2}) ^ {n}} + 2 n \int_ {0} ^ {x} \frac {1}{(1 + t ^ {2}) ^ {n}} \mathrm{d} t - 2 n \int_ {0} ^ {x} \frac {1}{(1 + t ^ {2}) ^ {n + 1}} \mathrm{d} t \\ = \frac {x}{(1 + x ^ {2}) ^ {n}} + 2 n J _ {n} (x) - 2 n J _ {n + 1} (x). \end{array}
$$

On a donc établi que pour tout $x \in \mathbb { R } ,$ , la suite $( J _ { n } ( x ) ) _ { n \in \mathbb { N } }$ vérifie la relation de récurrence 

$$
J _ {n + 1} (x) = \frac {x}{2 n (1 + x ^ {2}) ^ {n}} + \frac {2 n - 1}{2 n} J _ {n} (x).
$$

Cette expression permet de calculer $J _ { n } ( x )$ pour tout $n \in \mathbb { N } ^ { * }$ et tout $x \in \mathbb { R }$ par récurrence à partir de l'expression de $J _ { 1 } ( x ) = \arctan ( x )$ 

EXERCICE 6 Pour $n \in \mathbb { N }$ on pose $\begin{array} { r } { I _ { n } = \int _ { 0 } ^ { 1 } x ^ { n } \sqrt { 1 - x } \mathrm { d } x . } \end{array}$ 

1 - Calculer $I _ { 0 }$ et $I _ { 1 }$ . 

2 - Montrer que pour tout $n \in \mathbb { N } ^ { * }$ , on a $( 3 + 2 n ) I _ { n } = 2 n I _ { n - 1 }$ 

## 18.4.2 Formule du changement de variable pour une intégrale

THÉORÈME 18.2 (Changement de variable pour une intégrale) Soit $\phi$ une application de classe $\mathcal { C } ^ { 1 }$ sur l 'intervalle $[ a , b ]$ et $f$ une application continue sur l 'intervalle fermé borné $\phi ( [ a , b ] )$ ; on a 

$$
\int_ {\phi (a)} ^ {\phi (b)} f (t) \mathrm{d} t = \int_ {a} ^ {b} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y.
$$

On dit que l 'on efectue le changement de variable $t = \phi ( y )$ 

Démonstration Commençons par remarquer que l'application $\phi$ étant continue sur l'intervalle fermé et borné $[ a , b ]$ , l'ensemble ${ \cal J } = \phi ( [ a , b ] )$ qui est l 'image par une application continue d'un intervalle fermé et borné, est un intervalle fermé et borné, voir le théorème 13.4, page 626. 

Comme $f$ est continue sur l'intervalle $J ,$ d'après le corollaire 1 8 . 2 , elle admet une primitive $F$ sur $J .$ De plus, puisque $f$ est continue sur l 'intervalle fermé borné $J ,$ elle est Riemann-intégrable sur J et comme $\phi ( a )$ et $\phi ( b )$ appartiennent à $J ,$ , la proposition 1 8. 1 1 indique que 

$$
\int_ {\phi (a)} ^ {\phi (b)} f (t) \mathrm{d} t = F (\phi (b)) - F (\phi (a)).
$$

Comme $\phi$ est dérivable sur $[ a , b ]$ et que $f$ est continue sur ${ \cal J } = \phi ( [ a , b ] )$ , la première formule du changement de variable pour une primitive (proposition 18. 13) indique que $F \circ \phi$ est une primitive sur $[ a , b ]$ de $h = ( f \circ \phi ) \times \phi ^ { \prime }$ . De plus , puisque cj> est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ a , b ]$ et que $f$ est continue sur ${ \ddot { J } } = \phi ( [ a , b ] )$ , l'application $h$ est continue sur $[ a , b ]$ et par conséquent elle est Riemann-intégrable sur $[ a , b ]$ L a proposition 18. 1 1 indique que l'on a 

$$
\int_ {a} ^ {b} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \left[ F (\phi (y)) \right] _ {a} ^ {b} = F (\phi (b)) - F (\phi (a)).
$$

Par transitivité, o n en conclut que 

$$
\int_ {\phi (a)} ^ {\phi (b)} f (t) \mathrm{d} t = \int_ {a} ^ {b} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y.
$$

Le théorème est démontré. 

La formule du changement de variable est un outil puissant pour le calcul d 'intégrales. Cette formule peut être utilisée « dans les deux sens » . 

$\mathrm { O n }$ souhaite calculer $\textstyle { \int _ { a } ^ { b } g ( y ) }$ dy et on remarque que $g ( y ) = f ( \phi ( y ) ) \phi ^ { \prime } ( y )$ sur l 'intervalle $[ a , b ]$ . Le changement de variable $t = \phi ( y )$ consiste alors calculer $\begin{array} { r l } { \int _ { \phi ( a ) } ^ { \phi ( b ) } \dot { f ( t ) } ~ } & { { } } \end{array}$ dt. 

$\mathrm { O n }$ souhaite calculer $\textstyle \int _ { \alpha } ^ { \beta } f ( t )$ dt. Le changement de variable $t = \phi ( y )$ (où $\phi$ est une fonction donnée ou à déterminer consiste alors à trouver deux réels $a ,$ b tels que $\alpha = \phi ( \alpha )$ et $\beta = \phi ( b )$ puis à calculer $\textstyle \int _ { a } ^ { b } f ( \phi ( y ) ) \phi ^ { \prime } ( y )$ dy. 

Il $\mathbf { n } ^ { \prime } \mathbf { y }$ a donc pas de seconde formule du changement de variable pour une intégrale. 

## Exemples

1 . Calculons $\int _ { 0 } ^ { 1 } { \frac { 1 } { \operatorname { c h } ( y ) } } \ \mathrm { d } y$ . D 'après la définition de la fonction cosinus hyperbolique, 

$$
\forall y \in \mathbb {R} \quad \frac {1}{\operatorname{ch} (y)} = \frac {2}{\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}} = \frac {2 \mathrm{e} ^ {y}}{\mathrm{e} ^ {2 y} + 1} = \frac {2 \mathrm{e} ^ {y}}{(\mathrm{e} ^ {y}) ^ {2} + 1}.
$$

On a donc 

$$
\int_ {0} ^ {1} \frac {1}{\operatorname{ch} (y)} \mathrm{d} y = \int_ {0} ^ {1} \frac {2}{(\mathrm{e} ^ {y}) ^ {2} + 1} \mathrm{e} ^ {y} \mathrm{d} y
$$

et cette expression nous suggère d'avoir recours au changement de variable $\phi : y \in [ 0 , 1 ] \ \mapsto \ \mathrm { e } ^ { y }$ . L'application $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ 0 , 1 ]$ et la fonction $f : t \mapsto { \frac { 2 } { t ^ { 2 } + 1 } }$ est continue sur $\phi ( [ 0 , 1 ] ) = [ 1 , \mathbf { e } ]$ . La formule du changement de variable nous indique que 

$$
\begin{array}{c} \int_ {0} ^ {1} \frac {1}{\operatorname{ch} (y)} \mathrm{d} y = \int_ {0} ^ {1} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \int_ {\phi (0)} ^ {\phi (1)} f (t) \mathrm{d} t = 2 \int_ {1} ^ {\mathrm{e}} \frac {1}{1 + t ^ {2}} \mathrm{d} t \\ = 2 [ \arctan (t) ] _ {1} ^ {\mathrm{e}} = 2 \arctan (\mathrm{e}) - \frac {\pi}{2}. \end{array}
$$

De manière formelle, on peut aussi présenter le calcul ainsi : en posant $t = \mathrm { e } ^ { y }$ on a $\mathrm { d } t = t ^ { \prime } ( y ) \ \mathrm { d } y = e ^ { y }$ dy et $t ( 0 ) = 1 , t ( 1 ) = { \mathrm e } ;$ on en déduit que 

$$
\begin{array}{c} \int_ {0} ^ {1} \frac {1}{\operatorname{ch} (y)} \mathrm{d} y = \int_ {0} ^ {1} \frac {2}{(\mathrm{e} ^ {y}) ^ {2} + 1} \mathrm{e} ^ {y} \mathrm{d} y = 2 \int_ {1} ^ {\mathrm{e}} \frac {1}{v ^ {2} + 1} \mathrm{d} v \\ = 2 \Big [ \arctan (v) \Big ] _ {1} ^ {\mathrm{e}} = 2 \arctan (\mathrm{e}) - \frac {\pi}{2}. \end{array}
$$

On prendra garde en adoptant ce formalisme $\grave { \mathbf { a } } ,$ ne pas oublier de modifier les bornes de l'intégrale exprimée avec la nouvelle variable. 

2. Calculons l 'intégrale $I = \int _ { \mathrm { e } } ^ { \mathrm { e } ^ { 2 } } { \frac { 1 } { t \ln ( t ) } }$ dt en considérant le changement de variable $t = \mathrm { e } ^ { y }$ . Introduisons les applications 

$$
f: t \in [ \mathrm{e}, \mathrm{e} ^ {2} ] \longmapsto \frac {1}{t \ln (t)} \quad \text { et } \quad \phi : y \in [ 1, 2 ] \longmapsto \mathrm{e} ^ {y} \in [ \mathrm{e}, \mathrm{e} ^ {2} ]
$$

de sorte que $\begin{array} { r } { I = \int _ { \phi ( 1 ) } ^ { \phi ( 2 ) } f ( t ) } \end{array}$ dt. L'application $\phi$ est de classe $\mathcal { C } ^ { 1 }$ sur $[ 1 , 2 ]$ et $f$ est continue sur $\phi ( [ 1 , 2 ] ) ^ { \cdot } = [ \mathrm { e } , \mathrm { e } ^ { 2 } ]$ car la fonction $t \mapsto t \ln ( t )$ est continue sur $[ \mathrm { e } , \mathrm { e } ^ { 2 } ]$ et ne $\mathbf { s } ^ { \prime }$ annule pas sur cet intervalle. En utilisant la formule de changement de variable, on obtient 

$$
\begin{array}{r l r} & & {\int_ {\mathrm{e}} ^ {\mathrm{e} ^ {2}} \frac {1}{t \ln (t)} \mathrm{d} t = \int_ {\phi (1)} ^ {\phi (2)} f (t) \mathrm{d} t = \int_ {1} ^ {2} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \int_ {1} ^ {2} \frac {1}{\mathrm{e} ^ {y} \ln (\mathrm{e} ^ {y})} \mathrm{e} ^ {y} \mathrm{d} y} \\ & & {= \int_ {1} ^ {2} \frac {1}{y} \mathrm{d} y = [ \ln (y) ] _ {1} ^ {2} = \ln (2).} \end{array}
$$

De manière formelle, on peut aussi présenter le calcul de la manière suivante : posons $t = \mathrm { e } ^ { y }$ ; on a $\mathrm { d } t = t ^ { \prime } ( y ) \ \mathrm { d } y = \mathrm { e } ^ { y }$ dy et $t ( 1 ) = \mathrm { e } , t ( 2 ) = \mathrm { e } ^ { 2 }$ . D 'où 

$$
\int_ {e} ^ {e ^ {2}} \frac {1}{t \ln (t)} d t = \int_ {1} ^ {2} \frac {1}{e ^ {y} \ln (e ^ {y})} e ^ {y} d y = \int_ {1} ^ {2} \frac {1}{y} d y = [ \ln (y) ] _ {1} ^ {2} = \ln (2).
$$

Remarque Dans la formule du changement de variable énoncée au théorème 1 8 . 2 , il n 'est pas nécessaire que l'application $\phi$ soit une bijection $\mathrm { P a r }$ contre, il faut s'assurer que l'application est bien définie et continue sur l'intervalle $\phi ( [ a , b ] )$ . D 'autre part, on notera que l'intervalle $\phi ( [ a , b ] )$ n'est pas néces sairement l 'intervalle $[ \phi ( a ) , \phi ( b ) ]$ (c'est le cas par exemple si $\phi$ < est croissante) Enfin, il arrive souvent que dans l'expression de la fonction dont on souhaite calculer une intégrale à l'aide d'un changement de variable, le terme $\phi ^ { \prime } ( y )$ n'apparaisse pas explicitement . Il convient alors de l 'intercaler (en multipliant et en divisant l'expression par $\phi ^ { \prime } ( y ) )$ après s'être assuré que $\phi ^ { \prime }$ ne s'annule pas sur l 'intervalle d'intégration. Les exemples suivants viennent éclairer ces diférentes remarques. 

## Exemples

1 . On vérifie aisément qu'une primitive sur $[ - 1 , 1 ]$ de la fonction $\begin{array} { r } { g : x \mapsto \frac { 1 } { 4 - x } } \end{array}$ est la fonction $x \mapsto - \ln ( 4 - x )$ . On a donc 

$$
I = \int_ {- 1} ^ {1} \frac {1}{4 - t} \mathrm{d} t = \left[ - \ln (4 - t) \right] _ {- 1} ^ {1} = \ln (5 / 3).
$$

On peut également calculer cette intégrale en considérant le changement de variable défini par la fonction $\phi : x \mapsto 4 - x$ . On a $g ( x ) = 1 / \phi ( x )$ ce que l'on peut encore écrire, en multipliant et en divisant l 'expression par $\phi ^ { \prime } ( x )$ 1 

$$
g (x) = \frac {1}{\phi (x)} \left(\phi^ {\prime} (x) \frac {1}{\phi^ {\prime} (x)}\right) = - \frac {1}{\phi (x)} \phi^ {\prime} (x) = f (\phi (x)) \phi^ {\prime} (x)
$$

où $f$ est la fonction $x \mapsto - 1 / x$ . On a $\phi ( - 1 ) = 5$ et $\phi ( 1 ) = 3$ et $\phi$ est de classe $\mathcal { C } ^ { 1 }$ sur [- 1 , l ] . Par ailleurs, la fonction $f$ est continue sur l'intervalle $\phi ( [ - 1 , 1 ] ) = [ 3 , 5 ]$ . En utilisant la formule du changement de variable, on obtient 

$$
\begin{array}{l} {I = \int_ {- 1} ^ {1} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \int_ {\phi (- 1)} ^ {\phi (1)} f (t) \mathrm{d} t = \int_ {5} ^ {3} - \frac {1}{t} \mathrm{d} t} \\ {= - \left[ \ln (t) \right] _ {5} ^ {3} = \ln (5 / 3)} \end{array}
$$

ce qui est conforme au résultat attendu. Toujours dans le but de calculer la valeur de $I ,$ considérons maintenant le changement de variable défini par la fonction $\psi : x \mapsto 4 - x ^ { 2 }$ . On a $\psi ( { \sqrt { 3 } } ) = 1$ et $\psi ( - { \sqrt { 5 } } ) = - 1$ et $\psi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ - { \sqrt { 5 } } , { \sqrt { 3 } } ]$ . En utilisant la formule du changement de variable on obtient, 

$$
I = \int_ {\psi (- \sqrt {5})} ^ {\psi (\sqrt {3})} g (t) \mathrm{d} t = \int_ {- \sqrt {5}} ^ {\sqrt {3}} g (\psi (y)) \psi^ {\prime} (y) \mathrm{d} y = \int_ {- \sqrt {5}} ^ {\sqrt {3}} - \frac {2}{y} \mathrm{d} y.
$$

"1 Malheureusement cette dernière expression $\mathbf { n } ^ { \prime } \mathbf { a }$ pas de sens car la fonction $x \mapsto - 2 / x$ n'est pas intégrable sur $[ - { \sqrt { 5 } } , { \sqrt { 3 } } ]$ . Cette erreur est survenue en raison d'une utilisation abusive de la formule du changement de variable. La fonction $g \mathrm { n ^ { \prime } e s t }$ pas continue sur l 'intervalle fermé borné $\bar { \psi } ( [ - \sqrt { 5 } , \sqrt { 3 } ] ) = [ - 1 , 4 ]$ car elle est non bornée en 4. En étudiant la fonction $\psi$ on se convaincra qu<sup>e</sup> $\psi ( [ - { \sqrt { 5 } } , { \sqrt { 3 } } ] ) \neq [ \psi ( - { \sqrt { 5 } } ) , \psi ( { \sqrt { 3 } } ) ]$ et en relisant l'énoncé du théorème 18.2 on prendra garde que la continuité de g doit porter sur l 'intervalle $\psi ( [ - { \sqrt { 5 } } , { \sqrt { 3 } } ] )$ et non pas seulement sur $[ \psi ( - { \sqrt { 5 } } ) , \psi ( { \sqrt { 3 } } ) ]$ 

2. Considérons le changement de variable défini par la fonction $\phi : x \mapsto \sin ( x )$ pour calculer l'intégrale 

$$
I = \int_ {0} ^ {1} \sqrt {1 - t ^ {2}} \mathrm{d} t.
$$

On a $\begin{array} { r } { \phi ( 0 ) = 0 , \phi ( \frac { \pi } { 2 } ) = 1 } \end{array}$ et la fonction $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ 0 , \frac { \pi } { 2 } ]$ Par ailleurs la fonction $f : x \mapsto { \sqrt { 1 - x ^ { 2 } } }$ est continue sur l'intervalle $\phi ( [ 0 , \frac { \pi } { 2 } ] ) = [ 0 , 1 ]$ . En utilisant la formule du changement de variable, on obtien 

$$
I = \int_ {\phi (0)} ^ {\phi (\frac {\pi}{2})} \sqrt {1 - t ^ {2}} \mathrm{d} t = \int_ {0} ^ {\frac {\pi}{2}} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \int_ {0} ^ {\frac {\pi}{2}} \sqrt {1 - \sin^ {2} (y)} \cos (y) \mathrm{d} y.
$$

On a 

$$
\sqrt {1 - \sin^ {2} (y)} = \sqrt {\cos^ {2} (y)} = | \cos (y) |
$$

et puisque la fonction cosinus est positive sur l 'intervalle $[ 0 , \frac { \pi } { 2 } ]$ , on obtient 

$$
I = \int_ {0} ^ {\frac {\pi}{2}} \cos^ {2} (y) \mathrm{d} y = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} \left(\cos (2 y) + 1\right) \mathrm{d} y = \left[ \frac {1}{4} \sin (2 y) + \frac {1}{2} y \right] _ {0} ^ {\frac {\pi}{2}} = \frac {\pi}{4}.
$$

Ici la fonction $\phi$ définit une bijection de $[ 0 , \frac { \pi } { 2 } ]$ dans $[ 0 , 1 ]$ mais il ne s ' agit nullement d'une condition nécessaire pour appliquer la formule du changement de variable. Considérons la fonction $\phi$ sur l 'intervalle $[ 0 , { \frac { 5 } { 2 } } \pi ]$ . On a $\phi ( 0 ) = 0$ et $\phi ( { \frac { 5 } { 2 } } \pi ) = 1$ , la fonction $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ 0 , { \frac { 5 } { 2 } } \pi ]$ et on a $\phi ( [ 0 , \frac { 5 } { 2 } \pi ] ) = [ - 1 , 1 ]$ Comme l a fonction $f$ est continue sur $[ - 1 , 1 ]$ , o n peut appliquer l a formule du changement de variable et on obtient 

$$
I = \int_ {\phi (0)} ^ {\phi (\frac {5}{2} \pi)} \sqrt {1 - t ^ {2}} \mathrm{d} t = \int_ {0} ^ {\frac {5}{2} \pi} f (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y = \int_ {0} ^ {\frac {5}{2} \pi} | \cos (y) | \cos (y) \mathrm{d} y.
$$

Contrairement au cas précédent, la fonction cosinus n 'est pas positive sur tout l'intervalle $[ 0 , { \frac { 5 } { 2 } } \pi ]$ . En utilisant la relation de Chasles , on obtient 

$$
\begin{array}{r l} & {I = \int_ {0} ^ {\frac {\pi}{2}} \cos^ {2} (y) \mathrm{d} y - \int_ {\frac {\pi}{2}} ^ {\frac {3}{2} \pi} \cos^ {2} (y) \mathrm{d} y + \int_ {\frac {3}{2} \pi} ^ {\frac {5}{2} \pi} \cos^ {2} (y) \mathrm{d} y} \\ & {\quad = \left[ \frac {1}{4} \sin (2 y) + \frac {1}{2} y \right] _ {0} ^ {\frac {\pi}{2}} - \left[ \frac {1}{4} \sin (2 y) + \frac {1}{2} y \right] _ {\frac {\pi}{2}} ^ {\frac {3}{2} \pi} + \left[ \frac {1}{4} \sin (2 y) + \frac {1}{2} y \right] _ {\frac {3}{2} \pi} ^ {\frac {5}{2} \pi}} \\ & {\quad = \frac {\pi}{4} - \pi + \pi = \frac {\pi}{4}.} \end{array}
$$

On retrouve le résultat obtenu en utilisant le changement de variable précédent 

## PROPOSITION 18 15

)< Soit f une application continue sur $[ - a , a ]$ 

- Si f est paire alors $\int _ { - a } ^ { a } f ( t ) \ \mathrm { d } t = 2 \int _ { 0 } ^ { a } f ( t ) \ \mathrm { d } t .$ 

- Si f est impaire alors $\int _ { - a } ^ { a } f ( t ) \ \mathrm { d } t = 0 .$ 

)< Soit f une application continue sur fi?., périodique, de période T. Pour tout $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ , on a 

$$
\int_ {\alpha + T} ^ {\beta + T} f (t) \mathrm{d} t = \int_ {\alpha} ^ {\beta} f (t) \mathrm{d} t.
$$

Démonstration $\trianglerighteq { \sum } \mathbf { D } ^ { \prime }$ après la relation de Chasles , on a 

$$
\int_ {- a} ^ {a} f (t) \mathrm{d} t = \int_ {- a} ^ {0} f (t) \mathrm{d} t + \int_ {0} ^ {a} f (t) \mathrm{d} t.
$$

En utilisant la formule du changement de variable avec $\phi : x \in [ a , b ] \mapsto - x .$ , la (3 2 ) <sub>.</sub> <sub>'</sub> <sub>.</sub> <sub>,</sub> <sub>1</sub> d tprem1ere mtegra e ev1en 

$$
\int_ {- a} ^ {0} f (t) \mathrm{d} t = \int_ {\phi (a)} ^ {\phi (0)} f (t) \mathrm{d} t = \int_ {a} ^ {0} f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x = \int_ {0} ^ {a} f (- x) \mathrm{d} x.
$$

On en déduit que si f est paire alors pour tout $x \in [ 0 , a ]$ on a $f ( - x ) = f ( x )$ et 

$$
\int_ {- a} ^ {a} f (t) \mathrm{d} t = \int_ {- a} ^ {0} f (t) \mathrm{d} t + \int_ {0} ^ {a} f (t) \mathrm{d} t = 2 \int_ {0} ^ {a} f (t) \mathrm{d} t.
$$

Si $f$ est impaire alors pour tout $x \in [ 0 , a ]$ on a $f ( - x ) = - f ( x )$ et on obtient $\textstyle \int _ { - a } ^ { a } f ( x ) \ d x \ = \ 0 .$ La première partie de la proposition est démontrée. 

� En utilisant la formule du changement de variable avec $\phi : x \in [ a , b ] \mapsto x + T$ , on obtient 

$$
\int_ {\alpha + T} ^ {\beta + T} f (t) \mathrm{d} t = \int_ {\phi (\alpha)} ^ {\phi (\beta)} f (t) \mathrm{d} t = \int_ {\alpha} ^ {\beta} f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x = \int_ {\alpha} ^ {\beta} f (T + x) \mathrm{d} x.
$$

Comme f est périodique de période T, pour tout $x \in \mathbb { R }$ on a $f ( x + T ) = f ( x )$ et par consequent ( 3 2 ) $\begin{array} { r } { \int _ { \alpha } ^ { \beta } f ( T + x ) \ \mathrm { d } x = \int _ { \alpha } ^ { \beta } f ( x ) } \end{array}$ 1  dx. La seconde partie de a {3 proposition est démontrée. □ 

## 18.4.3 Somes de Rieman

DÉFINITION Soient f une application continue sur l 'intervalle $[ a , b ]$ et $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ une subdivision de $[ a , b ]$ . Pour tout $i \in \{ 0 , \ldots , n - 1 \}$ , on dé- signe par $\zeta _ { i }$ un élément de l 'intervalle $[ x _ { i } , x _ { i + 1 } ]$ et on note $\zeta = ( \zeta _ { i } ) _ { i \in \{ 0 , \ldots , n - 1 \} }$ On appelle somme de Riemann associée à $f , \sigma$ et $\zeta$ le réel 

$$
S _ {\sigma , \zeta} (f) = \sum_ {i = 0} ^ {n - 1} (x _ {i + 1} - x _ {i}) f (\zeta_ {i}).
$$

Remarque La somme de Riemann $S _ { \sigma , \zeta } ( f )$ est l 'intégrale de la fonction en escalier $\phi$ définie par $\phi ( { x } ) = f ( \zeta _ { i } )$ pour $x \in ] x _ { i } , x _ { i + 1 } [ \mathrm { ~ e t ~ } i \in \left\{ 0 , \dots , n - 1 \right\}$ , voir la figure 7. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/7f7fd0612512ac92b9d906393d0e2b77721d361265efdf70b07616a726ea6f83.jpg)



Fig. 7 Interprétation géométrique de la somme de Riemann $S _ { \sigma , \zeta } ( f )$


Un cas particulier important concernant les sommes de Riemann est celui où la subdivision $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ est une subdivision uniforme (33) et où $\zeta = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n - 1 \} }$ On a dans ce cas $\begin{array} { r } { x _ { i } = a + \frac { i } { n } ( b - a ) } \end{array}$ pour tout $i \in \{ 0 , \ldots , n \}$ et la somme de Riemann associée à f, a et $\zeta \ { \mathrm { s } } ^ { \prime } { \mathrm { e c r i t } }$ 

$$
S _ {n} = \frac {b - a}{n} \sum_ {i = 0} ^ {n - 1} f \left(a + \frac {i}{n} (b - a)\right).
$$

Il s'agit de l 'intégrale de la fonction en escalier $\psi _ { n }$ définie par $\psi _ { n } ( x ) = f ( x _ { i } )$ pour $x \in [ x _ { i } , x _ { i + 1 } [$ et $i \in \{ 0 , \ldots , n - 1 \}$ . Le théorème suivant indique que la suite $( S _ { n } ) _ { n }$ converge et que sa limite coïncide avec l 'intégrale de $f .$ 

THÉORÈME 1 8 . 3 Soit f une application continue sur $[ a , b ]$ . On a 

$$
\lim _ {n \rightarrow + \infty} \frac {b - a}{n} \sum_ {i = 0} ^ {n - 1} f \left(a + \frac {i}{n} (b - a)\right) = \int_ {a} ^ {b} f (t) d t.
$$

Démonstration Pour montrer que la suite $( S _ { n } ) _ { n }$ de terme général $\begin{array} { r } { S _ { n } \ = \ \frac { b - a } { n } \sum _ { i = 0 } ^ { n - 1 } f \big ( a + \frac { i } { n } ( b - a ) \big ) } \end{array}$ converge et a pour limite $\textstyle { \ell = \int _ { a } ^ { b } f ( x ) }$ dx, 4montrons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | S _ {n} - \ell | \leqslant \varepsilon).\tag{6}
$$

Notons $\begin{array} { r } { x _ { i } ^ { ( n ) } = a + \frac { i } { n } ( b - a ) } \end{array}$ pour $i \in \{ 0 , \ldots , n \}$ . Nous avons vu que pour tout $n \in \mathbb { N } .$ , le terme $S _ { n }$ correspond à la somme de Riemann associée à la subdivision uniforme $\sigma = ( x _ { i } ^ { ( n ) } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ de pas $\begin{array} { r } { h ^ { ( n ) } = \frac { 1 } { n } ( b - a ) } \end{array}$ avec $\zeta = ( x _ { i } ^ { ( n ) } ) _ { i \in \{ 0 , . . . , n - 1 \} }$ · On a 

$$
\int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} f (x _ {i} ^ {(n)}) \mathrm{d} x = (x _ {i + 1} ^ {(n)} - x _ {i} ^ {(n)}) f (x _ {i} ^ {(n)}) = h ^ {(n)} f (x _ {i} ^ {(n)})
$$

d'où 

$$
S _ {n} = \sum_ {i = 0} ^ {n - 1} h ^ {(n)} f (x _ {i} ^ {(n)}) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} f (x _ {i} ^ {(n)}) \mathrm{d} x.
$$

Par ailleurs , d'après la relation de Chasles , on a 

$$
\ell = \int_ {a} ^ {b} f (x) \mathrm{d} x = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} f (x) \mathrm{d} x.
$$

On en déduit que 

$$
\left| S _ {n} - \ell \right| = \left| \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} \left(f \left(x _ {i} ^ {(n)}\right) - f (x)\right) \mathrm{d} x \right| \leqslant \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} \left| f \left(x _ {i} ^ {(n)}\right) - f (x) \right| \mathrm{d} x.\tag{7}
$$

Considérons un réel $\varepsilon$ strictement positif. Comme $f$ est continue sur l 'intervalle fermé et borné $[ a , b ]$ , d'après le théorème de Heine 5> elle est uniformément $^ { ( 3 5 ) }$ . contmue sur $[ a , b ]$ <sup>.</sup> <sup>.</sup> l<sup>"</sup> <sup>(36)</sup>, ce qm imp ique que 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall (x, y) \in [ a, b ] ^ {2} \quad \left(| x - y | \leqslant \eta \implies | f (x) - f (y) | \leqslant \frac {\varepsilon}{b - a}\right).\tag{8}
$$

Soit $\begin{array} { r } { N = \operatorname { E } ( \frac { b - a } { \eta } ) + 1 } \end{array}$ ; pour tout $n \in \mathbb { N }$ avec $n \geqslant N$ , on a $\begin{array} { r } { h ^ { ( n ) } = \frac { 1 } { n } ( b - a ) \leqslant \eta } \end{array}$ , et par conséquent 

$$
\forall x \in [ x _ {i} ^ {(n)}, x _ {i + 1} ^ {(n)} ] \quad | f (x) - f (x _ {i} ^ {(n)}) | \leqslant \frac {\varepsilon}{b - a}.
$$

La relation (7) indique que l'on a donc 

$$
\left| S _ {n} - \ell \right| \leqslant \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i} ^ {(n)}} ^ {x _ {i + 1} ^ {(n)}} \frac {\varepsilon}{b - a} d x = \frac {\varepsilon}{b - a} \sum_ {i = 0} ^ {n - 1} h ^ {(n)} = \varepsilon .
$$

On a ainsi démontré que pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe un entier N, qui vaut $\begin{array} { r } { N = \operatorname { E } ( \frac { b - a } { \eta } ) + 1 } \end{array}$ où $\eta$ est défini par la relation (8) , tel que pour tout $n \geqslant N$ on a $| S _ { n } - \ell | \leqslant \varepsilon$ . L'assertion (6) est établie et le théorème est démontré. D 

Remarque La démonstration du théorème 18.3 a besoin d'être très peu amé- nagée pour établir que quel que soit le choix des réels $\zeta = ( \zeta _ { i } ) _ { i \in \{ 0 , \dots , n - 1 \} }$ la somme de Riemann $\begin{array} { r } { S _ { n } = \frac { 1 } { n } ( b - a ) \sum _ { i = 0 } ^ { n - 1 } f ( \zeta _ { i } ) } \end{array}$ , associée à la subdivision uniforme $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l'intervalle $[ a , b ]$ , converge vers $\textstyle \int _ { a } ^ { b } f ( x )$ dx. 

## Application des somes de Rieman à l'étude des suites numériques

En considérant l'intervalle [ü, 1 ] , le théorème 18.3 indique que quelle que soit la fonction $f$ continue sur [ü , 1] , la suite $( S _ { n } ) _ { n }$ de terme général 

$$
S _ {n} = \frac {1}{n} \sum_ {i = 0} ^ {n - 1} f (i / n)
$$

converge vers $\textstyle \int _ { 0 } ^ { 1 } f ( t ) \ d t$ 

Exemple Déterminons la limite de la suite $( u _ { n } ) _ { n }$ dont le terme général es $\begin{array} { r } { u _ { n } = \bar { \sum } _ { i = 0 } ^ { n } \frac { 1 } { i + n } } \end{array}$ . Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
u _ {n} = \frac {1}{n} \sum_ {i = 0} ^ {n} \frac {1}{\frac {i}{n} + 1} = \frac {1}{n} \sum_ {i = 0} ^ {n} f (i / n)
$$

où $\begin{array} { r } { f : x \in [ 0 , 1 ] \mapsto \frac { 1 } { x + 1 } } \end{array}$ est une application continue. D 'après le théorème 18.3 on peut afirmer que la suite $( u _ { n } ) _ { n }$ converge et a pour limite 

$$
\ell = \int_ {0} ^ {1} \frac {1}{1 + x} \mathrm{d} x = \left[ \ln (1 + x) \right] _ {0} ^ {1} = \ln (2).
$$

## Application des somes de Riemann à la quadrature numérique

Dans la pratique, il y a énormément de fonctions dont on ne connaît pas de primitives (ces primitives ne s'exprimant pas à l'aide des fonctions usuelles) ou pour lesquelles le calcul de la primitive est extrêmement compliqué. Cela signifie que le calcul d 'une intégrale n 'est pas toujours possible <37> . Il est alors intéressant de disposer de méthodes permettant d'obtenir une valeur numérique approchée d'une telle intégrale, à défaut de disposer de la valeur exacte. 

Les sommes de Riemann fournissent un moyen de calculer la valeur approchée de l'intégrale d'une fonction continue f sur un intervalle [<sub>a,</sub> b] . D 'après <sub>le</sub> théorème 18.3, on a 

$$
\lim _ {n \rightarrow + \infty} \frac {b - a}{n} \sum_ {i = 0} ^ {n - 1} f \left(a + \frac {i}{n} (b - a)\right) = \int_ {a} ^ {b} f (t) d t,
$$

et on peut s'attendre à ce que pour n choisi sufisamment grand le réel $\begin{array} { r } { S _ { n } = \frac { 1 } { n } ( b - a ) \sum _ { i = 0 } ^ { n - 1 } f ( a + \frac { i } { n } ( \hat { b } - a ) ) } \end{array}$ soit une assez bonne approximation de la valeur de $\textstyle \int _ { a } ^ { b } f ( x )$ dx. C 'est efectivement le cas comme l 'illustre le programme <sub>MAPLE</sub> suivant qui calcule une valeur approchée de $\begin{array} { r } { \int _ { 0 } ^ { \frac { \pi } { 4 } } \sin ( x ) } \end{array}$ dx à l'aide des sommes de Riemann $S _ { n }$ . On afiche pour des valeurs de n croissantes, la valeur de la somme de Riemann $S _ { n }$ ainsi que l'erreur commise (la valeur exacte de l 'intégrale est $\textstyle 1 - { \frac { 1 } { \sqrt { 2 } } } \big )$ 

```txt
> f:= x->sin(x): a:=0: b:=Pi/4: # Données
> Iex:=evalf(int(f(x),x=a..b)); # Valeur exacte
    Iex := 0.2928932190
> Sn:= n->(b-a)/n*sum(f(a+i*(b-a)/n),i=0..n-1): # Somme de Riemann
> for n from 10 to 100 by 10 do
    printf("n = %3g | Sn = %.6f | erreur = %.6E \n",
    n,evalf(Sn(n)), evalf(abs(Iex-Sn(n))));
    od;
n = 10 | Sn = 0.264975 | erreur = 2.791859E-02
n = 20 | Sn = 0.278972 | erreur = 1.392165E-02
n = 30 | Sn = 0.283620 | erreur = 9.272735E-03
n = 40 | Sn = 0.285942 | erreur = 6.951415E-03
n = 50 | Sn = 0.287334 | erreur = 5.559626E-03
n = 60 | Sn = 0.288261 | erreur = 4.632185E-03
n = 70 | Sn = 0.288923 | erreur = 3.969933E-03
n = 80 | Sn = 0.289420 | erreur = 3.473355E-03
n = 90 | Sn = 0.289806 | erreur = 3.087194E-03
n = 100 | Sn = 0.290115 | erreur = 2.778307E-03 
```

On peut être un peu frustré à la lecture de ces résultats. La convergence de la suite $( S _ { n } ) _ { n }$ ne semble pas très rapide. De plus , en pratique, si l'on souhaite calculer une valeur approchée d'une intégrale c'est que la valeur exacte n'est pas disponible. Se pose alors la question de savoir quelle valeur de n va fournir une valeur approchée $S _ { n }$ de l 'intégrale avec la certitude d'avoir la précision souhaitée. Un peu d'analyse mathématique va nous permettre de répondre à cette question. L'erreur qui est commise en prenant $S _ { n }$ pour valeur approchée de $\textstyle \int _ { a } ^ { b } f ( x )$ dx vaut 

$$
E _ {n} = \left| S _ {n} - \int_ {a} ^ {b} f (x) \mathrm{d} x \right|.
$$

Reprenant la relation (7) de la démonstration du théorème 18.3, on obtient la majoration 

$$
E _ {n} \leqslant \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} | f (x _ {i}) - f (x) | \mathrm{d} x
$$

où $\begin{array} { r } { x _ { i } = a + \frac { i } { n } ( b - a ) } \end{array}$ . Nous allons supposer que l'application f est dérivable sur $[ a , b ]$ tion f sur l 'intervalle $[ x _ { i } , x ]$ pour $x \in [ x _ { i } , x _ { i + 1 } ]$ fixé, indique l'existence d 'un réel $c _ { i } \in \rvert x _ { i } , x \lvert$ tel que 

$$
\left| f (x _ {i}) - f (x) \right| = (x - x _ {i}) \left| f ^ {\prime} (c _ {i}) \right| \leqslant M _ {1} (x - x _ {i})
$$

où $\begin{array} { r } { M _ { 1 } = \operatorname* { s u p } _ { x \in [ a , b ] } | f ^ { \prime } ( x ) | } \end{array}$ . On obtient donc 

$$
\begin{array}{l} E _ {n} \leqslant M _ {1} \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} (x - x _ {i}) \mathrm{d} x = M _ {1} \sum_ {i = 0} ^ {n - 1} \left[ \frac {1}{2} (x - x _ {i}) ^ {2} \right] _ {x _ {i}} ^ {x _ {i + 1}} \\ = M _ {1} \sum_ {i = 0} ^ {n - 1} \frac {1}{2} (x _ {i + 1} - x _ {i}) ^ {2} = M _ {1} \sum_ {i = 0} ^ {n - 1} \frac {1}{2 n ^ {2}} (b - a) ^ {2} = \frac {M _ {1} (b - a) ^ {2}}{2 n}. \end{array}
$$

L'erreur commise en approchant $\textstyle \int _ { a } ^ { b } f ( x )$ dx par $S _ { n }$ est donc majorée par $\begin{array} { r } { \mu _ { n } \ = \ \frac { M _ { 1 } ( b - a ) ^ { 2 } } { 2 n } } \end{array}$ • Si l'on souhaite que l'erreur soit inférieure à une valeur c fixée, il faut choisir n tel que 

$$
n \geqslant \eta_ {\varepsilon} \quad \mathrm{ou} \quad \eta_ {\varepsilon} = \frac {M _ {1} (b - a) ^ {2}}{2 \varepsilon}.
$$

Reprenons le calcul d'une valeur approchée de $\begin{array} { r } { \int _ { 0 } ^ { \frac { \pi } { 4 } } \sin ( x ) } \end{array}$ dx à l'aide des sommes de Riemann $S _ { n }$ . On a $\textstyle b - a = { \frac { \pi } { 4 } }$ et $M _ { 1 } = 1$ car la dérivée de la fonction sinus qui est la fonction cosinus est bornée par 1 . Pour que l 'erreur soit inférieure à $1 0 ^ { - 3 }$ , il faut d'après notre étude que $n \geqslant 3 0 9$ . Bien entendu, le réel $\mu _ { n }$ n 'est qu'un majorant de l'erreur et il est possible et même vraisemblable que l'on ait atteint une valeur approchée à la précision souhaitée pour des valeurs de l'indice n de la somme de Riemann plus petit que $\eta _ { \varepsilon }$ • Illustrons ce propos avec MAPLE. 

```matlab
> n:=309:
> printf("n = %3g | Sn = %6.6f | erreur = %6.6E \n", n, evalf(Sn(n)), evalf(abs(Iex-Sn(n))));
n = 309 | Sn = 0.291994 | erreur = 8.987992E-04 
```

Pour $n = 3 0 9$ , l'erreur commise est bien inférieure à la précision de $1 0 ^ { - 3 }$ . En fait , cette précision est atteinte pour des valeurs de n plus petites puisque 

$$
n = 2 7 8 \mid S n = 0. 2 9 1 8 9 4 \mid e r r e u r = 9. 9 9 0 4 4 3 E - 0 4
$$

La méthode que nous venons de décrire est une méthode d'intégration très connue qui porte le nom de méthode des rectangles à gauche. La méthode des rectangles à droite consiste, pour une subdivision uniforme $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de l 'intervalle $[ a , b ]$ à considérer la somme de Riemann pour $\zeta = ( x _ { i + 1 } ) _ { i = 0 , \dots , n - 1 }$ Elle possède les mêmes caractéristiques que la méthode des rectangles à gauche que nous venons d'étudier. Une autre méthode d 'intégration numérique bien connue est la méthode du point milieu qui consiste à prendre $\begin{array} { r } { \zeta _ { i } = \frac { 1 } { 2 } ( x _ { i + 1 } + x _ { i } ) } \end{array}$ c 'est-à-dire le milieu de l 'intervalle $[ x _ { i } , x _ { i + 1 } ]$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/7b52312f81cdc1c5dca300e94ca7b9bc10652872ca10be10b6158d5be4622686.jpg)



Fig. 8 Principe de la méthode des rectangles à gauche, de la méthode des rectangles à droite et de la méthode du point milieu


Reprenons notre exemple page 930 du calcul d'une valeur approchée de l'in tégrale $\begin{array} { r } { \int _ { 0 } ^ { \frac { \pi } { 4 } } \sin ( x ) } \end{array}$ dx à l'aide cette fois-ci des sommes de Riemann $S _ { n }$ correspondant à la formule de quadrature du point milieu, c'est-à-dire à l'aide des sommes de Riemann pour $\zeta = ( \zeta _ { i } ) _ { i = 0 , \dots , n - 1 } \ \mathrm { o } \dot { \mathrm { u } } \ \zeta _ { i } = \textstyle { \frac { 1 } { 2 } } ( x _ { i + 1 } + x _ { i } )$ 

```python
> Sn:= n-> (b-a)/n*sum(f(a+(i+1/2)*(b-a)/n), i=0..n-1):
> for n from 10 to 100 by 10 do
    printf("n = %3g | Sn = %.8f | erreur = %.6E \n",
    n, evalf(Sn(n)), evalf(abs(Iex-Sn(n)));
od;
n = 10 | Sn = 0.29296851 | erreur = 7.529320E-05
n = 20 | Sn = 0.29291204 | erreur = 1.882060E-05
n = 30 | Sn = 0.29290158 | erreur = 8.364400E-06
n = 40 | Sn = 0.29289792 | erreur = 4.704900E-06
n = 50 | Sn = 0.29289623 | erreur = 3.011100E-06
n = 60 | Sn = 0.29289531 | erreur = 2.090800E-06
n = 70 | Sn = 0.29289476 | erreur = 1.536400E-06
n = 80 | Sn = 0.29289440 | erreur = 1.176100E-06
n = 90 | Sn = 0.29289415 | erreur = 9.296000E-07
n = 100 | Sn = 0.29289397 | erreur = 7.525000E-07 
```

En comparant ces valeurs à celles de la page 930 correspondant à la méthode des rectangles à gauche, on observe la bien meilleure qualité de l'approxima tion fournie par la méthode du point milieu. L'analyse mathématique va nous permettre d'en comprendre la raison. L'erreur qui est commise en prenant la somme de Riemann $S _ { n }$ correspondant à la formule du point milieu pour valeur approchée de $\textstyle \int _ { a } ^ { b } f ( x )$ dx vaut $\begin{array} { r } { E _ { n } = \left| S _ { n } - \int _ { a } ^ { b } f ( x ) \right. } \end{array}$ dx l . Reprenant le raisonnement de la démonstration du théorème 18.3, on aboutit à 

$$
E _ {n} = \left| \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \left(f (\zeta_ {i}) - f (x)\right) \mathrm{d} x \right|
$$

où $\begin{array} { r } { x _ { i } = a + \frac { i } { n } ( b - a ) } \end{array}$ et $\begin{array} { r } { \zeta _ { i } = \frac { 1 } { 2 } ( x _ { i + 1 } + x _ { i } ) } \end{array}$ Supposant l'application f deux fois dérivable sur l'intervalle $[ a , b ]$ , la formule de Taylor-Lagrange <39l indique qu'il existe un réel $c _ { i }$ compris entre x et $\zeta _ { i }$ tel que 

$$
f (x) = f (\zeta_ {i}) + (x - \zeta_ {i}) f ^ {\prime} (\zeta_ {i}) + \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime \prime} (c _ {i}).
$$

On en déduit que 

$$
\begin{array}{r l} \int_ {x _ {i}} ^ {x _ {i + 1}} \left(f (\zeta_ {i}) - f (x)\right) \mathrm{d} x & = \int_ {x _ {i}} ^ {x _ {i + 1}} \left((x - \zeta_ {i}) f ^ {\prime} (\zeta_ {i}) + \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime \prime} (c _ {i})\right) \mathrm{d} x \\ & = \left[ \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime} (\zeta_ {i}) \right] _ {x _ {i}} ^ {x _ {i + 1}} + \int_ {x _ {i}} ^ {x _ {i + 1}} \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime \prime} (c _ {i}) \mathrm{d} x \\ & = \int_ {x _ {i}} ^ {x _ {i + 1}} \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime \prime} (c _ {i}) \mathrm{d} x. \end{array}
$$

On a donc 

$$
\begin{array}{l} E _ {n} = \left| \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \frac {1}{2} (x - \zeta_ {i}) ^ {2} f ^ {\prime \prime} (c _ {i}) \mathrm{d} x \right| \leqslant \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \frac {1}{2} (x - \zeta_ {i}) ^ {2} | f ^ {\prime \prime} (c _ {i}) | \mathrm{d} x \\ \leqslant M _ {2} \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \frac {1}{2} (x - \zeta_ {i}) ^ {2} \mathrm{d} x = M _ {2} \sum_ {i = 0} ^ {n - 1} \frac {1}{3} \left(\frac {h}{2}\right) ^ {3} = M _ {2} \frac {(b - a) ^ {3}}{2 4 n ^ {2}} \end{array}
$$

où $\begin{array} { r } { M _ { 2 } = \operatorname* { s u p } _ { x \in [ a , b ] } | f ^ { \prime \prime } ( x ) | } \end{array}$ et $\begin{array} { r } { h = x _ { i + 1 } - x _ { i } = \frac { 1 } { n } ( b - a ) } \end{array}$ . Ainsi, un majorant de l'erreur d'approximation pour la formule du point milieu est $M _ { 2 } \frac { ( b - a ) ^ { 3 } } { 2 4 n ^ { 2 } }$ alors qu'un majorant de l'erreur d'approximation pour la formule des rectangles à gauche est $M _ { 1 } \frac { ( b - a ) ^ { 2 } } { 2 n }$ • L'erreur diminue comme le carré de n pour la formule du point milieu alors qu 'elle ne diminue que linéairement avec n pour la formule des rectangles à gauche. 

Signalons qu'il existe d'autres méthodes plus eficaces que celle évoquées ici (40) pour calculer une valeur approchée d 'une intégrale 

## 18.4.4 Formules de la moyene

DÉFINITION 1 8 . 9 Soit f une application Riemann-intégrable sur $[ a , b ]$ $O n$ appelle valeur moyenne de f sur $[ a , b ]$ le réel $\begin{array} { r l } { \frac { 1 } { b - a } } & { { } \int _ { a } ^ { b } f ( t ) } \end{array}$ dt. 

$[ a , b ]$ , elle est bornée sur $[ a , b ]$ Notons $M = \operatorname* { s u p } _ { x \in [ a , b ] } f ( x )$ et $\begin{array} { r } { m = \operatorname* { i n f } _ { x \in [ a , b ] } f ( x ) } \end{array}$ ; puisque pour tout $x \in [ a , b ]$ on a $m \leqslant f ( x ) \leqslant { \ddot { M } }$ b, on en déduit que 

$$
(b - a) m \leqslant \int_ {a} ^ {b} f (t) \mathrm{d} t \leqslant (b - a) M.
$$

La valeur moyenne de $f$ sur $[ a , b ]$ est donc comprise entre m et $M$ . 

```txt
PROPOSITION 18.16 (Première formule de la moyenne)
Soit f une application continue sur [a, b]. Il existe un réel c ∈ ]a, b[ tel que
 [ \frac{1}{b-a} \int_{a}^{b} f(t) \, dt = f(c). ] 
```

Démonstration D ' après les propositions 1 8 . 7 et 18.8, l 'intégrale indéfinie associée à f sur $[ a , b ]$ qui est l'application $\begin{array} { r } { F : x \in [ a , b ] \mapsto \int _ { a } ^ { x } f ( \dot { t } ) } \end{array}$ dt est continue sur $[ a , b ]$ , dérivable sur $\textstyle \left| a , b \right|$ et de dérivée $f .$ . Le théorème des accroissements finis <sup><42l</sup> appliqué à la fonction F indique l 'existence d'un réel $c \in ] a$ , b[ tel que $F ( b ) - F ( a ) = F ^ { \prime } ( c ) \left( b - a \right)$ , c 'est-à-dire tel que 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = f (c) (b - a).
$$

L a première formule de l a moyenne découle de cette égalité. 

Interprétation graphique La première formule de la moyenne indique qu'il existe un réel c tel que l'aire (algébrique) comprise entre les droites d 'équations $x = a$ et $x = b ,$ , la représentation graphique de $f$ et l'axe des abscisses soit égale à l'aire (algébrique) du rectangle de longueur $b - a$ et de hauteur $f ( c )$ . Par exemple, si on considère l'application 

$$
f: x \in [ 0, 1 ] \longmapsto \sqrt {1 - x ^ {2}},
$$

la première formule de la moyenne indique, voir la figure 9, qu'il existe un réel c tel que l'aire du quart de disque centré en $( 0 , 0 )$ et de rayon 1 , qui vaut $\scriptstyle { \frac { 1 } { 4 } } \pi$ , soit égale à l 'aire du rectangle<sup><43l</sup> de longueur 1 et de hauteur $f ( c )$ , qui vaut $f ( c )$ Ce réel $c ,$ qui est unique, vaut $c = \textstyle { \sqrt { 1 - { \frac { 1 } { 1 6 } } \pi ^ { 2 } } }$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/954c8f076d185ee836446547b4e146c809d480fea0f8e80e3bd52fa82763b9d0.jpg)



Fig. 9 Interprétation de la première formule de la moyenne.


Remarque La formule de la moyenne admet la généralisation suivante que nous admettons : si $f$ est une application continue sur $[ a , b ]$ et g une application Riemann-intégrable sur $[ a , b ]$ et positive alors il existe un rée $c \in \left| a , b \right|$ tel que 

$$
\int_ {a} ^ {b} f (x) g (x) \mathrm{d} x = f (c) \int_ {a} ^ {b} g (x) \mathrm{d} x.
$$

## 18.4.5 Formule de Taylor reste intégral

THÉORÈME 18.4 (Formule de Taylor à reste intégral) Soit f une application de classe $\mathcal { C } ^ { n + 1 } \left( n \in \mathbb { N } \right)$ sur l 'intervalle $[ a , b ]$ . On a 

$$
f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \int_ {a} ^ {b} \frac {(b - t) ^ {n}}{n !} f ^ {(n + 1)} (t) \mathrm{d} t.
$$

Démonstration Raisonnons par récurrence en considérant le prédica ${ \mathcal P _ { n } }$ « pour toute application f de classe $\mathcal { C } ^ { n + 1 }$ sur l 'intervalle $[ a , b ]$ , on a 

$$
f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \int_ {a} ^ {b} \frac {(b - t) ^ {n}}{n !} f ^ {(n + 1)} (t) d t \gg .
$$

L'assertion $\mathcal { P } _ { 0 }$ est vraie puisque d'après le corollaire 1 8 . 3 , pour toute application $f$ de classe $\mathcal { C } ^ { 1 }$ sur un intervalle $[ a , b ]$ , on a 

$$
f (b) = f (a) + \int_ {a} ^ {b} f ^ {\prime} (t) \mathrm{d} t.
$$

Montrons que le prédicat $\mathcal { P } _ { n }$ est héréditaire. Pour cela montrons que si l'assertion $\mathcal { P } _ { n }$ est vraie pour un entier n donné alors l 'assertion $\mathcal { P } _ { n + 1 }$ est elle auss vraie. Considérons une application $f$ de classe $\mathcal { C } ^ { n + 2 }$ sur un intervalle [a, b] ; l'ap plication $f$ étant aussi de classe $\mathcal { C } ^ { n + 1 }$ sur $[ a , b ]$ , notre hypothèse de récurrence implique que 

$$
f (b) = \sum_ {k = 0} ^ {n} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \int_ {a} ^ {b} \frac {(b - t) ^ {n}}{n !} f ^ {(n + 1)} (t) d t.
$$

Une intégration par parties indique que 

$$
\begin{array}{r l} \int_ {a} ^ {b} \frac {(b - t) ^ {n}}{n !} f ^ {(n + 1)} (t) \mathrm{d} t & = \left[ - f ^ {(n + 1)} (t) \frac {(b - t) ^ {n + 1}}{(n + 1) !} \right] _ {a} ^ {b} + \int_ {a} ^ {b} \frac {(b - t) ^ {n + 1}}{(n + 1) !} f ^ {(n + 2)} (t) \mathrm{d} t \\ & = \frac {f ^ {(n + 1)} (a)}{(n + 1) !} (b - a) ^ {(n + 1)} + \int_ {a} ^ {b} \frac {(b - t) ^ {n + 1}}{(n + 1) !} f ^ {(n + 2)} (t) \mathrm{d} t. \end{array}
$$

En combinant ces deux expressions, on en déduit que 

$$
f (b) = \sum_ {k = 0} ^ {n + 1} \frac {f ^ {(k)} (a)}{k !} (b - a) ^ {k} + \int_ {a} ^ {b} \frac {(b - t) ^ {n + 1}}{(n + 1) !} f ^ {(n + 2)} (t) d t.
$$

Le prédicat est donc héréditaire et l'assertion $\mathcal { P } _ { n }$ est vraie pour tout $n \in \mathbb { N } .$ □ 

Avec la formule de Taylor-Lagrange (45) formule de Taylor à reste intégral est la troisième formule de Taylor que nous établissons. Ces formules difèrent par les hypothèses imposées sur la fonction $f$ considérée et par l'expression du reste. En général, seul le contexte incite à utiliser l 'une des formules plutôt qu 'une autre. 

EXERCICE 7 On considère la suite de terme général $\begin{array} { r } { I _ { n } = \int _ { 0 } ^ { 1 } \frac { x ^ { n } } { 1 + x ^ { n } } } \end{array}$ dx. 1 - En utilisant le théorème d'encadrement , montrer que la suite $( I _ { n } ) _ { n \in \mathbb { N } }$ converge vers O. 

2 - En utilisant une intégration par parties , montrer que pour tout $n \in \mathbb { N } ^ { * }$ on a $\begin{array} { r } { n I _ { n } = \ln ( 2 ) - \int _ { 0 } ^ { 1 } \ln ( 1 + x ^ { n } ) } \end{array}$ dx. 

3 - En utilisant la formule de Taylor à reste intégral , montrer que pour tout $t \in \mathbb { R } _ { + } ^ { * }$ on a ln $( 1 + t ) \leqslant t .$ En déduire un équivalent de $I _ { n }$ lorsque n tend vers +o. 

## 18.5 Méthodes de calcul de primitives

On trouvera dans cette section un certain nombre de procédés permettant de calculer les primitives de fonctions courantes . Cette liste n 'est pas exhaustive et les procédés proposés ne fournissent pas toujours la façon la plus rapide de calculer la primitive mais une manière systématique pour aboutir au résul tat. D 'autre part certaines primitives ne s'expriment pas à l'aide des fonctions usuelles . C 'est le cas par exemple de $\textstyle \int \exp ( x ^ { 2 } )$ dx. Les logiciels de calcul formel tel savent calculer les primitives et rendent vaine toute virtuosité mentale dans le calcul des primitives. Il est cependant important de connaître les procédés classiques de calcul de primitives pour la suite du cours d'analyse. 

## 18.5.1 Intégration d'une fonction rationelle

Soit $F = P / Q$ une fraction rationnelle irréductible<sup><46l</sup> dans JR(X . On cherche à calculer une primitive de la fonction rationnelle $x \mapsto F ( x )$ . On assimile au niveau des notations , une fraction rationnelle à la fonction rationnelle qui lu est associée et un polynôme à la fonction polynomiale qui lui est associée. 

## Cas général

polynomiale, d'éléments simples de première espèce et d'éléments simples de seconde espèce. 

Une primitive de la fonction polynomiale s'obtient sans grande dificulté. 

Un élément simple de première espèce est de la forme $u ( x ) = { \frac { \alpha } { ( x - \beta ) ^ { n } } }$ avec $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ et $n \in \mathbb { N } ^ { * }$ . Une primitive U de u est donnée par 

$$
\begin{array}{l l} U (x) = \frac {\alpha}{1 - n}   \frac {1}{(x - \beta) ^ {n - 1}} & \text { si } n \neq 1; \\ U (x) = \alpha   \ln (| x - \beta |) & \text { si } n = 1. \end{array}
$$

Un élément simple de seconde espèce est de la forme $v ( x ) = { \frac { \alpha x + \beta } { ( x ^ { 2 } + \gamma x + \delta ) ^ { n } } }$ avec $n \in \mathbb { N } ^ { * }$ et $( \alpha , \beta , \gamma , \delta ) \in \mathbb { R } ^ { 4 }$ tel que $\Delta = \gamma ^ { 2 } - 4 \delta < 0$ . On a 

$$
\begin{array}{c} x ^ {2} + \gamma x + \delta = \left(x + \frac {1}{2} \gamma\right) ^ {2} + \underbrace {\delta - \frac {1}{4} \gamma^ {2}} _ {= - \frac {1}{4} \Delta} = \left(x + \frac {1}{2} \gamma\right) ^ {2} - \frac {1}{4} \Delta \\ = \frac {- \Delta}{4} \left(\frac {4}{- \Delta} \left(x + \frac {1}{2} \gamma\right) ^ {2} + 1\right) = \frac {- \Delta}{4} \left(1 + \left(\frac {2 x + \gamma}{\sqrt {- \Delta}}\right) ^ {2}\right). \end{array}
$$

Le changement de variable $\begin{array} { r } { t = \frac { 1 } { \sqrt { - \Delta } } ( 2 x + \gamma ) } \end{array}$ conduit au calcul des primitives suivantes : 

$$
I _ {n} (t) = \int {\frac {2 t}{(1 + t ^ {2}) ^ {n}}} \mathrm{d} t \quad \mathrm{et} \quad J _ {n} (t) = \int {\frac {1}{(1 + t ^ {2}) ^ {n}}} \mathrm{d} t.
$$

On obtient immédiatement, 

$$
\begin{array}{l l} & I _ {n} (t) = \frac {1}{1 - n} \frac {1}{(1 + t ^ {2}) ^ {n - 1}} \qquad \text { si } n > 1; \\ \text { et } & I _ {n} (t) = \ln (| 1 + t ^ {2} |) \qquad \text { si } n = 1. \end{array}
$$

L a fonction $J _ { n }$ est calculée par l a formule de récurrence suivante obtenue par primitivation par parties , voir page 92 1 pour le détail du calcul 

$$
J _ {1} (t) = \arctan (t) \quad \text { et } \quad \forall n \in \mathbb {N} ^ {*} \quad J _ {n + 1} (t) = \frac {2 n - 1}{2 n}   J _ {n} (t) + \frac {t}{2 n (1 + t ^ {2}) ^ {n}}.
$$

On a en particulier $J _ { 2 } ( t ) = \frac { 1 } { 2 } \arctan ( t ) + \frac { t } { 2 ( 1 + t ^ { 2 } ) } .$ 

Exemple Cherchons une primitive sur chacun des intervalles $] - \infty , - 1 [$ et $] - 1 , + \infty [$ de la fonction 

$$
f: x \longmapsto \frac {x ^ {2} - 3 x - 2}{(x + 1) ^ {2} (x ^ {2} + x + 1) ^ {2}}.
$$

$$
{\frac {x ^ {2} - 3 x - 2}{(x + 1) ^ {2} (x ^ {2} + x + 1) ^ {2}}} = - {\frac {1}{x + 1}} + {\frac {2}{(x + 1) ^ {2}}} + {\frac {x - 2}{x ^ {2} + x + 1}} + {\frac {3 x - 1}{(x ^ {2} + x + 1) ^ {2}}}.
$$

On obtient immédiatement une primitive des deux premiers termes de la dé composition en éléments simples de $f$ : 

$$
\int \frac {1}{x + 1} \mathrm{d} x = \ln (| x + 1 |) \quad \text {et} \quad \int \frac {2}{(x + 1) ^ {2}} \mathrm{d} x = - \frac {2}{x + 1}.
$$

Intéressons-nous au calcul d'une primitive des 2 éléments simples de seconde espèce. On a 

$$
x ^ {2} + x + 1 = (x ^ {2} + 2 \frac {1}{2} x + \frac {1}{4}) + \frac {3}{4} = (x + \frac {1}{2}) ^ {2} + \frac {3}{4} = \frac {3}{4} \big ((\frac {2}{\sqrt {3}} x + \frac {1}{\sqrt {3}}) ^ {2} + 1 \big).
$$

Nous allons efectuer le changement de variable $\begin{array} { r } { y = \frac { 2 } { \sqrt { 3 } } x + \frac { 1 } { \sqrt { 3 } } } \end{array}$ , voir la proposition 18. 14, page 9 1 6 . On a $\begin{array} { r } { x = \frac { \sqrt { 3 } } { 2 } y - \frac { 1 } { 2 } } \end{array}$ et l ' application $\phi : y \in \mathbb { R } \mapsto { \frac { \sqrt { 3 } } { 2 } } y - { \frac { 1 } { 2 } } \in \mathbb { R }$ est clairement un diféomorphisme. Soient 

$$
g _ {1}: x \in \mathbb {R} \longmapsto \frac {x - 2}{x ^ {2} + x + 1} \quad \text { et } \quad g _ {2}: x \in \mathbb {R} \longmapsto \frac {3 x - 1}{(x ^ {2} + x + 1) ^ {2}}.
$$

La seconde formule de changement de variable pour une primitive indique que 

$$
\begin{array}{r l} \int g _ {1} (x) \mathrm{d} x & = \left[ \int g _ {1} (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} = \left[ \frac {\sqrt {3}}{2} \int \frac {\frac {\sqrt {3}}{2} y - \frac {5}{2}}{\frac {3}{4} (1 + y ^ {2})} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} \\ & = \frac {1}{2} \left[ \int \frac {2 y}{1 + y ^ {2}} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} - \frac {5}{\sqrt {3}} \left[ \int \frac {1}{1 + y ^ {2}} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} \\ & = \frac {1}{2} \left[ \ln (| 1 + y ^ {2} |) \right] _ {y = \phi^ {- 1} (x)} - \frac {5}{\sqrt {3}} \left[ \arctan (y) \right] _ {y = \phi^ {- 1} (x)} \\ & = \frac {1}{2} \ln (| 1 + \phi^ {- 1} (x) ^ {2} |) - \frac {5}{\sqrt {3}} \arctan (\phi^ {- 1} (x)). \end{array}
$$

On a aussi 

$$
\begin{array}{l} \int g _ {2} (x) \mathrm{d} x = \left[ \int g _ {2} (\phi (y)) \phi^ {\prime} (y) \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} = \left[ \frac {\sqrt {3}}{2} \int \frac {\frac {3 \sqrt {3}}{2} y - \frac {5}{2}}{\frac {9}{1 6} (1 + y ^ {2}) ^ {2}} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} \\ \qquad = 2 \left[ \int \frac {2 y}{(1 + y ^ {2}) ^ {2}} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} - \frac {2 0}{3 \sqrt {3}} \left[ \int \frac {1}{(1 + y ^ {2}) ^ {2}} \mathrm{d} y \right] _ {y = \phi^ {- 1} (x)} \\ \qquad = 2 \left[ - \frac {1}{1 + y ^ {2}} \right] _ {y = \phi^ {- 1} (x)} - \frac {2 0}{3 \sqrt {3}} \left[ J _ {2} (y) \right] _ {y = \phi^ {- 1} (x)} \\ \qquad = - \frac {2}{1 + \phi^ {- 1} (x) ^ {2}} - \frac {1 0}{3 \sqrt {3}} \left(\arctan (\phi^ {- 1} (x)) + \frac {\phi^ {- 1} (x)}{1 + \phi^ {- 1} (x) ^ {2}}\right) \\ \qquad = - \frac {1 0}{3 \sqrt {3}} \arctan (\phi^ {- 1} (x)) - \frac {2 - \frac {1 0}{3 \sqrt {3}} \phi^ {- 1} (x)}{1 + \phi^ {- 1} (x) ^ {2}}. \end{array}
$$

Compte tenu du fait que $\begin{array} { r } { \phi ^ { - 1 } ( x ) = \frac { 2 } { \sqrt { 3 } } x + \frac { 1 } { \sqrt { 3 } } } \end{array}$ , on obtient finalement 

$$
\begin{array}{r l} \int f (x) \mathrm{d} x & = - \frac {2}{x + 1} - \ln (| x + 1 |) + \frac {1}{2} \ln (x ^ {2} + x + 1) \\ & \quad - \frac {2 5}{3 \sqrt {3}} \arctan (\frac {1}{\sqrt {3}} (2 x + 1)) - \frac {5 x + 7}{3 (x ^ {2} + x + 1)}. \end{array}
$$

C 'est le résultat que trouve également à ceci près que la valeur absolue dans l'expression de $\ln ( | x + 1 | )$ est omise ce qui pose un problème pour l'expression de la primitive sur $] - \infty , - 1 [$ 

$$
> \text { int } ((x ^ {2} - 3 * x - 2) / ((x + 1) ^ {2} * (x ^ {2} + x + 1) ^ {2}), x);
$$

$$
\begin{array}{c} \frac {1}{2} \ln (x ^ {2} + x + 1) - \frac {2 5}{9} \sqrt {3} \arctan \left(\frac {1}{3} (2 x + 1) \sqrt {3}\right) - \frac {2}{x + 1} - \ln (x + 1) \\ + \frac {1}{3} \frac {- 5 x - 7}{x ^ {2} + x + 1} \end{array}
$$

C <sup>.</sup> uli d <sup>.</sup> <sup>.</sup> <sup>.</sup> d l c as partie er es prnmtives e a 1orm $\int { \frac { A x + B } { a x ^ { 2 } + b x + c } }$ d x 

Pour des primitives de la forme $\int { \frac { A x + B } { a x ^ { 2 } + b x + c } } \mathrm { d } x$ , la procédure de calcul de la primitive d'une fraction rationnelle décrite précédemment peut être simplifiée en remarquant que 

$$
\int \frac {A x + B}{a x ^ {2} + b x + c} \mathrm{d} x = \frac {A}{2 a} \int \frac {2 a x + b}{a x ^ {2} + b x + c} \mathrm{d} x + \underbrace {\left(B - \frac {A b}{2 a}\right)} _ {= D} \int \frac {1}{a x ^ {2} + b x + c} \mathrm{d} x.
$$

Le premier terme a pour primitive $\scriptstyle { \frac { A } { 2 a } }$ ln $( \left| a x ^ { 2 } + b x + c \right| )$ . Pour calculer le second terme, trois cas sont à envisager suivant le signe de $\dot { \Delta } = b ^ { 2 } - 4 a c .$ 

1 . Si $\Delta > 0$ alors le polynôme $a X ^ { 2 } + b X + c { \mathsf { a } }$ dmet deux racines réelles distinctes $x _ { 1 }$ et $x _ { 2 }$ et $a x ^ { 2 } + b x + c = a ( x - x _ { 1 } ) ( x - x _ { 2 } )$ . A partir de la décomposition en éléments simples 

$$
\frac {1}{a x ^ {2} + b x + c} = \frac {\alpha}{x - x _ {1}} + \frac {\beta}{x - x _ {1}}
$$

où $( \alpha , \beta ) \in \mathbb { R } ^ { 2 }$ , on obtient 

$$
\begin{array}{r l} \int \frac {1}{a x ^ {2} + b x + c} \mathrm{d} x & = \int \frac {\alpha}{x - x _ {1}} \mathrm{d} x + \int \frac {\beta}{x - x _ {2}} \mathrm{d} x \\ & = \alpha \ln (| x - x _ {1} |) + \beta \ln (| x - x _ {2} |) \end{array}
$$

2 . S i $\Delta = 0$ alors l e polynôme $a X ^ { 2 } + b X + c$ admet une unique racine réelle $x _ { 1 }$ et $a x ^ { 2 } + b x + c = a ( x - x _ { 1 } ) ^ { 2 }$ . On en déduit que 

$$
\int \frac {1}{a x ^ {2} + b x + c} \mathrm{d} x = \frac {1}{a} \int \frac {1}{(x - x _ {1}) ^ {2}} \mathrm{d} x = - \frac {1}{a (x - x _ {1})}.
$$

3 . Si $\Delta < 0$ alors le polynôme $a X ^ { 2 } + b X + c \mathbf { n } ^ { \prime } \mathbf { a }$ pas de racine réelle. On efectue la transformation d'écriture 

$$
a x ^ {2} + b x + c = a \left(\left(x + \frac {b}{2 a}\right) ^ {2} + \underbrace {\frac {c}{a ^ {2}} - \frac {b ^ {2}}{4 a ^ {2}}} _ {= - \frac {\Delta}{4 a ^ {2}}}\right) = \frac {- \Delta}{4 a} \left(1 + \left(\frac {2 a x + b}{\sqrt {- \Delta}}\right) ^ {2}\right)
$$

et en utilisant le changement de variable $t = ( 2 a x + b ) / \sqrt { - \Delta }$ , on obtient 

$$
\begin{array}{r c l} \int {\frac {1}{a x ^ {2} + b x + c}} \mathrm{d} x & = & \left[ \frac {2}{\sqrt {- \Delta}} \int {\frac {1}{1 + t ^ {2}}} \mathrm{d} t \right] _ {t = (2 a x + b) / \sqrt {- \Delta}} \\ & = & \frac {2}{\sqrt {- \Delta}} \arctan \left(\frac {2 a x + b}{\sqrt {- \Delta}}\right). \end{array}
$$

## Exemples

1 C 1 1 · ' t ' d . a cu ons une pnm1 ive e $f : x \mapsto { \frac { 4 x + 3 } { x ^ { 2 } - 3 x + 2 } }$ sur chacun des intervalle $] - \infty , 1 [ , ] 1 , 2 [ \mathrm { e t } ] 2 , + \infty [ \cdot$ . On a 

$$
f (x) = 2 \frac {2 x - 3}{x ^ {2} - 3 x + 2} + 9 \frac {1}{x ^ {2} - 3 x + 2} = 2 \frac {u ^ {\prime} (x)}{u (x)} + \frac {9}{u (x)}
$$

où $u : x \mapsto x ^ { 2 } - 3 x + 2$ est une fonction polynomiale dont les deux racines réelles sont 1 et 2 . D 'une part , on a 

$$
\int {\frac {u ^ {\prime} (x)}{u (x)}} \mathrm{d} x = \ln (| u (x) |) = \ln (| x ^ {2} - 3 x + 2 |) = \ln (| x - 1 |) + \ln (| x - 2 |).
$$

D 'autre part , la décomposition en éléments simples 

$$
\frac {1}{x ^ {2} - 3 x + 2} = \frac {1}{x - 2} - \frac {1}{x - 1}
$$

conduit à 

$$
\int \frac {1}{x ^ {2} - 3 x + 2} \mathrm{d} x = \int \frac {1}{x - 2} \mathrm{d} x - \int \frac {1}{x - 1} \mathrm{d} x = \ln (| x - 2 |) - \ln (| x - 1 |).
$$

On obtient finalement 

$$
\int \frac {4 x + 3}{x ^ {2} - 3 x + 2} \mathrm{d} x = 1 1 \ln (| x - 2 |) - 7 \ln (| x - 1 |).
$$

2 C <sub>1</sub> <sub>1</sub> d . a cu ons une pnm1t1ve e $f : x \mapsto { \frac { 6 x + 3 } { x ^ { 2 } + 2 x + 1 } }$ h d Il sur c acun es mterva es $] - \infty , - 1 [ \mathrm { \ e t \ } ] - 1 , + \infty [ \cdot$ . On a 

$$
\frac {6 x + 3}{x ^ {2} + 2 x + 1} = 3 \frac {2 x + 2}{x ^ {2} + 2 x + 1} - \frac {3}{x ^ {2} + 2 x + 1} = 3 \frac {u ^ {\prime} (x)}{u (x)} - \frac {3}{u (x)}
$$

où $u : x \mapsto x ^ { 2 } + 2 x + 1$ est une fonction polynomiale qui admet pour racine double - 1 . D 'une part , on a 

$$
\int \frac {u ^ {\prime} (x)}{u (x)} \mathrm{d} x = \ln (| u (x) |) = \ln (| x ^ {2} + 2 x + 1 |) = \ln ((x + 1) ^ {2}) = 2 \ln (| x + 1 |),
$$

et $\mathrm { d } '$ autre part 

$$
\int {\frac {1}{x ^ {2} + 2 x + 1}} \mathrm{d} x = \int {\frac {1}{(x + 1) ^ {2}}} \mathrm{d} x = - {\frac {1}{1 + x}}.
$$

On en conclut que 

$$
\int {\frac {6 x + 3}{x ^ {2} + 2 x + 1}} \mathrm{d} x = 6 \ln (| x + 1 |) + {\frac {3}{x + 1}}.
$$

C <sub>1</sub> <sub>1</sub> d 3 . a cu ons une pnm1t1ve e $f : x \mapsto { \frac { 2 x + 1 } { x ^ { 2 } + 4 x + 6 } }$ <sub>1Tl</sub> <sub>0</sub> sur JN.. n a 

$$
\frac {2 x + 1}{x ^ {2} + 4 x + 6} = \frac {2 x + 4}{x ^ {2} + 4 x + 6} - \frac {3}{x ^ {2} + 4 x + 6} = \frac {u ^ {\prime} (x)}{u (x)} - \frac {3}{u (x)}
$$

où $u : x \mapsto x ^ { 2 } + 4 x + 6$ est une fonction polynomiale sans racine réelle $\operatorname { D ' } _ { \mathrm { u n e } }$ part, on a 

$$
\int {\frac {u ^ {\prime} (x)}{u (x)}} \mathrm{d} x = \ln (| u (x) |) = \ln (x ^ {2} + 4 x + 6).
$$

D 'autre part , $\begin{array} { r } { u ( x ) = ( x + 2 ) ^ { 2 } + 2 \big ( \big ( \frac { 1 } { \sqrt { 2 } } x + \sqrt { 2 } \big ) ^ { 2 } + 1 \big ) } \end{array}$ de sorte que 

$$
\int \frac {1}{u (x)} \mathrm{d} x = \frac {1}{2} \int \frac {1}{1 + \left(\frac {1}{\sqrt {2}} x + \sqrt {2}\right) ^ {2}} \mathrm{d} x = \frac {1}{\sqrt {2}} \int \frac {1}{1 + \phi (x) ^ {2}} \phi^ {\prime} (x) \mathrm{d} x
$$

où $\phi : x \mapsto { \textstyle { \frac { 1 } { \sqrt { 2 } } } } x + { \sqrt { 2 } } .$ . La première formule du changement de variable pour une primitive indique que 

$$
\int \frac {1}{u (x)} \mathrm{d} x = \frac {1}{\sqrt {2}} \left[ \int \frac {1}{1 + t ^ {2}} \mathrm{d} t \right] _ {t = \phi (x)} = \frac {1}{\sqrt {2}} \arctan (\phi (x)).
$$

Finalement, on en conclut que 

$$
\int \frac {2 x + 1}{x ^ {2} + 4 x + 6} \mathrm{d} x = \ln (x ^ {2} + 4 x + 6) - \frac {3}{\sqrt {2}} \arctan \left(\frac {1}{\sqrt {2}} (x + 2)\right).
$$

## 18.5.2 Intégration d'une fonction rationnelle en sinus hyperbolique et cosinus hyperbolique

Le changement de variable $\scriptstyle t \ = \ e ^ { x }$ conduit au calcul de la primitive d'une fonction rationnelle en la variable t. On peut alors utiliser la méthode décrite à la section 1 8 . 5 . 1 . Illustrons cette méthode sur un exemple. 

Exemple Calculons une primitive de $f : x \mapsto { \frac { \mathrm { e } ^ { x } } { \mathrm { c h } ( x ) \ \mathrm { s h } ( x ) } }$ sur chacun des intervalles $] - \infty , 0 [$ et $\mathrm { l } 0 , + \infty [ $ . L'application $\phi : t \in ] \dot { 0 , } + \dot { \infty } [ \mapsto \ln ( t ) \in \mathbb { R }$ est un diféomorphisme dont la bijection réciproque est $\phi ^ { - 1 } : x \in \mathbb { R } \mapsto \mathsf { e } ^ { x }$ . D ' après la seconde formule du changement de variable pour une primitive considérée sur chacun des deux intervalles $] - \infty , 0 [$ [ et $\scriptstyle | 0 , + \infty |$ séparément, on a 

$$
\int f (x) \mathrm{d} x = \left[ \int f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t \right] _ {t = \phi^ {- 1} (x)} = \left[ \int \frac {1}{\operatorname{ch} (\ln (t)) \operatorname{sh} (\ln (t))} \mathrm{d} t \right] _ {t = \mathrm{e} ^ {x}}.
$$

On a ch(ln (t) ) sh $\begin{array} { r } { ( \ln ( t ) ) = \frac { 1 } { 4 t ^ { 2 } } ( t ^ { 2 } + 1 ) ( t ^ { 2 } - 1 ) } \end{array}$ et la décomposition en éléments simples 

$$
{\frac {4 t ^ {2}}{(t ^ {2} + 1) (t ^ {2} - 1)}} = {\frac {2}{t ^ {2} + 1}} + {\frac {1}{t - 1}} - {\frac {1}{t + 1}}
$$

conduit à 

$$
\int \frac {1}{\operatorname{ch} (\ln (t)) \operatorname{sh} (\ln (t))} \mathrm{d} t = 2 \arctan (t) + \ln (| t - 1 |) - \ln (| t + 1 |).
$$

O n en conclut que 

$$
\int {\frac {\mathrm{e} ^ {x}}{\operatorname{ch} (x) \operatorname{sh} (x)}} = 2 \arctan (\mathrm{e} ^ {x}) + \ln \left(\frac {| \mathrm{e} ^ {x} - 1 |}{\mathrm{e} ^ {x} + 1}\right).
$$

## 18.5.3 Intégration d'une fonction rationnelle en sinus et cosinus

## Cas général

Le changement de variable $t = \tan ( x / 2 )$ conduit au calcul de la primitive d'une fonction rationnelle en la variable t. On peut alors utiliser la méthode décrite à la section 1 8 . 5 . 1 . Illustrons cette méthode sur un exemple 

Exemple Calculons sur $| 0 , \pi |$ une primitive de la fonction $f : x \mapsto 1 / \sin ( x )$ La fonction $\phi : t \in \mathbb { R } _ { + } ^ { * } \mapsto 2$ arctan(t) est un diféomorphisme de $\mathbb { R } _ { + } ^ { * }$ dans $| 0 , \pi |$ dont la bijection réciproque est $\phi ^ { - 1 } : x \in ] 0 , \pi [ \mapsto \tan ( x / 2 )$ . D 'après la seconde formule du changement de variable pour une primitive, on a 

$$
\begin{array}{r l} \int \frac {1}{\sin (x)} \mathrm{d} x & = \left[ \int \frac {\phi^ {\prime} (t)}{\sin (\phi (t))} \mathrm{d} t \right] _ {t = \phi^ {- 1} (x)} \\ & = \left[ \int \frac {1}{\sin (2 \arctan (t))} \frac {2}{1 + t ^ {2}} \mathrm{d} t \right] _ {t = \phi^ {- 1} (x)}. \end{array}
$$

Pour tout $\alpha \in \mathbb { R }$ , on a 

$$
\sin (2 \alpha) = 2 \cos (\alpha) \sin (\alpha) = 2 \cos^ {2} (\alpha) \tan (\alpha) = 2 \frac {\tan (\alpha)}{1 + \tan^ {2} (\alpha)}
$$

ce qui implique que 

$$
\sin (2 \arctan (t)) = 2 \frac {\tan (\arctan (t))}{1 + \tan^ {2} (\arctan (t))} = \frac {2 t}{1 + t ^ {2}}.
$$

On en déduit que sur $| 0 , \pi | ,$ 

$$
\begin{array}{r l} & {\int \frac {1}{\sin (x)} \mathrm{d} x = \left[ \int \frac {1}{t} \mathrm{d} t \right] _ {t = \tan (\frac {x}{2})} = \left[ \ln (| t |) \right] _ {t = \tan (\frac {x}{2})}} \\ & {\qquad = \ln \left(\tan (x / 2)\right).} \end{array}
$$

On notera que la valeur absolue peut être enlevée car pour $x \in ] 0 , \pi [ ,$ on a tan $( x / 2 ) > 0 .$ . On pourra vérifier que sur chaque intervalle $I _ { n }$ de la forme $\left| n \pi , ( n + 1 ) \pi \right|$ les primitives de $x \mapsto 1 / \sin ( x )$ sont les fonctions de la forme $x \mapsto \ln \left( | \tan ( x / 2 ) | \right) + c _ { n } \ \mathrm { o i d } \ c _ { n } \in \mathbb { R }$ 

## Règles de Bioche

On peut , dans certains cas , simplifier les calculs de $\textstyle \int f ( x )$ dx où f est une fraction rationnelle en sinus, cosinus et tangente par un changement de variable adapté aux propriétés de la fonction f à intégrer. Ces changements de variables ( 4 ) sont connues sous le nom de regles de Bzoche 

- Si f est impaire, on fait le changement de variable $t = \cos ( x )$ 

- Si f vérifie $f ( \pi - x ) = - f ( x )$ , on fait le changement de variable $t = \sin ( x )$ 

- Si f est 7r périodique, on fait le changement de variable $t = \tan ( x )$ 

Cas d'une fonction polynomiale en sin( x) , cos( x) 

Pour calculer une primitive de s $\mathrm { i n } ^ { p } ( x ) \cos ^ { q } ( x )$ on peut efectuer les changements de variables suivants selon la parité de p et q. 

- Si p est pair et q impair, on fait le changement de variable $t = \sin ( x )$ 

- Si p et q sont impairs, on fait le changement de variable $t = \sin ( x )$ ou $t = \cos ( x )$ 

- S i p est impair e t q pair, o n fait l e changement d e variable $t = \cos ( x )$ 

- Si p et q sont pairs, on utilise les formules de trigonométrie pour exprimer $\sin ^ { p } ( x ) \cos ^ { q } ( x )$ en fonction de l'angle double 2x ce qui permet de retomber sur les cas envisagés ci-dessus . 

## 18.5.4 Intégration d'une fonction rationnelle à radical du second degré

On s'intéresse au calcul d'une primitive de la fonction $\textstyle f : x \mapsto { \frac { A x + B } { \sqrt { a x ^ { 2 } + b x + c } } }$ qui est définie sur l 'ensemble 

$$
\mathcal {D} = \left\{x \in \mathbb {R} \mid a x ^ {2} + b x + c > 0 \right\}.
$$

Pour $x \in \mathcal { D }$ , on a 

$$
f (x) = \frac {A x + B}{\sqrt {a x ^ {2} + b x + c}} = \frac {A}{2 a} \frac {2 a x + b}{\sqrt {a x ^ {2} + b x + c}} + \underbrace {\left(B - \frac {A b}{2 a}\right)} _ {= D} \frac {1}{\sqrt {a x ^ {2} + b x + c}}.
$$

Le premier terme a pour primitive $\textstyle { \frac { A } { a } } { \sqrt { a x ^ { 2 } + b x + c } } .$ . Pour calculer le second terme quatre cas sont à envisager suivant le signe de $\Delta = b ^ { 2 } - 4 a c$ 

1 . Si $\Delta = 0$ et $a > 0$ alors il existe $x _ { 0 } \in \mathbb { R }$ tel que $a x ^ { 2 } + b x + c = a ( x - x _ { 0 } ) ^ { 2 }$ 

On a ${ \sqrt { a x ^ { 2 } + b x + c } } = { \sqrt { a } } \ | x - x _ { 0 } |$ et 

$$
\int {\frac {1}{\sqrt {a x ^ {2} + b x + c}}} \mathrm{d} x = \frac {1}{\sqrt {a}} \ln (| x - x _ {0} |).
$$

2. Si $\Delta > 0$ et $a > 0$ alors 

$$
\begin{array}{c} a x ^ {2} + b x + c = a \Bigg (\left(x + \frac {b}{2 a}\right) ^ {2} \underbrace {- \frac {b ^ {2}}{4 a ^ {2}} + \frac {c}{a}} _ {= - \Delta / 4 a ^ {2}} \Bigg) = \frac {\Delta}{4 a} \left(\frac {4 a ^ {2}}{\Delta} \left(x + \frac {b}{2 a}\right) ^ {2} - 1\right) \\ = \frac {\Delta}{4 a} \left(\left(\frac {2 a}{\sqrt {\Delta}} x + \frac {b}{\sqrt {\Delta}}\right) ^ {2} - 1\right). \end{array}
$$

On efectue le changement de variable $\begin{array} { r } { t = \frac { 2 a } { \sqrt { \Delta } } x + \frac { b } { \sqrt { \Delta } } } \end{array}$ et on est amené à considérer la primitive $\int ( t ^ { 2 } - 1 ) ^ { - \frac { 1 } { 2 } }$ dt qui correspond à la fonction argument cosinus hyperbolique. 

3. Si $\Delta > 0$ et $a < 0$ alors 

$$
\begin{array}{c} a x ^ {2} + b x + c = a \left(\left(x + \frac {b}{2 a}\right) ^ {2} \underbrace {- \frac {b ^ {2}}{4 a ^ {2}} + \frac {c}{a}} _ {= - \Delta / 4 a ^ {2}}\right) = - \frac {\Delta}{4 a} \left(\frac {- 4 a ^ {2}}{\Delta} \left(x + \frac {b}{2 a}\right) ^ {2} + 1\right) \\ = - \frac {\Delta}{4 a} \left(1 - \left(\frac {2 a}{\sqrt {\Delta}} x + \frac {b}{\sqrt {\Delta}}\right) ^ {2}\right). \end{array}
$$

On efectue le changement de variable $\begin{array} { r } { t = \frac { 2 a } { \sqrt { \Delta } } x + \frac { b } { \sqrt { \Delta } } } \end{array}$ et on est amené à considérer la primitive $\scriptstyle \int ( 1 - t ^ { 2 } ) ^ { - { \frac { 1 } { 2 } } }$ dt qui correspond à la fonction arc-sinus. 4 . Si $\Delta < 0$ alors 

$$
\begin{array}{c} a x ^ {2} + b x + c = a \left(\left(x + \frac {b}{2 a}\right) ^ {2} \underbrace {- \frac {b ^ {2}}{4 a ^ {2}} + \frac {c}{a}} _ {= - \Delta / 4 a ^ {2}}\right) = \frac {- \Delta}{4 a} \left(\frac {4 a ^ {2}}{- \Delta} \left(x + \frac {b}{2 a}\right) ^ {2} + 1\right) \\ = \frac {- \Delta}{4 a} \left(\left(\frac {2 a}{\sqrt {- \Delta}} x + \frac {b}{\sqrt {- \Delta}}\right) ^ {2} + 1\right). \end{array}
$$

On efectue alors le changement de variable $\begin{array} { r } { t { } = \frac { 2 a } { \sqrt { - \Delta } } x + \frac { b } { \sqrt { - \Delta } } } \end{array}$ et on est amené à considérer la primitive $\int ( 1 + t ^ { 2 } ) ^ { - \frac { 1 } { 2 } }$ dt qui correspond à la fonction argument sinus hyperbolique. 

Exemple Calculons la primitive sur � de la fonction $\textstyle f : x \mapsto { \frac { 2 x + 1 } { \sqrt { x ^ { 2 } + 4 x + 6 } } }$ . On a 

$$
f (x) = \frac {2 x + 1}{\sqrt {x ^ {2} + 4 x + 6}} = \frac {2 x + 4}{\sqrt {x ^ {2} + 4 x + 6}} - \frac {3}{\sqrt {x ^ {2} + 4 x + 6}} = \frac {\phi^ {\prime} (x)}{\sqrt {\phi (x)}} - 3 \frac {1}{\sqrt {\phi (x)}}
$$

où $\phi : x \mapsto x ^ { 2 } + 4 x + 6$ est une fonction polynomiale sans racine réelle. On a 

$$
\int \frac {\phi^ {\prime} (x)}{\sqrt {\phi (x)}} \mathrm{d} x = \left[ \int \frac {1}{\sqrt {t}} \mathrm{d} t \right] _ {t = \phi (x)} = \left[ 2 \sqrt {t} \right] _ {t = \phi (x)} = 2 \sqrt {x ^ {2} + 4 x + 6}.
$$

Pour tout $x \in \mathbb { R } ,$ on a 

$$
x ^ {2} + 4 x + 6 = (x + 2) ^ {2} + 2 = 2 \Big (\big (\frac {1}{\sqrt {2}} x + \sqrt {2} \big) ^ {2} + 1 \Big) = 2 (\psi (x) ^ {2} + 1)
$$

où $\psi : x \in \mathbb { R } \mapsto { \textstyle { \frac { 1 } { \sqrt { 2 } } } } x + { \textstyle { \sqrt { 2 } } } .$ . On en déduit que 

$$
\begin{array}{c} \int \frac {1}{\sqrt {x ^ {2} + 4 x + 6}} \mathrm{d} x = \int \frac {1}{\sqrt {\psi (x) ^ {2} + 1}} \underbrace {\frac {1}{\sqrt {2}}} _ {= \psi^ {\prime} (x)} \mathrm{d} x = \left[ \int \frac {1}{\sqrt {t ^ {2} + 1}} \mathrm{d} t \right] _ {t = \psi (x)} \\ = \left[ \operatorname{argsh} (t) \right] _ {t = \psi (x)} = \operatorname{argsh} \left(\frac {x}{\sqrt {2}} + \sqrt {2}\right). \end{array}
$$

On obtient finalement 

$$
\int {\frac {2 x + 1}{\sqrt {x ^ {2} + 4 x + 6}}} \mathrm{d} x = 2 \sqrt {x ^ {2} + 4 x + 6} - 3 \operatorname{argsh} \left(\frac {x}{\sqrt {2}} + \sqrt {2}\right).
$$

EXERCICE 8 Calculer les primitives suivantes après avoir préciser les intervalles sur lesquels est efectué le calcul : 

$$
1 - \int \frac {x ^ {4} + 4}{x ^ {4} - 4} \mathrm{d} x
$$

$$
3 - \int {\frac {\sin^ {2} x}{1 + \cos^ {2} (x)}} \mathrm{d} x
$$

$$
2 - \int \sin^ {3} x d x
$$

$$
4 - \int {\frac {x + 1}{\sqrt {x ^ {2} + x + 1}}} \mathrm{d} x
$$

## 18.6 Exercices de synthèse

EXERCICE 9 Pour $n \in \mathbb { N } .$ , on considère la fonction 

$$
J _ {n}: x \longmapsto \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} \cos (t x) d t
$$

et on s 'intéresse aux propriétés de $J _ { n }$ au voisinage de O. 

$\textit { 1 - a } )$ Montrer que $J _ { n }$ est définie sur IR. 

b) Montrer que $J _ { n }$ est bornée sur IR et qu 'elle atteint son maximum en O 

$\textit { 2 - a } )$ Établir la relation de récurrence 

$$
\forall n \in \mathbb {N} ^ {*} \quad (2 n + 1) J _ {n} (0) = 2 n J _ {n - 1} (0).
$$

b) En déduire que pour tout $n \in \mathbb { N }$ on a $J _ { n } ( 0 ) = \frac { 2 ^ { 2 n } ( n ! ) ^ { 2 } } { ( 2 n + 1 ) ! }$ 

$\textit { 3 - a } )$ Montrer que pour tout $y \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ on a $\begin{array} { r } { 0 \leqslant 1 - \cos ( y ) \leqslant \frac { 1 } { 2 } y ^ { 2 } } \end{array}$ 

b) En déduire que pour tout $n \in \mathbb { N } _ { i }$ , l 'application $J _ { n }$ est continue en O. 

4 - Montrer que pour tout $n \in \mathbb { N }$ , l 'application $J _ { n }$ est dérivable en 0 et déterminer la valeur de $J _ { n } ^ { \prime } ( 0 )$ 

## EXERCICE 10

On considère la suite $( I _ { n } ) _ { n \in \mathbb { N } }$ de terme général $I _ { n } = \textstyle \int _ { 0 } ^ { \frac { \pi } { 2 } } \cos ^ { n } ( t )$ dt . 

Calculer $I _ { 0 } , I _ { 1 }$ et $I _ { 2 }$ et montrer que pour tout $n \in \mathbb { N }$ on a $\begin{array} { r } { I _ { n } = \int _ { 0 } ^ { \frac { \pi } { 2 } } \sin ^ { n } ( t ) } \end{array}$ dt . $\textit { 2 - E n }$ utilisant une intégration par parties, montrer que pour tout $n \in \mathbb { N } ^ { * }$ on $a \ ( n + 1 ) I _ { n + 1 } = n I _ { n - 1 }$ · En déduire que pour tout $p \in \mathbb N$ on a 

$$
I _ {2 p} = \frac {P _ {1} (p)}{P _ {2} (p)} \frac {\pi}{2} e t I _ {2 p + 1} = \frac {P _ {2} (p)}{P _ {1} (p + 1)}
$$

où on $\begin{array} { r } {  { a n o t e } ^ { ( 5 0 ) } ~ P _ { 1 } ( p ) = \prod _ { k = 1 } ^ { p } ( 2 k - 1 ) ~ e t ~ P _ { 2 } ( p ) = \prod _ { k = 1 } ^ { p } 2 k . } \end{array}$ 

Justifier que pour tout $n \in \mathbb { N } ^ { * }$ et tout $t \in [ 0 , \frac { \pi } { 2 } ]$ on $a \cos ^ { n } ( t ) \leqslant \cos ^ { n - 1 } ( t )$ En déduire que la suite $( I _ { n } ) _ { n }$ est positive et décroissante. 

$4 - a )$ Montrer que la suite de terme général $u _ { p } = I _ { 2 p - 1 } / I _ { 2 p }$ converge vers 1 

b) En déduire la formule de Wallis, 

$$
\lim _ {n \longmapsto + \infty} \frac {1}{n} \frac {\left(\prod_ {k = 1} ^ {n} 2 k\right) ^ {2}}{\left(\prod_ {k = 1} ^ {n} (2 k - 1)\right) ^ {2}} = \pi .
$$

5 - <sup>Montrer</sup> <sup>que</sup> <sup>la</sup> <sup>suite</sup> <sup>de</sup> <sup>terme</sup> <sup>général</sup> $w _ { n } = ( n + 1 ) I _ { n } I _ { n + 1 }$ est une suite constante. En déduire que $I _ { n } \underset { + \infty } { \sim } \sqrt { \frac { \pi } { 2 n } }$ 

EXERCICE 1 1 On considère la fonction définie pour $x \in \mathbb { R } ^ { + }$ par 

$$
f (x) = \left\{ \begin{array}{l l} \int_ {0} ^ {x} \frac {\ln (1 + t x)}{1 + t ^ {2}} \mathrm{d} t & s i x \geqslant 0 \\ 0 & s i x = 0 \end{array} \right.
$$

En utilisant la première formule de la moyenne, montrer que f est continue à droite en 

2 - <sup>On</sup> <sup>suppose</sup> <sup>que</sup> $x > 0$ et on considère un réel h non nul tel que $h > - x$ 

a) Montrer que $\begin{array} { r } { \frac { 1 } { h } ( f ( x + h ) - f ( x ) ) = I _ { 1 } ( h ) + I _ { 2 } ( h ) } \end{array}$ où 

$$
I _ {1} (h) = \frac {1}{h} \int_ {x} ^ {x + h} \frac {\ln (1 + (x + h) t)}{1 + t ^ {2}} \mathrm{d} t
$$

et 

$$
I _ {2} (h) = \frac {1}{h} \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \Big (\ln (1 + (x + h) t) - \ln (1 + x t) \Big) \mathrm{d} t.
$$

En utilisant la première formule de la moyenne, détermine $\begin{array} { r } { \operatorname* { l i m } _ { h \to 0 } I _ { 1 } ( h ) } \end{array}$ 

c) Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ fixé, calculer $\begin{array} { r } { \phi ( x ) = \int _ { 0 } ^ { x } \frac { t } { ( 1 + t ^ { 2 } ) ( 1 + x t ) } \mathrm { d } t . } \end{array}$ 

d) À l 'aide d 'une formule de Taylor, montrer qu 'il existe un réel $c \in \left] x , x + h \right[$ tel que 

$$
\ln (1 + (x + h) t) - \ln (1 + x t) = \frac {t h}{1 + x t} - \frac {t ^ {2} h ^ {2}}{2 (1 + c t) ^ {2}}.
$$

En déduire que $I _ { 2 } ( h ) = \phi ( x ) - \textstyle { \frac { 1 } { 2 } } h R ( h )$ où $\begin{array} { r } { 0 \leqslant R ( h ) \leqslant \frac { 1 } { 3 } x ^ { 3 } } \end{array}$ 

e} Montrer que <sup>f</sup> est dérivable sur $\textstyle | 0 , + \infty [$ , de dérivée 

$$
f ^ {\prime}: x \in ] 0, + \infty [ \longmapsto \frac {\ln (1 + x ^ {2})}{1 + x ^ {2}} + \phi (x).
$$

<sub>3</sub> <sub>-</sub> En déduire la valeur de f(x) pour tout $x \in ] 0 , + \infty [$ 

## 18. 7 Solution des exercices

## Solution de l'exercice 1

1 - Représentation graphique des fonctions $f , \phi _ { n }$ et $\psi _ { n }$ pour $n = 1 0 .$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/3ef9a0397014aa43e25dc8aae41475d921cb5a00d391c9cd140a7689437337a2.jpg)


< s i ) 2 - On a 

$$
\begin{array}{l} I _ {n} = \int_ {0} ^ {1} \phi_ {n} = \sum_ {i = 0} ^ {n - 1} h f (x _ {i}) = h \sum_ {i = 0} ^ {n - 1} x _ {i} ^ {2} = \frac {1}{n} \sum_ {i = 0} ^ {n - 1} \left(\frac {i}{n}\right) ^ {2} = \frac {1}{n ^ {3}} \sum_ {i = 0} ^ {n - 1} i ^ {2} \\ = \frac {n (n - 1) (2 n - 1)}{6 n ^ {3}}. \end{array}
$$

De même, on a 

$$
\begin{array}{l} J _ {n} = \int_ {0} ^ {1} \psi_ {n} = \sum_ {i = 0} ^ {n - 1} h f (x _ {i + 1}) = h \sum_ {i = 0} ^ {n - 1} x _ {i + 1} ^ {2} = \frac {1}{n} \sum_ {i = 0} ^ {n - 1} \left(\frac {i + 1}{n}\right) ^ {2} \\ = \frac {1}{n ^ {3}} \sum_ {i = 0} ^ {n - 1} (i + 1) ^ {2} = \frac {1}{n ^ {3}} \sum_ {i = 1} ^ {n} i ^ {2} = \frac {n (n + 1) (2 n + 1)}{6 n ^ {3}}. \end{array}
$$

3 - Pour montrer que f est Riemann-intégrable, considérons les réels 

$$
I _ {-} (f) = \sup \left\{\int_ {0} ^ {1} \phi \mid \phi \in \mathcal {E} _ {[ 0, 1 ]} \mathrm{et} \phi \leqslant f \right\}
$$

et 

$$
I _ {+} (f) = \inf \left\{\int_ {0} ^ {1} \psi \mid \psi \in \mathcal {E} _ {[ 0, 1 ]} \text {et} \psi \geqslant f \right\}.
$$

2 Par définition de la borne inférieure > , on a $I _ { - } ( f ) \leqslant J _ { n }$ et par définition de la borne supérieure, on a $I _ { + } ( f ) \geqslant I _ { n }$ . Par ailleurs , on a $I _ { + } ( f ) \leqslant I _ { - } ( f )$ car pour tout $( \phi , \psi ) \in \mathcal { E } ( [ 0 , 1 ] , \mathbb { R } ) ^ { 2 }$ , on a 

$$
\phi \leqslant f \leqslant \psi \quad \Longrightarrow \int_ {0} ^ {1} \phi \leqslant \int_ {0} ^ {1} \psi .
$$

On en déduit que pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
I _ {n} \leqslant I _ {+} (f) \leqslant I _ {-} (f) \leqslant J _ {n}.
$$

Or, on a clairement , 

$$
\lim _ {n \to + \infty} I _ {n} = \lim _ {n \to + \infty} J _ {n} = \frac {1}{3}.
$$

D 'après le théorème d'encadrement, on en déduit que 

$$
I _ {+} (f) = I _ {-} (f) = \frac {1}{3}.
$$

Cela implique, voir p. 894, que f est Riemann-intégrable sur [O, 1] et que 

$$
\int_ {0} ^ {1} f (t) \mathrm{d} t = \frac {1}{3}.
$$

## Solution de l'exercice 2

D 'après la définition 18.4, pour montrer que $f$ est intégrable au sens de Riemann sur $[ a , b ]$ , nous devons montrer que pour tout $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ , il existe deux fonctions $\phi _ { \varepsilon }$ et $\psi _ { \varepsilon }$ en escalier sur $[ a , b ]$ telles que 

$$
\phi_ {\varepsilon} \leqslant f \leqslant \psi_ {\varepsilon} \quad \mathrm{et} \quad \int_ {a} ^ {b} (\psi_ {\varepsilon} - \phi_ {\varepsilon}) <   \varepsilon .
$$

Sous notre hypothèse initiale, on a $f ( b ) > f ( a )$ et pour c réel strictement positif fixé, on peut considérer une subdivision uniforme $\sigma = ( x _ { i } ) _ { i \in \{ 0 , \ldots , n \} }$ de $[ a , b ]$ de pas h vérifiant $h < ( f ( b ) - f ( a ) ) ^ { - 1 } \varepsilon$ . Introduisons les deux fonctions $\phi _ { \varepsilon }$ et $\psi _ { \epsilon }$ en escalier sur $[ a , b ]$ définies par 

$$
\begin{array}{l l} - & \phi_ {\varepsilon} (x) = f (x _ {i}) \text {   pour   tout   } x \in [ x _ {i}, x _ {i + 1} [; \\ - & \psi_ {\varepsilon} (x) = f (x _ {i + 1}) \text {   pour   tout   } x \in [ x _ {i}, x _ {i + 1} [; \\ - & \phi_ {\varepsilon} (b) = \psi_ {\varepsilon} (b) = f (b). \end{array}
$$

Puisque f est croissante sur $[ a , b ]$ , pour tout $i \in \{ 0 , \ldots , n - 1 \}$ on a $f ( x _ { i } ) \quad \leqslant \quad f ( x _ { i + 1 } )$ et par conséquent pour tout $\begin{array} { r l r } { x } & { { } \in } & { \left[ x _ { i } , x _ { i + 1 } \right[ } \end{array}$ on a $\phi _ { \epsilon } ( x ) \leqslant f ( x ) \leqslant \psi _ { \epsilon } ( x )$ . On a donc $\phi _ { \epsilon } \leqslant f \leqslant \psi _ { \epsilon }$ sur $[ a , b ]$ . Par ailleurs , 

$$
\begin{array}{l} \int_ {a} ^ {b} \Big (\psi_ {\varepsilon} - \phi_ {\varepsilon} \Big) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \Big (\psi_ {\varepsilon} - \phi_ {\varepsilon} \Big) = \sum_ {i = 0} ^ {n - 1} \int_ {x _ {i}} ^ {x _ {i + 1}} \Big (f (x _ {i + 1}) - f (x _ {i}) \Big) \\ \qquad = \sum_ {i = 0} ^ {n - 1} h \left(f (x _ {i + 1}) - f (x _ {i})\right) = h \left(\sum_ {i = 0} ^ {n - 1} f (x _ {i + 1}) - \sum_ {i = 0} ^ {n - 1} f (x _ {i})\right) \\ \qquad = h \left(f (b) - f (a)\right) <   \varepsilon . \end{array}
$$

On en conclut que l'application f est Riemann-intégrable sur l'intervalle $[ a , b ]$ 

## Solution d e l'exercice 3

On retrouve l'expression de la première question. 

## Solution de l'exercice 4

1 - L'application tangente est 27r périodique et elle est continue sur chacun des intervalles $\begin{array} { r } { \mathrm { ~ l ~ - ~ } \frac { \pi } { 2 } , \frac { \pi } { 2 } \big [ \begin{array} { c } { \mathrm { e t } } \end{array} \big ] \frac { \pi } { 2 } , \frac { 3 \pi } { 2 } \big [ . } \end{array}$ Nous allons donc calculer les primitives de la fonction tangente sur chacun des deux intervalles $\begin{array} { r } { \big ] - \frac { \pi } { 2 } , \frac { \pi } { 2 } \big [ \cot \big ] \frac { \pi } { 2 } , \frac { 3 \pi } { 2 } \big [ } \end{array}$ 

L'application $\phi : x \in \textstyle { \big | } - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } { \big [ } \mapsto \cos ( x ) \in ] 0 , 1 { \big ] }$ est dérivable et 

$$
\int \tan (x) \mathrm{d} x = \int \frac {\sin (x)}{\cos (x)} \mathrm{d} x = \int - \frac {- \sin (x)}{\cos (x)} \mathrm{d} x = \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x
$$

où $f : t \in ] 0 , 1 ] \mapsto - 1 / t$ . En utilisant la première formule du changement de variable pour une primitive, on obtient 

$$
\int \tan (x) \mathrm{d} x = \left[ \int - \frac {1}{t} \mathrm{d} t \right] _ {t = \cos (x)} = \left[ - \ln (| t |) \right] _ {t = \cos (x)} = - \ln (| \cos (x) |).
$$

Sur l 'intervalle $] - \textstyle { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [ ,$ la fonction cosinus est strictement positive de sorte qu'une primitive de la fonction tangente sur cet intervalle est $x \mapsto - \ln ( \cos ( x ) )$ En considérant l'application $\phi : x \in \left] { \frac { \pi } { 2 } } , { \frac { 3 \pi } { 2 } } \right[ \mapsto \cos ( x ) \in \left] 0 , 1 \right]$ , un calcul en tout point analogue permet d'établir que sur l'intervalle $\begin{array} { r } { \displaystyle { \big \vert \frac { \pi } { 2 } , \frac { 3 \pi } { 2 } \big \vert } , } \end{array}$ une primitive de la fonction tangente est $x \mapsto - \ln ( - \cos ( x ) )$ 

$2 \textrm { - } \mathrm { L } \mathbf { a }$ fonction $g : x \mapsto \cos ( x ) \sin ^ { 2 } ( x )$ étant continue sur � ' elle admet une primitive sur <sub>R</sub> L'application $\phi : x \in \mathbb { R } \mapsto \sin ( x ) \in [ - 1 , 1 ]$ est dérivable avec $\phi ^ { \prime } : x \in \mathbb { R } \mapsto \cos ( x )$ et la première formule du changement de variable pour une primitive indique que 

$$
\int g (x) \mathrm{d} x = \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x = \left[ \int f (t) \mathrm{d} t \right] _ {t = \phi (x)}
$$

où $f : t \in [ - 1 , 1 ] \mapsto t ^ { 2 }$ . On a donc 

$$
\int g (x) \mathrm{d} x = \left[ \frac {1}{3} t ^ {3} \right] _ {t = \sin (x)} = \frac {1}{3} \sin^ {3} (x).
$$

3 - La fonction sinus hyperbolique est continue sur � et ne s'annule qu'en O. On en déduit que la fonction $x \stackrel { \textstyle - } { \mapsto } \mathrm { e } ^ { - x } / \mathrm { s h } ^ { 3 } ( x )$ admet des primitives sur chacun des deux intervalles $] - \infty , 0 [ \mathrm { \ e t \ } ] 0 , + \infty [ .$ . De plus , pour tout $x \in \mathbb { R } ^ { * }$ , on a 

$$
\frac {\mathrm{e} ^ {- x}}{\operatorname{sh} ^ {3} (x)} = \frac {8 \mathrm{e} ^ {- x}}{(\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}) ^ {3}} = \frac {8 \mathrm{e} ^ {2 x}}{(\mathrm{e} ^ {2 x} - 1) ^ {3}}.
$$

L'application $\phi : x \in ] - \infty , 0 [ \mapsto \mathrm { ~ e ~ } ^ { 2 x } \in ] 0 , 1 [$ est dérivable et sa dérivée est $\phi ^ { \prime } : x \in \big ] - \infty , 0 \big [ \mapsto 2 { \mathrm e } ^ { \dot { 2 x } } \in \big ] 0 , 1 \big [ \mathrm { . }$ . On en déduit que 

$$
\begin{array}{r l} \int \frac {\mathrm{e} ^ {- x}}{\operatorname{sh} ^ {3} (x)} \mathrm{d} x & = \int \frac {4 \phi^ {\prime} (x)}{(\phi (x) - 1) ^ {3}} \mathrm{d} x = \left[ \int \frac {4}{(t - 1) ^ {3}} \mathrm{d} t \right] _ {t = \phi (x)} \\ & = \left[ - \frac {2}{(t - 1) ^ {2}} \right] _ {t = \mathrm{e} ^ {2 x}} = - \frac {2}{(\mathrm{e} ^ {2 x} - 1) ^ {2}}. \end{array}
$$

Un calcul en tout point analogue peut être mené sur l'intervalle $\scriptstyle | 0 , + \infty [$ 

## Solution de l'exercice 5

1 - Déterminons dans un premier temps les primitives de $f : x \mapsto 1 / \mathrm { s h } ( x )$ sur $] - \infty , 0 [$ en considérant le changement de variable $\phi : x \in ] 0 , 1 [ \mapsto \ln ( x ) \ \in$ $] - \infty , 0 [$ . L'application $\phi$ est continue sur J O , 1 [ et bijective de J O , 1 [ dans $] - \infty , 0 [ .$ Elle est dérivable sur JO, 1[ et sa dérivée qui est la fonction $x \mapsto 1 / x$ ne s'annule pas sur J O , 1 [. La bijection réciproque $\phi ^ { - 1 } : x \in ] - \infty , 0 [ \mapsto \mathrm { e } ^ { x } \in ] 0 , 1 [$ est continue sur $] - \infty , 0 [$ . L'application $\phi$ est donc un diféomorphisme et la seconde formule du changement de variable indique que 

$$
\int \frac {1}{\operatorname{sh} (t)} \mathrm{d} t = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)} = \left[ \int \frac {1}{\operatorname{sh} (\ln (x))} \frac {1}{x} \mathrm{d} x \right] _ {x = \mathrm{e} ^ {t}}.
$$

Pour tout $x \in ] 0 , 1 [ ,$ , on a 

$$
\operatorname{sh} (\ln (x)) = \frac {1}{2} \bigl (\mathrm{e} ^ {\ln (x)} - \mathrm{e} ^ {- \ln (x)} \bigr) = \frac {1}{2} \bigl (x - x ^ {- 1} \bigr) = \frac {x ^ {2} - 1}{2 x}.
$$

On en déduit que sur $] - \infty , 0 [$ 

$$
\int \frac {1}{\operatorname{sh} (t)} \mathrm{d} t = - 2 \left[ \int \frac {1}{1 - x ^ {2}} \mathrm{d} x \right] _ {x = \mathrm{e} ^ {t}} = - 2 \left[ \operatorname{argth} (x) \right] _ {x = \mathrm{e} ^ {t}} = - 2 \operatorname{argth} \left(\mathrm{e} ^ {t}\right).
$$

Signalons $\tt q u ' e n$ utilisant l'expression logarithmique d'argument tangente hyperbolique<5 , on obtient sur 3 > $] - \infty , 0 [$ 

$$
\begin{array}{r l} & {- 2 \operatorname{argth} \left(\mathrm{e} ^ {t}\right) = - \ln \left(\frac {1 + \mathrm{e} ^ {t}}{1 - \mathrm{e} ^ {t}}\right) = - \ln \left(\frac {\mathrm{e} ^ {- \frac {1}{2} t} + \mathrm{e} ^ {\frac {1}{2} t}}{\mathrm{e} ^ {- \frac {1}{2} t} - \mathrm{e} ^ {\frac {1}{2} t}}\right) = - \ln \left(\frac {\mathrm{ch} (\frac {1}{2} t)}{- \mathrm{sh} (\frac {1}{2} t)}\right)} \\ & {\qquad = \ln \left(- \mathrm{sh} (\frac {1}{2} t)\right) - \ln \left(\mathrm{ch} (\frac {1}{2} t)\right) = \ln \left(\frac {- \mathrm{sh} (\frac {1}{2} t)}{\mathrm{ch} (\frac {1}{2} t)}\right) = \ln \left(\left| \mathrm{th} (\frac {1}{2} t) \right|\right).} \end{array}
$$

Déterminons à présent les primitives de sur $\mathrm { \Delta } ] 0 , + \infty [$ en considérant le chan gement de variable $\phi : x \in | 1 , + \infty [ \mapsto \ln ( x ) \in ] 0 , + \infty [$ [. L'application $\phi$ est continue sur $\scriptstyle \mathbf { \ l } , + \infty [$ et bijective de $\scriptstyle \mathbf { \ l } , + \infty [$ dans $\textstyle | 0 , + \infty [$ [ . Elle est dérivable sur $\scriptstyle \mathbf { \ l } , + \infty [$ et sa dérivée qui est la fonction $x \mapsto 1 / x$ ne s'annule pas sur $\textstyle \left| 1 , + \infty \right[ .$ . La bijection réciproque $\phi ^ { - 1 } : x \in ] 0 , + \infty [ \mapsto \mathrm { e } ^ { x } \in ] 1 , + \infty [$ est continue sur $\scriptstyle \mathbf { \omega } \mathbf { \log , + \infty } \mathbf  [ \beta $ D'après la seconde formule du changement de variable, sur $\textstyle \left| 0 , + \infty \right[$ on a 

$$
\begin{array}{r l} \int \frac {1}{\operatorname{sh} (t)} \mathrm{d} t & = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)} = \left[ \int \frac {1}{\operatorname{sh} (\ln (x))} \frac {1}{x} \mathrm{d} x \right] _ {x = \mathrm{e} ^ {t}} \\ & = - 2 \left[ \int \frac {1}{1 - x ^ {2}} \mathrm{d} x \right] _ {x = \mathrm{e} ^ {t}}. \end{array}
$$

On prendra garde que sur l'intervalle $\begin{array} { r } { \left| 1 , + \infty \right| , } \end{array}$ , une primitive de la fonction $x \mapsto 1 / ( 1 - x ^ { 2 } )$ n'est pas la fonction argument tangente hyperbolique ; celle-ci n'est définie que sur $] - 1 , 1 [ .$ . On déduit de la décomposition en éléments simples 

$$
{\frac {1}{1 - X ^ {2}}} = - {\frac {1}{2}} {\frac {1}{X - 1}} + {\frac {1}{2}} {\frac {1}{X + 1}}.
$$

que 

$$
\int {\frac {1}{1 - x ^ {2}}} \mathrm{d} x = \frac {1}{2} \ln \left(\frac {x + 1}{x - 1}\right).
$$

Par conséquent , une primitive sur $\textstyle | 0 , + \infty |$ de f est 

$$
\begin{array}{r l} & {\int \frac {1}{\operatorname{sh} (t)} \mathrm{d} t = - \ln \left(\frac {\mathrm{e} ^ {t} + 1}{\mathrm{e} ^ {t} - 1}\right) = \ln \left(\frac {\mathrm{e} ^ {t} - 1}{\mathrm{e} ^ {t} + 1}\right) = \ln \left(\frac {\mathrm{e} ^ {t / 2} - \mathrm{e} ^ {- t / 2}}{\mathrm{e} ^ {t / 2} + \mathrm{e} ^ {- t / 2}}\right)} \\ & {\qquad = \ln \left(\operatorname{th} (\frac {1}{2} t)\right) = \ln \left(\left| \operatorname{th} (\frac {1}{2} t) \right|\right).} \end{array}
$$

2 - Calculons une primitive de $f : t \mapsto { \sqrt { 1 - x ^ { 2 } } }$ en considérant le changement de variable $\phi : x \mapsto \sin ( x )$ . La fonction $f$ est définie sur $[ - 1 , 1 ]$ ; elle est continue sur cet intervalle. L'application $\phi$ est diféomorphisme de $] - \frac { \pi } { 2 } , \frac { \pi } { 2 } |$ [ dans $] - 1 , 1 [$ dont la bijection réciproque est $\phi ^ { - 1 } : t \in [ - 1 , 1 ] \mapsto$ arcsin $\bar { ( t ) } \bar { \in } [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ La seconde formule du changement de variable pour une primitive indique que 

$$
\int f (t) \mathrm{d} t = \left[ \int f (\phi (x)) \phi^ {\prime} (x) \mathrm{d} x \right] _ {x = \phi^ {- 1} (t)} = \left[ \int \sqrt {1 - \sin^ {2} (x)} \cos (x) \mathrm{d} x \right] _ {x = \arcsin (t)}.
$$

On a ${ \sqrt { 1 - \sin ^ { 2 } ( x ) } } = | \cos ( x ) |$ et sur $\left[ - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } \right]$ la fonction cosinus est positive. On en déduit que 

$$
\begin{array}{r l} & {\int f (t) \mathrm{d} t = \Big [ \int \cos^ {2} (x) \mathrm{d} x \Big ] _ {x = \arcsin (t)} = \Big [ \int + \frac {1}{2} + \frac {1}{2} \cos (2 x) \mathrm{d} x \Big ] _ {x = \arcsin (t)}} \\ & {\qquad = \Big [ + \frac {1}{2} x + \frac {1}{4} \sin (2 x) \Big ] _ {x = \arcsin (t)} = \frac {1}{2} \arcsin (t) + \frac {1}{4} \sin (2 \arcsin (t))} \\ & {\qquad = \frac {1}{2} \arcsin (t) + \frac {1}{2} t \sqrt {1 - t ^ {2}}.} \end{array}
$$

Solution de l'exercice 6 

1 - On a 

$$
I _ {0} = \int_ {0} ^ {1} \sqrt {1 - x} \mathrm{d} x = \left[ - \frac {2}{3} (1 - x) ^ {\frac {3}{2}} \right] _ {0} ^ {1} = \frac {2}{3},
$$

et en efectuant une intégration par parties, on obtient 

$$
\begin{array}{l} I _ {1} = \int_ {0} ^ {1} x \sqrt {1 - x} \mathrm{d} x = \left[ - \frac {2}{3} x (1 - x) ^ {\frac {3}{2}} \right] _ {0} ^ {1} + \frac {2}{3} \int_ {0} ^ {1} (1 - x) ^ {\frac {3}{2}} \mathrm{d} x \\ = \frac {2}{3} \left[ - \frac {2}{5} (1 - x) ^ {\frac {5}{2}} \right] _ {0} ^ {1} = \frac {4}{1 5}. \end{array}
$$

2 - Pour tout $n \in \mathbb { N } ^ { * }$ , en intégrant par parties on obtient 

$$
I _ {n} = \int_ {0} ^ {1} x ^ {n} \sqrt {1 - x} \mathrm{d} x = \left[ - \frac {2}{3} (1 - x) ^ {3 / 2} x ^ {n} \right] _ {0} ^ {1} + \frac {2 n}{3} \int_ {0} ^ {1} x ^ {n - 1} (1 - x) ^ {3 / 2} \mathrm{d} x.
$$

Or 

$$
\begin{array}{r l} \int_ {0} ^ {1} x ^ {n - 1} (1 - x) ^ {3 / 2} \mathrm{d} x & = \int_ {0} ^ {1} x ^ {n - 1} (1 - x) (1 - x) ^ {1 / 2} \mathrm{d} x \\ & = \int_ {0} ^ {1} x ^ {n - 1} (1 - x) ^ {1 / 2} \mathrm{d} x - \int_ {0} ^ {1} x ^ {n} (1 - x) ^ {1 / 2} \mathrm{d} x \\ & = I _ {n - 1} - I _ {n}. \end{array}
$$

On en déduit que $\begin{array} { l c l } { { I _ { n } } } & { { = } } & { { \frac { 2 } { 3 } n \left( I _ { n - 1 } - I _ { n } \right) } } \end{array}$ ce qui permet de conclure que $\left( 3 + 2 n \right) { \cal I } _ { n } = 2 n { \cal I } _ { n - 1 }$ 

## Solution de l'exercice 7

1 - Pour $x \in [ 0 , 1 ]$ , on a $1 \leqslant x ^ { n } + 1 \leqslant 2$ . On en déduit que $\begin{array} { r } { \frac { 1 } { 2 } \leqslant \frac { 1 } { 1 + x ^ { n } } \leqslant 1 } \end{array}$ puis que $\textstyle { \frac { 1 } { 2 } } x ^ { n } \leqslant { \frac { x ^ { n } } { 1 + x ^ { n } } } \leqslant x ^ { n }$ <sub>c</sub> . omme $\textstyle \int _ { 0 } ^ { 1 } x ^ { n } \ d x = { \frac { 1 } { n + 1 } }$ bt' t, on o ien 

$$
{\frac {1}{2 (n + 1)}} = \int_ {0} ^ {1} {\frac {1}{2}} x ^ {n} \mathrm{d} x \leqslant I _ {n} \leqslant \int_ {0} ^ {1} x ^ {n} \mathrm{d} x = {\frac {1}{n + 1}}.
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { n  + \infty } \frac { 1 } { n + 1 } = ~ 0 , } \end{array}$ le théorème d'encadrement indique que la suite $( I _ { n } ) _ { n }$ converge et a pour limite O . 

2 - On a 

$$
n I _ {n} = \int_ {0} ^ {1} \frac {n x ^ {n}}{1 + x ^ {n}} \mathrm{d} x = \int_ {0} ^ {1} x \left(\frac {n x ^ {n - 1}}{1 + x ^ {n}}\right) \mathrm{d} x = \int_ {0} ^ {1} x \left(\ln (1 + x ^ {n})\right) ^ {\prime} \mathrm{d} x.
$$

La formule d'intégration par parties indique que 

$$
n I _ {n} = \left[ x \ln (1 + x ^ {n}) \right] _ {0} ^ {1} - \int_ {0} ^ {1} \ln (1 + x ^ {n}) \mathrm{d} x = \ln (2) - \int_ {0} ^ {1} \ln (1 + x ^ {n}) \mathrm{d} x.
$$

3 - Soit $f : x \mapsto \ln ( 1 + x )$ ; pour tout $t \in \mathbb { R } _ { + } ^ { * } , f$ est de classe $\mathcal { C } ^ { 2 }$ sur l 'intervalle $[ 0 , t ]$ et la formule de Taylor à reste intégral à l'ordre 1 indique que 

$$
\ln (1 + t) = f (t) = f (0) + t f ^ {\prime} (0) + \int_ {0} ^ {t} \frac {(t - x) ^ {2}}{2 !} f ^ {\prime \prime} (x) \mathrm{d} x.
$$

On a $, f ( 0 ) = 0 , f ^ { \prime } ( 0 ) = 1 \mathrm { e t } f ^ { \prime \prime } ( x ) = - 1 / ( 1 + x ) ^ { 2 }$ ce qui nous donne la relation 

$$
\ln (1 + t) = t - \frac {1}{2} \int_ {0} ^ {t} \frac {(t - x) ^ {2}}{(1 + x) ^ {2}} \mathrm{d} x.
$$

Puisque la fonction $\begin{array} { r } { x \in [ 0 , t ] \mapsto \frac { ( t - x ) ^ { 2 } } { ( 1 + x ) ^ { 2 } } } \end{array}$ est strictement positive sur $\left| 0 , t \right|$ pour tout $t \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
\int_ {0} ^ {t} \frac {(t - x) ^ {2}}{(1 + x) ^ {2}} \mathrm{d} x > 0
$$

et on peut conclure que $\ln ( 1 + t ) < t .$ 

Pour tout $x \in \left] 0 , 1 \right]$ , on a $x ^ { n } \in \mathbb { R } _ { + } ^ { * }$ et par conséquent ln $( 1 + x ^ { n } ) < x ^ { n }$ . On a donc 

$$
0 \leqslant \int_ {0} ^ {1} \ln (1 + x ^ {n}) \mathrm{d} x \leqslant \int_ {0} ^ {1} x ^ {n} \mathrm{d} x = \frac {1}{n + 1}.
$$

Le théorème d'encadrement, permet d'en déduire que 

$$
\lim _ {n \rightarrow + \infty} \int_ {0} ^ {1} \ln (1 + x ^ {n}) \mathrm{d} x = 0,
$$

ce que l'on peut également exprimer sous la forme $\begin{array} { r } { \int _ { 0 } ^ { 1 } \ln ( 1 + x ^ { n } ) ~ \mathrm { d } x = \mathcal { O } _ { + \infty } ( 1 ) } \end{array}$ D'après la question précédente, on a donc 

$$
n I _ {n} = \ln (2) + \mathcal {O} _ {+ \infty} (1)
$$

ce qui entraîne que $n I _ { n } \underset { + \infty } { \sim } \ln ( 2 )$ , autrement dit que $I _ { n } \underset { + \infty } { \sim } \frac { \ln ( 2 ) } { n }$ 

## Solution de l'exercice 8

1 La fonction polynomiale $x \mapsto x ^ { 4 } - 4$ admet deux racines réelles $\sqrt { 2 }$ et $- { \sqrt { 2 } }$ On est donc amené à s'intéresser aux primitives de la fonction $f : x \mapsto { \textstyle { \frac { x ^ { 4 } + 4 } { x ^ { 4 } - 4 } } }$ sur chacun des intervalles $| - \infty , - { \sqrt { 2 } } [ , - { \sqrt { 2 } } , { \sqrt { 2 } } [$ et $\scriptstyle | { \sqrt { 2 } } , + \infty [$ Une étape préliminaire au calcul des primitives de $f$ consiste à efectuer la dé- composition en éléments simples dans $\mathbb { R } ( X )$ de la fonction rationnelle $\frac { X ^ { 4 } + 4 } { X ^ { 4 } - 4 }$ On obtient, en utilisant les méthodes de décomposition présentées au chap. ${ \mathbf 7 } .$ 

$$
\frac {X ^ {4} + 4}{X ^ {4} - 4} = 1 + \frac {1}{\sqrt {2} X - 2} - \frac {1}{\sqrt {2} X + 2} - \frac {2}{X ^ {2} + 2},
$$

ce que l'on peut réécrire, 

$$
\frac {X ^ {4} + 4}{X ^ {4} - 4} = 1 + \frac {1}{\sqrt {2}} \frac {\sqrt {2}}{\sqrt {2} X - 2} - \frac {1}{\sqrt {2}} \frac {\sqrt {2}}{\sqrt {2} X + 2} - \sqrt {2} \frac {1 / \sqrt {2}}{(X / \sqrt {2}) ^ {2} + 1}.
$$

Posons $\phi _ { 1 } : x \mapsto { \sqrt { 2 } } x - 2$ ; la première formule de changement de variable pour une primitive indique que 

$$
\int {\frac {\sqrt {2}}{\sqrt {2} x - 2}} \mathrm{d} x = \int {\frac {\phi_ {1} ^ {\prime} (x)}{\phi_ {1} (x)}} \mathrm{d} x = \ln (| \phi_ {1} (x) |) = \ln (| \sqrt {2} x - 2 |).
$$

Posons $\phi _ { 2 } : x \mapsto { \sqrt { 2 } } x + 2$ ; on a 

$$
\int \frac {\sqrt {2}}{\sqrt {2} x + 2} \mathrm{d} x = \int \frac {\phi_ {2} ^ {\prime} (x)}{\phi_ {2} (x)} \mathrm{d} x = \ln (| \phi_ {2} (x) |) = \ln (| \sqrt {2} x + 2 |).
$$

Enfin, posons $\phi _ { 3 } : x \mapsto { \textstyle { \frac { 1 } { \sqrt { 2 } } } } x$ ; on a 

$$
\int \frac {1 / \sqrt {2}}{(x / \sqrt {2}) ^ {2} + 1} \mathrm{d} x = \int \frac {\phi_ {3} ^ {\prime} (x)}{\phi_ {3} ^ {2} (x) + 1} \mathrm{d} x = \arctan (\phi_ {3} (x)) = \arctan (\frac {1}{\sqrt {2}} x).
$$

On en conclut que 

$$
\int \frac {x ^ {4} + 4}{x ^ {4} - 4} \mathrm{d} x = x + \frac {1}{\sqrt {2}} \ln (| \sqrt {2} x - 2 |) - \frac {1}{\sqrt {2}} \ln (| \sqrt {2} x + 2 |) - \sqrt {2} \arctan (\frac {1}{\sqrt {2}} x).
$$

2 <sub>-</sub> La fonction $f : x \mapsto \sin ^ { 3 } ( x )$ est continue sur $\mathbb { R }$ ; elle admet par conséquent <54l des primitives sur <sub>R</sub> Une étape préliminaire dans le calcul de ces primitives consiste à linéariser $\sin ^ { 3 } ( x )$ , en utilisant les méthodes exposées au chap. 4. On a 

$$
\sin^ {3} (x) = - \frac {1}{4} \sin (3 x) + \frac {3}{4} \sin (x)
$$

ce qui implique que 

$$
\int \sin^ {3} (x) \mathrm{d} x = - \frac {1}{4} \int \sin (3 x) \mathrm{d} x + \frac {3}{4} \int \sin (x) \mathrm{d} x = \frac {1}{1 2} \cos (3 x) - \frac {3}{4} \cos (x).
$$

3 <sub>-</sub> La fonction $\textstyle f : x \mapsto { \frac { \sin ^ { 2 } ( x ) } { 1 + \cos ^ { 2 } ( x ) } }$ est continue sur lR et elle est 7r-périodique. On peut obtenir ses primitives sur lR en ayant recours au changement de variable $t = \tan ( x )$ conformément aux formules de Bioche<55<sup>l</sup> . Il résulte des propriétés de la fonction arc-tangente que l'application $\phi : x \in \mathbb { R } \mapsto \arctan ( x ) \in ] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [$ est un diféomorphisme dont la bijection réciproque est la fonction tangente. La seconde formule du changement de variable pour une primitive indique que 

$$
\int \frac {\sin^ {2} (x)}{1 + \cos^ {2} (x)} \mathrm{d} x = \int f (x) \mathrm{d} x = \Big [ \int f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t \Big ] _ {t = \phi^ {- 1} (x)}.
$$

Or 

$$
\begin{array}{c} f (\phi (t)) = \frac {\sin^ {2} (\arctan (t))}{1 + \cos^ {2} (\arctan (t))} = \frac {\tan^ {2} (\arctan (t))}{(\cos (\arctan (t))) ^ {- 2} + 1} \\ = \frac {t ^ {2}}{(\cos (\arctan (t))) ^ {- 2} + 1} = \frac {t ^ {2}}{2 + t ^ {2}} \end{array}
$$

car $\begin{array} { r } { \frac { 1 } { \cos ^ { 2 } ( u ) } = 1 + \tan ^ { 2 } ( u ) } \end{array}$ , cette expression représentant aussi la dérivée en u de la fonction tangente. On en déduit que 

$$
\int {\frac {\sin^ {2} (x)}{1 + \cos^ {2} (x)}} \mathrm{d} x = \left[ \int {\frac {t ^ {2}}{(1 + t ^ {2}) (2 + t ^ {2})}} \mathrm{d} t \right] _ {t = \tan (x)}.
$$

En utilisant la décomposition en éléments simples 

$$
{\frac {t ^ {2}}{(1 + t ^ {2}) (2 + t ^ {2})}} = - {\frac {1}{1 + t ^ {2}}} + {\frac {2}{2 + t ^ {2}}},
$$

on obtient 

$$
\begin{array}{c} \int \frac {t ^ {2}}{(1 + t ^ {2}) (2 + t ^ {2})} \mathrm{d} t = - \int \frac {1}{1 + t ^ {2}} \mathrm{d} t + \sqrt {2} \int \frac {1 / \sqrt {2}}{1 + (t / \sqrt {2}) ^ {2}} \mathrm{d} t \\ = - \arctan (t) + \sqrt {2} \arctan (\frac {1}{\sqrt {2}} t). \end{array}
$$

On en conclut que 

$$
\int {\frac {\sin^ {2} (x)}{1 + \cos^ {2} (x)}} \mathrm{d} x = - \arctan (\tan (x)) + \sqrt {2} \arctan (\frac {1}{\sqrt {2}} \tan (x)).
$$

On veillera à éviter des simplifications hâtives. On a arctan $( \tan ( x ) ) = x$ uniquement si $\textstyle x \in ] - { \frac { \pi } { 2 } } , { \frac { \pi } { 2 } } [$ . La primitive est ici exprimée sur IR. 

4 - Le polynôme $X ^ { 2 } + X + 1$ a pour discriminant -3. Il $\mathbf { n } ^ { \prime } \mathbf { a }$ donc pas de racine réelle. La fonction $\textstyle f : x \mapsto { \frac { x + 1 } { \sqrt { x ^ { 2 } + x + 1 } } }$ est par conséquent continue sur IR. Pour calculer ses primitives sur �' commençons par remarquer que 

$$
f (x) = \frac {1}{2} \frac {2 x + 1}{\sqrt {x ^ {2} + x + 1}} + \frac {1}{2} \frac {1}{\sqrt {x ^ {2} + x + 1}} = \frac {(x ^ {2} + x + 1) ^ {\prime}}{2 \sqrt {x ^ {2} + x + 1}} + \frac {1}{2} \frac {1}{\sqrt {x ^ {2} + x + 1}}.
$$

Considérons l'application $\phi : x \in \mathbb { R } \mapsto x ^ { 2 } + x + 1$ ; cette application est dérivable et la première formule de changement de variable pour une primitive indique que 

$$
\begin{array}{r l} & {\int \frac {(x ^ {2} + x + 1) ^ {\prime}}{2 \sqrt {x ^ {2} + x + 1}} \mathrm{d} x = \int \frac {1}{2 \sqrt {\phi (x)}} \phi^ {\prime} (x) \mathrm{d} x = \left[ \int \frac {1}{2 \sqrt {t}} \mathrm{d} t \right] _ {t = \phi (x)}} \\ & {\qquad = \left[ \sqrt {t} \right] _ {t = x ^ {2} + x + 1} = \sqrt {x ^ {2} + x + 1}.} \end{array}
$$

Par ailleurs, pour tout $x \in \mathbb { R }$ on a 

$$
x ^ {2} + x + 1 = \frac {3}{4} \left(\left(\frac {2}{\sqrt {3}} x + \frac {1}{\sqrt {3}}\right) ^ {2} + 1\right) = \frac {3}{4} (\psi^ {2} (x) + 1)
$$

où $\psi : x \mapsto { \textstyle { \frac { 2 } { \sqrt { 3 } } } } x + { \frac { 1 } { \sqrt { 3 } } }$ . Cette application est dérivable et la première formule de changement de variable pour une primitive indique que 

$$
\begin{array}{r l} \int \frac {1}{\sqrt {x ^ {2} + x + 1}} \mathrm{d} x & = \int \frac {1}{\sqrt {\psi^ {2} (x) + 1}} \psi^ {\prime} (x) \mathrm{d} x \\ & = \left[ \int \frac {1}{\sqrt {y ^ {2} + 1}} \mathrm{d} y \right] _ {y = \psi (x)} = \operatorname{argsh} \left(\frac {2}{\sqrt {3}} x + \frac {1}{\sqrt {3}}\right). \end{array}
$$

On en conclut que 

$$
\int {\frac {x + 1}{\sqrt {x ^ {2} + x + 1}}} \mathrm{d} x = \sqrt {x ^ {2} + x + 1} + \frac {1}{2} \operatorname{argsh} \left(\frac {2}{\sqrt {3}} x + \frac {1}{\sqrt {3}}\right).
$$

## Solution de l'exercice 9

1 - a) Pour tout $x \in \mathbb { R }$ fixé, l'application $f : t \in [ 0 , 1 ] \mapsto ( 1 - t ^ { 2 } ) ^ { n }$ cos(tx) est continue car il s'agit du produit d'une fonction polynomiale par la fonction cosinus qui sont deux fonctions continues sur [O, l ] . 

b ) Pour $( x , t ) \in \mathbb { R } \times [ 0 , 1 ]$ on a $| ( 1 - t ^ { 2 } ) ^ { n }$ cos $( t x ) | \leqslant ( 1 - t ^ { 2 } ) ^ { n }$ . On en déduit que pour tout $\begin{array} { r } { x \in \mathbb { R } \ | J _ { n } ( x ) | \leqslant \int _ { 0 } ^ { 1 } ( 1 - t ^ { 2 } ) ^ { n } } \end{array}$ dt, autrement dit, que l'application $J _ { n }$ est bornée sur IR. Plus précisément, pour $t \in [ 0 , 1 ]$ et $x \in \mathbb { R }$ on $\mathbf { a } - 1 \leqslant \cos ( t x ) \leqslant 1$ . Ainsi , 

$$
- J _ {n} (0) = - \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} \mathrm{d} t \leqslant J _ {n} (x) \leqslant \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} \mathrm{d} t = J _ {n} (0).
$$

La valeur maximale de $J _ { n }$ sur IR est donc $J _ { n } ( 0 )$ 

$2 \texttt { - a } )$ En intégrant par parties on obtient 

$$
\begin{array}{l} J _ {n} (0) = \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} \mathrm{d} t = \underbrace {\left[ t (1 - t ^ {2}) ^ {n} \right] _ {0} ^ {1}} _ {= 0} + 2 n \int_ {0} ^ {1} t ^ {2} (1 - t ^ {2}) ^ {n - 1} \mathrm{d} t \\ \qquad = 2 n \int_ {0} ^ {1} (t ^ {2} - 1) (1 - t ^ {2}) ^ {n - 1} \mathrm{d} t + 2 n \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n - 1} \mathrm{d} t \\ \qquad = - 2 n J _ {n} (0) + 2 n J _ {n - 1} (0). \end{array}
$$

On en déduit la relation de récurrence $( 2 n + 1 ) J _ { n } ( 0 ) = 2 n J _ { n - 1 } ( 0 )$ valable pour tout $n \in \mathbb { N } ^ { * }$ 

b) Montrons que $J _ { n } ( 0 ) = \frac { 2 ^ { 2 n } ( n ! ) ^ { 2 } } { ( 2 n + 1 ) ! }$ en utilisant un raisonnement par ré- currence Pour $n = 0$ on a $J _ { 0 } ( 0 ) = \int _ { 0 } ^ { 1 } 1 \mathrm { ~ d } t = 1 = \frac { 2 ^ { 0 } ( 0 ! ) ^ { 2 } } { 1 ! }$ . La relation est donc vraie pour l'entier O. 

Supposons que pour un entier k donné on ait $J _ { k } ( 0 ) = \frac { 2 ^ { 2 k } ( k ! ) ^ { 2 } } { ( 2 k + 1 ) ! }$ et montrons que le prédicat est héréditaire c'est-à-dire que $J _ { k + 1 } ( 0 ) = \frac { 2 ^ { 2 ( k + 1 ) } ( ( k + 1 ) ! ) ^ { 2 } } { ( 2 ( k + 1 ) + 1 ) ! }$ On a d’après la question $2 - a .$ 

$$
\begin{array}{l} J _ {k + 1} (0) = \frac {2 (k + 1)}{2 (k + 1) + 1} J _ {k} (0) = \frac {2 (k + 1)}{2 (k + 1) + 1} \frac {2 ^ {2 k} (k !) ^ {2}}{(2 k + 1) !} \\ = \underbrace {\frac {2 (k + 1)}{(2 k + 2)}} _ {= 1} \frac {2 (k + 1)}{2 k + 3} \frac {2 ^ {2 k} (k !) ^ {2}}{(2 k + 1) !} = \frac {2 ^ {2 (k + 1)} ((k + 1) !) ^ {2}}{(2 (k + 1) + 1) !}. \end{array}
$$

On a ainsi démontré que $J _ { n } ( 0 ) = \frac { 2 ^ { 2 n } ( n ! ) ^ { 2 } } { ( 2 n + 1 ) ! }$ pour tout $n \in \mathbb { N }$ 

$3 - { \mathfrak { a } } )$ Appliquons la formule de Taylor-Lagrange à la fonction cosinus entre 0 et y pour $y \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ fixé : il existe un réel c dans l'intervalle d 'extrémités 0 et y tel que 

$$
\cos (y) = \cos (0) + y \cos^ {\prime} (0) + \frac {y ^ {2}}{2} \cos^ {\prime \prime} (c) = 1 - \frac {y ^ {2}}{2} \cos (c).
$$

Puisque $y \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ on a $c \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ et $0 \leqslant \cos ( c ) \leqslant 1$ . On en déduit que 

$$
0 \leqslant 1 - \cos y = \frac {y ^ {2}}{2} \cos (c) \leqslant \frac {y ^ {2}}{2}.
$$

On peut bien entendu étudier la fonction $\textstyle y \mapsto 1 - \cos y - { \frac { 1 } { 2 } } y ^ { 2 }$ et déterminer son signe sur l'intervalle $[ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ mais c'est beaucoup plus long 

b) $J _ { n }$ est continue en 0 si $\operatorname* { l i m } _ { x  0 } J _ { n } ( x ) = J _ { n } ( 0 )$ . On a 

$$
J _ {n} (0) - J _ {n} (x) = \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} (1 - \cos (t x)) d t.
$$

Pour $x \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ on a $t x \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ pour toute valeur de t comprise entre 0 et 1 et 

$$
0 \leqslant J _ {n} (0) - J _ {n} (x) \leqslant \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} \frac {(t x) ^ {2}}{2} \mathrm{d} t = \frac {x ^ {2}}{2} \int_ {0} ^ {1} t ^ {2} (1 - t ^ {2}) ^ {n} \mathrm{d} t = C \frac {x ^ {2}}{2}
$$

où $C$ est une constante réelle. D'après le théorème d'encadrement , on en déduit que 

$$
\lim _ {x \to 0} J _ {n} (x) - J _ {n} (0) = 0
$$

et par conséquent que $J _ { n }$ est continue en O . 

On peut également utiliser la première formule de la moyenne pour conclure à la continuité de $J _ { n }$ en O . Il existe un réel $c \in ] 0 , 1 [$ tel que 

$$
J _ {n} (0) - J _ {n} (x) = \int_ {0} ^ {1} (1 - t ^ {2}) ^ {n} (1 - \cos (t x)) \mathrm{d} t = (1 - c ^ {2}) ^ {n} (1 - \cos (c x))
$$

et $\operatorname * { l i m } _ { x  0 } ( 1 - c ^ { 2 } ) ^ { n } \ ( 1 - \cos ( c x ) ) = 0 .$ 

$4  { \mathrm { ~ - ~ } } J _ { n }$ est dérivable en 0 si $\operatorname* { l i m } _ { x \to 0 } { \frac { J _ { n } ( x ) - J _ { n } ( 0 ) } { x } }$ existe. On a montré que pour $x \in [ - \frac { \pi } { 2 } , \frac { \pi } { 2 } ]$ on avait 

$$
0 \leqslant J _ {n} (0) - J _ {n} (x) \leqslant \frac {x ^ {2}}{2} \int_ {0} ^ {1} t ^ {2} (1 - t ^ {2}) ^ {n} \mathrm{d} t.
$$

On en déduit que pour $x \in \left] 0 , { \frac { \pi } { 2 } } \right]$ 

$$
0 \leqslant \frac {J _ {n} (0) - J _ {n} (x)}{x} \leqslant \frac {x}{2} \int_ {0} ^ {1} t ^ {2} (1 - t ^ {2}) ^ {n} \mathrm{d} t
$$

et par conséquent que $\operatorname* { l i m } _ { x \to 0 ^ { + } } { \frac { J _ { n } ( x ) - J _ { n } ( 0 ) } { x } } = 0$ . Pour $x \in [ - \frac { \pi } { 2 } , 0 [$ on a 

$$
\frac {x}{2} \int_ {0} ^ {1} t ^ {2} (1 - t ^ {2}) ^ {n} \mathrm{d} t \leqslant \frac {J _ {n} (0) - J _ {n} (x)}{x} \leqslant 0
$$

et par conséquent $\operatorname* { l i m } _ { x \to 0 ^ { - } } { \frac { J _ { n } ( x ) - J _ { n } ( 0 ) } { x } } = 0$ p· l . ma ement $\operatorname* { l i m } _ { x \to 0 } { \frac { J _ { n } ( x ) - J _ { n } ( 0 ) } { x } } = 0$ et $J _ { n } ^ { \prime } ( 0 ) = 0$ 

Solution de l'exercice 10 

$$
1 - I _ {0} = \int_ {0} ^ {\pi / 2} 1 \mathrm{d} t = \frac {\pi}{2}.
$$

$$
I _ {1} = \int_ {0} ^ {\pi / 2} \cos t \mathrm{d} t = \left[ \sin t \right] _ {0} ^ {\pi / 2} = 1.
$$

$$
I _ {2} = \int_ {0} ^ {\pi / 2} \cos^ {2} t \mathrm{d} t = 1 / 2 \int_ {0} ^ {\pi / 2} 1 + \cos (2 t) \mathrm{d} t = \frac {1}{2} \Big [ t + \frac {1}{2} \sin (2 t) \Big ] _ {0} ^ {\pi / 2} = \frac {\pi}{4}.
$$

Considérons le changement de variable $\begin{array} { r } { \phi : x \in [ 0 , \frac { \pi } { 2 } ] \mapsto \frac { \pi } { 2 } - x . } \end{array}$ . L'application $\phi$ est de classe $\mathcal { C } ^ { 1 }$ sur $\scriptstyle { \left[ 0 , { \frac { \pi } { 2 } } \right] }$ . On a 

$$
\begin{array}{r l} & I _ {n} = \int_ {0} ^ {\pi / 2} \cos^ {n} (t) \mathrm{d} t = \int_ {\phi (\pi / 2)} ^ {\phi (0)} \cos^ {n} (t) \mathrm{d} t = \int_ {\pi / 2} ^ {0} - \cos^ {n} (\pi / 2 - x) \mathrm{d} x \\ & \qquad = - \int_ {\pi / 2} ^ {0} \sin^ {n} (x) \mathrm{d} x = \int_ {0} ^ {\pi / 2} \sin^ {n} (x) \mathrm{d} x. \end{array}
$$

2 - Intégrons par parties, pour $n \in \mathbb { N } ^ { * }$ 

$$
\begin{array}{l} I _ {n + 1} = \int_ {0} ^ {\pi / 2} \sin^ {n} (t) \sin (t) \mathrm{d} t \\ \qquad = \left[ - \cos (t) \sin^ {n} (t) \right] _ {0} ^ {\pi / 2} + \int_ {0} ^ {\pi / 2} n \sin^ {n - 1} (t) \cos^ {2} (t) \mathrm{d} t \\ \qquad = n \int_ {0} ^ {\pi / 2} n \sin^ {n - 1} (t) (1 - \sin^ {2} (t)) \mathrm{d} t \\ \qquad = n \left(\int_ {0} ^ {\pi / 2} \sin^ {n - 1} (t) \mathrm{d} t - \int_ {0} ^ {\pi / 2} \sin^ {n + 1} (t) \mathrm{d} t\right) \\ \qquad = n (I _ {n - 1} - I _ {n + 1}). \end{array}
$$

On en déduit la relation $\begin{array} { r l } { ( \mathcal { R } ) } & { { } ( n + 1 ) I _ { n + 1 } = n I _ { n - 1 } } \end{array}$ 

Vérifions par un raisonnement par récurrence que pour tout $p \in \mathbb { N } ^ { * }$ 

$$
I _ {2 p} = \frac {P _ {1} (p)}{P _ {2} (p)} \frac {\pi}{2}
$$

La relation est vraie pour $p = 1$ puisque 

$$
I _ {2} = \frac {\pi}{4} \quad \text { et } \quad \frac {P _ {1} (1)}{P _ {2} (1)} \frac {\pi}{2} = \frac {1}{2} \frac {\pi}{2}.
$$

Supposons la relation vraie pour un entier p donné. On a alors d'après la relation de récurrence (R) 

$$
\begin{array}{l} I _ {2 (p + 1)} = I _ {2 p + 2} = \frac {2 p + 1}{2 p + 2} I _ {2 p} = \frac {\pi}{2} \frac {2 p + 1}{2 p + 2} \frac {P _ {1} (p)}{P _ {2} (p)} \\ = \frac {\pi}{2} \frac {2 p + 1}{2 p + 2} \frac {\prod_ {k = 1} ^ {p} 2 k - 1}{\prod_ {k = 1} ^ {p} 2 k} = \frac {\pi}{2} \frac {\prod_ {k = 1} ^ {p + 1} (2 k - 1)}{\prod_ {k = 1} ^ {p + 1} 2 k} = \frac {\pi}{2} \frac {P _ {1} (p + 1)}{P _ {2} (p + 1)}. \end{array}
$$

La relation 

$$
I _ {2 p + 1} = \frac {P _ {2} (p)}{P _ {1} (p + 1)}
$$

se démontre de la même manière en ayant recours à un raisonnement par $\mathrm { r } \acute { \mathrm { e } } { } -$ currence. 

3 - Pour tout $t \in [ 0 , \frac { \pi } { 2 } ]$ on a $0 \leqslant \cos ( t ) \leqslant 1$ . On en déduit que 

$$
0 \leqslant \cos^ {n} (t) = \cos (t) \cos^ {n - 1} (t) \leqslant \cos^ {n - 1} (t).
$$

Cela implique que 

$$
0 \leqslant I _ {n + 1} = \int_ {0} ^ {\frac {\pi}{2}} \cos^ {n + 1} (t) \mathrm{d} t \leqslant \int_ {0} ^ {\frac {\pi}{2}} \cos^ {n} (t) \mathrm{d} t = I _ {n}.
$$

La suite $( I _ { n } ) _ { n }$ converge vers un réel e. 

4 - Puisque la suite $( I _ { n } ) _ { n }$ converge , il en est de même de toutes les suites extraites de la suite $( I _ { n } ) _ { n }$ En particulier la suite extraite correspondant aux termes d'indice pair $\left( I _ { 2 p } \right) _ { p \in \mathbb { N } }$ et la suite extraite correspondant aux termes d'indice impair $( I _ { 2 p - 1 } ) _ { p \in \mathbb { N } ^ { * } }$ convergent vers e. On en déduit que la suite de terme généra $u _ { p } = { \frac { I _ { 2 p - 1 } } { I _ { 2 p } } }$ converge vers 1 . O r 

$$
\begin{array}{l} u _ {p} = \frac {I _ {2 p - 1}}{I _ {2 p}} = \frac {\frac {P _ {2} (p - 1)}{P _ {1} (p)}}{\frac {P _ {1} (p)}{P _ {2} (p)} \frac {\pi}{2}} = \frac {2}{\pi} \frac {P _ {2} (p - 1) P _ {2} (p)}{P _ {1} (p) ^ {2}} = \frac {2}{\pi} \frac {1}{2 p} \left(\frac {P _ {2} (p)}{P _ {1} (p)}\right) ^ {2} \\ = \frac {1}{p \pi} \left(\prod_ {k = 1} ^ {p} 2 k / \prod_ {k = 1} ^ {p} (2 k - 1)\right) ^ {2}. \end{array}
$$

Comme la suite $( u _ { p } ) _ { p }$ converge vers 1 , on en déduit la formule de Wallis, 

$$
\lim _ {n \longmapsto + \infty} \frac {1}{n} \left(\prod_ {k = 1} ^ {n} 2 k / \prod_ {k = 1} ^ {n} (2 k - 1)\right) ^ {2} = \pi .
$$

5 - Considérons la suite de terme général $w _ { n } \ = \ ( n + 1 ) I _ { n } I _ { n + 1 }$ · D 'après la relation de récurrence (R) , on a pour tout $n \in \mathbb { N }$ 

$$
w _ {n + 1} = (n + 2) I _ {n + 1} I _ {n + 2} = (n + 2) I _ {n + 1} \left(\frac {n + 1}{n + 2} I _ {n}\right) = (n + 1) I _ {n} I _ {n + 1} = w _ {n}.
$$

La suite $( w _ { n } ) _ { n }$ est donc une suite constante. On a $\begin{array} { r } { w _ { 0 } = I _ { 0 } I _ { 1 } = \frac { \pi } { 2 } } \end{array}$ donc $\begin{array} { r } { w _ { n } = \frac { \pi } { 2 } } \end{array}$ pour tout $n \in \mathbb { N }$ . Par ailleurs 

$$
w _ {n} = (n + 1) I _ {n} I _ {n + 1} \underset {+ \infty} {\sim} n I _ {n} ^ {2}.
$$

<sup>.</sup> On en déduit que $\frac { \pi } { 2 } \underset { + \infty } { \sim } n I _ { n } ^ { 2 }$ autrement dit que $I _ { n } \underset { + \infty } { \sim } \sqrt { \frac { \pi } { 2 n } }$ 

## Solution de l'exercice 1 1

1 - Pour tout $x \in \mathbb { R } _ { + } ^ { * }$ la fonct10n $g : t \longmapsto { \frac { \ln ( 1 + t x ) } { 1 + t ^ { 2 } } }$ est contmue sur l'intervalle $[ 0 , x ]$ en tant que quotient de deux fonctions continues sur $[ 0 , x ]$ , la fonction au dénominateur ne s'annulant pas. On en déduit par la première formule de la moyenne qu'il existe un réel $c \in ] 0 , x [$ tel que 

$$
f (x) = \int_ {0} ^ {x} g (t) \mathrm{d} t = x g (c) = x \frac {\ln (1 + c x)}{1 + c ^ {2}}.
$$

Lorsque x tend vers $0 , c$ tend vers 0 et, puisque $\operatorname* { l i m } _ { t  0 } g ( t ) = 0 ,$ , on en déduit que 

$$
\lim _ {x \to 0} f (x) = \lim _ {x \to 0} x g (c) = 0.
$$

L'application f est donc bien continue à droite en O. 

2 - a) On a 

$$
\begin{array}{r l} & {\frac {f (x + h) - f (x)}{h} = \frac {1}{h} \int_ {0} ^ {x + h} \frac {\ln (1 + t (x + h))}{1 + t ^ {2}} \mathrm{d} t - \frac {1}{h} \int_ {0} ^ {x} \frac {\ln (1 + t x)}{1 + t ^ {2}} \mathrm{d} t} \\ & {\qquad = \frac {1}{h} \int_ {0} ^ {x} \frac {\ln (1 + t (x + h))}{1 + t ^ {2}} \mathrm{d} t + \frac {1}{h} \int_ {x} ^ {x + h} \frac {\ln (1 + t (x + h))}{1 + t ^ {2}} \mathrm{d} t} \\ & {\qquad - \frac {1}{h} \int_ {0} ^ {x} \frac {\ln (1 + t x)}{1 + t ^ {2}} \mathrm{d} t} \\ & {\qquad = \frac {1}{h} \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \Big (\ln (1 + (x + h) t) - \ln (1 + x t) \Big) \mathrm{d} t} \\ & {\qquad + \frac {1}{h} \int_ {x} ^ {x + h} \frac {\ln (1 + (x + h) t)}{1 + t ^ {2}} \mathrm{d} t} \\ & {\qquad = I _ {2} (h) + I _ {1} (h).} \end{array}
$$

b) Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ et pour tout $h > - x$ la fonct10n $t \mapsto { \frac { \ln ( 1 + ( x + h ) t ) } { 1 + t ^ { 2 } } }$ est continue sur $[ x , x + h ]$ en tant que quotient de deux fonctions continues sur $[ x , x + h ]$ , la fonction au dénominateur ne s'annulant pas. On en déduit par la première formule de la moyenne qu'il existe un réel $c \in \left] x , x + h \right[$ tel que 

$$
I _ {1} (h) = \frac {\ln (1 + (x + h) c)}{1 + c ^ {2}}.
$$

Lorsque h tend vers $0 ,$ le réel c tend vers x et par conséquent 

$$
\lim _ {h \to 0} I _ {1} (h) = \frac {\ln (1 + x ^ {2})}{1 + x ^ {2}}.
$$

c) La fonction rationnelle $t \mapsto { \frac { t } { ( 1 + t ^ { 2 } ) ( 1 + x t ) } }$ admet une décomposition en éléments simples dans � de la forme : 

$$
{\frac {t}{(1 + t ^ {2}) (1 + x t)}} = {\frac {\alpha t + \beta}{1 + t ^ {2}}} + {\frac {\gamma}{1 + x t}},
$$

où les coeficients $\alpha , \beta , \gamma$ sont déterminés en utilisant les techniques présentées au chapitre 7. On obtient 

$$
\gamma = - \frac {x}{x ^ {2} + 1}, \quad \beta = \frac {x}{x ^ {2} + 1} \quad \mathrm{et} \quad \alpha = \frac {1}{x ^ {2} + 1}.
$$

On en déduit que 

$$
\begin{array}{r l} & {\phi (x) = \alpha \int_ {0} ^ {x} \frac {t}{1 + t ^ {2}} \mathrm{d} t + \beta \int_ {0} ^ {x} \frac {1}{t ^ {2}} \mathrm{d} t + \gamma \int_ {0} ^ {x} \frac {1}{1 + x t} \mathrm{d} t} \\ & {\qquad = \frac {\alpha}{2} \Big [ \ln (1 + t ^ {2}) \Big ] _ {0} ^ {x} + \beta \Big [ \arctan (t) \Big ] _ {0} ^ {x} + \frac {\gamma}{x} \Big [ \ln (1 + x t) \Big ] _ {0} ^ {x}} \\ & {\qquad = \frac {\alpha}{2} \ln (1 + x ^ {2}) + \beta \arctan (x) + \frac {\gamma}{x} \ln (1 + x ^ {2})} \\ & {\qquad = \frac {x}{x ^ {2} + 1} \arctan (x) - \frac {1}{2 (1 + x ^ {2})} \ln (1 + x ^ {2}).} \end{array}
$$

d) Considérons, pour $t \in \mathbb { R } ^ { + }$ fixé, l'application $\psi _ { t } : x \in \mathbb { R } ^ { + } \longmapsto \ln ( 1 + x t )$ L'application $\psi _ { t }$ est de classe ${ \mathcal { C } } ^ { \infty }$ et pour tout $x \in \mathbb { R } ^ { + }$ on a 

$$
\psi_ {t} ^ {\prime} (x) = \frac {t}{1 + x t}, \quad \psi_ {t} ^ {\prime \prime} (x) = - \frac {t ^ {2}}{(1 + x t) ^ {2}}.
$$

D'après la formule de Taylor-Lagrange à l'ordre 1 , il existe un réel $c \in ] x , x + h [$ tel que 

$$
\psi_ {t} (x + h) - \psi_ {t} (x) = h \psi_ {t} ^ {\prime} (x) + \frac {h ^ {2}}{2} \psi_ {t} ^ {\prime \prime} (c),
$$

autrement dit , il existe un réel $c \in ] x , x + h [$ tel que 

$$
\ln (1 + (x + h) t) - \ln (1 + x t) = \frac {t h}{1 + x t} - \frac {t ^ {2} h ^ {2}}{2 (1 + c t) ^ {2}}.
$$

On a donc 

$$
\begin{array}{r l} I _ {2} (h) & = \frac {1}{h} \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \left(\ln (1 + (x + h) t) - \ln (1 + x t)\right) \mathrm{d} t \\ & = \frac {1}{h} \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \left(\psi_ {t} (x + h) - \psi_ {t} (x)\right) \mathrm{d} t \\ & = \frac {1}{h} \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \left(\frac {t h}{1 + x t} - \frac {t ^ {2} h ^ {2}}{2 (1 + c t) ^ {2}}\right) \mathrm{d} t \\ & = \int_ {0} ^ {x} \frac {t}{(1 + t ^ {2}) (1 + x t)} \mathrm{d} t - \frac {h}{2} \int_ {0} ^ {x} \frac {t}{(1 + c t) ^ {2} (1 + t ^ {2})} \mathrm{d} t \\ & = \phi (x) - \frac {h}{2} R (h) \end{array}
$$

où $R ( h ) = \int _ { 0 } ^ { x } { \frac { t ^ { 2 } } { ( 1 + c t ) ^ { 2 } ( 1 + t ^ { 2 } ) } }$ dt. Puisque $x > 0 , h > - x$ et que $c \in ] x , x + h [ ,$ $t \in ] 0 , x [ ,$ on a $1 + c t \geqslant 1$ et $1 + t ^ { 2 } \geqslant 1$ . On en déduit que 

$$
0 \leqslant \frac {t ^ {2}}{(1 + c t) ^ {2} (1 + t ^ {2})} \leqslant t ^ {2}
$$

et par conséquent que $0 \leqslant R ( h ) \leqslant \int _ { 0 } ^ { x } t ^ { 2 } \mathrm { d } t = { \frac { x ^ { 3 } } { 3 } } .$ 

e) Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on $\mathrm { ~ a ~ } \frac { f ( x + h ) - f ( x ) } { h } = I _ { 1 } ( h ) + I _ { 2 } ( h )$ . Des questions précédentes, on déduit que : 

$- \ \operatorname* { l i m } _ { h \to 0 } I _ { 2 } ( h ) \ = \ \phi ( x )$ car l $\mathrm { m } _ { h  0 } { \textstyle \frac { 1 } { 2 } } h R ( h ) = 0$ puisqu'il s'agit du produit d'une fonction tendant vers 0 par une fonction bornée ; 

$$
- \lim _ {h \rightarrow 0} I _ {1} (h) = \ln (1 + x ^ {2}) / (1 + x ^ {2}).
$$

Ainsi , la quantité ${ \begin{array} { r } { { \frac { 1 } { h } } ( f ( x + h ) - f ( x ) ) } \end{array} }$ a une limite lorsque h tend vers 0 pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ . On en déduit que f est dérivable sur $\mathbb { R } _ { + } ^ { * }$ , de dérivée en $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ 

$$
f ^ {\prime} (x) = \lim _ {h \rightarrow 0} \frac {f (x + h) - f (x)}{h} = \frac {\ln (1 + x ^ {2})}{1 + x ^ {2}} + \phi (x).
$$

3 - Pour tout $x \in ] 0 , + \infty [ .$ , on $\textsf { \textsf { f } } ^ { \prime } ( x ) = { \frac { \ln ( 1 + x ^ { 2 } ) } { 1 + x ^ { 2 } } } + \phi ( x )$ . On en déduit que 

$$
\begin{array}{r l} & f (x) = f (0) + \int_ {0} ^ {x} f ^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {x} \left(\frac {\ln (1 + t ^ {2})}{1 + t ^ {2}} + \phi (t)\right) \mathrm{d} t \\ & \qquad = \int_ {0} ^ {x} \left(\frac {t}{t ^ {2} + 1} \arctan (t) + \frac {\ln (1 + t ^ {2})}{2 (1 + t ^ {2})}\right) \mathrm{d} t \\ & \qquad = \int_ {0} ^ {x} \left(u ^ {\prime} (t) v (t) + u (t) v ^ {\prime} (t)\right) \mathrm{d} t \end{array}
$$

où $u : t \in \mathbb { R } ^ { + } \mapsto { \frac { 1 } { 2 } } \arctan ( t ) { \mathrm { ~ e t ~ } } v : t \in \mathbb { R } ^ { + } \mapsto \ln ( 1 + t ^ { 2 } )$ . On a donc 

$$
f (x) = \int_ {0} ^ {x} (u (t) v (t)) ^ {\prime} \mathrm{d} t = u (x) v (x) - u (0) v (0) = \frac {1}{2} \arctan (x) \ln (1 + x ^ {2}).
$$

# L'intégrale généralisée

Au chapitre précédent nous avons étudié l'intégrale d'une fonction définie su un intervalle fermé et borné de <sub>R</sub> Nous nous intéressons dans ce chapitre à l'intégration d'une fonction définie sur un intervalle I qui n'est pas fermé ou qui n'est pas borné, c'est-à-dire sur un intervalle de l 'une des formes suivantes , 

l . $I = [ a , b [$ où $a \in \mathbb { R }$ et $b \in { \overline { { \mathbb { R } } } }$ avec $a < b ,$ 

2 . $I = \left] a , b \right]$ où $a \in { \overline { { \mathbb { R } } } }$ et $b \in \mathbb { R }$ avec $a < b ,$ 

3 . $I = \left| a , b \right|$ où $a \in { \overline { { \mathbb { R } } } }$ e t $b \in { \overline { { \mathbb { R } } } }$ avec $a < b ,$ 

E n d'autres termes, o n cherche à intégrer une fonction sur u n intervalle non borné ou à intégrer sur un intervalle d'extrémités a et b une fonction non bornée au voisinage de a ou de b. Cette intégrale est qualifiée d 'intégrale généralisée ou encore d 'intégrale impropre. 

## 19.1 Nature d'une intégrale généralisée

DÉFINITION 19.1 (Fonction localement intégrable)
Soit f une application définie sur un intervalle I. On dit que f est localement intégrable (au sens de Riemann) sur I si pour tout $(\alpha,\beta)\in I^{2}$ la restriction de f à l'intervalle fermé et borné $[\alpha,\beta]$ est Riemann-intégrable. 

Les résultats que nous avons établis pour l 'intégrale de Riemann conduisent aux critères suivants permettant d'établir qu'une fonction est localement intégrable. 

- Il résulte de la proposition 1 8. 2, page 897, que toute fonction continue sur I est localement intégrable sur I . 

- Il résulte de la proposition 1 8.3, page 898, que toute fonction continue par morceaux sur I est localement intégrable sur I. 

- Il résulte de l'exercice 2 , page 898 , que toute fonction monotone sur I est localement intégrable sur I. 

Il résulte également des propriétés de l 'intégrale de Riemann que l'ensemble des fonctions localement intégrables sur un intervalle I donné est un IR-espace vectoriel. 

## DÉFINITION 19.2 (Nature d'une intégrale généralisée)

X <sup>Soit</sup> <sup>f</sup> <sup>une</sup> <sup>application</sup> <sup>localement</sup> <sup>intégrable</sup> <sup>sur</sup> $[ a , b [$ où $a \in \mathbb { R }$ et $b \in { \overline { { \mathbb { R } } } }$ avec $a < b .$ On dit que l 'intégrale de f sur $[ a , b ]$ est convergente si la fonction 

$$
F: x \in [ a, b [ \longmapsto \int_ {a} ^ {x} f (t) \mathrm{d} t
$$

admet une limite (finie) lorsque x tend vers b. Cette limite est appelée intégrale généralisée de f sur $[ a , b ]$ et elle est notée $\textstyle \int _ { a } ^ { b } f ( t )$ dt . Si cette limite n'existe pas, on dit que l 'intégrale de f sur $[ a , b [$ est divergente. 

X Soit f une application localement intégrable sur $\textstyle \left| a , b \right|$ où $a \in { \overline { { \mathbb { R } } } }$ et $b \in \mathbb { R }$ avec $a < b .$ . On dit que l 'intégrale de f sur $] a , b ]$ est convergente si la fonction 

$$
F: x \in ] a, b ] \longmapsto \int_ {x} ^ {b} f (t) \mathrm{d} t
$$

admet une limite (finie) lorsque x tend vers a . Cette limite est appelée intégrale généralisée de f sur $\textstyle \left| a , b \right|$ et elle est notée $\textstyle \int _ { a } ^ { b } f ( t )$ dt . Si cette limite n'existe pas, on dit que l 'intégrale de f sur $\textstyle \left| a , b \right]$ est divergente 

Remarque La définition 19.2 pour l'intégrale généralisée d'une fonction f localement intégrable sur l 'intervalle $\left[ a , b [ \ \left( \mathrm { r e s p . } \ \middle | a , b \right| \right)$ est cohérente avec la définition donnée pour l 'intégrale d'une fonction Riemann-intégrable sur $[ a , b ]$ au sens où si f est Riemann-intégrable sur $[ a , b ]$ alors la valeur de l 'intégra.le de Riemann $\textstyle \int _ { a } ^ { b } f ( t )$ dt est égale à la limite lorsque x tend vers b (resp . a) de $F ( x )$ 

DÉFINITION 1 9 . 3 Soit f une application localement intégrable sur $\textstyle \left| a , b \right|$ où $( a , b ) \in \mathbb { R }$ avec $a \ < \ b$ et soit $c \in \left| a , b \right|$ [ . On dit que l 'intégrale de f sur $] a , b [$ est convergente si les intégrales $\textstyle \int _ { a } ^ { c } f ( t )$ dt et $\textstyle \int _ { c } ^ { b } f ( t )$ dt sont conver-$g e n t e s ^ { ( 1 ) }$ . Dans ce cas, on appelle intégrale généralisée de f sur $] a , b [$ [ le réel noté $\textstyle \int _ { a } ^ { b } f ( t )$ dt qui est défini par 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = \int_ {a} ^ {c} f (t) \mathrm{d} t + \int_ {c} ^ {b} f (t) \mathrm{d} t.
$$

Considérons une fonction f définie sur un intervalle $I = \left] a , b \right[$ privé d'un nombre fini de valeurs $\{ c _ { k } \} _ { k = 1 , \dots , n }$ avec 

$$
a <   c _ {1} <   \dots <   c _ {n} <   b.
$$

On pose $c _ { 0 } = a$ et $c _ { n + 1 } = b .$ . Si, pour tout k $\in \{ 0 , \ldots , n \}$ , f est localement inté- grable sur chacun des intervalles $I _ { k } = ] c _ { k } , c _ { k + 1 } [$ et si les intégrales $\int _ { c _ { k } } ^ { c _ { k + 1 } } f ( t )$ dt sont convergentes alors on dit que f admet une intégrale généralisée sur $\textstyle | a , b |$ convergente et on pose 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = \sum_ {k = 0} ^ {n} \int_ {c _ {k}} ^ {c _ {k + 1}} f (t) \mathrm{d} t.
$$

Le principe de l'étude de la nature d'une intégrale généralisée consiste donc à découper l'intervalle d'intégration en autant de sous-intervalles que nécessaire de sorte que f soit localement Riemann-intégrable sur chacun de ces sousintervalles et à étudier la nature de chacune des intégrales généralisées. Si elles sont toutes convergentes alors l 'intégrale généralisée de $f$ sur I est convergente. Si l'une des intégrales généralisées de $f$ sur $I _ { k }$ diverge alors l 'intégrale généralisée de f sur est divergente. 

## Exemples

1 . L'application $f : x \in [ 1 , + \infty [ \mapsto \frac { 1 } { x }$ est continue, donc localement intégrable sur $[ 1 , + \infty [$ . On a pour tout $x \in ] 1 , { \overset { \cdot } { + } } \infty [$ , 

$$
F (x) = \int_ {1} ^ {x} \frac {1}{t} \mathrm{d} t = \ln (x) \quad \text { et } \quad \lim _ {x \to + \infty} F (x) = + \infty .
$$

L'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } { \frac { 1 } { t } }$ dt est donc divergente. 

2. L'application $f : x \in \mathbb { R } ^ { + } \mapsto \mathrm { e } ^ { - x }$ est continue, donc localement intégrable sur $[ 0 , + \infty [$ . Pour tout ${ \boldsymbol { x } } \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
F (x) = \int_ {0} ^ {x} \mathrm{e} ^ {- t} \mathrm{d} t = \left[ - \mathrm{e} ^ {- t} \right] _ {0} ^ {x} = 1 - \mathrm{e} ^ {- x} \quad \text {et} \quad \lim _ {x \to + \infty} F (x) = 1.
$$

L'intégrale de f sur $[ 0 , + \infty [$ est donc convergente et $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t } ~ \mathrm { d } t = 1 } \end{array}$ 

3. L'application $f : x \in \left] 0 , 1 \right. \mapsto 1 / \sqrt { x }$ est continue, donc localement intégrable sur J O , l J . Pour tout réel $x \in ] 0 , 1 ]$ , on a 

$$
F (x) = \int_ {x} ^ {1} \frac {1}{\sqrt {t}} \mathrm{d} t = \left[ 2 \sqrt {t} \right] _ {x} ^ {1} = 2 - 2 \sqrt {x} \quad \text {et} \quad \lim _ {x \to 0} F (x) = 2.
$$

L'intégrale de f sur J O , lJ est donc convergente et $\textstyle \int _ { 0 } ^ { 1 } { 1 / { \sqrt { t } } } \mathrm { d } t = 2$ 

4. L'application $f : x \in \mathbb { R } ^ { + } \mapsto \sin ( x )$ est continue, donc localement intégrable sur $[ 0 , + \infty [$ . On a pour tout réel $x \in \mathbb { R } ^ { + }$ ， 

$$
F (x) = \int_ {0} ^ {x} \sin (t) \mathrm{d} t = \left[ - \cos (t) \right] _ {0} ^ {x} = 1 - \cos (x)
$$

et cosinus $\mathbf { n ^ { \prime } a }$ pas de limite en +o. L'intégrale de $f$ sur $[ 0 , + \infty [$ est donc divergente. 

5. L'application $f : x \in \mathbb { R } ^ { + } \mapsto 1 / ( 1 + x ^ { 2 } )$ est continue, donc localement inté grable sur $[ 0 , + \infty [$ . Pour tout réel $x \in \mathbb { R } ^ { + }$ , on a 

$$
F (x) = \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \mathrm{d} t = \left[ \arctan (t) \right] _ {0} ^ {x} = \arctan (x) \quad \text {et} \quad \lim _ {x \to + \infty} F (x) = \frac {\pi}{2}.
$$

L'intégrale de $f$ sur $[ 0 , + \infty [$ est donc convergente et $\textstyle \int _ { 0 } ^ { + \infty } 1 / ( 1 + t ^ { 2 } ) \ \mathrm { d } t = \pi / 2$ De même, f étant continue sur $] - \infty , 0 ]$ , elle est localement intégrable su $] - \infty , 0 ]$ . Pour tout réel $\boldsymbol { x } \in \mathbb { R } ^ { - }$ , on a 

$$
F (x) = \int_ {x} ^ {0} \frac {1}{1 + t ^ {2}} \mathrm{d} t = \left[ \arctan (t) \right] _ {x} ^ {0} = - \arctan (x) \quad \text {et} \quad \lim _ {x \to - \infty} F (x) = \frac {\pi}{2}.
$$

L'intégrale de f sur $] - \infty , 0 ]$ est convergente et $\textstyle \int _ { - \infty } ^ { 0 } 1 / ( 1 + t ^ { 2 } ) \mathrm { d } t = \pi / 2$ . On en déduit que l'intégrale de $f$ sur IR'. est convergente et 

$$
\int_ {- \infty} ^ {+ \infty} \frac {1}{1 + t ^ {2}} \mathrm{d} t = \int_ {- \infty} ^ {0} \frac {1}{1 + t ^ {2}} \mathrm{d} t + \int_ {0} ^ {+ \infty} \frac {1}{1 + t ^ {2}} \mathrm{d} t = \pi .
$$

EXERCICE 1 Déterminer la nature et la valeur éventuelle des intégrales généralisées suivantes : 

$$
1. \int_ {0} ^ {1} \ln (t) \mathrm{d} t \quad 2. \int_ {0} ^ {+ \infty} \frac {1}{1 - t ^ {2}} \mathrm{d} t \quad 3. \int_ {0} ^ {+ \infty} \frac {1}{\sqrt {| 1 - t ^ {2} |}} \mathrm{d} t
$$

## Interprétation graphique

$\begin{array} { r } { F ( x ) = \int _ { a } ^ { x } f ( t ) } \end{array}$ dt représente l'aire algébrique $\mathcal { A } _ { x }$ (hachurée sur la figure cicontre) comprise entre la représentation graphique de $f ,$ l'axe des abscisses et les droites parallèles à l'axe des ordonnées et passant par les points des coordonnées $( a , 0 )$ et $( x , 0 )$ . Dire que l'intégrale $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt converge signifie que lorsque x tend vers +o l'aire $\mathcal { A } _ { x }$ tend vers une limite finie. On a ainsi l'exemple d'un domaine dont le périmètre est infini mais dont l'aire finie 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/2e323838-cf18-4739-8259-e3afb20179d9/00ff5bdf3b86129b7f8a586c94d4a1c724e052742efafe959814a30f222da720.jpg)



Fig. 1 $\textstyle \int _ { a } ^ { x } f ( t )$ dt représente l'aire algébrique hachurée.


## Remarques

1 . Il est inexact d'écrire $\begin{array} { r } { \int _ { - \infty } ^ { + \infty } f ( t ) ~ \mathrm { d } t = \operatorname* { l i m } _ { x  + \infty } \int _ { - x } ^ { x } f ( t ) } \end{array}$ dt . Si c'était le cas , toute fonction impaire continue sur IR'. aurait une intégrale convergente égale à zéro . Par exemple, l'intégrale sur $[ 0 , + \infty [$ de la fonction $f : x \in \mathbb { R } \mapsto \sin ( x )$ est divergente (voir l'exemple 4 page 967) et l'intégrale sur $] - \infty , 0 [$ est aussi divergente. L'intégrale sur IR de f est donc divergente alors que $\textstyle \int _ { - x } ^ { x } f ( t )$ dt = O . Toutefois, s i l'intégrale généralisée $\int _ { - \infty } ^ { + \infty } f ( t )$ d t converge alors l a valeur d e l'intégrale est égale à $\textstyle \operatorname* { l i m } _ { x \to + \infty } \int _ { - x } ^ { x } f ( t )$ dt . 

2 . Avant de calculer l'intégrale d'une fonction sur un intervalle donné il faut s'assurer que la fonction considérée est bien intégrable sur ledit intervalle Ainsi l'application $x \in \mathbb { R } ^ { * } \mapsto 1 / x \ \mathrm { n } ^ { \prime } \mathrm { e s t }$ pas localement Riemann-intégrable sur $[ - 1 , 1 ]$ . En efet , les intégrales $\int _ { - 1 } ^ { 0 } { \frac { 1 } { t } }$ dt et $\int _ { 0 } ^ { 1 } { \frac { 1 } { t } }$ dt sont divergentes , voir l'exemple 1 page 967. Un calcul sans précaution pourrait conduire à écrire 

$$
\int_ {- 1} ^ {1} \frac {1}{t} \mathrm{d} t = \left[ \ln (| t |) \right] _ {- 1} ^ {1} = 0
$$

ce qui est bien sûr inexact . 

Un premier critère pour déterminer la nature d'une intégrale généralisée est fourni par la proposition suivante (on a un énoncé similaire concernant l 'inté- grale généralisée $\textstyle \int _ { - \infty } ^ { b } f ( t ) \ d t )$ 

PROPOSITION 19.1 Soit f une fonction localement Riemann-intégrable sur $[ a , + \infty [$ . Si f admet une limite non nulle en +o alors l 'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt diverge. 

Démonstration Supposons que la fonction $f$ localement Riemann-intégrable sur $[ a , + \infty [$ admette pour limite en +o le réel strictement positif $\ell$ et montrons que dans ce cas l'intégrale indéfinie $\textstyle F ( x ) = \int _ { a } ^ { x } f ( t )$ dt tend vers +o en +o. Le cas où $\ell < 0$ se déduira de la situation considérée en considérant l'application $- f$ 

Puisque C2> f admet pour limite $\ell$ en $+ \infty$ , 

$$
\exists \tau \in \mathbb {R} \quad \forall x \in ] a, + \infty [ \quad (x \geqslant \tau \implies | f (x) - \ell | \leqslant \frac {1}{2} \ell).
$$

Soit $\eta = \operatorname* { m a x } \{ a , \tau \}$ . Pour tout $x \in [ \eta , + \infty ]$ on a $\begin{array} { r } { \frac { 1 } { 2 } \ell \leqslant f ( x ) \leqslant \frac { 3 } { 2 } \ell } \end{array}$ et par conséquent 

$$
\underbrace {\int_ {\eta} ^ {x} \frac {1}{2} \ell \mathrm{d} t} _ {= \frac {1}{2} \ell (x - \eta)} \leqslant \int_ {\eta} ^ {x} f (t) \mathrm{d} t \leqslant \underbrace {\int_ {\eta} ^ {x} \frac {3}{2} \ell \mathrm{d} t} _ {= \frac {3}{2} \ell (x - \eta)}.
$$

Désignons par $C$ la valeur de l'intégrale de Riemann de $f$ entre $^ a$ et $\eta$ ; pour tout $x \in [ \eta , + \infty ] ,$ on a 

$$
F (x) = \int_ {a} ^ {\eta} f (t) \mathrm{d} t + \int_ {\eta} ^ {x} f (t) \mathrm{d} t = C + \int_ {\eta} ^ {x} f (t) \mathrm{d} t
$$

et par conséquent, 

$$
\frac {1}{2} \ell (x - \eta) + C \leqslant F (x) \leqslant \frac {3}{2} \ell (x - \eta) + C.
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } \frac { 1 } { 2 } \ell ( x - \eta ) + C = + \infty , } \end{array}$ , le théorème 13. 2 , page 607, indique que $F$ a pour limite +o en +o. L'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt est par conséquent divergente. □ 

La proposition 1 9. 1 indique que si $f$ est une fonction localement Riemannintégrable sur $[ a , + \infty [$ [ admettant une limite en +o alors pour que l 'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt converge, il est nécessaire que $f$ tende vers 0 en +o . La condition n'est bien entendu pas sufisante comme le prouve l'exemple de l'intégrale généralisé $\textstyle \int _ { 1 } ^ { + \infty } { \frac { 1 } { t } }$ dt qui diverge, voir page 967. Par ailleurs , $f$ peut ne pas avoir de limite en +o et cependant avoir une intégrale gé- néralisée $\int _ { a } ^ { + \infty } f ( t )$ dt convergente. C 'est le cas par exemple de l'intégrale généralisée sur $[ 1 , + \infty \{ \mathrm { d e } \ f : x \in [ 1 , + \infty \big [ \mapsto \frac { x } { 1 + \sin ^ { 2 } ( x ) \mathrm { s h } ( x ) } $ qui converge bien que $f$ soit sans limite en +o (f est une fonction positive, non bornée qui tend vers +o en +o) . 

Nous étudierons ultérieurement d'autres critères permettant d 'établir la nature d'une intégrale généralisée. Nous allons dans un premier temps étendre au cas de l 'intégrale généralisée certains résultats vus au chapitre précédent pour l 'in tégrale de Riemann et qui sont utiles pour les calculs d 'intégrales généralisées 

## Calcul des intégrales généralisées

On retrouve pour l'intégrale généralisée les propriétés de l'intégrale de Riemann (linéarité, relation de Chasles , etc) données à la section 18 . 2 . 3 . Nous ne les redonnons pas. Nous allons présenter la formule de changement de variable et la formule d'intégration par parties pour l 'intégrale généralisée. 

## 19.2.1 Formule de changement de variable

PROPOSITION 19.2 (Formule du changement de variable) Soient $( a , b , \alpha , \beta ) \in \overline { { \mathbb { R } } } ^ { 4 }$ $\phi$ une bijection de ]a, b[ dans $\left| \alpha , \beta \right|$ de classe ${ \mathcal { C } } ^ { 1 }$ et $f$ une application continue sur $] \alpha , \beta [$ [ . L 'intégrale généralisée de f sur $] \alpha , \beta [$ est convergente si et seulement si l 'intégrale généralisée de $\left( f \circ \phi \right) \phi ^ { \prime }$ sur $\textstyle \left| a , b \right|$ est convergente. De plus, lorsque les intégrales généralisées convergent, on a 

$$
\int_ {\alpha} ^ {\beta} f (x) \mathrm{d} x = \int_ {a} ^ {b} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t.
$$

Démonstration Puisque $\phi$ est une bijection de $\textstyle \left| a , b \right|$ dans $\left| \alpha , \beta \right|$ qui est conti nue, il s'agit nécessairement d'une application strictement monotone <31 . D 'après la proposition 14. 1 , page 657, sa bijection réciproque $\phi ^ { - 1 }$ est une application continue et strictement monotone sur $] \alpha , \beta [$ , de même sens de variation que $\phi .$ . Nous allons supposer que $\phi$ est strictement croissante ; dans le cas où $\phi$ est strictement décroissante on peut efectuer un raisonnement en tout point analogue. Sous cette hypothèse, on a $\begin{array} { r } { \operatorname* { l i m } _ { y \to a ^ { + } } \phi ( y ) = \alpha } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { y \to b ^ { - } } \phi ( y ) = \beta } \end{array}$ 

<sub>�</sub> Supposons que l'intégrale généralisée de $f$ sur $\left] \alpha , \beta \right[$ soit convergente et consi dérons un réel $c \in \left] a , b \right[ . \mathrm { ~ D ~ } ^ { \mathrm { : ~ } }$ 'après la relation de Chasles , 

$$
\int_ {a} ^ {b} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t = \int_ {a} ^ {c} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t + \int_ {c} ^ {b} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t.
$$

Soit $y \in \left] a , c \right[ ;$ ; d'après les hypothèses de la proposition, l'application $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ y , c ]$ et $f$ est continue sur $[ y , c ]$ . La formule du changement de variable pour l'intégrale de Riemann <4l indique que 

$$
F (y) = \int_ {y} ^ {c} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t = \int_ {\phi (y)} ^ {\phi (c)} f (x) \mathrm{d} x
$$

Puisque $\begin{array} { r } { \operatorname* { l i m } _ { y \to a ^ { + } } \phi ( y ) = \alpha } \end{array}$ et que $f$ est Riemann-intégrable sur $] \alpha , \phi ( c ) ]$ ] , on a $\begin{array} { r } { \operatorname* { l i m } _ { y \to a ^ { + } } F ( y ) = \int _ { \alpha } ^ { \phi ( c ) } f ( x ) } \end{array}$ dx, ce qui d'après la définition 19.2 indique que l'intégrale généralisée $\textstyle \int _ { a } ^ { c } f ( \phi ( t ) ) \ \times \ \phi ^ { \prime } ( t )$ dt converge et qu'elle est égale à $\textstyle \int _ { \alpha } ^ { \phi ( c ) } f ( x )$ <lx. On établit de la même manière que · l'intégrale généralisée $\begin{array} { r } { \int _ { c } ^ { b } f ( \phi ( t ) ) \times \phi ^ { \prime } ( t ) } \end{array}$ dt converge et qu'elle est égale à $\textstyle \int _ { \phi ( c ) } ^ { \beta } f ( x )$ dx. 

D'après la définition 19.3, on peut donc en conclure que si l'intégrale de f su $] \alpha , \beta [$ est convergente alors l'intégrale généralisée de $( f \circ \phi ) \times \phi ^ { \prime }$ sur $] a , \dot { b } [$ est convergente et 

$$
\begin{array}{c} \int_ {a} ^ {b} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t = \int_ {a} ^ {c} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t + \int_ {c} ^ {b} f (\phi (t)) \times \phi^ {\prime} (t) \mathrm{d} t \\ = \int_ {\alpha} ^ {\phi (c)} f (x) \mathrm{d} x + \int_ {\phi (c)} ^ {\beta} f (x) \mathrm{d} x = \int_ {\alpha} ^ {\beta} f (x) \mathrm{d} x. \end{array}
$$

<sub>�</sub> Réciproquement, supposons que l 'intégrale généralisée de $( f \circ \phi ) \times \phi ^ { \prime }$ sur $\textstyle | a , b |$ soit convergente et montrons que l 'intégrale généralisée $\textstyle \int _ { \gamma } ^ { \beta } f ( x )$ dx est convergente. D 'après la relation de Chasles, étant donné un rée $\gamma \in ] \alpha , \beta [$ , on a 

$$
\int_ {\alpha} ^ {\beta} f (x) \mathrm{d} x = \int_ {\alpha} ^ {\gamma} f (x) \mathrm{d} x + \int_ {\gamma} ^ {\beta} f (x) \mathrm{d} x.
$$

Soit $z \in ] \alpha , \gamma [$ ; puisque $\phi$ est une bijection de $\textstyle \left| a , b \right|$ dans $] \alpha , \beta [ $ , il existe un unique réel $c \in \left| a , b \right|$ tel que $\gamma = \phi ( c )$ et il existe un unique réel $y \in \left| a , c \right|$ tel que $z = \phi ( y )$ . Comme $\phi$ est strictement croissante, on a $y \ < \ c .$ . D ' après les hypothèses de la proposition, l'application $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ y , c ]$ et $f$ est continue sur $[ z , \gamma ]$ . La formule du changement de variable pour l'intégrale de 

$$
\begin{array}{l} F (z) = \int_ {z} ^ {\gamma} f (x) \mathrm{d} x = \int_ {\phi (y)} ^ {\phi (c)} f (x) \mathrm{d} x = \int_ {y} ^ {c} f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t \\ = \int_ {\phi^ {- 1} (z)} ^ {c} f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t. \end{array}
$$

Comme lim ${ } . z \to \alpha ^ { + } \phi ^ { - 1 } ( z ) = a$ et que $( f \circ \phi ) \times \phi ^ { \prime }$ est Riemann-intégrable sur $\left] a , c \right]$ , on a lim $\begin{array} { r } { \mathfrak { l } _ { z \to \alpha ^ { + } } F ( z ) = \int _ { a } ^ { c } f ( \phi ( t ) ) \phi ^ { \prime } ( t ) } \end{array}$ dt. D ' après la définition 1 9 . 2 , cela indique que l 'intégrale généralisée $\textstyle \int _ { \alpha } ^ { \gamma } f ( x )$ dx est convergente et qu'elle vaut $\textstyle \int _ { a } ^ { c } f ( \phi ( t ) ) \times \phi ^ { \prime } ( t )$ dt. On vérifie de la même manière que l'intégrale généralisée $\textstyle \int _ { \gamma } ^ { \beta } f ( x )$ dx est convergente et qu'elle vaut $\begin{array} { r } { \int _ { c } ^ { b } f ( \phi ( t ) ) \times \phi ^ { \prime } ( t ) } \end{array}$ dt. 

D 'après la définition 19.3, on a peut donc en conclure que si l 'intégrale de $( f \circ \phi ) \times \phi ^ { \prime }$ sur $| a , b |$ est convergente alors l'intégrale généralisée de $f$ sur $\left| \alpha , \beta \right|$ est convergente et 

$$
\begin{array}{r l} & {\int_ {\alpha} ^ {\beta} f (x) \mathrm{d} x = \int_ {\alpha} ^ {\gamma} f (x) \mathrm{d} x + \int_ {\gamma} ^ {\beta} f (x) \mathrm{d} x} \\ & {\qquad = \int_ {a} ^ {c} f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t + \int_ {c} ^ {b} f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t = \int_ {a} ^ {b} f (\phi (t)) \phi^ {\prime} (t) \mathrm{d} t.} \end{array}
$$

La proposition est démontrée. 

## Exemples

1 . Intéressons-nous à la nature de l 'intégrale généralisée $\int _ { 1 } ^ { + \infty } { \frac { \mathrm { e } ^ { - x } } { { \mathrm { s h } } ^ { 3 } ( x ) } }$ dx en utilisant la fonction de changement de variable $\phi : t \in [ { \mathrm { e } } , + \infty [ \mapsto \ln ( t ) \in [ 1 , + \infty [$ L'application $f : x \in [ 1 , + \infty [ \mapsto \frac { \mathrm { e } ^ { - x } } { \mathrm { s h } ^ { 3 } ( x ) }$ est continue sur $[ 1 , + \infty [$ et par consé quent localement Riemann-intégrable sur cet intervalle. L'application $\phi$ est de classe ${ \mathcal { C } } ^ { 1 }$ et il s'agit d'une bijection. D'après la formule du changement de va riable, les intégrales généralisées suivantes sont de même nature et elles sont égales si elles convergent : 

$$
\int_ {1} ^ {+ \infty} \frac {\mathrm{e} ^ {- x}}{\operatorname{sh} ^ {3} (x)} \mathrm{d} x \quad \text {et} \quad \int_ {\mathrm{e}} ^ {+ \infty} \frac {\mathrm{e} ^ {- \ln (t)}}{\operatorname{sh} ^ {3} (\ln (t))} \frac {1}{t} \mathrm{d} t.
$$

Pour tout $t \in [ { \mathbf { e } } , + \infty [ $ , on a 

$$
\frac {\mathrm{e} ^ {- \ln (t)}}{t \operatorname{sh} ^ {3} (\ln (t))} = \frac {8 t}{(t ^ {2} - 1) ^ {3}}.
$$

Or, pour tout $T \in ] \mathbf { e } , + \infty [$ , on a 

$$
F (T) = \int_ {\mathrm{e}} ^ {T} \frac {8 t}{(t ^ {2} - 1) ^ {3}} \mathrm{d} t = \Big [ - \frac {2}{(t ^ {2} - 1) ^ {2}} \Big ] _ {\mathrm{e}} ^ {T} = \frac {2}{(\mathrm{e} ^ {2} - 1) ^ {2}} - \frac {2}{(T ^ {2} - 1) ^ {2}}.
$$

Comme lim $_ { T  + \infty } F ( T ) = 2 ( { \mathrm e } ^ { 2 } - 1 ) ^ { - 2 }$ , on en déduit que l'intégrale généralisée $\displaystyle \int _ { 1 } ^ { + \infty } { \frac { \mathrm { e } ^ { - x } } { \mathrm { s h } ^ { 3 } ( x ) } }$ d x converge et vaut $2 ( \mathrm { e } ^ { 2 } - 1 ) ^ { - 2 }$ 

2. Intéressons-nous à la nature de l 'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { 1 } \frac { \mathrm { e } ^ { - x } } { \mathrm { s h } ^ { 3 } ( x ) } } \end{array}$ dx en utilisan la fonction de changement de variable $\phi : t \in ] 1 , \mathsf { e } [ \mapsto \ln ( t ) \in ] \dot { 0 } , \dot { 1 } [$ [. L'application $f : x \in \left] 0 , 1 \right\} \mapsto \frac { \mathrm { e } ^ { - x } } { { \mathrm { s h } } ^ { 3 } ( x ) }$ est continue sur J O , lJ et par conséquent localement Riemann-intégrable sur cet intervalle. L'application <P est de classe $\mathcal { C } ^ { 1 }$ et il s ' agit d'une bijection. D 'après la formule du changement de variable, les intégrales généralisées suivantes sont de même nature : 

$$
\int_ {0} ^ {1} \frac {\mathrm{e} ^ {- x}}{\operatorname{sh} ^ {3} (x)} \mathrm{d} x \quad \text {et} \quad \int_ {1} ^ {\mathrm{e}} \frac {\mathrm{e} ^ {- \ln (t)}}{\operatorname{sh} ^ {3} (\ln (t))} \frac {1}{t} \mathrm{d} t.
$$

Pour tout $T \in ] 0 , 1 [ ,$ on a 

$$
\begin{array}{l} F (T) = \int_ {T} ^ {\mathrm{e}} \frac {\mathrm{e} ^ {- \ln (t)}}{\operatorname{sh} ^ {3} (\ln (t))} \mathrm{d} t = \int_ {T} ^ {\mathrm{e}} \frac {8 t}{(t ^ {2} - 1) ^ {3}} \mathrm{d} t = \left[ - \frac {2}{(t ^ {2} - 1) ^ {2}} \right] _ {T} ^ {\mathrm{e}} \\ = \frac {2}{(T ^ {2} - 1) ^ {2}} - \frac {2}{(\mathrm{e} ^ {2} - 1) ^ {2}}. \end{array}
$$

Comme F(T) n'a pas de limite quand $T$ tend vers 1 , on peut afirmer que l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { 1 } \frac { \mathrm { e } ^ { - x } } { \mathrm { s h } ^ { 3 } ( x ) } } \end{array}$ dx diverge. 

3. Intéressons-nous à l 'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { 1 } \sin ( 1 / x ) } \end{array}$ dx. L'application $\phi : t \in ] 1 , + \infty [ \mapsto 1 / t \in ] 0 , 1 [$ est une bijection de classe ${ \mathit { \mathcal { C } } } ^ { 1 }$ . D 'après la formule du changement de variable, l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { 1 } \sin ( 1 / x ) } \end{array}$ dx converge si et seulement si l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } \sin ( t ) / t ^ { 2 }$ dt converge. Nous établirons à la section 19.4 que cette dernière intégrale converge. 

EXERCICE 2 En utilisant la proposition 1 9 . 2 , montrer que l'intégrale gé- néralisée $\int _ { 0 } ^ { + \infty } \frac { \arctan ( t ) } { 1 + t ^ { 2 } }$ dt converge et déterminer sa valeur 

## 19.2.2 Intégration par parties

PROPOSITION 19.3 (Formule d'intégration par parties) Soient $( a , b ) \in \overline { { \mathbb { R } } } ^ { 2 }$ et u et V deux applications de classe ${ \mathcal { C } } ^ { 1 }$ sur ]a, b [ telles que la fonction $t \mapsto u ( t ) v ( t )$ possède une limite à droite en a et une limite à gauche en b. Les deux intégrales généralisées $\textstyle \int _ { a } ^ { b } u ( t ) v ^ { \prime } ( t )$ dt et $\textstyle \int _ { a } ^ { b } u ^ { \prime } ( t ) \medspace v ( t )$ dt sont de même nature. De plus, si elles convergent, on a 

$$
\int_ {a} ^ {b} u (t) v ^ {\prime} (t) \mathrm{d} t = \lim _ {t \to b ^ {-}} \bigl (u (t) v (t) \bigr) - \lim _ {t \to a ^ {+}} \bigl (u (t) v (t) \bigr) - \int_ {a} ^ {b} u ^ {\prime} (t) v (t) \mathrm{d} t.
$$

Démonstration Soient $( x , y , c ) \in ] a , b [ ^ { 3 }$ tel que $x < c < y$ . D ' après les hypothèses de la proposition, les applications U et V sont de classe $\mathcal { C } ^ { 1 }$ Sur $[ x , c ]$ et sur $\left[ c , y \right]$ . En utilisant la formule d'intégration par parties pour l'intégrale de 

$$
\int_ {x} ^ {c} u (t) v ^ {\prime} (t) \mathrm{d} t = u (c) v (c) - u (x) v (x) - \int_ {x} ^ {c} u ^ {\prime} (t) v (t) \mathrm{d} t\tag{1}
$$

$$
\int_ {c} ^ {y} u (t) v ^ {\prime} (t) \mathrm{d} t = u (y) v (y) - u (c) v (c) - \int_ {c} ^ {y} u ^ {\prime} (t) v (t) \mathrm{d} t.
$$

et 

(2 ) 

Supposons que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } u ^ { \prime } ( t ) \ d v ( t )$ dt converge ; d'après la dé finition 1 9 . 3 , les deux intégrales généralisées $\textstyle \int _ { a } ^ { c } u ^ { \prime } ( t ) \ : v ( t )$ dt et $\textstyle \int _ { c } ^ { b } u ^ { \prime } ( t ) \boldsymbol { v } ( t )$ dt sont convergentes. D 'après la définition 19.2, cela implique que la quantité $\textstyle \int _ { x } ^ { c } u ^ { \prime } ( t ) \ : v ( t )$ dt a une limite lorsque x tend vers a et que la quantité $\textstyle \int _ { c } ^ { b } u ^ { \prime } ( t ) \medspace v ( t )$ dt a une limite lorsque tend vers b. Comme par hypothèse la fonction $t \mapsto u ( t ) v ( t )$ possède une limite à droite en a et une limite à gauche en b, on déduit de la relation ( 1 ) que l 'intégrale généralisée $\textstyle \int _ { a } ^ { c } u ( t ) v ^ { \prime } ( t )$ dt converge et on déduit de la relation (2) que l'intégrale généralisée $\textstyle \int _ { c } ^ { b } u ( t ) v ^ { \prime } ( t )$ dt converge. Comme les deux intégrales généralisées $\textstyle \int _ { a } ^ { c } u ( t ) v ^ { \prime } ( t )$ dt et $\textstyle \int _ { c } ^ { b } u ( t ) \ : v ^ { \prime } ( t )$ dt convergent, la définition 19.3 indique que l 'intégrale généralisée $\begin{array} { r l } { \int _ { a } ^ { \bar { b } } u ( t ) v ^ { \prime } ( t ) } \end{array}$ dt converge elle aussi. De plus, en considérant les limites lorsque x tend vers a et lorsque y tend vers b dans les relations ( 1 ) et (2) , on obtient 

et 

$$
\begin{array}{r c l} \int_ {a} ^ {c} u (t) v ^ {\prime} (t) \mathrm{d} t & = & u (c) v (c) - \lim _ {t \to a ^ {+}} \bigl (u (t) v (t) \bigr) - \int_ {a} ^ {c} u ^ {\prime} (t) v (t) \mathrm{d} t, \\ \int_ {c} ^ {b} u (t) v ^ {\prime} (t) \mathrm{d} t & = & \lim _ {t \to b ^ {-}} \bigl (u (t) v (t) \bigr) - u (c) v (c) - \int_ {c} ^ {b} u ^ {\prime} (t) v (t) \mathrm{d} t. \end{array}
$$

En sommant ces deux relations , on établit que 

$$
\int_ {a} ^ {b} u (t) v ^ {\prime} (t) \mathrm{d} t = \lim _ {t \to b ^ {-}} \bigl (u (t) v (t) \bigr) - \lim _ {t \to a ^ {+}} \bigl (u (t) v (t) \bigr) - \int_ {a} ^ {b} u ^ {\prime} (t) v (t) \mathrm{d} t.
$$

Par ailleurs, en échangeant le rôle des deux intégrales de chacun des membres des équations ( 1 ) et (2) , on établit de la même manière que ce qui vient d'être fait que si l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } u ( t ) v ^ { \prime } ( t )$ dt converge alors l 'intégrale gé néralisée $\textstyle \int _ { a } ^ { b } u ^ { \prime } ( t ) \ d v ( t )$ dt converge aussi. Cela permet d'afirmer que les deux intégrales généralisées sont de même nature. □ 

Remarque Si on note $\left[ u ( t ) v ( t ) \right] _ { a } ^ { b }$ le terme $\begin{array} { r } { \operatorname* { l i m } _ { t  b ^ { - } } u ( t ) v ( t ) - \operatorname* { l i m } _ { t  a ^ { + } } u ( t ) v ( t ) } \end{array}$ dans la proposition 1 9 . 3 alors la formule d 'intégration par parties pour une intégrale généralisée a une expression analogue à celle donnée au théorème 18. 1 , page 919, pour l 'intégrale de Riemann. 

## Exemples

1 . Appliquons la formule d'intégration par parties pour calculer $\textstyle \int _ { 0 } ^ { 1 } ( \ln ( t ) ) ^ { 2 }$ dt. La fonction $t \mapsto ( \ln ( t ) ) ^ { 2 }$ est continue sur JO, lJ donc localement intégrable sur ] O , 1 J . Considérons les deux applications 

$$
u: t \in ] 0, 1 ] \longmapsto \ln (t) \quad \text { et } \quad v ^ {\prime}: t \in ] 0, 1 ] \longmapsto \ln (t).
$$

On a 

$$
u ^ {\prime}: t \in ] 0, 1 ] \longmapsto 1 / t \quad \text { et } \quad v: t \in ] 0, 1 ] \longmapsto t \ln (t) - t.
$$

Les applications u et v sont de classe $\mathcal { C } ^ { 1 }$ sur $] 0 , 1 ]$ et $\begin{array} { r } { \operatorname* { l i m } _ { t  0 ^ { + } } u ( t ) \upsilon ( t ) = 0 } \end{array}$ . De plus, l 'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { 1 } u ^ { \prime } ( t ) v ( t ) \ d t } \end{array}$ dt converge puisque 

$$
\int_ {0} ^ {1} u ^ {\prime} (t) v (t) \mathrm{d} t = \int_ {0} ^ {1} (\ln (t) - 1) \mathrm{d} t = - 1 + \int_ {0} ^ {1} \ln (t) \mathrm{d} t
$$

et il a été établi à l'exercice 1 que l 'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 }$ ln(t) dt est convergente et vaut - 1 . La formule d'intégration par parties indique que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 } ( \ln ( t ) ) ^ { 2 }$ dt converge et que 

$$
\int_ {0} ^ {1} (\ln (t)) ^ {2} \mathrm{d} t = u (1) v (1) - \int_ {0} ^ {1} (\ln (t) - 1) \mathrm{d} t = 2.
$$

2. Intéressons-nous à l'intégrale généralisée $^ { ( 7 ) } \int _ { \frac { \pi } { 2 } } ^ { + \infty } \sin ( t ) / t$ dt. La fonction $t \mapsto \sin ( t ) / t$ est continue sur $\scriptstyle \left[ { \frac { \pi } { 2 } } , + \infty \right[$ donc localement intégrable su $\textstyle { \bigl [ } { \frac { \pi } { 2 } } , + \infty { \bigl [ } .$ Posons 

$$
u: t \in [ \frac {\pi}{2}, + \infty [ \longmapsto 1 / t \quad \text { et } \quad v ^ {\prime}: t \in [ \frac {\pi}{2}, + \infty [ \longmapsto \sin (t).
$$

On a 

$$
u ^ {\prime}: t \in [ \frac {\pi}{2}, + \infty [ \longmapsto - 1 / t ^ {2} \quad \text { et } \quad v: t \in [ \frac {\pi}{2}, + \infty [ \longmapsto \cos (t).
$$

Les applications u et V sont de classe $\mathcal { C } ^ { 1 }$ sur $\scriptstyle \left[ { \frac { \pi } { 2 } } , + \infty \right[$ et 

$$
\lim _ {t \to \frac {\pi}{2}} u (t) v (t) = \lim _ {t \to \frac {\pi}{2}} \frac {\cos (t)}{t} = 0 \quad \text { et } \quad \lim _ {t \to + \infty} u (t) v (t) = \lim _ {t \to + \infty} \frac {\cos (t)}{t} = 0.
$$

D 'après la proposition 1 9 . 3 , l 'intégrale généralisée $\displaystyle { \int _ { \frac { \pi } { 2 } } ^ { + \infty } }$ sin $( t ) / t$ dt converge si et seulement si l 'intégrale généralisée $\begin{array} { r } { \int _ { \frac { \pi } { 2 } } ^ { + \infty } \cos ( t ) / t ^ { 2 } } \end{array}$ dt converge et on a dans ce cas 

$$
\int_ {\frac {\pi}{2}} ^ {+ \infty} \frac {\sin (t)}{t} \mathrm{d} t = \int_ {\frac {\pi}{2}} ^ {+ \infty} \frac {\cos (t)}{t ^ {2}} \mathrm{d} t.
$$

Nous établirons page 990 que l'intégrale généralisée $\int _ { \frac { \pi } { 2 } } ^ { + \infty } \frac { \cos ( t ) } { t ^ { 2 } }$ dt converge. 

## 19.2.3 Exemples de référence

Les exemples qui suivent sont très importants car ils permettront , par comparaison, d'établir des règles de convergence pour les intégrales généralisées. Dans cette section o: et $\beta$ désignent deux réels. 

<table><tr><td colspan="3">Intégrales généralisées de Riemann(8)</td></tr><tr><td rowspan="2">1<eq>\int_{0}^{1} \frac{1}{t^{\alpha}} \mathrm{~d}t</eq></td><td>converge</td><td>si <eq>\alpha &lt; 1</eq></td></tr><tr><td>diverge</td><td>si <eq>\alpha \geqslant 1</eq></td></tr><tr><td rowspan="2">2<eq>\int_{1}^{+\infty} \frac{1}{t^{\alpha}} \mathrm{~d}t</eq></td><td>converge</td><td>si <eq>\alpha &gt; 1</eq></td></tr><tr><td>diverge</td><td>si <eq>\alpha \leqslant 1</eq></td></tr></table>

Justifions ces afirmations en ayant recours à la définition 19.2. Pour tout réel a la fonction $f _ { \alpha } : x \mapsto 1 / x ^ { \alpha }$ est continue sur $\textstyle | 0 , + \infty |$ et par conséquent localement intégrable sur $\mathrm { l } 0 , + \infty [ $ Pour tout $x \in ] 0 , 1 [ ,$ la quantité 

$$
F _ {\alpha} (x) = \int_ {x} ^ {1} \frac {1}{t ^ {\alpha}} \mathrm{d} t = \left\{ \begin{array}{l l} \frac {1}{1 - \alpha} \big (1 - x ^ {1 - \alpha} \big) & \mathrm{si} \alpha \neq 1 \\ - \ln (x) & \mathrm{si} \alpha = 1 \end{array} \right.
$$

admet une limite lorsque x tend vers 0 si et seulement si $\alpha < 1$ . Par ailleurs, pour tout $x \in ] 1 , + \infty [$ , la quantité 

$$
F _ {\alpha} (x) = \int_ {1} ^ {x} \frac {1}{t ^ {\alpha}} \mathrm{d} t = \left\{ \begin{array}{l l} \frac {1}{1 - \alpha} \big (x ^ {1 - \alpha} - 1 \big) & \text {si} \alpha \neq 1 \\ \ln (x) & \text {si} \alpha = 1 \end{array} \right.
$$

admet une limite lorsque x tend vers +o si et seulement s $\alpha > 1$ 

O n notera que quelle que soit l a valeur du réel a , l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \frac { 1 } { t ^ { \alpha } }$ dt diverge. 

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {\alpha t} \mathrm{d} t
$$

La convergence de l'intégrale $\begin{array} { r } { \int _ { 0 } ^ { 1 } \ln ( x ) } \end{array}$ dx a été établie à l'exercice 1 . Justifions la seconde afirmation en ayant recours à la définition 19.2. L'application $x \in [ 0 , + \infty [ \mapsto \mathrm { e } ^ { \alpha x }$ est continue et par conséquent localement intégrable sur $[ 0 , + \infty [$ . De plus , pour tout $x \in \mathbb { R } _ { + } ^ { * }$ , la quantité 

$$
F (x) = \int_ {0} ^ {x} \mathrm{e} ^ {\alpha t} \mathrm{d} t = \left\{ \begin{array}{l l} x & \mathrm{si} \alpha = 0 \\ \frac {1}{\alpha} (\mathrm{e} ^ {\alpha x} - 1) & \mathrm{si} \alpha \neq 0 \end{array} \right.
$$

a une limite quand x tend vers +o si et seulement si $\alpha < 0$ 
⑤ Pour $a \in ]1, +\infty[$ fixé, l'intégrale généralisée
 [ \int_{a}^{+\infty} \frac{1}{t(\ln(t))^{\alpha}} \, dt ]  converge si $\alpha > 1$ diverge si $\alpha \leqslant 1$ ⑥ Pour $a \in ]0, 1[$ fixé, l'intégrale généralisée
 [ \int_{0}^{a} \frac{1}{t |\ln(t)|^{\alpha}} \, dt ]  converge si $\alpha > 1$ diverge si $\alpha \leqslant 1$ 

Justifions ces afirmations en ayant recours à la formule du changement de variable pour une intégrale généralisée (proposition 18.1). L'application $\phi : x \in \left] \ln ( a ) , + \infty \right[ \mapsto \mathrm { ~ e ~ } ^ { x } \in \left] a , + \infty \right[$ est de classe $\mathcal { C } ^ { 1 }$ et constitue une bijection. De plus, l'application $f ~ : ~ x ~ \in ~ [ a , + \infty [ \mapsto ~ \frac { 1 } { x ( \ln ( x ) ) ^ { \alpha } }$ est continue et $f ( \phi ( x ) ) \phi ^ { \prime } ( x ) = ( \ln ( \mathrm { e } ^ { x } ) ) ^ { \alpha } = x ^ { \alpha }$ . D 'après la formule du changement de variable, les intégrales généralisées 

$$
\int_ {a} ^ {+ \infty} \frac {1}{t (\ln (t)) ^ {\alpha}} \mathrm{d} t \quad \text {et} \quad \int_ {\ln (a)} ^ {+ \infty} \frac {1}{x ^ {\alpha}} \mathrm{d} x
$$

sont de même nature. On a établi que l'intégrale généralisée de Riemann $\scriptstyle \int _ { \ln ( a ) } ^ { + \infty } { \frac { 1 } { x ^ { \alpha } } }$ dx converge si et seulement si $\alpha > 1$ ce qui démontre le premier résultat. De manière très similaire, le changement de variable défini par l'application $\phi : x \in ] - \infty , \ln ( a ) [ \mapsto \mathrm { e } ^ { x } \in ] a , 0 [$ permet d'établir que l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { a } \frac { 1 } { x | \ln ( x ) | ^ { \alpha } } } \end{array}$ dx converge si et seulement si $\alpha > 1$ 

D 'une manière plus générale, on a le résultat suivant. 

Intégrales généralisées de Bertrand
⑦ Pour $a \in]1, +\infty[$ fixé, l'intégrale généralisée $\int_{a}^{+\infty} \frac{1}{x^{\beta}(\ln(x))^{\alpha}}$ dx converge dans les deux cas suivants $\left\{\begin{array}{ll}\beta>1,&\alpha\in\mathbb{R}\\ \beta=1,&\alpha>1\end{array}\right.$ et diverge dans les autres cas.
⑧ Pour $a \in]0, 1[$ fixé, l'intégrale généralisée $\int_{0}^{a} \frac{1}{x^{\beta}|\ln(x)|^{\alpha}}$ dx converge dans les deux cas suivants $\left\{\begin{array}{ll}\beta<1,&\alpha\in\mathbb{R}\\ \beta=1,&\alpha>1\end{array}\right.$ et diverge dans les autres cas. 

Dans le cas où $\beta = 1$ on retrouve les exemples 5 et 6. L'étude de la nature de ces intégrales généralisées dans le cas où $\beta \neq 1$ sera abordée page 986 

## 19.3 Critères de convergence

## 19.3.1 Remarques préliminaires

Soient $( a , b , c ) \in \overline { { \mathbb { R } } } ^ { 3 }$ avec $a < c < b$ et $f$ une fonction localement intégrable sur l 'intervalle $| a , b [$ . D 'après les définitions 19.2 et 19.3, l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si l'application 

$$
F: x \in ] a, b [ \longmapsto \int_ {c} ^ {x} f (t) \mathrm{d} t
$$

possède une limite à droite en a et possède une limite à gauche en b. L'étude de la nature d'une intégrale généralisée se ramène donc à l'étude de l 'existence de limites pour l'application $F$ qui est une primitive de $f$ sur $| a , b [$ . Toutefois , le calcul de primitives n'étant pas toujours facile ou même possible, il est intéressant de disposer de critères permettant de déterminer la nature d'une intégrale généralisée sans avoir recours à un calcul de primitive. Nous allons présenter dans cette partie quelques critères . 

Pour simplifier la présentation des critères , nous allons considérer une intégrale généralisée de la forme $\textstyle \int _ { a } ^ { b } f ( t )$ dt où $f$ est localement intégrable sur $[ a , b ]$ avec $a \in \mathbb { R }$ et $b \in \mathbb { R } \cup \{ + \infty \}$ . Cette hypothèse n 'est nullement restrictive car si $f$ est localement intégrable sur $\textstyle | a , b |$ avec $a \in \mathbb { R } \cup \{ - \infty \}$ , on se ramène à la situation considérée par le changement de variable $x = - t$ . Si f est localement intégrable sur $| a , b |$ avec $a , b \in { \check { \mathbb { R } } } .$ , on se ramène à la situation considérée en étudiant la convergence des deux intégrales $\textstyle \int _ { a } ^ { c } f ( t )$ dt et $\textstyle \int _ { c } ^ { b } f ( t )$ dt où $c \in \left| a , b \right|$ 

PROPOSITION 19.4 Soient f et g deux applications localement intégrables sur [a, b[. Pour tout $( \lambda , \mu ) \in \mathbb { R } ^ { 2 }$ , si les deux intégrales généralisées $\textstyle \int _ { a } ^ { b } { \bar { f } } ( t )$ dt et $\textstyle \int _ { a } ^ { b } g ( t )$ dt convergent alors l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } { \bigl ( } \lambda f ( t ) + { \bar { \mu } } g ( t ) { \bigr ) }$ dt converge. 

Démonstration Comme f et g sont deux applications localement intégrables sur $[ a , b ]$ et que l'ensemble des applications localement intégrables sur un intervalle donné possède une structure d'espace vectoriel, pour tout $( \lambda , \mu ) \in \mathbb { R } ^ { 2 }$ l'application $\lambda f + \mu g$ est localement intégrable sur $[ a , b [$ . Considérons l'applica tion $F : x \in [ a , b [ \mapsto \textstyle \int _ { a } ^ { x } \left( \lambda f ( t ) + \mu g ( t ) \right)$ dt ; d'après la définition 19.2, l 'intégrale généralisée $\begin{array} { r } { \int _ { a } ^ { b } \big ( \lambda f ( t ) + \mu g ( t ) \big ) } \end{array}$ dt converge si et seulement si $F$ a une limite à $x \in [ a , b [$ , on a $F ( x ) = \lambda F _ { 1 } ( x ) + \mu F _ { 2 } ( x )$ où 

$$
F _ {1}: x \in [ a, b [ \longmapsto \int_ {a} ^ {x} f (t) \mathrm{d} t \quad \text {et} \quad F _ {2}: x \in [ a, b [ \longmapsto \int_ {a} ^ {x} g (t) \mathrm{d} t.
$$

Comme par hypothèse, les deux intégrales généralisées $\textstyle \int _ { a } ^ { b } f ( t )$ dt et $\textstyle \int _ { a } ^ { b } g ( t )$ dt convergent, d'après la définition 19.2, les fonctions $F _ { 1 }$ et $F _ { 2 }$ ont une limite à gauche en b. Cela permet d'afirmer, voir la proposition 1 3 . 1 2 , page 608, que $F$ a également une limite en b. D 

On sera attentif au fait que l'application $h = \lambda f + \mu g$ peut avoir une intégrale généralisée convergente sur $[ a , b ]$ sans que les applications $f$ et $g$ aient des intégrales généralisées convergentes sur $[ a , b [$ 

Afin d'illustrer la mise en garde, considérons la fonction $h : x \mapsto { \frac { 2 } { 1 - x ^ { 2 } } }$ . Il s'agit d'une fonction rationnelle dont la décomposition en éléments simples est 

$$
\frac {2}{1 - X ^ {2}} = \frac {1}{1 + X} + \frac {1}{1 - X}.
$$

On en déduit que pour tout $x \in ] 2 , + \infty [$ 4 

$$
\begin{array}{l} H (x) = \int_ {2} ^ {x} h (t) \mathrm{d} t = \int_ {2} ^ {x} \frac {1}{1 + t} \mathrm{d} t - \int_ {2} ^ {x} \frac {1}{t - 1} \mathrm{d} t \\ \qquad = \Big [ \ln (1 + t) \Big ] _ {2} ^ {x} - \Big [ \ln (t - 1) \Big ] _ {2} ^ {x} = - \ln (3) + \ln \Big (\frac {x - 1}{x + 1} \Big). \end{array}
$$

On a 

$$
\lim _ {x \rightarrow + \infty} \ln \left(\frac {x - 1}{x + 1}\right) = \lim _ {x \rightarrow + \infty} \ln \left(\frac {1 - 1 / x}{1 + 1 / x}\right) = 0
$$

et par conséquent $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } H ( x ) = - \ln ( 3 ) } \end{array}$ . D'après la définition 19.2, on peut afirmer que l'intégrale généralisée $\int _ { 2 } ^ { + \infty } { \frac { 2 } { 1 - t ^ { 2 } } }$ dt converge et vaut $- \ln ( 3 )$ . La décomposition en éléments simples indique aussi que $h = f + g$ où 

$$
f: x \in [ 2, + \infty [ \longmapsto \frac {1}{1 + x} \quad \text {et} \quad g: x \in [ 2, + \infty [ \longmapsto \frac {1}{1 - x}
$$

mais les deux intégrales généralisées $\textstyle \int _ { 2 } ^ { + \infty } { \frac { 1 } { 1 + t } }$ dt et $\int _ { 2 } ^ { + \infty } { \frac { 1 } { 1 - t } }$ dt divergent. Dans la situation considérée ici, il est donc faux d'écrire 

$$
\int_ {2} ^ {+ \infty} (f (t) + g (t)) \mathrm{d} t = \int_ {2} ^ {+ \infty} f (t) \mathrm{d} t + \int_ {2} ^ {+ \infty} g (t) \mathrm{d} t.
$$

## 19.3.2 Critère de Cauchy

Conformément aux considérations de la page 978 , on considère uniquement le cas d'applications localement intégrables sur $[ a , b ]$ où $a \in \mathbb { R }$ et $b \in \mathbb { R } \cup \{ + \infty \}$ avec $a < b$ 

PROPOSITION 19.5 Soit f une application localement intégrable sur $[ a , b [ .$ L 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si pour toute suite $( x _ { n } ) _ { n }$ de réels appartenant $\dot { a } \ [ a , b [$ et convergeant vers $b ,$ la suite de terme général $\textstyle F ( x _ { n } ) = { \bar { \int _ { a } ^ { x _ { n } } } } f ( t )$ dt converge. 

Démonstration D'après la définition 19.2, l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si l'application $\begin{array} { r } { F : x \in [ a , b [ \mapsto \int _ { a } ^ { x } f ( t ) } \end{array}$ dt admet une limite à gauche en b. D"après la proposition 13 . 1 1 , page 604, l'application $F$ admet une limite à gauche en b si et seulement si, pour toute suite $( x _ { n } ) _ { n }$ de réels appartenant à l'intervalle $[ a , b [$ et convergeant vers $b ,$ la suite de terme général $F ( x _ { n } )$ converge. La propriété énoncée découle de ces deux équivalences. D 

Remarque Compte tenu de la dificulté pratique de vérifier que pour toute suite $( x _ { n } ) _ { n }$ convergeant vers $b ,$ la suite de terme général $\begin{array} { r } { F ( x _ { n } ) ^ { { } } = { \int _ { a } ^ { x _ { n } } f ( t ) } } \end{array}$ dt converge, le résultat de la proposition 1 9 . 5 est surtout utilisé sous la forme de sa négation. Si on dispose d'une suite $( x _ { n } ) _ { n }$ de $[ a , b ]$ convergeant vers $b$ et telle que la suite de terme général $F ( x _ { n } )$ diverge alors on peut en conclure que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt diverge. 

Exemple Vérifions que l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { + \infty } | \sin ( t ) | / t } \end{array}$ dt diverge. $\mathrm { L } \mathrm { a p - }$ plication $f : x \in ] 0 , + \infty [ \mapsto | \sin ( x ) | / x$ est continue et admet la valeur 1 pour limite à droite en O. Elle est donc prolongeable par continuité à l'intervalle $[ 0 , + \infty [$ et par conséquent $f$ est localement intégrable sur $[ 0 , + \infty [$ . Considérons la suite $( x _ { n } ) _ { n }$ de terme général $x _ { n } = n \pi$ qui tend vers +o. Pour tout $n \in \mathbb { N } ^ { * }$ , on a 

$$
\begin{array}{l} F (x _ {n}) = \int_ {0} ^ {n \pi} \frac {| \sin (t) |}{t} \mathrm{d} t = \sum_ {k = 1} ^ {n} \int_ {(k - 1) \pi} ^ {k \pi} \frac {| \sin (t) |}{t} \mathrm{d} t \geqslant \sum_ {k = 1} ^ {n} \frac {1}{k \pi} \int_ {(k - 1) \pi} ^ {k \pi} | \sin (t) | \mathrm{d} t \\ = \sum_ {k = 1} ^ {n} \frac {1}{k \pi} \int_ {0} ^ {\pi} \sin (t) \mathrm{d} t = \frac {2}{\pi} \sum_ {k = 1} ^ {n} \frac {1}{k} = \frac {2}{\pi} S _ {n} \end{array}
$$

où $( S _ { n } ) _ { n }$ est la suite de terme général $\scriptstyle \sum _ { k = 1 } ^ { n } { \frac { 1 } { k } }$ Nous avons établi page 199 que la suite $( S _ { n } ) _ { n }$ diverge. La proposition 19.5 permet de conclure que l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { + \infty } | \sin ( t ) | / t } \end{array}$ dt est divergente. 

Le résultat suivant est appelé « critère de Cauchy ». Peu pratique à utiliser pour établir la nature d'une intégrale généralisée, il se révèle néanmoins très utile pour établir d'autres critères plus simples, eux, à manipuler. 

THÉORÈME 19.1 (Critère de Cauchy)
Soit f une application localement intégrable sur [a, b[. L'intégrale généralisée $\int_{a}^{b}f(t)$ dt converge, si et seulement si, $\forall\varepsilon\in\mathbb{R}_{+}^{*}\quad\exists X\in\mathbb{R}\quad\forall(u,v)\in[a,b]^{2}\quad\left(X<x<v\implies\left|\int_{u}^{v}f(t)\mathrm{d}t\right|<\varepsilon\right).$ 

Démonstration D'après la définition 19.2, l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si l'application $F : x \in [ a , b [ \mapsto \int _ { a } ^ { x } f ( t )$ dt admet une limite en $b ,$ ' t ' d<sup>.</sup> '1<sup>0</sup>l ,.1 . , c es -a- 1re s 1 existe un ree 1 I te 1 que 

$$
\forall \widetilde {\varepsilon} \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in [ a, b [ \quad (| x - b | <   \eta \Longrightarrow | F (x) - I | \leqslant \widetilde {\varepsilon}).\tag{3}
$$

['.: Supposons que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge et établissons le critère de Cauchy. Étant donné un réel strictement positif $\varepsilon ,$ d'après la relation (3) , ( ) on a 

$$
\exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in [ a, b [ \quad (| x - b | <   \eta \Longrightarrow | F (x) - I | <   \frac {1}{2} \varepsilon).\tag{4}
$$

Soit $( u , v ) \in [ a , b [ ^ { 2 }$ avec $u < v$ tel que $\vert u - b \vert < \eta$ et $\left| v - b \right| < \eta$ · En utilisant la relation de Chasles et l'inégalité triangulaire, on obtient 

$$
\begin{array}{c} \left| \int_ {u} ^ {v} f (t) \mathrm{d} t \right| = \left| - \int_ {a} ^ {u} f (t) \mathrm{d} t + \int_ {a} ^ {v} f (t) \mathrm{d} t \right| = | F (v) - F (u) | \\ \leqslant | F (u) - I | + | F (v) - I |. \end{array}
$$

On en déduit, d'après la relation (4) que $\begin{array} { r } { \left| \int _ { u } ^ { v } f ( t ) ~ \mathrm { d } t \right| < \varepsilon } \end{array}$ . Notons $X = b - \eta$ ; si $( u , v ) \in [ a , b [ ^ { 2 }$ vérifie $X < u < v$ alors on $\mathrm { ~ a ~ } | u - b | < \eta$ et $| \boldsymbol { v } - \boldsymbol { b } | < \eta$ · Cela permet de conclure que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \exists X \in \mathbb {R} \forall (u, v) \in [ a, b ] ^ {2} \left(X <   u <   v \implies \left| \int_ {u} ^ {v} f (t) \mathrm{d} t \right| <   \varepsilon\right).\tag{5}
$$

['.:Réciproquement, supposons que la relation (5) est vraie et montrons que dans ce cas l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge. D'après la proposition 1 9 . 5 , pour montrer que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ d t converge, i l faut e t i l sufit de montrer que pour toute suite $( x _ { n } ) _ { n }$ d'éléments de [a, b[ convergeant vers $b ,$ la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = F ( x _ { n } )$ converge. Pour montrer que la suite $( u _ { n } ) _ { n }$ converge, nous allons montrer qu'il s'agit d'une suite de Cauchy<sup>'12l</sup> . Soit $( x _ { n } ) _ { n }$ une suite de réels appartenant à l'intervalle $[ a , b ]$ et qui converge vers b et soit E: un réel strictement positif fixé. Par hypothèse, voir la relation (5) , il existe un réel X tel que 

$$
\forall (u, v) \in [ a, b ] ^ {2} \quad \left(X <   u <   v \implies \left| \int_ {u} ^ {v} f (t) \mathrm{d} t \right| <   \varepsilon\right).\tag{6}
$$

Considérons le réel strictement positif $\mu = b - X$ . Puisque<sup>'</sup>13l la suite $( x _ { n } ) _ { n }$ converge vers b, 

$$
\exists N \in \mathbb {N} \quad \forall n \in \mathbb {N} \quad (n \geqslant N \implies | x _ {n} - b | <   \mu)  .
$$

Pour $( m , n ) \in \mathbb { N } ^ { 2 }$ avec $n \geqslant N$ et $m \geqslant N$ , cette assertion indique que l'on a $X = b - \mu \leqslant x _ { n } \leqslant b$ et $X = b - \mu \leqslant x _ { m } \leqslant b$ . D'après la relation (6) , on en déduit que si $x _ { m } \neq x _ { n }$ alors 

$$
\left| F (x _ {n}) - F (x _ {m}) \right| = \left| \int_ {x _ {n}} ^ {x _ {m}} f (t) \mathrm{d} t \right| <   \varepsilon .
$$

Dans le cas où $x _ { n } = x _ { m }$ on $\mathrm { ~ a ~ } | F ( x _ { n } ) - F ( x _ { m } ) | = 0 < \varepsilon .$ . On a donc montré que pour tout réel strictement positif E, il existe un entier N tel que 

$$
\forall (m, n) \in \mathbb {N} ^ {2} \quad \big ((m \geqslant N \text {   et   } n \geqslant N) \implies | F (x _ {n}) - F (x _ {m}) | <   \varepsilon \big).
$$

Cela établit que la suite $( u _ { n } ) _ { n }$ de terme général $u _ { n } = F ( x _ { n } )$ est une suite de C h <sup>(12)</sup> L <sup>.</sup> auc y . a smte $( u _ { n } ) _ { n }$ démonstration. O 

## 19.3.3 Critères de convergence pour les fonctions positives

## Remarques préliminaires

Dans un souci de simplicité nous énonçons les critères de convergence pour critères pourraient être énoncés pour des fonctions négatives puisque l'inté- grale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } - f ( t )$ dt converge. La condition importante pour utiliser les critères que nous allons présenter, est que la fonction soit de signe constant sur l'intervalle d'intégration. Il sufit en fait que la fonction considérée soit de signe constant dans un voisinage à gauche de b. En efet, dans ce cas il existe $c \in [ a , b ]$ tel que f est de signe constant sur l'intervalle $[ c , b ]$ et d'après la relation de Chasles 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = \int_ {a} ^ {c} f (t) \mathrm{d} t + \int_ {c} ^ {b} f (t) \mathrm{d} t;
$$

la première intégrale du second membre est une intégrale de Riemann sur un intervalle fermé borné ; la seconde intégrale correspond à une intégrale généralisée pour une fonction de signe constant. L'intégrale généralisée $\textstyle { \bar { \int _ { a } ^ { b } } } f ( t )$ dt est donc de la même nature que l'intégrale généralisée $\textstyle \int _ { c } ^ { b } f ( t )$ dt. 

## Un critère technique

PROPOSITION 19.6 Soit f une application localement intégrable sur $[ a , b [ \dot { a }$ valeurs positives. L 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si il existe $M \in \mathbb { R } _ { + } ^ { * }$ tel que pour tout $x \in [ a , b [$ on ait $\textstyle \int _ { a } ^ { x } f ( t ) \ d t \leqslant M$ 

Démonstration D'après la définition 19.2, l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si l'application $\begin{array} { r } { F : x \in [ a , b [ \mapsto \int _ { a } ^ { x } f ( t ) } \end{array}$ dt a une limite à gauche en $b .$ Comme f est par hypothèse une fonction positive, l'application $F$ est une application croissante <rnJ car pour tout (16) $( x _ { 1 } , x _ { 2 } ) \in [ a , b [ ^ { 2 }$ , si $x _ { 1 } \leqslant x _ { 2 }$ 1 a ors ( ) 

$$
F (x _ {2}) - F (x _ {1}) = \int_ {x _ {1}} ^ {x _ {2}} f (t) \mathrm{d} t \geqslant 0
$$

et par conséquent $F ( x _ { 1 } ) \leqslant F ( x _ { 2 } )$ . Cela implique que lorsque x tend vers $b ,$ ou bien $F ( x )$ tend vers un réel, ou bien $F ( x )$ tend vers +o. La seconde possibilité est à exclure dans la mesure où par hypothèse l'application $F$ est majorée sur $[ a , b [$ . Pour l'application $F ,$ la propriété d'être majorée est donc équivalente à la propriété d'avoir une limite en b. On peut donc déduire de ces considérations que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge si et seulement si $F$ est majorée sur $[ a , b ]$ d . 1 , autrement it s1 et seu ement s1 , ( 8) 

$$
\exists M \in \mathbb {R} _ {+} ^ {*} \quad \forall x \in [ a, b [ \qquad \int_ {a} ^ {x} f (t) \mathrm{d} t \leqslant M.
$$

La proposition est démontrée. 

## Le principe de comparaison et ses corollaires

Le théorème suivant donne le principe de base de tous les critères pratiques d'étude de la convergence. On compare la fonction dont on étudie la nature de l'intégrale généralisée à une autre fonction dont on connaît la nature de ! 'intégrale généralisée. 

THÉORÈME 19.2 (Principe de comparaison)
Soient f et g deux applications localement intégrables sur [a, b[, positives et telles que $f \leqslant g$ .
✗ Si l'intégrale $\int_{a}^{b} g(t)$ dt converge alors l'intégrale $\int_{a}^{b} f(t)$ dt converge.
✗ Si l'intégrale $\int_{a}^{b} f(t)$ dt diverge alors l'intégrale $\int_{a}^{b} g(t)$ dt diverge. 

Démonstration Soient $F$ et $G$ les applications définies sur $[ a , b ]$ par 

$$
F (x) = \int_ {a} ^ {x} f (t) \mathrm{d} t \quad \text { et } \quad G (x) = \int_ {a} ^ {x} g (t) \mathrm{d} t.
$$

Comme par hypothèse, pour tout $t \in [ a , b [$ on $\textbf { a } f ( t ) \ \leqslant \ g ( t )$ , il en résulte que l $F \leqslant G .$ . D'après la proposition 19.6, si l'intégrale $\textstyle \int _ { a } ^ { b } g ( t )$ dt converge alors $G$ est majorée sur $[ a , b [ .$ . Comme $F \leqslant G$ , l'application $F$ est elle aussi majorée sur [a, b[. D'après la proposition 1 9 . 6 , cela implique que l'intégrale $\textstyle \int _ { a } ^ { b } g ( t )$ dt converge. La première assertion de la proposition est donc démontrée. La seconde assertion qui est la contraposée de la première a la même valeur de vérité. D 

Remarque La nature de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt dépend du compor tement de f au voisinage de b. Il sufit d'avoir $f \leqslant g$ sur un voisinage à gauche de $b ,$ et pas nécessairement sur tout l'intervalle $[ a , b [$ , pour pouvoir utiliser le théorème 1 9 . 2 . En efet, s'il existe $c \in [ a , b ]$ tel que $f \leqslant g$ sur l'intervalle $[ c , b [$ alors, d'après la relation de Chasles, 

$$
\int_ {a} ^ {b} f (t) \mathrm{d} t = \int_ {a} ^ {c} f (t) \mathrm{d} t + \int_ {c} ^ {b} f (t) \mathrm{d} t;
$$

sous l'hypothèse que $f$ est localement intégrable sur $[ a , b [ ,$ , la première intégrale du second membre est une intégrale de Riemann sur un intervalle fermé borné ; la seconde intégrale correspond à une intégrale généralisée pour laquelle les hypothèses du théorème 19.2 sont satisfaites. L'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt est de la même nature que l'intégrale généralisée $\textstyle \int _ { c } ^ { b } f ( t ) \ d t .$ 

## Exemples

1 . Intéressons-nous à l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt. Pour tout $t \in [ 1 , + \infty [$ 2 on a $t ^ { 2 } \geqslant t$ et la fonction exponentielle étant croissante sur JR, on en déduit que pour tout $t \in [ 1 , + \infty [$ , on a $\mathrm { e } ^ { - t ^ { 2 } } \leqslant \mathrm { e } ^ { - t }$ . Soient $f : x \in [ 1 , \dot { + } \infty [ \mapsto \mathrm { e } ^ { - x ^ { 2 } }$ et $g : x \in [ 1 , + \infty [ \mapsto \mathsf { e } ^ { - x }$ ces deux applications sont continues donc localement Riemann intégrables sur $[ 1 , + \infty [$ . Elles sont positives et on a $f \leqslant g$ . Pour tout $x \in ] 1 , + \infty [$ 1 

$$
G (x) = \int_ {1} ^ {x} \mathrm{e} ^ {- t} \mathrm{d} t = \frac {1}{e} - \frac {1}{\mathrm{e} ^ {x}}
$$

tend vers $\mathrm { e } ^ { - 1 }$ quand x tend vers +o. D'après la définition 19.2, on en déduit que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } g ( t )$ dt converge. D'après le théorème 1 9 . 2 , l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt converge également. Comme d'après la relation de Chasles, on a 

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t = \int_ {0} ^ {1} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t + \int_ {1} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t
$$

et que l'intégrale $\textstyle \int _ { 0 } ^ { 1 } \mathrm { e } ^ { - t ^ { 2 } }$ dt est une intégrale de Riemann, l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt est de la même nature que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt. On en conclut que l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt converge. 

2 . Intéressons-nous à la nature de l'intégrale généralisée $\textstyle \int _ { 0 } ^ { \frac { \pi } { 2 } } 1 / \sin ( t )$ dt. L'application $f : x \in ] 0 , { \frac { \pi } { 2 } } ] \mapsto 1 / \sin ( x )$ est positive et continue donc localement Riemann intégrable. Pour tout $t \in ] 0 , { \frac { \pi } { 2 } } ]$ on a $0 < \sin ( t ) \leqslant t$ et par conséquent $f ( t ) \geqslant 1 / t$ . Comme l'intégrale généralisée de Riemann $\textstyle \int _ { 0 } ^ { \frac { \pi } { 2 } } 1 / t$ dt est divergente, le théorème 1 9.2 indique que l 'intégrale généralisée $\textstyle \int _ { 0 } ^ { \frac { \pi } { 2 } } 1 /$ sin(t) dt diverge. 

PROPOSITION 19. 7 Soient f et g deux applications définies sur $[ a , b [ { \mathrm { ~ } } _ { i }$ , à valeurs positives, localement intégrables sur $[ a , b [$ , telles que la fonction $f / g$ admette le réel e pour limite à gauche en b . 

X Si $\ell \neq 0$ alors les intégrales généralisées $\textstyle \int _ { a } ^ { b } f ( t )$ d t e t $\textstyle \int _ { a } ^ { b } g ( t )$ d t sont toutes les deux convergentes ou toutes les deux divergentes. 

${ \pmb x } S i \ell = 0$ alors la convergence de l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt implique la convergence de l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt . 

Démonstration Puisque les fonctions f e t g sont positives sur $[ a , b [ ,$ on a nécessairement $\ell \in \mathbb { R } ^ { + }$ 

Ç'.: Supposons que $f / g$ admette le réel e pour limite à gauche en b, c'est-à-dire ( 20) supposons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall t \in [ a, b [ \quad \left(b - t \leqslant \eta \right. \Longrightarrow \left| \frac {f (t)}{g (t)} - \ell \right| \leqslant \varepsilon).
$$

En prenant $\begin{array} { r } { \varepsilon = \frac { 1 } { 2 } \ell } \end{array}$ dans cette assertion, on établit l'existence d 'un réel strictement positif $\eta$ tel que pour tout $t \in [ a , b [ \cap [ b - \eta , b ]$ , on ait 

$$
\left| \frac {f (t)}{g (t)} - \ell \right| \leqslant \frac {\ell}{2}.
$$

Cela implique que pour t appartenant à l'intervalle ] $\operatorname* { m i n } ( a , b - \eta )$ , b[ on a 

$$
\frac {1}{2} \ell g (t) \leqslant f (t) \leqslant \frac {3}{2} \ell g (t).
$$

D'après le principe de comparaison <sup>< 1></sup>, on déduit de cet encadrement que si 2 l'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt converge alors l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge aussi. On en déduit également que si l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt diverge alors l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt diverge aussi . 

Ç'.: Supposons que $f / g$ admette 0 pour limite à gauche en b, c'est-à-dire, supposons que 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists \eta \in \mathbb {R} _ {+} ^ {*} \quad \forall t \in [ a, b [ \quad (b - t \leqslant \eta \Longrightarrow \left| \frac {f (t)}{g (t)} \right| \leqslant \varepsilon).
$$

En prenant $\varepsilon = 1$ dans l'assertion précédente, on établit l'existence d'un réel strictement positif 17 tel que pour tout $t \in [ a , b [ \cap [ b - \eta , b ]$ on ait $| f ( t ) / g ( t ) | \leqslant 1$ Cela implique que pour $t \in \left] \operatorname* { m i n } ( a , b - \eta ) \right.$ , b[ on a 

$$
0 \leqslant f (t) \leqslant g (t).
$$

D 'après le principe de comparaison, on en déduit que si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt converge alors l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge aussi. O 

## Remarques

l. Les assertions la proposition 19.7 peuvent être reformulées de la manière suivante : 

<sub>-</sub> si $f = \mathcal { O } _ { b } ( g )$ alors les intégrales généralisées $\textstyle \int _ { a } ^ { b } f ( t )$ dt et $\textstyle \int _ { a } ^ { b } g ( t )$ dt sont de même nature ; 

<sub>-</sub> si $f = \mathcal { O } _ { b } ( g )$ alors la convergence de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt implique la convergence de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt. 

2. En prenant la contraposée de la deuxième assertion de la proposition 19. 7, on obtient le résultat suivant : si $\ell = 0$ alors la divergence de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt implique la divergence de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt. 

Exemples Intéressons-nous aux intégrales de Bertrand, voir page 977. 

l. Soient $\alpha , \beta$ deux réels avec $\beta > 1$ et f l'application définie sur $[ a , + \infty [$ (où $a > 1 )$ par 

$$
f (t) = \frac {1}{t ^ {\beta} (\ln (t)) ^ {\alpha}}.
$$

L'application $f$ est à valeurs positives. Puisque $\beta > 1$ , il existe $\mu \in \mathbb { R } _ { + } ^ { * }$ tel que $\beta = 1 + 2 \mu$ . Considérons la fonction g définie sur $[ a , + \infty [$ par $g ( t ) = 1 / t ^ { 1 + \mu }$ L'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } g ( t )$ dt est une intégrale généralisée de Riemann 

$$
\frac {f (t)}{g (t)} = \frac {t ^ {1 + \mu}}{t ^ {\beta} (\ln (t)) ^ {\alpha}} = \frac {t ^ {1 + \mu}}{t ^ {1 + 2 \mu} (\ln (t)) ^ {\alpha}} = \frac {1}{t ^ {\mu} (\ln (t)) ^ {\alpha}}.
$$

On en déduit<sup><23></sup> que $\begin{array} { r } { \operatorname* { l i m } _ { t  + \infty } f ( t ) / g ( t ) = 0 } \end{array}$ et par conséquent d'après la proposition 19.7, l 'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt converge si $\beta > 1$ , quel que soit $\alpha \in \mathbb { R }$ 

2 . Soient a et $\beta$ deux réels avec $\beta < 1$ et f l'application définie sur $] 0 , a ]$ (où $a \in ] 0 , 1 [ )$ par 

$$
f (t) = \frac {1}{t ^ {\beta} | \ln (t) | ^ {\alpha}}.
$$

L'application f est à valeurs positives. Puisque $\beta < 1$ , il existe $\mu \in \mathbb { R } _ { + } ^ { * }$ tel que $\beta = 1 - 2 \mu$ . Considérons la fonction g définie sur $| 0 , a |$ par $g ( t ) = 1 / t ^ { 1 - \mu }$ L'intégrale généralisée $\textstyle \int _ { 0 } ^ { a } g ( t )$ dt converge et on a 

$$
\frac {f (t)}{g (t)} = \frac {t ^ {1 - \mu}}{t ^ {\beta} | \ln (t) | ^ {\alpha}} = \frac {t ^ {1 - \mu}}{t ^ {1 - 2 \mu} | \ln (t) | ^ {\alpha}} = \frac {t ^ {\mu}}{| \ln (t) | ^ {\alpha}}.
$$

On en déduit que lim $\boldsymbol { \mathsf { 1 } } _ { t  0 } f ( t ) / g ( t ) = 0$ . La proposition 19.7 indique que l'inté- grale généralisée $\textstyle \int _ { 0 } ^ { a } f ( t )$ dt converge si $\beta < 1$ , quel que soit $\alpha \in \mathbb { R }$ 

EXERCICE 3 Soient f et g deux applications définies et positives sur $[ a , b [$ , localement intégrables sur $[ a , b [$ [ et telles que lim $\mathfrak { i } _ { t \to b ^ { - } } f ( t ) / g ( t ) = + \infty .$ 1 - Montrer que s i l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt diverge alors l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt diverge aussi . $\mathrm { ~ \ ~ 2 ~ \mathrm { ~  ~ } ~ } -$ En déduire que pour tout $\begin{array} { r l } { a } & { { } \in ] 1 , + \infty [ , } \end{array}$ , l 'intégrale généralisée $\int _ { a } ^ { + \infty } \frac { 1 } { t ^ { \beta } ( \ln ( t ) ) ^ { \alpha } }$ dt diverge si $\beta < 1$ , quel que soit $\alpha \in \mathbb { R }$ et que pour tout $a \in ] 0 , 1 [$ , l'intégrale généralisée $\int _ { 0 } ^ { a } { \frac { 1 } { t ^ { \beta } ( \ln ( t ) ) ^ { \alpha } } }$ dt diverge si $\beta > 1$ , quel que soit $\alpha \in \mathbb { R }$ 

COROLLAIRE 19.1 Soient f et g deux applications localement intégrables sur [a, b[ à valeurs positives. Si f et g sont équivalentes dans un voisinage à gauche de b alors les intégrales $\textstyle \int _ { a } ^ { b } f ( t )$ dt et $\textstyle \int _ { a } ^ { b } g ( t )$ dt sont de m�me nature. 

Démonstration Si f et g sont équivalentes dans un voisinage à gauche de b alors < l $\begin{array} { r } { \operatorname* { l i m } _ { t  b ^ { - } } f ( t ) / g ( t ) = 1 } \end{array}$ . La proposition 19.7 indique que les deux inté- grales généralisées $\textstyle \int _ { a } ^ { b } f ( t )$ dt et $\textstyle \int _ { a } ^ { b } g ( t )$ dt sont ou bien toutes les deux convergentes ou bien toutes les deux divergentes. D 

Exemple Intéressons-nous à la nature de l 'intégrale généralisée $\textstyle \int _ { 0 } ^ { + \infty } f ( t )$ dt où $f : x \in [ 0 , + \infty [ \mapsto$ arctan $( x ) / ( 1 + x ^ { 2 } )$ . L'application f étant continue, elle est localement intégrable sur $[ 0 , + \infty [$ [. Elle est positive. On a arctan $( t ) \underset { + \infty } { \sim } \pi / 2$ et $1 + t ^ { 2 } \sim t ^ { 2 }$ de sorte que $f ( t ) \underset { + \infty } { \sim } \pi / ( 2 t ^ { 2 } )$ . Comme l'intégrale généralisée de Riemann $\int _ { 1 } ^ { + \infty } 1 / t ^ { 2 }$ dt converge, d'après le corollaire 1 9 . 1 l 'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt est elle aussi convergente. On en conclut que l'intégrale généralisée $\begin{array} { r l } { \int _ { 0 } ^ { + \infty } f ( t ) } \end{array}$ dt converge. 

```txt
COROLLAIRE 19.2 (Premier critère de Riemann)
Soit f une application localement intégrable sur [a, +∞[ et à valeurs positives.
✗ S'il existe α ∈]1, +∞[ et C ∈ ℝ⁺* tels que f(t) ∼ C/t^α alors l'intégrale généralisée ∫ₐ⁺∞ f(t) dt converge.
✗ S'il existe α ∈] -∞, 1] et C ∈ ℝ⁺* tels que f(t) ∼ C/t^α alors l'intégrale généralisée ∫ₐ⁺∞ f(t) dt diverge. 
```

Démonstration L'intégrale de Riemann $\int _ { a } ^ { + \infty } 1 / t ^ { \alpha }$ dt converge si et seulement si $\alpha > 1 . \ \mathrm { D } ^ { }$ après le corollaire 1 9 . 1 , si ${ \bf \tilde { \it f } } ( t ) \underset { + \infty } { \sim } C / t ^ { \alpha }$ alors les intégrale généralisées $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt et $\int _ { a } ^ { + \infty } 1 / t ^ { \alpha }$ dt sont de même nature ce qui établit les deux assertions de la proposition. O 

COROLLAIRE 19.3 (Second critère de Riemann)
Soit f une application localement intégrable sur ]0, a] et à valeurs positives.
✗ S'il existe $\alpha \in] -\infty$ , 1[ et $C \in R_{+}^{*}$ tels que $f(t) \sim_{0^{+}} C/t^{\alpha}$ alors l'intégrale généralisée $\int_{0}^{a} f(t)$ dt converge.
✗ S'il existe $\alpha \in [1, +\infty[$ et $C \in R_{+}^{*}$ tels que $f(t) \sim_{0^{+}} C/t^{\alpha}$ alors l'intégrale généralisée $\int_{0}^{a} f(t)$ dt diverge. 

Démonstration L'intégrale de Riemann $\int _ { 0 } ^ { a } 1 / t ^ { \alpha }$ dt converge si et seulement s $\alpha < 1$ . D'après le corollaire 1 9 . 1 , si $f ( t ) \underset { 0 ^ { + } } { \sim } { \cal \tilde { C } } / t ^ { \alpha }$ alors les intégrales généralisées $\textstyle \int _ { 0 } ^ { a } f ( t )$ dt et $\int _ { 0 } ^ { a } 1 / t ^ { \alpha }$ dt sont toutes les deux de même nature ce qui établit les deux assertions de la proposition. O 

## Remarques

1 . Il résulte de la proposition 1 9 . 7 que si $f$ est une application localement intégrable sur $[ a , + \infty [ ,$ à valeurs positives, telle qu'il existe $\alpha > 1$ pour lequel $\begin{array} { r } { \operatorname* { l i m } _ { t  + \infty } t ^ { \alpha } f ( t ) = 0 } \end{array}$ alors l'intégrale généralisée $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt converge. 

2 . De même, si f est une application localement intégrable sur J O , a] , à valeurs positives, telle qu'il existe $\alpha < 1$ pour lequel lim $_ { \cdot t  0 } t ^ { \alpha } f ( t ) = 0$ alors l'intégrale généralisée $\textstyle \int _ { 0 } ^ { a } { \dot { f } } ( t )$ dt converge. 

EXERCICE 4 Déterminer la nature des intégrales généralisées suivantes : 

$$
\int_ {0} ^ {\frac {\pi}{2}} \cos (t) \ln (\tan (t)) \mathrm{d} t \qquad \int_ {0} ^ {+ \infty} \frac {1}{t \sqrt {1 + t ^ {2}}} \mathrm{d} t \qquad \int_ {0} ^ {1} \frac {1 - \cos (t)}{t ^ {\alpha}} \mathrm{d} t,
$$

on distinguera la nature de la $3 ^ { \mathsf { e } }$ intégrale selon la valeur du réel a . 

## 19.4 Convergence absolue

DÉFINITION 19.4 Soit f une application localement intégrable sur [a, b[. On dit que l'intégrale généralisée $\int_{a}^{b} f(t)$ dt converge absolument (ou encore qu'il s'agit d'une intégrale généralisée absolument convergente) si l'intégrale généralisée $\int_{a}^{b} |f(t)|$ dt converge. 

Remarque On notera que pour l'intégrale généralisée de fonctions à valeurs positives, les deux notions de convergence et de convergence absolue coïnciden puisque pour des fonctions positives $\textstyle \int _ { a } ^ { b } | f ( t ) | \ d t = \int _ { a } ^ { b } f ( t )$ dt. Ces deux notions sont distinctes pour des fonctions qui ne sont pas de signe constant ; certaines intégrales généralisées convergent sans être absolument convergentes. On a toutefois la propriété suivante. 

PROPOSITION 19.8 Toute intégrale généralisée absolument convergente est convergente. 

Démonstration Supposons que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt soit absolument convergente ce qui signifie que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } | f ( t ) |$ dt converge. 25 Elle satisfait par conséquent le critère de Cauchy 

$$
\forall \varepsilon \in \mathbb {R} _ {+} ^ {*} \quad \exists X \in \mathbb {R} \quad \forall (u, v) \in [ a, b ] ^ {2} \quad \Big (X <   u <   v \implies \Big | \int_ {u} ^ {v} | f (t) |   \mathrm{d} t \Big | <   \varepsilon \Big).
$$

Or 

$$
\left| \int_ {u} ^ {v} f (t) \mathrm{d} t \right| \leqslant \int_ {u} ^ {v} | f (t) | \mathrm{d} t = \left| \int_ {u} ^ {v} | f (t) | \mathrm{d} t \right|.
$$

On en déduit que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt vérifie elle aussi le critère de Cauchy et par conséquent, qu'il s'agit d 'une intégrale généralisée convergente. 0 

La réciproque est fausse : une intégrale généralisée peut être convergente sans être absolument convergente. C 'est le cas de l 'intégrale généralisée $\int _ { 0 } ^ { + \infty } \frac { \sin ( t ) } { t }$ dt qui converge mais ne converge pas absolument, voir page 975 et page 980. 

THÉORÈME 19.3 (Critère de convergence absolue)
Soit f une application localement intégrable sur [a, b]. S'il existe une application $\phi$ localement intégrable sur [a, b], à valeurs positives, telle que
1. l'intégrale généralisée $\int_{a}^{b} \phi(t)$ dt converge;
2. $\forall t \in [a, b[ \quad |f(t)| \leqslant \phi(t)$ ;
alors l'intégrale généralisée $\int_{a}^{b} f(t)$ dt est absolument convergente. 

Démonstration Si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } \phi ( t )$ dt converge alors compte tenu de la seconde relation, le principe de comparaison (théorème 19.2) indique que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } | f ( t ) |$ dt converge, autrement dit que l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt est absolument convergente. 0 

## Exemples

1 . Pour tout $t \in [ 1 , + \infty [ $ On a, $\begin{array} { r } { \left| \frac { \sin ( t ) } { t ^ { 2 } } \right| \leqslant \frac { 1 } { t ^ { 2 } } \mathrm { e t } \left| \frac { \cos ( t ) } { t ^ { 2 } } \right| \leqslant \frac { 1 } { t ^ { 2 } } } \end{array}$ Pu1<sup>'</sup>sque l" t' 1 m egra e de Riemann $\int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { 2 } }$ dt converge, d'après le critère de convergence absolue, les , 1 l , mtegra es genera ISees $\int _ { 1 } ^ { + \infty } \frac { \sin ( t ) } { t ^ { 2 } }$ dt e t $\int _ { 1 } ^ { + \infty } \frac { \cos ( t ) } { t ^ { 2 } }$ dt t b 1 t son a so umen convergentes. 

2 . Pour tout $t \in [ 0 , + \infty [ ,$ on a 

$$
\left| \frac {\sin (t)}{1 + t ^ {2}} \right| \leqslant \frac {1}{1 + t ^ {2}} \quad \text { et } \quad \frac {1}{1 + t ^ {2}} \underset {+ \infty} {\sim} \frac {1}{t ^ {2}}.
$$

Puisque l'intégrale de Riemann $\int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { 2 } }$ dt converge, on en déduit que l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \frac { \sin ( t ) } { 1 + t ^ { 2 } }$ dt est absolument convergente. 

Remarque La fonction $t \mapsto | f ( t ) |$ étant positive, les critères de convergence de l'intégrale généralisée relatifs aux fonctions positives énoncés à la section 19.3.3 sont utilisés pour montrer qu'une intégrale est absolument convergente. 

La plupart des critères pour étudier la nature d'une intégrale généralisée concernent les fonctions positives; il n'y a pas de critère simple permettant de déterminer la nature d'une intégrale généralisée correspondant à une fonction de signe quelconque. Pour étudier la nature de l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt où $f$ est une fonction localement Riemann intégrable sur $[ a , b ]$ dont le signe n'est pas constant dans un voisinage à gauche de $b ,$ on procède de la manière suivante. On considère l'intégrale généralisée $\textstyle \int _ { a } ^ { b } | f ( t ) |$ dt et on applique les critères de convergence pour les fonctions positives afin d'établir la nature de cette intégrale généralisée. 

- Si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } | f ( t ) |$ dt converge alors l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt converge absolument, donc converge. 

- Si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } | f ( t ) |$ dt diverge alors l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt n'est pas absolument convergente. Il peut s'agir d'une intégrale gé néralisée convergente mais on doit trouver une autre approche pour étudier la nature de cette intégrale généralisée. C'est l'objet de la section suivante. 

## 19.5 Semi-convergence

DÉFINITION 19.5 Soit f une application localement intégrable sur $[ a , b ]$ [. On dit que l 'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt est semi-convergente s 'il s 'agit d 'une intégrale généralisée convergente mais non d 'une intégrale généralisée absolu ment convergente. 

Remarque Si f est une application localement intégrable sur $[ a , b [$ [ de signe constant et si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt est convergente alors l'intégrale généralisée est absolument convergente. La notion d'intégrale semi-convergente n'a d'intérêt que pour des fonctions qui ne sont pas de signe constant. 

Exemple Nous avons vu page 980 que l'intégrale $\int _ { 0 } ^ { + \infty } \frac { \sin ( t ) } { t }$ dt ne converge pas absolument. Nous avons établi page 975 que les intégrales généralisées $\int _ { 1 } ^ { + \infty } \frac { \sin ( t ) } { t }$ d t et $\int _ { 1 } ^ { + \infty } \frac { \cos ( t ) } { t ^ { 2 } }$ d <sup>·</sup> d <sup>'</sup> E fi 990 t etaient e meme nature. n n, page nous avons montré que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } \frac { \cos ( t ) } { t ^ { 2 } }$ dt est convergente. On en conclut que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } \frac { \sin ( t ) } { t }$ dt est semi-convergente. 

## Le théorème d'Abel

Il n'existe pas de critère simple pour établir qu'une intégrale est semi-convergente. Le théorème d'Abel, que nous admettrons, permet de traiter certains cas de semi-convergence. 

THÉORÈME 19.4 (Théorème d'Abel)
Soient f et g deux applications localement intégrables sur [a, +∞]. Si les deux conditions suivantes sont satisfaites :
1. l'application f est positive, décroissante sur [a, +∞] et $\lim_{x \to +\infty} f(x) = 0$ ;
2. il existe un réel M > 0 tel que $\forall x \in [a, +\infty[\left|\int_{a}^{x} g(t) dt\right| \leqslant M;$ alors l'intégrale généralisée $\int_{a}^{+\infty} f(t) g(t) dt$ est convergente. 

Exemple Vérifions que l'intégrale $\int _ { 0 } ^ { + \infty } \frac { \sin ( t ) } { 2 \sqrt { t } }$ dt est convergente. La fonction $t \mapsto { \frac { \sin ( t ) } { 2 { \sqrt { t } } } }$ est prolongeable par continuité en 0, donc localement intégrable sur $[ 0 , + \infty ] .$ D'après la relation de Chasles, on a 

$$
\int_ {0} ^ {+ \infty} \frac {\sin (t)}{2 \sqrt {t}} \mathrm{d} t = \int_ {0} ^ {1} \frac {\sin (t)}{2 \sqrt {t}} \mathrm{d} t + \int_ {1} ^ {+ \infty} \frac {\sin (t)}{2 \sqrt {t}} \mathrm{d} t.
$$

L'application $f : t \in [ 1 , + \infty [ \mapsto \frac { 1 } { 2 \sqrt { t } }$ est positive, décroissante et $\begin{array} { r } { \operatorname* { l i m } _ { t \to + \infty } f ( t ) = 0 } \end{array}$ ; pour tout $x \in [ 1 , + \infty [ ,$ on a 

$$
\left| \int_ {1} ^ {x} \sin (t) \mathrm{d} t \right| = | \cos (x) - \cos (1) | \leqslant 2.
$$

Le théorème d'Abel indique que l'intégrale $\int _ { 1 } ^ { + \infty } { \frac { \sin ( t ) } { 2 { \sqrt { t } } } }$ dt est convergente. On en conclut que $\textstyle \int _ { 0 } ^ { + \infty } { \frac { \sin ( t ) } { 2 { \sqrt { t } } } }$ dt est convergente. Cette intégrale est appelée intégrale de Fresnel et on montre que $\begin{array} { r } { \int _ { 0 } ^ { + \infty } \frac { \sin ( t ) } { 2 \sqrt { t } } ~ \mathrm { d } t = \int _ { 0 } ^ { + \infty } \sin ( t ^ { 2 } ) ~ \mathrm { d } t = \frac { 1 } { 2 } \sqrt { \frac { \pi } { 2 } } . } \end{array}$ 

EXERCICE 5 Déterminer la nature des intégrales généralisées suivantes : 

$$
\begin{array}{l l} 1. \int_ {0} ^ {+ \infty} \frac {\sin (t)}{t ^ {3 / 2}} \mathrm{d} t & 2. \int_ {0} ^ {+ \infty} \frac {1}{t ^ {3}} \cos (t) \sin^ {3} (t) \mathrm{d} t \\ 3. \int_ {0} ^ {+ \infty} \frac {\operatorname{ch} (\sqrt {t}) - \cos (\sqrt {t})}{t ^ {\frac {3}{2}}} \mathrm{d} t. \end{array}
$$

## Méthode par éclatement de termes

Lorsque l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt n'est pas absolument convergente et que le théorème d'Abel ne s'applique pas, on peut essayer de déterminer la nature de l'intégrale généralisée en utilisant un développement asymptotique <sup><2"l</sup> de f dans un voisinage à gauche de b. Si on peut déterminer la nature de l'inté- grale généralisée correspondant à chacun des termes du développement asymptotique, alors on pourra conclure en ayant recours $\grave { \mathbf { a } }$ la proposition 19.4. Nous allons illustrer cette méthode nommée « méthode par éclatement de termes » sur un exemple. 

Exemple Intéressons-nous à la nature de l'intégrale généralisée 

$$
\int_ {1} ^ {+ \infty} \ln \left(1 + \frac {\sin (t)}{\sqrt {t}}\right) \mathrm{d} t
$$

L'application $f : x \in [ 1 , + \infty [ \mapsto \ln ( 1 + \sin ( x ) / \sqrt { x } )$ est continue donc localement Riemann-intégrable sur $[ 1 , + \infty [$ . Pour tout $n \in \mathbb { N } ^ { * }$ , on a $f ( n \pi ) = 0$ et f change de signe en mr car $f ^ { \prime } ( n \pi ) = ( - 1 ) ^ { n } / { \sqrt { n \pi } } \neq 0 .$ . L'application f n'est donc pas de signe constant sur $[ 1 , + \infty [$ . Calculons un développement asymptotique <27l pour $f$ au voisinage de +o. Considérons la fonction $f _ { 0 }$ définie pour tout $t \in \mathbb { R } _ { + } ^ { * }$ par $f _ { 0 } ( t ) = f ( 1 / t )$ . On a 

$$
f _ {0} (t) = \ln \left(1 + \sqrt {t} \sin (\frac {1}{t})\right).
$$

Comme $\begin{array} { r } { \operatorname* { l i m } _ { t  0 ^ { + } } \sqrt { t } \sin ( \frac { 1 } { t } ) = 0 } \end{array}$ et que ln $\begin{array} { r } { ( 1 + u ) = u - \frac { 1 } { 2 } u ^ { 2 } + \frac { 1 } { 3 } u ^ { 3 } + \mathcal { O } _ { 0 } \big ( u ^ { 3 } \big ) } \end{array}$ , on en déduit que 

$$
f _ {0} (t) = \sqrt {t} \sin (\frac {1}{t}) - \frac {1}{2} t \sin^ {2} (\frac {1}{t}) + \frac {1}{3} t ^ {\frac {3}{2}} \sin^ {3} (\frac {1}{t}) + \mathcal {O} _ {0} (t ^ {\frac {3}{2}} \sin^ {3} (\frac {1}{t})).
$$

Un développement asymptotique pour f au voisinage de +o est donc 

$$
f (x) = \frac {1}{\sqrt {x}} \sin (x) - \frac {1}{2 x} \sin^ {2} (x) + \frac {1}{3 x ^ {\frac {3}{2}}} \sin^ {3} (x) + \mathcal {O} _ {+ \infty} (x ^ {- \frac {3}{2}} \sin^ {3} (x)).
$$

En utilisant la linéarité de l'intégrale, on obtient 

$$
\begin{array}{r l} \int_ {1} ^ {+ \infty} f (t) \mathrm{d} t = & \int_ {1} ^ {+ \infty} \frac {\sin (t)}{\sqrt {t}} \mathrm{d} t - \frac {1}{2} \int_ {1} ^ {+ \infty} \frac {\sin^ {2} (t)}{t} \mathrm{d} t \\ & + \frac {1}{3} \int_ {1} ^ {+ \infty} \frac {\sin^ {3} (t)}{t ^ {\frac {3}{2}}} \mathrm{d} t + \int_ {1} ^ {+ \infty} g (t) \mathrm{d} t. \end{array}
$$

où g est la fonction correspondant au reste dans le développement asymptotique. Nous avons vu précédemment que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } { \frac { \sin ( t ) } { 2 { \sqrt { t } } } }$ dt est semi-convergente. L'intégrale généralisée $\begin{array} { r } { \int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { \frac { 3 } { 2 } } } \sin ^ { 3 } ( t ) } \end{array}$ dt est absolument convergente car 

$$
\forall t \in [ 1, + \infty [ \quad \left| \frac {1}{t ^ {\frac {3}{2}}} \sin^ {3} (t) \right| \leqslant \frac {1}{t ^ {\frac {3}{2}}}
$$

et l'intégrale généralisée $\int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { \frac { 3 } { 2 } } }$ dt est une intégrale généralisée de Riemann convergente, voir page 976. De plus, comme 

$$
\lim _ {t \to + \infty} \frac {| g (t) |}{| t ^ {\frac {3}{2}} \sin^ {3} (t) |} = 0 \quad \mathrm{et} \quad \int_ {1} ^ {+ \infty} \left| \frac {\sin^ {3} (t)}{t ^ {\frac {3}{2}}} \right| \mathrm{d} t \mathrm{converge}
$$

d'après la proposition 19.7, page 985, on peut afirmer que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } | g ( t ) |$ dt est convergente. Il reste donc à déterminer la nature de l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } { \frac { \sin ^ { 2 } ( t ) } { t } }$ dt. On a 

$$
\forall t \in [ 1, + \infty [ \sin^ {2} (t) = \frac {1}{2} - \frac {1}{2} \cos (2 t)
$$

et par conséquent 

$$
\int_ {1} ^ {+ \infty} \frac {\sin^ {2} (t)}{t} d t = \frac {1}{2} \int_ {1} ^ {+ \infty} \left(\frac {1}{t} - \frac {\cos (t)}{t}\right) d t.
$$

L'intégrale généralisée $\int _ { 1 } ^ { + \infty } \frac { \cos ( t ) } { t }$ dt converge, voir page 975 et l'intégrale gé- néralisée $\textstyle \int _ { 1 } ^ { + \infty } { \frac { 1 } { t } }$ dt est une intégrale généralisée de Riemann divergente, voir page 976. Il résulte de la proposition 19.4 que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } { \frac { \sin ^ { 2 } ( t ) } { t } }$ dt diverge. On conclut l'étude en ayant recours à la proposition 19.4 ; l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt est la somme de 4 intégrales généralisées dont l'une diverge et les 4 autres convergent. Il s'agit donc d'une intégrale généralisée divergente. 

Si toutes les intégrales généralisées qui interviennent dans l'expression de l'inté- grale généralisée étudiée après le processus « d'éclatement » sont convergentes alors l'intégrale généralisée étudiée converge. Toutefois, comme cela a été indiqué dans la mise en garde de la page 979, si l'intégrale généralisée étudiée se décompose sous la forme d'une somme d'intégrales généralisées dont 2 sont divergentes, on se gardera de conclure à la divergence de l'intégrale généralisée étudiée. 

Nous avons vu au corollaire 19.1 que si $f$ et g sont deux fonctions positives, localement Riemann-intégrables sur $[ a , + \infty [$ et équivalentes au voisinage de $+ \infty$ alors les intégrales généralisées $\textstyle \int _ { a } ^ { + \infty } f ( t )$ dt et $\int _ { a } ^ { + \infty } g ( t )$ dt sont de même nature. La condition de positivité de $f$ et $g$ est essentielle comme le prouve l'exemple précédent. On a 

$$
\ln \left(1 + \frac {\sin (x)}{\sqrt {x}}\right) \underset {+ \infty} {\sim} \frac {1}{\sqrt {x}} \sin (x)
$$

mais l'intégrale généralisée $\begin{array} { r } { \int _ { 1 } ^ { + \infty } \ln ( 1 + \frac { \sin ( t ) } { \sqrt { t } } ) } \end{array}$ dt diverge alors que l'intégrale généralisée $\int _ { 1 } ^ { + \infty } { \frac { 1 } { \sqrt { t } } }$ sin(t) dt converge, voir page 991. 

## 19.6 Exercices de synthèse

EXERCICE 6 Déterminer les valeurs des réels a et $\beta$ pour lesquelles l 'intégrale généralisée $\int _ { 0 } ^ { + \infty } \frac { e ^ { - \alpha t } \ln ( 1 + t ) } { t ^ { \beta } }$ dt converge. 

EXERCICE 7 Le but de cet exercice est de montrer $q u e ^ { ( 2 8 ) }$ 

$$
I = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t = \frac {\sqrt {\pi}}{2}.
$$

Pour tout $n \in \mathbb { N } _ { : }$ , on note $I _ { n } = \int _ { 0 } ^ { \frac { \pi } { 2 } } \cos ^ { n } ( t )$ dt. On rappelle le résultat suivant établi au cours de l 'exercice $^ { 1 0 , }$ page $g _ { 4 } \gamma : I _ { n } \underset { + \infty } { \sim } \sqrt { \frac { \pi } { 2 n } }$ 

1 - Montrer que $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt est une intégrale généralisée convergente. 

2 - Montrer que pour tout $x \in \mathbb { R }$ on a $\mathrm { e } ^ { x } \geqslant 1 + x$ . En déduire que 

$$
\forall n \in \mathbb {N} ^ {*} \quad \forall t \in \mathbb {R} \quad \mathrm{e} ^ {- t ^ {2}} \leqslant \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n}
$$

et que 

$$
\forall n \in \mathbb {N} ^ {*} \quad \forall t \in [ 0, \sqrt {n} ] \qquad \mathrm{e} ^ {- t ^ {2}} \geqslant \left(1 - \frac {t ^ {2}}{n}\right) ^ {n}.
$$

$\mathcal { B } \mathrm { ~ - ~ } a \mathcal { ) }$ En considérant le changement de variable $t = { \sqrt { n } } \sin ( x )$ , montrer que 

$$
\int_ {0} ^ {\sqrt {n}} \left(1 - \frac {t ^ {2}}{n}\right) ^ {n} \mathrm{d} t = \sqrt {n} I _ {2 n + 1}.
$$

b) En considérant le changement de variable $t = { \sqrt { n } } \tan ( x )$ montrer que 

$$
\int_ {0} ^ {+ \infty} \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n} \mathrm{d} t = \sqrt {n} I _ {2 n - 2}.
$$

$\textit { 4 - E n }$ utilisant le résultat rappelé en début d 'exercice, que $I = { \frac { \sqrt { \pi } } { 2 } }$ 

EXERCICE 8 On considère la fonction r définie par 

$$
\Gamma (x) = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} t ^ {x - 1} \mathrm{d} t.
$$

1 - Montrer que l 'ensemble de définition de la fonction r est $\mathbb { R } _ { + } ^ { * }$ . 

2 - Montrer que pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ ' on a $\Gamma ( x + 1 ) = x \Gamma ( x )$ . En déduire que pour tout $n \in \mathbb { N } ^ { * }$ , on a $\Gamma ( n ) = { ( n - 1 ) ! }$ 

3 - Montrer que pour tout $t \in \mathbb { R } _ { * } ^ { + }$ , l 'application $g _ { t } \ : \ x \ \in \ \mathbb { R } _ { + } ^ { * } \ \mapsto \ t ^ { x - 1 }$ est $\mathbb { R } _ { + } ^ { * }$ 

$\not 4 - O n$ admet que l 'application r est continue sur $\mathbb { R } _ { + } ^ { * }$ . Montrer que $\Gamma ( x ) \underset { 0 ^ { + } } { \sim } 1 / x$ 

EXERCICE 9 On considère les fonctions F et G définies par 

$$
F (x) = \int_ {0} ^ {+ \infty} {\frac {\sin^ {2} (t x)}{t ^ {2}}} \mathrm{d} t e t G (x) = \int_ {0} ^ {+ \infty} {\frac {\sin^ {2} (t x)}{t ^ {2} (1 + t ^ {2})}} \mathrm{d} t.
$$

1 - Déterminer les ensembles de définition de $F$ et $G .$ Étudier la parité de ces fonctions. 

2 - Montrer que pour tout $x \in \mathbb { R } _ { i }$ , on a $F ( x ) = | x | F ( 1 )$ 

3 - Montrer que pour tout $x \in \mathbb { R }$ , on a $\begin{array} { r } { 0 \leqslant F ( x ) - G ( x ) \leqslant \frac { \pi } { 2 } } \end{array}$ · En déduire un équivalent de $G$ au voisinage de +o . 

## 19. 7 Solution des exercices

## Solution de l'exercice 1

1 - L'application logarithme est continue sur ]O, 1], donc elle est localement intégrable sur ] 0, 1] et l'intégrale indéfinie 

$$
F (x) = \int_ {x} ^ {1} \ln (t) \mathrm{d} t = \left[ t \ln (t) - t \right] _ {x} ^ {1} = - x \ln (x) + x - 1
$$

admet pour limite -1 à droite en O. On en conclut que l'intégrale $\begin{array} { r } { \int _ { 0 } ^ { 1 } \ln ( x ) } \end{array}$ dx converge et vaut -1. 

2 - La fonction $f : t \mapsto { \textstyle { \frac { 1 } { 1 - t ^ { 2 } } } }$ est continue sur $[ 0 , 1 [ \cup ] 1 , + \infty [ .$ . Elle est donc localement intégrable sur chacun des intervalles $[ 0 , 1 [ \mathrm { \ e t \ } ] 1 , + \infty [ .$ . Pour tout $x \in [ 0 , 1 [$ [ on a 

$$
F (x) = \int_ {0} ^ {x} {\frac {1}{1 - t ^ {2}}} \mathrm{d} t = \left[ \operatorname{argth} (t) \right] _ {0} ^ {x} = \operatorname{argth} (x)
$$

et $\begin{array} { r } { \operatorname* { l i m } _ { x  1 ^ { - } } F ( x ) = + \infty } \end{array}$ . On en déduit que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 } { \frac { 1 } { 1 - t ^ { 2 } } }$ dt diverge et qu'il en va donc de même de l'intégrale $\textstyle \int _ { 0 } ^ { + \infty } { \frac { 1 } { 1 - t ^ { 2 } } } \ d t .$ 

$3 \textrm { - } \mathrm { L a }$ fonction $\begin{array} { r } { f : t \mapsto \frac { 1 } { \sqrt { | { 1 - t ^ { 2 } } | } } } \end{array}$ est continue sur $[ 0 , 1 [ \cup ] 1 , + \infty [ .$ . Elle est donc localement intégrable sur chacun des intervalles $[ 0 , 1 [ \mathrm { \ e t \ } ] 1 , + \infty [ .$ . Pour tout $x \in [ 0 , 1 [$ , on a 

$$
F _ {1} (x) = \int_ {0} ^ {x} f (t) \mathrm{d} t = \int_ {0} ^ {x} \frac {1}{\sqrt {1 - t ^ {2}}} \mathrm{d} t = [ \arcsin (t) ] _ {0} ^ {x} = \arcsin (x)
$$

et $\begin{array} { r } { \operatorname* { l i m } _ { x  1 ^ { - } } F _ { 1 } ( x ) = \frac { \pi } { 2 } } \end{array}$ - On en déduit que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 } { \frac { 1 } { \sqrt { | 1 - t ^ { 2 } | } } }$ dt converge. Soient $a \in ] 1 , + \infty [$ et $x \in ] 1 , a [ .$ . On a 

$$
F _ {2} (x) = \int_ {x} ^ {a} f (t) \mathrm{d} t = \int_ {x} ^ {a} \frac {1}{\sqrt {t ^ {2} - 1}} \mathrm{d} t = \left[ \operatorname{argch} (t) \right] _ {x} ^ {a} = \operatorname{argch} (a) - \operatorname{argch} (x)
$$

et $\begin{array} { r } { \operatorname* { l i m } _ { x \to 1 ^ { + } } F _ { 2 } ( x ) = \operatorname { a r g c h } ( a ) } \end{array}$ . On en déduit que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { a } { \frac { 1 } { \sqrt { | 1 - t ^ { 2 } | } } }$ dt converge. Pour $x \in ] a , + \infty [$ on a 

$$
F _ {3} (x) = \int_ {a} ^ {x} f (t) \mathrm{d} t = \int_ {a} ^ {x} \frac {1}{\sqrt {t ^ {2} - 1}} \mathrm{d} t = \left[ \operatorname{argch} (t) \right] _ {a} ^ {x} = \operatorname{argch} (x) - \operatorname{argch} (a)
$$

et $\begin{array} { r } { \operatorname* { l i m } _ { x  + \infty } F _ { 3 } ( x ) = + \infty } \end{array}$ . On en déduit que l'intégrale généralisée $\scriptstyle \int _ { 1 } ^ { + \infty } { \frac { 1 } { \sqrt { | 1 - t ^ { 2 } | } } }$ dt diverge et qu'il en est donc de même de l'intégrale généralisée $\begin{array} { r l } {  { \int _ { 0 } ^ { + \infty } \frac { \mathrm { i } } { \sqrt { | 1 - t ^ { 2 } | } } } } & { { } } \end{array}$ dt. 

## Solution de l'exercice 2

Considérons la fonction de changement de variable $\phi : t \in [ 0 , + \infty | \mapsto$ arctan(t). Cette fonction est de classe $\mathcal { C } ^ { 1 }$ sur $[ 0 , + \infty [$ (elle est même de classe ${ \mathcal { C } } ^ { \infty }$ sur $[ 0 , + \infty [ )$ de dérivée l'application 

$$
t \in [ 0, + \infty [ \longmapsto \frac {1}{1 + t ^ {2}}.
$$

Il s'agit d'une bijection dont la bijection réciproque est $x \in [ 0 , \frac { \pi } { 2 } [ \mapsto \tan ( x )$ . On a donc par la formule de changement de variable, 

$$
\int_ {0} ^ {+ \infty} {\frac {\arctan (t)}{1 + t ^ {2}}} \mathrm{d} t = \int_ {0} ^ {+ \infty} \phi (t) \phi^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {\pi / 2} x \mathrm{d} x = \frac {1}{2} \left(\frac {\pi}{2}\right) ^ {2} = \frac {\pi^ {2}}{8}.
$$

Solution de l'exercice 3 

1 - L'hypothèse $\mathrm { l i m } _ { t \to b ^ { - } } f ( t ) / g ( t ) = + \infty$ se traduit $\mathrm { p a r } ^ { ( 3 0 ) }$ 

$$
\forall \kappa \in \mathbb {R} \quad \exists \eta_ {\kappa} \in \mathbb {R} _ {+} ^ {*} \quad \forall t \in [ a, b [ \quad \left(| t - b | \leqslant \eta_ {\kappa} \implies \frac {f (t)}{g (t)} \geqslant \kappa\right).
$$

Prenons $\kappa = 1 ;$ il existe ·un réel 'T/ strictement positif tel que pour tout $t \in$ $\left[ b - \eta , b \right[$ on a $f ( t ) \geqslant g ( t )$ cette majoration que si l'intégrale généralisée $\textstyle \int _ { a } ^ { b } g ( t )$ dt diverge alors l'intégrale généralisée $\textstyle \int _ { a } ^ { b } f ( t )$ dt diverge aussi. 

2 - Soient $a \in ] 1 , + \infty [$ et $\beta < 1$ . Il existe un réel t: strictement positif tel que $\beta = 1 - 2 \varepsilon$ . Soit f la fonction à valeurs positives définie sur $[ a , + \infty [$ par 

$$
f (t) = \frac {1}{t ^ {\beta} (\ln (t)) ^ {\alpha}}.
$$

Considérons la fonction g définie sur $[ a , + \infty [$ par $g ( t ) = 1 / t ^ { 1 - \varepsilon }$ . L'intégrale $\mathrm { g } \acute { \mathrm { e } } -$ néralisée $\textstyle \int _ { a } ^ { + \infty } g ( t )$ dt qui est une intégrale généralisée de Riemann, voir p. 976, diverge et on a 

$$
\frac {f (t)}{g (t)} = \frac {t ^ {1 - \varepsilon}}{t ^ {\beta} (\ln (t)) ^ {\alpha}} = \frac {t ^ {1 - \varepsilon}}{t ^ {1 - 2 \varepsilon} (\ln (t)) ^ {\alpha}} = \frac {t ^ {\varepsilon}}{(\ln (t)) ^ {\alpha}}.
$$

D'après la proposition 14. 10 page 674, on en déduit que $\begin{array} { r l } { { } } & { { } \operatorname* { l i m } _ { t  + \infty } f ( t ) / g ( t ) = } \end{array}$ +o et par conséquent la question précédente nous permet d'afirmer que l'in tégrale généralisée $\begin{array} { r } { \int _ { a } ^ { + \infty } \frac { 1 } { t ^ { \beta } ( \ln ( t ) ) ^ { \alpha } } } \end{array}$ dt diverge si $\beta < 1$ , quel que soit $\alpha \in \mathbb { R }$ 

Soient $\beta$ un réel strictement supérieur à 1 , $a \in ] 0 , 1 [$ et f la fonction à valeurs positives définie sur $] 0 , a ]$ par 

$$
f (t) = \frac {1}{t ^ {\beta} | \ln (t) | ^ {\alpha}}.
$$

Puisque $\beta > 1$ , il existe alors $\varepsilon \in \mathbb { R } _ { + } ^ { * }$ tel que $\beta = 1 + 2 \varepsilon$ . Considérons la fonction $g$ définie sur $| 0 , a |$ par $g ( t ) = 1 \dot { / } t ^ { 1 + \varepsilon }$ • L'intégrale généralisée $\textstyle \int _ { 0 } ^ { a } g ( t )$ dt qui est une intégrale généralisée de Riemann, voir p. 976, diverge et on a 

$$
\frac {f (t)}{g (t)} = \frac {t ^ {1 + \varepsilon}}{t ^ {\beta} | \ln (t) | ^ {\alpha}} = \frac {t ^ {1 + \varepsilon}}{t ^ {1 + 2 \varepsilon} | \ln (t) | ^ {\alpha}} = \frac {1}{t ^ {\varepsilon} | \ln (t) | ^ {\alpha}}.
$$

D'après la proposition 14. 10 page $\mathbf { 6 7 4 }$ , on en déduit que $\mathrm { l i m } _ { t  0 } f ( t ) / g ( t ) = + \infty$ et par conséquent la proposition 19.7 nous permet d'afirmer que l'intégrale généralisée $\begin{array} { r } { \int _ { 0 } ^ { \bar { \alpha } } \frac { 1 } { t ^ { \beta } ( \ln ( t ) ) ^ { \alpha } } } \end{array}$ dt diverge si $\beta > 1$ , quel que soit $\alpha \in \mathbb { R }$ 

## Solution de l'exercice 4

1 <sub>-</sub> La fonction $f : t \mapsto \cos ( t )$ ln $\left( \tan ( t ) \right)$ est continue sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| . } \end{array}$ Elle n'est pas prolongeable par continuité en 0 car $\begin{array} { r } { \operatorname* { l i m } _ { x \to 0 ^ { + } } f ( x ) = - \infty } \end{array}$ <sub>.</sub> Pour étudier la limite éventuelle de f à gauche en $\begin{array} { l } { { \frac { \pi } { 2 } } } \end{array}$ , considérons la fonction $f _ { 0 }$ définie pour $x \in ] - \frac { \pi } { 2 } , 0 [$ [ par $\begin{array} { r } { f _ { 0 } ( x ) = f ( x + \frac { \pi } { 2 } ) } \end{array}$ Pour $\begin{array} { r } { x \in ] - \frac { \pi } { 2 } , 0 [ , } \end{array}$ on a ( 2) 

$$
\begin{array}{c} f _ {0} (x) = \cos (x + \frac {\pi}{2}) \ln (\tan (x + \frac {\pi}{2})) = - \sin (x) \ln (- \tan (x) ^ {- 1}) \\ = \sin (x) \ln (- \tan (x)). \end{array}
$$

( ) Puisque si ${ \mathfrak { a } } ( x ) \ \sim \ x$ et que $\tan ( x ) \ \underset { 0 } { \sim }$ X avec $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { - } } - \tan ( x ) = 0 \neq 1 } \end{array}$ , on a $f _ { 0 } ( x ) \underset { 0 ^ { - } } { \sim } - x \ln ( x )$ . Par conséquent, comme 

$$
\lim _ {t \to \frac {\pi}{2} ^ {-}} f (t) = \lim _ {x \to 0 ^ {-}} f _ {0} (x) = \lim _ {x \to 0 ^ {-}} - x \ln (x) = 0,
$$

on en déduit que $f$ est prolongeable par continuité en $\begin{array} { l } { { \frac { \pi } { 2 } } } \end{array}$ en posant $\begin{array} { r } { f ( \frac { \pi } { 2 } ) = 0 . } \end{array}$ . La fonction $f$ est donc localement intégrable sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ · La fonction f est négative sur $\textstyle \left| 0 , { \frac { \pi } { 4 } } \right[$ et positive sur $\begin{array} { r } { { \int _ { 4 } ^ { \pi } , \frac { \pi } { 2 } \left[ \right. } } \end{array}$ . D'après la relation de Chasles, 

$$
\int_ {0} ^ {\pi / 2} \cos (t) \ln (\tan (t)) \mathrm{d} t = \int_ {0} ^ {\pi / 4} \cos (t) \ln (\tan (t)) \mathrm{d} t + \int_ {\pi / 4} ^ {\pi / 2} \cos (t) \ln (\tan (t))
$$

L'intégrale $\begin{array} { r } { \int _ { 0 } ^ { \pi / 4 } \cos ( t ) \ln ( \tan ( t ) ) } \end{array}$ dt est une intégrale de Riemann et on se contente d'étudier la convergence de l'intégrale généralisée à intégrant posi4 tif $\int _ { 0 } ^ { \pi / 4 } \cos ( t )$ ln $\left( \tan ( t ) \right)$ ) dt . On a tan $( t ) \underset { 0 } { \sim } t$ et $\cos ( t ) \ \sim \ 1$ ; de plus, comme $\begin{array} { r } { \operatorname* { l i m } _ { t  0 ^ { + } } \tan ( t ) = 0 \neq 1 } \end{array}$ , on en déduitc33<sup>)</sup> l'équivalent suivant : 

$$
\cos (t) \ln (\tan (t)) \underset {0 ^ {+}} {\sim} \ln (t).
$$

On peut conclure à la convergence de l'intégrale généralisée par le corollaire 19.1,4 p. 987, puisque les fonctions intégrées sont positives et que $\int _ { 0 } ^ { \pi / 4 } \ln ( t )$ dt est une intégrale de Bertrand convergente. 

2 - La fonction $f : t \mapsto { \frac { 1 } { t { \sqrt { 1 + t ^ { 2 } } } } }$ est continue sur $| 0 , + \infty [ ,$ donc localement intégrable sur $\mathrm { l } 0 , + \infty [ \mathrm { . }$ . Elle est strictement positive sur cet intervalle. On a 

$$
f (t) \underset {0 ^ {+}} {\sim} \frac {1}{t}
$$

donc, d'après le corollaire 19.3, l'intégrale généralisée $\textstyle \int _ { 0 } ^ { + \infty } f ( t )$ dt diverge. On peut remarquer que 

$$
f (t) = \frac {1}{t \sqrt {1 + t ^ {2}}} = \frac {1}{t ^ {2} \sqrt {\frac {1}{t ^ {2}} + 1}} \stackrel {\sim} _ {+ \infty} \frac {1}{t ^ {2}}
$$

et par conséquent, d'après le corollaire 19.2, en déduire que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( { \dot { t } } )$ dt converge. 

3 - Pour tout réel $\alpha ,$ la fonct10n $f : t \mapsto \frac { 1 - \cos ( t ) } { \star \alpha }$ est contmue sur JO , 1 ] , donc elle est localement intégrable sur cet intervalle. Cette fonction est positive sur JO, lJ et comme cos $( t ) = 1 - { \textstyle \frac { 1 } { 2 } } t ^ { 2 } + \mathcal { O } _ { 0 } ( t ^ { 2 } )$ , on a 

$$
f (t) \underset {0 ^ {+}} {\sim} \frac {t ^ {2} / 2}{t ^ {\alpha}} = \frac {1}{2 t ^ {2 - \alpha}}.
$$

On en déduit, d'après le corollaire 19.3, que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt converge si et seulement si $\alpha - 2 < 1$ , autrement dit si $\alpha < 3$ 

## Solution de l'exercice 5

$1 \mathrm { - } \mathrm { L a }$ fonction $f : t \mapsto { \frac { \sin ( t ) } { t ^ { 3 / 2 } } }$ est continue sur $\mathrm { \Delta } ] 0 , + \infty [$ ; elle est donc localement intégrable sur cet intervalle. La fonction f est positive sur $| 0 , \pi ]$ et 

$$
f (t) \underset {0 ^ {+}} {\sim} \frac {1}{\sqrt {t}}.
$$

Comme l'intégrale généralisé $\int _ { 1 } ^ { + \infty } { \frac { 1 } { t ^ { \frac { 1 } { 2 } } } }$ dt est une intégrale généralisée de Riemann convergente, voir p. 976, le corollaire 1 9 . 1 indique que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { \pi } f ( t )$ dt converge. Par ailleurs, pour tout $t \in [ \pi , + \infty [$ on a 

$$
| f (t) | \leqslant \frac {1}{t ^ {3 / 2}}.
$$

Comme l'intégrale généralisé $\int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { \frac { 3 } { 2 } } }$ dt est une intégrale généralisée de Riemann convergente, voir p. 976, le théorème 19.4 indique que l'intégrale généralisée $\textstyle \int _ { \pi } ^ { + \infty } f ( t )$ dt converge. 

2 - La fonction $f : t \mapsto \cos ( t ) \left( \sin ( t ) / t \right) ^ { 3 }$ est continue sur $\mathrm { l } 0 , + \infty [ $ . Elle est prolongeable par continuité en 0 en posant $f ( 0 ) = 1$ . La fonction $f$ est donc localement intégrable sur $[ 0 , + \infty [ .$ . Pour tout $t \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
| f (t) | = | \cos (t) | \left| \frac {\sin (t)}{t} \right| ^ {3} = \underbrace {| \cos (t) |} _ {\leqslant 1} \underbrace {| \sin (t) | ^ {3}} _ {\leqslant 1} \frac {1}{t ^ {3}} \leqslant \frac {1}{t ^ {3}}.
$$

D 'après le théorème 19.4, l'intégrale généralisée $\textstyle \int _ { 0 } ^ { + \infty } f ( t )$ dt converge car l'intégrale $\int _ { 1 } ^ { + \infty } 1 / t ^ { 3 }$ dt est une intégrale de Riemann convergente, voir p. 976. 

$3 \textrm { - } \mathrm { L a }$ fonct10n $f : t \mapsto { \frac { \mathrm { c h } ( { \sqrt { t } } ) - \cos ( { \sqrt { t } } ) } { t ^ { \frac { 3 } { 2 } } } }$ est contmue sur $\mathrm { l } 0 , + \infty [$ . Elle est positive puisque la fonction cosinus hyperbolique est minorée par 1 alors que la fonction cosinus est majorée par 1. On a les développements limités d'ordre 2 en 0 suivants : 

$$
\cos (u) = 1 - \frac {1}{2} u ^ {2} + \mathcal {O} _ {0} (u ^ {2}) \quad \text {et} \quad \operatorname{ch} (u) = 1 + \frac {1}{2} u ^ {2} + \mathcal {O} _ {0} (u ^ {2}).
$$

On en déduit que 

$$
\operatorname{ch} (\sqrt {t}) - \cos (\sqrt {t}) = \left(1 + \frac {(\sqrt {t}) ^ {2}}{2}\right) - \left(1 - \frac {(\sqrt {t}) ^ {2}}{2}\right) + \mathcal {O} _ {0} (t) = t + \mathcal {O} _ {0} (t)
$$

et par conséquent que $\begin{array} { r } { f ( t ) \ \underset { 0 ^ { + } } { \sim } \ \frac { 1 } { \sqrt { t } } } \end{array}$ . On en conclut en utilisant le corollaire 19.3 que l 'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 } f ( t )$ dt converge. 

Au voisinage de $+ \infty ,$ on a 

$$
\operatorname{ch} (\sqrt {t}) \underset {+ \infty} {\sim} \frac {\mathrm{e} ^ {\sqrt {t}}}{2} \quad \text {et} \quad \cos (\sqrt {t}) = \mathcal {O} _ {+ \infty} (\operatorname{ch} (\sqrt {t})).
$$

On a donc $\ b { f } ( t ) \underset { + \infty } { \sim } \frac { 1 } { 2 } \mathrm { e } ^ { \sqrt { t } }$ . Comme pour tout $t \in \mathbb { R } ^ { + }$ on a $\mathrm { e } ^ { \sqrt { t } } \geqslant 1$ et que $\scriptstyle { \int _ { 1 } ^ { + \infty } 1 }$ dt diverge, le théorème 19.2 indique qu'il en est de même de l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } \mathrm { e } ^ { \sqrt { t } }$ dt. Finalement , d'après le corollaire 19.1, on peut conclure que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt diverge et par conséquent que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { + \infty } f ( t )$ dt diverge elle aussi . 

## Solution de l'exercice 6

Considérons l'application $f : t \in | 0 , + \infty | \mapsto e ^ { - \alpha t } \ln ( 1 + t ) / t ^ { \beta }$ . Cette application est continue, donc localement Riemann intégrable sur $\mathrm { \Delta } ] 0 , + \infty [$ [ . Elle est clairement positive. Intéressons-nous au comportement de f au voisinage de O. Quelle que soit la valeur de a, on a $e ^ { - t \alpha } \underset { 0 ^ { + } } { \sim }$ 1 et $\ln ( 1 + t ) \underset { 0 ^ { + } } { \sim } t$ donc $f ( t ) \underset { 0 ^ { + } } { \sim } 1 / t ^ { \beta - 1 }$ . Or l'intégrale généralisée $\int _ { 0 } ^ { 1 } { \frac { 1 } { t ^ { \gamma } } }$ dt converge si, et seulement si, $\gamma < 1$ ; une condition nécessaire et sufisante pour que l'intégrale généralisée $\textstyle \int _ { 0 } ^ { 1 } f ( t )$ dt converge est donc que $\beta < 2$ 

Intéressons-nous maintenant au comportement de f au voisinage de +o 

1 . Si $\alpha < 0$ alors $\operatorname* { l i m } _ { t \to + \infty } f ( t ) = + \infty$ et l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt diverge d'après la proposition 19.1. 

<sup>2</sup><sub>.</sub> Si $\alpha = 0$ , puisque ln $( 1 + t ) \underset { + \infty } { \sim } \ln ( t )$ on a $f ( t ) \underset { + \infty } { \sim } \ln ( t ) / t ^ { \beta }$ . Or l 'intégrale généralisée de Bertrand $\int _ { 0 } ^ { 1 } \frac { \ln ( t ) } { t ^ { \beta } }$ dt converge si , et seulement si, $\beta > 1$ Donc, une condition nécessaire et sufisante pour que l'intégrale générali sée $\textstyle \int _ { 1 } ^ { + \infty } f ( t )$ dt converge est que $\beta > 1$ 

3 . Si $\alpha > 0$ alors d'après la proposition 19. 7, l'intégrale généralisée converge quelle que soit la valeur de $\beta$ car on a $\begin{array} { r } { \operatorname* { l i m } _ { t \to + \infty } f ( t ) t ^ { 2 } = 0 } \end{array}$ et $\int _ { 1 } ^ { + \infty } \frac { 1 } { t ^ { 2 } }$ dt converge. 

En conclusion, l'intégrale généralisée $\int _ { 0 } ^ { + \infty } { \frac { e ^ { - \alpha t } \ln ( 1 + t ) } { t ^ { \beta } } }$ dt converge si $\alpha > 0$ et $\beta \in ] - \infty , 2 [$ ou si $\alpha = 0$ et $\beta \in ] 1 , 2 [$ [ . Elle diverge dans les autres cas . 

## Solution de l'exercice 7

$1 \textrm { - } \mathrm { L a }$ fonction $t \mapsto \mathrm { e } ^ { - t ^ { 2 } }$ est continue sur $[ 0 , + \infty [$ , donc est localement inté grable sur $[ 0 , + \infty [ .$ Elle est positive et $\mathrm { e } ^ { - t ^ { 2 } } = \mathcal { O } _ { + \infty } \left( 1 / t ^ { 2 } \right)$ . Puisque l 'intégrale $\int _ { 1 } ^ { + \infty } { \frac { 1 } { t ^ { 2 } } }$ dt est une intégrale généralisée de Riemann convergente, voir p. 976, on en déduit par la proposition 19.7 que $\int _ { 1 } ^ { + \infty } \mathrm { e } ^ { - t ^ { 2 } }$ dt converge. 

2 - Appliquons la formule de Taylor-Lagrange <sup>c</sup>3<sup>4)</sup> à l'ordre 2 à la fonction exponentielle (qui est de classe $\mathcal { C } ^ { \infty }$ sur JR) : pour tout réel $x ,$ il existe un réel c dans l 'intervalle d'extrémités 0 et x tel que 

$$
\mathrm{e} ^ {x} = \mathrm{e} ^ {0} + x \mathrm{e} ^ {0} + \frac {x ^ {2}}{2} \mathrm{e} ^ {c}.
$$

Puisque ${ \scriptstyle { \frac { 1 } { 2 } } } x ^ { 2 } \mathbf { e } ^ { c }$ est toujours positif, on a 

$$
\mathrm{e} ^ {x} \geqslant 1 + x.\tag{7}
$$

Pour $t \in \mathbb { R }$ et $n \in \mathbb { N } ^ { * }$ , appliquons la relation (7) en prenant $x = t ^ { 2 } / n$ ; on obtient la majoration 

$$
\mathrm{e} ^ {t ^ {2} / n} \geqslant 1 + \frac {t ^ {2}}{n}.
$$

Puisque les fonctions puissances entières sont croissantes sur $[ 0 , + \infty [$ , on en déduit que 

$$
\mathrm{e} ^ {t ^ {2}} = \left(\mathrm{e} ^ {t ^ {2} / n}\right) ^ {n} \geqslant \left(1 + \frac {t ^ {2}}{n}\right) ^ {n} \quad \text {puis que} \quad \mathrm{e} ^ {- t ^ {2}} \leqslant \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n}
$$

En appliquant la relation (7) avec $x = - t ^ { 2 } / n ,$ , on obtient la relation 

$$
\mathrm{e} ^ {- t ^ {2} / n} \geqslant 1 - \frac {t ^ {2}}{n}.
$$

Si $t \in [ 0 , \sqrt { n } ]$ alors $1 - t ^ { 2 } / n \geqslant 0$ et puisque les fonctions puissances entières sont croissantes sur $[ 0 , + \infty [$ 

$$
\mathrm{e} ^ {- t ^ {2}} \geqslant \left(1 - \frac {t ^ {2}}{n}\right) ^ {n}.
$$

3 - a) Considérons l'application 

$$
\phi : x \in [ 0, \frac {\pi}{2} ] \longmapsto \sqrt {n} \sin (x).
$$

Cette application est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ 0 , \frac { \pi } { 2 } ]$ et 

$$
\phi^ {\prime}: x \in [ 0, \frac {\pi}{2} ] \longmapsto \sqrt {n} \cos (x).
$$

En utilisant la formule de changement de variable dans une intégrale de Riemann, (voir le théorème 18.4 p. 899) on obtient 

$$
\begin{array}{l} \int_ {0} ^ {\sqrt {n}} \left(1 - \frac {t ^ {2}}{n}\right) ^ {n} \mathrm{d} t = \int_ {\phi (0)} ^ {\phi (\pi / 2)} \left(1 - \frac {t ^ {2}}{n}\right) ^ {n} \mathrm{d} t \\ \qquad = \int_ {0} ^ {\pi / 2} \underbrace {\left(1 - \sin^ {2} (x)\right) ^ {n}} _ {= f (\phi (x))} \underbrace {\sqrt {n} \cos (x)} _ {= \phi^ {\prime} (x)} \mathrm{d} x \\ \qquad = \sqrt {n} \int_ {0} ^ {\pi / 2} (\cos (x)) ^ {2 n + 1} \mathrm{d} x = \sqrt {n} I _ {2 n + 1}. \end{array}
$$

b) Considérons l'application 

$$
\psi : x \in [ 0, \frac {\pi}{2} ] \longmapsto \sqrt {n} \tan (x).
$$

Cette application est de classe ${ \mathcal { C } } ^ { 1 }$ sur $[ 0 , \textstyle { \frac { \pi } { 2 } } ]$ et 

$$
\psi^ {\prime}: x \in [ 0, \frac {\pi}{2} ] \longmapsto \sqrt {n} (1 + \tan^ {2} (x)).
$$

En utilisant la formule de changement de variable dans une intégrale généralisée (voir la proposition 19.2), on obtient 

$$
\begin{array}{r l} & {\int_ {0} ^ {+ \infty} \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n} \mathrm{d} t = \int_ {\psi (0)} ^ {\psi (\pi / 2)} \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n} \mathrm{d} t} \\ & {\qquad = \int_ {0} ^ {\pi / 2} \underbrace {(1 + \tan^ {2} (x)) ^ {- n}} _ {= f (\psi (x))} \underbrace {\sqrt {n} (1 + \tan^ {2} (x))} _ {= \psi^ {\prime} (x)} \mathrm{d} x} \\ & {\qquad = \sqrt {n} \int_ {0} ^ {\pi / 2} (1 + \tan^ {2} (x)) ^ {- n + 1} \mathrm{d} x} \\ & {\qquad = \sqrt {n} \int_ {0} ^ {\pi / 2} (\cos (x)) ^ {2 (n - 1)} \mathrm{d} x = \sqrt {n} I _ {2 n - 2}.} \end{array}
$$

4 - On déduit des calculs précédents les majorations suivantes 

et 

$$
\begin{array}{r l} & {\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t \leqslant \int_ {0} ^ {+ \infty} \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n} \mathrm{d} t = \sqrt {n} I _ {2 n - 2}} \\ & {\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t \geqslant \int_ {0} ^ {\sqrt {n}} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t \geqslant \int_ {0} ^ {\sqrt {n}} \left(1 + \frac {t ^ {2}}{n}\right) ^ {- n} \mathrm{d} t = \sqrt {n} I _ {2 n + 1},} \end{array}
$$

en utilisant le fait que la fonction $t \mapsto \mathrm { { \bf e } } ^ { - t ^ { 2 } }$ est positive sur $[ 0 , + \infty [ .$ . On en conclut que pour tout $n \in \mathbb { N } ^ { * }$ 

$$
\sqrt {n} I _ {2 n + 1} \leqslant \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t \leqslant \sqrt {n} I _ {2 n - 2}.\tag{8}
$$

Comme $I _ { n } \underset { + \infty } { \sim } \sqrt { \frac { \pi } { 2 n } }$ , on obtient 

$$
I _ {2 n + 1} \underset {+ \infty} {\sim} \sqrt {\frac {\pi}{4 n}} \quad \text { et } \quad I _ {2 n - 2} \underset {+ \infty} {\sim} \sqrt {\frac {\pi}{4 n}}
$$

et par conséquent 

$$
\lim _ {n \to + \infty} \sqrt {n} I _ {2 n + 1} = \lim _ {n \to + \infty} \sqrt {n} I _ {2 n + 1} = \sqrt {\frac {\pi}{4}}.
$$

En utilisant le théorème d'encadrement<sup><35l</sup> , on déduit de (8) que 

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t = \sqrt {\frac {\pi}{4}} = \frac {\sqrt {\pi}}{2}.
$$

Solution de l'exercice 8 

Pour $x \in \mathbb { R }$ fixé, désignons par $f _ { x }$ l'application 

$$
f _ {x}: t \in ] 0, + \infty [ \longmapsto \mathrm{e} ^ {- t} t ^ {x - 1}.
$$

Cette application est positive et continue sur $\mathrm { \Delta } ] 0 , + \infty [$ ; de plus , pour tout $t \in ] 0 , + \infty [$ on a 

$$
f _ {x} (t) = \exp \bigl ((x - 1) \ln (t) - t \bigr).
$$

1 - Déterminer l'ensemble de définition de la fonction r revient à détermi ner l'ensemble des réels x pour lesquels l'intégrale généralisée $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t } \ t ^ { x - 1 }$ dt converge. Comme $f _ { x }$ est continue sur $| 0 , + \infty [ ,$ cette fonction est localement intégrable sur cet intervalle. La nature de l 'intégrale généralisée $\int _ { 0 } ^ { + \infty } \mathrm { e } ^ { - t } t ^ { x - 1 }$ dt est donc liée au comportement de $f _ { x }$ aux deux bornes 0 et +o de l'intervalle d'intégration. 

On a $\begin{array} { r } { f _ { x } ( t ) \ \sim \ \frac { 1 } { t ^ { 1 - x } } } \end{array}$ e t l'intégrale d e Riemann $\int _ { 0 } ^ { 1 } { \frac { 1 } { t ^ { \alpha } } }$ dt converge si et seulement si $\alpha < 1 ,$ voir p. 976. On en déduit que l'intégrale généralisée $\begin{array} { r l } { \int _ { 0 } ^ { 1 } f _ { x } ( t ) } \end{array}$ dt converge si et seulement si $x > 0$ 

Pour montrer que l'intégrale généralisée $\textstyle \int _ { 1 } ^ { + \infty } f _ { x } ( t )$ dt converge pour tout $x \in \mathbb { R } _ { + } ^ { * }$ nous allons avoir recours à la proposition 19.7 et montrer que pour tout $\begin{array} { r } { x \dot { } \in \mathbb { R } _ { + } ^ { * } \operatorname* { l i m } _ { t  + \infty } t ^ { 2 } f _ { x } ( t ) = 0 } \end{array}$ . Pour $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
t ^ {2} f _ {x} (t) = t ^ {x + 1} \mathrm{e} ^ {- t} = \exp \bigl ((x + 1) \ln (t) - t \bigr) = \exp \left(t \left((x + 1) \ln (t) / t - 1\right)\right).
$$

Comme lim $\smash { t \to + \infty \ln ( t ) / t } = 0 ,$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { t  + \infty } ( ( x + 1 ) \ln ( t ) / t - 1 ) = - 1 } \end{array}$ et $\begin{array} { r } { \operatorname* { l i m } _ { t  + \infty } t ( ( x + 1 ) \ln ( t ) / t - 1 ) = - \infty } \end{array}$ . Comme lim $\iota _ { u  - \infty } \mathbf { e } ^ { u } = 0 ,$ , on en conclut que $\begin{array} { r } { \operatorname* { l i m } _ { t  + \infty } t ^ { 2 } f _ { x } ( t ) = 0 } \end{array}$ . Finalement , comme l'intégrale généralisée $\int _ { 1 } ^ { + \infty } { \frac { 1 } { t ^ { 2 } } }$ dt converge, la proposition 1 9 . 7 indique que $\textstyle \int _ { 1 } ^ { + \infty } f _ { x } ( t )$ dt converge également . On en conclut que l'intégrale généralisée $\int _ { 0 } ^ { + \infty } f _ { x } ( t )$ dt converge quel que soit $x \in \mathbb { R } _ { + } ^ { * }$ . L'ensemble de définition de la fonction f est donc $\mathbb { R } _ { + } ^ { * }$ 

2 - Pour $x \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
\Gamma (x + 1) = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} t ^ {x} \mathrm{d} t.
$$

Cette intégrale généralisée est convergente. Intégrons par parties 

$$
\begin{array}{c c} u: t \longmapsto t ^ {x} & v: t \longmapsto - \mathrm{e} ^ {- t} \\ u ^ {\prime}: t \longmapsto x   t ^ {x - 1} & v ^ {\prime}: t \longmapsto \mathrm{e} ^ {- t}. \end{array}
$$

La fonction $u \times v$ admet pour limite 0 en $0 ^ { + }$ et en +o donc 

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} t ^ {x} \mathrm{d} t = \left[ - e ^ {- t} t ^ {x} \right] _ {0} ^ {+ \infty} + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} x t ^ {x - 1} \mathrm{d} t = x \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} t ^ {x - 1} \mathrm{d} t = x \Gamma (x).
$$

On a donc établi que $\Gamma ( x + 1 ) = x \Gamma ( x )$ pour tout réel $x \in ] 0 , + \infty [ .$ 

Vérifions à l'aide d'un raisonnement par récurrence que pour tout $\boldsymbol { n } \in \mathbb { N } ^ { * }$ , on a $\Gamma ( n ) = ( n - 1 ) !$ ! . La relation est vraie pour $n = 1$ puisque 

$$
\Gamma (1) = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} \mathrm{d} t = \left[ - \mathrm{e} ^ {- t} \right] _ {0} ^ {+ \infty} = 1 = 0!.
$$

Supposons l a relation vraie pour u n entier n donné. On a alors 

$$
\Gamma (n + 1) = n \Gamma (n) = n (n - 1)! = n!.
$$

L a récurrence est achevée 

3 - Considérons pour tout $t \in \mathbb { R } _ { + } ^ { * }$ fixé, l'application $g _ { t } : x \in \mathbb { R } _ { + } ^ { * } \mapsto t ^ { x - 1 }$ . Cette application est de classe ${ \mathcal { C } } ^ { \infty }$ sur $\mathbb { R } _ { + } ^ { * }$ et 

$$
g _ {t} ^ {\prime \prime}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto (\ln (t)) ^ {2} t ^ {x - 1}.
$$

La dérivée seconde de $g _ { t }$ est donc une application positive. D'après la proposi tion $1 6 . 1 3 \mathrm { ~ p } . \ 7 7 6$ , on en déduit que $g _ { t }$ est une application convexe sur $\mathbb { R } _ { + } ^ { * }$ 

Vérifions maintenant que r est une application convexe sur $\mathbb { R } _ { + } ^ { * }$ . On ne peut pas utiliser le même raisonnement que pour $g _ { t }$ car nous ne savons pas si r est dérivable et nous ne connaissons de toute façon pas sa dérivée. On est $\lambda \in [ 0 , 1 ]$ et $( x , y ) \in \mathbb { R } _ { + } ^ { * }$ ; on a 

$$
\Gamma (\lambda x + (1 - \lambda) y) = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} g _ {t} (\lambda x + (1 - \lambda) y) \mathrm{d} t
$$

et comme $g _ { t }$ est convexe sur $\mathbb { R } _ { + } ^ { * }$ , on a 

$$
g _ {t} (\lambda x + (1 - \lambda) y) \leqslant \lambda g _ {t} (x) + (1 - \lambda) g _ {t} (y).
$$

On en déduit que 

$$
\begin{array}{l} \Gamma (\lambda x + (1 - \lambda) y) \leqslant \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} \left(\lambda g _ {t} (x) + (1 - \lambda) g _ {t} (y)\right) \mathrm{d} t \\ = \lambda \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} g _ {t} (x) \mathrm{d} t + (1 - \lambda) \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t} g _ {t} (y) \mathrm{d} t \\ = \lambda \Gamma (x) + (1 - \lambda) \Gamma (y). \end{array}
$$

La fonction r est donc convexe sur $\mathbb { R } _ { + } ^ { * }$ 

4 - Puisque r est continue en 1 , on a 

$$
\lim _ {x \to 0} \Gamma (x + 1) = \Gamma (1) = 1.
$$

On en déduit que $\Gamma ( x + 1 ) \underset { 0 } { \sim } 1$ . Par ailleurs pour tout $x \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
\Gamma (x) = \frac {\Gamma (x + 1)}{x}.
$$

On déduit de ces deux résultats que 

$$
\Gamma (x) \underset {0 ^ {+}} {\sim} \frac {1}{x}.
$$

La fonction r est une fonction reconnue de MAPLE sous le nom GAMMA . Illustrons avec MAPLE les résultats établis au cours de cet exercice 

> plot ( [GAMMA (x) , 1 /x] , x=O . . 8 , y=O . . 1 0 ) ; 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/d3e1aecef483d11895f254ca5e98ea9bf108663a6b864390dbcb0eb3aea26aa8.jpg)



La figure représente la fonction r ainsi que la fonction $\textstyle x \mapsto { \frac { 1 } { x } }$


## Solution de l'exercice 9

1 - Considérons pour $x \in \mathbb { R } \operatorname { f i x } \acute { \mathbf { e } }$ , la fonction $f _ { x } : t \mapsto { \frac { \sin ^ { 2 } ( t x ) } { t ^ { 2 } } }$ . Pour tout réel $x ,$ cette fonction est prolongeable par continuité en 0 puisque 

$$
\lim _ {t \to 0} f _ {x} (t) = \lim _ {t \to 0} x ^ {2} \left(\frac {\sin (t x)}{t x}\right) ^ {2} = x ^ {2} \lim _ {u \to 0} \left(\frac {\sin (u)}{u}\right) ^ {2} = x ^ {2}.
$$

On en déduit que $f _ { x }$ est Riemann intégrable sur $[ 0 , b ]$ pour tout réel b stricte ment positif. Par ailleurs , pour tout réel x on a 

$$
| f _ {x} (t) | \leqslant \frac {1}{t ^ {2}}
$$

et l 'intégrale généralisée $\int _ { b } ^ { + \infty } 1 / t ^ { 2 }$ dt converge, voir p. 976. Le théorème 19.4 indique que l'intégrale généralisée $\int _ { 0 } ^ { + \infty } f _ { x } ( t )$ dt est (absolument) convergente pour tout réel x. La fonction $F$ est donc définie sur R 

Considerons pour $x \in \mathbb { R }$ fixe, la fonct10n $g _ { x } : t \mapsto { \frac { \sin ^ { 2 } ( t x ) } { t ^ { 2 } ( 1 + t ^ { 2 } ) } }$ . Il s ' agit de la fonction nulle si $x = 0$ et pour tout $x \in \mathbb { R } ^ { * }$ , cette fonction est prolongeable par continuité en 0 en posant $g _ { x } ( 0 ) = x ^ { 2 }$ puisque sin $( u ) \underset { 0 } { \sim } u , 1 + t ^ { 2 } \underset { 0 } { \sim } 1$ et par conséquent 

$$
g _ {x} (t) \underset {0} {\sim} \frac {(t x) ^ {2}}{t ^ {2}} = x ^ {2}.
$$

On en déduit que $g _ { x }$ est Riemann intégrable sur [ü, b] pour tout réel b strictement positif. Par ailleurs , pour tout réel x on a 

$$
| g _ {x} (t) | \leqslant \frac {1}{(1 + t ^ {2}) t ^ {2}} \leqslant \frac {1}{t ^ {2}}
$$

et l'intégrale généralisée $\int _ { b } ^ { + \infty } 1 / t ^ { 2 }$ dt converge. Le théorème 19.4 indique que $\int _ { 0 } ^ { + \infty } g _ { x } ( t )$ dt est (absolument) convergente pour tout réel x. La fonction $G$ est donc définie sur R 

Les fonctions $F$ et $G$ sont paires puisque 

$$
\begin{array}{r l} & {F (- x) = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (- t x)}{t ^ {2}} \mathrm{d} t = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (t x)}{t ^ {2}} \mathrm{d} t = F (x)} \\ {\mathrm{et}} & {G (- x) = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (- t x)}{t ^ {2} (1 + t ^ {2})} \mathrm{d} t = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (t x)}{t ^ {2} (1 + t ^ {2})} \mathrm{d} t = G (x).} \end{array}
$$

2 - Supposons $x > 0$ et considérons le changement de variable défini par la bijection $\phi : t \in [ 0 , + \infty [ \mapsto t x \in [ 0 , + \infty [$ de classe ${ \mathcal { C } } ^ { 1 }$ . D 'après la proposition 1 9 . 2 , on a 

$$
\begin{array}{r l} & {F (x) = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (t x)}{t ^ {2}} \mathrm{d} t = x \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (\phi (t))}{\phi (t) ^ {2}} \phi^ {\prime} (t) \mathrm{d} t} \\ & {\qquad = x \int_ {0} ^ {+ \infty} \frac {\sin^ {2} (u)}{u ^ {2}} \mathrm{d} u = x F (1).} \end{array}
$$

On a donc $F ( x ) = | x | F ( 1 )$ pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ . Par ailleurs $F ( 0 ) = 0 = 0 \times F ( 1 )$ Puisque $F$ est une application paire, pour $x < 0$ o n obtient 

$$
F (x) = F (- \underbrace {(- x)} _ {> 0}) = F (- x) = - x   F (1) = | x |   F (1).
$$

La relation $F ( x ) = | x | F ( 1 )$ est donc vraie pour tout réel x . 

3 - Pour tout $x \in \mathbb { R }$ e t pour tout $t \in [ 0 , + \infty ]$ on a 

$$
f _ {x} (t) - g _ {x} (t) = \frac {\sin^ {2} (t x)}{t ^ {2}} - \frac {\sin^ {2} (t x)}{t ^ {2} (1 + t ^ {2})} = \frac {\sin^ {2} (t x)}{1 + t ^ {2}}.
$$

Puisque $0 \leqslant \sin ^ { 2 } ( t x ) \leqslant 1$ , on en déduit que 

$$
0 \leqslant f _ {x} (t) - g _ {x} (t) \leqslant \frac {1}{1 + t ^ {2}}
$$

puis , d'après la proposition 1 8 . 4 , p. 899, que 

$$
0 \leqslant \int_ {0} ^ {+ \infty} (f _ {x} (t) - g _ {x} (t)) \mathrm{d} t \leqslant \int_ {0} ^ {+ \infty} \frac {1}{1 + t ^ {2}} \mathrm{d} t.
$$

Comme $\int _ { 0 } ^ { + \infty } \frac { 1 } { 1 + t ^ { 2 } } ~ \mathrm { d } t = \Big [ \arctan ( t ) \Big ] _ { 0 } ^ { + \infty } = \pi / 2 ,$ , on obtient la relation 

$$
0 \leqslant F (x) - G (x) \leqslant \frac {\pi}{2} \quad \forall x \in \mathbb {R}.
$$

Puisque $F ( x ) = \left| x \right| F ( 1 )$ , on a pour $x \in ] 0 , + \infty [$ 

$$
0 \leqslant 1 - \frac {G (x)}{x F (1)} \leqslant \frac {\pi}{2 x F (1)}.
$$

D 'après le théorème d'encadrement $\begin{array} { r } { \operatorname* { l i m } _ { x \to + \infty } \left( 1 - \frac { G ( x ) } { x F ( 1 ) } \right) = 0 } \end{array}$ et par consé- quent, 

$$
\lim _ {x \rightarrow + \infty} \frac {G (x)}{x F (1)} = 1.
$$

O n e n conclut que $G ( x ) \underset { + \infty } { \sim } x F ( 1 )$ 

Illustrons les résultats obtenus dans cet exercice avec MAPLE. 

```txt
> F:=x-> int(sin(t*x)^2/t^2,t=0..+infinity):
> G:=x-> int(sin(t*x)^2/(t^2*(1+t^2)),t=0..+infinity):
> a:=F(1); 
```

$$
a := \frac {\pi}{2}
$$

On a donc $\begin{array} { r } { F : x \in \mathbb { R } \mapsto \frac { \pi } { 2 } x } \end{array}$ . Traçons les représentations graphiques des fonctions $F$ et G. 

```javascript
> plot([F(x),G(x),a*abs(x)],x=-1..10,color=[blue,red,black],linestyle=[1,1,2],thickness=[1,1,2]); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/ca8849e2b4b5ae2762231123dfcede08e91fcc9772680fddc13969d923579f27.jpg)


On se rend compte que la représentation graphique de la fonction G donnée par MAPLE n'est pas conforme aux propriétés de la fonction G établies dans l'exercice. 

> G ( 2 0 ) ; 

> evalf ( %) ; 

$$
\begin{array}{c} \frac {1}{4} \cosh (4 0) \pi + \frac {3 9}{4} \pi - \frac {1}{4} \pi \sinh (4 0) \\ 0 \end{array}
$$

Le problème observé pour la représentation graphique de G est liée à l'évaluation de la fonction G lorsque les réels sont écrits dans le format à virgule flottante. Dans le format à virgule flottante usuel , les réels cosh ( 40) et sinh ( 40) sont identiques. 

> evalf ( cosh (40 ) ) ; 

$$
\begin{array}{c} 1 7 \\ 1. 1 7 6 9 2 6 3 3 4 \quad 1 0 \end{array}
$$

> evalf ( s inh (40) ) ; 

## 1 . 176926334 10

On peut contourner le problème en imposant à MAPLE d'efectuer les calculs en virgule flottante avec une mantisse élargie. 

> evalf ( cosh (40 ) - sinh (40) , 40 ) ; 

$$
\begin{array}{c} - 1 8 \\ 4. 2 4 8 3 \quad 1 0 \end{array}
$$

> evalf (G (20) , 40 ) ; 

30 . 63052837250048407834737 

## Équations diférentielles linéaires

## 20. 1 Définitions et terminologie

Dans l'étude de nombreux problèmes physiques on est amené à rechercher une fonction inconnue qui est solution d'une équation liant cette fonction à ses dérivées successives . Une relation liant une fonction d'une variable réelle à ses dérivées est appelée une équation diférentielle. Il est d'usage de noter $_ y$ la dont dépend la solution de l'équation diférentielle. L'ordre de dérivation le plus élevé de la fonction inconnue apparaissant dans l'équation diférentielle est appelé ordre de l 'équation diférentielle. D 'une manière générale, une équation diférentielle d'ordre est de la forme 

$$
F \big (t, y (t), y ^ {\prime} (t), \ldots , y ^ {(n - 1)} (t), y ^ {(n)} (t) \big) = 0\tag{E}
$$

où $F$ est une application définie sur un sous-ensemble de $\mathbb { R } ^ { n + 2 }$ et à va.leurs dans JR:.P. 

On appelle solution sur l 'intervalle I de l'équation diférentielle (E) toute application $\phi$ définie sur $I ,$ admettant des dérivées jusqu'à l'ordre n sur I et dont les dérivées successives $\phi ^ { \prime } , \ldots , \phi ^ { ( n ) }$ vérifient pour tout $t \in I$ 

$$
F \big (t, \phi (t), \phi^ {\prime} (t), \ldots , \phi^ {(n - 1)} (t), \phi^ {(n)} (t) \big) = 0.
$$

Exemple Selon la loi de Hooke <sup><2l</sup> , la force f requise pour allonger un ressort de P mètres au-delà de sa longueur au repos est donnée par $f ( \ell ) = k \times \ell$ où $k \in \mathbb { R } _ { + } ^ { * }$ est le coeficient d'élasticité du ressort (exprimé en N/kg) . Considérons un objet de masse m suspendu au ressort et repéré sur un axe vertical orienté vers le bas en convenant que l'origine correspond à la position du ressort au repos , voir la figure 1 . Après avoir été tiré vers le bas puis relâché, la position $y ( t )$ de l'objet en fonction du temps $t ,$ est solution de l'équation diférentielle 

$$
(\mathrm{E} _ {1}) \qquad y ^ {\prime \prime} (t) + \omega^ {2} y (t) = 0,
$$

où $\omega = \sqrt { k / m }$ correspond à l a pulsation propre d u ressort . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/ef54e640f50cc9e3b2331a9bdf4ce3ff10b316cddc3017f8acba95eefe01667b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/07d52ef24745e88564b8987e3acca5703994974d74948398ecc110052dc9b701.jpg)



Fig. 1 Évolution au cours du temps d'une masse m de 0.3 kg suspendue à un ressort $( k \mathrm { ~ = ~ } 5 \mathrm { ~ N / m } )$ étiré depuis sa position d'équilibre de 0.2 m puis relâché avec une vitesse initiale de 2 m/s.


Ici , l 'équation diférentielle est d 'ordre 2 ; c 'est une équation diférentielle qu s 'écrit sous la forme (E) avec 

$$
F: (x _ {0}, x _ {1}, x _ {2}, x _ {3}) \in \mathbb {R} ^ {4} \longmapsto x _ {3} + \omega^ {2} x _ {1} \in \mathbb {R}.
$$

L'application $\phi : t \in \mathbb { R } \mapsto \cos ( \omega t )$ est une solution sur IR'. de l'équation difé- rentielle $\left( \mathbf { E } _ { 1 } \right)$ puisque pour tout $t \in \mathbb { R }$ 

$$
\phi^ {\prime \prime} (t) = - \omega^ {2} \cos (\omega t)
$$

et par conséquent 

$$
\phi^ {\prime \prime} (t) + \omega^ {2} \phi (t) = - \omega^ {2} \cos (\omega t) + \omega^ {2} \cos (\omega t) = 0.
$$

Par un calcul analogue, on peut vérifier que toutes les fonctions de la forme 

$$
t \in \mathbb {R} \longmapsto C _ {1} \cos (\omega t) + C _ {2} \sin (\omega t)
$$

où $C _ { 1 }$ et $C _ { 2 }$ désignent deux constantes réelles, sont solutions de l'équation diférentielle (E 1 ) . 

## Un peu de vocabulaire

.X Par le terme solu tion générale d'une équation diférentielle, on désigne tous les éléments de l'ensemble des solutions . L 'une des solutions de l 'équation dif férentielle est appelée solution particulière. 

.X On appelle courbes intégrales d'une équation diférentielle les courbes repré- sentatives des solutions de cette équation. 

J< Les lois d e l a physique conduisent fréquemment à considérer des équations diférentielles. Toutefois , comme pour l 'exemple précédent, une équation difé- rentielle admet de nombreuses solutions. Autrement dit, l 'équation diférentielle ne sufit pas pour déterminer complètement la solution d'un problème physique. Pour choisir entre les diférentes solutions d 'une équation diférentielle, il faut posséder d'autres données qui dépendent de la nature du problème, par exemple des conditions initiales. Ainsi pour l 'exemple précédent , la solution est déterminée si l 'on impose $\mathrm { \ q u ^ { \prime } \dot { a } }$ l 'instant initial $t = 0$ le ressort est tiré de 20 cm vers le bas puis relâché avec une vitesse ascensionnelle de 2 m/s. On a alors les conditions initiales $y ( 0 ) = 1 / 5$ (car $2 0 \ \mathrm { c m } = 1 / 5 \ \mathrm { m } )$ et $y ^ { \prime } ( 0 ) = - 2$ et il existe une seule solution de l 'équation diférentielle $\left( \operatorname { E } _ { 1 } \right)$ qui satisfait ces deux conditions initiales . Il s'agit de la fonction 

$$
t \in \mathbb {R} \longmapsto \frac {1}{5} \cos (\omega t) - 2 \omega \sin (\omega t).
$$

Cette solution est représentée graphiquement à la figure 1 dans la cas où $k = 5 \ \mathrm { N } / \mathrm { m }$ et $m = 0 . 3$ kg. 

J< On appelle problème de Cauchy, le problème constitué par une équation difé- rentielle d'ordre n et de n conditions initiales portant sur la fonction inconnue et ses dérivées. 

J< Une équation diférentielle est également caractérisée par son caractère linéaire ou non linéaire. L'équation diférentielle 

$$
F \big (t, y (t), y ^ {\prime} (t), \dots , y ^ {(n - 1)} (t), y ^ {(n)} (t) \big) = 0\tag{E}
$$

est dite linéaire lorsque pour $t \in I$ fixé, la fonction 

$$
\left(x _ {1}, \dots , x _ {n + 1}\right) \in \mathbb {R} ^ {n + 1} \longmapsto F (t, x _ {1}, \dots , x _ {n + 1}) \in \mathbb {R} ^ {p}
$$

est une application linéaire <sup><3)</sup> . Dans le cas courant où $p = 1 ,$ , une équation < • ) diférentielle linéaire est de la forme 

$$
c _ {n} (t) y ^ {(n)} (t) + c _ {n - 1} (t) y ^ {(n - 1)} (t) + \ldots + c _ {1} (t) y ^ {\prime} (t) + c _ {0} (t) y (t) = g (t)
$$

où $c _ { 0 } , \ldots , c _ { n }$ et g sont des fonctions réelles d 'une variable réelle. Les fonctions $c _ { 0 } , \ldots , c _ { n }$ sont appelées coeficients de l'équation diférentielle et la fonction g est appelée second membre de l'équation diférentielle. 

Une équation diférentielle linéaire est caractérisée par les deux propriétés sui vantes : 

1 . la fonction inconnue y et ses dérivées sont liées par le biais d'une combinaison ( 5) 1. , <sup>.</sup> meaire ; 

2. les fonctions $c _ { 0 } , \ldots , c _ { n }$ , coeficients de la combinaison linéaire, ne dépendent que de la variable t et pas de l'inconnue y. 

J< Une équation diférentielle linéaire d'ordre est dite normalisée si $c _ { n } = 1$ 

## Exemples

1 . L'équation diférentielle $\left( \operatorname { E } _ { 1 } \right)$ est une équation diférentielle linéaire du second ordre normalisée. On a $c _ { 0 } : t \in \mathbb { R } \mapsto \omega ^ { 2 } , c _ { 1 } : t \in \mathbb { R } \mapsto 0$ et $c _ { 2 } : t \in \mathbb { R } \mapsto 1$ . Elle est dite à coeficients constants car les fonctions $c _ { 0 } , c _ { 1 } , c _ { 2 }$ sont des fonctions constantes. 

2. L'équation diférentielle 2t $y ^ { \prime } ( t ) + y ( t ) = 0$ est une équation diférentielle linéaire du premier ordre qui n 'est pas normalisée. On a $c _ { 0 } : t \in \mathbb { R } \mapsto \mathbb { ~ }$ 1 et $c _ { 1 } : t \in \mathbb { R } \mapsto 2 t$ 

.X Une équation diférentielle qui n'est pas linéaire est dite non linéaire. Par exemple, les équations diférentielles suivantes 

$$
y (t) y ^ {\prime} (t) + 2 y (t) = \mathrm{e} ^ {t}, \qquad y ^ {\prime \prime} (t) + \sin \bigl (y (t) \bigr) = 0, \qquad y ^ {\prime \prime} (t) + y (t) ^ {2} = 0,
$$

sont des équations diférentielles non linéaires. 

L 'étude d'une équation diférentielle inclut l'étude de l'existence d 'une solution. Nous n'aborderons pas cet aspect de manière générale. Pour les équations diférentielles que nous étudierons , l'existence de solutions résultera de leurs calculs . Nous nous restreindrons dans ce livre à l'étude des équations diférentielles linéaires du premier ordre et des équations diférentielles linéaires du second ordre à coeficients constants. 

## 20.2 Équations diférentielles linéaires du premier ordre

Dans l'étude théorique des équations diférentielles linéaires du premier ordre que nous allons efectuer, nous considérerons des équations diférentielles normalisées. Nous nous intéresserons d'abord aux équations diférentielles homogènes (c'est-à-dire dont le second membre est nul) puis aux équations diférentielles non homogènes . 

## 20.2.1 Normalisation d'une équation diférentielle

Soient I un intervalle non vide de IR et $c _ { 1 } , c _ { 0 } , g$ trois applications continues de I dans R On suppose que l'application $c _ { 1 }$ n'admet qu'un nombre fini de zéros dans J. L'équation diférentielle linéaire du premier ordre 

$$
c _ {1} (t) y ^ {\prime} (t) + c _ {0} (t) y (t) = g (t)\tag{E}
$$

admet pour forme normalisée l'équation diférentielle linéaire du premier ordre 

$$
\left(\mathrm{E} _ {N}\right) y ^ {\prime} (t) + \frac {c _ {0} (t)}{c _ {1} (t)} y (t) = \frac {g (t)}{c _ {1} (t)}.
$$

L'équation diférentielle (E) est définie pour tout $t \in I$ alors que l'équation diférentielle $\left( \operatorname { E } _ { N } \right)$ n'est définie que pour les valeurs de t pour lesquelles $c _ { 1 }$ ne s'annule pas . Si l'application $c _ { 1 }$ ne s'annule pas sur $I ,$ les équations diférentielles (E) et $\left( \mathbb { E } _ { N } \right)$ sont toutes les deux définies sur I et équivalentes. Par contre, s i l'application $c _ { 1 }$ admet des zéros, l 'équation diférentielle $\left( \mathbb { E } _ { N } \right)$ n 'est pas dé- finie sur tout l'intervalle I mais sur un sous-ensemble J de I. Remarquons que toute solution de l 'équation diférentielle (E) est solution de l 'équation difé- rentielle $\left( \mathbb { E } _ { N } \right)$ sur le sous-ensemble J de I où celle-ci est définie. Par contre, une fois obtenues les solutions de l'équation $\left( \mathbb { E } _ { N } \right)$ sur $J ,$ se pose le problème d'établir s 'il existe une solution sur I à l 'équation diférentielle (E) . 

Supposons , pour simplifier<sup>c61</sup> que l'application $c _ { 1 }$ s'annule en une valeur $t _ { 0 }$ et une seule appartenant à l'intérieur de I. Désignons par $I _ { 1 }$ l 'intervalle $] - \infty , t _ { 0 } [ \cap I$ et par $I _ { 2 }$ l 'intervalle $\big | t _ { 0 } , + \infty \big [ \cap I$ 

Dans ce cas, l'étude de l'existence d'une solution sur I à l'équation diférentielle (E) consiste à déterminer s 'il existe une application $\phi$ de I dans IR, 

1 . dérivable sur I, 

2 . dont la restriction à l 'intervalle $I _ { 1 }$ soit solution de $\left( \mathbb { E } _ { N } \right)$ considérée sur $I _ { 1 }$ 

3 . dont la restriction à l 'intervalle $I _ { 2 }$ soit solution de $\left( \mathbb { E } _ { N } \right)$ considérée sur $I _ { 2 }$ 

Les deux dernières conditions impliquent que $\phi$ est solution de l'équation dif-$I _ { 1 }$ $I _ { 2 }$ $c _ { 0 } , c _ { 1 }$ et $g$ sont continues sur I et que $c _ { 1 }$ ne s'annule pas sur $I _ { 1 }$ et sur $I _ { 2 }$ , la dérivée de l'application $\phi$ qui est donnée en tout $t \in I _ { 1 } \cup I _ { 2 }$ par 

$$
\phi^ {\prime} (t) = \frac {g (t) - c _ {0} (t) \phi (t)}{c _ {1} (t)},\tag{1}
$$

est continue sur $I _ { 1 }$ e t $I _ { 2 }$ . L'application $\phi$ est donc d e classe $\mathcal { C } ^ { 1 }$ sur $I _ { 1 }$ e t sur $I _ { 2 }$ ; l'application $\phi ^ { \prime }$ admet par conséquent une limite à droite et à gauche en $t _ { 0 }$ Comme lim $\iota _ { t  t _ { 0 } } c _ { 1 } ( t ) = 0 ,$ , la relation ( 1 ) indique qu'étant donné que $\phi ^ { \prime }$ admet une limite à droite et à gauche en $t _ { 0 }$ , on doit nécessairement avoir 

$$
\lim _ {t \to t _ {0}} \left(g (t) - c _ {0} (t) \phi (t)\right) = 0 \quad \mathrm{i.e.} \quad g (t _ {0}) - c _ {0} (t _ {0}) \phi (t _ {0}) = 0.
$$

L'application $\phi$ vérifie donc la relation $c _ { 0 } ( t _ { 0 } ) \phi ( t _ { 0 } ) = g ( t _ { 0 } )$ et comme $c _ { 1 } ( t _ { 0 } ) = 0$ elle vérifie aussi la relation $c _ { 1 } ( t _ { 0 } ) y ^ { \prime } ( t _ { 0 } ) + c _ { 0 } ( t _ { 0 } ) \phi ( t _ { 0 } ) = g ( t _ { 0 } )$ . Cela signifie que $\phi$ est solution de l'équation diférentielle (E) en $t _ { 0 }$ 

O n retiendra l e résultat suivant : toute application qui est dérivable sur I et qui satisfait l 'équation diférentielle normalisée $\left( \operatorname { E } _ { N } \right)$ sur $I _ { 1 }$ et sur $I _ { 2 }$ est solution c s i sur I de l'équation diférentielle (E) . 

L 'étude d'une équation diférentielle non normalisée sur un intervalle I consiste donc 

<sub>-</sub> à normaliser cette équation diférentielle et à résoudre <sup><</sup>9J l'équation diférentielle normalisée sur chaque sous-intervalle $I _ { 1 } , \ldots , I _ { q }$ où elle est définie ; 

<sub>-</sub> à déterminer les applications de I dans $\mathbb { R } ,$ dérivables sur $I ,$ qui coïncident sur chaque sous-intervalle $I _ { 1 } , \ldots , I _ { q }$ avec une solution de l'équation diférentielle normalisée. 

Exemple L 'équation diférentielle linéaire du premier ordre 

$$
(\mathrm{E} _ {2}) 2 t y ^ {\prime} (t) + y (t) = 0
$$

admet pour équation normalisée associée l'équation diférentielle 

$$
(\mathrm{E} _ {2, N}) y ^ {\prime} (t) + \frac {1}{2 t} y (t) = 0.
$$

L 'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ est définie pour $t \in \mathbb { R }$ alors que l 'équation diférentielle $\left( \operatorname { E } _ { 2 , N } \right)$ est définie pour $t \in \mathbb { R } ^ { * }$ . On recherchera dans un premier temps les solutions de $\left( \operatorname { E } _ { 2 , N } \right)$ sur chacun des intervalles $] 0 , + \infty [ \mathrm { \ e t \ } ] - \infty , 0 [$ [. On étudiera ensuite l'existence d'applications $\phi$ de lR dans JR, dérivables sur lR qui coïncident sur chacun des intervalles $] - \infty , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ avec des solutions de l'équation diférentielle $\left( \operatorname { E } _ { 2 , N } \right)$ . Les détails de la résolution sont donnés page 1 0 1 6 . 

Nous nous intéresserons dans c e qui suit uniquement à l'étude des équations diférentielles normalisées . 

## 20.2.2 Équations diférentieles homogènes

DÉFINITION 20.1 Soient I un intervalle de lR et a une application continue sur I. On appelle équation diférentielle linéaire homogène du premier ordre une équation diférentielle de la forme 

$$
(\mathrm{E} _ {0}) \qquad y ^ {\prime} (t) + a (t)   y (t) = 0.
$$

On dit que l 'application $\phi$ est solution de $\left( \mathbf { E } _ { 0 } \right)$ sur l 'intervalle I si $\phi$ est dérivable sur I et si 

$$
\forall t \in I \qquad \phi^ {\prime} (t) + a (t) \phi (t) = 0.
$$

Remarque La fonction nulle est solution de l 'équation diférentielle linéaire homogène du premier ordre $\left( \mathbf { E } _ { 0 } \right)$ 

Nous avons v u page 1 0 1 0 qu'une équation diférentielle pouvait admettre une infinité de solutions. Nous allons , dans les deux résultats qui suivent , caracté- riser l 'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ des solutions de l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ 

Rappelons que l'ensemble $\mathcal { A } ( I , \mathbb { R } )$ des applications de I dans � est un �-espace vectoriel (voir la proposition 1 3 . 2 , page 588 et l'exemple de la page 312) L'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ des solutions de l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ est un sous-espace <sup>•</sup> <sup>{ 10)</sup> vectoriel de $\mathbf { \nabla } A ( I , \mathbb { R } )$ . En efet , 

<sub>-</sub> d'une part l'application nulle étant solution l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ l'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ n 'est pas vide ; 

- d'autre part , si $\phi _ { 1 }$ et $\phi _ { 2 }$ désignent deux solutions de $\left( \operatorname { E } _ { 0 } \right)$ et $\mu _ { 1 }$ et $\mu _ { 2 }$ deux réels alors l'application $\mu _ { 1 } \phi _ { 1 } + \mu _ { 2 } \phi _ { 2 }$ est dérivable sur I et on a 

$$
(\mu_ {1} \phi_ {1} + \mu_ {2} \phi_ {2}) ^ {\prime} + a (\mu_ {1} \phi_ {1} + \mu_ {2} \phi_ {2}) = \mu_ {1} (\phi_ {1} ^ {\prime} + a \phi_ {1}) + \mu_ {2} (\phi_ {2} ^ {\prime} + a \phi_ {2}) = 0
$$

ce qui indique que $\mu _ { 1 } \phi _ { 1 } + \mu _ { 2 } \phi _ { 2 }$ est solution de l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ Ainsi, toute combinaison linéaire d 'éléments de $\scriptstyle { \mathcal { S } } _ { 0 }$ appartient à $\scriptstyle { \mathcal { S } } _ { 0 }$ 

On a donc établi<sup>< 1</sup> <sup>1 J</sup> la proposition suivante. 

PROPOSITION 20.1 L'ensemble $S_0$ des solutions de l'équation différentielle $(\mathrm{E}_0)$ est un espace vectoriel sur $\mathbb{R}$ . 

Le théorème suivant explicite les éléments de l'espace vectoriel $\scriptstyle { \mathcal { S } } _ { 0 }$ , autrement dit fournit la forme des solutions de l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ 

THEORÈME 20.1 L'ensemble $S_0$ des solutions de l'équation différentielle $(\mathrm{E}_0)$ sur I est donné par $\mathcal{S}_0 = \{t \in I \mapsto \kappa e^{-A(t)} \mid \kappa \in \mathbb{R}\}$ où A désigne une primitive de a sur I.
Il s'agit d'un R-espace vectoriel de dimension 1. 

Démonstration Commençons par remarquer que l'application a étant conti-$t \in I$ on ait $ { \mathbf { e } } ^ { - A ( t ) } \neq 0$ justifie les équivalences suivantes : 

$$
\begin{array}{r c l l} \phi \in \mathcal {S} _ {0} & \Longleftrightarrow & \forall t \in I & \phi^ {\prime} (t) + a (t) \phi (t) = 0 \\ & \Longleftrightarrow & \forall t \in I & \mathrm{e} ^ {A (t)} \phi^ {\prime} (t) + a (t) \mathrm{e} ^ {A (t)} \phi (t) = 0 \\ & \Longleftrightarrow & \forall t \in I & (\mathrm{e} ^ {A (t)} \phi (t)) ^ {\prime} = 0 \\ & \Longleftrightarrow & \exists \kappa \in \mathbb {R} & \forall t \in I \quad \mathrm{e} ^ {A (t)} \phi (t) = \kappa \\ & \Longleftrightarrow & \exists \kappa \in \mathbb {R} & \forall t \in I \quad \phi (t) = \kappa \mathrm{e} ^ {- A (t)}. \end{array}
$$

On a donc bien ${ \mathcal { S } } _ { 0 } = \left\{ t \in I \mapsto \kappa \mathrm { e } ^ { - A ( t ) } \ \Big | \ \kappa \in \mathbb { R } \right\}$ 

Nous avons démontré, voir la proposition 20 . 1 , que $\scriptstyle { \mathcal { S } } _ { 0 }$ est un �-espace vectoriel. L'expression des éléments de $\scriptstyle { \mathcal { S } } _ { 0 }$ obtenue dans la première partie de cette démonstration indique que l'application $t \in I \mapsto \mathrm { e } ^ { - A ( t ) }$ est génératrice et cette application est non nulle. On en conclut que la dimension du �-espace vecto riel $\scriptstyle { \mathcal { S } } _ { 0 }$ est égale à 1 . 0 

## Remarques

1 . Le théorème 20. 1 indique que l'espace vectoriel $\scriptstyle { \mathcal { S } } _ { 0 }$ est de dimension 1 et qu'un générateur de ${ { \mathcal { S } } _ { 0 } }$ est l'application $g _ { 0 } : t \in I \mapsto \mathrm { e } ^ { - A ( t ) }$ . L'application $t \in I \mapsto \kappa \mathrm { e } ^ { - A ( t ) }$ où "' désigne un réel, est appelée solution générale de l'équation diférentielle (Eo ) . 

2 . On déduit également du théorème 20. 1 qu'il existe une unique solution cjJ à l 'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ qui prend une valeur donnée $\zeta _ { 0 } \in \mathbb { R }$ en $t _ { 0 } \in I$ fixé, c'est-à-dire telle que 

$$
y (t _ {0}) = \zeta_ {0}.
$$

Cette solution correspond à la valeur $\zeta _ { 0 } \mathsf { e } ^ { A ( t _ { 0 } ) }$ de la constante K dans le théorème 20. 1 . 

## Exemples

1 . Reprenons l'exemple de la page 1014 et déterminons sur chacun des intervalles $] - \infty , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ la solution générale de l'équation diférentielle 

$$
(\mathrm{E} _ {2, N}) y ^ {\prime} (t) + \frac {1}{2 t} y (t) = 0.
$$

Une primitive d e l'application $a : t \in \mathbb { R } ^ { * } \mapsto \textstyle { \frac { 1 } { 2 t } }$ sur chacun des 2 intervalles $] - \infty , 0 [ \mathrm { \ e t \ } ] 0 , + \infty [$ est 

$$
A: t \longmapsto \frac {1}{2} \ln (| t |).
$$

On a $\mathrm { e } ^ { - A ( t ) } = 1 / \sqrt { | t | }$ et d'après le théorème 20 . 1 , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 2 , N } \right)$ est , sur chacun des 2 intervalles $] - \infty , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ considérés séparément 

$$
\phi_ {0}: t \longmapsto \frac {\kappa}{\sqrt {| t |}}, \quad \kappa \in \mathbb {R}.
$$

En d'autres termes , sur l'intervalle $] - \infty , 0 [ $ , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 2 , N } \right)$ est $\phi _ { 0 , 1 } : t \in \bar { | } - \infty , 0 | \mapsto \kappa _ { 1 } / \sqrt { - t }$ avec $\kappa _ { 1 } ~ \in ~ \mathbb { R }$ et sur l'intervalle $| 0 , + \infty [ ,$ , la solution générale est $\phi _ { 0 , 2 } : t \in ] 0 , + \infty [ \mapsto \kappa _ { 2 } / \sqrt { t }$ avec $\kappa _ { 2 } \in \mathbb { R }$ 

Considérons à présent sur � l'équation diférentielle 

$$
(\mathrm{E} _ {2}) 2 t y ^ {\prime} (t) + y (t) = 0
$$

dont $\left( \operatorname { E } _ { 2 , N } \right)$ correspond à la forme normalisée. Comme les applications $\phi _ { 0 , 1 }$ et $\phi _ { 0 , 2 }$ ne sont pas bornées en 0 si $\kappa _ { 1 }$ et $\kappa _ { 2 }$ ne sont pas nuls , la seule application dérivable sur � qui puisse coïncider sur chacun des intervalles $] - \infty , 0 [ \operatorname { e t } ] 0 , + \infty [$ avec une solution de l'équation diférentielle $\left( \operatorname { E } _ { 2 , N } \right)$ est l 'application nulle . O n en déduit que l'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ admet pour unique solution sur � l'application nulle. 

2. Considérons sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ l 'équation diférentielle linéaire du premier ordre ho mogène et normalisée 

$$
(\mathrm{E} _ {3}) y ^ {\prime} (t) + \frac {y (t)}{\tan (t)} = 0.
$$

L'application $a : t \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto ~ 1 / \tan ( t )$ est continue sur $| 0 , { \frac { \pi } { 2 } } |$ et une de ses primitives es $, ^ { ( 1 3 ) } A : t \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto \ln ( \sin ( t ) )$ . D 'après le théorème 20. 1 , la solution générale de l'équation diférentielle (E<sub>3</sub> ) est l'application 

$$
t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {\kappa}{\sin (t)}, \quad \kappa \in \mathbb {R}, \quad \text { car } \quad e ^ {- \ln (\sin (t))} = \frac {1}{\sin (t)}.
$$

Il y a une unique solution qui prend la valeur 1 en $\frac { \pi } { 4 }$ <sub>·</sub> Il s'agit de l'application 

$$
t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {1}{\sqrt {2} \sin (t)}.
$$

En pratique lorsque l'on doit intégrer une équation diférentielle de la forme $y ^ { \prime } ( t ) + a ( t ) y ( t ) = 0$ où a est une application continue sur un intervalle $I ,$ on peut écrire de manière formelle : 

$$
\ll \frac {y ^ {\prime} (t)}{y (t)} = - a (t) \quad \mathrm {d^ {\prime} o\dot {u}} \quad \ln (y (t)) = - A (t) + C
$$

avec $C \in \mathbb { R }$ et $A ( t ) = \int a ( t )$ dt. La solution est donc 

$$
y (t) = \kappa \exp (- A (t)) \quad \text {   où   } \kappa = \exp (C). \quad \gg
$$

Cette présentation du calcul est j ustifiée par le fait que les solutions de l'équation diférentielle (autre que la solution nulle) ne s'annulent j amais sur I. Signalons qu'une telle présentation du calcul serait incorrecte si la fonction a possédait des points de discontinuité sur I . 

## 20.2.3 Équations diférentielles non homogènes

DÉFINITION 20.2 Soient I un intervalle de � et a, b deux applications continues sur I. On appelle équation diférentielle linéaire non homogène du premier ordre, une équation diférentielle de la forme 

$$
\text {(E)} \quad y ^ {\prime} (t) + a (t)   y (t) = b (t).
$$

$O n$ dit que l 'application $\phi$ est solution de (E) sur l 'intervalle I si $\phi$ est dérivable sur I et si 

$$
\forall t \in I \qquad \phi^ {\prime} (t) + a (t)   \phi (t) = b (t).
$$

On appelle équation diférentielle homogène associée à (E) l 'équation diférentielle 

$$
\left(\mathrm{E} _ {0}\right) y ^ {\prime} (t) + a (t) y (t) = 0.
$$

Rappelons que l 'on appelle solution particulière de l 'équation diférentielle (E) , une solution , quelle qu 'elle soit , de (E) . Cette terminologie $\mathbf { s } ^ { \prime }$ oppose à celle de solution générale de l 'équation diférentielle (E) qui désigne l'expression « générale » que prennent toutes les solutions de (E) . Le théorème qui suit indique que la solution générale de l'équation diférentielle (E) est la somme de la solution générale de l'équation diférentielle homogène $\left( \operatorname { E } _ { 0 } \right)$ associée à (E) et d 'une solution particulière de (E) . 

THÉORÈME 20.2 Soient $\phi _ { 1 }$ une solution particulière sur I de l 'équation $d i f -$ férentielle (E) et A une primitive de a sur I . L 'ensemble S des solutions de l 'équation diférentielle (E) est 

$$
\mathcal {S} = \left\{t \in I \mapsto \kappa \mathrm{e} ^ {- A (t)} + \phi_ {1} (t) \mid \kappa \in \mathbb {R} \right\}.
$$

Démonstration Pour $\kappa \in \mathbb { R } .$ , notons $\phi _ { 0 , \kappa } : t \in I \mapsto \kappa \mathrm { e } ^ { - A ( t ) }$ ; il s ' agit de la $\left( \mathbf { E } _ { 0 } \right)$ associée à (E) . Désignons momentanément par $\tau$ l'ensemble $\left\{ t \in I \mapsto \phi _ { 0 , \kappa } ( t ) + \phi _ { 1 } ( t ) \ | \ \kappa \in \mathbb { R } \right\}$ Démontrer le théorème 20.2 revient à établir que l'ensemble S des solutions de l'équation diférentielle (E) est égal à $\tau$ 

� Montrons que $\tau \subset S ,$ c'est-à-dire montrons que que tout élément de $\tau$ est une solution de l'équation diférentielle (E) . Tout élément de $\tau$ s'écrit $\psi =$ $\phi _ { 0 , \kappa } + \phi _ { 1 }$ avec $\kappa \in \mathbb { R }$ et est dérivable sur I car $\phi _ { 0 , \kappa }$ et $\phi _ { 1 }$ sont dérivables sur I. D 'autre part , on a 

$$
\psi^ {\prime} + a \psi = (\phi_ {1} + \phi_ {0, \kappa}) ^ {\prime} + a (\phi_ {1} + \phi_ {0, \kappa}) = (\underbrace {\phi_ {1} ^ {\prime} + a \phi_ {1}} _ {= b}) + (\underbrace {\phi_ {0 , \kappa} ^ {\prime} + a \phi_ {0 , \kappa}} _ {= 0}) = b,
$$

donc $\psi$ est solution de (E) . 

$\trianglerighteq$ Montrons à présent que $s \subset \tau$ . Pour cela, considérons une solution $\phi$ de l'équation diférentielle (E) ; l'application $\phi - \phi _ { 1 }$ est dérivable sur I car $\phi$ et $\phi _ { 1 }$ sont dérivables sur I et on a 

$$
(\phi - \phi_ {1}) ^ {\prime} + a (\phi - \phi_ {1}) = (\underbrace {\phi^ {\prime} + a   \phi} _ {= b}) - (\underbrace {\phi_ {1} ^ {\prime} + a   \phi_ {1}} _ {= b}) = 0.
$$

On en déduit que $\phi - \phi _ { 1 }$ est solution de l'équation diférentielle homogène (Eo ) associée à (E) . D 'après le théorème 20. 1 , il existe un réel K tel que 

$$
\forall t \in I \quad \phi (t) - \phi_ {1} (t) = \kappa \mathrm{e} ^ {- A (t)}.
$$

Toute solution $\phi$ de l'équation diférentielle (E) est donc de la forme $\phi : t \in I \mapsto \kappa \mathrm { e } ^ { - A ( t ) } + \phi _ { 1 } ( t )$ . Elle appartient par conséquent à $\tau$ D 

Exemple Considérons sur $\textstyle \left| 0 , { \frac { \pi } { 2 } } \right[$ l'équation diférentielle linéaire du premier ordre normalisée 

$$
(\mathrm{E} _ {4}) \qquad y ^ {\prime} (t) + \frac {y (t)}{\tan (t)} = 2 \cos (t).
$$

Nous avons vu page 1016 que la solution générale de l'équation diférentielle homogène associée à $\left( \operatorname { E } _ { 4 } \right)$ est 

$$
\phi_ {0}: t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {\kappa}{\sin (t)}
$$

où $\kappa \in \mathbb R$ Par ailleurs , l'application $\phi _ { 1 } : t \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto \sin ( t )$ est une solution particulière de $\left( \operatorname { E } _ { 4 } \right)$ puisque 

$$
\forall t \in ] 0, \frac {\pi}{2} [ \phi_ {1} ^ {\prime} (t) + \frac {\phi_ {1} (t)}{\tan (t)} = \cos (t) + \frac {\sin (t)}{\tan (t)} = 2 \cos (t).
$$

On déduit du théorème 20.2 que les solutions de l'équation diférentielle $\left( \operatorname { E } _ { 4 } \right)$ sont toutes les fonctions de la forme 

$$
\phi : t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {\kappa}{\sin (t)} + \sin (t)
$$

où K, désigne un réel. 

Dans l'exemple précédent, nous avons pu trouver assez facilement une solution particulière « évidente » de l 'équation diférentielle $\left( \operatorname { E } _ { 4 } \right)$ , ce qui a permis grâce au théorème 20.2 de déterminer la solution générale de cette équation diférentielle. Dans la plupart des cas on aura cependant des dificultés à trouver une solution particulière « évidente ». On peut toutefois, dans tous les cas , obtenir une solution particulière de l'équation diférentielle 

$$
(\mathrm{E}) \quad y ^ {\prime} (t) + a (t)   y (t) = b (t)
$$

par un calcul de primitives . Notons $\phi _ { 1 }$ l'application définie sur I par $\mathsf { \bar { \phi } } _ { 1 } ( t ) = B ( t ) \mathsf { e } ^ { - A ( t ) }$ où A désigne une primitive de l'application $t \in I \mapsto a ( t )$ et B désigne une primitive de l'application $t \in I \mapsto b ( t ) \mathrm { e } ^ { A ( t ) }$ . Montrons que $\phi _ { 1 }$ est une solution de l 'équation diférentielle (E) . Pour tout $t \in I ,$ , on a 

$$
\begin{array}{r l} & {\phi_ {1} ^ {\prime} (t) = \left(B (t) \mathrm{e} ^ {- A (t)}\right) ^ {\prime} = B ^ {\prime} (t) \mathrm{e} ^ {- A (t)} - A ^ {\prime} (t) B (t) \mathrm{e} ^ {- A (t)}} \\ & {\qquad = b (t) \mathrm{e} ^ {A (t)} \mathrm{e} ^ {- A (t)} - a (t) B (t) \mathrm{e} ^ {- A (t)} = b (t) - a (t) B (t) \mathrm{e} ^ {- A (t)}.} \end{array}
$$

On en déduit que 

$$
\phi_ {1} ^ {\prime} (t) + a (t) \phi_ {1} (t) = b (t) - a (t) B (t) \mathrm{e} ^ {- A (t)} + a (t) B (t) \mathrm{e} ^ {- A (t)} = b (t),
$$

ce qui établit que l'application $\phi _ { 1 }$ est bien une solution particulière de l'équation diférentielle (E) . Le théorème 20.2 peut donc être reformulé de la manière suivante. 

PROPOSITION 2 0 . 2 L 'ensemble des solutions de l 'équation diférentielle (E) sur I est 

$$
\mathcal {S} = \left\{t \in I \mapsto (\kappa + B (t)) \mathrm{e} ^ {- A (t)} \mid \kappa \in \mathbb {R} \right\}
$$

où A désigne une primitive de l 'application $t \in I \mapsto a ( t )$ et B une primitiv de l 'application $t \in I \mapsto b ( t ) \mathrm { e } ^ { A ( t ) }$ , i . e . 

$$
A (t) = \int a (t) \mathrm{d} t \qquad e t \qquad B (t) = \int b (t) \mathrm{e} ^ {A (t)} \mathrm{d} t.
$$

Remarque Le choix de la valeur de la constante dans l 'expression de la primitive A et de B ne modifie pas la forme générale des solutions de l'équation diférentielle (E) donnée par la proposition 20. 2. 

Exemple Considérons sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ l'équation diférentielle 

$$
\left(\mathrm{E} _ {5}\right) \quad y ^ {\prime} (t) + \frac {y (t)}{\tan (t)} = \mathrm{e} ^ {t}.
$$

On a $a : t \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto 1 / \tan ( t )$ et $b : t \in ] 0 , { \frac { \pi } { 2 } } [ \mapsto \operatorname { e } ^ { t }$ . Nous avons vu page 1016 que la solution générale de l 'équation diférentielle homogène associée à $\left( \operatorname { E } _ { 5 } \right)$ est 

$$
\phi_ {0}: t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {\kappa}{\sin (t)}
$$

ou $\kappa \in \mathbb R$ U d . ne pnm1t1ve e a sur $\begin{array} { r } { \left| 0 , { \frac { \pi } { 2 } } \right[ \mathrm { e s t } ^ { ( 1 5 ) } } \end{array}$ 

$$
A (t) = \int a (t) \mathrm{d} t = \int \frac {\cos (t)}{\sin (t)} \mathrm{d} t = \ln (\sin (t))
$$

et on en déduit que pour tout $t \in ] 0 , { \frac { \pi } { 2 } } [$ on a $b ( t ) e ^ { A ( t ) } = { \mathrm { e } } ^ { t } { \mathrm { e } } ^ { \ln ( \sin ( t ) ) } = { \mathrm { e } } ^ { t } \sin ( t )$ Pour obtenir l'expression de $B _ { : }$ , on a recours à une (double) primitivation pa • ( 1 6) <sub>parties</sub> <sub>;</sub> <sub>on</sub> <sub>a</sub> 

$$
B (t) = \int \mathrm{e} ^ {t} \sin (t) \mathrm{d} t = \mathrm{e} ^ {t} \sin (t) - \int \mathrm{e} ^ {t} \cos (t) \mathrm{d} t
$$

et 

$$
\int \mathrm{e} ^ {t} \cos (t) \mathrm{d} t = \mathrm{e} ^ {t} \cos (t) + \int \mathrm{e} ^ {t} \sin (t) \mathrm{d} t = \mathrm{e} ^ {t} \cos (t) + B (t).
$$

On en déduit que 

$$
B: t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {1}{2} \mathrm{e} ^ {t} (\sin (t) - \cos (t)).
$$

D 'après l a proposition 2 0 . 2 , les solutions de l 'équation diférentielle $\left( \operatorname { E } _ { 5 } \right)$ sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ sont toutes les fonctions $\phi$ dont l'expression est 

$$
\phi (t) = \frac {\kappa}{\sin (t)} + \frac {1}{2} \mathrm{e} ^ {t} (\sin (t) - \cos (t)) \frac {1}{\sin (t)} = \frac {\kappa}{\sin (t)} + \frac {1}{2} \mathrm{e} ^ {t} \left(1 - \frac {1}{\tan (t)}\right)
$$

où K désigne un réel. 

Le résultat suivant peut se révéler très utile dans la pratique car il permet de ramener la résolution d'une équation diférentielle au second membre « compliqué » à la résolution de plusieurs équations diférentielles aux seconds membres « plus simples ». 

## PROPOSITION 20.3 (Principe de superposition)

Soient I un intervalle de lR et $a , b _ { 1 } , \ldots , b _ { m }$ des applications continues sur I. Si pour tout $k \in \{ 1 , \ldots , m \}$ , l 'application $\phi _ { k }$ est une solution particulière sur I de l 'équation diférentielle 

$$
y ^ {\prime} (t) + a (t) y (t) = b _ {k} (t)
$$

alors $\begin{array} { r } { \phi = \sum _ { k = 1 } ^ { m } \phi _ { k } } \end{array}$ est une solution particulière sur I de l 'équation diférentielle 

$$
y ^ {\prime} (t) + a (t) y (t) = \sum_ {k = 1} ^ {m} b _ {k} (t).
$$

Démonstration La fonction $\begin{array} { r } { \phi = \sum _ { k = 1 } ^ { m } \phi _ { k } } \end{array}$ est une solution sur I de l'équation diférentielle 

$$
y ^ {\prime} (t) + a (t) y (t) = \sum_ {k = 1} ^ {m} b _ {k} (t)
$$

car pour tout $t \in I ,$ on a 

$$
\left(\sum_ {k = 1} ^ {m} \phi_ {k} (t)\right) ^ {\prime} + a (t) \left(\sum_ {k = 1} ^ {m} \phi_ {k} (t)\right) = \sum_ {k = 1} ^ {m} \left(\phi_ {k} ^ {\prime} (t) + a (t) \phi_ {k} (t)\right) = \sum_ {k = 1} ^ {m} b _ {k} (t).
$$

D 

On peut trouver dificile de retenir l 'expression, donnée à la proposition 20 . 2 , d'une solution particulière pour une équation diférentielle. Nous allons voi qu'il existe un moyen d 'obtenir une solution particulière à travers un processus calculatoire connu sous le nom de méthode de la variation de la constante 

## Méthode de la variation de la constante

Considérons sur I la solution générale $\phi _ { 0 }$ de l'équation diférentielle homogène $\left( \operatorname { E } _ { 0 } \right)$ associée à l'équation diférentielle 

$$
\mathrm{(E)} \quad y ^ {\prime} (t) + a (t)   y (t) = b (t).
$$

D 'après le théorème 20. 1 , cette solution s 'écrit comme le produit d'une constante C et de la fonction $g _ { 0 } : t \in I \mapsto \mathrm { e } ^ { - A ( t ) }$ où $A$ désigne une primitive de a sur I. Nous allons établir qu 'il existe une solution particulière de l 'équation diférentielle (E) de la forme 

$$
\phi_ {1}: t \in I \longmapsto C (t) g _ {0} (t)
$$

où $C$ désigne ici une application dérivable sur I. L'intérêt de la méthode de la variation de la constante, et l'origine de la terminologie employée, est que l'on peut calculer une solution particulière de l 'équation diférentielle (E) en par tant de l'expression de la solution générale de l'équation diférentielle homogène associée à (E) et en remplaçant la constante $C$ par une fonction inconnue $C$ de la variable t. En écrivant que pour que $\phi _ { 1 }$ soit solution de l 'équation difé- rentielle (E) on doit avoir $\phi _ { 1 } ^ { \prime } ( t ) + a ( t ) \phi _ { 1 } ( t ) = b ( t )$ pour tout $t \in I ,$ on obtient une condition sur la dérivée de la fonction C qui permet d'obtenir l'expression de $C$ par un calcul de primitives . 

Justifions la validité de la méthode. S $\phi _ { 1 } = C g _ { 0 }$ est solution de (E) , on a les équivalences suivantes : 

$$
\begin{array}{l l} & \forall t \in I \quad \phi_ {1} ^ {\prime} (t) + a (t)   \phi_ {1} (t) = b (t) \\ \Longleftrightarrow & \forall t \in I \quad \big (C (t)   g _ {0} (t) \big) ^ {\prime} + a (t)   C (t)   g _ {0} (t) = b (t) \\ \Longleftrightarrow & \forall t \in I \quad C ^ {\prime} (t)   g _ {0} (t) + C (t)   g _ {0} ^ {\prime} (t) + a (t)   C (t)   g _ {0} (t) = b (t) \\ \Longleftrightarrow & \forall t \in I \quad C ^ {\prime} (t)   g _ {0} (t) + C (t) \underbrace {\big (g _ {0} ^ {\prime} (t) + a (t)   g _ {0} (t) \big)} _ {\text { nul   car   } g _ {0} \text {   est   solution   de   } (\mathrm{E} _ {0})} = b (t) \\ \Longleftrightarrow & \forall t \in I \quad C ^ {\prime} (t)   g _ {0} (t) = b (t) \\ \Longleftrightarrow & \forall t \in I \quad C (t) = \int \frac {b (t)}{g _ {0} (t)}   \mathrm{d} t \quad \text { car   la   fonction   } g _ {0} \text {   ne   s'an } \end{array}
$$

L 'équation diférentielle (E) admet donc bien une solution particulière de la forme $\phi _ { 1 } = C g _ { 0 }$ 

Remarquons que l a fonction inconnue C est donnée pour tout $t \in I$ par 

$$
C (t) = \int {\frac {b (t)}{g _ {0} (t)}} \mathrm{d} t = \int b (t) \mathrm{e} ^ {A (t)} \mathrm{d} t = B (t).
$$

On retrouve donc la solution particulière de l'équation diférentielle (E) donnée par la proposition 20.2. 

On dispose ainsi d 'un moyen calculatoire pour déterminer une solution particulière $\phi _ { 1 }$ de l'équation diférentielle (E) : on cherche une solution particulière de la forme 

$$
\phi_ {1}: t \in I \longmapsto C (t) g _ {0} (t)
$$

où la fonction inconnue $C$ est déterminée en exprimant que $\phi _ { 1 }$ doit satisfaire l'équation diférentielle (E) . 

Nous détaillons dans l'exemple suivant la manière d 'utiliser la méthode de la variation de la constante. 

Exemple Considérons sur $\begin{array} { r } { \left| 0 , \frac { \pi } { 2 } \right| } \end{array}$ l'équation diférentielle 

$$
y ^ {\prime} (t) + \frac {y (t)}{\tan (t)} = \cos^ {3} (t).\tag{\((\mathbf{E}_6)\}
$$

Nous avons vu page 1016 que la solution générale de l'équation diférentielle homogène associée à $\left( \operatorname { E } _ { 6 } \right)$ est 

$$
\phi_ {0}: t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {C}{\sin (t)}
$$

où $C \in \mathbb { R }$ est une constante. Utilisons la méthode de la variation de la constante pour calculer une solution particulière de l'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ . On cherche une solution $\phi _ { 1 }$ , définie sur $\begin{array} { r } { \mathrm { l } 0 , \frac { \pi } { 2 } \left\lceil \right. } \end{array}$ , qui soit de la forme : 

$$
\phi_ {1} (t) = \frac {C (t)}{\sin (t)}
$$

où $C$ désigne une fonction dérivable sur $] 0 , { \frac { \pi } { 2 } } [$ . Pour tout $\textstyle t \in ] 0 , { \frac { \pi } { 2 } } [ ,$ , on a 

$$
\phi_ {1} ^ {\prime} (t) = \frac {C ^ {\prime} (t) \sin (t) - C (t) \cos (t)}{\sin^ {2} (t)} = \frac {C ^ {\prime} (t)}{\sin (t)} - \frac {1}{\tan (t)} \frac {C (t)}{\sin (t)}.
$$

Puisque la fonction $\phi _ { 1 }$ recherchée doit être une solution de l 'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ , on doit avoir pour tout $\textstyle t \in ] 0 , { \frac { \pi } { 2 } } [$ 2 

$$
\phi_ {1} ^ {\prime} (t) + \frac {\phi_ {1} (t)}{\tan (t)} = \cos^ {3} (t),
$$

autrement dit, la fonction $C$ doit vérifier pour tout $t \in ] 0 , { \frac { \pi } { 2 } } [$ 

$$
\left(\frac {C ^ {\prime} (t)}{\sin (t)} - \frac {1}{\tan (t)} \frac {C (t)}{\sin (t)}\right) + \frac {1}{\tan (t)} \left(\frac {C (t)}{\sin (t)}\right) = \cos^ {3} (t).
$$

On en déduit que 

$$
C ^ {\prime} (t) = \cos^ {3} (t) \sin (t)
$$

puis que 

$$
C: t \in ] 0, \frac {\pi}{2} [ \longmapsto - \frac {1}{4} \cos^ {4} (t) + c\tag{2}
$$

où $c \in \mathbb { R }$ est une constante. Puisqu 'on est intéressé par une solution particulière de l'équation diférentielle $\left( \mathbf { E } _ { 6 } \right)$ , prenons une valeur particulière pour $^ { c , }$ par exemple $c = 0 .$ . Une solution particulière $\phi _ { 1 }$ de l'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ est donc donnée par 

$$
\forall t \in ] 0, \frac {\pi}{2} [ \quad \phi_ {1} (t) = \frac {C (t)}{\sin (t)} = - \frac {\cos^ {4} (t)}{4 \sin (t)}
$$

et d'après le théorème 20.2, la solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 6 } \right)$ est 

$$
\phi : t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {4 \kappa - \cos^ {4} (t)}{4 \sin (t)} \quad \text {   où   } \kappa \in \mathbb {R}.
$$

## Remarques

1 . Puisque K, désigne une constante, K = 4K, est également une constante. La so lution générale de l'équation diférentielle $\left( \operatorname { E } _ { 6 } \right)$ s'exprime donc plus simplement sous la forme 

$$
\phi : t \in ] 0, \frac {\pi}{2} [ \longmapsto \frac {K - \cos^ {4} (t)}{4 \sin (t)} \quad \text {   où   } K \in \mathbb {R}.
$$

On pourra s'assurer de l'absence d'erreur de calcul en vérifiant que la solution générale obtenue vérifie bien l 'équation diférentielle que l 'on cherchait à ré soudre. On vérifiera ici qu'après simplifications, $\begin{array} { r } { \phi ^ { \prime } ( t ) + \frac { 1 } { \tan ( t ) } \phi ( t ) } \end{array}$ est bien égal $\dot { \mathsf { a } } \cos ^ { 3 } ( t )$ pour tout $t \in ] 0 , { \frac { \pi } { 2 } } [$ 

2. Signalons $\mathrm { \ q u ^ { \prime } e n }$ pratique il est possible de simplifier les calculs efectués au cours de l 'exemple précédent en conservant , sans l 'expliciter, l'expression de la solution particulière $\phi _ { 1 }$ en fonction de $g _ { 0 }$ . Puisque $\phi _ { 1 } \left( t \right) = C ( t ) g _ { 0 } ( t )$ , on a 

$$
\phi_ {1} ^ {\prime} (t) = C ^ {\prime} (t) g _ {0} (t) + C (t) g _ {0} ^ {\prime} (t).
$$

Comme $\phi _ { 1 }$ est une solution de l'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ , on doit avoir pour tout $t \in ] 0 , { \frac { \pi } { 2 } } [ ,$ 

$$
\phi_ {1} ^ {\prime} (t) + \frac {\phi_ {1} (t)}{\tan (t)} = C ^ {\prime} (t) g _ {0} (t) + C (t) \left(g _ {0} ^ {\prime} (t) + \frac {g _ {0} (t)}{\tan (t)}\right) = \cos^ {3} (t).
$$

Le terme entre parenthèses est nul puisque $g _ { 0 }$ est solution de l 'équation difé- rentielle homogène associée à $\left( \operatorname { E } _ { 6 } \right)$ . On obtient donc à nouveau 

$$
\forall t \in ] 0, \frac {\pi}{2} [ C ^ {\prime} (t) = \frac {\cos^ {3} (t)}{g _ {0} (t)} = \cos^ {3} (t) \sin (t).
$$

3. Mentionnons aussi que, si l'on prend une valeur diférente de 0 pour la constante $c$ dans l'expression de C donnée par la relation (2) , on obtient pour expression de la solution générale de l'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ 

$$
\phi (t) = \left(- \frac {1}{4} \cos^ {4} (t) + c\right) \frac {1}{\sin (t)} + \frac {\kappa}{\sin (t)} = \frac {4 (\kappa + c) - \cos^ {4} (t)}{4 \sin (t)}.
$$

On retrouve l'expression de la solution générale de l 'équation diférentielle $\left( \mathrm { E } _ { 6 } \right)$ donnée précédemment car $K = 4 ( \kappa + c )$ est une constante. 

Après avoir efectué un calcul menant à la solution d'une équation difé- rentielle, il convient de s'assurer qu'aucune erreur de calcul n'a été faite en vérifiant que les fonctions proposées comme solutions de l'équation diféren tielle vérifient efectivement l'équation diférentielle 

EXERCICE 1 Déterminer la solution générale des équations suivantes après avoir indiqué sur quel intervalle la solution est $\mathrm { d } \mathsf { \bar { e } f i n i e } ^ { ( 1 7 ) }$ 

$$
1 - 3 y ^ {\prime} (t) + 1 2 y (t) = 4. \qquad 2 - y ^ {\prime} (t) + y (t) = \mathrm{e} ^ {3 t}.
$$

$$
3 - y ^ {\prime} (t) + \frac {t + 2}{t} y (t) = \frac {\mathrm{e} ^ {t}}{t ^ {2}}. \quad 4 - y ^ {\prime} (t) = (1 - y (t)) \operatorname{ch} (t).
$$

THÉORÈME 20.3 (Théorème de Cauchy) Soient I un intervalle de � et $a , b$ deux applications continues sur I. Quels que soient $t _ { 0 } \in I$ et $\eta \in \mathbb { R } ,$ ' il existe une unique solution sur I au problème de Cauchy constitué de l 'équation diférentielle 

$$
(\mathrm{E}) \quad y ^ {\prime} (t) + a (t)   y (t) = b (t)
$$

et de la condition initiale $y ( t _ { 0 } ) = \eta .$ 

Démonstration � D 'après le théorème 20. 2 , les solutions de l'équation difé- rentielle (E) sont toutes les applications de la forme 

$$
\phi : t \in I \longmapsto (\kappa + B (t)) \mathrm{e} ^ {- A (t)}, \qquad \kappa \in \mathbb {R},
$$

où A désigne une primitive de a sur I et B désigne une primitive de $t \mapsto b ( t ) { \mathrm { e } } ^ { A \breve { ( t ) } }$ sur I. Nous avons indiqué que le choix de la valeur des constantes d 'intégration dans l'expression des primitives A et B ne modifiait pas l 'expression de la solution générale de l'équation diférentielle (E) . Nous pouvons donc imposer que A (resp . B) désigne la primitive de a (resp . de b) qui prend la valeur 0 en $t _ { 0 }$ . Pour que $\phi$ prenne la valeur $\eta$ en $t _ { 0 } ,$ , on doit avoir 

$$
\left(\kappa + B (t _ {0})\right) \mathrm{e} ^ {- A (t _ {0})} = \eta .
$$

c 'est-à-dire $\kappa = \eta \mathrm { e } ^ { A ( t _ { 0 } ) } - B ( t _ { 0 } )$ . On a donc trouvé une solution sur I à l'équation diférentielle (E) qui prend la valeur T/ en $t _ { 0 }$ ; il s ' agit de l ' application 

$$
\phi : t \in I \longmapsto \kappa_ {0} \mathrm{e} ^ {- A (t)} + B (t) \mathrm{e} ^ {- A (t)} \quad \text {   où   } \quad \kappa_ {0} = \eta \mathrm{e} ^ {A (t _ {0})} - B (t _ {0})
$$

et A (resp . B) désigne la primitive de a (resp. de b) qui prend la valeur 0 en $t _ { 0 }$ 

� Démontrons l'unicité de la solution du problème de Cauchy constitué de l 'équation diférentielle (E) et de la condition initiale $y ( t _ { 0 } ) = \eta .$ Supposons qu 'il existe deux solutions $\phi$ et $\psi$ au problème de Cauchy. On a dans ce cas 

$$
\forall t \in I \quad \phi^ {\prime} (t) + a (t)   \phi (t) = b (t) \quad \text { et } \quad \forall t \in I \quad \psi^ {\prime} (t) + a (t)   \psi (t) = b (t).
$$

La fonction $\chi = \psi - \phi$ vérifie donc par diférence entre ces deux équations diférentielles 

$$
\forall t \in I \quad \chi^ {\prime} (t) + a (t) \chi (t) = 0.
$$

D ' après le théorème 20. 1 , il existe $\kappa \in \mathbb R$ tel que $\chi : t \in I \mapsto \kappa \mathrm { e } ^ { - A ( t ) }$ où A désigne une primitive de a sur I. Or, on déduit de la condition initiale du problème de Cauchy que $\chi ( t _ { 0 } ) = \psi ( t _ { 0 } ) - \phi ( t _ { 0 } ) = \eta - \eta = 0$ et par ailleurs $\chi ( t _ { 0 } ) = \kappa \mathrm { e } ^ { - A ( t _ { 0 } ) }$ . Comme la fonction exponentielle ne s'annule pas sur $\mathbb { R } ,$ , on en déduit que nécessairement $\kappa = 0$ . Cela implique que x est la fonction nulle et par conséquent que $\psi = \phi$ . On en conclut qu'il existe une unique solution sur I au problème de Cauchy Le théorème est démontré. D 

## 20.2.4 Étude détaillée d'un exemple

Résolvons sur lR l'équation diférentielle linéaire du premier ordre 

$$
\left(\mathrm{E} _ {7}\right) 2 t (t + 1) y ^ {\prime} (t) + (t + 1) y (t) = 1.
$$

Mise sous forme normalisée 

L'équation $\left( \mathbf { E } _ { 7 } \right)$ admet pour forme normalisée l'équation diférentielle 

$$
\left(\mathrm{E} _ {7, N}\right) \quad y ^ {\prime} (t) + \frac {1}{2 t}   y (t) = \frac {1}{2 t (t + 1)}.
$$

Considérons les applications 

$$
a: t \in \mathbb {R} ^ {*} \longmapsto \frac {1}{2 t} \quad \text { et } \quad b: t \in \mathbb {R} \setminus \{0, - 1 \} \longmapsto \frac {1}{2 t (t + 1)}.
$$

L'application a est continue sur $] - \infty , 0 [$ et sur $\mathrm { l } 0 , + \infty [ $ . L 'application b est continue sur $] - \infty , - 1 [$ , sur $] - \bar { 1 } , 0 [$ et sur $\mathrm { l } 0 , + \infty [ $ . On s 'intéresse donc aux solutions de l 'équation $\left( \operatorname { \mathbb { E } } _ { 7 , N } \right)$ sur chacun des trois intervalles $] - \infty , - 1 [ , ] - 1 , 0 [$ et $\scriptstyle \mathbf { \omega } \log , + \infty [$ . L'équation $\left( \mathbf { E } _ { 7 , N } \right)$ admet pour équation homogène associée 

$$
(\mathrm{E} _ {7, 0}) y ^ {\prime} (t) + \frac {1}{2 t} y (t) = 0.
$$

## Résolution de l'équation homogène

La seconde étape de la résolution de l'équation diférentielle $\left( \mathbf { E } _ { 7 } \right)$ consiste à déterminer les solutions de l'équation diférentielle homogène $\left( \mathbf { E } _ { 7 , 0 } \right)$ . Sur chaque intervalle $\big | - \infty , - 1 \big | , \big | - 1$ , O[ et $\textstyle | 0 , + \infty [$ [, une primitive de la fonction a est $A : t \mapsto { \textstyle { \frac { 1 } { 2 } } }$ ln / t / . Comme $\mathrm { e } ^ { - A ( t ) } = \mathrm { e } ^ { - { \frac { 1 } { 2 } } \ln | t | } = { \bigl ( } \mathrm { e } ^ { \ln | t | } { \bigr ) } ^ { - { \frac { 1 } { 2 } } } = | t | ^ { - { \frac { 1 } { 2 } } }$ , on déduit du théorème 20. 1 que sur chacun de ces trois intervalles considérés séparément, la solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 7 , 0 } \right)$ est 

$$
\phi_ {0}: t \longmapsto \frac {C}{\sqrt {| t |}}, \qquad C \in \mathbb {R}.
$$

Recherche d'une solution particulière de l'équation $\left( { \bf E } _ { 7 , N } \right)$ 

L'équation $\left( \mathbf { E } _ { 7 , N } \right)$ ne possédant pas de solution évidente, on a recours à la 

particulière de l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ de la forme 

$$
\phi_ {1}: t \longmapsto \frac {C (t)}{\sqrt {| t |}}
$$

où $C$ désigne une fonction dérivable inconnue diférente sur chaque intervalle $] - \infty , - 1 \bar { [ , ] } - 1 , 0 [ \mathrm { ~ e t ~ } ] 0 , + \infty [ \mathrm { . }$ . Notons $g _ { 0 } : t \mapsto 1 / { \sqrt { | t | } }$ ; en utilisant la règle de dérivation d'un produit , on a pour tout t dans l'un des trois intervalles $\rfloor - \infty , - 1 [ , ] - 1 , 0 [ \mathrm { \ o u \ } ] 0 , + \infty [ ,$ 

$$
\phi_ {1} ^ {\prime} (t) = C ^ {\prime} (t) g _ {0} (t) + C (t) g _ {0} ^ {\prime} (t).
$$

Puisque la fonction recherchée est solution de l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ 

$$
\phi_ {1} ^ {\prime} (t) + \frac {1}{2 t} \phi_ {1} (t) = \frac {1}{2 t (t + 1)},
$$

ce qui implique que 

$$
C ^ {\prime} (t) g _ {0} (t) + C (t) g _ {0} ^ {\prime} (t) + \frac {C (t) g _ {0} (t)}{2 t} = C ^ {\prime} (t) g _ {0} (t) + C (t) \left(\underbrace {g _ {0} ^ {\prime} (t) + \frac {g _ {0} (t)}{2 t}} _ {= 0}\right)
$$

car $g _ { 0 }$ est solution de l'équation diférentielle homogène $\left( \mathrm { E } _ { 7 , 0 } \right)$ . On a donc 

$$
C ^ {\prime} (t) g _ {0} (t) = \frac {1}{2 t (t + 1)}.
$$

Pour que $\phi _ { 1 }$ soit solution d e l 'équation $\left( \operatorname { E } _ { 7 , N } \right)$ , l a fonction inconnue $C$ sur chacun des trois intervalles $] - \infty , - 1 [ , ] - 1 , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ doit donc avoir pour dérivée 

$$
C ^ {\prime} (t) = \frac {\sqrt {| t |}}{2 t (t + 1)}.
$$

Pour déterminer l'expression d e $C .$ , efectuons une disjonction de cas selon le signe de t . 

[: Recherche d 'une solution particulière sur $\mid - \infty , - 1 \mid e t s u r \mid - 1 , 0 \mid .$ 

Sur les intervalles $] - \infty , - 1 [ \mathrm { \ e t \ } ] - 1 , 0 [ $ , o n a $| t | = - t \operatorname { e t } t = - { \sqrt { - t } } \times { \sqrt { - t } }$ donc 

$$
C (t) = - \frac {1}{2} \int \frac {1}{\sqrt {- t} (t + 1)} \mathrm{d} t = \int \frac {- \frac {1}{2 \sqrt {- t}}}{1 - (\sqrt {- t}) ^ {2}} \mathrm{d} t.
$$

Pour calculer cette primitive, considérons le changement de variable défini par $u : t \mapsto { \sqrt { - t } } .$ . On a $\begin{array} { r } { u ^ { \prime } ( t ) = - \frac { 1 } { 2 \sqrt { - t } } } \end{array}$ et en utilisant la première formule de 

$$
\begin{array}{l} C (t) = \int \frac {u ^ {\prime} (t)}{1 - u ^ {2} (t)} \mathrm{d} t = \left[ \int \frac {1}{1 - x ^ {2}} \mathrm{d} x \right] _ {x = u (t)} = \left[ \frac {1}{2} \ln \left| \frac {1 + x}{1 - x} \right| \right] _ {x = u (t)} \\ = \frac {1}{2} \ln \left(\left| \frac {1 + \sqrt {- t}}{1 - \sqrt {- t}} \right|\right). \end{array}
$$

Une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ sur $] - \infty , - 1 [$ et sur $] - 1 , 0 [$ a donc pour expression 

$$
\phi_ {1} (t) = \frac {C (t)}{\sqrt {- t}} = \frac {1}{2 \sqrt {- t}} \ln \left(\frac {\sqrt {- t} + 1}{| \sqrt {- t} - 1 |}\right).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/6e9c74bd778e32673880b489ef2c97db14240a840a3450d91bfdaf5950647cf4.jpg)


Sur l'intervalle $] - 1 , 0 [$ , une primitive de la fonction $f : x \mapsto { \frac { 1 } { 1 - x ^ { 2 } } }$ est la fonction argument tangente hyperbolique mais la fonction argument tangente hyperbolique qui est définie (et dérivable) sur $] - 1 , 1 [ \bar { \mathrm { \bf n ^ { \prime } } }$ est pas une primitive de f sur $] - \infty , - 1 [$ 

[: Recherche d 'une solution particulière sur $\mathrm { \Delta } ] 0 , + \infty [$ 

Sur l 'intervalle $| 0 , + \infty [$ on a 

$$
C (t) = \int \frac {1}{2 \sqrt {t} (1 + t)} \mathrm{d} t = \int \frac {\frac {1}{2 \sqrt {t}}}{1 + (\sqrt {t}) ^ {2}} \mathrm{d} t.
$$

Pour calculer cette primitive, considérons le changement de variable défini par $u : t \in ] 0 , + \infty [ \mapsto \sqrt { t }$ . D 'après la première formule de changement de variable 

$$
C (t) = \int \frac {u ^ {\prime} (t)}{1 + u ^ {2} (t)} \mathrm{d} t = \left[ \int \frac {1}{1 + x ^ {2}} \mathrm{d} x \right] _ {x = u (t)} = \left[ \arctan (x) \right] _ {x = u (t)} = \arctan (\sqrt {t}).
$$

On obtient donc pour expression de la solution particulière de l'équation difé- rentielle $\left( \operatorname { E } _ { 7 , N } \right)$ sur $\mathrm { \Delta } ] 0 , + \infty [$ 

$$
\phi_ {1} (t) = \frac {C (t)}{\sqrt {t}} = \frac {\arctan (\sqrt {t})}{\sqrt {t}}.
$$

## Solution générale de l'équation $\left( \operatorname { E } _ { 7 , N } \right)$

D 'après le théorème 20.2, on obtient la solution générale de l'équation difé- rentielle $\left( \operatorname { E } _ { 7 , N } \right)$ sur chacun des intervalles $] - \infty , - 1 [ , ] - 1 , 0 [$ et $| 0 , + \infty [$ , en ajoutant la solution générale de l'équation diférentielle homogène $\left( \mathrm { E } _ { 7 , 0 } \right)$ à une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ 

[: Solution générale sur $\begin{array} { r } { ] - \infty , - 1 [ . } \end{array}$ 

La solution générale de l'équation $\left( \operatorname { E } _ { 7 , N } \right)$ sur $] - \infty , - 1 [$ est 

$$
\phi : t \in ] - \infty , - 1 [ \longmapsto \frac {\kappa_ {1}}{\sqrt {- t}} + \frac {1}{2 \sqrt {- t}} \ln \left(\frac {\sqrt {- t} + 1}{\sqrt {- t} - 1}\right) \quad \text {   où   } \kappa_ {1} \in \mathbb {R}.
$$

[: Solution générale sur $] - 1 , 0 [$ 

La solution générale de l'équation $( \mathrm { E } _ { 7 , N } ) \ \mathrm { s u r } \ ] - 1 , 0 [ $ est 

$$
\phi : t \in ] - 1, 0 [ \longmapsto \frac {\kappa_ {2}}{\sqrt {- t}} + \frac {\operatorname{argth} (\sqrt {- t})}{\sqrt {- t}} \quad \text {   o   u   } \kappa_ {2} \in \mathbb {R}.
$$

!'.: Solution générale sur $\mathrm { l } 0 , + \infty [$ 

La solution générale de l'équation $\left( \operatorname { E } _ { 7 , N } \right)$ sur $\mathrm { \Delta } ] 0 , + \infty [$ [ est 

$$
\phi : t \in ] 0, + \infty [ \longmapsto \frac {\kappa_ {3}}{\sqrt {t}} + \frac {\arctan (\sqrt {t})}{\sqrt {t}} \qquad \text {   où   } \kappa_ {3} \in \mathbb {R}.
$$

Étude des solutions de l'équation $\left( \operatorname { E } _ { 7 } \right)$ 

Les équations diférentielles $\left( \operatorname { E } _ { 7 } \right)$ et $\left( \operatorname { E } _ { 7 , N } \right)$ ne sont pas équivalentes puisqu'elles ne sont pas définies sur le même ensemble ; l'équation diférentielle $\left( \operatorname { E } _ { 7 } \right)$ est définie sur IR alors que l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ est définie sur les 3 intervalles $\big ] - \infty , - 1 [ , \big ] - 1 , 0 [$ et $\mathrm { l } 0 , + \infty [$ . Une solution de $\left( \operatorname { E } _ { 7 } \right)$ , si elle existe , sera solution de $\left( \operatorname { E } _ { 7 , N } \right)$ sur les trois intervalles $| - \infty , - 1 [ , ] - 1 , 0 [ \mathrm { ~ e t ~ } ] 0 , + \infty [$ . On a déterminé les solutions de l'équation diférentielle $\left( \operatorname { E } _ { 7 , N } \right)$ sur ces trois intervalles . Se pose maintenant la question de savoir si à partir des solutions de $\left( \operatorname { E } _ { 7 , N } \right)$ sur les trois intervalles $\big | - \infty , - 1 \big | , \big | - 1$ , O[ et $| 0 , + \infty [$ , on peut obtenir une solution de l'équation diférentielle (E7) sur IR. En d'autres termes, peut-on trouver une application $\phi$ définie sur IR, dérivable sur IR telle que $\phi$ restreinte $\dot { \mathrm { ~ a ~ } } ] - \infty , - 1 [$ soit solution de $\left( \operatorname { E } _ { 7 , N } \right)$ sur $] - \infty , - 1 [$ $\phi$ restreinte $\texttt { \textbf { a } } ] - 1 , 0 [$ soit solution de $\left( \operatorname { E } _ { 7 , N } \right)$ sur $] - 1 , 0 [$ et $\phi$ restreinte $\dot { \mathrm { \sf ~ a ~ } } ] 0 , + \infty [$ soit solution de $\left( \operatorname { E } _ { 7 , N } \right)$ sur $\textstyle | 0 , + \infty [ ?$ Si une telle solution $\phi$ existe, elle est nécessairement de la forme : 

$$
\phi (t) = \left\{ \begin{array}{l l} \frac {\kappa_ {1}}{\sqrt {- t}} + \frac {1}{2 \sqrt {- t}} \ln \left(\frac {\sqrt {- t} + 1}{\sqrt {- t} - 1}\right) & \text {pour} t \in ] - \infty , - 1 [ \\ \frac {\kappa_ {2}}{\sqrt {- t}} + \frac {\operatorname{argth} (\sqrt {- t})}{\sqrt {- t}} & \text {pour} t \in ] - 1, 0 [ \\ \frac {\kappa_ {3}}{\sqrt {t}} + \frac {\arctan (\sqrt {t})}{\sqrt {t}} & \text {pour} t \in ] 0, + \infty [ \end{array} \right.
$$

où $\kappa _ { 1 } , \kappa _ { 2 }$ e t $\kappa _ { 3 }$ désignent trois constantes réelles. Pour que cette fonction $\phi$ soit une solution de l'équation diférentielle $\left( \operatorname { E } _ { 7 } \right)$ , il faut $\mathrm { \sf q u ' e l l e }$ soit prolongeable par continuité en - 1 et 0 et que la fonction prolongée à IR ainsi obtenue soit dérivable sur IR, voir page 1013 

!'.: Étude du raccord en $0$ . 

<sup>•</sup> <sup>(20</sup>Pmsque <sup>)</sup> arctan $( u ) \ \underset { 0 } { \sim }$ u et que argth $( u ) \underset { 0 } { \sim } u ,$ on a 

$$
\lim _ {t \rightarrow 0} \frac {\arctan (\sqrt {t})}{\sqrt {t}} = \lim _ {t \rightarrow 0} \frac {\operatorname{argth} (\sqrt {- t})}{\sqrt {- t}} = 1.
$$

Par ailleurs $t \mapsto 1 / { \sqrt { | t | } }$ n'est pas bornée en O. On en déduit que $\phi$ est prolongeable par continuité en 0 si, et seulement si, $\kappa _ { 3 } = \kappa _ { 2 } = 0 .$ . Regardons $\phi$ $\phi$ $0$ 

$$
\Delta_ {0} (h) = \frac {\phi (h) - \phi (0)}{h} = \left\{ \begin{array}{l l} \frac {\arctan (\sqrt {h}) - \sqrt {h}}{h ^ {3 / 2}} & \text {si} h > 0 \\ - \frac {\operatorname{argth} (\sqrt {- h}) - \sqrt {- h}}{(- h) ^ {3 / 2}} & \text {si} h <   0 \end{array} \right.
$$

En ayant recours aux développements limités à l'ordre 3 en 0 pour les fonctions 

$$
\frac {\arctan (u) - u}{u ^ {3}} = - \frac {1}{3} + \mathcal {O} _ {0} (u) \quad \mathrm{et} \quad \frac {\operatorname{argth} (u) - u}{u ^ {3}} = \frac {1}{3} + \mathcal {O} _ {0} (u),
$$

( 23) , <sub>et</sub> <sub>on</sub> <sub>en</sub> <sub>dedmt</sub> <sub>que</sub> 

$$
\lim _ {h \to 0 ^ {+}} \Delta_ {0} (h) = \lim _ {u \to 0} \frac {\arctan (u) - u}{u ^ {3}} = - \frac {1}{3}
$$

$$
\text { et } \quad \lim _ {h \to 0 ^ {-}} \Delta_ {0} (h) = \lim _ {u \to 0} - \frac {\operatorname{argth} (u) - u}{u ^ {3}} = - \frac {1}{3}.
$$

Par conséquent, la fonction $\phi$ pour les valeurs $\kappa _ { 3 } = \kappa _ { 2 } = 0$ est dérivable en $0$ et $\phi ^ { \prime } ( 0 ) = - 1 / 3$ 

I'.: Étude du raccord $e n - 1$ 

La fonction $\phi$ ne peut pas être prolongée par continuité en - 1 car quelle que soit la valeur de $\kappa _ { 1 }$ , on a 

$$
\lim _ {t \to - 1 ^ {-}} \frac {\kappa_ {1}}{\sqrt {- t}} + \frac {1}{2 \sqrt {- t}} \ln \left(\frac {\sqrt {- t} + 1}{\sqrt {- t} - 1}\right) = + \infty .
$$

I'.: Conclusion. 

L'équation $\left( \operatorname { E } _ { 7 } \right)$ admet des solutions sur chacun des intervalles $\left] - \infty , - 1 [ , \right] - 1 , 0 [$ $\mathrm { e t } \left] 0 , + \infty \right[$ qui sont respectivement les applications 

$$
t \in ] - \infty , - 1 [ \longmapsto \frac {\kappa_ {1}}{\sqrt {- t}} + \frac {1}{2 \sqrt {- t}} \ln \left(\frac {\sqrt {- t} + 1}{\sqrt {- t} - 1}\right)
$$

$$
t \in ] - 1, 0 [ \longmapsto \frac {\kappa_ {2}}{\sqrt {- t}} + \frac {\operatorname{argth} (\sqrt {- t})}{\sqrt {- t}}
$$

$$
t \in ] 0, + \infty [ \longmapsto \frac {\kappa_ {3}}{\sqrt {t}} + \frac {\arctan (\sqrt {t})}{\sqrt {t}}
$$

avec $\kappa _ { 1 } , \kappa _ { 2 } , \kappa _ { 3 } \in \mathbb { R }$ 

Elle admet une unique solution sur l 'intervalle ] - 1, + o [ qui est 

$$
\phi : t \in ] - 1, + \infty [ \longmapsto \left\{ \begin{array}{l l} \frac {\operatorname{argth} (\sqrt {- t})}{\sqrt {- t}} & \text {si} t \in ] - 1, 0 [ \\ 1 & \text {si} t = 0 \\ \frac {\arctan (\sqrt {t})}{\sqrt {t}} & \text {si} t \in ] 0, + \infty [ \end{array} \right.
$$

Elle n'admet pas de solution sur $\mathbb { R } .$ 

EXERCICE 2 Résoudre l'équation diférentielle 

$$
t y ^ {\prime} (t) + (3 t + 1) y (t) = \mathrm{e} ^ {- 3 t}.
$$

## 20.2.5 Équations diférentielles linéaires du premier ordre à coeficients complexes constants

Intéressons-nous maintenant au cas des équations diférentielles linéaires homogènes du premier ordre à coeficients complexes constants . Pour cela, il est indispensable de préciser au préalable quelques notions concernant les fonctions d'une variable réelle qui sont à valeurs complexes. 

## Fonctions d'une variable réelle à valems complexes

Soit I un intervalle ouvert non vide de R Considérons une application $f$ de I dans C qui à un réel t associe le complexe $z = f ( t )$ . Puisque le nombre complexe z varie selon les valeurs prises par la variable $t ,$ sa partie réelle et sa partie imaginaire varient également avec la variable t. Ainsi, étant donnée une fonction f de I dans $\mathbb { C } ,$ il existe deux fonctions $f _ { r }$ et $f _ { i }$ de I dans lR (déterminées de manière unique) telles que pour tout $t \in I$ 

$$
f (t) = f _ {r} (t) + \mathrm{i} f _ {i} (t).
$$

X On dit que $f$ est continue en $t _ { 0 } \in I$ (resp . sur I) si les deux fonctions réelles d'une variable réelle $f _ { r }$ et $f _ { i }$ sont continues en to (resp. sur J) . 

X On dit que $f$ est dérivable en $t _ { 0 } \in I$ (resp . sur I) si les deux fonctions réelles d'une variable réelle $f _ { r }$ et $f _ { i }$ sont dérivables en $t _ { 0 }$ (resp . sur I) et on a 

$$
f ^ {\prime} (t _ {0}) = f _ {r} ^ {\prime} (t _ {0}) + \mathrm{i} f _ {i} ^ {\prime} (t _ {0}).
$$

Exemple L'application $f : t \in \mathbb { R } \mapsto \cos ( t ) + \mathrm { i } \sin ( t ) \in \mathbb { C }$ est continue et dérivable. Pour tout $t \in \mathbb { R }$ on a $f ^ { \prime } ( t ) = - \sin ( t ) + \mathrm { i } \cos ( t )$ 

## L'exponentielle complexe

Étant donné un nombre complexe z de partie réelle x et de partie imaginaire y, on appelle exponentielle de z et on note $\exp ( z )$ , le nombre complexe 

$$
\exp (z) = \mathrm{e} ^ {x} (\cos (y) + \mathrm{i} \sin (y)).
$$

O n dispose ainsi d'une application de C dans C , appelée exponentielle complexe, qui prolonge l'application exponentielle réelle définie de lR dans lR au sens où si le complexe z a une partie imaginaire y nulle, c'est-à-dire si $z = x ,$ , alors exp (z) est égal à $\mathrm { e } ^ { \boldsymbol { x } }$ 

D e plus , s i le complexe z a une partie réelle x nulle, c'est-à-dire s i $z = \mathrm { i } y$ , alors 

$$
\exp (z) = \exp (\mathrm{i} y) = \cos (y) + \mathrm{i} \sin (y),
$$

ce qui éclaire la convention de notation prise dans le chapitre 4 page 1 4 1 sur l'écriture polaire des nombres complexes . 

On démontre les propriétés suivantes pour la fonction exponentielle complexe c<sup>2</sup>4<sup>l</sup> : 

$$
1. \forall (z _ {1}, z _ {2}) \in \mathbb {C} ^ {2} \exp (z _ {1}) \times \exp (z _ {2}) = \exp (z _ {1} + z _ {2});
$$

<sup>2 .</sup> <sup>\iz</sup> E <sup>C</sup> ( <sup>exp (z)</sup> -:/ <sup>0</sup> <sup>et</sup> <sup>exp (</sup> -<sup>z)</sup> <sup>=</sup> ex:(z) ) 

3. $\forall z \in \mathbb { C } \quad \forall n \in \mathbb { Z } \quad ( \exp ( z ) ) ^ { n } = \exp ( n z )$ ; 

$$
4. \forall z \in \mathbb {C} \quad \overline {{\exp (z)}} = \exp (\overline {{z}}).
$$

Par la suite, on notera également $\mathtt { e } ^ { z }$ l'exponentielle du complexe z. 

Exemple Étant donné un nombre complexe a de partie réelle Œ et de partie imaginaire $\beta ,$ considérons l'application f de lR dans C définie par $f ( t ) = \mathrm { e } ^ { a t }$ Pour tout $t \in \mathbb R ,$ on a $f ( t ) = f _ { r } ( t ) + \mathrm { i } f _ { i } ( t )$ où 

$$
f _ {r} (t) = \mathrm{e} ^ {\alpha t} \cos (\beta t) \quad \text {et} \quad f _ {i} (t) = \mathrm{e} ^ {\alpha t} \sin (\beta t).
$$

Les deux applications $f _ { r }$ et $f _ { i }$ sont dérivables sur lR et pour tout $t \in \mathbb { R }$ 

$$
f _ {r} ^ {\prime} (t) = \mathrm{e} ^ {\alpha t} (\alpha \cos (\beta t) - \beta \sin (\beta t)) \quad \text {et} \quad f _ {i} ^ {\prime} (t) = \mathrm{e} ^ {\alpha t} (\alpha \sin (\beta t) + \beta \cos (\beta t)).
$$

On en déduit que 

$$
f ^ {\prime} (t) = f _ {r} ^ {\prime} (t) + \mathrm{i} f _ {i} ^ {\prime} (t) = (\alpha + \mathrm{i} \beta) \mathrm{e} ^ {\alpha t} \mathrm{e} ^ {\mathrm{i} \beta t} = a \mathrm{e} ^ {a t}.
$$

Symboliquement, on retiendra que $( \mathrm { e } ^ { a t } ) ^ { \prime } = a \mathrm { e } ^ { a t }$ que le scalaire a soit réel ou complexe. 

Équation diférentielle linéaire homogène du premier ordre à coeficient complexe constant 

Considérons une équation diférentielle linéaire homogène du premier ordre à coeficient complexe de la forme 

$$
y ^ {\prime} (t) + a y (t) = 0 \quad \text {   où   } a \in \mathbb {C}.\tag{E}
$$

Toute solution de l'équation diférentielle (E) est une application de IR dans C de la forme 

$$
\phi : t \in \mathbb {R} \longmapsto \phi_ {r} (t) + \mathrm{i}   \phi_ {i} (t) \in \mathbb {C}
$$

où $\phi _ { r }$ et $\phi _ { i }$ désignent deux applications de IR dans $\mathbb { R }$ 

La proposition suivante, que nous admettrons, indique que les solutions de l'équation diférentielle (E) sont de la même forme que celles d'une équation diférentielle où le coeficient a serait réel, voir le théorème 20. 1 . On notera toutefois que la constante r;, est un complexe et non plus un réel. 

P ROPOSITION 20.4 L 'ensemble des solutions de l 'équation diférentielle linéaire homogène du premier ordre à coeficient complexe 

$$
\text {(E)} \quad y ^ {\prime} (t) + a   y (t) = 0 \qquad o \dot {u} a \in \mathbb {C}
$$

est ${ \mathcal { S } } _ { 0 } = { \Big \{ } t \in \mathbb { R } \mapsto \kappa \mathrm { e } ^ { - a t } \mid \kappa \in \mathbb { C } { \Big \} } .$ 

Remarque On vérifiera que $\scriptstyle { \mathcal { S } } _ { 0 }$ est un espace vectoriel sur le corps C de dimension 1 . 

Exemple D 'après l a proposition 20.4, l'équation diférentielle 

$$
\left(\mathrm{E} _ {8}\right) y ^ {\prime} (t) + \mathrm{i} y (t) = 0
$$

admet pour solution générale $\phi : t \in \mathbb { R } \mapsto \kappa \mathrm { e } ^ { - \mathrm { i } t } , \quad \kappa \in \mathbb { C } .$ 

En notant $\kappa = C _ { 1 } + \mathrm { i } C _ { 2 }$ avec $C _ { 1 } , C _ { 2 } \in \mathbb { R }$ , o n obtient pour tout $t \in \mathbb { R }$ 

$$
\phi (t) = \kappa (\cos (t) - \mathrm{i} \sin (t)) = C _ {1} \cos (t) + C _ {2} \sin (t) + \mathrm{i} (C _ {2} \cos (t) - C _ {1} \sin (t)).
$$

L'équation diférentielle $\left( \operatorname { E } _ { 8 } \right)$ admet une unique solution qui prend la valeur $1 + \mathrm { i }$ en O. Elle correspond à la valeur $\kappa = 1 + \mathrm { i } .$ Il s'agit de l'application $t \in \mathbb { R } \mapsto ( 1 + \mathrm { i } ) \cos ( t ) + ( 1 - \mathrm { i } )$ sin(t) correspondant aux valeurs $C _ { 1 } = C _ { 2 } = 1$ 

## 20.3 Systèmes diférentiels linéaires du premier ordre à coeficients constants

Il arrive assez fréquemment en physique que l'on cherche simultanément plu sieurs fonctions qui sont solutions d'équations diférentielles liant leurs dérivées 

Considérons par exemple une charge électrique q de masse m se déplaçant dans l'espace sous l'action d'un champ magnétique $\overrightarrow { B } = \left( B _ { 1 } , B _ { 2 } , B _ { 3 } \right)$ constant au cours du temps et d'un champ électrique $\overrightarrow { E } = \left( E _ { 1 } , E _ { 2 } , E _ { 3 } \right)$ variant au cours du temps. La vitesse $\overrightarrow { v } = ( v _ { 1 } , v _ { 2 } , v _ { 3 } )$ de la particule au cours du temps vérifie le ( 25 ) <sup>'</sup> d' t:r' t' 1systeme 111eren 1e 

$$
\left\{ \begin{array}{l} v _ {1} ^ {\prime} (t) = \frac {q}{m} \left(B _ {3} v _ {2} (t) - B _ {2} v _ {3} (t) + E _ {1} (t)\right) \\ v _ {2} ^ {\prime} (t) = \frac {q}{m} \left(B _ {1} v _ {3} (t) - B _ {3} v _ {1} (t) + E _ {2} (t)\right). \\ v _ {3} ^ {\prime} (t) = \frac {q}{m} \left(B _ {2} v _ {1} (t) - B _ {1} v _ {2} (t) + E _ {3} (t)\right) \end{array} \right.\tag{\((S_{1})\}
$$

Nous allons nous intéresser aux propriétés d'un tel système diférentiel et à la manière de le résoudre. 

## 20.3.1 Généralités

Soient $a _ { i j }$ où $( i , j ) \in \{ 1 , \ldots , n \} ^ { 2 }$ des réels et $b _ { i }$ où $i \in \{ 1 \ldots , n \}$ des applications continues sur un intervalle I de IR. On appelle système diférentiel linéaire à coeficients constants, un système d'équations diférentielles linéaires du premier ordre à coeficients constants de la forme 

$$
\left\{ \begin{array}{r c l} y _ {1} ^ {\prime} (t) & = & a _ {1 1}   y _ {1} (t) + a _ {1 2}   y _ {2} (t) + \dots + a _ {1 n}   y _ {n} (t) + b _ {1} (t) \\ & \vdots \\ y _ {n} ^ {\prime} (t) & = & a _ {n 1}   y _ {1} (t) + a _ {n 2}   y _ {2} (t) + \dots + a _ {n n}   y _ {n} (t) + b _ {n} (t) \end{array} \right.\tag{S}
$$

que l'on peut encore écrire sous forme condensée 

$$
\forall i \in \{1, \dots , n \} \quad y _ {i} ^ {\prime} (t) = \left(\sum_ {j = 1} ^ {n} a _ {i j} y _ {j} (t)\right) + b _ {i} (t).\tag{S}
$$

On appelle système diférentiel homogène associé au système diférentiel (S) le système d'équations diférentielles homogènes 

$$
\forall i \in \{1, \dots , n \} \quad y _ {i} ^ {\prime} (t) = \sum_ {j = 1} ^ {n} a _ {i j} y _ {j} (t).\tag{\( (S_{0}) \}
$$

Notons A la matrice de $\mathbf { M } _ { n } ( \mathbb { R } )$ dont les coeficients sont les scalaires $a _ { i j }$ pour tous $( i , j ) \in \{ 1 , \ldots , n \} ^ { 2 }$ et désignons par B (t) et Y(t) les matrices-colonnes (fonctions de la variable t et définies pour tout $t \in I )$ 

$$
\mathrm{B} (t) = \left( \begin{array}{c} b _ {1} (t) \\ \vdots \\ b _ {n} (t) \end{array} \right) \qquad \text { et } \qquad \mathrm{Y} (t) = \left( \begin{array}{c} y _ {1} (t) \\ \vdots \\ y _ {n} (t) \end{array} \right).
$$

En désignant pour tout $t \in I$ par $\mathrm { Y } ^ { \prime } ( t )$ la matrice-colonne dont les coeficients sont $y _ { 1 } ^ { \prime } ( t ) , \ldots , y _ { n } ^ { \prime } ( t )$ , le système diférentiel (S) peut s 'écrire sous la forme : 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} (t)
$$

et le système diférentiel homogène $\left( \mathbf { S } _ { 0 } \right)$ sous la forme : 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t).
$$

Remarquons que pour tout $t \in I , \mathrm { Y } ( t ) , \mathrm { Y } ^ { \prime } ( t )$ et $\mathrm { B } ( t )$ sont des vecteurs du IRespace vectoriel $\mathrm { M } _ { n , 1 } ( \mathbb { R } )$ . Par abus de langage et de notation courants, nous dirons que ce sont des vecteurs de $\mathbb { R } ^ { n }$ (confondant ainsi un vecteur et sa repré- sentation matricielle) et nous noterons $\mathrm { Y } ( t ) \in \mathbb { R } ^ { n } , \mathrm { Y } ^ { \prime } ( t ) \in \mathbb { R } ^ { n }$ et $\ b { \mathrm { B } } ( t ) \in \mathbb { R } ^ { n }$ 

## Exemples

1 . Le système diférentiel $\left( \mathbf { S } _ { 1 } \right)$ s 'écrit $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t ) + \mathrm { B } ( t )$ où 

$$
\mathrm{Y} (t) = \left( \begin{array}{l} v _ {1} (t) \\ v _ {2} (t) \\ v _ {3} (t) \end{array} \right), \qquad \mathrm{B} (t) = \left( \begin{array}{l} \frac {q}{m} E _ {1} (t) \\ \frac {q}{m} E _ {2} (t) \\ \frac {q}{m} E _ {3} (t) \end{array} \right) = \frac {q}{m} \left( \begin{array}{l} E _ {1} (t) \\ E _ {2} (t) \\ E _ {3} (t) \end{array} \right)
$$

et 

$$
\mathrm{A} = \frac {q}{m} \left( \begin{array}{c c c} 0 & B _ {3} & - B _ {2} \\ - B _ {3} & 0 & B _ {1} \\ B _ {2} & - B _ {1} & 0 \end{array} \right).
$$

2. Le système diférentiel homogène 

$$
(\mathrm{S} _ {2}) \qquad \left\{ \begin{array}{l} y _ {1} ^ {\prime} (t) = 2 y _ {1} (t) + 3 y _ {2} (t) \\ y _ {2} ^ {\prime} (t) = 2 y _ {1} (t) + y _ {2} (t) \end{array} \right..
$$

s'écrit $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t )$ où ${ \mathrm { A } } = { \left( \begin{array} { l l } { 2 } & { 3 } \\ { 2 } & { 1 } \end{array} \right) } { \mathrm { e t ~ Y } } ( t ) = { \left( \begin{array} { l } { y _ { 1 } ( t ) } \\ { y _ { 2 } ( t ) } \end{array} \right) }$ 

3. Pour $a \in \mathbb { R } ^ { * }$ , le système diférentiel homogène 

(S3) 

$$
\left\{ \begin{array}{l} y _ {1} ^ {\prime} (t) = a   y _ {2} (t) \\ y _ {2} ^ {\prime} (t) = - a   y _ {1} (t) \end{array} \right.
$$

s 'écrit $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t )$ où $\mathrm { A } = { \left( \begin{array} { l l } { 0 } & { a } \\ { - a } & { 0 } \end{array} \right) } \operatorname { e t } \mathrm { Y } ( t ) = { \binom { y _ { 1 } ( t ) } { y _ { 2 } ( t ) } }$ 

Reprenant les étapes de l'étude d'une équation diférentielle linéaire du premie ordre, nous allons commencer par l'étude des systèmes diférentiels homogènes puis nous aborderons celle des systèmes non homogènes 

## 20.3.2 Systèmes diférentiels homogènes

Comme dans le cas d'une équation diférentielle linéaire du premier ordre, l 'étude d'un système diférentiel linéaire du premier ordre passe dans un premier temps par l 'étude du système diférentiel homogène associé. On considère dans cette partie le système diférentiel homogène 

$$
(\mathrm{S} _ {0}) \qquad \mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t)
$$

où $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { R } )$ . La solution <I> recherchée est une application de IR dans $\mathbb { R } ^ { n }$ vérifiant pour tout $t \in I$ 2 

$$
\Phi^ {\prime} (t) = \mathrm{A} \Phi (t)
$$

L'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ des solutions du système diférentiel homogène $( \mathbf { S } _ { 0 } )$ est un sous-ensemble de l'espace vectoriel $\mathcal { A } ( \mathbb { R } , \mathbb { R } ^ { n } )$ des applications de IR dans $\mathbb { R } ^ { n }$ On montre la proposition suivante d 'une manière très similaire à la proposi tion 20. 1 . 

PROPOSITION 20.5 L 'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ des solutions du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ est un espace vectoriel sur IR de dimension n . 

Par analogie avec c e qui a été v u dans l e cas des équations diférentielles linéaires du premier ordre à coeficients constants (voir la méthode de la variation de la constante page 102 1 ) , on peut se demander s'il existe des solutions <I> du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ de la forme 

$$
\Phi : t \in \mathbb {R} \longmapsto \mathrm{e} ^ {\lambda t} \mathrm{U}\tag{3}
$$

où $\lambda \in \mathbb { R }$ et $\mathbf { U } \in \mathbb { R } ^ { n }$ . Si c'est le cas, on a $\ Y ^ { \prime } ( t ) = \lambda \mathrm { e } ^ { \lambda t } \mathrm { U }$ et cette fonction est solution du système diférentiel (So) si, et seulement si, pour tout $t \in \mathbb { R }$ 

$$
\lambda \mathrm{e} ^ {\lambda t} \mathrm{U} = \mathrm{e} ^ {\lambda t} \mathrm{AU},
$$

c'est-à-dire (puisque $\mathbf { e } ^ { \lambda t }$ n 'est j amais nul) si, et seulement si, A U = ,\ U . On en déduit que le système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ admet bien des solutions de la forme (3) où $( \lambda , \mathbf { U } )$ correspond à un couple formé d 'une valeur propre et $\mathrm { \vec { d } } ^ { \prime } \mathrm { u n }$ vecteur propre de A. 

Déterminer les solutions d u système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ qui sont de la forme $\mathrm { Y } ( t ) = \mathrm { e } ^ { \lambda t } \mathrm { U }$ consiste donc à calculer les valeurs propres et les vecteurs propres de la matrice A. Nous allons envisager deux cas : celui où la matrice A est diagonalisable (cas pour lequel les choses sont relativement simples à établir) trice $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { R } )$ n'est pas nécessairement diagonalisable dans IR. Si la matrice n'est pas diagonalisable dans IR, puisqu'on a l'inclusion $\mathrm { M } _ { n } ( \mathbb { R } ) \subset \mathrm { M } _ { n } ( \mathbb { C } )$ , il se peut toutefois que la matrice A soit diagonalisable dans <C. Mais là encore, une matrice n'est pas nécessairement diagonalisable dans <C. On est donc amené à considérer les cas suivants : le cas où la matrice A est diagonalisable dans OC avec $\mathbb { K } = \mathbb { R }$ ou $\mathbb { C } ,$ et le cas où la matrice A n'est pas diagonalisable dans <C . 

Bien entendu, s i A est une matrice à coeficients réels, alors l a solution du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ est une fonction de lR dans $\mathbb { R } ^ { n }$ et , le cas échéant , le passage dans <C pour diagonaliser la matrice et obtenir les solutions peut être <21> vu comme un artifice de calcul 

THÉORÈME 20.4 (Cas d'une matrice diagonalisable) Soient $\mathbf { A } \in \mathbf { M } _ { n } ( \mathbb { K } )$ une matrice diagonalisable et $\mathrm { U } _ { 1 } , \mathrm { U } _ { 2 } , \ldots , \mathrm { U } _ { n }$ des vecteurs propres de A associés respectivement aux valeurs propres {non nécessairement distinctes} $\lambda _ { 1 } , \ \lambda _ { 2 } , \ldots , \ \lambda _ { n }$ . La solution générale du système diférentie $h o -$ mogène $\left( \mathbf { S } _ { 0 } \right)$ est l 'application «I> de lR dans $\mathbb { K } ^ { n }$ définie par 

$$
\forall t \in \mathbb {R} \quad \Phi (t) = \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} \mathrm{U} _ {1} + \dots + \kappa_ {n} \mathrm{e} ^ {\lambda_ {n} t} \mathrm{U} _ {n}
$$

où $\kappa _ { 1 } , \ldots , \kappa _ { n } \in \mathbb { K }$ désignent des constantes scalaires. 

Démonstration Notons D la matrice diagonale de $\mathbf { M } _ { n } ( \mathbb { K } )$ dont les n éléments diagonaux sont les valeurs propres $\lambda _ { 1 } , \ldots , \lambda _ { n }$ de A. La matrice A étant supposée diagonalisable dans OC, d'après la définition 1 2 .8 , page 562, il existe une matrice inversible $\mathrm { P } \in \operatorname { G L } _ { n } ( \mathbb { K } )$ telle que 

$$
\mathrm{D} = \mathrm{P} ^ {- 1} \mathrm{AP}
$$

où les colonnes de P sont les vecteurs propres $\mathrm { U } _ { 1 } , \ldots , \mathrm { U } _ { n }$ de A associés , dans cet ordre, aux valeurs propres $\lambda _ { 1 } , \ldots , \lambda _ { n }$ 

On a $\mathbf { A } = \mathbf { P } \mathsf { D } \mathsf { P } ^ { - 1 }$ et le système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ s'écrit donc également 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{PDP} ^ {- 1} \mathrm{Y} (t).\tag{4}
$$

En multipliant à gauche par $\mathrm { P } ^ { - 1 }$ chaque membre de (4) , on obtient : 

$$
\mathrm{P} ^ {- 1} \mathrm{Y} ^ {\prime} (t) = \mathrm{DP} ^ {- 1} \mathrm{Y} (t).\tag{5}
$$

Notons $\mathbf { X } ( t )$ le vecteur $\mathrm { P } ^ { - 1 } \mathrm { Y } ( t )$ ; ce vecteur exprime $\ ! ^ { ( 2 8 ) }$ la solution du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ dans la base $( \mathrm { U } _ { 1 } , \ldots , \mathrm { U } _ { n } )$ de $\mathbb { K } ^ { n }$ formée des vecteurs propres de A et la relation (5) s 'écrit 

$$
\mathrm{X} ^ {\prime} (t) = \mathrm{DX} (t).
$$

La matrice D étant diagonale, les composantes $x _ { 1 } ( t ) , \ldots , x _ { n } ( t )$ du vecteur $\mathrm { X } ( t )$ sont solutions des n équations diférentielles linéaires du premier ordre à coefficients constants suivantes 

$$
\forall i \in \{1, \dots , n \} \quad x _ {i} ^ {\prime} (t) - \lambda_ {i} x _ {i} (t) = 0.
$$

Les solutions son $\stackrel { ( 2 9 ) } { , } x _ { i } ( t ) = \kappa _ { i } \mathrm { e } ^ { \lambda _ { i } t }$ où $\kappa _ { i } \in \mathbb { K }$ On a donc 

$$
X (t) = \left( \begin{array}{c} \kappa_ {1}   \mathrm{e} ^ {\lambda_ {1} t} \\ \vdots \\ \kappa_ {n}   \mathrm{e} ^ {\lambda_ {n} t} \end{array} \right).
$$

La solution générale du système diférentiel (Sa) s'obtient par conséquent par changement de base 

$$
\Phi (t) = \mathrm{P}   \mathrm{X} (t) = \left( \begin{array}{c c c} | & & | \\ \mathrm{U} _ {1} & & \mathrm{U} _ {n} \\ | & & | \end{array} \right) \left( \begin{array}{c} \kappa_ {1}   \mathrm{e} ^ {\lambda_ {1} t} \\ \vdots \\ \kappa_ {n}   \mathrm{e} ^ {\lambda_ {n} t} \end{array} \right).
$$

Le calcul du produit de la matrice P par le vecteur fournit l 'expression $\begin{array} { r } { \Phi ( t ) = \sum _ { i = 1 } ^ { n } \kappa _ { i } \mathrm { e } ^ { \lambda _ { i } t } \mathrm { U } _ { i } } \end{array}$ annoncée. 0 

## Remarques

1 . Même si on est conduit , pour des raisons liées à la diagonalisation, à consi dérer la matrice comme élément de $\mathrm { M } _ { n } ( \mathbb { C } )$ pour appliquer le théorème 20.4, si cette matrice est à coeficients réels , on pourra toujours exprimer la solution comme une application de IR. dans $\mathbb { R } ^ { n }$ car les valeurs propres complexes d 'une matrice à coeficients réels sont conjuguées deux à deux, de même que les vecteurs propres qui leur sont associés (voir le second exemple donné ci-après) . 

2 . Nous avions indiqué à la proposition 20.5 que l'ensemble $\scriptstyle { \mathcal { S } } _ { 0 }$ des solutions du système diférentiel (S) est un espace vectoriel de dimension n. On retrouve cette caractéristique au niveau de l'expression de l'ensemble des solutions donné par le théorème 20.4. 

## Exemples

1 . Déterminons les couples de fonctions $( \phi _ { 1 } , \phi _ { 2 } )$ qui sont solutions du système diférentiel 

$$
\left\{ \begin{array}{l} y _ {1} ^ {\prime} (t) = 2 y _ {1} (t) + 3 y _ {2} (t) \\ y _ {2} ^ {\prime} (t) = 2 y _ {1} (t) + y _ {2} (t) \end{array} \right..\tag{\((S_{2})\}
$$

Ce système diférentiel $\mathbf { s } ^ { \prime }$ écrit sous la forme $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t )$ avec, voir page 1035 , 

$$
\mathrm{A} = \left( \begin{array}{c c} 2 & 3 \\ 2 & 1 \end{array} \right)
$$

La matrice A admet deux valeurs propres réelles distinctes <sup>c3oJ</sup> : $\lambda _ { 1 } ~ = - 1$ et $\lambda _ { 2 } = 4 .$ . Les vecteurs propres associés à ces deux valeurs propres sont respecti-3 J vement 

$$
\mathrm{U} _ {1} = \binom{1}{- 1} \quad \text {et} \quad \mathrm{U} _ {2} = \binom{3}{2}.
$$

D 'après le théorème 20.4, la solution générale du système diférentiel $\left( \mathbf { S } _ { 2 } \right)$ est 

$$
\Phi (t) = \binom{\phi_ {1} (t)}{\phi_ {2} (t)} = C _ {1} \mathrm{e} ^ {- t} \mathrm{U} _ {1} + C _ {2} \mathrm{e} ^ {4 t} \mathrm{U} _ {2} = \binom{C _ {1} \mathrm{e} ^ {- t} + 3 C _ {2} \mathrm{e} ^ {4 t}}{- C _ {1} \mathrm{e} ^ {- t} + 2 C _ {2} \mathrm{e} ^ {4 t}}
$$

où $C _ { 1 }$ et $C _ { 2 }$ désignent deux constantes réelles. Les solutions du système difé rentiel $\left( \mathbf { S } _ { 2 } \right)$ sont donc tous les couples $\left( \phi _ { 1 } , \phi _ { 2 } \right)$ où 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto C _ {1} \mathrm{e} ^ {- t} + 3 C _ {2} \mathrm{e} ^ {4 t} \quad \text {et} \quad \phi_ {2}: t \in \mathbb {R} \longmapsto - C _ {1} \mathrm{e} ^ {- t} + 2 C _ {2} \mathrm{e} ^ {4 t}
$$

avec $( C _ { 1 } , C _ { 2 } ) \in \mathbb { R } ^ { 2 }$ 

2 . Étant donnés trois réels $a , \alpha , \beta$ fixés avec $a \neq 0 ,$ déterminons les couples de fonctions $\left( \phi _ { 1 } , \phi _ { 2 } \right)$ solutions du système diférentiel, voir page 1035, 

$$
(\mathrm{S} _ {3}) \qquad \left\{ \begin{array}{l} y _ {1} ^ {\prime} (t) = a   y _ {2} (t) \\ y _ {2} ^ {\prime} (t) = - a   y _ {1} (t) \end{array} \right.
$$

qui vérifient la condition initiale $\phi _ { 1 } ( 0 ) = \alpha \cot \phi _ { 2 } ( 0 ) = \beta .$ Ce système diférentie s 'écrit sous la forme $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t )$ avec 

$$
\mathrm{A} = \left( \begin{array}{c c} 0 & a \\ - a & 0 \end{array} \right).
$$

Le polynôme caractéristique associée à la matrice A est $P = X ^ { 2 } + a ^ { 2 }$ . Il $\mathbf { n } ^ { \prime } \mathbf { a }$ pas de racine réelle mais possède deux racines complexes conjuguées $\alpha _ { 1 } = \mathrm { i }$ a et $\alpha _ { 2 } = - \mathrm { i } a$ . La matrice A n 'est donc pas diagonalisable dans lR mais est diagonalisable dans C. Nous allons donc utiliser le théorème 20.4 avec $\mathbb { K } = \mathbb { C }$ Par rapport à l'exemple précédent une étape supplémentaire sera nécessaire pour exprimer les solutions obtenues comme fonctions de la variable réelle. Les vecteurs propres associés aux deux valeurs propres de A sont respectivement 

$$
U _ {1} = \binom{1}{i} \quad \text { et } \quad U _ {2} = \binom{1}{- i}.
$$

D 'après le théorème 20 .4, la solution générale du système diférentiel $\left( \mathbf { S } _ { 3 } \right)$ est 

$$
\begin{array}{r l} & {\Phi (t) = \left( \begin{array}{l} \phi_ {1} (t) \\ \phi_ {2} (t) \end{array} \right) = C _ {1} \mathrm{e} ^ {\mathrm{i} a t} \mathrm{U} _ {1} + C _ {2} \mathrm{e} ^ {- \mathrm{i} a t} \mathrm{U} _ {2}} \\ & {\qquad = C _ {1} \mathrm{e} ^ {\mathrm{i} a t} \left( \begin{array}{l} 1 \\ \mathrm{i} \end{array} \right) + C _ {2} \mathrm{e} ^ {- \mathrm{i} a t} \left( \begin{array}{l} 1 \\ - \mathrm{i} \end{array} \right) = \left( \begin{array}{l} C _ {1} \mathrm{e} ^ {\mathrm{i} a t} + C _ {2} \mathrm{e} ^ {- \mathrm{i} a t} \\ \mathrm{i} C _ {1} \mathrm{e} ^ {\mathrm{i} a t} - \mathrm{i} C _ {2} \mathrm{e} ^ {- \mathrm{i} a t} \end{array} \right)} \end{array}
$$

où $C _ { 1 }$ et $C _ { 2 }$ désignent deux constantes complexes. Les solutions complexes du système diférentiel $\left( \mathbf { S } _ { 3 } \right)$ sont donc tous les couples $( \phi _ { 1 } , \phi _ { 2 } )$ où 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto C _ {1} \mathrm{e} ^ {\mathrm{i} a t} + C _ {2} \mathrm{e} ^ {- \mathrm{i} a t} \quad \text { et } \quad \phi_ {2}: t \in \mathbb {R} \longmapsto \mathrm{i}   C _ {1}   \mathrm{e} ^ {\mathrm{i} a t} - \mathrm{i}   C _ {2}   \mathrm{e} ^ {- \mathrm{i} a t}\tag{6}
$$

avec $( C _ { 1 } , C _ { 2 } ) \in \mathbb { C } ^ { 2 }$ . Remarquons que puisque a est réel, chaque composante $\phi _ { 1 }$ et $\phi _ { 2 }$ d'un couple de solutions est une application de � dans � alors que l'expression de ces applications donnée par (6) fait intervenir des quantités complexes. Intéressons-nous à la façon ${ \tt d } '$ exprimer ces solutions uniquement à l'aide de quantités réelles. Commençons par constater que l'on peut exprimer, pour tout $t \in \mathbb { R } , \phi _ { 1 } ( t )$ et $\phi _ { 2 } ( t )$ sous la forme : 

$$
\begin{array}{l l} & \phi_ {1} (t) = (C _ {1} + C _ {2}) \cos (a t) + \mathrm{i} (C _ {1} - C _ {2}) \sin (a t) \\ \text { et } & \phi_ {2} (t) = - (C _ {1} + C _ {2}) \sin (a t) + \mathrm{i} (C _ {1} - C _ {2}) \cos (a t) \end{array}
$$

ce qui indique que les deux applications 

$$
t \in \mathbb {R} \longmapsto \binom{\cos (a t)}{- \sin (a t)} \quad \text {et} \quad t \in \mathbb {R} \longmapsto \binom{\sin (a t)}{\cos (a t)}
$$

forme une famille génératrice réelle du �-espace vectoriel des solutions du système diférentiel $\left( \mathbf { S } _ { 3 } \right)$ . Cet espace vectoriel étant de dimension $^ { 2 , }$ on dispose ainsi d'une base réelle de cet espace vectoriel. On en déduit que les solutions du système diférentiel $\left( \mathbf { S } _ { 3 } \right)$ s'expriment également, pour tout $t \in \mathbb { R }$ sous la forme réelle 

$$
\Phi (t) = K _ {1} \binom{\cos (a t)}{- \sin (a t)} + K _ {2} \binom{\sin (a t)}{\cos (a t)}
$$

où $K _ { 1 }$ et $K _ { 2 }$ désignent ici des constantes réelles . Les solutions du système diférentiel $\left( \mathbf { S } _ { 3 } \right)$ sont donc tous les couples $( \phi _ { 1 } , \phi _ { 2 } )$ où 

$$
\begin{array}{l l} & \phi_ {1}: t \in \mathbb {R} \longmapsto K _ {1} \cos (a t) + K _ {2} \sin (a t) \\ \text { et } & \phi_ {2}: t \in \mathbb {R} \longmapsto - K _ {1} \sin (a t) + K _ {2} \cos (a t) \end{array}
$$

avec $( K _ { 1 } , K _ { 2 } ) \in \mathbb { R } ^ { 2 }$ 

On a $\phi _ { 1 } ( 0 ) = K _ { 1 }$ et $\phi _ { 2 } ( 0 ) = K _ { 2 }$ . Il existe donc une unique solution vérifiant la condition initiale $\phi _ { 1 } ( 0 ) = \alpha$ et $\phi _ { 2 } ( 0 ) = \beta$ qui est 

$$
\begin{array}{l l} & \phi_ {1}: t \in \mathbb {R} \longmapsto \alpha \cos (a t) + \beta \sin (a t) \\ \text { et } & \phi_ {2}: t \in \mathbb {R} \longmapsto - \alpha \sin (a t) + \beta \cos (a t). \end{array}\tag{7}
$$

Signalons qu'en partant de l'expression des solutions donnée par (6) , on obtient pour valeur des constantes complexes $C _ { 1 }$ et $C _ { 2 }$ 

$$
C _ {1} = \frac {\alpha - \mathrm{i} \beta}{2} \quad \text {et} \quad C _ {2} = \frac {\alpha + \mathrm{i} \beta}{2}
$$

ce qui après simplification de l'expression de la solution fournit également (7) 

Intéressons-nous maintenant au cas où la matrice A n'est pas diagonalisable dans C. Commençons par préciser une notion indispensable pour cette partie. 

Nous avons ${ \mathrm { v u } } ^ { ( 3 2 ) }$ qu'etant donne un corps $\mathbb { K } ,$ <sup>A</sup> , un polynome de OC[X] est une suite d'éléments de OC n'ayant qu'un nombre fini de termes non nuls. Dans le cas où $\mathbb { K } = \mathbb { C } ^ { n }$ , un polynôme de $\mathbb { C } ^ { n } [ X ]$ désigne donc un polynôme dont les coeficients sont des éléments de $\mathbb { C } ^ { n }$ autrement dit, chaque coeficient du polynôme est un « vecteur » dont les n composantes sont des nombres complexes Par exemple, 

$$
P = \binom{1 + \mathrm{i}}{2 \mathrm{i}} X ^ {2} + \binom{\mathrm{i}}{2 + \mathrm{i}} X + \binom{1}{2}
$$

est un polynôme de $\mathbb { C } ^ { 2 } [ X ]$ . La fonction polynomiale associée à P est 

$$
z \in \mathbb {C} \longmapsto \binom{(1 + \mathrm{i})   z ^ {2} + \mathrm{i}   z + 1}{2 \mathrm{i}   z ^ {2} + (2 + \mathrm{i})   z + 2}.
$$

$\mathbf { n } ^ { \prime }$ plus précis sur la forme des solutions) mais qui est simple d'utilisation 

THÉORÈME 20.5 (Cas d'une matrice seulement trigonalisable) Soit A une matrice de $\mathrm { M } _ { n } ( \mathbb { C } )$ de valeurs propres $\lambda _ { 1 } , \ldots , \lambda _ { p }$ supposées distinctes deux à deux et de multiplicités respectives $h _ { 1 } , \ldots , h _ { p }$ . Les solutions du système diférentiel homogène $\left( \mathbf { S } _ { 0 } \right)$ sont des applications de lR dans $\mathbb { C } ^ { n }$ de la forme 

$$
\Phi : t \in \mathbb {R} \longmapsto \mathrm{e} ^ {\lambda_ {1} t} R _ {1} (t) + \dots + \mathrm{e} ^ {\lambda_ {p} t} R _ {p} (t)
$$

où pour tout $i \in \{ 1 , \ldots , p \} , R _ { i }$ désigne un polynôme de $\mathbb { C } ^ { n } [ X ]$ de degré infé- rieur ou égal à $h _ { i } - 1$ 

## Remarques

1 . Rappelons $\mathrm { M } _ { n } ( \mathbb { C } )$ est toujours trigonalisable et par conséquent lorsque le théorème 20.4 ne peut pas être utilisé car la matrice n'est diagonalisable ni dans JR, ni dans $\mathbb { C } ,$ il est toujours possible d'utiliser le théorème 20.5 pour résoudre le système diférentiel considéré. 

2 . On sera attentif au fait que toutes les fonctions de la forme $\begin{array} { r } { t \mapsto \sum _ { i = 1 } ^ { p } \mathrm { e } ^ { \lambda _ { i } t } ~ R _ { i } ( t ) } \end{array}$ ne sont pas nécessairement solution du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ . Il faut rechercher les solutions parmi les fonctions ayant cette forme comme cela est illustré dans l'exemple suivant . 

3 . Si A est une matrice de $\mathrm { M } _ { n } ( \mathbb { R } )$ qui est trigonalisable<sup><35l</sup> dans JR, alors dans l'énoncé du théorème 20.5, les polynômes $R _ { i }$ appartiennent à $\mathbb { R } ^ { n } [ X ]$ 

Exemple Considérons le système diférentiel 

$$
\begin{array}{r l} \mathrm {(S_ {4})} & \left\{ \begin{array}{l} x ^ {\prime} (t) = 2 x (t) - y (t) + 2 z (t) \\ y ^ {\prime} (t) = 1 0 x (t) - 5 y (t) + 7 z (t) \\ z ^ {\prime} (t) = 4 x (t) - 2 y (t) + 2 z (t) \end{array} \right. \end{array}
$$

qui s 'écrit sous forme matricielle $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t )$ où 

$$
A = \left( \begin{array}{c c c} 2 & - 1 & 2 \\ 1 0 & - 5 & 7 \\ 4 & - 2 & 2 \end{array} \right) \quad \text {et} \quad Y (t) = \left( \begin{array}{c} x (t) \\ y (t) \\ z (t) \end{array} \right).
$$

La matrice A a pour polynôme caractéristique $X ^ { 3 } + X ^ { 2 }$ . Elle admet donc une valeur propre double $\lambda _ { 1 } = 0$ et une valeur propre simple $\lambda _ { 2 } = - 1$ . Le sousassocie a la valeur propre double $\lambda _ { 1 } = 0 \mathrm { e s t } ^ { ( 3 7 ) }$ 

$$
\operatorname{Ker} (\mathrm{A}) = \left\{\mathrm{U} \in \mathbb {R} ^ {3} \mid \mathrm{AU} = 0 \right\} = \operatorname{Vect} (1, 2, 0).
$$

Comme la dimension du sous-espace propre est diférente de la multiplicité de plicité est 3 et coïncide avec la dimension de la matrice, celle-ci est trigonalisable dans R 

D'après le théorème les solutions du système diférentiel $\left( \mathbf { S } _ { 4 } \right)$ sont des fonctions de la forme $\Phi : t \in \mathbb { R } \mapsto R _ { 1 } ( t ) + R _ { 2 } ( t ) { \mathrm { e } } ^ { - t }$ où $R _ { 1 }$ désigne un polynôme de $\mathbb { R } ^ { 3 } [ X ]$ de degré 1 et $R _ { 2 }$ désigne un polynôme de $\mathbb { R } ^ { 3 } [ X ]$ de degré On a donc 

$$
\begin{array}{r l} & {\Phi (t) = \left( \begin{array}{l} \phi_ {1} (t) \\ \phi_ {2} (t) \\ \phi_ {3} (t) \end{array} \right) = \left(\left( \begin{array}{l} a _ {1} \\ a _ {2} \\ a _ {3} \end{array} \right) t + \left( \begin{array}{l} b _ {1} \\ b _ {2} \\ b _ {3} \end{array} \right)\right) + \left( \begin{array}{l} c _ {1} \\ c _ {2} \\ c _ {3} \end{array} \right) \mathrm{e} ^ {- t}} \\ & {\qquad = \left( \begin{array}{l} a _ {1} t + b _ {1} + c _ {1} \mathrm{e} ^ {- t} \\ a _ {2} t + b _ {2} + c _ {2} \mathrm{e} ^ {- t} \\ a _ {3} t + b _ {3} + c _ {3} \mathrm{e} ^ {- t} \end{array} \right)} \end{array}\tag{8}
$$

où $a _ { 1 } , a _ { 2 } , a _ { 3 } , b _ { 1 } , b _ { 2 } , b _ { 3 } , c _ { 1 } , c _ { 2 } , c _ { 3 }$ désignent des réels. Le théorème indique que les solutions du système diférentiel $\left( \mathbf { S } _ { 4 } \right)$ ont cette forme, mais toutes les fonctions de cette forme ne sont pas solutions. En d'autres termes , certaines conditions lient les 9 réels $a _ { 1 } , a _ { 2 } , a _ { 3 } , b _ { 1 } , b _ { 2 } , b _ { 3 } , c _ { 1 } , c _ { 2 } , c _ { 3 }$ pour qu'une fonction de la forme (8) soit solution de $\left( \mathbf { S } _ { 4 } \right)$ . Puisque l 'espace vectoriel des solutions du système diférentiel $\left( \mathbf { S } _ { 4 } \right)$ est un IR-espace vectoriel de dimension $^ { 3 , }$ on s'attend à pouvoir exprimer 6 de ces réels en fonction uniquement de 3 d'entre eux. Ces 6 relations entre les réels $a _ { 1 } , a _ { 2 } , a _ { 3 } , b _ { 1 } , b _ { 2 } , b _ { 3 } , c _ { 1 } , c _ { 2 } , c _ { 3 }$ s'obtiennent en regardant à quelles conditions une fonction de la forme (8) vérifie efectivement le système diférentiel $\left( \mathbf { S } _ { 4 } \right)$ , en d'autres termes en regardant à quelles conditions on a $\Phi ^ { \prime } ( t ) = \mathbf { A } \Phi ( t )$ pour tout $t \in \mathbb { R }$ 

Pour tout $t \in \mathbb { R }$ , on a 

et 

$$
\begin{array}{l} \Phi^ {\prime} (t) = \left( \begin{array}{c} a _ {1} - c _ {1} \mathrm{e} ^ {- t} \\ a _ {2} - c _ {2} \mathrm{e} ^ {- t} \\ a _ {3} - c _ {3} \mathrm{e} ^ {- t} \end{array} \right) \\ \text {A} \Phi (t) = \left( \begin{array}{c c c} 2 & - 1 & 2 \\ 1 0 & - 5 & 7 \\ 4 & - 2 & 2 \end{array} \right) \left( \begin{array}{c} a _ {1} t + b _ {1} + c _ {1} \mathrm{e} ^ {- t} \\ a _ {2} t + b _ {2} + c _ {2} \mathrm{e} ^ {- t} \\ a _ {3} t + b _ {3} + c _ {3} \mathrm{e} ^ {- t} \end{array} \right) \\ = \left( \begin{array}{c} (2 a _ {1} - a _ {2} + 2 a _ {3}) t + (2 b _ {1} - b _ {2} + 2 b _ {3}) + (2 c _ {1} - c _ {2} + 2 c _ {3}) \mathrm{e} ^ {- t} \\ (1 0 a _ {1} - 5 a _ {2} + 7 a _ {3}) t + (1 0 b _ {1} - 5 b _ {2} + 7 b _ {3}) + (1 0 c _ {1} - 5 c _ {2} + 7 c _ {3}) \mathrm{e} ^ {- t} \\ (4 a _ {1} - 2 a _ {2} + 2 a _ {3}) t + (4 b _ {1} - 2 b _ {2} + 2 b _ {3}) + (4 c _ {1} - 2 c _ {2} + 2 c _ {3}) \mathrm{e} ^ {- t} \end{array} \right). \end{array}
$$

Par identification, on obtient le système linéaire formé des neuf équations que doivent satisfaire les réels $a _ { 1 } , a _ { 2 } , a _ { 3 } , b _ { 1 } , b _ { 2 } , b _ { 3 } , c _ { 1 } , c _ { 2 }$ , c<sub>3</sub> pour que $\Phi$ soit solution du système diférentiel $\mathrm { Y } ^ { \prime } ( t ) = \mathbf { A } \mathrm { Y } ( t )$ : 

$$
\left\{ \begin{array}{c} 2   a _ {1} - a _ {2} + 2   a _ {3} = 0 \\ 1 0   a _ {1} - 5   a _ {2} + 7   a _ {3} = 0 \\ 4   a _ {1} - 2   a _ {2} + 2   a _ {3} = 0 \\ 2   b _ {1} - b _ {2} + 2   b _ {3} = a _ {1} \\ 1 0   b _ {1} - 5   b _ {2} + 7   b _ {3} = a _ {2} \\ 4   b _ {1} - 2   b _ {2} + 2   b _ {3} = a _ {3} \\ 2   c _ {1} - c _ {2} + 2   c _ {3} = - c _ {1} \\ 1 0   c _ {1} - 5   c _ {2} + 7   c _ {3} = - c _ {2} \\ 4   c _ {1} - 2   c _ {2} + 2   c _ {3} = - c _ {3} \end{array} \right.
$$

Ce système se scinde de manière évidente en trois sous-systèmes de trois équations à trois inconnues dont la résolution ne pose pas de $\mathrm { d i f f i c u l t e } ^ { ( 4 0 ) }$ . On obtient les relations suivantes : 

$$
a _ {3} = 0, a _ {2} = 2 a _ {1}, b _ {2} = 2 b _ {1} + a _ {1}, b _ {3} = a _ {1}, c _ {2} = - c _ {1}, c _ {3} = - 2 c _ {1}.
$$

On en déduit que les solutions du système diférentiel $\left( \mathbf { S } _ { 4 } \right)$ sont toutes les fonctions de la forme 

$$
\Phi : t \in \mathbb {R} \longmapsto \left( \begin{array}{c} a _ {1} t + b _ {1} + c _ {1}   \mathrm{e} ^ {- t} \\ a _ {1} (2 t + 1) + 2 b _ {1} - c _ {1}   \mathrm{e} ^ {- t} \\ a _ {1} - 2 c _ {1}   \mathrm{e} ^ {- t} \end{array} \right)
$$

où $a _ { 1 } , b _ { 1 }$ et $c _ { 1 }$ sont trois constantes réelles . On notera que l'espace vectoriel des solutions est bien de dimension 3. 

## 20.3.3 Systèmes diférentiels non homogènes

Étant données une matrice A de $\mathrm { M } _ { n } ( \mathbb { R } )$ et une fonction B de � dans $\mathbb { R } ^ { n }$ , on s 'intéresse à présent à la résolution du système diférentiel linéaire du premier ordre non homogène 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} (t).\tag{S}
$$

Le système diférentiel homogène associé est 

$$
(\mathrm{S} _ {0}) \qquad \mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t).
$$

Le théorème suivant indique que, comme pour les équations diférentielles li néaires du premier ordre, la solution générale du système diférentiel (S) s'ob tient en sommant la solution générale du système diférentiel homogène $\left( \mathbf { S } _ { 0 } \right)$ et une solution particulière du système diférentiel (S) . 

THÉORÈME 20.6 Soient $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { R } )$ et B une application de I dans $\mathbb { R } ^ { n }$ Si $\Phi _ { 0 }$ désigne la solution générale du système diférentiel homogène $\left( \mathbf { S } _ { 0 } \right)$ et $\Phi _ { 1 }$ une solution particulière du système diférentiel ( S ) , alors l a solution générale du système diférentiel (S) est $\Phi = \Phi _ { 0 } + \Phi _ { 1 }$ 

Démonstration Désignons par $\scriptstyle { \mathcal { S } } _ { 0 }$ le �-espace vectoriel des solutions du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ et par S l 'ensemble des solutions du système diférentiel (S) . Étant donnée une solution particulière $\Phi _ { 1 }$ du système diférentiel (S) , il $\mathbf { s } ^ { \prime } \mathbf { a g } \mathbf { i } \mathbf { t }$ de montrer que 

$$
\mathcal {S} = \left\{\Phi_ {0} + \Phi_ {1} \mid \Phi_ {0} \in \mathcal {S} _ {0} \right\}.
$$

Notons momentanément T l'ensemble $\left\{ \Phi _ { 0 } + \Phi _ { 1 } \ | \ \Phi _ { 0 } \in S _ { 0 } \right\}$ et montrons que $s = \tau$ 

$\underline { { \sf D } } \mathrm { ~ S o i t ~ } \Phi _ { 0 }$ une solution du système diférentiel homogène (Sa ) . D 'une part, puisque $\Phi _ { 0 }$ est solution de $\left( \mathbf { S } _ { 0 } \right)$ , pour tout $t \in \mathbb { R }$ on a $\Phi _ { 0 } ^ { \prime } ( t ) = \mathrm { A } \Phi _ { 0 } ( t )$ . D 'autre part , puisque $\Phi _ { 1 }$ est solution du système diférentiel (S) , pour tout $t \in \mathbb { R }$ on a $\Phi _ { 1 } ^ { \prime } ( t ) = \mathbf { A } \Phi _ { 1 } ( t ) + \mathbf { B } ( t )$ . On a donc 

$$
\begin{array}{r l} & {\left(\Phi_ {1} (t) + \Phi_ {0} (t)\right) ^ {\prime} = \Phi_ {1} ^ {\prime} (t) + \Phi_ {0} ^ {\prime} (t) = A   \Phi_ {1} (t) + B (t) + A   \Phi_ {0} (t)} \\ & {\qquad = A   \left(\Phi_ {1} (t) + \Phi_ {0} (t)\right) + B (t),} \end{array}
$$

ce qui indique que toute fonction de la forme $\Phi = \Phi _ { 1 } + \Phi _ { 0 }$ est solution de (S) , autrement dit que $\tau \subset s$ 

t: Considérons à présent une solution cI> de (S) . Pour tout $t \in \mathbb { R }$ on a 

$$
\begin{array}{c} (\Phi (t) - \Phi_ {1} (t)) ^ {\prime} = \Phi^ {\prime} (t) - \Phi_ {1} ^ {\prime} (t) = (\mathrm{A}   \Phi (t) + \mathrm{B} (t)) - (\mathrm{A}   \Phi_ {1} (t) + \mathrm{B} (t)) \\ = \mathrm{A}   (\Phi (t) - \Phi_ {1} (t)). \end{array}
$$

On en déduit que $\Phi - \Phi _ { 1 }$ est solution de $\left( \mathbf { S } _ { 0 } \right)$ , autrement dit que $\Phi - \Phi _ { 1 } = \Phi _ { 0 }$ où $\Phi _ { 0 } \in S _ { 0 }$ . Cela implique que $\Phi \in \tau$ . On a donc établi que $s \subset \tau$ 

Puisque l'on a simultanément $\tau \subset s$ et $s \subset \tau$ , on en déduit que $s = \tau$ ce qui achève la preuve. D 

Le résultat suivant généralise au cas des systèmes diférentiels linéaires le théorème de Cauchy (théorème 20.3) vu dans le cas des équations diférentielles linéaires du premier ordre. Il assure l 'existence et l'unicité d 'une solution au problème de Cauchy. 

```txt
THÉORÈME 20.7 (Théorème de Cauchy)
Soient A ∈ M_n(R) et B une application continue de R dans R^n. Étant donné t_0 ∈ R et η ∈ R^n, le problème de Cauchy constitué du système différentiel
(S) Y'(t) = A Y(t) + B(t)
et de la condition Y(t_0) = η admet une unique solution. 
```

## Méthode de la variation de la constante

Le théorème 20.6 indique que pour résoudre un système diférentiel linéaire du premier ordre non homogène, on procède comme pour une équation différentielle linéaire du premier ordre non homogène en recherchant la solution générale du système diférentiel homogène et en l'ajoutant à une solution particulière du système non homogène. Cette solution peut être une solution « évidente ». On peut également déterminer une solution particulière par la méthode de la variation de la constante. Nous ne justifierons pas cette afirmation dans le cas général. Nous nous contentons de donner un exemple d 'utilisation de la méthode de la variation de la constante pour les systèmes diférentiels. 

Exemple Considérons le système diférentiel 

$$
\left\{ \begin{array}{l} x ^ {\prime} (t) = 2 x (t) - y (t) + 2 z (t) + t \mathrm{e} ^ {t} \\ y ^ {\prime} (t) = 1 0 x (t) - 5 y (t) + 7 z (t) + \cos (t) \\ z ^ {\prime} (t) = 4 x (t) - 2 y (t) + 2 z (t) + t ^ {2} \end{array} \right.\tag{\( (S_{5}) \}
$$

qui s 'écrit sous forme matricielle $\mathrm { Y } ^ { \prime } ( t ) = \mathrm { A Y } ( t ) + \mathrm { B } ( t )$ où 

$$
\mathrm{A} = \left( \begin{array}{c c c} 2 & - 1 & 2 \\ 1 0 & - 5 & 7 \\ 4 & - 2 & 2 \end{array} \right) \quad \text {et} \quad \mathrm{B}: t \in \mathbb {R} \longmapsto \left( \begin{array}{c} t   \mathrm{e} ^ {t} \\ \cos (t) \\ t ^ {2} \end{array} \right) \in \mathbb {R} ^ {3}.
$$

Nous avons montré page 1042 que le système homogène associé admettait pour solution générale 

$$
\Phi_ {0}: t \in \mathbb {R} \longmapsto \binom{a t + b + c   \mathrm{e} ^ {- t}}{a (2 t + 1) + 2 b - c   \mathrm{e} ^ {- t}}
$$

où $a , b$ et $c$ désignent trois constantes réelles . La méthode de la variation de la constante appliquée à ce système diférentiel consiste à rechercher une solution 

particulière qui soit de la forme 

$$
\Phi_ {1}: t \in \mathbb {R} \longmapsto \left( \begin{array}{c} a (t) t + b (t) + c (t)   \mathrm{e} ^ {- t} \\ a (t) (2 t + 1) + 2 b (t) - c (t)   \mathrm{e} ^ {- t} \\ a (t) - 2 c (t)   \mathrm{e} ^ {- t} \end{array} \right)\tag{9}
$$

où $a , b$ et c désignent ici 3 fonctions de lR dans R On détermine la forme que doivent prendre les 3 fonctions inconnues $a , b$ et c pour que $\Phi _ { 1 }$ soit solution du système diférentiel $\left( \mathbf { S } _ { 5 } \right)$ en explicitant la relation $\Phi _ { 1 } ^ { \prime } ( t ) = \mathbf { A } \Phi _ { 1 } ( t ) + \mathbf { B } ( t )$ . On a 

$$
\Phi_ {1} ^ {\prime} (t) = \left( \begin{array}{c} a (t) + a ^ {\prime} (t) t + b ^ {\prime} (t) + c ^ {\prime} (t) \mathrm{e} ^ {- t} - c (t) \mathrm{e} ^ {- t} \\ 2 a (t) + a ^ {\prime} (t) (2 t + 1) + 2 b ^ {\prime} (t) + c (t) \mathrm{e} ^ {- t} - c ^ {\prime} (t) \mathrm{e} ^ {- t} \\ a ^ {\prime} (t) - 2 c ^ {\prime} (t) \mathrm{e} ^ {- t} + 2 c (t) \mathrm{e} ^ {- t} \end{array} \right)
$$

et 

$$
\mathrm{A}   \Phi_ {1} (t) + \mathrm{B} (t) = \left( \begin{array}{c} 2 x (t) - y (t) + 2 z (t) + t   \mathrm{e} ^ {t} \\ 1 0 x (t) - 5 y (t) + 7 z (t) + \cos (t) \\ 4 x (t) - 2 y (t) + 2 z (t) + t ^ {2} \end{array} \right)
$$

ce qui conduit aux conditions suivantes pour $a ^ { \prime } , b ^ { \prime }$ et $c ^ { \prime }$ 

$$
\left\{ \begin{array}{l l} a ^ {\prime} (t) t + b ^ {\prime} (t) + c ^ {\prime} (t) \mathrm{e} ^ {- t} = t \mathrm{e} ^ {t} \\ a ^ {\prime} (t) (2 t + 1) + 2 b ^ {\prime} (t) - c ^ {\prime} (t) \mathrm{e} ^ {- t} = \cos (t) \\ a ^ {\prime} (t) - 2 c ^ {\prime} (t) \mathrm{e} ^ {- t} = t ^ {2} \end{array} \right..
$$

En résolvant ce système linéaire d 'inconnues $a ^ { \prime } ( t ) , b ^ { \prime } ( t )$ et $c ^ { \prime } ( t )$ , on obtient 

$$
\left\{ \begin{array}{l l} a ^ {\prime} (t) = 3 t ^ {2} - 2 \cos (t) + 4 t \mathrm{e} ^ {t} \\ b ^ {\prime} (t) = - t ^ {2} (3 t + 1) + (2 t + 1) \cos (t) - (4 t + 1) t \mathrm{e} ^ {t} \\ c ^ {\prime} (t) = (t ^ {2} - \cos (t) + 2 t \mathrm{e} ^ {t}) \mathrm{e} ^ {t} \end{array} \right..
$$

<sup>,</sup> <sup>•</sup> On en dedmt ${ \mathrm { q u e } } ^ { ( 4 1 ) }$ pour tout $t \in \mathbb { R }$ 

$$
a (t) = \int (3 t ^ {2} - 2 \cos (t) + 4 t \mathrm{e} ^ {t}) \mathrm{d} t = t ^ {3} - 2 \sin (t) + 4 (t - 1) \mathrm{e} ^ {t},
$$

Compte tenu de (9) , une solution particulière du système diférentiel $( \mathbf { S } _ { 5 } )$ est donc 

$$
\Phi_ {1}: t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \frac {1}{4} t ^ {4} - \frac {1}{3} t ^ {3} + t ^ {2} - 2 t + 2 + \left(4 t - \frac {1 5}{2}\right) \mathrm{e} ^ {t} + \frac {3}{2} \cos (t) + \frac {1}{2} \sin (t) \\ \frac {1}{2} t ^ {4} + \frac {1}{3} t ^ {3} - t ^ {2} + 2 t - 2 + \left(9 t - \frac {3 5}{2}\right) \mathrm{e} ^ {t} + \frac {9}{2} \cos (t) + \frac {1}{2} \sin (t) \\ t ^ {3} - 2 t ^ {2} + 4 t - 4 + (2 t - 3) \mathrm{e} ^ {t} + \cos (t) - \sin (t) \end{array} \right).
$$

On peut par ailleurs établir des résultats généraux donnant la forme d'une solution particulière du système non homogène en fonction de la forme du second membre B. La proposition suivante, que nous admettons, indique sous quelle forme chercher une solution particulière lorsque le second membre est constitué d'un produit de fonctions trigonométriques, exponentielles et polynomiales. 

PROPOSITION 20.6 Soient A une matrice de $\mathrm{M}_n(\mathbb{C})$ dont les valeurs propres distinctes deux à deux sont notées $\lambda_1, \ldots, \lambda_p$ et leurs multiplicités respectives $h_1, \ldots, h_p$ . Soient $\mu \in \mathbb{C}$ et $Q$ un polynôme de $\mathbb{C}^n[X]$ de degré $q$ . Le système différentiel
(S) $\mathrm{Y}'(t) = \mathrm{A}\,\mathrm{Y}(t) + \mathrm{e}^{\mu t} Q(t)$ admet une solution particulière de la forme $\Phi_1: t \mapsto \mathrm{e}^{\mu t} R(t)$ où $R$ désigne un polynôme de $\mathbb{C}^n[X]$ de degré
- $q$ si $\mu$ n'est pas valeur propre de A;
- inférieur ou égal à $q + h_i$ si $\mu = \lambda_i$ . 

## Remarques

1 . Si la matrice $\mathrm { A } \in \mathrm { M } _ { n } ( \mathbb { R } )$ n'a que des valeurs propres réelles , et si $\mu \in \mathbb { R }$ et $\mathrm { Q } \in \mathbb { R } ^ { n } [ X ]$ , une solution particulière du système diférentiel (S) est de la forme $\Phi _ { 1 } : t \mapsto \mathrm { e } ^ { \mu t } R ( t )$ où R désigne un polynôme de $\mathbb { R } ^ { n } [ X ]$ . Par contre, si la matrice $\mathbf { A } \in \mathrm { M } _ { n } ( \mathbb { R } )$ possède des valeurs propres qui ne sont pas réelles, il est nécessaire de se placer dans C pour appliquer la proposition 20.6. 

2 . La proposition 20.6 permet de traiter le cas où le second membre est de la forme cos (wt) Q (t) ou $\sin ( \omega t ) \ Q ( t )$ avec $\mathsf Q \in \mathbb R ^ { n } [ X ]$ et $\omega \in \mathbb { R } ^ { \ast }$ . Les solutions sont obtenues en prenant les parties réelles ou imaginaires des solutions du système $\mathrm { Y } ^ { \prime } ( t ) = \bar { \mathrm { A } ^ { \prime } } \mathrm { Y } ( t ) + \mathrm { e } ^ { \mathrm { i } \omega t } \bar { \mathrm { Q } } ( t )$ 

En complément à l'utilisation de la proposition 20 . 6 , le résultat suivant est utile en pratique puisqu'il permet , lorsque le second membre a une expression compliquée, de scinder la résolution du système en plusieurs problèmes aux seconds membres plus simples . Ce résultat est la généralisation au cas des systèmes dif férentiels de la proposition 20.3 concernant les équations diférentielles . 

## PROPOSITION 20. 7 (Principe de superposition)

Pour $m \in \mathbb { N } ^ { * }$ , soient $\mathrm { B } _ { 1 } , \ldots , \mathrm { B } _ { m }$ des fonctions de R dans $\mathbb { R } ^ { n }$ . Si pour tout $k \in \{ 1 , \ldots , m \}$ la fonction $\Phi _ { k }$ de R dans $\mathbb { R } ^ { n }$ est une solution particulière du système différentiel 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} _ {k} (t)
$$

alors la fonction $\begin{array} { r } { \Phi : t \in \mathbb { R } \mapsto \sum _ { k = 1 } ^ { m } \Phi _ { k } } \end{array}$ est une solution particulière du système différentiel 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \sum_ {k = 1} ^ {m} \mathrm{B} _ {k} (t).
$$

Exemple Considérons à nouveau le système diférentie 

$$
\left\{ \begin{array}{l} x ^ {\prime} (t) = 2 x (t) - y (t) + 2 z (t) + t \mathrm{e} ^ {t} \\ y ^ {\prime} (t) = 1 0 x (t) - 5 y (t) + 7 z (t) + \cos (t). \\ z ^ {\prime} (t) = 4 x (t) - 2 y (t) + 2 z (t) + t ^ {2} \end{array} \right.\tag{\((S_{5})\}
$$

Ce système diférentiel s 'écrit sous la forme matricielle 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} _ {1} (t) + \mathrm{B} _ {2} (t) + \mathrm{B} _ {3} (t)
$$

où 

$$
\mathrm{Y} (t) = \left( \begin{array}{l} x (t) \\ y (t) \\ z (t) \end{array} \right), \qquad \mathrm{A} = \left( \begin{array}{r r r} 2 & - 1 & 2 \\ 1 0 & - 5 & 7 \\ 4 & - 2 & 2 \end{array} \right)
$$

et 

$$
\mathrm{B} _ {1} (t) = \left( \begin{array}{c} t   \mathrm{e} ^ {t} \\ 0 \\ 0 \end{array} \right), \quad \mathrm{B} _ {2} (t) = \left( \begin{array}{c} 0 \\ \cos (t) \\ 0 \end{array} \right), \quad \mathrm{B} _ {3} (t) = \left( \begin{array}{c} 0 \\ 0 \\ t ^ {2} \end{array} \right).
$$

D 'après le principe de superposition, une solution particulière du système $\mathrm { ( S _ { 5 } ) }$ est $\Phi _ { 1 } = \Phi _ { 1 , 1 } + \Phi _ { 1 , 2 } + \Phi _ { 1 , 3 }$ où pour $i \in \{ 1 , 2 , 3 \} , \Phi _ { 1 , i }$ est une solution particulière du système diférentiel 

$$
\left(\mathrm{S} _ {5, i}\right) \quad \mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} _ {i} (t).
$$

D'après la proposition 20.6, une solution particulière du système diférentiel $\left( \mathsf { S } _ { 5 , 1 } \right)$ est à rechercher sous la forme $\Phi _ { 1 , 1 } ( t ) : t \mapsto \mathrm { e } ^ { t } R ( t )$ où R est un vecteur-colonne dont chacune des trois composantes est un polynôme de JR [X] de degré au plus 1 (car 1 n 'est pas valeur propre de A) . Autrement dit , une solution particulière de $\mathrm { ( S } _ { 5 , 1 } )$ est à rechercher sous la forme 

$$
\Phi_ {1, 1} (t) = \mathrm{e} ^ {t} \left( \begin{array}{c} \alpha_ {1} t + \beta_ {1} \\ \alpha_ {2} t + \beta_ {2} \\ \alpha_ {3} t + \beta_ {3} \end{array} \right) = \left( \begin{array}{c} \mathrm{e} ^ {t} (\alpha_ {1} t + \beta_ {1}) \\ \mathrm{e} ^ {t} (\alpha_ {2} t + \beta_ {2}) \\ \mathrm{e} ^ {t} (\alpha_ {3} t + \beta_ {3}) \end{array} \right)
$$

avec $( \alpha _ { i } , \beta _ { i } ) ~ \in ~ \mathbb { R } ^ { 2 }$ pour tout $\begin{array} { r l r } { i } & { { } \in } & { \{ 1 , 2 , 3 \} } \end{array}$ . En explicitant l a relation $\Phi _ { 1 , 1 } ^ { \prime } ( t ) = \mathrm { A } \Phi _ { 1 , 1 } ( t ) + \mathrm { B } _ { 1 } ( t )$ correspondant fait que $\Phi _ { 1 , 1 }$ est solution du système diférentiel $( \mathrm { S } _ { 5 , 1 } )$ , on obtient que pour tout $t \in \mathbb { R }$ on doit avoir 

$$
\left\{ \begin{array}{l} \alpha_ {1}   t + \beta_ {1} + \alpha_ {1} = 2 (\alpha_ {1}   t + \beta_ {1}) - (\alpha_ {2}   t + \beta_ {2}) + 2 (\alpha_ {3}   t + \beta_ {3}) + t \\ \alpha_ {2}   t + \beta_ {2} + \alpha_ {2} = 1 0 (\alpha_ {1}   t + \beta_ {1}) - 5 (\alpha_ {2}   t + \beta_ {2}) + 7 (\alpha_ {3}   t + \beta_ {3}) \\ \alpha_ {3}   t + \beta_ {3} + \alpha_ {3} = 4 (\alpha_ {1}   t + \beta_ {1}) - 2 (\alpha_ {2}   t + \beta_ {2}) + 2 (\alpha_ {3}   t + \beta_ {3}) \end{array} \right.
$$

En identifiant les coeficients de monômes de même degré en t dans chacun des membres de chacune des équations précédentes, on obtient le système linéaire suivant dont $\left( \alpha _ { 1 } , \alpha _ { 2 } , \alpha _ { 3 } , \beta _ { 1 } , \beta _ { 2 } , \beta _ { 3 } \right)$ est solution 

$$
\left\{ \begin{array}{c} \alpha_ {1} - \alpha_ {2} + 2 \alpha_ {3} = 1 \\ - \alpha_ {1} + \beta_ {1} - \beta_ {2} + 2 \beta_ {3} = 0 \\ 1 0 \alpha_ {1} - 6 \alpha_ {2} + 7 \alpha_ {3} = 0 \\ - \alpha_ {2} + 1 0 \beta_ {1} - 6 \beta_ {2} + 7 \beta_ {3} = 0 \\ 4 \alpha_ {1} - 2 \alpha_ {2} + \alpha_ {3} = 0 \\ 4 \beta_ {1} - 2 \beta_ {2} + \beta_ {3} - \alpha_ {3} = 0 \end{array} . \right.
$$

$$
\alpha_ {1} = 4, \alpha_ {2} = 9, \alpha_ {3} = 2, \beta_ {1} = - \frac {1 5}{2}, \beta_ {2} = - \frac {3 5}{2} \text {et} \beta_ {3} = - 3.
$$

On en déduit qu'une solution particulière du système diférentie $( \mathrm { S } _ { 5 , 1 } )$ est 

$$
\Phi_ {1, 1}: t \in \mathbb {R} \longmapsto \left( \begin{array}{c} \mathrm{e} ^ {t} (4 t - 1 5 / 2) \\ \mathrm{e} ^ {t} (9 t - 3 5 / 2) \\ \mathrm{e} ^ {t} (2 t - 3) \end{array} \right).
$$

D 'après la proposition 20.6, une solution particulière du système diférentiel $( \mathrm { S } _ { 5 , 2 } )$ est à rechercher sous la forme $\Phi _ { 1 , 2 } : t \mapsto R _ { 1 } ( t ) \cos ( t ) + R _ { 2 } ( t )$ sin(t) où $R _ { 1 }$ et $R _ { 2 }$ sont des vecteurs colonnes dont chacune des trois composantes est un polynôme de JR[X] de degré au plus 0 (car i n'est pas valeur propre de A) . Autrement dit, on recherche $\Phi _ { 1 , 2 }$ sous la forme 

$$
\Phi_ {1, 2} (t) = \left( \begin{array}{l} \gamma_ {1 1} \cos (t) + \gamma_ {1 2} \sin (t) \\ \gamma_ {2 1} \cos (t) + \gamma_ {2 2} \sin (t) \\ \gamma_ {3 1} \cos (t) + \gamma_ {3 2} \sin (t) \end{array} \right) \quad \text { avec }   \gamma_ {i j} \in \mathbb {R}, \forall i \in \{1, 2, 3 \}, \forall j \in \{1, 2 \}.
$$

Comme précédemment, on obtient le système linéaire dont $( \gamma _ { i j } ) _ { i \in \{ 1 , 2 , 3 \} , j \in \{ 1 , 2 \} }$ est solution à partir de la condition $\Phi _ { 1 , 2 } ^ { \prime } ( t ) = \mathrm { A } \Phi _ { 1 , 2 } ( t ) + \mathrm { B } _ { 2 } \mathbf { \bar { ( } } t )$ traduisant le fait que $\Phi _ { 1 , 2 }$ doit être solution de $\left( \mathrm { S } _ { 5 , 2 } \right)$ . Ce système linéaire est 

$$
\left\{ \begin{array}{c} \gamma_ {1 2} - 2 \gamma_ {1 1} + \gamma_ {2 1} - 2 \gamma_ {3 1} = 0 \\ \gamma_ {2 2} - 1 0 \gamma_ {1 1} + 5 \gamma_ {2 1} - 7 \gamma_ {3 1} = 1 \\ \gamma_ {3 2} - 4 \gamma_ {1 1} + 2 \gamma_ {2 1} - 2 \gamma_ {3 1} = 0 \\ - \gamma_ {1 1} - 2 \gamma_ {1 2} + \gamma_ {2 2} - 2 \gamma_ {3 2} = 0 \\ - \gamma_ {2 1} - 1 0 \gamma_ {1 2} + 5 \gamma_ {2 2} - 7 \gamma_ {3 2} = 0 \\ - \gamma_ {3 1} - 4 \gamma_ {1 2} + 2 \gamma_ {2 2} - 2 \gamma_ {3 2} = 0 \end{array} \right.
$$

et sa résolution <sup><</sup>4<sup>2></sup> conduit à 

$$
\gamma_ {1 1} = \frac {3}{2}, \gamma_ {1 2} = \frac {1}{2}, \gamma_ {2 1} = \frac {9}{2}, \gamma_ {2 2} = \frac {1}{2}, \gamma_ {3 1} = 1, \gamma_ {3 2} = - 1.
$$

O n obtient pour solution particulière du système diférentiel $( \mathrm { S } _ { 5 , 2 } )$ 

$$
\Phi_ {1, 2}: t \longmapsto \left( \begin{array}{c} \frac {3}{2} \cos (t) + \frac {1}{2} \sin (t) \\ \frac {9}{2} \cos (t) + \frac {1}{2} \sin (t) \\ \cos (t) - \sin (t) \end{array} \right).
$$

Enfin, d'après la proposition 20.6, une solution particulière du système $\left( \mathrm { S } _ { 5 , 3 } \right)$ est à rechercher sous la forme $\Phi _ { 1 , 3 } : t \mapsto R ( t )$ où R est un vecteur colonne dont chacune des trois composantes est un polynôme de JR[X] de degré au plus 4 car $\lambda = 0$ est valeur propre double de A. On est cette fois-ci amené à résoudre un comme solution particulière $\Phi _ { 1 , 3 }$ du système diférentiel $( \mathrm { S } _ { 5 , 2 } )$ 

$$
\Phi_ {1, 3}: t \longmapsto \left( \begin{array}{c} \frac {1}{4} t ^ {4} - \frac {1}{3} t ^ {3} + t ^ {2} \\ \frac {1}{2} t ^ {4} + \frac {1}{3} t ^ {3} - t ^ {2} + 6 t - 4 \\ t ^ {3} - 2 t ^ {2} + 4 t - 2 \end{array} \right).
$$

D'après la proposition 20. 7, une solution particulière du système diférentiel $\mathrm { ( S _ { 5 } ) }$ est 

$$
\Phi_ {1}: t \longmapsto \left( \begin{array}{c} \mathrm{e} ^ {t} \left(4 t - \frac {1 5}{2}\right) + \frac {3}{2} \cos (t) + \frac {1}{2} \sin (t) + \frac {1}{4} t ^ {4} - \frac {1}{3} t ^ {3} + t ^ {2} \\ \mathrm{e} ^ {t} \left(9 t - \frac {3 5}{2}\right) + \frac {9}{2} \cos (t) + \frac {1}{2} \sin (t) + \frac {1}{2} t ^ {4} + \frac {1}{3} t ^ {3} - t ^ {2} + 6 t - 4 \\ \mathrm{e} ^ {t} \left(2 t - 3\right) + \cos (t) - \sin (t) + t ^ {3} - 2 t ^ {2} + 4 t - 2 \end{array} \right).
$$

On dispose de deux approches possibles pour déterminer une solution particulière d'un système diférentiel linéaire non homogène : la méthode de la variation de la constante d'une part et l'utilisation conjointe du principe de superposition et de la proposition 2 0 . 7 d'autre part . Selon les systèmes différentiels étudiés l'une ou l'autre approche calculatoire peut se révéler plus rapide, sans qu'il soit possible de donner de règle générale sur la méthode à privilégier . 

## 20.3.4 Équations diférentielles linéaires d'ordre n à coeficients constants

On appelle équation différentielle linéaire d’ordre n à coefficients constants une (44) ' · d"œ' · 11 d 1 " equat10n IHerentie e e a 1orme 

$$
y ^ {(n)} (t) + a _ {n - 1} y ^ {(n - 1)} (t) + \dots + a _ {1} y ^ {\prime} (t) + a _ {0} y (t) = b (t)\tag{E}
$$

où pour tout $k \in \{ 0 , \ldots , n - 1 \}$ le coeficient $a _ { k }$ est un réel et où b désigne une application continue sur un intervalle I de R 

L'étude d'une telle équation diférentielle se ramène à l 'étude du système difé rentiel du premier ordre de dimension n. Introduisons les inconnues auxiliaire $y _ { 1 } , \ldots , y _ { n - 1 }$ définies pour tout $t \in \mathbb { R }$ par 

$$
\left\{ \begin{array}{c} y _ {1} (t) = y ^ {\prime} (t) \\ y _ {2} (t) = y ^ {\prime \prime} (t) \\ \vdots \\ y _ {n - 2} (t) = y ^ {(n - 2)} (t) \\ y _ {n - 1} (t) = y ^ {(n - 1)} (t) \end{array} \right.\tag{10}
$$

L 'équation diférentielle (E) se réécrit sous la forme 

$$
y _ {n - 1} ^ {\prime} (t) = b (t) - a _ {n - 1} y _ {n - 1} (t) - \dots - a _ {1} y _ {1} (t) - a _ {0} y (t)\tag{11}
$$

(45) e t les relations ( 10) peuvent encore s'écrire 

$$
\left\{ \begin{array}{c} y ^ {\prime} (t) = y _ {1} (t) \\ y _ {1} ^ {\prime} (t) = y _ {2} (t) \\ \vdots \\ y _ {n - 2} ^ {\prime} (t) = y _ {n - 1} (t) \end{array} \right.\tag{12}
$$

En posant 

$$
\mathrm{Y} (t) = \left( \begin{array}{c} y (t) \\ y _ {1} (t) \\ \vdots \\ y _ {n - 2} (t) \\ y _ {n - 1} (t) \end{array} \right), \qquad \mathrm{B} (t) = \left( \begin{array}{c} 0 \\ 0 \\ \vdots \\ 0 \\ b (t) \end{array} \right)
$$

et 

$$
A = \left( \begin{array}{c c c c c} 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ \vdots & & & & \\ 0 & 0 & 0 & 0 & 1 \\ - a _ {0} & - a _ {1} & - a _ {2} & - a _ {n - 2} & - a _ {n - 1} \end{array} \right),
$$

le système diférentiel constitué des équations ( 1 1 ) et ( 1 2) s'écrit sous la form matricielle 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} (t).\tag{S}
$$

Il est donc inutile de développer un cadre théorique propre à ce type d'équation $\mathbf { D } ^ { \prime } \mathbf { u n }$ point de vue calculatoire, la première composante $\phi _ { 1 } ( t )$ du vecteur $\Phi ( t )$ qui est la solution générale du système diférentiel linéaire (S) fournit la solution générale de l'équation diférentielle (E) . 

Exemple L'équation diférentielle linéaire d 'ordre 3 

$$
(\mathrm{E} _ {9}) y ^ {\prime \prime \prime} (t) - 2 y ^ {\prime} (t) - y (t) = 0
$$

admet pour système diférentiel linéaire du premier ordre associé $\mathrm { Y } ^ { \prime } ( t ) = \mathbf { A } \mathrm { Y } ( t )$ où 

$$
A = \left( \begin{array}{c c c} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 2 & 0 \end{array} \right).
$$

La matrice A admet 3 valeurs propres distinctes qui sont 

$$
\lambda_ {1} = - 1, \quad \lambda_ {2} = \frac {1}{2} (1 + \sqrt {5}) \quad \text {et} \quad \lambda_ {3} = \frac {1}{2} (1 - \sqrt {5})
$$

La matrice A est donc diagonalisable et les sous-espaces propres associés à chacune des 3 valeurs propres sont engendrés respectivement par les 3 vecteurs propres 

$$
\mathrm{U} _ {1} = \left( \begin{array}{c} 1 \\ - 1 \\ 1 \end{array} \right), \quad \mathrm{U} _ {2} = \left( \begin{array}{c} 1 \\ \lambda_ {2} \\ 1 + \lambda_ {2} \end{array} \right) \quad \text {et} \quad \mathrm{U} _ {3} = \left( \begin{array}{c} 1 \\ \lambda_ {3} \\ 1 + \lambda_ {3} \end{array} \right).
$$

D'après le théorème 20.4, la solution générale du système différentiel est 

$$
\Phi_ {0}: t \in \mathbb {R} \longmapsto \left( \begin{array}{c} C _ {1}   \mathrm{e} ^ {- t} + C _ {2}   \mathrm{e} ^ {\lambda_ {2}   t} + C _ {3}   \mathrm{e} ^ {\lambda_ {3}   t} \\ - C _ {1}   \mathrm{e} ^ {- t} + C _ {2}   \lambda_ {2}   \mathrm{e} ^ {\lambda_ {2}   t} + C _ {3}   \lambda_ {3}   \mathrm{e} ^ {\lambda_ {3}   t} \\ C _ {1}   \mathrm{e} ^ {- t} + C _ {2}   (1 + \lambda_ {2})   \mathrm{e} ^ {\lambda_ {2}   t} + C _ {3}   (1 + \lambda_ {3})   \mathrm{e} ^ {\lambda_ {3}   t} \end{array} \right)
$$

où $C _ { 1 } , C _ { 2 }$ et $C _ { 3 }$ désignent trois constantes réelles . On en déduit que la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 9 } \right)$ est 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto C _ {1} \mathrm{e} ^ {- t} + C _ {2} \mathrm{e} ^ {\lambda_ {2} t} + C _ {3} \mathrm{e} ^ {\lambda_ {3} t}.
$$

On rencontre très fréquemment dans les applications issues de la physique des équations diférentielles linéaires du second ordre à coeficients constants. Nous détaillons dans la partie qui suit les propriétés de ces équations diférentielles que nous obtiendrons à partir des propriétés générales établies pour les systèmes diférentiels d'ordre 2 . 

## 20.4 Équations diférentielles linéaires du second ordre à coeficients constants

On appelle non homogène à coeficients constants une équation diférentielle de la forme 

$$
\mathrm{(E)} y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = g (t)
$$

où g est une application réelle définie sur un intervalle I et a, b sont deux réels. 

Nous allons utiliser les résultats concernant les systèmes diférentiels du premier ordre pour obtenir les propriétés des équations diférentielles du second ordre à coeficients constants. Introduisons la fonction inconnue $z = y ^ { \prime }$ . L'équation diférentielle (E) s'écrit alors 

$$
z ^ {\prime} (t) + a z (t) + b y (t) = g (t).
$$

Ainsi , résoudre l'équation diférentielle (E) revient à résoudre le système difé- rentiel 

$$
\left\{ \begin{array}{l} y ^ {\prime} (t) = z (t) \\ z ^ {\prime} (t) = - a z (t) - b y (t) + g (t) \end{array} \right.\tag{S}
$$

que l'on peut exprimer sous forme matricielle de la manière suivante : 

$$
\binom{y ^ {\prime} (t)}{z ^ {\prime} (t)} = \left( \begin{array}{c c} 0 & 1 \\ - b & - a \end{array} \right) \binom{y (t)}{z (t)} + \binom{0}{g (t)}.
$$

Dans la suite de cette partie, nous utiliserons les notations suivantes 

$$
\mathrm{A} = \left( \begin{array}{c c} 0 & 1 \\ - b & - a \end{array} \right), \quad \mathrm{B} (t) = \binom{0}{g (t)} \quad \text {et} \quad \mathrm{Y} (t) = \binom{y (t)}{z (t)}.
$$

Avec ces notations , le système diférentiel (S) s 'écrit 

$$
\mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} (t).
$$

Notons qu'une fois la solution générale <I> du système diférentiel (S) déterminée, la solution générale de l'équation diférentielle (E) coïncide avec la première composante de la fonction <I>. 

## 20.4.1 Équations diférentieles homogènes

Considérons l 'équation diférentielle homogène 

$$
(\mathbf {E} _ {0}) y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = 0
$$

associée à l'équation diférentielle (E) et le système diférentiel homogène 

$$
(\mathrm{S} _ {0}) \quad \mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t)
$$

associé au système diférentiel (S) . 

Exploitons les résultats établis pour les systèmes diférentiels afin d'expliciter l 'expression de la solution générale de l'équation diférentielle homogène $\left( \mathbf { E } _ { 0 } \right)$ e n fonction des valeurs prises par les coeficients a e t b. Rappelons que s i $\Phi _ { 0 }$ désigne une solution du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ alors $\Phi _ { 0 }$ est une application de lR dans $\mathbb { R } ^ { 2 }$ dont la première fonction composante est solution de l'équation diférentielle (Eo ) . 

Le polynôme caractéristique de l a matrice A est $P = X ^ { 2 } + a X + b$ . Trois situations distinctes se présentent selon le signe du discriminant $\Delta = a ^ { 2 } - 4 b$ 

1. Si $\Delta > 0$ , la matrice A possède deux valeurs propres réelles distinctes 

$$
\lambda_ {1} = \frac {- a + \sqrt {a ^ {2} - 4 b}}{2} \qquad \text {et} \qquad \lambda_ {2} = \frac {- a - \sqrt {a ^ {2} - 4 b}}{2}.
$$

La matrice A est donc diagonalisable<sup><46l</sup> dans lR et on ${ \mathrm { v e r i f i e } } ^ { ( 4 7 ) }$ qu'une base de vecteurs propres est $\left( \mathrm { U } _ { 1 } , \mathrm { U } _ { 2 } \right)$ où 

$$
\mathrm{U} _ {1} = \binom{1}{\lambda_ {1}} \qquad \text {et} \qquad \mathrm{U} _ {2} = \binom{1}{\lambda_ {2}}.
$$

D 'après le théorème 20.4, les solutions du système diférentiel (So ) sont 

$$
\begin{array}{r l} & {\Phi_ {0} (t) = \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} \mathrm{U} _ {1} + \kappa_ {2} \mathrm{e} ^ {\lambda_ {2} t} \mathrm{U} _ {2} = \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} \left( \begin{array}{l} 1 \\ \lambda_ {1} \end{array} \right) + \kappa_ {2} \mathrm{e} ^ {\lambda_ {2} t} \left( \begin{array}{l} 1 \\ \lambda_ {2} \end{array} \right)} \\ & {\qquad = \binom{\kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} + \kappa_ {2} \mathrm{e} ^ {\lambda_ {2} t}}{\kappa_ {1} \lambda_ {1} \mathrm{e} ^ {\lambda_ {1} t} + \kappa_ {2} \lambda_ {2} \mathrm{e} ^ {\lambda_ {2} t}},} \end{array}
$$

où $\kappa _ { 1 }$ et $\kappa _ { 2 }$ désignent deux constantes réelles . La solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ , qui coïncide avec la première composante de $\Phi _ { 0 }$ , est donc 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} + \kappa_ {2} \mathrm{e} ^ {\lambda_ {2} t}.
$$

2 . Si $\Delta = 0 ,$ la matrice A possède une valeur propre réelle double $\textstyle \lambda = - { \frac { 1 } { 2 } } a$ dont l e sous-espace propre associé 

$$
\mathcal {E} _ {\lambda} = \left\{(u _ {1}, u _ {2}) \in \mathbb {R} ^ {2} \mid 2 b   u _ {1} + a   u _ {2} = 0 \right\}
$$

est de dimension 1 . La matrice A n 'est donc pas diagonalisable. D 'après le théorème 20.5, les solutions du système diférentielle $\left( \mathbf { S } _ { 0 } \right)$ sont donc de la forme 

$$
\mathrm{Y} (t) = \mathrm{e} ^ {\lambda t} \binom{R _ {1, 1} (t)}{R _ {1, 2} (t)},
$$

où $R _ { 1 , 1 }$ et $R _ { 1 , 2 }$ sont deux polynômes de degré inférieur ou égal à 1 . On en déduit que les solutions de l'équation diférentielle (Eo ) sont de la forme 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto \mathrm{e} ^ {\lambda t} \left(\kappa_ {1} t + \kappa_ {2}\right),\tag{13}
$$

où $\kappa _ { 1 }$ et $\kappa _ { 2 }$ désignent deux constantes réelles. On vérifiera que l'on dispose bien de la solution générale de l 'équation diférentielle (Eo ) en établissant que toute solution de la forme (13) est bien une solution de $\left( \mathbf { E } _ { 0 } \right)$ 

3 . Si $\Delta < 0$ , la matrice A possède deux valeurs propres complexes conjuguées 

$$
\lambda_ {1} = \frac {- a + \mathrm{i} \sqrt {4 b - a ^ {2}}}{2} \qquad \text {et} \qquad \lambda_ {2} = \frac {- a - \mathrm{i} \sqrt {4 b - a ^ {2}}}{2} = \overline {{\lambda_ {1}}}.
$$

La matrice A est donc diagonalisable dans <C et on vérifie aisément qu'une base de vecteurs propres est $( \mathrm { U } _ { 1 } , \mathrm { U } _ { 2 } )$ où 

$$
U _ {1} = \binom{1}{\lambda_ {1}} \qquad \text {et} \qquad U _ {2} = \binom{1}{\lambda_ {2}} = \left(\frac {1}{\lambda_ {1}}\right).
$$

D 'après le théorème 20.4, les solutions complexes du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ ont pour expression 

$$
\Phi_ {0} (t) = \kappa_ {1}   \mathrm{e} ^ {\lambda_ {1} t}   \mathrm{U} _ {1} + \kappa_ {2}   \mathrm{e} ^ {\lambda_ {2} t}   \mathrm{U} _ {2} = \kappa_ {1}   \mathrm{e} ^ {\lambda_ {1} t}   \binom{1}{\lambda_ {1}} + \kappa_ {2}   \mathrm{e} ^ {\overline {{\lambda_ {1}}} t}   \left(\frac {1}{\lambda_ {1}}\right)
$$

où $\kappa _ { 1 }$ et $\kappa _ { 2 }$ désignent deux constantes complexes. L'expression de la so lution générale du système diférentiel $\left( \mathbf { S } _ { 0 } \right)$ faisant intervenir des nombres complexes, transformons cette expression de sorte de n'avoir que des quantités réelles . La condition d'appartenance de $\Phi _ { 0 }$ à l'ensemble des fonction de lR. dans $\mathbb { R } ^ { 2 }$ implique que pour tout $t \in \mathbb { R }$ on a $\overline { { \Phi _ { 0 } ( t ) } } = \Phi _ { 0 } ( t )$ . On en déduit que nécessairement $\kappa _ { 2 } = \overline { { \kappa _ { 1 } } }$ . Désignons par a la partie réelle de $\lambda _ { 1 }$ et par $\beta$ sa partie imaginaire. La solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ qui correspond à la première composante de $\Phi _ { 0 }$ est donc donnée pour tout $t \in \mathbb { R }$ par 

$$
\begin{array}{r l} & {\phi_ {0} (t) = \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} + \kappa_ {2} \mathrm{e} ^ {\lambda_ {2} t} = \kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t} + \overline {{\kappa_ {1}}} \mathrm{e} ^ {\overline {{\lambda_ {1}}} t}} \\ & {\qquad = 2 \mathcal {R e} (\kappa_ {1} \mathrm{e} ^ {\lambda_ {1} t}) = 2 \mathrm{e} ^ {\alpha t} (c _ {1} \cos (\beta t) + c _ {2} \sin (\beta t)).} \end{array}
$$

La solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ est donc 

$$
\phi_ {0} (t): t \in \mathbb {R} \longmapsto \mathrm{e} ^ {\alpha t} \left(C _ {1} \cos (\beta t) + C _ {2} \sin (\beta t)\right),
$$

où $C _ { 1 }$ et $C _ { 2 }$ désignent deux constantes réelles. 

L'étude qui vient d'être efectuée met en évidence le rôle du discriminant du trinôme $X ^ { 2 } + a X + b ;$ correspondant au polynôme caractéristique de la matrice A associée au système diférentiel $\left( \mathrm { S } _ { 0 } \right)$ dans la forme prise par les solutions de l'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ 

## DÉFINITION 2 0 . 3 (Equation caractéristique)

tant donnés deux réels a et b, on appel e <sup>équation</sup> <sup>caractéristique</sup> associée <sup>à</sup> l’équation différentielle 

$$
y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = 0,\tag{\((E_0)\}
$$

l’équation polynomiale du second degré 

$$
x ^ {2} + a x + b = 0.\tag{C}
$$

Le théorème suivant donnant la solution générale de l'équation diférentielle (Eo) est une conséquence de l'étude que nous avons efectuée. 

THÉoRÈME 20.8 La forme de la solution générale de l’équation différentielle $\left( \mathbf { E } _ { 0 } \right)$ est déterminée par le signe du discriminant $\Delta = a ^ { 2 } - 4 b$ de l’équation caractéristique qui lui est associée 

$\pmb { x } S i \Delta > 0 ,$ , l’équation caractéristique (C) admet deux solutions réelles distinctes $r _ { 1 } , r _ { 2 }$ et la solution générale de l’équation différentielle $\left( \mathbf { E } _ { 0 } \right)$ est 

$$
t \in \mathbb {R} \longmapsto c _ {1} \mathrm{e} ^ {r _ {1} t} + c _ {2} \mathrm{e} ^ {r _ {2} t}, \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

$\pmb { x } S i \Delta = 0$ , l’équation caractéristique (C) admet une unique solution réelle $r _ { 0 }$ et la solution générale de l’équation différentielle $\left( \mathbf { E } _ { 0 } \right)$ est 

$$
t \in \mathbb {R} \longmapsto (c _ {1} t + c _ {2}) \mathrm{e} ^ {r _ {0} t}, \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

$\pmb { x } S i \Delta < 0$ , l’équation caractéristique (C) admet deux solutions réelles complexes conjuquées $\displaystyle r _ { 1 } = \alpha + \mathrm { i } \beta , r _ { 2 } = \alpha + \mathrm { i } \beta , \alpha \in \mathbb R , \beta \in \mathbb R ^ { * }$ et la solution générale de l’équation différentielle $\left( \mathbf { E } _ { 0 } \right)$ est 

$$
t \in \mathbb {R} \longmapsto \mathrm{e} ^ {\alpha t} \left(c _ {1} \cos (\beta t) + c _ {2} \sin (\beta t)\right), \quad \left(c _ {1}, c _ {2}\right) \in \mathbb {R} ^ {2}.
$$

## Exemples

1 . Considérons l'équation diférentielle linéaire du second ordre homogène et à coeficients constants 

$$
(\mathrm{E} _ {1 0, 0}) y ^ {\prime \prime} (t) + 3 y ^ {\prime} (t) + 2 y (t) = 0.
$$

Elle admet pour équation caractéristique $x ^ { 2 } + 3 x + 2 = 0 .$ . Cette équation caractéristique admet deux racines réelles distinctes : $r _ { 1 } = - 1$ et $r _ { 2 } = - 2 .$ . La solution générale de l'équation $\left( \operatorname { E } _ { 1 0 , 0 } \right)$ est donc 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto c _ {1} \mathrm{e} ^ {- t} + c _ {2} \mathrm{e} ^ {- 2 t} \quad \text {   avec   } \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

2 . Considérons l'équation diférentielle 

$$
\left(\mathrm{E} _ {1 1, 0}\right) \quad y ^ {\prime \prime} (t) + y (t) = 0.
$$

L'équation caractéristique $x ^ { 2 } + 1 = 0$ admet deux racines complexes conjuguées : $r _ { 1 } = \mathrm { i }$ et $r _ { 2 } = - \mathrm { i }$ . La solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 1 , 0 } \right)$ est donc 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto c _ {1} \cos (t) + c _ {2} \sin (t) \quad \text {   avec   } \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

On déduit de la proposition 20.5 et du théorème 20.8 la proposition suivante. 

PROPOSITION 20.8 (Eo) est un espace vectoriel sur R de dimension 2. 

EXERCICE 3 Trouver la solution générale des équations diférentielles suivantes . 

$\begin{array}{l}1 - y^{\prime \prime}(t) - 2\sqrt{2} y^{\prime}(t) + 2y(t) = 0.\\ 2 - y^{\prime \prime}(t) - 4y^{\prime}(t) + 5y(t) = 0.\\ 3 - y^{\prime \prime}(t) + y^{\prime}(t) - 12y(t) = 0. \end{array}$ 

## 20.4.2 Équations diférentielles non homogènes

Compte tenu du fait qu'une équation diférentielle linéaire du second ordre peut s'écrire sous la forme d'un système diférentiel du premier ordre de dimension $^ { 2 , }$ i l résulte d u théorème 2 0 . 6 que l a solution générale d e l'équation diférentielle linéaire du second ordre non homogène à coeficients constants 

$$
y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = g (t)\tag{E}
$$

où $g$ désigne une application continue sur un intervalle I de lR est la somme de la solution générale $\phi _ { 0 }$ de l'équation diférentielle homogène 

$$
(\mathbf {E} _ {0}) y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = 0
$$

et d'une solution particulière $\phi _ { 1 }$ de l'équation diférentielle (E) . 

## Recherche d'une solution particulière évidente

Cette solution particulière de l 'équation diférentielle (E) peut être une solution « évidente 

Il est également possible d'obtenir la forme d 'une solution particulière de l'équa tion diférentielle (E) dans les quelques cas particuliers usuels . Ces résultats découlent de la proposition 20.6. 

.X Si $g ( t ) ~ = ~ P ( t )$ où P est un polynôme de $\mathbb { R } [ X ]$ de degré $n ,$ une solution particulière est de la forme $\phi _ { 1 } ( t ) = Q ( t )$ où $Q$ est un polynôme de JR[X] : 

- de degré n si 0 n 'est pas racine de l'équation caractéristique (C) ; 

- de degré n + 1 si 0 est racine simple de l 'équation caractéristique (C) 

- de degré n + 2 si 0 est racine double de l'équation caractéristique (C) 

X Si $g ( t ) = \mathrm { e } ^ { \delta t } P ( t )$ où ô est un réel non nul et P est un polynôme de JR [X] de degré $n ,$ une solution particulière est de la forme $\phi _ { 1 } ( t ) = \mathrm { e } ^ { \delta t } Q ( t )$ où $Q$ est un polynôme de JR[X] : 

- de degré n si ô n 'est pas racine de l'équation caractéristique (C) ; 

- de degré $n + 1$ si ô est racine simple de l'équation caractéristique (C) ; 

- de degré n + 2 si ô est racine double de l'équation caractéristique (C) . 

$\pmb { \cal X } \mathrm {  ~ \cal { S i } ~ } g ( t ) = P ( t ) \cos ( \delta t ) + Q ( t ) \sin ( \delta t )$ où $\delta$ est un réel non nul et $P , Q$ sont des polynômes de JR [X] , une solution particulière est de la forme 

$$
\phi_ {1} (t) = A (t) \cos (\delta t) + B (t) \sin (\delta t)
$$

où A et B sont deux polynômes de JR [X] : 

<sub>-</sub> de degré inférieur ou égal à max{deg(P) , deg(Q) } si i ô n'est pas racine de l'équation caractéristique (C) ; 

- de degré inférieur ou égal à max{ deg(P) , deg( Q ) } + 1 si i ô est racine de 8 l l'équation caractéristique 

Exemple Considérons l'équation diférentielle 

$$
\left(\mathrm{E} _ {1 0}\right) y ^ {\prime \prime} (t) + 3 y ^ {\prime} (t) + 2 y (t) = (t ^ {2} + 1) \mathrm{e} ^ {- t}.
$$

Il s'agit d'une équation diférentielle linéaire du second ordre à coeficients constants, non homogène. La solution générale de l'équation homogène associée à l'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ a été déterminée page 1056 ; il s'agit de 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto c _ {1} \mathrm{e} ^ {- t} + c _ {2} \mathrm{e} ^ {- 2 t} \quad \text {   avec   } \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

La forme du second membre de l 'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ nous suggère de rechercher une solution particulière de la forme 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto Q (t) \mathrm{e} ^ {- t}
$$

où $Q$ est un polynôme de degré $2 + 1 = 3$ (en efet -1 est racine simple de l'équation caractéristique $x ^ { 2 } + 3 x + 2 = 0 )$ . Soit $( a , b , c , d ) \in \mathbb { R } ^ { 4 }$ tel que 

$$
Q (t) = a t ^ {3} + b t ^ {2} + c t + d.
$$

On a 

$$
\phi_ {1} ^ {\prime \prime} (t) + 3 \phi_ {1} ^ {\prime} (t) + 2 \phi_ {1} (t) = \big (3 a t ^ {2} + (2 b + 6 a) t + c + 2 b \big) \mathrm{e} ^ {- t} = (t ^ {2} + 1) \mathrm{e} ^ {- t}.
$$

Par identification (deux polynômes sont égaux s'ils ont mêmes coeficients) il vient $a = { \textstyle { \frac { 1 } { 3 } } } , \ b = - 1$ et $c = 3$ (d pouvant être quelconque) . On en déduit qu'une solution particulière, correspondant au choix $d = 0 ,$ , de l'équation difé- rentielle $\left( \operatorname { E } _ { 1 0 } \right)$ est 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto \left(\frac {1}{3} t ^ {3} - t ^ {2} + 3 t\right) \mathrm{e} ^ {- t}.
$$

La solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ est donc 

$$
\phi : t \in \mathbb {R} \longmapsto \left(\frac {1}{3} t ^ {3} - t ^ {2} + 3 t + c _ {1}\right) \mathrm{e} ^ {- t} + c _ {2} \mathrm{e} ^ {- 2 t} \quad \text {   avec   } \quad (c _ {1}, c _ {2}) \in \mathbb {R} ^ {2}.
$$

EXERCICE 4 Résoudre l'équation diférentielle 

$$
y ^ {\prime \prime} (t) - 2 y ^ {\prime} (t) - 3 y (t) = 4 \mathrm{e} ^ {3 t}.
$$

Le résultat suivant, qui est un corollaire de la proposition 20 . 7, peut être utile dans la quête d'une solution particulière. 

## PROPOSITION 20.9 (Principe de superposition)

Soient b deux réels et $g _ { 1 } , \ldots , g _ { n }$ des applications continues sur un intervalle I de 1R. Si pour tout $k \in \{ 1 , \ldots , n \}$ , l 'application $\phi _ { k }$ est une solution particulière sur I de l 'équation diférentielle 

$$
y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = g _ {k} (t)
$$

alors l 'application $\scriptstyle \sum _ { k = 1 } ^ { n } \phi _ { k }$ est une solution particulière sur I de l 'équation diférentielle 

$$
y ^ {\prime \prime} (t) + a y ^ {\prime} (t) + b y (t) = \sum_ {k = 1} ^ {n} g _ {k} (t).
$$

## EXERCICE 5 Résoudre les équations diférentielles

$$
y ^ {\prime \prime} (t) + y (t) = \sin (t) \quad \mathrm{et} \quad y ^ {\prime \prime} (t) + y (t) = \sin (3 t).
$$

En déduire, à l'aide du principe de superposition, la solution générale de l'équation diférentielle $y ^ { \prime \prime } ( t ) + y ( t ) = \sin ^ { 3 } ( t )$ 

## Recherche d'une solution particulière par la méthode de la variation des constantes

Commençons par préciser que la méthode de la variation de la constante telle qu'elle a été présentée page 1021 pour la recherche d'une solution particulière d'une équation diférentielle linéaire du premier ordre ne s'applique pas telle quelle à la recherche d'une solution particulière d'une équation diférentielle linéaire du second ordre. 

Compte tenu du fait qu'une équation diférentielle linéaire du second ordre peut ${ \mathbf { s } } ^ { \prime } { \dot { \epsilon } }$ écrire sous la forme d'un système diférentiel du premier ordre de dimension $^ { 2 , }$ il est toutefois possible de déduire de la méthode de la variation de la constante pour les systèmes diférentiels du premier ordre, voir page 1045, une méthode qui peut permettre de déterminer une solution particulière d'une équation diférentielle linéaire du second ordre. 

L'équation diférentielle linéaire du second ordre non homogène à coeficients constants 

$$
\text {(E)} \quad y ^ {\prime \prime} (t) + a   y ^ {\prime} (t) + b   y (t) = g (t)
$$

où $g$ désigne une application continue sur un intervalle I de lR est équivalente au système diférentiel linéaire du premier ordre 

$$
(\mathrm{S}) \quad \mathrm{Y} ^ {\prime} (t) = \mathrm{AY} (t) + \mathrm{B} (t)
$$

où, voir page 1053, 

$$
\mathrm{A} = \left( \begin{array}{c c} 0 & 1 \\ - b & - a \end{array} \right), \quad \mathrm{B} (t) = \binom{0}{g (t)} \quad \text {et} \quad \mathrm{Y} (t) = \binom{y (t)}{y ^ {\prime} (t)}.
$$

Désignons par $\left( \Psi _ { 1 } , \Psi _ { 2 } \right)$ une ${ \mathrm { b a s e } } ^ { ( 4 9 ) }$ de l'espace vectoriel des solutions du système diférentiel homogène $\left( \mathbf { S } _ { 0 } \right)$ associée à (S) . La solution générale du système diférentiel homogène (So) est 

$$
\Phi_ {0}: t \in \mathbb {R} \longmapsto c _ {1} \Psi_ {1} (t) + c _ {2} \Psi_ {2} (t) \in \mathbb {R} ^ {2}
$$

où $c _ { 1 }$ et $c _ { 2 }$ désignent deux constantes réelles. Appliquons la méthode de la variation de la constante pour les systèmes diférentiels du premier ordre et recherchons une solution particulière du système diférentiel (S) de la forme 

$$
\Phi_ {1}: t \in \mathbb {R} \longmapsto c _ {1} (t) \Psi_ {1} (t) + c _ {2} (t) \Psi_ {2} (t) \in \mathbb {R} ^ {2}.
$$

Pour tout $t \in \mathbb { R }$ , on a 

$$
\begin{array}{r} \Phi_ {1} ^ {\prime} (t) = c _ {1} ^ {\prime} (t) \Psi_ {1} (t) + c _ {2} ^ {\prime} (t) \Psi_ {2} (t) + c _ {1} (t) \Psi_ {1} ^ {\prime} (t) + c _ {2} (t) \Psi_ {2} ^ {\prime} (t) \\ \mathrm{A} \Phi_ {1} (t) + \mathrm{B} = c _ {1} (t) \mathrm{A} \Psi_ {1} (t) + c _ {2} (t) \mathrm{A} \Psi_ {2} (t) + \mathrm{B} (t). \end{array}
$$

Compte tenu du fait que $\Phi _ { 1 }$ doit être solution du système diférentiel (S) on doit avoir ${ \Phi } _ { 1 } ^ { \prime } ( t ) = \mathrm { A } \ { \Phi } _ { 1 } ( t ) + \mathrm { B }$ pour tout $t \in \mathbb { R }$ , autrement dit 

$$
c _ {1} ^ {\prime} (t)   \Psi_ {1} (t) + c _ {2} ^ {\prime} (t)   \Psi_ {2} (t) + c _ {1} (t)   \big (\underbrace {\Psi_ {1} ^ {\prime} (t) - \mathrm{A}   \Psi_ {1} (t)} _ {= 0} \big) + c _ {2} (t)   \big (\underbrace {\Psi_ {2} ^ {\prime} (t) - \mathrm{A}   \Psi_ {2} (t)} _ {= 0} \big) = \mathrm{B} (t).
$$

La fonction $\Phi _ { 1 }$ sera donc solution du système diférentiel (S) si pour tout $t \in I .$ $c _ { 1 } ^ { \prime } ( t ) \Psi _ { 1 } ( t ) + c _ { 2 } ^ { \prime } ( t ) \Psi _ { 2 } ( t ) = \mathrm { B } ( t ) , \mathrm { ~ c ~ }$ 'est-à-dire si 

$$
\forall t \in I \qquad \left\{ \begin{array}{l c l} c _ {1} ^ {\prime} (t)   \psi_ {1} ^ {\prime} (t) + c _ {2} ^ {\prime} (t)   \psi_ {2} ^ {\prime} (t) & = & g (t) \\ c _ {1} ^ {\prime} (t)   \psi_ {1} (t) + c _ {2} ^ {\prime} (t)   \psi_ {2} (t) & = & 0 \end{array} \right.\tag{14}
$$

où $\psi _ { 1 }$ et $\psi _ { 2 }$ qui désignent respectivement la première composante de $\Psi _ { 1 }$ et de $\Psi _ { 2 }$ correspondent aux vecteurs de base de l'espace vectoriel des solutions de l'équation diférentielle homogène $\left( \mathbf { E } _ { 0 } \right)$ associée à (E) . 

La première des deux équations du système ( 14) , compte tenu du fait que $\psi _ { 1 }$ et $\psi _ { 2 }$ sont solutions de l'équation homogène $\left( \mathbf { E } _ { 0 } \right)$ , vérifie successivement les équivalences suivantes : 

$$
\begin{array}{r l} & c _ {1} ^ {\prime} \psi_ {1} ^ {\prime} + c _ {2} ^ {\prime} \psi_ {2} ^ {\prime} = g \\ \Longleftrightarrow & c _ {1} ^ {\prime} \psi_ {1} ^ {\prime} + c _ {2} ^ {\prime} \psi_ {2} ^ {\prime} + c _ {1} \big (\underbrace {\psi_ {1} ^ {\prime \prime} + a \psi_ {1} ^ {\prime} + b \psi_ {1}} _ {= 0} \big) + c _ {2} \big (\underbrace {\psi_ {2} ^ {\prime \prime} + a \psi_ {2} ^ {\prime} + b \psi_ {2}} _ {= 0} \big) = g \\ \Longleftrightarrow & c _ {1} ^ {\prime} \psi_ {1} ^ {\prime} + c _ {1} \psi_ {1} ^ {\prime \prime} + c _ {2} ^ {\prime} \psi_ {2} ^ {\prime} + c _ {2} \psi_ {2} ^ {\prime \prime} + a (c _ {1} \psi_ {1} ^ {\prime} + c _ {2} \psi_ {2} ^ {\prime}) \\ & \qquad + b (c _ {1} \psi_ {1} + c _ {2} \psi_ {2}) = g \\ \Longleftrightarrow & (c _ {1} \psi_ {1} + c _ {2} \psi_ {2}) ^ {\prime \prime} + a (c _ {1} \psi_ {1} + c _ {2} \psi_ {2}) ^ {\prime} + b (c _ {1} \psi_ {1} + c _ {2} \psi_ {2}) = g, \end{array}
$$

la dernière équivalence utilisant la seconde équation du système ( 14) . La première des équations du système ( 14) exprime donc le fait que $c _ { 1 } \psi _ { 1 } + c _ { 2 } \psi _ { 2 }$ est solution de l'équation diférentielle (E) . 

On est en mesure d'indiquer le principe de la méthode de la variation des constantes pour une équation diférentielle linéaire du second ordre 

Méthode de la variation des constantes
Soient $\psi_{1}$ et $\psi_{2}$ deux solutions linéairement indépendantes de l’équation différentielle homogène ( $E_{0}$ ). La méthode de la variation des constantes pour une équation différentielle linéaire du second ordre consiste à rechercher une solution particulière $\phi$ de l’équation différentielle (E) sous la forme $\phi = c_{1}\psi_{1} + c_{2}\psi_{2}$ où $c_{1}$ et $c_{2}$ sont deux fonctions dérivables sur I telles que $c_{1}^{\prime}\psi_{1}+c_{2}^{\prime}\psi_{2}=0.$ 

On sera attentif au fait qu 'il faut , dans l 'utilisation de la méthode de la variation des constantes pour une équation diférentielle linéaire du second ordre, prendre en compte la condition $c _ { 1 } ^ { \prime } \psi _ { 1 } + c _ { 2 } ^ { \prime } \psi _ { 2 } = 0$ 

Exemple Considérons à nouveau l'équation diférentielle 

$$
\left(\mathrm{E} _ {1 0}\right) y ^ {\prime \prime} (t) + 3 y ^ {\prime} (t) + 2 y (t) = \left(t ^ {2} + 1\right) \mathrm{e} ^ {- t}
$$

étudiée page 1058. La solution générale de l'équation homogène associée à $\left( \operatorname { E } _ { 1 0 } \right)$ est 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto c _ {1} \mathrm{e} ^ {- t} + c _ {2} \mathrm{e} ^ {- 2 t} \quad \text {   avec   } \quad c _ {1}, c _ {2} \in \mathbb {R}.
$$

Utilisons la méthode de la variation des constantes pour déterminer une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ . On cherche cette solution particulière sous la forme 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto c _ {1} (t) \mathrm{e} ^ {- t} + c _ {2} (t) \mathrm{e} ^ {- 2 t}
$$

où $c _ { 1 }$ et $c _ { 2 }$ sont deux applications dérivables sur R vérifiant 

$$
\forall t \in \mathbb {R} c _ {1} ^ {\prime} (t) \mathrm{e} ^ {- t} + c _ {2} ^ {\prime} (t) \mathrm{e} ^ {- 2 t} = 0.
$$

Pour tout $t \in \mathbb { R } ,$ , on a 

$$
\begin{array}{l} \phi_ {1} ^ {\prime} (t) = - c _ {1} (t)   \mathrm{e} ^ {- t} - 2 c _ {2} (t)   \mathrm{e} ^ {- 2 t} + \underbrace {c _ {1} ^ {\prime} (t)   \mathrm{e} ^ {- t} + c _ {2} ^ {\prime} (t)   \mathrm{e} ^ {- 2 t}} _ {= 0} \\ \phi_ {1} ^ {\prime \prime} (t) = (c _ {1} (t) - c _ {1} ^ {\prime} (t))   \mathrm{e} ^ {- t} + 2 (2 c _ {2} (t) - c _ {2} ^ {\prime} (t))   \mathrm{e} ^ {- 2 t}, \end{array}
$$

de sorte que $\phi _ { 1 }$ est solution de l 'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ à la condition que 

$$
\forall t \in \mathbb {R} \quad - c _ {1} ^ {\prime} (t) \mathrm{e} ^ {- t} - 2 c _ {2} ^ {\prime} (t) \mathrm{e} ^ {- 2 t} = (t ^ {2} + 1) \mathrm{e} ^ {- t}.
$$

On pourra noter que cette relation correspond à la première équation du système ( 1 4) . On est donc amené à déterminer deux fonctions $c _ { 1 }$ et $c _ { 2 }$ dérivables sur R vérifiant 

$$
\forall t \in \mathbb {R} \qquad \left\{ \begin{array}{l l l} c _ {1} ^ {\prime} (t) \mathrm{e} ^ {- t} + c _ {2} ^ {\prime} (t) \mathrm{e} ^ {- 2 t} & = & 0 \\ - c _ {1} ^ {\prime} (t) \mathrm{e} ^ {- t} - 2 c _ {2} ^ {\prime} (t) \mathrm{e} ^ {- 2 t} & = & (t ^ {2} + 1) \mathrm{e} ^ {- t} \end{array} \right.
$$

En sommant ces deux équations, on établit que $c _ { 2 }$ vérifie 

$$
\forall t \in \mathbb {R} \qquad c _ {2} ^ {\prime} (t) = - (t ^ {2} + 1) \mathrm{e} ^ {t}.
$$

On en déduit que $c _ { 2 }$ est une primitive sur R de l'application $t \in \mathbb { R } \mapsto - ( t ^ { 2 } { + } 1 ) \mathrm { e } ^ { t }$ Cette primitive se calcule en ayant recourt à une (double) primitivation par parties<sup>'50l</sup> . On obtient $^ { ( 5 1 ) } \ c _ { 2 } : t \in \mathbb { R } \mapsto - ( t ^ { 2 } - 2 t + 3 ) \ \mathrm { e } ^ { t }$ . On en déduit alors que 

$$
\forall t \in \mathbb {R} \qquad c _ {1} ^ {\prime} (t) = - c _ {2} ^ {\prime} (t) \mathrm{e} ^ {- t} = t ^ {2} + 1
$$

puis ${ \mathrm { q u e } ^ { ( 5 1 ) } c _ { 1 } : t \in \mathbb { R } \mapsto \frac { 1 } { 3 } t ^ { 3 } + t }$ . Finalement, une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ est donnée pour $t \in \mathbb { R }$ par 

$$
\begin{array}{r l} & {\phi_ {1} (t) = c _ {1} (t) \mathrm{e} ^ {- t} + c _ {2} (t) \mathrm{e} ^ {- 2 t} = (\frac {1}{3} t ^ {3} + t) \mathrm{e} ^ {- t} - (t ^ {2} - 2 t + 3) \mathrm{e} ^ {- t}} \\ & {\qquad = (\frac {1}{3} t ^ {3} - t ^ {2} + 3 t + 3) \mathrm{e} ^ {- t}.} \end{array}
$$

Cette solution particulière est diférente de celle obtenue dans l'exemple de la page 1058, mais fournit la même solution générale pour l'équation diférentielle $\left( \operatorname { E } _ { 1 0 } \right)$ puisque pour tout $t \in \mathbb { R }$ 

$$
\phi_ {0} (t) + \phi_ {1} (t) = c _ {2} \mathrm{e} ^ {- 2 t} + \left(\frac {1}{3} t ^ {3} - t ^ {2} + 3 t + 3 + c _ {1}\right) \mathrm{e} ^ {- t} = c _ {2} \mathrm{e} ^ {- 2 t} + \left(\frac {1}{3} t ^ {3} - t ^ {2} + 3 t + c _ {3}\right) \mathrm{e} ^ {- t}
$$

où $c _ { 1 } , \ : c _ { 2 }$ et $c _ { 3 } = 3 + c _ { 1 }$ désignent des constantes réelles 

EXERCICE 6 En utilisant la méthode de la variation des constantes, dé- terminer la solution générale de l'équation diférentielle 

$$
y ^ {\prime \prime} (t) + y (t) = \sin^ {3} (t).
$$

Le résultat suivant concernant le problème de Cauchy associé à l'équation dif férentielle (E) est un corollaire du théorème 20.7. 

THÉORÈME 20.9 (Théorème de Cauchy)
Étant donnés $(\eta_{0},\eta_{1})\in\mathbb{R}^{2}$ et $t_{0}\inR$ , il existe une unique solution au problème de Cauchy constitué de l'équation différentielle (E) et des conditions $y(t_{0})=\eta_{0}$ et $y'(t_{0})=\eta_{1}$ . 

## Étude du pendule simple

Un pendule simple est formé d'une boule de masse m suspendu par un fil supposé sans masse et de longueur e. On désigne par B l'angle entre la verticale passant par le point de fixation et la direction du fil. Négligeons dans un premier temps les frottements associés au déplacement du pendule dans l'air. En ayant recours aux principes de la mécanique, on peut établir qu'écarté de sa position d'équilibre d 'un angle $\theta _ { 0 }$ à un instant pris comme instant initial , le pendule évolue vers sa position de repos dans un mouvement gouverné par l'équation diférentielle 

$$
(\mathrm{E} _ {1 1}) \qquad \theta^ {\prime \prime} (t) + \omega_ {0} \sin (\theta (t)) = 0
$$

où $\omega _ { 0 } = \sqrt { g / \ell } ,$ g désignant l'accélération de la pesanteur $( g \approx 9 , 8 1 \mathrm { m } \mathrm { s } ^ { - 2 } )$ sous la condition initiale $\theta ( 0 ) = \theta _ { 0 }$ . Si le pendule est lâché sans vitesse initiale, on a également pour condition initiale $\theta ^ { \prime } ( 0 ) = 0$ . L'équation diférentielle $\left( \operatorname { E } _ { 1 1 } \right)$ est une équation diférentielle non linéaire qu'il est dificile de résoudre. Comme sin $( \theta ) \underset { 0 } { \sim } \theta ,$ on a coutume de faire l'approximation suivante lorsque l'angle $\theta _ { 0 }$ est petit : 

$$
\sin (\theta) \approx \theta .
$$

Sous cette hypothèse, au lieu de l'équation diférentielle $\left( \operatorname { E } _ { 1 1 } \right)$ , on considère l'équation diférentielle suivante pour étudier l 'évolution du pendule au cours du temps : 

$$
(\mathrm{E} _ {1 2}) \qquad \theta^ {\prime \prime} (t) + \omega_ {0} ^ {2} \theta (t) = 0.
$$

L'équation diférentielle $\left( \operatorname { E } _ { 1 2 } \right)$ est une équation diférentielle linéaire homogène du second ordre à coeficients constants. L'équation caractéristique qui lui est associée est $x ^ { 2 } + \omega _ { 0 } ^ { 2 } = 0 .$ . Elle admet deux solutions complexes conjuguées $r _ { 1 } ~ = \mathrm { i } \omega _ { 0 }$ et $r _ { 2 } ~ = ~ - \mathrm { i } \omega _ { 0 }$ . D 'après le théorème 20.8, la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 2 } \right)$ est 

$$
\theta : t \in [ 0, + \infty [ \longmapsto c _ {1} \cos (\omega_ {0} t) + c _ {2} \sin (\omega_ {0} t)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/6c31dc47f02b6cda1fba16abd230a43aa2d7db83372bbfc09d2cb9959de5a9f6.jpg)



Fig. 2 Un pendule simple.


avec $( c _ { 1 } , c _ { 2 } ) \in \mathbb { R } ^ { 2 }$ . D 'après le théorème 20.9, il existe une unique solution à l'équation diférentielle $\left( \operatorname { E } _ { 1 2 } \right)$ qui satisfasse aux conditions initiales $\theta ( 0 ) = \theta _ { 0 }$ et $\theta ^ { \prime } ( 0 ) = 0$ . Les valeurs des constantes $c _ { 1 }$ et $c _ { 2 }$ correspondant à cette solution sont obtenues en résolvant le système linéaire 

$$
\left\{ \begin{array}{l} \theta (0) = \theta_ {0} \\ \theta^ {\prime} (0) = 0 \end{array} \right..
$$

On obtient $c _ { 1 } = \theta _ { 0 }$ et $c _ { 2 } = 0 .$ . L'unique solution de l 'équation diférentiell $\left( \operatorname { E } _ { 1 2 } \right)$ satisfaisant aux conditions initiales imposées est donc 

$$
\theta : t \in [ 0, + \infty [ \longmapsto \theta_ {0} \cos (\omega_ {0} t).
$$

Le pendule évolue donc au cours du temps entre les deux positions extrêmes correspondant aux angles $- \theta _ { 0 }$ et $\theta _ { 0 }$ selon un mouvement sinusoïdal de période $T _ { 0 } = 2 \pi / \omega _ { 0 }$ 

L'hypothèse consistant à négliger les frottements du pendule dans l'air au cours de son évolution n'est pas très réaliste. L'expérience montre $\mathrm { \tt q u ' u n }$ pendule une fois lâché va voir l'amplitude des oscillations de son mouvement décroître jusqu'à son arrêt complet. La résistance de l'air au déplacement du pendule va dissiper petit à petit l'énergie du pendule. On prend en compte la résistance de l'air en introduisant une force de frottement qui est proportionnelle à la vitesse. L'équation diférentielle régissant l'évolution du pendule au cours du temps devient 

$$
\theta^ {\prime \prime} (t) + \gamma \theta^ {\prime} (t) + \omega_ {0} ^ {2} \theta (t) = 0\tag{\( (E_{13}) \}
$$

où $\gamma$ est une constante positive ayant la dimension de l'inverse d'un temps. L'équation caractéristique (C) associée à l'équation diférentielle $\left( \operatorname { E } _ { 1 3 } \right)$ est $x ^ { 2 } + \gamma x + \omega _ { 0 } ^ { 2 } = 0$ . Le discriminant vaut $\Delta = \gamma ^ { 2 } - 4 \omega _ { 0 } ^ { 2 } = ( \gamma - 2 \omega _ { 0 } ) ( \gamma + 2 \omega _ { 0 } )$ O n distingue trois types de comportement selon les valeurs de $\gamma$ et w0 . 

$- \mathrm { \Delta } \mathrm { S i } \mathrm { \Delta } \gamma < 2 \omega _ { 0 }$ alors $\Delta < 0$ et l 'équation caractéristique (C) admet deux solutions complexes conjuguées qui sont 

$$
r _ {1} = - \frac {\gamma}{2} + \mathrm{i} \omega_ {1} \quad \text { et } \quad r _ {2} = - \frac {\gamma}{2} - \mathrm{i} \omega_ {1}
$$

où $\omega _ { 1 } = \sqrt { \omega _ { 0 } ^ { 2 } - \gamma ^ { 2 } / 4 }$ . D'après le théorème 20.8, la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 3 } \right)$ est 

$$
\theta : t \in [ 0, + \infty [ \longmapsto (c _ {1} \cos (\omega_ {1} t) + c _ {2} \sin (\omega_ {1} t)) e ^ {- \frac {1}{2} \gamma t}.
$$

L'unique solution satisfaisant aux conditions initiales imposées correspond aux valeurs $c _ { 1 } = \theta _ { 0 }$ et $\begin{array} { r } { c _ { 2 } = \frac { \gamma } { 2 \omega _ { 1 } } } \end{array}$ ea . Le pendule évolue donc au cours du temps selon un mouvement sinusoïdal amorti de période $\begin{array} { r } { T _ { 1 } = \frac { 2 \pi } { \omega _ { 1 } } } \end{array}$ à décroissance exponentielle. Illustrons la situation avec MAPLE. 

```txt
> w0:=0.5:
> theta0:=Pi/8:
> gama:=w0/4:
> w1:=sqrt(abs(gama^2/4-w0^2)):
> theta:=t->(theta0*cos(w1*t)+gama*theta0/(2*w1)*sin(w1*t))
    *exp(-gama*t/2):
> phi:=t->theta0*exp(-gama*t/2): # enveloppe de l'amortissement
> plot([theta(t),phi(t),-phi(t)],t=0..60); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/8c72d20b1d3fe592af274bbe5055ad305327756c8c47516c4da2ba124b1c5544.jpg)


- Si $\gamma = 2 \omega _ { 0 }$ alors $\Delta = 0$ et l'équation caractéristique (C) admet pour racine double $\begin{array} { r } { r = - \frac { 1 } { 2 } \gamma } \end{array}$ D'après le théorème 20.8, la solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 1 3 } \right)$ est 

$$
\theta : t \in [ 0, + \infty [ \longmapsto (c _ {1} t + c _ {2}) e ^ {- \frac {1}{2} \gamma t}.
$$

L'unique solution satisfaisant aux conditions initiales imposées correspond aux valeurs $c _ { 1 } = { \textstyle \frac { 1 } { 2 } } \gamma \theta _ { 0 }$ et $c _ { 2 } = \theta _ { 0 }$ . On a un mouvement d'amortissemen qualifié de critique. Illustrons la situation avec MAPLE. 

```txt
> w0:=0.5:
> theta0:=Pi/8:
> gama:=2*w0:
> theta:= t->(theta0+(1/2)*gama*theta0*t)*exp(-gama*t/2):
> plot(theta(t),t=0..60); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/c779665c5c2de4a6067d14f8790395d2b311472bc60c81debddc963031c3fc14.jpg)


<sub>-</sub> Si $\gamma > 2 \omega _ { 0 }$ alors $\Delta > 0$ et l'équation caractéristique (C) admet deux solutions réelles distinctes qui sont 

$$
r _ {1} = - \frac {\gamma}{2} + \sqrt {\frac {1}{4} \gamma^ {2} - \omega_ {0} ^ {2}} \quad \mathrm{et} \quad r _ {2} = - \frac {\gamma}{2} - \sqrt {\frac {1}{4} \gamma^ {2} - \omega_ {0} ^ {2}}.
$$

D 'après le théorème 20.8, la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 3 } \right)$ est 

$$
\theta : t \in [ 0, + \infty [ \longmapsto c _ {1} \mathrm{e} ^ {r _ {1} t} + c _ {2} \mathrm{e} ^ {r _ {2} t}.
$$

D 'après le théorème 20.9, il existe une unique solution à l'équation diféren tielle $\left( \operatorname { E } _ { 1 3 } \right)$ qui satisfasse aux conditions initiales $\theta ( 0 ) = \theta _ { 0 }$ et $\theta ^ { \prime } ( 0 ) = 0 .$ Les valeurs des constantes $c _ { 1 }$ et $c _ { 2 }$ correspondant à cette solution sont obtenues en résolvant le système linéaire 

$$
\left\{ \begin{array}{r c l} c _ {1} + c _ {2} & = & \theta_ {0} \\ r _ {1} c _ {1} + r _ {2} c _ {2} & = & 0 \end{array} \right..
$$

On obtient $\begin{array} { r } { c _ { 1 } = \frac { r _ { 2 } } { r _ { 2 } - r _ { 1 } } \theta _ { 0 } } \end{array}$ et $\begin{array} { r } { c _ { 2 } = \frac { r _ { 1 } } { r _ { 1 } - r _ { 2 } } \theta _ { 0 } } \end{array}$ . Comme $r _ { 1 }$ et $\boldsymbol { r _ { 2 } }$ sont deux réels négatifs, le pendule évolue au cours du temps selon un mouvement amorti et l'amortissement est d'autant rapide que 'Y est petit . Illustrons la situation avec MAPLE. 

```lisp
> w0:=0.5: theta0:=Pi/8: gama:=10*w0:
> r1:=-(gama/2)+sqrt(gama^2/4-w0^2):
> r2:=-(gama/2)-sqrt(gama^2/4-w0^2):
> theta:= t-> (r2/(r2-r1))*theta0*exp(r1*t)
+ (r1/(r1-r2))*theta0*exp(r2*t):
> plot(theta(t),t=0..60); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/1863203ce1947f5dbf7d9d3f40dae83ff1b7d20b1591dd05e1da73709eebf9b7.jpg)



Si le pendule est soumis une force extérieure $F$ , l 'équation diférentielle régissant l'évolution du pendule au cours du temps devient


$$
(\mathrm{E} _ {1 4}) \qquad \theta^ {\prime \prime} (t) + \gamma   \theta^ {\prime} (t) + \omega_ {0} ^ {2}   \theta (t) = F (t).
$$

Une situation courante est celle où la force $F$ est de la forme $F ( t ) = F _ { 0 } \cos ( \omega t )$ où $\omega$ est un réel positif donné et $F _ { 0 }$ un réel non nul. Il résulte du théorème 20.6 que la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ est la somme de la solution générale de l'équation diférentielle homogène $\left( \operatorname { E } _ { 1 3 } \right)$ et d'une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ 

Recherchons une solution particulière de l 'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ qui soit de la forme 

$$
\theta_ {1}: t \in [ 0, + \infty [ \longmapsto A \cos (\omega t) + B \sin (\omega t)
$$

où A et $B$ sont des constantes, voir page 1 058 (on notera que quelle que soit la valeur du réel $\omega ,$ l'imaginaire pur i w n 'est pas solution de l 'équation caractéristique associée à l 'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right) )$ . Pour tout $t \in [ 0 , + \infty [$ , on a 

$$
\begin{array}{l} \theta_ {1} ^ {\prime} (t) = - A \omega \sin (\omega t) + B \omega \cos (\omega t) \\ \theta_ {1} ^ {\prime \prime} (t) = - A \omega^ {2} \cos (\omega t) - B \omega^ {2} \sin (\omega t) \end{array}
$$

et 

$$
\begin{array}{r l} & {\theta_ {1} ^ {\prime \prime} (t) + \gamma \theta_ {1} ^ {\prime} (t) + \omega_ {0} ^ {2} \theta_ {1} (t) = \left(A (\omega_ {0} ^ {2} - \omega^ {2}) + \gamma B \omega\right) \cos (\omega t)} \\ & {\qquad + \left(B (\omega_ {0} ^ {2} - \omega^ {2}) - \gamma A \omega\right) \sin (\omega t).} \end{array}
$$

On en déduit que $\theta _ { 1 }$ est solution de l 'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ si A et B sont solutions du système linéaire 

$$
\left\{ \begin{array}{r c l} {A (\omega_ {0} ^ {2} - \omega^ {2}) + \gamma B \omega} & = & {F _ {0}} \\ {B (\omega_ {0} ^ {2} - \omega^ {2}) - \gamma A \omega} & = & 0 \end{array} \right.
$$

La solution de ce système linéaire est 

$$
A = F _ {0} \frac {\omega_ {0} ^ {2} - \omega^ {2}}{(\omega_ {0} ^ {2} - \omega^ {2}) ^ {2} + \gamma^ {2} \omega^ {2}}, \qquad B = F _ {0} \frac {\omega \gamma}{(\omega_ {0} ^ {2} - \omega^ {2}) ^ {2} + \gamma^ {2} \omega^ {2}},
$$

La solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ est donc 

$$
\theta : t \in [ 0, + \infty [ \longmapsto \theta_ {0} (t) + \frac {F _ {0}}{(\omega_ {0} ^ {2} - \omega^ {2}) ^ {2} + \gamma^ {2} \omega^ {2}} ((\omega_ {0} ^ {2} - \omega^ {2}) \cos (\omega t) + \omega \gamma \sin (\omega t))
$$

où $\theta _ { 0 }$ désigne la solution générale de l'équation diférentielle homogène $\left( \operatorname { E } _ { 1 3 } \right)$ associée à $\left( \operatorname { E } _ { 1 4 } \right)$ dont on a déterminé précédemment l 'expression selon le signe de $\gamma - 2 \omega _ { 0 }$ 

Le programme suivant résout l'équation diférentielle $\left( \operatorname { E } _ { 1 4 } \right)$ en utilisant la commande dsol ve de MAPLE. 

```lisp
> w0:=0.5: theta0:=Pi/8: gama:=w0/4:
> w1:=sqrt(abs(gama^2/4-w0^2)):
> F0:=0.001: w:=w0:
> edo:= (D@@2)(theta)(t)+gama*D(theta)(t)+w0^2*theta(t)=F0*cos(w*t):
> dsolve({edo,theta(0)=theta0,D(theta)(0)=0},theta(t)):
> assign(%):
> plot(theta(t),t=0..200); 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-29/5a1183d5-871b-4519-82e8-60e73b92d75f/a913fe669df1758cd9c3230344781d0366c64fe3a57bd1c294c49152e710f33d.jpg)


On observe sur la figure, tout d'abord un fort amortissement du signal sinusoï- dal puis une évolution liée uniquement à l'entretien du mouvement du pendule par l'action de la force F. 

## 20.5 Exercices de synthèse

EXERCICE 7 On se propose de déterminer l 'évolution au cours du temps de la charge q dans un circuit RL C soumis à une tension sinusoïdale. La variation de la charge au cours du temps est régie par l 'équation diférentielle 

$$
L q ^ {\prime \prime} (t) + R q ^ {\prime} (t) + \frac {1}{C} q (t) = \omega \nu \cos (\omega t)\tag{E}
$$

où v est une constante réelle, $L , \omega$ sont des constantes réelles positives et où $R , C$ sont des constantes strictement positives. 

1 - Étant donné $( \alpha , \beta ) \in \mathbb { R } ^ { * } \times \mathbb { R }$ déterminer une primitive de $t \mapsto \mathrm { e } ^ { \alpha t }$ cos $\beta t$ . 

$\textit { 2 - O n }$ suppose que $L = 0$ . Calculer la solution de l 'équation diférentielle (E) vérifiant $q ( 0 ) = 0$ 

$\textit { 3 - O n }$ suppose L strictement positif et $R ^ { 2 } - 4 \frac { L } { C } > 0$ . Déterminer la solution générale de l 'équation diférentielle (E) . 

EXERCICE 8 On s 'intéresse dans cet exercice aux solutions sur $\scriptstyle \mathbf { \omega } \log , + \infty [$ de l 'équation diférentielle 

$$
y ^ {\prime \prime} (t) + y (t) = \frac {1}{t}\tag{E}
$$

qui possèdent une limite $e n + \infty$ . On considère les fonctions 

$$
u: x \longmapsto \int_ {x} ^ {+ \infty} \frac {\sin (t)}{t} \mathrm{d} t \quad e t \quad v: x \longmapsto \int_ {x} ^ {+ \infty} \frac {\cos (t)}{t} \mathrm{d} t.
$$

$\textit { 1 - a } )$ Montrer que les fonctions u et v sont définies sur $\mathbb { R } _ { + } ^ { * }$ 

b) Montrer que les fonctions u et v sont dérivables sur $\mathbb { R } _ { + } ^ { * }$ 

c} Montrer que u admet une limite à droite en O . 

d} Montrer que pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
v (x) + \ln (x) = \int_ {1} ^ {x} \frac {1 - \cos (t)}{t} d t + \int_ {1} ^ {+ \infty} \frac {\cos (t)}{t} d t.
$$

En déduire que v est équivalente à l 'opposé de la fonction logarithme dans un voisinage à droite de 0 . 

2 - Soit f l 'application définie sur $\mathbb { R } _ { + } ^ { * }$ par $f ( x ) = u ( x ) \cos ( x ) - \upsilon ( x ) \sin ( x )$ 

a) Montrer que f est indéfiniment dérivable sur $\begin{array} { r }  \mathrm { l } 0 , + \infty [ \ \end{array}$ 

b) Montrer que f est une solution d e l 'équation diférentielle (E) e t qu 'elle admet pour limite 0 en +o . 

$\mathcal { B } - \alpha { \it ) }$ Déterminer la solution générale de l 'équation diférentielle homogène (Eo ) associée à (E) . 

b) Montrer que la seule solution de l 'équation diférentielle (Eo ) ayant une limite $e n + \infty$ est la fonction nulle. 

c} En déduire que f est la seule solution de (E) ayant une limite $e n + \infty$ 4 - Montrer que f a une limite à droite e n 0 (on explicitera cette limite en fonction de la limite de u à droite en 0). 

## 20.6 Solution des exercices

## Solution de l'exercice 1

1 - L 'équation diférentielle $( \mathrm { E } _ { 1 } ) ~ 3 y ^ { \prime } ( t ) + 1 2 y ( t ) = 4$ est définie sur R L'équation diférentielle homogène associée est $\begin{array} { r l } { ( \mathrm { E } _ { 1 , 0 } ) } & { { } 3 y ^ { \prime } ( t ) + 1 2 y ( t ) = 0 } \end{array}$ D 'après le théorème 20. 1 , la solution générale de $\left( \operatorname { E } _ { 1 , 0 } \right)$ est $\phi _ { 0 } : t \in \mathbb { R } \mapsto \kappa \mathrm { e } ^ { - 4 t }$ où $\kappa \in \mathbb R$ Une solution particulière évidente de l'équation diférentielle $\left( \mathbf { E } _ { 1 } \right)$ est la fonction constante égale à générale de l'équation diférentielle $\left( \mathbf { E } _ { 1 } \right)$ est 

$$
\phi : t \in \mathbb {R} \longmapsto \frac {1}{3} + \kappa \mathrm{e} ^ {- 4 t}, \quad \kappa \in \mathbb {R}.
$$

2 - L'équation diférentielle $\begin{array} { r l } { ( \mathrm { E } _ { 2 } ) } & { { } y ^ { \prime } ( t ) + y ( t ) = \mathrm { e } ^ { 3 t } } \end{array}$ est définie sur R Elle admet pour équation diférentielle homogène associée $\begin{array} { r l } { ( \mathrm { E } _ { 2 , 0 } ) } & { { } y ^ { \prime } ( t ) + y ( t ) = 0 } \end{array}$ D 'après le théorème 20. 1 , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 2 , 0 } \right)$ est $\phi _ { 0 } : t \in \mathbb { R } \mapsto \kappa \mathrm { e } ^ { - t }$ où $\kappa \in \mathbb { R }$ Compte tenu de la forme du second membre de l 'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ , on peut s'attendre à ce qu'une solution particulière soit de la forme $\phi _ { 1 } : t \in \mathbb { R } \mapsto \alpha \mathrm { e } ^ { 3 t }$ où a désigne une constante réelle appropriée. Pour tout $t \in \mathbb { R } ,$ , on a $\phi _ { 1 } ^ { \prime } \left( t \right) + \phi _ { 1 } \left( t \right) = 4 \alpha \mathrm { e } ^ { 3 t }$ . Le second membre est égal $\triangleq \operatorname { \dot { a } } \operatorname { e } ^ { 3 t }$ si $\textstyle \alpha = { \frac { 1 } { 4 } }$ <sub>·</sub> On dispose donc d'une solution particulière « évidente » (52) de l 'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ qui est $\phi _ { 1 } : t \in \mathbf { \bar { \mathbb { R } } } \mapsto { \frac { 1 } { 4 } } \mathbf { e } ^ { 3 t }$ . On déduit du théorème 20.2 que la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ est 

$$
\phi : t \in \mathbb {R} \longmapsto \frac {1}{4} \mathrm{e} ^ {3 t} + \kappa \mathrm{e} ^ {- t}, \quad \kappa \in \mathbb {R}.
$$

3 - L'équation diférentielle 

$$
(\mathrm{E} _ {3}) y ^ {\prime} (t) + \frac {t + 2}{t} y (t) = \frac {\mathrm{e} ^ {t}}{t ^ {2}}
$$

est définie sur $] - \infty , 0 [$ et sur $\mathrm { \Delta } ] 0 , + \infty [$ . Elle admet pour équation diférentielle homogène associée 

$$
(\mathrm{E} _ {3, 0}) \quad y ^ {\prime} (t) + \frac {t + 2}{t}   y (t) = 0.
$$

Une primitive de $\textstyle a : t \mapsto { \frac { t + 2 } { t } }$ sur $] - \infty , 0 [$ et sur $\mathrm { \Delta } ] 0 , + \infty [$ est $A : t \mapsto t + 2 \ln ( | t | )$ Notons que pour tout $t \in \mathbb { R } ^ { * }$ , on a $A ( t ) = t + \ln ( t ^ { 2 } )$ ) . D 'après le théorème 20. 1 , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 3 , 0 } \right)$ est $\phi _ { 0 } : t \in \mathbb { R } \mapsto \kappa \mathrm { e } ^ { - t } / t ^ { 2 }$ où $\kappa \in \mathbb { R }$ 

Déterminons une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 3 } \right)$ en ayant recours à la méthode de la variation de la constante. On cherche sur $] - \infty , 0 [$ [ et sur $\mathrm { \Delta } ] 0 , + \infty [$ , une solution particulière $\phi _ { 1 }$ de la forme $\phi _ { 1 } ( t ) = C ( t ) \mathrm { e } ^ { - t } / t ^ { 2 }$ où $C$ désigne une fonction dérivable. On a pour tout $t \in \mathbb { R } ^ { * }$ 

$$
\phi_ {1} ^ {\prime} (t) = \left(t C ^ {\prime} (t) - (t + 2) C (t)\right) \frac {\mathrm{e} ^ {- t}}{t ^ {3}}
$$

et 

$$
\phi_ {1} ^ {\prime} (t) + \frac {t + 2}{t} \phi_ {1} (t) = \frac {C ^ {\prime} (t) \mathrm{e} ^ {- t}}{t ^ {2}}.
$$

On en déduit que pour que $\phi _ { 1 }$ soit solution de l'équation diférentielle $\left( \operatorname { E } _ { 3 } \right)$ , on doit avoir 

$$
\frac {C ^ {\prime} (t) \mathrm{e} ^ {- t}}{t ^ {2}} = \frac {\mathrm{e} ^ {t}}{t ^ {2}}, \quad \text { soit } \quad C ^ {\prime} (t) = \mathrm{e} ^ {2 t}.
$$

On a donc $C ( t ) = { \textstyle \frac { 1 } { 2 } } \mathrm { e } ^ { 2 t }$ (la constante de primitivation étant omise) . On en conclut que sur chacun des deux intervalles $] - \infty , 0 [$ et $\mathrm { l } 0 , + \infty [ $ , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 3 } \right)$ est 

$$
y: t \longmapsto \frac {\mathrm{e} ^ {t}}{2 t ^ {2}} + \kappa \frac {\mathrm{e} ^ {- t}}{t ^ {2}}, \quad \kappa \in \mathbb {R}.
$$

4 - L'équation diférentielle $\begin{array} { r l } { ( \mathrm { E } _ { 4 } ) } & { { } y ^ { \prime } ( t ) = ( 1 - y ( t ) ) } \end{array}$ ch(t) est définie sur IR et se réécrit 

$$
\left(\mathrm{E} _ {4}\right) \quad y ^ {\prime} (t) + \operatorname{ch} (t)   y (t) = \operatorname{ch} (t).
$$

Elle admet pour équation diférentielle homogène associée 

$$
(\mathrm{E} _ {4, 0}) y ^ {\prime} (t) + \operatorname{ch} (t) y (t) = 0.
$$

D 'après le théorème 20. 1 , la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 4 , 0 } \right)$ est $\phi _ { 0 } : t \in \mathbb { R } \mapsto \kappa \exp ( - \mathrm { s h } ( t ) )$ où $\kappa \in \mathbb R$ 

Une solution particulière évidente de l'équation diférentielle $\left( \operatorname { E } _ { 4 } \right)$ est la fonction constante égale à 1. D 'après le théorème 20.2, la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 4 } \right)$ est 

$$
y: t \in \mathbb {R} \longmapsto 1 + \kappa \exp (- \operatorname{sh} (t)), \quad \kappa \in \mathbb {R}.
$$

## Solution de l'exercice 2

L'équation diférentielle (E) $t y ^ { \prime } ( t ) + ( 3 t + 1 ) y ( t ) = \mathrm { e } ^ { - 3 t }$ admet pour forme normalisée 

$$
(\mathrm{E} _ {n}) \quad y ^ {\prime} (t) + \frac {3 t + 1}{t}   y (t) = \frac {\mathrm{e} ^ {- 3 t}}{t}
$$

qui doit être considérée sur $] - \infty , 0 [$ et sur $\mathrm { l } 0 , + \infty [ $ 

Ç: Résolution de l'équation diférentielle homogène associée. 

L'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ admet pour équation homogène associée, 

$$
(\mathrm{E} _ {0}) \quad y ^ {\prime} (t) + \frac {3 t + 1}{t}   y (t) = 0.
$$

$\mathrm { L a }$ fonction $a : t \in ] - \infty , 0 [ \mapsto ( 3 t + 1 ) / t$ est continue sur $] - \infty , 0 [$ [ et sur $\mathrm { l } 0 , + \infty [$ Elle admet pour primitive 

$$
A: t \in ] - \infty , 0 [ \longmapsto 3 t + \ln (| t |).
$$

L'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ admet donc pour solution générale sur $] - \infty , 0 [$ (resp. sur $] 0 , + \infty [ ) \ \phi _ { 0 } : t \mapsto \kappa \exp ( - 3 t - \ln ( | t | ) )$ avec $\kappa \in \mathbb { R }$ On a donc $\phi _ { 0 } ( t ) = \kappa \mathrm { e } ^ { - 3 t } / | t |$ 

$\trianglerighteq$ Recherche d 'une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ 

$\mathrm { L a }$ fonction $\phi _ { 1 } : t \longmapsto \mathrm { e } ^ { - 3 t }$ des intervalles J - o, O[ et $\scriptstyle | 0 , + \infty |$ de l'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ puisque pour tout $t \in \mathbb { R } ^ { * }$ 

$$
\phi_ {1} ^ {\prime} (t) + \frac {3 t + 1}{t} \phi_ {1} (t) = - 3 \mathrm{e} ^ {- 3 t} + \left(3 + \frac {1}{t}\right) \mathrm{e} ^ {- 3 t} = \frac {\mathrm{e} ^ {- 3 t}}{t}.
$$

['. Solutions de l'équation $\left( \operatorname { E } _ { n } \right)$ 

1> Sur $] - \infty , 0 [$ ; la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ est <sup><</sup>5•<sup>l</sup> 

$$
\phi : t \in ] - \infty , 0 [ \longmapsto \left(1 + \frac {\kappa_ {1}}{t}\right) \mathrm{e} ^ {- 3 t} \quad \kappa_ {1} \in \mathbb {R}.
$$

I> Sur $| 0 , + \infty [$ , la solution générale de l 'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ est donc 

$$
\phi : t \in ] - \infty , 0 [ \longmapsto \left(1 + \frac {\kappa_ {2}}{t}\right) \mathrm{e} ^ {- 3 t} \quad \kappa_ {2} \in \mathbb {R}.
$$

['. Étude des solutions de l'équation diférentielle (E) . 

Regardons à présent s'il existe une application dérivable sur � qui coïncide sur chacun des intervalles $] - \infty , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ avec une solution sur ces intervalles de l'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ · On peut remarquer qu'une fonction de la forme $\begin{array} { r } { t \mapsto \left( \bar { 1 } + \frac { \kappa } { t } \right) \mathrm { e } ^ { - 3 t } } \end{array}$ n'est bornée en 0 que si $\kappa = 0 .$ . Si l 'équation diférentielle (E) admet une solution sur � ce ne peut être que l 'application 

$$
\phi : t \in \mathbb {R} \longmapsto \mathrm{e} ^ {- 3 t}.
$$

Cette application est bien continue et dérivable sur � et elle coïncide sur chacun des intervalles $] - \infty , 0 [$ et $\mathrm { \Delta } ] 0 , + \infty [$ avec une solution de l'équation diférentielle $\left( \operatorname { E } _ { n } \right)$ · On en conclut que l 'équation diférentielle (E) admet une unique solution qui est $t \in \mathbb { R } \mapsto \mathrm { e } ^ { - 3 t }$ 

## Solution de l'exercice 3

1 - L'équation caractéristique associée à l'équation diférentielle 

$$
(\mathrm{E} _ {1}) y ^ {\prime \prime} (t) - 2 \sqrt {2} y ^ {\prime} (t) + 2 y (t) = 0
$$

est $x ^ { 2 } - 2 { \sqrt { 2 } } x + 2 = 0 .$ . Elle admet une racine double qui est ${ \sqrt { 2 } } .$ . La solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 1 } \right)$ sur � est donc 

$$
\phi (t) = (A t + B) \mathrm{e} ^ {\sqrt {2} t} \quad \text { avec } \quad (A, B) \in \mathbb {R} ^ {2}.
$$

2 - L'équation caractéristique associée à l'équation diférentielle 

$$
(\mathrm{E} _ {2}) y ^ {\prime \prime} (t) - 4 y ^ {\prime} (t) + 5 y (t) = 0
$$

est $x ^ { 2 } - 4 x + 5 = 0 .$ . Elle admet deux racines complexes conjuguées de partie réelle 2 et de parties imaginaires 1 et - 1 . La solution générale de l 'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ sur � est donc 

$$
\phi (t) = \mathrm{e} ^ {2 t} (A \cos t + B \sin t) \quad \mathrm{avec} \quad (A, B) \in \mathbb {R} ^ {2}.
$$

3 - L'équation caractéristique associée à l 'équation diférentielle 

$$
(\mathrm{E} _ {3}) y ^ {\prime \prime} (t) + y ^ {\prime} (t) - 1 2 y (t) = 0
$$

est $x ^ { 2 } + x - 1 2 = 0 .$ . Elle admet deux racines réelles distinctes : 3 et $^ { - 4 }$ . La solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 3 } \right)$ sur � est donc 

$$
\phi (t) = A \mathrm{e} ^ {3 t} + B \mathrm{e} ^ {- 4 t} \quad \text {   avec   } \quad (A, B) \in \mathbb {R} ^ {2}.
$$

Solution de l'exercice 4 

L'équation diférentielle 

$$
y ^ {\prime \prime} (t) - 2 y ^ {\prime} (t) - 3 y (t) = 4 \mathrm{e} ^ {3 t}\tag{E}
$$

est une équation diférentielle linéaire du second ordre, non homogène et à coeficients constants. L 'équation diférentielle homogène associée à (E) admet pour équation caractéristique 

$$
x ^ {2} - 2 x - 3 = 0.
$$

Cette équation caractéristique admet deux racines réelles distinctes : 3 et - 1 . La solution générale d e l'équation homogène est donc 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto A \mathrm{e} ^ {- t} + B \mathrm{e} ^ {3 t} \quad \text { avec } \quad (A, B) \in \mathbb {R} ^ {2}.
$$

La forme du second membre de l'équation diférentielle (E) nous suggère de rechercher une solution particulière de la forme 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto P (t) \mathrm{e} ^ {- t}
$$

où P est un polynôme de degré $: 0 + 1 = 1$ (en efet 3 est racine simple de l'équation caractéristique) . Notons $P = a X + b$ où $( a , b ) \in \mathbb { R } ^ { 2 }$ ; on a pour tout $t \in \mathbb { R }$ 

$$
\phi_ {1} ^ {\prime \prime} (t) - 2 \phi_ {1} ^ {\prime} (t) - 3 \phi_ {1} (t) = 4 a \mathrm{e} ^ {3 t}.
$$

On en déduit que pour que $\phi _ { 1 }$ soit solution de l 'équation diférentielle (E) , il fau et il sufit que $a = 1$ . Le réel b peut prendre une valeur quelconque. En prenant $b = 0 ,$ on obtient qu'une solution particulière de l'équation diférentielle (E) est 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto t \mathrm{e} ^ {- t}.
$$

L a solution générale d e l'équation diférentielle (E) est donc 

$$
\phi : t \in \mathbb {R} \longmapsto A \mathrm{e} ^ {- t} + (t + B) \mathrm{e} ^ {3 t} \quad \text { avec } \quad (A, B) \in \mathbb {R} ^ {2}.
$$

Solution de l'exercice 5 

1 - L 'équation caractéristique associée à l'équation homogène 

$$
(\mathbf {E} _ {0}) y ^ {\prime \prime} (t) + y (t) = 0
$$

est $x ^ { 2 } + 1 = 0$ . Elle admet pour solutions i et -i. D 'après le théorème 20.8, la solution générale de l'équation diférentielle $\left( \mathbf { E } _ { 0 } \right)$ est 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto C _ {1} \cos (t) + C _ {2} \sin (t) \quad \text { avec } \quad (C _ {1}, C _ {2}) \in \mathbb {R} ^ {2}.
$$

2 - Considérons l'équation non-homogène 

$$
\left(\mathrm{E} _ {1}\right) \quad y ^ {\prime \prime} (t) + y (t) = \sin (t).
$$

Puisque i est solution de l'équation caractéristique, on cherche une solution particulière de l'équation diférentielle $\left( \mathbf { E } _ { 1 } \right)$ sous la forme 

$$
\phi_ {1} (t) = A (t) \cos (t) + B (t) \sin (t)
$$

où A et B sont deux polynômes à coeficients réels de degré au plus égal à 1 . Notons $A ( t ) = a _ { 1 } t + a _ { 2 }$ et $B ( t ) = b _ { 1 } t + b _ { 2 }$ avec $( a _ { 1 } , a _ { 2 } , b _ { 1 } , b _ { 2 } ) \in \mathbb { R } ^ { 4 }$ . O n a pour tout $t \in \mathbb { R }$ 9 

$$
\phi_ {1} (t) = \left(a _ {1} t + a _ {2}\right) \cos (t) + \left(b _ {1} t + b _ {2}\right) \sin (t).
$$

La fonction $\phi _ { 1 }$ est indéfiniment dérivable sur R et pour tout $t \in \mathbb { R }$ 

et 

$$
\begin{array}{r l} & {\phi_ {1} ^ {\prime} (t) = (a _ {1} + b _ {1} t + b _ {2}) \cos (t) + (b _ {1} - a _ {1} t - a _ {2}) \sin (t)} \\ & {\phi_ {1} ^ {\prime \prime} (t) = (2 b _ {1} - a _ {1} t - a _ {2}) \cos (t) + (- 2 a _ {1} - b _ {1} t - b _ {2}) \sin (t).} \end{array}
$$

On a donc 

$$
\phi_ {1} ^ {\prime \prime} (t) + \phi_ {1} (t) = 2 b _ {1} \cos (t) - 2 a _ {1} \sin (t),
$$

et $\phi _ { 1 }$ est solution de $\left( \operatorname { E } _ { 1 } \right)$ si et seulement si 

$$
\left\{ \begin{array}{r c l} 2 b _ {1} & = & 0 \\ - 2 a _ {1} & = & 1 \end{array} \right..
$$

On en déduit qu'une solution particulière de $\left( \mathbf { E } _ { 1 } \right)$ est $\phi _ { 1 } : t \in \mathbb { R } \mapsto - { \textstyle { \frac { 1 } { 2 } } } t \cos ( t )$ La solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 1 } \right)$ est donc 

$$
t \in \mathbb {R} \longmapsto - \frac {1}{2} t \cos (t) + C _ {1} \cos t + C _ {2} \sin (t) \quad \text { avec } \quad (C _ {1}, C _ {2}) \in \mathbb {R} ^ {2}.
$$

3 - Considérons l'équation diférentielle non-homogène 

$$
(\mathrm{E} _ {2}) y ^ {\prime \prime} (t) + y (t) = \sin (3 t).
$$

Puisque 3i n'est pas solution de l'équation caractéristique, on cherche une solution particulière de l'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ de la forme 

$$
\phi_ {2} (t) = A \cos (t) + B \sin (t)
$$

où A et B sont deux réels. En utilisant la même méthode que celle qui vient d'être détaillée, on établit que la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 2 } \right)$ est 

$$
t \in \mathbb {R} \longmapsto - \frac {1}{8} \sin (3 t) + C _ {1} \cos (t) + C _ {2} \sin (t) \quad \text { avec } \quad (C _ {1}, C _ {2}) \in \mathbb {R} ^ {2}.
$$

4 - On linéarise l 'expression $\sin ^ { 3 } ( t )$ en utilisant les techniques présentées p . 1 6 2 On obtient, 

$$
\sin^ {3} (t) = - \frac {1}{4} \sin 3 (t) + \frac {3}{4} \sin (t).
$$

D 'après le principe de superposition, on en déduit que la solution générale de l'équation diférentielle 

$$
\mathrm{(E)} y ^ {\prime \prime} (t) + y (t) = \sin^ {3} t
$$

est 

$$
t \in \mathbb {R} \longmapsto \frac {1}{3 2} \sin 3 t - \frac {3}{8} t \cos (t) + C _ {1} \cos (t) + C _ {2} \sin (t) \quad \text {   avec   } \quad (C _ {1}, C _ {2}) \in \mathbb {R} ^ {2}.
$$

## Solution de l'exercice 6

Nous avons établi au cours de l'exercice 5 que la solution générale de l'équation diférentielle homogène associée à l'équation diférentielle 

$$
y ^ {\prime \prime} (t) + y (t) = \sin^ {3} (t)\tag{E}
$$

est 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto C _ {1} \cos (t) + C _ {2} \sin (t) \quad \left(C _ {1}, C _ {2}\right) \in \mathbb {R} ^ {2}.
$$

Recherchons une solution particulière $\phi _ { 1 }$ de l 'équation diférentielle (E) sous la forme 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto C _ {1} (t) \cos (t) + C _ {2} (t) \sin (t)
$$

où $C _ { 1 }$ et $C _ { 2 }$ désignent deux applications dérivables sur lR vérifiant la condition 

$$
\forall t \in \mathbb {R} \quad C _ {1} ^ {\prime} (t) \cos (t) + C _ {2} ^ {\prime} (t) \sin (t) = 0.
$$

On a pour tout $t \in \mathbb { R }$ 

$$
\begin{array}{r l} & {\phi_ {1} ^ {\prime} (t) = C _ {1} ^ {\prime} (t) \cos (t) - C _ {1} (t) \sin (t) + C _ {2} ^ {\prime} (t) \sin (t) + C _ {2} (t) \cos (t)} \\ & {\qquad = - C _ {1} (t) \sin (t) + C _ {2} (t) \cos (t),} \\ & {\phi_ {1} ^ {\prime \prime} (t) = - C _ {1} ^ {\prime} (t) \sin (t) - C _ {1} (t) \cos (t) + C _ {2} ^ {\prime} (t) \cos (t) - C _ {2} (t) \sin (t),} \end{array}
$$

donc pour que $\phi _ { 1 }$ soit solution de (E) il faut que 

$$
- C _ {1} ^ {\prime} (t) \sin (t) + C _ {2} ^ {\prime} (t) \cos (t) = \sin^ {3} (t).
$$

Les dérivées des deux fonctions inconnues sont donc obtenues en résolvant le système linéaire 

$$
\left\{ \begin{array}{c} C _ {1} ^ {\prime} (t) \cos (t) + C _ {2} ^ {\prime} (t) \sin (t) = 0 \\ - C _ {1} ^ {\prime} (t) \sin (t) + C _ {2} ^ {\prime} (t) \cos (t) = \sin^ {3} (t). \end{array} \right.
$$

En sommant ces deux équations après avoir multipliée la première par sin(t) et la seconde par cos(t) , on obtient 

$$
C _ {2} ^ {\prime} (t) = \cos (t) \sin^ {3} (t)
$$

d'où on déduit que $\begin{array} { r } { C _ { 2 } ( t ) = \frac { 1 } { 4 } \sin ^ { 4 } ( t ) + K , K \in \mathbb { R } } \end{array}$ On prend $K = 0$ . En faisant la diférence de ces deux équations après avoir multipliée la première par cos(t) et la seconde par sin(t) , on obtient 

$$
C _ {1} ^ {\prime} (t) = - \sin^ {4} (t).
$$

Pour calculer cette primitive, on linéarise sin<sup>4</sup> (t) en utilisant les techniques présentées $\mathbf { p . }$ 162. On a 

$$
\begin{array}{c} C _ {1} (t) = - \int \sin^ {4} (t) \mathrm{d} t = - \frac {3}{8} t - \frac {1}{8} \int \cos (4 t) \mathrm{d} t + \frac {1}{2} \int \cos (2 t) \mathrm{d} t \\ = - \frac {3}{8} t - \frac {1}{3 2} \sin (4 t) + \frac {1}{4} \sin (2 t) + K. \end{array}
$$

On en déduit qu'une solution particulière de l'équation diférentielle (E) a pou expression 

$$
\phi_ {1} (t) = \left(- \frac {3}{8} t - \frac {1}{3 2} \sin (4 t) + \frac {1}{4} \sin (2 t)\right) \cos (t) + \frac {1}{4} \sin^ {5} (t).
$$

La solution générale de l 'équation diférentielle (E) est donc 

$$
\phi_ {1}: t \in \mathbb {R} \longmapsto \left(C _ {1} - \frac {3}{8} t - \frac {1}{3 2} \sin (4 t) + \frac {1}{4} \sin (2 t)\right) \cos (t) + \left(\frac {1}{4} \sin^ {4} (t) + C _ {2}\right) \sin (t).
$$

Cette expression, bien que diférente de celle obtenue à l'exercice 5, fournit toutefois la même solution générale pour l'équation diférentielle (E) . On pourra $\mathbf { s } ^ { \prime } \mathbf { e n }$ assurer en ayant recours aux formules trigonométriques pour montrer que 

$$
\phi_ {1} (t) = C _ {1} \cos (t) + \left(C _ {2} + \frac {9}{3 2}\right) \sin (t) - \frac {3}{8} t \cos (t) + \frac {1}{3 2} \sin (3 t).
$$

On obtient l'expression trouvée à l'exercice 5 en remarquant que puisque $C _ { 2 }$ est une constante, $\begin{array} { r } { C _ { 3 } = C _ { 2 } + \frac { 9 } { 3 2 } } \end{array}$ est également une constante. 

## Solution de l'exercice $\mathbf { 7 }$

1 <sub>-</sub> Désignons par $F$ une primitive sur� de $t \mapsto \mathrm { e } ^ { \alpha t } \cos ( \beta t )$ . En primitivant par $t \in \mathbb { R }$ , 

$$
F (t) = \int \mathrm{e} ^ {\alpha t} \cos (\beta t) \mathrm{d} t = \frac {1}{\alpha} \mathrm{e} ^ {\alpha t} \cos (\beta t) + \frac {\beta}{\alpha} \int \mathrm{e} ^ {\alpha t} \sin (\beta t) \mathrm{d} t.
$$

En intégrant une seconde fois par parties, il vient 

$$
F (t) = \int \mathrm{e} ^ {\alpha t} \cos (\beta t) \mathrm{d} t = \frac {1}{\alpha} \mathrm{e} ^ {\alpha t} \cos (\beta t) + \frac {\beta}{\alpha} \Bigl (\frac {1}{\alpha} \mathrm{e} ^ {\alpha t} \sin (\beta t) - \frac {\beta}{\alpha} \underbrace {\int \mathrm{e} ^ {\alpha t} \cos (\beta t) \mathrm{d} t} _ {= F (t)} \Bigr).
$$

On en déduit que $F ( t ) = \frac { \mathrm { e } ^ { \alpha t } } { \alpha ^ { 2 } + \beta ^ { 2 } } \Big ( \alpha \cos ( \beta t ) + \beta \sin ( \beta t ) \Big ) .$ 

2 <sub>-</sub> Dans le cas où $L = 0 ,$ l'équation diférentielle (E) s'écrit 

$$
q ^ {\prime} (t) + \frac {1}{R C} q (t) = \frac {\omega \nu}{R} \cos (\omega t).
$$

L'équation homogène associée admet pour solution 

$$
q _ {0}: t \in \mathbb {R} \longmapsto \kappa \mathrm{e} ^ {- t / (R C)}, \quad \kappa \in \mathbb {R}.
$$

Pour déterminer une solution particulière de l'équation diférentielle (E), on utilise la méthode de la variation de la constante. On cherche une solution de la forme $q _ { 1 } : t \in \mathbb { R } \mapsto K ( t ) { \mathrm { e } } ^ { - t / ( R C ) }$ ). Pour tout $t \in \mathbb { R }$ on a 

$$
\begin{array}{r l} & q _ {1} ^ {\prime} (t) = - \frac {K (t)}{R C} \mathrm{e} ^ {- t / (R C)} + \kappa^ {\prime} (t) \mathrm{e} ^ {- t / (R C)} \\ \text {et} & q _ {1} ^ {\prime} (t) + \frac {1}{R C} q _ {1} (t) = - \frac {K ^ {\prime} (t)}{R C} \mathrm{e} ^ {- t / (R C)}. \end{array}
$$

On en déduit que pour que $q _ { 1 }$ soit solution de l'équation diférentielle (E) il faut que 

$$
K ^ {\prime} (t) = \frac {\omega \nu}{R} \mathrm{e} ^ {t / (R C)} \cos (\omega t).
$$

D'après la question 1 considérée avec $\alpha = 1 / R C$ et $\beta = \omega ,$ on a 

$$
K (t) = \frac {\omega \nu C}{1 + \omega^ {2} R ^ {2} C ^ {2}} \mathrm{e} ^ {t / (R C)} \big (\cos (\omega t) + \omega R C \sin (\omega t) \big).
$$

La solution générale de l'équation diférentielle (E) sous l'hypothèse $L = 0$ est par conséquent 

$$
q: t \in \mathbb {R} \longmapsto \frac {\omega \nu C}{1 + \omega^ {2} R ^ {2} C ^ {2}} \mathrm{e} ^ {t / (R C)} \big (\cos (\omega t) + \omega R C \sin (\omega t) \big) + \kappa \mathrm{e} ^ {- t / (R C)}, \quad \kappa \in \mathbb {R}.
$$

L'unique solution vérifiant $q ( 0 ) = 0$ correspond à la valeur $\kappa = - { \frac { \omega \nu C } { 1 + \omega ^ { 2 } R ^ { 2 } C ^ { 2 } } } .$ 

3 Si $L \in \mathbb { R } _ { + } ^ { * }$ , l'équation diférentielle (E) est une équation diférentielle linéaire du second ordre à coeficients constants. L'équation diférentielle homogène associée est 

$$
(\mathrm{E} _ {0}) L q ^ {\prime \prime} (t) + R q ^ {\prime} (t) + \frac {1}{C} q (t) = 0.
$$

Elle admet pour équation caractéristiques $L x ^ { 2 } + R x + { \textstyle { \frac { 1 } { C } } } = 0$ . Sous l'hypothèse $R ^ { 2 } - 4 L / C > 0$ , l'équation caractéristiques admet deux racines réelles distinctes qui sont 

$$
r _ {1} = \frac {- R + \sqrt {R ^ {2} - 4 L / C}}{2 L} \quad \text {et} \quad r _ {2} = \frac {- R - \sqrt {R ^ {2} - 4 L / C}}{2 L}.
$$

On en déduit que la solution générale de l'équation diférentielle $\left( \operatorname { E } _ { 0 } \right)$ est 

$$
t \in \mathbb {R} \longmapsto \lambda \mathrm{e} ^ {r _ {1} t} + \mu \mathrm{e} ^ {r _ {2} t} \quad (\lambda , \mu) \in \mathbb {R} ^ {2}.
$$

Puisque iw n'est pas racine de l'équation caractéristique, on cherche une solution particulière de l'équation diférentielle (E) de la forme 

$$
q _ {1} (t) = \delta \cos (\omega t) + \gamma \sin (\omega t)
$$

où $( \delta , \gamma ) \in \mathbb { R } ^ { 2 }$ . On a 

et 

$$
\begin{array}{r} q _ {1} ^ {\prime} (t) = - \delta \omega \sin (\omega t) + \gamma \omega \cos (\omega t) \\ q _ {1} ^ {\prime \prime} (t) = - \delta \omega^ {2} \cos (\omega t) - \gamma \omega^ {2} \sin (\omega t). \end{array}
$$

Pour que $q _ { 1 }$ soit solution de l'équation diférentielle (E), il faut que 

$$
\left(\frac {\delta}{C} + R \omega \gamma - L \omega^ {2} \delta\right) \cos (\omega t) + \left(\frac {\gamma}{C} - R \omega \delta - L \omega^ {2} \gamma\right) \sin (\omega t) = \omega \nu \cos (\omega t).
$$

Les réels $\delta$ et $\gamma$ doivent donc être solution du système linéaire 

$$
\left\{ \begin{array}{r c l} {\left(1 / C - L \omega^ {2}\right) \delta + R \omega \gamma} & = & \omega \nu \\ {- R \omega \delta + \left(1 / C - L \omega^ {2}\right) \gamma} & = & 0 \end{array} \right.
$$

En résolvant ce système, on trouve 

$$
\delta = \frac {\omega \nu \rho}{\rho^ {2} + R ^ {2} \omega^ {2}} \quad \mathrm{et} \quad \gamma = \frac {\omega^ {2} \nu R}{\rho^ {2} + R ^ {2} \omega^ {2}}
$$

où $\rho = 1 / C - L \omega ^ { 2 }$ . Finalement, la solution générale de l'équation diférentielle (E) est 

$$
t \in \mathbb {R} \longmapsto \frac {\omega \nu \rho}{\rho^ {2} + R ^ {2} \omega^ {2}} \cos (\omega t) + \frac {\omega^ {2} \nu R}{\rho^ {2} + R ^ {2} \omega^ {2}} \sin (\omega t) + \lambda \mathrm{e} ^ {r _ {1} t} + \mu \mathrm{e} ^ {r _ {2} t} \quad (\lambda , \mu) \in \mathbb {R} ^ {2}.
$$

## Solution de l'exercice 8

${ \bf 1 } - { \bf a } )$ L'intégrale généralisée $\int _ { x } ^ { + \infty } \frac { \sin ( t ) } { t }$ dt n'est pas absolument convergente (ce résultat à été établi p. 979 à l'aide du critère de Cauchy). Pour montrer qu'elle converge, notons qu'en intégrant par parties, on a 

$$
\int_ {x} ^ {+ \infty} {\frac {\sin (t)}{t}} \mathrm{d} t = \left[ \frac {\cos (t)}{t} \right] _ {x} ^ {+ \infty} + \int_ {x} ^ {+ \infty} {\frac {\cos (t)}{t ^ {2}}} \mathrm{d} t.
$$

D' t l" une par , tm t-><sub>+o</sub> $\begin{array} { r } { \frac { \cos ( t ) } { t } = 0 } \end{array}$ D' t t . au re par , 

$$
\left| \frac {\cos (t)}{t ^ {2}} \right| \leqslant \frac {1}{t ^ {2}} \quad \text { et   l'intégrale } \quad \int_ {x} ^ {+ \infty} \frac {1}{t ^ {2}}   \mathrm{d} t \quad \text { converge }  .
$$

$\int _ { x } ^ { + \infty } \frac { \sin ( t ) } { t }$ dt est une intégrale convergente. Par conséquent, $u ( x )$ est défini pour tout réel x strictement positif. On procède d'une manière analogue pour montrer que $v ( x )$ est défini pour tout réel x strictement positif. 

b) Les seuls résultats connus sur la dérivabilité des fonctions définies par une intégrale concernent l'intégrale de Riemann et non les intégrales généralisées. On se ramène à cette situation en remarquant que pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ on a 

$$
u (x) = \int_ {x} ^ {1} \frac {\sin (t)}{t} \mathrm{d} t + \int_ {1} ^ {+ \infty} \frac {\sin (t)}{t} \mathrm{d} t = u (1) - \int_ {1} ^ {x} \frac {\sin (t)}{t} \mathrm{d} t.
$$

<57l L'application u s'interprète donc comme l'opposée de l'intégrale indéfinie associée à $t \in \mathbb { R } _ { + } ^ { * } \mapsto \bar { \frac { \sin ( t ) } { t } }$ . Cette application est continue, donc d'après la proposition 18.8, on peut afirmer que u est dérivable sur $\textstyle | 0 , + \infty |$ avec 

$$
u ^ {\prime} (x) = - \frac {\sin (x)}{x}.
$$

De manière analogue, on a pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ 

$$
v (x) = \int_ {x} ^ {1} {\frac {\cos (t)}{t}} \mathrm{d} t + \int_ {1} ^ {+ \infty} {\frac {\cos (t)}{t}} \mathrm{d} t = v (1) - \int_ {1} ^ {x} {\frac {\cos (t)}{t}} \mathrm{d} t.
$$

L'application v s'interprète donc comme l'opposée de l'intégrale indéfinie associée à $t \in \mathbb { R } _ { + } ^ { * } \mapsto \frac { \cos ( t ) } { t }$ Cette application est continue, donc d'après la proposition 18.8, on peut afirmer que v est dérivable sur $\mathrm { \Delta } ] 0 , + \infty [$ avec 

$$
v ^ {\prime} (x) = - \frac {\cos (x)}{x}.
$$

c) Considérons l'application $\textstyle \phi : t \in \mathbb { R } _ { + } ^ { * } \mapsto { \frac { \sin ( t ) } { t } }$ prolongée par continuité en 0 en posant $\phi ( 0 ) = 1$ . Cette application est continue; elle est par conséquent Riemann intégrable sur l'intervalle [ü, 1]. Pour tout $x \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
u (x) = u (1) - \int_ {1} ^ {x} \phi (t) \mathrm{d} t
$$

donc u admet une limite en 0 si l'intégrale indéfinie <sub><I></sub> associée à cp admet une limite en O. D'après la proposition 18.7, <sub><I></sub> est continue sur $[ 0 , 1 ]$ ]. Elle admet donc une limite à droite en 0, ce qui est par conséquent également le cas de u. 

d) Pour tout $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ , on a ln $\begin{array} { r } { ( x ) = \int _ { 1 } ^ { x } \frac { 1 } { t } } \end{array}$ dt. On en déduit que 

$$
\begin{array}{r c l} v (x) + \ln (x) & = & v (1) - \int_ {1} ^ {x} \frac {\cos (t)}{t} \mathrm{d} t + \int_ {1} ^ {x} \frac {1}{t} \mathrm{d} t \\ & = & v (1) + \int_ {1} ^ {x} \frac {1 - \cos (t)}{t} \mathrm{d} t \\ & = & \int_ {1} ^ {+ \infty} \frac {\cos (t)}{t} \mathrm{d} t + \int_ {1} ^ {x} \frac {1 - \cos (t)}{t} \mathrm{d} t. \end{array}\tag{15}
$$

Pour montrer que v est équivalente à l'opposé de la fonction logarithme dans un voisinage à droite de 0, il faut montrer que 

$$
\lim _ {x \to 0 ^ {+}} \frac {v (x)}{- \ln (x)} = 1.
$$

Comme pour $\boldsymbol { x } \in \mathbb { R } _ { + } ^ { * }$ , on a 

$$
{\frac {v (x)}{- \ln (x)}} = {\frac {v (x) + \ln (x)}{- \ln (x)}} + 1,
$$

si on montre que $\upsilon ( x ) + \ln ( x )$ admet une limite à droite en 0 alors on pourra conc 1 ure que $\begin{array} { r } { \operatorname* { l i m } _ { x  0 ^ { + } } \frac { v ( x ) } { - \ln ( x ) } = 1 } \end{array}$ 

Considérons l'application $\psi : t \in ] 0 , 1 ] \mapsto { \frac { 1 - \cos ( t ) } { t } }$ . Elle est continue sur JO, 1] et comme $1 - \cos ( t ) \ \underset { 0 } { \sim } \ \frac { 1 } { 2 } t ^ { 2 }$ , on a $\begin{array} { r } { \operatorname* { l i m } _ { t \to 0 ^ { + } } \psi ( \dot { t } ) = 0 } \end{array}$ . On peut donc prolonger par continuité l'application en 0 en posant $\psi ( 0 ) = 0$ . La relation (15) indique que $v ( x ) + \ln ( x ) - \upsilon ( 1 )$ s'interprète comme l'intégrale indéfinie associée à $\psi .$ Comme 7/J est continue sur [ü, 1], elle est Riemann-intégrable sur [ü, 1] et d'après la proposition 18.7, son intégrale indéfinie est continue sur [O, 1]. On en déduit que $\upsilon ( x ) + \ln ( x )$ admet une limite à droite quand x tend vers O. On peut donc afirmer que $\boldsymbol { v } ( \boldsymbol { x } ) \underset { 0 ^ { + } } { \sim } - \ln ( \boldsymbol { x } )$ 

2 - On a montré que les applications u et v sont définies sur $\mathbb { R } _ { + } ^ { * }$ , dérivables sur cet intervalle, de dérivées 

$$
u ^ {\prime}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto - \frac {\sin (x)}{x} \quad \text { et } \quad v ^ {\prime}: x \in \mathbb {R} _ {+} ^ {*} \longmapsto - \frac {\cos (x)}{x}.
$$

Les deux fonctions $u ^ { \prime }$ et $\upsilon ^ { \prime }$ étant indéfiniment dérivables sur $| 0 , + \infty [$ , on en déduit que les fonctions u et v sont de classe ${ \mathcal { C } } ^ { \infty }$ sur $\textstyle | 0 , + \infty |$ et par conséquent que $f$ est de classe ${ \mathcal { C } } ^ { \infty }$ sur $\begin{array} { r }  \mathrm { l } 0 , + \infty [ \ \end{array}$ . Calculons les dérivées de $f .$ . Pour tout $x \in ] 0 , + \infty [$ on a 

$$
\begin{array}{r c l} f ^ {\prime} (x) & = & u ^ {\prime} (x) \cos (x) - u (x) \sin (x) - v ^ {\prime} (x) \sin (x) - v (x) \cos (x) \\ & = & - \frac {\sin (x)}{x} \cos (x) - u (x) \sin (x) + \frac {\cos (x)}{x} \sin (x) - v (x) \cos (x) \\ & = & - u (x) \sin x - v (x) \cos (x). \end{array}
$$

Puis, 

$$
\begin{array}{r c l} f ^ {\prime \prime} (x) & = & - u ^ {\prime} (x) \sin (x) - u (x) \cos (x) - v ^ {\prime} (x) \cos (x) + v (x) \sin (x) \\ & = & \frac {1}{x} + v (x) \sin (x) - u (x) \cos (x). \end{array}
$$

On en déduit que pour tout $x \in ] 0 , + \infty [$ 

$$
f ^ {\prime \prime} (x) + f (x) = \frac {1}{x},
$$

autrement dit que $f$ est solution de l'équation diférentielle (E). 

On a 

$$
u (x) = \int_ {x} ^ {+ \infty} \frac {\sin (t)}{t} \mathrm{d} t \quad \mathrm{et} \quad v (x) = \int_ {x} ^ {+ \infty} \frac {\cos (t)}{t} \mathrm{d} t.
$$

Il est donc clair que 

$$
\lim _ {x \to + \infty} u (x) = 0 \quad \text { et } \quad \lim _ {x \to + \infty} v (x) = 0.
$$

Puisque les fonctions sinus et cosinus sont bornées, on en déduit que 

$$
\lim _ {x \to + \infty} f (x) = 0.
$$

$3 - a )$ L'équation caractéristique associée à l'équation diférentielle (E) est $x ^ { 2 } + 1 = 0$ . Elle admet deux racines complexes conjuguées i et -i. On en déduit que la solution générale de l'équation diférentielle homogène associée à (E) est 

$$
\phi_ {0}: t \in \mathbb {R} \longmapsto A \cos (t) + B \sin (t), \qquad (A, B) \in \mathbb {R} ^ {2}.
$$

b) Les fonctions sinus et cosinus n'ayant pas de limite en +o, la fonction $\phi _ { 0 }$ ne peut avoir de limite en +o que si $A = B = 0 .$ . On peut établir plus rigoureusement cette afirmation en utilisant le fait que la fonction $\phi _ { 0 }$ admet une limite e en +o si et seulement $\mathrm { \ s i } ^ { ( 5 8 ) }$ pour toute suite $( t _ { n } ) _ { n }$ tendant vers +o, la suite de terme général $\phi _ { 0 } ( t _ { n } )$ tend vers $\ell .$ 

- La suite $( \alpha _ { n } ) _ { n }$ de terme général $\alpha _ { n } = 2 \pi n$ tend vers +o. Pour tout $n \in \mathbb { N }$ on a $\phi _ { 0 } ( \alpha _ { n } ) = A$ 

- La suite $( \beta _ { n } ) _ { n }$ de terme général $\beta _ { n } = \pi / 2 + 2 \pi n$ tend vers +o. Pour tout $n \in \mathbb { N }$ <sub>,</sub> on a $\phi _ { 0 } ( \beta _ { n } ) = B$ 

On en déduit que si $A \neq B$ , la fonction $\phi _ { 0 }$ ne peut avoir de limite en O. Supposons donc que $A = B$ 

- La suite $( \gamma _ { n } ) _ { n }$ de terme général $\gamma _ { n } = \pi / 4 + 2 \pi n$ tend vers +o. Pour tout $n \in \mathbb { N } .$ <sub>,</sub> on a $\phi _ { 0 } ( \gamma _ { n } ) = 2 A / \sqrt { 2 }$ 

- La suite $( \delta _ { n } ) _ { n }$ de terme général $\delta 5 \pi / 4 + 2 \pi n$ tend vers +o. Pour tout $n \in \mathbb { N } .$ on a $\phi _ { 0 } ( \delta _ { n } ) = - 2 A / \sqrt { 2 }$ 

On en déduit que si $A \neq 0$ , la fonction $\phi _ { 0 }$ ne peut avoir de limite en O. Si $A = B = 0$ , cette limite vaut 0 car on a alors la fonction nulle. 

c) D'après ce qui précède, f est une solution de (E) ayant une limite 0 en +o. Supposons qu'il existe une seconde fonction <sub>g</sub> solution de (E) ayant une limite finie en +o. La fonction $f - g$ serait alors solution de l'équation diférentielle (Eo) et aurait une limite finie en +o. D'après ce que l'on vient d'établir, la seule solution de l'équation diférentielle (E) ayant une limite finie en +o est la fonction nulle. On a donc $f = g$ <sub>.</sub> On en conclut qu'il existe une unique solution de (E) ayant une limite finie en +o. Puisque f vérifie cette propriété, l'unique solution est $f$ . 

4 - Pour tout réel x strictement positif, 

$$
f (x) = u (x) \cos (x) - v (x) \sin (x).
$$

On a $\boldsymbol { v } ( \boldsymbol { x } ) \underset { 0 ^ { + } } { \sim } - \ln ( \boldsymbol { x } )$ et sin $\underset { . } { ( x ) } \underset { 0 ^ { + } } { \sim }$ x. On en déduit que 

$$
\lim _ {x \to 0 ^ {+}} v (x) \sin (x) = - \lim _ {x \to 0 ^ {+}} x \ln (x) = 0.
$$

Par ailleurs, lorsque x tend vers 0, cos(x) tend vers 1 et $u ( x )$ admet une limite finie $u ( 0 )$ . On en déduit que 

$$
\lim _ {x \to 0 ^ {+}} f (x) = u (0).
$$

## Bibliographie



[1] S. Balac et L. Chupin, Analyse et algèbre, cours de mathématiques de deuxième année avec exercices corrigés et illustrations avec Maple, Collection Sciences appliquées de l'INSA de Lyon, PPUR, 2008. 





[2] R. Brouzet et H. Boualem, La planète � voyage au pays des nombres réels, Collection UniverSciences, Dunod, 2002. 





[3] B. Calvo et A. Calvo, Fonctions d'une variable, cours avec exemples et exercices corrigés, Collection DEUG, Masson, 1997. 





[4] A. Denmat et F. Héaulme, Algèbre linéaire, travaux dirigés, Dunod, 1999. 





(5] J.P. Escofier, Toute l'algèbre du premier cycle, cours et exercices corrigés, Collection Sciences Sup, Dunod, 2002. 





[6] D. Guinin et Joppin B., Mathématiques (en 4 tomes), Collection Les nouveaux Précis Bréal, Bréal, 1999. 





[7] B. Hauchecorne et D. Suratteau, Des mathématiciens de A <sub>à</sub> Z<sub>,</sub> Ellipses, 1996. 





[8] J. Lelong-Ferrand et J.M. Arnaudiès, Cours de mathématiques (en 4 tomes), Dunod, 1977. 





[9] J.M. Monier, Cours de mathématiques (en 7 tomes), Collection J'intègre, Dunod, 2003. 





[10] H. Muller, Mathématiques - méthodes, savoir-faire et astuces, Collection DEUG Sciences, Bréal, 2003. 



## Index

Accroissement finis, théorème, 769 taux, 748 Adhérence d’un ensemble, 119 point d', 119 valeur d’, 195 Anneau, 66 commutatif, 66 intègre, 73 Antécédent, 33 Application, 36, 38 bijective, 44 bornée, 594 composée, 40, 589 continue, 616 contractante, 629 convexe, 775 croissante,décroissante, 591 dérivable, 747 de classe Cⁿ, C∞, 764 identité, 38 injective, 42 intégrable, 892 linéaire, 369 lipschitzienne, 629 majorée, minorée, 593 monotone, 591 réciproque, 44 surjective, 43 Arc-cosinus. 685 Arc-sinus, 682 Arc-tangente, 687 Argument cosinus hyperbolique, 693 d’un nombre complexe, 139 principal, 139 sinus hyperbolique, 690 

Arithmétique moyenne, 204 suite, 201 Assertion, 3 quantifiée, 13 Asymptote, 847 Automorphisme, 62, 372 Base algébrique, 335 de départ, d’arrivée, 429 Base canonique de K[X], de Kn, de Kn[X], 336 Bertrand, intégrale de, 977 Bijection, 44, 657 Binôme, formule, 77, 103 Bioche, règles, 944 Bissectrice, première, 630 Borné application, 594 ensemble, 95 suite, 178 Borne inférieure, 96, 101, 594 supérieure, 96, 101, 594 Branche infinie, 847 parabolique, 853 Cardinal d’un ensemble, 24 Cauchy critère de, 980 problème, 1011 suite de, 198 théorème, 1025, 1045, 1063 Centre, d’un intervalle, 116 Cesàro, convergence au sens de, 204 Changement de bases pour un endomorphisme, 466 pour un morphisme, 465 

pour un vecteur, 463 Classe d’équivalence, 57 Coefficient binomial, 76 d’un polynôme, 221 d’un système linéaire, 515 d’une matrice, 415 Cofacteur, 509 Combinaison linéaire d’une famille finie, 316 d’une famille infinie, 316 Compact, ensemble, 118 Comparaison locale, 674 Compatibilité d'un système linéaire, 525 Complémentaire d’un ensemble, 29 Composant d'un vecteur, 351, 548 Concavité, 777 Condition nécessaire, 12 nécessaire et suffisante, 12 suffisante, 7 Congruence, 58 Connecteur logique, 4 Continue à droite, 618 à gauche, 618 par morceaux, 898 uniformément, 627 Continuité, 616 module de, 641 uniforme, 627 Contractante, 629 Convergence absolue, 988 au sens de Cesàro, 204 d’une intégrale, 966 d’une suite, 172 semi, 990 Convexe, application, 775 Coordonnées d’un vecteur, 336 Corps, 79 algébriquement clos, 251 des fractions rationnelles, 273 Cosinus hyperbolique, 676 Courbe, intégrale, 1010 

Critère de Cauchy, 980 de convergence absolue, 989 de Riemann, 987, 988 Croissante application, 591 suite, 187 Décomposition de Dunford, 567 Décroissante application, 591 suite, 187 Dérivée, 747 seconde, 760 successives, 760 Dérivabilité, 747 ensemble de, 751 Déterminant, 502 d’ordre 2, 495 d’ordre 3, 498 d’ordre n, 502 d’un système 2 × 2, 488 d’un système 3 × 3, 492 d’une matrice d’ordre n, 504 Développement asymptotique, 840, 842 de Taylor, 791 limité, 815 limité généralisé, 840 Degré d’un polynôme, 222 Densité, 114 Diagonale principale, 416, 417 Diagonalisation, 561 Diagramme cartésien d’une relation, 34 de Venn d’un ensemble, 24 sagittal d’une relation. 34 Difféomorphisme, 917 Différence d’ensembles, 28 Dimension. 341 Direction asymptotique, 853 Discontinuité, point de, 618 Discriminant d’un trinôme, 148 Distance, 109 Distributivité, 65 Divergence d’une intégrale, 966 

d'une suite, 172 Dividende (dans OC[X]), 228, 233 Diviseur (dans OC[X]), 228, 232, 233 Diviseur de zéro, 73 Division (dans OC[X]) euclidienne, 228 puissances croissantes, 233 puissances décroissantes, 23 Dominée, 721 Données d'un système linéaire, 515 d'une équation, 39 Droite vectorielle, 320, 323, 343 Échelle de comparaison, 856 Écriture cartésienne (dans <C), 135 polaire (dans <C) , 141 trigonométrique (dans <C), 140 Élément absorbant, 68 d'un ensemble, 23 minimal, maximal, 95 neutre, 60 nilpotent, 75 propre d'un endomorphisme, 543 d'une matrice, 551 simple, 283 symétrisable, symétrique, 60 Endomorphisme, 62, 372 diagonalisable, 561 nilpotent, 376, 442 trigonalisable, 569 Ensemble, 23 équipotent, 44 de définition, 36 de dérivabilité, 751 des invariants, 384 des opposés, 384 des parties d'un ensemble, 25 disjoint, 27 fermé, 117 fini, infini, 24 ouvert, 117 quotient, 57 structuré, 58 

vide, 24 Équation algébrique, 241, 552 homogène, 518 impossible, 39 possible, 39 Équivalence, 6 de fonctions, 722 de suites, 736 Équivalent, 844 Espace propre, 551 Espace vectoriel, 309, 588 de dimension finie, infinie, 339 Exponentielle complexe, 1032 réelle, 667 Extension de loi, 59 Extractrice, 194 Extremum, 773 Famille de vecteurs, 315 génératrice, 322, 328 liée, libre, 329, 331 Fermé, 117 Fonction, 34 en escalier, 888 monôme, 227 polynomiale, 227 spéciale, 937 Forme antisymétrique, 493 bilinéaire, 493 bilinéaire alternée, 493 canonique d'un trinôme, 148 linéaire, 369 multilinéaire, 500 multilinéaire alternée, 500 trilinéaire, 495 trilinéaire alternée, 495 Formule de Stirling, 205 d'Euler, 141 d'intégration par parties, 919, 973 de Binet, 411 

de Cramer, 522 de la moyenne, 934 de Leibniz, 761 de Maclaurin, 239, 792 de Moivre, 142 de primitivation par parties, 913 de Taylor à reste intégral, 935 pour les polynômes, 240 de Taylor-Lagrange, 789 de Taylor-Young, 821 de Viète, 248 du binôme de Newton, 103, 793 dans C, 136 dans un anneau, 77 pour les matrices, 428 du changement de variable, 914, 916, 921, 970 du triangle de Pascal, 76 Fraction rationnelle, 274 Géométrique, suite, 202 Graphe d’une relation, 33 Groupe, 63 commutatif, 63 linéaire, 374 linéaire d’ordre n sur K, 453 multiplicatif d’un corps, 79 Homéomorphisme, 917 Homomorphisme d’ensembles structurés. 62 Homothétie vectorielle. 380 Hyperplan vectoriel, 343 Hypothèse de récurrence, 20 Image d’un élément, 33 d’un ensemble, 36 d’une application, 36 d’une application linéaire, 382 directe, 36 réciproque, 36 Impaire, 590 Implication, 6 contraposée, 12 

réciproque, 7 Impropre, intégrale, 965 Inégalité de Cauchy-Schwarz, 106, 901 triangulaire, 108 Inclusion d’ensembles, 24 stricte d’ensembles, 25 Inconnue d’un système linéaire, 515 d’une équation, 39 Indéterminée. 226 Indice de nilpotence d’un endomorphisme, 377 d’une matrice carrée, 427 Infimum, 96 Injection, 42 Intégrable au sens de Riemann, 892 localement, 965 Intégrale convergente, 966 courbe, 1010 de Bertrand, 977 de Fresnel, 991 de Riemann, 892, 976 généralisée, 965, 966 impropre, 965 indéfinie, 902 Intégration, par parties, 919 Intérieur, 118 Intermédiaire, théorème des valeurs, 624 Intersection d’ensembles, 27 de sous-espaces vectoriels. 32 Intervalle, 116 Involution linéaire. 380. 385 Isomorphisme, 372 L'Hôpital, règle de, 780 Legendre, polynôme, 803 Liée, famille, 329 Libre, famille, 329 Limite à gauche, à droite, 613 d’une application, 597 

d’une suite, 172 Linéaire équation différentielle, 1011 application, 369 Lipschitzienne, 629 Localement intégrable, 965 Logarithme de base a, 666 népérien, 663 Loi de composition externe sur $\mathbb { K } [ X ]$ , 224 sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$ , 419 Loi de composition interne, 58 sur K[X], 222, 224 sur $\mathrm { M } _ { n , p } ( \mathbb { K } )$ , 418 sur $\mathrm { M } _ { n } ( \mathbb { K } )$ , 425 Lois de Morgan pour les assertions, 10 pour les ensembles, 30 Méthode des rectangles, 932 des zéros échelonnés, 345 variation de la constante. 1021 Majoré application, 593 ensemble, 95 suite, 179 Majorant, 95 d’une suite, 179 Matrice égale, 417 élémentaire, 420 équivalente, 469 antisymétrique, 424 associée à une application linéaire, 429 carrée d’ordre n, 416, 417 colonne, 416. 417 de passage, 458 diagonale, 417, 562 diagonalisable, 562 identité d’ordre n, 416, 417 inverse, 448 inversible, 448 ligne, 416, 417 nilpotente, 427, 442 

nulle, 416, 417 régulière, 448 rectangulaire, 415 semblable, 469 singulière, 448 symétrique, 424 transposée, 422 triangulaire, 418 trigonalisable, 569 Maximum, 773 Mineur, 509 Minimum, 773 Minoré application, 594 ensemble, 95 suite, 179 Minorant, 95 d’une suite, 179 Module d’un complexe, 138 de continuité, 641 Modulo, 57 Monôme, 222 Monotone application, 591 suite, 187 Morphisme d’anneaux, de corps, 81 d’ensembles structurés, 62 d’espaces vectoriels, 369 Moyenne arithmético-géométrique, 194 formule, 934 valeur, 934 Multiplicité d’un pôle, 277 d’une racine, 244, 277 d’une valeur propre, 555 Négligeable, 717 Nature d’une intégrale généralisée, 966, 983 d’une suite, 172 Nombre algébrique, 102 complexe, 134 

conjugué, 137 imaginaire pur, 135 d'or, 411 de Fibonacci, 318 de Lucas, 318 de Pell, 318 irrationnel, 102 rationnel, 93 transcendant, 102 Noyau, 382 Ordre de multiplicité d'un pôle, 277 d'une racine, 244, 277 d'une valeur propre, 555 Ouvert, 117 Périodique, Période, 590 Pôle d'une fraction rationnelle, 277 Paire, Parité, 590 Partie, 24 entière d'un réel, 110 d'une fraction rationnelle, 279 génératrice, 325 libre, 332 Pas (d'une subdivision), 887 Permutation, 49 identique, 49 impaire, 51 paire, 51 Plan vectoriel, 323, 343 Point adhérent, 119 d'accumulation, 119 d'inflexion, 777 de discontinuité, 616 discontinuité, 618 fixe, 630 intérieur, 118 isolé, 119 Polynôme caractéristique, 552 dérivé, 236 de Lagrange, 258 de Legendre, 803 

divisible, 232 formel, 221 générateur, 227 irréductible, 232 multiple, 232 normalisé, 222 nul, 221 premier, 232 réductible, 232 scindé, scindable, 249 unitaire, 222 Prédicat, 4 composé, 4 incompatible, 10 logiquement équivalent, 7 Primitive, 907 Principe du tiers-exclu, 3 Produit cartésien d'ensembles, 31 Projecteur, 380, 385 Projection vectorielle, 377, 383, 385, 432 Prolongement par continuité, 622 Propriété d'Archimède, 102 des segments emboîtés, 19 Quantificateur, 12 Quotient (dans OC[X]), 228 Résidu à un pôle, 289 Règle de Bioche, 944 de L'Hôpital, 780 de Sarrus, 499 Racine n-ième, 150 d'un réel, 111 de l'unité, 151 fonction, 661 primitive de l'unité, 156 d'un polynôme, 241 d'une fraction rationnelle, 277 deuxième, 145 simple, multiple, 244, 277 Raisonnement par analyse-synthèse, 403 par contraposée, 16 

par contre-exemple, 19 par hypothèse auxiliaire, 16 par l’absurde, 17 par récurrence, 19 Rang, 171 d’un système linéaire, 519 d’une application linéaire, 395 d’une famille de vecteurs, 344 d’une matrice, 443 Rangée d’une matrice, 415 Rectangles, méthode des, 932 Relation, 33 d’équivalence, 57 d’ordre, 94 d’ordre total, 95 de Chasles, 899 de congruence, 58 réflexive, 57 symétrique, 57 transitive, 57 Reste dans K[X], 228, 233 de Taylor, 791 Riemann critère, 987, 988 intégrale de, 976 somme, 927 Runge, phénomène de, 788 Second membre d’un système linéaire, 515 d’une équation, 39 Semi convergence, 990 Signature d’une permutation, 51 498,500 Singleton, 24 Sinus hyperbolique, 676 Solution banale ou triviale, 518 d’un système linéaire, 515 d’une équation, 39 générale, 1010 particulière, 1010 Somme de Riemann, 927 de sous-espaces, 351, 548 directe, 351, 548 

Sous-ensemble, 24 Sous-espace propre, 547 Sous-espace vectoriel, 319 engendré, 322, 328 supplémentaire, 351, 548 Sous-famille de vecteurs, 315 Sous-suite, 194 Spectre d’une matrice, 551 Stationnaire, suite, 171 Stirling, 205 Subdivision adaptée, 888 d’un intervalle, 887 Suite, 171 adjacentes, 191 arithmétique, 201 bornée, 178 convergente, 172 de Cauchy, 198 de Fibonacci, 318, 392, 400, 411 divergente, 172 extraite, 194 géométrique, 202 limite, 172 majorée, 179 minorée, 179 nature, 172 stationnaire, 171 Supremum, 96 Sur-famille de vecteurs. 315 Surjection, 43 Symétrie vectorielle, 377, 384, 432 Symbole, de Kronecker, 417 Système linéaire, 515 équivalent, 516 carré, 515 déterminé. indéterminé. 516 de Cramer, 521 de type (n, p) ou n × p, 515 homogène, 515 rectangulaire, 515 sous/sur abondant, 515 Table de vérité, 5 Tangente hyperbolique, 676 Tautologie, 9 

Terme d'une matrice, 415 Théorème Cauchy, 1063 d'Abel, 991 d'encadrement, 185, 605 de Bolzano-Weierstrass, 197 de Cauchy, 1025, 1045 de d'Alembert-Gauss, 251 de Grassmann, 355 de la base incomplète, 339 de Rolle, 766 des accroissement finis, 769, 779 des valeurs intermédiaires, 624 du rang, 395 Trace d'une matrice, 4 73 Transposition, 49 Triangle de Pascal, 77 Trigonalisation, 569 Uniforme continuité, 627 Union d'ensembles, 27 Unité imaginaire, 134 

Valeur absolue, 107, 749 d'adhérence, 195 moyenne, 934 propre, 551 d'un endomorphisme, 543 simple, multiple, 555 Valuation d'un polynôme, 222 Vandermonde, 783 Vecteur colinéaire, coplanaire, 333 d'un espace vectoriel, 309 générateur, 325 linéairement dépendant, 329 propre d'un endomorphisme, 543 d'une matrice, 551 Voisinage, 116 au, sur un, 717 de l'infini, 120 

Zéro, 636 

Stéphane BALAC est Maître de Conférences en mathématiques à !'Ecole Nationale Supérieure des Sciences Appliquées et de Technologie (ENSSAT) de Lannion. Agrégé de Mathématiques, il a enseigné pendant plusieurs années les mathématiques en premier cycle l'INSA de Lyon dans la filière classique et dans la filière internatio nale ASINSA. Docteur de l'Université de Rennes 1, ses recherches portent sur la modélisation mathématique<sup>'</sup> et l'étude de méthodes numériques en électromagnétisme dans le cadre d'applications en imagerie médicale et plus récemment en optronique et télécommunications optiques. 

Frédéric STURM est Maître de Conférences à l'Institut National des Sciences Appliquées (INSA) de Lyon enseigne les mathématiques et l'analyse numérique en premier cycle dans la filière classique et dans la filière internationale ASINSA. Il est Docteur de l'Université de Toulon et du Var et chercheur au Laboratoire de Mécanique des Fluides et d'Acoustique (LMFA) Ses recherches portent sur la résolution mathématique et numérique de problèmes de propagation d'ondes acoustiques et problèmes inverses dans des milieux multicouches, et plus particulièrement sur la caractérisation et la quantification d'effets tridimensiollOels en acoustique sous-marine. 
