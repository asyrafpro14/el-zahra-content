# Sirah: kunci Kaabah dan Bani Syaibah (HR Bukhari 4289 untuk hari pembukaan Makkah; pemulangan kunci menurut kitab sirah).
# TANPA manusia pada babak sirah: Rasulullah, Uthman bin Talhah, Usamah dan Bilal TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda);
# nama hanya teks. Bahagian dalam Kaabah TIDAK ditunjukkan. Kunci ialah objek yang bergerak sendiri.
# Orientasi (sama seperti hajarulaswad.py): +y utara, +x timur. Hajarul Aswad di sudut (+x, -y); PINTU Kaabah pada dinding +x, berhampiran sudut Hajarul Aswad;
# Hijr Ismail di sisi +y. Tawaf (babak akhir sahaja, blok putih) LAWAN ARAH JAM: sudut BERTAMBAH dengan masa.
from ezlib import *
random.seed(79)
SC = [["Kunci Kaabah dipegang oleh satu keluarga yang sama,", "sejak zaman Rasulullah."],
      ["Pada hari pembukaan Makkah,", "Baginda meminta Uthman bin Talhah", "membawa kunci Kaabah."],
      ["Pintu dibuka.", "Baginda masuk bersama Usamah, Bilal dan Uthman,", "lalu pintu ditutup.", "Hadis riwayat Bukhari."],
      ["Menurut kitab sirah,", "selepas itu kunci tersebut dikembalikan", "kepada Uthman bin Talhah.", "Amanah itu kekal pada keluarganya,", "Bani Syaibah.", "Hingga hari ini,", "merekalah yang memegang kunci Kaabah."],
      ["Apabila anda tawaf nanti,", "lihatlah pintu Kaabah,", "dan ingatlah kisah ini.", "Pengajarannya: amanah dikembalikan kepada yang berhak.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-kunci-kaabah.json")); T1, T2, T3, T4, T5 = S.TS
t_satu = S.t("satu"); t_sejak = S.t("sejak"); t_minta = S.t("meminta", 1); t_bawa = S.t("membawa", 1)
t_dibuka = S.t("dibuka", 2); t_masuk = S.t("masuk", 2); t_bersama = S.t("bersama", 2); t_tutup = S.t("ditutup", 2); t_hadis = S.t("Hadis", 2)
t_selepas = S.t("selepas", 3); t_kembali = S.t("dikembalikan", 3); t_kepada = S.t("kepada", 3); t_amanah = S.t("Amanah", 3); t_bani = S.t("Bani", 3); t_hingga = S.t("Hingga", 3); t_mereka = S.t("merekalah", 3)
t_tawaf = S.t("tawaf", 4); t_lihat = S.t("lihatlah", 4); t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
KS, KH = 2.4, 2.8; HX = KS / 2
DY = -0.5; DZ, DH, DW = 0.5, 0.72, 0.6         # pintu: pusat y, aras bawah (pintu terangkat dari tanah), tinggi, lebar
DOOR = (HX + 0.05, DY, DZ + DH / 2)
F0 = (HX + 1.9, DY - 0.2, 1.35); F1 = (HX + 0.95, DY, DZ + 0.35); CL = (4.6, -0.2); FAR = (12.0, -1.5, 2.4)
PEAKS = [(28 * math.cos(a) * random.uniform(0.9, 1.3), 28 * math.sin(a) * random.uniform(0.9, 1.3), random.uniform(5, 9), random.uniform(6, 9)) for a in [0.4 + 6.283 * k / 9 for k in range(9)]]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, max(0.0, (math.hypot(x, y) - 9.0) / 8.0))
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
TAWAF = [(random.uniform(3.2, 5.3), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(150)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, 0, 0, 19.0, 150, hole=10.5)
    sc.box(0, 0, 0, KS, KS, KH, (26, 24, 26), top=(40, 38, 40)); sc.box(0, 0, KH * 0.68, KS + 0.06, KS + 0.06, 0.24, (212, 170, 70))
    sc.box(HX + 0.02, DY, DZ - 0.06, 0.06, DW + 0.16, 0.06, (150, 124, 100))   # ambang pintu
    return sc
GOLD = (255, 206, 96)
def key(d, x, y, z, s, rot):
    if s <= 0.03: return
    ca, sa = math.cos(rot), math.sin(rot)
    def P(u): return x + u * ca * s, y + u * sa * s
    a = P(0.0); d.box(a[0], a[1], z, 0.36 * s, 0.045 * s, 0.045 * s, GOLD, rot=rot, emit=True)                       # batang
    b = P(-0.24); d.box(b[0], b[1], z - 0.05 * s, 0.15 * s, 0.045 * s, 0.15 * s, (236, 184, 76), rot=rot, emit=True)  # kepala
    for u in (0.1, 0.16): c = P(u); d.box(c[0], c[1], z - 0.07 * s, 0.035 * s, 0.045 * s, 0.07 * s, GOLD, rot=rot, emit=True)   # gigi
def kpos(t):
    bob = 0.06 * math.sin(t * 2.2)
    if t < T2 - 0.3: return F0[0], F0[1], F0[2] + bob, 2.6, 0.5 + 0.5 * math.sin(t * 0.9)
    if t < t_minta: return F0[0], F0[1], F0[2], 2.6 * (1 - smooth((t - T2 + 0.3) / 0.4)), 0.5
    if t < T3 + 0.2:
        u = smooth((t - t_bawa + 0.5) / max(1.2, T3 - 0.2 - t_bawa + 0.5)); a = ease((t - t_minta) / 0.5)
        return lerp(FAR[0], F1[0], u), lerp(FAR[1], F1[1], u), lerp(FAR[2], F1[2], u) + 0.8 * math.sin(math.pi * u), 1.9 * a, lerp(0.6, 0.0, u)
    if t < t_kembali: return F1[0], F1[1], F1[2] + 0.5 * bob, 1.9, 0.0
    if t < t_hingga - 0.1:
        u = smooth((t - t_kembali) / 1.1); return lerp(F1[0], CL[0], u), lerp(F1[1], CL[1], u), lerp(F1[2], 0.16, u) + 0.6 * math.sin(math.pi * u), lerp(1.9, 2.4, u), lerp(0.0, 0.7, u)
    u = smooth((t - t_hingga + 0.1) / 1.0); return lerp(CL[0], F0[0], u), lerp(CL[1], F0[1], u), lerp(0.16, F0[2], u) + bob * u, 2.4, lerp(0.7, 0.4 + 0.5 * math.sin(t * 0.9), u)
def door(d, t):
    if t < t_dibuka: a = 0.0
    elif t < t_tutup: a = 1.75 * smooth((t - t_dibuka) / 0.7)
    else: a = 1.75 * (1 - smooth((t - t_tutup) / 0.7))
    if a > 0.02: d.quad((HX + 0.012, DY - DW / 2, DZ), (HX + 0.012, DY + DW / 2, DZ), (HX + 0.012, DY + DW / 2, DZ + DH), (HX + 0.012, DY - DW / 2, DZ + DH), (8, 7, 8), emit=True, ds=True)   # bahagian dalam tidak ditunjukkan
    hx, hy = HX + 0.04, DY + DW / 2; cx, cy = hx + DW / 2 * math.sin(a), hy - DW / 2 * math.cos(a)
    d.box(cx, cy, DZ, 0.05, DW, DH, (226, 180, 72), rot=a, emit=True)
def dynamic(t):
    d = Scene(); glows = []; modern = t >= t_hingga
    door(d, t)
    d.box(HX + 0.05, -HX - 0.05, 0.98, 0.26, 0.26, 0.24, (196, 198, 204), rot=0.785); d.box(HX + 0.07, -HX - 0.07, 1.03, 0.15, 0.15, 0.14, (30, 26, 28), rot=0.785)   # sudut Hajarul Aswad (ilustrasi)
    if modern:
        d.quad((-7.6, -7.6, 0.03), (7.6, -7.6, 0.03), (7.6, 7.6, 0.03), (-7.6, 7.6, 0.03), (238, 232, 218), layer=1, ds=True)
        for i in range(13):   # Hijr Ismail di sisi utara
            a_ = math.pi * i / 12.0; d.box(1.5 * math.cos(a_), HX + 1.5 * math.sin(a_), 0, 0.42, 0.16, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
        n = int(len(TAWAF) * smooth((t - t_hingga) / 1.5))
        for r, ph, sp in TAWAF[:n]:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
            ang = ph + t * 0.42 * sp; d.box(r * math.cos(ang), r * math.sin(ang), 0.05, 0.22, 0.22, 0.32, (248, 246, 240), rot=ang)
    else:
        c = ease((t - t_selepas) / 0.6)   # kain hijau tempat kunci diletakkan (objek sahaja)
        if c > 0.03: d.box(CL[0], CL[1], 0.03, 1.5 * c, 1.1 * c, 0.03, (40, 132, 84), top=(52, 150, 98), rot=0.7)
    x, y, z, s, r = kpos(t); key(d, x, y, z, s, r)
    if s > 0.3: glows.append((x, y, z, 0.7 + 0.1 * math.sin(t * 3)))
    return d, glows
def kanc(t): x, y, z, s, r = kpos(t); return (x, y, z + 0.15)
DT = (HX, DY, DZ + 0.3)
K = [(0.0, (HX + 6.2, DY - 5.2, 2.6), (HX + 0.6, DY - 0.1, 1.1)), (T2 - 0.3, (HX + 5.4, DY - 4.6, 2.3), (HX + 0.6, DY - 0.1, 1.1)),
     (T2 + 1.5, (24, -27, 20), (0, 0, 1.0)), (t_minta, (21, -24, 17), (0, 0, 1.0)), (t_bawa + 0.6, (12, -11, 7.5), (2.0, -0.6, 1.0)), (T3 - 0.2, (HX + 5.4, DY - 4.4, 2.4), DT),
     (t_dibuka + 0.6, (HX + 4.6, DY - 3.4, 1.9), DT), (t_tutup, (HX + 4.9, DY - 2.6, 2.0), DT), (T4 - 0.2, (HX + 5.2, DY - 3.0, 2.1), DT),
     (t_kembali + 0.4, (CL[0] + 3.6, CL[1] - 4.6, 3.2), (CL[0] - 0.6, CL[1], 0.3)), (t_bani + 0.3, (CL[0] + 3.0, CL[1] - 4.0, 2.8), (CL[0] - 0.4, CL[1], 0.3)), (t_hingga - 0.2, (CL[0] + 3.2, CL[1] - 4.4, 3.0), (CL[0] - 0.8, CL[1], 0.4)),
     (t_mereka + 0.5, (HX + 7.2, DY - 6.4, 4.0), (HX + 0.4, DY, 1.1)), (T5 - 0.2, (HX + 6.8, DY - 6.0, 3.8), (HX + 0.4, DY, 1.1)),
     (T5 + 1.5, (15, -17, 12), (0, 0, 1.0)), (t_lihat + 0.9, (HX + 6.0, DY - 4.2, 2.6), (HX, DY, 0.9)), (t_peng, (HX + 6.6, DY - 5.0, 3.0), (HX, DY, 0.9)),
     (t_follow, (15, -17, 12), (0, 0, 1.0)), (S.END, (17, -15, 13), (0, 0, 1.0))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dusk"]
    if t < T4: return pmix("dusk", "day", (t - T2) / 2.0)
    if t < t_hingga: return pmix("day", "dawn", (t - T4) / 2.0)
    return pmix("dawn", "day", (t - t_hingga) / 1.5)
run(dict(S=S, tag="knc", out=os.environ.get("OUT", "kunci.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Kunci Kaabah", GOLDT)], 330), (t_satu - 0.1, [("Satu keluarga ", INK), ("yang sama", GOLDT)], 462)],
    labels=[("Pintu Kaabah", None, DOOR, 0.8, T2 - 0.4, INK), ("Makkah", "hari pembukaan", (0, 0, KH + 0.4), T2 + 1.0, t_bawa - 0.2, INK),
            ("Kunci Kaabah", None, kanc, t_bawa + 0.3, T3 - 0.2, GOLDT), ("Pintu Kaabah", None, DOOR, T3 + 0.2, t_masuk - 0.2, INK),
            ("Kunci dikembalikan", "kepada Uthman bin Talhah", (CL[0], CL[1], 0.4), t_kepada, t_amanah - 0.2, GRN),
            ("Pintu Kaabah", None, DOOR, t_lihat, t_peng - 0.3, GOLDT), ("Sudut Hajarul Aswad", None, (HX + 0.1, -HX - 0.1, 1.2), t_lihat + 0.4, t_peng - 0.3, INK)],
    caps=[(T2 + 0.3, t_minta - 0.2, [("Hari ", INK), ("pembukaan Makkah", GOLDT)]), (t_minta - 0.1, T3 - 0.2, [("Uthman bin Talhah ", GOLDT), ("membawa kunci", INK)]),
          (T3 + 0.1, t_masuk - 0.2, [("Pintu ", INK), ("dibuka", GOLDT)]), (t_bersama - 0.1, t_tutup - 0.5, [("Bersama ", INK), ("Usamah, Bilal dan Uthman", GOLDT)]),
          (t_tutup - 0.4, t_hadis - 0.2, [("Pintu ", INK), ("ditutup", INK)]), (t_hadis - 0.1, T4 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (T4 + 0.2, t_selepas - 0.2, [("Menurut ", INK), ("kitab sirah", GOLDT)]), (t_amanah - 0.1, t_bani - 0.2, [("Amanah ", GRN), ("kekal pada keluarganya", INK)]),
          (t_bani - 0.1, t_hingga - 0.2, [("Bani Syaibah", GOLDT)]), (t_hingga - 0.1, T5 - 0.2, [("Hingga ", INK), ("hari ini", GOLDT)]),
          (T5 + 0.3, t_lihat - 0.2, [("Ketika ", INK), ("tawaf", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Amanah, ", GRN), ("kepada yang berhak", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Amanah dikembalikan kepada yang berhak", white=[t_hingga],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_dibuka, 0.5], [t_tutup + 0.5, 0.5]], "ticks": [t_bawa, t_kembali + 0.9, t_bani], "riser_end": t_hingga, "shimmer": t_hingga, "water": False, "pop": [t_follow, t_untuk]}))
