# Chapitre VI — Pourquoi les objets s'étalent-ils ?

> **Question.** Si aucun objet élémentaire ne voyage, d'où vient le mouvement — et pourquoi finit-il presque toujours par s'effilocher ?
>
> *Nous savons que le voyage est une conspiration de vibrations immobiles. Nous allons démasquer les conjurés, mesurer la vitesse de leur complot, et comprendre pourquoi il se défait.*

## 1. Le bon terrain d'enquête

Pour étudier le mouvement, il nous faut un univers où le mouvement a ses chances : un graphe où *tous les lieux se valent*, sans bords où buter. Le plus simple est l'**anneau** : $N$ nœuds en cercle, $0, 1, \dots, N-1$, chacun relié à ses deux voisins, le dernier rebouclé sur le premier. C'est la chaîne du chapitre III, débarrassée de ses extrémités — l'incarnation parfaite de notre axiome d'homogénéité : décaler tout le monde d'un cran est une opération que le graphe ne remarque même pas.

Dressons le catalogue des formes élémentaires de cet instrument. Au chapitre V, il fallait diagonaliser une matrice ; ici, nous allons les *construire*, nœud après nœud, sans rien deviner.

**Une forme élémentaire se fabrique de proche en proche.** Être une forme élémentaire, c'est vérifier $L\varphi = \lambda\varphi$. Écrivons ce que cela dit au nœud $n$ de l'anneau :
$$
2\varphi_n - \varphi_{n-1} - \varphi_{n+1} = \lambda\,\varphi_n
\qquad\text{c'est-à-dire}\qquad
\varphi_{n+1} = (2 - \lambda)\,\varphi_n - \varphi_{n-1} .
$$
Lisons la seconde écriture : *si je connais la forme en deux nœuds voisins, je la connais au suivant*. Donc partout. Une forme élémentaire n'est pas un objet qu'on contemple d'un bloc : c'est une suite qu'on déroule le long de l'anneau, avec deux valeurs de départ libres.

> **À la main.** Prenons $\lambda = 1$ : la consigne devient $\varphi_{n+1} = \varphi_n - \varphi_{n-1}$, *chaque valeur est la précédente moins celle d'avant*. Partons de $1, 1$ et déroulons : $1,\ 1,\ 0,\ -1,\ -1,\ 0,\ 1,\ 1,\ \dots$ Au bout de six crans, la suite retombe sur ses deux valeurs de départ, donc elle recommence à l'identique : c'est une ondulation, qui revient tous les $6$ crans. Avec $\lambda = 2$, la consigne est $\varphi_{n+1} = -\varphi_{n-1}$ : $1,\ 1,\ -1,\ -1,\ 1,\ 1, \dots$, une ondulation qui revient tous les $4$ crans. Avec $\lambda = 3$ : $1,\ 1,\ -2,\ 1,\ 1,\ -2, \dots$, tous les $3$ crans. Plus $\lambda$ est grand, plus l'ondulation est serrée.

![Trois formes élémentaires, déroulées nœud après nœud à partir de deux valeurs de départ (en orange). La courbe pâle est le cosinus qui passe par tous les points.](../figures/formes-anneau.png)

**Pourquoi des cosinus.** Cette consigne, nous l'avons déjà rencontrée — au chapitre V, mais *dans le temps* : l'amplitude d'une forme obéissait à $a(t+1) = (2 - c^2\lambda)\,a(t) - a(t-1)$, et nous avions trouvé ses solutions, $\cos(\omega t + \phi)$ avec $2\cos\omega = 2 - c^2\lambda$. La même équation a les mêmes solutions ; il suffit de remplacer le temps $t$ par la position $n$ :
$$
\varphi_n = A\cos(kn - \phi), \qquad\text{avec}\qquad 2\cos k = 2 - \lambda .
$$
Une forme élémentaire de l'anneau est une **ondulation régulière**. (Le lecteur peut vérifier sur les trois exemples : $\lambda = 1$ donne $\cos k = \tfrac12$, soit $k = \pi/3$, un sixième de tour ; $\lambda = 2$ donne $k = \pi/2$ ; $\lambda = 3$ donne $k = 2\pi/3$.) Le nombre $k$ s'appelle le **nombre d'onde**. Il a une lecture très concrète : c'est *l'angle dont l'ondulation tourne quand on avance d'un cran*. Petit $k$ : l'ondulation tourne peu d'un nœud au suivant, elle est ample et lisse, et il faut $2\pi/k$ crans pour qu'elle revienne. Grand $k$ : elle est serrée. Et la relation entre $k$ et la rugosité se réécrit
$$
\lambda(k) \;=\; 2 - 2\cos k \;=\; 4\sin^2\!\frac{k}{2} .
$$

**Deux valeurs de départ, donc deux formes par rugosité.** La suite avait *deux* valeurs de départ libres. Pour une même rugosité $\lambda$, il y a donc deux formes indépendantes, et toutes les autres en sont des mélanges. On peut choisir
$$
\varphi_n = \cos(kn) \qquad\text{et}\qquad \psi_n = \sin(kn) :
$$
la même ondulation, décalée d'un quart de sa longueur. C'est une remarque lourde de conséquences : **les notes de l'anneau viennent par paires**. Le cosinus et le sinus ont *exactement* la même rugosité, donc — chapitre V — vibrent *exactement* à la même fréquence.

**Se refermer sur l'anneau.** Reste une contrainte : après $N$ crans on est revenu au point de départ, et la forme doit retomber sur elle-même. Il faut donc que l'ondulation ait fait un nombre entier de tours : $kN = 2\pi m$, avec $m$ entier. L'anneau n'accepte que les nombres d'onde $k = 2\pi m/N$ : zéro tour (le fond uniforme), un tour, deux tours… jusqu'à l'ondulation la plus serrée possible, un demi-tour par cran, $+,-,+,-$ : le **zigzag**. En comptant le fond, les paires et le zigzag, on trouve bien $N$ formes, comme l'exige le théorème spectral.

![Trois formes élémentaires d'un anneau de douze nœuds (les valeurs négatives, en rouge, pendent sous la table). De gauche à droite, l'ondulation tourne de plus en plus vite d'un nœud au suivant.](../figures/ondes-anneau.png)

Deux formes immobiles, parfaitement jumelles, qui chantent la même note. Voilà nos conjurés.

## 2. La conspiration, démasquée

Faisons-les chanter ensemble, mais pas *en phase* : décalons leurs horloges d'un quart de période. Le cosinus démarre à son maximum et respire en $\cos(\omega t)$ ; le sinus démarre éteint et respire en $\sin(\omega t)$. La superposition (licite : la dynamique est linéaire) s'écrit
$$
u_n(t) \;=\; \cos(\omega t)\cos(kn) \;+\; \sin(\omega t)\sin(kn) \;=\; \cos\bigl(kn - \omega t\bigr).
$$
Lisons le membre de droite. À l'instant $t$, c'est l'ondulation $\cos(kn)$ dont on a retranché $\omega t$ à l'angle : pour retrouver la même valeur, il faut aller la chercher $\omega t/k$ crans plus loin. Le motif entier **glisse**, de $\omega/k$ nœuds par pas. C'est une **onde progressive**.

Suivons le relais pas à pas, en regardant où se trouve la crête.

- À $t = 0$, seul le cosinus existe. Sa crête est au nœud $0$.
- Un quart de période plus tard, le cosinus est éteint et seul le sinus existe. Sa crête à lui est un quart de longueur d'onde plus loin.
- Encore un quart de période : le sinus s'éteint, le cosinus est revenu, mais *à l'envers*. Son creux est en $0$, sa crête une demi-longueur d'onde plus loin.

Aucun des deux conjurés ne bouge ; chacun respire sur place. Mais ils se passent le témoin, et chaque passage reporte la crête un quart de longueur d'onde plus loin. Le mouvement est un *relais*.

![Le relais. Le mode cosinus (en bleu) et le mode sinus (en vert) respirent sur place, en quadrature : quand l'un est à son maximum, l'autre est éteint. Leur somme (en orange) est une ondulation dont les crêtes (triangles noirs) avancent d'un quart de longueur d'onde à chaque quart de période.](../figures/relais.png)

Le paradoxe du chapitre V est résolu, et la résolution est plus fine qu'espéré : le voyage n'exige pas une conspiration de tout le catalogue, mais seulement la complicité de **deux** formes — à condition qu'elles vibrent à la même fréquence. Et cette égalité n'est pas un hasard : elle est le cadeau de la symétrie de l'anneau. Sur un graphe sans symétrie, les fréquences sont toutes différentes, aucun relais parfait n'est possible — première indication que **le mouvement est un privilège des univers réguliers**. Nous y reviendrons.

**Et le sens du voyage ?** Il est caché dans le décalage des horloges. Si le sinus démarre avec le signe opposé, on obtient $\cos(kn + \omega t)$ : le même motif, qui glisse vers la gauche. Dans le langage du chapitre III, cela se lit sur les deux photographies de l'état : la photo d'aujourd'hui est $\cos(kn)$ dans les deux cas ; c'est la photo d'*hier*, $\cos(kn + \omega)$ ou $\cos(kn - \omega)$, le même motif décalé d'un côté ou de l'autre, qui dit de quel côté on va. Lancer une onde, c'est choisir son hier.

### Fabriquons un objet, et regardons-le partir

Une onde infinie qui glisse, c'est bien ; mais le lecteur est en droit d'exiger davantage : *peut-on fabriquer une bosse — une bosse de son choix — et la voir se déplacer ?* Répondons d'abord à la question de principe, puis faisons-le sur un exemple complet.

**Quelle liberté a-t-on sur la forme ?** Totale. C'est le théorème spectral du chapitre V qui la garantit : les ondulations $\cos(kn)$, $\sin(kn)$ forment une *base* — **tout** profil sur l'anneau, bosse pointue, plateau, deux bosses disjointes, vos initiales en morse, s'écrit d'une seule manière comme accord $u_n = \sum_k A_k \cos(kn - \phi_k)$. Ce que l'on ne choisit **pas**, en revanche, c'est le destin : une fois la forme posée, chaque composante reçoit d'office la fréquence $\omega(k)$ de sa rugosité. La forme est libre ; son avenir ne l'est pas.

**La recette du mouvement.** Pour animer le profil, on lance chaque composante comme onde progressive, toutes dans le même sens :
$$
u_n(t) \;=\; \sum_k A_k \cos\bigl(kn - \omega(k)\,t - \phi_k\bigr).
$$
À $t = 0$, c'est exactement votre profil ; ensuite, chaque onde glisse à sa vitesse $\omega(k)/k$, et leur somme *est* l'objet en voyage.

**L'exemple complet, vérifiable à la main.** Prenons le plus petit anneau intéressant : $N = 4$ nœuds, $c = 1$, et le profil $u(0) = (2, 1, 0, 1)$ — une bosse posée sur le nœud $0$. Sa décomposition tient en deux termes : la moyenne vaut $1$, et le reste $(1, 0, -1, 0)$ est *exactement* l'ondulation $\cos(kn)$ pour $k = \tfrac{\pi}{2}$, un quart de tour par cran. Donc
$$
u_n(0) = 1 + \cos\!\Bigl(\frac{\pi}{2}n\Bigr) : \qquad \text{un accord de deux notes seulement.}
$$
Animons. Le fond ($k=0$, rugosité nulle) ne bouge pas. L'ondulation a pour rugosité $\lambda = 2$, donc pour fréquence $2\cos\omega = 2 - 2 = 0$, soit $\omega = \tfrac{\pi}{2}$ : elle glisse de $\omega/k = 1$ nœud par pas.
$$
u_n(t) = 1 + \cos\!\Bigl(\frac{\pi}{2}(n - t)\Bigr).
$$

![La bosse est un accord de deux notes. En haut, à $t = 0$ : le fond plus l'ondulation. En bas, un pas plus tard : le fond n'a pas bougé, l'ondulation a glissé d'un cran — et la bosse avec elle.](../figures/accord-bosse.png)

La prédiction : $(2,1,0,1) \to (1,2,1,0) \to (0,1,2,1) \to \dots$ — la bosse fait le tour de l'anneau, un nœud par pas. Contre-vérifions avec la dynamique elle-même, sans aucune onde : la règle du chapitre III, $u_n(t{+}1) = u_{n-1}(t) + u_{n+1}(t) - u_n(t{-}1)$, avec pour hier le même profil un cran en arrière, $u(-1) = (1, 0, 1, 2)$.

![Le même pas, vu des nœuds. Chaque nœud additionne ses deux voisins d'aujourd'hui et retranche son propre hier (les voisins se lisent en faisant le tour de l'anneau).](../figures/fabrique-anneau.png)

Nœud par nœud : $u_0(1) = 1 + 1 - 1 = 1$ ; $u_1(1) = 2 + 0 - 0 = 2$ ; $u_2(1) = 1 + 1 - 1 = 1$ ; $u_3(1) = 0 + 2 - 2 = 0$. Résultat : $(1, 2, 1, 0)$. **Les deux calculs coïncident exactement.** Ce sont deux descriptions du même événement : côté nœuds, un relais de voisin à voisin orchestré par la mémoire ; côté ondes, deux notes dont l'une glisse. La bosse n'est pas *faite* d'ondes comme un mur est fait de briques — elle *est* un accord, et son mouvement *est* le glissement coordonné de ses composantes.

(Au passage, ce petit exemple montre aussi pourquoi la rigidité est ici parfaite : avec une seule ondulation mobile, il n'y a personne avec qui être en désaccord de vitesse. Le premier vrai test de la cohésion viendra avec des accords plus riches — c'est tout l'objet de la suite du chapitre.)

## 3. La carte d'identité de l'univers

Rassemblons les deux relations que nous tenons. Le chapitre V donne la fréquence d'une forme à partir de sa rugosité, $\sin^2(\omega/2) = c^2\lambda/4$ ; ce chapitre donne la rugosité d'une ondulation, $\lambda = 4\sin^2(k/2)$. En les enchaînant :
$$
\boxed{\;\sin\frac{\omega}{2} \;=\; c\,\sin\frac{k}{2}\;}
$$
À chaque nombre d'onde $k$, une fréquence $\omega(k)$ ; à chaque ondulation, sa note. Cette relation s'appelle la **relation de dispersion**, et le nom est un programme.

**Lisons-la avec les mains.** Tout se joue dans la rugosité $\lambda(k)$, c'est-à-dire dans la force avec laquelle les voisins rappellent chaque nœud.

- *Pour une ondulation lisse* ($k$ petit), $\sin(k/2) \approx k/2$, donc $\lambda \approx k^2$ : la rugosité est le carré du nombre d'onde. C'est la courbure d'un cosinus, ni plus ni moins (dériver deux fois $\cos(kx)$ fait sortir $k^2$). La relation devient $\omega \approx c\,k$ : la fréquence est proportionnelle au nombre d'onde, et la vitesse de glissement $\omega/k$ vaut $c$ pour *toutes* les ondulations lisses. Voilà enfin ce qu'est $c$ : la vitesse des grandes ondes.
- *Pour une ondulation serrée*, la rugosité ne suit plus. Deux voisins ne peuvent pas être plus opposés qu'opposés : le zigzag $+,-,+,-$ est le pire qu'un réseau puisse faire, et sa rugosité plafonne à $4$, là où $k^2$ continuerait de grimper. Un rappel qui plafonne, c'est une fréquence qui plafonne : $\omega$ croît *moins vite* que $c\,k$, et les ondulations serrées glissent moins vite que les lisses.

![Pourquoi les ondulations serrées traînent. Tant que l'ondulation est lisse, sa rugosité vaut $k^2$ ; quand elle approche de la maille, la rugosité plafonne : deux voisins ne peuvent pas faire pire que s'opposer.](../figures/rappel-sature.png){width=72%}

La vitesse $\omega/k$ **dépend donc de $k$**. Notre univers est comme un milieu où chaque couleur voyage à sa propre vitesse — un prisme.

![La carte d'identité de la chaîne, pour trois valeurs de $c$. À gauche, la relation de dispersion ; à droite, sa pente, dont le §4 va montrer qu'elle est la vitesse des objets. Pour $c = 1$ la courbe est une droite.](../figures/dispersion.png)

Le lecteur voit peut-être déjà la catastrophe se profiler. Mais avant de la déclencher, réglons une vieille affaire.

**Le miracle du chapitre III, enfin élucidé.** Posons $c = 1$ dans la relation : $\sin(\omega/2) = \sin(k/2)$, donc $\omega = k$ **exactement, pour tout $k$**. Toutes les ondes, lisses ou serrées, voyagent à la même vitesse $\omega/k = 1$ : une arête par pas. Or n'importe quel profil — notre bosse $(1,2,1)$ comme un autre — est un accord d'ondes de différents $k$ ; si toutes ses composantes avancent du même pas, l'accord se translate *en bloc*, éternellement intact. Voilà le miracle : à $c = 1$ sur la chaîne, le temps est réglé pile de façon à compenser le plafonnement de la rugosité, la relation de dispersion est une droite parfaite, et un monde à dispersion droite ne disperse rien. Notons la coïncidence qui n'en est pas une : $c = 1$ est aussi, sur ce graphe, la valeur *limite* de stabilité du chapitre IV, et la vitesse du cône causal — une arête par pas. Le monde rigide du chapitre III est un monde qui roule exactement à la vitesse maximale que sa causalité autorise, sans une once de marge. Un cran plus vite, il explose ; un cran moins vite… voyons.

## 4. La vitesse d'un objet

Un objet localisé n'est pas une onde infinie : c'est un **paquet** — un accord d'ondes dont les $k$ se concentrent autour d'une valeur $k_0$. À quelle vitesse voyage-t-il ? La réponse naïve, « à la vitesse $\omega_0/k_0$ de ses ondes », est fausse, et comprendre pourquoi est le cœur du chapitre.

### Le cas d'école : deux ondes

Superposons *deux* ondes de nombres d'onde voisins, $k_0 \pm \tfrac{\delta}{2}$, de fréquences $\omega_0 \pm \tfrac{\varepsilon}{2}$. La formule somme-produit fait le travail :
$$
\begin{aligned}
&\cos\bigl((k_0{+}\tfrac{\delta}{2})n - (\omega_0{+}\tfrac{\varepsilon}{2})t\bigr) + \cos\bigl((k_0{-}\tfrac{\delta}{2})n - (\omega_0{-}\tfrac{\varepsilon}{2})t\bigr)\\
&\qquad=\; 2\,\underbrace{\cos\!\Bigl(\frac{\delta n - \varepsilon t}{2}\Bigr)}_{\text{enveloppe lente}}\;\underbrace{\cos\bigl(k_0 n - \omega_0 t\bigr)}_{\text{porteuse rapide}} .
\end{aligned}
$$
![Deux ondulations de nombres d'onde voisins, et leur somme. Là où elles sont en phase, elles s'ajoutent ; là où elles sont en opposition, elles s'annulent. L'enveloppe (tirets) découpe la somme en paquets.](../figures/battements.png)

D'où viennent les paquets ? Les deux ondulations n'ont pas tout à fait la même longueur d'onde. Là où leurs crêtes coïncident, elles s'ajoutent ; un peu plus loin, l'une a pris une demi-longueur d'avance sur l'autre, et elles s'annulent ; plus loin encore, elles se retrouvent. Un paquet, c'est *un endroit où les ondes sont d'accord*.

Et maintenant le point décisif : **cet endroit se déplace, et pas à la vitesse des ondes.** Chaque onde glisse à sa propre vitesse ; le lieu où elles sont d'accord est celui où leurs angles coïncident, et la formule dit qu'il se trouve là où $\delta n - \varepsilon t$ est nul : il avance de $\varepsilon/\delta$ nœuds par pas. La porteuse — les vaguelettes fines — file à la vitesse $\omega_0/k_0$. L'**enveloppe** — le paquet visible, l'objet — glisse à la vitesse $\varepsilon/\delta$, le rapport des *écarts*. Deux mouvements cohabitent, et ils sont indépendants.

![Les mêmes deux ondes à soixante pas d'intervalle ($c = 0{,}7$, $k_0 = 1{,}5$). Le paquet (triangle noir) a avancé de $35$ nœuds ; la crête qui était à son sommet (triangle orange) en a parcouru $40$ : les vaguelettes traversent le paquet de l'arrière vers l'avant.](../figures/glissement.png)

### D'un duo à un vrai paquet

Deux ondes font une file infinie de paquets ; un objet, lui, est *un seul* paquet, donc un accord de beaucoup d'ondes voisines. L'argument survit, et il tient en une ligne de Taylor. Écrivons chaque nombre d'onde de l'accord $k = k_0 + \kappa$, avec $\kappa$ petit. Sa fréquence est, au premier ordre, $\omega(k) \approx \omega_0 + \omega'(k_0)\,\kappa$. L'angle de cette composante vaut donc
$$
kn - \omega(k)\,t \;\approx\; \underbrace{(k_0 n - \omega_0 t)}_{\text{le même pour toutes}} \;+\; \kappa\,\underbrace{\bigl(n - \omega'(k_0)\,t\bigr)}_{\text{la seule chose qui les distingue}} .
$$
Regardons bien cette ligne. Toutes les composantes partagent le premier morceau : c'est la porteuse. Elles ne diffèrent que par le second, et dans ce second morceau, la position et le temps n'apparaissent que *ensemble*, dans la combinaison $n - \omega'(k_0)\,t$. Or c'est la façon dont les composantes s'accordent ou se contrarient qui dessine l'enveloppe. Donc l'enveloppe à l'instant $t$ est l'enveloppe du départ, lue en $n - \omega'(k_0)\,t$ : **le même dessin, déplacé en bloc de $\omega'(k_0)\,t$ nœuds.** La vitesse de l'objet est la *pente de la relation de dispersion* au point $k_0$ :
$$
\boxed{\;v_g \;=\; \frac{d\omega}{dk}\Big|_{k_0} \;=\; c\,\frac{\cos(k_0/2)}{\cos(\omega_0/2)}\;}
$$
On l'appelle la **vitesse de groupe**, et c'est elle, la vraie vitesse des choses. (La formule close s'obtient en dérivant les deux membres de $\sin(\omega/2) = c\sin(k/2)$ par rapport à $k$ : il vient $\tfrac12\cos(\omega/2)\,\tfrac{d\omega}{dk} = \tfrac{c}{2}\cos(k/2)$.)

![Deux vitesses lues sur la même courbe. La pente de la corde tirée depuis l'origine est la vitesse des vaguelettes ; la pente de la tangente est celle du paquet. Là où la courbe se couche, le paquet est nettement plus lent que les ondes qui le composent.](../figures/corde-tangente.png){width=86%}

> **À la main.** Pour $c = 0{,}7$ et $k_0 = 1$ : $\sin(\omega_0/2) = 0{,}7 \times \sin(0{,}5) = 0{,}7 \times 0{,}479 = 0{,}336$, d'où $\omega_0/2 = 0{,}342$ et $\cos(\omega_0/2) = 0{,}942$. Alors $v_g = 0{,}7 \times \cos(0{,}5)/0{,}942 = 0{,}7 \times 0{,}878 / 0{,}942 = 0{,}652$. La vitesse de phase, elle, vaut $\omega_0/k_0 = 0{,}684$ : les vaguelettes vont un peu plus vite que le paquet qui les contient.

> **Expérience.** Un paquet en forme de cloche (écart-type $5$ nœuds, soit une vingtaine de nœuds de bout en bout) est préparé autour de $k_0 = 1$ sur une longue chaîne, avec $c = 0{,}7$. En $2\,000$ pas, son centre avance de $1\,303$ nœuds : $0{,}651$ nœud par pas, pour $0{,}652$ prévu.

La courbe $\omega(k)$ mérite alors son titre de **carte d'identité cinématique de l'univers** : une seule courbe, lisible d'un regard, contient *toutes* les vitesses possibles. Sa pente à l'origine est la vitesse des grandes ondes ($v_g \to c$). Sa pente ne dépasse jamais $1$ — petit calcul : $v_g^2 = c^2(1-s)/(1 - c^2 s)$ avec $s = \sin^2(k/2)$, majoré par $1$ dès que $c \le 1$ — **aucun objet ne peut battre le cône causal**, une arête par pas, et seul le monde limite $c=1$ le sature.

Et au bord de la carte, une surprise : en $k = \pi$ — le zigzag — la courbe devient horizontale, $v_g = 0$. Deux manières de le comprendre. La première revient au relais du §2 : pour voyager, une ondulation a besoin de sa jumelle décalée d'un quart de longueur. Or la jumelle du zigzag $\cos(\pi n) = (+1,-1,+1,\dots)$ serait $\sin(\pi n) = (0, 0, 0, \dots)$ : elle n'existe pas. Le zigzag est une note sans partenaire. La seconde explique pourquoi ses voisines sont presque aussi lentes : les nombres d'onde $\pi - \kappa$ et $\pi + \kappa$ désignent la *même* ondulation parcourue dans les deux sens, donc ont la même fréquence ; la courbe est symétrique autour de $\pi$, et une courbe symétrique passe par son sommet à plat. Près du zigzag, toutes les notes ont presque la même fréquence : rien n'y distingue un écart d'un autre, et l'enveloppe ne glisse plus. Notre univers possède des ondes qui courent et des ondes qui piétinent, et la courbe dit lesquelles.

## 5. Et maintenant, la catastrophe annoncée

Revenons à notre ligne de Taylor. Nous y avons arrêté le développement de $\omega(k)$ au premier ordre, comme si la courbe était droite au voisinage de $k_0$. Elle ne l'est pas : dès que $c < 1$, elle est *bombée*, et sa pente change d'une note à l'autre. Chaque composante du paquet a donc, en réalité, sa propre vitesse — légèrement différente de celle de ses voisines. Sur quelques pas, cela ne se voit pas. Sur mille, les rapides ont pris de l'avance et les lentes traînent.

![L'éventail. À gauche, trois notes d'un même paquet : la courbe étant bombée, leurs pentes diffèrent. À droite, les trajets correspondants : partis du même point, ils s'écartent. Dans le monde $c = 1$ (tirets), la courbe est droite et tous les trajets sont confondus.](../figures/eventail.png)

L'objet **s'étale** — non parce qu'une force le dilate, non parce qu'il perd de l'énergie ($E$ est scrupuleusement conservée pendant tout le naufrage), mais parce qu'il est un accord dont les notes ne marchent pas au même pas. Et il ne peut pas y échapper en n'employant qu'une seule note : un paquet, pour être localisé, *doit* mélanger un intervalle de $k$ (nous verrons au chapitre IX que c'est un théorème, pas une maladresse).

> **Expérience.** Le même paquet (autour de $k_0 = 1$, écart-type $5$ nœuds), suivi pendant $2\,000$ pas dans deux mondes. Avec $c = 1$ : largeur $5{,}0$ au départ, $5{,}0$ à l'arrivée. Avec $c = 0{,}7$ : $5{,}0$, puis $11{,}5$ à mi-course, puis $21{,}3$. Son énergie, elle, n'a pas varié d'un milliardième.

![Le film de l'expérience à $c = 0{,}7$ : une tranche tous les $250$ pas, la plus ancienne au fond (on a tracé la valeur absolue du champ). Le paquet avance à vitesse constante — les sommets s'alignent — et s'affaisse en s'élargissant, comme l'éventail le prescrit.](../figures/etalement-film.png)

![Le même paquet dans deux mondes. En haut ($c = 1$, courbe de dispersion droite) il arrive intact. En bas ($c = 0{,}7$, courbe bombée) il va moins vite et s'étale : à $t = 2\,000$ il est quatre fois plus large qu'au départ.](../figures/etalement.png)

C'était le destin que le chapitre III avait promis d'expliquer : la déformation « lente » du transport à $c \ne 1$ n'était rien d'autre que la dispersion à l'œuvre.

Le taux d'étalement, lui aussi, se lit sur la carte. La vitesse d'une note est la pente $\omega'(k)$ ; ce qui compte pour l'éventail, c'est de combien cette pente *change* quand on change de note, c'est-à-dire la dérivée de la pente, $\omega''(k_0)$ : la **courbure** de la courbe. Si le paquet mélange des nombres d'onde sur un intervalle de largeur $\Delta k$ autour de $k_0$, ses composantes ont des vitesses étalées sur
$$
\Delta v \;\approx\; |\omega''(k_0)|\,\Delta k ,
$$
et, au bout d'un temps $t$, des positions étalées sur $\Delta v \times t$. (Le chapitre IX en tirera une loi quantitative, vérifiée au chiffre près.) Un paquet vit d'autant plus longtemps qu'il campe sur une portion droite de la courbe — et le monde $c = 1$, dont la carte est droite *partout*, est le seul où les objets vivent éternellement.

> **Le déclic.** Un objet composite n'a pas *une* vitesse : il en a une par composante, et la relation de dispersion est le barème complet. Sa hauteur donne la note, sa pente donne la vitesse, sa courbure donne la durée de vie. Tout le destin cinématique d'un univers — qui court, qui piétine, qui survit, qui s'effiloche — tient dans la forme d'une unique courbe $\omega(k)$. Droite : les objets sont immortels. Bombée : tout finit par s'étaler. La dispersion n'est pas un accident, c'est la règle ; la rigidité du chapitre III était l'exception — un univers réglé au millimètre sur sa propre limite causale.

## 6. Où nous en sommes

Nous avons résolu le paradoxe du chapitre V : le mouvement est un relais entre modes jumeaux déphasés, rendu possible par la dégénérescence qu'offre la symétrie de l'anneau. Chaque duo $\pm$ compose une onde progressive, la relation de dispersion $\sin(\omega/2) = c\sin(k/2)$ attribue sa fréquence à chaque ondulation, la vitesse réelle des objets est la pente $v_g = d\omega/dk$, bornée par le cône causal, et l'étalement universel des paquets n'est que la conséquence d'une courbe bombée. Le miracle du chapitre III est élucidé : $c = 1$ redresse la courbe et sature la causalité.

Mais en résolvant une énigme, nous en avons armé une plus profonde. Tout ce chapitre repose sur un personnage entré par la petite porte : le nombre $k$. C'est lui qui étiquette les ondes, lui qui fixe la vitesse, lui dont dépend tout le destin d'un paquet — et à bien y regarder, c'est lui qui joue le rôle que la mécanique réserve à la *quantité de mouvement*. Or qu'est-ce que $k$ ? Un compteur de tours par arête, défini grâce à la régularité providentielle de l'anneau — presque des coordonnées de contrebande. Deux questions se posent alors, et la grille de Noether du chapitre IV nous souffle qu'elles n'en font qu'une. Ce $k$ est-il *conservé* — un objet libre garde-t-il son nombre d'onde comme il garderait son élan ? Et peut-on le définir sans anneau, sur un graphe quelconque, à partir de la seule symétrie qui l'a fait naître : l'indifférence au *lieu* ?

> **Chapitre suivant — VII. Qu'est-ce qu'une direction ?**
> *Où la quantité de mouvement naît d'un décalage.*

## À l'établi — Fabriquer un mouvement avec deux immobiles

*Matériel : le même anneau à quatre nœuds ($c^2 = \tfrac12$) et trois couleurs.*

Les deux ondulations jumelles de l'anneau sont le cosinus $(1, 0, -1, 0)$ et le sinus $(0, 1, 0, -1)$. Chacune *respire sur place*, un cycle en six pas.

![](../figures/etabli-relais-cos.png){.bande}

**Geste 1 — le cosinus seul.** Il part à son maximum, et se trouve multiplié à chaque pas par $\cos(\pi t/3)$ : $1$, $\tfrac12$, $-\tfrac12$, $-1$. Il s'éteint puis renaît à l'envers. Ses deux nœuds nuls restent nuls : il ne va nulle part.

![](../figures/etabli-relais-sin.png){.bande}

**Geste 2 — le sinus seul, en retard d'un quart de cycle.** Il part de zéro et se trouve multiplié par $\sin(\pi t/3)$ : $0$ ; $0{,}87$ ; $0{,}87$ ; $0$. Lui non plus ne va nulle part.

![](../figures/etabli-relais-somme.png){.bande}

**Geste 3 — additionner.** Case par case. Suivez maintenant la plus haute pile : elle est sur le premier nœud à $t = 0$, sur le suivant à $t = 1$ et $t = 2$, sur le troisième à $t = 3$. **La crête a tourné de deux cases en trois pas.**

**Geste 4 — vérifier que la règle est d'accord.** Au premier nœud, de $t = 0$ à $t = 1$ : aujourd'hui $1$ ; demi-somme des voisins $0$ ; hier $\tfrac12$. Demain : $1 + 0 - \tfrac12 = \tfrac12$. ✓

**Ce qu'on a vu.** La crête avance de $\tfrac23$ de case par pas : c'est $\omega/k = (\pi/3)/(\pi/2)$. Aucune des deux formes ne se déplace ; c'est le *passage de relais* entre elles qui voyage.

**À essayer.** Faites partir le sinus avec le signe opposé. Dans quel sens tourne la crête ?
