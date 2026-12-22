# Sirah: Ka'ab bin Malik dan lima puluh malam (HR Bukhari 4418, Muslim 2769). TANPA manusia: Rasulullah, Ka'ab dan para sahabat TIDAK digambarkan
# dalam apa-apa bentuk (tiada susuk, bayang atau cahaya penanda). Rumah, pelita di tingkap, laluan bertitik, bukit dan gelang bunyi sahaja.
# Orientasi: +y utara, +x timur. Bukit Sala' diletakkan di barat laut masjid (ilustrasi, bukan skala; tiada jarak atau arah disebut dalam suara).
# Label hanya "tidak bercakap dengannya" (lafaz hadis); JANGAN guna "dipulaukan" atau "dihukum".
from madlib import *
random.seed(50)
SC = [["Lima puluh malam,", "tiada siapa bercakap dengannya."],
      ["Ka'ab bin Malik tidak menyertai Perang Tabuk,", "tanpa sebarang uzur.", "Apabila Rasulullah pulang ke Madinah,", "ramai yang datang memberi alasan.", "Ka'ab berterus terang:", "beliau tiada uzur."],
      ["Lalu kaum Muslimin dilarang bercakap dengannya,", "dan dua sahabat lain.", "Lima puluh malam berlalu.", "Bumi yang luas terasa sempit."],
      ["Selepas subuh pagi yang kelima puluh,", "terdengar laungan dari atas Bukit Sala':", "bergembiralah, wahai Ka'ab bin Malik!", "Taubat mereka diterima.", "Hadis riwayat Bukhari dan Muslim."],
      ["Bukit Sala' masih ada di Madinah hari ini.", "Pengajarannya: kata Ka'ab,", "Allah menyelamatkannya kerana berkata benar.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-kaab-bin-malik.json")); T1, T2, T3, T4, T5 = S.TS
t_tiada0 = S.t("tiada"); t_tidak = S.t("tidak", 1); t_tabuk = S.t("Tabuk", 1); t_tanpa = S.t("tanpa", 1); t_apabila = S.t("Apabila", 1); t_ramai = S.t("ramai", 1); t_terus = S.t("berterus", 1); t_beliau = S.t("beliau", 1)
t_lalu = S.t("Lalu", 2); t_dua = S.t("dua", 2); t_lima = S.t("Lima", 2); t_berlalu = S.t("berlalu", 2); t_bumi = S.t("Bumi", 2)
t_selepas = S.t("Selepas", 3); t_dengar = S.t("terdengar", 3); t_bukit = S.t("Bukit", 3); t_gembira = S.t("bergembiralah", 3); t_taubat = S.t("Taubat", 3); t_hadis = S.t("Hadis", 3)
t_masih = S.t("masih", 4); t_peng = S.t("Pengajarannya", 4); t_allah = S.t("Allah", 4); t_follow = S.t("Follow", 4); t_untuk = S.t("untuk", 4)
hgt0, col = mk_terrain()
SALA = (-13.0, 5.0); SH = 3.4
def hgt(x, y): return hgt0(x, y) + SH * math.exp(-(((x - SALA[0]) / 2.6) ** 2 + ((y - SALA[1]) / 3.1) ** 2)) * (1 + 0.12 * math.sin(x * 2.1) * math.cos(y * 1.7))
PEAK = (SALA[0], SALA[1], hgt(*SALA))
HS = (-5.2, 6.6)                      # rumah (ilustrasi)
NEI = [(HS[0] + dx, HS[1] + dy, random.uniform(0.9, 1.3), random.uniform(0.6, 0.85)) for dx, dy in [(-2.4, 0.6), (-1.6, 2.5), (0.5, 2.7), (2.3, 1.3), (2.5, -0.9), (0.9, -2.5), (-1.4, -2.3), (-3.3, -1.4), (3.9, 2.9), (-3.6, 3.0)]]
NORTH = [(0.6, 3.2), (1.4, 9.0), (0.2, 16.0), (-1.5, 24.0), (-2.5, 33.0)]   # laluan ke utara (arah Tabuk), bertitik
def build(): return base_scene(hgt, col, palms=60, houses=95, hole=8.0, clear=[(HS[0], HS[1], 5.6), (SALA[0], SALA[1], 5.0), (0.8, 9.0, 1.6), (0.4, 15.0, 1.6)])
def house(d, x, y, sx, h, lit, big=False):
    z = hgt(x, y) - 0.05; d.box(x, y, z, sx, sx * 0.9, h, MUD, top=MUDT)
    d.box(x - 0.1, y + sx * 0.45 + 0.01, z + h * 0.45, 0.2 if not big else 0.26, 0.03, 0.2 if not big else 0.26, (255, 206, 110) if lit else (58, 44, 40), emit=lit)   # tingkap menghadap utara (ke arah kamera)
    d.box(x - sx * 0.5 - 0.01, y, z + h * 0.45, 0.03, 0.2, 0.2, (255, 206, 110) if lit else (58, 44, 40), emit=lit)                                                   # tingkap barat
def nights(t): return int(round(1 + 49 * clamp((t - t_lalu) / max(1.0, t_bumi - 0.3 - t_lalu))))
def dynamic(t):
    d = Scene(); glows = []; old = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    masjid(d, old); modern(d, smooth((t - T5) / 0.9))
    if old > 0.03:
        house(d, HS[0], HS[1], 1.35, 0.95 * old, True, big=True)
        if t < T2 or T3 - 0.5 < t < T5: glows.append((HS[0] - 0.1, HS[1] + 0.7, hgt(*HS) + 0.45, 0.55 + 0.08 * math.sin(t * 5)))
        for k, (x, y, sx, h) in enumerate(NEI):
            off = t_lalu + 0.3 + k * max(0.25, (t_dua + 0.8 - t_lalu) / len(NEI))   # pelita jiran padam satu demi satu
            lit = (T2 - 0.5 < t < off) or t > t_taubat + 0.15 * k; house(d, x, y, sx, h * old, lit and t > T2 - 0.5)
        if T2 < t < T3 + 0.3: dots(d, NORTH, smooth((t - t_tidak) / max(1.2, t_tanpa - t_tidak)), hgt, step=0.7, size=0.2)
    if t_dengar - 0.2 < t < T5 - 0.2:   # gelang bunyi merebak dari puncak bukit (tiada susuk di puncak)
        for k in range(4):
            ph = ((t - t_dengar) * 0.55 + k / 4.0) % 1.0; r = 0.6 + 9.5 * ph; a_ = (1 - ph)
            if a_ < 0.08: continue
            for j in range(40):
                an = 6.283 * j / 40; x, y = PEAK[0] + r * math.cos(an), PEAK[1] + r * math.sin(an)
                d.box(x, y, max(hgt(x, y), 0) + 0.25 + 1.6 * (1 - ph), 0.22 * a_ + 0.05, 0.07, 0.05, (255, 222, 140), emit=True, rot=an + 1.571)
        glows.append((PEAK[0], PEAK[1], PEAK[2] + 0.3, 0.9 + 0.15 * math.sin(t * 6)))
    return d, glows
HZ = (HS[0], HS[1], 0.4); PT = (PEAK[0], PEAK[1], PEAK[2] * 0.7)
K = [(0.0, (HS[0] - 3.4, HS[1] + 5.6, 2.4), HZ), (T2 - 0.2, (HS[0] - 2.9, HS[1] + 5.0, 2.1), HZ),
     (T2 + 1.4, (-9, 30, 19), (0, 9, 0)), (t_tanpa, (-8, 33, 20), (0, 11, 0)), (t_apabila + 1.2, (-7.5, 10.5, 6.2), (0, 0.4, 0.3)), (t_ramai + 1.5, (-6.6, 9.2, 5.2), (0, 0.4, 0.3)),
     (t_terus + 0.9, (HS[0] - 3.6, HS[1] + 5.4, 2.8), HZ), (T3 - 0.2, (HS[0] - 3.2, HS[1] + 5.0, 2.5), HZ),
     (t_lalu + 1.5, (HS[0] - 5.5, HS[1] + 9.5, 7.5), HZ), (t_lima, (HS[0] - 6.5, HS[1] + 10.5, 8.5), HZ), (t_bumi + 1.2, (HS[0] - 3.0, HS[1] + 4.6, 2.3), HZ), (T4 - 0.2, (HS[0] - 2.7, HS[1] + 4.2, 2.1), HZ),
     (t_dengar + 0.8, (SALA[0] + 3.5, SALA[1] + 13.5, 6.5), PT), (t_gembira, (SALA[0] + 5.0, SALA[1] + 12.5, 6.0), PT), (t_taubat + 0.8, (-11.5, 21.0, 11.5), (-8.0, 5.6, 0.6)), (T5 - 0.3, (-10.5, 20.0, 11.0), (-8.0, 5.6, 0.6)),
     (T5 + 1.5, (-27, 21, 16), (-6.5, 2.5, 1.6)), (t_peng, (-28, 19, 16), (-6.5, 2.5, 1.8)), (t_follow, (-26, 21, 17), (-5.5, 2.0, 1.8)), (S.END, (-27, 19, 18), (-5.5, 2.0, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return PAL["night"]
    if t < t_apabila + 3: return pmix("night", "day", (t - T2) / 1.2)
    if t < T3: return pmix("day", "dusk", (t - t_terus) / 2.0)
    if t < t_bumi: return pmix("dusk", "night", 0.5 - 0.5 * math.cos((t - T3) * 2.4)) if t > T3 + 0.6 else pmix("dusk", "night", (t - T3) / 0.6 * 0.0)
    if t < T4: return pmix("dusk", "night", (t - t_bumi) / 1.0)
    if t < T5: return pmix("night", "dawn", (t - T4) / 2.5)
    return pmix("dawn", "day", (t - T5) / 1.2)
def overlay(base, d, t, proj):
    if t_lalu + 0.3 < t < T4 - 0.1:
        a = clamp((t - t_lalu - 0.3) / 0.3) * clamp((T4 - 0.1 - t) / 0.3); n = nights(t)
        paste(base, pill((("Malam ", INK), (str(n), GOLDT)), 64, pad=(50, 28)), W / 2, 520, a, 1.0 + (0.06 if n < 50 and int(t * 12) % 2 == 0 else 0.0))
run(dict(S=S, tag="kab", out=os.environ.get("OUT", "kaab.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062, overlay=overlay,
    hook=[(0.1, [("50 ", GOLDT), ("malam", INK)], 330), (t_tiada0 - 0.1, [("Tiada siapa ", INK), ("bercakap dengannya", GOLDT)], 462)],
    labels=[("Ke Tabuk", "arah utara", (0.2, 16.0, 0.4), t_tabuk - 0.2, t_apabila - 0.3, INK), ("Madinah", None, (0, 0, 1.4), T2 + 1.0, t_tanpa, INK),
            ("Masjid Nabawi", "zaman Rasulullah", (0, 0, 1.3), t_apabila + 1.0, t_terus - 0.2, GOLDT),
            ("Bukit Sala'", None, (PEAK[0], PEAK[1], PEAK[2] + 0.5), t_bukit - 0.2, T5 - 0.4, GOLDT),
            ("Bukit Sala'", "hari ini", (PEAK[0], PEAK[1], PEAK[2] + 0.5), t_masih - 0.6, t_follow - 0.3, GOLDT), ("Masjid Nabawi", "hari ini", (0, 0, 6.6), t_masih + 0.6, 999, GOLDT)],
    caps=[(T2 + 0.2, t_tabuk - 0.3, [("Ka'ab ", GOLDT), ("bin Malik", INK)]), (t_tabuk - 0.2, t_tanpa - 0.2, [("Tidak menyertai ", INK), ("Tabuk", REDT)]),
          (t_tanpa - 0.1, t_apabila - 0.2, [("Tanpa ", INK), ("sebarang uzur", REDT)]), (t_ramai - 0.1, t_terus - 0.2, [("Ramai memberi ", INK), ("alasan", GOLDT)]),
          (t_terus - 0.1, T3 - 0.2, [("Ka'ab: ", GOLDT), ("\u201ctiada uzur\u201d", INK)]),
          (T3 + 0.2, t_dua - 0.2, [("Dilarang ", REDT), ("bercakap dengannya", INK)]), (t_dua - 0.1, t_lima - 0.2, [("dan ", INK), ("dua sahabat lain", GOLDT)]),
          (t_bumi - 0.1, T4 - 0.2, [("Bumi yang luas ", INK), ("terasa sempit", REDT)]),
          (T4 + 0.2, t_dengar - 0.2, [("Subuh, ", INK), ("pagi kelima puluh", GOLDT)]), (t_gembira - 0.1, t_taubat - 0.2, [("\u201cBergembiralah, ", GRN), ("wahai Ka'ab!\u201d", INK)]),
          (t_taubat - 0.1, t_hadis - 0.2, [("Taubat mereka ", INK), ("diterima", GRN)]), (t_hadis - 0.1, T5 - 0.2, [("HR ", INK), ("Bukhari dan Muslim", GOLDT)]),
          (t_peng + 0.2, t_follow - 0.2, [("Selamat kerana ", INK), ("berkata benar", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Berkata benar menyelamatkan", white=[t_gembira, t_masih - 0.9],
    events={"whoosh": [T2, T3, T4, T5], "boom": [[0.05, 0.4], [t_beliau, 0.35]], "ticks": [t_lalu + 0.3 + 0.4 * k for k in range(8)], "riser_end": t_gembira, "shimmer": t_taubat, "pop": [t_follow, t_untuk]}))
