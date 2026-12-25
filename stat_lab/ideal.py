"""The ideal gas and beyond: a gas of hard disks in a square box, moved by exact event-driven molecular dynamics (no time
step: the program jumps from one collision to the next), and the cycles of an ideal gas (Carnot, Otto, Diesel, Stirling).

Units of the disk gas: the box side L = 1, the mass m = 1, Boltzmann's k = 1. In two dimensions the temperature is the mean
kinetic energy per disk, kT = <m v²/2>.
"""
from __future__ import annotations

import math

import numpy as np

MAX_DISKS = 600
MAX_EVENTS = 3_000_000

# Virial coefficients of hard disks, Z = PA/(NkT) = 1 + 2η + 3.12802η² + 4.25785η³ + ... (η = area fraction):
# B2 and B3 are exact (B3/B2² = 4/3 − √3/π); B4 from N. Clisby and B.M. McCoy, J. Stat. Phys. 122, 15 (2006).
VIRIAL = (1.0, 2.0, 4 * (4 / 3 - math.sqrt(3) / math.pi), 4.25785)


def z_virial(eta, terms=4):
    """Z of hard disks from the virial series up to η^(terms-1)."""
    eta = np.asarray(eta, float)
    return sum(c * eta ** k for k, c in enumerate(VIRIAL[:terms]))


def z_henderson(eta):
    """Henderson's equation of state of hard disks, Z = (1 + η²/8)/(1 − η)² (D. Henderson, Mol. Phys. 30, 971 (1975)); within
    about 1 % of simulations of the fluid up to η ≈ 0.6 (an approximation, not an exact result)."""
    eta = np.asarray(eta, float)
    return (1 + eta ** 2 / 8) / (1 - eta) ** 2


def sigma_of(eta: float, n: int) -> float:
    """Disk diameter for n disks covering the area fraction eta of the unit box."""
    return math.sqrt(4 * eta / (n * math.pi))


def maxwell_2d(v, kT=1.0, m=1.0):
    """Maxwell–Boltzmann speed distribution in two dimensions, f(v) = (m v / kT) exp(−m v²/2kT)."""
    v = np.asarray(v, float)
    return m * v / kT * np.exp(-m * v * v / (2 * kT))


def collision_rate(eta, n, kT=1.0, z=None):
    """Collisions per disk and unit time (Enskog): ν = 2σ n_A g(σ) ⟨|v_rel|⟩ with ⟨|v_rel|⟩ = √(π kT/m) in two dimensions (a disk
    sweeps a strip of width 2σ), g(σ) = (Z − 1)/(2η) from the equation of state (Henderson's when z is not given) and
    n_A = N/A; the number of pair collisions per unit time is N ν / 2."""
    sigma = sigma_of(eta, n)
    zz = z_henderson(eta) if z is None else z
    g = (zz - 1) / (2 * eta)
    return 2 * n * sigma * g * math.sqrt(math.pi * kT)


def _start(n, sigma, rng, start):
    """Disks on a square grid with a small random shift (never overlapping), velocities with equal speeds in random
    directions ("equal") or from the Maxwell distribution ("maxwell"); scaled so that kT = 1, total momentum zero."""
    k = math.ceil(math.sqrt(n))
    a = 1.0 / k
    if a <= sigma * 1.0001:
        raise ValueError("too dense to start the disks on a grid")
    cells = rng.permutation(k * k)[:n]
    ix, iy = cells % k, cells // k
    slack = (a - sigma) / 2 * 0.98
    pos = np.column_stack([(ix + 0.5) * a, (iy + 0.5) * a]) + rng.uniform(-slack, slack, (n, 2))
    pos = np.clip(pos, sigma / 2 + 1e-12, 1 - sigma / 2 - 1e-12)
    if start == "maxwell":
        vel = rng.normal(0, 1, (n, 2))
    else:
        ang = rng.uniform(0, 2 * math.pi, n)
        vel = np.column_stack([np.cos(ang), np.sin(ang)])
    vel -= vel.mean(axis=0)
    vel *= math.sqrt(2 * n / np.sum(vel * vel))     # kT = <v²>/2 = 1
    return pos, vel


def disks(n=100, eta=0.1, per_disk=100.0, start="equal", seed=1, frames=150, samples=60, stopped=None):
    """Event-driven molecular dynamics of n hard disks (area fraction eta) in the unit box with hard walls, until each disk
    has had per_disk collisions with other disks on average.

    Returns a dict with the frames for the picture (positions at equal times), speed samples (all speeds at `samples` equal
    times, with the number of collisions per disk at each), the wall pressure and the collision (virial) pressure over the
    second half of the run, each as Z = PA/(NkT) with an error from 10 blocks, and the measured collision rate."""
    if not 2 <= n <= MAX_DISKS:
        raise ValueError(f"the number of disks must be between 2 and {MAX_DISKS}")
    if not 0 < eta < 0.6:
        raise ValueError("the area fraction must be between 0 and 0.6")
    rng = np.random.default_rng(seed)
    sigma = sigma_of(eta, n)
    pos, vel = _start(n, sigma, rng, start)
    kT = float(np.sum(vel * vel)) / (2 * n)
    lo, hi = sigma / 2, 1 - sigma / 2
    s2 = sigma * sigma
    target = per_disk * n / 2                                         # pair collisions
    rate = collision_rate(eta, n, kT)
    t_end = target / (n * rate / 2)                                   # a first guess of the time; the run ends on collisions
    count = np.zeros(n, np.int64)                                     # collisions of each disk (for checking events)

    def wall_time(i):
        best, wall = math.inf, -1
        for ax in (0, 1):
            v = vel[i, ax]
            if v > 0:
                t = (hi - pos[i, ax]) / v
            elif v < 0:
                t = (lo - pos[i, ax]) / v
            else:
                continue
            if t < best:
                best, wall = t, ax
        return max(best, 0.0), wall

    def pair_times(i):
        r = pos - pos[i]
        v = vel - vel[i]
        b = np.einsum("ij,ij->i", r, v)
        vv = np.einsum("ij,ij->i", v, v)
        rr = np.einsum("ij,ij->i", r, r)
        d = b * b - vv * (rr - s2)
        ok = (b < 0) & (d > 0) & (vv > 0)
        ok[i] = False
        t = np.full(n, math.inf)
        t[ok] = (-b[ok] - np.sqrt(d[ok])) / vv[ok]
        return np.maximum(t, 0.0)

    ev_t = np.full(n, math.inf)
    ev_p = np.full(n, -1, np.int64)                                   # partner, or −1 − axis for a wall
    ev_c = np.zeros((n, 2), np.int64)                                 # collision counts when the event was predicted

    def predict(i, now):
        tw, ax = wall_time(i)
        tp = pair_times(i)
        j = int(np.argmin(tp))
        if tp[j] < tw:
            ev_t[i], ev_p[i] = now + tp[j], j
            ev_c[i] = count[i], count[j]
            if now + tp[j] < ev_t[j]:                                 # j now meets i first
                ev_t[j], ev_p[j] = now + tp[j], i
                ev_c[j] = count[j], count[i]
        else:
            ev_t[i], ev_p[i] = now + tw, -1 - ax
            ev_c[i] = count[i], 0

    now = 0.0
    for i in range(n):
        predict(i, now)
    frame_dt = None
    pics, pic_t = [pos.copy()], [0.0]
    speeds, speed_t, speed_c = [np.hypot(vel[:, 0], vel[:, 1])], [0.0], [0.0]
    pairs = walls = 0
    t_half = None
    imp_wall, vir = [], []                                            # momentum given to the walls, Σ σ|Δp| of pair collisions
    events = 0
    while pairs < target:
        events += 1
        if events > MAX_EVENTS:
            raise ValueError("too many events: lower the collisions per disk")
        if stopped is not None and events % 2000 == 0 and stopped():
            raise InterruptedError
        i = int(np.argmin(ev_t))
        t_next = float(ev_t[i])
        p = int(ev_p[i])
        if p >= 0 and (ev_c[i, 0] != count[i] or ev_c[i, 1] != count[p]):
            predict(i, now)
            continue
        if p < 0 and ev_c[i, 0] != count[i]:
            predict(i, now)
            continue
        dt = t_next - now
        # samples for the picture and the speeds at equal times before this event
        if frame_dt is None:
            frame_dt = t_end / frames
            sample_dt = t_end / samples
        while pic_t[-1] + frame_dt <= t_next and len(pics) <= frames * 3:
            tt = pic_t[-1] + frame_dt
            pics.append(pos + vel * (tt - now))
            pic_t.append(tt)
        while speed_t[-1] + sample_dt <= t_next and len(speeds) <= samples * 3:
            tt = speed_t[-1] + sample_dt
            speeds.append(np.hypot(vel[:, 0], vel[:, 1]))
            speed_t.append(tt)
            speed_c.append(2 * pairs / n)
        pos += vel * dt
        now = t_next
        if p >= 0:
            r = pos[p] - pos[i]
            dist = math.sqrt(float(r @ r))
            nrm = r / dist
            dv = float((vel[p] - vel[i]) @ nrm)
            vel[i] += dv * nrm
            vel[p] -= dv * nrm
            count[i] += 1
            count[p] += 1
            pairs += 1
            if t_half is not None:
                vir.append((now, sigma * abs(dv)))
            predict(i, now)
            predict(p, now)
            for k in np.nonzero((ev_p == i) | (ev_p == p))[0]:     # those that were heading for i or p
                if k != i and k != p:
                    predict(int(k), now)
        else:
            ax = -1 - p
            if t_half is not None:
                imp_wall.append((now, 2 * abs(vel[i, ax])))
            vel[i, ax] = -vel[i, ax]
            if ax == 0:
                pos[i, 0] = min(max(pos[i, 0], lo), hi)
            else:
                pos[i, 1] = min(max(pos[i, 1], lo), hi)
            count[i] += 1
            walls += 1
            predict(i, now)
            for k in np.nonzero(ev_p == i)[0]:
                if k != i:
                    predict(int(k), now)
        if t_half is None and pairs >= target / 2:
            t_half = now
    t_stop = now
    speeds.append(np.hypot(vel[:, 0], vel[:, 1]))
    speed_t.append(t_stop)
    speed_c.append(2 * pairs / n)
    pics.append(pos.copy())
    pic_t.append(t_stop)
    # pressures over the second half, in 10 blocks of equal time
    span = t_stop - t_half
    edges = t_half + span * np.arange(11) / 10
    area = (hi - lo) ** 2                                             # the area the centres can reach
    perim = 4 * (hi - lo)
    kT = float(np.sum(vel * vel)) / (2 * n)

    def blocks(rows, f):
        if not rows:
            return np.zeros(10)
        a = np.array(rows)
        idx = np.clip(np.searchsorted(edges, a[:, 0], side="right") - 1, 0, 9)
        return np.bincount(idx, weights=a[:, 1], minlength=10) * f / (span / 10)

    zw = blocks(imp_wall, area / (perim * n * kT))                    # P = Σ impulse / (perimeter · t)
    zv = 1 + blocks(vir, 1 / (2 * n * kT))                            # PA = NkT + (1/2t) Σ σ|Δp|
    nu = 2 * (pairs - target / 2) / n / span if span > 0 else 0.0
    return {"n": n, "eta": eta, "sigma": sigma, "kT": kT, "pics": np.array(pics), "pic_t": np.array(pic_t), "speeds": np.array(speeds),
            "speed_t": np.array(speed_t), "speed_c": np.array(speed_c), "pairs": pairs, "walls": walls, "time": t_stop,
            "z_wall": (float(zw.mean()), float(zw.std(ddof=1) / math.sqrt(10))), "z_vir": (float(zv.mean()), float(zv.std(ddof=1) / math.sqrt(10))),
            "nu": nu, "nu_enskog": collision_rate(eta, n, kT), "seed": seed, "start": start, "per_disk": per_disk}


def kurtosis_ratio(speeds):
    """<v⁴>/<v²>² of each speed sample: 1 for equal speeds, 2 for the Maxwell distribution in two dimensions."""
    s = np.asarray(speeds, float)
    return np.mean(s ** 4, axis=-1) / np.mean(s ** 2, axis=-1) ** 2


def h_function(speeds, kT=1.0, bins=30):
    """Boltzmann's H = ∫ f ln(f / f_MB) dv of a speed sample against the 2D Maxwell distribution (≥ 0, 0 in equilibrium);
    from a histogram, so it does not reach exactly 0 for a finite sample."""
    s = np.asarray(speeds, float)
    top = max(float(s.max()), 4 * math.sqrt(kT))
    hist, edges = np.histogram(s, bins=bins, range=(0, top), density=True)
    c = 0.5 * (edges[1:] + edges[:-1])
    w = edges[1] - edges[0]
    f0 = maxwell_2d(c, kT)
    ok = (hist > 0) & (f0 > 0)
    return float(np.sum(hist[ok] * np.log(hist[ok] / f0[ok])) * w)


# --------------------------------------------------------------------------------------------- cycles of an ideal gas
R = 8.314462618
GAMMA = {"mono": 5 / 3, "di": 7 / 5}
CYCLES = ("carnot", "otto", "diesel", "stirling")


def _leg(kind, a, b, nmol, g, pts=1000):
    """One leg between states a = (P, V, T) and b: the path in (V, P), and W = ∫ P dV (Simpson's rule on 4·pts points), Q and ΔU
    from the first law. kind is isotherm, adiabat, isochore or isobar."""
    (Pa, Va, Ta), (Pb, Vb, Tb) = a, b
    cv = nmol * R / (g - 1)
    if kind == "isochore":
        V = np.full(pts, Va)
        T = np.linspace(Ta, Tb, pts)
    else:
        V = np.geomspace(Va, Vb, pts) if Va > 0 and Vb > 0 else np.linspace(Va, Vb, pts)
        if kind == "isotherm":
            T = np.full(pts, Ta)
        elif kind == "adiabat":
            T = Ta * (Va / V) ** (g - 1)
        else:                                                           # isobar
            T = Ta * V / Va
    P = nmol * R * T / V
    fine = np.geomspace(Va, Vb, 4 * pts) if kind != "isochore" else np.array([Va, Va])
    if kind == "isotherm":
        Pf = nmol * R * Ta / fine
    elif kind == "adiabat":
        Pf = Pa * (Va / fine) ** g
    elif kind == "isobar":
        Pf = np.full(len(fine), Pa)
    else:
        Pf = np.zeros(2)
    from scipy.integrate import simpson
    W = float(simpson(Pf, x=fine)) if kind != "isochore" else 0.0
    dU = cv * (Tb - Ta)
    Q = dU + W
    # entropy along the leg, S − S_a = cv ln(T/Ta) + nR ln(V/Va)
    S = cv * np.log(T / Ta) + nmol * R * np.log(V / Va)
    return {"kind": kind, "V": V, "P": P, "T": T, "S_rel": S, "W": W, "Q": Q, "dU": dU, "a": a, "b": b}


P_START = 101325.0                                                    # Pa: the cycle starts at 1 atm at its coldest, largest volume


def cycle(name="otto", gas="di", t_cold=300.0, t_hot=1500.0, ratio=8.0, nmol=1.0, v_max=None):
    """An ideal-gas cycle between t_cold and t_hot (K), with the volume ratio V_max/V_min = ratio and V_max = v_max (m³; by
    default the volume of nmol at t_cold and 1 atm).

    carnot: isothermal expansion at t_hot, adiabatic expansion, isothermal compression at t_cold, adiabatic compression.
    otto: adiabatic compression from (v_max, t_cold), heating at constant volume to t_hot, adiabatic expansion, cooling at
    constant volume. diesel: as otto, but heated at constant pressure to t_hot. stirling: isothermal compression at t_cold,
    heating at constant volume, isothermal expansion at t_hot, cooling at constant volume (efficiency without a regenerator,
    and with an ideal one, which equals Carnot's). Returns the four states, the legs (path, W, Q, ΔU), the net work, the heat taken in, the efficiency
    from the integrals and from the closed formula, and Σ Q/T over the legs taken at a constant T (Clausius)."""
    if name not in CYCLES:
        raise ValueError("unknown cycle")
    g = GAMMA[gas]
    if not 0 < t_cold < t_hot:
        raise ValueError("t_cold must be below t_hot")
    if ratio <= 1:
        raise ValueError("the volume ratio must be above 1")
    if v_max is None:
        v_max = nmol * R * t_cold / P_START
    st = lambda V, T: (nmol * R * T / V, V, T)                          # noqa: E731
    v1, v2 = v_max, v_max / ratio
    if name == "carnot":
        a = carnot_min_ratio(gas, t_cold, t_hot)                      # volume ratio of each adiabat
        if ratio <= a * 1.0001:
            raise ValueError(f"for these temperatures the volume ratio must be above {a:.4g} (the adiabats alone)")
        s1, s2, s3, s4 = st(v2, t_hot), st(v2 * ratio / a, t_hot), st(v1, t_cold), st(v1 / (ratio / a), t_cold)
        legs = [_leg("isotherm", s1, s2, nmol, g), _leg("adiabat", s2, s3, nmol, g), _leg("isotherm", s3, s4, nmol, g), _leg("adiabat", s4, s1, nmol, g)]
        exact = 1 - t_cold / t_hot
    elif name == "otto":
        s1 = st(v1, t_cold)
        t2 = t_cold * ratio ** (g - 1)
        if t_hot <= t2:
            raise ValueError(f"t_hot must be above the temperature after compression, {t2:.4g} K")
        s2, s3 = st(v2, t2), st(v2, t_hot)
        s4 = st(v1, t_hot * ratio ** (1 - g))
        legs = [_leg("adiabat", s1, s2, nmol, g), _leg("isochore", s2, s3, nmol, g), _leg("adiabat", s3, s4, nmol, g), _leg("isochore", s4, s1, nmol, g)]
        exact = 1 - ratio ** (1 - g)
    elif name == "diesel":
        s1 = st(v1, t_cold)
        t2 = t_cold * ratio ** (g - 1)
        if t_hot <= t2:
            raise ValueError(f"t_hot must be above the temperature after compression, {t2:.4g} K")
        s2 = st(v2, t2)
        rc = t_hot / t2                                                 # cut-off ratio V3/V2 at constant pressure
        if rc >= ratio:
            raise ValueError("t_hot is too high for this volume ratio: the heating at constant pressure would pass V_max")
        s3 = st(v2 * rc, t_hot)
        s4 = st(v1, t_hot * (v2 * rc / v1) ** (g - 1))
        legs = [_leg("adiabat", s1, s2, nmol, g), _leg("isobar", s2, s3, nmol, g), _leg("adiabat", s3, s4, nmol, g), _leg("isochore", s4, s1, nmol, g)]
        exact = 1 - ratio ** (1 - g) * (rc ** g - 1) / (g * (rc - 1))
    else:
        s1, s2, s3, s4 = st(v1, t_cold), st(v2, t_cold), st(v2, t_hot), st(v1, t_hot)
        legs = [_leg("isotherm", s1, s2, nmol, g), _leg("isochore", s2, s3, nmol, g), _leg("isotherm", s3, s4, nmol, g), _leg("isochore", s4, s1, nmol, g)]
        lnr = math.log(ratio)                                           # without a regenerator: W / (nRT_h ln r + cv (T_h − T_c))
        cv0 = nmol * R / (g - 1)
        exact = nmol * R * (t_hot - t_cold) * lnr / (nmol * R * t_hot * lnr + cv0 * (t_hot - t_cold))
    w_net = sum(lg["W"] for lg in legs)
    q_in = sum(lg["Q"] for lg in legs if lg["Q"] > 0)
    out = {"name": name, "gas": gas, "gamma": g, "states": [s1, s2, s3, s4], "legs": legs, "W": w_net, "Q_in": q_in,
           "eff": w_net / q_in, "eff_exact": exact, "carnot": 1 - t_cold / t_hot, "nmol": nmol, "ratio": ratio}
    if name == "stirling":                                              # with an ideal regenerator the isochores trade heat inside the engine
        q_iso = sum(lg["Q"] for lg in legs if lg["kind"] == "isotherm" and lg["Q"] > 0)
        out["eff_regen"] = w_net / q_iso                                # = Carnot
    # entropy around the cycle: the sum of ΔS over the legs must vanish (S is a state function)
    cv = nmol * R / (g - 1)
    out["dS"] = sum(cv * math.log(lg["b"][2] / lg["a"][2]) + nmol * R * math.log(lg["b"][1] / lg["a"][1]) for lg in legs)
    # Clausius: Σ ∫ dQ/T, by integrating along each leg (dQ = cv dT + P dV)
    total = 0.0
    for lg in legs:
        T, V = lg["T"], lg["V"]
        dQ = cv * np.diff(T) + 0.5 * (lg["P"][1:] + lg["P"][:-1]) * np.diff(V)
        total += float(np.sum(dQ / (0.5 * (T[1:] + T[:-1]))))
    out["clausius"] = total
    return out


def carnot_min_ratio(gas, t_cold, t_hot):
    """The smallest V_max/V_min of a Carnot cycle: the volume ratio of its two adiabats, (t_hot/t_cold)^(1/(γ−1))."""
    return (t_hot / t_cold) ** (1 / (GAMMA[gas] - 1))


def otto_efficiency(ratio, g):
    return 1 - np.asarray(ratio, float) ** (1 - g)


def diesel_efficiency(ratio, rc, g):
    r = np.asarray(ratio, float)
    return 1 - r ** (1 - g) * (rc ** g - 1) / (g * (rc - 1))
