# Sirah: perjalanan ke Taif (hadis Aisyah, riwayat Bukhari dan Muslim). TANPA sebarang susuk: Rasulullah, Zaid bin Harithah dan malaikat TIDAK digambarkan
# dalam apa-apa bentuk (tiada blok, tiada bayang, tiada cahaya atau glow yang mewakili sesiapa). Perjalanan hanya garisan emas di tanah. Penduduk hanya blok kecil.
# JANGAN tambah batu yang melayang (hanya batu kecil terbaring di jalan kosong), darah, jarak, tahun, tempoh atau arah kompas.
# Babak dua gunung: label "Dua gunung" SAHAJA, dunia berasingan tanpa kota; JANGAN label Taif atau Makkah padanya (semakan Zaid 5 Dis 2026). Gunung tidak bergerak.
# Setiap babak ada dunia sendiri (Uhud / peta Makkah ke Taif / dua gunung) kerana enjin tidak menyorok objek di belakang gunung. Tiada glow langsung dalam video ini.
from ezlib import *
random.seed(41)
SC = [["Hari apakah yang lebih berat", "daripada Uhud?", "Itulah soalan Aisyah kepada Rasulullah."],
      ["Selepas pemergian bapa saudaranya, Abu Talib,", "baginda ke Taif", "bersama Zaid bin Harithah", "untuk berdakwah."],
      ["Penduduknya menolak,", "dan baginda dilontar batu", "hingga berdarah."],
      ["Dalam hadis riwayat Bukhari dan Muslim,", "malaikat penjaga gunung", "menawarkan untuk menghimpit", "kaum yang menolak baginda", "dengan dua gunung."],
      ["Baginda menjawab:", "aku berharap Allah mengeluarkan", "daripada keturunan mereka", "orang yang menyembah Allah semata-mata.", "Kemudian hari,", "penduduk Taif memeluk Islam."],
      ["Hari ini, Taif boleh anda ziarahi", "dari Makkah.", "Pengajarannya: balas keburukan", "dengan doa dan harapan.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-perjalanan-ke-taif.json")); T1, T2, T3, T4, T5, T6 = S.TS
S.DISP[S.wi("Rasulullah")] = "Rasulullah SAW."   # paparan sahaja, seperti uhud.py
t_abu = S.t("Abu", 1); t_baginda = S.t("baginda", 1); t_ke = S.t("ke", 1); t_taif = S.t("Taif", 1); t_bersama = S.t("bersama", 1)
t_menolak = S.t("menolak", 2); t_dilontar = S.t("dilontar", 2); t_batu = S.t("batu", 2)
t_malaikat = S.t("malaikat", 3); t_gunung = S.t("gunung", 3); t_himpit = S.t("menghimpit", 3); t_dua = S.t("dua", 3)
t_aku = S.t("aku", 4); t_ketu = S.t("keturunan", 4); t_sembah = S.t("menyembah", 4); t_kemudian = S.t("Kemudian", 4); t_penduduk = S.t("penduduk", 4)
TC = t_kemudian - 0.08   # potongan ke Taif: SELEPAS jawapan baginda tamat ("semata-mata"); sebelum itu dunia dua gunung tanpa kota (semakan Zaid 6 Dis 2026)
t_hari = S.t("Hari", 5); t_makkah = S.t("Makkah", 5); t_peng = S.t("Pengajarannya", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
STORM = ((0.62, 0.60, 0.72), (0.30, 0.30, 0.40), (96, 90, 112), (30, 30, 54), (124, 106, 122))
def cat(*As): return [np.concatenate(x) for x in zip(*As)]
class Dyn(Scene):   # babak dinamik di atas dunia yang sudah dikira (terrain dan kota tidak dibina semula setiap frame)
    def __init__(s, pre): Scene.__init__(s); s.pre = pre; s.quad((0, 0, -90), (0.01, 0, -90), (0.01, 0.01, -90), (0, 0.01, -90), (0, 0, 0))
    def arrays(s): A, T = Scene.arrays(s); return cat(s.pre, A), T
def strip(sc, P, u0, u1, w, colr, hf, n=60, emit=False, lift=0.08):
    pts = [polyline(P, lerp(u0, u1, i / n)) for i in range(n + 1)]
    for i in range(n):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]; L = max(1e-6, math.hypot(xb - xa, yb - ya)); nx, ny = -(yb - ya) / L * w, (xb - xa) / L * w
        sc.quad((xa - nx, ya - ny, hf(xa, ya) + lift), (xa + nx, ya + ny, hf(xa, ya) + lift), (xb + nx, yb + ny, hf(xb, yb) + lift), (xb - nx, yb - ny, hf(xb, yb) + lift), colr, layer=1, ds=True, emit=emit)

# ---------- Dunia U: rabung Jabal Uhud (hook), geometri daripada uhud.py ----------
UY = 34.0
def uh(x, y): return math.exp(-((y - UY) / 9.0) ** 2) * (15 + 5 * math.sin(x * 0.16 + 1) + 3 * math.sin(x * 0.47)) / (1 + (abs(x) / 34.0) ** 4)
def hu(x, y): return 0.12 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + uh(x, y) + max(0.0, (math.hypot(x, y - 5) - 66) / 10.0) ** 1.6 * 6
def colu(x, y, z):
    m = min(1.0, uh(x, y) / 5.0); return np.array([226, 190, 140.0]) * (1 - m) + np.array([156, 92, 74.0]) * m * (0.85 + 0.15 * math.sin(x * 0.7 + y))
def build_u():
    sc = Scene(); terrain(sc, hu, colu, n=64, ext=82.0, cy=5.0)
    for _ in range(26):
        x, y = random.uniform(-16, 16), random.uniform(-34, 12); palm(sc, hu, x, y)
    for _ in range(40):
        x, y = random.uniform(-22, 22), random.uniform(-40, 18); s_ = random.uniform(0.3, 0.8); tone = random.uniform(0.8, 1.1)
        sc.box(x, y, hu(x, y) - 0.05, s_, s_, s_ * 0.6, (150 * tone, 118 * tone, 92 * tone), rot=random.uniform(0, 3))
    return sc.arrays()[0]

# ---------- Dunia M: Makkah (lembah rendah) dan Taif (dataran tinggi di pergunungan) ----------
MK, TF, PZ = (-24.0, 26.0), (22.0, -24.0), 7.0
DX, DY = TF[0] - MK[0], TF[1] - MK[1]; DL = math.hypot(DX, DY); DIR = (DX / DL, DY / DL); O = (-DIR[0], -DIR[1]); NR = (-DIR[1], DIR[0])   # O: dari Taif menghala ke Makkah
def pt(u, s): return (MK[0] + DX * u + NR[0] * s, MK[1] + DY * u + NR[1] * s)
def tfp(a, b, z=0.0): return (TF[0] + O[0] * a + NR[0] * b, TF[1] + O[1] * a + NR[1] * b, z)   # a: ke arah Makkah, b: sisi
PEAKS = [(random.uniform(-78, 78), random.uniform(-78, 78), random.uniform(5, 11), random.uniform(6, 10)) for _ in range(34)]
def basem(x, y): return PZ * smooth((((x - MK[0]) * DX + (y - MK[1]) * DY) / DL ** 2 - 0.42) / 0.30)
def hm(x, y):
    side = abs((x - MK[0]) * DY - (y - MK[1]) * DX) / DL
    w = clamp((math.hypot(x - MK[0], y - MK[1]) - 9.0) / 9.0) * clamp((math.hypot(x - TF[0], y - TF[1]) - 15.0) / 9.0) * clamp(0.16 + side / 9.0)
    z = 0.5 + 0.5 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return basem(x, y) + w * z
def colm(x, y, z):
    b = basem(x, y); k = min(1.0, max(0.0, (z - b - 0.9) / 5.0)); g = b / PZ
    low = np.array([224, 192, 146.0]) * (1 - g) + np.array([206, 190, 138.0]) * g; return low * (1 - k) + np.array([146, 106, 88.0]) * k
RWL, NSEG = 6.4, 22; GA = math.atan2(O[1], O[0])
P_OLD = [pt(0.10, 0), pt(0.25, 2.5), pt(0.40, -2.5), pt(0.55, 2.0), pt(0.68, 0), pt(0.80, 0), pt(1 - RWL / DL, 0)]
P_NEW = [pt(0.10, 0), pt(0.24, -2), pt(0.36, 3), pt(0.43, -5.5), pt(0.49, 5.5), pt(0.55, -5.5), pt(0.61, 5.5), pt(0.67, -4), pt(0.74, 0), pt(0.82, 0), pt(1 - 9.5 / DL, 0)]
GARD = [(-10.5, 0.0, 4.2, 3.4), (-3.0, 11.0, 3.6, 3.0), (-2.0, -11.0, 3.8, 3.0), (5.5, 9.0, 2.4, 2.0), (5.5, -9.0, 2.4, 2.0)]   # (a, b, ra, rb) relatif kepada Taif
def gardens(sc):
    for a, b, ra, rb in GARD:
        cx, cy, _ = tfp(a, b); R = max(ra, rb) + 0.6
        def gcol(x, y, z):
            da = (x - cx) * O[0] + (y - cy) * O[1]; db = (x - cx) * NR[0] + (y - cy) * NR[1]
            return (104, 150, 84) if (da / ra) ** 2 + (db / rb) ** 2 < 1 else None
        patch(sc, hm, gcol, cx - R, cx + R, cy - R, cy + R, m=16, lift=0.04)
        for _ in range(int(ra * rb * 2.2)):
            q = random.uniform(0, 6.283); r = math.sqrt(random.random()) * 0.9; x, y, _ = tfp(a + ra * r * math.cos(q), b + rb * r * math.sin(q))
            if random.random() < 0.3: palm(sc, hm, x, y)
            else:
                hh = random.uniform(0.5, 0.9); sc.box(x, y, PZ, 0.1, 0.1, 0.3, (104, 76, 54)); sc.pyramid(x, y, PZ + 0.25, random.uniform(0.32, 0.5), hh, (58, 128 * random.uniform(0.85, 1.1), 70), n=5, rot=random.uniform(0, 3))
def blocks(sc, cx, cy, z, rad, n, hole, hmax, tone0, reject=None):
    placed = []
    for _ in range(n * 8):
        ang = random.uniform(0, 6.283); r = rad * math.sqrt(random.random()); x, y = cx + r * math.cos(ang), cy + r * math.sin(ang); sx, sy = random.uniform(0.7, 1.5), random.uniform(0.7, 1.5)
        if r < hole or (reject and reject(x, y)) or any(abs(x - px) < (sx + ps) / 2 + 0.2 and abs(y - py) < (sy + pq) / 2 + 0.2 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.55, hmax); tone = random.uniform(0.9, 1.06); c = np.array(tone0, float) * tone
        sc.box(x, y, z - 0.05, sx, sy, h, tuple(c), top=tuple(np.clip(c * 1.14, 0, 255)), rot=GA)
        if len(placed) >= n: break
def street(x, y):   # lorong dari pintu ke tengah kota dibiarkan kosong
    a = (x - TF[0]) * O[0] + (y - TF[1]) * O[1]; b = (x - TF[0]) * NR[0] + (y - TF[1]) * NR[1]; return a > 0.5 and abs(b) < 0.95
def build_old():
    sc = Scene()
    blocks(sc, MK[0], MK[1], 0.0, 6.6, 70, 2.4, 1.3, (204, 166, 122)); sc.box(MK[0], MK[1], 0, 1.3, 1.3, 1.6, (52, 46, 44), top=(74, 66, 62))   # Kaabah (ilustrasi)
    blocks(sc, TF[0], TF[1], PZ, RWL - 1.0, 64, 0.0, 1.3, (208, 172, 128), reject=street)
    seg = 2 * math.pi * RWL / NSEG
    for k in range(1, NSEG):   # tembok kota; k = 0 ialah pintu yang menghadap jalan dari Makkah
        q = GA + 2 * math.pi * k / NSEG; sc.box(TF[0] + RWL * math.cos(q), TF[1] + RWL * math.sin(q), PZ - 0.05, 0.4, seg + 0.06, 1.05, (186, 146, 106), top=(214, 178, 136), rot=q)
    for sg in (-1, 1):
        q = GA + sg * math.pi / NSEG; sc.box(TF[0] + RWL * math.cos(q), TF[1] + RWL * math.sin(q), PZ - 0.05, 0.62, 0.62, 1.6, (176, 136, 98), top=(206, 170, 128), rot=q)
    strip(sc, P_OLD, 0.52, 1.0, 0.5, (238, 218, 182), hm, n=70, lift=0.05)
    gx, gy, _ = tfp(RWL, 0); strip(sc, [(gx, gy), (TF[0] + O[0] * 0.5, TF[1] + O[1] * 0.5)], 0, 1, 0.5, (238, 218, 182), hm, n=4, lift=0.05)
    gardens(sc); return sc.arrays()[0]
def build_mod():
    sc = Scene()
    blocks(sc, MK[0], MK[1], 0.0, 8.0, 80, 4.4, 3.2, (226, 216, 198)); c = 3.2
    sc.quad((MK[0] - c, MK[1] - c, 0.04), (MK[0] + c, MK[1] - c, 0.04), (MK[0] + c, MK[1] + c, 0.04), (MK[0] - c, MK[1] + c, 0.04), (244, 240, 230), layer=1, ds=True)
    sc.box(MK[0], MK[1], 0.04, 1.3, 1.3, 1.6, (26, 24, 26), top=(40, 38, 40)); sc.box(MK[0], MK[1], 1.1, 1.36, 1.36, 0.16, (212, 170, 70))
    blocks(sc, TF[0], TF[1], PZ, 8.6, 120, 0.0, 3.0, (236, 228, 210), reject=lambda x, y: abs((x - TF[0]) * NR[0] + (y - TF[1]) * NR[1]) < 0.75)
    strip(sc, P_NEW, 0.0, 1.0, 0.42, (104, 102, 108), hm, n=260, lift=0.06)
    strip(sc, [tfp(9.5, 0)[:2], tfp(-8.6, 0)[:2]], 0, 1, 0.42, (104, 102, 108), hm, n=6, lift=0.06)
    gardens(sc); return sc.arrays()[0]

# ---------- Dunia G: dua gunung menghadap satu lembah (tiada kota, tiada nama tempat) ----------
GP = [(-12.5, 6.0, 23.0), (12.5, 9.0, 25.5)]
def hg(x, y):
    z = 0.2 * math.sin(x * 0.3) * math.cos(y * 0.23)
    for gx, gy, gh in GP: z += gh * math.exp(-(((x - gx) / 7.4) ** 2 + ((y - gy) / 19.0) ** 2)) * (1 + 0.13 * math.sin(y * 0.42 + gx) + 0.09 * math.sin(x * 0.7 + y * 0.31))
    return z + max(0.0, (math.hypot(x, y) - 80) / 10.0) ** 1.5 * 5
def colg(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 9.0)); return np.array([206, 176, 138.0]) * (1 - k) + np.array([128, 96, 86.0]) * k
CLG = [(random.uniform(-30, 30), random.uniform(-24, 44), random.uniform(29, 35), random.uniform(10, 17), random.uniform(6, 10), random.uniform(1.4, 2.4), random.uniform(0, 6)) for _ in range(20)]
CLT = [(random.uniform(-14, 12), random.uniform(-17, 17), random.uniform(10.5, 14.5), random.uniform(7, 11), random.uniform(4, 7), random.uniform(1.0, 1.7), random.uniform(0, 6)) for _ in range(16)]
def cloud(d, x, y, z, sx, sy, h, rot=0.0):
    d.box(x, y, z, sx, sy, h, (66, 62, 80), top=(92, 88, 108), rot=rot); d.box(x + sx * 0.12, y, z + h, sx * 0.55, sy * 0.6, h * 0.7, (74, 70, 90), top=(100, 96, 116), rot=rot)

def build():
    sc = Scene(); sc.quad((0, 0, -95), (0.01, 0, -95), (0.01, 0.01, -95), (0, 0.01, -95), (0, 0, 0)); return sc
st0 = random.getstate()
WU = build_u(); _t = Scene(); terrain(_t, hm, colm, n=72, ext=90.0); TM = _t.arrays()[0]; WOLD = cat(TM, build_old()); WMOD = cat(TM, build_mod())
_t = Scene(); terrain(_t, hg, colg, n=64, ext=84.0); WG = _t.arrays()[0]
random.seed(7)
PEOPLE = [(random.uniform(-4.2, -0.4), random.uniform(-0.6, 0.6), 2.3 + 0.55 * (i // 8), (i % 8 - 3.5) * 0.4 + random.uniform(-0.05, 0.05), random.uniform(0, 6), random.choice([(120, 84, 62), (96, 70, 74), (88, 96, 104), (126, 110, 76), (104, 92, 84)])) for i in range(16)]
STONES = [(random.uniform(5.2, 15.5), random.uniform(-1.1, 1.1), random.uniform(0.07, 0.15), random.uniform(0, 3), random.uniform(0.95, 1.25)) for _ in range(30)]
CARS = [(k / 7.0 + random.uniform(-0.03, 0.03), random.choice([(248, 246, 240), (236, 232, 222)])) for k in range(7)]
random.setstate(st0)
def dynamic(t):
    if t < T2: return Dyn(WU), []
    if T4 <= t < TC:   # dua gunung, awan gelap; gunung TIDAK bergerak. Sepanjang jawapan baginda awan terbuka ke tepi (cahaya melalui env sahaja); TIADA kota dalam dunia ini
        d = Dyn(WG); op = smooth((t - t_aku) / (t_ketu + 0.4 - t_aku)) if t >= T5 else 0.0
        if op < 0.985:
            for x, y, z, sx, sy, h, ph in CLG:
                s_ = 1 - 0.85 * op; cloud(d, x + 1.6 * math.sin(t * 0.25 + ph) + (1 if x >= 0 else -1) * 46 * op, y, z + 4 * op, sx * s_, sy * s_, h * s_)
        return d, []
    if t >= T6:   # Taif hari ini: kenderaan kecil di jalan gunung dari Makkah
        d = Dyn(WMOD)
        for ph, colr in CARS:
            u = (ph + t * 0.012) % 1.0; x, y = polyline(P_NEW, u); x2, y2 = polyline(P_NEW, min(1.0, u + 0.004))
            d.box(x, y, hm(x, y) + 0.08, 0.62, 0.3, 0.3, colr, rot=math.atan2(y2 - y, x2 - x))
        return d, []
    d = Dyn(WOLD)
    if t < T3:   # garisan emas: laluan dari Makkah naik ke Taif (tiada susuk, tiada cahaya di hujung garisan)
        u = smooth((t - t_ke + 0.1) / (T3 - 0.6 - t_ke))
        if u > 0.01: strip(d, P_OLD, 0.0, u, 0.42, (255, 206, 96), hm, n=max(3, int(90 * u)), emit=True, lift=0.12)
    elif t < T4:   # penduduk (blok kecil sahaja) keluar menutup jalan; batu kecil terbaring di jalan kosong
        k = smooth((t - T3 - 0.15) / max(0.5, t_menolak + 0.25 - T3))
        for a0, b0, a1, b1, ph, colr in PEOPLE:
            x, y, _ = tfp(RWL + lerp(a0, a1, k), lerp(b0, b1, k)); d.box(x, y, PZ + 0.05 + 0.04 * abs(math.sin(t * 8 + ph)), 0.3, 0.3, 0.42, colr, rot=GA)
        for a, b, s_, r_, tone in STONES:
            x, y, _ = tfp(RWL + a, b); d.box(x, y, PZ + 0.04, s_, s_ * 0.8, s_ * 0.6, (98 * tone, 92 * tone, 90 * tone), top=(128 * tone, 122 * tone, 118 * tone), rot=r_)
    # t >= TC: Taif pada siang cerah, TIADA awan gelap (awan dan dua gunung hanya dalam dunia G)
    return d, []
def P(a, b, z): return tfp(a, b, PZ + z)
GZ = (0.0, 7.0, 15.0)
K = [(0.0, (7, -66, 8.5), (0, UY, 10.5)), (T2 - 0.002, (4, -56, 7.5), (0, UY, 10.5)),
     (T2, (MK[0] + O[0] * 80, MK[1] + O[1] * 80, 51), pt(0.31, 0) + (0.0,)), (t_ke, (MK[0] + O[0] * 78, MK[1] + O[1] * 78, 50), pt(0.32, 0) + (0.0,)), (T3 - 0.002, (MK[0] + O[0] * 74, MK[1] + O[1] * 74, 48), pt(0.34, 0) + (0.0,)),
     (T3, P(RWL + 14, 3.5, 4.6), P(RWL + 1.2, 0, 0.5)), (t_menolak + 0.4, P(RWL + 12.5, 2.8, 4.0), P(RWL + 1.6, 0, 0.5)), (t_batu, P(RWL + 22, 1.6, 3.2), P(RWL + 8, 0, 0.2)), (T4 - 0.002, P(RWL + 23, 1.0, 3.0), P(RWL + 8.5, 0, 0.2)),
     (T4, (0, -78, 5), GZ), (T5 - 0.002, (0, -64, 6.5), GZ),
     (T5, (-5, -70, 8), (0.0, 7.0, 15.5)), (TC - 0.002, (4, -58, 12), (0.0, 7.0, 17.0)),
     (TC, P(23, 8, 35), P(0, 0, 0)), (T6 - 0.002, P(20, 6, 31), P(0, 0, 0)),   # Taif dari atas (tiada ufuk, tiada puncak mengapit kota)
     (T6, P(-8, 46, 13), P(0, 0, 3.0)), (t_makkah - 0.6, P(-40, 16, 30), P(18, 0, -2.0)), (t_peng, P(-44, 7, 33), P(20, 0, -2.5)), (S.END, P(-47, -2, 35), P(21, 0, -2.5))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dusk"]
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.5)
    if t < T4: return pmix("day", "war", (t - t_menolak + 0.5) / 1.2)
    if t < T5: return STORM
    if t < T6: return pmix(pmix(STORM, "dawn", (t - t_aku) / (t_ketu + 0.4 - t_aku)), "day", (t - t_sembah) / 1.6)   # siang penuh sebelum potongan ke Taif
    return PAL["day"]
def overlay(base, d, t, proj):   # satu label "Dua gunung" dengan dua garisan ke dua puncak
    t0, t1 = t_gunung - 0.1, T5 - 0.3
    if t < t0 or t > t1 + 0.3: return
    ps = [proj((gx, gy, gh + 0.5)) for gx, gy, gh in GP]
    if not all(ps): return
    im = pill((("Dua gunung", INK),), 38); al = clamp((t1 + 0.3 - t) / 0.3); pp = back((t - t0) / 0.35); lx, ly = W / 2, max(500, min(p[1] for p in ps) - 190)
    for p in ps:
        d.line([p[0], p[1], lx, ly + im.height / 2 - 34], fill=(250, 247, 240, int(230 * al * clamp(pp))), width=3)
        d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=(250, 247, 240, int(255 * al)), outline=(40, 34, 30, int(255 * al)), width=3)
    paste(base, im, lx, ly, al, max(0.05, pp))
run(dict(S=S, tag="taif", out=os.environ.get("OUT", "taif.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.0046,
    hook=[(0.1, [("Lebih berat ", INK), ("daripada Uhud?", REDT)], 330)],
    labels=[("Jabal Uhud", None, (0, UY, 17.5), 0.6, T2 - 0.3, INK),
            ("Makkah", None, (MK[0], MK[1], 2.0), T2 + 0.5, T3 - 0.3, INK), ("Taif", None, (TF[0], TF[1], PZ + 1.5), t_taif - 0.1, T3 - 0.3, GOLDT),
            ("Taif", None, P(RWL, 0, 1.8), T3 + 0.4, t_dilontar - 0.2, INK),
            ("Taif", None, P(0, 0, 1.6), t_penduduk - 0.1, T6 - 0.3, GRN),
            ("Taif", "hari ini", P(0, 0, 3.2), T6 + 0.5, t_follow - 0.3, GRN), ("Makkah", None, (MK[0], MK[1], 2.0), t_makkah - 0.3, t_follow - 0.3, INK)],
    caps=[(T2 + 0.3, t_baginda - 0.3, [("Selepas pemergian ", INK), ("Abu Talib", GOLDT)]), (t_ke - 0.1, T3 - 0.2, [("Ke Taif ", GOLDT), ("untuk berdakwah", INK)]),
          (T3 + 0.25, t_dilontar - 0.25, [("Penduduknya ", INK), ("menolak", REDT)]), (t_batu - 0.3, T4 - 0.2, [("Lebih berat ", INK), ("daripada Uhud", REDT)]),
          (T4 + 0.3, t_malaikat - 0.2, [("Hadis riwayat ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_aku - 0.1, t_sembah - 0.3, [("Aku ", INK), ("berharap", GRN)]), (t_sembah - 0.1, TC - 0.3, [("Menyembah ", INK), ("Allah semata-mata", GRN)]),
          (t_penduduk - 0.1, T6 - 0.2, [("Penduduk Taif ", INK), ("memeluk Islam", GRN)]),
          (T6 + 0.3, t_peng - 0.3, [("Ziarah Taif ", GOLDT), ("dari Makkah", INK)]), (t_peng + 0.2, t_follow - 0.2, [("Balas dengan ", INK), ("doa dan harapan", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Balas keburukan dengan doa dan harapan", white=[TC, t_hari],
    events={"whoosh": [T2, T3, T4, T5, TC, T6], "boom": [[t_menolak, 0.5], [t_batu, 0.4]], "ticks": [t_ke, t_ke + 0.6, t_ke + 1.2, t_ke + 1.8, t_ke + 2.4],
            "riser_end": t_ketu, "shimmer": t_ketu + 0.1, "wind": [T4 - 0.2, t_aku + 1.5], "pop": [t_follow, t_untuk]}))
