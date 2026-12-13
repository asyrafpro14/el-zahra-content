# Sirah: Suraqah bin Malik mengejar ketika hijrah (matan Bukhari 3906 sahaja). Tanpa susuk dan tanpa bentuk kuda:
# Rasulullah dan sahabat TIDAK digambarkan dalam apa-apa bentuk (bukan susuk, bayang, cahaya atau titik); rombongan hanya garisan laluan bertitik pada peta.
# Pengejar ialah SATU blok kecil berbendera. "Tersungkur": blok terhenti dan senget, debu low-poly. "Terbenam hingga lutut": blok tenggelam separuh dalam pasir
# (dipotong pada aras pasir, tiada kaki). Arah: +y utara, +x timur; Madinah di utara Makkah, Laut Merah di barat.
from ezlib import *
random.seed(39)
SC = [["Ketika Rasulullah berhijrah,", "Quraisy menawarkan ganjaran", "kepada sesiapa yang dapat", "menangkap Baginda."],
      ["Seorang penunggang kuda,", "Suraqah bin Malik, mengejar.", "Apabila hampir, kudanya tersungkur", "dan beliau terjatuh."],
      ["Beliau mengejar lagi.", "Kali ini, kaki hadapan kudanya", "terbenam ke dalam tanah", "hingga ke lutut."],
      ["Suraqah lalu menyeru,", "meminta jaminan keselamatan.", "Baginda tidak mengambil", "apa-apa daripadanya.", "Baginda hanya berpesan:", "rahsiakan perihal kami."],
      ["Suraqah pun diberi", "surat jaminan keselamatan.", "Hadis riwayat Bukhari."],
      ["Hari ini, jemaah menempuh perjalanan", "dari Makkah ke Madinah", "dalam beberapa jam sahaja.", "Pengajarannya: apabila Allah menjaga,", "tiada siapa dapat memudaratkan.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-suraqah-bin-malik.json")); S.DISP[S.wi("Rasulullah")] = "Rasulullah SAW"; T1, T2, T3, T4, T5, T6 = S.TS
t_ganjaran = S.t("ganjaran"); t_suraqah = S.t("Suraqah", 1); t_kejar = S.t("mengejar", 1); t_apabila = S.t("Apabila", 1); t_ters = S.t("tersungkur", 1); t_dan = S.t("dan", 1)
t_kejar2 = S.t("mengejar", 2); t_kali = S.t("Kali", 2); t_terb = S.t("terbenam", 2); t_hingga = S.t("hingga", 2)
t_seru = S.t("menyeru", 3); t_minta = S.t("meminta", 3); t_tidak = S.t("tidak", 3); t_hanya = S.t("hanya", 3); t_rahsia = S.t("rahsiakan", 3)
t_surat = S.t("surat", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_dari = S.t("dari", 5); t_dalam = S.t("dalam", 5); t_sahaja = S.t("sahaja", 5); t_peng = S.t("Pengajarannya", 5); t_tiada = S.t("tiada", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
MK, MD = (6.0, -30.0), (3.0, 38.0)   # Makkah di selatan, Madinah di utara (ilustrasi, bukan skala sebenar)
ROUTE = [MK, (0.0, -21.0), (-5.0, -8.0), (-6.0, 6.0), (-2.5, 22.0), MD]
PEAKS = [(random.uniform(11, 36), random.uniform(-40, 46), random.uniform(2.5, 6), random.uniform(2.5, 4.2)) for _ in range(26)]
def coast(y): return -19 + 2.2 * math.sin(y * 0.14) + 1.2 * math.sin(y * 0.37 + 1)
def hgt(x, y):
    if x < coast(y): return -0.25
    n = 0.16 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.08 * math.sin(x * 0.53 + y * 0.41) + 0.3; z = 0.0
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return n * min(1.0, (x - coast(y)) / 3.0) + z
def col(x, y, z):
    if x < coast(y): return (58, 132, 176)
    k = min(1.0, max(0.0, (z - 1.0) / 4.5)); return np.array([226, 192, 144.0]) * (1 - k) + np.array([150, 108, 86.0]) * k
ND = 120; DOTS = [polyline(ROUTE, i / (ND - 1.0)) for i in range(ND)]
U0, UA, UB = 0.20, 0.40, 0.50   # blok muncul, tempat tersungkur, tempat terbenam (kedudukan di sepanjang laluan)
def ublk(t):
    if t < t_kejar2: return lerp(U0, UA, clamp((t - (T2 - 0.6)) / (t_ters - (T2 - 0.6))))
    return lerp(UA, UB, clamp((t - t_kejar2) / (t_terb - t_kejar2)) ** 1.3)
def bpos(t):
    x, y = polyline(ROUTE, ublk(t)); return np.array([x, y, hgt(x, y)])
def bdir(t):
    u = ublk(t); a, b = polyline(ROUTE, u - 0.004), polyline(ROUTE, u + 0.004); v = np.array([b[0] - a[0], b[1] - a[1], 0.0]); return v / np.linalg.norm(v)
PB = bpos(99.0); FB = bdir(99.0); RB = np.array([FB[1], -FB[0], 0.0]); UP = np.array([0, 0, 1.0])
SCR = PB + RB * 1.9 + FB * 0.2 + UP * 1.45   # ikon gulungan kulit: terapung di sisi blok
def build():
    sc = Scene(); terrain(sc, hgt, col, n=72, ext=86.0)
    city(sc, hgt, MK[0], MK[1], 5.5, 90, hole=1.6); sc.box(MK[0], MK[1], hgt(*MK), 1.1, 1.1, 1.3, (26, 24, 26), top=(40, 38, 40)); sc.box(MK[0], MK[1], hgt(*MK) + 0.9, 1.14, 1.14, 0.12, (212, 170, 70))
    return sc
# Madinah dilukis hanya dalam babak peta (1 dan 6): enjin tidak melindungkan objek di belakang rupa bumi, jadi ia akan kelihatan dekat di ufuk babak dekat
MS = Scene(); city(MS, hgt, MD[0], MD[1], 5.0, 70)
for _ in range(50): palm(MS, hgt, MD[0] + random.uniform(-8, 8), MD[1] + random.uniform(-7, 8))
MSP = np.array(MS.P, float); ZMD = hgt(*MD) - 0.1
def clipz(poly, z0):   # potong poligon pada aras pasir supaya bahagian di bawah pasir tidak dilukis
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]; ia, ib = a[2] >= z0, b[2] >= z0
        if ia: out.append(a)
        if ia != ib: out.append(a + (b - a) * ((z0 - a[2]) / (b[2] - a[2])))
    return out
def face(d, poly, c, z0, **k):
    p = clipz(poly, z0)
    for i in range(1, len(p) - 1): d.tri(tuple(p[0]), tuple(p[i]), tuple(p[i + 1]), c, ds=True, **k)
BODY, BTOP, FLAG = (70, 48, 52), (98, 70, 72), (186, 54, 46)
def block(d, c, f, t, pitch, sink, s):
    # SATU blok berbendera (bukan bentuk manusia atau haiwan). pitch: senget ke hadapan; sink: bahagian yang tenggelam dalam pasir
    if s <= 0.03: return
    r = np.array([f[1], -f[0], 0.0]); cp, sp = math.cos(pitch), math.sin(pitch); f2 = f * cp - UP * sp; u2 = UP * cp + f * sp
    hx, hy, h = 0.46 * s, 0.38 * s, 0.62 * s; zg = c[2]; o = c + f * (hx * (1 - cp)) - UP * (sink * h)
    def P(a, b, z): return o + f2 * a + r * b + u2 * z
    lo = [P(-hx, -hy, 0), P(hx, -hy, 0), P(hx, hy, 0), P(-hx, hy, 0)]; hi = [P(-hx, -hy, h), P(hx, -hy, h), P(hx, hy, h), P(-hx, hy, h)]
    face(d, hi, BTOP, zg)
    for i in range(4):
        j = (i + 1) % 4; face(d, [lo[i], lo[j], hi[j], hi[i]], BODY, zg)
    q = 0.035 * s; pl = 1.15 * s; fl = 0.10 * math.sin(t * 7)
    for a, b in ((-q, 0), (q, 0), (0, -q), (0, q)): face(d, [P(a, b, h), P(-a, -b, h), P(-a, -b, h + pl), P(a, b, h + pl)], (44, 32, 32), zg)
    face(d, [P(0, 0, h + pl), P(0, 0, h + pl - 0.42 * s), P(fl, -0.6 * s, h + pl - 0.21 * s)], FLAG, zg)
DUST = [(random.uniform(0, 6.283), random.uniform(0.5, 1.5), random.uniform(0.16, 0.34), random.uniform(0, 0.25), random.uniform(0.3, 0.9)) for _ in range(16)]
def puff(d, x, y, z, r, rot, shade=1.0):
    c = (236 * shade, 210 * shade, 166 * shade); d.pyramid(x, y, z, r, r * 0.9, c, n=5, rot=rot, ds=True); d.pyramid(x, y, z, r, -r * 0.6, (214 * shade, 186 * shade, 142 * shade), n=5, rot=rot, ds=True)
def burst(d, c, t, t0, big=1.0, n=16):
    for ang, sp, sz, dl, up in DUST[:n]:
        a = t - t0 - dl
        if not 0 < a < 1.9: continue
        rr = (0.5 + sp * 1.5 * (1 - math.exp(-a * 2.2))) * big; k = min(1.0, a / 0.15) * (1 - a / 1.9) ** 0.8
        puff(d, c[0] + rr * math.cos(ang), c[1] + rr * math.sin(ang), c[2] + 0.2 + up * a * 0.8, sz * big * (0.7 + 0.9 * a) * k, ang + a)
def ring(d, c, r, w, colr):
    n = 30
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.7) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], colr, emit=True, ds=True)
LEA, LEA2, INKL = (232, 204, 156), (170, 124, 78), (128, 92, 60)
def scroll(d, t):
    # ikon gulungan kulit: sehelai kulit dengan dua hujung bergulung dan garisan abstrak (bukan tulisan sebenar)
    s = back((t - t_surat + 0.15) / 0.5) * (1 - smooth((t - T6 + 0.3) / 0.5))
    if s <= 0.03: return
    a = 2.62 + 0.16 * math.sin(t * 1.3); w = np.array([math.cos(a), math.sin(a), 0.0]); nrm = np.array([-w[1], w[0], 0.0]); v = UP * math.cos(0.22) - nrm * math.sin(0.22)
    c = SCR + UP * (0.10 * math.sin(t * 2.0)); hw, hh = 0.80 * s, 0.56 * s
    def Q(x, y, off=0.0): return tuple(c + w * x + v * y + np.cross(w, v) * off)
    d.quad(Q(-hw, -hh), Q(hw, -hh), Q(hw, hh), Q(-hw, hh), LEA, ds=True, emit=True)
    for yy in (hh, -hh):
        m = 8; R = 0.12 * s; L = hw + 0.14 * s
        ringp = [(R * math.cos(2 * math.pi * i / m), R * math.sin(2 * math.pi * i / m)) for i in range(m)]
        for i in range(m):
            (y0, o0), (y1, o1) = ringp[i], ringp[(i + 1) % m]; sh = 0.82 + 0.18 * math.cos(2 * math.pi * (i + 0.5) / m - 0.8)
            d.quad(Q(-L, yy + y0, o0), Q(L, yy + y0, o0), Q(L, yy + y1, o1), Q(-L, yy + y1, o1), tuple(x * sh for x in LEA2), ds=True, emit=True, layer=3)
    for k, (yy, x0, x1) in enumerate(((0.30, -0.62, 0.62), (0.12, -0.62, 0.50), (-0.06, -0.62, 0.58), (-0.24, -0.62, 0.22))):
        if t > t_surat + 0.25 + 0.12 * k: d.quad(Q(x0 * s, (yy - 0.03) * s), Q(x1 * s, (yy - 0.03) * s), Q(x1 * s, (yy + 0.03) * s), Q(x0 * s, (yy + 0.03) * s), INKL, ds=True, emit=True, layer=3)
GOLD, HOT = (255, 206, 96), (255, 244, 214)
def mapness(t): return 1 - smooth((t - (T2 - 0.2)) / 1.6) + smooth((t - (T6 - 0.3)) / 1.6)
def dynamic(t):
    d = Scene(); glows = []; mp = clamp(mapness(t)); km = smooth((mp - 0.25) / 0.6)
    if km > 0.02:
        Pm = MSP.copy(); Pm[:, :, 2] = ZMD + (Pm[:, :, 2] - ZMD) * km; d.P.extend(Pm)
        for k_ in "CLDET": getattr(d, k_).extend(getattr(MS, k_))
    vis = ease((t - (T2 - 0.5)) / 0.5) * (1 - smooth((t - (T6 - 0.2)) / 0.8)); cb = bpos(t)
    # garisan laluan bertitik Makkah ke Madinah (rombongan TIDAK digambarkan; hanya garisan ini). Babak 6: sapuan terang di sepanjang laluan (perjalanan hari ini)
    drawn = clamp((t - 0.7) / (t_ganjaran + 1.6 - 0.7)); sweep = (t - t_dari) / max(0.8, t_sahaja + 0.4 - t_dari) if t > T6 else -1
    for i, (x, y) in enumerate(DOTS):
        u = i / (ND - 1.0)
        if u > drawn: break
        sz = lerp(0.3, 1.0, mp) * (1.0 if i % 2 == 0 else 1 - mp) * ease((drawn - u) * 14 + (0.0 if t < T2 else 1.0))
        if vis > 0.03 and math.hypot(x - cb[0], y - cb[1]) < 0.85: continue   # titik di bawah blok tidak dilukis (tiada perlindungan kedalaman)
        hot = 0 <= sweep - u < 0.07
        if sz > 0.03: d.box(x, y, hgt(x, y) + 0.06, sz * (1.5 if hot else 1.0), sz * (1.5 if hot else 1.0), 0.08 + 0.12 * mp, HOT if hot else GOLD, emit=True)
    if t < T2:   # tawaran ganjaran: gelang merah mengembang dari Makkah
        for tp in (t_ganjaran, t_ganjaran + 0.7, t_ganjaran + 1.4):
            a = t - tp
            if 0 <= a < 2.4: ring(d, (MK[0], MK[1], hgt(*MK) + 0.5), 4.5 + a * 6.5, max(0.15, 1.1 - 0.4 * a), (206, 62, 50))
    if vis > 0.03:
        c = cb; f = bdir(t); moving = (T2 - 0.6 < t < t_ters) or (t_kejar2 < t < t_terb)
        a1 = t - t_ters; pitch = 0.62 * math.sin(math.pi * clamp(a1 / 1.5)) ** 0.8 if 0 < a1 < 1.5 else 0.0
        a2 = t - t_terb; sink = 0.52 * smooth(a2 / 0.7); pitch += 0.24 * smooth(a2 / 0.7) + (0.05 * math.sin(a2 * 9) * math.exp(-a2 * 2.0) if a2 > 0 else 0)
        cc = c + UP * (0.09 * abs(math.sin(t * 11)) if moving else 0.0)
        if sink > 0.01:   # pasir terganggu di sekeliling blok
            for k in range(9):
                an = 2 * math.pi * k / 9 + 0.3; rr = 0.78 + 0.1 * math.sin(k * 2.3); x, y = c[0] + rr * math.cos(an), c[1] + rr * math.sin(an)
                d.pyramid(x, y, c[2] - 0.02, 0.34 * sink / 0.52, 0.2 * sink / 0.52, (206, 172, 124), n=5, rot=k * 1.1)
        block(d, cc if not sink else c, f, t, pitch, sink, vis)
        if moving:   # debu di belakang blok semasa mengejar
            for k in range(5):
                tk = math.floor(t / 0.13) * 0.13 - k * 0.13; a = t - tk; p = bpos(tk) - bdir(tk) * 0.55
                puff(d, p[0] + 0.18 * math.sin(tk * 37), p[1] + 0.18 * math.cos(tk * 23), p[2] + 0.12 + 0.35 * a, 0.2 * (0.5 + a) * (1 - a / 0.8), tk * 5, 0.97)
        burst(d, bpos(t_ters + 0.1) + bdir(t_ters + 0.1) * 0.4, t, t_ters, 1.0)
        burst(d, PB + FB * 0.3, t, t_terb, 1.15)
    scroll(d, t)
    return d, glows
M1 = [(0.0, (3, -92, 56), (1.5, -6.5, 0)), (T2 - 0.2, (3, -104, 66), (1.5, -6.5, 0))]
M6 = [(T6 - 0.3, (3, -98, 60), (1.5, -6.5, 0)), (t_follow, (3, -104, 66), (1.5, -6.5, 0)), (S.END, (3, -108, 69), (1.5, -6.5, 0))]
SO = SCR - PB
KO = [(T2 - 0.2, (5.5, -9.5, 5.0), (0, 1.5, 0.6)), (t_ters, (5.0, -7.5, 3.8), (0, 0.8, 0.6)), (T3 - 0.2, (-4.5, -6.5, 3.2), (0, 0.5, 0.6)), (t_kali, (-5.5, -8.0, 4.0), (0, 1.5, 0.6)),
      (t_terb + 0.9, (-4.2, -4.6, 2.5), (0, 0.2, 0.5)), (T4 - 0.2, (-3.6, -5.0, 2.7), (0, 0.2, 0.5)), (t_tidak, (1.5, -7.5, 3.6), (0, 2.0, 0.6)), (T5 - 0.2, (3.5, -8.5, 4.2), (0, 3.0, 0.6)),
      (t_surat + 0.4, (SO[0] + 3.2, SO[1] - 5.4, 2.6), (SO[0] - 0.2, SO[1], SO[2] - 0.15)), (T6 - 0.3, (SO[0] + 2.4, SO[1] - 5.0, 2.5), (SO[0] - 0.2, SO[1], SO[2] - 0.15))]
def cam(t):
    if t <= T2 - 0.2: return camera(M1, t, lift=0)
    if t >= T6 + 1.4: return camera(M6, t, lift=0)
    b = (bpos(t) + bpos(t - 0.15) + bpos(t - 0.3)) / 3.0; o, g = camera(KO, t, lift=0); p, g = b + o, b + g
    a = smooth((t - (T2 - 0.2)) / 1.6)
    if a < 1: p0, g0 = camera(M1, T2 - 0.2, lift=0); p, g = p0 * (1 - a) + p * a, g0 * (1 - a) + g * a
    c = smooth((t - (T6 - 0.3)) / 1.7)
    if c > 0: p1, g1 = camera(M6, t, lift=0); p, g = p * (1 - c) + p1 * c, g * (1 - c) + g1 * c
    return p, g
def env(t):
    if t < T2: return pmix("dawn", "day", (t - T2 + 1.0) / 1.5)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("day", "dusk", (t - t_tidak) / 3.0)
    if t < T6: return PAL["dusk"]
    return pmix("dusk", "day", (t - T6) / 1.5)
def banchor(t):
    c = bpos(t); return (c[0], c[1], c[2] + 1.2)
MID = polyline(ROUTE, 0.52)
run(dict(S=S, tag="sq", out=os.environ.get("OUT", "suraqah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0050,
    hook=[(0.1, [("Dikejar ", REDT), ("ketika hijrah", INK)], 330)],
    labels=[("Makkah", None, (MK[0], MK[1], 1.6), 0.9, T2 - 0.4, INK), ("Madinah", None, (MD[0], MD[1], 1.6), 2.6, T2 - 0.4, INK),
            ("Suraqah bin Malik", None, banchor, t_suraqah, t_apabila - 0.2, REDT), ("Terbenam hingga lutut", None, (PB[0], PB[1], PB[2] + 1.0), t_hingga - 0.1, T4 - 0.3, REDT),
            ("Surat jaminan keselamatan", None, (SCR[0], SCR[1], SCR[2] + 0.75), t_surat + 0.5, T6 - 0.4, GOLDT),
            ("Makkah", None, (MK[0], MK[1], 1.6), T6 + 1.5, t_peng - 0.3, INK), ("Madinah", None, (MD[0], MD[1], 1.6), T6 + 1.5, t_peng - 0.3, INK),
            ("Makkah ke Madinah", "beberapa jam sahaja", (MID[0], MID[1], 0.8), t_dalam, t_follow - 0.3, GOLDT)],
    caps=[(t_ters - 0.1, T3 - 0.2, [("Tersungkur ", REDT), ("dan terjatuh", INK)]), (T3 + 0.2, t_kali - 0.2, [("Mengejar ", INK), ("lagi", REDT)]),
          (t_minta - 0.1, t_tidak - 0.5, [("Meminta ", INK), ("jaminan keselamatan", GOLDT)]), (t_tidak - 0.3, t_hanya - 0.5, [("Tidak mengambil ", INK), ("apa-apa", GRN)]),
          (t_rahsia - 0.1, T5 - 0.2, [("“Rahsiakan ", INK), ("perihal kami”", GOLDT)]), (t_hadis - 0.1, T6 - 0.2, [("HR Bukhari", INK)]),
          (t_peng + 0.1, t_tiada - 0.2, [("Apabila ", INK), ("Allah menjaga", GRN)]), (t_tiada - 0.1, t_follow - 0.2, [("Tiada siapa dapat ", INK), ("memudaratkan", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Apabila Allah menjaga, tiada siapa dapat memudaratkan", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_ters, 0.8], [t_terb, 0.9]], "ticks": [t_ganjaran, t_suraqah, t_seru, t_rahsia], "riser_end": t_ters, "shimmer": t_surat, "pop": [t_follow, t_untuk]}))
