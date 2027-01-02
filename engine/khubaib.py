# Sirah: Khubaib bin Adi, anggur seorang tawanan (HR Bukhari; skrip lulus semakan Zaid 2 Jan 2027).
# TANPA manusia: Khubaib RA, wanita itu dan sesiapa pun TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda).
# Hanya objek: rantai besi pada gelang dinding, pinggan dan setangkai anggur, batu sempadan, sehelai sejadah kosong. Tiada adegan bunuh.
# Orientasi: +y utara, +x timur. Kaabah di (0,0): sudut Hajarul Aswad (+x,-y), pintu pada dinding +x, Hijr Ismail di sisi +y. Tawaf tidak dianimasikan.
# Makkah di dalam lembah; sejadah di luar sempadan (ilustrasi, bukan lokasi sebenar) dan paksi panjangnya MENGHADAP Kaabah.
from ezlib import *
random.seed(61)
SC = [["Seorang tawanan dirantai besi di Makkah.", "Tetapi dia dilihat makan setangkai anggur,", "sedangkan ketika itu tiada buah di Makkah."],
      ["Namanya Khubaib bin Adi."],
      ["Seorang wanita daripada keluarga yang menahannya berkata:", "aku tidak pernah melihat tawanan sebaik Khubaib."],
      ["Apabila dia dibawa keluar dari Tanah Haram", "untuk dibunuh,", "dia meminta:", "izinkan aku solat dua rakaat.", "Hadis riwayat Bukhari."],
      ["Pengajarannya:", "solat tempat hati mencari tenang,", "walau pada saat paling getir.", "Apa yang paling menyentuh hati anda", "dalam kisah ini?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-khubaib-bin-adi.json")); T1, T2, T3, T4, T5 = S.TS
t_besi = S.t("besi"); t_tetapi = S.t("Tetapi"); t_setangkai = S.t("setangkai"); t_anggur = S.t("anggur"); t_sedangkan = S.t("sedangkan"); t_tiada = S.t("tiada")
t_aku = S.t("aku", 2); t_tawanan = S.t("tawanan", 2)
t_dibawa = S.t("dibawa", 3); t_keluar = S.t("keluar", 3); t_tanah = S.t("Tanah", 3); t_untuk = S.t("untuk", 3); t_dia2 = S.t("dia", 3, 1); t_izinkan = S.t("izinkan", 3); t_solat = S.t("solat", 3); t_hadis = S.t("Hadis", 3)
t_solat2 = S.t("solat", 4); t_tenang = S.t("tenang", 4); t_walau = S.t("walau", 4); t_apa = S.t("Apa", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
KS, KH = 2.2, 2.6; HX = KS / 2
HC = (7.0, -6.0)                      # halaman rumah tempat tawanan ditahan (ilustrasi)
YF = HC[1] + 1.5                      # muka selatan dinding rumah
RING = (HC[0] - 0.9, YF - 0.1, 0.48)  # gelang besi pada dinding
G = (HC[0] + 0.95, HC[1] - 0.5)       # pinggan anggur
B = (16.8, -7.8)                      # batu sempadan Tanah Haram (ilustrasi)
M = (21.0, -17.0)                     # sejadah di luar sempadan
MR = math.hypot(*M); Q = (-M[0] / MR, -M[1] / MR)   # arah dari sejadah ke Kaabah
MROT = math.atan2(Q[1], Q[0]) - math.pi / 2
PEAKS = [(38 * math.cos(a) * random.uniform(0.9, 1.25), 38 * math.sin(a) * random.uniform(0.9, 1.25), random.uniform(6, 11), random.uniform(7, 10)) for a in [0.55 + 4.3 * k / 9 for k in range(10)]]
def hgt(x, y):
    r = math.hypot(x, y); v = smooth((r - 13.0) / 9.0)   # lembah: lantai rata, tanah naik di sekeliling
    z = 1.6 * v + 0.12 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) * v * min(1.0, math.hypot(x - M[0], y - M[1]) / 6.0)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2)) * v
    return z
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 1.8) / 5.0)); return np.array([222, 190, 146.0]) * (1 - k) + np.array([146, 108, 90.0]) * k
IRON, IRONT = (58, 60, 70), (118, 122, 134)
MUD, MUDT = (198, 160, 118), (230, 200, 156)
def disc(d, x, y, z, r0, r1, c, n=12, **k):
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        d.quad((x + r0 * math.cos(a0), y + r0 * math.sin(a0), z), (x + r0 * math.cos(a1), y + r0 * math.sin(a1), z), (x + r1 * math.cos(a1), y + r1 * math.sin(a1), z), (x + r1 * math.cos(a0), y + r1 * math.sin(a0), z), c, ds=True, **k)
def chain_pts():
    P = [(RING[0], YF - 0.12 - 0.045 * i, 0.36 - 0.078 * i) for i in range(5)]   # tergantung dari gelang ke lantai
    n = 26
    for i in range(1, n + 1):
        s = 2.4 * i / n; P.append((RING[0] + 0.25 * math.sin(s * 2.2) + 0.42 * s, YF - 0.3 - 0.55 * s, 0.03))
    return P
CH = chain_pts(); SH = (CH[-1][0] + 0.12, CH[-1][1] - 0.13)   # belenggu terbuka di hujung rantai
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0)
    # Kaabah (kecil, di kejauhan): tiada tawaf dianimasikan
    sc.quad((-3.6, -3.6, 0.02), (3.6, -3.6, 0.02), (3.6, 3.6, 0.02), (-3.6, 3.6, 0.02), (234, 222, 200), layer=1, ds=True)
    sc.box(0, 0, 0, KS, KS, KH, (26, 24, 26), top=(40, 38, 40)); sc.box(0, 0, KH * 0.68, KS + 0.06, KS + 0.06, 0.22, (212, 170, 70))
    sc.box(HX + 0.03, -0.45, 0.45, 0.05, 0.55, 0.66, (226, 180, 72))   # pintu pada dinding +x
    sc.box(HX + 0.05, -HX - 0.05, 0.9, 0.24, 0.24, 0.22, (196, 198, 204), rot=0.785); sc.box(HX + 0.07, -HX - 0.07, 0.95, 0.14, 0.14, 0.13, (30, 26, 28), rot=0.785)   # sudut Hajarul Aswad (+x,-y)
    for i in range(13):   # Hijr Ismail di sisi +y
        a_ = math.pi * i / 12.0; sc.box(1.4 * math.cos(a_), HX + 1.4 * math.sin(a_), 0, 0.4, 0.15, 0.36, (246, 240, 228), rot=a_ + math.pi / 2)
    placed = []; tries = 0   # rumah bata lumpur, bumbung rata; tiada pokok atau kebun (tanah gersang)
    while len(placed) < 135 and tries < 4000:
        tries += 1; a = random.uniform(0, 6.283); r = 4.6 + 8.2 * math.sqrt(random.random()); x, y = r * math.cos(a), r * math.sin(a); sx, sy = random.uniform(0.8, 1.7), random.uniform(0.8, 1.7)
        if abs(x - HC[0]) < 3.3 and HC[1] - 3.4 < y < HC[1] + 4.4: continue
        if math.hypot(x - HC[0] - 2.6, y - HC[1] + 2.8) < 2.8: continue   # ruang kamera di tenggara halaman
        if any(abs(x - px) < (sx + ps) / 2 + 0.22 and abs(y - py) < (sy + pq) / 2 + 0.22 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.6, 1.45); tone = random.uniform(0.88, 1.06)
        sc.box(x, y, -0.05, sx, sy, h, tuple(v * tone for v in MUD), top=tuple(v * tone for v in MUDT))
        if random.random() < 0.4: sc.box(x + sx * 0.2, y + sy * 0.2, h - 0.05, sx * 0.45, sy * 0.45, 0.32, tuple(v * tone * 0.96 for v in MUD), top=tuple(v * tone for v in MUDT))
    # rumah dan halaman
    x0, y0 = HC
    sc.quad((x0 - 1.7, y0 - 1.7, 0.02), (x0 + 1.7, y0 - 1.7, 0.02), (x0 + 1.7, y0 + 1.5, 0.02), (x0 - 1.7, y0 + 1.5, 0.02), (214, 184, 142), layer=1, ds=True)
    for i in range(8):   # dinding rumah (panel bata lumpur)
        tone = random.uniform(0.93, 1.04); sc.box(x0 - 1.7 + 0.425 * (i + 0.5), y0 + 2.5, 0, 0.425, 2.0, 1.75, tuple(v * tone for v in MUD), top=tuple(v * tone for v in MUDT))
    sc.box(x0 + 0.9, YF - 0.02, 0, 0.5, 0.06, 0.95, (92, 64, 44))   # pintu kayu rumah (tertutup)
    sc.box(x0 - 1.82, y0 - 0.1, 0, 0.24, 3.2, 1.0, tuple(v * 0.95 for v in MUD), top=MUDT)   # tembok barat
    sc.box(x0 + 1.82, y0 + 0.75, 0, 0.24, 1.5, 0.3, MUD, top=MUDT); sc.box(x0 - 0.9, y0 - 1.82, 0, 1.6, 0.24, 0.3, MUD, top=MUDT)   # tembok rendah
    # gelang besi pada dinding dan rantai di lantai (tiada orang)
    sc.box(RING[0], YF - 0.03, RING[2] - 0.1, 0.2, 0.06, 0.2, IRON, top=IRONT, layer=3)
    for i in range(10):
        a = 2 * math.pi * i / 10; sc.box(RING[0] + 0.115 * math.cos(a), RING[1], RING[2] + 0.115 * math.sin(a) - 0.025, 0.055, 0.05, 0.05, IRON, top=IRONT, layer=3)
    for i in range(len(CH) - 1):
        (xa, ya, za), (xb, yb, zb) = CH[i], CH[i + 1]; rot = math.atan2(yb - ya, xb - xa); mx, my, mz = (xa + xb) / 2, (ya + yb) / 2, (za + zb) / 2
        if i < 4: sc.box(mx, my, mz - 0.045, 0.07 if i % 2 else 0.035, 0.035 if i % 2 else 0.07, 0.09, IRON, top=IRONT, layer=3)
        elif i % 2: sc.box(mx, my, 0.03, 0.125, 0.085, 0.03, IRON, top=IRONT, rot=rot, layer=3)
        else: sc.box(mx, my, 0.03, 0.125, 0.035, 0.08, IRON, top=IRONT, rot=rot, layer=3)
    for i in range(12):   # belenggu terbuka
        if i in (4, 5): continue
        a = 2 * math.pi * i / 12; sc.box(SH[0] + 0.17 * math.cos(a), SH[1] + 0.17 * math.sin(a), 0.03, 0.095, 0.055, 0.06, IRON, top=IRONT, rot=a + math.pi / 2, layer=3)
    # pinggan tanah liat
    disc(sc, G[0], G[1], 0.05, 0.02, 0.27, (214, 172, 128), layer=3); disc(sc, G[0], G[1], 0.07, 0.27, 0.36, (176, 128, 92), layer=3)
    # batu sempadan Tanah Haram (ilustrasi): tiang batu berkapur dengan tapak
    zb = hgt(*B)
    sc.box(B[0], B[1], zb - 0.1, 1.1, 1.1, 0.3, (190, 176, 156), top=(214, 202, 184)); sc.box(B[0], B[1], zb + 0.2, 0.62, 0.62, 1.5, (232, 224, 208), top=(244, 238, 226)); sc.pyramid(B[0], B[1], zb + 1.7, 0.46, 0.36, (214, 204, 186), rot=0.785)
    n = 0
    while n < 70:   # batu-batu padang pasir
        a = random.uniform(0, 6.283); r = random.uniform(14.5, 46); x, y = r * math.cos(a), r * math.sin(a)
        if math.hypot(x - M[0], y - M[1]) < 3.0 or math.hypot(x - B[0], y - B[1]) < 2.2 or math.hypot(x - 27, y + 22) < 5: continue
        s = random.uniform(0.18, 0.5); tone = random.uniform(0.8, 1.0); sc.pyramid(x, y, hgt(x, y) - 0.05, s, s * random.uniform(0.6, 1.1), (150 * tone, 124 * tone, 104 * tone), rot=random.uniform(0, 3), n=5); n += 1
    # sejadah kosong: paksi panjang menghadap Kaabah, lengkung mihrab di hujung arah kiblat
    zm = hgt(*M) + 0.05
    def mp(u, v): u, v = u * 1.25, v * 1.25; return (M[0] + u * math.cos(MROT) - v * math.sin(MROT), M[1] + u * math.sin(MROT) + v * math.cos(MROT))
    def mq(u0, u1, v0, v1, c, lift): sc.quad(mp(u0, v0) + (zm + lift,), mp(u1, v0) + (zm + lift,), mp(u1, v1) + (zm + lift,), mp(u0, v1) + (zm + lift,), c, layer=1, ds=True)
    mq(-0.6, 0.6, -1.05, 1.05, (201, 162, 75), 0.0); sc.quad(mp(-0.5, -0.95) + (zm + 0.012,), mp(0.5, -0.95) + (zm + 0.012,), mp(0.5, 0.95) + (zm + 0.012,), mp(-0.5, 0.95) + (zm + 0.012,), (24, 96, 70), ds=True)
    sc.quad(mp(-0.32, -0.1) + (zm + 0.024,), mp(0.32, -0.1) + (zm + 0.024,), mp(0.32, 0.5) + (zm + 0.024,), mp(-0.32, 0.5) + (zm + 0.024,), (240, 230, 206), layer=3, ds=True)
    sc.tri(mp(-0.32, 0.5) + (zm + 0.024,), mp(0.32, 0.5) + (zm + 0.024,), mp(0.0, 0.84) + (zm + 0.024,), (240, 230, 206), layer=3, ds=True)
    for sg in (-1, 1):   # rumbai di dua hujung
        for k in range(7): sc.quad(mp(-0.54 + 0.18 * k, sg * 1.05) + (zm,), mp(-0.46 + 0.18 * k, sg * 1.05) + (zm,), mp(-0.46 + 0.18 * k, sg * 1.17) + (zm,), mp(-0.54 + 0.18 * k, sg * 1.17) + (zm,), (236, 226, 200), layer=1, ds=True)
    return sc
GRAPES = []
for row, cnt in enumerate([3, 4, 3, 2, 1]):
    for j in range(cnt): GRAPES.append((-0.17 + 0.1 * row + random.uniform(-0.01, 0.01), (j - (cnt - 1) / 2.0) * 0.105, 0.0, random.random() < 0.5))
for row, cnt in enumerate([2, 2, 1]):
    for j in range(cnt): GRAPES.append((-0.12 + 0.1 * row, (j - (cnt - 1) / 2.0) * 0.105, 0.085, random.random() < 0.5))
GCOL = {True: ((156, 198, 74), (104, 150, 50)), False: ((150, 84, 170), (96, 48, 120))}
def grapes(d, s, t):
    if s <= 0.03: return
    ca, sa = math.cos(0.6), math.sin(0.6); z0 = 0.075 + 0.07 * s
    for u, v, w, gr in GRAPES:
        x, y = G[0] + (u * ca - v * sa) * s, G[1] + (u * sa + v * ca) * s; r = 0.066 * s; c1, c2 = GCOL[gr]
        d.pyramid(x, y, z0 + w * s, r, r, c1, n=6, ds=True, layer=4); d.pyramid(x, y, z0 + w * s, r, -r, c2, n=6, ds=True, layer=4)
    sx, sy = G[0] + (-0.27 * ca) * s, G[1] + (-0.27 * sa) * s
    d.box(sx, sy, z0 + 0.02, 0.14 * s, 0.03, 0.03, (110, 82, 50), rot=0.6, layer=4)   # tangkai
    d.tri((sx, sy, z0 + 0.05), (sx - 0.05 * s, sy + 0.2 * s, z0 + 0.02), (sx - 0.2 * s, sy + 0.1 * s, z0 + 0.09), (70, 150, 70), ds=True, layer=4)   # daun
def dynamic(t):
    d = Scene(); glows = []
    s = back((t - t_setangkai + 0.2) / 0.45) if t >= t_setangkai - 0.2 else 0.0; grapes(d, s, t)
    if s > 0.05 and t < T4 + 1.2: glows.append((G[0], G[1], 0.2, (0.55 + 0.12 * math.sin(t * 3.2)) * min(1.0, s) * (1 - smooth((t - T4) / 1.0))))
    return d, glows
OUT = (-Q[0], -Q[1]); ZM = hgt(*M); ZB = hgt(*B); BO = (B[0] / math.hypot(*B), B[1] / math.hypot(*B))
def mc(back_, side, z): return (M[0] + OUT[0] * back_ - OUT[1] * side, M[1] + OUT[1] * back_ + OUT[0] * side, ZM + z)
def mt(fwd, z): return (M[0] + Q[0] * fwd, M[1] + Q[1] * fwd, ZM + z)
GP = (G[0], G[1], 0.12); CY = (HC[0] + 0.3, HC[1] - 0.1, 0.2)
K = [(-1.2, (RING[0] + 1.5, RING[1] - 2.1, 1.45), (RING[0] + 0.3, RING[1] - 0.5, 0.15)), (t_besi, (SH[0] + 1.25, SH[1] + 0.45, 0.8), (SH[0] - 0.1, SH[1] + 0.1, 0.05)),
     (t_tetapi + 0.7, (G[0] + 1.4, G[1] - 1.9, 1.25), GP), (t_anggur + 0.5, (G[0] + 1.1, G[1] - 1.55, 1.0), GP), (t_sedangkan + 0.3, (G[0] + 1.0, G[1] - 1.5, 1.0), GP),
     (t_tiada + 0.2, (17.5, -17.5, 11.0), (3.0, -2.2, 0)), (T2 - 0.1, (19.0, -16.0, 12.0), (3.0, -2.2, 0)),
     (T3 - 0.1, (HC[0] + 2.7, HC[1] - 2.9, 2.1), CY), (t_aku, (HC[0] + 2.5, HC[1] - 1.5, 1.35), CY), (T4 - 0.2, (HC[0] + 1.5, HC[1] - 2.5, 1.15), (HC[0] + 0.4, HC[1] - 0.2, 0.15)),
     (t_keluar + 0.3, (13.0, -9.5, 6.0), (HC[0], HC[1], 0)), (t_tanah + 0.4, (B[0] + BO[0] * 5.0 + 1.2, B[1] + BO[1] * 5.0 - 2.4, ZB + 3.0), (B[0], B[1], ZB + 0.9)),
     (t_untuk + 0.4, (B[0] + BO[0] * 5.6 + 1.6, B[1] + BO[1] * 5.6 - 3.0, ZB + 3.3), (B[0], B[1], ZB + 0.9)),
     (t_izinkan - 0.1, mc(12.0, 0.0, 3.5), mt(4.0, -0.7)), (T5 - 0.2, mc(10.8, 0.8, 3.2), mt(4.0, -0.6)),
     (t_tenang, mc(9.5, 3.0, 3.0), mt(4.0, -0.3)), (t_apa, mc(9.0, -3.5, 2.9), mt(4.0, -0.3)), (t_follow, mc(14.0, -4.0, 5.5), mt(5.0, -0.5)), (S.END, mc(16.0, -5.5, 6.5), mt(5.0, -1.2))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T4: return pmix("dawn", "day", (t + 1.0) / 4.0)
    if t < t_izinkan - 0.6: return pmix("day", "dusk", (t - t_keluar) / 2.0)
    if t < T5: return pmix("dusk", "dawn", (t - t_izinkan + 0.6) / 1.6)
    return pmix("dawn", "day", (t - T5) / 3.5)
def hook2(t): return [("Tiada buah ", REDT), ("di Makkah", INK)] if t >= t_tiada - 0.1 else [("Makan ", INK), ("setangkai anggur", GRN)]
run(dict(S=S, tag="khb", out=os.environ.get("OUT", "khubaib.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Dirantai besi ", INK), ("di Makkah", GOLDT)], 330), (t_setangkai - 0.1, hook2, 462)],
    labels=[("Sempadan Tanah Haram", None, (B[0], B[1], ZB + 1.9), t_tanah - 0.15, t_dia2 - 0.1, GOLDT),
            ("Makkah", None, (0, 0, KH + 0.6), t_solat, T5 - 0.3, INK)],
    caps=[(T2 + 0.15, T3 - 0.25, [("Khubaib ", GOLDT), ("bin Adi", INK)]), (T3 + 0.1, t_aku - 0.45, [("Kata seorang ", INK), ("wanita", GOLDT)]),
          (t_aku - 0.1, t_tawanan - 0.35, [("\u201cAku tidak pernah melihat", INK)]), (t_tawanan - 0.05, T4 - 0.25, [("tawanan ", INK), ("sebaik Khubaib\u201d", GRN)]),
          (T4 + 0.25, t_untuk - 0.1, [("Keluar dari ", INK), ("Tanah Haram", GOLDT)]), (t_dia2 - 0.1, t_izinkan - 0.4, [("Dia ", INK), ("meminta", GOLDT)]),
          (t_izinkan - 0.1, t_hadis - 0.35, [("\u201cIzinkan aku ", INK), ("solat dua rakaat\u201d", GRN)]), (t_hadis - 0.05, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (t_solat2 - 0.1, t_walau - 0.35, [("Hati mencari ", INK), ("tenang", GRN)]), (t_walau - 0.05, t_apa - 0.35, [("Walau saat ", INK), ("paling getir", REDT)]),
          (t_apa, t_follow - 0.2, [("Apa yang ", INK), ("menyentuh hati anda?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Solat, tempat hati mencari tenang",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_setangkai, 0.4], [t_untuk + 0.3, 0.5]], "ticks": [t_besi, t_tiada, t_tanah, t_dia2], "riser_end": t_setangkai, "shimmer": t_solat, "water": False, "pop": [t_follow, t_travel]}))
