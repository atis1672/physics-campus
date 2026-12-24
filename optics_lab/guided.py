"""Guided experiments of the Optics & Laser Lab, one per tab (see lab_common.guided). The numbers in the texts are checked
against the program by check() in tests/test_guided.py."""
from __future__ import annotations

import numpy as np

from dataclasses import replace

from lab_common.guided import Guided
from optics_lab.guided_levels import DEEPER, RESEARCH


def _cavity():
    from optics_lab import beams as B
    out = [("g1·g2 at 300 mm", np.prod(B.Resonator(0.3, 0.5, 0.4, 1064e-9).g), 0.10, 0.001)]
    for length, want in ((0.39, 1), (0.41, 0), (0.49, 0), (0.51, 1), (0.89, 1), (0.91, 0)):
        out.append((f"stable at {length * 1000:g} mm (1 = yes)", float(B.Resonator(length, 0.5, 0.4, 1064e-9).stable()), want, 0))
    return out


def _pockels():
    from optics_lab import materials as M
    from optics_lab import polarization as P
    r63 = M.MATERIALS["KD*P"].more["r63"]
    v = 0.6328e-6 / (2 * float(M.index("KD*P", 0.6328, 0)) ** 3 * r63)
    return [("V_pi of KD*P at 632.8 nm (kV), program", P.half_wave_voltage("KD*P", 0.6328) / 1000, 3.73, 0.005),
            ("the same from λ / (2 no³ r63) (kV)", v / 1000, 3.73, 0.005),
            ("V_pi of KD*P at 1064 nm (kV); data sheets give about 6.4 kV", P.half_wave_voltage("KD*P", 1.064) / 1000, 6.4, 0.03)]


def _airy():
    from optics_lab import diffraction as D
    x = np.linspace(0.5e-3, 1.0e-3, 4001)
    first = x[np.argmin(D.far_formula("circle", x, 1e-3, 632.8e-9, 1.0))] * 1e3
    x2 = np.linspace(1.0e-3, 2.0e-3, 4001)
    half = x2[np.argmin(D.far_formula("circle", x2, 0.5e-3, 632.8e-9, 1.0))] * 1e3
    return [("first dark ring, 1 mm opening at 1 m (mm), from the pattern", first, 0.772, 0.002),
            ("first dark ring, 1.22 λ z / D (mm)", D.airy_radius(1e-3, 632.8e-9, 1.0) * 1e3, 0.772, 0.002),
            ("first dark ring, 0.5 mm opening (mm)", half, 1.544, 0.002)]


def _ar():
    from optics_lab import materials as M
    from optics_lab import thinfilm as T
    n1, ns = float(M.index("MgF2", 0.55, 0)), float(M.index("BK7", 0.55, 0))
    coated = float(T.spectrum("air", T.parse_stack("MgF2 q", 0.55), "BK7", [0.55])["R"][0])
    bare = float(T.spectrum("air", [], "BK7", [0.55])["R"][0])
    return [("R of bare BK7 at 550 nm (%)", 100 * bare, 4.24, 0.01), ("R with a quarter wave of MgF2 (%), program", 100 * coated, 1.25, 0.01),
            ("the same from ((ns − n1²)/(ns + n1²))² (%)", 100 * ((ns - n1 * n1) / (ns + n1 * n1)) ** 2, 1.25, 0.01),
            ("index that would give zero, √ns", ns ** 0.5, 1.232, 0.002)]


def _laser():
    from optics_lab import laser as L
    a, b = L.Laser(pump=0.3), L.Laser(out=0.10, pump=0.3)
    return [("threshold at 5 % output coupling (mW)", 1000 * a.threshold(), 102, 0.01), ("slope at 5 % (%)", 100 * a.slope(), 43.7, 0.01),
            ("threshold at 10 % (mW)", 1000 * b.threshold(), 180, 0.01), ("slope at 10 % (%)", 100 * b.slope(), 51.1, 0.01)]


def _shg():
    from optics_lab import nonlinear as NL
    t = NL.match("BBO", 1.064, 1)
    return [("type I phase matching of BBO at 1064 nm (degrees); Kato: 22.8°", np.degrees(t), 22.8, 0.01),
            ("angular acceptance of 5 mm BBO (mrad)", 1000 * NL.acceptance("BBO", 1.064, 1, t, 0.0, 5e-3), 1.0, 0.1)] + [
        (f"conversion at a tilt of {d * 1000:g} mrad, against none", float(np.sinc(NL.delta_k("BBO", 1.064, 1, t + d) * 2.5e-3 / np.pi) ** 2), want, tol)
        for d, want, tol in ((0.5e-3, 0.5, 0.1), (1e-3, 0.02, 0.5))]


def _fiber():
    from scipy.optimize import brentq

    from optics_lab import photonics as PH
    f = PH.Fiber()
    zero = brentq(f.dispersion, 1.2e-6, 1.45e-6) * 1e9
    return [("zero dispersion of the model fibre (nm)", zero, 1297, 0.003), ("below the data sheet range 1304-1324 nm (1 = yes)", float(zero < 1304), 1, 0)]


_GUIDED = (
    Guided("cavity", "beam", "cavity", {"lam": "1064", "length": "300", "r1": "500", "r2": "400"},
           ("Rezonatör: hangi uzunlukta kararlı?", "Resonator: at which lengths is it stable?"),
           ("İki küresel aynalı bir rezonatörün kararlılık koşulunu (0 < g1·g2 < 1) uzunluğu değiştirerek bulmak.",
            "Find the stability condition of a resonator with two spherical mirrors (0 < g1·g2 < 1) by changing its length."),
           ("Işın: rezonatör; dalga boyu 1064 nm, uzunluk 300 mm, R1 = 500 mm, R2 = 400 mm, mod TEM00.",
            "Beam: resonator; wavelength 1064 nm, length 300 mm, R1 = 500 mm, R2 = 400 mm, mode TEM00."),
           ("g1 = 1 − L/R1 = 0,4, g2 = 0,25, çarpım 0,1: rezonatör kararlı, mod kaplar arasında sınırlı bir bel yapar.",
            "g1 = 1 − L/R1 = 0.4, g2 = 0.25, product 0.1: the resonator is stable, and the mode has a bounded waist between the mirrors."),
           ("Uzunluğu 300 mm'den 1000 mm'ye kadar artırın. Hangi aralıklarda rezonatör kararlı?",
            "Increase the length from 300 mm to 1000 mm. In which ranges is the resonator stable?"),
           ("0-400 mm ve 500-900 mm. 400 ile 500 mm arasında g1·g2 < 0, 900 mm'nin üstünde g1·g2 > 1 olur. Sınırlarda mod büyüklüğü sonsuza gider.",
            "0-400 mm and 500-900 mm. Between 400 and 500 mm g1·g2 < 0, above 900 mm g1·g2 > 1. At the edges the mode size grows without bound."),
           ("Paraksiyel Gauss optiği; aynaların açıklığı, kırınım kayıpları ve kazanç ortamının merceklenmesi yoktur.",
            "Paraxial Gaussian optics; no mirror apertures, diffraction losses or thermal lensing of the gain medium."),
           check=_cavity),
    Guided("pockels", "polar", "pockels", {"lam": "632.8", "crystal": "KD*P", "volts": "1000", "analyser": "90"},
           ("Pockels hücresi: KD*P'nin yarım dalga gerilimi", "Pockels cell: the half-wave voltage of KD*P"),
           ("Bir elektro-optik kristalin ışığı açıp kapamak için gereken gerilimi (Vπ) bulmak.",
            "Find the voltage (V_pi) at which an electro-optic crystal switches light on and off."),
           ("Polarizasyon: Pockels; dalga boyu 632.8 nm, kristal KD*P, gerilim 1000 V, analizör 90° (çapraz).",
            "Polarisation: Pockels; wavelength 632.8 nm, crystal KD*P, voltage 1000 V, analyser 90° (crossed)."),
           ("Bilgi kutusu Vπ ≈ 3,73 kV verir: λ / (2 no³ r63). 1000 V'ta gecikme 48°, çapraz analizörden az ışık geçer.",
            "The info box gives V_pi ≈ 3.73 kV: λ / (2 no³ r63). At 1000 V the retardance is 48°, and little light passes the crossed analyser."),
           ("Gerilimi Vπ'ye getirin: geçen ışık ne olur? Sonra dalga boyunu 1064 nm yapın: Vπ kaç kV olur?",
            "Set the voltage to V_pi: what happens to the transmitted light? Then set the wavelength to 1064 nm: what is V_pi in kV?"),
           ("Vπ'de polarizasyon 90° döner ve ışığın tamamı geçer. 1064 nm'de Vπ ≈ 6,4 kV, veri sayfalarındaki değerle aynı; λ ile orantılı, kırılma "
            "indisi azaldığı için biraz daha fazla.",
            "At V_pi the polarisation turns by 90° and all the light passes. At 1064 nm V_pi ≈ 6.4 kV, the value of data sheets; it goes with λ, a "
            "little more because the index is lower."),
           ("Elektro-optik katsayı sabit alınır; sıcaklık, piezo-elektrik rezonanslar ve elektrot kenarları yoktur.",
            "The electro-optic coefficient is constant; temperature, piezoelectric resonances and electrode edges are left out."),
           check=_pockels),
    Guided("airy", "waves", "circle", {"lam": "632.8", "size": "1", "place": "far", "z": "1"},
           ("Airy diski: ilk karanlık halka", "Airy disc: the first dark ring"),
           ("Dairesel bir açıklığın kırınım deseninde ilk karanlık halkanın yarıçapını ölçmek (1,22 λ z / D).",
            "Measure the radius of the first dark ring in the diffraction pattern of a circular opening (1.22 λ z / D)."),
           ("Kırınım: dairesel delik; dalga boyu 632.8 nm, çap 1 mm, uzak alan, uzaklık 1 m.",
            "Diffraction: round hole; wavelength 632.8 nm, diameter 1 mm, far field, distance 1 m."),
           ("Merkezde parlak bir disk ve sönükleşen halkalar. İlk karanlık halka 0,772 mm yarıçapında: 1,22 × 632,8 nm × 1 m / 1 mm.",
            "A bright disc in the centre and fading rings. The first dark ring has a radius of 0.772 mm: 1.22 × 632.8 nm × 1 m / 1 mm."),
           ("Çapı 0,5 mm yapın. Halka ne olur? Bu, bir teleskobun ayırma gücü için ne söyler?",
            "Set the diameter to 0.5 mm. What happens to the ring? What does this say about the resolving power of a telescope?"),
           ("Yarıçap iki katına, 1,544 mm'ye çıkar. Açıklık büyüdükçe disk küçülür: büyük aynalı teleskoplar daha yakın iki yıldızı ayırır (Rayleigh ölçütü).",
            "The radius doubles to 1.544 mm. The larger the opening, the smaller the disc: telescopes with large mirrors separate closer stars "
            "(Rayleigh criterion)."),
           ("Skaler kırınım, tek dalga boyu ve düz dalga; açıklığın kenar kalınlığı ve polarizasyon yoktur.",
            "Scalar diffraction, one wavelength and a plane wave; no edge thickness of the opening and no polarisation."),
           check=_airy),
    Guided("ar", "film", "ar", {"stack": "MgF2 q", "front": "air", "back": "BK7", "lam0": "550", "from": "440", "to": "800", "angle": "0"},
           ("Yansıma önleyici kaplama: neden sıfıra inmiyor?", "Anti-reflection coating: why does it not reach zero?"),
           ("Çeyrek dalga MgF2 kaplamanın cam yüzeyin yansımasını ne kadar düşürdüğünü görmek.",
            "See how far a quarter-wave MgF2 coating lowers the reflection of a glass surface."),
           ("İnce film: yansıma önleyici; katman MgF2 q, ön ortam hava, alt taş BK7, tasarım dalga boyu 550 nm, 440-800 nm, 0°.",
            "Thin film: antireflection; layer MgF2 q, front air, substrate BK7, design wavelength 550 nm, 440-800 nm, 0°."),
           ("Çıplak BK7 550 nm'de %4,24 yansıtır; kaplama bunu %1,25'e indirir. Eğri 550 nm'de en düşük, iki uçta yükselir.",
            "Bare BK7 reflects 4.24 % at 550 nm; the coating brings this down to 1.25 %. The curve is lowest at 550 nm and rises at both ends."),
           ("Yansıma neden sıfır olmuyor? Hangi kırılma indisli bir katman sıfır verirdi?",
            "Why is the reflection not zero? A layer of which index would give zero?"),
           ("Sıfır için n1 = √(n0·ns) = 1,232 gerekir; MgF2 1,38. Daha düşük indisli dayanıklı malzeme olmadığı için iki-üç katlı kaplama kullanılır "
            "(Üç katlı AR deneyine bakın).",
            "Zero needs n1 = √(n0·ns) = 1.232; MgF2 has 1.38. No durable material has a lower index, so two- or three-layer coatings are used (see "
            "the three-layer AR experiment)."),
           ("Katmanlar düzgün, homojen ve kayıpsız; yüzey pürüzlülüğü ve gözenekler yoktur.",
            "The layers are flat, uniform and lossless; no surface roughness or pores."),
           check=_ar),
    Guided("threshold", "laser", "on", {"medium": "Nd:YAG", "crystal": "10", "cav": "150", "spot": "200", "out": "5", "loss": "2", "pump": "0.3"},
           ("Lazer eşiği: ne zaman ışık verir?", "Laser threshold: when does it start to shine?"),
           ("Pompa gücü eşiği geçince lazerin nasıl başladığını ve çıkış aynasının eşiği ve verimi nasıl değiştirdiğini görmek.",
            "See how the laser starts once the pump passes threshold, and how the output mirror changes threshold and efficiency."),
           ("Lazer: açılış ve sürekli çıkış; ortam Nd:YAG, kristal 10 mm, kovuk 150 mm, leke 200 µm, çıkış aynası %5, öbür kayıp %2, pompa 0.3 W.",
            "Laser: switching on; medium Nd:YAG, crystal 10 mm, cavity 150 mm, spot 200 µm, output mirror 5 %, other loss 2 %, pump 0.3 W."),
           ("Eşik ≈ 102 mW, eğim verimi ≈ %43,7. Açılışta çıkış birkaç sönen salınım (relaksasyon salınımları) yapıp sabitlenir.",
            "Threshold ≈ 102 mW, slope efficiency ≈ 43.7 %. At switch-on the output makes a few dying oscillations (relaxation oscillations) and settles."),
           ("Çıkış aynasının geçirgenliğini %10 yapın. Eşik ve eğim nasıl değişir? Neden?",
            "Set the output mirror to 10 %. How do threshold and slope change? Why?"),
           ("Eşik ≈ 180 mW'a çıkar, eğim ≈ %51,1'e yükselir: daha fazla kayıp için daha fazla kazanç gerekir, ama çıkan ışığın kayıplar içindeki payı artar. "
            "En iyi çıkış aynası ikisinin dengesidir.",
            "The threshold rises to ≈ 180 mW and the slope to ≈ 51.1 %: more loss needs more gain, but the useful output takes a larger share of the "
            "losses. The best output mirror balances the two."),
           ("Hız denklemleri, tek mod ve düzgün pompa; ısıl mercek ve uzaysal yanma yoktur. Lazer güvenlik sınıfı hesaplanmaz.",
            "Rate equations, one mode and uniform pumping; no thermal lensing or spatial hole burning. No laser safety class is calculated."),
           check=_laser),
    Guided("bbo", "shg", "BBO", {"lam": "1064", "type": "1", "length": "5", "intensity": "100", "tilt": "0"},
           ("İkinci harmonik: BBO'nun faz uyum açısı", "Second harmonic: the phase-matching angle of BBO"),
           ("1064 nm'den 532 nm üretmek için BBO kristalinin hangi açıyla kesileceğini ve açıya ne kadar duyarlı olduğunu bulmak.",
            "Find the angle at which BBO is cut to make 532 nm from 1064 nm, and how sensitive it is to that angle."),
           ("İkinci harmonik: BBO; dalga boyu 1064 nm, tip I, uzunluk 5 mm, şiddet 100 MW/cm², eğim 0.",
            "Second harmonic: BBO; wavelength 1064 nm, type I, length 5 mm, intensity 100 MW/cm², tilt 0."),
           ("Faz uyum açısı θ ≈ 22,8° (Kato'nun ölçümüyle aynı). Kristal boyunca yeşil güç büyür.",
            "Phase-matching angle θ ≈ 22.8° (the same as Kato's measurement). The green power grows along the crystal."),
           ("Eğimi 0.5 mrad, sonra 1 mrad yapın. Dönüşüm ne olur?", "Set the tilt to 0.5 mrad, then to 1 mrad. What happens to the conversion?"),
           ("0,5 mrad'da dönüşüm yaklaşık yarıya iner, 1 mrad'da neredeyse kalmaz (yaklaşık %2). Kabul açısı (tam genişlik) 5 mm'lik kristalde yaklaşık 1 mrad; "
            "uzun kristal daha çok dönüştürür ama daha dar açı ister.",
            "At 0.5 mrad the conversion falls to about half, at 1 mrad almost nothing is left (about 2 %). The acceptance (full width) of the 5 mm crystal "
            "is about 1 mrad; a longer crystal converts more but needs a narrower angle."),
           ("Düz dalga, sürekli ışın; demet yürümesi, ısınma ve ikinci harmoniğin soğurulması basitleştirilmiştir.",
            "Plane wave, continuous light; beam walk-off, heating and absorption of the second harmonic are simplified."),
           check=_shg),
    Guided("fiber", "photon", "fiber", {"lam": "1550", "core": "8.2", "delta": "0.36"},
           ("Fiber: sıfır dağılım neden veri sayfasından farklı?", "Fibre: why is the zero dispersion not the data sheet's?"),
           ("SMF-28 benzeri bir fiberde dağılımın sıfır olduğu dalga boyunu bulmak ve modelin gerçek fiberden nerede ayrıldığını tartışmak.",
            "Find the wavelength at which the dispersion of an SMF-28-like fibre is zero, and discuss where the model departs from the real fibre."),
           ("Fotonik: fiber; dalga boyu 1550 nm, çekirdek çapı 8.2 µm, Δ = %0.36.",
            "Photonics: fibre; wavelength 1550 nm, core diameter 8.2 µm, Δ = 0.36 %."),
           ("Tek modlu fiber; dağılım grafiği 1297 nm civarında sıfırdan geçer. Corning SMF-28 veri sayfası 1304-1324 nm verir.",
            "A single-mode fibre; the dispersion graph crosses zero near 1297 nm. The Corning SMF-28 data sheet gives 1304-1324 nm."),
           ("Model neden 7-27 nm aşağıda kalıyor? Hangi varsayımlar sıfırı kaydırır?",
            "Why does the model fall 7-27 nm short? Which assumptions move the zero?"),
           ("Model basamak profilli, Δ dalga boyundan bağımsız ve çekirdek katkısını yalnız saf silikadan alıyor. Gerçek fiberde Ge katkılı çekirdeğin "
            "malzeme dağılımı ve dereceli profil dalga kılavuzu dağılımını değiştirir; üretim toleransı da aralığı açar.",
            "The model has a step profile, a Δ independent of wavelength, and takes the core material from pure silica. In the real fibre the material "
            "dispersion of the Ge-doped core and the graded profile change the waveguide dispersion; manufacturing tolerance widens the range."),
           ("Zayıf yönlendirme (LP modları), dairesel ve düz fiber; bükülme, çift kırılma ve polarizasyon mod dağılımı yoktur.",
            "Weak guidance (LP modes), a round and straight fibre; no bending, birefringence or polarisation mode dispersion."),
           check=_fiber),
)


# ------------------------------------------------------------------------------------- prediction first, data for each student
PREDICT = {
    "cavity": ("Aynalar arası uzaklık arttıkça rezonatör hep kararlı kalır mı? Kararsız aralıklar varsa nerede olabilir?",
               "As the distance between the mirrors grows, does the resonator stay stable? If there are unstable ranges, where could they be?"),
    "pockels": ("Kristale gerilim uyguladıkça çapraz analizörden geçen ışık nasıl değişir? Yarım dalga gerilimi volt mertebesinde mi, kilovolt mertebesinde mi?",
                "As voltage is put on the crystal, how does the light through the crossed analyser change? Is the half-wave voltage volts or kilovolts?"),
    "airy": ("Dairesel bir açıklığın uzaktaki görüntüsü neye benzer? Açıklık küçülünce halkalar büyür mü, küçülür mü?",
             "What does the far image of a round opening look like? When the opening gets smaller, do the rings grow or shrink?"),
    "ar": ("Çeyrek dalga MgF2 kaplama camın yansımasını sıfıra indirir mi? Hangi dalga boylarında en etkili olur?",
           "Does a quarter-wave MgF2 coating bring the reflection of the glass down to zero? At which wavelengths does it work best?"),
    "threshold": ("Pompa gücü artırıldıkça çıkış gücü nasıl değişir: hemen mi başlar, bir eşikten sonra mı? Grafik nasıl bir çizgi olur?",
                  "As the pump power grows, how does the output change: does it start at once or after a threshold? What kind of line is the graph?"),
    "bbo": ("Kristal faz uyumu açısından biraz eğilince ikinci harmonik ne kadar azalır: biraz mı, neredeyse tamamen mi?",
            "When the crystal is tilted a little from the phase-matching angle, how much does the second harmonic drop: a little, or nearly all of it?"),
    "fiber": ("Tek modlu fiberin dispersiyonu hangi dalga boyu yakınında sıfırdan geçer: 850 nm, 1310 nm ya da 1550 nm?",
              "Near which wavelength does the dispersion of a single-mode fibre cross zero: 850 nm, 1310 nm or 1550 nm?"),
}


def _pick(rng, values):
    return values[int(rng.integers(len(values)))]


def _v_cavity(rng):
    return {"r1": _pick(rng, ("500", "600", "750", "1000")), "r2": _pick(rng, ("400", "500", "600"))}


def _a_cavity(f):
    from optics_lab import beams as B
    r1, r2 = float(f["r1"]), float(f["r2"])
    g = B.Resonator(float(f["length"]) * 1e-3, r1 * 1e-3, r2 * 1e-3, float(f["lam"]) * 1e-9).g
    return [(("başlangıçta g1·g2", "g1·g2 at the start"), float(np.prod(g)), ""),
            (("kararlılığın bittiği uzunluk, küçük yarıçap", "length where stability ends, the smaller radius"), min(r1, r2), "mm"),
            (("yeniden kararlı olduğu uzunluk, büyük yarıçap", "length where it is stable again, the larger radius"), max(r1, r2), "mm"),
            (("son kararlı uzunluk, R1 + R2", "last stable length, R1 + R2"), r1 + r2, "mm")]


def _v_pockels(rng):
    return {"lam": _pick(rng, ("532", "632.8", "780", "850"))}


def _a_pockels(f):
    from optics_lab import polarization as P
    return [(("V_π, bu dalga boyunda", "V_π at this wavelength"), P.half_wave_voltage("KD*P", float(f["lam"]) * 1e-3) / 1000, "kV"),
            (("V_π, 1064 nm", "V_π at 1064 nm"), P.half_wave_voltage("KD*P", 1.064) / 1000, "kV")]


def _v_airy(rng):
    return {"lam": _pick(rng, ("532", "632.8", "650")), "size": _pick(rng, ("0.6", "0.8", "1", "1.2", "1.5")), "z": _pick(rng, ("1", "1.5", "2"))}


def _a_airy(f):
    from optics_lab import diffraction as D
    lam, d, z = float(f["lam"]) * 1e-9, float(f["size"]) * 1e-3, float(f["z"])
    return [(("ilk karanlık halkanın yarıçapı, 1,22 λz/D", "radius of the first dark ring, 1.22 λz/D"), D.airy_radius(d, lam, z) * 1e3, "mm"),
            (("çap yarıya inince", "with half the diameter"), D.airy_radius(d / 2, lam, z) * 1e3, "mm")]


def _v_ar(rng):
    return {"lam0": _pick(rng, ("500", "550", "600", "650"))}


def _a_ar(f):
    from optics_lab import materials as M
    from optics_lab import thinfilm as T
    lam = float(f["lam0"]) * 1e-3
    ns = float(M.index("BK7", lam, 0))
    return [(("çıplak BK7'nin yansıması", "reflection of bare BK7"), 100 * float(T.spectrum("air", [], "BK7", [lam])["R"][0]), "%"),
            (("çeyrek dalga MgF2 ile", "with a quarter wave of MgF2"), 100 * float(T.spectrum("air", T.parse_stack("MgF2 q", lam), "BK7", [lam])["R"][0]), "%"),
            (("sıfır yansıma verecek kırılma indisi, √ns", "index that would give zero reflection, √ns"), ns ** 0.5, "")]


def _v_threshold(rng):
    return {"out": _pick(rng, ("3", "4", "5", "6", "8"))}


def _a_threshold(f):
    from optics_lab import laser as L
    a, b = L.Laser(out=float(f["out"]) / 100, pump=float(f["pump"])), L.Laser(out=0.10, pump=float(f["pump"]))
    return [(("eşik", "threshold"), 1000 * a.threshold(), "mW"), (("eğim verimi", "slope efficiency"), 100 * a.slope(), "%"),
            (("%10 çıkış aynasıyla eşik", "threshold with a 10 % output mirror"), 1000 * b.threshold(), "mW"),
            (("%10 çıkış aynasıyla eğim", "slope with a 10 % output mirror"), 100 * b.slope(), "%")]


def _v_bbo(rng):
    return {"lam": _pick(rng, ("800", "1030", "1064"))}


def _a_bbo(f):
    from optics_lab import nonlinear as NL
    lam = float(f["lam"]) * 1e-3
    t = NL.match("BBO", lam, 1)
    return [(("I. tip faz uyumu açısı", "type I phase-matching angle"), float(np.degrees(t)), "°"),
            (("5 mm kristalin açı kabulü", "angular acceptance of the 5 mm crystal"), 1000 * NL.acceptance("BBO", lam, 1, t, 0.0, 5e-3), "mrad")]


def _v_fiber(rng):
    return {"core": _pick(rng, ("7.5", "8.2", "9")), "delta": _pick(rng, ("0.33", "0.36", "0.4"))}


def _a_fiber(f):
    from scipy.optimize import brentq

    from optics_lab import photonics as PH
    fb = PH.Fiber(core=float(f["core"]) * 1e-6, delta=float(f["delta"]) / 100)
    return [(("modelin sıfır dispersiyon dalga boyu", "zero-dispersion wavelength of the model"), brentq(fb.dispersion, 1.1e-6, 1.6e-6) * 1e9, "nm")]


VARIANT = {"cavity": _v_cavity, "pockels": _v_pockels, "airy": _v_airy, "ar": _v_ar, "threshold": _v_threshold, "bbo": _v_bbo, "fiber": _v_fiber}
ANSWERS = {"cavity": _a_cavity, "pockels": _a_pockels, "airy": _a_airy, "ar": _a_ar, "threshold": _a_threshold, "bbo": _a_bbo, "fiber": _a_fiber}

GUIDED = tuple(replace(g, predict=PREDICT[g.key], variant=VARIANT.get(g.key), answers=ANSWERS.get(g.key), deeper=DEEPER[g.key], research=RESEARCH[g.key])
               for g in _GUIDED)
