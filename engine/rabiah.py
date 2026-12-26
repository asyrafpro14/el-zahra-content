# Sirah: permintaan Rabi'ah bin Ka'b al-Aslami (Sahih Muslim). TANPA manusia: Rasulullah dan Rabi'ah TIDAK digambarkan dalam apa-apa bentuk
# (tiada susuk, blok, bayang atau cahaya penanda). Objek sahaja: bekas air wuduk, pelita, tikar solat KOSONG, pokok kurma dan rumah Madinah.
# Catatan Zaid 26 Dis: matan tidak menyebut tempat, jadi babak kisah TIADA masjid awal, TIADA label rumah/bilik Rasulullah dan TIADA label "Masjid Nabawi"
# (hanya pada penutup ziarah). JANGAN tulis "khadam" atau "Ahli Suffah". Kad sumber "HR Muslim" tanpa nombor. Syurga tidak digambarkan.
# Orientasi: +y utara, +x timur. Tikar solat memanjang utara-selatan (kiblat dari Madinah ke arah selatan); tiada kompas atau anak panah arah.
from madlib import *
random.seed(489)
SC = [["Jika anda diberi satu permintaan,", "apa yang anda akan minta?"],
      ["Rabi'ah bin Ka'b al-Aslami", "biasa bermalam bersama Rasulullah.", "Beliau membawakan air wuduk", "dan keperluan Baginda."],
      ["Lalu Baginda bersabda: mintalah.", "Jawab Rabi'ah:", "aku memohon dapat menemanimu di syurga.", "Baginda bertanya:", "atau ada permintaan selain itu?", "Jawabnya: itu sahaja."],
      ["Sabda Baginda:", "maka bantulah aku untuk dirimu,", "dengan banyak bersujud.", "Hadis riwayat Muslim."],
      ["Di Masjid Nabawi hari ini,", "anda juga boleh memperbanyakkan sujud", "dalam solat sunat.", "Pengajarannya: cita-cita yang tinggi", "dikejar dengan banyak bersujud.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-rabiah-bin-kaab.json")); T1, T2, T3, T4, T5 = S.TS
t_apa = S.t("apa")
t_biasa = S.t("biasa", 1); t_beliau = S.t("Beliau", 1); t_air = S.t("air", 1); t_dan = S.t("dan", 1)
t_lalu = S.t("Lalu", 2); t_minta = S.t("mintalah", 2); t_jawab = S.t("Jawab", 2); t_aku = S.t("aku", 2); t_teman = S.t("menemanimu", 2); t_tanya = S.t("bertanya", 2); t_atau = S.t("atau", 2); t_jawabnya = S.t("Jawabnya", 2); t_sahaja = S.t("sahaja", 2)
t_sabda = S.t("Sabda", 3); t_maka = S.t("maka", 3); t_dengan = S.t("dengan", 3); t_hadis = S.t("Hadis", 3)
t_anda = S.t("anda", 4); t_perbanyak = S.t("memperbanyakkan", 4); t_peng = S.t("Pengajarannya", 4); t_dikejar = S.t("dikejar", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
GROVE = [(random.uniform(-6.5, 6.5), random.uniform(-5.5, 5.5), random.uniform(1.3, 2.1), [random.uniform(0.7, 1.0) for _ in range(7)], random.uniform(0.9, 1.1)) for _ in range(44)]
GROVE = [g for g in GROVE if math.hypot(g[0], g[1]) > 4.7]   # kawasan lapang di tengah kebun
JR = (-0.55, 0.1)                      # bekas air wuduk (tempayan kecil dan cebok)
LP = (0.2, 0.85)                       # pelita di atas tapak
MAT = (1.0, -0.1)                      # tikar solat kosong, memanjang utara-selatan
TOWN = []                              # pelita rumah-rumah Madinah pada waktu malam (hiasan latar, bukan penanda sesiapa)
while len(TOWN) < 12:
    a = random.uniform(0, 6.283); r = random.uniform(9.5, 16.0); TOWN.append((r * math.cos(a), r * math.sin(a), random.uniform(0.8, 1.2), random.uniform(0, 6.283)))
def build(): return base_scene(hgt, col, palms=64, houses=120, hole=8.2)
def gpalm(d, x, y, hh, L, tone, v):
    d.box(x, y, 0, 0.14, 0.14, hh * v, (104, 76, 54))
    for k in range(7):
        a = 6.283 * k / 7; Ln = L[k] * v; w_ = 0.2
        d.tri((x + w_ * math.cos(a + 1.57), y + w_ * math.sin(a + 1.57), hh * v), (x - w_ * math.cos(a + 1.57), y - w_ * math.sin(a + 1.57), hh * v), (x + Ln * math.cos(a), y + Ln * math.sin(a), hh * v - 0.28), (52, 134 * tone, 78), ds=True)
def jar(d, x, y, v, t):
    if v <= 0.03: return
    for k in range(10):
        a = 6.283 * k / 10; d.box(x + 0.25 * v * math.cos(a), y + 0.25 * v * math.sin(a), 0.0, 0.17 * v, 0.08, 0.42 * v, (168, 116, 78), top=(196, 142, 98), rot=a + 1.571, emit=True)
    d.pyramid(x, y, 0.36 * v, 0.22 * v, 0.001, (70, 150, 190), n=10, ds=True, emit=True)
    r = (0.05 + 0.15 * ((t * 0.6) % 1.0)) * v; d.pyramid(x, y, 0.37 * v, r, 0.001, (160, 212, 232), n=10, ds=True, emit=True)
    cx, cy = x - 0.42, y - 0.42                                                   # cebok kecil di sisi
    for k in range(6):
        a = 6.283 * k / 6; d.box(cx + 0.09 * v * math.cos(a), cy + 0.09 * v * math.sin(a), 0.0, 0.1 * v, 0.04, 0.14 * v, (150, 104, 68), top=(176, 126, 86), rot=a + 1.571, emit=True)
    d.pyramid(cx, cy, 0.11 * v, 0.08 * v, 0.001, (70, 150, 190), n=6, ds=True, emit=True)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    for x, y, hh, L, tone in GROVE: gpalm(d, x, y, hh, L, tone, old)
    d.quad((-2.0, -1.7, 0.012), (2.2, -1.7, 0.012), (2.2, 1.9, 0.012), (-2.0, 1.9, 0.012), (232, 204, 160), layer=1, ds=True)     # tanah lapang
    night = 1 - smooth((t - t_dengan) / max(1.0, T5 - t_dengan))
    d.box(LP[0], LP[1], 0, 0.15, 0.15, 0.32 * old, (120, 90, 62)); d.box(LP[0], LP[1], 0.32 * old, 0.2, 0.2, 0.05, (150, 112, 72))
    if night > 0.15:
        fl = 0.16 + 0.02 * math.sin(t * 13); d.pyramid(LP[0], LP[1], 0.37, 0.065, fl, (255, 196, 90), n=6, emit=True); glows.append((LP[0], LP[1], 0.5, (1.0 + 0.1 * math.sin(t * 9)) * night))
        for x, y, s_, ph in TOWN: glows.append((x, y, hgt(x, y) + 0.9, 0.55 * s_ * night * (0.85 + 0.15 * math.sin(t * 5 + ph))))
    jar(d, JR[0], JR[1], ease((t - t_beliau + 0.2) / 0.6) * old if t >= T2 else 0.0, t)
    mv = ease((t - t_maka + 0.2) / 0.6) * old
    if mv > 0.03:                                                                 # tikar solat KOSONG, corak simetri (tiada penanda arah)
        d.box(MAT[0], MAT[1], 0.02, 0.62 * mv, 1.15 * mv, 0.025, (40, 112, 80), top=(52, 132, 96), emit=True)
        d.box(MAT[0], MAT[1], 0.046, 0.46 * mv, 0.95 * mv, 0.006, (72, 152, 112), emit=True)
    return d, glows
CZ = (0.1, 0.3, 0.25); JZ = (JR[0] - 0.1, JR[1] - 0.1, 0.25); MZ = (MAT[0] - 0.1, MAT[1], 0.1)
K = [(0.0, (-3.4, 5.0, 2.3), (0.2, 0.5, 0.5)), (T2 - 0.2, (-2.9, 4.4, 2.0), (0.2, 0.5, 0.45)),
     (T2 + 1.5, (-14.0, 21.0, 13.0), (0, 0, 1.0)), (t_biasa + 1.0, (-12.5, 19.0, 11.5), (0, 0, 1.0)), (t_beliau - 0.2, (-10.0, 15.5, 9.0), (0, 0, 0.8)),
     (t_air - 0.2, (-2.5, 2.9, 1.5), JZ), (T3 - 0.2, (-2.2, 2.7, 1.35), JZ),
     (T3 + 1.3, (-2.6, 3.6, 1.7), CZ), (t_minta + 0.8, (-2.2, 3.2, 1.5), CZ), (t_aku, (-1.2, 3.9, 1.6), CZ), (t_tanya - 0.2, (-0.2, 4.2, 1.75), CZ),
     (t_atau + 1.0, (1.4, 4.1, 1.9), CZ), (t_jawabnya, (2.0, 3.9, 1.9), CZ), (T4 - 0.2, (2.3, 3.6, 1.8), CZ),
     (T4 + 1.2, (-1.4, 3.4, 2.0), (0.5, 0.1, 0.15)), (t_maka + 0.8, (-0.6, 3.0, 1.9), MZ), (t_dengan + 0.8, (0.1, 2.7, 1.8), MZ), (t_hadis, (0.4, 2.9, 2.0), MZ), (T5 - 0.3, (-4.0, 7.0, 4.2), (0.3, 0.2, 0.2)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
NITE = ((0.46, 0.52, 0.76), (0.27, 0.29, 0.46), (34, 42, 80), (7, 11, 34), (40, 52, 98))   # malam yang sedikit lebih cerah supaya objek jelas
def env(t):
    if t < t_dengan: return NITE
    if t < T5: return pmix(NITE, "dawn", (t - t_dengan) / max(1.0, T5 - t_dengan))
    return pmix("dawn", "day", (t - T5) / 1.2)
def overlay(base, d, t, proj):
    if t_teman - 0.2 < t < T4 - 0.2:   # kata-kata Rabi'ah kekal sebagai kad kecil (lafaz skrip sahaja)
        a = clamp((t - t_teman + 0.2) / 0.3) * clamp((T4 - 0.2 - t) / 0.3); paste(base, pill((("Permintaan Rabi'ah: ", INK), ("menemanimu di syurga", GRN)), 34, pad=(30, 16)), W / 2, 452, a, 1.0)
run(dict(S=S, tag=os.environ.get("TAG", "rab"), out=os.environ.get("OUT", "rabiah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("Jika diberi ", INK), ("satu permintaan,", GOLDT)], 330), (t_apa - 0.1, [("apa yang ", INK), ("anda akan minta?", GOLDT)], 462)],
    labels=[("Madinah", "waktu malam (ilustrasi)", (0, 0, 2.6), T2 + 1.3, t_beliau - 0.3, GOLDT), ("Air wuduk", None, (JR[0], JR[1], 0.5), t_air - 0.1, T3 - 0.3, INK),
            ("Tikar solat", "kosong (ilustrasi)", (MAT[0], MAT[1], 0.1), t_dengan + 0.5, t_hadis + 0.4, INK), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_biasa - 0.2, [("Rabi'ah ", GOLDT), ("bin Ka'b al-Aslami", INK)]), (t_biasa - 0.1, t_beliau - 0.2, [("Biasa bermalam ", INK), ("bersama Rasulullah", GOLDT)]),
          (t_beliau - 0.1, t_dan - 0.2, [("Membawakan ", INK), ("air wuduk", GOLDT)]), (t_dan - 0.1, T3 - 0.2, [("dan keperluan ", INK), ("Baginda", GOLDT)]),
          (t_lalu + 0.1, t_minta - 0.2, [("Lalu Baginda ", INK), ("bersabda:", GOLDT)]), (t_minta - 0.1, t_jawab - 0.15, [("\u201cMintalah\u201d", GOLDT)]),
          (t_jawab - 0.05, t_aku - 0.2, [("Jawab ", INK), ("Rabi'ah:", GOLDT)]), (t_aku - 0.1, t_tanya - 0.2, [("\u201cMenemanimu ", INK), ("di syurga\u201d", GRN)]),
          (t_tanya - 0.1, t_atau - 0.2, [("Baginda ", GOLDT), ("bertanya:", INK)]), (t_atau - 0.1, t_jawabnya - 0.2, [("\u201cAda permintaan ", INK), ("selain itu?\u201d", GOLDT)]),
          (t_jawabnya - 0.1, T4 - 0.2, [("\u201cItu ", INK), ("sahaja\u201d", GRN)]),
          (T4 + 0.2, t_maka - 0.2, [("Sabda ", INK), ("Baginda:", GOLDT)]), (t_maka - 0.1, t_dengan - 0.2, [("\u201cBantulah aku ", INK), ("untuk dirimu,", GOLDT)]),
          (t_dengan - 0.1, t_hadis - 0.2, [("dengan ", INK), ("banyak bersujud\u201d", GRN)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Muslim", GOLDT)]),
          (t_anda - 0.1, t_peng - 0.2, [("Perbanyakkan sujud ", GRN), ("dalam solat sunat", INK)]), (t_peng + 0.2, t_dikejar - 0.2, [("Cita-cita ", INK), ("yang tinggi", GOLDT)]),
          (t_dikejar - 0.1, t_follow - 0.2, [("dikejar dengan ", INK), ("banyak bersujud", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Cita-cita tinggi dikejar dengan banyak bersujud", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_minta, 0.4], [t_sahaja, 0.3]], "ticks": [t_maka, t_dengan], "riser_end": t_teman, "shimmer": t_air - 0.1, "pop": [t_follow, t_untuk], "water": True}))
