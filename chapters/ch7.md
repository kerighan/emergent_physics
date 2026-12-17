# Chapitre VII — Qu'est-ce qu'une direction ?

> **Question.** Un objet libre conserve-t-il quelque chose qui mémorise *où il va* — et peut-on définir cette chose sans jamais parler de coordonnées ?

Le chapitre VI nous a laissé un personnage encombrant : le nombre d'onde $k$, qui décide de tout et que nous ne savons définir que sur un anneau bien régulier. Nous allons le prendre à revers. Plutôt que de partir des ondes, repartons de la question la plus naïve qui soit — *comment savoir, en regardant l'état du monde, dans quel sens va un objet ?* — et construisons de nos mains un instrument qui y réponde. Nous découvrirons ensuite que cet instrument est conservé, pourquoi il l'est, et ce que $k$ avait à voir là-dedans.

## 1. Fabriquer un détecteur de sens

L'état du monde, ce sont deux photographies : aujourd'hui, $u(t)$, et hier, $u(t-1)$. Si un objet se déplace vers la droite, la photographie d'aujourd'hui doit ressembler à celle d'hier *poussée d'un cran vers la droite*. S'il va vers la gauche, à celle d'hier poussée vers la gauche. Voilà notre idée ; il ne reste qu'à la chiffrer.

Plaçons-nous sur l'anneau, et donnons un nom au geste « pousser d'un cran ».

> **Définition (translation).** $T$ est l'opération qui pousse tout le champ d'un cran vers la droite :
> $$(Tu)_n = u_{n-1} \qquad (\text{indices modulo } N).$$
> L'opération inverse, qui pousse vers la gauche, est sa transposée : $(T^\top u)_n = u_{n+1}$.

Pour mesurer la *ressemblance* de deux champs, nous avons un outil tout prêt : leur produit scalaire, $a^\top b = \sum_n a_n b_n$. Il est grand quand les deux champs sont forts aux mêmes endroits, petit quand ils ne se recouvrent pas. Formons donc les deux ressemblances
$$
\begin{aligned}
R(t) &= u(t)^\top\, T\,u(t-1) && (\text{avec hier poussé à droite}),\\
G(t) &= u(t)^\top\, T^\top u(t-1) && (\text{avec hier poussé à gauche}),
\end{aligned}
$$
et prenons leur différence :

> **Définition (quantité de mouvement).**
> $$\boxed{\;P(t) \;=\; \tfrac12\bigl[R(t) - G(t)\bigr] \;=\; \tfrac12 \sum_n u_n(t)\,\bigl(u_{n-1}(t{-}1) - u_{n+1}(t{-}1)\bigr).\;}$$

(Le facteur $\tfrac12$ est une convention ; le §4 montrera qu'elle est la bonne.) Essayons tout de suite l'instrument sur notre bosse fétiche.

> **À la main.** La bosse $(1,2,1)$ du chapitre III, lancée vers la droite : aujourd'hui elle occupe les nœuds $-1, 0, 1$ ; hier elle occupait $-2, -1, 0$.
>
> *Hier poussé à droite* retombe exactement sur aujourd'hui : $R = 1\times1 + 2\times2 + 1\times1 = 6$.
>
> *Hier poussé à gauche* occupe $-3,-2,-1$ : il ne recouvre aujourd'hui qu'au nœud $-1$, où il vaut $1$ contre $1$. Donc $G = 1$.
>
> $$P = \tfrac12(6 - 1) = +\tfrac52 .$$
>
> Lancée vers la gauche, les rôles s'échangent : $P = \tfrac12(1 - 6) = -\tfrac52$. Et au repos (hier $=$ aujourd'hui), les deux décalages recouvrent aujourd'hui de la même façon, $R = G = 1\times2 + 2\times1 = 4$ : $P = 0$.

![Le détecteur de sens à l'œuvre sur la bosse lancée vers la droite. En bleu, aujourd'hui ; derrière, en orange translucide, hier poussé d'un cran. On multiplie les deux piles de chaque nœud ; la somme des produits est la ressemblance.](../figures/ressemblance.png)

Le verdict est net : $P$ est **positif vers la droite, négatif vers la gauche, nul au repos**. Lisons aussi la seconde écriture de la définition : au nœud $n$, le facteur $u_{n-1}(t{-}1) - u_{n+1}(t{-}1)$ compare *hier à gauche* et *hier à droite* — il détecte de quel côté l'objet arrive ; et il est pondéré par $u_n(t)$ — là où l'objet se trouve. $P$ est un produit « présence $\times$ provenance », sommé sur l'univers.

Nous avons un détecteur. Mais un détecteur n'est pas encore une loi : rien ne dit que sa lecture reste la même au cours du temps. Pour le savoir, il faut comprendre ce qui, dans notre univers, rend légitime le geste « pousser d'un cran ».

## 2. La symétrie, écrite comme une équation

Sur l'anneau, tous les lieux se valent : si l'on décale toute la configuration d'un cran, les lois ne s'en aperçoivent pas. Cette phrase a une traduction exacte, en trois propriétés de $T$ dont chacune se vérifie en une ligne.

**(i) Décaler ne perd rien.** $T^\top T = I$ : pousser à droite puis à gauche ramène au point de départ.

**(ii) Un décalage passe d'un côté à l'autre d'un produit scalaire en s'inversant.** $a^\top (T b) = (T^\top a)^\top b$. En effet $\sum_n a_n b_{n-1} = \sum_m a_{m+1} b_m$ : comparer $a$ à « $b$ poussé à droite », c'est comparer « $a$ poussé à gauche » à $b$.

**(iii) Décaler et mesurer la rugosité commutent.**
$$
\boxed{\;T L = L T.\;}
$$
Calculons les deux membres sur un champ $u$, au nœud $n$. D'un côté, $(TLu)_n = (Lu)_{n-1} = 2u_{n-1} - u_{n-2} - u_n$. De l'autre, $(LTu)_n = 2(Tu)_n - (Tu)_{n-1} - (Tu)_{n+1} = 2u_{n-1} - u_{n-2} - u_n$. Les mêmes trois termes. $\blacksquare$

Ne passons pas trop vite sur (iii) : c'est **la** traduction mathématique de l'homogénéité. Elle dit que *le Laplacien ne sait pas où il est* : calculer l'écart de chaque point à ses voisins puis décaler le résultat, ou décaler d'abord et calculer ensuite, c'est pareil. Sur un graphe quelconque, cette équation n'aurait même pas de sens — il n'existe aucune manière de « pousser d'un cran » un graphe irrégulier en le superposant à lui-même. Elle est vraie ici parce que l'anneau, décalé, retombe exactement sur l'anneau.

Conséquence immédiate : si $u(t)$ est une solution de la dynamique, alors $Tu(t)$ en est une aussi. (Appliquons $T$ à la règle : $Tu(t{+}1) = 2\,Tu(t) - Tu(t{-}1) - c^2\,TLu(t)$, et le dernier terme vaut $c^2 L\,(Tu(t))$ grâce à (iii) : c'est la règle, écrite pour le champ décalé.) L'histoire d'un objet, rejouée un cran plus loin, est une histoire tout aussi légale.

## 3. $P$ est conservé — et l'on voit pourquoi

Suivons maintenant nos deux ressemblances d'un instant au suivant. Pour alléger, notons $u_+ = u(t+1)$, $u = u(t)$, $u_- = u(t-1)$, et écrivons la règle sous la forme
$$
u_+ \;=\; W u - u_- , \qquad\text{avec}\qquad W = 2 - c^2 L .
$$
L'opérateur $W$ hérite des deux vertus de $L$ : il est symétrique, et il commute avec $T$.

**La ressemblance « à droite », un pas plus tard.** Par définition $R(t+1) = u_+^\top\, T u$. Remplaçons $u_+$ par la règle :
$$
R(t+1) \;=\; (Wu)^\top (Tu) \;-\; u_-^\top (Tu).
$$
Le dernier terme se reconnaît grâce à (ii) : $u_-^\top (Tu) = (T^\top u_-)^\top u = G(t)$. Donc
$$
R(t+1) = (Wu)^\top(Tu) - G(t).
$$

**La ressemblance « à gauche ».** Le même calcul, en échangeant $T$ et $T^\top$, donne
$$
G(t+1) = (Wu)^\top(T^\top u) - R(t).
$$

**La soustraction.**
$$
R(t+1) - G(t+1) \;=\; \bigl[R(t) - G(t)\bigr] \;+\; \underbrace{(Wu)^\top (Tu) - (Wu)^\top(T^\top u)}_{\text{ce terme est-il nul ?}} .
$$
Tout se joue sur le dernier terme, et c'est ici — ici seulement — que l'homogénéité travaille. Transformons son second morceau, un geste à la fois :
$$
(Wu)^\top(T^\top u) \;\overset{\text{(ii)}}{=}\; (T W u)^\top u \;\overset{\text{(iii)}}{=}\; (W T u)^\top u \;\overset{W \text{ symétrique}}{=}\; (Tu)^\top (W u).
$$
C'est exactement le premier morceau. Leur différence est nulle.

> **Théorème (conservation de la quantité de mouvement).** Sur l'anneau, $P(t+1) = P(t)$ pour toute solution. *Exactement.*

Remarquons ce que la preuve dit de fin : ni $R$ ni $G$ ne sont conservées. D'un instant à l'autre, les deux ressemblances peuvent varier énormément. Mais elles varient **de la même quantité** — et c'est leur différence qui est gravée dans le marbre.

> **Expérience.** Un champ entièrement aléatoire sur un anneau de $12$ nœuds ($c = 0{,}7$). Sur trois pas consécutifs, on relève $(R, G) = (-1{,}20 ;\, 0{,}73)$, puis $(3{,}47 ;\, 5{,}40)$, puis $(19{,}63 ;\, 21{,}56)$. Les deux ressemblances s'envolent ; leur demi-différence vaut $-0{,}964$, puis $-0{,}964$, puis $-0{,}964$.

Relisons la preuve pour voir *qui a fait quoi*. La règle a servi une fois (pour remplacer $u_+$). La symétrie de $L$, héritée du chapitre I, a servi une fois. Et l'homogénéité $TL = LT$ a servi une fois, à l'étape (iii). Retirez-la — sur un graphe qui ne se superpose pas à lui-même — et le dernier terme n'a plus aucune raison de s'annuler : la conservation tombe. C'est le théorème de Noether, annoncé en aparté au chapitre IV, réduit à son squelette :

> **une symétrie de la loi** ($TL = LT$) **+ une structure de la loi** ($L$ symétrique) **⇒ une conservation**.

Rien d'autre. Pas de coordonnées, pas de vecteurs, pas de passage à la limite.

Et l'on aperçoit même une *recette* commune avec le chapitre IV. Là-bas, nous avions fait apparaître l'énergie en multipliant la règle par la différence entre **demain et hier**, $u_+ - u_-$. Ici, tout revient à multiplier la règle par la différence entre **décalé à droite et décalé à gauche**, $Tu - T^\top u$. Dans les deux cas : on multiplie la loi par ce que la symétrie fait subir au champ, et la quantité conservée tombe toute seule. Indifférence à la date, énergie ; indifférence au lieu, élan.

## 4. $P$ sur une onde : le retour de $k$

Il est temps de retrouver notre personnage encombrant. Que vaut $P$ sur l'objet élémentaire du chapitre VI, l'onde progressive $u_n(t) = \cos(kn - \omega t)$ ? Le calcul est court et il vaut la peine d'être fait une fois. Posons $\theta_n = kn - \omega t$, de sorte qu'aujourd'hui vaut $\cos\theta_n$ et hier $u_n(t-1) = \cos(\theta_n + \omega)$.

Le facteur « provenance » d'abord. Hier à gauche moins hier à droite :
$$
\cos(\theta_n + \omega - k) - \cos(\theta_n + \omega + k) \;=\; 2\,\sin k\;\sin(\theta_n + \omega),
$$
par l'identité $\cos(a - b) - \cos(a+b) = 2\sin a\,\sin b$. Multiplions par la « présence » $\cos\theta_n$ :
$$
\cos\theta_n\,\sin(\theta_n + \omega) \;=\; \tfrac12\bigl[\sin\omega + \sin(2\theta_n + \omega)\bigr].
$$
Le premier terme ne dépend pas du nœud ; le second oscille le long de l'anneau et sa somme sur un tour complet est nulle. Il reste $N$ fois $\tfrac12\sin\omega$, et avec les facteurs accumulés :
$$
\boxed{\;P_{\text{onde}} \;=\; \frac{N}{2}\,\sin k\,\sin\omega.\;}
$$
Chaque facteur parle. La formule est **impaire en $k$** : l'onde $-k$, qui court dans l'autre sens, porte l'élan opposé ; une onde stationnaire, superposition de $+k$ et $-k$, porte un élan exactement nul. Elle s'annule pour $k = 0$ (le fond uniforme ne va nulle part) et — plus subtil — pour $k = \pi$ : le zigzag, dont le chapitre VI a montré qu'il piétine, a beau vibrer de toutes ses forces, son élan est nul. $P$ ne se laisse pas impressionner par l'agitation : il ne compte que le *transport*.

**L'énergie de la même onde.** Le même genre de calcul, appliqué à la formule du chapitre IV, donne l'énergie. Pour le terme de mouvement, $\sum_n (\cos\theta_n - \cos(\theta_n+\omega))^2 = N(1 - \cos\omega)$ (les carrés valent $\tfrac12$ en moyenne, le produit croisé $\tfrac12\cos\omega$). Pour le terme de forme, on utilise $Lu = \lambda(k)\,u$ et la relation de dispersion sous la forme $c^2\lambda(k) = 2(1 - \cos\omega)$. En additionnant :
$$
E_{\text{onde}} \;=\; \frac{N}{2}(1 - \cos\omega) \;+\; \frac{N}{2}(1-\cos\omega)\cos\omega \;=\; \frac{N}{2}\,\sin^2\omega .
$$

![Élan et énergie d'une onde d'amplitude $1$, par nœud, en fonction de son nombre d'onde ($c = 0{,}7$). L'énergie ne dépend pas du sens de parcours ; l'élan, si. Aux deux bords, le zigzag : beaucoup d'énergie, aucun élan.](../figures/elan-onde.png)

**Le rapport des deux.** Divisons :
$$
\frac{P}{E} \;=\; \frac{\sin k}{\sin\omega} .
$$
Or cette fraction, nous pouvons la reconnaître. Écrivons la relation de dispersion sous la forme $\cos\omega = 1 - c^2(1 - \cos k)$ et dérivons les deux membres par rapport à $k$ : $\sin\omega\;\tfrac{d\omega}{dk} = c^2 \sin k$. Donc $\sin k/\sin\omega = v_g/c^2$, et
$$
\boxed{\;P \;=\; \frac{E\,v_g}{c^2}.\;}
$$
C'est une relation **exacte**, sans approximation, et elle est d'une simplicité désarmante : *l'élan d'une onde, c'est son énergie, multipliée par la vitesse à laquelle cette énergie voyage* (au facteur $c^2$ près, qui fixe les unités). L'élan n'est pas une substance de plus : c'est de l'énergie en transit.

> **À la main.** Notre bosse $(1,2,1)$ dans le monde $c = 1$ voyage à la vitesse $1$. La formule prédit $P = E \times 1 / 1 = E$. Or nous avons calculé séparément $E = \tfrac52$ (chapitre IV) et $P = \tfrac52$ (§1 de ce chapitre). ✓

> **Expérience.** Une onde pure sur un anneau de $24$ nœuds, $k = 2\pi \times 5/24$, $c = 0{,}7$. On mesure directement sur le champ $P = 8{,}937$ et $E = 7{,}134$ ; les formules donnent $8{,}937$ et $7{,}134$. Le rapport $c^2P/E$ vaut $0{,}6139$, et la pente de la courbe de dispersion en ce point, $0{,}6139$.

**Et $k$, dans tout cela ?** Aux grandes longueurs d'onde, $\sin k \approx k$ et $\sin\omega \approx \omega$, donc
$$
P \;\approx\; \frac{E}{\omega}\;k .
$$
Voilà enfin ce qu'est le nombre d'onde : **l'élan que porte une onde, rapporté à la quantité $E/\omega$**. À $E/\omega$ donné, plus l'ondulation est serrée, plus elle transporte d'élan. C'est pourquoi les physiciens appellent $k$ la **quasi-impulsion** : sur un réseau, il joue le rôle que l'impulsion joue dans le continu. (Quant au rapport $E/\omega$, qui s'invite ici sans prévenir, gardons-le dans un coin de la tête : il reviendra au chapitre XI, et pas par la petite porte.)

Le préfixe *quasi* rappelle une particularité de bon aloi : $k$ vit sur un cercle. Les ondulations $k$ et $k + 2\pi$ sont indiscernables, puisque seules comptent les valeurs aux nœuds — et notre formule le sait, elle qui ne fait intervenir que $\sin k$. L'élan d'un monde discret est une grandeur *périodique* : en serrant toujours plus les ondulations, on finit par revenir au point de départ, en passant par le zigzag qui ne transporte rien. Retenons cette bizarrerie : elle aura des conséquences.

## 5. Alors, qu'est-ce qu'une direction ?

Nous pouvons répondre à la question du titre, et la réponse renverse l'intuition géométrique.

Dans l'espace ordinaire, on croit l'ordre suivant : *d'abord* il y a des directions (des vecteurs), *ensuite* les objets en mouvement en choisissent une, *enfin* la conservation de l'élan est un théorème. Notre reconstruction inverse tout. Au départ, il n'y a **aucune** direction — un graphe n'a pas de vecteurs. Il y a en revanche des **symétries** : des façons $T$ de superposer le graphe à lui-même, et chacune fabrique, par le calcul du §3, une quantité conservée $P$. Une « direction », c'est le *signe et la grandeur de cet élan conservé* : aller à droite, c'est avoir $P > 0$. Le mouvement rectiligne uniforme du chapitre III reçoit ici sa vraie explication : l'objet ne « suit » pas une droite (il n'y en a pas) — il conserve son $P$, et conserver son $P$, *c'est* aller tout droit.

> **Le déclic.** Une direction n'est pas une propriété de l'espace : c'est une propriété des *symétries* de l'univers. Il y a exactement autant de directions que de façons indépendantes de décaler le graphe sur lui-même. L'anneau en possède une (et son inverse) : son monde est unidimensionnel. Une grille en possède deux : monde bidimensionnel. La *dimension* elle-même, que nous n'avions jamais définie, vient de recevoir sa définition : c'est le nombre de conservations d'élan que l'univers offre.

Et la contraposée est physique, vérifiable, et un peu vertigineuse : sur un graphe **sans symétrie de translation** — un réseau désordonné, un arbre irrégulier — il n'existe ni $T$, ni $P$, ni directions. Aucun objet ne peut y « aller tout droit », non par maladresse, mais parce que *tout droit n'y veut rien dire*. Le chapitre VI l'avait pressenti (pas de modes jumeaux, pas de relais) ; nous savons maintenant le dire en une phrase : **le mouvement inertiel est la monnaie d'une symétrie**. Le chapitre XI ira voir sur place ce que deviennent les objets dans un univers qui n'en a pas.

## 6. Où nous en sommes

Le butin du chapitre, en tableau — car il complète une structure entamée au chapitre IV :

| Indifférence de la loi | Ce qu'elle dit | Quantité conservée |
|---|---|---|
| à la date | mêmes coefficients à tout instant | énergie $E$ (chap. IV) |
| au niveau du champ | $L\mathbf 1 = 0$ | dérive du total, $S(t) - S(t{-}1)$ (chap. IV) |
| au lieu | $TL = LT$ | quantité de mouvement $P$ (ce chapitre) |

Trois indifférences, trois trésors : la grille de Noether, annoncée en aparté, est devenue une machine qui tourne. Nous tenons désormais les deux monnaies fondamentales de toute mécanique — $E$ et $P$ — et même leur taux de change, $P = E\,v_g/c^2$, sans avoir jamais importé un seul concept géométrique.

Mais ce tableau dessine en creux la prochaine étape. Toute notre physique est celle d'un monde *parfaitement homogène* — et un monde parfaitement homogène est un monde où il ne se passe rien : les objets y vont tout droit, éternellement, et c'est tout. Le monde intéressant commence quand *quelque chose, quelque part, est différent* : un lieu qui attire, un lieu qui repousse. Or nous savons maintenant exactement ce que « casser l'homogénéité » coûtera : l'étape (iii) de notre preuve s'effondre, et $P$ cesse d'être conservé. Loin d'être une catastrophe, ce sera notre définition : la variation de l'élan en un pas, $P(t{+}1) - P(t)$, mesurera *ce que le monde inflige à l'objet*. Les physiciens ont un nom pour cette grandeur. Il figure dans la plus célèbre équation de Newton.

> **Chapitre suivant — VIII. Qu'est-ce qu'une force ?**
> *Où l'on casse l'homogénéité, et où $F = \Delta P/\Delta t$ cesse d'être un axiome pour devenir une définition.*

## À l'établi — Peser les deux moitiés

*Matériel : le film de la bosse scindée (établi du chapitre III), arrêté à l'instant 3.*

![](../figures/etabli-pesee-droite.png){.vignette}

**Geste 1 — le bloc de droite, seul.** Cachez la moitié gauche. Aujourd'hui (en bleu) est un cran à droite d'hier (en orange). Poussez hier d'un cran à droite : il tombe pile sur aujourd'hui, $R = 1 + 1 = 2$. Poussez-le à gauche : plus aucun recouvrement, $G = 0$. Donc $P = \tfrac12(2 - 0) = +1$.

![](../figures/etabli-pesee-gauche.png){.vignette}

**Geste 2 — le bloc de gauche.** Tout est inversé : $R = 0$, $G = 2$, donc $P = -1$.

![](../figures/etabli-pesee-tout.png){.vignette}

**Geste 3 — le tout.** $P = +1 - 1 = 0$. C'est ce qu'il fallait : la bosse de départ était au repos, son élan était nul, et l'élan est conservé. Elle n'a pas perdu son immobilité : elle l'a partagée en deux élans opposés.

**Geste 4 — l'énergie de chaque moitié.** Pour le bloc de droite : écarts entre aujourd'hui et hier $(-1, 0, 1)$, mouvement $1$ ; forme $0$. Énergie $1$. Les deux moitiés : $2$, le total de l'établi du chapitre IV. Et pour chacune, $P = E\,v/c^2 = 1 \times 1 / 1$ : la relation du §4, lue sur deux cases.

**À essayer.** Lancez l'une contre l'autre deux bosses $(1,2,1)$. Que vaut $P$ avant, pendant, après la rencontre ?
