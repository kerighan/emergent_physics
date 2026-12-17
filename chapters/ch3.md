# Chapitre III — Pourquoi faut-il une mémoire ?

> **Question.** Que devient la dynamique si chaque point se souvient d'un instant de plus ?
>
> *Nous cherchons une règle. Nous allons découvrir qu'il n'y en a qu'une.*

## 1. Le cahier des charges

Le chapitre II s'est conclu sur un diagnostic précis : l'état du monde doit contenir **deux instants**, $u(t)$ et $u(t-1)$, faute de quoi aucune direction ne peut être mémorisée. La nouvelle règle aura donc la forme
$$
u(t+1) \;=\; F\bigl(u(t),\, u(t-1)\bigr).
$$
Mais laquelle ? Il y a *a priori* une infinité de fonctions $F$. Plutôt que d'en essayer une au hasard, dressons le cahier des charges complet — chaque exigence nous est déjà familière, sauf la dernière, qui est nouvelle et va tout verrouiller.

**(a) Localité.** Un point ne consulte que lui-même et ses voisins. D'après le chapitre I, toute dépendance spatiale passe donc par $u_v$ et $(Lu)_v$.

**(b) Linéarité.** *(Parcimonie, comme toujours : on ne complexifie que forcé.)*

**(c) Homogénéité.** Mêmes coefficients partout, et pour tous les temps : la loi ne dépend ni du lieu, ni de la date.

**(d) Un champ constant est inerte.** Un univers plat doit rester plat.

**(e) Réversibilité.** Voici la nouveauté. Nous exigeons que notre univers **ne perde pas d'information** : connaissant deux instants consécutifs, on doit pouvoir reconstituer le passé aussi bien que prédire le futur — et le reconstituer *localement*, chaque nœud retrouvant son hier en ne consultant que lui-même et ses voisins, comme il le fait pour demain. Autrement dit, la loi doit pouvoir se lire dans les deux sens du temps.

Pourquoi imposer (e) ? D'abord par parcimonie encore : une loi irréversible *détruit* de l'information, et il faudrait expliquer où elle va — c'est une structure de plus, pas de moins. Ensuite parce que nous venons précisément de voir, au chapitre II, le visage d'un monde qui oublie : tout s'y dissout. La diffusion est irréversible (un brouillard uniforme ne « sait » plus de quelle bosse il provient), et c'est *exactement* le comportement dont nous cherchons à nous débarrasser. L'amnésie et l'étalement ne sont pas deux défauts, mais un seul.

## 2. La règle est forcée

Écrivons la forme la plus générale compatible avec (a)–(c) :
$$
u(t+1) \;=\; \alpha\, u(t) \;+\; \beta\, u(t-1) \;-\; \gamma\, L\,u(t) \;-\; \delta\, L\,u(t-1),
$$
avec quatre coefficients libres $\alpha, \beta, \gamma, \delta$. Faisons parler les deux dernières exigences.

**Le champ constant (d).** Pour $u \equiv c$, les termes en $L$ s'annulent (chapitre I : $L\mathbf 1 = 0$), et il reste $c = \alpha c + \beta c$, d'où
$$
\alpha + \beta = 1 .
$$

**La réversibilité (e), premier temps : pouvoir remonter.** Changeons de rôle. Jusqu'ici, nous connaissions hier et aujourd'hui, et nous calculions demain. Jouons maintenant le film à l'envers : on nous donne **demain et aujourd'hui**, et nous devons retrouver **hier**.

L'image à garder en tête est celle d'une photo floue. Flouter une photo est une opération locale : chaque point se mélange à ses voisins immédiats. La *déflouter* ne l'est pas : pour retrouver la valeur nette d'un point, il faut démêler ce qu'il a reçu de ses voisins, qui eux-mêmes ont reçu des leurs, et il faut regarder toute la photo. La question est donc : hier entre-t-il dans la recette de demain *net*, ou *flouté* ?

Dans la règle, hier apparaît à deux endroits : dans $\beta\,u(t-1)$ et dans $-\delta\,L\,u(t-1)$. Le premier terme est hier tel quel, nœud par nœud : net. Le second est hier passé par le Laplacien, c'est-à-dire mélangé à ses voisins : flouté. Mettons ces deux termes d'un côté, tout le reste de l'autre :
$$
\underbrace{\beta\, u(t-1) \;-\; \delta\, L\,u(t-1)}_{\text{ce qu'on cherche}} \;=\; \underbrace{u(t+1) \;-\; \alpha\, u(t) \;+\; \gamma\, L\,u(t)}_{\text{ce qu'on connaît}}.
$$
Le membre de droite ne contient que demain et aujourd'hui : c'est un nombre connu en chaque nœud, appelons-le $K_n$. Toute la question est de savoir ce que le membre de gauche contient, vu d'un nœud. Regardons sur la chaîne, en notant $h_n$ la valeur d'hier au nœud $n$ — l'inconnue.

- **Si $\delta = 0$**, l'équation du nœud $n$ est $\;\beta\,h_n = K_n$. Une seule inconnue, la sienne. Une division, et le nœud connaît son hier, sans rien demander à personne.
- **Si $\delta \neq 0$**, le Laplacien d'hier s'en mêle : $(Lh)_n = 2h_n - h_{n-1} - h_{n+1}$, et l'équation du nœud $n$ devient
$$
(\beta - 2\delta)\,h_n \;+\; \delta\,h_{n-1} \;+\; \delta\,h_{n+1} \;=\; K_n .
$$
Trois inconnues pour une seule équation : son hier, et celui de ses deux voisins. Pour trouver $h_n$, il faudrait déjà connaître $h_{n-1}$ et $h_{n+1}$. Demandons au voisin de gauche : son équation à lui contient $h_{n-2}$, qu'il ne connaît pas non plus. Et ainsi de suite, jusqu'au bout du graphe. On ne s'en sort qu'en résolvant *toutes* les équations ensemble — et l'hier d'un nœud dépend alors de ce qui se passe à l'autre bout de l'univers.

![Retrouver hier (les points d'interrogation), connaissant aujourd'hui et demain. À gauche, l'équation d'un nœud ne contient que son propre hier. À droite, elle contient aussi celui de ses voisins, dont les équations en appellent d'autres : aucun nœud ne peut conclure seul.](../figures/remonter.png)

D'où vient cette dissymétrie, alors que le même terme en $\delta$ ne gênait personne pour calculer demain ? De ceci : vers le futur, les trois valeurs d'hier étaient *données* — on les lisait, on les combinait, on écrivait une case. Vers le passé, ces trois mêmes valeurs sont *inconnues*, et une seule équation les ligote ensemble. Lire trois cases connues pour en écrire une, c'est local. Deviner trois cases liées par une seule équation ne l'est pas. Flouter est facile, déflouter ne l'est pas ; pour qu'hier se laisse retrouver sur place, il faut qu'il soit entré net.

Une loi locale vers le futur mais globale vers le passé violerait notre toute première règle du jeu dans un sens du temps. Donc
$$
\delta = 0 ,
$$
et bien sûr $\beta \neq 0$ (sinon hier a disparu de l'équation : impossible de le retrouver, et l'on retombe sur le chapitre II).

**La réversibilité (e), second temps : la même loi.** Avec $\delta = 0$, on peut isoler le passé :
$$
u(t-1) \;=\; \frac{1}{\beta}\,u(t+1) \;-\; \frac{\alpha}{\beta}\,u(t) \;+\; \frac{\gamma}{\beta}\,L\,u(t).
$$
C'est la loi « lue à rebours ». Nous demandons qu'elle soit *la même* que la loi lue à l'endroit — qu'un film projeté à l'envers soit lui aussi un film légal. Précisons ce que cela veut dire. Prenons un film légal $u(t)$ et projetons-le à l'envers : $v(s) = u(-s)$. Dans le film retourné, « demain » est l'ancien « hier ». Demander que $v$ soit lui aussi un film légal, c'est demander $v(s+1) = \alpha\,v(s) + \beta\,v(s-1) - \gamma\,L\,v(s)$ ; en revenant à $u$ (avec $t = -s$), cela s'écrit $u(t-1) = \beta\,u(t+1) + \alpha\,u(t) - \gamma\,L\,u(t)$ : la loi à l'endroit, où demain et hier ont échangé leurs places. Comparons terme à terme :
$$
\frac{1}{\beta} = \beta, \qquad -\frac{\alpha}{\beta} = \alpha, \qquad \frac{\gamma}{\beta} = -\gamma .
$$
La première égalité donne $\beta = +1$ ou $\beta = -1$. Examinons les deux.

- Si $\beta = +1$ : la deuxième égalité donne $-\alpha = \alpha$, donc $\alpha = 0$ ; la troisième donne $\gamma = -\gamma$, donc $\gamma = 0$. Il reste $u(t+1) = u(t-1)$ : un monde qui clignote entre deux photographies, où aucun point n'influence jamais aucun autre. Sans intérêt.
- Si $\beta = -1$ : les deux autres égalités sont automatiquement vraies, quels que soient $\alpha$ et $\gamma$.

Donc $\beta = -1$, et le champ constant (d) fixe alors $\alpha = 1 - \beta = 2$. Il ne reste qu'un seul paramètre libre, $\gamma$.

**Le signe de $\gamma$.** Un dernier test, à la main, décide de son signe. Posons, sur la chaîne, un pic au repos : hier comme aujourd'hui, un seul nœud vaut $1$ et tous les autres $0$. Ce nœud a deux voisins à $0$, donc son Laplacien vaut $2$, et au pas suivant sa valeur est $2 \times 1 - 1 - \gamma \times 2 = 1 - 2\gamma$. Si $\gamma$ était négatif, le pic *grandirait* — un point qui dépasse ses voisins dépasserait encore plus, et ainsi de suite : l'emballement. Avec $\gamma > 0$, le pic est *rappelé* vers ses voisins. Nous écrivons donc $\gamma = c^2$, un carré, pour ne jamais oublier qu'il est positif. La règle est là :
$$
\boxed{\;u(t+1) \;=\; 2\,u(t) \;-\; u(t-1) \;-\; c^2\, L\,u(t).\;}
$$

Lisons-la en français, en la découpant ainsi :
$$
u(t+1) \;=\; \underbrace{u(t) + \bigl[u(t) - u(t-1)\bigr]}_{\text{je continue sur ma lancée}} \;\;\underbrace{-\; c^2\,L\,u(t)}_{\text{mes voisins me rappellent}}.
$$
Le premier morceau dit : *ce que j'ai gagné entre hier et aujourd'hui, je le gagne encore entre aujourd'hui et demain*. Un nœud laissé à lui-même prolonge son mouvement en ligne droite — c'est déjà toute l'inertie. Le second morceau le corrige : s'il dépasse ses voisins, il est tiré vers le bas ; s'il est en creux, vers le haut ; et $c^2$ règle la force de ce rappel.

Prenons le temps de mesurer ce qui vient de se passer. Nous ne l'avons pas *choisie* : localité, linéarité, homogénéité, inertie du champ plat et réversibilité ne laissaient **rien d'autre**. Le $2$ et le $-1$ ne sont pas des réglages : le $-1$ est la signature de la symétrie passé/futur, et le $2$ est son ombre portée par le champ constant. Quant au $\delta = 0$, il dit une chose élégante : le Laplacien ne peut s'appliquer qu'à l'instant *présent* — le seul instant qui joue un rôle symétrique entre hier et demain. (Si l'on avait seulement exigé de pouvoir remonter le temps, sans exiger que la loi à rebours soit la même, $\beta$ serait resté libre ; les valeurs $-1 < \beta < 0$ décrivent des mondes *avec frottement*, où tout mouvement s'amortit : avec $\alpha = 1-\beta$, un nœud sans voisins pour le rappeler obéit à $u(t+1) - u(t) = -\beta\,[u(t) - u(t-1)]$, et sa lancée est multipliée par $|\beta| < 1$ à chaque pas. La symétrie passé/futur est exactement ce qui interdit le frottement.)

**Vérification de (e), pour le plaisir.** De la règle on tire $u(t-1) = 2u(t) - u(t+1) - c^2 L u(t)$ : c'est *exactement la même formule*, lue dans l'autre sens. Notre univers est une horloge qui tourne aussi bien à l'envers. Rien ne s'y perd. (Le lecteur qui a fait de la mécanique reconnaîtra une différence seconde : $u(t+1) - 2u(t) + u(t-1)$ est l'accélération discrète, et notre règle s'écrit $\ddot u = -c^2 L u$. Nous venons d'écrire, sans le savoir, une loi de Newton — et, comme nous le verrons, une équation d'onde.)

## 3. L'expérience décisive

Assez d'algèbre : lançons une bosse. Plaçons-nous sur la chaîne avec $c = 1$ ; la règle devient adorablement simple. Puisque $(Lu)_n = 2u_n - u_{n-1} - u_{n+1}$ :
$$
u_n(t+1) \;=\; u_{n-1}(t) \;+\; u_{n+1}(t) \;-\; u_n(t-1).
$$

> « Chaque point somme ses voisins d'aujourd'hui, et soustrait son propre hier. »

Il nous faut maintenant une condition initiale — et c'est ici que la mémoire prend tout son sens. L'état, c'est *deux* photographies. Donnons au système la bosse $(1,2,1)$ centrée en $0$ à l'instant $t=0$, et **la même bosse, décalée d'un cran vers la gauche**, à l'instant $t=-1$ :
$$
\begin{array}{r|ccccccc}
n & -3 & -2 & -1 & 0 & 1 & 2 & 3\\ \hline
u_n(-1) & 0 & 1 & 2 & 1 & 0 & 0 & 0\\
u_n(0) & 0 & 0 & 1 & 2 & 1 & 0 & 0
\end{array}
$$
Ce décalage entre les deux souvenirs, c'est notre déclaration d'intention : « hier, l'objet était un cran plus à gauche ». Aucun vecteur, aucune coordonnée — une pure différence entre deux images. *C'est cela, une vitesse, dans un monde qui n'a que des voisins.*

Avant de calculer toute la rangée, regardons le geste sur un seul nœud. Pour fabriquer sa valeur de demain, il lit **trois** cases : ses deux voisins dans la rangée d'aujourd'hui, qu'il additionne, et lui-même dans la rangée d'hier, qu'il retranche.

![Comment la règle fabrique un nœud de demain, à partir des deux rangées de l'état. Flèches bleues : les deux voisins d'aujourd'hui, ajoutés. Flèche orange : le même nœud hier, retranché. À l'arrière de la bosse, le souvenir annule exactement ce qu'apportent les voisins ; à l'avant, il n'y a encore aucun souvenir à retrancher.](../figures/fabrique-memoire.png)

Calculons $t = 1$, nœud par nœud :
$$
\begin{aligned}
u_{-2}(1) &= u_{-3}(0) + u_{-1}(0) - u_{-2}(-1) = 0 + 1 - 1 = \mathbf{0}\\
u_{-1}(1) &= u_{-2}(0) + u_{0}(0) - u_{-1}(-1) = 0 + 2 - 2 = \mathbf{0}\\
u_{0}(1) &= u_{-1}(0) + u_{1}(0) - u_{0}(-1) = 1 + 1 - 1 = \mathbf{1}\\
u_{1}(1) &= u_{0}(0) + u_{2}(0) - u_{1}(-1) = 2 + 0 - 0 = \mathbf{2}\\
u_{2}(1) &= u_{1}(0) + u_{3}(0) - u_{2}(-1) = 1 + 0 - 0 = \mathbf{1}
\end{aligned}
$$
Résultat :
$$
u(1) = (\dots,\ 0,\ 0,\ 0,\ 1,\ 2,\ 1,\ 0,\ \dots)
$$
![La règle du second ordre, avec $c=1$. Une tranche par instant : au fond le souvenir ($t=-1$), devant, en orange, le dernier instant. La bosse avance d'un nœud par pas, intacte.](../figures/bosse-voyage.png)

La bosse $(1,2,1)$ occupe maintenant les nœuds $0$, $1$ et $2$. **Elle a avancé d'un cran vers la droite, sans se déformer.** Et le nouvel état — $u(1)$ décalé d'un cran par rapport à $u(0)$ — est la copie conforme de l'état initial, translaté : le pas suivant la fera avancer encore, et encore, indéfiniment. Personne ne pousse. Rien ne la guide. Elle continue, parce que rien ne l'arrête.

Nous venons d'assister à la naissance de l'**inertie**.

## 4. L'autopsie du miracle

Ne laissons pas passer ce moment sans comprendre *où*, dans le calcul, la direction s'est jouée. Regardons les deux nœuds critiques.

**À l'arrière ($n = -1$) :** les voisins apportent $0 + 2 = 2$… et le souvenir soustrait $2$. Annulation *exacte*. La moitié de l'onde qui voulait repartir vers la gauche est détruite par le terme $-u(t-1)$ — le passé de ce nœud, où la bosse se tenait, agit comme un contre-signal.

**À l'avant ($n = 1$) :** les voisins apportent $2 + 0 = 2$, et le souvenir ne retranche rien ($u_1(-1) = 0$ : la bosse n'était pas encore passée par là). Tout le signal survit.

Le mécanisme est donc une **interférence** : destructive vers l'arrière, libre vers l'avant. Le terme de mémoire ne stocke pas une flèche ; il stocke *l'empreinte du passage*, et cette empreinte suffit à casser la symétrie gauche/droite que la diffusion, elle, ne pouvait jamais briser. Voilà la réponse, au niveau du pas $t \to t+1$, à l'impossibilité du chapitre II : deux films différents ne passent plus par le même état, car l'état contient maintenant l'image précédente du film.

![Les deux mondes, vus de haut : chaque ligne horizontale est un instant, la teinte donne la valeur du champ. Même bosse de départ, même graphe. À gauche la règle du chapitre II ; à droite celle de ce chapitre.](../figures/deux-mondes.png)

On peut même le dire en théorème. Sur la chaîne avec $c=1$, prenons *n'importe quel* profil $f$ et posons $u_n(t) = f(n - t)$ — le profil qui glisse d'un cran par pas. Alors
$$
u_{n-1}(t) + u_{n+1}(t) - u_n(t-1) = f(n-1-t) + f(n+1-t) - f(n+1-t) = f(n-1-t) = u_n(t+1). \checkmark
$$
(Le voisin de droite aujourd'hui et le nœud lui-même hier portent la même valeur $f(n+1-t)$ : ils s'annulent. C'est l'interférence destructive de tout à l'heure, écrite pour un profil quelconque.)
**Tout profil translaté uniformément est une solution exacte.** Le mouvement rectiligne uniforme n'est pas une solution approchée ou privilégiée de notre univers : c'est une solution *parfaite*. Un objet libre continue tout droit, à vitesse constante, pour l'éternité — nous venons de démontrer la première loi de Newton, dans un monde qui ne sait même pas ce qu'est une droite.

> **Le déclic.** L'inertie n'est pas une propriété des objets. C'est une propriété de la *mémoire*. Un monde du premier ordre oublie et diffuse ; un monde du second ordre se souvient d'une image, et cette unique image suffit à entretenir le mouvement à jamais. « Masse point n'en faut » : il a suffi d'un souvenir.

## 5. Rien n'est jamais au repos

Nous savons lancer une bosse. Mais que se passe-t-il si on la *pose* — hier identique à aujourd'hui, aucune lancée ? L'intuition répond : rien, elle reste là. L'intuition se trompe, et la manière dont elle se trompe révèle la structure de ce monde.

> **À la main.** Posons le bloc $(1, 1)$ sans lancée : hier $= $ aujourd'hui $= (0, 1, 1, 0)$. Appliquons la règle, *voisin de gauche + voisin de droite − hier*. Les deux nœuds occupés : $0 + 1 - 1 = 0$ chacun. Les deux nœuds juste à l'extérieur : $1 + 0 - 0 = 1$ chacun. Résultat : $(1, 0, 0, 1)$, puis $(1, 0, 0, 0, 0, 1)$ : deux pics qui s'éloignent, d'un cran par pas, pour toujours.

La bosse posée ne reste pas posée. « Sans lancée » ne veut pas dire « en équilibre » : la lancée est nulle, mais le rappel des voisins ne l'est pas — c'est la corde qu'on écarte et qu'on lâche. Seulement, il y a mieux à comprendre que « elle part ». Regardons *ce qui* part.

**Un état posé est un croisement.** Prenons deux pics, l'un sur le nœud de gauche du bloc, lancé vers la gauche, l'autre sur le nœud de droite, lancé vers la droite. Où étaient-ils hier ? Celui qui va à gauche était un cran à droite : sur le nœud de droite. Celui qui va à droite était un cran à gauche : sur le nœud de gauche. Additionnons. Aujourd'hui : $(1, 1)$. Hier : $(1, 1)$ aussi. C'est *exactement* notre bloc posé. Ce que nous avions pris pour un objet immobile était deux objets en train de se croiser, chacun occupant aujourd'hui la place que l'autre occupait hier.

Ce n'est pas un hasard de ce petit exemple.

> **Théorème (les deux voyageurs).** Sur la chaîne, avec $c = 1$, tout film est la somme d'un profil qui glisse vers la droite et d'un profil qui glisse vers la gauche :
> $$u_n(t) \;=\; f(n - t) \;+\; g(n + t).$$

**Pourquoi c'est vrai.** Dans un sens, c'est déjà fait : le §4 a montré qu'un profil qui glisse vers la droite est un film légal ; le même calcul, vu dans un miroir, vaut pour la gauche ; et la règle est linéaire, donc la somme de deux films légaux est un film légal.

Reste l'autre sens, le plus surprenant : *tout* état se décompose ainsi. Un état, ce sont deux photographies, donc deux nombres par nœud. Deux voyageurs, $f$ et $g$, ce sont aussi deux nombres par nœud. Le compte y est ; voyons que cela marche. Il faut
$$
f(n) + g(n) = u_n(0) \qquad\text{et}\qquad f(n+1) + g(n-1) = u_n(-1)
$$
(hier, le voyageur de droite était un cran à gauche de là où il est : au nœud $n$ on lisait donc ce qui est aujourd'hui en $n+1$ ; et inversement pour l'autre). La première égalité donne $g = u(0) - f$. En la reportant dans la seconde, $g$ disparaît :
$$
f(n+1) \;=\; f(n-1) \;+\; \bigl[\,u_n(-1) - u_{n-1}(0)\,\bigr].
$$
Lisons-la : *si je connais $f$ en un nœud, je le connais deux nœuds plus loin.* On part de la gauche, là où il n'y a encore rien ($f = 0$), et on déroule. Le voyageur de droite se construit de proche en proche, et l'autre est ce qui reste.

> **À la main.** La bosse $(1, 2, 1)$ posée sans lancée sur les nœuds $-1, 0, 1$. Ici hier $=$ aujourd'hui, donc le crochet vaut $u_n - u_{n-1}$, la montée d'un nœud au suivant : $+1$ en $n=-1$, $+1$ en $n=0$, $-1$ en $n=1$, $-1$ en $n=2$, zéro ailleurs. Déroulons : $f(0) = f(-2) + 1 = 1$ ; $f(1) = f(-1) + 1 = 1$ ; $f(2) = f(0) - 1 = 0$ ; $f(3) = f(1) - 1 = 0$. Le voyageur de droite est le bloc $(1,1)$ posé sur les nœuds $0$ et $1$ ; ce qui reste, $(1,2,1) - (0,1,1) = (1,1,0)$, est le voyageur de gauche. La bosse posée est deux blocs $(1,1)$ qui se chevauchent d'un cran.

![La bosse $(1,2,1)$ posée sans lancée. En haut, les deux voyageurs, chacun glissant d'un cran par pas ; en bas, leur somme, c'est-à-dire ce qu'on voit. À $t = 0$ ils se chevauchent et dessinent la bosse ; ensuite ils se séparent.](../figures/deux-voyageurs.png)

Mesurons ce que cela veut dire. Dans ce monde, **il n'existe aucun objet immobile**. Tout ce qui est là est en train de partir, vers la droite, vers la gauche, ou les deux. Ce qu'on croit posé est un croisement. Le seul état qui dure sans bouger est le champ plat — là où il n'y a rien. Nos objets, pour l'instant, sont comme de la lumière : ils n'existent qu'en voyage. Il faudra attendre le chapitre VIII pour qu'un ingrédient de plus permette à quelque chose de *rester*.

**Un cas qui résiste, et pourquoi.** Posons maintenant un pic seul, $(0, 1, 0)$, sans lancée. Le calcul donne $(1, -1, 1)$, puis $(1, -1, 1, -1, 1)$ : cette fois, pas deux objets propres qui s'éloignent, mais un zigzag qui s'élargit. Le théorème n'est pas en défaut ; déroulons $f$ pour voir. La montée vaut $+1$ en $n = 0$ et $-1$ en $n = 1$, donc $f(1) = 1$, $f(2) = -1$, $f(3) = f(1) + 0 = 1$, $f(4) = -1$… La suite ne retombe jamais à zéro : le voyageur de droite traîne derrière lui un zigzag sans fin, et celui de gauche le zigzag opposé. À l'instant zéro, les deux traînes s'annulent partout sauf au pic. Puis elles glissent l'une sur l'autre, et se découvrent.

![Le pic posé sans lancée. Chaque voyageur est un zigzag sans fin (seul son début est dessiné) ; leur somme ne laisse voir que le pic. En glissant, ils cessent de s'annuler sur une zone de plus en plus large.](../figures/pic-zigzag.png)

D'où vient la différence ? De la formule elle-même : elle avance *de deux en deux*. Les nœuds pairs et les nœuds impairs y vivent des vies séparées, et la suite ne se referme que si la bosse pèse autant sur les uns que sur les autres. Le bloc $(1,1)$ : $1$ et $1$. La bosse $(1, 2, 1)$ : $2$ au milieu, $1 + 1$ sur les côtés. Le pic : $1$ contre $0$. Ce déséquilibre a un nom, que nous retrouverons sans cesse : c'est la part de **zigzag** $+, -, +, -$ que contient le profil. Et le zigzag est la seule forme qu'un décalage d'un cran, à droite comme à gauche, change de la même façon (en son opposé) : il est à la fois voyageur de droite et voyageur de gauche, donc ni l'un ni l'autre. C'est la forme qui ne sait pas voyager. Elle reviendra au chapitre IV, où elle décidera de la stabilité du monde, et au chapitre VI, où nous comprendrons pourquoi elle piétine.

## 6. Deux honnêtetés avant de fêter ça

**Première honnêteté : le rôle de $c$.** Le miracle du §3 et le théorème du §5 utilisent $c = 1$ sur la chaîne. Pour $c \neq 1$, ou pour un profil lancé « entre deux vitesses », la bosse avance *mais se déforme lentement* — un phénomène que nous disséquerons au chapitre VI (il porte un nom : la dispersion, et il est une signature profonde des mondes discrets). Retenons pour l'instant le résultat robuste : le **second ordre transporte**, là où le premier ordre étale. La qualité du transport, elle, dépendra de la géométrie — et c'est une richesse, pas un défaut.

**Seconde honnêteté : le nom de l'équation.** Notre règle $\ddot u = -c^2 Lu$ est la version discrète de
$$
\partial_t^2 u = c^2\, \Delta u,
$$
qui est l'**équation d'onde** — celle des cordes vibrantes, des membranes, du son. Le lecteur est en droit de tiquer : nous voulions une *particule*, et l'équation que nos axiomes nous ont imposée est celle des *ondes* ? Ce n'est pas un accident de parcours, et nous ne le balayerons pas sous le tapis : c'est peut-être la leçon la plus profonde de tout le livre, et nous lui consacrerons le dernier chapitre. Pour l'instant, une chose est sûre : notre bosse, onde ou pas, avance tout droit.

## 7. Où nous en sommes

Nous avons exigé une mémoire, et cinq contraintes — localité, linéarité, homogénéité, inertie du plat, réversibilité — ont forcé une règle unique : $u(t+1) = 2u(t) - u(t-1) - c^2 Lu(t)$. Lancée sur la chaîne, elle transporte une bosse sans la déformer, d'un cran par pas de temps, pour toujours ; et nous avons vu le mécanisme à l'œuvre, une interférence destructive vers l'arrière orchestrée par le terme de mémoire. La première loi de Newton est devenue un théorème. Et nous avons découvert que, dans ce monde, rien n'est jamais au repos : tout état est la somme d'un voyageur de droite et d'un voyageur de gauche, et ce qu'on croit posé est un croisement.

Mais un physicien qui découvre une dynamique ne demande pas d'abord « quels sont ses mouvements élégants ? ». Il demande :

> **« Puis-je lui faire confiance ? »**

Si je laisse tourner cette règle un million de pas, qu'est-ce qui me garantit qu'elle ne fabrique pas du mouvement à partir de rien — qu'une petite bosse ne va pas, quelque part, enfler sans cause jusqu'à dévorer l'univers ? La réversibilité y fait penser (rien ne se perd…), mais elle ne le *prouve* pas : il nous faudrait une quantité qui se lise directement sur l'état présent, dont nous puissions démontrer qu'elle ne change **jamais**, et qui ne puisse pas rester petite quand le champ grossit. Notre univers en possède-t-il une ?

Nous ne savons même pas encore comment une telle chose pourrait s'écrire. Nous allons la chercher — et nous essuierons quelques échecs instructifs avant de la trouver.

> **Chapitre suivant — IV. Comment savoir si notre univers triche ?**
> *À la recherche de ce qui ne peut être ni créé, ni détruit.*

## À l'établi — Couper une bosse en deux, puis la recoller

*Matériel : papier quadrillé, deux couleurs — une pour aujourd'hui, une pour hier.*

![](../figures/etabli-scission-0.png){.vignette}

**Le décor.** Dans le monde $c = 1$, la règle tient en une phrase : *demain = voisin de gauche + voisin de droite − hier*. Posez la bosse $(1, 2, 1)$ **au repos** : hier (en orange, au second rang) est identique à aujourd'hui.

![](../figures/etabli-scission-1.png){.vignette}

**Geste 1.** Au centre : voisins $1 + 1$, moins hier $2$ : $0$. Le sommet s'effondre. Juste à côté : voisins $2 + 0$, moins hier $1$ : $1$. Un cran plus loin : $1 + 0 - 0 = 1$.

**Pourquoi ne reste-t-elle pas en place ?** On s'y attendrait : hier et aujourd'hui sont identiques, rien ne bouge. Mais « au repos » veut seulement dire *sans lancée*, pas *en équilibre*. Reprenez la lecture de la règle : demain = aujourd'hui + ma lancée − le rappel de mes voisins. La lancée est nulle, il reste le rappel — et le sommet, qui dépasse ses voisins, est tiré vers le bas. C'est une corde de guitare qu'on a écartée puis lâchée : immobile à l'instant où on la lâche, et pourtant elle part. Seul un champ sans aucune bosse (Laplacien nul partout) peut rester immobile. Et puisque rien ne distingue la gauche de la droite, la bosse lâchée ne choisit pas : elle part des deux côtés à la fois — ce sont les deux voyageurs du §5, que vous allez voir se séparer.

![](../figures/etabli-scission-2.png){.vignette}

**Geste 2.** Même calcul, case par case (hier est maintenant la bosse de départ). Deux blocs $(1,1)$ s'écartent, d'une case par tour, sans plus se déformer.

**Geste 3 — remonter le temps.** Arrêtez-vous à l'instant 3 et **échangez vos deux couleurs** : déclarez que la feuille « aujourd'hui » est « hier », et inversement. Appliquez la même règle, trois fois.

![Le film entier. La bosse se scinde, les deux moitiés s'éloignent ; on échange hier et aujourd'hui ; elles reviennent, et la bosse se reforme exactement (en orange).](../figures/etabli-scission-retour.png){width=80%}

**Ce qu'on a vu.** Une bosse au repos n'est pas « rien qui bouge » : c'est deux mouvements opposés superposés. Et ce qui distingue le repos de la marche à droite, ce n'est pas la photographie d'aujourd'hui — la même dans les deux cas — c'est celle d'hier. Essayez le tour du retour avec les jetons du chapitre II : impossible, la diffusion ne sait pas revenir.

**À essayer.** Même bosse, mais hier décalé d'un cran vers la gauche : vous retrouvez l'expérience du §3. Et avec hier décalé de *deux* crans ?
