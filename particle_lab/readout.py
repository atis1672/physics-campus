"""Reading one collision as a detector does (Collisions and decays tab, pls-7): for every particle of the event, what the
detector measures, with its uncertainty; never the true values until the student asks for them.

What is measured, and how (formulas: Particle Data Group, Review of Particle Physics, "Kinematics" and "Passage of
particles through matter"; detector resolutions: typical values of this model, listed in RESOLUTIONS):

- charge and transverse momentum from the curvature of the track in the solenoid field, pT = 0.2998 B R (GeV, T, m),
  with s(pT)/pT = a pT (+) b; the angles are taken as measured exactly
- speed from the time of flight to a layer at R_TOF: t = L / (beta c), measured with s(t); beta and p are independent
  measurements, so m^2 = p^2 (1/beta^2 - 1) is a measurement too, with its uncertainty
- which particle types the time of flight allows: those whose expected time lies within 3 s of the measured one; when
  pi, K and p all fit, the answer is "cannot be told apart"
- energy in an electromagnetic calorimeter (electrons, photons) and a hadronic one behind it (pions, kaons, protons),
  s(E)/E = s/sqrt(E) (+) c, worse for hadrons; muons leave about a minimum-ionising signal and reach the muon chambers
- neutral particles leave no track; neutrinos leave nothing: only the missing transverse energy shows them

Limits: one barrel, no material between the layers, no showers that leak, no particle mis-reconstructed, no pile-up.
Production rates and the soft tracks are illustrative (see events.py)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from particle_lab.events import RECOIL, Detector
from particle_lab.particles import P

C_M_NS = 0.299792458                     # speed of light, m/ns
KAPPA = 0.299792458                      # pT (GeV) = KAPPA * B (T) * R (m)
R_TOF = 1.10                             # time-of-flight layer, m: the outer face of the tracker
R_ECAL = (1.10, 1.30)                    # electromagnetic calorimeter, m
R_HCAL = (1.30, 1.50)                    # hadronic calorimeter, m (Detector.r_cal = 1.5)
SIGMA_T = 0.080                          # time-of-flight resolution, ns
HCAL = (1.00, 0.05)                      # s(E)/E = 100 %/sqrt(E) (+) 5 %
MIP = {"ecal": 0.30, "hcal": 1.50}       # GeV a muon leaves in each calorimeter (most probable), spread 25 %
MU_STOP = 2.5                            # GeV/c: muons below this momentum stop in the hadronic calorimeter
HYPOTHESES = ("e-", "mu-", "pi-", "K-", "p")
NAME = {"e-": "e", "e+": "e", "mu-": "μ", "mu+": "μ", "pi-": "π", "pi+": "π", "K-": "K", "K+": "K", "p": "p", "gamma": "γ", "nu": "ν", "n": "n"}

def _c(x):                               # a number in a Turkish sentence
    return f"{x:g}".replace(".", ",")


RESOLUTIONS = [                          # (Turkish, English); the values are choices of this model, typical of collider detectors
    ("izleyici: σ(pT)/pT = a·pT ⊕ b, a = 3·10⁻⁴ /GeV, b = %0,8 (B = 2 T'de; ikisi de 2 T / B ile ölçeklenir)",
     "tracker: σ(pT)/pT = a·pT ⊕ b, a = 3·10⁻⁴ /GeV, b = 0.8 % at B = 2 T (both scale with 2 T / B)"),
    (f"uçuş süresi: σ(t) = {SIGMA_T * 1000:.0f} ps, R = {_c(R_TOF)} m'de", f"time of flight: σ(t) = {SIGMA_T * 1000:.0f} ps at R = {R_TOF:g} m"),
    ("EM kalorimetre: σ(E)/E = %5/√E ⊕ %0,7, R = 1,10 … 1,30 m", "electromagnetic calorimeter: σ(E)/E = 5 %/√E ⊕ 0.7 %, R = 1.10 … 1.30 m"),
    (f"hadronik kalorimetre: σ(E)/E = %{HCAL[0] * 100:.0f}/√E ⊕ %{HCAL[1] * 100:.0f}, R = 1,30 … 1,50 m",
     f"hadronic calorimeter: σ(E)/E = {HCAL[0] * 100:.0f} %/√E ⊕ {HCAL[1] * 100:.0f} %, R = 1.30 … 1.50 m"),
    (f"müonlar: kalorimetrelerde yaklaşık {_c(MIP['ecal'])} + {_c(MIP['hcal'])} GeV (%25 dağılım); müon odaları R = 2,6 m'de; {_c(MU_STOP)} GeV/c'nin altındaki müon hadronik kalorimetrede durur",
     f"muons: about {MIP['ecal']:g} + {MIP['hcal']:g} GeV in the calorimeters (25 % spread); muon chambers at R = 2.6 m; below {MU_STOP:g} GeV/c a muon stops in the hadronic calorimeter"),
    (f"eksik enine enerji: −(ölçülen bozunum ürünleri + ölçülen geri tepme); geri tepme çözünürlüğü bileşen başına {_c(RECOIL)} GeV",
     f"missing transverse energy: −(measured decay products + measured recoil); recoil resolution {RECOIL:g} GeV per component"),
]
FORMULAS = [
    "pT = 0.2998·B·R (GeV, T, m); p = pT·cosh η",
    "t = L/(βc), L = 2R·asin(R_TOF/2R)·cosh η; β = L/(c·t)",
    "m² = p²·(1/β² − 1); σ(m²)² = (2p(1/β² − 1)σp)² + (2p²σβ/β³)²",
    "m(1…n)² = (ΣE)² − |Σp|²; m_T² = 2·pT(μ)·E_T^miss·(1 − cos Δφ)",
]
SOURCES = "Particle Data Group, Review of Particle Physics: Kinematics; Passage of particles through matter; Particle detectors at accelerators"


@dataclass
class Reading:
    """What the detector says about one particle. Values None where that detector part saw nothing."""
    index: int
    main: bool                           # a product of the decay, not a soft track
    charge: int | None                   # None: no track
    pt: float | None = None
    pt_err: float | None = None
    p: float | None = None
    p_err: float | None = None
    eta: float = 0.0
    phi: float = 0.0
    beta: float | None = None
    beta_err: float | None = None
    m2: float | None = None
    m2_err: float | None = None
    e_ecal: float | None = None
    e_hcal: float | None = None
    e_err: float | None = None
    layer: str = ""                      # key of where it ended (texts "ro_<layer>")
    tof_allows: tuple = ()               # particle types (of HYPOTHESES) that the time of flight allows
    truth: str = ""                      # the true type, shown only on request
    true_p4: tuple = ()

    @property
    def mass(self):
        """(m, error) in GeV when m^2 is more than two of its errors above zero, else None (then only m^2 means something)."""
        if self.m2 is None or self.m2 <= 2 * self.m2_err:
            return None
        m = float(np.sqrt(self.m2))
        return m, float(self.m2_err / (2 * m))

    @property
    def energy(self):
        e = (self.e_ecal or 0.0) + (self.e_hcal or 0.0)
        return e if (self.e_ecal is not None or self.e_hcal is not None) else None


def _res(e, s, c):
    return np.hypot(s / np.sqrt(max(e, 1e-3)), c)


def reach(pt, eta, det: Detector, r):
    """Transverse path length (m) from the beam line to radius r, or None if the track curls up first or leaves along the beam."""
    rad = pt / (KAPPA * max(abs(det.b), 1e-9))
    if r >= 2 * rad:
        return None
    s = 2 * rad * np.arcsin(r / (2 * rad))
    return None if abs(s * np.sinh(eta)) > det.half_z else float(s)


def track_resolution(key: str, pt: float, e: float, det: Detector) -> float:
    """s(p)/p of a track as events.measure uses it: the tracker, for electrons the better of tracker and calorimeter."""
    s = np.hypot(det.res_a * pt * 2.0 / max(abs(det.b), 0.05), det.res_b * 2.0 / max(abs(det.b), 0.05))
    if key in ("e-", "e+"):
        s = min(s, _res(e, det.ecal_s, det.ecal_c))
    return float(s)


def read(key: str, p4, rng, det: Detector, index: int = 0, main: bool = True, measured=None) -> Reading:
    """Measure one particle of true four-vector p4 = (E, px, py, pz) in GeV. measured: the four-vector events.measure gave
    this particle in the run (a decay product); its momentum (photon: energy) is then used, so that the reading and the
    histogram show one measurement. The time of flight and the calorimeters of a track are measured here."""
    par = P[key]
    e, px, py, pz = (float(x) for x in p4)
    pt = float(np.hypot(px, py))
    ptot = float(np.sqrt(px * px + py * py + pz * pz))
    eta = float(np.arcsinh(pz / max(pt, 1e-12)))
    phi = float(np.arctan2(py, px))
    r = Reading(index, main, par.charge if par.charge else None, eta=eta, phi=phi, truth=key, true_p4=(e, px, py, pz))
    if key == "nu":
        r.layer = "invisible"
        return r
    if abs(eta) > det.eta_max:
        r.layer = "forward"
        return r
    s_tof = None
    if par.charge:
        if measured is not None:
            s = track_resolution(key, pt, e, det)
            r.pt = float(np.hypot(measured[1], measured[2]))
        else:
            s = np.hypot(det.res_a * pt * 2.0 / max(abs(det.b), 0.05), det.res_b * 2.0 / max(abs(det.b), 0.05))
            r.pt = pt * max(1 + s * rng.standard_normal(), 0.05)
        r.pt_err = s * r.pt
        r.p, r.p_err = r.pt * np.cosh(eta), s * r.pt * np.cosh(eta)
        s_tof = reach(pt, eta, det, R_TOF)
        if s_tof is None and measured is None:      # a track all the same: charge and pT are measured, nothing further out
            r.layer = "curled" if pt < KAPPA * abs(det.b) * R_TOF / 2 else "endcap"
            return r
    if par.charge and s_tof is not None:
        length = s_tof * np.cosh(eta)
        t_m = length / (ptot / e * C_M_NS) + SIGMA_T * rng.standard_normal()
        r.beta = length / (C_M_NS * t_m)
        r.beta_err = r.beta * SIGMA_T / t_m
        inv = 1 / r.beta ** 2 - 1
        r.m2 = r.p ** 2 * inv
        r.m2_err = float(np.hypot(2 * r.p * inv * r.p_err, 2 * r.p ** 2 * r.beta_err / r.beta ** 3))
        allowed = []
        for h in HYPOTHESES:
            mh = P[h].mass * 1e-3
            th = length / C_M_NS * np.sqrt(1 + mh * mh / r.p ** 2)
            dtdp = length / C_M_NS * (-mh * mh / r.p ** 3) / np.sqrt(1 + mh * mh / r.p ** 2)
            if abs(t_m - th) < 3 * np.hypot(SIGMA_T, dtdp * r.p_err):
                allowed.append(h)
        r.tof_allows = tuple(allowed)
    if key in ("e-", "e+", "gamma"):
        s = _res(e, det.ecal_s, det.ecal_c)
        if key == "gamma" and measured is not None:
            r.e_ecal = float(measured[0])
        else:
            r.e_ecal = e * max(1 + s * rng.standard_normal(), 0.0)
        r.e_err = s * e
        r.layer = "ecal"
    elif key in ("mu-", "mu+"):
        r.e_ecal = MIP["ecal"] * max(1 + 0.25 * rng.standard_normal(), 0.2)
        if ptot >= MU_STOP:
            r.e_hcal = MIP["hcal"] * max(1 + 0.25 * rng.standard_normal(), 0.2)
            r.layer = "muon"
        else:
            r.e_hcal = max(e - par.mass * 1e-3 - r.e_ecal, 0.0)
            r.layer = "hcal_mu"
        r.e_err = 0.25 * (r.e_ecal + r.e_hcal)
    else:                                             # pions, kaons, protons, neutrons: a hadronic shower
        dep = e - par.mass * 1e-3 if key in ("p", "n") else e   # a proton keeps its rest energy, a pion gives it up
        s = _res(dep, *HCAL)
        r.e_hcal, r.e_err = dep * max(1 + s * rng.standard_normal(), 0.0), s * dep
        r.layer = "hcal"
    return r


def momentum(reading: Reading):
    """Measured momentum vector (GeV/c): a track from pT and its direction, a photon from its energy; None if not measured."""
    if reading.pt is not None:
        pt = reading.pt
    elif reading.charge is None and reading.e_ecal is not None:
        pt = reading.e_ecal / np.cosh(reading.eta)
    else:
        return None
    return pt * np.cos(reading.phi), pt * np.sin(reading.phi), pt * np.sinh(reading.eta)


def guess_mass(key: str | None, reading: Reading) -> float:
    """Mass (GeV) to give a track in an invariant mass: the type guessed, else the pion's, 0 for a photon."""
    if reading.charge is None:
        return 0.0
    return P[key].mass * 1e-3 if key else P["pi+"].mass * 1e-3


def four_vector(reading: Reading, key: str | None = None):
    """Measured four-vector (GeV): tracks from their momentum and a mass hypothesis, photons from the calorimeter."""
    ct, st = 1 / np.cosh(reading.eta), np.tanh(reading.eta)
    if reading.charge is None:
        e = reading.energy or 0.0
        return np.array([e, e * ct * np.cos(reading.phi), e * ct * np.sin(reading.phi), e * st])
    m = guess_mass(key, reading)
    p = reading.p or 0.0
    return np.array([np.hypot(p, m), reading.pt * np.cos(reading.phi), reading.pt * np.sin(reading.phi), reading.pt * np.sinh(reading.eta)])


def invariant_mass(readings, keys=None):
    """(m, sigma) of the measured four-vectors summed; sigma from varying each measurement by its error (linear)."""
    keys = keys or [None] * len(readings)
    tot = sum(four_vector(r, k) for r, k in zip(readings, keys))
    m = float(np.sqrt(max(tot[0] ** 2 - tot[1:] @ tot[1:], 0)))
    var = 0.0
    for i, (r, k) in enumerate(zip(readings, keys)):
        q = Reading(**{**r.__dict__})
        if r.charge is None:
            if not r.e_err:
                continue
            q.e_ecal = (r.e_ecal or 0) + r.e_err
            q.e_hcal = r.e_hcal
        else:
            q.pt, q.p = r.pt + r.pt_err, r.p + r.p_err
        alt = sum(four_vector(x, kk) for x, kk in zip([q if j == i else rr for j, rr in enumerate(readings)], keys))
        var += (float(np.sqrt(max(alt[0] ** 2 - alt[1:] @ alt[1:], 0))) - m) ** 2
    return m, float(np.sqrt(var))


def missing_et(readings, parent_p4, rng):
    """Missing transverse energy (GeV, direction) from the decay products that were seen and the measured recoil of the
    rest of the collision (which balances the parent's transverse momentum)."""
    seen = np.zeros(2)
    for r in readings:
        if not r.main or r.layer in ("invisible", "forward"):
            continue
        v = four_vector(r)
        seen += v[1:3]
    recoil = -np.asarray(parent_p4[1:3], float) + RECOIL * rng.standard_normal(2)
    met = -(seen + recoil)
    return float(np.hypot(*met)), float(np.arctan2(met[1], met[0]))


def tof_limit(m_a: float, m_b: float, sigmas: float = 3.0, length: float = R_TOF, sigma_t: float = SIGMA_T) -> float:
    """Momentum (GeV/c) above which the time of flight over `length` tells masses m_a and m_b (GeV) apart by fewer than
    `sigmas` standard deviations (p >> m: dt = L (m_b^2 - m_a^2) / (2 p^2 c))."""
    return float(np.sqrt(length * abs(m_b ** 2 - m_a ** 2) / (2 * C_M_NS * sigmas * sigma_t)))


def verdict(r: Reading) -> str:
    """Text key of what the time of flight says (ro_v_*), with the names it allows."""
    if r.charge is None or r.beta is None:
        return "none"
    names = {NAME[h] for h in r.tof_allows}
    if not names:
        return "none_fits"
    if {"π", "K", "p"} <= names:
        return "hadrons_alike"
    return "allows"


# --------------------------------------------------------------------------------------------------------------- CSV
def _f(x, digits=6):
    return "" if x is None else f"{x:.{digits}g}"


def _head(proc, det, seed, extra):
    from lab_common.version import __version__
    lines = [f"# Physics Campus {__version__}, Particle Lab, Collisions and decays: {proc.label}",
             f"# field = {det.b:g} T, seed = {seed}", *extra,
             "# units: GeV, GeV/c, GeV/c^2, rad; resolutions and formulas: see the report (File -> Save report) or particle_lab/readout.py",
             "# toy production: rates are not cross sections; the detector is the model of this program"]
    return lines


def event_csv(readings, proc, det, seed, n, met, guesses=None, revealed=()) -> str:
    """The held event, one row per particle the detector saw; the true_ columns only for the particles whose answer was shown."""
    guesses = guesses or {}
    rows = _head(proc, det, seed, [f"# event = {n}, missing transverse energy = {met[0]:.6g} GeV, phi = {met[1]:.6g} rad",
                                    "# true_* columns are the generator's values, filled only for particles whose answer was shown"])
    rows.append("particle,from_decay,charge,pt,pt_err,p,p_err,px,py,pz,eta,phi,beta,beta_err,m2,m2_err,e_em,e_had,e_err,ended,tof_fits,guess,"
                "true_type,true_e,true_px,true_py,true_pz")
    for r in readings:
        show = r.index in revealed
        tru = [r.truth, *(f"{x:.6g}" for x in r.true_p4)] if show else ["", "", "", "", ""]
        mom = momentum(r) or (None, None, None)
        rows.append(",".join([str(r.index), "1" if r.main else "0", "" if r.charge is None or r.pt is None else f"{r.charge:+d}", _f(r.pt), _f(r.pt_err), _f(r.p), _f(r.p_err),
                              *(_f(x) for x in mom), f"{r.eta:.6g}", f"{r.phi:.6g}", _f(r.beta), _f(r.beta_err), _f(r.m2), _f(r.m2_err), _f(r.e_ecal), _f(r.e_hcal), _f(r.e_err),
                              r.layer, " ".join(r.tof_allows), guesses.get(r.index, ""), *tru]))
    return "\n".join(rows) + "\n"


def run_csv(run) -> str:
    """All accepted events kept by the run (at most events.KEEP): the measured decay products, the measured mass (m_T for W),
    and the missing transverse energy."""
    from particle_lab.events import KEEP
    proc = run.proc
    what = "transverse mass" if proc.mt else "invariant mass"
    rows = _head(proc, run.det, run.seed, [f"# collisions = {run.n}, accepted = {run.accepted}, events written = {run.kept_n} (at most {KEEP})",
                                            f"# mass column = measured {what} of the decay products; the neutrino (W) is not measured: only the met columns show it",
                                            "# true_signal = 1 for the decay looked for, 0 for background (generator's value)"])
    rows.append("event,particle,px,py,pz,e,mass,met,met_phi,true_signal")
    for ev, got, m, met, sig in run.kept:
        for k in range(len(ev)):
            et, ph = float(np.hypot(*met[k])), float(np.arctan2(met[k][1], met[k][0]))
            for j, d in enumerate(proc.daughters):
                if d == "nu":
                    continue
                q = got[k, j]
                rows.append(f"{ev[k]},{d},{q[1]:.6g},{q[2]:.6g},{q[3]:.6g},{q[0]:.6g},{m[k]:.6g},{et:.6g},{ph:.6g},{int(sig[k])}")
    return "\n".join(rows) + "\n"
