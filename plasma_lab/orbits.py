"""Charged particles in given fields, pushed with the relativistic Boris scheme (J.P. Boris 1970; C.K. Birdsall and A.B. Langdon,
*Plasma Physics via Computer Simulation*, ch. 4), against the exact answers: the helix in a uniform field, the E×B drift, the
grad-B drift to first order in r_L/L, and the magnetic bottle in the guiding-centre picture (μ conserved, bounce frequency
v⊥₀/L in B = B₀(1 + z²/L²), loss cone sin²α = 1/R_m). SI units throughout."""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as K

C = K.c
SPECIES = {"electron": (-K.e, K.m_e), "proton": (K.e, K.m_p), "deuteron": (K.e, K.physical_constants["deuteron mass"][0]),
           "alpha": (2 * K.e, K.physical_constants["alpha particle mass"][0])}


def speed(kinetic_ev: float, m: float) -> tuple[float, float]:
    """γ and v of a particle of kinetic energy (eV) and mass (kg)."""
    g = 1.0 + kinetic_ev * K.e / (m * C * C)
    return g, C * math.sqrt(1.0 - 1.0 / (g * g))


def gyro(q: float, m: float, kinetic_ev: float, B: float) -> dict:
    """Cyclotron frequency (rad/s), period, Larmor radius for all the speed across B (m), γ."""
    g, v = speed(kinetic_ev, m)
    w = abs(q) * B / (g * m)
    return {"gamma": g, "speed": v, "omega": w, "period": 2 * math.pi / w, "rl": v / w}


def boris(x0, v0, q, m, field, dt, steps, every=1, stop=None):
    """Relativistic Boris push. field(x, y, z) gives (Ex, Ey, Ez, Bx, By, Bz). Returns times, positions and velocities every
    `every` steps; the velocity, kept half a step behind the position by the scheme, is averaged over the two half steps so that
    it belongs to the same time as the position. stop(x, y, z) ends the run when it returns True (the escaped particle of the
    bottle). Plain floats in the loop: about ten times faster than small NumPy arrays."""
    c2 = C * C
    x, y, z = (float(c) for c in x0)
    vx, vy, vz = (float(c) for c in v0)
    g = 1.0 / math.sqrt(1.0 - (vx * vx + vy * vy + vz * vz) / c2)
    ux, uy, uz = g * vx, g * vy, g * vz                           # u = γv
    qm = q / m

    def kick(ux, uy, uz, E, h):
        Ex, Ey, Ez, Bx, By, Bz = E
        mx, my, mz = ux + qm * Ex * h / 2, uy + qm * Ey * h / 2, uz + qm * Ez * h / 2
        gm = math.sqrt(1.0 + (mx * mx + my * my + mz * mz) / c2)
        f = qm * h / (2 * gm)
        tx, ty, tz = f * Bx, f * By, f * Bz
        k = 2.0 / (1.0 + tx * tx + ty * ty + tz * tz)
        px, py, pz = mx + (my * tz - mz * ty), my + (mz * tx - mx * tz), mz + (mx * ty - my * tx)
        mx, my, mz = mx + k * (py * tz - pz * ty), my + k * (pz * tx - px * tz), mz + k * (px * ty - py * tx)
        return mx + qm * Ex * h / 2, my + qm * Ey * h / 2, mz + qm * Ez * h / 2
    ux, uy, uz = kick(ux, uy, uz, field(x, y, z), -dt / 2)       # stagger: u at −dt/2
    ts, xs, vs = [], [], []
    for n in range(1, steps + 1):
        nx, ny, nz = kick(ux, uy, uz, field(x, y, z), dt)
        ax, ay, az = 0.5 * (ux + nx), 0.5 * (uy + ny), 0.5 * (uz + nz)   # u at the time of x
        ux, uy, uz = nx, ny, nz
        gi = 1.0 / math.sqrt(1.0 + (ux * ux + uy * uy + uz * uz) / c2)
        if n % every == 0:
            ga = 1.0 / math.sqrt(1.0 + (ax * ax + ay * ay + az * az) / c2)
            ts.append((n - 1) * dt)
            xs.append((x, y, z))
            vs.append((ax * ga, ay * ga, az * ga))
        x, y, z = x + ux * gi * dt, y + uy * gi * dt, z + uz * gi * dt
        if stop is not None and stop(x, y, z):
            break
    return np.array(ts), np.array(xs), np.array(vs)


def uniform(E=(0.0, 0.0, 0.0), B=(0.0, 0.0, 1.0)):
    f = tuple(float(c) for c in E) + tuple(float(c) for c in B)
    return lambda x, y, z: f


def gradient(B0: float, L: float):
    """B = B₀(1 + y/L) ẑ: divergence free, its gradient along y."""
    return lambda x, y, z: (0.0, 0.0, 0.0, 0.0, 0.0, B0 * (1.0 + y / L))


def bottle(B0: float, L: float):
    """Paraxial magnetic bottle: B_z = B₀(1 + z²/L²), B_r = −(r/2) dB_z/dz = −B₀ r z/L² (divergence free exactly)."""
    def f(x, y, z):
        br = -B0 * z / L ** 2
        return 0.0, 0.0, 0.0, br * x, br * y, B0 * (1.0 + z * z / L ** 2)
    return f


def helix_exact(t, q, m, kinetic_ev, B, pitch_deg):
    """Exact helix in B = B ẑ for a particle starting at the origin with velocity (v⊥, 0, v∥)."""
    g, v = speed(kinetic_ev, m)
    a = math.radians(pitch_deg)
    vp, vz = v * math.sin(a), v * math.cos(a)
    w = q * B / (g * m)                                          # signed
    t = np.asarray(t, float)
    x = vp / w * np.sin(w * t)
    y = vp / w * (np.cos(w * t) - 1.0)
    return np.column_stack([x, y, vz * t])


def run_gyro(species, kinetic_ev, B, pitch_deg, periods=3.0, steps_per=64):
    q, m = SPECIES[species]
    gy = gyro(q, m, kinetic_ev, B)
    a = math.radians(pitch_deg)
    v0 = gy["speed"] * np.array([math.sin(a), 0.0, math.cos(a)])
    dt = gy["period"] / steps_per
    n = int(round(periods * steps_per))
    t, x, v = boris([0, 0, 0], v0, q, m, uniform(B=(0, 0, B)), dt, n)
    return {"t": t, "x": x, "v": v, "exact": helix_exact(t, q, m, kinetic_ev, B, pitch_deg), **gy, "dt": dt}


def run_exb(species, kinetic_ev, B, E, periods=4.0, steps_per=64):
    """Starts at rest in the x direction... with speed v along +x; E = E ŷ, B = B ẑ; the drift E×B/B² is along +x."""
    q, m = SPECIES[species]
    if E >= C * B:
        raise ValueError("E < cB")
    gy = gyro(q, m, max(kinetic_ev, 1e-9), B)
    dt = gy["period"] / steps_per
    n = int(round(periods * steps_per))
    v0 = np.array([gy["speed"] if kinetic_ev > 0 else 0.0, 0.0, 0.0])
    t, x, v = boris([0, 0, 0], v0, q, m, uniform(E=(0, E, 0), B=(0, 0, B)), dt, n)
    return {"t": t, "x": x, "v": v, "drift": E / B, **gy, "dt": dt}


def exb_exact(t, q, m, v0x, B, E):
    """Non-relativistic exact trochoid for E = E ŷ, B = B ẑ, start at the origin with velocity (v0x, 0, 0)."""
    w = q * B / m
    vd = E / B
    a = v0x - vd
    t = np.asarray(t, float)
    x = vd * t + a / w * np.sin(w * t)
    y = a / w * (np.cos(w * t) - 1.0)
    return np.column_stack([x, y, 0 * t])


def gradb_drift(q, m, kinetic_ev, B0, L):
    """First-order grad-B drift speed for v∥ = 0 in B = B₀(1 + y/L) ẑ, along x (signed): v = −(m v⊥²/(2qB₀L))·... sign of
    B×∇B = ẑ×ŷ = −x̂, times 1/q."""
    g, v = speed(kinetic_ev, m)
    return -g * m * v * v / (2 * q * B0 * L)


def run_gradb(species, kinetic_ev, B0, L, periods=6.0, steps_per=64):
    q, m = SPECIES[species]
    gy = gyro(q, m, kinetic_ev, B0)
    dt = gy["period"] / steps_per
    n = int(round(periods * steps_per))
    # velocity along +x: the force qv×B points to −y for q > 0, so the particle starts at y = +r_L (y = −r_L for q < 0) and the
    # centre of its circle sits at y = 0, where B = B₀
    sgn = 1.0 if q > 0 else -1.0
    t, x, v = boris([0.0, gy["rl"] * sgn, 0.0], np.array([gy["speed"], 0.0, 0.0]), q, m, gradient(B0, L), dt, n)
    return {"t": t, "x": x, "v": v, "drift": gradb_drift(q, m, kinetic_ev, B0, L), **gy, "dt": dt}


def mean_drift(t, x, period):
    """Drift velocity from the guiding centre: positions averaged over one gyro period, then a straight-line fit."""
    n = len(t)
    step = t[1] - t[0]
    w = max(2, int(round(period / step)))
    if n < 3 * w:
        return float("nan")
    ker = np.ones(w) / w
    gc = np.array([np.convolve(x[:, i], ker, mode="valid") for i in range(3)]).T
    tc = np.convolve(t, ker, mode="valid")
    return np.polyfit(tc, gc, 1)[0]


def run_mirror(species, kinetic_ev, B0, L, ratio, pitch_deg, bounces=2.0, steps_per=48):
    """Particle starting at z = 0, r = r_L (guiding centre on the axis), pitch angle α at the field minimum. The coils sit at
    |z| = L√(R_m − 1): a particle passing them escapes."""
    q, m = SPECIES[species]
    gy = gyro(q, m, kinetic_ev, B0)
    a = math.radians(pitch_deg)
    vp, vz = gy["speed"] * math.sin(a), gy["speed"] * math.cos(a)
    zmax = L * math.sqrt(ratio - 1.0)
    wb = vp / L if vp > 0 else 0.0
    tb = 2 * math.pi / wb if wb > 0 else float("inf")
    t_end = bounces * tb if math.isfinite(tb) else 3 * zmax / max(vz, 1e-30)
    t_end = min(t_end, 3 * zmax / max(abs(vz), 1e-30) + 2 * tb) if vz > 0 and not math.isfinite(tb) else t_end
    dt = gy["period"] / steps_per
    n = int(min(round(t_end / dt), 400000))
    sgn = 1.0 if q > 0 else -1.0
    t, x, v = boris([0.0, sgn * gy["rl"] * math.sin(a), 0.0], np.array([vp, 0.0, vz]), q, m, bottle(B0, L), dt, n, every=max(1, n // 6000),
                    stop=lambda xx, yy, zz: abs(zz) > zmax)
    escaped = bool(np.max(np.abs(x[:, 2])) > zmax * 0.999) if len(x) else False
    bz = B0 * (1 + x[:, 2] ** 2 / L ** 2)
    br = B0 * np.hypot(x[:, 0], x[:, 1]) * np.abs(x[:, 2]) / L ** 2
    bmag = np.hypot(bz, br)
    vpar = (v[:, 2] * bz + (v[:, 0] * x[:, 0] + v[:, 1] * x[:, 1]) / np.maximum(np.hypot(x[:, 0], x[:, 1]), 1e-300) * (-br)) / bmag
    vperp2 = np.maximum(np.sum(v * v, axis=1) - vpar ** 2, 0.0)
    mu = gy["gamma"] * m * vperp2 / (2 * bmag)
    return {"t": t, "x": x, "v": v, "mu": mu, "zmax": zmax, "escaped": escaped, "trapped_exact": math.sin(a) ** 2 > 1.0 / ratio,
            "zturn": L / math.tan(a) if a > 0 else float("inf"), "wb": wb, "tb": tb, "loss_cone": math.degrees(math.asin(math.sqrt(1.0 / ratio))),
            **gy, "dt": dt}


def bounce(t, z):
    """Bounce period from the crossings of z = 0 (two per period, linear interpolation) and the largest |z| between them."""
    cr = []
    for i in range(1, len(z)):
        if z[i - 1] == 0 or z[i - 1] * z[i] < 0:
            cr.append(t[i - 1] + (t[i] - t[i - 1]) * z[i - 1] / (z[i - 1] - z[i]) if z[i - 1] != z[i] else t[i - 1])
    cr = [c for c in cr if c > t[1]]
    period = 2 * float(np.mean(np.diff(cr))) if len(cr) >= 2 else float("nan")
    return period, float(np.max(np.abs(z)))


def turning_points(t, z):
    """Times where z reaches a local extreme (sign change of dz), refined by a parabola through three samples."""
    out = []
    for i in range(1, len(z) - 1):
        if (z[i] - z[i - 1]) * (z[i + 1] - z[i]) < 0:
            y0, y1, y2 = z[i - 1], z[i], z[i + 1]
            den = y0 - 2 * y1 + y2
            s = 0.5 * (y0 - y2) / den if den != 0 else 0.0
            out.append((t[i] + s * (t[1] - t[0]), y1 - 0.25 * (y0 - y2) * s))
    return out
