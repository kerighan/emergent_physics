# Chapitre IV — Comment savoir si notre univers triche ?

> **Question.** Existe-t-il une quantité, lisible sur l'état présent, que notre univers ne puisse ni créer ni détruire — et qui l'empêche de s'emballer ?
>
> *À ce stade, le mot « énergie » n'a jamais été prononcé. Nous ne savons pas ce que c'est. C'est précisément ce que nous allons découvrir.*

## 1. Pourquoi la confiance est un problème mathématique

Nous tenons une règle, et elle est belle. Mais avant de bâtir quoi que ce soit dessus, il faut répondre à une inquiétude de fond : si nous la laissons tourner un million de pas, comment savoir qu'elle ne fabrique pas du mouvement à partir de rien ? Qu'une petite ondulation, quelque part, ne va pas enfler sans cause jusqu'à tout submerger ?

**La réversibilité ne suffit pas.** On pourrait croire qu'elle nous protège : rien ne se perd, donc rien ne se crée ? Regardons. Partons de l'état le plus innocent : hier, rien ; aujourd'hui, un seul jeton sur un seul nœud. Dans le monde $c = 1$ (*demain = voisin de gauche + voisin de droite − hier*), le film se calcule de tête :

![Hier : rien. Aujourd'hui : un jeton. À chaque pas, un jeton de plus sur la table. L'univers, parfaitement réversible, gonfle.](../figures/total-gonfle.png)

Un jeton, puis deux, puis trois, puis quatre. Le film est réversible — on peut le rembobiner jusqu'au jeton unique — et pourtant la quantité de champ sur la table grandit sans fin. La réversibilité garantit qu'on peut *rembobiner* le film ; elle ne garantit pas que le film soit raisonnable.

**Ce qu'il nous faut, et ce qu'il ne nous faut pas.** La réponse spontanée est : *une grandeur qui ne change jamais*. Elle est insuffisante, et il faut voir pourquoi avant de partir en chasse.

Une grandeur constante, n'importe quel univers en a. Prenons « la valeur qu'avait le nœud $7$ à l'instant zéro ». Notre univers étant réversible, cette valeur se recalcule à tout moment à partir de l'état présent : il suffit de rembobiner. C'est donc une grandeur définie sur l'état, et elle ne change jamais, par construction. Elle ne nous apprend rien. Un univers qui explose en possède de toutes pareilles. La constance, à elle seule, ne coûte rien et ne prouve rien.

Ce que nous cherchons est plus exigeant : un **témoin**, une grandeur constante qui soit *liée à ce qui se passe*. Trois conditions la définissent.

1. **Elle se lit sur place.** On la calcule sur les deux photographies présentes, en additionnant des contributions locales — un terme par nœud, un terme par arête, la même formule partout —, sans rien rembobiner. C'est ce qui en fait une propriété du monde *tel qu'il est maintenant*, et pas un souvenir déguisé.
2. **Elle est conservée, exactement**, pour toute solution, sur tout graphe. Pas approximativement, pas en moyenne.
3. **Elle tient le champ en laisse.** Elle ne peut pas rester petite pendant que le champ devient grand. C'est ce qui en fait une *garantie* : si elle ne bouge pas, et que tout emballement la ferait bouger, il n'y a pas d'emballement.

La première condition donne du sens à la grandeur, la deuxième en fait une loi, la troisième la rend utile. Passons les suspects en revue ; pour chacun, nous rendrons un verdict sur ces trois points.

## 2. Premier suspect : le total

Le premier candidat est celui que nous venons de regarder : la somme de toutes les valeurs, $S(t) = \sum_v u_v(t)$ — le nombre de jetons sur la table. Elle grandit, donc elle n'est pas conservée. Mais regardons *comment* elle grandit : $1, 2, 3, 4$. Un de plus à chaque pas, ni plus ni moins. Il y a là une régularité, et elle se démontre.

Rappelons la règle du chapitre III, écrite au nœud $v$ :
$$
u_v(t+1) \;=\; 2\,u_v(t) \;-\; u_v(t-1) \;-\; c^2\,(Lu(t))_v .
$$
Additionnons cette égalité sur tous les nœuds. Les trois premiers termes donnent $S(t+1)$, $2S(t)$ et $S(t-1)$. Le dernier disparaît : sur chaque arête, le Laplacien donne $+$ à un bout ce qu'il donne $-$ à l'autre (chapitre I), donc sa somme sur tout le graphe est nulle. Il reste $S(t+1) = 2S(t) - S(t-1)$, que l'on réécrit
$$
S(t+1) - S(t) \;=\; S(t) - S(t-1).
$$
Ce que le total a gagné entre hier et aujourd'hui, il le gagne encore entre aujourd'hui et demain. Le total n'est pas conservé, mais **son accroissement l'est** : la quantité $P = S(t) - S(t-1)$, la « vitesse du total », est rigoureusement constante, sur tout graphe, pour toute solution. C'est le « je continue sur ma lancée » du chapitre III, mais pour l'univers entier. Dans notre film, $P = 1$ : un jeton par pas, pour toujours.

Nous venons de trouver, presque par accident, notre *première* loi de conservation. Rangeons-la précieusement : cette différence entre les deux photographies sent la quantité de mouvement à plein nez, et nous la retrouverons.

> **Verdict.** Lisible sur place : oui. Conservée : oui. Tient le champ en laisse : **non**. Elle vaut $1$ pendant que la table se couvre de jetons. Et elle est aveugle à l'agitation : elle vaut $0$ pour une bosse posée comme pour deux bosses fonçant l'une sur l'autre. Un témoin doit voir *combien il se passe de choses*.

## 3. Deuxième suspect : la taille

Cherchons donc une grandeur qui mesure « combien il se passe de choses ». Le réflexe du géomètre est la norme du champ,
$$
N(t) = \sum_v u_v(t)^2 ,
$$
la somme des carrés : positive, grande quand le champ est grand, nulle quand tout est éteint. Elle a tout pour plaire. Testons-la sur l'expérience la plus simple : un pic *posé*, hier identique à aujourd'hui. Nous connaissons ce film depuis le chapitre III (§5) : le pic posé s'ouvre en un zigzag qui s'élargit.

![Le pic posé sans lancée, une tranche par instant (la plus ancienne au fond ; les valeurs négatives pendent sous la table). Le zigzag gagne un nœud de chaque côté à chaque pas, et les deux grandeurs « à une seule photographie » grimpent avec lui.](../figures/zigzag-pic.png)

Comptons, tranche par tranche. À $t=0$, une seule valeur, $1$ : taille $1$. À $t=1$, trois valeurs $\pm 1$ : taille $3$. Puis $5$, $7$, $9$. Les valeurs restent de hauteur $1$, mais il y en a de plus en plus.

> **Verdict.** Lisible sur place : oui. Conservée : **non**.

## 4. Troisième suspect : la rugosité

Le chapitre I nous avait légué une suspecte toute désignée, la rugosité du champ,
$$
D(t) = u(t)^\top L\, u(t) = \sum_{\{v,w\}} \bigl(u_v(t) - u_w(t)\bigr)^2 ,
$$
la somme, sur toutes les arêtes, du carré de l'écart entre les deux bouts. Elle mesure combien le champ est *tendu*. Sur le même film : $2$, puis $10$, $18$, $26$, $34$. Échec encore.

> **Verdict.** Lisible sur place : oui. Conservée : **non**.

Mais c'est un échec qui *parle*, et il parle pour les deux derniers suspects à la fois. Posons côte à côte deux états que nous connaissons bien :

![Deux états, une seule photographie d'aujourd'hui (en bleu). Seul hier (en orange) diffère. La taille et la rugosité, qui ne regardent que le bleu, donnent la même réponse pour les deux.](../figures/meme-photo.png)

À gauche, la bosse posée, qui va se couper en deux. À droite, la bosse lancée, qui va filer vers la droite. La photographie d'aujourd'hui est la même. Donc la taille est la même, la rugosité est la même — et les deux avenirs n'ont rien à voir. Ce que $N$ et $D$ paient toutes les deux, c'est de n'avoir regardé qu'*une* photographie sur les deux que contient l'état. Elles ne voient pas le **mouvement**.

Le lecteur qui a déjà regardé une balançoire reconnaîtra la situation. Tout en haut de sa course, elle est immobile : tout est dans la *position*. Au passage du bas, tout est dans la *vitesse*. Ni la hauteur ni la vitesse n'est constante ; elles s'échangent, et c'est leur combinaison qui tient. Si notre univers possède un témoin, ce doit être une **somme** de deux termes : un terme de forme et un terme de mouvement.

## 5. Construire le témoin

**Le terme de mouvement.** Qu'est-ce que le mouvement, dans notre monde ? Nous l'avons dit et redit : c'est le décalage entre les deux photographies. Pour mesurer l'agitation, prenons donc la taille de leur *différence*,
$$
K(t) \;=\; \tfrac{1}{2} \sum_v \bigl(u_v(t) - u_v(t-1)\bigr)^2 \;=\; \tfrac12\,\|u(t) - u(t-1)\|^2 .
$$
Nulle si rien n'a changé depuis hier, grande si tout a changé. (Le facteur $\tfrac12$ est cosmétique ; il allégera les calculs.)

**Le terme de forme : un premier essai, raté.** Le réflexe est de prendre la rugosité de la photographie d'aujourd'hui : $E_?(t) = K(t) + \tfrac{c^2}{2}\,u(t)^\top L\,u(t)$. Testons avant de nous attacher.

> **À la main — premier essai.** Le pic posé, avec $c=1$. À $t=0$ : aucun mouvement ($K=0$), rugosité $2$, donc $E_?(0) = 0 + \tfrac12 \times 2 = 1$. À $t=1$, le champ vaut $(1,-1,1)$ ; il a changé de $(1,-2,1)$, donc $K = \tfrac12(1+4+1) = 3$ ; sa rugosité vaut $1+4+4+1 = 10$. D'où $E_?(1) = 3 + 5 = 8$. De $1$ à $8$ en un pas : raté.

**Où est le défaut ?** On peut le flairer avant tout calcul. Notre monde traite hier et demain à égalité : c'est ainsi que nous l'avons construit. Un bon témoin doit donc traiter *les deux photographies de l'état* à égalité. Le terme de mouvement le fait : échanger hier et aujourd'hui ne change pas $(u(t) - u(t-1))^2$. Notre terme de forme ne le fait pas : il ne regarde qu'aujourd'hui. Il est bancal.

Comment fabriquer une rugosité qui regarde les deux photographies à la fois, sans en préférer une ? Il n'y a guère qu'une façon : au lieu de multiplier l'écart d'une arête par lui-même, multiplier l'écart d'aujourd'hui par l'écart d'hier,
$$
u(t)^\top L\,u(t-1) \;=\; \sum_{\{v,w\}} \bigl(u_v(t) - u_w(t)\bigr)\,\bigl(u_v(t-1) - u_w(t-1)\bigr) .
$$
Appelons cela la rugosité **croisée**. Si les deux photographies sont identiques, c'est la rugosité ordinaire. Sinon, c'est autre chose — et cette autre chose peut être négative.

![La rugosité croisée du pic posé, entre $t = 0$ et $t = 1$. Sur chaque arête, on multiplie l'écart d'hier par l'écart d'aujourd'hui. Total : $-4$.](../figures/tension-croisee.png)

**Le calcul qui le confirme.** L'argument de symétrie désigne un candidat ; il ne prouve rien. Demandons donc au calcul : *de combien $K$ varie-t-il en un pas ?* Ce qu'il gagne, le terme de forme devra le perdre. Notons, pour alléger, $u_+ = u(t+1)$, $u = u(t)$, $u_- = u(t-1)$.

*Premier pas : une différence de deux carrés.*
$$
K(t+1) - K(t) \;=\; \tfrac12\Bigl(\|u_+ - u\|^2 - \|u - u_-\|^2\Bigr).
$$
On sait que $\|a\|^2 - \|b\|^2 = (a+b)^\top(a-b)$. Ici $a = u_+ - u$ est le changement de demain et $b = u - u_-$ le changement d'aujourd'hui, donc
$$
a + b = u_+ - u_- , \qquad a - b = u_+ - 2u + u_- .
$$

*Deuxième pas : reconnaître la règle.* La seconde expression, nous la connaissons par cœur : c'est ce que la règle fixe, $u_+ - 2u + u_- = -c^2 L u$. Donc
$$
K(t+1) - K(t) \;=\; -\tfrac{c^2}{2}\,(u_+ - u_-)^\top L\,u \;=\; -\tfrac{c^2}{2}\,u_+^\top L\,u \;+\; \tfrac{c^2}{2}\,u_-^\top L\,u .
$$

*Troisième pas : la symétrie du Laplacien.* La rugosité croisée de deux champs ne dépend pas de l'ordre dans lequel on les prend (c'est visible sur la formule arête par arête : un produit de deux écarts). Donc $u_-^\top L\,u = u^\top L\,u_-$, et
$$
K(t+1) - K(t) \;=\; -\Bigl[\;\tfrac{c^2}{2}\,u(t+1)^\top L\,u(t) \;-\; \tfrac{c^2}{2}\,u(t)^\top L\,u(t-1)\;\Bigr].
$$

*Lecture.* Dans le crochet, les deux termes sont *la même expression*, $G(t) = \tfrac{c^2}{2}\,u(t)^\top L\,u(t-1)$, prise une fois à l'instant $t+1$ et une fois à l'instant $t$. Autrement dit : **ce que $K$ gagne en un pas, $G$ le perd exactement.** Et $G$ est bien la rugosité croisée que la symétrie nous avait soufflée.
$$
\boxed{\;E(t) \;=\; \tfrac{1}{2}\,\bigl\|u(t) - u(t-1)\bigr\|^2 \;+\; \tfrac{c^2}{2}\;u(t)^\top L\, u(t-1).\;}
$$

> **Théorème (conservation de l'énergie).** $E(t+1) = E(t)$ pour toute solution de la règle, sur tout graphe. *Exactement.*

La démonstration est le calcul que nous venons de faire : $K(t+1) + G(t+1) = K(t) + G(t)$. $\blacksquare$ Deux ingrédients seulement y sont entrés : la règle, et la symétrie du Laplacien — une propriété rangée au chapitre I « pour plus tard ».

> **À la main — la vérification.** Le pic posé, toujours avec $c=1$.
>
> À $t=0$ : $K = 0$ ; les deux photographies sont le même pic, rugosité croisée $1 + 1 = 2$ ; donc $E(0) = 0 + \tfrac12 \times 2 = 1$.
>
> À $t=1$ : $K = 3$ (calculé plus haut). Rugosité croisée : c'est la figure ci-dessus, $-4$. Donc $E(1) = 3 + \tfrac12 \times (-4) = 1$. ✓
>
> Même exercice pour la bosse lancée du chapitre III : on trouve $K = 2$, rugosité croisée $1$, soit $E = \tfrac52$ — à tout instant, puisque la bosse ne fait que glisser.

![Le pic posé, suivi pendant huit pas ($c=1$). Les trois grandeurs « à une seule photographie » s'envolent ; la combinaison croisée $E$ reste clouée à $1$.](../figures/suspects.png)

Pendant que le pic s'ouvre et que toutes les grandeurs naïves s'affolent ($N : 1, 3, 5, \dots$ ; $D : 2, 10, 18, \dots$ ; $E_? : 1, 8, 16, \dots$), cette combinaison précise reste clouée à sa valeur initiale.

> **Verdict.** Lisible sur place : oui. Conservée : **oui**. Tient le champ en laisse : à voir — c'est le §7.

## 6. Savourer, puis nommer

Arrêtons-nous. Ce qui vient de se produire mérite qu'on le dise lentement.

> Nous avons trouvé quelque chose que notre univers **ne sait ni créer, ni détruire**.

Ce n'est pas un règlement que nous avons imposé : c'est un théorème que la règle — elle-même forcée par nos axiomes — porte en elle sans nous avoir demandé notre avis. Quelque configuration baroque que l'on prépare, une certaine quantité de « quelque chose » est fixée une fois pour toutes à l'instant initial, et le monde ne fera plus que la faire circuler.

Les physiciens ont un nom pour ce type de grandeur : l'**énergie**. Et les deux morceaux de notre formule portent leurs noms aussi.

- $\tfrac12\|u(t) - u(t-1)\|^2$ est l'énergie **cinétique** : celle du mouvement, le carré de notre « vitesse sans vecteurs ».
- $\tfrac{c^2}{2}\,u(t)^\top L\,u(t-1)$ est l'énergie **potentielle** : celle de la forme, stockée dans la tension des arêtes. Chaque arête tendue est un petit ressort bandé.

La balançoire du §4 était la bonne image : notre univers passe son temps à convertir de la forme en mouvement et réciproquement, sous le contrôle d'un total inflexible. On le voit sur le plus petit univers qui soit, deux nœuds reliés par une arête, que l'on écarte l'un de l'autre et qu'on lâche :

![Deux nœuds, une arête, $c^2 = 0{,}1$. En haut, l'amplitude de la bascule oscille. En bas, les deux comptes : quand l'écart est maximal, tout est dans la forme ; quand il passe par zéro, tout est dans le mouvement. Leur somme ne bouge pas.](../figures/echange.png)

> **Le déclic.** L'énergie n'est pas un ingrédient de la physique : c'est un *certificat*. Elle n'a pas été mise dans les axiomes — elle en a émergé comme la quantité exacte que la dynamique s'interdit de toucher. Un univers n'a pas *besoin* qu'on lui donne une énergie ; il suffit qu'il soit local, linéaire, homogène et réversible, et il s'en fabrique une tout seul.

## Aparté — d'où viennent les lois de conservation ?

On peut suivre la preuve du §5 ligne à ligne et rester sur sa faim : le calcul montre que ça marche, pas *pourquoi* ça devait marcher. Voici une piste.

Relisons nos axiomes du chapitre III. L'exigence (c) contenait une clause discrète : les coefficients de la règle sont les mêmes *à tout instant*. La loi ne connaît pas la date ; un pas de temps effectué aujourd'hui ou dans mille ans est le même pas. Or une grandeur conservée, c'est précisément une grandeur qui ne dépend pas de la date à laquelle on la mesure. Simple jeu de mots ?

Vérifions sur notre autre trouvaille. Au §2, la vitesse du total s'est révélée conservée, et la raison était que la somme du Laplacien est nulle. Or cette propriété dit autre chose encore (chapitre I) : le Laplacien ne voit pas les constantes. Ajouter le même nombre à tous les nœuds transforme tout film légal en film légal. Là encore, une **indifférence** de la loi — ici, au niveau zéro du champ — se tient juste derrière une **conservation**.

> **Admis (théorème de Noether).** À chaque symétrie de la dynamique correspond une quantité conservée, et réciproquement. L'indifférence à la date donne l'énergie ; l'indifférence au niveau zéro du champ donne la vitesse du total.

C'est l'un des plus beaux théorèmes de toute la physique, dû à Emmy Noether, et nous ne le démontrerons pas. Mais gardons la grille de lecture, car elle transforme la suite du livre en jeu de piste : chaque fois que notre univers présentera une indifférence — et le graphe en cache une de taille, l'indifférence au *lieu* — nous saurons qu'un trésor conservé l'accompagne. Celui-là s'appellera la quantité de mouvement, et c'est le chapitre VII qui ira le déterrer.

## 7. La troisième condition : la laisse

Notre $E$ se lit sur place et elle est conservée. Reste la troisième condition, celle qui fait d'une loi une garantie : empêche-t-elle le champ de grossir ?

**Ce qu'est une laisse.** Tout tient dans la comparaison de deux équations à deux inconnues. Si $x^2 + y^2 = 1$, alors $x$ et $y$ sont prisonniers : aucun des deux ne peut dépasser $1$, parce que chacun des deux carrés est positif et que leur somme est fixée. Si $x^2 - y^2 = 1$, il n'y a plus de prison : $x$ et $y$ peuvent valoir un million tous les deux, pourvu que leurs carrés se compensent. Une grandeur conservée ne retient le champ que si elle est faite de morceaux *positifs*. Dès qu'un morceau peut devenir négatif, un autre peut grandir d'autant, à total constant : on a un bilan comptable, pas un garde-fou.

Or notre énergie est-elle faite de morceaux positifs ? Le terme de mouvement, oui. Mais le terme de forme est une rugosité *croisée*, et nous venons de le voir valoir $-2$. Il y a donc une vraie question.

**La voir sur deux nœuds.** Reprenons le plus petit univers : deux nœuds, une arête, et le champ $(a, -a)$ — la *bascule*, un nœud en haut, l'autre en bas. L'état tient en deux nombres : l'amplitude d'aujourd'hui, $a$, et celle d'hier, $a'$. Un calcul direct donne son énergie :
$$
E \;=\; (a - a')^2 \;+\; 2c^2\,a\,a' .
$$
Dessinons, dans le plan (hier, aujourd'hui), tous les états qui ont la même énergie. Le champ, quoi qu'il fasse, ne peut pas quitter cette courbe : c'est sa laisse, littéralement.

![Deux nœuds : les états de même énergie, et le chemin que suit le champ (points numérotés par instant). Selon la valeur de $c^2$, la courbe est fermée, et le champ y tourne en rond ; ou ouverte, et il s'en va.](../figures/laisse.png)

Tout est dans ces trois dessins.

- Pour $c^2 = 0{,}5$, la courbe est une **ellipse**. Elle est fermée : le champ en fait le tour, et son amplitude ne dépassera jamais celle du point le plus éloigné. La laisse tient.
- Pour $c^2 = 3$, la courbe est une **hyperbole**. L'énergie est toujours aussi bien conservée — le champ ne quitte pas la courbe — mais la courbe s'en va à l'infini, et le champ avec elle. La laisse est cassée.
- Pour $c^2 = 2$, exactement entre les deux, l'ellipse s'est étirée jusqu'à devenir deux **droites parallèles**. Le champ s'éloigne, mais sans s'emballer : d'un pas régulier.

La différence entre les trois cas, c'est le poids du terme croisé $2c^2\,a\,a'$ face aux carrés. Tant qu'il est assez faible, les carrés l'emportent et la courbe se referme ; trop fort, il gagne.

**Le cas général : où se cache le signe.** Sur un graphe quelconque, on ne peut plus dessiner, mais la même idée s'écrit. Posons la **somme** et la **différence** des deux photographies, $s = u(t) + u(t-1)$ et $d = u(t) - u(t-1)$. L'identité $ab = \tfrac14\bigl[(a+b)^2 - (a-b)^2\bigr]$, appliquée sur chaque arête, transforme la rugosité croisée en deux rugosités ordinaires : $u(t)^\top L\, u(t-1) = \tfrac14\bigl(s^\top L s - d^\top L d\bigr)$. L'énergie devient
$$
E \;=\; \underbrace{\tfrac{c^2}{8}\, s^\top L\, s}_{\text{toujours positif}} \;+\; \tfrac{1}{2}\,\underbrace{\Bigl(\|d\|^2 - \tfrac{c^2}{4}\,d^\top L\,d\Bigr)}_{\text{positif ?}} .
$$
Le premier morceau est une rugosité : positif, sans condition. Le second est la *taille* de $d$ moins un quart de $c^2$ fois sa *rugosité*. Il est positif tant que la rugosité de $d$ ne l'emporte pas sur sa taille. D'où une question très concrète :

> Quelle est la plus grande rugosité que puisse avoir un champ de taille donnée ?

> **À la main.** Pour deux nombres quelconques, $(a-b)^2 \le 2a^2 + 2b^2$ (c'est $(a-b)^2 + (a+b)^2 = 2a^2 + 2b^2$, où l'on a jeté un carré). Appliquons cette inégalité à chaque arête et sommons. Chaque nœud $v$ apparaît une fois par arête qui le touche, c'est-à-dire $\deg(v)$ fois :
> $$d^\top L\,d \;=\; \sum_{\{v,w\}} (d_v - d_w)^2 \;\le\; 2\sum_v \deg(v)\, d_v^2 \;\le\; 2\,\deg_{\max}\,\|d\|^2 .$$
> La rugosité d'un champ ne dépasse jamais $2\deg_{\max}$ fois sa taille. Et l'on voit quand le record est atteint : il faut avoir jeté un carré nul, $a + b = 0$ sur chaque arête, c'est-à-dire un champ qui *change de signe à chaque arête*. Sur la chaîne, c'est le **zigzag** $(\dots, +1, -1, +1, -1, \dots)$, dont la rugosité vaut exactement $4$ fois la taille. Sur deux nœuds, c'est la bascule.

Donnons un nom à ce record : notons $\lambda_{\max}$ la plus grande valeur que puisse prendre le rapport rugosité sur taille, $d^\top L\,d / \|d\|^2$, sur un graphe donné. (Le lecteur qui connaît le théorème spectral aura reconnu la plus grande valeur propre de $L$ ; nous y viendrons au chapitre V, et n'en avons pas besoin ici.) Sur la chaîne, $\lambda_{\max} = 4$ ; sur deux nœuds, $\lambda_{\max} = 2$. La condition devient limpide :
$$
c^2\, \lambda_{\max} \;<\; 4 \;\Longrightarrow\; E \text{ tient le champ en laisse} \;\Longrightarrow\; \text{aucune explosion.}
$$
Sur deux nœuds, cela se lit $c^2 < 2$ : c'est la frontière entre l'ellipse et l'hyperbole. Sur la chaîne, $c < 1$.

**Sur la crête.** L'inégalité est stricte, et ce n'est pas une coquetterie. Exactement sur le seuil, le second morceau s'annule pour le champ le plus rugueux : la laisse existe encore, mais elle a du mou dans une direction, celle du zigzag. Ce sont les deux droites parallèles. Le monde du chapitre III, avec $c = 1$ sur la chaîne, était réglé *exactement* là — et nous en avons vu la trace : le pic posé s'y ouvrait en un zigzag de plus en plus large, sans jamais grossir en hauteur. Pas d'explosion, mais pas de garde-fou non plus. Nous garderons ce monde pour sa simplicité (une bosse y avance d'un cran par pas), en sachant qu'il est sur la crête.

**Au-delà du seuil.** La conservation tient toujours — le théorème du §5 est inconditionnel — mais la laisse est cassée, et l'univers en profite.

> **À la main — l'univers qui explose.** Deux nœuds, $c^2 = 3$, et un souffle au départ : hier, rien ; aujourd'hui, la bascule d'amplitude $0{,}01$.
>
> Le Laplacien de la bascule vaut deux fois elle-même (chaque nœud dépasse l'autre de $2a$). Pour l'amplitude, la règle donne donc $a(t+1) = 2a(t) - a(t-1) - 3 \times 2\,a(t)$, soit
> $$a(t+1) = -4\,a(t) - a(t-1).$$
> Déroulons : $0{,}01 \to -0{,}04 \to 0{,}15 \to -0{,}56 \to 2{,}09 \to -7{,}8 \to 29{,}1 \to -108{,}6 \to 405 \to \dots$ Au douzième pas, l'amplitude dépasse $20\,000$ : elle est multipliée par presque $4$ à chaque pas.
>
> Et l'énergie ? Ici $E = (a - a')^2 + 6\,a\,a'$. Au premier pas : $(0{,}01)^2 + 0 = 0{,}0001$. Au deuxième : $(-0{,}05)^2 + 6 \times (-0{,}04)(0{,}01) = 0{,}0025 - 0{,}0024 = 0{,}0001$. Au troisième : $(0{,}19)^2 + 6 \times (0{,}15)(-0{,}04) = 0{,}0361 - 0{,}0360 = 0{,}0001$. Imperturbable.

![L'explosion sur deux nœuds ($c^2 = 3$), en échelle logarithmique. Le terme de mouvement file vers $+\infty$, le terme de forme vers $-\infty$ (on a tracé sa valeur absolue), et leur somme reste rigoureusement égale à $0{,}0001$.](../figures/explosion.png)

L'univers ne *triche* pas — le bilan est scrupuleusement tenu — mais il *diverge* quand même. C'est le cas que nous annoncions au §1 : une grandeur lisible, conservée au dernier chiffre, et qui ne garantit rien.

> **Verdict final.** Lisible sur place : oui. Conservée : oui. Tient le champ en laisse : **oui, à condition que $c^2\lambda_{\max} < 4$**.

**Deux remarques sur ce seuil.** La première : notre univers n'est digne de confiance que si $c$ respecte un plafond fixé par la *structure du graphe*. Les mondes trop rapides pour leur géométrie sont instables. Un univers qui impose une vitesse limite, notée $c$ de surcroît… Soyons honnêtes : notre plafond est un seuil de *stabilité*, pas un principe de relativité, et l'analogie ne doit pas être poussée trop loin. Mais elle n'est pas creuse non plus. La localité impose déjà à toute information de progresser d'au plus une arête par pas — c'est écrit dans la règle : la valeur d'un nœud demain ne dépend que de ses voisins aujourd'hui. Notre monde possède donc un authentique *cône causal*, et la condition $c \le 1$ sur la chaîne dit en substance que la dynamique ne doit pas prétendre aller plus vite que ce que le tissu de l'univers peut transmettre.

La seconde : ce plafond a fait surgir un personnage — le zigzag, la bascule — qui décide à lui seul de la stabilité du monde entier. Et il a montré un comportement singulier dans notre petit calcul : lancée seule, la bascule est restée une bascule parfaite à tout instant ; seule son *amplitude* a évolué. Une forme qui ne se déforme pas. Retenons cette observation : le chapitre suivant en fera son point de départ.

**Une honnêteté pour finir : le terme de forme enjambe deux instants.** Le lecteur qui connaît la mécanique aura noté que notre énergie potentielle chevauche hier et aujourd'hui, là où la version continue vit à un seul instant. Ce n'est pas une maladresse : c'est la signature d'un monde à temps discret, où les candidats à un seul instant, nous l'avons vu, ne sont pas conservés. Quand le pas de temps devient infime, hier se confond avec aujourd'hui et l'on retrouve la formule habituelle. Les spécialistes du calcul numérique connaissent bien ce phénomène : les bons schémas conservent exactement une énergie « ombre », légèrement décalée de l'énergie continue. La nôtre est de cette famille — sauf qu'ici, personne n'approxime personne : c'est *l'énergie exacte de notre univers*, qui se trouve être discret.

## 8. Où nous en sommes

Nous cherchions un témoin : une grandeur lisible sur l'état présent, conservée, et qui tienne le champ en laisse. Trois suspects ont échoué, chacun utilement. Le total nous a offert en lot de consolation notre première loi de conservation (sa vitesse, que nous soupçonnons d'être une quantité de mouvement). La taille et la rugosité nous ont appris qu'une grandeur qui ne regarde qu'une photographie ne voit pas le mouvement. La balançoire nous a soufflé qu'il fallait une somme forme + mouvement, et l'égalité entre hier et aujourd'hui que le terme de forme devait être *croisé*. Le théorème est tombé : notre univers conserve exactement une quantité, que nous avons méritée avant de la nommer énergie. Et elle le tient en laisse tant qu'il ne va pas trop vite pour son graphe.

Nous pouvons désormais faire confiance à la dynamique. Il est temps de l'explorer en grand. Une évolution quelconque — plusieurs bosses, des collisions, du désordre — semble inextricable : chaque nœud tire sur chaque voisin, tout dépend de tout. Mais nous détenons deux indices convergents. La dynamique est *linéaire* : la somme de deux solutions est une solution — tout état est donc superposition d'états plus simples, si nous savons trouver les briques. Et nous venons de croiser, dans le calcul de l'explosion, un champ qui évolue *sans changer de forme*. Deux doigts pointés vers la même porte :

> Existe-t-il des configurations qui évoluent **sans changer de forme** — des mouvements si simples que la dynamique se contente de les faire respirer sur place ? Et toute évolution, même la plus baroque, ne serait-elle qu'un accord joué sur ces notes-là ?

> **Chapitre suivant — V. Quels sont les objets élémentaires de cette dynamique ?**
> *Où l'univers révèle ses notes de musique.*

## À l'établi — Tenir les comptes de la bosse qui se scinde

*Matériel : le film de l'établi précédent, et une colonne de comptabilité.*

À chaque instant, deux comptes : le **mouvement**, $\tfrac12\sum (\text{aujourd'hui} - \text{hier})^2$, et la **forme**, $\tfrac12\,u(t)^\top L\,u(t{-}1)$.

![](../figures/etabli-energie-0.png){.vignette}

**Instant 0.** Hier $=$ aujourd'hui : mouvement $0$. Forme : la rugosité de $(1,2,1)$ vaut $1+1+1+1 = 4$, dont la moitié : $2$. **Total : $2$.**

![](../figures/etabli-energie-1.png){.vignette}

**Instant 1.** Aujourd'hui $(1,1,0,1,1)$, hier $(0,1,2,1,0)$. Écarts $(1, 0, -2, 0, 1)$, carrés $1 + 4 + 1$ : mouvement $3$. Pour la forme : le Laplacien d'hier vaut $(-1, 0, 2, 0, -1)$ ; multiplié case par case par aujourd'hui : $-2$ ; la moitié : $-1$. **Total : $3 - 1 = 2$.**

![](../figures/etabli-energie-2.png){.vignette}

**Instant 2.** Écarts $(1, 0, -1, 0, -1, 0, 1)$ : mouvement $2$. Forme : $0$ (faites-le). **Total : $2$.**

![Les deux comptes, instant par instant. Ils varient beaucoup ; leur somme (losanges) ne bouge pas.](../figures/etabli-energie-bilan.png){width=72%}

**Ce qu'on a vu.** Le mouvement passe de $0$ à $3$, mais le total est rivé à $2$. Et regardez l'instant 1 : le terme de forme y est **négatif**. Ce n'est pas une erreur ; c'est précisément ce que le §7 surveille. Tant que $c$ ne dépasse pas $1$, il ne peut pas descendre assez bas pour laisser le mouvement enfler sans limite.

**À essayer.** Refaites les comptes sur les deux nœuds du §7, mais avec $c^2 = 2$ : exactement sur le seuil ($2 \times 2 = 4$). La bascule obéit alors à $a(t+1) = -2\,a(t) - a(t-1)$ ; partez de $0$ puis $0{,}01$. Ni oscillation sage, ni explosion : l'amplitude grandit *en ligne droite*, et l'énergie, qui vaut ici $(a + a')^2$, ne s'en aperçoit pas. C'est le mou dans la laisse.
