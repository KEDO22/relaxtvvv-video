"""Una talpa in una sonda buca Como: macerie, oro, terme, ghiaia, palude, argilla con i sassi del ghiaccio, roccia a 180 metri."""
from base import *
MUSICA = [('sonda', 's1', 's4'), ('oro', 's4', 's6'), ('sonda', 's6', 's7'), ('fango', 's7', 's9'), ('gelo', 's9', 's10'), ('oro', 's10', 's12'), ('pompe', 's12', 's13'), ('sonda', 's13', None)]
BRANI_MIEI = {
 'sonda': dict(accordi='Em Em C D Em G Am D', voci=[('E4:1 G4:1 B4:1 E5:2 D5:1|B4:1 D5:1 B4:1 G4:3|C5:1 E5:1 G5:1 E5:2 C5:1|D5:1 F#5:1 A5:1 F#5:3|E5:1 -:1 E5:1 G5:2 B5:1|A5:1 G5:1 D5:1 B4:3|C5:1 A4:1 C5:1 E5:3|F#5:2 D5:1 A4:3', .08, .125, 'p')], bat=.032, modo='x'),
 'oro': dict(accordi='G D Em C G D C G', voci=[('B5:1 G5:1 D5:1 B5:2 D6:1|A5:1 F#5:1 D5:1 A5:3|G5:1 B5:1 E5:1 G5:2 B5:1|C6:2 B5:1 G5:3|D5:1 G5:1 B5:1 D6:3|F#5:1 A5:1 D6:1 A5:3|E5:1 G5:1 C6:1 G5:3|G5:4 -:2', .07, .25, 'p')], bat=.026, modo='barca'),
 'fango': dict(accordi='Gm Gm Eb_ Dm Gm Bb Dm Gm'.replace('Eb_', 'Bb'), voci=[('G4:2 Bb4:1 A4:3|G4:1 F#4:1 G4:1 D4:3|Bb4:2 D5:1 C5:3|A4:2 F4:1 D4:3|D5:2 C#5:1 D5:3|F5:2 D5:1 Bb4:3|A4:1 G#4:1 A4:1 F4:3|G4:5 -:1', .085, .25, 'p')], bat=.016, modo='lento'),
 'gelo': dict(accordi='C Em Am Em F C Dm G', voci=[('E6:3 G5:3|B5:3 G5:3|C6:3 E5:3|B5:5 -:1|A5:3 C6:3|G5:3 E5:3|F5:3 A5:3|D6:5 -:1', .07, .5, 't'), ('C5:1 -:5|E5:1 -:5|A4:1 -:5|E5:1 -:5', .04, .125, 'p')], bat=0, modo='lento', vb=.16),
 'pompe': dict(accordi='Dm Dm Gm Gm Dm Dm A A', voci=[('D5:1 D5:1 F5:1 D5:1 D5:1 A5:1|D5:1 D5:1 F5:1 G#5:1 A5:2|G4:1 G4:1 Bb4:1 G4:1 G4:1 D5:1|G4:1 G4:1 Bb4:1 C#5:1 D5:2|F5:1 E5:1 D5:1 F5:3|A5:1 G5:1 F5:1 A5:3|C#5:1 E5:1 G5:1 E5:3|A5:3 C#5:3', .075, .25, 'p')], bat=.036, modo='x')}
EFFETTI_MIEI = {
 'clang': lambda P, Z, t, p: (P(t, 1240, .25, .09, .25, dec=.08), P(t, 1870, .2, .05, .125, dec=.06), P(t, 120, .2, .35, forma='t', f2=50, dec=.08), Z(t, 6000, .05, .15, .015)),
 'trapano': lambda P, Z, t, p: (P(t, 62 + p * 4, .55, .10, .25, f2=78 + p * 4), Z(t, 1100, .55, .05, .5)),
 'plof': lambda P, Z, t, p: (P(t, 900 - p % 4 * 90, .22, .06, .5, f2=240), Z(t + .02, 2600, .1, .06, .04)),
 'succhia': lambda P, Z, t, p: [P(t + i * .09, 180 + i * 34, .06, .07, .25, f2=260 + i * 40) for i in range(8)],
 'bolla': lambda P, Z, t, p: P(t, 150 + p % 4 * 30, .13, .13, forma='t', f2=420 + p % 4 * 60)}
# ------------------------------------------------------------------ i terreni
def _tex(w, h, seed, base, lu, sc, extra=None):
    im = terra(w, h, seed, base, lu, sc)
    if extra: extra(ImageDraw.Draw(im), random.Random(seed + 9), w, h)
    return im
def _ciottoli(d, r, w, h):
    for _ in range(w * h // 70):
        x, y, a = r.randrange(-3, w), r.randrange(-3, h), r.choice((2, 3, 3, 4, 5)); c = r.choice(((196, 190, 180), (158, 152, 150), (224, 206, 176), (134, 112, 100), (176, 146, 116)))
        d.ellipse((x, y, x + a + 3, y + a), fill=c, outline=(104, 78, 58)); d.line((x + 2, y + 1, x + a, y + 1), fill=BIANCO)
def _lamine(d, r, w, h):
    for y in range(0, h, 6):
        d.line((0, y, w, y), fill=(86, 100, 126)); d.line((0, y + 1, w, y + 1), fill=(136, 152, 172))
def _legnetti(d, r, w, h):
    for _ in range(w * h // 900):
        x, y, L = r.randrange(w), r.randrange(h), r.randrange(5, 16); d.line((x, y, x + L, y + r.choice((-2, 0, 1, 3))), fill=r.choice(((110, 70, 44), (138, 90, 54))), width=2)
def _cocci(d, r, w, h):
    for _ in range(w * h // 260):
        x, y = r.randrange(w), r.randrange(h); q = r.random()
        if q < .45: d.rectangle((x, y, x + 8, y + 4), fill=(186, 84, 62), outline=(96, 44, 40)); d.line((x + 1, y + 1, x + 6, y + 1), fill=(222, 124, 90))
        elif q < .75: d.polygon([(x, y), (x + 7, y + 2), (x + 3, y + 7)], fill=(226, 142, 84), outline=(112, 62, 44))
        else: d.rectangle((x, y, x + 6, y + 5), fill=(186, 180, 168), outline=(92, 84, 82))
def _roccia(d, r, w, h):
    for y in range(0, h, 13):
        d.line((0, y, w, y), fill=(92, 92, 108))
        for x in range(r.randrange(20), w, 27): d.line((x, y, x + r.randrange(-3, 4), y + 13), fill=(92, 92, 108)); d.line((x + 3, y + 3, x + 12, y + 3), fill=(190, 190, 200))
TH = 620
RIP = _tex(W, TH, 21, (116, 84, 66), (142, 106, 82), (88, 62, 52), _cocci); GHI = _tex(W, TH, 22, (206, 170, 110), (228, 198, 142), (168, 132, 84), _ciottoli)
MUD = _tex(W, TH, 23, (62, 54, 48), (82, 74, 58), (44, 38, 40), _legnetti); ARGL = _tex(W, TH, 24, (110, 126, 150), (130, 146, 168), (92, 106, 132), _lamine)
SABG = _tex(W, TH, 25, (196, 164, 118), (216, 188, 142), (168, 136, 96)); ROC = _tex(W, TH, 26, (148, 148, 162), (168, 168, 182), (124, 124, 140), _roccia)
STR = [(0, 10, RIP), (10, 22, GHI), (22, 45, MUD), (45, 60, ARGL), (60, 180, SABG), (180, 189, ROC)]      # profondita' in metri (indicative)
def fondo(im, tx, sc): im.paste(tx.crop((0, int(sc), W, int(sc) + H)), (0, 0))
# ------------------------------------------------------------------ la talpa e la sonda
TALPA = ["...yyyyyy...", "..yyyyyyyy..", ".yyywwyyyyy.", ".oooooooooo.", "..mmmmmmmm..", ".mmkmmmmkmm.", ".mmmmrrmmmm.", ".mmmrrrrmmm.", "..mmmrrmmm..", "...mwwwwm...", "....mmmm...."]
CTA = dict(P, m=(98, 78, 104), r=(244, 150, 160)); T1 = spr(TALPA, CTA); T2 = spr(TALPA[:5] + [".mmmmmmmmmm."] + TALPA[6:], CTA); T3 = spr(TALPA[:5] + [".mwwkmmkwwm."] + TALPA[6:9] + ["...mkkkkm...", "...mkkkkm..."], CTA)
def sonda(im, x, y, t, giri=1.0, faccia=0, cavo=0):
    """x = centro, y = punta della trivella. Alta 46 pixel"""
    d = ImageDraw.Draw(im); x, y = int(x), int(y); b = y - 17
    if cavo is not None: d.rectangle((x - 1, cavo, x + 1, b - 28), fill=GRIG2); d.line((x - 1, cavo, x - 1, b - 28), fill=GRIGIO)
    d.rectangle((x - 16, b - 27, x + 16, b), fill=NERO); d.rectangle((x - 15, b - 26, x + 15, b - 1), fill=(226, 92, 62)); d.line((x - 15, b - 26, x + 15, b - 26), fill=(255, 160, 110)); d.line((x - 15, b - 26, x - 15, b - 1), fill=(255, 160, 110)); d.rectangle((x + 12, b - 25, x + 15, b - 1), fill=(160, 54, 52))
    d.rectangle((x - 6, b - 31, x + 6, b - 27), fill=GRIG2, outline=NERO)
    d.rectangle((x - 9, b - 23, x + 8, b - 8), fill=NERO); d.rectangle((x - 8, b - 22, x + 7, b - 9), fill=(150, 220, 236)); q = T3 if faccia else (T2 if (t * .6) % 1 > .94 else T1); paste(im, q, x - 6, b - 20); d.line((x - 8, b - 9, x + 7, b - 9), fill=NERO)
    for i in range(-15, 15, 6): d.polygon([(x + i, b - 1), (x + i + 3, b - 6), (x + i + 6, b - 6), (x + i + 3, b - 1)], fill=GIALLO)
    d.line((x - 15, b - 7, x + 15, b - 7), fill=NERO)
    for k in range(18):
        r = int(13 * (1 - k / 18)) + 1; yy = b + k; d.line((x - r, yy, x + r, yy), fill=(176, 192, 206))
        for s in range(3):
            u = ((t * 2.2 * giri + k / 9 + s / 3) % 1) * 2 - 1; xx = x + u * r; d.line((xx, yy, min(x + r, xx + 2), yy), fill=(86, 100, 124))
        d.point((x - r, yy), fill=NERO); d.point((x + r, yy), fill=NERO)
def scavo(d, x, y, y0=0):
    c, n = (34, 26, 36), (18, 12, 22); b = int(y) - 14
    if b > y0: d.rectangle((x - 18, y0, x + 18, b), fill=c); d.line((x - 18, y0, x - 18, b), fill=n); d.line((x + 18, y0, x + 18, b), fill=n)
    for k in range(15):
        if b + k >= y0: d.line((x - 18 + k, b + k, x + 18 - k, b + k), fill=c)
def schizzi(d, x, y, t, c, n=14, w=30):
    for i in range(n):
        u = (t * 2.3 + i * .618) % 1; a = (i * 7 % n) / (n - 1) * 2 - 1; xx = x + a * (14 + w * u); yy = y - 24 * u + 34 * u * u; r = i % 2 + 1; d.rectangle((xx, yy, xx + r, yy + r), fill=c[i % len(c)])
def carota(im, m):
    """la carota estratta: lo spaccato di Como in scala (150 pixel = 180 metri), si riempie scendendo"""
    d = ImageDraw.Draw(im); x0, y0, k = 7, 112, .83; d.rectangle((x0 - 2, y0 - 3, x0 + 12, y0 + 153), fill=NERO); d.rectangle((x0 - 1, y0 - 2, x0 + 11, y0 + 152), outline=BIANCO); d.rectangle((x0, y0 - 1, x0 + 10, y0 + 151), fill=(36, 34, 62))
    for i, (a, b, tx) in enumerate(STR):
        b = min(b, m, 181)
        if b > a: ya, yb = y0 + int(a * k), y0 + max(int(a * k) + 1, int(b * k)); im.paste(tx.crop((20, 100, 31, 100 + yb - ya)), (x0, ya)); d.line((x0, ya, x0 + 10, ya), fill=NERO)
    y = y0 + int(min(m, 180) * k); d.polygon([(x0 + 14, y), (x0 + 19, y - 4), (x0 + 19, y + 4)], fill=GIALLO, outline=NERO); cartello(d, 172, 100, f'-{int(m)} m', GIALLO, NERO, 8, BIANCO, 'r')
# ------------------------------------------------------------------ Como
def duomo():
    """Duomo di Como semplificato, visto da davanti: 67 pixel, come 75 metri nella scena in scala"""
    im = Image.new('RGBA', (48, 67)); d = ImageDraw.Draw(im); m, o, l, v, v2, v3 = (236, 230, 216), (176, 168, 166), BIANCO, (92, 168, 148), (56, 124, 116), (150, 212, 186)
    d.rectangle((14, 24, 33, 36), fill=m); d.rectangle((30, 24, 33, 36), fill=o)
    for x in (16, 21, 26, 31): d.rectangle((x - 1, 26, x, 33), fill=(70, 60, 96))
    d.line((12, 23, 35, 23), fill=l)
    for k in range(13): r = int(11.5 * math.sqrt(1 - ((12 - k) / 13) ** 2)) + 1; d.line((24 - r, 10 + k, 23 + r, 10 + k), fill=v); d.line((24 + r // 3, 10 + k, 23 + r, 10 + k), fill=v2); d.point((24 - r + 2, 10 + k), fill=v3)
    d.line((19, 13, 17, 22), fill=v2); d.line((23, 10, 23, 22), fill=v3); d.rectangle((21, 5, 26, 10), fill=m); d.rectangle((23, 6, 24, 9), fill=(70, 60, 96)); d.polygon([(20, 5), (27, 5), (23, 2)], fill=v2); d.line((23, 0, 23, 3), fill=GIALLO)
    d.polygon([(0, 66), (0, 48), (11, 43), (11, 40), (23, 33), (36, 40), (36, 43), (47, 48), (47, 66)], fill=m); d.line((0, 48, 11, 43), fill=l); d.line((11, 40, 23, 33), fill=l); d.line((23, 33, 36, 40), fill=o); d.line((36, 43, 47, 48), fill=o)
    for x, y in ((0, 42), (11, 35), (35, 35), (46, 42)): d.rectangle((x, y, x + 1, 66), fill=o); d.line((x, y - 3, x, y), fill=l)
    d.line((23, 29, 23, 33), fill=l); d.line((22, 31, 24, 31), fill=l)
    d.ellipse((18, 41, 29, 52), fill=(74, 64, 120), outline=o); d.line((23, 42, 23, 51), fill=AZZ); d.line((19, 46, 28, 46), fill=AZZ); d.point((21, 44), fill=GIALLO); d.point((26, 49), fill=ROSSO)
    for x in (5, 23, 41): d.rectangle((x - 3, 58, x + 3, 66), fill=(96, 58, 44)); d.line((x - 2, 57, x + 2, 57), fill=(96, 58, 44)); d.line((x - 4, 57, x - 4, 66), fill=o); d.line((x + 4, 57, x + 4, 66), fill=o)
    for x in (7, 40): d.rectangle((x - 1, 49, x, 54), fill=(74, 64, 120))
    return im
DUO = duomo(); CASE = [palazzo(20, 2, 11, 3, 2, seed=1), palazzo(22, 3, 10, 1, 2, seed=2), palazzo(18, 2, 11, 0, 2, seed=3), palazzo(20, 3, 10, 2, 2, seed=4), palazzo(18, 2, 10, 4, 2, seed=5)]
def monte(d, pts, c, lu, base):
    d.polygon([*pts, (pts[-1][0], base), (pts[0][0], base)], fill=c)
    for a, b in zip(pts, pts[1:]): d.line((*a, *b), fill=lu)
def monti(im, d, base):
    monte(d, [(-4, base - 50), (20, base - 84), (44, base - 66), (70, base - 30), (92, base)], (96, 140, 150), (140, 184, 184), base)
    monte(d, [(70, base), (104, base - 40), (132, base - 78), (150, base - 92), (184, base - 70)], (78, 128, 108), (126, 176, 126), base); r = random.Random(5)
    for _ in range(60):
        x = r.randrange(96, 180); y = r.randrange(base - 84, base - 6)
        if im.getpixel((x, y)) == (78, 128, 108): d.line((x, y, x + 2, y), fill=(56, 104, 92)); d.point((x + 1, y - 1), fill=(56, 104, 92))
    for x, y in ((140, 48), (152, 60), (146, 30), (164, 40), (158, 76)): d.rectangle((x, base - y, x + 4, base - y + 3), fill=(246, 222, 186)); d.line((x, base - y, x + 4, base - y), fill=(200, 92, 66))
def torre(d, x, g, t):
    for a in (-1, 1): d.line((x + a * 17, g, x + a * 7, g - 74), fill=NERO, width=3); d.line((x + a * 17, g, x + a * 7, g - 74), fill=(240, 180, 60))
    for i in range(6): y = g - 6 - i * 12; w = 17 - 10 * (g - y) / 74; w2 = 17 - 10 * (g - y + 12) / 74; d.line((x - w, y, x + w, y), fill=(240, 180, 60)); d.line((x - w, y, x + w2, y - 12), fill=(190, 130, 40))
    d.rectangle((x - 10, g - 79, x + 10, g - 73), fill=GRIG2, outline=NERO); d.rectangle((x - 2, g - 83, x + 2, g - 79), fill=ROSSO if int(t * 4) % 2 else (110, 30, 40))
def citta(im, d, t, g=190, lago=True, gente=True):
    cielo(im, CG, g); nuvole(d, t, ((10, 12), (110, 20), (60, 96))); monti(im, d, g - 2)
    for i, x in enumerate((98, 116, 158, 140, 168)): q = CASE[i]; paste(im, q, x, g - q.height + 1)
    paste(im, DUO, 124, g - 66)
    if lago: acqua(d, 0, 40, g + 4, g + 14, t); d.polygon([(6 + t * 2, g + 4), (26 + t * 2, g + 4), (23 + t * 2, g + 8), (9 + t * 2, g + 8)], fill=BIANCO); d.polygon([(16 + t * 2, g - 16), (16 + t * 2, g + 2), (27 + t * 2, g + 2)], fill=(250, 226, 170)); d.line((15 + t * 2, g - 17, 15 + t * 2, g + 3), fill=LEG['s'])
def suolo(im, d, g, lago=True):
    im.paste(RIP.crop((0, 0, W, H - g)), (0, g)); d.rectangle((0, g, W, g + 3), fill=(206, 200, 190)); d.line((0, g, W, g), fill=BIANCO)
    for x in range(0, W, 12): d.line((x, g, x, g + 3), fill=(150, 146, 146))
    if lago: d.rectangle((0, g, 41, g + 16), fill=(150, 146, 146))
# ------------------------------------------------------------------ 1: la sonda attacca la piazza
def s1(im, d, t, T, F):
    g = 190; b = F[1][0] - .1; q = 1 if int(t * 22) % 2 else 0; y = 196 + 20 * ease(t / .8) + 62 * ease((t - .9) / 2.2); citta(im, d, t, g); suolo(im, d, g); acqua(d, 0, 39, g + 3, g + 14, t); d.polygon([(6 + t * 2, g + 2), (26 + t * 2, g + 2), (23 + t * 2, g + 6), (9 + t * 2, g + 6)], fill=BIANCO)
    scavo(d, 74, y, g); torre(d, 74, g, t); sonda(im, 74 + q, y, t, 1.6, 0, g - 73); schizzi(d, 74, g - 1, t, ((142, 106, 82), (186, 84, 62), (88, 62, 52)), 22, 40); tizio(im, 112, g + 1, 2, 2 if t > .5 else 0); tizio(im, 166, g + 1, 3, int(t * 6) % 2)
    if t > b:
        O = (('coccio', -46), ('moneta', 34), ('mattone', 70), ('osso', -20), ('sasso', 52), ('moneta', -62))
        for i, (n, vx) in enumerate(O):
            u = (t - b - i * .1)
            if u > 0:
                x, yy = 74 + vx * u * 1.1, g - 4 - 150 * u + 150 * u * u
                if yy < g - 1:
                    if n == 'moneta': d.ellipse((x - 4, yy - 4, x + 4, yy + 4), fill=GIALLO, outline=(170, 110, 40))
                    elif n == 'coccio': d.polygon([(x - 5, yy), (x + 5, yy - 3), (x + 2, yy + 5)], fill=ARANCIO, outline=NERO)
                    elif n == 'mattone': d.rectangle((x - 5, yy - 3, x + 5, yy + 2), fill=(186, 84, 62), outline=NERO)
                    elif n == 'osso': d.rectangle((x - 5, yy - 1, x + 5, yy + 1), fill=LEG['m'], outline=NERO)
                    else: d.ellipse((x - 4, yy - 3, x + 4, yy + 3), fill=GRIGIO, outline=NERO)
[ev('s1', i * .5, 'trapano', i) for i in range(7)]; ev('s1', 0, 'boom'); [ev('s1', fr('s1')[0][1][0] - .1 + i * .1, 'pop', i) for i in range(6)]
# ------------------------------------------------------------------ 2: i monti si tuffano sotto la citta'
def conca(x): return 200 + 150 * (1 - min(1, abs(x - 90) / 62) ** 2.0) if abs(x - 90) < 62 else 200 - (abs(x - 90) - 62) * 2.9
def s2(im, d, t, T, F):
    g = 196; cielo(im, CG, H); nuvole(d, t, ((20, 8), (120, 18), (70, 100))); b = F[1][0]
    a = np.asarray(im).copy(); R = np.asarray(ROC.crop((0, 0, W, H))); yy = np.arange(H)[:, None]; C = np.array([conca(x) for x in range(W)])[None]; M = yy >= C; a[M] = R[M]; im.paste(Image.fromarray(a))
    for x in range(W):
        y = int(conca(x))
        if y < g - 2: d.line((x, y - 2, x, y + 3 + x * 7 % 3), fill=(86, 148, 96)); d.point((x, y - 3), fill=(140, 196, 120))
    for x in range(28, 153):
        y = int(min(H, conca(x)))
        if y > g: d.line((x, g, x, y - 1), fill=(30, 26, 48)); d.point((x, y), fill=BIANCO)
    d.rectangle((29, g, 151, g + 3), fill=(206, 200, 190)); d.line((29, g, 151, g), fill=BIANCO); q = DUO.resize((32, 45), 0); paste(im, q, 92, g - 44)
    for i, x in enumerate((34, 52, 70, 124)): c = CASE[i].crop((0, 0, 24, CASE[i].height)); paste(im, c.resize((18, int(c.height * .75)), 0), x, g - int(c.height * .75) + 1)
    if t < b:
        for s, x in ((1, 16), (-1, 164)):
            if int(t * 6) % 3: freccia(d, x, 122 + int(t * 14) % 8, 'giu', GIALLO, 6)
        cartello(d, 34, 210, 'ROCCIA', GIALLO, NERO); cartello(d, 146, 210, 'ROCCIA', GIALLO, NERO)
    else:
        u = t - b; n = int(u * 9) % 4
        for i in range(3): r = (u * 46 + i * 24) % 72; d.arc((90 - r, g + 6 - r, 90 + r, g + 6 + r), 30, 150, fill=CIANO)
        j = round(abs(math.sin(u * 6)) * 5); grande(im, '?', 90, 216 - j, 4, GIALLO, 2, 'c')
ev('s2', .3, 'blip2'); ev('s2', .8, 'blip2', 1); ev('s2', 1.3, 'blip2', 2); [ev('s2', fr('s2')[0][1][0] + i * .5, 'ossigeno', i * 2) for i in range(4)]
# ------------------------------------------------------------------ 3: dieci metri di roba nostra
def s3(im, d, t, T, F):
    u = ease(t / (T - .2)) * .6 + .4 * t / T; sc = int(250 * u); g = 128 - sc; cielo(im, CG, H)
    if g > 0: paste(im, CASE[1], 30, g - CASE[1].height); paste(im, CASE[3], 128, g - CASE[3].height)
    im.paste(RIP.crop((0, max(0, -g), W, max(0, -g) + H - max(0, g))), (0, max(0, g)))
    if g > -6: d.rectangle((0, g, W, g + 4), fill=(206, 200, 190)); d.line((0, g, W, g), fill=BIANCO)
    Y = lambda w: g + w
    for r_ in range(5):       # fondazioni
        for c in range(4): x = 118 + c * 15 + (r_ % 2) * 7; d.rectangle((x, Y(24 + r_ * 9), x + 13, Y(31 + r_ * 9)), fill=(206, 196, 178), outline=(110, 98, 92))
    for x, w in ((34, 120), (140, 236), (40, 286)):   # anfore rotte
        d.ellipse((x - 9, Y(w - 13), x + 9, Y(w + 11)), fill=(226, 142, 84), outline=NERO); d.rectangle((x - 4, Y(w - 20), x + 4, Y(w - 12)), fill=(226, 142, 84), outline=NERO); d.line((x - 8, Y(w - 2), x - 3, Y(w + 3)), fill=NERO); d.line((x - 3, Y(w + 3), x + 3, Y(w - 3)), fill=NERO); d.line((x + 3, Y(w - 3), x + 8, Y(w + 2)), fill=NERO); d.line((x - 5, Y(w - 7), x - 5, Y(w - 2)), fill=(255, 190, 130))
    d.rectangle((122, Y(150), 140, Y(206)), fill=(226, 222, 210), outline=NERO); [d.line((x, Y(152), x, Y(205)), fill=(170, 164, 164)) for x in (127, 131, 135)]; d.rectangle((118, Y(144), 144, Y(151)), fill=BIANCO, outline=NERO)
    for i in range(6): d.pieslice((26 + i * 7, Y(196) - i % 2 * 2, 36 + i * 7, Y(208) - i % 2 * 2), 180, 360, fill=(206, 96, 66), outline=NERO)
    sy = 150 + 72 * ease(t / 1.6); scavo(d, 90, sy, max(0, g)); q = int(t * 20) % 2; sonda(im, 90 + q, sy, t, 1.3, 0); d = ImageDraw.Draw(im); schizzi(d, 90, sy - 2, t, ((142, 106, 82), (186, 84, 62), (226, 142, 84)), 14, 26); carota(im, 10 * t / (T - .5) if t < T - .5 else 10)
    a, b = F[1]; k = int((t - a) / ((b - a) / 3)) if t >= a else -1
    if k >= 0: k = min(2, k); cartello(d, 100, 250, ('MURI', 'COCCI', 'TERRA PORTATA')[k], BIANCO, NERO, 8, GIALLO)
[ev('s3', i * .5, 'trapano', i % 4) for i in range(9)]; _f = fr('s3')[0][1]; [ev('s3', _f[0] + i * (_f[1] - _f[0]) / 3, 'sasso', i * 3) for i in range(3)]
# ------------------------------------------------------------------ 4: il vaso d'oro
def moneta(d, x, y, r=4, u=0):
    w = max(1, abs(math.cos(u)) * r); d.ellipse((x - w, y - r, x + w, y + r), fill=GIALLO, outline=(150, 92, 36))
    if w > 2: d.line((x - w / 2, y - r / 2, x - w / 2, y + r / 2), fill=(255, 244, 190))
def s4(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        d.rectangle((0, 0, W, 176), fill=(70, 34, 52)); d.rectangle((16, 92, 163, 172), fill=(36, 22, 44)); d.polygon([(60, 92), (76, 92), (118, 172), (50, 172)], fill=(92, 70, 74))
        for s in (0, 1):
            for i in range(5): x = 16 + i * 8 if not s else 156 - i * 8; h = 168 - i * 9 + round(math.sin(t * 2 + i)); d.rectangle((x, 92, x + 7, h), fill=(190, 48, 62) if i % 2 else (150, 32, 52)); d.line((x + 1, 92, x + 1, h), fill=(226, 90, 90))
        d.rectangle((16, 90, 163, 98), fill=(190, 48, 62)); [d.pieslice((16 + i * 15, 90, 30 + i * 15, 106), 0, 180, fill=(190, 48, 62), outline=GIALLO) for i in range(10)]
        d.rectangle((0, 170, W, 176), fill=LEG['m']); d.line((0, 170, W, 170), fill=LEG['l']); [d.line((x, 171, x, 176), fill=LEG['s']) for x in range(0, W, 14)]; cartello(d, 90, 112, 'TEATRO', GIALLO, NERO, 8, GIALLO)
        im.paste(RIP.crop((0, 40, W, 40 + H - 177)), (0, 177)); d.polygon([(56, 177), (126, 177), (116, 252), (66, 252)], fill=(40, 30, 40)); d.line((56, 177, 66, 252), fill=(160, 120, 92)); d.line((126, 177, 116, 252), fill=(160, 120, 92))
        x, y = 90, 251; d.rectangle((x - 13, y - 21, x + 13, y), fill=(122, 132, 128), outline=NERO); d.rectangle((x - 15, y - 25, x + 15, y - 20), fill=(150, 160, 154), outline=NERO); d.line((x - 10, y - 17, x - 10, y - 3), fill=(176, 186, 178)); [d.line((x - 12, y - 14 + i * 5, x + 12, y - 14 + i * 5), fill=(96, 104, 104)) for i in range(3)]
        for i in range(4): w = 8 + i * 3; u = (t * .9 + i * .25) % 1; d.line((90 - 20 * u - 15, 232 - 22 * u, 90 - 20 * u - 11, 232 - 22 * u), fill=GIALLO); d.line((90 + 20 * u + 11, 226 - 22 * u, 90 + 20 * u + 15, 226 - 22 * u), fill=GIALLO)
        ly = 177 + 34 * ease(t / 1.2); d.line((100, 170, 100, ly), fill=GRIG2); tizio(im, 130, 171, 2, 2 if t > 1 else 0, True); tizio(im, 40, 171, 0, 0)
        if t > .9 and int(t * 6) % 3: freccia(d, 90, 206 + int(t * 12) % 5, 'giu', GIALLO, 6)
    else:
        u = t - b; im.paste((48, 28, 52), (0, 0, W, H)); q = ImageDraw.Draw(im)
        for i in range(16): a = i / 16 * 6.283 + u * .35; a2 = a + .2; q.polygon([(90, 190), (90 + math.cos(a) * 260, 190 + math.sin(a) * 260), (90 + math.cos(a2) * 260, 190 + math.sin(a2) * 260)], fill=(92, 52, 62))
        x0, x1, y0, y1 = 38, 142, 148, 250; pi, pl, ps = (122, 132, 128), (168, 178, 170), (84, 92, 96)
        q.rectangle((x0, y0, x1, y1), fill=pi, outline=NERO); q.rectangle((x0 - 5, y0 - 9, x1 + 5, y0 + 2), fill=pl, outline=NERO); [q.line((x0 + 1, y, x1 - 1, y), fill=ps) for y in range(y0 + 12, y1, 13)]; q.rectangle((x0 + 4, y0 + 6, x0 + 7, y1 - 6), fill=pl)
        q.rectangle((70, y0 - 9, x1 - 8, y1 - 8), fill=(34, 24, 40), outline=NERO); n = int(1000 * min(1, u / 1.7)); tot = int(190 * min(1, u / 1.7)); r_ = random.Random(2)
        for i in range(tot): riga = i // 11; x = 76 + (i % 11) * 5.4 + (riga % 2) * 2; moneta(q, x, y1 - 13 - riga * 5, 4)
        for i in range(12): v = (u * 1.9 + i * .083) % 1; (u < 1.8) and moneta(q, 84 + i * 37 % 44, 96 + v * 90, 4, u * 12 + i)
        if u > 1.7:
            for i in range(9): v = ((u - 1.7) * .9 + i * .11) % 1; s = (-1, 1)[i % 2]; moneta(q, 100 + s * (20 + 70 * v), 150 - 70 * v + 180 * v * v, 4, u * 10 + i)
        scintille(q, 104, 170, (u * 1.1) % .5, 12, BIANCO, 180); cartello(q, 90, 106, f'x {n}', GIALLO, NERO, 16, GIALLO)
ev('s4', .2, 'passo'); ev('s4', 1.0, 'sale', 4); _b = fr('s4')[0][1][0] - .12; ev('s4', _b, 'boom'); [ev('s4', _b + i * .12, 'moneta', i) for i in range(14)]; ev('s4', _b + 1.75, 'premio')
# ------------------------------------------------------------------ 5: autosilo sopra, terme sotto
def auto(im, x, y, c, f=False):
    q = Image.new('RGBA', (34, 15)); d = ImageDraw.Draw(q); d.polygon([(0, 11), (0, 6), (6, 5), (11, 0), (23, 0), (28, 5), (33, 7), (33, 11)], fill=c, outline=NERO); d.polygon([(12, 2), (16, 2), (16, 5), (9, 5)], fill=CIANO); d.polygon([(18, 2), (22, 2), (26, 5), (18, 5)], fill=CIANO); d.rectangle((32, 7, 33, 8), fill=GIALLO); d.line((3, 7, 28, 7), fill=tuple(min(255, k + 50) for k in c))
    for w in (7, 26): d.ellipse((w - 4, 7, w + 4, 14), fill=NERO); d.rectangle((w - 1, 10, w + 1, 11), fill=GRIGIO)
    paste(im, q.transpose(Image.FLIP_LEFT_RIGHT) if f else q, x, y - 14)
ROMANO = ["..nnnn..", ".nnnnnn.", "..ppkp..", "..pppp..", "...pp...", ".pppppp.", "pppppppp", "p.pppp.p"]
ROM_SU = ["p.nnnn.p", "pnnnnnnp", "p.pkkp.p", "p.pppp.p", ".p.pp.p.", ".pppppp.", "..pppp..", "..pppp.."]
def s5(im, d, t, T, F):
    b = F[1][0] + 1.0; viva = t > b; im.paste((104, 184, 244), (0, 0, W, H)); nuvole(d, t, ((10, 8), (120, 16)))
    d.rectangle((0, 98, W, 186), fill=(176, 178, 186)); d.line((0, 98, W, 98), fill=BIANCO)
    for k in range(2):
        y = 103 + k * 41; d.rectangle((6, y, W - 7, y + 35), fill=(72, 74, 92)); d.rectangle((6, y, W - 7, y + 2), fill=(50, 50, 68))
        for x in range(28, W - 10, 44): d.rectangle((x, y + 3, x + 12, y + 4), fill=(255, 250, 210)); d.polygon([(x, y + 5), (x + 12, y + 5), (x + 20, y + 34), (x - 8, y + 34)], fill=(92, 94, 110))
        for x in (50, 94, 138): d.rectangle((x, y, x + 3, y + 35), fill=(206, 208, 212)); d.rectangle((x, y + 24, x + 3, y + 30), fill=GIALLO)
        d.line((6, y + 35, W - 7, y + 35), fill=BIANCO)
    auto(im, 12, 138, (196, 60, 70)); auto(im, 102, 138, (70, 150, 110)); auto(im, 58, 179, (240, 190, 70), True); u = ease((t - .2) / 2.2); auto(im, 190 - 48 * u - (0 if t < 2.3 else 0), 179, (76, 120, 210), True); d = ImageDraw.Draw(im); d.rectangle((12, 148, 32, 168), fill=BLU2, outline=BIANCO); text(d, 'P', 15, 151, BIANCO, 16)
    im.paste(RIP.crop((0, 100, W, 100 + H - 187)), (0, 187))
    # le terme
    A, B_ = ((236, 196, 140), (196, 92, 72)) if viva else ((150, 138, 128), (120, 104, 100)); y0, y1 = 197, 262
    d.rectangle((8, y0, 172, y1), fill=A, outline=NERO); d.rectangle((9, y1 - 22, 171, y1 - 1), fill=B_)
    for x in (14, 56, 98, 140):
        d.rectangle((x + 4, y0 + 8, x + 24, y1 - 12), fill=(112, 52, 62) if viva else (88, 78, 82)); d.pieslice((x + 4, y0 + 1, x + 24, y0 + 18), 180, 360, fill=(112, 52, 62) if viva else (88, 78, 82))
    for x in (8, 48, 90, 132, 166):
        h = 0 if viva else (0, 18, 6, 26, 4)[(8, 48, 90, 132, 166).index(x)]; d.rectangle((x, y0 + 4 + h, x + 6, y1), fill=BIANCO if viva else (186, 180, 172), outline=NERO)
        if not h: d.rectangle((x - 2, y0 + 1, x + 8, y0 + 5), fill=BIANCO if viva else (186, 180, 172), outline=NERO)
    if viva:
        for i, x in enumerate((26, 66, 112, 150)): q = spr(ROM_SU if (int(t * 4) + i) % 3 == 0 else ROMANO, P, i % 2 == 1); q = q.resize((q.width * 2, q.height * 2), 0); paste(im, q, x - 8, y1 - 28 + round(math.sin(t * 4 + i * 2)))
        d = ImageDraw.Draw(im); acqua(d, 10, 170, y1 - 14, y1 - 1, t)
        for i in range(12): v = (t * .7 + i * .083) % 1; x = 16 + i * 13 + 3 * math.sin(t * 3 + i); w = 1 + int(v * 3); d.rectangle((x, y1 - 20 - v * 34, x + w, y1 - 20 - v * 34 + w), fill=BIANCO)
        scintille(d, 90, 230, t - b, 14, GIALLO, 330)
    else:
        for i in range(10): d.polygon([(14 + i * 16, y1 - 1), (18 + i * 16, y1 - 6 - i % 3 * 2), (26 + i * 16, y1 - 1)], fill=(170, 160, 152), outline=NERO)
    cartello(d, 90, 188, 'TERME ROMANE', GIALLO, NERO)
ev('s5', .2, 'gorgo2'); ev('s5', 2.3, 'click'); _b = fr('s5')[0][1][0] + 1.0; ev('s5', _b, 'premio'); [ev('s5', _b + .3 + i * .33, 'goccia', i) for i in range(7)]
# ------------------------------------------------------------------ 6: la ghiaia del torrente
def s6(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        fondo(im, GHI, 60 + t * 62); sy = 222 + round(math.sin(t * 30)); scavo(d, 92, sy); sonda(im, 92, sy, t, 1.5); d = ImageDraw.Draw(im); schizzi(d, 92, sy - 2, t, ((224, 206, 176), (158, 152, 150), (196, 190, 180)), 26, 40); carota(im, 11 + 9 * min(1, t / 1.5)); return
    u = t - b; cielo(im, CG, 210); nuvole(d, t, ((20, 10), (110, 100))); monte(d, [(88, 210), (120, 150), (150, 112), (184, 94)], (78, 128, 108), (126, 176, 126), 262); im.paste((60, 120, 190), (0, 206, W, H)); acqua(d, 0, 110, 206, 214, t); L = 62 + 26 * min(1, u / 2)
    # delta a strati
    pend = lambda x: 196 - (x - 92) * 1.02 if x > 92 else 198 + (92 - x) * .05
    for x in range(int(L), 180): pass
    fx = 92 - (L - 62) * 1.6; a = np.asarray(im).copy(); g_ = np.asarray(GHI.crop((0, 30, W, 30 + H))); yy, xx = np.mgrid[0:H, 0:W]; top = np.where(xx > 92, 196 - (xx - 92) * 1.02, np.where(xx > fx, 199, 199 + (fx - xx) * 1.15)); M = (yy >= top + 3) & (xx > fx - 90); a[M] = g_[M]; fon = (yy > 268) & ~M; a[fon] = np.asarray(MUD.crop((0, 0, W, H)))[fon]; im.paste(Image.fromarray(a)); d = ImageDraw.Draw(im)
    for i in range(1, 5): x = fx + i * 22; d.line((x, 203, x - 56, 264), fill=(150, 112, 70))
    for x in range(int(fx), 180):
        y = 196 - (x - 92) * 1.02 if x > 92 else 198; h = 7; d.line((x, y - h + 4, x, y + 4), fill=AZZ); d.point((x, y - h + 4 + (int(x + t * 60) % 5 == 0)), fill=BIANCO)
        if int(x + t * 70) % 9 < 3: d.line((x, y - 1, x, y), fill=CIANO)
    for i in range(16):
        v = (u * .62 + i / 16) % 1; x = 182 - v * 1.25 * (182 - fx)
        if x > fx: y = (196 - (x - 92) * 1.02 if x > 92 else 198) - abs(math.sin(v * 50 + i)) * 7
        else: y = 199 + (fx - x) * 1.25
        r = 2 + i % 3; d.ellipse((x - r - 1, y - r, x + r + 1, y + r), fill=((196, 190, 180), (224, 206, 176), (158, 130, 110))[i % 3], outline=NERO)
    cartello(d, 52, 106, 'TORRENTE', CIANO, NERO); cartello(d, 118, 246, 'GHIAIA', GIALLO, NERO)
[ev('s6', i * .5, 'trapano', 4) for i in range(5)]; [ev('s6', .1 + i * .15, 'sasso', i * 5) for i in range(15)]; _b = fr('s6')[0][1][0]; ev('s6', _b - .1, 'vento'); [ev('s6', _b + i * .13, 'sasso', i * 3) for i in range(11)]
# ------------------------------------------------------------------ 7: la palude
RANA = ["..w..w...", ".vkvvkv..", ".vvvvvvv.", "vvvvvvvvv", "vv.vvv.vv"]
def s7(im, d, t, T, F):
    b = F[1][0] - .12
    if t < b:
        fondo(im, MUD, 40 + 60 * ease(t / 2.2)); sy = 190 + 34 * ease(t / 2); x = 92 + round(3 * math.sin(t * 5)); scavo(d, x, sy); sonda(im, x, sy, t, .45, 1); d = ImageDraw.Draw(im)
        for i in range(9): h = (4 + (i * 7 % 5) * 3 + 6 * ((t * .5 + i * .3) % 1)) * (2.2 if abs(i - 4) > 2 else .8); xx = x - 18 + i * 4; d.rectangle((xx, sy - 46, xx + 3, sy - 46 + h * .7), fill=(82, 74, 58)); d.point((xx + 1, sy - 46 + h * .7 + 1), fill=(82, 74, 58))
        for i in range(8): v = (t * .8 + i * .125) % 1; r = 1 + int(v * 5); xx = 40 + i * 37 % 120; yy = 250 - v * 60; d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(132, 120, 86)); d.point((xx - 1, yy - 1), fill=(190, 180, 130))
        carota(im, 22 + 15 * ease(t / 2)); cartello(d, 100, 250, ('BLOP', 'BLUB')[int(t * 2.4) % 2], (200, 190, 130), NERO); return
    u = t - b; im.paste(sfuma(W, 190, [(38, 52, 66), (62, 84, 78), (110, 124, 82), (190, 176, 104)]), (0, 0)); d.ellipse((118, 108, 142, 132), fill=(244, 226, 150))
    for x0, h, c in ((0, 40, (44, 66, 62)), (60, 26, (54, 78, 66)), (120, 36, (44, 66, 62))): monte(d, [(x0 - 20, 186), (x0 + 20, 186 - h), (x0 + 44, 186 - h + 10), (x0 + 84, 186)], c, (80, 104, 78), 190)
    im.paste(MUD.crop((0, 200, W, 200 + H - 198)), (0, 198)); acqua(d, 0, W, 184, 200, t * .5, (54, 78, 70), (84, 112, 80), (150, 166, 104))
    for i in range(3): y = 168 + i * 6; x = -40 + (t * (6 + i * 3) + i * 70) % 260; d.rectangle((x - 30, y, x + 34, y + 1), fill=(168, 178, 140))
    for x in (8, 14, 21, 150, 157, 165, 172, 96, 102):
        s = round(2 * math.sin(t * 1.7 + x)); h = 26 + x * 7 % 16; d.line((x, 192, x + s, 192 - h), fill=(108, 142, 76), width=1); d.rectangle((x + s - 1, 184 - h, x + s + 1, 193 - h), fill=(122, 76, 46)); d.line((x + 2, 192, x + 6 + s, 180 - h // 3), fill=(84, 118, 66))
    def tronco(x, y, L, ang):
        q = Image.new('RGBA', (L, 11)); e = ImageDraw.Draw(q); e.rectangle((4, 0, L - 1, 10), fill=LEG['m'], outline=NERO); e.line((5, 2, L - 2, 2), fill=LEG['l']); e.line((8, 6, L - 8, 6), fill=LEG['s']); e.line((14, 8, L - 16, 8), fill=LEG['d']); e.ellipse((0, 0, 8, 10), fill=LEG['l'], outline=NERO); e.point((4, 5), fill=LEG['s']); q = q.rotate(ang, Image.NEAREST, expand=True); paste(im, q, x - q.width // 2, y - q.height // 2)
    tronco(66, 196 + 32 * ease(u / 2.2), 66, 12 - 20 * ease(u / 2.2)); tronco(140, 240, 44, 22); tronco(30, 236, 40, -14); d = ImageDraw.Draw(im)
    jx = 46 + 50 * ease((u - .9) / .5); jy = 184 - 34 * math.sin(max(0, min(1, (u - .9) / .5)) * 3.14); d.ellipse((38, 184, 58, 188), fill=(96, 150, 84)); d.ellipse((84, 184, 106, 188), fill=(96, 150, 84)); paste(im, spr(RANA, dict(P, v=(120, 200, 90)), False), jx - 4, jy - 5)
    for i in range(5): v = (u * .6 + i * .2) % 1; r = 1 + int(v * 2); xx = 50 + i * 19; yy = 244 - v * 42; d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=(170, 160, 110))
    if t > F[1][0] + 1.3: cartello(d, 92, 256, 'OLTRE 10.000 ANNI', GIALLO, NERO)
[ev('s7', .1 + i * .28, 'bolla', i * 3) for i in range(8)]; _b = fr('s7')[0][1][0]; ev('s7', _b - .1, 'gorgo2'); ev('s7', _b + .8, 'salto'); ev('s7', _b + 1.3, 'splash'); [ev('s7', _b + 1.5 + i * .4, 'bolla', i) for i in range(4)]
# ------------------------------------------------------------------ 8: sassi nell'argilla
def sasso(d, x, y, r, seed=0):
    rr = random.Random(seed); p = [(x + math.cos(a / 8 * 6.283) * r * rr.uniform(.85, 1.2), y + math.sin(a / 8 * 6.283) * r * rr.uniform(.7, .95)) for a in range(8)]; d.polygon(p, fill=(178, 132, 116), outline=NERO); d.line((x - r * .5, y - r * .45, x + r * .1, y - r * .5), fill=(232, 196, 176), width=max(1, r // 6)); d.line((x - r * .2, y + r * .4, x + r * .5, y + r * .3), fill=(126, 84, 80), width=max(1, r // 7)); d.point((x + r // 3, y), fill=NERO)
SAS = [(48, 148, 9), (148, 132, 12), (140, 196, 8), (52, 206, 12), (152, 246, 11), (46, 254, 8)]
def s8(im, d, t, T, F):
    b = F[1][0]; c = F[0][1] + .1; sc = 90 * min(t, c) / c; fondo(im, ARGL, 100 + sc); off = 90 - sc
    for i, (x, y, r) in enumerate(SAS):
        y2 = y + off; d.arc((x - r - 4, y2 - r - 2, x + r + 4, y2 + r + 5), 20, 160, fill=(70, 84, 110)); sasso(d, x, y2, r, i)
    colpi = [c, c + .32, c + .64]; h = t - c; sy = 208 - (10 * max(0, math.sin(min(1, h / .32) * 3.14)) if 0 < h < .32 else 7 * max(0, math.sin((h - .32) / .32 * 3.14)) if .32 < h < .64 else 0); big = 226 + off; scavo(d, 92, 208); sasso(d, 92, big, 20, 7); sonda(im, 92 + (int(t * 24) % 2 if t < c else 0), sy, t if t < c else c, 1.2, t > c); d = ImageDraw.Draw(im)
    for q in colpi: scintille(d, 92, 208, t - q, 12, GIALLO, 200)
    if any(0 < t - q < .22 for q in colpi): cartello(d, 130, 176, 'CLANG!', BIANCO, ROSSO)
    if t < c: schizzi(d, 92, sy - 2, t, ((136, 152, 172), (86, 100, 126)), 12, 24)
    carota(im, 46 + 4 * min(1, t / c))
    if t > b + .9:
        for i, (x, y, r) in enumerate(SAS + [(92, 226, 20)]):
            if t > b + .9 + i * .14: text(d, '?', x + 1, (y + off - r - 12 if i != 1 else y + off + r + 4) - round(abs(math.sin(t * 6 + i)) * 4) if i < 6 else y + 24, GIALLO, 8 if i < 6 else 16, 'c', NERO)
[ev('s8', i * .5, 'trapano', 6) for i in range(3)]; _c = fr('s8')[0][0][1] + .1; [ev('s8', _c + i * .32, 'clang') for i in range(3)]; [ev('s8', fr('s8')[0][1][0] + .9 + i * .14, 'blip2', i) for i in range(7)]
# ------------------------------------------------------------------ 9: il ghiaccio galleggia, si scioglie, molla i sassi
ICE, ICL, ICD = (196, 232, 246), BIANCO, (128, 184, 220)
def ghiaccio(d, x, y, w, k):
    """blocco che galleggia: y = pelo dell'acqua, k = quanto ne resta (1-0)"""
    w = w * (.45 + .55 * k); h = w * .42; s = w * .8
    d.polygon([(x - w * .5, y), (x - w * .36, y - h * .7), (x - w * .05, y - h), (x + w * .2, y - h * .62), (x + w * .5, y)], fill=ICE, outline=(70, 120, 170)); d.polygon([(x - w * .36, y - h * .7), (x - w * .05, y - h), (x - w * .1, y - 2), (x - w * .3, y - 2)], fill=ICL)
    d.polygon([(x - w * .5, y), (x + w * .5, y), (x + w * .34, y + s * .6), (x + w * .02, y + s), (x - w * .36, y + s * .55)], fill=(112, 176, 220), outline=(70, 130, 190)); d.line((x - w * .3, y + s * .2, x - w * .1, y + s * .5), fill=(170, 214, 240)); d.line((x + w * .1, y + s * .25, x + w * .2, y + s * .4), fill=(170, 214, 240))
    return s
BLO = [(44, 44, 0), (104, 58, 1.1), (154, 36, .5)]
def s9(im, d, t, T, F):
    AQ, FO = 150, 246; im.paste(sfuma(W, AQ, [(120, 176, 220), (170, 212, 236), (222, 238, 244)]), (0, 0))
    monte(d, [(-10, 120), (16, 90), (38, 108), (60, 150)], (124, 134, 158), (206, 214, 226), AQ); monte(d, [(118, 150), (146, 100), (166, 84), (190, 104)], (124, 134, 158), (206, 214, 226), AQ)
    d.polygon([(40, AQ), (48, 118), (66, 104), (98, 100), (122, 110), (136, AQ)], fill=ICE, outline=ICD); [d.line((x, 106 + abs(x - 88) // 5, x - 3, AQ), fill=ICD) for x in range(54, 134, 9)]; d.line((66, 104, 98, 100), fill=BIANCO); d.line((66, 105, 98, 101), fill=BIANCO)
    im.paste(sfuma(W, FO - AQ + 4, [(70, 150, 200), (46, 108, 172), (34, 74, 138), (28, 52, 106)]), (0, AQ)); im.paste(ARGL.crop((0, 0, W, H - FO)), (0, FO)); d.line((0, FO, W, FO), fill=(170, 184, 200)); k = 1 - .85 * ease((t - F[1][0] - .6) / 3.2); giu0 = F[1][0] + 1.0
    for x, r in ((20, 6), (78, 8), (132, 6), (166, 7)): sasso(d, x, FO + 24 + x % 3 * 5, r, x)
    for i, (x, w, f) in enumerate(BLO):
        x2 = x + 3 * math.sin(t * .9 + f); y = AQ + round(2 * math.sin(t * 2 + f)); s = ghiaccio(d, x2, y, w, k)
        for j in range(3):
            q = giu0 + i * .28 + j * .75; r = 4 + (i + j) % 3 * 2; xx = x2 + (j - 1) * w * .22; u = t - q
            if u < 0: sasso(d, xx, y + s * (.35 + .12 * j) * .8, r, i * 3 + j)
            else:
                yy = min(FO - r * .3, y + s * .5 + 86 * u); sasso(d, x + (j - 1) * w * .3 + (2 * math.sin(u * 7) if yy < FO - r else 0), yy, r, i * 3 + j)
                if yy < FO - r:
                    for m in range(3): d.point((xx + m * 2 - 2, yy - 8 - m * 4), fill=CIANO)
                else: v = u - (FO - y - s * .5) / 86; (0 < v < .5) and [d.rectangle((xx + a * 20 * v * 2, FO - 4 - 8 * v, xx + a * 20 * v * 2 + 2, FO - 2 - 8 * v), fill=(170, 184, 200)) for a in (-1, -.5, .5, 1)]
        if k < .95:
            for j in range(4): v = (t * 1.6 + j * .25 + f) % 1; d.rectangle((x2 - w * .3 + j * w * .2, y - 14 + v * 12, x2 - w * .3 + j * w * .2, y - 12 + v * 12), fill=BLU2)
    for x in range(W):
        if (x + int(t * 6)) % 11 < 7: d.point((x, AQ), fill=BIANCO)
    if t > .25: cartello(d, 40, 234 - 0, 'LAGO', CIANO, NERO) if t < F[1][0] else None
ev('s9', .05, 'vento'); ev('s9', .1, 'premio'); [ev('s9', fr('s9')[0][1][0] + 1.0 + i * .28 + j * .75, 'plof', i + j) for i in range(3) for j in range(3)]; [ev('s9', fr('s9')[0][1][0] + 2.0 + j * .75, 'toc', j) for j in range(3)]
# ------------------------------------------------------------------ 10: la roccia, e due Duomi uno sopra l'altro (in scala)
def s10(im, d, t, T, F):
    b = F[1][0] - .15; c = 2.35
    if t < b:
        u = min(1, t / c); m = 60 + 120 * u ** 1.4; sc = 560 * u ** 1.4; im.paste(SABG.crop((0, int(sc) % 300, W, int(sc) % 300 + H)), (0, 0)); sy = 214; ry = sy + (560 - sc)
        if t < c:
            for i in range(12): x = 30 + i * 13; y = (i * 53 - t * 620) % 320; d.line((x, y, x, y + 16), fill=(228, 204, 160))
        if ry < H: im.paste(ROC.crop((0, 0, W, H - int(ry))), (0, int(ry))); d.line((0, ry, W, ry), fill=BIANCO)
        h = t - c; y = sy - (9 * math.sin(h / .3 * 3.14) if 0 < h < .3 else 0); scavo(d, 92, sy); sonda(im, 92 + (int(t * 24) % 2 if t < c else 0), y, t if t < c else c, 2.2, t > c); d = ImageDraw.Draw(im); scintille(d, 92, sy, h, 16, GIALLO, 330)
        if h > 0: cartello(d, 100, 236, 'ROCCIA!', GIALLO, NERO, 16)
        carota(im, m); return
    S, K = 98, 160 / 180; u = t - b; cielo(im, CG, S); nuvole(d, t, ((100, 70), (20, 8)))
    for a, z, tx in STR: ya, yz = S + int(a * K), (S + int(z * K) if z < 180 else H); im.paste(tx.crop((0, 50, W, 50 + yz - ya)), (0, ya)); d.line((0, ya, W, ya), fill=NERO)
    for i, x in enumerate((20, 52, 128, 150)): q = CASE[i]; q = q.resize((11, 15), 0); paste(im, q, x, S - 14)
    d.rectangle((68, S + 1, 122, S + 160), fill=(34, 26, 36)); d.rectangle((67, S, 68, S + 160), fill=NERO); d.rectangle((122, S, 123, S + 160), fill=NERO); R_ = S + 160
    y1 = R_ - 66 - 190 * (1 - min(1, u / .45) ** 2); y2 = R_ - 133 - 260 * (1 - min(1, max(0, (u - .7) / .45)) ** 2)
    for y in (y1, y2):
        q = DUO.crop((0, max(0, int(S + 1 - y)), 48, 67)) if S - 65 < y < S + 1 else DUO
        if q.height > 0 and y > S - 66: paste(im, q, 71, max(S + 1, int(y)))
    d = ImageDraw.Draw(im); polvere(d, 95, R_, u - .45, 12, (216, 188, 142), 40); polvere(d, 95, R_ - 67, u - 1.15, 12, BIANCO, 40); d.line((136, S, 136, R_), fill=GIALLO); [d.line((133, y, 139, y), fill=GIALLO) for y in (S, R_)]; cartello(d, 156, S + 74, '180', GIALLO, NERO); cartello(d, 156, S + 86, 'm', GIALLO, NERO)
    for k_, y in ((1, R_ - 34), (2, R_ - 101)):
        if u > (.45 if k_ == 1 else 1.15): cartello(d, 36, y - 4, '75 m', BIANCO, NERO); d.line((60, y - 32, 60, y + 32), fill=BIANCO); d.line((57, y - 32, 63, y - 32), fill=BIANCO); d.line((57, y + 32, 63, y + 32), fill=BIANCO)
    text(d, 'ROCCIA', 30, R_ + 4, BIANCO, 8, 'c', NERO); text(d, 'IN SCALA', 142, R_ + 4, CIANO, 8, 'c', NERO)
[ev('s10', i * .4, 'trapano', 2 + i * 2) for i in range(6)]; ev('s10', 2.35, 'clang'); ev('s10', 2.35, 'boom'); _b = fr('s10')[0][1][0] - .15; ev('s10', _b + .1, 'caduta'); ev('s10', _b + .45, 'masso'); ev('s10', _b + .8, 'caduta'); ev('s10', _b + 1.15, 'masso'); ev('s10', _b + 1.5, 'premio')
# ------------------------------------------------------------------ 11: il cuscino
def cuscino(im, d, y, h, t, c=(150, 120, 104)):
    """y = bordo alto al centro"""
    x0, x1 = 12, 168; lu, sc = (190, 158, 132), (104, 80, 76)
    for x in range(x0, x1 + 1):
        u = abs(x - 90) / 78; a = y + 7 * (1 - u ** 2) * (1 if h < 44 else .6) + (0 if u < .9 else -(u - .9) * 60); b = y + h - (0 if u < .9 else (u - .9) * 60) + 2; d.line((x, a, x, b), fill=c); d.line((x, a, x, a + 3), fill=lu); d.line((x, b - 8, x, b), fill=sc); d.point((x, a), fill=NERO); d.point((x, b), fill=NERO)
    for i in range(6): q = y + 12 + i * (h - 20) / 6; [d.line((x, q + (x // 20 % 2) * 2, x + 8, q + (x // 20 % 2) * 2), fill=((116, 88, 78), (206, 170, 110), (62, 54, 48), (110, 126, 150), (196, 164, 118), (176, 146, 116))[i]) for x in range(24 + i * 5 % 9, 150, 20)]
    for s in (-1, 1):
        for yy in (y - 6, y + h - 3): x = 90 + s * 80; d.ellipse((x - 4, yy - 3, x + 4, yy + 5), fill=GIALLO, outline=NERO); [d.line((x + k, yy + 4, x + k * 2, yy + 11), fill=GIALLO) for k in (-2, 0, 2)]
def s11(im, d, t, T, F):
    im.paste(sfuma(W, H, [(72, 64, 130), (120, 92, 160), (190, 128, 168), (246, 180, 160)]), (0, 0)); b = F[1][0]; stelline(d, t, 24, 90); d.rectangle((0, 262, W, H), fill=(70, 52, 92)); d.line((0, 262, W, 262), fill=(150, 116, 160))
    caduta = -120 * (1 - min(1, t / .5) ** 2); rim = 7 * math.sin((t - .5) * 13) * math.exp(-(t - .5) * 4) if t > .5 else 0; giu = 13 * ease((t - b) / 2.4); y = 196 + rim + giu; cuscino(im, d, int(y), int(262 - y - 2), t); by = int(y + 5 + min(0, caduta))
    for i, x in enumerate((28, 50, 120, 138)): q = CASE[i]; paste(im, q, x, by - q.height + 1)
    paste(im, DUO, 70, by - 65 + 1); d = ImageDraw.Draw(im); polvere(d, 90, by, t - .5, 16, BIANCO, 130)
    if t > b:
        freccia(d, 10, 206 + int(t * 9) % 5, 'giu', GIALLO, 4); freccia(d, 170, 206 + int(t * 9) % 5, 'giu', GIALLO, 4); cartello(d, 90, 248, "POCHI MM L'ANNO", GIALLO, NERO)
        for i in range(3): v = (t * .8 + i * .33) % 1; d.line((4 + v * -4 + 8, 240 + i * 6, 12 - v * 10, 240 + i * 6), fill=BIANCO); d.line((168 + v * 10, 240 + i * 6, 172 + v * 10, 240 + i * 6), fill=BIANCO)
ev('s11', .1, 'caduta'); ev('s11', .5, 'splat'); ev('s11', .7, 'gorgo2'); ev('s11', fr('s11')[0][1][0], 'vento'); ev('s11', fr('s11')[0][1][0] + .2, 'gorgo')
# ------------------------------------------------------------------ 12: la cannuccia
def s12(im, d, t, T, F):
    p, z = F[1][0], F[2][0]; fine = t > z; v = min(t, z); giu = 26 * (v / z) ** 1.1 + (-2 * ease((t - z) / .5) if fine else 0); g = int(157 + giu); tr = (int(t * 20) % 2) if t < z else 0; im.paste((232, 200, 150), (0, 0, W, H)); im.paste(sfuma(W, 190, [(226, 160, 110), (240, 190, 130), (250, 222, 170)]), (0, 0)); d.ellipse((12, 98, 34, 120), fill=(255, 240, 190))
    for i, x in enumerate((6, 34, 150)): q = CASE[(1, 0, 3)[i]]; paste(im, q, x, g - q.height + 1 + tr)
    paste(im, DUO, 58, g - 66 + tr); d = ImageDraw.Draw(im)
    L = H - g; im.paste(RIP.crop((0, 0, W, 18)), (0, g)); im.paste(MUD.crop((0, 0, W, 90)), (0, g + 14)); im.paste(ARGL.crop((0, 0, W, 60)), (0, 214 + int(giu * .6))); im.paste(SABG.crop((0, 0, W, H - 226)), (0, 232 + int(giu * .35))); d.rectangle((0, g, W, g + 3), fill=(206, 200, 190)); d.line((0, g, W, g), fill=BIANCO)
    wy = 238 + int(giu * .8)
    for y in range(wy, 282):
        for x in range((y % 2) * 2, W, 4): d.point((x + int(t * 8) % 4, y), fill=AZZ); d.point((x + 1 + int(t * 8) % 4, y), fill=BLU2)
    # cannuccia gigante e bicchiere
    X = 130; top = g - 30
    if not fine or t < z + .5:
        su = 0 if not fine else -60 * ease((t - z) / .5)
        for yy in range(int(top + su), int(266 + su)): k = (yy // 8) % 2; d.line((X - 4, yy, X + 4, yy), fill=(ROSSO, BIANCO)[k]); d.point((X - 5, yy), fill=NERO); d.point((X + 5, yy), fill=NERO)
        d.rectangle((X - 2, top + su, X + 2, 264 + su), fill=(214, 240, 250))
        if t < z:
            vel = 1.6 if t < p else 2.6
            for i in range(9): q = (t * vel + i / 9) % 1; yy = 262 - q * (262 - top); d.rectangle((X - 2, yy, X + 2, yy + 7), fill=BLU2); d.line((X - 2, yy, X + 2, yy), fill=CIANO)
    if t < z: 
        d.rectangle((X - 14, top - 15, X + 14, top + 1), fill=(86, 108, 134), outline=NERO); d.rectangle((X - 9, top - 21, X + 9, top - 15), fill=GRIGIO, outline=NERO); d.line((X + 14, top - 8, X + 24, top - 8), fill=GRIGIO, width=4); [d.rectangle((X + 24 + i * 3, top - 9 + ((t * 3 + i * .3) % 1) * 30, X + 26 + i * 3, top - 5 + ((t * 3 + i * .3) % 1) * 30), fill=AZZ) for i in range(4)]; text(d, 'POMPA'[:1], X + 1, top - 11, GIALLO, 8, 'c'); polvere(d, X, top - 20, (t * 1.4) % .7, 6, GRIGIO, 14)
    else: d.rectangle((X - 7, g - 4, X + 7, g + 5), fill=LEG['m'], outline=NERO); d.line((X - 6, g - 3, X + 6, g - 3), fill=LEG['l'])
    d.line((170, 157, 170, g), fill=ROSSO, width=2); d.line((160, 157, 179, 157), fill=ROSSO)
    for x in range(0, W, 8): d.line((x, 157, x + 3, 157), fill=ROSSO)
    if t < p: cartello(d, 60, 250, 'x10', BIANCO, ROSSO if int(t * 6) % 2 else (120, 30, 50), 16)
    elif t < z: cartello(d, 60, 254, 'SLURP!', CIANO, NERO)
    else: cartello(d, 60, 250, 'STOP', VERDE, NERO, 16, VERDE)
ev('s12', .1, 'urlo'); [ev('s12', .3 + i * .45, 'scossa') for i in range(3)]; _f = fr('s12')[0]; [ev('s12', _f[1][0] + i * .72, 'succhia') for i in range(2)]; ev('s12', _f[2][0], 'pop'); ev('s12', _f[2][0] + .1, 'spento'); ev('s12', _f[2][0] + .55, 'premio')
# ------------------------------------------------------------------ 13: scegli tu, e si ricomincia
def _tile(k):
    v = Image.new('RGB', (78, 76)); d = ImageDraw.Draw(v); v.paste(sfuma(78, 50, ([(70, 150, 230), (206, 238, 246)], [(92, 42, 104), (248, 156, 96)], [(28, 32, 84), (110, 90, 170)], [(60, 170, 190), (220, 244, 210)])[k]), (0, 0)); g = 48
    if k == 0: [paste(v, CASE[i], x, g - CASE[i].height + 1) for i, x in enumerate((-4, 18, 40, 58))]
    if k == 1: d.polygon([(6, g), (38, 10), (70, g)], fill=(112, 82, 100)); d.polygon([(30, 20), (38, 10), (46, 20), (42, 24), (37, 20), (33, 24)], fill=(240, 110, 70)); paste(v, CASE[2], 2, g - CASE[2].height + 1); paste(v, CASE[3], 54, g - CASE[3].height + 1)
    if k == 2:
        for i, h in enumerate((26, 38, 30, 42, 24, 34)): d.rectangle((2 + i * 13, g - h, 12 + i * 13, g), fill=(52, 50, 92), outline=NERO); [d.point((4 + i * 13 + a * 3, g - h + 4 + c * 5), fill=GIALLO) for a in range(3) for c in range(h // 5 - 1) if (a + c * 2 + i) % 3]
    if k == 3: acqua(d, 0, 30, g - 4, g + 6, 1); d.rectangle((44, 8, 54, g), fill=BIANCO, outline=NERO); d.rectangle((44, 18, 54, 24), fill=ROSSO); d.rectangle((44, 32, 54, 38), fill=ROSSO); d.rectangle((46, 3, 52, 8), fill=GIALLO, outline=NERO); paste(v, CASE[4], 57, g - CASE[4].height + 1)
    tx = (MUD, ROC, RIP, SABG)[k]; x0 = 30 if k == 3 else 0; v.paste(tx.crop((0, 30, 78 - x0, 60)), (x0, g)); d.line((x0, g, 78, g), fill=BIANCO); x0 and v.paste(SABG.crop((0, 0, 30, 22)), (0, g + 6)); text(d, '?', 39, 56, GIALLO, 16, 'c', NERO); return v
TIL = [_tile(k) for k in range(4)]
def s13(im, d, t, T, F):
    b = F[1][0]; via = F[1][1] - .15
    if t > via:       # si riaggancia alla prima scena
        u = t - via; g = 190; citta(im, d, t - T, g); suolo(im, d, g); acqua(d, 0, 39, g + 3, g + 14, t - T); x = t - T; d.polygon([(6 + x * 2, g + 2), (26 + x * 2, g + 2), (23 + x * 2, g + 6), (9 + x * 2, g + 6)], fill=BIANCO); torre(d, 74, g, t); sonda(im, 74, 164 + 32 * ease(u / (T - via)), t, 1.6, 0, g - 73); tizio(im, 112, g + 1, 2, 0); tizio(im, 166, g + 1, 3, 0); return
    im.paste((26, 24, 52), (0, 0, W, H)); [d.line((0, y, W, y), fill=(34, 32, 68)) for y in range(int(t * 12) % 8, H, 8)]; sel = int(t / .34) % 4 if t < b else int((t - b) / .5) % 4
    for k in range(4):
        x, y = 9 + k % 2 * 84, 98 + k // 2 * 82; im.paste(TIL[k] if k == sel else scuro(TIL[k], .82), (x, y)); c = GIALLO if k == sel else GRIG2; d.rectangle((x - 1, y - 1, x + 78, y + 76), outline=c); d.rectangle((x - 2, y - 2, x + 79, y + 77), outline=c if k == sel else NERO)
        if k == sel: m = Image.new('RGB', (W, H)); sonda(im, x + 39, y + 46 + int(t * 14) % 3, t, 1.6, 0, y + 1)
[ev('s13', i * .34, 'blip2', i) for i in range(6)]; [ev('s13', fr('s13')[0][1][0] + i * .5, 'sale', i * 3) for i in range(5)]; ev('s13', fr('s13')[0][1][1] - .1, 'zip')
