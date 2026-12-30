# Objek bersama untuk babak rumah dan lorong Madinah (Hanzalah, Salman dan Abu Darda). TANPA manusia: objek sahaja.
# Rumah ialah "sebuah rumah di Madinah (ilustrasi)"; tidak dilabel sebagai rumah sesiapa.
from madlib import *
def house(d, hgt, HS, v):
    x, y = HS; z = hgt(x, y) - 0.05
    d.box(x, y, z, 2.0, 1.6, 1.0 * v, MUD, top=MUDT)
    d.box(x + 0.35, y + 0.81, z + 0.05, 0.36, 0.05, 0.6 * v, (70, 50, 38))
    d.box(x - 0.5, y + 0.81, z + 0.5 * v, 0.3, 0.05, 0.24 * v, (60, 44, 36))
    for k in range(5): d.box(x - 0.8 + 0.4 * k, y, z + 1.0 * v, 0.1, 1.7, 0.05, TRUNK)
    w = 0.14; hh = 0.42 * v
    d.box(x - 1.9, y + 1.6, z, w, 3.6, hh, MUD, top=MUDT); d.box(x + 1.9, y + 1.6, z, w, 3.6, hh, MUD, top=MUDT)
    d.box(x - 1.2, y + 3.4, z, 1.4 + w, w, hh, MUD, top=MUDT); d.box(x + 1.2, y + 3.4, z, 1.4 + w, w, hh, MUD, top=MUDT)
    d.box(x + 1.35, y + 1.2, z + 0.04, 0.42, 0.42, 0.3 * v, (168, 120, 84), top=(190, 140, 100))
def mat(d, x, y, z, v, w=1.5, dp=1.1):
    # hamparan anyaman
    for k in range(6):
        c = (196, 160, 104) if k % 2 == 0 else (176, 138, 88)
        d.box(x - w / 2 + (k + 0.5) * w / 6, y, z, w / 6 + 0.005, dp, 0.03 * v, c)
def desk(d, x, y, z, v):
    # meja rendah, lembaran dan pena (penulis)
    d.box(x, y, z, 0.8, 0.5, 0.16 * v, (128, 94, 62), top=(150, 112, 74))
    d.box(x - 0.08, y, z + 0.16 * v, 0.44, 0.32, 0.015, (244, 236, 212), rot=0.12)
    d.box(x + 0.27, y + 0.02, z + 0.16 * v, 0.34, 0.03, 0.03, (70, 50, 38), rot=1.2)
    d.box(x + 0.3, y - 0.17, z + 0.16 * v, 0.09, 0.09, 0.07 * v, (40, 36, 40), top=(20, 18, 22))
def food(d, x, y, z, v):
    # hidangan: dulang, mangkuk, roti, kurma (blok)
    d.pyramid(x, y, z + 0.03, 0.42 * v, 0.02, (176, 132, 70), n=10, ds=True)
    d.box(x - 0.12, y + 0.05, z + 0.05, 0.2 * v, 0.2 * v, 0.09 * v, (226, 214, 190), top=(206, 150, 90), rot=0.4)
    d.pyramid(x + 0.15, y + 0.1, z + 0.05, 0.13 * v, 0.03, (222, 190, 130), n=8, ds=True)
    for k in range(5): d.box(x + 0.05 + 0.07 * math.cos(k * 1.26), y - 0.17 + 0.06 * math.sin(k * 1.26), z + 0.05, 0.06 * v, 0.035 * v, 0.035 * v, (98, 56, 36), rot=k * 0.7)
def lamp(d, glows, x, y, z, t, on=1.0, v=1.0):
    d.box(x, y, z, 0.14, 0.14, 0.3 * v, (120, 90, 62)); d.box(x, y, z + 0.3 * v, 0.19, 0.19, 0.05, (150, 112, 72))
    if on > 0.05:
        fl = (0.15 + 0.02 * math.sin(t * 13)) * on; d.pyramid(x, y, z + 0.35 * v, 0.065, fl, (255, 196, 90), n=6, emit=True); glows.append((x, y, z + 0.46, on * (1.0 + 0.12 * math.sin(t * 9))))
def stall(d, hgt, x, y, v, k=0):
    # gerai pasar: meja, barang blok, teduhan kain
    z = hgt(x, y); cols = [(196, 92, 64), (70, 132, 150), (206, 170, 84), (110, 150, 96)]
    d.box(x, y, z, 1.1, 0.6, 0.34 * v, (140, 104, 70), top=(160, 122, 84))
    for i in range(4): d.box(x - 0.36 + 0.24 * i, y, z + 0.34 * v, 0.16, 0.3, (0.1 + 0.05 * ((i + k) % 3)) * v, cols[(i + k) % 4])
    for ax in (-0.55, 0.55):
        for ay in (-0.36, 0.36): d.box(x + ax, y + ay, z, 0.06, 0.06, 0.95 * v, TRUNK)
    c = cols[(k + 1) % 4]; zz = z + 0.96 * v
    d.quad((x - 0.65, y - 0.45, zz), (x + 0.65, y - 0.45, zz), (x + 0.65, y + 0.45, zz + 0.12), (x - 0.65, y + 0.45, zz + 0.12), c, ds=True)
