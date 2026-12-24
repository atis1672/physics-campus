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
           ("Demet halkada döner ve boyu sınırlı kalır. Hücre başına faz ilerlemesi μ = 2 arcsin(L / 4f) = 77,4°.",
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
           ("Kaynak: ondülatör; elektron enerjisi 3 GeV, periyot 18 mm, K = 1.8; öbür alanlar varsayılan (MAX IV benzeri).",
            "Light source: undulator; electron energy 3 GeV, period 18 mm, K = 1.8; the other fields at their default (like MAX IV)."),
           ("Spektrumda tek sayılı harmonikler görünür. İlk harmonik λ1 = λu (1 + K²/2) / 2γ² = 0,684 nm, yani 1,81 keV.",
            "The spectrum shows the odd harmonics. The first harmonic λ1 = λu (1 + K²/2) / 2γ² = 0.684 nm, that is 1.81 keV."),
           ("K'yı 1.0'a indirin (mıknatıs aralığını açmak gibi). İlk harmonik enerjisi kaç keV olur?",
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
           ("Metal Cu; parçacık elektron, enerji 1 MeV. Kristal benzetimi için isteğe bağlı ase kütüphanesi gerekir; bu hesap onsuz da görünür.",
            "Metal Cu; particle electron, energy 1 MeV. The crystal simulation needs the optional ase library; this calculation shows without it."),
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
            "götürür. Kurie çizimi düz bir doğrudur; enerji eksenini Q ≈ 1708 ± 2 keV'te keser (kütlelerden 1710,66 keV). log ft = 7,90, ENSDF ile aynı.",
            "The spectrum is continuous: the electron energy spreads from zero to the end point, with a mean of 695 keV, only 41 % of Q; the neutrino takes "
            "the rest. The Kurie plot is a straight line; it crosses the energy axis at Q ≈ 1708 ± 2 keV (1710.66 keV from the masses). log ft = 7.90, the "
            "same as ENSDF."),
           ("Çözünürlüğü 50 keV'e, eşiği 100 keV'e çıkarıp yeniden başlatın. Kurie doğrusu nerede eğrilir? Uç nokta değişir mi?",
            "Raise the resolution to 50 keV and the threshold to 100 keV and start again. Where does the Kurie line bend? Does the end point change?"),
           ("Doğru uç noktanın yakınında kuyruk yapar (çözünürlük olayları Q'nun ötesine taşır) ve eşiğin altında kopar. Program doğruyu ortadaki aralıkta "
            "(Q'nun %15'i ile %85'i arası) uydurduğu için Q yine birkaç keV içinde, istatistik hatası kadar doğru çıkar. Kurie uydurması bu yüzden uç "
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
           ("Tür: gama geçişi; örnek Sm-152, A = 152, E = 121.78 keV, çok kutupluluk E2, düzeyin yarı ömrü 1.403 ns, iç dönüşüm katsayısı 1.145, γ dalı %100.",
            "Kind: gamma transition; case Sm-152, A = 152, E = 121.78 keV, multipolarity E2, half-life of the level 1.403 ns, internal conversion "
            "coefficient 1.145, γ branch 100 %."),
           ("Weisskopf tahmini T½(γ) ≈ 438 ns verir. Düzey 1,403 ns'de bozunur ve bozunmaların yarısından fazlası iç dönüşüm elektronudur; fotonun kısmi "
            "yarı ömrü 3,01 ns. Oran 0,0069: geçiş tek parçacık tahmininden yaklaşık 146 kat hızlıdır (ENSDF B(E2) = 144 W.u.). Bu, birçok nükleonun "
            "birlikte hareket ettiği deforme, dönen bir çekirdeğin işaretidir.",
            "The Weisskopf estimate gives T½(γ) ≈ 438 ns. The level decays in 1.403 ns and more than half of the decays are internal conversion electrons; "
            "the partial half-life of the photon is 3.01 ns. The ratio is 0.0069: the transition is about 146 times faster than the single-particle "
            "estimate (ENSDF B(E2) = 144 W.u.). This is the mark of a deformed, rotating nucleus in which many nucleons move together."),
           ("Örneği Fe-57'ye (14.4 keV, M1) çevirin. Bu geçiş tahminden hızlı mı, yavaş mı? Fotonların yüzde kaçı çıkar?",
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
           ("Tür: gama spektrumu; kaynak Cs-137, dedektör NaI(Tl) 3″×3″, uzaklık 10 cm, etkinlik 37 kBq, süre 600 s, logaritmik eksen; tohum 2026.",
            "Kind: gamma spectrum; source Cs-137, detector NaI(Tl) 3″×3″, distance 10 cm, activity 37 kBq, live time 600 s, logarithmic axis; seed 2026."),
           ("662 keV'te bir tepe (FWHM yaklaşık 46 keV, %7), altında düz bir Compton sürekliliği ve 477 keV'te Compton kenarı; 32 keV'te baryum X-ışınları. "
            "Tam enerji verimi yaklaşık 1,1·10⁻²: kristale giren 662 keV fotonlarının üçte birinden fazlası bütün enerjisini bırakır.",
            "A peak at 662 keV (FWHM about 46 keV, 7 %), a flat Compton continuum below it and the Compton edge at 477 keV; barium X-rays at 32 keV. The "
            "full-energy efficiency is about 1.1·10⁻²: more than a third of the 662 keV photons that enter the crystal leave all their energy."),
           ("Dedektörü HPGe yapıp yeniden başlatın. Tepenin genişliği ve tam enerji verimi nasıl değişir? Hangi işte hangisini seçersiniz?",
            "Switch the detector to HPGe and start again. How do the width of the peak and the full-energy efficiency change? Which one would you choose "
            "for which job?"),
           ("Tepe yaklaşık 33 kat daralır (FWHM 46 keV'ten 1,4 keV'e), verim yarıya iner (yaklaşık 5·10⁻³): germanyum kristali daha küçük ve atom numarası "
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
)


# ------------------------------------------------------------------------------------- prediction first, data for each student
PREDICT = {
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
    "undulator": ("K büyüyünce ışığın foton enerjisi artar mı, azalır mı? Elektron enerjisi artınca ne olur?",
                  "When K grows, does the photon energy of the light go up or down? What happens when the electron energy grows?"),
    "knock": ("Bir elektron kendisinden on binlerce kat ağır bir bakır atomuna en çok kaç eV aktarabilir: 1 eV mi, 10 eV mi, 100 eV mi?",
              "How many eV at most can an electron give a copper atom tens of thousands of times heavier: 1 eV, 10 eV or 100 eV?"),
    "kurie": ("Beta elektronlarının hepsi aynı enerjiyle mi çıkar, yoksa enerjileri yayılır mı? Ortalama enerji uç nokta enerjisinin yarısından büyük mü, küçük mü?",
              "Do all beta electrons leave with the same energy, or is their energy spread? Is the mean energy above or below half the end-point energy?"),
    "gspec": ("662 keV'lik tepe NaI'de mi HPGe'de mi daha dar olur, kaç kat? Hangisi fotonların daha çoğunu tam enerjiyle sayar?",
              "Is the 662 keV peak narrower in NaI or in HPGe, and by how many times? Which one counts more of the photons at their full energy?"),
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


VARIANT = {"rutherford": _v_rutherford, "bragg": _v_bragg, "zpeak": _v_zpeak, "fodo": _v_fodo, "undulator": _v_undulator, "knock": _v_knock, "kurie": _v_kurie, "gspec": _v_gspec,
           "weisskopf": _v_weisskopf}
ANSWERS = {"rutherford": _a_rutherford, "bragg": _a_bragg, "zpeak": _a_zpeak, "tof": _a_tof, "fodo": _a_fodo, "undulator": _a_undulator, "knock": _a_knock, "kurie": _a_kurie, "gspec": _a_gspec,
           "weisskopf": _a_weisskopf}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
