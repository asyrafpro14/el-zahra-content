# Sirah: Baiah Aqabah. Tanpa susuk: Rasulullah dan para sahabat TIDAK digambarkan dalam apa-apa bentuk. Yang berbaiah hanya bendera kecil (tiada blok orang);
# pengutusan Mus'ab dan jalan hijrah hanya garisan bertitik emas pada peta. Arah: +y utara, +x timur. Mina di timur Makkah; Yathrib (Madinah) di utara.
from ezlib import *
random.seed(127)
SC = [["Sebelum hijrah,", "ada satu janji yang dibuat senyap-senyap."],
      ["Pada musim haji,", "dua belas orang dari Yathrib", "menemui Rasulullah di Aqabah,", "berhampiran Mina,", "lalu berbaiah kepada baginda."],
      ["Rasulullah mengutus Mus'ab bin Umair", "bersama mereka untuk mengajar Islam."],
      ["Pada musim haji selepas itu,", "lebih tujuh puluh orang", "datang pada waktu malam,", "dan berjanji melindungi baginda", "seperti melindungi keluarga sendiri."],
      ["Baiah inilah yang membuka", "jalan hijrah ke Madinah."],
      ["Hari ini, Masjid Baiah berdiri berhampiran Mina,", "mengenang peristiwa itu.", "Pengajarannya: perubahan besar bermula", "dengan kesetiaan sekumpulan kecil.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-baiah-aqabah.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_janji = S.t("janji"); t_dua = S.t("dua", 1); t_yathrib = S.t("Yathrib", 1); t_aqabah = S.t("Aqabah", 1); t_lalu = S.t("lalu", 1)
t_utus = S.t("mengutus", 2); t_ajar = S.t("mengajar", 2); t_lebih = S.t("lebih", 3); t_malam = S.t("malam", 3); t_berjanji = S.t("berjanji", 3); t_seperti = S.t("seperti", 3)
t_baiah = S.t("Baiah", 4); t_jalan = S.t("jalan", 4); t_madinah = S.t("Madinah", 4)
t_hari = S.t("Hari", 5); t_masjid = S.t("Masjid", 5); t_kenang = S.t("mengenang", 5); t_peng = S.t("Pengajarannya", 5); t_dengan = S.t("dengan", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
MKK, YT, AQ, MB = (-24.0, -8.0), (-10.0, 60.0), (-4.0, 4.2), (-6.0, 1.6)   # Makkah, Yathrib, lereng Aqabah (hujung barat Mina), tapak Masjid Baiah
def hgt(x, y):
    r = math.hypot(x, y); win = math.exp(-((x - 6) / 17.0) ** 2)
    z = 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * min(1.0, math.hypot(x - MKK[0], y - MKK[1]) / 9.0) * min(1.0, math.hypot(x - YT[0], y - YT[1]) / 9.0)
    z += win * (8.5 * math.exp(-((y - 11.5) / 4.6) ** 2) * (1 + 0.12 * math.sin(x * 0.5)) + 7.5 * math.exp(-((y + 11) / 4.4) ** 2) * (1 + 0.12 * math.sin(x * 0.43 + 1)))
    z += 6 * math.exp(-(((x + 44) / 10.0) ** 2 + ((y - 26) / 14.0) ** 2)) + 4 * math.exp(-(((x - 16) / 8.0) ** 2 + ((y - 60) / 8.0) ** 2))
    z += 13 * math.exp(-((y - 31) / 6.0) ** 2) * (1 + 0.15 * math.sin(x * 0.3) + 0.1 * math.sin(x * 0.71 + 2))   # banjaran di antara Makkah dan Yathrib
    return z + max(0.0, (r - 70) / 10.0) ** 1.6 * 6
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 6.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 108, 88.0]) * k
TENTS = [(random.uniform(0.5, 17), random.uniform(-3.2, 3.2), random.uniform(0.45, 0.7), random.uniform(0, 3)) for _ in range(70)]
ROUTE = [MKK, (-27.0, 8.0), (-23.0, 26.0), (-17.0, 44.0), YT]; NR = 64; RD = [polyline(ROUTE, i / (NR - 1.0)) for i in range(NR)]
F12 = [(AQ[0] - 1.1 + 0.44 * (i % 6), AQ[1] - 0.25 + 0.5 * (i // 6), i * 0.7) for i in range(12)]
F70 = []
while len(F70) < 72:
    x, y = AQ[0] + random.uniform(-2.6, 2.6), AQ[1] + random.uniform(-1.5, 1.5)
    if all(math.hypot(x - a, y - b) > 0.3 for a, b, _ in F70): F70.append((x, y, random.uniform(0, 6)))
GOLD = (240, 168, 36)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=70, ext=86.0); city(sc, hgt, MKK[0], MKK[1], 8.5, 100)
    return sc
# Oasis Yathrib dilukis hanya dalam babak peta (3 dan 5): enjin tidak melindungkan objek di belakang rupa bumi, jadi ia akan kelihatan di ufuk babak dekat
YS = Scene(); city(YS, hgt, YT[0], YT[1], 7.0, 60)
for _ in range(90):
    a = random.uniform(0, 6.283); r = random.uniform(3, 15); palm(YS, hgt, YT[0] + r * math.cos(a), YT[1] + r * math.sin(a) * 0.8)
def flag(d, x, y, t, ph, s, c=(40, 150, 96)):
    if s <= 0.03: return
    z = hgt(x, y); d.box(x, y, z, 0.05, 0.05, 0.85 * s, (60, 46, 40)); fl = 0.08 * math.sin(t * 6 + ph)
    d.tri((x, y, z + 0.85 * s), (x, y, z + 0.55 * s), (x + 0.36 * s, y + fl, z + 0.7 * s), c, ds=True)
def mosque(d, s):
    # Masjid Baiah (ilustrasi): bangunan batu segi empat rendah dengan halaman terbuka, tanpa kubah dan tanpa menara; bahagian berbumbung di sisi kiblat (barat)
    if s <= 0.03: return
    x, y = MB; z = hgt(x, y); w, dp, h, wt = 3.4, 2.4, 0.8 * s, 0.16; C, CT = (206, 178, 132), (226, 202, 158)
    d.box(x, y, z - 0.03, w + 1.2, dp + 1.2, 0.05, (232, 220, 196))
    for cx, cy, sx, sy in [(0, dp / 2, w, wt), (0, -dp / 2, w, wt), (-w / 2, 0, wt, dp), (w / 2, -dp / 4 - 0.2, wt, dp / 2 - 0.4), (w / 2, dp / 4 + 0.2, wt, dp / 2 - 0.4)]: d.box(x + cx, y + cy, z, sx, sy, h, C, top=CT)
    d.box(x - w / 2 + 0.55, y, z, 1.1, dp, h * 1.15, C, top=CT)
def dynamic(t):
    d = Scene(); glows = []
    old = 1 - smooth((t - T6 + 0.2) / 0.6); new = smooth((t - T6) / 0.8)
    for x, y, sz, ph in TENTS:   # khemah musim haji: dahulu warna kain kasar, hari ini putih
        c = tuple(lerp(a, b, new) for a, b in zip((196, 164, 120), (244, 242, 236))); d.pyramid(x, y, hgt(x, y), sz, sz * 1.1, c, n=4, rot=ph)
    if t < T3 + 0.4:
        v = 1 - smooth((t - T3 + 0.2) / 0.5)
        for x, y, ph in F12: flag(d, x, y, t, ph, ease((t - t_dua - 0.06 * ph) / 0.35) * v)
        if t > t_lalu: glows.append((AQ[0], AQ[1], hgt(*AQ) + 0.6, 1.5 * v))
    if T4 - 0.2 < t < T5 + 0.4:
        v = 1 - smooth((t - T5 + 0.2) / 0.5)
        for i, (x, y, ph) in enumerate(F70): flag(d, x, y, t, ph, ease((t - t_lebih - 0.03 * i) / 0.35) * v)
        if t > t_berjanji: glows.append((AQ[0], AQ[1], hgt(*AQ) + 0.6, 2.2 * v))
    # garisan bertitik emas pada peta: babak 3 (Mus'ab diutus ke Yathrib), babak 5 (jalan hijrah ke Madinah)
    u3 = clamp((t - t_utus) / max(0.6, t_ajar - t_utus)) * (1 - smooth((t - T4 + 0.3) / 0.5)) if t < T4 + 0.3 else 0.0
    u5 = clamp((t - t_baiah - 0.3) / max(0.6, t_madinah - t_baiah)) * (1 - smooth((t - T6 + 0.2) / 0.5)) if t > T5 - 0.2 else 0.0
    for uu, sz in ((u3, 1.0), (u5, 1.3)):
        if uu <= 0.02: continue
        for i, (x, y) in enumerate(RD):
            if i / (NR - 1.0) > uu: break
            d.box(x, y, hgt(x, y) + 0.3, sz, sz, 0.2, GOLD, emit=True)
    mosque(d, new)
    if T3 + 0.9 < t < T4 + 0.9 or T5 + 0.8 < t < T6 + 0.9:
        for k_ in "PCLDET": getattr(d, k_).extend(getattr(YS, k_))
    if new > 0.5: glows.append((MB[0], MB[1], hgt(*MB) + 1.0, 1.0 * new))
    return d, glows
MID = RD[NR // 2]
K = [(0.0, (-17, -1.5, 3.2), (-2, 1.5, 2.2)), (T2 - 0.2, (-13, -1.0, 3.6), (0, 1.5, 2.0)), (T2 + 1.6, (9, -17, 10), (2, 1.5, 0.8)), (t_dua + 0.3, (1, -12, 7), (AQ[0] + 1, AQ[1], 0.8)), (t_yathrib + 0.3, (-1, -9, 5.5), (AQ[0], AQ[1], 0.9)),
     (t_aqabah + 0.4, (-2.5, -6.5, 4.2), (AQ[0], AQ[1], 0.9)), (T3 - 0.2, (-3.5, -5.5, 3.8), (AQ[0], AQ[1], 0.9)), (T3 + 1.8, (-16, -44, 62), (-16, 22, 0)), (T4 - 0.3, (-14, -40, 66), (-15, 26, 0)),
     (T4 + 1.8, (-10.5, -5.5, 4.6), (AQ[0], AQ[1], 1.0)), (t_berjanji, (-8.0, -6.5, 4.2), (AQ[0], AQ[1], 1.0)), (T5 - 0.3, (-5.0, -7.5, 4.6), (AQ[0], AQ[1], 1.0)),
     (T5 + 1.6, (6, -42, 60), (-14, 24, 0)), (T6 - 0.3, (2, -38, 64), (-14, 28, 0)), (T6 + 1.8, (-2.0, -8.5, 5.4), (MB[0], MB[1], 0.5)), (t_peng, (-4.5, -9.5, 5.6), (MB[0], MB[1], 0.5)),
     (t_follow, (2, -13, 8), (MB[0] + 2, MB[1], 0.6)), (S.END, (5, -17, 10), (MB[0] + 3, MB[1], 0.6))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return pmix("night", "dusk", (t - T2 + 0.8) / 1.2)
    if t < T3: return pmix("dusk", "dusk", 0)
    if t < T4: return pmix("dusk", "day", (t - T3) / 1.5)
    if t < T5: return pmix("day", "night", (t - T4) / 1.5)
    if t < T6: return pmix("night", "dawn", (t - T5) / 1.5)
    return pmix("dawn", "day", (t - T6) / 1.5)
AQL = (AQ[0], AQ[1], 1.6)
run(dict(S=S, tag="ba", out=os.environ.get("OUT", "baiah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0052,
    hook=[(0.1, [("Janji ", INK), ("senyap-senyap", GOLDT)], 330)],
    labels=[("Mina", "musim haji", (8, 0, 1.2), T2 + 0.8, t_dua - 0.1, INK), ("12 orang dari Yathrib", None, AQL, t_dua + 0.3, t_aqabah - 0.2, GOLDT), ("Aqabah", "berhampiran Mina", AQL, t_aqabah, T3 - 0.3, GOLDT),
            ("Makkah", None, (MKK[0], MKK[1], 1.5), T3 + 1.2, T4 - 0.4, INK), ("Yathrib", None, (YT[0], YT[1], 1.5), T3 + 1.2, T4 - 0.4, INK), ("Mus'ab bin Umair", "diutus mengajar Islam", (MID[0], MID[1], 1.0), t_utus + 0.9, T4 - 0.4, GOLDT),
            ("Lebih 70 orang", None, AQL, t_lebih + 0.6, t_berjanji - 0.2, GOLDT), ("Makkah", None, (MKK[0], MKK[1], 1.5), T5 + 1.2, T6 - 0.4, INK), ("Madinah", None, (YT[0], YT[1], 1.5), T5 + 1.2, T6 - 0.4, INK),
            ("Jalan hijrah terbuka", None, (MID[0], MID[1], 1.0), t_jalan + 0.3, T6 - 0.4, GOLDT), ("Masjid Baiah", "berhampiran Mina", (MB[0], MB[1], 1.5), t_masjid + 0.6, t_follow - 0.3, GOLDT)],
    caps=[(t_malam - 0.4, t_berjanji - 0.2, [("Pada ", INK), ("waktu malam", GOLDT)]), (t_berjanji - 0.1, t_seperti - 0.2, [("Berjanji ", INK), ("melindungi baginda", GOLDT)]),
          (t_seperti - 0.1, T5 - 0.2, [("Seperti ", INK), ("keluarga sendiri", GOLDT)]), (t_lalu - 0.1, T3 - 0.2, [("Berbaiah ", GOLDT), ("kepada baginda", INK)]),
          (t_peng + 0.1, t_dengan - 0.2, [("Perubahan besar ", INK), ("bermula", GRN)]), (t_dengan - 0.1, t_follow - 0.2, [("Kesetiaan ", GRN), ("sekumpulan kecil", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Perubahan besar bermula dengan kesetiaan", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_lalu, 0.4], [t_berjanji, 0.5]], "ticks": [t_dua, t_aqabah, t_utus, t_lebih], "riser_end": t_baiah, "shimmer": t_hari + 0.3, "pop": [t_follow, t_untuk]}))
