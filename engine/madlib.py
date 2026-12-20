# Rangka bersama untuk video sirah berlatar Madinah (Thumamah, Bairuha, penyapu masjid, semangkuk susu).
# TANPA manusia: tiada susuk, bayang atau cahaya yang mewakili sesiapa. Objek, label dan laluan bertitik sahaja.
# Orientasi: +y utara, +x timur. Masjid awal (ilustrasi, bukan skala): bahagian berbumbung di sisi SELATAN (arah kiblat, Makkah di selatan Madinah),
# halaman terbuka di utara, teduhan Suffah di penjuru timur laut. Kamera biasanya dari barat laut supaya halaman kelihatan.
from ezlib import *
OW, OD, OH = 4.6, 4.0, 0.8          # masjid awal: lebar (x), dalam (y), tinggi dinding
HXM, HYM = OW / 2, OD / 2
MW, MDP = 11.0, 9.0                 # masjid hari ini (ilustrasi)
MUD, MUDT, TRUNK, FROND = (176, 132, 92), (198, 156, 112), (110, 80, 56), (104, 132, 70)
ROPE = (226, 204, 150)
PILLARS = [(px, -HYM + py) for px in (-1.65, -0.55, 0.55, 1.65) for py in (0.45, 1.3)]
SUFFAH = (HXM - 0.95, HYM - 0.8)    # pusat teduhan Suffah (ilustrasi)
MAKKAH = (-6.0, -44.0)              # ikon Kaabah jauh di selatan (babak "ke Makkah" sahaja)
def mk_terrain(n=11):
    peaks = []
    while len(peaks) < n:
        a = random.uniform(0, 6.283); r = random.uniform(38, 70); x, y = r * math.cos(a), r * math.sin(a)
        if math.hypot(x - MAKKAH[0], y - MAKKAH[1]) < 22: continue
        peaks.append((x, y, random.uniform(2.5, 6.5), random.uniform(5, 9)))
    def hgt(x, y):
        z = 0.10 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.06 * math.sin(x * 0.51 + y * 0.37)
        for px, py, ph, pr in peaks: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
        return z * min(1.0, max(0.0, (math.hypot(x, y) - 13.0) / 9.0))
    def col(x, y, z):
        k = min(1.0, max(0.0, (z - 0.8) / 4.0)); return np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 88.0]) * k
    return hgt, col
def masjid(d, v=1.0, roof=True):
    # masjid awal: dinding bata tanah, tiang batang kurma, bumbung pelepah di sisi selatan; pintu di utara dan timur
    if v <= 0.03: return
    h = OH * v; w = 0.22
    d.quad((-HXM, -HYM, 0.015), (HXM, -HYM, 0.015), (HXM, HYM, 0.015), (-HXM, HYM, 0.015), (236, 212, 170), layer=1, ds=True)
    d.box(0, -HYM, 0, OW + w, w, h, MUD, top=MUDT); d.box(-HXM, 0, 0, w, OD, h, MUD, top=MUDT)
    d.box(HXM, -HYM + 0.85, 0, w, 1.7, h, MUD, top=MUDT); d.box(HXM, HYM - 0.75, 0, w, 1.5, h, MUD, top=MUDT)          # timur: pintu di tengah
    d.box(-HXM + 0.9, HYM, 0, 1.8 + w, w, h, MUD, top=MUDT); d.box(HXM - 0.9, HYM, 0, 1.8 + w, w, h, MUD, top=MUDT)    # utara: pintu di tengah
    for px, py in PILLARS: d.box(px, py, 0, 0.15, 0.15, (OH + 0.1) * v, TRUNK)
    if roof:
        for k in range(8):
            x0 = -HXM + k * OW / 8.0; x1 = x0 + OW / 8.0 + 0.02; z = (OH + 0.12) * v
            d.quad((x0, -HYM - 0.05, z), (x1, -HYM - 0.05, z), (x1, -HYM + 1.55, z), (x0, -HYM + 1.55, z), (FROND[0] * (0.88 + 0.05 * (k % 3)), FROND[1] * (0.94 + 0.04 * (k % 2)), FROND[2]), ds=True)
    sx, sy = SUFFAH   # teduhan Suffah: empat tiang, bumbung pelepah rendah
    for ax in (-0.75, 0.75):
        for ay in (-0.55, 0.55): d.box(sx + ax, sy + ay, 0, 0.1, 0.1, 0.62 * v, TRUNK)
    for k in range(4):
        x0 = sx - 0.85 + k * 0.425; z = 0.64 * v
        d.quad((x0, sy - 0.65, z), (x0 + 0.44, sy - 0.65, z), (x0 + 0.44, sy + 0.65, z), (x0, sy + 0.65, z), (FROND[0] * (0.9 + 0.06 * (k % 2)), FROND[1], FROND[2]), ds=True)
def modern(d, s):
    # Masjid Nabawi hari ini (ilustrasi, bukan skala): halaman putih, dinding, menara, kubah hijau. Tanpa halo pada kubah.
    if s <= 0.03: return
    h = 1.5 * s
    d.box(0, 0, -0.02, MW + 6, MDP + 6, 0.04, (238, 234, 226))
    d.box(0, 0, 0, MW, MDP, h, (236, 232, 222), top=(246, 244, 238))
    d.pyramid(1.6, -2.0, h, 1.1 * s, 1.3 * s, (40, 132, 84), n=10)
    for mx, my in [(-MW / 2, -MDP / 2), (MW / 2, -MDP / 2), (-MW / 2, MDP / 2), (MW / 2, MDP / 2), (-1.8, MDP / 2), (1.8, MDP / 2)]:
        d.box(mx, my, 0, 0.5, 0.5, 5.2 * s, (232, 228, 218)); d.pyramid(mx, my, 5.2 * s, 0.36 * s, 0.9 * s, (212, 170, 70), n=6)
    for ux in (-3.6, -1.2, 1.2, 3.6):
        for uy in (-MDP / 2 - 1.6, MDP / 2 + 1.6):
            d.box(ux, uy, 0, 0.08, 0.08, 0.9 * s, (210, 206, 198)); d.pyramid(ux, uy, 0.9 * s, 0.9 * s, 0.25 * s, (246, 244, 238), n=4)
def dots(d, P, u, hgt, col=(255, 214, 120), step=0.5, size=0.16, lift=0.06):
    # laluan bertitik di atas tanah, dilukis sehingga pecahan u (0 hingga 1). Tiada apa-apa yang "berjalan" di atasnya.
    if u <= 0.01: return None
    seg = [math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) for i in range(len(P) - 1)]; tot = sum(seg); s = 0.0; last = None
    while s <= tot * clamp(u) + 1e-6:
        r = s; i = 0
        while i < len(seg) - 1 and r > seg[i]: r -= seg[i]; i += 1
        f = r / max(seg[i], 1e-6); x, y = lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f)
        d.box(x, y, hgt(x, y) + lift, size, size, 0.04, col, emit=True, rot=0.78); last = (x, y); s += step
    return last
def well(d, x, y, z, s=1.0, t=0.0):
    for k in range(8):
        a = 6.283 * k / 8; d.box(x + 0.42 * s * math.cos(a), y + 0.42 * s * math.sin(a), z, 0.3 * s, 0.14 * s, 0.26 * s, (168, 150, 130), top=(190, 174, 152), rot=a + 1.571)
    d.pyramid(x, y, z + 0.2 * s, 0.34 * s, 0.001, (70, 150, 190), n=8, ds=True)
    r = (0.1 + 0.22 * ((t * 0.7) % 1.0)) * s; d.pyramid(x, y, z + 0.21 * s, r, 0.001, (150, 206, 226), n=8, ds=True)
def kaabah_icon(d, x, y, z, s=1.0):
    d.box(x, y, z - 0.02, 5.0 * s, 5.0 * s, 0.04, (238, 232, 218)); d.box(x, y, z, 1.5 * s, 1.5 * s, 1.8 * s, (26, 24, 26), top=(40, 38, 40)); d.box(x, y, z + 1.2 * s, 1.54 * s, 1.54 * s, 0.16 * s, (212, 170, 70))
def base_scene(hgt, col, palms=70, houses=120, hole=8.5, clear=()):
    # clear: senarai (x, y, jejari) yang dikosongkan daripada rumah dan pokok (kebun, kubur, lorong)
    def free(x, y, m=0.0): return all(math.hypot(x - cx, y - cy) > cr + m for cx, cy, cr in clear)
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); placed = []; tries = 0
    while len(placed) < houses and tries < houses * 12:
        tries += 1; a = random.uniform(0, 6.283); r = hole + (17.0 - hole) * math.sqrt(random.random()); x, y = r * math.cos(a), r * math.sin(a); sx, sy = random.uniform(0.7, 1.6), random.uniform(0.7, 1.6)
        if not free(x, y, 0.9) or any(abs(x - px) < (sx + ps) / 2 + 0.25 and abs(y - py) < (sy + pq) / 2 + 0.25 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.55, 1.3); tone = random.uniform(0.88, 1.08)
        sc.box(x, y, hgt(x, y) - 0.1, sx, sy, h, (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone))
    k = 0
    while k < palms:
        a = random.uniform(0, 6.283); r = random.uniform(hole + 0.5, 26); x, y = r * math.cos(a), r * math.sin(a)
        if not free(x, y, 0.3) or any(abs(x - px) < ps / 2 + 0.3 and abs(y - py) < pq / 2 + 0.3 for px, py, ps, pq in placed): continue
        palm(sc, hgt, x, y); k += 1
    return sc
