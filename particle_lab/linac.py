"""An electron linac of superconducting TESLA-type cavities: acceleration in a nine-cell standing-wave cavity with the phase
slip of slow electrons (tracked through the field), a magnetic chicane that compresses the bunch (exact geometry of four
rectangular dipoles), and the tuning range of an infrared free-electron laser (undulator resonance).

The TARLA preset (Ankara) uses only published figures, each with its source (TARLA below).
"""
from __future__ import annotations

import math

import numpy as np

C = 299792458.0
ME = 0.51099895                       # electron rest energy, MeV (CODATA 2018)

# TESLA nine-cell cavity: B. Aune et al., Phys. Rev. ST Accel. Beams 3, 092001 (2000), table 2: standing wave, TM010 π mode,
# 1300 MHz, active length 1.038 m, 9 cells, R/Q = 518 Ω, E_peak/E_acc = 2.0.
F_RF = 1.3e9
CELLS = 9
CELL = C / (2 * F_RF)                # cell length λ/2 = 0.11531 m; 9 cells = 1.0378 m
ACTIVE = CELLS * CELL
R_OVER_Q = 518.0

# Published figures of TARLA, each with where it is stated.
TARLA = {
    "energy_mev": ((15.0, 40.0), "tarla-fel.org/elektron-hizlandiricisi; Aksoy et al., IPAC2019, TUPMP048"),
    "gun_kev": (250.0, "thermionic DC gun, about 250 keV: tarla-fel.org; 250 kV: IPAC2019"),
    "cryomodules": (2, "two cryomodules with two nine-cell TESLA cavities each: IPAC2019"),
    "cavities": (4, "2 × 2 TESLA cavities: IPAC2019"),
    "gradient": (10.0, "maximum 10 MV/m in CW: IPAC2019"),
    "frequency_mhz": (1300.0, "1300 MHz at 1.8 K: IPAC2019"),
    "current_ma": ((1.0, 1.5), "maximum average current 1 mA (tarla-fel.org), 1.5 mA (IPAC2019)"),
    "bunch_pc": ((77.0, 120.0), "maximum bunch charge 77 pC (tarla-fel.org), 120 pC (IPAC2019)"),
    "rep_khz": (((26.0, 13000.0), (1.0, 104000.0)), "bunch repetition 26–13000 kHz (tarla-fel.org), 0.001–104 MHz (IPAC2019)"),
    "bunch_ps": ((0.4, 6.0), "bunch length 0.4–6 ps: tarla-fel.org, IPAC2019"),
    "spread_kev": (100.0, "rms energy spread below 100 keV: tarla-fel.org"),
    "emittance": ((15.0, 12.0, 85.0), "below 15 (x) and 12 (y) mm mrad, 85 keV ps longitudinal: tarla-fel.org, IPAC2019"),
    "fel_um": ((5.0, 350.0), "infrared FEL 5–350 µm: tarla-fel.org/demet-hatlari"),
}
# The two undulators of the TARLA FEL: H. Tugay, S. Özkorucuklu, SDU Journal of Science (E-Journal) 9, 95 (2014):
# U25: period 2.5 cm, 60 periods, K 0.061–0.653; U90: period 9 cm, 40 periods, K 0.554–3.048 (read here as the peak
# deflection parameter: with it, 15–40 MeV give 2.0–276 µm, the paper's design range being 2.5–250 µm).
UNDULATORS = {"U25": (25.0, 60, (0.061, 0.653)), "U90": (90.0, 40, (0.554, 3.048))}


def gamma_of(w_mev):
    return 1.0 + np.asarray(w_mev, float) / ME


def beta_of(w_mev):
    g = gamma_of(w_mev)
    return np.sqrt(1.0 - 1.0 / (g * g))


# ------------------------------------------------------------------------------------------ RF acceleration
def field(z, t, e0, phase):
    """E_z (MV/m) of the π mode at z in one cavity (0 ≤ z ≤ ACTIVE, z = 0 at the entrance iris) at time t:
    E0 sin(πz/d) sin(ωt + phase). The field is zero at every iris and changes sign there, and is largest at the cell centres;
    one pure space harmonic, nothing in the beam pipes beyond the end cells. An electron with β = 1 entering at t = 0 sees
    E0 sin²(πz/d) at phase 0: the crest of a fast electron is phase 0."""
    return e0 * np.sin(math.pi * z / CELL) * np.sin(2 * math.pi * F_RF * t + phase)


def through_cavity(w0, t0, e_acc, phase, steps_per_cell=40, lowest=False):
    """Tracks electrons of kinetic energy w0 (MeV, array) entering at times t0 (s) through one cavity with gradient e_acc
    (MV/m): RK4 in z of dW/dz = E_z(z, t) (charge −e is folded into the sign of the phase) and dt/dz = 1/(βc). For β = 1
    the gain is e_acc·L·cos(phase + ωt0), since ∫E0 sin(kz) sin(kz + φ) dz = E0·L·cos φ / 2; so E0 = 2 e_acc. With lowest=True it also returns the lowest kinetic energy of each
    electron on the way: one that comes near 0 was stopped (and would be turned back) and is not followed properly."""
    w = np.array(w0, float, copy=True)
    t = np.array(t0, float, copy=True)
    e0 = 2.0 * e_acc
    n = CELLS * steps_per_cell
    h = ACTIVE / n

    def deriv(z, w_, t_):
        return field(z, t_, e0, phase), 1.0 / (beta_of(np.maximum(w_, 1e-9)) * C)

    z = 0.0
    low = w.copy()
    for _ in range(n):
        k1w, k1t = deriv(z, w, t)
        k2w, k2t = deriv(z + h / 2, w + h / 2 * k1w, t + h / 2 * k1t)
        k3w, k3t = deriv(z + h / 2, w + h / 2 * k2w, t + h / 2 * k2t)
        k4w, k4t = deriv(z + h, w + h * k3w, t + h * k3t)
        w = w + h / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
        t = t + h / 6 * (k1t + 2 * k2t + 2 * k3t + k4t)
        z += h
        if lowest:
            low = np.minimum(low, w)
    return (w, t, low) if lowest else (w, t)


STOPPED = 0.02                               # MeV: below 20 keV an electron is nearly turned back; this model does not follow it and counts it as stopped (lost)


def crest_phase(w0, e_acc, steps_per_cell=40):
    """The phase at which an electron of kinetic energy w0 entering at t = 0 gains the most in one cavity: a scan of 72 phases,
    a finer scan of 41 around the best, and a parabola through the top three. For a slow electron it differs from 0 because
    the electron slips behind the wave."""
    grid = np.linspace(-math.pi, math.pi, 72, endpoint=False)
    for width in (None, 2 * math.pi / 72, 2 * math.pi / 72 / 20):
        if width is not None:
            grid = best + np.linspace(-width, width, 41)
        gains, _t, low = through_cavity(np.full(grid.size, float(w0)), np.zeros(grid.size), e_acc, grid, steps_per_cell, lowest=True)
        gains = np.where(low < STOPPED, -np.inf, gains)
        k = int(np.argmax(gains))
        best = float(grid[k])
    k = min(max(k, 1), grid.size - 2)
    y0, y1, y2 = gains[k - 1], gains[k], gains[k + 1]
    h = grid[1] - grid[0]
    den = y0 - 2 * y1 + y2
    off = 0.5 * h * (y0 - y2) / den if den < 0 and np.isfinite(den) else 0.0
    p = float(grid[k] + off)
    return p, float(through_cavity([w0], [0.0], e_acc, p, steps_per_cell)[0][0])


def linac(w_inj=5.0, n_cav=4, e_acc=10.0, phase_deg=0.0, sigma_ps=2.0, spread_kev=10.0, n=4000, seed=1, steps_per_cell=40):
    """A bunch of n macroparticles (Gaussian in time with sigma_ps and in energy with spread_kev, around w_inj MeV) through
    n_cav cavities. Each cavity is phased like a real linac: on the crest for the reference electron (found by crest_phase
    from its energy when it arrives), then shifted by phase_deg (negative: ahead of the crest, so that the tail gains more).
    Positive Δt = later than the reference. Returns the reference energy after each cavity, the bunch at the start and at the
    end, and its moments."""
    rng = np.random.default_rng(seed)
    dt = np.concatenate([[0.0], rng.normal(0.0, sigma_ps * 1e-12, n)])          # index 0 is the reference electron
    w = np.concatenate([[w_inj], np.maximum(w_inj + rng.normal(0.0, spread_kev * 1e-3, n), 1e-4)])
    start = (dt[1:].copy(), w[1:].copy())
    ref_w, phases = [w_inj], []
    lost = np.zeros(n + 1, bool)
    shift = math.radians(phase_deg)
    for _ in range(n_cav):
        p = crest_phase(w[0], e_acc, steps_per_cell)[0] + shift
        phases.append(p)
        w, t_out, low = through_cavity(w, dt, e_acc, p, steps_per_cell, lowest=True)
        lost |= low < STOPPED
        dt = t_out - t_out[0]                                                 # time behind the reference after the cavity
        ref_w.append(float(w[0]))
    keep = ~lost[1:]
    dt, w = dt[1:][keep], w[1:][keep]
    if not len(w):
        raise ValueError("every electron was stopped in a cavity")
    return {"ref_w": np.array(ref_w), "start": (start[0][keep], start[1][keep]), "end": (dt, w), "phases": np.array(phases), "w_mean": float(w.mean()),
            "w_rms": float(w.std()), "t_rms": float(dt.std()), "n_cav": n_cav, "e_acc": e_acc, "phase_deg": phase_deg, "lost": int((~keep).sum()),
            "ref_lost": bool(lost[0])}


def gain_relativistic(n_cav, e_acc, phase_deg):
    """Energy gain of an electron with β = 1 on every cavity at phase_deg: n_cav·e_acc·L·cos φ (MeV)."""
    return n_cav * e_acc * ACTIVE * math.cos(math.radians(phase_deg))


def spread_relativistic(n_cav, e_acc, phase_deg, sigma_ps, spread_kev=0.0):
    """Mean gain and rms energy spread (MeV) of a Gaussian bunch with β = 1: with σ_φ = ωσ_t,
    ⟨cos(φ+x)⟩ = cos φ e^(−σ_φ²/2) and var = ½(1 + cos 2φ e^(−2σ_φ²)) − cos²φ e^(−σ_φ²), times (n_cav e_acc L)², plus the
    spread that came in."""
    v = n_cav * e_acc * ACTIVE
    phi = math.radians(phase_deg)
    s = 2 * math.pi * F_RF * sigma_ps * 1e-12
    mean = v * math.cos(phi) * math.exp(-s * s / 2)
    var = v * v * (0.5 * (1 + math.cos(2 * phi) * math.exp(-2 * s * s)) - math.cos(phi) ** 2 * math.exp(-s * s))
    return mean, math.sqrt(max(var, 0.0) + (spread_kev * 1e-3) ** 2)


# ------------------------------------------------------------------------------------------ chicane
def chicane_path(delta, theta_deg, lb, d1, d2):
    """Path length (m) of an electron of relative momentum deviation delta through a symmetric chicane of four rectangular
    dipoles of length lb along the axis, bending by theta_deg for the reference: sin θ(δ) = sin θ₀/(1 + δ); the arc in each
    dipole is lb·θ/sin θ, the two outer drifts (d1 along the axis) are d1/cos θ, the middle drift d2."""
    th0 = math.radians(theta_deg)
    s = math.sin(th0) / (1.0 + np.asarray(delta, float))
    th = np.arcsin(np.clip(s, -1, 1))
    arc = np.where(th > 1e-12, lb * th / np.maximum(np.sin(th), 1e-300), lb)
    return 4 * arc + 2 * d1 / np.cos(th) + d2


def chicane_r56(theta_deg, lb, d1, d2):
    """R56 and T566 (m) of the chicane, z positive = ahead: z_f = z − [L(δ) − L(0)] = z + R56 δ + T566 δ²; from the exact path
    length by finite differences."""
    h = 1e-4
    l0, lp, lm = (float(chicane_path(x, theta_deg, lb, d1, d2)) for x in (0.0, h, -h))
    return -(lp - lm) / (2 * h), -(lp - 2 * l0 + lm) / (2 * h * h)


def r56_small_angle(theta_deg, lb, d1):
    """The small-angle formula R56 = 2θ²(d1 + 2lb/3) (same sign convention)."""
    th = math.radians(theta_deg)
    return 2 * th * th * (d1 + 2 * lb / 3)


def compress(w_mev=30.0, v_mev=30.0, phase_deg=-10.0, sigma_ps=3.0, spread_kev=20.0, q_pc=77.0, theta_deg=10.0, lb=0.2, d1=1.0, d2=0.5,
             n=20000, seed=1):
    """A bunch accelerated to w_mev, of which the last v_mev were gained at phase_deg on 1.3 GHz (this gives its energy
    chirp, curvature included), then sent through the chicane with the exact path length. z positive = ahead. Returns the
    bunch before and after, the chirp h = dδ/dz, R56, T566, the rms lengths and the peak current."""
    rng = np.random.default_rng(seed)
    k = 2 * math.pi * F_RF / C
    z = rng.normal(0.0, sigma_ps * 1e-12 * C, n)
    phi = math.radians(phase_deg)
    p0 = w_mev + ME
    # an electron ahead (z > 0) passed the cavities earlier, at phase φ − kz
    dE = v_mev * (np.cos(phi - k * z) - math.cos(phi))
    delta = dE / p0 + rng.normal(0.0, spread_kev * 1e-3 / p0, n)
    h = v_mev * k * math.sin(phi) / p0
    r56, t566 = chicane_r56(theta_deg, lb, d1, d2)
    zf = z - (chicane_path(delta, theta_deg, lb, d1, d2) - float(chicane_path(0.0, theta_deg, lb, d1, d2)))
    s0, s1 = float(z.std()), float(zf.std())
    sd = spread_kev * 1e-3 / p0
    linear = math.sqrt((1 + h * r56) ** 2 * s0 * s0 + (r56 * sd) ** 2)

    def peak(zz):
        hist, edges = np.histogram(zz, bins=120)
        dz = edges[1] - edges[0]
        return float(hist.max() / n * q_pc * 1e-12 * C / dz), hist, edges
    i0, _h0, _e0 = peak(z)
    i1, hist, edges = peak(zf)
    return {"z0": z, "d0": delta, "z1": zf, "h": h, "r56": r56, "t566": t566, "sigma0": s0, "sigma1": s1, "sigma_linear": linear,
            "i0": i0, "i1": i1, "hist": hist, "edges": edges, "full": -1.0 / h if h else math.inf, "q_pc": q_pc}


# ------------------------------------------------------------------------------------------ infrared FEL
def fel_wavelength(w_mev, period_mm, k, harmonic=1):
    """Resonant wavelength (m) of a planar undulator on the axis: λ = λ_u (1 + K²/2) / (2 h γ²)."""
    g = gamma_of(w_mev)
    return period_mm * 1e-3 * (1 + np.asarray(k, float) ** 2 / 2) / (2 * harmonic * g * g)


def wiggle_amplitude(w_mev, period_mm, k):
    """Amplitude (m) of the transverse wiggle: K λ_u / (2π γ β)."""
    return k * period_mm * 1e-3 / (2 * math.pi * float(gamma_of(w_mev)) * float(beta_of(w_mev)))


def spectrum(x, n_periods):
    """On-axis spectrum of one electron near the fundamental, x = ω/ω₁ − 1: (sin(πNx)/(πNx))² (width ≈ 1/N)."""
    a = math.pi * n_periods * np.asarray(x, float)
    return np.where(np.abs(a) > 1e-12, (np.sin(a) / np.where(np.abs(a) > 1e-12, a, 1.0)) ** 2, 1.0)


def k_of_field(b_t, period_mm):
    """K = e B λ_u / (2π m c) = 0.9337 B[T] λ_u[cm]."""
    return 0.93372 * b_t * period_mm / 10.0
