# Pilot 2 (siri "Tempat yang ramai tak tahu"): kenapa pintu Kaabah tinggi dari lantai. HR Bukhari 1584, Muslim 1333 (soalan Aisyah RA).
# TANPA manusia: Rasulullah SAW dan Aisyah RA TIDAK digambarkan dalam apa-apa bentuk; nama hanya teks. Bahagian dalam Kaabah TIDAK ditunjukkan.
# Tiada angka ketinggian (sumber bercanggah, semakan Zaid 1 Jan 2027). Tangga beroda ialah ilustrasi.
# Orientasi (sama seperti kunci.py): +y utara, +x timur. Hajarul Aswad di sudut (+x, -y); PINTU pada dinding +x berhampiran sudut itu; Hijr Ismail di sisi +y.
# Tawaf (blok putih) LAWAN ARAH JAM: sudut BERTAMBAH dengan masa.
from ezlib import *
random.seed(83)
SC = [["Kenapa pintu Kaabah begitu tinggi dari lantai?", "Aisyah pernah bertanya soalan yang sama", "kepada Rasulullah."],
      ["Pintu itu tinggi dari lantai tawaf.", "Tanpa tangga,", "tiada siapa boleh masuk."],
      ["Jawapan Baginda:", "kaummu berbuat begitu", "supaya mereka boleh memasukkan sesiapa yang mereka mahu,", "dan menghalang sesiapa yang mereka mahu.", "Hadis riwayat Bukhari dan Muslim."],
      ["Ketika tawaf nanti,", "pandang pintu itu.", "Pengajarannya: bertanyalah,", "seperti Aisyah bertanya.", "Anda pernah perasan tingginya?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "pilot-kenapa-pintu-kaabah-tinggi.json")); T1, T2, T3, T4 = S.TS
t_aisyah = S.t("Aisyah"); t_lantai = S.t("lantai", 1); t_tanpa = S.t("Tanpa", 1); t_tiada = S.t("tiada", 1)
t_jawapan = S.t("Jawapan", 2); t_kaummu = S.t("kaummu", 2); t_masuk = S.t("memasukkan", 2); t_halang = S.t("menghalang", 2); t_hadis = S.t("Hadis", 2)
t_pandang = S.t("pandang", 3); t_peng = S.t("Pengajarannya", 3); t_anda = S.t("Anda", 3); t_follow = S.t("Follow", 3); t_travel = S.t("Travel", 3)
KS, KH = 2.4, 2.8; HX = KS / 2
DY = -0.5; DZ, DH, DW = 0.5, 0.72, 0.6
DOOR = (HX + 0.05, DY, DZ + DH / 2); FLOOR = (HX + 0.5, DY, 0.04)
PEAKS = [(28 * math.cos(a) * random.uniform(0.9, 1.3), 28 * math.sin(a) * random.uniform(0.9, 1.3), random.uniform(5, 9), random.uniform(6, 9)) for a in [0.4 + 6.283 * k / 9 for k in range(9)]]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, max(0.0, (math.hypot(x, y) - 9.0) / 8.0))
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
TAWAF = [(random.uniform(3.3, 6.6), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(170)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, 0, 0, 19.0, 150, hole=10.5)
    sc.quad((-7.6, -7.6, 0.03), (7.6, -7.6, 0.03), (7.6, 7.6, 0.03), (-7.6, 7.6, 0.03), (238, 232, 218), layer=1, ds=True)
    sc.box(0, 0, 0, KS, KS, KH, (26, 24, 26), top=(40, 38, 40)); sc.box(0, 0, KH * 0.68, KS + 0.06, KS + 0.06, 0.24, (212, 170, 70))
    sc.box(HX + 0.02, DY, DZ - 0.06, 0.06, DW + 0.16, 0.06, (150, 124, 100))   # ambang pintu
    sc.box(HX + 0.05, -HX - 0.05, 0.98, 0.26, 0.26, 0.24, (196, 198, 204), rot=0.785); sc.box(HX + 0.07, -HX - 0.07, 1.03, 0.15, 0.15, 0.14, (30, 26, 28), rot=0.785)   # sudut Hajarul Aswad
    for i in range(13):   # Hijr Ismail di sisi utara
        a_ = math.pi * i / 12.0; sc.box(1.5 * math.cos(a_), HX + 1.5 * math.sin(a_), 0, 0.42, 0.16, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
    return sc
def door(d, t):
    if t < t_masuk: a = 0.0
    elif t < t_halang: a = 1.75 * smooth((t - t_masuk) / 0.7)
    else: a = 1.75 * (1 - smooth((t - t_halang) / 0.7))
    if a > 0.02: d.quad((HX + 0.012, DY - DW / 2, DZ), (HX + 0.012, DY + DW / 2, DZ), (HX + 0.012, DY + DW / 2, DZ + DH), (HX + 0.012, DY - DW / 2, DZ + DH), (8, 7, 8), emit=True, ds=True)   # bahagian dalam tidak ditunjukkan
    hx, hy = HX + 0.04, DY + DW / 2; cx, cy = hx + DW / 2 * math.sin(a), hy - DW / 2 * math.cos(a)
    d.box(cx, cy, DZ, 0.05, DW, DH, (226, 180, 72), rot=a, emit=True)
NST = 6; SW = 0.15
def stairs(d, off):   # tangga beroda (ilustrasi): anak tangga naik ke arah dinding
    for i in range(NST):
        h = (DZ - 0.04) * (NST - i) / NST; x = HX + 0.12 + SW * (i + 0.5) + off
        d.box(x, DY, 0.04, SW - 0.01, DW + 0.1, h, (150, 108, 66), top=(196, 156, 104))
    for sy in (-1, 1): d.box(HX + 0.12 + SW * NST / 2 + off, DY + sy * (DW / 2 + 0.08), 0.04, SW * NST, 0.03, DZ * 0.45, (120, 86, 52))
def soff(t):
    if t < t_tanpa - 0.2: return None
    if t < t_halang + 0.3: return 6.5 * (1 - smooth((t - t_tanpa + 0.2) / max(1.2, T3 - t_tanpa)))
    u = smooth((t - t_halang - 0.3) / 1.6); return 6.5 * u if u < 0.99 else None
def dynamic(t):
    d = Scene(); glows = []; door(d, t)
    for r, ph, sp in TAWAF:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
        ang = ph + t * 0.42 * sp; x, y = r * math.cos(ang), r * math.sin(ang)
        k = max(smooth(max(1.5 - x, y - 1.5, -7.0 - y) / 0.8), smooth((t - T4) / 1.2))   # ruang di hadapan pintu dikosongkan ketika syot dekat (ilustrasi), supaya kamera tidak terlindung
        if k > 0.04: d.box(x, y, 0.05, 0.22 * k, 0.22 * k, 0.32 * k, (248, 246, 240), rot=ang)
    g = ease((t - t_lantai + 0.4) / 0.6) * (1 - smooth((t - t_tanpa + 0.3) / 0.5))   # garis dari lantai ke ambang pintu, TANPA angka
    if g > 0.03: d.box(HX + 0.09, DY - DW / 2 - 0.14, 0.04, 0.04, 0.04, (DZ - 0.04) * g, (255, 206, 96), emit=True)
    o = soff(t)
    if o is not None: stairs(d, o)
    glows.append((DOOR[0] + 0.1, DOOR[1], DOOR[2], 0.55 + 0.1 * math.sin(t * 3)))
    return d, glows
DT = (HX, DY, DZ + 0.3)
K = [(-1.2, (HX + 2.6, DY - 1.5, 0.12), (HX, DY, 0.25)), (t_aisyah + 0.4, (HX + 3.6, DY - 2.5, 1.25), DT), (T2 - 0.2, (HX + 4.6, DY - 3.6, 1.7), DT),
     (t_lantai, (HX + 3.4, DY - 2.2, 0.5), (HX, DY, 0.35)), (t_tanpa, (HX + 5.4, DY - 3.0, 1.6), (HX + 1.0, DY, 0.5)), (T3 - 0.2, (HX + 4.4, DY - 3.6, 1.9), (HX + 0.4, DY, 0.6)),
     (t_kaummu, (HX + 4.0, DY - 2.6, 1.5), DT), (t_masuk + 0.8, (HX + 3.4, DY - 1.8, 1.3), DT), (t_halang + 0.8, (HX + 4.2, DY - 2.8, 1.7), DT), (T4 - 0.2, (HX + 5.2, DY - 3.8, 2.2), DT),
     (T4 + 1.6, (13, -15, 10.5), (0, 0, 1.0)), (t_pandang + 1.0, (HX + 6.2, DY - 4.6, 2.8), (HX, DY, 0.9)), (t_anda, (HX + 6.8, DY - 5.4, 3.2), (HX, DY, 0.9)),
     (t_follow, (15, -16, 12), (0, 0, 1.0)), (S.END, (17, -13, 13), (0, 0, 1.0))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T4: return pmix("day", "dusk", (t - t_halang) / 2.0)
    return pmix("dusk", "day", (t - T4) / 1.5)
run(dict(S=S, tag="pkt", out=os.environ.get("OUT", "pintukaabah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Kenapa pintu ini ", INK), ("tinggi?", GOLDT)], 330)],
    labels=[("Pintu Kaabah", None, DOOR, t_aisyah, T2 - 0.4, GOLDT), ("Lantai tawaf", None, FLOOR, t_lantai - 0.2, t_tanpa - 0.3, INK),
            ("Tangga", "ilustrasi", lambda t: (HX + 0.6 + (soff(t) or 0), DY, DZ + 0.3), t_tanpa + 0.5, T3 - 0.3, INK),
            ("Pintu Kaabah", None, DOOR, t_pandang, t_peng - 0.3, GOLDT)],
    caps=[(T2 + 0.2, t_tanpa - 0.2, [("Tinggi ", GOLDT), ("dari lantai tawaf", INK)]), (t_tanpa - 0.1, T3 - 0.2, [("Tanpa tangga, ", INK), ("tiada siapa masuk", REDT)]),
          (T3 + 0.1, t_kaummu - 0.1, [("Jawapan ", INK), ("Baginda", GOLDT)]), (t_masuk - 0.2, t_halang - 0.2, [("Memasukkan ", GRN), ("sesiapa yang mereka mahu", INK)]),
          (t_halang - 0.1, t_hadis - 0.2, [("Menghalang ", REDT), ("sesiapa yang mereka mahu", INK)]), (t_hadis - 0.1, T4 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (T4 + 0.3, t_peng - 0.3, [("Ketika tawaf, ", INK), ("pandang pintu itu", GOLDT)]), (t_peng + 0.2, t_anda - 0.2, [("Bertanyalah, ", GRN), ("seperti Aisyah bertanya", INK)]),
          (t_anda, t_follow - 0.2, [("Anda pernah ", INK), ("perasan?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Bertanyalah, seperti Aisyah bertanya",
    events={"whoosh": [T2, T3, T4], "boom": [[0.05, 0.35], [T3 - 0.2, 0.4], [t_halang + 0.6, 0.5]], "ticks": [t_lantai, t_tanpa, t_masuk], "riser_end": T3, "shimmer": t_masuk, "water": False, "pop": [t_follow, t_travel]}))
