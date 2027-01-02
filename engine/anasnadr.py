# Sirah 3D (stok 2 Jan 2027): Anas bin an-Nadr RA, janji selepas Badar. Lafaz ikut HR Bukhari (skrip lulus Zaid 2 Jan 2027).
# TANPA manusia: Rasulullah SAW dan para sahabat TIDAK digambarkan (tiada susuk, bayang atau cahaya penanda orang). Pasukan hanya blok berbendera.
# Satu blok berbendera hijau yang berasingan hanyalah penanda kedudukan di medan (ilustrasi); nama muncul sebagai teks pil sahaja, tidak dilekatkan pada blok.
# "Lebih lapan puluh luka": teks pil sahaja + satu bendera terpacak di tanah. Tiada jasad, tiada darah, tiada kubur.
# Cahaya lembut di lereng Uhud ketika "bau syurga berhampiran Uhud" ialah cahaya pada gunung, bukan penanda mana-mana orang.
# Dua "dunia" dalam satu terrain: Uhud di sekitar asalan (+y utara, rabung Jabal Uhud di y=44, Madinah di selatan), lembah Badar dialih ke x = BX (jauh, dipisah kabus).
from ezlib import *
random.seed(73)
SC = [["Dia terlepas Perang Badar.", "Lalu dia berjanji sesuatu", "yang hanya dapat dibuktikan kemudian,", "di Uhud."],
      ["Namanya Anas bin an-Nadr.", "Katanya kepada Rasulullah:", "jika Allah memberi aku peluang berperang,", "Allah pasti melihat apa yang aku lakukan."],
      ["Di Uhud, ketika ramai berundur,", "dia mara dan berkata:", "aku mencium bau syurga berhampiran Uhud."],
      ["Pada tubuhnya ditemui", "lebih lapan puluh luka.", "Hanya saudara perempuannya yang mengenalinya,", "melalui hujung jarinya.", "Hadis riwayat Bukhari."],
      ["Pengajarannya:", "tunaikan janji anda kepada Allah.", "Pernahkah anda menziarahi Uhud?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-anas-bin-an-nadr.json")); T1, T2, T3, T4, T5 = S.TS
t_badar = S.t("Badar"); t_lalu = S.t("Lalu"); t_kemudian = S.t("kemudian"); t_uhud1 = S.t("Uhud")
t_katanya = S.t("Katanya", 1); t_jika = S.t("jika", 1); t_allah2 = S.t("Allah", 1, 1)
t_ramai = S.t("ramai", 2); t_dia = S.t("dia", 2); t_mara = S.t("mara", 2); t_aku = S.t("aku", 2); t_bau = S.t("bau", 2)
t_lebih = S.t("lebih", 3); t_luka = S.t("luka", 3); t_hanya = S.t("Hanya", 3); t_melalui = S.t("melalui", 3); t_hadis = S.t("Hadis", 3)
t_tunaikan = S.t("tunaikan", 4); t_pernah = S.t("Pernahkah", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
BX = 300.0
HX, HY = 12.0, 9.0
WELLS = [(-4, 15), (4, 1), (0, -18)]
def hill(x, y): return 2.7 * math.exp(-(((x - HX) / 3.4) ** 2 + ((y - HY) / 2.6) ** 2))
def uh(x, y): return math.exp(-((y - 44) / 9.0) ** 2) * (15 + 5 * math.sin(x * 0.16 + 1) + 3 * math.sin(x * 0.47)) / (1 + (abs(x) / 48.0) ** 4)
def hgt_uhud(x, y):
    n = 0.3 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.18 * math.sin(x * 0.53 + y * 0.41)
    flat = 0.25 if (-18 < x < 28 and -16 < y < 28) else 1.0; d = math.hypot(x, y - 5)
    return n * flat + uh(x, y) + hill(x, y) + max(0.0, (d - 64) / 10.0) ** 1.6 * 6
def hgt_badar(x, y):
    n = 0.25 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.15 * math.sin(x * 0.53 + y * 0.41); flat = 0.25 if abs(x) < 15 else 1.0
    side = 6.5 * (1 - math.exp(-(max(0.0, abs(x) - 17) / 7.0) ** 2)) * (0.8 + 0.2 * math.sin(y * 0.2 + x * 0.1))
    dune = 5.5 * math.exp(-((y + 34) / 5.5) ** 2) * (0.85 + 0.15 * math.sin(x * 0.3)); far = max(0.0, (math.hypot(x, y) - 66) / 10.0) ** 1.6 * 6
    return n * flat + side + dune + far
def hgt(x, y): return hgt_badar(x - BX, y) if x > 150 else hgt_uhud(x, y)
def col(x, y, z):
    if x > 150:
        k = min(1.0, max(0.0, (z - 1.2) / 4.0)); return np.array([228, 192, 142.0]) * (1 - k) + np.array([196, 150, 104.0]) * k
    m = min(1.0, uh(x, y) / 5.0); k = min(1.0, hill(x, y) / 1.6) * (1 - m)
    base = np.array([226, 190, 140.0]) * (1 - k) + np.array([176, 134, 100.0]) * k
    return base * (1 - m) + np.array([156, 92, 74.0]) * m * (0.88 + 0.12 * math.sin(x * 0.7 + y))
LONE1 = (BX + 1.5, 25.0)          # babak 1: jauh dari medan Badar
FLAG = (2.0, 23.5)                # babak 4: bendera terpacak di dataran Uhud
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=82.0, cx=0.0, cy=5.0); terrain(sc, hgt, col, n=52, ext=82.0, cx=BX, cy=0.0)
    patch(sc, hgt, lambda x, y, z: col(x, y, z) if hill(x, y) > 0.12 else None, HX - 7, HX + 7, HY - 6, HY + 6)
    city(sc, hgt, 5, -27, 7.0, 130)
    for _ in range(70):
        ang = random.uniform(0, 6.3); rad = random.uniform(7.5, 12.5); palm(sc, hgt, 5 + rad * math.cos(ang), -27 + rad * math.sin(ang))
    for _ in range(50):
        x, y = random.uniform(-40, 44), random.uniform(-20, 30)
        if (-14 < x < 18 and -22 < y < 36) or hill(x, y) > 0.1: continue
        s_ = random.uniform(0.3, 0.9); tone = random.uniform(0.8, 1.1); sc.box(x, y, hgt(x, y) - 0.05, s_, s_, s_ * 0.6, (150 * tone, 118 * tone, 92 * tone), rot=random.uniform(0, 3))
    for wx, wy in WELLS:   # telaga Badar (ilustrasi)
        sc.pyramid(BX + wx, wy, 0.05, 1.0, 0.0, (70, 150, 204), n=8, emit=True, layer=1, ds=True)
        for k in range(8):
            a = 2 * math.pi * k / 8; sc.box(BX + wx + 1.15 * math.cos(a), wy + 1.15 * math.sin(a), 0, 0.5, 0.36, 0.34, (170, 150, 128), rot=a + 1.57)
    for _ in range(22):
        x = random.choice((-1, 1)) * random.uniform(8, 14); palm(sc, hgt, BX + x, random.uniform(-14, 20))
    for _ in range(30):
        x, y = BX + random.uniform(-14, 14), random.uniform(12, 40)
        if math.hypot(x - LONE1[0], y - LONE1[1]) < 3: continue
        s_ = random.uniform(0.25, 0.7); tone = random.uniform(0.8, 1.1); sc.box(x, y, hgt(x, y) - 0.05, s_, s_, s_ * 0.6, (160 * tone, 128 * tone, 100 * tone), rot=random.uniform(0, 3))
    return sc
BMUS = [(random.uniform(-5, 5), random.uniform(0, 5), random.uniform(0, 6.3)) for _ in range(32)]
BQUR = [(-9.8 + 1.5 * c + random.uniform(-0.2, 0.2), -1.3 * r + random.uniform(-0.15, 0.15), random.uniform(0, 6.3)) for r in range(6) for c in range(14)]
UMUS = [(-5.5 + 1.5 * c + random.uniform(-0.15, 0.15), 17.0 - 1.15 * r + random.uniform(-0.1, 0.1), random.uniform(0, 6.3), random.random()) for r in range(5) for c in range(11) if not (r == 0 and c == 5)]
UQUR = [(-8.5 + 1.5 * c + random.uniform(-0.2, 0.2), 27.5 + 1.2 * r + random.uniform(-0.15, 0.15), random.uniform(0, 6.3)) for r in range(4) for c in range(15)]
LONEB, LONEF = (64, 104, 86), (36, 170, 104)
def lone(t):
    if t < T2: return LONE1
    if t < T3: u = (t - T2) / (T3 - T2); return (4.0 - 2.0 * u, -3.0 + 17.0 * u)
    return (2.0, 18.4 + (FLAG[1] - 18.4) * smooth((t - (t_mara - 0.4)) / (T4 - 0.3 - (t_mara - 0.4))))
def dynamic(t):
    d = Scene(); glows = []
    if t < T2:   # Badar: dua pasukan berdepan di lembah; satu blok hijau jauh di belakang, tidak bersama
        qy = -6.0 - 14 * smooth((t - t_lalu) / 3.5)
        for x, y, ph in BMUS: unit(d, hgt, BX + x, 2.0 + y, t, ph, MUSB, MUSF, 1.0, hop=True)
        for x, y, ph in BQUR: unit(d, hgt, BX + x, qy + y, t, ph, QURB, QURF, 1.0, hop=t > t_lalu)
        unit(d, hgt, LONE1[0], LONE1[1], t, 0.7, LONEB, LONEF, 1.0, big=1.5)
    elif t < T3:   # perjalanan masa: blok hijau menuju dataran Uhud; pasukan belum kelihatan
        x, y = lone(t); unit(d, hgt, x, y, t, 0.7, LONEB, LONEF, 1.0, hop=True, big=1.5)
    elif t < T4:
        fb = smooth((t - (t_ramai - 0.2)) / 2.8)   # ramai berundur ke selatan
        for k, (x, y, ph, rr) in enumerate(UMUS):
            s_ = back((t - T3 - 0.008 * k) / 0.3); unit(d, hgt, x + (x - 2) * 0.35 * fb, y - (9 + 5 * rr) * fb, t, ph, MUSB, MUSF, s_, hop=0.02 < fb < 0.98)
        for k, (x, y, ph) in enumerate(UQUR):
            s_ = back((t - T3 - 0.005 * k) / 0.3); unit(d, hgt, x, y - 1.5 * smooth((t - t_ramai) / 3.0), t, ph, QURB, QURF, s_, hop=t > t_ramai)
        x, y = lone(t); unit(d, hgt, x, y, t, 0.7, LONEB, LONEF, 1.0, hop=t_mara - 0.4 < t < T4 - 0.3, big=1.5)
        g = smooth((t - t_bau + 0.2) / 0.9)
        if g > 0.02:
            for gx, gz, gs in ((2, 6.4, 6.0), (0.5, 6.2, 5.0), (3.5, 6.2, 5.0), (2, 7.5, 5.0), (1.2, 5.5, 4.5), (2.8, 5.5, 4.5)):
                glows.append((gx, 33.0, gz, gs * g * (1 + 0.08 * math.sin(t * 3 + gx))))
    elif t < T5:   # satu bendera terpacak, diam. Tiada jasad.
        x, y = FLAG; z = hgt(x, y)
        d.box(x, y, z, 0.09, 0.09, 2.3, (52, 40, 36)); d.tri((x, y, z + 2.3), (x, y, z + 1.55), (x + 1.05, y, z + 1.92), LONEF, ds=True)
    return d, glows
K = [(-1.2, (BX + 5.5, 33.5, 4.6), (BX + 1.4, 22.5, 1.0)), (t_lalu, (BX + 7.5, 37, 7.5), (BX + 1.0, 19.5, 0.8)), (T2 - 0.03, (BX + 11, 44, 13), (BX + 0.5, 15, 0)),
     (T3 - 0.03, (0, 0, 9), (0, 30, 6)), (T3 + 0.03, (20, -4, 13), (2, 21, 1.5)), (t_ramai + 0.8, (17, 1, 11), (2, 20, 1.5)), (t_mara + 0.3, (9.0, 1.0, 12.0), (2, 23.5, 1.6)),
     (t_bau + 0.6, (7.0, 0.0, 13.0), (2, 26, 2.2)), (T4 - 0.03, (6.0, 1.0, 12.6), (2, 26.3, 2.4)),
     (T4 + 0.03, (9.5, 15.5, 2.6), (2, 23.5, 0.9)), (t_luka + 0.4, (8.0, 14.5, 3.0), (2, 23.5, 0.8)), (t_melalui, (-1.5, 13.5, 3.4), (2, 23.5, 0.8)), (T5 - 0.03, (-6.0, 15.5, 3.8), (2, 23.5, 0.9)),
     (T5 + 0.03, (10, -30, 9), (1, 40, 8)), (t_pernah, (7, -40, 13), (1, 40, 7)), (S.END, (4, -50, 19), (1, 40, 6))]
def cam(t):
    if T2 <= t < T3:   # ikut blok hijau dari belakang; kamera naik perlahan hingga rabung Uhud kelihatan penuh
        x, y = lone(t); u = smooth((t - T2) / (T3 - T2))
        return np.array([x + 3.2 - 1.2 * u, y - 9.0 - 2.5 * u, 4.6 + 3.0 * u]), np.array([x - 0.3, y + 1.5, 1.5 + 0.3 * u])
    return camera(K, t, lift=0)
DIM = pmix("dusk", "night", 0.25); WARL = pmix("day", "war", 0.6)
def env(t):
    if t < T2: return pmix("dusk", "day", (t + 1.0) / 3.0)
    if t < T3: return pmix("dawn", "day", (t - T2) / 4.0)
    if t < T4: return pmix("day", WARL, (t - t_ramai + 0.3) / 1.5)
    if t < T5: return pmix(WARL, DIM, (t - T4) / 1.6)
    return pmix("dawn", "day", (t - T5) / 2.5)
def overlay(base, d, t, proj):   # kiraan gaya pil sahaja: "Lebih 80 luka"
    t0, t1 = t_lebih - 0.15, t_hanya - 0.25
    if t0 <= t <= t1 + 0.25:
        n = int(80 * ease((t - t0) / 0.9))
        paste(base, pill((("Lebih ", INK), ("%d luka" % n, REDT)), 62, pad=(46, 26)), W / 2, 330, clamp((t1 + 0.25 - t) / 0.25), max(0.05, back((t - t0) / 0.4)))
def lone_anc(t):
    x, y = lone(t); return (x, y, hgt(x, y) + 2.1)
run(dict(S=S, tag="anr", out=os.environ.get("OUT", "anasnadr.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Dia terlepas ", INK), ("Perang Badar", GOLDT)], 330)],
    labels=[("Terlepas Badar", None, lone_anc, 0.5, T2 - 0.35, GOLDT), ("Medan Badar", None, (BX, -1.0, 1.6), t_badar, T2 - 0.35, INK),
            ("Jabal Uhud", None, (0, 33, 6), T3 + 0.5, t_mara - 0.2, INK),
            ("Jabal Uhud, Madinah", None, (1, 43, 18), T5 + 0.6, 999, GOLDT)],
    caps=[(T2 + 0.2, t_katanya - 0.25, [("Anas ", INK), ("bin an-Nadr", GOLDT)]), (t_katanya - 0.05, t_jika - 0.25, [("Katanya kepada ", INK), ("Rasulullah", GRN)]),
          (t_jika - 0.05, t_allah2 - 0.25, [("Jika Allah ", INK), ("memberi peluang", GOLDT)]), (t_allah2 - 0.05, T3 - 0.3, [("Allah pasti ", INK), ("melihat", GOLDT)]),
          (T3 + 0.2, t_dia - 0.25, [("Ramai ", INK), ("berundur", REDT)]), (t_dia - 0.05, t_aku - 0.25, [("Dia ", INK), ("mara", GRN)]),
          (t_aku - 0.05, T4 - 0.3, [("Bau syurga ", GOLDT), ("berhampiran Uhud", INK)]),
          (t_hanya - 0.05, t_melalui - 0.25, [("Dikenali ", INK), ("saudara perempuannya", GOLDT)]), (t_melalui - 0.05, t_hadis - 0.3, [("Melalui ", INK), ("hujung jarinya", GOLDT)]),
          (t_hadis - 0.1, T5 - 0.25, [("HR ", INK), ("Bukhari", GOLDT)]),
          (t_tunaikan - 0.1, t_pernah - 0.25, [("Tunaikan ", INK), ("janji kepada Allah", GRN)]), (t_pernah - 0.05, t_follow - 0.2, [("Pernahkah anda ", INK), ("ke Uhud?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Tunaikan janji anda kepada Allah",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_mara, 0.5], [t_luka, 0.6]], "ticks": [t_lalu, t_uhud1, t_katanya, t_ramai, t_melalui], "riser_end": t_mara, "shimmer": t_bau, "water": False, "pop": [t_follow, t_travel]}))
