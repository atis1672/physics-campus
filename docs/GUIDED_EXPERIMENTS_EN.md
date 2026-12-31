# Guided experiments · Physics Campus 1.1.0

To open an experiment in the program: on its tab, Experiment menu → Guided experiment → Set up the experiment.

Write your prediction first, then run the experiment. If your instructor gave you a class code, enter it and your number in Experiment → Student data: your settings and random seed become your own, and the numbers on this sheet are example settings. Write your measurements into Experiment → Measurement table.

Three levels: the question is the guided part (undergraduate); going deeper asks for a derivation, the systematic errors and settings of your own (master's); research asks for a real calculation with your own or published data and compares the result, with its source, with a published value (doctorate). Your instructor says which levels to do. The answers are for level 1 only; at levels 2 and 3 the derivation and the comparison are the answer.

This file is written from the program's list of experiments (`python tools/make_worksheets.py`); do not edit it by hand. Licence: CC BY 4.0.

## Student sheet

### Nuclear and Particle Physics Laboratory

#### 1. Rutherford scattering: how close does the alpha come?

**Goal:** Find the closest approach of 5 MeV alphas sent at a gold nucleus and compare it with the distance at which the two nuclei touch.

**Settings:** Topic: Rutherford scattering; projectile α, target Au-197, laboratory energy 5 MeV, 60 particles drawn.

**Your prediction (before the experiment):** How close does an alpha coming head on get to the nucleus: a few fm or tens of fm? Do most scattered alphas go to small angles or to large ones?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** d is inversely proportional to the energy. At what alpha energy does the closest approach come down to the contact distance? Set the energy there and read the info box.

**Going deeper (level 2, master's):** Derive the closest approach from energy conservation: d = zZe²/(4πε₀·E_cm), E_cm = E_lab·M/(m + M). Work out by how many per cent using E_lab instead of E_cm changes d for gold and for copper. Derive the relation b = (d/2)·cot(θ/2) between impact parameter and scattering angle and test it on a few of the drawn orbits. Systematic error: the alpha loses energy in the target foil; on the Through matter tab find the energy a 5 MeV alpha leaves in 1 µm of lead (the material closest to gold) and work out its effect on d.

**Research (level 3, doctorate):** Enter Geiger and Marsden's measurements on gold (Phil. Mag. 25, 604, 1913; table of angle and counts) into the Measurement table: x = 1/sin⁴(θ/2), y = counts. Fit a line through the origin and say from χ²/dof and the p value whether the Rutherford law fits the data. Then take the alpha energy at which Farwell and Wegner's measurement on lead (Phys. Rev. 95, 1212, 1954) departs from Rutherford, work out the contact distance and compare it with the program's 1.2·(A₁^⅓ + A₂^⅓) + 2 fm.

#### 2. Bragg peak: where do protons stop in water?

**Goal:** See that protons leave their energy at the end of their path, and compare the range with the NIST PSTAR value.

**Settings:** Ready experiment: Bragg peak; particle proton, kinetic energy 150 MeV, material water, thickness 20 cm, no second layer, 25 drawn, 2000 in total.

**Your prediction (before the experiment):** How do protons leave their energy in water: at the entrance, evenly along the way, or at the end? How many cm do they go?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the energy to 200 MeV and the thickness to 30 cm. Where does the peak move? Why must the thickness change too?

**Going deeper (level 2, master's):** Show from the Bethe formula that the range goes roughly as R ∝ E^p (Bragg–Kleeman rule, p ≈ 1.75–1.8). Read the CSDA range at 70, 100, 150, 200 and 230 MeV, fit a power law in the Measurement table and give p with its error. Systematic error: from the term ln(2mc²β²γ²/I) of the Bethe formula, estimate by about how many per cent the range at 150 MeV changes when the mean excitation energy I of water goes from 75 eV (ICRU 49) to 78 eV (ICRU 90).

**Research (level 3, doctorate):** Take the CSDA ranges of 50–250 MeV protons in water from NIST PSTAR (physics.nist.gov), compare them with the program's values at the same energies and plot the relative difference against energy. Enter a published depth-dose curve in a water phantom into the Measurement table and find R80 (the depth behind the peak where the dose falls to 80 %); R80 is known to lie close to the CSDA range (Paganetti, Phys. Med. Biol. 57, R99, 2012). Discuss the causes of the difference (range straggling, nuclear interactions, the value of I).

#### 3. The Z boson: a mass peak event by event

**Goal:** Measure the invariant mass from Z → μ⁺μ⁻ events and see how the resolution of the detector widens the peak.

**Settings:** Process Z → μ⁺μ⁻, magnetic field 2 T, 20000 collisions.

**Your prediction (before the experiment):** At which value does the invariant mass of the two muons peak in the histogram? Is the peak narrow or wide, and what sets its width?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the magnetic field to 0.5 T and start again. Where does the peak stay, and what happens to its width? Why?

**Going deeper (level 2, master's):** Derive the mass resolution: for two light particles m² ≈ 2p₁p₂(1 − cos θ₁₂); neglecting the angle error, σ_m/m = ½·√((σ₁/p₁)² + (σ₂/p₂)²). With the track resolution of the program (σ_pT/pT = 3·10⁻⁴·pT ⊕ 0.008 at 2 T, inversely proportional to the field; PARTICLE_LAB.md) work out the width expected for 45 GeV muons, combine it with the natural width of the Z (Γ = 2.4952 GeV, PDG) and compare with the full width at half maximum of the peak. Systematic error: if the scale of the magnetic field is wrong by 0.1 %, by how many MeV does the peak move?

**Research (level 3, doctorate):** Take the invariant-mass distribution of Z → μμ events from open data (for example CMS or ATLAS, opendata.cern.ch) and put it beside the CSV of your own run. Fit a convolution of a Breit–Wigner and a Gaussian (Voigt) to both with your own code (for example scipy); find the mass and the experimental resolution and compare the mass with the LEP result (m_Z = 91.1876 ± 0.0021 GeV, PDG). Write what explains the difference (field scale, material, final-state radiation).

#### 4. Event reading: where can pions and kaons no longer be told apart?

**Goal:** Hold a collision, click its tracks, guess what each particle is from what was measured, and find at which momentum the time of flight is no longer enough.

**Settings:** Process φ → K⁺K⁻, magnetic field 2 T, 20000 collisions. Once an event shows, press “Hold and read the event” or click a track.

**Your prediction (before the experiment):** At the same momentum, do a pion, a kaon and a proton cover 1.1 m in the same time? Which arrives last, and does the difference grow or shrink with momentum?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** As the momentum grows, β comes close to 1. Above which momentum is the difference in time of flight of a pion and a kaon over 1.1 m smaller than three times the 80 ps resolution? Work it out with Δt = L (m_K² − m_π²) / (2 p² c) and compare it with the tracks for which the window says “cannot tell π, K and p apart”.

**Going deeper (level 2, master's):** Derive the approximation Δt ≈ L(m_K² − m_π²)/(2p²c) from β = p/√(p² + m²) and work out its difference from the exact formula at 1 GeV/c. Write the separation as n_σ = Δt/σ_t and show that the momentum where separation ends scales as 1/√σ_t and as √L; work it out for 50 ps and 120 ps. Systematic error: how do an uncertainty of 1 cm in the flight path and of 30 ps in the collision time add to σ_t?

**Research (level 3, doctorate):** Read the performance of a published time-of-flight system (for example ALICE TOF, resolution about 80 ps; Eur. Phys. J. Plus 128, 44, 2013). Take the momentum where π/K separation ends from the paper's β–p distribution, scale it to ALICE's flight path of about 3.7 m and compare it with the program's value for 80 ps and 1.1 m.

#### 5. FODO ring: the stability limit

**Goal:** Find how the balance of focusing and defocusing lenses holds the beam, and where it no longer can.

**Settings:** Particle proton, momentum 7 GeV/c, 24 cells, cell length 10 m, focal length 4 m; the other fields at their default.

**Your prediction (before the experiment):** As the lenses get stronger (shorter focal length), does the ring always get more stable, or is there a limit?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the focal length step by step. Below which value does the program find the ring unstable? Relate it to the cell length.

**Going deeper (level 2, master's):** Write the transfer matrix of one FODO cell with thin-lens matrices and derive cos μ = 1 − L²/(8f²) (L the cell length, f the focal length of each lens); show from |cos μ| ≤ 1 that stability needs f ≥ L/4. Derive β_max = L(1 + sin(μ/2))/sin μ and compare with the program's β graph. Work out the tune of the ring from Q = N·μ/2π and explain why a tune near an integer or a half integer is dangerous (resonance). Systematic error: how far does a 1 % error in the focal length move the tune?

**Research (level 3, doctorate):** Set up the arc cell of a real ring: the LHC Design Report Vol. 1 (CERN-2004-003) gives a cell length of about 106.9 m and a phase advance of about 90° per cell. Choose the focal length that gives this phase advance; read β_max from the program's β graph and compare it with the thin-lens formula and with the report's roughly 180 m. Write the cause of the difference (thick lenses, dipoles, layout).

#### 6. Undulator: at what energy does it shine?

**Goal:** Calculate the energy of the first harmonic of an undulator and see how the parameter K changes its colour.

**Settings:** Light source: undulator; electron energy 3 GeV, period 18 mm, K = 1.8; the other fields at their default (like MAX IV).

**Your prediction (before the experiment):** When K grows, does the photon energy of the light go up or down? What happens when the electron energy grows?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower K to 1.0 (like opening the magnet gap). What is the energy of the first harmonic now?

**Going deeper (level 2, master's):** Derive the undulator equation λ₁ = λ_u/(2γ²)·(1 + K²/2 + γ²θ²). Use K = 0.934·B[T]·λ_u[cm] to find how many tesla K = 1.8 means. Change the electron energy and K, write the energy of the first harmonic into the Measurement table and test that E₁·(1 + K²/2) against γ² is a line through the origin. Systematic error: by about how much does a 0.1 % spread of the electron energy widen the harmonic; compare it with the natural width (about 1/N, N the number of periods).

**Research (level 3, doctorate):** Enter the published values of a real undulator beamline (electron energy, period, range of K; the facility's data sheet), work out the tuning range of the first harmonic and compare it with the beamline's published photon energy range. Run SPECTRA (Tanaka and Kitamura, J. Synchrotron Rad. 8, 1221, 2001) with the same values and compare the peak energy and width; discuss the difference (emittance, energy spread, finite number of periods).

#### 7. Crystal hit: can an electron move an atom?

**Goal:** Find the largest energy that a fast electron can give a copper atom, and compare it with the displacement threshold.

**Settings:** Metal Cu; particle electron, energy 1 MeV. This calculation shows under the form without starting the simulation.

**Your prediction (before the experiment):** How many eV at most can an electron give a copper atom tens of thousands of times heavier: 1 eV, 10 eV or 100 eV?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** If the threshold is 19 eV, how many MeV does the electron need at least? Find it by changing the energy field.

**Going deeper (level 2, master's):** Derive the largest energy transfer in a relativistic two-body collision: T_max = 2E(E + 2mc²)/(Mc²), M ≫ m. Work out how the least electron energy needed changes when the threshold of copper goes from 19 eV (<100>) to 30 eV (average over directions). Do the same for nickel and gold and show how it scales with the atomic mass. Systematic error: the threshold depends on direction and temperature; give the least energy as a range.

**Research (level 3, doctorate):** Read the threshold surface of copper measured in an electron microscope (King, Merkle and Meshii, Phys. Rev. B 23, 6319, 1981). Work out the least electron energies from the published thresholds and compare them with the accelerating voltages of the paper. Run the program's crystal simulation in different directions and at different energies, find the least transfer that moves the atom, compare it with the published value and discuss the limits of the EMT potential.

#### 8. Beta spectrum: the end point and log ft of P-32

**Goal:** Measure the end-point energy from the P-32 spectrum with a Kurie plot, compare it with Q from the masses and test log ft against the ENSDF value.

**Settings:** Kind: beta spectrum; parent P-32, level 0 keV, branch 100 %, allowed shape, 200000 events, resolution (FWHM) 0 keV, threshold 0 keV, Kurie range automatic, relativistic Fermi function; seed 2026.

**Your prediction (before the experiment):** Do all beta electrons leave with the same energy, or is their energy spread? Is the mean energy above or below half the end-point energy?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Raise the resolution to 50 keV and the threshold to 100 keV and start again. Where does the Kurie line bend? Does the end point change?

**Going deeper (level 2, master's):** Derive the allowed shape N(p) ∝ F(Z, E)·p²·(Q − T)² from Fermi's golden rule and show why the Kurie plot is a straight line. Switch the Fermi function from relativistic to non-relativistic (Fermi 1934) and compare how much log ft changes for P-32 and for a heavy nucleus. Systematic error: set the Kurie range to 0–1800 keV, the resolution to 50 keV and the threshold to 100 keV; how do χ²/dof and Q change? How do you choose the range so that the end point is not biased?

**Research (level 3, doctorate):** Load a beta spectrum you measured or a published one (energy and counts, CSV) into the Own spectrum kind; choose Z, A and the shape, find Q with its error from the Kurie line and compare it with the value from the AME2020/NUBASE2020 masses. Discuss the effect of the detector response (resolution, backscattering, threshold). Compare the log ft values of a group of decays with ENSDF (nndc.bnl.gov) and estimate the size of the finite-size and screening corrections in heavy nuclei (Huber 2011; Hayen et al., Rev. Mod. Phys. 90, 015008, 2018).

#### 9. Gamma transition: why is the 2⁺ level of Sm-152 so fast?

**Goal:** Compare the measured partial γ half-life of the 121.78 keV E2 transition with the single-particle (Weisskopf) estimate and find B(E2) in Weisskopf units.

**Settings:** Kind: gamma transition; case Sm-152, A = 152, E = 121.78 keV, multipolarity E2, half-life of the level 1.403 ns, internal conversion coefficient 1.145, γ branch 100 %.

**Your prediction (before the experiment):** Is the E2 transition from the 2⁺ level of a deformed nucleus faster or slower than the time worked out for the transition of one nucleon?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Switch the case to Fe-57 (14.4 keV, M1). Is this transition faster or slower than the estimate? What percentage of the decays give a photon?

**Going deeper (level 2, master's):** Write the dependence of the Weisskopf estimate on A and E for E2 and M1 (λ(E2) ∝ A^(4/3)·E⁵, λ(M1) ∝ E³) and test it against the formulas of Krane's chapter 10. Explain why the partial γ half-life follows from the level half-life as T½(γ) = T½·(1 + α)/branch. Systematic error: by what factor does R = 1.4 A^(1/3) fm instead of 1.2 A^(1/3) fm change the E2 estimate? How does an unknown mixing ratio δ of a mixed M1 + E2 transition affect B?

**Research (level 3, doctorate):** Take the energy, half-life and internal conversion coefficient of the first 2⁺ levels of the even-even nuclei of a region from ENSDF (nndc.bnl.gov); work out B(E2) in Weisskopf units with the program and compare with the compilation of Pritychenko et al. (At. Data Nucl. Data Tables 107, 1, 2016). Plot B(E2) against the neutron number and show that it is small at closed shells and large in the deformed region.

#### 10. Gamma spectrum: NaI or HPGe?

**Goal:** Measure the 662 keV line of Cs-137 with a NaI(Tl) and an HPGe detector; compare the peak, the Compton edge, the resolution and the full-energy efficiency.

**Settings:** Kind: gamma spectrum; source Cs-137, detector NaI(Tl) 3″×3″, distance 10 cm, activity 37 kBq, live time 600 s, logarithmic axis; seed 2026.

**Your prediction (before the experiment):** Is the 662 keV peak narrower in NaI or in HPGe, and by how many times? Which one counts more of the photons at their full energy?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Switch the detector to HPGe and start again. How do the width of the peak and the full-energy efficiency change? Which one would you choose for which job?

**Going deeper (level 2, master's):** Derive the Compton edge and the backscatter energy from the Compton formula; show where the single and double escape peaks of 1332 keV lie. Write the HPGe resolution as FWHM² = W_e² + 2.355²·F·ε·E + (cE)²; with F = 0.1 and ε = 2.96 eV work out how large the statistical part is at 122 and 1332 keV. Systematic error: put Co-60 at 1, 5 and 25 cm and compare the 1332 keV efficiency and the 2505 keV sum peak; show that the area of the sum peak is about A·t·ε₁·ε₂ and that at close distance it takes counts out of the peaks (summing correction).

**Research (level 3, doctorate):** Load a NaI or HPGe spectrum you measured (or a published one) into the Own gamma spectrum kind; calibrate the energy with the lines of Cs-137 and Co-60, fit the peaks, plot FWHM against energy and work out the full-energy efficiency curve. Work out the relative efficiency of the HPGe for 1332 keV at 25 cm with the definition of IEEE Std 325-1996 and compare it with the manufacturer's value; discuss the difference from the program's bare-crystal model (dead layer, can, core hole). Sources: G.F. Knoll, Radiation Detection and Measurement, 4th edition (2010); G. Gilmore, Practical Gamma-ray Spectrometry, 2nd edition (2008).

#### 11. Electron scattering: the size of the carbon nucleus

**Goal:** See how the cross section of 420 MeV electrons scattered by carbon nuclei falls with angle, and where the size of the nucleus puts the diffraction minimum.

**Settings:** Kind: Mott scattering and form factor; target C-12, 420 MeV, charge distribution automatic (harmonic oscillator), angles 20°–120°.

**Your prediction (before the experiment):** When 420 MeV electrons scatter off carbon, does the cross section only fall smoothly with angle, or does it dip somewhere? What happens for a larger nucleus?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the target to Ca-40, then to Pb-208 (same energy). To which angle does the minimum move, and why?

**Going deeper (level 2, master's):** Derive that in the first Born approximation the form factor is the Fourier transform of the charge density; work out F(q) = 3(sin x − x cos x)/x³ (x = qR) for a uniform sphere and show that F ≈ 1 − q²⟨r²⟩/6 at small q. Compare the first zero for C-12 in the program's three distributions (sphere, Fermi, oscillator); explain with the surface thickness why they fall at different places for the same rms radius. Systematic error: change the rms radius by ±0.0022 fm (its measured uncertainty) and find how much the angle of the minimum moves.

**Research (level 3, doctorate):** Read Hofstadter's electron scattering measurements (R. Hofstadter, Rev. Mod. Phys. 28, 214 (1956)); compare the cross section of carbon at 420 MeV with the program's on one graph, work out the rms radius from the position of the minimum and compare it with the value of Angeli and Marinova (At. Data Nucl. Data Tables 99, 69 (2013)). For Pb-208 compare the Fermi parameters of de Vries et al. (At. Data Nucl. Data Tables 36, 495 (1987)) with the program's c and a; discuss why the Born approximation is not enough for a heavy nucleus (Coulomb distortion).

#### 12. Neutrino oscillation: the mass ordering at DUNE

**Goal:** Find how many of the muon neutrinos show up as electron neutrinos in a detector 1300 km away; see how matter and the mass ordering change that probability.

**Settings:** Kind: three flavours (NuFIT 6.0); set-up DUNE, initial flavour muon, neutrino, normal ordering, δ = 177°, 1300 km, 2.5 GeV, density 2.848 g/cm³, resolution 0.

**Your prediction (before the experiment):** At 1300 km, what share of the muon neutrinos shows up as electron neutrinos: 1 %, 10 % or 50 %? Does the matter of the Earth change it?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Switch the mass ordering to inverted (δ becomes 285°) and start again. How do the neutrino and antineutrino probabilities change? Why can DUNE measure the ordering?

**Going deeper (level 2, master's):** Derive P = sin²2θ·sin²(1.267·Δm²·L/E) for two flavours from the Schrödinger equation; show that the first maximum is at 1.267·Δm²·L/E = π/2. Write the potential of the electron neutrino in matter as V = √2·G_F·N_e, work out the resonance energy for 2.848 g/cm³ and compare it with the program. Set δ to −90°, 0°, 90° and 180° and put the ν and anti-ν probabilities at 2.5 GeV in a table; discuss at which energies the effects of the ordering and of the CP phase get mixed up. Systematic error: change the density by ±5 % and find how much P(νμ→νe) moves.

**Research (level 3, doctorate):** Read the νe appearance spectrum in DUNE's Technical Design Report (DUNE Collaboration, arXiv:2002.03005); plot the program's P(νμ→νe) for the same ordering and δ and compare the position and height of the maximum. Discuss the difference (beam spectrum, cross section, density profile). With the 1σ ranges of NuFIT 6.0 (JHEP 12 (2024) 216, table 1) vary sin²θ₂₃ and δ and estimate the uncertainty of the probability at 2.5 GeV; compare the results with the published measurements of T2K and NOvA.

#### 13. Detector design: the momentum resolution of TURNA

**Goal:** Work out the momentum resolution of the TURNA tracker from the hit errors and from multiple scattering; see how the magnetic field changes it.

**Settings:** Kind: tracker; B = 2 T, point resolution pixel 10 µm, strip 25 µm, 1 % X₀ per layer, 6 strip layers, outer radius 1 m, η = 0.

**Your prediction (before the experiment):** If you halve the magnetic field, what happens to the momentum resolution of a 100 GeV/c track: does it stay, double or grow four times?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the field to 1 T. What is the resolution at 100 GeV/c? Then go back to 2 T and make the outer radius 1.5 m: which gains more?

**Going deeper (level 2, master's):** Derive the curvature error of a parabola fitted to N equally spaced points by least squares and obtain Gluckstern's formula (σκ = σ/L²·√(720(N−1)³/((N−2)N(N+1)(N+2)))); compare with the program's result for 10 points. Show from θ₀ ∝ 1/p why the multiple scattering term does not depend on the momentum. Vary the material per layer between 0.5 % and 2 % and check that b grows as √x. Systematic error: by how much does applying the logarithm of the θ₀ formula to each layer separately change b?

**Research (level 3, doctorate):** Read the momentum and impact parameter resolutions in the detector papers of CMS and ATLAS (CMS Collaboration, JINST 3 (2008) S08004; ATLAS Collaboration, JINST 3 (2008) S08003); rebuild TURNA with their field, radius and material and compare. Discuss which of the differences (end caps, service material, field, point resolution) causes what. In the calorimeter experiment compare the leakage of the hadron shower model with the ATLAS Tile measurement (arXiv:1604.01415).

#### 14. Linac: cavity phase and energy gain

**Goal:** Work out the energy out of a superconducting linac from the number of cavities, the field and the phase; see why slow electrons gain most at another phase.

**Settings:** Experiment: RF cavities; in 30 MeV, 4 cavities, 10 MV/m, phase 0, σt 2 ps, σE 10 keV, 1000 macroparticles (TARLA's 4 cavities and field).

**Your prediction (before the experiment):** Does the electron gain the same energy in every cavity? Does a slow 250 keV electron gain most at the same phase as one at the speed of light?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the phase to −30°: what is the gain? Then go back to phase 0 and set the energy in to 0.25 MeV (TARLA's electron gun). At how many degrees is the gain largest in the first cavity?

**Going deeper (level 2, master's):** Derive the gain: for an electron with β = 1, ∫E₀ sin(kz) sin(kz + φ) dz = E_acc·L·cos φ, k = π/d, z measured from the iris. With ⟨cos(φ + ωt)⟩ = cos φ·e^(−σφ²/2) for a Gaussian bunch find how the energy spread depends on φ, and compare with the program's spread in the Measurement table while changing the phase from −40° to +20°. Then change the energy in between 0.25 and 30 MeV and plot the crest shift of the first cavity against β. Systematic error: the number of macroparticles; estimate the statistical error of the spread with σ/√(2N).

**Research (level 3, doctorate):** Enter the values of a published superconducting linac (TARLA: 4 TESLA cavities, at most 10 MV/m, 250 keV gun, 15–40 MeV; A. Aksoy et al., IPAC2019, TUPMP048, and tarla-fel.org) and compare the highest energy out with the published 40 MeV; discuss the difference with the cavities really running at different fields and with the bunchers. In research mode sweep the phase, and compare the phase and value of the smallest energy spread with the published rms limit of 100 keV; name your sources.

### Optics and Laser Laboratory

#### 1. Resonator: at which lengths is it stable?

**Goal:** Find the stability condition of a resonator with two spherical mirrors (0 < g1·g2 < 1) by changing its length.

**Settings:** Beam: resonator; wavelength 1064 nm, length 300 mm, R1 = 500 mm, R2 = 400 mm, mode TEM00.

**Your prediction (before the experiment):** As the distance between the mirrors grows, does the resonator stay stable? If there are unstable ranges, where could they be?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Increase the length from 300 mm to 1000 mm. In which ranges is the resonator stable?

**Going deeper (level 2, master's):** Write the ABCD matrix of one round trip and derive the stability condition 0 ≤ g₁g₂ ≤ 1. Work out the waist from w₀² = (λL/π)·√(g₁g₂(1 − g₁g₂))/|g₁ + g₂ − 2g₁g₂| and compare with the program's value. Systematic error: by how many mm does a manufacturing tolerance of 1 % in the radii of curvature of the mirrors move the stability limits?

**Research (level 3, doctorate):** Take the mirror radii, resonator length, output beam diameter and divergence from a laser's data sheet; set the resonator up in the program, work out the waist and the divergence (θ = λ/(πw₀)), compare with the data sheet and discuss the departure from M² ≈ 1. Source: Kogelnik and Li, Appl. Opt. 5, 1550 (1966).

#### 2. Pockels cell: the half-wave voltage of KD*P

**Goal:** Find the voltage (V_pi) at which an electro-optic crystal switches light on and off.

**Settings:** Polarisation: Pockels; wavelength 632.8 nm, crystal KD*P, voltage 1000 V, analyser 90° (crossed).

**Your prediction (before the experiment):** As voltage is put on the crystal, how does the light through the crossed analyser change? Is the half-wave voltage volts or kilovolts?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the voltage to V_pi: what happens to the transmitted light? Then set the wavelength to 1064 nm: what is V_pi in kV?

**Going deeper (level 2, master's):** Derive the retardance of a longitudinal Pockels cell from the index ellipsoid: Γ = 2π·n_o³·r₆₃·V/λ, hence V_π = λ/(2n_o³r₆₃). Show that the transmission through a crossed analyser is sin²(Γ/2); write the transmitted light at five voltages between 0 and V_π into the Measurement table and fit a line through the origin against x = sin²(πV/2V_π). Systematic error: how do the temperature dependence of r₆₃ and the wavelength dependence of the index affect V_π?

**Research (level 3, doctorate):** With published constants of KD*P (n_o and r₆₃; for example the Handbook of Optics or a manufacturer's data sheet) work out V_π by hand at 532 nm and 1064 nm and compare with the program and with the V_π of the data sheet. Discuss the source of the difference, keeping in mind that the degree of deuteration changes r₆₃.

#### 3. Airy disc: the first dark ring

**Goal:** Measure the radius of the first dark ring in the diffraction pattern of a circular opening (1.22 λ z / D).

**Settings:** Diffraction: round hole; wavelength 632.8 nm, diameter 1 mm, far field, distance 1 m.

**Your prediction (before the experiment):** What does the far image of a round opening look like? When the opening gets smaller, do the rings grow or shrink?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the diameter to 0.5 mm. What happens to the ring? What does this say about the resolving power of a telescope?

**Going deeper (level 2, master's):** Derive the Fraunhofer diffraction of a circular opening, show that the intensity is [2J₁(x)/x]² and that the first zero lies at x = 3.8317, that is at sin θ = 1.22·λ/D. Read the radius of the dark ring for five diameters and fit a line through the origin against 1/D in the Measurement table; compare the slope with 1.22·λ·z. Systematic error: set the screen “at a distance” and change z between 0.2 and 5 m; show that the pattern comes close to the Airy pattern of the lens focus as the Fresnel number N_F = a²/(λz) (a the radius) falls below 1. For 1 mm diameter at 1 m, N_F ≈ 0.4: how far must you go for the far field without a lens?

**Research (level 3, doctorate):** Enter the intensity profile of an Airy pattern you recorded with a pinhole of known diameter and a laser (or a published one) into the Measurement table as position and intensity; work the diameter back from the first minimum and compare it with the known value. Work out the Rayleigh limit of the Hubble Space Telescope (D = 2.4 m) at 500 nm and compare it with the published value of about 0.05″.

#### 4. Anti-reflection coating: why does it not reach zero?

**Goal:** See how far a quarter-wave MgF2 coating lowers the reflection of a glass surface.

**Settings:** Thin film: antireflection; layer MgF2 q, front air, substrate BK7, design wavelength 550 nm, 440-800 nm, 0°.

**Your prediction (before the experiment):** Does a quarter-wave MgF2 coating bring the reflection of the glass down to zero? At which wavelengths does it work best?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Why is the reflection not zero? A layer of which index would give zero?

**Going deeper (level 2, master's):** Derive the reflectance of a single-layer coating with the characteristic matrix method: at quarter-wave thickness R = ((n₀n_s − n₁²)/(n₀n_s + n₁²))². Work out R by hand with the indices of MgF2 and BK7 at 550 nm and compare with the program's value. Systematic error: to which wavelength do a 2 % error in the layer thickness and an angle of incidence of 30° move the lowest reflectance?

**Research (level 3, doctorate):** Enter a manufacturer's published curve of a single-layer MgF2 coating (wavelength and R) into the Measurement table, or add your own n, k file to the Catalogue; compare with the program's curve and find the real thickness and index of the coating (pores may lower it). Source: H.A. Macleod, Thin-Film Optical Filters, 5th edition (2018).

#### 5. Laser threshold: when does it start to shine?

**Goal:** See how the laser starts once the pump passes threshold, and how the output mirror changes threshold and efficiency.

**Settings:** Laser: switching on; medium Nd:YAG, crystal 10 mm, cavity 150 mm, spot 200 µm, output mirror 5 %, other loss 2 %, pump 0.3 W.

**Your prediction (before the experiment):** As the pump power grows, how does the output change: does it start at once or after a threshold? What kind of line is the graph?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the output mirror to 10 %. How do threshold and slope change? Why?

**Going deeper (level 2, master's):** Derive from the rate equations of a four-level laser that the threshold pump power goes as P_th ∝ (−ln(1 − T) + L) and the slope efficiency as −ln(1 − T)/(−ln(1 − T) + L) (T the transmission of the output mirror, L the round-trip internal loss). Change the output mirror to five values between 1 % and 20 %, write the threshold into the Measurement table, fit a line against x = −ln(1 − T), find L from the ratio of intercept to slope and compare it with the 2 % you entered (Findlay–Clay method). Systematic error: how does pump light that the crystal does not absorb change the threshold?

**Research (level 3, doctorate):** Enter the thresholds of a published diode-pumped Nd:YAG laser measured with different output mirrors into the Measurement table; fit a line against −ln(1 − T), find the internal loss L with its error and compare it with the paper's value (Findlay and Clay, Phys. Lett. 20, 277, 1966). Discuss why the program's slope efficiency differs from the measured one (mode overlap, quantum efficiency, thermal lensing).

#### 6. Second harmonic: the phase-matching angle of BBO

**Goal:** Find the angle at which BBO is cut to make 532 nm from 1064 nm, and how sensitive it is to that angle.

**Settings:** Second harmonic: BBO; wavelength 1064 nm, type I, length 5 mm, intensity 100 MW/cm², tilt 0.

**Your prediction (before the experiment):** When the crystal is tilted a little from the phase-matching angle, how much does the second harmonic drop: a little, or nearly all of it?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the tilt to 0.5 mrad, then to 1 mrad. What happens to the conversion?

**Going deeper (level 2, master's):** Derive the type I phase-matching condition from n_e(2ω, θ) = n_o(ω) and work out θ with the Sellmeier equations. Write how Δk changes with the angle and show that the conversion falls as sinc²(ΔkL/2); read the tilt at five values between 0 and 1.5 mrad, compare with this curve and test with 2.5 mm and 10 mm crystals that the acceptance scales as 1/L. Systematic error: by how many degrees do different Sellmeier coefficients (Kato, IEEE J. Quantum Electron. 22, 1013, 1986; Eimerl et al., J. Appl. Phys. 62, 1968, 1987) change the angle?

**Research (level 3, doctorate):** Enter the conversion efficiency against intensity of a published BBO second-harmonic measurement (or your own) into the Measurement table; test that at low intensity the exponent of the power law is close to 1, extract d_eff and compare it with the published value (about 2 pm/V for type I at 1064 nm; Nikogosyan, Nonlinear Optical Crystals, 2005).

#### 7. Fibre: why is the zero dispersion not the data sheet's?

**Goal:** Find the wavelength at which the dispersion of an SMF-28-like fibre is zero, and discuss where the model departs from the real fibre.

**Settings:** Photonics: fibre; wavelength 1550 nm, core diameter 8.2 µm, Δ = 0.36 %.

**Your prediction (before the experiment):** Near which wavelength does the dispersion of a single-mode fibre cross zero: 850 nm, 1310 nm or 1550 nm?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Why does the model fall 7-27 nm short? Which assumptions move the zero?

**Going deeper (level 2, master's):** Derive the single-mode condition V < 2.405 for a step-index fibre with V = (2πa/λ)·NA and work out the cut-off wavelength. Write the total dispersion as the sum of the material dispersion (silica, Malitson, J. Opt. Soc. Am. 55, 1205, 1965) and the waveguide dispersion; change the core diameter between 7 and 10 µm and study in the Measurement table how the zero-dispersion wavelength moves. Systematic error: by about how many nm can taking Δ independent of wavelength move the zero?

**Research (level 3, doctorate):** Generate points from the dispersion formula of the Corning SMF-28 data sheet (D(λ) = (S₀/4)·(λ − λ₀⁴/λ³)), enter them into the Measurement table and compare with the program's dispersion at the same wavelengths; try to explain the difference with the material dispersion of the Ge-doped core (Fleming, Appl. Opt. 23, 4486, 1984).

### Statistical Physics and Thermodynamics Laboratory

#### 1. Phase transition: where does the magnetisation go?

**Goal:** See the spontaneous magnetisation of the Ising model on a square lattice and how it goes away at the critical temperature.

**Settings:** Ising model: lattice at one temperature; L = 48, T = 2, H = 0, Metropolis, 1000 sweeps, seed 1.

**Your prediction (before the experiment):** When the temperature goes from 2 to 2.6, what happens to the magnetisation: does it drop a little, or suddenly? How does the picture of the lattice change?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the temperature to 2.6 and start, then set it to 2.27. How do ⟨|m|⟩, the picture and the heat capacity c change?

**Going deeper (level 2, master's):** Derive T_c^MF = 4 from the mean-field equation m = tanh(4m/T) and compare with Onsager's 2.269; discuss fluctuations as the reason for the difference. With the temperature scan, read where c peaks for L = 8, 16 and 32 and plot it against 1/L in the Measurement table. Systematic error: are the sweeps thrown away for equilibrium (a fifth of the measured ones) enough near T_c? Study the series in the e and |m| per sweep graph and show how dropping its first part changes ⟨|m|⟩.

**Research (level 3, doctorate):** Run the temperature scan for L = 8, 16, 32 and 64 and save the data. Find T_c from the temperature where the curves of the Binder cumulant U₄ cross, and β/ν from how ⟨|m|⟩ at T_c depends on L (m ∝ L^(−β/ν)), with their errors. Compare with Onsager's T_c and β/ν = 1/8. Source: K. Binder, Z. Phys. B 43, 119 (1981); for the crossing value U₄* ≈ 0.611 G. Kamieniarz, H.W.J. Blöte, J. Phys. A 26, 201 (1993).

#### 2. Is the Monte Carlo right? Every state of the 4×4 lattice

**Goal:** Compare Monte Carlo averages, within their errors, with the exact values of a small lattice whose states are all counted.

**Settings:** Ising model: 4×4 lattice: every state; T = 2.27, 20000 sweeps, seed 1.

**Your prediction (before the experiment):** How far will the Monte Carlo result be from the exact count? When the number of sweeps is ten times smaller, by how much does the error grow?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the number of sweeps to 2000. What happens to the error bars? Why does the 4×4 lattice give 0.84 when the infinite lattice has m = 0 at 2.27?

**Going deeper (level 2, master's):** Write the partition function Z = Σ exp(−E/T) and derive ⟨E⟩ = −∂ln Z/∂β and c = β²(⟨E²⟩ − ⟨E⟩²)/N. Count the 16 states of the 2×2 lattice by hand and write ⟨e⟩ in closed form. Derive the Metropolis acceptance min(1, e^(−ΔE/T)) from detailed balance. Systematic error: with the autocorrelation time τ from the info box, work out the error of ⟨e⟩ by hand as √(2τ·var(e)/n) and compare it with σ/√n, which ignores τ; explain why correlated samples can make the error look smaller than it is.

**Research (level 3, doctorate):** Write Ferdinand and Fisher's exact result for the partition function of a finite square lattice (A.E. Ferdinand, M.E. Fisher, Phys. Rev. 185, 832, 1969) for 4×4 and 8×8, and compare with the program's count of every state and with the Monte Carlo. Study how the position and height of the heat capacity peak change with L (peak ∝ ln L).

#### 3. Where does diffusion come from? How walkers spread

**Goal:** Find the law ⟨r²⟩ = 2dDt and the Gaussian shape of the spread from independent random steps, by Monte Carlo.

**Settings:** Random walk and diffusion: walkers; d = 2, unit step on a lattice, n = 1000, 2000 walkers, seed 1.

**Your prediction (before the experiment):** When the number of steps is four times larger, how much further do the walkers get from the start on average: four times, or twice?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the number of steps to 4000. How do ⟨r²⟩, the width of the distribution and D change? Then set the dimension to 3: what happens to D?

**Going deeper (level 2, master's):** With the central limit theorem derive that after n steps one coordinate is Gaussian with variance n/d. On the 1D lattice work out ⟨x⁴⟩ = 3n² − 2n from the independence of the steps, find ⟨x⁴⟩/⟨x²⟩² = 3 − 2/n and compare with the exact curve in the graph. From Einstein's relation ⟨r²⟩ = 2dDt write D with the step length a and the step time τ (D = a²/(2dτ)). Systematic error: the values of ⟨r²⟩ at different times come from the same walkers and are correlated; explain why D is taken from the last time instead of a straight line fitted to the whole curve, and how such a fit can give too small an error.

**Research (level 3, doctorate):** In research mode sweep the number of steps from 100 to 10 000 with the dimension as a series (d = 1, 2, 3) and give the diffusion exponent (exactly 1) from the slope of log ⟨r²⟩ against log n, and D, with their errors. Compare with your own data (for example ⟨r²⟩ from a particle-tracking experiment or an MD trajectory); discuss departures from normal diffusion (subdiffusion, exponent < 1). Sources: A. Einstein, Ann. Phys. 17, 549 (1905); J. Perrin, Ann. Chim. Phys. 18, 5 (1909) (Avogadro's number from Brownian motion).

#### 4. Does the drunkard get home? Pólya's theorem

**Goal:** See how the probability that a walker comes back to its start depends on the dimension, with Monte Carlo and the exact result.

**Settings:** Random walk and diffusion: return to the origin; d = 3, n = 1000, 20000 walkers, seed 1.

**Your prediction (before the experiment):** Does a walker that starts on a 3D lattice come back to its start sooner or later? In 1D and 2D?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the dimension to 2, then 1, and start. How many walkers come back within 1000 steps? Where is the 2D curve at 100 000 steps in the right-hand graph?

**Going deeper (level 2, master's):** Derive u_2m = C(2m, m)/4^m (1D) by counting and find u_2m ≈ 1/√(πm) with Stirling; since Σu = ∞ the return is certain. From the renewal equation u_n = Σ f_k u_(n−k) derive the probability of return F = 1 − 1/Σu. In 2D estimate 1 − F(n) ≈ π/ln n from u_2m ≈ 1/(πm) and compare with the right-hand graph. Systematic error: the Monte Carlo fraction has the error √(F(1−F)/N); with 20 000 walkers in 3D, can you tell 0.331 from the infinite-step value 0.3405?

**Research (level 3, doctorate):** In research mode sweep the number of steps in 3D and compare the Monte Carlo fractions of returns with the exact values of the renewal equation in units of σ; at large n fit F(∞) − F(n) ∝ n^(−1/2) to estimate F(∞) and compare it with Watson's 0.340537. Sources: G. Pólya, Math. Ann. 84, 149 (1921); G.N. Watson, Q. J. Math. 10, 266 (1939); B.D. Hughes, Random Walks and Random Environments, vol. 1 (1995).

#### 5. Why do the electrons in a metal not warm up? The Fermi gas

**Goal:** Work out the chemical potential, energy and heat capacity of the ideal Fermi gas with exact integrals and compare them with the Sommerfeld expansion.

**Settings:** Quantum distributions: ideal quantum gas; Fermi–Dirac, T = 0.1 T_F.

**Your prediction (before the experiment):** At a temperature of 0.1 T_F, is the heat capacity of the Fermi gas larger or smaller than the classical value 3/2? Why?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the temperature to 1, then 3. What happens to the occupation curve, μ and C? If T_F ≈ 50 000 K in a metal, what is room temperature in units of T_F?

**Going deeper (level 2, master's):** With the density of states g(ε) ∝ √ε write N = ∫g f dε and E = ∫ε g f dε and derive E/N = 3E_F/5 and P = 2nE_F/5 at T = 0. With the Sommerfeld expansion find μ = E_F[1 − (π²/12)(T/T_F)²] and C = (π²/2)Nk T/T_F; compare them with the program's μ and C curves between 0.05 and 0.3 T_F and show where the expansion fails. Systematic error: the gas is taken spinless; how does T_F change with g = 2?

**Research (level 3, doctorate):** In research mode sweep the temperature from 0.02 to 0.4 T_F and estimate π²/2, with its error, by fitting the low-temperature slope of C/(Nk T/T_F). Compare the measured electronic heat capacity coefficient γ of a metal (C = γT) with the free-electron value and give the effective mass ratio m*/m = γ_measured/γ_free. Sources: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 2 and table 2.3; C. Kittel, Introduction to Solid State Physics, 8th ed. (2005), table 6.3.

#### 6. Bose–Einstein condensation: how infinite are a thousand atoms?

**Goal:** Compare the condensed fraction of N bosons in a harmonic trap from the exact canonical calculation, the grand canonical sum and the thermodynamic limit.

**Settings:** Quantum distributions: Bose condensation in a trap; N = 1000, T = 0.5 T_c.

**Your prediction (before the experiment):** In a trap with 1000 atoms, is the condensed fraction larger or smaller than the formula 1 − (T/T_c)³ of the infinite system?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the number of atoms to 100, then raise it to 4000. How does the canonical curve approach the limit? Why do the canonical and grand canonical values part at T = 0.9?

**Going deeper (level 2, master's):** Count the degeneracy of the levels in a harmonic trap as (n+1)(n+2)/2 and derive T_c from N = ζ(3)(kT/ħω)³; find the formula 1 − t³. Expanding the correction from the zero-point energy, derive N₀/N ≈ 1 − t³ − (3ζ(2)/(2ζ(3)^(2/3))) t² N^(−1/3) and show that the coefficient is 2.18. Systematic error: below T_c the grand canonical sum gives fluctuations of N₀ of the order of ⟨N₀⟩; compare with the canonical calculation.

**Research (level 3, doctorate):** In research mode sweep the temperature for N = 125, 1000 and 8000 and plot 1 − t³ − N₀/N against N; fit the exponent (−1/3) and the coefficient with their errors and compare with 2.18 t². Compare the condensed fractions and the shift of T_c measured by Ensher et al. with the ideal-gas prediction. Sources: S. Grossmann, M. Holthaus, Phys. Lett. A 208, 188 (1995); W. Ketterle, N.J. van Druten, Phys. Rev. A 54, 656 (1996); J.R. Ensher et al., Phys. Rev. Lett. 77, 4984 (1996).

#### 7. Why is the Sun white? Planck's law

**Goal:** Work out the peak of the black-body spectrum (Wien) and the total exitance (Stefan–Boltzmann) from Planck's law.

**Settings:** Quantum distributions: black-body radiation; T = 5772 K (the Sun's surface).

**Your prediction (before the experiment):** In which colour does the Sun's spectrum peak? How many times weaker does a lamp at 3000 K radiate?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the temperature to 3000 K (an incandescent lamp). What happens to the peak and the colour? By how much does the total exitance fall?

**Going deeper (level 2, master's):** Turn Planck's law from B_λ into B_ν with dλ = −c dν/ν² and show that the two peaks are not in the same place. From the peak condition derive x = 5(1 − e^(−x)) and solve it with Lambert W (x = 4.965). Work out the total exitance with ∫x³/(eˣ−1) dx = π⁴/15 and find σ = 2π⁵k⁴/(15h³c²). Systematic error: discuss the limits of treating the Sun's spectrum as a black body.

**Research (level 3, doctorate):** In research mode sweep the temperature from 300 to 30 000 K and give the Stefan–Boltzmann exponent (4) and σ with their errors from the slope of log M against log T. Fit a spectrum you measured or a published one (for example the cosmic microwave background from COBE/FIRAS) with the Planck curve, find its temperature and compare it with 2.72548 ± 0.00057 K. Sources: M. Planck, Ann. Phys. 4, 553 (1901); D.J. Fixsen, Astrophys. J. 707, 916 (2009); CODATA 2018.

#### 8. Why do solids hold so little heat when cold? Debye's T³ law

**Goal:** Work out the heat capacity of copper with the Debye and Einstein models and see the T³ law and the share of the electrons at low temperature.

**Settings:** Heat capacity: solid; copper, θ_D = 343 K, γ = 0.695 mJ mol⁻¹ K⁻², T = 20 K.

**Your prediction (before the experiment):** At 20 K, what fraction of the Dulong–Petit value 3R is the heat capacity of copper: half, a tenth, or less?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Raise the temperature to 300 K, then lower it to 2 K. How close does C come to 3R? At 2 K, do the lattice or the electrons dominate?

**Going deeper (level 2, master's):** In the Debye model take the density of states g(ω) ∝ ω² up to ω_D and derive C = 9Nk (T/θ_D)³ ∫ x⁴eˣ/(eˣ−1)² dx; for T ≪ θ_D find the T³ law with ∫₀^∞ = 4π⁴/15, for T ≫ θ_D C → 3Nk[1 − (θ_D/T)²/20]. Explain why C of the Einstein model falls exponentially at low T. Systematic error: show how the choice θ_E = √(3/5) θ_D makes the two models agree at high T.

**Research (level 3, doctorate):** In research mode sweep the temperature from θ_D/200 to 2θ_D and give the exponent (3) from the slope of log C against log T at low T, and θ_D from β. Load a published heat-capacity data set of an element as a file (for example for copper from NIST or Kittel's sources), fit Debye + γT and compare θ_D with the tabulated value. Sources: P. Debye, Ann. Phys. 39, 789 (1912); C. Kittel, Introduction to Solid State Physics (2005), ch. 5 and 6.

#### 9. θ_D and γ from a measurement: fitting and systematic error

**Goal:** Find the Debye temperature and the electronic coefficient with their errors from a heat-capacity measurement, and see how the fitting range changes the result.

**Settings:** Heat capacity: fit to a measurement; no file (the program's example data, seed 1), 1 atom, metal, low-T limit 12 K.

**Your prediction (before the experiment):** If you add higher temperatures to the low-T fit, does the error of θ_D shrink? Does the result come closer to the true value?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the low-T limit to 40 K. What happens to γ, θ_D and χ²/dof? Why?

**Going deeper (level 2, master's):** Write the weighted least-squares solution of the line C/T = γ + βT² and its covariance; derive the error of θ_D as σ_θ = θ σ_β/(3β). Sweep the low-T limit from 8 to 40 K and plot θ_D and χ²/dof; choose the range where statistical and systematic errors balance. Discuss why the errors are not widened when χ²/dof < 1.

**Research (level 3, doctorate):** Load your own or a published low-temperature heat-capacity data set (T, C, error) as a file; in research mode sweep the low-T limit and give how γ and θ_D depend on the range, with their errors, and justify the best range. For a metal compare the result with the free-electron γ and compute the effective mass ratio. Source: N.W. Ashcroft, N.D. Mermin, Solid State Physics (1976), ch. 2 and 23.

#### 10. Two levels: the Schottky peak

**Goal:** See why the heat capacity of a two-level system has a peak and where the entropy goes.

**Settings:** Heat capacity: two levels; Δ/k = 10 K, g₀ = g₁ = 1, T = 4 K.

**Your prediction (before the experiment):** As you warm a two-level system, does its heat capacity keep growing, or does it peak and fall?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the degeneracy of the upper level to g₁ = 2. Where does the peak move, what happens to its height, where does the entropy go?

**Going deeper (level 2, master's):** Derive E, C and S from Z = g₀ + g₁e^(−Δ/kT); for g₀ = g₁ show that the peak follows from x tanh(x/2) = 2 with x = Δ/kT and find x ≈ 2.40. Show that ∫ C/T dT = k ln(1 + g₁/g₀). Systematic error: how would you separate the Schottky part of a measurement from the lattice and electron parts?

**Research (level 3, doctorate):** In research mode sweep the temperature and find where the peak is and how high, for g₁ = 1, 2, 3, and compare with the analytic condition. Discuss the Schottky peak in the low-temperature heat capacity of a paramagnetic salt or a glass with published data. Sources: W. Schottky, Phys. Z. 23, 448 (1922); E.S.R. Gopal, Specific Heats at Low Temperatures (1966).

#### 11. Hard disks: pressure and the Maxwell distribution

**Goal:** See how the disks' own area makes the pressure depart from the ideal gas law, and how the speeds relax to the Maxwell distribution.

**Settings:** Ideal gas: hard-disk gas; N = 200, η = 0.2, 100 collisions per disk, speeds equal at the start.

**Your prediction (before the experiment):** When the disks cover a fifth of the area, is the pressure larger or smaller than the ideal gas law gives? By how much?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set η = 0.4. How much does Z grow? Is it closer to Henderson or to the virial series?

**Going deeper (level 2, master's):** Solve the condition for two disks to touch (|r + vt| = σ) and derive the collision time; show that in an elastic collision only the velocity component along the line of centres changes. Write PA = NkT + (1/2t) Σ σ|Δp| from the virial theorem. Find the contact value g(σ) from the measured Z with Z − 1 = 2η g(σ) and compare with the Enskog collision rate. Systematic error: sweep N = 50, 100, 200, 400 and plot the effect of the walls and finite N on Z against 1/N.

**Research (level 3, doctorate):** In research mode sweep η from 0.05 to 0.5 and find Z with its error at each point from a few seeds; compare with Henderson and the virial series and give how the difference grows with η. Discuss the liquid–solid transition near η ≈ 0.7 with a published simulation. Sources: B.J. Alder, T.E. Wainwright, Phys. Rev. 127, 359 (1962); D. Henderson, Mol. Phys. 30, 971 (1975); E.P. Bernard, W. Krauth, Phys. Rev. Lett. 107, 155704 (2011).

#### 12. Otto cycle: efficiency and compression ratio

**Goal:** See that the efficiency of the ideal cycle of a petrol engine depends only on the compression ratio and stays below the Carnot limit.

**Settings:** Ideal gas: heat-engine cycle; Otto, diatomic gas, T = 300 and 1500 K, volume ratio 8.

**Your prediction (before the experiment):** How much of the Carnot efficiency between 300 and 1500 K does an Otto cycle with a compression ratio of 8 reach?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set the volume ratio to 10; then make the gas monatomic. How does the efficiency change? Does changing the hot T change it?

**Going deeper (level 2, master's):** Derive TV^(γ−1) = constant for an adiabatic process from the first law; derive the Otto efficiency 1 − r^(1−γ) and the Diesel efficiency with the cut-off ratio r_c. At the same compression ratio which is more efficient, and why? Show that the area of the cycle in the T–S diagram equals the net work. Estimate the error of the numerical integral by changing the number of points.

**Research (level 3, doctorate):** In research mode sweep the volume ratio from 4 to 20 and compare the Otto and Diesel efficiencies at the same temperatures; compare a real engine's published efficiency (brake thermal efficiency) with the ideal cycle and list the reasons for the difference. Source: J.B. Heywood, Internal Combustion Engine Fundamentals, 2nd ed. (2018), ch. 5.

### Quantum Physics Laboratory

#### 1. What changes when the well is finite?

**Goal:** Find the bound levels of a finite square well, compare them with the infinite well and see the wave function leak into the wall.

**Settings:** Bound states: finite square well; a = 1 nm, V₀ = 2 eV, m = 1 mₑ (electron).

**Your prediction (before the experiment):** Compared with an infinite well of the same width, is the ground level of the finite well higher or lower?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Halve the depth to V₀ = 1 eV. How many bound levels are left? How does the ground level change?

**Going deeper (level 2, master's):** Write ψ = cos(kx) inside the well and e^(−κ|x|) outside, and derive k·tan(ka/2) = κ for the even states from the continuity of ψ and ψ′; with z = ka/2 bring it to z·tan z = √(z₀² − z²) and find the roots graphically. Systematic error: finite differences make an error that goes as h²; you cannot change the number of points, but in research mode sweep a and show that the difference between the numerical and the exact value stays near 10⁻⁹ in the info box. Compare the probability inside the well with the share outside.

**Research (level 3, doctorate):** In research mode sweep a from 3 to 15 nm for a GaAs/AlGaAs quantum well (m = 0.067 mₑ, V₀ = 0.3 eV) and get how E₀ depends on a. Compare with a published photoluminescence measurement (for example R. Dingle, W. Wiegmann, C.H. Henry, Phys. Rev. Lett. 33, 827 (1974)); discuss the contribution of the holes and the difference of the effective mass as systematic errors.

#### 2. Tunnel splitting in a double well

**Goal:** Measure the difference of the two lowest levels of a symmetric double well and find how long the particle takes to pass from one well to the other.

**Settings:** Bound states: double well V₀((x/b)² − 1)²; V₀ = 0.3 eV, b = 1 nm, m = 1 mₑ.

**Your prediction (before the experiment):** Does a particle that starts in one well get to the other? When the barrier is raised, does the crossing speed up or slow down?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Raise the barrier to V₀ = 0.5 eV. What happens to the splitting and the crossing time?

**Going deeper (level 2, master's):** In the two-well picture ψ± = (ψ_L ± ψ_R)/√2 derive ΔE = 2|⟨ψ_L|H|ψ_R⟩| and that Ψ(0) = ψ_L gives ⟨x⟩(t) = x₀cos(ΔEt/ħ). With WKB write ΔE ∝ exp(−∫κdx) and plot ln ΔE against ∫κdx for V₀ = 0.2, 0.3, 0.4, 0.5 eV. Systematic error: the difference between the closed form of ⟨x⟩(t) and Crank–Nicolson shrinks with Δt²; explain why the difference in the info box is about 10⁻⁴ nm.

**Research (level 3, doctorate):** Fit a published double-well potential for the bending coordinate of ammonia (for example J.D. Swalen, J.A. Ibers, J. Chem. Phys. 36, 1914 (1962)) here with suitable V₀, b and reduced mass; compare ΔE with the measured 0.796 cm⁻¹ (23.87 GHz). Discuss the systematic error of the shape of the potential and of the one-dimensional picture.

#### 3. Getting through a barrier: tunnelling

**Goal:** Work out the probability that an electron passes a barrier higher than its energy, and see how it depends on the thickness.

**Settings:** Tunnelling: rectangular barrier; V₀ = 1 eV, a = 0.5 nm, E = 0.5 eV, m = 1 mₑ.

**Your prediction (before the experiment):** When the barrier is twice as thick, does the transmission halve, or fall by much more?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Make the barrier twice as thick, a = 1 nm. By how much does T fall?

**Going deeper (level 2, master's):** Write ψ = Ae^(ikx) + Be^(−ikx) in each region, build the 2×2 transfer matrix from the continuity of ψ and ψ′ and derive T for the rectangular barrier; show that T = [1 + mV₀a²/(2ħ²)]⁻¹ in the limit E → V₀. Using that the probability current j = (ħ/m)Im(ψ*ψ′) is the same in every region, prove R + T = 1. Systematic error: read the error of the thick-barrier formula against a (the T against a graph).

**Research (level 3, doctorate):** In research mode sweep a, get κ from the slope of ln T, and find the effective barrier height by comparing with the current against distance curve of a scanning tunnelling microscope (for example G. Binnig, H. Rohrer et al., Phys. Rev. Lett. 49, 57 (1982)). Discuss the work function and the image force as systematic errors.

#### 4. A wave packet hits a barrier

**Goal:** Follow a Gaussian packet as it splits in two at a barrier, and compare the transmitted part with T(E).

**Settings:** Tunnelling: wave packet; E₀ = 0.5 eV, σ = 3 nm, V₀ = 0.6 eV, a = 0.5 nm, m = 1 mₑ.

**Your prediction (before the experiment):** Is the transmitted part of the packet larger or smaller than T(E₀) at its mean energy?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Why is the transmitted part not exactly T(E₀) = 0.4060? Make σ = 10 nm; what changes?

**Going deeper (level 2, master's):** Derive the momentum distribution of the Gaussian packet |φ(k)|² ∝ exp(−2σ²(k − k₀)²) and explain why the transmitted part should be ∫T(E(k))|φ(k)|²dk. Show from the eigenvalues of (1 + iHΔt/2ħ)⁻¹(1 − iHΔt/2ħ) that Crank–Nicolson is unitary (the norm is kept). Systematic error: the numerical T(E) changes with the grid step h; discuss where the difference in the info box (10⁻⁴) comes from.

**Research (level 3, doctorate):** In research mode sweep σ, measure how the transmitted part approaches T(E₀), and compare with the 1/σ² correction expected from the second derivative of T(E). Compare your result with the packet simulations of A. Goldberg, H.M. Schey, J.L. Schwartz, Am. J. Phys. 35, 177 (1967).

### Solid State Physics Laboratory

#### 1. Sound in a chain: the dispersion relation

**Goal:** Get the dispersion of a monatomic chain, find the speed of sound and the highest frequency.

**Settings:** Phonons: monatomic chain; K = 10 N/m, M = 40 u, a = 0.5 nm.

**Your prediction (before the experiment):** When the mass is doubled, what happens to the speed of sound in the chain: does it halve, or drop a little?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Double the mass to M = 80 u. What happens to the speed of sound and the highest frequency?

**Going deeper (level 2, master's):** Put u_n = A e^(i(kna − ωt)) into Mu″_n = K(u_(n+1) − 2u_n + u_(n−1)) and derive ω = 2√(K/M)|sin(ka/2)|; write the group velocity as dω/dk and show that it vanishes at k = π/a. Derive the density of states from g(ω) = (L/π)/|dω/dk| and compare with the numerical histogram in the graph. Systematic error: how does the bin width round off the divergence at ν_max?

**Research (level 3, doctorate):** In research mode sweep M and show that the highest frequency goes as M^(−1/2). Fit the chain model to a measured phonon dispersion of an element along [100] (for example copper: E.C. Svensson, B.N. Brockhouse, J.M. Rowe, Phys. Rev. 155, 619 (1967)), get K, and discuss why the fit fails near the zone edge.

#### 2. The optical branch and the gap of a diatomic chain

**Goal:** Find the two branches of a chain with two different masses and the frequency gap between them.

**Settings:** Phonons: diatomic chain; M₁ = 22.99 u (Na), M₂ = 35.45 u (Cl), K = 15 N/m, a = 0.564 nm.

**Your prediction (before the experiment):** When the two masses are equal, what happens to the frequency gap between the two branches?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set both masses to 30 u. What happens to the gap? Why?

**Going deeper (level 2, master's):** Set up the 2×2 equations of motion of the diatomic chain and derive the two roots of ω²; find the values at k = 0 and k = π/a by hand. Show that in the optical branch at k = 0 the amplitudes of the two atoms have the ratio −M₂/M₁. Settings: change M₂ from 25 to 80 u and plot the gap against M₂ in the Measurement table.

**Research (level 3, doctorate):** Fit K by comparing with the measured phonon dispersion of NaCl (for example G. Raunio, L. Almqvist, R. Stedman, Phys. Rev. 178, 1496 (1969)); discuss why this model cannot give the splitting of the optical branch into LO and TO, and relate it to the Lyddane–Sachs–Teller relation.

#### 3. Where do band gaps come from? Kronig–Penney

**Goal:** Find the allowed bands and the gaps in a periodic potential of square barriers, and compare with the nearly free electron estimate.

**Settings:** Electron bands: Kronig–Penney; a = 1 nm, b = 0.2 nm, V₀ = 2 eV, m = 1 mₑ.

**Your prediction (before the experiment):** When the barrier height is halved, does the first band gap halve too?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the barrier to V₀ = 1 eV. What happens to the first gap and the estimate?

**Going deeper (level 2, master's):** Derive the condition cos(ka) = f(E) with Bloch's theorem and transfer matrices. Show with perturbation theory that for a weak potential the gap at the zone edge is 2|V_G|, and work out V_G as the Fourier coefficient of the square barrier. Systematic error: how do the bands change with fewer plane waves (161 in the code)? Take the limit b → 0 with V₀b fixed: the Dirac comb.

**Research (level 3, doctorate):** In research mode sweep V₀ and get how the first gap depends on it; show the linear law (2|V_G|) for a weak potential and the approach to the tight-binding limit for a strong one. Compare the miniband widths with a semiconductor superlattice measurement (for example L. Esaki, R. Tsu, IBM J. Res. Dev. 14, 61 (1970)).

#### 4. The Dirac cone of graphene

**Goal:** See the two bands of graphene meet at the K point, and measure the Fermi velocity from the slope.

**Settings:** Electron bands: graphene; t = 2.8 eV, a_CC = 0.142 nm.

**Your prediction (before the experiment):** Do the two bands of graphene meet at a point, or does a gap stay between them?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set t to 3 eV. What happens to the Fermi velocity? Which is closer to the measured value of about 10⁶ m/s?

**Going deeper (level 2, master's):** Set up the 2×2 Hamiltonian of the honeycomb lattice with sublattices A and B and derive E = ±t|f(k)|; expand around K to find E = ±(3ta/2)|q|. Derive that the density of states is linear in |E| near zero, with its coefficient, and compare with the ratio in the info box. Systematic error: how does the grid spoil the density of states as |E| → 0?

**Research (level 3, doctorate):** In research mode sweep t and show that v_F is linear in t. Get t from the measured Fermi velocity (for example K.S. Novoselov et al., Nature 438, 197 (2005)) and compare with the value from DFT (A.H. Castro Neto et al., Rev. Mod. Phys. 81, 109 (2009)); discuss how the electron–electron interaction raises v_F.

### Plasma Physics Laboratory

#### 1. An electron in a magnetic field: the cyclotron frequency and the helix

**Goal:** Find the cyclotron frequency of an electron in a uniform field, the radius of its circle and the pitch of its helix; see the error of the numerical method.

**Settings:** Particle orbits: gyration in a uniform field; electron, W = 1000 eV, B = 0.01 T, pitch angle 30°, 64 steps per turn.

**Your prediction (before the experiment):** When the field is doubled, what happens to the cyclotron frequency and the radius of the circle?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Double the field (0.02 T). What happens to the frequency and the radius? What happens to the error with 128 steps per turn?

**Going deeper (level 2, master's):** Derive the relativistic cyclotron frequency ω_c = |q|B/(γm) from the Lorentz force. Show that the Boris method turns the velocity by 2 atan(ω_cΔt/2) in one step and expand the resulting frequency error as (ω_cΔt)²/12; compare with the info box. Settings: change the steps per turn from 16 to 256 in the Measurement table and plot the error falling as N⁻².

**Research (level 3, doctorate):** In research mode sweep B and show that f_c is linear in B. Use a cyclotron-resonance application (for example electron cyclotron resonance heating, the 170 GHz gyrotrons of ITER: T. Omori et al., Fusion Eng. Des. 96–97, 547 (2015)) to work out the field needed, and compare with the value in the source.

#### 2. The magnetic bottle: bouncing and the loss cone

**Goal:** Find the bounce period and the turning point of a proton trapped in a magnetic mirror; see which particles escape.

**Settings:** Particle orbits: magnetic mirror; proton, W = 1000 eV, B₀ = 1 T, L = 0.5 m, R_m = 4, pitch angle 60°.

**Your prediction (before the experiment):** As the pitch angle gets smaller, does the proton stay trapped in the mirror?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Lower the pitch angle to 40°, then to 25°. What happens?

**Going deeper (level 2, master's):** Show that the magnetic moment is an adiabatic invariant and derive the bounce frequency ω_b = v⊥₀/L for B = B₀(1 + z²/L²) from the guiding-centre equation m z'' = −μ ∂B/∂z. Find the loss-cone condition sin²α = B₀/B_max. Systematic error: how do the change of μ and the departure of the bounce period from theory grow with r_L/L?

**Research (level 3, doctorate):** In research mode sweep the pitch angle and show that the boundary between trapped and escaping is sin²α = 1/R_m. Compare the bounce periods of protons in the Earth's radiation belts with published values for a dipole field (for example M. Walt, Introduction to Geomagnetically Trapped Radiation (1994), ch. 4), and discuss where the paraxial bottle falls short.

#### 3. Debye shielding

**Goal:** See how a plasma shields a charged plate; find the Debye length and the shielding charge.

**Settings:** Waves and shielding: Debye shielding; n₀ = 1e16 m⁻³, kT = 2 eV, φ₀ = 10 V.

**Your prediction (before the experiment):** When the density rises a hundredfold, how much does the Debye length change?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Raise the density to 1e18 m⁻³. What happens to λ_D and to the number of electrons in a Debye sphere?

**Going deeper (level 2, master's):** Set up the Poisson–Boltzmann equation for two species and bring it to ψ'' = sinh ψ/λ_D²; with the first integral derive the Gouy–Chapman solution and the Grahame equation. Find the eφ₀/kT at which the linear law is 10 % off. Systematic error: how do the finite length of the box and the grid refinement change the result?

**Research (level 3, doctorate):** In research mode sweep n₀ and show that λ_D ∝ n₀^(−1/2). Take n₀ and kT from a Langmuir probe measurement (for example I.H. Hutchinson, Principles of Plasma Diagnostics, 2nd ed. (2002), ch. 3), work out λ_D, and discuss why the size of the probe compared with λ_D matters.

#### 4. The two-stream instability

**Goal:** See that two electron beams streaming through each other are unstable, and compare the growth rate with linear theory.

**Settings:** Waves and shielding: two-stream instability; kv₀/ω_p = 0.6124, 10000 particles per beam, 64 cells, time 50/ω_p.

**Your prediction (before the experiment):** As the two beams pass through each other, do they stay smooth, or does a disturbance grow?

..........................................................................................

..........................................................................................

**Question (level 1, undergraduate):** Set kv₀/ω_p to 0.9. What happens to the growth? What do you expect above 1?

**Going deeper (level 2, master's):** Derive the dispersion relation of two symmetric beams from the cold-fluid equations and find the largest growth rate 1/(2√2) ω_p. Systematic error: how do the number of cells, the time step and the number of particles change the measured γ? Change the cells from 32 to 256 and plot the result; discuss grid heating.

**Research (level 3, doctorate):** In research mode sweep kv₀/ω_p from 0.3 to 0.95 and compare the PIC growth rates with the theoretical curve. Discuss the differences with a published PIC comparison (for example C.K. Birdsall, A.B. Langdon, Plasma Physics via Computer Simulation (1991), §5-10) and compare the field energy at saturation with the trapping estimate.

## Instructor note

The settings and expected results of each student: in instructor mode, Experiment → Instructor: answer key (with the class code and a range of numbers). The mode: View → Instructor mode.

### Nuclear and Particle Physics Laboratory

#### 1. Rutherford scattering: how close does the alpha come?

**What you will see:** The orbits are hyperbolas; an alpha coming head on gets to d ≈ 46.4 fm and turns back. The nuclei touch at about 10.9 fm, so the nuclear force plays no part, and the measured angular distribution lies on the Rutherford formula.

**Answer (level 1):** About 21.3 MeV (5 MeV × 46.4 / 10.9). Above it the backscattered alphas touch the nucleus; real measurements depart from the Rutherford formula there (anomalous scattering).

**Where the model departs from reality:** The nuclei are point charges; screening by the electrons and the nuclear force are left out. Below the contact distance the results do not hold.

#### 2. Bragg peak: where do protons stop in water?

**What you will see:** The graph “Energy left at each depth” rises slowly, makes a sharp peak near 15.8 cm and falls at once. The program's CSDA range is 15.77 cm; NIST PSTAR gives 15.77 g/cm². The peak comes from protons that, slowing down in the last millimetres, leave much more energy.

**Answer (level 1):** To about 26.0 cm (PSTAR 25.96 g/cm²). 20 cm of water cannot stop 200 MeV protons: they leave at the back before making the peak. This is why proton therapy moves the peak to the depth of the tumour with the energy.

**Where the model departs from reality:** This is no dose or shielding calculation. Nuclear interactions are simplified and neutrons are not followed; range straggling and very low energies are approximate.

#### 3. The Z boson: a mass peak event by event

**What you will see:** The histogram fills as events arrive; the peak sits at 91.2 GeV (Z mass 91.19 GeV, natural width 2.5 GeV). The measured peak is a little wider, because the momentum of the muons is measured from the bending of their tracks.

**Answer (level 1):** The peak stays at 91 GeV but becomes about twice as wide. The momentum resolution σp/p ∝ p / (B L²): in a weak field the track bends less, and the same position error gives a larger momentum error.

**Where the model departs from reality:** Events are drawn from a Breit-Wigner distribution; there are no parton distributions, radiative corrections or real triggers. The detector is simplified to one cylinder.

#### 4. Event reading: where can pions and kaons no longer be told apart?

**What you will see:** The window shows, for every particle, the measured charge, momentum, speed (β), the mass from p and β measured separately, the calorimeter energy and where it stopped; the true identity shows only when asked. Kaons below 1 GeV/c come out near 0.49 GeV/c², and the time of flight fits only K. Pick the two kaons and guess K for both: the invariant mass gives the mass of the φ (1.019 GeV/c²).

**Answer (level 1):** About 1.3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1.31 GeV/c. Kaons and protons can be told apart up to 2.2 GeV/c. At higher momentum, experiments use energy loss (dE/dx), Cherenkov or transition-radiation detectors; the time of flight alone is not enough.

**Where the model departs from reality:** The flight path is taken from the beam line, the time resolution is fixed and has no tails, and there is no dE/dx measurement. The hadronic calorimeter has a resolution of 100 %/√E; there are no reconstruction errors and no pile-up.

#### 5. FODO ring: the stability limit

**What you will see:** The beam goes round and its size stays bounded. The phase advance per cell μ = 2 arcsin(L / 4f) = 77.4°.

**Answer (level 1):** Once f < L/4 = 2.5 m: μ reaches 180°, |trace(M)| > 2 and the beam grows until it is lost. 2.51 m is stable, 2.49 m is not.

**Where the model departs from reality:** Thin lenses and linear optics; apart from the sextupoles and radiation there are no non-linear effects, errors or coupling.

#### 6. Undulator: at what energy does it shine?

**What you will see:** The spectrum shows the odd harmonics. The first harmonic λ1 = λu (1 + K²/2) / 2γ² = 0.684 nm, that is 1.81 keV.

**Answer (level 1):** 3.17 keV: the energy goes with 1 / (1 + K²/2), 1.81 × 2.62 / 1.5. This is how beamlines tune their energy.

**Where the model departs from reality:** The field is a perfect sine; phase errors, the ends of the field and the full effect of the energy spread are approximate.

#### 7. Crystal hit: can an electron move an atom?

**What you will see:** The line under the form: a 1 MeV electron can give this atom at most 68 eV (Tmax = 2E(E + 2mc²) / Mc²). That is above copper's lowest displacement threshold (about 19 eV, along <100>).

**Answer (level 1):** About 0.40 MeV. This is why damage in electron microscopes starts above a certain accelerating voltage.

**Where the model departs from reality:** Tmax is a two-body collision only; the threshold depends on direction and temperature (dpa numbers use 30 eV, an average over directions). The crystal simulation uses the EMT potential, a small cell and a few ps; there is no electronic stopping.

#### 8. Beta spectrum: the end point and log ft of P-32

**What you will see:** The spectrum is continuous: the electron energy spreads from zero to the end point, with a mean of 695 keV, only 41 % of Q; the neutrino takes the rest. The Kurie plot is a straight line; it crosses the energy axis at Q ≈ 1708 ± 2 keV (1710.66 keV from the masses). log ft = 7.90, the same as ENSDF.

**Answer (level 1):** The line makes a tail near the end point (the resolution carries events beyond Q) and breaks off below the threshold. The program fits the line in the middle range (15 % to 85 % of Q), so Q still comes out within a few keV, as accurate as the statistical error. This is why a Kurie fit is made in a range away from the end point and the threshold.

**Where the model departs from reality:** The allowed shape factor is 1; there is no finite nuclear size, no screening by the atomic electrons and no radiative correction. The detector is only a Gaussian resolution and a sharp threshold; there is no backscattering and no source thickness.

#### 9. Gamma transition: why is the 2⁺ level of Sm-152 so fast?

**What you will see:** The Weisskopf estimate gives T½(γ) ≈ 438 ns. The level decays in 1.403 ns and more than half of the decays are internal conversion electrons; the partial half-life of the photon is 3.01 ns. The ratio is 0.0069: the transition is about 146 times faster than the single-particle estimate (ENSDF B(E2) = 144 W.u.). This is the mark of a deformed, rotating nucleus in which many nucleons move together.

**Answer (level 1):** About 230 times slower (B ≈ 0.0044 W.u.): measured M1 transitions are often slower than the single-particle estimate, because the wave functions of the levels are not a simple transition of one nucleon. The level decays mostly by internal conversion (α = 8.56): only 1/(1 + α) ≈ 10 % of the decays give a photon. This is the photon used in Mössbauer spectroscopy.

**Where the model departs from reality:** The Weisskopf estimate is for one nucleon (R = 1.2 A^(1/3) fm, constant radial integral) and gives only an order of magnitude. Mixed multipolarity (M1 + E2) is left out; the internal conversion coefficient is not calculated but taken from ENSDF.

#### 10. Gamma spectrum: NaI or HPGe?

**What you will see:** A peak at 662 keV (FWHM about 46 keV, 7 %), a flat Compton continuum below it and the Compton edge at 477 keV; barium X-rays at 32 keV. The full-energy efficiency is about 1.1·10⁻²: more than a third of the 662 keV photons that enter the crystal leave all their energy.

**Answer (level 1):** The peak gets about 33 times narrower (FWHM from 46 keV to 1.4 keV), the efficiency halves (about 5·10⁻³): the germanium crystal is smaller and of lower atomic number. HPGe to separate close lines and to identify an unknown source; NaI for high efficiency, room temperature and a low price.

**Where the model departs from reality:** The crystal is bare: no can, reflector, dead layer or core hole of a coaxial HPGe; no shield and no backscatter peak. Electrons leave their energy where they are made (no escape, no bremsstrahlung). Typical data-sheet values are chosen for the resolution. The efficiencies are therefore higher than those of a real detector (3″×3″ NaI, 25 cm, 1332 keV: model 1.38·10⁻³, IEEE 325 value 1.2·10⁻³, ratio 1.15).

#### 11. Electron scattering: the size of the carbon nucleus

**What you will see:** The cross section falls by ten orders of magnitude from 20° to 120°; it leaves the Mott curve and makes a minimum at about 50° (q = 1.79 fm⁻¹). At 60° σ/σ_Mott = |F|² is about 3·10⁻⁴: the charge the electrons see is not a point but a cloud of 2.47 fm.

**Answer (level 1):** It moves to about 31° for Ca-40 and to 18° for Pb-208. The minimum sits at the first zero of the form factor, and q₀ is inversely proportional to the radius of the nucleus (for a uniform sphere q₀R = 4.49): a large nucleus diffracts at a small angle, as light diffracts narrowly through a wide hole. The radius grows as about R = r₀A^(1/3), r₀ ≈ 1.2 fm.

**Where the model departs from reality:** It is the first Born approximation: the electron waves are not bent in the field of the nucleus. For heavy nuclei the minima fill in and move a little in a real measurement. There are no radiative corrections and no angular resolution of a detector. The charge distribution is a simple model set to the measured rms radius.

#### 12. Neutrino oscillation: the mass ordering at DUNE

**What you will see:** P(νμ→νe) is about 0.072: seven of a hundred muon neutrinos arrive as electron neutrinos; in vacuum it would be 0.049. For antineutrinos 0.029. The first maximum of the Δm²₃₁ term is at 2.66 GeV for this distance; DUNE's beam is chosen for this energy.

**Answer (level 1):** For neutrinos it falls from 0.072 to 0.039, for antineutrinos it rises from 0.029 to 0.058. The electrons of the Earth's crust give electron neutrinos an extra potential: in the normal ordering it raises the neutrino probability, in the inverted one the antineutrino probability. The effect grows with distance and energy; at 1300 km it is large enough to be told apart from the effect of the CP phase.

**Where the model departs from reality:** The density is constant along the way (in reality the crust has layers; the difference is small); there is no energy spread of the beam, no flux, cross sections or detector efficiency: these are probabilities. The parameters are the best values of NuFIT 6.0, their uncertainties are not included; the octant of θ₂₃ and δ are still poorly known.

#### 13. Detector design: the momentum resolution of TURNA

**What you will see:** σ(pT)/pT = a·pT ⊕ b, a ≈ 2.6·10⁻⁴ /GeV, b ≈ 0.61 %. At low momentum multiple scattering dominates, at high momentum the hit errors; the two are equal at about 23 GeV/c. At 100 GeV/c the resolution is 2.7 %, the impact parameter 8.3 µm.

**Answer (level 1):** 5.4 % at 1 T, twice as much, because the curvature κ = 0.3·B/pT grows with the field while its error does not. A longer lever arm L shrinks a roughly as 1/L²: at 1.5 m the resolution falls to 1.3 %, while 3 T only takes it to 1.8 %. A larger radius gains more than the same factor in field; the price is a larger calorimeter and coil.

**Where the model departs from reality:** The tracker is barrel layers only (no end caps), thin and uniform, up to η = 1.6. Multiple scattering is Gaussian (PDG θ₀); no energy loss, no field non-uniformity; no misalignment and no lost hits. TURNA is not a real detector.

#### 14. Linac: cavity phase and energy gain

**What you will see:** Out 71.51 MeV: the gain N·E·L·cos φ = 4 × 10 × 1.038 = 41.51 MeV. In the chart of the gain in one cavity the two curves lie on top of each other: at 30 MeV the electron moves at nearly the speed of light (β = 0.99986). Energy spread about 13 keV: ±2 ps of the bunch is ±0.9° of phase.

**Answer (level 1):** At −30° 35.95 MeV = 41.51 × cos 30°; the spread rises to about 340 keV, because away from the crest the gain depends on time (bunch compression uses this chirp). At 0.25 MeV the gain is largest at −36.3°: the electron with β = 0.74 falls behind the wave, so it must enter the cavity early, and it gains less (10.22 MeV) than an electron at the speed of light (10.38 MeV). The program sets each cavity to this crest; the energy out is 41.60 MeV. In the later cavities the electron is fast and the slip is small.

**Where the model departs from reality:** The field is an ideal π mode E₀ sin(πz/d) sin(ωt + φ), E₀ = 2E_acc: zero at the irises, largest at the cell centres; one pure space harmonic, no field in the beam pipes beyond the end cells; no end-cell tuning, couplers, higher modes, wake fields or space charge (not even at 250 keV); no space between the cavities, no transverse motion. No buncher before the first cavity (TARLA's normal-conducting bunchers after the gun are left out here).

### Optics and Laser Laboratory

#### 1. Resonator: at which lengths is it stable?

**What you will see:** g1 = 1 − L/R1 = 0.4, g2 = 0.25, product 0.1: the resonator is stable, and the mode has a bounded waist between the mirrors.

**Answer (level 1):** 0-400 mm and 500-900 mm. Between 400 and 500 mm g1·g2 < 0, above 900 mm g1·g2 > 1. At the edges the mode size grows without bound.

**Where the model departs from reality:** Paraxial Gaussian optics; no mirror apertures, diffraction losses or thermal lensing of the gain medium.

#### 2. Pockels cell: the half-wave voltage of KD*P

**What you will see:** The info box gives V_pi ≈ 3.73 kV: λ / (2 no³ r63). At 1000 V the retardance is 48°, and little light passes the crossed analyser.

**Answer (level 1):** At V_pi the polarisation turns by 90° and all the light passes. At 1064 nm V_pi ≈ 6.4 kV, the value of data sheets; it goes with λ, a little more because the index is lower.

**Where the model departs from reality:** The electro-optic coefficient is constant; temperature, piezoelectric resonances and electrode edges are left out.

#### 3. Airy disc: the first dark ring

**What you will see:** A bright disc in the centre and fading rings. The first dark ring has a radius of 0.772 mm: 1.22 × 632.8 nm × 1 m / 1 mm.

**Answer (level 1):** The radius doubles to 1.544 mm. The larger the opening, the smaller the disc: telescopes with large mirrors separate closer stars (Rayleigh criterion).

**Where the model departs from reality:** Scalar diffraction, one wavelength and a plane wave; no edge thickness of the opening and no polarisation.

#### 4. Anti-reflection coating: why does it not reach zero?

**What you will see:** Bare BK7 reflects 4.24 % at 550 nm; the coating brings this down to 1.25 %. The curve is lowest at 550 nm and rises at both ends.

**Answer (level 1):** Zero needs n1 = √(n0·ns) = 1.232; MgF2 has 1.38. No durable material has a lower index, so two- or three-layer coatings are used (see the three-layer AR experiment).

**Where the model departs from reality:** The layers are flat, uniform and lossless; no surface roughness or pores.

#### 5. Laser threshold: when does it start to shine?

**What you will see:** Threshold ≈ 102 mW, slope efficiency ≈ 43.7 %. At switch-on the output makes a few dying oscillations (relaxation oscillations) and settles.

**Answer (level 1):** The threshold rises to ≈ 180 mW and the slope to ≈ 51.1 %: more loss needs more gain, but the useful output takes a larger share of the losses. The best output mirror balances the two.

**Where the model departs from reality:** Rate equations, one mode and uniform pumping; no thermal lensing or spatial hole burning. No laser safety class is calculated.

#### 6. Second harmonic: the phase-matching angle of BBO

**What you will see:** Phase-matching angle θ ≈ 22.8° (the same as Kato's measurement). The green power grows along the crystal.

**Answer (level 1):** At 0.5 mrad the conversion falls to about half, at 1 mrad almost nothing is left (about 2 %). The acceptance (full width) of the 5 mm crystal is about 1 mrad; a longer crystal converts more but needs a narrower angle.

**Where the model departs from reality:** Plane wave, continuous light; beam walk-off, heating and absorption of the second harmonic are simplified.

#### 7. Fibre: why is the zero dispersion not the data sheet's?

**What you will see:** A single-mode fibre; the dispersion graph crosses zero near 1297 nm. The Corning SMF-28 data sheet gives 1304-1324 nm.

**Answer (level 1):** The model has a step profile, a Δ independent of wavelength, and takes the core material from pure silica. In the real fibre the material dispersion of the Ge-doped core and the graded profile change the waveguide dispersion; manufacturing tolerance widens the range.

**Where the model departs from reality:** Weak guidance (LP modes), a round and straight fibre; no bending, birefringence or polarisation mode dispersion.

### Statistical Physics and Thermodynamics Laboratory

#### 1. Phase transition: where does the magnetisation go?

**What you will see:** The lattice is nearly one colour with small islands. ⟨|m|⟩ ≈ 0.912; Yang's value for the infinite lattice is 0.9113. ⟨e⟩ ≈ −1.746, Onsager −1.7456.

**Answer (level 1):** At 2.6 ⟨|m|⟩ falls to about 0.1 and the two colours form small mixed regions; on the infinite lattice m = 0 above T_c = 2.269, the small value left on the 48×48 lattice comes from its finite size. At 2.27 there are regions of every size, the series fluctuates strongly and c is near its largest value: the correlation length exceeds the lattice.

**Where the model departs from reality:** Nearest neighbours and ±1 spins; in a real magnet a spin can point anywhere, the lattice has defects and there is the magnetic dipole interaction.

#### 2. Is the Monte Carlo right? Every state of the 4×4 lattice

**What you will see:** Counting every state gives ⟨e⟩ = −1.5650 and ⟨|m|⟩ = 0.8436; the Monte Carlo finds them within a few parts in a thousand, within a few σ.

**Answer (level 1):** The errors grow by about √10 ≈ 3 (the error goes as 1/√N). On the 4×4 lattice the correlation length is larger than the lattice; the whole lattice turns together and |m| stays large. A finite lattice has no real phase transition; its curves are smooth.

**Where the model departs from reality:** The exact values hold only for this small lattice; the behaviour of the infinite lattice (the magnetisation falling continuously to zero at T_c, a diverging c) shows only at large L.

#### 3. Where does diffusion come from? How walkers spread

**What you will see:** ⟨r²⟩ grows like a straight line in time; after 1000 steps ⟨r²⟩ ≈ 1005 ± 22, the exact value is n = 1000. D ≈ 0.251 ± 0.006, exact 1/(2d) = 0.25. The distribution of x sits on the Gaussian curve.

**Answer (level 1):** ⟨r²⟩ grows four times, the width only twice (it grows as √n): the walker gets further away, but ever more slowly. D does not change; like a material constant it belongs to the walk. In 3D the steps are shared by three axes: ⟨r²⟩ is still n and D = 1/6.

**Where the model departs from reality:** The steps are independent and of equal length; a real particle's steps are correlated over short times, and in a dense medium particles push each other. At long times ⟨r²⟩ ∝ t still holds.

#### 4. Does the drunkard get home? Pólya's theorem

**What you will see:** Within 1000 steps 0.3353 ± 0.0033 of the walkers come back; the exact value is 0.3315. The curve levels off quickly: even after infinitely many steps only 0.3405 (Pólya, Watson).

**Answer (level 1):** 0.975 in 1D, 0.678 in 2D. In 2D the return is certain but comes very slowly: even at 100 000 steps only 0.78 (1 − F ∝ 1/ln n). In 3D there are so many places to go that two walkers in three never come back.

**Where the model departs from reality:** An infinite, perfect simple cubic lattice and equally likely nearest-neighbour steps; a real lattice has defects and edges.

#### 5. Why do the electrons in a metal not warm up? The Fermi gas

**What you will see:** The levels below μ are full and those above empty; the occupation softens only within kT around ε ≈ μ. μ = 0.99164 kT_F, Sommerfeld 0.99165. C/Nk = 0.477: not even a third of the classical 3/2; Sommerfeld's first term π²T/(2T_F) = 0.4935. The pressure P/nkT = 4.16: the Fermi pressure, left even at zero temperature.

**Answer (level 1):** At T = T_F μ falls nearly to zero, at 3 T_F it is −5.6 kT_F and the three statistics come close: C/Nk = 1.48, near the classical value. Room temperature is 300/50 000 = 0.006 T_F: only electrons within kT of μ warm up, which is why the electronic heat capacity of metals is small and proportional to T.

**Where the model departs from reality:** The electrons do not interact and are free in a box; in a real metal the periodic potential of the lattice and the electron–electron interaction change the effective mass and the density of states.

#### 6. Bose–Einstein condensation: how infinite are a thousand atoms?

**What you will see:** A narrow peak in the middle of the cloud: the condensate. kT_c = 9.405 ħω. N₀/N canonical 0.8139, grand canonical 0.8142, limit 1 − t³ = 0.875; with the finite-N term 2.18 t² N^(−1/3) 0.820. The condensate ends earlier than in the limit and the transition is smooth.

**Answer (level 1):** At N = 100 N₀/N = 0.742 (0.13 below the limit); the difference shrinks as N^(−1/3). Near T_c the grand canonical sum lets the number of atoms in the lowest level fluctuate strongly; a real trap with fixed N has no such fluctuation and the canonical result is the right one (N = 1000, T = 0.9: 0.080 and 0.093).

**Where the model departs from reality:** The atoms do not interact and the trap is isotropic; in a real condensate the interaction between atoms shifts T_c by a few per cent and changes the shape of the condensate; traps are often anisotropic.

#### 7. Why is the Sun white? Planck's law

**What you will see:** The peak is at 502.04 nm, in the middle of the visible range; but the spectrum covers the whole visible range and the colour is nearly white. The frequency spectrum peaks at 339.3 THz (c/ν = 883 nm): where the peak lies depends on the variable you plot. The total exitance is 62.94 MW/m², the same as σT⁴.

**Answer (level 1):** The peak moves to 965.9 nm, into the infrared; red dominates the visible range and the colour turns orange: most of the lamp's light is heat. The total exitance falls by (5772/3000)⁴ ≈ 13.7.

**Where the model departs from reality:** An ideal black body; the Sun's spectrum has absorption lines and its surface is not at one temperature; the atmosphere changes the spectrum too. The colour picture is limited by the colour range of the screen.

#### 8. Why do solids hold so little heat when cold? Debye's T³ law

**What you will see:** At 20 K C = 0.3853 J mol⁻¹ K⁻¹, only 1.5 % of 3R; the T³ law gives the same 0.3853. The electrons add 0.0139. The Einstein model gives 0.0075: fifty times smaller, because it has no low-frequency vibrations.

**Answer (level 1):** At 300 K C is 93.8 % of 3R (Dulong–Petit). At 2 K the lattice gives βT³ = 0.000385 and the electrons γT = 0.00139 J mol⁻¹ K⁻¹: below 3.8 K the electrons dominate. This is why γ of a metal is read from the intercept of C/T plotted against T².

**Where the model departs from reality:** The Debye model replaces the whole phonon spectrum by one θ_D; in real copper θ_D changes by a few per cent with temperature, and the measured C_p at high temperature is larger than C_v.

#### 9. θ_D and γ from a measurement: fitting and systematic error

**What you will see:** With 11 points up to 12 K γ = 0.698 ± 0.007, θ_D = 342.9 ± 0.6 K; the whole curve θ_D = 343.2 ± 0.3 K. The example's true values are 343 K and 0.695: both within their errors. The deviations scatter within ±2σ.

**Answer (level 1):** χ²/dof rises to 1.88 and γ moves to 0.707: up to 40 K the Debye curve is no longer the line γ + βT², the T⁵ term bends it. More points shrink the statistical error but bring a systematic one where the model does not hold.

**Where the model departs from reality:** The example data are made by the program, not measured; a real measurement also has nuclear Schottky contributions, impurities and calorimeter systematics.

#### 10. Two levels: the Schottky peak

**What you will see:** The peak is at T = 4.168 K (0.417 of Δ/k), C/Nk = 0.439. At 4 K 0.076 of the particles are in the upper level. As it warms the two levels fill equally and the entropy goes to ln 2 = 0.693.

**Answer (level 1):** The peak moves down to 3.767 K and up to 0.762; the entropy goes to ln 3 = 1.099. When hot the particles share three states equally. The heat capacity falls to zero when hot: once a limited number of states is full, no more energy is taken up.

**Where the model departs from reality:** The levels are independent; in real paramagnetic salts and defects the interaction between them and the crystal field broaden the peak.

#### 11. Hard disks: pressure and the Maxwell distribution

**What you will see:** Z = PA/NkT is about 1.57 (1 for an ideal gas): the disks cover part of the area and so collide more often. Henderson's equation of state gives 1.570, the virial series 1.559. The speeds, all equal at the start, reach the Maxwell distribution within a few collisions per disk: ⟨v⁴⟩/⟨v²⟩² goes from 1 to 2.

**Answer (level 1):** Z rises to about 2.8; Henderson gives 2.83, the virial series to η³ 2.57. At this density the cut series is not enough: the higher terms matter. In the small box wall and finite-size effects also reach a few per cent.

**Where the model departs from reality:** The disks are two-dimensional and do not attract each other; in a real gas the molecules are three-dimensional and attract each other at a distance (van der Waals), so the pressure can also be below that of an ideal gas at low temperature. The A in Z is the area the centres of the disks can reach, (1 − σ)²; Z worked out with the whole box differs by a few to ten per cent (about 12 % at N = 100, η = 0.3).

#### 12. Otto cycle: efficiency and compression ratio

**What you will see:** Efficiency 0.5647: the value from the integrals equals the formula 1 − r^(1−γ). Compression heats the gas to 689 K. The Carnot limit is 0.80; the Otto cycle does not take in its heat at a constant temperature, so it cannot reach that limit.

**Answer (level 1):** At ratio 10 the efficiency becomes 0.602; with a monatomic gas (γ = 5/3) at ratio 8 it is 0.750. The hot T does not change the efficiency, only the work: the Otto efficiency has no temperature in it.

**Where the model departs from reality:** The cycle is reversible and frictionless, the gas ideal with a constant heat capacity; in a real petrol engine combustion, heat losses and the knock limit bring the efficiency to about 0.25–0.35.

### Quantum Physics Laboratory

#### 1. What changes when the well is finite?

**What you will see:** Three bound levels: 0.22894, 0.88716 and 1.81479 eV; the same as the roots of the transcendental equation. The ground level of an infinite well of the same width is 0.37603 eV: the levels of the finite well lie lower, because ψ leaks into the wall and the particle sees a wider well.

**Answer (level 1):** Two bound levels are left, because z₀ = (a/2)√(2mV₀)/ħ becomes 2.56 and the number of levels is ⌈2z₀/π⌉ = 2. The ground level drops to 0.19076 eV: in the shallow well ψ leaks further into the wall. In one dimension a well, however shallow, always has at least one bound level.

**Where the model departs from reality:** The walls are sharp and the mass is the same everywhere; in a real quantum well (GaAs/AlGaAs) the interface is a few atomic layers thick and the effective mass differs in the wall; the well is three-dimensional, and the motion in the plane turns each level into a subband.

#### 2. Tunnel splitting in a double well

**What you will see:** The two lowest levels lie close together, ΔE = 0.035721 eV apart: ψ₀ is symmetric, ψ₁ antisymmetric. The white |Ψ|² moves from one well to the other and back; ⟨x⟩ swings like a cosine and the particle passes from one well to the other in h/(2ΔE) = 57.89 fs.

**Answer (level 1):** ΔE shrinks to 0.019989 eV and the crossing time grows to 103.45 fs: the splitting falls with the decay under the barrier, roughly as e^(−∫κdx). The flip of the nitrogen atom of ammonia through the plane of the hydrogens (the maser) is this effect.

**Where the model departs from reality:** One dimension and one particle; in a real molecule the double well is one coordinate of the motion of many atoms, and the surroundings (collisions) destroy the oscillation.

#### 3. Getting through a barrier: tunnelling

**What you will see:** T = 0.10136: ten per cent, where classical physics says zero. The transfer matrix gives the same as the closed formula; R + T = 1. Inside the barrier ψ decays and comes out on the right as a smaller wave.

**Answer (level 1):** T drops to 0.0028502, by a factor of 35.6. For a thick barrier T ≈ 16E(V₀−E)/V₀²·e^(−2κa) = 4e^(−2κa) = 0.0028542: twice the thickness makes T fall exponentially. The scanning tunnelling microscope sees atoms through this sensitivity.

**Where the model departs from reality:** The barrier has sharp edges and is one-dimensional; in a real oxide layer the barrier height depends on the position, the thickness changes in steps of atomic layers and the electron's effective mass differs in the barrier.

#### 4. A wave packet hits a barrier

**What you will see:** The packet reaches the barrier, part of it is reflected and part passes. The transmitted part is 0.4071; T(E) averaged over the packet's own energies gives 0.4070. The total probability is kept to better than 10⁻⁹.

**Answer (level 1):** A narrow packet has a wide spread of energies (Δk = 1/(2σ)); its high-energy part passes more easily, so the average is above T(E₀). At σ = 10 nm the energy distribution is narrower and the average comes down to 0.4061, close to T(E₀): a wide packet resembles a plane wave.

**Where the model departs from reality:** The ends of the grid are walls; the calculation ends before the packet gets there. The packet is the probability amplitude of one particle; a measurement finds the particle either left or right, not half of it on each side.

### Solid State Physics Laboratory

#### 1. Sound in a chain: the dispersion relation

**What you will see:** At small k, ν rises along a straight line: its slope is the speed of sound, a√(K/M) = 6135 m/s. At the zone edge (k = π/a) the curve flattens and the highest frequency is 3.9057 THz; there the group velocity is zero and the wave stands still.

**Answer (level 1):** Both fall by √2: the speed of sound to 4338.1 m/s, the highest frequency to 2.7617 THz. Solids of heavy atoms have slow sound and low phonon frequencies; their Debye temperatures are small for the same reason (lead 105 K, diamond 2230 K).

**Where the model departs from reality:** One dimension, nearest-neighbour springs only, small vibrations; a real solid has three dimensions, transverse branches and further neighbours, and the springs are not linear for large vibrations.

#### 2. The optical branch and the gap of a diatomic chain

**What you will see:** There are two branches. At the zone edge the acoustic branch ends at 3.5929 THz and the optical starts at 4.4616 THz: a gap with no vibration at all lies between them. The optical branch is at 5.7284 THz at k = 0; there the two atoms swing against each other.

**Answer (level 1):** The gap closes: the two branches meet at 3.9057 THz at the zone edge. With equal masses the real cell is half as long; the diatomic picture folds the dispersion of the monatomic chain in half. The gap opens only when the masses (or the springs) differ.

**Where the model departs from reality:** One spring constant is chosen; in real NaCl the forces include the long-range Coulomb interaction between the ions, and the optical branch splits into longitudinal and transverse (the LO–TO splitting).

#### 3. Where do band gaps come from? Kronig–Penney

**What you will see:** The first band starts at 0.2427 eV. The gaps are 0.5778 and 0.6412 eV; the plane waves give the same bands as the exact roots. In the cos(ka) = f(E) graph there is no solution where |f| > 1: those are the gaps. The nearly free estimate gives 0.7484 eV for the first gap.

**Answer (level 1):** The first gap falls to 0.3296 eV and the estimate to 0.3742 eV: as the potential gets weaker the estimate comes closer, because 2|V_G| is a first-order result. The gap opens at the zone edge, where Bragg reflection makes two standing waves.

**Where the model departs from reality:** One electron, one dimension, square barriers; in a real crystal the potential is smooth and the electrons repel each other.

#### 4. The Dirac cone of graphene

**What you will see:** The bands are at ±8.4 eV (±3t) at Γ, ±2.8 eV at M, and meet at zero at K. Around K the energy grows linearly with |q|: ħv_F = 0.5964 eV·nm, v_F = 9.061·10⁵ m/s, about one three-hundredth of the speed of light. The density of states near zero is linear in |E|.

**Answer (level 1):** v_F is proportional to t: it becomes 9.708·10⁵ m/s and is closer to the measured value. The interaction between the electrons also adds to the measured v_F; the choice of t therefore depends on which measurement is used.

**Where the model departs from reality:** Nearest-neighbour hopping only; second neighbours break the electron–hole symmetry, one layer and no substrate; in a real sample the substrate and defects can open small gaps at the cones.

### Plasma Physics Laboratory

#### 1. An electron in a magnetic field: the cyclotron frequency and the helix

**What you will see:** The electron turns 279.38 million times a second (f_c = eB/2πγm; slightly below the non-relativistic value, since γ = 1.002). Its circle has the radius v⊥/ω_c = 5.334 mm, and it moves 5.805 cm along the field each turn. With 64 steps per turn the Boris push strays from the helix by a few thousandths of a radius.

**Answer (level 1):** The frequency is proportional to B: 558.76 MHz; the radius to 1/B: 2.667 mm. Doubling the steps cuts the error to a quarter: the Boris method is second order and keeps the energy exactly, which is why plasma codes use it.

**Where the model departs from reality:** The field is given and the particle does not change it; the radiation the electron gives off while turning (cyclotron radiation) and collisions are left out.

#### 2. The magnetic bottle: bouncing and the loss cone

**What you will see:** The proton goes back and forth between the two coils: bounce period 8.288 μs, turning point z = 0.2887 m (the guiding-centre theory gives L cot α). The magnetic moment μ = mv⊥²/2B stays almost constant. The loss cone is 30° from sin²α = 1/R_m; 60° lies outside it, so the proton is trapped.

**Answer (level 1):** At 40° the turning point moves towards the coils, 0.5959 m. 25° is inside the loss cone: the proton passes the coil and escapes. This is why the first mirror machines for fusion leaked: as collisions mix the angles, particles fall into the cone.

**Where the model departs from reality:** The field is an approximation near the axis (paraxial) and ends at the coils; one particle, no collisions and no electric field.

#### 3. Debye shielding

**What you will see:** The potential dies away within a few Debye lengths: λ_D = 74.34 μm (both species shield). A Debye sphere holds about 48 670 electrons, so collective behaviour holds. eφ₀/kT = 5 is large: the finite differences match the exact Gouy–Chapman solution, while the linear law fails near the plate; the shielding charge is Grahame's 2 sinh(5/2) = 12.10, not the linear law's 5.

**Answer (level 1):** λ_D goes as n₀^(−1/2): it shrinks tenfold to 7.434 μm. The number of electrons in the sphere falls to 4867: in dense, cold plasmas this number is small, and once it nears 1 the plasma is no longer ideal.

**Where the model departs from reality:** Both species in Boltzmann equilibrium at one temperature, one dimension and a flat plate; in front of a real probe the ions speed up and a sheath forms (the Bohm criterion), which this model leaves out.

#### 4. The two-stream instability

**What you will see:** A small disturbance grows exponentially: the PIC code measures a growth rate of about 0.352 ω_p, the largest value of the theory is 1/(2√2) = 0.3536 ω_p. Then the beams roll up into vortices in phase space, part of the kinetic energy goes into the field and the growth stops.

**Answer (level 1):** The theory gives 0.2397 ω_p and the PIC code measures about 0.239: slower growth. For kv₀ > ω_p the mode is stable and the disturbance only oscillates. This instability is the basic example of how particle beams lose energy in a plasma and heat it.

**Where the model departs from reality:** One dimension, electrostatic, cold beams and ions at rest; far fewer particles than a real plasma, and the quiet start suppresses the noise.
