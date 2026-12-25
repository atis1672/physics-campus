"""Neutrino oscillations: two or three flavours, in vacuum or in matter of constant density.

Three flavours: the PMNS matrix in the standard parametrisation (Particle Data Group, Review of Particle Physics, "Neutrino
mixing"), the Hamiltonian in the flavour basis H = U diag(0, dm21, dm31) U^dagger / 2E + diag(V, 0, 0) with the matter
potential V = sqrt(2) G_F N_e (minus for antineutrinos, which also take U*), solved exactly by diagonalising H; with
constant density this is exact. Two flavours: P = sin^2 2theta sin^2(1.267 dm^2 L / E) in vacuum and the same with the
matter angle and splitting (MSW) in matter.

Parameters: NuFIT 6.0, I. Esteban, M.C. Gonzalez-Garcia, M. Maltoni, I. Martinez-Soler, J.P. Pinheiro, T. Schwetz,
JHEP 12 (2024) 216 (arXiv:2410.05380), table 1, the fit without Super-Kamiokande atmospheric data (IC19), both orderings.
Left out: varying density (the Sun, the Earth's core), decoherence of wave packets, energy resolution of a detector (an
average over a band of E can be switched on), sterile neutrinos, the flux and cross sections (these are probabilities)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

FLAVOURS = ("e", "mu", "tau")
K = 1.26693                                 # dm^2 [eV^2] L [km] / (4 E [GeV]) in radians: 1.26693 (hbar c, eV and km)
# G_F N_e for Y_e = 1/2 and density 1 g/cm^3, written as an eV^2 term 2 E V per GeV: 2 sqrt(2) G_F N_A Y_e rho E
A_PER = 7.6324e-5                           # eV^2 per (g/cm^3 * GeV), Y_e = 0.5

# NuFIT 6.0 (IC19, without SK atmospheric), table 1: (sin^2 th12, sin^2 th23, sin^2 th13, delta [deg], dm21 [eV^2], dm3l [eV^2])
NUFIT = {"normal": (0.307, 0.561, 0.02195, 177.0, 7.49e-5, 2.534e-3),
         "inverted": (0.308, 0.562, 0.02224, 285.0, 7.49e-5, -2.510e-3)}
NUFIT_1SIGMA = {"normal": (0.0115, 0.0135, 0.00056, 19.5, 0.19e-5, 0.024e-3),
                "inverted": (0.0115, 0.0135, 0.000565, 26.5, 0.19e-5, 0.0245e-3)}

# baselines and energies of real experiments (published), for the presets of the tab
EXPERIMENTS = {
    "t2k": dict(name="T2K", l_km=295.0, e_gev=0.6, initial="mu", rho=2.6, anti=False),
    "nova": dict(name="NOvA", l_km=810.0, e_gev=2.0, initial="mu", rho=2.84, anti=False),
    "dune": dict(name="DUNE", l_km=1300.0, e_gev=2.5, initial="mu", rho=2.848, anti=False),
    "juno": dict(name="JUNO", l_km=52.5, e_gev=0.004, initial="e", rho=2.6, anti=True),
    "kamland": dict(name="KamLAND", l_km=180.0, e_gev=0.004, initial="e", rho=2.6, anti=True),
    "dayabay": dict(name="Daya Bay", l_km=1.65, e_gev=0.004, initial="e", rho=2.6, anti=True),
}


@dataclass
class Mixing:
    s12: float = NUFIT["normal"][0]         # sin^2 theta12
    s23: float = NUFIT["normal"][1]
    s13: float = NUFIT["normal"][2]
    delta_deg: float = NUFIT["normal"][3]
    dm21: float = NUFIT["normal"][4]         # eV^2
    dm31: float = NUFIT["normal"][5]        # eV^2; NuFIT gives dm31 for the normal ordering, dm32 for the inverted (ordering())

    @classmethod
    def ordering(cls, name: str = "normal") -> "Mixing":
        s12, s23, s13, d, dm21, dm3l = NUFIT[name]
        dm31 = dm3l if dm3l > 0 else dm3l + dm21        # NuFIT: dm3l = dm31 (normal), dm32 (inverted)
        return cls(s12, s23, s13, d, dm21, dm31)

    def pmns(self) -> np.ndarray:
        c12, c23, c13 = (np.sqrt(1 - x) for x in (self.s12, self.s23, self.s13))
        s12, s23, s13 = (np.sqrt(x) for x in (self.s12, self.s23, self.s13))
        e = np.exp(-1j * np.radians(self.delta_deg))
        r23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]], complex)
        r13 = np.array([[c13, 0, s13 * e], [0, 1, 0], [-s13 / e, 0, c13]], complex)
        r12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]], complex)
        return r23 @ r13 @ r12


def matter_a(e_gev, rho: float, ye: float = 0.5):
    """2 E V in eV^2 for an energy in GeV and a density in g/cm^3."""
    return A_PER * rho * (ye / 0.5) * np.asarray(e_gev, float)


def probabilities(mix: Mixing, initial: str, l_km, e_gev, rho: float = 0.0, anti: bool = False) -> np.ndarray:
    """P(initial -> e, mu, tau) for every pair of baseline and energy (arrays broadcast together): shape (..., 3)."""
    l_km, e_gev = np.broadcast_arrays(np.asarray(l_km, float), np.asarray(e_gev, float))
    u = mix.pmns()
    if anti:
        u = u.conj()
    a = FLAVOURS.index(initial)
    m2 = np.array([0.0, mix.dm21, mix.dm31])
    h0 = (u * m2) @ u.conj().T                                       # eV^2, times 1/2E below
    flat_l, flat_e = l_km.ravel(), e_gev.ravel()
    out = np.empty((flat_l.size, 3))
    for n, (ll, ee) in enumerate(zip(flat_l, flat_e)):
        h = h0.copy()
        if rho:
            h[0, 0] += (-1 if anti else 1) * matter_a(ee, rho)
        w, v = np.linalg.eigh(h)
        phase = np.exp(-2j * K * w * ll / ee)                        # exp(-i w L / 2E) with K = 1/4 in these units: 2K
        amp = v @ (phase * v[a].conj())                              # S[:, a]
        out[n] = np.abs(amp) ** 2
    return out.reshape(l_km.shape + (3,))


def two_flavour(sin2_2theta: float, dm2: float, l_km, e_gev, rho: float = 0.0, anti: bool = False):
    """Appearance probability of two flavours, with the MSW matter angle for a constant density (the first flavour feels V)."""
    e_gev = np.asarray(e_gev, float)
    c2 = np.sqrt(max(1 - sin2_2theta, 0.0))
    s2 = np.sqrt(sin2_2theta)
    x = (-1 if anti else 1) * matter_a(e_gev, rho) / dm2 if rho else 0.0
    dm2m = dm2 * np.sqrt(s2 ** 2 + (c2 - x) ** 2)
    s22m = (dm2 * s2 / dm2m) ** 2
    return s22m * np.sin(K * dm2m * np.asarray(l_km, float) / e_gev) ** 2


def resonance_gev(dm2: float, cos_2theta: float, rho: float) -> float:
    """Energy of the MSW resonance in matter of density rho: 2 E V = dm^2 cos 2theta."""
    return dm2 * cos_2theta / (A_PER * rho)


def averaged(mix: Mixing, initial: str, l_km: float, e_gev, rho: float = 0.0, anti: bool = False, width: float = 0.0, n: int = 15):
    """P averaged over a Gaussian band of relative width `width` in E (a detector's resolution), Gauss-Hermite points."""
    e_gev = np.atleast_1d(np.asarray(e_gev, float))
    if width <= 0:
        return probabilities(mix, initial, l_km, e_gev, rho, anti)
    x, w = np.polynomial.hermite_e.hermegauss(n)
    w = w / w.sum()
    ee = np.clip(e_gev[:, None] * (1 + width * x[None, :]), 1e-6, None)
    p = probabilities(mix, initial, l_km, ee, rho, anti)
    return (p * w[None, :, None]).sum(1)
