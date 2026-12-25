"""Heat capacity of solids and of a two-level system, and fits to measured data (no window here).

Debye and Einstein models per mole of atoms, the electronic term γT of a metal, the Schottky anomaly of a two-level
system, the low-temperature fit C/T = γ + βT² and a fit of the whole Debye curve, a reader for the user's (T, C) file
and an example data set (made by the program, labelled as such, not a measurement).

Sources: P. Debye, Ann. Phys. 39, 789 (1912); A. Einstein, Ann. Phys. 22, 180 (1907); C. Kittel, Introduction to Solid State
Physics, 8th ed. (2005), ch. 5 (Debye temperatures, table 1) and ch. 6 (electronic heat capacity, table 2); N.W. Ashcroft,
N.D. Mermin, Solid State Physics (1976), ch. 23; W. Schottky, Phys. Z. 23, 448 (1922)."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import curve_fit

R = 8.314462618                       # J/(mol K), CODATA 2018 (exact k_B N_A)
DEBYE_LOW = 12 * math.pi ** 4 / 5      # C/(N k) → DEBYE_LOW (T/θ)³ as T → 0
ERR_ROWS = "fewer than 3 rows of numbers in the file"
ERR_LOW = "the low-temperature fit needs at least 3 points"
ERR_BETA = "the T³ term came out negative: lower the upper limit of the fit"
ERR_SIGMA = "an error of zero or below cannot weight a fit"
# Superconducting transition temperatures (K): below them the electrons no longer give γT. C. Kittel (2005), ch. 10, table 1.
T_SC = {"Al": 1.140, "Pb": 7.193}

# Debye temperature θ_D (K, from the heat capacity) and electronic coefficient γ (mJ mol⁻¹ K⁻²) of a few elements:
# C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), ch. 5 table 1 and ch. 6 table 2. γ is None for insulators.
MATERIALS = {
    "Cu": (343.0, 0.695), "Ag": (225.0, 0.646), "Au": (165.0, 0.729), "Al": (428.0, 1.35), "Pb": (105.0, 2.98),
    "Na": (158.0, 1.38), "Fe": (470.0, 4.98), "Si": (645.0, None), "C (elmas/diamond)": (2230.0, None),
}


# ------------------------------------------------------------------------------------------------- models
def _debye_integral(xd: float) -> float:
    """∫₀^xd x⁴ eˣ/(eˣ − 1)² dx."""
    if xd <= 0:
        return 0.0
    if xd < 1e-3:                                   # x⁴ eˣ/(eˣ−1)² ≈ x² near 0
        return xd ** 3 / 3
    if xd > 60:                                     # the rest of the integral beyond xd is below 1e−20
        return 4 * math.pi ** 4 / 15
    f = lambda x: x ** 4 * math.exp(-x) / (-math.expm1(-x)) ** 2 if x > 0 else 0.0
    return quad(f, 0, xd, limit=200, epsabs=0, epsrel=1e-12)[0]


def debye(T, theta):
    """C/(N k) of the Debye model: 9 (T/θ)³ ∫₀^(θ/T) x⁴ eˣ/(eˣ−1)² dx (→ 3 when hot, → (12π⁴/5)(T/θ)³ when cold)."""
    scalar = np.ndim(T) == 0
    T = np.atleast_1d(np.asarray(T, float))
    out = np.array([0.0 if t <= 0 else 9 * (t / theta) ** 3 * _debye_integral(theta / t) for t in T])
    return float(out[0]) if scalar else out


def einstein(T, theta):
    """C/(N k) of the Einstein model: 3 x² eˣ/(eˣ−1)², x = θ_E/T."""
    T = np.asarray(T, float)
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        x = theta / T
        c = 3 * x * x * np.exp(-x) / (-np.expm1(-x)) ** 2
    return np.where(T > 0, np.nan_to_num(c, nan=0.0), 0.0)


def debye_energy(T, theta):
    """Thermal energy per atom over k θ (no zero-point part): 9 (T/θ)⁴ ∫₀^(θ/T) x³/(eˣ−1) dx."""
    T = np.atleast_1d(np.asarray(T, float))
    out = []
    for t in T:
        xd = theta / t
        f = lambda x: x ** 3 / math.expm1(x) if x > 0 else 0.0
        out.append(9 * (t / theta) ** 4 * quad(f, 0, min(xd, 700), limit=200, epsabs=0, epsrel=1e-12)[0])
    return np.array(out)


def total(T, theta, gamma_mj=0.0, atoms=1, model="debye"):
    """Molar heat capacity in J mol⁻¹ K⁻¹ of a solid with `atoms` atoms per formula unit: lattice (Debye or Einstein) plus
    the electronic term γT (γ in mJ mol⁻¹ K⁻²)."""
    lat = debye(T, theta) if model == "debye" else einstein(T, theta)
    return atoms * R * np.asarray(lat) + gamma_mj * 1e-3 * np.asarray(T, float)


def einstein_match(theta_d: float) -> float:
    """θ_E that gives the same high-temperature correction as the Debye model: C → 3[1 − (θ/T)²/20] (Debye) and
    3[1 − (θ_E/T)²/12] (Einstein) give θ_E = √(3/5) θ_D."""
    return math.sqrt(3 / 5) * theta_d


def schottky(T, gap, g0=1, g1=1):
    """C/(N k) of a two-level system with level spacing gap (in K) and degeneracies g0 (lower) and g1 (upper)."""
    T = np.asarray(T, float)
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        x = gap / T
        r = (g1 / g0) * np.exp(-x)
        c = x * x * r / (1 + r) ** 2
    return np.where(T > 0, np.nan_to_num(c, nan=0.0), 0.0)


def schottky_energy(T, gap, g0=1, g1=1):
    """Mean energy per particle over k (in K): gap times the fraction in the upper level."""
    T = np.asarray(T, float)
    with np.errstate(over="ignore"):
        r = (g1 / g0) * np.exp(-gap / T)
    return gap * r / (1 + r)


def schottky_entropy(T, gap, g0=1, g1=1):
    """S/(N k) = ln Z + E/kT (Z per particle, ground level at 0)."""
    T = np.asarray(T, float)
    z = g0 + g1 * np.exp(-gap / T)
    return np.log(z) + schottky_energy(T, gap, g0, g1) / T


def schottky_entropy_limits(g0=1, g1=1):
    """S/Nk when cold (ln g0), when hot (ln(g0 + g1)) and the rise between them, ln(1 + g1/g0) = ∫ C/T dT."""
    return math.log(g0), math.log(g0 + g1), math.log(1 + g1 / g0)


def schottky_peak(gap, g0=1, g1=1):
    """Temperature and height of the Schottky peak, by maximising C over x = gap/T."""
    from scipy.optimize import minimize_scalar
    r = g1 / g0
    f = lambda x: -(x * x * r * math.exp(-x) / (1 + r * math.exp(-x)) ** 2)
    res = minimize_scalar(f, bounds=(0.1, 20), method="bounded", options={"xatol": 1e-12})
    return gap / res.x, -res.fun


# ------------------------------------------------------------------------------------------------- fits
def theta_from_beta(beta: float, atoms: int = 1) -> float:
    """θ_D from the T³ coefficient β (J mol⁻¹ K⁻⁴): β = (12π⁴/5) atoms R / θ³."""
    return (DEBYE_LOW * atoms * R / beta) ** (1 / 3)


def low_fit(T, C, sigma=None, tmax=None, atoms=1):
    """Fit C/T = γ + β T² to the points with T ≤ tmax (weighted when sigma is given): γ (mJ mol⁻¹ K⁻²) and θ_D, with errors
    (from the covariance, widened by the scatter when χ²/dof > 1), the number of points and χ²/dof."""
    T, C = np.asarray(T, float), np.asarray(C, float)
    s = np.ones_like(C) if sigma is None else np.asarray(sigma, float)
    keep = (T > 0) & np.isfinite(C) & (s > 0) & ((T <= tmax) if tmax else True)
    T, C, s = T[keep], C[keep], s[keep]
    if len(T) < 3:
        raise ValueError(ERR_LOW)
    y, sy = C / T, s / T
    A = np.column_stack([np.ones_like(T), T * T]) / sy[:, None]
    coef, *_ = np.linalg.lstsq(A, y / sy, rcond=None)
    cov = np.linalg.inv(A.T @ A)
    chi2 = float(np.sum(((A @ coef) - y / sy) ** 2)) / max(len(T) - 2, 1)
    if sigma is None or chi2 > 1:
        cov = cov * chi2
    g, b = coef
    eg, eb = math.sqrt(cov[0, 0]), math.sqrt(cov[1, 1])
    if b <= 0:
        raise ValueError(ERR_BETA)
    th = theta_from_beta(b, atoms)
    return {"gamma": g * 1e3, "gamma_err": eg * 1e3, "beta": b, "beta_err": eb, "theta": th, "theta_err": th * eb / (3 * b),
            "n": int(len(T)), "chi2": chi2}


def debye_fit(T, C, sigma=None, atoms=1, metal=True, theta0=300.0):
    """Fit the whole curve C = atoms·R·C_D(T; θ_D) + γT (γ only when metal): θ_D and γ with errors, χ²/dof."""
    T, C = np.asarray(T, float), np.asarray(C, float)
    s = None if sigma is None else np.asarray(sigma, float)
    if s is not None and not np.all(s > 0):
        raise ValueError(ERR_SIGMA)
    if metal:
        f = lambda t, th, g: total(t, th, g, atoms)
        p0, bounds = (theta0, 1.0), ([5, -50], [5000, 100])
    else:
        f = lambda t, th: total(t, th, 0.0, atoms)
        p0, bounds = (theta0,), ([5], [5000])
    p, cov = curve_fit(lambda t, *a: np.asarray(f(t, *a), float), T, C, p0=p0, sigma=s, absolute_sigma=s is not None, bounds=bounds)
    resid = (C - np.asarray(f(T, *p), float)) / (s if s is not None else 1.0)
    chi2 = float(np.sum(resid ** 2)) / max(len(T) - len(p), 1)
    if s is not None and chi2 > 1:
        cov = cov * chi2
    out = {"theta": float(p[0]), "theta_err": float(math.sqrt(cov[0, 0])), "chi2": chi2, "n": int(len(T))}
    if metal:
        out.update(gamma=float(p[1]), gamma_err=float(math.sqrt(cov[1, 1])))
    return out


# ------------------------------------------------------------------------------------------------- data
def read_data(path):
    """(T, C, sigma or None) from a text file: two or three columns (T in K, C in J mol⁻¹ K⁻¹, its error), separated by
    commas, semicolons, tabs or spaces; with semicolons a decimal comma is allowed; lines that are not numbers are skipped."""
    rows = []
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line[0] in "#%;":
            continue
        if ";" in line:
            parts = [p.strip().replace(",", ".") for p in line.split(";")]
        elif "\t" in line:
            parts = line.split("\t")
        elif "," in line:
            parts = line.split(",")
        else:
            parts = line.split()
        try:
            vals = [float(p) for p in parts if p.strip() != ""]
        except ValueError:
            continue
        if len(vals) >= 2:
            rows.append(vals[:3])
    if len(rows) < 3:
        raise ValueError(ERR_ROWS)
    width = min(len(r) for r in rows)
    a = np.array([r[:width] for r in rows], float)
    order = np.argsort(a[:, 0])
    a = a[order]
    return a[:, 0], a[:, 1], (a[:, 2] if width >= 3 else None)


def example_data(seed: int = 1, theta: float = 343.0, gamma_mj: float = 0.695, noise: float = 0.01):
    """An example data set made by the program (not a measurement): Debye θ = 343 K and γ = 0.695 mJ mol⁻¹ K⁻² (Kittel's
    values for copper), 2 to 300 K, with a relative error of 1 % drawn with the seed."""
    rng = np.random.default_rng(seed)
    T = np.concatenate([np.arange(2.0, 20.0, 1.0), np.arange(20.0, 60.0, 4.0), np.arange(60.0, 301.0, 20.0)])
    C = total(T, theta, gamma_mj)
    s = noise * C
    return T, C + rng.normal(0, 1, len(T)) * s, s
