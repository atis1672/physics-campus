"""Catalogue of the Statistical Physics and Thermodynamics Laboratory (lab_common/catalog.py): the exact results the tabs are
checked against, each with its source. Values marked calculated come from the program's own formulas."""
from __future__ import annotations

from lab_common.catalog import Entry
from stat_lab import ising as I

G_ISING = ("Ising modeli: kesin sonuçlar", "Ising model: exact results")


def entries(text, lang) -> list:
    rows = [(("T_c = 2/ln(1+√2)", "T_c = 2/ln(1+√2)"), f"{I.TC:.6f} J/k_B", True),
            (("Enerji/spin, T_c'de: −√2", "Energy per spin at T_c: −√2"), f"{float(I.onsager_energy(I.TC + 1e-9)):.6f}", True),
            (("Üsler β, γ, ν, α", "Exponents β, γ, ν, α"), "1/8, 7/4, 1, 0 (log)", False),
            (("Mıknatıslanma, T = 2: Yang", "Magnetisation at T = 2: Yang"), f"{float(I.yang_magnetisation(2.0)):.6f}", True),
            (("Isı sığası, T = 2: Onsager", "Heat capacity at T = 2: Onsager"), f"{float(I.onsager_heat(2.0)):.6f}", True)]
    out = [Entry("ising:square", G_ISING, text("ising") + " 2B" if lang == "tr" else text("ising") + " 2D", f"T_c = {I.TC:.5f}", rows,
                 "L. Onsager, Phys. Rev. 65, 117 (1944); C.N. Yang, Phys. Rev. 85, 808 (1952); exponents: R.J. Baxter, Exactly Solved Models (1982)",
                 ("sonsuz kare örgü, en yakın komşular, H = 0", "infinite square lattice, nearest neighbours, H = 0"), ("ising", "lattice", {"T": "2.269"}))]
    ex = I.enumerate_lattice(4, [2.0, I.TC])
    rows = [(("Durum sayısı", "Number of states"), "65 536", False),
            (("⟨e⟩, ⟨|m|⟩, c: T = 2", "⟨e⟩, ⟨|m|⟩, c at T = 2"), ", ".join(f"{v:.5f}" for v in ex[0][:3]), True),
            (("⟨e⟩, ⟨|m|⟩, c: T = T_c", "⟨e⟩, ⟨|m|⟩, c at T = T_c"), ", ".join(f"{v:.5f}" for v in ex[1][:3]), True)]
    out.append(Entry("ising:4x4", G_ISING, "4×4", "65 536", rows, "every state counted by the program",
                     ("kenarları dolanan 4×4 örgü", "periodic 4×4 lattice"), ("ising", "exact", {"T": "2"})))
    c = I.chain(1.0)
    rows = [(("m(T = 1, H = 0)", "m(T = 1, H = 0)"), "0", True), (("e(T = 1) = −tanh(1)", "e(T = 1) = −tanh(1)"), f"{float(c['u']):.6f}", True),
            (("χ(T = 1) = e²/1", "χ(T = 1) = e²/1"), f"{float(c['chi']):.5f}", True)]
    out.append(Entry("ising:chain", G_ISING, "1B zincir" if lang == "tr" else "1D chain", "T_c = 0", rows,
                     "H.A. Kramers, G.H. Wannier, Phys. Rev. 60, 252 (1941); E. Ising, Z. Phys. 31, 253 (1925)",
                     ("sonsuz zincir, en yakın komşular", "infinite chain, nearest neighbours"), ("ising", "chain", {"T": "1"})))
    return out
