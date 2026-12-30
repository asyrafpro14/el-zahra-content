# Sirah: Hanzalah, "sesaat dan sesaat" (Sahih Muslim 2750; Hanzalah al-Usayyidi, penulis Rasulullah. BUKAN Hanzalah bin Abi Amir).
# TANPA manusia: Rasulullah, Abu Bakar dan Hanzalah TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok, laluan atau cahaya penanda).
# Syarat Zaid 29 Dis: malaikat TIDAK digambarkan dalam apa-apa bentuk; kad "HR Muslim" tanpa nombor; tiada tempat dinamakan selain "Madinah (ilustrasi)";
# pengajaran "iman ada pasang surutnya" ialah rumusan, TIDAK ditulis sebagai sabda; sabda dikekalkan dengan "dan dalam zikir". Teks skrin ikut lafaz skrip.
from halaman import *
random.seed(2750)
SC = [["Seorang sahabat berkata", "tentang dirinya:", "Hanzalah telah munafik."],
      ["Hanzalah ialah salah seorang", "penulis Rasulullah.", "Abu Bakar bertemu dengannya,", "lalu berkata:", "Maha Suci Allah,", "apa yang engkau katakan?"],
      ["Jawab Hanzalah:", "di sisi Rasulullah,", "kami diingatkan", "tentang neraka dan syurga,", "seolah-olah kami melihatnya.", "Apabila pulang kepada keluarga", "dan urusan harian,",
       "banyak yang kami lupa.", "Kata Abu Bakar:", "kami juga begitu."],
      ["Mereka berdua menemui Rasulullah.", "Sabda Baginda:", "jika kamu kekal", "seperti ketika bersamaku", "dan dalam zikir,", "malaikat akan berjabat tangan", "dengan kamu.",
       "Tetapi wahai Hanzalah,", "sesaat dan sesaat."],
      ["Hadis riwayat Muslim.", "Pengajarannya: iman ada", "pasang surutnya.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-hanzalah-sesaat-dan-sesaat.json")); T1, T2, T3, T4, T5 = S.TS
t_hz = S.t("Hanzalah")
t_penulis = S.t("penulis", 1); t_abu = S.t("Abu", 1); t_lalu = S.t("lalu", 1); t_maha = S.t("Maha", 1); t_apa = S.t("apa", 1)
t_disisi = S.t("di", 2); t_ingat = S.t("kami", 2); t_seolah = S.t("seolah-olah", 2); t_pulang = S.t("Apabila", 2); t_urusan = S.t("urusan", 2); t_banyak = S.t("banyak", 2); t_kata = S.t("Kata", 2); t_juga = S.t("kami", 2, 3)
t_sabda = S.t("Sabda", 3); t_jika = S.t("jika", 3); t_seperti = S.t("seperti", 3); t_zikir = S.t("dan", 3); t_mal = S.t("malaikat", 3); t_dengan = S.t("dengan", 3); t_tetapi = S.t("Tetapi", 3); t_sesaat = S.t("sesaat", 3)
t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.0); DK = (HS[0] - 0.5, HS[1] + 2.1); ZH = hgt(*HS) - 0.05
MK = (5.6, 7.6)                        # pasar kecil (ilustrasi) untuk "urusan harian"
STALLS = [(MK[0] - 1.5, MK[1] + 0.6), (MK[0], MK[1] - 0.5), (MK[0] + 1.5, MK[1] + 0.7), (MK[0] - 0.3, MK[1] + 1.9)]
def build(): return base_scene(hgt, col, palms=64, houses=100, hole=8.0, clear=[(HS[0], HS[1] + 0.9, 3.4), (MK[0], MK[1] + 0.6, 3.0)])
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    house(d, hgt, HS, old); desk(d, DK[0], DK[1], ZH, old)
    for k, (x, y) in enumerate(STALLS): stall(d, hgt, x, y, old, k)
    return d, glows
DZ = (DK[0], DK[1], ZH + 0.2); HZ = (HS[0], HS[1] + 1.0, 0.6); MZ = (0, 0, 0.6); KZ = (MK[0], MK[1] + 0.6, 0.5)
K = [(0.0, (-15, 21, 11), (-1.5, 3, 0.8)), (T2 - 0.2, (-13, 19, 9.5), (-2.5, 4, 0.8)),
     (T2 + 1.4, (DK[0] - 1.6, DK[1] + 2.4, 1.3), DZ), (t_abu - 0.2, (DK[0] - 1.2, DK[1] + 2.0, 1.05), DZ),
     (t_abu + 1.4, (HS[0] - 5.5, HS[1] + 9.5, 5.5), HZ), (T3 - 0.2, (HS[0] - 4.6, HS[1] + 8.4, 4.6), HZ),
     (t_disisi + 1.6, (-7.5, 9.5, 4.6), MZ), (t_pulang - 0.2, (-6.2, 8.2, 3.6), MZ),
     (t_pulang + 1.6, (MK[0] - 4.2, MK[1] + 7.0, 3.6), KZ), (t_banyak, (MK[0] - 3.0, MK[1] + 5.6, 2.6), KZ), (T4 - 0.2, (MK[0] - 2.2, MK[1] + 6.2, 3.0), KZ),
     (T4 + 1.8, (-8.5, 10.5, 5.4), MZ), (t_mal, (-7.0, 9.0, 4.2), MZ), (t_tetapi, (-5.6, 8.4, 3.4), MZ), (T5 - 0.3, (-9, 12, 6.5), MZ),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("day", "dusk", (t - T4) / 3.0)
    return pmix("dusk", "day", (t - T5) / 1.2)
Q0, Q1 = "\u201c", "\u201d"
run(dict(S=S, tag="hz", out=os.environ.get("OUT", "hanzalah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Seorang sahabat ", GOLDT), ("berkata", INK)], 330), (t_hz - 0.1, [(Q0 + "Hanzalah telah ", INK), ("munafik" + Q1, REDT)], 462)],
    labels=[("Madinah", "ilustrasi", (HS[0], HS[1], 1.6), t_abu + 1.0, T3 - 0.3, INK),
            ("Pena dan lembaran", None, (DK[0], DK[1], ZH + 0.35), T2 + 1.6, t_abu - 0.4, GOLDT),
            ("Urusan harian", "ilustrasi", (MK[0], MK[1] + 0.6, 1.5), t_urusan, t_kata - 0.3, INK),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_abu - 0.2, [("Penulis ", GOLDT), ("Rasulullah", INK)]), (t_abu - 0.1, t_maha - 0.2, [("Abu Bakar ", GOLDT), ("bertemu dengannya", INK)]),
          (t_maha - 0.1, T3 - 0.2, [(Q0 + "Apa yang ", INK), ("engkau katakan?" + Q1, GOLDT)]),
          (t_disisi - 0.1, t_ingat - 0.2, [("Di sisi ", INK), ("Rasulullah", GOLDT)]), (t_ingat - 0.1, t_seolah - 0.2, [("Diingatkan: ", INK), ("neraka dan syurga", GOLDT)]),
          (t_seolah - 0.1, t_pulang - 0.2, [("Seolah-olah ", INK), ("melihatnya", GOLDT)]), (t_pulang - 0.1, t_banyak - 0.2, [("Keluarga dan ", INK), ("urusan harian", GOLDT)]),
          (t_banyak - 0.1, t_kata - 0.2, [("Banyak yang ", INK), ("kami lupa", REDT)]), (t_kata - 0.1, T4 - 0.2, [("Abu Bakar: ", GOLDT), (Q0 + "Kami juga begitu" + Q1, INK)]),
          (T4 + 0.2, t_sabda - 0.2, [("Menemui ", INK), ("Rasulullah", GOLDT)]), (t_jika - 0.1, t_seperti - 0.2, [(Q0 + "Jika kamu ", INK), ("kekal", GOLDT)]), (t_seperti - 0.1, t_zikir - 0.2, [("seperti ketika ", INK), ("bersamaku", GOLDT)]),
          (t_zikir - 0.1, t_mal - 0.2, [("dan dalam ", INK), ("zikir,", GOLDT)]), (t_mal - 0.1, t_dengan - 0.2, [("malaikat akan ", INK), ("berjabat tangan", GOLDT)]), (t_dengan - 0.1, t_tetapi - 0.2, [("dengan ", INK), ("kamu" + Q1, GOLDT)]),
          (t_tetapi - 0.1, t_sesaat - 0.2, [(Q0 + "Tetapi wahai ", INK), ("Hanzalah,", GOLDT)]), (t_sesaat - 0.1, T5 - 0.2, [("sesaat ", GOLDT), ("dan ", INK), ("sesaat" + Q1, GOLDT)]),
          (T5 + 0.2, t_peng - 0.2, [("HR ", INK), ("Muslim", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Iman ada ", INK), ("pasang surutnya", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Iman ada pasang surutnya", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_hz + 0.6, 0.3]], "ticks": [t_ingat, t_seolah, t_pulang, t_urusan, t_banyak, t_juga], "riser_end": t_sesaat, "shimmer": t_sesaat, "pop": [t_follow, t_untuk]}))
