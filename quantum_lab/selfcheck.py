"""Quick checks that the built program can run (used by --selftest and --guitest): the physics against exact results, and
every experiment of the window for a moment."""
from __future__ import annotations

import time


def run_physics_check(log=print) -> None:
    from quantum_lab import schro as S

    def lev(kind, p, k):
        return float(S.levels(kind, p, k + 1, points=2000)[2][k])
    r = S.packet(0.5, 3.0, 0.6, 0.5)
    rows = [
        ("hbar^2/(2 m_e) = 0.0380998 eV nm^2 (CODATA 2018)", S.C0, 0.0380998212, 1e-9),
        ("infinite well, L = 1 nm: E1 = pi^2 C0", lev("infinite", {"L": 1.0}, 0), 0.3760301621, 1e-8),
        ("harmonic oscillator: E3 = 3.5 hbar omega", lev("harmonic", {"hw": 0.5}, 3), 1.75, 1e-8),
        ("finite well a = 1 nm, V0 = 2 eV: E0 against the transcendental equation", lev("finite", {"a": 1.0, "V0": 2.0}, 0),
         float(S.finite_well_levels(1.0, 2.0, 1.0, 1)[0]), 1e-7),
        ("Morse H2: E0 against hbar omega/2 - (hbar omega/2)^2/(4D)", lev("morse", {"D": 4.7446, "alpha": 19.449, "m": 918.58}, 0),
         float(S.exact_levels("morse", {"D": 4.7446, "alpha": 19.449, "m": 918.58}, 1)[0]), 1e-7),
        ("linear wall F = 1 eV/nm: E0 against the first zero of Airy", lev("linear", {"F": 1.0}, 0), float(S.exact_levels("linear", {"F": 1.0}, 1)[0]), 1e-7),
        ("barrier: transfer matrix against the closed formula", float(S.transmission([0.5], *S.regions_barrier(1.0, 0.5))[0][0]),
         float(S.barrier_exact([0.5], 1.0, 0.5)[0]), 1e-12),
        ("barrier at E = V0: T = 1/(1 + V0 a^2/(4 C0))", float(S.transmission([1.0], *S.regions_barrier(1.0, 0.5))[0][0]), 1 / (1 + 0.25 / (4 * S.C0)), 1e-6),
        ("double barrier: T = 1 at the resonance", max(S.transmission(__import__("numpy").linspace(0.0855, 0.087, 2001), *S.regions_double(0.3, 2.0, 5.0), 0.067)[0]), 1.0, 1e-4),
        ("wave packet: norm kept by Crank-Nicolson", r["norm"], 1.0, 1e-9),
        ("wave packet: transmitted part against T(E) over the packet", float(r["right"][-1]), r["expected"], 2e-3),
    ]
    for name, got, want, tol in rows:
        log(f"{'ok' if abs(got - want) <= tol else 'WRONG'}: {name}: {got:.8g} (expected {want:.8g})")
        if abs(got - want) > tol:
            raise RuntimeError(name)


def run_window_check(log=print) -> None:
    import tkinter as tk

    from quantum_lab.gui import App
    root = tk.Tk()
    errors = []
    root.report_callback_exception = lambda *e: errors.append(e[1])
    app = App(root)
    for s in ("sonsuz kuyu başlat", "finite well start", "harmonik başlat", "çift kuyu başlat", "morse başlat", "doğrusal başlat",
              "engel başlat", "double barrier start", "dalga paketi başlat"):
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
