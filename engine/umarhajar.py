# Pilot 6 (siri "Sirah 3D"): Umar RA dan Hajarul Aswad. Lafaz HR Bukhari 1597 sahaja (semakan Zaid 1 Jan 2027: tulis "HR Bukhari").
# TANPA manusia: Umar RA dan Rasulullah SAW TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda); kata-kata hanya teks.
# Hukum mengucup atau isyarat TIDAK disentuh. Cahaya pada batu dipadamkan ketika "engkau batu" (batu biasa, tidak memberi mudarat atau manfaat).
# Orientasi (sama seperti hajarulaswad.py): +y utara, +x timur. Hajarul Aswad di sudut TIMUR Kaabah (+x, -y); pintu pada dinding +x; Hijr Ismail di sisi +y.
# Tawaf (blok putih) LAWAN ARAH JAM: sudut BERTAMBAH dengan masa. Garisan hijau mula tawaf ialah ilustrasi.
from ezlib import *
random.seed(89)
SC = [["Umar mengucup Hajarul Aswad.", "Kemudian dia berkata sesuatu", "kepada batu itu."],
      ["Batu itu di penjuru Kaabah,", "tempat tawaf anda bermula."],
      ["Kata Umar:", "aku tahu engkau batu,", "tidak memberi mudarat", "dan tidak memberi manfaat.", "Kalau bukan kerana aku melihat Rasulullah mengucupmu,", "aku tidak akan mengucupmu.", "Hadis riwayat Bukhari."],
      ["Pengajarannya:", "kita beribadah kerana mengikut Rasulullah.", "Kalau anda berdiri di situ,", "apa yang anda akan ingat?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "pilot-umar-dan-hajarul-aswad.json")); T1, T2, T3, T4 = S.TS
t_kemudian = S.t("Kemudian"); t_penjuru = S.t("penjuru", 1); t_tempat = S.t("tempat", 1)
t_kata = S.t("Kata", 2); t_aku = S.t("aku", 2); t_batu = S.t("batu", 2); t_mudarat = S.t("mudarat", 2); t_manfaat = S.t("manfaat", 2); t_kalau = S.t("Kalau", 2); t_rasul = S.t("Rasulullah", 2); t_tidak = S.t("aku", 2, 2); t_hadis = S.t("Hadis", 2)
t_peng = S.t("Pengajarannya", 3); t_kita = S.t("kita", 3); t_kalau2 = S.t("Kalau", 3); t_apa = S.t("apa", 3); t_follow = S.t("Follow", 3); t_travel = S.t("Travel", 3)
KS, KH = 2.4, 2.8; HX = KS / 2
CORNER = (HX + 0.06, -HX - 0.06, 1.05)
DY = -0.5; DZ, DH, DW = 0.5, 0.72, 0.6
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
    sc.box(HX + 0.02, DY, DZ - 0.06, 0.06, DW + 0.16, 0.06, (150, 124, 100)); sc.box(HX + 0.04, DY, DZ, 0.05, DW, DH, (226, 180, 72))   # pintu (tertutup)
    for i in range(13):   # Hijr Ismail di sisi utara
        a_ = math.pi * i / 12.0; sc.box(1.5 * math.cos(a_), HX + 1.5 * math.sin(a_), 0, 0.42, 0.16, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
    sc.box(CORNER[0], CORNER[1], CORNER[2] - 0.05, 0.36, 0.36, 0.34, (206, 208, 214), top=(226, 228, 232), rot=0.785)   # bingkai perak (ilustrasi)
    sc.box(CORNER[0] + 0.0707, CORNER[1] - 0.0707, CORNER[2] + 0.01, 0.22, 0.22, 0.22, (24, 20, 22), top=(44, 38, 40), rot=0.785)   # Hajarul Aswad
    return sc
def dynamic(t):
    d = Scene(); glows = []
    for r, ph, sp in TAWAF:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
        ang = ph + t * 0.42 * sp; x, y = r * math.cos(ang), r * math.sin(ang)
        far = max(smooth((t - T2 - 0.3) / 1.0) * (1 - smooth((t - T3 + 0.6) / 0.8)), smooth((t - t_kalau2) / 1.2))
        k = max(smooth((math.hypot(x - 4.2, y + 4.2) - 3.6) / 0.8), far)   # ruang di hadapan sudut dikosongkan ketika syot dekat (ilustrasi)
        if k > 0.04: d.box(x, y, 0.05, 0.22 * k, 0.22 * k, 0.32 * k, (248, 246, 240), rot=ang)
    g = ease((t - t_tempat + 0.2) / 0.6) * (1 - smooth((t - T3 + 0.4) / 0.5)) + smooth((t - t_kalau2) / 0.8)   # garisan mula tawaf dari sudut Hajarul Aswad
    if g > 0.03:
        L = 5.6 * min(1.0, g); nx, ny = 0.7071, -0.7071; w = 0.07
        d.quad((HX + ny * w, -HX - nx * w, 0.06), (HX - ny * w, -HX + nx * w, 0.06), (HX + nx * L - ny * w, -HX + ny * L + nx * w, 0.06), (HX + nx * L + ny * w, -HX + ny * L - nx * w, 0.06), (60, 200, 120), layer=1, ds=True, emit=True)
    gl = (1.0 + 0.15 * math.sin(t * 3)) * (1 - 0.92 * smooth((t - t_batu + 0.1) / 0.5) * (1 - smooth((t - t_rasul) / 1.0)))
    glows.append((CORNER[0] + 0.1, CORNER[1] - 0.1, CORNER[2] + 0.15, gl))
    return d, glows
C = (CORNER[0], CORNER[1], 1.15)
def orb(a, r, z): return (CORNER[0] + r * math.cos(a), CORNER[1] + r * math.sin(a), z)
K = [(-1.2, orb(-1.75, 2.1, 0.9), C), (t_kemudian, orb(-1.1, 2.4, 1.3), C), (T2 - 0.2, orb(-0.5, 2.8, 1.5), C),
     (t_penjuru + 0.6, (9.5, -11.5, 8.0), (0.6, -0.6, 1.0)), (T3 - 0.3, (12.5, -10.0, 9.5), (0.6, -0.6, 1.0)),
     (t_aku, orb(-0.3, 3.0, 1.5), C), (t_batu + 0.4, orb(-0.6, 1.9, 1.25), C), (t_manfaat + 0.6, orb(-0.95, 2.1, 1.3), C),
     (t_rasul, orb(-1.2, 2.5, 1.5), C), (t_hadis, orb(-1.5, 2.9, 1.7), C), (T4 - 0.2, orb(-1.6, 3.2, 1.9), C),
     (t_kita + 0.8, (7.5, -10.5, 6.5), (0.4, -0.4, 1.0)), (t_kalau2 + 0.6, orb(-0.785, 6.4, 2.6), (CORNER[0] - 0.5, CORNER[1] + 0.5, 1.0)), (t_follow, (14, -16, 12), (0, 0, 1.0)), (S.END, (17, -13, 13), (0, 0, 1.0))]
def cam(t): return camera(K, t, lift=0)
DIM = pmix("dusk", "night", 0.35)
def env(t):
    if t < T3: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < t_rasul: return pmix("day", DIM, (t - t_batu + 0.2) / 1.2)
    if t < T4: return pmix(DIM, "dawn", (t - t_rasul) / 1.5)
    return pmix("dawn", "day", (t - T4) / 2.0)
run(dict(S=S, tag="umh", out=os.environ.get("OUT", "umarhajar.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Umar berkata ", INK), ("kepada batu ini", GOLDT)], 330)],
    labels=[("Hajarul Aswad", None, CORNER, 0.9, T2 - 0.4, GOLDT), ("Sudut Hajarul Aswad", "mula tawaf", CORNER, t_tempat, T3 - 0.4, GOLDT),
            ("Hajarul Aswad", None, CORNER, t_kalau2 + 0.8, t_follow - 0.3, GOLDT)],
    caps=[(T2 + 0.2, t_tempat - 0.2, [("Di ", INK), ("penjuru Kaabah", GOLDT)]), (t_tempat - 0.1, T3 - 0.3, [("Tawaf bermula ", INK), ("di sini", GOLDT)]),
          (T3 + 0.1, t_aku - 0.1, [("Kata ", INK), ("Umar", GOLDT)]), (t_aku, t_mudarat - 0.5, [("Aku tahu ", INK), ("engkau batu", REDT)]),
          (t_mudarat - 0.4, t_kalau - 0.2, [("Tiada mudarat, ", INK), ("tiada manfaat", REDT)]), (t_kalau, t_tidak - 0.2, [("Kerana aku melihat ", INK), ("Rasulullah", GRN)]),
          (t_hadis - 0.1, T4 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]), (t_kita - 0.1, t_kalau2 - 0.2, [("Kerana ", INK), ("mengikut Rasulullah", GRN)]),
          (t_kalau2, t_follow - 0.2, [("Apa yang ", INK), ("anda akan ingat?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Kita beribadah kerana mengikut Rasulullah",
    events={"whoosh": [T2, T3, T4], "boom": [[0.05, 0.35], [t_batu, 0.6], [t_rasul, 0.4]], "ticks": [t_kemudian, t_tempat, t_mudarat, t_manfaat], "riser_end": t_batu, "shimmer": t_rasul, "water": False, "pop": [t_follow, t_travel]}))
