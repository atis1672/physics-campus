"""The 3D picture of the laboratories: glowing tracks and points on a dark background, drawn with Pillow (no OpenGL needed).

Tracks appear in the order of the laboratory clock. While the camera rests only what is new is drawn, so a shower of ten
thousand pieces still runs smoothly; turning the view draws everything again."""
from __future__ import annotations

import functools

import math
import tkinter as tk

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageTk

from lab_common.decimals import pen, shown
from lab_common.plotview import PlotView, fine_log_ticks, tick_text
from lab_common import textsize
from lab_common.textsize import fnt

BG = (9, 11, 18)


@functools.lru_cache(maxsize=64)          # a font found once per size: looking a name up searches the font folders every time
def _font(size):
    for name in ("segoeui.ttf", "DejaVuSans.ttf", "Arial.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


class View3D(tk.Canvas):
    def __init__(self, master, on_error=None, **kw):
        super().__init__(master, bg="#%02x%02x%02x" % BG, highlightthickness=0, width=640, height=360, **kw)
        self.yaw, self.pitch, self.zoom, self.pan = -0.5, 0.35, 1.0, [0.0, 0.0]
        self.center, self.radius = np.zeros(3), 1.0
        self.image = None                     # a flat picture (PIL) in the middle, behind everything else
        self.frames: list[tuple] = []         # wire: (points n x 3, colour, width, closed)
        self.faces: list[tuple] = []          # translucent quads: (4 x 3 points, colour, alpha)
        self.lines = None                     # dict(a, b, col, w) sorted by time
        self.shown = 0                        # lines drawn so far (0 .. n)
        self.dots = None                      # (points, colours, sizes in px, ring?) drawn fresh every time
        self.labels: list[tuple] = []         # (point, text)
        self.caption: list[str] = []          # text in the upper left corner
        self.legend: list[tuple] = []         # (colour, text) lower left
        self.glow = True
        self.soft = 1.0                       # strength of the glow (a crowded picture needs less)
        self.spin = False
        self._fit_frames = self._fit_pending = False
        self._base = self._layer = None
        self._drawn = 0
        self._key = None
        self._photo = None
        self._item = self.create_image(0, 0, anchor="nw")
        self._drag = None
        self.on_pick = None                   # called with x, y after a click that did not move the camera
        self.bind("<ButtonPress-1>", lambda e: self._start(e, "turn"))
        self.bind("<ButtonPress-3>", lambda e: self._start(e, "pan"))
        self.bind("<ButtonPress-2>", lambda e: self._start(e, "pan"))
        for b in (1, 2, 3):
            self.bind(f"<B{b}-Motion>", self._move)
            self.bind(f"<ButtonRelease-{b}>", self._release)
        self.bind("<Double-Button-1>", lambda _e: self.fit())
        self.bind("<MouseWheel>", lambda e: self.zoom_by(1.1 if e.delta > 0 else 1 / 1.1))
        self.bind("<Button-4>", lambda _e: self.zoom_by(1.1))
        self.bind("<Button-5>", lambda _e: self.zoom_by(1 / 1.1))
        self.bind("<Configure>", lambda _e: self.draw())

    # ------------------------------------------------------------------ camera
    def _start(self, e, mode):
        self._drag, self._moved = (e.x, e.y, mode), False
        self.focus_set()

    def _release(self, e):
        if self._drag is not None and not self._moved and self._drag[2] == "turn" and self.on_pick is not None:
            self.on_pick(e.x, e.y)
        self._drag = None

    def _move(self, e):
        if self._drag is None:
            return
        x, y, mode = self._drag
        self._moved = True
        if mode == "turn":
            self.yaw += (e.x - x) * 0.008
            self.pitch = max(-1.55, min(1.55, self.pitch + (e.y - y) * 0.008))
        else:
            self.pan[0] += e.x - x
            self.pan[1] += e.y - y
        self._drag = (e.x, e.y, mode)
        self.draw()

    def zoom_by(self, f):
        self.zoom = max(0.2, min(30.0, self.zoom * f))
        self.pan = [self.pan[0] * f, self.pan[1] * f]
        self.draw()

    def fit(self):
        self.zoom, self.pan = 1.0, [0.0, 0.0]
        self._fit_pending = self._fit_frames
        self.draw()

    def turn_by(self, degrees):
        self.yaw += math.radians(degrees)
        self.draw()

    def look(self, yaw, pitch, center, radius, fit_frames=False):
        """fit_frames: at the first drawing, move the camera back until the wire frames are all inside the view."""
        self.yaw, self.pitch, self.center, self.radius = yaw, pitch, np.asarray(center, float), float(radius)
        self.zoom, self.pan, self._key = 1.0, [0.0, 0.0], None
        self._fit_frames = self._fit_pending = fit_frames

    def _fit_to_frames(self, w, h):
        pts = [np.asarray(p, float).reshape(-1, 3) for p, *_r in self.frames] + [np.asarray(p, float).reshape(-1, 3) for p, *_r in self.faces]
        if not pts:
            return
        pts = np.concatenate(pts)
        for _ in range(6):                                # perspective changes with the distance, so a few rounds
            x, y, _d = self.project(pts, w, h)
            need = max(float(np.max(np.abs(x - w / 2 - self.pan[0]))) / (0.47 * w), float(np.max(np.abs(y - h / 2 - self.pan[1]))) / (0.45 * h))
            if need <= 1.0:
                break
            self.radius *= need * 1.02
        self._key = None

    def project(self, p, w, h):
        """Screen x, y and depth (larger is nearer) of points; x to the right, z up at yaw = pitch = 0."""
        q = (np.asarray(p, float) - self.center) / self.radius
        c, s = math.cos(self.yaw), math.sin(self.yaw)
        x, d = c * q[..., 0] - s * q[..., 1], s * q[..., 0] + c * q[..., 1]
        cp, sp = math.cos(self.pitch), math.sin(self.pitch)
        z, d = cp * q[..., 2] + sp * d, -cp * d + sp * q[..., 2]
        f = 4.0 / np.maximum(4.0 - d, 0.4)
        k = 0.46 * min(w, h * 1.35) * self.zoom * f
        return w / 2 + self.pan[0] + k * x, h / 2 + self.pan[1] - k * z, d

    # ----------------------------------------------------------------- content
    def set_lines(self, a, b, col, width=1):
        """Straight pieces in the order they appear; col n x 3 (0-255)."""
        n = len(a)
        self.lines = {"a": np.asarray(a, float), "b": np.asarray(b, float), "col": np.asarray(col, np.uint8).reshape(n, 3),
                      "w": np.broadcast_to(np.asarray(width), (n,))}
        self.shown, self._drawn, self._key = 0, 0, None

    def clear(self):
        self.lines = self.dots = self.image = None
        self.shown = self._drawn = 0
        self.labels, self.caption = [], []
        self.soft = 1.0
        self._key = None

    # ----------------------------------------------------------------- drawing
    def _background(self, w, h, k):
        img = Image.new("RGB", (w, h), BG)
        if self.image is not None:
            iw, ih = self.image.size
            f = 0.94 * min(w / iw, h / ih) * self.zoom
            s, t = max(2, int(iw * f)), max(2, int(ih * f))
            img.paste(self.image.resize((s, t), 2), (int((w - s) / 2 + self.pan[0]), int((h - t) / 2 + self.pan[1])))
        solid = [f for f in self.faces if f[2] >= 0.999]
        if solid:                                         # opaque faces (a surface): far ones first, each with a darker edge
            quads = np.stack([np.asarray(f[0], float).reshape(-1, 3)[:4] for f in solid])
            x, y, d = self.project(quads, w, h)
            dr = pen(img)
            for i in np.argsort(d.mean(axis=1)).tolist():
                c = tuple(int(v) for v in solid[i][1])
                dr.polygon(list(zip(x[i].tolist(), y[i].tolist())), fill=c, outline=tuple(int(0.62 * v) for v in c))
        for pts, col, alpha in self.faces:
            if alpha >= 0.999:
                continue
            x, y, _d = self.project(pts, w, h)
            over = Image.new("L", (w, h), 0)
            ImageDraw.Draw(over).polygon(list(zip(x.tolist(), y.tolist())), fill=int(alpha * 255))
            img.paste(Image.new("RGB", (w, h), tuple(int(c) for c in col)), (0, 0), over)
        dr = pen(img)
        for pts, col, width, closed in self.frames:
            x, y, _d = self.project(pts, w, h)
            xy = list(zip(x.tolist(), y.tolist()))
            dr.line(xy + ([xy[0]] if closed else []), fill=tuple(int(c) for c in col), width=max(1, int(width * k)))
        return img

    def _draw_lines(self, layer, lo, hi, w, h, k):
        ln = self.lines
        ax, ay, _ = self.project(ln["a"][lo:hi], w, h)
        bx, by, _ = self.project(ln["b"][lo:hi], w, h)
        keep = (np.maximum(ax, bx) >= 0) & (np.minimum(ax, bx) <= w) & (np.maximum(ay, by) >= 0) & (np.minimum(ay, by) <= h)
        dr = ImageDraw.Draw(layer)
        for x0, y0, x1, y1, c, wd in zip(ax[keep].tolist(), ay[keep].tolist(), bx[keep].tolist(), by[keep].tolist(),
                                         ln["col"][lo:hi][keep].tolist(), ln["w"][lo:hi][keep].tolist()):
            dr.line((x0, y0, x1, y1), fill=(c[0], c[1], c[2]), width=max(1, int(wd * k)))

    def render(self, w, h, k=1.0, cached=False):
        """The picture as a PIL image; k scales line widths and text (saved pictures)."""
        key = (w, h, self.yaw, self.pitch, self.zoom, *self.pan, self.radius, *self.center.tolist())
        n = min(int(self.shown), len(self.lines["a"])) if self.lines is not None else 0
        if not cached or key != self._key or self._base is None or n < self._drawn:
            base, layer, drawn = self._background(w, h, k), Image.new("RGB", (w, h)), 0
        else:
            base, layer, drawn = self._base, self._layer, self._drawn
        if n > drawn:
            self._draw_lines(layer, drawn, n, w, h, k)
        if cached:
            self._base, self._layer, self._drawn, self._key = base, layer, n, key
        top = layer
        if self.dots is not None and len(self.dots[0]):
            top = layer.copy()
            pts, col, size, ring = self.dots
            x, y, d = self.project(pts, w, h)
            size = np.broadcast_to(np.asarray(size, float), x.shape) * k * np.clip(1 + 0.25 * d, 0.5, 1.6)
            dr = ImageDraw.Draw(top)
            for i in np.argsort(d).tolist():
                r = float(size[i])
                c = tuple(int(v) for v in col[i])
                box = (x[i] - r, y[i] - r, x[i] + r, y[i] + r)
                if ring is not None and ring[i]:
                    dr.ellipse(box, outline=c, width=max(1, int(1.6 * k)))
                elif r > 2.5:                                         # a ball with a light side
                    dr.ellipse(box, fill=tuple(int(v * 0.55) for v in c))
                    q = 0.68 * r
                    dr.ellipse((x[i] - q - 0.18 * r, y[i] - q - 0.18 * r, x[i] + q - 0.18 * r, y[i] + q - 0.18 * r), fill=c)
                else:
                    dr.ellipse(box, fill=c)
        img = ImageChops.lighter(base, top)
        if self.glow:
            s = 4
            small = top.resize((max(1, w // s), max(1, h // s)), Image.BILINEAR if hasattr(Image, "BILINEAR") else 2)
            soft = small.filter(ImageFilter.GaussianBlur(1.6 * k)).resize((w, h), 2)
            img = ImageChops.add(img, soft if self.soft >= 1 else soft.point(lambda q, k=self.soft: int(q * k)))
        dr = pen(img)
        f = _font(int(13 * k))
        boxes = []                                       # labels already drawn: one that would cover another moves by a line
        for pt, text in self.labels:
            x, y, _d = self.project(np.asarray(pt, float), w, h)
            at = [float(x) + 5 * k, float(y) - 8 * k]
            if hasattr(dr, "textbbox"):
                x0, y0, x1, y1 = dr.textbbox(tuple(at), text, font=f)
                for step in (0, 1, -1, 2, -2, 3):
                    dy = step * (y1 - y0 + 4 * k)
                    if not any(x0 < b[2] and b[0] < x1 and y0 + dy < b[3] and b[1] < y1 + dy for b in boxes):
                        break
                at[1] += dy
                boxes.append((x0, y0 + dy, x1, y1 + dy))
                dr.rectangle((x0 - 3 * k, y0 + dy - 2 * k, x1 + 3 * k, y1 + dy + 2 * k), fill=(14, 18, 27))   # readable over a bright surface
            dr.text(tuple(at), text, fill=(205, 212, 225), font=f)
        self.label_boxes = boxes                         # the tests check that no two labels cover each other
        for i, text in enumerate(shown(s) for s in self.caption):
            at = (12 * k, (8 + 18 * i) * k)
            if hasattr(dr, "textbbox"):                      # a dark backing, so that a caption stays readable over a light picture
                x0, y0, x1, y1 = dr.textbbox(at, text, font=f)
                dr.rectangle((x0 - 3 * k, y0 - 2 * k, x1 + 3 * k, y1 + 2 * k), fill=(14, 18, 27))
            dr.text(at, text, fill=(235, 238, 245) if i == 0 else (165, 174, 192), font=f)
        for i, (c, text) in enumerate(reversed(self.legend)):
            y = h - (22 + 17 * i) * k
            dr.ellipse((12 * k, y + 4 * k, 20 * k, y + 12 * k), fill=tuple(int(v) for v in c))
            dr.text((26 * k, y), text, fill=(190, 198, 212), font=f)
        return img

    def show_image(self, img):
        self.image, self._key = img, None

    def draw(self):
        w, h = self.winfo_width(), self.winfo_height()
        if w < 40 or h < 40:
            return
        if getattr(self, "_fit_pending", False):
            self._fit_pending = False
            self._fit_to_frames(w, h)
        self._photo = ImageTk.PhotoImage(self.render(w, h, cached=True), master=self)
        self.itemconfigure(self._item, image=self._photo)


def box_edges(lo, hi):
    """The twelve edges of a box as four closed/open lines."""
    (x0, y0, z0), (x1, y1, z1) = lo, hi
    a = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]
    b = [(x, y, z1) for x, y, _z in a]
    return [(np.array(a, float), True), (np.array(b, float), True)] + [(np.array([p, q], float), False) for p, q in zip(a, b)]


def circle(r, z, n=72, axis="z"):
    f = np.linspace(0, 2 * np.pi, n, endpoint=False)
    c, s, k = r * np.cos(f), r * np.sin(f), np.full(n, float(z))
    return np.column_stack([k, c, s] if axis == "x" else [c, s, k])


class Plot(PlotView, tk.Canvas):
    """A small graph: bars, lines, points with error bars, scatter, vertical marks. Zooming, reading values and the switch
    between linear and logarithmic axes are in lab_common.plotview."""

    def __init__(self, master, pal, **kw):
        super().__init__(master, bg=pal["surface"], highlightbackground=pal["line"], highlightthickness=1, height=170, width=260, **kw)
        self.pal, self.spec = pal, None
        self.init_view()
        self.bind("<Configure>", lambda _e: self.redraw())
        self.bind("<<TextSize>>", lambda _e: self.after_idle(self.redraw), add="+")

    def show(self, title, series=(), xlabel="", ylabel="", logx=False, logy=False, xlim=None, ylim=None, marks=(), note="", xticks=None):
        """series: (kind, x, y, colour, name[, error]) with kind bars | line | points | scatter; bars take edges as x."""
        self.spec = dict(title=title, series=list(series), xlabel=xlabel, ylabel=ylabel, logx=logx, logy=logy, xlim=xlim, ylim=ylim, marks=marks, note=note, xticks=xticks)
        self.new_spec()
        self.redraw()

    def follow(self, swap: dict):
        """The theme changed: the frame, and the curves drawn in the theme's own colours (swap: old colour -> new one)."""
        self.configure(bg=self.pal["surface"], highlightbackground=self.pal["line"])
        s = self.spec
        if s is not None:
            new = lambda c: swap.get(c.lower(), c) if isinstance(c, str) else c  # noqa: E731
            s["series"] = [(*q[:3], new(q[3]), *q[4:]) for q in s["series"]]
            s["marks"] = [(m[0], new(m[1]), *m[2:]) for m in s["marks"]]
        self.redraw()

    def blank(self):
        self.spec = None
        self.delete("all")

    def redraw(self):
        self._tf = None
        self._draw()
        self.after_draw()

    def seen(self, colour):
        """A colour of the page, lighter on a dark ground where it would be hard to see (blue on dark grey)."""
        if not isinstance(colour, str) or len(colour) != 7 or colour[0] != "#":
            return colour
        light = lambda c: sum(k * int(c[i:i + 2], 16) for k, i in ((0.299, 1), (0.587, 3), (0.114, 5)))  # noqa: E731
        if light(self.pal["surface"]) > 128 or light(colour) > 135:
            return colour
        from lab_common.icons import mix
        return mix(colour, "#ffffff", min(0.45, (150 - light(colour)) / (255 - light(colour))))

    def _draw(self):
        self.delete("all")
        w, h, p, s = self.winfo_width(), self.winfo_height(), self.pal, self.effective()
        if s is None or w < 80 or h < 60:
            return
        grow = min(1, textsize.step())                   # the text size of the program; a graph has room for one step more
        small = ("TkDefaultFont", 8 + grow)
        title, bold = self._fit(s["title"], ("TkDefaultFont", 9 + grow, "bold"), w - (21 if self.on_big is None else 40))
        self.title_box = self.bbox(self.create_text(8, 11, anchor="w", text=title, fill=p["ink"], font=bold))
        self.tick_boxes = []                             # the labels of the y axis (tests check that none touches the title)
        x0, x1, y0, y1 = 46, w - 10, 24 + (13 if s["note"] else 0), h - 30
        if s["note"]:
            text, font = self._fit(s["note"], small, w - 10)
            self.create_text(8, 26, anchor="w", text=text, fill=p["muted"], font=font)
        if s["note2"]:                                   # what a logarithmic axis leaves out
            text, font = self._fit(s["note2"], small, w - 10)
            self.create_text(8, y0 + 2, anchor="w", text=text, fill=p["warn"], font=font)
            y0 += 13
        strip = s.get("_strip", 0)                       # rows of legend above the plot, when no corner is free of curves
        mstrip = s.get("_mstrip", 0)                     # rows for the labels of the dashed marks, when no height beside a mark is free
        legend_top = y0
        mark_top = y0 + strip
        y0 += strip + mstrip
        # the unit stands left of the buttons at the right end of the title, or under the title when both do not fit on one line
        ylab_x, ylab_y = (x1 if self.on_big is None else w - 34), 11
        if s["ylabel"] and self._text_width(title, bold) + self._text_width(s["ylabel"], small) + 16 + (w - ylab_x) > w:
            ylab_x, ylab_y = x1, y0 + 2
            y0 += 13
        fx = np.log10 if s["logx"] else (lambda v: np.asarray(v, float))
        fy = np.log10 if s["logy"] else (lambda v: np.asarray(v, float))
        xs = np.concatenate([np.asarray(q[1], float).ravel() for q in s["series"]] or [np.array([0.0, 1.0])])
        ys = np.concatenate([np.asarray(q[2], float).ravel() for q in s["series"]] or [np.array([0.0, 1.0])])
        if not len(xs) or not len(ys):
            return
        if s["logx"]:
            xs = xs[xs > 0]
        if s["logy"]:
            ys = ys[ys > 0]
        if not len(xs) or not len(ys):                    # nothing that a logarithmic axis can show
            return
        xa, xb = s["xlim"] or (float(xs.min()), float(xs.max()))
        ya, yb = s["ylim"] or (float(ys.min()) if s["logy"] or any(q[0] in ("scatter", "points") for q in s["series"]) else min(0.0, float(ys.min())), float(ys.max()))
        a, b, c, d = float(fx(xa)), float(fx(xb)), float(fy(ya)), float(fy(yb))
        b, d = b if b > a else a + 1, d if d > c else c + 1
        if not s["ylim"]:
            d += 0.06 * (d - c)
        a, b, c, d = self.window(a, b, c, d)             # the part the user zoomed to
        yticks = list(self._ticks(c, d, s["logy"], max(2, (y1 - y0) // 32)))
        if yticks:                                       # room for the widest label on the y axis (e.g. 100000)
            from tkinter import font as tkfont
            x0 = max(x0, 8 + max(tkfont.Font(root=self, font=small).measure(lab) for _v, lab in yticks))
        X = lambda v: x0 + (fx(v) - a) / (b - a) * (x1 - x0)  # noqa: E731
        Y = lambda v: y1 - np.clip((fy(v) - c) / (d - c), -0.02, 1.02) * (y1 - y0)  # noqa: E731
        self.set_transform(X, Y, a, b, c, d, x0, x1, y0, y1, bool(s["logx"]), bool(s["logy"]))
        inside = lambda v: (v > 0 or not s["logx"]) and a - 1e-9 * (b - a) <= float(fx(v)) <= b + 1e-9 * (b - a)  # noqa: E731
        for v, lab in s["xticks"] or self._ticks(a, b, s["logx"], max(3, (x1 - x0) // 70)):
            if s["xticks"] and self.is_zoomed() and not a <= v <= b:
                continue
            x = x0 + (v - a) / (b - a) * (x1 - x0)
            if not s["xticks"]:
                self.create_line(x, y0, x, y1, fill=p["line"])
            item = self.create_text(x, y1 + 8, text=lab, fill=p["muted"], font=small)
            over = (self.bbox(item) or (0, 0, 0, 0))[2] - (w - 2)
            if over > 0:                                 # the last label is pushed in, not cut by the edge
                self.move(item, -over, 0)
        try:                                             # a label of the top tick must not run into the title above it
            from tkinter import font as tkfont
            lab_min = 11 + int(tkfont.Font(root=self, font=("TkDefaultFont", 9 + grow, "bold")).metrics("linespace")) / 2 \
                + int(tkfont.Font(root=self, font=small).metrics("linespace")) / 2 + 1
        except Exception:
            lab_min = 26
        for v, lab in yticks:
            y = y1 - (v - c) / (d - c) * (y1 - y0)
            self.create_line(x0, y, x1, y, fill=p["line"])
            self.tick_boxes.append(self.bbox(self.create_text(x0 - 4, max(y, lab_min), anchor="e", text=lab, fill=p["muted"], font=small)))
        for text, x, y in ((s["xlabel"], x1, h - 8), (s["ylabel"], ylab_x, ylab_y)):
            text, font = self._fit(text, small, x1 - 2)
            self.create_text(x, y, anchor="e", text=text, fill=p["muted"], font=font)
        with np.errstate(divide="ignore", invalid="ignore"):
            for q in s["series"]:
                kind, x, y, col = q[0], np.asarray(q[1], float), np.asarray(q[2], float), self.seen(q[3])
                if not len(y):
                    continue
                if kind == "bars":
                    base = float(Y(max(10 ** c, 1e-300) if s["logy"] else max(0.0, c)))
                    yy = Y(np.maximum(y, 1e-300)) if s["logy"] else Y(y)
                    left = np.nan_to_num(X(x), nan=x0, neginf=x0)       # a first edge at 0 on a logarithmic axis
                    for xl, xr, t, v in zip(left[:-1].tolist(), left[1:].tolist(), yy.tolist(), y.tolist()):
                        if v > 0 and xr >= x0 and xl <= x1 and t <= base:
                            xl = max(xl, x0)
                            self.create_rectangle(xl, t, max(min(xr, x1), xl + 1), base, fill=col, outline="")
                elif kind == "line":
                    for part in self.line_parts(x, y):
                        self.create_line(*part.ravel().tolist(), fill=col, width=1.8)
                else:
                    r = 1 if kind == "scatter" else 3
                    px, py = np.atleast_1d(X(x)), np.atleast_1d(Y(y))
                    low = np.atleast_1d(np.isfinite(y) & (y <= 0)) & bool(s["logy"])       # zero or less on a logarithmic axis
                    seen = np.isfinite(px) & (np.isfinite(py) | low) & (px >= x0 - 2) & (px <= x1 + 2)
                    if self.is_zoomed():
                        seen &= np.atleast_1d(((fy(y) >= c) & (fy(y) <= d)) | low)
                    if len(q) > 5:
                        e0, e1 = (np.nan_to_num(np.atleast_1d(Y(np.asarray(v, float))), nan=y1) for v in (y - q[5], y + q[5]))
                        for u, v0, v1 in zip(px[seen].tolist(), e0[seen].tolist(), e1[seen].tolist()):
                            self.create_line(u, v0, u, v1, fill=col)
                    for u, v in zip(px[seen & ~low].tolist(), py[seen & ~low].tolist()):
                        self.create_oval(u - r, v - r, u + r, v + r, fill=col, outline="")
                    if kind != "scatter":                    # at the lower edge, pointing down: the value is below the axis
                        for u in px[seen & low].tolist():
                            self.create_polygon(u - 4, y1 - 6, u + 4, y1 - 6, u, y1, fill="", outline=col)
        marks_drawn: list = []                      # boxes of the labels on the marks, which the legend keeps clear of
        try:
            from tkinter import font as tkfont
            lh = int(tkfont.Font(root=self, font=small).metrics("linespace")) + 1
        except Exception:
            lh = 13
        pts = self._curve_points(s, X, Y, x0, x1, y0, y1, self.line_parts)
        self.curve_pts = pts
        self.mark_boxes = []                        # where the labels of the marks were drawn (tests check them too)
        slots = max(1, int((y1 - y0 - 4) // lh))
        crowded = False
        strip_rows: list[list] = []                 # (left, right) of the labels already in each row of the mark strip
        for v, col, text in sorted(s["marks"], key=lambda m: m[0]):
            if inside(v):
                x, col = float(X(v)), self.seen(col)
                text = self._fit(text, small, w - 12, sizes=())[0]
                wide = self._text_width(text, small) + 4
                if mstrip:                          # all labels above the plot, a row each where two would touch
                    self.create_line(x, mark_top, x, y1, fill=col, dash=(3, 2))
                    right_side = x + 3 + wide < x1
                    left = max(2, x - 3 - wide)     # a label longer than the room left of its line begins at the edge of the graph
                    span = (x + 1, x + 3 + wide) if right_side else (left, left + wide + 2)
                    row = next((i for i, used in enumerate(strip_rows) if all(span[1] + 2 < a or span[0] - 2 > b for a, b in used)), len(strip_rows))
                    if row == len(strip_rows):
                        strip_rows.append([])
                    strip_rows[row].append(span)
                    box = self._label(x + 3 if right_side else left + 2, mark_top + lh // 2 + lh * row, "w", text, col, small)
                    marks_drawn.append(box)
                    self.mark_boxes.append(box)
                    continue
                self.create_line(x, y0, x, y1, fill=col, dash=(3, 2))
                best = None                         # the label goes beside its line, at the height where no curve and no other label is
                for row in range(slots):
                    top = y0 + 2 + lh * row
                    for right_side in (True, False):
                        span = (x + 1, x + 3 + wide) if right_side else (x - 3 - wide, x - 1)
                        if span[0] < x0 or span[1] > x1:
                            continue
                        hit = int(((pts[:, 0] > span[0] - 2) & (pts[:, 0] < span[1] + 2) & (pts[:, 1] > top - 2) & (pts[:, 1] < top + lh + 1)).sum())
                        hit += 1000 * sum(1 for b in marks_drawn if b and b[0] < span[1] + 2 and b[2] > span[0] - 2 and b[1] < top + lh and b[3] > top)
                        key = (hit, row, not right_side)
                        if best is None or key < best[0]:
                            best = (key, top, right_side)
                    if best and best[0][0] == 0:
                        break
                if best is None or best[0][0] > 0 and not self.is_zoomed():       # a zoomed graph keeps its layout under the wheel
                    crowded = True
                    continue
                _k, top, right_side = best
                box = self._label(x + (3 if right_side else -3), top + lh // 2, "w" if right_side else "e", text, col, small)
                marks_drawn.append(box)
                self.mark_boxes.append(box)
        if mstrip and len(strip_rows) * lh + 2 > mstrip and not self.is_zoomed():   # more rows than were kept free
            s["_mstrip"] = len(strip_rows) * lh + 2
            self._draw()
            return
        if crowded and not self.is_zoomed():        # some label would cover a curve: all of them go to rows above the plot
            n = len([m for m in s["marks"] if inside(m[0])])
            s["_mstrip"] = lh * max(1, min(n, 3)) + 2
            self._draw()
            return
        names = [(self.seen(q[3]), line) for q in s["series"] if q[4] for line in self._wrap(q[4], small, x1 - 8)]
        stacked = len(names) > sum(1 for q in s["series"] if q[4])       # a name longer than the graph goes on in the next row
        self.legend_boxes = []                           # where the legend was drawn (tests check that no curve runs through it)
        if names:                                        # the legend goes in a corner that no curve crosses, else in a strip above the plot
            widths = [self._text_width(n, small) for _c, n in names]
            if strip:
                rows_, right, top = [], x1 - 4, legend_top
                for i, (col, name) in enumerate(names if stacked else ()):
                    self.legend_boxes.append(self._label(right, top + lh // 2 + lh * i, "e", name, col, small))
                for (col, name), wd in () if stacked else reversed(list(zip(names, widths))):
                    if right - wd < x0 - 30:                 # wrap to the next row of the strip
                        right, top = x1 - 4, top + lh
                    self.legend_boxes.append(self._label(right, top + lh // 2, "e", name, col, small))
                    right -= wd + 12
                return
            layouts = [False]                            # names one under the other, or (short names) in one row
            if len(names) > 1 and not stacked and sum(widths) + 12 * len(names) < 0.75 * (x1 - x0):
                layouts.insert(0, True)
            options = []
            for flat in layouts:
                wide = (sum(widths) + 12 * len(names)) if flat else max(widths) + 8
                tall = (lh + 4) if flat else lh * len(names) + 4
                for order, (right, top) in enumerate(((x1 - 4, y0 + 2), (x0 + 4 + wide, y0 + 2), (x1 - 4, y1 - tall - 2),
                                                      (x0 + 4 + wide, y1 - tall - 2))):
                    hit = int(((pts[:, 0] > right - wide - 3) & (pts[:, 0] < right + 3) & (pts[:, 1] > top - 2) & (pts[:, 1] < top + tall + 2)).sum())
                    hit += 1000 * sum(1 for b in marks_drawn if b and b[0] < right and b[2] > right - wide and b[1] < top + tall and b[3] > top)
                    hit += wide > x1 - x0 + 30               # it would cover the numbers of the y axis
                    options.append((hit, order, not flat, flat, right, top))
            _hit, _o, _v, flat, right, top = min(options)    # the fewest points of the curves under it
            right = min(right, x1 - 4)
            if _hit > 0 and not self.is_zoomed():           # every corner is crossed: a strip above the plot, wide enough for the names
                need, rows_n, right_ = 0, 1, x1 - 4
                for wd in reversed(widths):
                    if right_ - wd < x0 - 30:
                        rows_n, right_ = rows_n + 1, x1 - 4
                    right_ -= wd + 12
                s["_strip"] = (len(names) if stacked else rows_n) * lh + 2
                self._draw()
                return
            if flat:
                for (col, name), wd in reversed(list(zip(names, widths))):
                    self.legend_boxes.append(self._label(right, top + lh // 2, "e", name, col, small))
                    right -= wd + 12
            else:
                for i, (col, name) in enumerate(names):
                    self.legend_boxes.append(self._label(right, top + lh // 2 + lh * i, "e", name, col, small))

    @staticmethod
    def _curve_points(s, X, Y, x0, x1, y0, y1, line_parts):
        """Pixels of every curve, lines filled in every 2 px, inside the plot: what a legend must not cover."""
        out = []
        with np.errstate(divide="ignore", invalid="ignore"):
            for q in s["series"]:
                xx, yy = np.asarray(q[1], float).ravel(), np.asarray(q[2], float).ravel()
                if q[0] == "line":                       # only what is seen: a zoomed curve is thousands of pixels long outside
                    for part in line_parts(xx, yy):
                        px, py = part[:, 0], part[:, 1]
                        m = np.maximum(np.ceil(np.hypot(np.diff(px), np.diff(py)) / 2.0), 1).astype(int)
                        t = np.concatenate([np.arange(c) / c for c in m])
                        i = np.repeat(np.arange(len(m)), m)
                        out.append(np.column_stack([np.append(px[i] + t * np.diff(px)[i], px[-1]), np.append(py[i] + t * np.diff(py)[i], py[-1])]))
                    continue
                if q[0] == "bars":
                    xx = 0.5 * (xx[1:] + xx[:-1]) if len(xx) == len(yy) + 1 else xx
                n = min(len(xx), len(yy))
                k = np.isfinite(yy[:n]) & ((yy[:n] > 0) if s["logy"] else True) & ((xx[:n] > 0) if s["logx"] else True)
                if not k.any():
                    continue
                px, py = np.asarray(X(xx[:n][k]), float), np.asarray(Y(yy[:n][k]), float)
                out.append(np.column_stack([px, py]))
        pts = np.concatenate(out) if out else np.zeros((0, 2))
        keep = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0 - 1) & (pts[:, 1] <= y1 + 1)
        return pts[keep]

    def _label(self, x, y, anchor, text, col, font):
        """Text on a small patch of the background, so that a curve under it does not run through the letters."""
        item = self.create_text(x, y, anchor=anchor, text=text, fill=col, font=font)
        box = self.bbox(item)
        if box:
            bg = self.create_rectangle(box[0] - 1, box[1], box[2] + 1, box[3], fill=self.pal["surface"], outline="")
            self.tag_lower(bg, item)
        return box

    def _fit(self, text, font, room, sizes=(8, 7)):
        """(text, font) that fits in room pixels, whatever the width of the font: smaller first, then without its end."""
        for size in sizes:
            if self._text_width(text, font) > room:
                font = (font[0], min(size, font[1]), *font[2:])
        while len(text) > 2 and self._text_width(text, font) > room:
            text = text[:-2].rstrip() + "…"
        return text, font

    def _wrap(self, text, font, room) -> list[str]:
        """The rows of a name that is wider than room, broken at its spaces."""
        rows = []
        for word in text.split(" "):
            if rows and self._text_width(rows[-1] + " " + word, font) <= room:
                rows[-1] += " " + word
            else:
                rows.append(word)
        return [self._fit(row, font, room, sizes=())[0] for row in rows]

    def _text_width(self, text, font) -> int:
        try:
            import tkinter.font as tkfont
            return tkfont.Font(root=self, font=font).measure(text)
        except Exception:
            return 7 * len(text)

    @staticmethod
    def _ticks(a, b, log, n):
        if log:
            lo, hi = math.ceil(a - 1e-9), math.floor(b + 1e-9)
            k = max(1, math.ceil((hi - lo + 1) / n))
            if hi - lo >= 1:
                return [(v, f"{10.0 ** v:g}" if -3 <= v <= 4 else f"1e{v}") for v in range(lo, hi + 1, k)]
            return fine_log_ticks(a, b)
        raw = (b - a) / max(n, 1)
        mag = 10 ** math.floor(math.log10(raw))
        st = next(m * mag for m in (1, 2, 5, 10) if m * mag >= raw * 0.999)
        v, out = math.ceil(a / st - 1e-9) * st, []
        while v <= b + 1e-9 * st:
            out.append((v, tick_text(v, st)))
            v += st
        if len(out) < 2 and n < 12:                      # one label says nothing about the scale
            return Plot._ticks(a, b, log, n + 1)
        return out
