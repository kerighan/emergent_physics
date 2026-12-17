# Chapitre IX — Pourquoi les particules ne sont-elles pas des points ?

> **Question.** Peut-on fabriquer un objet parfaitement localisé — toute la présence sur un nœud — qui possède en même temps un élan bien défini ?

Nous parlons d'« objets » depuis six chapitres, et nous savons ce qu'ils sont : des accords d'ondes, qui voyagent à la vitesse de groupe et finissent par s'étaler. Il est temps de regarder l'accord lui-même. Combien de notes faut-il pour fabriquer une bosse étroite ? Peut-on en utiliser très peu ? La réponse est un compromis d'une rigidité surprenante — et elle porte, en physique, l'un des noms les plus célèbres du XXᵉ siècle.

## 1. Les deux fiches d'identité d'un objet

Depuis le chapitre VI, tout objet a deux descriptions équivalentes. Côté nœuds : son profil $u_n$, qui dit *où* il est. Côté ondes : son accord, la liste des poids $A_k$ des ondulations qui le composent, qui dit *de quoi* il est fait. Le théorème spectral garantit qu'on passe de l'une à l'autre sans rien perdre.

À chaque description, sa largeur. Côté nœuds, $\Delta n$ : l'étalement de l'intensité $u_n^2$ autour de son centre. Côté ondes, $\Delta k$ : l'étalement des nombres d'onde qui pèsent dans l'accord. (Pour fixer les idées, on prendra dans les deux cas l'écart-type : la racine de la moyenne des carrés des écarts au centre.)

Ces deux largeurs décrivent deux vertus. $\Delta n$ petit, c'est un objet *ponctuel* — une vraie particule, dirait l'intuition. $\Delta k$ petit, c'est un objet *d'élan net* : le chapitre VII a montré que $k$ fixe l'élan d'une onde, et le chapitre VI qu'il fixe sa vitesse ; un accord resserré autour d'un seul $k$ a une vitesse bien définie et ne s'effiloche presque pas. La question du chapitre devient : peut-on avoir les deux vertus à la fois ?

## 2. Les deux extrêmes, calculés

**L'objet d'élan parfait.** Prenons $\Delta k = 0$ : une seule onde, $u_n = \cos(k_0 n)$. Son élan est irréprochable. Sa localisation ? L'onde s'étend sur *tout* l'anneau, avec la même intensité partout. Un objet qui sait parfaitement où il va n'est **nulle part en particulier**.

**L'objet de position parfaite.** Prenons $\Delta n = 0$ : toute la présence sur le seul nœud $0$, c'est-à-dire le pic $\delta_0 = (1, 0, 0, \dots)$. Quel est son accord ?

> **À la main.** Sur l'anneau à $4$ nœuds, le catalogue contient quatre formes : le fond $(1,1,1,1)$, le cosinus $(1,0,-1,0)$, le sinus $(0,1,0,-1)$ et le zigzag $(1,-1,1,-1)$. Le poids de chacune se lit par projection (chapitre V) : $a = \varphi^\top\delta_0/\|\varphi\|^2$. Or $\varphi^\top\delta_0$ est simplement la valeur de la forme au nœud $0$ : elle vaut $1$ pour le fond, le cosinus et le zigzag, et $0$ pour le sinus. En divisant par les tailles ($4$, $2$, $4$) :
> $$\delta_0 = \tfrac14(1,1,1,1) + \tfrac12(1,0,-1,0) + \tfrac14(1,-1,1,-1).$$
> Vérification : au nœud $0$, $\tfrac14 + \tfrac12 + \tfrac14 = 1$ ; au nœud $1$, $\tfrac14 + 0 - \tfrac14 = 0$ ; au nœud $2$, $\tfrac14 - \tfrac12 + \tfrac14 = 0$. ✓

Lisons : le pic contient **toutes les ondulations du catalogue**, du fond uniforme au zigzag. Et l'argument est général : sur un anneau à $N$ nœuds, tous les cosinus valent $1$ au nœud $0$, donc le pic les recrute tous, à poids égal. $\Delta k$ est maximal. Un objet qui sait parfaitement où il est n'a **aucun élan défini** — il part dans tous les sens à la fois. Le chapitre IV nous l'avait d'ailleurs *montré* sans que nous sachions le lire : le pic au repos qui se brisait en ondes filant des deux côtés, c'était cette démocratie des $k$ en action.

Les extrêmes s'excluent. Reste à quantifier l'entre-deux.

## 3. Le compromis

Le mécanisme est entre nos mains depuis le chapitre VI : la formule des battements. Superposons deux ondes de nombres d'onde $k_0 \pm \tfrac{\delta}{2}$ :
$$
\cos\!\Bigl(\bigl(k_0 + \tfrac{\delta}{2}\bigr)n\Bigr) + \cos\!\Bigl(\bigl(k_0 - \tfrac{\delta}{2}\bigr)n\Bigr) = 2\,\cos\!\Bigl(\tfrac{\delta}{2}\,n\Bigr)\,\cos(k_0 n).
$$
L'enveloppe $\cos(\tfrac{\delta}{2}n)$ dit tout. Au centre ($n = 0$), les deux ondes sont *en phase* : elles s'ajoutent, la présence est forte. En s'éloignant, l'une prend de l'avance sur l'autre — de $\delta$ radians par nœud — et quand ce retard atteint un demi-tour, à la distance $n = \pi/\delta$, elles sont en opposition et s'annulent.

Voilà ce qu'est la localisation dans un monde d'ondes : **une conspiration d'interférences**, constructive ici, destructive ailleurs. Et le rayon de la zone constructive est fixé par l'écart entre les conspirateurs : il faut parcourir $\pi/\delta$ nœuds pour que deux ondes distantes de $\delta$ aient le temps de se désaccorder. *Pour confiner la présence sur une petite distance, il faut des ondes capables de se désaccorder vite — donc de nombres d'onde très différents.*

Deux ondes ne suffisent pas à faire un objet : l'enveloppe se rallume plus loin, périodiquement. Pour l'éteindre partout sauf au centre, il faut remplir l'intervalle de nombres d'onde par un accord continu, bien dosé. Mais le prix reste le même.

> **Expérience.** Trois objets en forme de cloche, de plus en plus larges, autour de $k_0 = 1$ ; pour chacun, on calcule l'accord et l'on mesure les deux écarts-types.
>
> | largeur de l'objet $\Delta n$ | largeur de l'accord $\Delta k$ | produit $\Delta n\cdot\Delta k$ |
> |---|---|---|
> | $2$ | $0{,}250$ | $0{,}50$ |
> | $6$ | $0{,}083$ | $0{,}50$ |
> | $18$ | $0{,}028$ | $0{,}50$ |
>
> Tripler la largeur de l'objet divise par trois celle de son accord. Le produit ne bouge pas.

![Trois objets (en haut) et leurs accords (en bas : poids de chaque nombre d'onde). Plus l'objet est étroit, plus il faut de notes pour le fabriquer.](../figures/position-elan.png)

Ce produit constant n'est pas un hasard de la forme en cloche : c'est un plancher.

> **Admis (inégalité de largeur).** Pour tout profil large devant la maille (assez étalé pour qu'on puisse oublier que $n$ saute d'entier en entier), les écarts-types de l'intensité $u_n^2$ et du poids $A_k^2$ vérifient
> $$\boxed{\;\Delta n \cdot \Delta k \;\ge\; \tfrac12 .\;}$$
> L'égalité n'est atteinte que par les profils en cloche (gaussiens) — c'est pour cela que nous les utilisons dans toutes nos expériences : ce sont les objets les mieux localisés possibles pour un accord donné.

La démonstration générale demande l'analyse de Fourier ; nous l'admettons. Mais son contenu est celui des battements : *la position s'achète en monnaie d'élan, à taux fixe.*

Une précision typiquement discrète mérite sa phrase. Le chapitre VII l'avait noté : $k$ vit sur un cercle, de longueur $2\pi$ ; l'accord ne peut pas être plus étalé que cela. À force de resserrer l'objet, on finit donc par épuiser le catalogue : le pic du §2, posé sur un seul nœud, emploie *toutes* les notes à parts égales. Arrivé là, l'inégalité ci-dessus ne s'applique plus (elle supposait un objet large devant la maille), mais sa morale tient toujours, sous une forme plus brutale : il n'y a plus rien à ajouter. Rien, dans notre univers, ne peut être plus fin qu'une maille — non par interdit décrété, mais parce qu'aucun accord ne sait fabriquer « plus fin ». Un monde discret porte sa propre limite de résolution.

## 4. La loi de mortalité des objets

Le compromis n'est pas une curiosité comptable : il gouverne la *durée de vie*. Rassemblons trois faits acquis.

1. Un objet de largeur $\Delta n_0$, s'il est aussi bien fait que possible, contient un éventail de nombres d'onde $\Delta k = 1/(2\,\Delta n_0)$ (§3).
2. Chaque nombre d'onde voyage à sa propre vitesse $v_g(k)$. Un éventail $\Delta k$ de nombres d'onde donne donc un éventail de **vitesses** $\Delta v = |\omega''(k_0)|\,\Delta k$, où $\omega''$ est la courbure de la relation de dispersion (chapitre VI, §5).
3. Des composantes dont les vitesses diffèrent de $\Delta v$ se séparent, au bout d'un temps $t$, d'une distance $\Delta v \cdot t$.

L'objet a donc deux raisons d'être large : sa largeur de naissance $\Delta n_0$, et la dispersion de ses composantes, $\Delta v\cdot t$. Ces deux étalements sont indépendants, et des étalements indépendants s'ajoutent par leurs carrés (comme les deux côtés d'un triangle rectangle) :
$$
\boxed{\;\Delta n(t)^2 \;=\; \Delta n_0^2 \;+\; \Bigl(\frac{\omega''(k_0)}{2\,\Delta n_0}\,t\Bigr)^2 .\;}
$$
Lisons-la. Aux temps courts, le second terme est négligeable : l'objet garde sa taille. Aux temps longs, il domine : l'objet grossit en proportion du temps, et *d'autant plus vite qu'il était petit au départ* — $\Delta n_0$ est au dénominateur. Le temps au bout duquel les deux termes sont égaux (la largeur a alors été multipliée par $\sqrt2$) marque la fin de la jeunesse :
$$
t^* \;=\; \frac{2\,\Delta n_0^2}{|\omega''(k_0)|} .
$$
Retenons la dépendance en carré : **deux fois plus localisé, quatre fois plus éphémère.**

> **À la main — la courbure.** En dérivant une seconde fois la relation $\sin\omega\cdot v_g = c^2\sin k$ du chapitre VII, on obtient $\omega'' = \bigl(c^2\cos k - v_g^2\cos\omega\bigr)/\sin\omega$. Pour $c = 0{,}7$ et $k_0 = 1$ : $\omega = 0{,}684$, $v_g = 0{,}652$, d'où $\omega'' = (0{,}49\times0{,}540 - 0{,}425\times0{,}775)/0{,}632 = -0{,}102$. Pour des objets de largeurs $5$, $10$ et $20$ nœuds, la formule prédit donc $t^* = 490$, $1\,950$ et $7\,800$ pas.

> **Expérience.** Ces trois paquets, lancés sur une longue chaîne, largeur mesurée tous les mille pas :
>
> | $t$ | $0$ | $1\,000$ | $2\,000$ | $3\,000$ | $4\,000$ |
> |---|---|---|---|---|---|
> | $\Delta n_0 = 5$ | $5{,}0$ | $12{,}0$ | $21{,}4$ | $31{,}4$ | $41{,}6$ |
> | $\Delta n_0 = 10$ | $10{,}0$ | $11{,}3$ | $14{,}3$ | $18{,}4$ | $22{,}8$ |
> | $\Delta n_0 = 20$ | $20{,}0$ | $20{,}2$ | $20{,}7$ | $21{,}4$ | $22{,}5$ |
>
> La formule donne, à $t = 4\,000$ : $41{,}3$, $22{,}8$ et $22{,}5$. Le plus petit paquet, parti quatre fois plus étroit que le plus gros, finit presque deux fois plus large.

![La mortalité des objets. Points : largeur mesurée ; courbes : la formule encadrée, sans aucun paramètre ajusté. Les étoiles marquent $t^*$, l'instant où la largeur a été multipliée par $\sqrt2$ (celle du plus gros paquet est hors du cadre, à $t = 7\,800$).](../figures/mortalite.png)

La formule dit aussi *où* vivre vieux : là où $\omega'' = 0$, sur les portions droites de la courbe de dispersion. Le monde $c = 1$, droit partout, offre l'immortalité ; partout ailleurs, chaque objet localisé porte sa date de péremption, inscrite dans sa largeur.

## 5. Le nom du théorème — et ce qu'il n'est pas

Écrivons notre plancher dans le langage du chapitre VII, où $k$ mesure l'élan : *l'étalement en position, multiplié par l'étalement en élan, ne peut pas descendre sous un certain seuil*. Le physicien la reconnaît instantanément. En mécanique quantique, l'impulsion d'une particule est $p = \hbar k$, et notre inégalité $\Delta n\cdot\Delta k \ge \tfrac12$ devient, multipliée par $\hbar$,
$$
\Delta x\,\Delta p \;\ge\; \frac{\hbar}{2} :
$$
l'**inégalité de Heisenberg**, au facteur $\tfrac12$ près — le plus célèbre des « mystères quantiques ».

Il faut ici une honnêteté complète, dans les deux sens.

**Ce que nous avons vraiment obtenu.** Le cœur mathématique de Heisenberg, intégralement — et il n'a *rien* de quantique. C'est un théorème sur les accords, vrai pour le son (une note très brève n'a pas de hauteur nette : demandez aux percussionnistes), vrai pour la houle, vrai pour notre champ. Aucun $\hbar$, aucune probabilité, aucun observateur : le compromis existe dès que « être quelque part » signifie « être une superposition d'ondes ». Dans un cours usuel, l'inégalité tombe du formalisme quantique et paraît magique ; ici on voit qu'elle était *déjà là*, dans la trigonométrie des battements.

**Ce qui manque encore, et que nous ne maquillerons pas.** En mécanique quantique, l'inégalité porte sur les statistiques de *mesures* faites sur une particule *unique*, détectée toujours entière en un seul point. C'est cette couche-là — l'interprétation probabiliste, le « clic » indivisible du détecteur — qui est authentiquement quantique, et notre univers n'en possède pour l'instant aucun équivalent : notre champ, quand il s'étale, s'étale vraiment. Heisenberg-le-théorème est classique ; Heisenberg-la-lecture est quantique. Savoir découper ainsi le mystère est exactement le service qu'un modèle jouet peut rendre.

> **Le déclic.** Une particule ponctuelle est une impossibilité *grammaticale* dans un monde d'ondes : « être en un point » se dit « recruter tous les élans à la fois ». Le compromis position–élan n'est ni une limite de nos instruments ni une étrangeté quantique — c'est le prix de fabrication de la localisation par interférence. Et il a un corollaire sans appel : plus un objet est localisé, plus il meurt vite, comme le carré de sa largeur.

## 6. Où nous en sommes

Nous avons répondu à la question du titre : la localisation et l'élan se paient l'un l'autre, à taux fixe ; les points parfaits n'existent pas (plancher : la maille) ; et tout objet localisé est mortel, avec une espérance de vie $t^* = 2\Delta n_0^2/|\omega''|$ que l'expérience confirme sans paramètre ajustable. Nous savons aussi ce que ce résultat a de profond, et ce qu'il n'a pas de quantique.

Mais ce chapitre laisse un goût d'inachevé, et il est temps de l'affronter. Toute notre mécanique — inertie, énergie, élan, force, masse — repose sur des objets qui *se désagrègent*. La matière qui nous entoure, elle, ne se désagrège pas : un électron d'il y a treize milliards d'années est toujours un électron, identique au premier jour. Notre modèle a donc un chaînon manquant, et le diagnostic est posé : dans une dynamique **linéaire**, les composantes d'un accord s'ignorent — chaque $k$ vit sa vie à sa vitesse, rien ne les tient ensemble. Pour qu'un objet tienne, il faudrait que ses composantes se *parlent*. Il faudrait — pour la première fois du livre — abandonner la linéarité. C'était notre hypothèse de parcimonie la plus ancienne, posée au chapitre I. Voyons ce qu'on gagne à la sacrifier.

> **Chapitre suivant — X. Comment fabriquer une vraie particule ?**
> *Où la non-linéarité recoud ce que la dispersion effiloche.*

## À l'établi — Empiler des notes jusqu'à obtenir un pic

*Matériel : huit nœuds en rond, et un seul nombre à retenir : $2\cos 45° \approx 1{,}41$.*

Nous allons fabriquer un objet de plus en plus étroit en empilant une à une les ondulations du catalogue, toutes à leur maximum sur le même nœud (celui de devant).

![](../figures/etabli-accord-1.png){.vignette}

**Geste 1 — une note.** Le fond seul : $1$ partout. Une seule note, donc un élan parfaitement défini ; et une présence égale partout, donc une position parfaitement inconnue.

![](../figures/etabli-accord-3.png){.vignette}

**Geste 2 — trois notes.** Ajoutez $2\cos(\pi n/4)$ : l'ondulation la plus lente, dans ses deux sens. Devant : $1 + 2 = 3$. Chez ses voisins : $1 + 1{,}41 = 2{,}41$. Deux crans plus loin : $1 + 0$. En face : $1 - 2 = -1$. Une large colline.

![](../figures/etabli-accord-57.png){.bande}

**Geste 3 — cinq, puis sept notes.** Ajoutez $2\cos(\pi n/2)$, puis $2\cos(3\pi n/4)$. Le sommet monte ($5$, puis $7$) ; les flancs s'effondrent (chez les voisins : $2{,}41$, puis $1$).

![](../figures/etabli-accord-8.png){.vignette}

**Geste 4 — tout le catalogue.** Ajoutez enfin le zigzag, $\pm1$ en alternance : partout sauf devant, il annule exactement ce qui restait. Résultat : $8$ sur un nœud, **zéro partout ailleurs**.

**Ce qu'on a vu.** Pour confiner l'objet sur un seul nœud, il a fallu dépenser *toutes* les notes. À chaque étape, la largeur de la colline et le nombre de notes varient en sens inverse : c'est le troc de l'inégalité $\Delta n\cdot\Delta k \ge \tfrac12$, fait à la main — jusqu'au cas extrême, où le catalogue est épuisé.

**À essayer.** Ne gardez que les trois notes les plus rapides. L'objet est-il localisé ? Où ?
