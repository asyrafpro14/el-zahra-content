# Sirah: rumah Abu Ayyub al-Ansari (hadis riwayat Muslim 2053c). TANPA manusia dalam apa-apa bentuk:
# Rasulullah, Abu Ayyub dan mana-mana orang TIDAK digambarkan (tiada blok, tiada susuk, tiada bayang, tiada cahaya yang mewakili sesiapa).
# Hanya objek: sebuah rumah bata tanah dua tingkat, keratan rumah (dinding hadapan diturunkan), dua tingkat KOSONG dengan pencahayaan SAMA.
# Semakan Zaid (11 Dis 2026): TIADA cahaya di tingkat bawah (cahaya yang menandakan tempat Baginda ialah satu bentuk gambaran), jadi semua tingkap
# hanya daun kayu tertutup yang serupa di kedua-dua tingkat. Label tingkat hanya "Tingkat bawah" dan "Tingkat atas" (tanpa nama).
# Satu-satunya cahaya dalam rumah: sebuah pelita tanah liat kecil di satu sudut tingkat atas (babak 4, "bermalam di satu sudut").
# JANGAN tambah: tempoh tinggal, kisah tempayan pecah, kisah bawang putih, tapak rumah hari ini. Babak 6 hanya berlabel "Madinah, hari ini".
# Orientasi: +y utara, kamera sentiasa di selatan rumah. Rumah di asalan; Madinah hari ini (geometri PRESET madinah) dibina jauh di x = BX.
from ezlib import *
random.seed(311)
SC = [["Apabila Rasulullah tiba di Madinah,", "di rumah siapakah Baginda tinggal?"],
      ["Rumah Abu Ayyub al-Ansari."],
      ["Baginda di tingkat bawah,", "dan Abu Ayyub di tingkat atas."],
      ["Pada suatu malam,", "Abu Ayyub tersedar:", "kami berjalan di atas kepala Rasulullah?", "Lalu mereka beralih ke tepi,", "dan bermalam di satu sudut."],
      ["Kata Baginda:", "tingkat bawah lebih mudah.", "Jawab Abu Ayyub:", "aku tidak akan berada di atas bumbung,", "sedangkan engkau di bawahnya.", "Lalu Baginda berpindah ke atas,", "dan Abu Ayyub ke bawah.", "Hadis riwayat Muslim."],
      ["Hari ini, jemaah boleh mengenang kisah ini di Madinah.", "Pengajarannya: adab lahir daripada kasih.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-ayyub-al-ansari.json")); T1, T2, T3, T4, T5, T6 = S.TS
for _sc in (0, 3): S.DISP[S.wi("Rasulullah", _sc)] = S.SCRIPT[S.wi("Rasulullah", _sc)].replace("Rasulullah", "Rasulullah SAW")   # paparan sahaja, seperti taif.py
t_madinah = S.t("Madinah"); t_dirumah = S.t("di", 0, 1)
t_tingkat3 = S.t("tingkat", 2); t_dan3 = S.t("dan", 2); t_tingkat3b = S.t("tingkat", 2, 1)
t_abu4 = S.t("Abu", 3); t_tersedar = S.t("tersedar", 3); t_kami = S.t("kami", 3); t_lalu4 = S.t("Lalu", 3); t_bermalam = S.t("bermalam", 3); t_satu = S.t("satu", 3)
t_tingkat5 = S.t("tingkat", 4); t_jawab = S.t("Jawab", 4); t_bumbung = S.t("bumbung", 4); t_lalu5 = S.t("Lalu", 4); t_berpindah = S.t("berpindah", 4); t_dan5 = S.t("dan", 4); t_kebawah = S.t("ke", 4, 1); t_hadis = S.t("Hadis", 4)
t_mengenang = S.t("mengenang", 5); t_peng = S.t("Pengajarannya", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
BX = 400.0                                              # dunia kedua: Madinah hari ini
WX, DY, WT, F, SL = 2.1, 1.6, 0.16, 1.5, 0.14           # rumah: separuh lebar, separuh dalam, tebal dinding, tinggi tingkat, tebal lantai
ZS, ZU, ZR = F, F + SL, 2 * F + SL                      # bawah lantai atas, aras lantai atas, bawah bumbung
MUD, MUDT, MUDS = (198, 156, 112), (222, 184, 138), (184, 142, 100)
PLAS, FLOOR, WOOD, WOODT, DARKW, GOLD = (232, 210, 176), (214, 186, 146), (134, 100, 70), (164, 126, 90), (98, 70, 48), (255, 214, 120)
LAMP = (1.45, 0.95)                                     # pelita di sudut timur laut tingkat atas
PEAKS = [(random.uniform(-70, 70), random.uniform(46, 76), random.uniform(4, 9), random.uniform(6, 10)) for _ in range(12)]
def hgt_a(x, y):
    r = math.hypot(x, y); z = (0.06 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + clamp((r - 24.0) / 14.0) * (0.7 + 0.8 * math.sin(x * 0.13 + 1.0) * math.cos(y * 0.11))) * min(1.0, r / 9.0)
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
def avoid(x, y, m=0.0):   # kosong: rumah dan halaman, serta lorong di selatan rumah (garis pandang kamera)
    return (abs(x) < 4.2 + m and -3.0 - m < y < 3.4 + m) or (abs(x) < 6.5 + m and y < 2.0 + m)
def town(sc, n):
    placed = []
    for _ in range(n * 40):
        a = random.uniform(0, 6.283); r = math.sqrt(random.random()); x, y = 19.0 * r * math.cos(a), 2.0 + 17.0 * r * math.sin(a); sx, sy = random.uniform(0.9, 1.9), random.uniform(0.9, 1.9)
        if avoid(x, y, 0.7) or any(abs(x - px) < (sx + ps) / 2 + 0.3 and abs(y - py) < (sy + pq) / 2 + 0.3 for px, py, ps, pq in placed): continue
        placed.append((x, y, sx, sy)); h = random.uniform(0.7, 1.6); tone = random.uniform(0.88, 1.08)
        sc.box(x, y, hgt(x, y) - 0.1, sx, sy, h, (204 * tone, 166 * tone, 122 * tone), top=(236 * tone, 206 * tone, 160 * tone))
        if len(placed) >= n: break
def mosque(sc, cx, s, wx, wy, dome):   # geometri PRESET madinah (tips_batch.py), dibesarkan s kali
    wx, wy = wx * s, wy * s
    sc.quad((cx - wx - 1.6 * s, -wy - 1.8 * s, 0.04), (cx + wx + 1.6 * s, -wy - 1.8 * s, 0.04), (cx + wx + 1.6 * s, wy + 1.8 * s, 0.04), (cx - wx - 1.6 * s, wy + 1.8 * s, 0.04), (236, 226, 204), layer=1, ds=True)
    sc.box(cx, 0, 0, 2 * wx, 2 * wy, 1.3 * s, (244, 240, 230), top=(250, 248, 242))
    for dx, dy, rr, hh in dome: sc.pyramid(cx + dx * s, dy * s, 1.3 * s, rr * s, hh * s, (40, 128, 86), n=8)
    for mx, my_ in [(-wx - 0.2 * s, -wy - 0.2 * s), (wx + 0.2 * s, -wy - 0.2 * s), (-wx - 0.2 * s, wy + 0.2 * s), (wx + 0.2 * s, wy + 0.2 * s)]:
        sc.box(cx + mx, my_, 0, 0.4 * s, 0.4 * s, 3.4 * s, (244, 240, 230)); sc.pyramid(cx + mx, my_, 3.4 * s, 0.34 * s, 0.6 * s, (212, 170, 70), n=6)
STARS = [(random.uniform(-150, 150), 260.0, random.uniform(40, 190), random.uniform(0.5, 1.0)) for _ in range(70)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=66, ext=84.0); terrain(sc, hgt, col, n=60, ext=84.0, cx=BX)
    # ---- Madinah lama ----
    for i in range(40):       # lorong pasir dari selatan ke pintu rumah
        ya, yb = -60.0 + 58.2 * i / 40, -60.0 + 58.2 * (i + 1) / 40
        sc.quad((-0.8, ya, hgt(-0.8, ya) + 0.05), (0.8, ya, hgt(0.8, ya) + 0.05), (0.8, yb, hgt(0.8, yb) + 0.05), (-0.8, yb, hgt(-0.8, yb) + 0.05), (242, 224, 190), layer=1, ds=True)
    sc.quad((-3.6, -2.6, 0.06), (3.6, -2.6, 0.06), (3.6, 2.8, 0.06), (-3.6, 2.8, 0.06), (236, 214, 176), layer=1, ds=True)   # halaman rumah
    town(sc, 150)
    for px, py in ((-3.5, 1.2), (3.6, 1.9), (-3.2, 2.9), (3.3, 0.4)): palm(sc, hgt, px, py)
    n = 0
    while n < 110:            # pokok kurma oasis
        a = random.uniform(0, 6.283); r = random.uniform(6, 27); x, y = r * math.cos(a), 2 + r * math.sin(a) * 0.9
        if avoid(x, y, 1.0): continue
        palm(sc, hgt, x, y); n += 1
    for _ in range(40):       # batu kecil di padang pasir
        x, y = random.uniform(-26, 26), random.uniform(-70, -20); s_ = random.uniform(0.25, 0.7); tone = random.uniform(0.8, 1.1)
        if abs(x) > 2.6: sc.box(x, y, hgt(x, y) - 0.05, s_, s_, s_ * 0.55, (156 * tone, 124 * tone, 96 * tone), rot=random.uniform(0, 3))
    # ---- Madinah hari ini (PRESET madinah) ----
    city(sc, hgt, BX, 0, 15.5, 190, hole=7.4); mosque(sc, BX, 1.5, 2.5, 1.8, [(-1.2, 0.4, 0.95, 0.9)])
    for _ in range(80):
        a = random.uniform(0, 6.283); r = random.uniform(17, 27); palm(sc, hgt, BX + r * math.cos(a), r * math.sin(a))
    return sc
def wall_v(t): return 1 - smooth((t - T3 - 0.25) / 0.9)      # dinding hadapan diturunkan pada babak 3 (keratan rumah)
def house(d, v):
    z0 = -0.05; op = v < 0.985; xi = WX - WT; yb = DY - WT
    d.box(0, DY - WT / 2, z0, 2 * WX, WT, ZR - z0, MUD, top=MUDT, layer=3)                                        # dinding belakang
    for sg in (-1, 1): d.box(sg * (WX - WT / 2), 0, z0, WT, 2 * DY, ZR - z0, MUDS, top=MUDT, layer=4)             # dinding sisi
    if op:   # bahagian dalam: dua bilik KOSONG, warna dan pencahayaan sama
        d.quad((-xi, -DY, 0.03), (xi, -DY, 0.03), (xi, yb, 0.03), (-xi, yb, 0.03), FLOOR, layer=4, ds=True)
        for za, zb in ((0.03, ZS), (ZU, ZR)):
            d.quad((-xi, yb - 0.01, za), (xi, yb - 0.01, za), (xi, yb - 0.01, zb), (-xi, yb - 0.01, zb), PLAS, layer=4, ds=True)
            for sg in (-1, 1): d.quad((sg * (xi - 0.01), -DY, za), (sg * (xi - 0.01), yb, za), (sg * (xi - 0.01), yb, zb), (sg * (xi - 0.01), -DY, zb), tuple(0.9 * c for c in PLAS), layer=5, ds=True)
        d.box(0, -WT / 2, ZS, 2 * xi, 2 * DY - WT, SL, WOOD, top=FLOOR, layer=5)                                   # lantai tingkat atas
    if v > 0.02:   # dinding hadapan dengan pintu dan tingkap kayu tertutup (tiada cahaya tingkap)
        dz = -(1 - v) * ZR; d.box(0, -DY + WT / 2, z0, 2 * WX, WT, ZR * v - z0, MUD, top=MUDT, layer=7); ys = -DY - 0.03
        for x, za, zb, w in ((0.0, 0.0, 1.15, 0.72), (-1.25, 0.55, 1.12, 0.5), (1.25, 0.55, 1.12, 0.5), (-1.0, ZU + 0.5, ZU + 1.1, 0.5), (0.0, ZU + 0.5, ZU + 1.1, 0.5), (1.0, ZU + 0.5, ZU + 1.1, 0.5)):
            a, b = max(0.0, za + dz), zb + dz
            if b - a > 0.04: d.quad((x - w / 2, ys, a), (x + w / 2, ys, a), (x + w / 2, ys, b), (x - w / 2, ys, b), DARKW, layer=8, ds=True)
        if v > 0.97:
            for i in range(7): d.box(-1.8 + 0.6 * i, -DY - 0.06, ZS + 0.0, 0.1, 0.12, 0.1, DARKW, layer=8)        # hujung rasuk lantai
    d.box(0, 0, ZR, 2 * WX + 0.16, 2 * DY + 0.16, SL, MUDS, top=MUDT, layer=8)                                    # bumbung rata
    for (cx, cy, sx, sy) in ((0, DY, 2 * WX + 0.16, 0.12), (-WX, 0, 0.12, 2 * DY + 0.16), (WX, 0, 0.12, 2 * DY + 0.16), (0, -DY, 2 * WX + 0.16, 0.12)):
        d.box(cx, cy, ZR + SL, sx, sy, 0.2, MUD, top=MUDT, layer=9)                                                # tembok rendah bumbung
def varrow(d, x, za, zb, u):   # anak panah tegak di sisi rumah (satah selatan), membesar dari za ke zb
    if u <= 0.03: return
    y = -DY - 0.1; sg = 1 if zb > za else -1; zt = lerp(za, zb, u); zh = zt - sg * 0.42
    if sg * (zh - za) > 0.02: d.quad((x - 0.13, y, za), (x + 0.13, y, za), (x + 0.13, y, zh), (x - 0.13, y, zh), GOLD, layer=10, ds=True, emit=True)
    d.tri((x - 0.36, y, zh), (x + 0.36, y, zh), (x, y, zt), GOLD, layer=10, ds=True, emit=True)
def farrow(d, a, b, u, z):     # anak panah rata di atas lantai
    if u <= 0.03: return
    bx, by = lerp(a[0], b[0], u), lerp(a[1], b[1], u); L = max(1e-6, math.hypot(b[0] - a[0], b[1] - a[1])); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -uy, ux; hx, hy = bx - ux * 0.3, by - uy * 0.3
    d.quad((a[0] - nx * 0.07, a[1] - ny * 0.07, z), (a[0] + nx * 0.07, a[1] + ny * 0.07, z), (hx + nx * 0.07, hy + ny * 0.07, z), (hx - nx * 0.07, hy - ny * 0.07, z), GOLD, layer=6, ds=True, emit=True)
    d.tri((hx - nx * 0.2, hy - ny * 0.2, z), (hx + nx * 0.2, hy + ny * 0.2, z), (bx, by, z), GOLD, layer=6, ds=True, emit=True)
def dynamic(t):
    d = Scene(); glows = []
    if t < T6:
        house(d, wall_v(t))
        if T4 <= t < T5:
            w = clamp((t - T4 - 0.3) / 0.8)
            if w > 0.05:      # bintang (titik kecil sahaja)
                for x, y, z, s_ in STARS:
                    r = 0.55 * s_ * w; d.quad((x - r, y, z - r), (x + r, y, z - r), (x + r, y, z + r), (x - r, y, z + r), (250, 240, 214), layer=-1, ds=True, emit=True)
            farrow(d, (-0.5, -0.5), (LAMP[0] - 0.35, LAMP[1] - 0.3), smooth((t - t_lalu4 - 0.1) / 1.2), ZU + 0.03)   # beralih ke tepi
            k = back((t - t_bermalam + 0.1) / 0.4) if t > t_bermalam - 0.1 else 0.0
            if k > 0.03:      # pelita tanah liat kecil di satu sudut tingkat atas (objek, bukan cahaya yang mewakili sesiapa)
                fl = 1 + 0.12 * math.sin(t * 11)
                d.box(LAMP[0], LAMP[1], ZU, 0.24 * k, 0.24 * k, 0.1 * k, (170, 106, 74), top=(190, 124, 88), layer=6)
                d.pyramid(LAMP[0], LAMP[1], ZU + 0.1 * k, 0.06 * k, 0.2 * k * fl, (255, 206, 110), n=5, layer=6, emit=True)
                glows.append((LAMP[0], LAMP[1], ZU + 0.2, 0.55 * k * (1 + 0.06 * math.sin(t * 9))))
        if T5 <= t < T6:      # anak panah tukar tingkat: satu naik (kiri), satu turun (kanan)
            varrow(d, -2.7, 0.35, 2.85, smooth((t - t_berpindah + 0.1) / 0.9)); varrow(d, 2.7, 2.85, 0.35, smooth((t - t_kebawah + 0.25) / 0.9))
    return d, glows
K = [(0.0, (3.0, -46, 5.5), (0, -2, 2.6)), (T2 - 0.002, (1.8, -29, 7.0), (0, -1, 2.2)),
     (T2, (5.0, -12.0, 5.2), (0, 0, 1.7)), (T3, (1.6, -13.6, 4.2), (0, 0, 1.4)), (T3 + 1.0, (0, -13.6, 3.6), (0, 0, 1.2)), (T4 - 0.002, (0, -13.2, 3.6), (0, 0, 1.2)),
     (T4, (0.2, -13.2, 3.7), (0, 0, 1.25)), (T5 - 0.002, (0.9, -12.2, 3.8), (0.3, 0, 1.35)),
     (T5, (0, -17.4, 4.0), (0, 0, 1.3)), (T6 - 0.002, (0, -18.2, 4.1), (0, 0, 1.3)),
     (T6, (BX + 13, -33, 16), (BX, 0, 2.2)), (t_peng, (BX + 4, -36, 17.5), (BX, 0, 2.2)), (S.END, (BX - 6, -36, 19), (BX, 0, 2.2))]
def cam(t): return camera(K, t, lift=0)
NIGHTW = pmix("night", "dusk", 0.2)
def env(t):
    if t < T2: return pmix("dawn", "day", 0.3 + 0.7 * t / T2)
    if t < T4: return PAL["day"]
    if t < T5: return pmix("dusk", NIGHTW, (t - T4) / 0.9)
    if t < T6: return pmix("dawn", "day", (t - T5) / 2.0)
    return pmix("dusk", "day", (t - T6) / 2.0)
TAGY = DY - WT - 0.05
def overlay(base, d, t, proj):   # label 3D dua tingkat (pil berlabuh pada bilik): "Tingkat bawah" dan "Tingkat atas" sahaja
    if t >= T6 - 0.05: return
    al = clamp((T6 - 0.3 - t) / 0.25)
    for text, z, t0, colr, pulses in (("Tingkat bawah", 0.78, t_tingkat3 - 0.1, GRN, (t_tingkat5, t_kebawah)), ("Tingkat atas", ZU + 0.78, t_tingkat3b - 0.1, GOLDT, (t_kami + 0.4, t_bumbung - 0.3, t_berpindah + 0.4))):
        if t < t0: continue
        p = proj((-0.75, TAGY, z))
        if not p: continue
        pu = 1 + 0.14 * sum(math.exp(-((t - tp - 0.25) / 0.22) ** 2) for tp in pulses)
        paste(base, pill(((text, colr),), 34), p[0], p[1], al, max(0.05, back((t - t0) / 0.35)) * pu)
run(dict(S=S, tag=os.environ.get("TAG", "aay"), out=os.environ.get("OUT", "abuayyub.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0058, overlay=overlay,
    hook=[(0.1, [("Di rumah ", INK), ("siapakah", GOLDT)], 330), (t_dirumah, [("Baginda ", INK), ("tinggal?", GOLDT)], 452)],
    labels=[("Madinah", None, (7.0, 6.0, 1.6), t_madinah - 0.15, T2 - 0.3, GRN),
            ("Rumah Abu Ayyub", "al-Ansari", (0, 0, ZR + 0.3), T2 + 0.25, T3 + 0.1, GOLDT),
            ("Bermalam di satu sudut", None, (LAMP[0], LAMP[1], ZU + 0.3), t_satu - 0.3, T5 - 0.3, GOLDT),
            ("Madinah", "hari ini", (BX, 0, 5.4), T6 + 0.5, t_follow - 0.3, GRN)],
    caps=[(T3 + 0.3, T4 - 0.2, [("Rumah ", INK), ("dua tingkat", GOLDT)]),
          (T4 + 0.2, t_abu4 - 0.2, [("Pada ", INK), ("suatu malam", GOLDT)]), (t_abu4 - 0.05, t_lalu4 - 0.2, [("Abu Ayyub ", INK), ("tersedar", GOLDT)]),
          (t_lalu4 - 0.05, T5 - 0.2, [("Beralih ", INK), ("ke tepi", GOLDT)]),
          (T5 + 0.2, t_jawab - 0.2, [("Tingkat bawah ", GRN), ("lebih mudah", INK)]), (t_jawab - 0.05, t_lalu5 - 0.2, [("Jawab ", INK), ("Abu Ayyub", GOLDT)]),
          (t_lalu5 - 0.05, t_hadis - 0.2, [("Bertukar ", INK), ("tingkat", GOLDT)]), (t_hadis - 0.1, T6 - 0.2, [("HR Muslim", INK)]),
          (t_mengenang - 0.1, t_peng - 0.3, [("Mengenang ", INK), ("kisah ini", GRN)]), (t_peng + 0.2, t_follow - 0.2, [("Adab lahir ", INK), ("daripada kasih", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Adab lahir daripada kasih",
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_tersedar, 0.3], [t_berpindah, 0.3]], "ticks": [t_tingkat3, t_tingkat3b, t_satu, t_kebawah, t_hadis],
            "riser_end": t_tersedar, "shimmer": T6 + 0.1, "pop": [t_follow, t_untuk]}))
