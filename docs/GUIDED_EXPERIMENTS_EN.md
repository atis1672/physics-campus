# Guided experiments · Physics Campus 1.1.0

To open an experiment in the program: on its tab, Experiment menu → Guided experiment → Set up the experiment.

Write your prediction first, then run the experiment. If your instructor gave you a class code, enter it and your number in Experiment → Student data: your settings and random seed become your own, and the numbers on this sheet are example settings. Write your measurements into Experiment → Measurement table.

This file is written from the program's list of experiments (`python tools/make_worksheets.py`); do not edit it by hand. Licence: CC BY 4.0.

## Student sheet

### Particle Lab

#### 1. Rutherford scattering: how close does the alpha come?

**Goal:** Find the closest approach of 5 MeV alphas sent at a gold nucleus and compare it with the distance at which the two nuclei touch.

**Settings:** Topic: Rutherford scattering; projectile α, target Au-197, laboratory energy 5 MeV, 60 particles drawn.

**Your prediction (before the experiment):** How close does an alpha coming head on get to the nucleus: a few fm or tens of fm? Do most scattered alphas go to small angles or to large ones?

..........................................................................................

..........................................................................................

**Question:** d is inversely proportional to the energy. At what alpha energy does the closest approach come down to the contact distance? Set the energy there and read the info box.

#### 2. Bragg peak: where do protons stop in water?

**Goal:** See that protons leave their energy at the end of their path, and compare the range with the NIST PSTAR value.

**Settings:** Ready experiment: Bragg peak; particle proton, kinetic energy 150 MeV, material water, thickness 20 cm, no second layer, 25 drawn, 2000 in total.

**Your prediction (before the experiment):** How do protons leave their energy in water: at the entrance, evenly along the way, or at the end? How many cm do they go?

..........................................................................................

..........................................................................................

**Question:** Set the energy to 200 MeV and the thickness to 30 cm. Where does the peak move? Why must the thickness change too?

#### 3. The Z boson: a mass peak event by event

**Goal:** Measure the invariant mass from Z → μ⁺μ⁻ events and see how the resolution of the detector widens the peak.

**Settings:** Process Z → μ⁺μ⁻, magnetic field 2 T, 20000 collisions.

**Your prediction (before the experiment):** At which value does the invariant mass of the two muons peak in the histogram? Is the peak narrow or wide, and what sets its width?

..........................................................................................

..........................................................................................

**Question:** Lower the magnetic field to 0.5 T and start again. Where does the peak stay, and what happens to its width? Why?

#### 4. Event reading: where can pions and kaons no longer be told apart?

**Goal:** Hold a collision, click its tracks, guess what each particle is from what was measured, and find at which momentum the time of flight is no longer enough.

**Settings:** Process φ → K⁺K⁻, magnetic field 2 T, 20000 collisions. Once an event shows, press “Hold and read the event” or click a track.

**Your prediction (before the experiment):** At the same momentum, do a pion, a kaon and a proton cover 1.1 m in the same time? Which arrives last, and does the difference grow or shrink with momentum?

..........................................................................................

..........................................................................................

**Question:** As the momentum grows, β comes close to 1. Above which momentum is the difference in time of flight of a pion and a kaon over 1.1 m smaller than three times the 80 ps resolution? Work it out with Δt = L (m_K² − m_π²) / (2 p² c) and compare it with the tracks for which the window says “cannot tell π, K and p apart”.

#### 5. FODO ring: the stability limit

**Goal:** Find how the balance of focusing and defocusing lenses holds the beam, and where it no longer can.

**Settings:** Particle proton, momentum 7 GeV/c, 24 cells, cell length 10 m, focal length 4 m; the other fields at their default.

**Your prediction (before the experiment):** As the lenses get stronger (shorter focal length), does the ring always get more stable, or is there a limit?

..........................................................................................

..........................................................................................

**Question:** Lower the focal length step by step. Below which value does the program find the ring unstable? Relate it to the cell length.

#### 6. Undulator: at what energy does it shine?

**Goal:** Calculate the energy of the first harmonic of an undulator and see how the parameter K changes its colour.

**Settings:** Light source: undulator; electron energy 3 GeV, period 18 mm, K = 1.8; the other fields at their default (like MAX IV).

**Your prediction (before the experiment):** When K grows, does the photon energy of the light go up or down? What happens when the electron energy grows?

..........................................................................................

..........................................................................................

**Question:** Lower K to 1.0 (like opening the magnet gap). What is the energy of the first harmonic now?

#### 7. Crystal hit: can an electron move an atom?

**Goal:** Find the largest energy that a fast electron can give a copper atom, and compare it with the displacement threshold.

**Settings:** Metal Cu; particle electron, energy 1 MeV. The crystal simulation needs the optional ase library; this calculation shows without it.

**Your prediction (before the experiment):** How many eV at most can an electron give a copper atom tens of thousands of times heavier: 1 eV, 10 eV or 100 eV?

..........................................................................................

..........................................................................................

**Question:** If the threshold is 19 eV, how many MeV does the electron need at least? Find it by changing the energy field.

### Optics & Laser Lab

#### 1. Resonator: at which lengths is it stable?

**Goal:** Find the stability condition of a resonator with two spherical mirrors (0 < g1·g2 < 1) by changing its length.

**Settings:** Beam: resonator; wavelength 1064 nm, length 300 mm, R1 = 500 mm, R2 = 400 mm, mode TEM00.

**Your prediction (before the experiment):** As the distance between the mirrors grows, does the resonator stay stable? If there are unstable ranges, where could they be?

..........................................................................................

..........................................................................................

**Question:** Increase the length from 300 mm to 1000 mm. In which ranges is the resonator stable?

#### 2. Pockels cell: the half-wave voltage of KD*P

**Goal:** Find the voltage (V_pi) at which an electro-optic crystal switches light on and off.

**Settings:** Polarisation: Pockels; wavelength 632.8 nm, crystal KD*P, voltage 1000 V, analyser 90° (crossed).

**Your prediction (before the experiment):** As voltage is put on the crystal, how does the light through the crossed analyser change? Is the half-wave voltage volts or kilovolts?

..........................................................................................

..........................................................................................

**Question:** Set the voltage to V_pi: what happens to the transmitted light? Then set the wavelength to 1064 nm: what is V_pi in kV?

#### 3. Airy disc: the first dark ring

**Goal:** Measure the radius of the first dark ring in the diffraction pattern of a circular opening (1.22 λ z / D).

**Settings:** Diffraction: round hole; wavelength 632.8 nm, diameter 1 mm, far field, distance 1 m.

**Your prediction (before the experiment):** What does the far image of a round opening look like? When the opening gets smaller, do the rings grow or shrink?

..........................................................................................

..........................................................................................

**Question:** Set the diameter to 0.5 mm. What happens to the ring? What does this say about the resolving power of a telescope?

#### 4. Anti-reflection coating: why does it not reach zero?

**Goal:** See how far a quarter-wave MgF2 coating lowers the reflection of a glass surface.

**Settings:** Thin film: antireflection; layer MgF2 q, front air, substrate BK7, design wavelength 550 nm, 440-800 nm, 0°.

**Your prediction (before the experiment):** Does a quarter-wave MgF2 coating bring the reflection of the glass down to zero? At which wavelengths does it work best?

..........................................................................................

..........................................................................................

**Question:** Why is the reflection not zero? A layer of which index would give zero?

#### 5. Laser threshold: when does it start to shine?

**Goal:** See how the laser starts once the pump passes threshold, and how the output mirror changes threshold and efficiency.

**Settings:** Laser: switching on; medium Nd:YAG, crystal 10 mm, cavity 150 mm, spot 200 µm, output mirror 5 %, other loss 2 %, pump 0.3 W.

**Your prediction (before the experiment):** As the pump power grows, how does the output change: does it start at once or after a threshold? What kind of line is the graph?

..........................................................................................

..........................................................................................

**Question:** Set the output mirror to 10 %. How do threshold and slope change? Why?

#### 6. Second harmonic: the phase-matching angle of BBO

**Goal:** Find the angle at which BBO is cut to make 532 nm from 1064 nm, and how sensitive it is to that angle.

**Settings:** Second harmonic: BBO; wavelength 1064 nm, type I, length 5 mm, intensity 100 MW/cm², tilt 0.

**Your prediction (before the experiment):** When the crystal is tilted a little from the phase-matching angle, how much does the second harmonic drop: a little, or nearly all of it?

..........................................................................................

..........................................................................................

**Question:** Set the tilt to 0.5 mrad, then to 1 mrad. What happens to the conversion?

#### 7. Fibre: why is the zero dispersion not the data sheet's?

**Goal:** Find the wavelength at which the dispersion of an SMF-28-like fibre is zero, and discuss where the model departs from the real fibre.

**Settings:** Photonics: fibre; wavelength 1550 nm, core diameter 8.2 µm, Δ = 0.36 %.

**Your prediction (before the experiment):** Near which wavelength does the dispersion of a single-mode fibre cross zero: 850 nm, 1310 nm or 1550 nm?

..........................................................................................

..........................................................................................

**Question:** Why does the model fall 7-27 nm short? Which assumptions move the zero?

## Instructor note

The settings and expected results of each student: Experiment → Instructor: answer key (with the class code and a range of numbers).

### Particle Lab

#### 1. Rutherford scattering: how close does the alpha come?

**What you will see:** The orbits are hyperbolas; an alpha coming head on gets to d ≈ 46.4 fm and turns back. The nuclei touch at about 10.9 fm, so the nuclear force plays no part, and the measured angular distribution lies on the Rutherford formula.

**Answer:** About 21.3 MeV (5 MeV × 46.4 / 10.9). Above it the backscattered alphas touch the nucleus; real measurements depart from the Rutherford formula there (anomalous scattering).

**Where the model departs from reality:** The nuclei are point charges; screening by the electrons and the nuclear force are left out. Below the contact distance the results do not hold.

#### 2. Bragg peak: where do protons stop in water?

**What you will see:** The graph “Energy left at each depth” rises slowly, makes a sharp peak near 15.8 cm and falls at once. The program's CSDA range is 15.77 cm; NIST PSTAR gives 15.77 g/cm². The peak comes from protons that, slowing down in the last millimetres, leave much more energy.

**Answer:** To about 26.0 cm (PSTAR 25.96 g/cm²). 20 cm of water cannot stop 200 MeV protons: they leave at the back before making the peak. This is why proton therapy moves the peak to the depth of the tumour with the energy.

**Where the model departs from reality:** This is no dose or shielding calculation. Nuclear interactions are simplified and neutrons are not followed; range straggling and very low energies are approximate.

#### 3. The Z boson: a mass peak event by event

**What you will see:** The histogram fills as events arrive; the peak sits at 91.2 GeV (Z mass 91.19 GeV, natural width 2.5 GeV). The measured peak is a little wider, because the momentum of the muons is measured from the bending of their tracks.

**Answer:** The peak stays at 91 GeV but becomes about twice as wide. The momentum resolution σp/p ∝ p / (B L²): in a weak field the track bends less, and the same position error gives a larger momentum error.

**Where the model departs from reality:** Events are drawn from a Breit-Wigner distribution; there are no parton distributions, radiative corrections or real triggers. The detector is simplified to one cylinder.

#### 4. Event reading: where can pions and kaons no longer be told apart?

**What you will see:** The window shows, for every particle, the measured charge, momentum, speed (β), the mass from p and β measured separately, the calorimeter energy and where it stopped; the true identity shows only when asked. Kaons below 1 GeV/c come out near 0.49 GeV/c², and the time of flight fits only K. Pick the two kaons and guess K for both: the invariant mass gives the mass of the φ (1.019 GeV/c²).

**Answer:** About 1.3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1.31 GeV/c. Kaons and protons can be told apart up to 2.2 GeV/c. At higher momentum, experiments use energy loss (dE/dx), Cherenkov or transition-radiation detectors; the time of flight alone is not enough.

**Where the model departs from reality:** The flight path is taken from the beam line, the time resolution is fixed and has no tails, and there is no dE/dx measurement. The hadronic calorimeter has a resolution of 100 %/√E; there are no reconstruction errors and no pile-up.

#### 5. FODO ring: the stability limit

**What you will see:** The beam goes round and its size stays bounded. The phase advance per cell μ = 2 arcsin(L / 4f) = 77.4°.

**Answer:** Once f < L/4 = 2.5 m: μ reaches 180°, |trace(M)| > 2 and the beam grows until it is lost. 2.51 m is stable, 2.49 m is not.

**Where the model departs from reality:** Thin lenses and linear optics; apart from the sextupoles and radiation there are no non-linear effects, errors or coupling.

#### 6. Undulator: at what energy does it shine?

**What you will see:** The spectrum shows the odd harmonics. The first harmonic λ1 = λu (1 + K²/2) / 2γ² = 0.684 nm, that is 1.81 keV.

**Answer:** 3.17 keV: the energy goes with 1 / (1 + K²/2), 1.81 × 2.62 / 1.5. This is how beamlines tune their energy.

**Where the model departs from reality:** The field is a perfect sine; phase errors, the ends of the field and the full effect of the energy spread are approximate.

#### 7. Crystal hit: can an electron move an atom?

**What you will see:** The line under the form: a 1 MeV electron can give this atom at most 68 eV (Tmax = 2E(E + 2mc²) / Mc²). That is above copper's lowest displacement threshold (about 19 eV, along <100>).

**Answer:** About 0.40 MeV. This is why damage in electron microscopes starts above a certain accelerating voltage.

**Where the model departs from reality:** Tmax is a two-body collision only; the threshold depends on direction and temperature (dpa numbers use 30 eV, an average over directions). The crystal simulation uses the EMT potential, a small cell and a few ps; there is no electronic stopping.

### Optics & Laser Lab

#### 1. Resonator: at which lengths is it stable?

**What you will see:** g1 = 1 − L/R1 = 0.4, g2 = 0.25, product 0.1: the resonator is stable, and the mode has a bounded waist between the mirrors.

**Answer:** 0-400 mm and 500-900 mm. Between 400 and 500 mm g1·g2 < 0, above 900 mm g1·g2 > 1. At the edges the mode size grows without bound.

**Where the model departs from reality:** Paraxial Gaussian optics; no mirror apertures, diffraction losses or thermal lensing of the gain medium.

#### 2. Pockels cell: the half-wave voltage of KD*P

**What you will see:** The info box gives V_pi ≈ 3.73 kV: λ / (2 no³ r63). At 1000 V the retardance is 48°, and little light passes the crossed analyser.

**Answer:** At V_pi the polarisation turns by 90° and all the light passes. At 1064 nm V_pi ≈ 6.4 kV, the value of data sheets; it goes with λ, a little more because the index is lower.

**Where the model departs from reality:** The electro-optic coefficient is constant; temperature, piezoelectric resonances and electrode edges are left out.

#### 3. Airy disc: the first dark ring

**What you will see:** A bright disc in the centre and fading rings. The first dark ring has a radius of 0.772 mm: 1.22 × 632.8 nm × 1 m / 1 mm.

**Answer:** The radius doubles to 1.544 mm. The larger the opening, the smaller the disc: telescopes with large mirrors separate closer stars (Rayleigh criterion).

**Where the model departs from reality:** Scalar diffraction, one wavelength and a plane wave; no edge thickness of the opening and no polarisation.

#### 4. Anti-reflection coating: why does it not reach zero?

**What you will see:** Bare BK7 reflects 4.24 % at 550 nm; the coating brings this down to 1.25 %. The curve is lowest at 550 nm and rises at both ends.

**Answer:** Zero needs n1 = √(n0·ns) = 1.232; MgF2 has 1.38. No durable material has a lower index, so two- or three-layer coatings are used (see the three-layer AR experiment).

**Where the model departs from reality:** The layers are flat, uniform and lossless; no surface roughness or pores.

#### 5. Laser threshold: when does it start to shine?

**What you will see:** Threshold ≈ 102 mW, slope efficiency ≈ 43.7 %. At switch-on the output makes a few dying oscillations (relaxation oscillations) and settles.

**Answer:** The threshold rises to ≈ 180 mW and the slope to ≈ 51.1 %: more loss needs more gain, but the useful output takes a larger share of the losses. The best output mirror balances the two.

**Where the model departs from reality:** Rate equations, one mode and uniform pumping; no thermal lensing or spatial hole burning. No laser safety class is calculated.

#### 6. Second harmonic: the phase-matching angle of BBO

**What you will see:** Phase-matching angle θ ≈ 22.8° (the same as Kato's measurement). The green power grows along the crystal.

**Answer:** At 0.5 mrad the conversion falls to about half, at 1 mrad almost nothing is left (about 2 %). The acceptance (full width) of the 5 mm crystal is about 1 mrad; a longer crystal converts more but needs a narrower angle.

**Where the model departs from reality:** Plane wave, continuous light; beam walk-off, heating and absorption of the second harmonic are simplified.

#### 7. Fibre: why is the zero dispersion not the data sheet's?

**What you will see:** A single-mode fibre; the dispersion graph crosses zero near 1297 nm. The Corning SMF-28 data sheet gives 1304-1324 nm.

**Answer:** The model has a step profile, a Δ independent of wavelength, and takes the core material from pure silica. In the real fibre the material dispersion of the Ge-doped core and the graded profile change the waveguide dispersion; manufacturing tolerance widens the range.

**Where the model departs from reality:** Weak guidance (LP modes), a round and straight fibre; no bending, birefringence or polarisation mode dispersion.
