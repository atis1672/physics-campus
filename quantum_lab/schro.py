"""The one-dimensional Schrödinger equation: bound states of a potential (finite differences, the lowest eigenvalues of a
tridiagonal matrix), transmission through piecewise constant barriers (transfer matrices) and a wave packet in time
(Crank–Nicolson). Units: x in nm, E in eV, the mass in electron masses; ħ²/(2mₑ) from CODATA 2018 through SciPy.

The exact results the solvers are checked against (tests/test_quantum.py, the catalogue) are here too: the infinite and the
finite square well, the harmonic oscillator, the Morse oscillator, the linear potential (Airy zeros), the rectangular barrier.
"""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K

C0 = K.hbar ** 2 / (2 * K.m_e) / K.e * 1e18        # ħ²/(2mₑ) in eV·nm² (0.0380998…)
HBAR_EV_FS = K.hbar / K.e * 1e15                    # ħ in eV·fs (0.6582…)
H_EV_FS = 2 * math.pi * HBAR_EV_FS                  # h in eV·fs

POTENTIALS = ("infinite", "finite", "harmonic", "double", "morse", "linear")


# ------------------------------------------------------------------------------------------ potentials
def potential(kind: str, p: dict):
    """(V(x) as a function, the window [x0, x1], hard walls at both ends?) of a potential. Parameters (eV, nm, m in mₑ):
    infinite: L; finite: a (width), V0 (depth, V = 0 inside and V0 outside); harmonic: hw (ħω); double: V0 (barrier),
    b (half the distance of the minima), V = V0((x/b)² − 1)²; morse: D (depth), alpha (1/nm), V = D(1 − e^(−αx))²;
    linear: F (eV/nm), V = F x for x > 0 and a wall at x = 0."""
    m = float(p.get("m", 1.0))
    c = C0 / m
    if kind == "infinite":
        L = float(p["L"])
        return (lambda x: np.zeros_like(x)), (0.0, L), True
    if kind == "finite":
        a, v0 = float(p["a"]), float(p["V0"])
        decay = math.sqrt(c / v0)                       # 1/κ at E = 0: the wave function falls by e over this
        pad = max(2 * a, 40 * decay)
        return (lambda x: np.where(np.abs(x) <= a / 2, 0.0, v0)), (-a / 2 - pad, a / 2 + pad), True
    if kind == "harmonic":
        hw = float(p["hw"])
        k = hw ** 2 / (4 * c)                           # V = ½ m ω² x² = k x²
        n = int(p.get("levels", 6))
        turn = math.sqrt((n + 0.5) * hw / k)            # turning point of the highest level shown
        return (lambda x: k * x * x), (-1.8 * turn - 6 * math.sqrt(c / hw), 1.8 * turn + 6 * math.sqrt(c / hw)), True
    if kind == "double":
        v0, b = float(p["V0"]), float(p["b"])
        top = 4 * v0 + 2.0
        reach = b * math.sqrt(1 + math.sqrt(top / v0))
        return (lambda x: v0 * ((x / b) ** 2 - 1) ** 2), (-reach - 0.3 * b, reach + 0.3 * b), True
    if kind == "morse":
        d, al = float(p["D"]), float(p["alpha"])
        lo = -math.log(6.0) / al                        # V(lo) = 25 D on the steep side
        return (lambda x: d * (1 - np.exp(-al * x)) ** 2), (lo, 30 / al), True
    if kind == "linear":
        f = float(p["F"])
        n = int(p.get("levels", 6))
        top = (c * f * f) ** (1 / 3) * (1.5 * (n + 1) * math.pi) ** (2 / 3)
        return (lambda x: f * x), (0.0, 1.6 * top / f + 8 * (c / f) ** (1 / 3)), True
    raise ValueError(kind)


# ------------------------------------------------------------------------------------------ bound states
def levels(kind: str, p: dict, n: int = 6, points: int = 3000):
    """The lowest n bound states: −(ħ²/2m)ψ'' + Vψ = Eψ on a grid of `points` inner points with ψ = 0 at both ends of the
    window, by 3-point finite differences with Richardson extrapolation of the energies (grids N and 2N; the error of each
    goes as h²). Returns x, V(x), E (n), ψ (n × points, ∫|ψ|² dx = 1, the largest lobe positive at first)."""
    from scipy.linalg import eigh_tridiagonal
    v_of, (x0, x1), _walls = potential(kind, p)
    c = C0 / float(p.get("m", 1.0))
    hard = {"infinite": (True, True), "linear": (True, False)}.get(kind, (False, False))
    top = bound_below(kind, p)
    for _grow in range(6):                  # the window is widened until every bound state shown has died away at its soft ends
        x, v, energies, psi = _levels_in(kind, p, n, points, v_of, x0, x1, c, eigh_tridiagonal)
        bound = energies < top
        if not bound.any():
            break
        tails = np.abs(psi[bound][:, [0, -1]]) / np.abs(psi[bound]).max(axis=1, keepdims=True)
        left_ok, right_ok = hard[0] or tails[:, 0].max() < 1e-7, hard[1] or tails[:, 1].max() < 1e-7
        if left_ok and right_ok:
            break
        mid = 0.5 * (x0 + x1)
        if not left_ok:
            x0 = mid - 1.5 * (mid - x0)
        if not right_ok:
            x1 = mid + 1.5 * (x1 - mid)
    return x, v, energies, psi


def _levels_in(kind, p, n, points, v_of, x0, x1, c, eigh_tridiagonal):
    """levels() in one window [x0, x1]."""
    if kind == "finite":
        # the two steps of the well on grid points (of both grids), where the cell average gives V0/2: the error then goes as h²
        a = float(p["a"])
        h0 = (x1 - x0) / (points + 1)
        cells = max(4, int(round(a / h0)))
        hh = a / cells
        side = int(math.ceil((-a / 2 - x0) / hh))
        x0, x1 = -a / 2 - side * hh, a / 2 + side * hh
        points = cells + 2 * side - 1

    def solve(npt):
        x = np.linspace(x0, x1, npt + 2)[1:-1]
        h = x[1] - x[0]
        # the potential of each point is its average over the cell (16 samples): a step inside a cell then counts with its
        # share, so the finite well keeps its width and the error of the energies stays ∝ h² (needed for the extrapolation)
        sub = (np.arange(16) + 0.5) / 16 - 0.5
        v = v_of(x[:, None] + h * sub[None, :]).mean(axis=1)
        d = 2 * c / h ** 2 + v
        e = np.full(npt - 1, -c / h ** 2)
        w, vec = eigh_tridiagonal(d, e, select="i", select_range=(0, n - 1))
        return x, v, w, vec, h
    x, v, w1, vec, h = solve(points)
    _x2, _v2, w2, _vec2, _h2 = solve(2 * points + 1)    # h exactly halved
    energies = (4 * w2 - w1) / 3
    psi = vec.T / math.sqrt(h)
    for k in range(len(psi)):
        if psi[k][np.argmax(np.abs(psi[k]))] < 0:
            psi[k] = -psi[k]
    return x, v, energies, psi


def bound_below(kind: str, p: dict) -> float:
    """The energy above which a state is no longer bound (inf for confining potentials)."""
    if kind == "finite":
        return float(p["V0"])
    if kind == "morse":
        return float(p["D"])
    return math.inf


def exact_levels(kind: str, p: dict, n: int):
    """The exact energies where they are known in closed form or as roots of one equation; None where not (double well)."""
    m = float(p.get("m", 1.0))
    c = C0 / m
    k = np.arange(n)
    if kind == "infinite":
        L = float(p["L"])
        return c * (math.pi * (k + 1) / L) ** 2
    if kind == "harmonic":
        return float(p["hw"]) * (k + 0.5)
    if kind == "morse":
        d, al = float(p["D"]), float(p["alpha"])
        hw = al * math.sqrt(4 * d * c)
        e = hw * (k + 0.5) - (hw * (k + 0.5)) ** 2 / (4 * d)
        lam = math.sqrt(d / c) / al                     # bound levels are n < λ − 1/2
        return np.where(k < lam - 0.5, e, np.nan)
    if kind == "linear":
        from scipy.special import ai_zeros
        f = float(p["F"])
        return (c * f * f) ** (1 / 3) * (-ai_zeros(n)[0])
    if kind == "finite":
        return finite_well_levels(float(p["a"]), float(p["V0"]), m, n)
    return None


def finite_well_levels(a: float, v0: float, m: float, n: int):
    """Bound levels of the finite square well (width a, depth V0) from the even and odd conditions k tan(ka/2) = κ and
    −k cot(ka/2) = κ, k² + κ² = V0 m/C0, each root by Brent's method in its own branch; NaN where there is no n-th level."""
    from scipy.optimize import brentq
    c = C0 / m
    z0 = a / 2 * math.sqrt(v0 / c)                      # k a/2 at E = V0
    roots = []
    for j in range(n):
        lo, hi = j * math.pi / 2, min((j + 1) * math.pi / 2, z0)
        if lo >= z0:
            break
        if j % 2 == 0:
            f = lambda z: z * math.tan(z) - math.sqrt(max(z0 * z0 - z * z, 0.0))  # noqa: E731
        else:
            f = lambda z: -z / math.tan(z) - math.sqrt(max(z0 * z0 - z * z, 0.0))  # noqa: E731
        a_, b_ = lo + 1e-12, hi - 1e-12
        if f(a_) * f(b_) > 0:
            break
        z = brentq(f, a_, b_, xtol=1e-14)
        roots.append(c * (2 * z / a) ** 2)
    out = np.full(n, np.nan)
    out[:len(roots)] = roots
    return out


def x_moments(x, psi):
    """⟨x⟩ of each state and ⟨1|x|2⟩ of the lowest two (for the oscillation of a two-state superposition)."""
    h = x[1] - x[0]
    mean = (psi ** 2 * x).sum(axis=1) * h
    cross = float((psi[0] * psi[1] * x).sum() * h) if len(psi) > 1 else 0.0
    return mean, cross


# ------------------------------------------------------------------------------------------ transmission
def regions_barrier(v0: float, a: float):
    """A rectangular barrier of height V0 and width a from x = 0 to a: boundaries and the potential of each region."""
    return np.array([0.0, a]), np.array([0.0, v0, 0.0])


def regions_double(v0: float, a: float, w: float):
    """Two barriers of height V0 and width a with a well of width w between them."""
    return np.array([0.0, a, a + w, 2 * a + w]), np.array([0.0, v0, 0.0, v0, 0.0])


def transmission(e, bounds, pots, m: float = 1.0):
    """Transmission probability of a plane wave of energy e (array, eV) coming from the left through regions of constant
    potential (pots, one more than bounds) by transfer matrices: in each region ψ = A e^(ikx) + B e^(−ikx), k = √(m(E − V)/C0)
    (imaginary under the barrier); ψ and ψ' continuous at each boundary. T = (k_out/k_in)|t|²; the left and right media
    must have the same potential here. Returns T and, for each energy, the amplitudes of every region (A, B)."""
    e = np.atleast_1d(np.asarray(e, float))
    c = C0 / m
    ks = np.sqrt((e[:, None] - pots[None, :]).astype(complex) / c)    # (n_e, regions)
    # at E = V the region has k = 0 and A, B are not independent: k is held at 10⁻⁴ of the inverse length of the structure,
    # where the error of the limit, (kL)², and the rounding error, 10⁻¹⁶/(kL)², are both about 10⁻⁸
    kmin = 1e-4 / max(float(bounds[-1] - bounds[0]), 1e-6)
    ks = np.where(np.abs(ks) < kmin, kmin, ks)
    # M maps (A, B) of the last region to (A, B) of the first; built from the right
    n = len(pots)
    amp = np.zeros((len(e), n, 2), complex)
    amp[:, -1, 0] = 1.0                                                  # outgoing wave, nothing coming from the right
    for j in range(n - 2, -1, -1):
        x = bounds[j]
        k1, k2 = ks[:, j], ks[:, j + 1]
        a2, b2 = amp[:, j + 1, 0], amp[:, j + 1, 1]
        psi = a2 * np.exp(1j * k2 * x) + b2 * np.exp(-1j * k2 * x)
        dpsi = 1j * k2 * (a2 * np.exp(1j * k2 * x) - b2 * np.exp(-1j * k2 * x))
        amp[:, j, 0] = 0.5 * (psi + dpsi / (1j * k1)) * np.exp(-1j * k1 * x)
        amp[:, j, 1] = 0.5 * (psi - dpsi / (1j * k1)) * np.exp(1j * k1 * x)
    t = 1.0 / amp[:, 0, 0]
    amp = amp * t[:, None, None]
    T = np.real(ks[:, -1] / ks[:, 0]) * np.abs(t) ** 2
    return T, amp


def wave_on(x, e, bounds, pots, m: float = 1.0):
    """ψ(x) of the stationary state of energy e (scalar) with an incoming wave of amplitude 1 from the left."""
    _T, amp = transmission([e], bounds, pots, m)
    c = C0 / m
    ks = np.sqrt((e - pots).astype(complex) / c)
    kmin = 1e-4 / max(float(bounds[-1] - bounds[0]), 1e-6)
    ks = np.where(np.abs(ks) < kmin, kmin, ks)
    region = np.searchsorted(bounds, x, side="right")
    a, b, k = amp[0, region, 0], amp[0, region, 1], ks[region]
    return a * np.exp(1j * k * x) + b * np.exp(-1j * k * x)


def barrier_exact(e, v0: float, a: float, m: float = 1.0):
    """The closed formula for a rectangular barrier: T = 1/(1 + V0² sinh²(κa)/(4E(V0 − E))) below the top,
    1/(1 + V0² sin²(k'a)/(4E(E − V0))) above it, 1/(1 + V0 a² m/(4C0)) at E = V0."""
    e = np.atleast_1d(np.asarray(e, float))
    c = C0 / m
    out = np.empty_like(e)
    for i, en in enumerate(e):
        if abs(en - v0) < 1e-12 * max(v0, 1e-300):
            out[i] = 1 / (1 + v0 * a * a / (4 * c))
        elif en < v0:
            kap = math.sqrt((v0 - en) / c)
            out[i] = 1 / (1 + v0 * v0 * math.sinh(kap * a) ** 2 / (4 * en * (v0 - en)))
        else:
            kk = math.sqrt((en - v0) / c)
            out[i] = 1 / (1 + v0 * v0 * math.sin(kk * a) ** 2 / (4 * en * (en - v0)))
    return out


def resonances(e, T, floor=0.5):
    """Energies of the peaks of T(E) that rise above `floor`, refined by a parabola through the top three points."""
    out = []
    for i in range(1, len(T) - 1):
        if T[i] >= T[i - 1] and T[i] > T[i + 1] and T[i] > floor:
            y0, y1, y2 = T[i - 1], T[i], T[i + 1]
            den = y0 - 2 * y1 + y2
            off = 0.5 * (y0 - y2) / den if den < 0 else 0.0
            out.append(float(e[i] + off * (e[1] - e[0])))
    return out


def cell_average(xs, bounds, pots):
    """The potential of each grid point as its average over the cell [x − h/2, x + h/2]: a step that falls inside a cell
    counts with the fraction of the cell on each side, so the discretised barrier keeps its width and area."""
    h = xs[1] - xs[0]
    lo, hi = xs - h / 2, xs + h / 2
    edges = np.concatenate([[-np.inf], bounds, [np.inf]])
    v = np.zeros_like(xs)
    for j, vj in enumerate(pots):
        overlap = np.clip(np.minimum(hi, edges[j + 1]) - np.maximum(lo, edges[j]), 0, None)
        v += vj * overlap / h
    return v


# ------------------------------------------------------------------------------------------ wave packet in time
def packet_plan(e0, sigma, v0, a, m=1.0, kind="barrier", gap=1.0, points=None, dt_scale=0.25):
    """The grid and the time steps of packet(), without running it: x, its step h, the number of steps, k₀h, the group velocity."""
    c = C0 / m
    k0 = math.sqrt(e0 / c)
    bounds, pots = (regions_barrier(v0, a) if kind == "barrier" else regions_double(v0, a, gap))
    width = bounds[-1] - bounds[0]
    x0 = -10 * sigma
    span = 20 * sigma + 2 * width
    if points is None:                                  # step: 0.1/k0, a tenth of the thinnest barrier and of σ
        step = min(0.1 / k0, a / 10, sigma / 10, (gap / 10 if kind == "double" else math.inf))
        points = int(min(max((2 * span + width) / step, 2000), 60000))
    xs = np.linspace(-span, bounds[-1] + span, points)
    h = xs[1] - xs[0]
    vg = 2 * c * k0 / HBAR_EV_FS                        # group velocity in nm/fs: dE/dp = 2ck/ħ
    t_end = (abs(x0) + width + 12 * sigma) / vg
    dt = min(dt_scale * HBAR_EV_FS / max(e0, v0 if v0 > 0 else e0), t_end / 400)
    steps = int(math.ceil(t_end / dt))
    return {"x": xs, "h": h, "points": points, "steps": steps, "dt": t_end / steps, "kh": k0 * h, "k0": k0, "vg": vg,
            "bounds": bounds, "pots": pots, "x0": x0}


def packet(e0: float, sigma: float, v0: float, a: float, m: float = 1.0, kind: str = "barrier", gap: float = 1.0,
           points: int | None = None, frames: int = 120, stopped=lambda: False, dt_scale: float = 0.25):
    """A Gaussian packet of mean energy e0 (eV) and width sigma (nm; ψ ∝ exp(−(x−x0)²/(4σ²)), so σ is the rms width of |ψ|²)
    starts left of a barrier (or two) and moves right. Crank–Nicolson on a grid with ψ = 0 at
    both ends: (1 + iHΔt/2ħ)ψ⁺ = (1 − iHΔt/2ħ)ψ (unitary, second order in Δt). It runs until the reflected and the transmitted
    parts have left the barrier. Returns x, V, frames of |ψ|², times (fs), the probability left of, inside and right of the
    barrier against time, and the transmitted probability expected from T(E) averaged over the packet's own energies."""
    from scipy.linalg import solve_banded
    plan = packet_plan(e0, sigma, v0, a, m, kind, gap, points, dt_scale)
    if plan["steps"] * plan["points"] > 4e8:
        raise ValueError("too long")
    if plan["kh"] > 0.6:
        raise ValueError("grid too coarse for this energy")
    c, k0, bounds, pots, xs, x0 = C0 / m, plan["k0"], plan["bounds"], plan["pots"], plan["x"], plan["x0"]
    points, h, steps, dt, vg = plan["points"], plan["h"], plan["steps"], plan["dt"], plan["vg"]
    v = cell_average(xs, bounds, pots)
    psi = np.exp(-(xs - x0) ** 2 / (4 * sigma ** 2) + 1j * k0 * xs)
    psi /= math.sqrt((np.abs(psi) ** 2).sum() * h)
    r = 1j * dt / (2 * HBAR_EV_FS)
    diag = 1 + r * (2 * c / h ** 2 + v)
    off = -r * c / h ** 2
    ab = np.zeros((3, points), complex)
    ab[0, 1:] = off
    ab[1, :] = diag
    ab[2, :-1] = off
    every = max(1, steps // frames)
    left = xs < bounds[0]
    right = xs > bounds[-1]
    shots, times, pl, pr = [], [], [], []
    for s in range(steps + 1):
        if s % every == 0 or s == steps:
            dens = np.abs(psi) ** 2
            shots.append(dens.copy())
            times.append(s * dt)
            pl.append(float(dens[left].sum() * h))
            pr.append(float(dens[right].sum() * h))
        if s == steps or stopped():
            break
        rhs = (1 - r * (2 * c / h ** 2 + v)) * psi
        rhs[1:] -= off * psi[:-1]
        rhs[:-1] -= off * psi[1:]
        psi = solve_banded((1, 1), ab, rhs)
    # the energy distribution of the packet: |φ(k)|² ∝ exp(−2σ²(k − k0)²)
    kk = np.linspace(max(k0 - 6 / (2 * sigma), 1e-6), k0 + 6 / (2 * sigma), 801)
    wk = np.exp(-2 * sigma ** 2 * (kk - k0) ** 2)
    ee = c * kk ** 2
    tt = transmission(ee, bounds, pots, m)[0]
    expected = float((tt * wk).sum() / wk.sum())
    norm = float((np.abs(psi) ** 2).sum() * h)
    return {"x": xs, "v": v, "frames": np.array(shots), "t": np.array(times), "left": np.array(pl), "right": np.array(pr),
            "expected": expected, "norm": norm, "e_k": ee, "w_k": wk / wk.max(), "T_k": tt, "bounds": bounds, "pots": pots,
            "vg": vg, "steps": steps, "dt": dt}


# ------------------------------------------------------------------------------------------ two-state superposition
def superposition_x(x, psi, e, times):
    """⟨x⟩(t) of Ψ = (ψ₀ + ψ₁)/√2 from the closed form ½(x₀₀ + x₁₁) + x₀₁ cos((E₁ − E₀)t/ħ); times in fs."""
    mean, cross = x_moments(x, psi[:2])
    w = (e[1] - e[0]) / HBAR_EV_FS
    return 0.5 * (mean[0] + mean[1]) + cross * np.cos(w * np.asarray(times))


def evolve_cn(x, v, psi0, m, times, sub=20):
    """Ψ(x, t) by Crank–Nicolson on the same grid (ψ = 0 at both ends) at the given times (fs, from 0, increasing), with
    `sub` steps between two of them: an independent check of the superposition formulas. Returns ⟨x⟩ and ∫|Ψ|² at each time."""
    from scipy.linalg import solve_banded
    c = C0 / m
    h = x[1] - x[0]
    psi = psi0.astype(complex)
    out_x, out_n = [], []
    t_prev = 0.0
    for t in times:
        steps = max(1, int(sub))
        dt = (t - t_prev) / steps
        if dt > 0:
            r = 1j * dt / (2 * HBAR_EV_FS)
            ab = np.zeros((3, len(x)), complex)
            ab[0, 1:] = -r * c / h ** 2
            ab[1, :] = 1 + r * (2 * c / h ** 2 + v)
            ab[2, :-1] = -r * c / h ** 2
            for _ in range(steps):
                rhs = (1 - r * (2 * c / h ** 2 + v)) * psi
                rhs[1:] += r * c / h ** 2 * psi[:-1]
                rhs[:-1] += r * c / h ** 2 * psi[1:]
                psi = solve_banded((1, 1), ab, rhs)
        t_prev = t
        d = np.abs(psi) ** 2
        out_x.append(float((d * x).sum() * h))
        out_n.append(float(d.sum() * h))
    return np.array(out_x), np.array(out_n)
