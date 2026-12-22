# Sirah: tetamu dan lampu yang dipadamkan (HR Bukhari 3798). TANPA manusia: Rasulullah, tetamu, suami isteri Ansar dan anak-anak TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Rumah keratan, pelita, hidangan, tikar kosong dan laluan bertitik sahaja.
# Catatan Zaid 22 Dis: tuan rumah TIDAK dinamakan; pil ayat guna lafaz skrip dan label "Al-Hasyr: 9 (maksud)"; JANGAN tulis "sebab turunnya ayat";
# sabda "Allah ketawa atau kagum" tidak dipapar. Teks Arab ayat tidak dipapar.
from madlib import *
random.seed(3798)
SC = [["Malam itu, lampu dipadamkan,", "supaya tetamu tidak tahu", "tuan rumahnya berlapar."],
      ["Seorang lelaki datang kepada Rasulullah.", "Di rumah isteri-isteri Baginda,", "yang ada hanyalah air.", "Baginda bertanya:", "siapa yang sudi menerima tetamu ini?", "Seorang lelaki Ansar menjawab: saya."],
      ["Di rumahnya,", "makanan yang ada hanyalah makanan anak-anak.", "Anak-anak ditidurkan.", "Isterinya bangun", "seolah-olah membetulkan lampu,", "lalu memadamkannya.", "Mereka berdua berpura-pura makan,", "dan bermalam dalam keadaan lapar."],
      ["Lalu turun ayat, yang bermaksud:", "mereka mengutamakan orang lain,", "walaupun mereka sendiri dalam kesusahan.", "Surah al-Hasyr, ayat sembilan.", "Hadis riwayat Bukhari."],
      ["Di Madinah, ingatlah kaum Ansar.", "Pengajarannya: muliakan tetamu anda.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-tetamu-ansar-lampu.json")); T1, T2, T3, T4, T5 = S.TS
t_padam0 = S.t("dipadamkan"); t_supaya = S.t("supaya"); t_tuan = S.t("tuan")
t_datang = S.t("datang", 1); t_isteri = S.t("isteri-isteri", 1); t_air = S.t("air", 1); t_tanya = S.t("bertanya", 1); t_siapa = S.t("siapa", 1); t_ansar = S.t("Ansar", 1); t_saya = S.t("saya", 1)
t_makanan = S.t("makanan", 2); t_anak = S.t("Anak-anak", 2, 1); t_bangun = S.t("bangun", 2); t_betul = S.t("membetulkan", 2); t_padam = S.t("memadamkannya", 2); t_mereka = S.t("Mereka", 2); t_malam = S.t("bermalam", 2)
t_turun = S.t("turun", 3); t_utama = S.t("mengutamakan", 3); t_walau = S.t("walaupun", 3); t_surah = S.t("Surah", 3); t_hadis = S.t("Hadis", 3)
t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.0)                       # rumah Ansar (keratan terbuka, ilustrasi)
JR = (HXM + 1.5, 0.3)                  # bekas air di sisi timur masjid (ilustrasi; rumah isteri-isteri Baginda TIDAK digambarkan)
PATH = [(0.0, HYM + 0.6), (-1.8, 3.6), (-3.8, 5.0), (HS[0] + 0.5, HS[1] - 1.0)]
LP = (HS[0] + 0.7, HS[1] + 0.35)       # pelita
FD = (HS[0] - 0.1, HS[1] + 0.1)        # hidangan
KM = [(HS[0] - 0.75, HS[1] - 0.6), (HS[0] - 0.35, HS[1] - 0.62), (HS[0] + 0.05, HS[1] - 0.6)]   # tikar kecil (kosong) di sudut
def build(): return base_scene(hgt, col, palms=60, houses=105, hole=8.0, clear=[(HS[0], HS[1], 2.6), (-2.8, 4.4, 1.5), (JR[0], JR[1], 1.2)])
def lit(t): return (t < t_padam0 + 0.25) or (T2 <= t < t_padam + 0.35)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    z = hgt(*HS); h = 0.8 * old
    d.box(HS[0], HS[1] - 1.0, z, 2.4, 0.18, h, MUD, top=MUDT); d.box(HS[0] + 1.2, HS[1], z, 0.18, 2.0, h, MUD, top=MUDT); d.quad((HS[0] - 1.15, HS[1] - 0.95, z + 0.02), (HS[0] + 1.15, HS[1] - 0.95, z + 0.02), (HS[0] + 1.15, HS[1] + 0.95, z + 0.02), (HS[0] - 1.15, HS[1] + 0.95, z + 0.02), (222, 198, 158), layer=1, ds=True)
    d.box(FD[0], FD[1], z + 0.02, 1.0, 0.75, 0.025, (176, 58, 44), top=(190, 74, 58))                                     # tikar hidangan
    fv = 1.0 if t < T2 else ease((t - t_makanan + 0.2) / 0.5)
    if fv > 0.03:
        for k in range(8):
            a = 6.283 * k / 8; d.box(FD[0] + 0.13 * math.cos(a), FD[1] + 0.13 * math.sin(a), z + 0.045, 0.11 * fv, 0.045, 0.09 * fv, (132, 92, 58), top=(156, 112, 72), rot=a + 1.571)
        d.pyramid(FD[0], FD[1], z + 0.11 * fv, 0.11 * fv, 0.05, (226, 196, 130), n=8)
    kv = ease((t - t_anak + 0.2) / 0.5) if t >= T2 else 0.0
    for kx, ky in KM: d.box(kx, ky, z + 0.03, 0.3 * kv, 0.5 * kv, 0.04, (150, 132, 96), top=(176, 156, 112), emit=True)                   # tikar anak-anak, kosong
    d.box(LP[0], LP[1], z, 0.16, 0.16, 0.34 * old, (120, 90, 62)); d.box(LP[0], LP[1], z + 0.34 * old, 0.2, 0.2, 0.05, (150, 112, 72))   # pelita di atas tapak
    if lit(t):
        fl = 0.16 + 0.02 * math.sin(t * 13); d.pyramid(LP[0], LP[1], z + 0.39, 0.07, fl, (255, 196, 90), n=6, emit=True); glows.append((LP[0], LP[1], z + 0.5, 1.0 + 0.12 * math.sin(t * 9)))
    if T2 < t < T3 + 1.5:
        jar_v = ease((t - t_isteri + 0.2) / 0.5)
        if jar_v > 0.03:
            for k in range(8):
                a = 6.283 * k / 8; d.box(JR[0] + 0.26 * math.cos(a), JR[1] + 0.26 * math.sin(a), 0.0, 0.21, 0.09, 0.38 * jar_v, (156, 108, 72), top=(180, 128, 88), rot=a + 1.571)
            d.pyramid(JR[0], JR[1], 0.32 * jar_v, 0.22, 0.001, (70, 150, 190), n=8, ds=True)
        dots(d, PATH, smooth((t - t_saya + 0.2) / max(1.2, T3 + 0.6 - t_saya)), hgt, step=0.42, size=0.15)
    return d, glows
HZ = (HS[0] + 0.1, HS[1], 0.3); JZ = (JR[0], JR[1], 0.3)
C0 = (HS[0] - 2.2, HS[1] + 3.2, 1.9); C1 = (HS[0] - 1.8, HS[1] + 2.7, 1.6)
K = [(0.0, C0, HZ), (T2 - 0.2, C1, HZ),
     (T2 + 1.4, (-8.5, 12.0, 6.4), (0, 0.3, 0.3)), (t_isteri, (-7.6, 10.8, 5.8), (0, 0.3, 0.3)), (t_air - 0.3, (JR[0] + 2.4, JR[1] + 4.0, 2.4), JZ), (t_tanya, (JR[0] + 2.0, JR[1] + 3.6, 2.2), JZ),
     (t_siapa + 1.0, (-7.0, 10.0, 5.4), (0, 0.6, 0.3)), (t_ansar, (-7.4, 11.0, 6.0), (-1.4, 2.4, 0.2)), (T3 - 0.2, (-8.6, 13.0, 7.0), (-3.2, 4.6, 0.2)),
     (T3 + 1.4, C0, HZ), (t_anak, (HS[0] - 2.4, HS[1] + 4.2, 2.9), (HS[0] - 0.35, HS[1] - 0.35, 0.1)), (t_bangun - 0.3, (HS[0] - 2.2, HS[1] + 4.0, 2.7), (HS[0] - 0.35, HS[1] - 0.35, 0.1)), (t_bangun + 0.6, (HS[0] - 1.4, HS[1] + 2.8, 1.5), (LP[0] - 0.2, LP[1], 0.35)), (t_padam, (HS[0] - 1.1, HS[1] + 2.5, 1.35), (LP[0] - 0.2, LP[1], 0.35)),
     (t_mereka + 1.0, C0, HZ), (T4 - 0.2, (HS[0] - 2.6, HS[1] + 3.8, 2.3), HZ),
     (T4 + 1.8, (-10.5, 15.0, 8.5), (-2.4, 3.0, 0.2)), (t_surah, (-11.5, 16.5, 9.5), (-2.0, 2.6, 0.2)), (T5 - 0.3, (-12.0, 17.5, 10.0), (-1.8, 2.4, 0.2)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
DARK = ((0.20, 0.24, 0.40), (0.12, 0.13, 0.24), (16, 20, 44), (3, 5, 18), (20, 26, 54))
def env(t):
    if t < T2: return pmix("night", DARK, (t - t_padam0 - 0.2) / 0.4)
    if t < T3: return pmix("dusk", "night", (t - T2 - 4.0) / 8.0)
    if t < T4: return pmix("night", DARK, (t - t_padam - 0.3) / 0.4)
    if t < T5: return pmix(DARK, "dawn", (t - T4) / 2.5)
    return pmix("dawn", "day", (t - T5) / 1.2)
def overlay(base, d, t, proj):
    if t_utama - 0.3 < t < T5 - 0.2:
        a = clamp((t - t_utama + 0.3) / 0.3) * clamp((T5 - 0.2 - t) / 0.3); paste(base, pill((("Al-Hasyr: 9 ", GOLDT), ("(maksud)", INK)), 40, pad=(36, 18)), W / 2, 448, a, 1.0)
run(dict(S=S, tag="ttm", out=os.environ.get("OUT", "tetamu.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("Lampu ", INK), ("dipadamkan", GOLDT)], 330), (t_supaya - 0.1, [("supaya tetamu ", INK), ("tidak tahu", GOLDT)], 462)],
    labels=[("Masjid Nabawi", "zaman Rasulullah", (0, 0, 1.3), T2 + 1.2, t_isteri + 0.6, GOLDT), ("Hanya air", None, (JR[0], JR[1], 0.6), t_air - 0.2, t_tanya + 0.4, INK),
            ("Rumah seorang Ansar", None, (HS[0], HS[1], 1.0), t_saya + 0.6, T3 + 0.8, GOLDT), ("Makanan anak-anak", None, (FD[0], FD[1], 0.3), t_makanan + 0.4, t_anak - 0.2, INK),
            ("Tikar anak-anak", None, (KM[1][0], KM[1][1], 0.2), t_anak + 0.5, t_bangun - 0.4, INK), ("Pelita", None, (LP[0], LP[1], 0.7), t_betul - 0.2, t_padam + 0.2, INK), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_ingat, 999, GOLDT)],
    caps=[(T2 + 0.2, t_isteri - 0.2, [("Seorang lelaki ", INK), ("datang", GOLDT)]), (t_air - 0.6, t_tanya - 0.2, [("Yang ada ", INK), ("hanyalah air", GOLDT)]),
          (t_siapa - 0.1, t_ansar - 0.6, [("\u201cSiapa sudi ", INK), ("menerima tetamu ini?\u201d", GOLDT)]), (t_ansar - 0.5, T3 - 0.2, [("Lelaki Ansar: ", GOLDT), ("\u201cSaya\u201d", GRN)]),
          (t_makanan - 0.1, t_anak - 0.2, [("Hanya ", INK), ("makanan anak-anak", GOLDT)]), (t_anak - 0.1, t_bangun - 0.2, [("Anak-anak ", INK), ("ditidurkan", GOLDT)]),
          (t_betul - 0.6, t_padam - 0.2, [("Seolah-olah ", INK), ("membetulkan lampu", GOLDT)]), (t_padam - 0.1, t_mereka - 0.2, [("Lampu ", INK), ("dipadamkan", REDT)]),
          (t_mereka - 0.1, t_malam - 0.4, [("Berpura-pura ", GOLDT), ("makan", INK)]), (t_malam - 0.3, T4 - 0.2, [("Bermalam ", INK), ("dalam lapar", REDT)]),
          (t_utama - 0.2, t_walau - 0.2, [("Mereka mengutamakan ", INK), ("orang lain,", GRN)]), (t_walau - 0.1, t_surah - 0.2, [("walaupun mereka sendiri ", INK), ("dalam kesusahan", GOLDT)]),
          (t_surah - 0.1, t_hadis - 0.2, [("Surah al-Hasyr, ", INK), ("ayat 9", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (T5 + 0.3, t_peng - 0.2, [("Ingatlah ", INK), ("kaum Ansar", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Muliakan ", GRN), ("tetamu anda", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Muliakan tetamu anda", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[t_padam0 + 0.2, 0.4], [t_padam + 0.3, 0.45]], "ticks": [t_anak, t_bangun], "riser_end": t_padam, "shimmer": t_utama, "pop": [t_follow, t_untuk]}))
