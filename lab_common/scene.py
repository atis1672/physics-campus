"""Pictures shared by the laboratories: a potential with its levels and wave functions on an energy axis, and plain x–y pictures (PIL)."""
from __future__ import annotations

import functools

import numpy as np

W, H = 640, 480
BG, AXIS, GRID, INK = (14, 17, 26), (120, 128, 145), (34, 39, 52), (205, 210, 220)
POT_FILL, POT_EDGE = (48, 56, 76), (150, 160, 182)
LEFT, RIGHT, TOP, BOTTOM = 62, 50, 70, 44


@functools.lru_cache(maxsize=64)          # a font found once per size: looking a name up searches the font folders every time
def _font(size):
    from PIL import ImageFont
    for name in ("segoeui.ttf", "DejaVuSans.ttf", "Arial.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def nice_ticks(lo, hi, n=5):
    span = hi - lo
    if span <= 0:
        return [lo]
    raw = span / n
    mag = 10 ** np.floor(np.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=10 * mag)
    first = np.ceil(lo / step - 1e-9) * step
    return [0.0 if abs(v) < step * 1e-9 else round(float(v), 12) for v in np.arange(first, hi + step * 1e-6, step)]


class Scene:
    """An energy diagram: x in nm across, energy in eV up."""

    def __init__(self, xlim, ylim, xlabel="x (nm)", ylabel="E (eV)"):
        from PIL import Image

        from lab_common.decimals import pen
        self.xlim, self.ylim = xlim, ylim
        self.img = Image.new("RGB", (W, H), BG)
        self.dr = pen(self.img)
        self.font = _font(15)
        self.small = _font(13)
        d = self.dr
        for v in nice_ticks(*xlim, 6):
            X = self.X(v)
            d.line((X, TOP, X, H - BOTTOM), fill=GRID)
            d.text((X, H - BOTTOM + 6), f"{v:g}", fill=AXIS, font=self.small, anchor="mt")
        for v in nice_ticks(*ylim, 5):
            Y = self.Y(v)
            d.line((LEFT, Y, W - RIGHT, Y), fill=GRID)
            d.text((LEFT - 6, Y), f"{v:g}", fill=AXIS, font=self.small, anchor="rm")
        d.rectangle((LEFT, TOP, W - RIGHT, H - BOTTOM), outline=AXIS)
        d.text(((LEFT + W - RIGHT) / 2, H - 6), xlabel, fill=AXIS, font=self.small, anchor="mb")
        d.text((6, TOP - 10), ylabel, fill=AXIS, font=self.small, anchor="lb")

    def X(self, x):
        return LEFT + (np.asarray(x, float) - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (W - LEFT - RIGHT)

    def Y(self, y):
        return H - BOTTOM - (np.asarray(y, float) - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (H - TOP - BOTTOM)

    def _clip(self, x, y):
        X = np.clip(self.X(x), LEFT, W - RIGHT)
        Y = np.clip(self.Y(y), TOP, H - BOTTOM)
        return list(zip(X.tolist(), Y.tolist()))

    def potential(self, x, v):
        """The potential as a filled region from the bottom of the frame up to V(x)."""
        x, v = np.asarray(x, float), np.asarray(v, float)
        keep = (x >= self.xlim[0]) & (x <= self.xlim[1])
        x, v = x[keep], v[keep]
        if len(x) < 2:
            return
        pts = self._clip(x, v)
        poly = [(pts[0][0], H - BOTTOM)] + pts + [(pts[-1][0], H - BOTTOM)]
        self.dr.polygon(poly, fill=POT_FILL)
        self.dr.line(pts, fill=POT_EDGE, width=2)

    def walls(self, xs):
        """Hard walls (infinite potential) at these x."""
        for x in xs:
            X = float(self.X(x))
            self.dr.rectangle((X - 3, TOP, X + 3, H - BOTTOM), fill=POT_EDGE)

    def level(self, e, x0, x1, colour, label=""):
        y = float(self.Y(e))
        ly = y
        last = getattr(self, "_last_label", None)
        if last is not None and abs(last - ly) < 14:              # labels of close levels (a doublet) are moved apart
            ly = last - 14
        if not TOP <= y <= H - BOTTOM:
            return
        X0, X1 = float(np.clip(self.X(x0), LEFT, W - RIGHT)), float(np.clip(self.X(x1), LEFT, W - RIGHT))
        for xx in np.arange(X0, X1, 10):
            self.dr.line((xx, y, min(xx + 5, X1), y), fill=colour, width=1)
        if label:
            self.dr.text((W - RIGHT + 5, ly), label, fill=colour, font=self.small, anchor="lm")
            self._last_label = ly

    def curve(self, x, y, colour, width=2, base=None, alpha=0.0):
        """A line; with base, filled down (or up) to the line y = base in a darker shade of its colour."""
        x, y = np.asarray(x, float), np.asarray(y, float)
        pts = self._clip(x, y)
        if base is not None and alpha > 0:
            yb = float(np.clip(self.Y(base), TOP, H - BOTTOM))
            shade = tuple(int(BG[i] + (colour[i] - BG[i]) * alpha) for i in range(3))
            self.dr.polygon([(pts[0][0], yb)] + pts + [(pts[-1][0], yb)], fill=shade)
        self.dr.line(pts, fill=colour, width=width)

    def text(self, x, y, s, colour=INK, anchor="lm"):
        self.dr.text((float(self.X(x)), float(self.Y(y))), s, fill=colour, font=self.font, anchor=anchor)
