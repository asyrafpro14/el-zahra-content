# Sirah: Abu Bakar dan Umar berlumba bersedekah (Jami' at-Tirmizi). TANPA manusia: Rasulullah, Abu Bakar dan Umar TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang, blok atau cahaya penanda). Hanya longgokan barang (guni, peti, tempayan), tikar, laluan bertitik dan kad teks.
# Catatan Zaid 25 Dis: JANGAN tulis atau sebut "sahih"; kekal "HR Tirmizi" tanpa nombor hadis; Tabuk TIDAK disebut; penutup Masjid Nabawi dari luar
# sahaja (tiada bahagian dalam, tiada bilik makam, tiada penanda pada kubah).
from madlib import *
random.seed(3675)
SC = [["Hari ini, aku akan mendahului Abu Bakar.", "Itulah azam Umar bin al-Khattab."],
      ["Rasulullah menyuruh para sahabat bersedekah,", "dan ketika itu Umar mempunyai harta.", "Beliau datang membawa separuh hartanya.", "Baginda bertanya:", "apa yang kamu tinggalkan untuk keluargamu?", "Jawab Umar: sebanyak itu juga."],
      ["Kemudian Abu Bakar datang", "membawa semua yang beliau miliki.", "Baginda bertanya soalan yang sama.", "Jawab Abu Bakar:", "aku tinggalkan untuk mereka", "Allah dan Rasul-Nya."],
      ["Kata Umar: demi Allah,", "aku tidak akan dapat mendahuluinya", "dalam apa-apa pun, selama-lamanya.", "Hadis riwayat Tirmizi."],
      ["Di Masjid Nabawi,", "kedua-duanya dimakamkan di sisi Rasulullah.", "Pengajarannya: berlumbalah dalam kebaikan.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-bakar-dan-umar-sedekah.json")); T1, T2, T3, T4, T5 = S.TS
t_itulah = S.t("Itulah")
t_ketika = S.t("ketika", 1); t_beliau = S.t("Beliau", 1); t_sep = S.t("separuh", 1); t_hartanya = S.t("hartanya", 1); t_bag = S.t("Baginda", 1); t_apa = S.t("apa", 1); t_jawab = S.t("Jawab", 1); t_seb = S.t("sebanyak", 1)
t_datang = S.t("datang", 2); t_semua = S.t("semua", 2); t_miliki = S.t("miliki", 2); t_bag2 = S.t("Baginda", 2); t_jawab2 = S.t("Jawab", 2); t_aku2 = S.t("aku", 2); t_allah = S.t("Allah", 2)
t_demi = S.t("demi", 3); t_tidak = S.t("tidak", 3); t_dalam = S.t("dalam", 3); t_selama = S.t("selama-lamanya", 3); t_hadis = S.t("Hadis", 3)
t_kedua = S.t("kedua-duanya", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HU = (-5.6, 7.0)                       # tempat simpanan harta Umar (keratan terbuka, ilustrasi)
HA = (5.4, 7.2)                        # tempat simpanan harta Abu Bakar (ilustrasi)
DU = (-1.7, 0.1); DA = (0.0, 0.1)    # longgokan sedekah di halaman masjid (ilustrasi)
DOOR = (0.0, HYM + 0.5)
PATHU = [(HU[0] + 0.4, HU[1] - 1.4), (-3.8, 4.8), (-1.6, 3.4), DOOR]
PATHA = [(HA[0] - 1.6, HA[1] - 0.5), (3.2, 5.2), (1.4, 3.6), DOOR]
KIND = ["guni", "peti", "tempayan", "guni"]
def build(): return base_scene(hgt, col, palms=60, houses=105, hole=8.0, clear=[(HU[0], HU[1], 2.6), (HA[0], HA[1], 2.6), (-2.8, 4.4, 1.5), (2.6, 4.6, 1.5)])
def item(d, kind, x, y, z, v):
    if v <= 0.03: return
    if kind == "guni":
        d.box(x, y, z, 0.3 * v, 0.25 * v, 0.2 * v, (196, 170, 120), top=(214, 190, 140)); d.pyramid(x, y, z + 0.2 * v, 0.18 * v, 0.09 * v, (208, 182, 132), n=4, rot=0.785)
    elif kind == "peti":
        d.box(x, y, z, 0.32 * v, 0.24 * v, 0.19 * v, (120, 84, 54), top=(140, 100, 64)); d.box(x, y, z + 0.19 * v, 0.34 * v, 0.26 * v, 0.04 * v, (212, 170, 70), top=(226, 186, 90))
    else:
        d.box(x, y, z, 0.2 * v, 0.2 * v, 0.24 * v, (168, 104, 70), top=(120, 72, 50), rot=0.785); d.box(x, y, z + 0.24 * v, 0.13 * v, 0.13 * v, 0.04 * v, (186, 120, 82), rot=0.785)
def half(d, cx, cy, z, v, flip=False):
    # separuh longgokan: empat barang (2 x 2)
    for k, (ox, oy) in enumerate(((-0.19, -0.16), (0.19, -0.16), (-0.19, 0.16), (0.19, 0.16))): item(d, KIND[(k + 2) % 4 if flip else k], cx + ox, cy + oy, z, v)
def store(d, H, v):
    # keratan terbuka: lantai, dua dinding rendah, tikar. Tiada sesiapa di dalamnya.
    z = hgt(*H); h = 0.75 * v
    d.box(H[0], H[1] - 1.0, z, 2.6, 0.18, h, MUD, top=MUDT); d.box(H[0] + 1.3, H[1], z, 0.18, 2.0, h, MUD, top=MUDT)
    d.quad((H[0] - 1.25, H[1] - 0.95, z + 0.02), (H[0] + 1.25, H[1] - 0.95, z + 0.02), (H[0] + 1.25, H[1] + 0.95, z + 0.02), (H[0] - 1.25, H[1] + 0.95, z + 0.02), (222, 198, 158), layer=1, ds=True)
    d.box(H[0], H[1], z + 0.02, 1.9, 1.0, 0.025, (58, 110, 86), top=(70, 128, 100)); return z + 0.045
def card_geom(t):
    v = ease((t - t_allah + 0.15) / 0.5) * (1 - smooth((t - (T4 + 0.9)) / 0.3))
    p, _ = cam(t); dx, dy = p[0] - HA[0], p[1] - HA[1]; n = math.hypot(dx, dy) or 1.0; return v, (-dy / n, dx / n), (dx / n, dy / n)
CW, CZ0, CH = 1.5, 0.42, 0.5          # kad 3D "Allah dan Rasul-Nya": lebar, aras bawah, tinggi (berdiri tegak, tidak diletak di lantai)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); sm = smooth((t - T5) / 0.9); modern(d, sm)
    if sm > 0.03: d.pyramid(1.6, -2.0, 1.5 * sm, 1.1 * sm, 1.3 * sm, (40, 132, 84), n=10, layer=3)   # kubah hijau dilukis semula di lapisan atas (dalam madlib ia tertutup oleh bumbung kerana susunan kedalaman)
    if old <= 0.03: return d, glows
    zu = store(d, HU, old); za = store(d, HA, old)
    # Umar: longgokan penuh, dibahagi dua pada "separuh"; satu bahagian muncul di halaman masjid, satu lagi kekal
    sp = 0.38 + 0.34 * ease((t - t_beliau) / 0.6); mv = smooth((t - t_sep - 0.5) / 0.8)
    half(d, HU[0] - sp, HU[1], zu, old); half(d, HU[0] + sp, HU[1], zu, old * (1 - mv), flip=True)
    half(d, DU[0], DU[1], 0.02, old * mv, flip=True)
    if t_beliau < t < t_apa + 0.6: dots(d, PATHU, smooth((t - t_beliau - 0.5) / max(1.0, t_sep + 0.6 - t_beliau - 0.5)), hgt, step=0.42, size=0.15)
    # Abu Bakar: longgokan penuh, SEMUA muncul di halaman masjid; tikar di rumah tinggal kosong
    ma = smooth((t - t_semua - 0.3) / 0.9)
    half(d, HA[0] - 0.38, HA[1], za, old * (1 - ma)); half(d, HA[0] + 0.38, HA[1], za, old * (1 - ma), flip=True)
    half(d, DA[0] - 0.38, DA[1], 0.02, old * ma); half(d, DA[0] + 0.38, DA[1], 0.02, old * ma, flip=True)
    if t_datang - 0.3 < t < t_bag2 + 1.2: dots(d, PATHA, smooth((t - t_datang + 0.2) / max(1.0, t_semua + 0.4 - t_datang)), hgt, step=0.42, size=0.15)
    v, r, f = card_geom(t)
    if v > 0.03:
        def q(w, z0, z1, off, colr, layer):
            cx, cy = HA[0] + f[0] * off, HA[1] + f[1] * off
            d.quad((cx - r[0] * w, cy - r[1] * w, z0), (cx + r[0] * w, cy + r[1] * w, z0), (cx + r[0] * w, cy + r[1] * w, z1), (cx - r[0] * w, cy - r[1] * w, z1), colr, layer=layer, ds=True, emit=True)
        z1 = za + CZ0 + CH * v
        d.box(HA[0] - r[0] * 0.55, HA[1] - r[1] * 0.55, za, 0.07, 0.07, CZ0 * v, (150, 112, 72)); d.box(HA[0] + r[0] * 0.55, HA[1] + r[1] * 0.55, za, 0.07, 0.07, CZ0 * v, (150, 112, 72))
        q(CW / 2 + 0.06, za + CZ0 - 0.06, z1 + 0.06, 0.0, (201, 162, 75), 3); q(CW / 2, za + CZ0, z1, 0.02, (247, 243, 232), 4)
        glows.append((HA[0], HA[1], za + CZ0 + CH / 2, 1.5 * v))
    return d, glows
HZU = (HU[0], HU[1], 0.25); HZA = (HA[0], HA[1], 0.25); HZC = (HA[0], HA[1], 0.6)
CU0 = (HU[0] - 2.2, HU[1] + 3.2, 1.9); CA0 = (HA[0] - 2.2, HA[1] + 3.2, 1.9)
CY = (-2.2, 5.8, 3.8); CYT = (-0.6, 0.2, 0.1)
K = [(0.0, CU0, HZU), (T2 - 0.2, (HU[0] - 1.8, HU[1] + 2.7, 1.6), HZU),
     (T2 + 1.4, (-8.5, 12.0, 6.4), (0, 0.3, 0.3)), (t_ketika - 0.2, (-7.6, 10.8, 5.8), (0, 0.3, 0.3)),
     (t_ketika + 1.3, CU0, HZU), (t_beliau + 0.3, (HU[0] - 2.0, HU[1] + 3.0, 1.8), HZU),
     (t_sep + 0.5, (-8.8, 12.6, 6.6), (-2.6, 3.4, 0.2)), (t_bag, (-3.6, 6.6, 4.0), (-1.4, 0.4, 0.1)), (t_apa - 0.2, (-3.2, 6.0, 3.7), (-1.4, 0.3, 0.1)),
     (t_apa + 1.2, CU0, HZU), (T3 - 0.2, (HU[0] - 2.0, HU[1] + 2.9, 1.7), (HU[0] - 0.4, HU[1], 0.25)),
     (T3 + 1.4, CA0, HZA), (t_semua, (HA[0] - 2.0, HA[1] + 3.0, 1.8), HZA),
     (t_miliki + 0.2, (5.6, 12.4, 6.4), (1.8, 3.2, 0.2)), (t_bag2 + 1.1, CY, CYT), (t_jawab2, (-2.0, 5.5, 3.6), CYT),
     (t_jawab2 + 1.4, CA0, HZA), (t_allah - 0.1, (HA[0] - 3.0, HA[1] + 4.5, 2.3), HZC), (T4 + 1.3, (HA[0] - 2.7, HA[1] + 4.1, 2.1), HZC),
     (t_tidak + 0.4, CY, CYT), (t_hadis, (-2.6, 5.8, 3.9), CYT), (T5 - 0.3, (-3.4, 7.2, 4.8), CYT),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T4: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < T5: return pmix("day", "dusk", (t - t_tidak) / 3.0)
    return pmix("dusk", "day", (t - T5) / 1.2)
CARDTXT = None
def overlay(base, d, t, proj):
    global CARDTXT
    v, r, f = card_geom(t)
    if v > 0.08:
        if CARDTXT is None:
            fnt = font("bold", 96); asc, desc = fnt.getmetrics(); w = int(fnt.getlength("Allah dan Rasul-Nya")) + 8; CARDTXT = Image.new("RGBA", (w, asc + desc + 8), (0, 0, 0, 0)); ImageDraw.Draw(CARDTXT).text((4, 4), "Allah dan Rasul-Nya", font=fnt, fill=(15, 61, 46))
        za = hgt(*HA) + 0.045 + CZ0 + CH * v / 2; a = proj((HA[0] - r[0] * CW / 2, HA[1] - r[1] * CW / 2, za)); b = proj((HA[0] + r[0] * CW / 2, HA[1] + r[1] * CW / 2, za))
        if a and b: paste(base, CARDTXT, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, clamp(v / 0.5), v * 0.86 * abs(b[0] - a[0]) / CARDTXT.width)
run(dict(S=S, tag="sdk", out=os.environ.get("OUT", "sedekah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("\u201cMendahului ", INK), ("Abu Bakar\u201d", GOLDT)], 330), (t_itulah - 0.1, [("Azam ", INK), ("Umar bin al-Khattab", GOLDT)], 462)],
    labels=[("Madinah", "(ilustrasi)", (0, 0, 1.3), T2 + 1.2, t_ketika + 0.3, GOLDT),
            ("Harta Umar", "ilustrasi", (HU[0], HU[1], 0.4), t_ketika + 1.3, t_beliau + 0.2, GOLDT),
            ("Separuh", "disedekahkan", (DU[0], DU[1], 0.3), t_hartanya + 0.5, t_apa + 0.3, GRN),
            ("Sebanyak itu juga", "untuk keluarga", (HU[0] - 0.72, HU[1], 0.4), t_seb - 0.1, T3 + 0.4, GOLDT),
            ("Harta Abu Bakar", "ilustrasi", (HA[0], HA[1], 0.4), T3 + 1.3, t_semua - 0.1, GOLDT),
            ("Semua", "disedekahkan", (DA[0], DA[1], 0.3), t_bag2 + 0.9, t_jawab2 + 0.6, GRN),
            ("Umar: separuh", None, (DU[0], DU[1], 0.3), t_tidak + 0.5, T5 - 0.3, GOLDT), ("Abu Bakar: semua", None, (DA[0], DA[1], 0.3), t_tidak + 0.8, T5 - 0.3, GRN),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.0, 999, GOLDT)],
    caps=[(T2 + 0.2, t_ketika - 0.2, [("Rasulullah menyuruh ", INK), ("bersedekah", GOLDT)]), (t_ketika - 0.1, t_beliau - 0.2, [("Umar ", GOLDT), ("mempunyai harta", INK)]),
          (t_beliau - 0.1, t_bag - 0.2, [("Membawa ", INK), ("separuh hartanya", GOLDT)]),
          (t_bag - 0.1, t_apa - 0.2, [("Baginda ", INK), ("bertanya:", GOLDT)]), (t_apa - 0.1, t_jawab - 0.2, [("\u201cApa untuk ", INK), ("keluargamu?\u201d", GOLDT)]),
          (t_jawab - 0.1, T3 - 0.2, [("Umar: ", GOLDT), ("\u201cSebanyak itu juga\u201d", GRN)]),
          (T3 + 0.2, t_semua - 0.5, [("Kemudian ", INK), ("Abu Bakar datang", GOLDT)]), (t_semua - 0.4, t_bag2 - 0.2, [("Membawa ", INK), ("semua", GOLDT), (" miliknya", INK)]),
          (t_bag2 - 0.1, t_jawab2 - 0.2, [("Soalan ", INK), ("yang sama", GOLDT)]), (t_jawab2 - 0.1, t_allah - 0.2, [("\u201cAku tinggalkan ", INK), ("untuk mereka...\u201d", GOLDT)]),
          (T4 + 0.3, t_tidak - 0.3, [("Kata Umar: ", GOLDT), ("\u201cDemi Allah,", INK)]), (t_tidak - 0.2, t_dalam - 0.2, [("aku tidak akan dapat ", INK), ("mendahuluinya", GOLDT)]),
          (t_dalam - 0.1, t_hadis - 0.2, [("dalam apa-apa pun, ", INK), ("selama-lamanya\u201d", GOLDT)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Tirmizi", GOLDT)]),
          (t_kedua - 0.1, t_peng - 0.2, [("Dimakamkan ", INK), ("di sisi Rasulullah", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Berlumbalah ", GRN), ("dalam kebaikan", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Berlumbalah dalam kebaikan", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_semua + 0.9, 0.35]], "ticks": [t_sep + 0.5, t_seb, t_semua + 0.3], "riser_end": t_allah, "shimmer": t_allah, "pop": [t_follow, t_untuk]}))
