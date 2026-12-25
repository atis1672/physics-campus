"""Development check, not part of the program or of tests/run_all.py: compares particle_lab/emt.py with the EMT of ASE 3.30.0
for all seven metals and prints the reference numbers kept below in EMT_REF, which tests/test_particle_lab.py checks without ASE.

    pip install ase==3.30.0        (in a separate environment; the program does not use it)
    python tools/emt_reference.py

The test cell: 4 x 4 x 4 cubic cells of the metal (emt.fcc_cubic), every atom moved by 0.08 Å times numpy's
RandomState(1).standard_normal((256, 3)), atom 5 moved by a further (0.6, 0.3, 0) Å. For it: the energy (eV), the force on
atom 5 (eV/Å) and the sum of all squared forces (eV²/Å²). Lattice constant: the minimum of the energy of the perfect cubic
cell over a, found with scipy's bounded minimiser to 1e-7 Å."""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from particle_lab import emt  # noqa: E402

# what the run below printed with ASE 3.30.0 (the largest difference to emt.py was 9e-8, from the minimiser of a0):
# energy, force on atom 5, sum of squared forces, lattice constant
EMT_REF = {
    "Al": (8.040376333, (-1.613511779, -0.602708474, 0.173379701), 81.997105, 3.994274),
    "Ni": (28.922727204, (-6.413715339, -2.620177074, 0.677460963), 1216.193594, 3.487144),
    "Cu": (19.049304771, (-4.274093281, -1.758706251, 0.449746038), 528.260950, 3.589826),
    "Pd": (19.825304368, (-4.778281975, -2.051980046, 0.506022850), 538.530086, 3.878741),
    "Ag": (14.023397047, (-3.037913498, -1.269449262, 0.319401581), 236.930903, 4.063553),
    "Pt": (24.114147585, (-6.137920494, -2.663148816, 0.646651927), 843.386478, 3.921801),
    "Au": (13.077940953, (-3.132853944, -1.360669000, 0.329054793), 219.848693, 4.056166),
}


def cell(metal):
    pos, box = emt.fcc_cubic(metal, 4)
    pos = pos + 0.08 * np.random.RandomState(1).standard_normal(pos.shape)
    pos[5] += (0.6, 0.3, 0.0)
    return pos, box


def lattice(energy):
    return minimize_scalar(energy, bounds=(3.0, 4.6), method="bounded", options={"xatol": 1e-7}).x


def ours(metal):
    pot = emt.EMT(metal)
    pos, box = cell(metal)
    e, f = pot(pos, box)

    def e_of_a(a):
        p, b = emt.fcc_cubic(metal, 4)
        pot._ref = None
        return pot(p * a / emt.LATTICE[metal], b * a / emt.LATTICE[metal])[0]
    return e, f[5], float((f ** 2).sum()), lattice(e_of_a)


def ase_values(metal):
    import ase
    from ase import Atoms
    from ase.calculators.emt import EMT
    assert ase.__version__ == "3.30.0", ase.__version__
    pos, box = cell(metal)
    at = Atoms(f"{metal}{len(pos)}", positions=pos, cell=box, pbc=True, calculator=EMT())
    e, f = at.get_potential_energy(), at.get_forces()

    def e_of_a(a):
        p, b = emt.fcc_cubic(metal, 4)
        x = Atoms(f"{metal}{len(p)}", positions=p * a / emt.LATTICE[metal], cell=b * a / emt.LATTICE[metal], pbc=True, calculator=EMT())
        return x.get_potential_energy()
    return e, f[5], float((f ** 2).sum()), lattice(e_of_a)


if __name__ == "__main__":
    worst = 0.0
    print("EMT_REF = {")
    for m in ("Al", "Ni", "Cu", "Pd", "Ag", "Pt", "Au"):
        a, b = ase_values(m), ours(m)
        d = max(abs(a[0] - b[0]), float(np.abs(a[1] - b[1]).max()), abs(a[2] - b[2]) / max(a[2], 1), abs(a[3] - b[3]))
        worst = max(worst, d)
        print(f'    "{m}": ({a[0]:.9f}, ({a[1][0]:.9f}, {a[1][1]:.9f}, {a[1][2]:.9f}), {a[2]:.6f}, {a[3]:.6f}),   # ours differs by {d:.1e}')
    print("}")
    print(f"largest difference: {worst:.1e}")
    sys.exit(0 if worst < 1e-6 else 1)
