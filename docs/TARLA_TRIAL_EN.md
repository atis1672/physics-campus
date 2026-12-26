# A trial note for TARLA: three experiments in the linac tab

Physics Campus 1.1.0 · Nuclear and Particle Physics Laboratory · **Linac** tab · Türkçe: [`TARLA_TRIAL_TR.md`](TARLA_TRIAL_TR.md)

**What this is.** The "TARLA values" button of the tab is a representation built from published numbers only; it is not the machine's real
setting. TARLA has not seen or approved this preset. The aim is that people who work with electron linacs try the model and say what is wrong.

**Values taken:** 4 nine-cell TESLA cavities in 2 cryomodules, 1.3 GHz, at most 10 MV/m [1]; a thermionic gun of about 250 keV, 15–40 MeV,
bunch length 0.4–6 ps, energy spread < 100 keV (rms) [1, 2]; bunch charge up to 77 pC [2] or 120 pC [1]; the undulators U25 (λu 2.5 cm,
60 periods) and U90 (9 cm, 40 periods) [3]; infrared light of 5–350 µm [2].
**Assumed by us:** 2 ps and 10 keV at the entrance, every size of the chicane, the 20 keV spread before it, K = 1.5 for U90.

## Three experiments

In each, choose the experiment, press **TARLA values**, then **Start**.

1. **RF cavities.** A 0.25 MeV bunch comes out of 4 cavities at 10 MV/m with 41.6 MeV (formula for β = 1: 41.8); about 9.6 MV/m is enough for the
   published 40 MeV. A slow electron gains most in the first cavity at a phase 36° earlier. Set the phase to −10°: the rms spread goes from
   about 20 keV to about 110 keV.
2. **Bunch compression (chicane).** The sizes are an example. A bend of 10° gives R56 = 71 mm and turns a 2 ps bunch into 1.54 ps; 14° gives
   1.12 ps. Enter the angle and lengths of your own chicane and compare with the result you know.
3. **Infrared FEL.** U90, K = 1.5, 30 MeV: λ = 26.8 µm. With K from 0.554 to 3.048 and 15 to 40 MeV it covers 8.3–276 µm.

For a sweep use **Experiment → Research mode** (it writes CSV, SVG and a methods text). If you use FLUKA: in the Through matter tab set up, for
example, 30 MeV electrons on 0.3 cm of lead and write the input with **File → FLUKA**. The input has not been run in real FLUKA yet; check its cards.

## Known limits

- No space charge (not at 250 keV either), wake fields, CSR or transverse motion; no gaps between cavities, couplers or higher modes.
- The bunchers after the gun are left out; the bunch enters the first cavity at 250 keV. All cavities have the same gradient and their own crest.
- For the FEL only the resonance wavelength and the spectrum of one electron are calculated; no gain, saturation or optical cavity.
- The Through matter tab does not follow neutrons: do not use it for radiation safety, shielding or dose.

## What we would like to learn

1. Which of the numbers above disagrees with what you know, and by how much?
2. What is missing first: bunchers, space charge, transverse optics, FEL gain?
3. If you run the FLUKA input: which card gave a warning or an error, with which version? A small `_tab.lis` and `_sum.lis` are enough to test our reader.
4. Would you give this tab to a student or a newcomer? What should change?

**Sources:** [1] A. Aksoy et al., IPAC2019, TUPMP048. [2] tarla-fel.org, the pages on the accelerator and on the beam lines (in Turkish).
[3] H. Tugay, S. Özkorucuklu, SDU Journal of Science (E-Journal) 9, 95 (2014). Methods and checks: [`PARTICLE_LAB.md`](../PARTICLE_LAB.md),
[`FLUKA_BRIDGE.md`](../FLUKA_BRIDGE.md).
