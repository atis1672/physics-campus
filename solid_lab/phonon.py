"""Lattice vibrations of a chain: the dispersion ω(k) from the dynamical matrix (numerical eigenvalues at each k) against the
closed formulas of the monatomic and the diatomic chain, the normal modes of a finite chain with fixed ends, the density of
states and the heat capacity of the chain against Debye's model. Units: spring constant K in N/m, masses in u, lattice
constant a in nm; ω in rad/ps (THz·2π), frequencies ν in THz."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as C

U = C.atomic_mass                              # kg
KB = C.k
HBAR = C.hbar


def omega_scale(K, M):
    """√(K/M) in rad/ps for K in N/m and M in u."""
    return math.sqrt(K / (M * U)) * 1e-12


def dynamical(k, a, K, masses, K2=None):
    """The dynamical matrix of a chain whose cell holds len(masses) atoms joined by springs K (and K2 between cells for two
    atoms: alternating springs), at wavevector k (1/nm); its eigenvalues are ω² (rad²/ps²)."""
    n = len(masses)
    m = np.asarray(masses, float) * U
    springs = [K] * n if K2 is None else [K, K2] * (n // 2) if n % 2 == 0 else [K] * n
    D = np.zeros((n, n), complex)
    for j in range(n):                         # spring j joins atom j and atom j+1 (the next one in the cell, or the next cell)
        s = springs[j]
        i2 = (j + 1) % n
        phase = np.exp(1j * k * a) if j == n - 1 else 1.0
        D[j, j] += s / m[j]
        D[i2, i2] += s / m[i2]
        D[j, i2] -= s / math.sqrt(m[j] * m[i2]) * phase
        D[i2, j] -= s / math.sqrt(m[j] * m[i2]) * np.conj(phase)
    return D * 1e-24


def dispersion(ks, a, K, masses, K2=None):
    """ω(k) of every branch (rad/ps), lowest first, by numerical eigenvalues of the dynamical matrix."""
    out = []
    for k in ks:
        w2 = np.linalg.eigvalsh(dynamical(k, a, K, masses, K2))
        out.append(np.sqrt(np.clip(w2, 0, None)))
    return np.array(out)


def mono_exact(ks, a, K, M):
    """ω = 2√(K/M)|sin(ka/2)|."""
    return 2 * omega_scale(K, M) * np.abs(np.sin(np.asarray(ks) * a / 2))


def diatomic_exact(ks, a, K, M1, M2):
    """Both branches of the diatomic chain (one spring K): ω² = K(1/M₁ + 1/M₂) ∓ K√((1/M₁ + 1/M₂)² − 4sin²(ka/2)/(M₁M₂))."""
    m1, m2 = M1 * U, M2 * U
    s = (1 / m1 + 1 / m2)
    root = np.sqrt(np.clip(s * s - 4 * np.sin(np.asarray(ks) * a / 2) ** 2 / (m1 * m2), 0, None))
    lo = np.sqrt(np.clip(K * (s - root), 0, None)) * 1e-12
    hi = np.sqrt(K * (s + root)) * 1e-12
    return lo, hi


def finite_modes(n, K, M):
    """Normal modes of n equal masses between two fixed walls (n + 1 springs K): eigenvalues of the tridiagonal matrix;
    exact ω_j = 2√(K/M) sin(jπ/(2(n+1))), shapes sin(jπl/(n+1))."""
    from scipy.linalg import eigh_tridiagonal
    w2, vec = eigh_tridiagonal(np.full(n, 2.0), np.full(n - 1, -1.0))
    return np.sqrt(np.clip(w2, 0, None)) * omega_scale(K, M), vec.T


def finite_exact(n, K, M):
    j = np.arange(1, n + 1)
    return 2 * omega_scale(K, M) * np.sin(j * math.pi / (2 * (n + 1)))


def dos(a, K, masses, bins=200, nk=20000):
    """Density of states g(ν) (states per THz per cell, ∫g dν = number of branches) from a fine k grid of the numerical
    dispersion."""
    ks = (np.arange(nk) + 0.5) / nk * 2 * math.pi / a - math.pi / a
    nu = dispersion(ks, a, K, masses).ravel() / (2 * math.pi)
    top = float(nu.max()) * 1.0001
    h, edges = np.histogram(nu, bins=bins, range=(0, top))
    width = edges[1] - edges[0]
    return 0.5 * (edges[1:] + edges[:-1]), h / (nk * width)


def mono_dos_exact(nu, K, M):
    """g(ν) of the monatomic chain: (2/π)/√(ν_max² − ν²), ν_max = 2√(K/M)/2π (per THz per atom)."""
    numax = 2 * omega_scale(K, M) / (2 * math.pi)
    nu = np.asarray(nu, float)
    return np.where(nu < numax, 2 / (math.pi * np.sqrt(np.clip(numax ** 2 - nu ** 2, 1e-300, None))), 0.0)


def heat_capacity(T, a, K, masses, nk=4000):
    """C per cell in units of k_B from the numerical dispersion (sum of Einstein terms over the k grid)."""
    ks = (np.arange(nk) + 0.5) / nk * 2 * math.pi / a - math.pi / a
    w = dispersion(ks, a, K, masses).ravel() * 1e12
    out = []
    for t in np.atleast_1d(T):
        x = HBAR * w / (KB * t)
        x = x[x > 1e-12]
        ex = np.exp(-x)
        out.append(float(np.sum(x * x * ex / (1 - ex) ** 2)) / nk)
    return np.array(out)


def debye_1d(T, theta):
    """Debye heat capacity of a one-dimensional chain per atom (k_B): (T/θ)∫₀^{θ/T} x²eˣ/(eˣ−1)² dx."""
    from scipy.integrate import quad
    out = []
    for t in np.atleast_1d(T):
        u = theta / t
        f = (lambda x: x * x * math.exp(-x) / (1 - math.exp(-x)) ** 2 if x > 1e-8 else 1.0)  # noqa: E731
        out.append(quad(f, 0, u, limit=200)[0] / u)
    return np.array(out)


def sound_speed(a, K, M):
    """v = a√(K/M) in m/s (a in nm)."""
    return a * 1e-9 * math.sqrt(K / (M * U))
