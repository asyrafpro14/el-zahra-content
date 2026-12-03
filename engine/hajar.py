# Sirah: Hajar dan air zamzam, asal sa'i (Bukhari 3364). TANPA sebarang susuk: Nabi Ibrahim, Nabi Ismail dan Hajar TIDAK digambarkan dalam apa-apa bentuk
# (tiada blok, tiada cahaya berbentuk orang). Perjalanan Safa ke Marwah hanya garisan emas di tanah dengan pembilang 1 hingga 7.
# JANGAN tambah malaikat, hentakan kaki bayi, atau Kaabah berdiri pada zaman itu (hadis menyebut tapaknya sahaja).
# Orientasi sama seperti PRESET masa: +y utara. Safa di selatan (y negatif), Marwah di utara, tapak Kaabah di barat, zamzam di antara Kaabah dan laluan sa'i.
from ezlib import *
random.seed(87)
SC = [["Sa'i yang anda lakukan bermula", "dengan langkah seorang ibu."],
      ["Nabi Ibrahim meninggalkan Hajar", "dan bayinya, Ismail,", "di lembah Makkah,", "yang ketika itu tiada penduduk", "dan tiada air."],
      ["Hajar bertanya:", "adakah Allah yang memerintahkan ini?", "Baginda menjawab: ya.", "Kata Hajar: kalau begitu,", "Dia tidak akan mensia-siakan kami."],
      ["Apabila air habis,", "Hajar mendaki Safa,", "kemudian ke Marwah,", "mencari pertolongan,", "sebanyak tujuh kali.", "Rasulullah bersabda,", "itulah asal sa'i manusia", "di antara kedua-duanya.", "Hadis riwayat Bukhari."],
      ["Kemudian, air zamzam terpancar."],
      ["Hari ini, anda bersa'i", "di laluan yang sama.", "Pengajarannya: tawakal itu berusaha sehabis daya,", "sambil yakin kepada Allah.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-hajar-dan-zamzam.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_lembah = S.t("lembah", 1); t_tiada = S.t("tiada", 1); t_air0 = S.t("air", 1)
t_tanya = S.t("bertanya", 2); t_adakah = S.t("adakah", 2); t_jawab = S.t("menjawab", 2); t_kalau = S.t("kalau", 2); t_dia = S.t("Dia", 2)
t_habis = S.t("habis", 3); t_safa = S.t("Safa", 3); t_marwah = S.t("Marwah", 3); t_tujuh = S.t("tujuh", 3); t_sabda = S.t("bersabda", 3); t_asal = S.t("asal", 3); t_hadis = S.t("Hadis", 3)
t_zam = S.t("zamzam", 4); t_pancar = S.t("terpancar", 4)
t_hari = S.t("Hari", 5); t_laluan = S.t("laluan", 5); t_peng = S.t("Pengajarannya", 5); t_sambil = S.t("sambil", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
SY, KX, KY = 7.6, -5.4, -2.0; ZX, ZY = -3.4, -2.6        # Safa (0, -SY), Marwah (0, +SY), tapak Kaabah, telaga zamzam
SAFA, MARWAH = (0.0, -SY - 0.6), (0.0, SY + 0.6)
PEAKS = [(34 * math.cos(a) * random.uniform(0.9, 1.25), 34 * math.sin(a) * random.uniform(0.9, 1.25), random.uniform(6, 11), random.uniform(7, 10)) for a in [0.3 + 6.283 * k / 10 for k in range(10)]]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) * min(1.0, math.hypot(x, y) / 14.0)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2)) * min(1.0, max(0.0, (math.hypot(x, y) - 13.0) / 8.0))
    z += 2.7 * math.exp(-((x / 2.3) ** 2 + ((y - SAFA[1]) / 2.0) ** 2)) + 2.1 * math.exp(-((x / 2.1) ** 2 + ((y - MARWAH[1]) / 1.8) ** 2))   # bukit Safa dan Marwah
    return z + 0.3 * math.exp(-(((x - KX) / 1.3) ** 2 + ((y - KY) / 1.3) ** 2))   # tapak Kaabah: busut rendah sahaja
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.7) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
LAP0, LAP1 = t_safa - 0.1, T5 - 0.5; LD = (LAP1 - LAP0) / 7.0     # tujuh perjalanan: Safa ke Marwah = 1, Marwah ke Safa = 2, ... berakhir di Marwah
CITY = []
def mk_city():
    for _ in range(900):
        a = random.uniform(0, 6.283); r = random.uniform(13.5, 24); x, y = -2 + r * math.cos(a), r * math.sin(a) * 0.95; sx, sy = random.uniform(1.0, 2.0), random.uniform(1.0, 2.0)
        if any(abs(x - px) < (sx + ps) / 2 + 0.3 and abs(y - py) < (sy + pq) / 2 + 0.3 for px, py, ps, pq, _, _ in CITY): continue
        CITY.append((x, y, sx, sy, random.uniform(0.9, 2.4), random.uniform(0.88, 1.08)))
        if len(CITY) >= 120: break
mk_city()
TAWAF = [(random.uniform(2.1, 3.5), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(60)]
SAI = [(random.uniform(0, 2), random.uniform(0.060, 0.085), random.uniform(0.5, 1.4)) for _ in range(110)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=66, ext=84.0)
    return sc
def strip(d, x, y0, y1, w, colr, emit=True, n=14):
    for i in range(n):
        ya, yb = lerp(y0, y1, i / n), lerp(y0, y1, (i + 1) / n)
        d.quad((x - w, ya, hgt(x, ya) + 0.06), (x + w, ya, hgt(x, ya) + 0.06), (x + w, yb, hgt(x, yb) + 0.06), (x - w, yb, hgt(x, yb) + 0.06), colr, layer=1, ds=True, emit=emit)
def dynamic(t):
    d = Scene(); glows = []; modern = t >= t_hari
    if not modern:   # satu pokok berhampiran tapak (hadis: di bawah sebatang pokok); zaman dahulu sahaja
        st_ = random.getstate(); random.seed(5); palm(d, hgt, ZX - 0.9, ZY + 0.5); random.setstate(st_)
    if not modern and t > LAP0:   # garisan emas: tujuh perjalanan, setiap satu garisan selari; tiada susuk
        for k in range(7):
            u = clamp((t - LAP0 - k * LD) / (LD * 0.92))
            if u <= 0: break
            x = (k - 3) * 0.16; a, b = (SAFA[1], MARWAH[1]) if k % 2 == 0 else (MARWAH[1], SAFA[1])
            strip(d, x, a, lerp(a, b, smooth(u)), 0.05, (255, 206, 96) if u < 1 else (226, 176, 80), n=max(2, int(16 * u)))
    wz = ease((t - t_zam) / 0.9)   # zamzam: riak air biru di dasar lembah
    if wz > 0.03 and not modern:
        zz = hgt(ZX, ZY)
        for i, (rr, cc) in enumerate(((1.25, (70, 150, 210)), (0.85, (110, 190, 236)), (0.45, (200, 236, 250)))):
            r_ = rr * wz * (1 + 0.05 * math.sin(t * 5 + i)); d.pyramid(ZX, ZY, zz + 0.05 + 0.01 * i, r_, 0.02, cc, n=12, emit=True, ds=True)
        sp = clamp((t - t_pancar) / 0.5)
        if sp > 0: d.pyramid(ZX, ZY, zz + 0.06, 0.16, 0.9 * math.sin(math.pi * min(1.0, sp * 0.8 + 0.2)) + 0.25, (190, 230, 250), n=6, emit=True)
        glows.append((ZX, ZY, zz + 0.4, 1.6 * wz + 0.2 * math.sin(t * 4)))
    if modern:
        s = ease((t - t_hari) / 0.5)
        d.quad((-12, -11.5, 0.34), (5, -11.5, 0.34), (5, 11.5, 0.34), (-12, 11.5, 0.34), (236, 226, 204), layer=1, ds=True)
        z0 = 0.34
        d.box(KX, KY, z0, 1.5, 1.5, 1.8 * s, (26, 24, 26), top=(40, 38, 40)); d.box(KX, KY, z0 + 1.25 * s, 1.54, 1.54, 0.16, (212, 170, 70))
        for i in range(9): a_ = math.pi * i / 8.0; d.box(KX + 0.95 * math.cos(a_), KY + 0.75 + 0.95 * math.sin(a_), z0, 0.36, 0.12, 0.3, (250, 248, 242), rot=a_ + math.pi / 2)   # Hijr Ismail di sisi utara
        d.quad((-1.7, -SY - 1.6, z0 + 0.02), (1.7, -SY - 1.6, z0 + 0.02), (1.7, SY + 1.6, z0 + 0.02), (-1.7, SY + 1.6, z0 + 0.02), (250, 248, 242), layer=1, ds=True)
        for sx_ in (-1.7, 1.7): d.box(sx_, 0, z0, 0.14, 2 * SY + 3.2, 0.5, (228, 220, 200))
        for x, y, sx, sy, h, tone in CITY: d.box(x, y, hgt(x, y) - 0.1, sx, sy, h * s, (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone))
        for r, ph, sp in TAWAF:   # tawaf LAWAN ARAH JAM
            ang = ph + t * 0.45 * sp; d.box(KX + r * math.cos(ang), KY + r * math.sin(ang), z0 + 0.03, 0.2, 0.2, 0.3, (248, 246, 240), rot=ang)
        for ph, v, xo in SAI:   # jemaah bersa'i ulang-alik: ke Marwah di sebelah kanan arah, balik di sebelah lain
            u = (ph + t * v) % 2.0; s_ = u if u < 1 else 2 - u; nd = 1 if u < 1 else -1
            d.box(xo * nd, -SY + 2 * SY * s_, max(z0, hgt(0, -SY + 2 * SY * s_)) + 0.05, 0.2, 0.2, 0.3, (248, 246, 240))
    return d, glows
K = [(0.0, (8, -27, 10), (0, 0, 0.8)), (T2 - 0.2, (6, -25, 9), (0, 0, 0.8)), (T2 + 1.4, (2, -31, 19), (-1.5, 0, 0.3)), (t_tiada, (-3, -32, 20), (-1.5, 0, 0.3)),
     (T3 - 0.2, (-7, -31, 19), (-1.5, 0, 0.3)), (T3 + 1.5, (ZX + 7, ZY - 9, 5.5), (ZX, ZY, 0.4)), (t_kalau, (ZX + 4, ZY - 10, 5.0), (ZX, ZY, 0.4)), (T4 - 0.2, (ZX + 1, ZY - 10.5, 5.0), (ZX, ZY, 0.4)),
     (t_safa, (6, -22, 9), (0, -3, 0.8)), (t_marwah + 0.8, (5, -26, 14), (0, 0.5, 0.6)), (t_sabda, (-1, -27, 15), (0, 0.5, 0.6)), (T5 - 0.3, (-5, -26, 14), (0, 1, 0.6)),
     (T5 + 0.9, (ZX + 6, ZY - 7, 4.6), (ZX, ZY, 0.3)), (T6 - 0.2, (ZX + 5, ZY - 6.4, 4.2), (ZX, ZY, 0.3)), (T6 + 1.6, (6, -30, 18), (-1.8, 0.5, 0.3)),
     (t_peng, (9, -28, 16), (-1.8, 0.5, 0.3)), (t_follow, (12, -27, 16), (-1.8, 0.5, 0.3)), (S.END, (14, -26, 16), (-1.8, 0.5, 0.3))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T4: return pmix("dawn", "day", (t - T2) / 3.0)
    if t < T5: return pmix("day", "dusk", (t - t_sabda) / 3.0)
    if t < T6: return pmix("dusk", "dawn", (t - T5) / 1.2)
    return pmix("dawn", "day", (t - T6) / 2.0)
def overlay(base, d, t, proj):
    if LAP0 + 0.1 < t < T5 - 0.1:
        k = min(7, int((t - LAP0) / LD) + 1); a = clamp((t - LAP0 - 0.1) / 0.25) * clamp((T5 - 0.1 - t) / 0.25)
        paste(base, pill(((str(k), GOLDT), (" daripada 7", INK)), 62, pad=(46, 26)), W / 2, 330, a, 1 + 0.12 * max(0.0, 1 - ((t - LAP0) % LD) / 0.25))
run(dict(S=S, tag="hj", out=os.environ.get("OUT", "hajar.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0058,
    hook=[(0.1, [("Asal ", INK), ("sa'i anda", GOLDT)], 330)],
    labels=[("Safa", None, (0, SAFA[1], 1.8), 0.6, T2 - 0.3, GOLDT), ("Marwah", None, (0, MARWAH[1], 1.5), 0.9, T2 - 0.3, GOLDT),
            ("Lembah Makkah", "tiada penduduk, tiada air", (-1.5, 0, 0.3), t_lembah + 0.3, T3 - 0.3, INK),
            ("Safa", None, (0, SAFA[1], 1.8), t_safa - 0.2, T5 - 0.4, GOLDT), ("Marwah", None, (0, MARWAH[1], 1.5), t_marwah - 0.2, T5 - 0.4, GOLDT),
            ("Zamzam", None, (ZX, ZY, 0.5), t_zam + 0.2, T6 - 0.3, (40, 110, 170)),
            ("Safa", None, (0, SAFA[1], 1.8), t_laluan, t_peng - 0.3, GOLDT), ("Marwah", None, (0, MARWAH[1], 1.5), t_laluan, t_peng - 0.3, GOLDT)],
    caps=[(t_adakah - 0.1, t_jawab - 0.2, [("Adakah Allah yang ", INK), ("memerintahkan ini?", GOLDT)]), (t_jawab + 0.5, t_kalau - 0.3, [("Jawapannya: ", INK), ("ya", GRN)]),
          (t_dia - 0.1, T4 - 0.2, [("Dia tidak akan ", INK), ("mensia-siakan kami", GRN)]), (T4 + 0.2, t_safa - 0.3, [("Air ", INK), ("habis", REDT)]),
          (T6 + 0.3, t_peng - 0.3, [("Laluan ", INK), ("yang sama", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Berusaha, ", INK), ("dan yakin kepada Allah", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Tawakal: berusaha sehabis daya, yakin kepada Allah", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_habis, 0.4], [t_pancar, 0.5]], "ticks": [LAP0 + k * LD for k in range(7)], "riser_end": t_pancar, "shimmer": t_pancar + 0.1, "pop": [t_follow, t_untuk], "water": True}))
