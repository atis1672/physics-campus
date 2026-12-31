"""What the user does with a small graph (lab_common.view3d.Plot): zoom with the wheel, move by dragging, back with a double
click, read values under the pointer, switch an axis between linear and logarithmic, send a point to the measurement table.

Rules that keep the picture honest:
- the value shown at a point is the value in the data (the vertex nearest to the pointer), never one read off the pixels; away
  from the data the box gives the place of the pointer and says so with "≈";
- a logarithmic axis cannot show zero or a negative number. Such points of a line fall to the lower edge, markers become a small
  triangle there, points with x <= 0 are left out, and a line under the title counts them. Nothing is replaced by a small
  positive number;
- a curve is cut at the edge of the picture and not bent along it.

The mathematics (clipping, limits, windows) is in functions without Tk, so that it is tested without a window."""
from __future__ import annotations

import math
import tkinter as tk
from dataclasses import dataclass

import numpy as np

from lab_common.decimals import shown
from lab_common.textsize import fnt

MAX_ZOOM = 1e4                       # the narrowest window: this fraction of the whole axis
AUTO_DECADES = 16                    # a logarithmic axis chosen by a page shows at most this many decades under its top (rounding noise is below)
USER_DECADES = 8                     # the same for an axis that the user switched to logarithmic (the wheel shows the rest)
SNAP = 16                            # pixels: a point of the data this near to the pointer is read
DROP = 50.0                          # zero on a logarithmic axis lies infinitely far below: this many heights, a line down is vertical
LOGGED = ("dB", "dBm")               # units that are logarithms already


@dataclass
class Hit:
    """A point of the data under the pointer. lo, hi: the edges of a bar; err: its uncertainty when the graph has one."""
    series: int
    index: int
    kind: str
    name: str
    x: float
    y: float
    err: float | None
    px: float
    py: float
    lo: float | None = None
    hi: float | None = None


# ------------------------------------------------------------------------------------------------- without a window
def clip_line(px, py, box) -> list:
    """The parts of a polyline inside box (left, top, right, bottom), as a list of n x 2 arrays; each part is cut exactly where
    the line crosses the edge (Liang and Barsky's method, all segments at once)."""
    x0, y0, x1, y1 = box
    px, py = np.asarray(px, float), np.asarray(py, float)
    if len(px) < 2:
        return []
    if px.min() >= x0 and px.max() <= x1 and py.min() >= y0 and py.max() <= y1:
        return [np.column_stack([px, py])]
    dx, dy = np.diff(px), np.diff(py)
    lo, hi = np.zeros(len(dx)), np.ones(len(dx))
    for p, q in ((-dx, px[:-1] - x0), (dx, x1 - px[:-1]), (-dy, py[:-1] - y0), (dy, y1 - py[:-1])):
        with np.errstate(divide="ignore", invalid="ignore"):
            r = q / p
        lo = np.where(p < 0, np.maximum(lo, r), lo)
        hi = np.where(p > 0, np.minimum(hi, r), hi)
        hi = np.where((p == 0) & (q < 0), -1.0, hi)
    keep = lo <= hi
    out, part = [], []
    for i in np.nonzero(keep)[0].tolist():
        a = (px[i] + lo[i] * dx[i], py[i] + lo[i] * dy[i])
        b = (px[i] + hi[i] * dx[i], py[i] + hi[i] * dy[i])
        if part and part[-1][0] == i - 1 and part[-1][1] == 1.0 and lo[i] == 0.0:
            part.append((i, hi[i], b))
        else:
            if part:
                out.append(np.array([q[2] for q in part]))
            part = [(i, -1.0, a), (i, hi[i], b)]
    if part:
        out.append(np.array([q[2] for q in part]))
    return out


def centres(q) -> np.ndarray:
    """x of every value of a series: the middle of the bar for bars."""
    x = np.asarray(q[1], float).ravel()
    return 0.5 * (x[1:] + x[:-1]) if q[0] == "bars" and len(x) == np.size(q[2]) + 1 else x


def can_log(series, axis: str, label: str = "", categories: bool = False) -> bool:
    """A logarithmic axis makes sense: numbers and not names on it, not decibels, at least two different positive values, and no
    more negative values than positive ones."""
    if categories or label.strip() in LOGGED:
        return False
    v = [(np.asarray(q[1], float).ravel() if axis == "x" else np.asarray(q[2], float).ravel()) for q in series]
    v = np.concatenate(v) if v else np.zeros(0)
    v = v[np.isfinite(v)]
    pos = v[v > 0]
    return len(pos) > 1 and float(pos.max()) > float(pos.min()) and len(pos) >= int((v < 0).sum())


def positive_limits(series, axis: str, given=None, decades: float = AUTO_DECADES):
    """Limits of a logarithmic axis from the positive values (inside given, the limits the page set, if any)."""
    v = [(np.asarray(q[1], float).ravel() if axis == "x" else np.asarray(q[2], float).ravel()) for q in series]
    v = np.concatenate(v) if v else np.zeros(0)
    v = v[np.isfinite(v) & (v > 0)]
    if given is not None and np.any((v >= given[0]) & (v <= given[1])):
        v = v[(v >= given[0]) & (v <= given[1])]
    if not len(v):
        return None
    hi = float(given[1]) if given is not None and given[1] > 0 else float(v.max())
    return max(float(v.min()), hi * 10.0 ** -decades), hi


def log_limits(floor: float, *values):
    """ylim of a logarithmic axis that a page starts at floor or at the smallest positive value, with room above the top; the
    values below floor stay in the data (and in what the pointer reads) and run out of the picture."""
    v = np.concatenate([np.asarray(q, float).ravel() for q in values])
    v = v[np.isfinite(v) & (v > 0)]
    if not len(v):
        return None
    lo, hi = max(float(v.min()), floor), max(float(v.max()), floor)
    return (lo, hi * (hi / lo) ** 0.06) if hi > lo else (0.5 * lo, 2 * lo)


def not_drawable(series, logx: bool, logy: bool, xlim=None) -> tuple[int, int]:
    """How many values a logarithmic axis cannot show: (points with x <= 0, points with y <= 0). An empty bar (0) is simply not
    drawn on any axis and is not counted."""
    nx = ny = 0
    for q in series:
        x, y = centres(q), np.asarray(q[2], float).ravel()
        n = min(len(x), len(y))
        x, y = x[:n], y[:n]
        ok = np.isfinite(x) & np.isfinite(y)
        if xlim is not None:
            ok &= (x >= xlim[0]) & (x <= xlim[1])
        if logx:
            nx += int((ok & (x <= 0)).sum())
            ok &= x > 0
        if logy:
            ny += int((ok & ((y < 0) if q[0] == "bars" else (y <= 0))).sum())
    return nx, ny


def zoomed(window, extent, at: float, factor: float):
    """The window (lo, hi) made factor times narrower around the value at, inside extent."""
    lo, hi = window
    whole = extent[1] - extent[0]
    least = max(whole / MAX_ZOOM, 1e-9 * max(abs(extent[0]), abs(extent[1])))
    w = min(max((hi - lo) / factor, least), whole)
    u = (at - lo) / (hi - lo)
    return moved((at - u * w, at - u * w + w), extent)


def moved(window, extent):
    """The window pushed back inside extent, with its width kept."""
    lo, hi = window
    w = min(hi - lo, extent[1] - extent[0])
    lo = min(max(lo, extent[0]), extent[1] - w)
    return lo, lo + w


def fine_log_ticks(a: float, b: float) -> list:
    """Ticks (exponent, label) of a logarithmic axis that covers less than a decade or two: 1, 2, 5, else round numbers."""
    lo, hi = 10.0 ** a, 10.0 ** b
    got = [m * 10.0 ** k for k in range(math.floor(a) - 1, math.ceil(b) + 1) for m in (1, 2, 5)]
    got = [v for v in got if lo * (1 - 1e-9) <= v <= hi * (1 + 1e-9)]
    if len(got) < 2:
        mag = 10.0 ** math.floor(math.log10(hi - lo))
        for st in (m * mag for m in (1, 0.5, 0.2, 0.1)):   # the largest round step that gives two ticks or more
            got = [n * st for n in range(math.ceil(lo / st - 1e-9), math.floor(hi / st + 1e-9) + 1)]
            if len(got) >= 2:
                break
        return [(math.log10(v), tick_text(v, st)) for v in got if v > 0]
    return [(math.log10(v), f"{v:g}" if 1e-3 <= v < 1e5 else f"{v:.0e}".replace("e+0", "e").replace("e-0", "e-").replace("e+", "e")) for v in got]


def tick_text(v: float, step: float) -> str:
    """A tick with as many digits as the step needs (a zoomed axis: 1332.45 and 1332.50, not twice 1332.5)."""
    if abs(v) < 1e-9 * step:
        return "0"
    digits = max(6, int(math.floor(math.log10(abs(v)) + 1e-9) - math.floor(math.log10(step) + 1e-9)) + 1)
    return f"{v:.{min(digits, 15)}g}"


def value_text(v: float) -> str:
    return f"{v:.6g}".replace("e+0", "e").replace("e-0", "e-").replace("e+", "e")


# ----------------------------------------------------------------------------------------------------- the graph's part
class PlotView:
    """Mixed into Plot (a tk.Canvas). Plot.redraw draws inside the window that this class keeps; a new graph (other axes) starts
    whole, the same graph drawn again (an animation) keeps what the user chose."""

    def init_view(self):
        self.lang = None                       # tr or en; None: the language of the program
        self.on_send = None                    # called with a Hit: "add the point to the measurement table"
        self.on_big = None                     # called with the graph: "fill the window", or back to its place
        self.big = False
        self._over = {"x": None, "y": None}    # the user's choice of a logarithmic axis, None: as the page drew it
        self._zoom = None                      # (a, b, c, d) in axis units (exponents on a logarithmic axis)
        self._full = None                      # the same for the whole graph
        self._key = None
        self.stamp = 0                         # counts the graphs shown: which ones a run drew (lab_common.runlog)
        self._eff = self._eff_of = None        # the spec with the user's axes
        self._tf = None                        # how the last drawing turned values into pixels
        self._hits = None
        self._pointer = None
        self.hit = self.pinned = None          # the point under the pointer; the point that was clicked
        self._press = None
        self._menu = None
        self.configure(cursor="crosshair")
        self.bind("<Motion>", self._on_motion)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<B1-Motion>", self._on_drag)
        self.bind("<ButtonRelease-1>", self._on_release)
        self.bind("<Double-Button-1>", self._on_double)
        self.bind("<MouseWheel>", self._on_wheel)
        self.bind("<Button-4>", lambda e: self._on_wheel(e, 1.0))
        self.bind("<Button-5>", lambda e: self._on_wheel(e, -1.0))
        for b in ("<Button-3>", "<Button-2>") if self.tk.call("tk", "windowingsystem") == "aqua" else ("<Button-3>",):
            self.bind(b, self._on_menu)

    def create_text(self, *a, **kw):
        """Every word of the graph passes here: decimal commas where the language has them."""
        if "text" in kw:
            kw["text"] = shown(kw["text"], getattr(self, "lang", None))
        return super().create_text(*a, **kw)

    def tr(self, key, **kw) -> str:
        from lab_common.settings import shared_language
        from lab_common.texts import COMMON
        s = COMMON[key][0 if (self.lang or shared_language()) == "tr" else 1]
        return shown(s.format(**kw), self.lang) if kw else s

    # ------------------------------------------------------------------ what is drawn
    def new_spec(self):
        """Plot.show put a graph in self.spec."""
        s = self.spec
        self.stamp += 1
        self._eff = None
        if s is None or not s["series"]:
            return
        key = (s["xlabel"], s["ylabel"], bool(s["logx"]), bool(s["logy"]), bool(s["xticks"]))
        if key != self._key:
            self._key, self._over, self._zoom, self.pinned = key, {"x": None, "y": None}, None, None
        elif self.pinned is not None and not self._still_there(self.pinned):
            self.pinned = None

    def _still_there(self, h) -> bool:
        ser = self.spec["series"]
        if h.series >= len(ser) or ser[h.series][4] != h.name or ser[h.series][0] != h.kind:
            return False
        x, y = centres(ser[h.series]), np.asarray(ser[h.series][2], float).ravel()
        return bool(h.index < min(len(x), len(y)) and x[h.index] == h.x and y[h.index] == h.y)

    def effective(self):
        """The spec with the user's choice of axes, and the line that counts what a logarithmic axis cannot show."""
        s = self.spec
        if s is None:
            return None
        if self._eff is not None and self._eff_of is s:
            return self._eff
        e = dict(s)
        for ax in "xy":
            want, have = self._over[ax], bool(s["log" + ax])
            if want is None or want == have:
                continue
            if want:
                lim = positive_limits(s["series"], ax, s[ax + "lim"], USER_DECADES) if self.log_possible(ax) else None
                if lim is None:
                    continue
                e["log" + ax], e[ax + "lim"] = True, lim
            else:
                e["log" + ax] = False
                if s[ax + "lim"] is not None:              # limits of a logarithmic axis leave decades of room at the top
                    v = np.concatenate([np.asarray(q[1 if ax == "x" else 2], float).ravel() for q in s["series"]])
                    v = v[np.isfinite(v)]
                    top = min(float(s[ax + "lim"][1]), (1.06 if ax == "y" else 1.0) * float(v.max())) if len(v) else float(s[ax + "lim"][1])
                    e[ax + "lim"] = (0.0 if ax == "y" else float(s[ax + "lim"][0]), top)
        if e["logy"] and not e["ylim"]:                    # rounding noise (1e-300) must not stretch the axis
            v = positive_limits(s["series"], "y", None)
            raw = [np.asarray(q[2], float).ravel() for q in s["series"]]
            raw = np.concatenate(raw) if raw else np.zeros(0)
            raw = raw[np.isfinite(raw) & (raw > 0)]
            if v is not None and v[0] > float(raw.min()):
                e["ylim"] = (v[0], v[1] * 10.0 ** (0.06 * math.log10(v[1] / v[0])))
        nx, ny = not_drawable(s["series"], e["logx"], e["logy"], e["xlim"] if not e["logx"] or self._over["x"] is None else None)
        e["note2"] = "  ".join(([self.tr("gv_log_x", n=nx)] if nx else []) + ([self.tr("gv_log_y", n=ny)] if ny else []))
        self._eff, self._eff_of = e, s
        return e

    def log_possible(self, axis: str) -> bool:
        s = self.spec
        if not self.has_data():
            return False
        return bool(s["log" + axis]) or can_log(s["series"], axis, s[axis + "label"], categories=axis == "x" and bool(s["xticks"]))

    def is_log(self, axis: str) -> bool:
        e = self.effective()
        return bool(e and e["log" + axis])

    def set_log(self, axis: str, on: bool) -> bool:
        """The user's choice for one axis; returns whether the axis is logarithmic now."""
        if self.spec is None:
            return False
        self._over[axis] = None if bool(on) == bool(self.spec["log" + axis]) else bool(on)
        self._zoom, self._eff = None, None
        self.redraw()
        return self.is_log(axis)

    # ------------------------------------------------------------------ window
    def window(self, a, b, c, d):
        """The part of the axes to draw; a, b, c, d: the whole graph (called by Plot.redraw)."""
        self._full = (a, b, c, d)
        return (self._zoom if self.has_data() else None) or self._full

    def has_data(self) -> bool:
        return self.spec is not None and bool(self.spec["series"])

    def axis_place(self, px, py):
        """The place of a pixel in axis units (exponents on a logarithmic axis)."""
        t = self._tf
        return (t["a"] + (px - t["x0"]) / (t["x1"] - t["x0"]) * (t["b"] - t["a"]), t["c"] + (t["y1"] - py) / (t["y1"] - t["y0"]) * (t["d"] - t["c"]))

    def extent(self):
        """How far the window can go: the whole graph, and the data where the page cut the axes shorter than the data."""
        a, b, c, d = self._full
        e = self.effective()
        out = []
        for (lo, hi), i, log in (((a, b), 1, e["logx"]), ((c, d), 2, e["logy"])):
            for q in e["series"]:
                v = np.asarray(q[i], float).ravel()
                v = v[np.isfinite(v)]
                if log:
                    v = np.log10(v[v > 0])
                if len(v):
                    lo, hi = min(lo, float(v.min())), max(hi, float(v.max()))
            out.append((lo, hi))
        return out

    def zoom_at(self, px, py, factor, axes="xy"):
        """factor > 1: nearer, around the pixel px, py; axes: "x", "y" or both."""
        t = self._tf
        if t is None or self._full is None or not self.has_data():
            return
        at = self.axis_place(px, py)
        a, b, c, d = self._zoom or self._full
        (ex, ey) = self.extent()
        u = min(max((px - t["x0"]) / (t["x1"] - t["x0"]), 0.0), 1.0)
        v = min(max((t["y1"] - py) / (t["y1"] - t["y0"]), 0.0), 1.0)
        if "x" in axes:
            a, b = zoomed((a, b), ex, a + u * (b - a), factor)
        if "y" in axes:
            c, d = zoomed((c, d), ey, c + v * (d - c), factor)
        self._set_window((a, b, c, d))
        for _ in range(2):                                 # wider tick labels or a row for the legend moved the frame: the place
            t2 = self._tf                                  # under the pointer stays where the pointer is
            if self._zoom is None or t2 is None or all(t2[k] == t[k] for k in ("x0", "x1", "y0", "y1")):
                break
            t, (a, b, c, d) = t2, self._zoom
            u, v = (px - t["x0"]) / (t["x1"] - t["x0"]), (t["y1"] - py) / (t["y1"] - t["y0"])
            if "x" in axes and 0 <= u <= 1:
                a, b = moved((at[0] - u * (b - a), at[0] - u * (b - a) + (b - a)), ex)
            if "y" in axes and 0 <= v <= 1:
                c, d = moved((at[1] - v * (d - c), at[1] - v * (d - c) + (d - c)), ey)
            self._set_window((a, b, c, d))

    def pan_by(self, dx, dy, start=None):
        """Move the picture by pixels (from the window start, or the present one)."""
        t = self._tf
        if t is None or self._full is None or not self.has_data():
            return
        a, b, c, d = start or self._zoom or self._full
        ex, ey = self.extent()
        sx, sy = dx / (t["x1"] - t["x0"]) * (b - a), dy / (t["y1"] - t["y0"]) * (d - c)
        self._set_window((*moved((a - sx, b - sx), ex), *moved((c + sy, d + sy), ey)))

    def _set_window(self, w):
        full = self._full
        same = all(abs(p - q) <= 1e-9 * max(full[1] - full[0] if i < 2 else full[3] - full[2], 1e-300) for i, (p, q) in enumerate(zip(w, full)))
        new = None if same else tuple(w)
        if new != self._zoom:
            self._zoom = new
            self.redraw()

    def is_zoomed(self) -> bool:
        return self._zoom is not None

    def reset_view(self, draw: bool = True):
        """The whole graph again (a double click, or a new run)."""
        had = self._zoom is not None or self.pinned is not None
        self._zoom = self.pinned = None
        if had and draw:
            self.redraw()

    # ------------------------------------------------------------------ pixels
    def set_transform(self, X, Y, a, b, c, d, x0, x1, y0, y1, logx, logy):
        self._tf = {"X": X, "Y": Y, "a": a, "b": b, "c": c, "d": d, "x0": x0, "x1": x1, "y0": y0, "y1": y1, "logx": logx, "logy": logy}
        self._hits = None

    def pixels(self, x, y, clamp: bool = False):
        """Pixels of values. On a logarithmic axis zero and less lie far below the picture (y) or are nan (x)."""
        t = self._tf
        x, y = np.asarray(x, float), np.asarray(y, float)
        with np.errstate(divide="ignore", invalid="ignore"):
            u = np.log10(np.where(x > 0, x, np.nan)) if t["logx"] else x
            v = np.log10(np.where(y > 0, y, np.nan)) if t["logy"] else y
        h = t["y1"] - t["y0"]
        px = t["x0"] + (u - t["a"]) / (t["b"] - t["a"]) * (t["x1"] - t["x0"])
        py = t["y1"] - (v - t["c"]) / (t["d"] - t["c"]) * h
        if t["logy"]:
            py = np.where(np.isfinite(y) & (y <= 0), t["y1"] + DROP * h, py)
        if clamp:
            py = np.clip(py, t["y0"], t["y1"])
        return px, py

    def line_parts(self, x, y) -> list:
        """The visible parts of a curve in pixels. Missing values (nan) are bridged, as the pages expect."""
        t = self._tf
        x, y = np.asarray(x, float).ravel(), np.asarray(y, float).ravel()
        k = np.isfinite(x) & np.isfinite(y)
        if t["logx"]:
            k &= x > 0
        if k.sum() < 2:
            return []
        px, py = self.pixels(x[k], y[k])
        m = 0.02 * (t["y1"] - t["y0"])
        return clip_line(px, py, (t["x0"] - 0.5, t["y0"] - m, t["x1"] + 0.5, t["y1"] + m))

    # ------------------------------------------------------------------ reading
    def nearest(self, px, py):
        """The point of the data to read at a pixel, or None when none is near. Over a bar chart the bar of that column."""
        t, s = self._tf, self.effective()
        if t is None or s is None or not (t["x0"] - 3 <= px <= t["x1"] + 3 and t["y0"] - 3 <= py <= t["y1"] + 3):
            return None
        best = None
        for i, q in enumerate(s["series"]):
            y = np.asarray(q[2], float).ravel()
            x = centres(q)
            n = min(len(x), len(y))
            if not n:
                continue
            x, y = x[:n], y[:n]
            if q[0] == "bars" and np.size(q[1]) == np.size(q[2]) + 1:
                e = np.asarray(q[1], float).ravel()
                ex, _ = self.pixels(e, np.ones_like(e))
                k = int(np.searchsorted(np.where(np.isfinite(ex), ex, -np.inf), px, side="right")) - 1
                if not 0 <= k < n or not np.isfinite(y[k]):
                    continue
                qx, qy = self.pixels(x[k], y[k], clamp=True)
                qx = 0.5 * (max(float(ex[k]) if np.isfinite(ex[k]) else t["x0"], t["x0"]) + min(float(ex[k + 1]), t["x1"]))
                dist = min(abs(float(qy) - py), 12.0) + (3.0 if y[k] == 0 else 0.0)        # side by side bars: the filled one
                h = Hit(i, k, q[0], q[4], float(x[k]), float(y[k]), None, qx, float(qy), float(e[k]), float(e[k + 1]))
            else:
                qx, qy = self.pixels(x, y)
                low = t["logy"] & np.isfinite(y) & (y <= 0)
                qy = np.where(low, t["y1"], qy)
                with np.errstate(invalid="ignore"):
                    seen = (qx >= t["x0"] - 2) & (qx <= t["x1"] + 2) & (qy >= t["y0"] - 4) & (qy <= t["y1"] + 4)
                    d2 = np.where(seen, (qx - px) ** 2 + (qy - py) ** 2, np.inf)
                k = int(np.argmin(d2))
                dist = math.sqrt(float(d2[k])) if np.isfinite(d2[k]) else np.inf
                if dist > SNAP:
                    continue
                err = None
                if len(q) > 5 and np.size(q[5]) > k:
                    ev = float(np.asarray(q[5], float).ravel()[k])
                    err = ev if math.isfinite(ev) and ev > 0 else None
                h = Hit(i, k, q[0], q[4], float(x[k]), float(y[k]), err, float(qx[k]), float(qy[k]))
            if best is None or dist < best[0]:
                best = (dist, h)
        return best[1] if best else None

    def values_at(self, px, py) -> tuple[float, float]:
        """The place of a pixel in the units of the axes."""
        t = self._tf
        x, y = self.axis_place(px, py)
        return (10.0 ** x if t["logx"] else x), (10.0 ** y if t["logy"] else y)

    def x_name(self) -> str:
        return (self.spec["xlabel"] if self.spec else "") or "x"

    def y_name(self) -> str:
        return (self.spec["ylabel"] if self.spec else "") or "y"

    def category(self, x):
        """The name under a column of a chart with names on its x axis."""
        for v, lab in (self.spec or {}).get("xticks") or ():
            if abs(v - x) <= 0.5:
                return lab
        return None

    def reading(self, h: Hit) -> list[str]:
        """The lines of the box beside a point."""
        out = [h.name] if h.name else []
        cat = self.category(h.x)
        if cat is not None:
            out.append(str(cat))
        elif h.lo is not None:
            out.append(f"{self.x_name()}: {value_text(h.lo)} … {value_text(h.hi)}")
        else:
            out.append(f"{self.x_name()}: {value_text(h.x)}")
        out.append(f"{self.y_name()}: {value_text(h.y)}" + (f" ± {h.err:.2g}" if h.err else ""))
        return out

    # ------------------------------------------------------------------ what lies over the graph
    def after_draw(self):
        """Drawn last by Plot.redraw: the menu dots, the frame that shows a zoomed graph, the clicked point, the pointer."""
        p = self.pal
        self.configure(highlightbackground=p["accent"] if self._zoom is not None and self.has_data() else p["line"])
        if self._tf is None or not self.has_data():
            return
        w = self.winfo_width()
        col = p["accent"] if self._zoom is not None or self._over != {"x": None, "y": None} else p["muted"]
        self.create_rectangle(w - 11, 2, w - 1, 20, fill=p["surface"], outline="", tags="dots")
        for i in range(3):                                 # in the margin right of the title: three dots open the menu
            self.create_oval(w - 7, 6 + 4 * i, w - 5, 8 + 4 * i, fill=col, outline=col, tags="dots")
        if self.on_big is not None:                        # left of the dots: two arrows apart fill the window, two towards each other bring it back
            from lab_common import icons
            self.create_rectangle(w - 30, 2, w - 13, 20, fill=p["surface"], outline="", tags="big")
            pic = icons.photo(self, "shrink" if self.big else "grow", p["ink"] if self.big else p["muted"], 15)
            if pic is not None:
                self.create_image(w - 22, 11, image=pic, tags="big")
        if self.pinned is not None:
            self._draw_point(self.pinned, "pin")
        self._draw_hover()

    def _on_dots(self, e) -> bool:
        return self.has_data() and e.x >= self.winfo_width() - 14 and e.y <= 20

    def _on_big_button(self, e) -> bool:
        w = self.winfo_width()
        return self.on_big is not None and self.has_data() and w - 32 <= e.x < w - 14 and e.y <= 20

    def _box(self, lines, px, py, tag, colour):
        """A box with text beside a place, kept inside the canvas."""
        p, w, h = self.pal, self.winfo_width(), self.winfo_height()
        lines = [shown(s, self.lang) for s in lines]
        item = self.create_text(0, 0, anchor="nw", text="\n".join(lines), fill=p["ink"], font=fnt("TkDefaultFont", 8), tags=tag)
        x0, y0, x1, y1 = self.bbox(item)
        if x1 - x0 + 12 > w:                               # a long axis name on a narrow graph: the value on a line of its own
            self.itemconfigure(item, text="\n".join(s.replace(": ", ":\n  ").replace(" ≈ ", " ≈\n  ") for s in lines))
            x0, y0, x1, y1 = self.bbox(item)
        bw, bh = x1 - x0 + 8, y1 - y0 + 4
        x = px + 10 if px + 10 + bw <= w - 2 else px - 10 - bw
        x = min(max(x, 2), max(w - 2 - bw, 2))
        y = min(max(py - bh - 8 if py - bh - 8 >= 2 else py + 10, 2), max(h - 2 - bh, 2))
        self.move(item, x + 4 - x0, y + 2 - y0)
        self.create_rectangle(x, y, x + bw, y + bh, fill=p["surface"], outline=colour, tags=tag)
        self.tag_raise(item)
        return x, y, x + bw, y + bh

    def _draw_point(self, h, tag):
        t, p = self._tf, self.pal
        if h.lo is not None:
            px, py = self.pixels(h.x, h.y, clamp=True)
        else:
            px, py = self.pixels(h.x, h.y)
            if t["logy"] and h.y <= 0:
                py = t["y1"]
        px, py = float(px), float(py)
        if not (t["x0"] - 3 <= px <= t["x1"] + 3 and t["y0"] - 4 <= py <= t["y1"] + 4):
            return None                                    # outside the window
        self.create_oval(px - 4, py - 4, px + 4, py + 4, outline=p["ink"], width=2 if tag == "pin" else 1, tags=tag)
        return self._box(self.reading(h), px, py, tag, p["accent"] if tag == "pin" else p["muted"])

    def _draw_hover(self):
        self.delete("hover")
        self.hit = None
        if self._pointer is None or self._tf is None or not self.has_data():
            return
        px, py = self._pointer
        t, p, w = self._tf, self.pal, self.winfo_width()
        if py <= 20 and px >= w - 14 or self.on_big is not None and py <= 20 and w - 32 <= px < w - 14:
            self._box([self.tr("gv_tip_dots") if px >= w - 14 else self.tr("gv_tip_small" if self.big else "gv_tip_big")], w - 60, 12, "hover", p["line"])
            return
        if not (t["x0"] <= px <= t["x1"] and t["y0"] <= py <= t["y1"]):
            return
        h = self.hit = self.nearest(px, py)
        cx, cy = (h.px, h.py) if h is not None else (px, py)
        self.create_line(cx, t["y0"], cx, t["y1"], fill=p["muted"], dash=(2, 2), tags="hover")
        self.create_line(t["x0"], cy, t["x1"], cy, fill=p["muted"], dash=(2, 2), tags="hover")
        if h is not None:
            if self.pinned is None or (h.series, h.index) != (self.pinned.series, self.pinned.index):
                self._draw_point(h, "hover")
        else:
            x, y = self.values_at(px, py)
            cat = self.category(x)
            self._box(([str(cat)] if cat is not None else [f"{self.x_name()} ≈ {x:.4g}"]) + [f"{self.y_name()} ≈ {y:.4g}"], px, py, "hover", p["line"])

    # ------------------------------------------------------------------ mouse
    def _on_motion(self, e):
        self._pointer = (e.x, e.y)
        self.configure(cursor="hand2" if self._on_dots(e) or self._on_big_button(e) else "crosshair")
        self._draw_hover()

    def _on_leave(self, _e=None):
        self._pointer = self.hit = None
        self.delete("hover")

    def _on_press(self, e):
        self._press = None
        if self._tf is None or not self.has_data():
            return None
        if self._on_dots(e):
            return self._on_menu(e)
        if self._on_big_button(e):
            self._on_leave()
            return self.on_big(self)
        self._press = {"at": (e.x, e.y), "window": self._zoom or self._full, "moved": False}
        return None

    def _on_drag(self, e):
        q = self._press
        if q is None or self._tf is None:
            return
        dx, dy = e.x - q["at"][0], e.y - q["at"][1]
        if not q["moved"] and abs(dx) + abs(dy) < 4:
            return
        q["moved"] = True
        self._pointer = None
        self.configure(cursor="fleur")
        self.pan_by(dx, dy, q["window"])

    def _on_release(self, e):
        q, self._press = self._press, None
        self.configure(cursor="crosshair")
        if q is None or q["moved"]:
            return
        h = self.nearest(e.x, e.y)                         # a click picks the point, a click on it again (or beside the data) lets it go
        same = h is not None and self.pinned is not None and (h.series, h.index) == (self.pinned.series, self.pinned.index)
        self.pinned = None if same else h
        self.redraw()

    def _on_double(self, e):
        self._press = None
        if self._on_big_button(e):                         # the second of two quick clicks on the button
            return
        self.reset_view()

    def _on_wheel(self, e, steps=None):
        if steps is None:
            d = e.delta
            steps = d * 0.5 if self.tk.call("tk", "windowingsystem") == "aqua" else d / 120
        steps = min(max(steps, -3.0), 3.0)
        t = self._tf
        if t is None or not steps:
            return "break"
        axes = "x" if e.y > t["y1"] or e.state & 0x1 else "y" if e.x < t["x0"] or e.state & 0x4 else "xy"      # Shift, Ctrl or over an axis
        self.zoom_at(e.x, e.y, 1.25 ** steps, axes)
        return "break"

    # ------------------------------------------------------------------ menu
    def menu_items(self, h=None) -> list:
        """(kind, text, enabled, action) of the menu; kind: command, check, line or note. h: the point that was under the pointer."""
        h = h or self.pinned
        out = []
        if self.on_send is not None:
            text = self.tr("gv_send", x=value_text(h.x), y=value_text(h.y)) if h is not None else self.tr("gv_send_none")
            out += [("command", text, h is not None, lambda: self.on_send(h)), ("line", "", True, None)]
        for ax in "xy":
            out.append(("check" if self.is_log(ax) else "uncheck", self.tr("gv_log" + ax), self.log_possible(ax), lambda ax=ax: self.set_log(ax, not self.is_log(ax))))
        out.append(("line", "", True, None))
        t = self._tf
        mid = (0.5 * (t["x0"] + t["x1"]), 0.5 * (t["y0"] + t["y1"])) if t else (0, 0)
        at = self._pointer if self._pointer and t and t["x0"] <= self._pointer[0] <= t["x1"] and t["y0"] <= self._pointer[1] <= t["y1"] else mid
        out += [("command", self.tr("gv_in"), True, lambda: self.zoom_at(*at, 1.6)), ("command", self.tr("gv_out"), True, lambda: self.zoom_at(*at, 1 / 1.6)),
                ("command", self.tr("gv_reset"), self._zoom is not None or self.pinned is not None, self.reset_view), ("line", "", True, None)]
        if self.on_big is not None:
            out += [("command", self.tr("gv_small" if self.big else "gv_big"), True, lambda: self.on_big(self)), ("line", "", True, None)]
        out += [("note", self.tr(k), False, None) for k in ("gv_tip_pan", "gv_tip_axis", "gv_tip_pick")]
        return out

    def _on_menu(self, e):
        if not self.has_data():
            return "break"
        h = self.nearest(e.x, e.y)
        p = self.pal
        if self._menu is not None:
            self._menu.destroy()
        m = self._menu = tk.Menu(self, tearoff=False, bg=p["surface"], fg=p["ink"], activebackground=p["sel"], activeforeground=p["ink"],
                                 disabledforeground=p["muted"], selectcolor=p["ink"])
        self._checks = []
        for kind, text, on, act in self.menu_items(h):
            if kind == "line":
                m.add_separator()
            elif kind in ("check", "uncheck"):
                var = tk.BooleanVar(master=self, value=kind == "check")
                self._checks.append(var)
                m.add_checkbutton(label=text, variable=var, state="normal" if on else "disabled", command=act)
            else:
                m.add_command(label=text, state="normal" if on else "disabled", **({"command": act} if act else {}))
        self._on_leave()
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()
        return "break"


def to_table(app, plot, h: Hit) -> str:
    """Add a point of a graph to the measurement table of the open tab; the first point also names the columns. The value and the
    uncertainty are those of the data; a point without an uncertainty gets none."""
    from lab_common.measure import MeasureError
    page = app.page.key
    table = app.table_for(page)
    xn = (plot.x_name() if plot.x_name() != "x" else "x")[:60]
    unit = plot.y_name() if plot.y_name() != "y" else ""
    what = h.name or plot.spec["title"]
    yn = (f"{what} [{unit}]" if unit and unit not in what else what or unit or "y")[:60]
    if not table.rows and (table.x_name, table.y_name) == ("x", "y"):
        table.x_name, table.y_name = xn, yn
    try:
        table.add(h.x, h.y, h.err)
    except MeasureError as exc:
        msg = app.t(exc.key, **exc.kw)
        app.say(msg, error=True)
        return msg
    app._measure_follow(page)
    msg = app.t("gv_sent", x=value_text(h.x), y=value_text(h.y), n=len(table.rows))
    source = app.__dict__.setdefault("_table_source", {})      # page -> the graph the last point came from
    last = source.get(page) if len(table.rows) > 1 else (xn, yn)
    other = (last or (table.x_name, table.y_name)) != (xn, yn)
    source[page] = (xn, yn)
    if other:                                              # the user decides: the row can be deleted in the table
        msg += " " + app.t("gv_sent_other", a=" / ".join(last or (table.x_name, table.y_name)), b=f"{xn} / {yn}")
    app.say(msg, error=other)
    return msg
