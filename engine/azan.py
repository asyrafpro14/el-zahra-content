# Sirah: bagaimana azan bermula (riwayat Ibnu Umar, Bukhari 604 dan Muslim 377). Tanpa susuk: Rasulullah, Umar dan Bilal TIDAK digambarkan
# dalam apa-apa bentuk. Jemaah hanya blok kecil berbendera; loceng dan tanduk hanya ikon; seruan hanya gelang emas bulat dari bumbung masjid.
from ezlib import *
random.seed(88)
SC = [["Bagaimana azan bermula?"],
      ["Ketika umat Islam baru tiba di Madinah,", "mereka berkumpul dan mengagak sendiri waktu solat.", "Tiada sesiapa yang menyeru."],
      ["Suatu hari, mereka berbincang.", "Ada yang mencadangkan loceng.", "Ada yang mencadangkan trompet daripada tanduk."],
      ["Lalu Umar berkata:", "mengapa tidak diutus seorang lelaki", "untuk menyeru kepada solat?", "Rasulullah pun bersabda:", "wahai Bilal, bangunlah", "dan serulah kepada solat.", "Hadis riwayat Bukhari dan Muslim."],
      ["Hari ini, azan masih berkumandang di Masjid Nabawi,", "lebih empat belas abad kemudian."],
      ["Pengajarannya: perkara besar boleh lahir daripada perbincangan", "dan satu cadangan yang baik.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-asal-usul-azan.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_berkumpul = S.t("berkumpul", 1); t_agak = S.t("mengagak", 1); t_tiada = S.t("Tiada", 1)
t_bincang = S.t("berbincang", 2); t_loceng = S.t("loceng", 2); t_ada2 = S.t("Ada", 2, 1); t_trompet = S.t("trompet", 2)
t_umar = S.t("Umar", 3); t_mengapa = S.t("mengapa", 3); t_rasul = S.t("Rasulullah", 3); t_wahai = S.t("wahai", 3); t_serulah = S.t("serulah", 3); t_hadis = S.t("Hadis", 3)
t_hari = S.t("Hari", 4); t_lebih = S.t("lebih", 4); t_peng = S.t("Pengajarannya", 5); t_dan = S.t("dan", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
SX, SY = 0.0, 0.0
OW, OD, OH = 3.6, 3.0, 0.75        # masjid asal (ilustrasi): dinding bata tanah, tiang batang kurma, bumbung pelepah
MW, MDP = 11.0, 9.0                # masjid hari ini (ilustrasi)
PEAKS = [(random.uniform(-60, 60), random.uniform(30, 70), random.uniform(2, 6), random.uniform(4, 8)) for _ in range(10)]
def hgt(x, y):
    z = 0.12 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.08 * math.sin(x * 0.51 + y * 0.37)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, math.hypot(x - SX, y - SY) / 8.0)
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 4.0)); return np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 88.0]) * k
MUD, MUDT, TRUNK, FROND, GOLD = (176, 132, 92), (198, 156, 112), (110, 80, 56), (104, 132, 70), (255, 214, 120)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, SX, SY, 15.0, 110, hole=7.2)
    for _ in range(70):
        a = random.uniform(0, 6.28); r = random.uniform(7.5, 22); palm(sc, hgt, SX + r * math.cos(a), SY + r * math.sin(a))
    return sc
def modern(d, s):
    if s <= 0.03: return
    z = hgt(SX, SY); h = 1.5 * s
    d.box(SX, SY, z - 0.02, MW + 6, MDP + 6, 0.04, (238, 234, 226)); d.box(SX, SY, z, MW, MDP, h, (236, 232, 222), top=(246, 244, 238))
    d.pyramid(SX + 1.6, SY + 2.0, z + h, 1.1 * s, 1.3 * s, (40, 132, 84), n=10)
    for mx, my in [(-MW / 2, -MDP / 2), (MW / 2, -MDP / 2), (-MW / 2, MDP / 2), (MW / 2, MDP / 2), (-1.8, -MDP / 2), (1.8, -MDP / 2)]:
        d.box(SX + mx, SY + my, z, 0.5, 0.5, 5.2 * s, (232, 228, 218)); d.pyramid(SX + mx, SY + my, z + 5.2 * s, 0.36 * s, 0.9 * s, (212, 170, 70), n=6)
def original(d, v):
    if v <= 0.03: return
    z0 = hgt(SX, SY); wt = 0.2
    for (cx, cy, sx, sy) in [(0, OD / 2, OW, wt), (-OW / 2, 0, wt, OD), (OW / 2, 0, wt, OD), (-OW / 4 - 0.25, -OD / 2, OW / 2 - 0.5, wt), (OW / 4 + 0.25, -OD / 2, OW / 2 - 0.5, wt)]:   # pintu di dinding selatan
        d.box(SX + cx, SY + cy, z0, sx, sy, OH * v, MUD, top=MUDT)
    for px in (-1.1, 0.0, 1.1):
        for py in (0.35, 1.0): d.box(SX + px, SY + 0.2 + py, z0, 0.14, 0.14, (OH + 0.05) * v, TRUNK)
    for k_ in range(6):
        y0 = SY - 0.1 + k_ * (OD / 2 + 0.1) / 6.0; y1 = y0 + (OD / 2 + 0.1) / 6.0 + 0.03; z = z0 + (OH + 0.06) * v
        d.quad((SX - OW / 2 * v, y0, z), (SX + OW / 2 * v, y0, z), (SX + OW / 2 * v, y1, z), (SX - OW / 2 * v, y1, z), (FROND[0] * (0.9 + 0.04 * k_), FROND[1], FROND[2]), ds=True)
def ring(d, r, w, z):
    n = 44
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.72) / n
        p = [(SX + rr * math.cos(a), SY + rr * math.sin(a)) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))]
        d.quad(*[(x, y, max(z, hgt(x, y) + 0.25)) for x, y in p], GOLD, emit=True, ds=True)
# jemaah (blok kecil berbendera) datang dari arah berlainan pada masa berlainan: mereka mengagak sendiri waktu solat
WALK = [(random.uniform(0, 6.283), random.uniform(9, 14), random.uniform(0, 1), random.uniform(0, 6)) for _ in range(16)]
def dynamic(t):
    d = Scene(); glows = []; z0 = hgt(SX, SY)
    original(d, 1 - smooth((t - (T5 - 0.3)) / 0.5)); modern(d, smooth((t - T5 + 0.1) / 0.9))
    if T2 - 0.5 < t < T4:
        span = (T3 - T2) + 1.0
        for a, r0, u0, ph in WALK:
            ts = T2 - 0.3 + u0 * span * 0.75; u = clamp((t - ts) / 3.2)
            if u <= 0 or u >= 1: continue
            r = lerp(r0, 1.9, smooth(u)); aa = a + 0.25 * math.sin(u * 3 + ph)
            unit(d, hgt, SX + r * math.cos(aa), SY + r * math.sin(aa), t, ph, MUSB, MUSF, s=0.8 * min(1.0, u / 0.1, (1 - u) / 0.12), hop=True)
    # ikon cadangan di atas masjid: loceng, kemudian tanduk; kedua-duanya pudar (tidak dipilih)
    sb = ease((t - t_loceng + 0.5) / 0.35) * (1 - smooth((t - t_ada2 + 0.1) / 0.4))
    if sb > 0.03:
        bz = z0 + 2.3 + 0.08 * math.sin(t * 3); sw = 0.25 * math.sin(t * 5)
        d.pyramid(SX + sw * 0.3, SY, bz, 0.62 * sb, 0.95 * sb, (206, 160, 70), n=10); d.box(SX + sw * 0.3, SY, bz + 0.9 * sb, 0.14 * sb, 0.14 * sb, 0.2 * sb, (150, 110, 50)); d.box(SX + sw, SY, bz - 0.22 * sb, 0.18 * sb, 0.18 * sb, 0.2 * sb, (120, 86, 40))
    sh_ = ease((t - t_trompet + 0.4) / 0.35) * (1 - smooth((t - T4 + 0.2) / 0.5))
    if sh_ > 0.03:
        bz = z0 + 2.4 + 0.08 * math.sin(t * 3)
        for i in range(9):   # tanduk melengkung: hujung kecil ke hujung besar
            u = i / 8.0; ang = -0.5 + 1.9 * u; rr = 0.9; sz = (0.16 + 0.34 * u) * sh_
            d.box(SX - 0.5 + 1.5 * u * sh_, SY, bz - 0.1 + 0.9 * (u ** 2.2) * sh_, sz, sz, sz, (120 + 110 * u, 84 + 110 * u, 50 + 110 * u))
    # seruan: gelang emas bulat merebak dari bumbung masjid (bukan bentuk manusia)
    if t >= t_serulah - 0.1:
        t0 = t_serulah - 0.1
        for k in range(40):
            age = t - t0 - 0.85 * k
            if age < 0: break
            r = 1.2 + age * 6.0
            if r > 46: continue
            ring(d, r, max(0.08, 0.42 - 0.008 * r), z0 + (OH if t < T5 else 1.6) + 0.5)
        glows.append((SX, SY, z0 + (OH + 0.6 if t < T5 else 2.6), 1.6 + 0.25 * math.sin(t * 4)))
    return d, glows
K = [(0.0, (SX + 9, SY - 13, 7.5), (SX, SY, 0.6)), (T2, (SX + 7.5, SY - 11, 6.5), (SX, SY, 0.5)), (T2 + 1.6, (SX + 13, SY - 17, 11), (SX, SY, 0.4)), (T3 - 0.2, (SX + 10, SY - 16, 10), (SX, SY, 0.4)),
     (T3 + 1.2, (SX + 7.5, SY - 11.5, 5.6), (SX, SY, 1.7)), (T4 - 0.2, (SX + 6.0, SY - 12.0, 5.4), (SX, SY, 1.8)), (t_mengapa, (SX + 3.0, SY - 10.0, 4.6), (SX, SY, 0.9)), (t_wahai, (SX - 1.5, SY - 10.5, 5.0), (SX, SY, 0.9)),
     (t_serulah + 1.4, (SX - 8, SY - 19, 13), (SX, SY, 0.6)), (T5 - 0.2, (SX - 11, SY - 24, 17), (SX, SY, 0.6)), (T5 + 1.6, (SX + 16, SY - 27, 17), (SX, SY, 1.6)), (T6 - 0.2, (SX + 18, SY - 25, 15), (SX, SY, 1.6)),
     (t_follow, (SX + 21, SY - 28, 17), (SX, SY, 1.8)), (S.END, (SX + 22, SY - 30, 18), (SX, SY, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T4: return pmix("dawn", "day", (t - T2) / 3.0)
    if t < T5: return pmix("day", "dusk", (t - t_serulah) / 2.0)
    return pmix("dusk", "day", (t - T5) / 1.5)
run(dict(S=S, tag="az", out=os.environ.get("OUT", "azan.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Bagaimana ", INK), ("azan bermula?", GOLDT)], 330)],
    labels=[("Masjid di Madinah", "zaman awal", (SX, SY, OH + 0.5), T2 + 0.5, t_agak - 0.1, INK), ("Mengagak waktu solat", None, (SX, SY - 2.2, 0.5), t_agak, T3 - 0.3, GOLDT),
            ("Loceng?", None, (SX, SY, 3.3), t_loceng - 0.3, t_ada2 - 0.1, INK), ("Trompet?", None, (SX, SY, 3.4), t_trompet - 0.2, T4 - 0.3, INK),
            ("Bilal menyeru kepada solat", None, (SX + 3.2, SY - 3.2, 1.2), t_serulah + 0.3, t_hadis + 1.6, GOLDT), ("Masjid Nabawi", "hari ini", (SX, SY, 6.6), t_hari + 0.7, 999, GOLDT)],
    caps=[(t_tiada - 0.1, T3 - 0.2, [("Tiada ", INK), ("seruan", GOLDT)]), (t_bincang - 0.5, t_loceng - 0.7, [("Mereka ", INK), ("berbincang", GOLDT)]),
          (t_umar - 0.1, t_rasul - 0.2, [("Cadangan Umar: ", INK), ("seorang penyeru", GOLDT)]), (t_wahai - 0.1, t_hadis - 0.2, [("Serulah ", GOLDT), ("kepada solat", INK)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR Bukhari dan Muslim", INK)]), (t_lebih - 0.1, T6 - 0.2, [("Lebih ", INK), ("14 abad", GOLDT)]),
          (T6 + 0.2, t_dan - 0.2, [("Lahir daripada ", INK), ("perbincangan", GRN)]), (t_dan - 0.1, t_follow - 0.2, [("Satu ", INK), ("cadangan yang baik", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Perkara besar lahir daripada perbincangan", white=[t_serulah, t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_serulah, 0.5], [t_hari, 0.3]], "ticks": [t_loceng, t_trompet, t_umar], "riser_end": t_serulah, "shimmer": t_serulah + 0.2, "pop": [t_follow, t_untuk]}))
