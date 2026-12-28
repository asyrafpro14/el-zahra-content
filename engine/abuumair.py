# Sirah: Abu Umair dan burung kecilnya (Abu Dawud 4969; sapaan itu juga dalam Bukhari 6203 dan Muslim 2150).
# TANPA manusia: Rasulullah, Anas, Abu Umair dan keluarga TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok, laluan atau cahaya penanda bagi sesiapa).
# Syarat Zaid 27 Dis: label tempat hanya "Madinah (ilustrasi)"; rumah TIDAK dilabel sebagai rumah sesiapa; babak kisah TIDAK dilabel "Masjid Nabawi";
# burung mati TIDAK dilukis (selepas "mati" hanya tembok kosong); jenis burung tidak dinamakan; kad sumber tanpa nombor hadis; kematian burung disandarkan
# kepada Abu Dawud sahaja, "Bukhari dan Muslim" hanya untuk sapaan. Teks skrin ikut lafaz skrip sahaja.
# Orientasi: +y utara, +x timur. Kedudukan rumah dan pokok ialah ilustrasi; tiada dakwaan lokasi.
from madlib import *
random.seed(4969)
SC = [["Seorang kanak-kanak di Madinah", "kehilangan burung kecilnya."],
      ["Namanya Abu Umair,", "adik kepada Anas bin Malik.", "Dia ada seekor burung kecil,", "teman bermainnya.", "Rasulullah biasa datang", "menziarahi keluarga mereka."],
      ["Suatu hari,", "burung itu mati,", "dan Baginda melihat Abu Umair bersedih.", "Baginda bertanya:", "kenapa dengannya?", "Jawab mereka:", "burungnya mati.",
       "Baginda menyapanya:", "wahai Abu Umair,", "apa yang terjadi", "kepada burung kecil itu?"],
      ["Hadis riwayat Abu Dawud.", "Sapaan itu juga", "dalam Bukhari dan Muslim.", "Kata Anas:", "Rasulullah ialah manusia", "yang paling baik akhlaknya."],
      ["Di Madinah hari ini,", "anda berjalan di kota yang sama.", "Pengajarannya: ambil berat", "perasaan anak kecil.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-abu-umair-burung-kecil.json")); T1, T2, T3, T4, T5 = S.TS
t_hilang = S.t("kehilangan")
t_adik = S.t("adik", 1); t_dia = S.t("Dia", 1); t_teman = S.t("teman", 1); t_rasul = S.t("Rasulullah", 1); t_ziarah = S.t("menziarahi", 1)
t_mati = S.t("mati", 2); t_dan = S.t("dan", 2); t_sedih = S.t("bersedih", 2); t_tanya = S.t("bertanya", 2); t_jawab = S.t("Jawab", 2); t_sapa = S.t("menyapanya", 2)
t_wahai = S.t("wahai", 2); t_apa = S.t("apa", 2)
t_sapaan = S.t("Sapaan", 3); t_kata = S.t("Kata", 3); t_ras3 = S.t("Rasulullah", 3); t_paling = S.t("paling", 3)
t_di = S.t("Di", 4); t_anda = S.t("anda", 4); t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.0)                      # sebuah rumah di Madinah (ilustrasi; bukan rumah sesiapa yang dinamakan)
ZH = hgt(*HS) - 0.05
TR = (HS[0] - 1.2, HS[1] + 3.4)       # tengah tembok halaman utara (tempat burung bertenggek)
ZT = ZH + 0.42                        # atas tembok
PERCH = [(TR[0] + 0.42, TR[1], ZT + 0.01), (TR[0] - 0.42, TR[1], ZT + 0.01)]   # dua tempat di atas tembok
SH = (HS[0] - 1.2, HS[1] + 1.9)       # pokok renek di halaman
def build(): return base_scene(hgt, col, palms=64, houses=100, hole=8.0, clear=[(HS[0], HS[1] + 0.9, 3.4), (-2.6, 4.4, 1.2)])
def house(d, v):
    x, y = HS; z = hgt(x, y) - 0.05
    d.box(x, y, z, 2.0, 1.6, 1.0 * v, MUD, top=MUDT)
    d.box(x + 0.35, y + 0.81, z + 0.05, 0.36, 0.05, 0.6 * v, (70, 50, 38))                    # pintu (utara)
    d.box(x - 0.5, y + 0.81, z + 0.5 * v, 0.3, 0.05, 0.24 * v, (60, 44, 36))                 # tingkap
    for k in range(5): d.box(x - 0.8 + 0.4 * k, y, z + 1.0 * v, 0.1, 1.7, 0.05, TRUNK)        # alang bumbung
    w = 0.14; hh = 0.42 * v                                                                    # tembok halaman rendah, bukaan di utara
    d.box(x - 1.9, y + 1.6, z, w, 3.6, hh, MUD, top=MUDT); d.box(x + 1.9, y + 1.6, z, w, 3.6, hh, MUD, top=MUDT)
    d.box(x - 1.2, y + 3.4, z, 1.4 + w, w, hh, MUD, top=MUDT); d.box(x + 1.2, y + 3.4, z, 1.4 + w, w, hh, MUD, top=MUDT)
    d.box(x + 1.2, y + 1.5, z + 0.04, 0.5, 0.5, 0.3 * v, (168, 120, 84), top=(190, 140, 100))  # tempayan
def tree(d, v):
    x, y = SH; z = hgt(x, y)
    d.box(x, y, z, 0.12, 0.12, 0.4 * v, TRUNK)
    for k, (ox, oy, r, h) in enumerate([(0, 0, 0.62, 0.34), (0.3, 0.14, 0.46, 0.3), (-0.28, -0.12, 0.48, 0.32)]):
        d.pyramid(x + ox, y + oy, z + (0.3 + 0.07 * k) * v, r * v, h * v, (92 + 8 * k, 136 + 6 * k, 76), n=6)
def bird(d, x, y, z, face, v, flap):
    # burung kecil low-poly (jenis tidak ditentukan): badan, kepala, paruh, ekor, sayap
    if v <= 0.03: return
    ca, sa = math.cos(face), math.sin(face); B, B2 = (150, 112, 82), (206, 178, 140)
    d.box(x, y, z, 0.2 * v, 0.12 * v, 0.11 * v, B, top=B2, rot=face)
    hx, hy = x + 0.1 * v * ca, y + 0.1 * v * sa
    d.box(hx, hy, z + 0.08 * v, 0.1 * v, 0.1 * v, 0.1 * v, B2, top=B, rot=face)
    d.box(hx + 0.07 * v * ca, hy + 0.07 * v * sa, z + 0.11 * v, 0.06 * v, 0.03 * v, 0.03 * v, (226, 150, 60), rot=face)
    tx, ty = x - 0.1 * v * ca, y - 0.1 * v * sa
    d.tri((tx + 0.04 * v * sa, ty - 0.04 * v * ca, z + 0.09 * v), (tx - 0.04 * v * sa, ty + 0.04 * v * ca, z + 0.09 * v), (tx - 0.15 * v * ca, ty - 0.15 * v * sa, z + 0.15 * v), (110, 82, 62), ds=True)
    for sg in (-1, 1):
        wx, wy = x + sg * 0.06 * v * -sa, y + sg * 0.06 * v * ca
        d.tri((wx + 0.06 * v * ca, wy + 0.06 * v * sa, z + 0.1 * v), (wx - 0.07 * v * ca, wy - 0.07 * v * sa, z + 0.1 * v),
              (wx + sg * 0.16 * v * -sa * (0.3 + flap), wy + sg * 0.16 * v * ca * (0.3 + flap), z + (0.06 + 0.16 * flap) * v), (120, 90, 66), ds=True)
HOPS = [t_dia + 0.5 + 1.05 * k for k in range(12)]   # lompatan di atas tembok sehingga "Suatu hari"
def bird_state(t):
    # pulangkan (x, y, z, arah, lompatan 0..1) ; burung hanya wujud sebelum "mati"
    n = sum(1 for h in HOPS if h + 0.42 <= t and h < T3 - 0.3); a = PERCH[n % 2]; cur = [h for h in HOPS if h <= t < h + 0.42 and h < T3 - 0.3]
    if cur:
        u = (t - cur[0]) / 0.42; b = PERCH[(n + 1) % 2]; e = smooth(u)
        return lerp(a[0], b[0], e), lerp(a[1], b[1], e), lerp(a[2], b[2], e) + 0.3 * math.sin(3.1416 * u), (0.0 if b[0] > a[0] else 3.1416), math.sin(3.1416 * u)
    bob = 0.012 * abs(math.sin(t * 5.0)); return a[0], a[1], a[2] + bob, (3.1416 if n % 2 == 0 else 0.0) + 0.35 * math.sin(t * 1.7), 0.0
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    house(d, old); tree(d, old)
    if t < t_mati + 0.4:
        x, y, z, face, flap = bird_state(t); bird(d, x, y, z, face, 1.7 * (1 - smooth((t - t_mati) / 0.35)), flap)   # selepas "mati": tiada burung, hanya tembok kosong
    return d, glows
TZ = (TR[0], TR[1], ZT + 0.2); HZ = (HS[0], HS[1] + 1.0, 0.6)
K = [(0.0, (TR[0] - 2.6, TR[1] + 3.8, 1.55), TZ), (T2 - 0.2, (TR[0] - 2.2, TR[1] + 3.2, 1.25), TZ),
     (T2 + 1.5, (HS[0] - 6.5, HS[1] + 10.5, 6.5), HZ), (t_adik + 1.0, (HS[0] - 5.6, HS[1] + 9.4, 5.6), HZ),
     (t_dia + 1.2, (TR[0] - 1.7, TR[1] + 2.7, 1.05), TZ), (t_teman + 1.0, (TR[0] - 1.3, TR[1] + 2.5, 0.85), TZ),
     (t_rasul + 1.4, (HS[0] - 4.6, HS[1] + 8.6, 4.4), HZ), (T3 - 0.2, (HS[0] - 4.0, HS[1] + 8.0, 4.0), HZ),
     (T3 + 1.2, (TR[0] - 1.5, TR[1] + 2.6, 0.95), TZ), (t_mati + 0.6, (TR[0] - 1.4, TR[1] + 2.5, 0.90), TZ), (t_sedih, (TR[0] - 1.9, TR[1] + 3.1, 1.15), TZ),
     (t_tanya + 1.0, (HS[0] - 3.6, HS[1] + 7.4, 3.4), HZ), (t_jawab + 1.0, (HS[0] - 3.2, HS[1] + 7.0, 3.1), HZ),
     (t_wahai + 0.6, (TR[0] - 1.6, TR[1] + 2.8, 1.00), TZ), (T4 - 0.2, (TR[0] - 1.3, TR[1] + 2.4, 0.85), TZ),
     (T4 + 1.6, (HS[0] - 5.0, HS[1] + 9.0, 5.0), HZ), (t_kata, (HS[0] - 6.0, HS[1] + 10.0, 6.0), HZ), (T5 - 0.3, (HS[0] - 7.5, HS[1] + 11.5, 7.5), HZ),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dawn"]
    if t < T3: return pmix("dawn", "day", (t - T2) / 2.0)
    if t < t_wahai: return pmix("day", "dusk", (t - t_mati + 0.2) / 1.6)
    if t < T5: return pmix("dusk", "dawn", (t - t_wahai) / 2.0)
    return pmix("dawn", "day", (t - T5) / 1.2)
Q0, Q1 = "\u201c", "\u201d"
run(dict(S=S, tag="aum", out=os.environ.get("OUT", "abuumair.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Seorang ", INK), ("kanak-kanak ", GOLDT), ("di Madinah", INK)], 330), (t_hilang - 0.1, [("Kehilangan ", REDT), ("burung kecilnya", INK)], 462)],
    labels=[("Madinah", "ilustrasi", (HS[0], HS[1], 1.6), T2 + 1.2, t_dia, INK),
            ("Burung kecil", None, lambda t: (bird_state(t)[0], bird_state(t)[1], bird_state(t)[2] + 0.3), t_dia + 1.4, t_rasul - 0.3, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_di + 0.8, 999, GOLDT)],
    caps=[(T2 + 0.2, t_adik - 0.2, [("Namanya ", INK), ("Abu Umair", GOLDT)]), (t_adik - 0.1, t_dia - 0.2, [("Adik kepada ", INK), ("Anas bin Malik", GOLDT)]),
          (t_dia - 0.1, t_rasul - 0.2, [("Burung kecil, ", GOLDT), ("teman bermainnya", INK)]), (t_rasul - 0.1, T3 - 0.2, [("Rasulullah ", GOLDT), ("biasa datang menziarahi", INK)]),
          (T3 + 0.2, t_dan - 0.2, [("Burung itu ", INK), ("mati", REDT)]), (t_dan - 0.1, t_tanya - 0.2, [("Abu Umair ", GOLDT), ("bersedih", INK)]),
          (t_tanya - 0.1, t_jawab - 0.2, [(Q0 + "Kenapa ", INK), ("dengannya?" + Q1, GOLDT)]), (t_jawab - 0.1, t_sapa - 0.2, [(Q0 + "Burungnya ", INK), ("mati" + Q1, REDT)]),
          (t_sapa - 0.1, t_apa - 0.2, [(Q0 + "Wahai ", INK), ("Abu Umair," + Q1, GOLDT)]), (t_apa - 0.1, T4 - 0.2, [(Q0 + "Apa yang terjadi kepada ", INK), ("burung kecil itu?" + Q1, GOLDT)]),
          (T4 + 0.2, t_sapaan - 0.2, [("HR ", INK), ("Abu Dawud", GOLDT)]), (t_sapaan - 0.1, t_kata - 0.2, [("Sapaan itu juga: ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_kata - 0.1, T5 - 0.2, [("Manusia yang ", INK), ("paling baik akhlaknya", GOLDT)]),
          (t_anda - 0.1, t_peng - 0.2, [("Kota ", INK), ("yang sama", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Ambil berat ", GRN), ("perasaan anak kecil", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Ambil berat perasaan anak kecil", white=[t_di - 0.4],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_mati, 0.3]], "ticks": [h for h in HOPS if h < T3 - 0.3][:8], "riser_end": t_mati, "shimmer": t_wahai, "pop": [t_follow, t_untuk]}))
