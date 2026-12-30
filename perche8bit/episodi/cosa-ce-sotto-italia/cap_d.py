from base import *
from cap_c import luce_
MAT, MAT2, MAT3 = (184, 98, 72), (146, 70, 58), (214, 130, 98); OSS = (250, 206, 110)
FRATE = ["...pppp...", "..nnnnnn..", "..nppkpn..", "...pppp...", "..wwwwww..", ".kwwwwwwk.", ".kwwwwwwk.", ".k.wwww.k.", ".p.wwww.p.", "...wwww...", "..wwwwww..", "..wwwwww..", "..wwwwww..", "...n..n..."]; FRATE2 = ["p..pppp..p", "k.nnnnnn.k", "k.nppkpn.k", "kk.pppp.kk", ".kwwwwwwk.", "..wwwwww.."] + FRATE[6:]
def frate(im, x, y, posa=0, fl=False): paste(im, spr(FRATE2 if posa else FRATE, P, fl), x, y - 14)
def colosseo(im, d, x, G):
    c, o = (214, 180, 130), (168, 130, 96)
    for i in range(96):
        h = 46 if i < 62 else 46 - (i - 62) // 2 - (i % 9 > 5) * 3; d.line((x + i, G - h, x + i, G), fill=c)
    for r_ in range(3):
        for i in range(11):
            xx = x + 3 + i * 8.6; y = G - 13 - r_ * 14
            if xx + 5 < x + 94 and (i < 7 or y > G - 46 + 20 + (xx - x - 62) / 2): d.rectangle((xx, y, xx + 4, y + 9), fill=(96, 66, 60)); d.point((xx, y), fill=c); d.point((xx + 4, y), fill=c)
        d.line((x, G - 1 - r_ * 14, x + 90 - r_ * 8, G - 1 - r_ * 14), fill=o)
def facciata(im, d, x, G):
    c = (238, 214, 170); d.rectangle((x, G - 34, x + 46, G), fill=c); d.polygon([(x - 2, G - 34), (x + 48, G - 34), (x + 23, G - 46)], fill=(250, 232, 196)); d.line((x - 2, G - 34, x + 48, G - 34), fill=(190, 150, 110)); d.rectangle((x + 17, G - 18, x + 29, G), fill=(96, 58, 44)); d.ellipse((x + 18, G - 31, x + 28, G - 21), fill=(70, 84, 150)); [d.rectangle((xx, G - 32, xx + 2, G), fill=(210, 176, 130)) for xx in (x + 3, x + 11, x + 33, x + 41)]
    d.rectangle((x + 50, G - 58, x + 64, G), fill=MAT); d.rectangle((x + 53, G - 54, x + 61, G - 46), fill=(70, 40, 50)); d.polygon([(x + 48, G - 58), (x + 66, G - 58), (x + 57, G - 68)], fill=(150, 58, 56)); d.line((x + 57, G - 74, x + 57, G - 68), fill=GIALLO); d.line((x + 55, G - 72, x + 59, G - 72), fill=GIALLO)
# --- la sezione dei quattro livelli (coordinate del "mondo", poi si fa scorrere l'inquadratura)
Y1, Y2, Y3, Y4 = 60, 118, 176, 226; X0, X1 = 70, 250
def navata(d, y0, y1, muro, col, vecchia=False):
    d.rectangle((X0, y0, X1, y1), fill=muro)
    for i in range(7):
        x = X0 + 14 + i * 25; d.rectangle((x, y0 + 20, x + 4, y1), fill=col); d.line((x, y0 + 20, x, y1), fill=BIANCO if not vecchia else (226, 206, 176)); d.rectangle((x - 2, y0 + 18, x + 6, y0 + 20), fill=col); d.rectangle((x - 2, y1 - 2, x + 6, y1), fill=col)
        if i < 6: d.pieslice((x + 5, y0 + 9, x + 24, y0 + 31), 180, 360, fill=tuple(int(c * .72) for c in muro)); d.rectangle((x + 6, y0 + 20, x + 23, y1), fill=tuple(int(c * .72) for c in muro))
    d.line((X0, y1, X1, y1), fill=(230, 220, 200)); d.line((X0, y1 + 1, X1, y1 + 1), fill=(150, 130, 120))
def mondo(t, macerie=0., scop=(1, 1, 1, 1), acqua_=0., buco=0, scavo=None):
    im = Image.new('RGB', (W, 300)); d = ImageDraw.Draw(im); im.paste(CG(Y1 + 48), (0, 0)); nuvole(d, t); im.paste(TROM.crop((0, 0, W, 240)), (0, Y1 + 48)); bordo(d, Y1 + 46)
    # 1: chiesa attuale, con tetto
    d.polygon([(X0 - 8, Y1), (X1 + 8, Y1), (X1 - 26, Y1 - 16), (X0 + 26, Y1 - 16)], fill=(200, 92, 66)); [d.line((x, Y1 - 1, x + 6, Y1 - 14), fill=(150, 58, 56)) for x in range(X0 + 14, X1 - 18, 7)]
    navata(d, Y1, Y1 + 46, (226, 190, 130), (214, 214, 222)); d.pieslice((X1 - 34, Y1 + 4, X1 - 2, Y1 + 40), 180, 360, fill=OSS); d.rectangle((X1 - 34, Y1 + 22, X1 - 2, Y1 + 45), fill=(214, 170, 90)); d.rectangle((X1 - 20, Y1 + 34, X1 - 8, Y1 + 45), fill=BIANCO)
    d.rectangle((X0 - 6, Y1, X0, Y1 + 46), fill=(210, 170, 120)); d.rectangle((X1, Y1, X1 + 6, Y1 + 46), fill=(210, 170, 120))
    if scop[1]:
        navata(d, Y2, Y2 + 46, (206, 150, 116), (196, 180, 166), True); [d.rectangle((X0 + 22 + i * 50, Y2 + 24, X0 + 36 + i * 50, Y2 + 38), fill=((92, 120, 160), (180, 80, 70), (120, 150, 90))[i]) for i in range(3)]; [d.ellipse((X0 + 26 + i * 50, Y2 + 26, X0 + 32 + i * 50, Y2 + 32), fill=OSS) for i in range(3)]
        if macerie > 0:
            r = random.Random(8); lim = X0 + (X1 - X0) * (1 - macerie)
            for i in range(900):
                x, y = X0 + r.randrange(X1 - X0 - 5), Y2 + r.randrange(43); c = r.choice(((150, 126, 104), (176, 150, 122), (120, 96, 80), (190, 110, 84), (104, 84, 74))); w = r.choice((3, 4, 6))
                if x > lim: d.rectangle((x, y, x + w, y + 3), fill=c)
    if scop[2]:
        d.rectangle((X0, Y3, X1, Y3 + 42), fill=MAT)
        for y in range(Y3 + 2, Y3 + 42, 4): [d.line((x, y, x + 4, y), fill=MAT2) for x in range(X0 + (y // 4 % 2) * 4, X1 - 4, 8)]
        for i, x in enumerate((X0 + 8, X0 + 48)): d.pieslice((x, Y3 + 6, x + 32, Y3 + 34), 180, 360, fill=(70, 38, 42)); d.rectangle((x, Y3 + 20, x + 32, Y3 + 42), fill=(70, 38, 42))
        x = X0 + 94; d.pieslice((x, Y3 + 3, x + 80, Y3 + 45), 180, 360, fill=(40, 30, 56)); d.rectangle((x, Y3 + 24, x + 80, Y3 + 42), fill=(40, 30, 56)); [d.point((x + 12 + i * 9, Y3 + 14 + (i * 5) % 9), fill=GIALLO) for i in range(7)]; d.rectangle((x + 4, Y3 + 34, x + 28, Y3 + 41), fill=(150, 130, 120)); d.rectangle((x + 52, Y3 + 34, x + 76, Y3 + 41), fill=(150, 130, 120)); d.rectangle((x + 34, Y3 + 24, x + 46, Y3 + 41), fill=(224, 216, 200)); d.rectangle((x + 32, Y3 + 23, x + 48, Y3 + 25), fill=BIANCO); d.ellipse((x + 37, Y3 + 28, x + 43, Y3 + 35), fill=(170, 150, 140))
        d.line((X0, Y3 + 42, X1, Y3 + 42), fill=MAT3)
        if acqua_ > .13: h = int(16 * acqua_); d.rectangle((X0, Y3 + 42 - h, X1, Y3 + 41), fill=(41, 100, 180)); d.line((X0, Y3 + 42 - h, X1, Y3 + 42 - h), fill=CIANO); [d.line((X0 + (i * 23 + int(t * 30)) % 170, Y3 + 45 - h + i % 3 * 3, X0 + 8 + (i * 23 + int(t * 30)) % 170, Y3 + 45 - h + i % 3 * 3), fill=AZZ) for i in range(8)]
    if scop[3]:
        d.rectangle((X0, Y4, X1, Y4 + 34), fill=(38, 30, 34)); r = random.Random(3)
        for i in range(8): x = X0 + 6 + i * 22; h = 8 + r.randrange(18); d.rectangle((x, Y4 + 34 - h, x + 14, Y4 + 34), fill=(66, 46, 46)); d.line((x, Y4 + 34 - h, x + 14, Y4 + 32 - h), fill=(20, 14, 18), width=2)
        for i in range(60): x, y = X0 + r.randrange(180), Y4 + 20 + r.randrange(14); d.point((x, y), fill=(239, 125, 87) if (i + int(t * 6)) % 7 == 0 else (90, 70, 70))
    if buco: x = 120; d.rectangle((x, Y1 + 46, x + 14, Y1 + 46 + buco), fill=(50, 34, 34))
    return im
def vista(im, m, cam): cam = int(cam); im.paste((40, 28, 32), (0, 0, W, H)); im.paste(m.crop((0, cam, W, cam + H)), (0, 0))
def etich(d, y, s, c=GIALLO): cartello(d, 312, y, s, c, NERO, 8, None, 'r') if False else None
def i4(im, d, t, T, F): vista(im, mondo(t), 34); text(d, 'ROMA', 160, 168, BIANCO, 8, 'c', NERO)
_f = fr('r1')[0]
def r1(im, d, t, T, F):
    G = 142; cielo(im, CT, G); d.ellipse((130, 60, 190, 120), fill=(255, 236, 160)); im.paste(TROM.crop((0, 0, W, 60)), (0, G)); targa(d, 4, 'ROMA')
    if t < F[1][0]:
        for i in range(4):
            u = min(1, max(0, (t - .6 - i * .8) / .3)); 
            if u > 0: w = 120 - i * 14; y = G - (i + 1) * 20 - 60 * (1 - u) ** 2 * (u < 1); c = (MAT, (214, 180, 130), (206, 150, 116), (238, 214, 170))[i]; d.rectangle((160 - w // 2, y, 160 + w // 2, y + 19), fill=c); d.line((160 - w // 2, y, 160 + w // 2, y), fill=BIANCO); [d.rectangle((160 - w // 2 + 6 + j * 14, y + 6, 160 - w // 2 + 12 + j * 14, y + 16), fill=(80, 54, 60)) for j in range((w - 8) // 14)]
    else: colosseo(im, d, 30, G); facciata(im, d, 206, G); folla(im, [(20, 8), (120, -7), (190, 6), (290, -9)], G + 1, t); [d.rectangle((x, G - 26, x + 3, G), fill=LEG['d']) or d.ellipse((x - 9, G - 44, x + 12, G - 26), fill=(50, 110, 80)) for x in (140, 164)]; freccia(d, 229, G - 62 + round(3 * math.sin(t * 6)), 'giu', GIALLO, 6) if t > F[1][0] + 1.6 else None
[ev('r1', .75 + i * .8, 'masso', i) for i in range(4)]
def interno(im, d, t):
    im.paste((226, 190, 130), (0, 0, W, 146)); im.paste((190, 176, 166), (0, 146, W, H)); [d.line((160 + (x - 160) * .5, 146, x, H), fill=(150, 130, 130)) for x in range(-60, 400, 26)]; [d.line((0, y, W, y), fill=(150, 130, 130)) for y in (152, 161, 173)]; d.pieslice((104, 46, 216, 150), 180, 360, fill=OSS); d.rectangle((104, 98, 216, 146), fill=(214, 170, 90)); [d.line((160 + 50 * math.cos(a / 10), 98 + 46 * math.sin(a / 10), 160 + 24 * math.cos(a / 10), 98 + 22 * math.sin(a / 10)), fill=(214, 160, 60)) for a in range(32, 63, 3)]; d.rectangle((158, 62, 161, 96), fill=(90, 60, 50)); d.rectangle((148, 70, 171, 73), fill=(90, 60, 50)); d.rectangle((136, 128, 184, 146), fill=BIANCO); d.rectangle((136, 128, 184, 131), fill=(200, 196, 206))
    for x in (14, 54, 244, 284): d.rectangle((x, 60, x + 14, 146), fill=(222, 222, 230)); d.rectangle((x + 10, 60, x + 14, 146), fill=(170, 170, 186)); d.rectangle((x - 3, 54, x + 17, 60), fill=BIANCO); d.rectangle((x - 3, 142, x + 17, 148), fill=BIANCO)
def r2(im, d, t, T, F):
    interno(im, d, t); [tizio(im, 70 + i * 26 + t * 3, 158 + i % 2 * 6, i, int(t * 4 + i) % 2) for i in range(3)]; text(d, '12° secolo', 160, 112, BIANCO, 8, 'c', NERO); 
    if t > F[0][1] - .9: text(d, 'normale...', 160, 164, NERO, 8, 'c')
_f = fr('r3'); PIC = [_f[0][0][0] + 1.5 + i * .5 for i in range(int((_f[1] - 1.9) / .5))]
def r3(im, d, t, T, F):
    interno(im, d, t); n = sum(1 for p in PIC if t > p); fa = ((t - PIC[0]) / .5) % 1 if t > PIC[0] - .5 else 0; tr = scuoti(t, PIC); w = 6 + n * 5; 
    if n: d.ellipse((150 - w, 158 - w // 4, 150 + w, 162 + w // 4), fill=(46, 32, 34)); [d.line((150, 160, 150 + math.cos(a) * (w + 10), 160 + math.sin(a) * (w // 3 + 4)), fill=(90, 74, 76)) for a in (0.3, 1.4, 2.6, 3.7, 5.1)]
    sp = spr(FRATE2 if .3 < fa < .9 else FRATE, P, True).resize((20, 28), 0); paste(im, sp, 176, 134 + tr); al = .3 < fa < .9; a, b = ((176, 134), (158, 122)) if al else ((178, 150), (156, 158)); d.line((*a, *b), fill=LEG['l'], width=2); d.line((b[0] - 6, b[1] + 4, b[0] + 5, b[1] - 4), fill=GRIG2, width=2)
    [polvere(d, 150, 158, t - p, 10, (190, 176, 166), 40, .4) for p in PIC]; text(d, 'anno', 46, 64, BIANCO, 8, 'c', NERO); text(d, '1857', 46, 76, GIALLO, 16, 'c', NERO)
[ev('r3', p, 'toc', i % 4) for i, p in enumerate(PIC)]
_f = fr('r4')[0]
def r4(im, d, t, T, F):
    c = 26 + 26 * ease((t - .2) / 1.2); s = F[2][0]; ma = 1 - ease((t - F[0][0] - .7) / 1.4) if t < s else ease((t - s - .3) / 2.0); m = mondo(t, ma, (1, 1, 0, 0), 0, 12); vista(im, m, c); y = Y2 - c
    frate(im, 128 + min(60, max(0, t - 1.6) * 20), int(y + 46), 1 if int(t * 3) % 2 and t < s else 0); luce_(im, 134 + min(60, max(0, t - 1.6) * 20), y + 34, 90) if t < s else None
    cartello(d, 38, int(Y1 - c) + 38, 'XII sec.', GIALLO) ; 
    if t > F[1][0]: cartello(d, 34, int(y) + 20, 'IV sec.', GIALLO); 
    if F[1][0] + 1 < t < s + .2: cartello(d, 284, int(y) + 20, '700 anni', BIANCO, ROSSO)
    if t > s: cartello(d, 286, int(y) + 20, 'macerie', BIANCO)
ev('r4', _f[0][0] + .8, 'gorgo2'); ev('r4', _f[1][0], 'premio'); [ev('r4', _f[2][0] + .3 + i * .2, 'sasso', i) for i in range(11)]
_f = fr('r5')[0]
def r5(im, d, t, T, F):
    c = 52 + 58 * ease((t - F[1][0] + .4) / 1.4); m = mondo(t, 0, (1, 1, 1 if t > F[1][0] - .4 else 0, 0)); vista(im, m, c); s = F[1][0]
    if t < s: q = int(t * 4) % 2; frate(im, 150, int(Y2 - c + 46), q, True); d.line((150, Y2 - c + 38 - q * 10, 138, Y2 - c + 44 - q * 14), fill=LEG['l'], width=2); w = int(5 + t * 3); d.ellipse((134 - w, Y2 - c + 43, 134 + w, Y2 - c + 49), fill=(46, 32, 34)); polvere(d, 134, int(Y2 - c + 46), (t * 2) % 1 * .5, 8, (190, 150, 120), 30, .5)
    else: x = 90 + min(90, max(0, t - s - 1) * 14); frate(im, x, int(Y3 - c + 42), 0); luce_(im, x + 5, Y3 - c + 30, 100); cartello(d, 34, int(Y3 - c) + 18, 'I sec.', GIALLO)
    if t > F[2][0] + 2.6: cartello(d, 200, int(Y3 - c) - 9, 'tempio di Mitra', GIALLO); freccia(d, 204, int(Y3 - c) + 4, 'giu')
[ev('r5', .4 + i * .5, 'toc', i % 4) for i in range(int(_f[1][0] / .5) - 1)]; ev('r5', _f[1][0] + .2, 'gorgo2'); ev('r5', _f[2][0] + 2.6, 'premio')
_f = fr('r6')[0]
def r6(im, d, t, T, F):
    a = ease((t - F[0][0] - 1.0) / 2.0); vista(im, mondo(t, 0, (1, 1, 1, 0), a), 110); y = Y3 - 110 + 42; frate(im, 176, y - round(3 * a), 1 if t > 1.4 and int(t * 5) % 2 else 0); 
    if 1.4 < t < F[1][0]: text(d, '!', 190, y - 34, ROSSO, 16, 'c', NERO)
    if t > F[1][0]: [freccia(d, 100 + i * 50 + int(t * 20) % 10, y + 10, 'dx', CIANO, 5) for i in range(4)]; text(d, 'scorre ancora', 160, y + 22, CIANO, 8, 'c', NERO)
[ev('r6', 1.0 + i * .22, 'goccia', i) for i in range(12)]
_f = fr('r10')[0]
def r10(im, d, t, T, F):
    c = 124 - 0 + 0; c = min(120, 124); vista(im, mondo(t, 0, (1, 1, 1, 1 if t > .5 else 0), 0), 120 - 0 + 0 * t); y = Y4 - 120; luce_(im, 160, y + 20, 120); 
    if t > F[1][0]:
        for i in range(16): x = X0 + 8 + i * 11; h = 5 + abs(math.sin(t * 7 + i * 1.7)) * 9; d.polygon([(x - 4, y + 32), (x + 4, y + 32), (x + math.sin(t * 9 + i) * 2, y + 32 - h)], fill=ARANCIO); d.polygon([(x - 2, y + 32), (x + 2, y + 32), (x, y + 32 - h * .55)], fill=GIALLO)
        cartello(d, 34, y + 14, '64 d.C.', GIALLO)
    else: cartello(d, 34, y + 14, 'liv. 4', BIANCO)
ev('r10', .5, 'boom'); ev('r10', _f[1][0], 'fuoco')
def r7(im, d, t, T, F):
    m = mondo(t, 0, (1, 1, 1, 1), .4); m = m.crop((0, 30, W, 270)).resize((187, 140), 0); im.paste((30, 22, 34), (0, 0, W, H)); im.paste(m, (66, 40)); k = ease((t - .3) / (T - 1.2)); y0, y1 = 40 + int((Y1 + 46 - 30) * .583), 40 + int((Y4 - 30) * .583); yy = y0 + (y1 - y0) * k; d.line((44, y0, 44, yy), fill=GIALLO, width=2); d.line((40, y0, 48, y0), fill=GIALLO); d.line((40, yy, 48, yy), fill=GIALLO); text(d, f'-{int(20 * k)} m', 22, yy - 12, GIALLO, 8, 'c', NERO); otto(im, 260, int(yy) + 1, 0, True); d.line((266, 40, 266, yy - 14), fill=GRIGIO); text(d, f'{int(2000 * k)}', 290, 60, BIANCO, 8, 'c', NERO); text(d, 'anni', 292, 72, BIANCO, 8, 'c', NERO)
ev('r7', .3, 'ascensore')
_f = fr('r8'); C0 = _f[0][1][0]; CIC = (_f[1] - C0 - .4) / 4
def casetta(im, d, x, y, k, tipo):
    c = (MAT, (214, 180, 130), (206, 150, 116), (238, 214, 170), (196, 78, 74))[tipo % 5]; h = int(30 * k)
    if h > 2: d.rectangle((x, y - h, x + 46, y), fill=c); d.line((x, y - h, x + 46, y - h), fill=BIANCO); [d.rectangle((x + 6 + j * 14, y - 24, x + 13 + j * 14, y - 12), fill=(70, 48, 60)) for j in range(3) if h > 25]
    if k >= 1: d.polygon([(x - 4, y - 30), (x + 50, y - 30), (x + 40, y - 40), (x + 6, y - 40)], fill=(200, 92, 66)); d.line((x - 4, y - 30, x + 50, y - 30), fill=(150, 58, 56))
def r8(im, d, t, T, F):
    B = 168; cielo(im, CG, B); nuvole(d, t); n = max(0, min(3, int((t - C0) / CIC))) if t > C0 else 0; u = max(0, min(1, (t - C0) / CIC - n)) if t > C0 else 0; ST = 13
    su = lambda i: B - i * ST; cols = [TROM, SABB]; g = su(n) - (ST * ease((u - .55) / .2) if t > C0 else 0); d.rectangle((0, B, W, H), fill=(88, 62, 54)); im.paste(TROM.crop((0, 0, W, 20)), (0, B))
    for i in range(n + 1):
        y1 = su(i); y0 = su(i + 1) if i < n else g
        if y1 - y0 > 1: im.paste((SAB[2], (150, 110, 90), (120, 92, 84), (170, 130, 100))[i], (0, int(y0), W, int(y1))); r = random.Random(i); [d.rectangle((x := r.randrange(W), y := int(y0) + 2 + r.randrange(max(1, int(y1 - y0) - 4)), x + 4, y + 2), fill=r.choice((MAT, MAT2, (214, 180, 130), (190, 176, 160)))) for _ in range(60)]; d.line((0, y0, W, y0), fill=(110, 80, 66))
    bordo(d, int(g)) if u < .45 or u > .8 or t < C0 else None
    for j, x in enumerate((36, 136, 236)):
        ti = n + j
        if u < .35: casetta(im, d, x, int(g), 1, ti); 
        if .12 < u < .4 and t > C0: [d.polygon([(x + 4 + i * 8, g - 30), (x + 12 + i * 8, g - 30), (x + 8 + i * 8, g - 38 - 8 * abs(math.sin(t * 9 + i)))], fill=ARANCIO if i % 2 else GIALLO) for i in range(5)] if (n + j) % 2 else [d.line((x + 10 + i * 12, g - 28, x + 14 + i * 12, g - 14), fill=NERO) for i in range(3)]
        if .35 <= u < .6: k = 1 - (u - .35) / .08; casetta(im, d, x, int(g), max(0, k), ti); r = random.Random(j + n); [d.rectangle((xx := x - 6 + r.randrange(54), g - 1 - r.randrange(10), xx + 5, g), fill=r.choice((MAT, MAT2, BIANCO, (170, 130, 100)))) for _ in range(26)]
        if u >= .78: casetta(im, d, x, int(g), min(1, (u - .78) / .2), ti + 1)
    if t > F[3][0]: quota(d, 306, int(g), B, '', GIALLO); freccia(d, 306, int(g) - 10, 'su', GIALLO)
    otto(im, 200, int(g) + 1, 0)
for i in range(4): ev('r8', C0 + CIC * (i + .36), 'splat'); ev('r8', C0 + CIC * (i + .56), 'gorgo2'); ev('r8', C0 + CIC * (i + .9), 'masso') if i < 3 else None
def scu_(c, k): return tuple(min(255, int(v * k)) for v in c)
def r9(im, d, t, T, F):
    G = 104 ; k = ease((t - F[1][0]) / 1.8); g = int(150 - 46 * k); cielo(im, CT, 160); d.ellipse((130, 50, 190, 110), fill=(255, 236, 160))
    colosseo(im, d, 20, g); facciata(im, d, 232, g); d.rectangle((140, g - 30, 196, g), fill=(238, 226, 200)); d.ellipse((146, g - 58, 190, g - 14), fill=(176, 186, 200)); d.rectangle((140, g - 30, 196, g), fill=(238, 226, 200)); [d.rectangle((x, g - 24, x + 4, g), fill=(190, 176, 160)) for x in range(144, 194, 9)]; d.line((168, g - 66, 168, g - 58), fill=GIALLO)
    r = random.Random(2)
    for i, c in enumerate(((206, 172, 116), (184, 98, 72), (150, 126, 104), (146, 70, 58), (120, 96, 80))):
        y = g + i * 12; d.rectangle((0, y, W, y + 12), fill=c); [d.rectangle((x := r.randrange(W), y + 3 + r.randrange(6), x + r.choice((3, 5, 8)), y + 9), fill=scu_(c, r.choice((.78, 1.18)))) for _ in range(50)]; d.line((0, y, W, y), fill=tuple(int(v * .7) for v in c))
    im.paste(TROM.crop((0, 0, W, 80)), (0, g + 60)); folla(im, [(120, 8), (210, -7)], g + 1, t)
    if k > .1: freccia(d, 306, g - 14 + int(t * 10) % 5, 'su', GIALLO, 7)
ev('r9', fr('r9')[0][1][0], 'ascensore')
_f = fr('f1')[0]
def f1(im, d, t, T, F):
    from cap_a import riquadri
    k = sum(1 for a, _ in F if t >= a - .05) - 1; riquadri(im, d, t, max(0, k), [i for i in range(4) if i > k])
[ev('f1', a, 'moneta', i * 2) for i, (a, _) in enumerate(_f)]
_f = fr('f2')[0]
def f2(im, d, t, T, F):
    G = 100; cielo(im, CN, G); stelline(d, t); from cap_c import casa; L = [(20, 44, 3, 5), (76, 36, 4, 0), (132, 56, 3, 1), (200, 40, 4, 2), (252, 48, 3, 4)]
    for i, (x, w, p, k) in enumerate(L): q = casa(w, p, k, .55, i + 40, 12); paste(im, scuro(q, .7), x, G - q.height + 1)
    im.paste(scuro(FAN.crop((50, 0, 50 + W, H - G)), .8), (0, G)); bordo(d, G); s = F[1][0]
    if t < s: text(d, '?', 160, 118 + round(3 * math.sin(t * 5)), GIALLO, 16, 'c', NERO); [text(d, '?', x, y + round(3 * math.sin(t * 4 + x)), (150, 130, 126), 8, 'c') for x, y in ((60, 130), (110, 156), (214, 150), (268, 124))]; ascensore(im, d, 30, 166, 1)
    else: d.rectangle((60, 112, 260, 164), fill=NERO); d.rectangle((61, 113, 259, 163), outline=GIALLO); d.rectangle((62, 114, 258, 162), outline=GIALLO); text(d, 'prossima fermata:', 160, 122, BIANCO, 8, 'c'); N = ('MILANO', 'TORINO', 'PALERMO', 'GENOVA', 'COMO', 'BARI', 'LA TUA?'); v = int((t - s) / .45); n = N[v % 7] if t < T - 1.0 else 'LA TUA?'; text(d, n, 160, 140, GIALLO, 16, 'c')
[ev('f2', _f[1][0] + i * .45, 'blip2', i) for i in range(12)]
def f3(im, d, t, T, F):
    u = ease(t / 2.6); im.paste(FAN.crop((0, 0, W, H)), (0, 0)); g = int(-40 + 150 * u); s = CT(max(1, 200)); 
    if g > 0: im.paste(s.crop((0, 200 - g, W, 200)), (0, 0)); bordo(d, g)
    d.rectangle((143, max(0, g), 177, H), fill=(26, 24, 40)); y = 150 - int(40 * u); d.line((160, 0 if g <= 0 else max(0, y - 60), 160, y - 26), fill=GRIGIO); ascensore(im, d, 160, y if g <= 0 else min(150, g + 1 + int(40 * (1 - u))), 1)
    if t > 2.4: text(d, 'PERCHÉ 8BIT', 160, 56 if t > F[0][1] + .3 else 60, GIALLO, 16, 'c', NERO)
    if t > F[0][1] + .4: text(d, 'dentro, sotto, intorno', 160, 78, BIANCO, 8, 'c', NERO); cartello(d, 160, 150, 'iscriviti: si scende ancora', BIANCO, ROSSO) if int(t * 3) % 3 else None
ev('f3', .1, 'ascensore'); ev('f3', fr('f3')[0][0][1] + .3, 'premio')
