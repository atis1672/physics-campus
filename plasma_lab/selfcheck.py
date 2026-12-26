"""Quick checks that the built program can run (used by --selftest and --guitest): the physics against exact results, and
every experiment of the window for a moment."""
from __future__ import annotations

import math
import time


def run_physics_check(log=print) -> None:
    import numpy as np

    from plasma_lab import orbits as O
    from plasma_lab import pic as PIC
    from plasma_lab import waves as WV
    g = O.run_gyro("electron", 1000, 0.01, 30, periods=2.0, steps_per=256)
    e = O.run_exb("proton", 100, 0.1, 1e4, periods=6.0)
    mr = O.run_mirror("proton", 1000, 1.0, 0.5, 4.0, 60.0, bounces=2.0)
    x, psi, _it = WV.solve_pb(5.0)
    wp, wc = WV.plasma_frequency(1e18), 1.602176634e-19 * 0.2 / 9.1093837015e-31
    n2 = [v for v, _e in WV.n2_eigen(1.5 * wp, wp, wc, 60)]
    ah = sorted(WV.appleton_hartree(1.5 * wp, wp, wc, 60))
    rows = [
        ("gyration: Boris against the exact helix, 256 steps per turn (in r_L)", float(np.max(np.linalg.norm(g["x"] - g["exact"], axis=1)) / g["rl"]), 0.0, 1e-3),
        ("E x B drift against E/B (relative)", float(O.mean_drift(e["t"], e["x"], e["period"])[0] / e["drift"] - 1), 0.0, 1e-4),
        ("magnetic mirror: bounce period against 2 pi L / v_perp (relative)", O.bounce(mr["t"], mr["x"][:, 2])[0] / mr["tb"] - 1, 0.0, 1e-3),
        ("Debye: finite differences against Gouy-Chapman, e phi0/kT = 5", float(np.max(np.abs(psi - WV.gouy_chapman(x, 5.0)))), 0.0, 1e-4),
        ("Debye: shielding charge against Grahame (relative)", WV.shielding_charge(x, psi) / WV.grahame(5.0) - 1, 0.0, 1e-4),
        ("cold plasma: eigenvalues against Appleton-Hartree at 1.5 w_p, 60 deg", float(max(abs(a - b) for a, b in zip(n2, ah))), 0.0, 1e-9),
        ("two-stream: largest growth rate 1/(2 sqrt 2) from the quartic", PIC.growth_roots(math.sqrt(3 / 8)), 1 / (2 * math.sqrt(2)), 1e-9),
    ]
    for name, got, want, tol in rows:
        log(f"{'ok' if abs(got - want) <= tol else 'WRONG'}: {name}: {got:.8g} (expected {want:.8g})")
        if not abs(got - want) <= tol:
            raise RuntimeError(name)


def run_window_check(log=print) -> None:
    import tkinter as tk

    from plasma_lab.gui import App
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    app = App(root)
    for s in ("dönme başlat", "E×B start", "grad b başlat", "manyetik ayna başlat", "debye start", "soğuk plazma başlat", "two-stream parçacık 2000 başlat"):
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
