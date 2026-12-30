from base import *
# ------------------------------------------------ la torre: 8 livelli, disegnati dritti e poi inclinati riga per riga
MB, MO_, MS = (240, 236, 222), (196, 188, 178), (150, 142, 144)
LIV = [18, 11, 11, 11, 11, 11, 11, 13]; TW = 34
def livello(k):
    h = LIV[k]; w = 30 if k < 7 else 22; im = Image.new('RGBA', (TW, h)); d = ImageDraw.Draw(im); x0 = (TW - w) // 2; x1 = x0 + w - 1
    d.rectangle((x0, 0, x1, h), fill=MB); d.rectangle((x1 - 5, 0, x1, h), fill=MO_); d.rectangle((x1 - 1, 0, x1, h), fill=MS); d.line((x0, 0, x1, 0), fill=(255, 255, 250)); d.line((x0 - 1, h - 1, x1 + 1, h - 1), fill=MS); d.line((x0 - 1, h - 2, x1 + 1, h - 2), fill=(255, 255, 250))
    if k == 0:
        for x in range(x0 + 2, x1 - 2, 6): d.rectangle((x, 6, x + 3, h - 3), fill=MO_); d.point((x, 6), fill=MB); d.point((x + 3, 6), fill=MB); d.line((x, 6, x, h - 3), fill=MS)
        d.rectangle((x0 + 13, h - 10, x0 + 17, h - 3), fill=(70, 54, 60)); d.point((x0 + 13, h - 10), fill=MB); d.point((x0 + 17, h - 10), fill=MB)
    elif k < 7:
        d.rectangle((x0 + 1, 3, x1 - 1, h - 3), fill=(84, 70, 84))
        for x in range(x0, x1 + 1, 4): d.line((x, 2, x, h - 3), fill=MB if x < x1 - 6 else MO_); d.point((x + 1, 3), fill=MB); d.point((x - 1, 3), fill=MB)
    else:
        for x in range(x0 + 3, x1 - 3, 7): d.rectangle((x, 4, x + 3, h - 3), fill=(70, 54, 74)); d.point((x, 4), fill=MB); d.point((x + 3, 4), fill=MB); d.rectangle((x + 1, 7, x + 2, 9), fill=(214, 160, 84))
    return im
LV = [livello(k) for k in range(8)]
def torre(n=8, gradi=0., curva=0., frac=1.0):
    """n livelli; curva>0: la cima e' piu' dritta della base"""
    n = min(8, n); H_ = sum(LIV[:n]); im = Image.new('RGBA', (TW, H_)); y = H_
    for k in range(n): y -= LIV[k]; im.paste(LV[k], (0, y), LV[k])
    a = np.array(im); w2 = TW + 90; o = np.zeros((H_ + 8, w2, 4), 'u1'); tg = math.tan(math.radians(gradi)); sh = 0.
    off = np.zeros(H_)
    for i in range(H_):  # dal basso in alto
        f = i / 97; g = gradi + curva * (.5 - f); off[i] = sh; sh += math.tan(math.radians(g))
    for i in range(H_):
        yy = H_ - 1 - i; s = int(round(off[i])) + 30
        for x in range(TW):
            if a[yy, x, 3]: dy = int(round((x - TW / 2) * tg)); o[min(H_ + 7, max(0, yy + 4 + dy)), x + s] = a[yy, x]
    return Image.fromarray(o)
_t = {}
def T_(n=8, g=0., c=0.):
    k = (n, round(g * 4) / 4, c)
    if k not in _t: _t[k] = torre(n, k[1], c)
    return _t[k]
def metti(im, tw, cx, G): paste(im, tw, cx - 30 - TW // 2, G - tw.height + 4)
def prato(im, d, G, terra_=None, t=0): 
    im.paste((terra_ or SABB).crop((0, 0, W, H - G)), (0, G)); bordo(d, G)
def duomo(im, d, x, G):
    for x0, x1, h in ((x, x + 84, 30), (x + 10, x + 74, 44)): d.rectangle((x0, G - h, x1, G), fill=(226, 222, 212)); d.line((x0, G - h, x1, G - h), fill=BIANCO)
    d.polygon([(x + 8, G - 44), (x + 76, G - 44), (x + 70, G - 52), (x + 14, G - 52)], fill=(120, 130, 150)); d.polygon([(x - 2, G - 30), (x + 10, G - 30), (x + 10, G - 36)], fill=(120, 130, 150)); d.polygon([(x + 74, G - 30), (x + 86, G - 30), (x + 74, G - 36)], fill=(120, 130, 150))
    d.ellipse((x + 44, G - 70, x + 66, G - 44), fill=(136, 146, 168)); d.rectangle((x + 44, G - 54, x + 66, G - 50), fill=(226, 222, 212)); d.line((x + 55, G - 76, x + 55, G - 70), fill=GIALLO)
    for i in range(x + 4, x + 82, 8): d.rectangle((i, G - 22, i + 3, G - 6), fill=(178, 172, 170)); d.point((i, G - 22), fill=(226, 222, 212)); d.point((i + 3, G - 22), fill=(226, 222, 212))
AUTO = ["....cccccc......", "...cggcggcc.....", "..ccggcggccccc..", "ccccccccccccccc.", "cyccccccccccccrc", ".kkkccccccckkk..", "..k.........k..."]
def auto(im, x, y, k=0): paste(im, spr(AUTO, dict(P, c=VEST[k % 6][0], g=(180, 220, 240))), x, y)
def i3(im, d, t, T, F):
    G = 142; cielo(im, CT, G); d.ellipse((190, 60, 250, 120), fill=(255, 236, 160)); duomo(im, d, 180, G); prato(im, d, G); metti(im, T_(8, 5.5), 140, G); folla(im, [(20, 6), (90, -8), (250, 7)], G + 1, t)
    text(d, 'PISA', 160, 164, BIANCO, 8, 'c', NERO)
_f = fr('p1')
def p1(im, d, t, T, F):
    G = 150; cielo(im, CG, G); nuvole(d, t); duomo(im, d, 196, G); prato(im, d, G); metti(im, T_(8, 5.), 110, G)
    if t > .8: quota(d, 78, G - 97, G, '58 m')
    if t > F[1][0]: 
        n = int(14000 * ease((t - F[1][0]) / 1.6)); s = f'{n // 1000}.{n % 1000:03d} t' if n >= 1000 else f'{n} t'; cartello(d, 172, 60, s, GIALLO)
    u = t - F[2][0]
    if u > 0:
        n = int(u * 9)
        for i in range(min(n, 22)): y = G - 6 - i * 7; vy = max(0, 1 - (u * 9 - i) * .8) * 60; auto(im, 284 - (i * 5 % 3), y - vy, i)
        m = min(10000, int(10000 * ease(u / (F[2][1] - F[2][0])))); cartello(d, 246, 74, f'{m // 1000}.{m % 1000:03d}' if m >= 1000 else str(m), BIANCO)
        text(d, 'auto', 246, 86, BIANCO, 8, 'c', NERO)
    folla(im, [(30, 6), (150, -8)], G + 1, t); targa(d, 2, 'PISA')
for i in range(18): ev('p1', _f[0][2][0] + i / 9, 'sasso', i)
ev('p1', _f[0][1][0] + 1.5, 'masso')
_f = fr('p2')[0]
def p2(im, d, t, T, F):
    G = 88; cielo(im, CG, G); nuvole(d, t); im.paste(SABB.crop((0, 0, W, 44)), (0, G)); im.paste(ARGI.crop((0, 0, W, H)), (0, G + 40))
    for x in range(W): z = round(2 * math.sin(x * .07) + math.sin(x * .19)); d.line((x, G + 38 + z, x, G + 41), fill=ARG[0]); d.point((x, G + 38 + z), fill=ARG[1])
    bordo(d, G); tw = T_(8, 5.).crop((0, 0, 124, 105)); big = tw.resize((248, 210), 0); im.paste(big.crop((0, 210 - 8 - (G - 0), 248, 202)), (36, 0), big.crop((0, 210 - 8 - G, 248, 202)))
    u = ease((t - F[0][0] - 1.6) / .5)
    if t > .3: pietra(d, 100, G + 1, 64, 11, 3)
    if t > F[0][1] - .9: quota(d, 88, G, G + 12, '3 m'); 
    if t > F[1][0] + 1.4: cartello(d, 246, G + 22, 'sabbia', (90, 60, 30), SAB[1])
    if t > F[1][0] + 2.2: cartello(d, 246, G + 62, 'argilla molle', BIANCO, ARG[2])
    otto(im, 280, G + 1, 2 if t > F[0][1] - .9 and int(t * 4) % 2 else 0, True)
    if t > F[1][0]: 
        for i in range(3): freccia(d, 110 + i * 22, G + 24 + int(t * 12) % 6, 'giu')
ev('p2', _f[0][1] - .9, 'moneta', 1); ev('p2', _f[1][0] + 1.4, 'pianta', 1); ev('p2', _f[1][0] + 2.2, 'pianta', 3)
_f = fr('p3')[0]; PZ = [.5, 1.3, 2.1, F_ := _f[1][0] + 1.0]
def gru(d, x, G, t):
    d.line((x, G, x, G - 78), fill=LEG['s'], width=2); d.line((x - 10, G, x, G - 20), fill=LEG['s']); d.line((x + 10, G, x, G - 20), fill=LEG['s']); d.line((x, G - 78, x - 44, G - 88), fill=LEG['m'], width=2); y = G - 60 + 14 * math.sin(t * 1.4); d.line((x - 42, G - 88, x - 42, y), fill=(232, 206, 150)); pietra(d, x - 48, int(y), 13, 7, 1)
def p3(im, d, t, T, F):
    G = 150; cielo(im, CG, G); nuvole(d, t); prato(im, d, G); n = sum(1 for p in PZ if t > p); g = 1.75 * ease((t - F[1][0] - 2.6) / 1.4); gru(d, 236, G, t)
    if n: metti(im, T_(n, g), 160, G - (round(18 * (1 - ease((t - PZ[n - 1]) / .15))) if t - PZ[n - 1] < .15 else 0))
    for i, x in enumerate((112, 126, 204)): paste(im, spr(OPERAIO_SU if int(t * 2 + i) % 2 else OPERAIO_FERMO, P, i == 2), x, G - 15)
    a = 1173 + int(5 * ease((t - F[1][0]) / 1.2)); text(d, 'anno', 54, 70, BIANCO, 8, 'c', NERO); text(d, str(a), 54, 82, GIALLO, 16, 'c', NERO)
    if g > .5 and int(t * 5) % 2: text(d, 'crac!', 200, 84, ROSSO, 8, 'c', NERO)
    if t > F[1][0] + 2.6: freccia(d, 186, 98, 'dx', ROSSO, 6)
for p in PZ: ev('p3', p + .12, 'masso')
ev('p3', _f[1][0] + 2.9, 'gorgo')
SOLD = ["...GG...", "..GGGG..", "..pppk..", "..pppp..", ".rrrrrr.", "yrrwwrry", "yrwwwwry", ".rrwwrr.", "..gggg..", "..g..g..", "..n..n.."]; SOLD2 = SOLD[:9] + [".g....g.", ".n....n."]
_f = fr('p4'); 
def p4(im, d, t, T, F):
    G = 150; k = (t * .9) % 1; notte = k > .55; cielo(im, CN if notte else CG, G)
    if notte: stelline(d, t); paste(im, LU2, int(30 + (k - .55) / .45 * 250), 60 - int(14 * math.sin((k - .55) / .45 * 3.14)))
    else: x = 20 + k / .55 * 270; y = 84 - 24 * math.sin(k / .55 * 3.14); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 236, 160))
    prato(im, d, G); tw = T_(4, 1.75); metti(im, scuro(tw, .6) if notte else tw, 160, G); q = min(1, t / T)
    r = random.Random(3)
    for i in range(int(46 * q)): x, y = 146 + r.randrange(30), G - r.randrange(44); d.rectangle((x, y, x + 2, y + 1), fill=(60, 130, 74) if i % 2 else (92, 170, 88))
    for i in range(int(18 * q)): x = r.randrange(W); h = 3 + r.randrange(6); d.line((x, G, x + 1, G - h), fill=(76, 160, 84))
    a = int(1178 + 94 * q); text(d, 'anno', 54, 70, BIANCO, 8, 'c', NERO); text(d, str(a), 54, 82, GIALLO, 16, 'c', NERO)
    cartello(d, 160, G - 62, 'lavori fermi', BIANCO, ROSSO)
    if t > F[1][0] - .3:
        for i in range(9): x = -20 - i * 15 + (t - F[1][0] + .3) * 95; pp = int(t * 8 + i) % 2; paste(im, spr(SOLD2 if pp else SOLD, P), x, G - 10); d.line((x + 9, G - 22, x + 9, G - 2), fill=LEG['l']); d.point((x + 9, G - 23), fill=BIANCO)
LU2 = Image.new('RGBA', (18, 18)); _q = ImageDraw.Draw(LU2); _q.ellipse((0, 0, 16, 16), fill=(252, 244, 206, 255)); _q.ellipse((-5, -3, 11, 13), fill=(0, 0, 0, 0))
for i in range(9): ev('p4', _f[0][1][0] + i * .27, 'sasso', i % 2)
_R = random.Random(9); GR = [(_R.random(), _R.random()) for _ in range(620)]; GO = [(_R.random(), _R.random(), _R.random()) for _ in range(46)]
_f = fr('p5')[0]
def p5(im, d, t, T, F):
    G = 70; cielo(im, CG, G); tw = T_(4, 1.75).resize((248, (sum(LIV[:4]) + 8) * 2), 0); k = ease((t - F[1][0]) / (F[2][1] - F[1][0] - .4)); giu = int(6 * k)
    c = tuple(int(a + (b - a) * k) for a, b in zip((128, 122, 132), (120, 84, 66))); im.paste(tuple(int(v * .7) for v in c), (0, G, W, H)); d.rectangle((40, G, 280, H), fill=c); im.paste(tw.crop((0, tw.height - 8 - G - giu, 248, tw.height - 8)), (66, -0), tw.crop((0, tw.height - 8 - G - giu, 248, tw.height - 8))); pietra(d, 128, G + giu, 66, 10, 3)
    for i, (a, b) in enumerate(GR):
        x = 42 + a * 236; y = G + 14 + b * 94; y = y + (H - y) * .22 * k * 0 + giu * (1 - b); x += (1 - k) * 2 * math.sin(t * 2 + i); d.rectangle((x, y, x + 2, y + 1), fill=[(158, 150, 160), (100, 94, 104), (176, 168, 176)][i % 3] if k < .5 else [(160, 112, 84), (92, 62, 52), (186, 136, 100)][i % 3])
    for i, (a, b, c_) in enumerate(GO):
        x, y = 56 + a * 208, G + 20 + b * 80; u = (k * 1.5 - c_ * .8) / .5
        if u < 1:
            u = max(0, u); s = 1 if x > 160 else -1; x += s * u * (130 if s > 0 else 130); y -= u * 6; d.polygon([(x, y - 4), (x - 3, y + 1), (x + 3, y + 1)], fill=AZZ); d.ellipse((x - 3, y - 1, x + 3, y + 4), fill=AZZ); d.point((x - 1, y), fill=BIANCO)
    if F[1][0] < t < F[2][1]: 
        for x in (142, 160, 178): freccia(d, x, G + 14 + giu + int(t * 14) % 7, 'giu', ROSSO)
    d.rectangle((222, 48, 312, 66), fill=NERO); d.rectangle((223, 49, 311, 65), outline=BIANCO); text(d, 'durezza', 227, 53, BIANCO); 
    for i in range(3): d.rectangle((286 + i * 8, 53, 291 + i * 8, 61), fill=(VERDE if k * 3 >= i + .8 else (54, 50, 70)))
    if t < F[1][0]: cartello(d, 60, 56, '100 anni di pausa', GIALLO, NERO, 8, None, 'c') if False else cartello(d, 78, 56, '94 anni di pausa', GIALLO)
for i in range(10): ev('p5', _f[1][0] + .3 + i * .38, 'goccia', i)
ev('p5', _f[2][1] - .3, 'premio')
_f = fr('p6'); CR = _f[0][0][1] - .55
def ruota(tw, g, cx, G, im):
    big = Image.new('RGBA', (260, 260)); big.paste(tw, (130 - 30 - TW // 2, 130 - tw.height + 4), tw); r = big.rotate(-g, resample=Image.NEAREST, center=(140, 130)); im.paste(r, (int(cx - 130), int(G - 130)), r)
def p6(im, d, t, T, F):
    G = 150; tr = scuoti(t, [CR + .75], .25) * 2; cielo(im, CN, G); stelline(d, t, 40); prato(im, d, G + tr); n = min(8, int((t - .3) / .22) + 1) if t > .3 else 0
    g = 7 * ease((t - 2.0) / (CR - 2.0)); u = t - CR
    if n and u < 0: metti(im, T_(n, g), 130, G)
    elif u >= 0:
        a = min(84, 7 + 130 * u * u)
        if a < 84: ruota(T_(8, 0), a, 130, G - 1, im)
        else:
            r = random.Random(5)
            for i in range(70): x = 136 + r.randrange(120); y = G - r.randrange(4 + int(12 * math.sin((x - 136) / 120 * 3.14))) ; w = r.choice((3, 5, 8)); d.rectangle((x, y - 3, x + w, y), fill=r.choice((MB, MO_, MS)))
        polvere(d, 200, G, t - CR - .75, 22, MB, 150, 1.0)
    cartello(d, 52, 60, 'e se...', GIALLO, VIOLA); text(d, 'senza pausa', 52, 74, BIANCO, 8, 'c', NERO)
    q = t - CR - 1.1
    if q > 0 and int(q * 5) % 5 != 4: text(d, 'GAME OVER', 160, 84, ROSSO, 16, 'c', NERO)
for i in range(8): ev('p6', .3 + i * .22, 'sasso', i)
ev('p6', CR - .1, 'caduta'); ev('p6', CR + .75, 'splat'); ev('p6', CR + 1.1, 'gameover')
def p7(im, d, t, T, F):
    G = 150; k = ease(t / (F[1][1] + .1)); notte = (t * 1.3) % 1 > .6; cielo(im, CN if notte else CT, G); 
    if notte: stelline(d, t)
    prato(im, d, G); g = 1.75 + 3.75 * k; tw = T_(8, g); d.line((160, G, 160, G - 104), fill=(255, 255, 255)) if int(t * 6) % 2 else None; metti(im, scuro(tw, .7) if notte else tw, 160, G)
    a = int(1372 + 618 * k); text(d, 'anno', 54, 70, BIANCO, 8, 'c', NERO); text(d, str(a), 54, 82, GIALLO, 16, 'c', NERO); text(d, f'{g:.1f}'.replace('.', ',') + '°', 246, 82, ROSSO if g > 5 else BIANCO, 16, 'c', NERO); text(d, 'pendenza', 246, 70, BIANCO, 8, 'c', NERO)
    folla(im, [(80, 12), (240, -14)], G + 1, t)
for i in range(16): ev('p7', .4 + i * .3, 'indietro', i)
_f = fr('p14')[0]
BAN = ["...........nn...", "..........yyn...", ".........yyy....", "........yYYy....", ".......yYYyy....", "......yYYYy.....", "....yyYYYyy.....", ".yyyYYYYyy......", "nyYYYYyyy.......", ".yyyyyy........."]
def p14(im, d, t, T, F):
    G = 150; cielo(im, CG, G); nuvole(d, t); prato(im, d, G); s = F[2][0]
    if t < s:
        tw = T_(8, 9., 14.); metti(im, tw, 140, G); u = ease((t - .9) / 1.0)
        for i in range(int(48 * u)):
            f = i / 48; y = G - i * 2; x0 = 140 + (9 + 14 * .5) / 57.3 * i * 2 - 14 / 97 / 2 * (i * 2) ** 2 / 57.3
            if i % 3: d.rectangle((x0 - 1, y, x0, y + 1), fill=ROSSO)
        if t > .9: d.line((140, G, 172, G - 97), fill=GIALLO) if int(t * 4) % 2 else None
        if t > F[0][1] - .8: paste(im, spr(BAN, dict(P, Y=(255, 236, 150))).resize((48, 30), 0), 214, 86)
        if t > F[1][0]:
            for i, x in enumerate((190, 204)): paste(im, spr(OPERAIO_GIU if int(t * 3) % 2 else OPERAIO_SU, P, True), x + (int(t * 3) % 2), G - 15)
    else:
        u = t - s; n = min(8, 1 + int(u / .42)); metti(im, T_(n, 9., 14.), 140, G)
        yy = G - sum(LIV[:n]); d.line((104, yy, 122, yy), fill=GIALLO); text(d, f'piano {n}', 100, yy - 4, GIALLO, 8, 'r', NERO); gru(d, 230, G, t)
    text(d, 'curva esagerata', 312, 168, (110, 80, 50), 8, 'r')
ev('p14', _f[0][1] - .8, 'premio')
for i in range(8): ev('p14', _f[2][0] + i * .42, 'pianta', i)
_f = fr('p8')[0]
def p8(im, d, t, T, F):
    G = 150; cielo(im, CG, G); nuvole(d, t); prato(im, d, G); metti(im, T_(8, 5.5), 160, G)
    if t < F[1][0]:
        for x in range(96, 236, 14): d.rectangle((x, G - 14, x + 2, G), fill=BIANCO); d.rectangle((x, G - 12, x + 14, G - 9), fill=ROSSO if (x // 14) % 2 else BIANCO)
        cartello(d, 100, G - 34, 'CHIUSA', BIANCO, ROSSO, 8, BIANCO); text(d, 'anno', 54, 66, BIANCO, 8, 'c', NERO); text(d, '1990', 54, 78, GIALLO, 16, 'c', NERO)
        if t > F[0][0] + 2.4: text(d, '5,5°', 246, 78, ROSSO, 16, 'c', NERO); d.line((160, G, 160, G - 100), fill=BIANCO); d.arc((130, G - 80, 190, G - 20), 270, 276, fill=ROSSO, width=2)
    elif t < F[2][0]:
        u = t - F[1][0]; x0, y0 = 196, 62; d.rectangle((x0, y0, x0 + 104, y0 + 70), fill=(200, 196, 180)); d.rectangle((x0 + 6, y0 + 6, x0 + 98, y0 + 58), fill=(10, 30, 20)); d.rectangle((x0 + 40, y0 + 70, x0 + 64, y0 + 78), fill=(170, 166, 150)); d.rectangle((x0 + 24, y0 + 78, x0 + 80, y0 + 82), fill=(200, 196, 180)); v = VERDE
        a = min(80, max(0, u - .7) ** 2 * 60) + 5; bx, by = x0 + 40, y0 + 52; d.line((x0 + 10, by, x0 + 94, by), fill=v)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); q = [(-5, 0), (5, 0), (5, 34), (-5, 34)]; d.polygon([(bx + px * ca + py * sa, by + px * sa - py * ca) for px, py in q], outline=v)
        if u > 2.0 and int(u * 4) % 2: text(d, 'CROLLO!', x0 + 52, y0 + 14, ROSSO, 8, 'c')
        otto(im, 180, G + 1, 0)
    else:
        for i, x in enumerate((190, 200, 212)): paste(im, spr(OPERAIO_SU, P, True), x + (int(t * 8) % 2), G - 15)
        if int(t * 4) % 2 or t > F[2][0] + 1: d.line((196, 90, 232, 126), fill=ROSSO, width=5); d.line((232, 90, 196, 126), fill=ROSSO, width=5)
ev('p8', .3, 'masso'); ev('p8', _f[1][0] + 1.9, 'errore'); ev('p8', _f[2][0] + 1.0, 'errore')
_f = fr('p9'); PB = [1.0 + i * .42 for i in range(int((_f[1] - 1.5) / .42))]
def p9(im, d, t, T, F):
    G = 142; tr = scuoti(t, PB); cielo(im, CG, G); nuvole(d, t); prato(im, d, G + tr); metti(im, T_(8, 5.5), 180, G + tr)
    d.rectangle((118, G - 3 + tr, 168, G + tr), fill=(170, 170, 176))
    for i, p in enumerate(PB):
        u = (t - p + .25) / .25
        if u > 0: k, r_ = i % 3, i // 3; x = 120 + k * 15; y = G - 11 - r_ * 8 - 80 * (1 - min(1, u) ** 2) + tr; d.rectangle((x, y, x + 13, y + 7), fill=(96, 100, 120)); d.line((x, y, x + 13, y), fill=(150, 156, 178)); d.line((x, y + 7, x + 13, y + 7), fill=(60, 62, 80)); text(d, 'Pb', x + 0 if False else x - 1, int(y), (190, 196, 214), 8)
    cartello(d, 90, G - 30, 'piombo', BIANCO, (60, 62, 80)); freccia(d, 140, G + 12, 'giu', GIALLO, 7); text(d, 'nord', 60, 164, BIANCO, 8, 'c', NERO); text(d, 'sud', 260, 164, BIANCO, 8, 'c', NERO); otto(im, 232, G + 1, 0, True)
for p in PB: ev('p9', p, 'masso')
_f = fr('p10')[0]; TUB = 5
def p10(im, d, t, T, F):
    G = 126; cielo(im, CG, G); nuvole(d, t); im.paste(SABB.crop((0, 0, W, H)), (0, G)); im.paste(ARGI.crop((0, 0, W, 60)), (0, G + 34)); bordo(d, G); s1, s2, s3 = F[1][0], F[2][0], F[3][0]; k = ease((t - s3 - .3) / 2.6); g = 5.5 - 2.25 * k
    if t < s1: metti(im, T_(8, 5.5), 180, G); text(d, '?!', 236, 70, GIALLO, 16, 'c', NERO); otto(im, 226, G + 1, 2)
    else:
        sc_ = ease((t - s1 - .4) / .8); 
        for i in range(TUB):   # tubi inclinati da nord
            u = ease((t - s1 - .8 - i * .2) / .8); x0, y0 = 64 + i * 13, G - 16; x1, y1 = 138 + i * 9, G + 16; xe, ye = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            if u > 0: 
                d.line((x0, y0, xe, ye), fill=NERO, width=4); d.line((x0, y0, xe, ye), fill=GRIGIO, width=2); d.rectangle((x0 - 5, y0 - 6, x0 + 3, y0 + 2), fill=(214, 120, 60)); d.rectangle((x0 - 5, y0 - 6, x0 + 3, y0 - 5), fill=GIALLO)
                if t > s2 and k < 1:
                    for j in range(3): v = ((t * .7 + j / 3 + i * .13) % 1); xx, yy = x1 + (x0 - x1) * v, y1 + (y0 - y1) * v; d.rectangle((xx - 1, yy - 1, xx + 1, yy + 1), fill=SAB[2])
            vu = ease((t - s2 - .3 - i * .25) / 2.0) * (1 - k)
            if vu > .05: r = 5 * vu; d.ellipse((x1 - r - 1, y1 - r * .7, x1 + r + 1, y1 + r * .7), fill=(70, 50, 44))
        mu = ease((t - s2) / 4); d.polygon([(20, G), (20 + 40 * mu + 1, G), (20 + 20 * mu, G - 18 * mu)], fill=SAB[0])
        pietra(d, 162, G, 36, 5, 3); metti(im, T_(8, g), 180, G + (1 if k > .5 else 0))
        text(d, 'lato alto', 120, 60, GIALLO, 8, 'c', NERO) if t < s2 else None; freccia(d, 150, 72, 'dx', GIALLO, 5) if t < s2 else None
        if k > 0: freccia(d, 150, 58, 'sx', VERDE, 7); text(d, 'movimento esagerato', 312, 168, BIANCO, 8, 'r', NERO)
    text(d, 'nord', 20, 168, BIANCO, 8, 'l', NERO)
for i in range(TUB): ev('p10', _f[1][0] + 1.4 + i * .2, 'pianta', i)
for i in range(9): ev('p10', _f[2][0] + .3 + i * .42, 'sasso', i % 3)
ev('p10', _f[3][0] + .3, 'gorgo'); ev('p10', _f[3][0] + 2.9, 'premio')
_f = fr('p11')[0]
def p11(im, d, t, T, F):
    if t < F[1][0]:
        cielo(im, CG, H); nuvole(d, t); k = ease((t - 1.4) / 2.2); cima = Image.new('RGBA', (TW, 24)); cima.paste(LV[7], (0, 0), LV[7]); cima.paste(LV[6], (0, 13), LV[6]); big = cima.resize((TW * 5, 120), 0); q = Image.new('RGBA', (260, 180)); q.paste(big, (45, 40), big); q = q.rotate(-5.5 + .8 * k, resample=Image.NEAREST); paste(im, q, 40 - 22 * k, 44); 
        y = 62; x1 = 226; x0 = 226 - 66; d.line((x0 + 66 * (1 - k), y, x1, y), fill=GIALLO, width=2); d.line((x1, y - 5, x1, y + 5), fill=GIALLO, width=2); xx = x0 + 66 * (1 - k); d.line((xx, y - 5, xx, y + 5), fill=GIALLO, width=2); text(d, f'{int(45 * k)} cm', 268, 56, GIALLO, 16, 'c', NERO)
    else:
        G = 140; cielo(im, CG, G); nuvole(d, t); prato(im, d, G); u = t - F[1][0]; metti(im, T_(8, 5.), 74, G); metti(im, T_(8, 0), 244, G); d.line((160, 54, 160, H), fill=NERO, width=3)
        for i in range(7): x = 14 + i * 21 + (6 if i > 2 else 0); tizio(im, x, G + 1 + (i % 2) * 14, i, 2 if (int(t * 2 + i) % 3) else 0, i % 2 == 0)
        tizio(im, 204, G + 1, 3); text(d, '...', 208, G - 24, BIANCO, 8, 'c', NERO) if int(t * 2) % 2 else None; cartello(d, 44, 166, 'storta', VERDE); cartello(d, 276, 166, 'dritta', ROSSO)
for i in range(8): ev('p11', 1.5 + i * .27, 'indietro', i)
ev('p11', _f[1][0] + .2, 'moneta', 3)
_f = fr('p12')[0]; S1 = _f[1][0] + 1.0; QU = [S1 + i * .95 for i in range(4)]
def p12(im, d, t, T, F):
    G = 142; n = sum(1 for q in QU if t > q); sh = 0
    for q in QU:
        if 0 < t - q < .7: sh = round(3 * math.sin(t * 60) * (1 - (t - q) / .7))
    cielo(im, CT, G); im.paste(SABB.crop((5 + sh, 0, 5 + sh + W, 60)), (0, G)); bordo(d, G + (abs(sh) > 1))
    for i, (x, mu) in enumerate(((18, 0), (58, 3), (234, 1), (276, 2))):
        q = palazzo(32, 2, 14, mu, 3, seed=i + 120).copy(); dq = ImageDraw.Draw(q)
        for c in range(n): r = random.Random(i * 7 + c); x_, y_ = 6 + r.randrange(20), 18 + r.randrange(8); dq.line((x_, y_, x_ + 3, y_ + 5), fill=NERO); dq.line((x_ + 3, y_ + 5, x_ + 1, y_ + 9), fill=NERO); dq.line((x_ + 1, y_ + 9, x_ + 5, y_ + 13), fill=NERO)
        paste(im, q, x + sh * (1 if i % 2 else -1), G - q.height + 1 + (abs(sh) > 1 and i % 2))
    metti(im, T_(8, 5.5), 155, G)
    if t > F[1][0]: cartello(d, 78, 64, f'terremoti {n}', BIANCO, ROSSO); cartello(d, 246, 64, 'danni 0', NERO, VERDE)
    if abs(sh) > 0:
        for i in range(6): text(d, '~', 20 + i * 52, 156 + (i % 2) * 6, (120, 80, 50), 16, 'c')
for q in QU: ev('p12', q, 'scossa')
_f = fr('p13')[0]
def p13(im, d, t, T, F):
    G = 116; cielo(im, CT, G + 6); s = F[1][0]; amp = 3.2 if t < F[2][0] else 1.5; ph = lambda x, y=0: amp * math.sin(t * 7 + x * .06 + y * .05)
    a = np.asarray(ARGI.crop((10, 0, 10 + W, 80))).copy(); yy = np.arange(64)
    for y in range(64): a[y] = np.roll(a[y], int(round(ph(0, y * 3))), 0)
    im.paste(Image.fromarray(a[:64]), (0, G))
    for x in range(W): z = round(ph(x)); d.line((x, G + z, x, G + 3 + z), fill=ERBA); d.point((x, G + z), fill=(128, 194, 104))
    metti(im, T_(8, 5.5), 160, G + 2); 
    if t > s:
        L = [(x, 78 + 1.2 * math.sin(x * .16 + t * 3)) for x in range(196, 300)]; d.rectangle((190, 58, 306, 88), fill=NERO); d.line(L, fill=BIANCO); text(d, 'torre: rigida', 248, 63, BIANCO, 8, 'c')
        if t > s + 1.6: d.rectangle((6, 138, 142, 172), fill=NERO); d.line([(x, 160 + 7 * math.sin(x * .3 + t * 9)) for x in range(12, 136)], fill=GIALLO, width=2); text(d, 'terreno: morbido', 74, 142, GIALLO, 8, 'c')
    if t > F[2][0] + .4: text(d, 'DIFETTO', 76, 58, ROSSO, 8, 'c', NERO); text(d, '=', 76, 70, BIANCO, 8, 'c', NERO); text(d, 'SALVEZZA', 76, 82, VERDE, 8, 'c', NERO)
ev('p13', .3, 'gorgo'); ev('p13', _f[1][0], 'moneta', 2); ev('p13', _f[1][0] + 1.6, 'moneta', 5); ev('p13', _f[2][0] + .5, 'premio')
