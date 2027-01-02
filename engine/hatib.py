# Sirah: surat Hatib bin Abi Balta'ah (HR Bukhari 3007; skrip lulus Zaid 2 Jan 2027). Gaya pilot 2027.
# TANPA manusia: Rasulullah SAW, Ali, Umar, Hatib dan wanita pembawa surat TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda).
# Pembawa surat hanya SATU blok usungan (kotak di atas blok, berbendera kecil, tiada orang); surat di dalamnya hanya cahaya yang menembusi kotak.
# Utusan ialah TIGA blok kecil berbendera hijau (unit()). Surat ialah objek: segi empat krim dengan meterai dan garisan abstrak (bukan tulisan sebenar).
# "Ahli Badar": pil emas dan cahaya hangat menyeluruh di atas bandar (bukan penanda mana-mana individu).
# Arah: +y utara, +x timur. Madinah di utara, Makkah di selatan (lembah di antara dua rabung); Raudhah Khakh di laluan, tidak jauh dari Madinah. Bukan skala sebenar.
# Label tempat hanya yang disebut skrip: Makkah dan Raudhah Khakh. Kaabah kecil di Makkah (pintu pada dinding +x); tiada tawaf digambarkan.
from ezlib import *
random.seed(107)
SC = [["Sepucuk surat rahsia sedang dibawa ke Makkah,", "tersembunyi dalam ikatan rambut seorang wanita.", "Isinya memberitahu sebahagian urusan Rasulullah", "kepada orang musyrikin Makkah."],
      ["Rasulullah mengutus Ali bersama dua orang sahabat", "mengejarnya hingga ke Raudhah Khakh,", "dan surat itu ditemui."],
      ["Penulisnya seorang sahabat:", "Hatib bin Abi Balta'ah.", "Katanya: aku bukan murtad,", "aku hanya mahu keluargaku", "di Makkah dilindungi."],
      ["Rasulullah bersabda:", "dia berkata benar kepada kamu.", "Umar meminta izin menghukumnya.", "Baginda menjawab:", "dia telah menyertai Badar.", "Hadis riwayat Bukhari."],
      ["Pengajarannya:", "jangan lupakan jasa seseorang", "kerana satu kesilapan.", "#Follow El Zahra Travel."]]
S = Script(SC, os.environ.get("WORDS", "sirah-surat-hatib.json")); T1, T2, T3, T4, T5 = S.TS
t_sembunyi = S.t("tersembunyi"); t_isinya = S.t("Isinya"); t_kepada = S.t("kepada")
t_utus = S.t("mengutus", 1); t_kejar = S.t("mengejarnya", 1); t_raudhah = S.t("Raudhah", 1); t_khakh = S.t("Khakh", 1); t_surat = S.t("surat", 1); t_temui = S.t("ditemui", 1)
t_hatib = S.t("Hatib", 2); t_katanya = S.t("Katanya", 2); t_aku = S.t("aku", 2); t_aku2 = S.t("aku", 2, 1); t_dimak = S.t("di", 2)
t_dia = S.t("dia", 3); t_benar = S.t("benar", 3); t_umar = S.t("Umar", 3); t_hukum = S.t("menghukumnya", 3); t_baginda = S.t("Baginda", 3); t_serta = S.t("menyertai", 3); t_badar = S.t("Badar", 3); t_hadis = S.t("Hadis", 3)
t_jangan = S.t("jangan", 4); t_kerana = S.t("kerana", 4); t_follow = S.t("Follow", 4); t_travel = S.t("Travel", 4)
# masa perkataan selepas "Raudhah" ialah anggaran: semua animasi diikat kepada perkataan dan permulaan babak, dengan tempoh relatif
t_balik = t_katanya; t_tiba = T4 + 0.5   # surat mula dibawa pulang, dan tiba di Madinah
MD, MK = (0.0, 34.0), (5.0, -36.0)
ROUTE = [MD, (-3.0, 22.0), (-5.0, 8.0), (-3.0, -8.0), (1.0, -22.0), MK]
UK = 0.36   # Raudhah Khakh di sepanjang laluan (ilustrasi)
PEAKS = [(sg * random.uniform(15, 38), random.uniform(-20, 48), random.uniform(2.5, 5.5), random.uniform(2.8, 4.4)) for sg in (-1, 1) for _ in range(12)]
PEAKS += [(MK[0] + sg * random.uniform(10.5, 15), MK[1] + random.uniform(-9, 9), random.uniform(5, 8), random.uniform(3.4, 4.6)) for sg in (-1, 1) for _ in range(5)]   # lembah Makkah: rabung di timur dan barat
def hgt(x, y):
    z = 0.14 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.07 * math.sin(x * 0.53 + y * 0.41) + 0.25
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 1.0) / 4.5)); return np.array([226, 192, 144.0]) * (1 - k) + np.array([150, 108, 86.0]) * k
RP = [polyline(ROUTE, i / 240.0) for i in range(241)]
def droad(x, y): return min(math.hypot(x - a, y - b) for a, b in RP)
def P3(xy, dz=0.0): return np.array([xy[0], xy[1], hgt(xy[0], xy[1]) + dz])
def rpos(u): return P3(polyline(ROUTE, u))
def rdir(u):
    a, b = polyline(ROUTE, u - 0.004), polyline(ROUTE, u + 0.004); v = np.array([b[0] - a[0], b[1] - a[1], 0.0]); return v / np.linalg.norm(v)
G = rpos(UK); MDC = P3(MD); MKC = P3(MK); UP = np.array([0, 0, 1.0])
def houses(sc, cx, cy, rad, n, hole):
    placed = []
    for _ in range(n * 8):
        ang = random.uniform(0, 6.283); r = rad * math.sqrt(random.random()); x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.9; sx, sy = random.uniform(0.7, 1.5), random.uniform(0.7, 1.5)
        if r < hole or droad(x, y) < 1.25 or any(abs(x - px) < (sx + ps) / 2 + 0.2 and abs(y - py) < (sy + pq) / 2 + 0.2 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.5, 1.2); tone = random.uniform(0.88, 1.08)
        sc.box(x, y, hgt(x, y) - 0.1, sx, sy, h, (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone))
        if len(placed) >= n: break
    return placed
ROOFS = []
def build():
    sc = Scene(); terrain(sc, hgt, col, n=72, ext=86.0)
    for i in range(240):   # jalan padang pasir
        (xa, ya), (xb, yb) = RP[i], RP[i + 1]; L = math.hypot(xb - xa, yb - ya); nx, ny = -(yb - ya) / L * 0.5, (xb - xa) / L * 0.5; tn = 0.95 + 0.08 * math.sin(i * 1.7)
        sc.quad((xa - nx, ya - ny, hgt(xa, ya) + 0.03), (xa + nx, ya + ny, hgt(xa, ya) + 0.03), (xb + nx, yb + ny, hgt(xb, yb) + 0.03), (xb - nx, yb - ny, hgt(xb, yb) + 0.03), (244 * tn, 222 * tn, 180 * tn), layer=1, ds=True)
    ROOFS.extend(houses(sc, MD[0], MD[1], 5.6, 70, 2.2))   # Madinah: rumah kecil dan pohon kurma
    k = 0
    while k < 46:
        x, y = MD[0] + random.uniform(-7.5, 7.5), MD[1] + random.uniform(-6, 8)
        if droad(x, y) > 1.0 and math.hypot(x - MD[0], y - MD[1]) > 2.0: palm(sc, hgt, x, y); k += 1
    houses(sc, MK[0], MK[1], 6.0, 85, 2.0)   # Makkah: lembah, Kaabah kecil
    z = MKC[2]; sc.quad((MK[0] - 1.7, MK[1] - 1.7, z + 0.04), (MK[0] + 1.7, MK[1] - 1.7, z + 0.04), (MK[0] + 1.7, MK[1] + 1.7, z + 0.04), (MK[0] - 1.7, MK[1] + 1.7, z + 0.04), (238, 232, 218), layer=1, ds=True)
    sc.box(MK[0], MK[1], z, 1.1, 1.1, 1.3, (26, 24, 26), top=(40, 38, 40)); sc.box(MK[0], MK[1], z + 0.9, 1.14, 1.14, 0.12, (212, 170, 70)); sc.box(MK[0] + 0.56, MK[1] - 0.2, z + 0.25, 0.04, 0.26, 0.34, (226, 180, 72))
    m = 14   # Raudhah Khakh: tompok hijau dan beberapa pokok (di sisi utara supaya tidak melindungi pandangan)
    rim = [(G[0] + (3.4 + 0.5 * math.sin(i * 2.1)) * math.cos(6.283 * i / m), G[1] + 0.8 + (2.9 + 0.4 * math.cos(i * 1.3)) * math.sin(6.283 * i / m)) for i in range(m)]
    for i in range(m):
        a, b = rim[i], rim[(i + 1) % m]
        if droad((a[0] + b[0] + G[0]) / 3, (a[1] + b[1] + G[1] + 0.8) / 3) > 0.0: sc.tri((G[0], G[1] + 0.8, G[2] + 0.02), (a[0], a[1], hgt(*a) + 0.02), (b[0], b[1], hgt(*b) + 0.02), (132 * random.uniform(0.94, 1.06), 168, 104), layer=0, ds=True)
    k = 0
    while k < 13:
        an = random.uniform(0.15, 3.0); r = random.uniform(1.7, 3.3); x, y = G[0] + r * math.cos(an), G[1] + 0.6 + r * math.sin(an) * 0.85
        if droad(x, y) < 1.1: continue
        if k % 3 == 0:
            zz = hgt(x, y); hh = random.uniform(0.5, 0.8); sc.box(x, y, zz, 0.16, 0.16, hh, (104, 76, 54)); sc.pyramid(x, y, zz + hh - 0.1, 0.6, 1.0, (60, 132, 80), n=5, rot=random.uniform(0, 3)); sc.pyramid(x, y, zz + hh + 0.3, 0.42, 0.8, (74, 150, 90), n=5, rot=random.uniform(0, 3))
        else: palm(sc, hgt, x, y)
        k += 1
    return sc
# --- pergerakan (semua fungsi masa; selanjar) ---
def u_lit(t): return lerp(0.125, UK, 1 - (1 - clamp((t + 1.2) / (t_raudhah + 1.2))) ** 1.5)
def u_rid(t):
    if t < t_balik: return lerp(0.02, UK - 0.024, smooth((t - t_utus) / max(0.8, t_khakh - t_utus)))
    return lerp(UK - 0.024, 0.045, smooth((t - t_balik) / (t_tiba - t_balik)))
def Lp(t): return rpos(u_lit(t))
def Rp(t): return rpos(u_rid(t))
HOV = G + np.array([0.35, -0.5, 3.0])
def Tp(t):   # kedudukan surat: naik dari usungan, terapung, dibawa pulang di atas tiga blok, berhenti di atas Madinah
    a = smooth((t - t_surat - 0.15) / 1.1); p = (G + UP * 0.85) * (1 - a) + HOV * a
    b = smooth((t - t_balik) / 1.2)
    if b > 0: p = p * (1 - b) + (Rp(t) + UP * 3.0) * b
    c = smooth((t - (t_tiba - 0.6)) / 1.4)
    if c > 0: p = p * (1 - c) + (MDC + UP * 3.0) * c
    return p + UP * 0.08 * math.sin(t * 2.0)
def mapness(t): return smooth((t - t_isinya - 0.1) / 1.3) * (1 - smooth((t - (T2 - 0.1)) / 0.7)) + smooth((t - T5 - 0.2) / 1.5)
ND = 110; DOTS = [(i / (ND - 1.0), polyline(ROUTE, i / (ND - 1.0))) for i in range(ND)]
GOLD, HOT, CREAM = (255, 206, 96), (255, 244, 214), (247, 240, 220)
def litter(d, c, f, t, s, moving):
    # SATU blok usungan: blok bawah, kotak usungan bertirai dan bumbung, bendera kecil. Tiada orang, tiada bentuk haiwan.
    rot = math.atan2(f[1], f[0]); z = c[2] + (0.05 * abs(math.sin(t * 6.5)) if moving else 0.0); x, y = c[0], c[1]
    d.box(x, y, z, 0.95 * s, 0.56 * s, 0.42 * s, (178, 136, 94), rot=rot, top=(204, 164, 118))
    d.box(x, y, z + 0.42 * s, 0.62 * s, 0.5 * s, 0.46 * s, (132, 54, 62), rot=rot, top=(150, 66, 72))
    d.box(x, y, z + 0.60 * s, 0.64 * s, 0.52 * s, 0.07 * s, (236, 222, 190), rot=rot)
    d.pyramid(x, y, z + 0.88 * s, 0.46 * s, 0.3 * s, (160, 74, 78), rot=rot + 0.785)
    bx, by = x - f[0] * 0.40 * s, y - f[1] * 0.40 * s; fl = 0.08 * math.sin(t * 7)
    d.box(bx, by, z + 0.42 * s, 0.05 * s, 0.05 * s, 0.85 * s, (44, 32, 32))
    d.tri((bx, by, z + 1.27 * s), (bx, by, z + 0.98 * s), (bx - f[0] * 0.42 * s + fl, by - f[1] * 0.42 * s, z + 1.12 * s), (236, 224, 196), ds=True)
def puff(d, x, y, z, r, rot):
    if r > 0.02: d.pyramid(x, y, z, r, r * 0.9, (238, 214, 172), n=5, rot=rot, ds=True); d.pyramid(x, y, z, r, -r * 0.6, (216, 188, 146), n=5, rot=rot, ds=True)
def ring(d, c, r, w, colr, n=36):
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.7) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], colr, emit=True, ds=True)
def letter(d, c, t, s, shake=0.0):
    # surat berlipat: segi empat krim, garisan lipatan, garisan abstrak (bukan tulisan) dan meterai bulat
    if s <= 0.03: return
    a = 0.14 * math.sin(t * 1.3) + shake * 0.10 * math.sin(t * 31); w = np.array([math.cos(a), math.sin(a), 0.0]); nrm = np.array([-w[1], w[0], 0.0]); v = UP * math.cos(0.30) + nrm * math.sin(0.30); o = np.cross(v, w)
    hw, hh = 0.66 * s, 0.44 * s
    def Q(x, y, off=0.0): return tuple(c + w * x + v * y + o * off)
    d.quad(Q(-hw, -hh), Q(hw, -hh), Q(hw, hh), Q(-hw, hh), CREAM, ds=True, emit=True, layer=3)
    d.quad(Q(-hw, 0.10 * s), Q(hw, 0.10 * s), Q(hw, hh), Q(-hw, hh), (236, 226, 200), ds=True, emit=True, layer=3)
    for yy, x0, x1 in ((0.30, -0.5, 0.5), (0.20, -0.5, 0.34), (-0.02, -0.5, 0.46), (-0.13, -0.5, 0.12)):
        d.quad(Q(x0 * s, (yy - 0.022) * s), Q(x1 * s, (yy - 0.022) * s), Q(x1 * s, (yy + 0.022) * s), Q(x0 * s, (yy + 0.022) * s), (150, 124, 96), ds=True, emit=True, layer=4)
    n = 10; cx, cy, r = 0.34 * s, -0.22 * s, 0.13 * s
    for i in range(n):
        a0, a1 = 6.283 * i / n, 6.283 * (i + 1) / n
        d.tri(Q(cx, cy), Q(cx + r * math.cos(a0), cy + r * math.sin(a0)), Q(cx + r * math.cos(a1), cy + r * math.sin(a1)), (168, 52, 44) if i % 2 else (150, 44, 40), ds=True, emit=True, layer=4)
OFF3 = [(0.0, 0.0, 0.0), (-0.75, 0.75, 1.7), (0.75, 0.55, 3.1)]   # (sisi, belakang, fasa) tiga blok utusan
def dynamic(t):
    d = Scene(); glows = []; mp = clamp(mapness(t))
    # usungan
    ul = u_lit(t); c = rpos(ul); f = rdir(ul); moving = t < t_raudhah; sl = 1.0 + 2.6 * mp
    if t < T3 + 1.0 or mp > 0.02: litter(d, c, f, t, sl, moving)
    if moving and mp < 0.5:
        for k in range(4):
            tk = math.floor(t / 0.22) * 0.22 - k * 0.22; a = t - tk; p = rpos(u_lit(tk)) - rdir(u_lit(tk)) * 0.6
            puff(d, p[0] + 0.12 * math.sin(tk * 37), p[1], p[2] + 0.08 + 0.25 * a, 0.13 * (0.5 + a) * (1 - a / 0.95), tk * 5)
    # surat: sebelum ditemui hanya cahaya yang menembusi kotak usungan
    hid = 1 - smooth((t - t_surat - 0.1) / 0.6)
    if hid > 0.02 and mp < 0.6:
        pul = 0.30 + 0.07 * math.sin(t * 4.2) + 0.16 * smooth((t - t_sembunyi + 0.2) / 0.6) * (1 - smooth((t - t_isinya) / 1.0))
        glows.append((c[0], c[1], c[2] + 0.66 + (0.05 * abs(math.sin(t * 6.5)) if moving else 0), pul * hid * (1 - mp)))
    ls = back((t - t_surat - 0.1) / 0.7)
    if t > t_surat + 0.1:
        tp = Tp(t); big = 1.0 + 0.25 * smooth((t - T3) / 1.0) + 0.25 * smooth((t - t_tiba) / 1.0) + 3.0 * smooth((t - T5 - 0.2) / 1.5)
        shake = smooth((t - t_umar) / 0.5) * (1 - smooth((t - t_baginda) / 0.8))
        letter(d, tp, t, ls * big, shake)
    # tiga blok utusan berbendera hijau
    vis = ease((t - (T2 + 0.5)) / 0.5) * (1 - smooth((t - t_tiba - 0.5) / 0.8))   # selepas menyerahkan surat, blok utusan berundur daripada gambar
    if vis > 0.03:
        ur = u_rid(t); rc = rpos(ur); rf = rdir(ur); back_ = t >= t_balik; fw = -rf if back_ else rf; rr_ = np.array([fw[1], -fw[0], 0.0]); run_ = (t_utus < t < t_khakh) or (t_balik < t < t_tiba)
        for (sx_, bk, ph) in OFF3:
            p = rc + rr_ * sx_ - fw * bk; unit(d, hgt, p[0], p[1], t, ph, MUSB, MUSF, s=vis, hop=run_, big=1.35)
            if run_:
                for k in range(3):
                    tk = math.floor(t / 0.13) * 0.13 - k * 0.13; a = t - tk; q = rpos(u_rid(tk)) + rr_ * sx_ - fw * (bk + 0.5)
                    puff(d, q[0] + 0.15 * math.sin(tk * 37 + ph), q[1] + 0.15 * math.cos(tk * 23), q[2] + 0.1 + 0.35 * a, 0.2 * (0.5 + a) * (1 - a / 0.55), tk * 5 + ph)
    # peta: titik laluan emas dari usungan ke Makkah (babak 1), seluruh laluan (babak 5)
    if mp > 0.03:
        last = t >= T5; drawn = 1.0 if last else lerp(ul, 1.0, clamp((t - t_isinya - 0.6) / max(1.0, (T2 - 0.6) - (t_isinya + 0.6))))
        for u, (x, y) in DOTS:
            if (not last and u < ul + 0.03) or u > drawn: continue
            sz = 0.95 * mp * ease((drawn - u) * 14 + (1.0 if last else 0.0))
            if sz > 0.03: d.box(x, y, hgt(x, y) + 0.06, sz, sz, 0.2, GOLD, emit=True)
    # "keluargaku di Makkah dilindungi": gelang emas lembut di sekeliling Makkah
    if t_aku2 - 0.2 < t < T4 + 0.6:
        for k in range(2):
            a = (t - t_aku2 - 0.5 * k) % 2.6; ring(d, (MK[0], MK[1], MKC[2] + 0.12), 2.6 + a * 2.2, max(0.06, 0.34 - 0.12 * a), GOLD)
    # "menyertai Badar": cahaya hangat menyeluruh di atas Madinah (gelang emas di tanah dan sinar pada bumbung; bukan penanda individu)
    wb = smooth((t - t_serta + 0.1) / 0.9) * (1 - smooth((t - T5 - 0.4) / 1.6))
    if wb > 0.02:
        for k in range(3):
            a = t - t_serta - 0.45 * k
            if 0 < a < 3.2: ring(d, (MD[0], MD[1], MDC[2] + 0.12), 2.2 + a * 3.6, max(0.05, 0.42 - 0.12 * a), HOT if k == 0 else GOLD)
        for i, (x, y, sx_, sy_) in enumerate(ROOFS):
            if y < MD[1] + 0.3: glows.append((x, y, hgt(x, y) + 1.3, wb * (1.6 + 0.25 * math.sin(t * 2.2 + i))))   # hanya bumbung di selatan dataran supaya cahaya tidak menutup surat
    return d, glows
# --- kamera: setiap kunci (masa, subjek, ofset kedudukan, ofset sasaran); subjek dinilai pada masa semasa supaya kamera mengikut objek bergerak ---
def cG(t): return G
def cMD(t): return MDC
def cMK(t): return MKC
def c0(t): return np.zeros(3)
MAPP, MAPT = (3.0, -114.0, 66.0), (1.5, -15.0, 0.0)
K = [(-1.2, Lp, (2.6, -4.6, 1.9), (0, 0, 0.7)), (t_sembunyi, Lp, (1.5, -3.3, 1.35), (0, 0, 0.7)), (t_isinya - 0.1, Lp, (-1.4, -3.6, 1.6), (0, 0, 0.7)),
     (t_isinya + 1.5, c0, MAPP, MAPT), (T2 - 0.1, c0, (3.0, -118.0, 69.0), MAPT),
     (T2 + 0.8, Rp, (4.2, -7.5, 3.4), (0, 0.5, 0.6)), (t_kejar, Rp, (3.4, -6.5, 2.8), (0, -0.5, 0.6)),
     (t_raudhah, cG, (4.6, -7.4, 3.8), (-0.2, 0.9, 0.7)), (t_surat, cG, (3.6, -6.4, 3.2), (0, 0.5, 1.0)), (T3 - 0.1, cG, (2.4, -5.8, 3.0), (0.3, -0.4, 2.6)),
     (t_hatib, Tp, (1.2, -5.6, 0.7), (0, 0, -0.25)), (t_katanya, Tp, (-1.0, -6.0, 0.6), (0, 0, -0.25)), (t_aku2 - 0.5, Tp, (2.0, -7.5, 1.8), (0, 0, -0.8)),
     (t_aku2 + 0.4, cMK, (7.0, -16.0, 10.5), (0, 0.5, 0.6)), (T4 - 0.3, cMK, (5.0, -14.0, 9.0), (0, 0.5, 0.6)),
     (T4 + 0.5, cMD, (3.4, -9.5, 4.8), (0, 0, 2.4)), (t_umar, cMD, (-1.6, -7.8, 4.0), (0, 0, 2.5)), (t_baginda, cMD, (-2.8, -8.4, 4.2), (0, 0, 2.5)),
     (t_badar + 0.3, cMD, (0.5, -13.5, 7.4), (0, 0.5, 1.4)), (T5 - 0.1, cMD, (1.5, -15.0, 8.4), (0, 0.5, 1.4)),
     (T5 + 1.7, c0, MAPP, MAPT), (t_follow, c0, (3.0, -117.0, 68.0), MAPT), (S.END, c0, (3.0, -121.0, 71.0), MAPT)]
def cam(t):
    ts = [k[0] for k in K]; tt = max(ts[0], min(ts[-1] - 1e-6, t)); i = max(j for j in range(len(ts) - 1) if ts[j] <= tt); u = smooth((tt - ts[i]) / (ts[i + 1] - ts[i]))
    a, b = K[i], K[i + 1]; pa, pb = a[1](t), b[1](t)
    return (pa + np.array(a[2])) * (1 - u) + (pb + np.array(b[2])) * u, (pa + np.array(a[3])) * (1 - u) + (pb + np.array(b[3])) * u
DIM = pmix("day", "war", 0.4)
def env(t):
    if t < T2: return pmix("dusk", "day", (t - t_isinya) / 1.5)
    if t < T3: return PAL["day"]
    if t < T4: return pmix("day", "dusk", (t - t_katanya) / 2.5)
    if t < t_serta: return pmix(pmix("dusk", "day", (t - T4) / 1.2), DIM, (t - t_umar) / 1.0)
    if t < T5: return pmix(DIM, "dawn", (t - t_serta + 0.1) / 1.0)
    return pmix("dawn", "day", (t - T5) / 2.0)
BADAR = pill((("Ahli Badar", INK),), 62, pad=(54, 28), bg=(255, 214, 120))
def overlay(base, d, t, proj):
    t0, t1 = t_serta + 0.1, t_hadis - 0.35
    if t0 <= t <= t1 + 0.25: paste(base, BADAR, W / 2, 330, clamp((t1 + 0.25 - t) / 0.25), max(0.05, back((t - t0) / 0.4)))
def lanchor(t): return tuple(Tp(t) + UP * 0.5)
run(dict(S=S, tag="htb", out=os.environ.get("OUT", "hatib.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0050, pilot=True, overlay=overlay,
    hook=[(-0.6, [("Surat rahsia ", INK), ("ke Makkah", GOLDT)], 330)],
    labels=[("Makkah", None, (MK[0], MK[1], MKC[2] + 1.6), t_isinya + 1.6, T2 - 0.5, INK),
            ("Raudhah Khakh", None, (G[0] - 1.6, G[1] + 2.2, G[2] + 1.6), t_raudhah, T3 - 0.4, GRN),
            ("Makkah", None, (MK[0], MK[1], MKC[2] + 1.5), t_dimak - 0.2, T4 - 0.4, INK),
            ("Makkah", None, (MK[0], MK[1], MKC[2] + 1.6), T5 + 1.8, t_follow - 0.3, INK)],
    caps=[(max(T2 + 0.25, t_utus - 0.2), t_kejar - 0.2, [("Ali ", GRN), ("dan dua sahabat", INK)]), (t_surat - 0.1, T3 - 0.3, [("Surat itu ", INK), ("ditemui", GOLDT)]),
          (t_hatib - 0.1, t_katanya - 0.2, [("Hatib ", GOLDT), ("bin Abi Balta'ah", INK)]), (t_aku - 0.1, t_aku2 - 0.3, [("“Aku ", INK), ("bukan murtad”", GRN)]),
          (t_aku2 - 0.1, T4 - 0.3, [("Mahu keluarga ", INK), ("dilindungi", GOLDT)]),
          (t_dia - 0.1, t_umar - 0.3, [("“Dia ", INK), ("berkata benar”", GRN)]), (t_umar - 0.1, t_baginda - 0.3, [("Umar ", INK), ("meminta izin", REDT)]),
          (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]), (t_jangan - 0.1, t_follow - 0.2, [("Jangan lupakan ", INK), ("jasa", GOLDT)])],
    cta=(t_follow, t_travel, t_travel + 0.5), lesson="Jangan lupakan jasa kerana satu kesilapan", white=[t_serta + 0.05],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.35], [t_khakh, 0.5], [t_umar, 0.45], [t_serta + 0.05, 0.4]], "ticks": [t_sembunyi, t_utus, t_hatib, t_benar],
            "riser_end": t_surat, "shimmer": t_serta + 0.05, "water": False, "pop": [t_follow, t_travel]}))
