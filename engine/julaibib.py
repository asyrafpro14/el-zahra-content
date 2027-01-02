# Stok 2 Jan 2027 (siri "Sirah 3D"): Julaibib RA, orang yang tidak disebut. Lafaz HR Muslim 2472 sahaja (semakan Zaid 2 Jan 2027: tulis "HR Muslim").
# TANPA manusia: Rasulullah SAW, Julaibib RA dan para sahabat TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda); nama dan sabda hanya teks.
# Tentera hanya blok kecil berbendera. "Beberapa nama" = kad terapung TANPA nama (nama sebenar tidak disebut dalam skrip); satu kad kosong bercahaya = yang tidak disebut.
# Tempat ditemui: satu bendera hijau terpacak dan tujuh bendera gelap patah di tanah (ilustrasi). Tiada jasad, tiada darah, tiada kubur. Nama peperangan tidak disebut, jadi tiada label tempat.
from ezlib import *
random.seed(97)
SC = [["Selepas satu peperangan,", "para sahabat ditanya:", "adakah kamu kehilangan sesiapa?"],
      ["Mereka menyebut beberapa nama.", "Ditanya lagi,", "akhirnya mereka menjawab: tidak.", "Tetapi ada seorang yang tidak disebut."],
      ["Rasulullah bersabda:", "tetapi aku kehilangan Julaibib,", "carilah dia.", "Mereka menemuinya gugur", "di sisi tujuh orang musuh."],
      ["Baginda berdiri di sisinya dan bersabda:", "dia membunuh tujuh orang,", "kemudian mereka membunuhnya.", "Dia daripadaku,", "dan aku daripadanya.", "Hadis riwayat Muslim."],
      ["Pengajarannya:", "orang yang tidak disebut manusia", "mungkin sangat mulia di sisi Allah.", "Siapa yang anda mahu hargai hari ini?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-julaibib.json")); T1, T2, T3, T4, T5 = S.TS
t_ditanya = S.t("ditanya"); t_adakah = S.t("adakah")
t_menyebut = S.t("menyebut", 1); t_lagi = S.t("Ditanya", 1); t_akhirnya = S.t("akhirnya", 1); t_tidak = S.t("tidak", 1); t_tetapi = S.t("Tetapi", 1); t_seorang = S.t("seorang", 1)
t_aku = S.t("aku", 2); t_julaibib = S.t("Julaibib", 2); t_carilah = S.t("carilah", 2); t_menemui = S.t("Mereka", 2); t_sisi = S.t("di", 2); t_tujuh = S.t("tujuh", 2)
t_dia1 = S.t("dia", 3); t_kemudian = S.t("kemudian", 3); t_dia2 = S.t("Dia", 3, 1); t_dan2 = S.t("dan", 3, 1); t_hadis = S.t("Hadis", 3)
t_orang = S.t("orang", 4); t_mungkin = S.t("mungkin", 4); t_siapa = S.t("Siapa", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
SX, SY = 31.0, 7.0          # tempat sunyi di hujung dataran
EC = (8.6, 0.0, 3.7)        # kad kosong (yang tidak disebut)
RIDGE = [(70 * math.cos(a) * random.uniform(0.85, 1.15), 70 * math.sin(a) * random.uniform(0.85, 1.15), random.uniform(6, 12), random.uniform(10, 16)) for a in [0.3 + 6.283 * k / 11 for k in range(11)]]
def hgt(x, y):
    z = 0.16 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.08 * math.sin(x * 0.53 + y * 0.41)
    flat = 0.2 if (math.hypot(x, y) < 12 or math.hypot(x - SX, y - SY) < 9) else 1.0; z *= flat
    for px, py, ph, pr in RIDGE: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 1.0) / 6.0)); return np.array([226, 192, 144.0]) * (1 - k) + np.array([150, 104, 86.0]) * k
ARMY = [(-6.3 + 1.4 * c + random.uniform(-0.15, 0.15), -3.0 + 1.25 * r + random.uniform(-0.12, 0.12), random.uniform(0, 6.3)) for r in range(6) for c in range(10)]
SEARCH = [(SX - 5.5 + 1.1 * math.cos(a), SY - 2.6 + 1.5 * a + 0.3 * math.sin(3 * a), random.uniform(0, 6.3), random.uniform(0, 0.5)) for a in [-1.5 + 0.55 * k for k in range(7)]]
CARDS = [(-1.9, 4.9), (0.1, 3.9), (1.9, 5.1), (-2.0, 2.9), (2.0, 3.0)]
FALLEN = [(a, random.uniform(1.7, 2.7), random.uniform(0, 3.14), random.uniform(0.5, 1.0)) for a in [0.45 + 6.283 * k / 7 + random.uniform(-0.18, 0.18) for k in range(7)]]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=90.0, cx=14.0)
    for _ in range(70):
        x, y = random.uniform(-30, 58), random.uniform(-30, 34)
        if math.hypot(x, y) < 11 or math.hypot(x - SX, y - SY) < 6: continue
        z = hgt(x, y); s_ = random.uniform(0.25, 0.8); tone = random.uniform(0.8, 1.08)
        sc.box(x, y, z - 0.05, s_, s_, s_ * 0.6, (150 * tone, 118 * tone, 92 * tone), rot=random.uniform(0, 3))
    return sc
def card(d, x, z, s, empty=False):
    if s <= 0.03: return
    w, h = 1.5 * s, 0.9 * s
    if empty:   # bingkai emas, tengah kosong
        d.box(x, 0.0, z - h / 2, w, 0.05, h, (255, 214, 120), emit=True)
        d.box(x, -0.04, z - h / 2 + 0.09 * s, w - 0.18 * s, 0.05, h - 0.18 * s, (250, 244, 228), emit=True)
    else:       # kad krim dengan dua garis (tanpa nama sebenar)
        d.box(x, 0.0, z - h / 2, w, 0.05, h, (250, 246, 236), emit=True)
        d.box(x - 0.12 * s, -0.04, z + 0.10 * s, 1.1 * s, 0.05, 0.13 * s, (30, 120, 80), emit=True)
        d.box(x - 0.27 * s, -0.04, z - 0.22 * s, 0.8 * s, 0.05, 0.09 * s, (170, 160, 146), emit=True)
def fallen(d, t):   # tujuh bendera gelap patah, terbaring di tanah; tiada jasad
    for a, r, rot, ln in FALLEN:
        x, y = SX + r * math.cos(a), SY + r * math.sin(a); z = hgt(x, y) + 0.02; ca, sa = math.cos(rot), math.sin(rot)
        d.box(x, y, z, 0.9 * ln, 0.07, 0.07, (52, 38, 36), rot=rot)
        bx, by = x + 0.62 * ln * ca, y + 0.62 * ln * sa; d.box(bx + 0.22 * math.cos(rot + 0.7), by + 0.22 * math.sin(rot + 0.7), z, 0.5, 0.07, 0.07, (52, 38, 36), rot=rot + 0.7)   # hujung tiang patah
        ex, ey = x - 0.45 * ln * ca, y - 0.45 * ln * sa; px, py = -sa, ca
        d.tri((ex, ey, z + 0.03), (ex + 0.5 * ca, ey + 0.5 * sa, z + 0.03), (ex + 0.25 * ca + 0.62 * px, ey + 0.25 * sa + 0.62 * py, z + 0.03), (118, 40, 40), ds=True, layer=1)
def dynamic(t):
    d = Scene(); glows = []
    go = smooth((t - t_carilah) / 2.6)
    for k, (x, y, ph) in enumerate(ARMY): unit(d, hgt, x, y, t, ph, MUSB, MUSF)
    if t >= t_carilah - 0.2:   # kumpulan pencari (blok berbendera) bergerak ke tempat sunyi dan berhenti pada jarak hormat
        for k, (x, y, ph, lag) in enumerate(SEARCH):
            u = smooth((t - t_carilah - lag * 0.6) / 2.2); xx, yy = lerp(7.5, x, u), lerp(-2.5 + 0.9 * k, y, u)
            unit(d, hgt, xx, yy, t, ph, MUSB, MUSF, back((t - t_carilah + 0.2) / 0.3), hop=(0.02 < u < 0.98))
    hide = 1 - smooth((t - t_carilah - 0.2) / 0.6)
    if t >= t_menyebut - 0.1 and hide > 0.02:
        dim = 1 - 0.25 * smooth((t - t_tidak) / 0.6)
        for k, (x, z) in enumerate(CARDS):
            card(d, x, z + 0.07 * math.sin(t * 1.7 + k), back((t - t_menyebut + 0.1 - 0.32 * k) / 0.35) * hide * dim)
    if t >= t_seorang - 0.15 and hide > 0.02:
        s_ = back((t - t_seorang + 0.15) / 0.4) * hide; z = EC[2] + 0.07 * math.sin(t * 1.7 + 2.5)
        card(d, EC[0], z, s_ * 1.12, empty=True); glows.append((EC[0], -0.2, z, (1.5 + 0.25 * math.sin(t * 3)) * s_))
    if t >= t_carilah - 0.2:
        fallen(d, t); z = hgt(SX, SY)
        d.box(SX, SY, z, 0.09, 0.09, 2.4, (60, 44, 36)); fl = 0.16 * math.sin(t * 4.2)
        d.tri((SX, SY, z + 2.4), (SX, SY, z + 1.72), (SX + 1.05, SY + fl, z + 2.06), (40, 150, 96), ds=True, emit=True)
    return d, glows
def orb(a, r, z): return (SX + r * math.cos(a), SY + r * math.sin(a), z)
C = (SX, SY, 0.5)
K = [(-1.2, (-11.0, -8.5, 1.5), (0, 0, 1.2)), (t_adakah, (-6.0, -12.0, 2.6), (0, 0, 1.6)), (T2 - 0.2, (-3.0, -13.5, 3.3), (0, 0, 2.4)),
     (t_menyebut + 1.3, (0.0, -14.5, 4.6), (0, 0, 3.5)), (t_tetapi, (0.8, -15.5, 4.9), (0.5, 0, 3.4)),
     (t_seorang + 0.1, (7.6, -9.5, 4.1), (EC[0] - 0.3, 0, 3.3)), (t_julaibib + 0.5, (8.8, -7.6, 4.0), (EC[0], 0, 3.4)), (t_carilah, (9.4, -7.4, 4.0), (EC[0] + 0.6, 0, 3.3)),
     (t_menemui + 0.9, orb(-2.35, 12.5, 5.6), C), (T4 - 0.2, orb(-2.05, 10.5, 5.0), C),
     (t_dia1, orb(-1.75, 9.6, 5.6), C), (t_kemudian + 0.8, orb(-1.35, 9.0, 4.8), C), (t_dia2, orb(-1.1, 8.6, 4.2), C),
     (t_hadis, orb(-0.75, 9.2, 4.4), C), (T5 - 0.2, orb(-0.6, 9.8, 4.8), C),
     (t_mungkin, (SX + 10.0, SY - 12.0, 7.5), (SX - 1.5, SY, 0.6)), (t_follow, (SX + 13.0, SY - 15.0, 10.5), (SX - 2.5, SY, 0.6)), (S.END, (SX + 14.5, SY - 17.5, 12.0), (SX - 3.0, SY, 0.6))]
def cam(t): return camera(K, t, lift=0)
SOMBRE = pmix("dusk", "war", 0.35)
def env(t):
    if t < t_carilah: return PAL["dusk"]
    if t < t_dia2 - 0.6: return pmix("dusk", SOMBRE, (t - t_carilah) / 2.0)
    if t < T5: return pmix(SOMBRE, "dawn", (t - t_dia2 + 0.6) / 1.6)   # cahaya hangat ketika "Dia daripadaku"; sabda hanya teks
    return pmix("dawn", "day", (t - T5) / 3.0)
run(dict(S=S, tag="jlb", out=os.environ.get("OUT", "julaibib.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Siapa yang ", INK), ("hilang?", GOLDT)], 330)],
    labels=[("Julaibib", None, (EC[0], 0, EC[2] - 0.1), t_julaibib - 0.1, t_carilah + 0.2, GRN),
            ("Tujuh bendera musuh", "ilustrasi", (SX + 1.6, SY - 1.6, 0.1), t_tujuh, t_dia1 - 0.3, REDT)],
    caps=[(T2 + 0.2, t_lagi - 0.2, [("Mereka menyebut ", INK), ("beberapa nama", GOLDT)]), (t_lagi - 0.1, t_akhirnya - 0.2, [("Ditanya ", INK), ("lagi", GOLDT)]),
          (t_akhirnya - 0.1, t_tetapi - 0.2, [("Akhirnya menjawab: ", INK), ("tidak", REDT)]), (t_tetapi - 0.1, T3 - 0.3, [("Seorang ", INK), ("tidak disebut", GOLDT)]),
          (t_aku - 0.3, t_carilah - 0.2, [("“Aku kehilangan ", INK), ("Julaibib”", GRN)]), (t_carilah - 0.1, t_menemui - 0.2, [("“Carilah ", INK), ("dia”", GOLDT)]),
          (t_sisi - 0.2, T4 - 0.2, [("Di sisi ", INK), ("tujuh orang musuh", REDT)]),
          (t_dia1 - 0.1, t_kemudian - 0.2, [("Dia membunuh ", INK), ("tujuh orang", REDT)]), (t_kemudian - 0.1, t_dia2 - 0.3, [("Kemudian mereka ", INK), ("membunuhnya", REDT)]),
          (t_dia2 - 0.1, t_dan2 - 0.2, [("“Dia ", INK), ("daripadaku”", GRN)]), (t_dan2 - 0.1, t_hadis - 0.2, [("“Dan aku ", INK), ("daripadanya”", GRN)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Muslim", GOLDT)]),
          (t_orang - 0.1, t_mungkin - 0.2, [("Tidak disebut ", INK), ("manusia", REDT)]), (t_mungkin - 0.1, t_siapa - 0.2, [("Mungkin ", INK), ("mulia di sisi Allah", GOLDT)]),
          (t_siapa, t_follow - 0.2, [("Siapa anda mahu ", INK), ("hargai?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Yang tidak disebut mungkin sangat mulia",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_julaibib, 0.5], [t_menemui + 0.6, 0.5]], "ticks": [t_menyebut + 0.0, t_menyebut + 0.32, t_menyebut + 0.64, t_menyebut + 0.96, t_menyebut + 1.28, t_tujuh],
            "riser_end": t_julaibib, "shimmer": t_dia2, "water": False, "pop": [t_follow, t_travel]}))
