"""Materials and the energy loss, scattering and attenuation of particles in them (MeV, cm).

Sources: density, Z/A, radiation and nuclear interaction lengths: PDG "Atomic and nuclear properties of materials"; density
effect: Sternheimer, Berger & Seltzer (1984); photon attenuation: NIST X-Ray Mass Attenuation Coefficients (Hubbell & Seltzer),
split into photoelectric absorption (Kissel), incoherent scattering (Hubbell et al. 1975) and coherent scattering (EPDL97),
read with xraylib 4.3 by a tool outside the program; pair production is the rest of the NIST total above 1.022 MeV, at
least Maximon's near-threshold formula (1968).
Charged particles: Bethe formula with density effect and a restricted loss (harder knocks make their own electrons), below
about 1 MeV per nucleon bent towards the measured maximum; electrons: Berger-Seltzer / Moller."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from particle_lab.particles import CHARGE, ID, MASS, ME, P, beta_gamma, nucleons

K2 = 0.1535375             # 2 pi N_A r_e^2 m_e c^2, MeV cm2/g


@dataclass(frozen=True)
class Material:
    key: str
    rho: float             # g/cm3
    za: float              # Z/A
    z: float               # effective Z (for bremsstrahlung screening)
    i_ev: float            # mean excitation energy
    x0: float              # radiation length, g/cm2
    lam: float             # nuclear interaction length, g/cm2
    dens: tuple            # Sternheimer C, x0, x1, a, m
    n: float = 1.0         # refractive index (Cherenkov light), 1 = not transparent
    color: tuple = (90, 110, 140)
    low: float = 1.0       # height of the stopping-power maximum relative to water


_E = "0.01 0.015 0.02 0.03 0.04 0.05 0.06 0.08 0.1 0.15 0.2 0.3 0.4 0.5 0.6 0.8 1 1.25 1.5 2 3 4 5 6 8 10 15 20"
_MU = {
    "water": "5.329 1.673 .8096 .3756 .2683 .2269 .2059 .1837 .1707 .1505 .1370 .1186 .1061 .09687 .08956 .07865 .07072 .06323 .05754 .04942 .03969 .03403 .03031 .02770 .02429 .02219 .01941 .01813",
    "air": "5.120 1.614 .7779 .3538 .2485 .2080 .1875 .1662 .1541 .1356 .1233 .1067 .09549 .08712 .08055 .07074 .06358 .05687 .05175 .04447 .03581 .03079 .02751 .02522 .02225 .02045 .01810 .01705",
    "plastic": "2.219 .7738 .4363 .2640 .2183 .1986 .1870 .1725 .1624 .1448 .1322 .1147 .1027 .09379 .08672 .07615 .06847 .06123 .05573 .04777 .03822 .03261 .02889 .02626 .02278 .02060 .01763 .01620",
    "al": "26.23 7.955 3.441 1.128 .5685 .3681 .2778 .2018 .1704 .1378 .1223 .1042 .09276 .08445 .07802 .06841 .06146 .05496 .05006 .04324 .03541 .03106 .02836 .02655 .02437 .02318 .02195 .02168",
    "si": "33.89 10.34 4.464 1.436 .7012 .4385 .3207 .2228 .1835 .1448 .1275 .1082 .09614 .08748 .08077 .07082 .06361 .05688 .05183 .04480 .03678 .03240 .02967 .02788 .02574 .02462 .02352 .02338",
    "fe": "170.6 57.08 25.68 8.176 3.629 1.958 1.205 .5952 .3717 .1964 .1460 .1099 .09400 .08414 .07704 .06699 .05995 .05350 .04883 .04265 .03621 .03312 .03146 .03057 .02991 .02994 .03092 .03224",
}
_PB_E = "0.01 .0130352 .01303521 .015 .0152 .01520001 .0158608 .01586081 .02 .03 .04 .05 .06 .08 .0880045 .08800451 .1 .15 .2 .3 .4 .5 .6 .8 1 1.25 1.5 2 3 4 5 6 8 10 15 20"
_PB = "130.6 67.01 162.1 111.6 107.8 148.5 134.4 154.8 86.36 30.32 14.36 8.041 5.021 2.419 1.910 7.683 5.549 2.014 .9985 .4031 .2323 .1614 .1248 .0887 .07102 .05876 .05222 .04606 .04234 .04197 .04272 .04391 .04675 .04972 .05658 .06206"

# partial coefficients on the same energies as the totals above (cm2/g): photoelectric, incoherent, coherent
_PART = {
"air": (
    "4.766 1.335 0.5348 0.1451 0.05704 0.02755 0.01517 0.005912 0.002846 0.0007603 0.0003026 8.602e-05 3.698e-05 "
    "1.998e-05 1.246e-05 6.294e-06 3.895e-06 2.533e-06 1.847e-06 1.188e-06 6.983e-07 4.991e-07 3.902e-07 3.21e-07 "
    "2.377e-07 1.89e-07 1.253e-07 9.375e-08",
    "0.1316 0.1471 0.1556 0.1625 0.1632 0.1614 0.1586 0.1523 0.146 0.1324 0.1217 0.1061 0.09511 0.08688 0.08039 "
    "0.07064 0.0635 0.05677 0.05158 0.044 0.0346 0.02885 0.02491 0.02201 0.018 0.01533 0.01134 0.009094",
    "0.2223 0.1314 0.08752 0.04619 0.02828 0.01906 0.0137 0.008028 0.005254 0.002396 0.001361 0.0006096 0.0003438 "
    "0.0002203 0.0001531 8.619e-05 5.516e-05 3.53e-05 2.452e-05 1.379e-05 6.129e-06 3.448e-06 2.206e-06 1.532e-06 "
    "8.619e-07 5.516e-07 2.452e-07 1.379e-07"),
"water": (
    "4.944 1.369 0.5439 0.1458 0.05679 0.02725 0.01493 0.00577 0.002762 0.0007308 0.0002888 8.159e-05 3.493e-05 "
    "1.884e-05 1.173e-05 5.917e-06 3.655e-06 2.371e-06 1.726e-06 1.108e-06 6.498e-07 4.641e-07 3.626e-07 "
    "2.983e-07 2.208e-07 1.756e-07 1.163e-07 8.706e-08",
    "0.155 0.1699 0.1774 0.1829 0.1827 0.1803 0.177 0.1697 0.1626 0.1474 0.1353 0.1179 0.1058 0.09663 0.08939 "
    "0.07856 0.07062 0.06313 0.05736 0.04893 0.03848 0.03208 0.0277 0.02448 0.02002 0.01704 0.01261 0.01011",
    "0.2305 0.1333 0.08856 0.04694 0.02874 0.01936 0.01392 0.008165 0.005349 0.002442 0.001388 0.0006215 "
    "0.0003506 0.0002247 0.0001561 8.79e-05 5.626e-05 3.6e-05 2.5e-05 1.406e-05 6.251e-06 3.516e-06 2.25e-06 "
    "1.563e-06 8.79e-07 5.626e-07 2.5e-07 1.406e-07"),
"plastic": (
    "1.915 0.5154 0.2008 0.05265 0.02023 0.009618 0.005232 0.002002 0.0009515 0.0002497 9.813e-05 2.749e-05 "
    "1.173e-05 6.31e-06 3.924e-06 1.977e-06 1.219e-06 7.897e-07 5.741e-07 3.68e-07 2.155e-07 1.538e-07 1.201e-07 "
    "9.88e-08 7.312e-08 5.813e-08 3.852e-08 2.882e-08",
    "0.1525 0.1675 0.1753 0.1801 0.1791 0.1762 0.1727 0.1652 0.158 0.143 0.1313 0.1143 0.1025 0.09364 0.08662 "
    "0.0761 0.0684 0.06115 0.05556 0.0474 0.03727 0.03108 0.02683 0.02371 0.01939 0.01651 0.01221 0.009795",
    "0.1514 0.09119 0.06028 0.03128 0.019 0.01273 0.009107 0.005302 0.003453 0.001564 0.0008857 0.0003957 "
    "0.000223 0.0001429 9.926e-05 5.585e-05 3.574e-05 2.287e-05 1.589e-05 8.935e-06 3.971e-06 2.234e-06 1.43e-06 "
    "9.928e-07 5.585e-07 3.574e-07 1.589e-07 8.935e-08"),
"al": (
    "25.56 7.515 3.1 0.8724 0.3504 0.1718 0.09564 0.03783 0.0184 0.004993 0.002002 0.0005742 0.000248 0.0001344 "
    "8.401e-05 4.252e-05 2.645e-05 1.729e-05 1.265e-05 8.179e-06 4.829e-06 3.459e-06 2.706e-06 2.228e-06 1.65e-06 "
    "1.313e-06 8.702e-07 6.513e-07",
    "0.1058 0.1265 0.1371 0.1464 0.1494 0.1496 0.1483 0.1439 0.1388 0.1267 0.1168 0.1021 0.09162 0.08374 0.07754 "
    "0.06814 0.06126 0.05477 0.04977 0.04246 0.03339 0.02784 0.02404 0.02125 0.01737 0.01479 0.01094 0.008777",
    "0.5513 0.3136 0.2046 0.1096 0.06858 0.04678 0.03386 0.02005 0.01323 0.006122 0.003504 0.00158 0.0008934 "
    "0.0005732 0.0003986 0.0002245 0.0001437 9.198e-05 6.387e-05 3.593e-05 1.597e-05 8.982e-06 5.748e-06 "
    "3.992e-06 2.245e-06 1.437e-06 6.387e-07 3.593e-07"),
"si": (
    "33.15 9.849 4.089 1.161 0.4687 0.2307 0.1288 0.05121 0.02498 0.006806 0.002736 0.0007881 0.0003409 0.0001849 "
    "0.0001156 5.854e-05 3.643e-05 2.381e-05 1.742e-05 1.127e-05 6.655e-06 4.766e-06 3.729e-06 3.07e-06 2.274e-06 "
    "1.809e-06 1.199e-06 8.976e-07",
    "0.1076 0.1289 0.1402 0.1501 0.1534 0.1538 0.1526 0.1483 0.1432 0.1309 0.1207 0.1055 0.09475 0.08663 0.08019 "
    "0.0705 0.06338 0.05667 0.05149 0.04393 0.03455 0.02881 0.02487 0.02198 0.01798 0.01531 0.01132 0.009081",
    "0.6223 0.3585 0.2341 0.1255 0.07886 0.05399 0.03917 0.02324 0.01537 0.007125 0.004085 0.001844 0.001043 "
    "0.0006697 0.0004657 0.0002625 0.000168 0.0001075 7.466e-05 4.199e-05 1.866e-05 1.05e-05 6.719e-06 4.666e-06 "
    "2.625e-06 1.68e-06 7.466e-07 4.199e-07"),
"fe": (
    "169.4 56.24 25.05 7.764 3.316 1.697 0.9776 0.406 0.2044 0.05861 0.02433 0.007265 0.003209 0.001762 0.00111 "
    "0.0005651 0.0003522 0.0002309 0.0001694 0.0001098 6.505e-05 4.664e-05 3.652e-05 3.007e-05 2.228e-05 "
    "1.773e-05 1.175e-05 8.798e-06",
    "0.08541 0.1047 0.1162 0.1286 0.1338 0.1355 0.1355 0.1332 0.1296 0.12 0.1114 0.09788 0.0881 0.08065 0.07472 "
    "0.06575 0.05912 0.05287 0.04805 0.041 0.03225 0.0269 0.02323 0.02053 0.01679 0.01429 0.01057 0.008481",
    "1.201 0.7458 0.517 0.2849 0.1795 0.1244 0.09178 0.05604 0.03768 0.01781 0.01033 0.004728 0.002694 0.001736 "
    "0.00121 0.0006834 0.0004374 0.0002799 0.0001944 0.0001093 4.86e-05 2.733e-05 1.749e-05 1.215e-05 6.834e-06 "
    "4.374e-06 1.944e-06 1.093e-06"),
"pb": (
    "125.6 63.22 157.9 108.2 104.6 145 131.4 151.4 83.97 28.86 13.35 7.293 4.432 2.013 1.548 7.318 5.237 1.815 "
    "0.8464 0.2929 0.1417 0.08258 0.05406 0.02871 0.01824 0.01226 0.009155 0.006078 0.003676 0.002659 0.00209 "
    "0.001725 0.001282 0.001021 0.0006776 0.0005074",
    "0.0454 0.05439 0.05444 0.0592 0.05963 0.05968 0.06108 0.06113 0.06897 0.08228 0.09019 0.09478 0.09734 "
    "0.09923 0.09928 0.09928 0.09894 0.09484 0.08966 0.08036 0.0731 0.06734 0.06263 0.05537 0.04988 0.04468 "
    "0.04065 0.03472 0.02735 0.02282 0.01971 0.01743 0.01426 0.01214 0.008982 0.007206",
    "4.982 3.857 3.851 3.308 3.261 3.256 3.104 3.1 2.338 1.377 0.9201 0.6546 0.49 0.3078 0.2633 0.2632 0.2127 "
    "0.1049 0.06261 0.02988 0.01746 0.01143 0.00806 0.004621 0.002958 0.001893 0.001314 0.0007394 0.0003286 "
    "0.0001848 0.0001183 8.215e-05 4.621e-05 2.958e-05 1.314e-05 7.394e-06")
}
_Z2A = {"air": 3.6731, "water": 3.6632, "plastic": 2.8421, "al": 6.2662, "si": 6.9776, "fe": 12.104, "pb": 32.45}   # sum w Z^2/A

MATERIALS = {m.key: m for m in (
    Material("vacuum", 1e-20, 0.5, 7, 85.7, 36.62, 90.1, (10.5961, 1.7418, 4.2759, .10914, 3.3994), 1.0, (18, 20, 30)),
    Material("air", 1.205e-3, 0.49919, 7.4, 85.7, 36.62, 90.1, (10.5961, 1.7418, 4.2759, .10914, 3.3994), 1.000273, (40, 60, 90), .90),
    Material("water", 1.0, 0.55509, 7.4, 75.0, 36.08, 83.3, (3.5017, .2400, 2.8004, .09116, 3.4773), 1.333, (40, 90, 170), 1.0),
    Material("plastic", 1.06, 0.53768, 5.7, 68.7, 43.79, 81.7, (3.2999, .1647, 2.5031, .16454, 3.2224), 1.59, (60, 130, 130), 1.05),
    Material("al", 2.699, 0.48181, 13, 166.0, 24.01, 107.2, (4.2395, .1708, 3.0127, .08024, 3.6345), 1.0, (120, 130, 145), .63),
    Material("si", 2.329, 0.49848, 14, 173.0, 21.82, 108.4, (4.4351, .2014, 2.8715, .14921, 3.2546), 1.0, (100, 100, 150), .73),
    Material("fe", 7.874, 0.46557, 26, 286.0, 13.84, 132.1, (4.2911, -.0012, 3.1531, .14680, 2.9632), 1.0, (150, 100, 80), .41),
    Material("pb", 11.35, 0.39575, 82, 823.0, 6.37, 199.6, (6.2018, .3776, 3.8073, .09359, 3.1608), 1.0, (105, 105, 118), .20),
)}
MKEYS = tuple(MATERIALS)
MID = {k: i for i, k in enumerate(MKEYS)}


def _mu_table(key):
    if key == "pb":
        return np.array(_PB_E.split(), float), np.array(_PB.split(), float)
    return np.array(_E.split(), float), np.array(_MU["air" if key == "vacuum" else key].split(), float)


_TAB = {k: _mu_table(k) for k in MKEYS}
_PTAB = {k: tuple(np.array(c.split(), float) for c in _PART["air" if k == "vacuum" else k]) for k in MKEYS}


def klein_nishina(e, za):
    """Compton mass attenuation coefficient, cm2/g."""
    a = np.maximum(np.asarray(e, float), 1e-4) / ME
    l2 = np.log1p(2 * a)
    s = (1 + a) / a ** 2 * (2 * (1 + a) / (1 + 2 * a) - l2 / a) + l2 / (2 * a) - (1 + 3 * a) / (1 + 2 * a) ** 2
    small = a < 0.02
    return 0.6022141 * 2 * np.pi * 0.07940788 * za * np.where(small, 4 / 3 * (1 - 2 * a), s)


def pair_threshold(e, z2a):
    """Pair production in the nuclear field near threshold, cm2/g: Maximon, J. Res. NBS 72B, 79 (1968), Born approximation."""
    k = np.maximum(np.asarray(e, float) / ME, 2.0)
    eps = (2 * k - 4) / (2 + k + 2 * np.sqrt(2 * k))
    return 0.6022141 * 2 * np.pi / 3 * 0.07940788 / 137.035999 * z2a * ((k - 2) / k) ** 3 * (1 + eps / 2 + 23 * eps ** 2 / 40
                                                                                              + 11 * eps ** 3 / 60 + 29 * eps ** 4 / 960)


def _loglog(e, te, tv):
    return np.exp(np.interp(np.log(np.clip(e, te[0], te[-1])), np.log(te), np.log(tv)))


def photon_mu(e, key):
    """(photoelectric, Compton, pair, coherent) mass attenuation coefficients, cm2/g. Their sum is the NIST total (within
    0.2 % below 1 MeV, exactly from 2 MeV on, where pair production takes the rest). Compton is the incoherent scattering (with the
    binding of the electrons); coherent (Rayleigh) scattering changes the direction only. Above 20 MeV pair production goes
    to its high-energy limit 7/9 per radiation length."""
    e = np.atleast_1d(np.asarray(e, float))
    m = MATERIALS[key]
    te, tm = _TAB[key]
    pe_t, inc_t, coh_t = _PTAB[key]
    top = te[-1]
    pe = np.where(e < te[0], pe_t[0] * (te[0] / np.maximum(e, 1e-6)) ** 3, _loglog(e, te, pe_t))
    pe = np.where(e > top, pe_t[-1] * top / np.maximum(e, top), pe)
    comp = np.where(e > top, klein_nishina(e, m.za), _loglog(e, te, inc_t))
    coh = np.where(e > top, coh_t[-1] * (top / np.maximum(e, top)) ** 2, _loglog(e, te, coh_t))
    z2a = _Z2A["air" if key == "vacuum" else key]
    rest = np.maximum(tm - pe_t - inc_t - coh_t, 0.0)               # pair production at the table energies
    above = te >= 1.25
    pr = np.interp(np.log(np.clip(e, 1.022, top)), np.log(np.r_[1.022, te[above]]), np.r_[0.0, rest[above]])
    pair = np.where(e <= 1.022, 0.0, np.where(e < 2.0, np.maximum(pr, pair_threshold(e, z2a)), pr))   # Maximon only for k < 4
    at20 = float(max(rest[-1], 0.0))
    lim = 7 / 9 / m.x0
    pair = np.where(e > top, lim - (lim - at20) * np.sqrt(top / np.maximum(e, top)), pair)
    return pe, comp, pair, coh


def coherent_cos(e, z, rng):
    """Cosine of the coherent (Rayleigh) scattering angle: Thomson (1 + cos^2) times the square of a screened form factor
    F = Z / (1 + (q a)^2)^2, a = 0.885 a0 Z^-1/3 (Thomas-Fermi radius), q = 4 pi sin(theta/2) / lambda. An approximation:
    it gives the forward peak that narrows as the energy goes up, not the exact angular distribution."""
    e = np.atleast_1d(np.asarray(e, float))
    a = 0.8853 * 0.529177 * max(z, 1.0) ** (-1 / 3)                  # angstrom
    umax = (4 * np.pi * e / 0.0123984 * a) ** 2                         # (q_max a)^2, lambda = 0.0123984 / E[MeV] angstrom
    out = np.empty(len(e))
    todo = np.arange(len(e))
    while len(todo):
        um = umax[todo]
        r = rng.random(len(todo))
        u = (1 - r * (1 - (1 + um) ** -3)) ** (-1 / 3) - 1               # density (1 + u)^-4 on [0, umax]
        c = np.clip(1 - 2 * u / um, -1.0, 1.0)
        ok = rng.random(len(todo)) < (1 + c * c) / 2
        out[todo[ok]] = c[ok]
        todo = todo[~ok]
    return out


def density_effect(bg, m: Material):
    c, x0, x1, a, k = m.dens
    x = np.log10(np.maximum(bg, 1e-9))
    d = 2 * np.log(10) * x - c
    d = np.where(x < x1, d + a * np.maximum(x1 - x, 0) ** k, d)
    return np.where(x < x0, 0.0, d)


def heavy_tmax(t, mass):
    _b, g, _p = beta_gamma(t, mass)
    return 2 * ME * (g * g - 1) / (1 + 2 * g * ME / mass + (ME / mass) ** 2)


def charge2(t, key):
    """Square of the effective charge: a slow ion carries some of its electrons (helium: Ziegler; others: Barkas)."""
    z = abs(P[key].charge)
    if z <= 1:
        return np.ones_like(np.asarray(t, float))
    if key == "alpha":                                                 # Ziegler's fit for helium, energy in keV per nucleon
        x = np.log(np.clip(np.asarray(t, float) * 1000 / 4.0026, 1.0, 1e5))
        w = 0.2865 + 0.1266 * x - 0.001429 * x ** 2 + 0.02402 * x ** 3 - 0.01135 * x ** 4 + 0.001475 * x ** 5
        return 4 * (1 - np.exp(-np.clip(w, 0, 30))) * (1 + 0.0074 * np.exp(-(7.6 - x) ** 2)) ** 2
    b, _g, _p = beta_gamma(t, P[key].mass)
    return (z * (1 - np.exp(-125 * b * z ** (-2 / 3)))) ** 2


def heavy_loss(t, key, mat, tcut=np.inf):
    """Mean ionisation loss (MeV cm2/g) of a muon, pion, proton or ion through knocks below tcut."""
    m, mass = MATERIALS[mat], P[key].mass
    t = np.maximum(np.asarray(t, float), 1e-6)
    tp = t * MASS[ID["p"]] / mass                                      # proton of the same speed
    b, g, _p = beta_gamma(np.maximum(t, 0.6 * mass / 938.272), mass)   # Bethe is used down to 0.6 MeV per nucleon
    tm = heavy_tmax(np.maximum(t, 0.6 * mass / 938.272), mass)
    up = np.minimum(tcut, tm)
    i = m.i_ev * 1e-6
    s = 2 * K2 * m.za / b ** 2 * (0.5 * np.log(2 * ME * b * b * g * g * up / i ** 2) - b * b / 2 * (1 + up / tm) - density_effect(b * g, m) / 2)
    # below 0.6 MeV: through the maximum (water: about 820 MeV cm2/g near 0.08 MeV) down to the velocity-proportional part
    peak = 820.0 * m.low
    x = np.log(np.maximum(tp, 1e-5) / 0.08) / np.log(0.6 / 0.08)
    low = np.where(tp >= 0.08, peak * (np.maximum(s, 1.0) / peak) ** np.clip(x, 0, 1) ** 1.5, peak * np.sqrt(tp / 0.08))
    return charge2(t, key) * np.where(tp >= 0.6, np.maximum(s, 0.0), low)


def electron_loss(t, mat, tcut=np.inf):
    """Mean ionisation loss of an electron through knocks below tcut (at most half its energy), MeV cm2/g."""
    m = MATERIALS[mat]
    t = np.maximum(np.asarray(t, float), 1e-3)
    tau = t / ME
    b, g, _p = beta_gamma(t, ME)
    d = np.minimum(tcut, t / 2) / ME
    f = (-1 - b * b + np.log(np.maximum((tau - d) * d, 1e-30)) + tau / (tau - d)
         + (d * d / 2 + (2 * tau + 1) * np.log(1 - d / tau)) / g ** 2)
    return np.maximum(K2 * m.za / b ** 2 * (np.log(2 * (g + 1) / (m.i_ev * 1e-6 / ME) ** 2) + f - density_effect(b * g, m)), 0.05)


def brems_factor(t, z):
    """Radiation loss relative to the complete-screening value E/X0; below some tens of MeV screening is incomplete."""
    g = 1 + np.asarray(t, float) / ME
    return np.clip((np.log(2 * g) - 1 / 3) / (np.log(183 * z ** (-1 / 3)) + 1 / 18), 0.05, 1.0)


def radiation_loss(t, mat):
    m = MATERIALS[mat]
    return np.asarray(t, float) / m.x0 * brems_factor(t, m.z)


def mean_loss(t, key, mat):
    """Full mean energy loss dE/dx in MeV cm2/g."""
    if key in ("e-", "e+"):
        return electron_loss(t, mat) + radiation_loss(t, mat)
    return heavy_loss(t, key, mat)


def csda_range(t, key, mat):
    """Range in g/cm2 from the mean loss (continuous slowing down)."""
    e = np.geomspace(1e-3 * nucleons(key), t, 4000)
    f = 1 / mean_loss(e, key, mat)
    return float((0.5 * (f[1:] + f[:-1]) * np.diff(e)).sum())


def cherenkov(t, key, mat):
    """(threshold kinetic energy in MeV, angle in degrees or None, photons per cm between 300 and 600 nm); None if opaque."""
    m, mass, z = MATERIALS[mat], P[key].mass, abs(P[key].charge)
    if m.n <= 1.0 or mass == 0 or z == 0:
        return None
    thr = mass * (1 / np.sqrt(1 - 1 / m.n ** 2) - 1)
    b = float(beta_gamma(t, mass)[0])
    if b * m.n <= 1:
        return float(thr), None, 0.0
    c = 1 / (b * m.n)
    return float(thr), float(np.degrees(np.arccos(c))), float(2 * np.pi / 137.036 * z * z * (1 - c * c) * (1 / 300e-7 - 1 / 600e-7))


def charge_of(key):
    return CHARGE[ID[key]]
