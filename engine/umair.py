# Sirah: Umair bin al-Humam dan kurma yang dibuang di Badar (Sahih Muslim, riwayat Anas). Kad "HR Muslim" tanpa nombor.
# TANPA manusia: Rasulullah SAW dan Umair RA TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, tangan, bayang, blok tunggal atau cahaya penanda).
# Nama hanya teks pada pil kapsyen. Yang bergerak hanya biji kurma di atas kain, dan dua kumpulan blok berbendera (saf Muslimin hijau, Quraisy merah).
# Syurga TIDAK digambarkan: ketika "seluas langit dan bumi" hanya langit menjadi cerah dan kamera menunjukkan ufuk yang luas.
# Pembukaan ialah bayangan awal (kurma dibuang); kisah diulang ikut susunan hadis, dan kurma dibuang semula selepas "itu hidup yang panjang".
# Orientasi: +y utara. Saf Muslimin di utara dekat telaga, Quraisy datang dari selatan di sebalik bukit pasir (ilustrasi, bukan skala sebenar).
from ezlib import *
random.seed(1901)
SC = [["Di tangannya ada beberapa biji kurma.", "Dia baru mula makan,", "kemudian dia membuangnya.", "Kenapa?"],
      ["Ini berlaku di Badar.", "Apabila musuh menghampiri,", "Rasulullah bersabda:", "bangkitlah menuju syurga", "yang luasnya seluas langit dan bumi."],
      ["Umair bin al-Humam bertanya:", "seluas langit dan bumi?", "Baginda menjawab: ya.", "Umair berharap menjadi ahlinya,", "dan baginda memberitahunya", "bahawa dia termasuk ahlinya."],
      ["Lalu Umair berkata:", "jika aku hidup sehingga habis", "makan kurma ini,", "itu hidup yang panjang.", "Hadis riwayat Muslim."],
      ["Pengajarannya:", "jangan tangguhkan kebaikan.", "Kebaikan apa yang sedang anda tangguhkan?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-umair-bin-al-humam.json")); S.DISP[S.wi("Rasulullah", 1)] = "Rasulullah SAW"; T1, T2, T3, T4, T5 = S.TS
t_baru = S.t("baru"); t_kemudian = S.t("kemudian"); t_buang = S.t("membuangnya"); t_kenapa = S.t("Kenapa")
t_badar = S.t("Badar", 1); t_apabila = S.t("Apabila", 1); t_musuh = S.t("musuh", 1); t_rasul = S.t("Rasulullah", 1); t_bangkit = S.t("bangkitlah", 1); t_syurga = S.t("syurga", 1); t_yang = S.t("yang", 1); t_seluas = S.t("seluas", 1)
t_umair = S.t("Umair", 2); t_seluas2 = S.t("seluas", 2); t_baginda = S.t("Baginda", 2); t_ya = S.t("ya", 2); t_harap = S.t("Umair", 2, 1); t_dan = S.t("baginda", 2, 1); t_bahawa = S.t("bahawa", 2)
t_lalu = S.t("Lalu", 3); t_jika = S.t("jika", 3); t_makan = S.t("makan", 3); t_itu = S.t("itu", 3); t_hadis = S.t("Hadis", 3)
t_peng = S.t("Pengajarannya", 4); t_jangan = S.t("jangan", 4); t_apa = S.t("Kebaikan", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
WELLS = [(-4, 14.5), (2.5, 12.5), (-1, 11)]
CL = (10.5, 7.4)                                  # kain kecil dengan kurma, di tepi saf Muslimin
def hgt(x, y):
    n = 0.25 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.15 * math.sin(x * 0.53 + y * 0.41); flat = 0.25 if abs(x) < 15 else 1.0
    side = 6.5 * (1 - math.exp(-(max(0.0, abs(x) - 17) / 7.0) ** 2)) * (0.8 + 0.2 * math.sin(y * 0.2 + x * 0.1))
    dune = 5.5 * math.exp(-((y + 24) / 5.5) ** 2) * (0.85 + 0.15 * math.sin(x * 0.3)); far = min(7.0, max(0.0, (math.hypot(x, y) - 66) / 10.0) ** 1.6 * 6)
    k = smooth((math.hypot(x - CL[0], y - CL[1]) - 5.0) / 4.0)   # pasir rata di sekitar kain supaya kain dan kurma tidak terapung
    return (n * flat) * k + 0.06 * (1 - k) + side + dune + far
def col(x, y, z):
    base = np.array([228, 192, 142.0]); k = min(1.0, max(0.0, (z - 1.2) / 4.0)); return base * (1 - k) + np.array([196, 150, 104.0]) * k
ZC = hgt(*CL)
CR = 0.3; CW_, CH_ = 1.05, 0.8
def cpt(dx, dy):
    ca, sa = math.cos(CR), math.sin(CR); return (CL[0] + dx * ca - dy * sa, CL[1] + dx * sa + dy * ca)
def build():
    sc = Scene(); terrain(sc, hgt, col)
    for wx, wy in WELLS:
        sc.pyramid(wx, wy, 0.05, 1.0, 0.0, (70, 150, 204), n=8, emit=True, layer=1, ds=True)
        for k in range(8):
            a = 2 * math.pi * k / 8; sc.box(wx + 1.15 * math.cos(a), wy + 1.15 * math.sin(a), 0, 0.5, 0.36, 0.34, (170, 150, 128), rot=a + 1.57)
    n = 0
    while n < 22:
        x, y = random.uniform(-10, 3.6), random.uniform(10.5, 21)
        if any(math.hypot(x - wx, y - wy) < 1.8 for wx, wy in WELLS): continue
        palm(sc, hgt, x, y); n += 1
    # kain: jalur tepi emas (empat jalur tidak bertindih) dan bahagian tengah krim
    hw, hh, b = CW_ / 2, CH_ / 2, 0.07; z = ZC + 0.005
    def q(x0, x1, y0, y1, c):
        P = [cpt(x0, y0), cpt(x1, y0), cpt(x1, y1), cpt(x0, y1)]; sc.quad(*[(p[0], p[1], z) for p in P], c, layer=1, ds=True)
    q(-hw + b, hw - b, -hh + b, hh - b, (240, 232, 210))
    for r in ((-hw, hw, -hh, -hh + b), (-hw, hw, hh - b, hh), (-hw, -hw + b, -hh + b, hh - b), (hw - b, hw, -hh + b, hh - b)): q(*r, (196, 160, 92))
    return sc
DATE, DATE2 = (98, 56, 36), (130, 78, 46)
# (dx, dy di atas kain, putaran, arah buang, jarak buang, lengah)
DATES = [(-0.24, 0.12, 0.4, 0.35, 1.0, 0.00), (0.05, 0.2, -0.3, 0.75, 0.7, 0.10), (0.26, 0.02, 1.1, -0.05, 0.75, 0.05), (-0.1, -0.14, 0.1, -0.45, 0.95, 0.16), (0.18, -0.22, -0.8, -0.8, 0.65, 0.22)]
LIFT = 1                                          # biji yang terangkat ketika "baru mula makan"
def date(d, x, y, z, rot):
    ca, sa = math.cos(rot), math.sin(rot); d.box(x, y, z, 0.15, 0.1, 0.085, DATE, top=DATE2, rot=rot)
    for sg in (-1, 1): d.box(x + sg * 0.095 * ca, y + sg * 0.095 * sa, z + 0.012, 0.045, 0.068, 0.058, (84, 48, 32), top=(112, 66, 40), rot=rot)
    d.box(x, y, z + 0.085, 0.09, 0.03, 0.008, (158, 100, 58), rot=rot)
def dates(d, t):
    if t < T2 + 1.0: t0, up = t_buang, 0.3 * smooth((t - t_baru + 0.1) / 0.7) * (1 - smooth((t - t_kemudian) / 0.7))
    else: t0, up = t_itu + 0.1, 0.0
    for i, (dx, dy, rot, da, dist, dl) in enumerate(DATES):
        hx, hy = cpt(dx, dy); u = ease((t - t0 - dl) / 0.95); a = CR + da
        x = hx + dist * u * math.cos(a); y = hy + dist * u * math.sin(a)
        z = ZC + 0.012 + 0.2 * abs(math.sin(u * math.pi * 2.5)) * (1 - u) + (up if i == LIFT else 0.0)
        date(d, x, y, z, rot + 5.0 * u + (0.5 * up if i == LIFT else 0.0))
MUS = [(-5.6 + 1.2 * c + random.uniform(-0.15, 0.15), 5.0 + 1.25 * r + random.uniform(-0.12, 0.12), random.uniform(0, 6.3)) for r in range(4) for c in range(9)]
QUR = [(-11.2 + 1.5 * c + random.uniform(-0.2, 0.2), -1.3 * r + random.uniform(-0.15, 0.15), random.uniform(0, 6.3)) for r in range(7) for c in range(16)]
t_maju = t_itu + 1.0
def my(t): return -5.5 * smooth((t - t_maju) / 3.0)
def qy(t): return -35.0 + 25.0 * smooth((t - (t_musuh - 0.4)) / 3.6)
def dynamic(t):
    d = Scene(); glows = []; y0 = my(t); mm = t_maju < t < t_maju + 3.0
    for x, y, ph in MUS: unit(d, hgt, x, y + y0, t, ph, MUSB, MUSF, 1.0, hop=mm)
    q0 = qy(t); qm = t_musuh - 0.4 < t < t_musuh + 3.2
    qs = smooth((t - (t_musuh - 0.5)) / 0.7)           # Quraisy hanya muncul ketika "musuh menghampiri"
    for x, y, ph in QUR: unit(d, hgt, x, q0 + y, t, ph, QURB, QURF, qs, hop=qm)
    dates(d, t)
    lg = smooth((t - t_syurga) / 2.0) * (1 - smooth((t - (T4 - 0.6)) / 1.0))   # cahaya di ufuk jauh (bukan penanda sesiapa, bukan gambaran syurga)
    if lg > 0.02: glows.append((3, -80, 10, 30.0 * lg * (1 + 0.05 * math.sin(t * 2))))
    return d, glows
CT = (CL[0], CL[1], ZC - 0.05)
def near(a, r, z, dz=0.0): return (CL[0] + r * math.cos(a), CL[1] + r * math.sin(a), ZC + z), (CT[0], CT[1], CT[2] + dz)
K = [(-1.2, *near(3.5, 3.5, 1.5)), (t_baru, *near(3.3, 2.9, 1.2, 0.1)), (t_buang - 0.1, *near(3.15, 3.0, 1.25, 0.1)), (t_kenapa, *near(3.0, 4.3, 1.9)), (T2 - 0.1, *near(2.95, 4.6, 2.0)),
     (T2 + 1.7, (17, 35, 19), (0, 2, 0)), (t_apabila, (15, 36, 18), (0, 0, 0)), (t_musuh + 2.0, (14, 40, 24), (0, -3, 0)), (t_bangkit, (13, 39, 23), (0, -3, 0)),
     (t_yang + 0.8, (9, 40, 7.0), (3, -20, 1.0)), (T3 - 0.1, (9, 39.5, 7.0), (3, -20, 1.5)),
     (t_baginda, (8, 38, 6.8), (2.5, -20, 1.4)), (t_harap + 0.4, (7, 36, 6.6), (2, -20, 1.1)), (t_bahawa, (8, 37.5, 6.8), (2.5, -20, 1.5)), (T4 - 0.5, (8.6, 38.5, 7.0), (3, -20, 1.6)),
     (T4 + 0.15, (CL[0] + 1.5, CL[1] + 8, 5.5), CT), (T4 + 1.3, *near(3.6, 4.2, 1.9)), (t_makan, *near(3.35, 3.0, 1.25, 0.05)), (t_itu, *near(3.25, 3.0, 1.25, 0.05)), (t_itu + 1.0, *near(3.1, 4.2, 1.9)),
     (t_hadis + 0.4, (CL[0] + 11.5, CL[1] + 8, 6.5), (CL[0] - 3.6, CL[1] - 2.5, 0)), (T5 - 0.2, (CL[0] + 12, CL[1] + 7.4, 6.8), (CL[0] - 3.6, CL[1] - 2.9, 0)),
     (T5 + 1.6, *near(2.8, 5.2, 2.5)), (t_follow, *near(3.05, 4.5, 2.1)), (S.END, *near(3.2, 4.2, 2.0))]
def cam(t): return camera(K, t, lift=0)
MORN = pmix("dawn", "day", 0.45)
TENSE = pmix("day", "war", 0.4)
LUM = ((1.0, 0.95, 0.80), (0.58, 0.56, 0.58), (250, 228, 184), (214, 220, 226), (255, 240, 200))   # langit cerah dan ufuk bercahaya (cahaya sahaja)
def env(t):
    if t < T2: return MORN
    if t < t_musuh: return pmix(MORN, "day", (t - T2) / 1.2)
    if t < t_syurga - 0.3: return pmix("day", TENSE, (t - t_musuh) / 2.0)
    if t < T4: return pmix(TENSE, LUM, (t - (t_syurga - 0.3)) / 1.6)
    if t < T5: return pmix(LUM, "day", (t - T4) / 2.0)
    return pmix("day", "dawn", (t - T5) / 1.5)
HAZE = Image.new("RGBA", (W, H), (255, 236, 190, 0)); HAZE.putalpha(Image.fromarray(np.repeat((np.clip((1250 - np.arange(H)) / 650.0, 0, 1) ** 1.3 * 255).astype(np.uint8)[:, None], W, axis=1)))
def overlay(base, d, t, proj):
    # cahaya lembut pada langit dan ufuk ketika "seluas langit dan bumi" (cahaya sahaja, tiada gambaran syurga)
    a = smooth((t - t_syurga) / 1.8) * (1 - smooth((t - (T4 - 0.5)) / 1.2)) * (0.42 + 0.05 * math.sin(t * 1.7))
    if a > 0.01: base.paste(Image.blend(base, Image.new("RGB", (W, H), (255, 236, 190)), a), (0, 0), HAZE)
run(dict(S=S, tag="umr", out=os.environ.get("OUT", "umair.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0062, pilot=True,
    hook=[(-0.6, [("Kenapa kurma ", INK), ("dibuang?", GOLDT)], 330)],
    labels=[("Badar", None, (0, 2, 0.4), t_badar - 0.2, t_musuh - 0.2, GOLDT)],
    caps=[(t_musuh, t_rasul - 0.2, [("Musuh ", REDT), ("menghampiri", INK)]), (t_rasul - 0.1, t_bangkit - 0.3, [("Rasulullah SAW ", INK), ("bersabda", GOLDT)]),
          (t_bangkit - 0.1, t_yang - 0.2, [("Bangkitlah ", INK), ("menuju syurga", GOLDT)]), (t_yang - 0.1, T3 - 0.2, [("Seluas ", INK), ("langit dan bumi", GOLDT)]),
          (t_umair, t_seluas2 - 0.3, [("Umair bin al-Humam ", GOLDT), ("bertanya", INK)]), (t_seluas2 - 0.1, t_baginda - 0.2, [("Seluas ", INK), ("langit dan bumi?", GOLDT)]),
          (t_baginda - 0.1, t_harap - 0.2, [("Baginda menjawab: ", INK), ("ya", GRN)]), (t_harap - 0.1, t_dan - 0.3, [("Berharap ", INK), ("menjadi ahlinya", GOLDT)]),
          (t_bahawa - 0.1, T4 - 0.2, [("Dia ", INK), ("termasuk ahlinya", GRN)]),
          (t_lalu + 0.3, t_jika - 0.2, [("Lalu ", INK), ("Umair berkata", GOLDT)]), (t_jika - 0.1, t_itu - 0.2, [("Sehingga habis ", INK), ("kurma ini", GOLDT)]),
          (t_itu - 0.1, t_hadis - 0.2, [("Itu hidup ", INK), ("yang panjang", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Muslim", GOLDT)]),
          (t_jangan - 0.1, t_apa - 0.2, [("Jangan tangguhkan ", INK), ("kebaikan", GRN)]), (t_apa, t_follow - 0.2, [("Apa yang ", INK), ("anda tangguhkan?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Jangan tangguhkan kebaikan",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_buang + 0.1, 0.45], [t_musuh + 0.8, 0.7], [t_itu + 0.2, 0.45]], "ticks": [t_baru, t_badar, t_ya, t_jika],
            "riser_end": t_syurga, "shimmer": t_yang, "water": False, "pop": [t_follow, t_travel]}))
