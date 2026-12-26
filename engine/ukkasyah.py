# Sirah: "Ukkasyah telah mendahuluimu" (HR Bukhari dan Muslim). TANPA manusia: Rasulullah, Ukkasyah bin Mihsan, orang kedua dan sahabat lain
# TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok, bendera atau cahaya penanda bagi sesiapa). Syurga, pintu syurga dan hisab TIDAK digambarkan;
# hanya cahaya matahari di ufuk. Catatan Zaid 26 Dis: orang kedua TIDAK dinamakan dan sebabnya tidak ditulis; tiada teks "terlambat / ditolak / tidak dapat";
# angka "70,000" tanpa "sekitar" dan tanpa senarai sifat golongan itu; tempat kejadian tidak disebut dalam matan, jadi babak kisah TIDAK dilabel "Masjid Nabawi";
# kad sumber tanpa nombor hadis. Teks skrin ikut lafaz skrip sahaja.
from madlib import *
random.seed(6541)
SC = [["Dua orang meminta doa yang sama,", "tetapi seorang telah mendahului."],
      ["Rasulullah bersabda:", "tujuh puluh ribu orang daripada umatku", "akan masuk syurga tanpa hisab."],
      ["Lalu Ukkasyah bin Mihsan bangun dan berkata:", "wahai Rasulullah, doakanlah", "supaya Allah menjadikan aku antara mereka.", "Baginda berdoa:", "ya Allah, jadikanlah dia antara mereka."],
      ["Kemudian seorang lagi bangun,", "dan meminta doa yang sama.", "Sabda Baginda:", "Ukkasyah telah mendahuluimu.", "Hadis riwayat Bukhari dan Muslim."],
      ["Di Tanah Suci nanti,", "jangan bertangguh untuk berdoa.", "Pengajarannya: apabila peluang kebaikan terbuka,", "bersegeralah.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-ukkasyah-bin-mihsan.json")); T1, T2, T3, T4, T5 = S.TS
t_tetapi = S.t("tetapi")
t_tujuh = S.t("tujuh", 1); t_orang = S.t("orang", 1); t_akan = S.t("akan", 1); t_tanpa = S.t("tanpa", 1)
t_wahai = S.t("wahai", 2); t_supaya = S.t("supaya", 2); t_antara = S.t("antara", 2); t_baginda = S.t("Baginda", 2); t_ya = S.t("ya", 2)
t_dan = S.t("dan", 3); t_sabda = S.t("Sabda", 3); t_ukk = S.t("Ukkasyah", 3); t_hadis = S.t("Hadis", 3)
t_jangan = S.t("jangan", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
MATS = [(-1.5 + 0.6 * i, -0.15 + 0.78 * j) for j in range(3) for i in range(6)]      # tikar kosong di halaman (ilustrasi majlis; tiada sesiapa digambarkan)
LP = (-1.95, 0.6)                                                                    # pelita
SUN = (78.0, 6.0, 5.2)                                                               # matahari di ufuk timur (cahaya di ufuk sahaja)
CARD = (0.0, 0.55, 1.5, 4.2, 1.55)                                                   # kad 3D: x, y, z bawah, lebar, tinggi
def build(): return base_scene(hgt, col, palms=64, houses=110, hole=8.0, clear=[(0, 6.0, 2.4)])
def card_v(t): return back((t - t_ukk + 0.15) / 0.45) if t >= t_ukk - 0.15 else 0.0
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    for k, (mx, my) in enumerate(MATS):
        tone = 0.94 + 0.05 * (k % 3); d.box(mx, my, 0.02, 0.4 * old, 0.6 * old, 0.025, (150 * tone, 126 * tone, 90 * tone), top=(186 * tone, 160 * tone, 114 * tone))
    d.box(LP[0], LP[1], 0, 0.14, 0.14, 0.3 * old, (120, 90, 62)); d.box(LP[0], LP[1], 0.3 * old, 0.18, 0.18, 0.05, (150, 112, 72))
    if t < T2:
        d.pyramid(LP[0], LP[1], 0.35, 0.06, 0.15 + 0.02 * math.sin(t * 13), (255, 196, 90), n=6, emit=True); glows.append((LP[0], LP[1], 0.45, 0.7 + 0.1 * math.sin(t * 9)))
    if T2 - 0.2 < t < T3 + 1.2:                                                      # matahari terbit di ufuk: cakera menegak, jauh di timur
        r = 5.5; zc = SUN[2] - 6.0 + 7.5 * smooth((t - T2) / max(2.0, T3 - T2))
        for k in range(14):
            a0, a1 = 6.283 * k / 14, 6.283 * (k + 1) / 14
            d.tri((SUN[0], SUN[1], zc), (SUN[0], SUN[1] + r * math.cos(a0), zc + r * math.sin(a0)), (SUN[0], SUN[1] + r * math.cos(a1), zc + r * math.sin(a1)), (255, 226, 150), ds=True, emit=True)
        glows.append((SUN[0] - 2, SUN[1], zc, 14.0))
    cv = card_v(t) * old
    if cv > 0.03:                                                                    # kad 3D terapung di atas halaman (teks ditampal dalam overlay)
        x, y, z0, w, h = CARD
        d.box(x, y - 0.06, z0 - 0.1 * cv, (w + 0.24) * cv, 0.06, (h + 0.2) * cv, (201, 162, 75), emit=True); d.box(x, y, z0, w * cv, 0.08, h * cv, (247, 243, 232), top=(247, 243, 232), emit=True)
    return d, glows
K = [(0.0, (-7.6, 9.8, 3.1), (0, 0, 0.6)), (T2 - 0.2, (-6.4, 8.4, 2.7), (0, 0, 0.6)),
     (T2 + 1.3, (-17.0, 3.5, 4.3), (6, 2.0, 3.6)), (T3 - 0.2, (-15.0, 3.0, 4.8), (6, 2.4, 4.2)),
     (T3 + 1.4, (-5.2, 7.6, 5.2), (0, 0.3, 0.2)), (t_baginda, (-2.6, 7.4, 4.4), (0, 0.3, 0.2)), (T4 - 0.2, (1.8, 7.8, 4.8), (0, 0.3, 0.2)),
     (T4 + 1.4, (5.6, 9.0, 4.0), (0, 0.5, 1.0)), (t_sabda, (2.6, 11.6, 3.6), (0, 0.5, 1.6)), (t_ukk + 0.3, (0.4, 12.6, 3.2), (0, 0.5, 2.25)), (T5 - 0.3, (-0.4, 13.3, 3.3), (0, 0.5, 2.3)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T3: return pmix("dawn", "day", (t - T2 - 2.0) / 5.0)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("day", "dusk", (t - T4) / 4.0)
    return pmix("dawn", "day", (t - T5) / 1.2)
_NUM = {}
def num(n):
    if n not in _NUM: _NUM[n] = mk_text("{:,}".format(n), "anton", 230, (255, 232, 170), 4, stroke=6, sfill=(60, 40, 20))
    return _NUM[n]
CARDTXT = None
def overlay(base, d, t, proj):
    global CARDTXT
    if t_tujuh - 0.1 <= t < T3 - 0.1:                                                # pembilang "70,000" (lafaz sabda; tanpa "sekitar", tanpa senarai sifat)
        a = clamp((T3 - 0.1 - t) / 0.3); u = ease((t - t_tujuh) / max(0.8, t_orang - t_tujuh)); n = 70000 if u > 0.995 else int(70000 * u / 500) * 500
        paste(base, num(n), W / 2, 640, a * clamp((t - t_tujuh + 0.1) / 0.15), 1.0 + (0.06 * math.exp(-(t - t_orang) * 7) if t >= t_orang else 0))
        if t >= t_orang + 0.2: paste(base, pill((("orang daripada ", INK), ("umatku", GOLDT)), 44, pad=(36, 18)), W / 2, 812, a, max(0.05, back((t - t_orang - 0.2) / 0.35)))
    cv = card_v(t)
    if cv > 0.5 and t < T5 - 0.35:
        x, y, z0, w, h = CARD; pl, pr, pc = proj((x + w / 2, y + 0.1, z0 + h / 2)), proj((x - w / 2, y + 0.1, z0 + h / 2)), proj((x, y + 0.1, z0 + h / 2))
        if pl and pr and pc:
            if CARDTXT is None:
                a_ = mk_text("\u201cUkkasyah telah", "bold", 84, INK); b_ = mk_text("mendahuluimu\u201d", "bold", 96, GOLDT); CARDTXT = Image.new("RGBA", (max(a_.width, b_.width), a_.height + b_.height + 6), (0, 0, 0, 0))
                CARDTXT.alpha_composite(a_, ((CARDTXT.width - a_.width) // 2, 0)); CARDTXT.alpha_composite(b_, ((CARDTXT.width - b_.width) // 2, a_.height + 6))
            paste(base, CARDTXT, pc[0], pc[1], clamp((t - t_ukk - 0.02) / 0.2) * clamp((T5 - 0.35 - t) / 0.2), 0.84 * abs(pr[0] - pl[0]) / CARDTXT.width)
run(dict(S=S, tag="ukk", out=os.environ.get("OUT", "ukkasyah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("Dua orang, ", INK), ("doa yang sama", GOLDT)], 330), (t_tetapi - 0.1, [("seorang telah ", INK), ("mendahului", GOLDT)], 462)],
    labels=[("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.0, 999, GOLDT)],
    caps=[(T2 + 0.2, t_tujuh - 0.2, [("Rasulullah ", GOLDT), ("bersabda:", INK)]), (t_akan - 0.1, T3 - 0.2, [("Masuk syurga ", GOLDT), ("tanpa hisab", GRN)]),
          (T3 + 0.2, t_wahai - 0.2, [("Ukkasyah bin Mihsan ", GOLDT), ("bangun", INK)]), (t_wahai - 0.1, t_supaya - 0.2, [("\u201cWahai Rasulullah, ", INK), ("doakanlah", GOLDT)]),
          (t_supaya - 0.1, t_antara - 0.2, [("supaya Allah ", INK), ("menjadikan aku", GOLDT)]), (t_antara - 0.1, t_baginda - 0.2, [("antara mereka\u201d", GOLDT)]), (t_baginda - 0.1, t_ya - 0.2, [("Baginda ", INK), ("berdoa:", GOLDT)]),
          (t_ya - 0.1, T4 - 0.2, [("\u201cYa Allah, jadikanlah dia ", INK), ("antara mereka\u201d", GRN)]),
          (T4 + 0.2, t_dan - 0.2, [("Seorang lagi ", GOLDT), ("bangun", INK)]), (t_dan - 0.1, t_sabda - 0.2, [("Meminta ", INK), ("doa yang sama", GOLDT)]),
          (t_sabda - 0.1, t_ukk - 0.2, [("Sabda ", INK), ("Baginda:", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (T5 + 0.3, t_jangan - 0.2, [("Di ", INK), ("Tanah Suci ", GOLDT), ("nanti", INK)]), (t_jangan - 0.1, t_peng - 0.2, [("Jangan bertangguh ", GOLDT), ("untuk berdoa", INK)]),
          (t_peng + 0.2, t_follow - 0.2, [("Peluang kebaikan terbuka, ", INK), ("bersegeralah", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Apabila peluang kebaikan terbuka, bersegeralah", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_ukk + 0.05, 0.4]], "ticks": [t_tujuh, t_tujuh + 0.3, t_tujuh + 0.6], "riser_end": t_ukk, "shimmer": t_ya, "pop": [t_follow, t_untuk]}))
