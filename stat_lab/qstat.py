"""Quantum distributions: the ideal Fermi, Bose and classical gases, Bose–Einstein condensation of a finite number of atoms
in a harmonic trap, and black-body radiation.

Ideal gas in a box (3D, spin degeneracy g, density n). With η = μ/kT and the complete Fermi–Dirac and Bose–Einstein
integrals f_s(η) = −Li_s(−e^η), g_s(η) = Li_s(e^η) (here computed as 1/Γ(s) ∫ x^(s−1)/(e^(x−η) ± 1) dx):
- fermions, temperature in units of T_F (E_F = ħ²(6π²n/g)^(2/3)/2m): f_{3/2}(η) = (4/(3√π)) (T_F/T)^(3/2);
  E/NkT = (3/2) f_{5/2}/f_{3/2}, P/nkT = f_{5/2}/f_{3/2}, C/Nk = (15/4) f_{5/2}/f_{3/2} − (9/4) f_{3/2}/f_{1/2};
- bosons, temperature in units of T_c (nλ³ = ζ(3/2) at T_c): g_{3/2}(η) = ζ(3/2) (T_c/T)^(3/2) above T_c; below, η = 0 and
  N₀/N = 1 − (T/T_c)^(3/2), E/NkT = (3/2) ζ(5/2)/ζ(3/2) (T/T_c)^(3/2), C/Nk = (15/4) ζ(5/2)/ζ(3/2) (T/T_c)^(3/2), which is
  1.9257 at T_c; above, the same formulas as for fermions with g in place of f (K. Huang, Statistical Mechanics, 2nd ed.
  (1987), ch. 8 and 12; R.K. Pathria, P.D. Beale, Statistical Mechanics, 3rd ed. (2011), ch. 7 and 8);
- the classical gas at the same density: η = ln((4/(3√π)) (T_F/T)^(3/2)), E/NkT = C/Nk = 3/2, P/nkT = 1;
- Sommerfeld: μ/E_F = 1 − (π²/12) t² − (π⁴/80) t⁴, C/Nk = (π²/2) t for t = T/T_F ≪ 1.

Harmonic trap (isotropic, ħω = 1, energies n = 0, 1, 2 … from the ground state, degeneracy (n+1)(n+2)/2):
- exact canonical partition function of N bosons by the recursion Z_N = (1/N) Σ_k Z₁(kβ) Z_{N−k}, Z₁(β) = (1 − e^(−β))^(−3)
  (P. Borrmann, G. Franke, J. Chem. Phys. 98, 2484 (1993)), done with logarithms; ⟨N₀⟩ = Σ_k Z_{N−k}/Z_N;
- the grand canonical ensemble at the same mean N (fugacity solved numerically over the levels);
- the thermodynamic limit kT_c = ħω (N/ζ(3))^(1/3), N₀/N = 1 − (T/T_c)³, and its first finite-size correction
  N₀/N = 1 − t³ − (3ζ(2)/(2ζ(3)^(2/3))) t² N^(−1/3) (S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995);
  W. Ketterle, N.J. van Druten, Phys. Rev. A 54, 656 (1996)).

Black body: Planck's law in wavelength and frequency (CODATA constants from SciPy), the peaks x = hc/λkT = 5 + W(−5e^(−5))
and hν/kT = 3 + W(−3e^(−3)) (Lambert W), the Stefan–Boltzmann exitance σT⁴ with σ = 2π⁵k⁴/(15h³c²), and the photon number
density 2ζ(3)/π² (kT/ħc)³. The colour of the picture uses the analytic fits of the CIE 1931 colour matching functions of
C. Wyman, P.-P. Sloan, P. Shirley, J. Comput. Graph. Tech. 2, 1 (2013) (a picture, not a colorimetric calculation)."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gamma, lambertw, logsumexp, zeta

Z32, Z52, Z3, Z2 = float(zeta(1.5)), float(zeta(2.5)), float(zeta(3.0)), float(zeta(2.0))
Z4 = math.pi ** 4 / 90
C_TC = 15 / 4 * Z52 / Z32                       # heat capacity of the ideal Bose gas at T_c: 1.92567
FD_C = 4 / (3 * math.sqrt(math.pi))             # f_{3/2}(η) = FD_C t^(−3/2) for fermions with t = T/T_F
TRAP_SHIFT = 3 * Z2 / (2 * Z3 ** (2 / 3))           # finite-N shift of N₀/N in a trap (Grossmann–Holthaus)
SIGMA = 2 * math.pi ** 5 * K.k ** 4 / (15 * K.h ** 3 * K.c ** 2)
WIEN_X_LAMBDA = float((5 + lambertw(-5 * math.exp(-5))).real)    # 4.965114
WIEN_X_NU = float((3 + lambertw(-3 * math.exp(-3))).real)        # 2.821439
STATS = ("fd", "be", "mb")


# ------------------------------------------------------------------------------------------------- integrals
def fd_int(s: float, eta: float) -> float:
    """f_s(η) = 1/Γ(s) ∫₀^∞ x^(s−1)/(e^(x−η) + 1) dx (complete Fermi–Dirac integral, s > 0)."""
    if eta < -30:
        return math.exp(eta)                                         # the classical limit, to 1e−13
    top = max(eta, 0.0) + 60.0

    def f(x):
        a = x - eta
        return x ** (s - 1) / (math.exp(a) + 1) if a < 700 else 0.0
    pts = [eta] if 0 < eta < top else None
    if s < 1:                                                        # x^(−1/2) at 0: integrate in u = √x
        def g(u):
            if u > 0:
                return 2 * u * f(u * u)
            return 2.0 / (math.exp(-eta) + 1) if s == 0.5 else 0.0
        v = quad(g, 0, math.sqrt(top), points=[math.sqrt(eta)] if pts else None, limit=200, epsabs=0, epsrel=1e-12)[0]
    else:
        v = quad(f, 0, top, points=pts, limit=200, epsabs=0, epsrel=1e-12)[0]
    return v / gamma(s)


def be_int(s: float, eta: float) -> float:
    """g_s(η) = Li_s(e^η) for η ≤ 0 (Bose–Einstein integral); ζ(s) at η = 0 (∞ for s ≤ 1). For −η = α ≤ 2 Robinson's series
    g_s(e^(−α)) = Γ(1−s) α^(s−1) + Σ_k ζ(s−k) (−α)^k / k! (convergent for α < 2π; J.E. Robinson, Phys. Rev. 83, 678 (1951)),
    otherwise the power series Σ e^(kη)/k^s."""
    if eta > 0:
        raise ValueError("η must not be positive for bosons")
    if eta == 0:
        return float(zeta(s)) if s > 1 else math.inf
    a = -eta
    if a <= 2.0:
        if abs(s - round(s)) < 1e-12:                               # integer s: the k = s − 1 term becomes a logarithm
            m = int(round(s))
            if m < 2:
                return -math.log(-math.expm1(eta)) if m == 1 else math.inf
            k = np.array([j for j in range(40) if j != m - 1])
            fact = np.array([math.factorial(int(j)) for j in k], float)
            harm = sum(1.0 / j for j in range(1, m))
            return float(np.sum(zeta(m - k) * (-a) ** k / fact) + (-a) ** (m - 1) / math.factorial(m - 1) * (harm - math.log(a)))
        k = np.arange(0, 40)
        terms = zeta(s - k) * (-a) ** k / np.exp(np.cumsum(np.log(np.maximum(k, 1))))
        return float(gamma(1 - s) * a ** (s - 1) + terms.sum())
    k = np.arange(1, 200)
    return float(np.sum(np.exp(k * eta) / k ** s))


def occupancy(x, stat: str):
    """Mean number in a level with (ε − μ)/kT = x."""
    x = np.asarray(x, float)
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        if stat == "fd":
            return 1.0 / (np.exp(x) + 1.0)
        if stat == "be":
            return np.where(x > 0, 1.0 / np.expm1(np.where(x > 0, x, 1.0)), np.nan)
        return np.exp(-x)


# ------------------------------------------------------------------------------------------------- the gas in a box
def gas(stat: str, t: float) -> dict:
    """The ideal gas at temperature t (T/T_F for fermions and the classical gas, T/T_c for bosons): η = μ/kT, μ in the unit
    of temperature (μ/kT_F or μ/kT_c), E/NkT, E/N in that unit, P/nkT, C/Nk and, for bosons, N₀/N."""
    if t <= 0:
        raise ValueError("t must be positive")
    out = {"t": t, "n0": 0.0}
    if stat == "fd":
        rhs = FD_C * t ** -1.5
        hi = max(10.0, 2.0 / t)
        eta = brentq(lambda e: fd_int(1.5, e) - rhs, -60, hi, xtol=1e-14, rtol=1e-14, maxiter=200)
        f12, f32, f52 = fd_int(0.5, eta), fd_int(1.5, eta), fd_int(2.5, eta)
        e_kt = 1.5 * f52 / f32
        out.update(eta=eta, ekt=e_kt, p=f52 / f32, c=3.75 * f52 / f32 - 2.25 * f32 / f12)
    elif stat == "be":
        if t <= 1:
            out.update(eta=0.0, n0=1 - t ** 1.5, ekt=1.5 * Z52 / Z32 * t ** 1.5, p=Z52 / Z32 * t ** 1.5, c=C_TC * t ** 1.5)
        else:
            rhs = Z32 * t ** -1.5
            eta = brentq(lambda e: be_int(1.5, e) - rhs, -60, -1e-15, xtol=1e-15, rtol=1e-14, maxiter=200)
            g12, g32, g52 = be_int(0.5, eta), be_int(1.5, eta), be_int(2.5, eta)
            out.update(eta=eta, ekt=1.5 * g52 / g32, p=g52 / g32, c=3.75 * g52 / g32 - 2.25 * g32 / g12)
    else:
        out.update(eta=math.log(FD_C * t ** -1.5), ekt=1.5, p=1.0, c=1.5)
    out["mu"] = out["eta"] * t
    out["e"] = out["ekt"] * t
    return out


TC_OVER_TF = 4 * math.pi / (6 * math.pi ** 2 * Z32) ** (2 / 3)     # T_c/T_F of spinless bosons and fermions at one density


def gas_tf(stat: str, t: float) -> dict:
    """The same gas with every gas at one density and the temperature t = T/T_F of spinless fermions at that density, so the
    three statistics can be compared directly: μ and E/N in units of kT_F (bosons condense at T_c = 0.436 T_F)."""
    if stat != "be":
        return gas(stat, t)
    out = gas("be", t / TC_OVER_TF)
    out["t"] = t
    out["mu"] = out["eta"] * t
    out["e"] = out["ekt"] * t
    return out


def sommerfeld_mu(t):
    t = np.asarray(t, float)
    return 1 - math.pi ** 2 / 12 * t ** 2 - math.pi ** 4 / 80 * t ** 4


def sommerfeld_c(t):
    return math.pi ** 2 / 2 * np.asarray(t, float)


# ------------------------------------------------------------------------------------------------- the trap
def trap_tc(n: int) -> float:
    """kT_c/ħω = (N/ζ(3))^(1/3) of the thermodynamic limit."""
    return (n / Z3) ** (1 / 3)


def ln_z(n: int, beta: float) -> np.ndarray:
    """ln Z_k(β) for k = 0 … n bosons in the isotropic trap (ħω = 1, ground state at 0), by the recursion."""
    if n < 1 or n > 20000 or beta <= 0:
        raise ValueError("1 ≤ N ≤ 20000 and β > 0")
    lz = np.zeros(n + 1)
    lz1 = -3 * np.log1p(-np.exp(-np.arange(1, n + 1) * beta))         # ln Z₁(kβ)
    for m in range(1, n + 1):
        lz[m] = logsumexp(lz1[:m] + lz[m - 1::-1]) - math.log(m)
    return lz


def trap_canonical(n: int, t: float, db: float = 2e-4) -> dict:
    """N bosons in the trap at T = t·T_c (canonical, exact): N₀/N, E/(N ħω) and C/Nk (C = β² ∂² ln Z/∂β², by central
    differences of ln Z_N with a relative step db)."""
    beta = 1.0 / (t * trap_tc(n))
    lz = ln_z(n, beta)
    n0 = math.exp(logsumexp(lz[:n] - lz[n]))
    h = db * beta
    lp, lm = ln_z(n, beta + h)[n], ln_z(n, beta - h)[n]
    energy = -(lp - lm) / (2 * h)
    c = beta ** 2 * (lp - 2 * lz[n] + lm) / h ** 2
    return {"n0": n0 / n, "e": energy / n, "c": c / n}


def trap_grand(n: int, t: float, levels: int | None = None) -> dict:
    """The grand canonical ensemble with mean particle number N at T = t·T_c: N₀/N and C/Nk at fixed N (numerically)."""
    kt = t * trap_tc(n)
    levels = levels or int(60 * kt + 200)
    e = np.arange(levels, dtype=float)
    g = (e + 1) * (e + 2) / 2

    def number(a, temp):                                            # a = −μ/kT > 0
        return float(np.sum(g / np.expm1(e / temp + a)))

    def solve(temp):
        lo, hi = 1e-14, 50.0
        if number(lo, temp) < n:
            raise ValueError("too few levels")
        return brentq(lambda a: number(a, temp) - n, lo, hi, xtol=1e-16, rtol=1e-15, maxiter=300)

    def energy(temp):
        a = solve(temp)
        return float(np.sum(g * e / np.expm1(e / temp + a))), a
    a = solve(kt)
    n0 = 1.0 / math.expm1(a)
    h = 1e-4 * kt
    ep, _ = energy(kt + h)
    em, _ = energy(kt - h)
    return {"n0": n0 / n, "c": (ep - em) / (2 * h) / n, "mu": -a * kt}


def trap_limit(t, n=None):
    """N₀/N in the thermodynamic limit, and with the first finite-size correction when n is given."""
    t = np.asarray(t, float)
    out = np.where(t < 1, 1 - t ** 3, 0.0)
    if n is not None:
        out = np.where(t < 1, np.maximum(out - TRAP_SHIFT * t ** 2 * n ** (-1 / 3), 0.0), 0.0)
    return out


def trap_limit_c(t):
    """C/Nk of the ideal Bose gas in an isotropic harmonic trap in the thermodynamic limit: 12ζ(4)/ζ(3) t³ below T_c,
    12 g₄/g₃ − 9 g₃/g₂ above it with g₃(z) = ζ(3)/t³ (jump of 9ζ(3)/ζ(2) at T_c)."""
    out = []
    for x in np.atleast_1d(np.asarray(t, float)):
        if x <= 1:
            out.append(12 * Z4 / Z3 * x ** 3)
            continue
        eta = brentq(lambda e: be_int(3.0, e) - Z3 / x ** 3, -60, -1e-15, xtol=1e-15, rtol=1e-14, maxiter=200)
        g2, g3, g4 = be_int(2.0, eta), be_int(3.0, eta), be_int(4.0, eta)
        out.append(12 * g4 / g3 - 9 * g3 / g2)
    return np.array(out) if np.ndim(t) else float(out[0])


# ------------------------------------------------------------------------------------------------- black body
def planck_lambda(lam, temp):
    """Spectral radiance B_λ in W sr⁻¹ m⁻³ (λ in m)."""
    lam = np.asarray(lam, float)
    with np.errstate(over="ignore"):
        return 2 * K.h * K.c ** 2 / lam ** 5 / np.expm1(K.h * K.c / (lam * K.k * temp))


def planck_nu(nu, temp):
    """Spectral radiance B_ν in W sr⁻¹ m⁻² Hz⁻¹."""
    nu = np.asarray(nu, float)
    with np.errstate(over="ignore"):
        return 2 * K.h * nu ** 3 / K.c ** 2 / np.expm1(K.h * nu / (K.k * temp))


def exitance_numeric(temp: float) -> float:
    """π ∫ B_λ dλ, integrated numerically in x = hc/λkT (W m⁻²)."""
    pref = 2 * math.pi * (K.k * temp) ** 4 / (K.h ** 3 * K.c ** 2)
    v = quad(lambda x: x ** 3 / math.expm1(x) if x > 0 else 0.0, 0, 200, limit=200, epsabs=0, epsrel=1e-13)[0]
    return pref * v


def peak_lambda(temp: float) -> float:
    return K.h * K.c / (WIEN_X_LAMBDA * K.k * temp)


def peak_nu(temp: float) -> float:
    return WIEN_X_NU * K.k * temp / K.h


def photon_density(temp: float) -> float:
    """Photons per m³: 2ζ(3)/π² (kT/ħc)³."""
    return 2 * Z3 / math.pi ** 2 * (K.k * temp / (K.hbar * K.c)) ** 3


def _g(x, mu, s1, s2):
    return np.exp(-0.5 * ((x - mu) / np.where(x < mu, s1, s2)) ** 2)


def cie_xyz(lam_nm):
    """The CIE 1931 colour matching functions from the multi-lobe fit of Wyman, Sloan and Shirley (2013)."""
    x = np.asarray(lam_nm, float)
    xb = 1.056 * _g(x, 599.8, 37.9, 31.0) + 0.362 * _g(x, 442.0, 16.0, 26.7) - 0.065 * _g(x, 501.1, 20.4, 26.2)
    yb = 0.821 * _g(x, 568.8, 46.9, 40.5) + 0.286 * _g(x, 530.9, 16.3, 31.1)
    zb = 1.217 * _g(x, 437.0, 11.8, 36.0) + 0.681 * _g(x, 459.0, 26.0, 13.8)
    return xb, yb, zb


def colour(temp: float):
    """An sRGB colour (0–255) for a black body at temp, its brightness normalised (a picture only)."""
    lam = np.linspace(380, 780, 401)
    b = planck_lambda(lam * 1e-9, temp)
    xb, yb, zb = cie_xyz(lam)
    X, Y, Z = (float(np.trapezoid(b * f, lam)) if hasattr(np, "trapezoid") else float(np.trapz(b * f, lam)) for f in (xb, yb, zb))
    s = X + Y + Z
    x, y = X / s, Y / s
    Xn, Zn = x / y, (1 - x - y) / y                                  # Y = 1
    m = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    rgb = m @ np.array([Xn, 1.0, Zn])
    rgb = np.clip(rgb, 0, None)
    rgb = rgb / max(float(rgb.max()), 1e-12)
    rgb = np.where(rgb <= 0.0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - 0.055)
    return tuple(int(round(255 * float(v))) for v in np.clip(rgb, 0, 1))
