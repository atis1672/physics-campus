"""TURNA: a reference design of a general-purpose detector at a collider, made for teaching, and what follows from it.

The design (layers, radii, materials, point resolutions) is a set of choices of this program, in the range of the barrel of
collider detectors; it is not a real detector. What is worked out from it is calculation:
- material in front of the calorimeter, in radiation lengths, against eta (thickness / sin(theta));
- the resolution of a track: a least-squares fit of a circle (parabola y = y0 + phi r + kappa r^2 / 2) to the hits, with the
  hit errors and the correlated multiple scattering in every layer in the covariance matrix (Highland/Lynch-Dahl theta0);
  sigma(pT)/pT = sigma(kappa)/kappa, kappa = 0.3 B / pT; and the impact parameter error sigma(d0) = sigma(y0);
- electromagnetic showers: the gamma-function profile of PDG (b = 0.5, t_max = ln(E/Ec) + C), the energy that leaks out
  behind the crystals; hadron showers: t_max = 0.2 ln E + 0.7 (lambda), 95 % within t_max + lambda_att, lambda_att = E^0.3,
  turned into a gamma-function profile with the same maximum and the same 95 % depth;
- the momentum a muon needs to reach the muon system (mean ionisation loss through every layer);
- time of flight: the time difference of two masses over the curved path, in units of the timing resolution.
Materials: PDG Atomic and Nuclear Properties. Formulas: PDG Review of Particle Physics, "Passage of particles through matter";
R. L. Gluckstern, Nucl. Instrum. Meth. 24 (1963) 381 (curvature from N points); the hadron-shower depth formulas as given in
J. Stachel's Heidelberg lecture notes "Detectors in nuclear and particle physics" (2015), section 9.1."""
from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np
from scipy.optimize import brentq
from scipy.special import gammainc

C_M_NS = 0.299792458
KAPPA = 0.299792458                       # pT (GeV) = KAPPA * B (T) * R (m)

# name: density g/cm3, X0 cm, lambda_I cm, critical energy of electrons MeV, Moliere radius cm, minimum dE/dx MeV/cm (PDG)
MATERIALS = {
    "be": (1.848, 35.28, 42.10, None, None, 2.948),
    "si": (2.329, 9.370, 46.52, 40.19, 4.944, 3.876),
    "al": (2.699, 8.897, 39.70, None, None, 4.358),
    "pbwo4": (8.300, 0.8903, 20.27, 9.64, 1.959, 10.20),
    "fe": (7.874, 1.757, 16.77, 21.68, 1.719, 11.43),
    "scint": (1.060, 41.31, 77.07, None, None, 2.052),
}
STEEL_MM, SCINT_MM = 20.0, 4.0            # one period of the hadronic calorimeter: 20 mm steel, 4 mm plastic scintillator


def sampling(prop: int) -> float:
    """X0 (prop 1) or lambda (prop 2) in cm of the steel/scintillator stack: thicknesses add up in units of each."""
    t = STEEL_MM + SCINT_MM
    return t / (STEEL_MM / MATERIALS["fe"][prop] + SCINT_MM / MATERIALS["scint"][prop])


@dataclass
class Layer:
    key: str                  # name shown in the table
    system: str               # pipe | pixel | strip | tof | ecal | coil | hcal | muon
    r: float                  # inner radius, m
    dr: float                 # thickness, m (thin layers: the silicon and its share of support, as x/X0 below)
    material: str
    x_x0: float | None = None   # fraction of a radiation length at normal incidence, when given (thin layers)
    sigma_um: float = 0.0       # point resolution in r-phi, micrometres (0: not a measuring layer)

    @property
    def x0(self) -> float:
        if self.x_x0 is not None:
            return self.x_x0
        x = sampling(1) if self.material == "hcal" else MATERIALS[self.material][1]
        return self.dr * 100 / x

    @property
    def lam(self) -> float:
        if self.x_x0 is not None:                      # thin layer: its lambda share from the ratio X0/lambda of its material
            m = MATERIALS[self.material]
            return self.x_x0 * m[1] / m[2]
        lam = sampling(2) if self.material == "hcal" else MATERIALS[self.material][2]
        return self.dr * 100 / lam


B_FIELD = 2.0
ETA_MAX = 1.6
R_TOF = 1.10
SIGMA_T_PS = 80.0
ECAL_STOCH, ECAL_CONST = 0.05, 0.007      # sigma(E)/E of the crystals: 5 %/sqrt(E) (+) 0.7 %, choices (as the Events tab)
HCAL_STOCH, HCAL_CONST = 1.00, 0.05       # 100 %/sqrt(E) (+) 5 %


def turna(b: float = B_FIELD, sig_pix: float = 10.0, sig_strip: float = 25.0, x_layer: float = 0.010, r_out: float = 1.00,
          n_strip: int = 6, ecal_x0: float | None = None, hcal_lam: float | None = None) -> list[Layer]:
    """The layers of TURNA, inner to outer. Defaults are the reference design; the arguments change one choice each."""
    pix = (0.03, 0.06, 0.10, 0.15)
    strips = np.linspace(0.25, r_out, n_strip) if n_strip > 1 else np.array([r_out])
    L = [Layer("beam pipe", "pipe", 0.025, 0.0008, "be", 0.0008 * 100 / MATERIALS["be"][1])]
    L += [Layer(f"P{i + 1}", "pixel", r, 0.0003, "si", x_layer, sig_pix) for i, r in enumerate(pix)]
    L += [Layer(f"S{i + 1}", "strip", float(r), 0.0003, "si", x_layer, sig_strip) for i, r in enumerate(strips)]
    r_tof = max(R_TOF, r_out + 0.05)
    L.append(Layer("TOF", "tof", r_tof, 0.02, "si", 0.03))
    ecal = 0.23 if ecal_x0 is None else ecal_x0 * MATERIALS["pbwo4"][1] / 100
    r_e = r_tof + 0.05
    L.append(Layer("ECAL PbWO4", "ecal", r_e, ecal, "pbwo4"))
    r_c = r_e + ecal + 0.04
    L.append(Layer("solenoid", "coil", r_c, 0.10, "al"))
    hcal = 1.40 if hcal_lam is None else hcal_lam * sampling(2) / 100
    r_h = r_c + 0.10 + 0.08
    L.append(Layer("HCAL steel/scint.", "hcal", r_h, hcal, "hcal"))
    r_m = r_h + hcal + 0.20
    for i in range(3):                                   # muon stations in the iron of the return yoke (0.30 m iron before each but the first)
        if i:
            L.append(Layer(f"yoke {i}", "yoke", r_m + 0.70 * i - 0.40, 0.30, "fe"))
        L.append(Layer(f"M{i + 1}", "muon", r_m + 0.70 * i, 0.05, "al", 0.02))
    return L


def budget(layers, eta, systems=("pipe", "pixel", "strip", "tof")):
    """x/X0 crossed in the given systems at pseudorapidity eta (path through a barrel layer: x / sin(theta) = x cosh(eta))."""
    return sum(l.x0 for l in layers if l.system in systems) * np.cosh(np.asarray(eta, float))


def lambda_to(layers, eta, upto="hcal"):
    """Interaction lengths from the beam line to the outer face of `upto`."""
    tot, out = 0.0, 0.0
    for l in layers:
        tot += l.lam
        if l.system == upto:
            out = tot
    return out * np.cosh(np.asarray(eta, float))


def theta0(x_path, p, mass, x_log=None):
    """Width of the projected multiple-scattering angle (rad) after x_path radiation lengths: 13.6 MeV/(beta c p) sqrt(x) (1 + 0.038 ln(x/beta^2)).
    x_log: the thickness used in the logarithm (for one of many thin layers: the whole stack; layer by layer the logarithm
    would shrink the scattering of each thin layer and the sum would come out too small)."""
    beta = p / math.hypot(p, mass)
    return 0.0136 / (beta * p) * math.sqrt(x_path) * (1 + 0.038 * math.log((x_path if x_log is None else x_log) / beta ** 2))


def track_fit(layers, pt, eta=0.0, b=B_FIELD, mass=0.13957, scatter=True, hits=True):
    """Covariance of (y0, phi, kappa) from the hits; returns (sigma(pT)/pT, sigma(d0) in micrometres, sigma(kappa) in 1/m)."""
    meas = [l for l in layers if l.sigma_um > 0]
    r = np.array([l.r for l in meas])
    sig = np.array([l.sigma_um for l in meas]) * 1e-6 if hits else np.full(len(meas), 1e-9)
    V = np.diag(sig ** 2)
    if scatter:
        p = pt * math.cosh(eta)
        inner = [l for l in layers if l.r < r.max()]
        x_all = sum(l.x0 for l in inner) * math.cosh(eta)
        for l in inner:
            th = theta0(l.x0 * math.cosh(eta), p, mass, x_all) * math.cosh(eta)   # change of the transverse direction: theta0 / sin(theta)
            d = np.clip(r - l.r, 0, None)
            V += th ** 2 * np.outer(d, d)
    A = np.column_stack([np.ones_like(r), r, r * r / 2])
    C = np.linalg.inv(A.T @ np.linalg.solve(V, A))
    kappa = KAPPA * b / pt
    return float(np.sqrt(C[2, 2]) / kappa), float(np.sqrt(C[0, 0]) * 1e6), float(np.sqrt(C[2, 2]))


def resolution_terms(layers, b=B_FIELD, eta=0.0):
    """(a, b) of sigma(pT)/pT = a pT (+) b: a from the hits alone (1/GeV), b from scattering alone, for a fast pion at 10 GeV/c."""
    a = track_fit(layers, 1.0, eta, b, scatter=False)[0]
    bb = track_fit(layers, 10.0, eta, b, mass=0.0, hits=False)[0]
    return a, bb


def gluckstern(n: int, length: float, sigma: float) -> float:
    """sigma(kappa) for n equally spaced points of error sigma over a lever arm `length` (the large-n form sqrt(720/(n+4)) sigma / L^2)."""
    return math.sqrt(720.0 / (n + 4)) * sigma / length ** 2


def gluckstern_exact(n: int, length: float, sigma: float) -> float:
    """sigma(kappa) for exactly n equally spaced points: sigma / L^2 sqrt(720 (n-1)^3 / ((n-2) n (n+1) (n+2)))."""
    return sigma / length ** 2 * math.sqrt(720.0 * (n - 1) ** 3 / ((n - 2) * n * (n + 1) * (n + 2)))


# ---------------------------------------------------------------------------------------------------------- showers
B_EM = 0.5


def em_tmax(e_gev, ec_mev, photon=False):
    v = np.log(np.asarray(e_gev, float) * 1000 / ec_mev) + (0.5 if photon else -0.5)
    return float(v) if np.ndim(v) == 0 else v


def em_contained(depth_x0, e_gev, ec_mev, photon=False):
    """Fraction of the energy of an electromagnetic shower inside `depth_x0` radiation lengths (gamma-function profile)."""
    a = B_EM * np.maximum(em_tmax(e_gev, ec_mev, photon), 0.0) + 1
    return gammainc(a, B_EM * np.asarray(depth_x0, float))


def em_profile(t, e_gev, ec_mev, photon=False):
    """dE/dt in GeV per radiation length."""
    from scipy.special import gammaln
    a = B_EM * max(em_tmax(e_gev, ec_mev, photon), 0.0) + 1
    t = np.maximum(np.asarray(t, float), 1e-9)
    return e_gev * B_EM * np.exp((a - 1) * np.log(B_EM * t) - B_EM * t - gammaln(a))


def had_tmax(e_gev):
    return 0.2 * math.log(e_gev) + 0.7


def had_l95(e_gev):
    return had_tmax(e_gev) + e_gev ** 0.3


def _had_shape(e_gev):
    """Gamma-function (a, b) with its maximum at t_max and 95 % of the energy before t_max + lambda_att."""
    tm, l95 = had_tmax(max(e_gev, 1.0)), had_l95(max(e_gev, 1.0))
    a = brentq(lambda a: gammainc(a, (a - 1) / tm * l95) - 0.95, 1.0001, 200.0)
    return a, (a - 1) / tm


def had_contained(depth_lam, e_gev):
    if np.ndim(e_gev):
        return np.array([float(had_contained(depth_lam, e)) for e in np.asarray(e_gev, float)])
    a, b = _had_shape(e_gev)
    return gammainc(a, b * np.asarray(depth_lam, float))


def had_profile(t, e_gev):
    from scipy.special import gammaln
    a, b = _had_shape(e_gev)
    t = np.maximum(np.asarray(t, float), 1e-9)
    return e_gev * b * np.exp((a - 1) * np.log(b * t) - b * t - gammaln(a))


# 98 % of the energy, ATLAS Tile calorimeter (steel and scintillator) test beam, pions up to 180 GeV: depth = a ln(E/GeV) + b in
# lambda, a and b fitted by T. Carli, C. Helsens, A. Henriques Correia, C. Solans Sanchez, "Containment and resolution of
# hadronic showers at the FCC", CERN note (2018), arXiv:1604.01415, table 2 ("mean" includes the tails, "peak" does not)
TILE_98 = {"mean": (0.95, 4.7), "peak": (0.74, 4.2)}
TILE_MAX_GEV = 180.0
# The simple profile above is shorter than this measurement at every energy of the test beam: 98 % within 3.7 λ against 5.9 (peak)
# to 6.9 λ (mean) at 10 GeV, 5.6 against 7.1–8.4 at 50 GeV, 7.9 against 8.0–9.6 at 180 GeV. It understates the leakage; the depth
# of a calorimeter is to be taken from tile_98. TURNA's 8.7 λ (1.40 m of HCAL: a choice, not a result of the profile) hold 98 % up
# to 66 GeV by the mean fit, and at 180 GeV by the peak fit.


def tile_98(e_gev, which="mean"):
    a, b = TILE_98[which]
    return a * np.log(np.asarray(e_gev, float)) + b


def depth_for(fraction, e_gev, em=True, ec_mev=9.64, photon=False):
    """Depth (X0 for em, lambda for hadrons) that holds `fraction` of the shower."""
    f = (lambda d: float(em_contained(d, e_gev, ec_mev, photon)) - fraction) if em else (lambda d: float(had_contained(d, e_gev)) - fraction)
    return brentq(f, 1e-3, 200.0)


def resolution(e, stoch, const):
    return np.hypot(stoch / np.sqrt(np.asarray(e, float)), const)


# ---------------------------------------------------------------------------------------------------------- muons and time of flight
def _loss_per_cm(material, t_mev):
    """Mean ionisation loss of a muon of kinetic energy t (MeV) per cm, from matter.heavy_loss; PbWO4 (not in that table):
    lead's curve scaled so that its minimum is PDG's 1.229 MeV cm2/g; the hadron calorimeter: steel and scintillator by thickness."""
    from particle_lab import matter as M
    if material == "pbwo4":
        grid = np.geomspace(50, 1e5, 400)
        scale = 1.229 / float(M.heavy_loss(grid, "mu-", "pb").min())
        return float(M.heavy_loss(t_mev, "mu-", "pb")) * scale * MATERIALS["pbwo4"][0]
    if material == "hcal":
        return (STEEL_MM * _loss_per_cm("fe", t_mev) + SCINT_MM * _loss_per_cm("scint", t_mev)) / (STEEL_MM + SCINT_MM)
    key = {"scint": "plastic", "be": "al"}.get(material, material)
    rho = MATERIALS[material][0]
    return float(M.heavy_loss(t_mev, "mu-", key)) * rho


def muon_reach(layers, eta=0.0, upto="M1"):
    """Smallest momentum (GeV/c) at which a muon gets out of the material before the layer named `upto`: the mean loss is
    taken back from the outer layer to the beam line, starting from a muon that arrives with no energy to spare (1 MeV)."""
    m = 105.658
    t = 1.0
    stop = next(i for i, l in enumerate(layers) if l.key == upto)
    for l in reversed(layers[:stop]):
        path = l.dr * 100 * math.cosh(eta)
        if l.x_x0 is not None:
            path = l.x_x0 * MATERIALS[l.material][1] * math.cosh(eta)
        n = max(4, int(path / 0.5))
        for _ in range(n):                                   # going outward means losing energy: going back in, add it
            t += _loss_per_cm(l.material, t) * path / n
    e = t + m
    return math.sqrt(e * e - m * m) / 1000


def path_to(r, pt, eta, b=B_FIELD):
    """Length (m) of the helix from the beam line to radius r, or None if the track curls up before it."""
    rad = pt / (KAPPA * b)
    if r >= 2 * rad:
        return None
    return 2 * rad * math.asin(r / (2 * rad)) * math.cosh(eta)


def tof_separation(p, m1, m2, r=R_TOF, sigma_ps=SIGMA_T_PS, eta=0.0, b=B_FIELD):
    """Time difference of masses m1 and m2 (GeV) of the same momentum p at radius r, in units of sigma_t; None if it curls."""
    pt = p / math.cosh(eta)
    L = path_to(r, pt, eta, b)
    if L is None:
        return None
    t = [L / (C_M_NS * p / math.hypot(p, m)) for m in (m1, m2)]
    return abs(t[0] - t[1]) / (sigma_ps / 1000)


def table(layers, eta=0.0):
    """Rows: name, system, radius (m), thickness (m), x/X0, lambda, point resolution (um)."""
    return [[l.key, l.system, round(l.r, 4), round(l.dr, 4), round(l.x0 * math.cosh(eta), 5), round(l.lam * math.cosh(eta), 5), l.sigma_um] for l in layers]


__all__ = ["Layer", "turna", "budget", "lambda_to", "track_fit", "resolution_terms", "gluckstern", "em_contained", "em_profile",
           "had_contained", "had_profile", "depth_for", "muon_reach", "tof_separation", "replace"]
