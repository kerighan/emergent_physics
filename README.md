# Une physique à partir de rien

Un livre qui reconstruit la mécanique (Newton, puis Einstein, puis la moitié
ondulatoire des quanta) à partir d'un graphe nu. Le texte est dans
`chapters/chN.md` ; tout le reste se fabrique.

## Fabriquer le livre

    make            # ou : python3 -m livre           → livre.pdf
    make figures    # rejoue toutes les simulations, puis le PDF
    make cours      # ajoute les feuilles d'exercices → cours.pdf
    make blender    # rend les maquettes des établis avec Blender, puis le PDF
    python3 -m livre 7 8        # seulement certains chapitres (épreuve rapide)

Il faut Python (numpy, matplotlib) et [tectonic](https://tectonic-typesetting.github.io)
(`conda install -c conda-forge tectonic`, ou chemin dans la variable `TECTONIC`).

## Comment c'est rangé

| fichier | rôle |
|---|---|
| `chapters/chN.md` | le texte, en Markdown (dialecte ci-dessous) |
| `livre/sim.py` | le laboratoire : la règle sur graphe, l'énergie, l'élan, les paquets, le kink |
| `livre/figures.py` | une fonction par figure ; chacune rejoue son expérience |
| `livre/relief.py` | le rendu « maquette » : piliers en perspective, vues « histoire » |
| `livre/etablis.py` | les films des sections « À l'établi » (une image par geste) |
| `livre/md2tex.py`, `gabarit.tex`, `build.py` | Markdown → LaTeX → PDF |
| `figures/nombres.json` | **tous les nombres cités dans le texte**, tels que sortis des simulations |
| `livre.json` | titre, sous-titre, auteur, exergue |

Règle d'or : aucun nombre du texte n'est tapé de tête. Si l'on change une
expérience, on relance `python3 -m livre.figures <nom>` et on reporte les
valeurs de `nombres.json`.

## Le dialecte Markdown

    # Chapitre VII — Titre            ouverture de chapitre
    ## 3. Titre de section            section numérotée
    ## À l'établi — Titre             l'atelier de fin de chapitre

    > **Question.** …                 la question du chapitre (sous le titre)
    > **À la main — titre.** …        calcul faisable au crayon
    > **Expérience.** …               résultat de simulation
    > **Admis (nom).** …              théorème non démontré
    > **Le déclic.** …                l'idée à retenir
    > **Définition / Théorème / Proposition (nom).** …
    > **Chapitre suivant — VIII. Titre**
    > *phrase d'accroche*

    ![Légende](../figures/nom.png)                 figure numérotée
    ![Légende](../figures/nom.png){width=80%}      … plus étroite
    ![](../figures/nom.png){.vignette}             image à gauche, le paragraphe suivant à droite
    ![](../figures/nom.png){.bande}                bandeau pleine largeur, sans légende

Les deux dernières formes servent aux films des établis : un geste, une image.

## Ajouter une figure en relief

    from livre import rendu as R
    pos, liens = R.chaine(9)                  # ou R.anneau(8), R.grille(7, 7), ou vos positions
    R.scene(ax, pos, valeurs, liens, hier=valeurs_hier)     # piliers + fantômes d'hier
    R.histoire(ax, [u0, u1, u2, …])                         # une tranche par instant

Une scène n'est que (positions, liens, valeurs) : `livre/rendu.py` la confie à l'un
des deux moteurs, sans toucher aux chapitres.

- **Dessin vectoriel** (par défaut) : `livre/relief.py`, en matplotlib.
- **Blender** (`make blender`, ou `python3 -m livre --blender`) : `livre/blender_scene.py`,
  lancé sans interface. Les valeurs deviennent des piles de jetons (`jeton=` fixe la
  valeur d'un jeton) sur une table blanche ; les chiffres restent vectoriels, posés
  par-dessus. Le binaire se cherche dans `BLENDER`, puis dans le `PATH`. Chaque scène
  est mise en cache dans `figures/.blender/` : seules les scènes modifiées sont
  recalculées (comptez un quart d'heure la première fois). Les réglages de style sont
  en tête de `blender_scene.py` ; après un changement, augmenter `VERSION` dans
  `rendu.py` pour invalider le cache.

Pour revenir au dessin vectoriel : `python3 -m livre.figures etabli`.
