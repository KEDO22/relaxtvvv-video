"""Mondo comune: cieli, terreni, cartelli, frecce, Otto l'esploratore, passanti, polvere, mappa d'Italia."""
from arte import *
from formato import W, H, LUNGO
CT = lambda h: sfuma(W, h, [(44, 30, 84), (92, 42, 104), (170, 58, 104), (226, 96, 88), (248, 156, 96), (255, 214, 140)])
CG = lambda h: sfuma(W, h, [(70, 150, 230), (104, 184, 244), (150, 214, 250), (206, 238, 246)])
CN = lambda h: sfuma(W, h, [(12, 12, 34), (18, 20, 54), (28, 32, 84), (50, 48, 118), (84, 66, 140)])
_c = {}
def cielo(im, tipo, h):
    k = (tipo.__name__ if hasattr(tipo, '__name__') and tipo.__name__ != '<lambda>' else id(tipo), h)
    if k not in _c: _c[k] = tipo(h)
    im.paste(_c[k], (0, 0))
SAB = ((206, 172, 116), (228, 200, 146), (176, 140, 92)); ARG = ((104, 98, 104), (126, 120, 124), (82, 76, 86)); TUF = ((206, 168, 92), (230, 198, 124), (172, 134, 70)); ROM = ((112, 82, 66), (138, 104, 80), (88, 62, 54))
FAN = terra(W + 700, 420, 3); SABB = terra(W + 60, 200, 12, *SAB); ARGI = terra(W + 60, 220, 13, *ARG); TUFO = terra(W + 60, 340, 14, *TUF); TROM = terra(W + 60, 420, 15, *ROM); ERBA = (92, 160, 84)
def bordo(d, y, x0=0, x1=W, c=ERBA, c2=(128, 194, 104)):
    d.rectangle((x0, y, x1, y + 3), fill=c); d.line((x0, y, x1, y), fill=c2)
    for x in range(x0, x1, 3): d.point((x, y + 4 + (x * 7 % 3)), fill=c)
def nuvole(d, t, L=((20, 50), (120, 62), (230, 46), (290, 70)), c=BIANCO):
    for i, (x, y) in enumerate(L): nuvola(d, (x + t * (1.5 + i * .7)) % (W + 40) - 32, y, c)
def stelline(d, t, n=70, h=110):
    r = random.Random(8)
    for i in range(n):
        x, y, f = r.randrange(W), r.randrange(h), r.random() * 6
        if math.sin(t * 2 + f) > -.4: d.point((x, y), fill=BIANCO if f > 2 else GRIGIO)
def cartello(d, x, y, s, col=BIANCO, fondo=NERO, size=8, bordo_=None, al='c'):
    w = len(s) * size; x0 = x - w // 2 if al == 'c' else x if al == 'l' else x - w
    d.rectangle((x0 - 4, y - 3, x0 + w + 2, y + size + 1), fill=fondo)
    if bordo_: d.rectangle((x0 - 3, y - 2, x0 + w + 1, y + size), outline=bordo_)
    text(d, s, x0, y, col, size)
def freccia(d, x, y, dir='giu', c=GIALLO, r=5):
    P_ = dict(giu=[(-r, 0), (r, 0), (0, r)], su=[(-r, r), (r, r), (0, 0)], dx=[(0, -r), (0, r), (r, 0)], sx=[(r, -r), (r, r), (0, 0)])[dir]
    q = [(x + a, y + b) for a, b in P_]; d.polygon([(a, b + 1) for a, b in q], fill=NERO); d.polygon(q, fill=c)
def quota(d, x, y0, y1, s, c=GIALLO, lato='sx'):
    d.line((x, y0, x, y1), fill=c); d.line((x - 3, y0, x + 3, y0), fill=c); d.line((x - 3, y1, x + 3, y1), fill=c)
    text(d, s, x - 6 if lato == 'sx' else x + 6, (y0 + y1) // 2 - 4, c, 8, 'r' if lato == 'sx' else 'l', NERO)
# --- Otto, l'esploratore
_o1 = ["....yyyy....", "...yyyyyyw..", "..yyyyyyyyw.", "..oooooooo..", "...pppkpk...", "...pppppp...", "....pppp....", "..rrrrrrrr..", ".rrbrrrrbrr.", ".p.bbbbbb.p.", "...bbbbbb...", "...bb..bb...", "...bb..bb...", "..nnn..nnn.."]
_o2 = _o1[:11] + ["..bb....bb..", ".bb......bb.", "nn.......nn."]
_o3 = _o1[:7] + ["p.rrrrrrrr.p", "rrrbrrrrbrrr", "...bbbbbb..."] + _o1[10:]
def otto(im, x, y, posa=0, flip=False): paste(im, spr({0: _o1, 1: _o2, 2: _o3}[posa], P, flip), x, y - 14)
def ottocammina(im, x, y, t, flip=False): otto(im, x, y, int(t * 7) % 2, flip)
_g = ["..hhh..", ".hhhhh.", "..ppk..", "..ppp..", ".ccccc.", "ccccccc", "p.ccc.p", "..jjj..", "..j.j..", "..j.j..", "..n.n.."]
_g2 = _g[:8] + [".j...j.", ".j...j.", "n....n."]; _g3 = _g[:2] + ["p.ppk.p", "c.ppp.c", "ccccccc", ".ccccc.", "..ccc.."] + _g[7:]
VEST = [((190, 62, 78), (41, 54, 111), (92, 58, 44)), ((76, 200, 96), (86, 108, 134), (40, 30, 40)), ((255, 205, 117), (93, 39, 93), (200, 150, 80)), ((65, 166, 246), (60, 60, 80), (150, 60, 40)), ((178, 92, 206), (41, 54, 111), (30, 24, 34)), ((239, 125, 87), (37, 113, 88), (220, 180, 110))]
def tizio(im, x, y, k=0, posa=0, flip=False):
    c, j, h = VEST[k % 6]; paste(im, spr({0: _g, 1: _g2, 2: _g3}[posa], dict(P, c=c, j=j, h=h), flip), x, y - 11)
def folla(im, L, y, t):
    for i, (x0, v) in enumerate(L):
        x = (x0 + v * t) % (W + 20) - 10; tizio(im, x, y, i, int(t * 6 + i) % 2, v < 0)
def scintille(d, x, y, u, n=8, c=GIALLO, v=70):
    if 0 <= u < .2:
        for i in range(n): a = i / n * 6.28; r = 5 + u * v; xx, yy = x + math.cos(a) * r, y + math.sin(a) * r * .7; d.rectangle((xx, yy, xx + 1, yy + 1), fill=c)
def polvere(d, x, y, u, n=14, c=(206, 178, 140), w=60, dur=.7):
    if 0 <= u < dur:
        for i in range(n): xx = x + (i / (n - 1) - .5) * w * (1 + u * 1.6); yy = y - 34 * u * (1 + (i * 7 % 5) * .2) + 70 * u * u; r = 2 - int(u * 2); d.rectangle((xx, yy, xx + r, yy + r), fill=c)
def scuoti(t, L, dur=.09): return 1 if any(0 <= t - q < dur for q in L) else 0
def targa(d, n, nome): cartello(d, 6, H - 12, f'{n} {nome}', GIALLO, NERO, 8, None, 'l')
# mappa
_pen = [(7.5,43.8),(7.0,44.2),(6.9,44.9),(6.7,45.1),(7.0,45.8),(7.9,45.95),(8.4,46.35),(8.9,45.85),(9.3,46.4),(10.1,46.3),(10.5,46.8),(11.2,46.95),(12.1,47.05),(12.4,46.75),(13.7,46.5),(13.5,45.95),(13.8,45.6),(13.1,45.65),(12.35,45.35),(12.35,44.9),(12.3,44.3),(12.7,43.95),(13.6,43.5),(14.0,42.7),(14.7,42.1),(15.3,41.9),(16.15,41.85),(15.95,41.5),(16.9,41.1),(18.0,40.65),(18.5,40.15),(18.35,39.8),(17.95,40.1),(17.2,40.45),(16.8,40.3),(16.55,39.75),(17.1,39.4),(17.1,38.95),(16.55,38.7),(16.5,38.35),(16.05,37.95),(15.65,38.0),(15.9,38.6),(16.2,38.85),(15.95,39.5),(15.6,40.05),(14.95,40.25),(14.8,40.65),(14.35,40.6),(14.2,40.85),(13.7,41.25),(12.9,41.25),(12.2,41.8),(11.6,42.25),(11.0,42.45),(10.5,42.95),(10.3,43.5),(10.1,44.0),(9.3,44.25),(8.8,44.4),(8.2,44.0)]
_sic = [(12.45,37.95),(12.7,38.15),(13.4,38.2),(14.5,38.05),(15.6,38.25),(15.2,37.6),(15.3,37.1),(15.1,36.65),(14.4,36.8),(13.6,37.15),(12.6,37.55)]
_sar = [(8.2,40.95),(8.8,40.95),(9.2,41.25),(9.65,40.9),(9.8,40.5),(9.65,39.9),(9.55,39.15),(9.0,38.95),(8.6,38.9),(8.4,39.2),(8.5,39.9),(8.15,40.6)]
KM = 12.2
def geo(lo, la, ox=34, oy=46): return (ox + (lo - 6.5) * .745 * KM, oy + (47.2 - la) * KM)
CIT = dict(VENEZIA=(12.33, 45.43), PISA=(10.4, 43.72), ROMA=(12.48, 41.9), NAPOLI=(14.25, 40.85))
def mappa():
    im = Image.new('RGB', (W, H), (34, 58, 128)); d = ImageDraw.Draw(im)
    for y in range(0, H, 6):
        for x in range((y // 6 % 2) * 9, W, 18): d.line((x, y, x + 3, y), fill=(52, 84, 164))
    m = Image.new('L', (W, H)); q = ImageDraw.Draw(m)
    for p in (_pen, _sic, _sar): q.polygon([geo(*a) for a in p], fill=255)
    for dy in (3, 2, 1): im.paste((150, 104, 60), (0, dy), m)
    im.paste((118, 178, 96), (0, 0), m); a = np.array(im); M = np.array(m) > 0; r = np.random.RandomState(2)
    bo = M & ~np.roll(M, 1, 0); a[bo] = (176, 220, 130)
    for _ in range(420):
        x, y = r.randint(0, W - 2), r.randint(0, H - 1)
        if M[y, x] and M[y, x + 1]: a[y, x:x + 2] = (92, 150, 80)
    for lo, la in [(7.3, 45.6), (8.2, 46.1), (9.6, 46.2), (10.8, 46.4), (12, 46.6), (13, 46.4), (9.6, 44.5), (10.6, 44.2), (11.8, 43.8), (12.9, 43), (13.4, 42.4), (14.2, 41.8), (15, 41), (16, 40.4), (16.3, 39.2), (14.2, 37.8), (9.2, 40.2)]:
        x, y = map(int, geo(lo, la))
        for i in range(4): a[y + i - 3, x - i:x + i + 1] = (150, 140, 120) if i > 1 else (240, 240, 236)
    return Image.fromarray(a)
MAPPA = mappa() if LUNGO else None
def ascensore(im, d, cx, y, aperto=1.0):
    d.rectangle((cx - 15, y - 26, cx + 15, y + 3), fill=NERO); d.rectangle((cx - 14, y - 25, cx + 14, y + 2), fill=(200, 80, 66)); d.rectangle((cx - 11, y - 21, cx + 11, y), fill=(250, 226, 150)); d.line((cx - 11, y - 21, cx + 11, y - 21), fill=BIANCO)
    otto(im, cx - 6, y + 1); w = int(11 * (1 - aperto))
    if w > 0: d.rectangle((cx - 11, y - 21, cx - 11 + w, y), fill=GRIG2); d.rectangle((cx + 11 - w, y - 21, cx + 11, y), fill=GRIG2)
    d.rectangle((cx - 14, y + 1, cx + 14, y + 2), fill=(120, 44, 50))
