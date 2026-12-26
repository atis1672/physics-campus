"""Electron bands. The Kronig–Penney chain of square barriers: the bands from a plane-wave expansion of the periodic potential
(numerical eigenvalues) against the exact condition cos(ka) = f(E); the nearly free electron gaps. Tight binding: graphene's two
bands along Γ–M–K–Γ from its 2×2 Hamiltonian against the closed form, the Dirac cone and the Fermi velocity, and a chain with
two alternating hoppings (Su–Schrieffer–Heeger). Units: x in nm, E in eV, mass in electron masses; ħ²/(2mₑ) as in the quantum
laboratory (CODATA 2018)."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K

C0 = K.hbar ** 2 / (2 * K.m_e) / K.e * 1e18        # eV·nm²


# ------------------------------------------------------------------------------------------ Kronig–Penney
def kp_rhs(e, a, b, v0, m=1.0):
    """f(E) of cos(ka) = f(E) for wells of width a − b and barriers of width b, height V0 (V = 0 in the wells)."""
    c = C0 / m
    e = np.atleast_1d(np.asarray(e, float))
    w = a - b
    out = np.empty_like(e)
    for i, en in enumerate(e):
        al = math.sqrt(max(en, 1e-300) / c)
        if en < v0:
            be = math.sqrt((v0 - en) / c)
            out[i] = math.cos(al * w) * math.cosh(be * b) + (be * be - al * al) / (2 * al * be) * math.sin(al * w) * math.sinh(be * b)
        elif en > v0:
            bp = math.sqrt((en - v0) / c)
            out[i] = math.cos(al * w) * math.cos(bp * b) - (al * al + bp * bp) / (2 * al * bp) * math.sin(al * w) * math.sin(bp * b)
        else:
            out[i] = math.cos(al * w) - al * b / 2 * math.sin(al * w)
    return out


def kp_edges(a, b, v0, m=1.0, emax=None, n=20000):
    """Band edges: the energies where |f(E)| = 1, refined by Brent; a list of (bottom, top) of each allowed band up to emax."""
    from scipy.optimize import brentq
    emax = emax or max(6 * v0, 30 * C0 / m * (math.pi / a) ** 2)
    e = np.linspace(emax / n, emax, n)
    f = kp_rhs(e, a, b, v0, m)
    inside = np.abs(f) <= 1
    edges = []
    for i in range(1, n):
        if inside[i] != inside[i - 1]:
            g = (lambda x, s=np.sign(f[i]): kp_rhs([x], a, b, v0, m)[0] - s)  # noqa: E731
            edges.append(brentq(g, e[i - 1], e[i], xtol=1e-14))
    if inside[0]:
        edges.insert(0, 0.0)
    if inside[-1]:
        edges.append(emax)
    return [(edges[j], edges[j + 1]) for j in range(0, len(edges) - 1, 2)]


def kp_exact_bands(ks, a, b, v0, m=1.0, nb=4):
    """E(k) of the lowest nb bands by solving cos(ka) = f(E) inside each band (Brent)."""
    from scipy.optimize import brentq
    bands = kp_edges(a, b, v0, m)[:nb]
    out = np.full((len(ks), len(bands)), np.nan)
    for j, (lo, hi) in enumerate(bands):
        for i, k in enumerate(ks):
            target = math.cos(k * a)
            g = (lambda x: kp_rhs([x], a, b, v0, m)[0] - target)  # noqa: E731
            ga, gb = g(lo + 1e-13 * max(hi, 1)), g(hi - 1e-13 * max(hi, 1))
            if ga * gb <= 0:
                out[i, j] = brentq(g, lo + 1e-13 * max(hi, 1), hi - 1e-13 * max(hi, 1), xtol=1e-14)
            else:
                out[i, j] = lo if abs(ga) < abs(gb) else hi
    return out


def kp_plane_waves(ks, a, b, v0, m=1.0, ng=40, nb=4):
    """E(k) of the lowest nb bands from the plane-wave expansion: H_GG′ = ħ²(k+G)²/2m δ + V(G − G′), with the Fourier
    coefficients of the barrier V(G) = V0 (b/a) sinc(Gb/2) (barrier centred at x = 0), 2ng + 1 plane waves."""
    c = C0 / m
    g = 2 * math.pi / a * np.arange(-ng, ng + 1)
    dg = g[:, None] - g[None, :]
    vg = v0 * b / a * np.sinc(dg * b / 2 / math.pi)
    out = []
    for k in ks:
        h = vg + np.diag(c * (k + g) ** 2)
        out.append(np.linalg.eigvalsh(h)[:nb])
    return np.array(out)


def nfe_gap(n, a, b, v0):
    """Nearly free electron estimate of the n-th gap: 2|V(G_n)|, G_n = 2πn/a."""
    gn = 2 * math.pi * n / a
    return 2 * abs(v0 * b / a * np.sinc(gn * b / 2 / math.pi))


# ------------------------------------------------------------------------------------------ graphene
A_CC = 0.142                                         # nm, carbon–carbon distance


def graphene_path(a_cc=A_CC, n=300):
    """k points along Γ–M–K–Γ (1/nm) and the distance along the path, for nearest neighbours along x (graphene_neighbours);
    the lattice constant is √3·a_cc."""
    G = np.zeros(2)
    M = np.array([2 * math.pi / (3 * a_cc), 0.0])                       # middle of an edge of the hexagonal zone
    Kp = np.array([2 * math.pi / (3 * a_cc), 2 * math.pi / (3 * math.sqrt(3) * a_cc)])   # a corner: the Dirac point
    pts = []
    corners = [G, M, Kp, G]
    for p0, p1 in zip(corners, corners[1:]):
        seg = np.linspace(0, 1, n, endpoint=False)[:, None] * (p1 - p0) + p0
        pts.append(seg)
    pts.append(G[None, :])
    k = np.vstack(pts)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(k, axis=0), axis=1))])
    ticks = [0.0, d[n], d[2 * n], d[3 * n]]
    return k, d, ticks, Kp


def graphene_neighbours(a_cc=A_CC):
    """The three vectors from an A atom to its B neighbours."""
    return a_cc * np.array([[1, 0], [-0.5, math.sqrt(3) / 2], [-0.5, -math.sqrt(3) / 2]])


def graphene_bands(k, t=2.8, a_cc=A_CC, eps=0.0):
    """Both bands by diagonalising the 2×2 Hamiltonian [[ε, −t f], [−t f*, ε]], f = Σ e^(ik·δ)."""
    deltas = graphene_neighbours(a_cc)
    out = []
    for kk in np.atleast_2d(k):
        f = np.sum(np.exp(1j * deltas @ kk))
        h = np.array([[eps, -t * f], [-t * np.conj(f), eps]])
        out.append(np.linalg.eigvalsh(h))
    return np.array(out)


def graphene_exact(k, t=2.8, a_cc=A_CC):
    """±t√(3 + 2cos(√3 k_y a) + 4cos(√3 k_y a/2)cos(3k_x a/2)), a = a_cc."""
    k = np.atleast_2d(k)
    kx, ky = k[:, 0], k[:, 1]
    a = a_cc
    s = 3 + 2 * np.cos(math.sqrt(3) * ky * a) + 4 * np.cos(math.sqrt(3) * ky * a / 2) * np.cos(1.5 * kx * a)
    r = t * np.sqrt(np.clip(s, 0, None))
    return np.column_stack([-r, r])


def fermi_velocity(t=2.8, a_cc=A_CC):
    """v_F = 3ta/(2ħ) in m/s."""
    return 3 * t * K.e * a_cc * 1e-9 / (2 * K.hbar)


# ------------------------------------------------------------------------------------------ SSH chain
def ssh_bands(ks, t1, t2, a=1.0):
    """Two bands of the chain with alternating hoppings t1 (inside the cell) and t2 (between cells), numerical 2×2."""
    out = []
    for k in ks:
        q = t1 + t2 * np.exp(-1j * k * a)
        out.append(np.linalg.eigvalsh(np.array([[0, -q], [-np.conj(q), 0]])))
    return np.array(out)


def ssh_exact(ks, t1, t2, a=1.0):
    r = np.sqrt(t1 * t1 + t2 * t2 + 2 * t1 * t2 * np.cos(np.asarray(ks) * a))
    return np.column_stack([-r, r])


def ssh_finite(n_cells, t1, t2):
    """The spectrum of an open chain of n_cells cells: for t1 < t2 two states sit near E = 0 at the ends (topological)."""
    n = 2 * n_cells
    off = np.array([t1 if i % 2 == 0 else t2 for i in range(n - 1)])
    from scipy.linalg import eigh_tridiagonal
    w, v = eigh_tridiagonal(np.zeros(n), -off)
    return w, v.T
