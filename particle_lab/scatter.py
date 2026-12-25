"""Elastic electron scattering on nuclei: the Mott cross section and the form factor of the nuclear charge.

dσ/dΩ = (Zα ħc / 2E)² cos²(θ/2) / sin⁴(θ/2) · E'/E · |F(q)|²: a relativistic electron (β = 1) on a spin-0 nucleus that
recoils, in the first Born approximation (plane waves). The form factor is the Fourier transform of the charge density,
normalised to 1; the momentum transfer is q = 2 sqrt(E E') sin(θ/2) / ħc. Densities: point, uniform sphere, two-parameter
Fermi (diffuseness a = 0.52 fm, i.e. a surface thickness t = 4.39 a of about 2.3 fm as R. Hofstadter, Rev. Mod. Phys. 28, 214
(1956) found) and, for light nuclei, the modified harmonic oscillator of the shell model (1s and 1p protons). Every model
is set to the measured rms charge radius (I. Angeli, K.P. Marinova, At. Data Nucl. Data Tables 99, 69 (2013)).
Left out: Coulomb distortion of the electron waves (for heavy nuclei it fills the minima and moves them to slightly smaller
angles), magnetic scattering (no spin-0 target has it), radiative corrections, the finite size of the proton is inside the
charge radius."""
from __future__ import annotations

import math

import numpy as np

HBARC = 197.3269804                         # MeV fm
ALPHA = 1 / 137.035999084
AMU = 931.49410242                          # MeV
FM2_MB = 10.0                               # 1 fm² = 10 mb
A_FERMI = 0.52                              # fm

# measured rms charge radii (fm) and their uncertainties, Angeli & Marinova 2013; Z, A, mass in u
NUCLEI = {"C-12": (6, 12, 12.0, 2.4702, 0.0022), "O-16": (8, 16, 15.9949, 2.6991, 0.0052), "Ca-40": (20, 40, 39.9626, 3.4776, 0.0019),
          "Ni-58": (28, 58, 57.9353, 3.7745, 0.0014), "Sn-120": (50, 120, 119.9022, 4.6519, 0.0021), "Au-197": (79, 197, 196.9666, 5.4371, 0.0038),
          "Pb-208": (82, 208, 207.9767, 5.5012, 0.0013)}
MODELS = ("point", "sphere", "fermi", "ho")


def recoil(e_mev: float, theta, mass_mev: float):
    """E'/E of the scattered electron."""
    return 1.0 / (1.0 + 2.0 * e_mev / mass_mev * np.sin(np.asarray(theta, float) / 2) ** 2)


def q_transfer(e_mev: float, theta, mass_mev: float):
    """Momentum transfer in fm⁻¹."""
    th = np.asarray(theta, float)
    return 2.0 * e_mev * np.sqrt(recoil(e_mev, th, mass_mev)) * np.sin(th / 2) / HBARC


def rutherford(e_mev: float, theta, z: int):
    """Rutherford cross section of a relativistic electron (β = 1), mb/sr, no recoil."""
    s = np.sin(np.asarray(theta, float) / 2)
    return (z * ALPHA * HBARC / (2 * e_mev)) ** 2 / s ** 4 * FM2_MB


def mott(e_mev: float, theta, z: int, mass_mev: float):
    """Mott cross section of a point nucleus with recoil, mb/sr."""
    th = np.asarray(theta, float)
    return rutherford(e_mev, th, z) * np.cos(th / 2) ** 2 * recoil(e_mev, th, mass_mev)


# ------------------------------------------------------------------------------------------------ densities and form factors
def sphere_radius(rms: float) -> float:
    return math.sqrt(5.0 / 3.0) * rms


def ho_a(z: int, rms: float) -> float:
    """Oscillator length a of the modified harmonic oscillator density (1 + α r²/a²) exp(-r²/a²), α = (Z - 2)/3, with the given rms."""
    al = (z - 2) / 3
    return rms / math.sqrt((1.5 + 3.75 * al) / (1 + 1.5 * al))


def fermi_c(rms: float, a: float = A_FERMI) -> float:
    """Half-density radius c of a Fermi density with diffuseness a and the given rms (exact moments, bisection)."""
    lo, hi = 0.1, 3 * rms
    for _ in range(80):
        c = 0.5 * (lo + hi)
        if fermi_rms(c, a) < rms:
            lo = c
        else:
            hi = c
    return 0.5 * (lo + hi)


def _grid(c: float, a: float):
    r = np.linspace(0.0, c + 14 * a, 4001)
    return r, 1.0 / (1.0 + np.exp((r - c) / a))


def fermi_rms(c: float, a: float = A_FERMI) -> float:
    r, rho = _grid(c, a)
    return math.sqrt(np.trapezoid(rho * r ** 4, r) / np.trapezoid(rho * r ** 2, r))


def density(model: str, z: int, rms: float, r):
    """Charge density normalised to Z protons, e/fm³."""
    r = np.asarray(r, float)
    if model == "sphere":
        big = sphere_radius(rms)
        rho = np.where(r <= big, 1.0, 0.0)
        norm = 4 / 3 * math.pi * big ** 3
    elif model == "fermi":
        c = fermi_c(rms)
        rg, rh = _grid(c, A_FERMI)
        rho = 1.0 / (1.0 + np.exp((r - c) / A_FERMI))
        norm = 4 * math.pi * np.trapezoid(rh * rg ** 2, rg)
    elif model == "ho":
        a, al = ho_a(z, rms), (z - 2) / 3
        rho = (1 + al * r ** 2 / a ** 2) * np.exp(-r ** 2 / a ** 2)
        norm = math.pi ** 1.5 * a ** 3 * (1 + 1.5 * al)
    else:
        return np.zeros_like(r)
    return z * rho / norm


def form_factor(model: str, z: int, rms: float, q):
    """F(q), normalised to F(0) = 1."""
    q = np.maximum(np.asarray(q, float), 1e-9)
    if model == "point":
        return np.ones_like(q)
    if model == "sphere":
        x = q * sphere_radius(rms)
        return 3 * (np.sin(x) - x * np.cos(x)) / x ** 3
    if model == "ho":
        a, al = ho_a(z, rms), (z - 2) / 3
        return (1 - al * (q * a) ** 2 / (2 * (2 + 3 * al))) * np.exp(-(q * a) ** 2 / 4)
    c = fermi_c(rms)                                               # Fermi: the Fourier transform done numerically
    r, rho = _grid(c, A_FERMI)
    norm = np.trapezoid(rho * r ** 2, r)
    qq = q.ravel()
    out = np.array([np.trapezoid(rho * r * np.sin(k * r), r) / (k * norm) for k in qq])
    return out.reshape(q.shape)


def cross_section(model: str, nucleus: str, e_mev: float, theta):
    """dσ/dΩ in mb/sr of electrons of energy e_mev on the nucleus, with the form factor of the model."""
    z, a, m_u, rms, _err = NUCLEI[nucleus]
    m = m_u * AMU
    return mott(e_mev, theta, z, m) * form_factor(model, z, rms, q_transfer(e_mev, theta, m)) ** 2


def first_zero(model: str, z: int, rms: float, qmax: float = 6.0) -> float | None:
    """q (fm⁻¹) of the first zero of F, None if there is none below qmax."""
    q = np.linspace(0.01, qmax, 3000)
    f = form_factor(model, z, rms, q)
    k = np.nonzero(np.sign(f[1:]) != np.sign(f[:-1]))[0]
    if not len(k):
        return None
    i = int(k[0])
    return float(q[i] - f[i] * (q[i + 1] - q[i]) / (f[i + 1] - f[i]))


def r0_fit(names=tuple(NUCLEI)) -> tuple[float, float]:
    """R = r0 A^(1/3) fitted through the origin to the equivalent uniform-sphere radii sqrt(5/3) rms: (r0, its standard error)."""
    x = np.array([NUCLEI[k][1] ** (1 / 3) for k in names])
    y = np.array([sphere_radius(NUCLEI[k][3]) for k in names])
    r0 = float((x * y).sum() / (x * x).sum())
    res = y - r0 * x
    return r0, float(math.sqrt((res ** 2).sum() / (len(x) - 1) / (x * x).sum()))
