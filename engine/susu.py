# Sirah: Abu Hurairah dan semangkuk susu (HR Bukhari 6452). TANPA manusia: Rasulullah, Abu Hurairah dan Ahli Suffah TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Mangkuk, tikar kosong, batu dan laluan bertitik sahaja.
# Paras susu TIDAK ditunjukkan berubah (tiada dakwaan visual di luar matan); bilangan tikar ialah ilustrasi, bukan bilangan Ahli Suffah.
from madlib import *
random.seed(64)
SC = [["Semangkuk susu,", "untuk seisi Ahli Suffah."],
      ["Abu Hurairah menceritakan:", "beliau pernah terlalu lapar,", "sehingga mengikat batu di perutnya.", "Beliau duduk di tepi jalan."],
      ["Rasulullah lalu, tersenyum,", "dan memahami keadaannya.", "Baginda bersabda: ikut aku.", "Baginda masuk,", "dan mendapati semangkuk susu,", "hadiah daripada seseorang."],
      ["Baginda menyuruhnya memanggil Ahli Suffah,", "tetamu Islam yang tiada keluarga dan harta.", "Abu Hurairah berfikir:", "cukupkah susu ini?", "Seorang demi seorang minum,", "sehingga puas.", "Kemudian Abu Hurairah minum,", "sehingga tiada lagi ruang.", "Akhir sekali,", "barulah Baginda minum.", "Hadis riwayat Bukhari."],
      ["Di Masjid Nabawi hari ini,", "ingatlah Ahli Suffah.", "Pengajarannya: dahulukan orang lain.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-hurairah-susu.json")); T1, T2, T3, T4, T5 = S.TS
t_untuk0 = S.t("untuk"); t_lapar = S.t("lapar", 1); t_batu = S.t("batu", 1); t_duduk = S.t("duduk", 1)
t_lalu = S.t("lalu", 2); t_faham = S.t("memahami", 2); t_ikut = S.t("ikut", 2); t_masuk = S.t("masuk", 2); t_dapat = S.t("mendapati", 2); t_hadiah = S.t("hadiah", 2)
t_suruh = S.t("menyuruhnya", 3); t_tetamu = S.t("tetamu", 3); t_fikir = S.t("berfikir", 3); t_cukup = S.t("cukupkah", 3); t_seorang = S.t("Seorang", 3); t_puas = S.t("puas", 3)
t_kemudian = S.t("Kemudian", 3); t_ruang = S.t("ruang", 3); t_akhir = S.t("Akhir", 3); t_hadis = S.t("Hadis", 3)
t_di = S.t("Di", 4); t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.2)                     # rumah (keratan terbuka, ilustrasi)
RP = (-2.6, 8.6)                     # tepi jalan
PATH = [RP, (-3.8, 8.6), (-4.6, 8.2), (HS[0] + 0.2, HS[1] + 0.9)]
MATS = [(-1.75 + 0.5 * i, 0.15 + 0.62 * j) for j in range(3) for i in range(5)]   # tikar kosong di halaman, di hadapan teduhan Suffah
AH = (-0.3, -0.3)                    # tikar berasingan
def build(): return base_scene(hgt, col, palms=60, houses=105, hole=8.0, clear=[(HS[0], HS[1], 2.3), (RP[0], RP[1], 2.0), (-2.5, 5.0, 2.2)])
def bowl(d, x, y, z, s=1.0):
    for k in range(8):
        a = 6.283 * k / 8; d.box(x + 0.15 * s * math.cos(a), y + 0.15 * s * math.sin(a), z, 0.125 * s, 0.05 * s, 0.11 * s, (132, 92, 58), top=(156, 112, 72), rot=a + 1.571)
    d.pyramid(x, y, z + 0.085 * s, 0.14 * s, 0.001, (250, 248, 240), n=8, ds=True, emit=True, layer=3)
def mat(d, x, y, z=0.02, w=0.34, l=0.46, c=(214, 186, 120)): d.box(x, y, z, w, l, 0.025, c, top=(224, 198, 134))
def bpos(t):
    hz = hgt(*HS) + 0.05
    if t < t_suruh: return HS[0], HS[1], hz, 1.0
    u = smooth((t - t_suruh) / max(1.5, t_tetamu + 1.2 - t_suruh)); m0 = MATS[0]
    if t < t_seorang: return lerp(HS[0], m0[0], u), lerp(HS[1], m0[1], u), lerp(hz, 0.05, u) + 2.2 * math.sin(math.pi * u), 1.0
    n = len(MATS); span = max(1.5, t_puas + 0.5 - t_seorang); f = clamp((t - t_seorang) / span) * (n - 1); i = min(n - 2, int(f)); g = smooth((f - i) / 0.6)
    if t < t_kemudian: a, b = MATS[i], MATS[i + 1]; return lerp(a[0], b[0], g), lerp(a[1], b[1], g), 0.05 + 0.22 * math.sin(math.pi * g), 1.0
    u = smooth((t - t_kemudian) / 0.9); a = MATS[-1]; return lerp(a[0], AH[0], u), lerp(a[1], AH[1], u), 0.05 + 0.5 * math.sin(math.pi * u), 1.0
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    z = hgt(*HS); h = 0.75 * old   # rumah: dua dinding sahaja (keratan), tikar di lantai
    d.box(HS[0], HS[1] - 0.95, z, 2.2, 0.18, h, MUD, top=MUDT); d.box(HS[0] + 1.1, HS[1], z, 0.18, 1.9, h, MUD, top=MUDT); d.box(HS[0], HS[1], z + 0.01, 0.9, 0.7, 0.025, (214, 186, 120), top=(224, 198, 134))
    zr = hgt(*RP)   # batu dan tali di tepi jalan (objek sahaja)
    d.box(RP[0], RP[1], zr, 0.3, 0.24, 0.17, (150, 144, 138), top=(176, 170, 162), rot=0.5); d.box(RP[0], RP[1], zr + 0.04, 0.34, 0.08, 0.1, (150, 108, 60), rot=0.5, emit=True)
    for k in range(4): d.box(RP[0] + 0.25 + 0.1 * k, RP[1] + 0.12 * math.sin(k * 1.9), zr + 0.01, 0.12, 0.05, 0.04, (150, 108, 60), rot=0.5 * math.sin(k), emit=True)
    if t > T4 - 0.5:
        a = ease((t - (T4 - 0.3)) / 0.6)
        for mx, my in MATS: mat(d, mx, my, w=0.34 * a, l=0.46 * a)
        if t > t_kemudian - 0.6: mat(d, AH[0], AH[1], w=0.34 * ease((t - t_kemudian + 0.6) / 0.4), l=0.46)
    if T3 < t < T4 + 0.5: dots(d, PATH, smooth((t - t_ikut) / max(1.0, t_masuk + 0.5 - t_ikut)), hgt, step=0.4, size=0.14)
    bx, by, bz, bs = bpos(t); bowl(d, bx, by, bz, bs)
    return d, glows
def banc(t): x, y, z, s = bpos(t); return (x, y, z + 0.25)
HZ = (HS[0], HS[1], 0.15); RZ = (RP[0], RP[1], 0.1); CY = (-0.4, 0.6, 0.0)
K = [(0.0, (HS[0] - 1.5, HS[1] + 2.0, 1.25), HZ), (T2 - 0.2, (HS[0] - 1.25, HS[1] + 1.7, 1.05), HZ),
     (T2 + 1.3, (-9.5, 17.5, 9.0), (-3.4, 6.6, 0)), (t_batu - 0.3, (RP[0] - 2.6, RP[1] + 3.4, 2.2), RZ), (T3 - 0.2, (RP[0] - 2.2, RP[1] + 3.0, 1.9), RZ),
     (t_faham, (RP[0] - 2.2, RP[1] + 3.0, 2.0), RZ), (t_ikut + 0.8, (-6.4, 14.2, 6.4), (-4.2, 7.9, 0)), (t_masuk, (-6.6, 13.8, 6.0), (-4.4, 7.7, 0)),
     (t_dapat + 0.8, (HS[0] - 2.0, HS[1] + 2.7, 1.8), HZ), (T4 - 0.2, (HS[0] - 1.7, HS[1] + 2.4, 1.6), HZ),
     (t_suruh + 1.4, (-7.5, 11.5, 8.0), (-2.2, 3.2, 0)), (t_tetamu + 1.2, (-4.9, 6.9, 5.3), CY), (t_fikir, (-4.6, 6.6, 5.0), CY),
     (t_seorang, (-3.8, 5.6, 4.0), (-0.6, 0.7, 0)), (t_puas, (-3.5, 5.3, 3.7), (-0.5, 0.7, 0)), (t_kemudian + 1.0, (-3.0, 4.6, 3.3), (-0.4, 0.2, 0)), (T5 - 0.3, (-2.8, 4.3, 3.1), (-0.4, 0.1, 0)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T4: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T5: return pmix("day", "dusk", (t - t_akhir + 1.0) / 3.0)
    return pmix("dusk", "day", (t - T5) / 1.2)
run(dict(S=S, tag="ssu", out=os.environ.get("OUT", "susu.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Semangkuk susu", GOLDT)], 330), (t_untuk0 - 0.1, [("untuk ", INK), ("Ahli Suffah", GOLDT)], 462)],
    labels=[("Tepi jalan", "Madinah", (RP[0], RP[1], 0.3), t_batu - 0.2, T3 - 0.3, INK), ("Semangkuk susu", "hadiah", (HS[0], HS[1], 0.3), t_dapat + 0.9, T4 - 0.3, GOLDT),
            ("Teduhan Suffah", "di masjid", (SUFFAH[0], SUFFAH[1], 0.75), t_tetamu, t_seorang - 0.3, GOLDT), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_di + 1.3, 999, GOLDT)],
    caps=[(T2 + 0.2, t_lapar - 0.4, [("Abu Hurairah ", GOLDT), ("menceritakan", INK)]), (t_lapar - 0.3, t_batu - 0.5, [("Terlalu ", INK), ("lapar", REDT)]),
          (t_batu - 0.4, t_duduk - 0.4, [("Batu diikat ", INK), ("di perut", REDT)]), (T3 + 0.3, t_ikut - 0.5, [("Baginda ", INK), ("memahami keadaannya", GOLDT)]),
          (t_ikut - 0.1, t_masuk - 0.2, [("\u201cIkut aku\u201d", GOLDT)]), (t_dapat - 0.1, T4 - 0.2, [("Semangkuk susu, ", INK), ("hadiah", GOLDT)]),
          (T4 + 0.3, t_tetamu - 0.2, [("Panggil ", INK), ("Ahli Suffah", GOLDT)]), (t_tetamu - 0.1, t_fikir - 0.5, [("Ahli Suffah: ", GOLDT), ("tetamu Islam", INK)]),
          (t_cukup - 0.1, t_seorang - 0.2, [("\u201cCukupkah ", INK), ("susu ini?\u201d", GOLDT)]), (t_seorang - 0.1, t_kemudian - 0.2, [("Seorang demi seorang, ", INK), ("sehingga puas", GRN)]),
          (t_kemudian - 0.1, t_akhir - 0.2, [("Kemudian ", INK), ("Abu Hurairah", GOLDT)]), (t_akhir - 0.1, t_hadis - 0.2, [("Akhir sekali, ", INK), ("barulah Baginda", GOLDT)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (t_ingat - 0.1, t_peng - 0.2, [("Ingatlah ", INK), ("Ahli Suffah", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Dahulukan ", GRN), ("orang lain", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Dahulukan orang lain", white=[t_di],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_batu, 0.4]], "ticks": [t_seorang + 0.3 * k for k in range(6)] + [t_kemudian + 0.5], "riser_end": t_akhir, "shimmer": t_akhir + 0.3, "pop": [t_follow, t_untuk]}))
