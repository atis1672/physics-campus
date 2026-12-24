"""Gamma-ray spectra in a NaI(Tl) and an HPGe detector: a photon Monte Carlo in a cylindrical crystal, the energy
deposited in each decay, the detector resolution, a peak fit and the efficiency.

Photons from a point source on the axis of the crystal (distance d from the front face) are followed through the
crystal: photoelectric absorption (with the escape of K X-rays of Ge and I), Compton scattering (angles from
Klein-Nishina) and pair production (the two 511 keV photons are followed). Coherent (Rayleigh) scattering changes neither
the energy nor, at these energies, the direction much, so it is left out of the tracking. The electrons give their energy where they are
made. All photons of one decay are followed together, so true coincidence summing (the 2505 keV sum peak of Co-60, the
511 + 1275 keV sum of Na-22) comes out by itself. The energy of each decay is then smeared with the resolution of the
detector: NaI FWHM/E = 7 % at 662 keV, going as 1/sqrt(E); HPGe FWHM^2 = W_e^2 + 2.355^2 F eps E + (c E)^2 with
typical values (W_e = 0.8 keV, F = 0.1, eps = 2.96 eV, c = 5.8e-4), giving 0.92 keV at 122 keV and 1.85 keV at 1332 keV.

Data: partial coefficients of Na, I and Ge, tabulated from 10 keV to 3 MeV: photoelectric absorption from Kissel's
calculations (Scofield's theory, as in XCOM and EPDL97), incoherent scattering from Hubbell et al., J. Phys. Chem. Ref.
Data 4, 471 (1975), coherent scattering from EPDL97 (Cullen, Hubbell & Kissel 1997), all read from xraylib 4.3 (Schoonjans
et al., Spectrochim. Acta B 66, 776 (2011)) by a tool outside the program. Above 1 MeV the photoelectric part is
c1/E + c2/E^3 fitted to 600-999 keV, the incoherent part Klein-Nishina times Z/A; pair production in the nuclear field
from Maximon's near-threshold formula, J. Res. NBS 72B, 79 (1968), without Coulomb correction. Up to 1.25 MeV the parts add
up to the NIST X-Ray Mass Attenuation Coefficients (Hubbell & Seltzer) within 0.15 %; at 2-3 MeV they are up to 2.5 % below
it for iodine (missing Coulomb correction and triplet production). NaI by mass fractions (Bragg's rule). Lines and
intensities: ENSDF via NNDC. K X-rays: energies and fluorescence yields from the X-Ray Data Booklet, K shares from the
photoelectric jump at the edge.
Left out: Rayleigh scattering, electron escape and bremsstrahlung, the dead layer and the hole of a
coaxial HPGe, the source holder, a lead shield and its backscatter peak, angular correlation, dead time and pile-up."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

ME = 510.99895                          # keV
NA = 0.6022141                          # Avogadro / 1e24
RE2 = 0.07940788                        # r_e^2 in barn

# ------------------------------------------------------------------ NIST X-ray mass attenuation coefficients (MeV, cm2/g)
_E = "0.01 0.015 0.02 0.03 0.04 0.05 0.06 0.08 0.1 0.15 0.2 0.3 0.4 0.5 0.6 0.8 1 1.25 1.5 2 3 4 5 6 8 10 15 20"
_NA = ("15.57 4.694 2.057 .7197 .3969 .2804 .2268 .1796 .1585 .1335 .1199 .1029 .09185 .08372 .07736 .06788 .06100 .05454 .04968 .04282 "
       ".03487 .03037 .02753 .02559 .02319 .02181 .02023 .01970")
_I_E = "0.01 0.015 0.02 0.03 0.0331694 0.03316941 0.04 0.05 0.06 0.08 0.1 0.15 0.2 0.3 0.4 0.5 0.6 0.8 1 1.25 1.5 2 3 4 5 6 8 10 15 20"
_I = ("162.6 55.12 25.43 8.561 6.553 35.82 22.10 12.32 7.579 3.510 1.942 .6978 .3663 .1771 .1217 .09701 .08313 .06749 .05841 .05111 "
      ".04647 .04124 .03716 .03607 .03608 .03655 .03815 .04002 .04455 .04823")
_GE_E = "0.01 0.0111031 0.01110311 0.015 0.02 0.03 0.04 0.05 0.06 0.08 0.1 0.15 0.2 0.3 0.4 0.5 0.6 0.8 1 1.25 1.5 2 3 4 5 6 8 10 15 20"
_GE = ("37.42 28.11 198.1 91.52 42.22 13.85 6.207 3.335 2.023 .9501 .5550 .2491 .1661 .1131 .09327 .08212 .07452 .06426 .05727 .05101 "
       ".04657 .04086 .03524 .03275 .03158 .03107 .03103 .03156 .03340 .03528")


def _tab(e, m):
    return np.array(e.split(), float) * 1000.0, np.array(m.split(), float)        # keV


# ------------------------------------------------ partial coefficients (keV, cm2/g): photoelectric, incoherent, coherent
_NA_P = (
         "10 12 15 17.5 20 25 30 35 40 45 50 55 60 70 80 90 100 120 150 175 200 250 300 350 400 450 500 600 662 700 "
         "800 900 1000 1100 1173 1250 1333 1460 1500 1750 2000 2500 3000",
         "15.02 8.602 4.317 2.67 1.756 0.8677 0.4855 0.2962 0.1927 0.1318 0.09371 0.0688 0.05187 0.03141 0.02033 "
         "0.01385 0.009825 0.00543 0.002638 0.001609 0.001053 0.0005233 0.0002999 0.0001898 0.0001292 9.298e-05 "
         "6.989e-05 4.359e-05 3.42e-05 2.993e-05 2.203e-05 1.708e-05 1.371e-05 1.136e-05 1.006e-05 8.952e-06 7.989e-06 "
         "6.846e-06 6.548e-06 5.142e-06 4.232e-06 3.134e-06 2.498e-06",
         "0.1101 0.12 0.13 0.1356 0.1397 0.1452 0.1484 0.1502 0.1509 0.151 0.1506 0.1499 0.1489 0.1466 0.144 0.1413 "
         "0.1386 0.1334 0.1262 0.121 0.1162 0.1081 0.1015 0.09585 0.09105 0.08689 0.08322 0.07701 0.07374 0.07191 "
         "0.06769 0.06403 0.06085 0.05805 0.0562 0.05441 0.05262 0.05016 0.04944 0.04546 0.04217 0.03703 0.03316",
         "0.4409 0.3413 0.247 0.1968 0.1612 0.1147 0.08598 0.06675 0.05325 0.04343 0.03607 0.03042 0.026 0.01962 "
         "0.01533 0.0123 0.01009 0.007134 0.004642 0.003439 0.002648 0.001708 0.001191 0.0008772 0.0006727 0.0005322 "
         "0.0004315 0.0002999 0.0002465 0.0002205 0.0001689 0.0001334 0.0001081 8.933e-05 7.856e-05 6.918e-05 "
         "6.083e-05 5.071e-05 4.804e-05 3.529e-05 2.702e-05 1.729e-05 1.201e-05")
_I_P = (
         "10 12 15 17.5 20 25 30 33.1694 33.16941 35 40 45 50 55 60 70 80 90 100 120 150 175 200 250 300 350 400 450 "
         "500 600 662 700 800 900 1000 1100 1173 1250 1333 1460 1500 1750 2000 2500 3000",
         "159.7 97.43 53.2 34.75 24.04 12.86 7.717 5.809 35.08 30.5 21.5 15.75 11.87 9.156 7.208 4.705 3.24 2.325 "
         "1.725 1.026 0.5419 0.3487 0.2383 0.1269 0.07649 0.05029 0.03525 0.02596 0.01988 0.01274 0.0101 0.008885 "
         "0.006597 0.005132 0.00414 0.00345 0.003067 0.00274 0.002454 0.002114 0.002025 0.001601 0.001325 0.0009887 "
         "0.0007916",
         "0.05955 0.06686 0.07578 0.08166 0.08646 0.09383 0.09908 0.1016 0.1016 0.1029 0.1057 0.1078 0.1093 0.1104 "
         "0.111 0.1116 0.1115 0.1109 0.11 0.1076 0.1036 0.1003 0.09709 0.09129 0.08627 0.08192 0.07811 0.07474 0.07175 "
         "0.06663 0.06388 0.06234 0.05875 0.05564 0.05295 0.05057 0.04901 0.04749 0.04593 0.04378 0.04315 0.03968 "
         "0.03681 0.03232 0.02895",
         "2.798 2.335 1.843 1.546 1.312 0.9703 0.7456 0.6429 0.6429 0.5936 0.4859 0.4063 0.3452 0.2968 0.2577 0.1992 "
         "0.1585 0.1291 0.1073 0.0778 0.0522 0.03946 0.03087 0.02035 0.0144 0.01073 0.008295 0.006604 0.005382 "
         "0.003771 0.00311 0.002787 0.002143 0.001693 0.001372 0.001134 0.0009968 0.0008778 0.0007719 0.0006434 "
         "0.0006096 0.0004479 0.0003429 0.0002195 0.0001524")
_GE_P = (
         "10 11.1031 11.10311 12 15 17.5 20 25 30 35 40 45 50 55 60 70 80 90 100 120 150 175 200 250 300 350 400 450 "
         "500 600 662 700 800 900 1000 1100 1173 1250 1333 1460 1500 1750 2000 2500 3000",
         "35.72 26.6 196.7 161.3 90.43 59.76 41.45 22.32 13.36 8.597 5.844 4.147 3.045 2.298 1.775 1.122 0.7518 0.5273 "
         "0.3836 0.221 0.1125 0.07067 0.04734 0.02442 0.01438 0.009281 0.006413 0.004669 0.003543 0.002239 0.001766 "
         "0.001549 0.001144 0.000888 0.0007141 0.0005932 0.0005261 0.0004691 0.0004193 0.00036 0.0003446 0.0002714 "
         "0.0002239 0.0001664 0.0001328",
         "0.07117 0.0762 0.07621 0.07996 0.09051 0.09729 0.1027 0.1107 0.1161 0.1199 0.1224 0.1239 0.1249 0.1253 "
         "0.1254 0.125 0.1239 0.1226 0.121 0.1177 0.1126 0.1085 0.1048 0.09806 0.09233 0.08744 0.08321 0.0795 0.07623 "
         "0.07065 0.06769 0.06604 0.0622 0.05886 0.05597 0.05342 0.05173 0.0501 0.04846 0.04619 0.04552 0.04186 "
         "0.03883 0.0341 0.03054",
         "1.636 1.444 1.444 1.312 0.9881 0.8084 0.6769 0.4973 0.3805 0.2993 0.2412 0.1985 0.1664 0.1418 0.1224 0.09407 "
         "0.0747 0.06081 0.05046 0.03634 0.02408 0.01804 0.014 0.009143 0.006434 0.00477 0.003676 0.002919 0.002373 "
         "0.001656 0.001363 0.001221 0.0009367 0.0007401 0.0005995 0.0004954 0.0004357 0.0003837 0.0003374 0.0002812 "
         "0.0002664 0.0001957 0.0001499 9.592e-05 6.661e-05")


def _ptab(t):
    return tuple(np.array(c.split(), float) for c in t)        # energies keV, photoelectric, incoherent, coherent


@dataclass(frozen=True)
class Crystal:
    key: str
    name: tuple                         # Turkish, English
    rho: float                          # g/cm3
    radius: float                       # cm
    height: float                       # cm
    za: float                           # Z/A for Klein-Nishina
    x0: float                           # radiation length, g/cm2 (pair production above 20 MeV is not needed here)
    parts: tuple                        # ((mass fraction, (energies keV, mu/rho)), ...): NIST totals
    elems: tuple                        # ((mass fraction, name, Z, A, partial table), ...)
    kx: tuple                           # K X-ray lines that can escape: (mass fraction of photoabsorption weight, edge keV, X-ray keV, omega_K, K share)


NAI = Crystal("nai", ("NaI(Tl) 3″×3″", "NaI(Tl) 3″×3″"), 3.667, 3.81, 7.62, 0.42697, 9.49,
              ((0.15337, _tab(_E, _NA)), (0.84663, _tab(_I_E, _I))),
              ((0.15337, "Na", 11, 22.98977, _ptab(_NA_P)), (0.84663, "I", 53, 126.90447, _ptab(_I_P))),
              (("I", 33.169, 28.61, 0.882, 1 - 5.809 / 35.08),))
HPGE = Crystal("hpge", ("HPGe 60×60 mm", "HPGe 60×60 mm"), 5.323, 3.0, 6.0, 0.44059, 12.25,
               ((1.0, _tab(_GE_E, _GE)),), ((1.0, "Ge", 32, 72.630, _ptab(_GE_P)),),
               (("Ge", 11.103, 9.886, 0.535, 1 - 26.6 / 196.7),))
CRYSTALS = {c.key: c for c in (NAI, HPGE)}


def klein_nishina(e_kev, za):
    """Compton mass attenuation coefficient (cm2/g) on free electrons."""
    a = np.maximum(np.asarray(e_kev, float), 0.1) / ME
    l2 = np.log1p(2 * a)
    s = (1 + a) / a ** 2 * (2 * (1 + a) / (1 + 2 * a) - l2 / a) + l2 / (2 * a) - (1 + 3 * a) / (1 + 2 * a) ** 2
    return NA * 2 * np.pi * RE2 * za * np.where(a < 0.002, 4 / 3 * (1 - 2 * a), s)


def mu_total(cr: Crystal, e_kev):
    """NIST total mass attenuation coefficient (cm2/g), log-log interpolation; an edge is two energies a hair apart, so the
    interpolation keeps the jump."""
    e = np.atleast_1d(np.asarray(e_kev, float))
    out = np.zeros_like(e)
    for w, (te, tm) in cr.parts:
        val = np.exp(np.interp(np.log(np.clip(e, te[0], te[-1])), np.log(te), np.log(tm)))
        out += w * np.where(e < te[0], tm[0] * (te[0] / np.maximum(e, 1e-3)) ** 3, val)
    return out


def pair_nuclear(e_kev, z, a):
    """Pair production in the nuclear field, cm2/g: Maximon's near-threshold expansion of the Bethe-Heitler cross section
    (J. Res. NBS 72B, 79 (1968), eq. for k < 4 mc^2), no Coulomb or screening correction; zero below 1022 keV."""
    k = np.maximum(np.atleast_1d(np.asarray(e_kev, float)) / ME, 2.0)
    eps = (2 * k - 4) / (2 + k + 2 * np.sqrt(2 * k))
    s = 2 * np.pi / 3 * RE2 / 137.035999 * z * z * ((k - 2) / k) ** 3 * (1 + eps / 2 + 23 * eps ** 2 / 40 + 11 * eps ** 3 / 60
                                                                       + 29 * eps ** 4 / 960)
    return NA * s / a


def _loglog(e, te, tv):
    return np.exp(np.interp(np.log(np.clip(e, te[0], te[-1])), np.log(te), np.log(tv)))


def element_partials(el, e_kev):
    """(photoelectric, incoherent, coherent, pair) of one element (an entry of Crystal.elems), cm2/g."""
    _w, _name, z, a, (te, pe, inc, coh) = el
    e = np.atleast_1d(np.asarray(e_kev, float))
    low = e < te[0]
    p = np.where(low, pe[0] * (te[0] / np.maximum(e, 1e-3)) ** 3, _loglog(e, te, pe))
    return p, _loglog(e, te, inc), _loglog(e, te, coh), pair_nuclear(e, z, a)


def partials(cr: Crystal, e_kev):
    """(photoelectric, Compton, pair) mass attenuation coefficients of the crystal, cm2/g, without coherent scattering."""
    e = np.atleast_1d(np.asarray(e_kev, float))
    out = np.zeros((3, len(e)))
    for el in cr.elems:
        p, i, _c, pr = element_partials(el, e)
        out += el[0] * np.array([p, i, pr])
    return out[0], out[1], out[2]


def mu_track(cr: Crystal, e_kev):
    """What the photons are followed with: photoelectric + incoherent + pair, cm2/g (coherent left out)."""
    return sum(partials(cr, e_kev))


def mu_coherent(cr: Crystal, e_kev):
    return sum(el[0] * element_partials(el, e_kev)[2] for el in cr.elems)


# ------------------------------------------------------------------------------------------------------ sources
# branches of one decay: (probability, photon energies in keV); "ann" stands for a positron that annihilates in the source
# (two 511 keV photons in opposite directions). Lines and intensities from ENSDF via NNDC; small branches left out.
SOURCES = {
    "Cs-137": ((0.851, (661.657,)), (0.0563, (32.06,)), (0.0134, (36.4,))),
    "Co-60": ((0.9988, (1173.228, 1332.492)),),
    "Na-22": ((0.903, (1274.537, "ann")), (0.097, (1274.537,))),
    "Am-241": ((0.359, (59.541,)),),
    "K-40": ((0.1066, (1460.82,)),),
    "Ba-133": ((0.6205, (356.013,)), (0.1833, (302.851,)), (0.0894, (383.849,)), (0.0716, (276.399,)), (0.3331, (80.998,))),
}
LINES = {   # the lines a source shows, keV: intensity per decay (for the efficiency)
    "Cs-137": {661.657: 0.851}, "Co-60": {1173.228: 0.9985, 1332.492: 0.999826}, "Na-22": {511.0: 1.807, 1274.537: 0.9994},
    "Am-241": {59.541: 0.359}, "K-40": {1460.82: 0.1066}, "Ba-133": {80.998: 0.3331, 276.399: 0.0716, 302.851: 0.1833, 356.013: 0.6205, 383.849: 0.0894},
}
INDEPENDENT = ("Ba-133",)              # its cascades are not followed: each line is drawn alone (no summing)


def fwhm(cr: Crystal, e_kev):
    """Resolution of the detector (keV FWHM)."""
    e = np.asarray(e_kev, float)
    if cr.key == "nai":
        return 0.07 * 661.657 * np.sqrt(np.maximum(e, 1e-3) / 661.657)
    return np.sqrt(0.8 ** 2 + 2.355 ** 2 * 0.1 * 2.96e-3 * e + (5.8e-4 * e) ** 2)


def compton_edge(e_kev):
    """Largest energy a Compton electron can get from a photon of energy e (keV)."""
    e = np.asarray(e_kev, float)
    return e * 2 * e / ME / (1 + 2 * e / ME)


def backscatter(e_kev):
    """Energy of a photon scattered back through 180° (keV)."""
    e = np.asarray(e_kev, float)
    return e / (1 + 2 * e / ME)


# ----------------------------------------------------------------------------------------------------- transport
def _exit_distance(p, u, r, h):
    """Distance from points p (inside) along unit vectors u to the surface of the cylinder 0 <= z <= h, x^2 + y^2 <= r^2."""
    big = 1e9
    uz = u[:, 2]
    with np.errstate(divide="ignore", invalid="ignore"):
        tz = np.where(uz > 0, (h - p[:, 2]) / uz, np.where(uz < 0, -p[:, 2] / uz, big))
        a = u[:, 0] ** 2 + u[:, 1] ** 2
        b = p[:, 0] * u[:, 0] + p[:, 1] * u[:, 1]
        c = p[:, 0] ** 2 + p[:, 1] ** 2 - r * r
        disc = np.maximum(b * b - a * c, 0.0)
        tr = np.where(a > 1e-14, (-b + np.sqrt(disc)) / a, big)
    return np.maximum(np.minimum(tz, tr), 0.0)


def cone(cr: Crystal, distance_cm: float) -> float:
    """Cosine of the widest ray from a point source on the axis, distance_cm in front of the face, that enters the crystal
    (every such ray enters through the front face)."""
    d = max(float(distance_cm), 1e-3)
    return d / np.hypot(d, cr.radius)


def solid_angle_fraction(cr: Crystal, distance_cm: float) -> float:
    """Omega / 4 pi of the front face seen from the source."""
    return (1 - cone(cr, distance_cm)) / 2


def _entry(d, cr: Crystal, n, rng):
    """n rays from the source drawn isotropically inside the cone of the front face: entry points and directions."""
    c0 = cone(cr, d)
    cos_t = 1 - rng.random(n) * (1 - c0)
    phi = 2 * np.pi * rng.random(n)
    s = np.sqrt(np.maximum(1 - cos_t ** 2, 0.0))
    u = np.column_stack([s * np.cos(phi), s * np.sin(phi), cos_t])
    rho = np.minimum(d * s / cos_t, cr.radius * (1 - 1e-12))
    p = np.column_stack([rho * np.cos(phi), rho * np.sin(phi), np.zeros(n)])
    return p, u


def _rotate(u, cos_t, phi):
    """New direction at polar angle acos(cos_t) and azimuth phi around u."""
    s = np.sqrt(np.maximum(1 - cos_t ** 2, 0.0))
    ux, uy, uz = u[:, 0], u[:, 1], u[:, 2]
    out = np.empty_like(u)
    near = np.abs(uz) > 0.99999
    den = np.sqrt(np.maximum(1 - uz * uz, 1e-30))
    cp, sp = np.cos(phi), np.sin(phi)
    out[:, 0] = np.where(near, s * cp, s * (ux * uz * cp - uy * sp) / den + ux * cos_t)
    out[:, 1] = np.where(near, s * sp, s * (uy * uz * cp + ux * sp) / den + uy * cos_t)
    out[:, 2] = np.where(near, np.sign(uz) * cos_t, -s * cp * den + uz * cos_t)
    return out / np.linalg.norm(out, axis=1)[:, None]


def _klein_nishina_sample(e, rng):
    """Energy of the scattered photon (keV) for photons of energy e (keV): Kahn's rejection method."""
    k = e / ME
    out = np.empty_like(e)
    todo = np.arange(len(e))
    while len(todo):
        kk = k[todo]
        r1, r2, r3 = rng.random((3, len(todo)))
        first = r1 <= (1 + 2 * kk) / (9 + 2 * kk)
        x = np.where(first, 1 + 2 * kk * r2, (1 + 2 * kk) / (1 + 2 * kk * r2))       # x = E / E'
        cos_t = 1 - (x - 1) / kk
        acc = np.where(first, r3 <= 4 * (1 / x - 1 / x ** 2), r3 <= 0.5 * (cos_t ** 2 + 1 / x))
        out[todo[acc]] = e[todo][acc] / x[acc]
        todo = todo[~acc]
    return out


@dataclass
class Spectrum:
    edges: np.ndarray                   # keV, bin edges
    counts: np.ndarray                  # counts per bin (Poisson)
    deposits: np.ndarray                # energy deposited in each simulated decay that left something, keV (before smearing)
    decays: int                         # decays simulated
    weight: float                       # Omega / 4 pi of the front face
    scale: float                        # real decays / simulated decays (1: every decay of the measurement was simulated)


CAP = 600_000                          # most photons followed in one spectrum; beyond it fewer decays are simulated and scaled


def top_energy(source: str) -> float:
    """Upper end of the energy axis: above the largest line, room for the sum of a cascade."""
    lines = [float(e) for _p, ph in SOURCES[source] for e in ph if e != "ann"]
    most = max(sum(float(e) if e != "ann" else ME for e in ph) for _p, ph in SOURCES[source])
    return 1.12 * max(max(lines), most if source not in INDEPENDENT else 0.0, 100.0)


def simulate(source: str, crystal: str, distance_cm: float, rng, activity_bq: float = 37000.0, live_s: float = 600.0,
             bin_kev: float | None = None, cap: int = CAP) -> Spectrum:
    """Spectrum of `source` measured `live_s` seconds with `crystal` (key) at `distance_cm` from the front face. Every
    photon of every decay goes into the cone of the front face with probability Omega/4pi (an annihilation pair: 2 Omega/4pi,
    only one of the two can reach the crystal); photons of the same decay that both get in are summed. When more than
    `cap` photons would have to be followed, fewer decays are simulated and the histogram is scaled (with Poisson counts)."""
    cr = CRYSTALS[crystal]
    d = max(float(distance_cm), 0.01)
    w = solid_angle_fraction(cr, d)
    branches = SOURCES[source]
    decays = int(round(activity_bq * live_s))
    per_decay = sum(p * sum(2 * w if e == "ann" else w for e in ph) for p, ph in branches)
    sim = max(1, min(decays, int(cap / max(per_decay, 1e-12))))
    owner, e0 = [], []
    if source in INDEPENDENT:                         # each line alone, by its intensity: no cascade is followed
        for p, ph in branches:
            for e in ph:
                m = rng.binomial(sim, p * w)
                owner.append(rng.integers(0, 2 ** 62, m))         # each photon its own decay
                e0.append(np.full(m, float(e)))
    else:
        u = rng.random(sim)
        cum = np.cumsum([p for p, _ph in branches])
        for j, (_p, ph) in enumerate(branches):
            idx = np.nonzero((u >= (cum[j - 1] if j else 0.0)) & (u < cum[j]))[0]
            for e in ph:
                pin = 2 * w if e == "ann" else w
                hit = idx[rng.random(len(idx)) < pin]
                owner.append(hit)
                e0.append(np.full(len(hit), ME if e == "ann" else float(e)))
    owner = np.concatenate(owner) if owner else np.zeros(0, np.int64)
    e0 = np.concatenate(e0) if e0 else np.zeros(0)
    keys, inv = np.unique(owner, return_inverse=True)
    deposit = np.zeros(len(keys))
    p, u = _entry(d, cr, len(e0), rng)
    _transport(cr, p, u, e0, inv, deposit, rng)
    deps = deposit[deposit > 0]
    smear = deps + rng.normal(0.0, 1.0, len(deps)) * fwhm(cr, deps) / 2.3548
    step = bin_kev or (1.0 if cr.key == "nai" else 0.25)
    edges = np.arange(0.0, top_energy(source) + step, step)
    h, _ = np.histogram(smear, bins=edges)
    scale = decays / sim
    counts = h if sim == decays else rng.poisson(h * scale)
    return Spectrum(edges, counts, deps, sim, w, scale)


def _transport(cr: Crystal, p, u, e, owner, deposit, rng, depth=0):
    """Follow photons (positions p, directions u, energies e keV) inside the crystal; add the energy left to deposit[owner]."""
    while len(e):
        mu = mu_track(cr, e) * cr.rho
        s = -np.log(1 - rng.random(len(e))) / mu
        out = _exit_distance(p, u, cr.radius, cr.height)
        stay = s < out
        p, u, e, owner, s = p[stay], u[stay], e[stay], owner[stay], s[stay]
        if not len(e):
            return
        p = p + u * s[:, None]
        pe, co, pa = partials(cr, e)
        tot = pe + co + pa
        r = rng.random(len(e)) * tot
        is_pe = r < pe
        is_co = (r >= pe) & (r < pe + co)
        is_pa = r >= pe + co
        new_p, new_u, new_e, new_o = [], [], [], []
        # photoelectric: all to the electron, unless a K X-ray escapes from it
        if np.any(is_pe):
            ee, oo, pp = e[is_pe], owner[is_pe], p[is_pe]
            left = ee.copy()
            for _name, edge, kx, omega, kshare in cr.kx:
                share = _kshare_weight(cr, _name, ee)
                fluor = (ee > edge) & (rng.random(len(ee)) < share * kshare * omega)
                if np.any(fluor):
                    left[fluor] -= kx
                    ct = 2 * rng.random(fluor.sum()) - 1
                    ph = 2 * np.pi * rng.random(fluor.sum())
                    sn = np.sqrt(1 - ct * ct)
                    new_p.append(pp[fluor])
                    new_u.append(np.column_stack([sn * np.cos(ph), sn * np.sin(ph), ct]))
                    new_e.append(np.full(fluor.sum(), kx))
                    new_o.append(oo[fluor])
            np.add.at(deposit, oo, left)
        # Compton
        if np.any(is_co):
            ee = e[is_co]
            es = _klein_nishina_sample(ee, rng)
            np.add.at(deposit, owner[is_co], ee - es)
            cos_t = np.clip(1 - ME * (1 / es - 1 / ee), -1, 1)
            new_p.append(p[is_co])
            new_u.append(_rotate(u[is_co], cos_t, 2 * np.pi * rng.random(len(ee))))
            new_e.append(es)
            new_o.append(owner[is_co])
        # pair production: kinetic energy left where it is made, two 511 keV photons back to back
        if np.any(is_pa):
            ee, oo, pp = e[is_pa], owner[is_pa], p[is_pa]
            np.add.at(deposit, oo, ee - 2 * ME)
            ct = 2 * rng.random(len(ee)) - 1
            ph = 2 * np.pi * rng.random(len(ee))
            sn = np.sqrt(1 - ct * ct)
            d1 = np.column_stack([sn * np.cos(ph), sn * np.sin(ph), ct])
            new_p += [pp, pp]
            new_u += [d1, -d1]
            new_e += [np.full(len(ee), ME), np.full(len(ee), ME)]
            new_o += [oo, oo]
        if not new_e:
            return
        p, u, e, owner = np.concatenate(new_p), np.concatenate(new_u), np.concatenate(new_e), np.concatenate(new_o)
        keep = e > 1.0                                   # below 1 keV the photon is absorbed where it is
        np.add.at(deposit, owner[~keep], e[~keep])
        p, u, e, owner = p[keep], u[keep], e[keep], owner[keep]


def _kshare_weight(cr: Crystal, name, e):
    """Share of photoabsorption that happens on this element (by its partial photoelectric coefficient)."""
    if len(cr.elems) == 1:
        return np.ones_like(e)
    tot = np.zeros_like(e)
    this = np.zeros_like(e)
    for el in cr.elems:
        val = el[0] * element_partials(el, e)[0]
        tot += val
        if el[1] == name:
            this = val
    return this / np.maximum(tot, 1e-30)


# --------------------------------------------------------------------------------------------------------- analysis
def peak_fit(edges, counts, center, half_width, near=None):
    """Gaussian on a straight background in center ± half_width (keV), weighted least squares (Poisson). Returns dict with
    centroid, fwhm, net area and their errors, chi2 and dof; raises ValueError when there is no peak, or when near is given
    and the centroid is further than near from center."""
    from scipy.optimize import curve_fit
    x = 0.5 * (edges[1:] + edges[:-1])
    m = (x > center - half_width) & (x < center + half_width)
    if m.sum() < 8:
        raise ValueError("fewer than 8 channels in the window")
    xs, ys = x[m], counts[m].astype(float)
    step = float(edges[1] - edges[0])
    b0 = float(np.mean(np.concatenate([ys[:3], ys[-3:]])))
    a0 = max(float(ys.max()) - b0, 1.0)
    s0 = max(half_width / 4, step)
    c0 = float(xs[np.argmax(ys)])

    def f(xx, a, c, s, b, k):
        return a * np.exp(-0.5 * ((xx - c) / s) ** 2) + b + k * (xx - center)
    sig = np.sqrt(np.maximum(ys, 1.0))
    import warnings
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p, cov = curve_fit(f, xs, ys, p0=[a0, c0, s0, b0, 0.0], sigma=sig, absolute_sigma=True, maxfev=20000)
    except RuntimeError as exc:
        raise ValueError(str(exc)) from None
    if not np.all(np.isfinite(cov)):
        raise ValueError("the fit did not converge")
    a, c, s, b, k = p
    s = abs(s)
    if a <= 0 or not (xs[0] < c < xs[-1]) or near is not None and abs(c - center) > near:
        raise ValueError("no peak in the window")
    area = a * s * np.sqrt(2 * np.pi) / step
    da, ds = np.sqrt(cov[0, 0]), np.sqrt(cov[2, 2])
    dsa = cov[0, 2]
    d_area = np.sqrt(2 * np.pi) / step * np.sqrt((s * da) ** 2 + (a * ds) ** 2 + 2 * a * s * dsa)
    chi2 = float(np.sum(((ys - f(xs, *p)) / sig) ** 2))
    return {"centroid": float(c), "d_centroid": float(np.sqrt(cov[1, 1])), "fwhm": float(2.3548 * s), "d_fwhm": float(2.3548 * ds),
            "area": float(area), "d_area": float(d_area), "chi2": chi2, "dof": int(m.sum() - 5)}


def find_peaks(edges, counts, n_max=8, min_sigma=5.0, crystal=None):
    """Simple peak search: channels that stand above a smoothed background by min_sigma; returns peak energies (keV)
    with the largest first."""
    x = 0.5 * (edges[1:] + edges[:-1])
    y = counts.astype(float)
    step = float(edges[1] - edges[0])
    w = max(int(round((8.0 if crystal is None or crystal.key == "hpge" else 40.0) / step)), 3)
    from scipy.ndimage import uniform_filter1d, minimum_filter1d
    base = uniform_filter1d(minimum_filter1d(y, size=4 * w + 1), size=4 * w + 1)
    signif = (y - base) / np.sqrt(np.maximum(base, 1.0))
    peaks = []
    for i in np.argsort(signif)[::-1]:
        if signif[i] < min_sigma or len(peaks) >= n_max:
            break
        if all(abs(x[i] - q) > 3 * w * step for q in peaks):
            peaks.append(float(x[i]))
    return peaks


def read_gamma(path, limit: int = 65536):
    """A gamma spectrum from a text or CSV file: either energy (keV) and counts on each line, or counts alone (one per
    channel, then energy = channel). Same separators as particle_lab.decay.read_spectrum. Returns (edges, counts, calibrated)."""
    from pathlib import Path

    from lab_common.measure import MeasureError, number
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    xs, ys, single = [], [], None
    for i, line in enumerate(text.splitlines()):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "\t" in line:
            parts = line.split("\t")
        elif ";" in line:
            parts = line.split(";")
        elif "," in line and ("." in line or len(line.split()) == 1) and line.count(",") >= 1 and not (line.count(",") == 1 and len(line.split(",")[1]) <= 2 and single):
            parts = line.split(",")
        else:
            parts = line.split()
        parts = [q.strip() for q in parts if q.strip()]
        try:
            vals = [number(q) for q in parts[:2]]
            if any(v is None for v in vals) or not vals:
                raise MeasureError("m_bad_line")
        except (MeasureError, IndexError):
            if not xs and not any(ch.isdigit() for ch in line):
                continue
            raise ValueError(f"line {i + 1}: {line[:40]}") from None
        one = len(vals) == 1
        if single is None:
            single = one
        elif single != one:
            raise ValueError(f"line {i + 1}: one column here, two above (or the other way)")
        if one:
            xs.append(float(len(xs)))
            ys.append(vals[0])
        else:
            xs.append(vals[0])
            ys.append(vals[1])
        if any(v < 0 for v in ys[-1:]):
            raise ValueError(f"line {i + 1}: negative counts")
        if len(xs) > limit:
            raise ValueError(f"more than {limit} channels")
    if len(xs) < 16:
        raise ValueError("fewer than 16 channels")
    x, y = np.array(xs), np.array(ys)
    o = np.argsort(x)
    x, y = x[o], y[o]
    step = float(np.median(np.diff(x)))
    if step <= 0:
        raise ValueError("two lines with the same energy")
    edges = np.concatenate([x - step / 2, [x[-1] + step / 2]])
    return edges, y, not single


def fit_line(cr: Crystal, edges, counts, line):
    """peak_fit at a known line: window ± 1.3 FWHM of the detector, centroid within half a FWHM of the line."""
    w = float(fwhm(cr, line))
    return peak_fit(edges, counts, line, max(1.3 * w, 6 * float(edges[1] - edges[0])), near=0.5 * w)


def narrow_beam_fraction(cr: Crystal, e_kev):
    """Fraction of a narrow beam along the axis that interacts in the crystal (coherent scattering not counted):
    1 - exp(-mu rho h)."""
    return 1 - np.exp(-mu_track(cr, e_kev) * cr.rho * cr.height)
