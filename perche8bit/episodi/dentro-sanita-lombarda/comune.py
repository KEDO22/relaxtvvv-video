"""Mattoncini di questo episodio: la Sette, le persone, la mappa, i fondali."""
from base import *
import mondo
ROS, VER, ARA, TEAL = (206, 58, 74), (76, 190, 110), (244, 132, 44), (64, 156, 160)
PEL4 = ((240, 190, 150), (206, 146, 112), (150, 100, 76), (240, 200, 166))
# --- persone
def pers(im, x, y, c=(65, 120, 200), j=(50, 50, 90), h=(70, 46, 40), posa=0, flip=False, k=2, p=(240, 190, 150)):
    q = spr({0: mondo._g, 1: mondo._g2, 2: mondo._g3}[posa], dict(P, c=c, j=j, h=h, p=p), flip); q = q.resize((q.width * k, q.height * k), 0); paste(im, q, x - q.width // 2, y - q.height)
_s = ["..hhh..", ".hhhhh.", "..ppk..", "..ppp..", ".ccccc.", "cyyyyyc", "p.ccc.p", "..jjj..", "..j.j..", "..y.y..", "..n.n.."]
def socc(im, x, y, posa=0, k=2, flip=False, h=(70, 46, 40), p=(240, 190, 150)):
    r = {0: _s, 1: _s[:8] + [".j...j.", ".y...y.", "n....n."], 2: _s[:2] + ["p.ppk.p", "c.ppp.c", "ccccccc", ".yyyyy.", "..ccc.."] + _s[7:]}[posa]; q = spr(r, dict(P, c=ARA, j=ARA, y=(250, 240, 150), h=h, n=(40, 36, 50), p=p), flip); q = q.resize((q.width * k, q.height * k), 0); paste(im, q, x - q.width // 2, y - q.height)
MED = dict(c=BIANCO, j=(90, 130, 180)); INF = dict(c=(90, 190, 200), j=(90, 190, 200), h=(150, 84, 50)); OSS = dict(c=(150, 110, 200), j=BIANCO, h=(40, 30, 40)); ALDO = dict(c=(120, 160, 110), j=(90, 90, 120), h=(226, 226, 230))
def dottore(im, x, y, posa=0, k=3, flip=False, h=(70, 50, 44)):
    pers(im, x, y, posa=posa, k=k, flip=flip, **{**MED, 'h': h}); d = ImageDraw.Draw(im)
    if posa != 2: d.line((x - 2 * k + 1, y - 7 * k, x, y - 5 * k), fill=NERO); d.line((x + 2 * k - 1, y - 7 * k, x, y - 5 * k), fill=NERO); d.rectangle((x - 1, y - 5 * k, x + 1, y - 5 * k + 2), fill=GRIGIO)
# --- la Sette e le altre
def amb(t=0, luci=True, n='7', occhi=True, c=ARA, umore=0):
    """84x48; umore 0 normale, 1 triste, 2 contenta"""
    im = Image.new('RGBA', (86, 48)); d = ImageDraw.Draw(im); b = (246, 246, 242)
    d.polygon([(2, 8), (56, 8), (64, 13), (72, 25), (82, 29), (82, 41), (2, 41)], fill=b, outline=NERO); d.rectangle((3, 37, 81, 40), fill=(196, 202, 212)); d.rectangle((3, 25, 81, 30), fill=c); [d.polygon([(x, 30), (x + 4, 25), (x + 7, 25), (x + 3, 30)], fill=(255, 206, 110)) for x in range(4, 79, 8)]; d.polygon([(68, 24), (73, 24), (77, 27), (72, 24)], fill=b)
    d.polygon([(50, 11), (62, 15), (70, 26), (50, 26)], fill=(130, 204, 236), outline=NERO); d.rectangle((30, 12, 44, 21), fill=(120, 196, 230), outline=NERO); d.line((33, 20, 39, 13), fill=BIANCO); d.line((47, 9, 47, 40), fill=GRIGIO); d.rectangle((11, 11, 15, 22), fill=ROS); d.rectangle((7, 15, 19, 18), fill=ROS); text(d, n, 26, 31, NERO, 8, 'c')
    if occhi:
        bl = (t * .5) % 1 > .93
        for x in (55, 62):
            if bl: d.line((x - 2, 20, x + 2, 20), fill=NERO)
            else: d.ellipse((x - 3, 16, x + 3, 23), fill=BIANCO, outline=NERO); d.rectangle((x, 19, x + 1, 21), fill=NERO)
        if umore == 1: d.line((51, 15, 56, 13), fill=NERO); d.line((60, 13, 65, 16), fill=NERO)
        d.arc((72, 30, 80, 37), *((180, 360) if umore == 1 else (0, 180)), fill=NERO)
    d.rectangle((79, 31, 82, 34), fill=GIALLO); d.rectangle((2, 31, 4, 35), fill=ROS)
    for x in (16, 66): d.ellipse((x - 7, 34, x + 7, 47), fill=NERO); d.ellipse((x - 3, 38, x + 3, 44), fill=GRIGIO); a = t * 12; d.line((x, 41, x + 3 * math.cos(a), 41 + 3 * math.sin(a)), fill=NERO)
    on = int(t * 7) % 2
    for k, x in enumerate((8, 50)): d.rectangle((x, 4, x + 7, 8), fill=(90, 190, 255) if luci and on == k else (40, 70, 150), outline=NERO)
    return im
def furgone(t, c=(90, 180, 120)): return amb(t, False, 'P', True, c, 2)
def met(im, x, y, q, flip=False, k=1):
    """appoggia q con le ruote su y"""
    if flip: q = q.transpose(Image.FLIP_LEFT_RIGHT)
    if k != 1: q = q.resize((int(q.width * k), int(q.height * k)), 0)
    paste(im, q, x - q.width // 2, y - q.height)
# --- fondali
def citta(im, d, t, ora='giorno', v=0, g=150):
    C = dict(giorno=[(70, 150, 230), (150, 214, 250), (214, 240, 246)], alba=[(70, 60, 130), (200, 100, 130), (255, 190, 130)], sera=[(36, 28, 76), (110, 52, 110), (226, 110, 96)], notte=[(10, 12, 32), (22, 26, 66), (54, 50, 112)])[ora]; im.paste(sfuma(W, g, C), (0, 0))
    if ora == 'notte': stelline(d, t, 60, 110)
    buio = ora in ('notte', 'sera')
    for k, (c, vv, hh) in enumerate((((74, 78, 130) if buio else (130, 170, 206), .3, 52), ((40, 38, 78) if buio else (96, 130, 170), .7, 32))):
        for i in range(13):
            x = (i * 34 - t * v * vv) % 442 - 60; h = hh + (i * 37 % 5) * 7; d.rectangle((x, g - h, x + 27, g), fill=c)
            for a in range(3):
                for b in range(h // 11):
                    if (a + b * 2 + i) % 3: d.rectangle((x + 4 + a * 8, g - h + 3 + b * 11, x + 7 + a * 8, g - h + 7 + b * 11), fill=(LUCE if buio or ora == 'alba' else (190, 220, 236)) if k else tuple(min(255, q + 24) for q in c))
    d.rectangle((0, g, W, H), fill=(58, 58, 78)); d.rectangle((0, g, W, g + 4), fill=(160, 158, 168)); [d.rectangle(((i * 40 - t * v * 1.6) % 360 - 30, g + 20, (i * 40 - t * v * 1.6) % 360 - 12, g + 22), fill=BIANCO) for i in range(9)]
def stanza(d, c=(246, 222, 184), c2=(238, 206, 162), p=(168, 116, 84), g=150):
    d.rectangle((0, 0, W, g), fill=c); [d.rectangle((x, 0, x + 9, g), fill=c2) for x in range(0, W, 20)]; d.rectangle((0, g - 5, W, g), fill=tuple(int(q * .8) for q in c2)); d.rectangle((0, g, W, H), fill=p); [d.line((0, y, W, y), fill=tuple(int(q * .84) for q in p)) for y in range(g + 7, H, 8)]
def piatto(d, c, c2, t=0, k=0):
    d.rectangle((0, 0, W, H), fill=c)
    if k == 0: [d.rectangle((0, y + int(t * 6) % 12, W, y + 5 + int(t * 6) % 12), fill=c2) for y in range(-12, H, 12)]
    elif k == 1: [d.line((x + int(t * 10) % 28, 0, x - 90 + int(t * 10) % 28, H), fill=c2, width=7) for x in range(-28, W + 120, 28)]
    elif k == 2: [d.rectangle((x + (y // 20 % 2) * 10 + 4, y + 4, x + (y // 20 % 2) * 10 + 7, y + 7), fill=c2) for y in range(0, H, 20) for x in range(-10, W, 20)]
def raggi(d, cx, cy, c, t, n=14):
    for i in range(n): a = i / n * 6.283 + t * .25; d.polygon([(cx, cy), (cx + math.cos(a) * 400, cy + math.sin(a) * 400), (cx + math.cos(a + 3.14 / n) * 400, cy + math.sin(a + 3.14 / n) * 400)], fill=c)
def ora_(d, s): cartello(d, 8, H - 15, s, GIALLO, NERO, 8, GIALLO, 'l')
def letto(im, x, y, t, k=1, **q):
    v = Image.new('RGBA', (66, 34)); d = ImageDraw.Draw(v); d.rectangle((3, 16, 60, 24), fill=BIANCO, outline=NERO); d.rectangle((20, 13, 60, 22), fill=(120, 170, 220), outline=NERO); d.rectangle((1, 6, 3, 32), fill=GRIG2); d.rectangle((60, 14, 62, 32), fill=GRIG2); d.rectangle((4, 11, 17, 17), fill=(226, 232, 240), outline=NERO); d.ellipse((6, 4, 17, 15), fill=q.get('p', (240, 190, 150)), outline=NERO); d.pieslice((5, 2, 17, 14), 150, 330, fill=q.get('h', (226, 226, 230))); d.point((13, 9), fill=NERO); d.line((12, 12, 15, 12), fill=NERO); paste(im, v.resize((66 * k, 34 * k), 0), x, y - 33 * k)
def goccia(d, x, y, k=1, c=ROS): d.ellipse((x - 3 * k, y - k, x + 3 * k, y + 5 * k), fill=c, outline=NERO if k > 2 else None); d.polygon([(x - 3 * k + 1, y + k), (x + 3 * k - 1, y + k), (x, y - 5 * k)], fill=c); d.rectangle((x - 2 * k, y + k, x - k, y + 2 * k), fill=(255, 170, 170))
def telefono(d, x, y, s, c=(44, 70, 120), k=0):
    """smartphone alto 60"""
    d.rounded_rectangle((x - 20, y - 34, x + 20, y + 34), 5, fill=(36, 38, 62), outline=NERO); d.rectangle((x - 16, y - 28, x + 16, y + 26), fill=c); d.rectangle((x - 4, y + 29, x + 4, y + 31), fill=GRIGIO)
    for i, r in enumerate(s.split('|')): text(d, r, x + 1, y - 18 + i * 12, GIALLO, 8, 'c')
def squilli(d, x, y, t, c=GIALLO, n=3):
    for i in range(n): r = 24 + ((t * 30 + i * 10) % (n * 10)); d.arc((x - r, y - r, x + r, y + r), 300, 360 + 20, fill=c); d.arc((x - r, y - r, x + r, y + r), 160, 240, fill=c)
def orologio(d, x, y, R, mi, c=BIANCO):
    d.ellipse((x - R, y - R, x + R, y + R), fill=c, outline=NERO, width=2); [d.rectangle((x + math.cos(a / 12 * 6.283) * (R - 4) - (a % 3 == 0), y + math.sin(a / 12 * 6.283) * (R - 4), x + math.cos(a / 12 * 6.283) * (R - 4), y + math.sin(a / 12 * 6.283) * (R - 4)), fill=NERO) for a in range(12)]; a = mi / 60 * 6.283 - 1.571; h = mi / 720 * 6.283 - 1.571; d.line((x, y, x + math.cos(h) * R * .5, y + math.sin(h) * R * .5), fill=NERO, width=3); d.line((x, y, x + math.cos(a) * R * .75, y + math.sin(a) * R * .75), fill=ROS, width=2)
def porta(d, x, y, w, h, c, u=0.0, luce=GIALLO):
    """u = quanto e' aperta"""
    d.rectangle((x - 3, y - h - 3, x + w + 3, y), fill=(60, 50, 60), outline=NERO); d.rectangle((x, y - h, x + w, y), fill=luce if u > 0 else c); q = int(w * (1 - u * .75)); d.polygon([(x, y - h), (x + q, y - h + int(6 * u)), (x + q, y - int(4 * u)), (x, y)], fill=c, outline=NERO); d.ellipse((x + q - 7, y - h // 2 - 2, x + q - 3, y - h // 2 + 2), fill=GIALLO, outline=NERO)
def timbro(im, x, y, s, c, ang=10, k=16):
    w = len(s) * k + 12; q = Image.new('RGBA', (w, k + 12)); d = ImageDraw.Draw(q); d.rectangle((0, 0, w - 1, k + 11), fill=(250, 246, 236, 255), outline=c, width=3); text(d, s, w // 2, 6, c, k, 'c'); q = q.rotate(ang, Image.NEAREST, expand=True); paste(im, q, x - q.width // 2, y - q.height // 2)
def palazzina(d, x, y, w=74, h=54, tetto=(150, 90, 170), muro=(250, 222, 160), s=None):
    d.rectangle((x, y - h, x + w, y), fill=muro, outline=NERO); d.polygon([(x - 6, y - h), (x + w + 6, y - h), (x + w - 10, y - h - 16), (x + 10, y - h - 16)], fill=tetto, outline=NERO)
    for r in range((h - 14) // 18):
        for c in range(w // 20):
            xx, yy = x + 7 + c * 20, y - h + (14 if s else 7) + r * 18
            if not (r == (h - 14) // 18 - 1 and abs(xx + 5 - x - w // 2) < 12): d.rectangle((xx, yy, xx + 9, yy + 10), fill=(110, 170, 210), outline=NERO)
    d.rectangle((x + w // 2 - 8, y - 20, x + w // 2 + 8, y), fill=(96, 58, 44), outline=NERO); d.rectangle((x + w // 2 - 6, y - 18, x + w // 2 + 6, y - 1), fill=(150, 210, 230)); s and cartello(d, x + w // 2, y - h + 3, s, BIANCO, (90, 50, 110))
def ospedale(d, x, y, w=120, h=80, notte=False):
    d.rectangle((x, y - h, x + w, y), fill=(226, 226, 232), outline=NERO); d.rectangle((x, y - h, x + w, y - h + 6), fill=ROS); [d.rectangle((x + 8 + c * 20, y - h + 26 + r * 18, x + 18 + c * 20, y - h + 37 + r * 18), fill=LUCE if notte else (120, 180, 220), outline=NERO) for r in range((h - 52) // 18 + 1) for c in range((w - 8) // 20)]; d.rectangle((x + w - 50, y - 26, x + w - 6, y), fill=(70, 80, 110), outline=NERO); d.line((x + w - 28, y - 26, x + w - 28, y), fill=NERO); d.rectangle((x + 8, y - h + 9, x + 22, y - h + 23), fill=BIANCO, outline=NERO); d.rectangle((x + 13, y - h + 11, x + 17, y - h + 21), fill=ROS); d.rectangle((x + 10, y - h + 14, x + 20, y - h + 18), fill=ROS); text(d, 'PRONTO SOCC.' if w > 124 else 'OSPEDALE', x + 27, y - h + 13, ROS)
# --- mappa
BASI = [(70, 108, 44), (172, 92, 42), (262, 130, 44)]; RSAp, OSPp = (112, 148), (196, 142); NOMI_ = ('7', '4', '9')
STRA = [[(70, 108), (84, 130), (112, 148)], [(112, 148), (150, 152), (196, 142)], [(70, 108), (120, 88), (172, 92)], [(172, 92), (190, 112), (196, 142)], [(196, 142), (232, 146), (262, 130)], [(172, 92), (226, 92), (262, 130)], [(-5, 92), (30, 116), (70, 108)], [(262, 130), (325, 112)], [(112, 148), (90, 185)], [(172, 92), (182, 50), (176, -5)], [(262, 130), (276, 185)]]
def _mappa(S, citta_, zc=1, seed=12):
    im = Image.new('RGB', (W, H), (122, 178, 96)); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(70): x, y = r.randrange(-10, W), r.randrange(-10, H); w, h = r.randrange(14, 36), r.randrange(8, 20); c = r.choice(((140, 192, 104), (108, 164, 90), (196, 196, 110), (164, 188, 100))); d.rectangle((x, y, x + w, y + h), fill=c); [d.line((x, yy, x + w, yy), fill=tuple(int(k * .93) for k in c)) for yy in range(y + 2, y + h, 3)]
    L = [(222 + 12 * math.sin(y / 19) - y * .25, y) for y in range(-5, 190, 5)]; d.line(L, fill=(92, 140, 84), width=12); d.line(L, fill=(70, 150, 216), width=8); d.line([(x - 1, y) for x, y in L], fill=(130, 200, 240), width=2)
    for s in S: d.line(s, fill=(96, 92, 108), width=7, joint='curve')
    for s in S: d.line(s, fill=(214, 208, 198), width=5, joint='curve')
    for _ in range(110):
        x, y = r.randrange(W), r.randrange(H)
        if im.getpixel((x, y))[2] < 115 and im.getpixel((min(W - 1, x + 4), y))[2] < 115: d.ellipse((x - 2, y - 3, x + 3, y + 2), fill=(56, 120, 76)); d.point((x, y - 2), fill=(110, 180, 110))
    for cx, cy in citta_:
        for i in range(8): a = i / 8 * 6.28 + cx; x, y = int(cx + math.cos(a) * (17 + i % 3 * 5) * zc), int(cy + math.sin(a) * (12 + i % 2 * 6) * zc); d.rectangle((x - 3, y - 2, x + 3, y + 3), fill=(236, 214, 176)); d.rectangle((x - 3, y - 3, x + 3, y), fill=(200, 92, 66)); d.line((x - 3, y - 3, x + 3, y - 3), fill=(236, 140, 96))
    return im
MAP = _mappa(STRA, [b[:2] for b in BASI] + [RSAp, OSPp, (30, 150), (130, 112), (300, 80), (226, 66), (120, 60)]); _Y, _X = np.mgrid[0:H, 0:W]
def icona(d, x, y, k):
    x, y = int(x), int(y)
    if k == 'H': d.rectangle((x - 9, y - 9, x + 9, y + 8), fill=BIANCO, outline=NERO); d.rectangle((x - 2, y - 7, x + 2, y + 5), fill=ROS); d.rectangle((x - 6, y - 3, x + 6, y + 1), fill=ROS)
    elif k == 'R': d.rectangle((x - 9, y - 4, x + 9, y + 8), fill=(250, 222, 160), outline=NERO); d.polygon([(x - 12, y - 4), (x + 12, y - 4), (x, y - 12)], fill=(150, 90, 170), outline=NERO); d.rectangle((x - 2, y + 2, x + 2, y + 8), fill=NERO)
    elif k == 'C': d.rectangle((x - 6, y - 3, x + 6, y + 6), fill=(250, 222, 160), outline=NERO); d.polygon([(x - 8, y - 3), (x + 8, y - 3), (x, y - 10)], fill=(200, 92, 66), outline=NERO)
    else: d.rectangle((x - 9, y - 7, x + 9, y + 6), fill=(70, 90, 150), outline=NERO); d.rectangle((x - 6, y - 3, x + 6, y + 6), fill=(30, 32, 60)); d.line((x - 9, y - 7, x + 9, y - 7), fill=BIANCO)
def alto(im, x, y, t, n='7', prog=False):
    d = ImageDraw.Draw(im); x, y = int(x), int(y); c = (90, 190, 120) if prog else ARA; d.rectangle((x - 9, y - 6, x + 9, y + 6), fill=NERO); d.rectangle((x - 8, y - 5, x + 8, y + 5), fill=BIANCO); d.rectangle((x - 8, y - 5, x + 8, y - 4), fill=c); d.rectangle((x - 8, y + 4, x + 8, y + 5), fill=c); text(d, n, x - 2, y - 3, NERO, 8, 'c'); prog or d.rectangle((x + 5, y - 2, x + 7, y + 2), fill=AZZ if int(t * 8) % 2 else BLU)
def via(P_, u):
    L = [math.dist(a, b) for a, b in zip(P_, P_[1:])]; s = max(0, min(1, u)) * sum(L)
    for (a, b), l in zip(zip(P_, P_[1:]), L):
        if s <= l: return a[0] + (b[0] - a[0]) * s / max(l, .01), a[1] + (b[1] - a[1]) * s / max(l, .01)
        s -= l
    return P_[-1]
def carta(im, t, stati=(1, 1, 1), sede=(1, 1, 1), cres=(1, 1, 1), mp=None, basi=BASI, ros=True):
    a = np.asarray(mp or MAP).copy(); D = (_X + _Y) % 2 == 0
    for k, (x, y, r) in enumerate(basi):
        R = r * cres[k]; q = np.hypot(_X - x, _Y - y); M = (q < R) & D; c = (70, 130, 240) if stati[k] else ((226, 40, 60) if int(t * 5) % 2 else (150, 30, 50)); z = a[M].astype(int); a[M] = (z * .35 + np.array(c) * .65).astype('u1'); a[(q < R) & (q > R - 2)] = BIANCO if stati[k] else c
    im.paste(Image.fromarray(a)); d = ImageDraw.Draw(im)
    for k, (x, y, _) in enumerate(basi):
        icona(d, x, y, 'P')
        if sede[k]: alto(im, x, y + 3, 0, NOMI_[k] if k < 3 else '')
    if mp is None: icona(d, *OSPp, 'H'); icona(d, *RSAp, 'R')
def simbolo(d, x, y, k):
    x, y = int(x), int(y); d.rounded_rectangle((x - 12, y - 12, x + 12, y + 12), 4, fill=BIANCO, outline=NERO); d.polygon([(x - 4, y + 12), (x + 4, y + 12), (x, y + 18)], fill=BIANCO)
    icona2(d, x, y, k)
def icona2(d, x, y, k, z=1):
    if k == 'sangue': goccia(d, x, y, 2 * z)
    elif k == 'febbre': d.line((x + 5 * z, y - 8 * z, x - 3 * z, y + 3 * z), fill=NERO, width=5 * z); d.line((x + 5 * z, y - 8 * z, x - 3 * z, y + 3 * z), fill=BIANCO, width=3 * z); d.line((x + z, y - 2 * z, x - 3 * z, y + 3 * z), fill=ROS, width=2 * z); d.ellipse((x - 7 * z, y + z, x + z, y + 9 * z), fill=ROS, outline=NERO)
    elif k == 'foglio': d.rectangle((x - 7 * z, y - 8 * z, x + 7 * z, y + 9 * z), fill=(214, 170, 110), outline=NERO); d.rectangle((x - 5 * z, y - 5 * z, x + 5 * z, y + 7 * z), fill=BIANCO); [d.line((x - 3 * z, y + (i * 3 - 2) * z, x + 3 * z, y + (i * 3 - 2) * z), fill=GRIG2) for i in range(3)]
    elif k == 'schiena': d.line([(x + 3 * z, y - 8 * z), (x - 3 * z, y - 2 * z), (x - 2 * z, y + 4 * z), (x + 3 * z, y + 9 * z)], fill=(240, 190, 150), width=5 * z); d.polygon([(x + 2 * z, y - 4 * z), (x + 9 * z, y - 6 * z), (x + 5 * z, y), (x + 10 * z, y + 2 * z), (x + 2 * z, y + 2 * z)], fill=ROS)
    elif k == 'cuore': paste_c(d, x, y, z)
CUO = ["..rr...rr..", ".rRRr.rrrr.", "rRRrrrrrrrr", "rRrrrrrrrrr", "rrrrrrrrrrr", ".rrrrrrrrr.", "..rrrrrrr..", "...rrrrr...", "....rrr....", ".....r....."]
def cuore(im, x, y, z=3, vivo=True): q = spr(CUO, dict(r=ROS if vivo else (120, 110, 130), R=(255, 160, 170) if vivo else (170, 160, 180))); q = q.resize((11 * z, 10 * z), 0); paste(im, q, x - q.width // 2, y - q.height // 2)
def paste_c(d, x, y, z): [d.rectangle((x + (i - 5) * z, y + (j - 5) * z, x + (i - 4) * z - 1, y + (j - 4) * z - 1), fill=ROS) for j, r in enumerate(CUO) for i, c in enumerate(r) if c != '.']
def conta(t, a, dur, n): return int(n * min(1, max(0, (t - a) / dur)))
def mille(n): return f'{n:,}'.replace(',', '.')
