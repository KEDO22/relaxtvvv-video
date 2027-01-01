"""Una mappa, tre ambulanze, un viaggio che si poteva prenotare: cosa resta scoperto intorno. Mappa e caso sono di fantasia."""
from base import *
import mondo
MUSICA = [('partenza', 's1', 's3'), ('corridoio', 's3', 's6'), ('attesa', 's6', 's7'), ('partenza', 's7', 's7b'), ('allarme', 's7b', 's8'), ('partenza', 's8', 's9'), ('corridoio', 's9', 's10'), ('soluzione', 's10', None)]
BRANI_MIEI = {
 'allarme': dict(accordi='Am Am Bb Bb Am Am E E', voci=[('A4:1 A4:1 C5:1 A4:1 A4:1 E5:1|A4:1 A4:1 C5:1 Eb5:3|Bb4:1 Bb4:1 D5:1 Bb4:1 Bb4:1 F5:1|Bb4:1 D5:1 F5:1 E5:3|A5:1 E5:1 A5:1 E5:1 C5:1 E5:1|A5:3 C6:3|B5:1 G#5:1 B5:1 G#5:1 E5:1 G#5:1|E5:5 -:1', .08, .25, 'p')], bat=.036, modo='x'),
 'partenza': dict(accordi='Am C G D Am F Em E', voci=[('A4:1 C5:1 E5:1 A5:1 E5:1 C5:1|G4:1 C5:1 E5:1 G5:3|B4:1 D5:1 G5:1 B5:2 G5:1|A5:2 F#5:1 D5:3|C5:1 E5:1 A5:1 C6:1 A5:1 E5:1|F5:1 A5:1 C6:1 A5:3|G5:2 E5:1 B4:3|E5:1 G#5:1 B5:1 G#5:3', .075, .25, 'p')], bat=.034, modo='x'),
 'corridoio': dict(accordi='F C Dm Bb F C Bb C', voci=[('C5:2 A4:1 F4:3|E5:2 C5:1 G4:3|D5:1 F5:1 A5:1 F5:3|D5:2 Bb4:1 F4:3|A5:2 F5:1 C5:3|G5:1 E5:1 C5:1 E5:3|F5:2 D5:1 Bb4:3|C5:5 -:1', .07, .125, 'p')], bat=.018, modo='barca'),
 'attesa': dict(accordi='Dm Dm Gm Gm Bb Bb A A', voci=[('D5:1 -:2 D5:1 -:2|D5:1 -:2 F5:1 -:2|G5:1 -:2 G5:1 -:2|G5:1 -:2 D5:1 -:2|F5:1 -:2 F5:1 -:2|F5:1 -:2 D5:1 -:2|E5:1 -:2 C#5:1 -:2|A4:4 -:2', .085, .5, 'p')], bat=.02, modo='lento'),
 'soluzione': dict(accordi='C F Am G C F G C', voci=[('G4:1 C5:1 E5:1 G5:3|A5:2 F5:1 C5:3|E5:1 A5:1 C6:1 B5:2 A5:1|G5:2 D5:1 B4:3|C5:1 E5:1 G5:1 C6:3|A5:1 C6:1 A5:1 F5:3|G5:1 B5:1 D6:1 B5:3|C6:4 -:2', .08, .25, 'p')], bat=.028, modo='barca')}
EFFETTI_MIEI = {
 'piatto': lambda P, Z, t, p: P(t, 980, .9, .05, .5),
 'clang': lambda P, Z, t, p: (P(t, 620, .2, .08, .25, dec=.06), Z(t, 4200, .25, .16, .08)),
 'nino': lambda P, Z, t, p: [P(t + i * .36, (440, 587)[i % 2], .34, .035, .5) for i in range(4)],
 'squillo': lambda P, Z, t, p: [P(t + i * .05, (1320, 1560)[i % 2], .045, .05, .25) for i in range(8)],
 'tic': lambda P, Z, t, p: P(t, 1500 if p % 2 else 1150, .02, .05, .25),
 'tasto': lambda P, Z, t, p: (P(t, 697 + p * 80, .16, .05, .5), P(t, 1209 + p * 60, .16, .04, .5))}
ROS, VER = (206, 58, 74), (76, 190, 110)
# ------------------------------------------------------------------ ambulanza di lato, persone
def ambu(t=0, luci=True, fascia=(240, 130, 50), blu=True):
    im = Image.new('RGBA', (82, 46)); d = ImageDraw.Draw(im); b, o = (244, 244, 240), (196, 202, 212)
    d.polygon([(2, 8), (54, 8), (62, 14), (70, 24), (79, 28), (79, 39), (2, 39)], fill=b, outline=NERO); d.rectangle((3, 34, 78, 38), fill=o); d.rectangle((3, 22, 78, 27), fill=fascia); d.polygon([(64, 21), (71, 21), (71, 24), (68, 24)], fill=b)
    for x in range(4, 78, 8): d.polygon([(x, 27), (x + 4, 22), (x + 7, 22), (x + 3, 27)], fill=(255, 196, 90))
    d.polygon([(56, 12), (61, 15), (68, 24), (56, 24)], fill=(120, 196, 230), outline=NERO); d.line((59, 15, 64, 23), fill=BIANCO); d.rectangle((34, 12, 50, 20), fill=(120, 196, 230), outline=NERO); d.line((37, 19, 43, 13), fill=BIANCO)
    d.line((31, 9, 31, 38), fill=GRIGIO); d.line((54, 9, 54, 38), fill=GRIGIO); d.rectangle((14, 11, 19, 20), fill=ROS); d.rectangle((11, 13, 22, 18), fill=ROS); d.rectangle((76, 29, 79, 32), fill=GIALLO); d.rectangle((2, 29, 4, 33), fill=ROS)
    for x in (16, 64): d.ellipse((x - 7, 31, x + 7, 45), fill=NERO); d.ellipse((x - 3, 35, x + 3, 41), fill=GRIGIO); a = t * 14; d.line((x, 38, x + 3 * math.cos(a), 38 + 3 * math.sin(a)), fill=NERO)
    if blu:
        on = int(t * 7) % 2
        for k, x in enumerate((8, 48)): d.rectangle((x, 4, x + 7, 8), fill=(90, 190, 255) if luci and on == k else (40, 70, 150), outline=NERO)
    return im
def pers(im, x, y, c, j, h, posa=0, flip=False, k=2, p=(240, 190, 150)):
    q = spr({0: mondo._g, 1: mondo._g2, 2: mondo._g3}[posa], dict(P, c=c, j=j, h=h, p=p), flip); q = q.resize((q.width * k, q.height * k), 0); paste(im, q, x - q.width // 2, y - q.height)
MED = (BIANCO, (90, 130, 180), (70, 50, 44)); INF = ((90, 190, 200), (90, 190, 200), (150, 84, 50)); OSS = ((150, 110, 200), BIANCO, (40, 30, 40))
def letto(im, x, y, t, sveglio=True):
    d = ImageDraw.Draw(im); d.rectangle((x, y - 14, x + 52, y - 7), fill=BIANCO, outline=NERO); d.rectangle((x + 14, y - 16, x + 51, y - 8), fill=(120, 170, 220), outline=NERO); d.rectangle((x - 2, y - 24, x, y), fill=GRIG2); d.rectangle((x + 52, y - 16, x + 54, y), fill=GRIG2); d.rectangle((x + 1, y - 19, x + 11, y - 14), fill=(226, 232, 240), outline=NERO)
    d.ellipse((x + 3, y - 25, x + 13, y - 15), fill=(240, 190, 150), outline=NERO); d.pieslice((x + 2, y - 27, x + 12, y - 16), 120, 300, fill=(220, 220, 224)); d.point((x + 9, y - 21), fill=NERO); d.line((x + 9, y - 18, x + 11, y - 18), fill=NERO)
# ------------------------------------------------------------------ la mappa
ST = [(42, 156, 46), (142, 132, 40), (122, 246, 38)]; RSA_, OSP, INC = (36, 208), (146, 202), (76, 124)
STR_ = [[(42, 156), (36, 182), (36, 208)], [(36, 208), (64, 214), (92, 206), (146, 202)], [(42, 156), (60, 140), (76, 124)], [(76, 124), (110, 118), (142, 132)], [(142, 132), (150, 166), (146, 202)], [(146, 202), (134, 226), (122, 246)], [(122, 246), (76, 252), (36, 208)], [(42, 156), (92, 170), (92, 206)], [(-5, 110), (42, 156)], [(142, 132), (185, 108)], [(122, 246), (130, 325)], [(36, 208), (10, 325)]]
def _mappa(STR_=STR_, citta=((42, 156), (142, 132), (122, 246), (76, 124), (36, 208), (146, 202), (18, 130), (160, 240), (58, 250)), zc=1):
    im = Image.new('RGB', (W, H), (122, 178, 96)); d = ImageDraw.Draw(im); r = random.Random(12)
    for _ in range(46): x, y = r.randrange(-10, W), r.randrange(-10, H); w, h = r.randrange(14, 34), r.randrange(10, 24); c = r.choice(((140, 192, 104), (108, 164, 90), (196, 196, 110), (164, 188, 100))); d.rectangle((x, y, x + w, y + h), fill=c); [d.line((x, yy, x + w, yy), fill=tuple(int(k * .93) for k in c)) for yy in range(y + 2, y + h, 3)]
    L = [(100 + 12 * math.sin(y / 23) + y * .04, y) for y in range(-5, 330, 5)]; d.line(L, fill=(92, 140, 84), width=13); d.line(L, fill=(70, 150, 216), width=9); d.line([(x - 1, y) for x, y in L], fill=(130, 200, 240), width=2)
    for s in STR_: d.line(s, fill=(96, 92, 108), width=7, joint='curve')
    for s in STR_: d.line(s, fill=(214, 208, 198), width=5, joint='curve')
    for _ in range(90):
        x, y = r.randrange(W), r.randrange(H)
        if im.getpixel((x, y))[2] < 115 and im.getpixel((min(W - 1, x + 4), y))[2] < 115: d.ellipse((x - 2, y - 3, x + 3, y + 2), fill=(56, 120, 76)); d.point((x, y - 2), fill=(110, 180, 110))
    for cx, cy in citta:
        for i in range(7):
            a = i / 7 * 6.28 + cx; x, y = int(cx + math.cos(a) * (15 + i % 3 * 4) * zc), int(cy + math.sin(a) * (12 + i % 2 * 5) * zc); d.rectangle((x - 3, y - 2, x + 3, y + 3), fill=(236, 214, 176)); d.rectangle((x - 3, y - 3, x + 3, y), fill=(200, 92, 66)); d.line((x - 3, y - 3, x + 3, y - 3), fill=(236, 140, 96))
    return im
MAP = _mappa(); _Y, _X = np.mgrid[0:H, 0:W]; CER = [np.hypot(_X - x, _Y - y) for x, y, _ in ST]
def icona(d, x, y, k):
    x, y = int(x), int(y)
    if k == 'H': d.rectangle((x - 10, y - 11, x + 10, y + 8), fill=BIANCO, outline=NERO); d.rectangle((x - 2, y - 8, x + 2, y + 4), fill=ROS); d.rectangle((x - 6, y - 4, x + 6, y), fill=ROS)
    elif k == 'R': d.rectangle((x - 10, y - 5, x + 10, y + 8), fill=(250, 222, 160), outline=NERO); d.polygon([(x - 13, y - 5), (x + 13, y - 5), (x, y - 14)], fill=(150, 90, 170), outline=NERO); d.rectangle((x - 2, y + 2, x + 2, y + 8), fill=NERO); [d.rectangle((x + a, y - 2, x + a + 3, y + 1), fill=AZZ) for a in (-8, 5)]
    else: d.rectangle((x - 8, y - 6, x + 8, y + 6), fill=(70, 90, 150), outline=NERO); d.rectangle((x - 5, y - 2, x + 5, y + 6), fill=(30, 32, 60)); d.line((x - 8, y - 6, x + 8, y - 6), fill=BIANCO)
def alto(im, x, y, t, prog=False):
    """ambulanza vista dall'alto sulla mappa"""
    d = ImageDraw.Draw(im); x, y = int(x), int(y); d.rectangle((x - 8, y - 5, x + 8, y + 5), fill=NERO); d.rectangle((x - 7, y - 4, x + 7, y + 4), fill=BIANCO); d.rectangle((x - 7, y - 4, x + 7, y - 3), fill=(90, 190, 120) if prog else ARANCIO); d.rectangle((x - 7, y + 3, x + 7, y + 4), fill=(90, 190, 120) if prog else ARANCIO)
    d.rectangle((x - 1, y - 2, x, y + 2), fill=ROS); d.rectangle((x - 3, y - 0, x + 2, y), fill=ROS)
    if not prog: d.rectangle((x + 4, y - 2, x + 6, y + 2), fill=AZZ if int(t * 8) % 2 else BLU)
def via(P_, u):
    L = [math.dist(a, b) for a, b in zip(P_, P_[1:])]; s = max(0, min(1, u)) * sum(L)
    for (a, b), l in zip(zip(P_, P_[1:]), L):
        if s <= l: return a[0] + (b[0] - a[0]) * s / l, a[1] + (b[1] - a[1]) * s / l
        s -= l
    return P_[-1]
def carta(im, t, stati=(1, 1, 1), sede=(1, 1, 1), cres=1):
    """stati: 1 coperto, 0 scoperto; sede: ambulanza ferma in postazione"""
    a = np.asarray(MAP).copy(); D = (_X + _Y) % 2 == 0
    for k, (x, y, r) in enumerate(ST):
        R = r * (cres if isinstance(cres, (int, float)) else cres[k]); M = (CER[k] < R); c = (70, 130, 240) if stati[k] else ((226, 40, 60) if int(t * 5) % 2 else (150, 30, 50)); q = a[M & D].astype(int); a[M & D] = (q * .35 + np.array(c) * .65).astype('u1'); a[(CER[k] < R) & (CER[k] > R - 2)] = BIANCO if stati[k] else c
    im.paste(Image.fromarray(a)); d = ImageDraw.Draw(im)
    for k, (x, y, _) in enumerate(ST):
        icona(d, x, y, 'P')
        if sede[k]: alto(im, x, y + 3, 0)
    icona(d, *OSP, 'H'); icona(d, *RSA_, 'R')
VIA1 = STR_[0] + STR_[1][1:]
def strada(im, d, t, v=70, g=226):
    im.paste(sfuma(W, 190, [(38, 34, 88), (90, 50, 120), (190, 84, 120), (246, 160, 110)]), (0, 0)); r = random.Random(7)
    for k, (c, vv, hh) in enumerate((((58, 44, 96), .25, 60), ((38, 32, 70), .6, 40))):
        for i in range(9):
            x = (i * 34 - t * v * vv) % 300 - 50; h = hh + (i * 37 % 5) * 9; d.rectangle((x, 196 - h, x + 28, 200), fill=c)
            for a in range(3):
                for b in range(h // 12): (a + b * 2 + i) % 3 and d.rectangle((x + 4 + a * 8, 200 - h + b * 11, x + 7 + a * 8, 204 - h + b * 11), fill=(255, 205, 117) if k else (150, 110, 130))
    d.rectangle((0, 198, W, H), fill=(54, 52, 72)); d.rectangle((0, 198, W, 206), fill=(150, 146, 156)); d.line((0, 206, W, 206), fill=NERO)
    for i in range(7): x = (i * 36 - t * v * 2) % 252 - 36; d.rectangle((x, 250, x + 18, 253), fill=BIANCO)
# ------------------------------------------------------------------ 1
def s1(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        strada(im, d, t, 90); q = ambu(t); q = q.resize((164, 92), 0); paste(im, q, 6 + 6 * math.sin(t * 2), 146 + int(t * 14) % 2); d = ImageDraw.Draw(im); on = int(t * 7) % 2; x = 30 if on == 0 else 110
        for i in range(8): a = i / 8 * 6.283 + .3; d.line((x + math.cos(a) * 14, 156 + math.sin(a) * 12, x + math.cos(a) * 24, 156 + math.sin(a) * 20), fill=(90, 190, 255))
        for i in range(6): y = 170 + i * 11; x = (i * 53 - t * 300) % 240 - 30; d.line((x, y, x + 16, y), fill=(220, 210, 240))
    else:
        u = (t - b) / (T - b); carta(im, t, (0 if u > .35 else 1, 1, 1), (0, 1, 1)); alto(im, *via(VIA1, u * .42), t); d = ImageDraw.Draw(im)
        if u > .35 and int(t * 5) % 4: cartello(d, 50, 126, 'VUOTO', BIANCO, ROS)
ev('s1', 0, 'nino'); ev('s1', 1.45, 'nino'); _b = fr('s1')[0][1][0]; ev('s1', _b - .1, 'boom'); ev('s1', _b + .6, 'errore')
# ------------------------------------------------------------------ 2
_lo = [(8.72, 46.08), (8.84, 45.97), (8.95, 45.85), (9.05, 45.92), (9.0, 46.05), (9.25, 46.23), (9.27, 46.5), (9.45, 46.5), (9.5, 46.33), (9.95, 46.37), (10.13, 46.25), (10.05, 46.53), (10.3, 46.58), (10.5, 46.52), (10.6, 46.3), (10.53, 46.0), (10.48, 45.8), (10.65, 45.72), (10.65, 45.45), (10.75, 45.35), (11.2, 45.12), (11.4, 44.95), (11.0, 44.93), (10.5, 44.93), (10.1, 45.05), (9.7, 45.07), (9.35, 45.1), (9.3, 44.69), (9.1, 44.76), (8.9, 45.05), (8.56, 45.2), (8.72, 45.48), (8.58, 45.75), (8.6, 45.97)]
LOMB = [(14 + (x - 8.5) * 53, 250 - (y - 44.65) * 76) for x, y in _lo]; _m = Image.new('L', (W, H)); ImageDraw.Draw(_m).polygon(LOMB, fill=255); _mm = np.array(_m) > 0; _rr = random.Random(4); PUN = []
while len(PUN) < 329:
    x, y = _rr.randrange(14, 172), _rr.randrange(100, 250)
    if _mm[y, x] and _mm[min(H - 1, y + 3), min(W - 1, x + 3)] and _mm[y - 2, x - 2] and _rr.random() < (1 if y > 160 else .45): PUN.append((x, y))
def s2(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b: carta(im, t, cres=[max(.02, ease((t - .15 - i * .55) / .4)) for i in range(3)]); return
    u = t - b; im.paste((30, 34, 84), (0, 0, W, H))
    for y in range(0, H, 12): d.line((0, y, W, y), fill=(38, 44, 102))
    for dy in (5, 4, 3, 2, 1): d.polygon([(x, y + dy) for x, y in LOMB], fill=(44, 92, 70))
    d.polygon(LOMB, fill=(104, 168, 100), outline=(190, 226, 150)); n = min(329, int(329 * u / 1.9))
    for i, (x, y) in enumerate(PUN[:n]): on = (int(t * 6) + i) % 9 == 0; d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=AZZ if on else BIANCO); d.point((x, y), fill=ROS)
    cartello(d, 52, 106, f'{n}', GIALLO, NERO, 16, GIALLO); text(d, 'posizioni a caso', 90, 262, GRIGIO, 8, 'c')
[ev('s2', .15 + i * .55, 'premio' if i == 2 else 'sale', i * 4) for i in range(3)]; _b = fr('s2')[0][1][0]; [ev('s2', _b + i * .09, 'blip2', i) for i in range(20)]; ev('s2', _b + 1.9, 'premio')
# ------------------------------------------------------------------ 3
def flebo(d, x, y, k=1, c=(206, 40, 62)):
    d.rectangle((x - 2 * k, y - 21 * k, x + 2 * k, y - 16 * k), fill=GRIGIO, outline=NERO); d.rounded_rectangle((x - 11 * k, y - 17 * k, x + 11 * k, y + 13 * k), 3 * k, fill=(240, 226, 226), outline=NERO); d.rounded_rectangle((x - 9 * k, y - 10 * k, x + 9 * k, y + 11 * k), 2 * k, fill=c); d.rectangle((x - 6 * k, y - 5 * k, x + 6 * k, y + 5 * k), fill=BIANCO); d.line((x - 8 * k, y - 8 * k, x - 8 * k, y + 8 * k), fill=(250, 130, 130), width=k); d.line((x, y + 13 * k, x, y + 24 * k), fill=c, width=k)
def goccia(d, x, y, k, c=(206, 40, 62)): d.ellipse((x - 3 * k, y - k, x + 3 * k, y + 5 * k), fill=c); d.polygon([(x - 3 * k + 1, y + k), (x + 3 * k - 1, y + k), (x, y - 5 * k)], fill=c); d.rectangle((x - 2 * k, y + k, x - k, y + 2 * k), fill=(255, 170, 170))
def s3(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        cielo(im, CG, 248); nuvole(d, t, ((10, 10), (120, 18), (16, 100), (130, 106))); d.rectangle((0, 246, W, H), fill=(108, 170, 96)); d.rectangle((0, 246, W, 249), fill=(150, 206, 120)); d.polygon([(78, 246), (102, 246), (124, H), (56, H)], fill=(216, 200, 170))
        d.rectangle((20, 142, 160, 246), fill=(250, 222, 160), outline=NERO); d.polygon([(10, 142), (170, 142), (146, 112), (34, 112)], fill=(150, 90, 170), outline=NERO); [d.line((34 - i * 5 + 2, 116 + i * 6, 146 + i * 5 - 2, 116 + i * 6), fill=(178, 120, 196)) for i in range(4)]
        for r_ in range(2):
            for c in range(4):
                x, y = 30 + c * 33, 164 + r_ * 38
                if r_ == 1 and c in (1, 2): continue
                d.rectangle((x, y, x + 20, y + 20), fill=LUCE if (r_, c) == (0, 3) else (110, 170, 210), outline=NERO); d.line((x + 10, y, x + 10, y + 20), fill=BIANCO); d.rectangle((x - 2, y + 20, x + 22, y + 23), fill=BIANCO, outline=NERO); [d.rectangle((x + k, y + 16, x + k + 2, y + 19), fill=(ROS, GIALLO, VER)[k // 7 % 3]) for k in range(1, 20, 7)]
        d.rectangle((72, 200, 108, 245), fill=(96, 58, 44), outline=NERO); d.rectangle((75, 204, 89, 244), fill=(150, 210, 230)); d.rectangle((91, 204, 105, 244), fill=(150, 210, 230)); cartello(d, 90, 150, 'CASA DI RIPOSO', BIANCO, (90, 50, 110)); pers(im, 46, 262, (200, 130, 90), (90, 90, 120), (224, 224, 228)); pers(im, 142, 264, (100, 150, 190), (70, 60, 90), (224, 224, 228), int(t * 2) % 2 * 2, True); d = ImageDraw.Draw(im)
        x, y = 139, 174
        for i in range(3): q = (t * 1.4 + i / 3) % 1; d.arc((x - 14 - q * 26, y - 14 - q * 26, x + 14 + q * 26, y + 14 + q * 26), 200, 340, fill=ROS if i % 2 else BIANCO, width=2)
        if t > 2.5: cartello(d, 128, 120 + int(t * 9) % 2, '1-1-2', GIALLO, NERO, 16, GIALLO)
    else:
        u = t - b; im.paste((250, 214, 190), (0, 0, W, H))
        for y in range(0, H, 20):
            for x in range(0, W, 20): d.rectangle((x + (y // 20 % 2) * 10 + 4, y + 4, x + (y // 20 % 2) * 10 + 7, y + 7), fill=(244, 194, 170))
        k = 3; s = round(4 * math.sin(u * 5)); flebo(d, 90 + s, 168, k); goccia(d, 90 + s, 166, 3); q = (u * 1.4) % 1; goccia(d, 90 + s, 240 + q * 20, 1)
ev('s3', .2, 'squillo'); ev('s3', 1.1, 'squillo'); ev('s3', 2.5, 'tasto', 0); ev('s3', 2.7, 'tasto', 0); ev('s3', 2.9, 'tasto', 2); ev('s3', fr('s3')[0][1][0] - .1, 'gorgo2'); ev('s3', fr('s3')[0][1][0] + .7, 'goccia')
# ------------------------------------------------------------------ 4: la struttura tagliata a meta'
def s4(im, d, t, T, F):
    b = F[1][0]; im.paste((70, 120, 190), (0, 0, W, H)); nuvole(d, t, ((10, 8), (120, 16))); d.polygon([(2, 108), (178, 108), (152, 92), (28, 92)], fill=(150, 90, 170), outline=NERO); d.rectangle((6, 108, 174, 262), fill=(216, 200, 190), outline=NERO); d.rectangle((0, 262, W, H), fill=(108, 170, 96)); d.line((0, 262, W, 262), fill=(150, 206, 120))
    S = ((10, 112, 170, 182, (250, 232, 196)), (10, 188, 88, 258, (206, 232, 226)), (93, 188, 170, 258, (236, 214, 226)))
    for x0, y0, x1, y1, c in S: d.rectangle((x0, y0, x1, y1), fill=c, outline=NERO); d.rectangle((x0 + 1, y1 - 5, x1 - 1, y1 - 1), fill=(176, 130, 96)); d.line((x0 + 1, y0 + 40, x1 - 1, y0 + 40), fill=tuple(int(k * .9) for k in c))
    d.rectangle((126, 122, 156, 146), fill=(120, 196, 240), outline=NERO); d.line((141, 122, 141, 146), fill=BIANCO); letto(im, 22, 177, t); d = ImageDraw.Draw(im)
    d.rectangle((84, 122, 116, 144), fill=NERO, outline=GRIGIO); L = []
    for i in range(29): p = (i - t * 14) % 14; L.append((86 + i, 133 - (8 if 5 < p < 7 else -4 if 7 <= p < 8.4 else 0)))
    d.line(L, fill=VERDE); d.line((100, 144, 100, 176), fill=GRIG2, width=2)
    if t < b + .3: cartello(d, 128, 160, 'STABILE', VERDE, NERO, 8, VERDE)
    on = [t > b + .55, t > b + 1.35, t > b + 2.2]; w = int(t * 5) % 2
    d.rectangle((16, 200, 40, 222), fill=BIANCO, outline=NERO); d.rectangle((26, 203, 30, 219), fill=ROS); d.rectangle((20, 209, 36, 213), fill=ROS); pers(im, 64 + 4 * math.sin(t * 1.5), 254, *INF, w, k=3); d = ImageDraw.Draw(im)
    d.rectangle((98, 226, 116, 250), fill=GRIGIO, outline=NERO); [d.rectangle((99, y, 115, y + 3), fill=BIANCO) for y in (229, 237, 245)]; [d.ellipse((x, 249, x + 4, 253), fill=NERO) for x in (99, 111)]; pers(im, 127, 254, *OSS, w, k=3); pers(im, 156, 254, *MED, 0, True, k=3); d = ImageDraw.Draw(im); d.line((151, 235, 156, 241), fill=NERO, width=2); d.line((161, 235, 156, 241), fill=NERO, width=2)
    for k, (x, y, s) in enumerate(((62, 196, 'INFERMIERI'), (118, 212, 'OPERATORI'), (146, 196, 'MEDICO'))):
        if on[k]: s_ = s; xx = 49 if k == 0 else 131; cartello(d, xx, (196, 208, 196)[k] if k != 1 else 210, s_, NERO, GIALLO); None
[ev('s4', .2 + i * .7, 'tic', 1) for i in range(7)]; _b = fr('s4')[0][1][0]; [ev('s4', _b + q, 'moneta', i * 3) for i, q in enumerate((.55, 1.35, 2.2))]
# ------------------------------------------------------------------ 5: il calendario
def s5(im, d, t, T, F):
    b = F[1][0]; im.paste((62, 106, 132), (0, 0, W, H)); [d.line((0, y, W, y), fill=(70, 116, 142)) for y in range(0, H, 6)]; x0, y0 = 24, 106; d.rectangle((x0 + 4, y0 + 4, 160, 246), fill=(36, 64, 84)); d.rectangle((x0, y0, 156, 242), fill=BIANCO, outline=NERO); d.rectangle((x0, y0, 156, y0 + 22), fill=ROS, outline=NERO); text(d, 'AGENDA', 90, y0 + 8, BIANCO, 8, 'c'); [d.rectangle((x, y0 - 6, x + 4, y0 + 5), fill=GRIGIO, outline=NERO) for x in (44, 132)]
    for r_ in range(4):
        for c in range(5): x, y = x0 + 7 + c * 25, y0 + 30 + r_ * 26; d.rectangle((x, y, x + 20, y + 20), fill=(232, 228, 220), outline=(170, 166, 170)); d.rectangle((x + 3, y + 3, x + 7, y + 5), fill=(170, 166, 170))
    x, y = x0 + 7 + 50, y0 + 30 + 52
    if t > .5: d.rectangle((x - 1, y - 1, x + 21, y + 21), fill=VER, outline=NERO); d.line((x + 4, y + 10, x + 8, y + 15), fill=BIANCO, width=3); d.line((x + 8, y + 15, x + 17, y + 4), fill=BIANCO, width=3)
    if .5 < t < b: r = 16 + int(t * 10) % 3; d.ellipse((x + 10 - r, y + 10 - r, x + 10 + r, y + 10 + r), outline=ROS, width=2); cartello(d, 90, 252, 'POSTO LIBERO', VERDE, NERO)
    if t > b:
        u = (t - b) / 1.5; q = ambu(t); q = q.resize((164, 92), 0); xx = -170 + 360 * min(1, u) ** .9; r_ = random.Random(3)
        for i in range(12): v = t - b - .25 - i * .05; (0 < v < 1.4) and d.polygon([(40 + i * 9 + v * (i - 5) * 16, 200 - (60 + i * 37 % 90) * v + 110 * v * v), (54 + i * 9 + v * (i - 5) * 16, 194 - (60 + i * 37 % 90) * v + 110 * v * v), (48 + i * 9 + v * (i - 5) * 16, 210 - (60 + i * 37 % 90) * v + 110 * v * v)], fill=BIANCO, outline=NERO)
        if u < 1.02: paste(im, q, xx, 168)
        d = ImageDraw.Draw(im)
        if u > .55: d.line((x - 8, y - 8, x + 28, y + 28), fill=ROS, width=5); d.line((x + 28, y - 8, x - 8, y + 28), fill=ROS, width=5)
ev('s5', .5, 'moneta', 4); ev('s5', fr('s5')[0][1][0] - .05, 'nino'); ev('s5', fr('s5')[0][1][0] + .9, 'errore')
# ------------------------------------------------------------------ 6: in coda
def s6(im, d, t, T, F):
    b = F[1][0] - .1; inf = t > b; im.paste(sfuma(W, 220, [(44, 50, 96), (74, 80, 130), (120, 124, 164)] if inf else [(110, 170, 220), (170, 210, 236), (226, 238, 240)]), (0, 0)); d.rectangle((84, 104, W, 200), fill=(226, 226, 232), outline=NERO); d.rectangle((84, 104, W, 110), fill=ROS)
    for y in (134,): [d.rectangle((x, y, x + 12, y + 14), fill=LUCE if inf else (120, 180, 220), outline=NERO) for x in (92, 112, 132, 152)]
    cartello(d, 134, 117, 'OSPEDALE', BIANCO, ROS); d.rectangle((116, 158, 172, 200), fill=(70, 80, 110), outline=NERO); d.line((144, 158, 144, 200), fill=NERO); d.rectangle((0, 200, W, H), fill=(74, 74, 90)); d.line((0, 200, W, 200), fill=BIANCO)
    for i in range(3): d.line((0, 216 + i * 24, W, 216 + i * 24), fill=(92, 92, 110))
    A = [(92, 168, 0), (4, 168, 0)] + ([(-34, 192, 1), (50, 192, 1), (134, 192, 1), (12, 218, 2), (98, 218, 2)] if inf else [])
    for i, (x, y, r_) in enumerate(A):
        q = ease((t - b - (i - 2) * .16) / .4) if i > 1 else (ease(t / .8) if i == 0 else ease((t - .3) / .9)); paste(im, ambu(0, False), x - 200 * (1 - q), y)
    d = ImageDraw.Draw(im)
    if inf:
        for i in range(8): x = (i * 47 + t * 9) % 190 - 5; y = 96 + (i * 31 + math.sin(t * 2 + i) * 8) % 70; c = (150, 210, 90); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=c, outline=NERO); [d.point((x + 5 * math.cos(a), y + 5 * math.sin(a)), fill=c) for a in (0, 1, 2, 3, 4, 5)]
    cx, cy, R = 40, 130, 26; d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=BIANCO, outline=NERO); d.ellipse((cx - R + 1, cy - R + 1, cx + R - 1, cy + R - 1), outline=NERO); [d.point((cx + math.cos(a / 12 * 6.283) * 21, cy + math.sin(a / 12 * 6.283) * 21), fill=NERO) for a in range(12)]
    m = 28 * min(1, max(0, t - .8) / 2.6) if not inf else 660 * min(1, (t - b) / 1.6); a = m / 60 * 6.283 - 1.571; h = m / 720 * 6.283 - 1.571; d.line((cx, cy, cx + math.cos(a) * 19, cy + math.sin(a) * 19), fill=ROS, width=2); d.line((cx, cy, cx + math.cos(h) * 12, cy + math.sin(h) * 12), fill=NERO, width=3)
    s = f'{int(m)} MIN' if not inf else f'{int(m // 60)} ORE'; cartello(d, 53, 162, s, GIALLO, NERO if not inf else ROS, 16)
[ev('s6', .8 + i * .22, 'tic', i) for i in range(14)]; _b = fr('s6')[0][1][0]; [ev('s6', _b + i * .08, 'tic', i) for i in range(20)]; ev('s6', _b + 1.6, 'gameover')
# ------------------------------------------------------------------ 7: tre insieme
CASE_ = [RSA_, (162, 162), (70, 262)]; GIRO = [VIA1, [(142, 132), (150, 156), (154, 162)], [(122, 246), (98, 250), (80, 258)]]
def simbolo(d, x, y, k):
    d.rounded_rectangle((x - 13, y - 13, x + 13, y + 13), 4, fill=BIANCO, outline=NERO); d.polygon([(x - 4, y + 13), (x + 4, y + 13), (x, y + 19)], fill=BIANCO)
    if k == 0: goccia(d, x, y, 2)
    elif k == 1: d.rectangle((x - 7, y - 8, x + 7, y + 9), fill=(214, 170, 110), outline=NERO); d.rectangle((x - 5, y - 5, x + 5, y + 7), fill=BIANCO); [d.line((x - 3, y - 2 + i * 3, x + 3, y - 2 + i * 3), fill=GRIG2) for i in range(3)]; d.rectangle((x - 3, y - 10, x + 3, y - 7), fill=GRIGIO, outline=NERO)
    else: d.line((x + 5, y - 8, x - 3, y + 3), fill=NERO, width=6); d.line((x + 5, y - 8, x - 3, y + 3), fill=BIANCO, width=3); d.line((x + 1, y - 2, x - 3, y + 3), fill=ROS, width=2); d.ellipse((x - 8, y + 1, x, y + 9), fill=ROS, outline=NERO)
def _q7(F): a, b = F[0]; return [a + (b - a) * k for k in (.3, .55, .76)]
def s7(im, d, t, T, F):
    Q = _q7(F); via_ = [t > q for q in Q]; carta(im, t, [0 if t > q + .45 else 1 for q in Q], [not v for v in via_]); d = ImageDraw.Draw(im)
    for k, (x, y) in enumerate(CASE_):
        if k and t > Q[k] - .3: d.rectangle((x - 6, y - 4, x + 6, y + 6), fill=(250, 222, 160), outline=NERO); d.polygon([(x - 8, y - 4), (x + 8, y - 4), (x, y - 11)], fill=(200, 92, 66), outline=NERO)
    for k, q in enumerate(Q):
        if via_[k]: alto(im, *via(GIRO[k], .6 * min(1, (t - q) / 1.0) if k == 0 and False else ((t - q) / 1.0 * (.28 if k == 0 else 1)) if t < q + 1 or k else .28), t)
    d = ImageDraw.Draw(im)
    for k, q in enumerate(Q):
        if t > q - .15: x, y = ((36, 180), (162, 138), (72, 232))[k]; simbolo(d, x, y - round(abs(math.sin(t * 5 + k)) * 3), k)
    if t > F[1][0] and int(t * 5) % 5: cartello(d, 90, 176, 'VUOTA', BIANCO, ROS, 16)
_f = fr('s7')[0]
for _k, _q in enumerate(_q7(_f)): ev('s7', _q - .1, 'squillo'); ev('s7', _q + .45, 'ossigeno', 3 + _k * 4)
ev('s7', _f[1][0], 'spento')
# ------------------------------------------------------------------ 7b: tre emergenze vere (solo simboli, nessuna ferita)
def auto(d, x, y, c, f=1):
    X = lambda v: x + v * f; d.polygon([(X(0), y), (X(0), y - 9), (X(9), y - 11), (X(17), y - 20), (X(36), y - 20), (X(44), y - 11), (X(52), y - 8), (X(52), y)], fill=c, outline=NERO); d.polygon([(X(18), y - 17), (X(25), y - 17), (X(25), y - 11), (X(13), y - 11)], fill=CIANO); d.polygon([(X(28), y - 17), (X(35), y - 17), (X(41), y - 11), (X(28), y - 11)], fill=CIANO)
    for w in (11, 42): d.ellipse((X(w) - 6, y - 5, X(w) + 6, y + 6), fill=NERO); d.ellipse((X(w) - 2, y - 1, X(w) + 2, y + 2), fill=GRIGIO)
CUO = ["..rr...rr..", ".rRRr.rrrr.", "rRRrrrrrrrr", "rRrrrrrrrrr", "rrrrrrrrrrr", ".rrrrrrrrr.", "..rrrrrrr..", "...rrrrr...", "....rrr....", ".....r....."]
def s7b(im, d, t, T, F):
    im.paste((30, 20, 40), (0, 0, W, H)); A = [f[0] - .1 for f in F]; A[0] += .55
    for k, a in enumerate(A):
        if t < a: continue
        y0 = 96 + k * 56; u = t - a; sx = round(-180 * (1 - ease(u / .2))) * (1 if k % 2 == 0 else -1); v = Image.new('RGB', (168, 53)); q = ImageDraw.Draw(v)
        if k == 0:
            v.paste(sfuma(168, 36, [(70, 76, 120), (150, 130, 160)]), (0, 0)); q.rectangle((0, 34, 168, 53), fill=(74, 74, 90)); [q.rectangle((i * 34, 49, i * 34 + 16, 51), fill=BIANCO) for i in range(6)]; g = ease(u / .3); auto(q, -30 + 62 * g, 42, (70, 130, 210)); auto(q, 198 - 62 * g, 42, (226, 160, 60), -1)
            if u > .28: [q.line((84, 30, 84 + math.cos(i * .785) * (9 + int(t * 9) % 2 * 4), 30 + math.sin(i * .785) * (9 + int(t * 9) % 2 * 4)), fill=GIALLO, width=2) for i in range(8)]; [q.ellipse((70 + i * 9 - 3, 20 - ((t * 14 + i * 7) % 20) - 3, 70 + i * 9 + 3, 20 - ((t * 14 + i * 7) % 20) + 3), fill=GRIGIO) for i in range(4)]
        elif k == 1:
            q.rectangle((0, 0, 168, 53), fill=(246, 214, 170)); q.rectangle((0, 42, 168, 53), fill=(176, 130, 96)); [q.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(250, 190, 150)) for x in range(8, 168, 24) for y in (8, 26)]; w = round(math.sin(t * 24)) if u > .2 else 0
            q.rectangle((58 + w, 26, 108 + w, 40), fill=(120, 190, 226), outline=NERO); q.rectangle((56 + w, 14, 59 + w, 44), fill=LEG['d']); q.rectangle((107 + w, 20, 110 + w, 44), fill=LEG['d']); q.rectangle((60 + w, 20, 73 + w, 28), fill=BIANCO, outline=NERO); q.ellipse((62 + w, 15, 73 + w, 26), fill=(240, 190, 150), outline=NERO); q.pieslice((61 + w, 13, 73 + w, 25), 170, 350, fill=(120, 74, 44)); [q.line((64 + i * 12, 10 - i % 2 * 3, 68 + i * 12, 14 - i % 2 * 3), fill=ROS, width=2) for i in range(4) if int(t * 8 + i) % 2]
            pers(v, 130, 46, (190, 90, 120), (70, 70, 110), (90, 50, 40), 2 if int(t * 5) % 2 else 0, True, 3); pers(v, 30, 46, (90, 140, 110), (60, 60, 90), (40, 30, 40), 0, False, 3)
        else:
            q.rectangle((0, 0, 168, 53), fill=(16, 22, 40)); [q.line((0, y, 168, y), fill=(26, 40, 62)) for y in range(4, 53, 8)]; [q.line((x, 0, x, 53), fill=(26, 40, 62)) for x in range(4, 168, 8)]; fermo = u > (F[2][1] - F[2][0]) * .75; L = [(x, 27 - ((16 if x % 30 in (12, 13) else -9 if x % 30 in (15, 16) else 0) if x < 168 and x < (70 if fermo else 999) else 0)) for x in range(44, 168)]; q.line(L, fill=ROS if fermo else VERDE, width=2); h = spr(CUO, dict(r=(120, 110, 130) if fermo else ROS, R=(170, 160, 180) if fermo else (255, 160, 170))); z = 3 if fermo or int(t * 4) % 2 else 2; h = h.resize((11 * z, 10 * z), 0); paste(v, h, 24 - h.width // 2, 27 - h.height // 2)
        im.paste(v, (6 + sx, y0)); d.rectangle((5 + sx, y0 - 1, 174 + sx, y0 + 53), outline=BIANCO)
_f = fr('s7b')[0]; ev('s7b', _f[0][0] + .7, 'boom'); ev('s7b', _f[0][0] + .75, 'clang'); ev('s7b', _f[1][0] - .1, 'boom'); ev('s7b', _f[1][0] + .4, 'squillo'); ev('s7b', _f[2][0] - .1, 'boom'); [ev('s7b', _f[2][0] + q, 'tic', 1) for q in (.1, .5)]; ev('s7b', _f[2][0] + (_f[2][1] - _f[2][0]) * .75, 'piatto')
# ------------------------------------------------------------------ 7c: si allarga la mappa: i mezzi arrivano da lontano
Z_ = lambda p: (90 + (p[0] - 90) * .5, 184 + (p[1] - 184) * .5); LONT = [(14, 106), (166, 104), (160, 260)]; CASI = [Z_((76, 124)), Z_((30, 196)), Z_((118, 226))]; FAR = [[(14, 106), (40, 122), Z_((42, 156)), CASI[0]], [(166, 104), (140, 130), Z_((142, 132)), Z_((110, 118)), Z_((92, 170)), CASI[1]], [(160, 260), (146, 232), Z_((146, 202)), CASI[2]]]
MAP2 = _mappa([[Z_(p) for p in q] for q in STR_[:8]] + FAR + [[(160, 260), (90, 256), Z_((76, 252))], [(14, 106), (18, 200), (34, 325)]], [Z_(c) for c in ((42, 156), (142, 132), (122, 246), (76, 124), (36, 208), (146, 202))] + LONT, .7)
def s7c(im, d, t, T, F):
    a = np.asarray(MAP2).copy(); D = (_X + _Y) % 2 == 0
    for x, y, r in ST: x, y = Z_((x, y)); q = np.hypot(_X - x, _Y - y); M = (q < r * .5) & D; a[M] = (226, 40, 60) if int(t * 5) % 2 else (150, 30, 50); a[(q < r * .5) & (q > r * .5 - 1.5)] = ROS
    for x, y in LONT: q = np.hypot(_X - x, _Y - y); M = (q < 21) & D; a[M] = (70, 130, 240); a[(q < 21) & (q > 19.5)] = BIANCO
    im.paste(Image.fromarray(a)); d = ImageDraw.Draw(im); icona(d, *Z_(OSP), 'H'); [icona(d, *p, 'P') for p in LONT]; u = (t - .35) / (T - .2)
    for k, (x, y) in enumerate(CASI):
        if u > 0:
            for i in range(50):
                if i / 50 < u * (.9 - k * .05) and i % 2: p = via(FAR[k], i / 50); d.rectangle((p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1), fill=ROS)
        r = (t * 24 + k * 6) % 15; d.ellipse((x - r, y - r, x + r, y + r), outline=GIALLO); d.polygon([(x - 7, y + 4), (x + 7, y + 4), (x, y - 9)], fill=GIALLO, outline=NERO); d.line((x, y - 4, x, y), fill=NERO); d.point((x, y + 2), fill=NERO)
    for k in range(3): alto(im, *via(FAR[k], u * (.9 - k * .05)), t + k * .3)
    d = ImageDraw.Draw(im)
    if t > F[1][0] - .1: cx, cy = 90, 246; d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=BIANCO, outline=NERO); d.rectangle((cx - 3, cy - 22, cx + 3, cy - 17), fill=ROS, outline=NERO); q = t * 4 - 1.57; d.pieslice((cx - 14, cy - 14, cx + 14, cy + 14), -90, -90 + (t * 229) % 360, fill=(250, 170, 160)); d.line((cx, cy, cx + math.cos(q) * 13, cy + math.sin(q) * 13), fill=NERO, width=2)
ev('s7c', .2, 'nino'); ev('s7c', 1.7, 'nino'); [ev('s7c', fr('s7c')[0][1][0] + i * .25, 'tic', i) for i in range(8)]
# ------------------------------------------------------------------ 8: sette su dieci
def s8(im, d, t, T, F):
    b = F[1][0]; im.paste((40, 36, 74), (0, 0, W, H)); [d.line((0, y, W, y), fill=(48, 44, 86)) for y in range(int(t * 10) % 10, H, 10)]; n = 0 if t < b + .5 else min(7, 1 + int((t - b - .5) / .24)); im2 = ambu(t, False)
    for i in range(10):
        x, y = (6, 94)[i % 2] - 1, 97 + i // 2 * 31; q = im2.resize((61, 34), 0) if False else ambu(0, False).resize((57, 32), 0); e = ease((t - i * .07) / .3)
        if i < n: d.rectangle((x, y, x + 80, y + 29), fill=(60, 150, 96) if i % 3 else (214, 220, 214), outline=BIANCO)
        else: d.rectangle((x, y, x + 80, y + 29), fill=(56, 52, 98), outline=(90, 84, 140))
        paste(im, q, x + 10 - 120 * (1 - e) * (1 if i % 2 == 0 else -1), y - 2); d = ImageDraw.Draw(im)
        if i < n: d.ellipse((x + 66, y + 3, x + 76, y + 13), fill=VERDE if i % 3 else BIANCO, outline=NERO)
    if n: text(d, 'bianchi e verdi', 90, 258, VERDE, 8, 'c', NERO)
[ev('s8', i * .07, 'passo', i) for i in range(10)]; _b = fr('s8')[0][1][0]; [ev('s8', _b + .5 + i * .24, 'sale', i * 2) for i in range(7)]; ev('s8', _b + 2.3, 'premio')
# ------------------------------------------------------------------ 9: la guardia medica
def s9(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        im.paste(CN(H), (0, 0)); stelline(d, t, 40, 150); d.ellipse((140, 98, 164, 122), fill=(250, 240, 200)); d.ellipse((134, 95, 156, 117), fill=(28, 32, 84)); d.rectangle((0, 236, W, H), fill=(60, 58, 84)); d.line((0, 236, W, 236), fill=(120, 116, 150)); d.rectangle((54, 130, 128, 236), fill=(70, 96, 150), outline=NERO); d.rectangle((54, 130, 128, 148), fill=(36, 48, 96), outline=NERO); text(d, 'GUARDIA', 91, 131, GIALLO, 8, 'c'); text(d, 'MEDICA', 91, 140, GIALLO, 8, 'c'); d.rectangle((66, 156, 116, 235), fill=(255, 232, 170), outline=NERO); pers(im, 91, 235, *MED, 2 if int(t * 3) % 2 else 0, k=3)
        for i in range(5): x = (i * 44 + t * 30) % 230 - 30; (x < 58 or x > 122) and tizio(im, x, 250, i, int(t * 6 + i) % 2)
    else:
        u = t - b; im.paste((34, 44, 84), (0, 0, W, H)); d.rectangle((6, 112, 173, 176), fill=(48, 62, 112), outline=GRIG2); d.rectangle((6, 190, 173, 254), fill=(48, 62, 112), outline=GRIG2); text(d, 'MEDIA ITALIA', 12, 118, BIANCO); text(d, 'LOMBARDIA', 12, 196, GIALLO)
        for k, (n, y) in enumerate(((20, 150), (10, 228))):
            for i in range(20):
                x = 17 + i % 10 * 16; yy = y + i // 10 * 22
                if u > .2 + k * .9 + i * .035: pers(im, x, yy, *(MED if i < n else ((44, 54, 98), (44, 54, 98), (44, 54, 98))), 0, k=1, p=(240, 190, 150) if i < n else (44, 54, 98))
        text(ImageDraw.Draw(im), 'per abitante, 2021', 90, 260, GRIGIO, 8, 'c')
ev('s9', .1, 'vento'); _b = fr('s9')[0][1][0] - .12; [ev('s9', _b + .2 + k * .9 + i * .07, 'blip2', i) for k in (0, 1) for i in range(10 - k * 5)]; ev('s9', _b + 1.7, 'spento')
# ------------------------------------------------------------------ 10: l'alternativa
def s10(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        u = ease((t - .9) / 2.5); carta(im, t); alto(im, *via(STR_[1], u), t, True); d = ImageDraw.Draw(im); [d.rectangle((p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1), fill=VERD2) for p in (via(STR_[1], i / 24) for i in range(1, 24) if i % 2 and i / 24 > u)]; cartello(d, 90, 228, 'ORE 10:00', VERDE, NERO, 16, VERDE)
        if u > .95: scintille(d, *OSP, (t * 1.2) % .4, 8)
    else:
        u = t - b; im.paste((250, 232, 196), (0, 0, W, H)); d.rectangle((0, 242, W, H), fill=(176, 130, 96)); [d.line((0, y, W, y), fill=(150, 106, 78)) for y in range(250, H, 10)]; d.line((0, 180, W, 180), fill=(228, 206, 168)); d.rectangle((110, 110, 162, 154), fill=(130, 204, 244), outline=NERO); d.line((136, 110, 136, 154), fill=BIANCO); d.line((110, 132, 162, 132), fill=BIANCO); d.ellipse((140, 114, 152, 126), fill=GIALLO)
        v = Image.new('RGBA', (62, 40)); letto(v, 4, 34, t); v = v.resize((124, 80), 0); paste(im, v, 8, 174); d = ImageDraw.Draw(im); d.line((64, 124, 64, 242), fill=GRIG2, width=2); d.line((54, 124, 74, 124), fill=GRIG2, width=2); flebo(d, 56, 148); d.line((56, 172, 56, 190), fill=(206, 40, 62), width=2); d.line((56, 190, 50, 212), fill=(206, 40, 62), width=2); q = (u * 1.5) % 1; goccia(d, 56, 172 + q * 16, 1)
        pers(im, 146, 246, *INF, 2 if int(t * 3) % 3 == 0 else 0, True, k=3); d = ImageDraw.Draw(im)
        if u > .7: cartello(d, 90, 254, 'NESSUN VIAGGIO', VERDE, NERO)
ev('s10', .2, 'premio'); [ev('s10', .9 + i * .3, 'passo', i) for i in range(8)]; ev('s10', 3.3, 'moneta', 4); ev('s10', fr('s10')[0][1][0] + .6, 'premio')
# ------------------------------------------------------------------ 11: nel dubbio, 112
K11 = [fr('s11')[0][0][1] - q for q in (1.15, .9, .65)]
def s11(im, d, t, T, F):
    im.paste((196, 48, 66), (0, 0, W, H)); n = sum(t > x for x in K11)
    for i in range(6): r = (t * 50 + i * 40) % 240; d.ellipse((90 - r, 180 - r, 90 + r, 180 + r), outline=(222, 84, 92), width=2)
    d.rounded_rectangle((40, 96, 140, 262), 8, fill=(36, 38, 62), outline=NERO); d.rounded_rectangle((45, 102, 135, 256), 5, fill=(226, 236, 244)); d.rectangle((50, 108, 130, 136), fill=(44, 70, 120)); text(d, '112'[:n] + ('_' if int(t * 4) % 2 and n < 3 else ''), 90 if n == 3 else 66, 115, GIALLO if n == 3 else BIANCO, 16, 'c' if n == 3 else 'l')
    for i in range(9): x, y = 53 + i % 3 * 26, 142 + i // 3 * 26; giu = (i == 0 and (0 < t - K11[0] < .15 or 0 < t - K11[1] < .15)) or (i == 1 and 0 < t - K11[2] < .15); d.rounded_rectangle((x, y + giu, x + 21, y + 21 + giu), 3, fill=GIALLO if giu else BIANCO, outline=GRIG2); text(d, str(i + 1), x + 11, y + 7 + giu, NERO, 8, 'c')
    d.rounded_rectangle((60, 222, 120, 248), 8, fill=VERDE if n < 3 or int(t * 6) % 2 else BIANCO, outline=NERO); text(d, 'CHIAMA', 91, 232, NERO, 8, 'c')
[ev('s11', x, 'tasto', p) for x, p in zip(K11, (0, 0, 2))]; ev('s11', K11[2] + .35, 'premio'); ev('s11', .1, 'boom')
# ------------------------------------------------------------------ 12: e intorno a te?
def s12(im, d, t, T, F):
    f = F[1][1] + .1
    if t > f: s1(im, d, t - T + 5 * .001 if False else max(0, t - f) * .9, T, fr('s1')[0]); return
    carta(im, t, cres=[.9 + .1 * math.sin(t * 5 + i) for i in range(3)]); d = ImageDraw.Draw(im); x, y = 84, 192 - abs(round(6 * math.sin(t * 5))); d.ellipse((74, 194, 94, 200), fill=(60, 90, 60)); d.polygon([(x - 10, y - 14), (x + 10, y - 14), (x, y + 6)], fill=ROS, outline=NERO); d.ellipse((x - 14, y - 34, x + 14, y - 8), fill=ROS, outline=NERO); text(d, 'TU', x + 1, y - 25, BIANCO, 8, 'c')
[ev('s12', i * .6, 'blip2', i) for i in range(5)]; ev('s12', fr('s12')[0][1][1] + .1, 'nino')
