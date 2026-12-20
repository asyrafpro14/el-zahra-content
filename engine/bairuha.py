# Sirah: Abu Talhah dan kebun Bairuha (HR Bukhari 1461, Muslim 998). TANPA manusia: Rasulullah, Abu Talhah dan kerabat TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Kebun, telaga, laluan bertitik dan garisan pembahagian sahaja.
# Bairuha diletakkan di utara masjid, menghadap masjid (ilustrasi, bukan skala sebenar).
from madlib import *
random.seed(92)
SC = [["Kebun yang paling disayanginya,", "disedekahkan kerana satu ayat."],
      ["Inilah kisah Abu Talhah,", "orang Ansar yang paling banyak", "kebun kurma di Madinah."],
      ["Kebun kesayangannya bernama Bairuha,", "menghadap masjid.", "Rasulullah biasa masuk ke kebun itu,", "dan minum airnya."],
      ["Lalu turun ayat:", "kamu tidak akan mencapai kebajikan,", "sehingga kamu membelanjakan sebahagian", "daripada apa yang kamu sayangi."],
      ["Abu Talhah datang kepada Baginda,", "dan menyedekahkan Bairuha kerana Allah.", "Baginda bersabda:", "itulah harta yang menguntungkan.", "Atas cadangan Baginda,", "Abu Talhah membahagikannya", "kepada kerabat dan sepupunya.", "Hadis riwayat Bukhari dan Muslim."],
      ["Hari ini, jemaah solat di Masjid Nabawi,", "masjid yang dihadap kebun itu.", "Pengajarannya: beri daripada apa yang kita sayang.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-talhah.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_sedekah0 = S.t("disedekahkan"); t_ansar = S.t("Ansar", 1); t_banyak = S.t("banyak", 1)
t_bairuha = S.t("Bairuha", 2); t_hadap = S.t("menghadap", 2); t_biasa = S.t("biasa", 2); t_minum = S.t("minum", 2)
t_kamu = S.t("kamu", 3); t_sebahagian = S.t("sebahagian", 3); t_apa = S.t("apa", 3); t_sehingga = S.t("sehingga", 3); t_sayangi = S.t("sayangi", 3)
t_datang = S.t("datang", 4); t_sedekah = S.t("menyedekahkan", 4); t_sabda = S.t("bersabda", 4); t_itulah = S.t("itulah", 4); t_atas = S.t("Atas", 4); t_bahagi = S.t("membahagikannya", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_dihadap = S.t("dihadap", 5); t_peng = S.t("Pengajarannya", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
hgt, col = mk_terrain()
GX, GY, GW, GD = 0.0, 10.6, 6.4, 4.8          # kebun Bairuha: pusat, lebar, dalam
WELL = (GX - 0.2, GY - 0.9)
PATH = [(GX, GY - GD / 2 - 0.2), (0.3, 5.4), (0.0, HYM + 0.3)]
OTHER = [(-13, 9, 4.4, 3.6), (12, 12, 4.6, 3.6), (14, -3, 4.2, 4.2), (-14, -6, 4.6, 3.8), (5, -14, 4.6, 3.6), (-6, -15, 4.0, 3.4), (-12, 19, 4.4, 3.4), (10, 22, 4.2, 3.4)]   # kebun lain di Madinah
TREES = [(GX + gx, GY + gy) for gx in (-2.5, -1.3, 1.3, 2.5) for gy in (-1.6, -0.2, 1.2)] + [(GX - 0.1, GY + 1.5), (GX + 0.2, GY + 0.3)]
def build():
    clear = [(GX, GY, 4.6), (0.3, 6.0, 1.8)] + [(x, y, max(w, dd) * 0.75) for x, y, w, dd in OTHER]
    sc = base_scene(hgt, col, palms=30, houses=95, hole=7.8, clear=clear)
    for x, y, w, dd in OTHER + [(GX, GY, GW, GD)]:
        patch(sc, hgt, lambda a, b, c: (150, 176, 104), x - w / 2, x + w / 2, y - dd / 2, y + dd / 2, m=5, lift=0.03)
    for x, y, w, dd in OTHER:
        for i in range(3):
            for j in range(3): palm(sc, hgt, x + (i - 1) * w * 0.32 + random.uniform(-0.2, 0.2), y + (j - 1) * dd * 0.32 + random.uniform(-0.2, 0.2))
    return sc
def garden(d, t, v):
    if v <= 0.03: return
    z = hgt(GX, GY); h = 0.3 * v; w = 0.16
    d.box(GX, GY + GD / 2, z, GW + w, w, h, MUD, top=MUDT); d.box(GX - GW / 2, GY, z, w, GD, h, MUD, top=MUDT); d.box(GX + GW / 2, GY, z, w, GD, h, MUD, top=MUDT)
    d.box(GX - GW / 4 - 0.4, GY - GD / 2, z, GW / 2 - 0.8, w, h, MUD, top=MUDT); d.box(GX + GW / 4 + 0.4, GY - GD / 2, z, GW / 2 - 0.8, w, h, MUD, top=MUDT)   # pintu kebun menghadap masjid
    well(d, WELL[0], WELL[1], z, 1.2 * v, t)
    g = ease((t - t_bahagi) / 0.9) if t < T6 else 0.0      # garisan pembahagian (ilustrasi; bilangan petak bukan fakta)
    if g > 0.03:
        gold = (255, 214, 120); zz = z + 0.09
        for fx in (-GW / 6, GW / 6):
            x = GX + fx; L = GD * g; d.quad((x - 0.1, GY + GD / 2, zz), (x + 0.1, GY + GD / 2, zz), (x + 0.1, GY + GD / 2 - L, zz), (x - 0.1, GY + GD / 2 - L, zz), gold, layer=1, ds=True, emit=True)
        L = GW * g; d.quad((GX - GW / 2, GY + 0.45 - 0.1, zz), (GX - GW / 2 + L, GY + 0.45 - 0.1, zz), (GX - GW / 2 + L, GY + 0.45 + 0.1, zz), (GX - GW / 2, GY + 0.45 + 0.1, zz), gold, layer=1, ds=True, emit=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T6 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T6) / 0.9)); garden(d, t, old)
    if T5 < t < T6 - 0.3: dots(d, PATH, smooth((t - t_datang + 0.2) / 1.6), hgt)
    return d, glows
for x, y in TREES: pass
_b = build
def build():
    sc = _b()
    for x, y in TREES:
        if math.hypot(x - WELL[0], y - WELL[1]) > 0.9: palm(sc, hgt, x, y)
    return sc
GC = (GX, GY, 0.4); WZ = (WELL[0], WELL[1], 0.3)
K = [(0.0, (WELL[0] - 3.6, WELL[1] + 5.4, 2.6), WZ), (T2 - 0.2, (WELL[0] - 3.0, WELL[1] + 4.6, 2.3), WZ),
     (T2 + 1.5, (-26, 34, 27), (0, 3, 0)), (T3 - 0.2, (-22, 31, 24), (0, 3, 0)),
     (T3 + 1.4, (-8.5, 22.0, 9.5), (0, 6.5, 0.3)), (t_biasa, (-7.5, 21.0, 9.0), (0, 6.5, 0.3)), (t_minum, (WELL[0] - 2.6, WELL[1] + 4.2, 2.4), WZ), (T4 - 0.2, (WELL[0] - 2.2, WELL[1] + 3.8, 2.2), WZ),
     (T4 + 1.5, (-5.0, 22.5, 6.5), (0, 8.0, 2.2)), (T5 - 0.2, (-3.5, 22.5, 6.0), (0, 8.0, 2.6)),
     (T5 + 1.3, (-9.0, 16.0, 10.5), (0, 5.2, 0.2)), (t_sabda, (-8.0, 15.0, 9.5), (0, 5.0, 0.2)), (t_atas, (-6.5, 20.5, 9.0), GC), (t_bahagi + 1.2, (-2.5, 16.5, 14.5), GC), (T6 - 0.3, (-2.2, 16.2, 14.0), GC),
     (T6 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["day"]
    if t < T4: return pmix("day", "day", 0)
    if t < T5: return pmix("day", "dawn", (t - T4) / 1.5)
    if t < T6: return pmix("dawn", "day", (t - T5) / 1.5)
    return pmix("day", "dusk", (t - T6) / 2.0)
run(dict(S=S, tag="bai", out=os.environ.get("OUT", "bairuha.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Kebun ", GRN), ("disedekahkan", GOLDT)], 330)],
    labels=[("Kebun kurma", None, (-13, 9, 2.4), T2 + 1.2, T3 - 0.3, GRN), ("Kebun kurma", None, (12, 12, 2.4), T2 + 1.5, T3 - 0.3, GRN), ("Madinah", None, (0, 0, 1.4), T2 + 1.0, T3 - 0.3, INK),
            ("Bairuha", "kebun kesayangan", (GX, GY, 2.6), t_bairuha, t_minum - 0.2, GRN), ("Masjid", None, (0, -HYM, OH + 0.2), t_hadap, t_minum - 0.2, GOLDT),
            ("Telaga", None, (WELL[0], WELL[1], 0.5), t_minum + 0.5, T4 - 0.3, INK),
            ("Masjid", None, (0, -HYM, OH + 0.2), T5 + 1.0, t_atas - 0.2, GOLDT), ("Bairuha", None, (GX, GY, 2.6), T5 + 1.0, t_atas - 0.2, GRN),
            ("Dibahagikan", "kepada kerabat dan sepupu", (GX, GY + 0.45, 0.3), t_bahagi + 0.9, T6 - 0.3, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_hari + 0.9, 999, GOLDT)],
    caps=[(T2 + 0.2, t_ansar - 0.2, [("Abu Talhah", GOLDT)]), (t_ansar - 0.1, T3 - 0.2, [("Paling banyak ", INK), ("kebun kurma", GRN)]),
          (t_biasa - 0.1, T4 - 0.2, [("Minum ", INK), ("airnya", GRN)]),
          (T4 + 0.2, t_kamu - 0.2, [("Ali Imran: ", INK), ("92", GOLDT)]), (t_kamu - 0.1, t_sehingga - 0.2, [("\u201cKamu tidak akan mencapai kebajikan,", INK)]),
          (t_sehingga - 0.1, t_sebahagian - 0.2, [("sehingga kamu membelanjakan", INK)]), (t_sebahagian - 0.1, t_apa - 0.2, [("sebahagian daripada", INK)]), (t_apa - 0.1, T5 - 0.2, [("apa yang ", INK), ("kamu sayangi\u201d", GOLDT)]),
          (T5 + 0.3, t_sedekah - 0.2, [("Datang ", INK), ("kepada Baginda", GOLDT)]), (t_sedekah - 0.1, t_sabda - 0.2, [("Bairuha ", GRN), ("disedekahkan", GOLDT)]),
          (t_itulah - 0.1, t_atas - 0.2, [("\u201cItulah harta ", INK), ("yang menguntungkan\u201d", GOLDT)]), (t_atas - 0.1, t_hadis - 0.2, [("Kepada ", INK), ("kerabat dan sepupu", GRN)]),
          (t_hadis - 0.1, T6 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (T6 + 0.3, t_peng - 0.2, [("Masjid ", INK), ("yang dihadap kebun itu", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Beri apa ", INK), ("yang kita sayang", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Beri daripada apa yang kita sayang", white=[t_sedekah],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[0.05, 0.4], [t_sedekah, 0.5]], "ticks": [t_bairuha, t_hadap, t_bahagi, t_bahagi + 0.3, t_bahagi + 0.6], "riser_end": t_sedekah, "shimmer": t_sedekah, "water": True, "pop": [t_follow, t_untuk]}))
