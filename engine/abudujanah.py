# Stok 2 Jan 2027 (siri "Sirah 3D"): Abu Dujanah dan pedang di Uhud. Lafaz HR Muslim sahaja (skrip lulus Zaid 2 Jan 2027).
# TANPA manusia: Rasulullah SAW dan para sahabat TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda).
# Pedang ialah OBJEK yang terapung sendiri (tiada sesiapa memegangnya); pasukan hanya blok berbendera hijau; nama hanya teks.
# Tiada pertempuran, tiada Quraisy, tiada darah. Maksud "haknya" TIDAK ditafsir. Jalur pada blok Abu Dujanah hanyalah penanda visual (warna: BAND).
# Orientasi (sama seperti uhud.py): +y utara, +x timur. Jabal Uhud ialah rabung panjang di utara (y ~ 44); Madinah di selatan (y ~ -25).
from ezlib import *
random.seed(23)
SC = [["Di Uhud, semua tangan dihulurkan", "untuk mengambil sebilah pedang.", "Kemudian satu soalan membuatkan semua orang", "menahan diri."],
      ["Rasulullah memegang pedang itu dan bertanya:", "siapa mahu mengambil pedang ini daripadaku?", "Masing-masing berkata:", "saya, saya."],
      ["Baginda bertanya lagi:", "siapa mahu mengambilnya", "dengan menunaikan haknya?", "Semua menahan diri."],
      ["Lalu Abu Dujanah berkata:", "saya akan mengambilnya dengan haknya.", "Beliau mengambilnya dan berjuang dengannya.", "Hadis riwayat Muslim."],
      ["Pengajarannya:", "amanah bukan untuk direbut,", "tetapi untuk ditunaikan.", "Amanah apa yang sedang anda pikul?", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-dujanah-pedang-uhud.json")); T1, T2, T3, T4, T5 = S.TS
t_untuk = S.t("untuk"); t_kemudian = S.t("Kemudian"); t_menahan1 = S.t("menahan")
t_siapa = S.t("siapa", 1); t_masing = S.t("Masing-masing", 1); t_saya = S.t("saya", 1); t_saya2 = S.t("saya", 1, 1)
t_siapa2 = S.t("siapa", 2); t_dengan = S.t("dengan", 2); t_semua = S.t("Semua", 2)
t_abu = S.t("Abu", 3); t_saya3 = S.t("saya", 3); t_beliau = S.t("Beliau", 3); t_ambil = S.t("mengambilnya", 3, 1); t_juang = S.t("berjuang", 3); t_hadis = S.t("Hadis", 3)
t_peng = S.t("Pengajarannya", 4); t_amanah = S.t("amanah", 4); t_tetapi = S.t("tetapi", 4); t_amanah2 = S.t("Amanah", 4, 1); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
BAND = (186, 50, 44)   # jalur penanda pada blok Abu Dujanah (tukar di sini jika penyemak mahu warna lain)
HX, HY = 15.0, 8.0     # bukit kecil di timur (tidak dilabel; skrip tidak menyebutnya)
def hill(x, y): return 2.4 * math.exp(-(((x - HX) / 3.4) ** 2 + ((y - HY) / 2.6) ** 2))
def uh(x, y): return math.exp(-((y - 44) / 9.0) ** 2) * (15 + 5 * math.sin(x * 0.16 + 1) + 3 * math.sin(x * 0.47)) / (1 + (abs(x) / 48.0) ** 4)
def hgt(x, y):
    n = 0.3 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.18 * math.sin(x * 0.53 + y * 0.41)
    flat = 0.12 if (-18 < x < 28 and -10 < y < 28) else 1.0; d = math.hypot(x, y - 5)
    return n * flat + uh(x, y) + hill(x, y) + max(0.0, (d - 64) / 10.0) ** 1.6 * 6
def col(x, y, z):
    m = min(1.0, uh(x, y) / 5.0); return np.array([226, 190, 140.0]) * (1 - m) + np.array([156, 92, 74.0]) * m * (0.85 + 0.15 * math.sin(x * 0.7 + y))
def hcol(x, y, z):
    if hill(x, y) < 0.12: return None
    k = min(1.0, hill(x, y) / 1.6); return np.array([222, 186, 138.0]) * (1 - k) + np.array([166, 124, 92.0]) * k
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=82.0, cy=5.0); patch(sc, hgt, hcol, HX - 7, HX + 7, HY - 6, HY + 6)
    city(sc, hgt, 5, -27, 6.5, 120)
    for _ in range(80):
        a = random.uniform(0, 6.3); r = random.uniform(7, 12); palm(sc, hgt, 5 + r * math.cos(a), -27 + r * math.sin(a))
    for _ in range(45):
        x, y = random.uniform(-40, 44), random.uniform(-16, 32)
        if (-13 < x < 13 and -6 < y < 27) or hill(x, y) > 0.1: continue
        s_ = random.uniform(0.3, 0.9); tone = random.uniform(0.8, 1.1); sc.box(x, y, hgt(x, y) - 0.05, s_, s_, s_ * 0.6, (150 * tone, 118 * tone, 92 * tone), rot=random.uniform(0, 3))
    return sc
SW = (0.0, 10.0)   # tempat pedang terapung, di hadapan saf
NC, NR, BIG = 12, 6, 1.25
MUS = [(-8.25 + 1.5 * c + random.uniform(-0.12, 0.12), 15.5 + 1.2 * r + random.uniform(-0.08, 0.08), r, random.uniform(0, 6.3), random.random()) for r in range(NR) for c in range(NC)]
AD = 7   # baris hadapan, lajur ke-8: blok Abu Dujanah (serupa blok lain sehingga namanya disebut)
ADT = (0.9, 12.4)
def surge(t, rr):   # 0..1: mara ke arah pedang
    a = 0.55 * smooth((t + 0.6 - rr * 0.5) / 1.0) * (1 - smooth((t - t_menahan1 + 0.25 - rr * 0.2) / 0.6)) if t < T2 else 0.0
    b = smooth((t - t_saya + 0.15 - rr * 0.45) / 0.6) * (1 - smooth((t - t_dengan - rr * 0.5) / 0.9)) if t >= T2 else 0.0
    return max(a, b)
def still(t):   # masa animasi bendera: dibekukan ketika "menahan diri"
    if t_menahan1 + 0.4 <= t < T2: return t_menahan1 + 0.4
    if t_semua + 0.5 <= t < T5: return t_semua + 0.5
    return t
def ad_pos(t):
    x, y = MUS[AD][0], MUS[AD][1]; u = smooth((t - t_abu + 0.1) / 1.2); x, y = lerp(x, ADT[0], u), lerp(y, ADT[1], u)
    return x, y - 3.0 * smooth((t - t_juang + 0.1) / max(0.6, T5 - t_juang))
def sword_pos(t):
    ax, ay = ad_pos(t); u = smooth((t - t_ambil + 0.1) / 0.9)
    return lerp(SW[0], ax + 0.62, u), lerp(SW[1], ay - 0.05, u), lerp(1.15, 0.75, u) + 0.07 * math.sin(t * 2.1), u
def sword(d, x, y, z0, rot, s=1.0):   # objek sahaja: hulu emas, bilah kotak kelabu cerah
    G, G2 = (214, 166, 62), (246, 208, 104)
    d.box(x, y, z0, 0.17 * s, 0.17 * s, 0.14 * s, G, rot=rot, top=G2); d.box(x, y, z0 + 0.14 * s, 0.09 * s, 0.09 * s, 0.40 * s, (120, 84, 50), rot=rot)
    d.box(x, y, z0 + 0.54 * s, 0.50 * s, 0.13 * s, 0.09 * s, G, rot=rot, top=G2); z = z0 + 0.63 * s
    for k, w in enumerate((0.21, 0.20, 0.19, 0.175, 0.155)):
        d.box(x, y, z, w * s, 0.05 * s, 0.38 * s, (208, 212, 222), rot=rot, top=(236, 238, 244)); d.box(x, y, z, 0.035 * s, 0.062 * s, 0.38 * s, (240, 242, 248), rot=rot); z += 0.38 * s
    ca, sa = math.cos(rot), math.sin(rot); hw = 0.0775 * s
    d.tri((x - hw * ca, y - hw * sa, z), (x + hw * ca, y + hw * sa, z), (x, y, z + 0.30 * s), (226, 230, 238), ds=True)
def dynamic(t):
    d = Scene(); glows = []; ts = still(t)
    for k, (x, y, r, ph, rr) in enumerate(MUS):
        if k == AD and t >= t_abu - 0.1:
            ax, ay = ad_pos(t); mv = (t < t_abu + 1.1) or (t_juang - 0.1 < t < T5 - 0.1); z = hgt(ax, ay) + (0.07 * abs(math.sin(t * 9 + ph)) if mv else 0)
            unit(d, hgt, ax, ay, t, ph, MUSB, MUSF, 1.0, hop=mv, big=BIG)
            b = back((t - t_abu + 0.1) / 0.4); d.box(ax, ay, z + 0.10 * BIG, 0.42 * BIG + 0.06 * b, 0.42 * BIG + 0.06 * b, 0.11 * BIG * b, BAND)
            continue
        u = surge(t, rr); f = max(0.0, 3.1 - 0.45 * r); moving = 0.03 < u < 0.97
        unit(d, hgt, x - x * 0.22 * u * (f / 3.1), y - f * u, ts, ph, MUSB, MUSF, 1.0, hop=moving, big=BIG)
    sx, sy, sz, ug = sword_pos(t); rot = 0.35 * math.sin(t * 0.8 + 0.4) * (1 - ug) + 0.5 * ug
    ss = 0.74 - 0.16 * ug; sword(d, sx, sy, sz, rot, ss)
    gl = (1.0 + 0.12 * math.sin(t * 3)) * (1 - 0.45 * smooth((t - t_semua) / 0.6) * (1 - smooth((t - t_abu) / 0.8)))
    glows.append((sx, sy - 0.1, sz + 1.55 * ss, 1.0 * gl))
    return d, glows
def ad_anchor(t):
    x, y = ad_pos(t); return (x, y, 1.75)
def sw_anchor(t):
    x, y, z, u = sword_pos(t); return (x, y, z + 2.1)
K = [(-1.2, (2.4, 4.6, 1.2), (0, 10, 2.05)), (t_untuk, (0.8, 4.2, 1.5), (0, 10, 2.05)), (t_kemudian + 0.4, (-2.0, 3.8, 2.2), (0, 10.5, 1.8)), (T2 - 0.2, (-3.0, 3.0, 3.0), (0, 11, 1.3)),
     (T2 + 1.3, (7.0, 1.0, 5.6), (0, 10.8, 0.7)), (t_masing, (5.6, 1.8, 5.0), (0, 10.8, 0.7)), (T3 - 0.2, (3.8, 2.8, 4.2), (0, 11, 0.8)),
     (T3 + 1.3, (-6.5, 1.5, 5.6), (0, 11, 0.6)), (t_dengan, (-5.6, 1.0, 6.2), (0, 11, 0.5)), (t_semua + 0.8, (-3.0, -1.0, 8.0), (0, 12, 0.0)), (T4 - 0.2, (-1.5, -1.5, 8.5), (0, 12, 0.0)),
     (t_abu + 0.5, (5.6, 6.0, 3.6), (0.9, 12.2, 0.7)), (t_ambil, (5.2, 4.6, 3.6), (0.6, 11.4, 0.7)), (t_juang, (5.4, 4.2, 3.4), (1.1, 11.6, 0.6)), (T5 - 0.2, (6.2, 1.6, 3.8), (1.2, 9.6, 0.5)),
     (T5 + 1.6, (7, -12, 13), (0, 24, 1.5)), (t_amanah2, (9, -16, 15), (0, 26, 2.0)), (S.END, (11, -20, 17), (0, 28, 2.5))]
def cam(t): return camera(K, t, lift=0)
DIM = pmix("day", "dusk", 0.45)
def env(t):
    if t < T2: return pmix("dawn", "day", (t + 1.0) / 6.0)
    if t < T4: return pmix("day", DIM, (t - t_semua + 0.2) / 1.0)
    if t < T5: return pmix(DIM, "day", (t - t_abu) / 1.2)
    return pmix("day", "dawn", (t - T5) / 2.5)
run(dict(S=S, tag="adj", out=os.environ.get("OUT", "abudujanah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0075, pilot=True,
    hook=[(-0.6, [("Siapa mahu ", INK), ("pedang ini?", GOLDT)], 330)],
    labels=[("Pedang", None, sw_anchor, T2 + 1.0, t_siapa - 0.3, GOLDT), ("Abu Dujanah", None, ad_anchor, t_abu + 0.1, T5 - 0.4, REDT),
            ("Jabal Uhud", None, (0, 35, 7.3), T5 + 1.2, t_follow - 0.3, INK)],
    caps=[(t_siapa - 0.1, t_masing - 0.2, [("Siapa mahu ", INK), ("pedang ini?", GOLDT)]), (t_saya - 0.1, T3 - 0.3, [("“Saya, ", INK), ("saya”", GRN)]),
          (t_siapa2 - 0.1, t_semua - 0.2, [("Dengan menunaikan ", INK), ("haknya?", GOLDT)]), (t_semua - 0.1, T4 - 0.3, [("Semua ", INK), ("menahan diri", REDT)]),
          (t_saya3 - 0.1, t_beliau - 0.2, [("“Saya, ", INK), ("dengan haknya”", GOLDT)]), (t_hadis - 0.1, T5 - 0.3, [("HR ", INK), ("Muslim", GOLDT)]),
          (t_amanah - 0.1, t_amanah2 - 0.2, [("Amanah: ", INK), ("untuk ditunaikan", GOLDT)]), (t_amanah2 - 0.1, t_follow - 0.2, [("Amanah apa ", INK), ("yang anda pikul?", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Amanah bukan direbut, tetapi ditunaikan",
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_saya, 0.45], [t_semua, 0.6], [t_abu, 0.5]], "ticks": [t_kemudian, t_siapa, t_saya2, t_siapa2],
            "riser_end": t_semua, "shimmer": t_ambil, "water": False, "pop": [t_follow, t_travel]}))
