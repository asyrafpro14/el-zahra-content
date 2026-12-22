# Sirah: unta Jabir bin Abdullah (HR Bukhari 2097). TANPA manusia dan TANPA unta: Rasulullah, Jabir dan Bilal TIDAK digambarkan dalam apa-apa bentuk.
# Dua laluan bertitik (rombongan, dan satu yang ketinggalan lalu menjadi laju), pelana kosong, timbangan dan uncang sebagai objek sahaja.
# Pembetulan Zaid 22 Dis: JANGAN papar "uqiyah" atau apa-apa harga pada skrin. Nama peperangan tidak disebut.
# Orientasi: +y utara, +x timur. Laluan pulang dilukis dari utara ke Madinah (ilustrasi sahaja; arah tidak disebut dalam suara).
from madlib import *
random.seed(2097)
SC = [["Unta itu dibeli, dibayar,", "kemudian dipulangkan semula."],
      ["Inilah kisah Jabir bin Abdullah.", "Dalam satu ekspedisi bersama Rasulullah,", "unta Jabir keletihan dan ketinggalan.", "Baginda turun,", "lalu mencucuk unta itu dengan tongkat Baginda.", "Unta itu terus laju."],
      ["Baginda bertanya:", "mahukah engkau menjual untamu?", "Jabir menjualnya kepada Baginda."],
      ["Setibanya di Madinah,", "Jabir datang ke masjid.", "Baginda menyuruh Bilal menimbang bayarannya.", "Kemudian Baginda bersabda:", "ambillah untamu,", "dan harganya juga milikmu.", "Hadis riwayat Bukhari."],
      ["Ketika di Masjid Nabawi,", "ingatlah kisah ini.", "Pengajarannya: bermurah hatilah ketika berurus niaga.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-unta-jabir.json")); T1, T2, T3, T4, T5 = S.TS
t_dibayar = S.t("dibayar"); t_pulang0 = S.t("dipulangkan"); t_dalam = S.t("Dalam", 1); t_letih = S.t("keletihan", 1); t_tinggal = S.t("ketinggalan", 1); t_turun = S.t("turun", 1); t_cucuk = S.t("mencucuk", 1); t_laju = S.t("laju", 1)
t_mahukah = S.t("mahukah", 2); t_jual = S.t("menjualnya", 2)
t_datang = S.t("datang", 3); t_suruh = S.t("menyuruh", 3); t_timbang = S.t("menimbang", 3); t_kemudian = S.t("Kemudian", 3); t_ambil = S.t("ambillah", 3); t_harga = S.t("harganya", 3); t_hadis = S.t("Hadis", 3)
t_ingat = S.t("ingatlah", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
ROAD = [(3.0, 62.0), (1.0, 52.0), (-2.0, 42.0), (-1.0, 32.0), (1.5, 22.0), (0.8, 13.0), (0.0, HYM + 0.8)]   # laluan pulang ke Madinah
SD = (1.3, HYM + 1.5)                 # pelana kosong di luar pintu utara
SCL = (-0.9, HYM + 1.7)               # timbangan
def build(): return base_scene(hgt, col, palms=60, houses=100, hole=8.0, clear=[(0.3, HYM + 1.6, 2.6), (1.0, 13.0, 1.6), (1.4, 19.0, 1.6)])
def rpos(u): return polyline(ROAD, u)
def trail(d, u0, u1, c, size=0.26, n=26):
    for k in range(n):
        u = u0 + (u1 - u0) * k / (n - 1.0)
        if u < 0 or u > 1: continue
        x, y = rpos(u); d.box(x, y, hgt(x, y) + 0.08, size, size, 0.05, c, emit=True, rot=0.78)
def progress(t):
    # rombongan (emas) bergerak sekata; laluan kedua (putih) melambat pada "keletihan", kemudian laju selepas "mencucuk" dan mengejar
    main = 0.06 + 0.50 * clamp((t - T2) / max(1.0, T4 - T2))
    lag = 0.07 * smooth((t - t_letih) / max(0.8, t_tinggal + 0.6 - t_letih)) * (1 - smooth((t - t_cucuk - 0.6) / max(1.2, t_laju + 1.0 - t_cucuk)))
    return main, main - 0.03 - lag
def saddle(d, x, y, v, glow=False):
    if v <= 0.03: return
    d.box(x, y, 0.0, 0.5 * v, 0.34 * v, 0.2 * v, (132, 88, 52), top=(156, 108, 66), rot=0.4, emit=glow); d.box(x, y, 0.2 * v, 0.44 * v, 0.4 * v, 0.07, (176, 58, 44), top=(196, 76, 58), rot=0.4, emit=glow)
    d.box(x + 0.2 * v, y + 0.09 * v, 0.2 * v, 0.07, 0.07, 0.2 * v, (104, 70, 44), rot=0.4)
def scale(d, x, y, v, tilt):
    if v <= 0.03: return
    d.box(x, y, 0.0, 0.3 * v, 0.3 * v, 0.06, (120, 96, 70)); d.box(x, y, 0.06, 0.07, 0.07, 0.8 * v, (120, 96, 70))
    for sgn in (-1, 1):
        px, pz = x + sgn * 0.45 * v, 0.84 * v - sgn * tilt * 0.14
        d.box(x + sgn * 0.225 * v, y, (0.84 * v + pz) / 2 + 0.0, 0.46 * v, 0.045, 0.045, (212, 170, 70), emit=True)
        d.box(px, y, pz - 0.34 * v, 0.02, 0.02, 0.34 * v, (90, 70, 50)); d.pyramid(px, y, pz - 0.36 * v, 0.17 * v, 0.03, (212, 170, 70), n=8, emit=True)
def pouch(d, x, y, z, s):
    if s <= 0.03: return
    d.pyramid(x, y, z, 0.13 * s, 0.2 * s, (176, 128, 36), n=7, emit=True); d.box(x, y, z + 0.15 * s, 0.05 * s, 0.05 * s, 0.05 * s, (110, 80, 30))
def ppos(t):
    px, pz = SCL[0] - 0.45, 0.5
    if t < t_harga: return px, SCL[1], pz, ease((t - t_timbang + 0.3) / 0.4)
    u = smooth((t - t_harga) / 1.1); return lerp(px, SD[0] - 0.45, u), lerp(SCL[1], SD[1] - 0.1, u), lerp(pz, 0.04, u) + 0.7 * math.sin(math.pi * u), 1.0
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    if T2 - 0.2 < t < T4 + 2.5:
        m, l = progress(t); a = 1.0 if t < T4 else 1.0
        end = 1.0 if t > T4 else m; endl = 1.0 if t > T4 else l
        if t > T4: m = l = lerp(m, 1.0, smooth((t - T4) / 2.0)); end = endl = m
        trail(d, end - 0.11, end, (255, 214, 120)); trail(d, endl - 0.035, endl, (250, 248, 240), size=0.34, n=7)
    sv = ease((t - t_datang + 0.2) / 0.5) if t >= T2 - 0.3 else 1.0
    if t < T2 - 0.3: saddle(d, SD[0], SD[1], 1.0)
    else: saddle(d, SD[0], SD[1], sv, glow=t > t_ambil)
    if t > t_ambil: glows.append((SD[0], SD[1], 0.3, 0.6 + 0.1 * math.sin(t * 4)))
    sc_v = ease((t - t_suruh + 0.3) / 0.5) if t >= T2 else (ease((t - t_dibayar + 0.2) / 0.4) * (1 - smooth((t - T2 + 0.5) / 0.3)))
    tilt = math.sin((t - t_timbang) * 5.0) * math.exp(-max(0, t - t_timbang) * 1.4) if t > t_timbang else 0.0
    scale(d, SCL[0], SCL[1], sc_v, tilt)
    if t >= T2: x, y, z, s = ppos(t); pouch(d, x, y, z, s)
    return d, glows
def lagp(t): m, l = progress(t); x, y = rpos(l); return (x, y, hgt(x, y) + 0.4)
def mainp(t): m, l = progress(t); x, y = rpos(m - 0.04); return (x, y, hgt(x, y) + 0.4)
def rcam(t, back=13.0, up=8.0):
    m, l = progress(t); x, y = rpos((m + l) / 2 - 0.03); return (x - 6.0, y + back, hgt(x, y) + up), (x, y - 2.0, hgt(x, y))
DZ = (0.2, HYM + 1.6, 0.3)
def cam(t):
    if T2 + 1.2 <= t <= T4 - 0.3: return tuple(np.array(v, float) for v in rcam(t))
    if t < T2 - 0.2: return np.array((-3.2, HYM + 6.4, 2.6), float) + np.array((0.5, -0.4, -0.2)) * (t / max(1.0, T2)), np.array(DZ, float)
    if t < T2 + 1.2:
        u = smooth((t - T2 + 0.2) / 1.4); a = (np.array((-2.7, HYM + 6.0, 2.4), float), np.array(DZ, float)); b = tuple(np.array(v, float) for v in rcam(T2 + 1.2))
        p = a[0] * (1 - u) + b[0] * u; p[2] += 9.0 * math.sin(math.pi * u); return p, a[1] * (1 - u) + b[1] * u
    K = [(T4 - 0.3, rcam(T4 - 0.3)[0], rcam(T4 - 0.3)[1]), (T4 + 1.6, (-7.5, 14.0, 7.5), (0.2, 3.0, 0.2)), (t_datang + 0.8, (-3.6, HYM + 6.6, 3.0), DZ), (t_timbang, (-3.0, HYM + 5.6, 2.4), (SCL[0] + 0.3, SCL[1], 0.4)),
         (t_kemudian, (-2.8, HYM + 5.4, 2.3), (SCL[0] + 0.4, SCL[1], 0.4)), (t_ambil + 0.8, (-1.4, HYM + 6.2, 2.6), (SD[0] - 0.4, SD[1], 0.3)), (T5 - 0.3, (-1.0, HYM + 5.6, 2.3), (SD[0] - 0.4, SD[1], 0.3)),
         (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
    return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dusk"]
    if t < T4: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < T5: return pmix("day", "dusk", (t - T4) / 6.0)
    return pmix("dusk", "day", (t - T5) / 1.2)
run(dict(S=S, tag="jbr", out=os.environ.get("OUT", "jabir.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Dibeli, ", INK), ("dibayar", GOLDT)], 330), (t_pulang0 - 0.1, [("kemudian ", INK), ("dipulangkan", GOLDT)], 462)],
    labels=[("Pelana unta", None, (SD[0], SD[1], 0.5), 0.9, T2 - 0.4, INK), ("Rombongan", None, mainp, t_dalam + 0.6, t_turun, GOLDT), ("Ketinggalan", None, lagp, t_tinggal - 0.2, t_cucuk, REDT),
            ("Terus laju", None, lagp, t_laju - 0.2, T3 - 0.2, GRN), ("Madinah", None, (0, 0, 1.4), T4 + 0.8, t_datang + 0.4, INK),
            ("Timbangan", None, (SCL[0], SCL[1], 1.0), t_timbang - 0.3, t_kemudian, INK), ("Pelana unta", None, (SD[0], SD[1], 0.5), t_ambil, T5 - 0.4, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_dalam - 0.2, [("Jabir ", GOLDT), ("bin Abdullah", INK)]), (t_letih - 0.4, t_turun - 0.2, [("Unta keletihan, ", INK), ("ketinggalan", REDT)]),
          (t_cucuk - 0.1, t_laju - 0.5, [("Dicucuk dengan ", INK), ("tongkat Baginda", GOLDT)]), (t_laju - 0.4, T3 - 0.2, [("Unta itu ", INK), ("terus laju", GRN)]),
          (t_mahukah - 0.1, t_jual - 0.6, [("\u201cMahukah engkau ", INK), ("menjual untamu?\u201d", GOLDT)]), (t_jual - 0.5, T4 - 0.2, [("Dijual ", INK), ("kepada Baginda", GOLDT)]),
          (T4 + 0.2, t_suruh - 0.2, [("Setibanya ", INK), ("di Madinah", GOLDT)]), (t_suruh - 0.1, t_kemudian - 0.2, [("Bilal ", GOLDT), ("menimbang bayarannya", INK)]),
          (t_ambil - 0.1, t_harga - 0.2, [("\u201cAmbillah ", INK), ("untamu\u201d", GOLDT)]), (t_harga - 0.1, t_hadis - 0.2, [("\u201cdan harganya ", INK), ("juga milikmu\u201d", GRN)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Bermurah hati ", GRN), ("ketika berurus niaga", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Bermurah hatilah ketika berurus niaga", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_cucuk + 0.5, 0.35]], "ticks": [t_timbang + 0.25 * k for k in range(4)], "riser_end": t_ambil, "shimmer": t_harga + 0.8, "pop": [t_follow, t_untuk]}))
