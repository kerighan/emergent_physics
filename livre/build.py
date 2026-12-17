"""Fabrique le livre : chapters/*.md -> build/livre.tex -> livre.pdf

    python -m livre                # figures manquantes, LaTeX, PDF
    python -m livre --figures      # régénère aussi toutes les figures
    python -m livre --tex          # s'arrête au fichier LaTeX
    python -m livre 3 4            # seulement certains chapitres (épreuves)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from .md2tex import Convertisseur, en_ligne

RACINE = Path(__file__).resolve().parent.parent
CHAPITRES, BUILD, FIGURES = RACINE / "chapters", RACINE / "build", RACINE / "figures"


def configuration():
    return json.loads((RACINE / "livre.json").read_text())


def liste_chapitres():
    trouves = []
    for f in CHAPITRES.glob("ch*.md"):
        m = re.fullmatch(r"ch(\d+)", f.stem)
        if m:
            ex = CHAPITRES / f"{f.stem}_exercices.md"
            trouves.append((int(m.group(1)), f, ex if ex.exists() else None))
    return sorted(trouves)


def page_de_titre(cfg):
    couverture = FIGURES / "couverture.pdf"
    image = (f"\\includegraphics[width=\\linewidth]{{{couverture.as_posix()}}}"
             if couverture.exists() else "")
    auteur = f"{{\\large\\sffamily {en_ligne(cfg['auteur'])}}}\\par" if cfg.get("auteur") else ""
    exergue = ""
    if cfg.get("exergue"):
        exergue = ("\\clearpage\\thispagestyle{empty}\\vspace*{.28\\textheight}\n"
                   "\\begin{flushright}\\begin{minipage}{.72\\linewidth}\\raggedleft\\itshape\\large\n"
                   f"{en_ligne(cfg['exergue'])}\\end{{minipage}}\\end{{flushright}}\\clearpage\n")
    return f"""\\begin{{titlepage}}
\\raggedright
\\vspace*{{4mm}}
{{\\sffamily\\small\\color{{bleu}}\\addfontfeatures{{LetterSpace=12}}\\MakeUppercase{{{en_ligne(cfg.get('collection', ''))}}}}}\\par
\\vspace{{10mm}}
{{\\fontsize{{34}}{{40}}\\selectfont\\bfseries\\color{{encre}} {en_ligne(cfg['titre'])}\\par}}
\\vspace{{5mm}}
{{\\color{{bleu}}\\rule{{3.2em}}{{1.6pt}}}}\\par
\\vspace{{5mm}}
{{\\Large\\itshape\\color{{encre!85}} {en_ligne(cfg.get('sous_titre', ''))}\\par}}
\\vfill
{image}
\\vfill
{auteur}
\\end{{titlepage}}
{exergue}"""


def construire_tex(cfg, numeros=None, avec_exercices=False):
    conv = Convertisseur(dossier_figures=FIGURES.as_posix())
    corps = []
    for num, fichier, exos in liste_chapitres():
        if numeros and num not in numeros:
            continue
        corps.append(f"% ===== {fichier.name}\n" + conv.chapitre(
            fichier.read_text(), exos.read_text() if exos and avec_exercices else None))
    tex = (Path(__file__).parent / "gabarit.tex").read_text()
    for cle, val in {"TITRE": cfg["titre"], "AUTEUR": cfg.get("auteur", ""),
                     "TITRE_COURT": en_ligne(cfg.get("titre_court", cfg["titre"])),
                     "PAGE_DE_TITRE": page_de_titre(cfg), "CORPS": "\n\n".join(corps)}.items():
        tex = tex.replace(f"@@{cle}@@", val)
    return tex, conv.figures


def trouver_tectonic():
    candidats = [os.environ.get("TECTONIC"), shutil.which("tectonic"),
                 str(Path.home() / "miniconda3/envs/tex/bin/tectonic")]
    for c in candidats:
        if c and Path(c).exists():
            return c
    sys.exit("tectonic introuvable : installez-le (conda install -c conda-forge tectonic) "
             "ou indiquez son chemin dans la variable TECTONIC.")


def main():
    ap = argparse.ArgumentParser(description="Fabrique le livre à partir de chapters/*.md")
    ap.add_argument("chapitres", nargs="*", type=int, help="numéros de chapitres (défaut : tous)")
    ap.add_argument("--figures", action="store_true", help="régénérer toutes les figures")
    ap.add_argument("--exercices", action="store_true",
                    help="ajouter les feuilles chN_exercices.md (version « cours »)")
    ap.add_argument("--blender", action="store_true",
                    help="rendre les maquettes des établis avec Blender (sinon : dessin vectoriel)")
    ap.add_argument("--tex", action="store_true", help="produire seulement build/livre.tex")
    ap.add_argument("-o", "--sortie", default=None, help="nom du PDF (défaut : livre.json)")
    args = ap.parse_args()
    cfg = configuration()

    from . import figures, rendu
    a_faire = list(figures.FIGURES) if args.figures else figures.manquantes()
    if args.blender:
        if rendu.blender() is None:
            sys.exit("Blender introuvable : indiquez son chemin dans la variable BLENDER.")
        os.environ["LIVRE_RENDU"] = "blender"
        a_faire = sorted(set(a_faire) | {n for n in figures.FIGURES if n.startswith("etabli")} | figures.MAQUETTES)
    if a_faire:
        print(f"Figures ({len(a_faire)})…")
        figures.generer(a_faire)

    tex, utilisees = construire_tex(cfg, set(args.chapitres), args.exercices)
    absentes = [f for f in utilisees if not (FIGURES / f"{f}.pdf").exists()]
    if absentes:
        sys.exit("Figures citées mais inexistantes : " + ", ".join(absentes))
    BUILD.mkdir(exist_ok=True)
    (BUILD / "livre.tex").write_text(tex)
    print(f"LaTeX : build/livre.tex ({len(tex) // 1000} ko, {len(utilisees)} figures)")
    if args.tex:
        return
    r = subprocess.run([trouver_tectonic(), "--keep-logs", "-o", str(BUILD), str(BUILD / "livre.tex")],
                       capture_output=True, text=True)
    journal = r.stdout + r.stderr
    if r.returncode:
        print("\n".join(l for l in journal.splitlines() if not l.startswith("note: download"))[-3000:])
        sys.exit("Échec de la compilation (voir build/livre.log).")
    for l in journal.splitlines():
        if re.search(r"Overfull \\hbox \((\d+)", l) and float(re.search(r"\(([\d.]+)pt", l).group(1)) > 8:
            print("  attention :", l.strip())
    sortie = RACINE / (args.sortie or cfg.get("fichier", "livre.pdf"))
    shutil.copy(BUILD / "livre.pdf", sortie)
    print(f"PDF : {sortie.name}")


if __name__ == "__main__":
    main()
