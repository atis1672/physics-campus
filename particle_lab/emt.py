"""Effective medium theory (EMT) for the fcc metals of the crystal page, written for arrays, with what the page needs around it
(an fcc crystal, Maxwell-Boltzmann velocities, units). No outside package beyond NumPy.

Method: K.W. Jacobsen, P. Stoltze, J.K. Nørskov, "A semi-empirical effective medium theory for metals and alloys",
Surf. Sci. 366, 394 (1996). The energy of an atom is the energy of the same atom in a perfect fcc crystal whose neutral
sphere radius s gives the same embedding density, E_c(s) = E0 (1 + lambda (s - s0)) exp(-lambda (s - s0)), plus the
difference between the pair sums of the real and of that reference crystal (the "atomic-sphere correction"). Densities and
pair sums run over the first three neighbour shells and are cut smoothly between the third and the fourth shell with a
Fermi function that has fallen to 1e-4 at the fourth shell; the cutoff is the same for every metal and is set by the
largest s0 of the table, as in the paper's alloy form, so that the seven metals use one radius.

Units: CODATA 2014 values (eV, Å, amu, fs), the same that ASE 3.30.0 uses, so that runs agree with it to rounding."""
from __future__ import annotations

import math

import numpy as np

# CODATA 2014 (P.J. Mohr, D.B. Newell, B.N. Taylor, Rev. Mod. Phys. 88, 035009 (2016))
_C, _MU0, _H, _ME = 299792458.0, 4e-7 * math.pi, 6.62607004e-34, 9.10938356e-31
QE = 1.6021766208e-19                   # C
AMU = 1.66053904e-27                    # kg
_HBAR, _EPS0 = _H / (2 * math.pi), 1 / (_MU0 * _C ** 2)
BOHR = 4e10 * math.pi * _EPS0 * _HBAR ** 2 / _ME / QE ** 2      # Å
KB = 1.38064852e-23 / QE                # eV/K
FS = 1e-15 / (1e-10 * math.sqrt(AMU / QE))      # one femtosecond in the time unit Å sqrt(amu/eV)

BETA = 1.809                            # (16 pi / 3)^(1/3) / sqrt(2): nearest-neighbour distance / neutral sphere radius in fcc

# Parameters of Jacobsen, Stoltze and Nørskov, Surf. Sci. 366, 394 (1996), as tabulated in ASE 3.30.0; not read from the
# paper itself (checking them against its Table 1 is an open point of the plan).
#           E0 (eV)  s0 (bohr)  V0 (eV)  eta2   kappa  lambda (1/bohr)
PARAMS = {"Al": (-3.28, 3.00, 1.493, 1.240, 2.000, 1.169),
          "Ni": (-4.44, 2.60, 3.673, 1.669, 2.757, 1.948),
          "Cu": (-3.51, 2.67, 2.476, 1.652, 2.740, 1.906),
          "Pd": (-3.90, 2.87, 2.773, 1.818, 3.107, 2.155),
          "Ag": (-2.96, 3.01, 2.132, 1.652, 2.790, 1.892),
          "Pt": (-5.85, 2.90, 4.067, 1.812, 3.145, 2.192),
          "Au": (-3.80, 3.00, 2.321, 1.674, 2.873, 2.182)}

# lattice constants (Å): C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), ch. 1, table 4
LATTICE = {"Cu": 3.61, "Ni": 3.52, "Al": 4.05, "Ag": 4.09, "Au": 4.08, "Pd": 3.89, "Pt": 3.92}
Z = {"Al": 13, "Ni": 28, "Cu": 29, "Pd": 46, "Ag": 47, "Pt": 78, "Au": 79}
# standard atomic weights (u): CIAAW / IUPAC, the values ASE 3.30.0 uses
MASS = {"Cu": 63.546, "Ni": 58.6934, "Al": 26.9815385, "Ag": 107.8682, "Au": 196.966569, "Pd": 106.42, "Pt": 195.084}


def cutoff() -> tuple:
    """(rc, r_list, acut) in Å: the Fermi function 1/(1 + exp(acut (r - rc))) is centred between the third and the fourth
    neighbour shell of the metal with the largest s0 and is 1e-4 at the fourth; pairs are listed up to rc + 0.5 Å."""
    s = max(p[1] for p in PARAMS.values()) * BOHR
    r1 = BETA * s                                    # nearest-neighbour distance
    rc = r1 * 0.5 * (math.sqrt(3.0) + 2.0)
    acut = math.log(9999.0) / (2.0 * r1 - rc)
    return rc, rc + 0.5, acut


def gammas(s0: float, eta2: float, kappa: float, rc: float, acut: float) -> tuple:
    """Sums over the first three shells (12, 6, 24 neighbours) of the cut density and pair terms of the perfect crystal at
    s0, each divided by 12: gamma1 (density) and gamma2 (pair)."""
    g1 = g2 = 0.0
    for n, k in ((12, 1), (6, 2), (24, 3)):
        r = BETA * s0 * math.sqrt(k)
        w = 1.0 / (1.0 + math.exp(acut * (r - rc)))
        g1 += n / 12 * w * math.exp(-eta2 * (r - BETA * s0))
        g2 += n / 12 * w * math.exp(-kappa / BETA * (r - BETA * s0))
    return g1, g2


def fcc_cubic(metal: str, n: int) -> tuple:
    """(positions n^3 * 4 x 3 in Å, cell edges 3) of an fcc crystal of n x n x n cubic cells; the atoms come cell by cell,
    the last index fastest, four atoms per cell in the order (0,0,0), (0,1/2,1/2), (1/2,0,1/2), (1/2,1/2,0)."""
    a = LATTICE[metal]
    basis = np.array([[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]]) * a
    shifts = np.array([(i, j, k) for i in range(n) for j in range(n) for k in range(n)], float) * a
    pos = (shifts[:, None, :] + basis[None, :, :]).reshape(-1, 3)
    return pos, np.full(3, n * a)


def maxwell_boltzmann(masses, temperature_k: float, seed: int) -> np.ndarray:
    """Velocities (Å per time unit) drawn from Maxwell-Boltzmann at the temperature, then the centre-of-mass motion taken
    away and the velocities scaled back to the kinetic energy they had. Normal numbers from numpy's RandomState(seed), three
    per atom in atom order (the order ASE 3.30.0 uses, so that old experiment files give the same run)."""
    m = np.asarray(masses, float)[:, None]
    p = np.random.RandomState(seed).standard_normal((len(m), 3)) * np.sqrt(m * KB * temperature_k)
    k0 = (p * p / m).sum()
    p -= m * (p.sum(0) / m.sum())
    k1 = (p * p / m).sum()
    if k1 > 0:
        p *= math.sqrt(k0 / k1)
    return p / m


class EMT:
    """Energy (eV) and forces (eV/Å) of one fcc metal in an orthorhombic periodic cell. Zero is the perfect crystal at s0;
    a free atom has the energy -E0, the cohesive energy."""

    SKIN = 0.7

    def __init__(self, metal: str):
        p = PARAMS[metal]
        self.rc, self.r_list, self.acut = cutoff()
        self.e0, self.s0, self.v0 = p[0], p[1] * BOHR, p[2]
        self.eta2, self.kappa, self.lam = p[3] / BOHR, p[4] / BOHR, p[5] / BOHR
        g1, self.g2 = gammas(self.s0, self.eta2, self.kappa, self.rc, self.acut)
        self.i12g1 = 1 / (12 * g1)
        self._ref = None

    def _dens(self, r):
        """Density an atom gets from a neighbour at r, and its derivative."""
        w = 1 / (1 + np.exp(self.acut * (r - self.rc)))
        d = np.exp(-self.eta2 * (r - BETA * self.s0)) * w
        return d, d * (self.acut * (w - 1) - self.eta2)

    def _dens2(self, r):
        """Pair term of a neighbour at r, and its derivative."""
        w = 1 / (1 + np.exp(self.acut * (r - self.rc)))
        d = np.exp(-self.kappa * (r / BETA - self.s0)) * w
        return d, d * (self.acut * (w - 1) - self.kappa / BETA)

    def _embed(self, s1):
        """Energy of an atom in the density s1 (cohesive function plus the reference crystal's pair sum) and its derivative
        with respect to s1."""
        s1 = np.maximum(s1, 1e-30)
        ds = -np.log(s1 * self.i12g1) / (BETA * self.eta2)
        x = self.lam * ds
        with np.errstate(over="ignore", invalid="ignore"):
            ex, r6 = np.exp(-x), 6 * self.v0 * np.exp(-self.kappa * ds)
            e = self.e0 * (1 + x) * ex + r6
            de = (-self.e0 * self.lam * x * ex - self.kappa * r6) / (-BETA * self.eta2 * s1)
        return e, de

    def pairs(self, pos, cell):
        """Neighbour pairs, renewed when an atom has moved half the skin."""
        from scipy.spatial import cKDTree
        if self._ref is None or len(self._ref) != len(pos) or ((pos - self._ref) ** 2).sum(1).max() > (self.SKIN / 2) ** 2:
            if cell.min() < 2 * (self.r_list + self.SKIN):
                raise ValueError("the crystal is too small for the range of the potential")
            q = cKDTree(np.mod(pos, cell) % cell, boxsize=cell).query_pairs(self.r_list + self.SKIN, output_type="ndarray")
            self._i, self._j, self._ref = q[:, 0], q[:, 1], pos.copy()
        return self._i, self._j

    def extra(self, r):
        """Pair energy added to EMT and its derivative (none here; the crystal page adds the close-range repulsion)."""
        return None

    def __call__(self, pos, cell):
        """(energy in eV, forces n x 3 in eV/Å)."""
        n = len(pos)
        i, j = self.pairs(pos, cell)
        v = pos[i] - pos[j]
        v -= cell * np.round(v / cell)
        r = np.sqrt((v ** 2).sum(1))
        k = r < self.r_list
        i, j, v, r = i[k], j[k], v[k], np.maximum(r[k], 0.021)
        self.r_min = float(r.min()) if len(r) else float("inf")      # closest pair of this call, Å
        d1, dd1 = self._dens(r)
        d2, dd2 = self._dens2(r)
        s1 = np.bincount(i, d1, n) + np.bincount(j, d1, n)
        lone = s1 <= 0
        e, de = self._embed(s1)
        e, de = np.where(lone, 0.0, e), np.where(lone, 0.0, de)
        h = -self.v0 / self.g2
        energy = float(e.sum() + h * d2.sum()) - self.e0 * n
        dr = (de[i] + de[j]) * dd1 + h * dd2
        add = self.extra(r)
        if add is not None:
            c, ea, da = add
            energy += float(ea.sum())
            dr[c] += da
        f = (-dr / r)[:, None] * v
        out = np.empty((n, 3))
        for a in range(3):
            out[:, a] = np.bincount(i, f[:, a], n) - np.bincount(j, f[:, a], n)
        return energy, out
