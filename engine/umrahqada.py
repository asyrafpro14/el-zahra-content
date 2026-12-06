# Sirah: Umrah Qada dan asal ramal (sekitar tahun 7 Hijrah; Bukhari 4256, Muslim 1266). TANPA sebarang susuk: Rasulullah dan para sahabat TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, tiada cahaya berbentuk orang). Kaum Muslimin hanya blok kecil seperti jemaah PRESET haram; perjalanan hanya garisan emas.
# JANGAN tambah: tempat musyrikin memerhati (sumber bercanggah), blok di bukit, bilangan sahabat, label kompas, bulan, idtiba', lokasi Hudaibiyah.
# Orientasi: +y utara, +x timur. Hijr Ismail di sisi +y Kaabah, sudut Hajarul Aswad di (+x, -y). Tawaf LAWAN ARAH JAM (sudut bertambah dengan masa).
from ezlib import *
random.seed(77)
SC = [["Kenapa jemaah lelaki berlari-lari anak", "pada tiga pusingan pertama tawaf?"],
      ["Jawapannya bermula sekitar tahun ketujuh Hijrah.", "Setahun selepas Perjanjian Hudaibiyah,", "Rasulullah dan para sahabat", "memasuki Makkah untuk umrah."],
      ["Musyrikin Makkah berkata:", "mereka datang dalam keadaan lemah,", "kerana demam Yathrib."],
      ["Maka Rasulullah memerintahkan para sahabat", "berlari-lari anak", "pada tiga pusingan pertama tawaf.", "Baginda tidak memerintahkannya", "pada semua pusingan,", "kerana kasihan kepada mereka.", "Hadis riwayat Bukhari dan Muslim."],
      ["Selepas tiga hari,", "kaum Muslimin meninggalkan Makkah."],
      ["Hari ini, amalan itu kekal sunat", "bagi jemaah lelaki,", "pada tawaf yang diikuti sa'i.", "Pengajarannya: tunjukkan kekuatan", "dengan cara yang tenang dan bermaruah.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-umrah-qada-asal-ramal.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_tiga0 = S.t("tiga", 0); t_sekitar = S.t("sekitar", 1); t_tahun = S.t("tahun", 1); t_setahun = S.t("Setahun", 1); t_memasuki = S.t("memasuki", 1); t_makkah = S.t("Makkah", 1)
t_mereka = S.t("mereka", 2); t_lemah = S.t("lemah", 2); t_kerana0 = S.t("kerana", 2)
t_perintah = S.t("memerintahkan", 3); t_lari = S.t("berlari-lari", 3); t_baginda = S.t("Baginda", 3); t_semua = S.t("semua", 3); t_kerana = S.t("kerana", 3); t_hadis = S.t("Hadis", 3)
t_tiga5 = S.t("tiga", 4); t_tinggal = S.t("meninggalkan", 4)
t_hari = S.t("Hari", 5); t_sunat = S.t("sunat", 5); t_pada = S.t("pada", 5); t_peng = S.t("Pengajarannya", 5); t_tenang = S.t("tenang", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
KS, KH = 2.4, 2.8; HX = KS / 2                       # Kaabah (ilustrasi)
A0 = -math.pi / 4                                   # arah sudut Hajarul Aswad dari pusat: pusingan dikira dari sini
HJR, HJY = 1.15, HX + 0.1                            # tembok Hijr Ismail (hari ini): jejari dan pusat lengkung; hujung luar paling jauh = 2.53 dari pusat Kaabah
RMIN = 3.3                                          # jejari tawaf minimum: semua blok sentiasa di LUAR tembok Hijr
MD = (5.0, 40.0)                                    # Madinah (peta ringkas, bukan skala sebenar); Makkah di (0, 0)
ROUTE = [(MD[0] - 0.5, MD[1] - 4.0), (6.5, 30.0), (1.5, 23.0), (-2.0, 16.0), (1.0, 9.5), (1.2, 4.8)]
BACK = [(-1.2, 4.8), (-2.0, 10.0), (-5.0, 17.0), (-1.5, 24.0), (3.5, 30.0), (MD[0] - 2.0, MD[1] - 4.0)]
PEAKS = [(28 * math.cos(a) * random.uniform(0.95, 1.25), 28 * math.sin(a) * random.uniform(0.95, 1.25), random.uniform(5, 9) * (0.0 if abs(a - 1.57) < 0.75 else 1.0), random.uniform(6, 9)) for a in [0.4 + 6.283 * k / 9 for k in range(9)]]
FAR = [(random.choice((-1, 1)) * random.uniform(15, 40) + 2, random.uniform(22, 84), random.uniform(2.5, 6.5), random.uniform(3.5, 6.0)) for _ in range(34)]
def hgt(x, y):
    z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    z *= min(1.0, max(0.0, (math.hypot(x, y) - 9.0) / 8.0)); f = 0.0
    for px, py, ph, pr in FAR: f += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z + f * min(1.0, max(0.0, (math.hypot(x - MD[0], y - MD[1]) - 8.0) / 6.0))
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 5.0)); return np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
TAWAF = [(random.uniform(RMIN + 0.05, 6.4), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(150)]   # jemaah hari ini
GRP = [(random.uniform(RMIN, 5.3), random.uniform(0.0, 1.5), random.uniform(0, 6.283)) for _ in range(44)]            # kaum Muslimin (blok sahaja): jejari, sudut di belakang, fasa
HL0, HLD = 0.7, 1.4                                 # hook: tiga gelang emas (pembilang 1, 2, 3)
RUN0, RUN1 = t_perintah - 0.2, t_baginda + 1.7      # babak 4: tiga pusingan berlari-lari anak (bukan pecut), kemudian perlahan
WSLOW = 0.5
def theta(t):   # sudut kumpulan: sentiasa BERTAMBAH dengan masa (lawan arah jam)
    if t <= RUN0: return 0.0
    if t <= RUN1: return 6 * math.pi * (t - RUN0) / (RUN1 - RUN0)
    return 6 * math.pi + WSLOW * (t - RUN1)
def p_go(t): return 0.97 * smooth((t - t_sekitar + 0.2) / (t_makkah + 0.5 - t_sekitar + 0.2))
def p_back(t): return 0.74 * smooth((t - t_tinggal + 0.5) / (T6 + 0.4 - t_tinggal + 0.5))
def build():
    sc = Scene(); terrain(sc, hgt, col, n=72, ext=90.0, cx=2.0, cy=22.0); city(sc, hgt, 0, 0, 19.0, 150, hole=10.5)
    city(sc, hgt, MD[0], MD[1], 5.0, 60)
    for _ in range(46): palm(sc, hgt, MD[0] + random.uniform(-8, 8), MD[1] + random.uniform(-7, 7))
    return sc
def line(d, P, u, w, colr, n=90):   # garisan emas di tanah (tiada susuk)
    m = max(1, int(n * u)); pts = [polyline(P, u * i / m) for i in range(m + 1)]
    for i in range(m):
        a, b = pts[i], pts[i + 1]; dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / ln * w, dx / ln * w; za, zb = hgt(*a) + 0.25, hgt(*b) + 0.25
        d.quad((a[0] - nx, a[1] - ny, za), (b[0] - nx, b[1] - ny, zb), (b[0] + nx, b[1] + ny, zb), (a[0] + nx, a[1] + ny, za), colr, layer=3, ds=True, emit=True)
def ring(d, r, a0, a1, colr, w=0.06):
    n = max(1, int(40 * (a1 - a0) / 6.283))
    for i in range(n):
        p, q = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        d.quad(((r - w) * math.cos(p), (r - w) * math.sin(p), 0.07), ((r + w) * math.cos(p), (r + w) * math.sin(p), 0.07), ((r + w) * math.cos(q), (r + w) * math.sin(q), 0.07), ((r - w) * math.cos(q), (r - w) * math.sin(q), 0.07), colr, ds=True, emit=True)
def kaabah(d):   # Kaabah hari ini: setiap dinding = tiga quad SESATAH (hitam, jalur emas, hitam) + bumbung. Tiada kotak emas berasingan,
    h = (KS + 0.04) / 2; z1 = KH * 0.68; z2 = z1 + 0.24; z3 = KH + 0.1; c = [(-h, -h), (h, -h), (h, h), (-h, h)]   # jadi jalur emas tidak boleh dilukis di atas bumbung dari mana-mana sudut kamera
    d.quad(*[(x, y, z3) for x, y in c], (40, 38, 40))
    for i in range(4):
        a, b = c[i], c[(i + 1) % 4]
        for za, zb, colr in ((0, z1, (26, 24, 26)), (z1, z2, (212, 170, 70)), (z2, z3, (26, 24, 26))): d.quad((a[0], a[1], za), (b[0], b[1], za), (b[0], b[1], zb), (a[0], a[1], zb), colr)
def dynamic(t):
    d = Scene(); glows = []; modern = t < T2 or t >= t_hari
    if modern:
        d.quad((-7.4, -7.4, 0.03), (7.4, -7.4, 0.03), (7.4, 7.4, 0.03), (-7.4, 7.4, 0.03), (238, 232, 218), layer=1, ds=True)
        kaabah(d)
        for i in range(13):   # Hijr Ismail: tembok rendah melengkung di sisi utara (+y)
            a_ = math.pi * i / 12.0; d.box(HJR * math.cos(a_), HJY + HJR * math.sin(a_), 0, 0.33, 0.14, 0.4, (250, 248, 242), rot=a_ + math.pi / 2)
        for r, ph, sp in TAWAF:   # tawaf LAWAN ARAH JAM: sudut bertambah dengan masa
            ang = ph + t * 0.42 * sp; d.box(r * math.cos(ang), r * math.sin(ang), 0.05, 0.22, 0.22, 0.32, (248, 246, 240), rot=ang)
        if t < T2:   # hook: tiga gelang emas dilukis lawan arah jam, bermula dari arah sudut Hajarul Aswad
            for k in range(3):
                u = clamp((t - HL0 - k * HLD) / HLD)
                if u > 0: ring(d, 2.82 + 0.14 * k, A0, A0 + 6.283 * u, (255, 206, 96) if u < 1 else (226, 176, 80))
        return d, glows
    d.box(0, 0, 0, KS, KS, KH, (176, 150, 122), top=(200, 176, 146))   # Kaabah zaman itu (ilustrasi ringkas)
    if T2 + 0.2 < t < T3 + 0.5: line(d, ROUTE, p_go(t), 0.5, (255, 206, 96))
    if t > t_tinggal - 0.5: line(d, BACK, p_back(t), 0.5, (255, 206, 96))
    s = ease((t - T4 - 0.3) / 0.5) * (1 - smooth((t - (T5 - 0.1)) / 0.6))   # kaum Muslimin: blok kecil sahaja, tiada blok yang dibezakan
    if s > 0.03:
        th = theta(t); fast = RUN0 < t < RUN1
        for r, off, ph in GRP:
            ang = A0 - off + th; z = 0.03 + (0.08 * abs(math.sin(t * 10 + ph)) if fast else 0.0)
            d.box(r * math.cos(ang), r * math.sin(ang), z, 0.24 * s, 0.24 * s, 0.34 * s, (248, 246, 240), rot=ang)
    return d, glows
MAP = ((3.0, -50.0, 80.0), (3.0, 14.0, 0.0))
K = [(0.0, (16.5, -10.5, 10.5), (0, 0, 1.3)), (T2 - 0.2, (17.5, -8.0, 10.0), (0, 0, 1.3)),
     (T2 + 1.6, MAP[0], MAP[1]), (t_makkah, (3.0, -48.0, 77.0), (3.0, 14.0, 0.0)), (T3 - 0.2, (3.0, -46.0, 74.0), (2.5, 13.0, 0.0)),
     (T3 + 1.8, (19, -25, 9.5), (0, 0, 2.6)), (t_kerana0, (23, -20, 9.0), (0, 0, 2.6)), (T4 - 0.2, (25, -17, 9.0), (0, 0, 2.6)),
     (T4 + 1.4, (9.5, -14.5, 12.5), (0, 0, 0.6)), (t_baginda, (11.5, -13.5, 12.5), (0, 0, 0.6)), (T5 - 0.2, (13.5, -12.0, 12.0), (0, 0, 0.6)),
     (T5 + 1.6, (2.0, -44.0, 70.0), (2.0, 13.0, 0.0)), (T6 - 0.1, (3.0, -50.0, 80.0), (3.0, 14.0, 0.0)),
     (T6 + 1.6, (14, 18, 13.5), (0, 0, 1.2)), (t_peng, (10.5, 20, 13), (0, 0, 1.2)), (t_follow, (7, 21.5, 14), (0, 0, 1.2)), (S.END, (5, 22, 15), (0, 0, 1.2))]   # penutup dari sisi utara: tembok Hijr kelihatan
CA, CB = T6 - 0.1, T6 + 1.6   # peralihan peta -> penutup: lengkung mengelilingi sisi timur (azimut -90 -> 52 darjah), TIDAK melintas tepat di atas Kaabah (ufuk tidak senget)
def cam(t):
    if CA < t < CB:
        u = smooth((t - CA) / (CB - CA)); az = lerp(-math.pi / 2, math.atan2(18.0, 14.0), u); rad = lerp(64.0, math.hypot(14.0, 18.0), u); g = np.array([3.0, 14.0, 0.0]) * (1 - u) + np.array([0.0, 0.0, 1.2]) * u
        return g + np.array([rad * math.cos(az), rad * math.sin(az), lerp(80.0, 12.3, u)]), g
    return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["day"]
    if t < T3: return pmix("day", "dawn", (t - T2) / 1.5)
    if t < T4: return pmix("dawn", "war", min(0.5, (t - T3) / 3.0))
    if t < T5: return pmix(pmix("dawn", "war", 0.5), "day", (t - T4) / 1.5)
    if t < T6: return pmix("day", "dusk", (t - T5) / 1.5)
    return pmix("dusk", "day", (t - T6) / 1.5)
GREY = (176, 168, 156)
def overlay(base, d, t, proj):
    if HL0 < t < T2 - 0.1:   # hook: pembilang 1, 2, 3
        k = min(3, int((t - HL0) / HLD) + 1); a = clamp((t - HL0) / 0.25) * clamp((T2 - 0.1 - t) / 0.25)
        paste(base, pill((("Pusingan  ", INK), ("1", GOLDT), ("   2", GOLDT if k >= 2 else GREY), ("   3", GOLDT if k >= 3 else GREY)), 50, pad=(44, 22)), W / 2, 452, a, 1 + 0.10 * max(0.0, 1 - ((t - HL0) % HLD) / 0.25))
    if RUN0 < t < RUN1:   # babak 4: pembilang pusingan kumpulan
        k = min(3, int(theta(t) / 6.2832) + 1); a = clamp((t - RUN0) / 0.25) * clamp((RUN1 - t) / 0.25); ld = (RUN1 - RUN0) / 3.0
        paste(base, pill((("Pusingan ", INK), (str(k), GOLDT), (" daripada 3", INK)), 62, pad=(46, 26)), W / 2, 330, a, 1 + 0.12 * max(0.0, 1 - ((t - RUN0) % ld) / 0.25))
    if t_sunat < t < t_peng - 0.2:   # ayat hukum: rujuk mutawwif
        a = clamp((t - t_sunat) / 0.3) * clamp((t_peng - 0.2 - t) / 0.25)
        paste(base, pill((("Rujuk mutawwif anda untuk situasi khusus", INK),), 34, pad=(34, 18), kind="med"), W / 2, 446, a)
run(dict(S=S, tag="uq", out=os.environ.get("OUT", "umrahqada.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0044,
    hook=[(0.1, [("Kenapa ", INK), ("berlari-lari anak?", GOLDT)], 330)],
    labels=[("Madinah", None, (MD[0], MD[1], 1.8), T2 + 1.2, T3 - 0.3, INK), ("Makkah", None, (0, 0, KH + 0.3), t_memasuki, T3 - 0.3, INK),
            ("3 pusingan pertama", "berlari-lari anak", (0, 0, KH + 0.2), RUN0 + 0.2, RUN1 - 0.1, GOLDT),
            ("3 hari", "di Makkah", (0, 0, KH + 0.3), t_tiga5 - 0.1, T6 - 0.3, GOLDT), ("Madinah", None, (MD[0], MD[1], 1.8), t_tinggal + 0.3, T6 - 0.3, INK)],
    caps=[(t_sekitar - 0.1, t_setahun - 0.15, [("Sekitar ", INK), ("tahun ke-7 Hijrah", GOLDT)]), (t_setahun - 0.05, T3 - 0.2, [("Setahun ", INK), ("selepas Hudaibiyah", GOLDT)]),
          (t_mereka - 0.1, t_kerana0 - 0.15, [("Mereka datang ", INK), ("dalam keadaan lemah", REDT)]), (t_kerana0 - 0.05, T4 - 0.2, [("kerana ", INK), ("demam Yathrib", REDT)]),
          (RUN1 + 0.1, t_kerana - 0.15, [("Bukan pada ", INK), ("semua pusingan", GOLDT)]), (t_kerana - 0.05, t_hadis - 0.15, [("Kerana ", INK), ("kasihan kepada mereka", GRN)]),
          (t_hadis - 0.05, T5 - 0.2, [("Hadis riwayat ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (T6 + 0.3, t_pada - 0.15, [("Sunat ", GRN), ("bagi jemaah lelaki", INK)]), (t_pada - 0.05, t_peng - 0.3, [("Pada tawaf ", INK), ("yang diikuti sa'i", GOLDT)]),
          (t_peng + 0.2, t_follow - 0.2, [("Kuat, ", INK), ("tenang dan bermaruah", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Tunjukkan kekuatan dengan tenang dan bermaruah", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_lemah, 0.4], [RUN0, 0.4]], "ticks": [HL0 + k * HLD for k in range(3)] + [RUN0 + k * (RUN1 - RUN0) / 3.0 for k in range(3)],
            "riser_end": RUN0, "shimmer": t_hari + 0.1, "pop": [t_follow, t_untuk]}))
