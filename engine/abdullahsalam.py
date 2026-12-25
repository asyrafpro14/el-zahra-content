# Sirah: Abdullah bin Salam dan ucapan pertama di Madinah (Jami' at-Tirmizi 2485). TANPA manusia: Rasulullah, Abdullah bin Salam dan orang ramai
# TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, wajah, bayang atau cahaya penanda). Ayat tentang wajah Baginda hanya sebagai kapsyen.
# Catatan Zaid 24 Dis: penutup kekal "Hadis riwayat Tirmizi"; JANGAN tulis "tiga pesanan sahaja" pada skrin; jangan tulis nombor hadis.
# Masjid Nabawi belum dibina ketika Baginda tiba, jadi babak 1 hingga 4 hanya menunjukkan kebun kurma dan rumah Madinah (ilustrasi); masjid hari ini di penutup.
from madlib import *
random.seed(2485)
SC = [["Wajah ini bukan wajah", "seorang pendusta.", "Itulah kata Abdullah bin Salam."],
      ["Ketika Rasulullah tiba di Madinah,", "orang ramai bergegas menemui Baginda.", "Abdullah bin Salam turut datang", "untuk melihat."],
      ["Katanya: apabila aku melihat wajah Baginda,", "aku tahu,", "itu bukan wajah seorang pendusta."],
      ["Perkara pertama yang Baginda ucapkan ialah:", "sebarkan salam,", "berilah makan,", "dan solatlah ketika manusia sedang tidur,", "nescaya kamu masuk syurga dengan sejahtera.", "Hadis riwayat Tirmizi."],
      ["Di Madinah nanti,", "amalkan tiga pesanan ini.", "Pengajarannya: mulakan dengan salam.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abdullah-bin-salam.json")); T1, T2, T3, T4, T5 = S.TS
t_seorang = S.t("seorang"); t_itulah = S.t("Itulah")
t_tiba = S.t("tiba", 1); t_orang = S.t("orang", 1); t_abd = S.t("Abdullah", 1); t_untuk1 = S.t("untuk", 1)
t_katanya = S.t("Katanya", 2); t_tahu = S.t("tahu", 2); t_itu = S.t("itu", 2)
t_perkara = S.t("Perkara", 3); t_sebar = S.t("sebarkan", 3); t_beri = S.t("berilah", 3); t_solat = S.t("solatlah", 3); t_nescaya = S.t("nescaya", 3); t_hadis = S.t("Hadis", 3)
t_amal = S.t("amalkan", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
GROVE = [(random.uniform(-6.5, 6.5), random.uniform(-5.5, 5.5), random.uniform(1.3, 2.1), [random.uniform(0.7, 1.0) for _ in range(7)], random.uniform(0.9, 1.1)) for _ in range(46)]
GROVE = [g for g in GROVE if math.hypot(g[0] - 0.4, g[1] + 0.2) > 1.9]     # kawasan lapang kecil di tengah kebun (tikar hidangan, pelita)
FD = (0.0, 0.0); LP = (0.95, -0.35); MAT = (1.0, 0.45)
OUTP = [[(-3.0, -8.6), (-3.6, -12.0), (-2.6, -16.0), (-1.2, -20.5)], [(1.2, -8.8), (0.9, -12.5), (0.2, -16.5), (-0.4, -20.5)], [(5.6, -8.2), (4.6, -12.0), (2.6, -16.4), (0.6, -20.5)], [(-7.4, -6.6), (-6.4, -11.4), (-4.0, -16.4), (-1.9, -20.5)]]
LINK = [[(-9.0, 4.0), (-7.2, 7.6), (-3.4, 9.6)], [(-3.4, 9.6), (1.2, 10.4), (5.4, 8.6)], [(5.4, 8.6), (8.6, 5.0), (9.4, 0.6)], [(-9.0, 4.0), (-9.6, -0.6), (-8.0, -4.6)], [(9.4, 0.6), (8.4, -4.0), (5.6, -7.6)]]
def build(): return base_scene(hgt, col, palms=64, houses=120, hole=8.2, clear=[(0, -15, 5.2)])
def gpalm(d, x, y, hh, L, tone, v):
    d.box(x, y, 0, 0.14, 0.14, hh * v, (104, 76, 54))
    for k in range(7):
        a = 6.283 * k / 7; Ln = L[k] * v; w_ = 0.2
        d.tri((x + w_ * math.cos(a + 1.57), y + w_ * math.sin(a + 1.57), hh * v), (x - w_ * math.cos(a + 1.57), y - w_ * math.sin(a + 1.57), hh * v), (x + Ln * math.cos(a), y + Ln * math.sin(a), hh * v - 0.28), (52, 134 * tone, 78), ds=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    for x, y, hh, L, tone in GROVE: gpalm(d, x, y, hh, L, tone, old)
    if T2 < t < T3 + 0.8:                                                      # laluan bertitik keluar dari rumah-rumah (tiada apa-apa yang berjalan di atasnya)
        for k, P in enumerate(OUTP): dots(d, P, smooth((t - t_orang + 0.2 - 0.25 * k) / max(1.5, T3 - t_orang - 0.6)), hgt, step=0.6, size=0.32)
    if t_sebar - 0.2 < t < t_beri + 0.9:                                       # "sebarkan salam": laluan bertitik dari rumah ke rumah
        for k, P in enumerate(LINK): dots(d, P, smooth((t - t_sebar + 0.1 - 0.12 * k) / 1.3), hgt, step=0.6, size=0.34, col=(120, 226, 160))
    fv = ease((t - t_beri + 0.3) / 0.5) * old
    if fv > 0.03:                                                              # "berilah makan": tikar dan dulang kurma
        d.box(FD[0], FD[1], 0.02, 1.1 * fv, 0.8 * fv, 0.025, (176, 58, 44), top=(190, 74, 58))
        for k in range(8):
            a = 6.283 * k / 8; d.box(FD[0] + 0.15 * math.cos(a), FD[1] + 0.15 * math.sin(a), 0.045, 0.12 * fv, 0.05, 0.09 * fv, (132, 92, 58), top=(156, 112, 72), rot=a + 1.571)
        d.pyramid(FD[0], FD[1], 0.1 * fv, 0.13 * fv, 0.07, (96, 58, 36), n=8)
    lv = ease((t - t_solat + 0.3) / 0.5) * old
    if lv > 0.03:                                                              # "solatlah ketika manusia sedang tidur": tikar kosong dan pelita, waktu malam
        d.box(MAT[0], MAT[1], 0.02, 0.55 * lv, 1.0 * lv, 0.02, (58, 110, 86), top=(70, 128, 100), emit=True)
        d.box(LP[0], LP[1], 0, 0.14, 0.14, 0.3 * lv, (120, 90, 62)); d.box(LP[0], LP[1], 0.3 * lv, 0.18, 0.18, 0.05, (150, 112, 72))
        if t < t_nescaya + 1.2: d.pyramid(LP[0], LP[1], 0.35, 0.06, 0.15 + 0.02 * math.sin(t * 13), (255, 196, 90), n=6, emit=True); glows.append((LP[0], LP[1], 0.45, 0.8 + 0.1 * math.sin(t * 9)))
    return d, glows
CZ = (0.3, 0.1, 0.2)
K = [(0.0, (-9.5, -15.0, 3.2), (0, 0, 2.6)), (T2 - 0.2, (-8.6, -14.0, 3.6), (0, 0, 2.8)),
     (T2 + 1.4, (-3.0, -34.0, 15.0), (0, -6, 0.5)), (t_orang, (-2.0, -33.0, 14.0), (0, -8, 0.5)), (t_abd, (1.5, -31.0, 11.0), (0, -11, 0.4)), (T3 - 0.2, (3.0, -30.0, 9.5), (0, -12, 0.4)),
     (T3 + 1.5, (6.0, -19.0, 4.2), (0, 0, 5.2)), (t_tahu, (5.0, -17.5, 4.0), (0, 0, 6.0)), (T4 - 0.2, (4.0, -16.5, 3.8), (0, 0, 6.6)),
     (T4 + 1.3, (-16.0, 20.0, 15.0), (0, 1.5, 0.2)), (t_sebar + 1.0, (-14.5, 21.0, 16.0), (0, 1.5, 0.2)), (t_beri - 0.1, (-13.0, 20.0, 14.0), (0, 1.2, 0.2)),
     (t_beri + 1.0, (-1.7, 2.9, 1.7), CZ), (t_solat, (-1.4, 3.1, 1.6), CZ), (t_solat + 1.4, (-1.0, 3.3, 1.75), (0.7, 0.1, 0.2)), (t_nescaya, (-0.8, 3.5, 1.9), (0.7, 0.1, 0.2)),
     (t_nescaya + 1.6, (-10.0, 14.0, 8.0), (0, 0, 2.2)), (T5 - 0.3, (-12.0, 17.0, 9.5), (0, 0, 2.6)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T4: return pmix("day", "dawn", (t - T3) / 1.5)
    if t < t_solat: return pmix("dawn", "day", (t - T4) / 1.5)
    if t < t_nescaya: return pmix("day", "night", (t - t_solat + 0.3) / 0.9)
    if t < T5: return pmix("night", "dawn", (t - t_nescaya) / 1.6)
    return pmix("dawn", "day", (t - T5) / 1.2)
def overlay(base, d, t, proj):
    if t_sebar - 0.2 < t < T5 - 0.2:   # tiga pesanan terkumpul sebagai pil kecil bernombor (lafaz skrip sahaja)
        a = clamp((T5 - 0.2 - t) / 0.3)
        for k, (t0, txt) in enumerate(((t_sebar, "1  Sebarkan salam"), (t_beri, "2  Berilah makan"), (t_solat, "3  Solat ketika manusia tidur"))):
            if t >= t0 + 0.9: paste(base, pill(((txt, GRN),), 34, pad=(28, 14)), W / 2, 452 + 72 * k, a * ease((t - t0 - 0.9) / 0.3), 1.0)
run(dict(S=S, tag="abs", out=os.environ.get("OUT", "abdullahsalam.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("\u201cBukan wajah ", INK), ("seorang pendusta\u201d", GOLDT)], 330), (t_itulah - 0.1, [("Kata ", INK), ("Abdullah bin Salam", GOLDT)], 462)],
    labels=[("Madinah", None, (0, 0, 3.2), T2 + 1.3, t_abd - 0.2, GOLDT), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.0, 999, GOLDT)],
    caps=[(T2 + 0.2, t_orang - 0.2, [("Rasulullah ", INK), ("tiba di Madinah", GOLDT)]), (t_orang - 0.1, t_abd - 0.2, [("Orang ramai ", INK), ("bergegas", GOLDT)]),
          (t_abd - 0.1, T3 - 0.2, [("Abdullah bin Salam ", GOLDT), ("turut datang", INK)]),
          (T3 + 0.3, t_tahu - 0.2, [("Katanya:", INK)]), (t_tahu - 0.1, T4 - 0.2, [("\u201cItu bukan wajah ", INK), ("seorang pendusta\u201d", GOLDT)]),
          (T4 + 0.2, t_sebar - 0.2, [("Perkara pertama ", GOLDT), ("yang Baginda ucapkan", INK)]),
          (t_sebar - 0.1, t_sebar + 0.8, [("Sebarkan ", INK), ("salam", GRN)]), (t_beri - 0.1, t_beri + 0.8, [("Berilah ", INK), ("makan", GRN)]), (t_solat - 0.1, t_solat + 0.8, [("Solat ketika ", INK), ("manusia tidur", GRN)]),
          (t_nescaya - 0.1, t_hadis - 0.2, [("Masuk syurga ", GOLDT), ("dengan sejahtera", INK)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Tirmizi", GOLDT)]),
          (T5 + 0.3, t_peng - 0.2, [("Amalkan ", INK), ("tiga pesanan ini", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Mulakan ", GRN), ("dengan salam", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Mulakan dengan salam", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4]], "ticks": [t_sebar, t_beri, t_solat], "riser_end": t_tahu, "shimmer": t_nescaya, "pop": [t_follow, t_untuk]}))
