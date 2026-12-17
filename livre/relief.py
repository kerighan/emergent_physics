"""Le « relief » : dessiner un champ sur un graphe comme une maquette.

Le graphe est posé sur une table vue en perspective cavalière ; chaque nœud
porte un pilier dont la hauteur est la valeur du champ (vers le bas si elle
est négative). On peut ajouter, derrière, les piliers fantômes d'« hier ».
Tout est dessiné avec matplotlib, donc vectoriel et sans dépendance lourde :
une scène est seulement (positions, liens, valeurs), ce qui permettrait de la
confier un jour à un autre moteur de rendu.
"""
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Ellipse, Polygon

ENCRE, BLEU, ORANGE, VERT, ROUGE, GRIS, PALE = (
    "#22303C", "#1F5A8A", "#D9822B", "#3E8E6E", "#B5413A", "#8A949E", "#DCE3EA")
FUITE, APLAT = 0.42, 0.36      # la perspective : décalage et écrasement de la profondeur


def _melange(c, vers, t):
    a, b = np.array(to_rgb(c)), np.array(to_rgb(vers))
    return tuple(a + (b - a) * t)


def ecran(x, y, z=0.0):
    """Coordonnées de la table (x, profondeur y, hauteur z) → coordonnées du dessin."""
    return x + FUITE * y, APLAT * y + z


def fraction(x):
    """Écrit 0.5 comme 1/2, −0.87 comme −0,87."""
    from fractions import Fraction
    f = Fraction(float(x)).limit_denominator(64)
    if abs(float(f) - x) > 1e-9:
        return f"{x:.2f}".replace(".", ",").replace("-", "−")
    signe = "−" if f < 0 else ""
    return f"{signe}{abs(f.numerator)}" + ("" if f.denominator == 1 else f"/{f.denominator}")


def pilier(ax, x, y, v, h=1.0, r=0.3, couleur=BLEU, fantome=False, etiquette=None, taille=7.5, z=1):
    X, Y0 = ecran(x, y)
    Y1 = Y0 + v * h
    ry = r * APLAT
    if abs(v) < 1e-9:
        ax.add_patch(Ellipse((X, Y0), 2 * r * 0.62, 2 * ry * 0.62, zorder=z, lw=0.9,
                             fc="white", ec=ORANGE if fantome else GRIS, alpha=0.7 if fantome else 1))
        return
    haut, bas = max(Y0, Y1), min(Y0, Y1)
    if fantome:
        style = dict(fc="white", ec=ORANGE, lw=0.9, alpha=0.75)
        ax.add_patch(Ellipse((X, bas), 2 * r, 2 * ry, zorder=z, **style))
        ax.add_patch(Polygon([(X - r, bas), (X - r, haut), (X + r, haut), (X + r, bas)], zorder=z + 0.1,
                             fc="white", ec="none", alpha=0.75))
        ax.plot([X - r, X - r], [bas, haut], color=ORANGE, lw=0.9, zorder=z + 0.2, alpha=0.75)
        ax.plot([X + r, X + r], [bas, haut], color=ORANGE, lw=0.9, zorder=z + 0.2, alpha=0.75)
        ax.add_patch(Ellipse((X, haut), 2 * r, 2 * ry, zorder=z + 0.3, **style))
    else:
        if v > 0:      # ombre portée sur la table
            ax.add_patch(Ellipse((X + 0.16 * r + 0.05 * v * h, Y0 - 0.05 * r), 2.5 * r, 2.5 * ry, zorder=z - 0.5,
                                 fc=ENCRE, ec="none", alpha=0.10))
        corps = couleur if v > 0 else _melange(couleur, "white", 0.25)
        ax.add_patch(Ellipse((X, bas), 2 * r, 2 * ry, zorder=z, fc=_melange(corps, "black", 0.18), ec="none"))
        ax.add_patch(Polygon([(X - r, bas), (X - r, haut), (X + r, haut), (X + r, bas)], zorder=z + 0.1,
                             fc=corps, ec="none"))
        ax.add_patch(Polygon([(X - r, bas), (X - r, haut), (X - 0.35 * r, haut), (X - 0.35 * r, bas)],
                             zorder=z + 0.15, fc="white", ec="none", alpha=0.20))
        ax.add_patch(Polygon([(X + 0.45 * r, bas), (X + 0.45 * r, haut), (X + r, haut), (X + r, bas)],
                             zorder=z + 0.15, fc="black", ec="none", alpha=0.16))
        ax.add_patch(Ellipse((X, haut), 2 * r, 2 * ry, zorder=z + 0.3, lw=0.5,
                             fc=_melange(corps, "white", 0.45 if v > 0 else 0.7), ec=_melange(corps, "black", 0.15)))
    if etiquette:
        dessus = v > 0
        ax.text(X, (haut + ry + 0.06) if dessus else (bas - ry - 0.06), etiquette, ha="center",
                va="bottom" if dessus else "top", fontsize=taille, zorder=z + 5,
                color=ORANGE if fantome else _melange(couleur, "black", 0.15))


def scene(ax, pos, valeurs, liens=(), hier=None, h=1.0, r=0.3, couleur=BLEU, negatif=ROUGE, etiquettes=True,
          taille=7.5, titre=None, sol=True, recul=1.0, marge=0.6, couleurs=None, zlim=None, noms=None,
          sur_liens=None, mur=None, jeton=1.0):
    """Dessine un champ en relief.

    pos      : tableau (n, 2) des positions des nœuds sur la table
    valeurs  : le champ aujourd'hui ;  hier : le champ de la veille (piliers fantômes, un rang derrière)
    liens    : couples d'indices de nœuds ;  sur_liens : texte à écrire au milieu de chaque lien
    zlim     : (bas, haut) en unités de champ, pour que toutes les images d'un film aient le même cadre
    mur      : (x, y, hauteur) d'un gros pilier gris, pour figurer un mur
    jeton    : valeur d'un jeton (le rendu Blender empile des jetons ; ici, sans effet)
    """
    pos, valeurs = np.asarray(pos, float), np.asarray(valeurs, float)
    n = len(pos)
    lo = min(valeurs.min(), 0) if zlim is None else zlim[0]
    hi = max(valeurs.max(), 0) if zlim is None else zlim[1]
    rangs = [(pos, valeurs, False)]
    if hier is not None:
        rangs.append((pos + np.array([0, recul]), np.asarray(hier, float), True))
    tout = np.vstack([p for p, _, _ in rangs])
    if sol:
        x0, x1 = tout[:, 0].min() - marge, tout[:, 0].max() + marge
        y0, y1 = tout[:, 1].min() - marge, tout[:, 1].max() + marge
        ax.add_patch(Polygon([ecran(x0, y0), ecran(x1, y0), ecran(x1, y1), ecran(x0, y1)], zorder=0,
                             fc=_melange(PALE, "white", 0.55), ec=_melange(PALE, "black", 0.05), lw=0.6))
    for p, _, fant in rangs:
        for k, (a, b) in enumerate(liens):
            (xa, ya), (xb, yb) = ecran(*p[a]), ecran(*p[b])
            ax.plot([xa, xb], [ya, yb], color=ORANGE if fant else GRIS, lw=0.8 if fant else 1.1,
                    alpha=0.45 if fant else 1, zorder=0.5, solid_capstyle="round")
            if sur_liens and not fant and sur_liens[k]:
                ax.text((xa + xb) / 2, (ya + yb) / 2, sur_liens[k], ha="center", va="center", fontsize=taille,
                        color=ORANGE, zorder=30, bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))
    piliers = []
    for p, val, fant in rangs:
        for i in range(n):
            piliers.append((p[i, 1], -p[i, 0], p[i], val[i], fant, i))
    for prof, _, p, v, fant, i in sorted(piliers, key=lambda q: (-q[0], q[1])):
        c = (couleurs[i] if couleurs is not None else couleur) if v >= 0 or couleurs is not None else negatif
        txt = fraction(v) if etiquettes and abs(v) > 1e-9 and not fant else None
        pilier(ax, p[0], p[1], v, h=h, r=r, couleur=c, fantome=fant, etiquette=txt, taille=taille,
               z=10 - prof + (0 if not fant else -0.4))
    if mur is not None:
        pilier(ax, mur[0], mur[1], mur[2], h=h, r=r * 1.5, couleur=GRIS, z=10 - mur[1], etiquette="mur", taille=taille)
    if noms:
        for i, nom in enumerate(noms):
            X, Y = ecran(*pos[i])
            ax.text(X - r * 1.5, Y - r * 0.9, nom, ha="center", va="center", fontsize=taille, color=GRIS, zorder=40)
    coins = [(tout[:, 0].min() - marge, tout[:, 1].min() - marge), (tout[:, 0].max() + marge, tout[:, 1].min() - marge),
             (tout[:, 0].max() + marge, tout[:, 1].max() + marge), (tout[:, 0].min() - marge, tout[:, 1].max() + marge)]
    xs = [ecran(x, y)[0] for x, y in coins]
    ys = [ecran(x, y)[1] for x, y in coins]
    ax.set_xlim(min(xs) - 0.15, max(xs) + 0.15)
    ax.set_ylim(min(ys) + lo * h - 0.55, max(ys) + hi * h + 0.6)
    ax.set_aspect("equal"), ax.axis("off")
    if titre:
        ax.set_title(titre, fontsize=8.5, pad=1)


def chaine(n, debut=0):
    """Positions et liens d'une rangée de n nœuds."""
    return np.array([(debut + i, 0.0) for i in range(n)]), [(i, i + 1) for i in range(n - 1)]


def anneau(n, rayon=None):
    """Positions et liens de n nœuds en rond (le nœud 0 est devant, à gauche)."""
    rayon = rayon or n / 4.2
    a = -np.pi * 3 / 4 + 2 * np.pi * np.arange(n) / n
    return np.c_[rayon * np.cos(a), rayon * np.sin(a) / 0.8], [(i, (i + 1) % n) for i in range(n)]


def grille(nx, ny):
    pos = np.array([(i, j) for j in range(ny) for i in range(nx)], float)
    liens = [(j * nx + i, j * nx + i + 1) for j in range(ny) for i in range(nx - 1)]
    liens += [(j * nx + i, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx)]
    return pos, liens


def histoire(ax, etats, x=None, pas=0.9, h=1.0, couleur=BLEU, negatif=ROUGE, instants=None, marge=0.6,
             dernier=ORANGE, mur=None, titre=None, taille=7.5):
    """Toute une évolution d'un coup d'œil : une tranche par instant, la plus ancienne au fond.

    etats : liste de champs sur une rangée (un par instant) ;  instants : leurs étiquettes
    mur   : abscisse d'un mur à dessiner en travers (facultatif)
    """
    etats = [np.asarray(e, float) for e in etats]
    T, n = len(etats), len(etats[0])
    x = np.arange(n, dtype=float) if x is None else np.asarray(x, float)
    instants = instants if instants is not None else [f"$t={k}$" for k in range(T)]
    prof = [(T - 1 - k) * pas for k in range(T)]
    x0, x1 = x[0] - marge, x[-1] + marge
    ax.add_patch(Polygon([ecran(x0, -marge), ecran(x1, -marge), ecran(x1, prof[0] + marge), ecran(x0, prof[0] + marge)],
                         zorder=0, fc=_melange(PALE, "white", 0.55), ec=_melange(PALE, "black", 0.05), lw=0.6))
    if mur is not None:
        ax.add_patch(Polygon([ecran(mur, -marge), ecran(mur, prof[0] + marge), ecran(mur, prof[0] + marge, 1.6 * h),
                              ecran(mur, -marge, 1.6 * h)], zorder=0.4, fc=GRIS, ec="none", alpha=0.35))
    for k in range(T):
        y, u, z = prof[k], etats[k], 1 + k
        c = dernier if k == T - 1 and dernier else couleur
        bx, by = zip(*[ecran(xi, y) for xi in x])
        tx, ty = zip(*[ecran(xi, y, ui * h) for xi, ui in zip(x, u)])
        ax.plot([ecran(x0, y)[0], ecran(x1, y)[0]], [ecran(x0, y)[1]] * 2, color=GRIS, lw=0.5, zorder=z)
        ax.fill(list(tx) + list(bx)[::-1], list(ty) + list(by)[::-1], fc="white", ec="none", alpha=0.82, zorder=z + 0.1)
        ax.fill_between(tx, by, ty, where=np.array(ty) >= np.array(by) - 1e-12, interpolate=True, fc=c, ec="none",
                        alpha=0.30, zorder=z + 0.2)
        ax.fill_between(tx, by, ty, where=np.array(ty) <= np.array(by) + 1e-12, interpolate=True, fc=negatif,
                        ec="none", alpha=0.30, zorder=z + 0.2)
        ax.plot(tx, ty, color=_melange(c, "black", 0.25), lw=1.1, zorder=z + 0.3, solid_joinstyle="round")
        for xi, ui in zip(x, u):
            if abs(ui) > 1e-9:
                X, Y = ecran(xi, y, ui * h)
                ax.plot([X, X], [ecran(xi, y)[1], Y], color=_melange(c if ui > 0 else negatif, "black", 0.1), lw=0.6,
                        zorder=z + 0.25)
                ax.plot([X], [Y], "o", ms=2.6, color=_melange(c if ui > 0 else negatif, "black", 0.2), zorder=z + 0.4)
        X, Y = ecran(x0, y)
        ax.text(X - 0.25, Y, instants[k], ha="right", va="center", fontsize=taille, color=ENCRE if k == T - 1 else GRIS)
    lo = min(min(e.min() for e in etats), 0)
    hi = max(e.max() for e in etats)
    ax.set_xlim(ecran(x0, 0)[0] - 1.9, ecran(x1, prof[0] + marge)[0] + 0.2)
    ax.set_ylim(ecran(0, -marge)[1] + lo * h - 0.3, ecran(0, prof[0])[1] + max(etats[0].max(), 0.3) * h + 0.5)
    ax.set_ylim(ax.get_ylim()[0], max(ax.get_ylim()[1], max(ecran(0, prof[k])[1] + etats[k].max() * h for k in range(T)) + 0.4))
    ax.set_aspect("equal"), ax.axis("off")
    if titre:
        ax.set_title(titre, fontsize=8.5, pad=1)
