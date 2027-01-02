# Sirah: Ummu Sulaim dan soalan barang pinjaman (HR Muslim; skrip lulus Zaid 2 Jan 2027).
# TANPA manusia: Rasulullah SAW, Ummu Sulaim, Abu Talhah, anak dan keluarga TIDAK digambarkan dalam apa-apa bentuk
# (tiada susuk, bayang atau cahaya penanda). Hanya objek: rumah bata tanah keratan terbuka, pelita, tikar kecil KOSONG dengan kain
# nipis rata di atasnya (tiada apa-apa di bawah kain), dulang hidangan bertutup, pintu kayu, kotak kayu "Pinjaman" (perumpamaan), anak pokok kurma.
# Orientasi: +y utara, +x timur. Masjid awal (ilustrasi) di asalan; rumah di barat laut masjid; kamera dari barat laut rumah.
# Nada: sangat tenang. Tiada kilat merah, tiada gegaran kuat. Soalan hukum (menangguhkan berita) TIDAK disentuh dalam pil.
from madlib import *
random.seed(2144)
SC = [["Anaknya meninggal dunia", "ketika suaminya tiada di rumah."],
      ["Dia berpesan kepada keluarganya:", "jangan beritahu Abu Talhah,", "biar aku sendiri.", "Dialah Ummu Sulaim."],
      ["Apabila suaminya pulang,", "dia menghidangkan makan malam dahulu.", "Kemudian dia bertanya:", "jika satu kaum meminjamkan sesuatu,", "lalu memintanya semula,", "bolehkah ia ditahan?", "Jawab Abu Talhah: tidak."],
      ["Katanya:", "maka harapkanlah pahala atas anakmu.", "Rasulullah mendoakan keberkatan untuk mereka,", "dan mereka dikurniakan seorang anak, Abdullah.", "Hadis riwayat Muslim."],
      ["Pengajarannya:", "apa yang kita sayang", "ialah pinjaman daripada Allah.", "Siapa yang mengajar anda erti sabar?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-ummu-sulaim-pinjaman.json")); T1, T2, T3, T4, T5 = S.TS
t_ketika = S.t("ketika")
t_jangan = S.t("jangan", 1); t_biar = S.t("biar", 1); t_dialah = S.t("Dialah", 1)
t_pulang = S.t("pulang", 2); t_hidang = S.t("menghidangkan", 2); t_kemudian = S.t("Kemudian", 2); t_jika = S.t("jika", 2); t_pinjam = S.t("meminjamkan", 2); t_lalu = S.t("lalu", 2)
t_minta = S.t("memintanya", 2); t_boleh = S.t("bolehkah", 2); t_jawab = S.t("Jawab", 2); t_tidak = S.t("tidak", 2)
t_maka = S.t("maka", 3); t_anakmu = S.t("anakmu", 3); t_rasul = S.t("Rasulullah", 3); t_dan = S.t("dan", 3); t_kurnia = S.t("dikurniakan", 3); t_abd = S.t("Abdullah", 3); t_hadis = S.t("Hadis", 3)
t_peng = S.t("Pengajarannya", 4); t_apa = S.t("apa", 4); t_ialah = S.t("ialah", 4); t_siapa = S.t("Siapa", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
hgt, col = mk_terrain()
HX0, HY0 = -5.6, 7.0                 # pusat rumah (keratan terbuka: dinding selatan dan timur sahaja, ilustrasi)
RX, RY, WH, WT = 1.5, 1.3, 0.9, 0.18  # separuh lebar, separuh dalam, tinggi dinding, tebal
def P(dx, dy): return (HX0 + dx, HY0 + dy)
MAT = P(-0.9, -0.72)                 # tikar kecil di sudut barat daya
LP = P(-0.22, -1.0)                  # pelita
FD = P(0.5, -0.45)                   # hidangan
DOORY = (0.05, 0.85)                 # bukaan pintu pada dinding timur
BOX_IN, BOX_OUT = P(0.3, 0.45), P(4.6, 0.45)
SAP = P(-0.75, -2.0)                # anak pokok kurma (babak 4)
WOOD, WOODD, CLOTH, GOLD = (150, 104, 62), (112, 76, 46), (236, 230, 214), (255, 214, 120)
GARDEN = [P(1.3, -3.0), P(-2.3, -3.1), P(2.6, -1.9), P(3.1, -3.4), P(-3.3, -2.3), P(1.5, -4.2), P(-0.4, -4.6), P(3.4, 2.2), P(4.6, -1.0), P(-2.9, -4.4), P(5.4, 2.8), P(-4.6, -0.9)]
def build():
    sc = base_scene(hgt, col, palms=55, houses=95, hole=8.0, clear=[(HX0, HY0, 3.9), (HX0 + 3.4, HY0 + 0.45, 2.2), (HX0 - 2.6, HY0 + 4.0, 3.4), (HX0 - 4.6, HY0 + 7.2, 3.4), (HX0 - 6.5, HY0 + 9.0, 3.0), (-3.0, 3.6, 1.6)])
    masjid(sc, 1.0)
    for gx, gy in GARDEN: palm(sc, hgt, gx, gy)                                   # kebun kurma di belakang rumah
    x0, y0 = HX0, HY0
    sc.quad((x0 - RX, y0 - RY, 0.02), (x0 + RX, y0 - RY, 0.02), (x0 + RX, y0 + RY, 0.02), (x0 - RX, y0 + RY, 0.02), (224, 200, 160), layer=1, ds=True)   # lantai
    sc.box(x0, y0 - RY, 0, 2 * RX + WT, WT, WH, MUD, top=MUDT)                    # dinding selatan
    sa = (-RY + DOORY[0]) / 2.0; la = DOORY[0] + RY; nb = (DOORY[1] + RY) / 2.0; lb = RY - DOORY[1]
    sc.box(x0 + RX, y0 + sa, 0, WT, la, WH, MUD, top=MUDT); sc.box(x0 + RX, y0 + nb, 0, WT, lb, WH, MUD, top=MUDT)   # dinding timur, pintu di tengah
    for dy in DOORY: sc.box(x0 + RX, y0 + dy, 0, WT + 0.06, 0.07, WH + 0.12, WOODD)  # jenang pintu
    sc.box(x0 + RX, y0 + sum(DOORY) / 2, WH + 0.06, WT + 0.06, DOORY[1] - DOORY[0] + 0.07, 0.07, WOODD)
    sc.box(MAT[0], MAT[1], 0.02, 0.56, 0.86, 0.035, (150, 132, 96), top=(176, 156, 112))   # tikar kecil (kosong)
    sc.box(MAT[0], MAT[1], 0.055, 0.5, 0.78, 0.018, (214, 208, 192), top=CLOTH)           # kain nipis rata, tiada apa-apa di bawahnya
    for sy in (-0.33, 0.33): sc.box(MAT[0], MAT[1] + sy, 0.074, 0.5, 0.05, 0.004, (60, 124, 92), top=(60, 124, 92))   # jalur hijau pada kain
    sc.box(LP[0], LP[1], 0, 0.16, 0.16, 0.36, (120, 90, 62)); sc.box(LP[0], LP[1], 0.36, 0.22, 0.22, 0.05, (150, 112, 72))   # tapak pelita
    sc.box(P(1.15, -1.0)[0], P(1.15, -1.0)[1], 0, 0.3, 0.3, 0.42, (156, 108, 72), top=(70, 150, 190))                     # tempayan air
    return sc
def round_(d, x, y, z, r, h, c, top, n=10):
    for k in range(n):
        a = 6.283 * k / n; d.box(x + r * 0.72 * math.cos(a), y + r * 0.72 * math.sin(a), z, 2 * math.pi * r / n, r * 0.56, h, c, top=top, rot=a + 1.571)
def tray(d, v):
    if v <= 0.03: return
    x, y = FD; d.box(x, y, 0.02, 0.95 * v, 0.7 * v, 0.022, (176, 58, 44), top=(190, 74, 58))       # alas hidangan
    round_(d, x - 0.08, y, 0.045, 0.24 * v, 0.035, (150, 112, 72), (176, 136, 90))                # dulang
    d.pyramid(x - 0.08, y, 0.08, 0.2 * v, 0.17 * v, (206, 168, 84), n=10); d.box(x - 0.08, y, 0.08 + 0.15 * v, 0.045, 0.045, 0.05 * v, (150, 112, 60))   # tudung saji
    round_(d, x + 0.3, y + 0.14, 0.045, 0.085 * v, 0.07 * v, (190, 150, 110), (70, 150, 190), n=6)  # cawan air
    d.pyramid(x + 0.28, y - 0.16, 0.045, 0.1 * v, 0.012, (226, 196, 130), n=8, ds=True)             # roti
def door(d, th):
    hx, hy = HX0 + RX + 0.05, HY0 + DOORY[0] + 0.04; L = DOORY[1] - DOORY[0] - 0.08; dx, dy = math.sin(th), math.cos(th)
    d.box(hx + dx * L / 2, hy + dy * L / 2, 0.02, 0.05, L, WH - 0.02, WOOD, rot=-th, top=WOODD)
    d.box(hx + dx * L * 0.82 - 0.04 * dy, hy + dy * L * 0.82 + 0.04 * dx, WH * 0.5, 0.05, 0.05, 0.1, WOODD, rot=-th)   # selak
def box_pos(t):
    u = smooth((t - t_pinjam + 0.15) / 1.1) * (1 - smooth((t - t_minta + 0.05) / 1.9))
    return (lerp(BOX_OUT[0], BOX_IN[0], u), BOX_IN[1], u)
def chest(d, x, y, s=1.0):
    d.box(x, y, 0.02, 0.46 * s, 0.4 * s, 0.26 * s, WOOD, top=(170, 122, 74)); d.box(x, y, 0.02 + 0.26 * s, 0.5 * s, 0.44 * s, 0.07 * s, WOODD, top=(132, 92, 56))
    d.box(x, y, 0.02 + 0.11 * s, 0.47 * s, 0.41 * s, 0.035 * s, (212, 170, 70)); d.box(x - 0.24 * s, y, 0.2 * s, 0.03, 0.08 * s, 0.08 * s, (212, 170, 70))
def sapling(d, g):
    if g <= 0.03: return
    x, y = SAP; hh = 1.0 * g; d.box(x, y, 0, 0.09, 0.09, hh, (104, 76, 54))
    for k in range(6):
        a = 6.283 * k / 6 + 0.3; Ln = 0.62 * g; w_ = 0.14 * g
        d.tri((x + w_ * math.cos(a + 1.57), y + w_ * math.sin(a + 1.57), hh), (x - w_ * math.cos(a + 1.57), y - w_ * math.sin(a + 1.57), hh), (x + Ln * math.cos(a), y + Ln * math.sin(a), hh + 0.12 * g), (70, 156, 84), ds=True)
    d.pyramid(x, y, 0.005, 0.42 * g, 0.001, (150, 118, 84), n=8, ds=True, layer=1)   # tanah yang baru digembur
def dynamic(t):
    d = Scene(); glows = []
    th = -2.3 * smooth((t - t_pulang + 0.35) / 0.9); door(d, th)                 # pintu terbuka ke dalam ketika "pulang"
    tray(d, back((t - t_hidang + 0.1) / 0.5) if t >= t_hidang - 0.1 else 0.0)
    bx, by, bu = box_pos(t)
    if bu > 0.003 and t < t_boleh + 0.6: chest(d, bx, by)
    if t_minta + 0.9 < t < T4 + 0.4:                                               # tempat kotak tadi: bingkai kosong di lantai
        a = smooth((t - t_minta - 0.9) / 0.5) * (1 - smooth((t - T4 + 0.2) / 0.5)); w = 0.03
        for (ox, oy, sx, sy) in ((0, 0.24, 0.56, w), (0, -0.24, 0.56, w), (0.28, 0, w, 0.5), (-0.28, 0, w, 0.5)):
            if a > 0.05: d.box(BOX_IN[0] + ox, BOX_IN[1] + oy, 0.025, sx * a, sy if sy == w else sy * a, 0.008, GOLD, emit=True)
    night = 1 - smooth((t - t_rasul - 1.2) / 2.2)
    if night > 0.04:
        fl = 0.17 + 0.02 * math.sin(t * 11); d.pyramid(LP[0], LP[1], 0.41, 0.07, fl * night, (255, 196, 90), n=6, emit=True)
        glows.append((LP[0], LP[1], 0.52, (1.25 + 0.1 * math.sin(t * 7)) * night))
    sapling(d, ease((t - t_kurnia + 0.1) / 1.6))
    return d, glows
HZ = (HX0 + 0.1, HY0 - 0.1, 0.3); MZ = (MAT[0] + 0.3, MAT[1] + 0.05, 0.15); DZ = (HX0 + RX - 0.3, HY0 + 0.45, 0.45); BZ = (BOX_IN[0] + 0.2, BOX_IN[1] - 0.25, 0.2); DM = (HX0 + 0.9, HY0 + 0.3, 0.3)
WZ = (HX0 + 0.5, HY0 - 0.9, 0.0); EZ = (HX0 + 0.2, HY0 + 0.1, 0.0)
def C(dx, dy, z): return (HX0 + dx, HY0 + dy, z)
K = [(-1.2, C(-3.6, 5.6, 3.3), MZ), (t_ketika, C(-2.3, 3.2, 1.9), MZ), (T2 - 0.2, C(-2.0, 2.6, 1.55), MZ),
     (t_jangan, C(-2.4, 2.9, 1.7), DZ), (t_biar, C(-2.1, 2.4, 1.45), DZ), (t_dialah + 0.3, C(-2.9, 3.9, 2.5), HZ), (T3 - 0.2, C(-3.3, 4.5, 2.9), HZ),
     (t_pulang + 0.3, C(-2.2, 2.7, 1.6), DZ), (t_hidang - 0.2, C(-2.1, 2.7, 1.6), DZ), (t_hidang + 1.0, C(-1.6, 2.5, 1.7), (FD[0] - 0.1, FD[1] + 0.1, 0.15)), (t_kemudian + 0.6, C(-1.9, 2.8, 1.8), (FD[0] - 0.2, FD[1] + 0.3, 0.15)),
     (t_pinjam - 0.2, C(-2.3, 3.0, 1.9), DZ), (t_pinjam + 1.2, C(-1.9, 2.9, 1.7), BZ), (t_minta, C(-1.8, 2.9, 1.7), BZ), (t_minta + 1.1, C(-2.3, 3.1, 1.9), DM), (t_boleh + 0.5, C(-2.1, 3.0, 1.9), BZ), (t_jawab, C(-1.7, 2.8, 1.8), BZ), (T4 - 0.2, C(-1.8, 3.0, 1.9), BZ),
     (t_maka + 0.4, C(-2.2, 2.7, 1.6), MZ), (t_rasul - 0.2, C(-1.9, 2.3, 1.45), MZ),
     (t_dan, C(-4.4, 7.4, 5.4), WZ), (t_abd, C(-5.0, 8.4, 6.2), WZ), (T5 - 0.2, C(-4.6, 9.0, 6.4), WZ),
     (t_ialah, C(-3.4, 5.4, 3.4), EZ), (t_follow, C(-4.2, 6.8, 5.0), EZ), (S.END, C(-5.0, 7.8, 5.8), EZ)]
def cam(t): return camera(K, t, lift=0)
NIGHT = pmix("night", "dusk", 0.5)
def env(t):
    if t < t_rasul: return NIGHT
    if t < T5: return pmix(NIGHT, "dawn", (t - t_rasul - 0.3) / 3.4)
    return pmix("dawn", "day", (t - T5) / 3.0)
run(dict(S=S, tag="ums", out=os.environ.get("OUT", "ummusulaim.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Soalan ", INK), ("seorang ibu", GOLDT)], 330)],
    labels=[("Tikar si kecil", None, (MAT[0], MAT[1], 0.1), 1.0, T2 - 0.4, INK),
            ("Pinjaman", None, lambda t: (box_pos(t)[0], box_pos(t)[1], 0.4), t_pinjam + 0.5, t_minta + 0.75, GOLDT)],
    caps=[(T2 + 0.2, t_jangan - 0.2, [("Pesan kepada ", INK), ("keluarganya", GOLDT)]), (t_jangan - 0.1, t_biar - 0.2, [("Jangan beritahu ", INK), ("Abu Talhah", GOLDT)]),
          (t_biar - 0.1, t_dialah - 0.2, [("\u201cBiar aku ", INK), ("sendiri\u201d", GOLDT)]), (t_dialah - 0.1, T3 - 0.2, [("Dialah ", INK), ("Ummu Sulaim", GOLDT)]),
          (T3 + 0.2, t_hidang - 0.3, [("Suaminya ", INK), ("pulang", GOLDT)]), (t_hidang - 0.1, t_kemudian - 0.2, [("Makan malam ", GOLDT), ("dahulu", INK)]),
          (t_kemudian, t_jika - 0.2, [("Kemudian dia ", INK), ("bertanya", GOLDT)]), (t_jika, t_lalu - 0.2, [("Satu kaum ", INK), ("meminjamkan sesuatu,", GOLDT)]),
          (t_lalu - 0.1, t_boleh - 0.2, [("lalu ", INK), ("memintanya semula,", GOLDT)]), (t_boleh - 0.1, t_jawab - 0.2, [("bolehkah ia ", INK), ("ditahan?", GOLDT)]),
          (t_jawab - 0.1, T4 - 0.2, [("Abu Talhah: ", INK), ("\u201cTidak\u201d", GRN)]),
          (t_maka - 0.2, t_rasul - 0.3, [("Harapkanlah ", INK), ("pahala", GRN)]), (t_rasul - 0.1, t_dan - 0.2, [("Doa ", INK), ("keberkatan", GRN)]),
          (t_kurnia - 0.1, t_hadis - 0.3, [("Seorang anak: ", INK), ("Abdullah", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Muslim", GOLDT)]),
          (t_apa - 0.1, t_siapa - 0.2, [("Pinjaman ", GOLDT), ("daripada Allah", GRN)]), (t_siapa, t_follow - 0.2, [("Siapa mengajar anda ", INK), ("sabar?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Apa yang kita sayang ialah pinjaman Allah",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.2], [t_tidak, 0.25]], "ticks": [t_pulang, t_hidang, t_pinjam, t_minta], "riser_end": t_tidak, "shimmer": t_rasul + 0.6, "water": False, "pop": [t_follow, t_travel]}))
