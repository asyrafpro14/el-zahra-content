# Sirah: Arab Badwi di dalam masjid (Sahih al-Bukhari, riwayat Anas dan Abu Hurairah). TANPA manusia: Rasulullah, Arab Badwi itu dan orang ramai
# TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda), dan TIADA gambaran perbuatan itu. Satu sudut halaman hanya ditanda dengan label;
# baldi dan air ialah objek. Catatan Zaid 24 Dis: jangan tulis nombor hadis pada skrin; penutup tidak menunjuk tempat tertentu dalam masjid hari ini; tiada hukum najis.
from madlib import *
random.seed(6025)
SC = [["Seorang lelaki kencing di dalam masjid.", "Apa yang Rasulullah lakukan?"],
      ["Seorang Arab Badwi masuk ke masjid,", "lalu kencing di satu sudutnya.", "Orang ramai menegahnya."],
      ["Tetapi Rasulullah bersabda:", "biarkan dia, jangan hentikan dia.", "Kemudian Baginda meminta sebaldi air,", "lalu dicurahkan ke tempat itu."],
      ["Sabda Baginda:", "kamu diutus untuk memudahkan,", "bukan untuk menyusahkan.", "Hadis riwayat Bukhari."],
      ["Di Masjid Nabawi nanti,", "ingat kisah ini.", "Pengajarannya: tegur dengan lembut.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-arab-badwi-di-masjid.json")); T1, T2, T3, T4, T5 = S.TS
t_apa = S.t("Apa")
t_masuk = S.t("masuk", 1); t_lalu = S.t("lalu", 1); t_satu = S.t("satu", 1); t_orang = S.t("Orang", 1); t_tegah = S.t("menegahnya", 1)
t_sabda = S.t("bersabda", 2); t_biar = S.t("biarkan", 2); t_jangan = S.t("jangan", 2); t_kemudian = S.t("Kemudian", 2); t_baldi = S.t("sebaldi", 2); t_curah = S.t("dicurahkan", 2)
t_kamu = S.t("kamu", 3); t_bukan = S.t("bukan", 3); t_hadis = S.t("Hadis", 3)
t_ingat = S.t("ingat", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
CN = (-HXM + 0.8, HYM - 0.8)            # satu sudut halaman (ilustrasi; hadis hanya menyebut "satu sudut masjid")
BK = (CN[0] + 0.95, CN[1] - 0.55)       # baldi
DOOR = [(0.0, HYM + 2.6), (0.0, HYM + 0.9), (-0.5, HYM - 0.3)]   # laluan bertitik ke pintu utara: "masuk ke masjid" (tiada apa-apa yang berjalan di atasnya)
def build(): return base_scene(hgt, col, palms=64, houses=105, hole=8.0, clear=[(0, 5.0, 2.2)])
def bucket(d, x, y, z, v):
    for k in range(8):
        a = 6.283 * k / 8; d.box(x + 0.15 * math.cos(a), y + 0.15 * math.sin(a), z, 0.125 * v, 0.05, 0.26 * v, (132, 96, 62), top=(160, 120, 80), rot=a + 1.571)
    d.pyramid(x, y, z + 0.2 * v, 0.13 * v, 0.001, (70, 150, 190), n=8, ds=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    if T2 < t < T3: dots(d, DOOR, smooth((t - t_masuk + 0.3) / 1.2), hgt, step=0.4, size=0.2)
    d.quad((CN[0] - 0.5, CN[1] - 0.5, 0.02), (CN[0] + 0.5, CN[1] - 0.5, 0.02), (CN[0] + 0.5, CN[1] + 0.5, 0.02), (CN[0] - 0.5, CN[1] + 0.5, 0.02), (226, 200, 154), layer=1, ds=True)
    bv = ease((t - t_baldi + 0.3) / 0.45) * old * (1 - smooth((t - T4 - 0.2) / 0.8))   # baldi dan air hilang selepas babak 3
    if bv > 0.03:
        u = smooth((t - t_curah + 0.1) / 0.5) * (1 - smooth((t - t_curah - 1.7) / 0.5)); bx, by, bz = lerp(BK[0], CN[0] + 0.34, u), lerp(BK[1], CN[1] - 0.1, u), 0.42 * u
        bucket(d, bx, by, bz, bv)
        if t_curah + 0.35 < t < t_curah + 1.75: d.box(bx - 0.2, by + 0.05, 0.03, 0.07, 0.07, max(0.02, bz + 0.12), (120, 190, 226), emit=True)       # air dicurahkan
        wv = ease((t - t_curah - 0.45) / 1.3) * (1 - smooth((t - T4 - 0.2) / 0.8))
        if wv > 0.02: d.pyramid(CN[0], CN[1], 0.03, (0.14 + 0.44 * wv) * old, 0.001, (96, 170, 206), n=10, ds=True); d.pyramid(CN[0] + 0.05, CN[1], 0.035, (0.06 + 0.24 * wv) * old, 0.001, (150, 206, 226), n=8, ds=True)
    return d, glows
CY = (-0.4, 0.5, 0.05); CZ = (CN[0] + 0.15, CN[1] - 0.1, 0.1)
K = [(0.0, (-7.6, 10.6, 6.4), (0, 0.2, 0.3)), (T2 - 0.2, (-6.6, 9.6, 5.8), (0, 0.2, 0.3)),
     (T2 + 1.3, (-2.6, 10.4, 6.6), (0, 1.4, 0.2)), (t_lalu - 0.2, (-2.0, 9.6, 6.0), (-0.4, 1.2, 0.2)), (t_satu + 0.6, (1.9, -0.2, 3.4), CZ), (T3 - 0.2, (1.6, -0.1, 3.1), CZ),
     (T3 + 1.3, (-4.8, 6.6, 5.2), CY), (t_jangan, (-4.2, 6.9, 4.8), CY), (t_kemudian + 0.2, (-3.8, 6.6, 4.4), CY), (t_baldi + 0.7, (1.0, -0.8, 2.3), CZ), (T4 - 0.2, (0.8, -0.6, 2.1), CZ),
     (T4 + 1.5, (-8.5, 12.0, 7.0), (0, 0, 0.3)), (t_hadis, (-9.6, 13.6, 8.0), (0, 0, 0.3)), (T5 - 0.3, (-10.2, 14.6, 8.6), (0, 0, 0.3)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return pmix("dawn", "day", (t - T2 + 1.2) / 1.2)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("day", "dusk", (t - T4) / 2.5)
    return pmix("dusk", "day", (t - T5) / 1.2)
run(dict(S=S, tag="bdw", out=os.environ.get("OUT", "badwi.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Kencing ", REDT), ("di dalam masjid?", INK)], 330), (t_apa - 0.1, [("Apa yang Rasulullah ", INK), ("lakukan?", GOLDT)], 462)],
    labels=[("Masjid Nabawi", "zaman Rasulullah", (0, -HYM, OH + 0.3), T2 + 1.2, t_lalu - 0.3, GOLDT), ("Satu sudut masjid", None, (CN[0], CN[1], 0.2), t_satu + 1.0, T3 - 0.3, INK),
            ("Sebaldi air", None, (BK[0], BK[1], 0.45), t_baldi + 1.0, t_curah + 0.1, INK), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.0, 999, GOLDT)],
    caps=[(T2 + 0.2, t_lalu - 0.2, [("Seorang ", INK), ("Arab Badwi", GOLDT)]), (t_lalu - 0.1, t_orang - 0.2, [("Di ", INK), ("satu sudut masjid", GOLDT)]),
          (t_orang - 0.1, T3 - 0.2, [("Orang ramai ", INK), ("menegahnya", REDT)]),
          (T3 + 0.2, t_biar - 0.2, [("Tetapi ", INK), ("Rasulullah bersabda:", GOLDT)]), (t_biar - 0.1, t_kemudian - 0.2, [("\u201cBiarkan dia, ", GRN), ("jangan hentikan dia\u201d", INK)]),
          (t_kemudian + 0.3, t_curah - 0.2, [("Baginda meminta ", INK), ("sebaldi air", GOLDT)]), (t_curah - 0.1, T4 - 0.2, [("Dicurahkan ", GRN), ("ke tempat itu", INK)]),
          (T4 + 0.2, t_kamu - 0.2, [("Sabda Baginda:", INK)]), (t_kamu - 0.1, t_bukan - 0.2, [("\u201cKamu diutus ", INK), ("untuk memudahkan,", GRN)]),
          (t_bukan - 0.1, t_hadis - 0.2, [("bukan untuk ", INK), ("menyusahkan\u201d", REDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (T5 + 0.3, t_peng - 0.2, [("Ingat ", INK), ("kisah ini", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Tegur ", GRN), ("dengan lembut", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Tegur dengan lembut", white=[T5 + 0.1], red=[t_tegah],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_tegah, 0.45]], "ticks": [t_baldi, t_curah], "riser_end": t_biar, "shimmer": t_kamu, "pop": [t_follow, t_untuk]}))
