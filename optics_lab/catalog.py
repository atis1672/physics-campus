"""Catalogue of the Optics & Laser Lab: what its tabs read their numbers from (lab_common/catalog.py), with the source
the code names next to each table (OPTICS_LAB.md, Data). Indices at 632.8 nm are calculated from the dispersion formula
or the measured table, and marked so; the valid range is the range of that formula or table."""
from __future__ import annotations

import numpy as np

from lab_common.catalog import Entry
from optics_lab import materials as M
from optics_lab.photonics import Fiber

G_MAT = ("Optik malzemeler", "Optical materials")
G_CRY = ("Kristaller", "Crystals")
G_METAL = ("Metaller (n, k)", "Metals (n, k)")
G_LASER = ("Lazer ortamları", "Laser media")
G_OTHER = ("Fiber ve Faraday", "Fibre and Faraday")
G_OWN = ("Kendi malzemelerin", "Your own materials")
HENE = 0.6328
R_SOURCE = {"KDP": "r₆₃: Appl. Opt. 62, 4971 (2023)", "LiNbO3": "r: International Tables for Crystallography D, 1.6"}


def _g(x, n=5):
    return f"{x:.{n}g}"


def _range(lo, hi):
    return (f"{lo * 1000:.0f} … {hi * 1000:.0f} nm (formülün aralığı; dışı reddedilir)", f"{lo * 1000:.0f} … {hi * 1000:.0f} nm (range of the formula; outside is refused)")


def entries(text, lang) -> list:
    out = []
    for k, m in M.MATERIALS.items():
        crystal = k in M.CRYSTALS
        rows = []
        if m.lo <= HENE <= m.hi:
            n = np.atleast_1d(M.principal(k, HENE))
            axes = len(m.n2)
            pairs = [("n", n[0])] if axes == 1 else [("nₒ", n[0]), ("nₑ", n[-1])] if axes == 2 else list(zip(("nₓ", "n_y", "n_z"), n))
            rows += [((f"{a} (632,8 nm)", f"{a} (632.8 nm)"), f"{v:.5f}", True) for a, v in pairs]
        else:
            lam = 0.5 * (m.lo + m.hi)
            n = np.atleast_1d(M.principal(k, lam))
            rows += [((f"n ({lam * 1000:.0f} nm)", f"n ({lam * 1000:.0f} nm)"), ", ".join(f"{v:.5f}" for v in dict.fromkeys(np.round(n, 5))), True)]
        src = m.source + (" (dispersion formula)" if m.source != "Schott" else " data sheet (Sellmeier formula)")
        if "deff" in m.more:
            rows.append((("d_eff (tipik değer, kaynak belirtilmemiş)", "d_eff (typical value, no source given)"), f"{m.more['deff']:g} pm/V", False))
        for r in ("r13", "r22", "r33", "r63"):
            if r in m.more:
                rows.append(((f"{r} ({R_SOURCE.get(k, 'kaynak belirtilmemiş')})", f"{r} ({R_SOURCE.get(k, 'no source given')})"), f"{m.more[r] * 1e12:g} pm/V", False))
        use = ("shg", k, {}) if crystal else ("film", None, {"back": k})
        out.append(Entry(f"mat:{k}", G_CRY if crystal else G_MAT, m.name[0 if lang == "tr" else 1], rows[0][1] if rows else "",
                         rows, src, _range(m.lo, m.hi), use))
    for k, tab in M.TABLES.items():
        if k not in ("Ag", "Au"):
            continue
        nk = tab(HENE)
        rows = [(("n + ik (632,8 nm)", "n + ik (632.8 nm)"), f"{nk.real:.3f} + {nk.imag:.3f}i", True)]
        out.append(Entry(f"metal:{k}", G_METAL, k, f"{nk.real:.3f} + {nk.imag:.3f}i", rows, "P.B. Johnson, R.W. Christy, Phys. Rev. B 6, 4370 (1972), evaporated films",
                         (f"{tab.lam[0] * 1000:.0f} … {tab.lam[-1] * 1000:.0f} nm (ölçülmüş tablo)", f"{tab.lam[0] * 1000:.0f} … {tab.lam[-1] * 1000:.0f} nm (measured table)"),
                         ("film", None, {"back": k})))
    for k, d in M.LASERS.items():
        rows = [(("Dalga boyu", "Wavelength"), f"{d['lam'] * 1000:g} nm", False), (("Salım kesiti σ", "Emission cross section σ"), f"{d['sigma']:.3g} m²", False),
                (("Üst düzey ömrü τ", "Upper-level lifetime τ"), f"{d['tau'] * 1e6:g} µs", False), (("Pompa dalga boyu", "Pump wavelength"), f"{d['pump'] * 1000:g} nm", False),
                (("Düzey sayısı", "Levels"), str(d["levels"]), False), (("Çizgi genişliği", "Linewidth"), f"{d['width']:.3g} Hz", False),
                (("Etkin iyon yoğunluğu", "Active ion density"), f"{d['density']:.3g} m⁻³", False)]
        src = "W. Koechner, Solid-State Laser Engineering" if k == "Ruby" else "National Academies, Laser Sources and Their Fundamental and Engineering Limits (2014), table C-3"
        out.append(Entry(f"laser:{k}", G_LASER, text("l_" + k), f"{d['lam'] * 1000:g} nm", rows, src, ("oda sıcaklığı", "room temperature"), ("laser", None, {"medium": k})))
    f = Fiber()
    n1, n2 = f.indices(1.55e-6)
    rows = [(("Öz çapı", "Core diameter"), f"{f.core * 1e6:g} µm", False), (("İndis farkı Δ", "Index difference Δ"), f"{f.delta * 100:g} %", False),
            (("NA (1550 nm)", "NA (1550 nm)"), f"{f.na(1.55e-6):.3f}", True), (("n öz / kılıf (1550 nm)", "n core / cladding (1550 nm)"), f"{n1:.5f} / {n2:.5f}", True)]
    out.append(Entry("fiber:SMF-28", G_OTHER, "SMF-28", "8.2 µm, Δ 0.36 %", rows, "Corning SMF-28 data sheets; cladding: fused silica (I.H. Malitson 1965)",
                     ("basamak indisli model, kılıf saf silika", "step-index model, cladding of pure silica"), ("photon", "fiber", {})))
    rows = [(("Verdet sabiti (632,8 nm)", "Verdet constant (632.8 nm)"), "−134 rad/(T·m)", False), (("Verdet sabiti (1064 nm)", "Verdet constant (1064 nm)"), "−40 rad/(T·m)", False)]
    out.append(Entry("faraday:TGG", G_OTHER, "TGG", "−134 rad/(T·m)", rows, "Northrop Grumman Synoptics (two values); in between a one-resonance curve",
                     ("500 … 1100 nm", "500 … 1100 nm"), ("polar", "faraday", {})))
    return out


def own_entry(name, table, path) -> Entry:
    lam = np.asarray(table.lam)
    mid = float(np.clip(HENE, lam[0], lam[-1]))
    nk = table(mid)
    rows = [((f"n + ik ({mid * 1000:.0f} nm)", f"n + ik ({mid * 1000:.0f} nm)"), f"{nk.real:.4g} + {nk.imag:.4g}i", True),
            (("Nokta sayısı", "Points"), str(len(lam)), False)]
    return Entry(f"own:{name}", G_OWN, name, f"{nk.real:.4g} + {nk.imag:.4g}i", rows, f"your file: {path.name}",
                 (f"{lam[0] * 1000:.0f} … {lam[-1] * 1000:.0f} nm (dosyanın aralığı)", f"{lam[0] * 1000:.0f} … {lam[-1] * 1000:.0f} nm (range of the file)"),
                 ("film", None, {"back": name}), own=str(path))
