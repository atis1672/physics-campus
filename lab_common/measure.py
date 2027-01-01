"""Measurements the student takes from a laboratory: a table of readings with their uncertainties, repeats grouped into
means, a weighted least-squares fit of a simple model, the result with its error, chi-square and residuals.

No window here (lab_common.measure_window shows it), so that every number can be tested without Tk.

How the uncertainties are combined (GUM, JCGM 100:2008, sections 4.2 and 4.3, in the simple form taught in first-year
laboratories):
- a reading's typed uncertainty is the reading (type B) uncertainty, for example half the smallest division;
- n >= 2 readings at the same x give the mean and its statistical (type A) uncertainty s / sqrt(n);
- the uncertainty of the point is the two added in quadrature; the type B part does not shrink with repeats, because
  every reading has it.
Without any uncertainty the fit is unweighted and the parameter errors come from the scatter of the points (the
covariance is scaled with chi2/dof), and the result says so: chi-square then tells nothing about the model.

Fits (Bevington & Robinson, Data Reduction and Error Analysis, 3rd ed., chapters 6-8): the line, the line through zero
and the parabola are linear in their parameters and solved exactly (normal equations); the power law and the
exponential are fitted with scipy.optimize.curve_fit, started from the straight line through the logarithms."""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

MODELS = ("line", "prop", "quad", "power", "exp")
# parameter names and the formula as the window and the report show it
PARAMS = {"line": ("a", "b"), "prop": ("b",), "quad": ("a", "b", "c"), "power": ("A", "n"), "exp": ("A", "k")}
FORMULA = {"line": "y = a + b·x", "prop": "y = b·x", "quad": "y = a + b·x + c·x²", "power": "y = A·xⁿ", "exp": "y = A·e^(k·x)"}
MAX_ROWS = 500
SAME_X = 1e-9                                  # readings whose x differ by less than this (relative) are repeats


class MeasureError(ValueError):
    """key: a text of lab_common.texts (with its values), so that the window can say it in the user's language."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key, self.kw = key, kw


def number(s) -> float | None:
    """A number typed by a student: comma or point as the decimal sign, spaces allowed, e as the exponent; None if empty."""
    s = str(s).strip().replace(" ", "").replace("\u00a0", "").replace("\u2212", "-")
    if not s:
        return None
    if "," in s and "." not in s:
        s = s.replace(",", ".")
    try:
        v = float(s)
    except ValueError:
        raise MeasureError("m_bad_number", v=str(s)) from None
    if not math.isfinite(v):
        raise MeasureError("m_bad_number", v=str(s))
    return v


@dataclass
class Table:
    """The readings of one tab: rows of (x, y, sigma_y or None); names and units of the two columns; the chosen model."""
    x_name: str = "x"
    y_name: str = "y"
    rows: list = field(default_factory=list)
    model: str = "line"

    def add(self, x, y, s=None) -> None:
        if len(self.rows) >= MAX_ROWS:
            raise MeasureError("m_full", n=MAX_ROWS)
        x, y = float(x), float(y)
        if not (math.isfinite(x) and math.isfinite(y)):
            raise MeasureError("m_bad_number", v=f"{x}, {y}")
        if s is not None:
            s = float(s)
            if not math.isfinite(s) or s <= 0:
                raise MeasureError("m_bad_sigma", v=f"{s:g}")
        self.rows.append((x, y, s))

    def to_dict(self) -> dict:
        return {"x": self.x_name, "y": self.y_name, "model": self.model, "rows": [[x, y, s] for x, y, s in self.rows]}

    @classmethod
    def from_dict(cls, d) -> "Table":
        """From an experiment file; raises MeasureError("x_broken") on anything that is not a table we wrote."""
        if not isinstance(d, dict):
            raise MeasureError("x_broken")
        t = cls(str(d.get("x", "x"))[:60], str(d.get("y", "y"))[:60], [], str(d.get("model", "line")))
        if t.model not in MODELS:
            t.model = "line"
        rows = d.get("rows", [])
        if not isinstance(rows, list) or len(rows) > MAX_ROWS:
            raise MeasureError("x_broken")
        for r in rows:
            if not (isinstance(r, list) and len(r) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in r[:2])
                    and (r[2] is None or (isinstance(r[2], (int, float)) and not isinstance(r[2], bool)))):
                raise MeasureError("x_broken")
            try:
                t.add(r[0], r[1], r[2])
            except MeasureError:
                raise MeasureError("x_broken") from None
        return t

    def paste(self, text: str) -> int:
        """Rows pasted from a spreadsheet or a text file: two or three columns per line, separated by tabs, semicolons or
        spaces, or by commas when the numbers use a decimal point. A first line that holds no numbers (a header) is
        skipped; any other line that cannot be read stops with an error and adds nothing. Returns the rows added."""
        new = []
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            if "\t" in line:
                parts = line.split("\t")
            elif ";" in line:
                parts = line.split(";")
            elif "," in line and ("." in line or len(line.split()) == 1):
                parts = line.split(",")
            else:
                parts = line.split()
            parts = [p.strip() for p in parts if p.strip()]
            try:
                vals = [number(p) for p in parts[:3]]
                if len(vals) < 2 or vals[0] is None or vals[1] is None:
                    raise MeasureError("m_bad_line", v=line[:40])
            except MeasureError:
                if not new and not any(ch.isdigit() for ch in line):
                    continue                                    # a header line
                raise MeasureError("m_bad_line", v=line[:40]) from None
            new.append((vals[0], vals[1], vals[2] if len(vals) > 2 else None))
        if len(self.rows) + len(new) > MAX_ROWS:
            raise MeasureError("m_full", n=MAX_ROWS)
        trial = Table(rows=list(self.rows))
        for r in new:
            trial.add(*r)                                       # checks every row before the table changes
        self.rows = trial.rows
        return len(new)


@dataclass
class Point:
    x: float
    y: float
    s: float | None                         # uncertainty of the point (None: none known)
    n: int                                  # readings in it
    s_a: float | None                       # statistical part s / sqrt(n) (n >= 2)
    s_b: float | None                       # reading part (largest typed uncertainty of the group)


def points(rows) -> list[Point]:
    """Group repeats (the same x) into their mean, in the order of first appearance."""
    groups: list[list] = []
    for x, y, s in rows:
        for g in groups:
            if abs(g[0][0] - x) <= SAME_X * max(1.0, abs(x)):
                g.append((x, y, s))
                break
        else:
            groups.append([(x, y, s)])
    out = []
    for g in groups:
        ys = np.array([r[1] for r in g])
        typed = [r[2] for r in g if r[2] is not None]
        s_b = max(typed) if typed else None
        n = len(g)
        s_a = float(ys.std(ddof=1) / math.sqrt(n)) if n >= 2 else None
        parts = [v for v in (s_a, s_b) if v is not None and v > 0]
        s = math.sqrt(sum(v * v for v in parts)) if parts else None
        out.append(Point(float(g[0][0]), float(ys.mean()), s, n, s_a, s_b))
    return out


@dataclass
class Fit:
    model: str
    values: tuple                     # best parameters, in the order of PARAMS[model]
    errors: tuple                     # their standard uncertainties
    cov: np.ndarray
    chi2: float | None                # None for an unweighted fit
    dof: int
    p_value: float | None
    weighted: bool
    x: np.ndarray
    y: np.ndarray
    s: np.ndarray | None
    residuals: np.ndarray             # y - model
    pulls: np.ndarray | None          # residual / sigma
    rms: float                        # root mean square of the residuals

    def predict(self, x):
        return evaluate(self.model, self.values, x)

    @property
    def reduced(self) -> float | None:
        return None if self.chi2 is None or self.dof <= 0 else self.chi2 / self.dof


def evaluate(model: str, p, x):
    x = np.asarray(x, float)
    if model == "line":
        return p[0] + p[1] * x
    if model == "prop":
        return p[0] * x
    if model == "quad":
        return p[0] + p[1] * x + p[2] * x * x
    if model == "power":
        with np.errstate(invalid="ignore", divide="ignore"):
            return p[0] * np.power(x, p[1])
    if model == "exp":
        return p[0] * np.exp(p[1] * x)
    raise MeasureError("m_unknown", m=model)


def fit(table_or_points, model: str | None = None) -> Fit:
    """Fit the model to the points (repeats already grouped, or a Table, which is grouped here)."""
    if isinstance(table_or_points, Table):
        model = model or table_or_points.model
        pts = points(table_or_points.rows)
    else:
        pts = list(table_or_points)
    model = model or "line"
    if model not in MODELS:
        raise MeasureError("m_unknown", m=model)
    k = len(PARAMS[model])
    if len(pts) < k + 1:
        raise MeasureError("m_few", n=k + 1, m=k)
    x = np.array([p.x for p in pts])
    y = np.array([p.y for p in pts])
    have = [p.s for p in pts]
    if any(v is not None for v in have) and not all(v is not None for v in have):
        raise MeasureError("m_mixed")
    weighted = all(v is not None for v in have)
    s = np.array(have, float) if weighted else None
    if len(np.unique(x)) < k:
        raise MeasureError("m_same_x", m=k)
    if model in ("power",) and np.any(x <= 0):
        raise MeasureError("m_positive_x")
    if model in ("power", "exp") and (np.any(y <= 0)):
        raise MeasureError("m_positive_y")
    w = 1.0 / s ** 2 if weighted else np.ones_like(x)
    if model in ("line", "prop", "quad"):
        # solved in u = (x - m) / h, then turned back into the coefficients of x: with x far from zero (a wavelength in nm, an
        # energy in keV) the columns 1, x, x² are nearly parallel and solving in x itself loses all digits of a parabola
        m = float(x.mean()) if model != "prop" else 0.0
        h = float(np.abs(x - m).max()) or 1.0
        u = (x - m) / h
        cols = {"line": [np.ones_like(u), u], "prop": [u], "quad": [np.ones_like(u), u, u * u]}[model]
        J = {"line": [[1, -m / h], [0, 1 / h]], "prop": [[1 / h]],
             "quad": [[1, -m / h, m * m / h ** 2], [0, 1 / h, -2 * m / h ** 2], [0, 0, 1 / h ** 2]]}[model]
        A, J = np.column_stack(cols), np.array(J, float)
        try:
            cu = np.linalg.inv(A.T @ (A * w[:, None]))
        except np.linalg.LinAlgError:
            raise MeasureError("m_same_x", m=k) from None
        pu = cu @ (A.T @ (w * y))
        pv, cov, fitted = J @ pu, J @ cu @ J.T, A @ pu
    else:
        from scipy.optimize import curve_fit
        lx = np.log(x) if model == "power" else x
        ly = np.log(y)
        # start: the straight line through the logarithms, weighted with the relative uncertainties
        wl = (y / s) ** 2 if weighted else np.ones_like(x)
        A = np.column_stack([np.ones_like(lx), lx])
        c0 = np.linalg.lstsq(A * np.sqrt(wl)[:, None], ly * np.sqrt(wl), rcond=None)[0]
        p0 = (math.exp(c0[0]), c0[1])
        f = (lambda xx, a, n: a * np.power(xx, n)) if model == "power" else (lambda xx, a, kk: a * np.exp(kk * xx))
        try:
            pv, cov = curve_fit(f, x, y, p0=p0, sigma=s, absolute_sigma=True, maxfev=20000)
        except (RuntimeError, ValueError):
            raise MeasureError("m_no_fit") from None
        if not np.all(np.isfinite(cov)):
            raise MeasureError("m_no_fit")
        fitted = evaluate(model, pv, x)
    pv = np.asarray(pv, float)
    res = y - fitted
    dof = len(x) - k
    if weighted:
        chi2 = float(np.sum((res / s) ** 2))
        from scipy.stats import chi2 as chi2_dist
        p_value = float(chi2_dist.sf(chi2, dof)) if dof > 0 else None
        pulls = res / s
    else:
        chi2, p_value, pulls = None, None, None
        scale = float(np.sum(res ** 2) / dof) if dof > 0 else float("nan")
        cov = cov * scale                     # unweighted: the scatter of the points sets the uncertainty
    err = np.sqrt(np.clip(np.diag(cov), 0, None))
    return Fit(model, tuple(float(v) for v in pv), tuple(float(v) for v in err), np.asarray(cov, float), chi2, dof, p_value, weighted,
               x, y, s, res, pulls, float(np.sqrt(np.mean(res ** 2))))


def rounded(value: float, error: float) -> str:
    """value ± error with the error to two significant figures and the value to the same decimal place (the rule taught in
    laboratory courses, e.g. Taylor, An Introduction to Error Analysis, 2nd ed., 2.2): 9.8123 ± 0.0461 → 9.812 ± 0.046."""
    if not (math.isfinite(error) and error > 0):
        return f"{value:.6g}"
    error = float(f"{error:.1e}")                        # first, so that 0.0996 counts as 0.10 and not as 0.100
    e = int(math.floor(math.log10(error))) - 1           # place of the second significant figure
    if e < 0:
        d = -e
        big = max(abs(value), error)                     # a value of about zero is written on the scale of its error: 0.00 ± 0.12
        if abs(value) >= 1e6 or big < 1e-2:
            sc = int(math.floor(math.log10(big)))
            m = value / 10 ** sc
            de = error / 10 ** sc
            dd = max(0, -(int(math.floor(math.log10(de))) - 1))
            return f"({m:.{dd}f} ± {de:.{dd}f})e{sc}"
        return f"{value:.{d}f} ± {error:.{d}f}"
    q = 10 ** e
    return f"{round(value / q) * q:.0f} ± {round(error / q) * q:.0f}"


def summary(f: Fit, lang: str, units: tuple[str, str] = ("", "")) -> list[str]:
    """Lines of the result as the window and the report show them."""
    tr = lang == "tr"
    out = [FORMULA[f.model]]
    for name, v, e in zip(PARAMS[f.model], f.values, f.errors):
        out.append(f"{name} = {rounded(v, e)}")
    if f.weighted:
        out.append(f"χ² = {f.chi2:.2f}, {'sd' if tr else 'dof'} = {f.dof}" + (f", χ²/{'sd' if tr else 'dof'} = {f.reduced:.2f}" if f.dof > 0 else ""))
        if f.p_value is not None:
            out.append(f"p = {f.p_value:.3g}" + (" (" + verdict(f, lang) + ")" if verdict(f, lang) else ""))
    else:
        out.append(("Belirsizlik girilmedi: ağırlıksız uyarlama; hatalar noktaların saçılımından, χ² anlamsız."
                    if tr else "No uncertainties were entered: unweighted fit; the errors come from the scatter of the points, χ² means nothing."))
    out.append(f"{'artıkların RMS değeri' if tr else 'rms of the residuals'} = {f.rms:.3g}")
    from lab_common.decimals import shown
    return [shown(s, lang) for s in out]


def verdict(f: Fit, lang: str) -> str:
    """A plain word on chi-square (only for a weighted fit with dof >= 1)."""
    if not f.weighted or f.p_value is None:
        return ""
    tr = lang == "tr"
    if f.p_value < 0.01:
        return "model ya da belirsizlikler uymuyor" if tr else "the model or the uncertainties do not fit"
    if f.p_value > 0.99:
        return "belirsizlikler büyük seçilmiş olabilir" if tr else "the uncertainties may be too large"
    return "uyumlu" if tr else "consistent"
