"""Random walks and diffusion: the walkers' own Monte Carlo, and the exact results they are checked against.

A walk is n steps of unit length on the simple cubic lattice in d = 1, 2 or 3 dimensions (each step one of the 2d neighbours,
time step 1), or n steps whose components are independent Gaussians of unit variance. Exact results used here:

- mean square displacement ⟨r²⟩ = n (lattice) or d·n (Gaussian); D = ⟨r²⟩/(2 d n) = 1/(2d) or 1/2 (Einstein 1905);
- per coordinate, ⟨x⁴⟩/⟨x²⟩² from the number K of steps along x, K ~ Binomial(n, 1/d): ⟨x²⟩ = E K, ⟨x⁴⟩ = E[3K² − 2K]
  (tends to 3, the Gaussian value); exactly 3 for Gaussian steps;
- return to the origin: u_{2m}, the probability to be at the origin after 2m steps, is C(2m,m)/4^m (d = 1), its square
  (d = 2), and C(2m,m)/36^m · Σ_k C(m,k)² C(2k,k) (d = 3, the sum equal to Σ over the multinomials squared); the first-return
  probabilities f follow from the renewal equation u_n = Σ_k f_k u_{n−k} (Feller, An Introduction to Probability Theory,
  vol. 1, ch. XIII). The probability to return at all is 1 for d = 1, 2 and 1 − 1/u(1) = 0.340537 for d = 3 (Pólya 1921; the
  number from Watson's integral, G.N. Watson, Q. J. Math. 10, 266 (1939));
- the diffusion equation ∂u/∂t = D ∂²u/∂x² on [0, L] with absorbing (u = 0) or reflecting (∂u/∂x = 0) ends, from a Gaussian
  peak or a step, solved by the method of images (an infinite sum of free-space solutions, cut where the terms are negligible).

The equation itself is solved by Crank–Nicolson (J. Crank, P. Nicolson, Proc. Camb. Phil. Soc. 43, 50 (1947)) on a uniform
grid, the first step replaced by four implicit Euler quarter steps so that a step start gives no oscillations (R. Rannacher,
Numer. Math. 43, 309 (1984)); second order in space and time."""
from __future__ import annotations

import math

import numpy as np
from scipy.linalg import solve_banded
from scipy.special import erf, gammaln

POLYA_3D = 0.340537329550999           # 1 − 1/u(1), u(1) = 1.516386059151978 (Watson 1939)
RETURN_LIMIT = {1: 1.0, 2: 1.0, 3: POLYA_3D}
MAX_WORK = 4e7                         # walkers × steps × d: a few seconds with NumPy


# --------------------------------------------------------------------------------------------------------- exact
def msd_exact(n, d: int, kind: str = "lattice"):
    """⟨r²⟩ after n steps."""
    return np.asarray(n, float) * (1.0 if kind == "lattice" else float(d))


def diffusion_constant(d: int, kind: str = "lattice") -> float:
    """D = ⟨r²⟩ / (2 d t) with a step per unit time."""
    return 1.0 / (2 * d) if kind == "lattice" else 0.5


def kurtosis_exact(n, d: int, kind: str = "lattice"):
    """⟨x⁴⟩ / ⟨x²⟩² of one coordinate after n steps."""
    n = np.asarray(n, float)
    if kind != "lattice":
        return np.full_like(n, 3.0)
    p = 1.0 / d
    ek, ek2 = n * p, n * p * (1 - p) + (n * p) ** 2
    with np.errstate(invalid="ignore", divide="ignore"):
        return (3 * ek2 - 2 * ek) / ek ** 2


def binomial_end(x, n: int):
    """P(X = x) for a 1D lattice walk of n steps: C(n, (n + x)/2) / 2^n where n + x is even, otherwise 0."""
    x = np.asarray(x, float)
    k = (n + x) / 2
    ok = (np.abs(x) <= n) & (np.abs(k - np.round(k)) < 1e-9)
    kk = np.where(ok, np.round(k), 0)
    return np.where(ok, np.exp(gammaln(n + 1) - gammaln(kk + 1) - gammaln(n - kk + 1) - n * math.log(2)), 0.0)


def at_origin(m_max: int, d: int) -> np.ndarray:
    """u_{2m} for m = 0 … m_max: the probability that a lattice walk is at the origin after 2m steps. For d = 3 the sum
    a(m) = Σ_k C(m,k)² C(2k,k) comes from its recurrence m² a(m) = (10m² − 10m + 3) a(m−1) − 9(m−1)² a(m−2) (OEIS A002893),
    run forward on b(m) = a(m)/9^m (a grows as 9^m, the dominant solution, so the recurrence is stable)."""
    c = np.empty(m_max + 1)                                          # C(2m, m)/4^m
    c[0] = 1.0
    for m in range(1, m_max + 1):
        c[m] = c[m - 1] * (2 * m - 1) / (2 * m)
    if d == 1:
        return c
    if d == 2:
        return c * c
    b = np.empty(m_max + 1)
    b[0] = 1.0
    if m_max >= 1:
        b[1] = 3.0 / 9.0
    for m in range(2, m_max + 1):
        b[m] = ((10 * m * m - 10 * m + 3) * b[m - 1] - (m - 1) ** 2 * b[m - 2]) / (9.0 * m * m)
    return c * b


def _series_inverse(a: np.ndarray) -> np.ndarray:
    """Coefficients of 1/A(z) to the length of a (a[0] ≠ 0), by Newton's iteration g ← g(2 − A g) with FFT products."""
    n = len(a)
    g = np.array([1.0 / a[0]])
    k = 1
    while k < n:
        k = min(2 * k, n)
        size = 1 << int(math.ceil(math.log2(3 * k)))
        A = np.fft.rfft(a[:k], size)
        G = np.fft.rfft(g, size)
        ag = np.fft.irfft(A * G, size)[:k]
        ag[0] -= 2.0
        g = -np.fft.irfft(np.fft.rfft(ag, size) * G, size)[:k]
    return g


def first_return(m_max: int, d: int) -> np.ndarray:
    """f_{2m} for m = 0 … m_max (f_0 = 0): the probability that the first return to the origin is at step 2m. From the
    renewal equation, F(z) = 1 − 1/U(z) in powers of z² (Feller, ch. XIII)."""
    u = at_origin(m_max, d)
    f = -_series_inverse(u)
    f[0] = 0.0
    return f


def returned_by(n_steps, d: int) -> np.ndarray:
    """F(n): the probability to have come back to the origin at least once within n steps."""
    n_steps = np.atleast_1d(np.asarray(n_steps, int))
    c = np.cumsum(first_return(int(n_steps.max()) // 2, d))
    return c[n_steps // 2]


def free_gaussian(x, x0, width, t, D):
    var = width ** 2 + 2 * D * t
    return np.exp(-(x - x0) ** 2 / (2 * var)) / math.sqrt(2 * math.pi * var)


def free_step(x, a, b, t, D):
    """Free-space solution from u = 1 on [a, b] at t = 0."""
    s = math.sqrt(4 * D * t)
    return 0.5 * (erf((x - a) / s) - erf((x - b) / s))


def exact_profile(x, t, length, D, bc: str, start: str, x0=None, width=None):
    """u(x, t) on [0, length] by the method of images: absorbing ends change the sign of the mirrored source, reflecting
    ends keep it. start "peak": a Gaussian of the given width (unit area) at x0; "step": u = 1 on [0, length/2]."""
    x = np.asarray(x, float)
    x0 = length / 2 if x0 is None else x0
    width = length / 40 if width is None else width
    sign = -1.0 if bc == "absorbing" else 1.0
    spread = math.sqrt(width ** 2 + 2 * D * t) if start == "peak" else math.sqrt(2 * D * t) + 1e-300
    kmax = int(math.ceil(10 * spread / (2 * length))) + 2
    out = np.zeros_like(x)
    for k in range(-kmax, kmax + 1):
        sh = 2 * k * length
        if start == "peak":
            out += free_gaussian(x, x0 + sh, width, t, D) + sign * free_gaussian(x, -x0 + sh, width, t, D)
        else:
            if t <= 0:
                return np.where(x < length / 2, 1.0, np.where(x == length / 2, 0.5, 0.0))
            out += free_step(x, sh, length / 2 + sh, t, D) + sign * free_step(x, -length / 2 + sh, sh, t, D)
    return out


# --------------------------------------------------------------------------------------------------------- walkers
def _steps(rng, walkers: int, n: int, d: int, kind: str):
    if kind == "lattice":
        axis = rng.integers(0, d, size=(n, walkers))
        sgn = rng.integers(0, 2, size=(n, walkers), dtype=np.int8) * 2 - 1
        st = np.zeros((n, walkers, d), np.int8)
        np.put_along_axis(st, axis[..., None], sgn[..., None], axis=2)
        return st
    return rng.standard_normal((n, walkers, d))


def walk(d: int, walkers: int, n: int, kind: str = "lattice", seed: int = 1, keep: int = 24, samples: int = 200, stopped=lambda: False):
    """Walkers from the origin, n steps each. Returns a dict: t (sampled times), msd and its error (the spread of r² over the
    walkers / √walkers; the walkers are independent), the per-coordinate ⟨x⁴⟩/⟨x²⟩² and its error (jackknife over 100 groups of
    walkers), the end points, and the paths of the first `keep` walkers at the sampled times."""
    if d not in (1, 2, 3) or walkers < 2 or n < 1:
        raise ValueError("d must be 1, 2 or 3, with at least 2 walkers and 1 step")
    if walkers * n * d > MAX_WORK:
        raise ValueError(f"walkers × steps × d can be at most {MAX_WORK:.3g}")
    rng = np.random.default_rng(seed)
    t = np.unique(np.round(np.linspace(0, n, min(samples, n) + 1)).astype(int))
    pos = np.zeros((walkers, d), float)
    r2 = np.zeros((len(t), walkers))
    x2 = np.zeros((len(t), walkers))
    x4 = np.zeros((len(t), walkers))
    paths = np.zeros((len(t), min(keep, walkers), d))
    done, chunk = 0, max(1, int(2e6 // (walkers * d)))
    j = 1
    while done < n:
        if stopped():
            raise InterruptedError
        k = min(chunk, n - done)
        st = _steps(rng, walkers, k, d, kind)
        cum = pos[None] + np.cumsum(st, axis=0, dtype=float)
        while j < len(t) and t[j] <= done + k:
            p = cum[t[j] - done - 1]
            r2[j] = (p * p).sum(axis=1)
            x2[j] = (p * p).mean(axis=1)
            x4[j] = (p ** 4).mean(axis=1)
            paths[j] = p[:paths.shape[1]]
            j += 1
        pos = cum[-1]
        done += k
    msd = r2.mean(axis=1)
    err = r2.std(axis=1, ddof=1) / math.sqrt(walkers)
    kurt, kerr = _kurtosis(x2, x4)
    return {"t": t, "msd": msd, "msd_err": err, "kurt": kurt, "kurt_err": kerr, "end": pos, "paths": paths, "d": d, "kind": kind, "walkers": walkers, "n": n}


def _kurtosis(x2, x4, groups: int = 100):
    """⟨x⁴⟩/⟨x²⟩² over the walkers (each walker's coordinates averaged), with a jackknife error over groups of walkers."""
    w = x2.shape[1]
    g = min(groups, w)
    idx = np.array_split(np.arange(w), g)
    s2 = np.stack([x2[:, i].sum(axis=1) for i in idx], axis=1)
    s4 = np.stack([x4[:, i].sum(axis=1) for i in idx], axis=1)
    cnt = np.array([len(i) for i in idx], float)
    with np.errstate(invalid="ignore", divide="ignore"):
        full = (s4.sum(axis=1) / w) / (s2.sum(axis=1) / w) ** 2
        loo = ((s4.sum(axis=1)[:, None] - s4) / (w - cnt)) / ((s2.sum(axis=1)[:, None] - s2) / (w - cnt)) ** 2
        err = np.sqrt((g - 1) / g * ((loo - loo.mean(axis=1, keepdims=True)) ** 2).sum(axis=1))
    return full, err


def results(w) -> dict:
    """D from the last time with its error (the end points are independent), and the values at the last time."""
    n, d = w["n"], w["d"]
    return {"msd": (float(w["msd"][-1]), float(w["msd_err"][-1])),
            "D": (float(w["msd"][-1] / (2 * d * n)), float(w["msd_err"][-1] / (2 * d * n))),
            "kurt": (float(w["kurt"][-1]), float(w["kurt_err"][-1]))}


def returns(d: int, walkers: int, n: int, seed: int = 1, stopped=lambda: False):
    """Lattice walkers from the origin: the step of each one's first return (0 when it has not come back within n steps)."""
    if d not in (1, 2, 3) or walkers < 1 or n < 2:
        raise ValueError("d must be 1, 2 or 3, with at least 1 walker and 2 steps")
    if walkers * n * d > 4 * MAX_WORK:
        raise ValueError(f"walkers × steps × d can be at most {4 * MAX_WORK:.3g}")
    rng = np.random.default_rng(seed)
    first = np.zeros(walkers, int)
    per = max(1, int(4e6 // (n * d)))
    for a in range(0, walkers, per):
        if stopped():
            raise InterruptedError
        b = min(walkers, a + per)
        cum = np.cumsum(_steps(rng, b - a, n, d, "lattice"), axis=0, dtype=np.int32)
        home = ~np.any(cum, axis=2)                                   # (n, walkers): at the origin after step k + 1
        hit = home.any(axis=0)
        first[a:b] = np.where(hit, home.argmax(axis=0) + 1, 0)
    return first


# --------------------------------------------------------------------------------------------------------- the equation
def diffuse(length, D, bc: str, start: str, points: int, t_end: float, dt: float, frames: int = 60, x0=None, width=None, stopped=lambda: False):
    """Crank–Nicolson on points nodes of [0, length]. Returns x, the times of the kept frames, the frames, and the trapezoid
    integral of u at each kept time (exact for reflecting ends: it is conserved)."""
    if points < 5 or length <= 0 or D <= 0 or t_end <= 0 or dt <= 0:
        raise ValueError("points ≥ 5 and length, D, time and time step > 0")
    if t_end / dt > 2e6 or points > 20001:
        raise ValueError("too many steps or points")
    x = np.linspace(0, length, points)
    h = x[1] - x[0]
    x0 = length / 2 if x0 is None else x0
    width = length / 40 if width is None else width
    u = exact_profile(x, 0.0, length, D, bc, start, x0, width)
    if bc == "absorbing":
        u[0] = u[-1] = 0.0
    nsteps = max(1, int(round(t_end / dt)))
    dt = t_end / nsteps

    def bands(theta, k):
        """(I − θ k D Δ) as solve_banded bands and the explicit part as a function."""
        r = theta * k * D / h ** 2
        ab = np.zeros((3, points))
        ab[0, 1:], ab[1, :], ab[2, :-1] = -r, 1 + 2 * r, -r
        if bc == "absorbing":
            ab[1, 0] = ab[1, -1] = 1.0
            ab[0, 1] = 0.0
            ab[2, -2] = 0.0
        else:
            ab[0, 1] = -2 * r
            ab[2, -2] = -2 * r
        return ab

    def lap(v):
        out = np.empty_like(v)
        out[1:-1] = v[2:] - 2 * v[1:-1] + v[:-2]
        if bc == "absorbing":
            out[0] = out[-1] = 0.0
        else:
            out[0], out[-1] = 2 * (v[1] - v[0]), 2 * (v[-2] - v[-1])
        return out

    def mass(v):
        return float(h * (v.sum() - 0.5 * (v[0] + v[-1])))

    keep = set(np.unique(np.round(np.linspace(0, nsteps, frames + 1)).astype(int)).tolist())
    times, out, masses = [0.0], [u.copy()], [mass(u)]
    be = bands(1.0, dt / 4)                                          # four implicit Euler quarter steps first (Rannacher)
    cn = bands(0.5, dt)
    for s in range(1, nsteps + 1):
        if stopped():
            raise InterruptedError
        if s == 1:
            for _ in range(4):
                rhs = u.copy()
                if bc == "absorbing":
                    rhs[0] = rhs[-1] = 0.0
                u = solve_banded((1, 1), be, rhs)
        else:
            rhs = u + 0.5 * dt * D / h ** 2 * lap(u)
            if bc == "absorbing":
                rhs[0] = rhs[-1] = 0.0
            u = solve_banded((1, 1), cn, rhs)
        if s in keep:
            times.append(s * dt)
            out.append(u.copy())
            masses.append(mass(u))
    return {"x": x, "t": np.array(times), "u": np.array(out), "mass": np.array(masses), "h": h, "dt": dt}


def exact_mass(t, length, D, bc: str, start: str, x0=None, width=None, points: int = 4001):
    """∫ u dx of the exact solution (trapezoid on a fine grid)."""
    x = np.linspace(0, length, points)
    return np.array([float(np.trapezoid(exact_profile(x, float(tt), length, D, bc, start, x0, width), x)) if hasattr(np, "trapezoid")
                     else float(np.trapz(exact_profile(x, float(tt), length, D, bc, start, x0, width), x)) for tt in np.atleast_1d(t)])


def profile_error(sol, length, D, bc, start, x0=None, width=None, which: str = "end") -> float:
    """L2 error sqrt(Σ h (u − exact)²) at the last kept time ("end"), or the largest over the kept times after the first ("max")."""
    x, h = sol["x"], sol["h"]
    pairs = list(zip(sol["t"][1:], sol["u"][1:]))
    if which == "end":
        pairs = pairs[-1:]
    errs = [math.sqrt(h * float(((u - exact_profile(x, tt, length, D, bc, start, x0, width)) ** 2).sum())) for tt, u in pairs]
    return max(errs) if errs else 0.0
