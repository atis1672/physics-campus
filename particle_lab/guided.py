"""Guided experiments of the Particle Lab, at least one per tab (see lab_common.guided). The numbers in the texts are checked
against the program by check() in tests/test_guided.py."""
from __future__ import annotations

import numpy as np

from dataclasses import replace

from lab_common.guided import Guided
from particle_lab.guided_levels import DEEPER, RESEARCH

ME = 0.51099895                               # electron mass, MeV
AMU = 931.49410242                            # MeV


def _rutherford():
    from particle_lab import nuclear as N
    r = N.Rutherford(2, 4, 79, 197, 5.0)
    d = 1.439964 * 2 * 79 / (5.0 * 197 / 201)                      # e²/4πε0 = 1.44 MeV fm, centre-of-mass energy
    touch = 5.0 * r.d / r.contact
    return [("closest approach of a 5 MeV alpha on gold (fm)", r.d, d, 0.005), ("contact distance alpha + gold (fm)", r.contact, 10.9, 0.01),
            ("alpha energy at which the closest approach reaches contact (MeV)", touch, 21.3, 0.01)]


def _bragg():
    from particle_lab import matter as M
    return [("CSDA range of 150 MeV protons in water (cm); NIST PSTAR 15.77 g/cm²", M.csda_range(150, "p", "water"), 15.77, 0.01),
            ("CSDA range of 200 MeV protons in water (cm); NIST PSTAR 25.96 g/cm²", M.csda_range(200, "p", "water"), 25.96, 0.015)]


def _z_peak():
    from particle_lab import events as V
    out = []
    widths = {}
    for b in (2.0, 0.5):
        m = V.Run(V.PROCESSES["z_mumu"], V.Detector(b=b), seed=2026).more(20000)[2]
        m = m[(m > 76) & (m < 106)]
        q75, q25 = np.percentile(m, [75, 25])
        widths[b] = q75 - q25
        out.append((f"median of the measured mass at {b:g} T (GeV); Z mass 91.19", float(np.median(m)), 91.19, 0.005))
    out.append(("width of the peak at 0.5 T over that at 2 T (more than 1.5: the peak widens)", widths[0.5] / widths[2.0], 2.1, 0.3))
    return out


def _tof():
    from particle_lab import events as V
    from particle_lab import readout as R
    from particle_lab.particles import P
    m_pi, m_k, m_p = (P[k].mass * 1e-3 for k in ("pi+", "K+", "p"))
    det, rng = V.Detector(), np.random.default_rng(2026)

    def share(p, cond, n=400):                                     # kaons of momentum p across the barrel (eta = 0)
        e = float(np.hypot(p, m_k))
        rows = [R.read("K+", (e, p * np.cos(f), p * np.sin(f), 0.0), rng, det) for f in rng.uniform(0, 2 * np.pi, n)]
        return float(np.mean([cond(r) for r in rows]))
    return [("π/K: momentum where the time difference over 1.1 m is 3σ of 80 ps (GeV/c)", R.tof_limit(m_pi, m_k), 1.31, 0.005),
            ("K/p: the same (GeV/c)", R.tof_limit(m_k, m_p), 2.21, 0.005),
            ("share of 0.8 GeV/c kaons whose time of flight rules out the pion", share(0.8, lambda r: "pi-" not in r.tof_allows), 1.0, 0.01),
            ("share of 3 GeV/c kaons whose time of flight also fits the pion", share(3.0, lambda r: "pi-" in r.tof_allows), 1.0, 0.02),
            ("mean measured mass of 0.8 GeV/c kaons (GeV/c²); PDG 0.4937", share(0.8, lambda r: r.mass[0] if r.mass else np.nan), 0.4937, 0.03)]


def _fodo():
    from particle_lab import accelerator as A
    g = A.Ring()
    mu = np.degrees(2 * np.arcsin(g.cell_m / (4 * g.focal_m)))
    return [("phase advance per cell at f = 4 m (degrees)", mu, 77.4, 0.002), ("f = 2.51 m is stable (1 = yes)", float(A.Ring(focal_m=2.51).stable()), 1.0, 0),
            ("f = 2.49 m is stable (0 = no)", float(A.Ring(focal_m=2.49).stable()), 0.0, 0)]


def _undulator():
    from particle_lab import light as L
    out = []
    for k, want in ((1.8, 1.81), (1.0, 3.17)):
        u = L.Undulator(k=k)
        gamma = 3000 / ME
        lam = 18e-3 / (2 * gamma ** 2) * (1 + k * k / 2)
        out.append((f"first harmonic at K = {k:g} (keV), program", u.energy(1), want, 0.005))
        out.append((f"first harmonic at K = {k:g} (keV), λu (1 + K²/2) / 2γ²", 1.23984198e-9 / lam, want, 0.005))
    return out


def _knock():
    from particle_lab import crystal as X

    def tmax(t):                                                    # most energy an electron of kinetic energy t can give, eV
        return 2 * t * (t + 2 * ME) / (63.546 * AMU) * 1e6
    from scipy.optimize import brentq
    least = brentq(lambda t: X.knock_on("e-", t, "Cu") - 19.0, 0.05, 5.0)
    return [("most energy a 1 MeV electron gives a Cu atom (eV), program", X.knock_on("e-", 1.0, "Cu"), 68.3, 0.005),
            ("the same from 2E(E + 2mc²)/Mc² (eV)", tmax(1.0), 68.3, 0.005), ("least electron energy for 19 eV (MeV)", least, 0.40, 0.02)]


def _kurie():
    from particle_lab import decay as D
    from particle_lab import nuclear as N
    p32 = N.find("P-32")
    q = N.q_decay(p32, "B-") * 1000
    x, c = D.measured_spectrum(q, 16, 32, 200000, np.random.default_rng(2026))
    fit = D.kurie_fit(x, c, 16, 32, True, 0.15 * q, 0.85 * q)
    return [("Q of P-32 from the masses (keV); AME2020 1710.66", q, 1710.66, 1e-4),
            ("Q from the Kurie line, seed 2026 (keV), within 3 sigma of 1710.66", fit["q"], 1710.66, 3 * fit["sigma_q"] / 1710.66),
            ("mean electron energy of P-32 (keV); NNDC 695.03", D.mean_energy(q, 16, 32), 695.03, 0.002),
            ("log ft of P-32; ENSDF 7.90", D.log_ft(q, 16, 32, p32.half), 7.90, 0.002)]


def _weisskopf():
    from particle_lab import decay as D
    fe = D.gamma_partial_half(98.3e-9, 8.56, 1.0)
    b_sm = 1 / D.hindrance(152, 0.12178, "E", 2, 1.403e-9, 1.145)
    b_krane = np.log(2) / D.weisskopf_krane("E", 2, 152, 0.12178) / D.gamma_partial_half(1.403e-9, 1.145)
    return [("B(E2) of the 2+ level of Sm-152 (W.u.); ENSDF 144", b_sm, 144.0, 0.03),
            ("the same B with Krane's rounded rate 7.3e7 A^(4/3) E^5 (W.u.)", b_sm, b_krane, 0.01),
            ("partial gamma half-life of Fe-57 (ns) = 98.3 (1 + 8.56)", fe * 1e9, 98.3 * 9.56, 1e-6),
            ("Weisskopf E2 rate at A = 152, 121.78 keV against Krane's formula", D.weisskopf("E", 2, 152, 0.12178), D.weisskopf_krane("E", 2, 152, 0.12178), 0.01)]


def _gspec():
    from particle_lab import gammaspec as G
    rng = np.random.default_rng(2026)
    n = 100000
    dep = np.zeros(n)
    G._transport(G.HPGE, np.zeros((n, 3)), np.tile([0.0, 0.0, 1.0], (n, 1)), np.full(n, 661.657), np.arange(n), dep, rng)
    return [("Compton edge of 661.657 keV (keV); E 2E/mc2 / (1 + 2E/mc2) = 477.33", float(G.compton_edge(661.657)), 477.33, 1e-4),
            ("backscatter energy of 661.657 keV (keV); 184.32", float(G.backscatter(661.657)), 184.32, 1e-4),
            ("Monte Carlo: share of a narrow 662 keV beam that interacts in 6 cm of Ge; 1 - exp(-mu rho h) from the partial tables (coherent scattering not counted)", float((dep > 0).mean()),
             float(G.narrow_beam_fraction(G.HPGE, 661.657)[0]), 0.005),
            ("HPGe resolution at 1332 keV with the chosen typical values (keV); data sheets about 1.8-2.0", float(G.fwhm(G.HPGE, 1332.492)), 1.85, 0.03)]


def _min_angle(name, e):
    import math

    from particle_lab import scatter as S
    z, _a, m, rms, _e = S.NUCLEI[name]
    q0 = S.first_zero("ho" if z <= 8 else "fermi", z, rms)
    s, th = q0 * S.HBARC / (2 * e), 0.0
    for _ in range(50):
        th = 2 * math.asin(min(s / math.sqrt(float(S.recoil(e, th, m * S.AMU))), 1.0))
    return q0, math.degrees(th)


def _carbon():
    import math

    from particle_lab import scatter as S
    z, _a, m, rms, _e = S.NUCLEI["C-12"]
    a, al = S.ho_a(z, rms), (z - 2) / 3
    pb = S.NUCLEI["Pb-208"]
    return [("first zero of the C-12 form factor (fm^-1): q a = sqrt(2 (2 + 3 alpha) / alpha) for the oscillator", _min_angle("C-12", 420)[0],
             math.sqrt(2 * (2 + 3 * al) / al) / a, 1e-3),
            ("diffraction minimum of C-12 at 420 MeV (deg)", _min_angle("C-12", 420)[1], 50.0, 0.003),
            ("the same for Ca-40 (deg)", _min_angle("Ca-40", 420)[1], 31.3, 0.003),
            ("the same for Pb-208 (deg)", _min_angle("Pb-208", 420)[1], 17.9, 0.003),
            ("|F|^2 of C-12 at 60 deg and 420 MeV", float(S.cross_section("ho", "C-12", 420, math.radians(60)) / S.mott(420, math.radians(60), z, m * S.AMU)), 2.92e-4, 0.01),
            ("r0 from the seven measured radii (fm); textbook about 1.2", S.r0_fit()[0], 1.238, 0.002),
            ("nucleon density at the centre of Pb-208 (fm^-3); saturation density of nuclear matter about 0.16", float(S.density("fermi", pb[0], pb[3], 0.0) * pb[1] / pb[0]), 0.16, 0.02)]


def _dune():
    import math

    from particle_lab import neutrino as NU
    no, io = NU.Mixing.ordering("normal"), NU.Mixing.ordering("inverted")
    p = lambda m, rho, anti: float(NU.probabilities(m, "mu", 1300, 2.5, rho, anti)[0])  # noqa: E731
    return [("P(numu -> nue), DUNE 1300 km, 2.5 GeV, normal ordering, matter 2.848 g/cm3", p(no, 2.848, False), 0.0723, 0.005),
            ("the same in vacuum", p(no, 0.0, False), 0.0488, 0.005),
            ("antineutrinos, normal ordering, matter", p(no, 2.848, True), 0.0292, 0.005),
            ("neutrinos, inverted ordering (delta 285 deg), matter", p(io, 2.848, False), 0.0389, 0.005),
            ("antineutrinos, inverted ordering, matter", p(io, 2.848, True), 0.0578, 0.005),
            ("first maximum of the dm31 term at 1300 km (GeV): 1.267 dm31 L / E = pi/2", NU.K * no.dm31 * 1300 / (math.pi / 2), 2.657, 0.002),
            ("first maximum at 295 km (GeV); T2K's off-axis beam peaks at 0.6 GeV", NU.K * no.dm31 * 295 / (math.pi / 2), 0.6, 0.01)]


def _linac():
    from particle_lab import linac as L
    import math
    r = L.linac(30.0, 4, 10.0, 0.0, 2.0, 10.0, n=400, seed=2026)
    s = L.linac(30.0, 4, 10.0, -30.0, 2.0, 10.0, n=400, seed=2026)
    low = L.linac(0.25, 4, 10.0, 0.0, 2.0, 10.0, n=50, seed=2026)
    return [("energy out after 4 cavities at 10 MV/m on the crest, from 30 MeV (MeV); 30 + 4·10·1.0378", float(r["ref_w"][-1]), 30 + 4 * 10 * L.ACTIVE, 0.001),
            ("gain at -30 degrees (MeV); 41.51·cos 30°", float(s["ref_w"][-1]) - 30, 4 * 10 * L.ACTIVE * math.cos(math.radians(30)), 0.001),
            ("crest of cavity 1 for 250 keV electrons (degrees), text -36.3", math.degrees(L.crest_phase(0.25, 10.0)[0]), -36.3, 0.003),
            ("energy out from 250 keV (MeV), text 41.60", float(low["ref_w"][-1]), 41.60, 0.001)]


def _turna():
    from particle_lab import design as D
    L = D.turna()
    a, b = D.resolution_terms(L)
    eq = [D.Layer(f"x{i}", "strip", 0.1 + 0.9 * i / 9, 0.0003, "si", 0.01, 25.0) for i in range(10)]
    return [("TURNA: a of sigma(pT)/pT = a pT (+) b (1/GeV), hit errors alone", a, 2.628e-4, 0.005),
            ("TURNA: b, multiple scattering alone, 10 GeV pion", b, 6.10e-3, 0.01),
            ("sigma(pT)/pT at 100 GeV/c, 2 T", D.track_fit(L, 100.0)[0], 0.02706, 0.005),
            ("the same at 1 T: twice as large", D.track_fit(D.turna(b=1.0), 100.0, 0.0, 1.0)[0], 0.05412, 0.005),
            ("least-squares fit of 10 equally spaced points against Gluckstern's exact formula (1/m)", D.track_fit(eq, 1.0, scatter=False)[2],
             D.gluckstern_exact(10, 0.9, 25e-6), 1e-6),
            ("material in front of the calorimeter at eta = 0 (X0)", float(D.budget(L, 0.0)), 0.1323, 0.005)]


_GUIDED = (
    Guided("rutherford", "nuclear", "rutherford", {"proj": "He-4", "target": "Au-197", "e_lab": "5", "count": "60"},
           ("Rutherford saçılması: alfa ne kadar yaklaşır?", "Rutherford scattering: how close does the alpha come?"),
           ("Altın çekirdeğine gönderilen 5 MeV alfaların en yakın yaklaşma uzaklığını bulmak ve bunu iki çekirdeğin değme uzaklığıyla karşılaştırmak.",
            "Find the closest approach of 5 MeV alphas sent at a gold nucleus and compare it with the distance at which the two nuclei touch."),
           ("Konu: Rutherford saçılması; mermi α, hedef Au-197, laboratuvar enerjisi 5 MeV, çizilen 60 parçacık.",
            "Topic: Rutherford scattering; projectile α, target Au-197, laboratory energy 5 MeV, 60 particles drawn."),
           ("Yörüngeler hiperbol çizer; kafa kafaya gelen alfa çekirdeğe en çok d ≈ 46,4 fm yaklaşıp geri döner. Değme uzaklığı yaklaşık 10,9 fm "
            "olduğu için nükleer kuvvet devreye girmez; ölçülen açı dağılımı Rutherford formülünün üstüne oturur.",
            "The orbits are hyperbolas; an alpha coming head on gets to d ≈ 46.4 fm and turns back. The nuclei touch at about 10.9 fm, so the "
            "nuclear force plays no part, and the measured angular distribution lies on the Rutherford formula."),
           ("d enerjiyle ters orantılıdır. Alfa enerjisi kaç MeV olunca en yakın yaklaşma değme uzaklığına iner? Enerjiyi o değere getirip bilgi kutusuna bakın.",
            "d is inversely proportional to the energy. At what alpha energy does the closest approach come down to the contact distance? Set the "
            "energy there and read the info box."),
           ("Yaklaşık 21,3 MeV (5 MeV × 46,4 / 10,9). Bunun üstünde geri saçılan alfalar çekirdeğe değer; gerçek ölçümlerde orada Rutherford "
            "formülünden sapma başlar (anomal saçılma).",
            "About 21.3 MeV (5 MeV × 46.4 / 10.9). Above it the backscattered alphas touch the nucleus; real measurements depart from the Rutherford "
            "formula there (anomalous scattering)."),
           ("Çekirdekler nokta yük gibi alınır; elektronların perdelemesi ve nükleer kuvvet hesaba girmez. Değme uzaklığının altında sonuçlar geçerli değildir.",
            "The nuclei are point charges; screening by the electrons and the nuclear force are left out. Below the contact distance the results do not hold."),
           seed=2026, check=_rutherford),
    Guided("bragg", "matter", None, {"preset": "bragg", "beam": "p", "energy": "150 MeV", "material": "water", "thickness": "20", "second": "", "n_show": "25",
                                     "n_total": "2000"},
           ("Bragg tepesi: protonlar suda nerede durur?", "Bragg peak: where do protons stop in water?"),
           ("Protonların enerjisini yolun sonunda bıraktığını görmek ve menzili NIST PSTAR değeriyle karşılaştırmak.",
            "See that protons leave their energy at the end of their path, and compare the range with the NIST PSTAR value."),
           ("Hazır deney: Bragg tepesi; parçacık proton, kinetik enerji 150 MeV, malzeme su, kalınlık 20 cm, ikinci katman yok, çizilen 25, toplam 2000.",
            "Ready experiment: Bragg peak; particle proton, kinetic energy 150 MeV, material water, thickness 20 cm, no second layer, 25 drawn, 2000 in total."),
           ("“Derinliğe göre bırakılan enerji” grafiği önce yavaş yükselir, 15,8 cm civarında keskin bir tepe yapar ve hemen düşer. Programın CSDA menzili 15,77 cm; "
            "NIST PSTAR 15,77 g/cm² veriyor. Tepe, son milimetrelerde yavaşlayan protonların çok daha fazla enerji bırakmasından doğar.",
            "The graph “Energy left at each depth” rises slowly, makes a sharp peak near 15.8 cm and falls at once. The program's CSDA range is 15.77 cm; NIST PSTAR "
            "gives 15.77 g/cm². The peak comes from protons that, slowing down in the last millimetres, leave much more energy."),
           ("Enerjiyi 200 MeV ve kalınlığı 30 cm yapın. Tepe nereye kayar? Kalınlığı neden de değiştirmek gerekiyor?",
            "Set the energy to 200 MeV and the thickness to 30 cm. Where does the peak move? Why must the thickness change too?"),
           ("Yaklaşık 26,0 cm'ye (PSTAR 25,96 g/cm²). 20 cm'lik su 200 MeV protonları durduramaz: protonlar tepeyi yapmadan arkadan çıkar. "
            "Proton tedavisinde tepe bu yüzden enerjiyle tümörün derinliğine taşınır.",
            "To about 26.0 cm (PSTAR 25.96 g/cm²). 20 cm of water cannot stop 200 MeV protons: they leave at the back before making the peak. This is "
            "why proton therapy moves the peak to the depth of the tumour with the energy."),
           ("Doz ya da zırh hesabı değildir. Nükleer etkileşimler basitleştirilmiş, nötronlar izlenmez; menzil yayılması ve çok küçük enerjiler "
            "yaklaşık hesaplanır.",
            "This is no dose or shielding calculation. Nuclear interactions are simplified and neutrons are not followed; range straggling and very "
            "low energies are approximate."),
           seed=2026, check=_bragg),
    Guided("zpeak", "events", None, {"process": "z_mumu", "field": "2", "n_events": "20000"},
           ("Z bozonu: kütle tepesi olay olay", "The Z boson: a mass peak event by event"),
           ("Z → μ⁺μ⁻ olaylarından değişmez kütleyi ölçmek ve dedektör çözünürlüğünün tepeyi nasıl genişlettiğini görmek.",
            "Measure the invariant mass from Z → μ⁺μ⁻ events and see how the resolution of the detector widens the peak."),
           ("Olay türü Z → μ⁺μ⁻, manyetik alan 2 T, 20000 çarpışma.", "Process Z → μ⁺μ⁻, magnetic field 2 T, 20000 collisions."),
           ("Histogram olay geldikçe dolar; tepe 91,2 GeV'de (Z kütlesi 91,19 GeV, doğal genişlik 2,5 GeV). Ölçülen tepe bundan biraz daha geniştir, "
            "çünkü müonların momentumu izlerin bükülmesinden ölçülür.",
            "The histogram fills as events arrive; the peak sits at 91.2 GeV (Z mass 91.19 GeV, natural width 2.5 GeV). The measured peak is a little "
            "wider, because the momentum of the muons is measured from the bending of their tracks."),
           ("Manyetik alanı 0,5 T'ya indirip yeniden başlatın. Tepe nerede kalır, genişliği ne olur? Neden?",
            "Lower the magnetic field to 0.5 T and start again. Where does the peak stay, and what happens to its width? Why?"),
           ("Tepe 91 GeV'de kalır ama yaklaşık iki kat genişler. Momentum çözünürlüğü σp/p ∝ p / (B L²): zayıf alanda iz daha az bükülür ve "
            "aynı konum hatası daha büyük momentum hatası verir.",
            "The peak stays at 91 GeV but becomes about twice as wide. The momentum resolution σp/p ∝ p / (B L²): in a weak field the track bends "
            "less, and the same position error gives a larger momentum error."),
           ("Olaylar Breit-Wigner dağılımından üretilir; parton dağılımları, ışıma düzeltmeleri ve gerçek tetikleme yoktur. Dedektör tek bir silindir "
            "olarak basitleştirilmiştir.",
            "Events are drawn from a Breit-Wigner distribution; there are no parton distributions, radiative corrections or real triggers. The "
            "detector is simplified to one cylinder."),
           seed=2026, check=_z_peak),
    Guided("tof", "events", None, {"process": "phi", "field": "2", "n_events": "20000"},
           ("Olay okuma: pion ile kaon nerede ayırt edilemez?", "Event reading: where can pions and kaons no longer be told apart?"),
           ("Bir çarpışmayı tutup izlere tıklayarak parçacıkların kimliğini ölçülen değerlerden tahmin etmek ve uçuş süresinin hangi momentumda yetmediğini bulmak.",
            "Hold a collision, click its tracks, guess what each particle is from what was measured, and find at which momentum the time of flight is no "
            "longer enough."),
           ("Olay türü φ → K⁺K⁻, manyetik alan 2 T, 20000 çarpışma. Bir olay görününce “Olayı tut ve oku” düğmesine basın ya da bir ize tıklayın.",
            "Process φ → K⁺K⁻, magnetic field 2 T, 20000 collisions. Once an event shows, press “Hold and read the event” or click a track."),
           ("Pencerede her parçacığın ölçülen yükü, momentumu, hızı (β), ayrı ölçülen p ve β'dan kütlesi, kalorimetre enerjisi ve nerede durduğu görünür; "
            "gerçek kimlik ancak istenince açılır. 1 GeV/c'nin altındaki kaonlarda kütle 0,49 GeV/c² çevresinde çıkar ve uçuş süresi yalnız K'ya uyar. "
            "İki kaonu seçip türünü K yapınca değişmez kütle φ'nin kütlesini (1,019 GeV/c²) verir.",
            "The window shows, for every particle, the measured charge, momentum, speed (β), the mass from p and β measured separately, the calorimeter "
            "energy and where it stopped; the true identity shows only when asked. Kaons below 1 GeV/c come out near 0.49 GeV/c², and the time of flight "
            "fits only K. Pick the two kaons and guess K for both: the invariant mass gives the mass of the φ (1.019 GeV/c²)."),
           ("Momentum büyüdükçe β 1'e yaklaşır. Pion ile kaonun 1,1 m'deki uçuş süresi farkı kaç GeV/c'nin üstünde 80 ps'lik çözünürlüğün üç katından "
            "küçük kalır? Δt = L (m_K² − m_π²) / (2 p² c) ile hesaplayın ve pencerede “π, K ve p'yi ayırt edemiyor” yazan izlerle karşılaştırın.",
            "As the momentum grows, β comes close to 1. Above which momentum is the difference in time of flight of a pion and a kaon over 1.1 m smaller "
            "than three times the 80 ps resolution? Work it out with Δt = L (m_K² − m_π²) / (2 p² c) and compare it with the tracks for which the "
            "window says “cannot tell π, K and p apart”."),
           ("Yaklaşık 1,3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1,31 GeV/c. Kaon ile proton 2,2 GeV/c'ye kadar ayrılır. Daha yüksek momentumda "
            "deneyler iyonlaşma kaybı (dE/dx), Çerenkov ya da geçiş ışıması dedektörleri kullanır; uçuş süresi tek başına yetmez.",
            "About 1.3 GeV/c: p = √(L (m_K² − m_π²) / (2c · 3σt)) = 1.31 GeV/c. Kaons and protons can be told apart up to 2.2 GeV/c. At higher momentum, "
            "experiments use energy loss (dE/dx), Cherenkov or transition-radiation detectors; the time of flight alone is not enough."),
           ("Uçuş yolu demet hattından hesaplanır, zaman çözünürlüğü sabit ve kuyruksuzdur; dE/dx ölçümü yoktur. Hadronik kalorimetre %100/√E "
            "çözünürlükle alınır; yeniden yapılandırma hatası ve üst üste binen çarpışma yoktur.",
            "The flight path is taken from the beam line, the time resolution is fixed and has no tails, and there is no dE/dx measurement. The hadronic "
            "calorimeter has a resolution of 100 %/√E; there are no reconstruction errors and no pile-up."),
           seed=2026, check=_tof),
    Guided("fodo", "ring", None, {"beam": "p", "p_gev": "7", "cells": "24", "cell_m": "10", "focal": "4"},
           ("FODO halkası: kararlılık sınırı", "FODO ring: the stability limit"),
           ("Odaklayan ve dağıtan mercekler arasındaki dengenin demeti nasıl tuttuğunu ve nerede tutamadığını bulmak.",
            "Find how the balance of focusing and defocusing lenses holds the beam, and where it no longer can."),
           ("Parçacık proton, momentum 7 GeV/c, 24 hücre, hücre boyu 10 m, odak uzaklığı 4 m; öbür alanlar varsayılan.",
            "Particle proton, momentum 7 GeV/c, 24 cells, cell length 10 m, focal length 4 m; the other fields at their default."),
           ("Demet halkada döner ve boyutu sınırlı kalır. Hücre başına faz ilerlemesi μ = 2 arcsin(L / 4f) = 77,4°.",
            "The beam goes round and its size stays bounded. The phase advance per cell μ = 2 arcsin(L / 4f) = 77.4°."),
           ("Odak uzaklığını adım adım azaltın. Hangi değerin altında program halkayı kararsız bulur? Bunu hücre boyuyla ilişkilendirin.",
            "Lower the focal length step by step. Below which value does the program find the ring unstable? Relate it to the cell length."),
           ("f < L/4 = 2,5 m olunca: μ 180°'ye ulaşır, |iz(M)| > 2 olur ve demet büyüyerek kaybolur. 2,51 m kararlı, 2,49 m kararsız.",
            "Once f < L/4 = 2.5 m: μ reaches 180°, |trace(M)| > 2 and the beam grows until it is lost. 2.51 m is stable, 2.49 m is not."),
           ("İnce mercek yaklaşımı ve doğrusal optik; sekstupol ve ışımanın dışında doğrusal olmayan etkiler, hatalar ve bağlaşım yoktur.",
            "Thin lenses and linear optics; apart from the sextupoles and radiation there are no non-linear effects, errors or coupling."),
           seed=2026, check=_fodo),
    Guided("undulator", "light", "undulator", {"e_gev": "3", "period": "18", "k": "1.8"},
           ("Ondülatör: hangi enerjide ışık verir?", "Undulator: at what energy does it shine?"),
           ("Ondülatörün ilk harmonik enerjisini hesaplamak ve K parametresinin rengi nasıl değiştirdiğini görmek.",
            "Calculate the energy of the first harmonic of an undulator and see how the parameter K changes its colour."),
           ("Kaynak: ondülatör; elektron enerjisi 3 GeV, periyot 18 mm, K = 1,8; öbür alanlar varsayılan (MAX IV benzeri).",
            "Light source: undulator; electron energy 3 GeV, period 18 mm, K = 1.8; the other fields at their default (like MAX IV)."),
           ("Spektrumda tek sayılı harmonikler görünür. İlk harmonik λ1 = λu (1 + K²/2) / 2γ² = 0,684 nm, yani 1,81 keV.",
            "The spectrum shows the odd harmonics. The first harmonic λ1 = λu (1 + K²/2) / 2γ² = 0.684 nm, that is 1.81 keV."),
           ("K'yı 1,0'a indirin (mıknatıs aralığını açmak gibi). İlk harmonik enerjisi kaç keV olur?",
            "Lower K to 1.0 (like opening the magnet gap). What is the energy of the first harmonic now?"),
           ("3,17 keV: enerji 1 / (1 + K²/2) ile orantılı, 1,81 × 2,62 / 1,5. Işın hatlarında enerji böyle ayarlanır.",
            "3.17 keV: the energy goes with 1 / (1 + K²/2), 1.81 × 2.62 / 1.5. This is how beamlines tune their energy."),
           ("Alan sinüs biçiminde ve kusursuz alınır; faz hataları, alanın uçları ve enerji yayılmasının tüm etkisi yaklaşık hesaplanır.",
            "The field is a perfect sine; phase errors, the ends of the field and the full effect of the energy spread are approximate."),
           check=_undulator),
    Guided("knock", "crystal", None, {"metal": "Cu", "beam": "e-", "beam_mev": "1 MeV"},
           ("Kristale çarpma: elektron bir atomu yerinden oynatabilir mi?", "Crystal hit: can an electron move an atom?"),
           ("Hızlı bir elektronun bakır atomuna verebileceği en büyük enerjiyi bulmak ve yer değiştirme eşiğiyle karşılaştırmak.",
            "Find the largest energy that a fast electron can give a copper atom, and compare it with the displacement threshold."),
           ("Metal Cu; parçacık elektron, enerji 1 MeV. Bu hesap benzetimi başlatmadan, formun altında görünür.",
            "Metal Cu; particle electron, energy 1 MeV. This calculation shows under the form without starting the simulation."),
           ("Form altındaki satır: 1 MeV elektron bu atoma en çok 68 eV verebilir (Tmax = 2E(E + 2mc²) / Mc²). Bu, bakırın en düşük yer değiştirme "
            "eşiğinin (yaklaşık 19 eV, <100> yönünde) üstünde.",
            "The line under the form: a 1 MeV electron can give this atom at most 68 eV (Tmax = 2E(E + 2mc²) / Mc²). That is above copper's lowest "
            "displacement threshold (about 19 eV, along <100>)."),
           ("Eşik 19 eV ise elektronun en az kaç MeV olması gerekir? Enerji alanını değiştirerek bulun.",
            "If the threshold is 19 eV, how many MeV does the electron need at least? Find it by changing the energy field."),
           ("Yaklaşık 0,40 MeV. Elektron mikroskoplarında hasarın belli bir hızlandırma geriliminin üstünde başlaması bundandır.",
            "About 0.40 MeV. This is why damage in electron microscopes starts above a certain accelerating voltage."),
           ("Tmax yalnız iki cisim çarpışması; eşik yöne ve sıcaklığa bağlıdır (dpa hesaplarında yön ortalaması olarak 30 eV kullanılır). Kristal "
            "benzetimi EMT potansiyeli, küçük hücre ve birkaç ps ile çalışır; elektronik durdurma yoktur.",
            "Tmax is a two-body collision only; the threshold depends on direction and temperature (dpa numbers use 30 eV, an average over "
            "directions). The crystal simulation uses the EMT potential, a small cell and a few ps; there is no electronic stopping."),
           seed=2026, check=_knock),
    Guided("kurie", "decay", "beta", {"parent": "P-32", "level": "0", "branch": "100", "shape": "allowed", "events": "200000", "fwhm": "0", "threshold": "0",
                                      "lo": "", "hi": "", "fermi": "rel"},
           ("Beta spektrumu: P-32'nin uç noktası ve log ft", "Beta spectrum: the end point and log ft of P-32"),
           ("P-32 spektrumundan Kurie çizimiyle uç nokta enerjisini ölçmek, kütlelerden gelen Q ile karşılaştırmak ve log ft'yi ENSDF değeriyle sınamak.",
            "Measure the end-point energy from the P-32 spectrum with a Kurie plot, compare it with Q from the masses and test log ft against the ENSDF value."),
           ("Tür: beta spektrumu; ana çekirdek P-32, düzey 0 keV, dal %100, izinli şekil, 200000 olay, çözünürlük (FWHM) 0 keV, eşik 0 keV, Kurie aralığı "
            "kendiliğinden, göreli Fermi fonksiyonu; tohum 2026.",
            "Kind: beta spectrum; parent P-32, level 0 keV, branch 100 %, allowed shape, 200000 events, resolution (FWHM) 0 keV, threshold 0 keV, Kurie range "
            "automatic, relativistic Fermi function; seed 2026."),
           ("Spektrum süreklidir: elektron enerjisi sıfırdan uç noktaya kadar yayılır, ortalaması 695 keV, yani Q'nun yalnız %41'i; gerisini nötrino "
            "götürür. Kurie çizimi düz bir doğrudur; enerji eksenini Q ≈ 1708 ± 2 keV'de keser (kütlelerden 1710,66 keV). log ft = 7,90, ENSDF ile aynı.",
            "The spectrum is continuous: the electron energy spreads from zero to the end point, with a mean of 695 keV, only 41 % of Q; the neutrino takes "
            "the rest. The Kurie plot is a straight line; it crosses the energy axis at Q ≈ 1708 ± 2 keV (1710.66 keV from the masses). log ft = 7.90, the "
            "same as ENSDF."),
           ("Çözünürlüğü 50 keV'e, eşiği 100 keV'e çıkarıp yeniden başlatın. Kurie doğrusu nerede eğrilir? Uç nokta değişir mi?",
            "Raise the resolution to 50 keV and the threshold to 100 keV and start again. Where does the Kurie line bend? Does the end point change?"),
           ("Doğru uç noktanın yakınında kuyruk yapar (çözünürlük olayları Q'nun ötesine taşır) ve eşiğin altında kopar. Program doğruyu ortadaki aralıkta "
            "(Q'nun %15'i ile %85'i arası) uyarladığı için Q yine birkaç keV içinde, istatistik hatası kadar doğru çıkar. Kurie uyarlaması bu yüzden uç "
            "noktadan ve eşikten uzak bir aralıkta yapılır.",
            "The line makes a tail near the end point (the resolution carries events beyond Q) and breaks off below the threshold. The program fits the line "
            "in the middle range (15 % to 85 % of Q), so Q still comes out within a few keV, as accurate as the statistical error. This is why a Kurie fit "
            "is made in a range away from the end point and the threshold."),
           ("İzinli şekilde şekil faktörü 1'dir; sonlu çekirdek boyutu, atom elektronlarının perdelemesi ve radyatif düzeltmeler yoktur. Dedektör yalnız "
            "Gauss çözünürlüğü ve keskin bir eşikle temsil edilir; geri saçılma ve kaynak kalınlığı yoktur.",
            "The allowed shape factor is 1; there is no finite nuclear size, no screening by the atomic electrons and no radiative correction. The detector "
            "is only a Gaussian resolution and a sharp threshold; there is no backscattering and no source thickness."),
           seed=2026, check=_kurie),
    Guided("weisskopf", "decay", "gamma", {"case": "Sm-152", "a": "152", "egamma": "121.78", "mult": "E2", "half": "1.403 ns", "alpha": "1.145", "gbranch": "100"},
           ("Gama geçişi: Sm-152'nin 2⁺ düzeyi neden bu kadar hızlı?", "Gamma transition: why is the 2⁺ level of Sm-152 so fast?"),
           ("121,78 keV'lik E2 geçişinin ölçülen kısmi γ yarı ömrünü tek parçacık (Weisskopf) tahminiyle karşılaştırmak ve B(E2)'yi Weisskopf biriminde bulmak.",
            "Compare the measured partial γ half-life of the 121.78 keV E2 transition with the single-particle (Weisskopf) estimate and find B(E2) in "
            "Weisskopf units."),
           ("Tür: gama geçişi; örnek Sm-152, A = 152, E = 121,78 keV, çok kutupluluk E2, düzeyin yarı ömrü 1,403 ns, iç dönüşüm katsayısı 1,145, γ dalı %100.",
            "Kind: gamma transition; case Sm-152, A = 152, E = 121.78 keV, multipolarity E2, half-life of the level 1.403 ns, internal conversion "
            "coefficient 1.145, γ branch 100 %."),
           ("Weisskopf tahmini T½(γ) ≈ 438 ns verir. Düzey 1,403 ns'de bozunur ve bozunmaların yarısından fazlası iç dönüşüm elektronudur; fotonun kısmi "
            "yarı ömrü 3,01 ns. Oran 0,0069: geçiş tek parçacık tahmininden yaklaşık 146 kat hızlıdır (ENSDF B(E2) = 144 W.u.). Bu, birçok nükleonun "
            "birlikte hareket ettiği deforme, dönen bir çekirdeğin işaretidir.",
            "The Weisskopf estimate gives T½(γ) ≈ 438 ns. The level decays in 1.403 ns and more than half of the decays are internal conversion electrons; "
            "the partial half-life of the photon is 3.01 ns. The ratio is 0.0069: the transition is about 146 times faster than the single-particle "
            "estimate (ENSDF B(E2) = 144 W.u.). This is the mark of a deformed, rotating nucleus in which many nucleons move together."),
           ("Örneği Fe-57'ye (14,4 keV, M1) çevirin. Bu geçiş tahminden hızlı mı, yavaş mı? Fotonların yüzde kaçı çıkar?",
            "Switch the case to Fe-57 (14.4 keV, M1). Is this transition faster or slower than the estimate? What percentage of the decays give a photon?"),
           ("Yaklaşık 230 kat yavaş (B ≈ 0,0044 W.u.): ölçülen M1 geçişleri çoğu zaman tek parçacık tahmininden yavaştır, çünkü düzeylerin dalga "
            "fonksiyonları tek bir nükleonun basit geçişi değildir. Düzey çoğunlukla iç dönüşümle bozunur (α = 8,56): bozunmaların yalnız 1/(1 + α) ≈ %10'u "
            "foton verir. Mössbauer spektroskopisinde kullanılan foton budur.",
            "About 230 times slower (B ≈ 0.0044 W.u.): measured M1 transitions are often slower than the single-particle estimate, because the wave "
            "functions of the levels are not a simple transition of one nucleon. The level decays mostly by internal conversion (α = 8.56): only "
            "1/(1 + α) ≈ 10 % of the decays give a photon. This is the photon used in Mössbauer spectroscopy."),
           ("Weisskopf tahmini tek bir nükleonun geçişi içindir (R = 1,2 A^(1/3) fm, radyal integral sabit) ve yalnız büyüklük mertebesi verir. Karışık "
            "çok kutupluluk (M1 + E2) hesaba girmez; iç dönüşüm katsayısı hesaplanmaz, ENSDF'den alınır.",
            "The Weisskopf estimate is for one nucleon (R = 1.2 A^(1/3) fm, constant radial integral) and gives only an order of magnitude. Mixed "
            "multipolarity (M1 + E2) is left out; the internal conversion coefficient is not calculated but taken from ENSDF."),
           check=_weisskopf),
    Guided("gspec", "decay", "gspec", {"gsource": "Cs-137", "detector": "nai", "distance": "10", "activity": "37", "live": "600", "yscale": "log"},
           ("Gama spektrumu: NaI mı, HPGe mi?", "Gamma spectrum: NaI or HPGe?"),
           ("Cs-137'nin 662 keV çizgisini bir NaI(Tl) ve bir HPGe dedektörle ölçmek; tepe, Compton kenarı, çözünürlük ve tam enerji verimini karşılaştırmak.",
            "Measure the 662 keV line of Cs-137 with a NaI(Tl) and an HPGe detector; compare the peak, the Compton edge, the resolution and the full-energy "
            "efficiency."),
           ("Tür: gama spektrumu; kaynak Cs-137, dedektör NaI(Tl) 3″×3″, uzaklık 10 cm, aktiflik 37 kBq, süre 600 s, logaritmik eksen; tohum 2026.",
            "Kind: gamma spectrum; source Cs-137, detector NaI(Tl) 3″×3″, distance 10 cm, activity 37 kBq, live time 600 s, logarithmic axis; seed 2026."),
           ("662 keV'de bir tepe (FWHM yaklaşık 46 keV, %7), altında düz bir Compton sürekliliği ve 477 keV'de Compton kenarı; 32 keV'de baryum X-ışınları. "
            "Tam enerji verimi yaklaşık 1,1·10⁻²: kristale giren 662 keV fotonlarının üçte birinden fazlası bütün enerjisini bırakır.",
            "A peak at 662 keV (FWHM about 46 keV, 7 %), a flat Compton continuum below it and the Compton edge at 477 keV; barium X-rays at 32 keV. The "
            "full-energy efficiency is about 1.1·10⁻²: more than a third of the 662 keV photons that enter the crystal leave all their energy."),
           ("Dedektörü HPGe yapıp yeniden başlatın. Tepenin genişliği ve tam enerji verimi nasıl değişir? Hangi işte hangisini seçersiniz?",
            "Switch the detector to HPGe and start again. How do the width of the peak and the full-energy efficiency change? Which one would you choose "
            "for which job?"),
           ("Tepe yaklaşık 33 kat daralır (FWHM 46 keV'den 1,4 keV'e), verim yarıya iner (yaklaşık 5·10⁻³): germanyum kristali daha küçük ve atom numarası "
            "daha düşük. Birbirine yakın çizgileri ayırmak, bilinmeyen bir kaynağı tanımak için HPGe; yüksek verim, oda sıcaklığı ve düşük fiyat için NaI.",
            "The peak gets about 33 times narrower (FWHM from 46 keV to 1.4 keV), the efficiency halves (about 5·10⁻³): the germanium crystal is smaller "
            "and of lower atomic number. HPGe to separate close lines and to identify an unknown source; NaI for high efficiency, room temperature and a "
            "low price."),
           ("Kristal çıplaktır: kutu, yansıtıcı, ölü katman ve koaksiyel HPGe'nin iç boşluğu yoktur; zırh ve geri saçılma tepesi yoktur. Elektronlar enerjisini "
            "doğduğu yerde bırakır (kaçış ve frenleme ışıması yok). Çözünürlük için tipik veri sayfası değerleri seçilmiştir. Bu yüzden verimler gerçek "
            "dedektörden yüksek çıkar (3″×3″ NaI, 25 cm, 1332 keV: model 1,38·10⁻³, IEEE 325 değeri 1,2·10⁻³, oran 1,15).",
            "The crystal is bare: no can, reflector, dead layer or core hole of a coaxial HPGe; no shield and no backscatter peak. Electrons leave their "
            "energy where they are made (no escape, no bremsstrahlung). Typical data-sheet values are chosen for the resolution. The efficiencies are "
            "therefore higher than those of a real detector (3″×3″ NaI, 25 cm, 1332 keV: model 1.38·10⁻³, IEEE 325 value 1.2·10⁻³, ratio 1.15)."),
           seed=2026, check=_gspec),
    Guided("carbon", "scatter", "mott", {"target": "C-12", "e_mev": "420", "model": "auto", "th_lo": "20", "th_hi": "120"},
           ("Elektron saçılması: karbon çekirdeğinin boyutu", "Electron scattering: the size of the carbon nucleus"),
           ("420 MeV elektronların karbon çekirdeğinden saçılmasında tesir kesitinin açıyla nasıl düştüğünü ve çekirdeğin boyutunun kırınım çukurunu "
            "nereye koyduğunu görmek.",
            "See how the cross section of 420 MeV electrons scattered by carbon nuclei falls with angle, and where the size of the nucleus puts the "
            "diffraction minimum."),
           ("Tür: Mott saçılması ve form faktörü; hedef C-12, 420 MeV, yük dağılımı kendiliğinden (harmonik salınıcı), açılar 20°–120°.",
            "Kind: Mott scattering and form factor; target C-12, 420 MeV, charge distribution automatic (harmonic oscillator), angles 20°–120°."),
           ("Tesir kesiti 20°'den 120°'ye on mertebe düşer; Mott eğrisinden ayrılıp yaklaşık 50°'de bir çukur yapar (q = 1,79 fm⁻¹). 60°'de "
            "σ/σ_Mott = |F|² yaklaşık 3·10⁻⁴: elektronların gördüğü yük noktasal değil, 2,47 fm'lik bir buluttur.",
            "The cross section falls by ten orders of magnitude from 20° to 120°; it leaves the Mott curve and makes a minimum at about 50° "
            "(q = 1.79 fm⁻¹). At 60° σ/σ_Mott = |F|² is about 3·10⁻⁴: the charge the electrons see is not a point but a cloud of 2.47 fm."),
           ("Hedefi Ca-40, sonra Pb-208 yapın (enerji aynı). Çukur hangi açıya gider, neden?",
            "Set the target to Ca-40, then to Pb-208 (same energy). To which angle does the minimum move, and why?"),
           ("Ca-40'ta yaklaşık 31°'ye, Pb-208'de 18°'ye iner. Çukur form faktörünün ilk sıfırındadır ve q₀ çekirdeğin yarıçapıyla ters orantılıdır "
            "(düzgün kürede q₀R = 4,49): büyük çekirdek küçük açıda kırınım yapar, ışığın küçük delikte değil büyük delikte dar kırınması gibi. "
            "Yarıçap yaklaşık R = r₀A^(1/3), r₀ ≈ 1,2 fm büyür.",
            "It moves to about 31° for Ca-40 and to 18° for Pb-208. The minimum sits at the first zero of the form factor, and q₀ is inversely "
            "proportional to the radius of the nucleus (for a uniform sphere q₀R = 4.49): a large nucleus diffracts at a small angle, as light "
            "diffracts narrowly through a wide hole. The radius grows as about R = r₀A^(1/3), r₀ ≈ 1.2 fm."),
           ("Birinci Born yaklaşımıdır: elektron dalgaları çekirdeğin alanında bükülmez. Ağır çekirdeklerde gerçek ölçümde çukurlar dolar ve biraz "
            "kayar. Işınımsal düzeltmeler ve dedektörün açı çözünürlüğü yoktur. Yük dağılımı ölçülen rms yarıçapa ayarlı basit bir modeldir.",
            "It is the first Born approximation: the electron waves are not bent in the field of the nucleus. For heavy nuclei the minima fill in "
            "and move a little in a real measurement. There are no radiative corrections and no angular resolution of a detector. The charge "
            "distribution is a simple model set to the measured rms radius."),
           check=_carbon),
    Guided("dune", "neutrino", "three", {"preset": "dune", "initial": "mu", "anti": "nu", "ordering": "normal", "delta": "177", "l_km": "1300", "e_gev": "2.5",
                                         "rho": "2.848", "width": "0"},
           ("Nötrino salınımı: DUNE'da kütle sıralaması", "Neutrino oscillation: the mass ordering at DUNE"),
           ("1300 km uzaktaki bir dedektörde müon nötrinolarının ne kadarının elektron nötrinosu olarak göründüğünü bulmak; maddenin ve kütle "
            "sıralamasının bu olasılığı nasıl değiştirdiğini görmek.",
            "Find how many of the muon neutrinos show up as electron neutrinos in a detector 1300 km away; see how matter and the mass ordering change "
            "that probability."),
           ("Tür: üç tat (NuFIT 6.0); düzen DUNE, başlangıç tadı müon, nötrino, normal sıralama, δ = 177°, 1300 km, 2,5 GeV, yoğunluk 2,848 g/cm³, "
            "çözünürlük 0.",
            "Kind: three flavours (NuFIT 6.0); set-up DUNE, initial flavour muon, neutrino, normal ordering, δ = 177°, 1300 km, 2.5 GeV, density "
            "2.848 g/cm³, resolution 0."),
           ("P(νμ→νe) yaklaşık 0,072: yüz müon nötrinosundan yedisi elektron nötrinosu olarak gelir; boşlukta bu 0,049 olurdu. Karşı nötrinolarda "
            "0,029. Δm²₃₁ teriminin ilk doruğu bu uzaklıkta 2,66 GeV'de; DUNE'un demeti bu enerjiye göre seçilmiştir.",
            "P(νμ→νe) is about 0.072: seven of a hundred muon neutrinos arrive as electron neutrinos; in vacuum it would be 0.049. For antineutrinos "
            "0.029. The first maximum of the Δm²₃₁ term is at 2.66 GeV for this distance; DUNE's beam is chosen for this energy."),
           ("Kütle sıralamasını ters yapın (δ 285° olur) ve yeniden başlatın. Nötrino ve karşı nötrino olasılıkları nasıl değişir? DUNE sıralamayı neden "
            "ölçebilir?",
            "Switch the mass ordering to inverted (δ becomes 285°) and start again. How do the neutrino and antineutrino probabilities change? Why can "
            "DUNE measure the ordering?"),
           ("Nötrinoda 0,072'den 0,039'a düşer, karşı nötrinoda 0,029'dan 0,058'e çıkar. Yerkabuğunun elektronları elektron nötrinolarına ek bir "
            "potansiyel verir: normal sıralamada nötrino olasılığını, ters sıralamada karşı nötrino olasılığını büyütür. Etki uzaklık ve enerjiyle "
            "büyür; 1300 km'de CP fazının etkisinden ayrılacak kadar büyüktür.",
            "For neutrinos it falls from 0.072 to 0.039, for antineutrinos it rises from 0.029 to 0.058. The electrons of the Earth's crust give electron "
            "neutrinos an extra potential: in the normal ordering it raises the neutrino probability, in the inverted one the antineutrino probability. "
            "The effect grows with distance and energy; at 1300 km it is large enough to be told apart from the effect of the CP phase."),
           ("Yoğunluk yol boyunca sabittir (gerçekte kabuk katmanları vardır, fark küçüktür); demetin enerji dağılımı, akı, tesir kesitleri ve dedektör "
            "verimi yoktur, bunlar olasılıklardır. Parametreler NuFIT 6.0'ın en iyi değerleridir, belirsizlikleri hesaba girmez; θ₂₃'ün sekizi ve "
            "δ hâlâ iyi bilinmez.",
            "The density is constant along the way (in reality the crust has layers; the difference is small); there is no energy spread of the beam, no "
            "flux, cross sections or detector efficiency: these are probabilities. The parameters are the best values of NuFIT 6.0, their uncertainties "
            "are not included; the octant of θ₂₃ and δ are still poorly known."),
           check=_dune),
    Guided("turna", "design", "tracking", {"b_t": "2", "sig_pix": "10", "sig_strip": "25", "x_layer": "1", "n_strip": "6", "r_out": "1", "eta": "0"},
           ("Dedektör tasarımı: TURNA'nın momentum çözünürlüğü", "Detector design: the momentum resolution of TURNA"),
           ("TURNA izleyicisinin momentum çözünürlüğünü isabet hatalarından ve çoklu saçılmadan hesaplamak; manyetik alanın onu nasıl değiştirdiğini görmek.",
            "Work out the momentum resolution of the TURNA tracker from the hit errors and from multiple scattering; see how the magnetic field changes it."),
           ("Tür: izleyici; B = 2 T, nokta çözünürlüğü piksel 10 µm, şerit 25 µm, katman başına %1 X₀, 6 şerit katmanı, dış yarıçap 1 m, η = 0.",
            "Kind: tracker; B = 2 T, point resolution pixel 10 µm, strip 25 µm, 1 % X₀ per layer, 6 strip layers, outer radius 1 m, η = 0."),
           ("σ(pT)/pT = a·pT ⊕ b, a ≈ 2,6·10⁻⁴ /GeV, b ≈ %0,61. Düşük momentumda çoklu saçılma, yüksek momentumda isabet hataları baskındır; "
            "ikisi yaklaşık 23 GeV/c'de eşitlenir. 100 GeV/c'de çözünürlük %2,7, çarpma parametresi 8,3 µm.",
            "σ(pT)/pT = a·pT ⊕ b, a ≈ 2.6·10⁻⁴ /GeV, b ≈ 0.61 %. At low momentum multiple scattering dominates, at high momentum the hit errors; "
            "the two are equal at about 23 GeV/c. At 100 GeV/c the resolution is 2.7 %, the impact parameter 8.3 µm."),
           ("Alanı 1 T yapın. 100 GeV/c'deki çözünürlük ne olur? Sonra alanı 2 T'ye getirip dış yarıçapı 1,5 m yapın: hangisi daha çok kazandırır?",
            "Set the field to 1 T. What is the resolution at 100 GeV/c? Then go back to 2 T and make the outer radius 1.5 m: which gains more?"),
           ("1 T'de %5,4: iki katı, çünkü eğrilik κ = 0,3·B/pT alanla orantılıdır, hatası ise alana bağlı değildir. Kol uzunluğu L'yi büyütmek a'yı "
            "yaklaşık 1/L² ile küçültür: 1,5 m'de çözünürlük %1,3'e iner, alanı 3 T yapmak ise yalnız %1,8'e indirir. Büyük yarıçap aynı oranda "
            "güçlü alandan daha çok kazandırır; bedeli kalorimetrenin ve bobinin büyümesidir.",
            "5.4 % at 1 T, twice as much, because the curvature κ = 0.3·B/pT grows with the field while its error does not. A longer lever "
            "arm L shrinks a roughly as 1/L²: at 1.5 m the resolution falls to 1.3 %, while 3 T only takes it to 1.8 %. A larger radius gains more than "
            "the same factor in field; the price is a larger calorimeter and coil."),
           ("İzleyici yalnız namlu katmanlarıdır (uç kapaklar yoktur), katmanlar ince ve tekdüzedir, η = 1,6'ya kadar. Çoklu saçılma Gauss'tur "
            "(PDG θ₀), enerji kaybı ve alan düzensizliği yoktur; hizalama hataları ve hiç isabet kaybı yoktur. TURNA gerçek bir dedektör değildir.",
            "The tracker is barrel layers only (no end caps), thin and uniform, up to η = 1.6. Multiple scattering is Gaussian (PDG θ₀); no energy loss, "
            "no field non-uniformity; no misalignment and no lost hits. TURNA is not a real detector."),
           check=_turna),
    Guided("linac", "linac", "rf", {"w_inj": "30", "n_cav": "4", "e_acc": "10", "phase": "0", "sigma_ps": "2", "spread_kev": "10", "count": "1000"},
           ("Linak: kovuk fazı ve enerji kazancı", "Linac: cavity phase and energy gain"),
           ("Süperiletken bir linakın çıkış enerjisini kovuk sayısı, alan ve fazdan hesaplamak; yavaş elektronların neden başka bir fazda en çok kazandığını görmek.",
            "Work out the energy out of a superconducting linac from the number of cavities, the field and the phase; see why slow electrons gain most at another phase."),
           ("Deney: RF kovukları; giriş 30 MeV, 4 kovuk, 10 MV/m, faz 0, σt 2 ps, σE 10 keV, 1000 makroparçacık (TARLA'nın 4 kovuğu ve alanı).",
            "Experiment: RF cavities; in 30 MeV, 4 cavities, 10 MV/m, phase 0, σt 2 ps, σE 10 keV, 1000 macroparticles (TARLA's 4 cavities and field)."),
           ("Çıkış 71,51 MeV: kazanç N·E·L·cos φ = 4 × 10 × 1,038 = 41,51 MeV. Bir kovukta kazanç grafiğinde iki eğri üst üste: 30 MeV'de elektron "
            "neredeyse ışık hızında (β = 0,99986). Enerji yayılımı yaklaşık 13 keV: demetin ±2 ps'si fazda ±0,9°.",
            "Out 71.51 MeV: the gain N·E·L·cos φ = 4 × 10 × 1.038 = 41.51 MeV. In the chart of the gain in one cavity the two curves lie on top of "
            "each other: at 30 MeV the electron moves at nearly the speed of light (β = 0.99986). Energy spread about 13 keV: ±2 ps of the bunch is ±0.9° of phase."),
           ("Fazı −30° yapın: kazanç ne olur? Sonra fazı 0'a getirip giriş enerjisini 0,25 MeV yapın (TARLA'nın elektron tabancası). Birinci kovukta en "
            "çok kazanç kaç derecede?",
            "Set the phase to −30°: what is the gain? Then go back to phase 0 and set the energy in to 0.25 MeV (TARLA's electron gun). At how many "
            "degrees is the gain largest in the first cavity?"),
           ("−30°'de 35,95 MeV = 41,51 × cos 30°; yayılım yaklaşık 340 keV'e çıkar, çünkü tepeden uzakta kazanç zamana bağlıdır (demet sıkıştırmada bu "
            "cıvıltı kullanılır). 0,25 MeV'de en çok kazanç −36,3°'de: β = 0,74 olan elektron dalganın gerisinde kalır, bu yüzden kovuğa erken girmelidir; kazancı (10,22 MeV) ışık hızındaki elektronunkinden (10,38 MeV) azdır. "
            "Program her kovuğu bu tepeye ayarlar; çıkış 41,60 MeV olur. Sonraki kovuklarda elektron artık hızlıdır ve kayma küçülür.",
            "At −30° 35.95 MeV = 41.51 × cos 30°; the spread rises to about 340 keV, because away from the crest the gain depends on time (bunch "
            "compression uses this chirp). At 0.25 MeV the gain is largest at −36.3°: the electron with β = 0.74 falls behind the wave, so it must enter "
            "the cavity early, and it gains less (10.22 MeV) than an electron at the speed of light (10.38 MeV). The program sets each cavity to this crest; the energy out is 41.60 MeV. In the later cavities the electron is fast and the slip is small."),
           ("Alan ideal π kipi E₀ sin(πz/d) sin(ωt + φ), E₀ = 2E_acc: irislerde sıfır, hücre ortalarında en büyük; tek uzay harmoniği, uç hücrelerin ötesinde "
            "demet borusunda alan yok; uç hücre ayarı, kuplör, yüksek kipler, iz alanları ve uzay yükü (250 keV'de de) yoktur; kovuklar arasında boşluk ve "
            "enine hareket yoktur. İlk kovuktan önce demetleyici yoktur (TARLA'da tabancadan sonraki normal iletken demetleyiciler burada yok sayılır).",
            "The field is an ideal π mode E₀ sin(πz/d) sin(ωt + φ), E₀ = 2E_acc: zero at the irises, largest at the cell centres; one pure space harmonic, "
            "no field in the beam pipes beyond the end cells; no end-cell tuning, couplers, higher modes, wake fields or space charge (not even at 250 keV); "
            "no space between the cavities, no transverse motion. No buncher before the first cavity (TARLA's normal-conducting bunchers after the gun are left out here)."),
           seed=2026, check=_linac),
)


# ------------------------------------------------------------------------------------- prediction first, data for each student
PREDICT = {
    "turna": ("Manyetik alanı yarıya indirirseniz 100 GeV/c'lik bir izin momentum çözünürlüğü ne olur: aynı mı kalır, iki katına mı çıkar, dört katına mı?",
              "If you halve the magnetic field, what happens to the momentum resolution of a 100 GeV/c track: does it stay, double or grow four times?"),
    "rutherford": ("Kafa kafaya gelen bir alfa çekirdeğe ne kadar yaklaşır: birkaç fm mi, onlarca fm mi? Saçılan alfaların çoğu küçük açılara mı, büyük açılara mı gider?",
                   "How close does an alpha coming head on get to the nucleus: a few fm or tens of fm? Do most scattered alphas go to small angles or to large ones?"),
    "bragg": ("Protonlar enerjilerini suda nasıl bırakır: girişte mi, yol boyunca eşit mi, yolun sonunda mı? Kaç cm gider?",
              "How do protons leave their energy in water: at the entrance, evenly along the way, or at the end? How many cm do they go?"),
    "zpeak": ("İki müonun değişmez kütlesi histogramda hangi değerde tepe yapar? Tepe dar mı olur, geniş mi; genişliği ne belirler?",
              "At which value does the invariant mass of the two muons peak in the histogram? Is the peak narrow or wide, and what sets its width?"),
    "tof": ("Aynı momentumda pion, kaon ve proton 1,1 m'yi aynı sürede mi alır? Hangisi en geç gelir; momentum arttıkça fark büyür mü, küçülür mü?",
            "At the same momentum, do a pion, a kaon and a proton cover 1.1 m in the same time? Which arrives last, and does the difference grow or shrink with momentum?"),
    "fodo": ("Mercekler güçlendikçe (odak uzaklığı küçüldükçe) halka hep daha mı kararlı olur, yoksa bir sınır var mı?",
             "As the lenses get stronger (shorter focal length), does the ring always get more stable, or is there a limit?"),
    "linac": ("Elektron her kovukta aynı enerjiyi mi kazanır? 250 keV'lik yavaş bir elektron en çok kazancı, ışık hızındaki elektronla aynı fazda mı alır?",
              "Does the electron gain the same energy in every cavity? Does a slow 250 keV electron gain most at the same phase as one at the speed of light?"),
    "undulator": ("K büyüyünce ışığın foton enerjisi artar mı, azalır mı? Elektron enerjisi artınca ne olur?",
                  "When K grows, does the photon energy of the light go up or down? What happens when the electron energy grows?"),
    "knock": ("Bir elektron kendisinden on binlerce kat ağır bir bakır atomuna en çok kaç eV aktarabilir: 1 eV mi, 10 eV mi, 100 eV mi?",
              "How many eV at most can an electron give a copper atom tens of thousands of times heavier: 1 eV, 10 eV or 100 eV?"),
    "kurie": ("Beta elektronlarının hepsi aynı enerjiyle mi çıkar, yoksa enerjileri yayılır mı? Ortalama enerji uç nokta enerjisinin yarısından büyük mü, küçük mü?",
              "Do all beta electrons leave with the same energy, or is their energy spread? Is the mean energy above or below half the end-point energy?"),
    "gspec": ("662 keV'lik tepe NaI'de mi HPGe'de mi daha dar olur, kaç kat? Hangisi fotonların daha çoğunu tam enerjiyle sayar?",
              "Is the 662 keV peak narrower in NaI or in HPGe, and by how many times? Which one counts more of the photons at their full energy?"),
    "carbon": ("420 MeV elektronlar karbondan saçılırken tesir kesiti açıyla yalnız düzgünce mi düşer, yoksa bir yerde çukur yapar mı? Çekirdek büyüyünce ne olur?",
               "When 420 MeV electrons scatter off carbon, does the cross section only fall smoothly with angle, or does it dip somewhere? What happens for a larger nucleus?"),
    "dune": ("1300 km'de müon nötrinolarının yüzde kaçı elektron nötrinosu olarak görünür: %1 mi, %10 mu, %50 mi? Yerin maddesi bunu değiştirir mi?",
             "At 1300 km, what share of the muon neutrinos shows up as electron neutrinos: 1 %, 10 % or 50 %? Does the matter of the Earth change it?"),
    "weisskopf": ("Deforme bir çekirdeğin 2⁺ düzeyinden gelen E2 geçişi, tek bir nükleonun geçişi için hesaplanan süreden daha mı hızlı, daha mı yavaş olur?",
                  "Is the E2 transition from the 2⁺ level of a deformed nucleus faster or slower than the time worked out for the transition of one nucleon?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_rutherford(rng):
    return {"target": _pick(rng, ("Au-197", "Pb-208", "Ag-107", "Sn-120", "Cu-63")), "e_lab": _pick(rng, ("4", "4.5", "5", "5.5", "6", "6.5", "7"))}


def _a_rutherford(f):
    from particle_lab import nuclear as N
    t = N.find(f["target"])
    r = N.Rutherford(2, 4, t.z, t.a, float(f["e_lab"]))
    return [(("en yakın yaklaşma, kafa kafaya", "closest approach, head on"), r.d, "fm"), (("temas uzaklığı", "contact distance"), r.contact, "fm"),
            (("yaklaşmanın temasa indiği alfa enerjisi", "alpha energy at which the approach reaches contact"), float(f["e_lab"]) * r.d / r.contact, "MeV")]


def _v_bragg(rng):
    e = int(_pick(rng, (100, 110, 120, 130, 140, 150, 160, 170, 180)))
    return {"energy": f"{e} MeV", "thickness": "20" if e <= 160 else "25"}


def _a_bragg(f):
    from particle_lab import matter as M
    e = float(f["energy"].split()[0])
    return [(("CSDA menzili, suda (tepe bunun hemen önünde)", "CSDA range in water (the peak lies just before it)"), M.csda_range(e, "p", "water"), "cm")]


def _v_zpeak(rng):
    return {"field": _pick(rng, ("1", "1.5", "2", "3"))}


def _a_zpeak(f):
    return [(("Z kütlesi (PDG)", "Z mass (PDG)"), 91.1876, "GeV"),
            (("tepenin genişliği (çeyrekler arası), programın kendi koşusu, tohum 2026", "width of the peak (interquartile), the program's own run, seed 2026"),
             _z_width(float(f["field"])), "GeV")]


_ZW: dict = {}


def _z_width(b):
    if b not in _ZW:
        from particle_lab import events as V
        m = V.Run(V.PROCESSES["z_mumu"], V.Detector(b=b), seed=2026).more(20000)[2]
        m = m[(m > 76) & (m < 106)]
        q75, q25 = np.percentile(m, [75, 25])
        _ZW[b] = float(q75 - q25)
    return _ZW[b]


def _a_tof(_f):
    from particle_lab import readout as R
    from particle_lab.particles import P
    m_pi, m_k, m_p = (P[k].mass * 1e-3 for k in ("pi+", "K+", "p"))
    return [(("π/K ayrımının bittiği momentum (3σ, 80 ps, 1,1 m)", "momentum where π/K separation ends (3σ, 80 ps, 1.1 m)"), R.tof_limit(m_pi, m_k), "GeV/c"),
            (("K/p için aynısı", "the same for K/p"), R.tof_limit(m_k, m_p), "GeV/c")]


def _v_fodo(rng):
    cell = int(_pick(rng, (8, 9, 10, 11, 12)))
    return {"cell_m": str(cell), "focal": f"{cell / 4 + float(_pick(rng, (1.0, 1.5, 2.0))):g}"}


def _a_fodo(f):
    cell, focal = float(f["cell_m"]), float(f["focal"])
    return [(("hücre başına faz ilerlemesi", "phase advance per cell"), float(np.degrees(2 * np.arcsin(cell / (4 * focal)))), "°"),
            (("kararlılığın bittiği odak uzaklığı, L/4", "focal length where stability ends, L/4"), cell / 4, "m")]


def _v_undulator(rng):
    return {"e_gev": _pick(rng, ("2", "2.5", "3", "3.5", "4")), "k": _pick(rng, ("1.2", "1.5", "1.8", "2", "2.4"))}


def _a_undulator(f):
    from particle_lab import light as L
    e = float(f["e_gev"])
    return [(("birinci harmonik", "first harmonic"), L.Undulator(e_gev=e, period=float(f["period"]) * 1e-3, k=float(f["k"])).energy(1), "keV"),
            (("K = 1,0 iken birinci harmonik", "first harmonic at K = 1.0"), L.Undulator(e_gev=e, period=float(f["period"]) * 1e-3, k=1.0).energy(1), "keV")]


def _v_linac(rng):
    return {"e_acc": _pick(rng, ("8", "9", "10", "11", "12"))}


def _a_linac(f):
    from particle_lab import linac as L
    import math
    e, n = float(f["e_acc"]), int(float(f["n_cav"]))
    return [(("30 MeV'den çıkış, tepede", "energy out from 30 MeV, on the crest"), 30 + L.gain_relativistic(n, e, 0.0), "MeV"),
            (("−30°'de kazanç", "gain at −30°"), L.gain_relativistic(n, e, -30.0), "MeV"),
            (("0,25 MeV'de 1. kovuğun tepesi", "crest of cavity 1 at 0.25 MeV"), math.degrees(L.crest_phase(0.25, e)[0]), "°")]


def _v_knock(rng):
    return {"beam_mev": _pick(rng, ("0.5 MeV", "0.75 MeV", "1 MeV", "1.5 MeV", "2 MeV"))}


def _a_knock(f):
    from scipy.optimize import brentq

    from particle_lab import crystal as X
    t = float(f["beam_mev"].split()[0])
    return [(("elektronun bir Cu atomuna verebileceği en büyük enerji", "largest energy the electron can give a Cu atom"), X.knock_on("e-", t, "Cu"), "eV"),
            (("19 eV için en düşük elektron enerjisi", "least electron energy for 19 eV"), brentq(lambda x: X.knock_on("e-", x, "Cu") - 19.0, 0.05, 5.0), "MeV")]


def _v_gspec(rng):
    return {"gsource": _pick(rng, ("Cs-137", "Co-60", "Na-22", "K-40")), "distance": _pick(rng, ("5", "10", "15", "20", "25"))}


def _a_gspec(f):
    from particle_lab import gammaspec as G
    lines = G.LINES[f["gsource"]]
    main = max(lines, key=lambda e: lines[e] if e != 511.0 else 0)
    return [(("ana çizginin Compton kenarı", "Compton edge of the main line"), float(G.compton_edge(main)), "keV"),
            (("ön yüzün katı açısı Ω/4π, NaI", "solid angle Ω/4π of the front face, NaI"), float(G.solid_angle_fraction(G.NAI, float(f["distance"]))), ""),
            (("ana çizgide FWHM, NaI (model)", "FWHM at the main line, NaI (model)"), float(G.fwhm(G.NAI, main)), "keV"),
            (("ana çizgide FWHM, HPGe (model)", "FWHM at the main line, HPGe (model)"), float(G.fwhm(G.HPGE, main)), "keV")]


def _v_kurie(rng):
    return {"parent": _pick(rng, ("P-32", "S-35", "Ca-45", "C-14")), "events": _pick(rng, ("100000", "200000", "400000"))}


def _a_kurie(f):
    from particle_lab import decay as D
    from particle_lab import nuclear as N
    nuc = N.find(f["parent"])
    q = N.q_decay(nuc, "B-") * 1000
    z = nuc.z + 1
    return [(("uç nokta Q, kütlelerden", "end point Q from the masses"), q, "keV"),
            (("ortalama elektron enerjisi", "mean electron energy"), D.mean_energy(q, z, nuc.a), "keV"),
            (("log ft", "log ft"), D.log_ft(q, z, nuc.a, nuc.half), "")]


def _v_weisskopf(rng):
    from particle_lab.gui_decay import CASES, fmt_t
    c = _pick(rng, tuple(CASES))
    _n, a, e, kind, L, half, alpha, br = CASES[c]
    return {"case": c, "a": str(a), "egamma": f"{e * 1000:g}", "mult": f"{kind}{L}", "half": fmt_t(half), "alpha": f"{alpha:g}", "gbranch": f"{100 * br:g}"}


def _a_weisskopf(f):
    from particle_lab import decay as D
    kind, L, a, e = f["mult"][0], int(f["mult"][1:]), int(f["a"]), float(f["egamma"]) / 1000
    part = D.gamma_partial_half(D.parse_half(f["half"]), float(f["alpha"]), float(f["gbranch"]) / 100)
    tw = np.log(2) / D.weisskopf(kind, L, a, e)
    return [(("Weisskopf T½(γ)", "Weisskopf T½(γ)"), tw, "s"), (("ölçülen kısmi γ yarı ömrü", "measured partial γ half-life"), part, "s"),
            (("B = T½(W) / T½(ölçülen)", "B = T½(W) / T½(measured)"), tw / part, "W.u.")]


def _v_carbon(rng):
    return {"target": _pick(rng, ("C-12", "O-16", "Ca-40", "Ni-58", "Sn-120", "Pb-208")), "e_mev": _pick(rng, ("300", "420", "500", "600"))}


def _a_carbon(f):
    q0, th = _min_angle(f["target"], float(f["e_mev"]))
    from particle_lab import scatter as S
    return [(("form faktörünün ilk sıfırı", "first zero of the form factor"), q0, "fm⁻¹"), (("kırınım çukurunun açısı", "angle of the diffraction minimum"), th, "°"),
            (("eşdeğer küre yarıçapı √(5/3)·r_rms", "equivalent sphere radius √(5/3)·r_rms"), S.sphere_radius(S.NUCLEI[f["target"]][3]), "fm")]


def _v_dune(rng):
    return {"delta": _pick(rng, ("-90", "0", "90", "177", "270")), "e_gev": _pick(rng, ("2", "2.5", "3"))}


def _a_dune(f):
    import math

    from particle_lab import neutrino as NU
    m = NU.Mixing.ordering("normal")
    m.delta_deg = float(f["delta"])
    e = float(f["e_gev"])
    p = lambda anti: float(NU.probabilities(m, "mu", 1300, e, 2.848, anti)[0])  # noqa: E731
    return [(("P(νμ→νe), normal sıralama, madde", "P(νμ→νe), normal ordering, matter"), p(False), ""),
            (("P(anti-νμ→anti-νe), aynı", "P(anti-νμ→anti-νe), the same"), p(True), ""),
            (("Δm²₃₁ teriminin ilk doruğu, 1300 km", "first maximum of the Δm²₃₁ term, 1300 km"), NU.K * m.dm31 * 1300 / (math.pi / 2), "GeV")]


def _v_turna(rng):
    return {"b_t": _pick(rng, ("1", "1.5", "3", "4")), "sig_strip": _pick(rng, ("15", "20", "30", "40"))}


def _a_turna(f):
    from particle_lab import design as D
    b = float(f["b_t"])
    L = D.turna(b=b, sig_strip=float(f["sig_strip"]))
    a, bb = D.resolution_terms(L, b)
    return [(("a (yalnız isabet hataları)", "a (hit errors alone)"), a, "/GeV"), (("b (yalnız çoklu saçılma)", "b (multiple scattering alone)"), 100 * bb, "%"),
            (("100 GeV/c'de σ(pT)/pT", "σ(pT)/pT at 100 GeV/c"), 100 * D.track_fit(L, 100.0, 0.0, b)[0], "%")]


VARIANT = {"rutherford": _v_rutherford, "bragg": _v_bragg, "zpeak": _v_zpeak, "fodo": _v_fodo, "undulator": _v_undulator, "linac": _v_linac, "knock": _v_knock, "kurie": _v_kurie, "gspec": _v_gspec,
           "weisskopf": _v_weisskopf, "dune": _v_dune, "carbon": _v_carbon, "turna": _v_turna}
ANSWERS = {"rutherford": _a_rutherford, "bragg": _a_bragg, "zpeak": _a_zpeak, "tof": _a_tof, "fodo": _a_fodo, "undulator": _a_undulator, "linac": _a_linac, "knock": _a_knock, "kurie": _a_kurie, "gspec": _a_gspec,
           "weisskopf": _a_weisskopf, "dune": _a_dune, "carbon": _a_carbon, "turna": _a_turna}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
