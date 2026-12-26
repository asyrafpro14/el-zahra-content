# Sirah: Usaid bin Hudair dan kuda yang gelisah (HR Bukhari dan Muslim). TANPA manusia: Rasulullah, Usaid, Yahya dan para malaikat TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Yang dilukis: tempat simpanan kurma (mirbad) milik Usaid pada waktu malam, seekor kuda blok
# yang ditambat, tikar kosong, dan "seperti awan, di dalamnya seakan-akan pelita" ikut lafaz hadis (gumpalan awan low-poly mendatar dengan titik cahaya, tanpa bentuk susuk).
# Catatan Zaid 26 Dis: peristiwa di tempat simpanan kurma milik Usaid, BUKAN di masjid; tiada label Masjid Nabawi pada babak kisah; tiada nombor hadis pada skrin.
# Susun atur: mirbad di pinggir barat Madinah (ilustrasi sahaja; lokasi sebenar tidak disebut). Koordinat tempatan L(x, y): kamera di sisi "selatan" tempatan (= barat dunia).
from madlib import *
random.seed(5018)
SC = [["Seekor kuda tiba-tiba gelisah", "di tengah malam."],
      ["Tuannya, Usaid bin Hudair,", "sedang membaca Surah al-Baqarah.", "Beliau berhenti membaca,", "kuda itu tenang.", "Beliau membaca semula,", "kuda itu gelisah lagi.",
       "Anaknya, Yahya,", "berada dekat kuda itu,", "dan beliau bimbang anaknya dipijak."],
      ["Lalu beliau mendongak ke langit,", "dan ternampak sesuatu seperti awan,", "di dalamnya seakan-akan pelita."],
      ["Pagi itu,", "beliau menceritakannya kepada Rasulullah.", "Sabda Baginda:", "itulah para malaikat,", "yang mendekat kerana suaramu.", "Hadis riwayat Bukhari dan Muslim."],
      ["Di Masjid Nabawi hari ini,", "anda juga boleh duduk membaca al-Quran.", "Pengajarannya: hidupkan malam anda dengan al-Quran.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-usaid-bin-hudair.json")); T1, T2, T3, T4, T5 = S.TS
t_tiba = S.t("tiba-tiba"); t_di0 = S.t("di")
t_sedang = S.t("sedang", 1); t_beliau1 = S.t("Beliau", 1); t_berhenti = S.t("berhenti", 1); t_tenang = S.t("tenang", 1); t_beliau2 = S.t("Beliau", 1, 1); t_semula = S.t("semula", 1)
t_gelisah2 = S.t("gelisah", 1); t_lagi = S.t("lagi", 1); t_anaknya = S.t("Anaknya", 1); t_yahya = S.t("Yahya", 1); t_dan = S.t("dan", 1); t_bimbang = S.t("bimbang", 1)
t_lalu = S.t("Lalu", 2); t_dongak = S.t("mendongak", 2); t_nampak = S.t("ternampak", 2); t_seperti = S.t("seperti", 2); t_awan = S.t("awan", 2); t_dalam = S.t("dalamnya", 2); t_seakan = S.t("seakan-akan", 2); t_pelita = S.t("pelita", 2)
t_pagi = S.t("Pagi", 3); t_cerita = S.t("menceritakannya", 3); t_sabda = S.t("Sabda", 3); t_itulah = S.t("itulah", 3); t_yang = S.t("yang", 3); t_hadis = S.t("Hadis", 3)
t_anda = S.t("anda", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
MX, MY = -21.0, 6.0                    # pusat mirbad (ilustrasi)
def L(x, y, z=0.0): return (MX + y, MY - x, z)     # tempatan -> dunia (pusingan -90 darjah)
hgt0, col = mk_terrain()
def hgt(x, y): return hgt0(x, y) * smooth((math.hypot(x + 27.0, y - 7.0) - 13.0) / 9.0)    # tanah rata di sekitar mirbad dan kamera
HX, HY, WH = 2.3, 2.7, 0.6             # separuh lebar, separuh dalam, tinggi dinding
HP = (-0.15, -1.0)                     # kuda (menghadap -x tempatan)
POST = (-1.9, -1.0)                    # tiang tambatan
YM = (1.05, -1.55)                     # tikar kecil kosong dekat kuda
RUG = (1.35, 0.15)                     # tikar kosong
CLD = (0.0, 0.4)                       # "seperti awan" di atas mirbad
DATE, STRAW = (104, 58, 32), (200, 174, 116)
def build():
    sc = base_scene(hgt, col, palms=64, houses=105, hole=8.0, clear=[(MX, MY, 5.6), (MX - 6.0, MY + 1.0, 4.0)])
    for x, y in [(-2.9, 3.6), (-1.0, 4.1), (1.2, 3.7), (3.3, 3.2), (3.6, 0.8), (-3.5, 1.6), (3.9, -1.4)]: w = L(x, y); palm(sc, hgt, w[0], w[1])
    return sc
def lbox(d, x, y, z, sx, sy, h, c, rot=0.0, **k): w = L(x, y); d.box(w[0], w[1], z, sx, sy, h, c, rot=rot - 1.5708, **k)
def lpyr(d, x, y, z, r, h, c, rot=0.0, **k): w = L(x, y); d.pyramid(w[0], w[1], z, r, h, c, rot=rot - 1.5708, **k)
def obox(d, T, b, sz, c, pitch=0.0, top=None):
    # kotak berorientasi: tapak di b, condong `pitch` mengelilingi paksi y tempatan, kemudian transformasi T
    hx, hy, h = sz[0] / 2, sz[1] / 2, sz[2]; cp, sp = math.cos(pitch), math.sin(pitch)
    def p(dx, dy, z): return T((b[0] + dx * cp + z * sp, b[1] + dy, b[2] - dx * sp + z * cp))
    lo = [p(-hx, -hy, 0), p(hx, -hy, 0), p(hx, hy, 0), p(-hx, hy, 0)]; hi = [p(-hx, -hy, h), p(hx, -hy, h), p(hx, hy, h), p(-hx, hy, h)]
    d.quad(hi[0], hi[1], hi[2], hi[3], top or c); d.quad(lo[3], lo[2], lo[1], lo[0], c)
    for i in range(4): j = (i + 1) % 4; d.quad(lo[i], lo[j], hi[j], hi[i], c)
def seg(d, a, b, w, c):
    a, b = np.array(a, float), np.array(b, float); v = b - a; s = np.cross(v, [0, 0, 1.0]); n = np.linalg.norm(s)
    s = s / n * w / 2 if n > 1e-6 else np.array([w / 2, 0, 0]); u = np.array([0, 0, w / 2])
    d.quad(tuple(a - s), tuple(a + s), tuple(b + s), tuple(b - s), c, ds=True); d.quad(tuple(a - u), tuple(a + u), tuple(b + u), tuple(b - u), c, ds=True)
def agit(t):
    # tahap gelisah kuda: 0 tenang, 1 gelisah (ikut "membaca" dan "berhenti" dalam skrip)
    g = smooth((t - t_tiba) / 0.3) * (1 - smooth((t - t_berhenti - 0.3) / 1.3))
    g = max(g, smooth((t - t_semula + 0.1) / 0.9) * (1 - smooth((t - t_lalu - 0.2) / 1.6)))
    return g
COAT, COATT, DARK, HOOF = (206, 186, 150), (226, 208, 172), (74, 52, 40), (60, 46, 40)
def horse(d, t, v=1.0):
    if v <= 0.03: return None
    g = agit(t); s = 1.2 * v
    rear = g * max(0.0, math.sin(t * 3.3 + 0.6)) ** 2 * 0.40; hop = g * 0.05 * abs(math.sin(t * 7.3))
    yaw = math.pi + g * 0.26 * math.sin(t * 2.1 + 0.4); px = HP[0] + g * 0.14 * math.sin(t * 2.7); py = HP[1] + g * 0.12 * math.sin(t * 1.9 + 1.0)
    pn = 0.66 - g * 0.36 * (0.5 + 0.5 * math.sin(t * 5.3)) + (1 - g) * 0.05 * math.sin(t * 0.9)
    cr, sr, cy, sy = math.cos(rear), math.sin(rear), math.cos(yaw), math.sin(yaw)
    def T(p):
        dx = p[0] + 0.4; x = -0.4 + dx * cr - p[2] * sr; z = dx * sr + p[2] * cr
        return L(px + s * (x * cy - p[1] * sy), py + s * (x * sy + p[1] * cy), s * z + hop)
    obox(d, T, (0, 0, 0.55), (1.0, 0.36, 0.40), COAT, top=COATT)                                             # badan
    for i, (lx, ly) in enumerate([(0.4, 0.12), (0.4, -0.12), (-0.4, 0.12), (-0.4, -0.12)]):                       # kaki
        sw = g * 0.55 * math.sin(t * 8.0 + i * 2.1) * (1.0 if lx > 0 else 0.25)
        obox(d, T, (lx, ly, 0.58), (0.11, 0.11, 0.46), COAT, pitch=math.pi + sw)
        obox(d, T, (lx - 0.46 * math.sin(math.pi + sw), ly, 0.58 + 0.46 * math.cos(math.pi + sw)), (0.12, 0.12, 0.12), HOOF, pitch=math.pi + sw)
    nb = (0.40, 0.0, 0.84); nt = (nb[0] + 0.52 * math.sin(pn), 0.0, nb[2] + 0.52 * math.cos(pn))
    obox(d, T, nb, (0.26, 0.22, 0.56), COAT, pitch=pn)                                                       # leher
    obox(d, T, (nb[0] - 0.15 * math.cos(pn), 0.0, nb[2] + 0.15 * math.sin(pn) + 0.02), (0.07, 0.09, 0.56), DARK, pitch=pn)   # bulu tengkuk
    hpit = 1.95 - 0.3 * (0.66 - pn)
    obox(d, T, (nt[0] - 0.06, 0.0, nt[2] - 0.04), (0.2, 0.19, 0.46), COAT, pitch=hpit, top=(188, 166, 134))    # kepala (kotak, tanpa mata)
    for ey in (-0.07, 0.07): obox(d, T, (nt[0] - 0.08, ey, nt[2] + 0.04), (0.06, 0.05, 0.13), DARK, pitch=pn - 0.5)   # telinga
    obox(d, T, (-0.52, 0.0, 0.92), (0.08, 0.09, 0.5), DARK, pitch=math.pi + 0.42 + 0.22 * math.sin(t * (1.6 + 4.0 * g)))   # ekor
    return T((nt[0] + 0.12, 0.0, nt[2] - 0.12)), T((0.0, 0.0, 1.0))
def mirbad(d, t, v):
    if v <= 0.03: return None
    h = WH * v; w = 0.22
    a, b, c, e = L(-HX, -HY, 0.02), L(HX, -HY, 0.02), L(HX, HY, 0.02), L(-HX, HY, 0.02); d.quad(a, b, c, e, (232, 208, 166), layer=1, ds=True)
    lbox(d, 0, HY, 0, 2 * HX + w, w, h, MUD, top=MUDT); lbox(d, -HX, 0, 0, w, 2 * HY, h, MUD, top=MUDT); lbox(d, HX, 0, 0, w, 2 * HY, h, MUD, top=MUDT)
    lbox(d, -HX + 1.35, -HY, 0, 2.7 + w, w, h, MUD, top=MUDT); lbox(d, HX - 0.3, -HY, 0, 0.6 + w, w, h, MUD, top=MUDT)       # dinding depan, pintu di sisi
    for k, mx in enumerate((-1.45, -0.25)):                                                                  # tikar jemuran dengan longgokan kurma
        lbox(d, mx, 1.75, 0.02, 0.95, 1.2, 0.03, STRAW, top=(214, 190, 132))
        for (ox, oy, r) in [(-0.18, 0.2, 0.26), (0.2, 0.25, 0.22), (0.0, -0.25, 0.3), (0.26, -0.2, 0.16)]:
            lpyr(d, mx + ox, 1.75 + oy, 0.05, r * v, r * 0.9 * v, (DATE[0] * (1 + 0.12 * k), DATE[1] * (1 + 0.1 * k), DATE[2]), n=6, rot=k + ox)
    for ax in (1.0, 2.05):                                                                                    # teduhan pelepah di penjuru, bakul kurma di bawahnya
        for ay in (1.35, 2.45): lbox(d, ax, ay, 0, 0.1, 0.1, 0.95 * v, TRUNK)
    for k in range(4): lbox(d, 0.9 + 0.3 * k + 0.15, 1.9, 0.96 * v, 0.32, 1.4, 0.03, (FROND[0] * (0.9 + 0.06 * (k % 2)), FROND[1], FROND[2]))
    for bx, by in [(1.3, 1.75), (1.8, 2.05)]:
        for k in range(8):
            an = 6.283 * k / 8; lbox(d, bx + 0.17 * math.cos(an), by + 0.17 * math.sin(an), 0.02, 0.14, 0.05, 0.26 * v, (150, 112, 68), top=(172, 132, 84), rot=an + 1.571)
        lpyr(d, bx, by, 0.2 * v, 0.16, 0.14 * v, DATE, n=6)
    lbox(d, RUG[0], RUG[1], 0.02, 0.62, 1.05, 0.03, (150, 62, 48), top=(172, 80, 62)); lbox(d, RUG[0], RUG[1], 0.05, 0.42, 0.85, 0.012, (190, 150, 96))   # tikar kosong
    yv = ease((t - t_anaknya + 0.3) / 0.5)
    lbox(d, YM[0], YM[1], 0.02, 0.42 * yv, 0.66 * yv, 0.035, (196, 182, 150), top=(222, 208, 176))                                           # tikar kecil kosong
    lbox(d, POST[0], POST[1], 0, 0.14, 0.14, 0.95 * v, TRUNK, top=(132, 98, 70))                                                         # tiang tambatan
    r = horse(d, t, v)
    if r:
        a = np.array(L(POST[0], POST[1], 0.86 * v)); b = np.array(r[0]); n = 4; pts = []
        sag = max(0.03, 0.34 - 0.3 * np.linalg.norm(b - a))
        for i in range(n + 1): u = i / float(n); p = a * (1 - u) + b * u; p[2] -= sag * math.sin(math.pi * u); pts.append(p)
        for i in range(n): seg(d, pts[i], pts[i + 1], 0.035, ROPE)
    return r
BLOBS = [(0.0, 0.0, 0.0, 1.2, 0.9, 0.9), (-1.0, 0.1, -0.05, 0.82, 0.68, 0.58), (0.98, -0.05, -0.05, 0.88, 0.7, 0.64), (-0.42, -0.5, -0.02, 0.78, 0.58, 0.56),
         (0.5, 0.5, 0.0, 0.82, 0.62, 0.66), (-1.62, -0.08, -0.08, 0.5, 0.42, 0.34), (1.6, 0.14, -0.08, 0.54, 0.44, 0.36), (0.22, -0.72, -0.05, 0.6, 0.48, 0.4)]
JIT = [[random.uniform(0.93, 1.07) for _ in range(24)] for _ in BLOBS]
LAMPS = [(-1.35, -0.3, 0.1), (-0.85, -0.62, 0.22), (-0.45, -0.2, 0.36), (-0.05, -0.7, 0.14), (0.3, -0.25, 0.42), (0.7, -0.6, 0.2), (1.0, -0.2, 0.3), (1.45, -0.3, 0.1), (-0.2, 0.1, 0.5)]
ORDER = [4, 1, 6, 2, 8, 0, 5, 3, 7]
def lamp_on(k, t): return ease((t - (t_dalam - 0.25 + 0.2 * ORDER.index(k))) / 0.35)
def cloud_z(t): return 6.0 - 0.5 * smooth((t - t_nampak) / 4.0)
def cloud(d, t, glows):
    v = ease((t - t_lalu + 0.2) / 0.9) * (1 - smooth((t - T4 + 0.12) / 0.2))
    if v <= 0.03: return
    cz = cloud_z(t); warm = sum(lamp_on(k, t) for k in range(len(LAMPS))) / len(LAMPS); n = 7
    TOP, MID, BOT = np.array((156, 170, 212.0)), np.array((120, 134, 184.0)), np.array((86, 98, 150.0)) * (1 - 0.45 * warm) + np.array((226, 176, 112.0)) * 0.45 * warm
    for bi, (bx, by, bz, rx, ry, hu) in enumerate(BLOBS):
        cx, cy, z = CLD[0] + bx * v, CLD[1] + by * v, cz + bz + 0.05 * math.sin(t * 0.7 + bi); rx, ry, hu = rx * v, ry * v, hu * v; ph = 0.3 * bi
        B = [L(cx + rx * math.cos(ph + 6.283 * i / n), cy + ry * math.sin(ph + 6.283 * i / n), z) for i in range(n)]
        U = [L(cx + 0.66 * rx * math.cos(ph + 6.283 * (i + 0.5) / n), cy + 0.66 * ry * math.sin(ph + 6.283 * (i + 0.5) / n), z + 0.58 * hu) for i in range(n)]
        at, ab = L(cx, cy, z + hu), L(cx, cy, z - 0.22 * hu)
        for i in range(n):
            j = (i + 1) % n; sh = 0.9 + 0.1 * math.cos(ph + 6.283 * i / n + 1.2); J = JIT[bi]
            d.tri(U[i], U[j], at, tuple(np.clip(TOP * J[i], 0, 255)), ds=True, emit=True)
            d.tri(B[j], U[j], U[i], tuple(np.clip(MID * sh * J[8 + i], 0, 255)), ds=True, emit=True); d.tri(B[i], B[j], U[i], tuple(np.clip(MID * sh * 0.95 * J[8 + j], 0, 255)), ds=True, emit=True)
            d.tri(B[i], B[j], ab, tuple(np.clip(BOT * J[16 + i], 0, 255)), ds=True, emit=True)
    for k, (lx, ly, lz) in enumerate(LAMPS):                                                                  # "seakan-akan pelita": titik cahaya sahaja
        o = lamp_on(k, t) * v
        if o <= 0.03: continue
        fl = 1.0 + 0.1 * math.sin(t * 7.0 + k * 1.7); p = L(CLD[0] + lx, CLD[1] + ly - 0.25, cz + lz - 0.12)
        d.pyramid(p[0], p[1], p[2], 0.075 * o, 0.11 * o, (255, 232, 168), n=4, ds=True, emit=True); d.pyramid(p[0], p[1], p[2], 0.075 * o, -0.11 * o, (255, 206, 120), n=4, ds=True, emit=True)
        glows.append((p[0], p[1], p[2], 0.2 * o * fl))
STARS = []
for _ in range(150):
    az = random.uniform(-1.9, 1.9); el = random.uniform(0.07, 1.0); R_ = 170.0
    STARS.append((MX + R_ * math.cos(el) * math.cos(az), MY + R_ * math.cos(el) * math.sin(az), R_ * math.sin(el), random.uniform(0.14, 0.34), random.uniform(0, 6.28)))
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    if t < T4 + 0.1:
        for x, y, z, s_, ph in STARS:
            tw = s_ * (0.8 + 0.2 * math.sin(t * 2.0 + ph)); d.box(x, y, z, tw, tw, tw, (236, 236, 250), emit=True, rot=ph)
    mirbad(d, t, old); cloud(d, t, glows)
    return d, glows
def horse_anchor(t): return L(HP[0], HP[1], 1.25)
def cloud_anchor(t): return L(CLD[0], CLD[1], cloud_z(t) + 0.55)
def lamp_anchor(t): lx, ly, lz = LAMPS[6]; return L(CLD[0] + lx, CLD[1] + ly - 0.25, cloud_z(t) + lz - 0.12)
HZ = L(HP[0] - 0.35, HP[1], 0.95); WIDE = L(0, 0.2, 0.4); YZ = L(0.15, -1.3, 0.5)
K = [(0.0, L(-3.0, -8.6, 2.9), HZ), (T2 - 0.2, L(-2.6, -7.9, 2.7), HZ),
     (T2 + 1.5, L(-2.0, -12.6, 5.6), WIDE), (t_beliau1 - 0.2, L(-1.6, -11.8, 5.2), WIDE),
     (t_berhenti + 0.8, L(-2.9, -8.2, 2.8), HZ), (t_beliau2, L(-2.5, -7.7, 2.6), HZ), (t_anaknya - 0.1, L(-3.2, -8.6, 3.0), HZ),
     (t_yahya + 0.5, L(0.3, -8.4, 3.9), YZ), (T3 - 0.2, L(0.7, -7.9, 3.6), YZ),
     (t_dongak + 0.1, L(-0.4, -8.6, 1.9), L(-0.1, -0.8, 1.4)), (t_nampak + 0.2, L(-1.0, -9.6, 1.3), L(0, 0.3, 5.75)), (T4 - 0.2, L(-0.7, -10.4, 1.3), L(0, 0.3, 5.5)),
     (T4 + 1.5, L(-3.2, -12.8, 6.2), L(0, 0, 0.5)), (t_sabda, L(-2.4, -13.4, 5.6), L(0, 0, 0.6)), (t_itulah + 1.2, L(-1.4, -12.4, 2.8), L(0, 1.0, 2.3)), (T5 - 0.3, L(-0.9, -12.8, 2.6), L(0, 1.0, 2.7)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
NIGHT = ((0.50, 0.56, 0.80), (0.27, 0.29, 0.46), (30, 38, 74), (6, 10, 32), (36, 48, 92))
def env(t):
    if t < T4: return NIGHT
    if t < T5: return pmix(NIGHT, "dawn", (t - T4 + 0.1) / 1.2)
    return pmix("dawn", "day", (t - T5) / 1.2)
run(dict(S=S, tag="usd", out=os.environ.get("OUT", "usaid.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Seekor kuda ", INK), ("tiba-tiba gelisah", GOLDT)], 330), (t_di0 - 0.1, [("di tengah ", INK), ("malam", GOLDT)], 462)],
    labels=[("Tempat simpanan kurma", "milik Usaid (ilustrasi)", L(0.4, 1.6, 0.5), T2 + 1.0, t_sedang + 0.5, GOLDT), ("Kuda ditambat", None, horse_anchor, t_sedang + 0.9, t_beliau1 - 0.2, INK),
            ("Tikar kosong", "Yahya dekat kuda itu", L(YM[0], YM[1], 0.1), t_yahya + 0.4, T3 - 0.3, INK),
            ("Seperti awan", None, cloud_anchor, t_seperti - 0.1, t_dalam - 0.5, INK), ("Seakan-akan pelita", None, lamp_anchor, t_seakan + 0.2, T4 - 0.3, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_sedang - 0.2, [("Usaid ", GOLDT), ("bin Hudair", INK)]), (t_sedang - 0.1, t_beliau1 - 0.2, [("Membaca ", INK), ("Surah al-Baqarah", GOLDT)]),
          (t_berhenti - 0.1, t_beliau2 - 0.2, [("Berhenti membaca: ", INK), ("kuda tenang", GRN)]), (t_beliau2 + 0.2, t_anaknya - 0.2, [("Membaca semula: ", INK), ("gelisah lagi", REDT)]),
          (t_anaknya - 0.1, t_dan - 0.2, [("Anaknya, ", INK), ("Yahya", GOLDT), (", dekat kuda itu", INK)]), (t_bimbang - 0.3, T3 - 0.2, [("Bimbang anaknya ", INK), ("dipijak", REDT)]),
          (t_dongak - 0.3, t_nampak - 0.2, [("Mendongak ", INK), ("ke langit", GOLDT)]),
          (T4 + 0.2, t_sabda - 0.2, [("Pagi itu, ", INK), ("kepada Rasulullah", GOLDT)]), (t_itulah - 0.1, t_yang - 0.2, [("\u201cItulah ", INK), ("para malaikat,", GOLDT)]),
          (t_yang - 0.1, t_hadis - 0.25, [("yang mendekat ", INK), ("kerana suaramu\u201d", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_anda - 0.1, t_peng - 0.2, [("Duduk ", INK), ("membaca al-Quran", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Hidupkan malam ", GRN), ("dengan al-Quran", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Hidupkan malam anda dengan al-Quran", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[t_tiba + 0.15, 0.4], [t_gelisah2, 0.35]], "ticks": [t_dalam - 0.25 + 0.2 * k for k in range(9)], "riser_end": t_awan, "shimmer": t_pelita, "pop": [t_follow, t_untuk]}))
