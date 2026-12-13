# Sirah: Mus'ab bin Umair (HR Bukhari). Tanpa manusia dalam apa-apa bentuk: Rasulullah, Mus'ab, Ibnu Ummi Maktum dan sahabat TIDAK digambarkan
# (bukan susuk, bayang, jasad atau cahaya berbentuk manusia). Perjalanan hanya garisan bertitik emas pada peta; mengajar al-Quran hanya gelang cahaya bulat
# dari bumbung sebuah rumah dan ikon mushaf; Perang Uhud hanya bendera kecil; kain dan rumput izkhir hanya dua ikon objek yang berasingan
# (kain kecil rata di atas tanah, TIADA apa-apa di bawahnya; seikat rumput di sebelahnya). Arah: +y utara, +x timur. Madinah di utara Makkah; Jabal Uhud di utara Madinah.
from ezlib import *
random.seed(211)
SC = [["Sebelum Rasulullah berhijrah,", "siapa yang lebih dahulu", "sampai ke Madinah?"],
      ["Antaranya Mus'ab bin Umair,", "yang diutus Baginda", "untuk berdakwah di sana."],
      ["Kata al-Bara':", "yang pertama datang kepada kami", "ialah Mus'ab bin Umair", "dan Ibnu Ummi Maktum,", "dan mereka mengajar al-Quran", "kepada orang ramai."],
      ["Mus'ab gugur dalam Perang Uhud.", "Beliau hanya meninggalkan", "sehelai kain.", "Jika ditutup kepalanya,", "kakinya terbuka."],
      ["Lalu Baginda menyuruh", "kepalanya ditutup,", "dan kakinya ditutup", "dengan rumput izkhir.", "Hadis riwayat Bukhari."],
      ["Hari ini, jemaah boleh menziarahi", "kawasan syuhada Uhud di Madinah.", "Pengajarannya: yang kekal bukan", "harta yang ditinggalkan,", "tetapi ilmu yang diajarkan.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-musab-bin-umair.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_siapa = S.t("siapa"); t_madinah = S.t("Madinah")
t_musab = S.t("Mus'ab", 1); t_diutus = S.t("diutus", 1); t_sana = S.t("sana", 1)
t_pertama = S.t("pertama", 2); t_ialah = S.t("ialah", 2); t_ibnu = S.t("Ibnu", 2); t_mereka = S.t("mereka", 2); t_ajar = S.t("mengajar", 2); t_quran = S.t("al-Quran", 2)
t_gugur = S.t("gugur", 3); t_beliau = S.t("Beliau", 3); t_sehelai = S.t("sehelai", 3); t_jika = S.t("Jika", 3)
t_lalu = S.t("Lalu", 4); t_kepala = S.t("kepalanya", 4); t_kaki = S.t("kakinya", 4); t_rumput = S.t("rumput", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_kawasan = S.t("kawasan", 5); t_peng = S.t("Pengajarannya", 5); t_tetapi = S.t("tetapi", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
MKK, MD = (-8.0, -44.0), (0.0, -6.0)   # Makkah (selatan), Madinah (utara); rumah mengajar di tengah oasis Madinah
UY = 44.0                              # rabung Jabal Uhud, di utara Madinah
CL, GR, UH = (6.0, 15.0), (7.55, 15.1), (-4.0, 21.0)   # kain, seikat rumput izkhir, kawasan syuhada Uhud (hari ini)
C0 = (0.0, -18.0)
def uh(x, y): return math.exp(-((y - UY) / 9.0) ** 2) * (15 + 5 * math.sin(x * 0.16 + 1) + 3 * math.sin(x * 0.47)) / (1 + (abs(x) / 48.0) ** 4)
def hgt(x, y):
    r = math.hypot(x - C0[0], y - C0[1])
    flat = min(1.0, math.hypot(x - MKK[0], y - MKK[1]) / 10.0) * min(1.0, math.hypot(x - MD[0], y - MD[1]) / 14.0) * (0.15 if (-18 < x < 18 and 8 < y < 30) else 1.0)
    z = (0.3 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) + 0.15 * math.sin(x * 0.53 + y * 0.41)) * flat + uh(x, y)
    z += 6 * math.exp(-(((x + 30) / 9.0) ** 2 + ((y + 50) / 11.0) ** 2)) + 5 * math.exp(-(((x - 16) / 8.0) ** 2 + ((y + 54) / 8.0) ** 2))            # bukit sekitar Makkah
    z += 5 * math.exp(-(((x + 28) / 9.0) ** 2 + ((y + 24) / 7.0) ** 2)) + 4.5 * math.exp(-(((x - 20) / 9.0) ** 2 + ((y + 28) / 6.0) ** 2)) + 3 * math.exp(-(((x - 36) / 8.0) ** 2 + ((y + 4) / 10.0) ** 2))
    return z + max(0.0, (r - 84) / 10.0) ** 1.6 * 6
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 7.0)); m = min(1.0, uh(x, y) / 5.0)
    c = np.array([224, 192, 146.0]) * (1 - k) + np.array([146, 108, 88.0]) * k; return c * (1 - m) + np.array([156, 96, 78.0]) * m
ROUTE = [MKK, (-13.0, -34.0), (-9.0, -24.0), (-3.0, -16.0), (MD[0], MD[1] - 4.5)]; NR = 30; RD = [polyline(ROUTE, i / (NR - 1.0)) for i in range(NR)]
GOLD, PAGE = (255, 214, 120), (250, 244, 226)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=76, ext=96.0, cx=C0[0], cy=C0[1])
    city(sc, hgt, MKK[0], MKK[1], 7.0, 80); city(sc, hgt, MD[0], MD[1], 8.5, 70, hole=3.6)
    for _ in range(110):
        a = random.uniform(0, 6.283); r = random.uniform(4.5, 15); palm(sc, hgt, MD[0] + r * math.cos(a), MD[1] + r * math.sin(a) * 0.8)
    for _ in range(40):
        x, y = random.uniform(-34, 34), random.uniform(6, 32)
        if abs(x) < 16 and 9 < y < 29: continue
        z = hgt(x, y); s_ = random.uniform(0.3, 0.9); tone = random.uniform(0.8, 1.1); sc.box(x, y, z - 0.05, s_, s_, s_ * 0.6, (150 * tone, 118 * tone, 92 * tone), rot=random.uniform(0, 3))
    for rx, ry, rs in ((2.6, 17.8, 0.5), (11.5, 19.5, 0.6), (4.2, 19.6, 0.35), (10.4, 16.2, 0.3), (2.9, 14.2, 0.3), (3.6, 21.5, 0.45)):
        sc.box(rx, ry, hgt(rx, ry) - 0.05, rs, rs, rs * 0.6, (150, 118, 92), rot=rx)
    # kawasan syuhada Uhud hari ini (muncul pada babak 6 sahaja): pagar putih rendah dan batu penanda rendah, gaya PRESET uhud dalam tips_batch.py; tiada manusia
    ux, uy = UH; z = hgt(ux, uy)
    for (x0, y0, x1, y1) in ((ux - 4, uy - 3, ux + 4, uy - 3), (ux - 4, uy + 3, ux + 4, uy + 3), (ux - 4, uy - 3, ux - 4, uy + 3), (ux + 4, uy - 3, ux + 4, uy + 3)):
        sc.box((x0 + x1) / 2, (y0 + y1) / 2, z, max(0.16, abs(x1 - x0)), max(0.16, abs(y1 - y0)), 0.7, (232, 222, 200), top=(248, 242, 228), t=T6)
    sc.quad((ux - 4, uy - 3, z + 0.04), (ux + 4, uy - 3, z + 0.04), (ux + 4, uy + 3, z + 0.04), (ux - 4, uy + 3, z + 0.04), (212, 198, 168), layer=1, ds=True, t=T6)
    for i in range(7):
        for j in range(4): sc.box(ux - 3 + i, uy - 1.8 + j * 1.2, z, 0.35, 0.7, 0.12, (186, 160, 128), t=T6)
    for px, py in ((-10.5, 17.5), (-11.5, 23.0), (4.5, 26.5), (-9.0, 26.0), (3.5, 17.0)): palm(sc, hgt, px, py, t=T6)
    return sc
def ring(d, c, r, w, col_):
    n = 36
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.8) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], col_, emit=True, ds=True)
def flag(d, x, y, t, ph, s, c):
    if s <= 0.03: return
    s *= 2.2
    z = hgt(x, y); d.box(x, y, z, 0.12, 0.12, 1.2 * s, (60, 46, 40)); fl = 0.1 * math.sin(t * 6 + ph)
    d.tri((x, y, z + 1.2 * s), (x, y, z + 0.78 * s), (x + 0.52 * s, y + fl, z + 0.99 * s), c, ds=True)
FG = [(-7.5 + 1.25 * c_ + random.uniform(-0.15, 0.15), 24.0 + 1.1 * r_ + random.uniform(-0.1, 0.1), random.uniform(0, 6.3)) for r_ in range(3) for c_ in range(12)]    # bendera hijau, membelakangi Uhud
FR = [(-10.0 + 1.25 * c_ + random.uniform(-0.15, 0.15), 18.5 - 1.1 * r_ + random.uniform(-0.1, 0.1), random.uniform(0, 6.3)) for r_ in range(4) for c_ in range(16)]   # bendera merah, dari selatan
HW, HD, HH = 2.6, 2.2, 1.7   # rumah mengajar (ilustrasi)
BLADES = [(random.uniform(-0.2, 0.2), random.uniform(-0.2, 0.2), random.uniform(0.75, 1.1), random.uniform(0, 6.283), random.uniform(0.82, 1.12)) for _ in range(22)]
def house(d, t):
    x, y = MD; z = hgt(x, y) - 0.05; d.box(x, y, z, HW, HD, HH, (212, 174, 128), top=(240, 210, 164)); d.box(x, y, z + HH, HW + 0.16, HD + 0.16, 0.12, (196, 158, 114), top=(232, 200, 152))
    lit = smooth((t - t_mereka) / 1.2); f = y - HD / 2 - 0.02
    for wx in (-0.8, 0.8):
        c = tuple(lerp(a, b, lit) for a, b in zip((120, 92, 70), (255, 196, 110)))
        d.quad((x + wx - 0.22, f, z + 0.75), (x + wx + 0.22, f, z + 0.75), (x + wx + 0.22, f, z + 1.3), (x + wx - 0.22, f, z + 1.3), c, emit=lit > 0.3, ds=True)
    d.quad((x - 0.2, f, z), (x + 0.2, f, z), (x + 0.2, f, z + 0.8), (x - 0.2, f, z + 0.8), (96, 68, 48), ds=True)
def mushaf(d, t):
    # ikon mushaf terbuka di atas rehal kayu, di hadapan rumah (objek sahaja)
    s = back((t - t_quran + 0.1) / 0.4) * (1 - smooth((t - T4 + 0.3) / 0.4))
    if s <= 0.03: return
    x, y = MD[0], MD[1] - 2.7; z = hgt(x, y); s *= 1.3; w = 0.62 * s; dp = 0.5 * s; zb = z + 0.52 * s
    d.box(x, y, z, 0.9 * s, 0.7 * s, 0.1 * s, (150, 110, 78), top=(176, 132, 94)); d.box(x, y, z + 0.1 * s, 0.14 * s, 0.5 * s, 0.42 * s, (120, 84, 58))
    for sg in (-1, 1):
        d.quad((x, y - dp, zb - 0.03), (x + sg * (w + 0.05), y - dp, zb + 0.27 * s), (x + sg * (w + 0.05), y + dp, zb + 0.27 * s), (x, y + dp, zb - 0.03), (30, 110, 78), ds=True, emit=True)
        d.quad((x, y - dp + 0.05, zb), (x + sg * w, y - dp + 0.05, zb + 0.28 * s), (x + sg * w, y + dp - 0.05, zb + 0.28 * s), (x, y + dp - 0.05, zb), PAGE, ds=True, emit=True)
def cloth(d, s):
    # sehelai kain kecil berjalur, rata sepenuhnya di atas tanah (semua bucu pada ketinggian tanah yang sama; tiada apa-apa di bawahnya)
    if s <= 0.03: return
    x, y = CL; z = hgt(x, y) + 0.05; w, dp = 0.85 * s, 0.6 * s; n = 7
    for i in range(n):
        xa, xb = x - w + 2 * w * i / n, x - w + 2 * w * (i + 1) / n; c = (232, 222, 200) if i % 2 == 0 else (150, 110, 86)
        d.quad((xa, y - dp, z), (xb, y - dp, z), (xb, y + dp, z), (xa, y + dp, z), c, ds=True, layer=1)
def grass(d, s):
    # seikat rumput izkhir: helaian hijau nipis yang diikat, terletak berasingan di sebelah kain (ikon objek sahaja)
    if s <= 0.03: return
    x, y = GR; z = hgt(x, y) + 0.03
    for dx, dy, h, a, tone in BLADES:
        tx, ty = x + dx * 2.4 * s, y + dy * 2.4 * s; w = 0.05 * s
        d.tri((x + dx * 0.5 * s + w * math.cos(a), y + dy * 0.5 * s + w * math.sin(a), z), (x + dx * 0.5 * s - w * math.cos(a), y + dy * 0.5 * s - w * math.sin(a), z), (tx, ty, z + h * s), (96 * tone, 150 * tone, 84 * tone), ds=True)
    d.box(x, y, z + 0.2 * s, 0.3 * s, 0.3 * s, 0.07 * s, (196, 160, 100))
PULSE = [t_ajar + 0.75 * k for k in range(8)]
def dynamic(t):
    d = Scene()
    # babak 1 dan 2: garisan bertitik emas dari Makkah ke Madinah
    if t < T3 + 0.4:
        u = clamp((t - 0.5) / max(0.6, t_madinah + 0.3 - 0.5)); vis = 1 - smooth((t - T3 + 0.3) / 0.6)
        for i, (x, y) in enumerate(RD):
            ui = i / (NR - 1.0)
            if ui > u: break
            k = ease((u - ui) * 14) * vis; d.box(x, y, hgt(x, y) + 0.3, 0.72 * k, 0.72 * k, 0.2, (240, 168, 36), emit=True)
    house(d, t); mushaf(d, t)
    # babak 3: gelang cahaya bulat dari bumbung rumah (mengajar al-Quran)
    if t < T4 + 0.5:
        zr = hgt(*MD) + HH + 0.25; fade = 1 - smooth((t - T4 + 0.4) / 0.6)
        for tp in PULSE:
            age = t - tp
            if 0 <= age < 2.6 and tp < T4 - 0.3: ring(d, (MD[0], MD[1], zr), 0.9 + age * 2.6, max(0.05, 0.32 - 0.1 * age) * fade, GOLD)
    # babak 4: Perang Uhud, bendera sahaja (tiada blok orang); hilang sebelum babak kain
    if T4 - 0.3 < t < t_beliau + 1.2:
        v = 1 - smooth((t - t_beliau - 0.2) / 0.8)
        for k, (x, y, ph) in enumerate(FG): flag(d, x, y, t, ph, ease((t - T4 + 0.2 - 0.01 * k) / 0.35) * v, (40, 150, 96))
        for k, (x, y, ph) in enumerate(FR): flag(d, x, y, t, ph, ease((t - T4 + 0.2 - 0.008 * k) / 0.35) * v, (176, 52, 46))
    # babak 4 dan 5: kain rata dan seikat rumput izkhir (dua ikon objek berasingan)
    if t_beliau < t < T6 + 0.1:
        v = 1 - smooth((t - T6 + 0.35) / 0.3); cloth(d, back((t - t_beliau - 0.9) / 0.45) * v); grass(d, back((t - t_rumput + 0.15) / 0.45) * v)
    return d, []
HX, HY = MD; OC = ((CL[0] - 0.85 + GR[0] + 0.5) / 2, CL[1], 0.35)   # titik tengah antara kain dan rumput
K = [(0.0, (-5, -97, 29), (-5, -23, 0)), (T2 - 0.2, (-4, -93, 32), (-4, -21, 0)),
     (T2 + 1.7, (11, -31, 10), (0, -6, 1.0)), (T3 - 0.2, (8, -27, 8.5), (0, -6, 1.0)),
     (T3 + 1.6, (7.5, -18.5, 6.4), (HX, HY, 1.3)), (t_ibnu, (5.5, -19.5, 6.6), (HX, HY, 1.3)), (t_ajar + 0.6, (4.0, -22.5, 9.0), (HX, HY, 1.6)), (T4 - 0.2, (2.5, -23.5, 9.6), (HX, HY, 1.6)),
     (T4 + 1.4, (3, -36, 12), (0, 21, 2.0)), (t_beliau + 0.2, (3.5, -33, 11.5), (0, 21, 2.0)),
     (t_beliau + 1.9, (OC[0] + 2.2, OC[1] - 9.0, 3.6), OC), (T5 - 0.2, (OC[0] + 1.4, OC[1] - 9.0, 3.4), OC),
     (T5 + 1.4, (OC[0] - 0.4, OC[1] - 8.8, 3.3), OC), (t_hadis, (OC[0] - 1.0, OC[1] - 8.6, 3.4), OC), (T6 - 0.2, (OC[0] - 1.3, OC[1] - 8.5, 3.5), OC),
     (T6 + 1.9, (5, 8, 6.5), (UH[0], UH[1], 0.3)), (t_peng, (3, 5, 8), (UH[0], UH[1] + 1, 0.6)), (t_follow, (1, -2, 11), (UH[0], UH[1] - 2.5, 0.0)), (S.END, (0, -6, 13), (UH[0], UH[1] - 3.0, 0.0))]
def cam(t): return camera(K, t, lift=0)
WARM = mixp(PAL["day"], PAL["war"], 0.5)
def env(t):
    if t < T2: return pmix("dusk", "dusk", 0)
    if t < T4: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < T5: return pmix("day", WARM, (t - T4) / 1.5)
    if t < T6: return pmix(WARM, "dusk", (t - T5) / 2.0)
    return pmix("dusk", "day", (t - T6) / 1.5)
MID = RD[NR // 2]; HL = (HX, HY, hgt(HX, HY) + HH + 0.3); UL = (0.0, UY - 6.0, hgt(0.0, UY - 6.0) + 0.2)
run(dict(S=S, tag="msb", out=os.environ.get("OUT", "musab.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0052,
    hook=[(0.1, [("Siapa sampai ", INK), ("dahulu", GOLDT)], 330), (0.55, [("ke ", INK), ("Madinah?", GOLDT)], 462)],
    labels=[("Makkah", None, (MKK[0], MKK[1], 1.5), 0.6, T2 - 0.3, INK), ("Madinah", None, (MD[0], MD[1], 1.5), t_siapa, T2 - 0.3, GOLDT),
            ("Madinah", "sebelum hijrah", (MD[0], MD[1], HH + 0.6), T2 + 1.2, T3 - 0.3, INK),
            ("Mengajar al-Quran", None, HL, t_ajar, T4 - 0.3, GOLDT),
            ("Jabal Uhud", None, UL, T4 + 0.9, t_beliau + 0.5, INK), ("Perang Uhud", None, (0.0, 21.5, 1.4), T4 + 0.9, t_beliau + 0.5, REDT),
            ("Sehelai kain", None, (CL[0], CL[1], 0.1), t_sehelai + 0.5, T6 - 0.3, GOLDT), ("Rumput izkhir", None, (GR[0], GR[1], 0.6), t_rumput + 0.2, T6 - 0.3, GRN),
            ("Kawasan syuhada Uhud", "Madinah", (UH[0], UH[1], 0.9), t_kawasan - 0.2, t_follow - 0.3, GOLDT)],
    caps=[(t_musab - 0.1, t_diutus - 0.2, [("Mus'ab ", GOLDT), ("bin Umair", INK)]), (t_diutus - 0.1, T3 - 0.2, [("Diutus untuk ", INK), ("berdakwah", GOLDT)]),
          (t_pertama - 0.1, t_ialah - 0.2, [("Yang ", INK), ("pertama datang", GOLDT)]), (t_ialah - 0.1, t_ibnu - 0.3, [("Mus'ab ", GOLDT), ("bin Umair", INK)]),
          (t_ibnu - 0.15, t_mereka - 0.3, [("Ibnu ", GOLDT), ("Ummi Maktum", INK)]),
          (t_gugur - 0.1, t_beliau - 0.2, [("Gugur dalam ", INK), ("Perang Uhud", REDT)]), (t_beliau + 0.3, t_jika - 0.2, [("Hanya ", INK), ("sehelai kain", GOLDT)]),
          (t_kepala - 0.1, t_kaki - 0.3, [("Kepalanya ", INK), ("ditutup", GOLDT)]), (t_kaki - 0.1, t_hadis - 0.2, [("Kakinya ditutup ", INK), ("rumput izkhir", GRN)]),
          (t_hadis - 0.1, T6 - 0.2, [("HR Bukhari", INK)]),
          (t_peng + 0.1, t_tetapi - 0.2, [("Bukan ", INK), ("harta yang ditinggalkan", REDT)]), (t_tetapi - 0.1, t_follow - 0.2, [("Ilmu ", GRN), ("yang diajarkan", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Yang kekal: ilmu yang diajarkan", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_gugur, 0.45]], "ticks": [t_musab, t_diutus, t_pertama, t_ibnu], "riser_end": t_gugur, "shimmer": t_ajar, "pop": [t_follow, t_untuk]}))
