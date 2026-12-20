# Sirah: penyapu masjid (HR Bukhari 458, Muslim 956). TANPA manusia: Rasulullah, penyapu dan sahabat TIDAK digambarkan dalam apa-apa bentuk
# (tiada susuk, bayang atau cahaya penanda; tiada saf). Penyapu pelepah ialah objek pegun; daun hilang dan berkumpul semula; kubur hanya busut tanah
# tanpa nisan bertulis dan tanpa cahaya. Tanah perkuburan diletakkan di timur masjid (ilustrasi, bukan skala sebenar).
from madlib import *
random.seed(57)
SC = [["Seorang penyapu masjid meninggal dunia,", "dan Rasulullah tidak diberitahu."],
      ["Inilah kisah seorang insan", "yang selalu menyapu masjid di Madinah.", "Perawi hadis sendiri tidak pasti,", "sama ada beliau lelaki atau wanita."],
      ["Suatu hari, Rasulullah bertanya tentangnya.", "Para sahabat menjawab:", "beliau sudah meninggal dunia.", "Baginda bertanya:", "mengapa kamu tidak memberitahu aku?", "Kata perawi:", "seolah-olah mereka menganggap urusannya kecil."],
      ["Baginda bersabda:", "tunjukkan aku kuburnya.", "Lalu Baginda pergi ke kubur itu,", "dan menyolatkannya.", "Hadis riwayat Bukhari dan Muslim."],
      ["Hari ini, apabila anda melihat petugas", "membersihkan Masjid Nabawi,", "ingatlah kisah ini.", "Pengajarannya: jangan pandang kecil khidmat sesiapa pun.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-penyapu-masjid.json")); T1, T2, T3, T4, T5 = S.TS
t_dan = S.t("dan"); t_selalu = S.t("selalu", 1); t_menyapu = S.t("menyapu", 1); t_perawi = S.t("Perawi", 1); t_sama = S.t("sama", 1)
t_tanya = S.t("bertanya", 2); t_para = S.t("Para", 2); t_sudah = S.t("sudah", 2); t_mengapa = S.t("mengapa", 2); t_kata = S.t("Kata", 2); t_seolah = S.t("seolah-olah", 2)
t_tunjuk = S.t("tunjukkan", 3); t_lalu = S.t("Lalu", 3); t_solat = S.t("menyolatkannya", 3); t_hadis = S.t("Hadis", 3)
t_hari = S.t("Hari", 4); t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
PIL = PILLARS[3]; BR = (PIL[0] + 0.02, PIL[1] + 0.12)          # penyapu tersandar pada tiang, menghadap halaman
GRV = (8.2, 1.2)                                               # tanah perkuburan (ilustrasi)
MOUNDS = [(GRV[0] + gx, GRV[1] + gy, random.uniform(-0.15, 0.15)) for gx, gy in [(-1.5, -0.9), (0.0, -1.0), (1.5, -0.8), (-0.8, 0.7), (0.8, 0.8)]]
THE = MOUNDS[3]
PATH = [(HXM + 0.3, 0.2), (3.8, 0.5), (5.4, 1.5), (THE[0] - 0.8, THE[1] + 0.25)]
LEAVES = sorted([(random.uniform(-HXM + 0.4, HXM - 1.9), random.uniform(-HYM + 1.75, HYM - 0.4), random.uniform(0, 3.1), random.choice([(150, 116, 60), (128, 140, 72), (170, 128, 74)]), random.uniform(0.8, 1.3)) for _ in range(46)])
def build(): return base_scene(hgt, col, palms=64, houses=105, hole=8.0, clear=[(GRV[0], GRV[1], 3.4), (5.0, 1.0, 2.4)])
def broom(d, v):
    if v <= 0.03: return
    x, y = BR; top = (x, y - 0.05, 0.95 * v); w = 0.022; hd = (x, y + 0.32, 0.22)
    d.quad((x - w, y + 0.36, 0.2), (x + w, y + 0.36, 0.2), (top[0] + w, top[1], top[2]), (top[0] - w, top[1], top[2]), (150, 112, 70), ds=True, emit=True)
    for k in range(7):
        a = (k - 3) * 0.2; d.tri((hd[0] - 0.03, hd[1], hd[2]), (hd[0] + 0.03, hd[1], hd[2]), (x + 0.3 * math.sin(a), y + 0.52 + 0.05 * math.cos(a * 3), 0.02), (214, 186, 110) if k % 2 else (196, 166, 92), ds=True, emit=True)
def leaves(d, t):
    n = len(LEAVES)
    for k, (x, y, r, c, s) in enumerate(LEAVES):
        f = k / float(n)
        if t < t_sudah: v = 1 - ease((t - (t_menyapu + 0.2) - f * (t_sama + 0.6 - t_menyapu)) / 0.35)      # disapu: hilang dari barat ke timur
        else: v = ease((t - t_sudah - ((k * 7) % n) / float(n) * (T4 - 0.6 - t_sudah)) / 0.5)                 # tiada lagi yang menyapu: daun berkumpul semula
        if v > 0.05: d.tri((x - 0.09 * s * v, y, 0.03), (x + 0.09 * s * v, y + 0.03, 0.03), (x + 0.1 * s * v * math.cos(r), y + 0.16 * s * v * math.sin(r) + 0.08, 0.035), c, layer=1, ds=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9)); broom(d, old)
    if old > 0.03: leaves(d, t)
    gv = old
    if gv > 0.03:
        for mx, my, r in MOUNDS: z = hgt(mx, my); d.box(mx, my, z, 0.5 * gv, 1.05 * gv, 0.1 * gv, (196, 160, 116), top=(208, 174, 130), rot=r); d.box(mx, my, z + 0.1 * gv, 0.34 * gv, 0.85 * gv, 0.07 * gv, (204, 170, 126), top=(214, 182, 138), rot=r)
    if T4 < t < T5 - 0.3: dots(d, PATH, smooth((t - t_lalu + 0.2) / max(1.2, t_solat - t_lalu)), hgt, step=0.5, size=0.2)
    return d, glows
BZ = (BR[0], BR[1] + 0.2, 0.4); CY = (-0.6, 0.6, 0.05); GZ = (THE[0], THE[1], 0.1)
K = [(0.0, (BR[0] - 2.4, BR[1] + 3.4, 1.8), BZ), (T2 - 0.2, (BR[0] - 2.0, BR[1] + 3.0, 1.6), BZ),
     (T2 + 1.3, (-5.2, 6.6, 5.6), CY), (t_perawi, (-4.6, 6.0, 5.2), CY), (T3 - 0.2, (-3.8, 6.4, 4.8), CY),
     (T3 + 1.2, (BR[0] - 2.8, BR[1] + 3.8, 2.1), BZ), (t_sudah, (BR[0] - 2.2, BR[1] + 3.4, 1.9), BZ), (t_mengapa, (-4.6, 6.4, 5.0), CY), (T4 - 0.2, (-4.0, 6.8, 4.6), CY),
     (T4 + 1.4, (4.6, 17.5, 13.0), (4.6, 0.8, 0)), (t_solat - 1.3, (4.8, 17.0, 12.5), (4.8, 0.8, 0)), (t_solat, (THE[0] - 4.2, THE[1] + 5.4, 3.6), GZ), (T5 - 0.3, (THE[0] - 3.8, THE[1] + 5.0, 3.3), GZ),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return pmix("dusk", "day", (t - T2 + 1.0) / 1.0)
    if t < T3: return PAL["day"]
    if t < T4: return pmix("day", "dusk", (t - t_sudah) / 2.0)
    if t < T5: return pmix("dusk", "dawn", (t - T4) / 1.5)
    return pmix("dawn", "day", (t - T5) / 1.5)
run(dict(S=S, tag="pny", out=os.environ.get("OUT", "penyapu.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Penyapu masjid ", GOLDT), ("di Madinah", INK)], 330), (t_dan - 0.1, [("Rasulullah ", INK), ("tidak diberitahu", REDT)], 462)],
    labels=[("Penyapu pelepah", None, (BR[0], BR[1] + 0.1, 0.9), 0.7, t_dan - 0.4, INK), ("Halaman masjid", "disapu bersih", (-0.6, 0.6, 0.05), t_menyapu + 1.2, T3 - 0.3, GRN),
            ("Penyapu", "tidak lagi digunakan", (BR[0], BR[1] + 0.1, 0.9), t_sudah + 0.3, t_mengapa - 0.2, INK),
            ("Masjid", None, (0, -HYM, OH + 0.2), T4 + 1.0, t_solat - 0.3, GOLDT), ("Tanah perkuburan", None, (GRV[0], GRV[1], 0.3), T4 + 1.2, t_solat - 0.3, INK),
            ("Kubur", None, (THE[0], THE[1], 0.25), t_solat + 0.3, T5 - 0.3, INK), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_hari + 0.9, 999, GOLDT)],
    caps=[(t_selalu - 0.1, t_perawi - 0.2, [("Selalu ", INK), ("menyapu masjid", GRN)]),
          (t_perawi - 0.1, T3 - 0.2, [("Lelaki atau wanita: ", INK), ("perawi tidak pasti", GOLDT)]), (T3 + 0.3, t_para - 0.2, [("Rasulullah ", INK), ("bertanya tentangnya", GOLDT)]),
          (t_sudah - 0.1, t_mengapa - 0.6, [("Sudah ", INK), ("meninggal dunia", REDT)]), (t_mengapa - 0.1, t_kata - 0.2, [("\u201cMengapa kamu tidak memberitahu aku?\u201d", INK)]),
          (t_seolah - 0.1, T4 - 0.2, [("Urusannya dianggap ", INK), ("kecil", REDT)]), (t_tunjuk - 0.1, t_lalu - 0.2, [("\u201cTunjukkan aku ", INK), ("kuburnya\u201d", GOLDT)]),
          (t_lalu + 0.3, t_solat - 0.2, [("Baginda pergi ", INK), ("ke kubur itu", GOLDT)]), (t_solat - 0.1, t_hadis - 0.2, [("Dan ", INK), ("menyolatkannya", GRN)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_ingat - 0.1, t_peng - 0.2, [("Ingatlah ", INK), ("kisah ini", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Jangan pandang kecil ", INK), ("khidmat sesiapa", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Jangan pandang kecil khidmat sesiapa pun", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_sudah, 0.4]], "ticks": [t_menyapu + 0.3, t_menyapu + 0.9, t_menyapu + 1.5, t_tunjuk], "riser_end": t_solat, "shimmer": t_solat + 0.3, "pop": [t_follow, t_untuk]}))
