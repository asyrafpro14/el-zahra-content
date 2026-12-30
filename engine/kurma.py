# Sirah: ibu dan tiga biji kurma (Sahih Muslim 2630, riwayat Aisyah). Riwayat Bukhari 1418 (sebiji kurma) TIDAK dicampur.
# TANPA manusia: Rasulullah, Aisyah, si ibu dan dua anaknya TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok, laluan atau cahaya penanda).
# Yang bergerak hanya tiga biji kurma di atas pinggan. Syarat Zaid 30 Dis: kad "HR Muslim" tanpa nombor; pengajaran ialah rumusan, BUKAN sabda;
# rumah TIDAK dilabel sebagai rumah sesiapa; matan tidak menamakan tempat, jadi label hanya "Madinah (ilustrasi)" dan tiada ayat ziarah. Teks skrin ikut lafaz skrip.
from halaman import *
random.seed(2630)
SC = [["Seorang ibu membelah", "sebiji kurma", "untuk dua anaknya,", "dan dia sendiri tidak makan."],
      ["Kisah ini diceritakan oleh Aisyah.", "Seorang wanita miskin", "datang kepadanya,", "membawa dua anak perempuannya.", "Aisyah memberinya", "tiga biji kurma."],
      ["Si ibu memberi", "setiap anak sebiji.", "Sebiji lagi diangkat", "ke mulutnya untuk dimakan.", "Tetapi kedua-dua anaknya", "meminta kurma itu.", "Lalu dia membelahnya,", "untuk mereka berdua."],
      ["Aisyah kagum,", "lalu menceritakannya", "kepada Rasulullah.", "Sabda Baginda:", "Allah telah mewajibkan", "syurga untuknya", "kerana perbuatan itu,", "atau membebaskannya", "daripada neraka."],
      ["Hadis riwayat Muslim.", "Pengajarannya: kasih kepada", "anak perempuan besar nilainya.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-ibu-dan-tiga-biji-kurma.json")); T1, T2, T3, T4, T5 = S.TS
t_sebiji0 = S.t("sebiji"); t_untuk0 = S.t("untuk"); t_dan0 = S.t("dan")
t_seorang = S.t("Seorang", 1); t_datang = S.t("datang", 1); t_bawa = S.t("membawa", 1); t_beri = S.t("Aisyah", 1, 1); t_tiga = S.t("tiga", 1)
t_setiap = S.t("setiap", 2); t_lagi = S.t("Sebiji", 2); t_mulut = S.t("ke", 2); t_tetapi = S.t("Tetapi", 2); t_minta = S.t("meminta", 2); t_lalu = S.t("Lalu", 2); t_belah = S.t("membelahnya", 2); t_berdua = S.t("untuk", 2, 1)
t_cerita = S.t("lalu", 3); t_sabda = S.t("Sabda", 3); t_allah = S.t("Allah", 3); t_syurga = S.t("syurga", 3); t_kerana = S.t("kerana", 3); t_atau = S.t("atau", 3); t_neraka = S.t("daripada", 3)
t_peng = S.t("Pengajarannya", 4); t_anak = S.t("anak", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.0); ZH = hgt(*HS) - 0.05
MT = (HS[0] - 0.4, HS[1] + 2.0)        # hamparan di halaman
DATE, DATE2, FLESH = (98, 56, 36), (122, 72, 44), (206, 160, 96)
def build(): return base_scene(hgt, col, palms=64, houses=100, hole=8.0, clear=[(HS[0], HS[1] + 0.9, 3.4)])
def date(d, x, y, z, v, rot=0.3):
    d.box(x, y, z, 0.2 * v, 0.1 * v, 0.09 * v, DATE, top=DATE2, rot=rot)
def plate(d, x, y, z, v):
    d.pyramid(x, y, z + 0.03, 0.46 * v, 0.02, (176, 132, 70), n=10, ds=True)
def dates(d, t, v):
    # Pembukaan (hook): sebiji kurma terbelah dua. Kisah: tiga biji muncul ketika "tiga biji kurma"; dua bergerak ke kiri dan kanan ketika "setiap anak sebiji";
    # yang ketiga terangkat ketika "diangkat", turun ketika "meminta", dan terbelah dua ketika "membelahnya".
    x, y = MT; z = ZH + 0.06
    plate(d, x, y, ZH + 0.01, v)
    if t < T2:
        sp = 0.19 * smooth((t - t_sebiji0) / 1.2) * v
        if sp < 0.01: date(d, x, y, z, v)
        else:
            for sg in (-1, 1):
                d.box(x + sg * (0.05 * v + sp), y, z, 0.1 * v, 0.1 * v, 0.09 * v, DATE, top=FLESH, rot=0.3)
        return
    a = smooth((t - t_tiga) / 0.7) * v
    if a <= 0.03: return
    g = smooth((t - t_setiap) / 1.6)                    # dua biji ke kiri dan kanan
    date(d, x - 0.2 - 0.62 * g, y - 0.12 + 0.05 * g, z - 0.04 * g, a, rot=0.5)
    date(d, x + 0.2 + 0.62 * g, y - 0.12 + 0.05 * g, z - 0.04 * g, a, rot=-0.4)
    up = smooth((t - t_lagi) / 1.2) * (1 - smooth((t - t_minta) / 1.0))
    sp = 0.2 * smooth((t - t_belah) / 1.0)
    z3 = z + 0.34 * up
    if sp < 0.01: date(d, x, y + 0.14, z3, a, rot=0.0)
    else:
        for sg in (-1, 1):
            d.box(x + sg * (0.05 + sp), y + 0.14, z3, 0.1 * a, 0.1 * a, 0.09 * a, DATE, top=FLESH)
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    house(d, hgt, HS, old); mat(d, MT[0], MT[1], ZH + 0.01, old)
    dates(d, t, old)
    return d, glows
MZ3 = (MT[0], MT[1], ZH + 0.12); HZ = (HS[0], HS[1] + 1.0, 0.6)
CL = (MT[0] - 1.25, MT[1] + 1.9, 1.05); CW = (MT[0] - 1.9, MT[1] + 2.9, 1.7)
K = [(0.0, CW, MZ3), (t_sebiji0, CL, MZ3), (T2 - 0.2, (MT[0] - 1.1, MT[1] + 1.7, 0.95), MZ3),
     (T2 + 1.6, (-14, 20, 10), (-2.5, 4, 0.8)), (t_seorang, (-12, 18, 8.5), (-3, 5, 0.8)),
     (t_datang + 1.2, (HS[0] - 4.6, HS[1] + 8.4, 4.4), HZ), (t_beri - 0.2, (HS[0] - 3.6, HS[1] + 7.2, 3.2), HZ),
     (t_tiga + 0.4, CW, MZ3), (T3 - 0.2, CL, MZ3),
     (t_setiap + 1.4, (MT[0] - 1.6, MT[1] + 2.3, 1.3), MZ3), (t_lagi + 0.8, CL, (MT[0], MT[1], ZH + 0.3)),
     (t_minta, (MT[0] - 1.4, MT[1] + 2.1, 1.2), MZ3), (t_belah + 0.8, (MT[0] - 1.0, MT[1] + 1.6, 0.9), MZ3), (T4 - 0.2, CL, MZ3),
     (T4 + 1.6, (HS[0] - 4.8, HS[1] + 8.6, 4.6), HZ), (t_sabda, (HS[0] - 5.6, HS[1] + 9.6, 5.6), HZ),
     (t_allah + 1.6, (-10, 13, 6.4), (-1.5, 2.5, 0.8)), (t_atau, (-9, 11.5, 5.8), (-1, 2, 0.7)), (T5 - 0.3, (-9.5, 12, 6.5), (0, 0, 0.6)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dusk"]
    if t < T4: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < T5: return pmix("day", "dawn", (t - T4) / 3.0)
    return PAL["day"]
Q0, Q1 = "\u201c", "\u201d"
run(dict(S=S, tag="km", out=os.environ.get("OUT", "kurma.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Sebiji kurma, ", INK), ("dibelah dua", GOLDT)], 330), (t_dan0 - 0.1, [("Dia sendiri ", INK), ("tidak makan", GOLDT)], 462)],
    labels=[("Madinah", "ilustrasi", (HS[0], HS[1], 1.6), t_datang + 1.0, t_beri + 0.3, INK),
            ("Tiga biji kurma", None, (MT[0], MT[1], ZH + 0.3), t_tiga + 0.8, T3 - 0.2, GOLDT),
            ("Madinah", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_seorang - 0.2, [("Diceritakan oleh ", INK), ("Aisyah", GOLDT)]), (t_seorang - 0.1, t_datang - 0.2, [("Seorang ", INK), ("wanita miskin", GOLDT)]),
          (t_datang - 0.1, t_bawa - 0.2, [("datang ", INK), ("kepadanya", GOLDT)]), (t_bawa - 0.1, t_beri - 0.2, [("membawa ", INK), ("dua anak perempuannya", GOLDT)]),
          (t_beri - 0.1, T3 - 0.2, [("Aisyah memberinya ", INK), ("tiga biji kurma", GOLDT)]),
          (T3 + 0.1, t_lagi - 0.2, [("Setiap anak ", INK), ("sebiji", GOLDT)]), (t_lagi - 0.1, t_mulut - 0.2, [("Sebiji lagi ", GOLDT), ("diangkat", INK)]),
          (t_mulut - 0.1, t_tetapi - 0.2, [("ke mulutnya ", INK), ("untuk dimakan", GOLDT)]), (t_tetapi - 0.1, t_lalu - 0.2, [("Kedua-dua anaknya ", INK), ("meminta kurma itu", GOLDT)]),
          (t_lalu - 0.1, t_berdua - 0.2, [("Lalu dia ", INK), ("membelahnya", GOLDT)]), (t_berdua - 0.1, T4 - 0.2, [("untuk ", INK), ("mereka berdua", GOLDT)]),
          (T4 + 0.1, t_cerita - 0.2, [("Aisyah ", GOLDT), ("kagum", INK)]), (t_cerita - 0.1, t_sabda - 0.2, [("Menceritakannya kepada ", INK), ("Rasulullah", GOLDT)]),
          (t_allah - 0.1, t_syurga - 0.2, [(Q0 + "Allah telah ", INK), ("mewajibkan", GOLDT)]), (t_syurga - 0.1, t_kerana - 0.2, [("syurga ", GOLDT), ("untuknya", INK)]),
          (t_kerana - 0.1, t_atau - 0.2, [("kerana ", INK), ("perbuatan itu,", GOLDT)]), (t_atau - 0.1, t_neraka - 0.2, [("atau ", INK), ("membebaskannya", GOLDT)]),
          (t_neraka - 0.1, T5 - 0.2, [("daripada ", INK), ("neraka" + Q1, GOLDT)]),
          (T5 + 0.2, t_peng - 0.2, [("HR ", INK), ("Muslim", GOLDT)]), (t_peng + 0.2, t_anak - 0.1, [("Pengajarannya: ", INK), ("kasih kepada", GRN)]), (t_anak, t_follow - 0.2, [("anak perempuan ", GRN), ("besar nilainya", INK)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Kasih kepada anak perempuan besar nilainya", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_belah, 0.25]], "ticks": [t_tiga, t_setiap, t_lagi], "riser_end": t_allah, "shimmer": t_allah, "pop": [t_follow, t_untuk]}))
