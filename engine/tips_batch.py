# Enjin batch untuk video TIPS / PANTANG LARANG / ZIARAH / ADAB. Spesifikasi dalam batch/specs.py (satu entri setiap video).
# Guna: SLUG=<slug> FAKE=1 PREVIEW=1,6,12 python3 tips_batch.py   |   SLUG=<slug> WORDS=words/<slug>.json OUT=x.mp4 python3 tips_batch.py
# PRESET: uhud (rabung Jabal Uhud, kawasan makam syuhada di selatan), haram (Kaabah), madinah (Masjid Nabawi), quba, qiblatain, birali (masjid putih; birali = miqat Zulhulaifah), hira (Jabal Nur), masa (laluan sa'i: Safa di selatan, Marwah di utara, Kaabah di barat).
from ezlib import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch")); from specs import V
SP = V[os.environ["SLUG"]]; PRESET = SP["preset"]; TANIM = PRESET == "tanim"; PRESET = "birali" if TANIM else PRESET   # tanim: masjid putih yang sama, label Masjid Aisyah
MIZAB = SP["slug"] == "ziarah-mizab-kaabah"   # pancur kecil berwarna emas di tepi bumbung pada sisi UTARA Kaabah (y positif, sisi Hijr Ismail; BUKAN sisi pintu di timur)
RAHMAH = SP["slug"] == "ziarah-jabal-rahmah"   # PRESET hira tanpa gua: bukit rendah di Arafah dengan sebatang tiang putih di puncak; tiada cahaya, tiada manusia
PEMANAH = SP["slug"] == "ziarah-bukit-pemanah-uhud"   # PRESET uhud: label kedua pada bukit kecil di selatan makam syuhada (Jabal Rumat); label Jabal Uhud kekal
KUBAH = SP["slug"] == "ziarah-kubah-hijau"   # kubah hijau lebih besar dan berlabel; makam TIDAK digambarkan atau dilabel
JAM = SP["slug"] == "ziarah-menara-jam-makkah"   # menara jam ringkas di selatan dataran; label "Menara jam"
MAQAM = SP["slug"] == "ziarah-maqam-ibrahim"   # bekas kecil emas di sisi TIMUR Kaabah (x positif, sisi pintu), di dalam jejari tawaf minimum 2.0; tiada tapak kaki atau susuk
TAJUK, SC, ROWS, LESSON = SP["kad"], SP["sc"], SP["rows"], SP["lesson"]
HOOK = [(SP["hook"][0], GOLDT), (SP["hook"][1], INK)]
SEED = sum(ord(c) for c in SP["slug"]); random.seed(SEED); VAR = SEED % 4
S = Script(SC, os.environ.get("WORDS", "words/%s.json" % SP["slug"])); TS = S.TS; T2 = TS[1]; TL = TS[-1]; t_simpan = S.st(S.SC_FIRST[-1])
MOSQ = PRESET in ("madinah", "quba", "qiblatain", "birali")
def hgt_h(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x); n = 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17)
    return n * (0.25 if r < 13 else 1.0) + math.exp(-((r - 22) / 6.0) ** 2) * (7 + 2.5 * math.sin(a * 5 + 1 + VAR) + 1.5 * math.sin(a * 11)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
def hgt_m(x, y):
    r = math.hypot(x, y); return 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * (0.2 if r < 16 else 1.0) + 9 * math.exp(-(((x + 6) / 16.0) ** 2 + ((y - 40) / 7.0) ** 2)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
def hgt_g(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x)
    return 0.25 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + (6.5 if RAHMAH else 15) * math.exp(-(r / (7.5 if RAHMAH else 9.5)) ** 2) * (1 + 0.10 * math.sin(a * 5) + 0.06 * math.sin(a * 9 + 1)) + 4 * math.exp(-(((x - 26) / 9.0) ** 2 + ((y + 18) / 12.0) ** 2)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
def hgt_s(x, y):
    r = math.hypot(x, y); a = math.atan2(y, x); n = 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17)
    return n * (0.0 if r < 17 else 1.0) + math.exp(-((r - 36) / 7.0) ** 2) * (8 + 2.5 * math.sin(a * 5 + 1) + 1.5 * math.sin(a * 11)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
# PRESET masa: laluan sa'i lurus pada paksi y. Safa di y = -SY (selatan), Marwah di y = +SY (utara), Kaabah di barat (x negatif).
SY, KX, KY, G0, G1 = 7.6, -5.4, -2.0, -5.0, -2.8   # G0..G1 = kawasan lampu hijau (lebih dekat dengan Safa)
def hgt_u(x, y):   # PRESET uhud: rabung panjang Jabal Uhud (timur-barat), dataran makam syuhada di kakinya (selatan, y negatif)
    r = math.hypot(x, y); a = math.atan2(y, x)
    return 0.25 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * (0.2 if abs(x) < 6 and -19 < y < -9 else 1.0) + 11 * math.exp(-((x / 26.0) ** 2 + ((y - 6) / 9.0) ** 2)) * (1 + 0.12 * math.sin(x * 0.45) + 0.08 * math.sin(x * 1.1 + 1)) + (1.2 * math.exp(-(((x + 7.0) / 4.6) ** 2 + ((y + 25) / 3.4) ** 2)) if PEMANAH else 3 * math.exp(-(((x + 10) / 4.0) ** 2 + ((y + 24) / 3.0) ** 2))) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
UH = (0.0, -14.0)   # kawasan makam syuhada Uhud (pagar dan batu nisan rendah sahaja, tiada manusia)
hgt = hgt_s if PRESET == "masa" else hgt_h if PRESET == "haram" else hgt_g if PRESET == "hira" else hgt_u if PRESET == "uhud" else hgt_m
GUA = (2.2, -2.6, hgt_g(2.2, -2.6) + 0.5)
def col(x, y, z):
    base = np.array([224, 190, 142.0]); k = min(1.0, max(0.0, (z - 1.0) / (9.0 if PRESET in ("hira", "uhud") else 5.0))); return base * (1 - k) + np.array([146, 106, 88.0]) * k
def mosque(sc, wx, wy, nmin, dome):
    sc.quad((-wx - 1.6, -wy - 1.8, 0.04), (wx + 1.6, -wy - 1.8, 0.04), (wx + 1.6, wy + 1.8, 0.04), (-wx - 1.6, wy + 1.8, 0.04), (236, 226, 204), layer=1, ds=True)
    sc.box(0, 0, 0, 2 * wx, 2 * wy, 1.3, (244, 240, 230), top=(250, 248, 242))
    for dx, dy, rr, hh in dome:
        if PRESET == "madinah": sc.pyramid(dx, dy, 1.3, rr * (1.25 if KUBAH else 1.0), hh * (1.35 if KUBAH else 1.0), (40, 132, 84), n=10, layer=3)   # lapisan atas: tanpa ini kubah hijau tertutup oleh bumbung (susunan kedalaman)
        else: sc.pyramid(dx, dy, 1.3, rr, hh, (236, 232, 222), n=8)
    P = [(-wx - 0.2, -wy - 0.2), (wx + 0.2, -wy - 0.2), (-wx - 0.2, wy + 0.2), (wx + 0.2, wy + 0.2)][:nmin]
    for mx, my_ in P: sc.box(mx, my_, 0, 0.4, 0.4, 3.4, (244, 240, 230)); sc.pyramid(mx, my_, 3.4, 0.34, 0.6, (212, 170, 70), n=6)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=66, ext=84.0)
    if PRESET == "haram":
        if JAM:   # menara jam (ilustrasi ringkas) di selatan Masjidil Haram; tiada angka pada muka jam
            tx, ty = 0.0, -4.3; sc.box(tx, ty, 0, 2.2, 1.8, 1.8, (196, 170, 132), top=(214, 190, 150)); sc.box(tx, ty, 1.8, 1.7, 1.7, 1.4, (206, 182, 144)); sc.box(tx, ty, 3.2, 2.0, 2.0, 1.5, (60, 70, 62), top=(40, 110, 80))
            for dx, dy, sx, sy in ((0, 1.02, 1.3, 0.05), (0, -1.02, 1.3, 0.05), (1.02, 0, 0.05, 1.3), (-1.02, 0, 0.05, 1.3)): sc.box(tx + dx, ty + dy, 3.35, sx, sy, 1.2, (250, 244, 222), emit=True)
            sc.pyramid(tx, ty, 4.7, 0.7, 1.3, (212, 170, 70)); sc.box(tx, ty, 6.0, 0.1, 0.1, 0.5, (212, 170, 70), emit=True)
        city(sc, hgt, 0, 0, 10.5, 200, hole=3.6); sc.quad((-3.2, -3.2, 0.04), (3.2, -3.2, 0.04), (3.2, 3.2, 0.04), (-3.2, 3.2, 0.04), (236, 226, 204), layer=1, ds=True)
        sc.box(0, 0, 0, 1.5, 1.5, 1.8, (26, 24, 26), top=(40, 38, 40)); sc.box(0, 0, 1.25, 1.54, 1.54, 0.16, (212, 170, 70))
        # Hijr Ismail: tembok rendah melengkung di sisi UTARA Kaabah (y positif). Jejari luar 1.75 < jejari tawaf minimum 2.0, jadi jemaah sentiasa di LUAR Hijr.
        for i in range(13):
            a_ = math.pi * i / 12.0; sc.box(1.0 * math.cos(a_), 0.75 + 1.0 * math.sin(a_), 0, 0.3, 0.14, 0.34, (250, 248, 242), rot=a_ + math.pi / 2)
        if MIZAB: sc.box(0, 0.97, 1.64, 0.16, 0.46, 0.1, (212, 170, 70), top=(240, 206, 112)); sc.box(0, 1.18, 1.62, 0.2, 0.05, 0.14, (190, 150, 56))
        if MAQAM: sc.box(1.42, 0.25, 0, 0.2, 0.2, 0.42, (212, 170, 70), top=(236, 200, 110)); sc.pyramid(1.42, 0.25, 0.42, 0.15, 0.2, (190, 150, 56), n=6)
    elif PRESET == "masa":
        city(sc, hgt, -2, 0, 19, 230, hole=12.5); sc.quad((-12, -11, 0.03), (5, -11, 0.03), (5, 11, 0.03), (-12, 11, 0.03), (236, 226, 204), layer=1, ds=True)
        sc.box(KX, KY, 0, 1.5, 1.5, 1.8, (26, 24, 26), top=(40, 38, 40)); sc.box(KX, KY, 1.25, 1.54, 1.54, 0.16, (212, 170, 70))
        sc.quad((-1.7, -SY - 1.6, 0.05), (1.7, -SY - 1.6, 0.05), (1.7, SY + 1.6, 0.05), (-1.7, SY + 1.6, 0.05), (250, 248, 242), layer=1, ds=True)
        sc.quad((-0.3, -SY + 1.2, 0.06), (0.3, -SY + 1.2, 0.06), (0.3, SY - 1.2, 0.06), (-0.3, SY - 1.2, 0.06), (196, 214, 226), layer=1, ds=True)
        for sx_ in (-1.7, 1.7): sc.box(sx_, 0, 0, 0.14, 2 * SY + 3.2, 0.5, (228, 220, 200))
        for sx_ in (-0.36, 0.36): sc.box(sx_, 0, 0, 0.05, 2 * SY - 2.4, 0.16, (170, 190, 204))
        for ey, rr, hh in ((-SY - 0.5, 1.9, 1.1), (SY + 0.5, 1.6, 0.8)):
            sc.pyramid(0, ey, 0.05, rr, hh, (150, 112, 90), n=7); sc.pyramid(0.5, ey + 0.3, 0.05, rr * 0.6, hh * 0.8, (166, 126, 100), n=5, rot=0.6)
        for gy_ in (G0, G1):
            sc.quad((-1.62, gy_ - 0.09, 0.07), (1.62, gy_ - 0.09, 0.07), (1.62, gy_ + 0.09, 0.07), (-1.62, gy_ + 0.09, 0.07), (60, 220, 120), layer=1, emit=True)
            for sx_ in (-1.7, 1.7): sc.box(sx_, gy_, 0.5, 0.2, 0.2, 1.1, (60, 220, 120), emit=True)
    elif PRESET == "uhud":
        ux, uy = UH
        for (x0, y0, x1, y1) in ((ux - 4, uy - 3, ux + 4, uy - 3), (ux - 4, uy + 3, ux + 4, uy + 3), (ux - 4, uy - 3, ux - 4, uy + 3), (ux + 4, uy - 3, ux + 4, uy + 3)):
            sc.box((x0 + x1) / 2, (y0 + y1) / 2, 0, max(0.16, abs(x1 - x0)), max(0.16, abs(y1 - y0)), 0.7, (232, 222, 200))
        for i in range(7):
            for j in range(4): sc.box(ux - 3 + i, uy - 1.8 + j * 1.2, 0, 0.35, 0.7, 0.12, (186, 160, 128))
        if PEMANAH:   # bukit batu kecil (Jabal Rumat) di selatan makam syuhada; ilustrasi, bukan skala
            sc.pyramid(-7.0, -25, 0.6, 3.6, 3.2, (150, 112, 90), n=7); sc.pyramid(-5.1, -24.2, 0.6, 2.4, 2.3, (166, 126, 100), n=5, rot=0.6); sc.pyramid(-9.1, -25.6, 0.5, 2.2, 1.8, (158, 118, 94), n=6, rot=0.3)
        for _ in range(26):
            a = random.uniform(0, 6.283); r = random.uniform(8, 16); px_, py_ = r * math.cos(a) - 4, r * math.sin(a) * 0.5 - 24
            if PEMANAH and abs(px_ + 7.0) < 5.5 and abs(py_ + 25) < 3.5: continue
            palm(sc, hgt, px_, py_)
    elif PRESET == "hira":
        gx, gy, gz = GUA
        if RAHMAH: sc.box(0, 0, hgt_g(0, 0) - 0.1, 0.55, 0.55, 2.2, (250, 248, 242), top=(255, 253, 248), emit=True)   # tiang putih penanda di puncak
        else: sc.box(gx, gy, gz - 0.9, 1.1, 0.9, 0.9, (58, 42, 40), top=(96, 72, 62))
    else:
        if PRESET == "madinah": city(sc, hgt, 0, 0, 12, 170, hole=4.6); mosque(sc, 2.5, 1.8, 4, [(-1.2, 0.4, 0.95, 0.9)])
        elif PRESET == "quba": city(sc, hgt, 0, 0, 11, 90, hole=5.4); mosque(sc, 2.6, 1.9, 4, [(-1.2, -0.7, 0.7, 0.6), (0, -0.7, 0.7, 0.6), (1.2, -0.7, 0.7, 0.6), (-1.2, 0.7, 0.7, 0.6), (0, 0.7, 0.7, 0.6), (1.2, 0.7, 0.7, 0.6)])
        else: city(sc, hgt, 0, 0, 11, 110, hole=5.0); mosque(sc, 2.2, 1.7, 2, [(-0.9, 0, 0.85, 0.75), (0.9, 0, 0.85, 0.75)])
        for _ in range(70 if PRESET == "madinah" else 110):
            a = random.uniform(0, 6.283); r = random.uniform(13 if PRESET == "madinah" else 6.5, 22); palm(sc, hgt, r * math.cos(a), r * math.sin(a))
    return sc
TAWAF = [(random.uniform(2.0, 5.0), random.uniform(0, 6.283), random.uniform(0.8, 1.2)) for _ in range(140)]
GA, GB, GK = (G0 + SY) / (2 * SY), (G1 + SY) / (2 * SY), 2.2
def swarp(s_):   # sebahagian jemaah (lelaki) bergerak lebih laju di antara dua lampu hijau
    b = (GB - GA) / GK; x = s_ * (GA + b + 1 - GB)
    return x if x < GA else GA + (x - GA) * GK if x < GA + b else GB + (x - GA - b)
SAI = [(random.uniform(0, 2), random.uniform(0.060, 0.085), random.uniform(0.55, 1.4), i % 2 == 0, False) for i in range(110)] + [(random.uniform(0, 2), random.uniform(0.045, 0.06), 0, False, True) for _ in range(9)]
def dynamic(t):
    d = Scene(); glows = []
    if PRESET == "haram":
        for r, ph, sp in TAWAF:
            ang = ph + t * 0.45 * sp; d.box(r * math.cos(ang), r * math.sin(ang), 0.05, 0.2, 0.2, 0.3, (248, 246, 240), rot=ang)
        glows.append((0, 0, 1.6, 2.4 + 0.3 * math.sin(t * 3)))
    elif PRESET == "masa":
        for r, ph, sp in TAWAF[:60]:
            ang = ph + t * 0.45 * sp; r = 1.5 + (r - 2.0) * 0.5; d.box(KX + r * math.cos(ang), KY + r * math.sin(ang), 0.05, 0.2, 0.2, 0.3, (248, 246, 240), rot=ang)
        for ph, v, xo, run_, wc in SAI:
            u = (ph + t * v) % 2.0; s_ = u if u < 1 else 2 - u; nd = 1 if u < 1 else -1; pos = swarp(s_) if run_ else s_
            y = -SY + 2 * SY * pos; ing = G0 < y < G1; x = (xo if not wc else 0.0) * nd * min(1.0, s_ / 0.05, (1 - s_) / 0.05) + (0.12 * nd if wc else 0)
            z = 0.06 + (0.09 * abs(math.sin(t * 11 + ph * 9)) if run_ and ing else 0)
            if wc: d.box(x, y, z, 0.3, 0.3, 0.14, (52, 84, 120)); d.box(x, y, z + 0.14, 0.18, 0.18, 0.22, (248, 246, 240))
            else: d.box(x, y, z, 0.2, 0.2, 0.3, (248, 246, 240))
    elif PRESET == "hira" and not RAHMAH: glows.append((GUA[0], GUA[1], GUA[2], 3.0 + 0.5 * math.sin(t * 2.4)))
    return d, glows
RR = [[30, 13, 18, 11, 22, 26], [26, 15, 11, 19, 13, 24], [32, 12, 20, 14, 24, 16], [24, 16, 12, 21, 11, 27]][VAR]; HH = [[14, 7, 13, 6, 18, 20], [16, 6, 9, 14, 7, 19], [12, 8, 15, 6, 20, 9], [18, 9, 6, 15, 7, 21]][VAR]
def cam(t):
    k = sum(1 for x in TS if t >= x); u = smooth((t - TS[k - 1]) / 1.2) if k > 1 else 1.0
    R, Hh, Rp, Hp = RR[(k - 1) % 6], HH[(k - 1) % 6], RR[(k - 2) % 6], HH[(k - 2) % 6]
    R = lerp(Rp, R, u) if k > 1 else R; Hh = lerp(Hp, Hh, u) if k > 1 else Hh; a = -1.4 + 1.57 * VAR + (0.10 if VAR % 2 == 0 else -0.10) * t + 0.5 * (k - 1 + u - 1)
    if MOSQ: R, Hh = R * 1.5, Hh * 1.3
    if JAM:   # kamera di sisi TIMUR memandang ke barat dari jauh, supaya menara jam (di selatan, kiri gambar) kelihatan di sisi Kaabah
        w_ = smooth(t / 1.5) * (1 - smooth((t - TS[-1] + 0.5) / 1.2)); am = -0.12 + 0.004 * t; da = (am - a + math.pi) % (2 * math.pi) - math.pi; a = a + w_ * da; R = lerp(R, 21.0, w_); Hh = lerp(Hh, Hh * 1.5, w_)
    if MAQAM:   # blok 3 (batu itu terletak berhampiran Kaabah): kamera di sisi TIMUR supaya bekas Maqam kelihatan penuh di hadapan Kaabah dan titik label jatuh padanya
        w_ = smooth((t - TS[2]) / 1.2) * (1 - smooth((t - TS[3]) / 1.2)); am = 0.18 + 0.05 * (t - TS[2]); da = (am - a + math.pi) % (2 * math.pi) - math.pi; a = a + w_ * da; R = lerp(R, 9.5, w_); Hh = lerp(Hh, 6.0, w_)
    if MIZAB:   # blok 2 hingga 4 (tiga fakta): kamera di sisi BARAT LAUT supaya pancur dan Hijr Ismail kelihatan bersama
        w_ = smooth((t - TS[1]) / 1.2) * (1 - smooth((t - TS[4]) / 1.2)); am = 2.05 + 0.035 * (t - TS[1]); da = (am - a + math.pi) % (2 * math.pi) - math.pi; a = a + w_ * da; R = lerp(R, 8.6, w_); Hh = lerp(Hh, 5.6, w_)
    if PRESET == "masa":
        zs = [0.0, 0.1, 0.4, 0.2, 0.05, 0.0]; z = lerp(zs[(k - 2) % 6], zs[(k - 1) % 6], u) if k > 1 else 0.0; sw = 2.0 * math.sin(t * 0.16 + VAR)
        return (lerp(4.5, 4.0, z) + sw, lerp(-30.0, -20.0, z), lerp(19.0, 11.5, z)), (lerp(-1.8, -0.6, z), lerp(3.0, 0.5, z), 0.0)
    if PRESET == "uhud": sw = 0.32 * math.sin(a * 0.6); return (60 * math.sin(sw), -10 - 58 * math.cos(sw), 15 + 0.5 * Hh), (0, -2, 4.5)
    if RAHMAH: return ((R * 0.8 + 24) * math.cos(a), (R * 0.8 + 24) * math.sin(a), Hh * 0.5 + 9), (0, 0, 9.5)
    if PRESET == "hira": return ((R * 1.9 + 14) * math.cos(a), (R * 1.9 + 14) * math.sin(a), Hh * 1.2 + 12), (0, 0, 9.0)
    return (R * math.cos(a), R * math.sin(a), Hh), (0, 0, 0.8)
PA, PB, PC = [("dawn", "day", "dusk"), ("day", "dusk", "night"), ("dusk", "day", "dawn"), ("night", "dawn", "day")][VAR]
def env(t): return pmix(PA, PB, (t - T2) / 1.5) if t < TL else pmix(PB, PC, (t - TL) / 1.5)
NAVYG, CR = (15, 61, 46), (247, 243, 232)
def overlay(base, d, t, proj):
    if t < T2 + 0.1 or t > t_simpan - 0.2: return
    a = clamp((t - T2 - 0.1) / 0.25) * clamp((t_simpan - 0.2 - t) / 0.3); hh = 104 + 82 * len(ROWS) + 22
    im = Image.new("RGBA", (960, hh), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); dd.rounded_rectangle([0, 0, 959, hh - 1], 34, fill=NAVYG + (236,), outline=(201, 162, 75, 255), width=3)
    f = font("serif", 40); tw = f.getlength(TAJUK); dd.text((40, 26), TAJUK, font=font("serif", int(40 * min(1.0, 880.0 / tw))), fill=(246, 226, 170))
    for k, txt in enumerate(ROWS):
        y = 104 + 82 * k; t0 = ((TS[k + 1] + (TS[k + 2] if k + 2 < len(TS) else t_simpan)) / 2 if SP.get("pilot") else TS[k + 1] + 0.2);   # pilot: kad muncul di tengah babak, supaya jawapan tidak terdedah awal
        t1 = TS[k + 2] - 0.1 if k + 2 < len(TS) else 1e9; p = ease((t - t0) / 0.3)
        if p <= 0: dd.rounded_rectangle([40, y + 8, 920, y + 66], 14, fill=(22, 74, 56, 240)); continue
        on = t >= t1; dd.rounded_rectangle([40, y + 4, 920, y + 70], 16, fill=(34, 96, 72, 244)); dd.ellipse([54, y + 10, 108, y + 64], fill=((70, 200, 140) if on else (201, 162, 75)) + (255,))
        if on: dd.line([68, y + 38, 78, y + 50, 96, y + 26], fill=NAVYG + (255,), width=6, joint="curve")
        else: dd.text((81, y + 37), str(k + 1), font=font("bold", 32), fill=NAVYG, anchor="mm")
        fs = 36
        while font("bold", fs).getlength(txt) > 780 and fs > 24: fs -= 2
        dd.text((128, y + 37), txt, font=font("bold", fs), fill=(252, 248, 238, int(255 * p)), anchor="lm")
    paste(base, im, W / 2, 300 + hh / 2, a)
    if PRESET == "masa":
        y0 = 300 + hh + 70; SAI_LBL = SP["slug"] == "tips-sai-pertama"   # "Lampu hijau" dan "Laluan kerusi roda" hanya untuk video sa'i
        for txt, anc, t0, t1 in (("Safa", (0, -SY - 0.5, 1.2), T2 + 0.3, t_simpan - 0.5), ("Marwah", (0, SY + 0.5, 0.9), T2 + 0.3, t_simpan - 0.5), ("Lampu hijau", (1.7, (G0 + G1) / 2, 1.0), TS[2] + 0.3, TS[3] - 0.2), ("Laluan kerusi roda", (0, -1.0, 0.2), TS[3] + 0.3, TS[4] - 0.2)):
            pp = proj(anc)
            if txt not in ("Safa", "Marwah") and not SAI_LBL: continue
            if pp and pp[1] > y0 + 20: label(base, d, proj, txt, None, anc, t, t0, t1, (30, 120, 70) if "hijau" in txt else GOLDT, ymin=y0, dy=120)
LBL = {"haram": ("Kaabah", (0, 0, 2.4)), "madinah": ("Masjid Nabawi", (0, 0, 2.4)), "quba": ("Masjid Quba", (0, 0, 2.4)), "qiblatain": ("Masjid Qiblatain", (0, 0, 2.4)), "birali": ("Masjid Aisyah (Tan'im)" if TANIM else "Bir Ali (Zulhulaifah)", (0, 0, 2.4)), "masa": ("Laluan sa'i (Mas'a)", (0, 0, 0.6)), "hira": ("Gua Hira", (GUA[0], GUA[1], GUA[2] + 0.8)), "uhud": ("Jabal Uhud", (0, 4, 15.5))}[PRESET]
if SP.get("label"): LBL = (SP["label"], LBL[1])
if RAHMAH: LBL = ("Jabal Rahmah", (0, 0, hgt_g(0, 0) + 2.3))   # label tempat khusus (contoh Masjid Jumu'ah guna PRESET quba)
run(dict(S=S, pilot=SP.get("pilot", False), tag="tb", out=os.environ.get("OUT", "tips.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, overlay=overlay, fogd=0.006,
    hook=[(-0.6 if SP.get("pilot") else 0.1, HOOK, 330)], labels=[(LBL[0], None, LBL[1], 0.8, T2 - 0.2, GOLDT)] + ([("Bukit Pemanah (Jabal Rumat)", None, (-7.0, -25, 4.3), 0.8, TS[3] + 0.1, GOLDT), ("Makam syuhada Uhud", None, (UH[0] + 3.6, UH[1], 1.0), TS[3] + 0.3, t_simpan - 0.5, GOLDT)] if PEMANAH else []) + ([("Hijr Ismail", None, (0, 1.9, 0.5), 0.8, T2 - 0.2, GOLDT)] if SP["slug"] == "ziarah-hijr-ismail" else []) + ([("Maqam Ibrahim", None, (1.42, 0.25, 0.7), TS[2] + 1.3, TS[3] - 0.2, GOLDT)] if MAQAM else []) + ([("Mizab", None, (0, 1.05, 1.8), TS[1] + 1.3, TS[2] + 1.2, GOLDT), ("Hijr Ismail", None, (0, 1.75, 0.4), TS[2] + 1.6, TS[3] - 0.2, GOLDT)] if MIZAB else []), caps=[],
    cta=(t_simpan, t_simpan + 0.8, t_simpan + 1.6), lesson=LESSON,
    events={"whoosh": list(TS[1:]), "boom": [[0.05, 0.6]], "ticks": [x + 0.2 for x in TS[1:-1]], "riser_end": T2, "shimmer": TL, "pop": [t_simpan, t_simpan + 0.8]}))
