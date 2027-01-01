from comune import *
from comune import _mappa
# ---------------------------------------------------------------- E: la mappa vuota
def e1(im, d, t, T, F):
    b = F[1][0]; carta(im, t, (1 if t < b + .5 else 0, 1, 1), (0, 1, 1)); alto(im, OSPp[0] - 22, OSPp[1] + 14, 0, '7'); d = ImageDraw.Draw(im); t > b + 1 and simbolo(d, OSPp[0] - 22, OSPp[1] - 12 - round(abs(math.sin(t * 4)) * 3), 'febbre'); ora_(d, 'ORE 21:00')
ev('e1', .1, 'moneta', 3); ev('e1', fr('e1')[0][1][0] + .5, 'ossigeno', 3)
_C4, _C9 = (132, 66), (300, 86)
def e2(im, d, t, T, F):
    b = F[1][0]; carta(im, t, (0, t < .9, t < b + .9), (0, t < .3, t < b + .2)); alto(im, OSPp[0] - 22, OSPp[1] + 14, 0, '7'); d = ImageDraw.Draw(im); icona(d, *_C4, 'C'); icona(d, 296, 92, 'C')
    if t > .3: alto(im, *via([(172, 92), (150, 89), (136, 76)], (t - .3) / 1.1), t, '4'); simbolo(ImageDraw.Draw(im), 112, 64, 'schiena')
    if t > b + .2: alto(im, *via([(262, 130), (290, 122), (296, 102)], (t - b - .2) / 1.0), t, '9'); simbolo(ImageDraw.Draw(im), 300, 66, 'foglio')
ev('e2', .2, 'squillo'); ev('e2', .9, 'ossigeno', 6); ev('e2', fr('e2')[0][1][0], 'squillo'); ev('e2', fr('e2')[0][1][0] + .9, 'ossigeno', 9)
def _vuota(im, t): carta(im, t, (0, 0, 0), (0, 0, 0)); alto(im, OSPp[0] - 22, OSPp[1] + 14, 0, '7'); d = ImageDraw.Draw(im); icona(d, *_C4, 'C'); icona(d, 296, 92, 'C'); alto(im, 136, 76, 0, '4'); alto(im, 296, 102, 0, '9')
def e3(im, d, t, T, F):
    _vuota(im, t); d = ImageDraw.Draw(im)
    for k, (x, y, _) in enumerate(BASI): t > .2 + k * .35 and cartello(d, x, y - 24, 'VUOTO', BIANCO, ROS)
[ev('e3', .2 + k * .35, 'errore') for k in range(3)]; ev('e3', 2.9, 'spento')
def auto(d, x, y, c, f=1):
    X = lambda v: x + v * f; d.polygon([(X(0), y), (X(0), y - 14), (X(14), y - 17), (X(26), y - 31), (X(56), y - 31), (X(68), y - 17), (X(80), y - 12), (X(80), y)], fill=c, outline=NERO); d.polygon([(X(27), y - 27), (X(39), y - 27), (X(39), y - 17), (X(20), y - 17)], fill=CIANO); d.polygon([(X(43), y - 27), (X(54), y - 27), (X(63), y - 17), (X(43), y - 17)], fill=CIANO)
    for w in (17, 65): d.ellipse((X(w) - 9, y - 8, X(w) + 9, y + 9), fill=NERO); d.ellipse((X(w) - 4, y - 3, X(w) + 4, y + 4), fill=GRIGIO)
def e4(im, d, t, T, F):
    b = F[1][0]
    if t < b: _vuota(im, t); d = ImageDraw.Draw(im); [(d.ellipse((x - (t * 30 + k * 8) % 24, y - (t * 30 + k * 8) % 24, x + (t * 30 + k * 8) % 24, y + (t * 30 + k * 8) % 24), outline=GIALLO)) for k, (x, y) in enumerate(((40, 84), (190, 70), (238, 158)))]; return
    u = t - b; im.paste(CN(128), (0, 0)); stelline(d, t, 40, 90); d.ellipse((268, 52, 292, 76), fill=(250, 240, 200)); [d.polygon([(x - 14, 128), (x + 14, 128), (x, 88 - x % 9)], fill=(24, 50, 56)) for x in range(6, 330, 24)]; d.rectangle((0, 128, W, H), fill=(58, 58, 76)); [d.rectangle((i * 44, 160, i * 44 + 20, 163), fill=BIANCO) for i in range(8)]; g = ease(u / .3); auto(d, -50 + 128 * g, 150, (70, 130, 210)); auto(d, 370 - 128 * g, 150, (226, 160, 60), -1)
    if u > .28: [d.line((160, 130, 160 + math.cos(i * .785) * (16 + int(t * 9) % 2 * 7), 130 + math.sin(i * .785) * (16 + int(t * 9) % 2 * 7)), fill=GIALLO, width=3) for i in range(8)]; [d.ellipse((136 + i * 12 - 5, 104 - (t * 16 + i * 9) % 34 - 5, 136 + i * 12 + 5, 104 - (t * 16 + i * 9) % 34 + 5), fill=GRIGIO) for i in range(5)]
ev('e4', .1, 'vento'); ev('e4', fr('e4')[0][1][0] + .28, 'crash')
def e5(im, d, t, T, F):
    stanza(d, (246, 214, 190), (240, 200, 176), (160, 112, 86)); [d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(250, 240, 200)) for x in range(14, W, 36) for y in (56, 84)]; w = round(math.sin(t * 26)) if t > .3 else 0; letto(im, 106 + w, 160, t, 2, h=(120, 74, 44)); d = ImageDraw.Draw(im); [d.line((112 + i * 14, 84 - i % 2 * 5, 118 + i * 14, 90 - i % 2 * 5), fill=ROS, width=2) for i in range(5) if int(t * 8 + i) % 2]; pers(im, 62, 162, (90, 140, 110), (60, 60, 90), (40, 30, 40), k=4); pers(im, 268, 162, (190, 90, 120), (70, 70, 110), (90, 50, 40), 2 if int(t * 5) % 2 else 0, True, 4); d = ImageDraw.Draw(im); d.polygon([(284, 120), (304, 120), (294, 160)], fill=LEG['m']) if False else None
ev('e5', .1, 'boom'); ev('e5', .5, 'squillo'); ev('e5', 1.3, 'squillo')
def bar_(im, d, t):
    stanza(d, (120, 80, 90), (110, 72, 82), (76, 54, 60), 148); d.rectangle((180, 64, 312, 68), fill=LEG['m']); d.rectangle((180, 88, 312, 92), fill=LEG['m']); [d.rectangle((186 + i * 12, y - 14 + i % 3 * 2, 192 + i * 12, y), fill=((70, 150, 110), (190, 90, 60), (220, 190, 110), (90, 120, 190))[(i + y) % 4], outline=NERO) for y in (64, 88) for i in range(10)]; d.rectangle((176, 116, W, 150), fill=LEG['d'], outline=NERO); d.rectangle((172, 110, W, 117), fill=LEG['l'], outline=NERO); cartello(d, 60, 66, 'BAR', GIALLO, NERO, 16, GIALLO)
UOMO = dict(c=(90, 120, 180), j=(60, 60, 80), h=(150, 150, 160))
def a_terra(im, x, y, k=4): v = spr(mondo._g, dict(P, c=UOMO['c'], j=UOMO['j'], h=UOMO['h'])); v = v.resize((7 * k, 11 * k), 0).transpose(Image.ROTATE_90); paste(im, v, x - v.width // 2, y - v.height)
def e6(im, d, t, T, F):
    c = F[0][0] + 1.1; z = F[0][1]
    if t < 2.6:
        bar_(im, d, t); pers(im, 250, 112, (190, 90, 120), (70, 70, 110), (90, 50, 40), 2 if t > c else 0, True, 3); u = min(1, max(0, (t - c) / .35))
        if u < 1: v = spr(mondo._g, dict(P, c=UOMO['c'], j=UOMO['j'], h=UOMO['h'])); v = v.resize((28, 44), 0).rotate(90 * u, expand=True); paste(im, v, 116 - v.width // 2, 164 - v.height)
        else: a_terra(im, 108, 164)
    else:
        d.rectangle((0, 0, W, H), fill=(14, 20, 38)); [d.line((0, y, W, y), fill=(24, 38, 60)) for y in range(4, H, 12)]; [d.line((x, 0, x, H), fill=(24, 38, 60)) for x in range(4, W, 12)]; f = t > z - .6; cuore(im, 62, 108, 7 if f or int(t * 4) % 2 else 6, not f); d = ImageDraw.Draw(im); lim = 130 if f else 999; L = [(x, 108 - ((34 if x % 52 in (24, 25, 26) else -16 if x % 52 in (28, 29, 30) else 0) if x < lim else 0)) for x in range(112, W)]; d.line(L, fill=ROS if f else VERDE, width=3)
ev('e6', 1.25, 'masso'); ev('e6', 2.6, 'bip'); ev('e6', 3.2, 'bip'); ev('e6', fr('e6')[0][0][1] - .6, 'piatto')
Z_ = lambda p: (160 + (p[0] - 160) * .46, 112 + (p[1] - 112) * .46); LON = [(24, 66), (298, 62), (292, 160)]; CASI = [(104, 98), (172, 92), (196, 134)]; FAR = [[(24, 66), (60, 90), Z_((70, 108)), CASI[0]], [(298, 62), (236, 74), Z_((262, 130)), CASI[1]], [(292, 160), (240, 150), CASI[2]]]
MAP2 = _mappa([[Z_(p) for p in q] for q in STRA[:6]] + FAR + [[(24, 66), (16, 190)], [(292, 160), (150, 170), (40, 150)]], [Z_(b[:2]) for b in BASI] + [Z_(RSAp), Z_(OSPp)] + LON, .6, 5)
def lontana(im, t, u):
    bb = [(*Z_(b[:2]), b[2] * .46) for b in BASI] + [(*p, 19) for p in LON]; carta(im, t, (0, 0, 0, 1, 1, 1), (0,) * 6, (1,) * 6, MAP2, bb); d = ImageDraw.Draw(im); icona(d, *Z_(OSPp), 'H')
    for k, (x, y) in enumerate(CASI):
        for i in range(60):
            if 0 < i / 60 < u * .9 and i % 2: p = via(FAR[k], i / 60); d.rectangle((p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1), fill=ROS)
        r = (t * 24 + k * 6) % 16; d.ellipse((x - r, y - r, x + r, y + r), outline=GIALLO); d.polygon([(x - 8, y + 4), (x + 8, y + 4), (x, y - 10)], fill=GIALLO, outline=NERO); text(d, '!', x + 1, y - 5, NERO, 8, 'c')
    for k in range(3): alto(im, *via(FAR[k], u * .9), t + k * .3, 'ABC'[k])
def e7(im, d, t, T, F): lontana(im, t, max(0, (t - .6) / (T - .4)) * .8)
ev('e7', .3, 'nino'); ev('e7', 2.0, 'nino'); ev('e7', fr('e7')[0][1][0], 'spento')
def e8(im, d, t, T, F):
    b = F[1][0]; piatto(d, (60, 24, 44), (68, 28, 50), t); cuore(im, 62, 104, 7 if int(t * 2) % 2 else 6, False); d = ImageDraw.Draw(im); n = min(5, max(0, int((t - .8) / .9)))
    for i in range(10): x = 124 + i * 18; on = i < 10 - n; d.rectangle((x, 76, x + 14, 126), fill=(VERDE if i > 5 else GIALLO if i > 2 else ROS) if on else (70, 40, 58), outline=NERO)
    cartello(d, 212, 140, f'{n} MIN', GIALLO, NERO, 16)
[ev('e8', .8 + i * .9, 'ossigeno', i * 4) for i in range(1, 6)]
def e9(im, d, t, T, F):
    b = F[1][0]; bar_(im, d, t); g = abs(math.sin(t * 5.7)) if t > b + .8 else 0; a_terra(im, 132, 166, 5); q = spr(["..hhh..", ".hhhhh.", "..ppk..", "..ppp..", ".ccccc.", "ccccccc", ".ccpcc.", "..ppp..", "..ppp..", ".jj.jj."], dict(P, c=(190, 90, 120), j=(70, 70, 110), h=(90, 50, 40))); q = q.resize((28, 40), 0); paste(im, q, 110, 110 + round(5 * g)); d = ImageDraw.Draw(im); g > .8 and cartello(d, 118, 96, 'UNO DUE', VERDE, NERO)
    telefono(d, 44, 128, '112', (44, 120, 90)); t > F[1][0] - .3 and (squilli(d, 44, 128, t, VERDE, 2)); t > b and cartello(d, 244, 128, 'VIVAVOCE', BIANCO, NERO)
_b = fr('e9')[0][1][0]; [ev('e9', .6 + i * .2, 'tasto', p) for i, p in enumerate((0, 0, 2))]; [ev('e9', _b + .83 + i * .551, 'toc', 1) for i in range(6)]
def e10(im, d, t, T, F):
    b = 1.5
    if t < b: citta(im, d, t, 'notte', 160); met(im, 40 + 130 * t, 168 + int(t * 14) % 2, amb(t, True, 'B'), k=1.4)
    else: u = t - b; raggi_ = 0; d.rectangle((0, 0, W, H), fill=(30, 74, 70)); raggi(d, 160, 104, (38, 90, 84), t); cuore(im, 160, 104, 9 if (t * 2.2) % 1 < .3 else 8); d = ImageDraw.Draw(im); L = [(x, 158 - (20 if (x - t * 90) % 60 < 4 else -9 if (x - t * 90) % 60 < 8 else 0)) for x in range(W)]; d.line(L, fill=VERDE, width=2)
ev('e10', .05, 'nino'); [ev('e10', 1.5 + i * .46, 'bip') for i in range(7)]; ev('e10', 1.7, 'premio')
# ---------------------------------------------------------------- F: le porte
def f1(im, d, t, T, F):
    piatto(d, (70, 80, 120), (78, 88, 130), t); z = F[0][1]; q = (1.9, 4.2); pers(im, 78, 158, k=6, **ALDO); met(im, 222, 158, amb(t, False, umore=1 if t < 4.6 else 2), k=1.3); d = ImageDraw.Draw(im); t < q[0] and text(d, '?', 152, 62 - abs(round(5 * math.sin(t * 5))), GIALLO, 16, 'c', NERO)
    for x, k in ((78, q[0] + .5), (222, q[1] + .6)): t > k and timbro(im, x, 72, 'NO', (30, 120, 70), 8)
ev('f1', .2, 'blip2'); ev('f1', 2.4, 'toc'); ev('f1', 4.8, 'toc')
PRT = (('MEDICO', (70, 130, 190)), ('NOTTE', (90, 80, 160)), ('CASA', (210, 130, 70)), ('PS', ROS))
def porte(im, d, t, ap): stanza(d, (196, 206, 222), (184, 196, 214), (104, 100, 120)); [(porta(d, 18 + i * 76, 150, 42, 74, c, ap[i]), cartello(d, 39 + i * 76, 62, s, BIANCO, NERO)) for i, (s, c) in enumerate(PRT)]
def f2(im, d, t, T, F):
    b = F[1][0]; porte(im, d, t, (0, 0, 0, 1))
    for i in range(16):
        v = t * 34 - i * 17; x = v if v < 262 else 262; n = i; x = min(v, 250 - i * 15 if v > 250 - i * 15 else v); x > -10 and pers(im, x, 168 + i % 2 * 5, VEST[i % 6][0], VEST[i % 6][1], VEST[i % 6][2], int(t * 6 + i) % 2 if x == v else 0, k=2, p=PEL4[i % 4])
    d = ImageDraw.Draw(im); t > 1.4 and [(d.line((26 + i * 76, 90, 52 + i * 76, 140), fill=NERO, width=3), d.line((52 + i * 76, 90, 26 + i * 76, 140), fill=NERO, width=3)) for i in range(3)]
[ev('f2', i * .24, 'passo', i) for i in range(28)]; ev('f2', 1.4, 'errore'); ev('f2', fr('f2')[0][1][0], 'boom')
def f3(im, d, t, T, F): u = ease((t - 1.2) / .9); porte(im, d, t, (u, u * .8, u * .9, 1)); d = ImageDraw.Draw(im); [scintille(d, 39 + i * 76, 112, t - 1.5 - i * .15, 12, GIALLO, 160) for i in range(3)]
ev('f3', 1.2, 'zip'); ev('f3', 1.6, 'premio')
def num(d, n, t): u = ease(t / .25); d.ellipse((8, 58, 36, 86), fill=GIALLO, outline=NERO, width=2); text(d, str(n), 23, 64, NERO, 16, 'c')
def f4(im, d, t, T, F):
    b, c = F[1][0], F[2][0]; piatto(d, (40, 110, 110), (46, 120, 120), t, 1)
    if t < c - .1: dottore(im, 92, 162, 0, 6); d = ImageDraw.Draw(im); telefono(d, 150, 118, 'CIAO|'); squilli(d, 150, 118, t, BIANCO, 2); n = conta(t, b + 1.5, 1.8, 18784); t > b + 1.5 and cartello(d, 246, 94, mille(n), GIALLO, NERO, 16, GIALLO)
    else:
        for i in range(10):
            x = 46 + i % 5 * 56; y = 62 + i // 5 * 54; on = i < min(7, (t - c) / .2); d.rectangle((x - 18, y + 12, x + 18, y + 46), fill=(250, 226, 170) if on else (60, 74, 96), outline=NERO); d.polygon([(x - 23, y + 12), (x + 23, y + 12), (x, y - 4)], fill=(200, 92, 66) if on else (50, 60, 82), outline=NERO); pers(im, x, y + 46, VEST[i % 6][0], VEST[i % 6][1], VEST[i % 6][2], 2 if on and int(t * 4 + i) % 3 == 0 else 0, k=2, p=PEL4[i % 4]) if on else icona(d, x, y + 30, 'H'); d = ImageDraw.Draw(im)
    num(d, 1, t)
ev('f4', .1, 'moneta', 0); ev('f4', .8, 'squillo'); [ev('f4', fr('f4')[0][1][0] + 1.5 + i * .1, 'click') for i in range(18)]; [ev('f4', fr('f4')[0][2][0] + i * .2, 'sale', i * 2) for i in range(7)]
def f5(im, d, t, T, F):
    b = F[1][0]; u = ease((t - .4) / 3.6); cielo(im, CG, 126); nuvole(d, t); palazzina(d, 232, 126, 72, 46); acqua(d, 0, W, 138, H, t); d.rectangle((0, 122, W, 130), fill=(190, 110, 86), outline=NERO)
    for i in range(5): x = 6 + i * 46; d.rectangle((x, 130, x + 10, 160), fill=(190, 110, 86), outline=NERO); d.arc((x + 10, 126, x + 46, 166), 180, 360, fill=(226, 200, 170), width=3)
    met(im, -44 + 222 * u, 126, amb(t, False, 'O', True, (210, 70, 90), 2), k=.9); d = ImageDraw.Draw(im); simbolo(d, -40 + 222 * u, 62, 'sangue'); d.polygon([(-4, 92), (222, 92), (212, 80), (6, 80)], fill=(170, 80, 64), outline=NERO); [d.line((x, 81, x - 2, 91), fill=(140, 62, 52)) for x in range(10, 216, 8)]; [d.rectangle((x, 92, x + 4, 122), fill=(226, 220, 206), outline=NERO) for x in range(4, 222, 24)]; t > b + 1.4 and cartello(d, 268, 62, 'ECCOCI', VERDE, NERO); text(d, 'PAVIA', 110, 168, BIANCO, 8, 'c', NERO); num(d, 2, t)
ev('f5', .1, 'moneta', 2); [ev('f5', .5 + i * .3, 'passo', i) for i in range(11)]; ev('f5', fr('f5')[0][1][0] + 1.4, 'premio')
def f6(im, d, t, T, F):
    b = F[1][0]; piatto(d, (74, 60, 120), (82, 68, 132), t)
    if t < b: d.rectangle((60, 60, 142, 162), fill=(250, 246, 236), outline=NERO); [d.line((70, 84 + i * 8, 132 - i * 11 % 24, 84 + i * 8), fill=GRIG2) for i in range(7)]; text(d, 'PIANO', 102, 68, (60, 90, 160), 8, 'c'); t > 2.6 and timbro(im, 104, 138, 'SÌ', (30, 120, 70), 10); d = ImageDraw.Draw(im); agenda_(d, 190, 62)
    else:
        u = (t - b); d.rectangle((0, 148, W, H), fill=(58, 58, 78)); [d.rectangle(((i * 40 - t * 50) % 360 - 30, 162, (i * 40 - t * 50) % 360 - 12, 164), fill=BIANCO) for i in range(9)]
        for i, s in enumerate(('9:00', '10:00', '11:00')): x = 262 - i * 100 + round(4 * math.sin(t * 2 + i)); met(im, x, 158, furgone(t + i), k=.95); d = ImageDraw.Draw(im); cartello(d, x, 92, s, VERDE, NERO)
    num(d, 3, t)
def agenda_(d, x, y):
    d.rectangle((x, y, x + 86, y + 96), fill=BIANCO, outline=NERO); d.rectangle((x, y, x + 86, y + 16), fill=VER, outline=NERO); text(d, 'VIAGGI', x + 44, y + 5, BIANCO, 8, 'c'); [(d.rectangle((x + 8, y + 24 + i * 17, x + 20, y + 36 + i * 17), fill=VER, outline=NERO), d.line((x + 28, y + 30 + i * 17, x + 74, y + 30 + i * 17), fill=GRIG2, width=2)) for i in range(4)]
ev('f6', .1, 'moneta', 4); ev('f6', .8, 'pagina'); ev('f6', 2.6, 'martello'); [ev('f6', fr('f6')[0][1][0] + i * .5, 'sale', i * 3) for i in range(3)]
def f7(im, d, t, T, F):
    b = F[1][0]; citta(im, d, t, 'notte', 0); n = min(7, int((t - .5) / .3) + 1) if t > .5 else 0
    for i in range(n): x = 52 + i * 38; mv = t > b + 1.6 and i % 2; dottore(im, x + (30 * ease((t - b - 1.6) / 1.6) if mv else 0), 162 + i % 2 * 8, int(t * 7) % 2 if mv and t < b + 3.2 else 0, 4, False, ((70, 50, 44), (30, 24, 34), (200, 150, 80))[i % 3]); d = ImageDraw.Draw(im); t > b and not i % 2 and (d.rounded_rectangle((x + 8, 128, x + 16, 142), 2, fill=NERO), d.rectangle((x + 10, 130, x + 14, 138), fill=VERDE)); mv and d.rectangle((x + 30 * ease((t - b - 1.6) / 1.6) + 12, 158, x + 30 * ease((t - b - 1.6) / 1.6) + 24, 168), fill=(90, 50, 40), outline=NERO)
    num(d, 4, t)
ev('f7', .1, 'moneta', 5); [ev('f7', .5 + i * .3, 'pianta', i) for i in range(7)]; ev('f7', fr('f7')[0][1][0], 'squillo')
def f8(im, d, t, T, F):
    a, z = F[0]; c = F[1][0]; piatto(d, (52, 90, 150), (60, 100, 162), t, 1)
    for k, (i, q) in enumerate((('febbre', a + 1.5), ('foglio', a + 2.6), ('?', a + 3.6))):
        if t > q: x = 62 + k * 98; d.rounded_rectangle((x - 30, 56 if t < c else 54, x + 30, 104), 6, fill=BIANCO, outline=NERO); icona2(d, x, 79, i, 2) if i != '?' else text(d, '?', x + 1, 72, ROS, 16, 'c')
    if t > c - .1: n = min(6, int((t - c + .1) / .3) + 1); grande(im, '116117'[:n], 160, 116, 4, GIALLO, 3, 'c')
_f = fr('f8')[0]; [ev('f8', _f[0][0] + q, 'pop', i) for i, q in enumerate((1.5, 2.6, 3.6))]; [ev('f8', _f[1][0] - .1 + i * .3, 'tasto', (0, 0, 3, 0, 0, 4)[i]) for i in range(6)]
def f9(im, d, t, T, F):
    a, b = F[0][0], F[1][0]; z = F[1][1]; c = z - 1.6; piatto(d, (176, 40, 58), (192, 52, 70), t, 1)
    for k, q in enumerate((a, a + 1.3, a + 2.5)):
        if t > q:
            x = 62 + k * 98; y = 56; d.rounded_rectangle((x - 34, y, x + 34, y + 54), 6, fill=(255, 236, 226), outline=NERO)
            if k == 0: pers(im, x, y + 52, k=4, **UOMO); cuore(im, x + 2, y + 32, 2 if int(t * 5) % 2 else 1)
            elif k == 1: s = 2 * math.sin(t * 14); [d.ellipse((x + g * 12 - 10 - s, y + 14, x + g * 12 + 10 + s, y + 48), fill=(236, 130, 140), outline=NERO) for g in (-1, 1)]; d.line((x, y + 4, x, y + 22), fill=(190, 90, 100), width=4)
            else: a_terra(im, x, y + 46, 4)
            d = ImageDraw.Draw(im)
    if t > c: s = 5 if t > c + .15 else 6; grande(im, '112', 160, 118, s, BIANCO, 3, 'c')
_f = fr('f9')[0]; [ev('f9', _f[0][0] + q, 'pop', i) for i, q in enumerate((0, 1.3, 2.5))]; ev('f9', _f[1][1] - 1.6, 'boom'); ev('f9', _f[1][1] - .5, 'premio')
def f10(im, d, t, T, F):
    import cap_a; b = F[1][0]; cap_a.base_(im, d, t); u = ease(t / 2.2); q = amb(t, False, umore=2).transpose(Image.FLIP_LEFT_RIGHT); met(im, 340 - 180 * u, 152 + round(14 * (1 - u)), amb(t, False, umore=2), True, 1.25); d = ImageDraw.Draw(im); ora_(d, 'ORE 7:00')
    if t > b: socc(im, 84, 166, int(t * 4) % 2 * 2); socc(im, 240, 166, 0, flip=True); d = ImageDraw.Draw(im); [(lambda v, x: d.ellipse((x - 2, 140 - v * 50 - 2, x + 2, 140 - v * 50 + 2), outline=BIANCO))((t * .6 + i * .0625) % 1, 110 + i * 37 % 100) for i in range(16)]
[ev('f10', i * .25, 'passo', i) for i in range(9)]; ev('f10', fr('f10')[0][1][0], 'gorgo2'); ev('f10', fr('f10')[0][1][0] + 1.6, 'premio')
def f11(im, d, t, T, F):
    b = F[1][0]
    if t < b: citta(im, d, t, 'giorno', 60); q = amb(t, False, umore=0); met(im, 160, 168, q, k=1.5); d = ImageDraw.Draw(im); d.rectangle((136, 66, 184, 84), fill=GIALLO, outline=NERO); text(d, 'TAXI', 161, 71, NERO, 8, 'c'); t > 1.1 and (d.line((128, 60, 192, 90), fill=ROS, width=3), d.line((192, 60, 128, 90), fill=ROS, width=3))
    else: u = ease((t - b) / .7); carta(im, t, (1, 1, 1), (1, 1, 1), (u, u, u))
ev('f11', 1.1, 'errore'); ev('f11', fr('f11')[0][1][0], 'boom'); ev('f11', fr('f11')[0][1][0] + .6, 'premio')
def f12(im, d, t, T, F):
    b = F[1][0]; u = max(0, t - b - 1.2); citta(im, d, t, 'alba', 50 if t > b else 0); met(im, 160 + 60 * u ** 1.5, 168 + (int(t * 12) % 2 if t > b else 0), amb(t, t > b, umore=2), k=1.4); d = ImageDraw.Draw(im)
    if t < b + .4:
        for i, (x, y, w) in enumerate(((30, 58, 74), (122, 52, 80), (216, 60, 72))): t > .3 + i * .5 and (d.rounded_rectangle((x, y, x + w, y + 24), 6, fill=BIANCO, outline=NERO), d.polygon([(x + 12, y + 24), (x + 22, y + 24), (x + 12, y + 32)], fill=BIANCO), [d.line((x + 8, y + 8 + k * 7, x + w - 10 - k * 14, y + 8 + k * 7), fill=GRIG2, width=2) for k in (0, 1)])
    elif u > .8: grande(im, 'PERCHÉ 8BIT', 160, 54, 3, GIALLO, 3, 'c')
[ev('f12', .3 + i * .5, 'pop', i) for i in range(3)]; ev('f12', fr('f12')[0][1][0] + 1.2, 'zip'); ev('f12', fr('f12')[0][1][0] + 2.0, 'premio')
