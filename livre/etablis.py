"""Les films « À l'établi » : une image par geste, en relief.

Chaque fonction rejoue un petit calcul que le lecteur fait à la main, et
enregistre une image par étape (figures/etabli-<nom>-<étape>.pdf/.png).
Les nombres renvoyés sont ceux qui figurent dans le texte.
"""
import matplotlib.pyplot as plt
import numpy as np

from . import rendu as R
from . import sim
from .figures import (BLEU, ENCRE, FIGURES, GRIS, LARGEUR, ORANGE, PALE, ROUGE, VERT, enregistrer)

VIGNETTE = (2.45, 1.75)


def film(*fichiers):
    """Enregistre la fonction comme figure, et déclare les fichiers qu'elle produit."""
    def deco(f):
        nom = f.__name__[4:].replace("_", "-")
        f.fichiers = [f"{nom}-{x}" for x in fichiers]
        FIGURES[nom] = f
        return f
    return deco


def image(nom, dessin, taille=VIGNETTE):
    fig, ax = plt.subplots(figsize=taille)
    dessin(ax)
    fig.subplots_adjust(0, 0, 1, 1)
    enregistrer(fig, nom)


def bande(nom, n, dessin, hauteur=1.45, lignes=1):
    fig, axs = plt.subplots(lignes, n, figsize=(LARGEUR, hauteur * lignes), squeeze=False)
    for k, ax in enumerate(axs.flat):
        dessin(ax, k)
    fig.subplots_adjust(0, 0, 1, 0.9 if lignes == 1 else 0.94, wspace=0.02, hspace=0.12)
    enregistrer(fig, nom)


def _c1(u, um):
    """c = 1 sur une rangée : demain = voisin de gauche + voisin de droite − hier."""
    v = np.zeros_like(u)
    v[1:-1] = u[:-2] + u[2:] - um[1:-1]
    return v


def _elan(u, um):
    Rr, G = float(u[1:] @ um[:-1]), float(u[:-1] @ um[1:])
    return Rr, G, 0.5 * (Rr - G)


# ------------------------------------------------------------------ chap. I
@film("champ", "laplacien", "liens")
def fig_etabli_laplacien():
    pos = np.array([(0, 2.0), (0, -0.2), (1.6, 0.9), (3.3, 0.9), (5.0, 0.9)])
    liens = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4)]
    u = np.array([3.0, 1, 4, 0, 2])
    Lu = sim.laplacien(liens, 5) @ u
    carres = [(u[a] - u[b]) ** 2 for a, b in liens]
    kw = dict(liens=liens, noms="ABCDE", h=0.42, r=0.3, zlim=(0, 4))
    image("etabli-laplacien-champ", lambda ax: R.scene(ax, pos, u, **kw))
    image("etabli-laplacien-liens", lambda ax: R.scene(ax, pos, u, sur_liens=[R.fraction(c) for c in carres], **kw))
    image("etabli-laplacien-laplacien", lambda ax: R.scene(ax, pos, Lu, liens=liens, noms="ABCDE", h=0.2, r=0.3,
                                                             couleur=ROUGE, negatif=BLEU, zlim=(-6, 8)), taille=(2.45, 2.3))
    return dict(u=u.tolist(), Lu=Lu.tolist(), somme_Lu=float(Lu.sum()), carres=carres, uLu=float(u @ Lu))


# ----------------------------------------------------------------- chap. II
@film("0", "1", "2", "3", "histoire")
def fig_etabli_diffusion():
    pos, liens = R.chaine(9, -4)
    u = np.zeros(9)
    u[4] = 16
    lignes = []
    for t in range(4):
        image(f"etabli-diffusion-{t}", lambda ax: R.scene(ax, pos, u, liens, h=0.2, r=0.33, zlim=(0, 16)),
              taille=(2.45, 1.55))
        lignes.append(dict(t=t, u=u.tolist(), somme=float(u.sum()), sommet=float(u.max()),
                           rugosite=float(np.sum(np.diff(u) ** 2))))
        u = u - 0.25 * sim.lap_chaine(u)
    u = np.zeros(13)
    u[6] = 16
    etats = []
    for t in range(9):
        etats.append(u.copy())
        u = u - 0.25 * sim.lap_chaine(u)
    image("etabli-diffusion-histoire", lambda ax: R.histoire(ax, etats, x=np.arange(-6, 7), h=0.22, pas=0.85,
          instants=[f"tour {k}" for k in range(9)]), taille=(LARGEUR * 0.8, 2.9))
    return lignes


# ---------------------------------------------------------------- chap. III
def _scission(nb, taille=13):
    u = np.zeros(taille)
    m = taille // 2
    u[m - 1:m + 2] = [1, 2, 1]
    um, etats = u.copy(), []
    for t in range(nb):
        etats.append((u.copy(), um.copy()))
        u, um = _c1(u, um), u
    return etats


@film("0", "1", "2", "retour")
def fig_etabli_scission():
    etats = _scission(4)
    pos, liens = R.chaine(9, -4)
    kw = dict(liens=liens, h=0.75, r=0.33, zlim=(0, 2), recul=1.5)
    for t in range(3):
        u, um = etats[t][0][2:11], etats[t][1][2:11]
        image(f"etabli-scission-{t}", lambda ax: R.scene(ax, pos, u, hier=um, **kw), taille=(2.45, 1.6))
    # le retour : on échange aujourd'hui et hier à l'instant 3, et on rejoue la règle
    u, um = etats[3][1], etats[3][0]
    retour = []
    for t in range(4):
        retour.append((u.copy(), um.copy()))
        u, um = _c1(u, um), u
    tout = [e[0] for e in etats] + [e[0] for e in retour[1:]]
    noms = ["$t=0$", "$t=1$", "$t=2$", "$t=3$ : on échange", "puis $1$ pas", "$2$ pas", "$3$ pas"]
    image("etabli-scission-retour", lambda ax: R.histoire(ax, tout, x=np.arange(-6, 7), h=0.7, pas=0.95, instants=noms),
          taille=(LARGEUR * 0.8, 2.7))
    return dict(aller=[e[0].tolist() for e in etats], retour=[e[0].tolist() for e in retour])


# ----------------------------------------------------------------- chap. IV
@film("0", "1", "2", "bilan")
def fig_etabli_energie():
    etats = _scission(5)
    pos, liens = R.chaine(9, -4)
    lignes = []
    for t, (u, um) in enumerate(etats):
        K = 0.5 * float(np.sum((u - um) ** 2))
        G = 0.5 * float(u @ sim.lap_chaine(um))
        lignes.append(dict(t=t, mouvement=K, forme=G, total=K + G))
        if t < 3:
            image(f"etabli-energie-{t}", lambda ax: R.scene(ax, pos, u[2:11], liens, hier=um[2:11], h=0.75, r=0.33,
                                                             zlim=(0, 2), recul=1.5), taille=(2.45, 1.6))
    fig, ax = plt.subplots(figsize=(LARGEUR * 0.72, 1.8))
    ts = np.arange(len(lignes))
    ax.axhline(0, color=GRIS, lw=0.6)
    ax.bar(ts - 0.17, [l["mouvement"] for l in lignes], color=ORANGE, width=0.3, label="mouvement")
    ax.bar(ts + 0.17, [l["forme"] for l in lignes], color=BLEU, width=0.3, label="forme")
    ax.plot(ts, [l["total"] for l in lignes], "D-", color=ENCRE, ms=4, lw=0.8, label="total")
    ax.set_xticks(ts), ax.set_xticklabels([f"instant {t}" for t in ts]), ax.set_yticks([-1, 0, 1, 2, 3])
    ax.set_ylim(-1.4, 4.4), ax.spines["bottom"].set_visible(False), ax.tick_params(axis="x", length=0)
    ax.legend(ncol=3, loc="upper right")
    enregistrer(fig, "etabli-energie-bilan")
    return lignes


# ------------------------------------------------------------------ chap. V
@film("debut", "fin", "notes")
def fig_etabli_quatre_notes():
    c2 = 0.5
    pos, liens = R.anneau(4, 1.0)
    u = np.array([1.0, 0, 0, 0])
    um, etats = u.copy(), []
    for t in range(13):
        etats.append(u.copy())
        u, um = sim.pas(u, um, c2), u
    kw = dict(liens=liens, h=0.9, r=0.26, zlim=(-0.5, 1), marge=0.55, taille=7)
    bande("etabli-quatre-notes-debut", 4, lambda ax, k: R.scene(ax, pos, etats[k], titre=f"image {k}", **kw))
    bande("etabli-quatre-notes-fin", 4, lambda ax, k: R.scene(ax, pos, etats[k + 9], titre=f"image {k + 9}", **kw))
    notes = [np.ones(4), np.array([1.0, 0, -1, 0]), np.array([0.0, 1, 0, -1]), np.array([1.0, -1, 1, -1])]
    noms = ["le fond", "une ondulation", "sa jumelle", "le zigzag"]
    bande("etabli-quatre-notes-notes", 4, lambda ax, k: R.scene(
        ax, pos, notes[k], titre=noms[k], couleur=[GRIS, VERT, VERT, ORANGE][k], negatif=[GRIS, VERT, VERT, ORANGE][k],
        etiquettes=False, liens=liens, h=0.7, r=0.26, zlim=(-1, 1), marge=0.55))
    return [e.tolist() for e in etats]


# ----------------------------------------------------------------- chap. VI
@film("cos", "sin", "somme")
def fig_etabli_relais():
    n, w = np.arange(4), np.pi / 3
    pos, liens = R.anneau(4, 1.0)
    kw = dict(liens=liens, h=0.75, r=0.26, zlim=(-1, 1), marge=0.55, taille=7)
    a = [np.cos(np.pi * n / 2) * np.cos(w * t) for t in range(4)]
    b = [np.sin(np.pi * n / 2) * np.sin(w * t) for t in range(4)]
    for nom, vals, coul in (("cos", a, BLEU), ("sin", b, VERT), ("somme", [x + y for x, y in zip(a, b)], ORANGE)):
        bande(f"etabli-relais-{nom}", 4, lambda ax, k: R.scene(
            ax, pos, np.round(vals[k], 12), titre=f"$t={k}$", couleur=coul, negatif=coul, **kw))
    u, um = np.cos(np.pi * n / 2), np.cos(np.pi * n / 2 + w)
    return dict(somme=[(x + y).round(4).tolist() for x, y in zip(a, b)],
                ecart_regle=float(np.abs(sim.pas(u, um, 0.5) - np.cos(np.pi * n / 2 - w)).max()))


# ---------------------------------------------------------------- chap. VII
@film("droite", "gauche", "tout")
def fig_etabli_pesee():
    u, um = _scission(4)[3]
    x = np.arange(-6, 7)
    pos, liens = R.chaine(11, -5)
    r = {}
    for nom, masque in (("droite", x > 0), ("gauche", x < 0), ("tout", x > -99)):
        a, b = u * masque, um * masque
        image(f"etabli-pesee-{nom}", lambda ax: R.scene(ax, pos, a[1:12], liens, hier=b[1:12], h=0.75, r=0.33,
                                                        zlim=(0, 1.6), recul=1.5), taille=(2.45, 1.35))
        Rr, G, P = _elan(a, b)
        E = 0.5 * float(np.sum((a - b) ** 2)) + 0.5 * float(a @ sim.lap_chaine(b))
        r[nom] = dict(R=Rr, G=G, P=P, E=E)
    return r


# --------------------------------------------------------------- chap. VIII
@film("2", "4", "5", "6", "8", "histoire")
def fig_etabli_mur():
    N, mur = 11, 9
    pos, liens = R.chaine(N)
    um, u = np.zeros(N), np.zeros(N)
    um[2:5], u[3:6] = [1, 2, 1], [1, 2, 1]
    lignes = []
    for t in range(9):
        lignes.append(dict(t=t, u=u.tolist(), P=_elan(u, um)[2]))
        if t in (2, 4, 5, 6, 8):
            def dessin(ax):
                R.scene(ax, pos[3:mur], u[3:mur], [(i, i + 1) for i in range(mur - 4)], hier=um[3:mur], h=0.6,
                        r=0.33, zlim=(-2, 2.4), recul=1.5, marge=0.9, mur=(mur, 0.75, 2.3))
            image(f"etabli-mur-{t}", dessin, taille=(2.45, 1.85))
        v = _c1(u, um)
        v[mur:] = 0
        u, um = v, u
    image("etabli-mur-histoire", lambda ax: R.histoire(
        ax, [np.array(l["u"])[:mur + 1] for l in lignes], h=0.5, pas=0.95, mur=mur,
        instants=[f"$t={l['t']}$ ,  $P=" + R.fraction(l["P"]) + "$" for l in lignes]), taille=(LARGEUR * 0.8, 3.3))
    return lignes


# ----------------------------------------------------------------- chap. IX
@film("1", "3", "57", "8")
def fig_etabli_accord():
    idx = np.arange(8)                       # le nœud 0 devant, les autres en rond
    n = np.where(idx > 4, idx - 8, idx)
    pos, liens = R.anneau(8, 1.9)
    notes = [np.ones(8), 2 * np.cos(np.pi * n / 4), 2 * np.cos(np.pi * n / 2), 2 * np.cos(3 * np.pi * n / 4),
             np.cos(np.pi * n)]
    sommes = np.cumsum(notes, axis=0).round(12)
    kw = dict(liens=liens, h=0.33, r=0.3, zlim=(-1, 8), marge=0.6, taille=7)
    image("etabli-accord-1", lambda ax: R.scene(ax, pos, sommes[0], **kw), taille=(2.45, 2.2))
    image("etabli-accord-3", lambda ax: R.scene(ax, pos, sommes[1], **kw), taille=(2.45, 2.2))
    bande("etabli-accord-57", 2, lambda ax, k: R.scene(ax, pos, sommes[2 + k], titre=["cinq notes", "sept notes"][k], **kw),
          hauteur=2.3)
    image("etabli-accord-8", lambda ax: R.scene(ax, pos, sommes[4], **kw), taille=(2.45, 2.2))
    return [dict(notes=k, profil=dict(zip(map(int, n), map(float, s)))) for k, s in zip((1, 3, 5, 7, 8), sommes)]


# ------------------------------------------------------------------ chap. X
def _triangle(ax, a, b, h):
    """Triangle rectangle : hypoténuse h (c'est c), côté horizontal a (la vitesse), vertical b (ce qui reste)."""
    th = np.linspace(0, np.pi / 2, 80)
    ax.plot(h * np.sin(th), h * np.cos(th), color=GRIS, lw=0.7, ls=":")
    ax.fill([0, a, a], [0, 0, b], color=PALE, alpha=0.6, lw=0)
    ax.plot([0, a], [0, 0], color=BLEU, lw=2), ax.plot([a, a], [0, b], color=ORANGE, lw=2)
    ax.plot([0, a], [0, b], color=ENCRE, lw=2)
    ax.text(a / 2, -0.09 * h, f"vitesse : {R.fraction(a)}", ha="center", va="top", color=BLEU, fontsize=8)
    ax.text(a + 0.04 * h, b / 2, f"reste : {R.fraction(b)}", va="center", color=ORANGE, fontsize=8)
    ax.text(a / 2 - 0.05 * h, b / 2 + 0.05 * h, f"$c$ : {R.fraction(h)}", ha="right", color=ENCRE, fontsize=8)
    ax.set_xlim(-0.12 * h, 1.5 * h), ax.set_ylim(-0.22 * h, 1.08 * h), ax.set_aspect("equal"), ax.axis("off")


@film("06", "08", "limite", "horloges")
def fig_etabli_triangle():
    image("etabli-triangle-06", lambda ax: _triangle(ax, 3, 4, 5), taille=(2.45, 1.9))
    image("etabli-triangle-08", lambda ax: _triangle(ax, 4, 3, 5), taille=(2.45, 1.9))
    image("etabli-triangle-limite", lambda ax: _triangle(ax, 24, 7, 25), taille=(2.45, 1.9))

    def horloges(ax, _):
        angles = 2 * np.pi * np.array([0, 0, 0.02, 0.08, 0.2, 0.38, 0.62, 0.8, 0.92, 0.98, 1, 1])
        th = np.linspace(0, 2 * np.pi, 60)
        for k, a in enumerate(angles):
            ax.plot(k * 2.4 + np.cos(th), np.sin(th), color=PALE, lw=1)
            ax.plot([k * 2.4, k * 2.4 + 0.92 * np.sin(a)], [0, -0.92 * np.cos(a)], color=ORANGE, lw=1.8,
                    solid_capstyle="round")
            ax.plot([k * 2.4], [0], "o", ms=2.5, color=ENCRE)
        ax.plot([-1, 27.4], [0, 0], color=GRIS, lw=0.6, zorder=0)
        ax.set_aspect("equal"), ax.axis("off"), ax.set_xlim(-1.3, 27.7), ax.set_ylim(-1.2, 1.2)
    bande("etabli-triangle-horloges", 1, horloges, hauteur=0.55)
    return [dict(v=v, reste=float(np.sqrt(1 - v * v)), largeur=float(10 * np.sqrt(1 - v * v)),
                 energie=float(0.2 / np.sqrt(1 - v * v))) for v in (0.6, 0.8, 0.96)]


# ----------------------------------------------------------------- chap. XI
@film("0", "1", "2", "3")
def fig_etabli_losange():
    c2 = 0.25
    u = np.zeros((9, 9))
    u[4, 4] = 4
    um, etats = u.copy(), []
    for t in range(4):
        etats.append(u.copy())
        u, um = sim.pas(u, um, c2, lap=sim.lap_grille), u
    pos, liens = R.grille(7, 7)
    for t in range(4):
        f = etats[t][1:8, 1:8]
        image(f"etabli-losange-{t}", lambda ax: R.scene(ax, pos, f.ravel(), liens, h=0.55, r=0.27, zlim=(-3, 4),
                                                        taille=6, marge=0.5, etiquettes=t < 3), taille=(2.45, 2.25))
    return [dict(t=t, centre=float(f[4, 4]), voisin=float(f[4, 5]), axe2=float(f[4, 6]), diagonale=float(f[5, 5]),
                 somme=float(f.sum())) for t, f in enumerate(etats)]


# ---------------------------------------------------------------- chap. XII
def _cadran(ax, x0, z, couleur, pousse=None, nom=None):
    th = np.linspace(0, 2 * np.pi, 80)
    ax.plot(x0 + np.cos(th), np.sin(th), color=PALE, lw=1.1)
    ax.plot([x0 - 1, x0 + 1], [0, 0], color=PALE, lw=0.5), ax.plot([x0, x0], [-1, 1], color=PALE, lw=0.5)
    if pousse is not None and abs(pousse) > 1e-9:
        ax.annotate("", xy=(x0 + z.real + pousse.real, z.imag + pousse.imag), xytext=(x0 + z.real, z.imag),
                    arrowprops=dict(arrowstyle="->", color=ENCRE, lw=0.9, ls="--", shrinkA=0, shrinkB=0))
    if abs(z) > 1e-9:
        ax.annotate("", xy=(x0 + z.real, z.imag), xytext=(x0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=couleur, lw=1.8, shrinkA=0, shrinkB=0))
    ax.plot([x0], [0], "o", ms=2.5, color=ENCRE)
    if nom:
        ax.text(x0, -1.32, nom, ha="center", va="top", fontsize=7.5, color=couleur)


@film("1", "2", "film")
def fig_etabli_aiguilles():
    def paire(ax, a, pousses=False, noms=True):
        z1, z2 = np.cos(a) + 0j, 1j * np.sin(a)
        d = 0.45
        _cadran(ax, 0, z1, BLEU, 1j * z2 * d if pousses else None, "nœud 1" if noms is True else noms and noms[0])
        _cadran(ax, 2.7, z2, ORANGE, 1j * z1 * d if pousses else None, "nœud 2" if noms is True else noms and noms[1])
        ax.set_xlim(-1.2, 3.9), ax.set_ylim(-1.75, 1.2), ax.set_aspect("equal"), ax.axis("off")
    image("etabli-aiguilles-1", lambda ax: paire(ax, 0.0, True), taille=(2.45, 1.4))
    image("etabli-aiguilles-2", lambda ax: paire(ax, np.pi / 8, True), taille=(2.45, 1.4))
    angles = [0, np.pi / 8, np.pi / 4, 3 * np.pi / 8, np.pi / 2]

    def cadre(ax, k):
        a = angles[k]
        paire(ax, a, noms=(f"{np.cos(a) ** 2:.2f}".replace(".", ","), f"{np.sin(a) ** 2:.2f}".replace(".", ",")))
    bande("etabli-aiguilles-film", 5, cadre, hauteur=0.75)
    return [dict(angle=float(a), longueur1=float(np.cos(a)), longueur2=float(np.sin(a)),
                 presence1=float(np.cos(a) ** 2), presence2=float(np.sin(a) ** 2)) for a in angles]
