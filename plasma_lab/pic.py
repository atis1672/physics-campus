"""One-dimensional electrostatic particle-in-cell code (Birdsall and Langdon, *Plasma Physics via Computer Simulation*, ch. 2–5),
in units where the electron plasma frequency ω_p, ε₀ and the electron charge-to-mass ratio are 1 and the mean electron density is 1;
the ions are a fixed uniform background. Cloud-in-cell weighting, Poisson's equation by FFT, leapfrog in time.

Two-stream instability: two cold electron beams of equal density at ±v₀. Linear theory: 1 = ½[(ω − kv₀)⁻² + (ω + kv₀)⁻²], so
ω² = [(2κ² + 1) − √(8κ² + 1)]/2 with κ = kv₀/ω_p; unstable for κ < 1 with growth rate γ = √{[√(8κ² + 1) − 2κ² − 1]/2},
largest γ = 1/(2√2) at κ = √(3/8)."""
from __future__ import annotations

import math

import numpy as np


def growth_exact(kappa):
    """Linear growth rate of the symmetric two-stream instability (units of ω_p) for κ = kv₀/ω_p; zero when stable."""
    k2 = np.asarray(kappa, float) ** 2
    g2 = (np.sqrt(8 * k2 + 1) - 2 * k2 - 1) / 2
    return np.sqrt(np.clip(g2, 0, None))


def growth_roots(kappa):
    """The same growth rate from the roots of the quartic (ω² − κ²)² − ω² − κ² = 0 solved by NumPy: an independent route."""
    k = float(kappa)
    r = np.roots([1, 0, -(2 * k * k + 1), 0, k ** 4 - k * k])
    return float(max(0.0, np.max(r.imag)))


def two_stream(kappa, per_beam=20000, cells=64, t_end=50.0, dt=0.05, amp=1e-5, snapshots=60, vth=0.0, stopped=None):
    """Run the instability in a box one wavelength 2π/k long with v₀ = 1. Returns the history of the first Fourier mode of E,
    the energies, and phase-space snapshots. Quiet start: positions on a regular lattice, both beams displaced by
    amp·L/(2π)·sin(kx) so that only the first mode starts. vth adds a deterministic thermal spread (inverse error function of the
    lattice), 0 for cold beams."""
    from scipy.special import erfinv
    v0 = 1.0
    k = kappa / v0
    L = 2 * math.pi / k
    n = per_beam
    x0 = (np.arange(n) + 0.5) * L / n
    x = np.concatenate([x0, x0])
    x = (x + amp * L / (2 * math.pi) * np.sin(k * x)) % L
    v = np.concatenate([np.full(n, v0), np.full(n, -v0)])
    if vth > 0:
        u = (np.arange(n) + 0.5) / n
        spread = vth * math.sqrt(2) * erfinv(2 * u - 1)
        rng = np.random.default_rng(0)                            # only to shuffle the lattice of speeds against positions
        v += np.concatenate([rng.permutation(spread), rng.permutation(spread)])
    N = 2 * n
    weight = L / N                                                # each particle carries density·L/N so that ⟨n⟩ = 1
    dx = L / cells
    kg = 2 * math.pi * np.fft.rfftfreq(cells, d=dx)
    steps = int(round(t_end / dt))
    every = max(1, steps // snapshots)

    def field(x):
        g = x / dx
        i = np.floor(g).astype(int) % cells
        f = g - np.floor(g)
        rho_e = np.bincount(i, weights=(1 - f), minlength=cells) + np.bincount((i + 1) % cells, weights=f, minlength=cells)
        ne = rho_e * weight / dx
        rho = 1.0 - ne                                            # ions minus electrons (charge −1)
        rk = np.fft.rfft(rho)
        Ek = np.zeros_like(rk)
        Ek[1:] = -1j * rk[1:] / kg[1:]                            # ∇·E = ρ  →  ik E_k = ρ_k
        E = np.fft.irfft(Ek, n=cells)
        Ep = E[i] * (1 - f) + E[(i + 1) % cells] * f
        return Ep, E, Ek, ne
    Ep, E, Ek, ne = field(x)
    v = v - 0.5 * dt * (-Ep)                                      # v(−dt/2): dv/dt = −E
    t_hist, e1, ke, fe, snaps = [], [], [], [], []
    for s in range(steps + 1):
        if stopped is not None and s % 50 == 0 and stopped():
            return None
        Ep, E, Ek, ne = field(x)
        vn = v + dt * (-Ep)
        t = s * dt
        t_hist.append(t)
        e1.append(2 * abs(Ek[1]) / cells)                         # amplitude of the first mode
        ke.append(0.5 * weight * float(np.sum(v * vn)))           # kinetic energy at integer time from the two half steps
        fe.append(0.5 * float(np.sum(E * E)) * dx)
        if s % every == 0:
            snaps.append((t, x.copy(), 0.5 * (v + vn), ne.copy()))
        v = vn
        x = (x + v * dt) % L
    return {"t": np.array(t_hist), "e1": np.array(e1), "ke": np.array(ke), "fe": np.array(fe), "snaps": snaps, "L": L,
            "k": k, "gamma_exact": float(growth_exact(kappa)), "dt": dt, "cells": cells, "per_beam": n}


def fit_growth(t, a, lo=10.0, hi=0.05):
    """Growth rate from a straight-line fit of ln a(t) where a is between lo·a(0) and hi·max(a): the linear stage, after the
    damped and oscillating modes of the start have faded and before saturation. Returns γ, the fitted window and the line."""
    a = np.asarray(a, float)
    over = np.where(a > hi * a.max())[0]
    if not len(over):
        return float("nan"), (float("nan"), float("nan")), None
    end = int(over[0])                                            # the first time the mode is near saturation
    low = np.where(a[:end] < lo * a[0])[0]
    start = int(low[-1]) + 1 if len(low) else 0                   # the last time before that it was still small
    sel = np.arange(start, end)
    if len(sel) < 5:
        return float("nan"), (float("nan"), float("nan")), None
    tt, yy = t[sel], np.log(a[sel])
    g, c = np.polyfit(tt, yy, 1)
    return float(g), (float(tt[0]), float(tt[-1])), (tt, np.exp(c + g * tt))
