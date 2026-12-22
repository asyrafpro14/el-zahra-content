# Sirah: Bilal dan bunyi selipar di syurga (HR Bukhari 1149, Muslim 2458). TANPA manusia: Rasulullah dan Bilal TIDAK digambarkan dalam apa-apa bentuk.
# SYURGA TIDAK digambarkan (hanya langit dan teks). TIADA tapak kaki atau selipar pada skrin. Masjid awal, bekas air wuduk (objek) dan sejadah kosong sahaja.
# Bilangan rakaat TIDAK dipapar (tiada dalam matan). Lafaz "sekadar yang ditetapkan untukku" JANGAN ditukar.
from madlib import *
random.seed(1149)
SC = [["Rasulullah mendengar bunyi tapak kaki seorang sahabat,", "di syurga."],
      ["Sahabat itu ialah Bilal bin Rabah.", "Pada waktu solat Subuh,", "Baginda bertanya:", "wahai Bilal,", "ceritakan kepadaku amalan", "yang paling engkau harapkan dalam Islam,", "kerana aku mendengar bunyi seliparmu", "di hadapanku, di syurga."],
      ["Jawab Bilal:", "setiap kali aku berwuduk,", "pada waktu malam atau siang,", "aku akan bersolat dengan wuduk itu,", "sekadar yang ditetapkan untukku.", "Hadis riwayat Bukhari dan Muslim."],
      ["Ketika di Masjid Nabawi,", "cubalah amalan ini:", "selepas berwuduk,", "tunaikan solat sunat."],
      ["Pengajarannya: amalan kecil yang berterusan,", "besar nilainya.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-bilal-tapak-kaki-di-syurga.json")); T1, T2, T3, T4, T5 = S.TS
t_di0 = S.t("di"); t_bilal = S.t("Bilal", 1); t_subuh = S.t("Subuh", 1); t_tanya = S.t("bertanya", 1); t_cerita = S.t("ceritakan", 1); t_harap = S.t("harapkan", 1); t_kerana = S.t("kerana", 1); t_hadapan = S.t("hadapanku", 1)
t_setiap = S.t("setiap", 2); t_wuduk = S.t("berwuduk", 2); t_malam = S.t("malam", 2); t_siang = S.t("siang", 2); t_solat = S.t("bersolat", 2); t_sekadar = S.t("sekadar", 2); t_hadis = S.t("Hadis", 2)
t_cuba = S.t("cubalah", 3); t_selepas = S.t("selepas", 3); t_tunai = S.t("tunaikan", 3)
t_peng = S.t("Pengajarannya", 4); t_besar = S.t("besar", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
WU = (-0.2, HYM + 1.9)                 # bekas air wuduk di luar pintu utara (ilustrasi)
MAT = (-0.6, 0.55)                     # sejadah kosong di halaman, menghadap selatan (kiblat dari Madinah)
def build(): return base_scene(hgt, col, palms=64, houses=105, hole=8.0, clear=[(WU[0], WU[1], 1.8)])
def jar(d, x, y, t, v=1.0):
    for k in range(8):
        a = 6.283 * k / 8; d.box(x + 0.3 * math.cos(a), y + 0.3 * math.sin(a), 0.0, 0.25, 0.1, 0.42 * v, (156, 108, 72), top=(180, 128, 88), rot=a + 1.571)
    d.pyramid(x, y, 0.36 * v, 0.26, 0.001, (70, 150, 190), n=8, ds=True)
    if t >= 0: r = 0.06 + 0.2 * ((t * 0.9) % 1.0); d.pyramid(x, y, 0.37 * v, r, 0.001, (170, 220, 236), n=8, ds=True, emit=True)
def mat(d, a):
    if a <= 0.03: return
    d.box(MAT[0], MAT[1], 0.02, 0.5 * a, 0.9 * a, 0.03, (40, 128, 86), top=(52, 150, 100), emit=True); d.box(MAT[0], MAT[1] - 0.32 * a, 0.025, 0.3 * a, 0.16 * a, 0.03, (212, 170, 70), emit=True)   # hujung berhias di sisi kiblat (selatan)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T4 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T4) / 0.9))
    if old <= 0.03: return d, glows
    rip = t if (t_wuduk - 0.4 < t < t_solat) else -1
    jar(d, WU[0], WU[1], rip, old)
    if rip >= 0: glows.append((WU[0], WU[1], 0.45, 0.45))
    a = ease((t - t_solat + 0.2) / 0.5); mat(d, a)
    if a > 0.5: glows.append((MAT[0], MAT[1], 0.15, 0.5 + 0.08 * math.sin(t * 4)))
    return d, glows
MZ = (0, 0.3, 0.3); WZ = (WU[0], WU[1], 0.3)
K = [(0.0, (-11, 17, 5.0), (0, 0, 3.2)), (T2 - 0.2, (-10, 15.5, 4.6), (0, 0, 2.6)),
     (T2 + 1.4, (-8.5, 12.0, 6.4), MZ), (t_subuh, (-7.8, 11.0, 5.8), MZ), (t_cerita, (-6.6, 9.4, 5.0), MZ), (t_kerana, (-6.0, 8.6, 4.4), (0, 0.2, 0.6)), (T3 - 0.2, (-7.5, 10.5, 4.2), (0, 0, 2.6)),
     (t_setiap + 1.2, (WU[0] - 2.4, WU[1] + 3.6, 2.2), WZ), (t_malam, (WU[0] - 2.1, WU[1] + 3.2, 2.0), WZ), (t_solat + 0.8, (-4.2, 5.6, 3.6), (MAT[0], MAT[1], 0.1)), (t_hadis, (-3.8, 5.0, 3.2), (MAT[0], MAT[1], 0.1)), (T4 - 0.3, (-4.4, 5.8, 3.8), (MAT[0], MAT[1], 0.1)),
     (T4 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (T5, (-21, 25.5, 17), (0, 0, 1.7)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["night"]
    if t < T3: return pmix("night", "dawn", (t - T2) / 4.0)
    if t < t_solat: return pmix("dawn", "night", smooth((t - t_malam + 0.4) / 0.8) * (1 - smooth((t - t_siang + 0.3) / 0.8))) if t > t_malam - 0.4 else PAL["dawn"]
    if t < T4: return pmix("dawn", "day", (t - t_solat) / 2.0)
    return PAL["day"]
run(dict(S=S, tag="bll", out=os.environ.get("OUT", "bilal.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Bunyi ", INK), ("tapak kaki", GOLDT)], 330), (t_di0 - 0.1, [("di ", INK), ("syurga", GOLDT)], 462)],
    labels=[("Masjid Nabawi", "zaman Rasulullah", (0, 0, 1.3), T2 + 1.2, t_tanya, GOLDT), ("Bekas air", "untuk berwuduk", (WU[0], WU[1], 0.7), t_wuduk - 0.3, t_solat - 0.3, INK),
            ("Sejadah", None, (MAT[0], MAT[1], 0.3), t_solat + 0.6, t_hadis - 0.2, GRN), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T4 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_subuh - 0.5, [("Bilal ", GOLDT), ("bin Rabah", INK)]), (t_subuh - 0.4, t_tanya - 0.2, [("Waktu ", INK), ("solat Subuh", GOLDT)]),
          (t_cerita - 0.1, t_kerana - 0.2, [("\u201cAmalan yang paling ", INK), ("engkau harapkan\u201d", GOLDT)]), (t_kerana - 0.1, T3 - 0.2, [("\u201cBunyi seliparmu, ", INK), ("di syurga\u201d", GOLDT)]),
          (T3 + 0.2, t_malam - 0.2, [("Setiap kali ", INK), ("berwuduk", GOLDT)]), (t_malam - 0.1, t_solat - 0.2, [("Malam ", INK), ("atau siang", GOLDT)]),
          (t_solat - 0.1, t_sekadar - 0.2, [("Bersolat ", GRN), ("dengan wuduk itu", INK)]), (t_sekadar - 0.1, t_hadis - 0.2, [("Sekadar yang ", INK), ("ditetapkan untukku", GOLDT)]),
          (t_hadis - 0.1, T4 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_selepas - 0.1, T5 - 0.2, [("Selepas berwuduk, ", INK), ("solat sunat", GRN)]), (t_peng + 0.2, t_follow - 0.2, [("Kecil tetapi ", INK), ("berterusan", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Amalan kecil yang berterusan, besar nilainya", white=[T4 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4]], "ticks": [t_wuduk, t_solat], "riser_end": t_hadapan, "shimmer": t_solat, "water": True, "pop": [t_follow, t_untuk]}))
