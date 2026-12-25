"""Quick checks that the built program can run (used by --selftest and --guitest): the physics against exact results, and
every experiment of the window for a moment."""
from __future__ import annotations

import time


def run_physics_check(log=print) -> None:
    import numpy as np

    from stat_lab import ising as I
    from stat_lab import heat as H
    from stat_lab import qstat as Q
    from stat_lab import walk as W
    from stat_lab import ideal as G

    def _disks_z():
        return G.disks(200, 0.2, per_disk=100, seed=4)["z_vir"][0]
    ex = I.enumerate_lattice(4, [2.0])[0]
    mc = I.run(4, 2.0, 20000, seed=7)[0].results()
    rows = [
        ("T_c of the square lattice (2.269185)", I.TC, 2.269185, 1e-6),
        ("Onsager energy at T_c (-sqrt 2)", float(I.onsager_energy(I.TC + 1e-9)), -2 ** 0.5, 1e-6),
        ("Yang magnetisation at T = 2 (0.911319)", float(I.yang_magnetisation(2.0)), 0.911319, 1e-6),
        ("heat capacity = d<e>/dT at T = 3", float(I.onsager_heat(3.0)), float((I.onsager_energy(3.0 + 1e-5) - I.onsager_energy(3.0 - 1e-5)) / 2e-5), 1e-5),
        ("1D chain: e = -tanh(1/T) at T = 1", float(I.chain(1.0)["u"]), -float(np.tanh(1.0)), 1e-6),
        ("4x4 lattice, Monte Carlo <e> against every state", mc["e"][0], float(ex[0]), 0.01),
        ("random walk: return within 1000 steps in 1D = 1 - C(1000,500)/2^1000", float(W.returned_by(1000, 1)[0]), 0.9747749818, 1e-8),
        ("random walk: D = 1/(2d) from 4000 walkers in 2D", W.results(W.walk(2, 4000, 400, seed=3))["D"][0], 0.25, 0.015),
        ("Fermi gas: mu/E_F at T = 0.02 T_F against Sommerfeld", Q.gas("fd", 0.02)["mu"], float(Q.sommerfeld_mu(0.02)), 1e-8),
        ("Bose gas: C/Nk just above T_c (1.925671)", Q.gas("be", 1.0 + 1e-7)["c"], 1.925671, 1e-4),
        ("trap: canonical N0/N for N = 1000, T = 0.5 T_c (Borrmann-Franke)", Q.trap_canonical(1000, 0.5)["n0"], 0.8138547, 1e-6),
        ("black body: numerical exitance against sigma T^4 at 5772 K", Q.exitance_numeric(5772.0) / (Q.SIGMA * 5772.0 ** 4), 1.0, 1e-9),
        ("heat capacity: Debye C against the T^3 law at T = theta/100", float(H.debye(3.43, 343.0)), H.DEBYE_LOW * 1e-6, 1e-9),
        ("heat capacity: Schottky peak at 0.416778 of the gap", H.schottky_peak(1.0)[0], 0.416778, 1e-5),
        ("heat capacity: low-T fit finds theta_D = 343 K in the example data", H.low_fit(*H.example_data(), tmax=12)["theta"], 343.0, 1.8),
        ("hard disks: Z from the collisions against Henderson at area fraction 0.2 (statistical)", _disks_z(), float(G.z_henderson(0.2)), 0.08),
        ("Otto cycle: efficiency from the integrals against 1 - 8^(-0.4)", G.cycle("otto", "di", 300, 1500, 8)["eff"], float(G.otto_efficiency(8, 1.4)), 1e-7),
        ("Carnot cycle: efficiency from the integrals against 1 - Tc/Th", G.cycle("carnot", "mono", 300, 1200, 30)["eff"], 0.75, 1e-7),
        ("diffusion: Crank-Nicolson against the exact solution (L2)", W.profile_error(W.diffuse(10, 1, "reflecting", "peak", 201, 1.0, 0.01, frames=1), 10, 1, "reflecting", "peak"), 0.0, 1e-3),
    ]
    for name, got, want, tol in rows:
        log(f"{'ok' if abs(got - want) <= tol else 'WRONG'}: {name}: {got:.6g} (expected {want:.6g})")
        if abs(got - want) > tol:
            raise RuntimeError(name)


def run_window_check(log=print) -> None:
    import tkinter as tk

    from stat_lab.gui import App
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    app = App(root)
    for s in ("örgü başlat", "tam sayım başlat", "zincir başlat", "lattice L 24 wolff start", "scan start", "rastgele yürüyüş başlat",
              "return dimension 2 start", "difüzyon yansıtan basamak başlat", "kuantum gazı bose başlat", "trap atoms 300 start",
              "kara cisim başlat", "ısı sığası bakır başlat", "fit to a measurement start", "schottky başlat",
              "sert diskler disk 100 başlat", "otto cycle start"):
        if not app.command(s):
            raise RuntimeError(f"not understood: {s}")
        end = time.time() + 60
        while time.time() < end and not (app.page.ready and app.worker is None) and not (app.failed or errors):
            root.update()
            time.sleep(0.01)
        end = time.time() + 0.6
        while time.time() < end:
            root.update()
            time.sleep(0.01)
        if app.failed or errors or not app.page.ready:
            raise RuntimeError(f"{s}: {app.failed or (errors and repr(errors[0])) or app.status.cget('text')}")
        log(f"ok: {s} -> {app.page.key}, {app.page.kind}")
    app.close()
