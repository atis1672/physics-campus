# Third-party licences / Üçüncü taraf lisansları

Physics Campus is MIT-licensed (see `LICENSE`). It uses the libraries, data and fonts below. Nothing of them is changed;
data are reformatted, numbers unchanged. The full list of methods and sources of each laboratory is in
`PARTICLE_LAB.md`, `OPTICS_LAB.md`, `STAT_LAB.md`, `QUANTUM_LAB.md`, `SOLID_LAB.md` and `PLASMA_LAB.md`; the optional
FLUKA bridge, which bundles nothing of FLUKA, is described in `FLUKA_BRIDGE.md`.

## Libraries

| Package | Licence | Needed for |
|---|---|---|
| NumPy | BSD-3-Clause | everything |
| SciPy | BSD-3-Clause | everything |
| Pillow | MIT-CMU (HPND) | 3D picture, saved images |
| Tcl/Tk (tkinter, comes with Python) | Tcl/Tk licence (BSD-style) | the windows |
| vosk (optional, `requirements-voice.txt`) | Apache-2.0 | voice commands |
| sounddevice (optional) | MIT (ships PortAudio, MIT) | voice commands |
| faster-whisper, CTranslate2 (optional) | MIT | voice commands |

**Windows installer** (`Physics_Campus_Setup_*.exe`). It carries, as unchanged files: Python (PSF License), Tcl/Tk,
NumPy and SciPy (with the OpenBLAS (BSD-3-Clause) and GCC runtime libraries (GPL-3.0 with the GCC Runtime Library
Exception) of their wheels) and Pillow; their licence texts, and that of Python, are in the folder `_internal/licenses` of the installed program. ASE, Matplotlib and the voice packages are not in it (installers before 1.1.0
carried ASE; the new one removes that folder). It is built with
PyInstaller (GPL-2.0-or-later with its bootloader exception, which allows any licence for the built program) and
Inno Setup (Inno Setup licence); neither is part of the program.

Voice-command models are not bundled; the one chosen in Settings is downloaded by the program: Vosk small models
(alphacephei.com, Apache-2.0) and Systran faster-whisper models (Hugging Face, MIT, converted from OpenAI Whisper, MIT).

## Data in the Particle Lab

- `particle_lab/nubase.py` holds the NUBASE2020 evaluation (F.G. Kondev, M. Wang, W.J. Huang, S. Naimi, G. Audi,
  *Chinese Physics C* 45, 030001 (2021), open access, CC BY 3.0; Atomic Mass Data Center), reformatted, numbers unchanged.
- `particle_lab/matter.py` quotes attenuation coefficients of NIST Standard Reference Database 126 (J.H. Hubbell,
  S.M. Seltzer, X-Ray Mass Attenuation Coefficients), proton ranges of NIST PSTAR, and material constants of the
  Particle Data Group (Review of Particle Physics).
- Published machine values used for comparison: MAX IV, LCLS, BELLA, Sirius, ESRF-EBS, APS-U (references in `PARTICLE_LAB.md`).
- `particle_lab/emt.py` (crystal page) is our own code for effective medium theory. Its seven parameter sets (Al, Ni, Cu,
  Pd, Ag, Pt, Au) are the parameters of K.W. Jacobsen, P. Stoltze, J.K. Nørskov, *Surf. Sci.* 366, 394 (1996), as
  tabulated in ASE 3.30.0 (`ase.calculators.emt`; ASE is LGPL-2.1-or-later); they were not read from the paper itself.
  Only these published numbers were taken, no code. Lattice constants: C. Kittel, *Introduction to Solid State Physics*,
  8th ed.; atomic weights: CIAAW; units: CODATA 2014. Since 1.1.0 ASE is neither needed nor installed.

## Data in the Optics and Laser Laboratory

- Refractive index formulas: BK7 (Schott data sheet); SiO₂ (I.H. Malitson, *J. Opt. Soc. Am.* 55, 1205 (1965));
  MgF₂ (M.J. Dodge, *Appl. Opt.* 23, 1980 (1984)); Al₂O₃ (I.H. Malitson, M.J. Dodge (1972)); TiO₂ rutile
  (J.R. DeVore, *J. Opt. Soc. Am.* 41, 416 (1951)).
- Nonlinear and electro-optic crystals: BBO (K. Kato, *IEEE J. Quantum Electron.* 22, 1013 (1986)); KTP (K. Kato,
  E. Takaoka, *Appl. Opt.* 41, 5040 (2002)); LiNbO₃ (D.E. Zelmon et al., *J. Opt. Soc. Am. B* 14, 3319 (1997);
  *International Tables for Crystallography* D, 1.6); KDP (F. Zernike, *J. Opt. Soc. Am.* 54, 1215 (1964); r₆₃:
  *Appl. Opt.* 62, 4971 (2023)); KD*P (K.W. Kirby, L.G. DeShazer, *J. Opt. Soc. Am. B* 4, 1072 (1987)).
- Metals: Ag, Au (P.B. Johnson, R.W. Christy, *Phys. Rev. B* 6, 4370 (1972)). TGG Verdet constant (Northrop Grumman Synoptics).
- Fibre: Corning SMF-28 data sheets. Photonic crystals: MIT MPB documentation (Data Analysis Tutorial); J.D. Joannopoulos
  et al., *Photonic Crystals*.
- Laser media: National Academies, *Laser Sources and Their Fundamental and Engineering Limits*, table C-3; ruby:
  W. Koechner, *Solid-State Laser Engineering*.

## Logos and fonts

The logos of Physics Campus and of its six laboratories (Nuclear and Particle Physics, Optics and Laser, Statistical Physics
and Thermodynamics, Quantum Physics, Solid State Physics, Plasma Physics; `assets/icons`, `docs/logo`) are part of this project
(MIT). Their lettering uses the Outfit typeface (SIL Open Font License 1.1, `docs/logo/OFL-Outfit.txt`), converted to
outlines; no font file is shipped.
