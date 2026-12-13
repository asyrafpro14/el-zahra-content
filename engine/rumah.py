# Sirah: Telaga Rumah, wakaf Saidina Uthman (Bukhari, bab wakaf). Tanpa manusia dalam apa-apa bentuk: Rasulullah, Uthman dan orang ramai
# TIDAK digambarkan (bukan susuk, bayang atau cahaya berbentuk manusia). Hanya objek: telaga batu bulat, kebun kurma, timba kayu, gelang cahaya bulat.
# Peta babak 5: y positif = utara, x negatif = barat; telaga di BARAT LAUT Masjid Nabawi (ilustrasi, bukan skala).
from ezlib import *
random.seed(47)
SC = [["Di Madinah, ada sebuah telaga", "yang dikaitkan dengan Saidina Uthman bin Affan."],
      ["Namanya Telaga Rumah."],
      ["Rasulullah bersabda:", "sesiapa yang menggali Telaga Rumah,", "baginya syurga.", "Kata Uthman:", "maka aku menggalinya.", "Hadis riwayat Bukhari."],
      ["Dalam riwayat lain,", "Baginda menyeru supaya telaga itu dibeli", "dan timbanya bersama timba kaum Muslimin,", "lalu Uthman membelinya.", "Ertinya, air itu untuk semua."],
      ["Hari ini, telaga itu masih wujud,", "di barat laut Masjid Nabawi."],
      ["Pengajarannya: harta yang dikongsi untuk orang ramai,", "itulah yang kekal.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-telaga-rumah-uthman.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_telaga = S.t("telaga"); t_yang = S.t("yang"); t_namanya = S.t("Namanya", 1); t_nama = S.t("Telaga", 1)
t_rasul = S.t("Rasulullah", 2); t_sesiapa = S.t("sesiapa", 2); t_baginya = S.t("baginya", 2); t_syurga = S.t("syurga", 2); t_kata = S.t("Kata", 2); t_maka = S.t("maka", 2); t_gali = S.t("menggalinya", 2); t_hadis = S.t("Hadis", 2)
t_baginda = S.t("Baginda", 3); t_timbanya = S.t("timbanya", 3); t_muslimin = S.t("Muslimin", 3); t_lalu = S.t("lalu", 3); t_ertinya = S.t("Ertinya", 3); t_air = S.t("air", 3); t_semua = S.t("semua", 3)
t_hari = S.t("Hari", 4); t_masih = S.t("masih", 4); t_di = S.t("di", 4); t_barat = S.t("barat", 4); t_masjid = S.t("Masjid", 4)
t_peng = S.t("Pengajarannya", 5); t_itulah = S.t("itulah", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5, 1)
WX, WY = 0.0, 0.0                  # telaga
MX, MY = 12.0, -12.0               # Masjid Nabawi (ilustrasi): di tenggara telaga, jadi telaga di barat laut masjid
MW, MDP = 7.0, 6.0
WR, WH = 1.05, 0.75                # jejari dan tinggi dinding telaga
PEAKS = [(random.uniform(-60, 60), random.uniform(34, 70), random.uniform(2, 6), random.uniform(4, 8)) for _ in range(10)]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.07 * math.sin(x * 0.51 + y * 0.37)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, math.hypot(x - WX, y - WY) / 8.0) * min(1.0, math.hypot(x - MX, y - MY) / 9.0)
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 4.0)); c = np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 88.0]) * k
    g = 0.55 * (1 - smooth((math.hypot(x - WX, y - WY) - 6.0) / 7.0)); return c * (1 - g) + np.array([170, 172, 112.0]) * g   # tanah kebun lebih hijau
STONE, STONET, WOOD, WOODD, WATER, GOLD, ROPE = (178, 166, 150), (206, 196, 180), (150, 104, 62), (112, 76, 46), (70, 150, 190), (255, 214, 120), (196, 170, 120)
def disc(d, x, y, z, r, c, n=12, **k):
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        d.tri((x, y, z), (x + r * math.cos(a0), y + r * math.sin(a0), z), (x + r * math.cos(a1), y + r * math.sin(a1), z), c, ds=True, **k)
def bucket(d, x, y, z, s=1.0, rot=0.0):
    # timba kayu: silinder tirus, gelang gelap, air di dalam, pemegang
    if s <= 0.03: return
    n = 8; r0, r1, h = 0.19 * s, 0.27 * s, 0.38 * s
    for i in range(n):
        a0, a1 = rot + 2 * math.pi * i / n, rot + 2 * math.pi * (i + 1) / n; c = WOOD if i % 2 else (164, 116, 70)
        d.quad((x + r0 * math.cos(a0), y + r0 * math.sin(a0), z), (x + r0 * math.cos(a1), y + r0 * math.sin(a1), z), (x + r1 * math.cos(a1), y + r1 * math.sin(a1), z + h), (x + r1 * math.cos(a0), y + r1 * math.sin(a0), z + h), c, ds=True)
    disc(d, x, y, z + h * 0.86, r1 * 0.9, WATER, n=8)
    for sg in (-1, 1): d.box(x + sg * r1 * math.cos(rot), y + sg * r1 * math.sin(rot), z + h, 0.04 * s, 0.04 * s, 0.2 * s, WOODD)
    d.box(x, y, z + h + 0.2 * s, 2 * r1 + 0.04 * s, 0.04 * s, 0.04 * s, WOODD, rot=rot)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, MX, MY, 10.5, 80, hole=7.6)
    n = 0
    while n < 90:   # kebun kurma di sekeliling telaga (ruang lapang di tengah)
        a = random.uniform(0, 6.283); r = random.uniform(3.6, 12.5); x, y = WX + r * math.cos(a), WY + r * math.sin(a)
        if math.hypot(x - MX, y - MY) < 11.5 or (y < -1.5 and r < 9.5 and -6.5 < x < 8.5): continue   # ruang lapang di hadapan kamera
        palm(sc, hgt, x, y); n += 1
    z0 = hgt(WX, WY); ns = 12   # telaga batu bulat: tiga lapis batu berselang
    for r_ in range(3):
        for i in range(ns):
            a = 2 * math.pi * (i + 0.5 * (r_ % 2)) / ns; tone = random.uniform(0.9, 1.06)
            sc.box(WX + WR * math.cos(a), WY + WR * math.sin(a), z0 + r_ * WH / 3, 2 * math.pi * WR / ns * 0.98, 0.34, WH / 3 - 0.015, tuple(v * tone for v in STONE), rot=a + math.pi / 2, top=tuple(v * tone for v in STONET))
    disc(sc, WX, WY, z0 - 0.02, WR + 0.75, (196, 176, 140), n=16, layer=1)   # tapak batu rata
    for sg in (-1, 1): sc.box(WX + sg * (WR + 0.3), WY, z0, 0.16, 0.16, 2.1, WOODD)   # rangka kayu
    sc.box(WX, WY, z0 + 2.1, 2 * (WR + 0.3) + 0.4, 0.16, 0.14, WOOD); sc.box(WX, WY, z0 + 1.82, 2 * (WR + 0.3), 0.2, 0.2, (170, 122, 74))
    return sc
def ring(d, c, r, w, col_):
    n = 36
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.8) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], col_, emit=True, ds=True)
def modern(d, s):
    # Masjid Nabawi hari ini (ilustrasi, bukan skala): halaman putih, dinding, menara, kubah hijau
    if s <= 0.03: return
    z = hgt(MX, MY); h = 1.2 * s
    d.box(MX, MY, z - 0.02, MW + 4, MDP + 4, 0.04, (238, 234, 226)); d.box(MX, MY, z, MW, MDP, h, (236, 232, 222), top=(246, 244, 238))
    d.pyramid(MX + 1.0, MY - 1.2, z + h, 1.05 * s, 1.2 * s, (40, 132, 84), n=10)
    for mx, my in [(-MW / 2, -MDP / 2), (MW / 2, -MDP / 2), (-MW / 2, MDP / 2), (MW / 2, MDP / 2)]:
        d.box(MX + mx, MY + my, z, 0.42, 0.42, 3.6 * s, (232, 228, 218)); d.pyramid(MX + mx, MY + my, z + 3.6 * s, 0.32 * s, 0.8 * s, (212, 170, 70), n=6)
BK = [(0.25, -2.0, 0.3), (1.15, -1.85, 1.1), (-0.75, -2.15, 2.0), (1.95, -1.35, 0.6), (-1.7, -1.75, 1.5)]   # timba di tepi telaga (tiada manusia)
t_bk = [lerp(t_timbanya - 0.1, t_muslimin + 0.3, k / 4.0) for k in range(5)]
CH = [0.35 + 2 * math.pi * k / 7 for k in range(7)]   # alur air dari telaga ke kebun
ND = 22; DOTS = [(lerp(MX - 4.2, WX + 1.6, i / (ND - 1.0)), lerp(MY + 4.2, WY - 1.6, i / (ND - 1.0))) for i in range(ND)]
def dynamic(t):
    d = Scene(); glows = []; z0 = hgt(WX, WY)
    lvl = lerp(0.30, 0.56, smooth((t - t_gali + 0.2) / 1.2)); disc(d, WX, WY, z0 + lvl, WR - 0.12, WATER if t > t_gali else (56, 116, 150))   # air di dalam telaga
    bz = z0 + 1.0 + 0.04 * math.sin(t * 1.7); d.box(WX, WY, bz + 0.5, 0.035, 0.035, z0 + 1.82 - bz - 0.5, ROPE); bucket(d, WX, WY, bz, 0.85, rot=0.2 * math.sin(t * 0.9))   # timba tergantung
    for tp in (t_syurga, t_syurga + 0.5, t_gali + 0.1):   # gelang cahaya bulat naik dari telaga
        age = t - tp
        if 0 <= age < 2.4: ring(d, (WX, WY, z0 + WH + 0.1 + age * 0.9), WR + 0.2 + age * 2.2, max(0.05, 0.3 - 0.11 * age), GOLD)
    if t_syurga - 0.1 < t < T4: glows.append((WX, WY, z0 + 1.2, 1.5 * ease((t - t_syurga + 0.1) / 0.5) * (1 - smooth((t - T4 + 0.8) / 0.8)) + 0.15 * math.sin(t * 4)))
    if t >= t_bk[0] - 0.05 and not (T5 + 0.3 < t < T6 - 0.3):
        for (bx, by, br), tb in zip(BK, t_bk):
            k = back((t - tb) / 0.35)
            if t >= tb: bucket(d, WX + bx, WY + by, hgt(WX + bx, WY + by) + 0.02 + (1 - min(1.0, k)) * 0.4, max(0.05, k), rot=br)
    g = ease((t - t_air + 0.2) / 2.2)   # air mengalir ke kebun: untuk semua
    if g > 0.02:
        for a in CH:
            ns = 10
            for i in range(ns):
                u0, u1 = i / ns, (i + 1) / ns
                if u0 >= g: break
                u1 = min(u1, g); r0, r1 = lerp(WR + 0.8, 10.5, u0), lerp(WR + 0.8, 10.5, u1); w = 0.2; ca, sa = math.cos(a), math.sin(a)
                p0, p1 = (WX + r0 * ca, WY + r0 * sa), (WX + r1 * ca, WY + r1 * sa)
                d.quad((p0[0] - w * sa, p0[1] + w * ca, hgt(*p0) + 0.05), (p0[0] + w * sa, p0[1] - w * ca, hgt(*p0) + 0.05), (p1[0] + w * sa, p1[1] - w * ca, hgt(*p1) + 0.05), (p1[0] - w * sa, p1[1] + w * ca, hgt(*p1) + 0.05),
                       (96 + 30 * math.sin(t * 5 - i), 176, 208), layer=1, ds=True, emit=True)
    modern(d, smooth((t - T5 + 0.1) / 0.8))
    if T5 < t < T6 + 0.3:   # peta: penanda bulat di telaga dan titik emas dari masjid ke arah barat laut
        v = 1 - smooth((t - T6 + 0.2) / 0.4); pr = 2.0 + 0.5 * ((t * 0.9) % 1.0)
        ring(d, (WX, WY, z0 + 2.6), pr, 0.32 * v, GOLD); up = clamp((t - t_di + 0.1) / max(0.6, t_masjid - t_di))
        for i, (x, y) in enumerate(DOTS):
            u = i / (ND - 1.0)
            if u > up: break
            k = ease((up - u) * 10) * v; d.box(x, y, hgt(x, y) + 2.4, 0.42 * k, 0.42 * k, 0.1, GOLD, emit=True)
    return d, glows
MC = ((WX + MX) / 2, (WY + MY) / 2)
K = [(0.0, (11, -18, 12.5), (0, 0, 1.0)), (t_telaga, (9.5, -15.5, 10.5), (0, 0, 1.0)), (T2 - 0.2, (6.5, -10.5, 6.5), (0, 0, 0.9)),
     (T2 + 1.0, (4.4, -6.8, 4.0), (0, 0, 1.0)), (T3 - 0.2, (4.0, -6.6, 3.8), (0, 0, 1.0)),
     (T3 + 1.4, (5.4, -7.6, 4.6), (0, 0, 1.1)), (t_syurga, (2.0, -8.8, 5.2), (0, 0, 1.4)), (t_kata + 0.6, (-2.4, -8.2, 4.8), (0, 0, 1.2)), (T4 - 0.2, (-3.8, -7.2, 4.6), (0, 0, 1.1)),
     (T4 + 1.4, (2.6, -7.4, 3.6), (0.2, -1.2, 0.5)), (t_lalu, (3.8, -7.2, 3.6), (0.2, -1.2, 0.5)), (t_air + 1.6, (8.0, -15.0, 13.0), (0, 0, 0.3)), (T5 - 0.2, (8.6, -16.0, 14.0), (0, 0, 0.3)),
     (T5 + 1.3, (MC[0], MC[1] - 22, 64), (MC[0], MC[1] - 1.5, 0)), (T6 - 0.2, (MC[0], MC[1] - 21, 60), (MC[0], MC[1] - 1.5, 0)),
     (T6 + 1.5, (6.4, -10.4, 6.2), (0, 0, 0.9)), (t_follow, (8.0, -13.0, 8.0), (0, 0, 0.9)), (S.END, (9.0, -15.0, 9.5), (0, 0, 0.9))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T4: return pmix("dawn", "day", (t - T2 + 1.0) / 3.0)
    if t < T5: return pmix("day", "day", 0)
    if t < T6: return pmix("day", "day", 0)
    return pmix("day", "dusk", (t - T6) / 1.8)
NORTH = mk_text("U", "bold", 34, (250, 246, 236))
def overlay(base, d, t, proj):   # penunjuk utara pada peta (babak 5 sahaja)
    a = clamp((t - T5 - 0.9) / 0.3) * clamp((T6 - 0.25 - t) / 0.25)
    if a <= 0.02: return
    x, y = 930, 620; c = (250, 246, 236, int(255 * a))
    d.polygon([(x, y - 46), (x - 20, y), (x + 20, y)], fill=(255, 214, 120, int(255 * a)), outline=(40, 34, 30, int(255 * a))); d.line([x, y, x, y + 44], fill=c, width=5); paste(base, NORTH, x, y - 78, a)
WTOP = (WX, WY, 2.3)
run(dict(S=S, tag="rm", out=os.environ.get("OUT", "rumah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0062,
    hook=[(0.1, [("Sebuah telaga ", INK), ("di Madinah", GOLDT)], 330)],
    labels=[("Madinah", None, (WX - 5.0, WY + 7.0, 2.2), 0.6, t_yang + 0.6, INK), ("Telaga Rumah", None, WTOP, t_nama - 0.15, t_sesiapa - 0.3, GOLDT),
            ("Untuk semua", None, (WX, WY, 1.0), t_air + 0.5, T5 - 0.2, GRN),
            ("Telaga Rumah", None, (WX, WY, 2.6), T5 + 1.0, t_di - 0.15, GOLDT), ("Barat laut Masjid Nabawi", None, (WX, WY, 2.6), t_di, T6 - 0.3, GOLDT),
            ("Masjid Nabawi", None, (MX + 1.0, MY - 1.2, 2.6), T5 + 1.0, T6 - 0.3, INK)],
    caps=[(t_sesiapa - 0.1, t_baginya - 0.4, [("“Sesiapa yang menggali ", INK), ("Telaga Rumah,", GOLDT)]), (t_baginya - 0.1, t_kata - 0.4, [("baginya ", INK), ("syurga”", GOLDT)]),
          (t_kata - 0.1, t_hadis - 0.4, [("Kata Uthman: ", INK), ("“Maka aku menggalinya”", GOLDT)]), (t_hadis - 0.1, T4 - 0.2, [("HR Bukhari", INK)]),
          (T4 + 0.15, t_timbanya - 0.4, [("Dalam ", INK), ("riwayat lain", GOLDT)]), (t_timbanya - 0.1, t_lalu - 0.4, [("Timbanya bersama ", INK), ("timba kaum Muslimin", GOLDT)]),
          (t_lalu - 0.1, t_ertinya - 0.1, [("Uthman ", INK), ("membelinya", GOLDT)]), (t_masih - 0.1, t_di - 0.2, [("Masih ", INK), ("wujud", GOLDT)]),
          (T6 + 0.2, t_itulah - 0.4, [("Harta yang ", INK), ("dikongsi", GRN)]), (t_itulah - 0.1, t_follow - 0.2, [("Itulah yang ", INK), ("kekal", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Harta yang dikongsi, itulah yang kekal", white=[t_syurga],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_syurga, 0.45], [t_gali, 0.3], [t_hari, 0.3]], "ticks": [t_nama] + t_bk, "riser_end": t_syurga, "shimmer": t_air, "water": True, "pop": [t_follow, t_untuk]}))
