"""Le moteur de rendu des maquettes : au choix, le dessin vectoriel (relief.py)
ou Blender (blender_scene.py). Même interface dans les deux cas :

    from livre import rendu as R
    R.scene(ax, pos, valeurs, liens, hier=…)      # un champ en piliers
    R.histoire(ax, [u0, u1, …])                   # une tranche par instant

Le moteur se choisit par la variable d'environnement LIVRE_RENDU :
    LIVRE_RENDU=blender  python3 -m livre.figures etabli-mur
(ou `python3 -m livre --blender`). Sans Blender, on retombe sur le dessin
vectoriel. Chaque image Blender est mise en cache (figures/.blender/) d'après
le contenu de la scène : on ne recalcule que ce qui a changé.
"""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np

from . import relief
from .relief import (BLEU, ENCRE, GRIS, ORANGE, PALE, ROUGE, VERT, anneau, chaine, ecran, fraction, grille,  # noqa: F401
                     pilier)

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "figures" / ".blender"
SCRIPT = Path(__file__).with_name("blender_scene.py")
PALETTE = dict(encre=ENCRE, bleu=BLEU, orange=ORANGE, vert=VERT, rouge=ROUGE, gris=GRIS, sol=PALE)
NOMS = {BLEU: "bleu", ORANGE: "orange", VERT: "vert", ROUGE: "rouge", GRIS: "gris"}
VERSION = 8          # à incrémenter quand le style change, pour invalider le cache


def blender():
    """Chemin de l'exécutable Blender, ou None."""
    for c in (os.environ.get("BLENDER"), shutil.which("blender"),
              "/media/maixent/2To/blender-3.1.2-linux-x64/blender"):
        if c and Path(c).exists():
            return c
    return None


def actif():
    return os.environ.get("LIVRE_RENDU", "").lower() == "blender" and blender() is not None


def _rendre(sc):
    """Rend la scène (ou la reprend du cache) ; renvoie (image RGBA, ancres, (largeur, hauteur))."""
    sc = dict(sc, palette=PALETTE, version=VERSION)
    cle = hashlib.sha1(json.dumps(sc, sort_keys=True).encode()).hexdigest()[:16]
    png = CACHE / f"{cle}.png"
    if not png.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump([dict(sc, sortie=str(png))], f)
        r = subprocess.run([blender(), "-b", "-P", str(SCRIPT), "--", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        if not png.exists():
            raise RuntimeError("Blender n'a pas produit l'image :\n" + r.stdout[-2000:] + r.stderr[-2000:])
    meta = json.loads(Path(str(png) + ".json").read_text())
    from PIL import Image                      # on pose l'image sur fond blanc : pas de liseré aux bords
    brut = Image.open(png).convert("RGBA")
    a = np.asarray(brut, float)                # l'ombre sur la page : on efface son voile le plus léger
    a[..., 3] = np.clip((a[..., 3] - 14) * 255 / 241, 0, 255)
    brut = Image.fromarray(a.astype("uint8"), "RGBA")
    fond = Image.new("RGBA", brut.size, "white")
    fond.alpha_composite(brut)
    return np.asarray(fond.convert("RGB")), meta["ancres"], meta["taille"]


def _poser(ax, img, taille, titre):
    H = taille[1] / taille[0]
    ax.imshow(img, extent=(0, 1, 0, H), interpolation="antialiased")
    ax.set_xlim(0, 1), ax.set_ylim(0, H), ax.set_aspect("equal"), ax.axis("off")
    if titre:
        ax.set_title(titre, fontsize=8.5, pad=1)
    return H


def scene(ax, pos, valeurs, liens=(), hier=None, h=1.0, r=0.3, couleur=BLEU, negatif=ROUGE, etiquettes=True,
          taille=7.5, titre=None, sol=True, recul=1.0, marge=0.6, couleurs=None, zlim=None, noms=None,
          sur_liens=None, mur=None, jeton=1.0):
    if not actif():
        return relief.scene(ax, pos, valeurs, liens, hier=hier, h=h, r=r, couleur=couleur, negatif=negatif,
                            etiquettes=etiquettes, taille=taille, titre=titre, sol=sol, recul=recul, marge=marge,
                            couleurs=couleurs, zlim=zlim, noms=noms, sur_liens=sur_liens, mur=mur)
    pos, valeurs = np.asarray(pos, float), np.asarray(valeurs, float)
    coul = [NOMS.get((couleurs[i] if couleurs is not None else couleur) if v >= 0 or couleurs is not None else negatif,
                     "bleu") for i, v in enumerate(valeurs)]
    sc = dict(type="scene", pos=pos.round(6).tolist(), valeurs=valeurs.round(9).tolist(), couleurs=coul,
              liens=[list(map(int, l)) for l in liens], hier=None if hier is None else np.round(hier, 9).tolist(),
              recul=recul, h=h, r=r, marge=marge, jeton=jeton, borne=None if mur is None else [mur[0], mur[1], mur[2] * h])
    img, anc, dim = _rendre(sc)
    H = _poser(ax, img, dim, titre)
    d = 0.012
    if etiquettes:
        for i, v in enumerate(valeurs):
            if abs(v) > 1e-9:
                x, y = anc[f"n{i}"]
                ax.text(x, y * H + (2.2 * d if v > 0 else -2.2 * d), fraction(v), ha="center",
                        va="bottom" if v > 0 else "top", fontsize=taille, color=ENCRE, zorder=5)
    if sur_liens:
        for k, t in enumerate(sur_liens):
            if t:
                x, y = anc[f"l{k}"]
                ax.text(x, y * H, t, ha="center", va="center", fontsize=taille, color=ORANGE, zorder=5,
                        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))
    if noms:
        for i, nom in enumerate(noms):
            x, y = anc[f"pn{i}"]
            ax.text(x - 0.035, y * H - 0.03, nom, ha="center", va="center", fontsize=taille, color=GRIS, zorder=5)
    if mur is not None:
        x, y = anc["borne"]
        ax.text(x, y * H + 2.5 * d, "mur", ha="center", va="bottom", fontsize=taille, color=GRIS, zorder=5)


def histoire(ax, etats, x=None, pas=0.9, h=1.0, couleur=BLEU, negatif=ROUGE, instants=None, marge=0.6,
             dernier=ORANGE, mur=None, titre=None, taille=7.5):
    if not actif():
        return relief.histoire(ax, etats, x=x, pas=pas, h=h, couleur=couleur, negatif=negatif, instants=instants,
                               marge=marge, dernier=dernier, mur=mur, titre=titre, taille=taille)
    etats = [np.asarray(e, float) for e in etats]
    T = len(etats)
    x = np.arange(len(etats[0]), dtype=float) if x is None else np.asarray(x, float)
    instants = instants if instants is not None else [f"$t={k}$" for k in range(T)]
    sc = dict(type="histoire", x=x.tolist(), etats=[e.round(9).tolist() for e in etats], pas=pas, h=h, marge=marge,
              plongee=58, pixels=1500,
              mur=None if mur is None else dict(x=float(mur), y=[-marge * 0.8, (T - 1) * pas + marge * 0.8], h=1.5 * h))
    img, anc, dim = _rendre(sc)
    H = _poser(ax, img, dim, titre)
    for k in range(T):
        xx, yy = anc[f"t{k}"]
        ax.text(xx - 0.035, yy * H, instants[k], ha="right", va="center", fontsize=taille,
                color=ENCRE if k == T - 1 else GRIS, zorder=5, clip_on=False)
    ax.set_xlim(-0.22, 1)
