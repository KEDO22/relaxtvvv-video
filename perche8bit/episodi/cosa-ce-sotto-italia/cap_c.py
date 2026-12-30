from base import *
from mondo import _g, _g2, _g3
NAP = [((232, 120, 96), (196, 88, 78), (250, 160, 126)), ((250, 206, 120), (214, 160, 84), (255, 230, 160)), ((150, 200, 206), (110, 160, 176), (190, 230, 230)), ((240, 160, 160), (204, 120, 130), (252, 194, 186)), ((206, 170, 214), (166, 130, 180), (230, 204, 236)), ((236, 226, 196), (200, 184, 150), (252, 246, 224))]
def casa(w, p, k, acc=.2, seed=0, fh=14):
    r = random.Random(seed); mu = NAP[k % 6]; h = p * fh + 5; im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); d.rectangle((0, 3, w - 1, h), fill=mu[0]); d.rectangle((w - 3, 3, w - 1, h), fill=mu[1]); d.rectangle((0, 1, w - 1, 3), fill=BIANCO); d.line((0, 3, w - 1, 3), fill=mu[1])
    n = max(2, w // 12)
    for i in range(p):
        for j in range(n):
            x = round((j + .5) * w / n - 3); y = 7 + i * fh
            if i == p - 1 and j == n // 2: d.rectangle((x - 1, h - 10, x + 6, h), fill=(80, 54, 50)); d.line((x - 1, h - 10, x + 6, h - 10), fill=BIANCO); continue
            d.rectangle((x, y, x + 5, y + 7), fill=LUCE if r.random() < acc else VETRO); d.rectangle((x - 1, y, x - 1, y + 7), fill=VERD2); d.rectangle((x + 6, y, x + 6, y + 7), fill=VERD2)
            if i % 2 == 0: d.line((x - 2, y + 8, x + 7, y + 8), fill=GRIG2); d.point((x - 2, y + 7), fill=GRIG2); d.point((x + 7, y + 7), fill=GRIG2)
    return im
ISOL = [(2, 40, 3, 0), (44, 34, 4, 1), (80, 44, 3, 2), (128, 36, 4, 3), (168, 42, 3, 5), (212, 34, 4, 0), (248, 38, 3, 4), (288, 34, 4, 1)]
def panni(d, x0, x1, y, t):
    d.line((x0, y, x1, y + 1), fill=BIANCO)
    for i, x in enumerate(range(x0 + 3, x1 - 4, 7)): s = round(math.sin(t * 3 + i)); d.rectangle((x + s * 0, y + 1, x + 4, y + 6 + (i % 2)), fill=(ROSSO, BIANCO, AZZ, GIALLO)[i % 4])
def vesuvio(d, G, c=(120, 104, 150)): d.polygon([(196, G), (238, G - 46), (250, G - 42), (260, G - 46), (320, G)], fill=c); d.line((238, G - 46, 250, G - 42), fill=(170, 150, 190)); d.line((250, G - 42, 260, G - 46), fill=(170, 150, 190))
def cava(d, x0, y0, x1, y1, luce=0, acqua_=0, t=0):
    k = (x1 - x0) // 6; d.polygon([(x0 + k, y0), (x1 - k, y0), (x1, y1), (x0, y1)], fill=(96, 70, 44)); d.polygon([(x0 + k + 3, y0 + 3), (x1 - k - 3, y0 + 3), (x1 - 4, y1), (x0 + 4, y1)], fill=(62, 44, 40) if not luce else (120, 88, 52))
    for y in range(y0 + 8, y1, 8):
        a = (y - y0) / (y1 - y0); xa, xb = x0 + k * (1 - a) + 4, x1 - k * (1 - a) - 4; d.line((xa, y, xb, y), fill=(76, 54, 44) if not luce else (142, 106, 62))
    d.line((x0, y1, x1, y1), fill=(230, 198, 124))
    if acqua_ * (y1 - y0) >= 2: h = int((y1 - y0) * acqua_); d.rectangle((x0 + 2, y1 - h, x1 - 2, y1 - 1), fill=(41, 100, 180)); d.line((x0 + 3, y1 - h, x1 - 3, y1 - h), fill=CIANO); [d.line((x0 + 6 + (i * 13 + int(t * 6)) % max(1, x1 - x0 - 16), y1 - h + 4 + i * 4, x0 + 11 + (i * 13 + int(t * 6)) % max(1, x1 - x0 - 16), y1 - h + 4 + i * 4), fill=AZZ) for i in range(h // 5)]
CAV = [(10, 102, 74, 150), (90, 110, 142, 164), (160, 98, 222, 146), (240, 108, 306, 160)]
def pozzo(d, x, y0, y1, w=5): d.rectangle((x - w // 2, y0, x + w // 2, y1), fill=(62, 44, 40)); d.line((x - w // 2 - 1, y0, x - w // 2 - 1, y1), fill=(172, 134, 70)); d.line((x + w // 2 + 1, y0, x + w // 2 + 1, y1), fill=(230, 198, 124))
def strada(im, d, t, G=84, tipo=None, acc=.2, scu=1.0, gente=True):
    cielo(im, tipo or CG, G)
    if tipo is CN: stelline(d, t)
    vesuvio(d, G, (60, 54, 100) if tipo is CN else (120, 104, 150))
    for i, (x, w, p, k) in enumerate(ISOL): q = casa(w, min(3, p), k, acc, i); paste(im, scuro(q, scu) if scu < 1 else q, x, G - q.height + 1)
    im.paste(TUFO.crop((0, 0, W, H - G)), (0, G)); d.rectangle((0, G, W, G + 3), fill=(96, 92, 104)); d.line((0, G, W, G), fill=(150, 148, 160))
    if gente: folla(im, [(12, 8), (70, -7), (140, 9), (200, -8), (260, 7)], G + 1, t)
def i2(im, d, t, T, F):
    strada(im, d, t, tipo=CG)
    for i, c in enumerate(CAV): pozzo(d, (c[0] + c[2]) // 2, 88, c[1] + 2); cava(d, *c)
    text(d, 'NAPOLI', 160, 168, BIANCO, 8, 'c', NERO)
def blocco(d, x, y, w=12, h=8): x, y = int(x), int(y); d.rectangle((x, y, x + w - 1, y + h - 1), fill=TUF[0]); d.line((x, y, x + w - 1, y), fill=TUF[1]); d.line((x, y, x, y + h - 1), fill=TUF[1]); d.line((x, y + h - 1, x + w - 1, y + h - 1), fill=TUF[2]); d.line((x + w - 1, y, x + w - 1, y + h - 1), fill=TUF[2]); d.point((x + 3, y + 3), fill=TUF[2]); d.point((x + 8, y + 5), fill=TUF[2])
_f = fr('n1')[0]
def n1(im, d, t, T, F):
    strada(im, d, t); targa(d, 3, 'NAPOLI')
    if F[0][0] + .9 < t < F[1][0]: text(d, 'TUFO', 160, 116, BIANCO, 16, 'c', NERO)
    if F[1][0] <= t < F[2][0]:
        u = t - F[1][0]; d.rectangle((96, 100, 224, 164), fill=(62, 44, 40)); blocco(d, 112, 116, 96, 36); r = random.Random(3)
        for i in range(60): x, y = 114 + r.randrange(90), 118 + r.randrange(30); d.rectangle((x, y, x + 2, y + 1), fill=TUF[1 + i % 2])
        x = 160 + int(14 * math.sin(t * 9)); taglio = int(34 * min(1, max(0, (u - 1.0) / 2.0))); d.line((160, 116, 160, 116 + taglio), fill=(62, 44, 40), width=2); d.rectangle((x - 26, 112 + taglio, x + 26, 116 + taglio), fill=GRIGIO); [d.point((x - 26 + i * 4, 117 + taglio), fill=GRIGIO) for i in range(14)]; d.rectangle((x + 26, 108 + taglio, x + 34, 118 + taglio), fill=LEG['m'])
        for i in range(8): v = (t * 1.6 + i / 8) % 1; d.point((160 + (i - 4) * 5 * v, 116 + taglio - 8 * v + 26 * v * v), fill=TUF[1])
    if t >= F[2][0]:
        for i, (x, w, p, k) in enumerate(ISOL):
            if t > F[2][0] + .2 + i * .12: q = casa(w, min(3, p), k, .2, i); a = ImageDraw.Draw(im); [blocco(a, xx, yy, 9, 7) for yy in range(84 - q.height + 6, 84, 7) for xx in range(x + (yy // 7 % 2) * 4, x + w - 8, 9)]
ev('n1', _f[0][0] + .9, 'boom'); [ev('n1', _f[1][0] + 1 + i * .35, 'sega', i) for i in range(6)]; [ev('n1', _f[2][0] + .2 + i * .12, 'pianta', i) for i in range(8)]
_f = fr('n2'); B0 = _f[0][2][0]; NB = 22; DB = (_f[1] - B0 - 1.0) / NB
def n2(im, d, t, T, F):
    G = 96; cielo(im, CG, G); nuvole(d, t); vesuvio(d, G); q = casa(40, 3, 1, .2, 3); paste(im, q, 14, G - q.height + 1); q = casa(36, 3, 3, .2, 4); paste(im, q, 270, G - q.height + 1); im.paste(TUFO.crop((0, 0, W, H - G)), (0, G)); d.rectangle((0, G, W, G + 3), fill=(96, 92, 104))
    if t < F[1][0]:
        text(d, '?', 160, 62, GIALLO, 16, 'c', NERO); [blocco(d, 146 + (i % 2) * 14 - (i // 4) * 0, G - 8 - (i // 2) * 8) for i in range(4)]; otto(im, 190, G + 1, 2 if int(t * 3) % 2 else 0, True); return
    n = max(0, min(NB, int((t - B0) / DB))); u = ((t - B0) / DB) % 1 if B0 < t and n < NB else 1; k = max(.12, min(1, (t - F[1][0]) / 40 + n / NB)); w = int(24 + 60 * k); h = int(16 + 40 * k); y1 = min(172, 116 + h); cava(d, 200 - w // 2 - 10, 114, 200 + w // 2 - 10, y1, 1); pozzo(d, 190, G, 118, 13)
    d.line((178, G, 178, G - 22), fill=LEG['s'], width=2); d.line((202, G, 202, G - 22), fill=LEG['s'], width=2); d.rectangle((174, G - 24, 206, G - 21), fill=LEG['m']); d.ellipse((187, G - 22, 193, G - 16), fill=GRIGIO)
    if B0 < t and n < NB: y = y1 - 9 + (G - 24 - y1) * ease(u * 1.15); d.line((190, G - 18, 190, y), fill=(232, 206, 150)); blocco(d, 184, y)
    paste(im, spr(OPERAIO_GIU if int(t * 4) % 2 else OPERAIO_SU, P), 190 - w // 2 + 2, y1 - 16); 
    if w > 50: paste(im, spr(OPERAIO_SU if int(t * 4) % 2 else OPERAIO_GIU, P, True), 190 + w // 2 - 14, y1 - 16)
    X = 84; m = n; col = 6
    for i in range(m):
        c, r_ = i % col, i // col; dy = 0 if i < m - 1 else -20 * (1 - min(1, u * 4)); blocco(d, X + c * 12, G - 8 - r_ * 8 + dy)
    if n >= NB: q = casa(74, 3, 0, .5, 9, 13); paste(im, q, X - 1, G - q.height + 1); 
    if t > F[3][0]: freccia(d, 121, G + 12 + int(t * 10) % 5, 'giu', GIALLO, 6)
ev('n2', _f[0][1][0], 'boom'); [ev('n2', B0 + (i + 1) * DB, 'sasso', i) for i in range(NB)]; ev('n2', B0 + NB * DB, 'premio')
_f = fr('n3')[0]
def n3(im, d, t, T, F):
    G = 86; strada(im, d, t, G, gente=False); L = [(20, 62, 3, 0), (100, 50, 4, 2), (170, 56, 3, 3), (244, 60, 4, 1)]; cielo(im, CG, G); nuvole(d, t); vesuvio(d, G)
    for i, (x, w, p, k) in enumerate(L):
        q = casa(w, p, k, .3, i, 11); paste(im, q, x, G - q.height + 1); a = np.array(q)[..., 3] > 0; u = ease((t - F[0][0] - .5 - i * .35) / .6)
        if u > 0:
            m = Image.fromarray((a[::-1] * 255).astype('u1')); hh = int(m.height * u); v = Image.new('RGB', m.size, (62, 44, 40)); dv = ImageDraw.Draw(v); [dv.line((0, y, w, y), fill=(82, 60, 46)) for y in range(4, m.height, 7)]; im.paste(v.crop((0, 0, w, hh)), (x, G + 14), m.crop((0, 0, w, hh))); d.rectangle((x - 1, G + 13, x + w, G + 14 + hh), outline=GIALLO if t > F[1][0] and int(t * 4) % 2 else (172, 134, 70)); pozzo(d, x + w // 2, G + 3, G + 15)
        if t > F[1][0] + .4: freccia(d, x + w // 2, G - 62 - (10 if p == 4 else 0) + 14 if False else G + 34 - int(t * 14) % 8, 'su', BIANCO)
[ev('n3', _f[0][0] + .5 + i * .35, 'pianta', i) for i in range(4)]; ev('n3', _f[1][0] + .4, 'premio')
def n4(im, d, t, T, F):
    G = 110; cielo(im, CT, G); vesuvio(d, G, (120, 60, 100)); d.rectangle((0, G - 6, W, G), fill=(59, 93, 201)); im.paste(TUFO.crop((0, 0, W, H - G)), (0, G)); bordo(d, G); x = 96; B_ = (240, 230, 206); O_ = (200, 184, 156)
    n = min(6, int(t / .28) + 1)
    d.rectangle((x - 6, G - 4, x + 90, G), fill=B_); d.rectangle((x - 3, G - 7, x + 87, G - 4), fill=B_); d.line((x - 6, G - 4, x + 90, G - 4), fill=BIANCO)
    for i in range(n): xx = x + i * 16; d.rectangle((xx, G - 40, xx + 6, G - 7), fill=B_); d.line((xx + 5, G - 40, xx + 5, G - 7), fill=O_); d.line((xx + 2, G - 38, xx + 2, G - 7), fill=O_); d.rectangle((xx - 1, G - 42, xx + 7, G - 40), fill=B_)
    if n == 6 and t > 1.8: d.rectangle((x - 5, G - 48, x + 91, G - 42), fill=B_); d.line((x - 5, G - 42, x + 91, G - 42), fill=O_); d.polygon([(x - 7, G - 48), (x + 93, G - 48), (x + 43, G - 62)], fill=B_); d.polygon([(x + 8, G - 50), (x + 78, G - 50), (x + 43, G - 59)], fill=O_)
    cava(d, 210, 124, 280, 168, 1); pozzo(d, 245, G, 126, 9); GRE = dict(P, r=BIANCO, b=BIANCO, w=BIANCO, n=(92, 58, 44)); paste(im, spr(OPERAIO_SU if int(t * 4) % 2 else OPERAIO_GIU, GRE), 222, 153); paste(im, spr(OPERAIO_FERMO, GRE), 206, G - 15); [blocco(d, 254 - i * 0, 160 - i * 8) for i in range(2)]
    text(d, 'circa', 46, 58, BIANCO, 8, 'c', NERO); text(d, '300 a.C.', 64, 70, GIALLO, 8, 'c', NERO) if False else text(d, '2.300', 50, 70, GIALLO, 16, 'c', NERO); text(d, 'anni fa', 50, 90, BIANCO, 8, 'c', NERO)
[ev('n4', i * .28, 'masso' if i == 5 else 'pianta', i) for i in range(6)]
_f = fr('n5')[0]
def n5(im, d, t, T, F):
    G = 84; strada(im, d, t, G); k = ease(t / 1.6); a = .5 * ease((t - 1.4) / 2.2)
    for i in range(3):
        x0, x1 = CAV[i][2] - 6, CAV[i + 1][0] + 6; y = 140; xe = x0 + (x1 - x0) * min(1, max(0, k * 3 - i)); 
        if xe > x0: d.rectangle((x0, y - 8, xe, y + 4), fill=(62, 44, 40)); d.line((x0, y + 5, xe, y + 5), fill=TUF[1])
    for i, c in enumerate(CAV): pozzo(d, (c[0] + c[2]) // 2, 88, c[1] + 2); cava(d, *c, 0, a * (1.0 + .2 * (i % 2)), t)
    if a > .2:
        for i in range(3): x0, x1 = CAV[i][2] - 6, CAV[i + 1][0] + 6; d.rectangle((x0, 138, x1, 144), fill=(41, 100, 180)); d.line((x0, 138, x1, 138), fill=CIANO); xx = x0 + int(t * 20) % max(1, x1 - x0 - 4); d.line((xx, 141, xx + 4, 141), fill=AZZ)
    if F[1][0] < t < F[2][0]: text(d, 'ACQUEDOTTO', 160, 120, CIANO, 16, 'c', NERO)
    if t > F[2][0] - .2:
        c = CAV[2]; x = (c[0] + c[2]) // 2; u = (t - F[2][0]) / (F[2][1] - F[2][0] + .5); y = 70 + (122 - 70) * (ease(u * 2) if u < .5 else 1 - ease((u - .5) * 2)); d.rectangle((x - 14, 62, x + 14, 83), fill=(250, 226, 150)); d.rectangle((x - 14, 62, x + 14, 83), outline=NERO); tizio(im, x - 12, 83, 4, 2); pozzo(d, x, 78, c[1] + 2, 7); d.line((x, 66, x, y), fill=(232, 206, 150)); d.rectangle((x - 3, y, x + 3, y + 5), fill=GRIGIO); d.line((x - 2, y, x + 2, y), fill=AZZ if u > .5 else GRIG2)
[ev('n5', 1.5 + i * .3, 'goccia', i) for i in range(8)]; ev('n5', _f[1][0], 'boom'); ev('n5', _f[2][0] + 1.3, 'splash')
_f = fr('n6'); POZ = ["...nnnn...", "..nnnnnn..", "..nppppn..", "...pkpk...", "...pppp...", "..nnnnnn..", ".nnnnnnnn.", ".n.nnnn.n.", ".p.nnnn.p.", "...nnnn...", "...n..n...", "...n..n...", "..kk..kk.."]; CPZ = dict(P, n=(122, 84, 60)); POZ2 = ["p..nnnn...", "n.nnnnnn..", "n.nppppn..", "nn.pkpk...", ".n.pppp.n.", "..nnnnnnnn", "...nnnnn.n", "...nnnn..p", "...nnnn...", "...nnnn...", "...n..nn..", "..nn....k.", "..kk......"]
def n6(im, d, t, T, F):
    s = F[1][0]; s2 = F[2][0] + .5
    if t < s:
        im.paste(TUFO.crop((0, 0, W, H)), (0, 0)); d.rectangle((0, 60, W, 160), fill=(62, 44, 40)); [d.line((0, y, W, y), fill=(76, 54, 44)) for y in range(68, 130, 10)]; d.line((0, 160, W, 160), fill=TUF[1]); d.rectangle((0, 140, W, 159), fill=(41, 100, 180)); d.line((0, 140, W, 140), fill=CIANO)
        for i in range(9): x = (i * 41 + int(t * 14)) % W; d.line((x, 145 + i % 3 * 4, x + 8, 145 + i % 3 * 4), fill=AZZ)
        for i, x in enumerate((70, 170, 240)): xx = x + t * 7; paste(im, spr(POZ, CPZ), xx, 128); L = 8 * math.sin(t * 4 + i); d.line((xx + 9, 134, xx + 16 + L, 150), fill=LEG['l'], width=1); d.rectangle((xx + 13 + L, 149, xx + 20 + L, 151), fill=LEG['m']); d.ellipse((xx - 5, 118, xx + 1, 124), fill=GIALLO); luce_(im, xx - 2, 121, 34)
    elif t < s2:
        u = (t - s) / (s2 - s); im.paste(TUFO.crop((20, 0, 20 + W, H)), (0, 0)); d.rectangle((136, 0, 184, H), fill=(54, 38, 36)); d.line((135, 0, 135, H), fill=TUF[2]); d.line((185, 0, 185, H), fill=TUF[1]); off = int(t * 26) % 24
        for y in range(-24 + off, H, 24): d.rectangle((136, y, 141, y + 4), fill=(24, 18, 22)); d.rectangle((179, y + 12, 184, y + 16), fill=(24, 18, 22))
        fl = int(t * 3) % 2; sp = spr(POZ2, CPZ, bool(fl)).resize((30, 39), 0); paste(im, sp, 145, 92 + (fl * 2)); d.ellipse((160 + (6 if fl else -10), 84, 168 + (6 if fl else -10), 92), fill=GIALLO); luce_(im, 162, 92, 62); 
        [freccia(d, x, 100 - int(t * 14) % 8, 'su', GIALLO, 5) for x in (110, 210)]
    else:
        u = t - s2; im.paste((226, 178, 120), (0, 0, W, 142)); [d.line((0, y, W, y), fill=(214, 164, 108)) for y in range(48, 142, 12)]; im.paste((150, 84, 66), (0, 142, W, H)); [d.line((x, 142, x - 30, H), fill=(120, 64, 54)) for x in range(0, W + 40, 24)]
        d.rectangle((30, 60, 66, 96), fill=CIANO); d.rectangle((30, 60, 66, 96), outline=BIANCO); d.line((48, 60, 48, 96), fill=BIANCO); d.rectangle((226, 104, 300, 108), fill=LEG['m']); d.rectangle((232, 108, 236, 146), fill=LEG['s']); d.rectangle((290, 108, 294, 146), fill=LEG['s']); d.rectangle((250, 96, 262, 104), fill=ROSSO); d.rectangle((270, 98, 276, 104), fill=BIANCO)
        d.rectangle((128, 124, 172, 148), fill=(170, 164, 160)); d.rectangle((132, 120, 168, 126), fill=(200, 196, 190)); d.rectangle((134, 121, 166, 124), fill=NERO); h = ease(u / .3) * 26; sp = spr(POZ, CPZ).resize((30, 39), 0).crop((0, 0, 30, int(max(1, h)))); paste(im, sp, 135, 122 - int(h))
        g = spr(_g3 if u > .3 else _g, dict(P, c=VEST[4][0], j=VEST[4][1], h=(60, 40, 40))).resize((21, 33), 0); paste(im, g, 196 + (round(math.sin(t * 40)) if u > .3 else 0), 148 - 33)
        if u > .35: text(d, 'AAAH!', 214, 84, ROSSO, 16, 'c', NERO)
def luce_(im, x, y, r):
    a = np.asarray(im).astype(float).copy(); yy, xx = np.mgrid[0:H, 0:W]; L = np.floor(np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) * 4) / 4; a *= (.8 + .7 * L)[..., None]; im.paste(Image.fromarray(np.minimum(255, a).astype('u1')))
[ev('n6', _f[0][1][0] + i * .33, 'pianta', i % 4) for i in range(int((_f[0][2][0] + .4 - _f[0][1][0]) / .33))]; ev('n6', _f[0][2][0] + .5, 'gorgo2'); ev('n6', _f[0][2][0] + .85, 'urlo')
MUN = ["....nnnn....", "...nnnnnn...", "..nnkkkknn..", "..nkykkykn..", "..nkkkkkkn..", "..nnkkkknn..", "...nnnnnn...", "..nnnwwnnn..", ".nnnnwwnnnn.", ".n.nnwwnn.n.", "...nnnnnn...", "..nnnnnnnn..", "..nnnnnnnn..", "...kk..kk..."]
_f = fr('n7')
def n7(im, d, t, T, F):
    im.paste((54, 48, 96), (0, 0, W, 142)); [d.line((0, y, W, y), fill=(48, 42, 86)) for y in range(48, 142, 12)]; im.paste((60, 44, 62), (0, 142, W, H)); d.rectangle((26, 58, 74, 104), fill=(18, 20, 54)); [d.point((30 + i * 7 % 42, 62 + i * 11 % 38), fill=BIANCO) for i in range(12)]; paste(im, LUN, 48, 62); d.rectangle((26, 58, 74, 104), outline=(150, 140, 180)); d.line((50, 58, 50, 104), fill=(150, 140, 180))
    d.rectangle((206, 120, 306, 142), fill=(110, 70, 60)); d.rectangle((210, 112, 302, 124), fill=(200, 196, 220)); d.rectangle((284, 100, 304, 124), fill=(110, 70, 60)); d.rectangle((268, 106, 284, 114), fill=BIANCO); d.ellipse((266, 98, 280, 110), fill=(240, 190, 150)); d.rectangle((268, 97, 280, 101), fill=(60, 40, 40)); [text(d, 'z', 262 - i * 9, 90 - i * 9 - int(t * 6) % 5, GRIGIO) for i in range(3)]
    s = F[1][0]; x = 90 + (0 if t < s else ease((t - s) / 2.4) * 84); paste(im, spr(MUN, dict(P, n=(120, 84, 66), y=GIALLO, k=NERO)).resize((24, 28), 0), x, 114 - round(abs(math.sin(t * 6)) * 5)); luce_(im, x + 12, 126, 60)
    if t > s + 1.5: o = 8 * abs(math.sin(t * 3)); d.rectangle((x + 26, 96 - o, x + 34, 104 - o), fill=GIALLO); d.rectangle((x + 28, 93 - o, x + 32, 96 - o), fill=GIALLO); scintille(d, x + 30, 99 - o, t % .35, 6)
    if t < s: text(d, '?', 104, 84, GIALLO, 16, 'c', NERO)
LUN = Image.new('RGBA', (18, 18)); _q = ImageDraw.Draw(LUN); _q.ellipse((0, 0, 16, 16), fill=(252, 244, 206, 255)); _q.ellipse((-5, -3, 11, 13), fill=(0, 0, 0, 0))
[ev('n7', .3 + i * .5, 'salto', i) for i in range(int(_f[1] / .5) - 1)]
_f = fr('n8')[0]
def n8(im, d, t, T, F):
    strada(im, d, t, 84, tipo=CT, scu=.85); a = .55 * (1 - ease((t - 2.6) / 1.8)); k = ease((t - 2.2) / .4)
    for i in range(3): x0, x1 = CAV[i][2] - 6, CAV[i + 1][0] + 6; d.rectangle((x0, 132, x1, 144), fill=(62, 44, 40)); 
    for c in CAV: pozzo(d, (c[0] + c[2]) // 2, 88, c[1] + 2); cava(d, *c, 0, a, t)
    if k > 0:
        for i in range(3): x = (CAV[i][2] + CAV[i + 1][0]) // 2; h = int(14 * k); d.rectangle((x - 5, 131, x + 5, 131 + h), fill=GRIG2); [d.line((xx, 131, xx, 131 + h), fill=GRIGIO) for xx in range(x - 4, x + 5, 3)]
    text(d, 'anno', 160, 54, BIANCO, 8, 'c', NERO); text(d, '1885', 160, 64, GIALLO, 16, 'c', NERO)
    if t > 3.4: d.rectangle((108, 112, 212, 132), fill=ROSSO); d.rectangle((109, 113, 211, 131), outline=BIANCO); text(d, 'CHIUSO', 160, 115, BIANCO, 16, 'c')
ev('n8', 2.4, 'masso'); ev('n8', 3.4, 'masso')
_f = fr('n9')[0]
def n9(im, d, t, T, F):
    s = F[1][0]; s2 = F[2][0]
    if t < s2 + .3:
        G = 84; strada(im, d, t, G, tipo=CN, acc=.6 if t < s + .5 else 0, scu=.6 if t < s + .5 else .4, gente=t < s); c = (110, 104, 250, 166); d.polygon([(40, G), (66, G), (150, 118), (140, 128)], fill=(62, 44, 40)); [d.line((46 + i * 9, G + 2 + i * 4, 58 + i * 9, G + 2 + i * 4), fill=TUF[1]) for i in range(10)]; cava(d, *c, 1); al = t > s and int(t * 4) % 2
        for x in (150, 180, 210): d.line((x, 106, x, 114), fill=NERO); d.ellipse((x - 2, 113, x + 2, 117), fill=GIALLO if int(t * 9 + x) % 7 else GRIG2)
        if t > s:
            d.rectangle((262, 44, 268, 58), fill=GRIGIO); d.polygon([(250, 44), (280, 40), (280, 52), (250, 50)], fill=ROSSO); 
            if al: d.arc((282, 36, 296, 56), -60, 60, fill=ROSSO); d.arc((286, 32, 304, 60), -60, 60, fill=ROSSO)
            n = int((t - s) * 5) + 1
            for i in range(n):
                v = (t - s - i / 5) * 46; x = -10 + v; 
                if x < 44: tizio(im, x, G + 1, i, int(t * 9 + i) % 2)
                elif x < 140: tizio(im, x, G + 1 + (x - 44) * .43, i, int(t * 9 + i) % 2)
                else: q = 118 + (i * 23) % 122; x2 = min(q, x); tizio(im, x2, 166 - (i % 3) * 3, i, int(t * 9 + i) % 2 if x < q else 0)
    else:
        im.paste(TUFO.crop((30, 40, 30 + W, 40 + H)), (0, 0)); cava(d, 14, 52, 306, 170, 1); u = t - F[3][0]; [(d.line((x, 54, x, 70), fill=NERO), d.ellipse((x - 3, 69, x + 3, 75), fill=GIALLO if int(t * 9 + x) % 7 else GRIG2)) for x in (80, 160, 240)]; r = random.Random(4); n = int(150 * ease((t - s2) / 3))
        for i in range(n): y = 112 + (i * 60 // 150); x = 34 + r.randrange(250); tizio(im, x, y + r.randrange(3), r.randrange(6), 0, r.random() < .5)
        luce_(im, 160, 78, 170); quota(d, 24, 56, 166, '', GIALLO); cartello(d, 58, 60, '-40 m', GIALLO)
        if u > 0: m = int(4000 * ease(u / 2.2)); text(d, f'{m // 1000}.{m % 1000:03d}' + ('+' if m >= 4000 else '') if m >= 1000 else str(m), 160, 86, GIALLO, 16, 'c', NERO)
ev('n9', _f[1][0], 'sirena'); [ev('n9', _f[3][0] + i * .11, 'sale', i) for i in range(18)]
_f = fr('n12')
def n12(im, d, t, T, F):
    G = 84; strada(im, d, t, G); c = (100, 104, 220, 168); pozzo(d, 160, G, 108, 15); cava(d, *c); s = F[1][0]; n = int(min(t, s) * 16); r = random.Random(7)
    for i in range(n):
        x = 160 + (r.random() - .5) * 2 * min(52, 10 + i * .6); yf = 165 - max(0, (1 - abs(x - 160) / 56)) * min(44, i * .55) * (.7 + .3 * r.random()); u = min(1, (t - i / 16) / .5); y = 84 + (yf - 84) * u * u; xx = 160 + (x - 160) * u; w = r.choice((3, 4, 6)); d.rectangle((xx, y, xx + w, y + 3), fill=r.choice(((150, 140, 136), (196, 110, 86), (206, 168, 92), (110, 102, 104))))
    if t < s: q = int(t * 3) % 2; paste(im, spr(OPERAIO_GIU if q else OPERAIO_SU, P), 136, G - 15); d.rectangle((146, G - 14, 158, G - 8), fill=GRIG2); d.ellipse((147, G - 8, 151, G - 4), fill=NERO)
    else:
        k = ease((t - s) / 2.4); d.rectangle((150, G - 1, 170, G + 3), fill=GRIG2); [d.line((104 + i * 13, 112 + (i * 17) % 20, 112 + i * 13, 118 + (i * 17) % 20), fill=(200, 200, 210)) for i in range(int(8 * k))]; text(d, str(int(1945 + 35 * k)), 160, 124, GIALLO, 16, 'c', NERO)
[ev('n12', .2 + i * .35, 'sasso', i % 5) for i in range(int(_f[0][1][0] / .35))]
_f = fr('n10')[0]
def campo(d, x, y, c=(76, 170, 90)): d.rectangle((x, y, x + 17, y + 10), fill=c); d.rectangle((x, y, x + 17, y + 10), outline=(200, 240, 200)); d.line((x + 9, y, x + 9, y + 10), fill=(200, 240, 200)); d.ellipse((x + 7, y + 3, x + 11, y + 7), outline=(200, 240, 200))
def n10(im, d, t, T, F):
    im.paste(TUFO.crop((0, 0, W, H)), (0, 0)); im.paste(scuro(im, .5), (0, 0)); s, s2 = F[1][0], F[2][0]
    if t < s:
        n = int(900 * ease(t / (s - .5))); r = random.Random(3)
        for i in range(n // 3): x, y = 8 + r.randrange(300), 44 + r.randrange(126); w = r.choice((2, 3, 5)); d.rectangle((x, y, x + w, y + w - 1), fill=(30, 22, 26)); d.line((x, y + w, x + w, y + w), fill=TUF[2])
        text(d, f'{n}+' if n >= 895 else str(n), 160, 96, GIALLO, 16, 'c', NERO); text(d, 'cavità', 160, 116, BIANCO, 8, 'c', NERO)
    else:
        n = min(84, int((t - s) * 30)); v = t > s2
        for i in range(n): x = 24 + (i % 14) * 20; y = 50 + (i // 14) * 14; campo(d, x, y) if not v else d.rectangle((x, y, x + 17, y + 10), fill=(24, 18, 24))
        text(d, '80+ campi da calcio' if not v else 'tutto vuoto', 160, 144, GIALLO, 16 if False else 8, 'c', NERO)
        if v:
            for i, (x, w, p, k) in enumerate(ISOL): pass
[ev('n10', i * .12, 'sale', i) for i in range(16)]; [ev('n10', _f[1][0] + i * .14, 'pianta', i % 9) for i in range(18)]; ev('n10', _f[2][0], 'boom')
_f = fr('n11')
def n11(im, d, t, T, F):
    G = 100; cielo(im, CT, G); vesuvio(d, G, (120, 60, 100)); im.paste(TUFO.crop((0, 0, W, H - G)), (0, G)); d.rectangle((0, G, W, G + 3), fill=(96, 92, 104)); L = [(24, 56, 3, 0), (100, 48, 4, 2), (168, 54, 3, 3), (240, 56, 4, 1)]; k = ease((t - .5) / 1.6) * (1 - ease((t - 3.6) / 1.2))
    for i, (x, w, p, c) in enumerate(L):
        q = casa(w, p, c, .4, i, 11); d.rectangle((x, G + 12, x + w - 1, G + 12 + q.height), fill=(48, 34, 34)); y = G - q.height + 1 + (q.height + 11) * k; paste(im, q, x, y); d.rectangle((x - 1, G + 11, x + w, G + 13 + q.height), outline=GIALLO if k > .95 else (172, 134, 70))
    if k > .95 and int(t * 5) % 2: text(d, 'CLICK!', 160, 60, GIALLO, 16, 'c', NERO)
ev('n11', 2.1, 'masso'); ev('n11', 2.15, 'premio')
