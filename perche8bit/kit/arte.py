"""Mattoncini della pixel art: colori, testi, palazzi, tronchi, personaggi. Tela 180x320 (Short) o 320x180 (lungo), ingrandita 6 volte."""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

from formato import W, H
F8 = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font/ps2p.ttf'), 8, layout_engine=ImageFont.Layout.BASIC)
F16 = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font/ps2p.ttf'), 16, layout_engine=ImageFont.Layout.BASIC)

NERO = (20, 16, 30); NOTTE = (29, 27, 58); BLU = (41, 54, 111); BLU2 = (59, 93, 201); AZZ = (65, 166, 246)
CIANO = (150, 235, 247); BIANCO = (246, 244, 236); GRIGIO = (148, 176, 194); GRIG2 = (86, 108, 134)
VIOLA = (93, 39, 93); ROSSO = (190, 62, 78); ARANCIO = (239, 125, 87); GIALLO = (255, 205, 117); VERDE = (76, 200, 96)
VERD2 = (37, 113, 88)
LEG = dict(o=(43, 22, 20), l=(232, 176, 104), m=(186, 124, 66), d=(146, 90, 48), s=(104, 60, 36))
FANGO = (64, 50, 54); FANGO_L = (84, 66, 66); FANGO_D = (46, 36, 44)


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def text(d, s, x, y, col=BIANCO, size=8, al='l', out=None):
    f = F8 if size == 8 else F16
    w = len(s) * size
    if al == 'c': x = x - w // 2
    if al == 'r': x = x - w
    d.fontmode = '1'
    if out:
        r = 1 if size == 8 else 2
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 2):
                if dx or dy: d.text((x + dx, y + dy), s, font=f, fill=out)
    d.text((x, y), s, font=f, fill=col)


def box(d, righe, t, y=32, vel=30, x0=8, x1=171, freccia=True):
    """riquadro da videogioco: il testo si scrive da solo"""
    h = len(righe) * 12 + 11
    a = ease(t / .12)
    ym = y + h / 2
    ya, yb = int(ym - h / 2 * a), int(ym + h / 2 * a)
    if yb - ya < 6: return
    d.rectangle((x0, ya, x1, yb), fill=NERO)
    d.rectangle((x0 + 1, ya + 1, x1 - 1, yb - 1), outline=BIANCO)
    d.rectangle((x0 + 2, ya + 2, x1 - 2, yb - 2), outline=BIANCO)
    d.rectangle((x0 + 3, ya + 3, x1 - 3, yb - 3), fill=(28, 30, 78))
    for px, py in ((x0, ya), (x1, ya), (x0, yb), (x1, yb)): d.point((px, py), fill=BIANCO)
    if a < 1: return
    n = int((t - .12) * vel)
    for i, r in enumerate(righe):
        if n <= 0: break
        text(d, r[:n], x0 + 6, y + 7 + i * 12)
        n -= len(r)
    if n > 0 and freccia and int(t * 2.5) % 2 == 0:
        cx = x1 - 9; cy = yb - 7
        d.polygon([(cx - 3, cy), (cx + 3, cy), (cx, cy + 3)], fill=GIALLO)


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def sfuma(w, h, cols):
    """sfumatura a puntini, come nei vecchi giochi"""
    v = np.linspace(0, len(cols) - 1.001, h)[:, None] * np.ones((1, w))
    b = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    k = np.floor(v).astype(int); k = np.minimum(k + ((v - k) > b), len(cols) - 1)
    return Image.fromarray(np.array(cols, 'u1')[k])


def terra(w, h, seed=1, base=FANGO, lu=FANGO_L, sc=FANGO_D):
    im = Image.new('RGB', (w, h), base); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(w * h // 38):
        x, y = r.randrange(w), r.randrange(h); n = r.choice((1, 2, 2, 3))
        d.line((x, y, x + n, y), fill=r.choice((lu, sc, sc)))
    for _ in range(w * h // 700):
        x, y = r.randrange(w), r.randrange(h)
        d.rectangle((x, y, x + 2, y + 1), fill=lu); d.point((x, y), fill=tuple(min(255, c + 22) for c in lu))
    return im


def scuro(im, k):
    a = np.asarray(im).astype(float); a[..., :3] = np.minimum(255, a[..., :3] * k)
    return Image.fromarray(a.astype('u1'), im.mode)


def spr(righe, col, flip=False):
    h, w = len(righe), max(map(len, righe)); im = Image.new('RGBA', (w, h))
    for y, r in enumerate(righe):
        for x, c in enumerate(r):
            if c in col: im.putpixel((x, y), (*col[c], 255))
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def paste(im, s, x, y):
    im.paste(s, (int(round(x)), int(round(y))), s)


_pali = {}
def palo(h, w=9, seed=0, k=1.0):
    """tronco appuntito verso il basso"""
    key = (h, w, seed, round(k, 2))
    if key in _pali: return _pali[key]
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); r = random.Random(seed * 7 + w)
    d.rectangle((0, 1, w - 1, h - 1), fill=(*LEG['m'], 255))
    d.rectangle((1, 1, max(1, w // 5), h), fill=(*LEG['l'], 255))
    d.rectangle((w - 1 - w // 3, 1, w - 2, h), fill=(*LEG['d'], 255)); d.line((w - 2, 1, w - 2, h), fill=(*LEG['s'], 255))
    for _ in range(h // 9):
        x = r.randrange(2, w - 2); y = r.randrange(5, max(6, h - 8)); d.line((x, y, x, y + r.randrange(2, 5)), fill=(*LEG['s'], 255))
    for _ in range(max(1, h // 40)):
        y = r.randrange(8, max(9, h - 12)); x = w // 2; d.rectangle((x - 1, y, x, y + 1), fill=(*LEG['o'], 255)); d.point((x - 2, y), fill=(*LEG['l'], 255))
    d.line((0, 1, 0, h), fill=(*LEG['o'], 255)); d.line((w - 1, 1, w - 1, h), fill=(*LEG['o'], 255))
    d.line((1, 0, w - 2, 0), fill=(*LEG['o'], 255)); d.rectangle((1, 1, w - 2, 2), fill=(246, 208, 146, 255)); d.line((2, 2, w - 3, 2), fill=(*LEG['m'], 255)); d.line((1, 3, w - 2, 3), fill=(*LEG['s'], 255))
    a = np.array(im); tip = min(h - 5, w)
    for i in range(tip):
        y = h - 1 - i; half = (i + 1) / tip * w / 2
        for x in range(w):
            q = abs(x - (w - 1) / 2)
            if q > half: a[y, x] = 0
            elif q > half - 1.01: a[y, x, :3] = LEG['o']
    a = a.astype(float); a[..., :3] = np.minimum(255, a[..., :3] * k); im = Image.fromarray(a.astype('u1'))
    _pali[key] = im
    return im


FIN_G = ["....t....", "...ttt...", "..ttttt..", "..tgggt..", ".ttgggtt.", ".tggbggt.", ".tggbggt.", ".tggbggt.", ".tggbggt.",
         ".tggbggt.", ".tggbggt.", "ttttttttt", "t.t.t.t.t", "ttttttttt"]
FIN_P = ["..t..", ".ttt.", "ttgtt", "tgggt", "tgggt", "tgggt", "tgggt", "ttttt"]
PORTA = ["....ttttt....", "..ttsssssst..", ".ttsssssssst.", "ttsssssssssst", "tssssssssssst", "tssssssssssst", "tsswwwwwwwsst",
         "tswwwwswwwwst", "tswwwwswwwwst", "tswwwwswwwwst", "tswwwwswwwwst", "tswwwwswwwwst", "tswwwwswwwwst", "tswwwwswwwwst"]
VETRO = (40, 44, 92); LUCE = (255, 214, 120)


def finestra(gr, acc, trim=BIANCO):
    g = LUCE if acc else VETRO
    return spr(FIN_G if gr else FIN_P, dict(t=trim, g=g, b=(190, 130, 60) if acc else (70, 84, 150)))


MURI = [((196, 78, 74), (160, 56, 66), (222, 112, 92)), ((226, 150, 84), (190, 112, 66), (246, 184, 112)),
        ((226, 156, 150), (190, 116, 124), (246, 190, 176)), ((236, 208, 158), (200, 164, 120), (252, 234, 194)), ((150, 100, 112), (116, 72, 94), (184, 132, 136))]


def piano(w, h, muro, n, gr, acc=(), seed=0, porta=False):
    """un piano di palazzo"""
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); m, s, l = muro; r = random.Random(seed)
    d.rectangle((0, 0, w - 1, h - 1), fill=m)
    for _ in range(w * h // 40):
        x, y = r.randrange(w - 2), r.randrange(h); d.line((x, y, x + r.choice((1, 2)), y), fill=r.choice((s, l)))
    d.line((0, 0, 0, h), fill=l); d.rectangle((w - 2, 0, w - 1, h), fill=s)
    d.line((0, h - 1, w, h - 1), fill=BIANCO); d.line((0, h - 2, w, h - 2), fill=s)
    fw = 9 if gr else 5; fh = len(FIN_G if gr else FIN_P)
    for i in range(n):
        x = round((i + .5) * w / n - fw / 2)
        if porta and i == n // 2:
            p = spr(PORTA, dict(t=BIANCO, s=(48, 30, 44), w=(96, 58, 44))); im.paste(p, (w // 2 - 6, h - 14), p); continue
        f = finestra(gr, i in acc); im.paste(f, (x, (h - 2 - fh) // 2 + (0 if gr else 0)), f)
    return im


def tetto(w, muro, h=9):
    im = Image.new('RGBA', (w + 4, h + 9)); d = ImageDraw.Draw(im)
    for i in range(h):
        k = max(0, (h - i) - 2); c = (200, 92, 66) if i % 3 else (150, 58, 56)
        d.line((k, 9 + i, w + 3 - k, 9 + i), fill=c)
        for x in range(k + (i % 2) * 2, w + 3 - k, 4): d.point((x, 9 + i), fill=(232, 132, 88))
    d.line((0, h + 8, w + 3, h + 8), fill=BIANCO)
    x = w - 10; d.rectangle((x, 3, x + 3, 11), fill=muro[1]); d.polygon([(x - 2, 0), (x + 5, 0), (x + 3, 4), (x, 4)], fill=(236, 208, 158)); d.line((x - 2, 0, x + 5, 0), fill=(150, 58, 56))
    return im


def palazzo(w, piani, fh, im_muro, n, gr=False, acc=0.0, seed=0):
    muro = MURI[im_muro]; r = random.Random(seed); T = tetto(w, muro, 7 if not gr else 9); h = T.height + piani * fh
    im = Image.new('RGBA', (w + 4, h)); im.paste(T, (0, 0), T)
    for p in range(piani):
        a = [i for i in range(n) if r.random() < acc]
        q = piano(w, fh, muro, n, gr, a, seed + p, porta=(p == piani - 1 and n % 2 == 1 and (gr or w > 26) and fh > 15)); im.paste(q, (2, T.height + p * fh), q)
    return im


def campanile(h, k=1.0):
    w = 15; im = Image.new('RGBA', (w + 2, h)); d = ImageDraw.Draw(im); m, s, l = MURI[0]
    d.polygon([(8, 5), (15, 24), (1, 24)], fill=(76, 150, 120)); d.polygon([(8, 5), (15, 24), (9, 24)], fill=(44, 104, 96)); d.line((8, 0, 8, 5), fill=GIALLO); d.point((7, 2), fill=GIALLO); d.point((9, 2), fill=GIALLO)
    d.rectangle((1, 25, 15, 28), fill=BIANCO); d.rectangle((2, 29, 14, 40), fill=(236, 208, 158))
    for x in (3, 7, 11): d.rectangle((x, 31, x + 2, 40), fill=(48, 30, 60))
    d.rectangle((1, 41, 15, 42), fill=BIANCO); d.rectangle((2, 43, 14, h), fill=m); d.line((5, 43, 5, h), fill=s); d.line((8, 43, 8, h), fill=s); d.line((11, 43, 11, h), fill=s); d.line((2, 43, 2, h), fill=l)
    return scuro(im, k)


P = dict(k=NERO, p=(240, 190, 150), q=(206, 146, 112), w=BIANCO, r=ROSSO, y=GIALLO, o=(214, 160, 84), b=BLU, B=BLU2, n=(92, 58, 44), g=GRIG2, G=GRIGIO, v=VERDE)
GONDOLIERE = ["...yyyy...", ".yyyyyyyy.", "...rrrr...", "...pppk...", "...pppp...", "..wwwwww..", ".prrrrrrp.", ".pwwwwwwp.", ".prrrrrrp.", "..wwwwww..", "...kkkk...", "...k..k...", "...k..k..."]
OPERAIO_SU = ["p...nn...p", "p..nnnn..p", "w..pppk..w", "w..pppp..w", "ww.wwww.ww", ".wwwwwwww.", "..rrrrrr..", "..rwwwwr..", "..wwwwww..", "..bbbbbb..", "..bbbbbb..", "..bb..bb..", "..bb..bb..", "..bb..bb..", "..nn..nn..", "..nn..nn.."]
OPERAIO_GIU = ["..........", "...nn.....", "..nnnn....", "..pppk....", "..pppp....", ".wwwwww...", "wwwwwwww..", "wrrrrrrww.", "w.wwwww.ww", "w.wwwww..p", "p.bbbbb..p", "..bbbbbb..", "..bb..bb..", "..bb..bb..", "..nn..nn..", "..nn..nn.."]
OPERAIO_FERMO = ["...nnnn...", "..nnnnnn..", "...pppk...", "...pppp...", "..wwwwww..", ".wwwwwwww.", ".wrrrrrrw.", ".w.wwww.w.", ".w.wwww.w.", ".p.bbbb.p.", "...bbbb...", "...b..b...", "...b..b...", "...b..b...", "...n..n...", "...n..n..."]
GABBIANO = [["....ww....", "...wkwoo..", "...www....", "ggwwww....", ".gggww....", "...o.o...."], ["..g.......", "..gg.ww...", "...ggkwoo.", "....www...", "...wwww...", ".........."]]
FUNGO = [["..vvvvvv..", ".vVvvvvVv.", "vvvvVvvvvv", "vVvvvvvVvv", "vvvvvvvvvv", "..wwwwww..", "..wkwwkw..", "..wwwwww..", "..wwkkww..", "..w....w.."], ["..........", "..vvvvvv..", ".vVvvvvVv.", "vvvvVvvvvv", "vvvvvvvVvv", "..wwwwww..", "..wkwwkw..", "..wwwwww..", "..wwkkww..", ".w......w."]]
FUNGO_KO = ["..........", "..vvvvvv..", ".vVvvvvVv.", "vvvvVvvvvv", "vvvvvvvvvv", "..wwwwww..", "..kwkkwk..", "..wkwwkw..", "..kwkkwk..", "..wwwwww.."]
TARLO = [["..a....a..", "...a..a...", "..tttttt..", ".tkttttkt.", ".tttttttt.", "TTTTTTTTTT", ".tttttttt.", "TTTTTTTTTT", ".tttttttt.", "a.a.aa.a.a"], [".a......a.", "..a....a..", "..tttttt..", ".tkttttkt.", ".tttttttt.", "TTTTTTTTTT", ".tttttttt.", "TTTTTTTTTT", ".tttttttt.", ".a.a..a.a."]]
TARLO_KO = ["..a....a..", "...a..a...", "..kttttk..", ".tkttttkt.", "..kttttk..", "TTTTTTTTTT", ".tttttttt.", "TTTTTTTTTT", ".tttttttt.", "a..a..a..a"]
CF = dict(P, v=(178, 92, 206), V=(236, 180, 250)); CT = dict(P, t=(232, 146, 60), T=(150, 74, 40), a=NERO)
BATT = [["..cccc..", ".cCcccc.", "ckcckccc", "cccccccc", ".cccccc.", "..c..c.."], ["..cccc..", ".cCcccc.", "ckcckccc", "cccccccc", ".cccccc.", ".c....c."]]
CB = dict(k=NERO, c=(76, 200, 150), C=(200, 255, 220))
CASONE = ["........ss........", ".......syys.......", "......syyyys......", ".....syYyyyys.....", "....syyyyYyyys....", "...syYyyyyyyyys...", "..syyyyyYyyyyyys..", ".syyYyyyyyyyYyyys.", "ssssssssssssssssss", "..nnnnnnnnnnnnnn..", "..nmmmmmddmmmmmn..", "..nmkkmmddmmkkmn..", "..nmkkmmddmmkkmn..", "..nmmmmmddmmmmmn.."]
CC = dict(s=(150, 104, 60), y=(214, 170, 96), Y=(240, 206, 136), n=(70, 44, 40), m=(170, 116, 74), d=(60, 36, 40), k=(40, 44, 92))


def gondola():
    im = Image.new('RGBA', (52, 24)); d = ImageDraw.Draw(im)
    for x in range(50):
        u = (x - 25) / 25; y = 20 - round(9 * abs(u) ** 2.6)
        d.line((x, y - (3 if abs(u) < .8 else 2), x, y), fill=(24, 20, 38))
        if abs(u) < .85: d.point((x, y - 3), fill=(92, 84, 130))
        if x % 9 == 4 and abs(u) < .7: d.point((x, y - 1), fill=GIALLO)
    d.line((0, 5, 0, 12), fill=GRIGIO); d.line((1, 4, 3, 4), fill=GRIGIO)
    for y in (6, 8, 10): d.line((0, y, 2, y), fill=GRIGIO)
    d.rectangle((17, 14, 27, 16), fill=ROSSO); d.line((17, 13, 27, 13), fill=(222, 112, 92)); d.line((17, 13, 17, 16), fill=GIALLO)
    g = spr(GONDOLIERE, P); im.paste(g, (33, 2), g); d.line((33, 8, 28, 22), fill=LEG['l']); d.line((33, 8, 43, 2), fill=LEG['l'])
    return im


def acqua(d, x0, x1, y0, y1, t, c1=BLU2, c2=AZZ, c3=CIANO):
    d.rectangle((x0, y0, x1, y1), fill=c1)
    for y in range(y0, y1 + 1):
        k = (y - y0)
        for j in range(3):
            L = 5 + (y * 7 + j * 5) % 9; sp = (4 + (y * 3 + j) % 5) * (1 if (y + j) % 2 else -1)
            x = x0 + ((y * 37 + j * 71 + int(t * sp)) % (x1 - x0 + 20)) - 10
            a, b = max(x0, x), min(x1, x + L)
            if b > a and (y + j) % 2 == 0: d.line((a, y, b, y), fill=c2 if k > 1 else c3)
    for x in range(x0, x1 + 1):
        if (x + int(t * 5)) % 11 < 7: d.point((x, y0), fill=c3)


def pietra(d, x, y, w, h, seed=0):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=(222, 220, 210)); d.line((x, y, x + w - 1, y), fill=(255, 255, 250)); d.line((x, y, x, y + h - 1), fill=(255, 255, 250))
    d.line((x, y + h - 1, x + w - 1, y + h - 1), fill=(150, 150, 160)); d.line((x + w - 1, y, x + w - 1, y + h - 1), fill=(150, 150, 160))
    r = random.Random(seed)
    for _ in range(w * h // 30):
        a, b = r.randrange(x + 2, max(x + 3, x + w - 3)), r.randrange(y + 2, max(y + 3, y + h - 2)); d.line((a, b, a + 1, b), fill=(192, 190, 186))


def tavola(d, x, y, w, h=4):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=LEG['m']); d.line((x, y, x + w - 1, y), fill=LEG['l']); d.line((x, y + h - 1, x + w - 1, y + h - 1), fill=LEG['o'])
    for i in range(x + 5, x + w - 6, 17): d.line((i, y + 1 + (i % 2), i + 7, y + 1 + (i % 2)), fill=LEG['d'])
    d.point((x + 1, y + 1), fill=LEG['o']); d.point((x + w - 2, y + 1), fill=LEG['o'])


def nuvola(d, x, y, c=BIANCO, k=1):
    d.rectangle((x, y + 4, x + 26 * k, y + 7), fill=c); d.rectangle((x + 4, y + 1, x + 14 * k, y + 5), fill=c); d.rectangle((x + 12, y + 2, x + 21 * k, y + 5), fill=c)


def ponte():
    """Ponte di Rialto semplificato: un solo arco, portici e corpo centrale"""
    w, h = 132, 62; im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); st = (232, 226, 212); so = (184, 176, 170)
    prof = lambda x: 24 + abs(x - 66) / 66 * 20
    for x in range(w):
        y = prof(x); d.line((x, y, x, h), fill=st)
        if x % 7 == 0: d.line((x, y + 5, x, y + 7), fill=so)
    for y in range(34, h, 5):
        for x in range((y % 2) * 5, w, 11): d.line((x, y, x + 2, y), fill=so)
    for x in range(w):
        y = prof(x); d.line((x, y, x, y + 1), fill=(255, 255, 250)); d.point((x, y + 3), fill=so); d.point((x, y + 8), fill=so)
    a = np.array(im)
    for x in range(w):
        q = (x - 66) / 46
        if abs(q) < 1:
            y = h - math.sqrt(1 - q * q) * 27; a[int(y):, x] = 0; a[int(y) - 2:int(y), x, :3] = so; a[int(y) - 3:int(y) - 2, x, :3] = (255, 255, 250)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for sx in (-1, 1):
        for i in range(5):
            cx = 66 + sx * (15 + i * 9); y = int(prof(cx))
            d.rectangle((cx - 4, y - 12, cx + 4, y), fill=st); d.rectangle((cx - 2, y - 8, cx + 2, y), fill=(70, 50, 84)); d.point((cx - 2, y - 8), fill=st); d.point((cx + 2, y - 8), fill=st)
            d.line((cx - 5, y - 13, cx + 5, y - 13), fill=(255, 255, 250)); d.line((cx - 4, y - 14, cx + 4, y - 14), fill=(200, 92, 66)); d.line((cx - 3, y - 15, cx + 3, y - 15), fill=(200, 92, 66))
    d.rectangle((57, 5, 75, 25), fill=st); d.rectangle((61, 12, 71, 25), fill=(70, 50, 84)); d.line((62, 11, 70, 11), fill=(70, 50, 84)); d.line((56, 5, 76, 5), fill=(255, 255, 250)); d.polygon([(56, 4), (76, 4), (66, 0)], fill=st); d.line((56, 4, 66, 0), fill=(255, 255, 250)); d.line((66, 0, 76, 4), fill=so)
    return im
