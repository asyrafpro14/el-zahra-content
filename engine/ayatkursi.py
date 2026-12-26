# Sirah: Abu Hurairah dan Ayat Kursi (HR Bukhari). TANPA manusia dan TANPA makhluk: Rasulullah, Abu Hurairah, orang yang datang, syaitan dan
# "penjaga" TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok atau cahaya penanda). Hanya stor keratan, pintu, makanan, pelita,
# tikar tidur KOSONG dan pembilang tiga malam.
# Catatan Zaid 26 Dis: stor TIDAK dilabel Masjid Nabawi atau Baitulmal; label makanan "Zakat Ramadan" sahaja (bukan "zakat fitrah", "pencuri", "jin");
# tiada teks Arab Ayat Kursi; label "Ayat Kursi (al-Baqarah: 255)"; kad sumber "HR Bukhari" tanpa nombor; tiada warna merah untuk "syaitan".
from madlib import *
random.seed(2311)
SC = [["Tiga malam, orang yang sama datang", "mengambil makanan zakat."],
      ["Abu Hurairah ditugaskan Rasulullah", "menjaga zakat Ramadan.", "Beliau menangkap orang itu,", "tetapi orang itu merayu:", "aku susah, dan ada tanggungan.", "Lalu beliau melepaskannya.", "Sabda Rasulullah:", "dia berdusta, dan dia akan kembali."],
      ["Pada kali ketiga, orang itu berkata:", "apabila engkau ke tempat tidur,", "bacalah Ayat Kursi.", "Penjaga daripada Allah akan bersamamu,", "dan syaitan tidak mendekatimu hingga pagi."],
      ["Sabda Baginda:", "dia berkata benar, walaupun dia pendusta.", "Itulah syaitan.", "Hadis riwayat Bukhari."],
      ["Di hotel anda di Tanah Suci,", "amalkan juga.", "Pengajarannya: baca Ayat Kursi sebelum tidur.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-hurairah-ayat-kursi.json")); T1, T2, T3, T4, T5 = S.TS
t_datang = S.t("datang"); t_ambil = S.t("mengambil"); t_makanan = S.t("makanan")
t_menjaga = S.t("menjaga", 1); t_beliau = S.t("Beliau", 1); t_tangkap = S.t("menangkap", 1); t_tetapi = S.t("tetapi", 1); t_aku = S.t("aku", 1); t_lalu = S.t("Lalu", 1); t_lepas = S.t("melepaskannya", 1)
t_sabda = S.t("Sabda", 1); t_dia = S.t("dia", 1); t_dan2 = S.t("dan", 1, 1); t_akan = S.t("akan", 1); t_kembali = S.t("kembali", 1)
t_ketiga = S.t("ketiga", 2); t_berkata = S.t("berkata", 2); t_apabila = S.t("apabila", 2); t_tempat = S.t("tempat", 2); t_bacalah = S.t("bacalah", 2); t_penjaga = S.t("Penjaga", 2); t_dan3 = S.t("dan", 2); t_hingga = S.t("hingga", 2)
t_dia4 = S.t("dia", 3); t_walau = S.t("walaupun", 3); t_itulah = S.t("Itulah", 3); t_hadis = S.t("Hadis", 3)
t_amalkan = S.t("amalkan", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
ST = (-5.6, 7.0)                        # stor makanan (keratan terbuka, ilustrasi; lokasi tidak disebut dalam matan, jadi TIDAK dilabel)
BD = (-9.6, 3.2)                        # bilik dengan tikar tidur kosong (ilustrasi)
DH = (ST[0] - 0.73, ST[1] - 1.0)        # engsel pintu di dinding selatan
PL = (ST[0] - 0.4, ST[1] - 0.05)        # longgokan kurma berhampiran pintu (yang berkurang)
SK = [(ST[0] + 0.82, ST[1] - 0.62), (ST[0] + 0.82, ST[1] - 0.2), (ST[0] + 0.82, ST[1] + 0.22), (ST[0] + 0.42, ST[1] - 0.62)]   # guni
BK = [(ST[0] + 0.25, ST[1] + 0.5), (ST[0] - 0.85, ST[1] + 0.6)]                                                              # bakul kurma
LP = (ST[0] + 0.85, ST[1] + 0.72)       # pelita stor
MT = (BD[0] - 0.1, BD[1] + 0.05)        # tikar tidur
LB = (BD[0] + 0.8, BD[1] + 0.55)        # pelita bilik
HOOKN = [0.45, 0.85, 1.25]
def build(): return base_scene(hgt, col, palms=60, houses=105, hole=8.0, clear=[(ST[0], ST[1], 2.7), (BD[0], BD[1], 2.7), (ST[0] - 1.6, ST[1] + 2.6, 1.6), (BD[0] - 1.6, BD[1] + 2.6, 1.6)])
def door(t):
    # 0 tertutup, 1 terbuka. Hanya pintu yang bergerak; tiada apa-apa digambarkan di ambang pintu.
    if t < T2 - 0.1: return ease((t - t_datang + 0.15) / 0.4)
    a = ease((t - (t_tangkap - 0.95)) / 0.4) * (1 - ease((t - t_tangkap) / 0.12))
    b = ease((t - t_lepas + 0.1) / 0.5) * (1 - smooth((t - (t_sabda - 0.1)) / 0.6))
    c = ease((t - t_kembali + 0.15) / 0.45) * (1 - ease((t - (t_ketiga + 0.15)) / 0.12))
    return max(a, b, c)
def amount(t):
    if t < T2 - 0.1: return 1 - 0.3 * smooth((t - t_ambil) / 0.8)
    return 1 - 0.15 * smooth((t - (t_tangkap - 0.75)) / 0.55) - 0.15 * smooth((t - t_kembali - 0.25) / 0.6)
def room(d, c, z, old):
    h = 0.8 * old
    d.box(c[0] + 1.2, c[1], z, 0.18, 2.0, h, MUD, top=MUDT)
    d.quad((c[0] - 1.15, c[1] - 0.95, z + 0.02), (c[0] + 1.15, c[1] - 0.95, z + 0.02), (c[0] + 1.15, c[1] + 0.95, z + 0.02), (c[0] - 1.15, c[1] + 0.95, z + 0.02), (222, 198, 158), layer=1, ds=True)
    return h
def lamp(d, glows, p, z, old, t, on=True, g=1.0):
    d.box(p[0], p[1], z, 0.16, 0.16, 0.34 * old, (120, 90, 62)); d.box(p[0], p[1], z + 0.34 * old, 0.2, 0.2, 0.05, (150, 112, 72))
    if on:
        fl = 0.16 + 0.02 * math.sin(t * 13); d.pyramid(p[0], p[1], z + 0.39, 0.07, fl, (255, 196, 90), n=6, emit=True); glows.append((p[0], p[1], z + 0.5, g * (1.0 + 0.12 * math.sin(t * 9))))
def basket(d, x, y, z, s=1.0):
    for k in range(8):
        a = 6.283 * k / 8; d.box(x + 0.2 * s * math.cos(a), y + 0.2 * s * math.sin(a), z, 0.17 * s, 0.07 * s, 0.2 * s, (170, 128, 78), top=(192, 150, 96), rot=a + 1.571)
    d.pyramid(x, y, z + 0.17 * s, 0.19 * s, 0.14 * s, (118, 68, 40), n=8)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    # stor makanan
    z = hgt(*ST); h = room(d, ST, z, old)
    d.box(ST[0] - 0.965, ST[1] - 1.0, z, 0.47, 0.18, h, MUD, top=MUDT); d.box(ST[0] + 0.515, ST[1] - 1.0, z, 1.37 + 0.18, 0.18, h, MUD, top=MUDT)   # dinding selatan, ruang pintu di antara
    ra = 1.3 * door(t); d.box(DH[0] + 0.28 * math.cos(ra), DH[1] + 0.28 * math.sin(ra), z, 0.56, 0.07, 0.72 * old, (150, 104, 60), top=(176, 126, 76), rot=ra, emit=True)   # daun pintu
    for k, (sx, sy) in enumerate(SK):
        d.box(sx, sy, z + 0.02, 0.36, 0.34, 0.27 * old, (198, 172, 124), top=(218, 194, 146), rot=0.12 * (k % 2)); d.box(sx, sy, z + 0.02 + 0.27 * old, 0.1, 0.1, 0.07, (160, 132, 90))
    d.box(SK[1][0], SK[1][1] - 0.2, z + 0.02 + 0.34 * old, 0.34, 0.32, 0.25 * old, (190, 164, 116), top=(210, 186, 138), rot=0.2); d.box(SK[1][0], SK[1][1] - 0.2, z + 0.02 + 0.59 * old, 0.1, 0.1, 0.07, (160, 132, 90))
    for bx, by in BK: basket(d, bx, by, z + 0.02, old)
    d.box(PL[0], PL[1], z + 0.02, 0.8, 0.66, 0.025, (150, 132, 96), top=(176, 156, 112))                                                   # tikar longgokan
    f = amount(t) * old
    d.pyramid(PL[0], PL[1], z + 0.045, 0.3 * f, 0.27 * f, (122, 70, 40), n=9); d.pyramid(PL[0] + 0.2, PL[1] - 0.12, z + 0.045, 0.14 * f, 0.12 * f, (134, 80, 46), n=7)
    for k in range(7):
        a = 0.9 * k + 0.4; d.box(PL[0] + 0.3 * math.cos(a), PL[1] + 0.25 * math.sin(a), z + 0.045, 0.06, 0.04, 0.035, (112, 62, 36), rot=a)
    lamp(d, glows, LP, z, old, t)
    # bilik dengan tikar tidur KOSONG (tiada sesiapa digambarkan); cahaya datang daripada pelita sahaja
    if t_apabila - 1.6 < t < T4 + 1.2:
        zb = hgt(*BD); hb = room(d, BD, zb, old); d.box(BD[0], BD[1] - 1.0, zb, 2.4 + 0.18, 0.18, hb, MUD, top=MUDT)
        d.box(MT[0], MT[1], zb + 0.02, 0.62, 1.3, 0.03, (150, 122, 84), top=(184, 158, 112))
        for k in range(5): d.box(MT[0], MT[1] - 0.52 + 0.26 * k, zb + 0.052, 0.62, 0.05, 0.004, (120, 132, 92), top=(120, 132, 92))
        d.box(MT[0], MT[1] - 0.46, zb + 0.055, 0.44, 0.22, 0.07, (226, 216, 196), top=(238, 230, 212))                                      # bantal
        d.box(BD[0] + 0.85, BD[1] - 0.6, zb + 0.02, 0.26, 0.26, 0.3, (156, 108, 72), top=(180, 128, 88))                                    # tempayan kecil
        lamp(d, glows, LB, zb, old, t, g=0.9)
    return d, glows
HZ = (ST[0] + 0.05, ST[1] - 0.1, 0.3); DZ = (ST[0] - 0.35, ST[1] - 0.45, 0.3); BZ = (BD[0], BD[1], 0.25)
C0 = (ST[0] - 2.3, ST[1] + 3.3, 2.0); C1 = (ST[0] - 1.9, ST[1] + 2.8, 1.7)
K = [(0.0, C0, HZ), (T2 - 0.2, C1, DZ),
     (T2 + 1.2, (ST[0] - 3.0, ST[1] + 4.4, 3.0), HZ), (t_menjaga + 0.6, (ST[0] - 1.2, ST[1] + 3.4, 2.1), (ST[0] + 0.4, ST[1] - 0.1, 0.3)), (t_beliau, (ST[0] - 1.4, ST[1] + 3.4, 2.1), (ST[0] + 0.3, ST[1] - 0.1, 0.3)),
     (t_tangkap, (ST[0] - 1.9, ST[1] + 2.7, 1.6), DZ), (t_lalu, (ST[0] - 2.2, ST[1] + 3.0, 1.8), DZ), (t_sabda, (ST[0] - 2.0, ST[1] + 2.8, 1.7), DZ),
     (t_dia, (ST[0] - 3.2, ST[1] + 4.8, 3.4), HZ), (T3 - 0.2, (ST[0] - 2.6, ST[1] + 3.8, 2.4), HZ),
     (t_ketiga, (ST[0] - 1.9, ST[1] + 2.8, 1.7), DZ), (t_apabila - 0.4, (ST[0] - 2.1, ST[1] + 3.0, 1.8), DZ),
     (t_tempat + 0.5, (BD[0] - 2.3, BD[1] + 3.3, 2.1), BZ), (t_penjaga, (BD[0] - 1.9, BD[1] + 2.8, 1.75), BZ), (T4 - 0.2, (BD[0] - 2.6, BD[1] + 3.6, 2.4), BZ),
     (T4 + 1.4, (ST[0] - 3.0, ST[1] + 4.4, 3.0), HZ), (t_itulah, (ST[0] - 2.2, ST[1] + 3.1, 1.9), DZ), (T5 - 0.3, (ST[0] - 2.6, ST[1] + 3.7, 2.3), DZ),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
ZOOM, DROP = 1.4, 0.45   # undur kamera dan turunkan sasaran supaya stor berada di jalur tengah skrin (atas kapsyen)
K = [(k[0], tuple(np.array(k[2], float) + ZOOM * (np.array(k[1], float) - np.array(k[2], float)) - np.array((0, 0, DROP * 0.4))), (k[2][0], k[2][1], k[2][2] - DROP)) if k[0] < T5 + 1.0 else k for k in K]
def cam(t): return camera(K, t, lift=0)
MOON = ((0.54, 0.60, 0.88), (0.32, 0.35, 0.54), (42, 52, 96), (8, 12, 40), (48, 60, 108))   # malam berbulan: cukup terang untuk nampak objek
def env(t):
    if t < T2: return MOON
    if t < t_akan: return pmix(MOON, "dawn", (t - t_sabda + 0.3) / 0.9)
    if t < t_hingga - 0.4: return pmix("dawn", MOON, (t - t_akan) / 0.9)
    if t < T5: return pmix(MOON, "dawn", (t - t_hingga + 0.4) / 1.6)
    return pmix("dawn", "day", (t - T5) / 1.2)
# pembilang tiga malam: tiga bulan sabit (ikon rata), yang aktif berwarna emas
_cn = {}
def counter(n):
    if n in _cn: return _cn[n]
    w, h, q = 560, 150, 2; im = Image.new("RGBA", (w * q, h * q), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); bg = (250, 247, 240, 255)
    dr.rounded_rectangle([0, 0, w * q - 1, h * q - 1], 34 * q, fill=bg); f = font("bold", 26 * q)
    for k in range(3):
        cx, cy, r = (100 + 180 * k) * q, 56 * q, 30 * q; on = k < n; c = (212, 164, 60, 255) if on else (206, 200, 190, 255)
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c); dr.ellipse([cx - r + 17 * q, cy - r - 7 * q, cx + r + 17 * q, cy + r - 7 * q], fill=bg)
        tx = "Malam %d" % (k + 1); dr.text((cx - f.getlength(tx) / 2, 96 * q), tx, font=f, fill=INK + (255,) if on else (170, 162, 150, 255))
    im = im.resize((w, h), Image.LANCZOS); big = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); shd = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    shd.paste(Image.new("RGBA", (w, h), (0, 0, 0, 120)), (30, 38), im.getchannel("A")); big.alpha_composite(shd.filter(ImageFilter.GaussianBlur(12))); big.alpha_composite(im, (30, 30))
    _cn[n] = big; return big
NIGHTS = [t_tangkap - 0.6, t_akan, t_ketiga]
def overlay(base, d, t, proj):
    if t < T2 - 0.1:
        n = sum(1 for x in HOOKN if t >= x)
        if n: last = HOOKN[n - 1]; paste(base, counter(n), W / 2, 640, clamp((T2 - 0.1 - t) / 0.25), 1 + 0.08 * math.sin(math.pi * clamp((t - last) / 0.3)))
    elif NIGHTS[0] <= t < t_apabila - 0.1:
        n = sum(1 for x in NIGHTS if t >= x); last = NIGHTS[n - 1]
        paste(base, counter(n), W / 2, 478, clamp((t - NIGHTS[0]) / 0.3) * clamp((t_apabila - 0.1 - t) / 0.3), 0.86 + 0.07 * math.sin(math.pi * clamp((t - last) / 0.3)))
run(dict(S=S, tag="akr", out=os.environ.get("OUT", "ayatkursi.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("Tiga malam, ", GOLDT), ("orang yang sama", INK)], 330), (t_ambil - 0.1, [("mengambil ", INK), ("makanan zakat", GOLDT)], 462)],
    labels=[("Zakat Ramadan", None, (SK[1][0] - 0.1, SK[1][1], 0.6), t_menjaga - 0.2, t_tangkap - 0.9, GOLDT),
            ("Tikar tidur", None, (MT[0], MT[1], 0.1), t_tempat + 0.5, t_bacalah - 0.2, INK), ("Ayat Kursi", "al-Baqarah: 255", (MT[0], MT[1], 0.1), t_bacalah, T4 - 0.3, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_beliau - 0.3, [("Abu Hurairah ", GOLDT), ("menjaga zakat", INK)]), (t_tangkap - 0.1, t_tetapi - 0.2, [("Orang itu ", INK), ("ditangkap", GOLDT)]),
          (t_tetapi - 0.1, t_aku - 0.2, [("Orang itu ", INK), ("merayu", GOLDT)]), (t_aku - 0.1, t_lalu - 0.2, [("\u201cAku susah, ", INK), ("ada tanggungan\u201d", GOLDT)]),
          (t_lalu - 0.1, t_sabda - 0.2, [("Beliau ", INK), ("melepaskannya", GRN)]),
          (t_dia - 0.1, t_dan2 - 0.2, [("\u201cDia ", INK), ("berdusta,", GOLDT)]), (t_dan2 - 0.1, T3 - 0.2, [("dan dia akan ", INK), ("kembali\u201d", GOLDT)]),
          (T3 + 0.2, t_apabila - 0.2, [("Pada kali ", INK), ("ketiga", GOLDT)]),
          (t_apabila - 0.1, t_bacalah - 0.2, [("\u201cApabila engkau ", INK), ("ke tempat tidur,", GOLDT)]), (t_bacalah - 0.1, t_penjaga - 0.2, [("bacalah ", INK), ("Ayat Kursi\u201d", GRN)]),
          (t_penjaga - 0.1, t_dan3 - 0.2, [("Penjaga daripada Allah ", GOLDT), ("bersamamu", INK)]), (t_dan3 - 0.1, T4 - 0.2, [("tidak mendekatimu ", INK), ("hingga pagi", GOLDT)]),
          (t_dia4 - 0.1, t_walau - 0.2, [("\u201cDia berkata ", INK), ("benar,", GRN)]), (t_walau - 0.1, t_itulah - 0.2, [("walaupun dia ", INK), ("pendusta\u201d", GOLDT)]),
          (t_itulah - 0.1, t_hadis - 0.2, [("Itulah ", INK), ("syaitan", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]),
          (T5 + 0.3, t_peng - 0.2, [("Di hotel anda, ", INK), ("amalkan juga", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Ayat Kursi ", GRN), ("sebelum tidur", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Baca Ayat Kursi sebelum tidur", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[t_tangkap + 0.05, 0.45], [t_ketiga + 0.2, 0.4]], "ticks": list(HOOKN), "riser_end": t_bacalah, "shimmer": t_bacalah + 0.45, "pop": [t_follow, t_untuk]}))
