# Sirah: batang kurma yang menangis (matan Bukhari 3584). Tanpa manusia: Rasulullah, sahabat dan jemaah TIDAK digambarkan dalam apa-apa bentuk
# (bukan susuk, bayang atau cahaya berbentuk manusia). Hanya objek: masjid asal (bata tanah, tiang batang kurma, bumbung pelepah), sebatang batang kurma,
# mimbar kayu tiga anak tangga. "Menangis" hanya getaran halus dan gelang bunyi bulat; "dipeluk" hanya cahaya hangat bulat tanpa bentuk.
# Kiblat di Madinah menghala ke SELATAN: ruang berbumbung, batang kurma dan mimbar di sisi dinding selatan (y negatif). Tiada label Mukhallaqah atau Hannanah (arahan Zaid).
from ezlib import *
random.seed(73)
SC = [["Pernahkah anda dengar", "tentang batang kurma yang menangis?"],
      ["Di Madinah, Rasulullah berkhutbah", "pada hari Jumaat", "sambil berdiri di sisi", "sebatang pohon kurma."],
      ["Seorang Ansar mencadangkan", "agar dibuatkan mimbar untuk Baginda.", "Pada hari Jumaat,", "Baginda naik ke mimbar itu."],
      ["Tiba-tiba, batang kurma itu menangis,", "seperti tangisan seorang anak kecil."],
      ["Baginda turun dan memeluknya,", "sehingga ia beransur tenang.", "Sabda Baginda:", "ia menangis kerana zikir", "yang pernah didengarnya.", "Hadis riwayat Bukhari."],
      ["Hari ini, jemaah yang menziarahi Masjid Nabawi", "boleh mengenang kisah ini", "di tempat ia berlaku.", "Pengajarannya: jika sebatang kayu pun", "menangis kerana zikir,", "bagaimana dengan hati kita?",
       "#Follow El Zahra Travel untuk kisah seterusnya."]]
S = Script(SC, os.environ.get("WORDS", "sirah-batang-kurma-menangis.json")); T1, T2, T3, T4, T5, T6 = S.TS
t_madinah = S.t("Madinah", 1); t_khutbah = S.t("berkhutbah", 1); t_hari1 = S.t("hari", 1); t_sambil = S.t("sambil", 1); t_sebatang = S.t("sebatang", 1)
t_seorang = S.t("Seorang", 2); t_dibuat = S.t("dibuatkan", 2); t_mimbar = S.t("mimbar", 2); t_pada = S.t("Pada", 2); t_bag2 = S.t("Baginda", 2, 1); t_naik = S.t("naik", 2)
t_tiba = S.t("Tiba-tiba", 3); t_batang = S.t("batang", 3); t_menangis = S.t("menangis", 3); t_seperti = S.t("seperti", 3)
t_turun = S.t("Baginda", 4); t_peluk = S.t("memeluknya", 4); t_sehingga = S.t("sehingga", 4); t_tenang = S.t("tenang", 4); t_sabda = S.t("Sabda", 4); t_ia = S.t("ia", 4, 1); t_yang = S.t("yang", 4); t_hadis = S.t("Hadis", 4)
t_hari = S.t("Hari", 5); t_masjid = S.t("Masjid", 5); t_di = S.t("di", 5); t_peng = S.t("Pengajarannya", 5); t_bagaimana = S.t("bagaimana", 5); t_follow = S.t("Follow", 5); t_untuk = S.t("untuk", 5)
SX, SY = 0.0, 0.0
OW, OD, OH, RH_ = 8.0, 7.0, 1.2, 1.75   # masjid asal (ilustrasi): lebar, dalam, tinggi dinding, tinggi bumbung
MW, MDP = 11.0, 9.0                     # masjid hari ini (ilustrasi)
TR = (SX - 0.9, SY - 2.0)               # batang kurma (di sisi dinding selatan, arah kiblat)
MB = (SX + 1.0, SY - 1.5)               # mimbar: anak tangga pertama; naik ke arah selatan
PEAKS = [(random.uniform(0, 6.283), random.uniform(42, 70), random.uniform(2, 6), random.uniform(5, 9)) for _ in range(12)]
PEAKS = [(r * math.cos(a), r * math.sin(a), h, w) for a, r, h, w in PEAKS]
def hgt(x, y):
    z = 0.12 * math.sin(x * 0.23 + 0.7) * math.cos(y * 0.19) + 0.08 * math.sin(x * 0.51 + y * 0.37)
    for px, py, ph, pr in PEAKS: z += ph * math.exp(-(((x - px) / pr) ** 2 + ((y - py) / pr) ** 2))
    return z * clamp((math.hypot(x - SX, y - SY) - 9.5) / 8.0)
def col(x, y, z):
    k = min(1.0, max(0.0, (z - 0.8) / 4.0)); return np.array([226, 194, 148.0]) * (1 - k) + np.array([150, 110, 88.0]) * k
MUD, MUDT, TRUNK, FROND, GOLD, WOOD, WOODT = (176, 132, 92), (198, 156, 112), (104, 76, 54), (104, 132, 70), (255, 214, 120), (146, 98, 60), (190, 138, 88)
WALLS = []   # (cx, cy, sx, sy, tona): dinding bata tanah dipecah kepada ruas; pintu di dinding utara
def _walls():
    wt = 0.24; n = int(OW)
    for i in range(n):
        x = -OW / 2 + (i + 0.5) * OW / n
        WALLS.append((x, -OD / 2, OW / n, wt, random.uniform(0.93, 1.06)))
        if abs(x) > 0.8: WALLS.append((x, OD / 2, OW / n, wt, random.uniform(0.93, 1.06)))
    m = int(OD)
    for j in range(m):
        y = -OD / 2 + (j + 0.5) * OD / m
        for x in (-OW / 2, OW / 2): WALLS.append((x, y, wt, OD / m, random.uniform(0.93, 1.06)))
_walls()
PILLARS = [(px, -0.9) for px in (-3.3, -1.1, 1.1, 3.3)]
def build():
    sc = Scene(); terrain(sc, hgt, col, n=64, ext=80.0); city(sc, hgt, SX, SY, 19.0, 120, hole=9.8)
    for _ in range(70):
        a = random.uniform(0, 6.28); r = random.uniform(10.0, 25); palm(sc, hgt, SX + r * math.cos(a), SY + r * math.sin(a))
    return sc
def modern(d, s):
    # Masjid Nabawi hari ini (ilustrasi, bukan skala): halaman putih, dinding, menara, kubah hijau
    if s <= 0.03: return
    z = hgt(SX, SY); h = 1.5 * s
    d.box(SX, SY, z - 0.02, MW + 6, MDP + 6, 0.04, (238, 234, 226), layer=1); d.box(SX, SY, z, MW, MDP, h, (236, 232, 222), top=(246, 244, 238))
    d.pyramid(SX + 1.6, SY - 2.0, z + h, 1.1 * s, 1.3 * s, (40, 132, 84), n=10)
    for mx, my in [(-MW / 2, -MDP / 2), (MW / 2, -MDP / 2), (-MW / 2, MDP / 2), (MW / 2, MDP / 2), (-1.8, MDP / 2), (1.8, MDP / 2)]:
        d.box(SX + mx, SY + my, z, 0.5, 0.5, 5.2 * s, (232, 228, 218)); d.pyramid(SX + mx, SY + my, z + 5.2 * s, 0.36 * s, 0.9 * s, (212, 170, 70), n=6)
def original(d, t, v):
    # masjid asal: dinding bata tanah, tiang batang kurma, bumbung pelepah di ruang selatan (bumbung dibuka di babak 2 supaya bahagian dalam kelihatan)
    if v <= 0.03: return
    z0 = hgt(SX, SY); d.box(SX, SY, z0 - 0.02, OW * v, OD * v, 0.04, (234, 208, 164), layer=1)
    for cx, cy, sx, sy, tone in WALLS:
        d.box(SX + cx * v, SY + cy * v, z0, sx * v, sy * v, OH * v, tuple(c * tone for c in MUD), top=tuple(c * tone for c in MUDT))
    for px, py in PILLARS: d.box(SX + px * v, SY + py * v, z0, 0.16, 0.16, RH_ * v, TRUNK)
    n = 7; y0, y1 = -OD / 2 - 0.12, -0.75; dy = (y1 - y0) / n
    for k in range(n):
        r = (1 - smooth((t - (T2 - 0.1) - 0.08 * k) / 0.9)) * v
        if r <= 0.03: continue
        ya, yb = SY + y0 + k * dy, SY + y0 + (k + 1) * dy - 0.04; hw = (OW / 2 + 0.12) * r; z = z0 + RH_ * v + 0.02
        d.quad((SX - hw, ya, z), (SX + hw, ya, z), (SX + hw, yb, z), (SX - hw, yb, z), (FROND[0] * (0.88 + 0.04 * (k % 3)), FROND[1] * (0.94 + 0.05 * (k % 2)), FROND[2]), ds=True)
def prism(d, cx, cy, z0, r0, r1, h, colr, n=7, rot=0.0, top=None):
    lo = [(cx + r0 * math.cos(rot + 2 * math.pi * i / n), cy + r0 * math.sin(rot + 2 * math.pi * i / n), z0) for i in range(n)]
    hi = [(cx + r1 * math.cos(rot + 2 * math.pi * i / n), cy + r1 * math.sin(rot + 2 * math.pi * i / n), z0 + h) for i in range(n)]
    for i in range(n):
        j = (i + 1) % n; d.quad(lo[i], lo[j], hi[j], hi[i], colr)
        if top: d.tri(hi[i], hi[j], (cx, cy, z0 + h), top)
def trunk(d, t, v, amp):
    # batang kurma: ruas bulat bertingkat sahaja (tiada muka, tiada lengan); getaran halus ketika "menangis"
    z0 = hgt(SX, SY); n = 9; hh = 0.23 * v
    for i in range(n):
        u = i / (n - 1.0); r = (0.25 - 0.05 * u) * v; ox = 0.035 * amp * (0.3 + u) * math.sin(t * 41 + i * 0.7); oy = 0.025 * amp * (0.3 + u) * math.cos(t * 37 + i * 0.5)
        c = (156, 112, 72) if i % 2 == 0 else (134, 94, 60)
        prism(d, TR[0] + ox, TR[1] + oy, z0 + i * hh, r * 0.86, r, hh, c, rot=0.45 * i, top=(218, 180, 124) if i == n - 1 else (120, 84, 54))
def mimbar(d, t, v):
    # mimbar kayu tiga anak tangga, muncul satu demi satu; anak tangga bercahaya ketika "naik" (tiada susuk)
    z0 = hgt(SX, SY)
    for k in range(3):
        s = ease((t - (t_dibuat + (t_mimbar - t_dibuat) * k / 2.5)) / 0.3) * v
        if s <= 0.03: continue
        y = MB[1] - 0.42 * k; h = 0.26 * (k + 1) * s
        d.box(MB[0], y, z0, 0.9 * s, 0.42, h, WOOD, top=WOODT)
        g = math.exp(-((t - (t_naik + 0.28 * k)) / 0.28) ** 2) if t > t_naik - 1 else 0.0
        if g > 0.05: d.box(MB[0], y, z0 + h, 0.8 * g, 0.34 * g, 0.02, GOLD, emit=True)
    s = ease((t - t_mimbar + 0.1) / 0.35) * v
    if s > 0.03:
        for px in (-0.45, 0.45): d.box(MB[0] + px, MB[1] - 1.1, z0, 0.1, 0.1, 1.25 * s, WOOD, top=WOODT)
        d.box(MB[0], MB[1] - 1.1, z0 + 0.78 * s, 0.9, 0.08, 0.34 * s, WOOD, top=WOODT)
def ring(d, c, r, w, colr):
    n = 36
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.78) / n
        d.quad(*[(c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]) for a, rr in ((a0, r), (a1, r), (a1, r + w), (a0, r + w))], colr, emit=True, ds=True)
RING0, RING1, RSTEP = t_tiba + 0.25, t_peluk + 0.2, 0.55
def dynamic(t):
    d = Scene(); glows = []; z0 = hgt(SX, SY)
    v = 1 - smooth((t - (T6 - 0.3)) / 0.5); original(d, t, v); modern(d, smooth((t - T6 + 0.1) / 0.9))
    if v > 0.03:
        amp = smooth((t - t_tiba) / 0.5) * (1 - smooth((t - t_peluk) / max(0.8, t_tenang + 0.6 - t_peluk)))
        trunk(d, t, v, amp); mimbar(d, t, v)
        if t_sebatang - 0.2 < t < T4: ring(d, (TR[0], TR[1], z0 + 0.05), 0.42, 0.07 * ease((t - t_sebatang + 0.2) / 0.4) * (1 - smooth((t - T4 + 0.5) / 0.5)), GOLD)
        # "menangis": gelang bunyi bulat merebak dari batang (bukan bentuk manusia)
        k = 0
        while RING0 + k * RSTEP <= min(t, RING1):
            age = t - RING0 - k * RSTEP; k += 1
            if age < 2.3: ring(d, (TR[0], TR[1], z0 + 1.0), 0.32 + age * 1.5, max(0.02, 0.15 - 0.055 * age), GOLD)
        if t > t_tiba and t < t_peluk: glows.append((TR[0], TR[1], z0 + 1.0, 0.35 * amp))
        # "dipeluk" dan "beransur tenang": cahaya hangat bulat tanpa bentuk di sekeliling batang
        gs = ease((t - t_peluk + 0.3) / 1.2)
        if gs > 0.03: glows.append((TR[0], TR[1], z0 + 1.0, gs * (0.8 + 0.05 * math.sin(t * 2.6))))
    if t > t_hari + 0.6: glows.append((SX + 1.6, SY - 2.0, z0 + 2.6, 1.2 + 0.15 * math.sin(t * 3)))
    return d, glows
TC = (TR[0], TR[1], 1.0)
MC = (SX + 0.1, SY - 2.0, 0.8)   # antara batang kurma dan mimbar
K = [(0.0, (SX - 15, SY - 17, 13), (SX, SY - 0.4, 0.8)), (T2 - 0.2, (SX - 13, SY - 14.5, 11), (SX, SY - 0.5, 0.8)),
     (T2 + 1.7, (SX - 8.0, SY - 8.4, 7.4), MC), (T3 - 0.2, (SX - 7.4, SY - 8.0, 7.0), MC),
     (T3 + 1.4, (SX - 6.6, SY - 8.4, 6.8), (SX + 0.4, SY - 2.0, 0.8)), (t_pada, (SX - 6.0, SY - 8.2, 6.6), (SX + 0.5, SY - 2.1, 0.8)), (T4 - 0.2, (SX - 5.2, SY - 8.0, 6.2), (SX + 0.6, SY - 2.1, 0.8)),
     (T4 + 1.2, (SX - 6.6, SY - 7.2, 6.0), TC), (t_seperti, (SX - 8.6, SY - 9.2, 8.2), (TR[0], TR[1], 0.9)), (T5 - 0.2, (SX - 9.0, SY - 9.6, 8.6), (TR[0], TR[1], 0.9)),
     (T5 + 1.4, (SX - 7.0, SY - 6.8, 6.0), TC), (t_sabda, (SX - 7.4, SY - 7.6, 6.4), TC), (T6 - 0.2, (SX - 8.0, SY - 8.4, 7.0), MC),
     (T6 + 1.7, (SX - 23, SY - 31, 20), (SX, SY, 1.6)), (t_peng, (SX - 22, SY - 29.5, 19), (SX, SY, 1.6)), (t_follow, (SX - 24, SY - 32, 20), (SX, SY, 1.8)), (S.END, (SX - 25, SY - 34, 21), (SX, SY, 1.8))]
def cam(t): return camera(K, t, lift=0)
def env(t):
    if t < T2: return pmix("dusk", "dusk", 0)
    if t < T5: return pmix("dusk", "day", (t - T2) / 1.6)
    if t < T6: return pmix("day", pmix("day", "dusk", 0.6), (t - T5) / 2.0)
    return pmix(pmix("day", "dusk", 0.6), "day", (t - T6) / 1.5)
run(dict(S=S, tag="hn", out=os.environ.get("OUT", "hannanah.mp4"), build=build, dynamic=dynamic, cam=cam, env=env, fogd=0.0062,
    hook=[(0.1, [("Batang kurma ", INK), ("yang menangis", GOLDT)], 330)],
    labels=[("Madinah", None, (SX, SY, 2.2), T2 + 0.2, t_khutbah + 0.2, INK), ("Tempat berkhutbah", None, (TR[0], TR[1], 2.1), t_khutbah + 0.1, t_sebatang - 0.2, INK),
            ("Batang kurma", None, (TR[0], TR[1], 2.1), t_sebatang, T3 - 0.3, GOLDT), ("Mimbar", None, (MB[0], MB[1] - 1.1, 1.3), t_mimbar + 0.1, T4 - 0.3, GOLDT),
            ("Seperti tangisan anak kecil", None, (TR[0], TR[1], 2.1), t_seperti, T5 - 0.3, GOLDT), ("Masjid Nabawi, Madinah", "hari ini", (SX, SY, 6.6), t_masjid, 999, GOLDT)],
    caps=[(t_hari1 - 0.3, t_sebatang - 0.2, [("Hari ", INK), ("Jumaat", GOLDT)]), (t_seorang - 0.1, t_dibuat - 0.5, [("Cadangan ", INK), ("seorang Ansar", GOLDT)]),
          (t_pada - 0.1, T4 - 0.2, [("Baginda naik ", INK), ("ke mimbar", GOLDT)]), (t_batang - 0.1, t_seperti - 0.2, [("Batang kurma itu ", INK), ("menangis", GOLDT)]),
          (t_turun - 0.05, t_sehingga - 0.2, [("Baginda turun dan ", INK), ("memeluknya", GOLDT)]), (t_sehingga - 0.1, t_sabda - 0.2, [("Beransur ", INK), ("tenang", GRN)]),
          (t_ia - 0.1, t_yang - 0.15, [("“Ia menangis ", INK), ("kerana zikir", GOLDT)]), (t_yang - 0.05, t_hadis - 0.2, [("yang pernah ", INK), ("didengarnya”", GOLDT)]),
          (t_hadis - 0.1, T6 - 0.2, [("HR Bukhari", INK)]), (t_di - 0.1, t_peng - 0.2, [("Di tempat ", INK), ("ia berlaku", GOLDT)]),
          (t_peng + 0.2, t_bagaimana - 0.2, [("Kayu pun menangis ", INK), ("kerana zikir", GRN)]), (t_bagaimana - 0.1, t_follow - 0.2, [("Bagaimana dengan ", INK), ("hati kita?", GRN)])],
    cta=(t_follow, t_untuk, t_untuk + 0.8), lesson="Bagaimana dengan hati kita?", white=[t_hari],
    events={"whoosh": [T2, T3, T4, T5, T6], "boom": [[t_tiba, 0.5], [t_hari, 0.3]], "ticks": [t_dibuat + (t_mimbar - t_dibuat) * k / 2.5 for k in range(3)] + [t_hadis],
            "riser_end": t_tiba, "shimmer": t_peluk, "pop": [t_follow, t_untuk]}))
