# Sirah: khutbah Rasulullah di Arafah, Haji Wada' (hadis Jabir, riwayat Muslim). TANPA sebarang susuk: Rasulullah dan para sahabat TIDAK digambarkan
# dalam apa-apa bentuk (tiada blok khas, tiada unta, tiada titik atau cahaya yang menandakan kedudukan Baginda). Jemaah hanya blok kecil yang sekata
# di seluruh padang, tanpa pusat. Pesanan khutbah hanya kad teks terapung; soal jawab hanya kapsyen.
# JANGAN label Masjid Namirah atau Jabal Rahmah sebagai tempat khutbah; jangan tulis bilangan jemaah atau jarak (sumber bercanggah).
# Orientasi: +y utara. Padang Arafah di asalan; peta ringkas (Madinah di utara, Makkah di selatan, laut di barat) dibina jauh di x = MX.
from ezlib import *
random.seed(110)
SC = [["Apakah pesanan Rasulullah", "dalam khutbah di Arafah?"],
      ["Tahun kesepuluh Hijrah.", "Inilah haji baginda", "yang pertama dan terakhir", "selepas berhijrah ke Madinah."],
      ["Pada hari Arafah,", "baginda berkhutbah kepada jemaah", "yang sangat ramai."],
      ["Antara pesanannya:", "darah dan harta kamu terpelihara.", "Bertakwalah kepada Allah", "dalam urusan wanita.", "Dan aku tinggalkan kepada kamu", "Kitab Allah."],
      ["Kemudian baginda bertanya,", "dan mereka menjawab:", "kami bersaksi,", "engkau telah menyampaikan.", "Baginda berkata:", "Ya Allah, saksikanlah.", "Hadis riwayat Muslim.", "Beberapa bulan kemudian,", "baginda wafat."],
      ["Hari ini, padang Arafah", "boleh anda ziarahi", "ketika di Makkah.", "Pengajarannya: hormati nyawa dan harta", "sesama manusia.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-khutbah-arafah.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_inilah = S.t("Inilah", 1); t_haji = S.t("haji", 1); t_pertama = S.t("pertama", 1); t_mad = S.t("Madinah", 1)
t_arafah = S.t("Arafah", 2); t_jemaah = S.t("jemaah", 2); t_ramai = S.t("ramai", 2)
t_darah = S.t("darah", 3); t_takwa = S.t("Bertakwalah", 3); t_aku = S.t("aku", 3); t_kitab = S.t("Kitab", 3)
t_tanya = S.t("bertanya", 4); t_mereka = S.t("mereka", 4); t_kami = S.t("kami", 4); t_engkau = S.t("engkau", 4); t_berkata = S.t("Baginda", 4, 1); t_ya = S.t("Ya", 4); t_saksi = S.t("saksikanlah", 4)
t_hadis = S.t("Hadis", 4); t_beberapa = S.t("Beberapa", 4); t_wafat = S.t("wafat", 4)
t_hari = S.t("Hari", 5); t_ziarah = S.t("boleh", 5); t_peng = S.t("Pengajarannya", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
MX = 400.0; MK, MD = (MX + 5.0, -13.0), (MX + 2.0, 22.0)        # peta ringkas: Makkah di selatan, Madinah di utara
PEAKS = [(42 * math.cos(a) * random.uniform(0.9, 1.2), 4 + 42 * math.sin(a) * random.uniform(0.9, 1.2), random.uniform(4, 8), random.uniform(6, 9)) for a in [0.2 + 6.283 * k / 13 for k in range(13)]]
PEAKS = [(px, py, 1.5 + 0.2 * ph, pr + 3.0) for px, py, ph, pr in PEAKS]   # semakan Zaid: rabung rendah dan sekata, tiada satu bukit pun yang menonjol (tiada bukit sebagai tempat khutbah)
MPEAKS = [(MX + random.uniform(15, 36), random.uniform(-40, 44), random.uniform(1.5, 4), random.uniform(3, 5)) for _ in range(22)]
def coast(y): return -17 + 2.2 * math.sin(y * 0.14) + 1.2 * math.sin(y * 0.37 + 1)
def hgt(x, y):
    if x > 200:   # kawasan peta
        xr = x - MX
        if xr < coast(y): return -0.25
        z = 0.3 + 0.2 * math.sin(xr * 0.21 + 1.3) * math.cos(y * 0.17)
        for px, py, ph, pr in MPEAKS:
            z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
        return z * min(1.0, (xr - coast(y)) / 5.0)
    r = math.hypot(x, y - 4); k = min(1.0, max(0.0, (r - 25.0) / 9.0)); z = 0.05 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.5 * k * (1 + 0.5 * math.sin(x * 0.6 + y * 0.45))
    for px, py, ph, pr in PEAKS: z += k * ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z
def col(x, y, z):
    if x > 200 and x - MX < coast(y): return (58, 132, 176)
    k = min(1.0, max(0.0, (z - 0.7) / 4.5)); return np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 90.0]) * k
ROUTE = [MD, (MX + 6.0, 11.0), (MX + 2.5, -2.0), MK]                # garisan emas Madinah ke Makkah (ilustrasi sahaja)
# Jemaah: blok kecil sahaja, bertabur sekata dalam kelompok di seluruh padang (tiada pusat, tiada blok khas)
def mk_crowd():
    sc = Scene(); cl = []; base = []
    while len(cl) < 70:
        a = random.uniform(0, 6.283); r = math.sqrt(random.random()); x, y = 16.5 * r * math.cos(a), 5 + 17.5 * r * math.sin(a)
        if all(math.hypot(x - cx, y - cy) > 2.6 for cx, cy in cl): cl.append((x, y))
    for cx, cy in cl:
        for _ in range(random.randint(13, 19)):
            x, y = cx + random.gauss(0, 1.05), cy + random.gauss(0, 1.05); tone = random.uniform(0.86, 1.0); warm = random.random() < 0.18
            c = (206 * tone, 178 * tone, 140 * tone) if warm else (246 * tone, 242 * tone, 232 * tone)
            sc.box(x, y, hgt(x, y), 0.26, 0.26, random.uniform(0.3, 0.4), c, rot=random.uniform(0, 1.5)); base += [(x, y, hgt(x, y))] * 5
    for _ in range(46):   # khemah zaman itu: piramid kain kecil (ilustrasi)
        a = random.uniform(0, 6.283); r = random.uniform(0.25, 1.12); x, y = 17.5 * r * math.cos(a), 5 + 18.5 * r * math.sin(a); tone = random.uniform(0.85, 1.0)
        sc.pyramid(x, y, hgt(x, y), random.uniform(0.7, 1.0), random.uniform(0.7, 0.95), (200 * tone, 170 * tone, 128 * tone), rot=random.uniform(0, 1.5)); base += [(x, y, hgt(x, y))] * 4
    A, _ = sc.arrays(); return A, np.array(base)[:, None, :]
CROWD, CB = mk_crowd()
class Dyn:   # jemaah (tatasusunan siap) + geometri dinamik. Apabila padang kosong, setiap blok mengecil SEKATA ke titik tapaknya (bukan leper), supaya tidak kelihatan seperti kepingan rata
    def __init__(s, d, k): s.d, s.k = d, k; s.P = True
    def arrays(s):
        A = None
        if s.k > 0.03:
            P = CB + (CROWD[0] - CB) * s.k; A = [P] + CROWD[1:6] + [P.mean(axis=1)]
        if s.d.P:
            B, _ = s.d.arrays(); A = B if A is None else [np.concatenate((a, b)) for a, b in zip(A, B)]
        if A is None: A = [a[:0] for a in CROWD]
        return A, None
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=84.0); terrain(sc, hgt, col, n=46, ext=62.0, cx=MX)
    # peta: Makkah (dengan Kaabah) dan Madinah (dengan pokok kurma)
    city(sc, hgt, MK[0], MK[1], 5.0, 70, hole=1.6); zk = hgt(*MK); sc.box(MK[0], MK[1], zk, 1.1, 1.1, 1.3, (26, 24, 26), top=(40, 38, 40)); sc.box(MK[0], MK[1], zk + 0.9, 1.14, 1.14, 0.12, (212, 170, 70))
    city(sc, hgt, MD[0], MD[1], 4.6, 60)
    for _ in range(40): palm(sc, hgt, MD[0] + random.uniform(-7, 7), MD[1] + random.uniform(-6, 7))
    # Arafah hari ini (muncul pada T6): khemah putih, jalan dan pokok; tiada orang
    sc.quad((-19, -13, 0.07), (19, -13, 0.07), (19, 24, 0.07), (-19, 24, 0.07), (232, 214, 178), layer=1, ds=True, t=T6)
    for x0, x1, y0, y1 in ((-19, 19, 4.6, 6.2), (-19, 19, -5.4, -3.8), (-19, 19, 14.6, 16.2), (-1.0, 1.0, -13, 24)): sc.quad((x0, y0, 0.09), (x1, y0, 0.09), (x1, y1, 0.09), (x0, y1, 0.09), (150, 148, 150), layer=1, ds=True, t=T6)
    for i in range(14):
        for j in range(15):
            x, y = -16.9 + 2.6 * i, -11.5 + 2.4 * j
            if abs(x) < 2.4 or min(abs(y - 5.4), abs(y + 4.6), abs(y - 15.4)) < 1.9: continue
            tone = random.uniform(0.95, 1.0); sc.box(x, y, 0.07, 2.0, 1.7, 0.55, (238 * tone, 236 * tone, 230 * tone), t=T6); sc.pyramid(x, y, 0.62, 1.32, 0.5, (252 * tone, 251 * tone, 247 * tone), rot=math.pi / 4, t=T6)
    for k in range(34):
        for sx_ in (-1.5, 1.5):
            x, y = sx_, -12.5 + 1.08 * k; sc.box(x, y, 0.07, 0.12, 0.12, 0.6, (104, 76, 54), t=T6); sc.box(x, y, 0.62, 0.62, 0.62, 0.5, (60, 132 * random.uniform(0.9, 1.1), 84), rot=random.uniform(0, 1.5), t=T6)
    return sc
def dynamic(t):
    d = Scene(); glows = []
    if T2 <= t < T3:   # garisan emas membesar dari Madinah ke Makkah; tiada penanda bergerak
        u = smooth((t - (T2 + 0.5)) / max(0.5, t_haji + 0.6 - T2 - 0.5)); n = int(u * 90)
        for k in range(n):
            a, b = polyline(ROUTE, k / 90.0), polyline(ROUTE, (k + 1.04) / 90.0); dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / ln * 0.3, dx / ln * 0.3
            za, zb = hgt(*a) + 0.14, hgt(*b) + 0.14; d.quad((a[0] - nx, a[1] - ny, za), (b[0] - nx, b[1] - ny, zb), (b[0] + nx, b[1] + ny, zb), (a[0] + nx, a[1] + ny, za), (255, 206, 96), emit=True, ds=True)
    k = 0.0 if (T2 <= t < T3 or t >= T6) else 1 - smooth((t - t_beberapa - 0.15) / 0.7)   # padang kosong semula: hilang cepat dan sekata, lama sebelum "wafat"
    return Dyn(d, k), glows
C = (0, 5, 1.2)
K = [(0.0, (-10, -32, 5.0), (0, -14, 0)), (T2 - 0.02, (-6, -32, 5.5), (0, -14, 0)),   # kamera rendah dan menunduk: jemaah di tengah bingkai, tanah lapang di hadapan untuk label
     (T2, (MX + 2, -70, 56), (MX + 3.5, -5, 0)), (T3 - 0.02, (MX + 6, -66, 52), (MX + 3.5, -4, 0)),
     (T3, (-2, -32, 5.0), (0, -14, 0)), (T4 - 0.2, (-6, -33, 6.0), (0, -13, 0)), (t_darah, (-3, -35, 18), (0, 5, 3.0)), (T5 - 0.2, (5, -35, 20), (0, 5, 3.0)),
     (T5 + 1.8, (8, -33, 15), (0, 5, 1.6)), (t_ya, (10, -31, 12), (0, 6, 1.4)), (T6 - 0.02, (11, -30, 11), (0, 6, 1.2)),   # semakan Zaid: kamera ke padang dan jemaah, bukan ke bukit
     (T6, (-12, -31, 13), (0, 3, 0.5)), (t_peng, (-5, -34, 17), (0, 3, 0.5)), (S.END, (5, -35, 19), (0, 3, 0.5))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T5: return PAL["day"]
    if t < T6: return pmix(pmix("day", "dusk", (t - T5 - 0.5) / (t_saksi - T5)), "night", (t - t_beberapa) / max(0.8, T6 - 0.4 - t_beberapa))
    return pmix("dawn", "day", (t - T6) / 2.5)
# tiga pesanan: kad teks terapung di atas padang (kedudukan 3D, TANPA titik penanda supaya tiada apa-apa yang menunjuk ke mana-mana tempat)
CARDS = [(t_darah, (("Darah dan harta ", INK), ("terpelihara", GRN)), (-1.6, 5, 12.4)), (t_takwa, (("Bertakwa ", GRN), ("dalam urusan wanita", INK)), (1.6, 5, 8.3)), (t_kitab - 0.15, (("Kitab Allah", GOLDT),), (0, 5, 4.2))]
CEND = t_mereka - 0.35   # kad kekal sebentar selepas ayat ketiga supaya sempat dibaca
PLAB = [(0.6, T2 - 0.3), (t_arafah, T4 - 0.3)]   # label "Padang Arafah": pil sahaja di tanah lapang hadapan, TANPA titik atau garis penunjuk, jauh dari mana-mana bukit
def overlay(base, d, t, proj):
    for t0, t1 in PLAB:
        if t0 <= t <= t1 + 0.3: paste(base, pill((("Padang Arafah", GOLDT),), 34), W / 2, PLY, clamp((t1 + 0.3 - t) / 0.3), max(0.05, back((t - t0) / 0.35)))
    if not (T4 < t < CEND): return
    for t0, parts, anc in CARDS:
        if t < t0 - 0.05: continue
        p = proj(anc)
        if not p: continue
        im = pill(parts, 42, pad=(40, 22)); x = min(W - im.width / 2 + 6, max(im.width / 2 - 6, p[0])); y = min(1170, max(500, p[1]))
        paste(base, im, x, y, clamp((CEND - t) / 0.25), max(0.05, back((t - t0 + 0.05) / 0.4)))
PLY = 1235   # kedudukan skrin tetap, di atas tanah lapang hadapan (bawah jemaah, atas kapsyen)
run(dict(S=S, tag="ar", out=os.environ.get("OUT", "arafah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0060,
    hook=[(0.1, [("Khutbah di ", INK), ("Arafah", GOLDT)], 330)],
    labels=[("Madinah", None, (MD[0], MD[1], 1.6), T2 + 0.5, T3 - 0.3, GRN), ("Makkah", None, (MK[0], MK[1], 1.8), T2 + 0.9, T3 - 0.3, INK),
            ("Haji Wada'", None, (MX + 4.2, 4.5, 0.5), t_haji + 0.1, T3 - 0.3, GOLDT),
            ("Padang Arafah", "hari ini", (0, 12, 1.2), T6 + 0.6, t_peng - 0.3, GOLDT)],
    caps=[(T2 + 0.3, t_pertama - 0.3, [("Tahun ke-10 ", GOLDT), ("Hijrah", INK)]), (t_pertama - 0.1, T3 - 0.2, [("Pertama dan terakhir ", GOLDT), ("selepas hijrah", INK)]),
          (t_jemaah - 0.1, T4 - 0.2, [("Jemaah yang ", INK), ("sangat ramai", GOLDT)]), (T4 + 0.2, CEND - 0.25, [("Antara ", INK), ("pesanannya", GOLDT)]),
          (t_mereka - 0.1, t_kami - 0.15, [("Mereka ", INK), ("menjawab", GOLDT)]), (t_kami - 0.05, t_engkau - 0.15, [("Kami ", INK), ("bersaksi", GRN)]), (t_engkau - 0.05, t_berkata - 0.2, [("Engkau telah ", INK), ("menyampaikan", GRN)]),
          (t_ya - 0.1, t_hadis - 0.2, [("Ya Allah, ", GOLDT), ("saksikanlah", INK)]), (t_hadis, t_beberapa - 0.2, [("Hadis riwayat ", INK), ("Muslim", GRN)]),
          (t_beberapa + 0.1, T6 - 0.2, [("Beberapa bulan ", GOLDT), ("kemudian", INK)]),
          (t_ziarah - 0.1, t_peng - 0.3, [("Boleh ", INK), ("anda ziarahi", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Hormati ", GRN), ("nyawa dan harta", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Hormati nyawa dan harta sesama manusia",
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_ramai, 0.3], [t_wafat, 0.35]], "ticks": [t_haji, t_darah, t_takwa, t_kitab], "riser_end": t_saksi, "shimmer": T6 + 0.1, "pop": [t_follow, t_untuk]}))
