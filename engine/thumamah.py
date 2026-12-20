# Sirah: Thumamah bin Uthal (HR Bukhari 4372, Muslim 1764). TANPA manusia: Rasulullah, Thumamah dan sahabat TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Tali pada tiang sahaja; laluan bertitik; tawaf tidak dianimasikan.
from madlib import *
random.seed(88)
SC = [["Seorang tawanan diikat di tiang Masjid Nabawi.", "Beberapa hari kemudian,", "beliau memeluk Islam."],
      ["Inilah kisah Thumamah bin Uthal,", "dari Bani Hanifah."],
      ["Rasulullah bertanya kepadanya:", "apa yang ada padamu,", "wahai Thumamah?", "Soalan itu berulang pada hari berikutnya,", "dan hari selepas itu."],
      ["Lalu Baginda bersabda:", "lepaskan Thumamah.", "Beliau pergi mandi di kebun kurma berhampiran masjid,", "masuk semula,", "lalu mengucap syahadah."],
      ["Katanya, beliau ditawan ketika mahu menunaikan umrah.", "Baginda menyuruhnya menunaikan umrah itu.", "Hadis riwayat Bukhari dan Muslim."],
      ["Hari ini, jemaah solat di Masjid Nabawi,", "masjid yang sama.", "Pengajarannya: kemaafan boleh membuka hati.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-thumamah.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_tiang = S.t("tiang"); t_beberapa = S.t("Beberapa"); t_memeluk = S.t("memeluk"); t_bani = S.t("Bani", 1)
t_apa = S.t("apa", 2); t_soalan = S.t("Soalan", 2); t_berikut = S.t("berikutnya", 2); t_selepas = S.t("selepas", 2)
t_lepas = S.t("lepaskan", 3); t_pergi = S.t("pergi", 3); t_kebun = S.t("kebun", 3); t_masuk = S.t("masuk", 3); t_syahadah = S.t("syahadah", 3)
t_katanya = S.t("Katanya", 4); t_suruh = S.t("menyuruhnya", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_sama = S.t("sama", 5); t_peng = S.t("Pengajarannya", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
hgt, col = mk_terrain()
PIL = PILLARS[3]                      # tiang bertali: barisan hadapan bahagian berbumbung, menghadap halaman
GAR = (-7.5, 3.0)                     # kebun kurma berhampiran masjid (ilustrasi)
DOOR = (0.0, HYM + 0.3)               # pintu utara
PATH = [DOOR, (-2.0, HYM + 1.6), (-5.0, 3.6), (GAR[0] + 0.9, GAR[1] + 0.2)]
ROAD = [(0.0, -HYM - 1.0), (-1.5, -12.0), (-4.0, -26.0), (MAKKAH[0], MAKKAH[1] + 4.0)]
def build():
    sc = base_scene(hgt, col, palms=60, houses=110, hole=8.0, clear=[(GAR[0], GAR[1], 3.2), (-3.5, 3.5, 1.6), (-2.0, -14.0, 3.0)])
    for _ in range(16):
        a = random.uniform(0, 6.283); r = random.uniform(1.2, 2.9); palm(sc, hgt, GAR[0] + r * math.cos(a), GAR[1] + r * math.sin(a))
    return sc
def rope(d, t):
    px, py = PIL; f = ease((t - t_lepas - 0.15) / 0.5)   # f = 1: tali sudah jatuh ke tanah
    for k in range(3):
        z = lerp(0.26 + 0.09 * k, 0.02 + 0.03 * k, f); w = lerp(0.25, 0.34 + 0.08 * k, f)
        d.box(px + 0.1 * f * k, py + 0.16 * f, z, w, w, 0.055, ROPE, rot=0.3 * k * f, emit=True)
    for k in range(5): d.box(px + 0.12 + 0.11 * k, py + 0.2 + 0.05 * math.sin(k * 1.7), 0.02, 0.13, 0.06, 0.05, ROPE, rot=0.4 * math.sin(k), emit=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T6 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T6) / 0.9))
    if old > 0.03: rope(d, t)
    well(d, GAR[0], GAR[1], hgt(*GAR), 1.3, t)
    if T4 < t < T6:
        u1 = smooth((t - t_pergi) / max(0.8, t_kebun + 0.6 - t_pergi)); u2 = smooth((t - t_masuk) / max(0.6, t_syahadah - 0.3 - t_masuk)); fade = t < T5 + 0.6
        if fade: dots(d, PATH, u1, hgt); dots(d, PATH[::-1], u2, hgt, col=(120, 220, 160), lift=0.12)
    if T5 - 0.2 < t < T6:
        kaabah_icon(d, MAKKAH[0], MAKKAH[1], hgt(*MAKKAH), 2.6); dots(d, ROAD, smooth((t - t_suruh + 0.4) / 2.2), hgt, step=1.5, size=0.7)
    return d, glows
PZ = (PIL[0], PIL[1], 0.4)
K = [(0.0, (-9.0, 11.5, 7.5), (0, 0, 0.4)), (t_tiang + 0.3, (PIL[0] - 2.6, PIL[1] + 3.6, 1.9), PZ), (T2 - 0.2, (PIL[0] - 2.2, PIL[1] + 3.2, 1.7), PZ),
     (T2 + 1.4, (-21, 27, 17), (0, 0, 1.0)), (T3 - 0.2, (-19, 25, 15), (0, 0, 1.0)),
     (T3 + 1.2, (PIL[0] - 3.0, PIL[1] + 4.0, 2.2), PZ), (t_selepas + 1.0, (PIL[0] - 1.6, PIL[1] + 4.4, 2.0), PZ), (T4 - 0.1, (PIL[0] - 1.4, PIL[1] + 4.2, 1.9), PZ),
     (t_lepas + 0.9, (PIL[0] - 1.9, PIL[1] + 2.6, 1.5), (PIL[0], PIL[1], 0.2)), (t_pergi, (PIL[0] - 2.0, PIL[1] + 2.7, 1.5), (PIL[0], PIL[1], 0.2)),
     (t_kebun, (-6.0, 15.5, 10.5), (-3.6, 2.4, 0.2)), (T5 - 0.2, (-5.0, 14.5, 9.5), (-3.2, 2.2, 0.2)),
     (T5 + 1.6, (-1.0, 26, 19), (-3.0, -20, 0)), (T6 - 0.3, (-1.5, 22, 17), (-3.5, -22, 0)),
     (T6 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def daynight(t, c, w=1.5):   # satu malam berlalu, berpusat pada masa c
    return pmix("day", "night", 1 - abs(t - c) / w)
def env(t):
    if t < T2: return pmix("dusk", "day", (t - T2 + 1.0) / 1.0)
    if T3 < t < T4:
        if abs(t - t_berikut) < 1.5: return daynight(t, t_berikut)
        if abs(t - (t_selepas + 0.9)) < 1.5: return daynight(t, t_selepas + 0.9)
    if t >= T6: return pmix("day", "dusk", (t - T6) / 2.0)
    return PAL["day"]
run(dict(S=S, tag="thu", out=os.environ.get("OUT", "thumamah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Tawanan ", GOLDT), ("di tiang masjid", INK)], 330), (t_beberapa - 0.1, [("Kemudian ", INK), ("memeluk Islam", GRN)], 462)],
    labels=[("Tiang masjid", "tali terikat", (PIL[0], PIL[1], 0.6), t_tiang + 0.5, T2 - 0.3, INK), ("Madinah", None, (5.5, 6.0, 1.4), T2 + 1.0, T3 - 0.3, INK),
            ("Masjid", None, (0, -HYM, OH + 0.2), T2 + 1.0, T3 - 0.3, GOLDT),
            ("Tali dilepaskan", None, (PIL[0] + 0.2, PIL[1] + 0.2, 0.1), t_lepas + 0.7, t_pergi + 0.2, GRN),
            ("Kebun kurma", "berhampiran masjid", (GAR[0], GAR[1], 1.8), t_kebun + 0.2, T5 - 0.3, GRN), ("Masjid", None, (0, -HYM, OH + 0.2), t_kebun + 0.2, T5 - 0.3, INK),
            ("Makkah", "menunaikan umrah", (MAKKAH[0], MAKKAH[1], 6.5), t_suruh + 0.3, T6 - 0.3, GOLDT), ("Madinah", None, (0, 0, 1.2), T5 + 1.2, T6 - 0.3, INK),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_hari + 0.9, 999, GOLDT)],
    caps=[(T2 + 0.2, T3 - 0.2, [("Thumamah bin Uthal, ", GOLDT), ("Bani Hanifah", INK)]),
          (t_apa - 0.1, t_soalan - 0.2, [("\u201cApa yang ada padamu, wahai Thumamah?\u201d", INK)]), (t_soalan - 0.1, t_selepas - 0.25, [("Pada ", INK), ("hari berikutnya", GOLDT)]),
          (t_selepas - 0.15, T4 - 0.2, [("Dan ", INK), ("hari selepas itu", GOLDT)]), (t_lepas - 0.1, t_pergi - 0.2, [("\u201cLepaskan ", INK), ("Thumamah\u201d", GRN)]),
          (t_pergi + 0.3, t_masuk - 0.2, [("Mandi di ", INK), ("kebun kurma", GRN)]), (t_masuk - 0.1, t_syahadah - 0.3, [("Masuk semula ", INK), ("ke masjid", GOLDT)]),
          (t_syahadah - 0.2, T5 - 0.2, [("Mengucap ", INK), ("syahadah", GRN)]), (T5 + 0.3, t_suruh - 0.2, [("Ditawan ketika mahu ", INK), ("umrah", GOLDT)]),
          (t_suruh - 0.1, t_hadis - 0.2, [("Disuruh ", INK), ("menunaikan umrah", GOLDT)]), (t_hadis - 0.1, T6 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (T6 + 0.3, t_peng - 0.2, [("Masjid ", INK), ("yang sama", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Kemaafan ", GRN), ("membuka hati", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Kemaafan boleh membuka hati", white=[t_syahadah],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[0.05, 0.4], [t_lepas + 0.2, 0.5]], "ticks": [t_apa, t_berikut, t_selepas, t_masuk], "riser_end": t_syahadah, "shimmer": t_syahadah, "pop": [t_follow, t_untuk]}))
