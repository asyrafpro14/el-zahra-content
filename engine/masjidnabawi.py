# Sirah: Pembinaan Masjid Nabawi (tahun 1 Hijrah). Tanpa manusia dan tanpa unta: tempat unta berhenti hanya penanda cahaya;
# pembinaan hanya bata, tiang dan bumbung yang muncul sendiri. Masjid hari ini hanya di babak 1 dan 5.
from ezlib import *
random.seed(61)
SC = [["Masjid Nabawi yang anda ziarahi hari ini", "bermula di tempat seekor unta berhenti."],
      ["Selepas hijrah, unta Rasulullah berhenti", "dan berlutut di sebuah tanah lapang di Madinah."],
      ["Tempat itu digunakan untuk menjemur kurma,", "milik dua anak yatim,", "Sahl dan Suhail."],
      ["Di situlah masjid dibina.", "Dindingnya bata tanah,", "tiangnya batang kurma,", "bumbungnya pelepah kurma.", "Baginda sendiri turut mengangkat bata", "bersama para sahabat."],
      ["Hari ini, anda boleh bersolat", "di masjid yang sama."],
      ["Pengajarannya: kerja besar bermula dengan sederhana,", "dan pemimpin turun bekerja bersama.", "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-pembinaan-masjid-nabawi.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_unta = S.t("unta"); t_berhenti = S.t("berhenti"); t_berlutut = S.t("berlutut", 1); t_madinah = S.t("Madinah", 1)
t_jemur = S.t("menjemur", 2); t_yatim = S.t("yatim", 2); t_sahl = S.t("Sahl", 2)
t_dibina = S.t("dibina", 3); t_dinding = S.t("Dindingnya", 3); t_tiang = S.t("tiangnya", 3); t_bumbung = S.t("bumbungnya", 3); t_baginda = S.t("Baginda", 3); t_bersama = S.t("bersama", 3)
t_hari = S.t("Hari", 4); t_sama = S.t("sama", 4); t_peng = S.t("Pengajarannya", 5); t_pemimpin = S.t("pemimpin", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
SX, SY = 0.0, 0.0                  # tapak masjid
OW, OD, OH = 3.6, 3.0, 0.75        # masjid asal (ilustrasi): lebar, dalam, tinggi dinding
MW, MDP = 11.0, 9.0                # masjid hari ini (ilustrasi)
PEAKS = [(random.uniform(-60, 60), random.uniform(30, 70), random.uniform(2, 6), random.uniform(4, 8)) for _ in range(10)]
def hgt(x, y):
    z = 0.12 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.08 * math.sin(x * 0.51 + y * 0.37)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * min(1.0, math.hypot(x - SX, y - SY) / 8.0)
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 4.0)); return np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 88.0]) * k
MUD, MUDT, TRUNK, FROND = (176, 132, 92), (198, 156, 112), (110, 80, 56), (104, 132, 70)
BRICKS = []   # (x, y, z, sx, sy, masa muncul)
def wall_bricks():
    rows = 3; bh = OH / rows; t0, t1 = t_dinding + 0.1, t_tiang - 0.1; segs = []
    for (ax, ay, bx, by) in [(-OW / 2, -OD / 2, OW / 2, -OD / 2), (OW / 2, -OD / 2, OW / 2, OD / 2), (OW / 2, OD / 2, -OW / 2, OD / 2), (-OW / 2, OD / 2, -OW / 2, -OD / 2)]:
        segs.append((ax, ay, bx, by))
    allb = []
    for r in range(rows):
        for ax, ay, bx, by in segs:
            ln = math.hypot(bx - ax, by - ay); n = int(ln / 0.45)
            for i in range(n):
                if r < rows and abs(ay - by) < 1e-6 and ay < 0 and abs(i - n // 2) < 1: continue   # pintu di dinding selatan
                u = (i + 0.5 + 0.5 * (r % 2)) / (n + 0.5); x, y = lerp(ax, bx, u), lerp(ay, by, u)
                horiz = abs(ay - by) < 1e-6; allb.append((SX + x, SY + y, r * bh, 0.42 if horiz else 0.2, 0.2 if horiz else 0.42))
    for k, (x, y, z, sx, sy) in enumerate(allb): BRICKS.append((x, y, z, sx, sy, lerp(t0, t1, k / len(allb))))
wall_bricks()
PILLARS = [(SX + px, SY + 0.2 + py) for px in (-1.1, 0.0, 1.1) for py in (0.35, 1.0)]
MATS = [(SX + mx, SY + my) for mx in (-1.0, 0.0, 1.0) for my in (-0.7, 0.4)]
DATES = [(mx + random.uniform(-0.38, 0.38), my + random.uniform(-0.28, 0.28)) for mx, my in MATS for _ in range(9)]
PILE = (SX - 3.2, SY - 2.6)
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0)
    city(sc, hgt, SX, SY, 15.0, 110, hole=7.2)
    for _ in range(70):
        a = random.uniform(0, 6.28); r = random.uniform(7.5, 22); palm(sc, hgt, SX + r * math.cos(a), SY + r * math.sin(a))
    return sc
def modern(d, s):
    # Masjid Nabawi hari ini (ilustrasi, bukan skala): halaman putih, dinding, menara, kubah hijau
    if s <= 0.03: return
    z = hgt(SX, SY); h = 1.5 * s
    d.box(SX, SY, z - 0.02, MW + 6, MDP + 6, 0.04, (238, 234, 226))
    d.box(SX, SY, z, MW, MDP, h, (236, 232, 222), top=(246, 244, 238))
    d.pyramid(SX + 1.6, SY + 2.0, z + h, 1.1 * s, 1.3 * s, (40, 132, 84), n=10)
    for mx, my in [(-MW / 2, -MDP / 2), (MW / 2, -MDP / 2), (-MW / 2, MDP / 2), (MW / 2, MDP / 2), (-1.8, -MDP / 2), (1.8, -MDP / 2)]:
        d.box(SX + mx, SY + my, z, 0.5, 0.5, 5.2 * s, (232, 228, 218)); d.pyramid(SX + mx, SY + my, z + 5.2 * s, 0.36 * s, 0.9 * s, (212, 170, 70), n=6)
    for ux in (-3.6, -1.2, 1.2, 3.6):   # payung halaman
        for uy in (-MDP / 2 - 1.6, MDP / 2 + 1.6):
            d.box(SX + ux, SY + uy, z, 0.08, 0.08, 0.9 * s, (210, 206, 198)); d.pyramid(SX + ux, SY + uy, z + 0.9 * s, 0.9 * s, 0.25 * s, (246, 244, 238), n=4)
def original(d, t):
    # masjid asal (dinamik supaya hilang apabila masjid hari ini muncul di babak 5)
    v = 1 - smooth((t - (T5 - 0.4)) / 0.4)
    if v <= 0.03 or t < t_dinding: return
    z0 = hgt(SX, SY)
    for x, y, z, sx, sy, tb in BRICKS:
        k = ease((t - tb) / 0.25) * v
        if k > 0.03: d.box(x, y, z0 + z + (1 - k) * 0.5, sx, sy, (OH / 3 - 0.02) * k, MUD, top=MUDT)
    for k_, (px, py) in enumerate(PILLARS):
        k = ease((t - t_tiang - 0.12 * k_) / 0.3) * v
        if k > 0.03: d.box(px, py, z0, 0.14, 0.14, (OH + 0.05) * k, TRUNK)
    for k_ in range(6):
        if t < t_bumbung + 0.1 * k_: continue
        y0 = SY - 0.1 + k_ * (OD / 2 + 0.1) / 6.0; y1 = y0 + (OD / 2 + 0.1) / 6.0 + 0.03; z = z0 + OH + 0.06 * v
        d.quad((SX - OW / 2 * v, y0, z), (SX + OW / 2 * v, y0, z), (SX + OW / 2 * v, y1, z), (SX - OW / 2 * v, y1, z), (FROND[0] * (0.9 + 0.04 * k_), FROND[1], FROND[2]), ds=True)
def dynamic(t):
    d = Scene(); glows = []; z0 = hgt(SX, SY); original(d, t)
    modern(d, smooth((t - t_hari - 0.5) / 0.9) if t > T5 - 0.5 else 1 - smooth((t - (T2 - 0.6)) / 0.6))
    sm = ease((t - t_berhenti) / 0.6) * (1 - smooth((t - (T3 + 0.4)) / 0.6))   # penanda cahaya tempat unta berhenti (unta tidak dilukis)
    if T1 - 0.1 < t < T3 + 1.2 and sm > 0.03:
        zz = lerp(6.0, 0.9, ease((t - t_berlutut + 0.3) / 1.0)); d.pyramid(SX, SY - 0.2, z0 + zz, 0.32 * sm, 0.55, (255, 224, 150), n=4, emit=True); d.pyramid(SX, SY - 0.2, z0 + zz, 0.32 * sm, -0.4, (240, 196, 100), n=4, emit=True, ds=True)
        glows.append((SX, SY - 0.2, z0 + zz, 1.8 * sm + 0.2 * math.sin(t * 4)))
    sj = ease((t - t_jemur + 0.2) / 0.5) * (1 - smooth((t - t_dibina) / 0.6))   # tikar dan kurma dijemur
    if sj > 0.03:
        for mx, my in MATS: d.box(mx, my, z0 + 0.01, 0.9 * sj, 0.7 * sj, 0.03, (214, 186, 120))
        for dx, dy in DATES: d.box(dx, dy, z0 + 0.04, 0.09 * sj, 0.07 * sj, 0.06 * sj, (110, 50, 36))
    sp = ease((t - t_dibina) / 0.5) * (1 - smooth((t - (T5 - 0.3)) / 0.5))   # longgokan bata
    if sp > 0.03:
        for i in range(3):
            for j in range(3 - i): d.box(PILE[0] + (j - (2 - i) / 2) * 0.44, PILE[1], z0 + i * 0.2 * sp, 0.42 * sp, 0.2 * sp, 0.19 * sp, MUD, top=MUDT)
    if t_baginda - 0.2 < t < T5 - 0.2:   # bata bergerak dari longgokan ke dinding (tiada manusia digambarkan)
        for k in range(5):
            u = ((t - t_baginda) * 0.55 + k / 5.0) % 1.0; ex, ey = SX - OW / 2 + 0.6 * k, SY - OD / 2
            x, y = lerp(PILE[0], ex, u), lerp(PILE[1], ey, u); zz = z0 + 0.5 + 1.0 * math.sin(math.pi * u)
            d.box(x, y, zz, 0.36, 0.18, 0.16, MUD, top=MUDT)
    if t_hari - 0.2 < t: glows.append((SX + 1.6, SY + 2.0, z0 + 2.6, 1.2 + 0.15 * math.sin(t * 3)))
    return d, glows
C0 = (SX, SY, 0.4)
K = [(0.0, (SX + 22, SY - 30, 19), (SX, SY, 2.0)), (t_unta, (SX + 18, SY - 25, 15), (SX, SY, 1.5)), (T2 - 0.2, (SX + 14, SY - 20, 12), (SX, SY, 1.0)),
     (T2 + 1.0, (SX + 6.5, SY - 9, 5.5), (SX, SY - 0.2, 0.6)), (t_madinah, (SX + 5.5, SY - 8.5, 5.0), (SX, SY - 0.2, 0.6)),
     (T3 + 0.8, (SX + 3.6, SY - 4.6, 3.4), (SX, SY, 0.1)), (t_sahl, (SX + 3.0, SY - 4.2, 3.0), (SX, SY, 0.1)),
     (T4 + 0.6, (SX + 5.0, SY - 6.0, 4.2), (SX, SY, 0.3)), (t_tiang, (SX + 4.4, SY - 5.4, 3.4), (SX, SY, 0.4)), (t_bumbung + 0.6, (SX + 3.6, SY - 5.2, 4.4), (SX, SY + 0.3, 0.6)),
     (t_baginda + 0.2, (SX - 1.0, SY - 6.6, 3.2), (SX - 1.6, SY - 1.8, 0.4)), (T5 - 0.2, (SX - 0.4, SY - 6.2, 3.4), (SX - 1.2, SY - 1.4, 0.4)),
     (T5 + 1.6, (SX + 19, SY - 26, 16), (SX, SY, 1.6)), (T6 - 0.2, (SX + 18, SY - 24, 15), (SX, SY, 1.6)), (t_follow, (SX + 21, SY - 28, 17), (SX, SY, 1.8)), (S.END, (SX + 22, SY - 30, 18), (SX, SY, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return pmix("dusk", "dawn", (t - T2 + 1.2) / 1.2)
    if t < T5: return pmix("dawn", "day", (t - T2) / 2.5)
    return pmix("day", "dusk", (t - T5) / 1.8)
run(dict(S=S, tag="mn", out=os.environ.get("OUT", "masjidnabawi.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Masjid Nabawi ", GOLDT), ("bermula di sini", INK)], 330)],
    labels=[("Masjid Nabawi", "hari ini", (SX, SY, 6.6), 0.4, T2 - 0.4, INK), ("Madinah", None, (SX + 9, SY + 6, 1.6), T2 + 0.4, T3 - 0.3, INK),
            ("Tempat unta berhenti", None, (SX, SY - 0.2, 1.6), t_berlutut + 0.2, T3 - 0.2, GOLDT), ("Tempat menjemur kurma", None, (SX, SY, 0.6), t_jemur + 0.1, T4 - 0.3, GOLDT),
            ("Bata tanah", None, (SX - OW / 2, SY - OD / 2, OH + 0.3), t_dinding + 0.2, t_tiang - 0.1, INK), ("Tiang batang kurma", None, (SX, SY + 0.6, OH + 0.4), t_tiang + 0.1, t_bumbung - 0.1, INK),
            ("Bumbung pelepah kurma", None, (SX, SY + 0.9, OH + 0.3), t_bumbung + 0.1, t_baginda - 0.2, INK), ("Masjid Nabawi", "hari ini", (SX, SY, 6.6), t_hari + 0.6, 999, GOLDT)],
    caps=[(t_yatim - 0.1, T4 - 0.2, [("Milik ", INK), ("dua anak yatim", GOLDT)]), (t_dibina - 0.3, t_dinding - 0.2, [("Masjid ", INK), ("dibina", GOLDT)]),
          (t_baginda - 0.1, T5 - 0.2, [("Baginda turut ", INK), ("mengangkat bata", GOLDT)]), (t_sama - 0.4, T6 - 0.2, [("Di tapak ", INK), ("yang sama", GOLDT)]),
          (T6 + 0.2, t_pemimpin - 0.2, [("Bermula ", INK), ("dengan sederhana", GRN)]), (t_pemimpin - 0.1, t_follow - 0.2, [("Pemimpin ", INK), ("turun bekerja", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Kerja besar bermula dengan sederhana", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_berlutut, 0.4], [t_dibina, 0.5]], "ticks": [t_dinding, t_tiang, t_bumbung, t_jemur], "riser_end": t_hari, "shimmer": t_hari + 0.3, "pop": [t_follow, t_untuk]}))
