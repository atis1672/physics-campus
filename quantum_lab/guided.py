"""Guided experiments of the Quantum Physics Laboratory (see lab_common.guided). The numbers in the texts are checked against
the program by check() in tests/test_guided.py."""
from __future__ import annotations

from dataclasses import replace

from lab_common.guided import Guided
from quantum_lab.guided_levels import DEEPER, RESEARCH


def _finite():
    from quantum_lab import schro as S
    x, v, e, psi = S.levels("finite", {"a": 1.0, "V0": 2.0, "m": 1.0}, 6, points=4000)
    ex = S.finite_well_levels(1.0, 2.0, 1.0, 4)
    shallow = S.finite_well_levels(1.0, 1.0, 1.0, 4)
    return [("E0 of the well a = 1 nm, V0 = 2 eV, finite differences", float(e[0]), 0.22894, 1e-4),
            ("E1, finite differences", float(e[1]), 0.88716, 1e-4),
            ("E2, finite differences", float(e[2]), 1.81479, 1e-4),
            ("E0 from the transcendental equation", float(ex[0]), 0.22894, 1e-4),
            ("bound levels: 3 for V0 = 2 eV", float(sum(1 for q in ex if q == q)), 3, 0),
            ("bound levels: 2 for V0 = 1 eV", float(sum(1 for q in shallow if q == q)), 2, 0),
            ("E0 of the infinite well of the same width", float(S.exact_levels("infinite", {"L": 1.0}, 1)[0]), 0.37603, 1e-4)]


def _dwell():
    from quantum_lab import schro as S
    out = []
    for v0, d, t in ((0.3, 0.035721, 57.888), (0.5, 0.019989, 103.45)):
        x, v, e, psi = S.levels("double", {"V0": v0, "b": 1.0, "m": 1.0}, 4, points=4000)
        out.append((f"tunnel splitting E1 - E0 at V0 = {v0} eV", float(e[1] - e[0]), d, 1e-3))
        out.append((f"time to cross h/(2 dE) at V0 = {v0} eV", S.H_EV_FS / (2 * float(e[1] - e[0])), t, 1e-3))
    return out


def _barrier():
    import math

    from quantum_lab import schro as S
    t1 = float(S.transmission([0.5], *S.regions_barrier(1.0, 0.5))[0][0])
    t2 = float(S.transmission([0.5], *S.regions_barrier(1.0, 1.0))[0][0])
    kap = math.sqrt(0.5 / S.C0)
    return [("T at E = 0.5 eV, V0 = 1 eV, a = 0.5 nm, transfer matrix", t1, 0.10136, 1e-4),
            ("the same, closed formula", float(S.barrier_exact([0.5], 1.0, 0.5)[0]), 0.10136, 1e-4),
            ("T for a = 1 nm", t2, 0.0028502, 1e-4),
            ("ratio of the two", t1 / t2, 35.56, 1e-3),
            ("thick-barrier estimate for a = 1 nm, 4 e^(-2 kappa a)", 4 * math.exp(-2 * kap), 0.0028542, 1e-4)]


def _packet():
    from quantum_lab import schro as S
    r = S.packet(0.5, 3.0, 0.6, 0.5)
    w = S.packet(0.5, 10.0, 0.6, 0.5)
    return [("transmitted part, sigma = 3 nm, Crank-Nicolson", float(r["right"][-1]), 0.4071, 1e-3),
            ("T(E) averaged over the packet, sigma = 3 nm", r["expected"], 0.4070, 1e-3),
            ("T at E0 = 0.5 eV alone", float(S.barrier_exact([0.5], 0.6, 0.5)[0]), 0.4060, 1e-3),
            ("T(E) averaged over the packet, sigma = 10 nm", w["expected"], 0.4061, 1e-3),
            ("norm kept to 1e-9", float(abs(r["norm"] - 1) < 1e-9), 1.0, 0)]


_GUIDED = (
    Guided("finite", "bound", "finite", {"a": "1", "V0": "2", "m": "1"},
           ("Kuyu sonlu olunca ne değişir?", "What changes when the well is finite?"),
           ("Sonlu kare kuyunun bağlı düzeylerini bulmak, sonsuz kuyuyla karşılaştırmak ve dalga fonksiyonunun duvarın içine sızdığını görmek.",
            "Find the bound levels of a finite square well, compare them with the infinite well and see the wave function leak into the wall."),
           ("Bağlı durumlar: sonlu kare kuyu; a = 1 nm, V₀ = 2 eV, m = 1 mₑ (elektron).", "Bound states: finite square well; a = 1 nm, V₀ = 2 eV, m = 1 mₑ (electron)."),
           ("Üç bağlı düzey: 0,22894, 0,88716 ve 1,81479 eV; aşkın denklemin kökleriyle aynı. Aynı genişlikte sonsuz kuyunun taban düzeyi "
            "0,37603 eV'tur: sonlu kuyunun düzeyleri daha aşağıdadır, çünkü ψ duvarın içine sızar ve parçacığın gördüğü genişlik büyür.",
            "Three bound levels: 0.22894, 0.88716 and 1.81479 eV; the same as the roots of the transcendental equation. The ground level of an "
            "infinite well of the same width is 0.37603 eV: the levels of the finite well lie lower, because ψ leaks into the wall and the "
            "particle sees a wider well."),
           ("Derinliği yarıya, V₀ = 1 eV'a indirin. Kaç bağlı düzey kalır? Taban düzeyi nasıl değişir?",
            "Halve the depth to V₀ = 1 eV. How many bound levels are left? How does the ground level change?"),
           ("İki bağlı düzey kalır, çünkü z₀ = (a/2)√(2mV₀)/ħ = 2,56 olur ve düzey sayısı ⌈2z₀/π⌉ = 2'dir. Taban düzeyi 0,19076 eV'a iner: "
            "sığ kuyuda ψ duvarın daha da içine sızar. Bir boyutta kuyu ne kadar sığ olursa olsun en az bir bağlı düzey vardır.",
            "Two bound levels are left, because z₀ = (a/2)√(2mV₀)/ħ becomes 2.56 and the number of levels is ⌈2z₀/π⌉ = 2. The ground level "
            "drops to 0.19076 eV: in the shallow well ψ leaks further into the wall. In one dimension a well, however shallow, always has at "
            "least one bound level."),
           ("Duvarlar keskindir ve kütle her yerde aynıdır; gerçek bir kuantum kuyusunda (GaAs/AlGaAs) sınır birkaç atom katmanı kalınlığındadır "
            "ve etkin kütle duvarda başkadır; kuyu üç boyutludur, düzlemdeki hareket her düzeyi bir alt banda çevirir.",
            "The walls are sharp and the mass is the same everywhere; in a real quantum well (GaAs/AlGaAs) the interface is a few atomic layers "
            "thick and the effective mass differs in the wall; the well is three-dimensional, and the motion in the plane turns each level "
            "into a subband."),
           check=_finite),
    Guided("dwell", "bound", "double", {"V0": "0.3", "b": "1", "m": "1"},
           ("Çift kuyuda tünel yarılması", "Tunnel splitting in a double well"),
           ("Simetrik çift kuyunun en düşük iki düzeyinin farkını ölçmek ve parçacığın bir kuyudan ötekine ne kadar sürede geçtiğini bulmak.",
            "Measure the difference of the two lowest levels of a symmetric double well and find how long the particle takes to pass from one "
            "well to the other."),
           ("Bağlı durumlar: çift kuyu V₀((x/b)² − 1)²; V₀ = 0.3 eV, b = 1 nm, m = 1 mₑ.", "Bound states: double well V₀((x/b)² − 1)²; V₀ = 0.3 eV, b = 1 nm, m = 1 mₑ."),
           ("En düşük iki düzey birbirine yakındır, aralarında ΔE = 0,035721 eV vardır: ψ₀ simetrik, ψ₁ antisimetriktir. Beyaz |Ψ|² bir kuyudan "
            "ötekine gider gelir; ⟨x⟩ kosinüs gibi salınır ve parçacık bir kuyudan ötekine h/(2ΔE) = 57,89 fs'de geçer.",
            "The two lowest levels lie close together, ΔE = 0.035721 eV apart: ψ₀ is symmetric, ψ₁ antisymmetric. The white |Ψ|² moves from "
            "one well to the other and back; ⟨x⟩ swings like a cosine and the particle passes from one well to the other in h/(2ΔE) = 57.89 fs."),
           ("Engeli V₀ = 0,5 eV'a yükseltin. Yarılma ve geçiş süresi ne olur?", "Raise the barrier to V₀ = 0.5 eV. What happens to the splitting and the crossing time?"),
           ("ΔE 0,019989 eV'a küçülür, geçiş süresi 103,45 fs'ye uzar: yarılma engelin içindeki sönme ile, kabaca e^(−∫κdx) gibi azalır. "
            "Amonyak molekülündeki azot atomunun düzlemden düzleme geçişi (maser) bu olaydır.",
            "ΔE shrinks to 0.019989 eV and the crossing time grows to 103.45 fs: the splitting falls with the decay under the barrier, roughly "
            "as e^(−∫κdx). The flip of the nitrogen atom of ammonia through the plane of the hydrogens (the maser) is this effect."),
           ("Tek boyut ve tek parçacık; gerçek bir molekülde çift kuyu birçok atomun hareketinin bir koordinatıdır ve ortam (çarpışmalar) "
            "salınımı bozar.",
            "One dimension and one particle; in a real molecule the double well is one coordinate of the motion of many atoms, and the "
            "surroundings (collisions) destroy the oscillation."),
           check=_dwell),
    Guided("barrier", "tunnel", "barrier", {"V0": "1", "a": "0.5", "E": "0.5", "m": "1"},
           ("Engelden geçmek: tünelleme", "Getting through a barrier: tunnelling"),
           ("Bir elektronun enerjisinden yüksek bir engelden geçme olasılığını hesaplamak ve engelin kalınlığına bağlılığını görmek.",
            "Work out the probability that an electron passes a barrier higher than its energy, and see how it depends on the thickness."),
           ("Tünelleme: dikdörtgen engel; V₀ = 1 eV, a = 0.5 nm, E = 0.5 eV, m = 1 mₑ.", "Tunnelling: rectangular barrier; V₀ = 1 eV, a = 0.5 nm, E = 0.5 eV, m = 1 mₑ."),
           ("T = 0,10136: klasik olarak sıfır olacak olasılık yüzde on. Aktarım matrisi kapalı formülle aynı sonucu verir; R + T = 1. Engelin "
            "içinde ψ söner, sağda daha küçük bir dalga olarak çıkar.",
            "T = 0.10136: ten per cent, where classical physics says zero. The transfer matrix gives the same as the closed formula; R + T = 1. "
            "Inside the barrier ψ decays and comes out on the right as a smaller wave."),
           ("Engeli iki katına, a = 1 nm'ye kalınlaştırın. T kaç kat küçülür?", "Make the barrier twice as thick, a = 1 nm. By how much does T fall?"),
           ("T = 0,0028502'ye iner, 35,6 kat. Kalın engelde T ≈ 16E(V₀−E)/V₀²·e^(−2κa) = 4e^(−2κa) = 0,0028542: kalınlık iki katına çıkınca "
            "T üstel olarak düşer. Taramalı tünelleme mikroskobu bu duyarlılıkla atomları görür.",
            "T drops to 0.0028502, by a factor of 35.6. For a thick barrier T ≈ 16E(V₀−E)/V₀²·e^(−2κa) = 4e^(−2κa) = 0.0028542: twice the "
            "thickness makes T fall exponentially. The scanning tunnelling microscope sees atoms through this sensitivity."),
           ("Engel keskin kenarlıdır ve bir boyutludur; gerçek bir oksit katmanında engel yüksekliği konuma bağlıdır, kalınlık atom "
            "katmanlarıyla değişir ve elektronun etkin kütlesi engelde başkadır.",
            "The barrier has sharp edges and is one-dimensional; in a real oxide layer the barrier height depends on the position, the "
            "thickness changes in steps of atomic layers and the electron's effective mass differs in the barrier."),
           check=_barrier),
    Guided("packet", "tunnel", "packet", {"E": "0.5", "sigma": "3", "V0": "0.6", "a": "0.5", "m": "1"},
           ("Dalga paketi engele çarpınca", "A wave packet hits a barrier"),
           ("Zaman içinde bir Gauss paketinin engelde ikiye ayrılmasını izlemek ve geçen payı T(E) ile karşılaştırmak.",
            "Follow a Gaussian packet as it splits in two at a barrier, and compare the transmitted part with T(E)."),
           ("Tünelleme: dalga paketi; E₀ = 0.5 eV, σ = 3 nm, V₀ = 0.6 eV, a = 0.5 nm, m = 1 mₑ.",
            "Tunnelling: wave packet; E₀ = 0.5 eV, σ = 3 nm, V₀ = 0.6 eV, a = 0.5 nm, m = 1 mₑ."),
           ("Paket engele varır, bir kısmı yansır, bir kısmı geçer. Geçen pay 0,4071; paketin kendi enerjileri üzerinden ortalanmış T(E) "
            "0,4070 verir. Toplam olasılık 10⁻⁹'dan iyi korunur.",
            "The packet reaches the barrier, part of it is reflected and part passes. The transmitted part is 0.4071; T(E) averaged over the "
            "packet's own energies gives 0.4070. The total probability is kept to better than 10⁻⁹."),
           ("Geçen pay neden tam T(E₀) = 0,4060 değil? σ'yı 10 nm yapın; ne değişir?", "Why is the transmitted part not exactly T(E₀) = 0.4060? Make σ = 10 nm; what changes?"),
           ("Dar bir paketin enerjileri yayvandır (Δk = 1/(2σ)); yüksek enerjili kısmı daha kolay geçtiği için ortalama T(E₀)'dan büyüktür. "
            "σ = 10 nm'de enerji dağılımı daralır ve ortalama 0,4061'e, T(E₀)'a yaklaşır: geniş paket düzlem dalgaya benzer.",
            "A narrow packet has a wide spread of energies (Δk = 1/(2σ)); its high-energy part passes more easily, so the average is above "
            "T(E₀). At σ = 10 nm the energy distribution is narrower and the average comes down to 0.4061, close to T(E₀): a wide packet "
            "resembles a plane wave."),
           ("Izgaranın uçları duvardır; hesap paket oraya varmadan biter. Paket tek bir parçacığın olasılık genliğidir; ölçümde parçacık "
            "ya solda ya sağda bulunur, yarısı iki tarafta değil.",
            "The ends of the grid are walls; the calculation ends before the packet gets there. The packet is the probability amplitude of one "
            "particle; a measurement finds the particle either left or right, not half of it on each side."),
           check=_packet),
)

PREDICT = {
    "finite": ("Aynı genişlikteki sonsuz kuyuya göre sonlu kuyunun taban düzeyi daha yüksek mi, daha alçak mı olur?",
               "Compared with an infinite well of the same width, is the ground level of the finite well higher or lower?"),
    "dwell": ("Bir kuyuda başlayan parçacık ötekine geçer mi? Engeli yükseltince geçiş hızlanır mı, yavaşlar mı?",
              "Does a particle that starts in one well get to the other? When the barrier is raised, does the crossing speed up or slow down?"),
    "barrier": ("Engelin kalınlığı iki katına çıkınca geçiş olasılığı yarıya mı iner, çok daha mı fazla düşer?",
                "When the barrier is twice as thick, does the transmission halve, or fall by much more?"),
    "packet": ("Paketin geçen payı, ortalama enerjisindeki T(E₀)'dan büyük mü, küçük mü olur?",
               "Is the transmitted part of the packet larger or smaller than T(E₀) at its mean energy?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_finite(rng):
    return {"V0": _pick(rng, ("1", "1.5", "2", "3", "4"))}


def _a_finite(f):
    from quantum_lab import schro as S
    v0, a = float(f["V0"]), float(f.get("a", 1))
    e = S.finite_well_levels(a, v0, float(f.get("m", 1)), 8)
    return [(("Bağlı düzey sayısı", "Number of bound levels"), float(sum(1 for q in e if q == q)), ""),
            (("E₀", "E₀"), float(e[0]), "eV"), (("E₁", "E₁"), float(e[1]) if e[1] == e[1] else float("nan"), "eV")]


def _v_dwell(rng):
    return {"V0": _pick(rng, ("0.2", "0.25", "0.3", "0.4", "0.5"))}


def _a_dwell(f):
    from quantum_lab import schro as S
    x, v, e, psi = S.levels("double", {"V0": float(f["V0"]), "b": float(f.get("b", 1)), "m": float(f.get("m", 1))}, 2, points=4000)
    d = float(e[1] - e[0])
    return [(("ΔE = E₁ − E₀", "ΔE = E₁ − E₀"), d, "eV"), (("h/(2ΔE)", "h/(2ΔE)"), S.H_EV_FS / (2 * d), "fs")]


def _v_barrier(rng):
    return {"a": _pick(rng, ("0.3", "0.4", "0.5", "0.6", "0.8"))}


def _a_barrier(f):
    from quantum_lab import schro as S
    v0, a, e = float(f["V0"]), float(f["a"]), float(f["E"])
    return [(("T", "T"), float(S.barrier_exact([e], v0, a, float(f.get("m", 1)))[0]), ""),
            (("T, a iki katı", "T, twice a"), float(S.barrier_exact([e], v0, 2 * a, float(f.get("m", 1)))[0]), "")]


def _v_packet(rng):
    return {"V0": _pick(rng, ("0.5", "0.55", "0.6", "0.7"))}


def _a_packet(f):
    from quantum_lab import schro as S
    v0, a, e = float(f["V0"]), float(f["a"]), float(f["E"])
    return [(("T(E₀)", "T(E₀)"), float(S.barrier_exact([e], v0, a, float(f.get("m", 1)))[0]), "")]


VARIANT = {"finite": _v_finite, "dwell": _v_dwell, "barrier": _v_barrier, "packet": _v_packet}
ANSWERS = {"finite": _a_finite, "dwell": _a_dwell, "barrier": _a_barrier, "packet": _a_packet}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
