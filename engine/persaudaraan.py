# Sirah: persaudaraan Muhajirin dan Ansar, Abdul Rahman bin Auf dan Sa'ad bin Rabi' (hadis riwayat Bukhari). TANPA sebarang susuk dan TANPA blok manusia:
# Rasulullah, Abdul Rahman bin Auf dan Sa'ad bin Rabi' TIDAK digambarkan dalam apa-apa bentuk (tiada blok, tiada bayang, tiada cahaya berbentuk).
# Hanya rumah, kebun kurma, guni, tempayan dan gerai berkanopi. Persaudaraan hanya garisan emas di tanah antara dua rumah.
# Semakan Zaid (6 Dis 2026): label pasar "Pasar" SAHAJA (JANGAN nama Bani Qainuqa'); "Hadis riwayat Bukhari" SAHAJA (JANGAN tambah Muslim);
# JANGAN namakan barang dagangan; JANGAN sebut atau gambarkan isteri, perkahwinan, walimah, emas, kekayaan kemudian hari, tahun, rumah Anas, bilangan orang, "paling kaya".
# Orientasi: +y utara. Madinah lama di asalan (jalan padang pasir dari selatan, pasar di pintu selatan, dua rumah dan kebun di utara);
# Masjid Nabawi hari ini (geometri PRESET madinah dalam tips_batch.py) dibina jauh di x = BX. Matahari hanya cakera cahaya di langit (babak 5).
from ezlib import *
random.seed(126)
SC = [["Anda tiba di kota baru", "tanpa harta,", "lalu ditawarkan separuh kekayaan.", "Apa jawapan anda?"],
      ["Ketika kaum Muhajirin", "tiba di Madinah,", "Rasulullah mempersaudarakan", "Abdul Rahman bin Auf", "dengan Sa'ad bin Rabi',", "seorang Ansar yang berharta."],
      ["Sa'ad menawarkan", "separuh hartanya."],
      ["Abdul Rahman menjawab:", "semoga Allah memberkati", "keluarga dan hartamu,", "tunjukkan aku pasar."],
      ["Dalam hadis riwayat Bukhari,", "beliau pulang hari itu", "dengan sedikit keuntungan,", "dan terus berulang ke pasar."],
      ["Hari ini, di Madinah,", "anda solat bersama saudara seiman", "dari seluruh dunia.", "Pengajarannya: memberi dengan ikhlas,", "dan menerima dengan maruah.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-persaudaraan-muhajirin-ansar.json")); T1, T2, T3, T4, T5, T6 = S.TS
S.DISP[S.wi("Rasulullah", 1)] = "Rasulullah SAW"   # paparan sahaja, seperti taif.py
t_lalu = S.t("lalu"); t_apa = S.t("Apa")
t_madinah = S.t("Madinah", 1); t_rasul = S.t("Rasulullah", 1); t_memp = S.t("mempersaudarakan", 1); t_abdul = S.t("Abdul", 1); t_saad = S.t("Sa'ad", 1); t_seorang = S.t("seorang", 1)
t_separuh = S.t("separuh", 2)
t_semoga = S.t("semoga", 3); t_keluarga = S.t("keluarga", 3); t_tunjuk = S.t("tunjukkan", 3); t_pasar = S.t("pasar", 3)
t_beliau = S.t("beliau", 4); t_sedikit = S.t("sedikit", 4); t_dan5 = S.t("dan", 4); t_terus = S.t("terus", 4)
t_hari = S.t("Hari", 5); t_bersama = S.t("bersama", 5); t_peng = S.t("Pengajarannya", 5); t_dan6 = S.t("dan", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
BX = 400.0                                           # dunia kedua: Masjid Nabawi hari ini
HA, HM = (-2.2, 8.0), (2.0, 8.0)                     # rumah Ansar (dengan kebun di barat) dan rumah Muhajirin
GX0, GX1, GXM, GY0, GY1 = -10.3, -4.3, -7.3, 5.0, 11.0   # kebun kurma; GXM = garisan tengah (separuh)
ROAD = [(0.5, -78.0), (-1.5, -60.0), (1.2, -45.0), (-0.6, -30.0), (0.0, -19.0), (0.0, -15.2)]
LANE = [(-0.1, 5.6), (-0.6, 3.0), (0.8, 0.0), (0.4, -3.0), (0.0, -5.6), (0.0, -10.0)]
LANE_S = [polyline(LANE, i / 60.0) for i in range(61)]
def dlane(x, y): return min(math.hypot(x - a, y - b) for a, b in LANE_S)
STALLS = [(-1.3, -7.0, 1, (168, 70, 58)), (1.3, -8.5, -1, (60, 84, 128)), (-1.3, -10.0, 1, (196, 150, 70)), (1.3, -11.5, -1, (150, 76, 60)), (-1.3, -13.0, 1, (70, 112, 96))]
PEAKS = [(random.uniform(-70, 70), random.uniform(46, 76), random.uniform(4, 9), random.uniform(6, 10)) for _ in range(12)]
def hgt_a(x, y):
    r = math.hypot(x, y); k = clamp((r - 24.0) / 14.0)
    if y < -10: k *= clamp((abs(x) - 2.0) / 7.0)      # jalan padang pasir kekal rata
    z = 0.05 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + k * (0.7 + 0.8 * math.sin(x * 0.13 + 1.0) * math.cos(y * 0.11))
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z + max(0.0, (r - 64) / 10.0) ** 1.5 * 1.6 * (1 + 0.4 * math.sin(math.atan2(y, x) * 9))
def hgt_m(x, y):   # sama seperti PRESET madinah
    r = math.hypot(x, y); return 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * (0.2 if r < 16 else 1.0) + 9 * math.exp(-(((x + 6) / 16.0) ** 2 + ((y - 40) / 7.0) ** 2)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
def hgt(x, y): return hgt_m(x - BX, y) if x > 200 else hgt_a(x, y)
def col(x, y, z):
    if x > 200:
        k = min(1.0, max(0.0, (z - 1.0) / 5.0)); return np.array([224, 190, 142.0]) * (1 - k) + np.array([146, 106, 88.0]) * k
    k = min(1.0, max(0.0, (z - 2.2) / 4.5)); o = 1 - clamp((math.hypot(x, y) - 14.0) / 10.0)
    return (np.array([228, 196, 150.0]) * (1 - o) + np.array([212, 182, 136.0]) * o) * (1 - k) + np.array([150, 110, 90.0]) * k
def strip(sc, P, u0, u1, w, colr, n=60, emit=False, lift=0.06, layer=1):
    pts = [polyline(P, lerp(u0, u1, i / n)) for i in range(n + 1)]
    for i in range(n):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]; L = max(1e-6, math.hypot(xb - xa, yb - ya)); nx, ny = -(yb - ya) / L * w, (xb - xa) / L * w
        sc.quad((xa - nx, ya - ny, hgt(xa, ya) + lift), (xa + nx, ya + ny, hgt(xa, ya) + lift), (xb + nx, yb + ny, hgt(xb, yb) + lift), (xb - nx, yb - ny, hgt(xb, yb) + lift), colr, layer=layer, ds=True, emit=emit)
def frustum(sc, x, y, z0, r0, r1, h, colr, n=8, **k):
    for i in range(n):
        a, b = 6.2832 * i / n, 6.2832 * (i + 1) / n
        sc.quad((x + r0 * math.cos(a), y + r0 * math.sin(a), z0), (x + r0 * math.cos(b), y + r0 * math.sin(b), z0), (x + r1 * math.cos(b), y + r1 * math.sin(b), z0 + h), (x + r1 * math.cos(a), y + r1 * math.sin(a), z0 + h), colr, ds=True, **k)
def sack(sc, x, y, z, s=1.0, rot=0.0, tone=1.0):       # guni (ilustrasi, barang tidak dinamakan)
    sc.box(x, y, z, 0.38 * s, 0.30 * s, 0.34 * s, (182 * tone, 150 * tone, 104 * tone), top=(206 * tone, 176 * tone, 128 * tone), rot=rot)
    sc.box(x, y, z + 0.34 * s, 0.13 * s, 0.13 * s, 0.10 * s, (146 * tone, 116 * tone, 82 * tone), rot=rot)
def jar(sc, x, y, z, s=1.0, tone=1.0):                 # tempayan tanah liat
    c = (170 * tone, 106 * tone, 74 * tone); frustum(sc, x, y, z, 0.09 * s, 0.17 * s, 0.20 * s, c); frustum(sc, x, y, z + 0.20 * s, 0.17 * s, 0.08 * s, 0.20 * s, (188 * tone, 122 * tone, 86 * tone))
    sc.box(x, y, z + 0.40 * s, 0.14 * s, 0.14 * s, 0.05 * s, (140 * tone, 86 * tone, 62 * tone), rot=0.4)
def stall(sc, cx, cy, face, cloth):                    # gerai berkanopi kain; face = arah lorong (+1 timur, -1 barat). TIADA peniaga atau pembeli.
    z = hgt(cx, cy); xb, xf = cx - face * 0.62, cx + face * 0.62; wood = (126, 92, 62)
    for px, ph in ((xb, 1.78), (xf, 1.36)):
        for py in (cy - 0.86, cy + 0.86): sc.box(px, py, z, 0.08, 0.08, ph, wood)
    for i in range(6):   # kanopi berjalur
        ya, yb = cy - 0.98 + 1.96 * i / 6, cy - 0.98 + 1.96 * (i + 1) / 6; c = cloth if i % 2 == 0 else (236, 224, 196)
        sc.quad((xb - face * 0.08, ya, z + 1.80), (xb - face * 0.08, yb, z + 1.80), (xf + face * 0.22, yb, z + 1.34), (xf + face * 0.22, ya, z + 1.34), c, ds=True)
    sc.quad((xb, cy - 0.9, z + 0.45), (xb, cy + 0.9, z + 0.45), (xb, cy + 0.9, z + 1.78), (xb, cy - 0.9, z + 1.78), tuple(0.8 * v for v in cloth), ds=True)   # kain belakang
    sc.box(cx + face * 0.22, cy, z, 0.5, 1.5, 0.48, (150, 112, 76), top=(176, 136, 94))                                      # meja gerai
    for k, dy in enumerate((-0.48, 0.0, 0.48)):          # gulungan kain di atas meja
        c = random.choice([(196, 84, 64), (70, 96, 140), (214, 176, 96), (232, 222, 200), (84, 128, 104)]); sc.box(cx + face * 0.22, cy + dy, z + 0.48, 0.32, 0.26, 0.12, c)
    sack(sc, cx - face * 0.25, cy - 0.62, z, 0.9, rot=0.3, tone=random.uniform(0.9, 1.05)); sack(sc, cx - face * 0.22, cy + 0.15, z, 0.85, rot=-0.2, tone=random.uniform(0.9, 1.05))
    jar(sc, cx - face * 0.2, cy + 0.66, z, 1.0, random.uniform(0.92, 1.05)); jar(sc, cx + face * 0.72, cy + 0.9, z, 0.9, random.uniform(0.92, 1.05))
def avoid(x, y, m=0.0):   # kawasan yang dibiarkan kosong: dua rumah dan kebun, lorong, pasar, jalan padang pasir
    return (-11.6 - m < x < 4.4 + m and 2.6 - m < y < 12.6 + m) or dlane(x, y) < 1.6 + m or (abs(x) < 4.6 + m and -15.8 - m < y < -0.4 + m) or (abs(x) < 2.4 + m and y < -12)
def town(sc, n):
    placed = []
    for _ in range(n * 30):
        a = random.uniform(0, 6.283); r = math.sqrt(random.random()); x, y = 18.0 * r * math.cos(a), 1.0 + 16.0 * r * math.sin(a); sx, sy = random.uniform(0.8, 1.7), random.uniform(0.8, 1.7)
        if avoid(x, y, 0.6) or any(abs(x - px) < (sx + ps) / 2 + 0.25 and abs(y - py) < (sy + pq) / 2 + 0.25 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.55, 1.4); tone = random.uniform(0.88, 1.08)
        sc.box(x, y, hgt(x, y) - 0.1, sx, sy, h, (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone))
        if len(placed) >= n: break
def house(sc, x, y, sx, sy, h, c, upper):
    z = hgt(x, y) - 0.05; top = tuple(min(255, v * 1.14) for v in c); sc.box(x, y, z, sx, sy, h, c, top=top)
    if upper: sc.box(x - sx * 0.22, y + sy * 0.2, z + h, sx * 0.45, sy * 0.5, 0.7, c, top=top)
    sc.box(x + sx * 0.15, y - sy / 2 - 0.02, z, 0.42, 0.05, 0.78, (92, 64, 44))   # pintu di sisi selatan
def mosque(sc, cx, s, wx, wy, dome):   # geometri PRESET madinah (tips_batch.py), dibesarkan s kali
    wx, wy = wx * s, wy * s
    sc.quad((cx - wx - 1.6 * s, -wy - 1.8 * s, 0.04), (cx + wx + 1.6 * s, -wy - 1.8 * s, 0.04), (cx + wx + 1.6 * s, wy + 1.8 * s, 0.04), (cx - wx - 1.6 * s, wy + 1.8 * s, 0.04), (236, 226, 204), layer=1, ds=True)
    sc.box(cx, 0, 0, 2 * wx, 2 * wy, 1.3 * s, (244, 240, 230), top=(250, 248, 242))
    for dx, dy, rr, hh in dome: sc.pyramid(cx + dx * s, dy * s, 1.3 * s, rr * s, hh * s, (40, 128, 86), n=8)
    for mx, my_ in [(-wx - 0.2 * s, -wy - 0.2 * s), (wx + 0.2 * s, -wy - 0.2 * s), (-wx - 0.2 * s, wy + 0.2 * s), (wx + 0.2 * s, wy + 0.2 * s)]:
        sc.box(cx + mx, my_, 0, 0.4 * s, 0.4 * s, 3.4 * s, (244, 240, 230)); sc.pyramid(cx + mx, my_, 3.4 * s, 0.34 * s, 0.6 * s, (212, 170, 70), n=6)
NG = 12
def build():
    sc = Scene(); terrain(sc, hgt, col, n=66, ext=84.0); terrain(sc, hgt, col, n=60, ext=84.0, cx=BX)
    # ---- Madinah lama ----
    strip(sc, ROAD, 0.0, 1.0, 0.75, (244, 226, 192), n=110); strip(sc, [ROAD[-1], (0.0, -10.0)], 0, 1, 0.75, (244, 226, 192), n=8); strip(sc, LANE, 0.0, 1.0, 0.5, (240, 222, 188), n=50)
    town(sc, 150)
    house(sc, HA[0], HA[1], 2.6, 2.2, 1.5, (214, 174, 128), True); house(sc, HM[0], HM[1], 1.9, 1.7, 1.15, (198, 166, 130), False)
    cw = (GX1 - GX0) / NG; ch = (GY1 - GY0) / NG
    for i in range(NG):       # tanah kebun; separuh timur bertukar warna emas apabila dibahagi (sel yang sama, sedikit lebih tinggi)
        for j in range(NG):
            xa, ya = GX0 + cw * i, GY0 + ch * j; g = random.uniform(0.92, 1.08)
            sc.quad((xa, ya, 0.07), (xa + cw, ya, 0.07), (xa + cw, ya + ch, 0.07), (xa, ya + ch, 0.07), (104 * g, 150 * g, 84 * g), layer=1, ds=True)
            if i >= NG // 2: sc.quad((xa, ya, 0.11), (xa + cw, ya, 0.11), (xa + cw, ya + ch, 0.11), (xa, ya + ch, 0.11), (222 * g, 190 * g, 106 * g), layer=1, ds=True, t=t_separuh + 0.15 + 0.5 * j / NG)
    for (x, y, sx, sy) in ((GX0 - 0.1, (GY0 + GY1) / 2, 0.16, GY1 - GY0 + 0.36), (GX1 + 0.1, (GY0 + GY1) / 2, 0.16, GY1 - GY0 + 0.36), ((GX0 + GX1) / 2, GY1 + 0.1, GX1 - GX0 + 0.36, 0.16)):
        sc.box(x, y, 0, sx, sy, 0.3, (190, 152, 110), top=(214, 180, 136))      # tembok rendah kebun (sisi selatan terbuka)
    for px in (-9.6, -8.4, -6.2, -5.0):
        for py in (6.0, 7.5, 9.0, 10.5): palm(sc, hgt, px + random.uniform(-0.12, 0.12), py + random.uniform(-0.12, 0.12))
    n = 0
    while n < 120:            # pokok kurma oasis
        a = random.uniform(0, 6.283); r = random.uniform(5, 25); x, y = r * math.cos(a), 1 + r * math.sin(a) * 0.9
        if avoid(x, y, 0.9): continue
        palm(sc, hgt, x, y); n += 1
    for gx, gy in ((-17.0, -6.0), (16.0, 5.0), (12.0, -13.0)):
        for _ in range(16):
            x, y = gx + random.gauss(0, 2.2), gy + random.gauss(0, 2.2)
            if not avoid(x, y, 0.9): palm(sc, hgt, x, y)
    for _ in range(46):       # batu kecil di padang pasir
        x, y = random.uniform(-26, 26), random.uniform(-70, -20); s_ = random.uniform(0.25, 0.7); tone = random.uniform(0.8, 1.1)
        if abs(x) > 2.6: sc.box(x, y, hgt(x, y) - 0.05, s_, s_, s_ * 0.55, (156 * tone, 124 * tone, 96 * tone), rot=random.uniform(0, 3))
    for cx, cy, face, cloth in STALLS: stall(sc, cx, cy, face, cloth)
    # ---- Masjid Nabawi hari ini (PRESET madinah) ----
    city(sc, hgt, BX, 0, 15.5, 190, hole=7.4); mosque(sc, BX, 1.5, 2.5, 1.8, [(-1.2, 0.4, 0.95, 0.9)])
    for _ in range(80):
        a = random.uniform(0, 6.283); r = random.uniform(17, 27); palm(sc, hgt, BX + r * math.cos(a), r * math.sin(a))
    return sc
SACKS = [(-9.9, 4.35, -1, 0.2, 1.0), (-9.3, 4.4, -1, -0.1, 0.95), (-8.7, 4.3, -1, 0.3, 1.04), (-8.1, 4.4, -1, 0.0, 0.98), (-6.5, 4.4, 1, 0.1, 1.02), (-5.9, 4.3, 1, -0.2, 0.96), (-5.3, 4.4, 1, 0.25, 1.0), (-4.7, 4.35, 1, 0.0, 1.05)]
JARS = [(-9.0, 3.75, -1), (-8.4, 3.8, -1), (-6.2, 3.8, 1), (-5.6, 3.75, 1)]
GAIN = [(0.05, -4.7, 1.45, 0.2, 0.0), (-0.48, -5.2, 1.2, -0.3, 0.14), (0.5, -5.3, 1.1, 0.5, 0.28)]   # beberapa guni kecil: "sedikit keuntungan"
t_cut = t_dan5 - 0.05; CD = (T6 - t_cut) / 2.0          # babak 5b: dua kitaran siang dan malam
def theta(t): return lerp(-0.12, 1.12, ((t - t_cut) / CD) % 1.0) * math.pi
def cam_low(t):
    u = (t - t_cut) / (T6 - t_cut); return np.array([1.9 - 0.3 * u, -2.3 - 0.3 * u, 1.15]), np.array([-0.2, -10.0, 1.3])
def dynamic(t):
    d = Scene(); glows = []
    if T2 <= t < T3:      # garisan emas antara dua rumah (membesar dari kedua-dua hujung ke tengah)
        u = smooth((t - t_memp) / 0.9); xa, xb, xm = HA[0] + 1.3, HM[0] - 0.95, (HA[0] + 1.3 + HM[0] - 0.95) / 2
        if u > 0.02:
            for x0, x1 in ((xa, lerp(xa, xm, u)), (xb, lerp(xb, xm, u))): d.quad((x0, 7.91, 0.12), (x1, 7.91, 0.12), (x1, 8.09, 0.12), (x0, 8.09, 0.12), (255, 206, 96), layer=1, ds=True, emit=True)
    if T2 <= t < T5:      # guni dan tempayan di hadapan kebun; berpisah dua apabila harta dibahagi
        k = ease((t - t_separuh) / 0.5)
        for x, y, sd, r_, tone in SACKS: sack(d, x + sd * 0.22 * k, y, 0.0, 1.0, r_, tone)
        for x, y, sd in JARS: jar(d, x + sd * 0.22 * k, y, 0.0, 1.0)
        u = smooth((t - t_separuh + 0.1) / 0.7)   # garisan emas membahagi kebun dan guni
        if u > 0.02:
            n = max(2, int(24 * u)); y1 = lerp(3.3, GY1 + 0.3, u)
            for i in range(n):
                ya, yb = lerp(3.3, y1, i / n), lerp(3.3, y1, (i + 1) / n); d.quad((GXM - 0.11, ya, 0.16), (GXM + 0.11, ya, 0.16), (GXM + 0.11, yb, 0.16), (GXM - 0.11, yb, 0.16), (255, 240, 170), ds=True, emit=True)
    if t_sedikit - 0.3 < t < T6:   # tikar dengan beberapa guni kecil di lorong pasar
        k = ease((t - t_sedikit + 0.25) / 0.3)
        if k > 0.03:
            d.box(0.03, -5.0, 0.02, 1.7 * k, 1.3 * k, 0.04, (196, 160, 98), top=(226, 196, 132))
            for x, y, s_, r_, dl in GAIN:
                kk = back((t - t_sedikit - dl) / 0.35) if t > t_sedikit + dl else 0.0
                if kk > 0.03: sack(d, x, y, 0.06, s_ * kk, r_)
    if t_cut <= t < T6:   # matahari terbit di timur dan terbenam di barat, berulang (cakera cahaya sahaja)
        th = theta(t); e = math.sin(th); p, g = cam_low(t); f = g - p; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); up = np.cross(r, f)
        c = p + f * 140.0 + r * (-27.0 * math.cos(th)) + up * (-4.0 + 26.0 * e); rad = 4.6; w = clamp(e / 0.6); colr = (255, lerp(168, 234, w), lerp(92, 184, w))
        for i in range(14):
            a, b = 6.2832 * i / 14, 6.2832 * (i + 1) / 14
            d.tri(tuple(c), tuple(c + rad * (math.cos(a) * r + math.sin(a) * up)), tuple(c + rad * (math.cos(b) * r + math.sin(b) * up)), colr, layer=-1, ds=True, emit=True)
        if e > 0.3: glows.append((c[0], c[1], c[2], 7.0))
    return d, glows
def cam_lane(t):   # babak 4: kamera terbang di atas lorong dari rumah ke pasar
    u = smooth((t - T4) / (t_tunjuk + 0.7 - T4)); w = clamp((t - t_tunjuk - 0.7) / max(0.1, T5 - t_tunjuk - 0.7))
    px, py = polyline(LANE, lerp(0.0, 0.30, u)); gx, gy = polyline(LANE, lerp(0.5, 0.97, u))
    return np.array([px + 0.5 * u + 0.4 * w, py - 0.5 * w, lerp(3.6, 7.2, u) - 0.3 * w]), np.array([gx, gy, 0.9])
K = [(0.0, (1.0, -50, 2.3), (0, -12, 3.6)), (T2 - 0.002, (-0.4, -35, 2.3), (0, -10, 3.2)),
     (T2, (0, -30, 32), (0, 2, 0)), (t_madinah + 0.5, (0, -27, 29), (0, 3, 0)), (t_abdul - 0.1, (-0.1, -9.5, 14.5), (-0.1, 8, 0.6)), (t_seorang - 0.1, (-0.2, -9.0, 14.0), (-0.1, 8, 0.6)), (T3 - 0.002, (-4.6, -8, 13.5), (-4.6, 8, 0.4)),
     (T3, (-3.2, -8.5, 10.0), (GXM, 6.0, 0.4)), (T4 - 0.002, (-4.2, -7.5, 9.5), (GXM, 6.2, 0.4)),
     (T5, (0.9, 5.2, 7.4), (0, -6.3, 0.6)), (t_cut - 0.002, (1.8, 4.0, 6.6), (0, -6.0, 0.5)),
     (T6, (BX + 13, -33, 16), (BX, 0, 2.2)), (t_peng, (BX + 4, -36, 17.5), (BX, 0, 2.2)), (S.END, (BX - 6, -36, 19), (BX, 0, 2.2))]
def cam(t):
    if T4 <= t < T5: return cam_lane(t)
    if t_cut <= t < T6: return cam_low(t)
    return camera(K, t, lift=0)
def sunenv(th):
    e = math.sin(th)
    if e <= 0: return PAL["night"]
    return pmix(pmix("night", "dawn" if th < math.pi / 2 else "dusk", e / 0.3), "day", (e - 0.3) / 0.45)
def env(t):
    if t < T2: return pmix("night", "dawn", 0.55 + t / (2.2 * T2))
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.5)
    if t < T5: return PAL["day"]
    if t < t_cut: return pmix("day", "dusk", (t - t_beliau + 0.4) / (t_cut - 0.3 - t_beliau + 0.4))
    if t < T6: return sunenv(theta(t))
    return pmix("dawn", "day", (t - T6) / 2.5)
SUNRISE = [t_cut + CD * (k + 0.12 / 1.24) for k in (0, 1)]
run(dict(S=S, tag=os.environ.get("TAG", "prs126"), out=os.environ.get("OUT", "persaudaraan.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0058,
    hook=[(0.1, [("Kota baru, ", INK), ("tanpa harta?", GOLDT)], 330), (t_lalu, [("Ditawarkan ", INK), ("separuh kekayaan", GOLDT)], 452)],
    labels=[("Madinah", None, (5.5, 0.5, 1.5), t_madinah - 0.15, t_memp + 0.3, GRN),
            ("Muhajirin", "Abdul Rahman bin Auf", (HM[0], HM[1], 1.3), t_abdul - 0.1, t_seorang - 0.2, GOLDT), ("Ansar", "Sa'ad bin Rabi'", (HA[0], HA[1], 2.3), t_saad - 0.1, T3 - 0.3, GRN),
            ("Separuh harta", None, (GXM, 4.0, 0.3), t_separuh - 0.25, T4 - 0.3, GOLDT),
            ("Pasar", None, (-1.3, -10.0, 1.9), t_tunjuk + 0.5, T5 - 0.3, GOLDT),
            ("Hari demi hari", None, (-1.3, -13.0, 1.9), t_cut + 0.15, T6 - 0.25, GOLDT),
            ("Masjid Nabawi", "hari ini", (BX, 0, 5.4), T6 + 0.5, t_follow - 0.3, GRN)],
    caps=[(T2 + 0.3, t_rasul - 0.2, [("Muhajirin tiba ", INK), ("di Madinah", GRN)]), (t_rasul - 0.05, t_seorang - 0.25, [("Rasulullah SAW ", GRN), ("mempersaudarakan", INK)]),
          (t_seorang - 0.1, T3 - 0.2, [("Seorang Ansar ", INK), ("yang berharta", GOLDT)]),
          (T3 + 0.15, T4 - 0.2, [("Sa'ad ", INK), ("menawarkan", GOLDT)]),
          (T4 + 0.25, t_semoga - 0.2, [("Abdul Rahman ", INK), ("menjawab", GOLDT)]), (t_semoga - 0.05, t_keluarga - 0.15, [("Semoga Allah ", INK), ("memberkati", GRN)]),
          (t_keluarga - 0.05, t_tunjuk - 0.2, [("Keluarga ", GRN), ("dan hartamu", GRN)]), (t_tunjuk - 0.05, T5 - 0.2, [("Tunjukkan aku ", INK), ("pasar", GOLDT)]),
          (T5 + 0.2, t_beliau - 0.15, [("Hadis riwayat ", INK), ("Bukhari", GRN)]), (t_sedikit - 0.1, t_cut - 0.15, [("Sedikit ", INK), ("keuntungan", GOLDT)]),
          (t_cut + 0.1, T6 - 0.2, [("Terus berulang ", INK), ("ke pasar", GOLDT)]),
          (t_bersama - 0.1, t_peng - 0.3, [("Saudara seiman ", GRN), ("dari seluruh dunia", INK)]),
          (t_peng + 0.2, t_dan6 - 0.15, [("Memberi ", INK), ("dengan ikhlas", GRN)]), (t_dan6 - 0.05, t_follow - 0.2, [("Menerima ", INK), ("dengan maruah", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Memberi dengan ikhlas, menerima dengan maruah",
    events={"whoosh": [T2, T3, T4, T5, t_cut, T6], "boom": [[t_separuh, 0.4], [t_pasar, 0.35]], "ticks": [t_abdul, t_saad, t_sedikit, SUNRISE[0], SUNRISE[1]],
            "riser_end": t_tunjuk, "shimmer": T6 + 0.1, "pop": [t_follow, t_untuk]}))
