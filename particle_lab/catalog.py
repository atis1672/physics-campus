"""Catalogue of the Particle Lab: what its tabs read their numbers from (lab_common/catalog.py). Every value comes from
the tables of the program; the sources are the ones the code names next to the table (PARTICLE_LAB.md, Data and methods)."""
from __future__ import annotations

import math

from lab_common.catalog import Entry
from particle_lab import crystal as X
from particle_lab import matter as M
from particle_lab.particles import BEAMS, P

G_MAT = ("Maddeler", "Materials")
G_PART = ("Parçacıklar", "Particles")
G_NUC = ("Çekirdekler", "Nuclides")
G_METAL = ("Metaller", "Metals")

MAT_SRC = ("Particle Data Group, Atomic and Nuclear Properties of Materials; density effect: R.M. Sternheimer, M.J. Berger, S.M. Seltzer, "
           "At. Data Nucl. Data Tables 30, 261 (1984); photon attenuation: NIST SRD 126 (Hubbell, Seltzer), its parts from Kissel, Hubbell et al. (1975) and EPDL97")
PDG = "Particle Data Group, Review of Particle Physics"
NUBASE = "F.G. Kondev et al., NUBASE2020, Chin. Phys. C 45, 030001 (2021), CC BY 3.0"


def _g(x, n=5):
    return f"{x:.{n}g}"


def _life(tau_ns):
    if not tau_ns:
        return ("kararlı (bu programda)", "stable (in this program)")
    return f"{_g(tau_ns)} ns"


def entries(text, lang) -> list:
    """text: the laboratory's text function (key -> words in the window's language)."""
    out = []
    e_lo, e_hi = float(M._E.split()[0]), float(M._E.split()[-1])
    for k, m in M.MATERIALS.items():
        if k == "vacuum":
            continue
        rows = [(("Yoğunluk", "Density"), f"{_g(m.rho)} g/cm³", False), (("Z/A", "Z/A"), _g(m.za), False),
                (("Ortalama uyarılma enerjisi I", "Mean excitation energy I"), f"{_g(m.i_ev)} eV", False),
                (("Işınım uzunluğu X₀", "Radiation length X₀"), f"{_g(m.x0)} g/cm² = {_g(m.x0 / m.rho)} cm", False),
                (("Çekirdek etkileşim uzunluğu λ", "Nuclear interaction length λ"), f"{_g(m.lam)} g/cm²", False)]
        if m.n > 1:
            rows.append((("Kırılma indisi (Çerenkov)", "Refractive index (Cherenkov)"), _g(m.n, 6), False))
        out.append(Entry(f"mat:{k}", G_MAT, text("m_" + k), f"ρ = {_g(m.rho)} g/cm³", rows, MAT_SRC,
                         (f"foton zayıflaması tablosu {e_lo:g} … {e_hi:g} MeV", f"photon attenuation table {e_lo:g} … {e_hi:g} MeV"),
                         ("matter", None, {"material": k})))
    for k, p in P.items():
        rows = [(("Kütle", "Mass"), f"{_g(p.mass, 10)} MeV/c²" if p.mass else "0", False), (("Yük", "Charge"), f"{p.charge:+d} e" if p.charge else "0", False),
                (("Ortalama ömür", "Mean life"), _life(p.tau), False)]
        if p.tau:
            rows.append((("cτ", "cτ"), f"{_g(p.tau * 29.9792458)} cm", True))
        name = f"{p.symbol}  ({text('b_' + k)})" if k in BEAMS else p.symbol
        out.append(Entry(f"part:{k}", G_PART, name, f"m = {_g(p.mass, 6)} MeV" if p.mass else "m = 0", rows, PDG, None,
                         ("matter", None, {"beam": k}) if k in BEAMS else None))
    from particle_lab import nuclear as N
    for (a, z, iso), nuc in sorted(N.table().items(), key=lambda kv: (kv[0][1], kv[0][0], kv[0][2])):
        if nuc.excess is None and not nuc.half_text:
            continue
        modes = ", ".join(f"{m} {p:g} %" if p else f"{m} ?" for m, p in nuc.modes) if nuc.modes else ""   # 0: NUBASE gives no share (?, <)
        half = ("kararlı", "stable") if math.isinf(nuc.half) else nuc.half_text or "?"
        rows = [(("Z, N", "Z, N"), f"{nuc.z}, {nuc.n}", False), (("Yarı ömür", "Half-life"), half, False)]
        if nuc.excess is not None:
            rows.append((("Kütle fazlalığı", "Mass excess"), f"{nuc.excess:.6g} MeV" if nuc.measured else (f"{nuc.excess:.6g} MeV (#: sistematik)", f"{nuc.excess:.6g} MeV (#: systematics)"), False))
        if nuc.exc:
            rows.append((("Uyarılma enerjisi", "Excitation energy"), f"{nuc.exc * 1000:.6g} keV", False))
        if modes:
            rows.append((("Bozunma", "Decay"), modes, False))
        if nuc.spin:
            rows.append((("Spin ve parite", "Spin and parity"), nuc.spin, False))
        if nuc.abundance:
            rows.append((("Doğal bolluk", "Abundance"), f"{nuc.abundance:g} %", False))
        if nuc.year:
            rows.append((("Bulunduğu yıl", "Discovered"), nuc.year, False))
        src = N.NEWER[(a, z)][1] if (a, z) in N.NEWER and not iso else NUBASE
        out.append(Entry(f"nuc:{nuc.name}", G_NUC, nuc.name, half[0 if lang == "tr" else 1] if isinstance(half, tuple) else half, rows, src, None, ("nuclear", "chart", {"nuclide": nuc.name})))
    for k in X.METALS:
        rows = [(("Atom kütlesi", "Atomic mass"), f"{X.MASS[k]:g} u", False),
                (("Yer değiştirme eşik enerjisi (dpa için)", "Displacement threshold (for dpa)"), f"{X.ED_DPA[k]} eV", False),
                (("Kuvvetler", "Forces"), ("EMT (ASE parametreleri) + ZBL itmesi", "EMT (parameters of ASE) + ZBL repulsion"), False)]
        out.append(Entry(f"metal:{k}", G_METAL, k, f"E_d = {X.ED_DPA[k]} eV", rows,
                         "atomic mass: standard atomic weights as in ase.data; E_d: ASTM E521 (average over directions); EMT: K.W. Jacobsen et al., "
                         "Surf. Sci. 366, 394 (1996), parameters of ase.calculators.emt",
                         ("yüzey merkezli kübik (fcc) metal, EMT'nin kurulduğu yapı", "face-centred cubic (fcc) metal, the structure EMT was made for"),
                         ("crystal", None, {"metal": k})))
    return out
