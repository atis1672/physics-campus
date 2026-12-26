"""Collective effects in a plasma, SI units.

Debye shielding: a plate at potential φ₀ in a plasma whose electrons and singly charged ions both follow Boltzmann at temperature
T. ψ = eφ/kT obeys ψ'' = sinh ψ / λ_D² with λ_D² = ε₀kT/(2n₀e²); solved here by finite differences and Newton's method, against
the exact Gouy–Chapman solution tanh(ψ/4) = tanh(ψ₀/4)e^(−x/λ_D), the linear (Debye–Hückel) law ψ₀e^(−x/λ_D) and the Grahame
equation for the shielding charge, σ = √(8ε₀n₀kT) sinh(ψ₀/2).

Cold magnetised plasma, electrons only (ions too heavy to follow at these frequencies): the dielectric tensor of Stix, the
refractive indices n² of the two waves at angle θ to B from the generalised eigenproblem ε·E = n²(I − k̂k̂)·E, against the
Appleton–Hartree formula; cutoffs ω_R, ω_L, ω_p and resonances ω_c, ω_UH."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K
from scipy.linalg import eig, solve_banded


def debye_length(n0: float, T_ev: float, species: int = 2) -> float:
    """λ_D (m) for n₀ (m⁻³) and kT (eV); species = 2 when electrons and ions both shield (the plate problem here), 1 for
    electrons alone (the usual λ_De)."""
    return math.sqrt(K.epsilon_0 * T_ev / (species * n0 * K.e))


def plasma_parameter(n0: float, T_ev: float) -> float:
    """Number of electrons in a Debye sphere (4/3)πλ_De³n₀."""
    return 4 / 3 * math.pi * debye_length(n0, T_ev, 1) ** 3 * n0


def plasma_frequency(n0: float) -> float:
    """ω_p of the electrons (rad/s)."""
    return math.sqrt(n0 * K.e ** 2 / (K.epsilon_0 * K.m_e))


def gouy_chapman(x_over_l, psi0):
    """Exact ψ(x) of ψ'' = sinh ψ with ψ(0) = ψ₀, ψ(∞) = 0 (x in units of λ_D)."""
    return 4 * np.arctanh(np.tanh(psi0 / 4) * np.exp(-np.asarray(x_over_l, float)))


def grahame(psi0: float) -> float:
    """Shielding charge per area in units of √(8ε₀n₀kT)·... : the dimensionless σ/(ε₀kT/(eλ_D)) = 2 sinh(ψ₀/2)."""
    return 2 * math.sinh(psi0 / 2)


def solve_pb(psi0: float, length: float = 20.0, n: int = 2000, stretch: float = 6.0, tol: float = 1e-12):
    """ψ'' = sinh ψ on [0, length] (units of λ_D), ψ(0) = ψ₀, ψ(length) = 0, by second-order finite differences on a grid that
    is fine at the plate (x = length·(e^(sξ) − 1)/(e^s − 1), ξ uniform), where a large ψ₀ falls over a fraction of λ_D; Newton's
    method on the tridiagonal system, starting from the linear solution. Returns x, ψ and the number of Newton steps."""
    xi = np.linspace(0.0, 1.0, n + 1)
    x = length * np.expm1(stretch * xi) / math.expm1(stretch)
    hm, hp = np.diff(x)[:-1], np.diff(x)[1:]                      # spacing to the left and to the right of each inner point
    cl, cr = 2 / (hm * (hm + hp)), 2 / (hp * (hm + hp))
    psi = psi0 * np.exp(-x) * (1 - x / length)
    for it in range(1, 200):
        inner = psi[1:-1]
        F = cl * psi[:-2] - (cl + cr) * inner + cr * psi[2:] - np.sinh(inner)
        ab = np.zeros((3, n - 1))
        ab[0, 1:] = cr[:-1]
        ab[2, :-1] = cl[1:]
        ab[1] = -(cl + cr) - np.cosh(inner)
        d = np.clip(solve_banded((1, 1), ab, -F), -2.0, 2.0)     # damped where the linear start is far off (large ψ₀)
        psi[1:-1] += d
        if np.max(np.abs(d)) < tol * max(1.0, abs(psi0)):
            return x, psi, it
    raise ValueError("Newton did not converge")


def shielding_charge(x, psi):
    """σ in units of ε₀kT/(eλ_D), the charge of the cloud per area: ρ/(en₀) = e^(−ψ) − e^ψ = −2 sinh ψ and λ_D² = ε₀kT/(2n₀e²) make
    the cloud's charge −∫ sinh ψ dx in these units (trapezoid); the plate carries +σ and Gauss's law gives σ = −ψ'(0)."""
    return float(np.trapezoid(np.sinh(psi), x))


# ------------------------------------------------------------------------------------------------ cold plasma

def stix(w, wp, wc):
    """S, D, P, R, L of the cold electron plasma (ions at rest) at angular frequency w; wc = eB/mₑ > 0."""
    w = np.asarray(w, float)
    X, Y = (wp / w) ** 2, wc / w
    R = 1 - X / (1 - Y)
    L = 1 - X / (1 + Y)
    P = 1 - X
    return (R + L) / 2, (R - L) / 2, P, R, L


def n2_eigen(w, wp, wc, theta_deg):
    """Both n² at frequency w from the generalised eigenproblem ε·E = n²(I − k̂k̂)·E (k̂ in the x–z plane at θ to B ∥ z). One of
    the three eigenvalues is infinite (the longitudinal direction); the other two, sorted, are returned with their fields E."""
    S, D, P, _R, _L = stix(w, wp, wc)
    eps = np.array([[S, -1j * D, 0], [1j * D, S, 0], [0, 0, P]], complex)
    th = math.radians(theta_deg)
    k = np.array([math.sin(th), 0.0, math.cos(th)])
    Mt = np.eye(3) - np.outer(k, k)
    vals, vecs = eig(eps, Mt)
    good = [(complex(v).real, vecs[:, i]) for i, v in enumerate(vals) if np.isfinite(v) and abs(v) < 1e12]
    good.sort(key=lambda p: p[0])
    return good


def appleton_hartree(w, wp, wc, theta_deg):
    """n² of the two waves from the Appleton–Hartree formula (cold electrons, no collisions); returns (minus sign, plus sign)."""
    w = np.asarray(w, float)
    X, Y = (wp / w) ** 2, wc / w
    th = math.radians(theta_deg)
    st2, ct2 = math.sin(th) ** 2, math.cos(th) ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        a = Y * Y * st2 / (2 * (1 - X))
        root = np.sqrt(a * a + Y * Y * ct2)
        n_plus = 1 - X / (1 - a + root)
        n_minus = 1 - X / (1 - a - root)
    return n_minus, n_plus


def cutoffs(wp, wc):
    """ω_L, ω_p, ω_R (cutoffs), ω_c, ω_UH (resonances at θ = 0 and 90°), rad/s."""
    root = math.sqrt(wc * wc + 4 * wp * wp)
    return {"wL": (root - wc) / 2, "wp": wp, "wR": (root + wc) / 2, "wc": wc, "wUH": math.sqrt(wp * wp + wc * wc)}


def booker(w, wp, wc, theta_deg):
    """The two n² as the roots of the Booker quadratic A n⁴ − B n² + C = 0 (a third, independent route)."""
    S, D, P, R, L = stix(w, wp, wc)
    th = math.radians(theta_deg)
    s2, c2 = math.sin(th) ** 2, math.cos(th) ** 2
    A = S * s2 + P * c2
    B = R * L * s2 + P * S * (1 + c2)
    C = P * R * L
    return sorted(np.roots([A, -B, C]).real) if abs(A) > 1e-14 else [C / B]
