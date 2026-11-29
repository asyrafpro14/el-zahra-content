# Sirah: Pembinaan Masjid Nabawi. Tanpa manusia dan tanpa unta: tempat unta berhenti ditanda dengan cahaya; bata bergerak sendiri (tiada pengangkut digambarkan).
from ezlib import *
random.seed(53)
SC = [["Masjid Nabawi yang anda ziarahi hari ini", "bermula di tempat seekor unta berhenti."],
      ["Selepas hijrah, unta Rasulullah berhenti", "dan berlutut di sebuah tanah lapang di Madinah.", "Tempat itu digunakan untuk menjemur kurma,", "milik dua anak yatim, Sahl dan Suhail."],
      ["Mereka mahu menghadiahkan tanah itu,", "tetapi Baginda tetap membayar harganya."],
      ["Di situlah masjid dibina.", "Dindingnya bata tanah, tiangnya batang kurma,", "bumbungnya pelepah kurma.", "Baginda sendiri turut mengangkat bata", "bersama para sahabat."],
      ["Hari ini, anda boleh bersolat", "di tapak yang sama."],
      ["Pengajarannya: kerja besar bermula dengan sederhana,", "dan pemimpin turun bekerja bersama.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, "sirah-pembinaan-masjid-nabawi.json"); S.DISP[S.wi("Rasulullah", 1)] = "Rasulullah SAW"; T1, T2, T3, T4, T5, T6 = S.TS
t_bermula = S.t("bermula"); t_berlutut = S.t("berlutut", 1); t_tempat = S.t("Tempat", 1); t_menjemur = S.t("menjemur", 1); t_milik = S.t("milik", 1)
t_tetapi = S.t("tetapi", 2); t_bayar = S.t("membayar", 2); t_dibina = S.t("dibina", 3); t_dinding = S.t("Dindingnya", 3); t_tiang = S.t("tiangnya", 3); t_bumbung = S.t("bumbungnya", 3)
t_baginda = S.t("Baginda", 3); t_sahabat = S.t("sahabat", 3); t_tapak = S.t("tapak", 4); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
def hgt(x, y):
    r = math.hypot(x, y); return 0.2 * math.sin(x * 0.21 + 1.3) * math.cos(y * 0.17) * (0.1 if r < 14 else 1.0) + 7 * math.exp(-(((x + 6) / 16.0) ** 2 + ((y - 44) / 7.0) ** 2)) + max(0.0, (r - 66) / 10.0) ** 1.6 * 6
def col(x, y, z):
    base = np.array([224, 190, 142.0]); k = min(1.0, max(0.0, (z - 1.0) / 5.0)); return base * (1 - k) + np.array([146, 106, 88.0]) * k
WX, WY = 3.2, 2.6   # binaan awal (ilustrasi, bukan skala sebenar)
DATES = [(random.uniform(1.2, 5.4), random.uniform(-4.4, 0.4)) for _ in range(90)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=66, ext=84.0)
    city(sc, hgt, 0, 0, 15, 150, hole=9.5)
    for _ in range(90):
        a = random.uniform(0, 6.283); r = random.uniform(9.5, 24); palm(sc, hgt, r * math.cos(a), r * math.sin(a))
    sc.quad((1.0, -4.6, 0.03), (5.6, -4.6, 0.03), (5.6, 0.6, 0.03), (1.0, 0.6, 0.03), (196, 150, 104), layer=1, ds=True)   # tempat menjemur kurma
    # Masjid Nabawi hari ini (muncul pada babak "Hari ini")
    sc.quad((-9.5, -7.5, 0.05), (9.5, -7.5, 0.05), (9.5, 7.5, 0.05), (-9.5, 7.5, 0.05), (240, 234, 220), layer=1, ds=True, t=T5)
    sc.box(0, 0, 0, 13.0, 10.0, 1.8, (244, 240, 230), top=(250, 248, 242), t=T5)
    for mx, my_ in [(-6.7, -5.2), (6.7, -5.2), (-6.7, 5.2), (6.7, 5.2)]:
        sc.box(mx, my_, 0, 0.55, 0.55, 5.0, (244, 240, 230), t=T5 + 0.3); sc.pyramid(mx, my_, 5.0, 0.45, 0.8, (212, 170, 70), n=6, t=T5 + 0.4)
    return sc
WALLS = [(0, -WY, 2 * WX, 0.3), (0, WY, 2 * WX, 0.3), (-WX, 0, 0.3, 2 * WY), (WX, 0, 0.3, 2 * WY)]
PILL = [(x, y) for x in (-2.0, -0.7, 0.7, 2.0) for y in (0.9, 1.9)]
BRICK = [(random.uniform(0, 1), random.choice(range(4)), random.uniform(-0.4, 0.4)) for _ in range(18)]
PILE = (5.4, -4.6)
def dynamic(t):
    d = Scene(); glows = []
    old = 1 - smooth((t - (T5 - 0.1)) / 0.6)           # binaan awal hilang apabila binaan hari ini muncul
    dk = 1 - smooth((t - t_dibina) / 1.0)              # kurma dijemur, diangkat apabila masjid mula dibina
    if dk > 0.02:
        for x, y in DATES: d.box(x, y, 0.03, 0.13 * dk, 0.13 * dk, 0.05, (120, 58, 40))
    if t_berlutut - 0.2 <= t < T4 + 0.5:                 # tempat unta berhenti: cahaya sahaja
        k = ease((t - t_berlutut + 0.2) / 0.6) * (1 - smooth((t - T4) / 0.5)); glows.append((-0.6, 0.2, 0.6, (2.0 + 0.3 * math.sin(t * 4)) * k))
        d.pyramid(-0.6, 0.2, 0.05, 0.9 * k, 0.04, (255, 214, 120), n=12, emit=True)
    if T3 - 0.1 <= t < T4:                               # harga dibayar: syiling emas (simbol)
        k = ease((t - t_bayar + 0.2) / 0.5) * (1 - smooth((t - T4 + 0.5) / 0.4))
        if k > 0.03:
            for i in range(5): d.box(3.0 + 0.35 * (i % 3), -2.0 + 0.3 * (i // 3), 0.3 + 0.5 * k + 0.12 * i, 0.5 * k, 0.5 * k, 0.12, (240, 192, 80), emit=True)
            glows.append((3.4, -1.9, 1.2, 2.2 * k))
    if t >= t_dibina - 0.2 and old > 0.02:
        wh = 1.0 * ease((t - t_dibina + 0.2) / (t_tiang - t_dibina + 0.4)) * old
        for x, y, sx, sy in WALLS: d.box(x, y, 0, sx, sy, wh, (178, 132, 92), top=(196, 150, 108))
        ph = ease((t - t_tiang) / 0.6) * old
        if ph > 0.02:
            for x, y in PILL: d.box(x, y, 0, 0.22, 0.22, 1.05 * ph, (104, 76, 54))
        rf = ease((t - t_bumbung) / 0.8) * old
        if rf > 0.02:
            y0 = WY - (WY * 1.4) * rf
            d.quad((-WX, y0, 1.06), (WX, y0, 1.06), (WX, WY, 1.06), (-WX, WY, 1.06), (128, 124, 70))
            for k in range(9): d.box(-WX + 0.35 + 0.7 * k, (y0 + WY) / 2, 1.08, 0.12, WY - y0, 0.04, (96, 110, 58))
        if t_baginda - 0.3 <= t < T5:                     # bata bergerak dari longgokan ke dinding (tiada manusia digambarkan)
            d.box(PILE[0], PILE[1], 0, 1.0, 0.8, 0.5, (178, 132, 92))
            for ph_, wi, off in BRICK:
                u = ((t - t_baginda) * 0.45 + ph_) % 1.0; x0, y0_, _, _ = WALLS[wi]; tx, ty = x0 + (off * 2 * WX if wi < 2 else 0), y0_ + (off * 2 * WY if wi >= 2 else 0)
                x, y = lerp(PILE[0], tx, u), lerp(PILE[1], ty, u); z = 0.5 + 1.2 * math.sin(math.pi * u)
                d.box(x, y, z, 0.3, 0.18, 0.14, (186, 140, 98)); glows.append((x, y, z, 0.35))
    if t >= T5 + 0.2:                                   # kubah hijau Masjid Nabawi hari ini
        k = ease((t - T5 - 0.2) / 0.5); d.box(3.0, -2.0, 1.8, 2.6 * k, 2.6 * k, 0.5 * k, (244, 240, 230)); d.pyramid(3.0, -2.0, 1.8 + 0.5 * k, 1.8 * k, 1.9 * k, (40, 128, 86), n=10)
        glows.append((3.0, -2.0, 4.0, 1.2 + 0.2 * math.sin(t * 3)))
    return d, glows
K = [(0.0, (18, -24, 16), (0, 0, 0.5)), (T2 - 0.3, (15, -21, 13), (0, 0, 0.5)), (t_berlutut + 0.6, (9.0, -12.0, 7.0), (1.0, -1.5, 0.3)), (t_menjemur + 0.4, (10.5, -11.5, 7.5), (1.8, -1.6, 0.3)),
     (T3 - 0.3, (10.0, -12.0, 7.5), (1.5, -1.5, 0.3)), (T3 + 1.2, (8.5, -10.5, 6.2), (2.8, -1.6, 0.6)), (T4 - 0.3, (8.0, -10.0, 6.0), (2.6, -1.4, 0.6)),
     (T4 + 1.2, (12, -15, 10), (0, 0, 0.5)), (t_bumbung, (-10, -15, 9.5), (0, 0, 0.6)), (t_baginda + 0.3, (-10, -10, 7), (1.0, -1.0, 0.6)), (T5 - 0.2, (-6, -13, 8), (1.0, -1.0, 0.6)),
     (T5 + 1.6, (26, -32, 22), (0, 0, 1.5)), (T6 + 0.5, (28, -28, 22), (0, 0, 1.5)), (S.END, (32, -34, 27), (0, 0, 1.5))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T3: return pmix("dawn", "day", (t - 0.5) / 2.0)
    if t < T5: return PAL["day"]
    if t < T6: return pmix("day", "dusk", (t - T5) / 1.5)
    return pmix("dusk", "dawn", (t - T6) / 1.5)
run(dict(S=S, tag="mn", out=os.environ.get("OUT", "nabawi.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.006,
    hook=[(0.1, [("Masjid ", INK), ("Nabawi", GOLDT)], 330), (t_bermula - 0.2, [("Bermula di ", INK), ("sini", GOLDT)], 462)],
    labels=[("Madinah", None, (0, 7, 2.6), S.t("Madinah", 1), T3 - 0.3, INK), ("Tempat unta berhenti", "ditanda dengan cahaya", (-0.6, 0.2, 1.4), t_berlutut + 0.3, T3 - 0.3, GOLDT),
            ("Tempat menjemur kurma", None, (3.3, -2.0, 1.0), t_menjemur, T3 - 0.3, INK), ("Masjid Nabawi", "binaan awal", (0, 0, 2.2), t_dibina + 0.4, T5 - 0.3, GOLDT),
            ("Masjid Nabawi hari ini", None, (3.0, -2.0, 5.0), T5 + 0.8, 999, GOLDT)],
    caps=[(T2 + 0.3, t_tempat - 0.2, [("Unta ", INK), ("berlutut", GOLDT)]), (t_tempat - 0.1, T3 - 0.2, [("Milik ", INK), ("dua anak yatim", GOLDT)]),
          (T3 + 0.2, t_tetapi - 0.2, [("Mahu ", INK), ("dihadiahkan", GOLDT)]), (t_tetapi - 0.1, T4 - 0.2, [("Baginda tetap ", INK), ("membayar", GRN)]),
          (t_dinding - 0.1, t_bumbung - 0.2, [("Bata tanah, ", INK), ("batang kurma", GOLDT)]), (t_bumbung - 0.1, t_baginda - 0.2, [("Bumbung ", INK), ("pelepah kurma", GOLDT)]),
          (t_baginda - 0.1, T5 - 0.2, [("Turut ", INK), ("mengangkat bata", GOLDT)]), (T5 + 0.3, T6 - 0.2, [("Di tapak ", INK), ("yang sama", GOLDT)]), (T6 + 0.3, t_follow - 0.2, [("Mula dengan ", INK), ("sederhana", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Kerja besar bermula dengan sederhana", white=[T5 + 0.05],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[0.05, 0.6], [T5 + 0.05, 0.6]], "ticks": [t_dinding, t_tiang, t_bumbung, t_bayar], "riser_end": T5 + 0.05, "shimmer": t_berlutut, "pop": [t_follow, t_untuk]}))
