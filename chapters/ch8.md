# Chapitre VIII — Qu'est-ce qu'une force ?

> **Question.** Comment un lieu peut-il agir sur un objet — et que devient l'élan quand tous les lieux ne se valent plus ?

Notre univers est ennuyeux à la perfection : tout y va tout droit, pour toujours. Pour qu'il s'y passe quelque chose, il faut qu'un lieu puisse *agir* — attirer, repousser, freiner. Nous allons donc casser l'homogénéité. Mais pas n'importe comment : nous chercherons la modification la plus pauvre que nos axiomes tolèrent, puis nous regarderons, calcul en main, ce qu'elle fait à nos deux trésors, l'élan et l'énergie. La deuxième loi de Newton, la masse et la chute des corps en sortiront — dans cet ordre.

## 1. La seule porte restée ouverte

Reprenons la dérivation du chapitre III. Nous y avions imposé : localité, linéarité, homogénéité (de lieu et de date), champ constant inerte, réversibilité — et la règle était unique. Relâchons maintenant *une seule* exigence : l'homogénéité **de lieu**. Les coefficients ont désormais le droit de dépendre du nœud. La forme générale redevient, au nœud $v$ :
$$
u_v(t{+}1) = \alpha_v\, u_v(t) + \beta_v\, u_v(t{-}1) - \gamma_v\,(Lu(t))_v - \delta_v\,(Lu(t{-}1))_v .
$$
La réversibilité se discute exactement comme au chapitre III, nœud par nœud, et donne la même chose : $\delta_v = 0$ (sinon on ne peut pas remonter le temps localement) et $\beta_v = -1$ (pour que la loi à rebours soit la même loi). Restent $\gamma_v$ et $\alpha_v$. Le premier serait un couplage $c_v^2$ variable d'un lieu à l'autre — intéressant, mais gardons $c$ uniforme pour isoler la nouveauté. Toute la liberté nouvelle tient alors dans $\alpha_v$. Au chapitre III, c'est l'exigence « un champ plat ne bouge pas » qui le fixait à $2$ ; mesurons donc de combien on s'en écarte, en posant $\alpha_v = 2 - V_v$ :
$$
\boxed{\;u_v(t{+}1) = 2\,u_v(t) - u_v(t{-}1) - c^2\,(Lu(t))_v - V_v\, u_v(t).\;}
$$
C'est la seule porte que nos axiomes laissaient ouverte : **un nombre par nœud**, multipliant la valeur locale du champ à l'instant présent.

Que fait physiquement ce nombre ? Lisons le nouveau terme comme nous avions lu le Laplacien. Le terme $-c^2 (Lu)_v$ rappelle le nœud *vers ses voisins*. Le terme $-V_v u_v$ le rappelle *vers zéro*, d'autant plus fort que $V_v$ est grand : c'est comme si chaque nœud était, en plus, attaché à un ressort fixé au sol, de raideur $V_v$. Le paysage des $V_v$ est un relief de raideurs. Les physiciens l'appellent un **potentiel**.

Notons tout de suite le prix payé : là où $V_v \neq 0$, un champ plat n'est plus inerte — le ressort le tire vers zéro. C'est assumé : un lieu qui agit est, par définition, un lieu qui ne laisse pas tout tranquille.

## 2. Ce que $V$ fait à l'élan

Le chapitre VII a préparé le terrain. La conservation de $P$ reposait sur un calcul en trois temps ; refaisons-le avec le terme en plus, et regardons *exactement* ce qui fuit. La règle s'écrit maintenant
$$
u_+ \;=\; W u \;-\; V u \;-\; u_- , \qquad W = 2 - c^2L ,
$$
où $Vu$ désigne le champ de valeurs $V_n u_n$. Les deux ressemblances deviennent, un pas plus tard,
$$
\begin{aligned}
R(t+1) &= (Wu)^\top(Tu) - (Vu)^\top(Tu) - G(t),\\
G(t+1) &= (Wu)^\top(T^\top u) - (Vu)^\top(T^\top u) - R(t).
\end{aligned}
$$
Soustrayons. Les termes en $W$ s'annulent entre eux, comme au chapitre VII — $L$ commute toujours avec $T$, rien n'a changé de ce côté. Mais les termes en $V$, eux, restent :
$$
2\bigl[P(t+1) - P(t)\bigr] \;=\; -(Vu)^\top\bigl(Tu - T^\top u\bigr) \;=\; -\sum_n V_n\,u_n\,\bigl(u_{n-1} - u_{n+1}\bigr).
$$
Développons : $-\sum_n V_n u_n u_{n-1} + \sum_n V_n u_n u_{n+1}$. Dans la première somme, renommons $n$ en $n+1$ : elle devient $-\sum_n V_{n+1}\,u_{n+1}u_n$. Les deux sommes portent alors sur le même produit $u_n u_{n+1}$, celui des deux bouts de l'arête $\{n, n+1\}$, et se regroupent :

> **Théorème (deuxième loi de Newton).** Pour toute solution de la règle avec potentiel, sur l'anneau,
> $$\boxed{\;P(t{+}1) - P(t) \;=\; -\,\tfrac12\sum_n \bigl(V_{n+1} - V_n\bigr)\; u_n(t)\, u_{n+1}(t).\;}$$

La variation de l'élan en un pas de temps : c'est, mot pour mot, ce que Newton appelle une **force**. Mais lisons le membre de droite, car il en dit plus long que le $F$ abstrait des manuels. C'est une somme sur les arêtes, et chaque arête contribue un produit de deux facteurs :

- $V_{n+1} - V_n$ est la **pente du potentiel** le long de l'arête ;
- $\tfrac12 u_n u_{n+1}$ est la **présence de l'objet** sur l'arête — grande là où le champ est intense aux deux bouts, nulle là où l'objet n'est pas.

Et le signe : l'élan diminue quand l'objet occupe une *montée* de $V$. **L'objet est poussé vers les potentiels faibles** — il dévale le relief.

> **À la main — une marche.** Dans le monde $c = 1$, lançons la bosse $(1,2,1)$ vers une marche de potentiel : $V_n = 0$ pour $n \le 0$, et $V_n = \tfrac12$ pour $n \ge 1$. À l'instant $0$, la bosse occupe les nœuds $-1, 0, 1$ : elle a déjà un pied sur la marche.
>
> *Prédiction du théorème.* Une seule arête est en pente, celle qui relie $0$ à $1$, et la bosse y vaut $u_0 = 2$, $u_1 = 1$. Donc $\Delta P = -\tfrac12 \times \tfrac12 \times 2 \times 1 = -\tfrac12$ : l'élan doit passer de $\tfrac52$ à $2$.
>
> *Vérification directe.* Calculons l'instant suivant avec la règle. Seul le nœud $1$ sent le potentiel au départ : $u_1(1) = u_0(0) + u_2(0) - u_1(-1) - V_1\,u_1(0) = 2 + 0 - 0 - \tfrac12 = \tfrac32$ (au lieu de $2$ sans la marche). Les autres valeurs sont celles du chapitre III : $u(1)$ vaut $(1, \tfrac32, 1)$ sur les nœuds $0, 1, 2$. Mesurons son élan avec le détecteur du chapitre VII. Hier poussé à droite vaut $(1,2,1)$ sur les nœuds $0,1,2$ : $R = 1\times1 + \tfrac32\times 2 + 1\times 1 = 5$. Hier poussé à gauche vaut $(1,2,1)$ sur $-2,-1,0$ et ne recouvre aujourd'hui qu'au nœud $0$ : $G = 1$. Donc $P = \tfrac12(5 - 1) = 2$. ✓
>
> Le sommet de la bosse a été raboté d'un quart, et l'élan a baissé d'exactement ce que la formule annonçait. Au pas suivant, la bosse vaut $1$ et $\tfrac32$ aux deux bouts de l'arête en pente : $\Delta P = -\tfrac12\times\tfrac12\times 1\times\tfrac32 = -\tfrac38$, et l'élan tombe à $\tfrac{13}{8}$.

![La bosse du chapitre III rencontre une marche de potentiel (en orange). Elle se déforme, et son élan $P$ varie à chaque pas, exactement comme le théorème le prescrit. Son énergie, elle, reste égale à $\tfrac52$.](../figures/marche.png)

Une précaution, avant d'aller plus loin. Ce petit calcul est exact, mais on ne peut pas le prolonger longtemps *dans ce monde-là*. Le terme $V$ s'ajoute à la rugosité dans le rappel, et le seuil du chapitre IV devient $c^2\lambda_{\max} + V_{\max} \le 4$. Or le monde $c = 1$ était déjà sur la crête ($c^2\lambda_{\max} = 4$) : le moindre potentiel positif le fait basculer, et sur la marche le zigzag finit par s'emballer. C'est pourquoi toutes les expériences longues de ce chapitre se font dans un monde plus lent ($c = 0{,}7$), qui garde de la marge pour loger un potentiel.

La force n'est donc pas une flèche attachée à l'objet : c'est une somme, sur tout l'univers, de *pente $\times$ présence*. Un objet n'est freiné que par les pentes qu'il occupe. (Les physiciens reconnaîtront le théorème d'**Ehrenfest** : la variation de l'élan est égale à la pente du potentiel, moyennée là où se trouve l'objet. Il est ici exact, et discret.)

Deux cas limites calibrent l'intuition.

**Un potentiel localisé** — une bosse de $V$ quelque part. L'objet ne sent rien tant qu'il n'y est pas, perd de l'élan dans la montée, en regagne dans la descente. Un mur, une barrière, un puits : tout le vocabulaire de la mécanique vient d'apparaître dans une somme.

**Un potentiel uniforme** — le même $V_0$ partout. Toutes les différences $V_{n+1} - V_n$ sont nulles : $\Delta P = 0$. Un potentiel plat, si haut soit-il, n'exerce *aucune force* ; seules les **différences** de potentiel poussent, jamais sa valeur absolue. On serait tenté d'en conclure qu'un potentiel uniforme ne fait rien du tout. Ce serait une erreur, et le §4 la corrigera de façon spectaculaire.

## 3. Et l'énergie ? La grille de Noether à l'épreuve

Le chapitre VII s'était conclu sur un tableau : *indifférence à la date* $\to$ énergie ; *indifférence au lieu* $\to$ élan. Notre potentiel est figé dans le temps mais varie d'un lieu à l'autre : le tableau **prédit** donc que $P$ meurt (c'est fait) mais que $E$ survit. Vérifions.

Refaisons le calcul du chapitre IV. La variation du terme de mouvement fait apparaître, grâce à la règle, $u_+ - 2u + u_- = -(c^2L + V)\,u$ au lieu de $-c^2Lu$. C'est le seul changement : partout où figurait $c^2L$, il y a maintenant $c^2L + V$. Or la suite de la preuve n'utilisait qu'une seule propriété de cet opérateur — sa **symétrie** — et $V$, qui multiplie chaque nœud par un nombre, est aussi symétrique qu'on peut l'être. Le calcul se rejoue donc mot pour mot :

> **Théorème.** Avec un potentiel $V$ indépendant du temps, la quantité
> $$E_V(t) = \tfrac12\,\|u(t) - u(t{-}1)\|^2 + \tfrac12\, u(t)^\top\bigl(c^2 L + V\bigr)\, u(t{-}1)$$
> est exactement conservée.

Le terme nouveau, $\tfrac12\sum_n V_n\,u_n(t)\,u_n(t{-}1)$, est l'énergie emmagasinée dans les ressorts.

> **À la main.** Sur la marche, à l'instant $0$ : l'énergie sans potentiel vaut $\tfrac52$ (chapitre IV), et le terme nouveau vaut $\tfrac12 \times V_1 \times u_1(0)\,u_1(-1) = \tfrac12\times\tfrac12\times 1\times 0 = 0$. Total $\tfrac52$. À l'instant $1$ : terme de mouvement $\tfrac12\bigl[(-1)^2 + (-1)^2 + (\tfrac12)^2 + 1^2\bigr] = \tfrac{13}{8}$ ; rugosité croisée $\tfrac12 \times 1 = \tfrac12$ ; ressorts $\tfrac12\times\tfrac12\times\tfrac32\times 1 = \tfrac38$. Total : $\tfrac{13}{8} + \tfrac48 + \tfrac38 = \tfrac52$. ✓

> **Expérience.** Un champ tiré au hasard, sur un anneau de $40$ nœuds dont le potentiel est lui aussi tiré au hasard, suivi pendant $300$ pas. L'énergie $E_V$ ne varie pas (écart inférieur à $10^{-13}$), tandis que l'élan change à chaque pas — et chaque variation coïncide avec la formule du §2 à $10^{-14}$ près.

La grille de Noether n'est plus une grille de lecture : c'est un instrument de *prédiction*, et il vient de réussir son premier test. Corollaire physique : un objet qui grimpe une pente perd de l'élan mais pas d'énergie — il convertit du mouvement en tension de ressorts, intégralement récupérable à la descente.

## 4. Le cadeau inattendu : un potentiel uniforme fabrique de la masse

Revenons au cas « sans force » : $V_n = V_0$ partout. L'élan est intact, soit. Mais regardons ce que devient le mouvement le plus simple de tous — l'univers entier oscillant d'un bloc.

> **À la main.** Prenons un champ uniforme, $u_n(t) = a(t)$ pour tout $n$. Le Laplacien ne voit rien ($L\mathbf 1 = 0$), et la règle se réduit à
> $$a(t+1) = (2 - V_0)\,a(t) - a(t-1).$$
> Sans potentiel, c'est $a(t+1) = 2a(t) - a(t-1)$ : un champ plat au repos reste au repos, pour toujours. Avec $V_0 = 1$, en partant du repos : $1, 1, 0, -1, -1, 0, 1, 1, \dots$ Le champ uniforme **oscille**, avec une période de six pas. Tous les ressorts battent ensemble.

Voilà quelque chose de neuf : une excitation qui n'a aucune ondulation, qui ne va nulle part, et qui pourtant vibre. Pour voir ce que cela change aux objets qui voyagent, refaisons la relation de dispersion du chapitre VI avec le terme en plus. Pour l'onde $\cos(kn - \omega t)$, la règle exige $2\cos\omega = 2 - c^2\lambda(k) - V_0$, soit
$$
\cos\omega \;=\; 1 - \frac{V_0}{2} - c^2\bigl(1 - \cos k\bigr).
$$
Aux grandes longueurs d'onde et aux basses fréquences, $1 - \cos x \approx x^2/2$ des deux côtés, et il reste
$$
\boxed{\;\omega^2 \;\approx\; V_0 + c^2 k^2.\;}
$$

![La relation de dispersion sans potentiel (bleu) et avec un potentiel uniforme (orange), pour $c = 0{,}7$. Le potentiel soulève le bas de la courbe : il existe une fréquence plancher. À droite, la conséquence sur la vitesse des objets.](../figures/gap.png)

Comparons les deux mondes. **Sans potentiel** : $\omega \approx c\,k$, la courbe part de zéro en ligne droite, toutes les grandes ondes filent à la vitesse $c$ — *aucun objet lisse ne peut être lent* (seules les ondulations presque aussi serrées que la maille traînent, chapitre VI). **Avec $V_0$** : la courbe part de $\omega(0) = \sqrt{V_0} > 0$, une fréquence plancher, et s'y raccorde à l'horizontale. Or la vitesse d'un objet, c'est la pente de cette courbe. Le calcul du chapitre VII reste valable tel quel (on dérive $\cos\omega$ par rapport à $k$, le terme $V_0$ ne dépend pas de $k$) :
$$
v_g \;=\; \frac{c^2 \sin k}{\sin\omega} \;\approx\; \frac{c^2 k}{\sqrt{V_0 + c^2k^2}} \;\xrightarrow[k \to 0]{}\; 0.
$$
Nos objets peuvent enfin **ralentir jusqu'à l'arrêt**. Un paquet de grand $k$ file presque à $c$ ; un paquet de petit $k$ se traîne ; à la limite $k \to 0$, l'objet *reste sur place en vibrant à une fréquence voisine de $\sqrt{V_0}$* (exactement $2\arcsin(\sqrt{V_0}/2)$ : pour $V_0 = 1$, c'est $\pi/3$, la période $6$ du calcul à la main ; pour les petits $V_0$ de nos expériences, la différence est invisible) — c'est l'oscillation d'un bloc que nous venons de calculer à la main. Une chose qui a de l'énergie sans avoir de mouvement.

> **Expérience.** Un paquet préparé autour de $k_0 = 0{,}9$, avec $c = 0{,}7$. Dans le monde sans potentiel, la formule donne $v_g = 0{,}662$ ; avec $V_0 = 0{,}3$, elle donne $0{,}514$. Mesurées sur $2\,000$ pas de simulation, les vitesses du centre du paquet sont $0{,}662$ et $0{,}513$.

Le lecteur physicien a reconnu la formule au premier regard. Dans la mécanique d'Einstein, l'énergie $\mathcal E$ et l'impulsion $p$ d'une particule de masse $m$ sont liées par $\mathcal E^2 = (mc^2)^2 + (pc)^2$. Notre relation $\omega^2 = V_0 + c^2k^2$ a exactement cette forme, avec la fréquence dans le rôle de l'énergie, le nombre d'onde dans celui de l'impulsion — le chapitre VII nous y avait préparés — et
$$
\sqrt{V_0} \quad\text{dans le rôle de}\quad mc^2 .
$$
**La masse, c'est la fréquence à laquelle un objet vibre quand il ne va nulle part.** Notre univers primitif ne contenait que des objets « de lumière », condamnés à filer à $c$ ; il a suffi d'un rappel uniforme — le même ressort sous chaque nœud, aucun lieu privilégié, aucune direction cassée — pour le peupler d'objets *lourds*, capables de repos. La masse n'est pas une quantité de matière : c'est un **loyer en fréquence**, payé partout pareil, qui soulève le bas de la relation de dispersion.

Et la relation $P = E\,v_g/c^2$ du chapitre VII ? Elle tient toujours, exactement : ni le calcul de $P$ ni celui de $E$ sur une onde ne sont modifiés, sinon que $\omega$ obéit à la nouvelle dispersion. En mécanique relativiste, cette relation s'écrit $p = \mathcal E v/c^2$ et vaut pour toute particule, massive ou non. Nous ne l'avons pas cherchée ; elle était là.

## 5. L'expérience : la chute libre

Nous avons une force, et nous avons des objets capables de lenteur. Faisons tomber quelque chose.

Prenons un monde massif ($V_0 = 0{,}1$, $c = 0{,}7$) et ajoutons-lui une **rampe** : à partir du nœud $300$, le potentiel monte régulièrement, de $g = 2\times10^{-4}$ par nœud — la version graphe d'un champ de pesanteur uniforme. Lançons un paquet d'ondes ($k_0 = 0{,}6$) vers le haut de la rampe. Avant de regarder la simulation, **prédisons** ce qui doit se passer.

**La prédiction.** Le potentiel ne dépend pas du temps : la fréquence $\omega$ du paquet est fixée une fois pour toutes au départ (chaque note d'un monde linéaire garde sa fréquence — c'est la conservation de l'énergie, note par note). Par ailleurs la rampe est très douce : sur la largeur du paquet, le potentiel est presque constant, et le paquet se croit dans un monde uniforme de potentiel $V(n)$. Il y obéit donc, localement, à $\omega^2 = V(n) + c^2k^2$. Comme $\omega$ est fixé et que $V(n)$ augmente, c'est $k$ qui doit diminuer : **en grimpant, l'ondulation s'allonge.** Et la vitesse suit :
$$
v^2 \;=\; \Bigl(\frac{c^2 k}{\omega}\Bigr)^2 \;=\; \frac{c^2\bigl(\omega^2 - V(n)\bigr)}{\omega^2} \qquad\Longrightarrow\qquad \tfrac12 v^2 \;+\; \frac{c^2}{2\omega^2}\,V(n) \;=\; \text{constante}.
$$
Regardons cette dernière égalité : c'est, trait pour trait, le bilan d'énergie d'une bille sur une pente — énergie cinétique plus énergie potentielle. Dérivons-la par rapport au temps (la position $n$ avance à la vitesse $v$) : $v\,\dot v + \tfrac{c^2}{2\omega^2}\,g\,v = 0$, d'où
$$
\boxed{\;\dot v \;=\; -\,\frac{c^2\,g}{2\,\omega^2}.\;}
$$
Une accélération **constante** : le mouvement uniformément décéléré de Galilée, parabole comprise.

> **À la main — les chiffres.** Au départ, la dispersion exacte donne $\omega = 0{,}527$ et $v_0 = 0{,}550$. L'accélération prédite vaut $-0{,}49 \times 2\times10^{-4} / (2\times 0{,}527^2) = -1{,}77\times10^{-4}$ nœud par pas². Le paquet doit donc s'arrêter au bout de $v_0/|\dot v| \approx 3\,100$ pas, après avoir parcouru $v_0^2/(2|\dot v|) \approx 858$ nœuds : sommet prévu au nœud $1\,158$.

> **Expérience.** Position du centre du paquet, relevée tous les mille pas :
>
> | $t$ | $0$ | $1\,000$ | $2\,000$ | $3\,000$ | $4\,000$ | $5\,000$ |
> |---|---|---|---|---|---|---|
> | simulation | $300$ | $768$ | $1\,060$ | $1\,159$ | $1\,076$ | $799$ |
> | parabole prédite | $300$ | $762$ | $1\,048$ | $1\,156$ | $1\,089$ | $845$ |
>
> Le paquet monte en ralentissant, culmine au nœud $1\,159$ (prévu : $1\,158$), puis **retombe**. L'accord se dégrade un peu à la descente : entre-temps le paquet s'est étalé, et il ne tient plus tout à fait dans l'approximation « rampe douce ».

![La chute libre d'un paquet d'ondes. À gauche, sa position (points) et la parabole calculée avant l'expérience (trait). À droite, le rapport $P/E$, c'est-à-dire sa vitesse divisée par $c^2$ : il décroît en ligne droite, s'annule au sommet, puis devient négatif.](../figures/chute.png)

Aucune trajectoire n'a été programmée, aucun vecteur accélération n'existe nulle part : il n'y a que des nœuds qui tirent sur leurs voisins, et un relief de raideurs. La pomme de Newton vient de tomber dans un monde qui ne sait pas ce qu'est la hauteur.

**Relisons le résultat à la manière de Newton.** Nous avons deux relations exactes : la force est la variation de l'élan (§2), et l'élan vaut $P = E\,v/c^2$ (chapitre VII). Comme $E$ est conservée, la première devient
$$
F \;=\; \frac{dP}{dt} \;=\; \frac{E}{c^2}\,\dot v .
$$
C'est $F = m\,\dot v$ — et le coefficient d'inertie, celui qui dit combien l'objet résiste à la force, n'est autre que $E/c^2$. **L'inertie d'un objet, c'est son énergie.** Nous n'avons jamais introduit de masse inerte : elle s'est lue toute seule, comme le rapport entre deux quantités conservées.

Une dernière remarque, qui aurait plu à Galilée. Doublons l'amplitude du paquet : sa présence sur chaque arête quadruple, donc la force quadruple ; mais son énergie quadruple aussi. L'accélération $c^2F/E$ ne change pas — elle ne dépend, d'après notre formule, que de $\omega$. *Un gros paquet et un petit paquet de même fréquence tombent ensemble.*

> **Le déclic.** La force n'est pas un ingrédient nouveau : c'est le *défaut de conservation* de l'élan, calculable exactement — la pente du potentiel, pondérée par la présence de l'objet. Tout le reste en découle sans rien ajouter : seules les différences de potentiel poussent ; un potentiel uniforme ne pousse pas mais donne une masse ; et l'inertie d'un objet est son énergie, parce que son élan est de l'énergie qui voyage.

## 6. Où nous en sommes

Nous avons cassé l'homogénéité de la façon la plus économe possible, et la moisson dépasse la mise : un potentiel, unique porte ouverte ; la deuxième loi de Newton comme *théorème* exact, vérifié à la main sur une marche ; l'énergie qui survit, comme la grille de Noether l'avait prédit ; la masse, lue comme fréquence de repos sur une courbe de dispersion soulevée ; et la chute libre, prédite au crayon avant d'être observée.

Notre mécanique est presque complète : inertie, énergie, élan, force, masse. Mais un mot, dans tout ce chapitre, a été employé avec une désinvolture croissante : « l'objet ». Nos objets sont des *paquets* — des accords d'ondes — et le chapitre VI nous a appris qu'ils s'étalent ; nous venons même de voir l'étalement brouiller la fin d'une expérience. Jusqu'où peut-on comprimer un paquet ? Peut-on fabriquer un objet *ponctuel* — toute la présence sur un seul nœud, et un élan bien défini ? Le lecteur se doute que non. Il est temps de transformer ce pressentiment en théorème — et de découvrir que l'impossibilité porte un nom célèbre.

> **Chapitre suivant — IX. Pourquoi les particules ne sont-elles pas des points ?**
> *Où un théorème sur les accords devient un principe d'incertitude.*

## À l'établi — Lancer la bosse contre un mur

*Matériel : papier quadrillé, deux couleurs, et un mur — une case où l'on écrit toujours zéro, quoi que dise la règle.*

![](../figures/etabli-mur-2.png){.vignette}

**Geste 1 — l'approche.** Monde $c = 1$, bosse $(1, 2, 1)$ lancée vers la droite : aujourd'hui (bleu) est un cran devant hier (orange). Tant qu'elle ne touche pas le mur, elle glisse d'une case par pas et son élan vaut $\tfrac52$.

![](../figures/etabli-mur-4.png){.vignette}

**Geste 2 — le contact.** À l'instant 4, il ne reste que $(1, 2)$ : la troisième valeur aurait dû tomber sur le mur, où l'on écrit $0$. L'élan est descendu à $2$.

![](../figures/etabli-mur-5.png){.vignette}

**Geste 3 — la feuille blanche.** Instant 5. Dernière case avant le mur : voisins $1 + 0$, moins hier $1$ : $0$. La précédente : $0 + 2 - 2 = 0$. Celle d'avant : $0 + 1 - 1 = 0$. **Il n'y a plus rien.** La bosse a disparu — mais regardez hier.

![](../figures/etabli-mur-6.png){.vignette}

**Geste 4 — la résurrection.** Instant 6. Dernière case : voisins $0 + 0$, moins hier $2$ : $-2$. La précédente : $-1$. La bosse ressort du mur, **retournée**, et repart vers la gauche.

![Le film entier, avec l'élan à chaque instant. Le mur est la paroi grise.](../figures/etabli-mur-histoire.png){width=80%}

**La facture.** L'élan est passé de $+\tfrac52$ à $-\tfrac52$ : le mur a infligé $-5$ à la bosse — et, en bonne logique, la bosse a infligé $+5$ au mur. L'énergie, elle, vaut $\tfrac52$ à l'arrivée comme au départ.

**Ce qu'on a vu.** Une force, c'est une variation d'élan, lisible case par case. Et l'instant 5 est peut-être l'image la plus instructive du livre : *l'état du monde n'est pas une photographie*. Une feuille blanche peut contenir une bosse entière — dans sa différence avec hier.

**À essayer.** Ajoutez un second mur, dix cases plus à gauche : la bosse fait la navette. Que vaut son élan, moyenné sur un aller-retour ? Et la poussée que reçoit chaque mur, moyennée de même ? (C'est ainsi qu'un gaz appuie sur les parois de sa boîte.)
