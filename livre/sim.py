"""Le « laboratoire » du livre : la dynamique sur graphe, en quelques fonctions.

Toutes les expériences citées dans les chapitres sont rejouées avec ce module
(voir figures.py). Conventions : `u` est le champ à l'instant t, `um` le champ
à l'instant t-1 ; l'état du monde est le couple (u, um).
"""
import numpy as np


# ---------------------------------------------------------------- Laplaciens
def laplacien(aretes, n):
    """Matrice L = D - A d'un graphe donné par sa liste d'arêtes."""
    L = np.zeros((n, n))
    for v, w in aretes:
        L[v, v] += 1
        L[w, w] += 1
        L[v, w] -= 1
        L[w, v] -= 1
    return L


def lap_anneau(u):
    """(Lu)_n = 2u_n - u_{n-1} - u_{n+1}, indices modulo N."""
    return 2 * u - np.roll(u, 1) - np.roll(u, -1)


def lap_chaine(u):
    """Chaîne ouverte : les deux nœuds du bord n'ont qu'un voisin."""
    L = np.empty_like(u)
    L[1:-1] = 2 * u[1:-1] - u[:-2] - u[2:]
    L[0] = u[0] - u[1]
    L[-1] = u[-1] - u[-2]
    return L


def lap_grille(u):
    """Grille périodique : quatre voisins."""
    return (4 * u - np.roll(u, 1, 0) - np.roll(u, -1, 0)
            - np.roll(u, 1, 1) - np.roll(u, -1, 1))


# ------------------------------------------------------------------- Règles
def pas_diffusion(u, eps=0.5, lap=lap_anneau):
    """Chapitre II : u(t+1) = u(t) - eps L u(t)."""
    return u - eps * lap(u)


def pas(u, um, c2, V=0.0, lap=lap_anneau):
    """Chapitres III et VIII : u(t+1) = 2u(t) - u(t-1) - c² L u(t) - V u(t)."""
    return 2 * u - um - c2 * lap(u) - V * u


def pas_pendules(u, um, c2, g, lap=lap_chaine):
    """Chapitre X : le rappel linéaire V u devient g sin u."""
    return 2 * u - um - c2 * lap(u) - g * np.sin(u)


# ------------------------------------------------------- Grandeurs conservées
def energie(u, um, c2, V=0.0, lap=lap_anneau):
    """E = ½|u(t)-u(t-1)|² + ½ u(t)ᵀ (c²L + V) u(t-1)."""
    return 0.5 * np.sum((u - um) ** 2) + 0.5 * np.sum(u * (c2 * lap(um) + V * um))


def elan(u, um):
    """P = ½ [ u(t)·T u(t-1) - u(t)·Tᵀ u(t-1) ] sur l'anneau."""
    return 0.5 * np.sum(u * (np.roll(um, 1) - np.roll(um, -1)))


def densite_pendules(u, um, c2, g):
    """Densité d'énergie de la chaîne de pendules (diagnostic, par nœud)."""
    d = 0.5 * (u - um) ** 2 + g * (1 - np.cos(0.5 * (u + um)))
    e = 0.5 * c2 * (u[1:] - u[:-1]) * (um[1:] - um[:-1])
    d[1:] += 0.5 * e
    d[:-1] += 0.5 * e
    return d


# ------------------------------------------------------------ Ondes, paquets
def omega(k, c2, V0=0.0):
    """Relation de dispersion : cos ω = 1 - V0/2 - c²(1 - cos k)."""
    return np.arccos(1 - V0 / 2 - c2 * (1 - np.cos(k)))


def v_groupe(k, c2, V0=0.0):
    """v_g = dω/dk = c² sin k / sin ω."""
    return c2 * np.sin(k) / np.sin(omega(k, c2, V0))


def courbure(k, c2, V0=0.0):
    """ω''(k) = (c² cos k - v_g² cos ω) / sin ω."""
    w = omega(k, c2, V0)
    return (c2 * np.cos(k) - v_groupe(k, c2, V0) ** 2 * np.cos(w)) / np.sin(w)


def paquet(N, n0, sigma, k0, c2, V0=0.0):
    """Paquet gaussien (écart-type `sigma` pour l'intensité u²) lancé vers la
    droite : renvoie les deux photographies (u(0), u(-1))."""
    n = np.arange(N)
    w, vg = omega(k0, c2, V0), v_groupe(k0, c2, V0)

    def photo(t):
        return (np.exp(-(n - n0 - vg * t) ** 2 / (4 * sigma ** 2))
                * np.cos(k0 * (n - n0) - w * t))
    return photo(0), photo(-1)


def centre_largeur(poids):
    """Barycentre et écart-type d'une distribution de poids positifs."""
    n = np.arange(len(poids))
    m = np.sum(n * poids) / np.sum(poids)
    return m, np.sqrt(np.sum((n - m) ** 2 * poids) / np.sum(poids))


def kink(n, n0, lam, v=0.0, c=1.0, t=0.0, signe=1):
    """Profil 4 arctan(exp(γ (n - n0 - v t)/λ)) : le kink en mouvement."""
    gam = 1 / np.sqrt(1 - (v / c) ** 2)
    return 4 * np.arctan(np.exp(signe * gam * (n - n0 - v * t) / lam))
