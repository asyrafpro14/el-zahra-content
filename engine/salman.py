# Sirah: Salman dan Abu Darda (Sahih al-Bukhari 1968, riwayat Bukhari SAHAJA).
# TANPA manusia: Rasulullah, Salman, Abu Darda dan keluarga TIDAK digambarkan dalam apa-apa bentuk (tiada susuk, bayang, blok, laluan atau cahaya penanda).
# Syarat Zaid 29 Dis: hook "menyuruh saudaranya tidur ketika dia bangun solat malam"; "mereka berdua solat" (bukan "bersama"); kad "HR Bukhari" tanpa nombor;
# jangan sentuh hukum membatalkan puasa sunat; rumah TIDAK dilabel sebagai rumah sesiapa; label tempat "Madinah (ilustrasi)". Teks skrin ikut lafaz skrip.
from halaman import *
random.seed(1968)
SC = [["Seorang sahabat menyuruh", "saudaranya tidur", "ketika dia bangun solat malam."],
      ["Rasulullah mempersaudarakan", "Salman dengan Abu Darda.", "Suatu hari,", "Salman menziarahinya.", "Abu Darda menghidangkan makanan,", "tetapi dia sendiri berpuasa.",
       "Kata Salman:", "aku tidak akan makan", "sehingga engkau makan.", "Lalu Abu Darda makan."],
      ["Pada malamnya,", "Abu Darda bangun untuk solat.", "Kata Salman:", "tidurlah.", "Di hujung malam,", "barulah mereka berdua solat."],
      ["Kata Salman:", "Tuhanmu ada hak ke atasmu,", "dirimu ada hak ke atasmu,", "keluargamu ada hak ke atasmu.", "Berilah setiap yang berhak", "akan haknya.", "Sabda Rasulullah:", "benar kata Salman."],
      ["Hadis riwayat Bukhari.", "Pengajarannya: ibadah perlu seimbang.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-salman-dan-abu-darda.json")); T1, T2, T3, T4, T5 = S.TS
t_tidur0 = S.t("saudaranya"); t_ketika = S.t("ketika")
t_salman = S.t("Salman", 1); t_suatu = S.t("Suatu", 1); t_hidang = S.t("Abu", 1, 1); t_tetapi = S.t("tetapi", 1); t_kata1 = S.t("Kata", 1); t_aku = S.t("aku", 1); t_sehingga = S.t("sehingga", 1); t_lalu = S.t("Lalu", 1)
t_bangun = S.t("Abu", 2); t_kata2 = S.t("Kata", 2); t_tidur = S.t("tidurlah", 2); t_hujung = S.t("Di", 2); t_baru = S.t("barulah", 2)
t_tuhan = S.t("Tuhanmu", 3); t_diri = S.t("dirimu", 3); t_kel = S.t("keluargamu", 3); t_beri = S.t("Berilah", 3); t_sabda = S.t("Sabda", 3); t_benar = S.t("benar", 3)
t_peng = S.t("Pengajarannya", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt, col = mk_terrain()
HS = (-5.6, 7.0); ZH = hgt(*HS) - 0.05
MT = (HS[0] - 0.4, HS[1] + 2.0)        # hamparan di halaman
LP = (HS[0] + 0.9, HS[1] + 2.3)        # pelita
def build(): return base_scene(hgt, col, palms=64, houses=100, hole=8.0, clear=[(HS[0], HS[1] + 0.9, 3.4)])
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old <= 0.03: return d, glows
    house(d, hgt, HS, old); mat(d, MT[0], MT[1], ZH + 0.01, old)
    fv = smooth((t - t_hidang) / 0.6) * (1 - smooth((t - (T3 - 0.4)) / 0.5))      # hidangan muncul ketika "menghidangkan", dialih sebelum malam
    if fv > 0.03: food(d, MT[0], MT[1], ZH + 0.04, fv * old)
    on = smooth((t - (T3 - 0.2)) / 0.8) * (1 - smooth((t - t_baru) / 1.5))        # pelita menyala pada waktu malam sahaja
    lamp(d, glows, LP[0], LP[1], ZH + 0.01, t, on, old)
    return d, glows
MZ3 = (MT[0], MT[1], ZH + 0.15); HZ = (HS[0], HS[1] + 1.0, 0.6); LZ = (LP[0] - 0.4, LP[1], ZH + 0.3)
K = [(0.0, (HS[0] - 6.0, HS[1] + 10.0, 6.0), HZ), (T2 - 0.2, (HS[0] - 5.0, HS[1] + 9.0, 5.0), HZ),
     (T2 + 1.6, (-14, 20, 10), (-2.5, 4, 0.8)), (t_suatu, (-12, 18, 8.5), (-3, 5, 0.8)),
     (t_suatu + 1.6, (HS[0] - 4.4, HS[1] + 8.2, 4.2), HZ), (t_hidang, (HS[0] - 3.6, HS[1] + 7.2, 3.2), HZ),
     (t_hidang + 1.5, (MT[0] - 1.7, MT[1] + 2.6, 1.5), MZ3), (t_kata1, (MT[0] - 1.3, MT[1] + 2.2, 1.2), MZ3), (T3 - 0.3, (MT[0] - 1.9, MT[1] + 2.9, 1.7), MZ3),
     (T3 + 1.6, (HS[0] - 4.8, HS[1] + 8.6, 4.6), HZ), (t_kata2, (HS[0] - 3.8, HS[1] + 7.6, 3.6), HZ),
     (t_tidur + 1.0, (LP[0] - 2.0, LP[1] + 2.8, 1.5), LZ), (t_hujung, (LP[0] - 1.7, LP[1] + 2.5, 1.3), LZ),
     (t_baru + 1.2, (HS[0] - 5.2, HS[1] + 9.2, 5.2), HZ), (T4 - 0.2, (HS[0] - 5.8, HS[1] + 9.8, 5.8), HZ),
     (t_tuhan + 1.5, (HS[0] - 4.2, HS[1] + 8.0, 4.0), HZ), (t_beri, (HS[0] - 3.4, HS[1] + 7.0, 3.2), HZ),
     (t_sabda + 1.4, (-8.5, 10.5, 5.4), (0, 0, 0.6)), (T5 - 0.3, (-9.5, 12, 6.5), (0, 0, 0.6)),
     (T5 + 1.4, (-20, 27, 17), (0, 0, 1.6)), (t_follow, (-22, 24, 17), (0, 0, 1.8)), (S.END, (-24, 21, 18), (0, 0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["dusk"]
    if t < t_lalu: return pmix("dusk", "day", (t - T2) / 1.5)
    if t < T3 + 1.2: return pmix("day", "night", (t - (T3 - 1.0)) / 2.0)
    if t < t_hujung: return PAL["night"]
    if t < T4: return pmix("night", "dawn", (t - t_hujung) / 2.6)
    if t < T5: return pmix("dawn", "day", (t - T4) / 3.0)
    return PAL["day"]
Q0, Q1 = "\u201c", "\u201d"
run(dict(S=S, tag="sm", out=os.environ.get("OUT", "salman.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Menyuruh saudaranya ", INK), ("tidur", GOLDT)], 330), (t_ketika - 0.1, [("ketika dia bangun ", INK), ("solat malam", GOLDT)], 462)],
    labels=[("Madinah", "ilustrasi", (HS[0], HS[1], 1.6), t_suatu + 1.2, t_hidang, INK),
            ("Hidangan", None, (MT[0], MT[1], ZH + 0.3), t_hidang + 1.6, t_kata1 - 0.3, GOLDT),
            ("Masjid Nabawi", "hari ini", (0, 0, 6.6), T5 + 1.2, 999, GOLDT)],
    caps=[(T2 + 0.2, t_salman - 0.2, [("Rasulullah ", GOLDT), ("mempersaudarakan", INK)]), (t_salman - 0.1, t_suatu - 0.2, [("Salman ", GOLDT), ("dengan ", INK), ("Abu Darda", GOLDT)]),
          (t_suatu - 0.1, t_hidang - 0.2, [("Salman ", GOLDT), ("menziarahinya", INK)]), (t_hidang - 0.1, t_tetapi - 0.2, [("Abu Darda ", GOLDT), ("menghidangkan makanan", INK)]),
          (t_tetapi - 0.1, t_kata1 - 0.2, [("Dia sendiri ", INK), ("berpuasa", GOLDT)]), (t_aku - 0.1, t_sehingga - 0.2, [(Q0 + "Aku tidak akan ", INK), ("makan", GOLDT)]), (t_sehingga - 0.1, t_lalu - 0.2, [("sehingga ", INK), ("engkau makan" + Q1, GOLDT)]),
          (t_lalu - 0.1, T3 - 0.2, [("Lalu Abu Darda ", INK), ("makan", GOLDT)]),
          (T3 + 0.2, t_bangun - 0.2, [("Pada ", INK), ("malamnya", GOLDT)]), (t_bangun - 0.1, t_kata2 - 0.2, [("Abu Darda ", GOLDT), ("bangun untuk solat", INK)]),
          (t_kata2 - 0.1, t_hujung - 0.2, [("Salman: ", GOLDT), (Q0 + "Tidurlah" + Q1, INK)]), (t_hujung - 0.1, t_baru - 0.2, [("Di ", INK), ("hujung malam", GOLDT)]),
          (t_baru - 0.1, T4 - 0.2, [("Barulah mereka berdua ", INK), ("solat", GOLDT)]),
          (t_tuhan - 0.1, t_diri - 0.2, [(Q0 + "Tuhanmu ", GOLDT), ("ada hak ke atasmu,", INK)]), (t_diri - 0.1, t_kel - 0.2, [("dirimu ", GOLDT), ("ada hak ke atasmu,", INK)]),
          (t_kel - 0.1, t_beri - 0.2, [("keluargamu ", GOLDT), ("ada hak ke atasmu." + Q1, INK)]), (t_beri - 0.1, t_sabda - 0.2, [(Q0 + "Berilah setiap yang berhak ", INK), ("akan haknya" + Q1, GOLDT)]),
          (t_benar - 0.1, T5 - 0.2, [(Q0 + "Benar ", GOLDT), ("kata Salman" + Q1, INK)]),
          (T5 + 0.2, t_peng - 0.2, [("HR ", INK), ("Bukhari", GOLDT)]), (t_peng + 0.2, t_follow - 0.2, [("Ibadah perlu ", INK), ("seimbang", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Ibadah perlu seimbang", white=[T5 + 0.1],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_tidur, 0.25]], "ticks": [t_tuhan, t_diri, t_kel], "riser_end": t_benar, "shimmer": t_benar, "pop": [t_follow, t_untuk]}))
