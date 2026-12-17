"""Script exécuté PAR Blender (blender -b -P blender_scene.py -- scenes.json).

Il lit une liste de scènes décrites en JSON, construit chacune (table, liens,
piliers, fantômes d'hier, tranches d'histoire, mur), la rend avec Cycles, et
écrit pour chacune un PNG transparent et un JSON donnant la position à l'écran
des points d'ancrage (pour que le livre y pose les chiffres en vectoriel).
Ne s'importe pas depuis Python ordinaire : voir rendu.py.
"""
import json
import math
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


DOUCEUR = 0.0      # part de blanc mêlée aux teintes (réglée par la scène)


def hexa(c, alpha=1.0, brut=False):
    c = c.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    if not brut:
        r, g, b = (v + (1 - v) * DOUCEUR for v in (r, g, b))
    lin = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (lin(r), lin(g), lin(b), alpha)


EPAISSEUR = 0.14   # de la table


def matiere(nom, couleur, alpha=1.0, rugosite=0.8, emission=0.0):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = hexa(couleur)
    p.inputs["Roughness"].default_value = rugosite
    p.inputs["Specular"].default_value = 0.10
    p.inputs["Alpha"].default_value = alpha
    if emission:
        p.inputs["Emission"].default_value = hexa(couleur)
        p.inputs["Emission Strength"].default_value = emission
    m.blend_method = "BLEND" if alpha < 1 else "OPAQUE"
    return m


def ranger(obj, nom):
    """Range l'objet dans une collection (elles servent à choisir la couleur du trait de contour)."""
    col = bpy.data.collections.get(nom)
    if col is None:
        col = bpy.data.collections.new(nom)
        bpy.context.scene.collection.children.link(col)
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def lisse(obj, biseau=0.0):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj.data.use_auto_smooth = True
    obj.data.auto_smooth_angle = math.radians(50)
    if biseau:
        mod = obj.modifiers.new("biseau", "BEVEL")
        mod.width, mod.segments, mod.limit_method = biseau, 4, "ANGLE"


def cylindre(x, y, z0, z1, r, mat, biseau=0.08):
    bas, haut = min(z0, z1), max(z0, z1)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=max(haut - bas, 1e-3),
                                        location=(x, y, (bas + haut) / 2))
    o = bpy.context.object
    o.data.materials.append(mat)
    lisse(o, min(biseau, (haut - bas) / 3, r / 3))
    return o


def pile(x, y, v, h, r, mat, jeton, bas=0.0):
    """Un pilier fait de jetons empilés : chaque jeton vaut `jeton` unités de champ (le dernier peut être entamé).

    Renvoie la liste des objets. `bas` est la cote de départ (les valeurs négatives partent sous la table)."""
    objets, signe, reste, z = [], (1 if v > 0 else -1), abs(v), bas
    if jeton <= 0 or reste / jeton > 40:                # trop de jetons : un pilier lisse
        return [cylindre(x, y, bas, bas + v * h, r, mat)]
    jeu = min(0.012, 0.12 * jeton * h)                  # la rainure entre deux jetons
    while reste > 1e-9:
        part = min(jeton, reste)
        ep = part * h
        objets.append(cylindre(x, y, z + signe * jeu / 2, z + signe * (ep - jeu / 2), r, mat,
                               biseau=min(0.035, ep / 3.2)))
        z += signe * ep
        reste -= part
    return objets


def tube(a, b, r, mat):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    o.data.materials.append(mat)
    lisse(o)
    return o


def boite(x0, x1, y0, y1, z0, z1, mat, biseau=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.scale = (x1 - x0, y1 - y0, z1 - z0)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(mat)
    if biseau:
        lisse(o, biseau)
    return o


def tranche(xs, zs, y, epaisseur, mat):
    """Un profil (xs, zs) dressé à la profondeur y : une lame mince, de la ligne de base à la courbe."""
    verts, faces = [], []
    for x, z in zip(xs, zs):
        verts += [(x, y - epaisseur / 2, 0), (x, y - epaisseur / 2, z), (x, y + epaisseur / 2, 0), (x, y + epaisseur / 2, z)]
    for i in range(len(xs) - 1):
        a, b = 4 * i, 4 * (i + 1)
        faces += [(a, b, b + 1, a + 1), (a + 2, a + 3, b + 3, b + 2), (a + 1, b + 1, b + 3, a + 3)]
    faces += [(0, 1, 3, 2), (4 * len(xs) - 4, 4 * len(xs) - 2, 4 * len(xs) - 1, 4 * len(xs) - 3)]
    me = bpy.data.meshes.new("tranche")
    me.from_pydata(verts, [], faces)
    me.update()
    o = bpy.data.objects.new("tranche", me)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(mat)
    return o


def construire(sc):
    global DOUCEUR
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    DOUCEUR = sc.get("douceur", 0.20)
    P = sc["palette"]
    h, r, jeton = sc.get("h", 1.0), sc.get("r", 0.3), sc.get("jeton", 1.0)
    pts = []                                            # tout ce qui doit tenir dans le cadre
    mats = {k: matiere(k, v) for k, v in P.items()}
    m_sol = matiere("sol", "#F7F9FB", rugosite=0.95)
    m_lien = matiere("lien", "#9FACBA", rugosite=0.9)
    m_trait_f = matiere("trait_f", P["orange"], rugosite=0.8)
    m_noeud = matiere("noeud", "#9FACBA", rugosite=0.9)
    m_fant = matiere("fantome", P["orange"], alpha=0.34, rugosite=0.9)
    m_rond = matiere("rond", P["sol"], rugosite=0.9)
    ancres = {}

    def poser_rang(pos, valeurs, couleurs, fantome, nom):
        for i, ((x, y), v) in enumerate(zip(pos, valeurs)):
            groupe = "fantomes" if fantome else "solides"
            if abs(v) < 1e-9:           # nœud vide : une petite pastille posée sur la table
                ranger(cylindre(x, y, 0.0, 0.022, r * 0.42, m_fant if fantome else m_noeud, biseau=0.008), groupe)
                ancres[f"{nom}{i}"] = (x, y, 0.035)
            else:
                mat = m_fant if fantome else mats[couleurs[i]]
                rr = r * (0.93 if fantome else 1.0)
                if v < 0:      # valeur négative : la pile pend sous la table, une pastille marque le nœud
                    for o in pile(x, y, v, h, rr, mat, jeton, bas=-EPAISSEUR - 0.004):
                        ranger(o, groupe)
                    ranger(cylindre(x, y, 0.0, 0.016, rr, mat, biseau=0.0), groupe)
                else:
                    for o in pile(x, y, v, h, rr, mat, jeton):
                        ranger(o, groupe)
                ancres[f"{nom}{i}"] = (x, y, v * h)
            ancres[f"p{nom}{i}"] = (x, y, 0)
            pts.append((x, y, v * h)), pts.append((x, y, 0))
        for a, b in sc.get("liens", []):
            (xa, ya), (xb, yb) = pos[a], pos[b]
            ranger(tube((xa, ya, 0.004), (xb, yb, 0.004), 0.03 if not fantome else 0.02,
                        m_trait_f if fantome else m_lien), "traits")

    if sc["type"] == "scene":
        pos = sc["pos"]
        poser_rang(pos, sc["valeurs"], sc["couleurs"], False, "n")
        if sc.get("hier") is not None:
            poser_rang([(x, y + sc["recul"]) for x, y in pos], sc["hier"], None, True, "h")
        for k, (a, b) in enumerate(sc.get("liens", [])):
            ancres[f"l{k}"] = ((pos[a][0] + pos[b][0]) / 2, (pos[a][1] + pos[b][1]) / 2, 0.05)
    else:                                               # histoire : une tranche par instant
        xs, T = sc["x"], len(sc["etats"])
        for k, u in enumerate(sc["etats"]):
            y = (T - 1 - k) * sc["pas"]
            nom = "orange" if k == T - 1 else "bleu"
            haut = [max(v, 0) * h for v in u]
            bas = [min(v, 0) * h for v in u]
            if any(v > 1e-9 for v in u):
                ranger(tranche(xs, haut, y, 0.10, mats[nom]), "solides")
            if any(v < -1e-9 for v in u):
                ranger(tranche(xs, bas, y, 0.10, mats["rouge"]), "solides")
            ranger(tube((xs[0] - 0.4, y, 0.004), (xs[-1] + 0.4, y, 0.004), 0.02, m_lien), "traits")
            for x, v in zip(xs, u):
                if abs(v) > 1e-9:
                    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, location=(x, y, v * h), segments=24, ring_count=12)
                    o = bpy.context.object
                    o.data.materials.append(mats[nom if v > 0 else "rouge"])
                    lisse(o)
                    ranger(o, "traits")
                pts.append((x, y, v * h)), pts.append((x, y, 0))
            ancres[f"t{k}"] = (xs[0] - 0.4, y, 0)
    if sc.get("borne") is not None:                     # un mur ponctuel : gros pilier gris
        bx, by, bh = sc["borne"]
        ranger(cylindre(bx, by, 0, bh, r * 1.5, matiere("borne", P["gris"], rugosite=0.8)), "solides")
        pts += [(bx, by, bh), (bx + r, by, 0)]
        ancres["borne"] = (bx, by, bh)
    if sc.get("mur") is not None:
        mx, (y0, y1), mh = sc["mur"]["x"], sc["mur"]["y"], sc["mur"]["h"]
        ranger(boite(mx - 0.12, mx + 0.12, y0, y1, 0, mh, matiere("mur", P["gris"], rugosite=0.8), biseau=0.03), "solides")
        pts += [(mx, y0, mh), (mx, y1, mh)]
        ancres["mur"] = (mx, (y0 + y1) / 2, mh)

    # la table : une dalle arrondie sous tout le monde
    m = sc.get("marge", 0.7)
    xs_, ys_ = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs_) - m, max(xs_) + m, min(ys_) - m, max(ys_) + m
    zmin = min(p[2] for p in pts)
    if zmin < -1e-9:                                    # des valeurs négatives : table de verre
        m_sol = matiere("sol", "#F7F9FB", alpha=0.28 if sc["type"] == "histoire" else 0.40, rugosite=0.35)
    table = ranger(boite(x0, x1, y0, y1, -EPAISSEUR, 0.0, m_sol, biseau=0.0), "solides")
    mod = table.modifiers.new("coins", "BEVEL")          # coins arrondis, arêtes adoucies
    mod.width, mod.segments, mod.limit_method = 0.05, 5, "ANGLE"
    for poly in table.data.polygons:
        poly.use_smooth = True
    table.data.use_auto_smooth, table.data.auto_smooth_angle = True, math.radians(40)
    zbas = min(zmin, 0) - EPAISSEUR - 0.25               # la page, sous la table : elle ne reçoit que l'ombre
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, zbas))
    page = bpy.context.object
    page.scale = (x1 - x0 + 12, y1 - y0 + 12, 1)
    page.is_shadow_catcher = True
    pts += [(x0, y0, 0), (x1, y0, 0), (x0, y1, 0), (x1, y1, 0), (x0, y0 - 0.25, zbas), (x1 + 0.3, y0, zbas)]

    # lumière : un grand soleil doux et un ciel blanc
    monde = bpy.data.worlds.new("monde")
    scene.world = monde
    monde.use_nodes = True
    monde.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    monde.node_tree.nodes["Background"].inputs[1].default_value = sc.get("ciel_force", 0.85)
    soleil = bpy.data.lights.new("soleil", "SUN")
    soleil.energy, soleil.angle = sc.get("soleil", 0.8), math.radians(sc.get("flou", 22))
    o = bpy.data.objects.new("soleil", soleil)
    o.rotation_euler = (math.radians(48), math.radians(8), math.radians(-38))
    scene.collection.objects.link(o)

    # caméra orthographique, cadrée sur la scène
    cam = bpy.data.cameras.new("cam")
    cam.type = "ORTHO"
    co = bpy.data.objects.new("cam", cam)
    scene.collection.objects.link(co)
    scene.camera = co
    co.rotation_euler = (math.radians(sc.get("plongee", 62)), 0, math.radians(sc.get("azimut", -24)))
    M = co.rotation_euler.to_matrix().to_4x4()          # (la scène n'est pas encore évaluée : on calcule à la main)
    inv = M.inverted()
    loc = [inv @ Vector(p) for p in pts]
    cx0, cx1 = min(v.x for v in loc), max(v.x for v in loc)
    cy0, cy1 = min(v.y for v in loc), max(v.y for v in loc)
    bord = 0.35
    larg, haut = (cx1 - cx0) + 2 * bord, (cy1 - cy0) + 2 * bord + sc.get("ciel", 0.25)
    centre = M @ Vector(((cx0 + cx1) / 2, (cy0 + cy1) / 2 + sc.get("ciel", 0.25) / 2, 0))
    recul = M @ Vector((0, 0, 60))
    co.location = centre + recul
    cam.clip_end = 500
    px = sc.get("pixels", 1100)
    scene.render.resolution_x = px
    scene.render.resolution_y = max(int(px * haut / larg), 16)
    cam.ortho_scale = max(larg, haut) if larg >= haut else haut
    cam.sensor_fit = "HORIZONTAL" if larg >= haut else "VERTICAL"
    cam.ortho_scale = larg if larg >= haut else haut

    scene.render.engine = "CYCLES"
    scene.cycles.samples = sc.get("echantillons", 96)
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.cycles.transparent_max_bounces = 12
    scene.render.film_transparent = True
    scene.view_settings.view_transform = sc.get("transformee", "Standard")
    scene.view_settings.look = "None"
    scene.view_settings.exposure = sc.get("exposition", 0.0)
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = sc["sortie"]
    # le trait d'encre : contours dessinés par Freestyle, encre pour les solides, orange pour hier
    scene.render.use_freestyle = sc.get("trait", 0) > 0      # contour : facultatif, fin et clair
    scene.render.line_thickness = px / 1100 * max(sc.get("trait", 0), 0.01)
    vl = scene.view_layers[0]
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(120)
    for ls in list(fs.linesets):
        fs.linesets.remove(ls)
    for nom, couleur in (("solides", sc.get("couleur_trait", "#8E9BAB")), ("fantomes", "#E8B27A")):
        if bpy.data.collections.get(nom) is None:
            continue
        ls = fs.linesets.new(nom)
        ls.select_silhouette = ls.select_border = True
        ls.select_crease = False
        ls.select_by_collection, ls.collection = True, bpy.data.collections[nom]
        ls.linestyle.color = hexa(couleur, brut=True)[:3]
        ls.linestyle.thickness = 1.0 if nom == "solides" else 0.8
    bpy.context.view_layer.update()
    ecran = {}
    for nom, p in ancres.items():
        v = world_to_camera_view(scene, co, Vector(p))
        ecran[nom] = (v.x, v.y)
    bpy.ops.render.render(write_still=True)
    with open(sc["sortie"] + ".json", "w") as f:
        json.dump({"ancres": ecran, "taille": [scene.render.resolution_x, scene.render.resolution_y]}, f)


if __name__ == "__main__":
    for sc in json.load(open(sys.argv[sys.argv.index("--") + 1])):
        construire(sc)
