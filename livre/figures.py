"""Toutes les figures du livre, et les nombres cités dans le texte.

    python -m livre.figures            # tout régénérer
    python -m livre.figures chute gap  # seulement certaines figures

Chaque fonction `fig_xxx` rejoue une expérience avec `sim.py`, enregistre
`figures/xxx.pdf` (pour le livre) et `figures/xxx.png` (pour l'aperçu
Markdown), et peut renvoyer un dictionnaire de nombres : ils sont rassemblés
dans `figures/nombres.json`, où l'on peut vérifier chaque valeur du texte.
"""
import json
import logging
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

from . import sim

logging.getLogger("fontTools").setLevel(logging.ERROR)

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "figures"

# ------------------------------------------------------------------- style
ENCRE, BLEU, ORANGE, VERT, ROUGE, GRIS, PALE = (
    "#22303C", "#1F5A8A", "#D9822B", "#3E8E6E", "#B5413A", "#8A949E", "#DCE3EA")
LARGEUR = 5.3  # pouces : la largeur du texte dans le livre

plt.rcParams.update({
    "font.family": ["Linux Libertine O", "DejaVu Serif"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Linux Libertine O",
    "mathtext.it": "Linux Libertine O:italic",
    "mathtext.bf": "Linux Libertine O:bold",
    "mathtext.cal": "Linux Libertine O:italic",
    "font.size": 9.5, "axes.titlesize": 9.5, "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "legend.fontsize": 8.5,
    "axes.edgecolor": GRIS, "axes.labelcolor": ENCRE, "text.color": ENCRE,
    "xtick.color": GRIS, "ytick.color": GRIS,
    "xtick.labelcolor": ENCRE, "ytick.labelcolor": ENCRE,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "lines.linewidth": 1.4,
    "figure.dpi": 150, "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
    "axes.unicode_minus": True, "pdf.fonttype": 42,
})

FIGURES = {}


def figure(f):
    FIGURES[f.__name__[4:].replace("_", "-")] = f
    return f


MAQUETTES = set()    # les figures dessinées en maquette (rendu.py) : celles que --blender refait


def maquette(f):
    MAQUETTES.add(f.__name__[4:].replace("_", "-"))
    return figure(f)


def enregistrer(fig, nom):
    SORTIE.mkdir(exist_ok=True)
    fig.savefig(SORTIE / f"{nom}.pdf")
    fig.savefig(SORTIE / f"{nom}.png", dpi=200)
    plt.close(fig)


def tiges(ax, x, y, couleur=BLEU, base=0.0, taille=4.5, vide=False, **kw):
    """Un champ sur la chaîne : un point par nœud, une tige pour sa valeur."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ax.vlines(x, base, base + y, color=couleur, lw=1.3, alpha=0.9, **kw)
    ax.plot(x, base + y, "o", ms=taille, color=couleur,
            mfc="white" if vide else couleur, mew=1.1, **kw)


def chaine(ax, x, base=0.0):
    """La ligne des nœuds (le graphe lui-même)."""
    ax.plot(x, np.full(len(x), base), "-", color=PALE, lw=1.0, zorder=0)
    ax.plot(x, np.full(len(x), base), "o", color=PALE, ms=2.5, zorder=0)


def nu(ax):
    ax.set_xticks([]), ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def dessiner_graphe(ax, pos, aretes, valeurs=None, taille=160, cmap="RdBu_r",
                    vmax=None, etiquettes=None, couleur=BLEU):
    seg = [(pos[a], pos[b]) for a, b in aretes]
    ax.add_collection(LineCollection(seg, colors=GRIS, linewidths=0.9, zorder=1))
    kw = dict(s=taille, zorder=2, edgecolors=ENCRE, linewidths=0.7)
    if valeurs is None:
        ax.scatter(pos[:, 0], pos[:, 1], c=couleur, **kw)
    else:
        vmax = vmax or np.abs(valeurs).max()
        ax.scatter(pos[:, 0], pos[:, 1], c=valeurs, cmap=cmap, vmin=-vmax, vmax=vmax, **kw)
    if etiquettes is not None:
        for p, e in zip(pos, etiquettes):
            ax.text(p[0], p[1], e, ha="center", va="center", fontsize=8.5, zorder=3)
    ax.set_aspect("equal")
    ax.margins(0.12)
    nu(ax)


def graphe_geometrique(n, rayon, graine):
    rng = np.random.default_rng(graine)
    pos = rng.uniform(0, 1, (n, 2))
    d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
    aretes = [(i, j) for i in range(n) for j in range(i + 1, n) if d[i, j] < rayon]
    return pos, aretes


# =================================================================== Prologue
@figure
def fig_couverture():
    pos, aretes = graphe_geometrique(260, 0.105, 7)
    pos[:, 0] *= 1.5
    fig, ax = plt.subplots(figsize=(6, 4))
    L = sim.laplacien(aretes, len(pos))
    val, vec = np.linalg.eigh(L + 1e-9 * np.eye(len(pos)))
    mode = vec[:, 7]
    seg = [(pos[a], pos[b]) for a, b in aretes]
    ax.add_collection(LineCollection(seg, colors=BLEU, linewidths=0.5, alpha=0.45))
    ax.scatter(pos[:, 0], pos[:, 1], c=mode, cmap="RdYlBu_r", s=16,
               vmin=-np.abs(mode).max(), vmax=np.abs(mode).max(),
               edgecolors=ENCRE, linewidths=0.3, zorder=2)
    ax.set_aspect("equal"), nu(ax)
    enregistrer(fig, "couverture")


@figure
def fig_reseau():
    pos, aretes = graphe_geometrique(46, 0.24, 3)
    garde = sorted({i for e in aretes for i in e})
    renum = {a: i for i, a in enumerate(garde)}
    pos, aretes = pos[garde], [(renum[a], renum[b]) for a, b in aretes]
    pos[:, 0] *= 1.9
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.5))
    v = renum[17]
    voisins = [b if a == v else a for a, b in aretes if v in (a, b)]
    couleurs = np.array([PALE] * len(pos), dtype=object)
    couleurs[voisins] = BLEU
    couleurs[v] = ORANGE
    seg = [(pos[a], pos[b]) for a, b in aretes]
    ax.add_collection(LineCollection(seg, colors=[
        ENCRE if v in (a, b) else PALE for a, b in aretes], linewidths=[
        1.4 if v in (a, b) else 0.8 for a, b in aretes], zorder=1))
    ax.scatter(pos[:, 0], pos[:, 1], c=list(couleurs), s=70, edgecolors=GRIS,
               linewidths=0.6, zorder=2)
    ax.annotate("un point", pos[v], xytext=(pos[v][0] + 0.22, pos[v][1] + 0.2),
                arrowprops=dict(arrowstyle="-", color=ENCRE, lw=0.6), color=ORANGE)
    ax.set_aspect("equal"), ax.margins(0.06), nu(ax)
    enregistrer(fig, "reseau")


# ================================================================= Chapitre I
@maquette
def fig_laplacien_local():
    pos = np.array([[0, 0], [-1.1, 0.7], [-0.9, -0.9], [1.2, 0.5], [1.0, -1.0],
                    [2.3, -0.2], [-2.1, -0.1]])
    aretes = [(0, 1), (0, 2), (0, 3), (3, 5), (4, 5), (1, 6), (2, 6), (2, 4)]
    u = np.array([5, 2, 3, 4, 1, 2, 0])
    from . import rendu as R
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.3), gridspec_kw=dict(width_ratios=[1.35, 1]))
    R.scene(axs[0], pos, u, aretes, h=0.3, r=0.3, couleurs=[ORANGE, BLEU, BLEU, BLEU, GRIS, GRIS, GRIS],
            taille=9)
    ax = axs[1]
    nu(ax)
    lignes = [(r"$(\mathcal{L}u)_v=\sum_{w\sim v}(u_v-u_w)$", ENCRE),
              (r"$=(5-2)+(5-3)+(5-4)$", ENCRE),
              (r"$=3\cdot 5-(2+3+4)$", ENCRE),
              (r"$=6$", ORANGE),
              ("$v$ dépasse ses voisins de 6 au total", GRIS)]
    for i, (t, c) in enumerate(lignes):
        ax.text(0.0, 0.92 - 0.2 * i, t, transform=ax.transAxes, fontsize=10.5 if i < 4 else 9, color=c)
    enregistrer(fig, "laplacien-local")
    return {"Lu_v": int(3 * 5 - 9)}


@maquette
def fig_trois_lectures():
    n = np.arange(-4, 5)
    champs = [("champ plat", np.full(9, 2.0)),
              ("pic", np.where(n == 0, 3.0, 0.0)),
              ("rampe", 1.0 * (n + 4))]
    from . import rendu as R
    fig, axs = plt.subplots(2, 3, figsize=(LARGEUR, 2.5), gridspec_kw=dict(height_ratios=[1, 1.1], hspace=0.12, wspace=0.03))
    pos, liens = R.chaine(9, -4)
    titres = ["champ plat (2 partout)", "pic (hauteur 3)", "rampe (1 de plus par cran)"]
    bas = [r"$\mathcal{L}u$ : 0 partout", r"$\mathcal{L}u$ : $+6$ au sommet, $-3$ à côté", r"$\mathcal{L}u$ : 0 à l'intérieur"]
    for j, (titre, u) in enumerate(champs):
        Lu = sim.lap_anneau(u)
        Lu[0] = Lu[-1] = 0                       # les deux bouts n'ont qu'un voisin : on ne les lit pas
        R.scene(axs[0, j], pos, u, liens, h=0.26, r=0.33, etiquettes=False, titre=titres[j])     # un jeton = 1
        R.scene(axs[1, j], pos, Lu, liens, h=0.2, r=0.33, couleurs=[ORANGE if v >= 0 else ROUGE for v in Lu])
        axs[1, j].set_title(bas[j], fontsize=8.5, pad=9)
    fig.subplots_adjust(0, 0, 1, 0.93)
    enregistrer(fig, "trois-lectures")


# ================================================================ Chapitre II
@maquette
def fig_diffusion():
    N = 61
    n = np.arange(N) - N // 2
    u = np.zeros(N)
    u[N // 2 - 1:N // 2 + 2] = [1, 2, 1]
    instants = [0, 1, 2, 6, 20]
    from . import rendu as R
    fig, axs = plt.subplots(1, len(instants), figsize=(LARGEUR, 1.3))
    etats, t = {}, 0
    while t <= max(instants):
        if t in instants:
            etats[t] = u.copy()
        u, t = sim.pas_diffusion(u), t + 1
    m = np.abs(n) <= 6
    pos, liens = R.chaine(int(m.sum()), -6)
    for ax, t in zip(axs, instants):
        R.scene(ax, pos, etats[t][m], liens, h=1.3, r=0.36, etiquettes=False, jeton=0.25, titre=f"$t={t}$",
                zlim=(0, 2))
    fig.subplots_adjust(0, 0, 1, 0.88, wspace=0.02)
    enregistrer(fig, "diffusion")
    return {"t1": etats[1][N // 2 - 3:N // 2 + 4].tolist(),
            "t2": etats[2][N // 2 - 3:N // 2 + 4].tolist(),
            "somme": [float(e.sum()) for e in etats.values()]}


@figure
def fig_marche_aleatoire():
    rng = np.random.default_rng(4)
    T = 400
    t = np.arange(T + 1)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.3))
    for i in range(14):
        x = np.concatenate([[0], np.cumsum(rng.choice([-1, 1], T))])
        ax.plot(t, x, color=BLEU, lw=0.6, alpha=0.45)
    ax.plot(t, np.sqrt(t), color=ORANGE, lw=1.6)
    ax.plot(t, -np.sqrt(t), color=ORANGE, lw=1.6)
    ax.plot(t[:61], t[:61], color=ENCRE, lw=1.4, ls="--")
    ax.text(64, 58, "mobile balistique : distance $= t$", color=ENCRE, fontsize=9, va="center")
    ax.text(405, 21, r"$\sqrt{t}$", color=ORANGE, fontsize=10)
    ax.text(250, -52, "quatorze marches aléatoires", color=BLEU, fontsize=9)
    ax.set_xlabel("temps $t$"), ax.set_ylabel("position")
    ax.set_ylim(-62, 66), ax.set_xlim(0, 430)
    enregistrer(fig, "marche-aleatoire")


def pochoir(ax, rangees, cible, termes, calcul, titre=None):
    """Comment une règle fabrique UN nœud de demain.

    rangees : [(nom, valeurs, couleur)], la plus ancienne en haut ; la dernière ligne (demain) est vide
    cible   : indice du nœud fabriqué ;  termes : [(rangée, décalage, signe affiché, courbure)]
    calcul  : la ligne d'arithmétique écrite dessous."""
    from matplotlib.patches import Circle, FancyArrowPatch
    N, R0 = len(rangees[0][1]), 0.33
    ys = [1.45 * (len(rangees) - k) for k in range(len(rangees) + 1)]      # la dernière cote : demain
    for (nom, val, coul), y in zip(rangees, ys):
        ax.plot([0, N - 1], [y, y], color=PALE, lw=1, zorder=0)
        for i, v in enumerate(val):
            plein = abs(v) > 1e-9
            ax.add_patch(Circle((i, y), R0, fc=coul if plein else "white", ec=coul if plein else PALE, lw=1, zorder=2))
            ax.text(i, y - 0.02, fraction_tex(v), ha="center", va="center", fontsize=8.5, zorder=3,
                    color="white" if plein else GRIS)
        ax.text(-0.75, y, nom, ha="right", va="center", fontsize=8.5, color=coul)
    y = ys[-1]
    ax.plot([0, N - 1], [y, y], color=PALE, lw=1, zorder=0)
    for i in range(N):
        if i != cible:
            ax.add_patch(Circle((i, y), R0, fc="white", ec=PALE, lw=1, ls=(0, (2, 2)), zorder=2))
    ax.text(-0.75, y, "demain", ha="right", va="center", fontsize=8.5, color=VERT)
    total = 0.0
    for k, dec, signe, courbure in termes:
        nom, val, coul = rangees[k]
        total += float(signe.replace("−", "-").replace("½", "0.5").replace("+", "") or 1) * val[cible + dec] \
            if signe not in ("+", "−") else (1 if signe == "+" else -1) * val[cible + dec]
        ax.add_patch(FancyArrowPatch((cible + dec, ys[k] - R0), (cible + 0.12 * dec, y + R0 * 1.12),
                                     connectionstyle=f"arc3,rad={courbure}", arrowstyle="-|>", mutation_scale=9,
                                     color=coul, lw=1.3, zorder=1))
        if dec:
            xm, ym = cible + 0.5 * dec + 0.42 * np.sign(dec), (ys[k] + y) / 2 - 0.08
        else:
            xm, ym = cible + 0.42, (ys[k] + ys[k + 1]) / 2
        ax.text(xm, ym, signe, ha="center", va="center", fontsize=10.5, color=coul, fontweight="bold")
    ax.add_patch(Circle((cible, y), R0 * 1.12, fc=VERT, ec=VERT, zorder=2))
    ax.text(cible, y - 0.02, fraction_tex(total), ha="center", va="center", fontsize=9, color="white",
            fontweight="bold", zorder=3)
    ax.text((N - 1) / 2, y - 0.95, calcul, ha="center", va="center", fontsize=9.5, color=ENCRE)
    if titre:
        ax.set_title(titre, fontsize=9.5)
    ax.set_xlim(-2.3, N - 0.4), ax.set_ylim(y - 1.35, ys[0] + 0.6), ax.set_aspect("equal"), nu(ax)
    return total


def fraction_tex(v):
    from fractions import Fraction
    f = Fraction(float(v)).limit_denominator(16)
    if f.denominator == 1:
        return str(f.numerator).replace("-", "−")
    return f"{f.numerator}/{f.denominator}".replace("-", "−")


@figure
def fig_fabrique_diffusion():
    u = np.array([0, 0, 1, 2, 1, 0, 0], float)
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 1.75))
    r1 = pochoir(axs[0], [("aujourd'hui", u, BLEU)], 3, [(0, -1, "½", 0), (0, 1, "½", 0)],
                 r"$\frac{1}{2}\cdot 1+\frac{1}{2}\cdot 1 = 1$", "le sommet")
    r2 = pochoir(axs[1], [("aujourd'hui", u, BLEU)], 4, [(0, -1, "½", 0), (0, 1, "½", 0)],
                 r"$\frac{1}{2}\cdot 2+\frac{1}{2}\cdot 0 = 1$", "le flanc droit")
    fig.subplots_adjust(0.02, 0, 1, 0.9, wspace=0.05)
    enregistrer(fig, "fabrique-diffusion")
    return {"sommet": r1, "flanc": r2}


@figure
def fig_bosse_poussee():
    """La bosse asymétrique (1, 2, 3) après un pas de diffusion : le centre de gravité n'a pas bougé."""
    from matplotlib.patches import Circle
    n = np.arange(-3, 4)
    u0 = np.array([0, 0, 1, 2, 3, 0, 0], float)
    u1 = np.array([0, 0.5, 1, 2, 1, 1.5, 0])
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.8, 1.9))
    bary = []
    for y, u, nom, coul in ((1.6, u0, "aujourd'hui", BLEU), (0.0, u1, "demain", VERT)):
        ax.plot([n[0], n[-1]], [y, y], color=PALE, lw=1, zorder=0)
        for x, v in zip(n, u):
            plein = v > 0
            ax.add_patch(Circle((x, y), 0.14 + 0.1 * v if plein else 0.2, fc=coul if plein else "white",
                                ec=coul if plein else PALE, lw=1, zorder=2))
            ax.text(x, y - 0.02, fraction_tex(v), ha="center", va="center", fontsize=8.5, zorder=3,
                    color="white" if plein else GRIS)
        ax.text(n[0] - 0.7, y, nom, ha="right", va="center", fontsize=8.5, color=coul)
        X = float((n * u).sum() / u.sum())
        bary.append(X)
        ax.plot([X], [y - 0.62], marker="^", color=ORANGE, ms=7, zorder=3)
    ax.plot([bary[0], bary[0]], [-0.62, 1.6 - 0.62], color=ORANGE, lw=0.8, ls=":", zorder=1)
    ax.text(bary[0] + 0.25, -0.68, "centre de gravité : il n'a pas bougé", color=ORANGE, fontsize=8.5, va="center")
    for x in n:
        ax.text(x, 2.25, str(x).replace("-", "−"), ha="center", fontsize=7.5, color=GRIS)
    ax.text(n[0] - 0.7, 2.25, "nœud", ha="right", fontsize=7.5, color=GRIS)
    ax.set_xlim(n[0] - 2.6, n[-1] + 0.6), ax.set_ylim(-1.0, 2.6), ax.set_aspect("equal"), nu(ax)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, "bosse-poussee")
    return {"barycentres": bary, "totaux": [float(u0.sum()), float(u1.sum())],
            "verif": float(np.abs(sim.pas_diffusion(u0) - u1).max())}


@figure
def fig_remonter():
    """Retrouver hier : une inconnue par équation si le Laplacien ne touche pas hier, trois sinon."""
    from matplotlib.patches import Circle, FancyBboxPatch
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.35))
    N, cible, R0 = 7, 3, 0.33
    for ax, impliques, titre, bilan in (
            (axs[0], [3], r"$\delta = 0$", "une équation, une inconnue :\nune division, et c'est fini"),
            (axs[1], [2, 3, 4], r"$\delta \neq 0$", "une équation, trois inconnues :\nil faut demander aux voisins…")):
        for y, nom, coul in ((2.9, "hier", ORANGE), (1.45, "aujourd'hui", BLEU), (0.0, "demain", VERT)):
            ax.plot([0, N - 1], [y, y], color=PALE, lw=1, zorder=0)
            ax.text(-0.75, y, nom, ha="right", va="center", fontsize=8.5, color=coul)
            for i in range(N):
                if nom == "hier":
                    dedans = i in impliques
                    ax.add_patch(Circle((i, y), R0, fc=ORANGE if dedans else "white", ec=ORANGE if dedans else PALE,
                                        lw=1, zorder=2))
                    ax.text(i, y - 0.02, "?", ha="center", va="center", fontsize=9, zorder=3,
                            color="white" if dedans else GRIS, fontweight="bold")
                else:
                    ax.add_patch(Circle((i, y), R0, fc=PALE, ec=PALE, lw=1, zorder=2))
        ax.text(N - 0.45, 0.72, "connus", ha="left", va="center", fontsize=8, color=GRIS, rotation=90)
        x0, x1 = min(impliques) - 0.5, max(impliques) + 0.5
        ax.add_patch(FancyBboxPatch((x0, 2.9 - 0.5), x1 - x0, 1.0, boxstyle="round,pad=0.02,rounding_size=0.25",
                                    fc="none", ec=ORANGE, lw=1.1, zorder=4))
        ax.text(cible, 3.62, "dans l'équation du nœud du milieu", ha="center", va="bottom", fontsize=8,
                color=ORANGE)
        if len(impliques) > 1:
            for sens in (-1, 1):
                ax.annotate("", xy=(cible + sens * 3.1, 2.2), xytext=(cible + sens * 1.75, 2.2),
                            arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.9))
            ax.text(cible, 2.2, "et ainsi de suite", ha="center", va="center", fontsize=7.5, color=GRIS)
        ax.text((N - 1) / 2, -0.95, bilan, ha="center", va="center", fontsize=8.5, color=ENCRE)
        ax.set_title(titre, fontsize=10)
        ax.set_xlim(-2.4, N + 0.1), ax.set_ylim(-1.5, 4.1), ax.set_aspect("equal"), nu(ax)
    fig.subplots_adjust(0.02, 0, 1, 0.92, wspace=0.05)
    enregistrer(fig, "remonter")


def _voyageurs(nom, n, f, g, instants, hauteur):
    """Trois rangées par instant : le profil qui part à gauche, celui qui part à droite, leur somme."""
    from matplotlib.patches import Circle
    span = n[-1] - n[0] + 1.6
    fig, axs = plt.subplots(1, len(instants), figsize=(LARGEUR, hauteur),
                            gridspec_kw=dict(width_ratios=[span + 4.8] + [span] * (len(instants) - 1)))
    sommes = []
    for ax, t in zip(axs, instants):
        droite = np.array([f(x - t) for x in n], float)
        gauche = np.array([g(x + t) for x in n], float)
        rangs = [("part à gauche", gauche, ORANGE), ("part à droite", droite, VERT), ("ce qu'on voit", gauche + droite, BLEU)]
        for k, (etiq, val, coul) in enumerate(rangs):
            y = -1.25 * k - (0.35 if k == 2 else 0)
            ax.plot([n[0], n[-1]], [y, y], color=PALE, lw=0.8, zorder=0)
            for x, v in zip(n, val):
                if abs(v) < 1e-9:
                    ax.add_patch(Circle((x, y), 0.1, fc=PALE, ec="none", zorder=2))
                    continue
                c = coul if v > 0 else ROUGE
                ax.add_patch(Circle((x, y), 0.4, fc=c, ec=c, zorder=2))
                ax.text(x, y - 0.03, fraction_tex(v), ha="center", va="center", fontsize=8, color="white", zorder=3)
            if t == instants[0]:
                ax.text(n[0] - 0.9, y, etiq, ha="right", va="center", fontsize=8, color=coul)
        ax.plot([n[0] - 0.4, n[-1] + 0.4], [-2.02, -2.02], color=GRIS, lw=0.6)
        ax.set_title(f"$t={t}$", fontsize=9)
        ax.set_xlim(n[0] - (5.6 if t == instants[0] else 0.8), n[-1] + 0.8), ax.set_ylim(-3.4, 0.7)
        ax.set_aspect("equal"), nu(ax)
        sommes.append((gauche + droite).tolist())
    fig.subplots_adjust(0, 0, 1, 0.9, wspace=0.02)
    enregistrer(fig, nom)
    return sommes


def _film_c1(u, um, pas):
    etats = [u.copy()]
    for _ in range(pas):
        v = np.zeros_like(u)
        v[1:-1] = u[:-2] + u[2:] - um[1:-1]
        u, um = v, u
        etats.append(u.copy())
    return etats


@figure
def fig_deux_voyageurs():
    """La bosse (1,2,1) posée sans lancée = (1,1,0) qui part à gauche + (0,1,1) qui part à droite."""
    n = np.arange(-3, 4)
    f = lambda x: 1.0 if x in (0, 1) else 0.0
    g = lambda x: 1.0 if x in (-1, 0) else 0.0
    sommes = _voyageurs("deux-voyageurs", n, f, g, [0, 1, 2], 2.0)
    u = np.zeros(21)
    u[9:12] = [1, 2, 1]
    film = _film_c1(u, u.copy(), 2)
    ecart = max(float(np.abs(np.array(s_) - e[7:14]).max()) for s_, e in zip(sommes, film))
    return {"sommes": sommes, "ecart avec la règle": ecart}


@figure
def fig_pic_zigzag():
    """Le pic posé sans lancée : deux traînes en zigzag qui s'annulent partout sauf au pic, puis se découvrent."""
    n = np.arange(-3, 6)
    f = lambda x: 0.0 if x <= 0 else float((-1) ** (x + 1))
    g = lambda x: 0.0 if x < 0 else float((-1) ** x)
    sommes = _voyageurs("pic-zigzag", n, f, g, [0, 1, 2], 1.8)
    u = np.zeros(41)
    u[20] = 1
    film = _film_c1(u, u.copy(), 2)
    ecart = max(float(np.abs(np.array(s_) - e[17:26]).max()) for s_, e in zip(sommes, film))
    return {"sommes": sommes, "ecart avec la règle": ecart}


@figure
def fig_fabrique_memoire():
    hier = np.array([0, 1, 2, 1, 0, 0, 0], float)
    auj = np.array([0, 0, 1, 2, 1, 0, 0], float)
    rang = [("hier", hier, ORANGE), ("aujourd'hui", auj, BLEU)]
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.45))
    r1 = pochoir(axs[0], rang, 2, [(1, -1, "+", 0), (1, 1, "+", 0), (0, 0, "−", -0.12)],
                 r"$0+2-2 = 0$", "à l'arrière ($n=-1$) : le souvenir efface")
    r2 = pochoir(axs[1], rang, 4, [(1, -1, "+", 0), (1, 1, "+", 0), (0, 0, "−", -0.12)],
                 r"$2+0-0 = 2$", "à l'avant ($n=1$) : rien à effacer")
    fig.subplots_adjust(0.02, 0, 1, 0.92, wspace=0.05)
    enregistrer(fig, "fabrique-memoire")
    return {"arriere": r1, "avant": r2}


# =============================================================== Chapitre III
@maquette
def fig_bosse_voyage():
    N = 15
    n = np.arange(N) - 4
    u = np.zeros(N)
    u[3:6] = [1, 2, 1]
    um = np.roll(u, -1)
    from . import rendu as R
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.8, 2.9))
    etats = [um, u]
    for _ in range(5):
        u, um = sim.pas(u, um, 1.0), u
        etats.append(u)
    R.histoire(ax, etats, x=n, pas=1.0, h=0.8, instants=[f"$t={i - 1}$" for i in range(len(etats))], taille=8.5)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, "bosse-voyage")
    return {"u(1)": etats[2].tolist()}


@figure
def fig_deux_mondes():
    N, T = 121, 55
    u0 = np.zeros(N)
    u0[N // 2 - 1:N // 2 + 2] = [1, 2, 1]
    A = np.zeros((T, N))
    u = u0.copy()
    for t in range(T):
        A[t] = u
        u = sim.pas_diffusion(u)
    B = np.zeros((T, N))
    u, um = u0.copy(), np.roll(u0, -1)
    for t in range(T):
        B[t] = u
        u, um = sim.pas(u, um, 1.0), u
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.3), sharey=True)
    for ax, M, titre in zip(axs, (A, B), ("sans mémoire : la bosse se dissout",
                                         "avec une mémoire : la bosse voyage")):
        ax.imshow(M, origin="lower", aspect="auto", cmap="Blues", vmin=0, vmax=1.6,
                  extent=(-N // 2, N // 2, 0, T), interpolation="nearest")
        ax.set_title(titre), ax.set_xlabel("nœud $n$")
    axs[0].set_ylabel("temps $t$")
    enregistrer(fig, "deux-mondes")


# ================================================================ Chapitre IV
@maquette
def fig_total_gonfle():
    """Le pic « poussé » (hier : rien ; aujourd'hui : un jeton) : le total gagne un jeton par pas."""
    from . import rendu as R
    pos, liens = R.chaine(7, -3)
    u, um = np.zeros(21), np.zeros(21)
    u[10] = 1
    films = _film_c1(u, um, 3)
    fig, axs = plt.subplots(1, 4, figsize=(LARGEUR, 1.6))
    for ax, t, e in zip(axs, range(4), films):
        R.scene(ax, pos, e[7:14], liens, h=0.7, r=0.36, etiquettes=False, titre=f"$t={t}$ : total {int(e.sum())}")
    fig.subplots_adjust(0, 0, 1, 0.86, wspace=0.02)
    enregistrer(fig, "total-gonfle")
    return {"totaux": [float(e.sum()) for e in films], "etats": [e[7:14].tolist() for e in films]}


@maquette
def fig_zigzag_pic():
    """Le pic posé sans lancée : un zigzag qui s'élargit. La taille N et la rugosité D grimpent."""
    from . import rendu as R
    u = np.zeros(21)
    u[10] = 1
    films = _film_c1(u, u.copy(), 4)
    x = np.arange(-5, 6)
    N = [float((e ** 2).sum()) for e in films]
    D = [float((np.diff(e) ** 2).sum()) for e in films]
    fig, ax = plt.subplots(figsize=(LARGEUR, 3.3))
    R.histoire(ax, [e[5:16] for e in films], x=x, pas=1.0, h=0.75,
               instants=[f"$t={t}$" for t in range(len(films))], taille=10)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, "zigzag-pic")
    return {"N": N, "D": D}


@maquette
def fig_meme_photo():
    """Même photographie d'aujourd'hui, deux hiers différents : la rugosité ne peut pas les distinguer."""
    from . import rendu as R
    pos, liens = R.chaine(9, -4)
    auj = np.array([0, 0, 0, 1, 2, 1, 0, 0, 0], float)
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 1.9))
    R.scene(axs[0], pos, auj, liens, hier=auj, h=0.5, r=0.33, recul=1.3, titre="posée : hier = aujourd'hui")
    R.scene(axs[1], pos, auj, liens, hier=np.roll(auj, -1), h=0.5, r=0.33, recul=1.3,
            titre="lancée : hier, un cran à gauche")
    fig.subplots_adjust(0, 0, 1, 0.9, wspace=0.03)
    enregistrer(fig, "meme-photo")


@figure
def fig_tension_croisee():
    """Le terme de forme, arête par arête : tension d'aujourd'hui × tension d'hier."""
    from matplotlib.patches import Circle, FancyBboxPatch
    n = np.arange(-2, 3)
    hier = np.array([0, 0, 1, 0, 0], float)
    auj = np.array([0, 1, -1, 1, 0], float)
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.9, 2.5))
    ys = {"hier": 2.6, "auj": 1.3}
    for (cle, val, nom, coul) in (("hier", hier, "hier", ORANGE), ("auj", auj, "aujourd'hui", BLEU)):
        y = ys[cle]
        ax.plot([n[0], n[-1]], [y, y], color=PALE, lw=1, zorder=0)
        ax.text(n[0] - 0.75, y, nom, ha="right", va="center", fontsize=8.5, color=coul)
        for x, v in zip(n, val):
            plein = abs(v) > 0
            c = coul if v > 0 else ROUGE
            ax.add_patch(Circle((x, y), 0.27, fc=c if plein else "white", ec=c if plein else PALE, lw=1, zorder=2))
            ax.text(x, y - 0.02, fraction_tex(v), ha="center", va="center", fontsize=8.5, zorder=3,
                    color="white" if plein else GRIS)
        for i in range(len(n) - 1):
            ax.text(n[i] + 0.5, y + 0.3, fraction_tex(val[i] - val[i + 1]).replace("−", "−"), ha="center", va="center",
                    fontsize=8, color=coul, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=coul, lw=0.6))
    ax.text(n[0] - 0.75, ys["hier"] + 0.3, "écart sur l'arête", ha="right", va="center", fontsize=7.5, color=GRIS)
    produits = (auj[:-1] - auj[1:]) * (hier[:-1] - hier[1:])
    ax.text(n[0] - 0.75, 0.1, "produit des deux écarts", ha="right", va="center", fontsize=8.5, color=ENCRE)
    for i, pr in enumerate(produits):
        neg = pr < 0
        ax.add_patch(FancyBboxPatch((n[i] + 0.5 - 0.32, 0.1 - 0.24), 0.64, 0.48, boxstyle="round,pad=0.02,rounding_size=0.1",
                                    fc=ROUGE if neg else PALE, ec="none"))
        ax.text(n[i] + 0.5, 0.08, fraction_tex(pr), ha="center", va="center", fontsize=9,
                color="white" if neg else GRIS, fontweight="bold")
        ax.plot([n[i] + 0.5, n[i] + 0.5], [0.4, 0.98], color=PALE, lw=0.8, zorder=0)
    ax.text(n[-1] + 0.5, 0.08, f"somme : {fraction_tex(produits.sum())}", ha="left", va="center", fontsize=9, color=ENCRE)
    ax.text(0, -0.62, "une arête dont l'écart a changé de signe entre hier et aujourd'hui compte en négatif",
            ha="center", va="center", fontsize=8, color=ROUGE)
    ax.set_xlim(n[0] - 4.4, n[-1] + 2.6), ax.set_ylim(-0.95, 3.3), ax.set_aspect("equal"), nu(ax)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, "tension-croisee")
    return {"produits": produits.tolist(), "somme": float(produits.sum())}


@figure
def fig_echange():
    """Deux nœuds, c² = 0,1 : la bascule oscille ; mouvement et forme s'échangent, la somme ne bouge pas."""
    c2 = 0.1
    a, ap = 1.0, 1.0
    K, G, A = [], [], []
    for _ in range(29):
        K.append((a - ap) ** 2), G.append(2 * c2 * a * ap), A.append(a)
        a, ap = (2 - 2 * c2) * a - ap, a
    t = np.arange(len(K))
    K, G = np.array(K), np.array(G)
    fig, axs = plt.subplots(2, 1, figsize=(LARGEUR * 0.9, 2.9), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.5], hspace=0.15))
    axs[0].axhline(0, color=PALE, lw=0.8)
    axs[0].plot(t, A, "o-", color=ENCRE, ms=3, lw=0.9)
    axs[0].set_ylabel("amplitude"), axs[0].set_yticks([-1, 0, 1])
    ax = axs[1]
    ax.axhline(0, color=PALE, lw=0.8)
    ax.fill_between(t, 0, G, color=BLEU, alpha=0.25, lw=0), ax.plot(t, G, "o-", color=BLEU, ms=3, lw=1, label="forme")
    ax.plot(t, K, "s-", color=ROUGE, ms=3, lw=1, label="mouvement")
    ax.plot(t, K + G, "D-", color=ORANGE, ms=3.5, lw=1.6, label="leur somme")
    ax.set_xlabel("temps $t$"), ax.set_ylabel("énergie"), ax.legend(loc="upper right", ncol=3, fontsize=8)
    ax.set_ylim(-0.03, 0.3)
    enregistrer(fig, "echange")
    return {"E min": float((K + G).min()), "E max": float((K + G).max()), "G min": float(G.min())}


@figure
def fig_laisse():
    """Deux nœuds : les états (hier, aujourd'hui) de même énergie dessinent une ellipse, deux droites, ou une hyperbole."""
    fig, axs = plt.subplots(1, 3, figsize=(LARGEUR, 2.25))
    cas = [(0.5, 2.3, "$c^2 = 0{,}5$ : une ellipse", "le champ est enfermé"),
           (2.0, 6.5, "$c^2 = 2$ : deux droites", "il s'éloigne en ligne droite"),
           (3.0, 20.0, "$c^2 = 3$ : une hyperbole", "il s'échappe")]
    trajets = {}
    for ax, (c2, L_, titre, sous) in zip(axs, cas):
        g = np.linspace(-L_, L_, 400)
        X, Y = np.meshgrid(g, g)
        ax.contour(X, Y, (Y - X) ** 2 + 2 * c2 * X * Y, levels=[1.0], colors=[BLEU], linewidths=1.3)
        ax.axhline(0, color=PALE, lw=0.7, zorder=0), ax.axvline(0, color=PALE, lw=0.7, zorder=0)
        a, ap, pts = 1.0, 0.0, []
        for _ in range(7):
            pts.append((ap, a))
            a, ap = (2 - 2 * c2) * a - ap, a
        pts = np.array(pts)
        dedans = (np.abs(pts) <= L_).all(axis=1)
        ax.plot(pts[dedans, 0], pts[dedans, 1], "o", color=ORANGE, ms=4.5, zorder=3)
        for k, (x, y) in enumerate(pts):
            if dedans[k]:
                ax.text(x + 0.06 * L_, y + 0.06 * L_, str(k), fontsize=7.5, color=ORANGE)
        ax.set_title(titre, fontsize=9)
        ax.text(0.5, -0.2, sous, transform=ax.transAxes, ha="center", fontsize=8.5, color=ENCRE)
        ax.set_xlim(-L_, L_), ax.set_ylim(-L_, L_), ax.set_aspect("equal")
        ax.set_xticks([]), ax.set_yticks([])
        ax.set_xlabel("amplitude d'hier", fontsize=8, labelpad=1)
        trajets[str(c2)] = pts.tolist()
    axs[0].set_ylabel("amplitude d'aujourd'hui", fontsize=8)
    fig.subplots_adjust(0.05, 0.2, 0.99, 0.9, wspace=0.12)
    enregistrer(fig, "laisse")
    return trajets


@figure
def fig_suspects():
    N, T = 81, 9
    u = np.zeros(N)
    u[N // 2] = 1
    um = u.copy()
    S, Nn, D, E, Efaux = [], [], [], [], []
    for t in range(T):
        Lu = sim.lap_anneau(u)
        Nn.append(u @ u), D.append(u @ Lu), E.append(sim.energie(u, um, 1.0))
        Efaux.append(0.5 * np.sum((u - um) ** 2) + 0.5 * u @ Lu)
        u, um = sim.pas(u, um, 1.0), u
    t = np.arange(T)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.4))
    ax.plot(t, D, "s-", color=GRIS, ms=4, label="rugosité $D$")
    ax.plot(t, Efaux, "^-", color=VERT, ms=4, label="premier essai $E_?$")
    ax.plot(t, Nn, "o-", color=BLEU, ms=4, label="taille $N$")
    ax.plot(t, E, "o-", color=ORANGE, ms=5, lw=2, label="énergie $E$")
    ax.set_xlabel("temps $t$"), ax.set_ylim(0, 40), ax.legend(loc="upper left")
    ax.text(8.15, 1, "$E=1$", color=ORANGE, va="center")
    ax.set_xlim(-0.2, 9)
    enregistrer(fig, "suspects")
    return {"N": Nn[:5], "D": D[:5], "E?": Efaux[:5], "E": E[:5]}


@figure
def fig_explosion():
    a = [0.0, 0.01]
    for _ in range(12):
        a.append(-4 * a[-1] - a[-2])
    a = np.array(a)
    K = (a[1:] - a[:-1]) ** 2            # ½|d|² sur deux nœuds
    U = 6 * a[1:] * a[:-1]               # (c²/2) uᵀLu' avec c²=3, φᵀLφ=4
    t = np.arange(len(K))
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.4))
    ax.semilogy(t, K, "o-", color=BLEU, ms=4, label="terme de mouvement (positif)")
    ax.semilogy(t, np.maximum(-U, 1e-12), "s-", color=ROUGE, ms=4, label="terme de forme (négatif), en valeur absolue")
    ax.semilogy(t, K + U, "o-", color=ORANGE, ms=5, lw=2, label="leur somme $E$")
    ax.set_ylim(3e-5, 5e9), ax.set_xlabel("temps $t$"), ax.legend(loc="upper left")
    enregistrer(fig, "explosion")
    return {"amplitude": a[1:].tolist(), "E": (K + U).tolist()}


# ================================================================= Chapitre V
@maquette
def fig_modes_trois():
    modes = [("le fond\n$(1,1,1)$, $\\lambda=0$", [1, 1, 1]),
             ("la balançoire\n$(1,0,-1)$, $\\lambda=1$", [1, 0, -1]),
             ("le pincement\n$(1,-2,1)$, $\\lambda=3$", [1, -2, 1])]
    from . import rendu as R
    fig, axs = plt.subplots(2, 3, figsize=(LARGEUR, 3.6), gridspec_kw=dict(height_ratios=[1.5, 1], hspace=0.2))
    x = np.array([1, 2, 3])
    for j, (titre, phi) in enumerate(modes):
        R.scene(axs[0, j], *R.chaine(3)[:1], np.array(phi, float), R.chaine(3)[1], h=0.5, r=0.3,
                couleur=ORANGE, negatif=BLEU, titre=titre, zlim=(-2, 2), marge=0.8)
    lam = [0, 1, 3]
    for j in range(3):
        a = [1.0, 1.0]
        for _ in range(11):
            a.append((2 - lam[j]) * a[-1] - a[-2])
        ax = axs[1, j]
        t = np.arange(len(a)) - 1
        ax.axhline(0, color=PALE, lw=0.8)
        ax.plot(t, a, "o-", color=BLEU, ms=3.5, lw=1)
        ax.set_ylim(-2.4, 2.4), ax.set_xlabel("temps $t$"), ax.set_yticks([-2, 0, 2])
        if j:
            ax.set_yticklabels([])
        ax.text(0.97, 0.9, ["immobile", "période 6", "période 3"][j], transform=ax.transAxes,
                ha="right", fontsize=8.5, color=BLEU)
    axs[1, 0].set_ylabel("amplitude $a(t)$")
    enregistrer(fig, "modes-trois")


@figure
def fig_modes_graphe():
    pos, aretes = graphe_geometrique(34, 0.26, 5)
    garde = sorted({i for e in aretes for i in e})
    renum = {a: i for i, a in enumerate(garde)}
    pos, aretes = pos[garde], [(renum[a], renum[b]) for a, b in aretes]
    L = sim.laplacien(aretes, len(pos))
    val, vec = np.linalg.eigh(L)
    choix = [1, 2, 4, len(pos) - 1]
    fig, axs = plt.subplots(1, len(choix), figsize=(LARGEUR, 1.75))
    for ax, j in zip(axs, choix):
        v = vec[:, j] * np.sign(vec[np.argmax(np.abs(vec[:, j])), j])
        dessiner_graphe(ax, pos, aretes, valeurs=v, taille=30, vmax=0.75 * np.abs(v).max())
        ax.set_title(f"$\\lambda={val[j]:.2f}$".replace(".", "{,}"), fontsize=8.5)
    enregistrer(fig, "modes-graphe")
    return {"lambda": val[choix].round(3).tolist(), "aretes": len(aretes)}


# ================================================================ Chapitre VI
@figure
def fig_relais():
    N = 24
    n = np.arange(N + 1)
    k = 2 * np.pi / 12
    xf = np.linspace(0, N, 400)
    phases = [0, np.pi / 2, np.pi, 3 * np.pi / 2]
    noms = ["$\\omega t=0$", "$\\omega t=\\pi/2$", "$\\omega t=\\pi$", "$\\omega t=3\\pi/2$"]
    fig, axs = plt.subplots(3, 4, figsize=(LARGEUR, 2.6), sharex=True, sharey=True,
                            gridspec_kw=dict(hspace=0.12, wspace=0.08))
    for j, ph in enumerate(phases):
        parts = [(np.cos(ph) * np.cos(k * n), np.cos(ph) * np.cos(k * xf), BLEU),
                 (np.sin(ph) * np.sin(k * n), np.sin(ph) * np.sin(k * xf), VERT),
                 (np.cos(k * n - ph), np.cos(k * xf - ph), ORANGE)]
        for i, (pts, courbe, c) in enumerate(parts):
            ax = axs[i, j]
            ax.axhline(0, color=PALE, lw=0.8)
            ax.plot(xf, courbe, color=c, lw=0.7, alpha=0.5)
            ax.plot(n, pts, "o", ms=2.3, color=c)
            ax.set_ylim(-1.3, 1.3), nu(ax)
            if i == 2:
                x0 = (ph / k) % 12
                for xx in (x0, x0 + 12):
                    ax.plot([xx], [1.0], "v", color=ENCRE, ms=4, zorder=5)
        axs[0, j].set_title(noms[j], fontsize=9)
    for i, (txt, c) in enumerate([("cosinus", BLEU), ("sinus", VERT), ("somme", ORANGE)]):
        axs[i, 0].text(-0.04, 0.5, txt, transform=axs[i, 0].transAxes, ha="right", va="center",
                       color=c, fontsize=9)
    enregistrer(fig, "relais")


@figure
def fig_dispersion():
    k = np.linspace(1e-4, np.pi, 400)
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.35))
    for c, coul in [(1.0, ORANGE), (0.7, BLEU), (0.4, VERT)]:
        kk = k[:-1] if c == 1.0 else k
        w = sim.omega(kk, c * c)
        axs[0].plot(kk, w, color=coul, label=f"$c={c:g}$".replace(".", "{,}"))
        axs[1].plot(kk, sim.v_groupe(kk, c * c), color=coul)
    axs[0].set_xlabel("nombre d'onde $k$"), axs[0].set_ylabel(r"fréquence $\omega$")
    axs[1].set_xlabel("nombre d'onde $k$"), axs[1].set_ylabel("vitesse de groupe $v_g$")
    for ax in axs:
        ax.set_xticks([0, np.pi / 2, np.pi]), ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    axs[0].set_yticks([0, np.pi / 2, np.pi]), axs[0].set_yticklabels(["0", r"$\pi/2$", r"$\pi$"])
    axs[0].legend(loc="upper left")
    axs[1].annotate("le zigzag piétine", xy=(np.pi, 0.01), xytext=(0.25, 0.1), fontsize=8.5,
                    arrowprops=dict(arrowstyle="-", color=GRIS, lw=0.6))
    axs[1].set_ylim(0, 1.08)
    fig.tight_layout(w_pad=1.6)
    enregistrer(fig, "dispersion")
    return {"vg(k=1,c=0.7)": float(sim.v_groupe(1.0, 0.49))}


@figure
def fig_battements():
    x = np.linspace(0, 126, 1500)
    k0, d = 1.0, 0.1
    fig, axs = plt.subplots(3, 1, figsize=(LARGEUR, 2.5), sharex=True, gridspec_kw=dict(hspace=0.1, height_ratios=[1, 1, 1.6]))
    a, b = np.cos((k0 + d / 2) * x), np.cos((k0 - d / 2) * x)
    axs[0].plot(x, a, color=BLEU, lw=0.9)
    axs[1].plot(x, b, color=VERT, lw=0.9)
    axs[2].plot(x, a + b, color=ORANGE, lw=0.9)
    axs[2].plot(x, 2 * np.cos(d * x / 2), color=ENCRE, lw=1, ls="--")
    axs[2].plot(x, -2 * np.cos(d * x / 2), color=ENCRE, lw=1, ls="--")
    for ax, txt in zip(axs, [r"$k_0+\delta/2$", r"$k_0-\delta/2$", "somme"]):
        nu(ax)
        ax.text(-0.01, 0.5, txt, transform=ax.transAxes, ha="right", va="center", fontsize=9)
    axs[2].annotate("", xy=(np.pi / d, -2.5), xytext=(3 * np.pi / d, -2.5),
                    arrowprops=dict(arrowstyle="<->", color=ENCRE, lw=0.7))
    axs[2].text(2 * np.pi / d, -3.4, r"un paquet : largeur $2\pi/\delta$", ha="center", fontsize=9)
    axs[2].set_ylim(-3.9, 2.3)
    enregistrer(fig, "battements")


@figure
def fig_etalement():
    N, n0, sig, k0 = 2400, 200, 5.0, 1.0
    n = np.arange(N)
    instants = [0, 1000, 2000]
    fig, axs = plt.subplots(2, 1, figsize=(LARGEUR, 2.7), sharex=True, gridspec_kw=dict(hspace=0.25))
    mesures = {}
    for ax, c in zip(axs, (1.0, 0.7)):
        c2 = c * c
        if c == 1.0:
            profil = lambda t: np.exp(-(n - n0 - t) ** 2 / (4 * sig ** 2)) * np.cos(k0 * (n - n0 - t))
            u, um = profil(0), profil(-1)
        else:
            u, um = sim.paquet(N, n0, sig, k0, c2)
        larg = []
        for t in range(max(instants) + 1):
            if t in instants:
                ax.plot(n, u, color=BLEU if c < 1 else ORANGE, lw=0.5)
                m, s = sim.centre_largeur(u * u)
                larg.append((round(m, 1), round(s, 2)))
                ax.text(m, 1.18, f"$t={t}$", ha="center", fontsize=8.5)
            u, um = sim.pas(u, um, c2), u
        mesures[f"c={c}"] = larg
        ax.set_ylim(-1.1, 1.5), ax.set_yticks([])
        ax.text(0.995, 0.05, f"$c={c:g}$".replace(".", "{,}"), transform=ax.transAxes, ha="right",
                color=BLEU if c < 1 else ORANGE)
    axs[1].set_xlabel("nœud $n$"), axs[1].set_xlim(100, 2350)
    enregistrer(fig, "etalement")
    w2 = sim.courbure(k0, 0.49)
    mesures["theorie c=0.7"] = [round(float(np.sqrt(sig ** 2 + (w2 * t / (2 * sig)) ** 2)), 2) for t in instants]
    mesures["vg"] = float(sim.v_groupe(k0, 0.49))
    return mesures


# ------------------------------------------------- chapitre VI, compléments
@figure
def fig_formes_anneau():
    """Une forme élémentaire se construit de proche en proche : φ(n+1) = (2-λ) φ(n) - φ(n-1)."""
    fig, axs = plt.subplots(3, 1, figsize=(LARGEUR, 3.3), sharex=True, gridspec_kw=dict(hspace=0.5))
    n = np.arange(13)
    suites = {}
    for ax, (lam, periode) in zip(axs, [(1, 6), (2, 4), (3, 3)]):
        phi = [1.0, 1.0]
        while len(phi) < 13:
            phi.append((2 - lam) * phi[-1] - phi[-2])
        phi = np.array(phi)
        k = 2 * np.pi / periode
        x = np.linspace(0, 12, 400)
        amp, dec = np.hypot(1.0, (1 - np.cos(k)) / np.sin(k)), np.arctan2((1 - np.cos(k)) / np.sin(k), 1.0)
        ax.plot(x, amp * np.cos(k * x - dec), color=PALE, lw=1.2, zorder=0)
        ax.axhline(0, color=PALE, lw=0.8, zorder=0)
        tiges(ax, n, phi, couleur=BLEU, taille=4.5)
        tiges(ax, n[:2], phi[:2], couleur=ORANGE, taille=4.5)
        for i, v in enumerate(phi):
            ax.text(i, v + (0.75 if v >= 0 else -0.8), fraction_tex(v), ha="center", va="center", fontsize=7.5,
                    color=ORANGE if i < 2 else ENCRE)
        ax.annotate("", xy=(periode, -3.2), xytext=(0, -3.2), arrowprops=dict(arrowstyle="<->", color=GRIS, lw=0.8))
        ax.text(periode / 2, -3.6, f"le motif revient tous les {periode} crans", ha="center", va="top", fontsize=8,
                color=GRIS)
        regle = {1: r"$\varphi_{n+1}=\varphi_n-\varphi_{n-1}$", 2: r"$\varphi_{n+1}=-\varphi_{n-1}$",
                 3: r"$\varphi_{n+1}=-\varphi_n-\varphi_{n-1}$"}[lam]
        ax.set_title(rf"$\lambda={lam}$ :  " + regle, fontsize=9, loc="left")
        ax.set_ylim(-4.6, 2.6), ax.set_xlim(-0.5, 12.5), nu(ax)
        suites[f"lambda={lam}"] = phi[:8].tolist()
    enregistrer(fig, "formes-anneau")
    return suites


@maquette
def fig_ondes_anneau():
    from . import rendu as R
    N = 12
    pos, liens = R.anneau(N)
    n = np.arange(N)
    fig, axs = plt.subplots(1, 3, figsize=(LARGEUR, 1.9))
    for ax, m, titre in zip(axs, (1, 2, 6), ("une ondulation par tour\n(30° par cran)", "deux par tour\n(60° par cran)",
                                              "six par tour : le zigzag\n(180° par cran)")):
        R.scene(ax, pos, np.round(np.cos(2 * np.pi * m * n / N), 9), liens, h=0.9, r=0.27, etiquettes=False, jeton=0,
                couleur=BLEU, negatif=ROUGE, titre=titre, marge=0.5)
    fig.subplots_adjust(0, 0, 1, 0.84, wspace=0.02)
    enregistrer(fig, "ondes-anneau")


@maquette
def fig_accord_bosse():
    from . import rendu as R
    pos, liens = R.anneau(4, 1.0)
    n = np.arange(4)
    fond = np.ones(4)
    fig, axs = plt.subplots(2, 3, figsize=(LARGEUR, 3.1))
    kw = dict(liens=liens, h=0.55, r=0.27, marge=0.55, taille=7.5)
    sommes = []
    for i, t in enumerate((0, 1)):
        onde = np.round(np.cos(np.pi / 2 * (n - t)), 9)
        R.scene(axs[i, 0], pos, fond, couleur=GRIS, titre="le fond" if i == 0 else "le fond, inchangé", **kw)
        R.scene(axs[i, 1], pos, onde, couleur=VERT, negatif=VERT,
                titre="l'ondulation" if i == 0 else "l'ondulation, glissée d'un cran", **kw)
        R.scene(axs[i, 2], pos, fond + onde, couleur=BLEU, titre=f"la bosse, $t={t}$", **kw)
        sommes.append((fond + onde).tolist())
    fig.subplots_adjust(0, 0, 1, 0.93, wspace=0.12, hspace=0.25)
    for i in range(2):
        y = sum(axs[i, 0].get_position().intervaly) / 2
        for j, signe in ((0, "+"), (1, "=")):
            x = (axs[i, j].get_position().x1 + axs[i, j + 1].get_position().x0) / 2
            fig.text(x, y, signe, ha="center", va="center", fontsize=14, color=ENCRE)
    enregistrer(fig, "accord-bosse")
    return {"sommes": sommes}


@figure
def fig_fabrique_anneau():
    hier, auj = np.array([1, 0, 1, 2], float), np.array([2, 1, 0, 1], float)
    rang = [("hier", hier, ORANGE), ("aujourd'hui", auj, BLEU)]
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.45))
    r1 = pochoir(axs[0], rang, 1, [(1, -1, "+", 0), (1, 1, "+", 0), (0, 0, "−", -0.12)],
                 r"$2+0-0 = 2$", "le nœud 1 : la bosse arrive")
    r2 = pochoir(axs[1], rang, 2, [(1, -1, "+", 0), (1, 1, "+", 0), (0, 0, "−", -0.12)],
                 r"$1+1-1 = 1$", "le nœud 2 : son flanc suit")
    fig.subplots_adjust(0.02, 0, 1, 0.92, wspace=0.05)
    enregistrer(fig, "fabrique-anneau")
    return {"noeud 1": r1, "noeud 2": r2}


@figure
def fig_rappel_sature():
    k = np.linspace(0, np.pi, 300)
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.72, 2.3))
    ax.plot(k, k ** 2, color=GRIS, ls="--", lw=1.1)
    ax.plot(k, 4 * np.sin(k / 2) ** 2, color=BLEU, lw=1.6)
    ax.axhline(4, color=ORANGE, lw=0.8, ls=":")
    ax.text(np.pi, 4.25, "plafond : 4 (le zigzag)", color=ORANGE, fontsize=8.5, ha="right")
    ax.text(2.25, 6.6, "$k^2$ : ce que vaudrait la rugosité\nsi le rappel ne plafonnait pas", color=GRIS, fontsize=8.5, ha="right")
    ax.text(2.3, 2.35, r"$\lambda(k)=4\sin^2(k/2)$", color=BLEU, fontsize=9)
    ax.annotate("ondulations lisses :\nles deux se confondent", xy=(0.55, 0.3), xytext=(0.1, 3.0), fontsize=8.5,
                color=ENCRE, arrowprops=dict(arrowstyle="-", color=GRIS, lw=0.6))
    ax.set_xticks([0, np.pi / 2, np.pi]), ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel("nombre d'onde $k$"), ax.set_ylabel(r"rugosité $\lambda$"), ax.set_ylim(0, 10)
    fig.tight_layout()
    enregistrer(fig, "rappel-sature")


@figure
def fig_glissement():
    """Deux ondes voisines : la porteuse et l'enveloppe ne vont pas à la même vitesse."""
    c2, k0, dk, T = 0.49, 1.5, 0.1, 60
    w1, w2 = sim.omega(k0 + dk / 2, c2), sim.omega(k0 - dk / 2, c2)
    w0, dw = (w1 + w2) / 2, w1 - w2
    v_phase, v_env = w0 / k0, dw / dk
    x = np.linspace(-45, 110, 3000)
    fig, axs = plt.subplots(2, 1, figsize=(LARGEUR, 2.7), sharex=True, gridspec_kw=dict(hspace=0.12))
    for ax, t in zip(axs, (0, T)):
        env = 2 * np.cos((dk * x - dw * t) / 2)
        ax.plot(x, env * np.cos(k0 * x - w0 * t), color=BLEU, lw=0.7)
        ax.plot(x, env, color=ENCRE, lw=0.9, ls="--"), ax.plot(x, -env, color=ENCRE, lw=0.9, ls="--")
        xe, xc = v_env * t, v_phase * t
        ax.plot([xe], [2.45], marker="v", color=ENCRE, ms=6)
        ax.plot([xc], [-2.45], marker="^", color=ORANGE, ms=6)
        ax.text(-44, 3.3 if t == 0 else 4.2, f"$t={t}$", fontsize=9, va="center")
        ax.set_ylim(-3.6, 4.0), ax.set_yticks([])
    axs[1].annotate("", xy=(v_env * T, 3.15), xytext=(0, 3.15), arrowprops=dict(arrowstyle="-|>", color=ENCRE, lw=0.9))
    axs[1].text(v_env * T / 2, 3.25, f"le paquet a avancé de {v_env * T:.0f} nœuds".replace(".", ","), ha="center",
                va="bottom", fontsize=8)
    axs[1].annotate("", xy=(v_phase * T, -3.15), xytext=(0, -3.15),
                    arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=0.9))
    axs[1].text(v_phase * T / 2, -3.3, f"la crête marquée a avancé de {v_phase * T:.0f} nœuds", ha="center", va="top",
                fontsize=8, color=ORANGE)
    axs[1].set_ylim(-4.9, 5.0)
    axs[1].set_xlabel("nœud $n$")
    enregistrer(fig, "glissement")
    return {"v_phase": float(v_phase), "v_enveloppe": float(v_env), "v_g(k0)": float(sim.v_groupe(k0, c2))}


@figure
def fig_corde_tangente():
    """Tracée en k0 = 2, où l'écart entre les deux pentes saute aux yeux ; les nombres du texte sont ceux de k0 = 1."""
    c2, k0 = 0.49, 2.0
    k = np.linspace(1e-4, np.pi, 400)
    w0, vg = float(sim.omega(k0, c2)), float(sim.v_groupe(k0, c2))
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.86, 2.7))
    ax.plot(k, sim.omega(k, c2), color=BLEU, lw=1.6)
    kk = np.array([0, 3.0])
    ax.plot(kk, w0 / k0 * kk, color=GRIS, lw=1, ls="--")
    kt = np.array([0.7, 3.0])
    ax.plot(kt, w0 + vg * (kt - k0), color=ORANGE, lw=1.2)
    ax.plot([k0], [w0], "o", color=ENCRE, ms=5)
    ax.plot([k0, k0], [0, w0], color=PALE, lw=0.8), ax.plot([0, k0], [w0, w0], color=PALE, lw=0.8)
    ax.text(3.25, w0 / k0 * 3.0 + 0.08, f"la corde : pente $\\omega_0/k_0 = {w0 / k0:.2f}$\nvitesse des vaguelettes".replace(".", "{,}"),
            color=GRIS, fontsize=8.5, va="center")
    ax.text(3.25, w0 + vg * 1.0 - 0.3, f"la tangente : pente $\\omega'(k_0) = {vg:.2f}$\nvitesse du paquet".replace(".", "{,}"),
            color=ORANGE, fontsize=8.5, va="center")
    ax.text(0.12, 0.42, r"$\omega(k)$", color=BLEU, fontsize=9)
    ax.set_xticks([0, k0, np.pi]), ax.set_xticklabels(["0", "$k_0=2$", r"$\pi$"])
    ax.set_yticks([0, w0]), ax.set_yticklabels(["0", r"$\omega_0$"])
    ax.set_xlim(0, 5.9), ax.set_ylim(0, 2.3)
    ax.set_xlabel("nombre d'onde $k$")
    fig.tight_layout()
    enregistrer(fig, "corde-tangente")
    return {"phase": w0 / k0, "groupe": vg, "phase k0=1": float(sim.omega(1.0, c2)), "groupe k0=1": float(sim.v_groupe(1.0, c2))}


@figure
def fig_eventail():
    c2 = 0.49
    k = np.linspace(1e-4, np.pi, 400)
    ks, couls = [0.6, 1.4, 2.2], [VERT, ENCRE, ROUGE]
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.5))
    ax = axs[0]
    ax.plot(k, sim.omega(k, c2), color=BLEU, lw=1.5)
    ax.axvspan(ks[0], ks[-1], color=PALE, alpha=0.6, lw=0)
    vs = []
    for kk, coul in zip(ks, couls):
        w, v = float(sim.omega(kk, c2)), float(sim.v_groupe(kk, c2))
        d = np.array([-0.45, 0.45])
        ax.plot(kk + d, w + v * d, color=coul, lw=1.3)
        ax.plot([kk], [w], "o", color=coul, ms=3.5)
        ax.text(kk + 0.12, w - 0.16, f"$k={kk:g}$".replace(".", "{,}"), color=coul, fontsize=8)
        vs.append(v)
    ax.text(2.35, 0.1, "les notes\ndu paquet", ha="left", fontsize=8, color=GRIS)
    ax.set_xticks([0, np.pi / 2, np.pi]), ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel("nombre d'onde $k$"), ax.set_ylabel(r"fréquence $\omega$"), ax.set_title("trois pentes différentes")
    ax = axs[1]
    t = np.array([0, 2000])
    for v, coul, kk in zip(vs, couls, ks):
        ax.plot(v * t, t, color=coul, lw=1.3)
        ax.text(v * 2000, 2090, f"{kk:g}".replace(".", ","), color=coul, fontsize=8, ha="center", va="bottom")
    ax.plot(t, t, color=ORANGE, lw=1.3, ls="--")
    ax.text(1180, 850, "$c=1$ : une seule\ndroite pour toutes", color=ORANGE, fontsize=8, ha="left", va="top")
    ax.annotate("", xy=(vs[0] * 1500, 1500), xytext=(vs[-1] * 1500, 1500),
                arrowprops=dict(arrowstyle="<->", color=GRIS, lw=0.8))
    ax.text(vs[-1] * 1500 - 30, 1500, "l'éventail", color=GRIS, fontsize=8, ha="right", va="center")
    ax.set_xlabel("distance parcourue (nœuds)"), ax.set_ylabel("temps $t$"), ax.set_title("donc trois trajets")
    for v, coul in zip(vs, couls):
        ax.plot([v * 2000], [2000], "o", color=coul, ms=3)
    ax.set_xlim(0, 2100), ax.set_ylim(0, 2250)
    fig.tight_layout(w_pad=1.5)
    enregistrer(fig, "eventail")
    return {"vitesses": vs}


@figure
def fig_etalement_film():
    """Le paquet de l'expérience, une tranche tous les 250 pas, la plus ancienne au fond."""
    N, n0, sig, k0, c2 = 2000, 150, 5.0, 1.0, 0.49
    n = np.arange(N)
    u, um = sim.paquet(N, n0, sig, k0, c2)
    instants = list(range(0, 2001, 250))
    fig, ax = plt.subplots(figsize=(LARGEUR, 3.3))
    dx, dy, larg = -42.0, -0.62, {}
    for t in range(max(instants) + 1):
        if t in instants:
            i = instants.index(t)
            dernier = i == len(instants) - 1
            x, y0 = n + i * dx, i * dy
            ax.fill_between(x, y0 - 0.02, y0 + np.maximum(u, -0.02) * 0 - 0.02, color="white", zorder=2 * i)
            ax.fill_between(x, y0, y0 + np.abs(u), color="white", zorder=2 * i, lw=0)
            ax.plot(x, y0 + np.abs(u), color=ORANGE if dernier else BLEU, lw=0.6, zorder=2 * i + 1)
            ax.text(x[0] - 25, y0, f"$t={t}$", ha="right", va="center", fontsize=8, color=ENCRE if dernier else GRIS)
            m, s_ = sim.centre_largeur(u * u)
            larg[t] = (round(float(m), 1), round(float(s_), 2))
        u, um = sim.pas(u, um, c2), u
    ax.set_xlim(-520, N), nu(ax)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, "etalement-film")
    return larg


# =============================================================== Chapitre VII
@maquette
def fig_ressemblance():
    n = np.arange(-4, 5)
    auj = np.where(np.abs(n) <= 1, 2 - np.abs(n), 0).astype(float)
    hier = np.roll(auj, -1)
    from . import rendu as R
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.0))
    pos, liens = R.chaine(9, -4)
    for ax, dec, titre in zip(axs, (1, -1), ("hier, poussé d'un cran à droite", "hier, poussé d'un cran à gauche")):
        h = np.roll(hier, dec)
        prod = auj * h
        termes = " + ".join(f"{a:.0f}·{b:.0f}" for a, b in zip(auj, h) if a * b)
        R.scene(ax, pos, auj, liens, hier=h, h=0.5, r=0.33, recul=1.3,
                titre=f"{titre}\nressemblance : ${termes.replace('·', chr(92) + 'cdot ')} = {prod.sum():.0f}$")
    fig.subplots_adjust(0, 0, 1, 0.84, wspace=0.03)
    enregistrer(fig, "ressemblance")
    N = 40
    u = np.zeros(N)
    u[19:22] = [1, 2, 1]
    return {"P droite": sim.elan(u, np.roll(u, -1)), "P gauche": sim.elan(u, np.roll(u, 1)),
            "P repos": sim.elan(u, u), "E droite": sim.energie(u, np.roll(u, -1), 1.0)}


@figure
def fig_elan_onde():
    k = np.linspace(-np.pi, np.pi, 600)
    c2 = 0.49
    w = sim.omega(np.abs(k) + 1e-9, c2)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.2))
    ax.axhline(0, color=PALE, lw=0.8), ax.axvline(0, color=PALE, lw=0.8)
    ax.plot(k, 0.5 * np.sin(k) * np.sin(w), color=ORANGE, label=r"élan $P/N=\frac{1}{2}\sin k\,\sin\omega$")
    ax.plot(k, 0.5 * np.sin(w) ** 2, color=BLEU, label=r"énergie $E/N=\frac{1}{2}\sin^2\omega$")
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel("nombre d'onde $k$"), ax.legend(loc="upper center", fontsize=8.5, ncol=2)
    ax.text(-0.75, -0.3, "ondes vers la gauche", ha="center", fontsize=8.5, color=GRIS)
    ax.text(2.2, -0.42, "ondes vers la droite", ha="center", fontsize=8.5, color=GRIS)
    ax.set_ylim(-0.5, 0.72)
    enregistrer(fig, "elan-onde")
    N, kk = 24, 2 * np.pi * 5 / 24
    n = np.arange(N)
    ww = sim.omega(kk, c2)
    u, um = np.cos(kk * n), np.cos(kk * n + ww)
    return {"P mesuré": sim.elan(u, um), "P formule": N / 2 * np.sin(kk) * np.sin(ww),
            "E mesurée": sim.energie(u, um, c2), "E formule": N / 2 * np.sin(ww) ** 2,
            "vg": float(sim.v_groupe(kk, c2)), "c²P/E": c2 * sim.elan(u, um) / sim.energie(u, um, c2)}


# ============================================================== Chapitre VIII
@figure
def fig_marche():
    N = 40
    n = np.arange(N) - 20
    V = np.where(n >= 1, 0.5, 0.0)
    u = np.zeros(N)
    u[19:22] = [1, 2, 1]
    um = np.roll(u, -1)
    fig, axs = plt.subplots(1, 4, figsize=(LARGEUR, 1.75), sharey=True)
    journal = []
    for t, ax in enumerate(axs):
        prevu = -0.5 * np.sum((np.roll(V, -1) - V) * u * np.roll(u, -1))
        m = (n >= -5) & (n <= 6)
        ax.fill_between(n[m] - 0.5, -1.9, -1.9 + V[m] * 1.2, step="post", color=ORANGE, alpha=0.35, zorder=0, lw=0)
        ax.step(n[m] - 0.5, -1.9 + V[m] * 1.2, where="post", color=ORANGE, lw=1)
        chaine(ax, n[m]), tiges(ax, n[m], u[m], taille=3.5)
        ax.set_title(f"$t={t}$ : $P={sim.elan(u, um):g}$".replace(".", "{,}"), fontsize=9)
        ax.set_ylim(-2, 2.4), nu(ax)
        suivant = sim.pas(u, um, 1.0, V)
        journal.append(dict(t=t, P=sim.elan(u, um), dP_prevu=float(prevu),
                            dP_mesure=sim.elan(suivant, u) - sim.elan(u, um),
                            E=sim.energie(u, um, 1.0, V), u=u[17:25].tolist()))
        u, um = suivant, u
    axs[0].text(-5, -1.45, "potentiel $V$", color=ORANGE, fontsize=8.5, ha="left")
    enregistrer(fig, "marche")
    return journal


@figure
def fig_gap():
    k = np.linspace(1e-4, np.pi, 400)
    c2 = 0.49
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.35))
    for V0, coul, nom in [(0.0, BLEU, "$V_0=0$"), (0.3, ORANGE, "$V_0=0{,}3$")]:
        axs[0].plot(k, sim.omega(k, c2, V0), color=coul, label=nom)
        axs[1].plot(k, sim.v_groupe(k, c2, V0), color=coul)
    axs[0].plot(k[:150], np.sqrt(0.3 + c2 * k[:150] ** 2), color=ENCRE, ls=":", lw=1,
                label=r"$\sqrt{V_0+c^2k^2}$")
    axs[0].annotate(r"$\omega(0)=\sqrt{V_0}$", xy=(0, np.sqrt(0.3) + 0.01), xytext=(0.12, 1.25), fontsize=8.5,
                    arrowprops=dict(arrowstyle="-", color=GRIS, lw=0.6))
    axs[0].set_ylabel(r"fréquence $\omega$"), axs[1].set_ylabel("vitesse de groupe $v_g$")
    for ax in axs:
        ax.set_xlabel("nombre d'onde $k$")
        ax.set_xticks([0, np.pi / 2, np.pi]), ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"])
    axs[0].legend(loc="lower right"), axs[0].set_ylim(0, 1.9)
    axs[1].text(0.9, 0.71, "sans masse : rien n'est lent", color=BLEU, fontsize=8.5)
    axs[1].text(0.75, 0.2, "avec masse :\nle repos existe", color=ORANGE, fontsize=8.5)
    axs[1].set_ylim(0, 0.8)
    fig.tight_layout(w_pad=1.6)
    enregistrer(fig, "gap")
    return {"vg sans": float(sim.v_groupe(0.9, c2)), "vg avec": float(sim.v_groupe(0.9, c2, 0.3)),
            "omega(0)": float(sim.omega(1e-9, c2, 0.3)), "racine V0": float(np.sqrt(0.3))}


@figure
def fig_chute():
    c2, N, n0, g, V0, k0, sig = 0.49, 3000, 300, 2e-4, 0.1, 0.6, 25.0
    n = np.arange(N)
    V = V0 + g * np.maximum(n - n0, 0)
    w, vg = sim.omega(k0, c2, V0), sim.v_groupe(k0, c2, V0)
    a = -c2 * g / (2 * w * w)
    u, um = sim.paquet(N, n0, sig, k0, c2, V0)
    ts, xs, rap, instantanes = [], [], [], {}
    for t in range(6001):
        if t % 250 == 0:
            ts.append(t), xs.append(sim.centre_largeur(u * u)[0])
            rap.append(sim.elan(u, um) / sim.energie(u, um, c2, V))
        if t in (0, 1500, 3000):
            instantanes[t] = u.copy()
        u, um = sim.pas(u, um, c2, V), u
    ts, xs = np.array(ts), np.array(xs)
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.5), gridspec_kw=dict(width_ratios=[1.15, 1]))
    ax = axs[0]
    tt = np.linspace(0, 6000, 200)
    ax.plot(tt, n0 + vg * tt + 0.5 * a * tt ** 2, color=ORANGE, lw=1.6,
            label="parabole prédite")
    ax.plot(ts, xs, "o", color=BLEU, ms=3.2, label="centre du paquet (simulation)")
    ax.set_xlabel("temps $t$"), ax.set_ylabel("position (nœud)"), ax.legend(loc="lower center", fontsize=8)
    ax.set_ylim(150, 1250)
    ax = axs[1]
    ax.plot(ts, rap, "o", color=BLEU, ms=3.2)
    ax.plot(tt, vg / c2 + a / c2 * tt, color=ORANGE, lw=1.4)
    ax.axhline(0, color=PALE, lw=0.8)
    ax.set_xlabel("temps $t$"), ax.set_ylabel("$P/E$")
    fig.tight_layout(w_pad=1.4)
    enregistrer(fig, "chute")
    return {"omega": float(w), "vg": float(vg), "acceleration prédite": float(a),
            "sommet prédit": float(n0 - vg ** 2 / (2 * a)), "t sommet prédit": float(-vg / a),
            "positions (t, mesurée, prédite)": [(int(t), round(float(x), 1), round(float(n0 + vg * t + 0.5 * a * t * t), 1))
                                               for t, x in zip(ts[::2], xs[::2])],
            "sommet mesuré": float(xs.max())}


# ================================================================ Chapitre IX
@figure
def fig_position_elan():
    N = 512
    n = np.arange(N) - N // 2
    k0 = 1.0
    fig, axs = plt.subplots(2, 3, figsize=(LARGEUR, 2.7), gridspec_kw=dict(hspace=1.0))
    res = []
    for j, sig in enumerate([2.0, 6.0, 18.0]):
        u = np.exp(-n ** 2 / (4 * sig ** 2)) * np.cos(k0 * n)
        A = np.abs(np.fft.rfft(np.fft.ifftshift(u)))
        kk = 2 * np.pi * np.arange(len(A)) / N
        ax = axs[0, j]
        m = np.abs(n) <= 60
        ax.plot(n[m], u[m], color=BLEU, lw=0.8)
        ax.set_ylim(-1.15, 1.15), ax.set_yticks([]), ax.set_xlabel("nœud $n$", labelpad=1)
        ax.set_title(rf"$\Delta n={sig:g}$")
        ax = axs[1, j]
        ax.fill_between(kk, A / A.max(), color=ORANGE, alpha=0.35, lw=0)
        ax.plot(kk, A / A.max(), color=ORANGE, lw=1)
        ax.set_xlim(0, 2.2), ax.set_yticks([]), ax.set_xlabel("nombre d'onde $k$", labelpad=1)
        p = A ** 2
        mk = np.sum(kk * p) / np.sum(p)
        dk = np.sqrt(np.sum((kk - mk) ** 2 * p) / np.sum(p))
        ax.set_title(rf"$\Delta k={dk:.3f}$".replace(".", "{,}"), fontsize=9)
        res.append(dict(dn=sig, dk=round(float(dk), 4), produit=round(float(sig * dk), 3)))
    axs[0, 0].set_ylabel("l'objet"), axs[1, 0].set_ylabel("son accord")
    enregistrer(fig, "position-elan")
    return res


@figure
def fig_mortalite():
    c2, N, k0 = 0.49, 6000, 1.0
    w2 = sim.courbure(k0, c2)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.5))
    res = {"omega''": float(w2)}
    for sig, coul in [(5.0, ORANGE), (10.0, BLEU), (20.0, VERT)]:
        u, um = sim.paquet(N, 400, sig, k0, c2)
        ts, ss = [], []
        for t in range(4001):
            if t % 200 == 0:
                ts.append(t), ss.append(sim.centre_largeur(u * u)[1])
            u, um = sim.pas(u, um, c2), u
        tt = np.linspace(0, 4000, 200)
        ax.plot(tt, np.sqrt(sig ** 2 + (w2 * tt / (2 * sig)) ** 2), color=coul, lw=1.2)
        ax.plot(ts, ss, "o", color=coul, ms=3)
        tstar = 2 * sig ** 2 / abs(w2)
        if tstar < 4000:
            ax.plot([tstar], [sig * np.sqrt(2)], "*", color=ENCRE, ms=9, zorder=5)
        ax.text(4060, ss[-1] + {5.0: 0, 10.0: -1.6, 20.0: 1.6}[sig], rf"$\Delta n_0={sig:g}$", color=coul, va="center", fontsize=9)
        res[f"largeur {sig:g}"] = dict(t_etoile=round(float(tstar)), mesures=[round(float(s), 2) for s in ss[::5]])
    ax.set_xlabel("temps $t$"), ax.set_ylabel(r"largeur $\Delta n(t)$"), ax.set_xlim(0, 4700), ax.set_ylim(0, 45)
    ax.text(150, 40, "points : simulation — courbes : formule — étoiles : $t^*$", fontsize=8.5, color=GRIS)
    enregistrer(fig, "mortalite")
    return res


# ================================================================= Chapitre X
C_K, G_K = 0.5, 0.0025          # couplage et gravité de la chaîne de pendules
LAM_K = C_K / np.sqrt(G_K)      # largeur naturelle du kink : 10 nœuds


@figure
def fig_vides():
    u = np.linspace(-1.6 * np.pi, 3.6 * np.pi, 500)
    fig, ax = plt.subplots(figsize=(LARGEUR, 1.9))
    ax.plot(u, 1 - np.cos(u), color=BLEU, label=r"pendule : $g\,(1-\cos u)$")
    m = np.abs(u) < 2.4
    ax.plot(u[m], u[m] ** 2 / 2, color=GRIS, ls="--", lw=1, label=r"ressort : $\frac{1}{2}g\,u^2$")
    for kk in (0, 1):
        ax.plot([2 * np.pi * kk], [0], "o", color=ORANGE, ms=6, zorder=5)
    ax.annotate("", xy=(2 * np.pi - 0.25, 0.12), xytext=(0.25, 0.12),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.1, connectionstyle="arc3,rad=-0.4"))
    ax.text(np.pi, 1.15, "un kink", color=ORANGE, ha="center", fontsize=9)
    ax.set_xticks([0, np.pi, 2 * np.pi]), ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$"])
    ax.set_yticks([]), ax.set_xlabel("angle $u$"), ax.set_ylabel("énergie de pesanteur")
    ax.set_ylim(-0.15, 3.3), ax.legend(loc="upper right", fontsize=8, ncol=2)
    enregistrer(fig, "vides")


@figure
def fig_pendules():
    n = np.arange(-30, 31)
    u = sim.kink(n, 0, LAM_K)
    fig, axs = plt.subplots(2, 1, figsize=(LARGEUR, 3.0), sharex=True, gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.12))
    ax = axs[0]
    # vue en perspective : l'axe commun, et chaque pendule projeté
    ax.plot(n, np.zeros_like(n), color=ENCRE, lw=1.2, zorder=1)
    ex, ey = 2.0 * np.sin(u), -np.cos(u)
    coul = plt.cm.RdYlBu_r(u / (2 * np.pi))
    for x, dx, dy, c in zip(n, ex, ey, coul):
        ax.plot([x, x + dx], [0, dy], color=c, lw=1.1, zorder=2)
        ax.plot([x + dx], [dy], "o", color=c, ms=4.2, mec=ENCRE, mew=0.4, zorder=3)
    ax.text(-30, 0.5, "pendules pendants ($u=0$)", fontsize=8.5, color=GRIS, ha="left")
    ax.text(30, 0.5, "un tour complet ($u=2\\pi$)", fontsize=8.5, color=GRIS, ha="right")
    ax.text(0, 1.25, "la vrille", fontsize=9, color=ORANGE, ha="center")
    ax.set_ylim(-1.3, 1.6), nu(ax)
    ax = axs[1]
    ax.plot(n, u / (2 * np.pi), "o", ms=2.8, color=BLEU)
    ax.axhline(0, color=PALE, lw=0.8), ax.axhline(1, color=PALE, lw=0.8)
    ax.set_yticks([0, 0.5, 1]), ax.set_yticklabels(["0", "½ tour", "1 tour"])
    ax.set_xlabel("nœud $n$"), ax.set_ylabel(r"$u_n/2\pi$")
    enregistrer(fig, "pendules")
    choix = [-30, -20, -10, -5, 0, 5, 10, 20, 30]
    return {"lambda": float(LAM_K),
            "fractions de tour": {str(c): round(float(sim.kink(c, 0, LAM_K) / (2 * np.pi)), 3) for c in choix}}


def _lancer_kink(beta, T=3000, N=2400, n0=400):
    c2, n = C_K ** 2, np.arange(N)
    v = beta * C_K
    u, um = sim.kink(n, n0, LAM_K, v, C_K, 0), sim.kink(n, n0, LAM_K, v, C_K, -1)
    centres, E = [], []
    for t in range(T + 1):
        if t % 500 == 0:
            d = sim.densite_pendules(u, um, c2, G_K)
            centres.append(sim.centre_largeur(d)[0]), E.append(d.sum())
        u, um = sim.pas_pendules(u, um, c2, G_K), u
    return u, centres, E


@figure
def fig_lorentz():
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.4))
    table = []
    E0 = 8 * C_K * np.sqrt(G_K)
    for beta, coul in [(0.0, BLEU), (0.3, None), (0.6, VERT), (0.8, ORANGE)]:
        u, centres, E = _lancer_kink(beta)
        gam = 1 / np.sqrt(1 - beta ** 2)
        largeur = 2 / np.max(np.diff(u))          # pente maximale = 2/λ
        vit = (centres[-1] - centres[1]) / 2500 / C_K
        table.append(dict(v_sur_c=beta, vitesse_mesuree=round(float(vit), 4), largeur=round(float(largeur), 2),
                          largeur_predite=round(float(LAM_K / gam), 2), energie=round(float(E[-1]), 4),
                          energie_predite=round(float(E0 * gam), 4)))
        if coul:
            n = np.arange(len(u))
            c = np.sum(n[:-1] * np.diff(u)) / (2 * np.pi)
            x = np.arange(-45, 46)
            ax.plot(x, np.interp(c + x, n, u) / (2 * np.pi), "o-", ms=2.2, lw=0.8, color=coul,
                    label=f"$v={beta:g}\\,c$".replace(".", "{,}") if beta else "au repos")
    ax.set_xlabel("distance au centre (nœuds)"), ax.set_ylabel(r"$u/2\pi$")
    ax.set_yticks([0, 0.5, 1]), ax.legend(loc="upper left")
    ax.text(44, 0.12, "plus il va vite,\nplus il est étroit", ha="right", fontsize=8.5, color=GRIS)
    enregistrer(fig, "lorentz")
    return table


@figure
def fig_collision():
    c2, N, T = C_K ** 2, 1200, 1900
    n = np.arange(N)
    v = 0.4 * C_K
    f = lambda t: (sim.kink(n, 380, LAM_K, v, C_K, t) + sim.kink(n, 820, LAM_K, -v, C_K, t, signe=-1) - 2 * np.pi)
    u, um = f(0), f(-1)
    M, E, Q = [], [], []
    for t in range(T + 1):
        if t % 10 == 0:
            d = sim.densite_pendules(u, um, c2, G_K)
            M.append(d[200:1000]), E.append(d.sum()), Q.append((u[-1] - u[0]) / (2 * np.pi))
        u, um = sim.pas_pendules(u, um, c2, G_K), u
    M = np.array(M)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.9))
    ax.imshow(M, origin="lower", aspect="auto", cmap="Blues", extent=(200, 1000, 0, T),
              vmax=np.percentile(M, 99.7), interpolation="bilinear")
    ax.set_xlabel("nœud $n$"), ax.set_ylabel("temps $t$")
    ax.text(330, 250, "kink", color=ENCRE, fontsize=9, ha="right"), ax.text(870, 250, "antikink", color=ENCRE, fontsize=9)
    ax.text(600, 1650, "ils ressortent intacts", color=ENCRE, fontsize=9, ha="center")
    ax.text(640, 1040, "la mêlée", color=ENCRE, fontsize=9, ha="left", va="center")
    enregistrer(fig, "collision")
    d = sim.densite_pendules(u, um, c2, G_K)
    g_, d_ = d[:600], d[600:]
    return {"E début": float(E[0]), "E min": float(min(E)), "E max": float(max(E)), "E fin": float(E[-1]),
            "2 E0 gamma": float(2 * 8 * C_K * np.sqrt(G_K) / np.sqrt(1 - 0.16)),
            "Q": sorted(set(round(float(q), 6) for q in Q)),
            "centres finaux": [float(sim.centre_largeur(g_)[0]), 600 + float(sim.centre_largeur(d_)[0])]}


@figure
def fig_immortel():
    c2, N = C_K ** 2, 1200
    n = np.arange(N)
    u = sim.kink(n, N // 2, LAM_K)
    um = u.copy()
    larg = []
    for t in range(20001):
        if t % 5000 == 0:
            larg.append(round(float(2 / np.max(np.diff(u))), 3))
        u, um = sim.pas_pendules(u, um, c2, G_K), u
    # comparaison : un paquet linéaire de même taille
    w2 = sim.courbure(1.0, c2)
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.0))
    t = np.linspace(0, 20000, 300)
    ax.plot(t, np.sqrt(LAM_K ** 2 + (w2 * t / (2 * LAM_K)) ** 2), color=BLEU, label="paquet d'ondes linéaire (formule du chap. IX)")
    ax.plot(np.arange(0, 20001, 5000), larg, "o-", color=ORANGE, label="kink (simulation)")
    ax.set_xlabel("temps $t$"), ax.set_ylabel("largeur (nœuds)"), ax.legend(loc="upper left", fontsize=8.5)
    enregistrer(fig, "immortel")
    return {"largeur du kink": larg, "paquet à t=20000": float(np.sqrt(LAM_K ** 2 + (w2 * 20000 / (2 * LAM_K)) ** 2))}


# ================================================================ Chapitre XI
@figure
def fig_grille():
    c2 = 0.25
    k = np.linspace(-np.pi, np.pi, 301)
    KX, KY = np.meshgrid(k, k)
    W = np.arccos(1 - c2 * (2 - np.cos(KX) - np.cos(KY)))
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.55))
    ax = axs[0]
    ax.contour(KX, KY, W, levels=[0.1, 0.25, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], colors=BLEU, linewidths=0.8)
    ax.set_aspect("equal"), ax.set_xlabel("$k_x$"), ax.set_ylabel("$k_y$")
    ax.set_xticks([-np.pi, 0, np.pi]), ax.set_xticklabels([r"$-\pi$", "0", r"$\pi$"])
    ax.set_yticks([-np.pi, 0, np.pi]), ax.set_yticklabels([r"$-\pi$", "0", r"$\pi$"])
    ax.set_title(r"lignes de niveau de $\omega(k_x,k_y)$")
    # front d'onde : une impulsion ponctuelle sur la grille
    N = 301
    x = np.arange(N) - N // 2
    X, Y = np.meshgrid(x, x)
    u = np.exp(-(X ** 2 + Y ** 2) / (2 * 0.8 ** 2))
    um = u.copy()
    for _ in range(260):
        u, um = sim.pas(u, um, c2, lap=sim.lap_grille), u
    ax = axs[1]
    I = u * u
    for _ in range(3):   # léger lissage : on regarde l'intensité, pas les rides
        I = (4 * I + np.roll(I, 1, 0) + np.roll(I, -1, 0) + np.roll(I, 1, 1) + np.roll(I, -1, 1)) / 8
    ax.imshow(I ** 0.35, cmap="Blues", extent=(-N // 2, N // 2, -N // 2, N // 2), interpolation="bilinear")
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(130 * np.cos(th), 130 * np.sin(th), color=ORANGE, lw=0.8, ls="--")
    ax.set_title("un caillou dans la grille, $t=260$"), ax.set_xlabel("$x$"), ax.set_ylabel("$y$")
    ax.set_xticks([-100, 0, 100]), ax.set_yticks([-100, 0, 100])
    fig.tight_layout(w_pad=1.2)
    enregistrer(fig, "grille")
    table = []
    w = lambda kx, ky: np.arccos(1 - c2 * (2 - np.cos(kx) - np.cos(ky)))
    for K in (0.2, 1.0, 2.0, 2.8):
        va = c2 * np.sin(K) / np.sin(w(K, 0))
        kd = K / np.sqrt(2)
        vd = np.sqrt(2) * c2 * np.sin(kd) / np.sin(w(kd, kd))
        table.append(dict(k=K, axe=round(float(va), 4), diagonale=round(float(vd), 4), rapport=round(float(vd / va), 3)))
    return table


@figure
def fig_desaccord():
    """Deux nœuds couplés : l'échange d'énergie selon le désaccord Δ = V2 - V1."""
    c2 = 0.02
    fig, axs = plt.subplots(1, 3, figsize=(LARGEUR, 1.8), sharey=True)
    res = {}
    for ax, delta in zip(axs, (0.0, 0.04, 0.2)):
        V = np.array([0.1, 0.1 + delta])
        lap = lambda x: np.array([x[0] - x[1], x[1] - x[0]])
        u = np.array([1.0, 0.0])
        um = u.copy()
        A = []
        for t in range(420):
            A.append(u.copy())
            u, um = sim.pas(u, um, c2, V, lap=lap), u
        A = np.array(A)
        ax.plot(A[:, 0], color=BLEU, lw=0.6), ax.plot(A[:, 1], color=ORANGE, lw=0.9)
        ax.set_title(rf"$\Delta={delta:g}$".replace(".", "{,}"), fontsize=9)
        ax.set_xlabel("temps $t$")
        res[f"delta={delta:g}"] = round(float(np.abs(A[:, 1]).max()), 3)
    axs[0].set_ylabel("amplitude")
    axs[0].set_ylim(-1.55, 1.2)
    axs[0].text(10, -1.45, "nœud 1", color=BLEU, fontsize=8.5), axs[0].text(410, -1.45, "nœud 2", color=ORANGE, fontsize=8.5, ha="right")
    enregistrer(fig, "desaccord")
    return {"amplitude maximale transmise au nœud 2": res, "c²": c2}


@figure
def fig_prison():
    c2, N, T = 0.49, 6000, 1800
    n = np.arange(N)
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.4), gridspec_kw=dict(width_ratios=[1, 1.1]))
    res = {}
    profils = {}
    for W, coul in [(0.0, BLEU), (0.8, ORANGE), (1.2, ROUGE)]:
        toutes = []
        for graine in range(6):
            rng = np.random.default_rng(graine)
            V = rng.uniform(0, W, N) if W else 0.0
            u = np.exp(-(n - N // 2) ** 2 / (4 * 3.0 ** 2))
            um = u.copy()
            ts, ss = [], []
            for t in range(T + 1):
                if t % 100 == 0:
                    ts.append(t), ss.append(sim.centre_largeur(u * u)[1])
                u, um = sim.pas(u, um, c2, V), u
            toutes.append(ss)
            if graine == 0:
                profils[W] = u.copy()
            if W == 0:
                break
        moy = np.mean(toutes, axis=0)
        axs[0].semilogy(ts, moy, color=coul, label=f"$W={W:g}$".replace(".", "{,}"))
        res[f"W={W:g}"] = [round(float(moy[i]), 1) for i in (6, 12, 18)]
    axs[0].set_xlabel("temps $t$"), axs[0].set_ylabel("largeur (nœuds)"), axs[0].legend(loc="center right")
    axs[0].set_ylim(2, 3000)
    ax = axs[1]
    m = np.abs(n - N // 2) < 1500
    ax.plot(n[m] - N // 2, profils[0.0][m] ** 2 / np.max(profils[0.0] ** 2) + 1.2, color=BLEU, lw=0.6)
    ax.plot(n[m] - N // 2, profils[0.8][m] ** 2 / np.max(profils[0.8] ** 2), color=ORANGE, lw=0.6)
    ax.text(-1450, 1.95, "monde ordonné : tout est parti", fontsize=8.5, color=BLEU)
    ax.text(-1450, 0.75, "monde accidenté :\ntout est resté", fontsize=8.5, color=ORANGE)
    ax.set_yticks([]), ax.set_xlabel("nœud (à $t=1800$)"), ax.set_ylabel("intensité $u^2$")
    fig.tight_layout(w_pad=1.2)
    enregistrer(fig, "prison")
    return res


@figure
def fig_bail():
    c2, N = 0.49, 4000
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.3))
    res = {}
    for W, coul in [(0.02, BLEU), (0.08, ORANGE)]:
        toutes = []
        for graine in range(8):
            rng = np.random.default_rng(graine)
            V = rng.uniform(0, W, N)
            u, um = sim.paquet(N, N // 2, 20, 0.9, c2)
            P0, ts, ps = sim.elan(u, um), [], []
            for t in range(3001):
                if t % 100 == 0:
                    ts.append(t), ps.append(sim.elan(u, um) / P0)
                u, um = sim.pas(u, um, c2, V), u
            toutes.append(ps)
            ax.plot(ts, ps, color=coul, lw=0.5, alpha=0.35)
        moy = np.mean(toutes, axis=0)
        ax.plot(ts, moy, color=coul, lw=1.8, label=f"$W={W:g}$".replace(".", "{,}"))
        res[f"W={W:g}"] = [round(float(moy[i]), 2) for i in (0, 5, 10, 15, 20, 25, 30)]
    ax.axhline(0, color=PALE, lw=0.8)
    ax.set_xlabel("temps $t$"), ax.set_ylabel("$P(t)/P(0)$"), ax.legend(loc="center right")
    enregistrer(fig, "bail")
    return res


@figure
def fig_redshift():
    N, T = 64, 40000
    n = np.arange(N)
    k = 2 * np.pi * 14 / N
    c2_de = lambda t: 0.49 + (0.20 - 0.49) * t / T
    w = sim.omega(k, c2_de(0))
    u, um = np.cos(k * n), np.cos(k * n + w)
    ts, ws, Es, Ps = [], [], [], []
    for t in range(T + 1):
        c2 = c2_de(t)
        if t % 1000 == 0:
            ts.append(t), ws.append(sim.omega(k, c2)), Es.append(sim.energie(u, um, c2)), Ps.append(sim.elan(u, um))
        u, um = sim.pas(u, um, c2), u
    ts, ws, Es, Ps = map(np.array, (ts, ws, Es, Ps))
    fig, ax = plt.subplots(figsize=(LARGEUR, 2.4))
    ax.plot(ts, ws / ws[0], color=BLEU, label=r"fréquence $\omega$")
    ax.plot(ts, Es / Es[0], color=ROUGE, label="énergie $E$")
    ax.plot(ts, (Es / ws) / (Es[0] / ws[0]), color=VERT, ls="--", label=r"$E/\omega$")
    ax.plot(ts, (Es / np.sin(ws)) / (Es[0] / np.sin(ws[0])), color=ORANGE, lw=2, label=r"$E/\sin\omega$")
    ax.set_xlabel("temps $t$"), ax.set_ylabel("valeur relative"), ax.set_ylim(0.5, 1.15)
    ax.legend(loc="lower left", ncol=2)
    enregistrer(fig, "redshift")
    i = [0, 8, 16, 24, 32, 40]
    return {"t": ts[i].tolist(), "omega": ws[i].round(3).tolist(), "E": Es[i].round(4).tolist(),
            "E/omega": (Es / ws)[i].round(4).tolist(), "E/sin omega": (Es / np.sin(ws))[i].round(4).tolist(),
            "P": Ps[i].round(4).tolist(), "P/sin k": float(Ps[0] / np.sin(k))}


# ============================================================ Chapitre XII
C2_Q, V0_Q = 0.25, 0.1
OM_Q = float(np.arccos(1 - V0_Q / 2))          # fréquence de repos exacte


def _hamiltonien(N, dV):
    I = np.eye(N)
    return C2_Q * (2 * I - np.roll(I, 1, 0) - np.roll(I, -1, 0)) + np.diag(dV)


def _aiguilles(u, um, t):
    """Retrouve ψ à partir des deux photographies : u(t) = Re(ψ e^{-iΩt})."""
    c1, s1 = np.cos(OM_Q * t), np.sin(OM_Q * t)
    c0, s0 = np.cos(OM_Q * (t - 1)), np.sin(OM_Q * (t - 1))
    det = c1 * s0 - s1 * c0
    return (u * s0 - um * s1) / det + 1j * (c1 * um - c0 * u) / det


@figure
def fig_schrodinger():
    N, n0, sig, k0 = 500, 150, 10.0, 0.08
    n = np.arange(N)
    H = _hamiltonien(N, np.zeros(N))
    mu, Phi = np.linalg.eigh(H)
    psi0 = np.exp(-(n - n0) ** 2 / (4 * sig ** 2)) * np.exp(1j * k0 * n)
    a = Phi.T @ psi0
    w = np.arccos(np.cos(OM_Q) - mu / 2)
    champ = lambda t: np.real(Phi @ (a * np.exp(-1j * w * t)))
    schro = lambda t: Phi @ (a * np.exp(-1j * mu / (2 * np.sin(OM_Q)) * t))
    u, um = champ(0), champ(-1)
    lignes, gardes = [], {}
    for t in range(3001):
        if t % 1000 == 0:
            p, s_ = _aiguilles(u, um, t), schro(t)
            x1, l1 = sim.centre_largeur(abs(p) ** 2)
            x2, l2 = sim.centre_largeur(abs(s_) ** 2)
            lignes.append(dict(t=t, centre_champ=float(x1), largeur_champ=float(l1), centre_schrodinger=float(x2),
                               largeur_schrodinger=float(l2), somme_psi2=float((abs(p) ** 2).sum())))
            gardes[t] = (u.copy(), abs(p), abs(s_))
        u, um = sim.pas(u, um, C2_Q, V0_Q), u
    fig, axs = plt.subplots(2, 1, figsize=(LARGEUR, 3.3), sharex=True)
    for ax, t in zip(axs, (0, 2000)):
        uu, p, s_ = gardes[t]
        ax.plot(n, uu, color=BLEU, lw=0.8, label="champ réel $u_n$")
        ax.plot(n, s_, color=ORANGE, lw=1.8, label=r"$|\psi_n|$ prédit par Schrödinger")
        ax.plot(n, -s_, color=ORANGE, lw=1.8)
        ax.plot(n[::6], p[::6], "o", ms=2.6, color=ENCRE, label=r"$|\psi_n|$ lu sur le champ")
        lim = 1.15 if t == 0 else 0.55
        ax.set_xlim(60, 480), ax.set_ylim(-lim, lim), ax.set_yticks([-1, 0, 1] if t == 0 else [-0.5, 0, 0.5])
        ax.text(0.99, 0.86, f"$t={t}$".replace("2000", r"2\,000"), transform=ax.transAxes, ha="right")
    axs[0].legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.32), handlelength=1.4, columnspacing=1.2)
    axs[1].set_xlabel("nœud $n$")
    fig.tight_layout(h_pad=0.4)
    enregistrer(fig, "schrodinger")
    return dict(Omega=OM_Q, sinOmega=float(np.sin(OM_Q)), vitesse_schrodinger=float(C2_Q * k0 / np.sin(OM_Q)),
                vitesse_exacte=float(sim.v_groupe(k0, C2_Q, V0_Q)), lignes=lignes)


@figure
def fig_niveaux():
    N, M, D = 200, 16, 0.3
    g = 92
    dV = np.full(N, D)
    dV[g:g + M] = 0
    mu, Phi = np.linalg.eigh(_hamiltonien(N, dV))
    lies = mu[mu < D][:4]
    exactes = np.arccos(np.cos(OM_Q) - lies / 2)
    schro = OM_Q + lies / (2 * np.sin(OM_Q))
    boite = OM_Q + C2_Q * (np.pi * np.arange(1, 5) / (M + 1)) ** 2 / (2 * np.sin(OM_Q))
    # l'expérience : on frappe un nœud du puits et on écoute
    u = np.zeros(N)
    u[g + 3] = 1.0
    um, T = u.copy(), 2 ** 16
    rec = np.empty(T)
    for t in range(T):
        rec[t] = u[g + 3]
        u, um = sim.pas(u, um, C2_Q, V0_Q + dV), u
    S = np.abs(np.fft.rfft(rec * np.hanning(T))) ** 2
    f = 2 * np.pi * np.fft.rfftfreq(T)
    pics = [i for i in range(1, len(S) - 1) if S[i] > S[i - 1] and S[i] > S[i + 1] and S[i] > 2e-2 * S.max()]
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.6), gridspec_kw=dict(width_ratios=[1.1, 1]))
    ax = axs[0]
    x = np.arange(g - 8, g + M + 8)
    ax.fill_between(x, 0, dV[x] / D * 0.5, step="mid", color=PALE, lw=0)
    for j, coul in zip(range(3), (BLEU, ORANGE, VERT)):
        phi = Phi[:, j] * np.sign(Phi[g + 2, j])
        niveau = 0.62 + 0.5 * j
        ax.axhline(niveau, color=GRIS, lw=0.5, ls=":")
        ax.plot(x, niveau + 0.55 * phi[x] / abs(phi).max() * 0.38, "-o", ms=2.2, color=coul, lw=1.1)
        ax.text(x[-1] + 0.5, niveau, f"$\\omega_{j + 1}$", va="center", color=coul)
    ax.text(g - 7.5, 0.2, "murs", color=GRIS, fontsize=8.5)
    ax.set_yticks([]), ax.set_xlabel("nœud $n$"), ax.spines["left"].set_visible(False)
    ax.set_title("les formes piégées", loc="left")
    ax = axs[1]
    m = (f > 0.3) & (f < 0.62)
    ax.semilogy(f[m], S[m] / S.max(), color=ENCRE, lw=0.9)
    for wj, coul in zip(exactes[:3], (BLEU, ORANGE, VERT)):
        ax.axvline(wj, color=coul, lw=0.9, ls="--", zorder=0)
    ax.axvline(OM_Q, color=GRIS, lw=0.7, ls=":")
    ax.text(OM_Q + 0.004, 2e-9, r"$\Omega$", color=GRIS)
    ax.set_ylim(1e-9, 5), ax.set_xlabel(r"fréquence $\omega$"), ax.set_yticks([])
    ax.set_title("ce qu'on entend au nœud frappé", loc="left")
    fig.tight_layout(w_pad=1.2)
    enregistrer(fig, "niveaux")
    return dict(mu=[float(v) for v in lies], frequences_exactes=[float(v) for v in exactes],
                schrodinger=[float(v) for v in schro], boite_a_la_main=[float(v) for v in boite],
                pics_mesures=[float(f[i]) for i in pics][:5])


@figure
def fig_tunnel():
    N, k0, sig, D = 3000, 0.2, 60.0, 0.02
    w0, vg = sim.omega(k0, C2_Q, V0_Q), sim.v_groupe(k0, C2_Q, V0_Q)
    kap = float(np.arccosh(1 + (np.cos(w0) - np.cos(OM_Q) + D / 2) / C2_Q))
    largeurs, mesures, formule, image = [0, 4, 8, 12, 16, 20, 24], [], [], None
    for wd in largeurs:
        dV = np.zeros(N)
        dV[1500:1500 + wd] = D
        u, um = sim.paquet(N, 1000, sig, k0, C2_Q, V0_Q)
        E0 = sim.energie(u, um, C2_Q, V0_Q + dV)
        for t in range(int(1200 / vg)):
            u, um = sim.pas(u, um, C2_Q, V0_Q + dV), u
        d = 0.5 * (u - um) ** 2 + 0.5 * u * (C2_Q * sim.lap_anneau(um) + (V0_Q + dV) * um)
        mesures.append(float(d[1500 + wd:2900].sum() / E0))
        formule.append(float(1 / (1 + ((k0 ** 2 + kap ** 2) ** 2 / (4 * k0 ** 2 * kap ** 2)) * np.sinh(kap * wd) ** 2)))
        if wd == 8:
            image = (u.copy(), d.copy())
    fig, axs = plt.subplots(1, 2, figsize=(LARGEUR, 2.5), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]
    n = np.arange(N)
    ax.axvspan(1500, 1508, color=ORANGE, alpha=0.35, lw=0)
    ax.plot(n, image[0], color=BLEU, lw=0.7)
    ax.set_xlim(250, 2750), ax.set_xlabel("nœud $n$"), ax.set_yticks([0])
    ax.text(700, 0.82, "réfléchi : $85\\,\\%$", ha="center", color=BLEU, fontsize=8.5)
    ax.text(2250, 0.82, "passé : $15\\,\\%$", ha="center", color=BLEU, fontsize=8.5)
    ax.text(1504, -1.0, "barrière", ha="center", color=ORANGE, fontsize=8.5)
    ax.set_ylim(-1.15, 1.0)
    ax.set_title("après le choc (barrière de 8 nœuds)", loc="left")
    ax = axs[1]
    ww = np.linspace(0, 24, 100)
    ax.semilogy(ww, np.exp(-2 * kap * ww), color=GRIS, lw=1, ls="--", label=r"$e^{-2\kappa w}$")
    ax.semilogy(ww, 1 / (1 + ((k0 ** 2 + kap ** 2) ** 2 / (4 * k0 ** 2 * kap ** 2)) * np.sinh(kap * ww) ** 2),
                color=ORANGE, label="formule complète")
    ax.semilogy(largeurs, mesures, "o", ms=4, color=ENCRE, label="simulation")
    ax.set_xlabel("largeur $w$ de la barrière"), ax.set_ylabel("fraction transmise")
    ax.legend(loc="lower left")
    fig.tight_layout(w_pad=1.2)
    enregistrer(fig, "tunnel")
    return dict(omega_paquet=float(w0), kappa=kap, largeurs=largeurs, transmis_mesure=mesures, formule_complete=formule,
                exp_simple=[float(np.exp(-2 * kap * w_)) for w_ in largeurs],
                energie_cinetique=float(w0 - OM_Q), hauteur_barriere=float(D / (2 * np.sin(OM_Q))))


# ============================================================ Vérifications
@figure
def fig_verifications():
    """Pas de figure ici : les nombres des encadrés « Expérience » qui ne
    sortent d'aucune figure."""
    r = {}
    # chap. VI : vitesse d'un paquet, énergie pendant l'étalement
    c2, N = 0.49, 2400
    u, um = sim.paquet(N, 200, 5.0, 1.0, c2)
    E0, x0 = sim.energie(u, um, c2), sim.centre_largeur(u * u)[0]
    for _ in range(2000):
        u, um = sim.pas(u, um, c2), u
    r["VI paquet k0=1 c=0.7"] = dict(
        avance=float(sim.centre_largeur(u * u)[0] - x0), vitesse=float((sim.centre_largeur(u * u)[0] - x0) / 2000),
        variation_relative_energie=float(abs(sim.energie(u, um, c2) - E0) / E0),
        vitesse_de_phase=float(sim.omega(1.0, c2)))
    # chap. VII : les deux ressemblances varient, leur demi-différence non
    rng = np.random.default_rng(0)
    u, um = rng.normal(size=12), rng.normal(size=12)
    lignes = []
    for _ in range(3):
        lignes.append(dict(R=float(u @ np.roll(um, 1)), G=float(u @ np.roll(um, -1)), P=float(sim.elan(u, um))))
        u, um = sim.pas(u, um, c2), u
    r["VII ressemblances (anneau 12, champ aléatoire)"] = lignes
    # chap. VIII : champ et potentiel aléatoires — E conservée, ΔP conforme au théorème
    u, um, V = rng.normal(size=40), rng.normal(size=40), rng.uniform(0, 0.5, 40)
    E0, ecartE, ecartP = sim.energie(u, um, c2, V), 0.0, 0.0
    for _ in range(300):
        prevu = -0.5 * np.sum((np.roll(V, -1) - V) * u * np.roll(u, -1))
        suiv = sim.pas(u, um, c2, V)
        ecartP = max(ecartP, abs(sim.elan(suiv, u) - sim.elan(u, um) - prevu))
        u, um = suiv, u
        ecartE = max(ecartE, abs(sim.energie(u, um, c2, V) - E0))
    r["VIII potentiel aléatoire, 300 pas"] = dict(ecart_max_energie=ecartE, ecart_max_force=ecartP)
    # chap. VIII : vitesse d'un paquet avec et sans masse
    for V0 in (0.0, 0.3):
        u, um = sim.paquet(4000, 300, 20.0, 0.9, c2, V0)
        x0 = sim.centre_largeur(u * u)[0]
        for _ in range(2000):
            u, um = sim.pas(u, um, c2, V0), u
        r[f"VIII vitesse paquet k0=0.9, V0={V0:g}"] = dict(
            mesuree=float((sim.centre_largeur(u * u)[0] - x0) / 2000), formule=float(sim.v_groupe(0.9, c2, V0)))
    # chap. X : énergie du kink au repos, sur le réseau
    n = np.arange(1200)
    u = sim.kink(n, 600, LAM_K)
    r["X énergie du kink au repos"] = dict(mesuree=float(sim.densite_pendules(u, u, C_K ** 2, G_K).sum()),
                                           formule=float(8 * C_K * np.sqrt(G_K)))
    return r


# ------------------------------------------------------------------ pilote
def generer(noms=None, verbeux=True):
    noms = list(noms or FIGURES)
    noms = [m for n in noms for m in ([n] if n in FIGURES else                  # « etabli » vaut pour tous les etabli-…
                                      [f for f in FIGURES if f.startswith(n)] or [n])]
    fichier = SORTIE / "nombres.json"
    nombres = json.loads(fichier.read_text()) if fichier.exists() else {}
    for nom in noms:
        if nom not in FIGURES:
            raise SystemExit(f"figure inconnue : {nom} (connues : {', '.join(FIGURES)})")
        if verbeux:
            print(f"  figure {nom}", flush=True)
        r = FIGURES[nom]()
        if r is not None:
            nombres[nom] = r
    SORTIE.mkdir(exist_ok=True)
    fichier.write_text(json.dumps(nombres, indent=1, ensure_ascii=False, default=float))


def manquantes():
    """Les figures dont un fichier manque (une fonction peut en produire plusieurs : attribut `fichiers`)."""
    return [n for n, f in FIGURES.items() if n != "verifications"
            and not all((SORTIE / f"{x}.pdf").exists() for x in getattr(f, "fichiers", [n]))]


from . import etablis  # noqa: E402,F401  (enregistre les films « À l'établi »)


if __name__ == "__main__":
    from livre import figures as _module   # le module importé, pas sa copie « __main__ »
    _module.generer(sys.argv[1:])
