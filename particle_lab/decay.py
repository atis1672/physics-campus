"""Beta decay and gamma transitions: the beta spectrum with the Fermi function, the Kurie plot and the ft value; the
Weisskopf single-particle estimates of gamma transition rates.

Units: electron kinetic energy T in keV for the user, inside the formulas the total energy W = 1 + T/mc² and the momentum
p = sqrt(W² − 1) in units of the electron mass (mc², mc); R is the nuclear radius in units of ħ/mc.

Sources
- Allowed spectrum dN/dW ∝ F(Z, W) p W (W0 − W)² and the Kurie plot: K. S. Krane, Introductory Nuclear Physics (Wiley 1988),
  chapter 9.3-9.4; E. Fermi, Z. Phys. 88, 161 (1934).
- Relativistic Fermi function F(Z, W) = 2(1 + γ)(2pR)^(2γ−2) e^(πη) |Γ(γ + iη)|² / Γ(2γ + 1)², γ = sqrt(1 − (αZ)²),
  η = ±αZ W / p (+ for β⁻, − for β⁺, Z of the daughter): P. Huber, Phys. Rev. C 84, 024617 (2011), eq. (4); H. Behrens and
  J. Jänecke, Landolt-Börnstein I/4 (1969). R = 1.2 A^(1/3) fm.
- Shape factor of a first-forbidden unique transition (ΔJ = 2, parity change), S = p² + q², q = W0 − W: Krane eq. 9.40.
- f = ∫ F p W (W0 − W)² dW from 1 to W0, t the partial half-life: Krane 9.5. Published log ft for comparison: ENSDF via NNDC
  (3H 3.05, 14C 9.04, 32P 7.90) and the neutron f = 1.6887 of D. H. Wilkinson, Nucl. Phys. A 377, 474 (1982), which also has
  the small corrections left out here (radiative, recoil, screening, finite size beyond R).
- Weisskopf estimates: λ(EL) = 2(L+1) / (L [(2L+1)!!]²) α c k^(2L+1) (3/(L+3))² R^(2L), k = E/ħc, of a single proton
  moving between shell-model states, R = 1.2 A^(1/3) fm; λ(ML) the same with (3/(L+2))² R^(2L−2) · 10 (ħ/m_p c)²: V. F. Weisskopf, Phys. Rev. 83, 1073 (1951); J. M. Blatt and V. F. Weisskopf,
  Theoretical Nuclear Physics (1952); numerically Krane eq. 10.13 (λ in 1/s, E in MeV):
  E1 1.0e14 A^(2/3) E³, E2 7.3e7 A^(4/3) E⁵, E3 34 A² E⁷, E4 1.1e-5 A^(8/3) E⁹,
  M1 5.6e13 E³, M2 3.5e7 A^(2/3) E⁵, M3 16 A^(4/3) E⁷, M4 4.5e-6 A² E⁹.
- Measured transitions for the comparison (ENSDF via NNDC): ¹³⁷ᵐBa 661.657 keV M4, T½ 2.552 min, α 0.1124; ⁵⁷Fe 14.413 keV
  M1, T½ 98.3 ns, α 8.56; ¹⁵²Sm 121.78 keV E2 (2⁺ → 0⁺), T½ 1.403 ns, α 1.145."""
from __future__ import annotations

import math

import numpy as np
from scipy.special import loggamma

ALPHA = 1 / 137.035999084
ME_KEV = 510.99895
HBARC = 197.3269804                           # MeV fm
LAMBDA_C = HBARC / 0.51099895                 # ħ/mc in fm, 386.16
MP = 938.27208816                             # MeV
LN2 = math.log(2)


def radius(a: int) -> float:
    """Nuclear radius 1.2 A^(1/3) fm in units of ħ/mc."""
    return 1.2 * a ** (1 / 3) / LAMBDA_C


def fermi(z: int, w, a: int | None = None, minus: bool = True, relativistic: bool = True, p=None):
    """Fermi function F(Z, W): Z is the charge of the daughter nucleus; minus: β⁻ (attraction), else β⁺. Without
    relativistic, the non-relativistic point-charge form 2πη / (1 − e^(−2πη)). p may be given where W is too close to 1 for
    W² − 1 to keep its digits."""
    w = np.asarray(w, float)
    p = np.sqrt(np.maximum(w * w - 1, 1e-300)) if p is None else np.asarray(p, float)
    zz = z if minus else -z
    eta = ALPHA * zz * w / p
    if zz == 0:
        return np.ones_like(w)
    if not relativistic:
        x = 2 * np.pi * eta
        return x / -np.expm1(-x)
    g = math.sqrt(1 - (ALPHA * z) ** 2)
    r = radius(a if a else max(1, int(round(2.5 * abs(z)))))
    lg = loggamma(g + 1j * eta)
    log_f = math.log(2 * (1 + g)) + (2 * g - 2) * np.log(2 * p * r) + np.pi * eta + 2 * lg.real - 2 * float(loggamma(2 * g + 1).real)
    return np.exp(log_f)


def shape(w, w0, forbidden: str = "allowed"):
    """Shape factor: 1 for allowed, p² + q² for first-forbidden unique."""
    w = np.asarray(w, float)
    if forbidden == "allowed":
        return np.ones_like(w)
    p2 = np.maximum(w * w - 1, 0)
    return p2 + (w0 - w) ** 2


def spectrum(t_kev, q_kev: float, z: int, a: int, minus: bool = True, forbidden: str = "allowed", relativistic: bool = True):
    """dN/dT (per keV, normalised to one decay) of the electron (positron) kinetic energy T for end point Q (keV)."""
    t = np.asarray(t_kev, float)
    w0 = 1 + q_kev / ME_KEV
    w = 1 + t / ME_KEV
    p = np.sqrt(np.maximum(w * w - 1, 0))
    raw = np.where((t > 0) & (t < q_kev), fermi(z, np.maximum(w, 1 + 1e-12), a, minus, relativistic) * p * w * (w0 - w) ** 2 * shape(w, w0, forbidden), 0.0)
    return raw / (f_value(q_kev, z, a, minus, forbidden, relativistic) * ME_KEV)


def f_value(q_kev: float, z: int, a: int, minus: bool = True, forbidden: str = "allowed", relativistic: bool = True, n: int = 4001) -> float:
    """The statistical rate function f = ∫ F p W (W0 − W)² S dW from 1 to W0 (Simpson rule in p, which is smooth at W = 1)."""
    from scipy.integrate import simpson
    w0 = 1 + q_kev / ME_KEV
    p0 = math.sqrt(w0 * w0 - 1)
    p = np.linspace(p0 / n, p0, n)                            # the integrand vanishes like p at p = 0
    w = np.sqrt(1 + p * p)
    y = fermi(z, w, a, minus, relativistic, p) * p * w * (w0 - w) ** 2 * shape(w, w0, forbidden) * (p / w)     # dW = p/W dp
    return float(simpson(y, x=p))


def log_ft(q_kev: float, z: int, a: int, half_s: float, branch: float = 1.0, minus: bool = True, forbidden: str = "allowed") -> float:
    """log10 of f t for the partial half-life t = T½ / branch."""
    return math.log10(f_value(q_kev, z, a, minus, forbidden) * half_s / branch)


def kurie(t_kev, counts, z: int, a: int, minus: bool = True, forbidden: str = "allowed", q_guess: float | None = None):
    """Kurie function K(T) = sqrt(N / (F p W S)) for measured counts N(T); allowed spectra give a line that meets zero at Q.
    For a forbidden shape the shape factor needs an end point: q_guess (keV), else the highest T with counts."""
    t = np.asarray(t_kev, float)
    n = np.asarray(counts, float)
    w = 1 + t / ME_KEV
    p = np.sqrt(np.maximum(w * w - 1, 1e-300))
    w0 = 1 + (q_guess if q_guess else float(t[n > 0].max() if np.any(n > 0) else t.max())) / ME_KEV
    den = fermi(z, w, a, minus) * p * w * shape(w, w0, forbidden)
    return np.sqrt(np.maximum(n, 0) / den), den


def kurie_fit(t_kev, counts, z: int, a: int, minus: bool = True, lo: float | None = None, hi: float | None = None, forbidden: str = "allowed") -> dict:
    """The end point from a straight line through the Kurie plot between lo and hi (keV): weighted least squares with the
    Poisson error of each bin (σK = 1 / (2 sqrt(F p W S)) for N > 0); Q = −a/b and its error from the covariance.
    Bins without counts are left out. For a forbidden shape the fit is repeated with the found end point (twice)."""
    t = np.asarray(t_kev, float)
    n = np.asarray(counts, float)
    q = None
    for _ in range(3 if forbidden != "allowed" else 1):
        k, den = kurie(t, n, z, a, minus, forbidden, q)
        sel = (n > 0) & np.isfinite(k)
        if lo is not None:
            sel &= t >= lo
        if hi is not None:
            sel &= t <= hi
        if sel.sum() < 3:
            raise ValueError("kurie: fewer than three bins with counts in the range")
        x, y = t[sel], k[sel]
        s = 1 / (2 * np.sqrt(den[sel]))
        wt = 1 / s ** 2
        A = np.column_stack([np.ones_like(x), x])
        cov = np.linalg.inv(A.T @ (A * wt[:, None]))
        a0, b = cov @ (A.T @ (wt * y))
        q = -a0 / b
    dq_da, dq_db = -1 / b, a0 / b ** 2
    sq = math.sqrt(dq_da ** 2 * cov[0, 0] + dq_db ** 2 * cov[1, 1] + 2 * dq_da * dq_db * cov[0, 1])
    chi2 = float(np.sum(((y - a0 - b * x) / s) ** 2))
    return {"q": float(q), "sigma_q": sq, "a": float(a0), "b": float(b), "chi2": chi2, "dof": int(sel.sum() - 2), "x": x, "k": y, "sigma_k": s}


def measured_spectrum(q_kev: float, z: int, a: int, n_events: int, rng, minus: bool = True, forbidden: str = "allowed", fwhm_kev: float = 0.0,
                      bin_kev: float | None = None, threshold_kev: float = 0.0):
    """A histogram of n_events electron energies drawn from the spectrum, smeared with a Gaussian of the given FWHM (keV),
    below the threshold not counted. Returns (bin centres, counts)."""
    t = np.linspace(0, q_kev, 4001)
    pdf = spectrum(t, q_kev, z, a, minus, forbidden)
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (pdf[1:] + pdf[:-1]) * np.diff(t))])
    cdf /= cdf[-1]
    e = np.interp(rng.random(n_events), cdf, t)
    if fwhm_kev > 0:
        e = e + rng.normal(0, fwhm_kev / 2.3548, n_events)
    e = e[e >= threshold_kev]
    step = bin_kev or max(q_kev / 100, 0.1)
    edges = np.arange(0, q_kev * 1.15 + step, step)
    counts, _ = np.histogram(e, edges)
    return 0.5 * (edges[1:] + edges[:-1]), counts


def mean_energy(q_kev: float, z: int, a: int, minus: bool = True, forbidden: str = "allowed") -> float:
    t = np.linspace(0, q_kev, 4001)
    s = spectrum(t, q_kev, z, a, minus, forbidden)
    return float(np.sum(t * s) / np.sum(s))


# ---------------------------------------------------------------------------------------------------- gamma transitions
def double_factorial(n: int) -> int:
    return math.prod(range(n, 0, -2)) if n > 0 else 1


def weisskopf(kind: str, multipole: int, a: int, e_mev: float) -> float:
    """Weisskopf estimate λ (1/s) of an EL (kind "E") or ML ("M") transition of energy e_mev in a nucleus of mass number a."""
    L = int(multipole)
    if L < 1 or kind not in ("E", "M"):
        raise ValueError("multipole must be E or M with L >= 1")
    r = 1.2 * a ** (1 / 3)                                    # fm
    k = e_mev / HBARC                                         # 1/fm
    c = 2.99792458e23                                         # fm/s
    lam = 2 * (L + 1) / (L * double_factorial(2 * L + 1) ** 2) * ALPHA * c * k ** (2 * L + 1) * (3 / (L + 3)) ** 2 * r ** (2 * L)
    if kind == "M":                                           # (3/(L+2))² R^(2L−2) · 10 (ħ/m_p c)² in place of (3/(L+3))² R^(2L)
        lam *= 10 * (HBARC / (MP * r)) ** 2 * ((L + 3) / (L + 2)) ** 2
    return lam


KRANE = {("E", 1): (1.0e14, 2 / 3), ("E", 2): (7.3e7, 4 / 3), ("E", 3): (34.0, 2.0), ("E", 4): (1.1e-5, 8 / 3),
         ("M", 1): (5.6e13, 0.0), ("M", 2): (3.5e7, 2 / 3), ("M", 3): (16.0, 4 / 3), ("M", 4): (4.5e-6, 2.0)}


def weisskopf_krane(kind: str, multipole: int, a: int, e_mev: float) -> float:
    """The rounded numbers of Krane eq. 10.13, for comparison."""
    c, pw = KRANE[(kind, multipole)]
    return c * a ** pw * e_mev ** (2 * multipole + 1)


# measured transitions: name, A, E (MeV), kind, L, T½ of the level (s), total conversion coefficient α, branch of this γ
MEASURED = (("Ba-137m", 137, 0.661657, "M", 4, 2.552 * 60, 0.1124, 1.0),
            ("Fe-57", 57, 0.014413, "M", 1, 98.3e-9, 8.56, 1.0),
            ("Sm-152", 152, 0.12178, "E", 2, 1.403e-9, 1.145, 1.0))


def gamma_partial_half(half_s: float, alpha: float, branch: float = 1.0) -> float:
    """Partial half-life of the γ ray alone: the level decays by γ and by conversion electrons (α = e/γ)."""
    return half_s * (1 + alpha) / branch


def hindrance(a: int, e_mev: float, kind: str, L: int, half_s: float, alpha: float, branch: float = 1.0) -> float:
    """Measured partial γ half-life over the Weisskopf half-life: > 1 slower (hindered), < 1 faster (collective)."""
    return gamma_partial_half(half_s, alpha, branch) / (LN2 / weisskopf(kind, L, a, e_mev))


def read_spectrum(path, limit: int = 20000):
    """A measured spectrum from a text or CSV file: energy (keV) and counts on each line, separated by a tab, semicolon,
    comma or spaces (decimal comma or point); a first line without numbers is a header. Returns (energy, counts) arrays
    sorted by energy. Raises ValueError with what is wrong."""
    from lab_common.measure import MeasureError, number
    from pathlib import Path
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    e, c = [], []
    for i, line in enumerate(text.splitlines()):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "\t" in line:
            parts = line.split("\t")
        elif ";" in line:
            parts = line.split(";")
        elif "," in line and ("." in line or len(line.split()) == 1):
            parts = line.split(",")
        else:
            parts = line.split()
        parts = [p.strip() for p in parts if p.strip()]
        try:
            x, y = number(parts[0]), number(parts[1])
            if x is None or y is None:
                raise MeasureError("m_bad_line")
        except (MeasureError, IndexError):
            if not e and not any(ch.isdigit() for ch in line):
                continue
            raise ValueError(f"line {i + 1}: {line[:40]}") from None
        if y < 0:
            raise ValueError(f"line {i + 1}: negative counts")
        e.append(x)
        c.append(y)
        if len(e) > limit:
            raise ValueError(f"more than {limit} lines")
    if len(e) < 5:
        raise ValueError("fewer than 5 lines with two numbers")
    order = np.argsort(e)
    return np.asarray(e, float)[order], np.asarray(c, float)[order]


UNITS = {"fs": 1e-15, "ps": 1e-12, "ns": 1e-9, "us": 1e-6, "µs": 1e-6, "μs": 1e-6, "ms": 1e-3, "s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0,
         "y": 365.25 * 86400.0}


def parse_half(text: str) -> float | None:
    """'2.552 min', '98,3 ns', '1.403e-9' (seconds) → seconds; None when it is not understood or not positive."""
    s = str(text).strip().replace(",", ".")
    if not s:
        return None
    parts = s.split()
    try:
        v = float(parts[0])
    except ValueError:
        for u in sorted(UNITS, key=len, reverse=True):
            if s.endswith(u):
                try:
                    v, parts = float(s[: -len(u)]), [s[: -len(u)], u]
                    break
                except ValueError:
                    return None
        else:
            return None
    unit = parts[1] if len(parts) > 1 else "s"
    if unit not in UNITS or not (v > 0 and math.isfinite(v)):
        return None
    return v * UNITS[unit]
