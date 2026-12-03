# Sirah: peletakan Hajarul Aswad (sebelum kenabian). TANPA manusia: kabilah hanya blok berbendera; Nabi TIDAK digambarkan dalam apa-apa bentuk
# (tiada susuk, tiada cahaya): keputusan Baginda hanya kapsyen, dan batu bergerak sendiri. Punca Kaabah rosak TIDAK ditunjuk (sumber bercanggah).
# Orientasi: +y utara, +x timur. Hajarul Aswad di sudut TIMUR Kaabah (+x, -y). Tawaf LAWAN ARAH JAM (sudut bertambah dengan masa).
from ezlib import *
random.seed(73)
SC = [["Satu batu hampir memecahbelahkan Quraisy."],
      ["Sebelum kenabian, ketika Nabi Muhammad", "berusia sekitar tiga puluh lima tahun,", "Kaabah telah rosak,", "lalu Quraisy membinanya semula."],
      ["Apabila tiba masa meletakkan Hajarul Aswad,", "setiap kabilah mahu kemuliaan itu,", "lalu berselisih."],
      ["Akhirnya mereka bersetuju menerima keputusan", "orang pertama yang tiba.", "Orang itu ialah Muhammad,", "yang mereka kenali sebagai jujur."],
      ["Baginda meminta sehelai kain,", "meletakkan batu itu di atasnya,", "dan meminta setiap kabilah memegang tepinya.", "Mereka mengangkatnya bersama-sama,", "lalu Baginda sendiri meletakkannya di tempatnya."],
      ["Hari ini, tawaf anda bermula", "di sudut Hajarul Aswad itu.", "Pengajarannya: pemimpin yang adil", "memberi semua pihak bahagian dalam kebaikan.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-peletakan-hajarul-aswad.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_rosak = S.t("rosak", 1); t_bina = S.t("membinanya", 1); t_setiap = S.t("setiap", 2); t_selisih = S.t("berselisih", 2)
t_akhir = S.t("Akhirnya", 3); t_pertama = S.t("pertama", 3); t_orang = S.t("Orang", 3); t_jujur = S.t("jujur", 3)
t_kain = S.t("kain", 4); t_letak = S.t("meletakkan", 4); t_pegang = S.t("setiap", 4); t_angkat = S.t("mengangkatnya", 4); t_lalu = S.t("lalu", 4); t_letak2 = S.t("meletakkannya", 4); t_tempat = S.t("tempatnya", 4)
t_hari = S.t("Hari", 5); t_sudut = S.t("sudut", 5); t_peng = S.t("Pengajarannya", 5); t_memberi = S.t("memberi", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
KS, KH = 2.4, 2.8; HX = KS / 2                      # Kaabah (ilustrasi)
CORNER = (HX + 0.06, -HX - 0.06, 1.05)             # tempat Hajarul Aswad: sudut timur
P0 = (4.4, -4.4)                                   # batu di dataran (babak 1 hingga 4)
CL0 = (3.3, -5.6); CL1 = (HX + 1.05, -HX - 1.05)   # kain: tempat dibentang, dan di hadapan sudut
PEAKS = [(28 * math.cos(a) * random.uniform(0.9, 1.3), 28 * math.sin(a) * random.uniform(0.9, 1.3), random.uniform(5, 9), random.uniform(6, 9)) for a in [0.4 + 6.283 * k / 9 for k in range(9)]]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, max(0.0, (math.hypot(x, y) - 9.0) / 8.0))
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
OLD, OLDT, NEW, NEWT = (150, 124, 100), (172, 146, 118), (176, 150, 122), (200, 176, 146)
ROWS = 7; BH = KH / ROWS; BLOCKS = []   # (x, y, baris, sx, sy, masa muncul, masa hilang, lama?)
def mk_blocks():
    n = 4; ln = KS / n; side = [(-HX, -HX, 1, 0), (HX, -HX, 0, 1), (HX, HX, -1, 0), (-HX, HX, 0, -1)]; new = []
    for r in range(ROWS):
        for ax, ay, dx, dy in side:
            for i in range(n):
                x, y = ax + dx * ln * (i + 0.5), ay + dy * ln * (i + 0.5); sx, sy = (ln - 0.03, 0.34) if dx else (0.34, ln - 0.03)
                if r < 2: BLOCKS.append((x, y, r, sx, sy, -9, 1e9, True))
                elif r < 4 and random.random() < 0.55: BLOCKS.append((x, y, r, sx, sy, -9, t_rosak + random.uniform(0.0, 0.5), True)); new.append((x, y, r, sx, sy))   # dinding lama yang rosak: gugur
                else: new.append((x, y, r, sx, sy))
    new.sort(key=lambda b: (b[2], math.atan2(b[1], b[0]))); t0, t1 = t_bina - 0.1, T3 - 0.3
    for k, (x, y, r, sx, sy) in enumerate(new): BLOCKS.append((x, y, r, sx, sy, lerp(t0, t1, k / len(new)), 1e9, False))
mk_blocks()
FLAGS = [(176, 52, 46), (40, 110, 170), (214, 150, 40), (120, 70, 150)]; BODY = [(92, 62, 58), (58, 72, 96), (104, 84, 56), (80, 62, 96)]
GDIR = [(1, 0.15), (-0.2, -1), (0.75, -0.75), (0.2, 1)]; GDIR = [(a / math.hypot(a, b), b / math.hypot(a, b)) for a, b in GDIR]   # arah datang setiap kabilah (relatif kepada batu)
GOFF = [[(random.uniform(-0.9, 0.9), random.uniform(-0.9, 0.9), random.uniform(0, 6)) for _ in range(5)] for _ in range(4)]
TAWAF = [(random.uniform(3.2, 6.4), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(150)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, 0, 0, 19.0, 150, hole=10.5)
    return sc
def stone(d, x, y, z, s=1.0, frame=False):
    d.box(x, y, z, 0.42 * s, 0.42 * s, 0.34 * s, (30, 26, 28), top=(52, 46, 48), rot=0.6)
    if frame: d.box(x, y, z - 0.02, 0.5 * s, 0.5 * s, 0.1 * s, (196, 198, 204), rot=0.6)   # bingkai perak (ilustrasi)
def dynamic(t):
    d = Scene(); glows = []; modern = t >= t_hari
    if not modern:
        for x, y, r, sx, sy, ta, tb, old in BLOCKS:
            if t < ta: continue
            k = ease((t - ta) / 0.25); fall = ease((t - tb) / 0.5) if t > tb else 0.0
            if fall >= 0.98: continue
            d.box(x * (1 + 0.5 * fall), y * (1 + 0.5 * fall), r * BH * (1 - fall) + (1 - k) * 0.6, sx, sy, (BH - 0.02) * (1 - 0.6 * fall), OLD if old else NEW, top=OLDT if old else NEWT)
    else:
        d.quad((-7.2, -7.2, 0.03), (7.2, -7.2, 0.03), (7.2, 7.2, 0.03), (-7.2, 7.2, 0.03), (238, 232, 218), layer=1, ds=True)
        d.box(0, 0, 0, KS + 0.04, KS + 0.04, KH + 0.1, (26, 24, 26), top=(40, 38, 40)); d.box(0, 0, KH * 0.68, KS + 0.1, KS + 0.1, 0.24, (212, 170, 70))
        for i in range(13):   # Hijr Ismail di sisi utara
            a_ = math.pi * i / 12.0; d.box(1.5 * math.cos(a_), HX + 1.5 * math.sin(a_), 0, 0.42, 0.16, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
        for r, ph, sp in TAWAF:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
            ang = ph + t * 0.42 * sp; d.box(r * math.cos(ang), r * math.sin(ang), 0.05, 0.22, 0.22, 0.32, (248, 246, 240), rot=ang)
        g = ease((t - t_sudut + 0.3) / 0.5)   # garisan mula tawaf dari sudut Hajarul Aswad
        if g > 0.03:
            L = 5.6 * g; nx, ny = 0.7071, -0.7071; w = 0.07
            d.quad((HX + ny * w, -HX - nx * w, 0.06), (HX - ny * w, -HX + nx * w, 0.06), (HX + nx * L - ny * w, -HX + ny * L + nx * w, 0.06), (HX + nx * L + ny * w, -HX + ny * L - nx * w, 0.06), (60, 200, 120), layer=1, ds=True, emit=True)
        stone(d, CORNER[0], CORNER[1], CORNER[2], 0.8, True); glows.append((CORNER[0], CORNER[1], CORNER[2] + 0.2, 0.9 + 0.15 * math.sin(t * 3)))
        return d, glows
    # kabilah: blok berbendera sahaja
    app = ease((t - (T3 - 0.4)) / 0.6); near = smooth((t - t_setiap) / 1.4); back_ = smooth((t - t_akhir) / 1.2); gone = 1 - smooth((t - (t_pegang - 0.5)) / 0.7)
    R = lerp(lerp(8.0, 2.6, near), 6.2, back_); hop = t_setiap < t < t_akhir + 0.3
    if app > 0.03 and gone > 0.03:
        for gi in range(4):
            cx, cy = P0[0] + GDIR[gi][0] * R, P0[1] + GDIR[gi][1] * R
            for ox, oy, ph in GOFF[gi]:
                jx = 0.12 * math.sin(t * 13 + ph) if hop and t > t_selisih - 0.4 else 0.0
                unit(d, hgt, cx + ox + jx, cy + oy, t, ph, BODY[gi], FLAGS[gi], s=app * gone, hop=hop)
    # kain dan batu
    kc = ease((t - t_kain + 0.1) / 0.5); lift = smooth((t - t_angkat) / 0.6); mv = smooth((t - t_angkat - 0.4) / max(0.3, t_lalu - t_angkat - 0.5))
    cx, cy = lerp(CL0[0], CL1[0], mv), lerp(CL0[1], CL1[1], mv); cz = 0.05 + 0.75 * lift
    if kc > 0.03:
        h = 1.0 * kc; sag = 0.16 * lift
        P = [(cx - h, cy - h, cz), (cx + h, cy - h, cz), (cx + h, cy + h, cz), (cx - h, cy + h, cz)]; M = (cx, cy, cz - sag)
        for i in range(4): d.tri(P[i], P[(i + 1) % 4], M, (240, 230, 206) if i % 2 else (226, 214, 188), ds=True)
        hold = ease((t - t_pegang) / 0.7)   # satu wakil setiap kabilah di setiap penjuru kain
        if hold > 0.03:
            for gi, (sx_, sy_) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)]):
                ux, uy = cx + sx_ * (h + 0.32), cy + sy_ * (h + 0.32); sx0, sy0 = P0[0] + GDIR[gi][0] * 6.2, P0[1] + GDIR[gi][1] * 6.2
                unit(d, hgt, lerp(sx0, ux, hold), lerp(sy0, uy, hold), t, gi * 1.7, BODY[gi], FLAGS[gi], s=1.0, hop=hold < 0.95 or (0.05 < mv < 0.95))
    u1 = smooth((t - t_letak) / 0.8); u2 = smooth((t - t_letak2) / max(0.6, t_tempat - t_letak2))
    if t < t_letak: sx_, sy_, sz_ = P0[0], P0[1], 0.02
    elif u2 <= 0: sx_, sy_, sz_ = lerp(P0[0], cx, u1), lerp(P0[1], cy, u1), lerp(0.02, cz - 0.1 * lift + 0.04, u1) + 0.8 * math.sin(math.pi * u1)
    else: sx_, sy_, sz_ = lerp(cx, CORNER[0], u2), lerp(cy, CORNER[1], u2), lerp(cz, CORNER[2], u2) + 0.5 * math.sin(math.pi * u2)
    stone(d, sx_, sy_, sz_, lerp(1.0, 0.8, u2)); glows.append((sx_, sy_, sz_ + 0.3, (1.5 if t < T2 else 0.8) + 0.2 * math.sin(t * 4) + (1.2 * math.exp(-(t - t_tempat) * 2.5) if t >= t_tempat else 0)))
    return d, glows
K = [(0.0, (P0[0] + 5.5, P0[1] - 7.0, 4.2), (P0[0], P0[1], 0.3)), (T2 - 0.2, (P0[0] + 4.2, P0[1] - 5.6, 3.4), (P0[0], P0[1], 0.3)),
     (T2 + 1.2, (11, -15, 9), (0, 0, 1.2)), (t_rosak, (9.5, -13, 7.5), (0, 0, 1.2)), (T3 - 0.3, (8, -12.5, 6.5), (0, 0, 1.6)),
     (T3 + 1.2, (15, -19, 13), (2.5, -2.5, 0.5)), (t_selisih, (11, -15, 9), (P0[0], P0[1], 0.4)), (T4 - 0.2, (10, -14, 8), (P0[0], P0[1], 0.4)),
     (T4 + 1.4, (16, -20, 14), (2.5, -2.5, 0.5)), (t_orang, (4, -24, 12), (2.5, -2.5, 0.5)), (T5 - 0.2, (0, -23, 11), (2.5, -3.0, 0.5)),
     (T5 + 1.0, (CL0[0] + 6.5, CL0[1] - 8.5, 7.0), (CL0[0], CL0[1], 0.3)), (t_angkat - 0.2, (CL0[0] + 5.6, CL0[1] - 7.6, 6.0), (CL0[0], CL0[1], 0.4)),
     (t_lalu, (CL1[0] + 6.2, CL1[1] - 7.8, 5.6), (CL1[0] - 0.4, CL1[1] + 0.4, 0.9)), (t_tempat + 0.3, (CORNER[0] + 5.0, CORNER[1] - 6.0, 3.6), (CORNER[0] - 0.3, CORNER[1] + 0.3, 1.1)),
     (T6 - 0.1, (CORNER[0] + 4.6, CORNER[1] - 5.6, 3.4), (CORNER[0] - 0.3, CORNER[1] + 0.3, 1.1)), (T6 + 1.6, (15, -19, 13.5), (0, 0, 1.2)),
     (t_peng, (18, -16, 13), (0, 0, 1.2)), (t_follow, (21, -12, 14), (0, 0, 1.2)), (S.END, (22, -9, 15), (0, 0, 1.2))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T3: return pmix("dusk", "day", (t - T2) / 2.0)
    if t < T4: return pmix("day", "war", (t - t_setiap) / 1.5)
    if t < T5: return pmix("war", "dawn", (t - T4) / 1.5)
    if t < T6: return pmix("dawn", "day", (t - T5) / 2.0)
    return pmix("day", "dusk", (t - T6 - 3.0) / 3.0)
def stone_anc(t): return (P0[0], P0[1], 0.6)
run(dict(S=S, tag="ha", out=os.environ.get("OUT", "hajarulaswad.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Satu batu, ", GOLDT), ("satu perselisihan", INK)], 330)],
    labels=[("Hajarul Aswad", None, (P0[0], P0[1], 0.6), 0.5, T2 - 0.3, GOLDT), ("Kaabah", "sebelum kenabian", (0, 0, KH + 0.3), T2 + 0.8, t_rosak - 0.1, INK),
            ("Dibina semula", None, (0, 0, KH + 0.3), t_bina + 0.2, T3 - 0.3, INK), ("Hajarul Aswad", None, (P0[0], P0[1], 0.6), T3 + 0.5, t_setiap - 0.1, GOLDT),
            ("Sehelai kain", None, (CL0[0], CL0[1], 0.3), t_kain + 0.2, t_letak - 0.1, INK), ("Sudut Hajarul Aswad", None, CORNER, t_tempat + 0.2, T6 - 0.3, GOLDT),
            ("Sudut Hajarul Aswad", "mula tawaf", CORNER, t_sudut, t_peng - 0.3, GOLDT)],
    caps=[(t_setiap - 0.1, t_selisih - 0.2, [("Setiap kabilah ", INK), ("mahu kemuliaan itu", REDT)]), (t_selisih - 0.1, T4 - 0.2, [("Mereka ", INK), ("berselisih", REDT)]),
          (t_pertama - 0.4, t_orang - 0.2, [("Keputusan ", INK), ("orang pertama yang tiba", GOLDT)]), (t_jujur - 0.9, T5 - 0.2, [("Dikenali sebagai ", INK), ("jujur", GRN)]),
          (t_pegang - 0.1, t_angkat - 0.2, [("Setiap kabilah ", INK), ("memegang tepinya", GOLDT)]), (t_angkat - 0.1, t_lalu - 0.2, [("Diangkat ", INK), ("bersama-sama", GRN)]),
          (T6 + 0.3, t_peng - 0.3, [("Tawaf bermula ", INK), ("di sudut ini", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Semua pihak ", INK), ("mendapat bahagian", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Pemimpin yang adil: semua pihak dapat bahagian", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_rosak, 0.5], [t_selisih, 0.6], [t_tempat, 0.4]], "ticks": [t_bina, t_bina + 0.6, t_bina + 1.2, t_kain, t_pegang], "riser_end": t_tempat, "shimmer": t_tempat + 0.1, "pop": [t_follow, t_untuk]}))
