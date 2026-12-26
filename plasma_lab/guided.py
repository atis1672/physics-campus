"""Guided experiments of the Plasma Physics Laboratory (see lab_common.guided). The numbers in the texts are checked against the
program by check() in tests/test_guided.py."""
from __future__ import annotations

import math
from dataclasses import replace

from lab_common.guided import Guided
from plasma_lab.guided_levels import DEEPER, RESEARCH


def _gyro():
    import numpy as np

    from plasma_lab import orbits as O
    q, m = O.SPECIES["electron"]
    g1, g2 = O.gyro(q, m, 1000, 0.01), O.gyro(q, m, 1000, 0.02)
    a = math.sin(math.radians(30))
    r64 = O.run_gyro("electron", 1000, 0.01, 30, periods=3.0, steps_per=64)
    r128 = O.run_gyro("electron", 1000, 0.01, 30, periods=3.0, steps_per=128)
    d64 = float(np.max(np.linalg.norm(r64["x"] - r64["exact"], axis=1)) / r64["rl"])
    d128 = float(np.max(np.linalg.norm(r128["x"] - r128["exact"], axis=1)) / r128["rl"])
    return [("cyclotron frequency, 1 keV electron, B = 0.01 T (MHz)", g1["omega"] / (2 * math.pi) / 1e6, 279.38, 1e-4),
            ("radius of the circle v_perp/omega_c, pitch 30 deg (mm)", g1["rl"] * a * 1e3, 5.334, 1e-3),
            ("advance per turn along B, v cos30 T_c (cm)", g1["speed"] * math.cos(math.radians(30)) * g1["period"] * 100, 5.805, 1e-3),
            ("cyclotron frequency at B = 0.02 T (MHz)", g2["omega"] / (2 * math.pi) / 1e6, 558.76, 1e-4),
            ("radius at B = 0.02 T (mm)", g2["rl"] * a * 1e3, 2.667, 1e-3),
            ("Boris: deviation with 64 steps / deviation with 128 steps", d64 / d128, 4.0, 0.01)]


def _mirror():
    from plasma_lab import orbits as O
    r = O.run_mirror("proton", 1000, 1.0, 0.5, 4.0, 60.0, bounces=2.0)
    tb, zt = O.bounce(r["t"], r["x"][:, 2])
    r40 = O.run_mirror("proton", 1000, 1.0, 0.5, 4.0, 40.0, bounces=2.0)
    r25 = O.run_mirror("proton", 1000, 1.0, 0.5, 4.0, 25.0, bounces=2.0)
    return [("loss cone for R_m = 4 (deg)", r["loss_cone"], 30.0, 1e-9),
            ("bounce period, pitch 60 deg (microseconds)", tb * 1e6, 8.288, 1e-3),
            ("turning point, pitch 60 deg (m)", zt, 0.2887, 1e-3),
            ("pitch 60 deg stays (1 = trapped)", 0.0 if r["escaped"] else 1.0, 1.0, 0),
            ("pitch 25 deg escapes (1 = escaped)", 1.0 if r25["escaped"] else 0.0, 1.0, 0),
            ("turning point, pitch 40 deg (m)", O.bounce(r40["t"], r40["x"][:, 2])[1], 0.5959, 1e-3)]


def _debye():
    from plasma_lab import waves as WV
    x, psi, _it = WV.solve_pb(5.0)
    return [("lambda_D for both species, n0 = 1e16, kT = 2 eV (micrometres)", WV.debye_length(1e16, 2) * 1e6, 74.34, 1e-4),
            ("electrons in a Debye sphere", WV.plasma_parameter(1e16, 2), 48670, 1e-3),
            ("shielding charge from finite differences, e phi0/kT = 5", WV.shielding_charge(x, psi), 12.10, 1e-3),
            ("Grahame 2 sinh(5/2)", WV.grahame(5.0), 12.10, 1e-3),
            ("lambda_D at n0 = 1e18 (micrometres)", WV.debye_length(1e18, 2) * 1e6, 7.434, 1e-4),
            ("electrons in a Debye sphere at n0 = 1e18", WV.plasma_parameter(1e18, 2), 4867, 1e-3)]


def _two():
    from plasma_lab import pic as PIC
    r = PIC.two_stream(0.6124, per_beam=10000, cells=64, t_end=50.0)
    r9 = PIC.two_stream(0.9, per_beam=10000, cells=64, t_end=50.0)
    return [("linear theory, k v0 = 0.6124 w_p", float(PIC.growth_exact(0.6124)), 0.3536, 1e-3),
            ("PIC growth rate, k v0 = 0.6124 w_p", PIC.fit_growth(r["t"], r["e1"])[0], 0.352, 3e-3),
            ("linear theory, k v0 = 0.9 w_p", float(PIC.growth_exact(0.9)), 0.2397, 1e-3),
            ("PIC growth rate, k v0 = 0.9 w_p", PIC.fit_growth(r9["t"], r9["e1"])[0], 0.239, 3e-3)]


_GUIDED = (
    Guided("gyro", "orbit", "gyro", {"W": "1000", "B": "0.01", "pitch": "30", "spp": "64"},
           ("Mıknatıs alanında elektron: dönme frekansı ve sarmal", "An electron in a magnetic field: the cyclotron frequency and the helix"),
           ("Düzgün alanda elektronun dönme frekansını, çemberin yarıçapını ve sarmalın adımını bulmak; sayısal yöntemin hatasını görmek.",
            "Find the cyclotron frequency of an electron in a uniform field, the radius of its circle and the pitch of its helix; see the "
            "error of the numerical method."),
           ("Yörüngeler: düzgün alanda dönme; elektron, W = 1000 eV, B = 0.01 T, eğim açısı 30°, turda 64 adım.",
            "Particle orbits: gyration in a uniform field; electron, W = 1000 eV, B = 0.01 T, pitch angle 30°, 64 steps per turn."),
           ("Elektron saniyede 279,38 milyon tur atar (f_c = eB/2πγm; γ = 1,002 olduğundan göreli olmayan değerden biraz düşük). Çemberin "
            "yarıçapı v⊥/ω_c = 5,334 mm, her turda alan boyunca 5,805 cm ilerler. Boris itici turda 64 adımla sarmaldan binde birkaç yarıçap "
            "uzaklaşır.",
            "The electron turns 279.38 million times a second (f_c = eB/2πγm; slightly below the non-relativistic value, since γ = 1.002). "
            "Its circle has the radius v⊥/ω_c = 5.334 mm, and it moves 5.805 cm along the field each turn. With 64 steps per turn the Boris "
            "push strays from the helix by a few thousandths of a radius."),
           ("Alanı iki katına (0.02 T) çıkarın. Frekans ve yarıçap ne olur? Turda adımı 128'e çıkarırsanız hata ne olur?",
            "Double the field (0.02 T). What happens to the frequency and the radius? What happens to the error with 128 steps per turn?"),
           ("Frekans B ile orantılıdır: 558,76 MHz; yarıçap 1/B ile: 2,667 mm. Adım sayısı iki katına çıkınca hata dörtte birine iner: Boris "
            "yöntemi ikinci mertebedir ve enerjiyi tam korur, bu yüzden plazma kodlarında kullanılır.",
            "The frequency is proportional to B: 558.76 MHz; the radius to 1/B: 2.667 mm. Doubling the steps cuts the error to a quarter: the "
            "Boris method is second order and keeps the energy exactly, which is why plasma codes use it."),
           ("Alan verilmiştir, parçacık onu değiştirmez; elektronun dönerken yaydığı ışıma (siklotron ışıması) ve çarpışmalar yok sayılmıştır.",
            "The field is given and the particle does not change it; the radiation the electron gives off while turning (cyclotron "
            "radiation) and collisions are left out."),
           check=_gyro),
    Guided("mirror", "orbit", "mirror", {"W": "1000", "B": "1", "L": "0.5", "Rm": "4", "pitch": "60"},
           ("Manyetik şişe: zıplama ve kayıp konisi", "The magnetic bottle: bouncing and the loss cone"),
           ("Manyetik aynada tutulan bir protonun zıplama süresini ve dönüş noktasını bulmak; hangi parçacıkların kaçtığını görmek.",
            "Find the bounce period and the turning point of a proton trapped in a magnetic mirror; see which particles escape."),
           ("Yörüngeler: manyetik ayna; proton, W = 1000 eV, B₀ = 1 T, L = 0.5 m, R_m = 4, eğim açısı 60°.",
            "Particle orbits: magnetic mirror; proton, W = 1000 eV, B₀ = 1 T, L = 0.5 m, R_m = 4, pitch angle 60°."),
           ("Proton iki bobin arasında gidip gelir: zıplama süresi 8,288 μs, dönüş noktası z = 0,2887 m (kılavuz merkez kuramı L cot α). "
            "Manyetik moment μ = mv⊥²/2B neredeyse sabit kalır. Kayıp konisi sin²α = 1/R_m'den 30°'dir; 60° onun dışında olduğu için "
            "proton tutulur.",
            "The proton goes back and forth between the two coils: bounce period 8.288 μs, turning point z = 0.2887 m (the guiding-centre "
            "theory gives L cot α). The magnetic moment μ = mv⊥²/2B stays almost constant. The loss cone is 30° from sin²α = 1/R_m; 60° lies "
            "outside it, so the proton is trapped."),
           ("Eğim açısını 40°'ye, sonra 25°'ye indirin. Ne olur?", "Lower the pitch angle to 40°, then to 25°. What happens?"),
           ("40°'de dönüş noktası bobinlere yaklaşır, 0,5959 m. 25° kayıp konisinin içindedir: proton bobini geçip kaçar. Füzyon için "
            "ilk aynalar bu yüzden sızdırır: çarpışmalar açıları karıştırdıkça parçacıklar koniye düşer.",
            "At 40° the turning point moves towards the coils, 0.5959 m. 25° is inside the loss cone: the proton passes the coil and "
            "escapes. This is why the first mirror machines for fusion leaked: as collisions mix the angles, particles fall into the cone."),
           ("Alan eksene yakın bir yaklaşıklıktır (paraksiyel) ve bobinlerde kesilir; tek parçacık, çarpışma ve elektrik alanı yok.",
            "The field is an approximation near the axis (paraxial) and ends at the coils; one particle, no collisions and no electric field."),
           check=_mirror),
    Guided("debye", "waves", "debye", {"n0": "1e16", "T": "2", "phi0": "10"},
           ("Debye perdelemesi", "Debye shielding"),
           ("Plazmanın yüklü bir plakayı nasıl perdelediğini görmek; Debye uzunluğunu ve perdeleyen yükü bulmak.",
            "See how a plasma shields a charged plate; find the Debye length and the shielding charge."),
           ("Dalgalar ve perdeleme: Debye perdelemesi; n₀ = 1e16 m⁻³, kT = 2 eV, φ₀ = 10 V.",
            "Waves and shielding: Debye shielding; n₀ = 1e16 m⁻³, kT = 2 eV, φ₀ = 10 V."),
           ("Potansiyel birkaç Debye uzunluğunda söner: λ_D = 74,34 μm (iki tür birden perdeler). Bir Debye küresinde yaklaşık 48 670 "
            "elektron vardır, bu yüzden topluca davranış geçerlidir. eφ₀/kT = 5 büyüktür: sonlu farklar kesin Gouy–Chapman çözümüyle "
            "örtüşür, doğrusal yasa ise plaka yakınında yanılır; perdeleyen yük Grahame'in 2 sinh(5/2) = 12,10 değeridir, doğrusal yasanın "
            "5'i değil.",
            "The potential dies away within a few Debye lengths: λ_D = 74.34 μm (both species shield). A Debye sphere holds about 48 670 "
            "electrons, so collective behaviour holds. eφ₀/kT = 5 is large: the finite differences match the exact Gouy–Chapman solution, "
            "while the linear law fails near the plate; the shielding charge is Grahame's 2 sinh(5/2) = 12.10, not the linear law's 5."),
           ("Yoğunluğu 1e18 m⁻³'e çıkarın. λ_D ve Debye küresindeki elektron sayısı ne olur?",
            "Raise the density to 1e18 m⁻³. What happens to λ_D and to the number of electrons in a Debye sphere?"),
           ("λ_D, n₀^(−1/2) ile değişir: on kat küçülerek 7,434 μm olur. Küredeki elektron sayısı 4867'ye iner: yoğun ve soğuk plazmalarda "
            "bu sayı küçülür, sayı 1'e yaklaşınca plazma artık ideal değildir.",
            "λ_D goes as n₀^(−1/2): it shrinks tenfold to 7.434 μm. The number of electrons in the sphere falls to 4867: in dense, cold "
            "plasmas this number is small, and once it nears 1 the plasma is no longer ideal."),
           ("İki tür de aynı sıcaklıkta Boltzmann dağılımında, bir boyut ve düz plaka; gerçek bir sondanın önünde iyonlar hızlanır ve bir kılıf "
            "oluşur (Bohm koşulu), bu modelde yoktur.",
            "Both species in Boltzmann equilibrium at one temperature, one dimension and a flat plate; in front of a real probe the ions "
            "speed up and a sheath forms (the Bohm criterion), which this model leaves out."),
           check=_debye),
    Guided("twostream", "waves", "twostream", {"kappa": "0.6124", "np": "10000", "ng": "64", "tend": "50"},
           ("İki akım kararsızlığı", "The two-stream instability"),
           ("Zıt yönde akan iki elektron demetinin kararsız olduğunu görmek ve büyüme hızını doğrusal kuramla karşılaştırmak.",
            "See that two electron beams streaming through each other are unstable, and compare the growth rate with linear theory."),
           ("Dalgalar ve perdeleme: iki akım kararsızlığı; kv₀/ω_p = 0.6124, demet başına 10000 parçacık, 64 hücre, süre 50/ω_p.",
            "Waves and shielding: two-stream instability; kv₀/ω_p = 0.6124, 10000 particles per beam, 64 cells, time 50/ω_p."),
           ("Küçük bir bozulma üstel büyür: PIC'in ölçtüğü büyüme hızı yaklaşık 0,352 ω_p, kuramın en büyük değeri 1/(2√2) = 0,3536 ω_p. "
            "Sonra demetler faz uzayında girdaplar oluşturur, kinetik enerjinin bir kısmı alana geçer ve büyüme durur.",
            "A small disturbance grows exponentially: the PIC code measures a growth rate of about 0.352 ω_p, the largest value of the "
            "theory is 1/(2√2) = 0.3536 ω_p. Then the beams roll up into vortices in phase space, part of the kinetic energy goes into the "
            "field and the growth stops."),
           ("kv₀/ω_p'yi 0.9 yapın. Büyüme ne olur? 1'in üstünde ne beklersiniz?", "Set kv₀/ω_p to 0.9. What happens to the growth? What do you expect above 1?"),
           ("Kuram 0,2397 ω_p verir, PIC yaklaşık 0,239 ölçer: daha yavaş büyür. kv₀ > ω_p olunca kip kararlıdır, bozulma yalnız salınır. "
            "Bu kararsızlık parçacık demetlerinin plazmada enerji kaybetmesinin ve dalga ısıtmasının temel örneğidir.",
            "The theory gives 0.2397 ω_p and the PIC code measures about 0.239: slower growth. For kv₀ > ω_p the mode is stable and the "
            "disturbance only oscillates. This instability is the basic example of how particle beams lose energy in a plasma and heat it."),
           ("Bir boyut, elektrostatik, soğuk demetler ve hareketsiz iyonlar; gerçek bir plazmadan çok daha az parçacık, sessiz başlangıç "
            "gürültüyü bastırır.",
            "One dimension, electrostatic, cold beams and ions at rest; far fewer particles than a real plasma, and the quiet start "
            "suppresses the noise."),
           check=_two),
)

PREDICT = {
    "gyro": ("Alan iki katına çıkınca dönme frekansı ve çemberin yarıçapı ne olur?", "When the field is doubled, what happens to the cyclotron frequency and the radius of the circle?"),
    "mirror": ("Eğim açısı küçüldükçe proton aynada tutulmaya devam eder mi?", "As the pitch angle gets smaller, does the proton stay trapped in the mirror?"),
    "debye": ("Yoğunluk yüz katına çıkınca Debye uzunluğu ne kadar değişir?", "When the density rises a hundredfold, how much does the Debye length change?"),
    "twostream": ("İki demet birbirinin içinden geçerken düzgün kalır mı, yoksa bir bozulma büyür mü?", "As the two beams pass through each other, do they stay smooth, or does a disturbance grow?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_gyro(rng):
    return {"B": _pick(rng, ("0.005", "0.01", "0.02", "0.05", "0.1"))}


def _a_gyro(f):
    from plasma_lab import orbits as O
    q, m = O.SPECIES["electron"]
    g = O.gyro(q, m, float(f["W"]), float(f["B"]))
    return [(("Dönme frekansı", "Cyclotron frequency"), g["omega"] / (2 * math.pi) / 1e6, "MHz"),
            (("Çemberin yarıçapı", "Radius of the circle"), g["rl"] * math.sin(math.radians(float(f["pitch"]))) * 1e3, "mm")]


def _v_mirror(rng):
    return {"pitch": _pick(rng, ("35", "45", "55", "65", "75"))}


def _a_mirror(f):
    L, a = float(f["L"]), math.radians(float(f["pitch"]))
    return [(("Dönüş noktası", "Turning point"), L / math.tan(a), "m"), (("Kayıp konisi", "Loss cone"), math.degrees(math.asin(math.sqrt(1 / float(f["Rm"])))), "°")]


def _v_debye(rng):
    return {"n0": _pick(rng, ("1e14", "1e15", "1e16", "1e17", "1e18"))}


def _a_debye(f):
    from plasma_lab import waves as WV
    n0, T = float(f["n0"]), float(f["T"])
    return [(("Debye uzunluğu", "Debye length"), WV.debye_length(n0, T) * 1e6, "μm"), (("Debye küresinde elektron", "Electrons in a Debye sphere"), WV.plasma_parameter(n0, T), "")]


def _v_two(rng):
    return {"kappa": _pick(rng, ("0.4", "0.5", "0.6", "0.7", "0.8"))}


def _a_two(f):
    from plasma_lab import pic as PIC
    return [(("Büyüme hızı (kuram)", "Growth rate (theory)"), float(PIC.growth_exact(float(f["kappa"]))), "ω_p")]


VARIANT = {"gyro": _v_gyro, "mirror": _v_mirror, "debye": _v_debye, "twostream": _v_two}
ANSWERS = {"gyro": _a_gyro, "mirror": _a_mirror, "debye": _a_debye, "twostream": _a_two}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
