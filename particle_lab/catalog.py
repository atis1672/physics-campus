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
G_ACC = ("Hızlandırıcılar", "Accelerators")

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
                (("Kuvvetler", "Forces"), ("EMT + ZBL itmesi", "EMT + ZBL repulsion"), False)]
        out.append(Entry(f"metal:{k}", G_METAL, k, f"E_d = {X.ED_DPA[k]} eV", rows,
                         "atomic mass: standard atomic weights (CIAAW); E_d: ASTM E521 (average over directions); EMT: K.W. Jacobsen et al., "
                         "Surf. Sci. 366, 394 (1996), parameters as tabulated in ASE 3.30.0 (not read from the paper itself)",
                         ("yüzey merkezli kübik (fcc) metal, EMT'nin kurulduğu yapı", "face-centred cubic (fcc) metal, the structure EMT was made for"),
                         ("crystal", None, {"metal": k})))
    from particle_lab import linac as LI
    rows = [(("Enerji", "Energy"), "15–40 MeV", False), (("Elektron tabancası", "Electron gun"), "250 keV", False),
            (("Kovuklar", "Cavities"), ("2 kriyomodülde 4 adet 9 hücreli TESLA, 1300 MHz, 1,8 K", "4 nine-cell TESLA in 2 cryomodules, 1300 MHz, 1.8 K"), False),
            (("En yüksek alan (CW)", "Highest field (CW)"), "10 MV/m", False),
            (("Ortalama akım", "Average current"), ("en çok 1 mA (site), 1,5 mA (IPAC2019)", "at most 1 mA (website), 1.5 mA (IPAC2019)"), False),
            (("Demet yükü", "Bunch charge"), ("en çok 77 pC (site), 120 pC (IPAC2019)", "at most 77 pC (website), 120 pC (IPAC2019)"), False),
            (("Demet tekrarı", "Bunch repetition"), ("26–13000 kHz (site), 0,001–104 MHz (IPAC2019)", "26–13000 kHz (website), 0.001–104 MHz (IPAC2019)"), False),
            (("Demet boyu", "Bunch length"), "0.4–6 ps", False), (("Enerji yayılımı (rms)", "Energy spread (rms)"), "< 100 keV", False),
            (("Emitans x, y; boyuna", "Emittance x, y; longitudinal"), "< 15, < 12 mm mrad; < 85 keV ps", False),
            (("Kızılötesi FEL", "Infrared FEL"), "5–350 µm", False)]
    out.append(Entry("acc:tarla", G_ACC, "TARLA (Ankara)", "15–40 MeV", rows,
                     "tarla-fel.org (Elektron Hızlandırıcısı, Demet Hatları); A. Aksoy et al., IPAC2019, TUPMP048",
                     ("yayımlanan tasarım değerleri; iki kaynak ayrıldığında ikisi de verilir", "published design values; where the two sources differ both are given"),
                     ("linac", "rf", {"w_inj": "0.25", "n_cav": "4", "e_acc": "10"})))
    rows = [(("Frekans", "Frequency"), "1300 MHz", False), (("Kip", "Mode"), ("duran dalga TM010 π", "standing wave TM010 π"), False),
            (("Hücre", "Cells"), "9", False), (("Etkin boy", "Active length"), f"{LI.ACTIVE:.4f} m (9 λ/2)", True), (("R/Q", "R/Q"), f"{LI.R_OVER_Q:g} Ω", False),
            (("E_tepe/E_acc", "E_peak/E_acc"), "2.0", False), (("Eksende alanın genliği (bu programda)", "Amplitude on the axis (this program)"), "E₀ = 2 E_acc", True)]
    out.append(Entry("acc:tesla", G_ACC, ("TESLA kovuğu", "TESLA cavity")[0 if lang == "tr" else 1], "1300 MHz, 9", rows,
                     "B. Aune et al., Phys. Rev. ST Accel. Beams 3, 092001 (2000), table 2", None, ("linac", "rf", {})))
    for name, (per, n_per, (k0, k1)) in LI.UNDULATORS.items():
        rows = [(("Periyot", "Period"), f"{per:g} mm", False), (("Periyot sayısı", "Periods"), str(n_per), False), (("K aralığı", "Range of K"), f"{k0:g}–{k1:g}", False),
                (("15–40 MeV'de dalga boyu", "Wavelength at 15–40 MeV"), f"{1e6 * float(LI.fel_wavelength(40, per, k0)):.3g}–{1e6 * float(LI.fel_wavelength(15, per, k1)):.3g} µm", True)]
        out.append(Entry(f"acc:{name.lower()}", G_ACC, f"{name} (TARLA)", f"λu = {per:g} mm", rows,
                         "H. Tugay, S. Özkorucuklu, SDU Journal of Science (E-Journal) 9, 95 (2014)",
                         ("K tepe değeri olarak okundu (makalenin 2,5–250 µm aralığıyla uyumlu)", "K read as the peak value (consistent with the paper's 2.5–250 µm range)"),
                         ("linac", "irfel", {"und": name, "period": f"{per:g}", "periods": str(n_per)})))
    return out
