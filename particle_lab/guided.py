"""Guided experiments of the Particle Lab, at least one per tab (see lab_common.guided). The numbers in the texts are checked
against the program by check() in tests/test_guided.py."""
from __future__ import annotations

import numpy as np

from lab_common.guided import Guided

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


GUIDED = (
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
)
