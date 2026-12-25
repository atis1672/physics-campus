"""Quick checks that the built program can run (used by --selftest and --guitest): the physics against exact results, and
every experiment of the window for a moment."""
from __future__ import annotations

import time


def run_physics_check(log=print) -> None:
    import numpy as np

    from stat_lab import ising as I
    ex = I.enumerate_lattice(4, [2.0])[0]
    mc = I.run(4, 2.0, 20000, seed=7)[0].results()
    rows = [
        ("T_c of the square lattice (2.269185)", I.TC, 2.269185, 1e-6),
        ("Onsager energy at T_c (-sqrt 2)", float(I.onsager_energy(I.TC + 1e-9)), -2 ** 0.5, 1e-6),
        ("Yang magnetisation at T = 2 (0.911319)", float(I.yang_magnetisation(2.0)), 0.911319, 1e-6),
        ("heat capacity = d<e>/dT at T = 3", float(I.onsager_heat(3.0)), float((I.onsager_energy(3.0 + 1e-5) - I.onsager_energy(3.0 - 1e-5)) / 2e-5), 1e-5),
        ("1D chain: e = -tanh(1/T) at T = 1", float(I.chain(1.0)["u"]), -float(np.tanh(1.0)), 1e-6),
        ("4x4 lattice, Monte Carlo <e> against every state", mc["e"][0], float(ex[0]), 0.01),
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
    for s in ("örgü başlat", "tam sayım başlat", "zincir başlat", "lattice L 24 wolff start", "scan start"):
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
