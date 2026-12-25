"""The Ising model: exact results and Monte Carlo, J = 1, k_B = 1 (temperatures in units of J/k_B).

Exact results:
- 2D square lattice, infinite (L. Onsager, Phys. Rev. 65, 117 (1944)): T_c = 2/ln(1 + sqrt 2); energy and specific heat per
  spin with the complete elliptic integrals K and E of modulus k = 2 sinh(2K)/cosh^2(2K), K = J/T; the spontaneous
  magnetisation (C.N. Yang, Phys. Rev. 85, 808 (1952)) m = (1 - sinh^-4(2K))^(1/8) below T_c. The formulas as written in
  R.J. Baxter, Exactly Solved Models in Statistical Mechanics (1982), ch. 7, and K. Huang, Statistical Mechanics, ch. 15.
- 2D, finite periodic lattice: every state counted (4x4: 65 536 states), as a check of the Monte Carlo.
- 1D chain in a field (transfer matrix): f = -T ln(e^K cosh h + sqrt(e^2K sinh^2 h + e^-2K)), with h = H/T.

Monte Carlo: Metropolis with a checkerboard update (all spins of one colour at once, NumPy; for odd L update classes without
neighbours, since the checkerboard fails across the periodic edge), and two cluster algorithms that do not slow down near T_c:
Wolff (U. Wolff, Phys. Rev. Lett. 62, 361 (1989)), in pure Python, and Swendsen–Wang (R.H. Swendsen, J.-S. Wang, Phys. Rev.
Lett. 58, 86 (1987)), with NumPy and SciPy's connected components. Values from the whole series; errors from a jackknife over
blocks and, for the means, from the measured integrated autocorrelation time, so that correlated samples do not make them look
smaller than they are."""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.special import ellipe, ellipk

TC = 2.0 / math.log(1.0 + math.sqrt(2.0))           # 2.269185...


# ---------------------------------------------------------------------------------------------------------- exact, 2D, infinite
def _modulus(t):
    k2 = 2.0 / np.asarray(t, float)                  # 2K
    return k2, 2.0 * np.sinh(k2) / np.cosh(k2) ** 2


def onsager_energy(t):
    """Internal energy per spin u(T)."""
    k2, kap = _modulus(t)
    k1 = ellipk(np.minimum(kap ** 2, 1 - 1e-16))     # scipy takes the parameter m = k^2; k = 1 exactly at T_c, where K diverges
                                                     # logarithmically but its factor 2 tanh²(2K) - 1 is zero
    th = np.tanh(k2)
    return -1.0 / th * (1.0 + 2.0 / math.pi * (2.0 * th ** 2 - 1.0) * k1)


def onsager_heat(t):
    """Specific heat per spin c(T) = du/dT (diverges as ln|T - T_c| at T_c)."""
    k2, kap = _modulus(t)
    m = np.minimum(kap ** 2, 1 - 1e-16)
    k1, e1 = ellipk(m), ellipe(m)
    th = np.tanh(k2)
    kk = 0.5 * k2                                    # K = J/T
    return 4.0 / math.pi * (kk / th) ** 2 * (k1 - e1 - (1.0 - th ** 2) * (math.pi / 2 + (2.0 * th ** 2 - 1.0) * k1))


def yang_magnetisation(t):
    """Spontaneous magnetisation per spin; 0 at and above T_c."""
    t = np.asarray(t, float)
    s = np.sinh(2.0 / np.maximum(t, 1e-12))
    return np.where(t < TC, np.clip(1.0 - s ** -4, 0, None) ** 0.125, 0.0)


def onsager_free_energy(t, n=4000):
    """Free energy per spin by Onsager's double integral, done on an n-point grid in each angle (a check of the energy)."""
    t = float(t)
    b = 1.0 / t
    q = (np.arange(n) + 0.5) * math.pi / n
    th1, th2 = np.meshgrid(q, q)
    inner = np.log(np.cosh(2 * b) ** 2 - np.sinh(2 * b) * (np.cos(th1) + np.cos(th2)))
    return -t * (math.log(2.0) + 0.5 * inner.mean())


# ---------------------------------------------------------------------------------------------------------- exact, finite lattice
def enumerate_lattice(L: int, temps):
    """Every state of an L x L periodic lattice (L <= 4): exact <E>/N, <|M|>/N, C/N and chi/N at each temperature."""
    n = L * L
    if n > 20:
        raise ValueError("enumeration only up to 20 spins")
    idx = np.arange(2 ** n, dtype=np.int64)
    s = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1).astype(np.int8)
    g = s.reshape(-1, L, L).astype(np.int32)
    e = -(g * np.roll(g, 1, 1) + g * np.roll(g, 1, 2)).sum(axis=(1, 2)).astype(float)
    m = np.abs(g.sum(axis=(1, 2))).astype(float)
    out = []
    for t in np.atleast_1d(temps):
        w = np.exp(-(e - e.min()) / t)
        z = w.sum()
        ea, e2 = (w * e).sum() / z, (w * e * e).sum() / z
        ma, m2 = (w * m).sum() / z, (w * m * m).sum() / z
        out.append((ea / n, ma / n, (e2 - ea * ea) / (t * t * n), (m2 - ma * ma) / (t * n)))
    return np.array(out)


# ---------------------------------------------------------------------------------------------------------- exact, 1D chain
def chain(t, h=0.0):
    """1D Ising chain (infinite) in a field H = h (units of J): free energy, energy, magnetisation per spin, specific heat and
    susceptibility, from the largest eigenvalue of the transfer matrix (the entropy and heat capacity by numerical derivatives
    of it, m and χ in closed form)."""
    t = np.asarray(t, float)

    def lnlam(tt, hh):
        k, x = 1.0 / tt, hh / tt
        return np.log(np.exp(k) * np.cosh(x) + np.sqrt(np.exp(2 * k) * np.sinh(x) ** 2 + np.exp(-2 * k)))

    f = -t * lnlam(t, h)
    k, x = 1.0 / t, h / t
    m = np.sinh(x) / np.sqrt(np.sinh(x) ** 2 + np.exp(-4 * k))
    dt = 1e-4 * t
    fp, fm = -(t + dt) * lnlam(t + dt, h), -(t - dt) * lnlam(t - dt, h)
    s = -(fp - fm) / (2 * dt)                        # entropy
    u = f + t * s
    c = -t * (fp - 2 * f + fm) / dt ** 2
    chi = np.cosh(x) * np.exp(-4 * k) / (np.sinh(x) ** 2 + np.exp(-4 * k)) ** 1.5 / t      # dm/dH, exact
    return {"f": f, "u": u, "m": m, "c": c, "chi": chi}


# ---------------------------------------------------------------------------------------------------------- Monte Carlo
def tau_int(x, c: float = 5.0) -> float:
    """Integrated autocorrelation time of a series, in samples: τ = 1/2 + Σ ρ(t), summed up to the first window W ≥ c·τ(W)
    (A. Sokal, "Monte Carlo methods in statistical mechanics", Cargèse lectures (1996), section 3). τ = 1/2 for independent
    samples; the error of a mean is then sqrt(2τ·var/n)."""
    x = np.asarray(x, float)
    n = len(x)
    if n < 20:
        return float("nan")
    x = x - x.mean()
    var = float(x.var())
    if var <= 0:
        return 0.5
    f = np.fft.rfft(x, 2 * n)
    acf = np.fft.irfft(f * np.conj(f))[:n] / (var * n)
    tau = 0.5
    for w in range(1, n):
        tau += float(acf[w])
        if w >= c * tau:
            break
    return max(tau, 0.5)


@dataclass
class Series:
    """What one run at one temperature measured, per spin. The values come from the whole series; their errors from a
    jackknife over 20 blocks, and for ⟨e⟩ and ⟨|m|⟩ at least sqrt(2τ·var/n) with the measured autocorrelation time τ."""
    t: float
    L: int
    e: np.ndarray                                    # energy per spin, each sample
    m: np.ndarray                                    # magnetisation per spin (with sign), each sample

    @staticmethod
    def _estimators(s):
        """c, χ and U4 per spin from sums over samples: s = (count, Σe, Σe², Σ|m|, Σm², Σm⁴)."""
        k, e1, e2, a1, m2, m4 = s
        ve = e2 / k - (e1 / k) ** 2
        va = m2 / k - (a1 / k) ** 2
        u4 = 1 - (m4 / k) / (3 * (m2 / k) ** 2)
        return ve, va, u4

    def results(self, blocks: int = 20) -> dict:
        """<e>, <|m|>, c = N var(e)/T², χ = N var(|m|)/T, Binder U4 = 1 − <m⁴>/(3<m²>²), each (value, error); and
        "tau": (τ of e, τ of |m|) in sweeps, "block": samples per block, "warn": () or ("block_short",) or ("too_short",)."""
        n = self.L * self.L
        e, a = np.asarray(self.e, float), np.abs(np.asarray(self.m, float))
        total = len(e)
        out = {"tau": (float("nan"), float("nan")), "block": 0, "warn": ()}
        if total < 2:
            for key in ("e", "m", "c", "chi", "u4"):
                out[key] = (float(e.mean()) if key == "e" and total else float(a.mean()) if key == "m" and total else float("nan"), float("nan"))
            return out
        te, tm = tau_int(e), tau_int(a)
        out["tau"] = (te, tm)
        whole = (total, e.sum(), (e * e).sum(), a.sum(), (a * a).sum(), (a ** 4).sum())
        ve, va, u4 = self._estimators(whole)
        val = {"e": e.mean(), "m": a.mean(), "c": n * ve / self.t ** 2, "chi": n * va / self.t, "u4": u4}
        k = total // blocks
        err = dict.fromkeys(val, float("nan"))
        if k >= 2:
            cut = k * blocks
            parts = [x[:cut].reshape(blocks, k) for x in (e, e * e, a, a * a, a ** 4)]
            bs = [p.sum(axis=1) for p in parts]
            tot = [b.sum() for b in bs]
            loo = [t - b for t, b in zip(tot, bs)]                     # sums without block i
            cnt = cut - k
            jk = {"e": loo[0] / cnt, "m": loo[2] / cnt}
            ve_i, va_i, u4_i = self._estimators((cnt, loo[0], loo[1], loo[2], loo[3], loo[4]))
            jk.update({"c": n * ve_i / self.t ** 2, "chi": n * va_i / self.t, "u4": u4_i})
            for key, th in jk.items():
                err[key] = float(math.sqrt((blocks - 1) / blocks * ((th - th.mean()) ** 2).sum()))
            out["block"] = k
        for key, x, tau in (("e", e, te), ("m", a, tm)):              # a block shorter than τ hides correlations from the jackknife
            if math.isfinite(tau):
                err[key] = max(err[key] if math.isfinite(err[key]) else 0.0, math.sqrt(2 * tau * float(x.var()) / total))
        for key in val:
            out[key] = (float(val[key]), float(err[key]))
        tmax = max(t for t in (te, tm) if math.isfinite(t)) if any(math.isfinite(t) for t in (te, tm)) else float("nan")
        if math.isfinite(tmax):
            if total < 50 * tmax:
                out["warn"] = ("too_short",)
            elif k < 5 * tmax:
                out["warn"] = ("block_short",)
        return out


def energy_of(s):
    return float(-(s * np.roll(s, 1, 0) + s * np.roll(s, 1, 1)).sum())


def metropolis_sweep(s, t, h, rng, colors):
    """One sweep: every spin offered a flip once, one colour class at a time; no two spins of a class are neighbours, so their
    flips are independent (the checkerboard for even L; see colouring() for odd L)."""
    for c in colors:
        nb = np.roll(s, 1, 0) + np.roll(s, -1, 0) + np.roll(s, 1, 1) + np.roll(s, -1, 1)
        de = 2.0 * s * (nb + h)
        accept = (de <= 0) | (rng.random(s.shape) < np.exp(-np.clip(de, 0, None) / t))
        s[c & accept] *= -1


def wolff_step(s, t, rng) -> int:
    """Grow one cluster from a random spin with p = 1 - exp(-2/T) and flip it; returns its size. Field must be zero."""
    L = s.shape[0]
    p = 1.0 - math.exp(-2.0 / t)
    i, j = int(rng.integers(L)), int(rng.integers(L))
    sign = s[i, j]
    stack = [(i, j)]
    s[i, j] = -sign
    size = 1
    while stack:
        a, b = stack.pop()
        for x, y in (((a + 1) % L, b), ((a - 1) % L, b), (a, (b + 1) % L), (a, (b - 1) % L)):
            if s[x, y] == sign and rng.random() < p:
                s[x, y] = -sign
                stack.append((x, y))
                size += 1
    return size


def swendsen_wang_sweep(s, t, rng) -> int:
    """One Swendsen–Wang update (R.H. Swendsen, J.-S. Wang, Phys. Rev. Lett. 58, 86 (1987)): a bond between equal neighbours
    with p = 1 − exp(−2/T), the clusters found with SciPy's connected components, each cluster flipped with probability 1/2.
    Every spin is touched once, all in NumPy, so it is fast and, like Wolff, does not slow down near T_c. Field must be zero.
    Returns the number of clusters."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    L = s.shape[0]
    n = L * L
    p = 1.0 - math.exp(-2.0 / t)
    idx = np.arange(n).reshape(L, L)
    right = (s == np.roll(s, -1, 1)) & (rng.random((L, L)) < p)
    down = (s == np.roll(s, -1, 0)) & (rng.random((L, L)) < p)
    a = np.concatenate([idx[right], idx[down]])
    b = np.concatenate([np.roll(idx, -1, 1)[right], np.roll(idx, -1, 0)[down]])
    k, label = connected_components(coo_matrix((np.ones(len(a), np.int8), (a, b)), shape=(n, n)), directed=False)
    flip = rng.random(k) < 0.5
    f = s.reshape(-1)
    f[flip[label]] *= -1
    return int(k)


def checkerboard(L):
    """Classes of spins of which no two are neighbours on the periodic L×L lattice. Even L: the two colours of the
    checkerboard. Odd L: the checkerboard puts equal colours side by side across the edge, so the lattice is coloured greedily
    instead (four classes for odd L; any valid colouring gives a correct Metropolis sweep)."""
    ii, jj = np.indices((L, L))
    if L % 2 == 0:
        black = (ii + jj) % 2 == 0
        return (black, ~black)
    return colouring(L)


def colouring(L):
    col = -np.ones((L, L), int)
    for i in range(L):
        for j in range(L):
            used = {col[(i + 1) % L, j], col[(i - 1) % L, j], col[i, (j + 1) % L], col[i, (j - 1) % L]}
            col[i, j] = next(c for c in range(5) if c not in used)
    return tuple(col == c for c in range(col.max() + 1))


def start_lattice(L, rng, hot=True):
    return rng.choice(np.array([-1, 1], np.int8), size=(L, L)) if hot else np.ones((L, L), np.int8)


def run(L: int, t: float, sweeps: int, h: float = 0.0, algorithm: str = "metropolis", seed: int = 1, thermal: int | None = None,
        s=None, every=None, stopped=lambda: False) -> tuple[Series, np.ndarray]:
    """Equilibrate (thermal sweeps, default sweeps/5) and measure; for the Wolff algorithm a "sweep" is a fixed number of
    clusters that flip about L*L spins on average (the number set from the clusters grown while equilibrating).
    every(s, k, e, m): called after each measured sweep k with the series so far (for a picture), may be None. Returns the series and the last lattice."""
    if algorithm in ("wolff", "sw") and h != 0.0:
        raise ValueError("the cluster algorithms (Wolff, Swendsen–Wang) here work in zero field")
    if algorithm not in ("metropolis", "wolff", "sw"):
        raise ValueError(f"unknown algorithm: {algorithm}")
    rng = np.random.default_rng(seed)
    s = start_lattice(L, rng, hot=t > TC) if s is None else s.copy()
    colors = checkerboard(L)
    n = L * L
    thermal = sweeps // 5 if thermal is None else thermal

    # Wolff: a fixed number of clusters per "sweep", from the mean cluster size during equilibration. Stopping after a set
    # number of flipped spins instead would make the moment of measuring depend on the state and bias the averages.
    per = [1]
    sizes = []

    def sweep():
        if algorithm == "wolff":
            for _ in range(per[0]):
                sizes.append(wolff_step(s, t, rng))
        elif algorithm == "sw":
            swendsen_wang_sweep(s, t, rng)
        else:
            metropolis_sweep(s, t, h, rng, colors)
    for _ in range(thermal):
        if stopped():
            break
        if algorithm == "wolff":
            sizes.append(wolff_step(s, t, rng))
            per[0] = max(1, round(n / float(np.mean(sizes[-200:]))))
        else:
            sweep()
    e, m = np.empty(sweeps), np.empty(sweeps)
    k = 0
    for k in range(sweeps):
        if stopped():
            break
        sweep()
        e[k] = (energy_of(s) - h * s.sum()) / n
        m[k] = s.sum() / n
        if every is not None:
            every(s, k, e[:k + 1], m[:k + 1])
    else:
        k = sweeps
    return Series(t, L, e[:k], m[:k]), s
