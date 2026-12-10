# Sirah: wahyu pertama di Gua Hira (matan Bukhari 3). Tanpa susuk: Rasulullah, malaikat dan Khadijah TIDAK digambarkan dalam apa-apa bentuk
# (bukan susuk, bayang atau cahaya berbentuk manusia). Perjalanan hanya garisan bertitik yang dilukis; wahyu hanya gelang cahaya bulat dari mulut gua.
from ezlib import *
random.seed(96)
SC = [["Apa yang berlaku", "ketika wahyu pertama turun?"],
      ["Sebelum itu, Rasulullah suka menyendiri di Gua Hira,", "beribadah beberapa malam,", "lalu pulang kepada Khadijah."],
      ["Di sana, malaikat datang dan berkata:", "bacalah.", "Baginda menjawab:", "aku tidak tahu membaca.", "Tiga kali,", "sebelum ayat-ayat pertama", "Surah al-Alaq dibacakan."],
      ["Baginda pulang dengan hati bergetar,", "dan berkata: selimutkan aku."],
      ["Khadijah menenangkan Baginda, antara katanya:", "demi Allah, Allah tidak akan", "menghinakanmu selama-lamanya.", "Engkau menyambung silaturahim", "dan memuliakan tetamu.", "Hadis riwayat Bukhari."],
      ["Hari ini, Gua Hira masih ada", "di Jabal Nur, Makkah.", "Pengajarannya: kata-kata yang menenangkan", "sangat besar nilainya.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-wahyu-pertama.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_suka = S.t("suka", 1); t_gua = S.t("Gua", 1); t_ibadah = S.t("beribadah", 1); t_lalu = S.t("lalu", 1)
t_malaikat = S.t("malaikat", 2); t_bacalah = S.t("bacalah", 2); t_jawab = S.t("Baginda", 2); t_aku = S.t("aku", 2); t_tiga = S.t("Tiga", 2); t_sebelum = S.t("sebelum", 2); t_surah = S.t("Surah", 2)
t_pulang = S.t("pulang", 3); t_dan3 = S.t("dan", 3); t_selimut = S.t("selimutkan", 3)
t_khadijah = S.t("Khadijah", 4); t_demi = S.t("demi", 4); t_engkau = S.t("Engkau", 4); t_dan4 = S.t("dan", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_jabal = S.t("Jabal", 5); t_peng = S.t("Pengajarannya", 5); t_sangat = S.t("sangat", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
MK = (-22.0, -27.0)                 # Makkah (ilustrasi): di barat daya Jabal Nur
HX, HY = MK[0] + 3.0, MK[1] + 4.0   # sebuah rumah di Makkah (rumah Khadijah, ilustrasi)
def hgt(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x); rm = math.hypot(x - MK[0], y - MK[1])
    z = 0.25 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * min(1.0, rm / 9.0)
    z += 15 * math.exp(-(r / 9.5) ** 2) * (1 + 0.10 * math.sin(a * 5) + 0.06 * math.sin(a * 9 + 1)) + 4 * math.exp(-(((x - 26) / 9.0) ** 2 + ((y + 18) / 12.0) ** 2))
    z += 7 * math.exp(-(((x + 44) / 10.0) ** 2 + ((y + 6) / 14.0) ** 2)) + 6 * math.exp(-(((x - 8) / 16.0) ** 2 + ((y - 34) / 9.0) ** 2))
    return z + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
GUA = (2.2, -2.6, hgt(2.2, -2.6) + 0.5)
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 1.0) / 9.0)); return np.array([224, 190, 142.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
PATH = [(HX, HY), (-15.0, -18.5), (-9.5, -13.5), (-5.0, -10.5), (-0.5, -8.0), (3.4, -5.6), (GUA[0], GUA[1] - 0.6)]
ND = 46; DOTS = [polyline(PATH, i / (ND - 1.0)) for i in range(ND)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=70, ext=84.0); city(sc, hgt, MK[0], MK[1], 9.5, 120, hole=0.0)
    gx, gy, gz = GUA; z0 = gz - 0.9   # gua: longgokan batu tidak sekata berwarna perang (kekal perang pada waktu malam), bukaan gelap di muka selatan; BUKAN kiub
    R1, R2, R3 = (150, 112, 88), (168, 128, 100), (132, 98, 78)
    sc.box(gx, gy + 0.1, z0, 2.0, 1.2, 0.62, R1, top=R2, emit=True); sc.box(gx - 0.35, gy + 0.25, z0 + 0.62, 1.2, 0.8, 0.3, R3, top=R2, rot=-0.35, emit=True)
    sc.pyramid(gx + 0.55, gy + 0.3, z0 + 0.62, 0.6, 0.45, R2, n=5, rot=0.4, emit=True); sc.pyramid(gx - 1.25, gy - 0.1, z0 - 0.1, 0.7, 0.7, R3, n=5, emit=True); sc.pyramid(gx + 1.3, gy + 0.1, z0 - 0.1, 0.6, 0.55, R1, n=6, rot=0.7, emit=True)
    sc.quad((gx - 0.36, gy - 0.52, z0), (gx + 0.36, gy - 0.52, z0), (gx + 0.2, gy - 0.52, z0 + 0.52), (gx - 0.2, gy - 0.52, z0 + 0.52), (22, 16, 16), ds=True, emit=True)
    return sc
GOLD, WARM = (255, 214, 120), (255, 176, 96)
def ring(d, c, r, w, col):
    n = 36
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.8) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], col, emit=True, ds=True)
PULSE = [t_bacalah, t_tiga, t_tiga + 0.45, t_tiga + 0.9]
def dynamic(t):
    d = Scene(); glows = []
    # laluan naik: titik emas dilukis dari Makkah ke gua (kekal); laluan pulang: titik yang sama bertukar warna dari gua ke rumah (kekal)
    up = clamp((t - t_suka) / max(0.5, t_ibadah - t_suka)); dn = clamp((t - t_pulang + 0.3) / max(0.5, T5 - t_pulang - 0.6)); vis = 1 - smooth((t - T6 + 0.3) / 0.6)
    if t >= t_suka and vis > 0.03:
        for i, (x, y) in enumerate(DOTS):
            u = i / (ND - 1.0)
            if u > up: break
            k = ease((up - u) * 12); back_ = (1 - u) <= dn and t >= t_pulang - 0.3
            d.box(x, y, hgt(x, y) + 0.12, 0.34 * k * vis, 0.34 * k * vis, 0.12, WARM if back_ else GOLD, emit=True)
    gx, gy, gz = GUA
    for tp in PULSE:
        age = t - tp
        if 0 <= age < 2.2: ring(d, (gx, gy - 0.5, gz - 0.2), 0.5 + age * 3.4, max(0.06, 0.34 - 0.13 * age), GOLD)
    if t_bacalah < t < T4 + 0.8 or t > t_hari: glows.append((gx, gy, gz, (3.0 if t < T6 else 2.0) + 0.5 * math.sin(t * 2.4)))
    # rumah di Makkah: lebih besar sedikit, tingkap menyala hangat apabila Baginda pulang (tiada susuk)
    z0 = hgt(HX, HY); d.box(HX, HY, z0 - 0.05, 2.0, 1.7, 1.5, (212, 174, 128), top=(240, 210, 164))
    lit = smooth((t - t_pulang - 0.6) / 1.2)
    for wx in (-0.55, 0.55):
        c = tuple(lerp(a, b, lit) for a, b in zip((120, 92, 70), (255, 196, 110)))
        d.quad((HX + wx - 0.2, HY - 0.86, z0 + 0.6), (HX + wx + 0.2, HY - 0.86, z0 + 0.6), (HX + wx + 0.2, HY - 0.86, z0 + 1.1), (HX + wx - 0.2, HY - 0.86, z0 + 1.1), c, emit=lit > 0.3, ds=True)
    d.quad((HX - 0.16, HY - 0.86, z0), (HX + 0.16, HY - 0.86, z0), (HX + 0.16, HY - 0.86, z0 + 0.62), (HX - 0.16, HY - 0.86, z0 + 0.62), (96, 68, 48), ds=True)
    if lit > 0.3: glows.append((HX, HY - 0.9, z0 + 0.8, 1.1 * lit + 0.1 * math.sin(t * 3)))
    return d, glows
K = [(0.0, (30, -44, 13), (0, 0, 9.5)), (T2 - 0.2, (33, -47, 22), (0, 0, 9.5)), (T2 + 1.6, (-4, -84, 38), (-9, -14, 4)), (t_lalu, (-8, -80, 34), (-10, -15, 4)),
     (T3 + 1.5, (GUA[0] + 8.5, GUA[1] - 11.0, GUA[2] + 4.5), (GUA[0], GUA[1], GUA[2] - 0.3)), (t_tiga, (GUA[0] + 6.0, GUA[1] - 12.5, GUA[2] + 5.5), (GUA[0], GUA[1], GUA[2] - 0.3)),
     (T4 - 0.2, (GUA[0] + 3.0, GUA[1] - 14.0, GUA[2] + 6.5), (GUA[0], GUA[1], GUA[2] - 0.5)), (T4 + 1.8, (-12, -66, 26), (-12, -17, 3)), (T5 - 0.3, (HX + 9, HY - 22, 12), (HX, HY, 1.0)),
     (T5 + 1.6, (HX + 6.5, HY - 10.5, 5.2), (HX, HY, 0.9)), (t_hadis, (HX + 4.5, HY - 11.5, 5.0), (HX, HY, 0.9)), (T6 - 0.2, (HX + 3.5, HY - 12.0, 5.4), (HX, HY, 0.9)),
     (T6 + 1.8, (38, -52, 22), (0, 0, 8.5)), (t_follow, (34, -56, 24), (0, 0, 8.5)), (S.END, (31, -58, 25), (0, 0, 8.5))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T4: return pmix("night", "night", 0)
    if t < T5: return pmix("night", "dawn", (t - T4 - 0.5) / 4.0)
    if t < T6: return pmix("dawn", "dawn", 0)
    return pmix("dawn", "day", (t - T6) / 1.5)
GC = (GUA[0], GUA[1], GUA[2] + 0.8)
run(dict(S=S, tag="wy", out=os.environ.get("OUT", "wahyu.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0058,
    hook=[(0.1, [("Wahyu ", GOLDT), ("pertama", INK)], 330)],
    labels=[("Jabal Nur", None, (0, 0, 16.0), 0.6, T2 - 0.3, GOLDT), ("Gua Hira", None, GC, t_gua - 0.1, T3 - 0.3, GOLDT), ("Makkah", None, (MK[0], MK[1], 1.6), T2 + 1.0, T3 - 0.3, INK),
            ("Gua Hira", None, GC, T3 + 1.2, t_surah - 0.4, GOLDT), ("Surah al-Alaq", "ayat-ayat pertama", GC, t_surah - 0.2, T4 - 0.2, GOLDT),
            ("Rumah Khadijah", None, (HX, HY, 1.9), t_selimut - 0.4, t_demi - 0.3, GOLDT), ("Gua Hira", None, GC, t_hari + 1.3, t_jabal - 0.3, GOLDT), ("Jabal Nur, Makkah", None, (-1.0, 0.5, 16.0), t_jabal, 999, INK)],
    caps=[(t_ibadah - 0.1, t_lalu - 0.2, [("Menyendiri ", INK), ("beberapa malam", GOLDT)]), (t_bacalah - 0.15, t_jawab - 0.15, [("“Bacalah”", GOLDT)]),
          (t_aku - 0.1, t_tiga - 0.2, [("“Aku tidak tahu ", INK), ("membaca”", GOLDT)]), (t_tiga - 0.1, t_sebelum - 0.1, [("Tiga ", GOLDT), ("kali", INK)]),
          (t_pulang - 0.2, t_dan3 - 0.2, [("Hati ", INK), ("bergetar", GOLDT)]), (t_selimut - 0.1, T5 - 0.2, [("“Selimutkan ", INK), ("aku”", GOLDT)]),
          (t_demi - 0.1, t_engkau - 0.2, [("Allah tidak akan ", INK), ("menghinakanmu", GOLDT)]), (t_engkau - 0.1, t_dan4 - 0.45, [("Menyambung ", INK), ("silaturahim", GRN)]),
          (t_dan4 - 0.1, t_hadis - 0.2, [("Memuliakan ", INK), ("tetamu", GRN)]), (t_hadis - 0.1, T6 - 0.2, [("HR Bukhari", INK)]),
          (t_peng + 0.1, t_follow - 0.2, [("Kata-kata yang ", INK), ("menenangkan", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Kata-kata yang menenangkan besar nilainya", white=[t_bacalah, t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_bacalah, 0.6], [t_tiga, 0.3], [t_tiga + 0.45, 0.3], [t_tiga + 0.9, 0.3]], "ticks": [t_gua, t_selimut, t_engkau, t_dan4], "riser_end": t_bacalah, "shimmer": t_surah, "pop": [t_follow, t_untuk]}))
