"""Quick checks that the built program can run (used by --selftest and --guitest): the physics against exact results, and
every experiment of the window for a moment."""
from __future__ import annotations

import math
import time


def run_physics_check(log=print) -> None:
    import numpy as np

    from solid_lab import bands as B
    from solid_lab import phonon as P
    ks = np.linspace(-math.pi / 0.5, math.pi / 0.5, 41)
    lo, hi = P.diatomic_exact(ks, 0.564, 15, 22.99, 35.45)
    d = P.dispersion(ks, 0.564, 15, [22.99, 35.45])
    k, _d, _t, Kp = B.graphene_path()
    kk = np.linspace(0, math.pi, 11)
    rows = [
        ("monatomic chain: dynamical matrix against 2 sqrt(K/M)|sin(ka/2)|", float(np.max(np.abs(P.dispersion(ks, 0.5, 10, [40])[:, 0] - P.mono_exact(ks, 0.5, 10, 40)))), 0.0, 1e-9),
        ("diatomic chain: both branches against the closed formula", float(max(np.max(np.abs(d[:, 0] - lo)), np.max(np.abs(d[:, 1] - hi)))), 0.0, 1e-9),
        ("finite chain of 12: eigenvalues against the exact sines", float(np.max(np.abs(P.finite_modes(12, 10, 40)[0] - P.finite_exact(12, 10, 40)))), 0.0, 1e-9),
        ("Kronig-Penney: plane waves against cos(ka) = f(E)", float(np.nanmax(np.abs(B.kp_plane_waves(kk, 1, 0.2, 2, ng=150, nb=3) - B.kp_exact_bands(kk, 1, 0.2, 2, nb=3)))), 0.0, 1e-6),
        ("graphene: 2x2 Hamiltonian against the closed form on the path", float(np.max(np.abs(B.graphene_bands(k) - B.graphene_exact(k)))), 0.0, 1e-9),
        ("graphene: zero at K", float(np.max(np.abs(B.graphene_exact(Kp[None, :])))), 0.0, 1e-9),
        ("graphene: Fermi velocity 3ta/(2hbar) for t = 2.8 eV", B.fermi_velocity(), 906091.1, 1.0),
        ("SSH: open chain of 20 cells, t1 = 0.5, t2 = 1: a state at |E| < 1e-5", float(np.min(np.abs(B.ssh_finite(20, 0.5, 1.0)[0]))), 0.0, 1e-5),
    ]
    for name, got, want, tol in rows:
        log(f"{'ok' if abs(got - want) <= tol else 'WRONG'}: {name}: {got:.8g} (expected {want:.8g})")
        if not abs(got - want) <= tol:
            raise RuntimeError(name)


def run_window_check(log=print) -> None:
    import tkinter as tk

    from solid_lab.gui import App
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    app = App(root)
    for s in ("tek atomlu zincir başlat", "diatomic chain start", "sonlu zincir başlat", "kronig penney başlat", "graphene start", "ssh başlat"):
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
