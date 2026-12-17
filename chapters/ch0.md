# Prologue — Peut-on reconstruire la physique ?

## Si l'on effaçait toute la géométrie

Supposons que nous ayons le droit de reconstruire l'Univers depuis zéro.

Interdiction d'utiliser les lois de Newton, celles d'Einstein, ou celles de la mécanique quantique. Interdiction, même, de supposer que l'espace ressemble à celui que nous connaissons. Nous allons être plus radicaux encore : nous effaçons **presque toute la géométrie**.

Plus de coordonnées. Plus de distances. Plus d'angles. Plus de droites. Plus de vecteurs. Plus de vitesse. Plus de masse. Plus d'énergie.

Il ne reste qu'une immense collection de points, reliés entre eux. Et chaque point ne sait répondre qu'à une seule question :

> **« Quels sont mes voisins ? »**

![Tout ce que sait un point : la liste de ses voisins. Les positions sur la page ne servent qu'à dessiner ; on pourrait déplacer les points à volonté sans rien changer au monde, tant que l'on conserve les liens.](../figures/reseau.png)

C'est tout. Aucun point ne connaît sa position, car il n'y a pas de position. Aucun ne connaît sa distance à un autre, car il n'y a pas de distance. Il n'y a que ce tissu de relations : *qui touche qui*.

À première vue, la situation paraît désespérée. Comment parler de mouvement lorsqu'il n'existe plus de direction ? Comment définir une vitesse lorsqu'il n'existe plus de distance ? Comment parler d'une force lorsqu'il n'existe plus de trajectoire ? Toute la physique semble s'être évaporée avec la géométrie.

Pourtant une question demeure, et c'est elle qui guide ce livre :

> Était-ce réellement la géométrie qui portait la physique ? Ou bien les lois physiques sont-elles plus profondes que les coordonnées dont nous nous servons d'habitude pour les décrire ?

## Une reconstruction, pas une présentation

Dans la plupart des cours, les concepts arrivent dans un ordre historique ou pratique : on définit l'énergie, puis la quantité de mouvement, puis les forces, puis les ondes, puis les particules. Chaque objet est présenté parce qu'il *existe* et qu'il faudra bien s'en servir.

Nous ferons exactement l'inverse.

Nous partirons d'un monde où **aucun** de ces concepts n'existe. À chaque étape, nous nous heurterons à une difficulté concrète. Nous chercherons alors la structure mathématique **la plus simple** capable de la résoudre. Si elle fonctionne, nous continuons ; sinon, nous l'abandonnons et nous comprenons pourquoi.

La règle est stricte : nous ne chercherons jamais à retrouver un concept familier *parce que nous savons qu'il existe*. Nous chercherons seulement à résoudre le problème qui se pose. Si, chemin faisant, apparaissent une inertie, une énergie, une masse, ou même des particules, ce sera parce que notre univers en aura **eu besoin** — et non parce que nous les aurons glissées d'avance dans les hypothèses.

C'est une contrainte inconfortable. C'est aussi ce qui rendra chaque découverte convaincante : quand un concept surgira, il sera *forcé*, pas invité.

## Les règles du jeu

Notre univers obéira à très peu de contraintes, mais elles seront intransigeantes.

**Localité.** Un point n'interagit qu'avec ses voisins. Aucune information ne peut apparaître spontanément à distance ; toute influence doit se propager de proche en proche.

**Homogénéité.** Les mêmes lois s'appliquent partout. Aucun point n'est privilégié : la règle qui gouverne un point doit être la même que celle qui gouverne tous les autres.

**Parcimonie.** À chaque bifurcation, lorsque plusieurs constructions sont possibles, nous retenons la plus pauvre — celle qui suppose le moins. Ce n'est pas un principe esthétique : c'est ce qui garantit que ce que nous obtiendrons aura vraiment été *imposé*, et non choisi en douce.

## Ce que nous ne savons pas encore faire

Au seuil de ce livre, aucune des questions suivantes n'a de réponse. C'est le programme :

- Peut-on définir un mouvement sans coordonnées ?
- Peut-on continuer *tout droit* là où il n'existe pas de droite ?
- Une notion de vitesse peut-elle émerger d'une simple mémoire ?
- Existe-t-il une quantité que notre univers ne puisse ni créer ni détruire ?
- Les objets élémentaires sont-ils des points, ou des ondes ?
- Une force peut-elle apparaître sans espace euclidien ?
- Pourquoi certaines structures se comportent-elles comme des particules ?

Nous ne supposerons aucune de ces réponses. Nous allons les découvrir — ou découvrir qu'elles n'existent pas.

## Comment lire ce livre

Un résultat de physique peut s'établir de trois manières, et il importe de toujours savoir laquelle on a sous les yeux. Ce livre les distingue par trois encadrés, auxquels s'ajoute un atelier en fin de chapitre.

> **À la main.** Un calcul que l'on peut refaire au crayon, sur trois ou quatre nœuds, sans rien admettre. C'est le cœur du livre : aucune formule générale n'y est énoncée avant d'avoir été *vue* fonctionner sur un exemple minuscule.

> **Expérience.** Un résultat obtenu en laissant tourner la règle sur ordinateur. Ce n'est pas une preuve, c'est une observation — mais elle est reproductible : chaque expérience est rejouée par le programme qui accompagne le livre, et chaque nombre cité en sort.

> **À l'établi.** Chaque chapitre se termine par un atelier : un objet minuscule — une bosse sur dix cases, quatre nœuds en rond, deux aiguilles — qu'on fait évoluer soi-même, image par image, avec du papier quadrillé ou une poignée de jetons. Ne les sautez pas : c'est là que les formules cessent d'être des formules.

> **Admis.** Un théorème dont la démonstration complète nous entraînerait trop loin. Nous dirons alors franchement que nous l'admettons, d'où il vient, et pourquoi il est raisonnable d'y croire.

Tout le reste — c'est-à-dire l'essentiel — est démontré dans le texte. Lorsqu'un calcul est annoncé comme « court », il est écrit en entier.

## Le nom de la chose

La structure que nous venons de décrire — des points, et pour chaque point la seule donnée de ses voisins — porte un nom en mathématiques : c'est un **graphe**. Un ensemble de sommets $V$, et un ensemble d'arêtes $E$ qui disent quels sommets sont voisins. Rien de plus : pas de longueur d'arête, pas de position des sommets, pas d'orientation privilégiée.

Nous avons introduit l'idée avant le mot, et c'est délibéré. Ce livre n'est pas un cours sur la théorie des graphes ; c'est une tentative de faire naître la physique à partir du strict minimum. Le graphe n'est que le décor le plus pauvre que nous ayons su imaginer. Toute la question est de savoir ce qu'on peut y bâtir.

## Un dernier avertissement

Ce livre ne cherche pas à reconstruire *exactement* notre Univers. Il pose une question plus fondamentale :

> Quelle est la plus petite quantité de structure nécessaire pour que des lois physiques puissent émerger ?

Peut-être verrons-nous apparaître une mécanique proche de celle de Newton. Peut-être des ondes surgiront-elles d'elles-mêmes. Peut-être certaines idées rappelleront-elles la mécanique quantique. Mais nous ne partirons jamais de ces théories. Nous partirons d'un réseau de relations, et de rien d'autre. Et nous verrons jusqu'où cette seule idée peut nous mener.