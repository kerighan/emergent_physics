"""Du Markdown des chapitres vers LaTeX.

Le dialecte est volontairement petit, pour que les fichiers `chapters/*.md`
restent lisibles tels quels (GitHub, éditeur…) :

    # Chapitre VII — Titre          titre de chapitre (ou « Prologue — Titre »)
    ## 3. Titre                     section numérotée ; sans numéro : non numérotée
    ### Titre                       sous-section
    $...$   et   $$...$$            mathématiques, recopiées telles quelles
    ![Légende.](../figures/x.png)   figure (le PDF de même nom est utilisé)
    | a | b |                       tableau
    - item / 1. item                listes
    > **Étiquette.** texte          encadré, choisi d'après l'étiquette :

        Question            la question qui ouvre le chapitre
        Le déclic           l'idée à retenir
        À la main           un calcul que le lecteur peut refaire au crayon
        Expérience          un résultat de simulation (rejouable : livre/figures.py)
        Admis               un résultat cité sans démonstration
        Définition, Théorème, Proposition, Lemme, Corollaire (avec « (nom) » facultatif)
        Chapitre suivant, À suivre      l'annonce de la suite
        (autre, ou pas d'étiquette)     simple citation

    ### Exercice 3.2 ★★ — Titre      énoncé d'exercice (dans chN_exercices.md)
"""
import re
from pathlib import Path

ROMAINS = {r: i for i, r in enumerate(
    "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI".split(), 1)}

BOITES = [  # (motif de l'étiquette, environnement, a-t-il un titre libre ?)
    (r"Question", "question", False),
    (r"Le déclic", "declic", False),
    (r"À la main", "alamain", True),
    (r"Expérience", "experience", True),
    (r"Admis", "admis", True),
    (r"Définition", "definition", True),
    (r"Théorème", "theoreme", True),
    (r"Proposition", "proposition", True),
    (r"Lemme", "lemme", True),
    (r"Corollaire", "corollaire", True),
    (r"Chapitre suivant|À suivre", "suite", False),
]

SYMBOLES = {
    "✓": r"\ensuremath{\checkmark}", "✅": r"\ensuremath{\checkmark}",
    "★": r"\etoile{}", "→": r"\ensuremath{\rightarrow}", "⇒": r"\ensuremath{\Rightarrow}",
    "≈": r"\ensuremath{\approx}", "≤": r"\ensuremath{\leq}", "≥": r"\ensuremath{\geq}",
    "≠": r"\ensuremath{\neq}", "∈": r"\ensuremath{\in}", "×": r"\ensuremath{\times}",
    "½": r"\ensuremath{\tfrac12}", "−": r"\ensuremath{-}", "■": r"\ensuremath{\blacksquare}",
}


# ------------------------------------------------------------------ en ligne
def _proteger(texte, motif, reserve, transforme=lambda m: m.group(0)):
    def remplace(m):
        reserve.append(transforme(m))
        return f"\x00{len(reserve) - 1}\x00"
    return re.sub(motif, remplace, texte, flags=re.S)


def _maths(code):
    return code.replace(r"\*", "*").replace(r"\—", "-")


def en_ligne(texte):
    """Convertit le Markdown en ligne (gras, italique, maths, liens)."""
    reserve = []
    texte = _proteger(texte, r"\$\$(.+?)\$\$", reserve,
                      lambda m: "\\[" + _maths(m.group(1).strip()) + "\\]")
    texte = _proteger(texte, r"(?<!\\)\$(.+?)(?<!\\)\$", reserve,
                      lambda m: "$" + _maths(m.group(1)) + "$")
    texte = _proteger(texte, r"`([^`]+)`", reserve,
                      lambda m: r"\texttt{" + _echapper(m.group(1)) + "}")
    texte = _echapper(texte)
    texte = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\\href{\2}{\1}", texte)
    texte = re.sub(r"\*\*\*(.+?)\*\*\*", r"\\textbf{\\emph{\1}}", texte, flags=re.S)
    texte = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", texte, flags=re.S)
    texte = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"\\emph{\1}", texte, flags=re.S)
    for s, t in SYMBOLES.items():
        texte = texte.replace(s, t)
    texte = re.sub(r"(?<=\d)\s%", r"~\\%", texte)
    return re.sub(r"\x00(\d+)\x00", lambda m: reserve[int(m.group(1))], texte)


def _echapper(t):
    t = t.replace("\\", "\x01")
    for c in "&%#_{}":
        t = t.replace(c, "\\" + c)
    t = t.replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}")
    return t.replace("\x01", r"\textbackslash{}")


# -------------------------------------------------------------------- blocs
def _est_tableau(lignes, i):
    return (lignes[i].lstrip().startswith("|") and i + 1 < len(lignes)
            and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lignes[i + 1]) and "-" in lignes[i + 1])


def _cellules(ligne):
    ligne = ligne.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", ligne)]


def _tableau(lignes):
    entete, corps = _cellules(lignes[0]), [_cellules(l) for l in lignes[2:]]
    aligne = []
    for c in _cellules(lignes[1]):
        aligne.append("c" if c.startswith(":") and c.endswith(":") else
                      "r" if c.endswith(":") else "l" if c.startswith(":") else "c")
    aligne += ["c"] * (len(entete) - len(aligne))
    # la première colonne d'un tableau de texte se lit mieux alignée à gauche
    if all(not re.search(r"\d", l[0]) for l in corps) and len(entete) <= 3:
        aligne = ["l"] * len(entete)
    visible = lambda c: len(re.sub(r"\$[^$]*\$", "xxxx", c))      # une formule compte pour peu
    large = max(sum(visible(c) for c in l) + 3 * len(l) for l in [entete] + corps) > 72
    if large:
        spec = ">{\\raggedright\\arraybackslash}X" * len(entete)
        debut, fin = f"\\begin{{tabularx}}{{\\linewidth}}{{{spec}}}", "\\end{tabularx}"
    else:
        debut, fin = f"\\begin{{tabular}}{{{''.join(aligne)}}}", "\\end{tabular}"
    s = ["\\begin{tableau}", debut, "\\toprule",
         " & ".join(f"\\entete{{{en_ligne(c)}}}" for c in entete) + r" \\", "\\midrule"]
    s += [" & ".join(en_ligne(c) for c in l) + r" \\" for l in corps]
    s += ["\\bottomrule", fin, "\\end{tableau}"]
    return "\n".join(s)


def _figure(m, dossier_figures, place="htbp"):
    legende, chemin, options = m.group(1), m.group(2), m.group(3) or ""
    nom = Path(chemin).stem
    largeur = re.search(r"width=(\d+)%", options)
    l = f"{int(largeur.group(1)) / 100:.2f}\\linewidth" if largeur else "\\linewidth"
    return (f"\\begin{{figure}}[{place}]\n\\centering\n"
            f"\\includegraphics[width={l}]{{{dossier_figures}/{nom}.pdf}}\n"
            f"\\caption{{{en_ligne(legende)}}}\n\\label{{fig:{nom}}}\n\\end{{figure}}")


class Convertisseur:
    def __init__(self, dossier_figures="figures"):
        self.dossier_figures = dossier_figures
        self.figures = []          # noms des figures rencontrées
        self.dans_etabli = False   # dans un établi, les figures restent à leur place dans le film
        self.attend_question = False

    # ---- un fichier entier
    def chapitre(self, source, exercices=None):
        sortie = [self.blocs(source.splitlines())]
        if exercices:
            sortie.append(self.exercices(exercices))
        return "\n\n".join(sortie) + "\n"

    def exercices(self, source):
        lignes = source.splitlines()
        # le titre « # … » du fichier d'exercices devient une section
        lignes = [l for l in lignes if not l.startswith("# ")]
        return "\\exercices\n\n" + self.blocs(lignes, dans_exercices=True)

    # ---- la boucle principale
    def blocs(self, lignes, dans_boite=False, dans_exercices=False):
        sortie, i, n = [], 0, len(lignes)
        while i < n:
            ligne = lignes[i]
            if not ligne.strip() or re.match(r"^\s*(-{3,}|\*{3,})\s*$", ligne):
                i += 1
                continue
            m = re.match(r"^(#{1,4})\s+(.*)$", ligne)
            if m:
                sortie.append(self.titre(len(m.group(1)), m.group(2).strip(), dans_exercices))
                i += 1
                continue
            if ligne.startswith(">"):
                j = i
                while j < n and lignes[j].startswith(">"):
                    j += 1
                sortie.append(self.boite([re.sub(r"^> ?", "", l) for l in lignes[i:j]]))
                i = j
                continue
            if _est_tableau(lignes, i):
                j = i
                while j < n and lignes[j].lstrip().startswith("|"):
                    j += 1
                sortie.append(_tableau(lignes[i:j]))
                i = j
                continue
            m = re.match(r"^!\[(.*)\]\(([^)]+)\)(\{[^}]*\})?\s*$", ligne)
            if m:
                nom, classe = Path(m.group(2)).stem, m.group(3) or ""
                self.figures.append(nom)
                i += 1
                if ".bande" in classe:        # image pleine largeur, sans légende (film)
                    sortie.append(f"\\bande{{{self.dossier_figures}/{nom}.pdf}}")
                elif ".vignette" in classe:   # image à gauche, le paragraphe suivant à droite
                    while i < n and not lignes[i].strip():
                        i += 1
                    j = i
                    while j < n and lignes[j].strip():
                        j += 1
                    corps = self.blocs(lignes[i:j], dans_boite=True)
                    sortie.append(f"\\begin{{vignette}}{{{self.dossier_figures}/{nom}.pdf}}\n{corps}\n\\end{{vignette}}")
                    i = j
                else:
                    sortie.append(_figure(m, self.dossier_figures, "H"))   # toujours à sa place : le texte commente la figure
                continue
            if re.match(r"^\s*([-*]|\d+\.)\s+", ligne):
                j, items, ordonnee = i, [], bool(re.match(r"^\s*\d+\.", ligne))
                while j < n and lignes[j].strip():
                    m = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", lignes[j])
                    if m:
                        items.append(m.group(2))
                    elif items:
                        items[-1] += "\n" + lignes[j].strip()
                    j += 1
                env = "enumerate" if ordonnee else "itemize"
                sortie.append(f"\\begin{{{env}}}\n" + "\n".join(
                    "\\item " + en_ligne(x) for x in items) + f"\n\\end{{{env}}}")
                i = j
                continue
            # paragraphe : jusqu'à la ligne vide (les $$ … $$ en font partie)
            j, ouvert = i, False
            while j < n:
                l = lignes[j]
                if l.count("$$") % 2:
                    ouvert = not ouvert
                elif not ouvert and (not l.strip() or l.startswith((">", "#"))
                                     or _est_tableau(lignes, j)
                                     or re.match(r"^!\[.*\]\(", l)
                                     or (j > i and re.match(r"^\s*([-*]|\d+\.)\s+\S", l))):
                    break
                j += 1
            if j == i:      # ligne inclassable : on la prend telle quelle plutôt que de boucler
                j = i + 1
            sortie.append(self.paragraphe("\n".join(lignes[i:j])))
            i = j
        return self.assembler(sortie)

    @staticmethod
    def assembler(blocs):
        """Colle les formules hors-texte au paragraphe qui les amène."""
        texte = ""
        for b in blocs:
            if not texte:
                texte = b
            elif b.startswith("\\["):
                texte += "\n" + b
            elif texte.endswith("\\]") and re.match(r"[a-zàâçéèêîôû(,;.]", b):
                texte += "\n" + b
            else:
                texte += "\n\n" + b
        return texte

    def paragraphe(self, texte):
        return en_ligne(texte.strip())

    # ---- titres
    def titre(self, niveau, texte, dans_exercices=False):
        if niveau <= 2:
            self.dans_etabli = niveau == 2 and texte.startswith("À l'établi")
        if niveau == 1:
            m = re.match(r"^Chapitre\s+([IVXL]+)\s+—\s+(.*)$", texte)
            self.attend_question = True
            if m:
                return f"\\chapitre{{{ROMAINS[m.group(1)]}}}{{{en_ligne(m.group(2))}}}"
            m = re.match(r"^(.*?)\s+—\s+(.*)$", texte)
            if m:
                return f"\\horschapitre{{{en_ligne(m.group(1))}}}{{{en_ligne(m.group(2))}}}"
            return f"\\horschapitre{{}}{{{en_ligne(texte)}}}"
        m = re.match(r"^Exercice\s+([\d.]+)\s*((?:★\s*)*)\s*(?:—\s*)?(.*)$", texte)
        if m:
            etoiles = m.group(2).count("★")
            return f"\\exercice{{{m.group(1)}}}{{{etoiles}}}{{{en_ligne(m.group(3))}}}"
        if dans_exercices:
            return f"\\serie{{{en_ligne(texte)}}}"
        m = re.match(r"^À l'établi\s*(?:—\s*(.*))?$", texte)
        if m and niveau == 2:
            return f"\\etabli{{{en_ligne(m.group(1) or '')}}}"
        m = re.match(r"^(\d+)\.\s+(.*)$", texte)
        cmd = {2: "section", 3: "subsection", 4: "subsubsection"}[niveau]
        if m and niveau == 2:
            return f"\\setcounter{{section}}{{{int(m.group(1)) - 1}}}\n\\section{{{en_ligne(m.group(2))}}}"
        return f"\\{cmd}*{{{en_ligne(texte)}}}"

    # ---- encadrés
    def boite(self, lignes):
        idx = next((k for k, l in enumerate(lignes) if l.strip()), 0)
        m = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", lignes[idx]) if lignes else None
        if m:
            etiquette = m.group(1).strip()
            for motif, env, titre_libre in BOITES:
                mm = re.match(rf"^({motif})\s*(?:\((.*)\))?\s*(?:—\s*(.*?))?\s*\.?$", etiquette)
                if not mm:
                    continue
                if env == "suite":
                    return self._suite(etiquette, m.group(2), lignes[idx:])
                if env == "question":
                    if not self.attend_question:
                        break
                    self.attend_question = False
                titre = (mm.group(2) or mm.group(3) or "") if titre_libre else ""
                corps = self.blocs(lignes[:idx] + [m.group(2)] + lignes[idx + 1:], dans_boite=True)
                return f"\\begin{{{env}}}{{{en_ligne(titre)}}}\n{corps}\n\\end{{{env}}}"
        corps = self.blocs(lignes, dans_boite=True)
        return f"\\begin{{citationbloc}}\n{corps}\n\\end{{citationbloc}}"

    def _suite(self, etiquette, reste, lignes):
        titre = re.sub(r"^(Chapitre suivant|À suivre)\s*—\s*", "", etiquette).rstrip(".")
        suite = " ".join(l.strip() for l in ([reste] + lignes[1:]) if l.strip())
        suite = re.sub(r"^\*(.*)\*$", r"\1", suite.strip())
        return f"\\suite{{{en_ligne(titre)}}}{{{en_ligne(suite)}}}"
