# Sirah: Abu Dzar dan air zamzam (HR Muslim 2473a sahaja; riwayat Bukhari 3522 berbeza dan TIDAK digabungkan).
# TANPA manusia: Rasulullah, Abu Dzar dan kaum Ghifar TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda).
# Kaabah, telaga zamzam (binaan rendah berlabel), laluan bertitik dan khemah sahaja. Tawaf TIDAK dianimasikan pada babak sirah;
# pada babak "hari ini" blok putih bertawaf LAWAN ARAH JAM (sudut BERTAMBAH dengan masa).
# Orientasi (sama seperti hajarulaswad.py dan kunci.py): +y utara, +x timur. Hajarul Aswad di sudut (+x, -y). Telaga zamzam di sebelah TIMUR Kaabah (ilustrasi, bukan skala).
# Perkampungan Ghifar diletakkan di barat laut (ilustrasi; tiada lokasi disebut dalam suara).
from madlib import well, dots
from ezlib import *
random.seed(30)
SC = [["Tiga puluh hari dan malam di Makkah,", "tanpa makanan,", "hanya air zamzam."],
      ["Abu Dzar, dari kabilah Ghifar,", "datang ke Makkah", "selepas mendengar berita tentang seorang Nabi."],
      ["Kemudian Rasulullah datang,", "menyentuh Hajarul Aswad,", "bertawaf, lalu bersolat.", "Abu Dzar memberi salam kepada Baginda.", "Katanya: tiada makanan bagiku", "selain air zamzam,", "dan aku tidak berasa lapar.", "Sabda Baginda: ia air yang berkat,", "ia makanan yang mengenyangkan.", "Hadis riwayat Muslim."],
      ["Abu Dzar pulang kepada kaumnya,", "dan separuh daripada mereka memeluk Islam."],
      ["Ketika umrah, minumlah air zamzam,", "dan ingatlah kisah ini.", "Pengajarannya: carilah kebenaran dengan sabar.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-dzar-dan-zamzam.json")); T1, T2, T3, T4, T5 = S.TS
t_tanpa = S.t("tanpa"); t_hanya = S.t("hanya"); t_dari = S.t("dari", 1); t_datang = S.t("datang", 1); t_selepas = S.t("selepas", 1)
t_sentuh = S.t("menyentuh", 2); t_tawaf = S.t("bertawaf", 2); t_salam = S.t("salam", 2); t_katanya = S.t("Katanya", 2); t_selain = S.t("selain", 2); t_lapar = S.t("lapar", 2)
t_sabda = S.t("Sabda", 2); t_berkat = S.t("berkat", 2); t_kenyang = S.t("mengenyangkan", 2); t_hadis = S.t("Hadis", 2)
t_pulang = S.t("pulang", 3); t_separuh = S.t("separuh", 3); t_islam = S.t("Islam", 3)
t_minum = S.t("minumlah", 4); t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
KS, KH = 2.4, 2.8; HX = KS / 2
CORNER = (HX + 0.06, -HX - 0.06, 1.05)
ZZ = (HX + 3.4, -0.6)                 # telaga zamzam, timur Kaabah
GH = (-13.5, 15.0)                    # perkampungan Ghifar (ilustrasi)
PEAKS = [(28 * math.cos(a) * random.uniform(0.9, 1.3), 28 * math.sin(a) * random.uniform(0.9, 1.3), random.uniform(5, 9), random.uniform(6, 9)) for a in [0.4 + 6.283 * k / 9 for k in range(9)]]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, max(0.0, (math.hypot(x, y) - 9.0) / 8.0)) * (1 - 0.85 * math.exp(-(((x - GH[0]) / 5.0) ** 2 + ((y - GH[1]) / 5.0) ** 2)))
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
TENTS = [(GH[0] + 2.6 * math.cos(6.283 * k / 10) * (1 + 0.25 * (k % 2)), GH[1] + 2.4 * math.sin(6.283 * k / 10) * (1 + 0.25 * (k % 2)), 0.6 * k) for k in range(10)]
PATH = [(GH[0] + 1.5, GH[1] - 1.5), (-9.5, 10.5), (-6.5, 6.5), (-4.2, 3.4)]
TAWAF = [(random.uniform(3.2, 5.3), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(150)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); placed = 0
    while placed < 130:   # rumah Makkah lama, di luar kawasan lapang Kaabah dan laluan barat laut
        a = random.uniform(0, 6.283); r = random.uniform(10.5, 19.0); x, y = r * math.cos(a), r * math.sin(a)
        if math.hypot(x - GH[0], y - GH[1]) < 6.5 or (x < -4 and y > 4 and abs((y - 3.4) - (x + 4.2) * (-11.6 / 9.3)) < 2.6): continue
        sx, sy = random.uniform(0.7, 1.6), random.uniform(0.7, 1.6); tone = random.uniform(0.88, 1.08)
        sc.box(x, y, hgt(x, y) - 0.1, sx, sy, random.uniform(0.55, 1.3), (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone)); placed += 1
    sc.box(0, 0, 0, KS, KS, KH, (26, 24, 26), top=(40, 38, 40)); sc.box(0, 0, KH * 0.68, KS + 0.06, KS + 0.06, 0.24, (212, 170, 70))
    return sc
def days(t): return int(round(1 + 29 * clamp((t - 0.2) / max(1.0, t_hanya - 0.2))))
def dynamic(t):
    d = Scene(); glows = []; modern = t >= T5
    d.box(HX + 0.05, -HX - 0.05, 0.98, 0.26, 0.26, 0.24, (196, 198, 204), rot=0.785); d.box(HX + 0.07, -HX - 0.07, 1.03, 0.15, 0.15, 0.14, (30, 26, 28), rot=0.785)   # sudut Hajarul Aswad (ilustrasi)
    if t_sentuh - 0.2 < t < t_tawaf + 0.4: glows.append((CORNER[0], CORNER[1], CORNER[2], 0.55 + 0.1 * math.sin(t * 6)))
    if modern:
        d.quad((-7.6, -7.6, 0.03), (7.6, -7.6, 0.03), (7.6, 7.6, 0.03), (-7.6, 7.6, 0.03), (238, 232, 218), layer=1, ds=True)
        for i in range(13):   # Hijr Ismail di sisi utara
            a_ = math.pi * i / 12.0; d.box(1.5 * math.cos(a_), HX + 1.5 * math.sin(a_), 0, 0.42, 0.16, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
        n = int(len(TAWAF) * smooth((t - T5) / 1.5))
        for r, ph, sp in TAWAF[:n]:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
            ang = ph + t * 0.42 * sp; d.box(r * math.cos(ang), r * math.sin(ang), 0.05, 0.22, 0.22, 0.32, (248, 246, 240), rot=ang)
    else:
        well(d, ZZ[0], ZZ[1], 0.02, s=1.5, t=t)
        if t < T2 or t_katanya - 0.3 < t < T4: glows.append((ZZ[0], ZZ[1], 0.4, 0.6 + 0.1 * math.sin(t * 4)))
        if T2 < t < T3 + 0.5: dots(d, PATH, smooth((t - t_datang + 0.3) / max(1.5, T3 - 0.2 - t_datang)), hgt, step=0.6, size=0.2)
        if T4 - 0.3 < t: dots(d, PATH[::-1], smooth((t - t_pulang + 0.2) / 1.6), hgt, step=0.6, size=0.2, col=(120, 220, 150))
    if not modern or t < T5 + 0.5:
        for k, (x, y, rot) in enumerate(TENTS):   # khemah kaum Ghifar; separuh bertukar hijau pada "separuh ... memeluk Islam"
            z = hgt(x, y); on = k % 2 == 0 and t > t_separuh + 0.25 * (k // 2); c = (60, 150, 100) if on else (196, 170, 132)
            d.pyramid(x, y, z, 0.62, 0.8, c, n=4, rot=rot, emit=on)
    return d, glows
ZT = (ZZ[0], ZZ[1], 0.3); GT = (GH[0], GH[1], 0.5)
K = [(0.0, (ZZ[0] + 4.2, ZZ[1] - 6.0, 3.4), (ZZ[0] - 1.6, ZZ[1] + 0.2, 0.9)), (T2 - 0.2, (ZZ[0] + 3.4, ZZ[1] - 5.0, 2.8), (ZZ[0] - 1.4, ZZ[1] + 0.2, 0.8)),
     (T2 + 1.4, (-24, 30, 19), (-8.5, 9.5, 0.5)), (t_datang, (-22, 28, 17), (-8.0, 9.0, 0.5)), (T3 - 0.2, (-12, 16, 10), (-3.0, 3.0, 0.8)),
     (t_sentuh + 0.4, (HX + 5.6, -HX - 5.2, 2.6), (HX - 0.2, -HX + 0.2, 1.2)), (t_tawaf + 0.6, (HX + 6.6, -HX - 6.6, 3.6), (0.4, -0.2, 1.2)), (t_salam, (HX + 7.6, -HX - 7.4, 4.4), (0.8, -0.2, 1.1)),
     (t_katanya + 1.0, (ZZ[0] + 2.6, ZZ[1] - 3.6, 1.9), ZT), (t_lapar, (ZZ[0] + 2.2, ZZ[1] - 3.2, 1.7), ZT), (t_sabda + 1.0, (ZZ[0] + 3.8, ZZ[1] - 5.4, 3.0), (ZZ[0] - 1.6, ZZ[1] + 0.2, 0.9)),
     (T4 - 0.2, (ZZ[0] + 4.4, ZZ[1] - 6.2, 3.5), (ZZ[0] - 1.6, ZZ[1] + 0.2, 0.9)),
     (t_pulang + 1.3, (-20, 26, 13), (-9.5, 10.5, 0.5)), (t_separuh + 0.4, (GH[0] - 8.5, GH[1] + 12.5, 9.5), GT), (T5 - 0.3, (GH[0] - 7.5, GH[1] + 11.5, 8.8), GT),
     (T5 + 1.5, (15, -17, 12), (0, 0, 1.0)), (t_peng, (13, -15, 10), (0, 0, 1.0)), (t_follow, (15, -17, 12), (0, 0, 1.0)), (S.END, (17, -15, 13), (0, 0, 1.0))]
def cam(t):
    p, g = camera(K, t, lift=0)
    if T5 - 0.3 < t < T5 + 1.5: p[2] += 13.0 * math.sin(math.pi * (t - T5 + 0.3) / 1.8)   # naik tinggi ketika berpindah dari perkampungan ke Kaabah
    return p, g
def env(t):
    if t < T2: return pmix("day", "night", 0.5 - 0.5 * math.cos(t * 2.6))
    if t < T3: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("day", "dawn", (t - T4) / 2.0)
    return pmix("dawn", "day", (t - T5) / 1.5)
def overlay(base, d, t, proj):
    if 0.2 < t < T2 - 0.1:
        a = clamp((t - 0.2) / 0.3) * clamp((T2 - 0.1 - t) / 0.3); paste(base, pill((("Hari ", INK), (str(days(t)), GOLDT)), 64, pad=(50, 28)), W / 2, 620, a, 1.0)
run(dict(S=S, tag="abz", out=os.environ.get("OUT", "abudzar.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("30 hari ", GOLDT), ("dan malam", INK)], 330), (t_hanya - 0.1, [("Hanya ", INK), ("air zamzam", GOLDT)], 462)],
    labels=[("Telaga zamzam", None, (ZZ[0], ZZ[1], 0.7), 0.9, T2 - 0.4, GOLDT), ("Kabilah Ghifar", None, (GH[0], GH[1], 1.2), t_dari, t_selepas, INK), ("Makkah", None, (0, 0, KH + 0.4), t_datang, T3 - 0.3, INK),
            ("Hajarul Aswad", None, CORNER, t_sentuh, t_salam - 0.2, GOLDT), ("Telaga zamzam", None, (ZZ[0], ZZ[1], 0.7), t_selain - 0.3, T4 - 0.3, GOLDT),
            ("Kaum Ghifar", None, (GH[0], GH[1], 1.2), t_pulang + 1.2, T5 - 0.4, INK)],
    caps=[(T2 + 0.2, t_datang - 0.2, [("Abu Dzar, ", GOLDT), ("kabilah Ghifar", INK)]), (t_selepas - 0.1, T3 - 0.2, [("Berita tentang ", INK), ("seorang Nabi", GOLDT)]),
          (t_sentuh - 0.1, t_tawaf - 0.2, [("Menyentuh ", INK), ("Hajarul Aswad", GOLDT)]), (t_tawaf - 0.1, t_salam - 0.6, [("Bertawaf, ", INK), ("lalu bersolat", GOLDT)]),
          (t_salam - 0.5, t_katanya - 0.2, [("Abu Dzar ", GOLDT), ("memberi salam", GRN)]), (t_katanya + 0.4, t_lapar - 0.6, [("Hanya ", INK), ("air zamzam", GOLDT)]),
          (t_lapar - 0.5, t_sabda - 0.2, [("Tidak ", INK), ("berasa lapar", GRN)]), (t_sabda + 0.6, t_kenyang - 0.6, [("\u201cAir yang ", INK), ("berkat\u201d", GOLDT)]),
          (t_kenyang - 0.5, t_hadis - 0.2, [("\u201cMakanan yang ", INK), ("mengenyangkan\u201d", GOLDT)]), (t_hadis - 0.1, T4 - 0.2, [("HR ", INK), ("Muslim", GOLDT)]),
          (T4 + 0.2, t_separuh - 0.2, [("Pulang kepada ", INK), ("kaumnya", GOLDT)]), (t_separuh - 0.1, T5 - 0.2, [("Separuh ", GRN), ("memeluk Islam", INK)]),
          (T5 + 0.3, t_ingat - 0.2, [("Minumlah ", INK), ("air zamzam", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Cari kebenaran ", GRN), ("dengan sabar", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Carilah kebenaran dengan sabar", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4]], "ticks": [t_separuh + 0.25 * k for k in range(5)], "riser_end": t_berkat, "shimmer": t_berkat, "water": True, "pop": [t_follow, t_untuk]}))
