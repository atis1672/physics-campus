"""An optional bridge to FLUKA: write an input file (.inp) for a simple setup, and read FLUKA's text results (_tab.lis, _sum.lis).

FLUKA is not part of Physics Campus and is never run here. Each user gets it from its owners (fluka.cern, CERN; or fluka.eu, INFN),
under their licence, runs it on their own computer (on Windows through WSL), and opens the results here. No FLUKA file is copied
into this program: the card layouts below follow the FLUKA manual and the CERN course notes, written anew.

Writer: free format (the FREE card), name-based combinatorial geometry (COMBNAME), pre-defined materials only (the 23 elements and 12
compounds FLUKA defines itself), a beam along +z with an energy spread and a width (BEAM), α and ¹²C (4-HELIUM; HEAVYION with HI-PROPE),
a uniform magnetic field in the slabs (MGNFIELD, ASSIGNMA), slabs (RPP boxes) one after another, and three kinds of scoring: energy
deposition along z (USRBIN, Cartesian, track-length apportioned), and the fluence of particles crossing the back face, one way,
logarithmic in energy (USRBDX, WHAT(1) = −1 + 0·10 + 1·100 = 99), for the beam particle, photons and neutrons.

Units and signs, read in the official manual (INFN, manual.fluka.eu, 2025 version: BEAM, HI-PROPE, MGNFIELD, ASSIGNMA, IONTRANS, USRBDX):
  BEAM WHAT(1) < 0   kinetic energy in GeV; per nuclear mass unit for HEAVYION, of the whole nucleus for 4-HELIUM
  BEAM WHAT(2) < 0   |FWHM| of a Gaussian MOMENTUM spread in GeV/c, FWHM = 2.355 σ. The lab's spread is σ_T/T of the kinetic energy T:
                     σ_p = σ_T/β (from E dE = p dp), so WHAT(2) = −2.3548·T·spread/β
  BEAM WHAT(4,5) < 0 |FWHM| in cm of a Gaussian profile in x and y: −2.3548·σ
  HI-PROPE           WHAT(1) = Z, WHAT(2) = A
  MGNFIELD           WHAT(1) largest bend in one step (degrees), WHAT(2) accuracy at a boundary (cm), WHAT(3) smallest step (cm),
                     WHAT(4–6) Bx, By, Bz in tesla; a region feels it when WHAT(5) of its ASSIGNMA is 1
  axes               the lab's beam runs along +x with B along z; FLUKA's beam along +z. Turning the axes round (lab x, y, z are
                     FLUKA's z, x, y) keeps them right handed, so the lab's B is By here, with the same sign
The manual does not say whether WHAT(2) is per nuclear mass unit for HEAVYION, so the spread of a ¹²C beam is a note, not a value.

Reader: the _tab.lis files of usxsuw (USRBDX), ustsuw (USRTRACK, USRCOLL) and usysuw (USRYIELD), and the totals of their _sum.lis.
CHECKED ONLY AGAINST THE LAYOUT SHOWN IN THE CERN COURSE NOTES (Scoring 2018, 2019) AND ONE LINE OF A REAL _sum.lis, NOT YET AGAINST A
WHOLE REAL OUTPUT FILE. The reader warns where a block holds another number of rows than its header announces."""
from __future__ import annotations

import math
import re
import textwrap
from dataclasses import dataclass, field

READER_STATUS = ("Okuyucu yalnız CERN ders notlarındaki düzenle ve gerçek bir _sum.lis satırıyla denendi; bütün bir gerçek çıktı dosyasıyla "
                 "henüz denenmedi.",
                 "The reader has been checked only against the layout in the CERN course notes and one line of a real _sum.lis; not yet "
                 "against a whole real output file.")

# FLUKA's own pre-defined materials (manual §5.2: 23 elements and 12 compounds, besides BLCKHOLE and VACUUM)
PREDEFINED = ("BLCKHOLE", "VACUUM", "HYDROGEN", "HELIUM", "BERYLLIU", "CARBON", "NITROGEN", "OXYGEN", "MAGNESIU", "ALUMINUM", "IRON",
              "COPPER", "SILVER", "SILICON", "GOLD", "MERCURY", "LEAD", "TANTALUM", "SODIUM", "ARGON", "CALCIUM", "TIN", "TUNGSTEN",
              "TITANIUM", "NICKEL", "WATER", "POLYSTYR", "PLASCINT", "PMMA", "BONECOMP", "BONECORT", "MUSCLESK", "MUSCLEST", "ADTISSUE",
              "KAPTON", "POLYETHY", "AIR")
# the materials of the Nuclear and Particle Physics lab, by FLUKA's names
MATERIAL = {"vacuum": "VACUUM", "air": "AIR", "water": "WATER", "plastic": "POLYSTYR", "al": "ALUMINUM", "si": "SILICON", "fe": "IRON", "pb": "LEAD"}
# beam particles by FLUKA's names; 4-HELIUM takes the kinetic energy of the whole nucleus, HEAVYION that per nuclear mass unit
PARTICLE = {"p": "PROTON", "e-": "ELECTRON", "e+": "POSITRON", "gamma": "PHOTON", "mu-": "MUON-", "mu+": "MUON+", "pi+": "PION+", "pi-": "PION-",
            "alpha": "4-HELIUM", "C12": "HEAVYION"}
IONS = {"4-HELIUM": (2, 4), "HEAVYION": (6, 12)}                      # Z, A
# rest energies in MeV (CODATA 2018, PDG); nuclei without their electrons
MASS = {"PROTON": 938.27209, "ELECTRON": 0.51099895, "POSITRON": 0.51099895, "PHOTON": 0.0, "MUON-": 105.6583755, "MUON+": 105.6583755,
        "PION+": 139.57039, "PION-": 139.57039, "4-HELIUM": 3727.3794, "HEAVYION": 11174.863}
FWHM = 2 * math.sqrt(2 * math.log(2))                                 # 2.3548: full width at half maximum of a Gaussian of σ = 1


class FlukaError(ValueError):
    pass


def num(x: float) -> str:
    """A number for a free-format card: always with a decimal point (FLUKA wants one in every WHAT), 8 significant digits."""
    if x == 0:
        return "0."
    s = f"{x:.8g}"
    if "e" in s or "E" in s:
        mant, ex = s.lower().split("e")
        if "." not in mant:
            mant += "."
        return f"{mant}E{int(ex):+03d}"
    return s if "." in s else s + "."


def card(name: str, *what, sdum: str = "") -> str:
    """One free-format card: name, six WHAT fields (numbers or names; None leaves a field empty) and SDUM."""
    if len(name) > 8:
        raise FlukaError(f"card name {name} is longer than 8 characters")
    fields = ["" if w is None else (num(w) if isinstance(w, (int, float)) else str(w)) for w in what]
    fields += [""] * (6 - len(fields))
    if len(fields) > 6:
        raise FlukaError(f"{name}: more than six WHAT fields")
    for i, f in enumerate(fields + [sdum]):
        is_name = i == 6 or not isinstance(([*what] + [None] * 6)[i], (int, float))
        if "," in f or (is_name and len(f) > 10):
            raise FlukaError(f"{name}: field '{f}' does not fit")
    if sdum:
        return f"{name:<10}, " + ", ".join(fields) + f", {sdum}"
    while fields and fields[-1] == "":
        fields.pop()                                              # no empty fields at the end
    return f"{name:<10}, " + ", ".join(fields) if fields else name


@dataclass
class Setup:
    """What the writer needs: slabs along +z (FLUKA material name, thickness in cm), the beam, the half size across it. energy_mev is the
    kinetic energy of the whole particle, also for ions; spread is σ_T/T, width σ in cm, field_t the lab's B in tesla (By in FLUKA)."""
    layers: list
    particle: str
    energy_mev: float
    half: float
    primaries: int = 10000
    seed: int = 54217
    bins_z: int = 100
    title: str = "Physics Campus"
    notes: list = field(default_factory=list)
    spread: float = 0.0
    width: float = 0.0
    field_t: float = 0.0


def momentum_fwhm(particle: str, energy_mev: float, spread: float) -> float:
    """FWHM in GeV/c of the momentum of a beam whose kinetic energy T has the relative spread σ_T/T = spread: 2.3548·T·spread/β."""
    m = MASS[particle]
    beta = math.sqrt(energy_mev * (energy_mev + 2 * m)) / (energy_mev + m)
    return FWHM * energy_mev * spread / beta / 1000.0


def setup_from_lab(layers, beam, energy_mev, half, primaries=10000, seed=54217, field_t=0.0, spread=0.0, width=0.0, title="Physics Campus") -> Setup:
    """A Setup from the Matter tab of the Nuclear and Particle Physics lab; what FLUKA would need besides is refused or noted."""
    if beam not in PARTICLE:
        raise FlukaError(f"beam '{beam}': no FLUKA input is written for this particle here")
    lay = []
    for m, t in layers:
        if m not in MATERIAL:
            raise FlukaError(f"material '{m}' has no FLUKA name here")
        lay.append((MATERIAL[m], float(t)))
    return Setup(lay, PARTICLE[beam], float(energy_mev), float(half), int(primaries), int(seed), title=title, spread=float(spread),
                 width=float(width), field_t=float(field_t))


def _wrap(text: str, wide: int = 100) -> list:
    """A comment as lines of at most `wide` characters, the later ones indented (FLUKA reads short lines)."""
    return textwrap.wrap(text, wide, subsequent_indent="*   ", break_long_words=False, break_on_hyphens=False)


def _beam_cards(s: Setup) -> tuple:
    """(comments, notes, cards) of the beam: BEAM with its spread and width, HI-PROPE and IONTRANS for ions."""
    z, a = IONS.get(s.particle, (0, 0))
    heavy = s.particle == "HEAVYION"
    e = s.energy_mev / 1000.0 / (a if heavy else 1)
    text, notes = [], []
    if heavy:
        text.append(f"* Ion: Z = {z}, A = {a}. BEAM takes the kinetic energy per nuclear mass unit: {s.energy_mev:g} MeV / {a} = {s.energy_mev / a:g} MeV.")
    elif a:
        text.append("* Ion: 4-HELIUM. BEAM takes the kinetic energy of the whole nucleus.")
    if a:
        notes.append("the USRBDX energies of the ion are its total kinetic energy, as in the INFN manual; FLUKA versions may differ, compare with yours")
        if s.energy_mev / a > 125:
            notes.append("above 125 MeV per nucleon FLUKA needs DPMJET and RQMD linked in for nucleus-nucleus interactions (executable flukadpm3)")
    dp = 0.0
    if s.spread:
        if heavy:
            notes.append(f"the lab's energy spread (sigma {100 * s.spread:g} %) is NOT written: the manual does not say whether WHAT(2) of BEAM is per "
                         "nuclear mass unit for HEAVYION. The beam is monoenergetic")
        else:
            dp = -momentum_fwhm(s.particle, s.energy_mev, s.spread)
            text.append(f"* Energy spread: sigma {100 * s.spread:g} % of the kinetic energy = Gaussian momentum spread, FWHM {-dp:.6g} GeV/c (= 2.3548 sigma_T / beta).")
    w = 0.0
    if s.width:
        w = -FWHM * s.width
        text.append(f"* Beam width: Gaussian, sigma {s.width:g} cm in x and y = FWHM {-w:.6g} cm.")
    cards = [card("BEAM", -e, dp, 0.0, w, w, 0.0, sdum=s.particle)]
    if heavy:
        cards.append(card("HI-PROPE", float(z), float(a), 0.0))
    if a:
        cards.append(card("IONTRANS", -2.0))                             # full transport of all light and heavy ions
    return text, notes, cards


def write_inp(s: Setup) -> str:
    """The input file as text. Everything the run needs is in it; FLUKA's defaults (PRECISIO) do the rest."""
    if not s.layers:
        raise FlukaError("no layers")
    if not 0 < s.energy_mev <= 1e7:
        raise FlukaError("energy out of range")
    if not 1 <= s.primaries <= 1e9:
        raise FlukaError("primaries out of range")
    for m, t in s.layers:
        if m not in PREDEFINED or m in ("BLCKHOLE",):
            raise FlukaError(f"{m} is not a pre-defined FLUKA material")
        if not t > 0:
            raise FlukaError("a layer has no thickness")
    h = float(s.half)
    edges = [0.0]
    for _m, t in s.layers:
        edges.append(edges[-1] + t)
    L = edges[-1]
    if not 0 <= s.spread <= 0.5 or not 0 <= s.width <= 1e4 or abs(s.field_t) > 50:
        raise FlukaError("spread, width or field out of range")
    big = max(10 * (L + 2 * h), 100.0)
    beam_text, beam_notes, beam_cards = _beam_cards(s)
    if s.field_t:
        beam_text.append(f"* Magnetic field: {s.field_t:g} T in the layers. The lab's x (beam), y, z are z, x, y here: its B along z is By; a positive particle bends towards "
                         + ("-x." if s.field_t > 0 else "+x."))
        beam_notes.append("MGNFIELD uses bends of at most 20 degrees in a step; for thin layers or slow particles check WHAT(1-3) and add STEPSIZE")
    e_gev = s.energy_mev / 1000.0
    lines = ["* FLUKA input written by Physics Campus (Nuclear and Particle Physics Lab, Matter tab).",
             "* Physics Campus does not include or run FLUKA. Check every card against the FLUKA manual before a run.",
             f"* Beam: {s.particle}, kinetic energy {s.energy_mev:g} MeV, {'Gaussian' if s.width else 'pencil'} beam along +z from z = -0.1 cm.",
             "* Layers (pre-defined FLUKA materials, thickness in cm): " + ", ".join(f"{m} {t:g}" for m, t in s.layers) + f"; {2 * h:g} x {2 * h:g} cm across."]
    lines += beam_text
    lines += [f"* NOTE: {n}" for n in [*s.notes, *beam_notes]]
    lines.append("* NOTE: transport and production thresholds come from DEFAULTS PRECISIO; below them the spectra stay empty. "
                 "For low energies set EMFCUT and PART-THR.")
    # TITLE and DEFAULTS first; DEFAULTS in fixed format (SDUM from column 71), so that it is right whether or not FREE is read before it
    lines = [x for y in lines for x in _wrap(y)]
    lines += ["*", "TITLE", s.title[:72] or "Physics Campus", f"{'DEFAULTS':<70}PRECISIO", "FREE",
              *beam_cards,
              card("BEAMPOS", 0.0, 0.0, -0.1, 0.0, 0.0),
              card("GEOBEGIN", sdum="COMBNAME"),
              "    0    0",
              f"SPH blkbody 0. 0. 0. {num(big)}",
              f"SPH void 0. 0. 0. {num(big / 2)}"]
    for i, (z0, z1) in enumerate(zip(edges, edges[1:])):
        lines.append(f"RPP slab{i + 1} {num(-h)} {num(h)} {num(-h)} {num(h)} {num(z0)} {num(z1)}")
    lines.append(f"RPP back {num(-h)} {num(h)} {num(-h)} {num(h)} {num(L)} {num(L + 0.001)}")
    lines += ["END", "BLKBODY 5 +blkbody -void",
              "VOID 5 +void " + " ".join(f"-slab{i + 1}" for i in range(len(s.layers))) + " -back"]
    for i in range(len(s.layers)):
        lines.append(f"LAYER{i + 1} 5 +slab{i + 1}")
    lines += ["BACK 5 +back", "END", "GEOEND",
              card("ASSIGNMA", "BLCKHOLE", "BLKBODY"),
              card("ASSIGNMA", "VACUUM", "VOID"),
              card("ASSIGNMA", "VACUUM", "BACK")]
    for i, (m, _t) in enumerate(s.layers):
        lines.append(card("ASSIGNMA", m, f"LAYER{i + 1}", None, None, 1.0) if s.field_t else card("ASSIGNMA", m, f"LAYER{i + 1}"))
    if s.field_t:
        thin = min(t for _m, t in s.layers)
        lines += ["* uniform field By; at most 20 degrees in a step, boundaries to 1/100 of the thinnest layer (0.05 cm at most)",
                  card("MGNFIELD", 20.0, min(0.05, thin / 100), min(0.1, thin / 20), 0.0, s.field_t, 0.0)]
    last = f"LAYER{len(s.layers)}"
    area = (2 * h) ** 2
    nz = max(1, int(s.bins_z))
    lines += ["* energy deposited along z, GeV/cm3 per primary (multiply by the area across, cm2, for GeV/cm)",
              card("USRBIN", 10.0, "ENERGY", -21.0, h, h, L, sdum="EDEP"),
              card("USRBIN", -h, -h, 0.0, 1.0, 1.0, float(nz), sdum="&"),
              "* fluence of particles leaving through the back face, one way, logarithmic in energy (WHAT(1) = 99)"]
    top = e_gev * (1 + 5 * s.spread)                                     # the spread's upper tail, 5 sigma
    scored = [(s.particle, "BACKBEAM", 1e-6)]
    if s.particle != "PHOTON":
        scored.append(("PHOTON", "BACKPHOT", 1e-6))
    if s.particle not in ("ELECTRON", "POSITRON", "PHOTON"):
        scored.append(("NEUTRON", "BACKNEUT", 1e-14))
    for part, name, emin in scored:
        emax = max(top, 1.01 * emin) if part == s.particle else max(top, 2e-2)
        lines += [card("USRBDX", 99.0, part, -22.0, last, "BACK", area, sdum=name),
                  card("USRBDX", emax, emin, 50.0, 2 * math.pi, 0.0, 1.0, sdum="&")]
    lines += [card("RANDOMIZ", 1.0, float(s.seed)), card("START", float(s.primaries)), "STOP", ""]
    return "\n".join(lines)


# ------------------------------------------------------------------------------------------------ reading results

@dataclass
class Block:
    title: str                                # "integrated" or the solid angle (or x2) interval of the block
    lo: float | None
    hi: float | None
    rows: list                                # [lo, hi, result, error %] (or as many numbers as the file gives)
    expected: int | None


@dataclass
class Detector:
    number: int
    name: str
    blocks: list
    warnings: list


_NUM = re.compile(r"^[\s+\-.0-9EeDd]+$")


def _floats(line):
    try:
        return [float(x.replace("D", "E").replace("d", "e")) for x in line.split()]
    except ValueError:
        return None


def read_tab(text: str) -> list:
    """Detectors of a _tab.lis: each with its blocks of rows. '#' lines name the detector, the number of intervals and the blocks;
    lines of numbers are rows; anything else (column headings) is skipped."""
    dets: list[Detector] = []
    cur = None
    block = None
    expected = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            body = line.lstrip("#").strip()
            m = re.match(r"Detector\s+n:\s*(\d+)\s+(\S+)(.*)", body, re.I)
            if m:
                cur = Detector(int(m.group(1)), m.group(2), [], [])
                dets.append(cur)
                block = Block("integrated" if "integrated" in m.group(3).lower() else "", None, None, [], None)
                cur.blocks.append(block)
                expected = None
                continue
            m = re.match(r"N\.\s*of\s+.*?intervals\s+(\d+)", body, re.I)
            if m and cur is not None:
                expected = int(m.group(1))
                if block is not None and not block.rows:
                    block.expected = expected
                continue
            m = re.match(r"Block\s+n:\s*(\d+)\s+(\S+)\s*:\s*(\S+)", body, re.I)
            if m and cur is not None:
                lo, hi = _floats(m.group(2)), _floats(m.group(3))
                block = Block(f"block {m.group(1)}", lo[0] if lo else None, hi[0] if hi else None, [], expected)
                cur.blocks.append(block)
                continue
            continue
        if _NUM.match(line):
            vals = _floats(line)
            if vals and cur is not None and block is not None:
                block.rows.append(vals)
    for d in dets:
        d.blocks = [b for b in d.blocks if b.rows]
        for b in d.blocks:
            if b.expected is not None and len(b.rows) != b.expected:
                d.warnings.append(f"{d.name} {b.title or 'block'}: {len(b.rows)} rows read, {b.expected} announced")
    return dets


@dataclass
class Total:
    number: int | None
    name: str
    value: float
    error_pct: float
    unit: str
    per_primary: float | None = None          # USRBDX: the value times the area
    area: float | None = None


def read_sum(text: str) -> dict:
    """Totals of a _sum.lis: primaries and, per detector, the total response with its relative error (%)."""
    out = {"primaries": None, "totals": []}
    m = re.search(r"Total\s+primaries\s+run:\s*([0-9.Ee+\-]+)", text)
    if m:
        out["primaries"] = float(m.group(1))
    name, numb, area = "", None, None
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"Detector\s+n:\s*(\d+)\s*(?:\(\s*\d+\s*\))?\s*(\S+)", line, re.I)
        if m:
            numb, name, area = int(m.group(1)), m.group(2), None
            continue
        m = re.search(r"\(?\s*Area:\s*([0-9.Ee+\-]+)", line)
        if m:
            area = float(m.group(1))
            continue
        m = re.search(r"Tot\.\s*resp(?:onse|\.)\s*(\([^)]*\))?\s*(?:\(integrated over x1\))?\s*([0-9.Ee+\-]+)\s*\+/-\s*([0-9.Ee+\-]+)\s*%", line)
        if m:
            unit = (m.group(1) or "").strip("()")
            if "integrated over x1" in line:
                unit = "integrated over x1"
            out["totals"].append(Total(numb, name, float(m.group(2)), float(m.group(3)), unit, area=area))
            continue
        m = re.search(r"-->\s*\(([^)]*)\)\s*([0-9.Ee+\-]+)\s*\+/-\s*([0-9.Ee+\-]+)\s*%", line)
        if m and out["totals"]:
            out["totals"][-1].per_primary = float(m.group(2))
    return out


def read_any(text: str) -> dict:
    """Whatever the file is: {'tab': detectors or [], 'sum': totals or None, 'kind': 'tab'|'sum'|'unknown'}."""
    tab = read_tab(text) if "#" in text else []
    s = read_sum(text)
    kind = "tab" if tab else ("sum" if s["totals"] or s["primaries"] else "unknown")
    return {"tab": tab, "sum": s if kind == "sum" else None, "kind": kind}


def integral(block) -> float:
    """∑ result·(hi − lo) over the rows of a block: for a differential distribution in energy (per GeV) the total over the range."""
    return float(sum(r[2] * (r[1] - r[0]) for r in block.rows if len(r) >= 3))


def summary(path_or_text, lang="en") -> str:
    """Plain text for the command line: what read_any found, with the reader's status."""
    from pathlib import Path
    p = Path(path_or_text) if isinstance(path_or_text, (str, Path)) and len(str(path_or_text)) < 4096 and Path(path_or_text).exists() else None
    text = p.read_text(encoding="utf-8", errors="replace") if p else str(path_or_text)
    got = read_any(text)
    out = [READER_STATUS[0 if lang == "tr" else 1]]
    if got["kind"] == "tab":
        for d in got["tab"]:
            for b in d.blocks:
                out.append(f"detector {d.number} {d.name}, {b.title or 'block'}: {len(b.rows)} rows, integral over energy {integral(b):.6g}")
            out += [f"WARNING: {w}" for w in d.warnings]
    elif got["kind"] == "sum":
        if got["sum"]["primaries"]:
            out.append(f"primaries run: {got['sum']['primaries']:g}")
        for t in got["sum"]["totals"]:
            out.append(f"detector {t.number} {t.name}: {t.value:.7g} +/- {t.error_pct:.4g} % ({t.unit})"
                       + (f"; times the area {t.per_primary:.7g} particles per primary" if t.per_primary is not None else ""))
    else:
        out.append("no FLUKA _tab.lis or _sum.lis layout found")
    return "\n".join(out)


def to_csv(dets) -> str:
    rows = ["detector,block,lo,hi,result,error_percent"]
    for d in dets:
        for b in d.blocks:
            for r in b.rows:
                vals = (r + [math.nan] * 4)[:4]
                rows.append(f"{d.name},{b.title or 'block'},{vals[0]:.7g},{vals[1]:.7g},{vals[2]:.7g},{vals[3]:.7g}")
    return "\n".join(rows) + "\n"
