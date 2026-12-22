# Sirah: Anas bin Malik, lebih kurang sepuluh tahun berkhidmat (Bukhari 6038 dan 2768, Muslim 2309a; kisah pasar: Muslim 2310a).
# TANPA manusia: Rasulullah, Anas, Abu Talhah dan kanak-kanak TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, tangan atau cahaya penanda).
# Rumah, laluan bertitik, gerai pasar dan kiub mainan sahaja; kata-kata hanya sebagai teks. Pembetulan Zaid 18 Dis: "Sekitar 10 tahun", TIADA pembilang tahun.
# Orientasi: +y utara, +x timur. Kedudukan rumah dan pasar ialah ilustrasi; tiada dakwaan lokasi.
from madlib import *
random.seed(93)
SC = [["Lebih kurang sepuluh tahun berkhidmat,", "tidak pernah sekali mendengar perkataan \"ah\"."],
      ["Ketika Rasulullah tiba di Madinah,", "Anas bin Malik berusia sepuluh tahun.", "Abu Talhah membawanya kepada Baginda:", "Anas budak yang cerdik,", "biarlah dia berkhidmat kepadamu."],
      ["Suatu hari,", "Baginda menyuruhnya ke satu urusan.", "Anas melalui kanak-kanak", "yang sedang bermain di pasar.", "Tiba-tiba,", "tengkuknya dipegang dari belakang.", "Anas menoleh:", "Baginda sedang ketawa.", "Wahai Unais,", "sudahkah engkau pergi?"],
      ["Kata Anas:", "Baginda tidak pernah berkata \"ah\" kepadaku,", "dan tidak pernah bertanya,", "kenapa engkau buat begini.", "Hadis riwayat Bukhari dan Muslim."],
      ["Ketika anda menziarahi Masjid Nabawi,", "ingatlah akhlak Baginda ini.", "Pengajarannya: didiklah dengan sabar.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-anas-bin-malik.json")); T1, T2, T3, T4, T5 = S.TS
t_tidak0 = S.t("tidak"); t_anas = S.t("Anas", 1); t_usia = S.t("berusia", 1); t_abu = S.t("Abu", 1); t_bawa = S.t("membawanya", 1); t_cerdik = S.t("cerdik", 1); t_biar = S.t("biarlah", 1)
t_suruh = S.t("menyuruhnya", 2); t_urusan = S.t("urusan", 2); t_melalui = S.t("melalui", 2); t_main = S.t("bermain", 2); t_tiba = S.t("Tiba-tiba", 2); t_tengkuk = S.t("tengkuknya", 2)
t_toleh = S.t("menoleh", 2); t_ketawa = S.t("ketawa", 2); t_wahai = S.t("Wahai", 2); t_sudah = S.t("sudahkah", 2)
t_kata = S.t("Kata", 3); t_pernah = S.t("pernah", 3); t_dan = S.t("dan", 3); t_kenapa = S.t("kenapa", 3); t_hadis = S.t("Hadis", 3)
t_ziarah = S.t("menziarahi", 4); t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.4, 6.8)                      # rumah (ilustrasi)
MK = (8.6, 5.6)                       # pasar (ilustrasi)
P1 = [(HS[0] + 0.3, HS[1] - 1.2), (-3.6, 4.6), (-1.6, 3.4), (0.0, HYM + 0.5)]                     # rumah ke pintu utara masjid
P2 = [(HXM + 0.5, 0.0), (4.2, 1.4), (6.0, 3.6), (MK[0] - 0.9, MK[1] - 0.6)]                       # pintu timur masjid ke pasar
P3 = [(MK[0] - 0.9, MK[1] - 0.6), (MK[0] + 1.2, MK[1] + 1.6), (MK[0] + 2.4, MK[1] + 4.2), (MK[0] + 2.0, MK[1] + 7.0)]   # sambungan ke urusan
STALLS = [(MK[0] - 2.2, MK[1] + 1.6, 0.3, (176, 58, 44)), (MK[0] - 0.4, MK[1] + 2.5, 0.0, (40, 132, 84)), (MK[0] + 1.9, MK[1] - 1.6, 1.2, (212, 170, 70)), (MK[0] - 2.4, MK[1] - 1.5, -0.4, (70, 110, 170)), (MK[0] + 0.2, MK[1] - 2.6, 0.1, (176, 96, 44))]
BALLS = [(MK[0] - 0.6, MK[1] - 0.4, 0.0, (236, 120, 70)), (MK[0] + 0.1, MK[1] + 0.3, 1.3, (250, 246, 236)), (MK[0] - 0.2, MK[1] - 1.0, 2.6, (90, 150, 210))]
def build(): return base_scene(hgt, col, palms=64, houses=100, hole=8.0, clear=[(HS[0], HS[1], 2.4), (MK[0], MK[1], 4.4), (-2.6, 4.4, 1.5), (4.8, 2.2, 1.6), (MK[0] + 2.0, MK[1] + 5.0, 2.2)])
def stall(d, x, y, rot, c, v):
    z = hgt(x, y); ca, sa = math.cos(rot), math.sin(rot)
    d.box(x, y, z, 1.1, 0.5, 0.32 * v, (150, 112, 76), top=(176, 136, 96), rot=rot)
    for u in (-0.5, 0.5): d.box(x + u * ca - 0.3 * sa, y + u * sa + 0.3 * ca, z, 0.07, 0.07, 0.95 * v, TRUNK); d.box(x + u * ca + 0.3 * sa, y + u * sa - 0.3 * ca, z, 0.07, 0.07, 0.8 * v, TRUNK)
    d.box(x, y, z + 0.85 * v, 1.3, 0.85, 0.05, c, top=tuple(min(255, int(k * 1.12)) for k in c), rot=rot)
    for u in (-0.3, 0.0, 0.3): d.box(x + u * ca, y + u * sa, z + 0.32 * v, 0.2, 0.2, 0.1, (120, 72, 40), top=(96, 56, 30), rot=rot)   # bakul kurma
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    z = hgt(*HS); d.box(HS[0], HS[1], z - 0.05, 1.5, 1.3, 0.9 * old, MUD, top=MUDT); d.box(HS[0] + 0.2, HS[1] - 0.66, z, 0.3, 0.04, 0.5 * old, (70, 50, 38))
    for x, y, rot, c in STALLS: stall(d, x, y, rot, c, old)
    if T2 + 0.5 < t < T3 + 0.4: dots(d, P1, smooth((t - t_bawa) / max(1.2, t_cerdik - t_bawa)), hgt, step=0.42, size=0.15)
    if t > T3:
        dots(d, P2, smooth((t - t_suruh) / max(1.5, t_main - 0.3 - t_suruh)), hgt, step=0.42, size=0.15)        # laluan terhenti di pasar
        if t > t_sudah: dots(d, P3, smooth((t - t_sudah - 0.9) / 2.2), hgt, step=0.42, size=0.15, col=(120, 220, 150))   # bersambung semula ke urusan
    if t > T3 - 0.3:   # kiub mainan melantun (mainan sahaja, tiada kanak-kanak); berhenti pada "Tiba-tiba"
        live = 1.0 if t < t_tiba else max(0.0, 1 - (t - t_tiba) / 0.5)
        for bx, by, ph, c in BALLS:
            hop = 0.55 * abs(math.sin(t * 4.2 + ph)) * live; dx = 0.5 * math.sin(t * 1.3 + ph) * (live if t < t_tiba else 0.0) + (0.5 * math.sin(t_tiba * 1.3 + ph) if t >= t_tiba else 0.0)
            d.box(bx + dx, by, hgt(bx, by) + 0.04 + hop, 0.2, 0.2, 0.2, c, rot=t * 3 * live + ph, emit=True)   # kiub mainan, bukan susuk
    return d, glows
HZ = (HS[0], HS[1], 0.4); MZ = (MK[0] - 0.4, MK[1] - 0.2, 0.3)
K = [(0.0, (-8.5, 11.5, 6.0), (0, 0.3, 0.3)), (T2 - 0.2, (-7.6, 10.4, 5.4), (0, 0.3, 0.3)),
     (T2 + 1.5, (-14, 22, 13), (-1.5, 3.0, 0)), (t_anas, (-13, 21, 12), (-1.5, 3.0, 0)), (t_usia + 1.0, (HS[0] - 4.4, HS[1] + 6.8, 4.0), HZ), (t_abu, (HS[0] - 4.0, HS[1] + 6.2, 3.7), HZ),
     (t_bawa + 1.4, (-8.5, 12.5, 7.0), (-2.4, 3.8, 0)), (T3 - 0.2, (-6.8, 10.0, 5.6), (-1.0, 2.4, 0.2)),
     (t_suruh + 1.2, (2.0, 13.5, 9.0), (4.8, 2.6, 0)), (t_melalui, (4.0, 14.0, 8.5), (6.0, 3.4, 0)), (t_main, (MK[0] - 2.6, MK[1] + 6.2, 3.6), MZ), (t_tiba, (MK[0] - 2.2, MK[1] + 5.4, 3.0), MZ),
     (t_toleh, (MK[0] - 1.8, MK[1] + 4.8, 2.6), MZ), (t_sudah + 0.8, (MK[0] - 3.0, MK[1] + 7.5, 4.6), (MK[0] + 0.6, MK[1] + 1.4, 0.2)), (T4 - 0.2, (MK[0] - 3.2, MK[1] + 8.0, 5.0), (MK[0] + 0.8, MK[1] + 1.8, 0.2)),
     (t_pernah + 1.2, (-7.2, 9.6, 5.6), (0, 0.3, 0.4)), (t_kenapa, (-6.4, 8.6, 5.0), (0, 0.3, 0.4)), (T5 - 0.3, (-6.0, 8.2, 4.8), (0, 0.3, 0.4)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T4: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T5: return pmix("day", "dusk", (t - T4) / 3.0)
    return pmix("dusk", "day", (t - T5) / 1.2)
run(dict(S=S, tag="ans", out=os.environ.get("OUT", "anas.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Sekitar ", INK), ("10 tahun ", GOLDT), ("berkhidmat", INK)], 330), (t_tidak0 - 0.1, [("Tiada ", INK), ("\u201cah\u201d", GOLDT)], 462)],
    labels=[("Masjid Nabawi", "zaman Rasulullah", (0, 0, 1.3), 1.0, T2 - 0.4, GOLDT), ("Madinah", None, (0, 0, 1.4), T2 + 1.0, t_anas, INK),
            ("Anas bin Malik", "berusia 10 tahun", (HS[0], HS[1], 1.1), t_usia + 0.6, t_bawa, GOLDT),
            ("Satu urusan", None, (5.0, 2.4, 0.3), t_urusan - 0.2, t_melalui + 0.6, INK), ("Pasar", "Madinah", (MK[0], MK[1] + 1.0, 1.3), t_main - 0.6, t_tiba - 0.2, INK),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_ziarah + 0.8, 999, GOLDT)],
    caps=[(T2 + 0.2, t_anas - 0.2, [("Rasulullah ", GOLDT), ("tiba di Madinah", INK)]), (t_abu - 0.1, t_cerdik - 0.6, [("Abu Talhah ", GOLDT), ("membawanya", INK)]),
          (t_cerdik - 0.5, t_biar - 0.2, [("\u201cAnas budak ", INK), ("yang cerdik\u201d", GOLDT)]), (t_biar - 0.1, T3 - 0.2, [("\u201cBiarlah dia ", INK), ("berkhidmat\u201d", GRN)]),
          (T3 + 0.2, t_melalui - 0.2, [("Disuruh ke ", INK), ("satu urusan", GOLDT)]), (t_main - 0.5, t_tiba - 0.2, [("Kanak-kanak bermain ", INK), ("di pasar", GOLDT)]),
          (t_tiba - 0.1, t_toleh - 0.2, [("Dipegang ", INK), ("dari belakang", REDT)]), (t_toleh - 0.1, t_wahai - 0.2, [("Baginda ", GOLDT), ("sedang ketawa", GRN)]),
          (t_wahai - 0.1, T4 - 0.2, [("\u201cWahai Unais, ", GOLDT), ("sudahkah engkau pergi?\u201d", INK)]),
          (T4 + 0.2, t_dan - 0.2, [("Tidak pernah berkata ", INK), ("\u201cah\u201d", GOLDT)]), (t_dan - 0.1, t_hadis - 0.2, [("Tidak pernah bertanya ", INK), ("\u201ckenapa?\u201d", GOLDT)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_ingat - 0.1, t_peng - 0.2, [("Ingatlah ", INK), ("akhlak Baginda", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Didiklah ", GRN), ("dengan sabar", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Didiklah dengan sabar", white=[t_ziarah - 0.6],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_tengkuk, 0.4]], "ticks": [t_main - 0.6 + 0.24 * k for k in range(6)], "riser_end": t_tiba, "shimmer": t_ketawa, "pop": [t_follow, t_untuk]}))
